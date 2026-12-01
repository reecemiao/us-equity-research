# Market structure, flows & positioning

How each indicator is read. Numbers in *italics with dates* are historical examples that show scale. Always fetch current values before using any of them.

General principle: **short-term price is a supply/demand question.** Systematic money (CTAs, dealers, vol-control, leveraged ETFs) is mechanical, has no fundamental view and has finite "bullets". Discretionary money (hedge funds, long-only, retail) rotates. Positioning extremes are fuel in both directions. Positioning data lags 1–2 weeks, so it cannot tell you whether today's rally is short covering or real buying.

---

## 1. CTA / trend followers (点位, 触发)

- **Source:** sell-side CTA models (GS, BofA, Nomura, UBS). Each gives (a) a next-week/next-month flow table for *flat / up / down* markets and (b) SPX trigger levels where selling or buying accelerates.
- **Asymmetry:** when CTAs are near max long, up or flat markets bring only "tiny buys" and declines bring large, tiered selling ("上涨小买、下跌大卖"). The **first trigger sells little; the second is usually the largest**. *Example: Aug 2026, triggers 7620 / 7356 / 6884; down scenario ≈ −$68bn over a month vs +$21bn up.*
- **Exhaustion:** once CTAs have sold ~40–50% of the position (or flipped short), "there's nothing left to sell": a ~1% bounce flips them to forced buyers. *Example: late Mar 2026, CTAs short ~$18bn → ~$86bn of potential buying (99th pct) → explosive April rally.*
- **"不大跌主买":** with a low or neutral long, CTAs buy in flat/up tapes unless a big drop hits the lower trigger.
- **Triggers move:** a fired trigger, a >1% day or a slow grind re-sets the next levels. Re-check weekly.
- **Use:** treat the zone between triggers as the test of buyer absorption. Second/third triggers often line up with zones where other money defends, so they can become index buy zones for pullback buyers.
- **Cross-asset:** CTAs also run bonds, gold and oil. Extreme bond-CTA shorts (≈99% of max) set up bond squeezes; *Sep–Oct 2026 example*.

## 2. Dealer gamma, opex and structured flows

- **Positive gamma** (dealers long options) dampens moves and pins price near big strikes before expiry. **Negative gamma** accelerates moves, and below the gamma flip there is a "vacuum".
- **Gamma squeeze conditions:** big open interest at a strike + price at or just above it + **close to expiry** (Thursday close / Friday open). Early-week breaks let holders take profit and defuse it ("太早不行、太晚不行、太远不行"). Check whether call OI is rolled or allowed to expire.
- **Single-stock call walls** every $5–10 pin mega-caps ("一点一点磨"); a gap through the wall forces dealer buying. Put OI building below = sentiment shift.
- **Opex / triple witching** (三巫日): chaotic process, calm result. Don't read direction from witching-day volume. After expiry, volatility is released. Close short-dated speculative options beforehand.
- **JPM hedged-equity collar (JHEQX):** quarterly long put / short put / short call. Above the long put, dealers buy dips; a break near expiry becomes forced selling. Read the strikes as the quarter's high-probability range (*Q2-2026: floor ~6150, ceiling ~6865*). The collar is separate from JPM's tactical desk calls.
- **Leveraged ETFs:** daily rebalancing creates mechanical end-of-day flows (*~$100bn notional semis LETFs ≈ $2bn of flow per 1% SOX move, May 2026*). They create positive loops up and 多杀多 loops down, plus volatility decay for holders.
- **Combined events** (CTA trigger + negative gamma + opex + thin book) produce "perfect intraday liquidity stampedes". *Example: 2026-11-20.* After a negative-gamma reset, mechanical crash risk is lower.

## 3. Options-implied move (财报波动押注)

- Price ± the at-the-money straddle to the nearest weekly/monthly expiry gives the ~68% range. Map it onto support/resistance: does the band cross a key level?
- A move **inside** the band is noise; **outside** it is a real surprise (possible gamma squeeze). A post-earnings move much smaller than implied while the trend holds means fundamentals are fine.
- Reading OI skew: calls far OTM vs puts far OTM shows chasing vs hedging.
- In a whipsaw week with two-sided bets, don't call direction until Friday's close.

## 4. VIX and volatility

| VIX | Reading |
|---|---|
| < 16 | Calm, hedges removed, protection cheap |
| 16–18 | Normal |
| 18–20 | "Preparation": risk-awareness rising |
| 20–22 | Warning; two-way volatility building |
| > 22 | High-volatility regime; risk is erupting; short-term traders should rest |
| 25–30+ | Panic; reflexive dip-buyers stop near here, often close to a bottom |

