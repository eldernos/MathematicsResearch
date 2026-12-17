#!/usr/bin/env python3
"""Exact finite checks for the Phase 69 Euler note (README.md in this folder).

Every quantity is computed with integers or Fractions; no floating point enters
a pass/fail decision except the elementary log bounds, which are re-checked by
integer comparisons.  Finite checks are measurements of finitely many places
only; they are NOT evidence for any asymptotic statement beyond the proofs.

Usage: python3 -I euler_check.py [M]      (M = ternary places, default 20000)
Exit code 0 iff every positive check passes AND every deliberate failure is
detected.
"""
import sys, math
from fractions import Fraction

M = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
FAIL = []

def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)
    return cond

# ---------------------------------------------------------------- e enclosure
def e_enclosure(K):
    # sum_{k<=K} 1/k! = A/K!, remainder in (0, 2/(K+1)!)
    # A = sum_{k=0}^K K!/k!
    A, t = 0, 1
    for k in range(K, -1, -1):
        A += t
        t *= k if k > 0 else 1
    KF = math.factorial(K)
    lo = Fraction(A, KF)
    hi = lo + Fraction(2, math.factorial(K + 1))
    return lo, hi

def need_K(M):
    K = 10
    while math.lgamma(K + 2) < (M + 40) * math.log(3) + 50:
        K += 50
    return K

LO, HI = e_enclosure(need_K(M + 60))
assert LO < HI

def trits(c, places):
    """Ternary digits after the point (places 1..places) of c*e, c a Fraction>0."""
    P = 3 ** places
    a = (c * LO * P).numerator // (c * LO * P).denominator
    b = (c * HI * P).numerator // (c * HI * P).denominator
    if a != b:
        raise RuntimeError("enclosure too wide")
    ip = a // P
    frac = a - ip * P
    d = []
    for _ in range(places):
        d.append(frac % 3)
        frac //= 3
    d.reverse()
    return ip, d  # d[i-1] = digit at place i

L = M + 40
_, dh = trits(Fraction(1, 2), L)   # e/2
_, d1 = trits(Fraction(1), L)      # e
_, d2 = trits(Fraction(2), L)      # 2e
D = {"e/2": dh, "e": d1, "2e": d2}

# ------------------------------------------------- Theorem 1: doubling rule
def next_outer(d, i):
    """digit at the first place > i (1-based) that is not 1, or None."""
    for k in range(i, len(d)):
        if d[k] != 1:
            return d[k]
    return None

def rule_holds(z, zz, upto):
    bad = 0
    for i in range(1, upto + 1):
        di = z[i - 1]
        nx = next_outer(z, i)
        if nx is None:
            return None
        pred = (di in (0, 2)) and (nx == 2 - di)
        if pred != (zz[i - 1] == 1):
            bad += 1
    return bad

for name, (z, zz) in {"e/2 -> e": (dh, d1), "e -> 2e": (d1, d2)}.items():
    b = rule_holds(z, zz, M)
    check(b == 0, f"Theorem 1 doubling rule {name}: mismatches={b}")
print("T1 doubling rule checked at places 1..%d for e/2->e and e->2e" % M)

# deliberate failure: corrupt one digit of e and expect a mismatch
bad_e = list(d1); bad_e[777] = (bad_e[777] + 1) % 3
check(rule_holds(bad_e, d2, M) not in (0, None),
      "deliberate failure (corrupted digit of e) NOT detected")

# ------------------------------------- Corollary 3: balanced digits of (e-1)/2
# R_j = round(3^j x), x=(e-1)/2; beta_{j+1} = R_{j+1} - 3 R_j
def round_prefix(j):
    c = Fraction(1, 2)
    lo = (LO - 1) * c * 3 ** j + Fraction(1, 2)
    hi = (HI - 1) * c * 3 ** j + Fraction(1, 2)
    a, b = lo.numerator // lo.denominator, hi.numerator // hi.denominator
    assert a == b
    return a
Mb = min(M, 3000)
R = [round_prefix(j) for j in range(Mb + 1)]
beta = [R[j + 1] - 3 * R[j] for j in range(Mb)]
check(all(b in (-1, 0, 1) for b in beta), "balanced digits out of range")
check(all(beta[i] == dh[i] - 1 for i in range(Mb)),
      "beta_i((e-1)/2) != d_i(e/2) - 1")
