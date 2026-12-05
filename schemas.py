from pydantic import BaseModel


class crypto_coin(BaseModel):
    symbol: str | None = None
    slug: str | None = None
    tvl: float | None = None
    change_1d: float | None = None
    change_7d: float | None = None
    category: str | None = None