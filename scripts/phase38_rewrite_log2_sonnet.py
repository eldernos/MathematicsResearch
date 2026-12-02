#!/usr/bin/env python3
"""Phase 38 Wave I, Tracks B and C (W1-BC-Sonnet): exact rewrite grammar and ln 2 synthesis.

Companion to notes/phase38/w1-rewrite-log2-sonnet.md.  Standard library only.

Every proof-relevant quantity is an exact integer or Fraction.  The script audits its own
source with `ast`: no float literal, no float()/round()/math.* call, and true division
appears only inside the single helper `qdiv`, which wraps both operands in Fraction.
Decimal strings are produced from integer arithmetic only (`dec`).  Real constants
(ln 2, pi) are carried as rational enclosures [lo, hi] with an explicit tail bound.

Evidence labels used in the output:
  [FPS]   exact identity of formal power series, verified coefficient by coefficient
  [ENC]   rational enclosure check of a special value (finite certificate)
  [EXACT] exact integer / Fraction identity
  [SEARCH] exhaustive finite search with the stated bounds
Nothing here is a statement about the digits of ln 2 beyond what the note proves.
Cross-provider AI review is not independent human peer review.

Run:  python3 -B scripts/phase38_rewrite_log2_sonnet.py     (exit status 0 iff every check passes)
"""
from __future__ import annotations

import ast
import sys
from fractions import Fraction
from itertools import combinations
from math import gcd

# ----------------------------------------------------------------------------------------
# infrastructure
# ----------------------------------------------------------------------------------------
FAILS: list[str] = []
COUNT = [0]
SECTION_COUNTS: dict[str, int] = {}
CURRENT = ["init"]


def check(cond, label):
    COUNT[0] += 1
    SECTION_COUNTS[CURRENT[0]] = SECTION_COUNTS.get(CURRENT[0], 0) + 1
    if not cond:
        FAILS.append(f"{CURRENT[0]}: {label}")
    return bool(cond)


def say(s=""):
    print(s)


def section(name):
    CURRENT[0] = name
    say("")
    say("=" * 100)
    say(name)
    say("=" * 100)


def qdiv(a, b):
    """The only true division in this file (operands are wrapped in Fraction)."""
    return Fraction(a) / Fraction(b)


def dec(q, digits=6):
    """Decimal string of a Fraction, truncated toward zero, from integer arithmetic."""
    q = Fraction(q)
    sign = "-" if q < 0 else ""
    q = abs(q)
    n = (q.numerator * 10 ** digits) // q.denominator
    s = str(n).rjust(digits + 1, "0")
    return sign + s[:-digits] + "." + s[-digits:]


def audit_source():
    """AST audit: no float literal, no float-producing call, true division only in qdiv."""
    src = open(__file__, encoding="utf-8").read()
    tree = ast.parse(src)
    problems = []
    div_ok = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "qdiv":
            for sub in ast.walk(node):
                if hasattr(sub, "lineno"):
                    div_ok.add(sub.lineno)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            problems.append(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Constant) and isinstance(node.value, complex):
            problems.append(f"complex literal at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in (
            "float", "round", "complex"):
            problems.append(f"call {node.func.id}() at line {node.lineno}")
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id in (
            "math", "cmath", "random", "time", "statistics", "decimal"):
            problems.append(f"module use {node.value.id}.{node.attr} at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div) and node.lineno not in div_ok:
            problems.append(f"true division outside qdiv at line {node.lineno}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            problems.append(f"augmented division at line {node.lineno}")
        if (isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow)
                and isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub)
                and isinstance(node.right.operand, ast.Constant)):
            problems.append(f"negative literal exponent at line {node.lineno}")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module]
            for m in mods:
                if m in ("cmath", "random", "numpy", "decimal", "mpmath", "sympy"):
                    problems.append(f"forbidden import {m} at line {node.lineno}")
                if m == "math" and not (isinstance(node, ast.ImportFrom) and [a.name for a in node.names] == ["gcd"]):
                    problems.append(f"math import other than gcd at line {node.lineno}")
    return problems


# ----------------------------------------------------------------------------------------
# number theory
# ----------------------------------------------------------------------------------------
def sieve_primes(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, n + 1):
        if i * i > n:
            break
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def mobius_table(n):
    mu = [1] * (n + 1)
    mu[0] = 0
    for p in sieve_primes(n):
        for m in range(p, n + 1, p):
            mu[m] = -mu[m]
        for m in range(p * p, n + 1, p * p):
            mu[m] = 0
    return mu


MU = mobius_table(4096)


