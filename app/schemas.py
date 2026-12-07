from pydantic import BaseModel, field_validator
from decimal import Decimal


class crypto_coin(BaseModel):
    symbol: str | None = None
    slug: str | None = None
    tvl: Decimal | None = None
    change_1d: Decimal | None = None
    change_7d: Decimal | None = None
    category: str | None = None
    
    @field_validator('tvl', 'change_1d', 'change_7d')
    @classmethod
    def remove_bignums(cls, v: float):
        if v is not None:
            return Decimal(str(v)).quantize(Decimal('0.01'))
        return None