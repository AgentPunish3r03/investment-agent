#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║   WARREN BUFFETT & CHARLIE MUNGER INVESTMENT AGENT              ║
║   Indian Markets (NSE/BSE) — Paper Trading Edition              ║
║                                                                   ║
║   "The stock market is a device for transferring money           ║
║    from the impatient to the patient." — Warren Buffett          ║
║                                                                   ║
║   "Invert, always invert." — Charlie Munger                      ║
╚══════════════════════════════════════════════════════════════════╝

HOW TO RUN:
    python investment_agent.py

REQUIRES:
    pip install -r requirements.txt
"""

import os
import sys
import time
import random
from datetime import datetime

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import (BUFFETT_PRINCIPLES, MUNGER_PRINCIPLES, AGENT_NAME,
                    AGENT_TAGLINE, VERSION, CURRENCY_SYMBOL, INITIAL_CAPITAL_INR,
                    BEGINNER_ETFS, NIFTY_50_STOCKS)

# Module imports with graceful fallback
try:
    from modules.market_research import MarketResearch, get_quick_quote
    from modules.technical_analysis import TechnicalAnalysis
    from modules.fundamental_analysis import FundamentalAnalysis
    from modules.strategy_engine import StrategyEngine
    from modules.risk_manager import RiskManager
    from modules.portfolio_manager import PaperPortfolio
    from modules.knowledge_base import (INVESTMENT_TECHNIQUES, BEGINNER_PATHWAY,
                                        MUNGER_MENTAL_MODELS, summarize_all_techniques,
                                        get_beginner_techniques, get_top_picks)
    MODULES_OK = True
except ImportError as e:
    print(f"\n⚠️  Module import error: {e}")
    print("Please run: pip install -r requirements.txt")
    MODULES_OK = False

# ═══════════════════════════════════════════════════════════════════
# DISPLAY HELPERS
# ═══════════════════════════════════════════════════════════════════

def clear():
    """Clear terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def banner():
    """Print the main banner."""
    print("\n" + "█"*68)
    print("█" + " "*66 + "█")
    print("█" + f"   🏛️  {AGENT_NAME}".center(66) + "█")
    print("█" + f"   {AGENT_TAGLINE}".center(66) + "█")
    print("█" + f"   Version {VERSION} | Indian Markets (NSE/BSE)".center(66) + "█")
    print("█" + " "*66 + "█")
    print("█"*68)
    print(f"\n  💬 Today's Wisdom:")
    print(f"  \"{random.choice(BUFFETT_PRINCIPLES)}\"")
    print(f"\n  🧠 Munger's Inversion:")
    print(f"  \"{random.choice(MUNGER_PRINCIPLES)}\"")
    print()


def section_header(title: str, emoji: str = "📊"):
    """Print a section header."""
    print(f"\n{'═'*65}")
    print(f"  {emoji}  {title.upper()}")
    print(f"{'═'*65}")


def menu_item(key: str, desc: str):
    """Print a menu item."""
    print(f"  [{key:>2}]  {desc}")


def input_prompt(prompt: str = "> ") -> str:
    """Get user input with a styled prompt."""
    try:
        return input(f"\n  {prompt}").strip()
    except (KeyboardInterrupt, EOFError):
        return "quit"


def press_enter():
    """Wait for user to press enter."""
    input("\n  Press ENTER to continue...")


def loading(msg: str = "Fetching data", dots: int = 3):
    """Show a loading indicator."""
    print(f"\n  ⏳ {msg}", end="", flush=True)
    for _ in range(dots):
        time.sleep(0.3)
        print(".", end="", flush=True)
    print()


# ═══════════════════════════════════════════════════════════════════
# MAIN MENU SYSTEM
# ═══════════════════════════════════════════════════════════════════

