# Technical analysis rules

Technicals here are an **execution and risk tool**, not a forecasting religion. Levels come from where volume actually traded (筹码 / chip distribution). They mark where buyers and trapped holders are likely to act, so they show *where* a decision is due, not *when*.

## 1. Confirmation rules

- **Close or next open only.** A level is broken or cleared only on the closing price or the next session's opening print. Intraday, pre-market and after-hours moves don't count. A gap open beyond the level *is* the break (the open continues the prior close). "差一分钱也是没过": a close at 227.98 vs a 228 trigger is not a breakout.
- **Practical exception:** if minutes before the close price is far beyond the level, or an early deep break keeps failing its rebounds, act early.
- **System flows are the exception:** CTA triggers and the negative-gamma line fire on an intraday touch (`market-structure-flows.md` §1). Prepare for the selling before the level; judge the structure on the close.
- **Buffers:** shade triggers ~$1 or ~0.5% to avoid option-flush false breaks (e.g. 416 → 412, 175 → 174). If heavy volume trades at a level without a close through it, nudge the trigger just above the new high.
- **Low-volume breaks are suspect.** A slow slide below a line on *lower* volume (缩量下跌) is a volume-price divergence and a possible false break: wait one more day. A gap below on volume is decisive.
- **Retest test:** after a break, is the broken level rejected repeatedly (real) or reclaimed immediately (纸糊, paper-thin)?
- **Why the close and open (2026-01):** both are auctions that clear at the price where the most shares trade, so they are the institutions' collective price. The open reprices overnight news (an after-hours spike can open ~3% lower); the close is the benchmark for index levels, fund NAVs, ETF rebalancing and trader pay. Extended-hours prints are thin and retail-led.
- **A broken zone is reclaimed only by a close above its top** (2026-01). Once 100–120 support breaks, a close back at 105, or even 119, is a rebound after a breakdown (破位后的反弹); the bottom edge is where the resistance starts, not a trigger.
- **Execution after a confirmed break:** after a close above resistance, buy after hours or wait next session for a pullback to the flipped level; in a strong tape split the order (e.g. 122 + 119) or accept paying up. After a close below support, sell after hours or into the next rebound into the broken zone, accepting that a weak tape may not give one. An overnight reversal on genuinely new information (*LMT, 2026-01-07/08*) is decided by the next open.
- **A failed breakout** is a close or open below the breakout day's low. It ends the window for a fast move up; it doesn't by itself start a downtrend (2026-09).
- Widely shared levels get front-run: fills often come slightly above a popular support (2025-10).

## 2. Levels as graded zones

- Always zones, never single lines, labelled **小 minor / 中等 medium / 强 strong / 超强 super-strong** support or resistance. Minor levels can be ignored. A medium level that holds several tests becomes strong; old "strong" levels are downgraded when a newer strong zone forms.
- Zone width follows the stock's character (股性): wide for high-beta names (TSLA, COIN), tight for low-vol names.
- Split wide zones into upper and lower halves. Losing the upper half means more than half the chips are trapped and the odds of breaking the lower edge rise.
- List levels one by one and never skip ("千万不要跳着看").
- **Where valuation and technical zones overlap = best zone.**
- **Grading strength (2026-04).** Two kinds of level: *points* (Fibonacci levels, trendlines, channel edges, necklines, prior highs and lows; near-exact) and *zones* (consolidation ranges). Read the structure first (it sets the trend), then the zones inside it. Precedence:
  1. Point or structure > zone; macro (bigger structure) > micro. A 61.8% point inside a 100–120 zone splits it, and the side above the point is the stronger half.
  2. A structure formed over longer time beats a shorter one (a 2-month trendline beats a 2-week one).
  3. A zone traded for longer beats a shorter one; at equal duration, more volume wins.
  4. **Time beats volume:** a 3-month range outranks three heavy-volume days.
  5. Strength is fuzzy (30 vs 35 days is no difference) and relative to the stock's own history, and it evolves with retests. The practical job is to separate strong from medium.
  - Once a point breaks, the zones overlapping it become secondary. A stock whose structure is fully broken (*OKLO, 2026-04*) has zones only: weight them by time, then volume.
  - Daily is the minimum timeframe for US stocks; switch to weekly when the daily is unclear; monthly loses too much.
  - Stacked strong supports usually mean institutional ownership and a steadier stock; retail-heavy names are less stable (2025-11).
