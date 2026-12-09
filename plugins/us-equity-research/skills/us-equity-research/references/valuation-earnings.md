# Valuation & earnings analysis

## 1. Forward valuation band (前瞻估值)

**Formula:** forward EPS (consensus, adjusted for one-offs) × a P/E range = **low / mid / high** price, for the current fiscal year *and* the next. Run:

```
python scripts/forward_valuation.py --price <p> --eps FY26=<eps> FY27=<eps> --pe <low> <high> [--growth 0.25]
```

**Choosing the multiple** (match it to growth, then sanity-check against the stock's own history):

| Growth regime (3–5y EPS CAGR) | Reference P/E |
|---|---|
| > 25–30% sustained (AI leaders, high-growth semis) | 30–40× |
| ~15–25% | 25–35× |
| ~10–15%, quality / mega-cap | 20–30× |
| 7–10% | 15–20× |
| < 5% / declining | 12–15× or the historical trough; "if growth is 1–3%, buy a REIT" |
| Historical band available | use the stock's own historical forward P/E range (e.g. 22–36×), taken from a calm base period (2018–19, close to the 2010–19 range) and sometimes rounded to a sector norm (20–30×, 30–40×); it says where price sits *most* of the time, not always |
| Utility-like power producers | 15–25× (VST, 2026-05) |
| Energy majors | ~10× when valued at all |

**Adjust the multiple per name when the facts change** (2026-04/05): raise it to the peer level when growth is faster (AXP lifted to the V/MA multiple); cut it when the balance sheet changes (CHTR 5–10×) or next-FY growth is cut (SPOT floor 30× → 25×); a grower that stops beating and raising loses its premium (SOFI could no longer reach 50×). When a band is very wide because EPS tracks activity (brokers), use only the mid.

Rules:
- **Growth sets the multiple.** If growth halves, the old multiple no longer applies. A 50× stock growing 25% becomes a ~30× stock when growth falls to the teens (Davis double kill, 戴维斯双杀: EPS and multiple both fall).
- **Haircut for decelerating growers.** Run a second "safety" set with a ~30% lower multiple (or the long-run historical multiple, e.g. 20×) to find the psychological safety floor. Cost basis should migrate toward that floor: buy large size low, small size high.
- **Mega-cap discount:** the largest market caps are harder to push, so use the lower half of the range ("100-lb backpack vs 10-lb").
- **Ignore upside not in guidance** (e.g. a market that is banned for now) for margin of safety.
- **Exclude non-operating gains** (mark-to-market stakes in private AI labs, one-off tax items). Use adjusted (non-GAAP) EPS for consensus, trend and multiple. Many aggregators leave stake gains in a single stock's current FY; when a year is inflated that way, value on the next FY instead. At index level always strip them, because marks reverse (2026-11). Other one-offs to normalise: tariff refunds inflating 2026 retail EPS, one-time accounting releases (*UBER 2025, an "artificial" decline*), spin-offs that reset the base, and outlier estimates (flag or drop them). A planned conglomerate break-up re-rates the stock before it completes, as segments worth a higher multiple get priced up (HON, 2025-10).
- **EPS revision path.** Keep the last 4–5 snapshots of each FY's consensus. Raised every quarter = healthy beat-and-raise; drifting down every quarter = an operating problem, even when the stock looks cheap on next year (*KGC 2.82 → 2.14 over five snapshots, 2026-02; LULU 16.55 → 12.34, 2026-04*).
- **The path also grades the tool (股性).** Stable snapshots mean the band usually works and price mean-reverts to it. Snapshots that swing hard (*HIMS 1.00 → 0.54, COIN 7.00 → 2.78 over five quarters, 2026-05*) make every report a life-or-death exam (生死大考): technicals only, and keep them out of long-term holdings.
- **Narrative without raises fades.** A story that management keeps re-telling while EPS barely moves loses institutional support when the raise never comes (*ABT −10% on earnings with FY26 EPS trimmed, 2026-01*). EPS squeezed out of cost cuts or layoffs, with slow revenue, is lower quality than growth ("从饭碗里挤出来的EPS"; PYPL, XYZ, 2026-02).
- **Decline-type (衰退型) names:** next-FY EPS below the current FY = peak earnings; flat counts too (*M 2.00 → 1.99, 2025-11; ZM 5.96 → 5.93, 2026-01*). Skip them even when below the band: the valuation keeps falling until EPS bottoms, and capital can ignore them for years while hotter themes exist. Exception: the current year is inflated by a one-off while next year is still being raised ("artificial" decline). Test which it is against the pre-shock run-rate: a commodity or war windfall that fades next year is a genuine decline (*CF nitrogen, OXY, 2026-05*). Re-engage once next-FY EPS approaches the current year and revisions turn up; you pay more, but with evidence that EPS has bottomed.
- **Out-year EPS is a model, not a fact.** When the table rolls in January, the new FY+1 column is trend-only (growth or decline, direction of change) and becomes tradeable by mid-year (2026-01). Next-FY estimates rarely drift far for stable businesses, but swing for commodity earners and short-cycle, price-driven names (memory). Pharma out-year EPS depends on launches that can disappoint ("不保熟").
- **Years-to-grow-into-the-price test:** value the stock at a generous multiple of next-FY EPS. *INTC ~45 vs ~30 even at 30× 2027 EPS (2026-01-24) = roughly three years of growth already in the price*: a policy/news trade, not a fundamental one; use technicals only.
- **Dilution haircut:** when an equity raise or ATM is pending, cut the band 5–10% (META, Oct 2026).
- **Stretched growth:** the same profit delivered over five years instead of two is lower growth, so it earns a lower multiple (applied to power and optical names, Nov 2026).
- **De-rating order:** when deceleration is sensed the P/E is cut first and sell-side EPS cuts follow weeks later; both together is the Davis double kill. This is why "cheap" semis can keep falling. How far growth falls (30% → 15%, → 5%, → 0 or negative) decides the damage.
- **Where in the band:** price at the next-FY mid ≈ 70–80% of the upside already priced (an "aggressive" entry). Above the next-FY ceiling = pricing two years ahead, so fundamental buyers stay away.
- **Horizon discipline:** use only the current and next FY plus the 5-year growth trend. Discount 3-year+ management promises ("看你信谁").
- **When not to value:** commodity-like EPS (memory: MU, SNDK, where spot prices move daily like oil and EPS revisions swing 30–50%), loss-makers (neoclouds), very-low-base names, IPOs before full disclosure, restructurings, asset proxies (a bitcoin-holding company, whose fair-value marks make EPS noise), US-listed Chinese stocks (they always look cheap, but the market won't pay US multiples for their disclosure, governance and delisting risk, 2026-04), and single-launch "news stocks" (a game publisher whose EPS moves with the release date). Use technicals plus P/S or growth, and say so. Commodity producers: if you have a view, trade the commodity, not the company; research the commodity chain to anticipate revisions; for processors, model both ends, input cost and output price (*nitrogen CF vs phosphate/potash MOS, 2026-05*). Energy at ~10× when valued at all (2026).
- **P/S for unprofitable growers** (screening the venture bucket only, because P/S hides funding risk): a quality unprofitable grower's long-run P/S range was put at 30–60× (2026-05), while the >30%-growth tech median was ~12–16× and few sustain > 30× (2026-11). Potential value ≈ 20× year-5 revenue, used only when the 5-year revenue CAGR is > 30%; the multiple steps down as growth slows (20 → 15 → 10 → 5×), and below ~30% CAGR P/S is unsuitable.
- **Relative value:** put peers on the same multiple to compare (NVDA vs AMD; AVGO vs MRVL; V vs MA vs AXP). In homogeneous groups prefer the leader even when #2 looks cheaper: its EPS and ratings are steadier (*SHW over PPG, 2025-11*).

- **Undervalued ≠ buy; rich ≠ short.** Cheap + no growth = value trap (needs visible improvement so institutions will "抬轿子"). Expensive quality (COST, WMT) can stay expensive for years.
- **Table decision rule** (2026-05-03): overvalued on the current FY → check the next FY; fine there → holding into next year is fine; above both → staged profit-taking (阶段性止盈). Undervalued → buy only if you understand the company, growth is positive, and you can wait out the cycle with a stop pattern; never buy undervalued-and-declining.
- **Quality of overvaluation.** When two names are equally above their bands, compare the EPS raises that came with the rally. *AMAT (FY27 raised to 15.6) vs CSCO (FY26 4.14 → 4.20 at 120 against a 90 next-FY ceiling), 2026-05-24:* the concept ride (概念搭车) carries more risk, because without fresh raises the price can't hold, and in a pullback the periphery falls first.

### CAPM line: a quant "red line" for high-beta stocks (2025-10)

An opportunity-cost check, independent of P/E: expected return = Rf + β × (E(Rm) − Rf), with Rf = the 10y yield, β from a quote page (recompute; it drifts) and E(Rm) = 10% (institutions round the ~7–9% long-run SPX return up to get a ceiling, and act before it). Apply it to the prior year-end close: price above that line = return already ahead of the risk taken, a level where models may sell. *TSLA, 2025-10-03: Rf 4.1%, β 2.09 → 16.4% on the 403.84 2024 close ≈ 470 (465–485 on other inputs); the stock was sold abruptly near 470.*
- Use only when revenue is growing and β > 1; never for EPS decliners. Unprofitable growers qualify if revenue grows. In a flat or recessionary EPS outlook, cut E(Rm) below ~7% and every line falls.
- **Beta feedback loop:** a quiet stock whose earnings turn up sees inflows lift its β, which lifts its CAPM return, which draws more institutional money (MU, 2025). The story is the ignition; earnings are the fuel.

## 2. Calendar rule (自然历)

- The market trades **6–12 months forward**. In late year *N*, the year *N+1* band is what matters, and bands **roll up as the calendar advances**.
- Price above the *next*-FY upper bound = "pricing a year early" (提前一年炒 / 顶格). Don't chase. The excess is corrected by price (mean reversion to mid) or by time (时间换空间: ranging until the calendar catches up).
- The same price can be "too early in January, fine by Q3". *TSM, 2026-01-17: FY26 ceiling 367, model FY27 ceiling 453; up to ~370 during 2026 was normal, 400 by February too early (partial trim), 400 by May–August fair, 423–445 by year-end normal.* The faster a stock uses up its year, the more it needs fresh raises to go further.
- **Months ahead (提前交易N个月).** Express overvaluation as the months of future earnings already priced: place the price on the line from the current-FY ceiling to the next-FY ceiling (and beyond). Normal is 6–12 months, 18 is the extreme, and ≥ 24 means something is wrong (2025-12). *AMD 455 vs FY26 ceiling 280 and FY27 ceiling 439 = at least 18 months ahead (2026-05-10); ARM and MCHP ~24; ADI ~17.* Buying there means accepting that much time risk, and the pullback scales with the stretch: a heavily stretched group won't correct mildly, while an un-stretched leader has limited downside.
- Pricing two years out = overvalued in the current time-space.
- Normalise fiscal-year ends when comparing (e.g. a December FY vs a January FY). Off-calendar years roll early: a June-FY stock trades its FY+2 in the second half (MSFT); an August-FY memory name rolls past its peak year in early summer.
- **Pro-rate by calendar month.** Mid-year, the "normal" ceiling sits between this year's and next year's ceilings in proportion to the months elapsed. *Example, 2026-08-09: AMD FY26 ceiling 296, FY27 ceiling 556, so ~480–490 was "normal" in August and 556 by year-end.*
- If a stock never pulls back into last year's zone, the next band rises to meet it: **raise the buy price** as the year rolls rather than waiting for last year's lows. Zones are valid only within the current calendar year.

## 3. Index valuation (SPX fair range)

- SPX forward EPS × a P/E band keyed to EPS growth: **18–22× if growth > 10%** (low-to-mid teens or better puts SPX in the top third of its ~11–24× history; 9–10% is the dividing line), **14–16× for 7–9%, 11–12× for single digits** (changed 2026-06; earlier tables used 16–18× / 13–15× in Dec 2025 and 15–17× / 12–14× later).
- Use the *next* calendar year's EPS (the market trades it), trimming consensus slightly for a buffer.
- Inside the band = normal oscillation. Above the upper bound = "free excess return" that tends to be taken back. Below the lower bound = clearly undervalued unless EPS is being cut.
- **Stress test:** cut the most concentrated contributor's EPS (e.g. semis −30% ≈ −7–8% of SPX EPS) and recompute the floor.
- **Calendar rule for the index.** By the end of year N the index should trade inside the year N+1 band; early in the year that band's top is "too early". *2026-03-07: 2027 EPS 340.67 → 6,132–7,494, so ~6,100–7,500 was the year-end range and 7,500 in March was too early. Dec 2025: SPX ~6,870 sat ~10% above the 2026 ceiling (6,334), already trading 2027.*
- **Zone map.** Combine the band with a Fibonacci retracement of the last big leg: ~−5% (minor), 38.2% ≈ −10% (the normal yearly correction), 61.8% ≈ −15% (deep; when it coincides with the band mid it "should not break"); below the band mid with EPS being cut = the story is broken, so defend rather than bottom-fish. *2025-08-31: 4,835 → 6,508 leg and a 5,098–6,231 band gave ~6,100 / ~5,800 / ~5,400–5,500.* Translate to stocks: SPX −5 / −10 / −15% ≈ large caps −5–10 / −10–15 / −15–25%.
- **A growth cut rescales every level.** About −10 points of EPS growth moves every index zone down ~10% (*~6,100 → ~5,500, 2026-03-07*), and growth that falls below ~9% also drops the multiple tier.
- Update after every earnings season, once the largest EPS contributors (NVDA) have reported. *Examples: post-Q3-2025 (2025-12-06), 2026 EPS ~288 → 5,182–6,334; post-Q4-2025 (2026-03-07), 2027 EPS 340.67 → 6,132–7,494; post-Q1-2026 (2026-06-13), 2027 EPS 365.62 → 6,581–8,043; post-Q2-2026, 18–22× 2027 EPS → 6,986–8,539, mid 7,762; post-Q3-2026 (2026-11-29), 2027 EPS ~405 (+19.1%) → ~7,290–8,910, mid ~8,100.*
- **P/E event or EPS event?** Every external driver (rates, credit, war) reaches the index only through EPS (the long-term trend) or the P/E (medium-term swings). *Oct–Nov 2026: SPX fell to ~18× while 2026–27 EPS was still being raised, a P/E event. Moving to 13–14× would need 2027 growth cut to single digits.* Exit triggers are actual EPS cuts, not price.
- **Equity risk premium:** earnings yield minus the 10y. A very low ERP (< 1% at SPX ~7,700, 2026-10-03, vs a ~3–3.5% norm) can persist while growth (G) is revised up faster than rates (R) rise (Gordon model, P/E ∝ 1/(R−G)). It becomes dangerous when revisions stall.
- **Forward operating margin** leads: the 2022 sell-off began when forward margins peaked, before it showed in reported results. A semis gross-margin reversion (≈70% in 2026 vs a ~55% 15-year average) would cut index EPS through this channel.
- **Haircut the street.** Keep your own index EPS a little below consensus (2026-10: 334 vs street ~362), cross-check several aggregators (FactSet, LSEG, Bloomberg) rather than single banks, and expect consensus to lag a regime change (midterms, a shock) by ~10–15 days.
- **Concentration check:** what share of index EPS growth comes from the top 5–10 names / one sector? If one group supplies most of it, the index "has no retreat" if that group falls, and its EPS has almost no room to miss.

### Sector EPS-growth table (quarterly)

- After each season, rank the 13 sectors by current-FY and next-FY EPS growth (y/y), with the SPX row as the dividing line, and set it beside last quarter's table to see who joined or left the above-SPX group.
- Above-SPX sectors: most names (or the ETF) are acceptable; below-SPX sectors need careful single-name selection (精挑细选). Communication-services names sit inside IT in this table.
- **Ask what consensus hasn't priced yet.** Estimates are collected over days and lag a fresh shock, so stress the sectors carrying index growth. *2026-03-07, a week into the war: Materials (+25% for 2026) carry energy at 40–60% of costs, so oil ≥ $100 for a quarter could cut ~20% of their EPS; IT's +22% assumed AI monetization works (roughly $5 of capex returning $10).* Pass-through is harder after 2020–22 price rises; staples and retail "can take a beating" (经扛经揍). Suspend planned builds in a sector whose main input cost has just shocked until consensus reflects it.
- Ranks move fast: Health Care's 2026 growth was cut to ~5.6% in March 2026, yet it led 2027 at ~22% by November.
- **Trade next year's leaders, not this year's** ("做强不做弱", trade the strong). Prefer structural, simple-to-forecast growth ("选择简单的"): an oil-shock jump in Energy or Materials is event-driven and reverses in next year's column; a low prior-year base (transport, retail) is weaker evidence than leading in both years.
- *Example, 2026-11-29: 2027 sectors above SPX (+19.1%): IT 30.4%, Health Care 21.9%, Retail/Wholesale 21.8%. IT = offence, Health Care = both, Retail = defence.*
- Concentration: NVDA, MU and AVGO supplied ~40–45% of SPX 2027 EPS growth (2026-11-22): "成也信息技术，败也信息技术" (tech makes the index and can break it).

## 4. Earnings preview

1. Why it matters: the read-across to the theme or sector; which narrative it confirms or breaks.
2. The bar: consensus EPS/revenue/guide plus the buy-side whisper. If sell-side lowered the bar, an "easy beat" isn't news.
3. The 2–3 numbers that decide it (e.g. Azure/AWS/Cloud growth, AI revenue, next-year capex language, gross margin, RPO).
4. **Implied move:** `python scripts/position_plan.py implied --price <p> --move <straddle>`. Map ±1σ onto support/resistance. Does the band cross a structural level?
5. Scenarios: what a beat-and-raise vs a miss would do to the levels.
6. Never recommend a position as an earnings bet. Post-earnings direction is ~50/50 ("财报本身不重要，反应很重要"). Don't adjust positions right before the print; don't chase a technical breakout into earnings when the stock is near overvaluation.

## 5. Earnings review checklist

| Step | What to look at |
|---|---|
| 1 | Revenue and EPS vs consensus (and vs the highest estimate) |
| 2 | Segment KPIs: cloud growth, data-centre revenue, comps, regions, ARR/net new ARR, cRPO/RPO, procedures/systems |
| 3 | Margins (gross and operating), mix, one-offs separated out |
| 4 | **Guidance vs consensus: the decisive item.** Beat-the-quarter + miss-the-year = mixed |
| 5 | Capex vs guide and vs consensus; next-year capex language (vague = "自保", defensive) |
| 6 | FCF, debt raised, equity issuance, CDS; inventory and receivables vs revenue (growing faster while customers burn cash = red flag) |
| 7 | Buybacks/dividends (size vs market cap; buybacks topping up EPS) |
| 8 | Disclosure quality: more detail = confidence; vague AI claims = lacking conviction ("叫好不叫座") |
| 9 | **Reaction vs implied move**; after-hours pops into resistance must be confirmed by the next close |
| 10 | Update the forward band (and the 4–5-row revision path) → levels → plan |

**Earnings-season gauges**
- **Revision count** per weekly batch of reporters (current-FY estimates raised vs cut): a strong majority of raises holds up the index's "main beam" (大梁); a near-even split is soft. Thresholds: ≥ ~2/3 raised = healthy; ~50–55% = an early sign (小苗头) that needs more weeks to confirm; < half for consecutive weeks = deteriorating. Discount the small batch at the season's tail (smaller, concept names), and check the sector mix: a strong ratio concentrated in semis isn't broad health (2026-05-03). The count is breadth; cap-weighted index EPS can still rise while it falls (early reporters are the giants), so read both.
  - *Q3-2025 run (raised/cut): 25/9, 17/5, 20/17, 45/25, 43/17, 3/8, 9/5.*
  - *Q4-2025 run: 9/2, 10/9, 33/20, 26/22, 24/16, 5/11, 7/20, a turn from two-thirds to under half (2026-01-17 → 02-28), while 2026 SPX EPS still edged up (+11.8% → +12.6%).*
  - *Q1-2026 run: 16/4, 23/15, 49/21, 30/21, 7/3, 9/6. Q3-2026 run: 13/6, 23/14, 49/20, 33/23, 6/6.*
- **Season order:** big banks first (they read credit and the economy), then mega-cap tech and index heavyweights in weeks 2–3, then the rest; NVDA and the big retailers come last, so the index verdict waits for them.
- **Table colour:** a table mostly above the band (red) means the market is close to stalling ("one more push, then a pullback"); a whole group red at once (*the broad table 2025-10-26; semis 2026-05-03*) has preceded a pullback each time, timing unknown. Many names below the band (blue) means panic is nearly spent. Low-beta laggards jumping above their bands (*F, GM, 2025-10*) is an overheating sign.

**Interpretation rules**
- A stock at the top of its band needs a big raise to rally. Small beat-and-raise = "不是不好，是不够好" (good, not good enough).
- Richly valued growers are punished on *any* deceleration ("还债行情", paying back the valuation debt). Three outcomes for a stock far above its band: beat-and-raise → it can still spike; in line → it usually gives back; cut → it crashes. No company raises forever ("总会碰到鬼").
- **Flow sell-off or fundamental one? Check whether EPS was cut.** *Feb 2026 AI-disruption sell-off: software, travel and ad-tech names with estimates still rising (HUBS, BKNG) were liquidity and narrative selling that rebounds fast once the story flips; names with estimates cut (UPST, PINS) were fundamental, so don't bottom-fish them.*
- Beat + flat reaction = buy-side expected more / already priced (计价太满).
- Same capex raise, different fates (同人不同命): the market rewards capex when returns visibly exceed spend (revenue growth, backlog, disclosed AI run-rates) and punishes it when FCF collapses without disclosure.
- Capex up while revenue misses = "old pit not filled, new pit dug".
- Concrete numbers beat vague promises. Long-term "agreements" are intent, not revenue.
- FCF beats from deferred capex are low quality (a cliff follows).
- Ads/cloud share shifts: wait two quarters before calling a trend ("bigger pie or redistribution?"). Ad growth slowing but still positive is a warning, not a decline.
- Every report is a gate for a richly valued grower ("过鬼门关"): high growth → slowing → ordinary stock is the standard blow-up path (TTD, PLTR precedents). Company roadmaps that lift out-year EPS are the carrot the market chases until a print disproves them.
- Buy-side vs sell-side timing: sell-side EPS lags. If price breaks a support that fundamentals "should" defend, the buy side is leaving and estimate cuts will follow, so exit.

## 6. Sell-side & institutional views: how to weigh them

- **Data > opinion.** Positioning, flow, credit and options data backed by real money gets high weight. Price targets are context or flow catalysts (clustered upgrades trigger passive/quant buying). Among opinions, weight those with accountability: client-facing strategists whose clients move money on a wrong call, with a checkable record ("mostly right is enough"; a Goldman HF-coverage head's 2026 "responsible bull" view, 2025-12).
- **Analyst coverage thinning** across a group (solar, 2025-11) is a fade signal: the market won't bid for uncertainty nobody models.
- 12-month PTs are not valuations. Near the PT zone (often = next-year mid band), take profits.
- One downgrade is noise; several at once matter. Upgrades often follow price ("股价一涨利好跟着来").
- Present bulls vs bears side by side, then reconcile with your own band and levels. Celebrity shorts are not a reason to short.
- Media leaks (小作文) are rumours until officially confirmed.
- Sell-side research is a product and leans optimistic ("王婆卖瓜，自卖自夸"). Retail is buy-side: haircut rosy data. Red flag: estimates not cut after gross margins start falling or capex misses. Cluster upgrades and SPX target raises after big EPS upgrades are narrative tailwinds, not valuation inputs.
- In an IPO, the price institutions accept reveals their real base case; the bank "high case" is for show. Read what the underwriter emphasises in the roadshow as the real pitch.
- For capex-driven suppliers, sell-side EPS often assumes the most optimistic customer capex path (buy-side vs sell-side gaps of ~$100bn for one hyperscaler's 2027 capex, Jul 2026), so don't value cyclicals on it.
