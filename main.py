import pandas as pd

from indicators.ema import calculate_ema
from indicators.rsi import calculate_rsi
from indicators.atr import calculate_atr
from indicators.macd import calculate_macd

from strategies.ema_rsi_macd_atr_strategy import ema_rsi_macd_atr_strategy

from risk.risk_manager import (
    calculate_stop_loss,
    calculate_take_profit
)

from backtester.backtest_engine import run_backtest


# Load Data

df = pd.read_csv("data/btc_usdt_15m.csv")

print("Data loaded:")
print(df.head())


# Prepare OHLC Data

close = df["close"].tolist()
high = df["high"].tolist()
low = df["low"].tolist()


# Calculate Indicators

df["ema"] = calculate_ema(
    close,
    period=200
)


rsi_values = calculate_rsi(
    close,
    period=14
)
df["rsi"] = [None] * (len(df) - len(rsi_values)) + rsi_values


atr_values = calculate_atr(
    close,
    high,
    low,
    period=14
)


macd, macd_signal, macd_hist = calculate_macd(
    close
)

df["macd"] = macd
df["macd_signal"] = macd_signal
df["macd_hist"] = macd_hist



# Align Indicator Data

min_length = min(
    len(df),
    len(df["ema"]),
    len(df["rsi"]),
    len(atr_values),
    len(df["macd"]),
    len(df["macd_signal"]),
    len(df["macd_hist"])
)


df = df.iloc[:min_length].copy()

df["atr"] = atr_values[:min_length]

df.dropna(inplace=True)

df.reset_index(drop=True, inplace=True)

print("Indicators completed")



# Strategy

df = ema_rsi_macd_atr_strategy(df)

print("\nSignals:")
print(df["signal"].value_counts())



# Risk Management

df["stop_loss"] = None
df["take_profit"] = None


for i in range(len(df)):

    signal = df["signal"].iloc[i]

    entry = df["close"].iloc[i]

    atr = df["atr"].iloc[i]


    if signal == "BUY":

        df.loc[i, "stop_loss"] = calculate_stop_loss(
            entry,
            atr,
            2,
            "BUY"
        )

        df.loc[i, "take_profit"] = calculate_take_profit(
            entry,
            atr,
            4,
            "BUY"
        )


    elif signal == "SELL":

        df.loc[i, "stop_loss"] = calculate_stop_loss(
            entry,
            atr,
            2,
            "SELL"
        )

        df.loc[i, "take_profit"] = calculate_take_profit(
            entry,
            atr,
            4,
            "SELL"
        )


print("Risk management completed")

print(df[["signal", "close", "atr", "stop_loss", "take_profit"]].head(20))

# Backtest

final_balance, trades = run_backtest(
    df,
    initial_balance=50
)



# Results

print("\n========== RESULTS ==========")

print("Starting Balance: $50")

print("Final Balance:", final_balance)

print("\nTrades:")
print(trades)

print("\nTotal Trades:")
print(len(trades))