- VIX measures SPX, not NDX: low VIX while QQQ/IWM fall means SPX risk hasn't been released.
- **VIX and SPX rising together** = call-driven speculative melt-up (rubber band tightening). VIX drifting to higher highs regardless of direction = institutions buying protection into rallies.
- 0DTE options suppress realised vol and distort VIX. Retail should never trade VIX products.
- **MOVE** (bond vol) breaking out is a yellow light for equities. *Oct 2026: MOVE broke its downtrend while VIX stayed calm and SPX rose ("split pricing": bonds priced supply and term premium, equities priced EPS revisions); the damage showed in RSP and small caps instead.*
- **Melt-up condition:** dip-buying persists while SPX realised vol stays ≤ ~15% (daily moves < 1%). One −1% day breaks the structure.

**VIX term structure (VIX期限结构)** sets *position size*, not direction. Ratio = VIX ÷ VIX3M (spot indices, not futures). Below 1 = contango (normal ~70–80% of the time); above 1 = inversion (倒挂).

| Regime | Reading / action |
|---|---|
| VIX < 16 and ratio < 0.9 | Calm: hold normal size; hedges are cheap (~3-month OTM puts on big winners), or rotate part of growth profits into quality |
| VIX 16–22, ratio 0.9–1.0 | No heavy, full or leveraged chasing |
| Ratio just > 1 with VIX jumping > 25 | Cut high beta, small caps, junk credit |
| Ratio > 1 for ≥ 3 weeks | Plan for a ≥ 5–10% SPX correction; bottom-fish only on strong patterns at major levels |
| Ratio > 1.1, then back < 1.0 as price stabilises | Add in tranches |

- Inversion is coincident, not a warning: *2013–2026, 23 of 28 full inversions came after SPX was already −5%, and only 7 saw another −5% within 30 days; since 2009, buying after the inversion resolves beat buying at the first inversion (cited 2026-09-27, sample as stated).* Use it as a tone setter, never as a sole trigger.

## 5. Hedge-fund leverage (GS / JPM / UBS prime brokerage)

- Read **gross**, **net**, **long/short ratio**, sector net allocation, each with 1y/3y/5y percentiles.
- High gross + falling net = leverage going into shorts (squeeze fuel). Net at a low percentile + rising index = HFs "坐轿子" (riding lightly), the only marginal buyers with dry powder → they must chase if the rally holds (year-end high-water-mark incentive).
- Short covering can keep fuelling a rally until net exposure normalises to around the 50th percentile.
- **Real pain comes only when longs de-gross**, not when shorts are added.
- Record sector gaps (e.g. semis overweight vs software record underweight) mark crowded pair trades that unwind violently.
- *Scale examples:* fundamental L/S gross ~205–220%, net ~43–57%; overall gross ~300–315%.

## 6. Other institutional flows

- **JPM Market Intelligence (tactical desk):** good tactical record; for this desk "neutral" already counts as a warning. Distinct from sell-side research.
- **Pension / quarter-end rebalancing:** after strong equity quarters, pensions sell equities (*record ~$165bn estimate, Jun 2026*); after weak ones they buy. Ignore the last 15–30 minutes of month-end prints. Flows reverse at the start of the next month.
- **Buybacks:** blackout from roughly two weeks before quarter-end until earnings; peak windows after earnings. Buybacks mostly cushion declines (托盘) and rarely chase. Judge by size relative to market cap. *2026 authorisations were a record (~$1.3tn).*
- **Mutual funds:** ~95% household money ("steady retail"); October fiscal-year-end selling; heavy Oct–Jan buying.
- **Net equity supply:** big IPO clusters and mega-cap equity raises (positive net supply) historically coincide with turbulent peaks (2000, 2009, 2020–21). Track lockup calendars.
- **Index inclusion:** passive buying happens at the open; chasing is late. True price shows once passive buying is done. For mega-IPOs, size the passive dollars (weight × index AUM) against the tradeable float; passive money is slow and staggered, so it can't absorb a pumped float (see the IPO playbook in `sector-theme-playbooks.md`).
- **Mandate rotation:** funds with minimum equity allocations hide in defensives (staples, MCD, KO, WMT) and use health care as a "bridge" (过桥) during tech sell-offs. That is relative-performance management, not fundamentals, and it reverses when tech stabilises. Retail's defence is cash.

## 7. Retail

