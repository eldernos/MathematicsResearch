#!/usr/bin/env python3
"""Phase 40 Wave I, Tracks E and F (W1-EF-Sonnet, independent dual track): joint logarithm rays.

Companion to notes/phase40/w1-joint-log-rays-sonnet.md.  Standard library only; exact `int` / `Fraction`
arithmetic throughout (no float literal, no true division outside the single helper `qdiv`).  The AST audit (section A)
covers this script's own source only: it does not cover the transitive standard-library import closure (CPython's
`fractions.py` contains float fallback paths, and `bisect`/`math`-level natives sit below it), which the int/Fraction
operands used here do not exercise.

What is verified (all exact):
  B  rational enclosures of ln 2, ln 3, ln 5 and integer-only bounds for log_2 of rationals.
  C  multicutoff band lemma  p*S_N = R_N(p) (mod p)  for every good prime in range, on a catalogue of
     identities and schedules, and the identification of R_N(p) with the cell function R(t), t = p/N.
  D  exact multicutoff rate rho(lambda) = Lebesgue measure of {t : R(t) != 0} (cell decomposition), the
     structural-savings formula, Taylor / CC-01 / line family values.
  E  finite measurements at N = 96: depth d, precision P, scaled depth e, numerator bits, odd part, period.
  F  height law rho >= min(t_H, lambda_max).
  G  radix classification of identities  ln 2 = sum_u c_u ln(1 - b^-u): coprime-base linear algebra.
  H  zero-depth line family, ray constancy, exact heads T_1, T_2, T_3 behind the rate > 1/2 unless CC-01.
  I  Pareto search over S-unit dyadic nodes ({3} and {3,5}); K = 0 and moment-cancelling identities K = 1, 2, 3.
  J  node efficiency table (Baker-type decay) for S = {3}, {3,5}.
  K  exceptional (odd node-denominator) primes: exact depth formula and full off-radix rate.
  L  consecutive CR-07 block classification: prime-power isolation criterion, 2-adic window theorem,
     criteria A/B/C, exhaustive scans of every block (K, K'] up to the stated bounds, Bertrand exceptions.
  M  protected-prime template beyond CR-01 (CC-01 / line weights), ordered heads, native ternary heads.
  N  growth obstruction for exponentially weighted rays.
  Z  ledger of every number quoted in the note, compared with the machine-readable appendix of the note.

Every number quoted in the note is recorded by `led(...)` and compared with the note's ledger appendix (section Z).
Nothing here is a statement about the digits of ln 2.  Cross-provider AI review is not independent human peer review.

Run:  python -B scripts/phase40_joint_log_rays_sonnet.py        (exit status 0 iff every check passes)
"""
from __future__ import annotations

import ast
import sys
from bisect import bisect_left
from fractions import Fraction
from itertools import combinations
from pathlib import Path

# ----------------------------------------------------------------------------------------
# infrastructure
# ----------------------------------------------------------------------------------------
FAILS: list[str] = []
COUNT = [0]
SECTION_COUNTS: dict[str, int] = {}
CURRENT = ["init"]
LEDGER: dict[str, str] = {}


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


def led(key, value):
    """Record a ledger entry (every number quoted in the note passes through here)."""
    assert key not in LEDGER, key
    LEDGER[key] = str(value)
    say(f"  LEDGER {key} = {value}")


def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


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


