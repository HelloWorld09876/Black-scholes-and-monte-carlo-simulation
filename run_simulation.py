import numpy as np
import matplotlib.pyplot as plt
from simulation_config import S0, K, T, r, sigma, M, N

def run_monte_carlo():
    dt = T / N  # Time step
    
    # Initialize stock price paths
    # Rows: Simulations (M), Columns: Time steps (N + 1)
    paths = np.zeros((M, N + 1))
    paths[:, 0] = S0
    
    # Generate random shocks from standard normal distribution
    # We need M * N shocks
    shocks = np.random.standard_normal((M, N))
    
    # Calculate paths using Geometric Brownian Motion formula
    # S(t+dt) = S(t) * exp((r - 0.5 * sigma^2) * dt + sigma * sqrt(dt) * Z)
    for t in range(1, N + 1):
        paths[:, t] = paths[:, t-1] * np.exp(
            (r - 0.5 * sigma**2) * dt + 
            sigma * np.sqrt(dt) * shocks[:, t-1]
        )
    
    # Calculate payoff at maturity for a Call Option: max(S_T - K, 0)
    S_T = paths[:, -1]
    payoffs = np.maximum(S_T - K, 0)
    
    # Discount average payoff back to present value
    option_price = np.exp(-r * T) * np.mean(payoffs)
    
    # Standard error for confidence interval
    std_error = np.std(payoffs) / np.sqrt(M)
    
    print("Simulation Results:")
    print("-------------------")
    print(f"Option Price (Call): ${option_price:.4f}")
    print(f"Standard Error:      ${std_error:.4f}")
    print(f"95% Confidence Interval: [${option_price - 1.96*std_error:.4f}, ${option_price + 1.96*std_error:.4f}]")
    
    # Visualize a few paths
    plt.figure(figsize=(10, 6))
    plt.plot(paths[:50, :].T, linewidth=1, alpha=0.5)
    plt.axhline(K, color='red', linestyle='--', label=f'Strike Price (K=${K})')
    plt.title(f'Monte Carlo Simulation: 50/10,000 AAPL Price Paths over 1 Year')
    plt.xlabel('Days')
    plt.ylabel('Stock Price ($)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('simulation_paths.png')
    print("\nVisualization saved to 'simulation_paths.png'")
    
    # Distribution of final prices
    plt.figure(figsize=(10, 6))
    plt.hist(S_T, bins=50, edgecolor='black', alpha=0.7)
    plt.axvline(S0, color='blue', linestyle='--', label=f'Start Price (S0=${S0})')
    plt.axvline(K, color='red', linestyle='--', label=f'Strike Price (K=${K})')
    plt.title('Distribution of AAPL Stock Prices at Maturity (T=1 Year)')
    plt.xlabel('Price ($)')
    plt.ylabel('Frequency')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('price_distribution.png')
    print("Distribution plot saved to 'price_distribution.png'")

if __name__ == "__main__":
    run_monte_carlo()
