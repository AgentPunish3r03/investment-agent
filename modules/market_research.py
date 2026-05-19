"""
Market Research Engine
=======================
NSE/BSE market data, stock research, sector analysis.

"The most important thing to do if you find yourself in a hole is to stop digging." — Warren Buffett
"All I want to know is where I'm going to die so I'll never go there." — Charlie Munger
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import warnings
warnings.filterwarnings('ignore')

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.text import Text
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False

from config import (NIFTY_50_STOCKS, NIFTY_50, SENSEX, NIFTY_BANK,
                    BEGINNER_ETFS, CURRENCY_SYMBOL, DISPLAY_CONFIG)

console = Console() if RICH_AVAILABLE else None


class MarketResearch:
    """NSE/BSE market research and data analysis engine."""

    def __init__(self):
        self.cache: Dict = {}
        self.cache_expiry = 300  # 5 minutes cache

    # ─────────────────────────────────────────────────────
    # MARKET OVERVIEW
    # ─────────────────────────────────────────────────────

    def get_market_overview(self) -> Dict:
        """Get Indian market indices overview."""
        indices = {
            "NIFTY 50": NIFTY_50,
            "SENSEX": SENSEX,
            "NIFTY BANK": NIFTY_BANK,
        }

        results = {}
        for name, symbol in indices.items():
            try:
                ticker = yf.Ticker(symbol)
                hist = ticker.history(period="5d")
                if not hist.empty:
                    current = hist['Close'].iloc[-1]
                    prev = hist['Close'].iloc[-2] if len(hist) > 1 else current
                    change = current - prev
                    change_pct = (change / prev) * 100
                    results[name] = {
                        "symbol": symbol,
                        "current": round(current, 2),
                        "change": round(change, 2),
                        "change_pct": round(change_pct, 2),
                        "direction": "▲" if change >= 0 else "▼",
                        "52w_high": round(hist['High'].max(), 2),
                        "52w_low": round(hist['Low'].min(), 2),
                    }
            except Exception as e:
                results[name] = {"error": str(e)}

        return results

    def print_market_overview(self):
        """Print a formatted market overview."""
        print("\n" + "="*70)
        print("  📈  INDIAN MARKET OVERVIEW  (NSE/BSE)")
        print("="*70)
        data = self.get_market_overview()
        for name, info in data.items():
            if "error" not in info:
                direction = info['direction']
                color_start = "\033[92m" if info['change'] >= 0 else "\033[91m"
                color_end = "\033[0m"
                print(f"  {name:<15} {CURRENCY_SYMBOL}{info['current']:>10,.2f}  "
                      f"{color_start}{direction} {abs(info['change_pct']):.2f}%{color_end}")
        print("="*70)

    # ─────────────────────────────────────────────────────
    # STOCK DATA FETCHING
    # ─────────────────────────────────────────────────────

    def get_stock_data(self, symbol: str, period: str = "1y") -> Optional[pd.DataFrame]:
        """
        Fetch historical OHLCV data for a stock.
        symbol: NSE symbol with .NS suffix (e.g., 'RELIANCE.NS')
        period: '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'max'
        """
        if not symbol.endswith('.NS') and not symbol.endswith('.BO'):
            symbol = symbol + '.NS'

        try:
            ticker = yf.Ticker(symbol)
            df = ticker.history(period=period)
            if df.empty:
                return None
            df.index = pd.to_datetime(df.index)
            df = df[['Open', 'High', 'Low', 'Close', 'Volume']].dropna()
            return df
        except Exception as e:
            print(f"  Error fetching {symbol}: {e}")
            return None

    def get_stock_info(self, symbol: str) -> Dict:
        """Get comprehensive stock info and fundamental data."""
        if not symbol.endswith('.NS') and not symbol.endswith('.BO'):
            symbol = symbol + '.NS'

        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info

            # Key metrics
            return {
                "symbol": symbol,
                "name": info.get('longName', info.get('shortName', symbol)),
                "sector": info.get('sector', 'N/A'),
                "industry": info.get('industry', 'N/A'),
                "market_cap": info.get('marketCap', 0),
                "current_price": info.get('currentPrice', info.get('regularMarketPrice', 0)),
                "52w_high": info.get('fiftyTwoWeekHigh', 0),
                "52w_low": info.get('fiftyTwoWeekLow', 0),
                "pe_ratio": info.get('trailingPE', info.get('forwardPE', None)),
                "forward_pe": info.get('forwardPE', None),
                "pb_ratio": info.get('priceToBook', None),
                "eps": info.get('trailingEps', None),
                "eps_growth": info.get('earningsGrowth', None),
                "revenue_growth": info.get('revenueGrowth', None),
                "roe": info.get('returnOnEquity', None),
                "roa": info.get('returnOnAssets', None),
                "debt_equity": info.get('debtToEquity', None),
                "current_ratio": info.get('currentRatio', None),
                "gross_margin": info.get('grossMargins', None),
                "profit_margin": info.get('profitMargins', None),
                "dividend_yield": info.get('dividendYield', None),
                "beta": info.get('beta', None),
                "avg_volume": info.get('averageVolume', 0),
                "description": info.get('longBusinessSummary', '')[:300] + '...'
                               if info.get('longBusinessSummary') else 'N/A',
            }
        except Exception as e:
            return {"error": str(e), "symbol": symbol}

    # ─────────────────────────────────────────────────────
    # NIFTY 50 SCREENER
    # ─────────────────────────────────────────────────────

    def scan_nifty50_overview(self, top_n: int = 10) -> pd.DataFrame:
        """
        Scan all Nifty 50 stocks and return a comparison table.
        Returns top_n stocks sorted by market cap.
        """
        print(f"\n  🔍  Scanning Nifty 50 stocks (this may take 30-60 seconds)...")
        results = []

        for symbol in NIFTY_50_STOCKS[:top_n]:
            try:
                info = self.get_stock_info(symbol)
                if "error" not in info and info['current_price'] > 0:
                    results.append({
                        "Symbol": symbol.replace('.NS', ''),
                        "Name": info['name'][:20] if info['name'] else symbol,
                        "Price (₹)": info['current_price'],
                        "P/E": round(info['pe_ratio'], 1) if info['pe_ratio'] else '-',
                        "P/B": round(info['pb_ratio'], 2) if info['pb_ratio'] else '-',
                        "ROE (%)": round(info['roe'] * 100, 1) if info['roe'] else '-',
                        "Div Yield": f"{info['dividend_yield']*100:.1f}%" if info['dividend_yield'] else '-',
                        "Sector": info['sector'][:15] if info['sector'] else 'N/A',
                    })
            except Exception:
                continue

        if results:
            return pd.DataFrame(results)
        return pd.DataFrame()

    # ─────────────────────────────────────────────────────
    # ETF RESEARCH
    # ─────────────────────────────────────────────────────

    def get_etf_overview(self) -> pd.DataFrame:
        """Get overview of recommended Indian ETFs for beginners."""
        print("\n  📊  Fetching ETF data...")
        results = []

        for symbol, description in BEGINNER_ETFS.items():
            try:
                ticker = yf.Ticker(symbol)
                hist = ticker.history(period="1y")
                if not hist.empty:
                    current = hist['Close'].iloc[-1]
                    year_ago = hist['Close'].iloc[0]
                    yearly_return = ((current - year_ago) / year_ago) * 100

                    hist_5d = ticker.history(period="5d")
                    prev = hist_5d['Close'].iloc[-2] if len(hist_5d) > 1 else current
                    day_change = ((current - prev) / prev) * 100

                    results.append({
                        "ETF": symbol.replace('.NS', ''),
                        "Description": description[:40],
                        "Price (₹)": round(current, 2),
                        "Day %": f"{'+' if day_change >= 0 else ''}{day_change:.2f}%",
                        "1Y Return": f"{'+' if yearly_return >= 0 else ''}{yearly_return:.1f}%",
                    })
            except Exception:
                continue

        if results:
            return pd.DataFrame(results)
        return pd.DataFrame()

    # ─────────────────────────────────────────────────────
    # SECTOR ANALYSIS
    # ─────────────────────────────────────────────────────

    def get_sector_performance(self) -> Dict:
        """Analyze performance of key Indian market sectors."""
        sector_indices = {
            "Banking": "^NSEBANK",
            "IT": "^CNXIT",
            "FMCG": "^CNXFMCG",
            "Pharma": "^CNXPHARMA",
            "Auto": "^CNXAUTO",
            "Metal": "^CNXMETAL",
            "Realty": "^CNXREALTY",
            "Energy": "^CNXENERGY",
        }

        results = {}
        for sector, symbol in sector_indices.items():
            try:
                ticker = yf.Ticker(symbol)
                hist = ticker.history(period="1mo")
                if not hist.empty and len(hist) > 1:
                    current = hist['Close'].iloc[-1]
                    month_ago = hist['Close'].iloc[0]
                    monthly_return = ((current - month_ago) / month_ago) * 100
                    results[sector] = {
                        "monthly_return": round(monthly_return, 2),
                        "current": round(current, 2),
                        "trend": "↑ Bull" if monthly_return > 2 else "↓ Bear" if monthly_return < -2 else "→ Flat"
                    }
            except Exception:
                continue

        return results

    # ─────────────────────────────────────────────────────
    # STOCK COMPARISON
    # ─────────────────────────────────────────────────────

    def compare_stocks(self, symbols: List[str], period: str = "1y") -> pd.DataFrame:
        """Compare multiple stocks' normalized performance."""
        if not symbols:
            return pd.DataFrame()

        all_data = {}
        for symbol in symbols:
            if not symbol.endswith('.NS') and not symbol.endswith('.BO'):
                symbol += '.NS'
            df = self.get_stock_data(symbol, period)
            if df is not None and not df.empty:
                # Normalize to 100 at start
                all_data[symbol.replace('.NS', '')] = (df['Close'] / df['Close'].iloc[0]) * 100

        if all_data:
            return pd.DataFrame(all_data)
        return pd.DataFrame()

    # ─────────────────────────────────────────────────────
    # NEWS & SENTIMENT (Basic)
    # ─────────────────────────────────────────────────────

    def get_stock_news(self, symbol: str, max_items: int = 5) -> List[Dict]:
        """Fetch recent news for a stock."""
        if not symbol.endswith('.NS') and not symbol.endswith('.BO'):
            symbol += '.NS'
        try:
            ticker = yf.Ticker(symbol)
            news = ticker.news or []
            results = []
            for item in news[:max_items]:
                results.append({
                    "title": item.get('title', 'N/A'),
                    "publisher": item.get('publisher', 'N/A'),
                    "link": item.get('link', ''),
                    "time": datetime.fromtimestamp(item.get('providerPublishTime', 0)).strftime('%d-%b %H:%M')
                })
            return results
        except Exception:
            return []

    # ─────────────────────────────────────────────────────
    # SIP CALCULATOR
    # ─────────────────────────────────────────────────────

    def calculate_sip_projection(
        self,
        monthly_amount: float,
        annual_rate: float,
        years: int,
        step_up_percent: float = 0
    ) -> Dict:
        """
        Project SIP returns over time.
        step_up_percent: annual increase in SIP amount (e.g., 10 for 10% step-up)
        """
        monthly_rate = annual_rate / 100 / 12
        total_invested = 0
        total_value = 0
        monthly_sip = monthly_amount

        yearly_data = []

        for year in range(1, years + 1):
            year_invested = 0
            for month in range(12):
                total_invested += monthly_sip
                year_invested += monthly_sip
                total_value = (total_value + monthly_sip) * (1 + monthly_rate)

            yearly_data.append({
                "year": year,
                "invested": round(total_invested, 2),
                "value": round(total_value, 2),
                "gains": round(total_value - total_invested, 2),
                "returns_pct": round(((total_value - total_invested) / total_invested) * 100, 1)
            })

            if step_up_percent > 0:
                monthly_sip *= (1 + step_up_percent / 100)

        return {
            "monthly_amount": monthly_amount,
            "annual_rate": annual_rate,
            "years": years,
            "step_up_percent": step_up_percent,
            "total_invested": round(total_invested, 2),
            "final_value": round(total_value, 2),
            "total_gains": round(total_value - total_invested, 2),
            "wealth_multiplier": round(total_value / total_invested, 2),
            "yearly_data": yearly_data,
        }

    def print_sip_projection(self, monthly_amount: float, years: int = 20,
                              rate: float = 12, step_up: float = 10):
        """Print a formatted SIP projection."""
        result = self.calculate_sip_projection(monthly_amount, rate, years, step_up)

        print(f"\n{'='*65}")
        print(f"  💰  SIP PROJECTION — {CURRENCY_SYMBOL}{monthly_amount:,.0f}/month")
        print(f"      Rate: {rate}% p.a. | Step-up: {step_up}%/year | {years} years")
        print(f"{'='*65}")
        print(f"  {'Year':<6} {'Monthly SIP':>12} {'Total Invested':>15} {'Portfolio Value':>15}")
        print(f"  {'-'*54}")

        monthly_sip = monthly_amount
        for i, year_data in enumerate(result['yearly_data']):
            if year_data['year'] in [1, 2, 3, 5, 7, 10, 15, 20, 25, 30]:
                print(f"  {year_data['year']:<6} "
                      f"{CURRENCY_SYMBOL}{monthly_sip:>11,.0f} "
                      f"{CURRENCY_SYMBOL}{year_data['invested']:>14,.0f} "
                      f"{CURRENCY_SYMBOL}{year_data['value']:>14,.0f}")
            if step_up > 0 and (i + 1) % 12 == 0:
                monthly_sip *= (1 + step_up / 100)

        print(f"  {'-'*54}")
        print(f"\n  Total Invested:    {CURRENCY_SYMBOL}{result['total_invested']:>12,.0f}")
        print(f"  Final Value:       {CURRENCY_SYMBOL}{result['final_value']:>12,.0f}")
        print(f"  Total Gains:       {CURRENCY_SYMBOL}{result['total_gains']:>12,.0f}")
        print(f"  Wealth Multiplier: {result['wealth_multiplier']:>11.1f}x")
        print(f"\n  Buffett says: 'The best time to plant a tree was 20 years ago.")
        print(f"   The second best time is NOW.'")
        print(f"{'='*65}")

    # ─────────────────────────────────────────────────────
    # 52-WEEK HIGH/LOW SCANNER
    # ─────────────────────────────────────────────────────

    def scan_52w_extremes(self, symbols: List[str] = None) -> Dict:
        """
        Scan stocks near 52-week highs or lows.
        Stocks near 52W low can be value opportunities.
        Stocks near 52W high show strength.
        """
        if symbols is None:
            symbols = NIFTY_50_STOCKS[:20]

        near_highs = []
        near_lows = []

        for symbol in symbols:
            try:
                ticker = yf.Ticker(symbol)
                hist = ticker.history(period="1y")
                if hist.empty:
                    continue

                current = hist['Close'].iloc[-1]
                high_52w = hist['High'].max()
                low_52w = hist['Low'].min()

                pct_from_high = ((current - high_52w) / high_52w) * 100
                pct_from_low = ((current - low_52w) / low_52w) * 100

                entry = {
                    "symbol": symbol.replace('.NS', ''),
                    "current": round(current, 2),
                    "52w_high": round(high_52w, 2),
                    "52w_low": round(low_52w, 2),
                    "pct_from_high": round(pct_from_high, 1),
                    "pct_from_low": round(pct_from_low, 1),
                }

                if pct_from_high > -5:
                    near_highs.append(entry)
                if pct_from_low < 15:
                    near_lows.append(entry)

            except Exception:
                continue

        return {
            "near_52w_high": sorted(near_highs, key=lambda x: x['pct_from_high'], reverse=True),
            "near_52w_low": sorted(near_lows, key=lambda x: x['pct_from_low']),
        }

    # ─────────────────────────────────────────────────────
    # CORRELATION MATRIX
    # ─────────────────────────────────────────────────────

    def calculate_correlation(self, symbols: List[str], period: str = "1y") -> pd.DataFrame:
        """
        Calculate correlation matrix between stocks.
        Low correlation = better diversification.
        """
        price_data = {}
        for symbol in symbols:
            if not symbol.endswith('.NS'):
                symbol += '.NS'
            df = self.get_stock_data(symbol, period)
            if df is not None and not df.empty:
                price_data[symbol.replace('.NS', '')] = df['Close']

        if price_data:
            df = pd.DataFrame(price_data)
            returns = df.pct_change().dropna()
            return returns.corr().round(3)
        return pd.DataFrame()

    # ─────────────────────────────────────────────────────
    # MARKET BREADTH
    # ─────────────────────────────────────────────────────

    def get_market_breadth(self, symbols: List[str] = None) -> Dict:
        """
        Calculate market breadth: advancing vs declining stocks.
        Useful for gauging overall market health.
        """
        if symbols is None:
            symbols = NIFTY_50_STOCKS[:20]

        advancing = 0
        declining = 0
        unchanged = 0

        for symbol in symbols:
            try:
                df = self.get_stock_data(symbol, "5d")
                if df is not None and len(df) >= 2:
                    change = df['Close'].iloc[-1] - df['Close'].iloc[-2]
                    if change > 0:
                        advancing += 1
                    elif change < 0:
                        declining += 1
                    else:
                        unchanged += 1
            except Exception:
                continue

        total = advancing + declining + unchanged
        return {
            "advancing": advancing,
            "declining": declining,
            "unchanged": unchanged,
            "total_scanned": total,
            "advance_decline_ratio": round(advancing / max(declining, 1), 2),
            "market_mood": "BULLISH" if advancing > declining * 1.5 else
                           "BEARISH" if declining > advancing * 1.5 else "NEUTRAL"
        }


