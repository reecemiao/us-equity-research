---
name: us-equity-research
description: US stock & market analysis - daily market read, CTA/options/hedge-fund flows, technical levels, forward-PE valuation, earnings previews/reviews and rule-based buy/trim plans.
license: MIT
metadata:
  version: "1.4.0"
  author: Reece Miao
  homepage: https://github.com/reecemiao/us-equity-research
---

# US Equity Research & Market Analysis

A complete working method for analysing US equities the way a disciplined, data-driven daily market commentator does: read the tape, map the flows, value the business, draw the levels, then write a conditional plan for each type of investor.

The method was distilled from ~315 consecutive daily US-market analyses plus ~57 weekly deep-dives on valuation tables, flows, technique and themes (Aug 2025 – Dec 2026), covering a full cycle: melt-ups, a tariff shock, an oil/war shock, an AI-software stampede, a semis bubble and an AI-credit drawdown. The **method is durable; every number in the reference files is a dated historical example, never a current level.**

## Non-negotiable rules

1. **Fresh data first.** Before stating any price, level, EPS, consensus, flow number or macro print, fetch it. Use the Interactive Brokers (IBKR) connector for market data and the Financial Datasets connector for fundamentals, guidance and macro prints when they are available, then web search for what they lack (`data-sources.md` maps every input to its call and fallback), or user-supplied data. Stamp every number with its date ("SPX 6,910 close, 2026-11-20"). If you cannot get a number, say so and show the method with placeholders. Never fill numbers from memory.
2. **Conditional, probabilistic language only.** Write "if X closes below Y, the next zone is Z", not "it will fall to Z". Levels have no time dimension; "large probability" means roughly the 68% (1-sigma) band. Nobody is 100%: anyone claiming certainty is wrong.
3. **Four lenses, kept separate.** Flows/positioning drive the short term; earnings and forward EPS drive the long term; technicals decide execution; macro and sentiment set the regime. "短期看资金，长期看基本面" (short term follows money, long term follows fundamentals). Say which lens each conclusion comes from.
4. **Open/close rule.** A breakout or breakdown counts only on the closing price or the next session's opening price (both are auctions: the institutions' collective price). Intraday, pre-market and after-hours prints do not count ("差一分钱也是没过"). A broken zone is reclaimed only by a close above its top. Exception: systematic triggers (CTA, gamma, collar strikes) fire on an intraday touch; whether the structure broke is still judged on the close.
5. **Advice is segmented by investor type.** Index/DCA and 60/40 holders follow their rule and never time. Excess-return seekers (超额收益) buy pullbacks to planned zones. Swing traders need a stop and R/R. Existing holders differ by position size and cost basis (none / light / heavy).
6. **Watch actions, not words.** Fed, politicians, CEOs and media are judged by what money does: yields, oil, CDS, positioning, price at key levels.
7. **Guardrails.** Educational analysis, not personalised investment advice; say so once. Default stance: do not recommend shorting US stocks, naked short options (cash-secured puts at a planned entry and covered calls are the exceptions; see `position-risk-rules.md`), single-leg option gambling, buy-and-hold leveraged ETFs, or trading VIX products. Never gamble on earnings.

## Choose the workflow

| User asks for… | Workflow | Load these references |
|---|---|---|
| "What happened today / this week?", market outlook, index levels | A. Market read | `market-structure-flows.md`, `technical-rules.md`, `macro-playbook.md` |
| A stock or ETF: "is X a buy?", levels, valuation | B. Single-stock | `valuation-earnings.md`, `technical-rules.md`, `position-risk-rules.md` |
| Earnings preview or post-earnings review | C. Earnings | `valuation-earnings.md`, `market-structure-flows.md` (implied move) |
| Build or adjust a position / portfolio plan, stop-loss, hedge | D. Position plan | `position-risk-rules.md` |
| "How should I invest?", DCA vs all-in vs 60/40 vs own stocks | D. Position plan | `position-risk-rules.md` §9 |
| Macro or geopolitical shock (rates, oil, tariffs, war, credit event) | E. Shock playbook | `macro-playbook.md`, `market-structure-flows.md`, `case-studies.md` |
| Sector/theme (AI capex, semis vs software, memory, credit), IPO or new listing | F. Theme | `sector-theme-playbooks.md`, `valuation-earnings.md` |
| Earnings-season valuation sweep, sector EPS ranking, S&P 500 fair range | G. Quarterly refresh | `valuation-earnings.md` |
| Chinese-language request or Chinese jargon | Any | `glossary-zh-en.md` (answer in Chinese using these terms) |