- **Technicals need institutional participation.** They are self-reinforcing statistics ("市场本无路，走的人多了就成了路"), so they work best above ~$20bn market cap; ~$10bn is the floor and < $5bn is unreliable; OTC or promoted names are invalid (2026-09). Check daily dollar turnover too: below ~$20m normally don't follow the stock, below ~$10m is dangerous because you may not get out without moving the price (2025-09).
- **Small vs big structure:** breaking a small downtrend line, box top or small W-bottom inside a reasonable valuation zone justifies only a small add; the big structure overhead still decides the trend.
- **Untested ranges:** give no levels for stocks listed less than ~1 year (no chip exchange). Supports older than ~5–12 years are weak because the holders are gone. Vertical rallies leave air pockets (真空地带, "大马路平趟") with nothing to stop a fall.
- **Trapped supply (套牢盘):** estimate how many months of heavy volume sit above the price. Long, heavy ranges that break down become resistance for months; former longs become swing voters at their breakeven.

## 3. Trend states (always classify)

| State | Definition | What to do |
|---|---|---|
| **Right side (右侧)** | Cleared the last strong resistance on the close; higher lows and higher highs ("螺旋式上涨") | Hold; buy the first pullback/retest into the breakout candle body; target prior high/ATH |
| **Range (震荡)** | Between strong support and strong resistance | Buy near the bottom with a small stop; trim near the top |
| **Breakdown (破位 / 做头)** | Lost a key support on the close | Rebounds into the broken zone are **反弹对待** (treat as rebounds into supply, sold by trapped holders, swing profit-takers and shorts). The rebound is a second chance to exit |
| **Reversal (反转)** | Reclaimed the broken zones one by one, each high above the last, on the close | Re-enter right side |

- "涨多涨少和反弹反转是两回事": the size of a bounce says nothing about rebound vs reversal; only reclaiming specific levels does.
- Breakouts usually retest (~6–7 times in 10). Lower expectations after a breakout.
- **Two-step breakout:** step 1 breaks the downtrend line, step 2 breaks the prior strong resistance; then target the prior high.
- **A second break of the same level counts for more** (2025-09): reclaimed, traded above for days and lost again means more trapped supply, so expect a deeper pullback and raise the reclaim line.
- A trendline's authority comes from the number of touches as well as its age. A low-volume gap over a month-old line with few touches is a suspected breakout (疑似突破): stay neutral until volume expands or the next resistance is cleared (2025-12).
- Descending trendlines drift lower over time and have drawing error, so confirm with an extra day, a higher open/close and volume. Breaks of very steep lines are unreliable. A steep up-slope means even sideways action breaks the line.
- **A rebound to 61.8% of the last down leg is the decision point** (2026-12): shorts attack there because their stop is close, and dip-buyers take profit. It has to clear quickly on volume with a new buyer. *SPX 7,844 → 6,882 → rebound toward ~7,500 (61.8%); it stalled near 7,400 in early Dec 2026 and was back under 7,000 by 14 Dec.*
- Triangle breakouts near the apex are less valid than those from the wide middle.
- **"涨跌同源":** upside and downside distances from a pivot are often similar.
- **"缓涨急跌":** rises are slow, drops are fast; slow spiral rises with chip exchange are the healthy kind ("慢涨比快涨好").

## 4. Patterns

