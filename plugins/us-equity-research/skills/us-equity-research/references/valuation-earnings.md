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
| Historical band available | use the stock's own historical forward P/E range (e.g. 22–36×) |

Rules:
- **Growth sets the multiple.** If growth halves, the old multiple no longer applies. A 50× stock growing 25% becomes a ~30× stock when growth falls to the teens (Davis double kill, 戴维斯双杀: EPS and multiple both fall).
- **Haircut for decelerating growers.** Run a second "safety" set with a ~30% lower multiple (or the long-run historical multiple, e.g. 20×) to find the psychological safety floor. Cost basis should migrate toward that floor: buy large size low, small size high.
- **Mega-cap discount:** the largest market caps are harder to push, so use the lower half of the range ("100-lb backpack vs 10-lb").
- **Ignore upside not in guidance** (e.g. a market that is banned for now) for margin of safety.
- **Exclude non-operating gains** (mark-to-market stakes in private AI labs, one-off tax items). Use adjusted (non-GAAP) EPS for consensus, trend and multiple. Many aggregators leave stake gains in a single stock's current FY; when a year is inflated that way, value on the next FY instead. At index level always strip them, because marks reverse (2026-11). Other one-offs to normalise: tariff refunds inflating 2026 retail EPS, spin-offs that reset the base, and outlier estimates (flag or drop them).
- **EPS revision path.** Keep the last 4–5 snapshots of each FY's consensus. Raised every quarter = healthy beat-and-raise; drifting down every quarter = an operating problem, even when the stock looks cheap on next year.
- **Decline-type (衰退型) names:** next-FY EPS below the current FY = peak earnings. Skip them even when below the band: the valuation keeps falling until EPS bottoms. Exception: the current year is inflated by a one-off while next year is still being raised ("artificial" decline). Re-engage once next-FY EPS approaches the current year and revisions turn up; you pay more, but with evidence that EPS has bottomed.
- **Dilution haircut:** when an equity raise or ATM is pending, cut the band 5–10% (META, Oct 2026).
- **Stretched growth:** the same profit delivered over five years instead of two is lower growth, so it earns a lower multiple (applied to power and optical names, Nov 2026).
- **De-rating order:** when deceleration is sensed the P/E is cut first and sell-side EPS cuts follow weeks later; both together is the Davis double kill. This is why "cheap" semis can keep falling. How far growth falls (30% → 15%, → 5%, → 0 or negative) decides the damage.
- **Where in the band:** price at the next-FY mid ≈ 70–80% of the upside already priced (an "aggressive" entry). Above the next-FY ceiling = pricing two years ahead, so fundamental buyers stay away.
- **Horizon discipline:** use only the current and next FY plus the 5-year growth trend. Discount 3-year+ management promises ("看你信谁").
- **When not to value:** commodity-like EPS (memory: MU, SNDK, where spot prices move daily like oil and EPS revisions swing 30–50%), loss-makers (neoclouds), very-low-base names, IPOs before full disclosure, restructurings, and asset proxies (a bitcoin-holding company). Use technicals plus P/S or growth, and say so. Commodity producers: if you have a view, trade the commodity, not the company; energy at ~10× when valued at all (2026).
- **P/S for unprofitable growers** (screening the venture bucket only, because P/S hides funding risk): a quality unprofitable grower's long-run P/S range was put at 30–60× (2026-05), while the >30%-growth tech median was ~12–16× and few sustain > 30× (2026-11). Potential value ≈ 20× year-5 revenue, used only when the 5-year revenue CAGR is > 30%; the multiple steps down as growth slows (20 → 15 → 10 → 5×), and below ~30% CAGR P/S is unsuitable.
- **Relative value:** put peers on the same multiple to compare (NVDA vs AMD; AVGO vs MRVL; V vs MA vs AXP).
- **Undervalued ≠ buy; rich ≠ short.** Cheap + no growth = value trap (needs visible improvement so institutions will "抬轿子"). Expensive quality (COST, WMT) can stay expensive for years.

## 2. Calendar rule (自然历)

- The market trades **6–12 months forward**. In late year *N*, the year *N+1* band is what matters, and bands **roll up as the calendar advances**.
- Price above the *next*-FY upper bound = "pricing a year early" (提前一年炒 / 顶格). Don't chase. The excess is corrected by price (mean reversion to mid) or by time (时间换空间: ranging until the calendar catches up).
- The same price can be "too early in January, fine by Q3".
- Pricing two years out = overvalued in the current time-space.
- Normalise fiscal-year ends when comparing (e.g. a December FY vs a January FY). Off-calendar years roll early: a June-FY stock trades its FY+2 in the second half (MSFT); an August-FY memory name rolls past its peak year in early summer.
- **Pro-rate by calendar month.** Mid-year, the "normal" ceiling sits between this year's and next year's ceilings in proportion to the months elapsed. *Example, 2026-08-09: AMD FY26 ceiling 296, FY27 ceiling 556, so ~480–490 was "normal" in August and 556 by year-end.*
- If a stock never pulls back into last year's zone, the next band rises to meet it: **raise the buy price** as the year rolls rather than waiting for last year's lows. Zones are valid only within the current calendar year.

## 3. Index valuation (SPX fair range)

