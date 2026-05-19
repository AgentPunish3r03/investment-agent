"""
Strategy Engine
================
All 35+ investment strategies mapped and applied for Indian market beginners.
Generates personalized recommendations based on capital, risk, and goals.

"The investor's chief problem — even his worst enemy — is likely to be himself." — Benjamin Graham
"""

from typing import Dict, List, Optional
from dataclasses import dataclass
from config import (BEGINNER_ETFS, SIP_CONFIG, CURRENCY_SYMBOL,
                    BUFFETT_PRINCIPLES, MUNGER_PRINCIPLES)
from modules.knowledge_base import (INVESTMENT_TECHNIQUES, BEGINNER_PATHWAY,
                                    RiskLevel, ExpertiseLevel, get_top_picks)
import random


@dataclass
class InvestmentPlan:
    """A personalized investment plan."""
    capital: float
    monthly_savings: float
    risk_tolerance: str
    time_horizon_years: int
    primary_goal: str
    allocations: Dict[str, float]          # asset -> percentage
    specific_instruments: List[str]
    monthly_sip_plan: Dict[str, float]     # instrument -> monthly amount
    tax_savings_plan: Dict[str, float]
    expected_return_range: str
    key_actions: List[str]
    warnings: List[str]
    buffett_wisdom: str


