"""
Risk Manager
=============
Position sizing, risk scoring, drawdown analysis, diversification checker.

"Rule No. 1: Never lose money. Rule No. 2: Never forget Rule No. 1." — Warren Buffett
"The best way to minimize risk is to think." — Charlie Munger
"""

import math
from typing import Dict, List, Optional
from config import RISK_CONFIG, CURRENCY_SYMBOL


class RiskManager:
    """
    Risk assessment and position sizing for portfolio management.
    Implements Buffett's conservative risk framework.
    """

    def __init__(self):
        self.config = RISK_CONFIG

    # ─────────────────────────────────────────────────────
    # POSITION SIZING
    # ─────────────────────────────────────────────────────

    def calculate_position_size(
        self,
        portfolio_value: float,
        stock_price: float,
        conviction: str = "medium",       # low/medium/high
        volatility_pct: float = 25.0,     # annual volatility %
    ) -> Dict:
        """
        Calculate recommended position size using Buffett's conservative approach.
        Higher conviction + lower volatility = larger position (but never >20%).
        """
        # Max position limits by conviction
        max_pct = {
            "low": self.config['MAX_POSITION_SIZE_PCT'] * 0.4,      # 8%
            "medium": self.config['MAX_POSITION_SIZE_PCT'] * 0.6,   # 12%
            "high": self.config['MAX_POSITION_SIZE_PCT'],            # 20%
        }.get(conviction, self.config['MAX_POSITION_SIZE_PCT'] * 0.6)

        # Volatility adjustment: high volatility = smaller position
        volatility_factor = max(0.5, 1 - (volatility_pct - 15) / 100)
        adjusted_pct = max_pct * volatility_factor

        # Capital to deploy
        position_value = portfolio_value * adjusted_pct / 100
        shares = math.floor(position_value / stock_price)
        actual_value = shares * stock_price
        actual_pct = (actual_value / portfolio_value) * 100

        # Kelly criterion (conservative: use 1/4 Kelly)
        # Simplified: assume win rate 55%, avg win = avg loss
        win_rate = 0.55
        edge = win_rate - (1 - win_rate)
        kelly_pct = edge * self.config['KELLY_FRACTION'] * 100

        return {
            "recommended_pct": round(adjusted_pct, 1),
            "recommended_value": round(position_value, 2),
            "recommended_shares": shares,
            "actual_value": round(actual_value, 2),
            "actual_pct": round(actual_pct, 1),
            "kelly_pct": round(kelly_pct, 1),
            "stop_loss_price": round(stock_price * (1 - self.config['STOP_LOSS_PCT'] / 100), 2),
            "stop_loss_value_at_risk": round(actual_value * self.config['STOP_LOSS_PCT'] / 100, 2),
            "conviction": conviction,
            "note": f"Max position: {self.config['MAX_POSITION_SIZE_PCT']}% of portfolio. "
                    f"Diversify across at least {self.config['MIN_DIVERSIFICATION']} holdings.",
        }

    # ─────────────────────────────────────────────────────
    # PORTFOLIO RISK SCORE
    # ─────────────────────────────────────────────────────

    def assess_portfolio_risk(self, holdings: Dict[str, Dict]) -> Dict:
        """
        Assess overall portfolio risk.
        holdings: {symbol: {value, sector, beta, weight_pct}}
        """
        if not holdings:
            return {"error": "No holdings to assess"}

        total_value = sum(h.get('value', 0) for h in holdings.values())
        risks = []
        warnings = []
        risk_score = 100  # Start at max safety, deduct for risks

        # Check concentration risk
        for symbol, data in holdings.items():
            weight = (data.get('value', 0) / total_value) * 100 if total_value > 0 else 0
            if weight > self.config['MAX_POSITION_SIZE_PCT']:
                warnings.append(
                    f"⚠️  {symbol}: {weight:.1f}% — exceeds max position size "
                    f"({self.config['MAX_POSITION_SIZE_PCT']}%)")
                risk_score -= 10

        # Check sector concentration
        sector_values = {}
        for symbol, data in holdings.items():
            sector = data.get('sector', 'Unknown')
            sector_values[sector] = sector_values.get(sector, 0) + data.get('value', 0)

        for sector, value in sector_values.items():
            sector_pct = (value / total_value) * 100 if total_value > 0 else 0
            if sector_pct > self.config['MAX_SECTOR_EXPOSURE_PCT']:
                warnings.append(
                    f"⚠️  {sector} sector: {sector_pct:.1f}% — over-concentrated "
                    f"(max {self.config['MAX_SECTOR_EXPOSURE_PCT']}%)")
                risk_score -= 10

        # Check diversification
        num_holdings = len(holdings)
        if num_holdings < self.config['MIN_DIVERSIFICATION']:
            warnings.append(
                f"⚠️  Only {num_holdings} holdings — too concentrated. "
                f"Minimum recommended: {self.config['MIN_DIVERSIFICATION']}")
            risk_score -= 15

        # Weighted beta calculation
        weighted_beta = 0
        beta_count = 0
        for symbol, data in holdings.items():
            beta = data.get('beta')
            if beta is not None:
                weight = (data.get('value', 0) / total_value) if total_value > 0 else 0
                weighted_beta += beta * weight
                beta_count += 1

        if beta_count > 0:
            if weighted_beta > 1.5:
                warnings.append(f"⚠️  High portfolio beta ({weighted_beta:.2f}) — very volatile vs market")
                risk_score -= 10
            elif weighted_beta < 0.7:
                risks.append(f"✅ Low portfolio beta ({weighted_beta:.2f}) — defensive portfolio")

        # Check for cash allocation
        cash_pct = sum((h.get('value', 0) / total_value) * 100
                       for s, h in holdings.items()
                       if 'cash' in s.lower() or 'liquid' in s.lower()) if total_value > 0 else 0

        if cash_pct < 5:
            warnings.append("⚠️  No emergency cash buffer — maintain 5-10% in liquid funds")
            risk_score -= 5

        # Final risk level
        risk_score = max(0, min(100, risk_score))
        if risk_score >= 80:
            risk_level = "LOW RISK ✅"
        elif risk_score >= 60:
            risk_level = "MODERATE RISK 🟡"
        elif risk_score >= 40:
            risk_level = "HIGH RISK ⚠️"
        else:
            risk_level = "VERY HIGH RISK 🔴"

        return {
            "risk_score": risk_score,
            "risk_level": risk_level,
            "num_holdings": num_holdings,
            "total_value": round(total_value, 2),
            "num_sectors": len(sector_values),
            "sector_breakdown": {s: round((v/total_value)*100, 1) for s, v in sector_values.items()},
            "weighted_beta": round(weighted_beta, 2) if beta_count > 0 else None,
            "warnings": warnings,
            "positives": risks,
            "buffett_note": "A well-diversified portfolio of quality businesses, held long-term, "
                           "is the safest way to build wealth.",
        }

    # ─────────────────────────────────────────────────────
    # DRAWDOWN ANALYSIS
    # ─────────────────────────────────────────────────────

    def analyze_drawdown(self, price_series, portfolio_values: list) -> Dict:
        """
        Calculate maximum drawdown and recovery analysis.
        Helps understand worst-case scenario.
        """
        import numpy as np
        if not portfolio_values or len(portfolio_values) < 2:
            return {"error": "Insufficient data"}

        values = portfolio_values
        peak = values[0]
        max_drawdown = 0
        current_drawdown = 0
        drawdown_periods = []
        in_drawdown = False
        dd_start = 0

        for i, value in enumerate(values):
            if value > peak:
                if in_drawdown:
                    drawdown_periods.append({
                        "start": dd_start,
                        "end": i,
                        "duration": i - dd_start,
                        "max_dd": current_drawdown
                    })
                    in_drawdown = False
                peak = value
                current_drawdown = 0
            else:
                dd = ((value - peak) / peak) * 100
                current_drawdown = min(current_drawdown, dd)
                if dd < -5 and not in_drawdown:
                    in_drawdown = True
                    dd_start = i
                max_drawdown = min(max_drawdown, dd)

        current_value = values[-1]
        current_dd = ((current_value - peak) / peak) * 100 if peak > 0 else 0

        return {
            "max_drawdown_pct": round(max_drawdown, 2),
            "current_drawdown_pct": round(current_dd, 2),
            "current_value": round(current_value, 2),
            "peak_value": round(peak, 2),
            "recovery_needed_pct": round(abs(current_dd) / (1 + current_dd / 100), 2) if current_dd < 0 else 0,
            "num_drawdown_periods": len(drawdown_periods),
            "note": f"A {abs(max_drawdown):.1f}% drawdown requires a "
                    f"{abs(max_drawdown)/(1-abs(max_drawdown)/100):.1f}% recovery to break even.",
        }

    # ─────────────────────────────────────────────────────
    # RISK CHECKLIST
    # ─────────────────────────────────────────────────────

    def run_pre_investment_checklist(
        self,
        stock_symbol: str,
        investment_amount: float,
        portfolio_value: float,
        pe_ratio: Optional[float] = None,
        debt_equity: Optional[float] = None,
        has_emergency_fund: bool = True,
    ) -> Dict:
        """
        Run Buffett's pre-investment checklist before buying any stock.
        Flags potential risks and gives go/no-go recommendation.
        """
        checks = []
        passed = 0
        total = 0

        def add_check(name, condition, pass_msg, fail_msg):
            nonlocal passed, total
            total += 1
            status = "✅" if condition else "❌"
            message = pass_msg if condition else fail_msg
            if condition:
                passed += 1
            checks.append({"check": name, "status": status, "message": message})

        # 1. Emergency fund check
        add_check(
            "Emergency Fund",
            has_emergency_fund,
            "Emergency fund is in place",
            "⚠️  Set up 3-6 month emergency fund FIRST before investing"
        )

        # 2. Position size check
        position_pct = (investment_amount / portfolio_value) * 100 if portfolio_value > 0 else 100
        add_check(
            "Position Size",
            position_pct <= self.config['MAX_POSITION_SIZE_PCT'],
            f"Position size {position_pct:.1f}% is within limits",
            f"Position {position_pct:.1f}% exceeds max {self.config['MAX_POSITION_SIZE_PCT']}% — reduce!"
        )

        # 3. P/E ratio check
        if pe_ratio is not None:
            add_check(
                "Valuation (P/E)",
                0 < pe_ratio < 30,
                f"P/E {pe_ratio:.1f} is reasonable",
                f"P/E {pe_ratio:.1f} is {'negative/loss-making' if pe_ratio <= 0 else 'very high (>30)'}"
            )

        # 4. Debt check
        if debt_equity is not None:
            add_check(
                "Debt Level",
                debt_equity < 1.0,
                f"D/E {debt_equity:.2f} — manageable debt",
                f"D/E {debt_equity:.2f} — high debt, risky investment"
            )

        # 5. Can you afford to lose this?
        loss_scenario = investment_amount * 0.3  # 30% potential loss
        add_check(
            "Affordability",
            loss_scenario <= portfolio_value * 0.05,
            "Potential loss is within acceptable range",
            f"Potential 30% loss (₹{loss_scenario:,.0f}) is significant — reconsider amount"
        )

        # 6. Long-term conviction
        add_check(
            "10-Year Test",
            True,  # Reminder — user should self-assess
            "Ask yourself: 'Would I be comfortable holding this for 10 years?' (User to verify)",
            "Cannot auto-verify long-term conviction — do your research"
        )

        pass_rate = (passed / total) * 100 if total > 0 else 0

        if pass_rate >= 80:
            verdict = "✅ GO — Checklist mostly passed"
            advice = "Consider proceeding. Do deeper fundamental research first."
        elif pass_rate >= 60:
            verdict = "🟡 CAUTION — Some concerns"
            advice = "Address the failed checks before investing."
        else:
            verdict = "❌ NO-GO — Multiple red flags"
            advice = "Don't invest until red flags are resolved."

        return {
            "symbol": stock_symbol,
            "investment_amount": investment_amount,
            "checks": checks,
            "passed": passed,
            "total": total,
            "pass_rate": round(pass_rate, 1),
            "verdict": verdict,
            "advice": advice,
            "buffett_wisdom": "Before every investment, ask: 'What is the probability of permanent capital loss?'"
        }

    def print_risk_report(self, checklist: Dict):
        """Print formatted risk checklist report."""
        print(f"\n{'='*60}")
        print(f"  🔍 PRE-INVESTMENT RISK CHECKLIST: {checklist['symbol']}")
        print(f"  Investment Amount: {CURRENCY_SYMBOL}{checklist['investment_amount']:,.0f}")
        print(f"{'='*60}")

        for check in checklist['checks']:
            print(f"  {check['status']} {check['check']}: {check['message']}")

        print(f"\n  Score: {checklist['passed']}/{checklist['total']} "
              f"({checklist['pass_rate']:.0f}%)")
        print(f"  Verdict: {checklist['verdict']}")
        print(f"  Advice: {checklist['advice']}")
        print(f"\n  💬 {checklist['buffett_wisdom']}")
        print(f"{'='*60}")
