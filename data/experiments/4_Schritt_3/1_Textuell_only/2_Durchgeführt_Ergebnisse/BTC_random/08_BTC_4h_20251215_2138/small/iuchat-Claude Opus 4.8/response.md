## Reasoning

Let me analyze the data thoroughly.

Current price: 86430.0

Trend structure (4h):

• SMA200: 90840 — price is far below, bearish

• SMA50: 90572 — price below, bearish

• SMA25: 89821 — price below, bearish

• EMA5: 87339, EMA12: 88380, EMA26: 89355, EMA50: 89971 — all stacked bearishly (EMA5 < EMA12 < EMA26 < EMA50), strong downtrend alignment.

• Price 86430 is below all of them.

Recent price action:

• There was a strong rally peaking around 94586 (2025-12-09 16:00).

• Since then a clear downtrend: lower highs and lower lows. From ~94k down to current 86430.

• The last few candles are aggressive: 89649 → 87038 → 86150 → 86430. Big red candles (12-15 12:00 dropped from 89649 to 87038, then to 85147 low, then 86430 close).

• Low printed at 85147 on 12-15 16:00, then bounced to close 86430. Current candle 86150 open, 86468 high, 85532 low, 86430 close — a small bounce/recovery candle.

Momentum:

• MACD: -974 with signal -649, histogram -325 and expanding negative. Strong bearish momentum, accelerating.

• RSI6: 24, RSI12: 29, RSI24: 37. Oversold-ish on short timeframe RSI6 but not extreme. RSI6 ticked up from 18 to 24.

• ATR14: ~1182, elevated volatility.

Key levels:

• Resistance: 87038 (prior candle close/breakdown), then 88086-88172 area (12-15 00:00 low/open zone), 89355 (EMA26), ~89600-89900.

• Support: 85147 (recent swing low), then psychological 85000, then lower.

Assessment:
This is a strong, accelerating downtrend. MACD histogram expanding negative, all EMAs bearishly stacked, price below SMA200. The dominant strategy here is trend-following short on rallies. The current bounce to 86430 looks like a relief move within a downtrend.

However, RSI6 is at 24 (somewhat oversold) and we just bounced off 85147. Counter-trend long is risky against this momentum. The cleaner trade aligned with R is a short on a retrace into resistance.

A trend-following short: I'd want entries on a bounce toward the breakdown zone 87000-88200. The breakdown candle close was 87038 (former support now resistance), and 88086-88380 (EMA12) is the next resistance.

Entry plan (SHORT):

• Entry 1: ~86900 (near current bounce continuation into 87038 resistance)

• Entry 2 (DCA): ~87900 (into the 88k breakdown zone / EMA12)

• Entry 3 (DCA): ~88800 (deeper into EMA26 zone, strong resistance)

Targets (downside continuation):

• TP1: 85200 (retest recent low 85147)

• TP2: 84200 (extension below)

• TP3: 83000 (measured move continuation)

Stop loss: Above EMA26 ~89355 and recent structure. Place SL at 89600 (above the 89649-89865 resistance and EMA26). That gives room above the consolidation.

Let me check R:R. Average entry if all three fill ~ (86900+87900+88800)/3 = 87867. But realistically entry 1 is the anchor.

• From 86900 to TP1 85200 = 1700 down.

• SL 89600 from 86900 = 2700 risk on first entry. R is modest on first entry alone but DCA structure improves blended R. With DCA, blended entry higher improves the picture: blended 87867, SL 89600 = 1733 risk; TP2 84200 = 3667 reward → ~2.1R; TP3 83000 = 4867 → 2.8R.

This is a favorable trend-continuation short. Conviction: momentum strongly bearish but price is short-term oversold and bouncing, so there's risk of a deeper relief rally before continuation. I'll set conviction at 0.6.

Amount = 3% * 0.6 = 1.8%.

BE trigger after TP1 (target 1) is fine, or target 2. Given DCA, I'll set Trigger-BE-Target: 2 so partial entries get protected after meaningful move. Actually with first TP at 85200 being a quick retest, setting BE at target 1 might prematurely stop. I'll use 2.

Let me finalize. Conviction 0.6, amount 1.8%.

## Thought summary

BTC/USDT on the 4h is in a clear, accelerating downtrend. Structure shows lower highs / lower lows since the 94,586 peak (Dec-09), and the EMA stack is fully bearish (EMA5 87,339 < EMA12 88,380 < EMA26 89,355 < EMA50 89,971), with price (86,430) sitting below SMA25/50/200 — bearish across all horizons. MACD confirms: -974 vs signal -649 with the histogram at -325 and still expanding, i.e. downside momentum is increasing, not stalling. The last three candles were heavy red (89,649 → 87,038 → 85,147 low), printing a fresh swing low at 85,147 before a weak bounce close at 86,430.

The only caution is short-term exhaustion: RSI6 at 24 (mildly oversold) ticked up off 18, and we got a small recovery candle. That signals a possible relief bounce into the broken support zone — which is exactly where I want to fade it. The breakdown level 87,038 (former support, now resistance) and the 88,000–88,400 zone (EMA12) are the logical retrace targets to sell into.

Strategy: trend-following SHORT on the bounce. Scale entries from the current breakdown retest up into the EMA12/EMA26 resistance band, targeting a continuation back to and below the 85,147 swing low. Stop sits above the 89,650–89,870 resistance / EMA26, invalidating the bearish structure.

Entries: 86,900 / 87,900 / 88,800. Targets: 85,200 (low retest), 84,200, 83,000. SL: 89,600. Blended R into TP2/TP3 is ~2.1–2.8R. Conviction moderate (0.6) given oversold short-term RSI; amount 1.8%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 86900 2) 87900 3) 88800
Target: 1) 85200/40% 2) 84200/30% 3) 83000/30%
Trigger-BE-Target: 2
Moving-Stop-Loss: 0
SL: 89600
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```