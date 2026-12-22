# Market structure, flows & positioning

How each indicator is read. Numbers in *italics with dates* are historical examples that show scale. Always fetch current values before using any of them.

General principle: **short-term price is a supply/demand question.** Systematic money (CTAs, dealers, vol-control, leveraged ETFs) is mechanical, has no fundamental view and has finite "bullets". Discretionary money (hedge funds, long-only, retail) rotates. Positioning extremes are fuel in both directions. Positioning data lags 1–2 weeks, so it cannot tell you whether today's rally is short covering or real buying.

Regimes (2025-10): a bull market is demand-led (growth, low rates, FOMO) with shrinking supply (buybacks); a bear market is supply-led (panic selling, issuance and lockup releases, forced deleveraging) with demand dented by high rates. The classic top trigger is rising supply or a turn to QT/hikes; leverage is what turns a decline into a crash.

---

## 1. CTA / trend followers (点位, 触发)

- **Source:** sell-side CTA models (GS, BofA, Nomura, UBS). Each gives (a) a next-week/next-month flow table for *flat / up / down* markets and (b) SPX trigger levels where selling or buying accelerates.
- **Asymmetry:** when CTAs are near max long, up or flat markets bring only "tiny buys" and declines bring large, tiered selling ("上涨小买、下跌大卖"). Which trigger is largest varies by model and week, so read the table each time. *31 Aug 2026: 7620 / 7356 / 6884, second largest, ≈ −$68bn over a month down vs +$21bn up. Early June 2026: the first two were both large.*
- **Triggers fire on an intraday touch** (2025-11). Assume that tranche is being sold, in batches; a close back above doesn't undo it. Prepare the response before the level, and still judge the structure on the close.
- **Half sold is not sold out** (corrected 2026-12). With ~40–50% gone, CTAs keep selling small amounts in flat and even rising tapes until the buy triggers are reclaimed, and a new low releases the rest. *17 Mar 2026: about half the position still sat at ~6,370; buying only above 6,761 / 6,860.*
- **Exhaustion:** only when they are flat or net short (position below ~the 10th percentile) is there "nothing left to sell"; then a ~1% bounce flips them to buyers. *Late Mar 2026: short ~$18bn → ~$86bn of potential buying (99th pct) → the April rally.*
- **Near a maximum short** (*NDX, Nov 2026*), a violent multi-day jump is covering plus trend-buying; don't look for a new fundamental reason or upgrade the thesis.
- **Speed limits their buying** (2026-04): they buy most in a slow climb. Daily moves above ~1% in either direction cut it (*modelled US buying fell from ~$45bn to ~$23bn in a week*).
- **"不大跌主买":** with a low or neutral long, CTAs buy in flat/up tapes unless a big drop hits the lower trigger.
- **Triggers move:** a fired trigger, a >1% day or a slow grind re-sets the next levels. Re-check weekly.
- **Use:** treat the zone between triggers as the test of buyer absorption. Second/third triggers often line up with zones where other money defends, so they can become index buy zones for pullback buyers.
- **Cross-asset:** CTAs also run bonds, gold and oil. Extreme bond-CTA shorts set up bond squeezes: weakness brings little more selling, a sharp rally forces covering. *Aug–Oct 2026: shorts reached ~99% of their maximum; Goldman modelled a two-sigma rally taking the 10y from ~4.6% to ~4.3%.*
- **Sold-out CTAs are a relay, not a starter** (2026-12). After a full purge they do nothing in a sideways tape; they buy in steps on the way up, small at the first trigger and large only at the far one. *Dec 2026: CTAs, vol-control and risk parity had sold ~$270bn globally in three months; re-entry triggers ~7,164 (small), ~7,300, ~7,500–7,600 (large; it drifted down from 7,625 in late November). A breakout was modelled at ~$80bn of buying in a week and ~$170bn in a month.* Someone else has to carry price to the big trigger.

## 2. Dealer gamma, opex and structured flows

