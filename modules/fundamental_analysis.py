"""
Fundamental Analysis Engine
============================
Warren Buffett's checklist for Indian stocks.
P/E, P/B, ROE, ROCE, Moat analysis, DCF valuation, dividend scoring.

"Price is what you pay. Value is what you get." — Warren Buffett
"Invest in a business any fool can run, because someday a fool will." — Buffett
"""

import math
from typing import Dict, Optional
from config import FUNDAMENTAL_CONFIG, CURRENCY_SYMBOL


class FundamentalAnalysis:
    """
    Warren Buffett's fundamental analysis framework.
    Scores stocks on valuation, profitability, growth, and financial health.
    """

    def __init__(self):
        self.config = FUNDAMENTAL_CONFIG

    # ─────────────────────────────────────────────────────
    # INDIVIDUAL METRIC ANALYSIS
    # ─────────────────────────────────────────────────────

    def analyze_pe_ratio(self, pe: Optional[float]) -> Dict:
        """Analyze P/E ratio — Buffett's valuation check."""
        if pe is None:
            return {"value": None, "score": 50, "signal": "N/A", "note": "Data unavailable"}

        if pe < 0:
            return {"value": pe, "score": 20, "signal": "NEGATIVE PE",
                    "note": "⚠️ Company is losing money — avoid"}
        elif pe < 10:
            return {"value": pe, "score": 90, "signal": "VERY CHEAP",
                    "note": "✅ Very low P/E — potentially deep value. Check if it's a value trap."}
        elif pe < 15:
            return {"value": pe, "score": 80, "signal": "CHEAP",
                    "note": "✅ Below market average — good value territory"}
        elif pe < 25:
            return {"value": pe, "score": 65, "signal": "FAIR VALUE",
                    "note": "🟡 Fairly priced — acceptable if growth is strong"}
        elif pe < 40:
            return {"value": pe, "score": 40, "signal": "EXPENSIVE",
                    "note": "⚠️ Expensive — needs very high growth to justify"}
        else:
            return {"value": pe, "score": 20, "signal": "VERY EXPENSIVE",
                    "note": "❌ P/E >40 — high risk, mostly speculation"}

    def analyze_pb_ratio(self, pb: Optional[float]) -> Dict:
        """Analyze Price-to-Book ratio."""
        if pb is None:
            return {"value": None, "score": 50, "signal": "N/A", "note": "Data unavailable"}

        if pb < 1.0:
            return {"value": pb, "score": 90, "signal": "BELOW BOOK",
                    "note": "✅ Trading below book value — strong value signal"}
        elif pb < 2.0:
            return {"value": pb, "score": 75, "signal": "UNDERVALUED",
                    "note": "✅ Reasonable P/B — good for value investors"}
        elif pb < 4.0:
            return {"value": pb, "score": 55, "signal": "FAIR",
                    "note": "🟡 Moderately priced — typical for quality businesses"}
        elif pb < 8.0:
            return {"value": pb, "score": 35, "signal": "EXPENSIVE",
                    "note": "⚠️ High P/B — only justified by very high ROE"}
        else:
            return {"value": pb, "score": 20, "signal": "VERY EXPENSIVE",
                    "note": "❌ P/B >8 — speculative premium, high risk"}

    def analyze_roe(self, roe: Optional[float]) -> Dict:
        """
        Analyze Return on Equity.
        Buffett looks for ROE >15% consistently.
        ROE = Net Income / Shareholders' Equity
        """
        if roe is None:
            return {"value": None, "score": 50, "signal": "N/A", "note": "Data unavailable"}

        roe_pct = roe * 100 if roe < 1 else roe  # Handle both decimal and percentage

        if roe_pct >= 25:
            return {"value": round(roe_pct, 1), "score": 95, "signal": "EXCEPTIONAL",
                    "note": "✅ ROE >25% — exceptional returns, potential wide moat"}
        elif roe_pct >= 15:
            return {"value": round(roe_pct, 1), "score": 80, "signal": "GOOD",
                    "note": "✅ ROE 15-25% — above Buffett's minimum threshold"}
        elif roe_pct >= 10:
            return {"value": round(roe_pct, 1), "score": 60, "signal": "AVERAGE",
                    "note": "🟡 ROE 10-15% — average, acceptable for low-P/E stocks"}
        elif roe_pct >= 0:
            return {"value": round(roe_pct, 1), "score": 30, "signal": "POOR",
                    "note": "⚠️ ROE <10% — poor capital efficiency"}
        else:
            return {"value": round(roe_pct, 1), "score": 10, "signal": "NEGATIVE",
                    "note": "❌ Negative ROE — company destroying shareholder value"}

    def analyze_debt_equity(self, de_ratio: Optional[float]) -> Dict:
        """
        Analyze Debt-to-Equity ratio.
        Buffett prefers companies with minimal debt.
        """
        if de_ratio is None:
            return {"value": None, "score": 50, "signal": "N/A", "note": "Data unavailable"}

        if de_ratio < 0:
            de_ratio = abs(de_ratio)

        if de_ratio == 0:
            return {"value": 0, "score": 100, "signal": "DEBT FREE",
                    "note": "✅ Debt-free company — financial fortress!"}
        elif de_ratio < 0.3:
            return {"value": round(de_ratio, 2), "score": 90, "signal": "VERY LOW DEBT",
                    "note": "✅ Minimal debt — very strong balance sheet"}
        elif de_ratio < 0.5:
            return {"value": round(de_ratio, 2), "score": 75, "signal": "LOW DEBT",
                    "note": "✅ Low debt — comfortable financial position"}
        elif de_ratio < 1.0:
            return {"value": round(de_ratio, 2), "score": 55, "signal": "MODERATE DEBT",
                    "note": "🟡 Moderate debt — acceptable for stable businesses"}
        elif de_ratio < 2.0:
            return {"value": round(de_ratio, 2), "score": 35, "signal": "HIGH DEBT",
                    "note": "⚠️ High debt — risk during economic downturns"}
        else:
            return {"value": round(de_ratio, 2), "score": 15, "signal": "VERY HIGH DEBT",
                    "note": "❌ Dangerously high debt — avoid (Buffett's Rule #1: don't lose money)"}

    def analyze_profit_margin(self, margin: Optional[float]) -> Dict:
        """Analyze net profit margin."""
        if margin is None:
            return {"value": None, "score": 50, "signal": "N/A", "note": "Data unavailable"}

        margin_pct = margin * 100 if margin < 1 else margin

        if margin_pct >= 25:
            return {"value": round(margin_pct, 1), "score": 95, "signal": "EXCEPTIONAL",
                    "note": "✅ Exceptional margin — pricing power / near-monopoly characteristics"}
        elif margin_pct >= 15:
            return {"value": round(margin_pct, 1), "score": 80, "signal": "HIGH",
                    "note": "✅ Strong profitability — competitive advantage likely present"}
        elif margin_pct >= 8:
            return {"value": round(margin_pct, 1), "score": 60, "signal": "AVERAGE",
                    "note": "🟡 Average margins — typical for competitive industries"}
        elif margin_pct >= 3:
            return {"value": round(margin_pct, 1), "score": 35, "signal": "THIN",
                    "note": "⚠️ Thin margins — vulnerable to cost increases"}
        else:
            return {"value": round(margin_pct, 1), "score": 15, "signal": "VERY THIN / LOSS",
                    "note": "❌ Near zero/negative margins — dangerous territory"}

    def analyze_revenue_growth(self, growth: Optional[float]) -> Dict:
        """Analyze revenue growth rate."""
        if growth is None:
            return {"value": None, "score": 50, "signal": "N/A", "note": "Data unavailable"}

        growth_pct = growth * 100 if growth < 1 else growth

        if growth_pct >= 25:
            return {"value": round(growth_pct, 1), "score": 95, "signal": "HYPER GROWTH",
                    "note": "✅ Exceptional growth — verify sustainability"}
        elif growth_pct >= 15:
            return {"value": round(growth_pct, 1), "score": 80, "signal": "HIGH GROWTH",
                    "note": "✅ Strong growth outpacing most peers"}
        elif growth_pct >= 8:
            return {"value": round(growth_pct, 1), "score": 65, "signal": "HEALTHY GROWTH",
                    "note": "✅ Solid, sustainable growth"}
        elif growth_pct >= 0:
            return {"value": round(growth_pct, 1), "score": 45, "signal": "SLOW GROWTH",
                    "note": "🟡 Slow growth — acceptable for high-dividend value stocks"}
        else:
            return {"value": round(growth_pct, 1), "score": 20, "signal": "DECLINING",
                    "note": "❌ Revenue declining — serious concern"}

    # ─────────────────────────────────────────────────────
    # MOAT ASSESSMENT (Competitive Advantage)
    # ─────────────────────────────────────────────────────

    def assess_moat_indicators(self, info: Dict) -> Dict:
        """
        Assess economic moat strength using available financial indicators.
        Buffett: 'The key to investing is determining the competitive advantage of any
                  given company and the durability of that advantage.'

        Moat types:
        - Network Effects (e.g., NSE exchange itself)
        - Switching Costs (e.g., banking software)
        - Cost Advantage (e.g., HUL's distribution)
        - Intangible Assets (brands: Asian Paints, Titan)
        - Efficient Scale (e.g., airports, utilities)
        """
        moat_score = 0
        moat_indicators = []

        # High ROE sustained = moat indicator
        roe = info.get('roe')
        if roe:
            roe_pct = roe * 100 if roe < 1 else roe
            if roe_pct > 20:
                moat_score += 25
                moat_indicators.append("✅ High sustained ROE (>20%) — suggests durable advantage")

        # High profit margin = pricing power = moat
        margin = info.get('profit_margin')
        if margin:
            margin_pct = margin * 100 if margin < 1 else margin
            if margin_pct > 15:
                moat_score += 25
                moat_indicators.append("✅ High profit margins (>15%) — pricing power")

        # Low debt + high profitability = financial moat
        de = info.get('debt_equity')
        if de is not None and de < 0.5 and roe and (roe * 100 if roe < 1 else roe) > 15:
            moat_score += 20
            moat_indicators.append("✅ Low debt + high ROE = capital-light moat")

        # Beta < 1 = defensive business (utilities, FMCG)
        beta = info.get('beta')
        if beta is not None and beta < 0.8:
            moat_score += 10
            moat_indicators.append(f"✅ Low beta ({beta:.2f}) — defensive, resilient business")

        # Large market cap = scale advantage
        mkt_cap = info.get('market_cap', 0)
        if mkt_cap > 1e12:  # > ₹1 lakh crore
            moat_score += 10
            moat_indicators.append("✅ Large-cap market leader — scale advantage")

        # Dividend history (consistency = stable cash flows)
        div_yield = info.get('dividend_yield')
        if div_yield and div_yield > 0.01:
            moat_score += 10
            moat_indicators.append(f"✅ Pays dividends ({div_yield*100:.1f}%) — profitable, shareholder-friendly")

        if not moat_indicators:
            moat_indicators.append("⚠️ No clear moat indicators found from available data")

        moat_width = "WIDE" if moat_score >= 70 else \
                     "NARROW" if moat_score >= 40 else "NO MOAT / UNCLEAR"

        return {
            "moat_score": min(moat_score, 100),
            "moat_width": moat_width,
            "indicators": moat_indicators,
            "buffett_note": f"Moat assessment: {moat_width}. "
                           f"Remember: verify moat through qualitative research too "
                           f"(brand strength, customer loyalty, regulatory protection)."
        }

    # ─────────────────────────────────────────────────────
    # SIMPLIFIED DCF VALUATION
    # ─────────────────────────────────────────────────────

    def simple_dcf_valuation(
        self,
        current_eps: float,
        growth_rate_5yr: float,     # % growth for first 5 years
        growth_rate_terminal: float = 4.0,  # % long-term growth
        discount_rate: float = 12.0         # Required rate of return (WACC)
    ) -> Dict:
        """
        Simplified DCF (Discounted Cash Flow) valuation.
        Estimates intrinsic value per share based on earnings.

        Buffett's mental model: "Intrinsic value is the discounted value of the
        cash that can be taken out of a business during its remaining life."

        Args:
            current_eps: Current EPS in ₹
            growth_rate_5yr: Expected EPS growth for next 5 years (e.g., 15 for 15%)
            growth_rate_terminal: Terminal/perpetuity growth rate (default 4%)
            discount_rate: Required rate of return / WACC (default 12%)
        """
        if current_eps <= 0:
            return {"error": "DCF requires positive EPS"}

        pv_sum = 0
        projected_eps = current_eps

        # Phase 1: High-growth period (years 1-5)
        year_projections = []
        for year in range(1, 6):
            projected_eps *= (1 + growth_rate_5yr / 100)
            discount_factor = (1 + discount_rate / 100) ** year
            pv = projected_eps / discount_factor
            pv_sum += pv
            year_projections.append({
                "year": year,
                "eps": round(projected_eps, 2),
                "present_value": round(pv, 2)
            })

        # Phase 2: Terminal value (Gordon Growth Model)
        terminal_eps = projected_eps * (1 + growth_rate_terminal / 100)
        terminal_value = terminal_eps / (discount_rate / 100 - growth_rate_terminal / 100)
        pv_terminal = terminal_value / (1 + discount_rate / 100) ** 5
        pv_sum += pv_terminal

        # Apply P/E multiple to get intrinsic value (use 15x as conservative)
        # Alternative: pv_sum already represents EPS-based value
        intrinsic_value = pv_sum

        return {
            "current_eps": current_eps,
            "growth_rate_5yr": growth_rate_5yr,
            "growth_rate_terminal": growth_rate_terminal,
            "discount_rate": discount_rate,
            "intrinsic_value": round(intrinsic_value, 2),
            "year_projections": year_projections,
            "terminal_value_pv": round(pv_terminal, 2),
            "methodology": "Simplified 2-stage DCF (5yr high growth + terminal value)",
            "warning": "DCF is highly sensitive to assumptions. ±2% in growth rate changes "
                       "intrinsic value by 20-40%. Use as a range, not a precise number. "
                       "Always apply 30% margin of safety to DCF result.",
        }

    # ─────────────────────────────────────────────────────
    # COMPREHENSIVE FUNDAMENTAL SCORE
    # ─────────────────────────────────────────────────────

    def get_fundamental_score(self, stock_info: Dict) -> Dict:
        """
        Generate Buffett's comprehensive fundamental score (0-100).

        Scoring:
        80-100: BUY — Strong fundamentals, Buffett-quality
        60-79:  CONSIDER — Good business, watch for better price
        40-59:  AVERAGE — Average business, needs more research
        20-39:  WEAK — Poor fundamentals
        0-19:   AVOID — Fundamental red flags
        """
        if "error" in stock_info:
            return {"error": stock_info["error"]}

        scores = {}
        signals = []
        total_score = 0
        total_weight = 0

        weights = self.config['WEIGHTS']

        # ── VALUATION (30%) ──
        val_score = 0
        pe_analysis = self.analyze_pe_ratio(stock_info.get('pe_ratio'))
        pb_analysis = self.analyze_pb_ratio(stock_info.get('pb_ratio'))

        val_score = (pe_analysis['score'] * 0.6 + pb_analysis['score'] * 0.4)
        scores['valuation'] = {
            "score": round(val_score, 1),
            "pe": pe_analysis,
            "pb": pb_analysis,
        }
        signals.append(f"P/E {pe_analysis['signal']}: {pe_analysis['note']}")
        signals.append(f"P/B {pb_analysis['signal']}: {pb_analysis['note']}")
        total_score += val_score * weights['valuation']
        total_weight += weights['valuation']

        # ── PROFITABILITY (25%) ──
        roe_analysis = self.analyze_roe(stock_info.get('roe'))
        margin_analysis = self.analyze_profit_margin(stock_info.get('profit_margin'))

        profit_score = (roe_analysis['score'] * 0.6 + margin_analysis['score'] * 0.4)
        scores['profitability'] = {
            "score": round(profit_score, 1),
            "roe": roe_analysis,
            "profit_margin": margin_analysis,
        }
        signals.append(f"ROE {roe_analysis['signal']}: {roe_analysis['note']}")
        signals.append(f"Margin {margin_analysis['signal']}: {margin_analysis['note']}")
        total_score += profit_score * weights['profitability']
        total_weight += weights['profitability']

        # ── GROWTH (25%) ──
        rev_growth_analysis = self.analyze_revenue_growth(stock_info.get('revenue_growth'))
        eps_growth_pct = (stock_info.get('eps_growth') or 0) * 100
        eps_signal = "✅ Strong EPS growth" if eps_growth_pct > 15 else \
                     "🟡 Moderate EPS growth" if eps_growth_pct > 5 else "⚠️ Weak EPS growth"

        growth_score = rev_growth_analysis['score']
        if eps_growth_pct > 15:
            growth_score = min(100, growth_score + 10)
        scores['growth'] = {
            "score": round(growth_score, 1),
            "revenue_growth": rev_growth_analysis,
            "eps_growth_pct": round(eps_growth_pct, 1),
            "eps_signal": eps_signal,
        }
        signals.append(f"Revenue Growth: {rev_growth_analysis['note']}")
        signals.append(eps_signal)
        total_score += growth_score * weights['growth']
        total_weight += weights['growth']

        # ── FINANCIAL HEALTH (20%) ──
        de_analysis = self.analyze_debt_equity(stock_info.get('debt_equity'))
        current_ratio = stock_info.get('current_ratio')
        cr_signal = "✅ Good liquidity" if (current_ratio and current_ratio > 1.5) else \
                    "⚠️ Low liquidity" if (current_ratio and current_ratio < 1.0) else "🟡 Adequate liquidity"

        health_score = de_analysis['score']
        if current_ratio:
            if current_ratio > 2.0:
                health_score = min(100, health_score + 10)
            elif current_ratio < 1.0:
                health_score = max(0, health_score - 15)
        scores['financial_health'] = {
            "score": round(health_score, 1),
            "debt_equity": de_analysis,
            "current_ratio": current_ratio,
            "liquidity_signal": cr_signal,
        }
        signals.append(f"Debt {de_analysis['signal']}: {de_analysis['note']}")
        signals.append(cr_signal)
        total_score += health_score * weights['financial_health']
        total_weight += weights['financial_health']

        # ── MOAT ──
        moat = self.assess_moat_indicators(stock_info)

        # Final composite score
        final_score = round(total_score / total_weight, 1) if total_weight > 0 else 50

        # Recommendation
        if final_score >= 80:
            recommendation = "STRONG BUY 🟢"
            action = "BUY"
            note = "Buffett-quality business. Buy at fair price, hold long-term."
        elif final_score >= 65:
            recommendation = "BUY / CONSIDER 🟢"
            action = "BUY"
            note = "Good business. Research deeper before investing."
        elif final_score >= 50:
            recommendation = "NEUTRAL / HOLD 🟡"
            action = "HOLD"
            note = "Average business. Wait for better price or better opportunity."
        elif final_score >= 35:
            recommendation = "WEAK / AVOID 🔴"
            action = "AVOID"
            note = "Weak fundamentals. Better opportunities elsewhere."
        else:
            recommendation = "STRONG AVOID 🔴"
            action = "AVOID"
            note = "Serious fundamental concerns. Stay away."

        return {
            "symbol": stock_info.get('symbol', 'Unknown'),
            "name": stock_info.get('name', 'Unknown'),
            "sector": stock_info.get('sector', 'N/A'),
            "current_price": stock_info.get('current_price', 0),
            "final_score": final_score,
            "recommendation": recommendation,
            "action": action,
            "note": note,
            "scores": scores,
            "moat": moat,
            "signals": signals,
            "pe_ratio": stock_info.get('pe_ratio'),
            "pb_ratio": stock_info.get('pb_ratio'),
        }

    # ─────────────────────────────────────────────────────
    # PRINT FUNDAMENTAL REPORT
    # ─────────────────────────────────────────────────────

    def print_fundamental_report(self, stock_info: Dict):
        """Print a comprehensive Buffett-style fundamental report."""
        result = self.get_fundamental_score(stock_info)

        if "error" in result:
            print(f"  ⚠️  Error: {result['error']}")
            return

        print(f"\n{'='*65}")
        print(f"  🏛️  FUNDAMENTAL ANALYSIS (Buffett Scorecard)")
        print(f"  {result['name']} ({result['symbol'].replace('.NS', '')})")
        print(f"  Sector: {result['sector']} | Price: {CURRENCY_SYMBOL}{result['current_price']:,.2f}")
        print(f"{'='*65}")
        print(f"\n  FINAL SCORE: {result['final_score']}/100")
        print(f"  RECOMMENDATION: {result['recommendation']}")
        print(f"  Note: {result['note']}")

        print(f"\n  📊 SCORECARD:")
        for category, data in result['scores'].items():
            bar = "█" * int(data['score'] / 10)
            print(f"  {category.upper():<20} [{bar:<10}] {data['score']:>5.1f}/100")

        print(f"\n  🏰 ECONOMIC MOAT: {result['moat']['moat_width']} ({result['moat']['moat_score']}/100)")
        for indicator in result['moat']['indicators'][:3]:
            print(f"     {indicator}")

        print(f"\n  📋 KEY SIGNALS:")
        for sig in result['signals'][:6]:
            print(f"     {sig}")

        # Buffett's checklist
        pe = result.get('pe_ratio')
        pb = result.get('pb_ratio')
        print(f"\n  📝 BUFFETT'S QUICK CHECKLIST:")
        print(f"  {'✅' if pe and 0 < pe < 25 else '❌'} P/E < 25: {pe:.1f}" if pe else "  ⚪ P/E: N/A")
        print(f"  {'✅' if pb and pb < 3 else '❌'} P/B < 3: {pb:.2f}" if pb else "  ⚪ P/B: N/A")
        roe = stock_info.get('roe')
        if roe:
            roe_pct = roe * 100 if roe < 1 else roe
            print(f"  {'✅' if roe_pct > 15 else '❌'} ROE > 15%: {roe_pct:.1f}%")
        de = stock_info.get('debt_equity')
        if de is not None:
            print(f"  {'✅' if de < 0.5 else '❌'} D/E < 0.5: {de:.2f}")
        margin = stock_info.get('profit_margin')
        if margin:
            m = margin * 100 if margin < 1 else margin
            print(f"  {'✅' if m > 10 else '❌'} Margin > 10%: {m:.1f}%")

        print(f"\n  💡 Remember: 'It's far better to buy a wonderful company")
        print(f"     at a fair price than a fair company at a wonderful price.'")
        print(f"{'='*65}")