def main_menu(portfolio: 'PaperPortfolio', research: 'MarketResearch',
              ta: 'TechnicalAnalysis', fa: 'FundamentalAnalysis',
              strategy: 'StrategyEngine', risk: 'RiskManager'):
    """Main navigation menu."""
    while True:
        clear()
        banner()

        # Quick portfolio peek
        summary = portfolio.get_portfolio_summary()
        pnl_sign = "+" if summary['total_unrealized_pnl'] >= 0 else ""
        print(f"  📊 Portfolio: {CURRENCY_SYMBOL}{summary['total_portfolio_value']:,.2f}  "
              f"| Cash: {CURRENCY_SYMBOL}{summary['cash']:,.2f}  "
              f"| Holdings: {summary['num_holdings']}  "
              f"| Return: {pnl_sign}{summary['overall_return_pct']:.2f}%")
        print()

        section_header("MAIN MENU", "🏛️")
        print()
        print("  ── MARKET INTELLIGENCE ──────────────────────────────")
        menu_item("1",  "📈 Market Overview (Nifty 50, Sensex, Bank Nifty)")
        menu_item("2",  "🔍 Research a Stock (Full analysis)")
        menu_item("3",  "📊 ETF Overview (Best beginner picks)")
        menu_item("4",  "🏭 Sector Performance Analysis")
        menu_item("5",  "💹 Compare Multiple Stocks")
        print()
        print("  ── ANALYSIS TOOLS ───────────────────────────────────")
        menu_item("6",  "📉 Technical Analysis (Charts & Indicators)")
        menu_item("7",  "🏛️  Fundamental Analysis (Buffett Scorecard)")
        menu_item("8",  "🎯 52-Week High/Low Scanner")
        print()
        print("  ── STRATEGY & PLANNING ──────────────────────────────")
        menu_item("9",  "💼 Generate My Investment Plan")
        menu_item("10", "💰 SIP Calculator & Projections")
        menu_item("11", "📚 Investment Techniques Encyclopedia (35+)")
        menu_item("12", "🔎 Value Stock Screener Criteria")
        menu_item("13", "🧠 Munger's Mental Models")
        menu_item("14", "🗓️  Beginner Roadmap (Month-by-Month)")
        print()
        print("  ── PAPER TRADING ────────────────────────────────────")
        menu_item("15", "💼 View My Portfolio")
        menu_item("16", "💚 Buy Stock (Paper Trade)")
        menu_item("17", "💔 Sell Stock (Paper Trade)")
        menu_item("18", "📜 Trade History")
        menu_item("19", "👀 Watchlist Management")
        menu_item("20", "⚖️  Portfolio Risk Assessment")
        menu_item("21", "🔄 Rebalancing Calculator")
        print()
        print("  ── TOOLS ────────────────────────────────────────────")
        menu_item("22", "🏦 Transaction Cost Calculator")
        menu_item("23", "📝 Pre-Investment Risk Checklist")
        menu_item("24", "💸 DCF Valuation Calculator")
        menu_item("25", "🔄 Reset Paper Portfolio")
        print()
        menu_item("Q",  "🚪 Quit")
        print()

        choice = input_prompt("Enter choice: ").upper()

        if choice == "1":
            menu_market_overview(research)
        elif choice == "2":
            menu_research_stock(research, ta, fa)
        elif choice == "3":
            menu_etf_overview(research)
        elif choice == "4":
            menu_sector_analysis(research)
        elif choice == "5":
            menu_compare_stocks(research)
        elif choice == "6":
            menu_technical_analysis(research, ta)
        elif choice == "7":
            menu_fundamental_analysis(research, fa)
        elif choice == "8":
            menu_52w_scanner(research)
        elif choice == "9":
            menu_investment_plan(strategy)
        elif choice == "10":
            menu_sip_calculator(research)
        elif choice == "11":
            menu_encyclopedia(strategy)
        elif choice == "12":
            menu_value_screener(strategy)
        elif choice == "13":
            menu_mental_models()
        elif choice == "14":
            menu_beginner_roadmap()
        elif choice == "15":
            menu_view_portfolio(portfolio, research)
        elif choice == "16":
            menu_buy(portfolio, research)
        elif choice == "17":
            menu_sell(portfolio, research)
        elif choice == "18":
            menu_trade_history(portfolio)
        elif choice == "19":
            menu_watchlist(portfolio)
        elif choice == "20":
            menu_risk_assessment(portfolio, risk)
        elif choice == "21":
            menu_rebalancing(portfolio, strategy)
        elif choice == "22":
            menu_transaction_costs(portfolio, risk)
        elif choice == "23":
            menu_pre_investment_checklist(risk)
        elif choice == "24":
            menu_dcf_calculator(fa)
        elif choice == "25":
            menu_reset_portfolio(portfolio)
        elif choice in ["Q", "QUIT", "EXIT"]:
            print(f"\n  👋 Remember Buffett's Rule: Never Lose Money.")
            print(f"     'Time in the market beats timing the market.'")
            print(f"     Goodbye and happy investing! 🙏\n")
            break
        else:
            print(f"\n  ⚠️  Invalid choice. Please try again.")
            time.sleep(1)


# ═══════════════════════════════════════════════════════════════════
# MENU HANDLERS
# ═══════════════════════════════════════════════════════════════════

def menu_market_overview(research: 'MarketResearch'):
    clear()
    section_header("Indian Market Overview", "📈")
    loading("Fetching live market data")
    research.print_market_overview()
    breadth = research.get_market_breadth()
    print(f"\n  📊 MARKET BREADTH (Nifty 50 sample):")
    print(f"  Advancing: {breadth['advancing']} | Declining: {breadth['declining']} | "
          f"Unchanged: {breadth['unchanged']}")
    print(f"  A/D Ratio: {breadth['advance_decline_ratio']} | Mood: {breadth['market_mood']}")
    press_enter()