- SPX forward EPS × a P/E band keyed to EPS growth: **18–22× if growth > 10%** (low-to-mid teens or better puts SPX in the top third of its ~11–24× history; 9–10% is the dividing line), **14–16× for 7–9%, 11–12× for single digits** (changed 2026-06; previously 15–17× and 12–14×).
- Use the *next* calendar year's EPS (the market trades it), trimming consensus slightly for a buffer.
- Inside the band = normal oscillation. Above the upper bound = "free excess return" that tends to be taken back. Below the lower bound = clearly undervalued unless EPS is being cut.
- **Stress test:** cut the most concentrated contributor's EPS (e.g. semis −30% ≈ −7–8% of SPX EPS) and recompute the floor.
- Update after every earnings season, once the largest EPS contributors (NVDA) have reported. *Examples: post-Q1-2026 (2026-06-13), 2027 EPS 365.62 → 6,581–8,043; post-Q2-2026, 18–22× 2027 EPS → 6,986–8,539, mid 7,762; post-Q3-2026 (2026-11-29), 2027 EPS ~405 (+19.1%) → ~7,290–8,910, mid ~8,100.*
- **P/E event or EPS event?** Every external driver (rates, credit, war) reaches the index only through EPS (the long-term trend) or the P/E (medium-term swings). *Oct–Nov 2026: SPX fell to ~18× while 2026–27 EPS was still being raised, a P/E event. Moving to 13–14× would need 2027 growth cut to single digits.* Exit triggers are actual EPS cuts, not price.
- **Equity risk premium:** earnings yield minus the 10y. A very low ERP (< 1% at SPX ~7,700, 2026-10-03, vs a ~3–3.5% norm) can persist while growth (G) is revised up faster than rates (R) rise (Gordon model, P/E ∝ 1/(R−G)). It becomes dangerous when revisions stall.
- **Forward operating margin** leads: the 2022 sell-off began when forward margins peaked, before it showed in reported results. A semis gross-margin reversion (≈70% in 2026 vs a ~55% 15-year average) would cut index EPS through this channel.
- **Haircut the street.** Keep your own index EPS a little below consensus (2026-10: 334 vs street ~362), cross-check several aggregators (FactSet, LSEG, Bloomberg) rather than single banks, and expect consensus to lag a regime change (midterms, a shock) by ~10–15 days.
- **Concentration check:** what share of index EPS growth comes from the top 5–10 names / one sector? If one group supplies most of it, the index "has no retreat" if that group falls, and its EPS has almost no room to miss.

### Sector EPS-growth table (quarterly)

- After each season, rank the 13 sectors by current-FY and next-FY EPS growth (y/y), with the SPX row as the dividing line, and set it beside last quarter's table to see who joined or left the above-SPX group.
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
- **Revision count** per weekly batch of reporters (current-FY estimates raised vs cut): a strong majority of raises holds up the index's "main beam" (大梁); a near-even split is soft. *2026 Q3 run: 13/6, 23/14, 49/20, 33/23, 6/6.*
- **Table colour:** a table mostly above the band (red) means the market is close to stalling ("one more push, then a pullback"); many names below the band (blue) means panic is nearly spent.

**Interpretation rules**
- A stock at the top of its band needs a big raise to rally. Small beat-and-raise = "不是不好，是不够好" (good, not good enough).
- Richly valued growers are punished on *any* deceleration ("还债行情", paying back the valuation debt).
- Beat + flat reaction = buy-side expected more / already priced (计价太满).
- Same capex raise, different fates (同人不同命): the market rewards capex when returns visibly exceed spend (revenue growth, backlog, disclosed AI run-rates) and punishes it when FCF collapses without disclosure.
- Capex up while revenue misses = "old pit not filled, new pit dug".
- Concrete numbers beat vague promises. Long-term "agreements" are intent, not revenue.
- FCF beats from deferred capex are low quality (a cliff follows).
- Ads/cloud share shifts: wait two quarters before calling a trend ("bigger pie or redistribution?"). Ad growth slowing but still positive is a warning, not a decline.
- Every report is a gate for a richly valued grower ("过鬼门关"): high growth → slowing → ordinary stock is the standard blow-up path (TTD, PLTR precedents). Company roadmaps that lift out-year EPS are the carrot the market chases until a print disproves them.
- Buy-side vs sell-side timing: sell-side EPS lags. If price breaks a support that fundamentals "should" defend, the buy side is leaving and estimate cuts will follow, so exit.

## 6. Sell-side & institutional views: how to weigh them

- **Data > opinion.** Positioning, flow, credit and options data backed by real money gets high weight. Price targets are context or flow catalysts (clustered upgrades trigger passive/quant buying).
- 12-month PTs are not valuations. Near the PT zone (often = next-year mid band), take profits.
- One downgrade is noise; several at once matter. Upgrades often follow price ("股价一涨利好跟着来").
- Present bulls vs bears side by side, then reconcile with your own band and levels. Celebrity shorts are not a reason to short.
- Media leaks (小作文) are rumours until officially confirmed.
- Sell-side research is a product and leans optimistic ("王婆卖瓜，自卖自夸"). Retail is buy-side: haircut rosy data. Red flag: estimates not cut after gross margins start falling or capex misses. Cluster upgrades and SPX target raises after big EPS upgrades are narrative tailwinds, not valuation inputs.
- In an IPO, the price institutions accept reveals their real base case; the bank "high case" is for show. Read what the underwriter emphasises in the roadshow as the real pitch.
- For capex-driven suppliers, sell-side EPS often assumes the most optimistic customer capex path (buy-side vs sell-side gaps of ~$100bn for one hyperscaler's 2027 capex, Jul 2026), so don't value cyclicals on it.
