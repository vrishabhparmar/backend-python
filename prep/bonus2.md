### What is coroutine
A coroutine is a function that can suspend and resume its execution, preserving all local state across pauses. ⁠ In Python, it's the building block of the cooperative scheduling model we've been discussing

```python
async def fetch(url):          # coroutine function
    ...
    data = await http.get(url) # suspension point
    return data

coro = fetch("https://api.example.com")  # coroutine object — nothing runs yet   
```
Calling fetch(...) does not execute the body. I⁠t returns a coroutine object — a "frozen recipe" holding local variables, the current instruction pointer, and the call stack. ⁠ It stays inert until something drives it. 

##### Lifecycle 

```text
Created → Running → Suspended → Running → Done
                  ↘ Cancelled ↙   
```
1. Created: Object exits the body hasn't started
2. Running: actively executing bytecode
3. Suspended: hit an `await` on something not yet ready; control returned to the event loop
4. Done: body returned or raised; result is available
5. Cancelled: a cancellation signal was received

### Cooperative Scheduling works because coroutines voluntarily yield at await points. The event loop is the scheduler; coroutines are the scheduled units

### await asyncio.sleep(n) (our last topic) suspends the current coroutine and lets the loop run others. time.sleep(n) would instead freeze the whole thread — the coroutine never gets a chance to yield.

### asyncio.create_task(coro) wraps a coroutine in a Task, scheduling it on the event loop so it runs concurrently with other tasks. ⁠ Awaiting a bare coroutine directly (without wrapping in a Task) runs it sequentially — equivalent to a normal function call.



