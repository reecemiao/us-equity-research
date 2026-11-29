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
- **Exclude non-operating gains** (mark-to-market stakes in private AI labs, one-off tax items).
- **Horizon discipline:** use only the current and next FY plus the 5-year growth trend. Discount 3-year+ management promises ("看你信谁").
- **When not to value:** commodity-like EPS (memory: MU, SNDK, where spot prices move daily like oil and EPS revisions swing 30–50%), loss-makers (neoclouds), very-low-base names, and IPOs before full disclosure. Use technicals plus P/S or growth, and say so.
- **Relative value:** put peers on the same multiple to compare (NVDA vs AMD; AVGO vs MRVL; V vs MA vs AXP).
- **Undervalued ≠ buy; rich ≠ short.** Cheap + no growth = value trap (needs visible improvement so institutions will "抬轿子"). Expensive quality (COST, WMT) can stay expensive for years.

## 2. Calendar rule (自然历)

- The market trades **6–12 months forward**. In late year *N*, the year *N+1* band is what matters, and bands **roll up as the calendar advances**.
- Price above the *next*-FY upper bound = "pricing a year early" (提前一年炒 / 顶格). Don't chase. The excess is corrected by price (mean reversion to mid) or by time (时间换空间: ranging until the calendar catches up).
- The same price can be "too early in January, fine by Q3".
- Pricing two years out = overvalued in the current time-space.
- Normalise fiscal-year ends when comparing (e.g. a December FY vs a January FY).

## 3. Index valuation (SPX fair range)

- SPX forward EPS × a P/E band keyed to EPS growth: **18–22× if growth > 10%**, 15–17× for 7–9%, 12–14× for < 5%.
- Use the *next* calendar year's EPS (the market trades it), trimming consensus slightly for a buffer.
- Inside the band = normal oscillation. Above the upper bound = "free excess return" that tends to be taken back. Below the lower bound = clearly undervalued unless EPS is being cut.
- **Stress test:** cut the most concentrated contributor's EPS (e.g. semis −30% ≈ −7–8% of SPX EPS) and recompute the floor.
- Update after every earnings season. *Example: post-Q2-2026, 18–22× 2027 EPS → 6,986–8,539, mid 7,762.*
- **Concentration check:** what share of index EPS growth comes from the top 5–10 names / one sector? If one group supplies most of it, the index "has no retreat" if that group falls, and its EPS has almost no room to miss.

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
| 10 | Update the forward band → levels → plan |

**Interpretation rules**
- A stock at the top of its band needs a big raise to rally. Small beat-and-raise = "不是不好，是不够好" (good, not good enough).
- Richly valued growers are punished on *any* deceleration ("还债行情", paying back the valuation debt).
- Beat + flat reaction = buy-side expected more / already priced (计价太满).
- Same capex raise, different fates (同人不同命): the market rewards capex when returns visibly exceed spend (revenue growth, backlog, disclosed AI run-rates) and punishes it when FCF collapses without disclosure.
- Capex up while revenue misses = "old pit not filled, new pit dug".
- Concrete numbers beat vague promises. Long-term "agreements" are intent, not revenue.
- FCF beats from deferred capex are low quality (a cliff follows).
- Ads/cloud share shifts: wait two quarters before calling a trend ("bigger pie or redistribution?").
- Buy-side vs sell-side timing: sell-side EPS lags. If price breaks a support that fundamentals "should" defend, the buy side is leaving and estimate cuts will follow, so exit.

## 6. Sell-side & institutional views: how to weigh them

- **Data > opinion.** Positioning, flow, credit and options data backed by real money gets high weight. Price targets are context or flow catalysts (clustered upgrades trigger passive/quant buying).
- 12-month PTs are not valuations. Near the PT zone (often = next-year mid band), take profits.
- One downgrade is noise; several at once matter. Upgrades often follow price ("股价一涨利好跟着来").
- Present bulls vs bears side by side, then reconcile with your own band and levels. Celebrity shorts are not a reason to short.
- Media leaks (小作文) are rumours until officially confirmed.
