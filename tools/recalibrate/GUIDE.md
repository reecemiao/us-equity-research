# Recalibrating the skill from new transcripts

This is the procedure used to build v1.0.0 (299 transcripts) and to update the skill as new episodes arrive. The transcript folder, the ingest log and any personal data live outside this repo; the scheduled task that runs this guide supplies their IDs.

## 1. Extraction (one pass per batch of transcripts)

Read **every new transcript in full**. With more than ~10 files, split them into batches of ≤ 30 and give each helper agent this brief:

> You are helping maintain an "equity research & US market analysis" Agent Skill distilled from a Chinese-language daily US-stock commentary series. Read EVERY transcript in your batch IN FULL (no skimming; retry a failed read once, then record it) and extract reusable analytical methodology. Capture, with Chinese terms plus English translation:
> 1. Daily/weekly analysis workflow and order of coverage.
> 2. Market-structure and flow indicators (CTA triggers, dealer gamma/opex, options skew/implied move, VIX, breadth, HF gross/net leverage, retail, buybacks, rebalancing, seasonality, short interest, surveys) and how each is interpreted, with thresholds and dates.
> 3. Macro inputs (rates, Fed, oil, tariffs, geopolitics, credit, data) and how they link to equities.
> 4. Technical rules: support/resistance grading, breakout and breakdown confirmation, targets, moving averages, patterns, volume.
> 5. Fundamentals and earnings: forward valuation bands, guidance vs consensus, capex, FCF, implied moves, sector narratives.
> 6. Sell-side and institutional views referenced, and how they are weighed.
> 7. Position management and risk rules (planned adds/trims, tranches, stops, red lines, hedging), exact where stated.
> 8. Recurring heuristics, sayings, mental models and admitted mistakes.
> 9. Recurring tickers/ETFs and their role.
> 10. 2–4 concise dated worked examples.
> 11. New glossary terms (Chinese → meaning).
> Paraphrase in English; never copy long passages. Date every number. Flag anything that **changes or contradicts** earlier practice. Finish with a Coverage table (one row per file: date + one-line gist) and any failed reads.

## 2. Diff against the current skill

For each batch's notes, compare against `SKILL.md` and `references/*.md` and sort every finding into:

| Bucket | Action |
|---|---|
| **New** method, indicator, threshold, rule, sector playbook, glossary term | Add it to the matching reference file (or `SKILL.md` if it changes a workflow) |
| **Changed** practice (a threshold moved, a rule tightened or dropped, a view reversed) | Update the text; where it matters, note "(changed YYYY-MM)" so the evolution is visible |
| **Confirming** evidence for existing content | No edit (at most refresh a dated example if the new one is clearly better) |
| **One-off** market commentary or stock calls with no reusable method | Ignore |

Add 1–3 of the best new worked examples to `references/case-studies.md` (dated, numbered after the last one).

## 3. Editing rules

- Keep `SKILL.md` lean (workflows, rules, templates); put detail in `references/`.
- Keep the `SKILL.md` description at ≤ 200 characters (claude.ai limit), with no angle brackets.
- Methodology only: no transcript text beyond short idioms, no host personal holdings, no current-sounding levels. Every figure in `references/` must carry its date.
- Neutral voice; keep the guardrails and the not-investment-advice line.
- Preserve existing structure and headings so diffs stay readable.

## 4. Version, validate, push

1. Bump the **minor** version (e.g. 1.0.0 → 1.1.0) in `plugins/us-equity-research/plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and `metadata.version` in `SKILL.md`.
2. Add an entry to `CHANGELOG.md`: version, date, transcripts ingested (count and date range), and the main additions and changes.
3. Run `./tools/build_zip.sh && python3 tools/validate.py --tag v<new> --zip dist/us-equity-research.zip`; fix any errors.
4. Commit to `main` and push. **Do not create the release**: the owner runs Actions → Release → Run workflow with the new tag.
5. Append the ingested files to the ingest log (outside the repo) with the new version number.
