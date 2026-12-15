import time

def memoize(function):
    cache = {}
    def closure(number):
        if number not in cache:
            cache[number] = function(number)
        return cache[number]
    return closure

@memoize
def slow_square(n):
    print(f"Computing square of {n}...")
    time.sleep(2)  # Simulate a slow calculation
    return n * n

# First call: computes and caches
start = time.time()
print("Result:", slow_square(5))
print(f"Time taken: {time.time() - start:.2f} seconds\n")

# Second call: returns from cache instantly
start = time.time()
print("Result:", slow_square(5))
print(f"Time taken: {time.time() - start:.2f} seconds\n")

# Different input: computes and caches separately
start = time.time()
print("Result:", slow_square(6))
print(f"Time taken: {time.time() - start:.2f} seconds")