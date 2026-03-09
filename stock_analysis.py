import pandas as pd
import json

# ----- Step 1: Load stock CSV data ----- #
input_csv = "stock_data.csv"
try:
    df = pd.read_csv(input_csv, parse_dates=["Date"])
    print(f"Loaded {len(df)} rows from {input_csv}")
except FileNotFoundError:
    print(f"File {input_csv} not found. Please provide a CSV with stock data.")
    exit()

# ----- Step 2: Calculate metrics ----- #
# Daily returns
df['DailyReturn'] = df['Close'].pct_change()  # percentage change from previous day

# 3-day moving average of closing prices
df['MA_3'] = df['Close'].rolling(window=3).mean()

# 5-day moving average of closing prices
df['MA_5'] = df['Close'].rolling(window=5).mean()

# Daily volatility (High - Low) / Open
df['Volatility'] = (df['High'] - df['Low']) / df['Open']

# Fill NaN values for first rows where rolling window cannot compute
df.fillna(0, inplace=True)

# ----- Step 3: Prepare output data ----- #
output_data = []
for _, row in df.iterrows():
    stock_entry = {
        "Date": row['Date'].strftime("%Y-%m-%d"),
        "Open": row['Open'],
        "High": row['High'],
        "Low": row['Low'],
        "Close": row['Close'],
        "Volume": row['Volume'],
        "DailyReturn": round(row['DailyReturn'], 4),
        "MA_3": round(row['MA_3'], 2),
        "MA_5": round(row['MA_5'], 2),
        "Volatility": round(row['Volatility'], 4)
    }
    output_data.append(stock_entry)

# ----- Step 4: Save results to JSON ----- #
output_json = "stock_analysis.json"
with open(output_json, 'w') as f:
    json.dump(output_data, f, indent=4)

print(f"Stock analysis results saved to {output_json}")
