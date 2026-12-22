#!/usr/bin/env python3
"""Forward valuation band (前瞻估值): forward EPS x P/E range -> low / mid / high price.

Usage examples:
  python forward_valuation.py --price 182 --eps FY26=4.62 FY27=6.20 --pe 30 40
  python forward_valuation.py --price 7400 --eps 2027=388 --pe 18 22      # index
  python forward_valuation.py --price 950 --eps FY26=19.9 --pe-hist 27.4 37.4 --growth 0.12

Prints, for every fiscal year given, the band, where the current price sits in it,
and a plain-language read using the calendar rule (markets price 6-12 months ahead).
"""
import argparse, sys

# Chinese terms in the help text must not crash consoles that are not UTF-8.
for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(errors="replace")

# Growth regime -> reference P/E for single stocks (references/valuation-earnings.md, section 1).
GROWTH_PE = [(0.25, 30, 40), (0.15, 25, 35), (0.10, 20, 30), (0.07, 15, 20), (float("-inf"), 12, 15)]

def band(eps, lo, hi):
    return eps * lo, eps * (lo + hi) / 2, eps * hi

def read(price, low, mid, high):
    if price < low:
        return "below band: undervalued only if growth is visible (else value-trap risk)"
    if price <= mid:
        return "lower half: reasonable accumulation zone if the thesis holds"
    if price <= high:
        return "upper half: fair-to-full; add only on pullbacks to support"
    return "above band: pricing a later fiscal year early; don't chase, wait for calendar time or a pullback"

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--price", type=float, required=True, help="current price")
    p.add_argument("--eps", nargs="+", required=True, help="LABEL=EPS pairs in fiscal-year order, e.g. FY26=4.62 FY27=6.20")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--pe", nargs=2, type=float, metavar=("LOW", "HIGH"), help="reference P/E range (e.g. 30 40 for high growth)")
    g.add_argument("--pe-hist", nargs=2, type=float, metavar=("LOW", "HIGH"), help="historical P/E range")
    p.add_argument("--growth", type=float, help="expected 3-5y EPS CAGR as a decimal, for a P/E sanity check")
    a = p.parse_args()
    lo, hi = a.pe or a.pe_hist
    if not 0 < lo < hi:
        sys.exit("P/E range must be LOW HIGH with 0 < LOW < HIGH")
    if a.growth is not None and a.growth > 2:
        sys.exit("--growth is a decimal: use 0.25 for 25%")
    prev = None
    print(f"P/E range {lo:g}-{hi:g}x ({'reference' if a.pe else 'historical'}); price {a.price:g}")
    for item in a.eps:
        try:
            label, val = item.split("=")
            eps = float(val)
        except ValueError:
            sys.exit(f"bad --eps item: {item!r} (use LABEL=EPS)")
        if eps <= 0:
            print(f"  {label}: EPS {eps:g} -> no band: P/E does not apply to a loss; use technicals plus P/S or growth, and say so")
            prev = (label, eps)
            continue
        low, mid, high = band(eps, lo, hi)
        pos = (a.price - low) / (high - low) * 100 if high > low else float("nan")
        print(f"  {label}: EPS {eps:g} -> {low:,.1f} / {mid:,.1f} / {high:,.1f}  "
              f"(price at {pos:.0f}% of band; {a.price / eps:.1f}x) - {read(a.price, low, mid, high)}")
        if prev and prev[1] > 0 and eps <= prev[1]:
            print(f"    ! decline-type: {label} EPS is flat or below {prev[0]}. Skip it even if it looks cheap, unless a one-off inflates {prev[0]}")
        prev = (label, eps)
    if a.growth is not None:
        ref_lo, ref_hi = next((l, h) for g, l, h in GROWTH_PE if a.growth >= g)
        note = "growth supports the top of the range" if hi <= ref_hi else "top of range looks rich for this growth; justify it with the stock's own history or cut it"
        print(f"  Sanity check: {a.growth:.0%} growth -> reference {ref_lo}-{ref_hi}x -> {note}")

if __name__ == "__main__":
    main()
