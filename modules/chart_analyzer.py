"""
Advanced Chart Analysis & Visualization
==========================================
Professional-grade chart generation with technical indicators overlay.
Generates matplotlib charts saved to charts/ directory.

"In the short run, the market is a voting machine.
 In the long run, it is a weighing machine." — Benjamin Graham
"""

import os
import numpy as np
import pandas as pd
from datetime import datetime
from typing import Dict, List, Optional, Tuple
import warnings
warnings.filterwarnings('ignore')

try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    from matplotlib.patches import FancyBboxPatch
    import matplotlib.ticker as mticker
    MPL_AVAILABLE = True
except ImportError:
    MPL_AVAILABLE = False

from config import CHARTS_DIR, CURRENCY_SYMBOL, TA_CONFIG


class ChartAnalyzer:
    """
    Generates professional technical analysis charts.
    All charts saved as PNG to charts/ directory.
    """

    def __init__(self, technical_analysis=None):
        self.ta = technical_analysis
        self.style_colors = {
            'bg': '#1a1a2e',
            'panel': '#16213e',
            'text': '#e0e0e0',
            'grid': '#2a2a4a',
            'bull': '#00c853',
            'bear': '#ff1744',
            'sma20': '#ffeb3b',
            'sma50': '#ff9800',
            'sma200': '#f44336',
            'volume': '#5c6bc0',
            'bb_fill': '#1565c0',
        }

    def _setup_dark_style(self):
        """Apply dark trading-terminal style."""
        plt.rcParams.update({
            'figure.facecolor': self.style_colors['bg'],
            'axes.facecolor': self.style_colors['panel'],
            'axes.edgecolor': self.style_colors['grid'],
            'axes.labelcolor': self.style_colors['text'],
            'text.color': self.style_colors['text'],
            'xtick.color': self.style_colors['text'],
            'ytick.color': self.style_colors['text'],
            'grid.color': self.style_colors['grid'],
            'grid.alpha': 0.3,
            'font.family': 'monospace',
            'font.size': 9,
        })

    # ─────────────────────────────────────────────────────
    # CANDLESTICK CHART WITH INDICATORS
    # ─────────────────────────────────────────────────────

    def generate_full_chart(self, df: pd.DataFrame, symbol: str,
                            show_ma: bool = True, show_rsi: bool = True,
                            show_macd: bool = True, show_bb: bool = True,
                            show_volume: bool = True) -> str:
        """
        Generate a comprehensive chart with:
        - Price (OHLC bars or line)
        - Moving averages (SMA 20, 50, 200)
        - RSI subplot
        - MACD subplot
        - Bollinger Bands
        - Volume bars

        Returns: path to saved chart PNG
        """
        if not MPL_AVAILABLE:
            return "matplotlib not installed — run: pip install matplotlib"

        self._setup_dark_style()

        # Determine subplot layout
        num_panels = 1
        if show_rsi:
            num_panels += 1
        if show_macd:
            num_panels += 1

        height_ratios = [4]
        if show_rsi:
            height_ratios.append(1.5)
        if show_macd:
            height_ratios.append(1.5)

        fig, axes = plt.subplots(num_panels, 1, figsize=(14, 4 + num_panels * 2.5),
                                  gridspec_kw={'height_ratios': height_ratios},
                                  sharex=True)

        if num_panels == 1:
            axes = [axes]

        ax_price = axes[0]
        panel_idx = 1

        dates = df.index
        close = df['Close']
        high = df['High']
        low = df['Low']
        open_prices = df['Open']
        volume = df['Volume']

        # ── PRICE PANEL ──
        ax_price.plot(dates, close, color='#ffffff', linewidth=1.2, alpha=0.9, label='Close')

        # Color-coded price bars (simplified OHLC)
        for i in range(1, len(df)):
            color = self.style_colors['bull'] if close.iloc[i] >= close.iloc[i-1] \
                else self.style_colors['bear']
            ax_price.plot([dates[i], dates[i]], [low.iloc[i], high.iloc[i]],
                         color=color, linewidth=0.5, alpha=0.7)

        # Moving averages
        if show_ma and self.ta:
            sma20 = self.ta.sma(close, TA_CONFIG['SMA_SHORT'])
            sma50 = self.ta.sma(close, TA_CONFIG['SMA_MEDIUM'])
            sma200 = self.ta.sma(close, TA_CONFIG['SMA_LONG'])

            ax_price.plot(dates, sma20, color=self.style_colors['sma20'],
                         linewidth=1, alpha=0.8, label=f'SMA {TA_CONFIG["SMA_SHORT"]}')
            ax_price.plot(dates, sma50, color=self.style_colors['sma50'],
                         linewidth=1, alpha=0.8, label=f'SMA {TA_CONFIG["SMA_MEDIUM"]}')
            if len(df) > 200:
                ax_price.plot(dates, sma200, color=self.style_colors['sma200'],
                             linewidth=1, alpha=0.8, label=f'SMA {TA_CONFIG["SMA_LONG"]}')

        # Bollinger Bands
        if show_bb and self.ta:
            upper, middle, lower = self.ta.calculate_bollinger_bands(close)
            ax_price.fill_between(dates, upper, lower,
                                 color=self.style_colors['bb_fill'], alpha=0.1,
                                 label='Bollinger Bands')
            ax_price.plot(dates, upper, color='#42a5f5', linewidth=0.5, alpha=0.5)
            ax_price.plot(dates, lower, color='#42a5f5', linewidth=0.5, alpha=0.5)

        # Volume overlay (on twin axis)
        if show_volume:
            ax_vol = ax_price.twinx()
            vol_colors = [self.style_colors['bull'] if close.iloc[i] >= close.iloc[i-1]
                         else self.style_colors['bear'] for i in range(1, len(df))]
            vol_colors.insert(0, self.style_colors['volume'])
            ax_vol.bar(dates, volume, color=vol_colors, alpha=0.2, width=0.8)
            ax_vol.set_ylim(0, volume.max() * 4)
            ax_vol.set_ylabel('Volume', fontsize=8)
            ax_vol.tick_params(labelsize=7)

        # Price annotations
        current_price = close.iloc[-1]
        change_pct = ((close.iloc[-1] - close.iloc[0]) / close.iloc[0]) * 100
        direction = "▲" if change_pct >= 0 else "▼"
        color = self.style_colors['bull'] if change_pct >= 0 else self.style_colors['bear']

        ax_price.set_title(
            f'{symbol.replace(".NS", "")}  |  ₹{current_price:,.2f}  '
            f'{direction} {abs(change_pct):.1f}%  |  '
            f'{dates[0].strftime("%d %b %Y")} → {dates[-1].strftime("%d %b %Y")}',
            fontsize=12, fontweight='bold', color=color, pad=15
        )
        ax_price.set_ylabel('Price (₹)', fontsize=9)
        ax_price.legend(loc='upper left', fontsize=7, framealpha=0.5)
        ax_price.grid(True, alpha=0.2)

        # ── RSI PANEL ──
        if show_rsi and self.ta:
            ax_rsi = axes[panel_idx]
            panel_idx += 1

            rsi = self.ta.calculate_rsi(close, TA_CONFIG['RSI_PERIOD'])
            ax_rsi.plot(dates, rsi, color='#ab47bc', linewidth=1.2, label='RSI(14)')
            ax_rsi.axhline(70, color=self.style_colors['bear'], linewidth=0.8,
                          linestyle='--', alpha=0.7, label='Overbought (70)')
            ax_rsi.axhline(30, color=self.style_colors['bull'], linewidth=0.8,
                          linestyle='--', alpha=0.7, label='Oversold (30)')
            ax_rsi.fill_between(dates, 30, 70, alpha=0.05, color='white')
            ax_rsi.set_ylim(0, 100)
            ax_rsi.set_ylabel('RSI', fontsize=9)
            ax_rsi.legend(loc='upper left', fontsize=7, framealpha=0.5)
            ax_rsi.grid(True, alpha=0.2)

            # Highlight current RSI
            current_rsi = rsi.iloc[-1]
            rsi_color = self.style_colors['bear'] if current_rsi > 70 else \
                self.style_colors['bull'] if current_rsi < 30 else '#ab47bc'
            ax_rsi.annotate(f'{current_rsi:.1f}', xy=(dates[-1], current_rsi),
                           fontsize=9, fontweight='bold', color=rsi_color)

        # ── MACD PANEL ──
        if show_macd and self.ta:
            ax_macd = axes[panel_idx]
            panel_idx += 1

            macd_line, signal_line, histogram = self.ta.calculate_macd(close)
            ax_macd.plot(dates, macd_line, color='#29b6f6', linewidth=1, label='MACD')
            ax_macd.plot(dates, signal_line, color='#ff7043', linewidth=1, label='Signal')

            hist_colors = [self.style_colors['bull'] if h >= 0 else self.style_colors['bear']
                          for h in histogram]
            ax_macd.bar(dates, histogram, color=hist_colors, alpha=0.5, width=0.8)
            ax_macd.axhline(0, color='white', linewidth=0.5, alpha=0.3)
            ax_macd.set_ylabel('MACD', fontsize=9)
            ax_macd.legend(loc='upper left', fontsize=7, framealpha=0.5)
            ax_macd.grid(True, alpha=0.2)

        # Format x-axis
        axes[-1].xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
        axes[-1].xaxis.set_major_locator(mdates.MonthLocator(interval=2))
        plt.xticks(rotation=45, fontsize=8)

        # Footer
        fig.text(0.5, 0.01,
                 'Buffett-Munger Investment Agent | Educational Paper Trading | Not Financial Advice',
                 ha='center', fontsize=7, color='#666666', style='italic')

        plt.tight_layout()

        # Save
        filename = f"{symbol.replace('.NS', '').replace('^', '')}_{datetime.now().strftime('%Y%m%d_%H%M')}.png"
        filepath = os.path.join(CHARTS_DIR, filename)
        fig.savefig(filepath, dpi=150, bbox_inches='tight',
                   facecolor=self.style_colors['bg'])
        plt.close(fig)

        return filepath

    # ─────────────────────────────────────────────────────
    # COMPARISON CHART
    # ─────────────────────────────────────────────────────

    def generate_comparison_chart(self, data: Dict[str, pd.DataFrame],
                                  title: str = "Stock Comparison") -> str:
        """Generate normalized comparison chart for multiple stocks."""
        if not MPL_AVAILABLE:
            return "matplotlib not installed"

        self._setup_dark_style()

        fig, ax = plt.subplots(figsize=(12, 6))

        colors = ['#29b6f6', '#ff7043', '#66bb6a', '#ab47bc', '#ffca28',
                  '#ef5350', '#26c6da', '#ec407a']

        for i, (symbol, df) in enumerate(data.items()):
            if df is not None and not df.empty:
                normalized = (df['Close'] / df['Close'].iloc[0]) * 100
                color = colors[i % len(colors)]
                ax.plot(df.index, normalized, color=color, linewidth=1.5,
                       label=f'{symbol.replace(".NS", "")} ({normalized.iloc[-1]:.1f})')

        ax.axhline(100, color='white', linewidth=0.5, alpha=0.3, linestyle='--')
        ax.set_title(title, fontsize=13, fontweight='bold', pad=15)
        ax.set_ylabel('Normalized Price (Base = 100)', fontsize=10)
        ax.legend(loc='upper left', fontsize=9, framealpha=0.5)
        ax.grid(True, alpha=0.2)

        ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
        plt.xticks(rotation=45, fontsize=8)
        plt.tight_layout()

        filename = f"comparison_{datetime.now().strftime('%Y%m%d_%H%M')}.png"
        filepath = os.path.join(CHARTS_DIR, filename)
        fig.savefig(filepath, dpi=150, bbox_inches='tight',
                   facecolor=self.style_colors['bg'])
        plt.close(fig)

        return filepath

    # ─────────────────────────────────────────────────────
    # PORTFOLIO PIE CHART
    # ─────────────────────────────────────────────────────

    def generate_portfolio_chart(self, holdings: Dict[str, float],
                                  cash: float) -> str:
        """Generate portfolio allocation pie chart."""
        if not MPL_AVAILABLE:
            return "matplotlib not installed"

        self._setup_dark_style()

        labels = [s.replace('.NS', '') for s in holdings.keys()] + ['Cash']
        sizes = list(holdings.values()) + [cash]
        total = sum(sizes)
        if total <= 0:
            return "Empty portfolio"

        colors = ['#29b6f6', '#ff7043', '#66bb6a', '#ab47bc', '#ffca28',
                  '#ef5350', '#26c6da', '#ec407a', '#78909c', '#8d6e63']
        colors = colors[:len(labels)]

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

        # Pie chart
        wedges, texts, autotexts = ax1.pie(
            sizes, labels=None, autopct='%1.1f%%', startangle=90,
            colors=colors, pctdistance=0.85,
            textprops={'fontsize': 8, 'color': 'white'}
        )
        ax1.set_title('Portfolio Allocation', fontsize=12, fontweight='bold', pad=15)

        # Legend
        legend_labels = [f'{l}: ₹{s:,.0f} ({s/total*100:.1f}%)'
                        for l, s in zip(labels, sizes)]
        ax1.legend(wedges, legend_labels, loc='center left',
                  bbox_to_anchor=(0, -0.2), fontsize=8, framealpha=0.5)

        # Bar chart
        ax2.barh(labels, [s/total*100 for s in sizes], color=colors, height=0.6)
        ax2.set_xlabel('Allocation %', fontsize=10)
        ax2.set_title('Holdings Breakdown', fontsize=12, fontweight='bold', pad=15)
        ax2.invert_yaxis()
        for i, (label, size) in enumerate(zip(labels, sizes)):
            ax2.annotate(f'₹{size:,.0f}', xy=(size/total*100 + 1, i),
                        fontsize=8, va='center')

        plt.tight_layout()

        filename = f"portfolio_{datetime.now().strftime('%Y%m%d_%H%M')}.png"
        filepath = os.path.join(CHARTS_DIR, filename)
        fig.savefig(filepath, dpi=150, bbox_inches='tight',
                   facecolor=self.style_colors['bg'])
        plt.close(fig)

        return filepath

    # ─────────────────────────────────────────────────────
    # SIP GROWTH CHART
    # ─────────────────────────────────────────────────────

    def generate_sip_chart(self, sip_data: Dict) -> str:
        """Generate SIP projection chart showing invested vs growth."""
        if not MPL_AVAILABLE:
            return "matplotlib not installed"

        self._setup_dark_style()

        yearly = sip_data.get('yearly_data', [])
        if not yearly:
            return "No SIP data"

        years = [y['year'] for y in yearly]
        invested = [y['invested'] for y in yearly]
        values = [y['value'] for y in yearly]
        gains = [y['gains'] for y in yearly]

        fig, ax = plt.subplots(figsize=(12, 6))

        ax.fill_between(years, 0, invested, color='#42a5f5', alpha=0.4, label='Invested')
        ax.fill_between(years, invested, values, color='#66bb6a', alpha=0.4, label='Gains (Compounding)')
        ax.plot(years, values, color='#66bb6a', linewidth=2, marker='o', markersize=4)
        ax.plot(years, invested, color='#42a5f5', linewidth=1.5, linestyle='--')

        ax.set_title(
            f'SIP Growth: ₹{sip_data["monthly_amount"]:,.0f}/month @ '
            f'{sip_data["annual_rate"]}% for {sip_data["years"]} years',
            fontsize=12, fontweight='bold', pad=15
        )
        ax.set_xlabel('Years', fontsize=10)
        ax.set_ylabel('Value (₹)', fontsize=10)

        ax.yaxis.set_major_formatter(mticker.FuncFormatter(
            lambda x, p: f'₹{x/100000:.1f}L' if x >= 100000 else f'₹{x:,.0f}'
        ))

        # Annotate final values
        final_invested = invested[-1]
        final_value = values[-1]
        ax.annotate(f'Invested: ₹{final_invested:,.0f}\nValue: ₹{final_value:,.0f}\n'
                   f'Gain: ₹{final_value-final_invested:,.0f} '
                   f'({((final_value-final_invested)/final_invested)*100:.0f}%)',
                   xy=(years[-1], final_value),
                   xytext=(-120, 20), textcoords='offset points',
                   fontsize=9, color='#66bb6a',
                   bbox=dict(boxstyle='round,pad=0.5', facecolor='#1a1a2e',
                            edgecolor='#66bb6a', alpha=0.8),
                   arrowprops=dict(arrowstyle='->', color='#66bb6a'))

        ax.legend(loc='upper left', fontsize=9, framealpha=0.5)
        ax.grid(True, alpha=0.2)
        plt.tight_layout()

        filename = f"sip_projection_{datetime.now().strftime('%Y%m%d_%H%M')}.png"
        filepath = os.path.join(CHARTS_DIR, filename)
        fig.savefig(filepath, dpi=150, bbox_inches='tight',
                   facecolor=self.style_colors['bg'])
        plt.close(fig)

        return filepath

    # ─────────────────────────────────────────────────────
    # SUPPORT / RESISTANCE CHART
    # ─────────────────────────────────────────────────────

    def generate_support_resistance_chart(self, df: pd.DataFrame,
                                           symbol: str) -> str:
        """Generate chart with support and resistance levels marked."""
        if not MPL_AVAILABLE or self.ta is None:
            return "matplotlib or TA not available"

        self._setup_dark_style()

        fig, ax = plt.subplots(figsize=(14, 7))

        dates = df.index
        close = df['Close']

        ax.plot(dates, close, color='white', linewidth=1.2)

        # Support/resistance
        sr = self.ta.find_support_resistance(df)

        ax.axhline(sr['resistance_20d'], color=self.style_colors['bear'],
                  linewidth=1.5, linestyle='--', alpha=0.8,
                  label=f'Resistance: ₹{sr["resistance_20d"]:,.0f}')
        ax.axhline(sr['support_20d'], color=self.style_colors['bull'],
                  linewidth=1.5, linestyle='--', alpha=0.8,
                  label=f'Support: ₹{sr["support_20d"]:,.0f}')
        ax.axhline(sr['pivot_point'], color='#ffeb3b',
                  linewidth=1, linestyle=':', alpha=0.6,
                  label=f'Pivot: ₹{sr["pivot_point"]:,.0f}')

        # Fill zones
        ax.fill_between(dates, sr['resistance_20d'], close.max() * 1.02,
                        color=self.style_colors['bear'], alpha=0.05)
        ax.fill_between(dates, sr['support_20d'], close.min() * 0.98,
                        color=self.style_colors['bull'], alpha=0.05)

        # Current price annotation
        current = close.iloc[-1]
        ax.annotate(f'₹{current:,.0f}', xy=(dates[-1], current),
                   fontsize=10, fontweight='bold', color='white',
                   bbox=dict(boxstyle='round', facecolor='#1a1a2e',
                            edgecolor='white', alpha=0.8))

        ax.set_title(f'{symbol.replace(".NS", "")} — Support & Resistance',
                    fontsize=12, fontweight='bold', pad=15)
        ax.set_ylabel('Price (₹)', fontsize=10)
        ax.legend(loc='upper left', fontsize=9, framealpha=0.5)
        ax.grid(True, alpha=0.2)

        ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
        plt.xticks(rotation=45, fontsize=8)
        plt.tight_layout()

        filename = f"{symbol.replace('.NS', '')}_SR_{datetime.now().strftime('%Y%m%d_%H%M')}.png"
        filepath = os.path.join(CHARTS_DIR, filename)
        fig.savefig(filepath, dpi=150, bbox_inches='tight',
                   facecolor=self.style_colors['bg'])
        plt.close(fig)

        return filepath

    # ─────────────────────────────────────────────────────
    # CORRELATION HEATMAP
    # ─────────────────────────────────────────────────────

    def generate_correlation_heatmap(self, corr_matrix: pd.DataFrame) -> str:
        """Generate correlation heatmap for portfolio diversification analysis."""
        if not MPL_AVAILABLE:
            return "matplotlib not installed"

        self._setup_dark_style()

        fig, ax = plt.subplots(figsize=(10, 8))

        im = ax.imshow(corr_matrix.values, cmap='RdYlGn_r', aspect='auto',
                      vmin=-1, vmax=1)

        labels = [s.replace('.NS', '') for s in corr_matrix.columns]
        ax.set_xticks(range(len(labels)))
        ax.set_yticks(range(len(labels)))
        ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=9)
        ax.set_yticklabels(labels, fontsize=9)

        # Annotate cells
        for i in range(len(labels)):
            for j in range(len(labels)):
                val = corr_matrix.values[i, j]
                color = 'white' if abs(val) > 0.5 else 'black'
                ax.text(j, i, f'{val:.2f}', ha='center', va='center',
                       fontsize=8, color=color, fontweight='bold')

        plt.colorbar(im, ax=ax, shrink=0.8, label='Correlation')
        ax.set_title('Stock Correlation Matrix (Lower = Better Diversification)',
                    fontsize=12, fontweight='bold', pad=15)
        plt.tight_layout()

        filename = f"correlation_{datetime.now().strftime('%Y%m%d_%H%M')}.png"
        filepath = os.path.join(CHARTS_DIR, filename)
        fig.savefig(filepath, dpi=150, bbox_inches='tight',
                   facecolor=self.style_colors['bg'])
        plt.close(fig)

        return filepath
