"""
Automated Investment Decision Engine
======================================
The brain of the Buffett-Munger Investment Agent.
Makes automated buy/sell/hold recommendations based on:
- Fundamental analysis (Buffett scorecard)
- Technical analysis (entry timing)
- Risk assessment (position sizing)
- Market regime (bull/bear/sideways)
- Portfolio context (diversification, rebalancing needs)

"The goal of the non-professional should not be to pick winners but should
rather be to own a cross-section of businesses that in aggregate are bound
to do well." — Warren Buffett

IMPORTANT: This is a paper-trading educational tool.
It does NOT execute real trades or provide financial advice.
"""

import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field, asdict
from enum import Enum
import warnings
warnings.filterwarnings('ignore')

from config import (NIFTY_50_STOCKS, BEGINNER_ETFS, CURRENCY_SYMBOL,
                    FUNDAMENTAL_CONFIG, RISK_CONFIG, SIP_CONFIG,
                    INITIAL_CAPITAL_INR, DATA_DIR)


class Signal(Enum):
    STRONG_BUY = 5
    BUY = 4
    HOLD = 3
    SELL = 2
    STRONG_SELL = 1


class InvestorProfile(Enum):
    ABSOLUTE_BEGINNER = "absolute_beginner"
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


@dataclass
class StockRecommendation:
    symbol: str
    name: str
    signal: Signal
    confidence: float          # 0-100
    fundamental_score: float   # 0-100
    technical_score: float     # 0-100
    risk_score: float          # 0-100 (higher = safer)
    composite_score: float     # 0-100
    suggested_action: str
    suggested_allocation_pct: float
    suggested_quantity: int
    entry_price: float
    stop_loss: float
    target_price: float
    reasoning: List[str]
    warnings: List[str]
    buffett_verdict: str
    timestamp: str = ""

    def __post_init__(self):
        if not self.timestamp:
            self.timestamp = datetime.now().isoformat()


@dataclass
class AutoInvestPlan:
    profile: str
    capital: float
    monthly_savings: float
    risk_tolerance: str
    recommendations: List[StockRecommendation]
    etf_allocations: Dict[str, float]
    sip_schedule: Dict[str, float]
    rebalancing_actions: List[Dict]
    market_regime: str
    regime_adjustment: str
    total_deploy_now: float
    keep_as_cash: float
    expected_annual_return: str
    key_actions: List[str]
    warnings: List[str]
    generated_at: str = ""

    def __post_init__(self):
        if not self.generated_at:
            self.generated_at = datetime.now().isoformat()