def menu_research_stock(research: 'MarketResearch', ta: 'TechnicalAnalysis',
                         fa: 'FundamentalAnalysis'):
    clear()
    section_header("Stock Research", "🔍")
    print("  Enter NSE stock symbol (e.g., RELIANCE, TCS, HDFCBANK)")
    print("  Or type 'list' to see Nifty 50 stocks")
    symbol = input_prompt("Symbol: ").upper()

    if symbol == "LIST":
        print("\n  Nifty 50 Stocks:")
        for i, s in enumerate(NIFTY_50_STOCKS[:25], 1):
            print(f"  {i:>3}. {s.replace('.NS', '')}", end="   ")
            if i % 5 == 0:
                print()
        print()
        symbol = input_prompt("Symbol: ").upper()

    if not symbol:
        return

    loading(f"Researching {symbol}")

    # Get stock info
    info = research.get_stock_info(symbol)
    if "error" in info:
        print(f"\n  ❌ Could not fetch data for {symbol}. Check symbol and try again.")
        press_enter()
        return

    # Print basic info
    print(f"\n  📋 {info['name']} ({symbol})")
    print(f"  Sector: {info['sector']} | Industry: {info['industry']}")
    print(f"  Price: {CURRENCY_SYMBOL}{info['current_price']:,.2f} | "
          f"52W: {CURRENCY_SYMBOL}{info['52w_low']:,.2f} – {CURRENCY_SYMBOL}{info['52w_high']:,.2f}")
    if info.get('market_cap'):
        from modules.market_research import format_market_cap
        print(f"  Market Cap: {format_market_cap(info['market_cap'])}")

    # Fundamental analysis
    print("\n  Running fundamental analysis...")
    fa.print_fundamental_report(info)

    # Technical analysis
    df = research.get_stock_data(symbol, "1y")
    if df is not None and len(df) > 50:
        ta.print_mini_chart(df, symbol)
        ta.print_technical_report(symbol, df)

    # News
    news = research.get_stock_news(symbol, 3)
    if news:
        print(f"\n  📰 Recent News:")
        for n in news:
            print(f"  • [{n['time']}] {n['title'][:70]} — {n['publisher']}")

    press_enter()


def menu_etf_overview(research: 'MarketResearch'):
    clear()
    section_header("Beginner ETF Guide", "📊")
    print("\n  Buffett's Top Recommendation: LOW-COST INDEX ETFs")
    print("  'A low-cost index fund is the most sensible equity investment")
    print("   for the great majority of investors.' — Warren Buffett\n")
    loading("Fetching ETF data")
    df = research.get_etf_overview()
    if not df.empty:
        print(df.to_string(index=False))
    print(f"\n  ★ TOP PICK FOR BEGINNERS: NIFTYBEES")
    print(f"    Tracks Nifty 50 | Expense: 0.05% | Buy via Zerodha/Groww")
    print(f"    Monthly purchase = your automatic SIP equivalent")
    press_enter()


def menu_sector_analysis(research: 'MarketResearch'):
    clear()
    section_header("Sector Performance", "🏭")
    loading("Analyzing sector performance")
    sectors = research.get_sector_performance()
    print(f"\n  {'Sector':<15} {'1M Return':>12} {'Trend':<15}")
    print(f"  {'─'*45}")
    for sector, data in sorted(sectors.items(), key=lambda x: x[1].get('monthly_return', 0), reverse=True):
        ret = data.get('monthly_return', 0)
        trend = data.get('trend', 'N/A')
        bar = "█" * int(abs(ret))
        color = "\033[92m" if ret >= 0 else "\033[91m"
        reset = "\033[0m"
        print(f"  {sector:<15} {color}{ret:>+11.2f}%{reset}  {trend}")
    press_enter()


def menu_compare_stocks(research: 'MarketResearch'):
    clear()
    section_header("Compare Stocks", "💹")
    print("  Enter 2-5 stock symbols separated by comma")
    print("  Example: TCS,INFY,WIPRO,HCLTECH")
    symbols_input = input_prompt("Symbols: ").upper()
    symbols = [s.strip() for s in symbols_input.split(",") if s.strip()]

    if len(symbols) < 2:
        print("  ⚠️  Please enter at least 2 symbols.")
        press_enter()
        return

    loading(f"Comparing {len(symbols)} stocks")
    df = research.compare_stocks(symbols, "1y")

    if not df.empty:
        # Show performance summary
        print(f"\n  📊 NORMALIZED PERFORMANCE (1 Year, Base = 100)")
        print(f"  {'Stock':<15} {'Start':>8} {'Current':>8} {'Return':>10}")
        print(f"  {'─'*43}")
        for col in df.columns:
            start = 100.0
            current = df[col].iloc[-1]
            ret = current - start
            sign = "+" if ret >= 0 else ""
            print(f"  {col:<15} {'100.0':>8} {current:>8.1f} {sign}{ret:>9.1f}%")

        # Best performer
        returns = {col: df[col].iloc[-1] - 100 for col in df.columns}
        best = max(returns, key=returns.get)
        worst = min(returns, key=returns.get)
        print(f"\n  🏆 Best: {best} ({'+' if returns[best] >= 0 else ''}{returns[best]:.1f}%)")
        print(f"  📉 Worst: {worst} ({'+' if returns[worst] >= 0 else ''}{returns[worst]:.1f}%)")
    press_enter()


def menu_technical_analysis(research: 'MarketResearch', ta: 'TechnicalAnalysis'):
    clear()
    section_header("Technical Analysis", "📉")
    print("  Note: Buffett uses FUNDAMENTALS, not charts.")
    print("  Charts are useful for: Entry timing, stop-loss, trend confirmation.")
    symbol = input_prompt("Stock symbol: ").upper()
    if not symbol:
        return

    loading(f"Running technical analysis on {symbol}")
    df = research.get_stock_data(symbol, "1y")
    if df is None or len(df) < 50:
        print(f"  ❌ Insufficient data for {symbol}")
        press_enter()
        return

    ta.print_mini_chart(df, symbol)
    ta.print_technical_report(symbol, df)
    press_enter()


