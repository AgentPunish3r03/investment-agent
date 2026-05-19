"""
Portfolio Manager — Paper Trading Engine
==========================================
Simulate trades, track P&L, monitor performance.

"The most important investment you can make is in yourself." — Warren Buffett
Paper trading: Learn the game without risking real money.
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional
from config import (PORTFOLIO_FILE, TRADES_LOG_FILE, WATCHLIST_FILE,
                    INITIAL_CAPITAL_INR, CURRENCY_SYMBOL, DISPLAY_CONFIG,
                    BROKERAGE_FEE_PERCENT, STT_DELIVERY, STAMP_DUTY)


class PaperPortfolio:
    """
    Paper trading portfolio with realistic Indian market transaction costs.
    Tracks positions, P&L, and performance metrics.
    """

    def __init__(self):
        self.portfolio_file = PORTFOLIO_FILE
        self.trades_file = TRADES_LOG_FILE
        self.watchlist_file = WATCHLIST_FILE
        self._load_portfolio()

    # ─────────────────────────────────────────────────────
    # PERSISTENCE
    # ─────────────────────────────────────────────────────

    def _load_portfolio(self):
        """Load portfolio state from file."""
        if os.path.exists(self.portfolio_file):
            with open(self.portfolio_file, 'r') as f:
                data = json.load(f)
            self.cash = data.get('cash', INITIAL_CAPITAL_INR)
            self.holdings = data.get('holdings', {})
            self.total_invested = data.get('total_invested', 0)
            self.created_at = data.get('created_at', datetime.now().isoformat())
        else:
            self.cash = INITIAL_CAPITAL_INR
            self.holdings = {}
            self.total_invested = 0
            self.created_at = datetime.now().isoformat()
            self._save_portfolio()

        if os.path.exists(self.trades_file):
            with open(self.trades_file, 'r') as f:
                self.trades_log = json.load(f)
        else:
            self.trades_log = []

        if os.path.exists(self.watchlist_file):
            with open(self.watchlist_file, 'r') as f:
                self.watchlist = json.load(f)
        else:
            self.watchlist = {}

    def _save_portfolio(self):
        """Save portfolio state to file."""
        data = {
            'cash': round(self.cash, 2),
            'holdings': self.holdings,
            'total_invested': round(self.total_invested, 2),
            'created_at': self.created_at,
            'last_updated': datetime.now().isoformat(),
        }
        os.makedirs(os.path.dirname(self.portfolio_file), exist_ok=True)
        with open(self.portfolio_file, 'w') as f:
            json.dump(data, f, indent=2)

    def _save_trades(self):
        """Save trades log to file."""
        with open(self.trades_file, 'w') as f:
            json.dump(self.trades_log, f, indent=2)

    def _save_watchlist(self):
        """Save watchlist to file."""
        with open(self.watchlist_file, 'w') as f:
            json.dump(self.watchlist, f, indent=2)

    # ─────────────────────────────────────────────────────
    # TRANSACTION COSTS (Real Indian Market Costs)
    # ─────────────────────────────────────────────────────

    def calculate_transaction_costs(self, price: float, quantity: int,
                                     trade_type: str = "buy") -> Dict:
        """
        Calculate realistic NSE transaction costs.
        Zerodha delivery: 0 brokerage on equity delivery (as of 2024).
        """
        trade_value = price * quantity

        # Zerodha: ₹0 brokerage for equity delivery
        brokerage = 0  # Zerodha equity delivery is FREE

        # STT (Securities Transaction Tax)
        stt = trade_value * STT_DELIVERY / 100  # 0.1% on both buy and sell

        # Exchange Transaction Charges (NSE: 0.00297%)
        exchange_charges = trade_value * 0.00297 / 100

        # SEBI Charges (0.0001%)
        sebi_charges = trade_value * 0.0001 / 100

        # Stamp Duty (0.015% on buy side only)
        stamp_duty = (trade_value * STAMP_DUTY / 100) if trade_type == "buy" else 0

        # GST on brokerage + exchange charges (18%)
        gst = (brokerage + exchange_charges) * 0.18

        total_charges = brokerage + stt + exchange_charges + sebi_charges + stamp_duty + gst
        total_charges = round(total_charges, 2)

        return {
            "trade_value": round(trade_value, 2),
            "brokerage": round(brokerage, 2),
            "stt": round(stt, 2),
            "exchange_charges": round(exchange_charges, 4),
            "sebi_charges": round(sebi_charges, 4),
            "stamp_duty": round(stamp_duty, 4),
            "gst": round(gst, 4),
            "total_charges": total_charges,
            "effective_cost_pct": round((total_charges / trade_value) * 100, 4) if trade_value > 0 else 0,
        }

    # ─────────────────────────────────────────────────────
    # BUY / SELL
    # ─────────────────────────────────────────────────────

    def buy(self, symbol: str, quantity: int, price: float,
             notes: str = "") -> Dict:
        """Execute a paper buy order."""
        if not symbol.endswith('.NS') and not symbol.endswith('.BO'):
            symbol += '.NS'

        costs = self.calculate_transaction_costs(price, quantity, "buy")
        total_cost = costs['trade_value'] + costs['total_charges']

        if total_cost > self.cash:
            return {
                "success": False,
                "message": f"Insufficient cash. Required: {CURRENCY_SYMBOL}{total_cost:,.2f}, "
                           f"Available: {CURRENCY_SYMBOL}{self.cash:,.2f}"
            }

        if quantity <= 0:
            return {"success": False, "message": "Quantity must be positive"}

        # Update holding
        if symbol in self.holdings:
            old = self.holdings[symbol]
            new_qty = old['quantity'] + quantity
            new_avg = ((old['avg_price'] * old['quantity']) +
                       (price * quantity)) / new_qty
            self.holdings[symbol] = {
                'symbol': symbol,
                'quantity': new_qty,
                'avg_price': round(new_avg, 4),
                'total_invested': round(old['total_invested'] + total_cost, 2),
                'first_buy_date': old.get('first_buy_date', datetime.now().isoformat()),
                'last_buy_date': datetime.now().isoformat(),
                'sector': old.get('sector', 'Unknown'),
            }
        else:
            self.holdings[symbol] = {
                'symbol': symbol,
                'quantity': quantity,
                'avg_price': round(price, 4),
                'total_invested': round(total_cost, 2),
                'first_buy_date': datetime.now().isoformat(),
                'last_buy_date': datetime.now().isoformat(),
                'sector': 'Unknown',
            }

        self.cash -= total_cost
        self.total_invested += total_cost

        # Log trade
        trade = {
            'type': 'BUY',
            'symbol': symbol,
            'quantity': quantity,
            'price': price,
            'trade_value': costs['trade_value'],
            'charges': costs['total_charges'],
            'total_cost': round(total_cost, 2),
            'cash_after': round(self.cash, 2),
            'timestamp': datetime.now().isoformat(),
            'notes': notes,
        }
        self.trades_log.append(trade)

        self._save_portfolio()
        self._save_trades()

        return {
            "success": True,
            "message": f"✅ BUY: {quantity} shares of {symbol.replace('.NS', '')} @ "
                       f"{CURRENCY_SYMBOL}{price:,.2f}",
            "trade_value": costs['trade_value'],
            "charges": costs['total_charges'],
            "total_cost": round(total_cost, 2),
            "cash_remaining": round(self.cash, 2),
            "trade": trade,
        }

    def sell(self, symbol: str, quantity: int, price: float,
              notes: str = "") -> Dict:
        """Execute a paper sell order."""
        if not symbol.endswith('.NS') and not symbol.endswith('.BO'):
            symbol += '.NS'

        if symbol not in self.holdings:
            return {"success": False, "message": f"No holdings found for {symbol}"}

        holding = self.holdings[symbol]
        if quantity > holding['quantity']:
            return {
                "success": False,
                "message": f"Cannot sell {quantity} shares. Only have {holding['quantity']}"
            }

        costs = self.calculate_transaction_costs(price, quantity, "sell")
        proceeds = costs['trade_value'] - costs['total_charges']

        # Calculate P&L
        avg_buy_price = holding['avg_price']
        pnl = (price - avg_buy_price) * quantity - costs['total_charges']
        pnl_pct = ((price - avg_buy_price) / avg_buy_price) * 100

        # Check LTCG vs STCG
        buy_date = datetime.fromisoformat(holding.get('first_buy_date', datetime.now().isoformat()))
        holding_days = (datetime.now() - buy_date).days
        tax_type = "LTCG (10%)" if holding_days > 365 else "STCG (15%)"

        # Update holdings
        if quantity == holding['quantity']:
            del self.holdings[symbol]
        else:
            new_qty = holding['quantity'] - quantity
            self.holdings[symbol] = {
                **holding,
                'quantity': new_qty,
                'total_invested': round((holding['total_invested'] / holding['quantity']) * new_qty, 2),
            }

        self.cash += proceeds

        # Log trade
        trade = {
            'type': 'SELL',
            'symbol': symbol,
            'quantity': quantity,
            'price': price,
            'avg_buy_price': round(avg_buy_price, 4),
            'trade_value': costs['trade_value'],
            'charges': costs['total_charges'],
            'net_proceeds': round(proceeds, 2),
            'pnl': round(pnl, 2),
            'pnl_pct': round(pnl_pct, 2),
            'holding_days': holding_days,
            'tax_type': tax_type,
            'cash_after': round(self.cash, 2),
            'timestamp': datetime.now().isoformat(),
            'notes': notes,
        }
        self.trades_log.append(trade)

        self._save_portfolio()
        self._save_trades()

        pnl_sign = "+" if pnl >= 0 else ""
        return {
            "success": True,
            "message": f"{'✅' if pnl >= 0 else '📉'} SELL: {quantity} shares of "
                       f"{symbol.replace('.NS', '')} @ {CURRENCY_SYMBOL}{price:,.2f}",
            "pnl": round(pnl, 2),
            "pnl_pct": round(pnl_pct, 2),
            "pnl_display": f"{pnl_sign}{CURRENCY_SYMBOL}{abs(pnl):,.2f} ({pnl_sign}{pnl_pct:.1f}%)",
            "holding_days": holding_days,
            "tax_type": tax_type,
            "net_proceeds": round(proceeds, 2),
            "cash_after": round(self.cash, 2),
            "trade": trade,
        }

    # ─────────────────────────────────────────────────────
    # PORTFOLIO SUMMARY
    # ─────────────────────────────────────────────────────

    def get_portfolio_summary(self, current_prices: Dict[str, float] = None) -> Dict:
        """
        Get complete portfolio summary with P&L.
        current_prices: {symbol: price} — if None, uses avg buy price (no market data)
        """
        holdings_detail = []
        total_current_value = 0
        total_invested_value = 0

        for symbol, holding in self.holdings.items():
            qty = holding['quantity']
            avg_price = holding['avg_price']
            invested = avg_price * qty

            # Get current price
            if current_prices and symbol in current_prices:
                curr_price = current_prices[symbol]
            else:
                curr_price = avg_price  # Fallback to avg price if no market data

            current_value = curr_price * qty
            unrealized_pnl = current_value - invested
            unrealized_pnl_pct = (unrealized_pnl / invested * 100) if invested > 0 else 0

            # Days held
            buy_date = datetime.fromisoformat(holding.get('first_buy_date', datetime.now().isoformat()))
            days_held = (datetime.now() - buy_date).days

            holdings_detail.append({
                "symbol": symbol.replace('.NS', ''),
                "quantity": qty,
                "avg_price": round(avg_price, 2),
                "current_price": round(curr_price, 2),
                "invested": round(invested, 2),
                "current_value": round(current_value, 2),
                "unrealized_pnl": round(unrealized_pnl, 2),
                "unrealized_pnl_pct": round(unrealized_pnl_pct, 2),
                "days_held": days_held,
                "tax_status": "LTCG eligible" if days_held > 365 else f"STCG ({days_held}d)",
            })

            total_current_value += current_value
            total_invested_value += invested

        # Overall metrics
        total_portfolio_value = total_current_value + self.cash
        total_pnl = total_current_value - total_invested_value
        total_pnl_pct = (total_pnl / total_invested_value * 100) if total_invested_value > 0 else 0

        initial_capital = INITIAL_CAPITAL_INR
        portfolio_return = ((total_portfolio_value - initial_capital) / initial_capital * 100)

        return {
            "cash": round(self.cash, 2),
            "equity_value": round(total_current_value, 2),
            "total_portfolio_value": round(total_portfolio_value, 2),
            "total_invested_in_stocks": round(total_invested_value, 2),
            "total_unrealized_pnl": round(total_pnl, 2),
            "total_unrealized_pnl_pct": round(total_pnl_pct, 2),
            "initial_capital": initial_capital,
            "overall_return_pct": round(portfolio_return, 2),
            "holdings": holdings_detail,
            "num_holdings": len(holdings_detail),
            "total_trades": len(self.trades_log),
        }

    def print_portfolio(self, current_prices: Dict[str, float] = None):
        """Print a formatted portfolio statement."""
        summary = self.get_portfolio_summary(current_prices)

        print(f"\n{'='*70}")
        print(f"  💼  PAPER PORTFOLIO — Buffett-Munger Investment Agent")
        print(f"  {datetime.now().strftime(DISPLAY_CONFIG['DATETIME_FORMAT'])}")
        print(f"{'='*70}")

        # Portfolio value
        pnl_sign = "+" if summary['total_unrealized_pnl'] >= 0 else ""
        pnl_color = "\033[92m" if summary['total_unrealized_pnl'] >= 0 else "\033[91m"
        reset = "\033[0m"

        print(f"\n  💰 PORTFOLIO VALUE: {CURRENCY_SYMBOL}{summary['total_portfolio_value']:>12,.2f}")
        print(f"  💵 Cash:            {CURRENCY_SYMBOL}{summary['cash']:>12,.2f}")
        print(f"  📈 Equity:          {CURRENCY_SYMBOL}{summary['equity_value']:>12,.2f}")
        print(f"  📊 Initial Capital: {CURRENCY_SYMBOL}{summary['initial_capital']:>12,.2f}")
        print(f"  {'─'*40}")
        print(f"  {'Overall Return:':<25} "
              f"{pnl_color}{pnl_sign}{summary['overall_return_pct']:.2f}%{reset}")
        print(f"  {'Unrealized P&L:':<25} "
              f"{pnl_color}{pnl_sign}{CURRENCY_SYMBOL}{abs(summary['total_unrealized_pnl']):,.2f} "
              f"({pnl_sign}{summary['total_unrealized_pnl_pct']:.2f}%){reset}")

        if summary['holdings']:
            print(f"\n  📊 HOLDINGS ({summary['num_holdings']}):")
            print(f"  {'Symbol':<12} {'Qty':>5} {'Avg ₹':>10} {'Curr ₹':>10} "
                  f"{'Value ₹':>12} {'P&L ₹':>10} {'P&L %':>8} {'Status'}")
            print(f"  {'─'*85}")

            for h in summary['holdings']:
                pnl_disp = f"{'+' if h['unrealized_pnl'] >= 0 else ''}{h['unrealized_pnl']:,.0f}"
                pnl_pct_disp = f"{'+' if h['unrealized_pnl_pct'] >= 0 else ''}{h['unrealized_pnl_pct']:.1f}%"
                print(f"  {h['symbol']:<12} {h['quantity']:>5} "
                      f"{h['avg_price']:>10,.2f} {h['current_price']:>10,.2f} "
                      f"{h['current_value']:>12,.2f} {pnl_disp:>10} "
                      f"{pnl_pct_disp:>8} {h['tax_status']}")
        else:
            print(f"\n  📭 No holdings yet. Start buying!")
            print(f"     Suggested: Buy 4 units of NIFTYBEES @ ~₹250/unit")

        print(f"\n  Total Trades Executed: {summary['total_trades']}")
        print(f"\n  💡 'The stock market is designed to transfer money from the")
        print(f"      Active to the Patient.' — Warren Buffett")
        print(f"{'='*70}")

    # ─────────────────────────────────────────────────────
    # WATCHLIST
    # ─────────────────────────────────────────────────────

    def add_to_watchlist(self, symbol: str, target_buy_price: float,
                          reason: str = "") -> str:
        """Add a stock to watchlist with target buy price."""
        if not symbol.endswith('.NS') and not symbol.endswith('.BO'):
            symbol += '.NS'
        self.watchlist[symbol] = {
            "symbol": symbol,
            "target_buy_price": target_buy_price,
            "reason": reason,
            "added_date": datetime.now().isoformat(),
        }
        self._save_watchlist()
        return f"✅ Added {symbol.replace('.NS', '')} to watchlist. Target: {CURRENCY_SYMBOL}{target_buy_price:,.2f}"

    def print_watchlist(self):
        """Print the watchlist."""
        if not self.watchlist:
            print("  📋 Watchlist is empty. Add stocks with the watchlist command.")
            return

        print(f"\n  📋 WATCHLIST ({len(self.watchlist)} stocks):")
        print(f"  {'Symbol':<15} {'Target ₹':>10} {'Added':<15} {'Reason'}")
        print(f"  {'─'*70}")
        for symbol, data in self.watchlist.items():
            date = datetime.fromisoformat(data['added_date']).strftime('%d-%b-%Y')
            print(f"  {symbol.replace('.NS', ''):<15} "
                  f"{CURRENCY_SYMBOL}{data['target_buy_price']:>9,.2f} "
                  f"{date:<15} {data.get('reason', '')[:30]}")

    # ─────────────────────────────────────────────────────
    # TRADE HISTORY
    # ─────────────────────────────────────────────────────

    def print_trade_history(self, last_n: int = 10):
        """Print recent trade history."""
        if not self.trades_log:
            print("  📜 No trades executed yet.")
            return

        trades = self.trades_log[-last_n:]
        print(f"\n  📜 TRADE HISTORY (last {min(last_n, len(trades))}):")
        print(f"  {'Date':<18} {'Type':<6} {'Symbol':<12} {'Qty':>5} "
              f"{'Price':>10} {'Value':>12} {'P&L':>10}")
        print(f"  {'─'*75}")

        for t in reversed(trades):
            date = datetime.fromisoformat(t['timestamp']).strftime('%d-%b-%y %H:%M')
            pnl_str = f"+{CURRENCY_SYMBOL}{t['pnl']:,.0f}" if t.get('pnl', 0) >= 0 else \
                      f"-{CURRENCY_SYMBOL}{abs(t.get('pnl', 0)):,.0f}" if 'pnl' in t else "—"
            print(f"  {date:<18} {t['type']:<6} "
                  f"{t['symbol'].replace('.NS', ''):<12} {t['quantity']:>5} "
                  f"{CURRENCY_SYMBOL}{t['price']:>9,.2f} "
                  f"{CURRENCY_SYMBOL}{t['trade_value']:>11,.2f} "
                  f"{pnl_str:>10}")

    def reset_portfolio(self):
        """Reset paper portfolio to initial state."""
        self.cash = INITIAL_CAPITAL_INR
        self.holdings = {}
        self.total_invested = 0
        self.trades_log = []
        self.created_at = datetime.now().isoformat()
        self._save_portfolio()
        self._save_trades()
        return f"✅ Portfolio reset to {CURRENCY_SYMBOL}{INITIAL_CAPITAL_INR:,.0f}"
