## Reasoning

Let me work through the DOGE/USDT data.

Current price: 0.12294

Let me trace the trend. The data starts around Dec 19 with prices in the 0.129-0.135 range. Looking at the high made on Dec 22 12:00 at 0.135350 (close 0.134410), this is the local swing high of the dataset. After that, the price has been in a steady, persistent downtrend:

• Dec 22 high ~0.1354

• Dec 23: dropping to 0.129-0.131

• Dec 24: 0.127-0.128

• Dec 25: dropped to 0.1230 low (the 20:00 candle dumped from 0.12715 to 0.12300, big red bar with volume 7.3M)

• Dec 26: recovered to 0.1275 then dumped again to 0.12130 low (12:00 candle big red, 11.5M volume), continuing lower to 0.12067 low

• Dec 27: consolidating in a tight range 0.1220-0.1234, very low volume (1.8M-5.2M)

So the structure is clearly bearish — lower highs and lower lows over the past several days. The macro 4h trend is down.

Recent action: After the Dec 26 lows around 0.1207-0.1213, price has stabilized into a tight consolidation around 0.122-0.123 with declining volume. Current price 0.12294 is in the middle of that consolidation.

Key levels:

• Resistance: 0.1234 (consolidation top / Dec 27 highs), then 0.1254-0.1256 (Dec 26 supply), then 0.1276 (Dec 25 area).

• Support: 0.1207-0.1213 (recent Dec 26 lows), then 0.1230 (Dec 25 spike low), then psychological 0.1200.

The recent consolidation is very tight (0.1220-0.1234) on declining volume right above the recent lows. This is a bear-flag-like consolidation after an impulsive move down. In a downtrend, this typically resolves to the downside (continuation). The low-volume drift up/sideways after a high-volume sell-off favors a short continuation.

Strategy choice: Trend following / short continuation. The dominant trend is bearish. I'll look for a short. Given price is mid-range, I'd prefer to short on a small bounce into resistance for better R, with the primary entry near current price and a DCA higher into the 0.1234 resistance / 0.1245 area.

Entry plan (SHORT):

• Entry 1: 0.1232 (top of consolidation / near resistance) — slightly above current price, to catch a bounce.

• Entry 2 (DCA): 0.1248 (into the Dec 26 supply zone 0.1254)
Actually current price is 0.12294. If I set entry at 0.1232, it's a limit just above. Good for a fade of the consolidation top.

Stop loss: Above the structure. The relevant invalidation is a break back above 0.1254-0.1256 supply (Dec 26 open area) and reclaim. I'll place SL above 0.1258, say 0.1262. That invalidates the bear continuation thesis (reclaiming lost supply).

Targets (downside):

• TP1: 0.1213 (recent low)

• TP2: 0.1200 (psychological + just under recent low 0.12067)

• TP3: 0.1185 (measured move extension)

• TP4: 0.1170

Let me check R. Average entry ~ (0.1232 + 0.1248)/2 = 0.1240. SL 0.1262. Risk = 0.0022.

• TP1 0.1213: reward 0.0027 → ~1.2R

• TP2 0.1200: 0.0040 → 1.8R

• TP3 0.1185: 0.0055 → 2.5R

• TP4 0.1170: 0.0070 → 3.2R

Decent R. The setup is a reasonable trend continuation short. Winrate moderate because consolidations can break either way, but the macro downtrend, declining bounce volume, and lower-high structure favor the short. Conviction ~0.6.

Amount = 3% * 0.6 = 1.8%.

Let me weight targets: more on the nearer, achievable targets. TP1 30%, TP2 30%, TP3 25%, TP4 15%.

Trigger-BE-Target: 1 (move to BE after TP1 hit, sensible given chop risk).

## Thought summary

DOGE/USDT is in a clear 4h downtrend. The dataset swing high was 0.1354 (Dec 22), and since then price has printed consistent lower highs and lower lows, dumping through 0.130, 0.128, and 0.125 with high-volume red candles (notably the Dec 25 20:00 and Dec 26 12:00 sell-offs). This is bearish structure on the 4h.

Right now price sits at 0.12294, locked in a tight, low-volume consolidation between roughly 0.1220 and 0.1234, sitting just above the recent Dec 26 lows (0.1207–0.1213). The contracting range on fading volume directly above a swing low, after an impulsive drop, reads as a bear-flag / distribution — in a downtrend this typically resolves lower (continuation).

Plan: short the bounce into the consolidation top. Primary entry at 0.1232 (range top/resistance), DCA higher at 0.1248 into the Dec 26 supply zone (~0.1254). Invalidation is a reclaim of that lost supply, so the stop sits above 0.1262 (a clean break/reclaim of 0.1254–0.1256 kills the continuation thesis).

Targets stack down the path of least resistance: 0.1213 (recent low), 0.1200 (psychological + just under 0.12067 low), 0.1185 (measured move) and 0.1170 (extension). Average entry ~0.1240 vs ~0.1262 stop gives ~0.0022 risk against 1.2R–3.2R to the targets — a favorable continuation setup. Bullish risk: a strong reclaim of 0.1254 would flip the short bias, which is exactly where the stop is. Conviction moderate (0.6) given consolidation can break either way; sizing 1.8%. BE activated after TP1.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.1232 2) 0.1248
Target: 1) 0.1213/30% 2) 0.1200/30% 3) 0.1185/25% 4) 0.1170/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1262
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```