- **Positive gamma** (dealers long options) dampens moves and pins price near big strikes before expiry. **Negative gamma** accelerates moves, and below the gamma flip there is a "vacuum".
- **Gamma squeeze conditions:** big open interest at a strike + price at or just above it + **close to expiry** (Thursday close / Friday open). Early-week breaks let holders take profit and defuse it ("太早不行、太晚不行、太远不行"). Check whether call OI is rolled or allowed to expire.
- **Single-stock call walls** every $5–10 pin mega-caps ("一点一点磨"); a gap through the wall forces dealer buying. Put OI building below = sentiment shift.
- **Opex / triple witching** (三巫日): chaotic process, calm result. Don't read direction from witching-day volume. After expiry, volatility is released. Close short-dated speculative options beforehand. If price stalls into expiry after one-sided call buying, holders selling to close can cause a late-day slide (*NDX, 2026-05-15*).
- **JPM hedged-equity collar (JHEQX):** quarterly long put (~5% below spot) / short put (~20% below spot, so no protection beyond that) / short call (~5% above), reset on the quarter's last trading day; sister funds roll 1–2 months later. Read the strikes as the quarter's high-probability range (*Q1-2026: 6475 / 5470 / 7155; Q2-2026: floor ~6150, ceiling ~6865*). The collar is separate from JPM's tactical desk calls.
  - **Find the strikes yourself** (2026-03): on the quarter-end SPX expiry, look for abnormal open interest (~15k–40k contracts at one strike; almost nothing else carries tens of thousands). Pre-estimate the next long put at spot −5% and confirm after the roll; new strikes can take 2–5 days to show in open interest.
  - **Mechanics:** dealers hedging the other side re-hedge most often near the strike, so book depth thickens and price is pinned (磁吸点), more so as expiry nears: support near the long put in a falling market, resistance near the short call in a rising one. A small overshoot (~50–70 SPX points, about 1%) still gets pulled back; beyond that the braking stops and the move accelerates (*SPX opened below 6475 on 2026-03-27, chopped, then slid*). A clean break above the short call does the same upward. Treat it as one indicator among several.
- **Leveraged ETFs:** daily rebalancing creates mechanical end-of-day flows (*~$100bn notional semis LETFs ≈ $2bn of flow per 1% SOX move, May 2026*). They create positive loops up and 多杀多 loops down, plus volatility decay for holders.
- **Combined events** (CTA trigger + negative gamma + opex + thin book) produce "perfect intraday liquidity stampedes". *Example: 2026-11-20.* After a negative-gamma reset, mechanical crash risk is lower.
- **Negative-gamma bleed (阴跌)** (2026-12): below the flip with few active buyers, each small drop brings a little more hedging sale, so price leaks lower on shrinking volume. The path out is bleed → two-sided stabilisation → rise; don't expect to skip the middle step. *14–15 Dec 2026: SPX ~6,980 with the positive-gamma area up at ~7,500 (some relief from ~7,300).*
- **Use the witching-Friday close as the decision line** (2026-12) when a large expiry is ahead: hedges reset after it, so take no directional view before it. *18 Dec 2026, ~$2.6tn notional (3–4× November): a close above 6,800 = stabilise, below = plan for 6,400–6,500. It closed 7,301.*
- **Year-end strike:** the biggest open interest on the 31 Dec SPX expiry (*7,250 in 2026*) matters more each day into expiry: above it hedging can add buying, below it that support disappears and funds have a reason to sell the rebound.
- **Option-implied odds** are a real-money check on price targets. *18 Dec 2026: ~45% for SPX +10% in a year, ~21% for −10%.* Compare the gap with its usual size, since upside odds are normally higher.

## 3. Options-implied move (财报波动押注)