- Retail buy-imbalance streaks typically last 5–6 weeks, then reverse.
- Warning signs: calls >50% of retail opening trades in mega-caps; single-stock call volume exceeding SPY's; record leveraged-ETF inflows (SOXL/TQQQ); HOOD flow surges; retail share of volume near 2021 levels.
- Retail helps in short bursts but doesn't change market structure. Large-account flows set direction ("retail drinks the soup").
- **Korea margin debt / leveraged ETF AUM** works as a global canary for leveraged retail in memory/semis (*Jul 2026: >1.2m margin calls*).

## 8. Breadth, concentration, dispersion

- Daily: SPX advancers/decliners, sectors up/11, SOX up/30, NDX up/100, RSP vs SPX.
- "赚指数不赚钱": index records with more YTD decliners than gainers, top-10 >40% of SPX, few stocks at highs, many >20% below highs. *Examples: Oct 2025, May–Jun 2026.*
- **Narrow breadth resolves** in two ways, on average within ~3 months: leaders pause while laggards catch up, or leaders fall hard while laggards rise slowly. Breadth has little predictive value for the index's direction but tells you the index is "失真" (distorted).
- >20 new 52-week lows during a bull market has historically meant weak 3–6 month forward returns.
- **Correlation collapse** (implied correlation near record lows, equal-weight vs cap-weight correlation at a record low) means a stock-picker's market where concentration breeds fragility. Correlation snapping back toward 1 = de-grossing, with no safe havens; cash is the only defence.
- Mega-cap tug-of-war: two giants moving opposite each other cancel at index level; both up = takeoff; both down = squat.
- **Concentration masks damage:** with the top 10 ≈ 40% of SPX (highest since 1965, vs ~26% in 2000; Oct 2026), the index behaves like an ETF of a few dozen giants. Watch RSP and IWM for the pain the index hides (*RSP −6.8% from its August high while SPX sat near its high, 2026-10-03*).

## 9. Short interest & squeezes (嘎空 / 轧空)

- Ingredients: high short interest / record ETF shorts + positioning washed out + oversold RSI + a catalyst. Squeezes run until volume on up-days fades.
- Short interest is two-way fuel: a squeeze if up, an accelerant if down.
- Most-shorted index ranking (e.g. R2K > SPX > NDX) tells you which rallies hardest on good news.
- Test a sector squeeze thesis against its macro driver (e.g. utilities vs the 10y: if yields fall and the sector still lags, the thesis fails). Squeezes are 1–2 month trades, not 3-year holds.
- Never short "the floor" (地板空).

## 10. Liquidity & order-book depth

- SPX/ES top-of-book depth well below its YTD average = thin bids; moves amplify both ways and rallies are short covering. Recovered depth = buyers back.
- Plumbing signals (repo above administered rates, SRF usage, reserves <$3tn, RRP ≈0) point toward the end of QT. They are often a scapegoat for moves rather than their cause.

## 11. Credit as a leading equity indicator

- **5y CDS norms:** quality < 100bp; 100–200 elevated; > 200 junk-like; > 600–800 distressed (≈ 40–50%+ implied 5y default probability).
- Track the weakest balance sheet in a narrative as the canary (*ORCL then CoreWeave in the AI-capex cycle*). Bonds trading wider than their rating = the market has re-rated the risk.
- Divergence between neocloud CDS rising and hyperscaler CDS falling = demand being absorbed by the strong.
- Debt from strength (AAA, oversubscribed, tight spread, cash-rich issuer) is efficiency; debt from negative FCF is distress.

## 12. Seasonality & base rates (statistics, not forecasts)

- SPX averages one ≥10% drawdown and 3–5 ≥5% dips per year; 20% = bear market. QQQ beta to SPX ≈ 1.2–1.5.
- September is the worst month on average; October and February are the most volatile; Oct ~26–27 is the average seasonal low; November is the best month on average; Santa rally (last 5 + first 2 sessions) is up ~77% of the time; first half of July is historically strong; late March/early April often marks a low.
- Midterm years: volatility rises into the vote; post-midterm 6–12 month returns have historically been positive.
- Midterm-year October is especially volatile (*2026: a calm first half, then sharp moves in the last two weeks*); a pre-Thanksgiving rebound is common.
- Use statistics as context and say the sample size. Quants trade them, so they are reflexive, not 刻舟求剑.

## 13. Surveys & sentiment

- BofA FMS: cash < 4% = sell-signal territory; low hedging = hidden scramble risk; record "no crash protection" = complacency.
- Prediction markets (Polymarket) are a third-party cross-check, never a primary input.
- When >50% of surveyed institutions name the same tail risk, positioning is usually already defensive.
