# Stock Market Analysis Project

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


sns.set_style("whitegrid")

# Load Dataset

df = pd.read_csv("data/Apple Stock.csv")


print("First 5 Rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistical Summary:")
print(df.describe())

# Convert Date

df['Date'] = pd.to_datetime(df['Date'])

# Closing Price Trend

plt.figure(figsize=(12,6))

plt.plot(df['Date'], df['Close'])

plt.title("Apple Stock Closing Price")

plt.xlabel("Date")

plt.ylabel("Close Price")

plt.savefig("images/closing_price.png")

plt.show()

# Trading Volume Trend

plt.figure(figsize=(12,6))

plt.plot(df['Date'], df['Volume'])

plt.title("Trading Volume Over Time")

plt.xlabel("Date")

plt.ylabel("Volume")

plt.savefig("images/volume_trend.png")

plt.show()

# Moving Average

df['MA50'] = df['Close'].rolling(window=50).mean()

plt.figure(figsize=(12,6))

plt.plot(df['Date'], df['Close'], label='Close Price')

plt.plot(df['Date'], df['MA50'], label='50-Day MA')

plt.legend()

plt.title("Moving Average Analysis")

plt.savefig("images/moving_average.png")

plt.show()

# Daily Returns

df['Daily Return'] = df['Close'].pct_change()

plt.figure(figsize=(10,5))

sns.histplot(df['Daily Return'].dropna(), bins=50)

plt.title("Daily Return Distribution")

plt.savefig("images/daily_return.png")

plt.show()

# Correlation Heatmap

numeric_df = df.select_dtypes(include=np.number)

plt.figure(figsize=(10,6))

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Heatmap")

plt.savefig("images/heatmap.png")

plt.show()

# Insights

print("\n========== KEY INSIGHTS ==========")

print("1. Apple stock shows long-term growth trend.")

print("2. Trading volume fluctuates significantly.")

print("3. Moving average smooths short-term fluctuations.")

print("4. Daily returns indicate market volatility.")

print("5. Stock prices and volume show correlations.")

print("\nStock Market Analysis Completed Successfully!")