- Price ± the options-implied 1σ move to the nearest weekly/monthly expiry gives the ~68% range. A raw at-the-money straddle is smaller, about 0.8σ (a ~57% range), so divide it by 0.8 first. Map it onto support/resistance: does the band cross a key level?
- A move **inside** the band is noise; **outside** it is a real surprise (possible gamma squeeze). A post-earnings move much smaller than implied while the trend holds means fundamentals are fine.
- **Confirm the report date from two sources** (company IR first) before reading the move. If a later expiry prices a much bigger move, suspect the date before a hidden event (*LULU, Nov 2025: the "anomaly" vanished once the date moved from 4 to 11 Dec*).
- **Implied can be too small.** Compare it with the last few quarters' realised moves; if those were larger, widen the band. *Before Q4-2025 reports, implied moves were near a 20-year low while the prior two quarters had averaged ±4.7% (27-year average ~3%).*
- Reading OI skew: calls far OTM vs puts far OTM shows chasing vs hedging.
- **Skew inversion gauge** (2026-05): the share of stocks whose calls carry higher IV than equal puts. Normal is ~3% of the S&P 100 and < 10% of NDX or SOX; *it reached 20–25%, 25–35% and 35–50%.* That is extreme greed and expensive calls, not a sell date.
- In a whipsaw week with two-sided bets, don't call direction until Friday's close.

## 4. VIX and volatility

| VIX | Reading |
|---|---|
| < 16 | Calm, hedges removed, protection cheap |
| 16–18 | Normal |
| 18–20 | Normal to slightly raised; no action by itself |
| 20–22 | "Preparation" (准备期): hedging and two-way volatility building; stay neutral |
| > 22 | High-volatility regime; risk is erupting; short-term traders should rest |
| 25–30+ | Panic; reflexive dip-buyers stop near here, often close to a bottom |

- After a spike, calm is back only below 18, better ~16 (2026-11).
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
- **Real pain comes only when longs de-gross**, not when shorts are added. L/S gross near its ~3× practical cap (*~2.9×, Mar 2025*) leaves no room but de-grossing. Net leverage turning negative is rare and violent: hedge funds run similar systems and move as a herd.
- Multi-strategy platforms re-allocating between strategies cause abrupt style switches (a leading sector suddenly stalls) and choppy, trendless months ("猴市"); crowded overlap across platforms amplified the Mar–Apr 2025 selling.
- CTAs and global macro trade equities as one leg of a cross-asset risk budget, so they buy overvalued markets and sell cheap ones without reference to valuation.
- **Shorting a retail squeeze is dangerous even when right.** In 2021 crowded hedge-fund shorts were squeezed first; the survivors profited in 2022. A 10-year high in hedge-fund shorts is squeeze fuel first and a warning second (2026-05).
- **Has the crowd actually sold?** (2025-10) Exposure still at the ~90th percentile after a five-day fall in high-beta names is not capitulation. Use a bounce to trim or protect, not to add.
- **After a forced liquidation** (extreme one-day drop, pre-open futures volume spike, heavy net selling), the worst may be over, but damaged funds need calm before they return. Expect a sideways base, not a V (2026-11).
- **After a reset, ask where leverage is being rebuilt** (2026-08): position data lags, so look for sector ETFs with stair-step volume that hold their key levels. One week of prime-broker flow is not a trend.
- **Fully invested regime** (*Aug 2026: survey cash 3.5%, mutual-fund cash near record lows*): while nobody has to sell, the index drifts up slowly on low volume; when risk arrives, everyone exits together. It is fragility, not a sell date.
- Record sector gaps (e.g. semis overweight vs software record underweight) mark crowded pair trades that unwind violently.
- *Scale examples:* fundamental L/S gross ~205–220%, net ~43–57%; overall gross ~300–315%.

## 6. Other institutional flows