def menu_fundamental_analysis(research: 'MarketResearch', fa: 'FundamentalAnalysis'):
    clear()
    section_header("Fundamental Analysis — Buffett Scorecard", "🏛️")
    print("  'It's far better to buy a wonderful company at a fair price'")
    print("  'than a fair company at a wonderful price.' — Buffett")
    symbol = input_prompt("Stock symbol: ").upper()
    if not symbol:
        return

    loading(f"Running Buffett analysis on {symbol}")
    info = research.get_stock_info(symbol)
    if "error" in info:
        print(f"  ❌ Could not fetch data for {symbol}")
        press_enter()
        return

    fa.print_fundamental_report(info)
    press_enter()


def menu_52w_scanner(research: 'MarketResearch'):
    clear()
    section_header("52-Week High/Low Scanner", "🎯")
    print("  Scanning Nifty 50 stocks for extremes...")
    loading("Scanning")
    extremes = research.scan_52w_extremes(NIFTY_50_STOCKS[:15])

    print(f"\n  📈 NEAR 52-WEEK HIGH (Strength):")
    for stock in extremes['near_52w_high'][:5]:
        print(f"  {stock['symbol']:<12} ₹{stock['current']:>10,.2f} | "
              f"52W High: ₹{stock['52w_high']:,.2f} | "
              f"From High: {stock['pct_from_high']:.1f}%")

    print(f"\n  📉 NEAR 52-WEEK LOW (Value opportunities):")
    for stock in extremes['near_52w_low'][:5]:
        print(f"  {stock['symbol']:<12} ₹{stock['current']:>10,.2f} | "
              f"52W Low: ₹{stock['52w_low']:,.2f} | "
              f"Above Low: +{stock['pct_from_low']:.1f}%")
    print("\n  💡 Near 52W Low ≠ Buy signal. Always check FUNDAMENTALS first.")
    press_enter()


def menu_investment_plan(strategy: 'StrategyEngine'):
    clear()
    section_header("Your Personalized Investment Plan", "💼")
    print("  Let's build your Buffett-approved investment plan.\n")

    try:
        capital = float(input_prompt("Starting capital (₹): ") or "25000")
        monthly = float(input_prompt("Monthly savings to invest (₹): ") or "2000")
        age = int(input_prompt("Your age: ") or "25")
        years = int(input_prompt("Investment horizon (years): ") or "10")
        risk = input_prompt("Risk tolerance (low/moderate/high): ").lower() or "moderate"
        goal = input_prompt("Primary goal (wealth/retirement/tax/income): ") or "wealth creation"
    except ValueError:
        print("  ⚠️  Invalid input. Using defaults.")
        capital, monthly, age, years, risk, goal = 25000, 2000, 25, 10, "moderate", "wealth"

    plan = strategy.generate_beginner_plan(capital, monthly, age, risk, years, goal)
    strategy.print_investment_plan(plan)

    # Also show recommended strategies
    recs = strategy.recommend_strategy_for_goal(goal, capital, years)
    print(f"\n  🏆 TOP STRATEGY RECOMMENDATIONS FOR YOUR GOAL:")
    for r in recs[:3]:
        print(f"  #{r['rank']} {r['strategy']}")
        print(f"     Why: {r['why']}")
        print(f"     Use: {r['instrument']}")
        print(f"     Expected: {r['expected_return']}")
        print()
    press_enter()


def menu_sip_calculator(research: 'MarketResearch'):
    clear()
    section_header("SIP Calculator & Wealth Projections", "💰")
    print("  'A small amount invested regularly for a long time")
    print("   creates extraordinary wealth.' — Compounding Math\n")

    try:
        amount = float(input_prompt("Monthly SIP amount (₹): ") or "1000")
        years = int(input_prompt("Investment period (years): ") or "20")
        rate = float(input_prompt("Expected annual return % (Nifty50 avg: 12): ") or "12")
        stepup = float(input_prompt("Annual step-up % (0 for fixed SIP): ") or "10")
    except ValueError:
        amount, years, rate, stepup = 1000, 20, 12, 10

    research.print_sip_projection(amount, years, rate, stepup)

    # Show comparison: with vs without step-up
    if stepup > 0:
        no_stepup = research.calculate_sip_projection(amount, rate, years, 0)
        with_stepup = research.calculate_sip_projection(amount, rate, years, stepup)
        extra_wealth = with_stepup['final_value'] - no_stepup['final_value']
        print(f"\n  💡 STEP-UP BONUS: By increasing SIP {stepup:.0f}% annually,")
        print(f"     you build {CURRENCY_SYMBOL}{extra_wealth:,.0f} EXTRA vs fixed SIP!")
    press_enter()