# ─────────────────────────────────────────────────────
# STANDALONE UTILITY FUNCTIONS
# ─────────────────────────────────────────────────────

def format_market_cap(value: float) -> str:
    """Format market cap in Indian notation (Cr, L)."""
    if value >= 1e12:
        return f"₹{value/1e12:.2f}T"
    elif value >= 1e9:
        return f"₹{value/1e9:.0f}Cr"
    elif value >= 1e7:
        return f"₹{value/1e7:.0f}L"
    else:
        return f"₹{value:.0f}"


def get_quick_quote(symbol: str) -> str:
    """Get a quick one-line quote for a symbol."""
    if not symbol.endswith('.NS') and not symbol.endswith('.BO') and not symbol.startswith('^'):
        symbol += '.NS'
    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="2d")
        if hist.empty:
            return f"{symbol}: No data"
        current = hist['Close'].iloc[-1]
        prev = hist['Close'].iloc[-2] if len(hist) > 1 else current
        change = current - prev
        change_pct = (change / prev) * 100
        arrow = "▲" if change >= 0 else "▼"
        return (f"{symbol.replace('.NS', '')}: ₹{current:,.2f} "
                f"{arrow} {change_pct:+.2f}%")
    except Exception as e:
        return f"{symbol}: Error — {e}"
