import asyncio
import pandas
import httpx
from schemas import crypto_coin
from database import create_db

async def get_data(cl) -> list[dict]:
    url = 'https://api.llama.fi/protocols'
    
    try:
        response = await cl.get(url)
        response.raise_for_status()
        return response.json()
    except httpx.HTTPError as e:
        print(f'Error {url}: {type(e).__name__}')
        return None

def clean_data(data) -> list[crypto_coin]:
    result = []
    for coin in data:
        if (
            coin.get("category") != "CEX"
            and coin.get("symbol") not in (None, "-")
            and coin.get("slug") not in (None, "-")
            and coin.get("change_1d") is not None
            and (coin.get("tvl") or 0) > 10000):
            item = crypto_coin(**coin)
            result.append(item)
    return result

async def main():
    async with httpx.AsyncClient(timeout= 10) as cl:
        raw_data = await get_data(cl)
        if raw_data:
            cleaned_data = clean_data(raw_data)
            return cleaned_data
if __name__ == "__main__":
    asyncio.run(main())