## Reasoning

Let me analyze the BTC/USDT 4h data carefully.

Current price: 86345.6 - this represents a massive flash crash from 90365 on the previous candle. The current 4h candle shows: open 90360.6, high 90424.1, low 86172.8, close 86345.6 with volume 2755 (highest in recent memory). That's a ~4.5% drop in a single 4h candle.

Looking at the larger picture (chart_full_max7500):

• BTC has been in a clear downtrend since late October from 116k highs

• Made a major low around 81500 on Nov 21-22

• Bounced to 93105 high on Nov 28

• Now slammed back down to 86172

Recent 4h structure:

• The bounce from 84252 (Nov 22 low) to 93105 (Nov 28 high) was a corrective rally

• Price was making higher highs/higher lows from Nov 22 to Nov 28

• Then Nov 28-30 showed consolidation around 90500-91500

• Nov 30 16:00 had bullish doji/spinning top at the consolidation lows around 90170

• Then this massive flash crash candle just broke everything

Key levels:

• Fib 100% (Low): 84252.2 - critical support

• Fib 78.6%: 86146.8 - we just touched this (low was 86172.8)

• Previous swing low: 84252.2

• Bullish OB: 85776-87671 (we are in this zone)

• Bearish OB: 86106-92541 (massive bearish OB just got reclaimed bearish)

Indicators on the crash candle:

• RSI6: 10.78 (extremely oversold)

• RSI12: 24.5 (oversold)

• RSI24: 37.5

• MACD just crossed below signal

• MACD histogram: -434 (sharp turn)

• ATR14 jumped from 950 to 1186

• Volume: 2755 (massive spike, ~3x average)

This is a clear panic capitulation candle. The question is: do we long the bounce or short continuation?

Arguments for LONG (mean reversion):

• RSI6 at 10.78 is extremely oversold

• Touched 78.6% fib retracement at 86146

• Inside bullish order block (85776-87671)

• Strong support at previous low 84252

• High volume capitulation candle often marks short-term bottom

• Distance from EMAs is extreme (price 86345 vs EMA50 90013, ~4% below)

Arguments for SHORT (trend continuation):

• Just broke major support structure

• Broke below all EMAs aggressively

• The larger trend on daily/weekly is down

• MACD just flipped negative with momentum

• 78.6% fib is the last fib level before full retest of low

The flash crash with extreme oversold + at strong fib/OB support typically gets a relief bounce. But shorting into a knife seems risky and longing into a falling knife also risky.

Strategy: I'll go with a mean reversion LONG setup. The setup:

• Entry near current price 86345 (already at 78.6% fib + bullish OB)

• DCA entry lower around 85000 (between 78.6% and 100% fib)

• Possible second DCA at 84300 (just above swing low)

• Stop loss below 84252 swing low - maybe 83800

• Targets: bounce back into the bearish OB area
T1: 87600 (top of bullish OB / quick relief bounce)
T2: 88700 (50% fib)
T3: 89700 (38.2% fib)
T4: 90400 (broken support retest)

• T1: 87600 (top of bullish OB / quick relief bounce)

• T2: 88700 (50% fib)

• T3: 89700 (38.2% fib)

• T4: 90400 (broken support retest)

• T1: 87600 (top of bullish OB / quick relief bounce)

• T2: 88700 (50% fib)

• T3: 89700 (38.2% fib)

• T4: 90400 (broken support retest)

Risk: from entry 86345 to SL 83800 = 2545 points (~2.9%)
Reward T1 87600 = 1255 points (~0.5R)
Reward T2 88700 = 2355 points (~0.93R)
Reward T3 89700 = 3355 points (~1.3R)

With DCA at 85000 average entry would be ~85672
Risk to 83800: 1872
Reward to 88700: 3028 (1.6R)

This is reasonable. Conviction is moderate - 0.55 - because catching falling knives is risky but the setup has solid confluence (extreme RSI, fib level, OB, prior swing low nearby for SL).

Amount = 3% * 0.55 = 1.65%

## Thought summary

BTC just printed a violent capitulation candle on the 4h, dropping from 90365 to 86172 (low) on the highest volume bar in the dataset (2755 vs avg ~1200). This wiped out the entire Nov 22-28 rally structure in one bar. Price is currently 86345, sitting right at the 78.6% Fibonacci retracement of the recent 84252-93105 swing (fib 78.6 = 86146).

Bearish context: The macro structure remains down since late Oct (rejected from 116k), MACD just bearish-crossed on the 4h with a sharp histogram flip to -434, and price is now ~4% below EMA50 (90013) - all EMAs lost.

Bullish reversal confluence at current zone:

• RSI6 at 10.78 (extreme oversold), RSI12 at 24.5

• Price tagged 78.6% fib (86146) and held the bullish order block 85776-87671

• Prior swing low at 84252 only ~2.4% below as a hard floor

• Capitulation volume spike typically precedes mean reversion bounces

Strategy: scale-in mean-reversion LONG targeting a bounce back into the broken structure / bearish OB. First entry near current price inside the bullish OB, DCA lower toward the 88.6%/golden-pocket extension area at ~85000, and a deeper DCA just above the swing low. SL placed below the Nov 22 swing low at 83800 to invalidate the entire reversal thesis.

Targets ladder back into supply: T1 87600 (top of bullish OB - quick relief), T2 88680 (50% fib), T3 89720 (38.2% fib / bearish OB midpoint), T4 90400 (broken support retest / EMA50 reclaim attempt). BE activates after T2 fills since T1 is too close to be a reliable invalidation point.

Conviction is moderate (0.55) - the setup has strong technical confluence for a bounce, but catching a knife in a confirmed macro downtrend carries elevated risk. Sizing scaled accordingly to ~1.65%.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: LONG
Entry: 1) 86400 2) 85200 3) 84400
Target: 1) 87600/25% 2) 88680/30% 3) 89720/25% 4) 90400/20%
Trigger-BE-Target: 2
Moving-Stop-Loss: 0
SL: 83800
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```