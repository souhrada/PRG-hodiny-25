import asyncio

async def make_coffee():
    print("Coffee starting...")
    await asyncio.sleep(3)
    print("Coffee is ready!")
    return "coffee"

async def make_eggs():
    print("Making scrambled eggs...")
    await asyncio.sleep(2)
    print("Eggs done")
    return "eggs"


async def breakfast():
    coffee, eggs = await asyncio.gather(
        make_coffee(),
        make_eggs()
    )

    print(f"Breakfast is ready: {coffee} + {eggs}")


asyncio.run(breakfast())