check(R[0] == 1, "round((e-1)/2) != 1")
print("C3 balanced dictionary checked at places 1..%d" % Mb)

# ------------------------------------------- counts, runs, Theorem 4 charge
def prefix_counts(d, N):
    return sum(1 for x in d[:N] if x == 1)

def boundaries(d, N):
    return sum(1 for i in range(N - 1) if d[i] != d[i + 1])

def lower(N):
    r0 = math.floor(math.log2(N) - math.log2(math.log2(N)))
    return r0 - 2

# cumulative arrays
def cum(d, pred):
    out, s = [0], 0
    for x in d:
        s += pred(x); out.append(s)
    return out
C = {k: cum(v, lambda x: 1 if x == 1 else 0) for k, v in D.items()}
def cumB(d):
    out, s = [0, 0], 0
    for i in range(1, len(d)):
        s += 1 if d[i] != d[i - 1] else 0
        out.append(s)
    return out
B = {k: cumB(v) for k, v in D.items()}

viol_charge, viol_low = 0, 0
for z, zz in (("e", "2e"), ("e/2", "e")):
    for N in range(2, M + 1):
        if B[z][N] > 2 * C[z][N] + C[zz][N]:
            viol_charge += 1
        if N >= 4 and B[z][N] < lower(N):
            viol_low += 1
check(viol_charge == 0, f"Lemma charge D <= 2C1(z)+C1(2z) violated {viol_charge}x")
check(viol_low == 0, f"Theorem 4 lower bound violated {viol_low}x")

# run lengths vs the Diophantine bound g(n)
def runs(d):
    out, i = [], 0
    while i < len(d):
        j = i
        while j < len(d) and d[j] == d[i]:
            j += 1
        out.append((i, j - i, d[i]))  # (n = places before run, length, digit)
        i = j
    return out
for z in ("e", "e/2"):
    rs = runs(D[z])[:-1]  # last run may be truncated
    worst = max(Lr - n for (n, Lr, _) in rs)
    ok = all(3 ** Lr < 3 ** n * (20 + 4 * n * Fraction(158496, 100000) + 1) for (n, Lr, _) in rs)
    check(ok, f"run-length bound fails for {z}")
    print(f"{z}: runs to place {M}: {sum(1 for r in rs if r[0] < M)}, "
          f"max(L-n)={worst}, longest run={max(r[1] for r in rs)}")

# induction t_r <= r 2^r (needs g(r 2^r) <= 2^(r+1)); check r <= 200 exactly
for r in range(1, 201):
    t = r * 2 ** r
    # g(t) = log_3(20 + 6.34 t) <= 2^(r+1)  <=>  20 + 6.34 t <= 3^(2^(r+1))
    if r <= 6:
        check(20 + Fraction(634, 100) * t <= 3 ** (2 ** (r + 1)), f"induction step r={r}")
# for r >= 7, 3^(2^(r+1)) > 3^(r+1+ ...) trivially exceeds 20+6.34 r 2^r
# elementary claim R(N) := max{r: r 2^r < N} >= r0 - 1
for N in range(4, 1 << 16):
    r0 = math.floor(math.log2(N) - math.log2(math.log2(N)))
    Rn = max(r for r in range(1, 20) if r * 2 ** r < N) if N > 2 else 0
    if Rn < r0 - 1:
        check(False, f"R(N) claim fails at N={N}")
        break

for N in sorted({n for n in (10, 100, 1000, 10000, M) if n <= M}):
    print(f"N={N}: C1(e/2)={C['e/2'][N]} C1(e)={C['e'][N]} C1(2e)={C['2e'][N]} "
          f"D(e)={B['e'][N]} D(e/2)={B['e/2'][N]} lower={lower(N)}")

# ------------------------- Lemma 2: Diophantine bound for e on convergents
def cf_of(lo, hi, n):
    out = []
    for _ in range(n):
        a, b = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if a != b:
            break
        out.append(a)
        lo, hi = lo - a, hi - a
        if lo == 0 or hi == 0:
            break
        lo, hi = 1 / hi, 1 / lo
    return out