class AutoInvestor:
    """
    Automated investment decision engine.
    Combines fundamental + technical + risk analysis to generate
    actionable recommendations for Indian market beginners.
    """

    def __init__(self, market_research, technical_analysis,
                 fundamental_analysis, risk_manager, portfolio):
        self.research = market_research
        self.ta = technical_analysis
        self.fa = fundamental_analysis
        self.risk = risk_manager
        self.portfolio = portfolio
        self.decisions_log_file = DATA_DIR / "auto_decisions.json"
        self._load_decisions_log()

    def _load_decisions_log(self):
        if os.path.exists(self.decisions_log_file):
            with open(self.decisions_log_file, 'r') as f:
                self.decisions_log = json.load(f)
        else:
            self.decisions_log = []

    def _save_decision(self, decision: Dict):
        self.decisions_log.append(decision)
        with open(self.decisions_log_file, 'w') as f:
            json.dump(self.decisions_log[-100:], f, indent=2)

    # ─────────────────────────────────────────────────────
    # CORE: ANALYZE A SINGLE STOCK
    # ─────────────────────────────────────────────────────

    def analyze_stock(self, symbol: str, portfolio_value: float = None) -> StockRecommendation:
        """
        Run complete analysis on a single stock and generate recommendation.
        Combines Buffett fundamentals + technical timing + risk sizing.
        """
        if portfolio_value is None:
            portfolio_value = self.portfolio.cash + sum(
                h['avg_price'] * h['quantity']
                for h in self.portfolio.holdings.values()
            )

        # Fetch data
        info = self.research.get_stock_info(symbol)
        df = self.research.get_stock_data(symbol, "1y")

        if "error" in info or df is None or len(df) < 50:
            return StockRecommendation(
                symbol=symbol, name=symbol, signal=Signal.HOLD,
                confidence=0, fundamental_score=0, technical_score=0,
                risk_score=0, composite_score=0,
                suggested_action="SKIP — Insufficient data",
                suggested_allocation_pct=0, suggested_quantity=0,
                entry_price=0, stop_loss=0, target_price=0,
                reasoning=["Could not fetch sufficient data for analysis"],
                warnings=["Data unavailable — skip this stock"],
                buffett_verdict="Cannot assess without data"
            )

        # 1. Fundamental Score
        fund_result = self.fa.get_fundamental_score(info)
        fund_score = fund_result.get('final_score', 50) if 'error' not in fund_result else 50

        # 2. Technical Score
        tech_result = self.ta.get_technical_score(df)
        tech_score = tech_result.get('score', 50) if 'error' not in tech_result else 50

        # 3. Risk Score (higher = safer)
        risk_score = self._calculate_risk_score(info, df)

        # 4. Composite Score (Buffett weighting: 60% fundamental, 25% risk, 15% technical)
        composite = (fund_score * 0.60) + (risk_score * 0.25) + (tech_score * 0.15)

        # 5. Generate Signal
        signal, confidence = self._determine_signal(composite, fund_score, tech_score, risk_score)

        # 6. Position sizing
        current_price = info.get('current_price', 0) or df['Close'].iloc[-1]
        allocation_pct, quantity = self._calculate_position(
            signal, confidence, current_price, portfolio_value
        )

        # 7. Stop loss & target
        atr = self.ta.calculate_atr(df).iloc[-1] if len(df) > 14 else current_price * 0.02
        stop_loss = round(current_price - (2.5 * atr), 2)
        target_price = round(current_price + (4 * atr), 2)

        # 8. Reasoning
        reasoning = self._build_reasoning(fund_result, tech_result, info, signal)
        warnings = self._build_warnings(info, signal, allocation_pct, portfolio_value)

        # 9. Buffett verdict
        buffett_verdict = self._buffett_verdict(fund_score, composite, info)

        # Determine action text
        if signal in (Signal.STRONG_BUY, Signal.BUY):
            action = f"BUY {quantity} shares @ ₹{current_price:,.2f} (SL: ₹{stop_loss:,.2f})"
        elif signal == Signal.HOLD:
            action = "HOLD — Wait for better entry or more data"
        elif signal == Signal.SELL:
            action = "SELL — Fundamentals weakening"
        else:
            action = "STRONG SELL — Exit position"

        rec = StockRecommendation(
            symbol=symbol if symbol.endswith('.NS') else symbol + '.NS',
            name=info.get('name', symbol),
            signal=signal,
            confidence=round(confidence, 1),
            fundamental_score=round(fund_score, 1),
            technical_score=round(tech_score, 1),
            risk_score=round(risk_score, 1),
            composite_score=round(composite, 1),
            suggested_action=action,
            suggested_allocation_pct=round(allocation_pct, 1),
            suggested_quantity=quantity,
            entry_price=round(current_price, 2),
            stop_loss=round(stop_loss, 2),
            target_price=round(target_price, 2),
            reasoning=reasoning,
            warnings=warnings,
            buffett_verdict=buffett_verdict,
        )

        self._save_decision({
            "symbol": rec.symbol,
            "signal": rec.signal.name,
            "composite_score": rec.composite_score,
            "action": rec.suggested_action,
            "timestamp": rec.timestamp,
        })

        return rec

    def _calculate_risk_score(self, info: Dict, df) -> float:
        """Calculate risk score (higher = safer)."""
        score = 50

        # Low debt = safer
        de = info.get('debt_equity')
        if de is not None:
            if de < 0.3:
                score += 20
            elif de < 0.5:
                score += 10
            elif de > 1.0:
                score -= 15
            elif de > 2.0:
                score -= 25

        # Low beta = less volatile
        beta = info.get('beta')
        if beta is not None:
            if beta < 0.8:
                score += 10
            elif beta > 1.5:
                score -= 10

        # Large cap = safer
        mkt_cap = info.get('market_cap', 0)
        if mkt_cap > 1e12:
            score += 10
        elif mkt_cap < 1e10:
            score -= 10

        # Dividend paying = quality signal
        div = info.get('dividend_yield')
        if div and div > 0.01:
            score += 5

        # Volatility check
        if df is not None and len(df) > 20:
            daily_returns = df['Close'].pct_change().dropna()
            volatility = daily_returns.std() * (252 ** 0.5) * 100
            if volatility < 20:
                score += 10
            elif volatility > 40:
                score -= 15

        return max(0, min(100, score))

    def _determine_signal(self, composite: float, fund: float,
                          tech: float, risk: float) -> Tuple[Signal, float]:
        """Determine buy/sell signal and confidence level."""
        if composite >= 75 and fund >= 70:
            return Signal.STRONG_BUY, min(95, composite)
        elif composite >= 60 and fund >= 55:
            return Signal.BUY, min(85, composite)
        elif composite >= 40:
            return Signal.HOLD, 50
        elif composite >= 25:
            return Signal.SELL, min(70, 100 - composite)
        else:
            return Signal.STRONG_SELL, min(90, 100 - composite)

    def _calculate_position(self, signal: Signal, confidence: float,
                            price: float, portfolio_value: float) -> Tuple[float, int]:
        """Calculate position size based on signal strength."""
        if signal in (Signal.HOLD, Signal.SELL, Signal.STRONG_SELL) or price <= 0:
            return 0, 0

        # Base allocation by signal
        base_pct = {
            Signal.STRONG_BUY: 10,
            Signal.BUY: 5,
        }.get(signal, 0)

        # Adjust by confidence
        adjusted_pct = base_pct * (confidence / 100)
        adjusted_pct = min(adjusted_pct, RISK_CONFIG['MAX_POSITION_SIZE_PCT'])

        position_value = portfolio_value * adjusted_pct / 100
        quantity = int(position_value // price)

        return adjusted_pct, max(0, quantity)

    def _build_reasoning(self, fund_result: Dict, tech_result: Dict,
                         info: Dict, signal: Signal) -> List[str]:
        """Build human-readable reasoning for the recommendation."""
        reasons = []

        # Fundamental reasons
        if 'error' not in fund_result:
            score = fund_result.get('final_score', 50)
            if score >= 70:
                reasons.append(f"Strong fundamentals (score: {score:.0f}/100)")
            elif score >= 50:
                reasons.append(f"Average fundamentals (score: {score:.0f}/100)")
            else:
                reasons.append(f"Weak fundamentals (score: {score:.0f}/100)")

            moat = fund_result.get('moat', {})
            if moat.get('moat_width') == 'WIDE':
                reasons.append("Wide economic moat — durable competitive advantage")

        # Valuation
        pe = info.get('pe_ratio')
        if pe:
            if 0 < pe < 15:
                reasons.append(f"P/E {pe:.1f} — deeply undervalued")
            elif pe < 25:
                reasons.append(f"P/E {pe:.1f} — fairly valued")
            elif pe > 40:
                reasons.append(f"P/E {pe:.1f} — expensive, growth must justify")

        # Technical
        if 'error' not in tech_result:
            tech_score = tech_result.get('score', 50)
            rec = tech_result.get('recommendation', '')
            reasons.append(f"Technical: {rec} (score: {tech_score}/100)")

        # ROE
        roe = info.get('roe')
        if roe:
            roe_pct = roe * 100 if roe < 1 else roe
            if roe_pct > 20:
                reasons.append(f"Excellent ROE: {roe_pct:.1f}% — capital efficient")
            elif roe_pct > 15:
                reasons.append(f"Good ROE: {roe_pct:.1f}% — above Buffett minimum")

        return reasons[:6]

    def _build_warnings(self, info: Dict, signal: Signal,
                        allocation_pct: float, portfolio_value: float) -> List[str]:
        """Generate risk warnings."""
        warnings = []

        de = info.get('debt_equity')
        if de and de > 1.0:
            warnings.append(f"High debt (D/E: {de:.2f}) — risk in downturns")

        pe = info.get('pe_ratio')
        if pe and pe > 40:
            warnings.append(f"Very expensive (P/E: {pe:.1f}) — high downside risk")
        if pe and pe < 0:
            warnings.append("Company is loss-making — avoid for value investing")

        if allocation_pct > 15:
            warnings.append("Large position — consider splitting across multiple buys")

        if portfolio_value < 10000:
            warnings.append("Small portfolio — prioritize ETFs over individual stocks")

        if signal in (Signal.BUY, Signal.STRONG_BUY):
            warnings.append("Paper trade first. Never invest money you cannot afford to lose.")

        return warnings

    def _buffett_verdict(self, fund_score: float, composite: float, info: Dict) -> str:
        """Generate Buffett-style verdict."""
        name = info.get('name', 'This company')

        if composite >= 75 and fund_score >= 70:
            return (f"'{name}' shows qualities Buffett looks for: strong fundamentals, "
                    f"competitive advantage, and reasonable valuation. Worth deep research.")
        elif composite >= 60:
            return (f"'{name}' is a decent business but not exceptional. Buffett would say: "
                    f"'It is far better to buy a wonderful company at a fair price than "
                    f"a fair company at a wonderful price.' Keep on watchlist.")
        elif composite >= 40:
            return (f"'{name}' is average. Buffett would pass — there are always better "
                    f"opportunities. Patience is the investor's greatest asset.")
        else:
            return (f"'{name}' has weak fundamentals. Rule #1: Never lose money. "
                    f"Rule #2: Never forget Rule #1. Avoid.")

    # ─────────────────────────────────────────────────────
    # SCREEN: FIND BEST STOCKS AUTOMATICALLY
    # ─────────────────────────────────────────────────────

    def auto_screen(self, symbols: List[str] = None,
                    top_n: int = 5) -> List[StockRecommendation]:
        """
        Screen multiple stocks and return top recommendations.
        Default: screens Nifty 50 stocks.
        """
        if symbols is None:
            symbols = NIFTY_50_STOCKS[:20]

        portfolio_value = self.portfolio.cash + sum(
            h['avg_price'] * h['quantity']
            for h in self.portfolio.holdings.values()
        )

        recommendations = []
        for i, symbol in enumerate(symbols):
            try:
                rec = self.analyze_stock(symbol, portfolio_value)
                if rec.confidence > 0:
                    recommendations.append(rec)
            except Exception:
                continue

        # Sort by composite score descending
        recommendations.sort(key=lambda r: r.composite_score, reverse=True)

        return recommendations[:top_n]

    # ─────────────────────────────────────────────────────
    # GENERATE COMPLETE AUTO-INVEST PLAN
    # ─────────────────────────────────────────────────────

    def generate_auto_invest_plan(
        self,
        capital: float = None,
        monthly_savings: float = 2000,
        risk_tolerance: str = "low",
        profile: InvestorProfile = InvestorProfile.ABSOLUTE_BEGINNER,
    ) -> AutoInvestPlan:
        """
        Generate a complete automated investment plan.
        For absolute beginners: heavily weighted toward ETFs and index funds.
        """
        if capital is None:
            capital = self.portfolio.cash

        # Detect market regime
        regime = self._detect_market_regime()

        # For beginners: ETF-heavy allocation
        if profile in (InvestorProfile.ABSOLUTE_BEGINNER, InvestorProfile.BEGINNER):
            etf_pct = 80 if risk_tolerance == "low" else 70
            stock_pct = 0 if risk_tolerance == "low" else 10
            cash_pct = 20 if risk_tolerance == "low" else 20
        else:
            etf_pct = 50
            stock_pct = 30
            cash_pct = 20

        # Adjust for market regime
        regime_adjustment = ""
        if regime == "BEAR":
            cash_pct += 15
            etf_pct -= 10
            stock_pct -= 5
            regime_adjustment = "Increased cash allocation due to bearish market conditions"
        elif regime == "BULL":
            cash_pct -= 5
            etf_pct += 5
            regime_adjustment = "Slightly increased equity exposure in bullish conditions"
        else:
            regime_adjustment = "Neutral market — standard allocation applied"

        # ETF allocations
        deploy_for_etfs = capital * etf_pct / 100
        etf_allocations = {
            "NIFTYBEES.NS": round(deploy_for_etfs * 0.50, 2),
            "JUNIORBEES.NS": round(deploy_for_etfs * 0.20, 2),
            "GOLDBEES.NS": round(deploy_for_etfs * 0.15, 2),
            "BANKBEES.NS": round(deploy_for_etfs * 0.15, 2),
        }

        # SIP schedule
        sip_schedule = {
            "UTI Nifty 50 Index Fund (Direct)": round(monthly_savings * 0.40, 0),
            "Parag Parikh Flexi Cap (Direct)": round(monthly_savings * 0.20, 0),
            "PPF Contribution": round(monthly_savings * 0.20, 0),
            "GOLDBEES ETF (monthly buy)": round(monthly_savings * 0.10, 0),
            "Emergency Fund top-up": round(monthly_savings * 0.10, 0),
        }

        # Stock recommendations (only for non-beginner or if stock allocation > 0)
        recommendations = []
        if stock_pct > 0:
            try:
                recommendations = self.auto_screen(NIFTY_50_STOCKS[:10], top_n=3)
            except Exception:
                pass

        # Rebalancing actions
        rebalancing = self._check_rebalancing_needed()

        # Key actions
        key_actions = [
            f"Deploy {CURRENCY_SYMBOL}{deploy_for_etfs:,.0f} in ETFs (see allocation above)",
            f"Set up monthly SIP of {CURRENCY_SYMBOL}{monthly_savings:,.0f}",
            f"Keep {CURRENCY_SYMBOL}{capital * cash_pct / 100:,.0f} as emergency cash",
            "Review portfolio once per quarter — not more often",
            "Increase SIP by 10% annually with salary growth",
        ]

        if regime == "BEAR":
            key_actions.insert(0, "Market is bearish — deploy capital slowly over 3-6 months (DCA)")

        warnings = [
            "This is an educational paper-trading tool, not financial advice",
            "Past performance does not guarantee future returns",
            "Never invest money you need within the next 3-5 years",
            "Always maintain 3-6 months emergency fund before investing",
        ]

        total_deploy = capital * (100 - cash_pct) / 100
        keep_cash = capital * cash_pct / 100

        return AutoInvestPlan(
            profile=profile.value,
            capital=capital,
            monthly_savings=monthly_savings,
            risk_tolerance=risk_tolerance,
            recommendations=recommendations,
            etf_allocations=etf_allocations,
            sip_schedule=sip_schedule,
            rebalancing_actions=rebalancing,
            market_regime=regime,
            regime_adjustment=regime_adjustment,
            total_deploy_now=round(total_deploy, 2),
            keep_as_cash=round(keep_cash, 2),
            expected_annual_return="10-13% (conservative, long-term)",
            key_actions=key_actions,
            warnings=warnings,
        )

    def _detect_market_regime(self) -> str:
        """Detect current market regime: BULL, BEAR, or SIDEWAYS."""
        try:
            from config import NIFTY_50
            df = self.research.get_stock_data(NIFTY_50, "6mo")
            if df is None or len(df) < 50:
                return "SIDEWAYS"

            close = df['Close']
            sma50 = close.rolling(50).mean()
            sma20 = close.rolling(20).mean()

            current = close.iloc[-1]
            sma50_val = sma50.iloc[-1]
            sma20_val = sma20.iloc[-1]

            # 3-month return
            three_month_return = ((current - close.iloc[-60]) / close.iloc[-60]) * 100 \
                if len(close) >= 60 else 0

            if current > sma50_val and current > sma20_val and three_month_return > 5:
                return "BULL"
            elif current < sma50_val and current < sma20_val and three_month_return < -5:
                return "BEAR"
            else:
                return "SIDEWAYS"
        except Exception:
            return "SIDEWAYS"

    def _check_rebalancing_needed(self) -> List[Dict]:
        """Check if portfolio needs rebalancing."""
        actions = []
        if not self.portfolio.holdings:
            return actions

        total_value = self.portfolio.cash + sum(
            h['avg_price'] * h['quantity']
            for h in self.portfolio.holdings.values()
        )

        cash_pct = (self.portfolio.cash / total_value) * 100 if total_value > 0 else 100

        if cash_pct < 10:
            actions.append({
                "action": "Increase cash buffer",
                "detail": f"Cash is only {cash_pct:.1f}% — maintain at least 10-20%",
                "urgency": "HIGH"
            })

        # Check concentration
        for symbol, h in self.portfolio.holdings.items():
            position_value = h['avg_price'] * h['quantity']
            position_pct = (position_value / total_value) * 100 if total_value > 0 else 0
            if position_pct > 25:
                actions.append({
                    "action": f"Reduce {symbol.replace('.NS', '')} position",
                    "detail": f"Position is {position_pct:.1f}% — max recommended: 20%",
                    "urgency": "MEDIUM"
                })

        return actions

    # ─────────────────────────────────────────────────────
    # PRINT METHODS
    # ─────────────────────────────────────────────────────

    def print_stock_recommendation(self, rec: StockRecommendation):
        """Print a formatted stock recommendation."""
        signal_emoji = {
            Signal.STRONG_BUY: "🟢🟢",
            Signal.BUY: "🟢",
            Signal.HOLD: "🟡",
            Signal.SELL: "🔴",
            Signal.STRONG_SELL: "🔴🔴",
        }

        print(f"\n{'='*65}")
        print(f"  🤖 AUTO-ANALYSIS: {rec.name}")
        print(f"  {rec.symbol} | Price: {CURRENCY_SYMBOL}{rec.entry_price:,.2f}")
        print(f"{'='*65}")
        print(f"\n  {signal_emoji.get(rec.signal, '⚪')} SIGNAL: {rec.signal.name} "
              f"(Confidence: {rec.confidence:.0f}%)")
        print(f"\n  📊 SCORES:")
        print(f"     Fundamental (60%): {'█' * int(rec.fundamental_score/10):<10} {rec.fundamental_score:.0f}/100")
        print(f"     Risk Safety (25%): {'█' * int(rec.risk_score/10):<10} {rec.risk_score:.0f}/100")
        print(f"     Technical   (15%): {'█' * int(rec.technical_score/10):<10} {rec.technical_score:.0f}/100")
        print(f"     ─────────────────────────────────")
        print(f"     COMPOSITE:         {'█' * int(rec.composite_score/10):<10} {rec.composite_score:.0f}/100")

        print(f"\n  💼 ACTION: {rec.suggested_action}")
        if rec.suggested_quantity > 0:
            print(f"     Allocation: {rec.suggested_allocation_pct:.1f}% of portfolio")
            print(f"     Stop Loss:  {CURRENCY_SYMBOL}{rec.stop_loss:,.2f}")
            print(f"     Target:     {CURRENCY_SYMBOL}{rec.target_price:,.2f}")

        print(f"\n  📋 REASONING:")
        for r in rec.reasoning:
            print(f"     • {r}")

        if rec.warnings:
            print(f"\n  ⚠️  WARNINGS:")
            for w in rec.warnings:
                print(f"     • {w}")

        print(f"\n  🏛️  BUFFETT VERDICT:")
        print(f"     {rec.buffett_verdict}")
        print(f"{'='*65}")

    def print_auto_invest_plan(self, plan: AutoInvestPlan):
        """Print the complete auto-invest plan."""
        print(f"\n{'='*70}")
        print(f"  🤖 AUTOMATED INVESTMENT PLAN")
        print(f"  Profile: {plan.profile.replace('_', ' ').title()} | "
              f"Risk: {plan.risk_tolerance.title()}")
        print(f"  Capital: {CURRENCY_SYMBOL}{plan.capital:,.0f} | "
              f"Monthly: {CURRENCY_SYMBOL}{plan.monthly_savings:,.0f}")
        print(f"{'='*70}")

        # Market regime
        regime_emoji = {"BULL": "📈", "BEAR": "📉", "SIDEWAYS": "➡️"}
        print(f"\n  {regime_emoji.get(plan.market_regime, '❓')} MARKET REGIME: {plan.market_regime}")
        print(f"     {plan.regime_adjustment}")

        # ETF Allocation
        print(f"\n  📊 ETF ALLOCATION (Deploy: {CURRENCY_SYMBOL}{plan.total_deploy_now:,.0f}):")
        for etf, amount in plan.etf_allocations.items():
            pct = (amount / plan.capital) * 100 if plan.capital > 0 else 0
            bar = "█" * int(pct / 2)
            print(f"     {etf.replace('.NS', ''):<15} {CURRENCY_SYMBOL}{amount:>10,.0f} "
                  f"({pct:.0f}%) {bar}")

        print(f"     {'Cash Reserve':<15} {CURRENCY_SYMBOL}{plan.keep_as_cash:>10,.0f} "
              f"({(plan.keep_as_cash/plan.capital)*100:.0f}%)")

        # SIP Schedule
        print(f"\n  💰 MONTHLY SIP SCHEDULE:")
        total_sip = 0
        for instrument, amount in plan.sip_schedule.items():
            print(f"     {CURRENCY_SYMBOL}{amount:>8,.0f}/month → {instrument}")
            total_sip += amount
        print(f"     {'─'*50}")
        print(f"     {CURRENCY_SYMBOL}{total_sip:>8,.0f}/month  TOTAL")

        # Stock recommendations
        if plan.recommendations:
            print(f"\n  🔍 TOP STOCK PICKS (for research — not blind buys):")
            for i, rec in enumerate(plan.recommendations, 1):
                signal_icon = "🟢" if rec.signal in (Signal.STRONG_BUY, Signal.BUY) else "🟡"
                print(f"     #{i} {signal_icon} {rec.name[:30]:<30} "
                      f"Score: {rec.composite_score:.0f}/100 | "
                      f"{rec.signal.name}")

        # Rebalancing
        if plan.rebalancing_actions:
            print(f"\n  🔄 REBALANCING NEEDED:")
            for action in plan.rebalancing_actions:
                urgency_icon = "🔴" if action['urgency'] == 'HIGH' else "🟡"
                print(f"     {urgency_icon} {action['action']}: {action['detail']}")

        # Key Actions
        print(f"\n  ✅ ACTION PLAN:")
        for i, action in enumerate(plan.key_actions, 1):
            print(f"     {i}. {action}")

        # Expected return
        print(f"\n  📈 EXPECTED RETURN: {plan.expected_annual_return}")

        # Warnings
        print(f"\n  ⚠️  IMPORTANT:")
        for w in plan.warnings[:3]:
            print(f"     • {w}")

        print(f"\n  💬 'The stock market is a device for transferring money")
        print(f"      from the impatient to the patient.' — Warren Buffett")
        print(f"{'='*70}")

    # ─────────────────────────────────────────────────────
    # AUTO-EXECUTE: PAPER TRADE BASED ON PLAN
    # ─────────────────────────────────────────────────────

    def auto_execute_etf_buys(self, plan: AutoInvestPlan) -> List[Dict]:
        """
        Execute ETF buys from the auto-invest plan (paper trading only).
        Returns list of executed trades.
        """
        executed = []

        for etf_symbol, amount in plan.etf_allocations.items():
            if amount < 100:
                continue

            try:
                df = self.research.get_stock_data(etf_symbol, "5d")
                if df is None or df.empty:
                    continue

                price = df['Close'].iloc[-1]
                qty = int(amount // price)

                if qty <= 0:
                    continue

                result = self.portfolio.buy(etf_symbol, qty, price,
                                           notes="Auto-invest plan execution")
                executed.append({
                    "symbol": etf_symbol,
                    "quantity": qty,
                    "price": round(price, 2),
                    "total": round(price * qty, 2),
                    "success": result['success'],
                    "message": result['message'],
                })
            except Exception as e:
                executed.append({
                    "symbol": etf_symbol,
                    "error": str(e),
                    "success": False,
                })

        return executed

    # ─────────────────────────────────────────────────────
    # AUTO-SIP: SIMULATE MONTHLY SIP
    # ─────────────────────────────────────────────────────

    def simulate_monthly_sip(self, months: int = 12, monthly_amount: float = 2000) -> Dict:
        """
        Simulate a monthly SIP in NIFTYBEES for the given number of months.
        Uses historical data to show what would have happened.
        """
        df = self.research.get_stock_data("NIFTYBEES.NS", "2y")
        if df is None or len(df) < months * 20:
            return {"error": "Insufficient historical data"}

        # Sample one price per month (approximately)
        monthly_prices = df['Close'].resample('ME').last().tail(months)

        total_invested = 0
        total_units = 0
        sip_log = []

        for date, price in monthly_prices.items():
            units = monthly_amount / price
            total_invested += monthly_amount
            total_units += units
            sip_log.append({
                "date": date.strftime('%b %Y'),
                "price": round(price, 2),
                "units_bought": round(units, 4),
                "total_units": round(total_units, 4),
                "invested": round(total_invested, 0),
                "value": round(total_units * price, 0),
            })

        current_price = df['Close'].iloc[-1]
        current_value = total_units * current_price
        total_return = ((current_value - total_invested) / total_invested) * 100

        return {
            "months": months,
            "monthly_amount": monthly_amount,
            "total_invested": round(total_invested, 0),
            "total_units": round(total_units, 4),
            "avg_cost_per_unit": round(total_invested / total_units, 2) if total_units > 0 else 0,
            "current_price": round(current_price, 2),
            "current_value": round(current_value, 0),
            "total_return_pct": round(total_return, 2),
            "absolute_return": round(current_value - total_invested, 0),
            "sip_log": sip_log,
        }

    def print_sip_simulation(self, result: Dict):
        """Print SIP simulation results."""
        if "error" in result:
            print(f"  ❌ {result['error']}")
            return

        print(f"\n{'='*65}")
        print(f"  💰 SIP SIMULATION — NIFTYBEES")
        print(f"  {CURRENCY_SYMBOL}{result['monthly_amount']:,.0f}/month for {result['months']} months")
        print(f"{'='*65}")

        print(f"\n  {'Month':<10} {'Price':>8} {'Units':>8} {'Invested':>10} {'Value':>10}")
        print(f"  {'─'*50}")
        for entry in result['sip_log']:
            print(f"  {entry['date']:<10} {CURRENCY_SYMBOL}{entry['price']:>7,.0f} "
                  f"{entry['units_bought']:>7.2f} "
                  f"{CURRENCY_SYMBOL}{entry['invested']:>9,.0f} "
                  f"{CURRENCY_SYMBOL}{entry['value']:>9,.0f}")

        print(f"\n  📊 SUMMARY:")
        print(f"  Total Invested:     {CURRENCY_SYMBOL}{result['total_invested']:>10,.0f}")
        print(f"  Current Value:      {CURRENCY_SYMBOL}{result['current_value']:>10,.0f}")
        print(f"  Average Cost/Unit:  {CURRENCY_SYMBOL}{result['avg_cost_per_unit']:>10,.2f}")
        print(f"  Current Price:      {CURRENCY_SYMBOL}{result['current_price']:>10,.2f}")

        ret = result['total_return_pct']
        sign = "+" if ret >= 0 else ""
        print(f"  Return:             {sign}{ret:.2f}% "
              f"({sign}{CURRENCY_SYMBOL}{result['absolute_return']:,.0f})")

        if ret > 0:
            print(f"\n  ✅ SIP works! You bought more units when price was low,")
            print(f"     reducing your average cost. Patience pays.")
        else:
            print(f"\n  📉 Short-term negative return is NORMAL. Keep investing.")
            print(f"     'Be fearful when others are greedy, greedy when others are fearful.'")
        print(f"{'='*65}")