def mobius(n):
    f = small_factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def divisors(n):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i * i != n:
                ds.append(n // i)
        i += 1
    return sorted(ds)


def small_factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def is_prime_mr(n):
    if n < 2:
        return False
    sp = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in sp:
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in sp:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d
        c += 1


def factorint(n):
    """Full factorization (trial division then Pollard rho); valid for n < 2^100 in practice."""
    f = {}
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime_mr(m):
            f[m] = f.get(m, 0) + 1
            continue
        d = pollard(m)
        stack.append(d)
        stack.append(m // d)
    return f


def lcm_upto(n):
    L = 1
    for k in range(1, n + 1):
        L = L * k // gcd(L, k)
    return L


def v_p(n, p):
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def ord_mod(a, p):
    x, k = a % p, 1
    while x != 1:
        x = x * a % p
        k += 1
    return k


# ----------------------------------------------------------------------------------------
# rational enclosures of real constants (no floats)
# ----------------------------------------------------------------------------------------
def ln1p_enc(x, bits):
    """Enclosure (lo, hi) of ln(1+x), |x| < 1, with tail bound below 2^-bits."""
    x = Fraction(x)
    ax = abs(x)
    s = Fraction(0)
    p = Fraction(1)
    n = 0
    one_minus = 1 - ax
    while True:
        n += 1
        p *= x
        s += qdiv(p, n) if n % 2 == 1 else -qdiv(p, n)
        tail = qdiv(abs(p) * ax, (n + 1) * one_minus)
        if tail * (1 << bits) < 1:
            return s - tail, s + tail


def mid(e):
    return qdiv(e[0] + e[1], 2)


def neg_enc(e):
    return -e[1], -e[0]


def add_enc(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale_enc(a, c):
    c = Fraction(c)
    lo, hi = a[0] * c, a[1] * c
    return (lo, hi) if lo <= hi else (hi, lo)


def contains(enc, v):
    return enc[0] <= v <= enc[1]


def overlap(a, b):
    return a[0] <= b[1] and b[0] <= a[1]


BITS = 700
LN2 = neg_enc(ln1p_enc(Fraction(-1, 2), BITS))          # ln 2 = -ln(1 - 1/2)
LN2_LO, LN2_HI = LN2


def ell(d, b=2, bits=BITS):
    """l_d^{(b)} = -ln(1 - b^-d) as an enclosure."""
    return neg_enc(ln1p_enc(Fraction(-1, b ** d), bits))


def ln_rat_enc(num, den, bits=300):
    """Enclosure of ln(num/den) for positive integers, using ln 2 and ln(1+x) with |x| <= 1/2."""
    q = Fraction(num, den)
    e = 0
    while q > Fraction(3, 2):
        q = qdiv(q, 2)
        e += 1
    while q < Fraction(3, 4):
        q *= 2
        e -= 1
    return add_enc(scale_enc(LN2, e), ln1p_enc(q - 1, bits))


def li_enc(s, x, bits=BITS):
    """Enclosure of Li_s(x) = sum x^k / k^s for 0 < x <= 1/2, s >= 1."""
    x = Fraction(x)
    tot = Fraction(0)
    p = Fraction(1)
    k = 0
    while True:
        k += 1
        p *= x
        tot += qdiv(p, k ** s)
        tail = qdiv(p * x, 1 - x)
        if tail * (1 << bits) < 1:
            return tot, tot + tail


def atan_enc(x, bits=BITS):
    """Enclosure of arctan(x), |x| <= 1/2."""
    x = Fraction(x)
    tot = Fraction(0)
    p = x
    k = 0
    while True:
        term = qdiv(p, 2 * k + 1)
        tot += term if k % 2 == 0 else -term
        k += 1
        p *= x * x
        tail = qdiv(abs(p), 2 * k + 1)
        if tail * (1 << bits) < 1:
            return tot - tail, tot + tail


PI = add_enc(scale_enc(atan_enc(Fraction(1, 5)), 16), scale_enc(atan_enc(Fraction(1, 239)), -4))


# ----------------------------------------------------------------------------------------
# truncated formal power series over Q (index = exponent of t)
# ----------------------------------------------------------------------------------------
E = 160


def zeros(e=E):
    return [Fraction(0)] * (e + 1)


def ser_add(*ss):
    out = zeros(len(ss[0]) - 1)
    for s in ss:
        for i, c in enumerate(s):
            out[i] += c
    return out


def ser_scale(s, c):
    c = Fraction(c)
    return [c * x for x in s]


def ser_mul(a, b):
    e = len(a) - 1
    out = zeros(e)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j in range(e + 1 - i):
            if b[j] != 0:
                out[i + j] += x * b[j]
    return out


def ser_pow_t(s, m):
    """s(t^m)."""
    e = len(s) - 1
    out = zeros(e)
    for i, c in enumerate(s):
        if i * m <= e:
            out[i * m] = c
        else:
            break
    return out


def Lam(e=E):
    """Lambda(t) = -log(1-t) = sum t^n / n."""
    s = zeros(e)
    for n in range(1, e + 1):
        s[n] = Fraction(1, n)
    return s


def Li_series(s_ord, e=E):
    """Li_s(t) = sum t^k / k^s  (s = 0 gives t/(1-t))."""
    out = zeros(e)
    for k in range(1, e + 1):
        out[k] = Fraction(1, k ** s_ord) if s_ord > 0 else Fraction(1)
    return out


def poly_to_series(poly, e=E):
    out = zeros(e)
    for i, c in enumerate(poly):
        if i <= e:
            out[i] = Fraction(c)
    return out


def series_log_poly(f, e=E):
    """log of a series with f[0] = 1."""
    assert f[0] == 1
    g = zeros(e)
    for n in range(1, e + 1):
        acc = n * f[n] if n < len(f) else Fraction(0)
        for k in range(1, n):
            if n - k < len(f):
                acc -= k * g[k] * f[n - k]
        g[n] = qdiv(acc, n)
    return g


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def poly_divexact(a, b):
    a = [Fraction(x) for x in a]
    q = [Fraction(0)] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = qdiv(a[i + len(b) - 1], b[-1])
        for j, y in enumerate(b):
            a[i + j] -= q[i] * y
    assert all(x == 0 for x in a[:len(b) - 1])
    return [int(x) for x in q]


_CYC = {}


def cyclotomic_poly(n):
    if n in _CYC:
        return _CYC[n]
    num = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n:
            num = poly_divexact(num, cyclotomic_poly(d))
    _CYC[n] = num
    return num


def poly_mod(a, m):
    a = [Fraction(x) for x in a]
    dm = len(m) - 1
    for i in range(len(a) - 1, dm - 1, -1):
        c = qdiv(a[i], m[-1])
        if c != 0:
            for j, y in enumerate(m):
                a[i - dm + j] -= c * y
    return a[:dm] if dm > 0 else []


# ----------------------------------------------------------------------------------------
# SECTION B: rewrite grammar with typed rules and exact verification
# ----------------------------------------------------------------------------------------
RULES = []


def rule(rid, name, kind, cls, convergence, ok, note=""):
    RULES.append(dict(id=rid, name=name, kind=kind, cls=cls, convergence=convergence, ok=ok, note=note))
    check(ok, f"rule {rid} {name}")


def section_grammar():
    section("SECTION B: rewrite grammar (B1-B2). Every rule instance is verified as an exact FPS identity")
    T = Lam()
    e = E

    # G-01 geometric interval partition [2^k, 2^{k+1})
    acc = zeros()
    k = 0
    while (1 << k) <= e:
        blk = zeros()
        for n in range(1 << k, min((1 << (k + 1)) - 1, e) + 1):
            blk[n] = Fraction(1, n)
        acc = ser_add(acc, blk)
        k += 1
    rule("G-01", "geometric interval partition", "FPS+SV", "R",
         "terms are nonnegative at t in (0,1): Tonelli; blocks are finite sums", acc == T)

    # G-02 valuation partition (prime-factor partition) by p-adic valuation, p = 2, 3, 5
    ok = True
    for p in (2, 3, 5):
        out = zeros()
        for m in range(1, e + 1):
            if m % p == 0:
                continue
            j = 0
            while m * p ** j <= e:
                out[m * p ** j] += Fraction(1, m * p ** j)
                j += 1
        ok = ok and out == T
    rule("G-02", "valuation partition n = p^j m, p not dividing m (SY-09)", "FPS+SV", "R",
         "nonnegative terms at 0<t<1 (Tonelli); unique factorization n = p^j m", ok)

    # G-03 residue-class filter via roots of unity, exact in Q[x]/Phi_q
    ok = True
    for q in (2, 3, 4, 5, 6, 7, 8, 9, 10, 12):
        ph = cyclotomic_poly(q)
        for a in range(q):
            for n in range(1, 4 * q + 1):
                # sum_j zeta^{j (n-a)} reduced mod Phi_q must be q [n = a mod q]
                tot = [Fraction(0)] * q
                for j in range(q):
                    tot[(j * (n - a)) % q] += 1
                red = poly_mod(tot, ph)
                want = [Fraction(0)] * (len(ph) - 1)
                if (n - a) % q == 0:
                    want[0] = Fraction(q)
                ok = ok and red == want
    rule("G-03", "residue-class filter by q-th roots of unity", "FPS (SV needs |zeta t|<1)", "R",
         "|zeta t| = |t| < 1 so each Lambda(zeta^j t) converges absolutely; finite average", ok)

    # G-04 Moebius inversion  sum_d mu(d) F(t^d) = Lambda(t),  F(t) = sum_k Lambda(t^k)
    F = zeros()
    for k in range(1, e + 1):
        F = ser_add(F, ser_pow_t(T, k))
    out = zeros()
    for d in range(1, e + 1):
        out = ser_add(out, ser_scale(ser_pow_t(F, d), MU[d]))
    rule("G-04", "Moebius inversion sum_d mu(d) F(t^d) = Lambda(t)  (GF-09)", "FPS+SV", "R",
         "absolutely convergent double sum at t = 1/2: sum_d sum_k t^{dk}/k <= sum_d Lambda(t^d) < infinity",
         out == T)

    # G-05 weighted Moebius collapse for Li_s: sum_d mu(d) d^-s Li_s(t^d) = t
    ok = True
    for s_ord in (0, 1, 2, 3, 4):
        out = zeros()
        for d in range(1, e + 1):
            out = ser_add(out, ser_scale(ser_pow_t(Li_series(s_ord), d), Fraction(MU[d], d ** s_ord)))
        want = zeros()
        want[1] = Fraction(1)
        ok = ok and out == want
    rule("G-05", "Moebius-polylog collapse sum_d mu(d) d^-s Li_s(t^d) = t (s=0..4)", "FPS (SV for |t|<1)", "R",
         "absolute convergence for |t|<1 since sum_d d^-s Li_s(|t|^d) < infinity", ok)

    # G-06 Dirichlet kernel inversion: any weight A(n)/n is Sum_d a(d) Lambda(t^d), a = (A * mu)(d)/d
    def kernel_check(A):
        want = zeros()
        for n in range(1, e + 1):
            want[n] = qdiv(A(n), n)
        out = zeros()
        for d in range(1, e + 1):
            ad = sum(MU[d // g] * A(g) for g in divisors(d))
            if ad != 0:
                out = ser_add(out, ser_scale(ser_pow_t(T, d), qdiv(ad, d)))
        return out == want

    tests = [lambda n: 1, lambda n: 0 if n % 3 == 0 else 1, lambda n: n * n, lambda n: (n * n + 3) % 7,
             lambda n: 4 * (n % 2 == 0) + 3 * (n % 3 == 0) - 6 * (n % 6 == 0)]
    rule("G-06", "Dirichlet convolution/deconvolution: weight A(n)/n <-> kernel a=(A*mu)/d", "FPS", "R",
         "formal; absolute convergence at t = 1/2 whenever |a(d)| <= C^d with C < 2", all(kernel_check(A) for A in tests))

    # G-07 inclusion-exclusion over a finite prime set S (rough part) and rough-kernel (smooth part)
    ok = True
    for S in ([3], [2, 3], [3, 5], [2, 3, 5, 7]):
        P = 1
        for p in S:
            P *= p
        out = zeros()
        for d in divisors(P):
            out = ser_add(out, ser_scale(ser_pow_t(T, d), Fraction(MU[d], d)))
        want = zeros()
        for n in range(1, e + 1):
            if gcd(n, P) == 1:
                want[n] = Fraction(1, n)
        ok = ok and out == want
        # smooth part from the S-rough kernel
        out2 = zeros()
        for d in range(1, e + 1):
            if gcd(d, P) == 1 and MU[d] != 0:
                out2 = ser_add(out2, ser_scale(ser_pow_t(T, d), Fraction(MU[d], d)))
        want2 = zeros()
        for n in range(1, e + 1):
            m = n
            for p in S:
                while m % p == 0:
                    m //= p
            if m == 1:
                want2[n] = Fraction(1, n)
        ok = ok and out2 == want2
    rule("G-07", "inclusion-exclusion / S-rough and S-smooth Moebius kernels", "FPS+SV", "R",
         "finite sum (rough part) or absolutely convergent (smooth part)", ok)

    # G-08 cyclotomic factorization: log(1 - t^n) = sum_{d | n} log Phi_d(t)
    ok = True
    for n in (6, 12, 30, 60):
        lhs = ser_scale(ser_pow_t(T, n), -1)
        rhs = zeros()
        for d in divisors(n):
            if d == 1:
                rhs = ser_add(rhs, ser_scale(T, -1))
            else:
                rhs = ser_add(rhs, series_log_poly(poly_to_series(cyclotomic_poly(d))))
        ok = ok and lhs == rhs
    rule("G-08", "cyclotomic factorization log(1-t^n) = sum_{d|n} log Phi_d(t)", "FPS+SV", "R",
         "each Phi_d is a polynomial with Phi_d(0) = 1 (d>1), log series converges for |t| < 1 (no zero in the disc)", ok)

    # G-09 r-ary telescoping product (Euler/Mahler): prod_j (1 + ... + t^{(r-1) r^j}) = sum_{n < r^J} t^n
    ok = True
    for r in (2, 3, 5):
        for J in range(0, 4):
            prod = [1]
            for j in range(J + 1):
                fj = [0] * ((r - 1) * r ** j + 1)
                for i in range(r):
                    fj[i * r ** j] = 1
                prod = poly_mul(prod, fj)
            ok = ok and prod == [1] * (r ** (J + 1))
    rule("G-09", "telescoping product 1/(1-t) = prod_j P_r(t^{r^j})", "FPS (SV for |t|<1)", "R",
         "partial products = (1-t^{r^{J+1}})/(1-t) -> 1/(1-t); sum_j |log P_r(t^{r^j})| <= 2 sum_j Lambda(|t|^{r^j}) < infinity", ok)

    # G-10 partial fractions: sum t^n/(n(n+1)) = 1 - (1-t) Lambda(t)/t   (changes the weight function)
    lhs = zeros()
    for n in range(1, e):
        lhs[n] = Fraction(1, n * (n + 1))
    rhs = zeros()
    rhs[0] = Fraction(1)
    lam1 = zeros()  # (1-t) Lambda(t)/t  coefficient at t^n
    for n in range(0, e):
        lam1[n] = Fraction(1, n + 1) - (Fraction(1, n) if n >= 1 else 0)
    for n in range(0, e):
        rhs[n] = rhs[n] - lam1[n]
    ok = all(lhs[n] == rhs[n] for n in range(0, e))
    rule("G-10", "partial fractions 1/(n(n+1)) = 1/n - 1/(n+1)", "FPS+SV", "S",
         "absolutely convergent; at t=1/2 gives ln 2 = 1 - sum 2^-n/(n(n+1)) (new weights, rational compensator 1)", ok)

    # G-11 summation by parts: sum H_n t^n = Lambda(t)/(1-t)
    lhs = zeros()
    h = Fraction(0)
    for n in range(1, e + 1):
        h += Fraction(1, n)
        lhs[n] = h
    rhs = ser_mul(T, [Fraction(1)] * (e + 1))
    rule("G-11", "summation by parts sum H_n t^n = Lambda(t)/(1-t)", "FPS+SV", "S",
         "absolutely convergent for |t|<1; at t = 1/2: ln 2 = (1/2) sum H_n 2^-n", lhs == rhs)

    # G-12 carry gauge a'_n = a_n + b delta_n - delta_{n+1}: exact finite telescoping, delta_n = 1/lcm(1..n)
    ok = True
    for b in (2, 3):
        L = [1] + [lcm_upto(n) for n in range(1, 41)]
        for N in range(1, 40):
            lhs_ = sum((b * Fraction(1, L[n]) - Fraction(1, L[n + 1])) * Fraction(1, b ** n) for n in range(1, N + 1))
            rhs_ = Fraction(1, L[1]) - Fraction(1, L[N + 1]) * Fraction(1, b ** N)
            ok = ok and lhs_ == rhs_
    rule("G-12", "rational carry gauge (EA-40 type), exact telescoping", "EXACT", "S",
         "finite sums identical; infinite version needs delta_n b^-n -> 0", ok)

    # G-13 rational (Moebius-transformation) substitution Lambda(t) = 2 atanh(t/(2-t))
    u = zeros()
    for n in range(1, e + 1):
        u[n] = Fraction(1, 2 ** n)
    # u(t) = (t/2)/(1 - t/2)
    ser = zeros()
    pw = [Fraction(1)] + [Fraction(0)] * e
    for j in range(0, e):
        pw = ser_mul(pw, u) if j > 0 else u[:]
        # pw = u^(j+1) ; atanh needs odd powers
        if (j + 1) % 2 == 1:
            ser = ser_add(ser, ser_scale(pw, qdiv(2, j + 1)))
        if all(x == 0 for x in pw):
            break
    rule("G-13", "rational substitution Lambda(t) = 2 atanh(t/(2-t))", "FPS; SV at t=1/2 gives u=1/3", "S",
         "|u(t)| < 1 on 0 <= t < 1 (u(1^-) = 1): atanh series converges absolutely; radix changes to 3", ser == T)

    # G-14 integral-kernel subdivision: prod_{k=K}^{2K-1} (1 + 1/k) = 2
    ok = True
    for K in range(1, 80):
        prod = Fraction(1)
        for k in range(K, 2 * K):
            prod *= Fraction(k + 1, k)
        ok = ok and prod == 2
    rule("G-14", "integral-kernel subdivision ln 2 = sum_{k=K}^{2K-1} ln(1+1/k)", "EXACT", "S",
         "finite; each log expanded for |1/k|<1 (k>=2); K = 1 term is the boundary x=1", ok)

    # G-15 Mahler functional equation H(t^2) = H(t) - t and mixed-radix chains
    H = zeros()
    j = 0
    while (1 << j) <= e:
        H[1 << j] = Fraction(1)
        j += 1
    ok = ser_pow_t(H, 2) == ser_add(H, ser_scale([Fraction(0), Fraction(1)] + [Fraction(0)] * (e - 1), -1))
    # signed Mahler transform (OP-22): Lambda = sum_k (-1)^(k-1) H(t^k)/k
    out = zeros()
    for k in range(1, e + 1):
        out = ser_add(out, ser_scale(ser_pow_t(H, k), Fraction((-1) ** (k - 1), k)))
    ok = ok and out == T
    chains = [lambda j: 2, lambda j: 3, lambda j: 5, lambda j: (2, 3, 2, 5)[j % 4], lambda j: (2, 4, 2, 6)[j % 4],
              lambda j: 2 + (j % 3)]
    for ch in chains:
        out = zeros()
        R = 1
        j = 0
        while R <= e:
            r = ch(j)
            for k in range(1, e // R + 1):
                coef = Fraction(1 - (r if k % r == 0 else 0), k)
                out[k * R] += coef
            R *= r
            j += 1
        ok = ok and out == T
    rule("G-15", "Mahler functional equation and mixed-radix signed Mahler transform", "FPS+SV", "R",
         "sum_j |log P_r(t^{R_j})| <= 2 sum_j Lambda(t^{R_j}) < infinity at t = 1/2 (R_j >= 2^j)", ok)

    # G-16 polylog duplication  Li_s(t) + Li_s(-t) = 2^{1-s} Li_s(t^2)
    ok = True
    for s_ord in (1, 2, 3):
        L1 = Li_series(s_ord)
        L2 = Li_series(s_ord)
        neg = [c * (-1) ** i for i, c in enumerate(L1)]
        lhs = ser_add(L1, neg)
        rhs = ser_scale(ser_pow_t(L2, 2), qdiv(1, 2 ** (s_ord - 1)))
        ok = ok and lhs == rhs
    rule("G-16", "polylog duplication Li_s(t)+Li_s(-t) = 2^(1-s) Li_s(t^2)  (ln(1+x) = l_2k - l_k rewrites)", "FPS+SV", "R",
         "absolute convergence for |t| < 1", ok)

    # Conditionally convergent hazard: rearrangement defect, exact finite identity (rule hazard H-1)
    ok = True
    for N in range(1, 200):
        # rearranged partial sum with N blocks (1 positive, 2 negative): sum_{k<=N} 1/(2k-1) - 1/(4k-2) - 1/(4k)
        rearr = sum(Fraction(1, 2 * k - 1) - Fraction(1, 4 * k - 2) - Fraction(1, 4 * k) for k in range(1, N + 1))
        orig = sum(Fraction((-1) ** (n + 1), n) for n in range(1, 2 * N + 1))
        ok = ok and rearr == qdiv(orig, 2)
    check(ok, "rearrangement defect: rearranged partial sums are exactly one half of the original")
    hn = sum(Fraction(1, n) for n in range(1, 1001))
    check(hn > 7, "H_1000 > 7: Lambda(1) diverges, so the formal Moebius identity has no value at t = 1")

    say("")
    say(f"{'id':5} {'cls':3} {'kind':34} name")
    for r in RULES:
        say(f"{r['id']:5} {r['cls']:3} {r['kind'][:34]:34} {r['name']}")

    # omega-invariance statement: every class R rule above reproduces the Taylor weights exactly
    n_r = sum(1 for r in RULES if r["cls"] == "R" and r["ok"])
    n_s = sum(1 for r in RULES if r["cls"] == "S" and r["ok"])
    say(f"class R rules verified (output weight function equals 1/n): {n_r}; class S rules verified: {n_s}")
    check(n_r == 11 and n_s == 5, "rule class counts")


# ----------------------------------------------------------------------------------------
# SECTION C1: ln 2 representation history, reconstructions
# ----------------------------------------------------------------------------------------
def section_history():
    section("SECTION C1: reconstruction of the recorded ln 2 representations")
    # Taylor / Mercator
    tay = ln1p_enc(Fraction(-1, 2), 200)
    check(overlap(neg_enc(tay), LN2), "Mercator series encloses ln 2")
    # atanh / Euler rational log decompositions: exact multiplicative identities
    check(qdiv(Fraction(4, 3), Fraction(2, 3)) == 2, "2 atanh(1/3) = ln((1+1/3)/(1-1/3)) = ln 2")
    prod = Fraction(27, 25) ** 9 * Fraction(2400, 2401) * Fraction(4375, 4374) ** 4
    check(prod == 2, "ln 2 = 18 acoth 26 - 2 acoth 4801 + 8 acoth 8749 (exact product)")
    prod4 = (Fraction(126, 125) ** 72) * (Fraction(225, 224) ** 27) * (Fraction(2400, 2401) ** 19) * (Fraction(4375, 4374) ** 31)
    check(prod4 == 2, "ln 2 = 144 atanh(1/251)+54 atanh(1/449)-38 atanh(1/4801)+62 atanh(1/8749) (exact product)")
    check(Fraction(3, 2) * Fraction(7, 6) * Fraction(8, 7) == 2, "GF-194 three-term identity ln 2 = ln(3/2)+ln(7/6)+ln(8/7)")
    # SY-09 / CR-07: valuation partition. exact numerical encl. of ordered tails: see section 7
    # OP-13: horizontal dyadic rows, termwise identity and the recursion r_{j+1} = 2^{d 2^j + 1} r_j + 1 (mod d)
    ok = True
    for n in range(1, 3000):
        d, j = n, 0
        while d % 2 == 0:
            d //= 2
            j += 1
        ok = ok and Fraction(1, 2 ** n * n) == Fraction(1, d) * Fraction(1, 2 ** (d * 2 ** j + j))
    check(ok, "OP-13 termwise identity 2^-n/n = (1/d) 2^-(d 2^j + j), n = d 2^j")
    r = 1
    seq3 = []
    for j in range(8):
        seq3.append(r)
        r = (pow(2, 3 * 2 ** j + 1, 3) * r + 1) % 3
    check(seq3[1:] == [2] * 7, "OP-13 d=3: r_1 = 2 and r_j = 2 thereafter")
    r = 1
    seq5 = []
    for j in range(8):
        seq5.append(r)
        r = (pow(2, 5 * 2 ** j + 1, 5) * r + 1) % 5
    check(seq5[:3] == [1, 0, 1], "OP-13 d=5: r_0=1, r_1=0, r_2=1")
    check(qdiv(qdiv(1, 2), 1 - qdiv(1, 16)) == Fraction(8, 15) and qdiv(Fraction(8, 15), 8) == Fraction(1, 15), "OP-13 weights 8/15 and 1/15")
    # GF-09: chronological prefixes of the Moebius collapse are exactly the Taylor prefixes
    ok = True
    for n in range(1, 400):
        s = sum(MU[m] * sum(Fraction(1, dd) for dd in divisors(n // m)) for m in divisors(n))
        ok = ok and s == Fraction(1, n)
    check(ok, "GF-09: (mu * sigma_{-1})(n) = 1/n for n < 400, so chronological prefixes equal the Taylor prefixes")
    for M in (3, 6, 12, 24, 40):
        tot = (Fraction(0), Fraction(0))
        for m in range(1, M + 1):
            if MU[m] == 0:
                continue
            q = Fraction(1, 2 ** m)
            Fq, p, n = Fraction(0), Fraction(1), 0
            while n < BITS // m + 2:
                n += 1
                p *= q
                Fq += p * sum(Fraction(1, dd) for dd in divisors(n))
            tail = qdiv(p * q * 2 * (BITS), 1) * 4
            enc = (Fq - tail, Fq + tail)
            tot = add_enc(tot, scale_enc(enc, MU[m]))
        err_lo = LN2_LO - tot[1]
        err_hi = LN2_HI - tot[0]
        check(abs(err_lo) <= qdiv(16, 9 * 2 ** M) and abs(err_hi) <= qdiv(16, 9 * 2 ** M),
              f"GF-09 truncation error <= (16/9) 2^-{M}")
    # OP-22 reconstruction: sandwich for the retained-K signed Mahler transform at x = 1/2
    ok = True
    for K in range(1, 41):
        tot = (Fraction(0), Fraction(0))
        for k in range(1, K + 1):
            hk = Fraction(0)
            j = 0
            while k * 2 ** j <= BITS:
                hk += Fraction(1, 2 ** (k * 2 ** j))
                j += 1
            enc = (hk, hk + Fraction(1, 2 ** (BITS - 2)))
            tot = add_enc(tot, scale_enc(enc, qdiv((-1) ** (k - 1), k)))
        diff_lo, diff_hi = LN2_LO - tot[1], LN2_HI - tot[0]
        sgn = (-1) ** K
        lo, hi = (diff_lo, diff_hi) if sgn == 1 else (-diff_hi, -diff_lo)
        lower = qdiv(2, 3) * qdiv(1, 2 ** (K + 1) * (K + 1))
        upper = qdiv(qdiv(1, 2 ** (K + 1) * (K + 1)), 1 - qdiv(1, 2 ** (K + 1)))
        ok = ok and lo >= lower and hi <= upper
    check(ok, "OP-22 sandwich (2/3) 2^-(K+1)/(K+1) <= (-1)^K (ln2 - A_K) <= 2^-(K+1)/((K+1)(1-2^-(K+1))), K=1..40")
    # CC-01: ln 2 = 2 sum 1/(j 4^j) + sum (-1)^{j+1}/(j 8^j); error and denominator
    ok1 = ok2 = True
    for N in range(0, 160):
        Y = Fraction(0)
        for j in range(1, N // 2 + 1):
            Y += Fraction(2 * 2 ** (N - 2 * j), j)
        for j in range(1, N // 3 + 1):
            Y += Fraction((-1) ** (j + 1) * 2 ** (N - 3 * j), j)
        dlo = LN2_LO * 2 ** N - Y
        dhi = LN2_HI * 2 ** N - Y
        ok1 = ok1 and dlo >= 0 and dhi <= qdiv(4, N + 1)
        L = lcm_upto(N // 2) if N >= 2 else 1
        ok2 = ok2 and (Y * L).denominator == 1
    check(ok1, "CC-01: 0 <= 2^N ln 2 - Y_N <= 4/(N+1), N < 160")
    check(ok2, "CC-01: denominator of Y_N divides lcm(1..floor(N/2)), N < 160")


# ----------------------------------------------------------------------------------------
# SECTION C3a: rank-2 theorem for finite dyadic logarithm relations; periodic divisor masks
# ----------------------------------------------------------------------------------------
def cyc_value_2(k):
    num, den = 1, 1
    for d in divisors(k):
        mu = mobius(k // d)
        if mu == 1:
            num *= (2 ** d - 1)
        elif mu == -1:
            den *= (2 ** d - 1)
    assert num % den == 0
    return num // den


def has_primitive_prime(k):
    v = cyc_value_2(k)
    for p in small_factor(k):
        while v % p == 0:
            v //= p
    return v > 1


def rank_over_Q(rows):
    M = [[Fraction(x) for x in r] for r in rows]
    rank = 0
    ncols = len(M[0]) if M else 0
    for c in range(ncols):
        piv = None
        for i in range(rank, len(M)):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = qdiv(1, M[rank][c])
        M[rank] = [x * inv for x in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rank])]
        rank += 1
    return rank


def section_rank2():
    section("SECTION C3a: finite dyadic logarithm relations form a rank-2 lattice (Zsigmondy); periodic divisor masks")
    exc = [k for k in range(1, 401) if not has_primitive_prime(k)]
    say(f"k <= 400 with no primitive prime divisor of 2^k - 1 (computed from Phi_k(2) with the primes of k stripped): {exc}")
    check(exc == [1, 6], "Zsigmondy exceptions for base 2 up to 400 are exactly k = 1, 6")
    K = 64
    facs = {k: factorint(2 ** k - 1) for k in range(1, K + 1)}
    oddp = sorted({p for f in facs.values() for p in f if p != 2})
    rows = [[facs[k].get(p, 0) for k in range(1, K + 1)] for p in oddp]
    rk = rank_over_Q(rows)
    say(f"valuation matrix of 2^k - 1 at the {len(oddp)} odd primes dividing some 2^k-1, k <= {K}: rank {rk}, nullity {K - rk}")
    check(K - rk == 2, "nullity of the odd-prime valuation matrix equals 2 for k <= 64")
    # kernel basis: e_1 and e_6 - e_3 - 2 e_2
    v1 = [0] * K
    v1[0] = 1
    v2 = [0] * K
    v2[5], v2[2], v2[1] = 1, -1, -2
    for v in (v1, v2):
        check(all(sum(r[i] * v[i] for i in range(K)) == 0 for r in rows), "kernel vector annihilates all odd-prime valuations")
    # the relations themselves
    check(qdiv(Fraction(63, 64), Fraction(7, 8) * Fraction(3, 4) ** 2) == 2, "ln 2 = ln(1-2^-6) - ln(1-2^-3) - 2 ln(1-2^-2) (exact)")
    check(Fraction(16, 9) * Fraction(8, 7) * Fraction(63, 64) == 2, "equivalently 2 l_2 + l_3 - l_6 = ln 2 with l_d = -ln(1-2^-d)")
    # periodic divisor masks: A(n) = sum_{d|n} d a(d), value sum_n A(n) 2^-n / n = sum_d a(d) l_d
    ell_enc = {d: ell(d) for d in (1, 2, 3, 6)}
    pencil_ok = True
    for mu in (-2, -1, 0, 1, 2, 3):
        def W(n, mu=mu):
            return (1 - mu) + mu * (4 * (n % 2 == 0) + 3 * (n % 3 == 0) - 6 * (n % 6 == 0))
        M = 700
        tot = sum(Fraction(W(n), n * 2 ** n) for n in range(1, M + 1))
        tail = Fraction(30, 2 ** M)
        enc = (tot - tail, tot + tail)
        pencil_ok = pencil_ok and overlap(enc, LN2)
    check(pencil_ok, "pencil W_mu(n) = (1-mu) + mu(4[2|n]+3[3|n]-6[6|n]) has value ln 2 for mu = -2..3")
    # optimality inside the pencil: first nonzero weight position
    first = {}
    for mu in (0, 1, 2, -1):
        n = 1
        while ((1 - mu) + mu * (4 * (n % 2 == 0) + 3 * (n % 3 == 0) - 6 * (n % 6 == 0))) == 0:
            n += 1
        first[mu] = n
    say(f"first index with nonzero weight in the pencil, mu -> first n: {first}")
    check(first[1] == 2 and first[0] == 1 and first[2] == 1 and first[-1] == 1, "only mu = 1 removes the n = 1 layer")
    # CC-01 is mu = 1 : weights 4 on even n, 3 on multiples of 3, -6 on multiples of 6
    ok = True
    for N in range(1, 40):
        w = 4 * (N % 2 == 0) + 3 * (N % 3 == 0) - 6 * (N % 6 == 0)
        # CC-01 weights: 2*2/N for N even (n=2j: 2/j = 4/N); 3 (-1)^{j+1}/N for N=3j; sign (-1)^{N/3+1}
        cc = 4 * (N % 2 == 0)
        if N % 3 == 0:
            cc += 3 * (-1) ** (N // 3 + 1)
        ok = ok and w == cc
    check(ok, "CC-01 weights equal the mu = 1 member of the pencil")
    # rough masks never rational multiples of ln 2: kernel (a(1)=1, a(d)=mu(d)/d, d | P) vs span{e_1, 2e_2+e_3-e_6}
    allbad = True
    for S in ([2], [3], [5], [7], [2, 3], [2, 5], [3, 5], [3, 7], [2, 3, 5], [2, 3, 5, 7]):
        P = 1
        for p in S:
            P *= p
        a = {d: Fraction(MU[d], d) for d in divisors(P)}
        inspan = all(d in (1, 2, 3, 6) for d in a if a[d] != 0)
        if inspan:
            # need (a2, a3, a6) proportional to (2, 1, -1)
            a2, a3, a6 = a.get(2, 0), a.get(3, 0), a.get(6, 0)
            inspan = (a2 * 1 == a3 * 2) and (a3 * -1 == a6 * 1) if (a2, a3, a6) != (0, 0, 0) else True
        allbad = allbad and not inspan
    check(allbad, "no nonempty S-rough mask has value in Q ln 2 (S among 10 prime sets)")


# ----------------------------------------------------------------------------------------
# SECTION C4: Moebius / divisor-lattice synthesis
# ----------------------------------------------------------------------------------------
def squarefree_coprime(P, limit):
    return [d for d in range(1, limit + 1) if MU[d] != 0 and gcd(d, P) == 1]


def section_moebius():
    section("SECTION C4: Moebius and divisor-lattice synthesis (special values, rational compensators)")
    # (a) t-identity at t = 1/2 :  ln 2 = 1/2 + sum_{d>=2} (mu(d)/d) ln(1 - 2^-d)
    D = BITS
    tot = (Fraction(0), Fraction(0))
    for d in range(1, D + 1):
        if MU[d] == 0:
            continue
        tot = add_enc(tot, scale_enc(ell(d, 2, BITS + 20), qdiv(MU[d], d)))
    tail = Fraction(1, 2 ** (D - 3))
    tot = (tot[0] - tail, tot[1] + tail)
    check(overlap(tot, (Fraction(1, 2), Fraction(1, 2))), "sum_d (mu(d)/d) l_d = t at t = 1/2 (enclosure contains 1/2)")
    d2 = tot  # whole sum
    # explicit ln 2 form: ln 2 = 1/2 + sum_{d>=2} (mu(d)/d) ln(1-2^-d)
    rest = (Fraction(0), Fraction(0))
    for d in range(2, D + 1):
        if MU[d] == 0:
            continue
        rest = add_enc(rest, scale_enc(neg_enc(ell(d, 2, BITS + 20)), qdiv(MU[d], d)))
    rest = (rest[0] - tail, rest[1] + tail)
    val = add_enc((Fraction(1, 2), Fraction(1, 2)), rest)
    check(overlap(val, LN2), "ln 2 = 1/2 + sum_{d>=2} (mu(d)/d) ln(1-2^-d)")
    first_terms = []
    for d in (2, 3, 5, 6, 7, 10, 11):
        e_ = neg_enc(ell(d))
        first_terms.append((d, dec(qdiv(Fraction(MU[d], d) * (e_[0] + e_[1]), 2), 8)))
    say(f"first terms (d, mu(d)/d * ln(1-2^-d)): {first_terms}")
    # weights collapse: coefficient at exponent e of the remainder is 1/e for e >= 2
    # (verified formally by G-04..G-07; here the radix-b family)
    for b in (2, 3, 5, 7):
        tot = (Fraction(0), Fraction(0))
        Db = BITS // 2
        for d in range(1, Db + 1):
            if MU[d] == 0:
                continue
            tot = add_enc(tot, scale_enc(ell(d, b, BITS + 20), qdiv(MU[d], d)))
        tail_b = Fraction(1, 2 ** (BITS // 2 - 3))
        tot = (tot[0] - tail_b, tot[1] + tail_b)
        check(overlap(tot, (Fraction(1, b), Fraction(1, b))), f"sum_d (mu(d)/d) l_d^({b}) = 1/{b}")
    # d = 1, 2 terms equal atanh(1/b): exact multiplicative form (1/2) ln((b+1)/(b-1))
    for b in (3, 5, 7):
        lhs = Fraction(b, b - 1) ** 2 * Fraction(b * b - 1, b * b)  # exp(2*(l1 - l2/2)) = ((b/(b-1))^2) (1-b^-2)... check below
        # l_1 - l_2/2 = -ln(1-1/b) + (1/2) ln(1-1/b^2) = (1/2) ln((b+1)/(b-1)) after simplification
        val_exp = Fraction(b, b - 1) ** 2 * Fraction(b * b - 1, b * b)
        check(val_exp == Fraction(b + 1, b - 1), f"l_1 - l_2/2 = atanh(1/{b}) (exact exponentiated check)")
    # (b) radix-3 identity for ln 2:  ln 2 = 2/3 + 2 sum_{d>=3} (mu(d)/d) ln(1 - 3^-d)
    rest3 = (Fraction(0), Fraction(0))
    Db = BITS // 2
    for d in range(3, Db + 1):
        if MU[d] == 0:
            continue
        rest3 = add_enc(rest3, scale_enc(neg_enc(ell(d, 3, BITS + 20)), qdiv(MU[d], d)))
    tail3 = Fraction(1, 2 ** (BITS // 2 - 3))
    rest3 = (rest3[0] - tail3, rest3[1] + tail3)
    val3 = add_enc((Fraction(2, 3), Fraction(2, 3)), scale_enc(rest3, 2))
    check(overlap(val3, LN2), "ln 2 = 2/3 + 2 sum_{d>=3} (mu(d)/d) ln(1-3^-d)")
    # binary convergence rate of that remainder: first term is 3^-3 ~ 2^-4.75
    lo3, hi3 = neg_enc(ell(3, 3))
    say(f"radix-3 remainder first term (1/3) ln(26/27) = {dec(mid((Fraction(-1, 3) * lo3, Fraction(-1, 3) * hi3)), 8)} (d=3), total remainder/2 = {dec(mid(rest3), 10)}")
    # (c) localized logarithms as rough-Moebius sums:  X_S(2) = sum_{d S-rough} (mu(d)/d) l_d
    for S in ([2, 3], [2, 5], [2, 7], [2, 3, 5]):
        P = 1
        for p in S:
            P *= p
        Dd = BITS
        smooth = Fraction(0)
        for n in range(1, Dd + 1):
            m = n
            for p in S:
                while m % p == 0:
                    m //= p
            if m == 1:
                smooth += Fraction(1, n * 2 ** n)
        sm_enc = (smooth, smooth + Fraction(2, 2 ** Dd))
        rhs = (Fraction(0), Fraction(0))
        for d in squarefree_coprime(P, Dd):
            rhs = add_enc(rhs, scale_enc(ell(d, 2, BITS + 20), MU[d] * Fraction(1, d)))
        rhs = (rhs[0] - Fraction(1, 2 ** (Dd - 3)), rhs[1] + Fraction(1, 2 ** (Dd - 3)))
        check(overlap(sm_enc, rhs), f"X_S(2) = sum_(d S-rough) (mu(d)/d) l_d  for S={S}")
        C = (sm_enc[0] - LN2_HI, sm_enc[1] - LN2_LO)
        first_rough = min(p for p in sieve_primes(40) if p not in S)
        say(f"  S={S}: ln 2 - X_S = {dec(-mid(C), 10)}  (first rough prime {first_rough}: 2^-{first_rough}/{first_rough} = {dec(Fraction(1, first_rough * 2 ** first_rough), 10)})")
        check(C[1] < 0, f"X_S < ln 2 for S={S} (omitted terms are positive)")
    # (d) finite inclusion-exclusion compensators: ln 2 = R_S + sum_{d | P, d>1} (mu(d)/d) ln(1 - 2^-d) and prime-exponent vectors
    say("  S-rough inclusion-exclusion compensators (exact prime-exponent vectors of the logs involved):")
    for S in ([3], [2, 3], [3, 5], [2, 3, 5]):
        P = 1
        for p in S:
            P *= p
        rs = Fraction(0)
        for n in range(1, BITS + 1):
            if gcd(n, P) == 1:
                rs += Fraction(1, n * 2 ** n)
        rs_enc = (rs, rs + Fraction(2, 2 ** BITS))
        comp = (Fraction(0), Fraction(0))
        vec: dict[int, Fraction] = {}
        for d in divisors(P):
            if d == 1:
                continue
            comp = add_enc(comp, scale_enc(neg_enc(ell(d)), Fraction(MU[d], d)))
            f = factorint(2 ** d - 1)
            vec[2] = vec.get(2, 0) - Fraction(MU[d], d) * d
            for p_, e_ in f.items():
                vec[p_] = vec.get(p_, 0) + Fraction(MU[d], d) * e_
        tot = add_enc(rs_enc, comp)
        check(overlap(tot, LN2), f"ln 2 = R_S + compensator, S={S}")
        say(f"   S={S}: compensator = " + " + ".join(f"({vec[p]}) ln {p}" for p in sorted(vec) if vec[p] != 0))
    # (e) closed forms: R_S = sum_{gcd(n,P)=1} 2^-n / n = - sum_{d | P} (mu(d)/d) ln(2^d - 1)  (no ln 2 component)
    say("  closed forms of the finite S-rough parts (each is a rational combination of logs of integers, never of ln 2 alone):")
    for S in ([2], [3], [5], [7], [2, 3], [2, 5], [3, 5], [2, 7], [3, 7], [2, 3, 5]):
        P = 1
        for p_ in S:
            P *= p_
        rs = Fraction(0)
        for n in range(1, BITS + 1):
            if gcd(n, P) == 1:
                rs += Fraction(1, n * 2 ** n)
        rs_enc = (rs, rs + Fraction(2, 2 ** BITS))
        cf = (Fraction(0), Fraction(0))
        for d in divisors(P):
            cf = add_enc(cf, scale_enc(ln_rat_enc(2 ** d - 1, 1, 300), qdiv(-MU[d], d)))
        check(overlap(rs_enc, cf), f"R_S = -sum_(d|P) (mu(d)/d) ln(2^d - 1) for S = {S}")
    for S, closed in (([2], "(1/2) ln 3"), ([3], "(1/3) ln 7"), ([5], "(1/5) ln 31"), ([2, 3], "(1/6) ln 21")):
        say(f"   S={S}: R_S = {closed}")


# ----------------------------------------------------------------------------------------
# SECTION C2: products
# ----------------------------------------------------------------------------------------
def section_products():
    section("SECTION C2: product identities, cyclotomic form, exponent-weight collapse")
    # Euler/Mahler product at t = 1/2 and its cyclotomic-integer form (r prime)
    for r in (2, 3, 5, 7):
        ok = True
        prod = Fraction(1)
        for j in range(0, 6 if r == 2 else 4):
            fj = sum(Fraction(1, 2 ** (i * r ** j)) for i in range(r))
            phi = cyc_value_2(r ** (j + 1))
            ok = ok and fj == Fraction(phi, 2 ** ((r - 1) * r ** j))
            prod *= fj
            ok = ok and prod == 2 * (1 - Fraction(1, 2 ** (r ** (j + 1))))
        check(ok, f"f_j(1/2) = Phi_(r^(j+1))(2)/2^phi(r^(j+1)) and partial products 2(1-2^-r^(J+1)), r={r}")
    # primitive prime divisors of Phi_(r^(j+1))(2) are 1 mod r^(j+1)
    ok = True
    for r in (2, 3, 5, 7):
        for j in range(0, 6):
            k = r ** (j + 1)
            phi_k = k - k // r
            if phi_k > 60:
                break
            v = cyc_value_2(k)
            f = factorint(v)
            for p in f:
                if p != r:
                    ok = ok and (p - 1) % k == 0
    check(ok, "prime factors p != r of Phi_(r^m)(2) satisfy p = 1 mod r^m (r = 2,3,5,7; phi(r^m) <= 60)")
    # weight collapse for variable chains: coefficient of t^e is 1/e (this is G-15 restated with a numeric statement)
    E2 = 400
    for chain in ((2,), (3,), (2, 3), (5, 2, 2), (2, 4, 8), (6, 2)):
        out = [Fraction(0)] * (E2 + 1)
        R = 1
        j = 0
        while R <= E2:
            r = chain[j % len(chain)]
            for k in range(1, E2 // R + 1):
                out[k * R] += Fraction(1 - (r if k % r == 0 else 0), k)
            R *= r
            j += 1
        check(all(out[n] == Fraction(1, n) for n in range(1, E2 + 1)),
              f"exponent weights of the signed Mahler transform for chain {chain} equal 1/e (e<=400)")
    # absolute convergence majorant at t=1/2: sum_j [-ln(1-2^-R_j) - ln(1-2^-R_{j+1})] with R_j = r^j
    for r in (2, 3):
        tot = (Fraction(0), Fraction(0))
        for j in range(0, 12):
            tot = add_enc(tot, ell(r ** j, 2, 60))
        say(f"  majorant sum_j l_(r^j), r={r}, first 12 rows: {dec(tot[0], 8)} (finite; rows j>=12 contribute < 2^-{r**12})")
    # row structure of the signed Mahler transform: support counts through exponent N (OP-22 rows)
    for N in (64, 1024):
        cnt = [sum(1 for e_ in range(1, N + 1) if e_ % (2 ** j) == 0 and (e_ // 2 ** j) >= 1) for j in range(0, 11)]
        say(f"  N={N}: number of exponents e<=N in row j (e = k 2^j): {cnt}")
    # mixed-radix example: moving cutoff in radix 3 (analogue of OP-22): row j=0 term k=K+1 dominates the first omitted exponent
    # nonvanishing of the limit constants L_r for every residue class (parity of 2^r - 1 versus r 2^(r-1-i0))
    ok = True
    for r in range(2, 101):
        for i0 in range(r):
            num = sum(Fraction(1, 2 ** i) for i in range(r)) - Fraction(r, 2 ** i0)
            ok = ok and num != 0
    check(ok, "limit constants L_r(K mod r) are nonzero for every radix 2 <= r <= 100 and every residue class")
    for r in (2, 3, 5):
        for K in (3, 4, 5, 10, 11, 20, 29, 40):
            first = Fraction(1 - (r if (K + 1) % r == 0 else 0), (K + 1) * 2 ** (K + 1))
            tot = (Fraction(0), Fraction(0))
            for k in range(1, K + 1):
                coef = Fraction(1 - (r if k % r == 0 else 0), k)
                hk = Fraction(0)
                j = 0
                while k * r ** j <= BITS:
                    hk += Fraction(1, 2 ** (k * r ** j))
                    j += 1
                tot = add_enc(tot, scale_enc((hk, hk + Fraction(1, 2 ** (BITS - 2))), coef))
            err = (LN2_LO - tot[1], LN2_HI - tot[0])
            scaled = (err[0] * 2 ** (K + 1) * (K + 1), err[1] * 2 ** (K + 1) * (K + 1))
            lim = qdiv(sum(Fraction(1 - (r if (K + 1 + i) % r == 0 else 0), 2 ** i) for i in range(r)), 1 - Fraction(1, 2 ** r))
            dev = max(abs(scaled[0] - lim), abs(scaled[1] - lim))
            check(dev * (K + 1) <= 2, f"radix {r}, K={K}: |scaled error - limit constant| <= 2/(K+1)")
            say(f"  radix {r}, K={K}: 2^(K+1)(K+1)(ln 2 - A_K) = {dec(mid(scaled), 4)}, limit constant {dec(lim, 4)}, (K+1)*dev = {dec(dev * (K + 1), 3)}")


# ----------------------------------------------------------------------------------------
# SECTION C3b: dyadic-rational logarithm relations, rate window, depth
# ----------------------------------------------------------------------------------------
def smooth_odd(primes, limit):
    res = [1]
    for p in primes:
        new = []
        for v in res:
            w = v
            while w <= limit:
                new.append(w)
                w *= p
        res = new
    return sorted(set(res))


def exps_in(v, primes):
    out = []
    for p in primes:
        c = 0
        while v % p == 0:
            v //= p
            c += 1
        out.append(c)
    return out


def det2(a, b, c, d):
    return a * d - b * c


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def nullvec_cofactor(M):
    q = len(M)
    out = []
    for j in range(q + 1):
        sub = [[M[i][c] for c in range(q + 1) if c != j] for i in range(q)]
        d = det2(sub[0][0], sub[0][1], sub[1][0], sub[1][1]) if q == 2 else det3(sub)
        out.append(d * (-1) ** j)
    g = 0
    for x in out:
        g = gcd(g, abs(x))
    if g == 0:
        return None
    return [x // g for x in out]


def kappa_lo(k, c, den=16):
    """Largest n/den with |c/2^k| <= 2^(-n/den), i.e. a rational lower bound of kappa = log2(2^k/|c|)."""
    n = 0
    while abs(c) ** den * (1 << (n + 1)) <= (1 << (k * den)):
        n += 1
    return Fraction(n, den)


def log2_up(n, den=16):
    m = 0
    while n ** den > (1 << m):
        m += 1
    return Fraction(m, den)


def dyadic_identity_check(terms):
    """terms = [(k, c, a)]; verify prod (1 + c/2^k)^a = 2^m, return m."""
    prod = Fraction(1)
    for k, c, a in terms:
        prod *= (Fraction(2 ** k + c, 2 ** k)) ** a
    # prod must be a power of two
    num, den = prod.numerator, prod.denominator
    if den == 1 and num & (num - 1) == 0 and num > 0:
        return num.bit_length() - 1
    if num == 1 and den & (den - 1) == 0:
        return -(den.bit_length() - 1)
    return None


def prefix_stats(terms, N, kap):
    """Exact shifted prefix Y_N of an identity ln 2 = sum a_j ln(1 + c_j/2^k_j) with a common cutoff M."""
    M = max(1, int(N // 1 * 0 + (N * kap.denominator) // kap.numerator))
    # raise M until the tail bound is <= 1/2
    while True:
        tail = Fraction(0)
        for k, c, a in terms:
            x = abs(Fraction(c, 2 ** k))
            tail += qdiv(2 ** N * abs(a) * x ** (M + 1), (M + 1) * (1 - x))
        if tail <= Fraction(1, 2):
            break
        M += 1
    Y = Fraction(0)
    for k, c, a in terms:
        x = Fraction(c, 2 ** k)
        p = Fraction(1)
        for n in range(1, M + 1):
            p *= x
            Y += a * 2 ** N * (qdiv(p, n) if n % 2 == 1 else -qdiv(p, n))
    return Y, M


def search_dyadic(kap0, kmax, cap, primes_pool=(3, 5, 7, 11, 13)):
    res = []
    for q in (2, 3):
        for Q in combinations(primes_pool, q):
            cands = []
            for v in smooth_odd(Q, 1 << (kmax + 1)):
                if v == 1:
                    continue
                bl = v.bit_length()
                for k in (bl - 1, bl):
                    if k <= kap0 or k > kmax:
                        continue
                    c = v - (1 << k)
                    if c == 0:
                        continue
                    if abs(c) * (1 << kap0) <= (1 << k):
                        cands.append((Fraction(abs(c), 1 << k), k, c, v))
            cands.sort()
            cands = [x + (exps_in(x[3], Q),) for x in cands[:cap]]
            for sub in combinations(cands, q + 1):
                M = [[s[4][i] for s in sub] for i in range(q)]
                a = nullvec_cofactor(M)
                if a is None or 0 in a:
                    continue
                m = -sum(x * s[1] for x, s in zip(a, sub))
                if m != 1 and m != -1:
                    continue
                # normalize to ln 2 = sum a_j ln(1+x_j) (m = -sum a k must be 1)
                if m == -1:
                    a = [-x for x in a]
                h = max(abs(x) for x in a)
                res.append((h, [(s[1], s[2], x) for s, x in zip(sub, a)]))
    res.sort(key=lambda t: t[0])
    return res


def section_dyadic_rational():
    section("SECTION C3b: dyadic-rational logarithm relations ln 2 = sum a_j ln(1 + c_j/2^k_j) (class S)")
    # Named identities
    A = [(7, -3, -1), (8, -11, -9), (13, 383, 6)]
    B = [(7, -3, -10), (11, -23, -9), (14, 491, 12)]
    for name, ident in (("I3", A), ("I5", B)):
        m = dyadic_identity_check(ident)
        check(m == 1, f"{name}: prod (1 + c/2^k)^a = 2")
        enc = (Fraction(0), Fraction(0))
        for k, c, a in ident:
            enc = add_enc(enc, scale_enc(ln1p_enc(Fraction(c, 2 ** k), 400), a))
        check(overlap(enc, (LN2_LO, LN2_HI)) or overlap(enc, LN2), f"{name}: enclosure of sum a_j ln(1+x_j) contains ln 2")
        kl = [kappa_lo(k, c) for k, c, a in ident]
        beta = max(qdiv(log2_up(abs(c)), kappa_lo(k, c)) for k, c, a in ident)
        kmin = min(kl)
        say(f"  {name}: terms (k, c, a) = {ident}")
        say(f"      kappa_j >= {[str(x) for x in kl]}  kappa_min >= {kmin} = {dec(kmin, 3)};  odd-rate window [1/(2 kappa), 1/kappa] subset [{dec(qdiv(1, 2 * kmin), 4)}, {dec(qdiv(1, kmin), 4)}]")
        say(f"      2-adic depth ratio (max log2|c_j| / kappa_j) <= {dec(beta, 3)};  first-order sum s = sum a_j x_j = {sum(a * Fraction(c, 2 ** k) for k, c, a in ident)}")
        check(sum(a * Fraction(c, 2 ** k) for k, c, a in ident) != 0, f"{name}: first-order sum s nonzero")
        for N in (40, 80, 120):
            Y, M = prefix_stats(ident, N, kmin)
            dlo, dhi = LN2_LO * 2 ** N - Y, LN2_HI * 2 ** N - Y
            check(abs(dlo) <= 1 and abs(dhi) <= 1, f"{name}: |2^N ln2 - Y_N| <= 1 at N={N}")
            den = Y.denominator
            dep = (den & -den).bit_length() - 1
            q = odd_part(den)
            L = odd_part(lcm_upto(M))
            check(L % q == 0, f"{name}: odd denominator of Y_N divides lcm(1..M) at N={N}")
            rate = qdiv(q.bit_length() * LN2_LO, N)
            say(f"      N={N}: M={M}, bits(odd q_N)={q.bit_length()}, (log q_N)/N ~ {dec(rate, 3)}, 2-adic depth e_N={dep} bits, e_N/N={dec(qdiv(dep, N), 3)}")
    # baselines at the same N: Taylor and CC-01 odd denominators
    for N in (40, 80, 120):
        tay = sum(Fraction(2 ** (N - n), n) for n in range(1, N + 1))
        cc = Fraction(0)
        for j in range(1, N // 2 + 1):
            cc += Fraction(2 * 2 ** (N - 2 * j), j)
        for j in range(1, N // 3 + 1):
            cc += Fraction((-1) ** (j + 1) * 2 ** (N - 3 * j), j)
        say(f"  baseline N={N}: Taylor (log q)/N ~ {dec(qdiv(odd_part(tay.denominator).bit_length() * LN2_LO, N), 3)},"
            f" CC-01 (log q)/N ~ {dec(qdiv(odd_part(cc.denominator).bit_length() * LN2_LO, N), 3)}")
    # exhaustive search table
    say("")
    say("  Exhaustive search (S = pairs/triples of primes in {3,5,7,11,13}, k <= 28, 20 smallest |x| per prime set):")
    say("   kappa0  count  best height identity                                   kappa_min  depth<=")
    table = {}
    for kap0 in (3, 4, 5, 6):
        res = search_dyadic(kap0, 28, 20)
        check(len(res) > 0, f"search finds integer identities with every |x_j| <= 2^-{kap0}")
        if not res:
            continue
        h, ident = res[0]
        m = dyadic_identity_check(ident)
        check(m == 1, f"search identity at kappa0={kap0} verified exactly")
        kl = min(kappa_lo(k, c) for k, c, a in ident)
        beta = max(qdiv(log2_up(abs(c)), kappa_lo(k, c)) for k, c, a in ident)
        table[kap0] = (len(res), h, ident, kl, beta)
        say(f"   {kap0:>5}  {len(res):>5}  {h:>6}  {str(ident):52} {dec(kl, 3):>8}  {dec(beta, 2):>6}")
    # lower bound for the survival of top-band primes (exact finite check of the Fermat step on identity I3)
    ident = A
    s = sum(a * Fraction(c, 2 ** k) for k, c, a in ident)
    ok = True
    for p in sieve_primes(400):
        if p < 20:
            continue
        num = sum(a * pow(c, p, p) * pow(2, (-k * p) % (p - 1), p) for k, c, a in ident) % p
        sred = (s.numerator * pow(s.denominator, -1, p)) % p
        ok = ok and num == sred
    check(ok, "Fermat step: sum a_j c_j^p 2^(-k_j p) = s (mod p) for all primes 20 <= p < 400 (identity I3)")


# ----------------------------------------------------------------------------------------
# SECTION C3c: Gaussian dyadic points and branch-controlled arctangent relations
# ----------------------------------------------------------------------------------------
def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gconj(a):
    return (a[0], -a[1])


def gnorm(a):
    return a[0] * a[0] + a[1] * a[1]


def ginv(a):
    n = gnorm(a)
    return (qdiv(a[0], n), qdiv(-a[1], n))


def gpow(a, n):
    r = (Fraction(1), Fraction(0))
    base = (Fraction(a[0]), Fraction(a[1]))
    if n < 0:
        base = ginv(base)
        n = -n
    for _ in range(n):
        r = gmul(r, base)
    return r


def gauss_relation(rel):
    """rel = [(k, c, a)], z_j = 2^k + i c.  Exact Gaussian product prod z_j^a = R * i^t (or None)."""
    num = (Fraction(1), Fraction(0))
    den = (Fraction(1), Fraction(0))
    for k, c, a in rel:
        z = (Fraction(2 ** k), Fraction(c))
        if a >= 0:
            num = gmul(num, gpow(z, a))
        else:
            den = gmul(den, gpow(z, -a))
    Z = gmul(num, ginv(den))
    if Z[0] != 0 and Z[1] != 0:
        return None
    if Z[1] == 0:
        return (0, Z[0]) if Z[0] > 0 else (2, -Z[0])
    return (1, Z[1]) if Z[1] > 0 else (3, -Z[1])


def resolve_branch(rel, t):
    """Integer n with sum a_j arctan(c_j/2^k_j) = (t/2 + 2n) pi, decided by rational enclosures."""
    S = (Fraction(0), Fraction(0))
    for k, c, a in rel:
        S = add_enc(S, scale_enc(atan_enc(Fraction(c, 2 ** k), 300), a))
    bound = sum(abs(a) for k, c, a in rel)
    hits = []
    for n in range(-bound, bound + 1):
        target = scale_enc(PI, Fraction(t, 2) + 2 * n)
        if overlap(S, target):
            hits.append(n)
    return S, hits


def section_gaussian():
    section("SECTION C3c: complex logarithms of Gaussian dyadic points; exact branch control")
    rels = [
        [(1, 1, 2), (2, 3, 1)],                    # (2+i)^2 (4+3i) = 25 i
        [(1, 1, 2), (2, 1, -1), (4, 13, -1)],      # (2+i)^2 / ((4+i)(16+13i)) = 1/17
        [(2, 1, 1), (2, 3, 1), (4, 13, 1)],        # (4+i)(4+3i)(16+13i) = 425 i
    ]
    for rel in rels:
        res = gauss_relation(rel)
        check(res is not None, f"Gaussian relation {rel}: product is R*i^t exactly")
        t, R = res
        S, hits = resolve_branch(rel, t)
        check(len(hits) == 1, f"branch of {rel}: unique multiple of 2 pi (hits {hits})")
        n = hits[0]
        sum_ak = sum(a * k for k, c, a in rel)
        # real part: sum a_j (1/2) ln(1 + x_j^2) = ln(R / 2^(sum a k))
        re = (Fraction(0), Fraction(0))
        for k, c, a in rel:
            x2 = Fraction(c * c, 4 ** k)
            re = add_enc(re, scale_enc(ln1p_enc(x2, 300), qdiv(a, 2)))
        lnR = ln_rat_enc(R.numerator, R.denominator)
        rhs = add_enc(lnR, scale_enc(LN2, -sum_ak))
        check(overlap(re, rhs), f"real part of {rel} equals ln(R) - (sum a k) ln 2")
        Rr = R * Fraction(2) ** (-sum_ak)
        say(f"  relation {rel}: prod z^a = {R} * i^{t};  sum a arctan = ({Fraction(t, 2) + 2 * n}) pi ;  sum a Log(1+ix) = ln({Rr}) + i ({Fraction(t, 2) + 2 * n}) pi")
    # the principal-branch warning: a vanishing product phase does not imply a vanishing argument sum
    rel = [(1, 1, 4)]
    res = gauss_relation(rel)
    check(res is None, "(2+i)^4 = -7+24i is not on an axis: no relation")
    # (2+i)^8 = (-7+24i)^2 = -527 - 336 i: not on an axis either; use (2+i)^2(2-i)^2 = 25 as the exact conjugate pair
    pair = [(1, 1, 2), (1, -1, 2)]
    res = gauss_relation(pair)
    check(res is not None and res[0] == 0 and res[1] == 25, "(2+i)^2 (2-i)^2 = 25")
    S, hits = resolve_branch(pair, 0)
    check(hits == [0], "arctan(1/2)*2 + arctan(-1/2)*2 = 0 with branch n = 0")
    # Re Log(1 + i x) is branch free, and x^2 = c^2/4^k is again a dyadic rational: the real part adds no new arguments
    for (k, c) in ((1, 1), (2, 1), (3, 1), (3, 3), (4, 3)):
        check(Fraction(4 ** k + c * c, 4 ** k) == 1 + Fraction(c, 2 ** k) ** 2, f"|1 + i c/2^k|^2 = 1 + (c/2^k)^2, (k,c)=({k},{c})")


# ----------------------------------------------------------------------------------------
# SECTION C5/C6: templates, ordered tails, controlled-information decompositions
# ----------------------------------------------------------------------------------------
def cr01_test(p, ms, coeffs, S=None):
    """Return (normal?, list of failing u) for F = sum a_m T_m (b = 2, odd prime p), via the cyclotomic test of CR-01."""
    d = ord_mod(2, p)
    phi = cyclotomic_poly(d)
    deg = len(phi) - 1
    S = S if S is not None else max(ms)
    # residues of X^m mod Phi_d
    res = {}
    cur = [Fraction(0)] * deg
    cur[0] = Fraction(1)
    for m in range(0, max(ms) + 1):
        if m in ms:
            res[m] = cur[:]
        # multiply by X
        shifted = [Fraction(0)] + cur
        cur = poly_mod(shifted, phi) if len(shifted) > deg else shifted
        cur = (cur + [Fraction(0)] * deg)[:deg]
    fails = []
    for u in range(S, p * S):
        vec = [Fraction(0)] * deg
        for m, a in zip(ms, coeffs):
            j = 0
            while m * p ** (j + 1) <= u:
                j += 1
            w = qdiv(a, m * p ** j)
            for i in range(deg):
                vec[i] += w * res[m][i]
        if all(x == 0 for x in vec):
            fails.append(u)
    return (not fails), fails


def tail_constant(p, K):
    """c_K^(p) = 1 - 2^-(i0+1) / (1 - 2^-p), i0 = (-(K+1)) mod p."""
    i0 = (-(K + 1)) % p
    return 1 - qdiv(Fraction(1, 2 ** (i0 + 1)), 1 - Fraction(1, 2 ** p))


def section_templates():
    section("SECTION C5-C6: templates, ordered tails, decompositions ln 2 = y + z")
    # CR-06 reproduction: T_20 + T_28 + T_35 fails at u = 84
    normal, fails = cr01_test(3, [20, 28, 35], [1, 1, 1])
    check((not normal) and 84 in fails, "CR-06: T_20+T_28+T_35 is not binary normal, cell u = 84 fails")
    # CR-01 finite certificates: ordered partial sums F_K^(p) = sum_{m<=K, p not dividing m} T_m^(p)
    for p, Kmax in ((3, 60), (5, 40), (7, 30), (11, 24), (13, 20)):
        allnormal = True
        for K in range(1, Kmax + 1):
            ms = [m for m in range(1, K + 1) if m % p != 0]
            ok, _ = cr01_test(p, ms, [1] * len(ms))
            allnormal = allnormal and ok
        check(allnormal, f"CR-01 test passes for every ordered sum F_K^({p}), K = 1..{Kmax}")
    # generalized ordered-tail constants
    for p, Kmax, bound in ((3, 60, 1), (5, 50, 1), (7, 50, 1), (11, 40, 1)):
        ok = True
        worst = Fraction(0)
        for K in range(1, Kmax + 1):
            F = Fraction(0)
            for m in range(1, K + 1):
                if m % p == 0:
                    continue
                j = 0
                while m * p ** j <= BITS:
                    n_ = m * p ** j
                    F += Fraction(1, n_ * 2 ** n_)
                    j += 1
            Fe = (F, F + Fraction(1, 2 ** (BITS - 2)))
            z = (LN2_LO - Fe[1], LN2_HI - Fe[0])
            sc = (z[0] * (K + 1) * 2 ** K, z[1] * (K + 1) * 2 ** K)
            c = tail_constant(p, K)
            dev = max(abs(sc[0] - c), abs(sc[1] - c))
            worst = max(worst, dev * (K + 1))
            ok = ok and dev <= qdiv(bound, K + 1)
        check(ok, f"ordered-tail law |(K+1)2^K(ln 2 - F_K^({p})) - c_K^({p})| <= {bound}/(K+1), K<={Kmax}")
        say(f"  p={p}: worst (K+1)*deviation = {dec(worst, 4)}  constants c_K for K mod p: {[str(tail_constant(p, K)) for K in range(0, p)]}")
    # p = 3 table of the Lean theorem
    check([tail_constant(3, K) for K in range(3)] == [Fraction(6, 7), Fraction(5, 7), Fraction(3, 7)], "p=3 constants 6/7, 5/7, 3/7")
    # T_m = 2^-m/m + T_{pm}: exact exponent-weight identity (used in the ordered-tail proof)
    ok = True
    for p in (3, 5, 7):
        for m in range(1, 40):
            if m % p == 0:
                continue
            Tm = {}
            j = 0
            while m * p ** j <= 3000:
                Tm[m * p ** j] = Fraction(1, m * p ** j)
                j += 1
            Tpm = {}
            j = 0
            while m * p ** (j + 1) <= 3000:
                Tpm[m * p ** (j + 1)] = Fraction(1, m * p ** (j + 1))
                j += 1
            Tm_first = {m: Fraction(1, m)}
            merged = dict(Tpm)
            merged[m] = Tm_first[m]
            ok = ok and merged == Tm
    check(ok, "T_m = 2^-m/m + T_(pm) as exponent-weight identity (p = 3, 5, 7, m < 40)")
    # localized-row decomposition (valuation partition by S = {2, p}): formal identity and enclosure
    for p in (3, 5, 7):
        out = [Fraction(0)] * (E + 1)
        for r in range(1, E + 1):
            if r % 2 == 0 or r % p == 0:
                continue
            for a in range(0, 8):
                for b in range(0, 6):
                    s = 2 ** a * p ** b
                    if r * s <= E:
                        out[r * s] += Fraction(1, r * s)
        check(out[1:] == [Fraction(1, n) for n in range(1, E + 1)],
              f"ln 2 = sum_(r coprime to 2p) (1/r) X_(2^r,2,{p}): exponent weights equal 1/e")
    # first row of the localized decomposition vs ln 2, numbers
    for p in (3, 5, 7):
        X = Fraction(0)
        for a in range(0, 12):
            for b in range(0, 10):
                s = 2 ** a * p ** b
                if s <= BITS:
                    X += Fraction(1, s * 2 ** s)
        X_enc = (X, X + Fraction(2, 2 ** BITS))
        diff = (LN2_LO - X_enc[1], LN2_HI - X_enc[0])
        first_row = min(r for r in range(2, 40) if r % 2 and r % p)
        say(f"  S={{2,{p}}}: ln 2 - X_S = {dec(mid(diff), 10)}; first omitted exponent is the rough prime {first_row}, "
            f"its term 2^-{first_row}/{first_row} = {dec(Fraction(1, first_row * 2 ** first_row), 10)}")
        check(diff[0] > 0, f"ln 2 > X_(2,{p}) (omitted terms positive)")
    # exact decomposition 'smallness vs entropy' data: leading bits of z_K are those of the explicit rational c_K/((K+1) 2^K)
    K = 30
    p = 3
    F = Fraction(0)
    for m in range(1, K + 1):
        if m % p == 0:
            continue
        j = 0
        while m * p ** j <= BITS:
            n_ = m * p ** j
            F += Fraction(1, n_ * 2 ** n_)
            j += 1
    z = (LN2_LO - F - Fraction(1, 2 ** (BITS - 2)), LN2_HI - F)
    lead = qdiv(tail_constant(p, K), (K + 1) * 2 ** K)
    err = max(abs(z[0] - lead), abs(z[1] - lead))
    say(f"  CR-07 tail at K={K}: z_K = {dec(z[0] * 2 ** K, 8)} 2^-K; |z_K - c_K/((K+1)2^K)| * 2^K (K+1)^2 = {dec(err * 2 ** K * (K + 1) ** 2, 4)}")
    check(err * 2 ** K * (K + 1) ** 2 <= 2, "z_K equals its explicit leading rational up to 2/(K+1)^2 times 2^-K")
    # numerical smallness versus controlled information: number of leading binary digits of z_K fixed by c_K/((K+1)2^K)
    say("  agreement length between z_K = ln 2 - F_K (p = 3) and its explicit leading rational, in leading binary digits:")
    for K in (12, 20, 30, 40, 50):
        F = Fraction(0)
        for m in range(1, K + 1):
            if m % 3 == 0:
                continue
            j = 0
            while m * 3 ** j <= BITS:
                n_ = m * 3 ** j
                F += Fraction(1, n_ * 2 ** n_)
                j += 1
        zlo = LN2_LO - F - Fraction(1, 2 ** (BITS - 2))
        zhi = LN2_HI - F
        lead_ = qdiv(tail_constant(3, K), (K + 1) * 2 ** K)
        agree = 0
        for n_ in range(1, 400):
            fl = (zlo.numerator * 2 ** n_) // zlo.denominator
            fh = (zhi.numerator * 2 ** n_) // zhi.denominator
            fr = (lead_.numerator * 2 ** n_) // lead_.denominator
            if fl == fh == fr:
                agree = n_
        lg = (K + 1).bit_length() - 1
        say(f"   K={K}: first {agree} binary digits agree (K + 2*floor(log2(K+1)) = {K + 2 * lg})")
        check(agree >= K + lg, f"K={K}: at least K + floor(log2(K+1)) leading digits of z_K are those of the explicit rational")
        check(agree <= K + 4 * lg + 8, f"K={K}: the agreement stops within K + 4 log2 K + 8 digits (only O(log K) digits beyond 2^-K are controlled)")


# ----------------------------------------------------------------------------------------
def main():
    problems = audit_source()
    if problems:
        for p_ in problems:
            print("AUDIT FAIL:", p_)
        sys.exit(1)
    say("source audit: no float literal, no float()/round()/math.* use, true division only inside qdiv")
    say(f"ln 2 enclosure width < 2^-{BITS - 2}: [{dec(LN2_LO, 30)}, {dec(LN2_HI, 30)}]")
    check(LN2_HI - LN2_LO < Fraction(1, 2 ** (BITS - 2)), "ln 2 enclosure is tight")
    check(PI[0] < PI[1] and dec(PI[0], 20).startswith("3.14159265358979323846"), "pi enclosure")
    section_grammar()
    section_history()
    section_rank2()
    section_moebius()
    section_products()
    section_dyadic_rational()
    section_gaussian()
    section_templates()
    section("SUMMARY")
    for k_, v_ in SECTION_COUNTS.items():
        say(f"{k_:100.100} {v_:5d} checks")
    say(f"total checks: {COUNT[0]}")
    if FAILS:
        say(f"FAILED: {len(FAILS)}")
        for f in FAILS:
            say("  - " + f)
        sys.exit(1)
    say("all checks passed")
    sys.exit(0)


if __name__ == "__main__":
    main()
