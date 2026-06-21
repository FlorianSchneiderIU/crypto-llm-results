## Reasoning

Let me work through the DOGE/USDT data carefully.

Current price: 0.09292

Big-picture structure (4h):

• Early in the window (Feb 2-4), DOGE was trading high, around 0.103–0.110, peaking at 0.11055.

• Then a sharp selloff from Feb 4-6: price collapsed from ~0.108 down to a low of 0.0799 on Feb 6 00:00 (huge volume spike: 92.7M — capitulation candle). That candle closed at 0.08987, a long lower wick rejection — classic capitulation/wash-out with a strong bounce.

• After that low, a recovery: Feb 6 rallied from ~0.0899 to 0.102 high (Feb 6 16:00), then settled around 0.098.

• From Feb 7-8 price consolidated around 0.096-0.099.

• From Feb 9-10, slow grind down: 0.097 → 0.0929 (current). Lower highs: 0.0974 → 0.0966 → 0.0963... and lower closes. Recent candles making lower lows: 0.0944, 0.0930, 0.0927.

Trend assessment:

• Macro: bearish. We dropped from 0.110 to 0.080, bounced to 0.102, and are now rolling back down. The bounce failed to reclaim the 0.103-0.105 breakdown zone.

• Short term (last 24-36h): clearly grinding down. Lower highs and lower lows since Feb 9 16:00 peak of 0.0968. Current 0.09292 is near the lower end.

Key levels:

• Support: 0.0799 (capitulation low, far), 0.0885 (Feb 5 close area / Feb 6 swing), 0.0900 round number, 0.0927 (current/recent low).

• Resistance: 0.0966-0.0968 (recent swing high), 0.098-0.099 (consolidation top), 0.102 (bounce high), 0.103-0.105 (breakdown zone).

Strategy choice:
Two options:

• Trend-following short on the downtrend continuation — but we're already near recent lows (0.0927) and far from a good short entry. Shorting into support 0.0900/0.0885 area is poor R:R. Better short would be on a bounce to 0.096-0.098.

• Mean-reversion long off the capitulation structure — price washed out at 0.0799 and is now retesting the lower band. The 0.0885-0.0900 zone is strong demand. A long here near 0.0929 with DCA into 0.090/0.0885 targeting a bounce back to 0.096-0.098 mid-range.

Let me think about which has better Winrate*R.

Current price 0.09292. The short-term momentum is down, but we're approaching a meaningful support cluster (0.0900 psychological, 0.0885 prior swing, capitulation wick to 0.0799). Volume on the down-grind is declining (Feb 9-10 volumes are small: 4-7M vs 90M capitulation), suggesting selling exhaustion rather than aggressive distribution. This favors a mean-reversion long from the support zone.

A clean mean-reversion long: enter near current 0.0929 with DCA at 0.0905 and 0.0888. Stop below the structure — below 0.0860 (under the 0.0885 swing but above capitulation low 0.0799 would be too wide; place SL at 0.0858 giving room below the swing). Targets: first the mid-range 0.0955, then 0.0966 swing high, then 0.098 consolidation top.

Let me compute R:R.

• Average entry if all fill: (0.0929+0.0905+0.0888)/3 = 0.09073. But primary entry 0.0929.

• SL 0.0858. Risk from primary entry = 0.0929-0.0858 = 0.0071 (~7.6%).

• TP1 0.0955: +0.0026 from entry. TP2 0.0966: +0.0037. TP3 0.098: +0.0051.

R:R on primary entry to TP1 is only ~0.37, weak. But with DCA fills lowering average to ~0.0907, risk to 0.0858 = 0.0049, and TP at 0.0955 = +0.0048 → ~1R, TP3 0.098 = +0.0073 → 1.5R. Mean reversion bounces of this kind have decent hit rate to the mid-range.

The setup is acceptable but not stellar. The short-term trend is still down, so entering long is counter-trend. However, the support cluster is strong and volume is declining. I'll take a mean-reversion long with moderate conviction. Conviction ~0.5.

Amount = 3% * 0.5 = 1.5%.

SL: place at 0.0858, just below the 0.0885 swing and well above capitulation. Actually let me put it a touch tighter relative to structure but allow the DCA. 0.0858 gives buffer below 0.0885. Good.

Targets allocation: TP1 0.0955/40%, TP2 0.0966/30%, TP3 0.0980/30%.

Trigger-BE after target 1.

## Thought summary

DOGE/USDT, spot 0.09292. On the 4h, the macro picture is bearish: price broke down from the 0.103–0.110 range and capitulated to 0.0799 on Feb 6 with a massive 92M volume spike — a clean wash-out candle with a long lower wick and strong rejection. The subsequent bounce reclaimed 0.102 but failed to take back the 0.103–0.105 breakdown zone, and price has been grinding lower since the Feb 9 swing high at 0.0968, printing lower highs and lower lows into the current 0.0929.

The key short-term observation is that this latest leg down is on declining volume (4–7M per candle vs the 90M capitulation), which signals seller exhaustion rather than fresh distribution. Price is now approaching a strong demand cluster: 0.0900 psychological, 0.0885 prior swing, and the 0.0799 capitulation floor below.

This favors a counter-trend mean-reversion long off the support zone rather than chasing a short into support (poor R:R near the lows). I scale in with a primary entry at current price and two DCA fills into the demand cluster, lowering the average toward ~0.0907. Stop sits at 0.0858, below the 0.0885 swing but above the capitulation low, giving structural protection. Targets are the mid-range reversion: 0.0955 first, then the 0.0966 swing high, then the 0.098 consolidation top.

Because this is counter-trend against an intact short-term downtrend, I keep conviction moderate (0.5) and size accordingly at 1.5%. BE is armed after TP1 to neutralize risk quickly given the bearish backdrop.

Entry: 1) 0.0929 2) 0.0905 3) 0.0888
Targets: 0.0955 / 0.0966 / 0.0980
Stop loss: 0.0858

## Signal

```
/place MT
Coin: #DOGE/USDT
Leverage: -1
Direction: LONG
Entry: 1) 0.0929 2) 0.0905 3) 0.0888
Target: 1) 0.0955/40% 2) 0.0966/30% 3) 0.0980/30%
Trigger-BE-Target: 1
Moving-Stop-Loss: 0
SL: 0.0858
Amount: 1.5%
Confirmation: 0
Force Open: 0
Conviction: 0.5
```