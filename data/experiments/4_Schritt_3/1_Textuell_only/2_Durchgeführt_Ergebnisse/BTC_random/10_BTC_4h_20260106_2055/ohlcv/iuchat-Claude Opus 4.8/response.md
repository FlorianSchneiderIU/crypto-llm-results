## Reasoning

Let me analyze the 4h BTC/USDT data.

Trend structure:
The data starts around 87,357 (Dec 29) and climbs steadily to current 93,748 (Jan 6). This is a clear uptrend over the past week. Let me trace the swing structure:

• Dec 29-31: consolidation/base around 87,000-89,000

• Jan 1-2: breakout begins, push to 90,957 high

• Jan 3-4: continuation, higher lows (89,327, 90,013, 90,633), push to 91,807

• Jan 5: strong impulsive candle, gap up from 91,539 to 93,384 high, then continued to 94,798 high (Jan 5 20:00)

• Jan 5-6: topping action. High of 94,798, then pullback.

Recent price action (the key part):

• Jan 5 16:00: high 94,509, close 94,313 (strong)

• Jan 5 20:00: high 94,798 (the local top), close 93,880 — rejection wick

• Jan 6 00:00: 93,768 close

• Jan 6 04:00: dip to 93,146, close 93,252

• Jan 6 08:00: recovery 93,840

• Jan 6 12:00: high 94,445, close 93,641 — failed to make new high, rejected at 94,445

• Jan 6 16:00: BIG bearish candle — open 93,641, high 93,772, LOW 91,275, close 92,106. This is a massive 2,500-point wick down / sharp selloff. Volume 2,052 (high).

• Jan 6 20:00: open 92,104, high 93,842, LOW 92,098, close 93,748 — strong recovery candle, regained almost all losses. Volume 1,381.

So the most recent action: a sharp flush down to 91,275 then a V-shaped recovery back to 93,748. The recovery candle shows buyers stepped in aggressively at the 91,275 area.

Interpretation:
The overall trend is bullish. We have a local top double-rejection at 94,798/94,445 (resistance zone ~94,500-94,800). Below, there's a strong support that just got defended at 91,275 (today's flush low). The 90,633-91,189 area is also prior structure support (Jan 4 lows).

Current price 93,748 is in the middle of the recent range (91,275 - 94,798).

The V-recovery is bullish — it reclaimed the 92,500-93,000 zone. But we're approaching resistance again at 94,445/94,800. RSI-wise after a big run from 87k to 94.8k there's some exhaustion (double top rejection).

Strategy choice:
Given the strong uptrend but immediate overhead resistance at 94,500-94,800, chasing a long right at 93,748 into resistance has poor R:R. Better setup: a long on a pullback toward support (mean reversion within uptrend / buy-the-dip), with entries staggered toward the defended demand zone.

The flush low at 91,275 was strongly bought. A pullback to 92,500-93,000 would offer a better entry. Place primary entry slightly below current, with DCA toward the 92,000 area and a deeper DCA near the defended low. Stop below the flush low at ~90,900 (below 91,275 swing low to avoid wick stops).

Entries:

• Entry 1: 93,100 (minor pullback, near Jan 5/6 mid-range)

• Entry 2: 92,300 (deeper, near earlier intraday lows)

• Entry 3: 91,500 (just above the defended flush low)

Targets (longing in uptrend):

• TP1: 94,400 (just below first resistance) — take meaningful chunk

• TP2: 94,790 (the local top)

• TP3: 95,800 (breakout extension / measured move above prior high)

Stop loss: below flush low 91,275 → 90,750.

Let me check R:R. Average entry if all fill ≈ (93,100+92,300+91,500)/3 = 92,300. If only entry 1 fills at 93,100: risk = 93,100-90,750 = 2,350. TP1 reward = 94,400-93,100 = 1,300 (~0.55R), TP2 = 1,690 (~0.72R), TP3 = 2,700 (~1.15R). R:R is modest on entry 1 alone but improves with DCA fills. Blended entry 92,300: risk 1,550, TP1 reward 2,100 (1.35R), TP2 2,490 (1.6R), TP3 3,500 (2.25R). Decent.

The setup is reasonable but resistance is close overhead, capping upside. Conviction moderate, ~0.55. Amount = 3% * 0.55 ≈ 1.65%.

Trigger-BE-Target: 1 (activate breakeven after first target since we're near resistance, protect the position).

Direction: LONG with the trend, buying the defended dip.

## Thought summary

BTC/USDT 4h is in a clear uptrend off the 87,000 base (Dec 29), with consistent higher highs and higher lows up to a local top of 94,798 (Jan 5 20:00). The trend is structurally bullish.

However, the past 24h show topping/distribution signals at the highs: a double rejection at 94,798 and 94,445, followed by a sharp high-volume flush on the Jan 6 16:00 candle that wicked down to 91,275 (open 93,641 → low 91,275, vol 2,052). Critically, the very next candle (Jan 6 20:00) was a strong V-shaped recovery — open 92,104, close 93,748 — reclaiming nearly the entire flush. That tells me the 91,275-92,000 zone is a strongly defended demand area, and dip-buyers are in control. Bullish for the immediate bias.

The conflict: price is back at 93,748, just under firm overhead resistance at 94,445-94,800. Chasing a long here into resistance offers poor R:R. The higher-probability play is a trend-following buy-the-dip: stagger long entries back toward the defended demand zone rather than at the highs. I place entries at 93,100 (shallow), 92,300 (mid), and 91,500 (just above the flush low). Stop sits below the defended flush low at 90,750 to avoid wick-outs.

Targets are layered into the resistance and breakout: TP1 94,400 (under first resistance, take the bulk), TP2 94,790 (the local top), TP3 95,800 (measured breakout extension). Breakeven activates after TP1 since resistance is close overhead and I want to protect against a failed breakout.

Conviction is moderate (0.55) — trend supports longs and demand is defended, but near-term overhead resistance and topping wicks cap conviction. Amount sized accordingly at ~1.65%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 93100 2) 92300 3) 91500
Target: 1) 94400/50% 2) 94790/25% 3) 95800/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 90750
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```