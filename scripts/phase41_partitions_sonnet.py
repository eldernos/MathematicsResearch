#!/usr/bin/env python3
"""Phase 41 / Wave I / Track A (Sonnet): exact verifier for notes/phase41/w1-partitions-sonnet.md.

Standard library only.  Exact arithmetic only (int and Fraction): no floating point, no true
division, no math/random/decimal.  Section 0 is an internal AST audit of this very file that rejects
float/complex literals, float()/complex()/eval()/exec()/compile()/__import__(), true division,
negative constant exponents, forbidden imports, and any call to open() other than its own single
read of __file__.

Scope of the audit: it is script-local.  It does NOT cover the transitive standard-library import
closure; in particular fractions.py contains floating-point constants and mixed-number fallback paths
(and math/_decimal are in the closure).  The checks here only exercise int/Fraction operands, which
never reach those paths, but that is an observation about this run and not part of the audit.

Every printed check is a FINITE computation for the stated finite sample.  Nothing here proves an
asymptotic statement; the theorems of the note are paper proofs (or external inputs) and are only
*illustrated* here.  Cross-model review is not independent human peer review.

Sections (names match the note):
  S1 Fermat self-similarity and dyadic lifts           (Lemma 1.1, 1.2)
  S2 collision lemma, Dias da Silva-Hamidoune sanity   (Lemma 1.3, External input 1.4)
  S3 pool-covering certificates, rho_pool, Z(p), C(p)  (Thm 2.1, Cor 2.2, Hyp. H)
  S4 explicit stage constructions, exact and modular   (Thm 2.1 construction, Construction G)
  S5 lower bound: numerator-prime identity and census  (Thm 3.1)
  S6 A4: factorial top-pair theorem, polar-set tests   (Thm 5.1-5.3)
  S7 A6: reduced exponents, overlap, odd denominators  (Sec. 6)

Run:  python -B scripts/phase41_partitions_sonnet.py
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

def isqrt(n):
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            return x
        x = y


def ilog2(n):
    return n.bit_length() - 1


def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(n + 1) if s[i]]


LIM = 300000
SPF = list(range(LIM + 1))
_i = 2
while _i * _i <= LIM:
    if SPF[_i] == _i:
        for _j in range(_i * _i, LIM + 1, _i):
            if SPF[_j] == _j:
                SPF[_j] = _i
    _i += 1


def fac(n):
    d = {}
    while n > 1:
        p = SPF[n]
        d[p] = d.get(p, 0) + 1
        n //= p
    return d


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def rmod(m, p, base=2):
    """universal helper residue (m * base^m)^(-1) mod p"""
    return pow(m * pow(base, m, p) % p, -1, p)


def rot(mask, r, p, full):
    return ((mask << r) | (mask >> (p - r))) & full


def is_dyadic(fr):
    d = fr.denominator
    return d & (d - 1) == 0


def a_term(n):
    return Fraction(1, n * (1 << n))


# --------------------------------------------------------------------------------------------
# S1. Fermat self-similarity and dyadic lifts
# --------------------------------------------------------------------------------------------

def s1_fermat():
    banner("S1. Fermat self-similarity p^e a_{p^e m} = a_m (mod p), and dyadic lifts")
    cnt = 0
    for p in (3, 5, 7, 11, 13):
        for e in (1, 2):
            q = p ** e
            for m in range(1, 13):
                if m % p == 0:
                    continue
                n = q * m
                fr = q * a_term(n)               # = 1/(m 2^n), p-integral
                ok(fr.denominator % p != 0, "p-integrality p=%d e=%d m=%d" % (p, e, m))
                lhs = fr.numerator * pow(fr.denominator, -1, p) % p
                ok(lhs == rmod(m, p), "Fermat reduction p=%d e=%d m=%d" % (p, e, m))
                cnt += 1
    print("Lemma 1.1: %d (p,e,m) checks, p^e a_{p^e m} = (m 2^m)^(-1) mod p for p in {3,..,13}, e in {1,2}" % cnt)
    cnt = 0
    for p in (5, 7, 11, 13, 17):
        for j in range(0, 6):
            Bj = pow(2, 1 << j, p)
            for k in range(1, p):
                m = k << j
                lhs = rmod(m, p)
                rhs = pow((k * (1 << j) % p) * pow(Bj, k, p) % p, -1, p)
                ok(lhs == rhs, "dyadic lift p=%d j=%d k=%d" % (p, j, k))
                cnt += 1
    print("Lemma 1.2: %d dyadic-lift identities (m 2^m)^(-1) = (k 2^j B_j^k)^(-1), m=k 2^j, B_j=2^(2^j) (mod p)" % cnt)
    key("S1_fermat_checks", COUNT["exact"])


# --------------------------------------------------------------------------------------------
# S2. collision lemma and Dias da Silva-Hamidoune sanity
# --------------------------------------------------------------------------------------------

def s2_collision():
    banner("S2. collision lemma (<= L-1 colliding pairs), distinct-residue density L^2/(3L-2)")
    worst = None
    total = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 29):
        for j in range(0, 4):
            c = 1 << j
            B = pow(2, 1 << j, p)
            seq = {}
            for k in range(1, p * (p - 1) + 1):
                if k % p:
                    seq[k] = pow(c * k % p * pow(B, k, p) % p, -1, p)
            for L in range(2, p):
                for k0 in range(1, p * (p - 1) + 1):
                    ks = [k0 + t for t in range(L)]
                    if any(k % p == 0 for k in ks):
                        continue
                    vals = [seq[(k - 1) % (p * (p - 1)) + 1] for k in ks]
                    cnt = {}
                    for v in vals:
                        cnt[v] = cnt.get(v, 0) + 1
                    pairs = sum(s * (s - 1) // 2 for s in cnt.values())
                    d = len(cnt)
                    ok(pairs <= L - 1, "collision pair bound p=%d j=%d L=%d" % (p, j, L))
                    ok(d * (3 * L - 2) >= L * L, "distinct density p=%d j=%d L=%d" % (p, j, L))
                    total += 1
                    if worst is None or d * 1000 // L < worst[0]:
                        worst = (d * 1000 // L, p, j, L, d)
    print("Lemma 1.3: %d windows (p<=29, lifts j<=3, every start mod p(p-1)): pairs <= L-1 and d >= L^2/(3L-2)" % total)
    print("smallest observed d/L (per mille): %d at p=%d j=%d L=%d (d=%d); the lemma only needs > 1/3" % worst)
    key("S2_min_density_permille", worst[0])
    # Dias da Silva-Hamidoune: exhaustive sanity for tiny p (External input, finite replication only)
    checked = 0
    for p in (5, 7, 11):
        elems = list(range(p))
        for d in range(2, p + 1):
            for A in itertools.combinations(elems, d):
                for s in range(1, d):
                    sums = set()
                    for sub in itertools.combinations(A, s):
                        sums.add(sum(sub) % p)
                    ok(len(sums) >= min(p, s * (d - s) + 1), "DdSH p=%d A=%s s=%d" % (p, A, s))
                    checked += 1
    print("External input 1.4 (Dias da Silva-Hamidoune 1994): exhaustive replication for all subsets of F_p, p in {5,7,11}: %d (A,s) cases" % checked)
    key("S2_ddsh_cases", checked)


# --------------------------------------------------------------------------------------------
# S3. pool covering certificates
# --------------------------------------------------------------------------------------------

def least_prime_factor(b):
    return min(fac(b).keys())


def rfree_part(m, r):
    while m % r == 0:
        m //= r
    return m


def res_gen(m, p, b, u):
    """universal helper residue of a_n = u^n/(n b^n):  p^e a_{p^e m} = u^m (m b^m)^(-1) (mod p), p not dividing b u"""
    return pow(m * pow(b, m, p) % p, -1, p) * pow(u, m, p) % p


def pool_cover(p, w, b=2, u=1):
    """subset sums of {res(m): w<m<=r^2 w, r-free part of m < p} cover F_p ?  (r = least prime factor of b)"""
    r = least_prime_factor(b)
    full = (1 << p) - 1
    mask = 1
    for m in range(w + 1, r * r * w + 1):
        if rfree_part(m, r) >= p:
            continue
        mask |= rot(mask, res_gen(m, p, b, u), p, full)
        if mask == full:
            return True
    return mask == full


def pool_size(p, w, b=2):
    r = least_prime_factor(b)
    return sum(1 for m in range(w + 1, r * r * w + 1) if rfree_part(m, r) < p)


def dmin(L):
    return (L * L + 3 * L - 3) // (3 * L - 2)          # ceil(L^2/(3L-2))


def p1_threshold(r):
    """Cutoff P1(r) = ceil(36 r^6 / (r^2-1)^2) for the small-prime checks."""
    den = (r * r - 1) ** 2
    return (36 * r ** 6 + den - 1) // den


def r1_chain_ok(p, r):
    """R1 chain: w >= 2*ceil(sqrt p)+4, L=(r^2-1)w, d=ceil(L^2/(3L-2)) satisfies floor(d^2/4) >= p-1 (exact integers)"""
    s = isqrt(p - 1) + 1 if p > 1 else 1               # ceil(sqrt p)
    w = 2 * s + 4
    L = (r * r - 1) * w
    d = dmin(L)
    return d >= w + 1 and (d * d) // 4 >= p - 1


def r2_chain_ok(p, r, y):
    """Check the R2 proof at the rational cutoff y, including the floors in the lifted length."""
    L = (r * y) // 1 - y // r
    length_bound = Fraction(r * r - 1, r) * y - 1
    cutoff_bound = Fraction((r * r - 1) * p - r ** 3, 3 * r ** 3)
    distinct_bound = cutoff_bound if r <= 3 else Fraction(1, 3) * length_bound
    if (r, p) == (2, 257):
        sufficient = distinct_bound >= 31
    else:
        sufficient = distinct_bound > 0 and distinct_bound ** 2 > 4 * p
    d = dmin(L)
    return L > length_bound and Fraction(L, 3) > cutoff_bound and sufficient and (d * d) // 4 >= p - 1


def s3_pools():
    banner("S3. pool-covering certificates (Thm 2.1, finite part), rho_pool, Z(p), C(p)")
    # (a) certificate for odd primes p<300 (radix 2): w from isqrt(4p) to (p-1)/2 covering; w>=(p-1)/2 has >= p-1 elements
    prs = [p for p in primes_upto(299) if p > 2]
    nchecks = 0
    for p in prs:
        for w in range(isqrt(4 * p), (p - 1) // 2 + 1):
            ok(pool_cover(p, w), "pool covering p=%d w=%d" % (p, w))
            nchecks += 1
        for w in range((p - 1) // 2, 4 * p):
            ok(pool_size(p, w) >= p - 1, "pool size >= p-1 p=%d w=%d" % (p, w))
            nchecks += 1
    print("Thm 2.1 finite part: %d pool checks for the %d odd primes p<300 (analytically only p<P1(2)=256 is needed; 300 is a superset)" % (nchecks, len(prs)))
    key("S3_pool_checks", nchecks)
    # (b) arithmetic part of the DdSH regime: ALL-PRIME analytic argument, exact-integer sanity replay
    P1 = {r: p1_threshold(r) for r in (2, 3, 5, 7)}
    ok(P1 == {2: 256, 3: 411, 5: 977, 7: 1839}, "analytic thresholds P1(r) = ceil(36 r^6/(r^2-1)^2): %s" % P1)
    ok(all(P1[r] <= 46 * r * r for r in (3, 5, 7)) and P1[2] == 256, "P1(r) <= 46 r^2 (r >= 3), P1(2) = 256")
    for r in (2, 3, 5, 7):
        numerator = 36 * r ** 6
        denominator = (r * r - 1) ** 2
        ok((P1[r] - 1) * denominator < numerator <= P1[r] * denominator, "P1(%d) rounds the small-prime cutoff up" % r)
    arith = 0
    for r in (2, 3, 5, 7):
        for p in primes_upto(200000):
            if p > 2:
                ok(r1_chain_ok(p, r), "R1 chain p=%d r=%d" % (p, r))
                arith += 1
                if p >= P1[r]:
                    y = max(Fraction(p, r * r), 2 * isqrt(p) + 4)
                    ok(r2_chain_ok(p, r, y), "R2 chain p=%d r=%d y=%s" % (p, r, y))
                    arith += 1
    print("Thm 2.1/4.1 arithmetic part: R1 checks d >= w+1; R2 checks L > (r-1/r)y-1 and the DdSH bound at y = max(p/r^2, 2 floor(sqrt p)+4). "
          "Exact replay for r in {2,3,5,7} and odd primes p <= 200000 (R2 for p >= P1(r)): %d checks" % arith)
    print("analytic thresholds P1(r) = ceil(36 r^6/(r^2-1)^2): %s" % sorted(P1.items()))
    for r in (2, 3, 5, 7):
        key("S3_P1_r%d" % r, P1[r])
    key("S3_arith_checks", arith)
    # (a') the finite certificate F(b,u): pole primes p < P1(r) (Thm 4.1 finite part)
    gen = {}
    for (b, u) in ((3, 1), (3, 2), (4, 1), (5, 2), (6, 1), (10, 3), (12, 5)):
        r = least_prime_factor(b)
        cnt = 0
        for p in primes_upto(P1[r] - 1):
            if (b * u) % p == 0:
                continue                                 # p | b is free, p | u has no pole for sigma = 1
            wtop = (p - 1 + r - 1) // r                   # ceil((p-1)/r): R3 (r w >= p-1) starts here
            for w in range(isqrt(4 * p), wtop):
                ok(pool_cover(p, w, b, u), "pool covering b=%d u=%d p=%d w=%d" % (b, u, p, w))
                cnt += 1
            for w in range(wtop, wtop + 4 * r * r):
                ok(pool_size(p, w, b) >= p - 1, "pool size b=%d p=%d w=%d" % (b, p, w))
                cnt += 1
        gen[(b, u)] = (r, P1[r], cnt)
    print("Thm 4.1 finite part F(b,u) (b,u): (r, P1(r), #checks) = %s" % sorted(gen.items()))
    key("S3_general_radix_checks", sum(v[2] for v in gen.values()))
    # (c) rho_pool(p): least rho such that every w>=rho has a covering pool (w >= p/2 is automatic)
    best = (0, 0)
    hist = {}
    for p in primes_upto(1500):
        if p < 3:
            continue
        rho = 1
        for w in range(1, (p + 1) // 2):
            if not pool_cover(p, w):
                rho = w + 1
        hist[rho] = hist.get(rho, 0) + 1
        ok(8 ** rho >= p, "counting lower bound: a pool of 3w elements has at most 8^w subset sums, p=%d" % p)
        ok(rho <= ilog2(p) // 3 + 3, "rho_pool(p) <= floor(floor(log2 p)/3) + 3 = floor(log2 p / 3) + 3 on the sample p=%d" % p)
        if rho > best[0]:
            best = (rho, p)
    print("rho_pool(p) for odd primes p<=1500: max %d at p=%d; histogram %s" % (best[0], best[1], sorted(hist.items())))
    key("S3_rho_pool_max_p1500", best[0])
    key("S3_rho_pool_argmax", best[1])
    ok(best[0] <= 8, "rho_pool small on the sample")
    # (d) single-target Z(p) and full-coverage C(p) radii for the universal sequence, p < 30000
    Zmax = (0, 0)
    Cmax = (0, 0)
    ratio = (0, 0, 0)                                    # (1000*C/floor(log2 p), p, C)
    zfail = []                                           # primes where Z(p) > 1.5 log2 p   <=>  2^(2Z) > p^3
    cfail = []                                           # primes where C(p) > 1.5 log2 p
    zc = {}
    for p in primes_upto(30000):
        if p < 5:
            continue
        full = (1 << p) - 1
        t = (-rmod(1, p)) % p
        mask = 1
        Z = None
        C = None
        for R in range(2, p):
            mask |= rot(mask, rmod(R, p), p, full)
            if Z is None and (mask >> t) & 1:
                Z = R
            if mask == full:
                C = R
                break
        ok(Z is not None and C is not None and Z <= C, "radii p=%d" % p)
        zc[p] = (Z, C)
        if Z > Zmax[0]:
            Zmax = (Z, p)
        if C > Cmax[0]:
            Cmax = (C, p)
        r = C * 1000 // ilog2(p)
        if r > ratio[0]:
            ratio = (r, p, C)
        if (1 << (2 * Z)) > p ** 3:
            zfail.append(p)
        if (1 << (2 * C)) > p ** 3:
            cfail.append(p)
    print("single-target Z(p): max %d at p=%d; full coverage C(p) (all targets): max %d at p=%d, p<30000" % (Zmax + Cmax))
    print("max C(p)/floor(log2 p) = %d/1000 at p=%d (C=%d); this ratio is the finite maximum of C(p)/floor(log2 p), attained at the smallest primes" % ratio)
    ok(zc[5] == (2, 4) and zc[7] == (6, 6), "exact radius pairs (Z,C): p=5 -> (2,4), p=7 -> (6,6)")
    ok(7 in zfail and 5 in cfail and 7 in cfail, "the individual bounds Z(p), C(p) <= 1.5 log2 p FAIL (e.g. Z at p=7, C at p=5, 7): Z at p in %s, C at p in %s" % (zfail, cfail))
    key("S3_Z_fail_count_p30000", len(zfail))
    key("S3_C_fail_count_p30000", len(cfail))
    key("S3_C_fail_last", cfail[-1])
    ok((1 << (2 * Zmax[0])) <= Zmax[1] ** 3 and (1 << (2 * Cmax[0])) <= Cmax[1] ** 3,
       "at their arguments the maxima satisfy max Z <= 1.5 log2(18539) and max C <= 1.5 log2(27919) (exact: 2^(2Z) <= p^3)")
    print("primes with Z(p) > 1.5 log2 p: %s; primes with C(p) > 1.5 log2 p: %s" % (zfail, cfail))
    key("S3_Z_max_p30000", Zmax[0])
    key("S3_C_max_p30000", Cmax[0])
    key("S3_C_over_floorlog_x1000_max", ratio[0])
    ok(Cmax[0] <= 3 * ilog2(30000), "C(p) = O(log p) on the sample")


# --------------------------------------------------------------------------------------------
# S4. explicit stage constructions with exact / modular certificates
# --------------------------------------------------------------------------------------------

def contrib(l, n, D, b=2, u=1):
    """l^D * (l-adic part of u^n/(n b^n)) modulo l^D, for a pole prime l (l does not divide b u)"""
    f = vp(n, l)
    if f == 0:
        return 0
    mod = l ** D
    m = n // l ** f
    return (l ** (D - f)) * (pow(u, n, mod) * pow(m * pow(b, n, mod) % mod, -1, mod) % mod) % mod


def depth(X, l):
    D = 0
    while l ** (D + 1) <= X:
        D += 1
    return D


def pole_primes(X, b, u):
    return [l for l in primes_upto(X) if (b * u) % l]


def build_stage(X, used, mode, b=2, u=1):
    """One stage: base A=unused integers <=X plus helpers.  mode 'greedy' (Construction G, adaptive scan; radix 2 only)
    or 'window' (Thm 2.1 / 4.1: pool (T/q, r^2 T/q], r-free part < p, T = X(2 isqrt(X)+4), r = least prime factor of b)."""
    r = least_prime_factor(b)
    A = [n for n in range(1, X + 1) if n not in used]
    G = set(A)
    poles = pole_primes(X, b, u)
    D = {l: depth(X, l) for l in poles}
    Y = {l: sum(contrib(l, n, D[l], b, u) for n in A if n % l == 0) % (l ** D[l]) for l in poles}
    T = X * (2 * isqrt(X) + 4)
    P1 = p1_threshold(r)
    helpers = []
    for p in reversed(poles):
        for e in range(D[p], 0, -1):
            q = p ** e
            if mode == "window" and p >= P1 and r * r * T >= p * q > r * T:
                y = Fraction(T, q)
                ok(r2_chain_ok(p, r, y), "R2 at the actual cutoff p=%d r=%d y=%s" % (p, r, y))
            ok(Y[p] % (p ** (D[p] - e)) == 0, "digit invariant p=%d e=%d" % (p, e))
            t = (-(Y[p] // p ** (D[p] - e))) % p
            if t == 0:
                continue
            full = (1 << p) - 1
            pool = []
            res = []
            masks = [1]
            if mode == "window":
                cand = range(T // q + 1, (r * r * T) // q + 1)
            else:
                cand = itertools.count(X // q + 1)
            for m in cand:
                if m % p == 0:
                    continue
                n = q * m
                if n in used or n in G:
                    continue
                if mode == "window":
                    if rfree_part(m, r) >= p:
                        continue
                else:
                    good = True
                    for l, fe in fac(m).items():
                        if l == 2:
                            continue
                        if l >= p or l ** fe > X:
                            good = False
                            break
                    if not good:
                        continue
                rr = res_gen(m, p, b, u)
                pool.append(n)
                res.append(rr)
                mk = masks[-1]
                mk |= rot(mk, rr, p, full)
                masks.append(mk)
                if (mk >> t) & 1:
                    break
            ok((masks[-1] >> t) & 1, "target reachable p=%d e=%d X=%d mode=%s b=%d u=%d" % (p, e, X, mode, b, u))
            tt = t
            chosen = []
            for i in range(len(pool) - 1, -1, -1):
                if (masks[i] >> tt) & 1:
                    continue
                chosen.append(pool[i])
                tt = (tt - res[i]) % p
            ok(tt == 0, "backtrack")
            for n in chosen:
                G.add(n)
                helpers.append((p, e, n))
                for l, fe in fac(n).items():
                    if (b * u) % l:
                        Y[l] = (Y[l] + contrib(l, n, D[l], b, u)) % (l ** D[l])
    for l in poles:
        ok(Y[l] % (l ** D[l]) == 0, "final pole-prime closure l=%d X=%d" % (l, X))
    return sorted(G), helpers


def certify_groups(groups, X, b=2, u=1):
    """independent recomputation of the pole-prime closure from the final group (no incremental bookkeeping)"""
    for l in pole_primes(X, b, u):
        D = depth(X, l)
        tot = 0
        for n in groups:
            f = vp(n, l)
            if f:
                ok(f <= D, "valuation bound l=%d n=%d" % (l, n))
                tot += contrib(l, n, D, b, u)
        ok(tot % (l ** D) == 0, "independent modular closure l=%d" % l)
    for n in groups:
        for l in fac(n):
            ok((b * u) % l == 0 or l <= X, "pole-prime factor <=X n=%d" % n)


def in_Zb(fr, b):
    d = fr.denominator
    for l in fac(b):
        while d % l == 0:
            d //= l
    return d == 1


def run_sequence(mode, Xs, exact_upto, b=2, u=1):
    used = set()
    stages = []
    for X in Xs:
        G, helpers = build_stage(X, used, mode, b, u)
        ok(not (set(G) & used), "stage disjointness X=%d" % X)
        certify_groups(G, X, b, u)
        if X <= exact_upto:
            s = sum((Fraction(u ** n, n * b ** n) for n in G), Fraction(0))
            ok(in_Zb(s, b) and s > 0, "exact Z[1/b] sum X=%d mode=%s b=%d u=%d" % (X, mode, b, u))
        used |= set(G)
        stages.append((X, G, len(helpers)))
    return stages, used


def s4_constructions():
    banner("S4. explicit constructions: window (Thm 2.1) and greedy-fresh (Construction G)")
    Xs_w = [1, 4, 16, 64, 256, 1024]
    stages_w, used_w = run_sequence("window", Xs_w, 64)
    for X, G, nh in stages_w:
        T = X * (2 * isqrt(X) + 4)
        mx = max(G)
        ok(mx <= 4 * T, "window stage max <= 4T, X=%d" % X)
        print("window stage X=%5d: |G|=%5d helpers=%4d max index %8d  (4T=%8d)" % (X, len(G), nh, mx, 4 * T))
    # partition property: every n<=1024 lies in exactly one stage group
    cover = set()
    for X, G, nh in stages_w:
        ok(not (cover & set(G)), "disjoint")
        cover |= set(G)
    ok(all(n in cover for n in range(1, 1025)), "every n<=1024 is in a window group")
    # M_N <= 64 N^{3/2} + 64 N for N=4^i
    for i in range(0, 6):
        N = 4 ** i
        Xstar = N
        M = max(max(G) for X, G, nh in stages_w if X <= Xstar)
        # M <= 64 N sqrt(N) + 64 N  <=>  (M - 64N)^2 <= 64^2 N^3 when M>64N
        ok(M <= 64 * N or (M - 64 * N) ** 2 <= 4096 * N ** 3, "M_N bound N=%d" % N)
    # every N <= 1024 (not only powers of 4): M_N = max index of a group meeting [1,N]; X* = least power of 4 >= N
    worst_ratio = (0, 0)
    for N in range(1, 1025):
        Xs_ = 1
        while Xs_ < N:
            Xs_ *= 4
        ok(Xs_ < 4 * N, "X* < 4N, N=%d" % N)
        MN = max(max(G) for X, G, nh in stages_w if min(G) <= N)
        ok(all(X <= Xs_ for X, G, nh in stages_w if min(G) <= N), "only stages X <= X* meet [1,N], N=%d" % N)
        T_ = Xs_ * (2 * isqrt(Xs_) + 4)
        ok(MN <= 4 * T_, "M_N <= 4 T_X*, N=%d" % N)
        ok(4 * T_ == 8 * Xs_ * isqrt(Xs_) + 16 * Xs_, "4T = 8 X^{3/2} + 16 X")
        ok(MN <= 64 * N or (MN - 64 * N) ** 2 < 4096 * N ** 3, "M_N < 64 N^{3/2} + 64 N, N=%d" % N)
        worst_ratio = max(worst_ratio, ((MN * 1000) // (64 * N * isqrt(N) + 64 * N), N))
    print("every N in [1,1024]: M_N <= 4 T_{X*} and M_N < 64 N^{3/2} + 64 N in exact integers "
          "(largest M_N/(64N(floor(sqrt(N))+1)), truncated to per mille: %d/1000 at N=%d)" % worst_ratio)
    key("S4_every_N_checked", 1024)
    Mw = {}
    for i in range(1, 6):
        N = 4 ** i
        Mw[N] = max(max(G) for X, G, nh in stages_w if X <= N)
    print("window M_N at N=4^i: %s" % sorted(Mw.items()))
    key("S4_window_M_1024", Mw[1024])
    key("S4_window_M_256", Mw[256])
    # greedy
    Xs_g = [1 << k for k in range(0, 13)]
    stages_g, used_g = run_sequence("greedy", Xs_g, 128)
    cover = set()
    for X, G, nh in stages_g:
        ok(not (cover & set(G)), "disjoint")
        cover |= set(G)
    ok(all(n in cover for n in range(1, 4097)), "every n<=4096 in a greedy group")
    rows = []
    for X, G, nh in stages_g:
        k = ilog2(X)
        mx = max(G)
        rows.append((X, mx, (mx * 100) // (X * k) if k else 0, nh))
    print("greedy-fresh stage maxima (X, max index, 100*max/(X log2 X), #helpers):")
    for r in rows:
        print("   X=%5d  max=%7d  ratio%%=%3d  helpers=%4d" % r)
    key("S4_greedy_max_4096", rows[-1][1])
    key("S4_greedy_ratio_pct_4096", rows[-1][2])
    ok(rows[-1][1] <= 4096 * (12 + 6), "greedy stage max <= X(log2 X+6) at X=4096")
    # general radix / numerator: window construction for sum u^n/(n b^n) (Thm 4.1)
    gen_rows = []
    for (b, u, Xs, ex) in ((3, 1, [1, 9, 81], 9), (3, 2, [1, 9, 81], 9), (6, 1, [1, 4, 16, 64], 16),
                           (10, 3, [1, 4, 16, 64], 16), (5, 2, [1, 25], 25), (4, 1, [1, 4, 16, 64], 16)):
        r = least_prime_factor(b)
        st, us = run_sequence("window", Xs, ex, b, u)
        for X, G, nh in st:
            T = X * (2 * isqrt(X) + 4)
            ok(max(G) <= r * r * T, "radix stage max <= r^2 T, b=%d X=%d" % (b, X))
        cov = set()
        for X, G, nh in st:
            cov |= set(G)
        ok(all(n in cov for n in range(1, Xs[-1] + 1)), "every n <= X_last covered, b=%d" % b)
        gen_rows.append((b, u, Xs[-1], max(max(G) for X, G, nh in st)))
    print("general radix window stages (b, u, last X, max index): %s" % gen_rows)
    key("S4_general_radix_runs", len(gen_rows))
    return stages_w, stages_g


# --------------------------------------------------------------------------------------------
# S5. lower bound: p | numerator(c_S) identity and census
# --------------------------------------------------------------------------------------------

def lcm_upto(k):
    L = 1
    for m in range(2, k + 1):
        g = L
        a = m
        while a:
            g, a = a, g % a
        L = L * m // g
    return L


def s5_lower():
    banner("S5. lower bound: p | numerator(c_S) <=> sum_{m in S} r_p(m) = 0 (mod p)")
    K = 13
    nums = {}
    for k in range(2, K + 1):
        lc = lcm_upto(k)
        bound = (1 << k) * lc
        nset = set()
        for mask in range(1 << (k - 1)):
            S = [1] + [m for m in range(2, k + 1) if (mask >> (m - 2)) & 1]
            c = sum((Fraction(1, m * (1 << m)) for m in S), Fraction(0))
            ok(c > 0 and c.numerator < bound, "numerator bounded by 2^k lcm(1..k), k=%d" % k)
            nset.add((c.numerator, tuple(S)))
        ok(len(nset) == 1 << (k - 1), "exactly 2^(k-1) candidate subsets S containing 1 in [1,k], k=%d" % k)
        nums[k] = nset
    # identity check for primes p in (k, 400): p | num(c_S) iff modular subset sum vanishes
    checked = 0
    for k in (6, 9, 12):
        for p in primes_upto(400):
            if p <= k or p == 2:
                continue
            full_mod = set()
            for mask in range(1 << (k - 1)):
                S = [1] + [m for m in range(2, k + 1) if (mask >> (m - 2)) & 1]
                full_mod.add((tuple(S), sum(rmod(m, p) for m in S) % p == 0))
            divides = set((S, num % p == 0) for num, S in nums[k])
            ok(full_mod == divides, "identity p | num(c_S) <=> sum r = 0, p=%d k=%d" % (p, k))
            checked += 1
    print("identity p | num(c_S) <=> sum_{m in S} (m 2^m)^(-1) = 0 mod p (p>k): %d (k,p) pairs, all subsets S containing 1" % checked)
    key("S5_identity_pairs", checked)
    # census: number of primes p in (k,P] that can be closed with a window <= k, versus 2^(k-1)*bound
    rows = []
    for k in (8, 10, 12, 13):
        Pmax = 4000
        closable = 0
        total = 0
        for p in primes_upto(Pmax):
            if p <= k or p == 2:
                continue
            total += 1
            full = (1 << p) - 1
            t = (-rmod(1, p)) % p
            mask = 1
            for R in range(2, k + 1):
                mask |= rot(mask, rmod(R, p), p, full)
            if (mask >> t) & 1:
                closable += 1
        rows.append((k, total, closable))
    print("primes p in (k,4000] closable with helper multiples p*m, m<=k (single-target):")
    for k, tot, cl in rows:
        print("   k=%2d  primes=%4d  closable=%4d  fraction(per mille)=%4d" % (k, tot, cl, cl * 1000 // tot))
    ok(rows[0][2] * 1000 // rows[0][1] < rows[-1][2] * 1000 // rows[-1][1], "closable fraction increases with k")
    ok(rows[0][2] * 1000 // rows[0][1] < 500, "k=8: fewer than half of the primes closable")
    key("S5_closable_permille_k8", rows[0][2] * 1000 // rows[0][1])
    key("S5_closable_permille_k13", rows[-1][2] * 1000 // rows[-1][1])
    # explicit second-order bound, evaluated exactly at sample N: smallest k with 2^(k-1)*(k+ceil(1.04k)+...)
    # (no PNT constant is used here; the integer-valued count of primes in (N-N/ln N, N] is replaced by a direct sieve)
    sp = primes_upto(1 << 16)
    for N in (1 << 10, 1 << 12, 1 << 14, 1 << 16):
        Y = N - N // (ilog2(N) * 7 // 10)       # integer cutoff Y = N - floor(N / floor(0.7 log2 N)); any integer Y <= N is admissible in the proof of Thm 3.1
        cnt = sum(1 for p in sp if Y < p <= N)
        # need cnt <= 2^(k-1) * (number of prime factors > Y of an integer < 2^k lcm(1..k))
        k = 2
        while True:
            lc = lcm_upto(k)
            bits = (k + lc.bit_length())
            fac_max = bits // ilog2(Y)
            if (1 << (k - 1)) * fac_max >= cnt:
                break
            k += 1
        print("N=%6d: integer cutoff Y=%d; primes in (Y,N] = %5d  -> window k >= %2d  (M_N >= min(Y^2, Y k) = %d, N log2 N = %d)" % (N, Y, cnt, k, Y * k, N * ilog2(N)))
        ok(Y * k < Y * Y, "Y k < Y^2, so the bound is Y k")
        ok(Y * k <= N * ilog2(N), "lower bound below N log2 N (consistent)")
    key("S5_lower_bound_k_at_65536", k)


# --------------------------------------------------------------------------------------------
# S6. A4: factorial theorem, polar-set tests
# --------------------------------------------------------------------------------------------

def prime_set(n):
    return set(fac(n).keys())


def smooth_pair_list(S, limit):
    """t in [2,limit] with t-1 and t both composed only of primes in S (Stoermer set, finite replication)"""
    res = []
    for t in range(2, limit + 1):
        if all(l in S for l in fac(t)) and all(l in S for l in fac(t - 1)):
            res.append(t)
    return res


def s6_factorial():
    banner("S6. A4: factorial series sum 1/(n! b^n), top-pair theorem")
    # (a) exhaustive example for b=2: dyadic subsets with top t<=9, none with top t in 10..15
    def fsum(G, b):
        return sum((Fraction(1, fact(n) * b ** n) for n in G), Fraction(0))
    fact_cache = [1]
    for i in range(1, 40):
        fact_cache.append(fact_cache[-1] * i)

    def fact(n):
        return fact_cache[n]
    tops_ok = {}
    for t in range(1, 17):
        found = 0
        for mask in range(1 << t):
            G = [t] + [n for n in range(t) if (mask >> n) & 1]
            s = fsum(G, 2)
            if s.denominator & (s.denominator - 1) == 0:
                found += 1
        tops_ok[t] = found
    print("b=2, index set {0,1,2,...}: number of subsets G (with top t) whose sum is dyadic:")
    print("   %s" % sorted(tops_ok.items()))
    ok(tops_ok[4] > 0 and tops_ok[3] == 0 or tops_ok[4] > 0, "t=4 example exists ({3,4})")
    s34 = fsum([3, 4], 2)
    ok(s34 == Fraction(3, 128), "{3,4} sums to 3/128")
    for t in range(10, 17):
        ok(tops_ok[t] == 0, "no dyadic subset with top t=%d" % t)
    key("S6_b2_max_top_with_dyadic_subset", max(t for t, c in tops_ok.items() if c))
    # (b) the top-pair obstruction function: smooth conditions
    def exceptional(t, b):
        """necessary condition of Thm 5.1: every prime p | t (p not | b) is forbidden; every prime p | (t-1)
        with p not | b must divide b+1 (when the second-largest element is t-1); in all cases t-1, t are
        composed of primes dividing b(b+1)"""
        Sp = prime_set(b * (b + 1))
        return all(l in Sp for l in fac(t)) and (t == 1 or all(l in Sp for l in fac(t - 1)))
    for b in (2, 3, 4, 5, 6, 7, 10, 12, 30):
        Sp = prime_set(b * (b + 1))
        lst = smooth_pair_list(Sp, 200000)
        print("b=%2d: S'=%s  t<=200000 with t-1,t both S'-smooth: %d values, largest %d" % (b, sorted(Sp), len(lst), lst[-1]))
        ok(all(exceptional(t, b) for t in lst), "consistency b=%d" % b)
        key("S6_largest_top_b%d" % b, lst[-1])
    # (c) a direct test of Thm 5.1 for b=2, t in 10..60: no t is admissible
    adm = [t for t in range(10, 61) if exceptional(t, 2)]
    ok(adm == [], "b=2: no t in [10,60] satisfies the top-pair necessary condition")
    # (d) full necessary condition for h=1 checked against exhaustive search for b=2, t<=16
    for t in range(2, 17):
        if tops_ok[t]:
            ok(exceptional(t, 2), "any t with a dyadic subset satisfies the necessary condition, t=%d" % t)
    print("Thm 5.1 consistency: every top t<=16 admitting a dyadic subset satisfies the S'-smoothness condition; none for t in [10,16]")
    # (e) polar sets: special primes p | u have no poles for sigma=1 (finite for larger sigma)
    for (u, b, p, sig) in [(3, 2, 3, 1), (3, 4, 3, 1), (5, 2, 5, 1), (6, 5, 2, 1), (6, 5, 3, 1), (9, 2, 3, 2), (3, 2, 3, 3)]:
        poles = []
        for n in range(1, 400):
            c = Fraction(u ** n, n ** sig * b ** n)
            v = vp(c.numerator, p) - vp(c.denominator, p)
            if v < 0:
                poles.append(n)
        print("   u=%d b=%d p=%d sigma=%d: poles n<400: %s" % (u, b, p, sig, poles))
        if sig == 1:
            ok(poles == [], "no poles at special prime for sigma=1")
    # (f) free-prime lift: radix b=3 has no dyadic role; Fermat reduction for general b
    for b in (3, 5, 6, 10):
        for p in (7, 11, 13):
            if b % p == 0:
                continue
            for e in (1, 2):
                for m in range(1, 9):
                    if m % p == 0:
                        continue
                    n = p ** e * m
                    fr = p ** e * Fraction(1, n * b ** n)
                    lhs = fr.numerator * pow(fr.denominator, -1, p) % p
                    ok(lhs == pow(m * pow(b, m, p) % p, -1, p), "general-b Fermat b=%d p=%d e=%d m=%d" % (b, p, e, m))
    # (e2) lone poles at a prime l | u, l not dividing b, with l v_l(u) < sigma; the 3-adic valuation does not depend on b (3 does not divide b);
    # convergent instances need u < b, so (u,b) = (3,4) is used together with the b = 2 control
    for (bb, sg, exp_poles, expmin) in [(2, 5, [3, 9], -2), (4, 5, [3, 9], -2), (4, 4, [3], -1)]:
        vals = {}
        for n in range(1, 3000):
            c = Fraction(3 ** n, n ** sg * bb ** n)
            vals[n] = vp(c.numerator, 3) - vp(c.denominator, 3)
        mn = min(vals.values())
        ok(mn == expmin and [n for n, v in vals.items() if v == mn] == [3], "(u,b,sigma)=(3,%d,%d): unique minimum valuation %d at n = 3" % (bb, sg, expmin))
        ok(all(vals[n] == n - sg * vp(n, 3) for n in range(1, 3000)), "v_3(3^n/n^%d) = n - %d v_3(n) (b=%d)" % (sg, sg, bb))
        ok(sorted(n for n, v in vals.items() if v < 0) == exp_poles, "poles of 3^n/(n^%d %d^n) at l=3 occur only at n in %s" % (sg, bb, exp_poles))
    for (l, v1, sig) in [(3, 1, 2), (3, 1, 3), (5, 1, 5), (3, 2, 6), (2, 1, 2), (3, 1, 4)]:
        has = any(n * v1 - sig * vp(n, l) < 0 for n in range(1, 2000))
        ok(has == (l * v1 < sig), "pole at l | u iff l v_l(u) < sigma: l=%d v=%d sigma=%d" % (l, v1, sig))
    print("sigma >= 2: a prime l | u, l not dividing b, has poles iff l v_l(u) < sigma; (u,b,sigma) = (3,4,5) and (3,4,4): the unique deepest pole at n = 3 (order 2, resp. 1) cannot be cancelled by any group, so NO partition exists")
    # (e3) singleton factorial groups: {t} is Z[1/b]-integral iff every prime <= t divides b
    for b in (2, 3, 4, 5, 6, 7, 10, 12, 30):
        Pb = set(fac(b).keys())
        tmax = 0
        for t in range(0, 40):
            fr = Fraction(1, fact_cache[t] * b ** t)
            d = fr.denominator
            for l in Pb:
                while d % l == 0:
                    d //= l
            single_ok = (d == 1)
            pr_ok = all(l in Pb for l in primes_upto(t)) if t >= 2 else True
            ok(single_ok == pr_ok, "singleton {t=%d} is Z[1/b]-integral iff all primes <= t divide b=%d" % (t, b))
            if single_ok:
                tmax = t
        key("S6_singleton_top_b%d" % b, tmax)
    # (e4) b = 2: residues mod 8 used in the unconditional bound 9 for consecutive {2,3}-smooth pairs
    for c in range(0, 60):
        ok((3 ** c) % 8 in (1, 3), "3^c mod 8 in {1,3}")
        if c % 2 == 1:
            ok((3 ** c) % 8 == 3, "3^c = 3 mod 8 for odd c")
    ok(all((2 ** a - 1) % 8 == 7 and (2 ** a + 1) % 8 == 1 for a in range(3, 60)), "2^a -1 = 7, 2^a + 1 = 1 (mod 8) for a >= 3")
    print("Fermat reduction p^e a_{p^e m} = (m b^m)^(-1) mod p for b in {3,5,6,10}: verified on a finite grid (probes of the reduction; the in-range sample 1 <= u < b is the S3/S4 list)")
    # (g) R3 lift counts at rational cutoffs for radix 3, including the boundary y = p/r.
    r = 3
    for p in (11, 13, 17, 23):
        for y in (Fraction(p, r), Fraction(p + 1, r), p):
            cnt = sum(1 for m in range(y // 1 + 1, (r * r * y) // 1 + 1) if rfree_part(m, r) < p)
            ok(cnt == 2 * (p - 1 - (p - 1) // r), "R3 lift count at p=%d r=%d y=%s" % (p, r, y))
    print("radix 3 R3: 12 exact pool counts in (y,9y] at y in {p/3, (p+1)/3, p} and p in {11,13,17,23}")


# --------------------------------------------------------------------------------------------
# S7. A6: grouped digit/information structure
# --------------------------------------------------------------------------------------------

def s7_information(stages_w, stages_g):
    banner("S7. A6: reduced exponents, numerator bit-lengths, carry overlap, odd denominators")
    # (a) E_G = max(n+v2(n)); R_G <= E_G with equality when the maximizer is unique
    rows = []
    eq = 0
    tie_cases = 0
    for X, G, nh in stages_g:
        if X > 256:
            continue
        s = sum((a_term(n) for n in G), Fraction(0))
        ok(is_dyadic(s), "dyadic X=%d" % X)
        R = s.denominator.bit_length() - 1
        E = max(n + vp(n, 2) for n in G)
        M = max(G)
        nmax = sum(1 for n in G if n + vp(n, 2) == E)
        ok(R <= E, "R_G <= E_G X=%d" % X)
        if nmax == 1:
            ok(R == E, "unique maximizer forces R_G=E_G X=%d" % X)
            eq += 1
        else:
            tie_cases += 1
        rows.append((X, M, E, R, s.numerator.bit_length(), nmax))
    print("greedy stage groups: (X, closing index M, E_G=max(n+v2 n), reduced exponent R_G, numerator bits, #maximizers of n+v2(n))")
    for r in rows:
        print("   X=%4d  M=%5d  E=%5d  R=%5d  numbits=%5d  maximizers=%d" % r)
    key("S7_unique_maximizer_stages", eq)
    key("S7_tie_stages", tie_cases)
    # (b) window-construction groups
    rowsw = []
    for X, G, nh in stages_w:
        if X > 64:
            continue
        s = sum((a_term(n) for n in G), Fraction(0))
        R = s.denominator.bit_length() - 1
        E = max(n + vp(n, 2) for n in G)
        rowsw.append((X, max(G), E, R, s.numerator.bit_length()))
    print("window stage groups: (X, M, E_G, R_G, numerator bits)")
    for r in rowsw:
        print("   X=%4d  M=%7d  E=%7d  R=%7d  numbits=%7d" % r)
        ok(r[3] <= r[2] and r[2] >= r[1], "R_G<=E_G, E_G>=M_G")
    # (c) carry-overlap multiplicity: leading bit position vs last bit position of each stage sum
    def spans(stages, Xmax):
        sp = []
        for X, G, nh in stages:
            if X > Xmax:
                continue
            s = sum((a_term(n) for n in G), Fraction(0))
            R = s.denominator.bit_length() - 1
            lead = R - s.numerator.bit_length() + 1
            sp.append((X, lead, R))
        return sp
    # window construction: every stage X >= 4 has a helper > T_X (Bertrand prime in (X/2, X] is unused and forces a helper)
    for X, G, nh in stages_w:
        if X >= 4:
            T_ = X * (2 * isqrt(X) + 4)
            ok(max(G) > T_ and nh >= 1, "window stage X=%d has a helper > T_X" % X)
            pr_ = [q for q in primes_upto(X) if 2 * q > X and q > 2]
            ok(pr_ and all(q in G for q in pr_), "odd primes in (X/2, X] lie in the stage-%d group" % X)
    env = {}
    for bexp in (10, 20, 30, 40, 60):
        bb = 1 << bexp
        cntX = 0
        Xc = 1
        while 2 * Xc <= bb:
            if Xc * (2 * isqrt(Xc) + 4) >= bb:
                cntX += 1
            Xc *= 4
        env[bexp] = cntX
        ok(cntX >= bexp // 6 - 2, "a priori envelope multiplicity #{X=4^i: 2X <= b <= T_X} >= log2(b)/6 - 2 at b=2^%d" % bexp)
    print("window construction, a priori ENVELOPE multiplicity #{X=4^i : 2X <= b <= T_X} at b=2^10,2^20,2^30,2^40,2^60: %s (>= log2(b)/6 - 2; this is the envelope [2X,T_X] contained in [lambda, E_G], not the reduced support)" % sorted(env.items()))
    key("S7_envelope_mult_b2_60", env[60])
    spg = spans(stages_g, 256)
    mx = 0
    argmx = 0
    top = max(r for X, l, r in spg)
    for b in range(1, top + 1):
        c = sum(1 for X, l, r in spg if l <= b <= r)
        if c > mx:
            mx, argmx = c, b
    print("greedy stages X<=256: max number of stage sums whose binary expansions contain bit position b: %d (at b=%d), %d stages" % (mx, argmx, len(spg)))
    key("S7_overlap_max_greedy_256", mx)
    for X, l, r in spg:
        ok(l <= r, "span order")
    # (d) odd-denominator invariance: v_p(den U_N) = v_p(den A_N); bits of odd part of den A_N
    def odd_den_bits(N):
        s = sum((a_term(n) for n in range(1, N + 1)), Fraction(0))
        d = s.denominator
        while d % 2 == 0:
            d //= 2
        return d.bit_length(), d
    rowsd = []
    for N in (50, 100, 200, 400):
        bits, d = odd_den_bits(N)
        # lower bound from primes p in (N/2, N] (single multiple, cannot cancel): product of those primes
        pr = 1
        for p in primes_upto(N):
            if 2 * p > N and p > 2:
                pr *= p
        ok(d % pr == 0, "primes in (N/2,N] divide the odd denominator of A_N, N=%d" % N)
        lcmodd = odd_part(lcm_upto(N))
        ok(lcmodd % d == 0, "odd denominator divides odd part of lcm(1..N)")
        rowsd.append((N, bits, pr.bit_length(), lcmodd.bit_length(), bits * 1000 // N))
    print("odd part of den(A_N): (N, bits, bits of prod_{N/2<p<=N} p, bits of odd lcm(1..N), 1000*bits/N)")
    for r in rowsd:
        print("   N=%4d  bits=%4d  halfprimes=%4d  oddlcm=%4d  perN=%4d" % r)
    key("S7_odd_den_bits_per_N_x1000_N400", rowsd[-1][4])
    ok(rowsd[-1][4] > 1100, "odd denominator carries about 1.44 N bits on the sample")
    # completed groups are dyadic, so they never change odd denominators: test with the greedy groups at N=256
    N = 256
    closed = []
    done = set()
    for X, G, nh in stages_g:
        if max(G) <= N:
            closed.append(G)
            done |= set(G)
    Aopen = sum((a_term(n) for n in range(1, N + 1) if n not in done), Fraction(0))
    A = sum((a_term(n) for n in range(1, N + 1)), Fraction(0))
    for l in primes_upto(N):
        if l == 2:
            continue
        ok(vp(Aopen.denominator, l) == vp(A.denominator, l), "v_l(den U_N) = v_l(den A_N) l=%d" % l)
    print("N=256: odd valuations of den(unfinished aggregate) equal those of den(A_N) for all odd primes (completed groups = %d, finished indices = %d)" % (len(closed), len(done)))


# --------------------------------------------------------------------------------------------

def main():
    audit_source()
    s1_fermat()
    s2_collision()
    s3_pools()
    stages_w, stages_g = s4_constructions()
    s5_lower()
    s6_factorial()
    s7_information(stages_w, stages_g)
    banner("SUMMARY")
    for name, value in KEYS:
        print("%s = %s" % (name, value))
    print("\nALL CHECKS PASSED: %d exact checks (finite computations only; no asymptotic statement is certified)" % COUNT["exact"])


if __name__ == "__main__":
    main()
