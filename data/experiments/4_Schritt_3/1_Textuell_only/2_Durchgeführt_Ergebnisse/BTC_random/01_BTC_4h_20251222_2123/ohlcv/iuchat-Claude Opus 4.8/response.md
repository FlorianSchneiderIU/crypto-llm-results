## Reasoning

Let me work through the 4h data to understand the current structure.

Current price: 88609.9

Key swing points from the data:

• Dec 15 00:00 high 90025, then a strong rejection/dump on Dec 15 12:00-16:00 from ~89865 down to 85147 (big bearish 4h candle, 1781 + 1650 volume). That established a local low at 85147.

• Continued weakness to Dec 16 00:00 low 85388, then recovery.

• Dec 17 12:00 had a huge wick to 90358 high but closed 87228 (massive upper wick rejection, 1809 vol) — bearish rejection at 90k.

• Dec 18 16:00 capitulation candle: open 88513, low 84485, close 84487 (1926 vol). This is the cycle low so far: 84485.

• Strong V-recovery from 84485: Dec 18 20:00 close 85514, Dec 19 00:00 close 86887, Dec 19 04:00 close 87950. Recovered well.

• Then consolidation Dec 19-21 around 87800-88300, very low volume (drifting/coiling) — volumes dropped to 155-359, indicating compression.

• Dec 22 breakout attempt: Dec 22 00:00-12:00 rallied to 90585 high (Dec 22 12:00), but then Dec 22 16:00 rejected hard from 90118 down to 87976 close 88057 (890 vol). Then Dec 22 20:00 recovered to close 88609.

So we have a clear range/structure:

• Major support / cycle low: 84485

• Secondary support: 85147 / 85388

• Mid support / consolidation base: 87600-87900 (multiple lows: 87539, 87608, 87610, 87877, 87803, 87929)

• Resistance: 90000-90585 (repeated rejections at 90025, 90358, 90585, 90118). This is a strong supply zone — three+ rejections.

Current price 88609 sits in the middle of the recent range, just below the 90k resistance after being rejected. The Dec 22 16:00 rejection from 90585/90118 is a notable bearish signal at resistance. But the close back at 88609 shows buyers defending.

Structure interpretation: We have higher lows from 84485 → recovery, consolidation building, and price holding above the 87600 support cluster. The overall short-term trend since the 84485 low is recovery/bullish, but capped firmly by 90k supply.

Range trade logic: Price is mid-range. The 90k zone is strong resistance (multiple rejections), and 87600 is strong support. A clean R-maximizing setup:

Option A — Long from support retest: Buy a dip into the 87600-87900 consolidation support, target the 89700-90000 resistance, SL below 87000 / below the structure. The recent rejection just happened at 90k so going long right at mid-range into resistance isn't ideal.

Option B — Short the resistance: Price just got rejected at 90118/90585. A short from current/slightly higher targeting the 87600 support and lower has decent R. But the trend off the 84485 low is up and consolidation is holding above support, so shorting into a rising structure is fighting momentum.

Given the bullish higher-low recovery structure and strong support cluster at 87600, I prefer a LONG mean-reversion/trend-continuation from the support zone rather than chasing mid-range. Best to set entries at the consolidation support 87900 and DCA at 87600/87000 cluster, target the 89700 and 90000 resistance.

Let me define:

• Entry 1: 88000 (near support top, just below current price — gives a pullback fill)

• Entry 2 (DCA): 87600 (consolidation base/support cluster)

• Entry 3 (DCA): 86850 (deeper support, above the 85400 area)

Targets:

• TP1: 89200 (mid-resistance, prior consolidation high area)

• TP2: 89900 (just below the 90k supply, conservative)

• TP3: 90550 (range high / supply test, partial)

Stop loss: below the 85400/85147 secondary support but that's far. Better placed below the local structure. Given DCA at 86850, an SL below the 85388 swing low gives room. Let me put SL at 85100 (below 85147 secondary support, above the 84485 cycle low so it's a tight-ish structural stop). Actually placing it just below 84485 cycle low (e.g. 84300) would be the safer structural stop but wide. Given conviction is moderate, I'll set SL at 85090 (below 85147 secondary low). If 85147 breaks, the recovery structure is invalidated and likely retests 84485.

Let me compute R quickly. Average entry weighted: if all three fill ~ (88000+87600+86850)/3 ≈ 87483. Risk to SL 85090 ≈ 2393. Reward to TP1 89200 ≈ 1717, TP2 89900 ≈ 2417, TP3 90550 ≈ 3067. Decent multi-target R.

Conviction: This is mid-range with strong overhead supply at 90k and a recent rejection. Recovery structure is constructive but not a clean breakout. I'd rate moderate conviction ~0.5.

Amount = 3% * 0.5 = 1.5%.

Direction LONG, mean-reversion from support with trend-continuation bias.

## Thought summary

On the 4h chart BTC printed a capitulation low at 84,485 (Dec 18) and has since recovered in a series of higher lows, building a tight low-volume consolidation in the 87,600–88,300 region. That 87,600 zone is a strong support cluster (repeated lows at 87,539 / 87,608 / 87,610 / 87,877). Overhead, the 90,000–90,585 area is heavy supply with three+ clear rejections (90,025, 90,358, 90,585, 90,118), the latest being the bearish Dec 22 16:00 candle that wicked to 90,118 and closed back at 88,057 before buyers defended into 88,609.

Net read: short-term structure is constructive (higher lows off 84,485, support holding) but capped by firm 90k resistance — a range/recovery, not a breakout. The R-maximizing play is a LONG on a pullback into the consolidation support rather than chasing mid-range into supply. I scale in: first entry just under spot at 88,000, DCA at the 87,600 base, and a deeper DCA at 86,850. Targets ladder back into resistance: 89,200 (mid), 89,900 (just under supply), and a final 90,550 partial at the range high. Stop sits at 85,090, below the secondary swing low of 85,147 — a break there invalidates the recovery structure and exposes the 84,485 cycle low.

Conviction is moderate (0.5): the bull case relies on support holding while overhead supply is significant, so I size the margin at 1.5%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 88000 2) 87600 3) 86850
Target: 1) 89200/40% 2) 89900/35% 3) 90550/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 85090
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```