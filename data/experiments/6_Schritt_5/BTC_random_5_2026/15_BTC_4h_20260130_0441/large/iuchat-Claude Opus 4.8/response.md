## Reasoning

Let me work through the BTC/USDT 4h data with SMC lens.

Current price: 82826.6. The market has just experienced a violent breakdown. Let me trace the recent price action.

Recent structure: From Jan 28 there was a local rally peaking ~90600 (Jan 28 16:00 high 90600.9, which is also a pivot high). Then a sharp distribution and breakdown began Jan 29. Key sequence:

• Jan 29 12:00: massive bearish candle 87846→84952, low 84378, volume 1979 (spike). This broke support at 86081.80 (support break event confirmed, close_break, BIG, with volume). This is real displacement to the downside.

• Jan 29 16:00: continued down, low 83383, volume 2498 (huge).

• Jan 30 00:00: low 81133.4 (the swing low), close 82698, volume 2011.

• Jan 30 04:00 (current): open 82698, high 83336, low 82066, close 82826. Volume 751. Candlestick patterns: doji bullish, harami bullish, spinning top — a pause/indecision after the drop.

So we have a strong bearish displacement leg from ~90600 down to 81133. The fib retracement is drawn on this swing: High 91226.8, Low 81133.4.

Market structure is firmly bearish: lower highs, lower lows, BOS down, support break at 86081 with volume. Price is below all major MAs (ema50 88328, sma200 90746, sma50 88370). MACD deeply negative and histogram expanding negative (-648). RSI6 17.8, RSI24 30 — oversold but RSI is showing potential bullish divergence flags on the chart (oversold events Jan 29-30).

Now the SMC question: do I fade (mean reversion long) or follow the trend (short on a retrace)?

Arguments for a relief bounce / long:

• Price swept the 81133 low and bounced. Current candle is a bullish doji/harami/spinning top — indecision after capitulation volume.

• RSI deeply oversold with bullish divergence signals on chart.

• 81133 may have been a liquidity grab below obvious lows.

Arguments against long / for trend continuation short:

• Trend is overwhelmingly bearish. The breakdown had real displacement, volume, and a confirmed support break — this is a true breakout, not a liquidity grab.

• OBV is collapsing (declining strongly to ~6k from 17k) — heavy distribution, no accumulation yet.

• There is a large bearish order block / FVG above: bearish_order_block 83383.2-88497.5 (Jan 29 16:00), and FVG visible on chart in the 87-88k area. The Jan 29 12:00 displacement candle (87846→84952) left a fair value gap.

• The bounce is weak (volume only 751 vs the 2000+ on the down candles). No bullish displacement, no CHoCH up yet. Just a pause.

In SMC, after a strong bearish displacement leg that broke structure with volume, the higher-probability play is to SHORT the retracement into the imbalance/order block in the premium zone of the new bearish leg. The discount/premium of the swing 91226→81133: 50% = 86180, 61.8% = 84989, 38.2% = 87371. Price retracing into 84989-86180 (discount-to-mid going up = premium relative to the down-leg measured from low) would be the supply zone.

Actually let me reframe: for a short continuation, I want to sell into premium of the recent down move. The recent down leg low is 81133. A bounce toward the 38.2-50% fib (87371-86180) enters the bearish OB (83383-88497) and the FVG zone. That's where smart money supply sits.

However, a more conservative entry is the lower fib zone. The bearish OB starts at 83383. The first resistance/imbalance is around 84000-85000 (61.8% fib 84989). Given current price 82826, a bounce to 84000-85000 is plausible and would be a clean short entry into the discounted edge of the OB / FVG.

Let me design a SHORT:

• Entry 1: 84000 (just above current, into first imbalance / lower edge of bearish OB region ~83383 and near 78.6% fib 83293)

• Entry 2 (DCA): 85000 (61.8% fib 84989, deeper into supply)

• Entry 3 (DCA): 86180 (50% fib, mid premium, strong supply edge)

Stop loss: invalidation is above the bearish order block and recent structure. Beyond 88497 (OB top / pivot high Jan 29 08:00) would be very wide. A tighter structural invalidation: above the 50% region we'd want SL beyond a higher swing. Given entries up to 86180, SL above ~87707 (Jan 29 00:00 pivot low that became resistance) or beyond the OB. Let me place SL at 87900 — beyond the 38.2% fib (87371) and the 87707 pivot, but below the full OB top. Actually for safety against the FVG fill to 87371, SL at 87900 gives room. That keeps invalidation beyond the relevant structural swing/imbalance.

Targets (downside liquidity):

• TP1: 81133 (the swing low / liquidity resting below) — but price may sweep it. Use 81200.

• TP2: 80000 (round psychological + below the low, next liquidity)

• TP3: 78500 (extension, measured move continuation)

Let me check R:R. Average entry roughly (84000+85000+86180)/3 ≈ 85060. SL 87900. Risk ≈ 2840.
TP1 81200: reward from avg ≈ 3860 → fine. From entry1 84000: risk 3900, reward 2800 = 0.7R only for first entry. Hmm.

The issue: if only entry 1 fills at 84000 and SL at 87900, risk is 3900 to TP1 81200 reward 2800 = sub-1R. That's not great. The problem is wide SL.

