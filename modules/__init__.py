"""
Investment Agent Modules
========================
Warren Buffett & Charlie Munger Investment Philosophy
Applied to Indian Markets (NSE/BSE)
"""

from modules.market_research import MarketResearch
from modules.technical_analysis import TechnicalAnalysis
from modules.fundamental_analysis import FundamentalAnalysis
from modules.strategy_engine import StrategyEngine
from modules.risk_manager import RiskManager
from modules.portfolio_manager import PaperPortfolio
from modules.auto_investor import AutoInvestor
from modules.chart_analyzer import ChartAnalyzer
from modules.derivatives_analyzer import DerivativesAnalyzer
from modules.portfolio_optimizer import PortfolioOptimizer

__all__ = [
    'MarketResearch', 'TechnicalAnalysis', 'FundamentalAnalysis',
    'StrategyEngine', 'RiskManager', 'PaperPortfolio',
    'AutoInvestor', 'ChartAnalyzer', 'DerivativesAnalyzer',
    'PortfolioOptimizer',
]