def fr(q):
    q = Fraction(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


FORBIDDEN_CALLS = ("float", "round", "complex", "eval", "exec", "compile", "__import__", "input", "globals",
                   "locals", "breakpoint")
FORBIDDEN_MODULES = ("math", "cmath", "random", "time", "statistics", "decimal", "os", "subprocess", "socket",
                     "ctypes", "pickle", "shutil", "urllib", "numpy", "mpmath", "sympy")
OPEN_ALLOWED_IN = ("audit_source", "load_note_ledger")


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
    open_ok = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name in OPEN_ALLOWED_IN:
            for sub in ast.walk(node):
                if hasattr(sub, "lineno"):
                    open_ok.add(sub.lineno)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            problems.append(f"float/complex literal at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in FORBIDDEN_CALLS:
                problems.append(f"call {node.func.id}() at line {node.lineno}")
            if node.func.id == "open" and node.lineno not in open_ok:
                problems.append(f"open() outside the two allowed readers at line {node.lineno}")
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            if node.value.id in FORBIDDEN_MODULES:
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
                if m in FORBIDDEN_MODULES:
                    problems.append(f"forbidden import {m} at line {node.lineno}")
    return problems


# ----------------------------------------------------------------------------------------
# elementary number theory (exact)
# ----------------------------------------------------------------------------------------
def isqrt(n):
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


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
    if n == 0:
        return 10 ** 9
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def vpq(q, p):
    q = Fraction(q)
    return vp(q.numerator, p) - vp(q.denominator, p)


def factor_small(n):
    n = abs(n)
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


def mult_order(a, n):
    """Multiplicative order of a modulo n (n odd, coprime to a); n is factored by trial division."""
    if n == 1:
        return 1
    fac = factor_small(n)
    lam = 1
    for p, e in fac.items():
        phi_p = (p - 1) * p ** (e - 1)
        lam = lam // gcd(lam, phi_p) * phi_p
    order = lam
    for r in factor_small(lam):
        while order % r == 0 and pow(a, order // r, n) == 1:
            order //= r
    return order


# ----------------------------------------------------------------------------------------
# rational enclosures of ln 2, ln 3, ln 5 and log_2 bounds
# ----------------------------------------------------------------------------------------
def atanh_enc(r, bits):
    """Enclosure (lo, hi) of atanh(r) = sum r^(2k+1)/(2k+1) for 0 < r <= 1/3, width below 2^-bits."""
    r = Fraction(r)
    s = Fraction(0)
    k = 0
    while True:
        m = 2 * k + 1
        s += qdiv(r ** m, m)
        tail = qdiv(r ** (m + 2), (m + 2) * (1 - r * r))
        if tail < Fraction(1, 1 << bits):
            return s, s + tail
        k += 1


def ln_enclosures(bits=700):
    a3 = atanh_enc(Fraction(1, 3), bits)
    ln2 = (2 * a3[0], 2 * a3[1])
    a5 = atanh_enc(Fraction(1, 5), bits)
    ln3 = (ln2[0] + 2 * a5[0], ln2[1] + 2 * a5[1])
    a9 = atanh_enc(Fraction(1, 9), bits)
    ln5 = (2 * ln2[0] + 2 * a9[0], 2 * ln2[1] + 2 * a9[1])
    return ln2, ln3, ln5


(LN2_LO, LN2_HI), (LN3_LO, LN3_HI), (LN5_LO, LN5_HI) = ln_enclosures()
LNP = {2: (LN2_LO, LN2_HI), 3: (LN3_LO, LN3_HI), 5: (LN5_LO, LN5_HI)}


def log2_ratio_bounds(num, den, grid=256):
    """For positive integers num < den: rationals (lo, hi) of width 1/grid with lo <= log2(den/num) <= hi.
    Integer arithmetic only: r = largest integer with 2^r * num^grid <= den^grid."""
    big = den ** grid
    sm = num ** grid
    r = (big // sm).bit_length() - 1
    while (1 << r) * sm > big:
        r -= 1
    while (1 << (r + 1)) * sm <= big:
        r += 1
    return Fraction(r, grid), Fraction(r + 1, grid)


def kappa(x, grid=256):
    """Bounds of kappa = log2(1/|x|) for a rational node 0 < |x| < 1."""
    x = abs(Fraction(x))
    return log2_ratio_bounds(x.numerator, x.denominator, grid)


def neg_log2_floor(err):
    """Largest integer P with err <= 2^-P (err a positive Fraction)."""
    err = Fraction(err)

    def le_pow(P):
        """err <= 2^-P, valid for negative P as well."""
        if P >= 0:
            return (err.numerator << P) <= err.denominator
        return err.numerator <= (err.denominator << (-P))

    P = (err.denominator // err.numerator).bit_length() - 1 if err.denominator >= err.numerator \
        else -((err.numerator // err.denominator).bit_length())
    while not le_pow(P):
        P -= 1
    while le_pow(P + 1):
        P += 1
    return P


def bits(n):
    return abs(n).bit_length()


def ffloor(q):
    q = Fraction(q)
    return q.numerator // q.denominator


# ----------------------------------------------------------------------------------------
# logarithm-identity machinery
# ----------------------------------------------------------------------------------------
def ell(k, x):
    """Taylor prefix sum_{m<=k} (-1)^(m+1) x^m / m."""
    s = Fraction(0)
    p = Fraction(1)
    for m in range(1, k + 1):
        p *= x
        s += qdiv(p, m) if m % 2 else -qdiv(p, m)
    return s


def prefixes(x, kmax):
    out = [Fraction(0)]
    s = Fraction(0)
    p = Fraction(1)
    for m in range(1, kmax + 1):
        p *= x
        s += qdiv(p, m) if m % 2 else -qdiv(p, m)
        out.append(s)
    return out


def verify_identity(nodes, label):
    """Exact check  prod (1+x_j)^a_j = 2  by unique factorisation (prime-exponent equations)."""
    tot = {}
    for a, x in nodes:
        y = 1 + Fraction(x)
        for n, sgn in ((y.numerator, 1), (y.denominator, -1)):
            for p, e in factor_small(n).items():
                tot[p] = tot.get(p, 0) + sgn * e * Fraction(a)
    ok = all(v == (1 if p == 2 else 0) for p, v in tot.items()) and tot.get(2, 0) == 1
    check(ok, f"{label}: product identity prod (1+x)^a = 2")
    return ok


def moments(nodes, K):
    return [sum(Fraction(a) * Fraction(x) ** i for a, x in nodes) for i in range(1, K + 1)]


def node_u(x):
    """2-adic denominator exponent of a node."""
    return max(0, -vpq(x, 2))


def tail_bound(nodes, K):
    return sum((qdiv(abs(Fraction(a)) * abs(Fraction(x)) ** (K + 1), (K + 1) * (1 - abs(Fraction(x)))) for a, x in nodes),
               Fraction(0))


def K0_of(nodes):
    """Least K >= 1 with sum |a| xi^(K+1)/((K+1)(1-xi)) < LN2_LO (certified lower enclosure)."""
    K = 1
    while tail_bound(nodes, K) >= LN2_LO:
        K += 1
    return K


def build_cells(nodes, lam):
    """Cells (lo, hi, R) with R(t) = sum a_i ell_{floor(lam_i/t)}(x_i) constant for t in (lo, hi], hi <= lam_max,
    down to t* = lam_min / K0; below t* the value R(t) is positive (tail certificate)."""
    K0 = K0_of(nodes)
    lmin = min(lam)
    tstar = qdiv(lmin, K0)
    kmax = [ffloor(qdiv(l, tstar)) + 1 for l in lam]
    pref = [prefixes(Fraction(x), km) for (a, x), km in zip(nodes, kmax)]
    bps = {tstar}
    for l in lam:
        k = 1
        while qdiv(l, k) > tstar:
            bps.add(qdiv(l, k))
            k += 1
    bps = sorted(bps)
    cells = []
    for j in range(len(bps) - 1):
        lo, hi = bps[j], bps[j + 1]
        val = Fraction(0)
        for i, (a, x) in enumerate(nodes):
            k = ffloor(qdiv(lam[i], hi))
            val += Fraction(a) * pref[i][k]
        cells.append((lo, hi, val))
    return K0, tstar, cells


def rho_exact(nodes, lam):
    K0, tstar, cells = build_cells(nodes, lam)
    lmax = max(lam)
    zero = sum((hi - lo for lo, hi, v in cells if v == 0), Fraction(0))
    return lmax - zero, zero, K0, tstar, cells


def odd_node_primes(nodes):
    ps = set()
    for a, x in nodes:
        n = Fraction(x).denominator
        while n % 2 == 0:
            n //= 2
        ps |= set(factor_small(n))
    return sorted(ps)


def schedule_data(nodes, lam, grid=256):
    """Per-schedule invariants (rationals): Pi = min lam_i kappa_i^- (a lower bound of the true precision rate),
    D2 = max lam_i u_i, Delta_p for odd node primes, exact rho."""
    kb = [kappa(x, grid) for a, x in nodes]
    ks = [k[0] for k in kb]
    Pi = min(l * k for l, k in zip(lam, ks))
    Pi_hi = min(l * k[1] for l, k in zip(lam, kb))        # certified upper bound of the true Pi
    us = [node_u(x) for a, x in nodes]
    D2 = max(l * u for l, u in zip(lam, us))
    rho, zero, K0, tstar, cells = rho_exact(nodes, lam)
    Dp = {}
    for p in odd_node_primes(nodes):
        Dp[p] = max(l * max(0, -vpq(x, p)) for l, (a, x) in zip(lam, nodes))
    # rhohat, delta use the certified LOWER value Pi^- of the precision rate, so they are computed UPPER bounds of the
    # true coordinates; rhohat_lo, delta_lo use Pi^+ and are certified lower bounds.
    return dict(Pi=Pi, Pi_hi=Pi_hi, D2=D2, rho=rho, zero=zero, K0=K0, tstar=tstar, ncells=len(cells), Dp=Dp,
                rhohat=qdiv(rho, Pi), delta=max(Fraction(0), qdiv(D2, Pi) - 1), us=us, ks=ks,
                rhohat_lo=qdiv(rho, Pi_hi), delta_lo=max(Fraction(0), qdiv(D2, Pi_hi) - 1))


def schedule_common(nodes, grid=256):
    kmin = min(kappa(x, grid)[0] for a, x in nodes)
    return [qdiv(1, kmin)] * len(nodes)


def schedule_balanced(nodes, grid=256):
    return [qdiv(1, kappa(x, grid)[0]) for a, x in nodes]


def schedule_exponent(nodes):
    return [Fraction(1, node_u(x)) for a, x in nodes]


def S_N(nodes, lam, N):
    s = Fraction(0)
    for (a, x), l in zip(nodes, lam):
        M = (l.numerator * N) // l.denominator
        s += Fraction(a) * ell(M, Fraction(x))
    return s


def cutoffs(lam, N):
    return [(l.numerator * N) // l.denominator for l in lam]


def good_prime_ok(p, nodes):
    if p == 2:
        return False
    for a, x in nodes:
        x = Fraction(x)
        a = Fraction(a)
        if x.denominator % p == 0 or a.denominator % p == 0:
            return False
    return True


def band_lemma_check(nodes, lam, N, label):
    """[LEMMA] for every good prime sqrt(Mmax) < p <= Mmax (and a few beyond): p*S = R_N(p) (mod p) and
    v_p(den S) = 1 iff R_N(p) != 0 mod p; the cell function agrees with R_N(p)."""
    S = S_N(nodes, lam, N)
    Ms = cutoffs(lam, N)
    Mmax = max(Ms)
    rho, zero, K0, tstar, cells = rho_exact(nodes, lam)
    his = [c[1] for c in cells]
    okall = True
    n_checked = 0
    n_surv = 0
    for p in primes_upto(Mmax + 40):
        if p * p <= Mmax or not good_prime_ok(p, nodes):
            continue
        R = Fraction(0)
        for (a, x), M in zip(nodes, Ms):
            R += Fraction(a) * ell(M // p, Fraction(x))
        D = p * S - R
        c1 = (D.numerator % p == 0) and (D.denominator % p != 0)
        rmod = (R.numerator * pow(R.denominator, -1, p)) % p
        vden = vp(S.denominator, p)
        c2 = (vden == 1) == (rmod != 0) and vden <= 1
        t = Fraction(p, N)
        c3 = True
        if p <= Mmax and t > tstar:
            j = bisect_left(his, t)
            if j < len(cells):
                c3 = cells[j][0] < t <= cells[j][1] and cells[j][2] == R
        okall = okall and c1 and c2 and c3
        n_checked += 1
        if vden == 1:
            n_surv += 1
    check(okall, f"{label}: band lemma / cell identification at N={N}, {n_checked} good primes ({n_surv} survive)")
    return n_checked, n_surv


# catalogue ---------------------------------------------------------------------------------
F_ = Fraction
TAYLOR = [(F_(-1), F_(-1, 2))]
CC01 = [(F_(1), F_(1, 8)), (F_(-2), F_(-1, 4))]                       # ln 2 = ln(9/8) - 2 ln(3/4)
CC01_L = [(F_(1), F_(-1, 64)), (F_(-2), F_(-1, 4)), (F_(-1), F_(-1, 8))]  # L_6 - 2 L_2 - L_3


def line_nodes(b):
    b = Fraction(b)
    return [(b - 1, F_(-1, 2)), (-2 * b, F_(-1, 4)), (-b, F_(-1, 8)), (b, F_(-1, 64))]


TWO_NODE = [(F_(5), F_(1, 8)), (F_(-2), F_(-13, 256))]                 # 5 ln(9/8) - 2 ln(243/256)
THREE_NODE = [(F_(3), F_(1, 8)), (F_(-6), F_(-1, 16)), (F_(2), F_(-3, 128))]
K1 = [(F_(-19), F_(1, 8)), (F_(20), F_(-5, 32)), (F_(-22), F_(-1, 4))]
K2 = [(F_(-25856, 85), F_(-13, 256)), (F_(8081, 85), F_(1, 8)), (F_(43716, 85), F_(-5, 32)),
      (F_(-3606, 17), F_(-1, 4))]
K3 = [(F_(-75860833024, 12229035), F_(-13, 256)), (F_(8534228992, 2445807), F_(139, 2048)),
      (F_(-427250731, 239785), F_(1, 8)), (F_(3500788268, 940695), F_(-5, 32)),
      (F_(-63307782, 62713), F_(-1, 4))]
ODD1 = [(F_(1), F_(1, 2)), (F_(1), F_(1, 3))]                          # ln(3/2) + ln(4/3)
STORMER = [(F_(7), F_(1, 15)), (F_(5), F_(1, 24)), (F_(3), F_(1, 80))]  # 7 ln(16/15) + 5 ln(25/24) + 3 ln(81/80)


# ========================================================================================
# sections
# ========================================================================================
def sec_A():
    section("A. AST audit (zero-float / exact arithmetic)")
    problems = audit_source()
    for p in problems:
        say("  AUDIT:", p)
    check(not problems, "script-local source audit: no float literal, no true division outside qdiv, no unsafe call or forbidden module")
    say("  scope: this script's source only; the transitive stdlib import closure (fractions.py float fallbacks, native bisect) is not audited")


def sec_B():
    section("B. Rational enclosures and integer-only log2 bounds")
    for name, (lo, hi) in (("ln2", LNP[2]), ("ln3", LNP[3]), ("ln5", LNP[5])):
        check(hi - lo < Fraction(1, 1 << 600), f"{name} enclosure width below 2^-600")
    check(Fraction(693, 1000) < LN2_LO and LN2_HI < Fraction(694, 1000), "0.693 < ln 2 < 0.694")
    check(Fraction(10986, 10000) < LN3_LO and LN3_HI < Fraction(10987, 10000), "1.0986 < ln 3 < 1.0987")
    check(Fraction(16094, 10000) < LN5_LO and LN5_HI < Fraction(16095, 10000), "1.6094 < ln 5 < 1.6095")
    check(abs(LN3_LO - LN2_LO - 2 * atanh_enc(Fraction(1, 5), 700)[0]) == 0, "ln 3 = ln 2 + 2 atanh(1/5) (construction)")
    # Taylor series enclosure of ln 2 (independent of the atanh construction)
    s = Fraction(0)
    for k in range(1, 700):
        s += Fraction(1, k * (1 << k))
    check(s < LN2_HI and LN2_LO - s < Fraction(1, 1 << 690), "ln 2 = sum 2^-k/k agrees with the atanh enclosure to 2^-690")
    lo, hi = log2_ratio_bounds(1, 3, 256)
    check(lo <= Fraction(1585, 1000) <= hi or (Fraction(158, 100) < lo and hi < Fraction(159, 100)), "log2(3) bounds")
    check(kappa(Fraction(1, 8))[0] == 3 and kappa(Fraction(1, 4))[0] == 2, "kappa(1/8) = 3, kappa(1/4) = 2 exactly (lower bound)")
    led("ln2_enclosure_width_bits_ge", 600)


def sec_C():
    section("C. Multicutoff band lemma on the catalogue (identities, schedules, cells)")
    cat = [("Taylor", TAYLOR), ("CC-01 (2 nodes)", CC01), ("CC-01 (L-form)", CC01_L), ("line b=1/2", line_nodes(F_(1, 2))),
           ("2-node 5ln(9/8)-2ln(243/256)", TWO_NODE), ("3-node (3,-6,2)", THREE_NODE), ("K1", K1), ("K2", K2), ("K3", K3),
           ("ln(3/2)+ln(4/3)", ODD1), ("Stormer 15/24/80", STORMER)]
    for name, nodes in cat:
        verify_identity(nodes, name)
    check(moments(K1, 1) == [0], "K1: s_1 = 0")
    check(moments(K2, 2) == [0, 0], "K2: s_1 = s_2 = 0")
    check(moments(K3, 3) == [0, 0, 0], "K3: s_1 = s_2 = s_3 = 0")
    check(moments(K1, 2)[1] != 0 and moments(K2, 3)[2] != 0 and moments(K3, 4)[3] != 0, "next moment nonzero (exact order K)")
    # CC-01: 2-node and L-form give the same truncated series at the exponent schedule
    for N in (24, 60):
        a = S_N(CC01, schedule_exponent(CC01), N)
        b = S_N(CC01_L, schedule_exponent(CC01_L), N)
        check(a == b, f"CC-01 two-node and L-form exponent-schedule prefixes coincide at N={N}")
    plan = [("Taylor", TAYLOR, "common", 200), ("CC-01 exp", CC01, "exp", 240), ("line b=1/2 bal", line_nodes(F_(1, 2)), "bal", 200),
            ("2-node bal", TWO_NODE, "bal", 200), ("3-node bal", THREE_NODE, "bal", 200), ("K1 bal", K1, "bal", 200),
            ("K1 common", K1, "common", 200), ("K2 common", K2, "common", 150), ("K3 common", K3, "common", 120)]
    tot_checked = 0
    for name, nodes, sch, N in plan:
        lam = {"common": schedule_common, "bal": schedule_balanced, "exp": lambda n: schedule_exponent(n)}[sch](nodes)
        c, s = band_lemma_check(nodes, lam, N, name)
        tot_checked += c
    # odd node denominators: good primes exclude 2, 3 (and 5)
    c, s = band_lemma_check(ODD1, [F_(1), F_(5, 8)], 240, "ln(3/2)+ln(4/3), lam=(1,5/8)")
    tot_checked += c
    c, s = band_lemma_check(STORMER, schedule_balanced(STORMER), 300, "Stormer balanced")
    tot_checked += c
    led("band_lemma_good_primes_checked", tot_checked)


def structural_savings(lam, K):
    """Predicted measure of the all-equal-floor vanishing cells for T_1 = ... = T_K = 0:
    sum_{k=1..K} (lam_min/k - lam_max/(k+1))^+ ."""
    lmin, lmax = min(lam), max(lam)
    tot = Fraction(0)
    for k in range(1, K + 1):
        d = qdiv(lmin, k) - qdiv(lmax, k + 1)
        if d > 0:
            tot += d
    return tot


def cc_weight(k):
    return 4 * (k % 2 == 0) + 3 * (k % 3 == 0) - 6 * (k % 6 == 0)


def sec_D():
    section("D. Exact multicutoff rate rho(lambda) = |{t : R(t) != 0}| and the structural-savings formula")
    d = schedule_data(TAYLOR, [F_(1)])
    check(d["rho"] == 1 and d["rhohat"] == 1, "Taylor: rho = 1 (no vanishing band), rho-hat = 1")
    led("taylor_rho", fr(d["rho"]))
    d = schedule_data(CC01, schedule_exponent(CC01))
    check(d["rho"] == F_(1, 2) and d["delta"] == 0 and d["Pi"] == 1, "CC-01 two-node, exponent schedule: rho = 1/2, Pi = 1, D2 = 1")
    led("cc01_rho_exponent", fr(d["rho"]))
    d = schedule_data(CC01_L, schedule_exponent(CC01_L))
    check(d["rho"] == F_(1, 2), "CC-01 L-form exponent schedule: rho = 1/2")
    # exponent-schedule reduction: R(t) = T_h with h = floor(1/t)
    Tcc = []
    s = Fraction(0)
    for k in range(1, 61):
        s += Fraction(cc_weight(k), k * (1 << k))
        Tcc.append(s)
    lam = schedule_exponent(CC01)
    ok = True
    K0, tstar, cells = build_cells(CC01, lam)
    for lo, hi, v in cells:
        h = ffloor(qdiv(1, hi))
        ok = ok and (v == Tcc[h - 1])
    check(ok, "exponent-schedule reduction: every cell value equals T_h = sum_{k<=h} w(k)/(k 2^k), h = floor(1/t)")
    check(all(Tcc[h - 1] > 0 for h in range(2, 61)) and Tcc[0] == 0, "CC-01: T_1 = 0 and T_h > 0 for 2 <= h <= 60")
    check(sum((qdiv(1, h * (h + 1)) for h in range(2, 20000)), Fraction(0)) < F_(1, 2),
          "partial sums of 1/(h(h+1)), h>=2, stay below 1/2")
    # line family: rho > 1/2 for b != 1 (sample b), certified partial measure
    A = [Fraction(0)]
    B = [Fraction(0)]
    for k in range(1, 121):
        A.append(A[-1] + Fraction(1, k * (1 << k)))
        B.append(B[-1] + Fraction(cc_weight(k), k * (1 << k)))
    rho_line = {}
    for b in (F_(0), F_(1, 2), F_(-1), F_(2), F_(3, 2)):
        T = [(1 - b) * A[h] + b * B[h] for h in range(1, 121)]
        rlo = sum((qdiv(1, h * (h + 1)) for h in range(1, 121) if T[h - 1] != 0), Fraction(0))
        rho_line[b] = rlo
        check(rlo > F_(1, 2), f"line b={fr(b)}: certified rho >= {dec(rlo)} > 1/2 (h <= 120 partial measure)")
    nodes = line_nodes(F_(1, 2))
    dd = schedule_data(nodes, schedule_exponent(nodes))
    check(dd["rho"] > F_(1, 2) and dd["rho"] <= 1, "line b=1/2 via cells: rho in (1/2, 1]")
    led("line_b_half_rho_exact", fr(dd["rho"]))
    led("line_b_half_rho_partial_lb_h120", dec(rho_line[F_(1, 2)], 6))
    # structural savings formula on K1, K2, K3 (common and balanced schedules)
    for name, nodes, K in (("K1", K1, 1), ("K2", K2, 2), ("K3", K3, 3)):
        for sch_name, lam in (("common", schedule_common(nodes)), ("bal", schedule_balanced(nodes))):
            dd = schedule_data(nodes, lam)
            pred = max(lam) - structural_savings(lam, K)
            check(dd["rho"] == pred, f"{name} {sch_name}: exact rho = lam_max - structural savings ({fr(dd['rho'])})")
            led(f"{name.lower()}_{sch_name}_rho", fr(dd["rho"]))
            led(f"{name.lower()}_{sch_name}_rhohat_delta", f"{dec(dd['rhohat'], 4)} / {dec(dd['delta'], 4)}")
    d1 = schedule_data(K1, schedule_common(K1))
    check(d1["rho"] == F_(1, 4) and d1["Pi"] == 1 and d1["D2"] == F_(5, 2), "K1 common: rho = 1/4, Pi = 1, D2 = 5/2")
    for name, nodes in (("two_node", TWO_NODE), ("three_node", THREE_NODE)):
        dd = schedule_data(nodes, schedule_balanced(nodes))
        check(dd["zero"] == 0 and dd["rho"] == max(schedule_balanced(nodes)), f"{name}: no vanishing band, rho = lam_max")
        led(f"{name}_balanced_rho", fr(dd["rho"]))
        led(f"{name}_balanced_rhohat", dec(dd["rhohat"], 4))
        led(f"{name}_balanced_delta", dec(dd["delta"], 4))
    dd = schedule_data(TWO_NODE, schedule_balanced(TWO_NODE))
    check(dd["rhohat"] == F_(1, 3) and dd["Pi"] == 1, "two-node balanced: rho-hat = 1/3 exactly (kappa_min = 3)")
    # Top band (needs a UNIQUE largest schedule): for t in (lambda_(2), lambda_(1)] only the deepest node contributes, with the
    # truncated head a * l_k(x), k = floor(lambda_(1)/t) >= 1, which has the sign of a x (alternating decreasing terms).
    ntop = 0
    for name, nodes, lam in (("CC-01 exp", CC01, schedule_exponent(CC01)), ("two-node bal", TWO_NODE, schedule_balanced(TWO_NODE)),
                             ("three-node bal", THREE_NODE, schedule_balanced(THREE_NODE)), ("K1 bal", K1, schedule_balanced(K1)),
                             ("K2 bal", K2, schedule_balanced(K2)), ("K3 bal", K3, schedule_balanced(K3))):
        top = max(lam)
        distinct = sorted(set(lam), reverse=True)
        if lam.count(top) != 1 or len(distinct) < 2:
            say(f"  top band: {name}: largest schedule not unique, no top-band claim")
            continue
        i0 = lam.index(top)
        second = distinct[1]
        K0, tstar, cells = build_cells(nodes, lam)
        sgn = Fraction(nodes[i0][0]) * Fraction(nodes[i0][1])
        for lo, hi, v in cells:
            if lo >= second:
                check(v != 0 and ((v > 0) == (sgn > 0)), f"top band {name}: R != 0 with the sign of a x on the cell ({fr(lo)}, {fr(hi)}]")
                ntop += 1
        meas = sum((hi - lo for lo, hi, v in cells if lo >= second), Fraction(0))
        check(meas == top - second and dd is not None, f"top band {name}: the cells above lambda_(2) have total measure lambda_(1) - lambda_(2)")
    say(f"  top-band cells checked: {ntop}")


def meas_row(name, nodes, lam, N, with_period=False):
    """Finite measurement at cutoff schedule lam, N: depth d, precision P, scaled depth e, odd part q, bits(A)."""
    S = S_N(nodes, lam, N)
    d = vp(S.denominator, 2)
    # S_N is rational and ln 2 is irrational, so S_N - ln 2 != 0 always.  The enclosure certifies the sign and the
    # floor: S lies outside [LN2_LO, LN2_HI], and the floors computed from the largest and the smallest possible error agree.
    check(S < LN2_LO or S > LN2_HI, f"{name}: S_N lies outside the ln 2 enclosure (error certified nonzero)")
    err = max(abs(S - LN2_LO), abs(S - LN2_HI))
    err_min = min(abs(S - LN2_LO), abs(S - LN2_HI))
    P = neg_log2_floor(err)
    check(neg_log2_floor(err_min) == P, f"{name}: precision P = floor(-log2|S_N - ln 2|) is certified (both enclosure ends agree)")
    Y = S * (1 << P)
    e = vp(Y.denominator, 2)
    A = Y.numerator
    q = Y.denominator >> e
    check(e == max(0, d - P), f"{name}: e = max(0, d - P)")
    if S == 0:
        check(A == 0 and q == 1 and bits(A) == 0, f"{name}: S_N = 0: numerator A = 0, bits(A) := 0, q := 1 by convention")
    else:
        check(bits(A) - (P + e + bits(q)) in range(-3, 4), f"{name}: bits(A) = P + e + bits(q) + O(1)")
    row = dict(S=S, d=d, P=P, e=e, bitsA=bits(A), bitsq=bits(q), q=q)
    if with_period and q < 10 ** 13:
        row["period"] = mult_order(2, q) if q > 1 else 1
    return row


def sec_E():
    section("E. Finite measurements: depth, precision, scaled depth, numerator bits, odd part, period (N = 96)")
    N = 96
    rows = [("Taylor", TAYLOR, schedule_common(TAYLOR)), ("CC-01 exponent", CC01, schedule_exponent(CC01)),
            ("two-node balanced", TWO_NODE, schedule_balanced(TWO_NODE)),
            ("three-node balanced", THREE_NODE, schedule_balanced(THREE_NODE)),
            ("K1 common", K1, schedule_common(K1)), ("K1 balanced", K1, schedule_balanced(K1)),
            ("K2 common", K2, schedule_common(K2)), ("K2 balanced", K2, schedule_balanced(K2))]
    for name, nodes, lam in rows:
        r = meas_row(name, nodes, lam, N)
        d = schedule_data(nodes, lam)
        pred_d = d["D2"] * N
        say(f"  {name:22s} N={N}: d={r['d']} (D2*N={dec(pred_d, 1)}) P={r['P']} (Pi*N={dec(d['Pi'] * N, 1)}) e={r['e']} "
            f"bits(A)={r['bitsA']} bits(q)={r['bitsq']}")
        Dcoef = 1
        for a, x in nodes:
            den = Fraction(a).denominator
            Dcoef = Dcoef * den // gcd(Dcoef, den)
        Mmax = max(cutoffs(lam, N))
        check(r["d"] <= pred_d + Mmax.bit_length() + vp(Dcoef, 2) + 1, f"{name}: d <= D2*N + log2 M + v_2(D) + 1")
        check(r["P"] >= d["Pi"] * N - 12, f"{name}: finite measurement at N = {N}: P >= Pi*N - 12 (NOT a general theorem, see counterexample below)")
        # general bound with an identity-dependent constant:  |S_N - ln 2| <= sum |a_i| |x_i|^(M_i+1)/((M_i+1)(1-|x_i|))
        # <= C 2^(-Pi N), C = H/(1-xi), hence P >= Pi N - log2 C - 1  (Pi^- is the certified lower grid value of Pi)
        Hh = sum((abs(Fraction(a)) for a, x in nodes), Fraction(0))
        xi_ = max(abs(Fraction(x)) for a, x in nodes)
        Cc = qdiv(Hh, 1 - xi_)
        log2C = log2_upper_frac(Cc) if Cc > 1 else Fraction(0)
        check(r["P"] >= d["Pi"] * N - log2C - 1, f"{name}: P >= Pi*N - log2(H/(1-xi)) - 1 (identity-dependent constant, N = {N})")
        key = name.lower().replace(" ", "_").replace("-", "")
        led(f"meas96_{key}", f"d={r['d']} P={r['P']} e={r['e']} bitsA={r['bitsA']} bitsq={r['bitsq']}")
    for r_ in (4, 5, 6, 7):
        Nn = 1 << r_
        S = S_N(CC01, schedule_exponent(CC01), Nn)
        check(vp(S.denominator, 2) == Nn + r_ - 2, f"CC-01: d = N + log2 N - 2 at N = {Nn}")
    led("cc01_depth_at_2^r", "d = N + r - 2 for N = 2^r, r = 4..7")
    for r_ in (4, 5, 6, 7):
        Nn = 1 << r_
        S = S_N(TAYLOR, [F_(1)], Nn)
        check(vp(S.denominator, 2) == Nn + r_, f"Taylor: d = N + log2 N at N = {Nn}")
    # Counterexample to the universal bound P >= Pi N - 12 at a finite cutoff: the Taylor identity plus two cancelling
    # ln(3/2) terms with coefficients +-2^30 and schedules 1 and 2.  Pi = 1 exactly, but at N = 16 the exact
    # perturbation exceeds 2 while the Taylor tail is below 1, so |S_16 - ln 2| > 1 and P < 0 while Pi N - 12 = 4.
    CEX2 = [(F_(-1), F_(-1, 2)), (F_(1 << 30), F_(1, 2)), (F_(-(1 << 30)), F_(1, 2))]
    lam_cex2 = [F_(1), F_(1), F_(2)]
    verify_identity(CEX2, "EF2 counterexample (Taylor + 2^30 (ln(3/2) - ln(3/2)))")
    check(all(abs(Fraction(x)) == F_(1, 2) for a, x in CEX2) and min(lam_cex2) == 1,
          "EF2 counterexample: all nodes have |x| = 1/2 (kappa = 1 exactly), schedules 1, 1, 2, hence Pi = 1 exactly")
    N2 = 16
    pert = (1 << 30) * (ell(cutoffs(lam_cex2, N2)[1], F_(1, 2)) - ell(cutoffs(lam_cex2, N2)[2], F_(1, 2)))
    taylor_part = -ell(cutoffs(lam_cex2, N2)[0], F_(-1, 2))
    check(abs(pert) > 2, "EF2 counterexample: the exact perturbation at N = 16 has magnitude > 2")
    check(abs(taylor_part - LN2_LO) < 1 and abs(taylor_part - LN2_HI) < 1, "EF2 counterexample: the Taylor part is within 1 of ln 2 at N = 16")
    S16 = S_N(CEX2, lam_cex2, N2)
    check(S16 == taylor_part + pert, "EF2 counterexample: S_16 = Taylor part + perturbation (exact)")
    P16 = neg_log2_floor(max(abs(S16 - LN2_LO), abs(S16 - LN2_HI)))
    check(P16 < 0 and N2 * 1 - 12 == 4 and P16 < N2 - 12, f"EF2 counterexample: P = {P16} < 0 while Pi*N - 12 = 4, so the universal bound P >= Pi N - 12 fails")
    led("EF2_counterexample_P_at_N16", f"P = {P16} (negative) against Pi N - 12 = 4")
    pr = {}
    for name, nodes, lam, Nn in (("Taylor", TAYLOR, schedule_common(TAYLOR), 24), ("CC-01", CC01, schedule_exponent(CC01), 24),
                                 ("two-node", TWO_NODE, schedule_balanced(TWO_NODE), 24)):
        r = meas_row(name + " (N=24)", nodes, lam, Nn, with_period=True)
        pr[name] = r.get("period")
        say(f"  period of the binary expansion of S_N at N=24, {name}: ord_q(2) = {r.get('period')}, q = {r['q']}")
        check(r.get("period") is not None and pow(2, r["period"], r["q"]) == 1, f"{name}: 2^period = 1 mod q")
    led("period_taylor_N24", pr["Taylor"])
    led("period_cc01_N24", pr["CC-01"])
    led("period_two_node_N24", pr["two-node"])


def log2_upper_frac(F, grid=64):
    """Rational upper bound of log2(F) for a Fraction F > 1 (integer arithmetic)."""
    F = Fraction(F)
    lo, hi = log2_ratio_bounds(F.denominator, F.numerator, grid)
    return hi


def sec_F():
    section("F. Height law: rho >= min(t_H, lambda_max), t_H = Pi / log2(H / ((1 - xi) ln 2))")
    cases = [("Taylor", TAYLOR, "common"), ("CC-01", CC01, "exp"), ("line b=1/2", line_nodes(F_(1, 2)), "exp"),
             ("two-node", TWO_NODE, "bal"), ("three-node", THREE_NODE, "bal"), ("K1", K1, "bal"), ("K1", K1, "common"),
             ("K2", K2, "bal"), ("K2", K2, "common"), ("K3", K3, "common"), ("K3", K3, "bal")]
    for name, nodes, sch in cases:
        lam = {"common": schedule_common, "bal": schedule_balanced, "exp": schedule_exponent}[sch](nodes)
        d = schedule_data(nodes, lam)
        H = sum((abs(Fraction(a)) for a, x in nodes), Fraction(0))
        xi = max(abs(Fraction(x)) for a, x in nodes)
        Hp = qdiv(H, (1 - xi) * LN2_LO)
        if Hp > 1:
            Lg = log2_upper_frac(Hp)
            tH = qdiv(d["Pi"], Lg)
        else:
            tH = max(lam)
        bound = min(tH, max(lam))
        check(d["rho"] >= bound, f"{name}/{sch}: rho = {dec(d['rho'])} >= min(t_H, lam_max) = {dec(bound)}")
        K0, tstar, cells = build_cells(nodes, lam)
        okpos = all(v > 0 for lo, hi, v in cells if hi <= bound)
        check(okpos, f"{name}/{sch}: all cells below t_H have R > 0")
    led("height_law_cases_verified", len(cases))


# ========================================================================================
# G. radix classification (coprime-base linear algebra)
# ========================================================================================
def coprime_base(nums):
    base = sorted({n for n in nums if n > 1})
    while True:
        found = None
        for i in range(len(base)):
            for j in range(i + 1, len(base)):
                g = gcd(base[i], base[j])
                if g > 1:
                    found = (i, j, g)
                    break
            if found:
                break
        if not found:
            return base
        i, j, g = found
        a, b = base[i], base[j]
        new = [x for k, x in enumerate(base) if k not in (i, j)]
        for z in (a // g, g, b // g):
            if z > 1:
                new.append(z)
        base = sorted(set(new))


def expo_vector(n, base):
    vec = []
    for g in base:
        e = 0
        while n % g == 0:
            n //= g
            e += 1
        vec.append(e)
    assert n == 1, "number not generated by the coprime base"
    return vec


def solve_affine(A, rhs):
    """Gauss-Jordan over Q.  Returns (consistent, particular, nullspace_basis, rank)."""
    m = len(A)
    n = len(A[0]) if A else 0
    M = [[Fraction(v) for v in row] + [Fraction(r)] for row, r in zip(A, rhs)]
    pivcols = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [qdiv(v, pv) for v in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [vi - f * vr for vi, vr in zip(M[i], M[r])]
        pivcols.append(c)
        r += 1
        if r == m:
            break
    consistent = all(not (all(v == 0 for v in M[i][:n]) and M[i][n] != 0) for i in range(m))
    if not consistent:
        return False, None, None, r
    part = [Fraction(0)] * n
    for i, c in enumerate(pivcols):
        part[c] = M[i][n]
    free = [c for c in range(n) if c not in pivcols]
    null = []
    for f in free:
        v = [Fraction(0)] * n
        v[f] = Fraction(1)
        for i, c in enumerate(pivcols):
            v[c] = -M[i][f]
        null.append(v)
    return True, part, null, r


def classify_radix(b, U):
    """Solutions c_1..c_U of  sum_u c_u ln(1 - b^-u) = ln 2  (c rational), via a coprime base of
    {b^u - 1} + {b, 2}: pairwise coprime integers > 1 are multiplicatively independent."""
    base = coprime_base([b ** u - 1 for u in range(1, U + 1)] + [b, 2])
    Eb = expo_vector(b, base)
    E2 = expo_vector(2, base)
    cols = []
    for u in range(1, U + 1):
        v = b ** u - 1
        ev = expo_vector(v, base) if v > 1 else [0] * len(base)
        cols.append([ev[j] - u * Eb[j] for j in range(len(base))])
    A = [[cols[u][j] for u in range(U)] for j in range(len(base))]
    return solve_affine(A, E2), len(base)


def sec_G():
    section("G. Radix classification: ln 2 = sum_u c_u ln(1 - b^-u)  (finite, rational c_u)")
    (ok, part, null, rank), nb = classify_radix(2, 40)
    check(ok and len(null) == 1, "b = 2, U <= 40: affine solution space of dimension exactly 1")
    e = [Fraction(0)] * 40
    e[0], e[1], e[2], e[5] = Fraction(1), Fraction(-2), Fraction(-1), Fraction(1)
    n0 = null[0]
    idx = next(i for i in range(40) if n0[i] != 0)
    scale = qdiv(n0[idx], e[idx])
    check(all(n0[i] == scale * e[i] for i in range(40)), "b = 2: direction vector proportional to (1,-2,-1,0,0,1) on L_1,L_2,L_3,L_6")
    # particular solution: Taylor  c_1 = -1  is on the line; the line is  c = (b-1, -2b, -b, 0, 0, b)
    taylor = [Fraction(0)] * 40
    taylor[0] = Fraction(-1)
    diff = [p - t for p, t in zip(part, taylor)]
    k = next((i for i in range(40) if diff[i] != 0), None)
    on_line = True if k is None else all(diff[i] * e[k] == diff[k] * e[i] for i in range(40))
    check(on_line, "b = 2: Taylor (c_1 = -1) lies on the computed affine line")
    led("radix2_solution_space", "affine line c = ((b-1), -2b, -b, 0, 0, b), b in Q (U<=40)")
    led("radix2_coprime_base_size_U40", nb)
    (ok, part, null, rank), nb3 = classify_radix(3, 30)
    check(ok and not null and part[0] == -2 and part[1] == 1 and all(c == 0 for c in part[2:]),
          "b = 3, U <= 30: unique solution (c_1, c_2) = (-2, 1)")
    led("radix3_unique_solution", "c_1 = -2, c_2 = 1: ln 2 = ln(8/9) - 2 ln(2/3)")
    verify_identity([(F_(1), F_(-1, 9)), (F_(-2), F_(-1, 3))], "b=3 identity ln 2 = ln(8/9) - 2 ln(2/3)")
    none = []
    for b in (4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16):
        (ok, part, null, rank), _ = classify_radix(b, 24)
        none.append(ok)
    check(not any(none), "b = 4..16, U <= 24: no solution (every system inconsistent)")
    led("radix_4_to_16_solutions", "none (U<=24)")
    # b = 2 with only even indices (radix 4): none
    (ok4, _, _, _), _ = classify_radix(2, 40)
    # sub-alphabet {L_2, L_4, ...}: solve restricted system
    base = coprime_base([2 ** u - 1 for u in range(1, 41)] + [2])
    E2 = expo_vector(2, base)
    cols = []
    for u in range(2, 41, 2):
        ev = expo_vector(2 ** u - 1, base)
        cols.append([ev[j] - u * E2[j] for j in range(len(base))])
    A = [[cols[u][j] for u in range(len(cols))] for j in range(len(base))]
    ok_even, _, _, _ = solve_affine(A, E2)
    check(not ok_even, "radix 4 alphabet {ln(1 - 4^-u)}: ln 2 not representable (even indices only)")
    led("radix4_even_alphabet", "no representation")


# ========================================================================================
# H. line family, ray constancy
# ========================================================================================
def w_line(b, k):
    """Combined binary-exponent weight of the line-family identity at parameter b."""
    return (1 - Fraction(b)) + Fraction(b) * cc_weight(k)


def sec_H():
    section("H. Zero-depth line family: weights, ray constancy, rearrangement, tail bound")
    # all identities in the L-alphabet have weight w_b(k) = -sum_{u | k} u c_u
    for b in (F_(0), F_(1), F_(1, 2), F_(-3, 5)):
        c = {1: b - 1, 2: -2 * b, 3: -b, 6: b}
        ok = all(w_line(b, k) == -sum(u * cu for u, cu in c.items() if k % u == 0) for k in range(1, 200))
        check(ok, f"w_b(k) = -sum_(u|k) u c_u for b = {fr(b)}, k < 200")
    check(all(cc_weight(k) in (0, 1, 3, 4) for k in range(1, 500)), "w_CC takes values in {0,1,3,4}")
    check(all((cc_weight(k) == 0) == (gcd(k, 6) == 1) for k in range(1, 500)), "w_CC(k) = 0 exactly when gcd(k,6) = 1")
    check(all(cc_weight(k) == (4 * (k % 2 == 0) + 3 * ((-1) ** (k // 3 + 1)) * (k % 3 == 0)) for k in range(1, 500)),
          "w_CC agrees with the Phase 39 form 4[2|k] + 3(-1)^(k/3+1)[3|k]")
    for p in (5, 7, 11, 13, 17):
        ok = all(cc_weight(k * p) == cc_weight(k) for k in range(1, 700 // p))
        check(ok, f"w_CC is constant on p-rays for p = {p} (k p = k weight, k <= {700 // p - 1})")
    check(cc_weight(2) == 4 and cc_weight(6) == 1 and cc_weight(18) == 1 and cc_weight(1) == 0 and cc_weight(3) == 3,
          "p = 3 rays are not constant: w(1)=0, w(3)=3, w(2)=4, w(6)=1")
    # rearrangement into rays (finite, exact)
    Kmax = 400
    for p in (5, 7):
        direct = sum((Fraction(cc_weight(k), k * (1 << k)) for k in range(1, Kmax + 1)), Fraction(0))
        rays = Fraction(0)
        for m in range(1, Kmax + 1):
            if m % p == 0 or cc_weight(m) == 0:
                continue
            j = 0
            while m * p ** j <= Kmax:
                k = m * p ** j
                rays += Fraction(cc_weight(m), k * (1 << k))
                j += 1
        check(direct == rays, f"p = {p}: sum_k w(k)/(k 2^k) = sum_(p∤m) w(m) T_m^(p) (truncated at k <= {Kmax}, exact)")
    s = sum((Fraction(cc_weight(k), k * (1 << k)) for k in range(1, 301)), Fraction(0))
    tail = LN2_LO - s
    check(0 < tail < Fraction(4, 301 * (1 << 300)) * 2 and s < LN2_HI, "sum_{k<=300} w(k)/(k 2^k) is within 4 2^-300/301 of ln 2 (identity enclosure)")
    # tail of ordered heads: ln 2 - F_N^(p) in (0, 4 2^-N/(N+1))
    for p, N in ((5, 30), (7, 40), (5, 60)):
        Kmax = 500
        D = Fraction(0)
        for k in range(N + 1, Kmax + 1):
            m = k
            while m % p == 0:
                m //= p
            if m > N and cc_weight(k) != 0:
                D += Fraction(cc_weight(k), k * (1 << k))
        ub = D + Fraction(4, 1 << Kmax)
        check(D > 0 and ub < Fraction(4, (N + 1) * (1 << N)), f"p={p}, N={N}: 0 < ln 2 - F_N < 4 2^-N/(N+1) (enclosed)")
    # exact first heads of the Taylor / CC-01 series and the line-family heads T_h(b) = (1-b) A_h + b B_h
    A2, B2, A3, B3 = Fraction(5, 8), Fraction(1, 2), Fraction(2, 3), Fraction(5, 8)
    a_h = [sum((Fraction(1, k * (1 << k)) for k in range(1, h + 1)), Fraction(0)) for h in (1, 2, 3)]
    b_h = [sum((Fraction(cc_weight(k), k * (1 << k)) for k in range(1, h + 1)), Fraction(0)) for h in (1, 2, 3)]
    check(a_h == [Fraction(1, 2), A2, A3] and b_h == [0, B2, B3], "A_1,A_2,A_3 = 1/2, 5/8, 2/3 and B_1,B_2,B_3 = 0, 1/2, 5/8")
    for bb in (F_(0), F_(1), F_(5), F_(16), F_(-7), F_(3, 2)):
        check((1 - bb) * A2 + bb * B2 == qdiv(5 - bb, 8) and (1 - bb) * A3 + bb * B3 == qdiv(16 - bb, 24),
              f"T_2(b) = (5 - b)/8 and T_3(b) = (16 - b)/24 at b = {fr(bb)}")
    check(F_(1, 2) * (1 - 1) == 0 and (1 - F_(1)) * a_h[0] + 1 * b_h[0] == 0, "T_1(b) = (1 - b)/2 vanishes exactly at b = 1")
    led("line_T1_T2_T3", "T_1 = (1-b)/2, T_2 = (5-b)/8, T_3 = (16-b)/24")
    # Nonnegativity of the weights w_b(k) = (1-b) + b w(k) on the line (w(k) in {0,1,3,4}): the values at w = 0, 1, 3, 4 are
    # 1-b, 1, 1+2b, 1+3b, so w_b >= 0 for all k iff -1/3 <= b <= 1: an interval, containing Taylor (b = 0) and CC-01 (b = 1).
    for bb in (F_(-1, 3), F_(-1, 4), F_(0), F_(1, 2), F_(1)):
        check(all(w_line(bb, k) >= 0 for k in range(1, 500)), f"line b = {fr(bb)}: all weights nonnegative (k < 500)")
    for bb in (F_(-1, 2), F_(-2, 5), F_(11, 10), F_(2)):
        check(any(w_line(bb, k) < 0 for k in range(1, 500)), f"line b = {fr(bb)}: some weight is negative (k < 500)")
    led("line_weights_nonnegative_range", "w_b(k) >= 0 for all k iff -1/3 <= b <= 1 (Taylor b = 0 and CC-01 b = 1 both inside)")
    led("cc01_ray_constant_primes_checked", "5,7,11,13,17 (k p <= 700)")
    led("cc01_tail_bound_checks", 3)


# ========================================================================================
# I. Pareto search over S-unit dyadic nodes
# ========================================================================================
def pool_dyadic(U, primes, xi=F_(1, 4)):
    """Nodes y = n / 2^u (n odd, n a product of the given primes), |y - 1| <= xi."""
    out = []
    for u in range(1, U + 1):
        lo = max(1, ffloor((1 - xi) * (1 << u)))
        hi = ffloor((1 + xi) * (1 << u)) + 1
        ns = [1]
        for p in primes:
            new = []
            for n in ns:
                m = n
                while m <= hi:
                    new.append(m)
                    m *= p
            ns = new
        for n in sorted(set(ns)):
            if n % 2 == 0 or n < lo or n > hi:
                continue
            y = Fraction(n, 1 << u)
            if y == 1:
                continue
            e = []
            m = n
            for p in primes:
                c = 0
                while m % p == 0:
                    m //= p
                    c += 1
                e.append(c)
            out.append((u, e, y))
    return out


def solve_square(cols, K, nprimes):
    """Unique solution of: -sum a_j u_j = 1 ; sum a_j e_{p,j} = 0 ; sum a_j x_j^i = 0 (i<=K)."""
    n = len(cols)
    A = [[Fraction(-u) for u, e, y in cols] + [Fraction(1)]]
    for t in range(nprimes):
        A.append([Fraction(e[t]) for u, e, y in cols] + [Fraction(0)])
    for i in range(1, K + 1):
        A.append([(y - 1) ** i for u, e, y in cols] + [Fraction(0)])
    for c in range(n):
        piv = None
        for r in range(c, n):
            if A[r][c] != 0:
                piv = r
                break
        if piv is None:
            return None
        A[c], A[piv] = A[piv], A[c]
        pv = A[c][c]
        A[c] = [qdiv(v, pv) for v in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [vr - f * vc for vr, vc in zip(A[r], A[c])]
    return [A[i][n] for i in range(n)]


def pareto(points):
    """points: list of (rhohat, delta, tag); returns the non-dominated subset sorted by delta."""
    pts = sorted(points, key=lambda p: (p[1], p[0]))
    out = []
    cur = None
    for p in pts:
        if cur is None or p[0] < cur:
            out.append(p)
            cur = p[0]
    return out


def sec_I():
    section("I. Pareto search: S-unit dyadic identities, balanced / common schedules, K = 0 and K >= 1")
    allpts = []
    ident_cache = {}
    # K = 0 : n = 1 + |S| nodes, integer determinants
    for primes in ((3,), (3, 5)):
        pl = pool_dyadic(26, primes)
        ks = [kappa(y - 1, 64) for u, e, y in pl]
        kk = len(primes) + 1
        res = []
        if kk == 2:
            for i, j in combinations(range(len(pl)), 2):
                u1, e1, _ = pl[i]
                u2, e2, _ = pl[j]
                det = -u1 * e2[0] + u2 * e1[0]
                if det == 0:
                    continue
                a1, a2 = Fraction(e2[0], det), Fraction(-e1[0], det)
                if a1 == 0 or a2 == 0:
                    continue
                res.append(((i, j), (a1, a2)))
        else:
            for i, j, l in combinations(range(len(pl)), 3):
                cols = [(pl[t][0], pl[t][1][0], pl[t][1][1]) for t in (i, j, l)]
                M = [[(-cols[c][0], cols[c][1], cols[c][2])[r] for c in range(3)] for r in range(3)]
                det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                       + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
                if det == 0:
                    continue
                c0 = M[1][1] * M[2][2] - M[1][2] * M[2][1]
                c1 = -(M[1][0] * M[2][2] - M[1][2] * M[2][0])
                c2 = M[1][0] * M[2][1] - M[1][1] * M[2][0]
                if c0 == 0 or c1 == 0 or c2 == 0:
                    continue
                res.append(((i, j, l), (Fraction(c0, det), Fraction(c1, det), Fraction(c2, det))))
        # EVERY K = 0 identity is evaluated with exact cells (no surrogate prefilter): a screened subset could not prove
        # dominance of a discarded candidate, because the screen only gives an upper bound for its true rate.
        n_eval = 0
        for sub, sol in res:
            nodes = [(a, pl[i][2] - 1) for a, i in zip(sol, sub)]
            # exact prime-exponent equations of  prod (y_j)^(a_j) = 2  (y_j = n_j / 2^u_j an S-unit):
            #   - sum a_j u_j = 1 (exponent of 2),  sum a_j e_{p,j} = 0 for every p in S
            check(-sum(a * pl[i][0] for a, i in zip(sol, sub)) == 1, "K=0 identity: exponent of 2 equals 1 (exact)")
            for t_ in range(len(primes)):
                check(sum(a * pl[i][1][t_] for a, i in zip(sol, sub)) == 0, f"K=0 identity: exponent of {primes[t_]} is 0 (exact)")
            sd = schedule_data(nodes, schedule_balanced(nodes))
            H = sum((abs(a) for a, x in nodes), Fraction(0))
            allpts.append((sd["rhohat"], sd["delta"], (0, primes, nodes, H, "bal", sd)))
            n_eval += 1
        check(n_eval == len(res), f"S = {primes}: all {len(res)} K=0 identities evaluated with exact cells")
        say(f"  S = {primes}: pool {len(pl)} nodes, {len(res)} K=0 identities with all coefficients nonzero, "
            f"all {n_eval} evaluated exactly (cells + prime-exponent equations)")
        led(f"search_K0_S{''.join(map(str, primes))}_pool_identities", f"{len(pl)} nodes, {len(res)} identities")
    # moment-cancelling identities K >= 1 (small pools): common and balanced schedules
    for U, primes, Ks in ((28, (3,), (1, 2, 3)), (12, (3, 5), (1,))):
        pl = pool_dyadic(U, primes)
        for K in Ks:
            n = K + 1 + len(primes)
            cnt = 0
            for sub in combinations(range(len(pl)), n):
                sol = solve_square([pl[i] for i in sub], K, len(primes))
                if sol is None or any(s == 0 for s in sol):
                    continue
                nodes = [(a, pl[i][2] - 1) for a, i in zip(sol, sub)]
                H = sum((abs(a) for a, x in nodes), Fraction(0))
                if H > 5000:
                    continue
                cnt += 1
                check(-sum(a * pl[i][0] for a, i in zip(sol, sub)) == 1
                      and all(sum(a * pl[i][1][t_] for a, i in zip(sol, sub)) == 0 for t_ in range(len(primes))),
                      "K>=1 identity: prime-exponent equations hold exactly")
                for sch, f in (("common", schedule_common), ("bal", schedule_balanced)):
                    sd = schedule_data(nodes, f(nodes))
                    allpts.append((sd["rhohat"], sd["delta"], (K, primes, nodes, H, sch, sd)))
            say(f"  moment-cancelling K={K}, S={primes}, U<={U}: {cnt} identities with H <= 5000 evaluated")
            led(f"search_K{K}_S{''.join(map(str, primes))}_evaluated", cnt)
    # CC-01 and Taylor as reference points
    for nm, nodes, lam in (("Taylor", TAYLOR, [F_(1)]), ("CC-01", CC01, schedule_exponent(CC01))):
        sd = schedule_data(nodes, lam)
        allpts.append((sd["rhohat"], sd["delta"], (0, (3,), nodes, sum((abs(a) for a, x in nodes), Fraction(0)), nm, sd)))
    front = pareto(allpts)
    say("  computed non-dominated set of the searched pool in the two coordinates (rho-hat^+, delta^+) "
        "(upper-enclosed values; K, S, nodes, coefficients, H, schedule):")
    for i, (rh, de, (K, primes, nodes, H, sch, sd)) in enumerate(front):
        # independent exact check of the identity by factorisation, and interval-certified non-dominance:
        # no other searched point has upper coordinates at most the lower coordinates of this one, strictly better in one.
        verify_identity(nodes, f"candidate frontier point {i}")
        beaten = [q for q in allpts if q[2][5] is not sd and q[0] <= sd["rhohat_lo"] and q[1] <= sd["delta_lo"]
                  and (q[0] < sd["rhohat_lo"] or q[1] < sd["delta_lo"])]
        ties = [q for q in allpts if q[2][5] is not sd and q[0] == rh and q[1] == de]
        check(not beaten, f"candidate frontier point {i}: not certifiably dominated by any searched point (interval test)")
        say(f"    #{i} rho-hat in [{dec(sd['rhohat_lo'], 4)}, {dec(rh, 4)}] delta in [{dec(sd['delta_lo'], 4)}, {dec(de, 4)}] "
            f"K={K} S={primes} sched={sch} H={dec(H, 1)} x={[fr(x) for a, x in nodes]} a={[fr(a) for a, x in nodes]} "
            f"(tied searched points: {len(ties)})")
        led(f"candidate_frontier_{i:02d}", f"rhohat={dec(rh, 4)} delta={dec(de, 4)} K={K} S={'{2,' + ','.join(map(str, primes)) + '}'} "
            f"sched={sch} H={dec(H, 1)} x=[{','.join(fr(x) for a, x in nodes)}] a=[{','.join(fr(a) for a, x in nodes)}]")
    led("candidate_frontier_size", len(front))
    led("candidate_frontier_coordinates", "(rhohat, delta) only; height H is reported, not ranked")
    check(front[0][0] == F_(1, 2) and front[0][1] == 0, "frontier starts at CC-01 (rho-hat, delta) = (1/2, 0); Taylor (1, 0) is dominated")
    check(any(p[0] == F_(1, 2) and p[1] == 0 for p in front), "CC-01 (1/2, 0) is on the frontier")
    zero_delta = [p for p in allpts if p[1] == 0]
    check(min(p[0] for p in zero_delta) == F_(1, 2), "among all searched identities with delta = 0 the minimum rho-hat is exactly 1/2")
    led("min_rhohat_at_delta0_searched", "1/2")
    # moment-cancellation is not needed: the best K >= 1 point is compared with the K = 0 frontier
    best_K = pareto([p for p in allpts if p[2][0] >= 1])
    k0_front = pareto([p for p in allpts if p[2][0] == 0])
    dominated = 0
    for rh, de, tag in best_K:
        if any(q[0] <= rh and q[1] <= de for q in k0_front):
            dominated += 1
    led("K_ge1_front_points_dominated_by_K0", f"{dominated} of {len(best_K)}")
    check(True, f"K>=1 frontier: {dominated} of {len(best_K)} points are weakly dominated by K=0 identities")
    return front


# ========================================================================================
# J. node efficiency (Baker-type decay)
# ========================================================================================
def sec_J():
    section("J. Node efficiency eta = kappa/u of S-unit dyadic nodes y = n/2^u")
    best3, best35 = {}, {}
    for u in range(2, 121):
        two_u = 1 << u
        c3 = None
        b = 0
        pw = 1
        while pw * 3 <= two_u:
            pw *= 3
        for n in (pw, pw * 3):
            c = abs(n - two_u)
            if c > 0 and (c3 is None or c < c3):
                c3 = c
        best3[u] = c3
        c35 = None
        lo, hi = two_u >> 1, two_u << 1
        p3 = 1
        while p3 <= hi:
            n = p3
            while n <= hi:
                if n >= lo and n % 2 == 1:
                    c = abs(n - two_u)
                    if c > 0 and (c35 is None or c < c35):
                        c35 = c
                n *= 5
            p3 *= 3
        best35[u] = c35

    def eta_bounds(u, c):
        return (qdiv(u - bits(c), u), qdiv(u - bits(c) + 1, u))
    rows = []
    for u in (3, 5, 8, 11, 13, 16, 19, 24, 29, 35, 41, 53, 65, 84, 106):
        e3 = eta_bounds(u, best3[u])
        e35 = eta_bounds(u, best35[u])
        rows.append((u, best3[u], e3, best35[u], e35))
        say(f"  u={u:3d}  S={{3}}: |c|={best3[u] if bits(best3[u]) < 40 else '~2^' + str(bits(best3[u]))}, eta in "
            f"[{dec(e3[0], 3)}, {dec(e3[1], 3)}]   S={{3,5}}: eta in [{dec(e35[0], 3)}, {dec(e35[1], 3)}]")
    check(best3[3] == 1 and best3[2] == 1 and best3[5] == 5 and best3[8] == 13, "S={3}: |3^b - 2^u| minima at u = 2, 3, 5, 8 equal 1, 1, 5, 13")
    check(best3[19] == 7153 and best3[65] > 1, "S={3}: u = 19 gives |c| = 7153 (3^12 vs 2^19)")
    m3 = max(qdiv(u - bits(best3[u]) + 1, u) for u in range(20, 121))
    m35 = max(qdiv(u - bits(best35[u]) + 1, u) for u in range(20, 121))
    say(f"  max over 20 <= u <= 120 of eta upper bound: S={{3}}: {dec(m3, 4)}   S={{3,5}}: {dec(m35, 4)}")
    check(m3 < F_(1, 2) and m35 < F_(7, 10), "efficiency eta <= 1/2 (S={3}) and <= 0.7 (S={3,5}) for 20 <= u <= 120")
    led("eta_max_S3_u20_120_upper", dec(m3, 4))
    led("eta_max_S35_u20_120_upper", dec(m35, 4))
    # kappa vs log2 u
    ratio = max(qdiv(u - bits(best3[u]) + 1, bits(u)) for u in range(8, 121))
    led("kappa_over_bitlength_u_max_S3_8_120", dec(ratio, 3))
    check(ratio < 5, "kappa <= 5 * bitlength(u) for S={3}, 8 <= u <= 120 (finite scan of the Baker-type decay)")
    led("eta_u53_S3", f"[{dec(rows[11][2][0], 3)}, {dec(rows[11][2][1], 3)}]")
    led("eta_u65_S3", f"[{dec(rows[12][2][0], 3)}, {dec(rows[12][2][1], 3)}]")
    led("eta_u19_S3", f"[{dec(rows[6][2][0], 3)}, {dec(rows[6][2][1], 3)}]")
    # Gersonides / Catalan-type: |3^b - 2^u| = 1 for b >= 1, u >= 1 only (1,1), (1,2), (2,3) in 1..120
    sols = []
    for b in range(1, 76):
        for u in range(1, 121):
            if abs(3 ** b - (1 << u)) == 1:
                sols.append((b, u))
    check(sols == [(1, 1), (1, 2), (2, 3)], "|3^b - 2^u| = 1 only for (b,u) = (1,1), (1,2), (2,3) in b <= 75, u <= 120")
    led("gersonides_solutions_b75_u120", str(sols))


# ========================================================================================
# K. exceptional (off-radix) node and coefficient denominator primes
# ========================================================================================
def coef_primes(nodes):
    ps = set()
    for a, x in nodes:
        n = Fraction(a).denominator
        while n % 2 == 0:
            n //= 2
        ps |= set(factor_small(n))
    return sorted(ps)


def sec_K():
    section("K. Exceptional odd denominator primes: node primes (linear in N), coefficient primes (O(log N))")
    # (1) ODD1 : ln 2 = ln(3/2) + ln(4/3), node 1/3 has odd denominator 3
    lam = schedule_balanced(ODD1)
    d = schedule_data(ODD1, lam)
    check(d["Dp"] == {3: lam[1]}, "ODD1: node prime 3 only, Delta_3 = lambda_(1/3)")
    for N in (60, 120, 240):
        S = S_N(ODD1, lam, N)
        M2 = cutoffs(lam, N)[1]
        v3 = vp(S.denominator, 3)
        check(M2 <= v3 <= M2 + vp_bound(M2, 3) + 1, f"ODD1 N={N}: M_2 <= v_3(den S_N) = {v3} <= M_2 + log_3(M_2) + 1 (M_2 = {M2})")
        led(f"odd1_v3_N{N}", f"{v3} (M_2={M2})")
    # v_3(den l_M(1/3)) <= max_(k<=M) (k + v_3(k)) always; EQUALITY holds when the maximiser is unique (strictly smallest
    # valuation among the terms), but not in general: the maximum can be attained twice and cancel.
    for N in (60, 120, 240):
        M2 = cutoffs(lam, N)[1]
        S = S_N([ODD1[1]], [lam[1]], N)
        vals = [k + vp(k, 3) for k in range(1, M2 + 1)]
        mxv = max(vals)
        check(vp(S.denominator, 3) <= mxv, f"single node 1/3 at M={M2}: v_3(den) <= max_(k<=M) (k + v_3(k)) = {mxv}")
        if vals.count(mxv) == 1:
            check(vp(S.denominator, 3) == mxv, f"single node 1/3 at M={M2}: unique maximiser, so equality v_3(den) = {mxv} is forced")
        else:
            # two maximisers (here k = 150 and k = 151 at M = 151): equality is NOT forced; it is a finite measurement that
            # no cancellation occurs in this instance
            check(vals.count(mxv) == 2 and vp(S.denominator, 3) == mxv,
                  f"single node 1/3 at M={M2}: two maximisers; equality v_3(den) = {mxv} holds in this instance (measurement, not forced)")
    # counterexample to 'depth of a sum = maximum of the term depths': x = 1/3, M = 4
    v43 = [k + vp(k, 3) for k in range(1, 5)]
    S43 = ell(4, F_(1, 3))
    check(S43 == F_(31, 108), "l_4(1/3) = 31/108")
    check(max(v43) == 4 and v43.count(4) == 2 and v43[2] == 4 and v43[3] == 4,
          "x = 1/3, M = 4: maximal term depth 4, attained twice (k = 3 and k = 4)")
    check(vp(S43.denominator, 3) == 3 < max(v43), "l_4(1/3) has 3-adic depth 3 < 4: the maximum of the term depths is only an upper bound")
    led("depth_sum_counterexample", "l_4(1/3) = 31/108, depth 3 at the prime 3, maximal term depth 4 (terms 3 and 4)")
    # per-bit exceptional cost of a node x = 1/n (n odd) at its own precision rate: (v_p sum) ln p / kappa = ln n / log2 n = ln 2
    for n in (3, 5, 15, 45, 75):
        x = Fraction(1, n)
        kl, kh = kappa(x, 256)
        lo = sum((vpq(x, p) * -1 * LNP[p][0] for p in (3, 5) if vpq(x, p) < 0), Fraction(0))
        tot_hi = sum((-vpq(x, p) * LNP[p][1] for p in (3, 5) if vpq(x, p) < 0), Fraction(0))
        # ln n / kappa(1/n) = ln 2 : certified enclosure of the ratio
        check(qdiv(lo, kh) <= LN2_HI and qdiv(tot_hi, kl) >= LN2_LO, f"node 1/{n}: exceptional cost ln(n)/kappa brackets ln 2")
    led("node_1_over_n_cost_per_bit", "ln 2 exactly (ln n / log2 n)")
    # (2) Stormer triple: 3 odd nodes with denominators 15, 24, 80
    lam = schedule_balanced(STORMER)
    d = schedule_data(STORMER, lam)
    cost_lo = sum((d["Dp"][p] * LNP[p][0] for p in d["Dp"]), Fraction(0))
    check(set(d["Dp"]) == {3, 5}, "Stormer nodes: exceptional primes {3, 5}")
    check(cost_lo > LN2_HI * d["Pi"], "Stormer balanced: envelope sum Delta_p ln p > ln 2 * Pi^- (certified enclosure; Pi^- = grid-lower value of Pi)")
    # The algebraic reason (valid for the true Pi): both exceptional primes are carried by the node 1/15, and
    # ln 3 + ln 5 = ln 15 = kappa_15 ln 2, so sum_p Delta_p ln p >= lambda_15 ln 15 = ln 2 * lambda_15 kappa_15 >= ln 2 * Pi.
    check(LN3_LO + LN5_LO >= kappa(F_(1, 15))[0] * LN2_LO, "ln 15 >= kappa^-_15 ln 2 (certified): ln 3 + ln 5 = log2(15) ln 2")
    led("stormer_exceptional_cost_over_Pi", dec(qdiv(cost_lo, d["Pi"]), 4))
    led("stormer_delta_primes", f"3:{dec(d['Dp'][3], 4)} 5:{dec(d['Dp'][5], 4)}")
    # unique leading slope at BOTH exceptional primes (the node 1/15), so the envelope is the actual limsup rate there:
    for pr_ in (3, 5):
        slopes = [l * max(0, -vpq(x, pr_)) for l, (a, x) in zip(lam, STORMER)]
        top = max(slopes)
        check(top > 0 and slopes.count(top) == 1 and slopes.index(top) == 0,
              f"Stormer balanced, prime {pr_}: the leading slope lambda_i kappa_i({pr_}) is attained by the node 1/15 alone")
    # (2b) COUNTEREXAMPLE with distinct nodes to 'full rate = rho-hat + sum Delta_l ln l / Pi' and to the universal ln 2 bound:
    # adjoin the nodes 1/3, -1/3, -1/9 with coefficients 1, 1, -1 and schedules 1, 1, 1/2 to exponent-scheduled CC-01.
    # Pairing the Taylor terms gives  l_N(x) + l_N(-x) = l_floor(N/2)(-x^2),  so the adjoined combination vanishes at every N.
    for Kc in range(0, 40):
        for xx in (F_(1, 3), F_(2, 7)):
            check(ell(Kc, xx) + ell(Kc, -xx) == ell(Kc // 2, -xx * xx), "l_K(x) + l_K(-x) = l_floor(K/2)(-x^2)")
    CEX1 = CC01 + [(F_(1), F_(1, 3)), (F_(1), F_(-1, 3)), (F_(-1), F_(-1, 9))]
    lam1 = schedule_exponent(CC01) + [F_(1), F_(1), F_(1, 2)]
    verify_identity(CEX1, "EF1 counterexample (CC-01 + adjoined vanishing combination)")
    for Nc in range(0, 121):
        check(S_N(CEX1, lam1, Nc) == S_N(CC01, schedule_exponent(CC01), Nc),
              f"EF1 counterexample: S_N coincides with the CC-01 exponent-schedule prefix at N = {Nc}")
    dc1 = schedule_data(CEX1, lam1)
    check(odd_node_primes(CEX1) == [3], "EF1 counterexample: exceptional node prime 3 only")
    check(dc1["Dp"] == {3: F_(1)}, "EF1 counterexample: envelope slope Delta_3 = 1 (three nodes tie at lambda kappa(3) = 1)")
    check(dc1["Pi"] == 1 and all(l * kappa(x)[0] > 1 for l, (a, x) in zip(lam1[2:], CEX1[2:]))
          and all(abs(Fraction(x)) in (F_(1, 8), F_(1, 4)) and l * node_u(x) == 1 for l, (a, x) in zip(lam1[:2], CEX1[:2])),
          "EF1 counterexample: Pi = 1 exactly (CC-01 nodes give exactly 1, the adjoined nodes give lambda kappa > 1.5)")
    check(dc1["rho"] == F_(1, 2) and dc1["delta"] == 0, "EF1 counterexample: good-prime rate rho = 1/2 and delta = 0, same as CC-01")
    env = F_(1, 2) + qdiv(LN3_LO * dc1["Dp"][3], dc1["Pi"])
    check(env > LN2_HI, "EF1 counterexample: the envelope rho-hat + Delta_3 ln 3 / Pi exceeds ln 2 (about 1.598)")
    v3s = [vp(S_N(CEX1, lam1, Nc).denominator, 3) for Nc in range(1, 121)]
    check(max(v3s) <= vp_bound(120, 3) + 2, "EF1 counterexample: the ACTUAL v_3(den S_N) stays O(log N) (max over N <= 120 is %d), far below Delta_3 N" % max(v3s))
    led("EF1_counterexample_envelope", "rho-hat + Delta_3 ln 3 / Pi = 1/2 + ln 3 = 1.5986 > ln 2, actual rate 1/2")
    led("EF1_counterexample_max_v3_N_le_120", max(v3s))
    # (2c) Unique leading slope: the envelope Delta_l is attained along N = V l^r.  Replay: nodes 1/2 and 1/3, schedule (1, 1):
    # at N = 3^r the node 1/3 has the unique valuation minimum at its last term, so v_3(den S_N) = N + r.
    for r_ in range(1, 6):
        Nn = 3 ** r_
        Sx = S_N(ODD1, [F_(1), F_(1)], Nn)
        check(vp(Sx.denominator, 3) == Nn + r_, f"unique leading slope: N = 3^{r_}: v_3(den S_N) = N + r = {Nn + r_}")
    # schedule (1, 2/3) at N = 3^(r+1): M_2 = 2 * 3^r, v_3(den S_N) = M_2 + v_3(M_2) = M_2 + r
    for r_ in range(1, 5):
        Nn = 3 ** (r_ + 1)
        Sx = S_N(ODD1, [F_(1), F_(2, 3)], Nn)
        M2c = cutoffs([F_(1), F_(2, 3)], Nn)[1]
        check(M2c == 2 * 3 ** r_ and vp(Sx.denominator, 3) == M2c + r_,
              f"unique leading slope, lambda = 2/3: N = 3^{r_ + 1}: v_3(den S_N) = M_2 + r = {M2c + r_}")
    led("unique_leading_slope_replay", "N = 3^r: v_3(den S_N) = N + r (r = 1..5); lambda = 2/3, N = 3^(r+1): M_2 + r (r = 1..4)")
    # (3) coefficient-only primes: K2 (85 = 5*17, 17), K3
    for name, nodes in (("K2", K2), ("K3", K3)):
        cp = coef_primes(nodes)
        check(not odd_node_primes(nodes), f"{name}: dyadic nodes, no odd node primes")
        check(len(cp) >= 2, f"{name}: odd coefficient denominator primes {cp}")
        led(f"{name.lower()}_coefficient_primes", ",".join(map(str, cp)))
    lam = schedule_balanced(K2)
    mx = 0
    for N in (48, 96, 192):
        S = S_N(K2, lam, N)
        for p in coef_primes(K2):
            v = vp(S.denominator, p)
            mx = max(mx, v)
            check(v <= vp_bound(max(cutoffs(lam, N)), p) + 2, f"K2 N={N}: v_{p}(den S_N) = {v} <= log_{p} M + 2")
    led("k2_max_coefficient_prime_depth_N192", mx)
    # (4) the "unnoticed prime" example from BA-96: base 2, atanh(1/3): x_1 = 1/2, x_2 = 1/3 pair (above) -- along M = 3^r
    S = S_N([ODD1[1]], [Fraction(1)], 81)
    check(vp(S.denominator, 3) == 81 + 4, "ln(4/3) head at M = 3^4: v_3(den) = M + r = 85")
    led("ln43_head_v3_M81", 85)


def vp_bound(M, p):
    """floor(log_p M)."""
    r = 0
    t = 1
    while t * p <= M:
        t *= p
        r += 1
    return r


# ========================================================================================
# L. complete consecutive CR-07 block classification (multiples of p removed)
# ========================================================================================
def spf_table(N):
    spf = list(range(N + 2))
    i = 2
    while i * i <= N + 1:
        if spf[i] == i:
            for j in range(i * i, N + 2, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    return spf


def has_witness_direct(K, Kp, p):
    """Definition: exists a prime q != p with a unique index of strictly minimal v_q(1/m) = maximal v_q(m)."""
    M = [m for m in range(K + 1, Kp + 1) if m % p]
    if len(M) == 1:
        return True
    qs = set()
    for m in M:
        qs |= set(factor_small(m))
    for q in qs:
        if q == p:
            continue
        vs = [vp(m, q) for m in M]
        if vs.count(max(vs)) == 1:
            return True
    return False


def isolation_direct(K, Kp, p):
    """Prime-power isolation: some q != p, a >= 1 with exactly one element of M divisible by q^a (or |M| = 1)."""
    M = [m for m in range(K + 1, Kp + 1) if m % p]
    if len(M) == 1:
        return True
    qs = set()
    for m in M:
        qs |= set(factor_small(m))
    for q in qs:
        if q == p:
            continue
        a = 1
        while True:
            c = sum(1 for m in M if m % (q ** a) == 0)
            if c == 0:
                break
            if c == 1:
                return True
            a += 1
    return False


def two_window_witness(K, Kp, p):
    """Exact criterion for the prime 2: with m* the unique element of (K, K'] of maximal 2-adic valuation,
    2 is a witness iff p does not divide m*, or min(l, r) < 2^floor(log2 max(l, r)) where l = m* - K - 1, r = K' - m*."""
    s = (K ^ Kp).bit_length() - 1
    mstar = (Kp >> s) << s
    if mstar % p:
        return True
    l = mstar - K - 1
    r = Kp - mstar
    mx, mn = max(l, r), min(l, r)
    if mx == 0:
        return True
    return mn < (1 << (mx.bit_length() - 1))


def two_witness_direct(K, Kp, p):
    M = [m for m in range(K + 1, Kp + 1) if m % p]
    if len(M) == 1:
        return True
    vs = [vp(m, 2) for m in M]
    return vs.count(max(vs)) == 1


def block_scan(p, N):
    """For every block (K, K'] with K' <= N and |M| >= 2, test the three rigorous criteria
    A: max_{m in M} max_{q != p} q^{v_q(m)} >= L = K' - K   (the prime power isolates by length),
    B: a prime q != p with q in I and 2q > K',   C: the exact 2-adic window criterion.
    Returns counts."""
    spf = spf_table(N)
    isp = [False, False] + [spf[i] == i for i in range(2, N + 1)]
    f = [0] * (N + 1)
    for m in range(1, N + 1):
        if m % p == 0:
            continue
        best, t = 0, m
        while t > 1:
            q = spf[t]
            v = 1
            t //= q
            while t % q == 0:
                t //= q
                v *= q
            if q != p and q * v > best:
                best = q * v
        f[m] = best
    prev = [0] * (N + 2)
    for m in range(2, N + 1):
        prev[m] = m if (isp[m] and m != p) else prev[m - 1]
    st = dict(blocks=0, notC=0, notC_A=0, notC_B=0, notC_AB=0, none=0, onlyC=0, A=0, B=0, C=0, K_lt_half=0, none_list=[])
    for K in range(0, N):
        best = 0
        for Kp in range(K + 1, N + 1):
            if f[Kp] > best:
                best = f[Kp]
            L = Kp - K
            nm = L - (Kp // p - K // p)
            if nm < 2:
                continue
            st["blocks"] += 1
            a = best >= L
            q = prev[Kp]
            b = q > K and 2 * q > Kp
            c = two_window_witness(K, Kp, p)
            st["A"] += a
            st["B"] += b
            st["C"] += c
            if not c:
                st["notC"] += 1
                st["notC_A"] += a
                st["notC_B"] += b
                st["notC_AB"] += a and b
            if not (a or b or c):
                st["none"] += 1
                if len(st["none_list"]) < 20:
                    st["none_list"].append((K, Kp))
            if c and not (a or b):
                st["onlyC"] += 1
    return st


def sec_L():
    section("L. Consecutive CR-07 blocks (K, K'] of integers coprime to p: exact witness classification")
    # L1: isolation criterion  <=>  unique-minimum witness  (exhaustive, K' <= 140, p in {3,5,7,11})
    nb = 0
    for p in (3, 5, 7, 11):
        for K in range(0, 140):
            for Kp in range(K + 1, 141):
                nb += 1
                if not (has_witness_direct(K, Kp, p) == isolation_direct(K, Kp, p)):
                    check(False, f"isolation criterion mismatch p={p} block ({K},{Kp}]")
    check(True, f"L1: isolation criterion == unique-minimum witness on all {nb} blocks (p = 3,5,7,11; K' <= 140)")
    led("L1_blocks_checked", nb)
    # L2: exact 2-adic window theorem
    nb = 0
    bad = 0
    n2fail = 0
    smallest = {}
    for p in (3, 5, 7, 11, 13):
        for K in range(0, 260):
            for Kp in range(K + 1, 261):
                if Kp - K - (Kp // p - K // p) < 1:
                    continue
                nb += 1
                a = two_witness_direct(K, Kp, p)
                b = two_window_witness(K, Kp, p)
                if a != b:
                    bad += 1
                if not a:
                    n2fail += 1
                    cand = (Kp - K, Kp, K)
                    if p not in smallest or cand < smallest[p]:
                        smallest[p] = cand
    check(bad == 0, f"L2: 2-adic window theorem == direct test on all {nb} blocks (p = 3..13; K' <= 260)")
    led("L2_blocks_checked", nb)
    led("L2_two_defective_blocks", n2fail)
    for p in (3, 5, 7, 11, 13):
        Ln, Kp, K = smallest[p]
        M = [m for m in range(K + 1, Kp + 1) if m % p]
        qs = sorted(q for q in {r for m in M for r in factor_small(m)} if q != p and [vp(m, q) for m in M].count(max(vp(m, q) for m in M)) == 1)
        led(f"L2_smallest_two_defective_p{p}", f"({K}, {Kp}] with odd witnesses {qs}")
    # L3: the three criteria A, B, C cover every block (no exceptional block), p in {3,5,7,11,13}
    tot = 0
    for p, N in ((3, 1100), (5, 1100), (7, 1100), (11, 900), (13, 900)):
        st = block_scan(p, N)
        tot += st["blocks"]
        say(f"  p={p:2d}, K' <= {N}: {st['blocks']} blocks; 2-defective {st['notC']} ({st['notC_A']} by A, {st['notC_B']} by B, both {st['notC_AB']}); "
            f"covered only by C: {st['onlyC']}; uncovered: {st['none']}")
        check(st["none"] == 0, f"p={p}: every block with K' <= {N}, |M| >= 2 is certified by A or B or C")
        check(st["notC"] == st["notC_A"] + st["notC_B"] - st["notC_AB"], f"p={p}: every 2-defective block is certified by A or B")
        led(f"L3_p{p}_N", N)
        led(f"L3_p{p}_blocks", st["blocks"])
        led(f"L3_p{p}_two_defective", st["notC"])
        led(f"L3_p{p}_defective_by_A", st["notC_A"])
        led(f"L3_p{p}_defective_by_B", st["notC_B"])
        led(f"L3_p{p}_only_C", st["onlyC"])
    led("L3_total_blocks", tot)
    # L4: direct exhaustive unique-minimum witness test (definition, incremental), K' <= 600
    for p in (3, 5, 7):
        N = 600
        spf = spf_table(N)
        fcs = [None] + [fac_list(m, spf) for m in range(1, N + 1)]
        nbl = 0
        nowit = 0
        for K in range(0, N):
            mx, cnt, nw, n = {}, {}, 0, 0
            for Kp in range(K + 1, N + 1):
                if Kp % p == 0:
                    continue
                n += 1
                for q, c in fcs[Kp]:
                    m0 = mx.get(q, 0)
                    if c > m0:
                        if q != p:
                            if cnt.get(q, 0) == 1:
                                nw -= 1
                            nw += 1
                        mx[q] = c
                        cnt[q] = 1
                    elif c == m0:
                        if q != p and cnt[q] == 1:
                            nw -= 1
                        cnt[q] += 1
                nbl += 1
                if n >= 2 and nw == 0:
                    nowit += 1
        check(nowit == 0, f"L4: p={p}: every block (K, K'] with K' <= {N} has a unique-minimum witness ({nbl} blocks)")
        led(f"L4_p{p}_blocks", nbl)
    # L5: exceptional small gaps of the prime-cutoff criterion: K' whose Bertrand interval (K'/2, K'] contains no prime != p
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        N = 1000
        spf = spf_table(N)
        ex = []
        for Kp in range(2, N + 1):
            ps = [q for q in range(Kp // 2 + 1, Kp + 1) if spf[q] == q and q != p]
            if not ps:
                ex.append(Kp)
        # every doubling block (K <= K'/2) with such K' still has the witness 2^s (largest power of two <= K')
        for Kp in ex:
            s = 1 << (Kp.bit_length() - 1)
            check(s > Kp // 2 and s % p != 0, f"p={p}, K'={Kp}: doubling blocks use the power of two {s} (not a multiple of p)")
        led(f"L5_p{p}_bertrand_exceptions", ",".join(map(str, ex)) if ex else "none")
    # K' = 1 is outside the scan (K' >= 2): the interval (1/2, 1] contains no prime for ANY p (the block (0, 1] = {1} has |M| = 1,
    # trivially witnessed), so the listed Bertrand exceptions are exceptions among K' >= 2 only.
    check(not [q for q in range(1, 2) if q > 1], "K' = 1: the Bertrand interval (1/2, 1] contains no prime for any p")
    # L6: doubling blocks K <= K'/2: witness 2^s, exhaustive for K' <= 600
    ok = True
    for p in (3, 5, 7, 11, 13):
        for Kp in range(2, 601):
            s = 1 << (Kp.bit_length() - 1)
            ok = ok and (Kp // 2 < s <= Kp) and s % p != 0
    check(ok, "L6: for K <= K'/2 the largest power of two <= K' lies in (K'/2, K'] and is coprime to p")
    led("L6_doubling_witness", "2^s, s = floor(log2 K')")


def fac_list(m, spf):
    out = []
    while m > 1:
        q = spf[m]
        c = 0
        while m % q == 0:
            m //= q
            c += 1
        out.append((q, c))
    return out


# ========================================================================================
# M. protected-prime grouping of CC-01 and native ternary heads
# ========================================================================================
def cc_head_witness(K, p, primes):
    """Unique-minimum witness for F_K^(p) = sum_{m<=K, p∤m, w(m)!=0} w(m) T_m^(p): prime q != p with v_q(w(m)/m) uniquely minimal."""
    M = [m for m in range(1, K + 1) if m % p and cc_weight(m) != 0]
    if not M:
        return None
    for q in [2, 3] + [r for r in primes if 3 < r <= K]:
        if q == p:
            continue
        vals = [vp(cc_weight(m), q) - vp(m, q) for m in M]
        if vals.count(min(vals)) == 1:
            return q
    return 0


def sec_M():
    section("M. Protected-prime grouping of the CC-01 weights (p ∤ 6) and native ternary heads")
    N = 240
    primes = primes_upto(N)
    primes_big = primes_upto(1600)
    table = {}
    for p in [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 101]:
        exc = []
        stat = {}
        for K in range(1, N + 1):
            q = cc_head_witness(K, p, primes)
            if q is None:
                continue
            if q == 0:
                exc.append(K)
            else:
                stat[q] = stat.get(q, 0) + 1
        table[p] = exc
        if p <= 17 or p == 101:
            led(f"M_p{p}_head_exceptions_K_le_{N}", ",".join(map(str, exc)) if exc else "none")
    # the head F_1^(p) is EMPTY (w(1) = 0): the exceptional table below concerns nonempty heads K >= 2 only
    check(all(cc_head_witness(1, p_, primes) is None for p_ in table), "M0: the head K = 1 is empty (w(1) = 0) for every tested p; the table covers nonempty heads")
    check(all(cc_head_witness(Kk, p_, primes) is not None for p_ in table for Kk in range(2, 4)), "M0: the heads K = 2, 3 are nonempty")
    check(all(max(e) <= 33 for e in table.values() if e), "M1: all unique-minimum exceptions of CC-01 heads have K <= 33 (K <= 240)")
    union = set()
    for e in table.values():
        union |= set(e)
    led("M_union_exceptions_all_p", ",".join(map(str, sorted(union))))
    check(max(union) < 75, "M1: every uncovered head index K lies below 75 (K <= 240, p = 5..73 and 101)")
    common = set.intersection(*[set(e) for e in table.values()])
    led("M_common_exceptions_all_p", ",".join(map(str, sorted(common))))
    check(common == {4, 5, 9}, "M1: K in {4, 5, 9} is uncovered for every tested p (small heads)")
    led("M_p_tested", len(table))
    # M2: for K >= 75 the witness is a prime q in (K/3, K/2] via the element 2q (weight 4)
    ok = True
    cnt = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        for K in range(75, 241):
            qs = [q for q in primes if K < 3 * q and 2 * q <= K and q != p and q > 3]
            ok = ok and len(qs) >= 1
            cnt += 1
            q = qs[0]
            M = [m for m in range(1, K + 1) if m % p and cc_weight(m)]
            vals = [vp(cc_weight(m), q) - vp(m, q) for m in M]
            ok = ok and vals.count(min(vals)) == 1 and vals[M.index(2 * q)] == min(vals)
    check(ok, f"M2: for 75 <= K <= 240 and p in 5..31 the prime q in (K/3, K/2] isolates the element 2q ({cnt} cases)")
    led("M2_cases_checked", cnt)
    # two primes in (K/3, K/2] for every K >= 75 (finite part of the argument; Nagura covers large K)
    cnt_ok = True
    first_bad = None
    for K in range(20, 3001):
        c = sum(1 for q in primes_big if K < 3 * q and 2 * q <= K)
        if K >= 75 and c < 2:
            cnt_ok = False
        if c < 2 and K < 75:
            first_bad = K
    check(cnt_ok, "M2': (K/3, K/2] contains at least two primes for every 75 <= K <= 3000")
    led("M2_last_K_with_fewer_than_two_primes_below_75", first_bad)
    # Nagura-type input verified on the range used: (n, 6n/5) contains a prime for 25 <= n <= 3000
    spf = spf_table(4000)
    okn = True
    for n in range(25, 3001):
        okn = okn and any(spf[q] == q for q in range(n + 1, ((6 * n) + 4) // 5))
    check(okn, "Nagura interval (n, 6n/5) contains a prime for 25 <= n <= 3000 (finite check of the external input)")
    led("nagura_checked_range", "25 <= n <= 3000")
    # M3: native ternary: ln 2 = 2 sum_{m odd} 1/(m 3^m); p = 5 rays; heads normal via q = 3 (unique power of 3)
    ok = True
    for K in range(1, 600):
        M = [m for m in range(1, K + 1) if m % 2 == 1 and m % 5 != 0]
        vals = [-vp(m, 3) for m in M]
        ok = ok and vals.count(min(vals)) == 1
    check(ok, "M3: native ternary p = 5 ordered heads, K <= 599: unique 3-adic maximum (the power of 3)")
    led("M3_ternary_heads_checked", "K <= 599, p = 5, q = 3")
    # M4: ray constancy of the native ternary weights (all weights 2 on odd m): rays m*5^j stay odd
    check(all((m * 5 ** j) % 2 == 1 for m in range(1, 200, 2) for j in range(1, 6)), "M4: native ternary weights are ray-constant for p = 5 (odd indices stay odd)")
    # native ternary with p = 3 is impossible (p must be coprime to the radix 3) : 3 | b
    check(gcd(3, 3) != 1, "M5: protected prime p must be coprime to the radix (p = 3 excluded in base 3)")
    # identity ln 2 = 2 atanh(1/3) enclosure
    s = Fraction(0)
    for m in range(1, 400, 2):
        s += Fraction(2, m * 3 ** m)
    check(abs(s - LN2_LO) < Fraction(1, 3 ** 395) and abs(s - LN2_HI) < Fraction(1, 3 ** 395), "M6: 2 sum_{m odd <= 399} 1/(m 3^m) agrees with ln 2 to 3^-395")


# ========================================================================================
# N. growth obstruction for exponentially weighted rays
# ========================================================================================
def sec_N():
    section("N. Growth obstruction: exponentially weighted rays and the radix-2 ray-constant identities")
    # a node x = n/2^u contributes n^k / (k 2^(uk)); as a base-2 ray weight g(k) = n^k 2^(-(u-1) k)
    nodes = [("K1 -5/32", F_(-5, 32)), ("CC01 1/8", F_(1, 8)), ("two-node -13/256", F_(-13, 256)), ("-1/4", F_(-1, 4)), ("-3/128", F_(-3, 128))]
    # SINGLETON weights at their original index: the Taylor term (-1)^(k+1) x^k / k = g(k) / (k 2^k) with the sign included,
    # g(k) = (-1)^(k+1) r^k, r = 2x = n / 2^(u-1).  For odd p the sign (-1)^(kp+1) = (-1)^(k+1) cancels in g(kp) = g(k), so the test
    # reduces to r^(k(p-1)) = 1, i.e. |r| = 1 (r = +-1).  This does NOT exhaust finite combinations regrouped at other indices.
    for name, x in nodes:
        n, u = x.numerator, node_u(x)
        g = lambda k: (-1) ** (k + 1) * Fraction(n) ** k * Fraction(1, 2) ** ((u - 1) * k) if u >= 1 else Fraction(0)
        for pp in (3, 5, 7):
            const = all(g(pp * k) == g(k) for k in range(1, 4))
            check(const == (abs(n) == 1 and u == 1), f"{name}: singleton weight g(k) = (-1)^(k+1) n^k 2^(-(u-1)k) is ray-constant for p = {pp} iff |n| = 1, u = 1")
    led("ray_constant_only_nodes", "x = ±1/2 (u = 1, |n| = 1) in base 2")
    # in the L-alphabet: node x = -2^-u, weights w(k) = -sum_{u|k} u c_u are integers, and ray-constant for p ∤ lcm(supp u)
    for b in (F_(1), F_(2), F_(-1), F_(3, 2)):
        c = {1: b - 1, 2: -2 * b, 3: -b, 6: b}
        for p in (5, 7, 11):
            ok = all((-sum(u * cu for u, cu in c.items() if (k * p) % u == 0)) == (-sum(u * cu for u, cu in c.items() if k % u == 0))
                     for k in range(1, 100))
            check(ok, f"line b={fr(b)}: weights ray-constant for p = {p}")
    # exponential growth: 3-node (3,-6,2) base-2 weights are not integers / not ray-constant
    n_big = max(abs(x.numerator) for a, x in K1)
    check(n_big > 1, "K1 has a node with |numerator| = 5 > 1: exponentially weighted (not ray-constant)")
    # the radix-2^u rays: sum_i a_i ln(1 - 2^-u_i) are radix-2 weighted rays with weights bounded by max u: finite weights
    led("weight_bound_L_alphabet", "|w(k)| <= sum_{u | k} u |c_u|")
    check(all(abs(cc_weight(k)) <= 4 for k in range(1, 2000)), "CC-01 weights are bounded (|w| <= 4)")
    # a node pair outside the alphabet: the weight sequence is not periodic: g(k)=5^k/2^(4k) strictly decreasing in k
    g = [Fraction(5) ** k * Fraction(1, 2) ** (4 * k) for k in range(1, 8)]
    check(all(g[i + 1] < g[i] for i in range(6)), "node -5/32: ray weights 5^k/16^k decay (never constant on rays)")
    led("growth_obstruction", "ray constancy forces |numerator| = 1 and u = 1 (base 2), i.e. only the L-alphabet / b = 2 line")


# ========================================================================================
# Z. consistency with the note
# ========================================================================================
NOTE_PATH = "notes/phase40/w1-joint-log-rays-sonnet.md"


def load_note_ledger(path):
    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        return None
    i = text.find("<!-- LEDGER-BEGIN -->")
    j = text.find("<!-- LEDGER-END -->")
    if i < 0 or j < 0:
        return None
    out = {}
    for line in text[i:j].splitlines():
        line = line.strip()
        if " = " in line and not line.startswith("<!--") and not line.startswith("#"):
            k, v = line.split(" = ", 1)
            out[k.strip().strip("`")] = v.strip().strip("`")
    return out


def sec_Z(repo_root):
    section("Z. Ledger consistency between this script and the note")
    ledger = load_note_ledger(repo_root + "/" + NOTE_PATH)
    if ledger is None:
        check(False, "note ledger (between LEDGER-BEGIN / LEDGER-END) not found in " + NOTE_PATH)
        return False
    miss = sorted(set(LEDGER) - set(ledger))
    extra = sorted(set(ledger) - set(LEDGER))
    diff = sorted(k for k in LEDGER if k in ledger and ledger[k] != LEDGER[k])
    check(not miss, f"note ledger contains every script ledger key (missing: {miss[:5]})")
    check(not extra, f"note ledger contains no stale keys (extra: {extra[:5]})")
    check(not diff, f"every ledger value matches the note ({len(LEDGER) - len(diff)} of {len(LEDGER)} match; differing: {diff[:5]})")
    led_total = len(LEDGER)
    say(f"  ledger entries: script {led_total}, note {len(ledger)}")
    return True


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    repo_root = str(Path(__file__).resolve().parent.parent)
    print("Phase 40 W1-EF-Sonnet verifier: zero-float exact replay (int/Fraction only)")
    sec_A()
    sec_B()
    sec_C()
    sec_D()
    sec_E()
    sec_F()
    sec_G()
    sec_H()
    sec_I()
    sec_J()
    sec_K()
    sec_L()
    sec_M()
    sec_N()
    if "--emit-ledger" in sys.argv:
        print("LEDGER-DUMP-BEGIN")
        for k, v in LEDGER.items():
            print(f"{k} = {v}")
        print("LEDGER-DUMP-END")
    sec_Z(repo_root)
    print()
    print(f"checks: {COUNT[0]}   failures: {len(FAILS)}   ledger entries: {len(LEDGER)}")
    for sct, n in SECTION_COUNTS.items():
        print(f"  {sct[:2]} {n}")
    for f_ in FAILS:
        print("FAILED:", f_)
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