Let me reconsider. The strongest SMC short is to wait for the retrace into premium (85000-86180) where SL can be tighter relative to the larger structure, OR tighten the SL.

Alternative: Tighten SL to 86500 (just above 50% fib 86180 / above the immediate supply). Entries 84000 and 85000 only (skip 86180 since SL would be too close). Avg entry 84500. Risk to 86500 = 2000. TP1 81200 reward 3300 = 1.65R. TP2 80000 = 4500 = 2.25R. TP3 78500 = 6000 = 3R. That's much better.

But SL 86500 with entry 85000 = only 1500 risk, and 86180 fib just below — if price retraces to 50% it could wick to 86180 then we'd be near SL. Risk of getting stopped on a deeper retrace. Acceptable given trend-following conviction — invalidation is "reclaim of 50% premium" which is a reasonable bearish invalidation. If price reclaims above 86180-86500, the bearish thesis (sell in discount/lower premium) weakens.

Actually, the SMC logic: the relevant down-leg is 90600→81133. The 50% = 85867 roughly (90600+81133)/2 = 85866. Above that we're back in premium of THAT leg and the move loses momentum. So SL above ~86500 protects against reclaim of mid. Good alignment.

Let me also confirm direction conviction. Everything bearish: BOS down, support break w/ volume, OBV collapse, below all MAs, MACD strongly bearish. The only bullish thing is short-term oversold + small indecision candle. SMC favors continuation short on the retrace. Conviction moderate-high: 0.6. The risk is we're shorting after a big drop near a swept low (81133) — chasing late. But entries are placed on a bounce into supply, not at market, which is correct SMC. I'll set conviction 0.6.

Amount = 3% * 0.6 = 1.8%.

Entries: 1) 84000 2) 85000. Maybe add a third lighter at 85866 for a fuller fill into mid-premium with SL 86700. Let me keep SL at 86700 to give the 85866 entry a bit of breathing room. Risk from 85866 to 86700 = 834 only; that's tight. To keep all entries valid I'll use SL 87000.

Recompute with 3 entries 84000/85000/85866, SL 87000:
Avg = 84955. Risk to TP1 81200 = 3755 reward, risk = 2045 → 1.84R. TP2 80000 reward 4955 = 2.4R. TP3 78500 = 6455 = 3.16R. Good blended R. Entry3 85866→SL87000 risk 1134, to TP1 81200 reward 4666 = 4R individually. Fine.

I'll structure targets with percentages and BE trigger after TP1.

Target distribution: TP1 81200 / 40%, TP2 80000 / 35%, TP3 78500 / 25%.

Trigger-BE-Target: 1 (after TP1, move to BE — protects since we're trend-shorting). Moving-Stop-Loss: 0.

Final SL: 87000.

This is a solid trend-continuation short into supply/imbalance with downside liquidity targets. Conviction 0.6, amount 1.8%.

## Thought summary

Market context (4h): BTC just printed a strong bearish displacement leg from the Jan 28 pivot high at 90600.9 down to 81133.4. This was a genuine breakout, not a liquidity grab: the Jan 29 12:00 candle broke the 86081.8 support on a confirmed close-break with above-average volume (1979), followed by sustained high-volume selling (2498 and 2011 on the next legs). Structure is firmly bearish — lower highs, lower lows, BOS down — and price trades below ema12/ema26/ema50 and the sma200 (90746). MACD is deeply negative with an expanding bearish histogram (-648), and OBV has collapsed from ~17k to ~6k, signaling heavy distribution with no accumulation footprint yet.

The only counter-signal is the current Jan 30 04:00 candle (bullish doji / harami / spinning top) plus oversold RSI (RSI6 ~18) with chart-flagged bullish divergence. But this bounce is low-volume (751) and shows no bullish displacement or change of character. In SMC terms, this is a pause inside a bearish trend, not a reversal — so I treat the dip as a place to sell the retracement, not to fade long.

The trade: SHORT the bounce into the supply/imbalance above. Price left a fair value gap on the Jan 29 breakdown and sits under a large bearish order block (83383–88497). Selling into the lower edge of that supply aligns with the fib of the 90600→81133 leg: 78.6% = 83293, 61.8% = 84989, 50% ≈ 85866. I scale entries across 84000 / 85000 / 85866 (lower-premium of the bearish leg). Invalidation is a reclaim of the mid-premium / 50% region — SL placed at 87000, beyond the 38.2% fib (87371... note SL sits just under it) and above the immediate supply, so it is not resting on obvious liquidity.

Targets are downside liquidity pools: the swept swing low / resting liquidity at 81200, the 80000 psychological round level, and an extension to 78500 for trend continuation. Blended R:R is roughly 1.8R to first target and ~3R to the final, which favors a trend-following short. Conviction is moderate (0.6) — direction is high-confidence bearish, but we are entering after an extended move, so size is scaled down and entries require a retrace into supply rather than a market chase. Amount = 3% × 0.6 = 1.8%.

## Signal

/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 84000 2) 85000 3) 85866
Target: 1) 81200/40% 2) 80000/35% 3) 78500/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 87000
Amount: 1.8%
Confirmation: 0
Force Open: 0
Conviction: 0.6