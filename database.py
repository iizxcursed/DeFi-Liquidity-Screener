import asyncpg
from schemas import crypto_coin
import asyncio

async def create_db(coins: list[crypto_coin]):
    db = "postgresql://postgres:111@localhost:5432/cryptoprice"
    conn = await asyncpg.connect(db)
    await conn.execute("""
        CREATE TABLE IF NOT EXISTS defi_protocols (
            symbol TEXT,
            slug TEXT,
            category TEXT,
            tvl NUMERIC,
            change_1d NUMERIC,
            change_7d NUMERIC,
            collected_at TIMESTAMP DEFAULT NOW()
        )              """)
    for coin in coins:
        await conn.execute(
            """
            INSERT INTO defi_protocols (symbol, slug, category, tvl, change_1d, change_7d)
            VALUES ($1, $2, $3, $4, $5, $6)
            
            """,
            coin.symbol,
            coin.slug,
            coin.category,
            coin.tvl,
            coin.change_1d,
            coin.change_7d,
            )
    await conn.close()
async def sort_tranding_coins():
    db = "postgresql://postgres:111@localhost:5432/cryptoprice"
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