## Reasoning

Let me analyze the 4h ETH/USDT data.

Big picture trend:

• Strong rally from ~2096 (Mar 15) to peak 2385.96 (Mar 16 20:00). That's a powerful impulse leg up.

• After topping ~2385, price rolled over. Distribution around 2320-2350 from Mar 17.

• Then a sharp breakdown began Mar 18: 2350 → 2170 (Mar 18 12:00, huge red candle with vol 43014).

• Continued down: 2143 low (Mar 19 04:00), then 2099 low (Mar 19 12:00, vol 42723).

• Bounce attempt to ~2176, but failed. Consolidation 2117-2167 Mar 20.

• Brief stabilization Mar 21 (low volume, tight range 2142-2168).

• Then another breakdown Mar 21 20:00: 2156 → 2070 (vol jump). Mar 22 00:00 wicked down to 2050 then closed 2113.

• Continued grinding down: 2070, 2082, 2063, 2053, 2052, current 2044.87.

Current structure: Clear downtrend on 4h. Lower highs, lower lows. Price is making fresh lows around 2022-2044. The last candle closed 2044.87, near recent lows. The Mar 22 04:00 low was 2050, Mar 23 04:00 wicked 2022.94.

Key levels:

• Resistance: 2070-2096 (broken support now resistance), 2117-2135, then 2155-2167.

• Support: 2050 area (tested multiple times), 2022-2025 (recent wick lows), then psychological 2000.

• The Mar 22 00:00 wick low was 2050.04, Mar 23 04:00 low 2022.94. So 2020-2025 is the immediate support being tested.

Momentum: Strongly bearish. Series of lower lows. Each bounce gets sold. Volume rising on down moves (distribution/markdown). No bullish divergence clearly evident; price grinding lower with sustained selling.

Strategy decision:
The trend is clearly down. Trend-following short is the higher-probability play. However, current price 2044.87 is already near support 2022-2025, slightly extended to the downside short-term. Entering a fresh short right at support is risky (could bounce).

Better approach: short on a retrace into resistance. The broken level 2070-2096 is now resistance. A bounce to 2070-2095 offers a good short entry with stop above the 2117-2135 structure. Targets: prior lows 2022, then 2000, then extension toward 1960-1950.

Let me set up:

• Entry 1: 2063 (just above current, catches a small bounce)

• Entry 2 (DCA): 2092 (into broken support/resistance zone)

• Entry 3 (DCA): 2118 (deeper into structure resistance)

Actually current price is 2044.87. A scaled short:

• Entry 1: 2058

• Entry 2: 2085

• Entry 3: 2115

Stop loss: above the Mar 21 consolidation and 2155-2167 resistance. Place SL at 2170 (above the 2167 swing and the breakdown candle origin ~2156). 2170 gives room above the structure. Actually the major lower high was 2233 (Mar 19). But for a tight trend short, place SL above 2168/2170 — the level that, if reclaimed, invalidates the immediate downtrend continuation. I'll use 2172.

Targets (downside):

• TP1: 2025 (recent wick low / immediate support)

• TP2: 2000 (psychological round number)

• TP3: 1965 (measured move extension below 2000)

• TP4: 1925

Let me check R:R. Average entry roughly (2058+2085+2115)/3 ≈ 2086. SL 2172 → risk ≈ 86. TP1 2025 → +61, TP2 2000 → +86, TP3 1965 → +121. Reasonable. From the avg entry the reward to TP2 ≈ 1:1, TP3 ≈ 1.4:1. With multiple scaled entries the effective fill could be better.

Given strong downtrend, conviction moderate-high. But price already at support — the immediate continuation needs a break of 2022. There's risk of a bounce first. I'll set conviction 0.6.

Amount = 3% * 0.6 = 1.8%.

Trigger-BE-Target: 2 (activate breakeven after second target since first entries scaled).

This is a favorable trend-following short setup.

## Thought summary

ETH/USDT on the 4h is in a clear, mature downtrend. After the impulsive rally peaking at 2385.96 (Mar 16), price rolled over and broke down hard on Mar 18 (the 2270→2170 candle on heavy volume of 43k). Since then we have a textbook markdown: lower highs (2385 → 2233 → 2167) and lower lows (2099 → 2050 → 2022.94). Each relief bounce has been sold, and down-legs carry rising volume — classic distribution/markdown behavior, bearish across the swing timeframe.

Current price 2044.87 sits just above the immediate support shelf at 2022-2025 (recent wick lows) with the round 2000 below it. The broken support band 2070-2096 now acts as resistance, with stronger supply at 2117-2135 and 2155-2167.

Because price is already pressed against support, I avoid chasing a market short at the lows. Instead I scale shorts into the bounce: first fill near 2058, DCA at 2085 (into the broken-support/resistance flip), and a final DCA at 2115 into the 2117-2135 supply pocket. This gives a better average and aligns entries with resistance rather than buying the breakdown extension.

Stop is placed at 2172, just above the 2155-2167 swing structure — a reclaim there would invalidate the immediate downtrend continuation. Targets step down through the live support levels: 2025 (recent wicks), 2000 (psychological), 1965 (measured extension), and 1925 for the runner.

Bias: bearish trend-following continuation. Conviction moderate (0.6) given price is near support short-term and could bounce before resuming lower — the scaled entries are designed precisely to handle that bounce. Amount = 3% × 0.6 = 1.8%.

## Signal

```
/place MT
Coin: #ETH/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 2058 2) 2085 3) 2115
Target: 1) 2025/30% 2) 2000/30% 3) 1965/25% 4) 1925/15%
Trigger-BE-Target: 2
Moving-Stop-Loss: 0
SL: 2172
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```