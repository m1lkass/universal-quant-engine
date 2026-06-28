import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("="*50)
print("   🌍 UNIVERSAL MULTI-ASSET QUANT ENGINE 🌍")
print("="*50)

# 1. Dynamic Inputs for Asset and Strategy
ticker = input("Enter Asset Ticker (e.g., GC=F, BTC-USD, AAPL, NVDA): ").upper().strip()
fast_window = int(input("Enter Fast Moving Average window (e.g., 20): "))
slow_window = int(input("Enter Slow Moving Average window (e.g., 100): "))
vol_window = int(input("Enter Volume Moving Average window (e.g., 20): "))

print(f"\n⏳ Downloading live market matrix for {ticker} over past 5 years...")

# Use a try/except block to handle typos in the ticker name gracefully
try:
    gold_data = yf.download(ticker, period="5y", interval="1d")
    if gold_data.empty:
        raise ValueError("No data found. Check the ticker symbol.")
        
    gold_data.columns = gold_data.columns.get_level_values(0)

    # 2. Variable Calculations
    gold_data['Fast_MA'] = gold_data['Close'].rolling(window=fast_window).mean()
    gold_data['Slow_MA'] = gold_data['Close'].rolling(window=slow_window).mean()
    gold_data['Avg_Volume'] = gold_data['Volume'].rolling(window=vol_window).mean()

    # 3. Multi-Variable 'OR' Logic Gate
    condition_trend = gold_data['Fast_MA'] > gold_data['Slow_MA']
    condition_volume = gold_data['Volume'] > gold_data['Avg_Volume']
    gold_data['Position'] = np.where(condition_trend | condition_volume, 1, 0)

    # 4. Compounding Math Engine
    gold_data['Market_Returns'] = gold_data['Close'].pct_change()
    gold_data['Strategy_Returns'] = gold_data['Market_Returns'] * gold_data['Position'].shift(1)

    gold_data['Market_Growth_Timeline'] = (1 + gold_data['Market_Returns'].fillna(0)).cumprod() - 1
    gold_data['Strategy_Growth_Timeline'] = (1 + gold_data['Strategy_Returns'].fillna(0)).cumprod() - 1

    gold_data['Market_Growth_Timeline'] *= 100
    gold_data['Strategy_Growth_Timeline'] *= 100

    final_market = gold_data['Market_Growth_Timeline'].iloc[-1]
    final_strategy = gold_data['Strategy_Growth_Timeline'].iloc[-1]

    print("\n" + "="*50)
    print(f"       📊 RESULTS FOR {ticker} 📊")
    print("="*50)
    print(f"Buy & Hold Growth:        {final_market:.1f}%")
    print(f"Your Strategy Growth:      {final_strategy:.1f}%")
    print("="*50 + "\n")

    # 5. Dynamic Chart Generator
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), gridspec_kw={'height_ratios': [2, 1]})

    ax1.plot(gold_data.index, gold_data['Market_Growth_Timeline'], label=f'Buy & Hold {ticker}', color='gray', alpha=0.6)
    ax1.plot(gold_data.index, gold_data['Strategy_Growth_Timeline'], label='Quant Strategy', color='blue', linewidth=2)
    ax1.set_title(f"Universal Strategy Engine: Asset [{ticker}]", fontsize=12, fontweight='bold')
    ax1.set_ylabel("Total Return Growth (%)")
    ax1.grid(True, linestyle='--', alpha=0.5)
    ax1.legend(loc='upper left')

    ax2.bar(gold_data.index, gold_data['Volume'], label='Daily Volume', color='lightgray', alpha=0.5)
    ax2.plot(gold_data.index, gold_data['Avg_Volume'], label='Avg Volume', color='orange', linewidth=1.5)
    ax2.set_ylabel("Volume")
    ax2.set_xlabel("Date")
    ax2.grid(True, linestyle='--', alpha=0.3)
    ax2.legend(loc='upper left')

    plt.tight_layout()
    plt.show()

except Exception as e:
    print(f"\n❌ Error processing asset '{ticker}': {e}")
    print("Please ensure you are using a valid Yahoo Finance ticker symbol.")