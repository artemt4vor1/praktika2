# Задача 4

import asyncio

async def worker(number, semaphore):
    async with semaphore:
        print(f"Задача {number} начала работу")
        await asyncio.sleep(2)
        print(f"Задача {number} завершила работу")

async def main():
    semaphore = asyncio.Semaphore(2)

    tasks = [
        asyncio.create_task(worker(i, semaphore))
        for i in range(1, 6)
    ]

    await asyncio.gather(*tasks)

asyncio.run(main())