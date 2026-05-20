"""
Options & Futures Analysis Module
====================================
Educational module for understanding derivatives.
Greeks calculation, payoff diagrams, strategy builder.

"Derivatives are financial weapons of mass destruction." — Warren Buffett
"Derivatives, per se, are not evil. It's the misuse that's evil." — Charlie Munger

IMPORTANT: This module is EDUCATIONAL ONLY.
Beginners should NOT trade derivatives until they have 3+ years
of investing experience and ₹5L+ capital.
"""

import math
import numpy as np
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum

from config import CURRENCY_SYMBOL


class OptionType(Enum):
    CALL = "CALL"
    PUT = "PUT"


class FuturesDirection(Enum):
    LONG = "LONG"
    SHORT = "SHORT"


@dataclass
class OptionContract:
    """Represents a single option contract."""
    option_type: OptionType
    strike_price: float
    premium: float
    expiry_days: int
    lot_size: int = 25
    underlying_price: float = 0
    risk_free_rate: float = 6.5
    implied_volatility: float = 20.0


@dataclass
class OptionGreeks:
    """Option Greeks values."""
    delta: float
    gamma: float
    theta: float
    vega: float
    rho: float
    intrinsic_value: float
    time_value: float
    moneyness: str


@dataclass
class OptionStrategy:
    """Defines an options strategy."""
    name: str
    legs: List[Dict]
    max_profit: float
    max_loss: float
    breakeven: List[float]
    risk_reward_ratio: float
    when_to_use: str
    buffett_view: str


