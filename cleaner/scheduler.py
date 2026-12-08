import asyncio
import time
from datetime import datetime, timedelta
from app.database import create_db
from app.defilama import main as get_data
from apscheduler.schedulers.asyncio import AsyncIOScheduler

scheduler = AsyncIOScheduler()

async def job():
    try:
        start = time.perf_counter()
        data = await get_data()
        await create_db(data)
        print(f'Sucessfully saved data at {time.perf_counter() - start:.2f}')
    except Exception as e:
        print(f'Error {e}: {datetime.now()}')

async def schedule_job():
    scheduler.add_job(job, 'interval', seconds = 60)
    scheduler.start()
    await asyncio.Event().wait()

if __name__ == '__main__':
    asyncio.run(schedule_job())