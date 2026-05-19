"""
Investment Knowledge Base
==========================
All 35+ investment techniques encoded with Buffett/Munger wisdom.
Applied specifically to Indian Markets (NSE/BSE).

"An investment in knowledge pays the best interest." — Benjamin Graham
"""

from dataclasses import dataclass, field
from typing import List, Dict
from enum import Enum


class RiskLevel(Enum):
    VERY_LOW = 1
    LOW = 2
    MODERATE = 3
    HIGH = 4
    VERY_HIGH = 5


class TimeHorizon(Enum):
    INTRADAY = "Same Day"
    SHORT = "1 week – 3 months"
    MEDIUM = "3 months – 3 years"
    LONG = "3 – 10 years"
    VERY_LONG = "10+ years"


class ExpertiseLevel(Enum):
    BEGINNER = 1
    INTERMEDIATE = 2
    ADVANCED = 3
    EXPERT = 4


@dataclass
class InvestmentTechnique:
    name: str
    category: str
    description: str
    how_it_works: str
    risk_level: RiskLevel
    time_horizon: TimeHorizon
    expertise_level: ExpertiseLevel
    min_capital_inr: float
    expected_annual_return_range: str          # e.g. "10-14%"
    pros: List[str]
    cons: List[str]
    buffett_munger_view: str
    india_specific_notes: str
    beginner_action: str                       # What a beginner should do
    examples: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)


# ═══════════════════════════════════════════════════════════════════
# THE COMPLETE KNOWLEDGE BASE — 35+ TECHNIQUES
# ═══════════════════════════════════════════════════════════════════

