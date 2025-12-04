import requests
import pandas as pd
import os
from datetime import datetime

# 1. Configuration
API_URL = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd&include_last_updated_at=true"
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "data")

def extract_data():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"📡 Fetching data from CoinGecko...")

    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        data = response.json()

        extracted_data = []
        for coin, details in data.items():
            record = {
                'coin': coin,
                'price_usd': details['usd'],
                'last_updated': details['last_updated_at'],
                'extracted_at': datetime.now().isoformat()
            }
            extracted_data.append(record)

        df = pd.DataFrame(extracted_data)
        filename = f"crypto_prices_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        file_path = os.path.join(OUTPUT_DIR, filename)

        df.to_csv(file_path, index=False)
        print(f"✅ Success! Data saved to: {file_path}")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    extract_data()