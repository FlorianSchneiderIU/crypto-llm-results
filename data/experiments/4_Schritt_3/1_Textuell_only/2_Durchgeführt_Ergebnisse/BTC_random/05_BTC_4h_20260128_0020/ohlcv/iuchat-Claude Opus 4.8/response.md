## Reasoning

Let me analyze the 4h data for BTC/USDT. Current price 89128.8.

Let me trace the price action:

• Started around 93107 on Jan 19, declined steadily to a low of 87267 (Jan 21 16:00) — that's a sharp drop.

• Recovered/consolidated around 89000-90000 from Jan 22-24.

• Then a notable breakdown on Jan 25 16:00: candle from 88453 high to 86196 low, closing 86493 — big volume (1866). This was the swing low / capitulation candle. Low 86081 (Jan 25 20:00).

• Since then, recovery: Jan 26 climbed from 86670 back up to 88000s. Jan 27 consolidated 87600-88800. Jan 27 20:00 strong green candle 88403→89250 (high 89522). Jan 28 00:00 holding 89128.

So the structure: After capitulation low at ~86081, we have a recovery. Higher lows forming: 86081 → then bouncing to 88-89k. The recent action is constructive, reclaiming the 89k level which was prior support turned resistance.

Key levels:

• Resistance: ~89500-89900 (Jan 27 high 89522, Jan 23 area 89900-90000), then 90300-90600 (Jan 21-22 highs), then 91200.

• Support: 88200-88370 (recent intraday lows Jan 27), 87267 (Jan 21 low), 86500-86081 (capitulation low).

Current price 89128 is just below the 89500 resistance. The trend over the last ~2 days is recovering from the low. We've made higher lows since the 86081 bottom. Volume on the up moves is decent.

Bias considerations:

• Macro/4h trend from Jan 19 was bearish (93k → 86k). But the recent leg (last 2.5 days) is a recovery with higher lows. We're in a bounce/possible base building.

• Price reclaimed 89k and is pressing toward 89.5k. A mean-reversion long toward the 90-90.5k resistance is plausible, but the broader trend was down, so caution.

I see two setups:

• Long the recovery: enter near current/on dip to 88500-88700 (prior breakout/support), target 89900, 90600, SL below 88200 or below 87800.

• Short the bounce into resistance 89500-90000, targeting return to 87500/86500.

Given the recent strong reclaim of 89k with higher lows and a strong green candle on Jan 27 20:00, the short-term momentum favors longs. The capitulation candle Jan 25 was bought back fully within 2 days, which is bullish absorption. Risk: still under the larger downtrend, so I'd keep targets modest and stop reasonably tight.

I'll favor a LONG with conviction moderate (~0.5-0.6). Entry at current 89128 with a DCA at 88400 (the Jan 27 consolidation support / strong candle origin). SL below 87800 (below the Jan 27 low 87300 zone — actually Jan 27 16:00 low was 87300). Let me place SL at 87150, just under the 87267/87300 swing lows. That protects against a deeper retrace but invalidates the higher-low structure.

Wait — if SL is 87150 and entry 89128, that's ~2230 risk (2.5%). DCA at 88400 lowers average. Targets: TP1 89900 (prior resistance/highs cluster), TP2 90600 (Jan 21-22 highs), TP3 91200.

Risk/reward: From avg entry ~88764 (if both fill) to TP1 89900 = +1136; to SL 87150 = -1614. R per first target ~0.7. To TP2 90600 = +1836 ~ 1.14R. To TP3 91200 = +2436 ~1.5R. Reasonable with scaling.

Actually let me reconsider SL placement. The structure of higher lows: low at 86081, then the recovery lows around 87300-88200. A stop at 87150 sits below the 87300 swing and above the 86081 capitulation — decent. If price breaks 87300 the recovery thesis weakens. Good.

Conviction: The setup is a counter-trend bounce in a larger downtrend but with strong short-term reclaim momentum. I'll set conviction 0.5. Amount = 3% * 0.5 = 1.5%.

Let me weight targets: TP1 takes most (the resistance at 89900 is near), then scale out. TP1 50%, TP2 30%, TP3 20%.

Trigger-BE after TP1 (1).

## Thought summary

On the 4h chart, BTC sold off from 93.1k (Jan 19) into a capitulation low of 86081 on Jan 25 16:00–20:00 (high-volume 1866/806 candles). That low was aggressively bought back: within two sessions price reclaimed the 88k handle and is now building a sequence of higher lows (86081 → ~87300 → 88200). The Jan 27 20:00 candle was a strong impulsive green bar (88403 → 89250, high 89522), and Jan 28 is holding 89128 just under the 89.5k resistance shelf. The full recovery of the capitulation candle plus higher lows is short-term bullish — bullish absorption after a flush.

This is a counter-trend bounce within a larger 4h downtrend (93k→86k), so I keep it as a measured mean-reversion/recovery long with conservative targets into overhead supply rather than a full trend-continuation play.

Plan: Long the reclaim. Primary entry at market 89128 with a DCA at 88400 (Jan 27 consolidation support / origin of the impulsive candle). Stop at 87150, just beneath the 87267/87300 swing lows — a break there invalidates the higher-low recovery structure. Targets sit at overhead resistances: TP1 89900 (Jan 23 high / supply cluster), TP2 90600 (Jan 21–22 highs), TP3 91200. Breakeven activated after TP1.

Resistance: 89500–89900, 90300–90600, 91200. Support: 88200–88400, 87267–87300, 86081.

Because this is a counter-trend bounce against the dominant 4h downtrend, conviction is moderate (0.5), sizing 1.5%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 89128.8 2) 88400
Target: 1) 89900/50% 2) 90600/30% 3) 91200/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 87150
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```