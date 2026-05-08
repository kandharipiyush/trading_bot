# Binance Futures Trading Bot

## Features
- MARKET orders
- LIMIT orders
- BUY and SELL support
- Logging
- Error handling
- CLI interface

## Installation

pip install -r requirements.txt

## Run Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000