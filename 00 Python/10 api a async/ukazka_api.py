# https://free-apis.github.io/#/browse

import asyncio
import httpx

async def fetch_cat(id):
    async with httpx.AsyncClient() as client:
        response = await client.get("https://cataas.com/cat")

        cat = f"cat{id}.jpg"

        with open(cat, "wb") as f:
            f.write(response.content)

        return cat

async def main():
    cats = []

    for i in range(1,6):
        cats.append(fetch_cat(i))

    cat_names = await asyncio.gather(*cats)

    print(f"Downloaded {len(cat_names)} cats")


if __name__ == "__main__":
    asyncio.run(main())