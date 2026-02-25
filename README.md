# Binance Futures Testnet Trading Bot

A structured Python trading bot for placing orders on Binance USDT-M Futures Testnet.

---

## Features

- Market Orders
- Limit Orders
- Stop-Limit Orders (Bonus)
- BUY and SELL support
- CLI-based input (argparse)
- Symbol validation via exchange info
- Precision handling (tick size & step size)
- Retry logic for API/network failures
- Structured logging to file
- Clean modular architecture

---

## Architecture

```
trading_bot/
│
├── bot/
│   ├── client.py          # Binance API wrapper
│   ├── orders.py          # Order execution logic
│   ├── validators.py      # Input & precision validation
│   ├── logging_config.py  # Logging setup
│
├── logs/
│   └── trading.log
│
├── cli.py                 # CLI entry point
├── requirements.txt
└── README.md
```

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone <your-repo-url>
cd trading_bot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Create `.env` File

```
BINANCE_API_KEY=your_testnet_key
BINANCE_API_SECRET=your_testnet_secret
```

Generate API keys from:

https://testnet.binancefuture.com

Enable:
- Reading
- Futures Trading

---

## How to Run

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

### Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 80000
```

### Stop-Limit Order (Bonus)

```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP --quantity 0.002 --price 61000 --stop-price 60500
```

---

## Logging

Logs are stored in:

```
logs/trading.log
```

Includes:
- API request details
- API responses
- Errors and retries

---

## Assumptions

- Binance Futures Testnet minimum notional is 100 USDT.
- Precision is adjusted automatically using exchange filters.
- Immediate order status may require a follow-up query.

---

## Requirements

- Python 3.9+
- python-binance
- python-dotenv
- colorama

Install via:

```bash
pip install -r requirements.txt
```