**Stop-decline (止跌形态), required before any left-side add.** Validity ranking:
1. High: a heavy-volume standard reversal candle (long lower shadow, bullish engulfing) at strong support.
2. Medium: a 3-day combination pattern (≈50–60%), or sideways stabilisation ("横弹也算止跌").
3. Low or invalid: a low-volume pattern; a pattern whose close is a new low or below the prior day's real body; an intraday V with no daily pattern.
- A pattern is invalidated by a close below the pattern day's low; for a multi-day combination, below the lowest low of the set. Once broken it becomes a continuation of the decline (下跌中继).
- Never buy into a 光头光脚大阴线 (full-body bearish marubozu with no wicks) on volume.
- **One pattern day is not a bottom** (2026-12). Buying a valid volume pattern at strong support is correct; calling it a reversal is not. Treat it as a rebound until overhead zones are reclaimed or the next major expiry has passed.
- **Discount patterns in the last week of a quarter** (2026-06): mechanical rebalancing creates volume, stop patterns and apparent rotation. Take direction from the first full week of the new quarter. Close-based breaks still count.
- **Second or third leg down:** a small gap, a probe and a long lower wick on volume is good; a large gap with a short wick justifies a small position at most (2026-12).
- **Triage after a V-reversal day** (2025-11). Strong: support held on rising volume, near the valuation floor, little supply above. Neutral: mid-range on shrinking volume. Weak: a new closing low, a late slide while the index holds, or weeks of trapped supply. Expect divergence, not a common rally.
- **Pattern-day entry check** (2026-12): the index turning doesn't make every stock buyable. Ask (1) did it gap so far that the stop is wide? (2) is strong resistance only a few percent above? (3) is there a real support to anchor the stop, or is price in the middle of an empty range? (4) is there an earnings report in the next day or two? Fail (1), (2) or (4) → pass. Fail (3) only → a coin-flip, small or skip. Case 28.

**Stall / top (滞涨 / 见顶形态), for trimming.**
- A stall whose close is at a new recent high is neutral: keep holding ("收盘价新高就中性看待").
- **High-volume stall (放量滞涨)** = trim signal. Low-volume stalls are ignored.
- Island reversal (岛形反转) = confirmed top/stall; a gap-down island becomes medium resistance. A next-day gap fill weakens an island *bottom*; it has failed if price then closes back inside the pre-gap candle's body within one or two sessions.
- Two-day engulfing on volume = textbook warning; invalidated by a close above the pattern high.
- One-day top: new high → stall → close at support on volume (high-beta names).
- Spike-and-fade into resistance on good news (冲高出货) = distribution.

**Continuation.** 空中加油 (mid-air refuelling): a pause then continuation; a closing new high is not a top. 下跌中继: a bear-flag continuation. 一日游: gap fully given back.

**Engulfing back (反包):** price returning to a rally's launch-day open = the rally failed. A lower close that buries yesterday's dip buyers ("埋了增量抄底盘") = fierce selling.

## 5. Indicators

- **RSI:** overbought is a "don't chase" signal, not a sell signal (overbought can stay overbought). Look for a stall pattern before trimming. Settings (2026-09): show RSI(6) and RSI(24) only; RSI(6) > 80 = overbought, > 90 = severe (never buy); RSI(6) < 20 = oversold; divergences and repairs are read on the 6/24 pair.
- **Bearish divergence (顶背离) must be repaired** by one of two paths: (a) rally harder, become overbought, then pull back; or (b) pull back now without breaking key support, then rally. Markets take the easier path: with no overhead resistance and strong support below, path (a) is likelier. A shrinking-volume pullback to a prior breakout is a "perfect repair" and an entry for the under-positioned. Repair ≠ immediate rally.
- **Multi-timeframe:** daily overbought with weekly/monthly not overbought = room left. Weekly/monthly overbought or divergence = late-stage trend that must repair on that timeframe (timing unknown). Daily RSI ≈ 20 on an index or sector ETF = rare oversold (bounce likely, not guaranteed).
- **Moving averages:** the 100-DMA and 200-DMA are quant/institutional buy triggers and the typical correction target. Losing the 200-DMA = consolidation phase. A rising MA catching up to a flat price forces a resolution. Below the 200-DMA is not an entry for a weak sector.
- **Bollinger:** the daily middle band as the bull/bear pivot for swing names; weekly/monthly upper bands as caps.
- **Rolling VWAP = the institutions' cost line (2025-12).** 13F filings arrive up to ~45 days after quarter-end; a rolling multi-day VWAP shows aggregate cost daily. Sum typical price (H+L+C)/3 × volume over a **5-day** window and divide by total volume over the same window (10-day is similar; 60-day shows slower money); trading desks are judged against these windows. Four states:
  1. **Fresh break below**, usually on volume: institutions are selling; how far it falls is set by the support map, not the line.
  2. **Staying below:** they are underwater and the falling line acts as resistance, but much of the selling is already done; watch for accumulation and a stop pattern at mapped support.
  3. **Reclaim:** selling is largely done; a reversal is confirmed when the next day follows through, a pullback holds near the line and the line turns up.
  4. **Staying above:** they hold and add lightly; in consolidations the line catches up and becomes support.
  - Distance matters: a wide gap between price and the line means the trend is likely to continue; price hugging the line is the decision point.
  - The line lags the trades ("成交在前，黄线在后"); judge the reaction at support. It needs institutional volume (large caps, not illiquid names), and it never replaces the graded zones and stop patterns. *NVDA broke its 5-day cost on 2025-12-11 and drifted lower; its 60-day cost had been underwater since late August.*
