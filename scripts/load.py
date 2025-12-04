import pandas as pd
import os
from sqlalchemy import create_engine

# 1. Configuration
# If we are in Docker, these ENV variables will exist.
# If we are on your Mac, they won't, so we default to 'localhost' and '5433'.
db_host = os.getenv("DB_HOST", "localhost")
db_port = os.getenv("DB_PORT", "5433")

DB_CONNECTION_URI = f"postgresql://postgres:password@{db_host}:{db_port}/postgres"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_DIR = os.path.join(BASE_DIR, "data")

def load_data():
    try:
        # Find the newest CSV
        files = [os.path.join(INPUT_DIR, f) for f in os.listdir(INPUT_DIR) if f.endswith('.csv')]
        if not files:
            print("❌ No CSV files found.")
            return

        latest_file = max(files, key=os.path.getctime)
        print(f"📂 Loading file: {latest_file}")

        # Read CSV and Load to DB
        df = pd.read_csv(latest_file)
        engine = create_engine(DB_CONNECTION_URI)

        with engine.connect() as connection:
            df.to_sql("crypto_prices", con=connection, if_exists='append', index=False)

        print(f"✅ Success! Loaded {len(df)} rows into Postgres.")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    load_data()