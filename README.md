# Binance Futures Trading Bot (Testnet)

A strictly typed, highly structured Python application for interacting with the Binance Futures Testnet (USDT-M). This repository acts as a reliable foundation for placing MARKET and LIMIT orders, demonstrating clean software engineering principles.

## Features

- **Clean Architecture:** Modules distinctly manage API interactions, logging, order creation, and CLI presentation.
- **Enhanced CLI:** An interactive mode leverages the `questionary` library for an intuitive terminal UX (can also be bypassed with standard CLI arguments).
- **Graceful Error Handling:** Deep exceptions from Binance and network errors are actively caught, digested, and uniformly logged.
- **Robust Logging:** Outputs to both the terminal and a permanent `bot_activity.log` file.

## Requirements

- Python 3.8+
- [Binance Futures Testnet Account](https://testnet.binancefuture.com/) API keys

## Setup Instructions

1. **Clone the project & go to directory**
```bash
cd trading_bot
```

2. **Set up a Virtual Environment (Optional but recommended)**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure Environment Variables**
Copy the sample environment file and provide your keys:
```bash
cp .env.example .env
```
Edit `.env` to insert your *Testnet* API Key and Secret:
```text
BINANCE_TESTNET_API_KEY=your_testnet_key
BINANCE_TESTNET_API_SECRET=your_testnet_secret
```

## How to Run the Bot

You have two ways to run the bot: Interactive Mode or CLI Argument Mode.

### 1. Interactive Mode (Enhanced UX)
Run the script without any arguments and answer the prompts:
```bash
python cli.py
```

### 2. CLI Argument Mode (Direct execution)
Pass your order details directly via flags. 

**MARKET Order Example:**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

**LIMIT Order Example:**
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 40000
```

## Output & Observation
A successful request will print the order details to your terminal in real-time. Additionally, a detailed record is saved inside `bot_activity.log` including:
- Time of execution
- Order payloads
- Resulting server statuses or specific string traces for any exception.

## Notes & Assumptions
- **Decimal Precision**: Users should handle Binance precision limits for quantities natively; the bot automatically casts user input correctly for submission.
- Operates exclusively on the Binance Futures **Testnet** endpoint (`https://testnet.binancefuture.com`). Do not insert mainnet keys.