- **JPM Market Intelligence (tactical desk):** good tactical record; for this desk "neutral" already counts as a warning. Distinct from sell-side research.
- **Pension / quarter-end rebalancing:** after strong equity quarters, pensions sell equities (*record ~$165bn estimate, Jun 2026*); after weak ones they buy (*~$63bn estimated on 2026-12-17, with equities −8.8% and bonds +2.9% on the quarter: second only to ~$81bn in Mar 2020, and above ~$45bn in Dec 2018*). The estimate shrinks as equities rally before the date, and part of it is executed early. Ignore the last 15–30 minutes of month-end prints. Flows reverse at the start of the next month.
- **Buybacks:** blackout from roughly two weeks before quarter-end until earnings; peak windows after earnings. Buybacks mostly cushion declines (托盘) and rarely chase. Judge by size relative to market cap. *2026 authorisations were a record ($1.305tn vs $1.15tn in 2025, as cited 2026-10-22).* An accelerated repurchase is a dated buyer, unlike an open-ended authorisation. A disciplined issuer's buyback price is a value signal (*Berkshire bought back $4.5bn in Q2 2026, only below its own estimate of value*).
- **Mutual funds:** ~95% household money ("steady retail"); October fiscal-year-end selling; heavy Oct–Jan buying. Split "institutions" before reading a flow: *in early 2026 mutual funds sold software and added semis (trend following) while hedge funds had begun doing the reverse (the early rotation sign).*
- **Systematic de-risking is non-linear in the closing loss** and executes the next session. *UBS, 10 Oct 2025: SPX −1% ≈ $20–25bn, −2% ≈ $95–105bn, −3% ≈ $240–280bn.*
- **Net equity supply:** big IPO clusters and mega-cap equity raises (positive net supply) coincide with turbulent periods. The true supply warnings were 2000 and 2020–21; exclude 2008–09, when rescue issuance followed the crisis. The warning can lead by 3–6 months while the market stays hot. Put lockups and the next mega-IPOs on one calendar and ask whether each holding has the liquidity to get through it.
- **Index inclusion:** most of the announcement gain is in the next open, as fast money front-runs the passive bid, so chasing is late. Index funds themselves buy near the close around the effective date; the true price shows after that (corrected 2026-12). For mega-IPOs, size the passive dollars (weight × index AUM) against the tradeable float; passive money is slow and staggered, so it can't absorb a pumped float (see the IPO playbook in `sector-theme-playbooks.md`).
- **Mandate rotation:** funds with minimum equity allocations hide in defensives (staples, MCD, KO, WMT) and use health care as a "bridge" (过桥) during tech sell-offs. That is relative-performance management, not fundamentals, and it reverses when tech stabilises. Retail's defence is cash. *WMT at ~40× forward, above six of the seven mega-cap tech names (2026-02 to 05), was this "parking" effect.*
- **ETF creations and redemptions move whole sectors** (2026-02). When leaders' EPS jumps, the sector gets overweighted; ETF creations then force buying of every constituent by weight, whatever its own EPS, which draws more chasing. Redemptions do the reverse. *Industrials ran far above their FY27 ceilings (ETN, CMI) while cheap software kept falling, Jan–May 2026.* Overweighted sectors fall fast when money rotates out; underweighted ones rebound fast once they stabilise.
- **Who moves what, and when they rebalance** (2025-09; drift threshold that triggers a rebalance):

| Participant | Main price effect | Drift threshold / cadence |
|---|---|---|
| Hedge funds (incl. CTA, stat-arb) | intraday trend and multi-week group moves; direction of gross/net leverage | 3–5%; monthly or event-driven, daily in turmoil |
| Banks / market makers | liquidity; open/close amplification; gamma hedging after closes beyond big strikes | ~5%; weekly–monthly |
| Mutual funds, ETFs | NAV execution makes open and close volume U-shaped; steady inflows; Oct–Dec tax-loss selling | 5–10%; ~quarterly |
| Pensions | stabilising; quarter-/month-end rebalancing | ~10%; semi-annual–annual |
| Insurers, endowments | slow, dampening | 10–20%; ~annual |

  Short-term index direction comes from hedge-fund leverage, dealer gamma and bank positioning, not retail. Redemption selling is price-insensitive.
