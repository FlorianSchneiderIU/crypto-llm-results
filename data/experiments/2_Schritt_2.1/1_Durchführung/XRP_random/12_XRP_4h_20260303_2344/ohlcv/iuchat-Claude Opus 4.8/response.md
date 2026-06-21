## Reasoning

Let me analyze the XRP/USDT 4h data and chart.

Current price: 1.36058

Recent price action structure:

• The range over the last ~10 days is roughly 1.27 (Feb 28 spike low) to 1.4933 (Feb 26 high).

• There was a sharp drop on Feb 28 to 1.27029, an aggressive flush, followed by a strong V-recovery back to 1.43+ on Mar 1.

• Since Mar 1 high (1.4330), price has been grinding down/sideways: 1.43 → 1.40 → 1.42 → back to ~1.36.

• Most recent candles (Mar 3): 1.3645, 1.3529, 1.3645, 1.3625, 1.3605. Price is consolidating around 1.355-1.365.

Key levels:

• Resistance: 1.40-1.42 zone (multiple rejections Mar 2-3, the 1.4232 and 1.4034 highs), then 1.4689/1.4933 above.

• Support: 1.336-1.34 zone (recurring lows: 1.3370, 1.3380, 1.3337, 1.338, 1.348-1.342). This is a well-defined support cluster.

• Below that: 1.31-1.32 then the 1.27 spike low.

Current structure: After the V-recovery, price made a lower high (1.4232 < 1.4330) on Mar 3 and is now sliding back toward support. We're at 1.36, mid-range, slightly leaning down.

Trend assessment:

• Macro (multi-day): choppy range, no clean trend. Big volatility (flash crash and recovery).

• Short-term (last 36h): mild downward drift from 1.42 to 1.36, lower highs forming.

• Price is sitting just above the strong 1.336-1.34 support cluster.

The cleanest, highest-probability setup here is a mean-reversion long off the well-tested 1.336-1.34 support zone. Price has bounced from this zone multiple times (Feb 27, Mar 2, Mar 3). Current price 1.36 is a bit too high to chase a long for good R; better to wait for a dip into the support cluster.

Plan: Mean reversion LONG.

• Entry 1: 1.345 (upper part of support, near current dip lows)

• Entry 2 (DCA): 1.337 (core of support cluster)

• This gives a good average around ~1.341.

Stop loss: Below the support cluster and below recent swing structure. The 1.3337/1.3370 lows are the floor. A clean breakdown below ~1.328 invalidates. I'll set SL at 1.319 (below 1.32, gives room beyond the cluster, above the 1.31 minor low / 1.27 flush). Actually let me tighten — putting it below 1.32 risks getting caught in noise from the Feb 28 type volatility, but 1.319 is reasonable. Let me use 1.3185.

Targets (mean reversion back toward range mid/upper):

• TP1: 1.372 (range mid, recent close cluster) — take most here

• TP2: 1.388 (prior swing area)

• TP3: 1.402 (resistance zone, where price keeps rejecting)

Let me check R:R. Avg entry ~1.341 (if both fill). SL 1.3185 → risk ~0.0225.

• TP1 1.372: reward ~0.031 → ~1.4R

• TP2 1.388: ~0.047 → ~2.1R

• TP3 1.402: ~0.061 → ~2.7R

If only entry 1 fills at 1.345: risk to 1.3185 = 0.0265. TP1 1.372 = 0.027 → ~1R. Acceptable for a high-probability support bounce.

Conviction: Range is choppy and there's macro volatility risk (the Feb 28 flush shows downside tail risk). The support zone is solid and well-tested though. I'll set moderate conviction ~0.55. Short-term drift is down so entering at support is reasonable but not a clean trend.

Amount = 3% * 0.55 = 1.65%.

Trigger-BE-Target: after TP1 (set to 1), since once first target hits we want to protect.

Direction: LONG (mean reversion off support).

Let me weight targets: TP1 50%, TP2 30%, TP3 20%.

This is a favorable setup: buying a proven support cluster with defined invalidation and reverting to the range. Winrate decent, R acceptable.

## Thought summary

XRP is trapped in a choppy, high-volatility range (roughly 1.27–1.49) on the 4h. The Feb 28 flush to 1.2703 and sharp V-recovery to 1.4330 (Mar 1) show two-sided tail risk, so I avoid trend-chasing. Since the Mar 1 high, price has printed a lower high (1.4232 on Mar 3) and is drifting down — short-term bias is mildly bearish, but it's drifting straight into a very well-defined support cluster at 1.336–1.340 (lows of 1.3370, 1.3380, 1.3337, repeatedly bought Feb 27 / Mar 2 / Mar 3).

Current price 1.36058 sits mid-range, too high to chase. The high-probability play is a mean-reversion long on a dip into the support cluster, targeting reversion back toward the range mid (~1.372) and upper resistance (1.39–1.40 where price keeps rejecting).

Setup: LONG with two scaled entries — 1.345 (upper support / dip zone) and DCA at 1.337 (core of the tested cluster), average ~1.341. Invalidation is a clean break of the cluster: SL at 1.3185 (below 1.32, beyond the 1.3337 floor) to avoid noise. Targets: 1.372 (range mid), 1.388 (prior swing), 1.402 (resistance rejection zone). Breakeven activated after TP1.

R:R is solid (~1.4R to ~2.7R on the targets). Given range chop and downside tail risk from the recent flush, I keep conviction moderate at 0.55, sizing 1.65%.

## Signal

```
/place MT
Coin: #XRP/USDT
Leverage: -1
Direction: LONG
Entry: 1) 1.345 2) 1.337
Target: 1) 1.372/50% 2) 1.388/30% 3) 1.402/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 1.3185
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```