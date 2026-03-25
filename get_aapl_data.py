import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

def download_apple_data():
    ticker = "AAPL"
    # Download 5 years of historical data
    data = yf.download(ticker, period="5y")
    
    if data.empty:
        print(f"Failed to download data for {ticker}")
        return

    # Save to CSV
    filename = "apple_5yr_data.csv"
    data.to_csv(filename)
    print(f"Successfully downloaded 5 years of {ticker} data and saved to {filename}")

if __name__ == "__main__":
    download_apple_data()
