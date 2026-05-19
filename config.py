"""
Investment Agent Configuration
================================
Warren Buffett & Charlie Munger Philosophy for Indian Markets

"Price is what you pay. Value is what you get." — Warren Buffett
"Invert, always invert." — Charlie Munger
"""

import os
from pathlib import Path

# ─────────────────────────────────────────────
# PROJECT PATHS
# ─────────────────────────────────────────────
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
CHARTS_DIR = BASE_DIR / "charts"

# Create directories if they don't exist
DATA_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)
CHARTS_DIR.mkdir(exist_ok=True)

# Portfolio file
PORTFOLIO_FILE = DATA_DIR / "paper_portfolio.json"
TRADES_LOG_FILE = DATA_DIR / "trades_log.json"
WATCHLIST_FILE = DATA_DIR / "watchlist.json"

# ─────────────────────────────────────────────
# PAPER TRADING SETTINGS
# ─────────────────────────────────────────────
INITIAL_CAPITAL_INR = 25000          # ₹25,000 starting paper capital
CURRENCY = "INR"
CURRENCY_SYMBOL = "₹"
BROKERAGE_FEE_PERCENT = 0.03         # Zerodha: 0.03% or ₹20 max per order
STT_DELIVERY = 0.1                   # Securities Transaction Tax (delivery): 0.1%
STT_INTRADAY = 0.025                 # STT intraday: 0.025%
EXCHANGE_TXN_CHARGES = 0.00325       # NSE transaction charges
SEBI_CHARGES = 0.0001                # SEBI regulatory fee
GST_RATE = 18                        # GST on brokerage: 18%
STAMP_DUTY = 0.015                   # Stamp duty on buy: 0.015%

# ─────────────────────────────────────────────
# INDIAN MARKET INDICES (yfinance symbols)
# ─────────────────────────────────────────────
NIFTY_50 = "^NSEI"
SENSEX = "^BSESN"
NIFTY_BANK = "^NSEBANK"
NIFTY_IT = "^CNXIT"
NIFTY_MIDCAP = "NIFTY_MID_SELECT.NS"
NIFTY_SMALLCAP = "^NSMIDCP"

# ─────────────────────────────────────────────
# RECOMMENDED ETFs FOR BEGINNERS (Indian Market)
# Buffett's top recommendation: Low-cost index funds
# ─────────────────────────────────────────────
BEGINNER_ETFS = {
    "NIFTYBEES.NS":   "Nippon India ETF Nifty 50 - Tracks Nifty 50 (★ TOP PICK)",
    "JUNIORBEES.NS":  "Nippon India ETF Junior - Nifty Next 50",
    "BANKBEES.NS":    "Nippon India ETF Bank - Nifty Bank",
    "GOLDBEES.NS":    "Nippon India ETF Gold - Gold price tracker",
    "ITBEES.NS":      "Nippon India ETF IT - IT Sector",
    "HNGSNGBEES.NS":  "Nippon India ETF Hang Seng - International",
    "MOM100.NS":      "Motilal Oswal Nasdaq 100 ETF - US Tech exposure",
    "SETFNN50.NS":    "SBI Nifty Next 50 ETF",
    "CPSEETF.NS":     "CPSE ETF - Public sector enterprises",
}

# ─────────────────────────────────────────────
# NIFTY 50 STOCKS (for analysis)
# ─────────────────────────────────────────────
NIFTY_50_STOCKS = [
    "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS",
    "HINDUNILVR.NS", "ITC.NS", "SBIN.NS", "BHARTIARTL.NS", "KOTAKBANK.NS",
    "LT.NS", "AXISBANK.NS", "ASIANPAINT.NS", "MARUTI.NS", "TITAN.NS",
    "SUNPHARMA.NS", "ULTRACEMCO.NS", "BAJFINANCE.NS", "WIPRO.NS", "HCLTECH.NS",
    "NTPC.NS", "POWERGRID.NS", "TECHM.NS", "NESTLEIND.NS", "ADANIENT.NS",
    "ADANIPORTS.NS", "ONGC.NS", "JSWSTEEL.NS", "TATAMOTORS.NS", "TATASTEEL.NS",
    "BAJAJFINSV.NS", "DIVISLAB.NS", "BPCL.NS", "CIPLA.NS", "EICHERMOT.NS",
    "HINDALCO.NS", "COALINDIA.NS", "UPL.NS", "BRITANNIA.NS", "HEROMOTOCO.NS",
    "SBILIFE.NS", "HDFCLIFE.NS", "INDUSINDBK.NS", "M&M.NS", "GRASIM.NS",
    "DRREDDY.NS", "APOLLOHOSP.NS", "BAJAJ-AUTO.NS", "TATACONSUM.NS", "LTF.NS"
]

# ─────────────────────────────────────────────
# TECHNICAL ANALYSIS SETTINGS
# ─────────────────────────────────────────────
TA_CONFIG = {
    # Moving averages
    "SMA_SHORT": 20,
    "SMA_MEDIUM": 50,
    "SMA_LONG": 200,
    "EMA_SHORT": 12,
    "EMA_LONG": 26,

    # Momentum indicators
    "RSI_PERIOD": 14,
    "RSI_OVERSOLD": 30,
    "RSI_OVERBOUGHT": 70,

    # MACD
    "MACD_FAST": 12,
    "MACD_SLOW": 26,
    "MACD_SIGNAL": 9,

    # Bollinger Bands
    "BB_PERIOD": 20,
    "BB_STD": 2,

    # Volume
    "VOLUME_MA_PERIOD": 20,

    # ATR for volatility
    "ATR_PERIOD": 14,

    # Default lookback period
    "DEFAULT_PERIOD": "1y",
    "CHART_PERIOD": "6mo",
}