def menu_encyclopedia(strategy: 'StrategyEngine'):
    while True:
        clear()
        section_header("Investment Techniques Encyclopedia", "📚")
        strategy.list_all_techniques()

        print("\n  Enter technique number or name to learn more.")
        print("  Or press ENTER to go back.")
        choice = input_prompt("Technique: ")

        if not choice:
            break

        # Try number lookup
        techniques_list = list(INVESTMENT_TECHNIQUES.keys())
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(techniques_list):
                key = techniques_list[idx]
                clear()
                print(strategy.explain_technique(key))
                press_enter()
                continue

        # Try name lookup
        found = None
        for key in techniques_list:
            tech = INVESTMENT_TECHNIQUES[key]
            if (choice.lower() in tech.name.lower() or
                    choice.lower() in key.lower()):
                found = key
                break

        if found:
            clear()
            print(strategy.explain_technique(found))
            press_enter()
        else:
            print(f"  ⚠️  '{choice}' not found. Try a number (1-{len(techniques_list)})")
            time.sleep(1.5)


def menu_value_screener(strategy: 'StrategyEngine'):
    clear()
    section_header("Buffett Value Stock Screener", "🔎")
    screener = strategy.value_screen_criteria()
    print(f"\n  {screener['title']}")
    print(f"\n  📋 SCREENING CRITERIA:")
    print(f"  {'Metric':<30} {'Condition':<15} {'Why'}")
    print(f"  {'─'*65}")
    for c in screener['criteria']:
        print(f"  {c['metric']:<30} {c['condition']:<15} {c['reason']}")

    print(f"\n  🌐 Use this on Screener.in:")
    print(f"  {screener['screener_url']}")
    print(f"\n  Screener Query:")
    print(f"  {screener['screener_query']}")
    print(f"\n  💡 {screener['note']}")
    press_enter()


def menu_mental_models():
    clear()
    section_header("Charlie Munger's Mental Models for Investing", "🧠")
    print()
    for i, (model, description) in enumerate(MUNGER_MENTAL_MODELS.items(), 1):
        print(f"  {i:>2}. {model}")
        print(f"     → {description}")
        print()
    print("  📖 Munger: 'Acquire worldly wisdom and apply it.'")
    print("  'A man who doesn't read good books has no advantage over")
    print("   a man who can't read them.'")
    press_enter()


def menu_beginner_roadmap():
    clear()
    section_header("Beginner Roadmap — Month by Month", "🗓️")
    for phase, actions in BEGINNER_PATHWAY.items():
        print(f"\n  📅 {phase}")
        for action in actions:
            print(f"     • {action}")
    print(f"\n  💬 Buffett: 'The most important investment you can make is in yourself.'")
    press_enter()


def menu_view_portfolio(portfolio: 'PaperPortfolio', research: 'MarketResearch'):
    clear()
    section_header("My Paper Portfolio", "💼")
    loading("Fetching current prices")

    # Get current prices for holdings
    current_prices = {}
    for symbol in portfolio.holdings:
        try:
            df = research.get_stock_data(symbol, "5d")
            if df is not None and not df.empty:
                current_prices[symbol] = df['Close'].iloc[-1]
        except Exception:
            pass

    portfolio.print_portfolio(current_prices)
    press_enter()


def menu_buy(portfolio: 'PaperPortfolio', research: 'MarketResearch'):
    clear()
    section_header("Paper Trade — BUY", "💚")
    print("  'Be greedy when others are fearful.' — Buffett")
    print()

    symbol = input_prompt("Stock/ETF symbol to buy: ").upper()
    if not symbol:
        return

    # Get current price
    loading(f"Getting price for {symbol}")
    quote = get_quick_quote(symbol)
    print(f"  {quote}")

    try:
        price = float(input_prompt(f"Buy price (₹): "))
        qty = int(input_prompt("Quantity (shares/units): "))
        notes = input_prompt("Notes (optional): ")
    except ValueError:
        print("  ⚠️  Invalid input")
        press_enter()
        return

    # Show cost breakdown using Zerodha fee structure
    costs = portfolio.calculate_transaction_costs(price, qty, "buy")

    print(f"\n  📊 ORDER PREVIEW:")
    print(f"  Symbol: {symbol} | Qty: {qty} | Price: {CURRENCY_SYMBOL}{price:,.2f}")
    print(f"  Trade Value:    {CURRENCY_SYMBOL}{costs['trade_value']:>12,.2f}")
    print(f"  Charges (STT, Exchange, Stamp, GST):")
    print(f"                  {CURRENCY_SYMBOL}{costs['total_charges']:>12,.4f}  ({costs['effective_cost_pct']:.3f}%)")
    print(f"  Total Outflow:  {CURRENCY_SYMBOL}{costs['trade_value'] + costs['total_charges']:>12,.2f}")
    print(f"  Cash Available: {CURRENCY_SYMBOL}{portfolio.cash:>12,.2f}")

    confirm = input_prompt("Confirm buy? (Y/N): ").upper()
    if confirm == "Y":
        result = portfolio.buy(symbol, qty, price, notes)
        print(f"\n  {result['message']}")
        if result['success']:
            print(f"  Total Cost: {CURRENCY_SYMBOL}{result['total_cost']:,.2f}")
            print(f"  Cash Remaining: {CURRENCY_SYMBOL}{result['cash_remaining']:,.2f}")
    press_enter()


