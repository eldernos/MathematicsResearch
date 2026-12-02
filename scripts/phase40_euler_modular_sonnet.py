#!/usr/bin/env python3
"""Phase 40 W1-J-Sonnet verifier: Euler square, higher Euler powers, modular prime subseries.

Companion of notes/phase40/w1-euler-modular-sonnet.md.  Standard library only.
Every numerical assertion uses Python int or fractions.Fraction.  No float, no true
division, no eval/exec.  An AST audit of this very file runs first and aborts on any
float literal, '/' operator, forbidden call, or non-whitelisted import.  The audit is script-local:
it does NOT cover the transitive standard-library import closure (fractions.py contains
floating-point constants and mixed-number fallback paths; math/_decimal are in the closure).  The
checks exercise only int/Fraction operands, which do not reach those paths, but that is an
observation about the run and not part of the audit.

Run from the repository root:   python -B scripts/phase40_euler_modular_sonnet.py
Exit code 0 means every assertion passed.  Lines tagged [exact], [encl], [finite],
[ext] mark, respectively, exact identities, rational enclosures, finite measurements
(not evidence for any limit), and numbers copied from earlier repository certificates.
"""
import ast
import sys
from fractions import Fraction as Fr

CHECKS = 0


def check(label, cond):
    global CHECKS
    if not cond:
        print("FAIL: " + label)
        sys.exit(1)
    CHECKS += 1


def say(tag, text):
    print("[" + tag + "] " + text)


# ----------------------------------------------------------------------------
# AST audit
# ----------------------------------------------------------------------------
def read_self():
    with open(__file__, "r", encoding="utf-8") as fh:
        return fh.read()


def audit_source():
    src = read_self()
    tree = ast.parse(src)
    bad = []
    allowed_imports = {"ast", "sys", "fractions"}
    forbidden_calls = {"eval", "exec", "compile", "__import__", "input", "float",
                       "complex", "round", "getattr", "setattr", "globals", "locals",
                       "vars", "breakpoint"}
    open_calls = 0
    open_ok = 0
    for fn in ast.walk(tree):
        if isinstance(fn, ast.FunctionDef) and fn.name == "read_self":
            for c in ast.walk(fn):
                if isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id == "open":
                    open_ok += 1
    n_nodes = 0
    for node in ast.walk(tree):
        n_nodes += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append("float/complex literal line %d" % node.lineno)
        if isinstance(node, ast.Div):
            bad.append("true division")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            r = node.right
            if isinstance(r, ast.Constant):
                if not (isinstance(r.value, int) and r.value >= 0):
                    bad.append("bad power exponent line %d" % node.lineno)
            elif not isinstance(r, ast.Name):
                bad.append("non-literal power exponent line %d" % node.lineno)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Pow):
            bad.append("augmented power")
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name not in allowed_imports:
                    bad.append("import " + a.name)
        if isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                bad.append("from-import " + str(node.module))
        if isinstance(node, ast.Call):
            f = node.func
            if isinstance(f, ast.Name):
                if f.id in forbidden_calls:
                    bad.append("forbidden call " + f.id + " line %d" % node.lineno)
                if f.id == "open":
                    open_calls += 1
            if isinstance(f, ast.Attribute) and f.attr in ("system", "popen", "exec", "eval"):
                bad.append("forbidden attribute call " + f.attr)
    if open_calls != open_ok:
        bad.append("open() outside read_self")
    check("AST audit clean: " + "; ".join(bad), not bad)
    say("exact", "AST audit (script-local; transitive stdlib closure, e.g. fractions.py float fallbacks, NOT audited): %d nodes, 0 floats, 0 '/' operators, no forbidden calls" % n_nodes)


# ----------------------------------------------------------------------------
# basic exact helpers
# ----------------------------------------------------------------------------
def ipow(x, n):
    r = 1
    for _ in range(n):
        r = r * x
    return r


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def isqrt(n):
    if n < 2:
        return n
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(n + 1) if s[i]]


def spf_table(n):
    spf = list(range(n + 1))
    i = 2
    while i * i <= n:
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    return spf


def factor(n, spf):
    f = {}
    while n > 1:
        p = spf[n]
        f[p] = f.get(p, 0) + 1
        n //= p
    return f


def arctan_inv_enclosure(n, terms):
    """rational enclosure of arctan(1/n) from two consecutive alternating partial sums"""
    def partial(k):
        s = Fr(0)
        for j in range(k):
            t = Fr(1, ipow(n, 2 * j + 1) * (2 * j + 1))
            s = s + t if j % 2 == 0 else s - t
        return s
    a, b = partial(terms), partial(terms + 1)
    return (a, b) if a <= b else (b, a)


def pi_enclosure():
    l5, h5 = arctan_inv_enclosure(5, 40)
    l2, h2 = arctan_inv_enclosure(239, 12)
    lo = 16 * l5 - 4 * h2
    hi = 16 * h5 - 4 * l2
    return lo, hi


def ln2_enclosure(k):
    s = Fr(0)
    for j in range(1, k + 1):
        s = s + Fr(1, j * ipow(2, j))
    return s, s + Fr(1, (k + 1) * ipow(2, k))


PI_LO, PI_HI = pi_enclosure()
LN2_LO, LN2_HI = ln2_enclosure(80)


def dv(a, b):
    """exact quotient of two rationals without the '/' operator"""
    a = Fr(a)
    b = Fr(b)
    return a * Fr(b.denominator, b.numerator)


def trunc_down(x, digits):
    """downward truncation of a positive Fraction to the given number of significant digits"""
    e = 0
    ten = Fr(10)
    t = x
    while t < 1:
        t = t * 10
        e -= 1
    while t >= 10:
        t = dv(t, 10)
        e += 1
    # 10^e <= x < 10^(e+1); keep digits significant digits
    sh = digits - 1 - e
    if sh >= 0:
        scale = Fr(ipow(10, sh))
    else:
        scale = Fr(1, ipow(10, -sh))
    q = (x * scale).numerator // (x * scale).denominator
    return dv(Fr(q), scale)


def fmt(x, digits=12):
    """decimal string of a Fraction truncated downward (display only)"""
    neg = x < 0
    if neg:
        x = -x
    ip = x.numerator // x.denominator
    rem = x - ip
    ds = ""
    for _ in range(digits):
        rem = rem * 10
        d = rem.numerator // rem.denominator
        ds += str(d)
        rem = rem - d
    return ("-" if neg else "") + str(ip) + "." + ds


# ----------------------------------------------------------------------------
# Euler series
# ----------------------------------------------------------------------------
def pentagonal_terms(M):
    """list of (exponent, coefficient) for E(q)=prod(1-q^n) up to q^M"""
    out = []
    k = 0
    while True:
        done = True
        for kk in ([0] if k == 0 else [k, -k]):
            e = kk * (3 * kk - 1) // 2
            if e <= M:
                out.append((e, -1 if kk % 2 else 1))
                done = False
        if done and k > 0:
            break
        k += 1
    out.sort()
    return out


