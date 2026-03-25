# Black-Scholes Monte Carlo Option Pricing

A Python implementation of the **Black-Scholes Monte Carlo** simulation for pricing European call options. This project fetches historical market data, calculates stock volatility, and estimates option values using stochastic modeling (Geometric Brownian Motion) compared against the theoretical Black-Scholes analytical formula.

## 🚀 Features

- **Data Acquisition**: Automatically downloads 5 years of historical stock data (e.g., AAPL) using `yfinance`.
- **Volatility Analysis**: Computes annualized historical volatility from log returns.
- **Monte Carlo Simulation**: Generates 10,000+ potential future price paths using Geometric Brownian Motion (GBM).
- **Analytical Comparison**: Calculates the "exact" Black-Scholes price using `scipy.stats`.
- **Visual Evidence**: Generates path visualizations and price distribution plots.

## 📊 Mathematical Basis

### Geometric Brownian Motion (GBM)
The stock price $S_t$ is modeled as a stochastic process:
$$S_{t+1} = S_t \times \exp\left[\left(r - 0.5\sigma^2\right)\Delta t + \sigma\sqrt{\Delta t}Z\right]$$
Where $Z$ is a random sample from a standard normal distribution.

### Black-Scholes Formula
$$C(S_0, t) = S_0 N(d_1) - K e^{-rT} N(d_2)$$

## 📦 Getting Started

### Prerequisites
- Python 3.10+
- `numpy`, `pandas`, `scipy`, `matplotlib`, `yfinance`

### Installation
```bash
pip install numpy pandas scipy matplotlib yfinance
```

### Usage

1. **Fetch Data**:
   ```bash
   python get_aapl_data.py
   ```
2. **Calculate Volatility**:
   ```bash
   python calculate_volatility.py
   ```
3. **Run Monte Carlo Simulation**:
   ```bash
   python run_simulation.py
   ```
4. **Calculate Analytical Price**:
   ```bash
   python calculate_analytical.py
   ```

## 📉 Results (Sample)

| Method | Price |
| :--- | :--- |
| **Monte Carlo (10k paths)** | **$30.74** |
| **Black-Scholes Analytical** | **$30.88** |
| **Convergence Difference** | **0.47%** |

## 🖼️ Visualizations

The simulation generates the following plots:
- `simulation_paths.png`: Visualizes representative stock price trajectories.
- `price_distribution.png`: Illustrates the log-normal distribution of final prices.

## 📄 License
MIT License.
