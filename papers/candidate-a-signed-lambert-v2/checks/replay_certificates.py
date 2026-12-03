#!/usr/bin/env python3
"""Exact replay of the finite identities quoted in the Candidate A (v2) manuscript.

Standard library only, exact integer and Fraction arithmetic, no floating point.
Run:  python3 -B checks/replay_certificates.py
Every assertion corresponds to a finite statement of the manuscript. The Lean 4 declarations
named in VERIFICATION.md prove the same statements in the kernel (research checkpoint 20df915da5b16ba7548c9eaa8d7c7234adaefd30;
NormalityChecker/ is byte-identical to the earlier b4c8865 checkpoint except for the Phase 42 additions in ArithmeticOptimization.lean).
This script is a reproducibility aid, not a substitute for the kernel check, and it does not
verify any asymptotic claim, sieve estimate or Euler-product bound.
"""
from fractions import Fraction as F
from math import isqrt


def tau(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def omega(n):
    count, p = 0, 2
    while p * p <= n:
        if n % p == 0:
            count += 1
            while n % p == 0:
                n //= p
        p += 1
    return count + (1 if n > 1 else 0)


def squarefree(n):
    return all(n % (p * p) for p in range(2, isqrt(n) + 1))


# 1. Signed coefficients of E_+(2^k) = sum c(m) 2^{-km} and of the squarefree series.
def c_plus(m):
    return sum((-1) ** (t - 1) for t in range(1, m + 1) if m % t == 0)


def c_star(m):
    return sum((-1) ** (m // n - 1) for n in range(1, m + 1) if m % n == 0 and squarefree(n))


counts = {"odd": 0, "two_mod_four": 0, "four_div": 0}
for m in range(1, 3001):
    a = v2(m)
    odd_part = m >> a
    assert c_plus(m) == (1 - a) * tau(odd_part)
    if m % 2:
        assert c_plus(m) == tau(m) > 0 and c_star(m) == 2 ** omega(m)
        counts["odd"] += 1
    elif m % 4 == 2:
        assert c_plus(m) == 0 and c_star(m) == 0
        counts["two_mod_four"] += 1
    else:
        assert c_plus(m) == -(a - 1) * tau(odd_part) < 0
        assert c_star(m) == -(2 ** (omega(odd_part) + 1)) < 0
        counts["four_div"] += 1
    # decomposition used in Lean: tau(m)[m odd] - tau(m/4)[4 | m]
    assert c_plus(m) == (tau(m) if m % 2 else 0) - (tau(m // 4) if m % 4 == 0 else 0)
print("coefficients m<=3000 ok", counts)

# 2. Canonical NAF block floors: two-state carry automaton, both boundary carries free.
# Port of ExpansionArchitecture.carryStep / carryState / blockWeight (bits read least significant first).
def carry_step(beta, v):
    return (v[1], min(v) + 1) if beta == 0 else (min(v) + 1, v[1])


def carry_state(L, w):
    return (0, 0) if L == 0 else carry_step(w % 2, carry_state(L - 1, w // 2))


def naf_total(L):
    return sum(min(carry_state(L, w)) for w in range(2 ** L))


tot = {L: naf_total(L) for L in range(2, 16)}
assert tot[2] == 2 and tot[3] == 6 and tot[4] == 18
assert F(tot[2], 2 * 2 ** 2) == F(1, 4) and F(tot[3], 3 * 2 ** 3) == F(1, 4)
assert F(tot[4], 4 * 2 ** 4) == F(9, 32)
assert F(tot[12], 12 * 2 ** 12) == F(2579, 8192)
assert F(tot[5], 5 * 2 ** 5) == F(23, 80)
assert F(tot[8], 8 * 2 ** 8) == F(313, 1024)
budget = F(303977546, 10 ** 9)  # grouped-prime NAF-weight budget quoted from GF-209
assert all(F(tot[L], L * 2 ** L) > budget for L in range(8, 16))
assert all(F(tot[L], L * 2 ** L) >= F(1, 4) for L in range(2, 16))
print("NAF block floors kappa(2)=1/4 kappa(3)=1/4 kappa(4)=9/32 kappa(5)=23/80 kappa(8)=313/1024 kappa(12)=2579/8192;")
print("kappa(L) > 0.303977546 for 8 <= L <= 15 and kappa(L) >= 1/4 for 2 <= L <= 15: ok")

# 3. Position-weighted symmetric floors (weights listed from the least significant bit).
def weighted_minima(ws, n):
    if not ws:
        return (0, 0)
    c0, c1 = weighted_minima(ws[1:], n // 2)
    paid = ws[0] + min(c0, c1)
    return (c0, paid) if n % 2 == 0 else (paid, c1)


def weighted_floor(ws):
    total = sum(min(weighted_minima(ws, n)) for n in range(2 ** len(ws)))
    return F(total, 2 ** len(ws) * sum(ws))


assert weighted_floor([1, 1, 2, 2, 2]) == F(19, 64)
assert weighted_floor([1, 1, 2, 2, 2, 2]) == F(49, 160)
assert weighted_floor([1, 1, 2, 2, 2, 2, 2]) == F(119, 384)
assert weighted_floor([1, 2, 3, 4, 4]) == F(33, 112)
print("weighted floors 19/64 49/160 119/384 33/112 ok")

# 4. Hexadecimal asymmetric prices (positive, negative) per phase and borrow potential h = -1.
def asym_minima(h, ws, n):
    if not ws:
        return (0, h)
    p, m = ws[0]
    c0, c1 = asym_minima(h, ws[1:], n // 2)
    paid = min(p + c0, m + c1)
    return (c0, paid) if n % 2 == 0 else (paid, c1)


prices = [(2, 1), (1, 2), (2, 4), (1, 2)]
# price vectors p=(2,1,2,1), m=(1,2,4,2) satisfy v_{i+1} <= 2 v_i cyclically
for vec in ((2, 1, 2, 1), (1, 2, 4, 2)):
    assert all(vec[(i + 1) % 4] <= 2 * vec[i] for i in range(4))
costs = []
for n in range(16):
    c0, c1 = asym_minima(-1, prices, n)
    costs.append(min(c0, 1 + c1))  # free ends: opposite initial potential costs -h = +1
assert costs == [0, 2, 1, 3, 2, 4, 3, 2, 1, 3, 2, 4, 3, 2, 1, 0], costs
assert F(sum(costs), 16) == F(33, 16)
print("hexadecimal free-end costs", costs, "mean", F(sum(costs), 16))
tv_numer = 18053127520463640709457
assert F(tv_numer, 2 * 10 ** 24) > F(9026563, 10 ** 9)
assert F(33, 16) > F(2026393745, 10 ** 9)  # certified arithmetic cost bound quoted from GF-231
print("TV constant 18053127520463640709457/(2e24) > 0.009026563 ok")

# 5. Cubic minorant and its exact integral (GF-176).
def p3(n):
    return F((1 - n) * (5 * n - 17) ** 2, 289)


assert p3(0) == 1 and all(p3(n) <= 0 for n in range(1, 20001))
for n in range(0, 200):
    assert p3(n) == 1 - n + F(120, 289) * n * (n - 1) - F(25, 289) * n * (n - 1) * (n - 2)
T = F(191, 100)
integral = T - T ** 2 / 2 + F(120, 289) * T ** 3 / 3 - F(25, 289) * T ** 4 / 4
value = F(2, 3) * integral
assert value == F(3526006879, 6936000000) and value > F(1, 2)
print("cubic integral", value, "> 1/2")

# 6. Divisor-difference binary bound (GF-252, companion statement).
for k in range(1, 400):
    assert F(1) / (1 - F(9, 4) * F(7, 50)) / (3 * k) == F(200, 411 * k) < F(1, 2)
print("200/(411k) < 1/2 for k=1..399 ok")

# 7. Phase 42 additions (GF-274, BA-132). Finite statements only; no asymptotic claim is verified here.
def mark_one_load(h):
    """markOneLoad of ArithmeticOptimization.lean: 2^(-h) for h > 0 and 0 otherwise."""
    return F(1, 2 ** h) if h > 0 else F(0)


# 7a. mark_one_clamp_exact and mark_one_clamp_dyadic, replayed on a box of integers.
for q in range(-6, 14):
    for qq in range(-6, 14):
        for j in range(-8, 16):
            lhs = min(mark_one_load(q - j), mark_one_load(qq - j))
            rhs = F(1, 2 ** (max(q, qq) - j)) if j < min(q, qq) else F(0)
            assert lhs == rhs
            assert lhs == 0 or any(lhs == F(1, 2 ** r) for r in range(1, 40))
print("mark_one_clamp_exact / mark_one_clamp_dyadic replayed on a 20 x 20 x 24 box of integers: ok")


# 7b. Octal and quaternary price vectors: cyclic carry inequality and congruence with the signed bit value mod B - 1.
def price(ell, negative, i):
    base = 2 ** ell
    return base - 1 - 2 ** i if negative else 2 ** i


for ell in (2, 3, 4, 5):
    base = 2 ** ell
    for neg in (False, True):
        for i in range(ell):
            assert (price(ell, neg, i) - (-1 if neg else 1) * 2 ** i) % (base - 1) == 0
            assert 0 < price(ell, neg, i) < base - 1
assert [price(3, False, i) for i in range(3)] == [1, 2, 4] and [price(3, True, i) for i in range(3)] == [6, 5, 3]
assert [price(2, False, i) for i in range(2)] == [1, 2] and [price(2, True, i) for i in range(2)] == [2, 1]
for ell in (2, 3):  # octal_cyclic_carry and quaternary_cyclic_carry (ell = 3, 2)
    for neg in (False, True):
        for i in range(ell):
            assert price(ell, neg, (i + 1) % ell) <= 2 * price(ell, neg, i)
print("octal (1,2,4)/(6,5,3) and quaternary (1,2)/(2,1) prices: carry inequality and congruence mod B-1 ok")


# 7c. carry_saving_ge_modulus: a strict saving between prices congruent mod B - 1 is at least B - 1.
for base in range(2, 40):
    for old in range(0, 120):
        for new in range(0, old):
            if (old - new) % (base - 1) == 0:
                assert base - 1 <= old - new


# 7d. BA-132 (multi-block pricing minimality), exhaustive for small multisets of signed units. A replacement of a signed
# unit s*2^i by any multiset of signed units of the same total value, with arbitrary positions t (so arbitrarily many
# blocks) and any nonnegative integer prices congruent to the unit values mod B - 1, has total price >= the single-unit
# price; the congruence argument is reproduced numerically for every phase and sign.
from itertools import product

for ell in (2, 3, 4):
    base = 2 ** ell
    mod = base - 1
    for i in range(ell):
        for sgn in (1, -1):
            target = sgn * 2 ** i
            minimal = (target % mod)
            for k in range(1, 4):  # replacements by up to three units at positions 0..2*ell-1
                for units in product(product((1, -1), range(2 * ell)), repeat=k):
                    value = sum(s * 2 ** t for s, t in units)
                    if value != target:
                        continue
                    # least total price allowed by the congruence: each unit price >= 0 and congruent to s*2^t mod B-1
                    total_floor = sum((s * 2 ** t) % mod for s, t in units)
                    assert total_floor % mod == target % mod
                    if minimal:
                        assert total_floor >= minimal
print("BA-132 multi-block pricing minimality replayed for ell = 2, 3, 4 (up to three replacement units): ok")

# 7e. Numerical ledger of the Phase 42 statements (exact rational comparisons of the quoted constants).
assert F(502541799, 10 ** 9) > F(1, 2) and F(506904887, 10 ** 9) > F(1, 2)
assert F(502700256, 10 ** 9) - F(502541799, 10 ** 9) == F(158457, 10 ** 9)
assert F(507045813, 10 ** 9) - F(506904887, 10 ** 9) == F(140926, 10 ** 9)
assert F(502541799, 10 ** 9) - F(1, 2) == F(2541799, 10 ** 9) and F(506904887, 10 ** 9) - F(1, 2) == F(6904887, 10 ** 9)
assert F(504140030, 10 ** 9) > F(502541799, 10 ** 9) and F(507244057, 10 ** 9) > F(506904887, 10 ** 9)  # GF-231 ceilings superseded
assert F(91243, 10 ** 30) > 450 * F(201, 10 ** 30)  # 9.1243e-26 exceeds 450 times 2.01e-28 (ratio 453.94...)
assert F(91243, 10 ** 30) < F(118194622, 10 ** 9) / 10 ** 16  # still 16+ orders below the 0.118194622 separate-source deficit
primes = [p for p in range(3, 98) if all(p % q for q in range(2, p))]
d0 = F(13, 64) * (1 - F(1, 192))
for p in primes:
    d0 *= 1 - F(1, p * p)
assert len(primes) == 24 and F(164, 1000) < d0 < F(1641, 10000)
c0 = 1 + sum(F(1, 2 ** h - 1) for h in range(1, 13)) + 2 * F(1, 2 ** 12)
assert F(26069, 10000) < c0 < F(2607, 1000) and c0 < 3  # dyadic-coin penalty C_0 for the squarefree companion, below the general value 3
print("Phase 42 ceilings 0.502541799 / 0.506904887, 450-fold collective saving, 0.164 < d_0 < 0.1641, 2.6069 < C_0 < 2.607: ok")

print("all replay assertions passed")
