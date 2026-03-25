import pandas as pd
import numpy as np

def calculate_volatility(file_path):
    # Read the CSV. The first two rows are headers (Price/Close/etc and Ticker)
    # The third row is empty/Date. We can skip rows or read and drop.
    # Actually, lets read it simply and see.
    df = pd.read_csv(file_path, header=[0, 1], index_col=0)
    
    # Standardize column access. yfinance often returns MultiIndex columns.
    # Level 0: Close, High, Low, etc.
    # Level 1: AAPL
    
    # We want the 'Close' price for AAPL
    close_prices = df['Close']['AAPL']
    
    # Calculate daily returns
    # (Price_today - Price_yesterday) / Price_yesterday
    daily_returns = close_prices.pct_change().dropna()
    
    # Find the standard deviation of daily returns
    daily_std = daily_returns.std()
    
    # Annualize it: Multiply by sqrt(252)
    annualized_volatility = daily_std * np.sqrt(252)
    
    print(f"Daily Standard Deviation: {daily_std:.6f}")
    print(f"Annualized Volatility (σ): {annualized_volatility:.6f} (or {annualized_volatility*100:.2f}%)")
    
    # Save results to a findings file
    with open("volatility_results.txt", "w") as f:
        f.write(f"AAPL 5-Year Historical Volatility Calculation\n")
        f.write(f"===========================================\n")
        f.write(f"Daily Std Dev: {daily_std:.6f}\n")
        f.write(f"Annualized Volatility: {annualized_volatility:.6f}\n")
        f.write(f"Annualized Volatility (%): {annualized_volatility*100:.2f}%\n")

if __name__ == "__main__":
    calculate_volatility("apple_5yr_data.csv")