class StrategyEngine:
    """
    Generates investment strategies and recommendations.
    Core philosophy: Keep it simple, low cost, long-term, diversified.
    """

    def __init__(self):
        self.techniques = INVESTMENT_TECHNIQUES

    # ─────────────────────────────────────────────────────
    # PERSONALIZED STRATEGY GENERATOR
    # ─────────────────────────────────────────────────────

    def generate_beginner_plan(
        self,
        capital: float = 25000,
        monthly_savings: float = 2000,
        age: int = 25,
        risk_tolerance: str = "moderate",   # low/moderate/high
        time_horizon_years: int = 10,
        goal: str = "wealth creation"
    ) -> InvestmentPlan:
        """
        Generate a complete, personalized investment plan.
        Buffett-approved strategy for Indian market beginners.
        """

        # Determine equity allocation by age
        equity_pct = max(40, min(90, 100 - age))  # 100 minus age rule
        if risk_tolerance == "low":
            equity_pct = max(40, equity_pct - 20)
        elif risk_tolerance == "high":
            equity_pct = min(90, equity_pct + 10)

        debt_pct = min(30, 100 - equity_pct - 10)
        gold_pct = 10
        cash_pct = max(0, 100 - equity_pct - debt_pct - gold_pct)

        allocations = {
            "Equity (Nifty 50 + Next 50 ETF/Index)": equity_pct,
            "Debt (PPF + Liquid Fund)": debt_pct,
            "Gold (SGB / Gold ETF)": gold_pct,
        }
        if cash_pct > 0:
            allocations["Emergency Fund (Liquid)"] = cash_pct

        # Specific instruments
        instruments = []
        if capital >= 1000:
            instruments.append("NIFTYBEES.NS — Core Nifty 50 ETF (★ Primary holding)")
        if capital >= 5000:
            instruments.append("UTI Nifty 50 Index Fund (Direct) — for SIP")
        if capital >= 2500:
            instruments.append("PPF Account — Tax-free debt, 7.1% p.a.")
        if capital >= 1000:
            instruments.append("GOLDBEES.NS — Gold ETF for inflation hedge")
        if capital >= 10000:
            instruments.append("JUNIORBEES.NS — Nifty Next 50 for mid-cap exposure")
        if time_horizon_years >= 5 and monthly_savings >= 500:
            instruments.append("ELSS Fund (Axis/Parag Parikh) — 80C tax saving + equity growth")

        # Monthly SIP plan
        monthly_equity = (monthly_savings * equity_pct / 100)
        monthly_debt = (monthly_savings * debt_pct / 100)
        monthly_gold = (monthly_savings * gold_pct / 100)

        monthly_sip = {}
        if monthly_equity >= 500:
            monthly_sip["UTI Nifty 50 Index Fund (Direct)"] = round(monthly_equity * 0.6, 0)
            if monthly_equity * 0.4 >= 500:
                monthly_sip["Parag Parikh Flexi Cap (Direct)"] = round(monthly_equity * 0.4, 0)
            else:
                monthly_sip["UTI Nifty 50 Index Fund (Direct)"] = round(monthly_equity, 0)

        if monthly_debt >= 500:
            monthly_sip["PPF Monthly Contribution"] = round(monthly_debt, 0)

        if monthly_gold >= 200:
            monthly_sip["GOLDBEES ETF (monthly buy)"] = round(monthly_gold, 0)

        # Tax savings plan
        tax_savings = {}
        annual_savings = monthly_savings * 12
        if annual_savings >= 6000:
            elss_amount = min(150000, annual_savings * 0.3)
            tax_savings["ELSS Fund (Sec 80C)"] = round(elss_amount, 0)
        if annual_savings >= 6000:
            tax_savings["PPF Contribution (Sec 80C)"] = min(150000, round(annual_savings * 0.2, 0))
        tax_savings["NPS Tier 1 (Sec 80CCD-1B)"] = 50000  # Extra ₹50K deduction

        # Expected returns
        blended_return = (equity_pct * 0.12 + debt_pct * 0.07 + gold_pct * 0.09) / 100

        # Key actions in priority order
        key_actions = [
            "🏦 Step 1: Open Zerodha or Groww account (demat + trading) — FREE",
            "🏛️  Step 2: Open PPF account at SBI/HDFC/Post Office — ₹500 minimum",
            f"📈 Step 3: Set up SIP of ₹{monthly_savings:,.0f}/month split across above instruments",
            "⚡ Step 4: Set up auto-debit mandate so SIP runs automatically",
            "📚 Step 5: Read 'The Psychology of Money' by Morgan Housel",
            "🔄 Step 6: Review portfolio ONCE per year. Never react to daily news.",
            f"📊 Step 7: Increase SIP by {SIP_CONFIG['EXPECTED_ANNUAL_RETURN']//10}% every year with salary hike",
            "🎯 Step 8: Add ELSS fund when approaching tax deadline (March)",
        ]

        warnings = [
            "⚠️  NEVER stop SIP during market crashes — that's when you buy cheap!",
            "⚠️  Ignore daily market news — it's designed to make you emotional",
            "⚠️  Do NOT invest emergency fund in equity",
            "⚠️  Avoid checking portfolio daily — monthly or quarterly is enough",
            "⚠️  Don't try to time the market — 'time IN market > timing the market'",
        ]

        buffett_wisdom = random.choice(BUFFETT_PRINCIPLES)

        return InvestmentPlan(
            capital=capital,
            monthly_savings=monthly_savings,
            risk_tolerance=risk_tolerance,
            time_horizon_years=time_horizon_years,
            primary_goal=goal,
            allocations=allocations,
            specific_instruments=instruments,
            monthly_sip_plan=monthly_sip,
            tax_savings_plan=tax_savings,
            expected_return_range=f"{blended_return*100-2:.0f}-{blended_return*100+3:.0f}% p.a.",
            key_actions=key_actions,
            warnings=warnings,
            buffett_wisdom=buffett_wisdom,
        )

    def print_investment_plan(self, plan: InvestmentPlan):
        """Print the personalized investment plan."""
        print(f"\n{'='*65}")
        print(f"  💼  YOUR PERSONALIZED INVESTMENT PLAN")
        print(f"      Capital: {CURRENCY_SYMBOL}{plan.capital:,.0f} | "
              f"Monthly: {CURRENCY_SYMBOL}{plan.monthly_savings:,.0f}")
        print(f"      Goal: {plan.primary_goal} | Horizon: {plan.time_horizon_years} years")
        print(f"{'='*65}")

        print(f"\n  📊 RECOMMENDED ALLOCATION:")
        for asset, pct in plan.allocations.items():
            bar = "█" * (pct // 5)
            amount = round(plan.capital * pct / 100)
            print(f"  {asset:<40} {bar:<20} {pct}% ({CURRENCY_SYMBOL}{amount:,.0f})")

        print(f"\n  💰 MONTHLY SIP PLAN:")
        total_sip = 0
        for instrument, amount in plan.monthly_sip_plan.items():
            print(f"  {CURRENCY_SYMBOL}{amount:>8,.0f}/month → {instrument}")
            total_sip += amount
        print(f"  {'─'*45}")
        print(f"  {CURRENCY_SYMBOL}{total_sip:>8,.0f}/month  TOTAL SIP")

        print(f"\n  🏛️  RECOMMENDED INSTRUMENTS:")
        for i, inst in enumerate(plan.specific_instruments, 1):
            print(f"  {i}. {inst}")

        print(f"\n  💡 TAX SAVING PLAN (Annual):")
        total_tax_saving = 0
        for instrument, amount in plan.tax_savings_plan.items():
            print(f"  {CURRENCY_SYMBOL}{amount:>8,.0f} → {instrument}")
            total_tax_saving += amount

        print(f"\n  📈 EXPECTED RETURNS: {plan.expected_return_range}")

        print(f"\n  ✅ ACTION PLAN (in order):")
        for action in plan.key_actions:
            print(f"  {action}")

        print(f"\n  ⚠️  CRITICAL WARNINGS:")
        for warning in plan.warnings[:3]:
            print(f"  {warning}")

        print(f"\n  💬 Warren Buffett says:")
        print(f"     \"{plan.buffett_wisdom}\"")
        print(f"{'='*65}")

    # ─────────────────────────────────────────────────────
    # STRATEGY SELECTOR
    # ─────────────────────────────────────────────────────

    def recommend_strategy_for_goal(self, goal: str, capital: float,
                                    years: int) -> List[Dict]:
        """Recommend top strategies based on goal, capital, and time horizon."""
        recommendations = []

        goal_lower = goal.lower()

        if "retire" in goal_lower or "wealth" in goal_lower or "long" in goal_lower:
            recommendations = [
                {
                    "rank": 1,
                    "strategy": "Index Fund SIP (Nifty 50)",
                    "why": "Best risk-adjusted returns over 10+ years. Buffett's #1 recommendation.",
                    "allocation": "60-70% of portfolio",
                    "instrument": "UTI Nifty 50 Index Fund (Direct) + NIFTYBEES ETF",
                    "expected_return": "11-14% p.a. (15yr historical)",
                },
                {
                    "rank": 2,
                    "strategy": "Dollar-Cost Averaging (SIP)",
                    "why": "Eliminates market timing. Builds wealth automatically.",
                    "allocation": "100% of monthly savings",
                    "instrument": "Auto-SIP mandate on Groww/Zerodha Coin",
                    "expected_return": "Matches index return over time",
                },
                {
                    "rank": 3,
                    "strategy": "PPF + ELSS Tax Combo",
                    "why": "Tax-free returns (PPF) + equity growth (ELSS) + 80C benefit.",
                    "allocation": "20-25% of annual savings",
                    "instrument": "PPF + Parag Parikh ELSS",
                    "expected_return": "7.1% tax-free (PPF) + 12%+ (ELSS)",
                },
                {
                    "rank": 4,
                    "strategy": "Gold ETF / SGB Hedge",
                    "why": "Portfolio stabilizer. Outperforms during market crashes.",
                    "allocation": "5-10% of portfolio",
                    "instrument": "GOLDBEES ETF or Sovereign Gold Bond",
                    "expected_return": "7-10% p.a. long-term",
                },
            ]

        elif "tax" in goal_lower or "80c" in goal_lower:
            recommendations = [
                {
                    "rank": 1,
                    "strategy": "ELSS (Equity Linked Savings Scheme)",
                    "why": "Best 80C option: equity returns + lowest 3yr lock-in",
                    "allocation": "Up to ₹1,50,000/year",
                    "instrument": "Axis Long Term Equity / Parag Parikh ELSS",
                    "expected_return": "12-16% p.a. (5yr avg)",
                },
                {
                    "rank": 2,
                    "strategy": "PPF (Public Provident Fund)",
                    "why": "EEE status (exempt-exempt-exempt). Government-guaranteed.",
                    "allocation": "₹500 to ₹1,50,000/year",
                    "instrument": "PPF at SBI/HDFC/Post Office",
                    "expected_return": "7.1% p.a. (tax-free)",
                },
                {
                    "rank": 3,
                    "strategy": "NPS (National Pension System)",
                    "why": "Extra ₹50K deduction beyond 80C. Auto diversification.",
                    "allocation": "₹50,000/year for extra deduction",
                    "instrument": "NPS Tier 1 (SBI Pension/HDFC Pension)",
                    "expected_return": "10-12% p.a. (equity-heavy option)",
                },
            ]

        elif "income" in goal_lower or "dividend" in goal_lower:
            recommendations = [
                {
                    "rank": 1,
                    "strategy": "Dividend Investing",
                    "why": "Regular income stream from dividend-paying stocks",
                    "allocation": "After building a ₹10L+ corpus",
                    "instrument": "ITC, Coal India, NTPC, Power Grid, Infosys",
                    "expected_return": "3-5% dividend yield + 8-10% capital appreciation",
                },
                {
                    "rank": 2,
                    "strategy": "REITs (Real Estate Investment Trusts)",
                    "why": "7-9% rental income yield. Real estate exposure without large capital.",
                    "allocation": "5-10% of portfolio at ₹5L+ corpus",
                    "instrument": "Embassy REIT, Mindspace REIT, Brookfield REIT",
                    "expected_return": "7-9% distribution yield",
                },
            ]

        else:
            # General recommendation
            recommendations = [
                {
                    "rank": 1,
                    "strategy": "Nifty 50 Index Fund SIP",
                    "why": "Start here. Always.",
                    "allocation": "70% of savings",
                    "instrument": "UTI Nifty 50 Index Fund (Direct)",
                    "expected_return": "11-14% p.a.",
                },
            ]

        return recommendations

    # ─────────────────────────────────────────────────────
    # VALUE SCREENER
    # ─────────────────────────────────────────────────────

    def value_screen_criteria(self) -> Dict:
        """
        Return Buffett's value screening criteria for Indian stocks.
        Use with Screener.in to find value picks.
        """
        return {
            "title": "Buffett-Style Value Screen for Indian Stocks",
            "screener_url": "https://www.screener.in/screens/",
            "criteria": [
                {"metric": "P/E Ratio", "condition": "< 20", "reason": "Not overpaying"},
                {"metric": "P/B Ratio", "condition": "< 3", "reason": "Near asset value"},
                {"metric": "ROE (5yr avg)", "condition": "> 15%", "reason": "Strong returns"},
                {"metric": "ROCE", "condition": "> 12%", "reason": "Efficient capital use"},
                {"metric": "Debt/Equity", "condition": "< 0.5", "reason": "Low financial risk"},
                {"metric": "Profit Growth (5yr)", "condition": "> 10%", "reason": "Growing business"},
                {"metric": "Current Ratio", "condition": "> 1.5", "reason": "Liquidity safety"},
                {"metric": "Promoter Holding", "condition": "> 50%", "reason": "Skin in game"},
                {"metric": "Market Cap", "condition": "> ₹1000Cr", "reason": "Established business"},
                {"metric": "Dividend Yield", "condition": "> 1%", "reason": "Shareholder friendly"},
            ],
            "screener_query": (
                "P/E Ratio < 20 AND P/B Ratio < 3 AND "
                "Return on equity > 15 AND Debt to equity < 0.5 AND "
                "Profit growth > 10"
            ),
            "note": "This screen finds potentially undervalued quality businesses. "
                    "Always do deeper research before buying. Screen ≠ buy signal.",
        }

    # ─────────────────────────────────────────────────────
    # STRATEGY ENCYCLOPEDIA
    # ─────────────────────────────────────────────────────

    def explain_technique(self, technique_key: str) -> str:
        """Get full explanation of any investment technique."""
        tech = self.techniques.get(technique_key)
        if not tech:
            return f"Technique '{technique_key}' not found. Available: {list(self.techniques.keys())}"

        output = []
        output.append(f"\n{'='*65}")
        output.append(f"  📚 {tech.name.upper()}")
        output.append(f"  Category: {tech.category}")
        output.append(f"{'='*65}")
        output.append(f"\n  WHAT IS IT?")
        output.append(f"  {tech.description}")
        output.append(f"\n  HOW IT WORKS:")
        output.append(f"  {tech.how_it_works}")
        output.append(f"\n  RISK LEVEL: {'★' * tech.risk_level.value} ({tech.risk_level.name})")
        output.append(f"  RETURNS: {tech.expected_annual_return_range} | "
                     f"MIN CAPITAL: {CURRENCY_SYMBOL}{tech.min_capital_inr:,.0f}")
        output.append(f"  TIME HORIZON: {tech.time_horizon.value}")
        output.append(f"  EXPERTISE NEEDED: {tech.expertise_level.name}")

        output.append(f"\n  ✅ PROS:")
        for pro in tech.pros:
            output.append(f"     • {pro}")

        output.append(f"\n  ❌ CONS:")
        for con in tech.cons:
            output.append(f"     • {con}")

        output.append(f"\n  🏛️  BUFFETT & MUNGER VIEW:")
        output.append(f"  {tech.buffett_munger_view}")

        output.append(f"\n  🇮🇳 INDIA SPECIFIC:")
        output.append(f"  {tech.india_specific_notes}")

        output.append(f"\n  👶 BEGINNER ACTION:")
        output.append(f"  {tech.beginner_action}")

        output.append(f"\n  Examples: {', '.join(tech.examples)}")
        output.append(f"{'='*65}")

        return "\n".join(output)

    def list_all_techniques(self):
        """Print all 35+ techniques in a formatted table."""
        print(f"\n{'='*80}")
        print(f"  📚 ALL INVESTMENT TECHNIQUES — COMPLETE ENCYCLOPEDIA")
        print(f"{'='*80}")
        print(f"  {'#':<4} {'Technique':<35} {'Risk':<8} {'Returns':<18} {'For Beginners?'}")
        print(f"  {'─'*78}")

        for i, (key, tech) in enumerate(self.techniques.items(), 1):
            risk_stars = "★" * tech.risk_level.value
            is_beginner = "✅ YES" if tech.expertise_level == ExpertiseLevel.BEGINNER else \
                          "⚠️  Learn first" if tech.expertise_level == ExpertiseLevel.INTERMEDIATE else \
                          "❌ Advanced"
            print(f"  {i:<4} {tech.name:<35} {risk_stars:<8} "
                  f"{tech.expected_annual_return_range:<18} {is_beginner}")

        print(f"\n  Risk: ★=Very Low ★★=Low ★★★=Moderate ★★★★=High ★★★★★=Very High")
        print(f"  Type any technique number or name to learn more.")
        print(f"{'='*80}")

    # ─────────────────────────────────────────────────────
    # REBALANCING CALCULATOR
    # ─────────────────────────────────────────────────────

    def calculate_rebalancing(
        self,
        current_holdings: Dict[str, float],   # {'NIFTYBEES': 15000, 'GOLDBEES': 2000, ...}
        target_allocation: Dict[str, float],   # {'NIFTYBEES': 70, 'GOLDBEES': 10, ...} (%)
    ) -> Dict:
        """
        Calculate rebalancing trades needed to restore target allocation.
        Rebalance annually — "set and forget" approach.
        """
        total_value = sum(current_holdings.values())
        if total_value == 0:
            return {"error": "Portfolio is empty"}

        results = []
        for asset, target_pct in target_allocation.items():
            current_value = current_holdings.get(asset, 0)
            current_pct = (current_value / total_value) * 100
            target_value = total_value * target_pct / 100
            diff = target_value - current_value
            action = "BUY" if diff > 0 else "SELL" if diff < 0 else "HOLD"

            results.append({
                "asset": asset,
                "current_value": round(current_value, 2),
                "current_pct": round(current_pct, 1),
                "target_pct": target_pct,
                "target_value": round(target_value, 2),
                "diff": round(diff, 2),
                "action": action,
            })

        return {
            "total_portfolio_value": round(total_value, 2),
            "rebalancing_trades": results,
            "note": "Annual rebalancing forces 'buy low, sell high' systematically. "
                    "Don't over-rebalance — taxes and costs reduce returns.",
        }
