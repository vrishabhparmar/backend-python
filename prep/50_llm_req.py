import asyncio # asynchronous programming library.
import random #  random-number module
import time # time utilities
from dataclasses import dataclass, field # tools for creating simple data-holder classes.


MAX_CONCURRENCY = 5 # At most 5 LLM req will be actively in flight at the same time
REQUESTS_PER_MINUTE = 60 # do not start more than 60 requests in one minute
MAX_ATTEMPTS = 3 # each prompt can be tried up to 3 times total
REQUEST_TIMEOUT_SECONDS = 2.0 # if a simulated provider response takes longer than 2 seconds, cancel it and treat it as a timeout.


class RateLimitError(Exception):
    """Simulates HTTP 429 Too Many Requests."""


class ServerError(Exception):
    """Simulates HTTP 5xx or a transient provider failure."""


class RateLimiter:
    """
    Allows at most `requests_per_minute` request starts per minute.

    This is a simple interval-based limiter. In production, use a
    token-bucket limiter if you need to permit short bursts while
    maintaining a long-run average rate.
    """

    def __init__(self, requests_per_minute: int):
        self.interval = 60 / requests_per_minute # Calculates the gap required between request starts.
        self.next_allowed_time = 0.0 # Stores the time when the next request is allowed to start. Initially, this is 0, meaning a request can start immediately.
        self.lock = asyncio.Lock() # Creates an async lock. Multiple coroutines may call acquire() at nearly the same time; the lock ensures only one coroutine updates the shared scheduling state at once.

    async def acquire(self):
        async with self.lock:
            """Monotonic is preferred for measuring 
            intervals because it does not go backwards if the system clock changes. """
            now = time.monotonic()
            """
            Calculates how long this request must wait.
            1. If next_allowed_time is in the future, the result is positive.
            2. If it is already allowed, the result is negative, so max(0.0, ...) makes it 0.0

            """
            wait_seconds = max(0.0, self.next_allowed_time - now)

            # Reserve the next available start time.
            self.next_allowed_time = max(now, self.next_allowed_time) + self.interval

        if wait_seconds > 0:
            print(f"  ⏳ Rate limiter: waiting {wait_seconds:.2f}s before starting")
            """
            Pauses this coroutine without blocking the event loop. 
            Other coroutines can continue running while this one waits.
            """
            await asyncio.sleep(wait_seconds)

"""
Creates a data class representing a successful response.
"""
@dataclass
class MockLLMResponse:
    request_id: int # Stores which request this response belongs to.
    prompt: str # Stores the original prompt.
    output: str # Stores the simulated LLM output.
    attempts: int # Stores how many attempts were needed.
    elapsed_seconds: float # Stores total time from the first attempt until success. 
    status: str = "success" # Provides a default status value.


@dataclass
class MockLLMFailure:
    request_id: int
    prompt: str
    attempts: int
    elapsed_seconds: float
    error: str
    status: str = "failed"


@dataclass
class ProviderStats:
    active_requests: int = 0 # Counts how many requests are currently being processed by the mock provider.
    total_requests: int = 0 # Counts every request the provider received, including retries
    rate_limit_hits: int = 0 # Counts simulated 429 responses
    server_errors: int = 0 # Counts simulated 500 responses
    successes: int = 0 # Counts successful provider responses.
    failures: int = 0 # Counts prompts that failed after all retries.
    events: list = field(default_factory=list) # 


provider_stats = ProviderStats()


async def simulate_provider_call(request_id: int, prompt: str) -> str:
    """
    Pretends to be the LLM provider.

    Randomly returns:
    - success
    - 429 rate-limit error
    - 500-style transient server error
    """
    provider_stats.total_requests += 1
    provider_stats.active_requests += 1

    print(
        f"  🟢 Request {request_id:02d} started | "
        f"active={provider_stats.active_requests}"
    )

    # Simulate network/provider latency.
    await asyncio.sleep(random.uniform(0.3, 1.2))

    provider_stats.active_requests -= 1

    outcome = random.random()

    if outcome < 0.15:
        provider_stats.rate_limit_hits += 1
        provider_stats.events.append((request_id, "429"))
        raise RateLimitError("429 Too Many Requests")

    if outcome < 0.30:
        provider_stats.server_errors += 1
        provider_stats.events.append((request_id, "500"))
        raise ServerError("500 Internal Server Error")

    provider_stats.successes += 1
    provider_stats.events.append((request_id, "200"))
    return f"LLM response for: {prompt}"