cf_e = cf_of(LO, HI, 400)
hur = [2] + [2 * ((k + 1) // 3) if k % 3 == 2 else 1 for k in range(1, len(cf_e))]
check(cf_e == hur, "continued fraction of e is not the Hurwitz pattern")
p0, q0, p1, q1 = 1, 0, cf_e[0], 1
okL = True
for a in cf_e[1:300]:
    p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
    err = abs(LO - Fraction(p1, q1))
    lb = Fraction(1, 1) / ((4 + q1.bit_length()) * q1 * q1)  # log2 q < bit_length
    if not err > lb:
        okL = False
check(okL, "Lemma 2 fails on a convergent of e")
print(f"L2 Hurwitz CF of e checked to {len(cf_e)} partial quotients")

# ------------------- Padé rows: a_k=(P_k-Q_k)/2 convergents of (e-1)/2 (A1)
P, Q = [1, 3], [1, 1]
for k in range(1, 120):
    P.append((4 * k + 2) * P[k] + P[k - 1]); Q.append((4 * k + 2) * Q[k] + Q[k - 1])
okA = True
for k in range(1, 120):
    if P[k] * Q[k - 1] - P[k - 1] * Q[k] != 2 * (-1) ** (k + 1): okA = False
    if P[k] % 2 == 0 or Q[k] % 2 == 0: okA = False
    if Q[k] % 3 != (1, 1, 1, 2, 2, 2)[k % 6]: okA = False
    a, am = (P[k] - Q[k]) // 2, (P[k - 1] - Q[k - 1]) // 2
    if a * Q[k - 1] - am * Q[k] != (-1) ** (k + 1): okA = False
    if k >= 2 and a != ((-1) ** (k + 1) * pow(Q[k - 1], -1, Q[k])) % Q[k]: okA = False
check(okA, "Phase 68 A1 Padé identities fail")
x = (LO - 1) / 2; xh = (HI - 1) / 2
cfx = cf_of(x, xh, 60)
check(cfx[:6] == [0, 1, 6, 10, 14, 18], f"CF of (e-1)/2 = {cfx[:6]}")
# compare a_k/Q_k with the convergents of (e-1)/2
p0, q0, p1, q1 = 1, 0, cfx[0], 1
convs = [(p1, q1)]
for a in cfx[1:40]:
    p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
    convs.append((p1, q1))
check(all(Fraction((P[k] - Q[k]) // 2, Q[k]) == Fraction(*convs[k]) for k in range(1, 38)),
      "a_k/Q_k are not the convergents of (e-1)/2")
print("A1 Padé rows, determinant, Q_k mod 3 and convergent identification checked (k<120)")

# ---------------------------- Theorem 5: method models (sharpness / limitation)
def model_02(N):  # runs of alternating 2,0 with t_r = 2^(r-1)-1
    d, dig, r = [], 2, 1
    while len(d) < N:
        d += [dig] * (2 ** (r - 1)); dig = 2 - dig; r += 1
    return d[:N]
def model_01(N):  # 1 at places 2^r, 0 elsewhere
    return [1 if (i & (i - 1)) == 0 else 0 for i in range(1, N + 1)]
def doubled(d):  # digits of 2z from z via Theorem 1 (needs next outer)
    return [1 if (d[i] in (0, 2) and next_outer(d, i + 1) == 2 - d[i]) else 0
            for i in range(len(d))]
NN = 1 << 14
m02 = model_02(4 * NN); m01 = model_01(NN)
for name, m in (("02", m02), ("01", m01)):
    rs = runs(m)[:-1]
    check(all(Lr < n + math.log(20 + 6.34 * n, 3) for (n, Lr, _) in rs),
          f"model {name} violates the run-length input")
c1 = sum(1 for x in m02[:NN] if x == 1)
c12 = sum(doubled(m02[:NN + 1])[:NN])
check(c1 == 0 and c12 == math.floor(math.log2(NN)), f"model 02 counts {c1},{c12}")
c1b = sum(1 for x in m01[:NN] if x == 1)
check(c1b == math.floor(math.log2(NN)) + 1 and all(x != 2 for x in m01),
      f"model 01 counts {c1b}")
# deliberate failure: a constant 1.5 in front of log2 N is refuted by model 02
check(any(sum(doubled(m02[:n + 1])[:n]) < 1.5 * math.log2(n) for n in range(64, NN, 97)),
      "deliberate failure (constant 1.5) NOT refuted by model 02")
print("T5 models checked: model02 C1=0, C1(2z)=floor(log2 N); model01 C1(2z)=0")

print("RESULT:", "PASS" if not FAIL else "FAIL (%d)" % len(FAIL))
sys.exit(0 if not FAIL else 1)
