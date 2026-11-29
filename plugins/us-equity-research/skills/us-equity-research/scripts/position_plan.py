#!/usr/bin/env python3
"""Risk/reward and tranche planner (盈亏比 / 分批计划).

Usage:
  python position_plan.py rr --entry 436 --stop 408 --target 480
  python position_plan.py tranches --target-weight 6 --zones "aggressive:599-615:1" "long-line:528-560:2" "deep:467-498:3"
  python position_plan.py implied --price 160 --move 19        # 68% (1-sigma) earnings / expiry range

rr       : reward/risk ratio; flags trades under 2:1 and ~1:1 'no edge' setups.
tranches : splits a target portfolio weight across graded zones by weight units
           (put the least at aggressive levels, the most at long-line levels).
implied  : the options-implied ~68% range; a move outside it is a genuine surprise.
"""
import argparse

def rr(a):
    risk = abs(a.entry - a.stop); reward = abs(a.target - a.entry)
    if risk == 0:
        raise SystemExit("stop equals entry")
    r = reward / risk
    verdict = ("no edge (~1:1) - pass unless conviction is very high" if r < 1.5
               else "acceptable but thin" if r < 2 else "good")
    print(f"risk {risk:g} ({risk / a.entry:.1%}), reward {reward:g} ({reward / a.entry:.1%}), R/R = 1:{r:.2f} -> {verdict}")

def tranches(a):
    zones = []
    for z in a.zones:
        name, rng, units = z.split(":")
        zones.append((name, rng, float(units)))
    total = sum(u for *_, u in zones)
    print(f"target weight {a.target_weight:g}% split over {len(zones)} tranches")
    for name, rng, u in zones:
        print(f"  {name:<12} {rng:<14} {a.target_weight * u / total:.2f}% of portfolio")
    print("  Rule: an aggressive level only gets a token size; buy only on a stop-decline pattern; skip a zone that breaks on the close and wait for the next strong zone.")

def implied(a):
    lo, hi = a.price - a.move, a.price + a.move
    print(f"~68% range: {lo:g} - {hi:g} (+/-{a.move / a.price:.1%}). Outside = surprise / possible gamma squeeze; inside = noise.")

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
s = p.add_subparsers(dest="cmd", required=True)
x = s.add_parser("rr"); x.add_argument("--entry", type=float, required=True); x.add_argument("--stop", type=float, required=True); x.add_argument("--target", type=float, required=True); x.set_defaults(f=rr)
x = s.add_parser("tranches"); x.add_argument("--target-weight", type=float, required=True); x.add_argument("--zones", nargs="+", required=True, help="name:range:units"); x.set_defaults(f=tranches)
x = s.add_parser("implied"); x.add_argument("--price", type=float, required=True); x.add_argument("--move", type=float, required=True); x.set_defaults(f=implied)
a = p.parse_args(); a.f(a)
