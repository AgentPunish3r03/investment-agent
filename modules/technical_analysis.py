"""
Technical Analysis Engine
==========================
Chart reading, indicators, buy/sell signals for NSE/BSE stocks.

"Charts are the footprints of money." — Technical Analyst Wisdom
Buffett's view: "In the short run, the market is a voting machine.
                 In the long run, it is a weighing machine." — Benjamin Graham
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple
import warnings
warnings.filterwarnings('ignore')

from config import TA_CONFIG


class TechnicalAnalysis:
    """
    Comprehensive technical analysis for NSE/BSE stocks.
    Calculates all major indicators and generates signals.
    """

    def __init__(self):
        self.config = TA_CONFIG

    # ─────────────────────────────────────────────────────
    # MOVING AVERAGES
    # ─────────────────────────────────────────────────────

    def sma(self, prices: pd.Series, period: int) -> pd.Series:
        """Simple Moving Average."""
        return prices.rolling(window=period).mean()

    def ema(self, prices: pd.Series, period: int) -> pd.Series:
        """Exponential Moving Average."""
        return prices.ewm(span=period, adjust=False).mean()

    def wma(self, prices: pd.Series, period: int) -> pd.Series:
        """Weighted Moving Average."""
        weights = np.arange(1, period + 1)
        return prices.rolling(period).apply(lambda x: np.dot(x, weights) / weights.sum(), raw=True)

    def get_ma_signals(self, df: pd.DataFrame) -> Dict:
        """
        Calculate all moving averages and generate crossover signals.
        Golden Cross: SMA20 > SMA50 → BULLISH
        Death Cross: SMA20 < SMA50 → BEARISH
        Price vs SMA200: long-term trend direction
        """
        close = df['Close']
        sma20 = self.sma(close, self.config['SMA_SHORT'])
        sma50 = self.sma(close, self.config['SMA_MEDIUM'])
        sma200 = self.sma(close, self.config['SMA_LONG'])
        ema12 = self.ema(close, self.config['EMA_SHORT'])
        ema26 = self.ema(close, self.config['EMA_LONG'])

        current_price = close.iloc[-1]
        current_sma20 = sma20.iloc[-1]
        current_sma50 = sma50.iloc[-1]
        current_sma200 = sma200.iloc[-1]

        # Crossover signals
        golden_cross = (sma20.iloc[-1] > sma50.iloc[-1] and
                        sma20.iloc[-2] <= sma50.iloc[-2])
        death_cross = (sma20.iloc[-1] < sma50.iloc[-1] and
                       sma20.iloc[-2] >= sma50.iloc[-2])

        # Trend determination
        trend = "STRONG UPTREND" if (current_price > current_sma20 > current_sma50 > current_sma200) else \
                "UPTREND" if (current_price > current_sma50) else \
                "DOWNTREND" if (current_price < current_sma50) else "SIDEWAYS"

        return {
            "sma_20": round(current_sma20, 2) if not np.isnan(current_sma20) else None,
            "sma_50": round(current_sma50, 2) if not np.isnan(current_sma50) else None,
            "sma_200": round(current_sma200, 2) if not np.isnan(current_sma200) else None,
            "ema_12": round(ema12.iloc[-1], 2),
            "ema_26": round(ema26.iloc[-1], 2),
            "price_vs_sma20": round(((current_price - current_sma20) / current_sma20) * 100, 2)
                              if not np.isnan(current_sma20) else None,
            "price_vs_sma50": round(((current_price - current_sma50) / current_sma50) * 100, 2)
                              if not np.isnan(current_sma50) else None,
            "price_vs_sma200": round(((current_price - current_sma200) / current_sma200) * 100, 2)
                               if not np.isnan(current_sma200) else None,
            "golden_cross": golden_cross,
            "death_cross": death_cross,
            "trend": trend,
            "signal": "BUY" if golden_cross else "SELL" if death_cross else
                      "HOLD" if current_price > current_sma50 else "AVOID",
        }

    # ─────────────────────────────────────────────────────
    # RSI — RELATIVE STRENGTH INDEX
    # ─────────────────────────────────────────────────────

    def calculate_rsi(self, prices: pd.Series, period: int = 14) -> pd.Series:
        """
        RSI: Measures speed and magnitude of price changes.
        <30 = Oversold (potential buy), >70 = Overbought (potential sell)
        """
        delta = prices.diff()
        gain = delta.where(delta > 0, 0.0)
        loss = -delta.where(delta < 0, 0.0)

        avg_gain = gain.ewm(com=period - 1, min_periods=period).mean()
        avg_loss = loss.ewm(com=period - 1, min_periods=period).mean()

        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        return rsi

    def get_rsi_signal(self, df: pd.DataFrame) -> Dict:
        """Get RSI value and signal."""
        rsi = self.calculate_rsi(df['Close'], self.config['RSI_PERIOD'])
        current_rsi = rsi.iloc[-1]
        prev_rsi = rsi.iloc[-2] if len(rsi) > 1 else current_rsi

        if current_rsi < self.config['RSI_OVERSOLD']:
            signal = "OVERSOLD — Potential BUY opportunity"
            action = "BUY"
        elif current_rsi > self.config['RSI_OVERBOUGHT']:
            signal = "OVERBOUGHT — Consider taking profits"
            action = "SELL"
        elif current_rsi > 50:
            signal = "Bullish momentum"
            action = "HOLD"
        else:
            signal = "Bearish momentum"
            action = "WAIT"

        # Divergence check
        price_rising = df['Close'].iloc[-1] > df['Close'].iloc[-5]
        rsi_rising = current_rsi > rsi.iloc[-5]

        divergence = None
        if price_rising and not rsi_rising:
            divergence = "BEARISH DIVERGENCE (price up, RSI down) — weakening rally"
        elif not price_rising and rsi_rising:
            divergence = "BULLISH DIVERGENCE (price down, RSI up) — potential reversal"

        return {
            "rsi": round(current_rsi, 2),
            "rsi_prev": round(prev_rsi, 2),
            "signal": signal,
            "action": action,
            "oversold": current_rsi < self.config['RSI_OVERSOLD'],
            "overbought": current_rsi > self.config['RSI_OVERBOUGHT'],
            "divergence": divergence,
        }

    # ─────────────────────────────────────────────────────
    # MACD — MOVING AVERAGE CONVERGENCE DIVERGENCE
    # ─────────────────────────────────────────────────────

    def calculate_macd(self, prices: pd.Series) -> Tuple[pd.Series, pd.Series, pd.Series]:
        """
        MACD = EMA(12) - EMA(26)
        Signal = EMA(9) of MACD
        Histogram = MACD - Signal
        """
        ema_fast = self.ema(prices, self.config['MACD_FAST'])
        ema_slow = self.ema(prices, self.config['MACD_SLOW'])
        macd_line = ema_fast - ema_slow
        signal_line = self.ema(macd_line, self.config['MACD_SIGNAL'])
        histogram = macd_line - signal_line
        return macd_line, signal_line, histogram

    def get_macd_signal(self, df: pd.DataFrame) -> Dict:
        """Get MACD signal."""
        macd, signal, histogram = self.calculate_macd(df['Close'])

        current_macd = macd.iloc[-1]
        current_signal = signal.iloc[-1]
        current_hist = histogram.iloc[-1]
        prev_hist = histogram.iloc[-2] if len(histogram) > 1 else current_hist

        # Crossover signals
        bullish_cross = (current_macd > current_signal and
                         macd.iloc[-2] <= signal.iloc[-2])
        bearish_cross = (current_macd < current_signal and
                         macd.iloc[-2] >= signal.iloc[-2])

        # Histogram momentum
        hist_rising = current_hist > prev_hist

        if bullish_cross:
            action = "BUY"
            signal_text = "BULLISH CROSSOVER — MACD crossed above signal"
        elif bearish_cross:
            action = "SELL"
            signal_text = "BEARISH CROSSOVER — MACD crossed below signal"
        elif current_macd > current_signal:
            action = "HOLD"
            signal_text = "Bullish — MACD above signal line"
        else:
            action = "WAIT"
            signal_text = "Bearish — MACD below signal line"

        return {
            "macd": round(current_macd, 4),
            "signal": round(current_signal, 4),
            "histogram": round(current_hist, 4),
            "bullish_cross": bullish_cross,
            "bearish_cross": bearish_cross,
            "histogram_rising": hist_rising,
            "action": action,
            "signal_text": signal_text,
            "above_zero": current_macd > 0,
        }

    # ─────────────────────────────────────────────────────
    # BOLLINGER BANDS
    # ─────────────────────────────────────────────────────

    def calculate_bollinger_bands(self, prices: pd.Series) -> Tuple[pd.Series, pd.Series, pd.Series]:
        """
        Upper Band = SMA(20) + 2 * STD
        Middle Band = SMA(20)
        Lower Band = SMA(20) - 2 * STD
        Price near lower band = potential buy (oversold)
        Price near upper band = potential sell (overbought)
        """
        period = self.config['BB_PERIOD']
        std_mult = self.config['BB_STD']

        middle = prices.rolling(window=period).mean()
        std = prices.rolling(window=period).std()
        upper = middle + (std_mult * std)
        lower = middle - (std_mult * std)
        return upper, middle, lower

    def get_bollinger_signal(self, df: pd.DataFrame) -> Dict:
        """Get Bollinger Bands signal."""
        upper, middle, lower = self.calculate_bollinger_bands(df['Close'])

        current_price = df['Close'].iloc[-1]
        current_upper = upper.iloc[-1]
        current_middle = middle.iloc[-1]
        current_lower = lower.iloc[-1]

        band_width = current_upper - current_lower
        pct_b = ((current_price - current_lower) / band_width * 100) if band_width > 0 else 50

        if current_price <= current_lower:
            action = "BUY"
            signal_text = "Price at/below lower band — OVERSOLD, potential bounce"
        elif current_price >= current_upper:
            action = "SELL"
            signal_text = "Price at/above upper band — OVERBOUGHT, potential reversal"
        elif pct_b > 60:
            action = "HOLD"
            signal_text = "Price in upper half of Bollinger range"
        else:
            action = "WAIT"
            signal_text = "Price in lower half of Bollinger range"

        # Squeeze detection (low volatility = big move coming)
        recent_width = band_width
        avg_width = (upper - lower).rolling(20).mean().iloc[-1]
        squeeze = recent_width < avg_width * 0.7 if not np.isnan(avg_width) else False

        return {
            "upper_band": round(current_upper, 2),
            "middle_band": round(current_middle, 2),
            "lower_band": round(current_lower, 2),
            "current_price": round(current_price, 2),
            "pct_b": round(pct_b, 1),
            "band_width": round(band_width, 2),
            "action": action,
            "signal_text": signal_text,
            "squeeze": squeeze,
            "squeeze_note": "⚡ BOLLINGER SQUEEZE — Low volatility, big move incoming!" if squeeze else "",
        }

    # ─────────────────────────────────────────────────────
    # VOLUME ANALYSIS
    # ─────────────────────────────────────────────────────

    def get_volume_analysis(self, df: pd.DataFrame) -> Dict:
        """
        Volume confirms price moves.
        High volume + price up = STRONG bullish signal
        High volume + price down = STRONG bearish signal
        Low volume + price move = WEAK signal (don't trust it)
        """
        volume = df['Volume']
        close = df['Close']

        avg_volume = volume.rolling(self.config['VOLUME_MA_PERIOD']).mean()
        current_volume = volume.iloc[-1]
        avg_vol = avg_volume.iloc[-1]

        volume_ratio = current_volume / avg_vol if avg_vol > 0 else 1

        price_change = close.iloc[-1] - close.iloc[-2] if len(close) > 1 else 0

        if volume_ratio > 1.5 and price_change > 0:
            signal = "STRONG BULLISH — High volume buying"
            action = "BUY"
        elif volume_ratio > 1.5 and price_change < 0:
            signal = "STRONG BEARISH — High volume selling"
            action = "SELL"
        elif volume_ratio < 0.7:
            signal = "LOW VOLUME — Weak signal, wait for confirmation"
            action = "WAIT"
        else:
            signal = "Normal volume"
            action = "NEUTRAL"

        # On-Balance Volume (OBV) trend
        obv = pd.Series(
            np.where(close.diff() > 0, volume, np.where(close.diff() < 0, -volume, 0))
        ).cumsum()
        obv_trend = "RISING" if obv.iloc[-1] > obv.iloc[-5] else "FALLING"

        return {
            "current_volume": int(current_volume),
            "avg_volume_20d": int(avg_vol) if not np.isnan(avg_vol) else 0,
            "volume_ratio": round(volume_ratio, 2),
            "is_high_volume": volume_ratio > 1.5,
            "signal": signal,
            "action": action,
            "obv_trend": obv_trend,
        }

    # ─────────────────────────────────────────────────────
    # ATR — AVERAGE TRUE RANGE (Volatility)
    # ─────────────────────────────────────────────────────

    def calculate_atr(self, df: pd.DataFrame, period: int = 14) -> pd.Series:
        """ATR measures volatility. Higher ATR = more volatile stock."""
        high = df['High']
        low = df['Low']
        close = df['Close']

        tr1 = high - low
        tr2 = (high - close.shift()).abs()
        tr3 = (low - close.shift()).abs()
        tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
        atr = tr.ewm(com=period - 1, min_periods=period).mean()
        return atr

    # ─────────────────────────────────────────────────────
    # SUPPORT & RESISTANCE
    # ─────────────────────────────────────────────────────

    def find_support_resistance(self, df: pd.DataFrame, window: int = 20) -> Dict:
        """
        Find key support and resistance levels.
        Support: price bounces up from here
        Resistance: price struggles to break above here
        """
        close = df['Close']
        high = df['High']
        low = df['Low']

        # Recent swing highs and lows
        recent_high = high.rolling(window).max().iloc[-1]
        recent_low = low.rolling(window).min().iloc[-1]
        current = close.iloc[-1]

        # Pivot points (classic)
        prev_high = high.iloc[-2]
        prev_low = low.iloc[-2]
        prev_close = close.iloc[-2]

        pivot = (prev_high + prev_low + prev_close) / 3
        r1 = (2 * pivot) - prev_low
        r2 = pivot + (prev_high - prev_low)
        s1 = (2 * pivot) - prev_high
        s2 = pivot - (prev_high - prev_low)

        distance_to_resistance = round(((recent_high - current) / current) * 100, 2)
        distance_to_support = round(((current - recent_low) / current) * 100, 2)

        return {
            "current_price": round(current, 2),
            "resistance_20d": round(recent_high, 2),
            "support_20d": round(recent_low, 2),
            "distance_to_resistance_pct": distance_to_resistance,
            "distance_to_support_pct": distance_to_support,
            "pivot_point": round(pivot, 2),
            "resistance_1": round(r1, 2),
            "resistance_2": round(r2, 2),
            "support_1": round(s1, 2),
            "support_2": round(s2, 2),
            "near_support": distance_to_support < 3,
            "near_resistance": distance_to_resistance < 3,
        }

    # ─────────────────────────────────────────────────────
    # COMPREHENSIVE TECHNICAL SCORE
    # ─────────────────────────────────────────────────────

    def get_technical_score(self, df: pd.DataFrame) -> Dict:
        """
        Generate a comprehensive technical analysis score (0-100).
        Combines all indicators into a single actionable score.

        Score interpretation:
        80-100: STRONG BUY
        60-79:  BUY
        40-59:  NEUTRAL / HOLD
        20-39:  SELL / WEAK
        0-19:   STRONG SELL
        """
        if df is None or len(df) < 50:
            return {"error": "Insufficient data (need 50+ days)"}

        score = 50  # Start neutral
        signals = []
        details = {}

        # 1. Moving Average Score (max +/- 20)
        try:
            ma = self.get_ma_signals(df)
            details['moving_averages'] = ma
            if ma['trend'] == "STRONG UPTREND":
                score += 20; signals.append("✅ Strong uptrend (all MAs aligned)")
            elif ma['trend'] == "UPTREND":
                score += 10; signals.append("✅ Uptrend (price above SMA50)")
            elif ma['trend'] == "DOWNTREND":
                score -= 10; signals.append("❌ Downtrend (price below SMA50)")
            if ma.get('golden_cross'):
                score += 10; signals.append("✅ Golden Cross (bullish crossover)")
            if ma.get('death_cross'):
                score -= 10; signals.append("❌ Death Cross (bearish crossover)")
        except Exception:
            pass

        # 2. RSI Score (max +/- 15)
        try:
            rsi = self.get_rsi_signal(df)
            details['rsi'] = rsi
            if rsi['action'] == "BUY":
                score += 15; signals.append(f"✅ RSI Oversold ({rsi['rsi']:.1f}) — buy signal")
            elif rsi['action'] == "SELL":
                score -= 15; signals.append(f"❌ RSI Overbought ({rsi['rsi']:.1f}) — sell signal")
            elif rsi['rsi'] > 50:
                score += 5; signals.append(f"✅ RSI bullish ({rsi['rsi']:.1f})")
            else:
                score -= 5; signals.append(f"⚠️ RSI bearish ({rsi['rsi']:.1f})")
        except Exception:
            pass

        # 3. MACD Score (max +/- 10)
        try:
            macd = self.get_macd_signal(df)
            details['macd'] = macd
            if macd['action'] == "BUY":
                score += 10; signals.append("✅ MACD Bullish Crossover")
            elif macd['action'] == "SELL":
                score -= 10; signals.append("❌ MACD Bearish Crossover")
            elif macd['above_zero']:
                score += 5; signals.append("✅ MACD above zero (bullish)")
            else:
                score -= 5; signals.append("⚠️ MACD below zero (bearish)")
        except Exception:
            pass

        # 4. Bollinger Bands Score (max +/- 10)
        try:
            bb = self.get_bollinger_signal(df)
            details['bollinger'] = bb
            if bb['action'] == "BUY":
                score += 10; signals.append("✅ At Bollinger lower band — oversold")
            elif bb['action'] == "SELL":
                score -= 10; signals.append("❌ At Bollinger upper band — overbought")
            if bb.get('squeeze'):
                signals.append("⚡ Bollinger Squeeze — volatility breakout imminent")
        except Exception:
            pass

        # 5. Volume Score (max +/- 5)
        try:
            vol = self.get_volume_analysis(df)
            details['volume'] = vol
            if vol['action'] == "BUY":
                score += 5; signals.append("✅ High volume buying confirmed")
            elif vol['action'] == "SELL":
                score -= 5; signals.append("❌ High volume selling pressure")
        except Exception:
            pass

        # Clamp score to 0-100
        score = max(0, min(100, score))

        # Determine overall recommendation
        if score >= 75:
            recommendation = "STRONG BUY"
            emoji = "🟢"
        elif score >= 60:
            recommendation = "BUY"
            emoji = "🟢"
        elif score >= 45:
            recommendation = "NEUTRAL / HOLD"
            emoji = "🟡"
        elif score >= 30:
            recommendation = "SELL / WEAK"
            emoji = "🔴"
        else:
            recommendation = "STRONG SELL"
            emoji = "🔴"

        return {
            "score": score,
            "recommendation": recommendation,
            "emoji": emoji,
            "signals": signals,
            "details": details,
            "buffett_note": (
                "⚠️ Buffett reminder: Technical signals are for short-term traders. "
                "For long-term investors, focus on FUNDAMENTALS, not charts. "
                "A fundamentally strong business at fair price beats any chart pattern."
            ) if score > 60 else (
                "📉 Even a SELL signal doesn't mean sell a good business. "
                "If fundamentals are intact, price dips are BUYING opportunities."
            )
        }

    # ─────────────────────────────────────────────────────
    # PRINT TECHNICAL REPORT
    # ─────────────────────────────────────────────────────

    def print_technical_report(self, symbol: str, df: pd.DataFrame):
        """Print a formatted technical analysis report."""
        score_data = self.get_technical_score(df)

        print(f"\n{'='*65}")
        print(f"  📊  TECHNICAL ANALYSIS: {symbol.replace('.NS', '')}")
        print(f"      Current Price: ₹{df['Close'].iloc[-1]:,.2f}")
        print(f"{'='*65}")

        if "error" in score_data:
            print(f"  ⚠️  {score_data['error']}")
            return

        print(f"\n  {score_data['emoji']} TECHNICAL SCORE: {score_data['score']}/100")
        print(f"  RECOMMENDATION: {score_data['recommendation']}")

        # MA Details
        ma = score_data['details'].get('moving_averages', {})
        if ma:
            print(f"\n  📈 Moving Averages:")
            print(f"     SMA 20:  ₹{ma.get('sma_20', 'N/A'):>10} | "
                  f"Price vs SMA20: {ma.get('price_vs_sma20', 'N/A'):+.1f}%")
            print(f"     SMA 50:  ₹{ma.get('sma_50', 'N/A'):>10} | "
                  f"Price vs SMA50: {ma.get('price_vs_sma50', 'N/A'):+.1f}%")
            print(f"     SMA 200: ₹{ma.get('sma_200', 'N/A'):>10} | "
                  f"Trend: {ma.get('trend', 'N/A')}")

        # RSI
        rsi = score_data['details'].get('rsi', {})
        if rsi:
            rsi_bar = "█" * int(rsi.get('rsi', 50) / 10)
            print(f"\n  📊 RSI ({self.config['RSI_PERIOD']}): {rsi.get('rsi', 'N/A'):.1f} [{rsi_bar:<10}]")
            print(f"     {rsi.get('signal', '')}")
            if rsi.get('divergence'):
                print(f"     ⚠️  {rsi['divergence']}")

        # MACD
        macd = score_data['details'].get('macd', {})
        if macd:
            print(f"\n  📉 MACD: {macd.get('macd', 0):.4f} | "
                  f"Signal: {macd.get('signal', 0):.4f} | "
                  f"Hist: {macd.get('histogram', 0):.4f}")
            print(f"     {macd.get('signal_text', '')}")

        # Bollinger
        bb = score_data['details'].get('bollinger', {})
        if bb:
            print(f"\n  🎯 Bollinger Bands:")
            print(f"     Upper: ₹{bb.get('upper_band', 0):,.2f} | "
                  f"Mid: ₹{bb.get('middle_band', 0):,.2f} | "
                  f"Lower: ₹{bb.get('lower_band', 0):,.2f}")
            print(f"     %B: {bb.get('pct_b', 50):.1f}% | {bb.get('signal_text', '')}")
            if bb.get('squeeze'):
                print(f"     {bb.get('squeeze_note', '')}")

        # Signals summary
        print(f"\n  📋 Signals Summary:")
        for sig in score_data.get('signals', []):
            print(f"     {sig}")

        print(f"\n  💡 {score_data['buffett_note']}")
        print(f"{'='*65}")

    # ─────────────────────────────────────────────────────
    # CHART (ASCII)
    # ─────────────────────────────────────────────────────

    def print_mini_chart(self, df: pd.DataFrame, symbol: str, width: int = 60, height: int = 12):
        """Print a simple ASCII price chart in terminal."""
        if df is None or len(df) < 5:
            return

        # Use last 60 data points
        close = df['Close'].tail(width).values
        high = df['High'].tail(width).values
        low = df['Low'].tail(width).values

        min_price = low.min()
        max_price = high.max()
        price_range = max_price - min_price

        if price_range == 0:
            return

        print(f"\n  📈 Price Chart: {symbol.replace('.NS', '')} (last {len(close)} days)")
        print(f"  ₹{max_price:,.0f} ┐")

        for row in range(height, 0, -1):
            threshold = min_price + (price_range * row / height)
            line = ""
            for price in close:
                if price >= threshold:
                    line += "█"
                else:
                    line += " "
            if row == height // 2:
                mid_price = min_price + price_range / 2
                print(f"  ₹{mid_price:,.0f} │{line}│")
            else:
                print(f"           │{line}│")

        print(f"  ₹{min_price:,.0f} └{'─'*len(close)}┘")
        change = ((close[-1] - close[0]) / close[0]) * 100
        direction = "▲" if change >= 0 else "▼"
        print(f"  Current: ₹{close[-1]:,.2f} {direction}{abs(change):.1f}%\n")
