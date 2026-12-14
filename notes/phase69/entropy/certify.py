#!/usr/bin/env python3
"""Rigorous (interval-arithmetic) lower bounds  h_k >= G_{n+1} - G_n.

G_m = H(A_m mod 2^m),  A_m = sum_{i=1}^m 2^{m-i} S_i  (README.md, Theorem 4).
The law of A_m mod 2^m is computed exactly by the discrete Fourier transform
on Z/2^m from the compound-Poisson characteristic function
    E w^{tS} = exp( sum_u lam_u (w^{tu} - 1) ),   w = exp(2 pi i / 2^m),
so no truncation of S, of the carry, or of the infinite tail is involved.
All arithmetic is outward-rounded (mpmath.iv).  Rows with a finite mark law:
squarefree (mark +1, rate 1/k) and squarefree plus (+1 rate 1/(2k), -1 rate 1/(4k)).
Prints the certified lower bounds on h_k and on the asymptotic finite-state
prediction error H2^{-1}(h_k) (README.md, Theorem 2).
Negative control: a wrong mark law (zeros of the plus row kept as +1 marks) must
give a different G_1.
"""
import sys

from mpmath import iv, mpf

iv.prec = 160
TWO_PI = 2 * iv.pi
LN2 = iv.log(2)


def law_mod(rates, m):
    """Interval pmf of A_m mod 2^m."""
    M = 2 ** m
    # phi(t) = (modulus, angle) of E w^{tS}
    phi = []
    for t in range(M):
        mod_log = iv.mpf(0)
        ang = iv.mpf(0)
        for u, lam in rates.items():
            x = TWO_PI * ((t * u) % M) / M
            mod_log += lam * (iv.cos(x) - 1)
            ang += lam * iv.sin(x)
        phi.append((mod_log, ang))
    # E w^{t A_m} = prod_{i=1}^m phi(2^{m-i} t)
    chars = []
    for t in range(M):
        ml = iv.mpf(0)
        an = iv.mpf(0)
        for i in range(1, m + 1):
            a, b = phi[(t * 2 ** (m - i)) % M]
            ml += a
            an += b
        chars.append((iv.exp(ml), an))
    pmf = []
    for r in range(M):
        s = iv.mpf(0)
        for t in range(M):
            rho, an = chars[t]
            s += rho * iv.cos(an - TWO_PI * ((t * r) % M) / M)
        pmf.append(s / M)
    return pmf


def entropy(pmf):
    h = iv.mpf(0)
    for p in pmf:
        if not p.a > 0:
            raise ValueError(f"probability interval not positive: {p}")
        h -= p * iv.log(p)
    return h / LN2


def H2(t):
    return -(t * iv.log(t) + (1 - t) * iv.log(1 - t)) / LN2


def H2inv_lower(h):
    """Largest certified e in [0,1/2] with H2(e) <= h.a (bisection)."""
    lo, hi = mpf(0), mpf("0.5")
    for _ in range(60):
        mid = (lo + hi) / 2
        if H2(iv.mpf(mid)).b <= h.a:
            lo = mid
        else:
            hi = mid
    return lo


def main(mmax, k):
    rows = {
        "squarefree E*": {1: iv.mpf(1) / k},
        "squarefree plus E+*": {1: iv.mpf(1) / (2 * k), -1: iv.mpf(1) / (4 * k)},
    }
    status = 0
    results = {}
    for name, rates in rows.items():
        print(f"== {name}, k={k}")
        G = [iv.mpf(0)]
        for m in range(1, mmax + 1):
            G.append(entropy(law_mod(rates, m)))
            inc = G[m] - G[m - 1]
            print(f"   m={m:2d}  G_m in [{float(G[m].a):.12f}, {float(G[m].b):.12f}]   "
                  f"L_{m-1} = G_m - G_(m-1) >= {float(inc.a):.10f}")
        best = max((G[m] - G[m - 1] for m in range(1, mmax + 1)), key=lambda x: x.a)
        e = H2inv_lower(best)
        print(f"   CERTIFIED: h_{k} >= {float(best.a):.9f} bits/bit;  "
              f"liminf e_N(S) >= {float(e):.9f} for every fixed S")
        results[name] = (best, G)
    # consistency with Appendix A: L_0 = H2(q_k)
    for (name, (_, G)), delta in zip(results.items(), (1, iv.mpf(3) / 4)):
        q = (1 - iv.exp(-2 * iv.mpf(delta) / k)) / 2
        ok = abs((G[1] - H2(q)).a) < mpf("1e-30") and abs((G[1] - H2(q)).b) < mpf("1e-30")
        print(f"   check G_1 == H2(q_k) for {name}: {ok}")
        status |= 0 if ok else 1
    wrong = entropy(law_mod({1: iv.mpf(3) / (4 * k), -1: iv.mpf(1) / (4 * k)}, 1))
    rej = (wrong - results["squarefree plus E+*"][1][1]).a > 0 or \
          (wrong - results["squarefree plus E+*"][1][1]).b < 0
    print(f"   negative control (plus-row zero marks miscounted as +1): rejected={rej}")
    status |= 0 if rej else 1
    return status


if __name__ == "__main__":
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    sys.exit(main(mmax, k))