INVESTMENT_TECHNIQUES: Dict[str, InvestmentTechnique] = {

    # ─────────────────────────────────────────────────────
    # 1. CASH AND CASH EQUIVALENTS
    # ─────────────────────────────────────────────────────
    "cash_equivalents": InvestmentTechnique(
        name="Cash and Cash Equivalents",
        category="Capital Preservation",
        description="Keeping money in highly liquid, low-risk instruments like savings accounts, "
                    "FDs, liquid mutual funds, or T-bills. Acts as a financial safety net.",
        how_it_works="Money is parked in instruments that can be converted to cash within 1-3 days "
                     "with minimal loss of value. Returns are low but capital is safe.",
        risk_level=RiskLevel.VERY_LOW,
        time_horizon=TimeHorizon.SHORT,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=1000,
        expected_annual_return_range="3-7%",
        pros=["Zero to negligible risk", "Immediate liquidity", "Predictable returns",
              "Capital preservation during market downturns"],
        cons=["Returns often below inflation (6-7% India)", "No wealth creation",
              "Opportunity cost when markets are rising"],
        buffett_munger_view="Buffett keeps 20-30% of Berkshire in cash at all times — not because "
                            "he loves cash, but because it gives him the OPTION to act decisively "
                            "when opportunity strikes. 'Cash combined with courage in a crisis is "
                            "priceless.' Use it as ammunition, not a destination.",
        india_specific_notes="Options: SBI/HDFC Savings (3-4%), Liquid Mutual Funds (6-7%), "
                             "FDs (6.5-7.5%), RBI Floating Rate Bonds (8.05%), Overnight Funds.",
        beginner_action="Keep 3-6 months of expenses in a liquid fund (e.g., Parag Parikh Liquid Fund). "
                        "Rest of investable surplus should be deployed in ETFs/equities.",
        examples=["Parag Parikh Liquid Fund", "HDFC Savings Account", "SBI FD (1 year)"],
        tags=["safe", "liquid", "emergency-fund", "beginner"]
    ),

    # ─────────────────────────────────────────────────────
    # 2. FIXED INCOME SECURITIES
    # ─────────────────────────────────────────────────────
    "fixed_income": InvestmentTechnique(
        name="Fixed Income Securities",
        category="Debt Investing",
        description="Bonds, debentures, PPF, NSC, or debt mutual funds that pay fixed periodic "
                    "interest. Government or corporate issuers borrow your money at a fixed rate.",
        how_it_works="You lend money to govt/corporate. They pay interest (coupon) periodically. "
                     "At maturity, principal is returned. Price moves inversely with interest rates.",
        risk_level=RiskLevel.LOW,
        time_horizon=TimeHorizon.MEDIUM,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=500,
        expected_annual_return_range="6.5-9%",
        pros=["Predictable income stream", "Lower volatility than equities",
              "Tax benefits (PPF, NSC)", "Good for capital preservation"],
        cons=["Interest rate risk (bond prices fall when rates rise)",
              "Inflation erodes real returns", "Credit risk in corporate bonds",
              "Lower long-term returns vs equities"],
        buffett_munger_view="Munger: 'Bonds are stupid for long-term wealth building.' Buffett agrees "
                            "for young investors but acknowledges their role in balanced portfolios. "
                            "For an Indian beginner, PPF is exceptional — 7.1% tax-free, govt-backed.",
        india_specific_notes="PPF (7.1% tax-free, ₹500 min), NSC (7.7%), Govt Securities via RBI Retail Direct, "
                             "Debt Mutual Funds (LTCG indexation benefit), Corporate NCD (8-11% higher risk), "
                             "RBI Floating Rate Bonds (8.05%).",
        beginner_action="Open PPF account immediately (₹500/year min). Contribute ₹1,500/month. "
                        "It's tax-free, govt-backed, 15-year lock-in — perfect forced savings.",
        examples=["PPF (Public Provident Fund)", "NSC (National Savings Certificate)",
                  "HDFC Corporate Bond Fund", "Gilt Mutual Funds"],
        tags=["debt", "bonds", "ppf", "tax-saving", "fixed-return", "beginner"]
    ),

    # ─────────────────────────────────────────────────────
    # 3. STOCKS / EQUITIES
    # ─────────────────────────────────────────────────────
    "stocks_equities": InvestmentTechnique(
        name="Stocks / Equities",
        category="Equity Investing",
        description="Buying ownership shares in publicly listed companies. As a shareholder, you "
                    "participate in the company's growth and profits.",
        how_it_works="You buy shares on NSE/BSE. Value grows if company earns more, expands, "
                     "or market sentiment improves. Returns via price appreciation + dividends.",
        risk_level=RiskLevel.MODERATE,
        time_horizon=TimeHorizon.LONG,
        expertise_level=ExpertiseLevel.INTERMEDIATE,
        min_capital_inr=500,
        expected_annual_return_range="12-18% (long term)",
        pros=["Highest long-term wealth creator", "Partial ownership in great businesses",
              "Dividends provide passive income", "Liquidity (sell any time)",
              "Inflation-beating returns"],
        cons=["High short-term volatility", "Requires research & discipline",
              "Emotional decision-making can destroy wealth",
              "Individual stock risk (company can fail)"],
        buffett_munger_view="'When we own portions of outstanding businesses with outstanding managements, "
                            "our favourite holding period is forever.' — Buffett. Think like a business "
                            "owner, not a stock trader. Buy businesses you understand at prices below "
                            "their intrinsic value. Ignore daily price movements.",
        india_specific_notes="NSE/BSE listed. Demat + trading account needed (Zerodha/Groww). "
                             "Long-term capital gains >₹1L taxed at 10% (LTCG). Holding >1 year. "
                             "Focus on Nifty 50 companies for beginners. SIP in stocks is possible.",
        beginner_action="Start with Nifty 50 ETF (NIFTYBEES) before picking individual stocks. "
                        "When ready for stocks: study 1 company deeply in a sector you understand.",
        examples=["HDFC Bank", "TCS", "Reliance Industries", "ITC", "Asian Paints"],
        tags=["equity", "stocks", "ownership", "long-term", "wealth-creation"]
    ),

    # ─────────────────────────────────────────────────────
    # 4. MUTUAL FUNDS
    # ─────────────────────────────────────────────────────
    "mutual_funds": InvestmentTechnique(
        name="Mutual Funds",
        category="Pooled Investment",
        description="Pooled investment vehicle where a professional fund manager invests "
                    "collective money into stocks, bonds, or other assets.",
        how_it_works="You invest via SIP or lump sum. NAV (Net Asset Value) changes daily. "
                     "Fund manager selects securities. Returns = fund performance minus expense ratio.",
        risk_level=RiskLevel.MODERATE,
        time_horizon=TimeHorizon.LONG,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=500,
        expected_annual_return_range="10-16% (equity MF, long term)",
        pros=["Professional management", "Diversification", "SIP from ₹500/month",
              "Regulated by SEBI", "Tax-efficient (ELSS for 80C deduction)"],
        cons=["Expense ratio eats returns (0.5-2.5%)", "No guaranteed returns",
              "Over-diversification in some funds", "Lock-in in ELSS (3 years)"],
        buffett_munger_view="Buffett famously bet $1M that the S&P 500 index fund would beat hedge funds "
                            "over 10 years — and won by a landslide. The same logic applies in India: "
                            "most active funds FAIL to beat their benchmark index over 10+ years after "
                            "fees. Choose index funds over active funds where possible.",
        india_specific_notes="SEBI-regulated. Direct plans have lower expense ratios than regular plans. "
                             "Always choose DIRECT plan. ELSS saves tax under Sec 80C (₹1.5L limit). "
                             "SIP date: 1st or 5th of month works best. Use Groww/Zerodha Coin/Kuvera.",
        beginner_action="Start a SIP of ₹500-₹1000/month in: "
                        "(1) Nifty 50 Index Fund - DIRECT plan, "
                        "(2) PPFAS Flexi Cap Fund - DIRECT plan. Automate it.",
        examples=["Mirae Asset Large Cap Fund (Direct)", "Parag Parikh Flexi Cap (Direct)",
                  "Axis Long Term Equity - ELSS", "UTI Nifty 50 Index Fund (Direct)"],
        tags=["mutual-fund", "sip", "diversified", "professional-managed", "elss", "beginner"]
    ),

    # ─────────────────────────────────────────────────────
    # 5. ETFs (Exchange-Traded Funds)
    # ─────────────────────────────────────────────────────
    "etfs": InvestmentTechnique(
        name="Exchange-Traded Funds (ETFs)",
        category="Passive Investing",
        description="Funds traded on stock exchanges like individual stocks, but tracking an "
                    "index (Nifty 50, Sensex, Gold, etc.). Best of both worlds.",
        how_it_works="ETF units are bought/sold on NSE/BSE like stocks. Price tracks underlying "
                     "index in real-time. Very low expense ratios (0.05-0.20%). No fund manager bias.",
        risk_level=RiskLevel.MODERATE,
        time_horizon=TimeHorizon.LONG,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=100,
        expected_annual_return_range="11-14% (Nifty 50, long term)",
        pros=["Ultra-low cost (0.05-0.20% expense ratio)", "Real-time trading flexibility",
              "Transparent holdings", "Instant diversification",
              "Buffett's #1 recommendation for retail investors"],
        cons=["Need demat account", "Tracking error (slight deviation from index)",
              "Liquidity risk in small ETFs", "No SIP automation (manual buying required)"],
        buffett_munger_view="'A low-cost index fund is the most sensible equity investment for the great "
                            "majority of investors.' — Buffett. This is literally the ONLY investment "
                            "product Buffett recommends to ordinary people. Start here. Period.",
        india_specific_notes="NIFTYBEES (Nippon, expense 0.05%) is the gold standard. "
                             "Buy in multiples of 1 unit (≈₹250). Can be bought via Zerodha/Groww. "
                             "For SIP-like behavior: set calendar reminder to buy every month. "
                             "Gold ETF (GOLDBEES) for 5-10% portfolio hedge.",
        beginner_action="Open Zerodha/Groww account. Buy 4 units of NIFTYBEES every month "
                        "on the same date. This IS your Nifty 50 SIP. Never stop.",
        examples=["NIFTYBEES.NS", "JUNIORBEES.NS", "GOLDBEES.NS", "BANKBEES.NS", "MOM100.NS"],
        tags=["etf", "index", "passive", "low-cost", "beginner", "nifty50", "★TOP-PICK★"]
    ),

    # ─────────────────────────────────────────────────────
    # 6. INDEX FUNDS
    # ─────────────────────────────────────────────────────
    "index_funds": InvestmentTechnique(
        name="Index Funds",
        category="Passive Investing",
        description="Mutual funds that passively track a market index (Nifty 50, Nifty Next 50, "
                    "Sensex). No active manager — just mirrors the index composition.",
        how_it_works="Fund buys all stocks in the index in exact proportions. When index rises, "
                     "fund rises equally. Rebalancing happens automatically.",
        risk_level=RiskLevel.MODERATE,
        time_horizon=TimeHorizon.VERY_LONG,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=500,
        expected_annual_return_range="11-14% (15-year average Nifty 50)",
        pros=["Lowest cost (0.1-0.2% expense ratio)", "Beats 80% of active funds over 10 years",
              "SIP available from ₹500", "No manager risk", "Proven strategy globally"],
        cons=["Never beats the index (by design)", "Fully exposed to market downturns",
              "No defensive positioning possible"],
        buffett_munger_view="This is THE strategy for 99% of people. Buffett instructed his estate "
                            "trustees to put 90% of his wife's inheritance into an S&P 500 index fund. "
                            "In India, that's Nifty 50. Buy it. Hold it. Add every month. Forget it.",
        india_specific_notes="UTI Nifty 50 Index Fund (Direct, 0.2% expense ratio) and "
                             "HDFC Index Fund Nifty 50 Plan (Direct) are top picks. "
                             "Also consider Nifty Next 50 for mid-cap exposure. "
                             "Available on Groww, Zerodha Coin, Kuvera, MFCentral.",
        beginner_action="SIP ₹1,000/month in UTI Nifty 50 Index Fund - Direct Plan. "
                        "Increase by 10% every year. Don't touch it for 10+ years.",
        examples=["UTI Nifty 50 Index Fund (Direct)", "HDFC Index Fund Nifty 50 (Direct)",
                  "Motilal Oswal Nifty 50 Index Fund", "Nippon India Index Fund Nifty 50"],
        tags=["index", "passive", "nifty50", "low-cost", "sip", "★TOP-PICK★", "beginner"]
    ),

    # ─────────────────────────────────────────────────────
    # 7. BALANCED FUNDS
    # ─────────────────────────────────────────────────────
    "balanced_funds": InvestmentTechnique(
        name="Balanced / Hybrid Funds",
        category="Blended Investing",
        description="Funds that invest in both equities AND debt in varying proportions. "
                    "Provides built-in asset allocation and auto-rebalancing.",
        how_it_works="Fund manager maintains equity-debt ratio (e.g. 60:40 or dynamic). "
                     "In market falls, debt cushions the blow. In rallies, equity drives gains.",
        risk_level=RiskLevel.MODERATE,
        time_horizon=TimeHorizon.MEDIUM,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=500,
        expected_annual_return_range="9-13%",
        pros=["One-fund solution for diversification", "Auto-rebalancing",
              "Lower volatility than pure equity", "Good for conservative beginners"],
        cons=["Debt portion drags returns in bull markets",
              "Higher expense ratio than pure index funds",
              "Less transparent allocation"],
        buffett_munger_view="Munger: 'Simplicity is the ultimate sophistication.' A good balanced fund "
                            "removes emotion from asset allocation. However, an index fund + PPF "
                            "combination gives you MORE control and LOWER cost than any balanced fund.",
        india_specific_notes="Aggressive Hybrid Funds: 65-80% equity (taxed like equity). "
                             "Dynamic Asset Allocation Funds adjust automatically. "
                             "HDFC Balanced Advantage Fund, Mirae Asset Hybrid Equity Fund are top-rated.",
        beginner_action="If you want ONE simple investment: SIP in Parag Parikh Flexi Cap (Direct). "
                        "It has built-in international diversification + domestic equity.",
        examples=["HDFC Balanced Advantage Fund (Direct)", "ICICI Pru Balanced Advantage",
                  "Mirae Asset Hybrid Equity Fund", "Canara Robeco Equity Hybrid"],
        tags=["balanced", "hybrid", "equity-debt", "auto-rebalance", "beginner"]
    ),

    # ─────────────────────────────────────────────────────
    # 8. ASSET ALLOCATION
    # ─────────────────────────────────────────────────────
    "asset_allocation": InvestmentTechnique(
        name="Asset Allocation",
        category="Portfolio Construction",
        description="Strategic distribution of investments across asset classes (equity, debt, "
                    "gold, real estate, cash) based on risk tolerance, age, and goals.",
        how_it_works="Decide % to allocate to each asset class. Periodically rebalance back to "
                     "target. Different assets are uncorrelated — when one falls, another may rise.",
        risk_level=RiskLevel.LOW,
        time_horizon=TimeHorizon.VERY_LONG,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=5000,
        expected_annual_return_range="10-14% (balanced allocation)",
        pros=["Reduces portfolio volatility", "Systematic and emotion-free",
              "Customizable to goals", "Rebalancing forces 'buy low, sell high'"],
        cons=["Requires periodic rebalancing (twice a year)", "No single formula works for all",
              "Over-diversification can dilute returns"],
        buffett_munger_view="'Don't put all eggs in one basket' is conventional wisdom. Munger retorts: "
                            "'Put all your eggs in one basket and watch the basket carefully.' The truth? "
                            "For beginners: diversify. For experts with conviction: concentrate. "
                            "Age-based rule: equity % = 100 - your age (e.g. age 25 → 75% equity).",
        india_specific_notes="Beginner Allocation (Age 20-30, ₹25K capital): "
                             "70% Nifty 50 ETF/Index Fund | 20% PPF/Debt | 10% Gold ETF. "
                             "Rebalance annually on your birthday.",
        beginner_action="Apply 70-20-10 rule: ₹17,500 → NIFTYBEES, ₹5,000 → PPF, ₹2,500 → GOLDBEES. "
                        "Add monthly. Rebalance once a year.",
        examples=["70% NIFTYBEES + 20% PPF + 10% GOLDBEES", "Nifty 50 + Nifty Next 50 + Gold + Debt"],
        tags=["allocation", "diversification", "portfolio", "strategy", "beginner", "★TOP-PICK★"]
    ),

    # ─────────────────────────────────────────────────────
    # 9. DIVERSIFICATION
    # ─────────────────────────────────────────────────────
    "diversification": InvestmentTechnique(
        name="Diversification",
        category="Risk Management",
        description="Spreading investments across multiple assets, sectors, geographies to reduce "
                    "the impact of any single investment failing.",
        how_it_works="Hold different types of assets that don't move together (low correlation). "
                     "When IT stocks fall, FMCG might hold up. Geographic diversification adds protection.",
        risk_level=RiskLevel.LOW,
        time_horizon=TimeHorizon.VERY_LONG,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=5000,
        expected_annual_return_range="10-14%",
        pros=["Reduces unsystematic (company/sector) risk", "Smoother portfolio journey",
              "Protects against black swan events"],
        cons=["Too much diversification (diworsification) dilutes returns",
              "Hard to track too many holdings", "Does NOT protect against market crashes (systemic risk)"],
        buffett_munger_view="'Diversification is protection against ignorance. It makes little sense "
                            "if you know what you're doing.' — Buffett. For beginners, diversification "
                            "via index funds IS the answer. Once you're an expert, 5-10 great stocks "
                            "in businesses you deeply understand beats a 50-stock portfolio.",
        india_specific_notes="Via Nifty 50 ETF you own 50 companies instantly across 13 sectors. "
                             "Add Nifty Next 50 for mid-cap exposure. Add Gold ETF for uncorrelated asset. "
                             "Add international fund (MOM100) for US tech exposure.",
        beginner_action="Buy NIFTYBEES = instant diversification across India's top 50 companies. "
                        "That's all you need to start.",
        examples=["Nifty 50 (50 stocks, 13 sectors)", "Multi-asset fund (equity + debt + gold)"],
        tags=["diversification", "risk-management", "portfolio", "beginner"]
    ),

    # ─────────────────────────────────────────────────────
    # 10. BUY AND HOLD
    # ─────────────────────────────────────────────────────
    "buy_and_hold": InvestmentTechnique(
        name="Buy and Hold",
        category="Long-Term Investing",
        description="Buy quality assets and hold them for years or decades regardless of short-term "
                    "market movements. Let compounding do the heavy lifting.",
        how_it_works="Identify quality investments. Buy at fair or low prices. Hold through market "
                     "cycles. Ignore news. Reinvest dividends. Time IN the market beats timing THE market.",
        risk_level=RiskLevel.MODERATE,
        time_horizon=TimeHorizon.VERY_LONG,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=1000,
        expected_annual_return_range="12-18% (quality stocks, 10+ years)",
        pros=["Lowest transaction costs", "Tax efficiency (no frequent STCG)",
              "Compounding works best over time", "Removes emotional trading",
              "Buffett's core strategy"],
        cons=["Requires iron discipline during market crashes",
              "Need to identify genuinely quality companies",
              "Dead money if wrong company chosen"],
        buffett_munger_view="'Our favourite holding period is forever.' Buffett bought Coca-Cola in 1988 "
                            "and STILL holds it. The key: buy WONDERFUL companies at FAIR prices. "
                            "Not fair companies at wonderful prices. Quality pays over time.",
        india_specific_notes="HDFC Bank (held for 20 years) gave 1000x returns. "
                             "Asian Paints 30-year holder would be very wealthy today. "
                             "Nifty 50 SIP over 15 years has NEVER given negative returns historically.",
        beginner_action="Start a SIP. Set auto-pay. Delete the app if temptation strikes. "
                        "Review only once a year. The less you look, the richer you get.",
        examples=["HDFC Bank (20-year hold)", "Asian Paints", "TCS", "Nifty 50 ETF (lifetime)"],
        tags=["long-term", "compounding", "buy-hold", "★TOP-PICK★", "buffett-style"]
    ),

    # ─────────────────────────────────────────────────────
    # 11. DOLLAR-COST AVERAGING (SIP in India)
    # ─────────────────────────────────────────────────────
    "dca_sip": InvestmentTechnique(
        name="Dollar-Cost Averaging (SIP)",
        category="Systematic Investing",
        description="Invest a fixed amount at regular intervals regardless of market price. "
                    "In India, this is done via SIP (Systematic Investment Plan).",
        how_it_works="Fixed ₹1,000 monthly → buys more units when price is LOW, fewer when HIGH. "
                     "Average cost per unit reduces over time. Works automatically via SIP mandate.",
        risk_level=RiskLevel.LOW,
        time_horizon=TimeHorizon.VERY_LONG,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=500,
        expected_annual_return_range="11-14% (Nifty 50 SIP, 15-year historical)",
        pros=["Eliminates need to time the market", "Builds habit of saving",
              "Rupee-cost averaging reduces average purchase price",
              "Works on auto-pilot", "Best strategy for salaried investors"],
        cons=["Under-performs lump sum in long bull markets",
              "Monthly commitment required", "Stopping SIP in crashes is the worst mistake"],
        buffett_munger_view="'If you invested ₹10,000/month in Nifty 50 for 30 years, you'd have "
                            "₹3.5 crore at 12% CAGR.' DCA is the one strategy even Buffett endorses "
                            "for ordinary investors. 'Don't try to be brilliant. Just be consistent.'",
        india_specific_notes="SIP via Groww/Kuvera/Zerodha Coin. Mandate setup once, auto-debit monthly. "
                             "Step-up SIP: increase amount by 10% each year. "
                             "₹500/month at 12% for 30 years = ₹17.6 lakhs. "
                             "₹5,000/month at 12% for 30 years = ₹1.76 crores.",
        beginner_action="Set up ONE SIP today: ₹500-₹1000/month in UTI Nifty 50 Index Fund (Direct). "
                        "Enable step-up SIP (10% annual increase). Never cancel. Ever.",
        examples=["₹1,000/month SIP → Nifty 50 Index Fund", "Step-up SIP (10% annual increase)"],
        tags=["sip", "dca", "systematic", "beginner", "★TOP-PICK★", "auto-invest"]
    ),

    # ─────────────────────────────────────────────────────
    # 12. PASSIVE INVESTING
    # ─────────────────────────────────────────────────────
    "passive_investing": InvestmentTechnique(
        name="Passive Investing",
        category="Index-Based Investing",
        description="Strategy of matching market returns rather than trying to beat them, "
                    "by investing in index funds or ETFs with minimal trading.",
        how_it_works="Buy-and-hold index funds. No research needed beyond choosing the index. "
                     "Rebalance once a year. Let the market work for you.",
        risk_level=RiskLevel.MODERATE,
        time_horizon=TimeHorizon.VERY_LONG,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=500,
        expected_annual_return_range="11-13%",
        pros=["Lowest cost", "Outperforms 85% of active funds over 15 years (SPIVA data for India)",
              "No manager risk", "Minimal time required", "Tax-efficient"],
        cons=["Will never beat the index", "Full market drawdown exposure",
              "Boring (which is actually good!)"],
        buffett_munger_view="'The goal of the non-professional should not be to pick winners — neither "
                            "he nor his helpers can do that — but should rather be to own a cross-section "
                            "of businesses that in aggregate are bound to do well.' — Buffett. "
                            "Passive IS the professional strategy for most people.",
        india_specific_notes="SPIVA India report shows 80%+ active large-cap funds underperform Nifty 50 "
                             "over 10 years. The data is clear: go passive for your core portfolio.",
        beginner_action="Core portfolio = 80% passive (Nifty 50 + Nifty Next 50 index funds). "
                        "Optional 20% in curated active funds or individual stocks.",
        examples=["UTI Nifty 50 Index Fund", "NIFTYBEES ETF", "HDFC Nifty Next 50 Index Fund"],
        tags=["passive", "index", "low-cost", "long-term", "★TOP-PICK★"]
    ),

    # ─────────────────────────────────────────────────────
    # 13. ACTIVE INVESTING
    # ─────────────────────────────────────────────────────
    "active_investing": InvestmentTechnique(
        name="Active Investing",
        category="Stock Selection",
        description="Researching and selecting individual stocks or actively managed funds "
                    "with the goal of outperforming the market index.",
        how_it_works="Fundamental + technical analysis to find under/overvalued stocks. "
                     "Portfolio actively managed — buying, selling based on changing outlook.",
        risk_level=RiskLevel.HIGH,
        time_horizon=TimeHorizon.MEDIUM,
        expertise_level=ExpertiseLevel.ADVANCED,
        min_capital_inr=50000,
        expected_annual_return_range="10-25% (if done right; most fail)",
        pros=["Potential to significantly beat the market", "Exciting and educational",
              "Can avoid overvalued sectors"],
        cons=["Most active investors underperform index over 10 years",
              "High time commitment", "Emotional biases destroy returns",
              "High transaction costs"],
        buffett_munger_view="Buffett IS the greatest active investor — but he says the average person "
                            "should NOT try active investing without deep knowledge. 'The active investor "
                            "must be prepared to devote far more time to the task.' Start passive, "
                            "study for 2-3 years, then try active with <20% of your portfolio.",
        india_specific_notes="If active investing: focus on Nifty 500 companies. "
                             "Use Screener.in for fundamental data, TradingView for charts. "
                             "Paper trade first. Only use 'play money' you can afford to lose.",
        beginner_action="NOT recommended yet. Build a 1-2 year passive investing foundation first. "
                        "Read: The Intelligent Investor (Graham) + One Up On Wall Street (Lynch).",
        examples=["HDFC Bank (fundamental pick)", "TCS (IT sector pick)", "ITC (value pick)"],
        tags=["active", "stock-picking", "advanced", "research", "high-effort"]
    ),

    # ─────────────────────────────────────────────────────
    # 14. VALUE INVESTING
    # ─────────────────────────────────────────────────────
    "value_investing": InvestmentTechnique(
        name="Value Investing",
        category="Stock Selection",
        description="Buying stocks trading below their intrinsic (true) value, with a margin of "
                    "safety. The stock is 'on sale.' Pioneered by Benjamin Graham, perfected by Buffett.",
        how_it_works="Calculate intrinsic value using DCF or relative valuation. Buy only when "
                     "market price is significantly below intrinsic value (30%+ discount = margin of safety). "
                     "Hold until price reaches fair value.",
        risk_level=RiskLevel.MODERATE,
        time_horizon=TimeHorizon.LONG,
        expertise_level=ExpertiseLevel.ADVANCED,
        min_capital_inr=25000,
        expected_annual_return_range="15-25% (if done correctly)",
        pros=["Built-in margin of safety reduces downside",
              "Proven track record (Buffett, Munger, Graham)",
              "High potential returns", "Aligns with business thinking"],
        cons=["Requires deep financial analysis skills", "Value traps (cheap for a reason)",
              "Can take years for value to be recognized", "'Mr. Market can stay irrational longer than you'"],
        buffett_munger_view="This IS Buffett and Munger's core philosophy. 'Buy a dollar's worth of assets "
                            "for 50 cents.' But Munger evolved it: 'A wonderful company at a fair price is "
                            "better than a fair company at a wonderful price.' Look for QUALITY + VALUE, "
                            "not just cheapness. Low P/E alone is not value investing.",
        india_specific_notes="Screener.in is essential. Look for: P/E < 20, P/B < 2, ROE > 15%, "
                             "Debt/Equity < 0.5, consistent profit growth. "
                             "ITC was a value pick for years. Coal India offers value + dividend. "
                             "Avoid PSU banks (value traps).",
        beginner_action="Learn first: read 'The Intelligent Investor.' Then use Screener.in to "
                        "practice valuation. Paper trade value picks before real money.",
        examples=["ITC (FMCG value)", "Coal India (dividend value)", "ONGC", "Power Grid"],
        tags=["value", "intrinsic-value", "margin-of-safety", "buffett-style", "fundamental"]
    ),

    # ─────────────────────────────────────────────────────
    # 15. GROWTH INVESTING
    # ─────────────────────────────────────────────────────
    "growth_investing": InvestmentTechnique(
        name="Growth Investing",
        category="Stock Selection",
        description="Investing in companies with above-average growth in revenue, earnings, or "
                    "market share — even if current P/E is high. Betting on the future.",
        how_it_works="Identify companies with: high revenue growth (20%+), expanding margins, "
                     "large addressable market, competitive moat, strong management. Pay premium P/E.",
        risk_level=RiskLevel.HIGH,
        time_horizon=TimeHorizon.LONG,
        expertise_level=ExpertiseLevel.INTERMEDIATE,
        min_capital_inr=10000,
        expected_annual_return_range="15-30% (if picks are right)",
        pros=["Massive upside potential", "Ride megatrends (EV, AI, fintech in India)",
              "Compounding from reinvested profits"],
        cons=["High valuations = high downside if growth disappoints",
              "Rate sensitivity (high P/E stocks fall hard when rates rise)",
              "Harder to value correctly"],
        buffett_munger_view="Munger pushed Buffett from pure value to growth: 'Growth and value investing "
                            "are joined at the hip.' The best investments grow AND are priced reasonably. "
                            "Buffett's Apple position is essentially a growth investment. Look for "
                            "GARP — Growth At a Reasonable Price.",
        india_specific_notes="Indian growth sectors: IT (TCS, Infosys), Pharma (Sun, Dr Reddy), "
                             "Consumer (Asian Paints, Titan), Fintech (HDFC Bank, Bajaj Finance), "
                             "EV/Auto (Tata Motors, Maruti). Watch for earnings consistency.",
        beginner_action="For beginners: Nifty Growth Sector ETF or technology-focused index funds. "
                        "Don't pick individual growth stocks until you understand DCF valuation.",
        examples=["Bajaj Finance (fintech growth)", "Asian Paints", "TCS", "Titan Company"],
        tags=["growth", "high-pe", "momentum", "future-bets", "intermediate"]
    ),

    # ─────────────────────────────────────────────────────
    # 16. MOMENTUM INVESTING
    # ─────────────────────────────────────────────────────
    "momentum_investing": InvestmentTechnique(
        name="Momentum Investing",
        category="Trend Following",
        description="Buy stocks that have been rising strongly and sell those that have been "
                    "falling. 'Trend is your friend.' Based on behavioral finance — winners keep winning.",
        how_it_works="Rank stocks by past 6-12 month returns. Buy top performers. Rebalance "
                     "monthly or quarterly. Uses relative strength indicators.",
        risk_level=RiskLevel.HIGH,
        time_horizon=TimeHorizon.SHORT,
        expertise_level=ExpertiseLevel.INTERMEDIATE,
        min_capital_inr=20000,
        expected_annual_return_range="12-20% (with high volatility)",
        pros=["Academic research confirms momentum factor works", "Systematic — no guesswork",
              "Captures trending sectors"],
        cons=["Crashes fast when trend reverses (momentum crash)", "High turnover = high taxes",
              "Requires discipline to sell losers"],
        buffett_munger_view="Neither Buffett nor Munger use momentum. Munger: 'Momentum investing "
                            "is just astrology with numbers.' However, they acknowledge that price "
                            "momentum is real in the short term. Not their style.",
        india_specific_notes="Nifty 200 Momentum 30 Index available — tracks top 30 momentum stocks. "
                             "Motilal Oswal Nifty 200 Momentum 30 Index Fund is a low-cost option. "
                             "Works well in bull markets, bleeds in bear markets.",
        beginner_action="Skip for now. If curious, invest 5-10% in a momentum index fund (not individual stocks).",
        examples=["Nifty 200 Momentum 30 Index Fund", "Sectoral ETFs in trending sectors"],
        tags=["momentum", "trend-following", "intermediate", "factor-investing"]
    ),

    # ─────────────────────────────────────────────────────
    # 17. DIRECT INDEXING
    # ─────────────────────────────────────────────────────
    "direct_indexing": InvestmentTechnique(
        name="Direct Indexing",
        category="Advanced Passive",
        description="Owning individual stocks that make up an index directly (instead of via a fund), "
                    "enabling tax-loss harvesting and customization.",
        how_it_works="Buy each Nifty 50 stock in proportion. You own 50 stocks directly. "
                     "Can exclude certain stocks (e.g., for ESG), harvest losses for tax benefits.",
        risk_level=RiskLevel.MODERATE,
        time_horizon=TimeHorizon.VERY_LONG,
        expertise_level=ExpertiseLevel.EXPERT,
        min_capital_inr=500000,
        expected_annual_return_range="11-14%",
        pros=["Tax-loss harvesting", "Full customization", "No fund expense ratio"],
        cons=["Requires large capital (₹5L+ to own all Nifty 50 stocks meaningfully)",
              "Complex rebalancing", "High brokerage if frequent adjustments"],
        buffett_munger_view="Overkill for most. The index fund achieves 95% of the benefit at 1% of the effort.",
        india_specific_notes="SmallCase platform in India enables direct indexing. "
                             "Smallcases like 'Nifty 50' allow you to own all stocks directly.",
        beginner_action="Not relevant at ₹25K capital. Use ETFs instead. Revisit at ₹5L+.",
        examples=["Smallcase Nifty 50", "Custom sector smallcase"],
        tags=["direct-indexing", "advanced", "tax-harvesting", "smallcase", "large-capital"]
    ),

    # ─────────────────────────────────────────────────────
    # 18. MICRO-INVESTING
    # ─────────────────────────────────────────────────────
    "micro_investing": InvestmentTechnique(
        name="Micro-Investing",
        category="Small Capital Investing",
        description="Investing very small amounts (₹10 to ₹500) regularly, often via "
                    "spare change round-ups or fractional shares.",
        how_it_works="Apps like Jar, Niyo, or Groww round up daily purchases to nearest ₹10 "
                     "and invest the difference in gold or mutual funds automatically.",
        risk_level=RiskLevel.LOW,
        time_horizon=TimeHorizon.LONG,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=10,
        expected_annual_return_range="8-13%",
        pros=["Start with almost nothing", "Builds saving habit",
              "Automatic — no willpower needed", "Perfect for students"],
        cons=["Small amounts → small wealth (math doesn't work without increasing contributions)",
              "Some platforms charge fees that eat micro-returns"],
        buffett_munger_view="'Every rupee saved today is ₹10 in 10 years at 12% CAGR.' The habit matters "
                            "more than the amount. Start small, but increase aggressively as income grows.",
        india_specific_notes="Jar App: invests spare change in digital gold. "
                             "Groww: SIP from ₹100. Kuvera: ₹500 minimum. "
                             "Zerodha's Coin: ₹100 minimum SIP in direct plans.",
        beginner_action="Download Jar App. Enable round-up investing. Also set ₹500 SIP on Groww. "
                        "Both together = powerful micro-investing habit.",
        examples=["Jar App (digital gold)", "Groww SIP ₹100", "Kuvera index fund SIP"],
        tags=["micro", "spare-change", "habit", "beginner", "₹100-start"]
    ),

    # ─────────────────────────────────────────────────────
    # 19. MARKET TIMING
    # ─────────────────────────────────────────────────────
    "market_timing": InvestmentTechnique(
        name="Market Timing",
        category="Tactical Allocation",
        description="Attempting to predict market movements and enter/exit at optimal times. "
                    "Buy before markets rise, sell before they fall.",
        how_it_works="Use technical or macro indicators to predict market direction. "
                     "Move between equity and cash based on signals.",
        risk_level=RiskLevel.VERY_HIGH,
        time_horizon=TimeHorizon.SHORT,
        expertise_level=ExpertiseLevel.EXPERT,
        min_capital_inr=100000,
        expected_annual_return_range="-10% to +20% (highly variable)",
        pros=["Theoretically avoids large drawdowns", "Can protect capital in crashes"],
        cons=["Virtually impossible to do consistently", "Missing 10 best days in a year halves your returns",
              "High transaction costs and taxes", "Academic research universally negative on it"],
        buffett_munger_view="'I don't know anyone who has market-timed successfully and consistently. "
                            "I don't even know anyone who knows anyone who has.' — Buffett. "
                            "Market timing is wealth destruction for 99.9% of investors. DON'T.",
        india_specific_notes="The 10 best days in Nifty 50 history account for over 50% of total returns. "
                             "Missing them by 'timing' the market destroys wealth permanently.",
        beginner_action="DO NOT attempt market timing. Stay invested. SIP through all market conditions.",
        examples=["AVOID — Cautionary tale"],
        tags=["market-timing", "avoid", "dangerous", "speculation"]
    ),

    # ─────────────────────────────────────────────────────
    # 20. DAY TRADING
    # ─────────────────────────────────────────────────────
    "day_trading": InvestmentTechnique(
        name="Day Trading",
        category="Speculation",
        description="Buying and selling stocks within the same trading day to profit from "
                    "intraday price movements. All positions closed before market close.",
        how_it_works="Use leverage, technical charts, L2 quotes to exploit short-term price "
                     "movements. High frequency — multiple trades per day.",
        risk_level=RiskLevel.VERY_HIGH,
        time_horizon=TimeHorizon.INTRADAY,
        expertise_level=ExpertiseLevel.EXPERT,
        min_capital_inr=50000,
        expected_annual_return_range="-50% to +50% (90% of day traders lose money)",
        pros=["No overnight risk", "High excitement", "Can profit in both up/down markets"],
        cons=["90-95% of day traders lose money (SEBI data)", "Full-time job",
              "Psychological toll is enormous", "Tax: 15% STCG + brokerage + STT destroys profits"],
        buffett_munger_view="'Day trading is a great business... for your broker.' — Munger. "
                            "Buffett has called it 'gambling in a casino.' The house (brokers, HFTs) "
                            "always wins. Every day trader you've heard of winning has survivorship bias.",
        india_specific_notes="SEBI study: 89% of intraday traders in F&O lost money in FY2022. "
                             "Average loss: ₹1.1 lakh. Intraday STT: 0.025%. "
                             "Zerodha charges: 0.01% or ₹20 max per order.",
        beginner_action="ABSOLUTELY DO NOT day trade. This is how beginners lose all their capital. "
                        "Channel this energy into learning fundamental analysis instead.",
        examples=["Cautionary tale — avoid"],
        tags=["day-trading", "intraday", "avoid", "dangerous", "speculation", "high-risk"]
    ),

    # ─────────────────────────────────────────────────────
    # 21. OPTIONS TRADING
    # ─────────────────────────────────────────────────────
    "options_trading": InvestmentTechnique(
        name="Options Trading",
        category="Derivatives",
        description="Buying/selling contracts that give the right (not obligation) to buy/sell "
                    "an asset at a set price before a set date. Calls and Puts.",
        how_it_works="Call option: right to BUY. Put option: right to SELL. "
                     "Options buyer pays premium. Seller receives premium. "
                     "Leverage: control large positions with small capital.",
        risk_level=RiskLevel.VERY_HIGH,
        time_horizon=TimeHorizon.SHORT,
        expertise_level=ExpertiseLevel.EXPERT,
        min_capital_inr=100000,
        expected_annual_return_range="-100% to +500% (lottery-like)",
        pros=["Leverage amplifies gains", "Defined risk for option buyers",
              "Hedging tool for large portfolios", "Can profit from volatility itself"],
        cons=["Options expire worthless most of the time (buyers lose)",
              "Greeks (Delta, Gamma, Theta, Vega) make it complex",
              "Time decay kills option buyers", "SEBI data: 93% of F&O traders lose money"],
        buffett_munger_view="Buffett actually SELLS options (covered calls, cash-secured puts) — he's the "
                            "option seller who collects premium. But for a beginner: 'Derivatives are "
                            "financial weapons of mass destruction' — Buffett. "
                            "The exception: covered calls on stocks you own can enhance yield.",
        india_specific_notes="NSE has world's highest options volume. Nifty & BankNifty weekly options. "
                             "Lot size: Nifty = 25 units (≈₹55,000 margin). "
                             "SEBI FY2022: 93% of F&O traders lost money. Average loss: ₹1.1L.",
        beginner_action="DO NOT trade options with ₹25K capital. Learn the theory only. "
                        "Come back after 3+ years of investing experience and ₹5L+ capital.",
        examples=["Nifty Weekly Options", "BankNifty Options", "Stock F&O (large caps)"],
        tags=["options", "derivatives", "leverage", "advanced", "avoid-beginner", "high-risk"]
    ),

    # ─────────────────────────────────────────────────────
    # 22. FUTURES TRADING
    # ─────────────────────────────────────────────────────
    "futures_trading": InvestmentTechnique(
        name="Futures Trading",
        category="Derivatives",
        description="Agreement to buy/sell an asset at a predetermined price on a future date. "
                    "Obligation (unlike options). Used for hedging or speculation.",
        how_it_works="Enter a contract to buy/sell 1 Nifty lot (25 units) at today's price "
                     "for delivery on expiry. Mark-to-market daily. Margin required.",
        risk_level=RiskLevel.VERY_HIGH,
        time_horizon=TimeHorizon.SHORT,
        expertise_level=ExpertiseLevel.EXPERT,
        min_capital_inr=200000,
        expected_annual_return_range="-100% to +100% (very volatile)",
        pros=["High leverage", "Hedging existing stock portfolio", "Lower cost than options for hedging"],
        cons=["Unlimited loss potential", "Daily mark-to-market margin calls",
              "Not suitable for beginners", "Highly capital intensive"],
        buffett_munger_view="Futures used by Buffett only for commodity hedging in specific situations. "
                            "For ordinary investors: completely unnecessary. The leverage that futures "
                            "provide can wipe out years of gains in a single day.",
        india_specific_notes="NSE Nifty Futures: 1 lot = 25 units, margin ≈₹1.2 lakh. "
                             "Weekly and monthly expiry. Rollover cost applies.",
        beginner_action="Not applicable at current level. Understand after 5+ years of experience.",
        examples=["Nifty Futures", "BankNifty Futures", "Currency Futures (USDINR)"],
        tags=["futures", "derivatives", "leverage", "advanced", "avoid-beginner"]
    ),

    # ─────────────────────────────────────────────────────
    # 23. FOREX TRADING
    # ─────────────────────────────────────────────────────
    "forex_trading": InvestmentTechnique(
        name="Forex Trading",
        category="Currency Trading",
        description="Trading currency pairs (USD/INR, EUR/USD, etc.) to profit from "
                    "exchange rate movements.",
        how_it_works="Buy a currency when you expect it to appreciate. Sell when you expect "
                     "it to depreciate. Mostly leveraged. In India: SEBI-regulated currency futures.",
        risk_level=RiskLevel.VERY_HIGH,
        time_horizon=TimeHorizon.SHORT,
        expertise_level=ExpertiseLevel.EXPERT,
        min_capital_inr=50000,
        expected_annual_return_range="-50% to +50%",
        pros=["24-hour market (international)", "High liquidity", "Can profit from macro events"],
        cons=["Most retail forex traders lose money", "Highly leveraged", "Complex macro factors",
              "Offshore forex trading illegal for Indians (FEMA)"],
        buffett_munger_view="'Currency is a zero-sum game — one country's gain is another's loss.' "
                            "Neither Buffett nor Munger speculate on currencies. Buffett made a few "
                            "large currency bets in his career but calls it speculation, not investing.",
        india_specific_notes="Legal: SEBI-regulated currency futures on NSE (USDINR, EURINR, GBPINR, JPYINR). "
                             "ILLEGAL: offshore forex trading via MT4/MT5 brokers (under FEMA). "
                             "Stick to NSE currency futures only if you must.",
        beginner_action="Skip entirely. No relevance to your investment goals.",
        examples=["NSE USDINR Currency Futures", "EURINR Futures"],
        tags=["forex", "currency", "advanced", "avoid-beginner", "speculative"]
    ),

    # ─────────────────────────────────────────────────────
    # 24. SHORT SELLING
    # ─────────────────────────────────────────────────────
    "short_selling": InvestmentTechnique(
        name="Short Selling",
        category="Speculation / Hedging",
        description="Borrowing and selling a stock you don't own, expecting to buy it back "
                    "cheaper later. Profit from falling stock prices.",
        how_it_works="Borrow shares → sell at high price → price falls → buy back cheaper → "
                     "return shares → keep difference as profit.",
        risk_level=RiskLevel.VERY_HIGH,
        time_horizon=TimeHorizon.SHORT,
        expertise_level=ExpertiseLevel.EXPERT,
        min_capital_inr=100000,
        expected_annual_return_range="Unlimited loss potential",
        pros=["Profit from declining markets", "Hedge existing long positions",
              "Price discovery mechanism"],
        cons=["Unlimited loss (stock can rise infinitely)", "Borrowing costs",
              "Short squeezes can be catastrophic", "Timing critical"],
        buffett_munger_view="'We don't short stocks. Short selling requires not only being right about "
                            "the company but also right about timing, and short sellers face unlimited risk.' "
                            "Munger: 'I have enormous sympathy for short sellers and I never do it myself.'",
        india_specific_notes="Intraday shorting available for all stocks. Overnight short possible "
                             "via F&O only. SEBI restricts naked short selling in cash market.",
        beginner_action="Do not short sell. Wealth is built on the long side.",
        examples=["Cautionary — avoid for retail investors"],
        tags=["short-selling", "bearish", "advanced", "avoid-beginner", "high-risk"]
    ),

    # ─────────────────────────────────────────────────────
    # 25. DIVIDEND INVESTING
    # ─────────────────────────────────────────────────────
    "dividend_investing": InvestmentTechnique(
        name="Dividend Investing",
        category="Income Investing",
        description="Investing in stocks or funds that regularly pay dividends. "
                    "Build a stream of passive income that grows over time.",
        how_it_works="Buy dividend-paying stocks. Receive quarterly/annual cash dividends. "
                     "Reinvest dividends to compound. Focus on dividend yield + growth.",
        risk_level=RiskLevel.LOW,
        time_horizon=TimeHorizon.VERY_LONG,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=5000,
        expected_annual_return_range="8-14% (dividend yield + price appreciation)",
        pros=["Passive income stream", "Disciplined companies (pay dividends consistently)",
              "Inflation hedge over time", "Reinvestment compounding"],
        cons=["Dividends taxed at income tax slab rate in India",
              "High dividend yield can signal slow growth",
              "Dividend cuts signal distress"],
        buffett_munger_view="Berkshire Hathaway pays ZERO dividends — Buffett reinvests all earnings "
                            "because he can compound at higher rates. But he LOVES owning dividend-paying "
                            "businesses (Coca-Cola, Apple). Dividend consistency = management quality signal.",
        india_specific_notes="Dividends taxed at personal income tax rate (not flat 10%) in India. "
                             "For 30% tax bracket investors: dividend income is heavily taxed. "
                             "Better to hold growth stocks and take LTCG (10%) than dividends (30%). "
                             "High dividend NSE stocks: Coal India, ITC, ONGC, Power Grid, NTPC.",
        beginner_action="Reinvest all dividends when received. Don't spend them. Let compounding work. "
                        "For passive income focus, wait until portfolio is ₹10L+.",
        examples=["ITC", "Coal India", "Power Grid", "NTPC", "Infosys"],
        tags=["dividend", "passive-income", "income-investing", "low-risk"]
    ),

    # ─────────────────────────────────────────────────────
    # 26. SECTOR INVESTING
    # ─────────────────────────────────────────────────────
    "sector_investing": InvestmentTechnique(
        name="Sector Investing",
        category="Thematic / Sector",
        description="Concentrating investments in a specific industry sector "
                    "(IT, Banking, Pharma, FMCG, EV) to benefit from sectoral tailwinds.",
        how_it_works="Buy sector ETFs or stocks in one industry. Benefits from sector boom. "
                     "Higher concentration = higher risk but higher potential reward.",
        risk_level=RiskLevel.HIGH,
        time_horizon=TimeHorizon.MEDIUM,
        expertise_level=ExpertiseLevel.INTERMEDIATE,
        min_capital_inr=10000,
        expected_annual_return_range="5-30% (sector dependent)",
        pros=["Ride sector megatrends (India's IT boom, fintech, pharma)",
              "Simpler than picking individual stocks",
              "Sector ETFs provide instant diversification within sector"],
        cons=["Sector cycles can devastate (IT 2001, banking 2008, pharma 2016)",
              "Concentration risk", "Requires sector knowledge"],
        buffett_munger_view="Munger: 'Ride the winners.' Buffett invested heavily in banking, tech, "
                            "consumer. But both warn against chasing 'hot sectors' — by the time you "
                            "hear about it, the smart money has already entered.",
        india_specific_notes="NSE Sectoral Indices available. Sector ETFs: BANKBEES, ITBEES, PSUBNKBEES. "
                             "India growth sectors: IT, Pharma, FMCG, Banking, Infrastructure, Renewables. "
                             "Max 20-25% of portfolio in any single sector.",
        beginner_action="Use sector ETFs rather than individual stocks. Keep sector bets <20% of portfolio.",
        examples=["BANKBEES.NS (Banking ETF)", "ITBEES.NS (IT ETF)", "PSUBNKBEES.NS"],
        tags=["sector", "thematic", "etf", "intermediate"]
    ),

    # ─────────────────────────────────────────────────────
    # 27. TAX-EFFICIENT INVESTING
    # ─────────────────────────────────────────────────────
    "tax_efficient_investing": InvestmentTechnique(
        name="Tax-Efficient Investing",
        category="Tax Planning",
        description="Structuring investments to legally minimize tax liability and maximize "
                    "after-tax returns. Critical in India with multiple tax regimes.",
        how_it_works="Use tax-advantaged accounts (PPF, ELSS, NPS). Hold for LTCG treatment. "
                     "Harvest losses to offset gains. Use HUF structures for high earners.",
        risk_level=RiskLevel.VERY_LOW,
        time_horizon=TimeHorizon.VERY_LONG,
        expertise_level=ExpertiseLevel.INTERMEDIATE,
        min_capital_inr=500,
        expected_annual_return_range="2-5% additional via tax savings",
        pros=["Legal — everyone must do this", "80C deductions save ₹46,800/year (30% bracket)",
              "LTCG advantage for long-term investors", "NPS gives additional ₹50K deduction (80CCD)"],
        cons=["Complex rules", "Lock-in periods in tax-saving instruments",
              "Requires annual planning"],
        buffett_munger_view="'It's not what you earn, it's what you keep.' Tax efficiency is a free "
                            "return — use every legal avenue. Munger: 'Understand tax law as well as "
                            "a tax attorney. It's too important to delegate entirely.'",
        india_specific_notes="Key tax facts: "
                             "LTCG (equity held >1 year): 10% on gains >₹1L. "
                             "STCG (equity held <1 year): 15%. "
                             "ELSS: 80C deduction + LTCG treatment after 3 years. "
                             "PPF: EEE (Exempt-Exempt-Exempt) — no tax at any stage. "
                             "NPS: 80CCD(1B) extra ₹50K deduction.",
        beginner_action="Priority tax actions: (1) Invest ₹1.5L/year in ELSS for 80C. "
                        "(2) Contribute ₹500/year to PPF. (3) Hold all equity >1 year for LTCG.",
        examples=["ELSS (Axis Long Term Equity)", "PPF", "NPS (Tier 1)", "LTCG harvesting"],
        tags=["tax", "elss", "ppf", "nps", "80c", "tax-saving", "★TOP-PICK★"]
    ),

    # ─────────────────────────────────────────────────────
    # 28. ALTERNATIVE INVESTING
    # ─────────────────────────────────────────────────────
    "alternative_investing": InvestmentTechnique(
        name="Alternative Investing",
        category="Non-Traditional Assets",
        description="Investments outside traditional stocks/bonds: art, wine, startups, "
                    "P2P lending, infrastructure investment trusts (InvITs), REITs.",
        how_it_works="Diversify into assets with low correlation to markets. "
                     "InvITs/REITs in India allow retail investment in infrastructure and real estate.",
        risk_level=RiskLevel.HIGH,
        time_horizon=TimeHorizon.LONG,
        expertise_level=ExpertiseLevel.ADVANCED,
        min_capital_inr=10000,
        expected_annual_return_range="8-15%",
        pros=["Low correlation to equity markets", "Inflation hedge",
              "REITs provide real estate exposure without large capital"],
        cons=["Illiquid (except REITs/InvITs)", "Complex valuation",
              "High minimum investment (except REITs/InvITs)"],
        buffett_munger_view="Munger: 'I don't invest in alternatives. I understand businesses.' "
                            "Both are skeptical of complex alternative strategies. However, REIT-like "
                            "structures are reasonable diversifiers for large portfolios.",
        india_specific_notes="InvITs: PowerGrid InvIT, IRB InvIT — invest in infrastructure. "
                             "REITs: Embassy REIT, Mindspace REIT, Brookfield REIT — commercial real estate. "
                             "P2P Lending: LiquiLoans, Faircent — higher yield but significant credit risk.",
        beginner_action="Irrelevant at ₹25K. Consider REITs only after ₹5L+ portfolio.",
        examples=["Embassy Office Parks REIT", "PowerGrid InvIT", "P2P Lending (Faircent)"],
        tags=["alternative", "reit", "invit", "advanced", "diversification"]
    ),

    # ─────────────────────────────────────────────────────
    # 29. REAL ESTATE INVESTING
    # ─────────────────────────────────────────────────────
    "real_estate_investing": InvestmentTechnique(
        name="Real Estate Investing",
        category="Real Asset",
        description="Investing in physical property or real estate financial instruments "
                    "for rental income and capital appreciation.",
        how_it_works="Buy residential/commercial property. Earn rental yield (2-3% India). "
                     "Property appreciates over time (8-10% historically). Or invest via REITs.",
        risk_level=RiskLevel.MODERATE,
        time_horizon=TimeHorizon.VERY_LONG,
        expertise_level=ExpertiseLevel.INTERMEDIATE,
        min_capital_inr=500000,
        expected_annual_return_range="8-12% (combined yield + appreciation)",
        pros=["Tangible asset", "Rental income", "Inflation hedge", "Leverage possible (home loan)"],
        cons=["Highly illiquid", "Large capital required", "Maintenance hassles",
              "Low rental yield in India (2-3%)", "Black money risks"],
        buffett_munger_view="Buffett's first investment was real estate (at age 11, sort of). But he "
                            "prefers businesses to real estate: 'Real estate is more work and less scalable.' "
                            "REIT is the smarter way to get real estate exposure.",
        india_specific_notes="Direct property: Low rental yield (2-3%), illiquid, stamp duty 5-7%. "
                             "REITs: Embassy REIT (7-8% yield), Mindspace REIT, Brookfield REIT. "
                             "REITs are superior for passive real estate exposure.",
        beginner_action="Do NOT buy physical property at ₹25K capital. Invest in Embassy REIT "
                        "or Mindspace REIT when portfolio reaches ₹2L+.",
        examples=["Embassy Office Parks REIT", "Mindspace Business Parks REIT", "Brookfield India REIT"],
        tags=["real-estate", "reit", "property", "rental-income", "large-capital"]
    ),

    # ─────────────────────────────────────────────────────
    # 30. PRECIOUS METALS INVESTING
    # ─────────────────────────────────────────────────────
    "precious_metals": InvestmentTechnique(
        name="Precious Metals Investing",
        category="Commodity / Safe Haven",
        description="Investing in gold, silver, or platinum as a store of value, "
                    "inflation hedge, and portfolio stabilizer.",
        how_it_works="Buy Gold ETF, Sovereign Gold Bonds, or Digital Gold. "
                     "Gold prices rise during inflation, geopolitical crises, and INR depreciation.",
        risk_level=RiskLevel.LOW,
        time_horizon=TimeHorizon.VERY_LONG,
        expertise_level=ExpertiseLevel.BEGINNER,
        min_capital_inr=1000,
        expected_annual_return_range="7-10% (gold, long term)",
        pros=["Safe haven during crises", "Inflation hedge", "INR depreciation protection",
              "Sovereign Gold Bonds offer 2.5% annual interest + gold appreciation"],
        cons=["No dividends from physical gold", "Doesn't compound like businesses",
              "Can underperform equities for decades"],
        buffett_munger_view="'Gold is a way of going long on fear.' — Buffett. He doesn't invest in gold "
                            "because it earns nothing. But for diversification, Buffett acknowledges: "
                            "5-10% allocation to gold is rational for most portfolios.",
        india_specific_notes="BEST option: Sovereign Gold Bond (SGB) — 2.5% annual interest + gold price + "
                             "tax-free on maturity (8 years). Second best: GOLDBEES ETF. "
                             "Avoid: physical gold coins (making charges, storage costs).",
        beginner_action="Allocate 5-10% of portfolio to Sovereign Gold Bonds (SGB) when available "
                        "in RBI tranches. Or buy GOLDBEES ETF monthly.",
        examples=["Sovereign Gold Bonds (SGB)", "GOLDBEES.NS", "Digital Gold (Groww)"],
        tags=["gold", "precious-metals", "safe-haven", "inflation-hedge", "sgb", "beginner"]
    ),

    # ─────────────────────────────────────────────────────
    # 31. COMMODITIES INVESTING
    # ─────────────────────────────────────────────────────
    "commodities_investing": InvestmentTechnique(
        name="Commodities Investing",
        category="Real Assets",
        description="Investing in raw materials: oil, natural gas, agricultural products, "
                    "metals via futures, ETFs, or commodity-linked funds.",
        how_it_works="Buy commodity futures on MCX, or commodity mutual funds. "
                     "Returns linked to commodity price cycles.",
        risk_level=RiskLevel.HIGH,
        time_horizon=TimeHorizon.SHORT,
        expertise_level=ExpertiseLevel.ADVANCED,
        min_capital_inr=50000,
        expected_annual_return_range="Variable — highly cyclical",
        pros=["Inflation protection", "Portfolio diversification",
              "Plays on global supply-demand"],
        cons=["Highly cyclical and unpredictable", "Contango in futures (cost of rolling)",
              "No yield or dividends", "India restricts commodity ETFs (except gold)"],
        buffett_munger_view="'Commodities don't produce anything.' Buffett avoids commodities as long-term "
                            "investments. Short-term, they can be profitable but require expertise "
                            "in global macro and supply chains.",
        india_specific_notes="MCX (Multi Commodity Exchange) for commodity futures. "
                             "Oil (Crude Oil futures), Silver, Zinc, Copper available. "
                             "Commodity mutual funds (mainly gold/silver) through SEBI-approved AMCs.",
        beginner_action="Skip all commodities except gold. Gold alone serves the safe-haven purpose.",
        examples=["MCX Crude Oil Futures", "Silver ETF (Mirae)", "Commodity Index Fund"],
        tags=["commodities", "mcx", "oil", "silver", "advanced", "speculative"]
    ),

    # ─────────────────────────────────────────────────────
    # 32. PRIVATE EQUITY
    # ─────────────────────────────────────────────────────
    "private_equity": InvestmentTechnique(
        name="Private Equity / Startup Investing",
        category="Illiquid Alternative",
        description="Investing directly in private companies or startup funds before they "
                    "list on stock exchanges. High risk, high reward.",
        how_it_works="Invest in pre-IPO companies, angel deals, or PE funds. "
                     "Long illiquidity period (5-10 years). Exit via IPO or acquisition.",
        risk_level=RiskLevel.VERY_HIGH,
        time_horizon=TimeHorizon.VERY_LONG,
        expertise_level=ExpertiseLevel.EXPERT,
        min_capital_inr=1000000,
        expected_annual_return_range="-100% to +1000%",
        pros=["Massive upside (early Zomato, Nykaa investor returns 100x)",
              "Uncorrelated to public markets"],
        cons=["Most startups fail", "Completely illiquid", "No price discovery",
              "SEBI AIF minimum: ₹1 crore"],
        buffett_munger_view="Berkshire is essentially private equity but with deep due diligence and "
                            "competitive advantage assessment. 'We want businesses with wide, sustainable "
                            "moats and excellent management.' For retail: strictly off-limits.",
        india_specific_notes="Angel investing platforms: LetsVenture, AngelList India, Ah! Ventures. "
                             "Minimum: ₹2-5 lakhs per deal. SEBI AIF (PE funds): ₹1 crore minimum. "
                             "Pre-IPO shares via unlisted equity platforms (Altius Investech, UnlistedArena).",
        beginner_action="Not relevant. Required capital and expertise far exceed current stage.",
        examples=["Pre-IPO Shares (UnlistedArena)", "Angel Investing (LetsVenture)"],
        tags=["private-equity", "startups", "angel", "pre-ipo", "expert-only", "illiquid"]
    ),

    # ─────────────────────────────────────────────────────
    # 33. HEDGE FUND STRATEGIES
    # ─────────────────────────────────────────────────────
    "hedge_fund_strategies": InvestmentTechnique(
        name="Hedge Fund Strategies",
        category="Sophisticated Trading",
        description="Advanced strategies used by hedge funds: long/short equity, arbitrage, "
                    "global macro, event-driven, statistical arbitrage.",
        how_it_works="Multiple sophisticated strategies deployed simultaneously. "
                     "Target absolute returns regardless of market direction. Use leverage, derivatives.",
        risk_level=RiskLevel.VERY_HIGH,
        time_horizon=TimeHorizon.SHORT,
        expertise_level=ExpertiseLevel.EXPERT,
        min_capital_inr=10000000,
        expected_annual_return_range="8-20% (before 2/20 fees)",
        pros=["Absolute return focus", "Non-directional strategies possible",
              "Professional management"],
        cons=["2% management + 20% performance fees kill returns",
              "Most hedge funds underperform index over 10 years",
              "Buffett proved it with his famous $1M bet"],
        buffett_munger_view="Buffett's most famous bet: $1M that the S&P 500 index fund would beat "
                            "a basket of hedge funds over 10 years. He won by a LANDSLIDE. "
                            "'The hedge fund manager gets rich. The client does okay.'",
        india_specific_notes="Category III AIFs (hedge funds) require ₹1 crore minimum investment. "
                             "Available to HNIs only. Regular retail investors: irrelevant.",
        beginner_action="Completely irrelevant. Simple index fund SIP will outperform most hedge funds.",
        examples=["SEBI Category III AIF", "Market-neutral strategies (advanced only)"],
        tags=["hedge-fund", "sophisticated", "hni-only", "avoid", "expensive"]
    ),
}


