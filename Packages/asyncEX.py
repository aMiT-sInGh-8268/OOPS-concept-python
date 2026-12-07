import asyncio

async def task1():
    print("Task 1 started")
    await asyncio.sleep(5)
    print("Task 1 done")
async def task2():
    print("Task 2 Started")
    await asyncio.sleep(1)
    print("Task 2 done")

async def main():
    await asyncio.gather(task1(),task2())

asyncio.run(main())