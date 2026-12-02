#!/usr/bin/env python3
"""Phase 40 / Wave I / Tracks G & H (Sonnet): exact verifier for notes/phase40/w1-packets-information-sonnet.md.

Standard library only.  Exact arithmetic only (int and Fraction): no floating point, no true
division, no math/random/decimal.  Section 0 is an internal AST audit of this very file that rejects
float/complex literals, float()/complex()/eval()/exec()/compile()/__import__(), true division,
negative constant exponents, forbidden imports, and any call to open() other than its own single
read of __file__.

Scope of the audit: it is script-local.  It does NOT cover the transitive standard-library import
closure; in particular fractions.py contains floating-point constants and mixed-number fallback paths
(and math/_decimal are in the closure).  The proofs here only exercise int/Fraction operands, which
never reach those paths, but that is an observation about this run and not part of the audit.

Every printed check is a FINITE computation for the stated finite sample.  Nothing here certifies a
dimension, an entropy rate, or the normality of any real number; the asymptotic statements of the
note are paper proofs (or external inputs) and are only *illustrated* here.  Cross-model review is not
independent human peer review.

Each section name matches the note:  N natural cyclotomic resets (Thm 3.1), A defect reduction
(Thm 2.1-2.3), B b-adic / delay-lattice defects, D positional barrier and phase denominators,
H rank criterion for joint normality of ray tuples, P deficit polymatroid and greedy, M multiscale
digit-set barrier census, U unique-minimum gap, X universality example.

Run:  python -B scripts/phase40_packets_information_sonnet.py
"""
import ast
import itertools
import sys
from fractions import Fraction

COUNT = {"exact": 0}
KEYS = []


def ok(cond, msg):
    COUNT["exact"] += 1
    if not cond:
        print("FAIL: %s" % msg)
        sys.exit(1)


def banner(s):
    print("\n== %s ==" % s)


def key(name, value):
    KEYS.append((name, value))
    print("KEY %s = %s" % (name, value))


# --------------------------------------------------------------------------------------------
# 0. AST audit
# --------------------------------------------------------------------------------------------

