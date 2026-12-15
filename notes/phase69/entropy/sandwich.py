#!/usr/bin/env python3
"""Entropy-rate sandwich for the limiting binary digit law of the Lambert families.

Model (Ringer Thm 3.6 specialisation, see README.md section 1):
    T = sum_{i>=1} 2^{-i} S_i,  S_i iid compound Poisson with odd nonzero marks.
Reverse-time carry chain:  C_{i-1} = floor((S_i + C_i)/2),  X_i = (S_i + C_i) mod 2.

For every n >= 0 (README.md, Theorem 3):
    L_n = H(X_0 | X_1..X_n, C_n)  <=  h  <=  U_n = H(X_0 | X_1..X_n),
L_n nondecreasing, U_n nonincreasing, and sum_n (U_n - L_n) <= H(C).

This script is a FLOATING-POINT NUMERICAL ESTIMATE, not a certificate.  It
only treats the two rows whose mark law is finite (squarefree and squarefree
plus).  Truncation masses are printed so a reader can judge them.

Usage: python sandwich.py [--nmax 10] [--k 1]
"""
import argparse
import math
import sys

import numpy as np

LOG2 = math.log(2.0)


def poisson_pmf(lam, nmax):
    p = np.zeros(nmax + 1)
    p[0] = math.exp(-lam)
    for j in range(1, nmax + 1):
        p[j] = p[j - 1] * lam / j
    return p


def column_law(rates, smax):
    """pmf of S = sum_u u*Pois(rate_u) on [-smax, smax]; returns (pmf, lost mass)."""
    size = 2 * smax + 1
    pmf = np.zeros(size)
    pmf[smax] = 1.0
    for u, lam in rates.items():
        pois = poisson_pmf(lam, smax)
        new = np.zeros(size)
        for j, pj in enumerate(pois):
            shift = u * j
            if abs(shift) > smax:
                continue
            if shift >= 0:
                new[shift:] += pj * pmf[: size - shift]
            else:
                new[: size + shift] += pj * pmf[-shift:]
        pmf = new
    return pmf, 1.0 - pmf.sum()


def carry_law(spmf, smax, cmin, cmax, depth):
    """Law of C = floor(T), from C_depth = 0 iterated `depth` times (coupling: TV error <= (1-q)^... see README)."""
    nc = cmax - cmin + 1
    pi = np.zeros(nc)
    pi[-cmin] = 1.0
    svals = np.arange(-smax, smax + 1)
    for _ in range(depth):
        new = np.zeros(nc)
        for ci, pc in enumerate(pi):
            if pc == 0.0:
                continue
            c = ci + cmin
            nxt = np.floor_divide(svals + c, 2)
            ok = (nxt >= cmin) & (nxt <= cmax)
            np.add.at(new, nxt[ok] - cmin, pc * spmf[ok])
        pi = new
    return pi


def H(p):
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def sandwich(spmf, smax, pi, cmin, cmax, nmax):
    """Return list of (n, L_n, U_n)."""
    nc = cmax - cmin + 1
    svals = np.arange(-smax, smax + 1)
    # transition: from carry c (index) and column s -> bit, new carry
    trans = []  # trans[ci] = list of (bit, new_ci, prob)
    for ci in range(nc):
        c = ci + cmin
        u = svals + c
        bits = np.mod(u, 2)
        nxt = np.floor_divide(u, 2)
        ok = (nxt >= cmin) & (nxt <= cmax) & (spmf > 0)
        trans.append((bits[ok], nxt[ok] - cmin, spmf[ok]))
    out = []
    for n in range(nmax + 1):
        # state: array J[cn, word, ccur]; process columns n, n-1, ..., 1 (word X_n..X_1), then column 0.
        J = np.zeros((nc, 1, nc))
        for ci in range(nc):
            J[ci, 0, ci] = pi[ci]

        def step(J):
            ncn, nw, _ = J.shape
            new = np.zeros((ncn, 2 * nw, nc))
            for ci in range(nc):
                slab = J[:, :, ci]
                if not slab.any():
                    continue
                bits, nci, pr = trans[ci]
                for b, nj, p in zip(bits, nci, pr):
                    new[:, 2 * np.arange(nw) + b, nj] += p * slab
            return new

        for _ in range(n):
            J = step(J)
        h_tail_c = H(J.sum(axis=2).ravel())          # H(X_1..X_n, C_n)
        h_tail = H(J.sum(axis=(0, 2)))               # H(X_1..X_n)
        J = step(J)
        h_all_c = H(J.sum(axis=2).ravel())           # H(X_0..X_n, C_n)
        h_all = H(J.sum(axis=(0, 2)))                # H(X_0..X_n)
        out.append((n, h_all_c - h_tail_c, h_all - h_tail))
    return out


def H2(t):
    return -t * math.log2(t) - (1 - t) * math.log2(1 - t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=10)
    ap.add_argument("--k", type=int, default=1)
    a = ap.parse_args()
    k = a.k
    rows = {
        "squarefree E*": ({1: 1.0 / k}, 1.0),
        "squarefree plus E+*": ({1: 0.5 / k, -1: 0.25 / k}, 0.75),
    }
    smax, cmin, cmax = 40, -12, 40
    status = 0
    for name, (rates, delta) in rows.items():
        spmf, lost = column_law(rates, smax)
        q_formula = (1 - math.exp(-2 * delta / k)) / 2
        q_pmf = float(spmf[(np.arange(-smax, smax + 1) % 2) == 1].sum())
        # deliberate failure: the unremoved rate 1/k in a plus row must NOT match
        q_wrong = (1 - math.exp(-2 * 1.0 / k)) / 2
        pi = carry_law(spmf, smax, cmin, cmax, depth=200)
        p0 = float(sum(pi[ci] * sum(spmf[(np.arange(-smax, smax + 1) + ci + cmin) % 2 == 0])
                       for ci in range(len(pi))))
        print(f"== {name}, k={k}: column mass lost {lost:.2e}, carry mass {pi.sum():.15f}")
        print(f"   P(S odd) pmf {q_pmf:.15f}  formula q_k {q_formula:.15f}  |diff| {abs(q_pmf-q_formula):.1e}")
        if abs(q_pmf - q_formula) > 1e-12:
            print("   FAIL parity identity"); status = 1
        if delta != 1.0:
            ok_neg = abs(q_pmf - q_wrong) > 1e-3
            print(f"   negative control (rate 1/k, zeros kept): q={q_wrong:.6f} rejected={ok_neg}")
            status |= 0 if ok_neg else 1
        print(f"   p0 = P(X=0) = {p0:.12f};  H2(p0) = {H2(p0):.9f};  H2(q_k) = {H2(q_formula):.9f}")
        print(f"   H(C) = {H(pi):.6f} bits  (bound log2 3 + 1 + 4/k = {math.log2(3)+1+4/k:.6f})")
        print("    n   L_n = H(X0|X1..Xn,Cn)   U_n = H(X0|X1..Xn)   gap")
        for n, lo, hi in sandwich(spmf, smax, pi, cmin, cmax, a.nmax):
            print(f"   {n:2d}   {lo:.9f}            {hi:.9f}          {hi-lo:.2e}")
            if lo > hi + 1e-12:
                print("   FAIL ordering"); status = 1
        if abs(sandwich(spmf, smax, pi, cmin, cmax, 0)[0][1] - H2(q_formula)) > 1e-9:
            print("   FAIL L_0 != H2(q_k)"); status = 1
    sys.exit(status)


if __name__ == "__main__":
    main()