def mul_sparse(a, terms, M):
    res = [0] * (M + 1)
    for e, c in terms:
        if c == 1:
            for i in range(M + 1 - e):
                res[i + e] += a[i]
        else:
            for i in range(M + 1 - e):
                res[i + e] -= a[i]
    return res


def euler_power(r, M, terms):
    a = [0] * (M + 1)
    a[0] = 1
    for _ in range(r):
        a = mul_sparse(a, terms, M)
    return a


# ----------------------------------------------------------------------------
# PART I.  Euler square: obstruction anatomy
# ----------------------------------------------------------------------------
CSTAR_LO = Fr(114825295084, ipow(10, 12))    # GF-74 certificate (External input)
CSTAR_HI = Fr(114825295086, ipow(10, 12))


def part1_constants():
    say("ext", "c_* in [0.114825295084, 0.114825295086] copied from GF-74 (Iwaniec beta-sieve at kappa=3/4)")
    check("pi enclosure width", PI_HI - PI_LO < Fr(1, ipow(10, 40)))
    check("pi sanity", Fr(314159, 100000) < PI_LO and PI_HI < Fr(314160, 100000))
    third_lo = dv(1, 3 * PI_HI)
    third_hi = dv(1, 3 * PI_LO)
    check("1/(3pi) > 106103/10^6", third_lo > Fr(106103, 10 ** 6))
    check("1/(3pi) < 106104/10^6", third_hi < Fr(106104, 10 ** 6))
    say("encl", "1/(3*pi) in (0.106103, 0.106104): " + fmt(third_lo, 9) + " .. " + fmt(third_hi, 9))
    # K = 3 pi / 4
    k_lo, k_hi = 3 * PI_LO * Fr(1, 4), 3 * PI_HI * Fr(1, 4)
    check("K=3pi/4 in (2.3561,2.3562)", Fr(23561, 10 ** 4) < k_lo and k_hi < Fr(23562, 10 ** 4))
    say("encl", "K_Sel = 3pi/4 in (2.3561, 2.3562)")
    # exact factorisation 3pi/4 = [3 pi sqrt2/16 * 2^{3/4}] * 2^{3/4}: sqrt2 * 2^{3/2} = 4
    check("sqrt2 * 2^(3/2) = 4 (squares)", 2 * ipow(2, 3) == 16 and ipow(4, 2) == 16)
    check("(3 pi/16) * 4 = 3 pi/4", Fr(3, 16) * 4 == Fr(3, 4))
    # K_* from c_*
    ks_lo = Fr(1, 4) * Fr(CSTAR_HI.denominator, CSTAR_HI.numerator)
    ks_hi = Fr(1, 4) * Fr(CSTAR_LO.denominator, CSTAR_LO.numerator)
    q_lo, q_hi = Fr(217722061862, 10 ** 11), Fr(217722061865, 10 ** 11)
    check("GF-74 quoted K enclosure lies inside the interval derived from c_*", ks_lo <= q_lo and q_hi <= ks_hi)
    say("encl", "K_* = 1/(4 c_*) in [" + fmt(ks_lo, 11) + ", " + fmt(ks_hi, 11) + "]  (GF-74's tighter [2.17722061862, 2.17722061865] lies inside)")
    # improvement ratio over 1/(3pi)
    r_lo = CSTAR_LO * 3 * PI_LO
    r_hi = CSTAR_HI * 3 * PI_HI
    check("ratio c_*/(1/(3pi)) in (1.0822,1.0823)", r_lo > Fr(10822, 10 ** 4) and r_hi < Fr(10823, 10 ** 4))
    say("encl", "c_* / (1/(3 pi)) in (1.0822, 1.0823)")
    # Selberg-to-beta ratio A_beta/A_Sel = K_*/K_Sel  (same level)
    ra_lo = ks_lo * Fr(k_hi.denominator, k_hi.numerator)
    ra_hi = ks_hi * Fr(k_lo.denominator, k_lo.numerator)
    check("K_*/K_Sel in (0.9240,0.9241)", Fr(9240, 10 ** 4) < ra_lo and ra_hi < Fr(9241, 10 ** 4))
    say("encl", "K_*/K_Sel = A_beta/A_Sel in (0.9240, 0.9241)")
    # slack decomposition: K / theta^{-3/4} at theta = 1/2 is K / 2^{3/4}; compare through fourth powers K^4 / 8
    sel4_lo, sel4_hi = ipow(k_lo, 4) * Fr(1, 8), ipow(k_hi, 4) * Fr(1, 8)
    check("K_Sel / 2^{3/4} in (1.401,1.402)  [Selberg over 'perfect' at the same level]",
          ipow(Fr(1401, 1000), 4) < sel4_lo and sel4_hi < ipow(Fr(1402, 1000), 4))
    bet4_lo, bet4_hi = ipow(ks_lo, 4) * Fr(1, 8), ipow(ks_hi, 4) * Fr(1, 8)
    check("K_* / 2^{3/4} in (1.294,1.295)  [beta-sieve over 'perfect' at the same level]",
          ipow(Fr(1294, 1000), 4) < bet4_lo and bet4_hi < ipow(Fr(1295, 1000), 4))
    say("encl", "slack beyond the level factor 2^{3/4}: Selberg 1.401..1.402, beta-sieve 1.294..1.295 (benchmark K=1 at level 1)")
    return third_lo, third_hi


def part1_class_B():
    # class B(K): sup_t (t/2 - K t^2/4) = 1/(4K) at t=1/K ; deficit identity K (t-1/K)^2 / 4
    cnt = 0
    for K in (Fr(113, 48), Fr(3), Fr(7, 4), Fr(8), Fr(1)):
        for tn in range(0, 41):
            t = Fr(tn, 8) * Fr(1, 1)
            val = t * Fr(1, 2) - K * t * t * Fr(1, 4)
            check("class B optimisation identity", dv(Fr(1, 4), K) - val == K * (t - dv(1, K)) ** 2 * Fr(1, 4))
            cnt += 1
        tstar = Fr(K.denominator, K.numerator)
        check("max at t=1/K", tstar * Fr(1, 2) - K * tstar * tstar * Fr(1, 4) == dv(Fr(1, 4), K))
    say("exact", "class B optimisation identity verified on %d (K,t) pairs" % cnt)