- **Forced or voluntary buyers?** (2026-12) After a sharp rebound, list who bought. Forced buyers (pension rebalancing, dealers closing negative gamma, index adds, short covering) don't judge fundamentals and stop on a known date or level. The "easy part" (最简单的部分) of a rally ends where they stop; beyond it someone must choose to pay up (付费抬轿子), usually hedge funds with low net exposure, then CTAs at the large trigger. Until voluntary buying shows, plan for a range, not a V. *16–18 Dec 2026: estimated forced demand (~$63bn from pensions by year-end, ~$25bn from dealers) plus good AI news helped lift SPX from under 7,000 to 7,301, close to the ~7,250–7,300 area where the dealer bid ended. How much had been executed was not observable.*
- **Overnight trading (23 hours × 5 days since 2026-12-07)** changes access, not price discovery. *Aug 2026: 8pm–4am turnover was $7.4bn a day (+249% y/y) but < 1% of US volume, concentrated in ~15 large names and sub-$1 stocks, with spreads in low-priced names about ten times the regular session's; over three-quarters of surveyed buy-side traders opposed it.* Large US institutions are mostly absent, so overnight moves don't count for levels.

## 7. Retail

- Retail buy-imbalance streaks typically last 5–6 weeks, then reverse.
- Warning signs: calls >50% of retail opening trades in mega-caps; single-stock call volume exceeding SPY's; record leveraged-ETF inflows (SOXL/TQQQ); HOOD flow surges; retail share of volume near 2021 levels.
- Retail helps in short bursts but doesn't change market structure. Large-account flows set direction ("retail drinks the soup").
- **Korea margin debt / leveraged ETF AUM** works as a global canary for leveraged retail in memory/semis (*Jul 2026: >1.2m margin calls*).
- **A leverage-driven slide ends when the leverage is gone, not at a chart level** (2026-07). Track margin balances, forced-liquidation counts and leveraged-ETF AUM. *Korean leveraged-ETF AUM fell from ~$50bn to ~$16bn before the stampede was judged nearly over.*

## 8. Breadth, concentration, dispersion

- Daily: SPX advancers/decliners, sectors up/11, SOX up/30, NDX up/100, RSP vs SPX.
- "赚指数不赚钱": index records with more YTD decliners than gainers, top-10 >40% of SPX, few stocks at highs, many >20% below highs. *Examples: Oct 2025, May–Jun 2026.*
- **Narrow breadth resolves** in two ways, on average within ~3 months: leaders pause while laggards catch up, or leaders fall hard while laggards rise slowly. Breadth has little predictive value for the index's direction but tells you the index is "失真" (distorted).
- >20 new 52-week lows during a bull market has historically meant weak 3–6 month forward returns. More new lows than highs is a contrarian buy sign only after the index itself has fallen (2026-10).
- **Correlation collapse** (implied correlation near record lows, equal-weight vs cap-weight correlation at a record low) means a stock-picker's market where concentration breeds fragility. Correlation snapping back toward 1 = de-grossing, with no safe havens; cash is the only defence.
- **Count the broken mega-caps** (2025-11). Of the seven, 1–2 below key support = limited drag, expect a range; ~4 = an index correction is likely; 5 = treat it as confirmed. Weight by size and name the next two at risk with their lines.
- **Speculation extremes have a lead time.** After the Nov 2021 gamma/correlation/dispersion extreme SPX rose for another 4–6 weeks before a 10-month bear market. Use an extreme to tighten exits on stretched names, not to call a top (2026-05).
- **De-grossing tell** (2026-03): the sector with the clearest good news falls hardest while the most-shorted one rises. Funds are unwinding pairs, so ignore sector fundamentals that day.
- **RSP's own support in an index sell-off** (2026-03): if equal-weight holds its major zone while SPX and QQQ weaken, only some sectors are selling and the holders lead the rebound. If RSP closes below it, the selling is broad.
- **Defensives rising near a leader's trigger may only be parking.** Let the leader break: if the rest holds, the rotation is real; if everything falls, it was shelter (2026-07).
- Mega-cap tug-of-war: two giants moving opposite each other cancel at index level; both up = takeoff; both down = squat.
- **Concentration masks damage:** with the top 10 ≈ 40% of SPX (highest since 1965, vs ~26% in 2000; Oct 2026), the index behaves like an ETF of a few dozen giants. Watch RSP and IWM for the pain the index hides (*RSP −6.8% from its August high while SPX sat near its high, 2026-10-03*).
- **Divergence test:** the share of members above their 50-DMA falling while the index creeps up usually resolves downward (*60% → 54%, June 2026, as cited*). A warning, not a timer.
- **Washout test for a low** (2026-12): the share of SPX members above their 50-DMA. *It was still 43% at the Nov 2026 low; in every > 10% SPX drawdown since 1990 it had fallen to ~17% or less (BTIG, as cited).* A low without a washout is less trustworthy. A day when everything falls together (*10 Dec 2026: 474 of ~503 members down, all 11 sectors worse than −1%*) is what such a washout looks like, and is not by itself a buy signal.
- **Defensives as the rotation gauge (XLP first, then XLV)** (2026-12). Set a breakdown level on each. If they break while tech rises, money is rotating back into risk and the rebound can run further; if they break while tech also falls, it is a new round of de-risking. XLP is the cleaner read because XLV holds real growers. Shrinking XLP volume near its high says the hiding trade is tiring. *XLP lost 90.4 on 10 Dec 2026 with everything else down (de-risking); it kept slipping on 21 Dec while the index held its rebound (rotation).*
- **Why an index year feels bad:** split the period into the share of down days and the size of the worst days. *Six months to 18 Dec 2026: 54.8% of sessions down (20-year average 45.5%, 2022 peak 59.5%), yet the average up day (+0.76%) beat the average down day (−0.70%); three large down days did most of the damage (JPM).*