def menu_sell(portfolio: 'PaperPortfolio', research: 'MarketResearch'):
    clear()
    section_header("Paper Trade — SELL", "💔")
    print("  'Our favourite holding period is forever.' — Buffett")
    print("  (Only sell if fundamentals have changed, not because price fell!)")

    if not portfolio.holdings:
        print("\n  📭 No holdings to sell.")
        press_enter()
        return

    loading("Fetching current prices")
    current_prices = {}
    for sym in portfolio.holdings:
        try:
            df = research.get_stock_data(sym, "5d")
            if df is not None and not df.empty:
                current_prices[sym] = df['Close'].iloc[-1]
        except Exception:
            pass
    portfolio.print_portfolio(current_prices)

    symbol = input_prompt("Stock symbol to sell: ").upper()
    if not symbol:
        return

    if not symbol.endswith('.NS'):
        symbol_ns = symbol + '.NS'
    else:
        symbol_ns = symbol

    if symbol_ns not in portfolio.holdings:
        print(f"  ❌ No holdings found for {symbol}")
        press_enter()
        return

    holding = portfolio.holdings[symbol_ns]
    print(f"\n  Holdings: {holding['quantity']} shares | "
          f"Avg Price: {CURRENCY_SYMBOL}{holding['avg_price']:,.2f}")

    loading(f"Getting current price")
    quote = get_quick_quote(symbol)
    print(f"  {quote}")

    try:
        price = float(input_prompt(f"Sell price (₹): "))
        qty = int(input_prompt(f"Quantity to sell (max {holding['quantity']}): "))
        notes = input_prompt("Reason for selling: ")
    except ValueError:
        print("  ⚠️  Invalid input")
        press_enter()
        return

    confirm = input_prompt("Confirm sell? (Y/N): ").upper()
    if confirm == "Y":
        result = portfolio.sell(symbol, qty, price, notes)
        print(f"\n  {result['message']}")
        if result['success']:
            print(f"  P&L: {result['pnl_display']}")
            print(f"  Holding Period: {result['holding_days']} days | Tax: {result['tax_type']}")
            print(f"  Cash After: {CURRENCY_SYMBOL}{result['cash_after']:,.2f}")
    press_enter()


def menu_trade_history(portfolio: 'PaperPortfolio'):
    clear()
    section_header("Trade History", "📜")
    portfolio.print_trade_history(20)
    press_enter()


def menu_watchlist(portfolio: 'PaperPortfolio'):
    clear()
    section_header("Watchlist", "👀")
    portfolio.print_watchlist()

    print("\n  [1] Add to watchlist  [2] Remove from watchlist  [ENTER] Back")
    choice = input_prompt("Choice: ")

    if choice == "1":
        symbol = input_prompt("Symbol: ").upper()
        try:
            target = float(input_prompt("Target buy price (₹): "))
            reason = input_prompt("Reason: ")
            msg = portfolio.add_to_watchlist(symbol, target, reason)
            print(f"  {msg}")
        except ValueError:
            print("  ⚠️  Invalid price")
    elif choice == "2":
        symbol = input_prompt("Symbol to remove: ").upper()
        key = symbol + '.NS' if not symbol.endswith('.NS') else symbol
        if key in portfolio.watchlist:
            del portfolio.watchlist[key]
            portfolio._save_watchlist()
            print(f"  ✅ Removed {symbol} from watchlist")
    press_enter()


def menu_risk_assessment(portfolio: 'PaperPortfolio', risk: 'RiskManager'):
    clear()
    section_header("Portfolio Risk Assessment", "⚖️")

    if not portfolio.holdings:
        print("\n  📭 No holdings to assess. Add some stocks first.")
        press_enter()
        return

    # Build holdings dict for risk manager
    holdings_dict = {}
    for symbol, h in portfolio.holdings.items():
        holdings_dict[symbol] = {
            'value': h['avg_price'] * h['quantity'],
            'sector': h.get('sector', 'Unknown'),
            'beta': None,
        }

    assessment = risk.assess_portfolio_risk(holdings_dict)

    print(f"\n  {'='*55}")
    print(f"  🎯 RISK SCORE: {assessment['risk_score']}/100")
    print(f"  Risk Level: {assessment['risk_level']}")
    print(f"  Holdings: {assessment['num_holdings']} | Sectors: {assessment['num_sectors']}")
    print(f"  Total Value: {CURRENCY_SYMBOL}{assessment['total_value']:,.2f}")

    if assessment.get('sector_breakdown'):
        print(f"\n  📊 SECTOR BREAKDOWN:")
        for sector, pct in assessment['sector_breakdown'].items():
            bar = "█" * int(pct / 5)
            print(f"  {sector:<20} {bar:<20} {pct:.1f}%")

    if assessment['warnings']:
        print(f"\n  ⚠️  RISK WARNINGS:")
        for w in assessment['warnings']:
            print(f"  {w}")

    if assessment['positives']:
        print(f"\n  ✅ POSITIVES:")
        for p in assessment['positives']:
            print(f"  {p}")

    print(f"\n  💬 {assessment['buffett_note']}")
    press_enter()


