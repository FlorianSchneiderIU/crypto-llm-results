## Reasoning

Let me analyze the ETH/USDT 4h data.

Recent price action: ETH rallied strongly from ~2800 (Nov 23) up to a peak of 3099 (Nov 28), making higher highs and higher lows through Nov 24-28. This was a clear uptrend. The peak was 3099.13 on Nov 28 12:00.

After Nov 28, price began to roll over. From Nov 29 onward, we see lower highs: 3052 (Nov 29 00:00), 3044 (Nov 29 04:00), 3018 (Nov 30 08:00), 3052 (Nov 30 12:00), 3049 (Nov 30 16:00). Price was consolidating around 3000-3050.

Then the critical move: Dec 01 00:00 candle — a massive bearish candle from 2991.58 open down to 2813.71 low, closing 2825.82. That's a ~166 point drop (~5.5%) on high volume (31852, highest in the recent set). This broke down hard from the 3000 consolidation zone.

Following that, Dec 01 04:00 and 08:00 consolidated around 2838-2840. Then Dec 01 12:00 another bearish leg down to 2719.52 low (29930 volume — very high), closing 2745.70. This made a new local low at 2719.52.

Dec 01 16:00 held: low 2719.90, close 2740.70 — a double-bottom-ish hold around 2719-2720.

Dec 01 20:00 (last candle): open 2740.70, high 2819.28, low 2739.72, close 2798.96 — a strong bullish recovery candle (+58 points, ~2.1%) bouncing off the 2720 support. Volume 17078, decent.

Current price 2798.96.

So the structure: macro uptrend was broken on Dec 1 with a sharp dump. We are now in a downtrend on the lower timeframe (lower highs, lower lows broken below 2800). However, the last candle shows a strong bounce off 2719-2720 support.

Key levels:

• Support: 2719-2720 (double tap, defended), 2806 (minor)

• Resistance: 2838-2840 (consolidation zone from Dec 1, broken support now resistance), 2900, then 3000.

The question: trade direction.

The dominant momentum is bearish — the trend broke down sharply. We're below the broken structure. The 2838-2840 zone is now resistance (prior support). A typical setup here would be to short a retest of the broken support/resistance zone (2838-2880) targeting the lows.

Alternatively, a long bounce play off 2720 support targeting 2840. But the larger momentum is bearish (we just had two big red dumps on high volume), so longs are counter-trend and risky.

The cleaner, higher-probability play given the strong bearish momentum and broken structure is a SHORT on a retest of the resistance zone. Current price 2798.96 is mid-range between support (2720) and resistance (2840).

For a short:

• Entry zone: 2820 (current bounce area) and DCA higher at 2860-2880 (retest of broken support/resistance).

• Targets: 2745, 2720, then below to ~2680.

• Stop loss above the resistance/structure. The Nov 30 close area was ~2991, but a tighter invalidation: above 2900 would mean the breakdown failed. I'd place SL around 2905-2910 (above the 2900 round level and the lower bound of the prior consolidation). Actually given entries up to 2880, SL needs room. Above 2900 invalidates the short thesis (would reclaim into the consolidation). Let me set SL at 2908.

Let me reconsider entries. Price is 2798.96 and bouncing. A short entered now at market is mid-range — not ideal. Better to let it retest 2838-2840 (immediate resistance) and 2870-2880.

Entry 1: 2838 (broken support, first resistance)
Entry 2: 2872 (deeper retest)

Targets:
TP1: 2748 (above the recent low/round area)
TP2: 2722 (just above the double bottom)
TP3: 2680 (extension below the support if it breaks)

Risk/reward: avg entry ~2855. SL 2908 → risk ~53 points. TP1 2748 → reward ~107 (2R), TP2 2722 → 133 (2.5R), TP3 2680 → 175 (3.3R). Good R.

Win rate: retest-of-broken-support shorts in a fresh breakdown are decent probability. But the last candle was strongly bullish, so there's risk of more upside recovery. Conviction moderate ~0.5-0.6.

Let me check: does the bounce threaten the short? If price reclaims 2840 and pushes to 2900, thesis weakens. The 2900 level is key. My SL at 2908 is appropriate.

Amount = 3% * conviction. Conviction 0.55 → 1.65%. Let me use conviction 0.55, amount 1.65%.

Trigger-BE-Target: 1 (after TP1, move to BE).

Direction: SHORT. This aligns with momentum (trend following the breakdown) rather than fighting it.

Let me finalize entries and percentages.
Target percentages: TP1 40%, TP2 35%, TP3 25%.

## Thought summary

ETH ran a clean 4h uptrend from ~2800 (Nov 23) to a peak of 3099 (Nov 28), but momentum stalled into Nov 29-30 with lower highs and a tightening 3000-3050 consolidation. The structure broke decisively on Dec 1: the 00:00 candle dumped from 2991 to 2814 on the highest volume of the series (~31.8k), and the 12:00 candle extended down to 2719 on another high-volume bar (~30k). That is a confirmed bearish breakdown of the prior range — bearish for the short-to-mid term 4h structure.

Price defended the 2719-2720 zone twice (Dec 1 12:00 and 16:00 lows), and the final candle bounced strongly to close 2798.96. I read this bounce as a counter-trend relief rally into the broken support, not a trend reversal — momentum, volume profile, and structure all favor sellers.

The 2838-2840 area (former intraday support on Dec 1) is now the immediate resistance, with a deeper retest target at 2870-2880. I want to fade strength into that supply zone rather than chase the current mid-range price. Invalidation is a reclaim of 2900, which would put price back inside the prior consolidation and negate the breakdown — SL placed at 2908.

Targets sit at the recent reaction zone: 2748 (first), 2722 (just above the double-bottom), and 2680 as the breakdown extension. Average entry ~2855 against a 2908 stop gives roughly 2R to 3.3R across the targets — a favorable trend-following short. Conviction is moderate (0.55) because the last candle's bullish reaction shows buyers are still active near support, so I size accordingly.

## Signal

```
/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 2838 2) 2872
Target: 1) 2748/40% 2) 2722/35% 3) 2680/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 2908
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```