def audit_source():
    banner("0. AST audit")
    src = open(__file__, encoding="utf-8").read()
    tree = ast.parse(src)
    bad = []
    opens = 0
    forbidden_calls = ("float", "complex", "eval", "exec", "compile", "__import__", "input",
                       "breakpoint", "exit", "quit")
    forbidden_imports = ("math", "cmath", "random", "decimal", "numpy", "scipy", "statistics", "os",
                         "subprocess", "socket", "shutil", "pickle", "ctypes", "importlib", "urllib")
    allowed_imports = ("ast", "itertools", "sys", "fractions")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append("float/complex literal line %d" % node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                bad.append("forbidden call %s line %d" % (node.func.id, node.lineno))
            if node.func.id == "open":
                opens += 1
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr in ("system", "popen", "run", "check_output", "Popen", "urlopen"):
                bad.append("forbidden attribute call %s line %d" % (node.func.attr, node.lineno))
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.ImportFrom):
                names = [node.module or ""]
            else:
                names = [a.name for a in node.names]
            for nm in names:
                root = nm.split(".")[0]
                if root in forbidden_imports or root not in allowed_imports:
                    bad.append("import %s line %d" % (nm, node.lineno))
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad.append("true division line %d" % node.lineno)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            bad.append("true division (augassign) line %d" % node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            r = node.right
            if isinstance(r, ast.UnaryOp) and isinstance(r.op, ast.USub):
                bad.append("negative exponent line %d" % node.lineno)
    if opens != 1:
        bad.append("open() used %d times (exactly one self-read allowed)" % opens)
    ok(not bad, "AST audit: %s" % bad)
    print("AST audit passed (script-local; the transitive stdlib closure, e.g. fractions.py's float fallbacks, is NOT audited): "
          "no float/complex literal, no float()/eval()/exec(), no '/', no forbidden import, exactly one open() (self-read)")


# --------------------------------------------------------------------------------------------
# exact utilities (int / Fraction only)
# --------------------------------------------------------------------------------------------

def finv(f):
    f = Fraction(f)
    return Fraction(f.denominator, f.numerator)


def floor_frac(x):
    x = Fraction(x)
    return x.numerator // x.denominator


def frac_part(x):
    x = Fraction(x)
    return x - floor_frac(x)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def lcm(a, b):
    return a // gcd(a, b) * b


def val(n, p):
    n = abs(n)
    ok(n != 0, "val of zero")
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def vfrac(x, p):
    x = Fraction(x)
    return val(x.numerator, p) - val(x.denominator, p)


def primes_upto(n):
    sieve = [True] * (n + 1)
    out = []
    for i in range(2, n + 1):
        if sieve[i]:
            out.append(i)
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return out


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def order_mod(b, n):
    ok(gcd(b, n) == 1, "order needs coprime")
    t, x = 1, b % n
    while x != 1:
        x = (x * b) % n
        t += 1
    return t


def euler_phi(n):
    r, m, q = n, n, 2
    while q * q <= m:
        if m % q == 0:
            while m % q == 0:
                m //= q
            r -= r // q
        q += 1
    if m > 1:
        r -= r // m
    return r


def bit_length(n):
    return abs(n).bit_length()


def digits_frac(x, b, n):
    """First n base-b digits of frac(x) (floor convention), x a Fraction."""
    t = frac_part(x)
    out = []
    for _ in range(n):
        t *= b
        d = floor_frac(t)
        out.append(d)
        t -= d
    return out


# polynomials over Z (low degree first)

def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def pdiv_monic(num, den):
    """Exact division of integer polynomials, den monic; returns (quotient, remainder)."""
    num = list(num)
    q = [0] * max(1, len(num) - len(den) + 1)
    while len(num) >= len(den):
        c = num[-1]
        k = len(num) - len(den)
        q[k] = c
        for i, y in enumerate(den):
            num[k + i] -= c * y
        num.pop()
    while num and num[-1] == 0:
        num.pop()
    return q, num


_CYC = {}


def cyclotomic(d):
    if d in _CYC:
        return _CYC[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            num, r = pdiv_monic(num, cyclotomic(e))
            ok(not r, "cyclotomic division")
    while num and num[-1] == 0:
        num.pop()
    _CYC[d] = num
    return num


def zeta_vectors(phi, maxm):
    """x^m mod Phi (monic integer): list of integer vectors of length deg(Phi)."""
    ph = len(phi) - 1
    cur = [0] * ph
    cur[0] = 1
    out = [list(cur)]
    for _ in range(maxm):
        nxt = [0] + cur[:-1]
        top = cur[-1]
        if top:
            for i in range(ph):
                nxt[i] -= top * phi[i]
        cur = nxt
        out.append(list(cur))
    return out


def rank_Q(rows):
    M = [[Fraction(x) for x in r] for r in rows]
    if not M:
        return 0
    ncol = len(M[0])
    rk = 0
    for c in range(ncol):
        piv = None
        for r in range(rk, len(M)):
            if M[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = finv(M[rk][c])
        M[rk] = [x * pv for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[rk])]
        rk += 1
        if rk == len(M):
            break
    return rk


# --------------------------------------------------------------------------------------------
# cyclotomic ray machinery (CR-01 notation)
# --------------------------------------------------------------------------------------------

def jm(m, p, u):
    j = 0
    while m * p ** (j + 1) <= u:
        j += 1
    return j


def Pu_vector(coefs, p, u, zv):
    """P_u(zeta_d) as a vector in Q^{phi(d)}; coefs: dict m -> a_m (int/Fraction)."""
    ph = len(zv[0])
    vec = [Fraction(0)] * ph
    for m, a in coefs.items():
        c = Fraction(Fraction(a), m * p ** jm(m, p, u))
        zm = zv[m]
        vec = [v + c * z for v, z in zip(vec, zm)]
    return vec


def cyclotomic_zeros(coefs, b, p):
    """All u in [S,pS) with Phi_d | P_u, S = max M (CR-01 criterion)."""
    d = order_mod(b, p)
    phi = cyclotomic(d)
    S = max(coefs)
    zv = zeta_vectors(phi, S)
    return [u for u in range(S, p * S) if not any(Pu_vector(coefs, p, u, zv))]


def ray_prefix(coefs, b, p, N):
    """Exact sum_{m in M} a_m sum_{j: m p^j <= N} 1/(m p^j b^{m p^j})."""
    tot = Fraction(0)
    for m, a in coefs.items():
        j = 0
        while m * p ** j <= N:
            n = m * p ** j
            tot += Fraction(Fraction(a), n * b ** n)
            j += 1
    return tot


def packet_sum(coefs, b, p, u, k):
    """Scaled packet sum Pi_k = sum_m a_m b^{u p^k - n_m}/n_m, n_m = m p^{j_m(u)+k}, packet (u p^{k-1}, u p^k]."""
    E = u * p ** k
    tot = Fraction(0)
    for m, a in coefs.items():
        n = m * p ** (jm(m, p, u) + k)
        ok(E - p ** 0 * 0 >= n and n * p > E, "packet position")
        tot += Fraction(Fraction(a) * b ** (E - n), n)
    return tot


def packet0_sum(coefs, b, p, u):
    """Initial block: all positions m p^j <= u, scaled to E = u."""
    tot = Fraction(0)
    for m, a in coefs.items():
        for j in range(jm(m, p, u) + 1):
            n = m * p ** j
            tot += Fraction(Fraction(a) * b ** (u - n), n)
    return tot


# ============================================================================================
# Section N: natural cyclotomic resets (Theorem 3.1)
# ============================================================================================

def section_N():
    banner("N. natural cyclotomic resets (Thm 3.1) -- exact packet integrality and bounded denominators")
    b, p = 2, 3
    cases = [
        ("T1+2T2", {1: 1, 2: 2}, 2),
        ("T1+(2/3)T2", {1: 1, 2: Fraction(2, 3)}, 3),
        ("3T1+2T2", {1: 3, 2: 2}, 3),
    ]
    # unimodular completions used by the joint-dimension bounds (Thm 5.2)
    ok(3 * 1 - 2 * 1 == 1 and 1 * 1 - 2 * 0 == 1, "det[[3,2],[1,1]] = det[[1,2],[0,1]] = 1")
    # CR-02 reproduction: exceptional a for T_1 + a T_2 is exactly {2, 2/3} (search over a small rational grid)
    exceptional = []
    for num in range(-12, 13):
        for den in range(1, 13):
            a = Fraction(num, den)
            if a.denominator != den:
                continue
            if a == 0:
                continue
            if cyclotomic_zeros({1: 1, 2: a}, b, p):
                exceptional.append(a)
    ok(sorted(exceptional) == [Fraction(2, 3), Fraction(2)], "CR-02 exceptional set %s" % exceptional)
    print("CR-02 reproduced: exceptional rational a (|num|<=12, den<=12) for T_1+aT_2, b=2, p=3: %s"
          % [str(a) for a in sorted(exceptional)])
    key("CR02_exceptional", "{2/3,2}")

    for name, coefs, ustar in cases:
        zs = cyclotomic_zeros(coefs, b, p)
        ok(ustar in zs, "%s: Phi_2 | P_u at u=%d (zeros %s)" % (name, ustar, zs))
        S = max(coefs)
        cs = [m * p ** jm(m, p, ustar) for m in coefs]
        cmin = min(cs)
        # prefix identity and integrality
        K = 6
        init = packet0_sum(coefs, b, p, ustar)
        tot = init * finv(b ** ustar)
        denoms = []
        for k in range(1, K + 1):
            Pk = packet_sum(coefs, b, p, ustar, k)
            tot += Pk * finv(b ** (ustar * p ** k))
            denoms.append(Pk.denominator)
        ok(tot == ray_prefix(coefs, b, p, ustar * p ** K), "%s: prefix identity" % name)
        # bounded denominators (Thm 3.1): Q0 = p^{max(J'-1,0)} * lcm of non-p parts of den(a_m/c_m)
        Jp = 0
        other = 1
        for m, a in coefs.items():
            cm = Fraction(Fraction(a), m * p ** jm(m, p, ustar))
            Jp = max(Jp, -vfrac(cm, p))
            dd = cm.denominator
            while dd % p == 0:
                dd //= p
            other = lcm(other, dd)
        Q0 = p ** max(Jp - 1, 0) * other
        for k in range(1, K + 1):
            Pk = packet_sum(coefs, b, p, ustar, k)
            ok((Pk * Q0).denominator == 1, "%s: Q0*Pi_%d integral (Q0=%d)" % (name, k, Q0))
        print("%s: u*=%d, c_min=%d, Q0=%d; Q0*Pi_k integral for k=1..%d; den(Pi_k)=%s"
              % (name, ustar, cmin, Q0, K, denoms))
        # free-digit support and densities
        pc = p * (ustar - cmin)
        d_up = Fraction(pc, (p - 1) * ustar)
        d_lo = Fraction(ustar - cmin, (p - 1) * cmin)
        print("%s: Dim_FS <= %s, dim_FS <= %s" % (name, d_up, d_lo))
        key("%s_DimUB" % name, d_up)
        key("%s_dimUB" % name, d_lo)
        # exact density sequence at the end of free blocks and at the block starts
        for k in range(1, 8):
            tot_free = sum((ustar - cmin) * p ** i for i in range(0, k + 1))
            dens_end = Fraction(tot_free, ustar * p ** k)
            closed = Fraction((ustar - cmin) * (p ** (k + 1) - 1), (p - 1) * ustar * p ** k)
            ok(dens_end == closed, "density closed form")
            ok(d_up - dens_end == Fraction(ustar - cmin, (p - 1) * ustar * p ** k), "density error term")
        # actual bit lengths of the integer parts (floor convention) vs predicted free interval
        worst = -10 ** 9
        for k in range(1, K + 1):
            Pk = packet_sum(coefs, b, p, ustar, k)
            Nk = floor_frac(Pk)
            ok(Nk >= 0, "N_k >= 0")
            predicted = ustar * p ** k - cmin * p ** k
            worst = max(worst, bit_length(Nk) - predicted)
        print("%s: max over k<=%d of (bit_length(N_k) - (u p^k - c_min p^k)) = %d" % (name, K, worst))
        ok(worst <= 3, "C_0 bound")
        key("%s_bitslack" % name, worst)

    # LTE / valuations behind T1+2T2
    for k in range(0, 13):
        ok(vfrac(Fraction(2 ** (3 ** k) + 1, 1), 3) == k + 1, "LTE v_3(2^{3^k}+1)")
    print("LTE: v_3(2^(3^k)+1) = k+1 for k=0..12; hence N_k=(2^(3^k)+1)/3^k is an integer")

    # natural unit-coefficient combination T_20 + T_28 + T_35 (Phase 38 flag: non-normal)
    coefs = {20: 1, 28: 1, 35: 1}
    zs = cyclotomic_zeros(coefs, b, p)
    ok(len(zs) > 0, "T20+T28+T35 has a cyclotomic zero")
    ustar = zs[0]
    cs = [m * p ** jm(m, p, ustar) for m in coefs]
    cmin = min(cs)
    key("T20_28_35_zeros", zs)
    key("T20_28_35_u", ustar)
    key("T20_28_35_cmin", cmin)
    d_up = Fraction(p * (ustar - cmin), (p - 1) * ustar)
    d_lo = Fraction(ustar - cmin, (p - 1) * cmin)
    ok(d_up < 1, "Dim bound < 1")
    key("T20_28_35_DimUB", d_up)
    key("T20_28_35_dimUB", d_lo)
    init = packet0_sum(coefs, b, p, ustar)
    tot = init * finv(b ** ustar)
    K = 3
    for k in range(1, K + 1):
        tot += packet_sum(coefs, b, p, ustar, k) * finv(b ** (ustar * p ** k))
    ok(tot == ray_prefix(coefs, b, p, ustar * p ** K), "T20+T28+T35 prefix identity")
    Jp = 0
    other = 1
    for m, a in coefs.items():
        cm = Fraction(Fraction(a), m * p ** jm(m, p, ustar))
        Jp = max(Jp, -vfrac(cm, p))
        dd = cm.denominator
        while dd % p == 0:
            dd //= p
        other = lcm(other, dd)
    Q0 = p ** max(Jp - 1, 0) * other
    for k in range(1, K + 1):
        ok((packet_sum(coefs, b, p, ustar, k) * Q0).denominator == 1, "T20+T28+T35 Q0*Pi_k integral")
    key("T20_28_35_Q0", Q0)
    print("T20+T28+T35 (unit coefficients, b=2, p=3): cyclotomic zeros u in %s; u*=%d, c_min=%d, Q0=%d; "
          "Dim_FS <= %s, dim_FS <= %s" % (zs, ustar, cmin, Q0, d_up, d_lo))

    # GH7: the support statement of Cor 3.3 holds only after a finite initial prefix (positions <= u).
    pre = {}
    for name, cf, ustar_ in cases[1:]:
        pre[name] = ray_prefix(cf, b, p, 3)
    ok(pre["T1+(2/3)T2"] == Fraction(5, 8) and pre["3T1+2T2"] == Fraction(15, 8),
       "prefix through position 3: 5/8 and 15/8")
    key("GH7_prefix_through_3", "T1+(2/3)T2: 5/8 ; 3T1+2T2: 15/8")
    print("prefix through position 3 (initial block, u=3): T1+(2/3)T2 -> %s, 3T1+2T2 -> %s (finite prefix exception to the support formula)"
          % (pre["T1+(2/3)T2"], pre["3T1+2T2"]))
    for name, cf, ustar_ in cases:
        cs_ = [m * p ** jm(m, p, ustar_) for m in cf]
        cmin_ = min(cs_)
        K_ = 6
        Ntop = ustar_ * p ** K_
        V = ray_prefix(cf, b, p, Ntop)
        W = V * 2 ** Ntop
        ok(W.denominator == 1, "%s: prefix to u p^K is dyadic" % name)
        Mint = W.numerator % (2 ** Ntop)          # fractional part of the prefix
        bits = format(Mint, "b").zfill(Ntop)
        inS = [False] * (Ntop + 1)
        for k in range(1, K_ + 1):
            for pos in range(cmin_ * p ** k + 1, ustar_ * p ** k + 1):
                inS[pos] = True
        outside = [i + 1 for i, ch in enumerate(bits) if ch == "1" and not inS[i + 1]]
        ok(all(i <= ustar_ for i in outside), "%s: ones outside S only in the initial block (positions <= u): %s" % (name, outside))
        print("%s: prefix of length %d: ones outside S=U_{k>=1}(c_min p^k, u p^k] lie only at positions %s (<= u=%d)"
              % (name, Ntop, outside, ustar_))
        key("%s_ones_outside_S" % name, outside)
    # GH3: the prime-to-p part of den(Pi_k) divides the LCM of the coefficient denominators, not the denominator of their sum
    b4, p3 = 4, 3
    cf = {1: Fraction(1, 5), 2: Fraction(-2, 5)}
    ok(2 in cyclotomic_zeros(cf, b4, p3), "b=4,p=3: Phi_1 | P_2")
    ok(cf[1] + cf[2] * finv(2) == 0, "sum of a_m/c_m is zero (c = (1,2))")
    Qlcm = 5
    for k in range(1, 7):
        Pk = packet_sum(cf, b4, p3, 2, k)
        ok(Pk.denominator % 5 == 0 and (Pk * Qlcm).denominator == 1,
           "b=4,p=3,u=2: den(Pi_%d) divisible by 5 although sum a_m/c_m = 0; lcm-formula Q0=5 works" % k)
    print("GH3 counterexample b=4,p=3,u=2, coefficients (1/5, -2/5): sum a_m/c_m = 0 but 5 | den(Pi_k) for k=1..6; Q0 = lcm = 5 gives Q0 Pi_k integral")
    key("GH3_lcm_example", "b=4,p=3,u=2,a=(1/5,-2/5): den(Pi_k) divisible by 5, k<=6")

    # dichotomy table for other (b,p): is there ANY zero for two-term combos T_1 + a T_2 (small a)?
    table = []
    for (bb, pp) in [(2, 3), (2, 5), (2, 7), (3, 5), (3, 7), (5, 3), (4, 3), (7, 3)]:
        if gcd(bb, pp) != 1:
            continue
        hit = 0
        for num in range(-9, 10):
            for den in range(1, 10):
                a = Fraction(num, den)
                if a == 0 or a.denominator != den:
                    continue
                if cyclotomic_zeros({1: 1, 2: a}, bb, pp):
                    hit += 1
        d = order_mod(bb, pp)
        table.append((bb, pp, d, euler_phi(d), hit))
    print("two-term zeros T_1+aT_2 (a in grid |num|<=9, den<=9): (b,p,d,phi(d),#zero a) = %s" % table)
    for (bb, pp, d, ph, hit) in table:
        if ph == 1:
            ok(hit > 0, "phi(d)=1 has zeros")
        else:
            ok(hit == 0, "phi(d)>=2: no a with P_u(zeta)=0 for two terms of Q-independent zeta^1, zeta^2 values")
    key("two_term_zero_table", table)


# ============================================================================================
# Section N2: lower bound lemma for T_1 + 2 T_2 (equidistribution of windows over a full period)
# ============================================================================================

def section_N2():
    banner("N2. T_1+2T_2: free blocks = digits of 3^{-k}; window equidistribution over a full period")
    b, p = 2, 3
    worst_dev = Fraction(0)
    for k in range(2, 8):
        M = p ** k
        t = 2 * p ** (k - 1)
        ph = euler_phi(M)
        ok(ph == t, "phi(3^k)=2*3^(k-1)")
        # 2 is a primitive root mod 3^k: residues 2^j, 0<=j<t are exactly the units
        seen = set()
        x = 1
        for j in range(t):
            seen.add(x)
            x = (x * 2) % M
        ok(len(seen) == t and all(v % 3 != 0 for v in seen), "2 primitive root mod 3^%d" % k)
        ok(x == 1, "2^t = 1 mod 3^k")
        ok(pow(2, t // 2, M) == M - 1, "2^(t/2) = -1 mod 3^k")
        # digits of 1/3^k
        r = 1
        dig = []
        for _ in range(M):
            r *= 2
            dig.append(r // M)
            r %= M
        Nk = (2 ** M + 1) // M
        ok(M * Nk == 2 ** M + 1, "N_k integer")
        base = Nk - 1
        bits = format(base, "b").zfill(M)
        ok(bits == "".join(str(d) for d in dig), "floor(2^M/3^k) = first M digits of 3^-k")
        # carry disturbance of the +1 is confined to the trailing run of ones
        full = format(Nk, "b").zfill(M)
        diff = [i for i in range(M) if full[i] != bits[i]]
        ok(len(diff) > 0 and diff[0] >= t, "carry stays beyond first period (first changed offset %d >= t=%d)" % (diff[0], t))
        # window counts over starts j in [0, t-L] : digits j+1..j+L of 3^{-k}
        for L in range(1, 7):
            counts = {}
            for j in range(0, t - L + 1):
                w = 0
                for i in range(L):
                    w = 2 * w + dig[j + i]
                counts[w] = counts.get(w, 0) + 1
            # expected: number of units u in [ceil(w*M/2^L), ceil((w+1)*M/2^L)) shifted window; check equality for full period
            # use the exact full-period statement: starts j in [0,t) with wrap-around
            full_counts = {}
            for j in range(t):
                w = 0
                for i in range(L):
                    w = 2 * w + dig[(j + i) % t]
                full_counts[w] = full_counts.get(w, 0) + 1
            for w in range(2 ** L):
                lo = -((-w * M) // (2 ** L))
                hi = -((-(w + 1) * M) // (2 ** L))
                units = sum(1 for v in range(lo, hi) if v % 3 != 0)
                ok(full_counts.get(w, 0) == units, "full-period window count equals unit count k=%d L=%d w=%d" % (k, L, w))
                dev = abs(Fraction(units) - Fraction(2 * M, 3 * 2 ** L))
                worst_dev = max(worst_dev, dev)
    ok(worst_dev <= 2, "unit-count deviation <= 2")
    print("full-period window counts of 3^{-k} (k=2..7, L=1..6) equal the exact unit counts; max |count-(2/3)3^k/2^L| = %s"
          % worst_dev)
    key("N2_max_unit_dev", worst_dev)

    # exact block structure of z = T1 + 2 T2: digits vanish outside S' = union (3^k, 2*3^k]
    K = 6
    coefs = {1: 1, 2: 2}
    Ntop = 2 * 3 ** K
    V = ray_prefix(coefs, b, p, Ntop)
    ok(V * 2 ** Ntop == (V * 2 ** Ntop).numerator, "prefix is dyadic")
    Mint = V.numerator * (2 ** Ntop // V.denominator)
    ok(Fraction(Mint, 2 ** Ntop) == V, "prefix = integer / 2^N")
    bits = format(Mint, "b").zfill(Ntop)
    inS = [False] * (Ntop + 1)
    for k in range(0, K + 1):
        for pos in range(3 ** k + 1, 2 * 3 ** k + 1):
            inS[pos] = True
    outside_ones = [i + 1 for i, ch in enumerate(bits) if ch == "1" and not inS[i + 1]]
    ok(outside_ones == [] or all(i <= 2 for i in outside_ones), "ones outside S' only in the first positions: %s" % outside_ones[:5])
    ones = sum(1 for ch in bits if ch == "1")
    print("prefix of T1+2T2 to position %d: all binary ones lie in S'=U(3^k,2*3^k] (exceptions %s); #ones = %d"
          % (Ntop, outside_ones, ones))
    key("N2_outside_ones", len(outside_ones))
    # support densities
    dens = []
    for Kk in range(1, 9):
        end = 2 * 3 ** Kk
        cnt = sum(3 ** k for k in range(0, Kk + 1))
        dens.append(Fraction(cnt, end))
    ok(all(dens[i] < Fraction(3, 4) for i in range(len(dens))), "density < 3/4")
    ok(Fraction(3, 4) - dens[-1] < Fraction(1, 3 ** 8), "density approaches 3/4")
    lowd = Fraction(sum(3 ** k for k in range(0, 8)), 3 ** 8)
    ok(Fraction(1, 2) - lowd < Fraction(1, 3 ** 8) and lowd < Fraction(1, 2) + 1, "lower density approaches 1/2")
    key("N2_density_upper_limit", Fraction(3, 4))
    key("N2_density_lower_limit", Fraction(1, 2))
    # uniform-part mass fractions: lambda at N=(5/3)3^k is 3/5, at N=3^k it is 1/3 (limits)
    for k in range(1, 9):
        uni_end = sum(Fraction(2, 3) * 3 ** i for i in range(0, k + 1))
        lam_max = uni_end * finv(Fraction(5, 3) * 3 ** k)
        ok(abs(lam_max - Fraction(3, 5)) <= Fraction(1, 3 ** k), "lambda_max near 3/5")
        uni_before = sum(Fraction(2, 3) * 3 ** i for i in range(0, k))
        lam_min = uni_before * finv(3 ** k)
        ok(abs(lam_min - Fraction(1, 3)) <= Fraction(1, 3 ** k), "lambda_min near 1/3")
    key("N2_lower_bounds", "dim>=1/3, Dim>=3/5")
    print("uniform-part mass fraction: max -> 3/5 at N=(5/3)3^k, min -> 1/3 at N=3^k (exact Fractions, k<=8)")


# ============================================================================================
# Section A: defect reduction (Thms 2.1-2.3): class P packets with free end coefficients
# ============================================================================================

def chi4(n):
    r = n % 4
    return 0 if r % 2 == 0 else (1 if r == 1 else -1)


def build_packet_series(b, Lmax):
    """Packets l = 1..Lmax occupy positions l^2 <= n < (l+1)^2 (end e = (l+1)^2 - 1).
    Type (j,k) = (v_2(l), v_3(l)); q = b(j+1)+1, P = 4(2j+3); ordinary c(n) = (2+chi4(n)+[(2j+3)|n])/q.
    End coefficient: given by a callable end_coef(l, ordinary_scaled_sum) -> Fraction."""
    packets = []
    for l in range(1, Lmax + 1):
        j = val(l, 2)
        kk = val(l, 3)
        q = b * (j + 1) + 1
        P = 4 * (2 * j + 3)
        start = l * l
        end = (l + 1) * (l + 1) - 1
        packets.append({"l": l, "type": (j, kk), "q": q, "P": P, "start": start, "end": end})
    return packets


def ordinary_coef(pk, n):
    j = pk["type"][0]
    q = pk["q"]
    return Fraction(2 + chi4(n) + (1 if n % (2 * j + 3) == 0 else 0), q)


def section_A():
    banner("A. defect reduction z = z~ + Delta (Thm 2.1-2.3)")
    b = 2
    Lmax = 24
    packets = build_packet_series(b, Lmax)
    # end coefficients: three families of defects
    def end_exact(pk, O):          # exact reset: Pi integral
        return -O + Fraction(1, pk["q"])
    ends = {
        "exact-reset (Phase 39 style)": lambda pk, O: Fraction(-O.numerator % O.denominator, O.denominator),
        "b-adic bounded numerator": lambda pk, O: Fraction(-O.numerator % O.denominator, O.denominator) + Fraction(1, b ** pk["l"]),
        "coprime growing denominators": lambda pk, O: Fraction(-O.numerator % O.denominator, O.denominator) + Fraction(1, 2 * pk["l"] + 1),
    }
    results = {}
    for label, f in ends.items():
        Phi_prev = Fraction(0)
        total_defects = []
        labels = set()
        max_den_phase = 1
        for pk in packets:
            # ordinary part of packet: positions start..end-1, scaled to end
            O = Fraction(0)
            for n in range(pk["start"], pk["end"]):
                O += ordinary_coef(pk, n) * b ** (pk["end"] - n)
            c_end = f(pk, O)
            ok(0 <= c_end <= 2, "end coefficient bounded")
            Pi = O + c_end
            N_l = floor_frac(Pi)
            delta = Pi - N_l
            total_defects.append(delta)
            L_l = pk["end"] - pk["start"] + 1
            # defect-phase recursion Phi_k = frac(b^{L_k} Phi_{k-1} + delta_k)
            Phi = frac_part(Fraction(b ** L_l) * Phi_prev + delta)
            # exact past phase of z at the packet end: frac(sum_{m<=E} c_m b^{E-m}) -- computed incrementally
            Phi_prev = Phi
            max_den_phase = max(max_den_phase, Phi.denominator)
        # direct past phase for comparison
        theta = Fraction(0)
        for pk in packets:
            for n in range(pk["start"], pk["end"] + 1):
                c = ordinary_coef(pk, n) if n < pk["end"] else None
                if n == pk["end"]:
                    O = Fraction(0)
                    for m in range(pk["start"], pk["end"]):
                        O += ordinary_coef(pk, m) * b ** (pk["end"] - m)
                    c = f(pk, O)
                theta = frac_part(theta * b + c)
        ok(theta == Phi_prev, "%s: defect-phase recursion equals direct past phase at E_%d" % (label, Lmax))
        results[label] = (max_den_phase, [str(d) for d in total_defects[:4]])
        print("%-34s defects delta_1..4=%s ; den(Phi_k) max = %d; recursion verified through packet %d"
              % (label, results[label][1], max_den_phase, Lmax))
    key("A_exact_reset_defects_zero", all(Fraction(x) == 0 for x in results["exact-reset (Phase 39 style)"][1]))
    ok(all(Fraction(x) == 0 for x in results["exact-reset (Phase 39 style)"][1]), "exact reset has zero defects")

    # label lemma: for z~ (defects removed) the past phase at interior starts lies in q^{-1}Z/Z
    max_labels = {}
    total_q_P = {}
    for label, f in ends.items():
        theta = Fraction(0)
        seen = set()
        bad = 0
        starts = 0
        for pk in packets:
            O = Fraction(0)
            for n in range(pk["start"], pk["end"]):
                O += ordinary_coef(pk, n) * b ** (pk["end"] - n)
            c_end_z = f(pk, O)
            Pi = O + c_end_z
            N_l = floor_frac(Pi)
            c_end_tilde = c_end_z - (Pi - N_l)
            theta_t = theta
            for n in range(pk["start"], pk["end"] + 1):
                cn = ordinary_coef(pk, n) if n < pk["end"] else c_end_tilde
                theta_t = frac_part(theta_t * b + cn)
                if n < pk["end"] - 6:
                    starts += 1
                    ok((theta_t * pk["q"]).denominator == 1, "past phase of z~ in q^{-1}Z/Z at n=%d" % n)
                    seen.add((pk["type"], (n - pk["start"] + 1) % pk["P"], (theta_t * pk["q"]).numerator))
            theta = theta_t
            ok(theta == 0, "z~ packet-end phase is exactly 0 (E_%d)" % pk["l"])
        types = {}
        for pk in packets:
            types[pk["type"]] = (pk["q"], pk["P"])
        bound = sum(qq * PP for (qq, PP) in types.values())
        ok(len(seen) <= bound, "distinct labels <= sum q P")
        max_labels[label] = len(seen)
        total_q_P[label] = bound
    print("label lemma: z~ past phase lies in q^{-1}Z/Z at every interior start; #distinct (type,phase,a) labels = %s <= sum q*P = %s"
          % (max_labels["exact-reset (Phase 39 style)"], total_q_P["exact-reset (Phase 39 style)"]))
    key("A_labels", max_labels["exact-reset (Phase 39 style)"])
    key("A_labels_bound", total_q_P["exact-reset (Phase 39 style)"])


# ============================================================================================
# Section B: b-adic delay-lattice defects and free-digit support (Prop 2.4, Thm 2.5)
# ============================================================================================

def section_B():
    banner("B. b-adic defects: bounded numerator => sparse coefficients; free-digit support")
    b = 3
    # defects delta_l = nu_l / b^{m_l}, nu_l in {1,...,A}, packet ends E_l = l^2, delays m_l increasing
    A = 5
    E = [l * l for l in range(1, 30)]
    m = [l + (l * l) % 7 for l in range(1, 30)]
    nu = [1 + (l * 3) % A for l in range(1, 30)]
    pos = [E[i] + m[i] for i in range(len(E))]
    mult = {}
    for p_ in pos:
        mult[p_] = mult.get(p_, 0) + 1
    maxmult = max(mult.values())
    Delta = sum(Fraction(nu[i], b ** pos[i]) for i in range(len(E)))
    Nd = 900
    d_ = digits_frac(Delta, b, Nd)
    nz = [i + 1 for i, x in enumerate(d_) if x != 0]
    width = 2   # nu <= A < b^width
    ok(A < b ** width, "numerators fit in width digits")
    # Prop 2.4 hypothesis (GH2): the delayed supports I_l = (s_l - w, s_l], s_l = E_l + m_l, are pairwise disjoint
    spos = sorted(pos)
    ok(all(spos[i + 1] - spos[i] >= width for i in range(len(spos) - 1)) and spos[0] - width >= 0,
       "delayed supports (s_l - w, s_l] are pairwise disjoint")
    supp = set()
    for sp in pos:
        for q_ in range(sp - width + 1, sp + 1):
            supp.add(q_)
    ok(all(i in supp for i in nz), "every nonzero digit lies in the union of the delayed supports")
    # count through N + w - 1 (endpoints beyond N can still reach back w - 1 places)
    cnt_end = sum(1 for sp in pos if sp <= Nd + width - 1)
    ok(len(nz) <= width * cnt_end, "number of nonzero digits among the first N is <= w * #{l : s_l <= N+w-1}")
    # with disjoint supports the digits ARE the padded numerators (no carries)
    for i in range(len(E)):
        if pos[i] <= Nd:
            vblk = 0
            for q_ in range(pos[i] - width + 1, pos[i] + 1):
                vblk = vblk * b + d_[q_ - 1]
            ok(vblk == nu[i], "base-3 block digits at s_l equal the padded numerator nu_l (no carries)")
    print("bounded-numerator b-adic defects (b=3, nu<=%d, w=%d, supports pairwise disjoint, max collision multiplicity %d): "
          "%d nonzero digits among first %d (<= w * #{s_l <= N+w-1} = %d)"
          % (A, width, maxmult, len(nz), Nd, width * cnt_end))
    key("B_sparse_nonzero_digits", len(nz))
    # GH2 counterexamples: without disjoint delayed supports the prefix/support claim FAILS (exact)
    # (i) endpoint collision, b=2, w=1, (E_1,m_1)=(1,2), (E_2,m_2)=(2,1), numerators 1: both land at s=3
    D1 = Fraction(1, 2 ** (1 + 2)) + Fraction(1, 2 ** (2 + 1))
    ok(D1 == Fraction(1, 4), "2^-3 + 2^-3 = 2^-2")
    dig1 = digits_frac(D1, 2, 2)
    ok(dig1 == [0, 1], "prefix of length 2 contains a one although no delayed endpoint (s=3) lies within it")
    # (ii) w=2, strictly increasing endpoints s=3,4 (numerators 3=11_2): supports {2,3},{3,4} intersect
    D2 = Fraction(3, 2 ** 3) + Fraction(3, 2 ** 4)
    ok(D2 == Fraction(9, 16), "3/8 + 3/16 = 9/16")
    dig2 = digits_frac(D2, 2, 4)
    ok(dig2 == [1, 0, 0, 1], "9/16 = .1001_2 has a one at position 1, outside the union {2,3,4} of the supports")
    print("GH2 counterexamples (b=2): (i) w=1, (E,m)=(1,2),(2,1): Delta=2^-2, digits(2)=%s; (ii) w=2, s=3,4, nu=3,3: Delta=9/16=.%s, "
          "a one at position 1 outside the supports {2,3,4}" % (dig1, "".join(str(x) for x in dig2)))
    key("GH2_counterexamples", "collision 2^-3+2^-3=2^-2 ; overlap 3/8+3/16=9/16=.1001_2")

    # free-digit blocks: disjoint blocks => digit string is exactly the padded numerators
    b = 2
    blocks = []
    cur = 10
    for l in range(1, 12):
        lam = 3 + l
        start = cur
        end = cur + lam + 2 * l
        blocks.append((start, end, lam))
        cur = end + 5 + l
    nus = [((l * l * 37 + 11) % (2 ** (blocks[l - 1][2]) - 1)) + 1 for l in range(1, 12)]
    Delta = Fraction(0)
    for (st, en, lam), nv in zip(blocks, nus):
        ok(nv < 2 ** lam, "numerator fits")
        Delta += Fraction(nv, 2 ** en)
    Nd = blocks[-1][1] + 3
    d_ = digits_frac(Delta, 2, Nd)
    S = set()
    for (st, en, lam) in blocks:
        for pos_ in range(en - lam + 1, en + 1):
            S.add(pos_)
    ok(all(d_[i - 1] == 0 for i in range(1, Nd + 1) if i not in S), "digits vanish off the free-digit support")
    for (st, en, lam), nv in zip(blocks, nus):
        blk = "".join(str(d_[i - 1]) for i in range(en - lam + 1, en + 1))
        ok(blk == format(nv, "b").zfill(lam), "block digits equal padded numerator")
    print("disjoint free-digit blocks: digit string equals padded numerators exactly; support size %d of %d positions" % (len(S), Nd))
    key("B_support", len(S))

    # universality (Prop 2.5): any digit string is a defect series with delta_l = digits of packet l+1,
    # INCLUDING the initial defect delta_0 at E_0 = 0 (GH1)
    xs = [(7 * i * i + 3 * i + 1) % 2 for i in range(1, 121)]
    L = [3 * i + 1 for i in range(1, 9)]
    Es = [0]
    for li in L:
        Es.append(Es[-1] + li)
    total = Fraction(0)
    total_noE0 = Fraction(0)
    for l in range(len(L)):
        delta = Fraction(0)
        for i in range(1, L[l] + 1):
            delta += Fraction(xs[Es[l] + i - 1], 2 ** i)
        ok(0 <= delta < 1, "delta in [0,1)")
        total += delta * finv(2 ** Es[l])
        if l >= 1:
            total_noE0 += delta * finv(2 ** Es[l])
    target = sum(Fraction(xs[i - 1], 2 ** i) for i in range(1, Es[-1] + 1))
    ok(total == target, "sum_{l>=0} delta_l 2^{-E_l} equals the prescribed number (l = 0 is the initial defect at E_0 = 0)")
    d0 = Fraction(0)
    for i in range(1, L[0] + 1):
        d0 += Fraction(xs[i - 1], 2 ** i)
    ok(total - total_noE0 == d0 and total_noE0 != target,
       "dropping the E_0 = 0 defect changes the value by exactly delta_0 (here the first packet of the prescribed digits)")
    print("universality: with trivial ordinary part, defects delta_l (l >= 0, delta_0 at E_0 = 0) = digits of the next packet reproduce an "
          "arbitrary prescribed %d-digit string exactly; omitting delta_0 loses exactly the first packet" % Es[-1])
    key("X_universality_digits", Es[-1])
    # GH1: a pure defect series with E_1 >= 1 and delta_l in [0,1) has value < 1/(b-1); for b = 3 this misses [1/2, 1)
    b3 = 3
    sup_trunc = Fraction(0)
    for l in range(1, 60):
        sup_trunc += Fraction(1, b3 ** l)        # largest possible: E_l = l, delta_l -> 1
    ok(sup_trunc < Fraction(1, b3 - 1) and Fraction(1, b3 - 1) - sup_trunc == Fraction(1, 2 * b3 ** 59),
       "sum_{l>=1} 3^-l < 1/2 : strict, and the truncation error is exactly 3^-59/2")
    ok(Fraction(2, 3) >= Fraction(1, 2), "x = 2/3 in [0,1) exceeds every pure defect value with E_1 >= 1, b = 3")
    key("GH1_pure_defect_sup_b3", "1/(b-1) = 1/2 (b=3)")


# ============================================================================================
# Section D: positional barrier (Thm 4.1), phase denominators (Thm 4.2), delay-lattice coverage (Thm 4.3)
# ============================================================================================

def section_D():
    banner("D. positional exact-reset impossibility, phase denominators, delay-lattice coverage")
    # D1: consecutive blocks (K,K'] containing a prime p > max prime factor of b have non-b-adic sum with v_{p'} = -1
    Nmax = 140
    prs = primes_upto(Nmax)
    checked = 0
    for b in (2, 3, 4, 5, 6, 10):
        bprimes = [q for q in primes_upto(b) if b % q == 0]
        pb = max(bprimes)
        for Kp in range(2, Nmax + 1):
            plist = [q for q in prs if q <= Kp]
            pmax = plist[-1]
            if pmax <= pb:
                continue
            ok(2 * pmax > Kp, "Bertrand: largest prime <= K' exceeds K'/2")
            # prefix sum values with exact fractions
            for K in range(0, Kp):
                if pmax <= K:
                    continue
                s = Fraction(0)
                for n in range(K + 1, Kp + 1):
                    s += Fraction(1, n * b ** n)
                ok(vfrac(s, pmax) == -1, "v_p'(block sum)=-1 for b=%d block (%d,%d]" % (b, K, Kp))
                checked += 1
    print("positional barrier: v_{p'}(sum_{K<n<=K'} 1/(n b^n)) = -1 for p' = largest prime <= K' whenever it lies in the block: %d blocks, b in {2,3,4,5,6,10}, K'<=%d" % (checked, Nmax))
    key("D1_blocks_checked", checked)
    # GH4: Bertrand's prime need not be coprime to b unless K exceeds every prime divisor of b.
    ok([q for q in primes_upto(4) if q > 2] == [3] and 3 % 3 == 0,
       "(b,K,K')=(3,2,4): the only prime in (2,4] is 3, which divides b")
    s34 = Fraction(1, 3 * 3 ** 3) + Fraction(1, 4 * 3 ** 4)
    ok(s34 == Fraction(5, 324) and vfrac(s34, 3) == -4, "block sum 5/324: v_3 = -4 (b-adic), not -1; the exhibited justification fails")
    # for K above every prime divisor of b (and any proposed fixed prime set) the Bertrand prime in (K'/2, K'] qualifies
    witness = 0
    for bb in (2, 3, 4, 5, 6, 10):
        pbmax = max(q for q in primes_upto(bb) if bb % q == 0)
        for K in range(pbmax, 70):
            for Kp in (2 * K, 2 * K + 1, 3 * K):
                if Kp <= K:
                    continue
                qs = [q for q in primes_upto(Kp) if 2 * q > Kp and q > K]
                ok(len(qs) >= 1 and all(bb % q != 0 for q in qs),
                   "b=%d, K=%d >= P(b): Bertrand prime in (K'/2, K'] lies in the block and is coprime to b (K'=%d)" % (bb, K, Kp))
                witness += 1
    print("GH4: (3,2,4) counterexample to 'every doubling block works' (only prime 3 | b); for K >= P(b) every block with K' >= 2K has a Bertrand prime q in (K'/2,K'] with q > K, q coprime to b: %d (b,K,K') triples" % witness)
    key("GH4_large_K_triples", witness)

    # D2: exact valuation law of the full past phase A_N = sum_{m<=N} b^{N-m}/m  (b=2), incremental A_N = 2 A_{N-1} + 1/N
    b = 2
    Nmax = 700
    Mtab = {}
    for h in range(1, 40):
        Mh = 0
        for u in range(1, h + 1):
            term = b ** (h - u)
            for i in range(1, h + 1):
                if i != u:
                    term *= i
            Mh += term
        Mtab[h] = Mh
    prs_all = [q for q in primes_upto(Nmax) if q != 2]
    A = Fraction(0)
    law_checked = 0
    exceptional_pairs = []
    for N in range(1, Nmax + 1):
        A = 2 * A + Fraction(1, N)
        den = A.denominator
        for p in prs_all:
            if p > N:
                break
            if p * p <= N:
                continue
            h = N // p
            divides_den = (den % p == 0)
            pred = (Mtab[h] % p != 0)
            ok(divides_den == pred, "p | den(A_N) iff p does not divide M_h: N=%d p=%d h=%d" % (N, p, h))
            if not pred:
                exceptional_pairs.append((N, p))
            law_checked += 1
    exc_pp = sorted(set((p, N // p) for (N, p) in exceptional_pairs))
    print("exact phase-valuation law (b=2): p | den(sum_{m<=N} 2^{N-m}/m) iff p does not divide M_h (h=floor(N/p)), all odd primes sqrt N < p <= N, "
          "N<=%d: %d (N,p) pairs; %d exceptional pairs (p | M_h), exceptional (p,h) = %s" % (Nmax, law_checked, len(exceptional_pairs), exc_pp))
    ok(len(exceptional_pairs) > 0, "non-vacuous: exceptional pairs exist")
    key("D2_pairs", law_checked)
    key("D2_exceptional_pairs", len(exceptional_pairs))
    key("D2_exceptional_ph", exc_pp)

    # D3: logarithmic size of the odd phase denominator vs ln lcm(1..N): ratio via bit lengths (exact integers)
    rows = []
    for N in (50, 100, 150, 200, 300):
        A = Fraction(0)
        for m in range(1, N + 1):
            A += Fraction(b ** (N - m), m)
        den = A.denominator
        while den % 2 == 0:
            den //= 2
        L = 1
        for m in range(1, N + 1):
            L = lcm(L, m)
        while L % 2 == 0:
            L //= 2
        ok(L % den == 0, "odd phase denominator divides odd part of lcm(1..N)")
        ok(bit_length(den) >= bit_length(L) - 8, "odd phase denominator within 8 bits of the odd lcm")
        rows.append((N, bit_length(den), bit_length(L), Fraction(bit_length(den), N)))
    for (N, bd, bl, r) in rows:
        print("N=%3d: bits(odd den of phase)=%4d, bits(odd lcm(1..N))=%4d, bits(den)/N=%s" % (N, bd, bl, r))
    ok(all(r >= Fraction(13, 10) for (_, _, _, r) in rows), "bits(den)/N >= 13/10 (limit 1/ln 2 = 1.4427...)")
    key("D3_ratio_N300", rows[-1][3])

    # D4: delay-lattice coverage of 1/m: #{m<=N : 1/m = a/(D b^k), 1<=a<=A} <= A*(K+1), K = max{k: D b^k <= A N}
    cov = []
    for (D, A, bb) in [(1, 1, 2), (3, 2, 2), (7, 5, 3), (12, 9, 2)]:
        Nn = 5000
        cnt = 0
        for m in range(1, Nn + 1):
            good = False
            kk = 0
            while True:
                num = D * bb ** kk
                if num > A * m:
                    break
                if num % m == 0 and num // m <= A:
                    good = True
                kk += 1
            if good:
                cnt += 1
        K = 0
        while D * bb ** (K + 1) <= A * Nn:
            K += 1
        bound = A * (K + 1)
        ok(cnt <= bound, "coverage count %d <= A(K+1) = %d" % (cnt, bound))
        cov.append((D, A, bb, cnt, bound))
    # GH4: clamp at zero when A N < D (no m <= N can satisfy m a = D b^k with a <= A)
    for (D, A, bb) in [(1, 1, 2), (3, 2, 2), (7, 5, 3), (12, 9, 2)]:
        for Nn in range(1, 60):
            if A * Nn >= D:
                break
            ok(not any(any(D * bb ** kk == m * a for kk in range(0, 8) for a in range(1, A + 1)) for m in range(1, Nn + 1)),
               "A N < D: no covered m")
    print("delay-lattice coverage of coefficients 1/m, m<=5000: (D,A,b,#covered,A(K+1))=%s ; fraction covered <= 0.005" % cov)
    ok(all(c[3] * 200 <= 5000 * 1 or c[3] <= 25 for c in cov), "covered fraction tiny")
    key("D4_coverage", cov)

    # D5: finite measurement only: distinct top-R digit cylinders of the phase theta_n (n<=N), b=2
    N = 600
    theta = Fraction(0)
    R = 20
    cyl = {}
    for n in range(1, N + 1):
        theta = frac_part(theta * 2 + Fraction(1, n))
        # theta here is frac(sum_{m<=n} 2^{n-m}/m)
        c = floor_frac(theta * 2 ** R)
        cyl[c] = cyl.get(c, 0) + 1
    print("FINITE MEASUREMENT (not a theorem): top-%d-digit cylinders of the first %d phases theta_n of ln 2: %d distinct" % (R, N, len(cyl)))
    key("D5_distinct_cylinders_N600_R20", len(cyl))


def factorial_over(h, u):
    r = 1
    for i in range(1, h + 1):
        if i != u:
            r *= i
    return r


# ============================================================================================
# Section H: rank criterion for joint normality of ray tuples (Thm 5.1, Cor 5.2, 5.3)
# ============================================================================================

def block_rank_profile(b, p, Ks):
    d = order_mod(b, p)
    phi = cyclotomic(d)
    S = Ks[-1]
    zv = zeta_vectors(phi, S)
    blocks = [[m for m in range(Ks[i] + 1, Ks[i + 1] + 1) if m % p] for i in range(len(Ks) - 1)]
    mn = 10 ** 9
    for u in range(S, p * S):
        rows = []
        for B in blocks:
            rows.append(Pu_vector({m: 1 for m in B}, p, u, zv))
        mn = min(mn, rank_Q(rows))
    return mn, len(blocks), d, len(phi) - 1


def section_H():
    banner("H. CR-01 rank criterion for joint normality of ray tuples")
    # (a) CR-02 via rank: tuple (T_1, T_2), b=2, p=3 has min rank 1
    d = order_mod(2, 3)
    phi = cyclotomic(d)
    zv = zeta_vectors(phi, 2)
    mn = 10 ** 9
    for u in range(2, 6):
        rows = [Pu_vector({1: 1}, 3, u, zv), Pu_vector({2: 1}, 3, u, zv)]
        mn = min(mn, rank_Q(rows))
    ok(mn == 1, "(T1,T2) b=2,p=3 min rank 1")
    print("(T_1,T_2), b=2, p=3: d=%d, phi(d)=%d, min_u rank = %d  => not jointly normal (CR-02 combination a=2)" % (d, len(phi) - 1, mn))
    # (b) table of phi(ord_p(2)) for ln 2 decomposition primes
    tab = []
    for p in primes_upto(110):
        if p == 2:
            continue
        d = order_mod(2, p)
        tab.append((p, d, euler_phi(d)))
    print("ln 2 base 2: (p, ord_p(2), phi(ord_p(2))) for odd primes p<=110: %s" % tab[:20])
    key("H_phi_table", [(p, d, ph) for (p, d, ph) in tab if p in (3, 5, 7, 11, 13, 17, 19, 29, 37, 53, 59, 61, 83)])
    # (c) certified nested block tuples achieving the maximum rank phi(d)
    certified = []
    for (p, Ks) in [(5, [1, 2, 3]), (7, [1, 2, 3]), (11, [1, 2, 3, 4, 5]), (13, [1, 2, 3, 4, 5]), (17, [1, 2, 3, 4, 5]),
                    (19, [1, 2, 3, 4, 5, 6, 7])]:
        mn, nb, d, ph = block_rank_profile(2, p, Ks)
        ok(nb == ph and mn == ph, "p=%d: min rank %d, blocks %d, phi(d) %d" % (p, mn, nb, ph))
        certified.append((p, d, ph, Ks, mn))
        print("p=%2d d=%2d phi(d)=%2d heads K=%s: %d consecutive blocks, min_u rank = %d (= phi(d)): jointly normal (CR-01 + Weyl)" % (p, d, ph, Ks, nb, mn))
    key("H_certified", [(c[0], c[2]) for c in certified])
    # (d) failure for p=3: any two disjoint blocks are dependent
    for Ks in ([1, 2, 4], [1, 4, 5], [2, 5, 8]):
        mn, nb, d, ph = block_rank_profile(2, 3, Ks)
        ok(mn < nb, "p=3 blocks dependent")
    print("p=3 (phi(d)=1): all tested pairs of disjoint blocks have min rank <= 1 < 2: never jointly normal")
    # (e) identity: ln 2 = sum_{p not| m} T_m^{(p)}, partial sums (exact)
    for p in (3, 5, 7, 11):
        N = 200
        lhs = Fraction(0)
        for m in range(1, N + 1):
            if m % p == 0:
                continue
            j = 0
            while m * p ** j <= N:
                n = m * p ** j
                lhs += Fraction(1, n * 2 ** n)
                j += 1
        rhs = sum(Fraction(1, n * 2 ** n) for n in range(1, N + 1))
        ok(lhs == rhs, "ray decomposition partial identity p=%d" % p)
    print("ray decompositions: sum over p-free roots m of the rays (positions <=200) equals sum_{n<=200} 1/(n 2^n) exactly, p in {3,5,7,11}")
    # (f) partial rank rho = min_u rank for non-maximal tuples
    rho = []
    for (p, Ks) in [(3, [1, 2, 4, 5]), (7, [1, 2, 3, 4, 5, 6, 8])]:
        mn, nb, d, ph = block_rank_profile(2, p, Ks)
        rho.append((p, nb, mn, ph))
    print("partial rank rho(F)=min_u rank (p, #rows, rho, phi(d)): %s" % rho)
    ok(rho[0][2] <= 1 and rho[1][2] <= 2, "rho <= phi(d)")
    key("H_partial_rank", rho)


# ============================================================================================
# Section P: deficit polymatroid and greedy (Thm 5.4)
# ============================================================================================

def diff_matrix(m):
    rows = []
    for i in range(1, m):
        r = [0] * m
        r[i] = 1
        r[0] = -1
        rows.append(r)
    return rows


def col_rank(A, cols):
    if not cols:
        return 0
    return rank_Q([[row[c] for c in cols] for row in A])


def section_P():
    banner("P. deficit polymatroid c_A(V) = |V| - r + rk_A(V^c) and greedy bound")
    systems = {
        "differences U(3,4)": diff_matrix(4),
        "disjoint pairs": [[1, -1, 0, 0], [0, 0, 1, -1]],
        "path e1-e2, e2-e3 (+isolated 4)": [[1, -1, 0, 0], [0, 1, -1, 0]],
        "(1,-2,1) + e3-e4": [[1, -2, 1, 0], [0, 0, 1, -1]],
        "star + pair, 5 cols": [[1, -1, 0, 0, 0], [1, 0, -1, 0, 0], [0, 0, 0, 1, -1]],
    }
    summary = {}
    for name, A in systems.items():
        m = len(A[0])
        r = rank_Q(A)
        ok(r == len(A), "independent rows")
        allV = list(range(m))
        c = {}
        rV = {}
        for mask in range(1 << m):
            V = [i for i in allV if mask >> i & 1]
            Vc = [i for i in allV if not mask >> i & 1]
            rk = col_rank(A, Vc)
            rV[mask] = r - rk
            c[mask] = len(V) - r + rk
        ok(c[0] == 0, "c(empty)=0")
        # supermodular r_V, submodular monotone c
        for a in range(1 << m):
            for bq in range(1 << m):
                ok(rV[a | bq] + rV[a & bq] >= rV[a] + rV[bq], "r_V supermodular")
                ok(c[a | bq] + c[a & bq] <= c[a] + c[bq], "c_A submodular")
        for a in range(1 << m):
            for i in range(m):
                if not a >> i & 1:
                    ok(c[a | (1 << i)] >= c[a], "c_A monotone")
        ok(all(c[1 << i] == 1 for i in range(m)), "singletons capacity 1 (zero row sums)")
        full = (1 << m) - 1
        ok(c[full] == m - r, "total capacity m-r")
        # greedy bound: max sum theta_i delta_i over {delta: delta(V)<=c(V)} for random-ish weights
        best_ok = 0
        for theta in itertools.product(range(0, 4), repeat=m):
            order = sorted(range(m), key=lambda i: -theta[i])
            pref = 0
            g = 0
            delta = [0] * m
            for i in order:
                newmask = pref | (1 << i)
                delta[i] = c[newmask] - c[pref]
                g += theta[i] * delta[i]
                pref = newmask
            # feasibility of the greedy vertex
            for mask in range(1 << m):
                ok(sum(delta[i] for i in range(m) if mask >> i & 1) <= c[mask], "greedy vertex feasible")
            # compare with best over all permutations
            bestperm = 0
            for perm in itertools.permutations(range(m)):
                pref2 = 0
                val2 = 0
                for i in perm:
                    nm = pref2 | (1 << i)
                    val2 += theta[i] * (c[nm] - c[pref2])
                    pref2 = nm
                bestperm = max(bestperm, val2)
            ok(g == bestperm, "greedy equals best vertex")
            best_ok += 1
        summary[name] = (r, m, c[full])
        print("%-34s rows r=%d cols m=%d total deficit capacity m-r=%d; submodularity/monotonicity/greedy verified (%d weight vectors)"
              % (name, r, m, c[full], best_ok))
    key("P_systems", summary)
    # difference matrix: capacity of any V with 1<=|V|<=m is 1 (Phase 38 budget)
    for m in (3, 4, 5, 6):
        A = diff_matrix(m)
        r = m - 1
        for mask in range(1, 1 << m):
            V = [i for i in range(m) if mask >> i & 1]
            Vc = [i for i in range(m) if not mask >> i & 1]
            ok(len(V) - r + col_rank(A, Vc) == 1, "difference system capacity 1")
    print("difference systems U(m-1,m), m=3..6: c_A(V)=1 for every nonempty V (single total deficit budget 1)")


# ============================================================================================
# Section U: the unique-minimum criterion (GF-216) cannot certify joint normality of two blocks
# ============================================================================================

def unique_min_prime_exists(coefs, p, primes_to_test):
    for q in primes_to_test:
        if q == p:
            continue
        vals = {m: vfrac(Fraction(Fraction(a), m), q) for m, a in coefs.items()}
        mn = min(vals.values())
        if sum(1 for v in vals.values() if v == mn) == 1:
            return q
    return None


def section_U():
    banner("U. unique-minimum gap: adversarial coefficients defeat the unique-minimum prime criterion for any two blocks")
    p = 3
    # explicit example: blocks (0,2], (2,5] with coefficients (1, 10)
    coefs = {1: 1, 2: 1, 4: 10, 5: 10}
    ok(unique_min_prime_exists(coefs, 3, primes_upto(400)) is None, "(1,10) on blocks (0,2],(2,5]: no unique-min prime (q<=400)")
    # primes q > 5 do not divide any of 1,2,4,5,10: all four valuations v_q(a_m/m) are 0, so they tie by direct factorization
    ok(all(vfrac(Fraction(Fraction(a), m), q) == 0 for q in primes_upto(400) if q > 5 for m, a in coefs.items()),
       "q > 5: all four valuations are zero (tie by direct factorization)")
    print("blocks (0,2],(2,5], coefficients (1,10): no prime q != 3 with q <= 400 has a unique strict minimum of v_q(a_m/m); every q > 5 ties by factorization (all valuations 0)")
    # general adversary: c1 = prod_{a'<a} q^{a-a'}, c2 = prod_{a'>=a} q^{a'-a}
    tested = 0
    for (K0, K1, K2) in [(0, 2, 5), (0, 3, 7), (1, 4, 8), (0, 5, 11), (2, 6, 13), (0, 7, 16), (3, 9, 17), (0, 10, 23)]:
        B1 = [m for m in range(K0 + 1, K1 + 1) if m % p]
        B2 = [m for m in range(K1 + 1, K2 + 1) if m % p]
        if len(B1) < 1 or len(B2) < 1:
            continue
        c1, c2 = 1, 1
        for q in primes_upto(K2):
            if q == p:
                continue
            a = max([val(m, q) for m in B1] + [0])
            a2 = max([val(m, q) for m in B2] + [0])
            if a2 >= a:
                c2 *= q ** (a2 - a)
            else:
                c1 *= q ** (a - a2)
        coefs = {m: c1 for m in B1}
        coefs.update({m: c2 for m in B2})
        ok(gcd(c1, c2) == 1, "adversary coefficients coprime")
        # all primes q <= 400 (anything above K2 has no multiples and ties because |B1|+|B2|>=2)
        ok(unique_min_prime_exists(coefs, p, primes_upto(400)) is None,
           "blocks (%d,%d,%d]: adversary defeats unique-minimum criterion" % (K0, K1, K2))
        tested += 1
    print("adversarial coefficient pairs defeat the unique-minimum criterion for %d tested consecutive block pairs (any prime q != 3, q <= 400)" % tested)
    key("U_block_pairs", tested)
    # apples to apples (GH6): the SAME tuple 2 T_2 + 3 T_3 at p = 7 (b = 2): normalized coefficients a_m/m = 1 and 1,
    # so no prime q != 7 has a unique strict minimum; the exact rank test (and CR-01 directly) nevertheless gives normality.
    cf = {2: 2, 3: 3}
    ok(unique_min_prime_exists(cf, 7, primes_upto(400)) is None, "2T_2+3T_3 at p=7: no unique-min prime q != 7 (q <= 400)")
    ok(all(vfrac(Fraction(Fraction(a), m), q) == 0 for q in primes_upto(400) if q != 7 for m, a in cf.items()),
       "a_m/m = 1 for both m: every valuation vanishes")
    ok(cyclotomic_zeros(cf, 2, 7) == [], "CR-01: Phi_3 divides no P_u for 2T_2 + 3T_3 at p=7, b=2 (normal)")
    mn, nb, d, ph = block_rank_profile(2, 7, [1, 2, 3])
    ok(mn == 2, "p=7 blocks {2},{3}: rank 2")
    ok(mn == ph and nb == 2, "rank 2 = phi(ord_7(2)) = phi(3)")
    print("same tuple 2T_2+3T_3 (b=2, p=7): a_m/m = (1,1), no prime q != 7 (q<=400) has a unique strict minimum, "
          "while exact CR-01 rank test gives min_u rank = %d = phi(d) and no cyclotomic zero: normal" % mn)
    key("U_apples_to_apples", "2T2+3T3 p=7: no unique-min prime (q<=400); rank 2 = phi(d); CR-01 normal")


# ============================================================================================
# Section M: multiscale digit-set barrier census (Thm 6.2)
# ============================================================================================

def cyclo_divides(A, e):
    """Does Phi_e divide sum_{a in A} x^{a-min A}?"""
    mn = min(A)
    deg = max(A) - mn
    poly = [0] * (deg + 1)
    for a in A:
        poly[a - mn] += 1
    phi = cyclotomic(e)
    if len(phi) - 1 > deg:
        return False
    q, r = pdiv_monic(poly, phi)
    return not r


def class_mask(A, p, v, maxdeg):
    """Bit a' set iff some prime-power cyclotomic Phi_{p^s}, s = k v - a' >= 1, divides A."""
    mask = 0
    s = 1
    while True:
        e = p ** s
        if euler_phi(e) > maxdeg:
            break
        if cyclo_divides(A, e):
            ap = (-s) % v
            mask |= 1 << ap
        s += 1
    return mask


def section_M():
    banner("M. multiscale digit-set barrier: classes a' mod v_p(B); at most two pairwise compatible digit sets")
    results = []
    for (B, p, v, size, Nmax) in [(4, 2, 2, 2, 40), (9, 3, 2, 3, 40), (16, 2, 4, 4, 40), (25, 5, 2, 5, 32)]:
        full = (1 << v) - 1
        hist = {}
        sets_count = 0
        for rest in itertools.combinations(range(1, Nmax + 1), size - 1):
            A = (0,) + rest
            mk = class_mask(A, p, v, Nmax)
            hist[mk] = hist.get(mk, 0) + 1
            sets_count += 1
        # sanity: |S_p| <= v_p(sqrt B) = v/2 (number of prime-power cyclotomic divisors) -- popcount of mask <= v/2
        ok(all(bin(mk).count("1") <= v // 2 for mk in hist), "|classes hit| <= m_p")
        # edges: unordered pairs of sets whose masks cover all classes
        edges = 0
        masks = sorted(hist)
        for i, m1 in enumerate(masks):
            for m2 in masks[i:]:
                if m1 | m2 == full:
                    if m1 == m2:
                        edges += hist[m1] * (hist[m1] - 1) // 2
                    else:
                        edges += hist[m1] * hist[m2]
        # triples: each class hit by >= 2 of the three sets
        triple = False
        for m1 in masks:
            for m2 in masks:
                for m3 in masks:
                    good = True
                    for a_ in range(v):
                        c = ((m1 >> a_) & 1) + ((m2 >> a_) & 1) + ((m3 >> a_) & 1)
                        if c < 2:
                            good = False
                    if good:
                        triple = True
        ok(not triple, "B=%d: no triple of sets with every class hit twice" % B)
        results.append((B, size, Nmax, sets_count, edges, triple))
        print("B=%2d (|A|=%d, digits in [0,%d], normalized 0 in A): %6d sets, %8d multiscale-compatible pairs, compatible triple exists: %s"
              % (B, size, Nmax, sets_count, edges, triple))
    key("M_census", results)
    # |S_p| <= m_p check for composite B = 36: pure prime-power cyclotomic divisors of random 6-subsets
    cnt = 0
    for rest in itertools.combinations(range(1, 19), 5):
        A = (0,) + rest
        n2 = sum(1 for s in range(1, 6) if cyclo_divides(A, 2 ** s))
        n3 = sum(1 for s in range(1, 4) if cyclo_divides(A, 3 ** s))
        ok(n2 <= 1 and n3 <= 1, "B=36, A(1)=6: at most one Phi_{2^s} and one Phi_{3^s}")
        cnt += 1
    print("B=36 (|A|=6=2*3): all %d six-subsets of [0,18] containing 0 have at most one Phi_{2^s} and at most one Phi_{3^s} divisor (A(1)=6)" % cnt)
    key("M_B36_sets", cnt)


# --------------------------------------------------------------------------------------------

def main():
    audit_source()
    section_N()
    section_N2()
    section_A()
    section_B()
    section_D()
    section_H()
    section_P()
    section_U()
    section_M()
    print("\nSUMMARY: %d [exact] checks passed; zero floats; exit 0" % COUNT["exact"])
    key("TOTAL_EXACT", COUNT["exact"])


if __name__ == "__main__":
    main()
