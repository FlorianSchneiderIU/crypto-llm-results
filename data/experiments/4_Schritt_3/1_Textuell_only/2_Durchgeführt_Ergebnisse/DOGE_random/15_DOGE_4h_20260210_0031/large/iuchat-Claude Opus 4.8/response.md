## Reasoning

Let me work through the DOGE/USDT 4h data.

Current price: 0.09487

Big picture: SMA200 at 0.1224, SMA50 at 0.1000, SMA25 at 0.0961. Price is below all major MAs — clearly in a downtrend on higher timeframe. The crash from ~0.110 to 0.0799 low on Feb 5-6 was sharp (big volume spike 92.7M on the 0.0799 low candle — capitulation low). Since then we had a bounce to ~0.099 (Feb 7-8) and now we're rolling back down.

Recent action: After the bounce high of 0.099 (Feb 7-8), price has been fading. Last several candles: 0.0975 → 0.0972 → 0.0961 → 0.09600 → 0.09487 (current). Lower highs and now lower closes. EMA5 (0.09548) is below EMA12 (0.09596), and price is below both. MACD histogram is positive but shrinking (0.000147, declining from 0.000198) — momentum rolling over. MACD still negative (-0.001216). RSI6 at 41, RSI12 at 43, RSI24 at 42 — neutral-to-weak, pointing down.

Fibonacci (swing high 0.11055, low 0.0799):

• 50% = 0.095225 — price just rejected from here area (bounce stalled near 0.099 = around the 61.8% retr... wait, 38.2% = 0.09884, that's where the bounce topped). Bounce topped at 38.2% Fib (0.09884) — classic bearish retracement, failed to even reach 50%. Now price below 50% (0.095225) heading toward 61.8% (0.0916) and the recent structure.

Candle patterns: Feb 9 20:00 spinning_top bearish, Feb 9 04:00 bearish engulfing. Recent bias bearish.

Support/Resistance: Strong support rejection at 0.10 noted (resistance overhead at 0.10). Pivot lows at 0.0951 and 0.0962. We just broke below the 0.0951 pivot low (current 0.09487). That's a bearish structure break — failing the recent range lows.

Bearish order blocks overhead at 0.0974-0.1048 etc. — supply zones above.

So the setup: HTF downtrend, bounce rejected at 38.2% Fib + below all MAs, momentum rolling over, just broke a minor pivot low. This favors a SHORT / trend continuation.

However, capitulation low at 0.0799 with huge volume means there's some demand below. The 61.8% Fib at 0.0916 and 78.6% at 0.08646 are downside targets. ATR14 ~0.00282.

Short plan:

• Entry near current 0.09487, with a DCA higher into the breakdown retest / Fib 50% zone (0.0952) and toward 0.0962 pivot.

• Actually for a short, DCA should be at higher prices (better entries). Entry 1) at market-ish 0.0949, 2) 0.0962 (pivot low retest as resistance), 3) 0.0975 (into the OB).

• Targets to downside: 0.0916 (61.8% Fib), 0.0900 (psych + 0.10 was support, 0.09 round), 0.08646 (78.6%), 0.0825/0.0799 (capitulation low).

• Stop loss: above the bounce high / above the 38.2% Fib and pivot highs ~0.099. A clean invalidation is above 0.0995-0.1001. Use ~0.1001 (above 0.099 pivot high cluster and the 0.10 rejection).

Let me set SL = 0.1002.

Risk from avg entry. Entries 0.0949/0.0962/0.0975, avg ≈ 0.09620. SL 0.1002 → risk ~0.004 (~4.2%). First target 0.0916 from avg gives ~0.0046, decent. To 0.0865 from avg = ~0.0097, R ~2.4. Good R.

Conviction: Trend-aligned short with structure break, momentum rollover, Fib rejection. But it's after a sharp drop and near capitulation, so bounce risk exists. Moderate conviction ~0.6.

Amount = 3% * 0.6 = 1.8%.

Let me set targets with percentages:

• TP1 0.0917 (61.8% Fib) 40%

• TP2 0.0900 (round/structure) 25%

• TP3 0.0865 (78.6% Fib) 20%

• TP4 0.0825 (toward capitulation low) 15%

Trigger-BE-Target: 1 (move to BE after TP1).

## Thought summary

DOGE/USDT is in a clear higher-timeframe downtrend: price (0.09487) sits below SMA25 (0.0961), SMA50 (0.1000) and SMA200 (0.1224). The sharp Feb 5-6 sell-off bottomed at 0.0799 on a massive 92.7M volume capitulation candle, then produced a corrective bounce that stalled at 0.0988 — exactly the 38.2% Fibonacci retracement of the 0.11055→0.0799 swing. Failing to even reclaim the 50% level (0.0952) is a textbook bearish retracement.

Momentum confirms the rollover: on 4h the MACD histogram is shrinking (0.00015, fading from 0.0002) while MACD remains negative, EMA5 (0.0955) has crossed back below EMA12 (0.0960), and RSI6/12/24 cluster around 41-43 and pointing down. Candlesticks reinforce this — a bearish spinning top (Feb 9 20:00) and bearish engulfing (Feb 9 04:00) at the lower-high.

Structurally, price has just broken the minor pivot low at 0.0951 (pivots at 0.0951/0.0962), and there is a confirmed strong rejection at the 0.10 handle plus stacked bearish order blocks at 0.0974-0.1048 acting as overhead supply. This is a trend-continuation short setup.

Strategy: SHORT on the breakdown, scaling entries into the broken structure / Fib 50% retest (0.0962) and into the supply zone (0.0975) for a better blended fill. Stop above the bounce high, the 0.099 pivot cluster and the 0.10 rejection — placed at 0.1002 (clean invalidation, since reclaiming 0.10 would negate the bearish thesis). Targets ladder down via the 61.8% Fib (0.0917), the 0.09 round level, the 78.6% Fib (0.0865) and toward the capitulation low (0.0825). Blended entry ~0.0962 vs 0.1002 stop gives roughly 1:2.4 R to the deeper targets.

Conviction is moderate (0.6): the trade is fully trend-aligned with a structure break and Fib rejection, but it comes after an extended drop near a capitulation low, so a counter-bounce remains a risk. Amount = 3% × 0.6 = 1.8%.

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 0.09487 2) 0.0962 3) 0.0975
Target: 1) 0.0917/40% 2) 0.0900/25% 3) 0.0865/20% 4) 0.0825/15%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.1002
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6
```