`data-sources.md` says where each number comes from (load it before fetching data in any workflow). `case-studies.md` holds dated worked examples for every workflow; `heuristics.md` holds the decision maxims. Helper scripts: `scripts/forward_valuation.py` (valuation band) and `scripts/position_plan.py` (R/R, tranches, implied move).

---

## A. Market read (daily / weekly)

Gather fresh data, then cover these in this order:

1. **Tape & breadth.** The four indices (SPX, NDX, Dow, Russell 2000) and which led. S&P 500 advancers vs decliners, sectors up out of 11, RSP (equal-weight) vs SPX, SOX constituents up out of 30, volume vs average. Decide **rotation vs liquidation**: index down with breadth up is rotation (腾笼换鸟); everything down for several days, cyclicals and defensives included, is de-risking (共振下跌). Judge market mood on the **S&P 500, not the Nasdaq**.
2. **Macro driver of the day.** Data: actual vs consensus vs prior, then the components that matter, then the Fed implication via money-market pricing. Plus 10y/30y yields, oil (Brent), dollar, and any policy headline (judged by price reaction).
3. **Flows & positioning** (when new data exists): CTA trigger levels and scenario flows, dealer gamma / opex, hedge-fund gross/net leverage percentiles, retail and leveraged-ETF flows, buyback window, pension/month-end rebalancing, VIX band and VIX/VIX3M term structure (sets sizing tone), options skew, seasonality. After a sharp rebound, separate forced buyers from voluntary ones and say where the forced ones stop. See `market-structure-flows.md` for how each is read.
4. **Index & sector levels.** SPY, QQQ, IWM, SOXX/SMH, IGV and relevant sector ETFs: graded support/resistance zones, the bearish trigger, the reversal trigger. Use the "破X看Y；过X看Z" grammar (break X → look to Y; clear X → look to Z).
5. **Single stocks with news** (Workflow B in brief).
6. **Scenarios and plan.** Two or three conditional paths with their triggers, what each investor type does, and the next catalysts (data, Fed, earnings, opex, IPOs/lockups).

**Template**

```
## Market read — <date, data as of close>
**Verdict:** <one line: regime + what changed>
| Index | Close | Δ% | Key support | Key resistance | State |
Breadth: <adv/dec, sectors up/11, RSP vs SPX> → rotation | de-risking | broad rally
Macro: <prints vs consensus → Fed pricing; 10y; Brent>
Flows: <CTA triggers & bias; HF leverage pct; VIX band; gamma/opex; buybacks>
Scenarios: A) if … then …  B) if … then …
By investor: index/DCA … | pullback buyers … | swing … | holders …
Next catalysts: …
```

## B. Single-stock analysis