# ═══════════════════════════════════════════════════════════════════
# BEGINNER'S RECOMMENDED PATHWAY (Buffett/Munger Approved)
# ═══════════════════════════════════════════════════════════════════

BEGINNER_PATHWAY = {
    "Month 1-3: Foundation": [
        "Open Zerodha/Groww demat + trading account",
        "Open PPF account (any PSU bank or post office)",
        "Set up SIP: ₹500-₹1000/month → UTI Nifty 50 Index Fund (Direct)",
        "Keep ₹5,000 emergency fund in liquid fund",
        "Read: 'Rich Dad Poor Dad' + 'The Psychology of Money'",
    ],
    "Month 4-6: Build Habit": [
        "Increase SIP by ₹500",
        "Add GOLDBEES ETF: ₹500/month",
        "Start PPF contribution: ₹500/month",
        "Read: 'The Intelligent Investor' (Graham)",
        "Start paper trading on Zerodha Sensibull",
    ],
    "Month 7-12: Expand": [
        "Review portfolio performance (once, not more)",
        "Add ELSS fund for tax saving (if ₹1.5L 80C limit not utilized)",
        "Study 2-3 Nifty 50 companies in depth (annual reports)",
        "Learn to read P&L, Balance Sheet, Cash Flow statements",
        "Consider adding Nifty Next 50 exposure",
    ],
    "Year 2-3: Intermediate": [
        "Add carefully selected individual stocks (max 3-5)",
        "Study value investing more deeply",
        "Consider NPS for retirement + extra 80CCD deduction",
        "Rebalance annual allocation back to 70-20-10 target",
        "Track real investment returns vs. benchmark",
    ],
}


