#!/usr/bin/env python3
"""Exact replay of the finite identities quoted in the Candidate A manuscript.

Standard library only, exact integer and Fraction arithmetic, no floating point.
Run:  python3 -B checks/replay_certificates.py
Every assertion corresponds to a finite statement of the manuscript. The Lean 4 declarations
named in VERIFICATION.md prove the same statements in the kernel (research checkpoint b4c8865).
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

print("all replay assertions passed")