## 9. Short interest & squeezes (嘎空 / 轧空)

- Ingredients: high short interest / record ETF shorts + positioning washed out + oversold RSI + a catalyst. Squeezes run until volume on up-days fades. The signature is a volume burst or large daily gains; higher highs on shrinking volume are light buying, not yet a squeeze (*IGV, with its 200-DMA as the watch level, 2026-05*). While a long-semis / short-software pair runs, funds add shorts on every software bounce, so rebounds last only as long as covering does.
- Short interest is two-way fuel: a squeeze if up, an accelerant if down.
- **Read it twice: as % of float and against its own history** (2026-02). At ~1–7% of float even a five-year high can't start a squeeze; it only adds fuel. Squeeze-prone names have double-digit short interest.
- **Covering or buying?** Compare short covering with new longs in the prime-broker report. *4.7:1 with 9 of 11 sectors net sold (GS, June 2026) = leaders squeezed up, not accumulated.*
- **An index short may be a hedge** against long single names. Falling price with futures open interest jumping is new shorts, not longs leaving; at a major support that is squeeze fuel (*IWM ~288–290, Sep 2026*).
- **Check that shorts are still there.** After a long fall many have covered, so the next bounce has less squeeze fuel (*Nasdaq-100 futures shorts dropped sharply into the Dec 2026 low*).
- Most-shorted index ranking (e.g. R2K > SPX > NDX) tells you which rallies hardest on good news.
- Test a sector squeeze thesis against its macro driver (e.g. utilities vs the 10y: if yields fall and the sector still lags, the thesis fails). Squeezes are 1–2 month trades, not 3-year holds.
- Never short "the floor" (地板空).

## 10. Liquidity & order-book depth

- SPX/ES top-of-book depth well below its YTD average = thin bids; moves amplify both ways and rallies are short covering. Recovered depth = buyers back.
- Plumbing signals (repo above administered rates, SRF usage, reserves <$3tn, RRP ≈0) point toward the end of QT. They are often a scapegoat for moves rather than their cause.
- **Rebound-quality test** (2026-11): on a violent up day check hyperscaler and data-centre CDS and book depth. CDS at new highs, a thin book, or a gain made entirely in the pre-market gap = short covering. Falling CDS with a thicker book supports a real turn.

## 11. Credit as a leading equity indicator

- **5y CDS norms:** quality < 100bp; 100–200 elevated; > 200 junk-like; > 600–800 distressed (≈ 40–50%+ implied 5y default probability).
- Track the weakest balance sheet in a narrative as the canary (*ORCL then CoreWeave in the AI-capex cycle*). Bonds trading wider than their rating = the market has re-rated the risk.
- Divergence between neocloud CDS rising and hyperscaler CDS falling = demand being absorbed by the strong.
- HYG closing below its 50- and 100-DMA on rising volume is a same-day sign that the market fears company risk, not only the headline (2025-10).
- Debt from strength (AAA, oversubscribed, tight spread, cash-rich issuer) is efficiency; debt from negative FCF is distress.