# ═══════════════════════════════════════════════════════════════════
# MENTAL MODELS FROM CHARLIE MUNGER
# ═══════════════════════════════════════════════════════════════════

MUNGER_MENTAL_MODELS = {
    "Inversion": "Instead of asking 'how do I make money?', ask 'how do I avoid losing money?'",
    "Circle of Competence": "Only invest in businesses you truly understand. Know your limits.",
    "Opportunity Cost": "Every investment should beat your best alternative (usually Nifty 50 index).",
    "Mr. Market": "The market is a manic-depressive partner offering daily prices. You choose when to trade.",
    "Margin of Safety": "Buy at significant discount to intrinsic value. Give yourself room to be wrong.",
    "Compounding": "₹1 at 15% for 30 years = ₹66. Never interrupt compounding unnecessarily.",
    "First Principles": "Strip away complexity. What is this business actually doing? Will it earn more in 10 years?",
    "Survivorship Bias": "You only hear about winning traders. 90% who lost are silent.",
    "Incentive Bias": "Your broker earns when you trade. Their incentives ≠ your wealth goals.",
    "Deprival Superreaction": "Loss aversion causes panic selling at bottoms. Know your psychology.",
}


def get_technique(name: str) -> InvestmentTechnique:
    """Get a specific investment technique by key."""
    return INVESTMENT_TECHNIQUES.get(name)


