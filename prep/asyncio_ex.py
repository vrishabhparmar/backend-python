import asyncio

async def task1(delay):
    await asyncio.sleep(delay)
    print("Task 1")

async def task2(delay):
    await asyncio.sleep(delay)
    print("Task 2")

async def task3(delay):
    await asyncio.sleep(delay)
    print("Task 3")

async def main():
    await asyncio.gather(
        task1(4),
        task2(5),
        task3(1)
    )
     
    

if __name__ == "__main__":
   asyncio.run(main())