class DerivativesAnalyzer:
    """
    Educational derivatives analysis engine.
    Covers options pricing, Greeks, strategies, and futures basics.
    """

    def __init__(self):
        self.nifty_lot_size = 25
        self.banknifty_lot_size = 15

    # ─────────────────────────────────────────────────────
    # BLACK-SCHOLES OPTION PRICING
    # ─────────────────────────────────────────────────────

    def _norm_cdf(self, x: float) -> float:
        """Cumulative distribution function for standard normal."""
        return 0.5 * (1 + math.erf(x / math.sqrt(2)))

    def _norm_pdf(self, x: float) -> float:
        """Probability density function for standard normal."""
        return math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)

    def black_scholes_price(self, S: float, K: float, T: float,
                             r: float, sigma: float,
                             option_type: OptionType) -> float:
        """
        Black-Scholes option pricing.
        S: current stock/index price
        K: strike price
        T: time to expiry in years
        r: risk-free rate (decimal, e.g., 0.065 for 6.5%)
        sigma: implied volatility (decimal, e.g., 0.20 for 20%)
        """
        if T <= 0:
            if option_type == OptionType.CALL:
                return max(0, S - K)
            else:
                return max(0, K - S)

        d1 = (math.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * math.sqrt(T))
        d2 = d1 - sigma * math.sqrt(T)

        if option_type == OptionType.CALL:
            price = S * self._norm_cdf(d1) - K * math.exp(-r * T) * self._norm_cdf(d2)
        else:
            price = K * math.exp(-r * T) * self._norm_cdf(-d2) - S * self._norm_cdf(-d1)

        return max(0, price)

    # ─────────────────────────────────────────────────────
    # GREEKS CALCULATION
    # ─────────────────────────────────────────────────────

    def calculate_greeks(self, contract: OptionContract) -> OptionGreeks:
        """
        Calculate all Option Greeks.

        Delta: Price change per ₹1 move in underlying
        Gamma: Rate of change of Delta
        Theta: Time decay per day (₹ lost daily)
        Vega: Price change per 1% change in volatility
        Rho: Price change per 1% change in interest rate
        """
        S = contract.underlying_price
        K = contract.strike_price
        T = contract.expiry_days / 365
        r = contract.risk_free_rate / 100
        sigma = contract.implied_volatility / 100

        if T <= 0 or S <= 0 or K <= 0 or sigma <= 0:
            intrinsic = max(0, S - K) if contract.option_type == OptionType.CALL else max(0, K - S)
            return OptionGreeks(
                delta=1.0 if (S > K and contract.option_type == OptionType.CALL) else
                      -1.0 if (S < K and contract.option_type == OptionType.PUT) else 0,
                gamma=0, theta=0, vega=0, rho=0,
                intrinsic_value=intrinsic, time_value=0,
                moneyness="ITM" if intrinsic > 0 else "OTM"
            )

        d1 = (math.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * math.sqrt(T))
        d2 = d1 - sigma * math.sqrt(T)

        # Delta
        if contract.option_type == OptionType.CALL:
            delta = self._norm_cdf(d1)
        else:
            delta = self._norm_cdf(d1) - 1

        # Gamma (same for calls and puts)
        gamma = self._norm_pdf(d1) / (S * sigma * math.sqrt(T))

        # Theta (per day)
        common_theta = -(S * self._norm_pdf(d1) * sigma) / (2 * math.sqrt(T))
        if contract.option_type == OptionType.CALL:
            theta = (common_theta - r * K * math.exp(-r * T) * self._norm_cdf(d2)) / 365
        else:
            theta = (common_theta + r * K * math.exp(-r * T) * self._norm_cdf(-d2)) / 365

        # Vega (per 1% change in volatility)
        vega = S * math.sqrt(T) * self._norm_pdf(d1) / 100

        # Rho (per 1% change in rate)
        if contract.option_type == OptionType.CALL:
            rho = K * T * math.exp(-r * T) * self._norm_cdf(d2) / 100
        else:
            rho = -K * T * math.exp(-r * T) * self._norm_cdf(-d2) / 100

        # Intrinsic & Time Value
        if contract.option_type == OptionType.CALL:
            intrinsic = max(0, S - K)
        else:
            intrinsic = max(0, K - S)
        time_value = contract.premium - intrinsic

        # Moneyness
        if contract.option_type == OptionType.CALL:
            moneyness = "ITM" if S > K else "ATM" if abs(S - K) / S < 0.01 else "OTM"
        else:
            moneyness = "ITM" if S < K else "ATM" if abs(S - K) / S < 0.01 else "OTM"

        return OptionGreeks(
            delta=round(delta, 4),
            gamma=round(gamma, 6),
            theta=round(theta, 4),
            vega=round(vega, 4),
            rho=round(rho, 4),
            intrinsic_value=round(intrinsic, 2),
            time_value=round(max(0, time_value), 2),
            moneyness=moneyness,
        )

    # ─────────────────────────────────────────────────────
    # PAYOFF CALCULATOR
    # ─────────────────────────────────────────────────────

    def calculate_payoff(self, contract: OptionContract,
                         price_range: Tuple[float, float] = None) -> Dict:
        """
        Calculate option payoff at various expiry prices.
        Returns payoff data for plotting.
        """
        K = contract.strike_price
        premium = contract.premium
        lot = contract.lot_size

        if price_range is None:
            low = K * 0.85
            high = K * 1.15
        else:
            low, high = price_range

        prices = np.linspace(low, high, 100)
        payoffs = []

        for price in prices:
            if contract.option_type == OptionType.CALL:
                payoff_per_unit = max(0, price - K) - premium
            else:
                payoff_per_unit = max(0, K - price) - premium

            payoffs.append({
                "price": round(price, 2),
                "payoff_per_unit": round(payoff_per_unit, 2),
                "payoff_per_lot": round(payoff_per_unit * lot, 2),
            })

        # Breakeven
        if contract.option_type == OptionType.CALL:
            breakeven = K + premium
        else:
            breakeven = K - premium

        max_loss = premium * lot
        if contract.option_type == OptionType.CALL:
            max_profit = "Unlimited (theoretically)"
        else:
            max_profit = f"₹{(K - premium) * lot:,.0f} (if price goes to 0)"

        return {
            "payoff_data": payoffs,
            "breakeven": round(breakeven, 2),
            "max_loss": round(max_loss, 2),
            "max_profit": max_profit,
            "premium_paid": round(premium * lot, 2),
        }

    # ─────────────────────────────────────────────────────
    # PRE-BUILT OPTION STRATEGIES
    # ─────────────────────────────────────────────────────

    def get_strategy_info(self, strategy_name: str) -> Optional[OptionStrategy]:
        """Get information about common option strategies."""
        strategies = {
            "covered_call": OptionStrategy(
                name="Covered Call",
                legs=[
                    {"action": "OWN", "instrument": "Stock", "quantity": "1 lot"},
                    {"action": "SELL", "instrument": "OTM Call", "quantity": "1 lot"},
                ],
                max_profit=0, max_loss=0,
                breakeven=[],
                risk_reward_ratio=0,
                when_to_use="When you own a stock and expect sideways or mildly bullish movement. "
                            "Generates additional income from premium.",
                buffett_view="Buffett actually uses covered calls on large positions. "
                             "It's the ONLY options strategy that aligns with value investing — "
                             "you're being PAID to potentially sell at a price you'd be happy with.",
            ),
            "protective_put": OptionStrategy(
                name="Protective Put (Insurance)",
                legs=[
                    {"action": "OWN", "instrument": "Stock", "quantity": "1 lot"},
                    {"action": "BUY", "instrument": "OTM Put", "quantity": "1 lot"},
                ],
                max_profit=0, max_loss=0,
                breakeven=[],
                risk_reward_ratio=0,
                when_to_use="When you own a stock and want downside protection. "
                            "Like buying insurance for your portfolio.",
                buffett_view="Munger: 'Insurance is a legitimate business expense.' "
                             "Buying puts on large holdings during uncertain times is prudent. "
                             "But don't over-insure — premiums eat into returns.",
            ),
            "bull_call_spread": OptionStrategy(
                name="Bull Call Spread",
                legs=[
                    {"action": "BUY", "instrument": "ATM/ITM Call", "quantity": "1 lot"},
                    {"action": "SELL", "instrument": "OTM Call", "quantity": "1 lot"},
                ],
                max_profit=0, max_loss=0,
                breakeven=[],
                risk_reward_ratio=0,
                when_to_use="Moderately bullish view. Lower cost than buying a call outright. "
                            "Defined risk and defined reward.",
                buffett_view="Not Buffett's style, but a responsible way to take a directional "
                             "view with limited risk. Only for experienced investors.",
            ),
            "iron_condor": OptionStrategy(
                name="Iron Condor",
                legs=[
                    {"action": "SELL", "instrument": "OTM Put", "quantity": "1 lot"},
                    {"action": "BUY", "instrument": "Further OTM Put", "quantity": "1 lot"},
                    {"action": "SELL", "instrument": "OTM Call", "quantity": "1 lot"},
                    {"action": "BUY", "instrument": "Further OTM Call", "quantity": "1 lot"},
                ],
                max_profit=0, max_loss=0,
                breakeven=[],
                risk_reward_ratio=0,
                when_to_use="Expecting LOW VOLATILITY and sideways market. "
                            "Profit from time decay when market stays in a range.",
                buffett_view="Neither Buffett nor Munger would use iron condors. "
                             "'If you need complex strategies, you're speculating, not investing.'",
            ),
            "straddle": OptionStrategy(
                name="Long Straddle",
                legs=[
                    {"action": "BUY", "instrument": "ATM Call", "quantity": "1 lot"},
                    {"action": "BUY", "instrument": "ATM Put", "quantity": "1 lot"},
                ],
                max_profit=0, max_loss=0,
                breakeven=[],
                risk_reward_ratio=0,
                when_to_use="Expecting a BIG MOVE in either direction (e.g., before earnings, "
                            "budget, election result). Expensive due to double premium.",
                buffett_view="Pure speculation on volatility. Buffett: 'If you must bet on events, "
                             "at least understand you're gambling, not investing.'",
            ),
        }
        return strategies.get(strategy_name.lower().replace(' ', '_'))

    def list_strategies(self) -> List[Dict]:
        """List all available option strategies with risk levels."""
        return [
            {"name": "Covered Call", "risk": "LOW", "level": "Intermediate",
             "direction": "Neutral/Mild Bull", "key": "covered_call"},
            {"name": "Protective Put", "risk": "LOW", "level": "Intermediate",
             "direction": "Hedge/Insurance", "key": "protective_put"},
            {"name": "Bull Call Spread", "risk": "MODERATE", "level": "Advanced",
             "direction": "Bullish", "key": "bull_call_spread"},
            {"name": "Iron Condor", "risk": "MODERATE", "level": "Expert",
             "direction": "Neutral/Range-bound", "key": "iron_condor"},
            {"name": "Long Straddle", "risk": "HIGH", "level": "Expert",
             "direction": "High Volatility Bet", "key": "straddle"},
        ]

    # ─────────────────────────────────────────────────────
    # FUTURES BASICS
    # ─────────────────────────────────────────────────────

    def calculate_futures_margin(self, index_price: float, lot_size: int = 25,
                                  margin_pct: float = 12) -> Dict:
        """Calculate futures margin requirements."""
        contract_value = index_price * lot_size
        margin_required = contract_value * margin_pct / 100

        return {
            "index_price": round(index_price, 2),
            "lot_size": lot_size,
            "contract_value": round(contract_value, 2),
            "margin_required": round(margin_required, 2),
            "margin_pct": margin_pct,
            "leverage": round(contract_value / margin_required, 1),
            "per_point_pnl": lot_size,
            "warning": f"1% adverse move = ₹{contract_value * 0.01:,.0f} loss "
                       f"({(contract_value * 0.01 / margin_required) * 100:.1f}% of margin)",
        }

    def calculate_futures_pnl(self, entry_price: float, exit_price: float,
                                lot_size: int = 25,
                                direction: FuturesDirection = FuturesDirection.LONG) -> Dict:
        """Calculate futures P&L."""
        if direction == FuturesDirection.LONG:
            points = exit_price - entry_price
        else:
            points = entry_price - exit_price

        pnl = points * lot_size
        pnl_pct = (points / entry_price) * 100

        return {
            "direction": direction.value,
            "entry": round(entry_price, 2),
            "exit": round(exit_price, 2),
            "points": round(points, 2),
            "pnl": round(pnl, 2),
            "pnl_pct": round(pnl_pct, 2),
            "lot_size": lot_size,
        }

    # ─────────────────────────────────────────────────────
    # PRINT METHODS
    # ─────────────────────────────────────────────────────

    def print_greeks(self, contract: OptionContract, greeks: OptionGreeks):
        """Print formatted Greeks analysis."""
        print(f"\n{'='*60}")
        print(f"  📊 OPTION GREEKS ANALYSIS")
        print(f"  {contract.option_type.value} | Strike: ₹{contract.strike_price:,.0f} | "
              f"Premium: ₹{contract.premium:,.2f}")
        print(f"  Underlying: ₹{contract.underlying_price:,.0f} | "
              f"Expiry: {contract.expiry_days} days | IV: {contract.implied_volatility}%")
        print(f"{'='*60}")

        print(f"\n  Moneyness: {greeks.moneyness}")
        print(f"  Intrinsic Value: ₹{greeks.intrinsic_value:,.2f}")
        print(f"  Time Value:      ₹{greeks.time_value:,.2f}")

        print(f"\n  📐 THE GREEKS:")
        print(f"  Delta (Δ):  {greeks.delta:>+8.4f}  → "
              f"₹{abs(greeks.delta) * contract.lot_size:,.1f} P&L per ₹1 move")
        print(f"  Gamma (Γ):  {greeks.gamma:>+8.6f}  → "
              f"Delta changes by {greeks.gamma:.4f} per ₹1 move")
        print(f"  Theta (Θ):  {greeks.theta:>+8.4f}  → "
              f"₹{abs(greeks.theta) * contract.lot_size:,.2f} lost per day (time decay)")
        print(f"  Vega  (ν):  {greeks.vega:>+8.4f}  → "
              f"₹{abs(greeks.vega) * contract.lot_size:,.2f} per 1% IV change")
        print(f"  Rho   (ρ):  {greeks.rho:>+8.4f}  → "
              f"₹{abs(greeks.rho) * contract.lot_size:,.2f} per 1% rate change")

        print(f"\n  💡 KEY INSIGHTS:")
        if abs(greeks.delta) > 0.7:
            print(f"     • High Delta — option moves closely with underlying (deep ITM)")
        elif abs(greeks.delta) < 0.3:
            print(f"     • Low Delta — option has low probability of expiring ITM")

        if greeks.theta < -1:
            print(f"     • Heavy time decay — option loses ₹{abs(greeks.theta)*contract.lot_size:,.0f}/day")

        print(f"\n  ⚠️  BUFFETT WARNING:")
        print(f"     'Derivatives are financial weapons of mass destruction.'")
        print(f"     Only use options for hedging, never for speculation as a beginner.")
        print(f"{'='*60}")

    def print_strategy_info(self, strategy: OptionStrategy):
        """Print formatted strategy information."""
        print(f"\n{'='*60}")
        print(f"  📋 STRATEGY: {strategy.name}")
        print(f"{'='*60}")

        print(f"\n  📐 LEGS:")
        for i, leg in enumerate(strategy.legs, 1):
            print(f"     {i}. {leg['action']} {leg['instrument']} × {leg['quantity']}")

        print(f"\n  📌 WHEN TO USE:")
        print(f"     {strategy.when_to_use}")

        print(f"\n  🏛️  BUFFETT/MUNGER VIEW:")
        print(f"     {strategy.buffett_view}")

        print(f"\n  ⚠️  BEGINNER NOTE:")
        print(f"     Do NOT trade options with less than 3 years experience")
        print(f"     and ₹5L+ capital. Learn the theory, paper trade extensively,")
        print(f"     then proceed with extreme caution.")
        print(f"{'='*60}")

    def print_futures_analysis(self, margin: Dict):
        """Print futures margin analysis."""
        print(f"\n{'='*60}")
        print(f"  📊 FUTURES MARGIN ANALYSIS")
        print(f"{'='*60}")
        print(f"  Index Price:     ₹{margin['index_price']:>10,.0f}")
        print(f"  Lot Size:        {margin['lot_size']:>10}")
        print(f"  Contract Value:  ₹{margin['contract_value']:>10,.0f}")
        print(f"  Margin Required: ₹{margin['margin_required']:>10,.0f} ({margin['margin_pct']}%)")
        print(f"  Leverage:        {margin['leverage']:>10.1f}x")
        print(f"  P&L per point:   ₹{margin['per_point_pnl']:>10}")
        print(f"\n  ⚠️  {margin['warning']}")
        print(f"\n  🏛️  Buffett: 'Leverage is the only way a smart person can go broke.'")
        print(f"     Futures use {margin['leverage']:.0f}x leverage — a 5% adverse move wipes out")
        print(f"     {margin['leverage'] * 5:.0f}% of your margin. Beginners: STAY AWAY.")
        print(f"{'='*60}")