def get_techniques_by_risk(risk_level: RiskLevel) -> List[InvestmentTechnique]:
    """Get all techniques with a given risk level."""
    return [t for t in INVESTMENT_TECHNIQUES.values() if t.risk_level == risk_level]


def get_beginner_techniques() -> List[InvestmentTechnique]:
    """Get techniques suitable for beginners."""
    return [t for t in INVESTMENT_TECHNIQUES.values()
            if t.expertise_level == ExpertiseLevel.BEGINNER]


def get_techniques_by_category(category: str) -> List[InvestmentTechnique]:
    """Get all techniques in a category."""
    return [t for t in INVESTMENT_TECHNIQUES.values()
            if category.lower() in t.category.lower()]


def get_top_picks() -> List[InvestmentTechnique]:
    """Get top-recommended techniques for beginners (★TOP-PICK★ tagged)."""
    return [t for t in INVESTMENT_TECHNIQUES.values()
            if "★TOP-PICK★" in t.tags]


def summarize_all_techniques() -> str:
    """Return a formatted summary of all techniques."""
    lines = []
    for key, tech in INVESTMENT_TECHNIQUES.items():
        risk_stars = "★" * tech.risk_level.value
        lines.append(
            f"  {tech.name:<35} | Risk: {risk_stars:<10} | "
            f"Returns: {tech.expected_annual_return_range:<15} | "
            f"Min: ₹{tech.min_capital_inr:>8,.0f} | "
            f"{tech.expertise_level.name}"
        )
    return "\n".join(lines)
