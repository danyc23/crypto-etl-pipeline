# 📈 Real-Time Crypto ETL Pipeline

## Overview

A resilient end-to-end data pipeline that extracts real-time cryptocurrency financial data from the CoinGecko API, transforms it, and loads it into a PostgreSQL data warehouse. The entire infrastructure is containerized using Docker and orchestrated via Apache Airflow.

## Architecture

- **Source:** CoinGecko API (REST)
- **Orchestrator:** Apache Airflow (running in Docker)
- **Containerization:** Docker & Docker Compose
- **Database:** PostgreSQL
- **Language:** Python 3.9 (Pandas, SQLAlchemy)

## How It Works

1. **Extract:** Python script hits the API endpoint for Bitcoin, Ethereum, and Solana.
2. **Transform:** Pandas cleans the JSON response and timestamps the records.
3. **Load:** Data is inserted into Postgres with idempotency checks.
4. **Schedule:** Airflow triggers this workflow every 10 minutes.

## How to Run

1. Clone the repo
2. Run `docker compose build`
3. Run `docker compose up -d`
4. Access Airflow at `http://localhost:8080`
