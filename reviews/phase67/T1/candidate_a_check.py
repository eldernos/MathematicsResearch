"""Phase 67 T1 exact checks for Candidate A (doubled-scale Pade floors).

Exact integer/rational arithmetic only.  Finite certificate; proves nothing
about unbounded statements.  All checks are explicit `if ...: fail(...)`
(not `assert`) so `python3 -O` runs the same checks.

Usage:  python3 -I -B candidate_a_check.py [KMAX]
"""
import sys
from fractions import Fraction
from math import factorial

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 90
FAILS = []


def fail(msg):
    FAILS.append(msg)


# --- rows by recurrence -------------------------------------------------
Q = [1, 1]
E = [1, 3]
for k in range(1, KMAX + 3):
    Q.append((4 * k + 2) * Q[k] + Q[k - 1])
    E.append((4 * k + 2) * E[k] + E[k - 1])

# --- 1. factorial formulas (reverse Bessel polynomials at x = +-1) ------
def term(k, j):
    return factorial(2 * k - j) // (factorial(j) * factorial(k - j))

for k in range(0, KMAX + 3):
    if sum(term(k, j) for j in range(k + 1)) != E[k]:
        fail(f"E formula k={k}")
    if sum((-1) ** j * term(k, j) for j in range(k + 1)) != Q[k]:
        fail(f"Q formula k={k}")
    if k + 1 < len(Q) and Q[k] * E[k + 1] - Q[k + 1] * E[k] != 2 * (-1) ** k:
        fail(f"determinant k={k}")

# --- exact enclosure of e by the factorial series -----------------------
TERMS = 900
S = Fraction(0)
f = 1
for n in range(TERMS):
    if n:
        f *= n
    S += Fraction(1, f)
e_lo = S                                   # partial sum < e
e_hi = S + Fraction(2, f * TERMS)          # tail < 2/TERMS!
# --- 2. sign of the error (-1)^k and the strict bound -------------------
for k in range(0, KMAX + 1):
    lo, hi = Q[k] * e_lo - E[k], Q[k] * e_hi - E[k]
    sgn = 1 if lo > 0 else (-1 if hi < 0 else 0)
    if sgn != (-1) ** k:
        fail(f"error sign k={k}")
    if not (max(abs(lo), abs(hi)) < Fraction(2, Q[k + 1])):
        fail(f"strict error k={k}")


def trits(n, L):
    """last L trits of n (most significant first)."""
    n %= 3 ** L
    out = []
    for _ in range(L):
        out.append(n % 3)
        n //= 3
    return out[::-1]


# --- 3. carry lemma, exhaustive on small widths -------------------------
for L in range(0, 8):
    M = 3 ** L
    for n in range(0, 3 * M + 2):
        a, b = trits(n, L), trits(n + 1, L)
        d = b.count(1) - a.count(1)
        # predicted: first non-2 trit from the right decides
        r = [t for t in reversed(a) if t != 2]
        pred = 0 if not r else (1 if r[0] == 0 else -1)
        if d != pred:
            fail(f"carry lemma L={L} n={n}")


def in_lang(w, sign):
    """Lambda_sign: {0,2}^L  or  u 1 2^t (sign +)  /  u 1 0^t (sign -)."""
    if 1 not in w:
        return True
    tail = 2 if sign > 0 else 0
    i = len(w) - 1
    while i >= 0 and w[i] == tail:
        i -= 1
    return w[i] == 1 and 1 not in w[:i]


def v3(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v

# --- 4. Candidate A rows ------------------------------------------------
report = []
stats = {}
last_fp = {}
for s in (1, 2):
    corr = 0
    fp_single = 0
    examples = []
    for k in range(1, KMAX + 1):
        P = Q[k] * Q[k + 1]
        if 2 * s > P:
            continue
        m = 0
        while 2 * s * 3 ** (m + 1) <= P:
            m += 1
        X = 3 ** m * s
        A = (X * E[k]) // Q[k]
        Blo, Bhi = int(X * e_lo // 1), int(X * e_hi // 1)
        if Blo != Bhi:
            fail(f"enclosure too coarse s={s} k={k}")
            continue
        B = Blo
        allowed = {0, (-1) ** k}
        if B - A not in allowed:
            fail(f"neighbour s={s} k={k} diff={B - A}")
        # predicted correction from frac(Y) and the exact error
        rho = (X * E[k]) % Q[k]
        theta_lo = X * (abs(Q[k] * e_lo - E[k]) if k % 2 == 0 else abs(Q[k] * e_hi - E[k])) / Q[k]
        # residue formula: rho from denominators only
        if k >= 1:
            inv = pow(Q[k - 1], -1, Q[k]) if Q[k] > 1 else 0
            rho2 = (2 * (-1) ** (k + 1) * X * inv) % Q[k] if Q[k] > 1 else 0
            if rho2 != rho:
                fail(f"rho from denominators s={s} k={k}")
        for N in (0, m // 3, (2 * m) // 3):
            L = m - N
            if L <= 0:
                continue
            # suffix of A from residue alone: A = -rho * Q^{-1} mod 3^L
            if (A - (-rho * pow(Q[k], -1, 3 ** L))) % 3 ** L != 0:
                fail(f"suffix residue s={s} k={k} N={N}")
        if B != A:
            corr += 1
            wa, wb = trits(A, m), trits(B, m)
            diffs = [i for i in range(m) if wa[i] != wb[i]]
            if len(examples) < 4 and diffs and m >= 6:
                piv = min(diffs)
                run = m - 1 - piv
                examples.append((k, m, "A+1" if B > A else "A-1",
                                 wa[piv], wb[piv], run, wa.count(1), wb.count(1)))
            if wa.count(1) == 1 and wb.count(1) == 0:
                fp_single += 1
            if m and wa[-1] == 1 and wb[-1] != 1:
                last_fp[s] = last_fp.get(s, 0) + 1
        # genuine digits agree with A except pivot+run (checked via carry lemma)
        wa, wb = trits(A, m), trits(B, m)
        if abs(wa.count(1) - wb.count(1)) > 1:
            fail(f"count jump s={s} k={k}")
    stats[s] = (corr, fp_single, examples)

# --- 5. 3-adic valuations of factorial terms vs the needed exponent L ---
val_rows = []
for k in (10, 20, 40, 80):
    P = Q[k] * Q[k + 1]
    m = 0
    while 2 * 3 ** (m + 1) <= P:
        m += 1
    vmax = max(v3(term(k, j)) for j in range(k + 1))
    val_rows.append((k, m, vmax))
    if vmax >= m:
        fail(f"valuation kills a term k={k}")

print(f"KMAX={KMAX}  factorial-series terms={TERMS}")
print("factorial formulas, determinant, error sign (-1)^k, strict error: checked k<=KMAX")
print("carry lemma: exhaustive, widths 0..7, n < 3^(L+1)+2")
for s in (1, 2):
    corr, fp, ex = stats[s]
    print(f"s={s}: rows with B != A: {corr}; suffix-count 1->0 among them: {fp}; last-trit-1 false positives: {last_fp.get(s, 0)}")
    for row in ex:
        print("   k=%d m=%d B=%s pivot A-trit=%d B-trit=%d trailing-run=%d ones(A)=%d ones(B)=%d" % row)
print("max v3(factorial term) vs doubled-scale exponent m (s=1):")
for k, m, v in val_rows:
    print(f"   k={k} m={m} max_v3={v}")
print("FAILURES:", len(FAILS))
for x in FAILS[:20]:
    print("  ", x)
sys.exit(1 if FAILS else 0)
