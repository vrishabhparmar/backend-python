#### time.sleep(t) vs asyncio.sleep(t)

The core difference: time.sleep() blocks the entire thread; asyncio.sleep() only suspends the current coroutine, letting the event loop run other tasks during the wait

| | `time.sleep(n)` | `await asyncio.sleep(n)` |
|---|---|---|
| Blocks | The **OS thread** (and the event loop if it owns that thread) | Only the **current coroutine** |
| Other tasks during the wait? | ❌ Frozen | ✅ Continue running |
| Requires `await`? | No | Yes (it's a coroutine) |
| Works outside async? | Yes | No — needs a running event loop |
| Cancellable? | No (until it finishes) | Yes — `asyncio.CancelledError` is raised |