import ccxt
import pandas as pd
import time
from datetime import datetime, timedelta


exchange = ccxt.binance({
    "enableRateLimit": True,
    "timeout": 30000
})


symbol = "BTC/USDT"
timeframe = "15m"

days = 730


since = exchange.parse8601(
    (datetime.utcnow() - timedelta(days=days)).isoformat()
)


all_candles = []


while True:
    try:
        candles = exchange.fetch_ohlcv(
            symbol,
            timeframe=timeframe,
            since=since,
            limit=1000
        )

        if not candles:
            break

        all_candles.extend(candles)

        since = candles[-1][0] + 1

        print(f"Downloaded: {len(all_candles)} candles")

        time.sleep(1)

        if len(candles) < 1000:
            break

    except Exception as error:
        print(error)
        time.sleep(5)


df = pd.DataFrame(
    all_candles,
    columns=[
        "timestamp",
        "open",
        "high",
        "low",
        "close",
        "volume"
    ]
)


df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    unit="ms"
)


df.to_csv(
    "data/btc_usdt_15m.csv",
    index=False
)


print("Finished!")
print(df.head())
print(f"Total candles: {len(df)}")