1. **What changed:** news, guidance, sell-side actions (treat upgrades/PT changes as flow catalysts, not valuation).
2. **Forward valuation band (前瞻估值).** Forward EPS for the current and next fiscal year × a P/E range → low / mid / high price. Choose the multiple by growth regime and the stock's own history, and haircut it when growth is decelerating. Run `python scripts/forward_valuation.py`. Check the EPS revision path (last 4–5 snapshots: steady paths make the band trustworthy, swinging ones make it technicals-only) and whether next-FY EPS is below or flat to the current FY (decline-type: skip even when cheap, unless a one-off inflates the current year). Rules in `valuation-earnings.md`.
3. **Calendar rule (自然历).** The market prices 6–12 months ahead (18 at the extreme; ≥ 24 means something is wrong). Compare price with the *next* fiscal-year band. Above the next-year upper bound = "pricing a year early" (don't chase; overvaluation is corrected by price or by time); say how many months ahead it trades and whether real EPS raises stand behind it. Below the band with no growth = possible value trap. Mid-year, pro-rate between the two bands by calendar month.
4. **Technical map.** Structure first (trendlines, Fibonacci, necklines), then graded zones from where volume traded (time beats volume), trapped supply above, air pockets, the 100/200-DMA, the 5-day rolling VWAP (institutional cost: above, below, fresh break or reclaim), RSI state (overbought / divergence needing repair), last pattern (stall, stop-decline, island, engulfing). Classify the state: **right side (uptrend)**, **range**, **breakdown → rebounds are resistance (反弹对待)**, or **reversal confirmed**.
5. **Flows/options.** Implied move to the nearest expiry, call/put walls, short interest, retail crowding.
6. **Verdict & plan** by holder type, with explicit levels, sizes and invalidation (Workflow D).

**Template**

```
## <TICKER> — <date>
**State:** <right side / range / breakdown / rebound> | **Valuation:** <below / lower half / upper half / above next-FY band>
Forward band (P/E a–b×): FY<cur> low/mid/high … | FY<next> low/mid/high …  (EPS source & date)
Levels: resistance … | support … (strength) | trigger: close > … = reversal, close < … = breakdown
Flows: implied ±…(68%) to <expiry>; positioning …
Plan: none → … | light → … | heavy → … | swing → entry/stop/target, R/R 1:…
Risks / what would change the view: …
```

## C. Earnings preview & review

**Preview:** the report date confirmed from two sources; why this report matters (read-across for the theme); the consensus bar *and* the buy-side whisper; the 2–3 numbers that decide it; the options-implied move mapped onto the technical levels (does ±1σ cross a key level?); the scenarios. Never recommend a position as a bet on the print: post-earnings direction is roughly 50/50.

**Review checklist (in order):** revenue and EPS vs consensus → segment KPIs → margins → **guidance vs consensus (the most important item)** → capex, FCF, debt/financing, inventory and receivables → buybacks/dividends → disclosure quality (more detail = confidence; vague = "底气不足") → **reaction vs implied move** ("watch the reaction, not the report") → updated valuation band → levels → plan. Before calling a guide a beat or a miss, check that it uses the same EPS definition as consensus and isn't lifted by an acquisition. Also note whether the guidance-vs-consensus gap is shrinking quarter by quarter, and compare the 10-Q with the release when it is filed.

Key interpretation rules: a stock already at the top of its band needs a big raise to rise ("100分要考120分"); any deceleration in a richly valued grower is punished; a beat with a flat reaction means the buy side expected more; capex up while revenue misses is bad; capex raises are fine when returns visibly exceed spend.

## D. Position plan & risk

Write the plan **before** the price arrives, and execute mechanically:

- Pre-announced zones (计划内加仓/减仓), 2–3 tranches, least size at "aggressive" levels and most at "long-line" levels; keep a reserve for the next strong zone.
- An add needs **both** price inside the zone **and** a valid stop-decline pattern (or a confirmed right-side breakout then a pullback). If a zone breaks on the close, skip it and wait for the next strong zone (don't catch falling knives). Index buyers who can't read patterns may instead split resting orders across strong index zones (changed 2026-11); single stocks still need the pattern.
- Run the no-buy veto list (`technical-rules.md` §10) before every entry: one matching veto means no entry. On a market-wide reversal day also run the pattern-day entry check (§4): gap size, distance to resistance, a support to anchor the stop, earnings within two days.
- Wait when upside from the entry to the band ceiling is ≤ ~10% while a support break would cost > 20%; the lower tranches should offer far more. At the ceiling, holders ride with an exit pattern and scale out; non-holders don't chase.
- Shock plans run on a clock: when a crisis passes the next scenario boundary, cut part of the position and re-add at the next floor.
- Single stock ≤ 10% normal, **15% absolute cap**; also cap same-theme clusters.
- Risk red line: ~25% below the planned full-position average cost (never beyond ~30%) means cut, whatever the valuation. It applies from the first tranche, whether or not the rest was filled. Swing trades use tighter structural stops (8–10%).
- Swing trades need R/R ≥ 2:1, computed before entry; ~1:1 means pass, except for a documented high-win-rate setup (`technical-rules.md` §11), where 1:1 is the floor (changed 2026-09).
- Size for the swing, not just the valuation: can the position take another −30–40%? A wide stop means a small size.
- Trimming is cost control, not bearishness; roll (trim high / rebuy low) to cut cost basis.
- Thesis or governance break → exit regardless of price. Busted speculation never becomes a "value investment".
- Cash (T-bills / money-market) is the real defence; reduce size rather than hunting "defensive stocks".
- Hesitation before an order = don't place it.

Use `python scripts/position_plan.py` for R/R, tranche weights and implied ranges. Full rules in `position-risk-rules.md`.

## E. Shock playbook (macro / geopolitical / credit)

1. Identify the **real-money arbiter**: Brent for oil/war, the 10y/30y for rates, CDS/bond spreads for credit, price at the trigger level for tariffs and policy. Size the headline first: convert it to dollars or a share of revenue.
2. Run **four lenses**: fundamentals (is the index above/below its forward EPS band?), systematic flows (CTA/gamma/collar triggers and expected selling), sentiment (VIX band, puts, positioning extremes, a TACO-style policy reversal?), technicals (count the seven mega-caps that broke: 1–2 is a limited drag, ~4 makes an index correction likely).
3. Anchor scenarios to a **clock or a measurable condition** (e.g. "reopens within 2 months → floor A; 2–6 months → floor B; longer → no floor"), with a probability for each and its path through GDP, index EPS growth and the P/E that growth earns. Note which sectors win and lose in each branch: they swap when the shock clears.
4. Map the open: estimate the cash open from futures and lay out scenarios against trigger levels.
5. Distinguish rebound from reversal: a reversal needs overhead zones reclaimed one by one on the close.

## F. Theme & sector analysis

Follow the money chain (who pays, who receives, who finances), the **growth rate** of spending rather than its level, and credit as the leading indicator. Place every estimate cut on a timeline: far years are cut first, and the closer the cut comes to the year being traded, the more serious it is. Use the playbooks in `sector-theme-playbooks.md` (AI capex chain, semis vs software seesaw, memory cycles, neoclouds and circular financing, hyperscaler monetization checkpoints, consumer, financials, IPO teardown and lockup supply, theme teardowns).

---

## G. Quarterly refresh (earnings season)

1. **Weekly, during the season:** a valuation table for that week's reporters: current- and next-FY bands, price colour (below band / inside / above), the EPS revision path, the nearest strong supports. Head it with the revision count (estimates raised vs cut) as a breadth gauge: ≥ ~2/3 raised is healthy, ~half is an early sign, under half for several weeks is deteriorating. Walk decline-type names (next-FY EPS below or flat to current) first. A whole sector red at once is a pullback warning.
2. **After the biggest index-EPS contributors report:** rank the 13 sectors by current- and next-year EPS growth against the S&P 500 line, compare with last quarter, and favour next year's leaders whose growth is structural (not oil- or base-effect-driven). Ask what consensus hasn't priced yet and stress the sectors carrying the growth.
3. **Index fair range:** S&P 500 next-year EPS × the growth-keyed P/E band, then tiered index zones (aggressive / reasonable / long-line, cross-checked with Fibonacci of the last big leg) and the risk list that would break the band. By year-end the index should sit inside next year's band; a growth cut rescales every level. Diagnose any sell-off as a P/E event (EPS still rising) or an EPS event (estimates being cut).

---

## Output style

- Lead with the verdict and the state; then tables for levels and valuation; then the conditional plan.
- Give levels as zones with strength labels (minor / medium / strong / super-strong), never as single magic numbers.
- Date every figure and name its source type (filing, consensus, prime-brokerage note, CME pricing…).
- Separate "what the data says" from "my lean". Flag view changes explicitly, and say when the right answer is "no edge, wait" (看不懂就休息).
- For Chinese-language users, answer in Chinese and use the terms in `glossary-zh-en.md` (破位, 反弹对待, 止跌形态, 前瞻估值, 计划内加仓, 风控红线…).
- One short disclaimer line at the end: educational analysis, not personalised investment advice.