def menu_rebalancing(portfolio: 'PaperPortfolio', strategy: 'StrategyEngine'):
    clear()
    section_header("Annual Rebalancing Calculator", "🔄")
    print("  'Rebalancing forces you to buy low and sell high systematically.'")

    if not portfolio.holdings:
        print("\n  📭 No holdings to rebalance.")
        press_enter()
        return

    # Current holdings
    current_holdings = {
        sym: h['avg_price'] * h['quantity']
        for sym, h in portfolio.holdings.items()
    }
    current_holdings['CASH'] = portfolio.cash

    # Get target allocation
    print("\n  Enter your target allocation (must sum to 100%)")
    print("  Leave blank to use default 70-20-10 (Equity-Debt-Gold)\n")

    target = {}
    use_default = input_prompt("Use default allocation? (Y/N): ").upper()

    if use_default == "Y" or not use_default:
        # Map all equity holdings to "Equity"
        equity_val = sum(v for k, v in current_holdings.items() if k != 'CASH')
        total = equity_val + portfolio.cash
        target = {"Equity": 70, "CASH": 30}
    else:
        print("  Enter allocations for each holding:")
        total_pct = 0
        for symbol in list(current_holdings.keys())[:5]:
            try:
                pct = float(input_prompt(f"  {symbol} target %: ") or "0")
                target[symbol] = pct
                total_pct += pct
                if total_pct >= 100:
                    break
            except ValueError:
                continue

    result = strategy.calculate_rebalancing(current_holdings, target)
    print(f"\n  📊 REBALANCING TRADES NEEDED:")
    print(f"  Total Portfolio: {CURRENCY_SYMBOL}{result['total_portfolio_value']:,.2f}")
    print()
    for trade in result['rebalancing_trades']:
        action_emoji = "💚" if trade['action'] == "BUY" else "💔" if trade['action'] == "SELL" else "⚖️"
        print(f"  {action_emoji} {trade['asset']:<25} "
              f"Current: {trade['current_pct']:>5.1f}% → Target: {trade['target_pct']:>5.1f}% | "
              f"{'BUY' if trade['diff'] > 0 else 'SELL'}: "
              f"{CURRENCY_SYMBOL}{abs(trade['diff']):,.2f}")

    print(f"\n  💡 {result['note']}")
    press_enter()


def menu_transaction_costs(portfolio: 'PaperPortfolio', risk: 'RiskManager'):
    clear()
    section_header("Transaction Cost Calculator", "🏦")
    print("  Real Zerodha costs for NSE equity delivery trades")

    try:
        price = float(input_prompt("Stock price (₹): "))
        qty = int(input_prompt("Quantity: "))
        trade_type = input_prompt("Trade type (buy/sell): ").lower() or "buy"
    except ValueError:
        print("  ⚠️  Invalid input")
        press_enter()
        return

    actual_costs = portfolio.calculate_transaction_costs(price, qty, trade_type)

    print(f"\n  📊 TRANSACTION COST BREAKDOWN:")
    print(f"  Trade Value:         {CURRENCY_SYMBOL}{actual_costs['trade_value']:>12,.2f}")
    print(f"  Brokerage (Zerodha): {CURRENCY_SYMBOL}{actual_costs['brokerage']:>12,.2f}  (₹0 for delivery!)")
    print(f"  STT:                 {CURRENCY_SYMBOL}{actual_costs['stt']:>12,.4f}")
    print(f"  Exchange Charges:    {CURRENCY_SYMBOL}{actual_costs['exchange_charges']:>12,.4f}")
    print(f"  SEBI Charges:        {CURRENCY_SYMBOL}{actual_costs['sebi_charges']:>12,.4f}")
    print(f"  Stamp Duty:          {CURRENCY_SYMBOL}{actual_costs['stamp_duty']:>12,.4f}")
    print(f"  GST:                 {CURRENCY_SYMBOL}{actual_costs['gst']:>12,.4f}")
    print(f"  {'─'*35}")
    print(f"  TOTAL CHARGES:       {CURRENCY_SYMBOL}{actual_costs['total_charges']:>12,.4f}")
    print(f"  Effective Cost:      {actual_costs['effective_cost_pct']:.4f}%")
    print(f"\n  💡 Zerodha equity delivery = ₹0 brokerage! Only pay STT.")
    press_enter()


def menu_pre_investment_checklist(risk: 'RiskManager'):
    clear()
    section_header("Pre-Investment Risk Checklist", "📝")
    print("  'Risk comes from not knowing what you're doing.' — Buffett\n")

    symbol = input_prompt("Stock symbol: ").upper() or "EXAMPLE"
    try:
        investment = float(input_prompt("Investment amount (₹): ") or "5000")
        portfolio_val = float(input_prompt("Total portfolio value (₹): ") or "25000")
        pe = input_prompt("Stock P/E ratio (blank if unknown): ")
        de = input_prompt("Debt/Equity ratio (blank if unknown): ")
        emergency = input_prompt("Do you have 3-6 months emergency fund? (Y/N): ").upper()
    except ValueError:
        print("  ⚠️  Invalid input")
        press_enter()
        return

    pe_val = float(pe) if pe else None
    de_val = float(de) if de else None
    has_emergency = emergency == "Y"

    checklist = risk.run_pre_investment_checklist(
        symbol, investment, portfolio_val, pe_val, de_val, has_emergency
    )
    risk.print_risk_report(checklist)
    press_enter()