async def call_llm_with_retry(
    request_id: int,
    prompt: str,
    semaphore: asyncio.Semaphore,
    rate_limiter: RateLimiter,
) -> MockLLMResponse | MockLLMFailure:
    start = time.monotonic()
    last_error = None

    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            # 1. Respect requests-per-minute limit.
            await rate_limiter.acquire()

            # 2. Respect maximum concurrent in-flight requests.
            """
            Tries to acquire one of the five concurrency slots.
            If all five slots are taken, this coroutine waits here. 
            When another request finishes, it releases its slot and this coroutine can proceed.
            """
            async with semaphore:
                print(
                    f"  🔁 Request {request_id:02d} attempt {attempt}/{MAX_ATTEMPTS}"
                )

                """
                Calls the mock provider with a timeout.
                1. simulate_provider_call(...) returns a coroutine
                2. asyncio.wait_for(...) runs it and waits for completion.
                3. If it takes longer than 2 seconds, it raises asyncio.TimeoutError.

                """
                output = await asyncio.wait_for(
                    simulate_provider_call(request_id, prompt),
                    timeout=REQUEST_TIMEOUT_SECONDS,
                )

            elapsed = time.monotonic() - start
            print(
                f"  ✅ Request {request_id:02d} succeeded on attempt {attempt} "
                f"in {elapsed:.2f}s"
            )

            return MockLLMResponse(
                request_id=request_id,
                prompt=prompt,
                output=output,
                attempts=attempt,
                elapsed_seconds=elapsed,
            )

        except (RateLimitError, ServerError, asyncio.TimeoutError) as error:
            last_error = error
            print(
                f"  ❌ Request {request_id:02d} attempt {attempt} failed: {error}"
            )

            if attempt == MAX_ATTEMPTS:
                break

            # Exponential backoff with jitter:
            # 1s, 2s, 4s, ... plus a random 0-1 second delay.
            delay = min(2 ** (attempt - 1), 8) + random.uniform(0, 1)

            print(
                f"  ⏳ Request {request_id:02d} retrying in {delay:.2f}s"
            )
            await asyncio.sleep(delay)

    elapsed = time.monotonic() - start
    provider_stats.failures += 1

    return MockLLMFailure(
        request_id=request_id,
        prompt=prompt,
        attempts=MAX_ATTEMPTS,
        elapsed_seconds=elapsed,
        error=str(last_error),
    )


async def main():
    """
    Fixes the random seed so the simulation produces the same sequence 
    of random results every time you run it. 
    This makes debugging easier.
    """
    random.seed(42)  # Makes the mock results repeatable

    """Creates the concurrency gate
    With MAX_CONCURRENCY=5, it has five available slots.
    A semaphore manages an internal counter: acquiring decreases it, releasing increases it.
    """
    semaphore = asyncio.Semaphore(MAX_CONCURRENCY)

    """
    
    """
    rate_limiter = RateLimiter(REQUESTS_PER_MINUTE)

    prompts = [f"Summarize document {number}" for number in range(1, 51)]

    print(
        f"Submitting {len(prompts)} requests | "
        f"max concurrency={MAX_CONCURRENCY} | "
        f"rate={REQUESTS_PER_MINUTE} requests/minute\n"
    )

    start = time.monotonic()

    tasks = [
        call_llm_with_retry(
            request_id=request_id,
            prompt=prompt,
            semaphore=semaphore,
            rate_limiter=rate_limiter,
        )
        for request_id, prompt in enumerate(prompts, start=1)
    ]

    # Run all tasks concurrently, but the semaphore ensures that only
    # MAX_CONCURRENCY requests are actually in flight at any moment.
    results = await asyncio.gather(*tasks, return_exceptions=True)

    elapsed = time.monotonic() - start

    successes = [result for result in results if isinstance(result, MockLLMResponse)]
    failures = [result for result in results if isinstance(result, MockLLMFailure)]
    unexpected = [result for result in results if isinstance(result, Exception)]

    print("\n" + "=" * 70)
    print("RESULTS")
    print("=" * 70)
    print(f"Successful requests : {len(successes)}")
    print(f"Failed requests     : {len(failures)}")
    print(f"Unexpected errors   : {len(unexpected)}")
    print(f"Total elapsed time  : {elapsed:.2f} seconds")

    print("\nProvider simulation summary")
    print("-" * 70)
    print(f"Total provider calls          : {provider_stats.total_requests}")
    print(f"Successful provider responses : {provider_stats.successes}")
    print(f"Rate-limit responses (429)    : {provider_stats.rate_limit_hits}")
    print(f"Server errors (500)           : {provider_stats.server_errors}")

    print("\nFirst 10 outcomes")
    print("-" * 70)
    for result in results[:10]:
        if isinstance(result, MockLLMResponse):
            print(
                f"Request {result.request_id:02d}: SUCCESS "
                f"after {result.attempts} attempt(s)"
            )
        elif isinstance(result, MockLLMFailure):
            print(
                f"Request {result.request_id:02d}: FAILED "
                f"after {result.attempts} attempt(s): {result.error}"
            )
        else:
            print(f"Unexpected error: {result}")


if __name__ == "__main__":
    asyncio.run(main())