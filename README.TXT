# DeFi Liquidity Screener

Collects daily TVL, 24h changes, and 7d changes across DeFi protocols via DeFiLlama API and stores historical snapshots in PostgreSQL.

## Project Structure

* **`app/`** — core application logic (API scraper, Pydantic validation, PostgreSQL database queries).
* **`cleaner/`** — background task scheduling using `AsyncIOScheduler`.
* **`main.py`** — FastAPI entry point and endpoints.

> [!IMPORTANT]
> You can change the data collection interval in `cleaner/scheduler.py` (line 20).

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Create a `.env` file in the root directory (`crypto_projects`) and add your PostgreSQL connection URL:**
   ```env
   databasee=postgresql://user:YOUR_PASSWORD@localhost:5432/YOUR_DB_NAME
   ```

3. **Run the FastAPI server:**
   ```bash
   uvicorn main:app --reload
   ```

4. **Run the background scheduler:**
   ```bash
   python -m cleaner.scheduler
   ```