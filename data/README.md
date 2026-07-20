# Data Folder

This folder contains market data used by the trading bot.

## Data Format

The bot uses OHLCV candle data:

- timestamp
- open
- high
- low
- close
- volume

## Example File

btc_usdt_15m.csv

## Data Source

Market data can be downloaded using the data downloader script:

scripts/data_downloader.py

Run:

python scripts/data_downloader.py

The downloaded CSV file will be saved inside this folder.

## Note

Large market data files are not included in this repository.

Users should download their own market data before running the bot.
