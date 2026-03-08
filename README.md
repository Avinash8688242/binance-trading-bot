\# Binance Futures Testnet Trading Bot



This is a simple Python CLI trading bot that places MARKET and LIMIT orders on Binance Futures Testnet.



\## Setup



Install dependencies



pip install -r requirements.txt



\## Run Example



Market Order



python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001



Limit Order



python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

