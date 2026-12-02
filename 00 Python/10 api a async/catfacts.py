import httpx, asyncio


async def fetch_fact():
    async with httpx.AsyncClient() as client:
        response = await client.get("https://meowfacts.herokuapp.com/")
        return response.json()["data"][0]


async def main():
    cat_facts = []
    for _ in range(5):
        cat_facts.append(fetch_fact())

    cats = await asyncio.gather(*cat_facts)
    print(cats)


if __name__ == "__main__":
    asyncio.run(main())