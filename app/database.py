import asyncpg
from app.schemas import crypto_coin
import asyncio
import time
import os
from dotenv import load_dotenv
async def create_db(coins: list[crypto_coin]):
    start = time.perf_counter()
    load_dotenv()
    db = os.getenv('databasee')
    conn = await asyncpg.connect(db)
    try:
        await conn.execute("""
            CREATE TABLE IF NOT EXISTS defi_protocols (
                symbol TEXT,
                slug TEXT,
                category TEXT,
                tvl NUMERIC(20, 2),
                change_1d NUMERIC(10, 2),
                change_7d NUMERIC(10, 2),
                collected_at TIMESTAMP DEFAULT NOW()
            )              """)
        
        await conn.executemany(
            """
            INSERT INTO defi_protocols (symbol, slug, category, tvl, change_1d, change_7d)
            VALUES ($1, $2, $3, $4, $5, $6)
            
            """, [(
            coin.symbol,
            coin.slug,
            coin.category,
            coin.tvl,
            coin.change_1d,
            coin.change_7d,) 
            for coin in coins], ) 
        print(f"Время записи: {time.perf_counter() - start:.4f} сек")
    finally:
        await conn.close()
async def sort_tranding_coins():
    load_dotenv()
    db = os.getenv('databasee')
    conn = await asyncpg.connect(db)
    rows = await conn.fetch(
        """
SELECT DISTINCT ON (slug)
    symbol, slug, category, tvl, change_1d, change_7d
FROM defi_protocols
WHERE tvl > (SELECT AVG(tvl) FROM defi_protocols)
  AND (
      ABS(change_1d) > (SELECT AVG(ABS(change_1d)) FROM defi_protocols)
      OR ABS(change_7d) > (SELECT AVG(ABS(change_7d)) FROM defi_protocols)
  )
ORDER BY slug, collected_at DESC;

        """
        )
    await conn.close()
    return [dict(row) for row in rows]