## 12. Seasonality & base rates (statistics, not forecasts)

- SPX averages one ≥10% drawdown and 3–5 ≥5% dips per year; 20% = bear market. QQQ beta to SPX ≈ 1.2–1.5.
- September is the worst month on average; October and February are the most volatile; Oct ~26–27 is the average seasonal low; November is the best month on average; Santa rally (last 5 + first 2 sessions) is up ~77% of the time; first half of July is historically strong; late March/early April often marks a low.
- Midterm years: volatility rises into the vote; post-midterm 6–12 month returns have historically been positive.
- *Midterms, as cited: SPX after the vote since 1990 averaged +5.4% over 3 months (up 78% of the time) and was up every time over 6–12 months (JPM, about nine cases); the fourth quarter was up in 21 of 23 midterm years, average ~+7% (Deutsche Bank).*
- Midterm-year October is especially volatile (*2026: a calm first half, then sharp moves in the last two weeks*); a pre-Thanksgiving rebound is common.
- The year-end move often starts warming up after 15 December. Its supports (rebalancing, opex, holiday seasonality) are gone by about the end of January's first trading week, so judge real demand after that (2026-12). Year's losers sold for tax reasons can be bought back in January. Late-December screen: down all year, far below its band, business intact, price flat while volume rises abnormally in a quiet tape = tax-loss shares finding new owners. Watchlist only; still require a pattern (2025-12).
- **The year-end path sets Q1 risk** (2025-11): a December high far above the calendar band makes a Q1 pullback likely, scaled to the overshoot. A year-end rally that loses its breakout base is over, whatever the date.
- *After SOX first falls 20% from a high (15 cases, 2011–2026, JPM as cited 2026-07-21): ~+8% on average after 20 days and ~+11% after 60, but 5 of 15 went past −30% and the worst reached −44%.* A favourable average with a fat tail: scale in.
- Long-run base rates (as cited 2025-12): SPX up in ~79% of years since 1945; $1,000 invested only Nov–Apr since 1945 grew to ~$462k vs ~$16k for May–Oct only; dividend reinvestment is most of the compounding (~$7.3m with it vs ~$0.5m without); FOMC days and the day before (~7% of sessions since 1997) carried a disproportionate share of returns; of the 1999 S&P 500 only ~193 members remain (19 of the NDX-100), so long holds need periodic review; the biggest later gains came from post-crisis entries (2011, 2016, 2018, 2020, 2022, Apr 2025), which only the unlevered could buy.
- Since ~2022 the market partly drives the economy through the wealth effect (more retail, 401k and options money), so pre-2020 seasonal and cyclical patterns have been less reliable (2026-02).
- Check whether a base rate counts intraday lows or closes: the two can give very different odds (*19 of 21 vs about half for one NDX statistic, 2026-06*).
- Use statistics as context and say the sample size. Quants trade them, so they are reflexive, not 刻舟求剑.

## 13. Surveys & sentiment

- BofA FMS: cash < 4% = sell-signal territory; low hedging = hidden scramble risk; record "no crash protection" = complacency.
- Prediction markets (Polymarket) are a third-party cross-check, never a primary input.
- When > 50% of surveyed institutions name the same tail risk, positioning *may* already be defensive, but plan for the risk anyway: the top two risks named for 2025 (trade war, a tech fall) both hit before the rebound (corrected 2026-12).
- **Family-office surveys** (UBS, read 2026-07-11): the most conservative long-horizon money. Read *held* and *planning to add* separately: high exposure with few planned adds is saturation in the leading theme (*AI held by 65%, adding 7%*); planned adds show where the next long-term dollar goes (*infrastructure 16%, robotics 14%; none for space, nuclear or quantum*). A record share planning to change strategic allocation (*60%, vs 27–37% in earlier years*) is a warning. Compare their 12-month risk list with the 5-year one (debt crisis, financial crisis, recession), which shows what they are quietly hedging.
