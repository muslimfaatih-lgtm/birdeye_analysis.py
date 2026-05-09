import pandas as pd
import numpy as np

# Calculates the "Sharpe Ratio" - pure math/stats for finance
def analyze_asset_efficiency(prices, risk_free_rate=0.02):
    returns = pd.Series(prices).pct_change().dropna()
    avg_return = returns.mean()
    std_dev = returns.std()
    
    # Formula: (Mean Return - Risk Free Rate) / Standard Deviation
    sharpe_ratio = (avg_return - risk_free_rate) / std_dev
    return f"Sharpe Ratio: {sharpe_ratio:.2f}"

print("Birdeye Statistical Model Ready")
