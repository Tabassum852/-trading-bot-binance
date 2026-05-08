# 🤖 Trading Bot — Binance Futures Testnet

A clean Python CLI application for placing orders on the Binance Futures Testnet (USDT-M).

---

## 📁 Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance REST API wrapper
│   ├── orders.py          # Order placement logic + output formatting
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Structured logging setup
├── logs/
│   └── trading_bot_YYYYMMDD.log
├── cli.py                 # CLI entry point (argparse)
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

### 1. Clone / Download the project

```bash
git clone https://github.com/YOUR_USERNAME/trading-bot.git
cd trading-bot
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Get Binance Futures Testnet API Keys

1. Go to [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Log in with GitHub
3. Scroll to the bottom → click **API Key** tab
4. Click **Generate** → copy both keys

### 5. Set API credentials

**Option A — Environment variables (recommended):**

```bash
# Windows (Command Prompt)
set BINANCE_API_KEY=your_api_key_here
set BINANCE_API_SECRET=your_api_secret_here

# Windows (PowerShell)
$env:BINANCE_API_KEY="your_api_key_here"
$env:BINANCE_API_SECRET="your_api_secret_here"
```

**Option B — Enter when prompted:**

If no env vars are set, the bot will ask for your keys at runtime.

---

## 🚀 How to Run

### Market Order (BUY)

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Market Order (SELL)

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.01
```

### Limit Order (BUY)

```bash
python cli.py --symbol ETHUSDT --side BUY --type LIMIT --quantity 0.1 --price 2000
```

### Limit Order (SELL)

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 65000
```

### Stop-Market Order (Bonus)

```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.01 --price 80000
```

---

## 📋 Sample Output

```
🤖 Binance Futures Testnet Trading Bot
----------------------------------------

  ⚠️  Warning: Proceeding with symbol validation...

==================================================
  📋  ORDER REQUEST SUMMARY
==================================================
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.01
==================================================

  Confirm order? (yes/no): yes

🔗 Checking connection to Binance Testnet...
✅ Connected!

==================================================
  ✅  ORDER RESPONSE
==================================================
  Order ID   : 3278910234
  Symbol     : BTCUSDT
  Status     : FILLED
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.01
  Executed   : 0.01
  Avg Price  : 62345.10
==================================================

  🎉 Order placed successfully!
```

---

## 📝 Logging

Logs are written to `logs/trading_bot_YYYYMMDD.log` automatically.

Each log entry includes:
- Timestamp
- Log level (DEBUG / INFO / ERROR)
- Module name
- Full API request parameters
- Full API response (truncated for safety)
- Errors with context

---

## ✅ Assumptions

- Only USDT-M Futures Testnet is supported (not Spot or COIN-M)
- `STOP_MARKET` uses `--price` as the stop trigger price
- Minimum quantity depends on the symbol (Binance enforces this server-side)
- Testnet may reset periodically — regenerate API keys if you get auth errors
- Internet connection required; no offline/mock mode

---

## 🧰 Dependencies

| Package    | Purpose                        |
|------------|-------------------------------|
| `requests` | HTTP calls to Binance REST API |

No external trading libraries used — pure REST calls with HMAC-SHA256 signing.
