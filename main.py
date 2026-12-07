from fastapi import FastAPI, APIRouter
from app.database import create_db, sort_tranding_coins
from app.defilama import main

app = FastAPI(title="DeFi Liquidity Screener")

collect_router = APIRouter(prefix="/collect", tags=["Get data (Collector)"])

@collect_router.get('/run')
async def get_DEFi_API():
    data = await main()
    return data if data else {'error': "Ошибка"}

@collect_router.post('/save')
async def save_to_db():
    data = await main()
    await create_db(data)
    return {'saved_count': len(data)}
#uvicorn main:app --reload
protocols_router = APIRouter(prefix="/protocols", tags=["Аналитика (Analytics)"])
@protocols_router.get('/trending')
async def show_top_protocols():
    return await sort_tranding_coins()

app.include_router(collect_router)
app.include_router(protocols_router)