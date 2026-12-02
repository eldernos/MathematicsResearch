#!/usr/bin/env python3
"""Phase 39 Wave I, Tracks E and F (W1-EF-Sonnet): frontier-changing transformations, protected primes,
non-nested heads and alternative radices for ln 2.

Companion to notes/phase39/w1-frontier-escape-sonnet.md.  Standard library only.

All proof-relevant quantities are exact integers or Fractions.  The script audits its own source with
`ast`: no float literal, no float()/round()/complex() call, no math.* other than `from math import gcd`,
true division only inside the single helper `qdiv`.  Decimal strings are produced from integer
arithmetic (`dec`).  Real constants are carried as rational enclosures.

Evidence labels used in the output:
  [EXACT]  exact integer / Fraction identity or test
  [LEMMA]  exact finite verification of a lemma statement on the stated range (the lemma itself is proved in the note)
  [ENC]    rational enclosure check
  [SEARCH] exhaustive finite search with the stated bounds
  [TABLE]  exact measurement of a finite object (a finite measurement, not an asymptotic claim)
Nothing here is a statement about the digits of ln 2.  Cross-provider AI review is not independent human peer review.

Run:  python3 -B scripts/phase39_frontier_escape_sonnet.py     (exit status 0 iff every check passes)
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
        print("  FAIL:", label)
    return bool(cond)


def say(*args):
    print(*args)


def section(name):
    CURRENT[0] = name
    say("")
    say("=" * 100)
    say(name)
    say("=" * 100)


def qdiv(a, b):
    """The only true division in this file (operands are wrapped in Fraction)."""
    return Fraction(a) / Fraction(b)


def dec(q, digits=4):
    """Decimal string of a Fraction truncated toward zero (display only)."""
    q = Fraction(q)
    sign = "-" if q < 0 else ""
    q = abs(q)
    n = (q.numerator * 10 ** digits) // q.denominator
    s = str(n).rjust(digits + 1, "0")
    return sign + s[:-digits] + "." + s[-digits:]


def audit_source():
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
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            problems.append(f"float/complex literal at line {node.lineno}")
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
                and isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub)):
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
# elementary number theory (exact)
# ----------------------------------------------------------------------------------------
def lcm(a, b):
    return a // gcd(a, b) * b


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(n + 1) if s[i]]


def vp(n, p):
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def prime_set(n):
    n = abs(n)
    out = set()
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.add(d)
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.add(n)
    return out


def mobius(n):
    r = 1
    for p in prime_set(n):
        if n % (p * p) == 0:
            return 0
        r = -r
    return r


def order_mod(b, p):
    t, x = 1, b % p
    while x != 1:
        x = x * b % p
        t += 1
    return t


# ----------------------------------------------------------------------------------------
# precision / enclosure helpers
# ----------------------------------------------------------------------------------------
def ln2_enclosure(T):
    s = Fraction(0)
    for k in range(1, T + 1):
        s += Fraction(1, k << k)
    return s, s + Fraction(1, (T + 1) << T)


LN2_LO, LN2_HI = ln2_enclosure(1700)
LN2_MID = Fraction(LN2_LO + LN2_HI, 2)


def leq_pow2(err, b):
    n, d = err.numerator, err.denominator
    return (n << b) <= d if b >= 0 else n <= (d << (-b))


def prec_bits(err):
    """max b with err <= 2^-b."""
    b = err.denominator.bit_length() - err.numerator.bit_length() - 2
    while not leq_pow2(err, b):
        b -= 1
    while leq_pow2(err, b + 1):
        b += 1
    return b


def prec_digits(err, base):
    """max P with err <= base^-P."""
    P = max(0, prec_bits(err) // max(1, base.bit_length() - 1))
    while err.numerator * base ** P > err.denominator:
        P -= 1
    while err.numerator * base ** (P + 1) <= err.denominator:
        P += 1
    return P


def kappa_bounds(xi, b, grid=256):
    """rational bounds lo <= log_b(1/xi) <= lo + 1/grid  (exact integer comparisons)."""
    xi = Fraction(xi)
    nn, dd = xi.numerator ** grid, xi.denominator ** grid
    t = 0
    bp = b
    while bp * nn <= dd:
        t += 1
        bp *= b
    return Fraction(t, grid), Fraction(t + 1, grid)


# ----------------------------------------------------------------------------------------
# log-identity machinery: ident = list of (a_j, x_j), claim  sum a_j ln(1+x_j) = ln 2
# ----------------------------------------------------------------------------------------
def Fr(a, b=1):
    return Fraction(a, b)


def log1p_prefix(x, M):
    """sum_{m<=M} (-1)^(m+1) x^m / m  (exact)."""
    s = Fraction(0)
    xp = Fraction(1)
    for m in range(1, M + 1):
        xp = xp * x
        s += Fraction(xp, m) if m % 2 == 1 else -Fraction(xp, m)
    return s


def ident_prefix(ident, Ms):
    return sum((a * log1p_prefix(x, M) for (a, x), M in zip(ident, Ms)), Fraction(0))


def _factor(n):
    """trial-division factorisation of a positive integer: {prime: exponent}."""
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def verify_product(ident):
    """exact: prod (1+x_j)^(a_j) = 2 for positive bases 1+x_j > 0, via unique factorisation:
    for every prime p, sum_j a_j v_p(1+x_j) = [p = 2] (rational exponents allowed, no huge powers)."""
    tot = {}
    for a, x in ident:
        y = 1 + x
        assert y > 0
        for p, e in _factor(y.numerator).items():
            tot[p] = tot.get(p, Fraction(0)) + a * e
        for p, e in _factor(y.denominator).items():
            tot[p] = tot.get(p, Fraction(0)) - a * e
    return all(tot.get(p, Fraction(0)) == (1 if p == 2 else 0) for p in set(tot) | {2})


def ell(x, k):
    """ell_k(x) = sum_{i<=k} (-1)^(i+1) x^i / i."""
    return log1p_prefix(x, k)


def T_list(ident, kmax):
    """T_k = sum_j a_j ell_k(x_j), k = 0..kmax (exact), plus power sums s_i."""
    xp = [Fraction(1) for _ in ident]
    T = [Fraction(0)]
    s_list = [Fraction(0)]
    for i in range(1, kmax + 1):
        s = Fraction(0)
        for jdx, (a, x) in enumerate(ident):
            xp[jdx] = xp[jdx] * x
            s += a * xp[jdx]
        s_list.append(s)
        T.append(T[-1] + (Fraction(s, i) if i % 2 == 1 else -Fraction(s, i)))
    return T, s_list


def tail_k0(ident, lnlow=Fraction(693, 1000), kcap=100000):
    """least K>=1 with  sum_j |a_j| xi_j^(K+1)/((K+1)(1-xi_j)) < 0.693 < ln 2 (so T_k > 0 for k >= K)."""
    K = 1
    while K < kcap:
        tot = sum((Fraction(abs(a) * abs(x) ** (K + 1), (K + 1) * (1 - abs(x))) for a, x in ident), Fraction(0))
        if tot < lnlow:
            return K
        K += 1
    raise RuntimeError("k0 not found")


def rate_multicut(ident, lams):
    """Exact rho = Lebesgue measure of {t>0 : R(t) != 0}, R(t)=sum_j a_j ell_{floor(lam_j/t)}(x_j).
    (units: ln q / N as N -> infinity when the j-th log is truncated at index floor(lam_j N); the
    proof is Theorem E-1 of the note.)  Returns (rho, t_star, zero_intervals)."""
    K = tail_k0(ident)
    tstar = min(Fraction(lam, K) for lam in lams)
    tmax = max(lams)
    pts = {tstar, tmax}
    for lam in lams:
        i = 1
        while Fraction(lam, i) > tstar:
            pts.add(Fraction(lam, i))
            i += 1
    pts = sorted(pts)
    cache = {}
    meas = Fraction(0)
    zeros = []
    for lo, hi in zip(pts, pts[1:]):
        mid = Fraction(lo + hi, 2)
        R = Fraction(0)
        for (a, x), lam in zip(ident, lams):
            k = int(lam // mid)
            key = (x, k)
            if key not in cache:
                cache[key] = ell(x, k)
            R += a * cache[key]
        if R != 0:
            meas += hi - lo
        else:
            zeros.append((lo, hi))
    return meas + tstar, tstar, zeros


def common_lams(ident, b):
    xi = max(abs(x) for _, x in ident)
    klo, _ = kappa_bounds(xi, b)
    return [Fraction(1, klo)] * len(ident)


def binexp_lams(ident, b):
    out = []
    for _, x in ident:
        klo, _ = kappa_bounds(abs(x), b)
        out.append(Fraction(1, klo))
    return out


def exceptional_primes(ident, b):
    E = set(prime_set(b))
    for a, x in ident:
        E |= prime_set(a.denominator)
        E |= prime_set(x.denominator)
    return E


def band_lemma_check(ident, M, b, label, Tcache=None):
    """[LEMMA] for common cutoff M: every odd prime p not in E with p^2 > M and p <= M satisfies
    v_p(den S_M) = 1 iff p does not divide numerator(T_{floor(M/p)}); v_p(den S_M)=0 otherwise;
    primes M < p <= M+80 never divide the denominator."""
    E = exceptional_primes(ident, b)
    S = ident_prefix(ident, [M] * len(ident))
    kneed = 1
    while (kneed + 1) * (kneed + 1) < M + 2:
        kneed += 1
    T, _ = T_list(ident, M // 3 + 2) if Tcache is None else Tcache
    d = S.denominator
    npole = ncancel = naccident = 0
    ok = True
    for p in primes_upto(M + 80):
        if p == 2 or p in E:
            continue
        if p > M:
            ok &= (d % p != 0)
            continue
        if p * p <= M:
            continue
        k = M // p
        Tk = T[k]
        pole = (Tk.numerator % p != 0)
        actual = vp(d, p)
        if pole:
            ok &= (actual == 1)
            npole += 1
        else:
            ok &= (actual == 0)
            if Tk == 0:
                ncancel += 1
            else:
                naccident += 1
    check(ok, f"band lemma {label} M={M}")
    return npole, ncancel, naccident


# ----------------------------------------------------------------------------------------
# frontier measurement (exact finite measurement)
# ----------------------------------------------------------------------------------------
def frontier(S, b=2):
    d = S.denominator
    rp = 1
    for p in prime_set(b):
        while d % p == 0:
            d //= p
            rp *= p
    t = 0
    while b ** t % rp != 0:
        t += 1
    err = max(abs(LN2_HI - S), abs(S - LN2_LO))
    P = prec_digits(err, b)
    return {"P": P, "e": t, "qbits": d.bit_length(), "Abits": abs(S.numerator).bit_length(), "q": d}


def row(label, S, b=2):
    f = frontier(S, b)
    P = f["P"]
    qn = Fraction(f["qbits"]) * LN2_MID  # ln q (nats), up to one bit
    say(f"  {label:<34} P={P:>5}  e-P={f['e'] - P:>6}  ln q/P={dec(qdiv(qn, P), 3)}  "
        f"bits(A)/P={dec(qdiv(f['Abits'], P), 2)}")
    return f


# ----------------------------------------------------------------------------------------
# S-unit identity search (exact)
# ----------------------------------------------------------------------------------------
def smooth_numbers(primes, limit):
    out = [1]
    for p in primes:
        new = []
        for v in out:
            w = v
            while w <= limit:
                new.append(w)
                w *= p
        out = new
    return sorted(set(out))


def solve_linear(A, rhs):
    n = len(A)
    M = [list(map(Fraction, row_)) + [Fraction(r)] for row_, r in zip(A, rhs)]
    for c in range(n):
        piv = None
        for r in range(c, n):
            if M[r][c] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        M[c] = [Fraction(v, pv) for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]


def candidates(b, primes, kmax, xmax):
    """distinct x = u/b^k - 1 with u primes-smooth, 0 < |x| <= xmax; returns list of (x, valuation vector of 1+x)."""
    seen = {}
    lim = int(b ** kmax * (1 + xmax)) + 1
    for u in smooth_numbers(primes, lim):
        for k in range(1, kmax + 1):
            y = Fraction(u, b ** k)
            x = y - 1
            if x != 0 and abs(x) <= xmax and x not in seen:
                vec = tuple(vp(u, p) - k * vp(b, p) for p in primes)
                seen[x] = vec
    return sorted(seen.items(), key=lambda t: (abs(t[0]), t[0]))


def search_identities(b, primes, kmax, xmax, K, limit_cands=None, topn=3):
    """ln 2 = sum a_j ln(1+x_j) with prescribed vanishing of s_1..s_K; n = len(primes)+K nodes."""
    cands = candidates(b, primes, kmax, xmax)
    if limit_cands:
        cands = cands[:limit_cands]
    n = len(primes) + K
    results = []
    for sub in combinations(cands, n):
        A = [[Fraction(vec[i]) for (_, vec) in sub] for i in range(len(primes))]
        rhs = [Fraction(1 if p == 2 else 0) for p in primes]
        for i in range(1, K + 1):
            A.append([x ** i for (x, _) in sub])
            rhs.append(Fraction(0))
        sol = solve_linear(A, rhs)
        if sol is None or any(s == 0 for s in sol):
            continue
        D = 1
        for s in sol:
            D = lcm(D, s.denominator)
        height = max(abs(s * D) for s in sol)
        results.append((height, D, [x for (x, _) in sub], sol))
    results.sort(key=lambda t: (t[0], t[1]))
    return results[:topn], len(results)


def ident_from(result):
    _, _, xs, sol = result
    return [(a, x) for a, x in zip(sol, xs)]


# ----------------------------------------------------------------------------------------
# cyclotomic machinery for the CR-01 test (exact, integer)
# ----------------------------------------------------------------------------------------
def poly_divexact(num, den):
    num = list(num)
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1] // den[-1]
        q[i] = c
        for j, dj in enumerate(den):
            num[i + j] -= c * dj
    assert all(v == 0 for v in num)
    return q


def cyclo(n):
    num = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            num = poly_divexact(num, cyclo(d))
    return num


def x_residues(d, mmax):
    """integer vectors of X^m mod Phi_d(X), m = 0..mmax."""
    phi = cyclo(d)
    deg = len(phi) - 1
    vec = [1] + [0] * (deg - 1)
    out = [tuple(vec)]
    for _ in range(mmax):
        sh = [0] + vec
        top = sh[deg]
        vec = [sh[i] - top * phi[i] for i in range(deg)]
        out.append(tuple(vec))
    return out


def cr01_resonant_cells(coeffs, p, d, resid):
    """coeffs: dict m -> Fraction a_m (nonzero).  Returns the cells u in the jump set of [S,pS) at which
    Phi_d divides P_u (resonance).  Integer arithmetic: values are scaled by base * p^Jmax."""
    S = max(coeffs)
    U = {S}
    Jmax = 0
    for m in coeffs:
        v = m
        j = 0
        while v < p * S:
            if v > S:
                U.add(v)
            v *= p
            j += 1
        Jmax = max(Jmax, j)
    base = 1
    for m, a in coeffs.items():
        base = lcm(base, m * a.denominator)
    scal = {m: a.numerator * (base // (a.denominator * m)) for m, a in coeffs.items()}
    deg = len(resid[0])
    res = []
    for u in sorted(U):
        vec = [0] * deg
        for m, sc in scal.items():
            j = 0
            while m * p ** (j + 1) <= u:
                j += 1
            c = sc * p ** (Jmax - j)
            r = resid[m]
            for i in range(deg):
                vec[i] += c * r[i]
        if not any(vec):
            res.append(u)
    return res


def vq_frac(x, q):
    x = Fraction(x)
    return vp(x.numerator, q) - vp(x.denominator, q)


def prime_witness(coeffs, p, plist):
    """prime q != p such that v_q(a_m/m) has a unique minimum over the index set; returns (q, m0) or None."""
    ms = sorted(coeffs)
    if len(ms) == 1:
        return (2 if p != 2 else 3, ms[0])
    for q in plist:
        if q == p:
            continue
        vals = [(vq_frac(Fraction(coeffs[m], m), q), m) for m in ms]
        mn = min(v for v, _ in vals)
        cnt = [m for v, m in vals if v == mn]
        if len(cnt) == 1:
            return (q, cnt[0])
    return None


def block_witness_fast(K, Kp, plist_small, avoid=3):
    """Fast witness search for the unit-coefficient block I={m in (K,Kp]: avoid does not divide m}:
    a prime q != avoid and m0 in I with v_q(m0) > v_q(m) for every other m in I (equivalently a unique minimum
    of v_q(1/m)).  Returns q or None."""
    I = [m for m in range(K + 1, Kp + 1) if m % avoid]
    if len(I) == 1:
        return 2
    for q in plist_small:
        if q == avoid:
            continue
        if q > Kp:
            break
        first = ((K + q) // q) * q
        mult = [m for m in range(first, Kp + 1, q) if m % avoid]
        if not mult:
            continue
        vs = [vp(m, q) for m in mult]
        mx = max(vs)
        if vs.count(mx) == 1:
            return q
    return None


# ========================================================================================
# main
# ========================================================================================
def main():
    section("A. AST audit and constants")
    probs = audit_source()
    check(not probs, f"AST zero-float audit: {probs}")
    say("  AST zero-float audit:", "clean" if not probs else probs)
    check(LN2_LO < LN2_HI and LN2_HI - LN2_LO < Fraction(1, 2 ** 1600), "ln 2 enclosure width")
    check(Fraction(693, 1000) < LN2_LO < LN2_HI < Fraction(7, 10), "0.693 < ln 2 < 0.7")
    say("  ln 2 enclosure ok; width < 2^-1600")

    # ---------------------------------------------------------------- identities
    TAYLOR = [(Fr(-1), Fr(-1, 2))]
    CC01 = [(Fr(-2), Fr(-1, 4)), (Fr(1), Fr(1, 8))]
    I3 = [(Fr(-1), Fr(-3, 128)), (Fr(-9), Fr(-11, 256)), (Fr(6), Fr(383, 8192))]
    I5 = [(Fr(-10), Fr(-3, 128)), (Fr(-9), Fr(-23, 2048)), (Fr(12), Fr(491, 16384))]
    ATANH3 = [(Fr(1), Fr(1, 3)), (Fr(-1), Fr(-1, 3))]
    ATANH35 = [(Fr(1, 2), Fr(3, 5)), (Fr(-1, 2), Fr(-3, 5))]
    MACHIN = [(Fr(9), Fr(1, 26)), (Fr(-9), Fr(-1, 26)), (Fr(-1), Fr(1, 4801)), (Fr(1), Fr(-1, 4801)),
              (Fr(4), Fr(1, 8749)), (Fr(-4), Fr(-1, 8749))]

    section("B. Exact product identities used as representations")
    named = [("Taylor", TAYLOR), ("CC-01", CC01), ("I3", I3), ("I5", I5), ("atanh(1/3)", ATANH3),
             ("atanh(3/5)", ATANH35), ("Machin 26/4801/8749", MACHIN)]
    for nm, idt in named:
        check(verify_product(idt), f"product identity {nm}")
        say(f"  [EXACT] prod (1+x_j)^a_j = 2 :  {nm}")

    # ---------------------------------------------------------------- E-3 search (needed by later sections)
    section("C. S-unit search: moment-cancelling identities (radix 2, S={3}, K=1,2,3)")
    KID = {}
    for K in (1, 2, 3):
        best, total = search_identities(2, [2, 3], 44, Fr(1, 4), K, topn=1)
        check(total > 0 and len(best) == 1, f"K={K} identity found")
        h, D, xs, sol = best[0]
        idt = ident_from(best[0])
        check(verify_product(idt), f"K={K} exact product identity")
        T, sl = T_list(idt, K + 3)
        check(all(sl[i] == 0 for i in range(1, K + 1)), f"K={K} s_1..s_K vanish")
        check(sl[K + 1] != 0, f"K={K} s_{K + 1} nonzero")
        KID[K] = idt
        say(f"  [SEARCH] K={K}: {total} identities among C(cands,{len(xs)}) subsets; lowest height H={h} (denominator D={D})")
        say("           nodes x_j = " + ", ".join(str(x) for x in xs))
        say("           a_j     = " + ", ".join(str(a) for a in sol))
    say("  K=1 identity (integers): ln 2 = -22 ln(3/4) - 19 ln(9/8) + 20 ln(27/32)")
    check(sorted(KID[1], key=lambda t: t[1]) == [(Fr(-22), Fr(-1, 4)), (Fr(20), Fr(-5, 32)), (Fr(-19), Fr(1, 8))], "K=1 identity data")

    # ---------------------------------------------------------------- E-1
    section("D. Theorem E-1: band-residue lemma and exact odd-denominator rate")
    say("  band-residue lemma verified for every prime sqrt(M) < p <= M, and for M < p <= M+80  [LEMMA]")
    lemma_ids = [("Taylor", TAYLOR, 2), ("CC-01", CC01, 2), ("I3", I3, 2), ("I5", I5, 2),
                 ("K1", KID[1], 2), ("K2", KID[2], 2), ("K3", KID[3], 2),
                 ("atanh(1/3) radix 2 (p!=3)", ATANH3, 2), ("atanh(1/3) radix 3", ATANH3, 3),
                 ("atanh(3/5) radix 5", ATANH35, 5), ("Machin radix 2 (p not in {2,13,4801,8749})", MACHIN, 2)]
    for nm, idt, b in lemma_ids:
        Tc = T_list(idt, 130)
        tot = [0, 0, 0]
        for M in (97, 160, 233, 400):
            if nm.startswith("K3") and M > 233:
                continue
            r = band_lemma_check(idt, M, b, nm, Tcache=Tc)
            tot = [x + y for x, y in zip(tot, r)]
        say(f"  {nm:<46} poles={tot[0]:>4}  fully cancelled={tot[1]:>4}  accidental(p | num T_k)={tot[2]:>3}")
    # k-bands that vanish identically
    say("  exact vanishing set Z = {k : T_k = 0} (k <= 40):")
    for nm, idt, b in lemma_ids[:5]:
        T, _ = T_list(idt, 40)
        Z = [k for k in range(1, 41) if T[k] == 0]
        say(f"    {nm:<30} Z = {Z}")
    T1, _ = T_list(KID[1], 40)
    T2, _ = T_list(KID[2], 40)
    T3, _ = T_list(KID[3], 40)
    check([k for k in range(1, 41) if T1[k] == 0] == [1], "Z(K1)={1}")
    check([k for k in range(1, 41) if T2[k] == 0] == [1, 2], "Z(K2)={1,2}")
    check([k for k in range(1, 41) if T3[k] == 0] == [1, 2, 3], "Z(K3)={1,2,3}")

    section("E. Exact rates rho = |{t>0: R(t) != 0}| (common-index and binary-exponent schedules)")
    rates = {}
    say("  columns: schedule, rho (= lim ln q / N), kappa=log_b(1/xi) bounds, rho per unit of precision")
    for nm, idt, b, kind in [("Taylor", TAYLOR, 2, "common"), ("CC-01", CC01, 2, "binexp"),
                             ("CC-01 as common-index", CC01, 2, "common"),
                             ("I3 common", I3, 2, "common"), ("I3 per-log (binexp)", I3, 2, "binexp"),
                             ("I5 common", I5, 2, "common"), ("K1 common", KID[1], 2, "common"),
                             ("K2 common", KID[2], 2, "common"), ("K3 common", KID[3], 2, "common"),
                             ("atanh(1/3) radix 3", ATANH3, 3, "common"),
                             ("atanh(3/5) radix 5", ATANH35, 5, "common")]:
        lams = common_lams(idt, b) if kind == "common" else binexp_lams(idt, b)
        rho, tstar, zeros = rate_multicut(idt, lams)
        # precision per unit N : min_j kappa_j * lam_j  (lower bound uses kappa lower bounds)
        pr_lo = min(kappa_bounds(abs(x), b)[0] * lam for (_, x), lam in zip(idt, lams))
        pr_hi = min(kappa_bounds(abs(x), b)[1] * lam for (_, x), lam in zip(idt, lams))
        check(pr_lo >= 1, f"schedule {nm} reaches precision >= N")
        lo = qdiv(rho, pr_hi)
        hi = qdiv(rho, pr_lo)
        rates[nm] = (rho, lo, hi, zeros)
        say(f"  {nm:<26} rho={dec(rho, 5)}  t*={dec(tstar, 4)}  nats per b-ary digit of precision in [{dec(lo, 4)}, {dec(hi, 4)}]"
            f"  zero-intervals={len(zeros)}")
    check(rates["Taylor"][0] == 1, "Taylor rho = 1")
    check(rates["CC-01"][0] == Fr(1, 2), "CC-01 rho = 1/2 (binary-exponent schedule)")
    check(rates["atanh(1/3) radix 3"][0] == 1, "atanh(1/3) radix 3: rho = 1")
    # exact rational values for the new identities
    for nm in ("I3 common", "I5 common", "K1 common", "K2 common", "K3 common"):
        say(f"    exact rho({nm}) = {rates[nm][0]}")

    # ---------------------------------------------------------------- E-2
    section("F. Theorem E-2: rate-height law, Vandermonde block bound, depth/height costs of cancelling K bands")
    for nm, idt in (("I3", I3), ("I5", I5), ("K1", KID[1]), ("K2", KID[2]), ("K3", KID[3]), ("CC-01", CC01)):
        n = len(idt)
        H = sum((abs(a) for a, _ in idt), Fraction(0))
        xi = max(abs(x) for _, x in idt)
        k0 = tail_k0(idt)
        T, sl = T_list(idt, k0 + n + 3)
        zeros = [k for k in range(1, k0 + n + 3) if T[k] == 0]
        # (i) T_k != 0 for all k >= k0
        check(all(T[k] > 0 for k in range(k0, k0 + n + 3)), f"{nm}: T_k>0 for k>=k0")
        check(all(k < k0 for k in zeros), f"{nm}: zeros below k0")
        # (ii) among any n+1 consecutive k at least one T_k != 0  (Vandermonde)
        run = 0
        maxrun = 0
        for k in range(1, k0 + n + 3):
            run = run + 1 if T[k] == 0 else 0
            maxrun = max(maxrun, run)
        check(maxrun <= n, f"{nm}: at most n consecutive vanishing bands (n={n})")
        # (iii) lower bound rho >= lam/(n+1)^2
        lams = common_lams(idt, 2)
        rho, _, _ = rate_multicut(idt, lams)
        check(rho >= lams[0] * Fraction(1, (n + 1) ** 2), f"{nm}: rho >= lam/(n+1)^2")
        # (iv) height bound for K consecutive vanishing bands
        Kc = 0
        while Kc + 1 in zeros and Kc + 1 < len(T):
            Kc += 1
        if Kc >= 1:
            rhs = Fraction((Kc + 1) * Fraction(693, 1000) * (1 - xi), xi ** (Kc + 1))
            check(H >= rhs, f"{nm}: height bound H >= (K+1) ln2 (1-xi) xi^-(K+1)")
            kmax = max(x.denominator.bit_length() - 1 for _, x in idt)
            klo, _ = kappa_bounds(xi, 2)
            # k_max >= log2(K+1) - 1 + kappa  <=>  2 * xi * 2^kmax >= K+1
            check(2 * xi * 2 ** kmax >= Kc + 1, f"{nm}: node-count depth bound 2 xi 2^kmax >= K+1")
        say(f"  {nm:<6} n={n}  H={dec(H, 1):>14}  xi={xi}  k0={k0}  K(consecutive zeros from 1)={Kc}  "
            f"rho={dec(rho, 5)}  lam/(n+1)^2={dec(lams[0] * Fraction(1, (n + 1) ** 2), 5)}")
    # Fixed identity never reaches a finite prime set: rho > 0 for every n-term identity (quantified above).

    # ---------------------------------------------------------------- frontier table
    section("G. Actual scaled rational frontiers (finite measurements), Taylor vs alternatives")
    say("  P = guaranteed precision digits (ln2 within b^-P);  e-P = radix depth beyond precision;  ln q = natural log of the")
    say("  b-coprime part of the denominator;  bits(A) = bit length of the reduced numerator.  radix 2 unless stated.")
    say("  [TABLE] all rows are exact finite measurements at the stated cutoff; see note for the asymptotics.")
    tab = {}
    for N in (128, 256):
        say(f"  --- target precision N = {N} ---")
        lamsT = [Fr(1)]
        tab[("Taylor", N)] = row("Taylor (class R baseline)", ident_prefix(TAYLOR, [N]))
        # class R rewrites have the same chronological prefix
        lams = binexp_lams(CC01, 2)
        Ms = [int(lam * N) for lam in lams]
        tab[("CC-01", N)] = row("CC-01 (binary-exponent cutoff)", ident_prefix(CC01, Ms))
        for nm, idt in (("I3", I3), ("I5", I5), ("K1", KID[1]), ("K2", KID[2]), ("K3", KID[3])):
            if nm == "K3" and N > 128:
                continue
            lamc = common_lams(idt, 2)[0]
            M = int(lamc * N) + 1
            tab[(nm, N)] = row(f"{nm} (common index M={M})", ident_prefix(idt, [M] * len(idt)))
            lamsb = binexp_lams(idt, 2)
            Ms = [int(lam * N) + 1 for lam in lamsb]
            tab[(nm + "b", N)] = row(f"{nm} (per-log cutoffs)", ident_prefix(idt, Ms))
        M = N * 2 // 3 + 2
        tab[("atanh3", N)] = row(f"atanh(1/3) in radix 2 (M={M})", ident_prefix(ATANH3, [M, M]))
        # radix 3 frontier at ternary precision N//2
        N3 = N // 2
        M3 = N3 + 2
        S3 = ident_prefix(ATANH3, [M3, M3])
        f3 = frontier(S3, 3)
        say(f"  {'atanh(1/3) native radix 3 (M=' + str(M3) + ')':<34} P3={f3['P']:>5}  e3-P3={f3['e'] - f3['P']:>5}  "
            f"ln q/P3={dec(qdiv(Fraction(f3['qbits']) * LN2_MID, f3['P']), 3)} (nats per ternary digit)")
        M5 = N // 4
        S5 = ident_prefix(ATANH35, [M5, M5])
        f5 = frontier(S5, 5)
        say(f"  {'atanh(3/5) native radix 5 (M=' + str(M5) + ')':<34} P5={f5['P']:>5}  e5-P5={f5['e'] - f5['P']:>5}  "
            f"ln q/P5={dec(qdiv(Fraction(f5['qbits']) * LN2_MID, f5['P']), 3)} (nats per quinary digit)")
        Mm = N // 5 + 1
        Sm = ident_prefix(MACHIN, [Mm] * 6)
        row(f"Machin 26/4801/8749 radix 2 (M={Mm})", Sm)
    # floor comparison for odd part (K identities)
    check(tab[("K1", 128)]["e"] - tab[("K1", 128)]["P"] > 100, "K1 carries radix depth beyond precision")

    # ---------------------------------------------------------------- class R and CF
    section("H. Class-R rewrites keep the frontier; continued-fraction convergents")
    def taylor_prefix_exp(N):
        return sum((Fraction(1, n << n) for n in range(1, N + 1)), Fraction(0))
    for N in (30, 60, 90):
        tp = taylor_prefix_exp(N)
        mob = Fraction(1, 2)
        for d in range(2, N + 1):
            mu = mobius(d)
            if mu:
                mob -= Fraction(mu, d) * sum((Fraction(1, k << (d * k)) for k in range(1, N // d + 1)), Fraction(0))
        check(mob == tp, f"Moebius rewriting prefix == Taylor prefix N={N}")
        fer = Fraction(0)
        j = 0
        while 2 ** j <= N:
            e = 2 ** j
            for k in range(1, N // e + 1):
                fer += Fraction((-1) ** (k + 1), k << (k * e))
            j += 1
        check(fer == tp, f"Fermat/Mahler product prefix == Taylor prefix N={N}")
    say("  [EXACT] Moebius rewriting (G-04) and Fermat product sum_j ln(1+2^-2^j) (G-15) have chronological prefixes equal to the Taylor prefix (N=30,60,90): class R, same frontier")
    # Euler-Gauss continued fraction for ln 2 : 1/(1+1/(2+1/(3+4/(4+4/(5+9/(6+9/(7+...)))))))
    def cf_convergents(n):
        a = {1: 1}
        for k in range(2, n + 1):
            a[k] = (k // 2) ** 2 if k % 2 == 0 else ((k - 1) // 2) ** 2
        a[2] = 1
        a[3] = 1
        Ap, Ac, Bp, Bc = 1, 0, 0, 1
        out = []
        for k in range(1, n + 1):
            An = k * Ac + a[k] * Ap
            Bn = k * Bc + a[k] * Bp
            Ap, Ac, Bp, Bc = Ac, An, Bc, Bn
            out.append(Fraction(Ac, Bc))
        return out
    cs = cf_convergents(200)
    for k in (20, 40, 80, 160):
        S = cs[k - 1]
        err = max(abs(LN2_HI - S), abs(S - LN2_LO))
        check(err < Fraction(1, 2 ** (2 * k // 3)), f"CF convergent {k} accurate")
        row(f"Euler-Gauss CF convergent k={k}", S)
    say("  [TABLE] CF convergents are neither chronological prefixes of the Taylor series nor of any series at 1/2; their total denominators are about 0.72 P bits.")

    # ---------------------------------------------------------------- radix searches
    section("I. Native radix searches (b = 3, 5, 10): plain identities with small |x|")
    for b, primes, kmax, xmax, lim in ((3, [2, 3, 5], 8, Fr(1, 3), 30), (5, [2, 3, 5], 5, Fr(2, 5), 30),
                                       (10, [2, 3, 5, 7], 4, Fr(1, 5), 24)):
        best, total = search_identities(b, primes, kmax, xmax, 0, limit_cands=lim, topn=2)
        say(f"  radix {b}: primes {primes}: {total} identities among the {lim} smallest-|x| candidates")
        for res in best:
            idt = ident_from(res)
            check(verify_product(idt), f"radix {b} identity exact")
            xi = max(abs(x) for _, x in idt)
            klo, khi = kappa_bounds(xi, b)
            rho, _, _ = rate_multicut(idt, common_lams(idt, b))
            say(f"    height {res[0]}, D={res[1]}, xi={xi}, kappa_b in [{dec(klo, 3)},{dec(khi, 3)}], exact rho={dec(rho, 5)}")
            say("      " + "; ".join(f"{a} ln(1+{x})" for a, x in idt))

    # ---------------------------------------------------------------- F-1
    section("J. Theorem F-1: prime-q unique-pole criterion for the CR-01 cyclotomic test")
    pl = primes_upto(5200)
    def run_blocks(p, b_ord, Kmax, label, coeff_fn=None):
        d = b_ord
        resid = x_residues(d, Kmax + 2)
        nblocks = nwit = nfail_test = 0
        wit2 = 0
        for Kp in range(2, Kmax + 1):
            for K in range(0, Kp):
                coeffs = {m: coeff_fn(m) for m in range(K + 1, Kp + 1) if m % p and coeff_fn(m) != 0}
                if not coeffs:
                    continue
                nblocks += 1
                w = prime_witness(coeffs, p, pl[:60])
                cells = cr01_resonant_cells(coeffs, p, d, resid)
                if cells:
                    nfail_test += 1
                    if w is not None:
                        check(False, f"witness but resonant: {label} ({K},{Kp}]")
                if w is not None:
                    nwit += 1
        say(f"  {label}: blocks tested={nblocks}  prime-q witness={nwit}  exact-test resonant={nfail_test}")
        return nblocks, nwit, nfail_test
    nb, nw, nf = run_blocks(3, 2, 70, "b=2,p=3 (CR-07 blocks, a_m=1)", lambda m: Fr(1))
    check(nf == 0, "no resonant consecutive block (b=2,p=3, K'<=70)")
    check(nw == nb, "prime-q witness exists for every block (b=2,p=3, K'<=70)")
    nb, nw, nf = run_blocks(5, 4, 40, "b=2,p=5 (d=4)", lambda m: Fr(1))
    check(nf == 0 and nw == nb, "b=2,p=5 consecutive blocks all witnessed and nonresonant, K'<=40")
    nb, nw, nf = run_blocks(7, 3, 36, "b=2,p=7 (d=3)", lambda m: Fr(1))
    check(nf == 0 and nw == nb, "b=2,p=7 consecutive blocks all witnessed and nonresonant, K'<=36")
    nb, nw, nf = run_blocks(3, 1, 36, "b=4,p=3 (d=1)", lambda m: Fr(1))
    check(nf == 0 and nw == nb, "b=4,p=3 blocks all witnessed and nonresonant, K'<=36")
    nb, nw, nf = run_blocks(5, 4, 45, "ternary ln 2: b=3,p=5 (d=4), a_m=2 for odd m", lambda m: Fr(2) if m % 2 else Fr(0))
    check(nf == 0 and nw == nb, "ternary ray blocks all witnessed and nonresonant, K'<=45")
    # the non-example of CR-06 is resonant and has no witness (as it must)
    resid3 = x_residues(2, 60)
    ce = {20: Fr(1), 28: Fr(1), 35: Fr(1)}
    cells = cr01_resonant_cells(ce, 3, 2, resid3)
    full = []
    for u in range(35, 105):
        # brute-force cell evaluation for the full range u in [35,105)
        v = Fraction(0)
        for m in ce:
            j = 0
            while m * 3 ** (j + 1) <= u:
                j += 1
            v += Fraction((-1) ** m, m * 3 ** j)
        if v == 0:
            full.append(u)
    check(full == list(range(84, 105)), "CR-06 non-example: resonant cells u=84..104 (21 of 70)")
    check(prime_witness(ce, 3, pl[:60]) is None, "CR-06 non-example has no prime witness")
    say(f"  [EXACT] CR-06 non-example T20+T28+T35: resonant cells u = {full[0]}..{full[-1]} ({len(full)} of 70), no prime-q witness (consistent)")

    # -------- exhaustive witness existence
    section("K. Block witness certificates (all blocks K'<=240; gap-regime blocks K'<=5000)")
    small_pl = primes_upto(260)
    miss = 0
    only_prime_q = 0
    nblocks = 0
    for Kp in range(2, 241):
        if Kp % 3 == 0:
            continue
        for K in range(0, Kp):
            nblocks += 1
            w = block_witness_fast(K, Kp, small_pl)
            if w is None:
                miss += 1
            elif w != 2:
                # does q=2 alone fail?  (count blocks newly covered by odd primes)
                I = [m for m in range(K + 1, Kp + 1) if m % 3]
                v2s = [vp(m, 2) for m in I]
                if v2s.count(max(v2s)) != 1:
                    only_prime_q += 1
    say(f"  [SEARCH] all blocks with 3 !| K' <= 240: {nblocks} blocks; blocks without prime-q witness: {miss}")
    say(f"           blocks where the 2-adic unique-valuation test is silent but a prime q != 2,3 decides: {only_prime_q}")
    check(miss == 0, "every block K'<=240 has a prime witness")
    pr = primes_upto(5200)
    pset = set(pr)
    gap_blocks = 0
    miss2 = 0
    for Kp in range(9, 5001):
        if Kp % 3 == 0:
            continue
        p0 = Kp
        while p0 not in pset:
            p0 -= 1
        # theorem: K < p0(K') (and K' >= 9) => p0 is a witness (unique multiple, p0>=5)
        if p0 > 9 and Kp - p0 < 200:
            pass
        for K in range(max(0, p0 - 3), p0):
            # blocks containing p0: the largest prime must be the unique multiple of p0 in the block
            mult = [m for m in range(K + 1, Kp + 1) if m % p0 == 0]
            check(mult == [p0], f"unique multiple of the largest prime {p0}")
        for K in range(p0, Kp):  # inside the prime gap
            gap_blocks += 1
            if block_witness_fast(K, Kp, pr) is None:
                miss2 += 1
    say(f"  [SEARCH] gap-regime blocks (p0(K') <= K < K'), 9 <= K' <= 5000: {gap_blocks} blocks, without prime witness: {miss2}")
    check(miss2 == 0, "every gap-regime block K'<=5000 has a prime witness")
    # Bertrand-type doubling schedules K_j = 10 * 2^j
    sched = [10 * 2 ** j for j in range(0, 9)]
    bad = 0
    for i in range(len(sched)):
        for j in range(i + 1, len(sched)):
            if block_witness_fast(sched[i], sched[j], pr) is None:
                bad += 1
    check(bad == 0, "doubling schedule 10*2^j: all 36 pairwise blocks witnessed")
    say("  [SEARCH] schedule K_j = 10*2^j (j=0..8): all 36 pairwise blocks have a prime witness")
    primesched = [q for q in pr if q >= 5][:60]
    bad = 0
    for i in range(len(primesched)):
        for j in range(i + 1, len(primesched)):
            q = primesched[j]
            mult = [m for m in range(primesched[i] + 1, q + 1) if m % q == 0]
            if mult != [q]:
                bad += 1
    check(bad == 0, "prime cutoffs: every pairwise block has the top prime as unique multiple")
    say("  [EXACT] prime cutoffs q_i < q_j: the block (q_i, q_j] contains q_j as its only multiple of q_j (60 primes, 1770 pairs)")

    # ordered heads for several odd p, b = 2
    section("L. Ordered ray heads F_K^(p): all K up to the stated bound are normal (witness q=2, plus exact CR-01 test)")
    for p, Kmax in ((3, 60), (5, 40), (7, 32), (11, 24), (13, 24)):
        d = order_mod(2, p)
        resid = x_residues(d, Kmax + 2)
        ok = True
        for K in range(1, Kmax + 1):
            coeffs = {m: Fr(1) for m in range(1, K + 1) if m % p}
            w = prime_witness(coeffs, p, pl[:40])
            cells = cr01_resonant_cells(coeffs, p, d, resid)
            ok &= (not cells)
            a2 = 1
            while 2 * a2 <= K:
                a2 *= 2
            others = [m for m in coeffs if vp(m, 2) == vp(a2, 2) and m != a2]
            ok &= (not others) and a2 in coeffs
        check(ok, f"ordered heads b=2 p={p} K<={Kmax}")
        say(f"  p={p:>2} (ord_p(2)={d}): ordered heads F_K, 1<=K<={Kmax}: nonresonant at every cell, largest power of two is the unique maximal-valuation index")
    for p, Kmax in ((5, 40), (7, 30), (11, 24)):
        d = order_mod(3, p)
        resid = x_residues(d, Kmax + 2)
        ok = True
        for K in range(1, Kmax + 1):
            coeffs = {m: Fr(2) for m in range(1, K + 1) if m % 2 and m % p}
            if not coeffs:
                continue
            cells = cr01_resonant_cells(coeffs, p, d, resid)
            ok &= (not cells)
            a3 = 1
            while 3 * a3 <= K:
                a3 *= 3
            ok &= (a3 in coeffs)
            ok &= not any(vp(m, 3) == vp(a3, 3) and m != a3 for m in coeffs)
        check(ok, f"ternary ordered heads p={p} K<={Kmax}")
        say(f"  radix 3, p={p:>2} (ord_p(3)={d}): ordered heads 2*sum_(m<=K, m odd, p!|m) T_m nonresonant for K<={Kmax}; largest power of 3 is the unique 3-adic maximum")

    # ---------------------------------------------------------------- F-2 partition certificate
    section("M. Rate partition for ray heads: odd denominator of head F_K read at cutoff N")
    say("  head(K,N) = sum_{m<=K,3!|m} sum_{j: m 3^j<=N} 2^-(m3^j)/(m 3^j);  tail = Taylor prefix - head  [EXACT]")
    N = 120
    tay = taylor_prefix_exp(N)
    rows = []
    for K in (10, 20, 40, 60, 90, 120):
        head = Fraction(0)
        for m in range(1, K + 1):
            if m % 3 == 0:
                continue
            v = m
            while v <= N:
                head += Fraction(1, (v) << v)
                v *= 3
        tail = tay - head
        # rigorous upper bound: odd denominator of head divides lcm_{m<=K,3!|m}(m) * 3^J
        L = 1
        for m in range(1, K + 1):
            if m % 3:
                L = lcm(L, m)
        J = 0
        while 3 ** (J + 1) <= N:
            J += 1
        def odd_den(x):
            dd = x.denominator
            while dd % 2 == 0:
                dd //= 2
            return dd
        check((L * 3 ** J) % odd_den(head) == 0, f"head odd denominator divides lcm*3^J (K={K})")
        qh, qt, qa = odd_den(head).bit_length(), odd_den(tail).bit_length(), odd_den(tay).bit_length()
        rows.append((K, qh, qt, qa))
        say(f"  N={N} K={K:>3}: bits(odd den head)={qh:>4}  bits(lcm(1..K,3!|m))={L.bit_length():>4}  bits(odd den tail)={qt:>4}  bits(odd den Taylor prefix)={qa:>4}")
    check(rows[0][1] < rows[2][1] < rows[-1][1], "head odd denominator grows with K")

    # ---------------------------------------------------------------- alternation lemma
    section("N. Alternation lemma: P_u(zeta) cannot vanish on two consecutive jump intervals")
    state = 123456789
    def lcg():
        nonlocal state
        state = (1103515245 * state + 12345) % (2 ** 31)
        return state
    resid2 = x_residues(2, 80)
    viol = 0
    sampled = 0
    for _ in range(60):
        ms = sorted({1 + lcg() % 40 for _ in range(2 + lcg() % 4)})
        ms = [m for m in ms if m % 3]
        if len(ms) < 2:
            continue
        coeffs = {m: Fr(1 + lcg() % 3, 1 + lcg() % 3) for m in ms}
        S = max(ms)
        jumps = sorted({m * 3 ** j for m in ms for j in range(0, 6) if S < m * 3 ** j < 3 * S})
        # intervals between consecutive jump points (u values): evaluate at each u in [S,3S)
        vals = []
        for u in range(S, 3 * S):
            v = Fraction(0)
            for m, a in coeffs.items():
                j = 0
                while m * 3 ** (j + 1) <= u:
                    j += 1
                v += a * Fraction((-1) ** m, m * 3 ** j)
            vals.append(v == 0)
        change_pts = set(jumps)
        for idx in range(1, len(vals)):
            u = S + idx
            if u in change_pts and vals[idx] and vals[idx - 1]:
                viol += 1
        sampled += 1
    check(viol == 0, "no consecutive resonant cells across a jump")
    say(f"  [EXACT] {sampled} random rational combinations: no jump has resonance on both sides")

    # ---------------------------------------------------------------- summary
    section("O. Summary")
    say(f"  checks run: {COUNT[0]}")
    for k, v in SECTION_COUNTS.items():
        say(f"    section {k[:60]:<60} {v}")
    if FAILS:
        say("FAILURES:")
        for f in FAILS:
            say("  " + f)
        sys.exit(1)
    say("all checks passed")
    sys.exit(0)


if __name__ == "__main__":
    main()