def part1_level_table():
    """exact thresholds for the level of distribution theta needed by the beta-sieve constant"""
    say("exact", "target tau -> least theta (grid 1/10000) with (2 theta)^{3/4} c_* >= tau, via 4th powers")
    rows = []
    for tau in (Fr(1, 8), Fr(1, 7), Fr(1, 6), Fr(1, 5), Fr(1, 4)):
        # need (2 theta)^3 c^4 >= tau^4 with certified c_lo
        j = 5000
        found = None
        while j <= 12000:
            th = Fr(j, 10000)
            if ipow(2 * th, 3) * ipow(CSTAR_LO, 4) >= ipow(tau, 4):
                found = th
                break
            j += 1
        rows.append((tau, found))
        if found is None:
            say("exact", "  tau=" + str(tau) + ": none up to theta=1.2")
            continue
        check("minimality at theta-1/10000", ipow(2 * (found - Fr(1, 10000)), 3) * ipow(CSTAR_HI, 4) < ipow(tau, 4))
        say("exact", "  tau=" + str(tau) + ": theta_min = " + fmt(found, 4) + ("   (> 1: beyond Elliott-Halberstam level)" if found > 1 else ""))
    # unconditional ceiling data
    check("tau=1/8 needs theta in (0.55,0.56]", rows[0][1] is not None and Fr(55, 100) < rows[0][1] <= Fr(56, 100))
    check("tau=1/4 unreachable for theta<=1", rows[4][1] is None or rows[4][1] > 1)
    # theta=1 values: 2^{3/4}/(3 pi) and 2^{3/4} c_*
    # (2^{3/4}/(3pi))^4 = 8/(3pi)^4
    v4_lo = Fr(8, 81) * Fr(ipow(PI_HI.denominator, 4), ipow(PI_HI.numerator, 4))
    v4_hi = Fr(8, 81) * Fr(ipow(PI_LO.denominator, 4), ipow(PI_LO.numerator, 4))
    check("2^{3/4}/(3pi) in (0.1784,0.1785)", ipow(Fr(1784, 10000), 4) < v4_lo and v4_hi < ipow(Fr(1785, 10000), 4))
    say("encl", "level theta=1, Selberg: 2^{3/4}/(3pi) in (0.1784, 0.1785)  [GF-53 D1.5, reproved]")
    b4_lo = 8 * ipow(CSTAR_LO, 4)
    b4_hi = 8 * ipow(CSTAR_HI, 4)
    check("2^{3/4} c_* in (0.1931,0.1932)", ipow(Fr(1931, 10000), 4) < b4_lo and b4_hi < ipow(Fr(1932, 10000), 4))
    say("encl", "level theta=1, beta-sieve: 2^{3/4} c_* in (0.1931, 0.1932)  [Conditional; GF-53 quoted ~0.1931]")
    # ideal-sieve diagnostic: K = theta^{-3/4}  ->  c = theta^{3/4}/4 ; theta=1/2 -> 2^{-11/4}; fourth power = 2^{-11}
    check("2^{-11/4} in (0.1486,0.1487)", ipow(Fr(1486, 10000), 4) < Fr(1, 2048) < ipow(Fr(1487, 10000), 4))
    say("encl", "ideal-sieve diagnostic at theta=1/2: 2^{-11/4} = 0.14865... in (0.1486, 0.1487)  [heuristic, not a theorem]")
    check("c_* below ideal diagnostic", ipow(CSTAR_HI, 4) < Fr(1, 2048))
    # perfect-sieve level 1: 1/4
    check("level 1 ideal sieve = 1/4 and 1/4 < 1/2", Fr(1, 4) < Fr(1, 2))


def part1_two_sided_model():
    """D1.4 model (GF-53) with H*=60, L=252: forward (predecessor) and reversed (successor) chains"""
    Hs, L = 60, 252
    Dmax = 2016
    ntok = 22

    def gap_tok(i):
        return "U" if i % 2 == 0 else "L"      # even index = '+' endpoint (short gap), odd = '-' (gap L)

    def chain(tokens):
        dist = [0] * (Dmax + 1)
        dist[0] = 1
        u = 0
        rows = []
        for tok in tokens:
            if tok == "L":
                nd = [0] * (Dmax + 1)
                for d in range(Dmax + 1 - L):
                    nd[d + L] = dist[d]
                dist = nd
            else:
                pref = [0] * (Dmax + 2)
                for d in range(Dmax + 1):
                    pref[d + 1] = pref[d] + dist[d]
                nd = [0] * (Dmax + 1)
                for d in range(1, Dmax + 1):
                    lo = d - Hs if d - Hs > 0 else 0
                    nd[d] = pref[d] - pref[lo]
                dist = nd
                u += 1
            rows.append((u, dist))
        utot = u
        num = [0] * (Dmax + 1)
        for (uu, dd) in rows:
            mult = ipow(Hs, utot - uu)
            for d in range(1, Dmax + 1):
                if dd[d]:
                    num[d] += dd[d] * mult
        return num, ipow(Hs, utot)

    arrays = {}
    for name, idx, direction in (("pred+", 0, -1), ("pred-", 1, -1), ("succ+", 0, 1), ("succ-", 1, 1)):
        if direction == -1:
            toks = [gap_tok(idx - j) for j in range(0, ntok)]
        else:
            toks = [gap_tok(idx + j) for j in range(1, ntok + 1)]
        arrays[name] = chain(toks)
    # chain identities (exact arrays)
    for a, b in (("pred+", "succ-"), ("pred-", "succ+")):
        na, da = arrays[a]
        nb, db = arrays[b]
        check("successor chain equals predecessor chain of opposite sign: " + a + "/" + b,
              all(na[d] * db == nb[d] * da for d in range(1, Dmax + 1)))
    say("exact", "model: successor chain of '+' equals predecessor chain of '-' and vice versa (all distances <= 2016)")
    grid = list(range(1, 180)) + list(range(180, 2015, 7)) + [2016]
    nchk = 0
    for name in ("pred+", "pred-", "succ+", "succ-"):
        num, den = arrays[name]
        # cumulative uniform count C(H) = sum_{d<=H} c(d);  triangular T(H) = sum_{d<H}(H-d)c(d)
        cum = [0] * (Dmax + 2)
        for d in range(1, Dmax + 1):
            cum[d] = cum[d - 1] + num[d]
        tri = [0] * (Dmax + 2)
        for H in range(1, Dmax + 1):
            tri[H] = tri[H - 1] + cum[H - 1]        # T(H) = sum_{x<H} C(x)
        for H in grid:
            # uniform: C(H)/den <= H/Hs ; triangular: T(H)/den <= H^2/(2 Hs)
            check("uniform predecessor/successor bound " + name + " H=%d" % H, cum[H] * Hs <= H * den)
            check("triangular predecessor/successor bound " + name + " H=%d" % H, tri[H] * 2 * Hs <= H * H * den)
            nchk += 2
    say("exact", "model with K=113/48: %d uniform/triangular inequalities, forward AND reversed chains" % nchk)


