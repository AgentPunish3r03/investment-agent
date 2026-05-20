"""
Advanced Portfolio Optimizer
==============================
Sharpe ratio, VaR, correlation analysis, efficient frontier,
portfolio statistics, and risk-adjusted return metrics.

"Diversification is protection against ignorance." — Warren Buffett
"The big money is not in the buying or selling, but in the waiting." — Charlie Munger
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

from config import CURRENCY_SYMBOL, RISK_CONFIG


class PortfolioOptimizer:
    """
    Advanced portfolio analytics and optimization.
    Calculates risk-adjusted metrics and suggests optimal allocations.
    """

    TRADING_DAYS = 252
    RISK_FREE_RATE = 0.065  # 6.5% (Indian govt bond rate)

    def __init__(self, market_research=None):
        self.research = market_research

    # ─────────────────────────────────────────────────────
    # PORTFOLIO STATISTICS
    # ─────────────────────────────────────────────────────

    def calculate_portfolio_stats(self, holdings: Dict[str, float],
                                   period: str = "1y") -> Dict:
        """
        Calculate comprehensive portfolio statistics.
        holdings: {symbol: current_value}
        """
        if not holdings or not self.research:
            return {"error": "No holdings or research module not available"}

        total_value = sum(holdings.values())
        if total_value <= 0:
            return {"error": "Portfolio value is zero"}

        weights = {s: v / total_value for s, v in holdings.items()}

        # Fetch returns data
        returns_data = {}
        for symbol in holdings.keys():
            df = self.research.get_stock_data(symbol, period)
            if df is not None and len(df) > 20:
                returns_data[symbol] = df['Close'].pct_change().dropna()

        if len(returns_data) < 1:
            return {"error": "Could not fetch price data"}

        # Align dates
        returns_df = pd.DataFrame(returns_data).dropna()
        if returns_df.empty:
            return {"error": "Insufficient overlapping data"}

        # Portfolio daily returns (weighted)
        weight_array = np.array([weights.get(s, 0) for s in returns_df.columns])
        portfolio_returns = returns_df.values @ weight_array

        # Individual stock stats
        stock_stats = {}
        for symbol in returns_df.columns:
            r = returns_df[symbol]
            annual_return = (1 + r.mean()) ** self.TRADING_DAYS - 1
            annual_vol = r.std() * np.sqrt(self.TRADING_DAYS)
            sharpe = (annual_return - self.RISK_FREE_RATE) / annual_vol if annual_vol > 0 else 0

            stock_stats[symbol.replace('.NS', '')] = {
                "annual_return": round(annual_return * 100, 2),
                "annual_volatility": round(annual_vol * 100, 2),
                "sharpe_ratio": round(sharpe, 3),
                "weight": round(weights.get(symbol, 0) * 100, 1),
                "max_drawdown": round(self._max_drawdown(r) * 100, 2),
            }

        # Portfolio-level stats
        port_annual_return = (1 + np.mean(portfolio_returns)) ** self.TRADING_DAYS - 1
        port_annual_vol = np.std(portfolio_returns) * np.sqrt(self.TRADING_DAYS)
        port_sharpe = (port_annual_return - self.RISK_FREE_RATE) / port_annual_vol \
            if port_annual_vol > 0 else 0

        # Value at Risk (VaR)
        var_95 = self._calculate_var(portfolio_returns, 0.05, total_value)
        var_99 = self._calculate_var(portfolio_returns, 0.01, total_value)

        # Sortino ratio (downside risk only)
        downside_returns = portfolio_returns[portfolio_returns < 0]
        downside_vol = np.std(downside_returns) * np.sqrt(self.TRADING_DAYS) \
            if len(downside_returns) > 0 else port_annual_vol
        sortino = (port_annual_return - self.RISK_FREE_RATE) / downside_vol \
            if downside_vol > 0 else 0

        # Correlation matrix
        corr_matrix = returns_df.corr()

        # Max drawdown
        cum_returns = (1 + pd.Series(portfolio_returns)).cumprod()
        max_dd = self._max_drawdown_series(cum_returns)

        # Calmar ratio
        calmar = port_annual_return / abs(max_dd) if max_dd != 0 else 0

        return {
            "total_value": round(total_value, 2),
            "num_holdings": len(holdings),
            "portfolio_return_annual": round(port_annual_return * 100, 2),
            "portfolio_volatility_annual": round(port_annual_vol * 100, 2),
            "sharpe_ratio": round(port_sharpe, 3),
            "sortino_ratio": round(sortino, 3),
            "calmar_ratio": round(calmar, 3),
            "max_drawdown_pct": round(max_dd * 100, 2),
            "var_95_daily": round(var_95, 2),
            "var_99_daily": round(var_99, 2),
            "var_95_pct": round((var_95 / total_value) * 100, 2),
            "stock_stats": stock_stats,
            "correlation_matrix": corr_matrix.round(3).to_dict(),
            "diversification_score": round(self._diversification_score(corr_matrix) * 100, 1),
            "risk_free_rate": self.RISK_FREE_RATE * 100,
        }

    def _max_drawdown(self, returns: pd.Series) -> float:
        """Calculate maximum drawdown from returns series."""
        cum = (1 + returns).cumprod()
        return self._max_drawdown_series(cum)

    def _max_drawdown_series(self, cum_returns) -> float:
        """Calculate max drawdown from cumulative returns."""
        peak = cum_returns.expanding().max()
        drawdown = (cum_returns - peak) / peak
        return drawdown.min() if len(drawdown) > 0 else 0

    def _calculate_var(self, returns, confidence_level: float,
                       portfolio_value: float) -> float:
        """
        Value at Risk (Historical method).
        Returns the maximum expected loss at given confidence level.
        """
        if len(returns) == 0:
            return 0
        var_return = np.percentile(returns, confidence_level * 100)
        return abs(var_return * portfolio_value)

    def _diversification_score(self, corr_matrix: pd.DataFrame) -> float:
        """
        Calculate diversification score (0-1).
        Lower average correlation = better diversification.
        """
        if corr_matrix.empty or len(corr_matrix) < 2:
            return 0

        mask = np.triu(np.ones_like(corr_matrix, dtype=bool), k=1)
        upper_corr = corr_matrix.where(mask)
        avg_corr = upper_corr.stack().mean()

        return max(0, 1 - abs(avg_corr))

    # ─────────────────────────────────────────────────────
    # OPTIMAL ALLOCATION (Simple Mean-Variance)
    # ─────────────────────────────────────────────────────

    def suggest_optimal_allocation(self, symbols: List[str],
                                     period: str = "2y",
                                     num_portfolios: int = 5000) -> Dict:
        """
        Monte Carlo simulation to find optimal portfolio allocation.
        Finds the portfolio with maximum Sharpe ratio.
        """
        if not self.research:
            return {"error": "Research module not available"}

        # Fetch returns
        returns_data = {}
        for symbol in symbols:
            df = self.research.get_stock_data(symbol, period)
            if df is not None and len(df) > 50:
                returns_data[symbol] = df['Close'].pct_change().dropna()

        if len(returns_data) < 2:
            return {"error": "Need at least 2 stocks with sufficient data"}

        returns_df = pd.DataFrame(returns_data).dropna()
        mean_returns = returns_df.mean() * self.TRADING_DAYS
        cov_matrix = returns_df.cov() * self.TRADING_DAYS

        n_assets = len(returns_df.columns)
        results = np.zeros((3, num_portfolios))
        all_weights = np.zeros((num_portfolios, n_assets))

        for i in range(num_portfolios):
            weights = np.random.dirichlet(np.ones(n_assets))
            all_weights[i] = weights

            port_return = np.dot(weights, mean_returns)
            port_vol = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))
            sharpe = (port_return - self.RISK_FREE_RATE) / port_vol if port_vol > 0 else 0

            results[0, i] = port_return * 100
            results[1, i] = port_vol * 100
            results[2, i] = sharpe

        # Find max Sharpe portfolio
        max_sharpe_idx = results[2].argmax()
        optimal_weights = all_weights[max_sharpe_idx]

        # Find min volatility portfolio
        min_vol_idx = results[1].argmin()
        min_vol_weights = all_weights[min_vol_idx]

        symbols_clean = [s.replace('.NS', '') for s in returns_df.columns]

        optimal_allocation = {
            symbols_clean[i]: round(optimal_weights[i] * 100, 1)
            for i in range(n_assets)
        }

        min_vol_allocation = {
            symbols_clean[i]: round(min_vol_weights[i] * 100, 1)
            for i in range(n_assets)
        }

        return {
            "optimal_portfolio": {
                "allocation": optimal_allocation,
                "expected_return": round(results[0, max_sharpe_idx], 2),
                "volatility": round(results[1, max_sharpe_idx], 2),
                "sharpe_ratio": round(results[2, max_sharpe_idx], 3),
            },
            "min_risk_portfolio": {
                "allocation": min_vol_allocation,
                "expected_return": round(results[0, min_vol_idx], 2),
                "volatility": round(results[1, min_vol_idx], 2),
                "sharpe_ratio": round(results[2, min_vol_idx], 3),
            },
            "equal_weight_portfolio": {
                "allocation": {s: round(100/n_assets, 1) for s in symbols_clean},
                "expected_return": round(np.mean(mean_returns) * 100, 2),
            },
            "simulations_run": num_portfolios,
            "stocks_analyzed": symbols_clean,
            "note": "Optimal = max Sharpe ratio. Min Risk = lowest volatility. "
                    "For beginners, equal-weight or min-risk is safest.",
        }

    # ─────────────────────────────────────────────────────
    # RISK DECOMPOSITION
    # ─────────────────────────────────────────────────────

    def risk_contribution(self, holdings: Dict[str, float],
                           period: str = "1y") -> Dict:
        """
        Calculate each holding's contribution to total portfolio risk.
        Helps identify which stocks are adding the most risk.
        """
        if not self.research or len(holdings) < 2:
            return {"error": "Need research module and 2+ holdings"}

        total_value = sum(holdings.values())
        weights = np.array([v / total_value for v in holdings.values()])

        returns_data = {}
        for symbol in holdings.keys():
            df = self.research.get_stock_data(symbol, period)
            if df is not None and len(df) > 20:
                returns_data[symbol] = df['Close'].pct_change().dropna()

        returns_df = pd.DataFrame(returns_data).dropna()
        if returns_df.empty:
            return {"error": "Insufficient data"}

        cov_matrix = returns_df.cov() * self.TRADING_DAYS

        port_vol = np.sqrt(weights @ cov_matrix.values @ weights)

        # Marginal risk contribution
        marginal = (cov_matrix.values @ weights) / port_vol
        risk_contributions = weights * marginal
        risk_pcts = risk_contributions / risk_contributions.sum() * 100

        result = {}
        for i, symbol in enumerate(holdings.keys()):
            result[symbol.replace('.NS', '')] = {
                "weight_pct": round(weights[i] * 100, 1),
                "risk_contribution_pct": round(risk_pcts[i], 1),
                "is_risk_heavy": risk_pcts[i] > weights[i] * 100 * 1.5,
            }

        return {
            "portfolio_volatility": round(port_vol * 100, 2),
            "risk_contributions": result,
            "note": "A stock contributing more risk than its weight suggests "
                    "it's adding disproportionate volatility. Consider reducing.",
        }

    # ─────────────────────────────────────────────────────
    # PRINT METHODS
    # ─────────────────────────────────────────────────────

    def print_portfolio_stats(self, stats: Dict):
        """Print formatted portfolio statistics."""
        if "error" in stats:
            print(f"  ❌ {stats['error']}")
            return

        print(f"\n{'='*70}")
        print(f"  📊 ADVANCED PORTFOLIO ANALYTICS")
        print(f"  Portfolio Value: {CURRENCY_SYMBOL}{stats['total_value']:,.0f} | "
              f"Holdings: {stats['num_holdings']}")
        print(f"{'='*70}")

        # Risk-return metrics
        print(f"\n  📈 RISK-RETURN METRICS:")
        print(f"  {'Annual Return:':<25} {stats['portfolio_return_annual']:>+8.2f}%")
        print(f"  {'Annual Volatility:':<25} {stats['portfolio_volatility_annual']:>8.2f}%")
        print(f"  {'Sharpe Ratio:':<25} {stats['sharpe_ratio']:>8.3f}  "
              f"({'Good' if stats['sharpe_ratio'] > 1 else 'Acceptable' if stats['sharpe_ratio'] > 0.5 else 'Poor'})")
        print(f"  {'Sortino Ratio:':<25} {stats['sortino_ratio']:>8.3f}  "
              f"(downside risk only)")
        print(f"  {'Calmar Ratio:':<25} {stats['calmar_ratio']:>8.3f}  "
              f"(return/max drawdown)")
        print(f"  {'Max Drawdown:':<25} {stats['max_drawdown_pct']:>8.2f}%")

        # Value at Risk
        print(f"\n  ⚠️  VALUE AT RISK (Daily):")
        print(f"  {'VaR 95%:':<25} {CURRENCY_SYMBOL}{stats['var_95_daily']:>10,.0f}  "
              f"({stats['var_95_pct']:.2f}% of portfolio)")
        print(f"  {'VaR 99%:':<25} {CURRENCY_SYMBOL}{stats['var_99_daily']:>10,.0f}")
        print(f"  → On a bad day (5% probability), you could lose "
              f"up to {CURRENCY_SYMBOL}{stats['var_95_daily']:,.0f}")

        # Diversification
        print(f"\n  🎯 DIVERSIFICATION SCORE: {stats['diversification_score']:.0f}/100")
        if stats['diversification_score'] >= 70:
            print(f"     ✅ Well diversified — holdings have low correlation")
        elif stats['diversification_score'] >= 40:
            print(f"     🟡 Moderate diversification — consider adding uncorrelated assets")
        else:
            print(f"     ❌ Poor diversification — holdings move together, adding risk")

        # Individual stock stats
        if stats.get('stock_stats'):
            print(f"\n  📋 INDIVIDUAL HOLDINGS:")
            print(f"  {'Stock':<12} {'Weight':>7} {'Return':>8} {'Vol':>7} {'Sharpe':>8} {'MaxDD':>7}")
            print(f"  {'─'*55}")
            for stock, s in stats['stock_stats'].items():
                print(f"  {stock:<12} {s['weight']:>6.1f}% "
                      f"{s['annual_return']:>+7.1f}% "
                      f"{s['annual_volatility']:>6.1f}% "
                      f"{s['sharpe_ratio']:>+7.3f} "
                      f"{s['max_drawdown']:>6.1f}%")

        print(f"\n  💡 Sharpe Ratio Guide:")
        print(f"     > 1.0 = Great | 0.5-1.0 = Good | 0-0.5 = Average | < 0 = Losing money")
        print(f"\n  🏛️  'The most important quality for an investor is temperament,")
        print(f"      not intellect.' — Warren Buffett")
        print(f"{'='*70}")

    def print_optimal_allocation(self, result: Dict):
        """Print optimal allocation results."""
        if "error" in result:
            print(f"  ❌ {result['error']}")
            return

        print(f"\n{'='*65}")
        print(f"  🎯 PORTFOLIO OPTIMIZATION RESULTS")
        print(f"  ({result['simulations_run']:,} Monte Carlo simulations)")
        print(f"{'='*65}")

        # Optimal portfolio
        opt = result['optimal_portfolio']
        print(f"\n  🏆 MAXIMUM SHARPE PORTFOLIO (Optimal Risk-Return):")
        print(f"  Expected Return: {opt['expected_return']:>+.2f}% | "
              f"Volatility: {opt['volatility']:.2f}% | "
              f"Sharpe: {opt['sharpe_ratio']:.3f}")
        for stock, weight in opt['allocation'].items():
            bar = "█" * int(weight / 5)
            print(f"     {stock:<12} {bar:<20} {weight:>5.1f}%")

        # Min risk portfolio
        minr = result['min_risk_portfolio']
        print(f"\n  🛡️  MINIMUM RISK PORTFOLIO (Safest — Best for Beginners):")
        print(f"  Expected Return: {minr['expected_return']:>+.2f}% | "
              f"Volatility: {minr['volatility']:.2f}% | "
              f"Sharpe: {minr['sharpe_ratio']:.3f}")
        for stock, weight in minr['allocation'].items():
            bar = "█" * int(weight / 5)
            print(f"     {stock:<12} {bar:<20} {weight:>5.1f}%")

        print(f"\n  📊 Equal Weight: {list(result['equal_weight_portfolio']['allocation'].values())[0]:.1f}% each")

        print(f"\n  💡 For beginners: Use the MINIMUM RISK allocation.")
        print(f"     Advanced investors can target the OPTIMAL (max Sharpe) portfolio.")
        print(f"{'='*65}")