- **Fibonacci 38.2% / 61.8%** retracements of the last big leg = "allowed" pullbacks that keep the bull structure.

## 6. Volume

- Low-volume (缩量) moves are treated as sideways, whatever the direction ("无效行情"). Shrinking-volume declines in good names = "下跌无忧，倒车接人" (the bus backing up to pick up passengers).
- **Exception (changed 2026-12):** in a market-wide breakdown, a shrinking-volume slide means buyers are absent, not that the fall is safe; a little selling moves price a lot. Don't leave passive bids. Wait for a volume candle with a long lower wick ("不见兔子不撒鹰").
- Above-average volume = real active money. Stair-step rising volume (阶梯式放量) = very strong. Modest steady volume increases (小增量上行) = early accumulation.
- Rising price on sharply shrinking volume = price-volume divergence, so protect profits. Short covering shows up as volume on up-days; when that volume fades, the squeeze is over.
- Rising volume at the low end of a strong-support range = turnover / absorption, not yet bearish.
- Witching, rebalancing and index-inclusion days distort volume (opening and closing auctions). A stall on a known passive-selling date isn't a top if the low came early and the close recovered about half the drop; use that day's low as the arbiter (*SOX, 2026-04-27*).

## 7. Intraday & index rules

- Never chase at the open into resistance. The first 30 minutes are "garbage time"; judge in the last hour.
- Use a high-volume day's low or high as the short-term arbiter (a close below confirms a pullback; a new high confirms continuation).
- Index first: time the market off the **SPX**; the NDX won't move independently. A V-reversal needs an SPX new high to confirm.
- Futures–cash basis: estimate the cash open from futures and map it onto trigger levels to build opening scenarios. Weekend CFD quotes on indices are thin and not a signal; wait for the Sunday-evening futures open (2026-03).
- A broken QQQ or SOXX drifts while SPX holds; acceleration needs SPX to break too (2026-07).
- **When a sector ETF loses its line, don't liquidate the sector.** Sort holdings by their own chart and valuation: broken and overvalued goes first, intact and near its band is a later buying chance. Swing trades in the ETF stop there (*SOXX, Oct 2026*).
- **Give a low an expiry date and a falsifier** (2026-12): "the likely low until late-January capex guidance, ±5%", with the reasons and the one thing that would break it.
- Upper half vs lower half of a range: a break of the upper half means a grind (拉锯), not a crash.

## 8. Risk/reward from levels

- Compute R/R before entry: distance to the structural stop vs distance to the next resistance / range top. ≥ 2:1 = good; ~1:1 = no edge, pass; < 1:1 = gambling. Exception (changed 2026-09): a setup from §11 with a ~60–70% hit rate has positive expectancy at 1:1, so 1:1 is its floor; never risk 10 to make 5.
- If the structural stop is wider than you can bear, wait for price lower in the zone; if it never comes, skip. A wide-range stock (≈20% swings) needs a wide stop, so the size must be very small.
- Buy near the support edge (small stop) or on the confirmed breakout itself, **not after a bounce** (R/R degrades).
- Never short the floor: e.g. 6% to the next support vs 10% to resistance is 1:2, a negative expectancy.
- After the first target is hit, others take profit; swing traders "eat 70–80%, not head to tail".