def part1_finite_E2():
    """finite E_2^2 data through 6000: reproduces Phase 25/26 numbers and checks exact window/Bonferroni identities"""
    M = 6000
    terms = pentagonal_terms(M)
    a = euler_power(2, M, terms)
    supp = [n for n in range(M + 1) if a[n] != 0]
    splus = len([n for n in supp if n > 0 and a[n] > 0])
    sminus = len([n for n in supp if n > 0 and a[n] < 0])
    sg = 0
    for i in range(1, len(supp)):
        sg += (1 if a[supp[i]] > 0 else -1) * (supp[i] - supp[i - 1])
    check("S_+ = 1259 (Phase 26)", splus == 1259)
    check("S_- = 1249 (Phase 26)", sminus == 1249)
    check("sum s g = 61 (Phase 25)", sg == 61)
    say("finite", "E_2^2 through 6000: S_+=%d S_-=%d sum s*g=%d (61/6000 = %s)" % (splus, sminus, sg, fmt(Fr(sg, 6000), 6)))
    # exact window identity:  sum_{i>=1} min(g_i,H) = #{n in [0,m_last): exists support point in (n,n+H]}
    # and inclusion-exclusion  = sum_j (-1)^{j-1} sum_n C(C_n, j);  Bonferroni brackets
    m_last = supp[-1]
    inU = [0] * (m_last + 2 * 64 + 2)
    for n in supp:
        inU[n] = 1
    pref = [0] * (len(inU) + 1)
    for n in range(len(inU)):
        pref[n + 1] = pref[n] + inU[n]
    nid = 0
    raws = []
    for H in (1, 2, 3, 5, 8, 13, 21, 34, 55):
        mins = 0
        for i in range(1, len(supp)):
            g = supp[i] - supp[i - 1]
            mins += g if g < H else H
        counts = [pref[n + H + 1] - pref[n + 1] for n in range(0, m_last)]
        I = len([c for c in counts if c > 0])
        check("exact window identity H=%d" % H, I == mins)
        # inclusion-exclusion with binomials
        cmax = max(counts)
        tot = 0
        for j in range(1, cmax + 1):
            sj = 0
            for c in counts:
                if c >= j:
                    b = 1
                    for t in range(j):
                        b = b * (c - t) // (t + 1)
                    sj += b
            tot += sj if j % 2 == 1 else -sj
        check("inclusion-exclusion identity H=%d" % H, tot == mins)
        t1 = sum(counts)
        t2 = sum(c * (c - 1) // 2 for c in counts)
        check("two-term Bonferroni lower bound S_1 - S_2 (class B inequality) H=%d" % H, mins >= t1 - t2)
        check("one-term Bonferroni upper bound S_1 H=%d" % H, mins <= t1)
        # exact boundary-clipped linear term:  sum_n C_n = sum_{m in U, m>=1} min(m, H)   (J1)
        lin = sum((m if m < H else H) for m in supp if m >= 1)
        check("exact clipped linear term H=%d" % H, t1 == lin)
        check("clipped linear term <= H*S", lin <= H * len([m for m in supp if m >= 1]))
        # exact pair term: pair a<b in U (a>=1, b-a<H) lies in max(0, a - max(0, b-H)) windows (n in [0,m_last))
        pair = 0
        raw = 0
        for i in range(len(supp)):
            a_ = supp[i]
            j = i + 1
            while j < len(supp) and supp[j] - a_ < H:
                b_ = supp[j]
                lo_ = b_ - H
                if lo_ < 0:
                    lo_ = 0
                w_ = a_ - lo_
                if w_ > 0:
                    pair += w_
                raw += H - (b_ - a_)
                j += 1
        check("exact clipped pair term (weights max(0, a - max(0, b-H))) H=%d" % H, t2 == pair)
        check("raw weights (H-h) over all pairs overcount the exact pair term (left boundary), H=%d" % H, raw >= pair)
        defect = raw - pair
        Spos = len([m for m in supp if m >= 1])
        check("boundary bound 0 <= H*S - S_1 <= H(H-1)/2, H=%d" % H, 0 <= H * Spos - lin <= H * (H - 1) // 2)
        check("boundary bound 0 <= raw S_2 - S_2 <= H^3/2, H=%d" % H, 0 <= defect <= H * H * H // 2)
        raws.append((H, defect))
        nid += 10
    say("exact", "pair-gap (window / inclusion-exclusion / Bonferroni) identities verified on E_2^2 support, %d assertions" % nid)
    say("finite", "raw-weight minus exact pair term (left-boundary defect) through 6000 by H: %s" % str(raws))
    # J1 counterexample to the raw weights: U = {0,1,2}, H = 2, window domain n in {0,1}
    Uc = (0, 1, 2)
    Hc = 2
    cnt_c = [len([m for m in Uc if n < m <= n + Hc]) for n in range(0, 2)]
    check("window counts for U={0,1,2}, H=2 are (2,1)", cnt_c == [2, 1])
    pair_binom = sum(c * (c - 1) // 2 for c in cnt_c)
    raw_c = sum(Hc - (b_ - a_) for a_ in Uc for b_ in Uc if a_ < b_ and b_ - a_ < Hc)
    exact_c = sum(max(0, a_ - max(0, b_ - Hc)) for a_ in Uc for b_ in Uc if a_ < b_ and b_ - a_ < Hc)
    check("pair binomials sum to 1, raw weight (H-h) gives 2 (adjacent pairs), clipped weight gives 1", pair_binom == 1 and raw_c == 2 and exact_c == 1)
    say("exact", "J1 counterexample U={0,1,2}, H=2: sum_n C(C_n,2) = %d but raw sum of (H-h) over adjacent pairs = %d; clipped weights give %d" % (pair_binom, raw_c, exact_c))


# ----------------------------------------------------------------------------
# PART II.  Higher Euler powers: sharper isolation thresholds
# ----------------------------------------------------------------------------
def singular_sum_check():
    """truncated singular-series lemma, truth-normalised S(h) = 2 C_P prod_{p | h, 3<=p<=P} (p-1)/(p-2) for even h
    (Hardy-Littlewood: #{p <= x : p+h prime} ~ S(h) x / log^2 x).
    Claim: sum_{h<=H, m | h} S(h) <= H (m=2), H/2 (m=4,6), H/4 (m=12)."""
    P = 101
    ps = [p for p in primes_upto(P) if p >= 3]
    CP = Fr(1)
    RP = Fr(1)
    for p in ps:
        CP = CP * (1 - Fr(1, (p - 1) * (p - 1)))
        RP = RP * (1 + Fr(1, p * (p - 2)))
    check("local identity C_P R_P = 1 (exact)", CP * RP == 1)
    for p in ps:
        check("local identity p=%d" % p, (1 - Fr(1, (p - 1) * (p - 1))) * (1 + Fr(1, p * (p - 2))) == 1)
    Hmax = 1500

    def S0(h):
        v = 2 * CP
        for p in ps:
            if h % p == 0:
                v = v * Fr(p - 1, p - 2)
        return v
    nchk = 0
    for m, beta in ((2, Fr(1)), (4, Fr(1, 2)), (6, Fr(1, 2)), (12, Fr(1, 4))):
        cum = Fr(0)
        worst = Fr(0)
        for h in range(m, Hmax + 1, m):
            cum += S0(h)
            check("singular series sum bound m=%d h=%d" % (m, h), cum <= beta * h)
            r = cum * Fr(1, h)
            if r > worst:
                worst = r
            nchk += 1
        say("finite", "m=%2d: max_H (1/H) sum_{m|h<=H} S(h) = %s  (proved bound %s)" % (m, fmt(worst, 6), str(beta)))
    # closed-form algebra of the lemma (exact): sum_d r(d)/lcm(m,d) with r(d)=prod 1/(p-2), R = (4/3) R'
    Rp = dv(RP, 1 + Fr(1, 3))
    check("m=6 algebra: (1/2)(1/3)R' + (1/6)R' = R/4", Fr(1, 2) * Fr(1, 3) * Rp + Fr(1, 6) * Rp == RP * Fr(1, 4))
    check("m=12 algebra: (1/4)(1/3)R' + (1/12)R' = R/8", Fr(1, 4) * Fr(1, 3) * Rp + Fr(1, 12) * Rp == RP * Fr(1, 8))
    check("m=2 bound 1", 2 * CP * RP * Fr(1, 2) == 1)
    check("m=4 bound 1/2", 2 * CP * RP * Fr(1, 4) == Fr(1, 2))
    check("m=6 bound 1/2", 2 * CP * (Fr(1, 2) * Fr(1, 3) * Rp + Fr(1, 6) * Rp) == Fr(1, 2))
    check("m=12 bound 1/4", 2 * CP * (Fr(1, 4) * Fr(1, 3) * Rp + Fr(1, 12) * Rp) == Fr(1, 4))
    say("exact", "singular-series lemma verified for m in {2,4,6,12} up to H=%d, P=%d (%d partial sums)" % (Hmax, P, nchk))

    # AP restriction: sifting local densities g(2), g(3) coincide with the unrestricted ones when m | h, so the
    # restricted bound is the unrestricted bound times pi(x; m, 1)/pi(x) = 1/phi(m)
    def phi(m):
        return len([a for a in range(1, m + 1) if gcd(a, m) == 1])
    check("phi(4), phi(6), phi(12) = 2, 2, 4", (phi(4), phi(6), phi(12)) == (2, 2, 4))
    r6 = Fr(1, 6) * dv(1, Fr(1, 4)) * dv(1, Fr(4, 9))
    u6 = dv(Fr(1, 2), Fr(1, 4)) * dv(Fr(2, 3), Fr(4, 9))
    check("polynomial-sieve local ratio, n=1 mod 6, 6|h : 1/2", dv(r6, u6) == Fr(1, 2))
    r4 = Fr(1, 4) * dv(1, Fr(1, 4))
    u4 = dv(Fr(1, 2), Fr(1, 4))
    check("polynomial-sieve local ratio, n=1 mod 4, 4|h : 1/2", dv(r4, u4) == Fr(1, 2))
    r12 = Fr(1, 12) * dv(1, Fr(1, 4)) * dv(1, Fr(4, 9))
    check("polynomial-sieve local ratio, n=1 mod 12, 12|h : 1/4", dv(r12, u6) == Fr(1, 4))
    say("exact", "AP restriction factor 1/phi(m): 1/2 (m=4), 1/2 (m=6), 1/4 (m=12), matched by the polynomial-sieve local-density ratios")

    # explicit one-dimensional sieve product (J4): sifting the shifted prime endpoints p - h.  At primes l | h the
    # excluded proportion is 0, otherwise 1/(l-1) (l odd); l = 2 divides h for every admissible (even) h.
    # V_h(P) = prod_{2<l<=P, l not| h} (1 - 1/(l-1)) = [prod_{l<=P} (1-1/l)] * S(h), S(h) = 2 C_P prod_{l | h, l>2} (l-1)/(l-2).
    mert = Fr(1, 2)                                   # factor at l = 2
    for p in ps:
        mert = mert * (1 - Fr(1, p))
        check("per-prime identity (l-2)/(l-1) = (1-1/l)(1-1/(l-1)^2), l=%d" % p,
              Fr(p - 2, p - 1) == (1 - Fr(1, p)) * (1 - Fr(1, (p - 1) * (p - 1))))
    nh = 0
    for h in (4, 6, 12, 24, 36, 60, 84, 120, 180, 360, 420, 840, 2310 * 2):
        V = Fr(1)
        for p in ps:
            if h % p != 0:
                V = V * (1 - Fr(1, p - 1))
        check("V_h(P) = prod_{l<=P}(1-1/l) * S(h), h=%d, P=%d" % (h, P), V == mert * S0(h))
        nh += 1
    # level bookkeeping: D = X^{1/2-eps}, z = D^{1/2}  =>  1/log z = 4/((1-2 eps) log X)
    for eps in (Fr(1, 100), Fr(1, 20), Fr(1, 10)):
        check("log z / log X = (1-2 eps)/4 for D = X^(1/2-eps), z = D^(1/2)", (Fr(1, 2) - eps) * Fr(1, 2) == (1 - 2 * eps) * Fr(1, 4))
    say("exact", "one-dimensional sieve product: per-prime identity for %d primes, V_h(P) = prod(1-1/l) S(h) for %d shifts h; level bookkeeping log z = (1-2eps)/4 log X" % (len(ps), nh))


def threshold_table():
    """minimal integer stretch k with C0*c*lambda < 1 where lambda=(w-1)/(2 k ln2), i.e. k ln2 > C0 c (w-1)/2"""
    fams = ((2, 6, "eta(6t)^4"), (3, 4, "eta(4t)^6"), (4, 3, "eta(3t)^8"))
    tiers = (("T0", 64), ("T1", 32), ("T2", 16), ("T3", 8))
    for (tn, Lam, sg, rh, c0) in (("T0", 8, Fr(1), Fr(1), 64), ("T1", 8, Fr(1, 2), Fr(1), 32), ("T2", 8, Fr(1, 2), Fr(1, 2), 16), ("T3", 4, Fr(1, 2), Fr(1, 2), 8)):
        check("C0 = 8 Lam sigma rho for " + tn, 8 * Lam * sg * rh == c0)
    say("exact", "threshold k = least integer with k ln2 > C0 c (w-1)/2 ; C0 = 8*Lam*sigma*rho: T0 (Lam=8,sigma=1,rho=1)=64 [GF-53]; T1 (Lam=8,sigma=1/2,rho=1)=32; T2 (Lam=8,sigma=1/2,rho=1/2)=16; T3 (Lam=4,sigma=1/2,rho=1/2)=8")
    out = {}
    for (w, c, name) in fams:
        for tier, C0 in tiers:
            for mode in ("mod", "euler"):
                cc = 1 if mode == "mod" else c
                need = Fr(C0 * cc * (w - 1), 2)
                k = 1
                while k * LN2_LO <= need:
                    k += 1
                check("threshold minimal %s %s" % (name, tier), (k - 1) * LN2_HI <= need and k * LN2_LO > need)
                out[(w, tier, mode)] = k
    for tier, C0 in tiers:
        mod = [out[(w, tier, "mod")] for w in (2, 3, 4)]
        eul = [out[(w, tier, "euler")] for w in (2, 3, 4)]
        say("exact", "%s (C0=%2d): modular %s   Euler %s" % (tier, C0, str(mod), str(eul)))
    check("T0 = GF-53 thresholds (47,93,139 / 277,370,416)",
          [out[(w, "T0", "mod")] for w in (2, 3, 4)] == [47, 93, 139] and [out[(w, "T0", "euler")] for w in (2, 3, 4)] == [277, 370, 416])
    check("T1", [out[(w, "T1", "mod")] for w in (2, 3, 4)] == [24, 47, 70] and [out[(w, "T1", "euler")] for w in (2, 3, 4)] == [139, 185, 208])
    check("T2", [out[(w, "T2", "mod")] for w in (2, 3, 4)] == [12, 24, 35] and [out[(w, "T2", "euler")] for w in (2, 3, 4)] == [70, 93, 104])
    check("T3", [out[(w, "T3", "mod")] for w in (2, 3, 4)] == [6, 12, 18] and [out[(w, "T3", "euler")] for w in (2, 3, 4)] == [35, 47, 52])
    return out


def tau_table():
    cprime = {2: Fr(1, 5), 3: Fr(2, 25), 4: Fr(1, 22)}
    # regression: GF-53's six published certified values are reproduced by the C0 = 64 formula
    pub = ((2, 47, "0.0000136"), (2, 94, "0.000195"), (3, 93, "0.00000222"), (3, 186, "0.0000781"), (4, 139, "0.000000638"), (4, 278, "0.0000443"))
    for (w, k, txt) in pub:
        lam_lo = Fr(w - 1, 2 * k) * Fr(LN2_HI.denominator, LN2_HI.numerator)
        lam_hi = Fr(w - 1, 2 * k) * Fr(LN2_LO.denominator, LN2_LO.numerator)
        t_lo = (Fr(1, 2) - 32 * lam_hi) * cprime[w] * lam_lo * Fr(1, 2)
        t3 = trunc_down(t_lo, 3)
        digits, dec = txt.split(".")
        pubv = Fr(int(dec), ipow(10, len(dec)))
        check("reproduces GF-53 published bound tau_{%d,%d}" % (w, k), t3 == pubv)
    say("exact", "GF-53 published tau_{w,k} (six values) reproduced by the C0 = 64 formula: normalisation confirmed")
    say("exact", "theorem: tau >= E(lam) = (1/2 - (C0/2) lam) c'_w lam / 2  (lam = (w-1)/(2 k ln 2); c*lam in the Euler index); each printed v is a downward 3-digit truncation of an exact rational lower bound E_lo <= E, so tau >= E >= E_lo > v (strict, checked)")
    for C0 in (64, 32, 16, 8):
        for lam in (Fr(1, 2 * C0), Fr(1, 3 * C0), Fr(1, 5 * C0), Fr(1, 4 * C0)):
            lhs = Fr(1, 16 * C0) - (Fr(1, 2) - Fr(C0, 2) * lam) * lam * Fr(1, 2)
            check("extremum identity C0=%d" % C0, lhs == Fr(C0, 4) * (lam - Fr(1, 2 * C0)) ** 2)
    say("exact", "tau_max = c'_w/(16 C0): c'_w/1024, c'_w/512, c'_w/256, c'_w/128 for C0 = 64, 32, 16, 8; cap min(1/4, tau/2) inactive")
    rows = []
    specs = (("T2", 16, ((2, (12, 24, 48, 96)), (3, (24, 48, 96, 192)), (4, (35, 70, 140, 280)))),
             ("T3", 8, ((2, (6, 12, 24, 48)), (3, (12, 24, 48, 96)), (4, (18, 36, 72, 144)))))
    for tier, C0, spec in specs:
        for (w, ks) in spec:
            for k in ks:
                lam_lo = Fr(w - 1, 2 * k) * Fr(LN2_HI.denominator, LN2_HI.numerator)
                lam_hi = Fr(w - 1, 2 * k) * Fr(LN2_LO.denominator, LN2_LO.numerator)
                check("window requires C0*lam<1 (%s,w=%d,k=%d)" % (tier, w, k), C0 * lam_hi < 1)
                tau_lo = (Fr(1, 2) - Fr(C0, 2) * lam_hi) * cprime[w] * lam_lo * Fr(1, 2)
                check("tau positive", tau_lo > 0)
                check("tau below cap c'/(16 C0)", (Fr(1, 2) - Fr(C0, 2) * lam_lo) * cprime[w] * lam_hi * Fr(1, 2) <= cprime[w] * Fr(1, 16 * C0) + Fr(1, 10 ** 15))
                t3 = trunc_down(tau_lo, 3)
                check("truncation is a lower bound", t3 <= tau_lo)
                check("analytic lower expression strictly exceeds the printed certificate", t3 < tau_lo)
                rows.append((tier, w, k, t3))
                say("exact", "  %s w=%d modular k=%3d : tau >= E >= E_lo > %s" % (tier, w, k, fmt(t3, 9)))
    # Euler-index prime parts: stretch k/c, i.e. lam -> c*lam and outer factor c (same as modular with lam_eff = c lam)
    especs = (("T2", 16, ((2, 6, 70), (3, 4, 93), (4, 3, 104))), ("T3", 8, ((2, 6, 35), (3, 4, 47), (4, 3, 52))))
    for tier, C0, ks in especs:
        for (w, c, k) in ks:
            lam_eff_lo = Fr(c * (w - 1), 2 * k) * Fr(LN2_HI.denominator, LN2_HI.numerator)
            lam_eff_hi = Fr(c * (w - 1), 2 * k) * Fr(LN2_LO.denominator, LN2_LO.numerator)
            check("Euler window", C0 * lam_eff_hi < 1)
            tau_lo = (Fr(1, 2) - Fr(C0, 2) * lam_eff_hi) * cprime[w] * lam_eff_lo * Fr(1, 2)
            check("Euler tau positive", tau_lo > 0)
            t3 = trunc_down(tau_lo, 3)
            check("truncation is a lower bound", t3 <= tau_lo)
            check("analytic lower expression strictly exceeds the printed certificate (Euler)", t3 < tau_lo)
            rows.append((tier + "E", w, k, t3))
            say("exact", "  %s Euler-index prime part r=%d (w=%d, c=%d) k=%3d : tau >= E >= E_lo > %s" % (tier, 2 * w, w, c, k, fmt(t3, 9)))
    return rows


def serre_classification():
    M = 2000
    terms = pentagonal_terms(M)
    spf_cap = 24 * M + 40
    spf = spf_table(spf_cap)
    say("finite", "Serre's even-power list {2,4,6,8,10,14,26} (and the examples r=1,3): exact expansions of E(q)^r through q^%d -- a finite replication of Serre's global support results for 10, 14, 26 (Serre sec. 2.5-2.7), not a new classification" % M)
    # helper: allowed-set predicates on the modular index m
    def odd_exp_prime(m, cond):
        f = factor(m, spf)
        for p, e in f.items():
            if p in (2, 3):
                continue
            if cond(p) and e % 2 == 1:
                return True
        return False
    inert_qi = lambda p: p % 4 == 3
    inert_q3 = lambda p: p % 3 == 2
    notprime_ok = lambda p: p % 12 != 1
    table = []
    # r=1: generalized pentagonal ; r=3: triangular (exact support sets)
    a1 = euler_power(1, M, terms)
    pent = set(e for e, c in terms)
    check("E^1 support = generalized pentagonal numbers", set(n for n in range(M + 1) if a1[n] != 0) == pent)
    a3 = euler_power(3, M, terms)
    tri = set()
    k = 0
    while k * (k + 1) // 2 <= M:
        tri.add(k * (k + 1) // 2)
        k += 1
    check("E^3 support = triangular numbers", set(n for n in range(M + 1) if a3[n] != 0) == tri)
    check("E^3 coefficients (-1)^k (2k+1)", all(a3[k * (k + 1) // 2] == (-1) ** k * (2 * k + 1) for k in range(0, 62) if k * (k + 1) // 2 <= M))
    table.append((1, len(pent), "pentagonal", "sqrt X"))
    table.append((3, len(tri), "triangular", "sqrt X"))
    # r=2: 12n+1 ; every prime = 5,7,11 mod 12 to even exponent
    a2 = euler_power(2, M, terms)
    sup2 = [n for n in range(M + 1) if a2[n] != 0]
    allowed2 = [n for n in range(M + 1) if not odd_exp_prime(12 * n + 1, notprime_ok)]
    check("E^2 support = {12n+1 = v^2 u : v from 5,7,11 mod 12, u from 1 mod 12}", sup2 == allowed2)
    table.append((2, len(sup2), "p = 1 (12) split (Klein four)", "X/(log X)^{3/4}"))
    # r=4,6,8: eigenforms
    spec = {4: (6, 1, 4, "Q(sqrt-3)", inert_q3), 6: (4, 1, 6, "Q(i)", inert_qi), 8: (3, 1, 8, "Q(sqrt-3)", inert_q3)}
    for r in (4, 6, 8):
        cc, sh, _, field, cond = spec[r]
        a = euler_power(r, M, terms)
        sup = [n for n in range(M + 1) if a[n] != 0]
        allowed = [n for n in range(M + 1) if not odd_exp_prime(cc * n + 1, cond)]
        check("E^%d support law (CM %s, index %dn+1)" % (r, field, cc), sup == allowed)
        table.append((r, len(sup), "CM " + field + ", m=%dn+1" % cc, "X/(log X)^{1/2}"))
    # r=10,14: new identification, finite certificate; r=26 union
    a10 = euler_power(10, M, terms)
    sup10 = [n for n in range(M + 1) if a10[n] != 0]
    allowed10 = [n for n in range(M + 1) if not odd_exp_prime(24 * n + 10, inert_qi)]
    check("E^10 support = Q(i)-type set for m=24n+10", sup10 == allowed10)
    table.append((10, len(sup10), "CM Q(i)-type, m=24n+10", "X/(log X)^{1/2}"))
    a14 = euler_power(14, M, terms)
    sup14 = [n for n in range(M + 1) if a14[n] != 0]
    allowed14 = [n for n in range(M + 1) if not odd_exp_prime(24 * n + 14, inert_q3)]
    check("E^14 support = Q(sqrt-3)-type set for m=24n+14", sup14 == allowed14)
    table.append((14, len(sup14), "CM Q(sqrt-3)-type, m=24n+14", "X/(log X)^{1/2}"))
    a26 = euler_power(26, M, terms)
    sup26 = set(n for n in range(M + 1) if a26[n] != 0)
    u26 = [n for n in range(M + 1) if (not odd_exp_prime(24 * n + 26, inert_qi)) or (not odd_exp_prime(24 * n + 26, inert_q3))]
    both26 = [n for n in range(M + 1) if (not odd_exp_prime(24 * n + 26, inert_qi)) and (not odd_exp_prime(24 * n + 26, inert_q3))]
    check("E^26 support contained in the union of the Q(i)-type and Q(sqrt-3)-type sets, m=24n+26", sup26 <= set(u26))
    zeros26 = [n for n in u26 if n not in sup26]
    check("E^26 zeros inside the union occur only where both types hold", all(n in set(both26) for n in zeros26))
    table.append((26, len(sup26), "support contained in union of Q(i)- and Q(sqrt-3)-types, m=24n+26", "X/(log X)^{1/2}"))
    # nine intersection zeros: 12n+13 is a square whose prime factors are all = -1 mod 12 (Serre's second condition shape)
    for n in zeros26:
        t_ = 12 * n + 13
        s_ = isqrt(t_)
        fz = factor(s_, spf) if s_ > 1 else {}
        check("E^26 zero n=%d: 12n+13 = %d is a perfect square" % (n, t_), s_ * s_ == t_)
        check("E^26 zero n=%d: all prime factors of sqrt(12n+13) are = 11 mod 12" % n, all(q_ % 12 == 11 for q_ in fz))
    say("finite", "E^26 zeros n in %s: 12n+13 = square of a number whose prime factors are all = -1 mod 12 (e.g. n=1219: 12n+13 = 11^4)" % str(zeros26))
    check("n=1219: 12n+13 = 11^4", 12 * 1219 + 13 == 11 ** 4)
    say("finite", "E^26: support %d, union set %d (support is CONTAINED in it), intersection (both types) %d, deletions inside the union %d: %s" %
        (len(sup26), len(u26), len(both26), len(zeros26), str(zeros26)))
    for r, cnt, desc, ex in table:
        say("finite", "  r=%2d  support count %4d / %d   %s   expected X-scale %s" % (r, cnt, M + 1, desc, ex))
    # r=12 and r=16 are NOT lacunary: positive density of nonzero coefficients on all residues
    for r in (12, 16, 18, 20, 24):
        a = euler_power(r, M, terms)
        nz = len([n for n in range(M + 1) if a[n] != 0])
        check("E^%d is not lacunary in range (support density > 0.9)" % r, nz * 10 > 9 * (M + 1))
    say("finite", "non-lacunary controls r=12,16,18,20,24: support density > 0.9 on [0,%d]" % M)
    # coefficient size: bit lengths (overlap regime)
    for r, wgt in ((4, 2), (6, 3), (8, 4), (10, 5), (14, 7), (26, 13)):
        a = euler_power(r, M, terms)
        mx = max(abs(x) for x in a)
        say("finite", "  r=%2d weight %2d : max |c(n)| through %d has %d bits" % (r, wgt, M, mx.bit_length()))
    return table


# ----------------------------------------------------------------------------
# PART III.  Prime subseries of eta(12 tau)^2 (weight one)
# ----------------------------------------------------------------------------
def weight_one_prime_subseries():
    Pmax = 40000
    nmax = (Pmax - 1) // 12
    terms = pentagonal_terms(nmax)
    a = euler_power(2, nmax, terms)
    pr = primes_upto(Pmax)
    p12 = [p for p in pr if p % 12 == 1]
    # a(p) = +-2 for every prime p = 1 mod 12 ; sign +1 iff p = x^2 + 36 y^2, -1 iff p = 4 x^2 + 9 y^2
    def rep(p, A, B):
        y = 0
        while B * y * y <= p:
            r = p - B * y * y
            if r % A == 0:
                q = r // A
                s = isqrt(q)
                if s * s == q:
                    return True
            y += 1
        return False
    npos = nneg = 0
    for p in p12:
        v = a[(p - 1) // 12]
        check("a(p)=+-2 at p=%d" % p, v in (2, -2))
        r1 = rep(p, 1, 36)
        r2 = rep(p, 4, 9)
        check("exactly one of x^2+36y^2, 4x^2+9y^2 represents p=%d" % p, r1 != r2)
        check("sign rule at p=%d" % p, (v == 2) == r1)
        if v == 2:
            npos += 1
        else:
            nneg += 1
    say("finite", "primes 1 mod 12 up to %d: %d with a=+2 (x^2+36y^2), %d with a=-2 (4x^2+9y^2); every a(p)=+-2" % (Pmax, npos, nneg))
    # digit identity for y_k = sum_{p=1 mod 12} a(p) 2^{-k p}
    for k in (1, 2, 3):
        pl = [p for p in p12 if p <= 6000]
        Pn = k * (pl[-1] + 400)
        I = 0
        for p in pl:
            I += a[(p - 1) // 12] * ipow(2, Pn - k * p)
        frac = I % ipow(2, Pn)
        bits = [(frac >> (Pn - 1 - i)) & 1 for i in range(Pn)]      # bits[i] = digit number i+1
        wp = wm = 0
        okrun = 0
        for i in range(1, len(pl)):
            lo = k * pl[i - 1] + 3
            hi = k * pl[i] - 3
            sgn = a[(pl[i] - 1) // 12]
            want = 0 if sgn > 0 else 1
            for pos in range(lo, hi):
                check("digit run before p=%d (k=%d) pos %d" % (pl[i], k, pos), bits[pos - 1] == want)
                okrun += 1
            if sgn > 0:
                wp += k * (pl[i] - pl[i - 1])
            else:
                wm += k * (pl[i] - pl[i - 1])
        tot = wp + wm
        ones = sum(bits[: k * pl[-1]])
        say("finite", "y_%d: gap-weighted mass W_+/N=%s W_-/N=%s  (finite; ones-frequency in first %d digits = %s); %d run digits verified" %
            (k, fmt(Fr(wp, tot), 4), fmt(Fr(wm, tot), 4), k * pl[-1], fmt(Fr(ones, k * pl[-1]), 4), okrun))
    # first-order constant for the prime subseries, truth-normalised S(h); Lam = sieve constant relative to the
    # Hardy-Littlewood value (Lam = 8 polynomial Selberg, Lam = 4 Bombieri-Davenport with BV)
    rho = Fr(1, 4)                     # density of support primes: 1/(4 log N)
    ssig = Fr(1, 8)                    # sign-sigma primes: N/(8 log N)
    for Lam in (8, 4):
        c_ap = Fr(Lam) * Fr(1, 4)      # AP restriction p = 1 (12): factor 1/phi(12)
        c_sign = c_ap * Fr(1, 2)       # Frobenius sign class sigma: half of the primes 1 mod 12
        sum_s = Fr(1, 4)               # sum_{12|h<=H} S(h) <= H/4
        per_h = c_sign * sum_s         # (1/H) sum_h P_h^sigma <= per_h * N / log^2 N
        K = dv(per_h, rho * ssig)
        check("first-order constant K = Lam = %d" % Lam, K == Lam)
        say("exact", "weight-one prime subseries, Lam=%d: K = %s, lower digit frequency 1/(4K) = %s, upper <= %s" %
            (Lam, str(K), str(dv(Fr(1, 4), K)), str(1 - dv(Fr(1, 4), K))))
    check("1/16 < c_* (weaker than the E_2^2 bound, as expected)", Fr(1, 16) < CSTAR_LO)
    # finite restricted-pair measurement
    X = 200000
    prs = primes_upto(X + 400)
    isp = bytearray(len(prs) and (X + 401))
    for p in prs:
        if p <= X + 400:
            isp[p] = 1
    allp = {4: 0, 8: 0}
    for h in (4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60, 64, 68, 72, 76, 80, 84, 88, 92, 96):
        na = nr = 0
        for p in prs:
            if p > X:
                break
            if p > 2 and isp[p + h]:
                na += 1
                if p % 4 == 1:
                    nr += 1
        allp[4] = allp[4] + na
        allp[8] = allp[8] + nr
    ratio = Fr(allp[8], allp[4])
    check("finite restricted/unrestricted pair ratio near 1/2", Fr(9, 20) < ratio < Fr(11, 20))
    say("finite", "primes <= %d, 4|h<=96: pairs both 1 mod 4 / all pairs = %d/%d = %s (Selberg local ratio 1/2)" % (X, allp[8], allp[4], fmt(ratio, 4)))


def main():
    audit_source()
    say("exact", "pi enclosure width < 10^-40; ln2 enclosure width < 2^-80")
    check("ln2 enclosure", Fr(693147, 10 ** 6) < LN2_LO and LN2_HI < Fr(693148, 10 ** 6))
    part1_constants()
    part1_class_B()
    part1_level_table()
    part1_two_sided_model()
    part1_finite_E2()
    singular_sum_check()
    threshold_table()
    tau_table()
    serre_classification()
    weight_one_prime_subseries()
    print("TOTAL exact assertions passed: %d" % CHECKS)
    print("EXIT 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
