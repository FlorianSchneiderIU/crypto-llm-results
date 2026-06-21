## Reasoning

Let me work through the BTC/USDT 4h data.

Current price: 86430.0

Trend context:

• SMA25 (89821), SMA50 (90572), SMA200 (90840) all above price. Price is well below all major MAs. This is a clear downtrend on the 4h.

• EMA5 (87339), EMA12 (88380), EMA26 (89355), EMA50 (89971) — fully stacked bearishly (5<12<26<50). Strong bearish alignment.

• MACD is deeply negative (-974) and well below signal (-649), histogram negative and expanding (-325). Strong bearish momentum, accelerating.

• RSI6 = 24.2, RSI12 = 29.4, RSI24 = 37. Short-term RSI is near oversold but not extreme on RSI12/24.

Recent price action:

• The last several candles show a steep drop from ~94586 (swing high 12/09) to 85147 (swing low 12/15 16:00). That's a fast ~10% decline.

• Last candle (12/15 20:00): open 86150, high 86468, low 85532, close 86430. This is a small bullish candle bouncing off the low.

• Support/Resistance event: "Strong support rejection at 85276.40 (1.0% rejection)" on 12/15 16:00. So there was a strong rejection (bounce) off ~85276 area.

Fibonacci (swing high 94586, swing low 85147):

• We're sitting near the 100% (low). Current price 86430 is between 100% (85147) and 78.6% (87167).

• A bounce would target Fib 78.6% (87167), 61.8% (88753), 50% (89866).

Order blocks:

• bearish_order_block 88088.9-92258.1 (overhead, sellers)

• bullish_order_block 86350.4-91182.5 — current price 86430 is at the very bottom of this bullish OB. This is a potential demand zone.

• bearish_order_block 86126-88512.2 — overlapping resistance overhead.

So the picture: strong 4h downtrend, accelerating bearish momentum, but price just hit a strong support rejection at 85276 and is bouncing. RSI6 very oversold (24). ATR ~1183.

Two possible plays:

• Trend-following short: sell the bounce into resistance (87000-88500) targeting new lows. This aligns with the dominant trend and strong bearish momentum.

• Mean-reversion long: buy the oversold bounce off 85276 support targeting 87167/88753.

Which maximizes Winrate × R?

The trend is firmly bearish — MACD expanding, EMAs stacked, price making lower lows. Counter-trend longs into this momentum are risky. The "strong support rejection" gives a short-term bounce, but the higher-probability continuation is downward.

However, the issue with shorting right now at 86430 is that we're right at the strong support (85276) and a fresh rejection just printed. Shorting into support after a strong rejection candle is poor R:R — likely to get a bounce first. Better to short the retrace into the overhead resistance/order block zone.

I'll go with a trend-following SHORT on a bounce. Entry zone: 87167 (Fib 78.6%) and 88500 (top of bearish OB / Fib ~61.8% area). These are logical resistance/retest levels where the downtrend likely resumes.

Entries:

• Entry 1: 87200 (near Fib 78.6%, just above current price, first resistance retest)

• Entry 2: 88400 (into bearish order block 88088-88512, Fib ~61.8% confluence)

This gives a DCA averaging in case of deeper bounce. Average entry ~87800.

Targets (downside):

• TP1: 85300 (just above swing low/support 85276) — capture the move back to lows

• TP2: 84200 (extension below support)

• TP3: 83000 (further extension, momentum continuation)

Stop loss: above the bearish order block and recent structure. The 12/15 12:00 candle high was 89865, EMA50 ~89971. A stop above 90100 invalidates the bearish thesis (reclaiming EMA50/SMA200 region). I'll set SL = 90150.

Let me check R:R from average entry ~87800:

• Risk: 90150 - 87800 = 2350

• Reward to TP1: 87800 - 85300 = 2500 (~1.06R)

• Reward to TP2: 87800 - 84200 = 3600 (~1.53R)

• Reward to TP3: 87800 - 83000 = 4800 (~2.04R)

If only entry 1 fills (87200):

• Risk: 90150 - 87200 = 2950

• TP1: 87200-85300=1900 (0.64R), TP2: 3000 (1.0R), TP3: 4200 (1.42R)

The R is modest on entry 1 alone but improves with DCA. The trend alignment gives a decent winrate.

Conviction: Trend is strongly bearish (good), but we're shorting right at support with an oversold bounce in progress — there's risk of a larger relief rally first, and the entries require a bounce that may not reach 88400. Moderate conviction. I'll set 0.55.

Amount = 3% × 0.55 = 1.65%.

Trigger-BE-Target: after TP1 (which clears most risk near the lows), activate breakeven → set to 1. Actually given DCA structure, BE after target 1 is reasonable to protect. I'll use 1.

Let me finalize target percentages: TP1 40%, TP2 35%, TP3 25%.

This is a trend-following short selling the bounce into resistance, consistent with dominant bearish momentum.

## Thought summary

BTC/USDT is in a clear, accelerating 4h downtrend. Price (86430) trades below all key moving averages — SMA25/50/200 (89.8k/90.6k/90.8k) and a fully bearish-stacked EMA structure (EMA5<12<26<50). MACD is deeply negative (-974) with an expanding negative histogram (-325), confirming strong and still-building bearish momentum after the sharp drop from the 12/09 swing high at 94586 to the 12/15 low at 85147.

Short term, price just printed a strong support rejection at 85276 (1.0% wick rejection) and a small bullish recovery candle, with RSI6 oversold (~24). This sets up a likely relief bounce — but into a stack of overhead supply: the bearish order block at 88088–88512 and Fib 78.6% (87167) / 61.8% (88753) of the recent leg.

The highest-quality setup that aligns with the dominant trend is to short the bounce into that resistance rather than chase the lows. I scale in at the Fib 78.6% retest (87200) and into the bearish order block (88400), targeting a resumption of the downtrend back toward the 85.3k support, then 84.2k and 83.0k extensions. Invalidation is a reclaim of the EMA50/SMA200 region — stop placed at 90150, above the 12/15 12:00 swing high (89865) and the moving averages.

This is a trend-following short. Bearish on all momentum/structure metrics; the only caution is shorting into a fresh support bounce, hence the staged entries and moderate conviction. Average entry ~87.8k gives roughly 1.5R to TP2 and ~2R to TP3.

## Signal

```
/place MT
Coin: #BTC/USDT
Leverage: -1
Direction: SHORT
Entry: 1) 87200 2) 88400
Target: 1) 85300/40% 2) 84200/35% 3) 83000/25%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 90150
Amount: 1.65%
Confirmation: 0
Force Open: 0
Conviction: 0.55
```