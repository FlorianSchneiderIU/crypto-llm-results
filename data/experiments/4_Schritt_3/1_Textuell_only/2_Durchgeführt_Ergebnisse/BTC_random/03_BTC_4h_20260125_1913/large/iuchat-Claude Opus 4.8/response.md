## Reasoning

Let me work through the data carefully.

Current price: 86493.7. The latest candle (2026-01-25 16:00) opened 88453.9, high 88453.9, low 86196.3, close 86493.7. This is a massive bearish candle — a ~2200 point drop on huge volume (1866 vs prior ~400). This is a strong breakdown candle.

Trend context:

• The 4h chart shows a clear downtrend from the swing high of ~95645 on Jan 17 down to current 86493. That's a ~9.6% decline over about a week.

• SMA25 (89351), SMA50 (90965), SMA200 (90757) all above price. Price is well below all major MAs. Bearish alignment: price < ema5 (87993) < ema12 (88696) < ema26 (89459) < ema50 (90466). Full bearish stack.

• MACD: -762.8, signal -635.6, histogram -127.2. MACD just crossed back below signal (histogram turned negative again after a brief recovery period). Momentum re-accelerating to downside.

• RSI6: 6.9 (extremely oversold), RSI12: 20.2, RSI24: 30.5. Deeply oversold on short term.

Between Jan 22-24 there was a consolidation / minor recovery attempt around 89000-90000 (bullish engulfing Jan 23, several spinning tops/dojis). But that failed and price broke down hard on Jan 25.

Key levels:

• Strong resistance rejection noted at 88175 (1.9% rejection).

• Bearish order blocks: 88135-89321 and 88135-89090. These act as resistance now.

• Fib retracement from swing high 95645.8 to swing low 86196.3. Current price 86493 is near the 100% (low). Fib 23.6% = 93415, 38.2% = 92036, 50% = 90921, 61.8% = 89806, 78.6% = 88218.

The price just made a fresh low at 86196.3 and closed at 86493.7. RSI6 at 6.9 is extremely oversold which often precedes a bounce. But the trend is firmly down and momentum is accelerating.

Two approaches:

• Short the trend (trend following) — but price is at a fresh low, extremely oversold (RSI6=6.9), risk of a sharp bounce/short squeeze. Entering short right at the low after a 2200pt candle is poor R:R; you'd be chasing.

• Mean reversion long — extremely oversold RSI, price at fib 100% / fresh low, near the Dec 24 lower BB touch region (~86420-86489). This is actually a notable historical support zone (Dec 23-24 wicks touched 86420-86602). The current low 86196 slightly undercut it. A bounce play targeting the bearish OB / 88175 resistance could work.

Given RSI6 at 6.9 (capitulation) and price hitting a confluence support (Dec low region ~86420, fib 100% 86196), a mean reversion long bounce is the higher-probability tactical setup. The trend is down so I keep it tactical with conservative targets into resistance and a tight-ish stop below the swing low.

But the breakdown candle on heavy volume is dangerous — this could continue lower. Conviction for a counter-trend long should be moderate, not high.

Let me design the mean reversion long:

• Entry 1: near current price, slightly below to catch a wick — 86200 (near the low/fib100). Actually current price is 86493. I'll place entry 1 around 86300 and a DCA lower around 85400 (below the swing low to catch capitulation wick).

• Actually for a bounce, I want entries at/just below current. Entry 1: 86300, Entry 2 (DCA): 85300.

• Targets: first bounce target into the broken support / EMA5 region ~87800, then the bearish OB lower edge / 88175 resistance ~88150, then 89000 (ema26/OB top).

• Stop loss: below DCA. Swing low 86196; if I DCA at 85300, stop must be below. ATR14 = 849. A capitulation could extend. Place SL around 84300 (below DCA by ~1000, below swing low by ~1900).

Let me check R:R. Avg entry if both fill: (86300+85300)/2 = 85800.

• TP1 87800: +2000 from avg

• TP2 88150: +2350

• TP3 89000: +3200
SL 84300: -1500 from avg.
Risk ~1500, first meaningful reward 2000+. With most weight on TP1/TP2, R is acceptable (~1.3-2.1). Counter-trend so winrate of the bounce is decent given extreme oversold, but trend risk caps conviction.

Conviction: counter-trend trade against a strong, accelerating downtrend, but with extreme oversold and support confluence. I'll set conviction ~0.45. Amount = 3% * 0.45 = 1.35%.

Trigger-BE-Target: after TP1 (move to BE quickly given counter-trend). Set to 1.

Let me weight targets: TP1 50%, TP2 30%, TP3 20%.

Final SL = 84300.

Direction: LONG (mean reversion bounce).

This is a tactical counter-trend scalp; I'll be explicit about that.

## Thought summary

Context (4h BTC/USDT): Price is in a clean, accelerating downtrend from the 95.6k swing high (Jan 17) to a fresh low of 86,196 printed on the latest candle. Full bearish MA stack (price < EMA5 87,994 < EMA12 < EMA26 < EMA50; SMA25/50/200 all overhead at 89.3k–91k). MACD just rolled back below signal (hist -127), so trend momentum is re-accelerating down — this is structurally bearish.

However, the latest candle is a capitulation bar: ~2,200pt drop on a volume spike (1,866 vs ~400 prior), driving RSI6 to 6.9 (extreme washout) and RSI12 to 20. Price has dropped into a confluence support zone: the Fib 100% extension (swing low 86,196) and the December support pocket (86,420–86,600 where multiple lower-BB wicks held). Extreme oversold + confluence support is a classic setup for a sharp mean-reversion bounce / short squeeze.

I'm not shorting here: entering short into a fresh low with RSI6 at 6.9 right after a 2.2k red candle is chasing with poor R. Instead I take a tactical counter-trend LONG bounce, kept conservative because the dominant trend is down.

Plan: Buy the washout near 86.3k with a DCA into a capitulation wick at 85.3k. Targets are into overhead supply: first the reclaim of broken support/EMA5 (~87.8k), then the strong rejection zone / lower edge of the bearish order block at ~88.15k, then the 89k order-block top. Stop sits below the swing low and DCA at 84,300 (~1x ATR below DCA) to survive a final flush but cut if the breakdown extends. Breakeven activated after TP1 since this is counter-trend. Conviction moderate (0.45) — bounce probability is good but it fights the trend, hence reduced size (~1.35%).

## Signal

/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 86300 2) 85300
Target: 1) 87800/50% 2) 88150/30% 3) 89000/20%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 84300
Amount: 1.35%
Confirmation: 0
Force Open: 0
Conviction: 0.45