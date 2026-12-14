#!/usr/bin/env python3
"""Phase 68 / D exact checks (portable, stdlib only, exact rationals; no floats).

Run:  python3 -I -B orbits.py   and   python3 -I -B -O orbits.py  (same stdout).
Every check raises SystemExit(1) on failure (no reliance on assert).

Checks
  1. Hit => nonzero balanced correction: ||3^j y|| >= 1/4  ==>  w_{j+1} != 0
     (exhaustive over rationals a/q, q < Q1, j < J1, tie cases excluded).
  2. Transfer count: #{j<N : some w_{j+1..j+h} != 0} <= h*W(N) + (h-1)
     (exhaustive over rationals; the brief's "+h" is therefore valid).
  3. Ternary coding: sign of sin(pi 3^j y) flips between j and j+1 iff trit
     d_{j+1}(y) = 1; sign of sin(2 pi 3^j y) flips iff d_{j+1}(2y) = 1.
     (parity of floor, exact).
  4. BBP multi-cut denominator wall: for bounded integer combinations
     sum_i c_i H_{n_i} of BBP heads, every prime p = 1 mod 4 with
     (8 n_max + 6)/3 < p <= 8 n_min + 1 and p not dividing K = sum c_i 16^{n_i}
     divides the reduced denominator of the combination mod 1.
"""
from fractions import Fraction as F
from math import floor, gcd
import hashlib, sys

def fail(msg):
    print("FAIL:", msg)
    raise SystemExit(1)

def rnd(x):            # floor(x + 1/2), exact
    return floor(x + F(1, 2))

def dist(x):           # distance to nearest integer, exact
    f = x - floor(x)
    return min(f, 1 - f)

out = []

# ---------- 1 and 2 ----------
Q1, J1 = 60, 14
n1 = n2 = 0
for q in range(2, Q1):
    for a in range(1, q):
        if gcd(a, q) != 1:
            continue
        y = F(a, q)
        R = [rnd(3**j * y) for j in range(J1 + 8)]
        e = [3**j * y - R[j] for j in range(J1 + 8)]
        if any(abs(t) == F(1, 2) for t in e):
            continue                      # tie: irrational y never ties
        w = [None] + [R[j + 1] - 3 * R[j] for j in range(J1 + 7)]   # w[1..]
        for j in range(J1):
            if dist(3**j * y) >= F(1, 4):
                n1 += 1
                if w[j + 1] == 0:
                    fail(f"hit without correction y={y} j={j}")
            if abs(w[j + 1]) > 1:
                fail(f"|w|>1 y={y} j={j}")
        for N in range(1, J1):
            W = sum(abs(w[i]) for i in range(1, N + 1))
            for h in range(1, 6):
                if N + h >= len(w):
                    continue
                bad = sum(1 for j in range(N)
                          if any(w[i] != 0 for i in range(j + 1, j + h + 1)))
                n2 += 1
                if bad > h * W + (h - 1):
                    fail(f"transfer bound y={y} N={N} h={h}")
                # good starts lie in the closed arc of radius 3^-h / 2
                for j in range(N):
                    if all(w[i] == 0 for i in range(j + 1, j + h + 1)):
                        if dist(3**j * y) > F(1, 2 * 3**h):
                            fail(f"arc y={y} j={j} h={h}")
out.append(f"check1 hit=>w!=0 cases={n1} ok")
out.append(f"check2 transfer cases={n2} ok")

# ---------- 3 ----------
n3 = 0
for q in range(2, 50):
    for a in range(1, 3 * q):
        y = F(a, q)
        for j in range(10):
            for mult, name in ((1, "y"), (2, "2y")):
                z = mult * y
                s0 = floor(3**j * z) % 2
                s1 = floor(3**(j + 1) * z) % 2
                d = floor(3 * (3**j * z - floor(3**j * z)))
                n3 += 1
                if (s0 != s1) != (d == 1):
                    fail(f"coding {name} y={y} j={j}")
out.append(f"check3 sign coding cases={n3} ok")

# ---------- 4 ----------
def bbp_head(n):
    s = F(0)
    for k in range(n + 1):
        s += F(16)**(n - k) * (F(4, 8*k+1) - F(2, 8*k+4) - F(1, 8*k+5) - F(1, 8*k+6))
    return s

def primes_upto(m):
    sv = bytearray([1]) * (m + 1); sv[0:2] = b"\x00\x00"
    for i in range(2, __import__("math").isqrt(m) + 1):
        if sv[i]:
            sv[i*i::i] = bytearray(len(sv[i*i::i]))
    return [i for i in range(m + 1) if sv[i]]

cache = {}
def H(n):
    if n not in cache:
        cache[n] = bbp_head(n)
    return cache[n]

cases = [((20, 21), (1, -1)), ((20, 23), (3, -1)), ((24, 25, 27), (1, -2, 1)),
         ((30, 31, 32, 33), (1, -3, 3, -1)), ((30, 34), (16, -1)),
         ((40, 41, 45), (2, 5, -7)), ((36, 52), (1, -1))]
for ns, cs in cases:
    K = sum(c * 16**n for c, n in zip(cs, ns))
    comb = sum(c * H(n) for c, n in zip(cs, ns))
    frac = comb - floor(comb)
    den = frac.denominator
    lo, hi = F(8 * max(ns) + 6, 3), 8 * min(ns) + 1
    P = [p for p in primes_upto(hi) if p % 4 == 1 and p > lo]
    missing = [p for p in P if K % p != 0 and den % p != 0]
    if missing:
        fail(f"wall cuts={ns} coeffs={cs} missing={missing}")
    killed = [p for p in P if K % p == 0]
    prodP = 1
    for p in P:
        if K % p:
            prodP *= p
    out.append(f"check4 cuts={ns} c={cs} K!=0={K != 0} window=({lo},{hi}] "
               f"primes={len(P)} killedByK={killed} log2(den)={den.bit_length()} "
               f"log2(forced part)={prodP.bit_length()}")

text = "\n".join(out) + "\n"
sys.stdout.write(text)
print("sha256(body)", hashlib.sha256(text.encode()).hexdigest())
