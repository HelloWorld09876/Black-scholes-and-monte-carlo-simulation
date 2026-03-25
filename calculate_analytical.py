import numpy as np
from scipy.stats import norm
from simulation_config import S0, K, T, r, sigma

def black_scholes_call(S, K, T, r, sigma):
    """
    Calculate external Black-Scholes Call Option Price
    """
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    
    call_price = (S * norm.cdf(d1)) - (K * np.exp(-r * T) * norm.cdf(d2))
    return call_price, d1, d2

if __name__ == "__main__":
    price, d1, d2 = black_scholes_call(S0, K, T, r, sigma)
    
    print("Black-Scholes Analytical Results:")
    print("-------------------------------")
    print(f"Current Stock Price (S0): ${S0:.2f}")
    print(f"Strike Price (K):         ${K:.2f}")
    print(f"Time to Maturity (T):     {T} year")
    print(f"Risk-Free Rate (r):       {r*100}%")
    print(f"Volatility (sigma):       {sigma*100:.2f}%")
    print("\nCalculated intermediates:")
    print(f"d1: {d1:.6f}")
    print(f"d2: {d2:.6f}")
    print(f"\nAnalytical Call Price: ${price:.4f}")
    
    # Save to file for comparison
    with open("analytical_result.txt", "w") as f:
        f.write(f"Black-Scholes Analytical Price: {price:.4f}\n")
        f.write(f"d1: {d1:.6f}\n")
        f.write(f"d2: {d2:.6f}\n")
