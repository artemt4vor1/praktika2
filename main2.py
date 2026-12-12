# Задача 2

import asyncio

async def api_call_1():
    await asyncio.sleep(2)
    return "Результат API 1"

async def api_call_2():
    await asyncio.sleep(3)
    return "Результат API 2"

async def main():
    task1 = asyncio.create_task(api_call_1())
    task2 = asyncio.create_task(api_call_2())

    tasks = [task1, task2]

    print("Статус задач:")
    print(task1.done())
    print(task2.done())

    for task in asyncio.as_completed(tasks):
        result = await task
        print(result)

    print("Статус после выполнения:")
    print(task1.done())
    print(task2.done())

asyncio.run(main())