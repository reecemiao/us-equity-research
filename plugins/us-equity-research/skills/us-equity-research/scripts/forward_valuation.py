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
    p.add_argument("--eps", nargs="+", required=True, help="LABEL=EPS pairs, e.g. FY26=4.62 FY27=6.20")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--pe", nargs=2, type=float, metavar=("LOW", "HIGH"), help="reference P/E range (e.g. 30 40 for high growth)")
    g.add_argument("--pe-hist", nargs=2, type=float, metavar=("LOW", "HIGH"), help="historical P/E range")
    p.add_argument("--growth", type=float, help="expected 3-5y EPS CAGR as a decimal, for a P/E sanity check")
    a = p.parse_args()
    lo, hi = a.pe or a.pe_hist
    print(f"P/E range {lo:g}-{hi:g}x ({'reference' if a.pe else 'historical'}); price {a.price:g}")
    for item in a.eps:
        try:
            label, val = item.split("=")
            eps = float(val)
        except ValueError:
            sys.exit(f"bad --eps item: {item!r} (use LABEL=EPS)")
        low, mid, high = band(eps, lo, hi)
        pos = (a.price - low) / (high - low) * 100 if high > low else float("nan")
        print(f"  {label}: EPS {eps:g} -> {low:,.1f} / {mid:,.1f} / {high:,.1f}  "
              f"(price at {pos:.0f}% of band; {a.price / eps:.1f}x) - {read(a.price, low, mid, high)}")
    if a.growth is not None:
        peg_hi = hi / (a.growth * 100)
        note = "growth supports the top of the range" if peg_hi <= 2 else "top of range looks rich for this growth; treat the midpoint as the realistic ceiling"
        print(f"  Sanity check: high P/E / growth = {peg_hi:.2f} -> {note}")

if __name__ == "__main__":
    main()
