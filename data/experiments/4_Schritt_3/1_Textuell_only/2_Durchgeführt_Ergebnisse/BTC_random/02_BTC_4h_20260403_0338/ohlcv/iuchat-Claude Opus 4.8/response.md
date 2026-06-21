## Reasoning

Let me analyze the 4h BTC/USDT data.

Current price: 66592.6

Let me trace the structure:

• Started high around 71593 (Mar 25), then a sustained downtrend to a low of 64997 (Mar 29 20:00).

• From that 64997 low, strong reversal: 67176 → 67628 → 67679 (push up to 68180), then pullback to 66237, then rally again to 68403 (Mar 31), pullback, then strong push to 68584 → 69323 (Apr 1 04:00 high). That's the local swing high ~69323.

• After 69323, rejection and decline: 68923 → 68163 → dump to 66500 (Apr 2 00:00) → 66160 low → recovery to 67431 → now drifting down to 66592.

So recent range: high ~69323 (Apr 1), low ~64997 (Mar 29) and ~66160 (Apr 2).

Current price 66592 sits in the lower-middle of the recent range. The latest candles show: Apr 2 16:00 high 67431, then fading: 66978 → 66906 → current 66592 with a low of 66279 in the last candle.

Key levels:

• Support: 66160 (Apr 2 low), 65722, then 64997 (swing low Mar 29).

• Resistance: 67431 (recent), 68403/68584, 69323 (swing high).

Structure read: The bigger picture from Mar 25 was a downtrend from 71k to 65k. Then a recovery bounce that topped at 69323 and is now rolling over again. The Apr 2 dump from 68160 to 66160 (~2000 points) was strong and broke the uptrend from the 64997 low. Currently we're seeing a weak bounce that's already fading (lower highs: 67431 then back to 66592).

This looks like a corrective bounce within a renewed downleg. Price is below the 67431-68k area. The momentum on the latest candles is downward (66978 → 66906 → 66592, last candle closing near low after touching 66279).

Two plausible setups:

• SHORT a retest of resistance ~67000-67400, targeting the 66160/65722/64997 support cluster. This aligns with the bearish rejection from 69323 and the failure to reclaim 68k.

• LONG a bounce off 66160 support. But the structure is weakening and there's no strong reversal signal yet at support — risky.

I favor the SHORT for better R:R. We're at 66592. A short entry zone: enter near current price 66700 and add on a retest to 67100-67400 (the resistance/supply that capped the recent bounce).

Entry 1: 66700 (near market, into weakness)
Entry 2 (DCA): 67150
Entry 3 (DCA): 67430 (the recent high cap)

Average improves if it retraces. Stop loss above the 68k structure / above last meaningful swing — let's place SL above 68180 (the Mar 30 high and an intermediate cap), say 68250. Actually the recent rejection was from 69323 but that's far. A tighter SL above 67431 high + buffer is risky because price could wick. Given DCA up to 67430, SL needs room above. Place SL at 67950 (above the 67431 high with buffer, below 68k). Hmm but Apr 1 traded 68955-69323. If we DCA at 67430 and SL 67950 that's tight ~520 points risk from last entry. Given the strong supply above, 67950 is reasonable — a break back above 68k would invalidate the bearish thesis (reclaim of broken structure).

Let me set SL = 68050.

Targets:

• TP1: 66160 (Apr 2 low) — first support, take majority.

• TP2: 65722 — next support.

• TP3: 65000 — swing low retest.

Let me compute R:R using average entry. If only entry 1 fills (66700): risk to 68050 = 1350. Reward to 66160 = 540, to 65722 = 978, to 65000 = 1700. TP1 is small R. With DCA the average entry rises improving R for the lower targets.

Average if all 3 fill: (66700+67150+67430)/3 = 67093. Risk to SL 68050 = 957. TP1 66160 = 933 (≈1R), TP2 65722 = 1371 (1.4R), TP3 65000 = 2093 (2.2R).

This is a reasonable mean-reversion/trend-continuation short. Conviction moderate — the bounce is fading but BTC near support could also bounce. I'll set conviction 0.5. Amount = 3% * 0.5 = 1.5%.

Direction SHORT. Trigger-BE after TP1 (target 1). Distribute: TP1 40%, TP2 30%, TP3 30%.

## Thought summary

On the 4h chart, BTC topped at 71.6k (Mar 25) and sold off into a 64997 swing low (Mar 29). The subsequent recovery bounce capped exactly at 69323 (Apr 1) and then rolled over hard — the Apr 2 candle dumped ~2000 points from 68160 to 66160, breaking the rising structure off the 64997 low. That's a bearish lower-high / failed-recovery print.

Since then price is putting in a weak, fading bounce: 67431 → 66978 → 66906 → current 66592, with the last candle closing near its low after tapping 66279. Lower highs into a broken support tell me the path of least resistance is back down toward the 66160 / 65722 / 64997 support cluster.

Strategy: trend-continuation SHORT. I scale in near the current price and add into the 67100–67430 supply that just rejected price. Stop sits at 68050, above the recent 67431 high and below the 68k structure — a reclaim of 68k would invalidate the bearish read. Targets are the obvious support shelf below: 66160 (first), 65722, and the 65000 swing-low retest. With the full DCA average (~67093) this gives roughly 1R, 1.4R and 2.2R respectively.

Conviction is moderate (0.5) — the bounce is clearly fading, but price is already near the first support, so I'm sizing accordingly at 1.5%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 66700 2) 67150 3) 67430
Target: 1) 66160/40% 2) 65722/30% 3) 65000/30%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 68050
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```