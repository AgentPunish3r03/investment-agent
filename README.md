# 🇮🇳 Indian Investment Agent
### Inspired by Warren Buffett & Charlie Munger — Built for Indian Markets (NSE / BSE)

> *"Rule No. 1: Never lose money. Rule No. 2: Never forget Rule No. 1."* — Warren Buffett

A comprehensive, automated investment assistant for Indian retail investors. Covers **33 investment
techniques**, live NSE/BSE market data, technical & fundamental analysis, paper trading with
Zerodha-accurate transaction costs, SIP projections, risk management, and a full 25-option
CLI menu — all in Python.

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.8 or higher
- Internet connection (for live market data via yfinance)

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the agent
```bash
python investment_agent.py
```

That's it. The agent opens with a live portfolio summary and the full menu.

---

## 📁 Project Structure

```
Investment Agent/
├── investment_agent.py          ← Main CLI (25-option menu system)
├── config.py                    ← All settings, thresholds, symbols
├── requirements.txt             ← Python dependencies
├── README.md                    ← This file
├── Investment_Playbook.docx     ← Comprehensive 60+ page strategy guide
├── modules/
│   ├── __init__.py
│   ├── knowledge_base.py        ← 33 investment techniques encyclopedia
│   ├── market_research.py       ← NSE/BSE live data, SIP calculator
│   ├── technical_analysis.py    ← RSI, MACD, Bollinger Bands, MA, ATR
│   ├── fundamental_analysis.py  ← P/E, P/B, ROE, DCF, moat scoring
│   ├── strategy_engine.py       ← Beginner plan generator, strategy explainer
│   ├── risk_manager.py          ← Position sizing, Kelly criterion, checklists
│   └── portfolio_manager.py     ← Paper trading with Zerodha transaction costs
└── data/                        ← Auto-created; stores portfolio JSON
    ├── paper_portfolio.json
    ├── trades_log.json
    └── watchlist.json
```

---

## 🗂️ Full Menu Reference

### 📊 Market Research
| # | Option | Description |
|---|--------|-------------|
| 1 | Market Overview | Live Nifty 50, Sensex, BankNifty + top 5 gainers/losers |
| 2 | Research a Stock | Full report: fundamentals + technicals + news for any symbol |
| 3 | ETF Overview | All beginner ETFs with prices and volumes |
| 4 | Sector Analysis | Monthly performance across 8 NSE sectors |
| 5 | Compare Stocks | Normalised performance chart of 2–5 stocks |

### 📈 Technical & Fundamental Analysis
| # | Option | Description |
|---|--------|-------------|
| 6 | Technical Analysis | RSI, MACD, Bollinger Bands, MA crossovers, 0–100 Technical Score |
| 7 | Fundamental Analysis | P/E, P/B, ROE, D/E, moat score, Buffett Scorecard |
| 8 | 52-Week Scanner | Stocks near 52-week highs and lows |

### 🎯 Investment Planning
| # | Option | Description |
|---|--------|-------------|
| 9 | Investment Plan | Personalised asset allocation by age/risk/goal |
| 10 | SIP Calculator | Project SIP growth with optional step-up over 1–30 years |
| 11 | Strategy Encyclopedia | All 33 investment techniques explained with India notes |
| 12 | Value Screen | Screener.in compatible query for Buffett-style stocks |
| 13 | Mental Models | Munger's 10 mental models applied to Indian investing |
| 14 | Beginner Roadmap | Your 12-month learning and investment action plan |

### 💼 Paper Trading Portfolio
| # | Option | Description |
|---|--------|-------------|
| 15 | View Portfolio | Live P&L with current prices fetched in real time |
| 16 | Buy Stock | Simulate a buy with Zerodha-accurate transaction costs |
| 17 | Sell Stock | Simulate a sell with LTCG/STCG tax calculation |
| 18 | Trade History | View all trades with timestamps and P&L |
| 19 | Manage Watchlist | Add stocks with target prices and investment thesis |

### ⚠️ Risk Management
| # | Option | Description |
|---|--------|-------------|
| 20 | Portfolio Risk Assessment | Risk score, sector concentration, weighted beta |
| 21 | Rebalancing Calculator | Exact trades needed to restore target allocation |
| 22 | Transaction Costs | Zerodha cost breakdown for any trade size |
| 23 | Pre-Investment Checklist | Buffett 6-point go/no-go checklist for any stock |
| 24 | DCF Calculator | Discounted Cash Flow intrinsic value estimator |
| 25 | Reset Portfolio | Reset paper portfolio to ₹25,000 starting capital |

---

## 💡 Key Features

### Paper Trading with Real Costs
The paper portfolio starts with **₹25,000** and applies Zerodha's exact fee structure:

| Cost Component | Rate |
|---------------|------|
| Brokerage (Delivery) | ₹0 |
| STT (sell side) | 0.1% |
| Exchange Charges | 0.00325% per side |
| SEBI Charges | 0.0001% per side |
| Stamp Duty (buy side) | 0.015% |
| GST | 18% on brokerage + exchange + SEBI |

### Technical Score (0–100)
Combines 7 indicators into a single signal:
- **RSI** (Relative Strength Index, period 14)
- **MACD** (12/26/9 EMA crossover)
- **Bollinger Bands** (20-period, 2σ)
- **Moving Averages** (SMA 50 / SMA 200 — golden/death cross)
- **Volume Analysis** (OBV trend, volume ratio)
- **ATR** (volatility, used for stop-loss)
- **Pivot Points** (R1/R2/S1/S2 support & resistance)

### Fundamental Score (0–100)
Four weighted categories:
- **Valuation** (30%): P/E, P/B analysis
- **Profitability** (25%): ROE, profit margins
- **Growth** (25%): Revenue growth
- **Financial Health** (20%): D/E, current ratio, free cash flow

---

## 📊 Investment Techniques Covered

The agent's knowledge base covers all major investment approaches:

| Category | Techniques |
|----------|-----------|
| Capital Preservation | Cash Equivalents, Fixed Income |
| Core Investing | Stocks, Mutual Funds, ETFs, Index Funds, Balanced Funds |
| Strategy | Buy & Hold, DCA/SIP, Asset Allocation, Diversification |
| Analysis-Based | Value, Growth, Momentum, Dividend, Sector Investing |
| Passive | Passive Investing, Direct Indexing |
| Advanced (Experts Only) | Options, Futures, Forex, Short Selling, Day Trading |
| Alternative | Real Estate/REITs, Gold/SGBs, Commodities, Private Equity |
| Planning | Tax-Efficient Investing, Micro-Investing, Hedge Fund Strategies |

---

## 🇮🇳 India-Specific Knowledge

- **NSE symbols**: `.NS` suffix (e.g., `TCS.NS`, `RELIANCE.NS`)
- **BSE symbols**: `.BO` suffix (e.g., `TCS.BO`)
- **Zerodha/Groww** brokerage ecosystem natively supported
- **Tax framework**: LTCG (10% above ₹1L), STCG (15%), 80C/ELSS/PPF/NPS planning
- **Indian instruments**: Nifty 50, Nifty Next 50, SGBs, ELSS, PPF, NPS, REITs
- **Top ETFs**: NIFTYBEES, JUNIORBEES, GOLDBEES, N100, LIQUIDBEES
- **All 50 Nifty 50 stocks** pre-loaded with NSE symbols

---

## ⚙️ Configuration

Edit `config.py` to customise:

```python
PAPER_TRADING_INITIAL_CAPITAL = 25000   # Starting capital (₹)
CURRENCY_SYMBOL = "₹"

RISK_CONFIG = {
    'MAX_POSITION_SIZE_PCT': 20,         # Max % of portfolio in 1 stock
    'MAX_SECTOR_EXPOSURE_PCT': 35,       # Max % in 1 sector
    'STOP_LOSS_PCT': 15,                 # Default stop-loss %
    'MIN_DIVERSIFICATION': 5,           # Minimum number of holdings
    'KELLY_FRACTION': 0.25,             # Conservative Kelly (quarter Kelly)
}

FUNDAMENTAL_CONFIG = {
    'PE_MAX': 25,                        # Buffett's max P/E threshold
    'ROE_MIN': 15,                       # Minimum ROE % (Buffett's rule)
    'DE_MAX': 0.5,                       # Maximum debt-to-equity ratio
}
```

---

## 📖 The Investment Playbook

Open `Investment_Playbook.docx` for the comprehensive 60+ page guide covering:
- Buffett-Munger philosophy applied to Indian markets
- All 33 techniques with pros/cons tables, India-specific notes, and beginner actions
- Month-by-month 12-month beginner roadmap
- SIP growth projections table (₹500 to ₹20,000/month × 5–30 years)
- Technical and fundamental analysis guides
- Risk management framework with position sizing rules
- Indian tax planning (LTCG/STCG/80C/PPF/NPS)
- Pre-investment checklists
- NSE symbol reference and ETF guide

---

## ⚠️ Disclaimer

This software is for **educational and paper trading purposes only**. It does **not** constitute
financial advice. Past market performance is not indicative of future results. All investments
involve risk, including possible loss of principal. Consult a **SEBI-registered investment advisor**
before making real investment decisions.

---

## 🙏 Philosophy

> *"The best investment you can make is in yourself."* — Warren Buffett

> *"All I want to know is where I'm going to die, so I'll never go there."* — Charlie Munger