## 9. Swing-stock template (range trader's stock, e.g. TSLA "波斯拉")

- Define symmetric bands set by the stock's character (often ~30% wide), the structure line, the first support and the target.
- "Window" logic: a close above X opens the window; a close below Y closes it.
- Expect "buy the expectation, sell the fact" around scheduled events (deliveries, product days).
- Keep a separate long-term core and swing book; never turn a failed swing into a long hold.

## 10. No-buy vetoes (坚决不买, 2026-09)

Single-condition rule ("单条件判断"): if **any one** applies, don't buy, and don't argue "but if also…". It excludes low-probability entries; it doesn't find good ones.

**During declines**
1. The close is a new recent low (a pattern after a gap down that closes at a new low ranks low: wait 1–2 days).
2. A strong support just broke: the zone is now resistance just overhead with no chip exchange yet.
3. A major structure just broke (uptrend line, 61.8% of the big leg, M-top / head-and-shoulders / box neckline): a pattern below it is a small structure, worth at most a rebound.
4. A low-volume rebound (volume below the prior day, or the 5-day volume average turning down).
5. The stop can't be defined or is beyond your tolerance (exception: a small starter tranche inside a long-term plan).
6. The stock was in the top ~10% of decliners in its sector ETF the prior session (e.g. top 3 of the 30 SOX names): institutional selling is probably unfinished.
7. An abnormal high-volume drop 1–2 days before earnings with no news (possible leak).
8. You were just stopped out of it (no knee-jerk re-buy lower; revenge trading is how small losses become big).
9. An unfamiliar name that "looks cheap" after a big cumulative decline.
10. A small cap (< ~$10bn) with social-media heat after a big drop, especially OTC.

**During rallies**
11. A low-volume new high (a high-volume new high is acceptable).
12. A gap breakout far above the new support ("悬空", suspended), with no place for a stop.
13. A breakout that lands at the lower edge of the next strong resistance (option holders take profit there; inverted-V risk).
14. The stop is beyond tolerance after the run.
15. Daily RSI(6) > 90.
16. RSI(6) > 80 with a bearish divergence.

**Always**
17. Pre-market or after-hours moves on non-earnings news.
18. Any order in the first 30 minutes after the open.

## 11. High-win-rate buy setups (胜率最高的买点, 2026-09)

Each was put at roughly a 60–70% short-term hit rate (none reaches 80–90%), so it still needs a stop and R/R ≥ 1:1. All assume the §10 vetoes are clear.

1. **Breakout-retest:** a volume breakout above resistance, then a low-volume pullback into the broken zone; buy a stop-decline pattern there or the close of the next high-volume up day.
2. **Trendline break-retest:** a volume break of a descending trendline, then a low-volume pullback that doesn't close back below the line.
3. **Bull flag:** a breakout from the flag on volume; the flag must not retrace > 61.8% of the pole.
4. **Neckline retest:** a W-bottom or inverse head-and-shoulders whose neckline holds on the close, with a pattern or visible intraday buying at the neckline.
5. **First red day after a long win streak** that touches and holds the nearest short MA (5-day, sometimes 10-day). Invalid if it is a slow multi-day drift. Plan for 1:1.
6. **Base breakout:** after a decline, a sideways base, a low-volume day, then a high-volume full-body bullish engulfing with short wicks.
7. **Capitulation hammer:** in a downtrend, a low-volume down day closing at a recent low, then a standard high-volume hammer.
8. **Sector-led breakout:** the sector ETF breaks out and the constituent breaks its nearest resistance with a high-volume full-body candle (best when the next resistance is far).
9. **Fibonacci hold:** an uptrend pullback that holds 61.8% on the close, with RSI(6) oversold, a 6/24 bullish divergence and a stop-decline pattern.
