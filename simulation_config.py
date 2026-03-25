# Black-Scholes Monte Carlo Simulation Parameters

# S₀ = Current stock price (Latest closing price from AAPL historical data)
S0 = 254.10

# K = Strike price for the call option (Slightly above current price)
K = 260.00

# T = Time to expiration (in years)
T = 1.0

# r = Risk-free rate (Using 5% for US relative market)
r = 0.05

# σ (sigma) = Annualized Volatility calculated from 5-year data
sigma = 0.274401

# Number of simulations = 10,000 paths
M = 10000

# Time steps = Daily steps for one year
N = 252

if __name__ == "__main__":
    print("Simulation Parameters Updated:")
    print("------------------------------")
    print(f"S0 (Current Stock Price)  = ${S0}")
    print(f"K  (Strike Price)         = ${K}")
    print(f"T  (Time to Expiration)   = {T} year")
    print(f"r  (Risk-Free Rate)       = {r*100}%")
    print(f"σ  (Volatility)           = {sigma*100:.2f}%")
    print(f"M  (Number of Sims)       = {M}")
    print(f"N  (Time Steps)           = {N}")