# ─────────────────────────────────────────────
# FUNDAMENTAL ANALYSIS THRESHOLDS (Buffett criteria)
# ─────────────────────────────────────────────
FUNDAMENTAL_CONFIG = {
    # Valuation
    "PE_MAX_VALUE": 25,              # Max P/E for value investing
    "PE_MARKET_AVG": 20,             # Indian market average P/E
    "PB_MAX_VALUE": 3.0,             # Max P/B ratio
    "PB_UNDERVALUED": 1.0,           # P/B below 1 = potentially undervalued

    # Profitability
    "ROE_MIN": 15,                   # Minimum ROE % (Buffett prefers >15%)
    "ROCE_MIN": 12,                  # Minimum ROCE %
    "NET_MARGIN_MIN": 10,            # Minimum net profit margin %

    # Growth
    "EPS_GROWTH_MIN": 10,            # Minimum EPS growth % (5-yr)
    "REVENUE_GROWTH_MIN": 8,         # Minimum revenue growth % (5-yr)

    # Financial health
    "DEBT_EQUITY_MAX": 0.5,          # Max debt/equity ratio
    "CURRENT_RATIO_MIN": 1.5,        # Min current ratio

    # Dividend
    "DIVIDEND_YIELD_MIN": 1.0,       # Min dividend yield % for dividend investing

    # Score weights (for composite scoring)
    "WEIGHTS": {
        "valuation": 0.30,
        "profitability": 0.25,
        "growth": 0.25,
        "financial_health": 0.20,
    }
}

# ─────────────────────────────────────────────
# RISK MANAGEMENT
# ─────────────────────────────────────────────
RISK_CONFIG = {
    "MAX_POSITION_SIZE_PCT": 20,     # Max % of portfolio in single stock
    "MAX_SECTOR_EXPOSURE_PCT": 35,   # Max % in single sector
    "STOP_LOSS_PCT": 15,             # Default stop-loss percentage
    "MIN_DIVERSIFICATION": 5,        # Minimum number of holdings
    "KELLY_FRACTION": 0.25,          # Kelly criterion fraction (conservative)
    "VOLATILITY_WINDOW": 252,        # Trading days for annual volatility
}

# ─────────────────────────────────────────────
# SIP / DCA SETTINGS
# ─────────────────────────────────────────────
SIP_CONFIG = {
    "MIN_SIP_AMOUNT": 500,           # Minimum SIP amount ₹
    "SIP_DATES": [1, 5, 10, 15, 25], # Recommended SIP dates
    "EXPECTED_ANNUAL_RETURN": 12,    # Conservative estimate for Nifty 50 SIP
    "INFLATION_RATE": 6,             # Indian inflation estimate
    "LONG_TERM_YEARS": 10,           # Minimum recommended investment horizon
}

# ─────────────────────────────────────────────
# BUFFETT/MUNGER INVESTMENT PRINCIPLES
# ─────────────────────────────────────────────
BUFFETT_PRINCIPLES = [
    "Rule No. 1: Never lose money. Rule No. 2: Never forget Rule No. 1.",
    "It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price.",
    "Our favourite holding period is forever.",
    "Be fearful when others are greedy, and greedy when others are fearful.",
    "Price is what you pay. Value is what you get.",
    "The stock market is a device for transferring money from the impatient to the patient.",
    "Risk comes from not knowing what you're doing.",
    "Diversification is protection against ignorance. It makes little sense if you know what you're doing.",
    "Time is the friend of the wonderful business, the enemy of the mediocre.",
    "The best investment you can make is in yourself.",
]

MUNGER_PRINCIPLES = [
    "Invert, always invert.",
    "Show me the incentive and I'll show you the outcome.",
    "It is not supposed to be easy. Anyone who finds it easy is stupid.",
    "I have nothing to add.",
    "The best thing a human being can do is to help another human being know more.",
    "All I want to know is where I'm going to die, so I'll never go there.",
    "Wisdom acquisition is a moral duty.",
    "Knowing what you don't know is more useful than being brilliant.",
    "Three rules for a career: Don't sell anything you wouldn't buy yourself. Don't work for anyone you don't respect. Work only with people you enjoy.",
    "To get what you want, you have to deserve what you want.",
]

# ─────────────────────────────────────────────
# DISPLAY SETTINGS
# ─────────────────────────────────────────────
DISPLAY_CONFIG = {
    "TERMINAL_WIDTH": 100,
    "DATE_FORMAT": "%d-%b-%Y",
    "DATETIME_FORMAT": "%d-%b-%Y %H:%M",
    "DECIMAL_PLACES": 2,
}

# Market hours (IST)
MARKET_OPEN_TIME = "09:15"
MARKET_CLOSE_TIME = "15:30"
MARKET_TIMEZONE = "Asia/Kolkata"

VERSION = "1.0.0"
AGENT_NAME = "Buffett-Munger Investment Agent"
AGENT_TAGLINE = "Wisdom-Driven Investing for Indian Markets"
