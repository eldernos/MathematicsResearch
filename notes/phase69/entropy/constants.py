#!/usr/bin/env python3
"""Interval-arithmetic enclosures of the closed-form constants in README.md.

q_k = (1 - exp(-2 delta/k))/2,  H2(q_k),  and the Ringer comparison value
-log2((1+exp(-2))/2).  Uses mpmath.iv (outward-rounded interval arithmetic),
so each printed lower endpoint is a rigorous lower bound.
Also checks the rounded-down table values of Brief Appendix A and rejects a
deliberately wrong one.
"""
import sys

from mpmath import iv

iv.prec = 120


def H2(t):
    return -(t * iv.log(t) + (1 - t) * iv.log(1 - t)) / iv.log(2)


status = 0
claims = {  # (delta, k): (entropy lower bound claimed, error lower bound claimed)
    (1, 1): ("0.986747", "0.432332"),
    (iv.mpf(3) / 4, 1): ("0.963782", "0.388434"),
}
for (delta, k), (hc, ec) in claims.items():
    q = (1 - iv.exp(-2 * iv.mpf(delta) / k)) / 2
    h = H2(q)
    print(f"delta={delta} k={k}: q in {q}\n   H2(q) in {h}")
    for label, val, claim in (("entropy", h, hc), ("error", q, ec)):
        ok = iv.mpf(claim) <= val.a
        print(f"   claimed {label} lower bound {claim}: {'OK' if ok else 'FAIL'}")
        status |= 0 if ok else 1
    bad = iv.mpf(hc) + iv.mpf("0.000001")
    rejected = not (bad <= h.a)
    print(f"   negative control {bad.a}: rejected={rejected}")
    status |= 0 if rejected else 1

r = -iv.log((1 + iv.exp(-2)) / 2) / iv.log(2)
print(f"Ringer Remark 9.9 value -log2((1+e^-2)/2) in {r}")
sys.exit(status)