def menu_dcf_calculator(fa: 'FundamentalAnalysis'):
    clear()
    section_header("DCF Intrinsic Value Calculator", "💸")
    print("  Buffett: 'Intrinsic value is the discounted value of future cash flows.'")
    print("  Use this to estimate if a stock is cheap or expensive.\n")

    try:
        eps = float(input_prompt("Current EPS (₹) [from Screener.in]: ") or "50")
        growth_5y = float(input_prompt("Expected EPS growth next 5 years (%): ") or "15")
        terminal_growth = float(input_prompt("Long-term growth rate (%, default 4): ") or "4")
        discount_rate = float(input_prompt("Discount rate / required return (%, default 12): ") or "12")
        current_price = float(input_prompt("Current market price (₹): ") or "500")
    except ValueError:
        print("  ⚠️  Invalid input")
        press_enter()
        return

    result = fa.simple_dcf_valuation(eps, growth_5y, terminal_growth, discount_rate)

    if "error" in result:
        print(f"  ❌ {result['error']}")
        press_enter()
        return

    intrinsic = result['intrinsic_value']
    margin_of_safety = intrinsic * 0.70  # 30% margin of safety
    upside = ((intrinsic - current_price) / current_price) * 100

    print(f"\n  📊 DCF VALUATION RESULTS:")
    print(f"  Current EPS:       {CURRENCY_SYMBOL}{eps:>10,.2f}")
    print(f"  5Y Growth Rate:    {growth_5y:>10.1f}%")
    print(f"  Terminal Growth:   {terminal_growth:>10.1f}%")
    print(f"  Discount Rate:     {discount_rate:>10.1f}%")
    print(f"  {'─'*35}")
    print(f"  DCF Intrinsic Value: {CURRENCY_SYMBOL}{intrinsic:>8,.2f}")
    print(f"  30% Margin of Safety: {CURRENCY_SYMBOL}{margin_of_safety:>8,.2f}")
    print(f"  Current Price:     {CURRENCY_SYMBOL}{current_price:>10,.2f}")
    print(f"  {'─'*35}")

    if current_price <= margin_of_safety:
        print(f"  🟢 GREAT DEAL — Trading {abs(upside):.1f}% below intrinsic value!")
        print(f"  Buffett would likely be interested at this price.")
    elif current_price <= intrinsic:
        print(f"  🟡 FAIR VALUE — Within intrinsic value range")
        print(f"  Acceptable but no margin of safety. Wait for a dip.")
    else:
        overvalued_pct = ((current_price - intrinsic) / intrinsic) * 100
        print(f"  🔴 OVERVALUED — {overvalued_pct:.1f}% above DCF value")
        print(f"  Wait for price to drop to {CURRENCY_SYMBOL}{margin_of_safety:,.0f} or below.")

    print(f"\n  ⚠️  {result['warning']}")
    press_enter()


def menu_reset_portfolio(portfolio: 'PaperPortfolio'):
    clear()
    section_header("Reset Paper Portfolio", "🔄")
    print(f"\n  ⚠️  This will reset your portfolio to {CURRENCY_SYMBOL}{INITIAL_CAPITAL_INR:,.0f}")
    print(f"  All paper trades and holdings will be deleted.")
    confirm = input_prompt("Are you sure? Type RESET to confirm: ").upper()
    if confirm == "RESET":
        msg = portfolio.reset_portfolio()
        print(f"\n  {msg}")
    else:
        print("  ❌ Reset cancelled.")
    press_enter()


# ═══════════════════════════════════════════════════════════════════
# ENTRY POINT
# ═══════════════════════════════════════════════════════════════════

def main():
    """Main entry point."""
    if not MODULES_OK:
        print("\n❌ Cannot start — modules failed to load.")
        print("Run: pip install -r requirements.txt\n")
        sys.exit(1)

    clear()
    banner()
    print("  Loading investment agent...")
    time.sleep(0.5)

    # Initialize all modules
    portfolio = PaperPortfolio()
    research = MarketResearch()
    ta = TechnicalAnalysis()
    fa = FundamentalAnalysis()
    strategy = StrategyEngine()
    risk = RiskManager()

    print(f"\n  ✅ Agent initialized!")
    print(f"  📁 Portfolio: {CURRENCY_SYMBOL}{portfolio.cash:,.2f} cash available")

    # holdings may be of unknown type (Any | dict). Safely compute count.
    try:
        holdings_count = len(portfolio.holdings)  # type: ignore
    except Exception:
        try:
            # If holdings is a dict-like object
            holdings_count = len(getattr(portfolio, 'holdings', {}) or {})
        except Exception:
            holdings_count = 0
    print(f"  📊 Holdings: {holdings_count} positions")
    print(f"  📈 Data: NSE/BSE via Yahoo Finance\n")
    time.sleep(1)

    # Run main menu
    main_menu(portfolio, research, ta, fa, strategy, risk)


if __name__ == "__main__":
    main()
