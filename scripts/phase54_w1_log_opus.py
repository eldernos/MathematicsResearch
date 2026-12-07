"""Phase 54 W1-Log: paired ln 2 heads (three-node L_q versus Legendre S_n) at matched shifts.

Exact replay for notes/phase54/w1-log-paired-opus.md.  Standard library only; exact
integers and fractions; the embedded AST audit rejects inexact literals and constructors,
true division, infix powers and assertions.  Output is ASCII with LF line endings.
"""

import ast
import sys
from fractions import Fraction
from math import comb, gcd, isqrt
from pathlib import Path

OUT = []


def emit(line):
    OUT.append(line)


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


# ---------------------------------------------------------------- audit

ALLOWED_IMPORTS = {
    "fractions": {"Fraction"},
    "math": {"comb", "gcd", "isqrt"},
    "pathlib": {"Path"},
}


def audit(source):
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Assert, ast.Div, ast.Pow)), "inexact syntax")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ in {"int", "str", "bool", "NoneType"}, "inexact literal")
        if isinstance(node, ast.Name):
            require(node.id not in {"float", "complex", "eval", "exec", "__import__", "compile"}, "unsafe name")
        if isinstance(node, ast.Attribute):
            require(node.attr not in {"float", "complex"}, "unsafe attribute")
        if isinstance(node, ast.Import):
            require(all(alias.name in {"ast", "sys"} for alias in node.names), "unsafe import")
        if isinstance(node, ast.ImportFrom):
            names = {alias.name for alias in node.names}
            require(node.level == 0 and names <= ALLOWED_IMPORTS.get(node.module, set()), "unsafe import")


def audit_selftest():
    bad = ["y = 1.5", "y = 2j", "y = float(3)", "y = complex(1, 2)", "y = a / b", "a /= b",
           "assert y", "y = a ** b", "import os", "from math import sqrt", "y = math.float"]
    rejected = 0
    for snippet in bad:
        try:
            audit(snippet)
        except ArithmeticError:
            rejected += 1
    require(rejected == len(bad), "audit self-test")
    audit("y = a // b\nz = pow(a, b)\nw = Fraction(1, 3)")
    return rejected


# ---------------------------------------------------------------- integer helpers

def val(n, p):
    require(n != 0, "valuation of zero")
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def odd(n):
    return n >> val(n, 2)


def strip3(n):
    return n // pow(3, val(n, 3))


def primes_upto(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i in range(n + 1) if sieve[i]]


PRIMES = primes_upto(5000)


def floor(v):
    return v.numerator // v.denominator


def ceil(v):
    return -((-v.numerator) // v.denominator)


def fpart(v):
    return v - floor(v)


def residue(value, ell):
    """[ell * value]_ell for a value with at most a simple ell-pole."""
    y = value * ell
    require(y.denominator % ell != 0, "simple pole")
    return y.numerator * pow(y.denominator, -1, ell) % ell


def rmod(a, b, ell):
    return a * pow(b, -1, ell) % ell


def log2_floor_inv(e):
    """floor(log2(1/e)) for 0 < e < 1."""
    return (e.denominator // e.numerator).bit_length() - 1


# ---------------------------------------------------------------- enclosures of ln 2 and S = alpha_{2,3}

PREC = 1600


def ln2_bounds():
    total = 0
    count = 0
    j = 1
    while pow(3, j) <= (1 << (PREC + 8)):
        total += (2 << PREC) // (j * pow(3, j))
        count += 1
        j += 2
    return Fraction(total, 1 << PREC), Fraction(total + count + 1, 1 << PREC)


def stoneham_bounds():
    s = Fraction(0)
    i = 1
    while pow(3, i) <= PREC:
        s += Fraction(1, pow(3, i) * pow(2, pow(3, i)))
        i += 1
    return s, s + Fraction(2, pow(2, pow(3, i)))


XLO, XHI = ln2_bounds()
SLO, SHI = stoneham_bounds()


def word16(lo, hi, k):
    a = fpart(lo * pow(2, k))
    b = a + (hi - lo) * pow(2, k)
    wl, wh = floor(16 * a), floor(16 * b)
    require(wl == wh and wl < 16, "word not certified")
    return wl


def digits_at(lo, hi, shift_bits, count):
    """Base-4 digits of a real in [lo, hi] at positions shift_bits/2 + 1 ... (+count)."""
    a = fpart(lo * pow(2, shift_bits))
    b = a + (hi - lo) * pow(2, shift_bits)
    s = pow(4, count)
    wl, wh = floor(s * a), floor(s * b)
    require(wl == wh and wl < s, "digits not certified")
    out = []
    for _ in range(count):
        out.append(wl % 4)
        wl //= 4
    return out[::-1]


# ---------------------------------------------------------------- heads

def ell(n, z):
    total = Fraction(0)
    zp = Fraction(1)
    for j in range(1, n + 1):
        zp *= z
        total += zp * Fraction(1 if j % 2 else -1, j)
    return total


def three_node(q):
    return -ell(q, Fraction(-1, 9)) - 2 * ell(q, Fraction(-2, 27)) + 4 * ell(q, Fraction(1, 9))


def delannoy_list(n):
    d = [1, 3]
    for i in range(2, n + 1):
        num = 3 * (2 * i - 1) * d[i - 1] - (i - 1) * d[i - 2]
        require(num % i == 0, "Delannoy recurrence")
        d.append(num // i)
    return d[: n + 1]


DEL = delannoy_list(4400)


def legendre(n):
    """S_n = sum_k b_k h_k / D_n, b_k = C(n,k)C(n+k,k), h_k = sum_{j<=k} (-1)^(j-1)/j."""
    lc = 1
    for j in range(1, n + 1):
        lc = lc * j // gcd(lc, j)
    h = 0
    num = 0
    den = 0
    b = 1
    for k in range(n + 1):
        if k:
            h += lc // k if k % 2 else -(lc // k)
            b = b * (n - k + 1) * (n + k) // (k * k)
        num += b * h
        den += b
    require(den == DEL[n], "Delannoy sum")
    return Fraction(num, lc * den)


def legendre_engine(n):
    """Replica of linear_legendre(1, 2, n) used by the engine's legendre-window adapter."""
    poly = [(-1 if (n - k) % 2 else 1) * comb(n, k) * comb(n + k, k) for k in range(n + 1)]
    integral = Fraction(0)
    for k in range(n, 0, -1):
        integral += Fraction(poly[k], k)
        poly[k - 1] -= poly[k]
    return -integral * Fraction(1, poly[0])


def legendre_christoffel(n):
    w = sum(Fraction(DEL[k - 1] * DEL[n - k], k) for k in range(1, n + 1))
    return 2 * w * Fraction(1, DEL[n])


# ---------------------------------------------------------------- section 0: audit and enclosures

def section_audit():
    source = Path(__file__).read_text(encoding="utf-8")
    audit(source)
    rejected = audit_selftest()
    require(Fraction(6931, 10000) < XLO < XHI < Fraction(6932, 10000), "ln 2 bracket")
    require(XHI - XLO < Fraction(1, pow(2, PREC - 12)), "ln 2 width")
    emit("[0] audit: source passes; %d invalid snippets rejected; ln2 and S enclosed to 2^-%d" % (rejected, PREC - 12))


# ---------------------------------------------------------------- section 1: identities and coordinator table

COORD = {9: [140, 34020, 3780, 280], 27: [78278200, 171194423400, 19021602600, 156556400]}
HEADS = {}
ANCHOR_COUNTS = {}
LEG = {}


def get_leg(n):
    if n not in LEG:
        LEG[n] = legendre(n)
    return LEG[n]


def orders(q):
    return [q - 1, q, q + 1, 2 * q]


def section_identities():
    for n in range(1, 41):
        s = get_leg(n)
        require(s == legendre_engine(n), "engine Legendre formula")
        require(s == legendre_christoffel(n), "Christoffel formula")
    for n in (80, 81, 82, 162):
        require(get_leg(n) == legendre_engine(n), "engine Legendre formula, large")
    for n in range(0, 61):
        require(DEL[n] == sum(comb(n, k) * comb(n, k) * pow(2, k) for k in range(n + 1)), "Delannoy forms")
    for n in range(1, 120):
        s = get_leg(n)
        require(s < XLO, "Legendre approximant below ln 2")
    emit("[1] S_n = sum b_k h_k / D_n equals engine linear_legendre(1,2,n) (n<=40, 80,81,82,162) and"
         " Christoffel 2 sum D_(k-1) D_(n-k)/(k D_n) (n<=40); S_n < ln 2 for n<120")
    for m in (2, 3, 4, 5):
        q = pow(3, m)
        L = three_node(q)
        HEADS[q] = L
        d3 = L.denominator
        require(val(d3, 3) == 3 * q + m and val(d3, 2) == q.bit_length() - 1, "three-node valuations")
        require(L > XHI, "L_q above ln 2")
        gs = [gcd(d3, get_leg(n).denominator) for n in orders(q)]
        if q in COORD:
            require(gs == COORD[q], "coordinator gcd table")
        base = gs[0]
        ratios = []
        for g in gs:
            r = Fraction(g, base)
            num_rest, den_rest = strip3(odd(r.numerator)), strip3(odd(r.denominator))
            sporadic = [pp for pp in PRIMES if pp <= 2 * q and (num_rest % pp == 0 or den_rest % pp == 0)]
            require(num_rest == 1 and all(den_rest % pp == 0 and den_rest % (pp * pp) for pp in sporadic)
                    and den_rest == prod_list(sporadic), "gcd ratio is 2^a 3^e / (sporadic simple primes)")
            ratios.append("3^%d*2^%d%s" % (val(r.numerator, 3), val(r.numerator, 2) - val(r.denominator, 2),
                                          "".join("/%d" % pp for pp in sporadic)))
        e3 = [val(g, 3) for g in gs]
        require(e3 == [0, 2 * m + 1, 2 * m - 1, 0], "3-part of the paired gcd")
        missing = [p for p in PRIMES if 2 * p > q and p <= q and p >= 5 and d3 % p]
        bigp = [p for p in PRIMES if q < p <= 2 * q and get_leg(2 * q).denominator % p == 0]
        common_big = [p for p in bigp if gs[3] % p == 0]
        label = ("gcd=" + ",".join(str(g) for g in gs)) if q <= 27 else ("gcd bits=" + ",".join(str(g.bit_length()) for g in gs))
        emit("[1] q=%d %s; ratio to order q-1: %s; v3=%s; primes in (q/2,q] cancelled in L_q: %s;"
             " primes in (q,2q] in den S_2q: %d, in gcd: %d" % (q, label, " ".join(ratios), e3, missing, len(bigp), len(common_big)))


# ---------------------------------------------------------------- section 2: valuation laws

def digit_law(n):
    ones = []
    i = 0
    while n:
        if n % 3 == 1:
            ones.append(i)
        n //= 3
        i += 1
    ones = ones[::-1]
    t = 0
    while len(ones) >= 2:
        t += ones[0] - ones[1]
        ones = ones[2:]
    if ones:
        t += ones[0] + 1
    return t


def shen_formula(n):
    ones = []
    i = 0
    while n:
        if n % 3 == 1:
            ones.append(i)
        n //= 3
        i += 1
    r = len(ones)
    return sum((1 if (r - 1 - i) % 2 == 0 else -1) * (ones[i] + 1) for i in range(r))


def section_valuations():
    lucas = 0
    for n in range(0, 2188):
        prod3 = 1
        t = n
        while t:
            prod3 = prod3 * (1, 0, 1)[t % 3] % 3
            t //= 3
        require(DEL[n] % 3 == prod3, "Lucas congruence mod 3")
        lucas += 1
    for m in range(0, 8):
        q = pow(3, m)
        require(val(DEL[q], 3) == m + 1, "v3(D_q) = m+1")
        if m >= 1:
            require(val(DEL[q + 1], 3) == m, "v3(D_(q+1)) = m")
            require(DEL[q - 1] % 3 == 1 and DEL[2 * q] % 3 == 1, "D_(q-1), D_(2q) are 1 mod 3")
    for n in range(1, 2188):
        require(val(DEL[n], 3) == digit_law(n), "digit law for v3(D_n)")
    for n in range(1, 2188):
        require(shen_formula(n) == digit_law(n), "Shen Theorem 2 alternating form = top-down pairing rule")
    for n in range(1, 400):
        Nn1, Nn, Nm1 = get_leg(n + 1) * DEL[n + 1], get_leg(n) * DEL[n], get_leg(n - 1) * DEL[n - 1] if n > 1 else Fraction(0)
        require((n + 1) * Nn1 == 3 * (2 * n + 1) * Nn - n * Nm1, "Christoffel recurrence for N_n")
    chris = []
    for m in range(1, 7):
        q = pow(3, m)
        Nq1 = get_leg(q + 1) * DEL[q + 1]
        Nq = get_leg(q) * DEL[q]
        Nqm = get_leg(q - 1) * DEL[q - 1]
        t1 = 3 * (2 * q + 1) * Nq
        t2 = q * Nqm
        v1 = val(t1.numerator, 3) - val(t1.denominator, 3)
        v2 = val(t2.numerator, 3) - val(t2.denominator, 3) if t2 else 99
        vq1 = val(Nq1.numerator, 3) - val(Nq1.denominator, 3)
        require(v1 == 1 - m and v2 >= 1 and vq1 == 1 - m, "Christoffel proof of v3(N_(q+1)) = 1-m")
        require(val(get_leg(q + 1).denominator, 3) == 2 * m - 1, "v3(den S_(q+1)) = 2m-1")
        chris.append("m=%d:(%d,%d)" % (m, v1, v2))
    emit("[2] Shen Thm 2 form sum (-1)^(r-i)(s_i+1) equals the pairing rule (n<=2187); Christoffel recurrence"
         " (n+1)N_(n+1)=3(2n+1)N_n-nN_(n-1) (n<400); valuations (first,second summand) at n=q: %s -> v3(N_(q+1))=1-m,"
         " v3(den S_(q+1))=2m-1" % " ".join(chris))
    for n in range(1, 161):
        a = val(DEL[n], 3)
        b = val(get_leg(n).denominator, 3)
        require(b == (2 * a - 1 if a else 0), "den law v3(den S_n) = 2 v3(D_n) - 1")
    rows = []
    for m in (1, 2, 3, 4, 5, 6):
        q = pow(3, m)
        e = [val(get_leg(n).denominator, 3) for n in orders(q)]
        require(e == [0, 2 * m + 1, 2 * m - 1, 0], "3-depth of Legendre heads")
        rows.append("m=%d:%s" % (m, e))
    for n in range(1, 400):
        require(DEL[n] % 2 == 1, "D_n odd")
    emit("[2] Lucas D_n = prod D_(digit) mod 3 (n<=2187); v3(D_(3^m))=m+1 and v3(D_(3^m+1))=m (m<=7);"
         " digit law for v3(D_n) (n<=2187); v3(den S_n)=2v3(D_n)-1 or 0 (n<=160)")
    emit("[2] v3(den S_n) for n=q-1,q,q+1,2q: " + " ".join(rows))


# ---------------------------------------------------------------- section 3: band laws

def section_bands():
    counts = {"L": 0, "S23": 0, "S913": 0, "pair127": 0, "pair4_351": 0}
    exceptions = []
    for m in (3, 4, 5):
        q = pow(3, m)
        L = HEADS[q]
        for p in PRIMES:
            if p < 5 or p > q or 2 * p <= q or p * p <= q:
                continue
            if p == 19:
                require(L.denominator % 19 != 0, "19 cancels in L_q on its band")
                continue
            require(val(L.denominator, p) == 1 and residue(L, p) == rmod(19, 27, p), "Fermat band law for L_q")
            counts["L"] += 1
        for n in (q - 1, q, q + 1):
            S = get_leg(n)
            for p in PRIMES:
                if p < 5 or p > n or 3 * p <= 2 * n:
                    continue
                if DEL[n - p] % p == 0:
                    exceptions.append((n, p))
                    continue
                require(val(S.denominator, p) == 1 and residue(S, p) == rmod(2, 3, p), "Legendre band law 2/3")
                counts["S23"] += 1
                if p <= q and p != 19 and 2 * p > q:
                    require(residue(L - S, p) == rmod(1, 27, p), "pair law 1/27")
                    counts["pair127"] += 1
        S2 = get_leg(2 * q)
        for p in PRIMES:
            if 5 * p > 4 * q and p <= q and p != 13 and p != 19:
                if DEL[2 * q - 2 * p] % p == 0:
                    exceptions.append((2 * q, p))
                    continue
                require(val(S2.denominator, p) == 1 and residue(S2, p) == rmod(9, 13, p), "Legendre band law 9/13")
                require(residue(L - S2, p) == rmod(4, 351, p), "pair law 4/351")
                counts["S913"] += 1
                counts["pair4_351"] += 1
            if 3 * p > 4 * q and p <= 2 * q and DEL[2 * q - p] % p:
                require(residue(S2, p) == rmod(2, 3, p), "Legendre band law 2/3 at order 2q")
                counts["S23"] += 1
    emit("[3] band laws checked: [lL_q]=19/27 on (q/2,q]: %d; [lS_n]=2/3 on (2n/3,n]: %d; [lS_2q]=9/13 on (4q/5,q]: %d;"
         " pair [l(L_q-S_n)]=1/27: %d; pair [l(L_q-S_2q)]=4/351: %d (q=27,81,243)" %
         (counts["L"], counts["S23"], counts["S913"], counts["pair127"], counts["pair4_351"]))
    emit("[3] excluded primes with l | D_(n-l) (law hypothesis fails): %s" % exceptions)
    fails = []
    for q, n, p in ((27, 28, 19), (243, 244, 163)):
        L, S = HEADS[q], get_leg(n)
        require(val(S.denominator, p) == 1 and val(L.denominator, p) <= 1 and DEL[n - p] % p == 0, "simple poles at the failure")
        fails.append((q, n, p, residue(L - S, p), rmod(1, 27, p)))
    require([f[3:] for f in fails] == [(1, 12), (152, 157)], "difference law fails without the Delannoy-unit hypothesis")
    emit("[3] M1: without l not| D_(n-l) the difference law fails: (q,n,l,[l(L_q-S_n)],1/27 mod l) = %s" % fails)
    L27, S26 = HEADS[27], get_leg(26)
    v7 = (val(DEL[26], 7), val(S26.denominator, 7), val(L27.denominator, 7))
    require(v7 == (3, 4, 1), "M2 valuations at (27,26,7)")
    small26 = [p for p in PRIMES if 5 <= p < 26 and DEL[26] % p == 0]
    small80 = [p for p in PRIMES if 5 <= p < 80 and DEL[80] % p == 0]
    require(small26 == [7, 13] and small80 == [7, 13, 23, 31], "small Delannoy primes")
    v13 = (val(get_leg(242).denominator, 13), val(get_leg(244).denominator, 13), val(HEADS[243].denominator, 13))
    require(v13 == (2, 1, 2) and get_leg(162).denominator % 13 and get_leg(486).denominator % 131, "13 and 131 cancellations")
    emit("[3] M2: (q,n,l)=(27,26,7) has l^2>q but (v7 D_26, v7 den S_26, v7 den L_27)=%s, so [7 S_26]_7 is undefined;"
         " small Delannoy primes 5<=p<n: D_26 %s, D_80 %s; v13 den S_242, S_244, L_243 = %s; 13 not| den S_162, 131 not| den S_486"
         % (v7, small26, small80, v13))


# ---------------------------------------------------------------- section 4: matched shifts

def window(q, p):
    m = 0
    t = q
    while t > 1:
        t //= 3
        m += 1
    lo = max((q + 1) // 2, (p + 1) // 2)
    hi = min((3 * q - 5) // 2, p - 1)
    return m, lo, hi


def stoneham_core_residue(q, m):
    u = 0
    for i in range(1, m + 1):
        u += pow(3, m - i) * pow(pow(2, pow(3, i), q), -1, q)
    return u % q


def head_record(R, k, off=0):
    """Phase record of head R at shift k against the target x + off (off = 0 for ln 2 itself)."""
    v = R * pow(2, k)
    d = v.denominator
    a = v.numerator % d
    phi = Fraction(a, d)
    e_lo, e_hi = (R - XHI - off) * pow(2, k), (R - XLO - off) * pow(2, k)
    sign = 1 if e_lo > 0 else (-1 if e_hi < 0 else 0)
    require(sign != 0, "error sign")
    emax = max(abs(e_lo), abs(e_hi))
    t = fpart(16 * phi)
    dist = min(t, 1 - t) * Fraction(1, 16)
    margin = dist - emax
    return {"d": d, "a": a, "word": floor(16 * phi), "sign": sign, "ebits": log2_floor_inv(emax),
            "e32": floor(emax * pow(2, 32)), "dist32": floor(dist * pow(2, 32)), "margin": margin}


def section_matched():
    summary = []
    for q, p in ((9, 11), (27, 29), (81, 83)):
        m, n0, n1 = window(q, p)
        L = HEADS[q] if q in HEADS else three_node(q)
        HEADS[q] = L
        heads = [("L", L)] + [("S%d" % n, get_leg(n)) for n in orders(q)]
        U = stoneham_core_residue(q, m)
        protected = []
        certified = {name: 0 for name, _ in heads}
        minmargin = {name: None for name, _ in heads}
        for n in range(n0, n1 + 1):
            k = 2 * n
            wx = word16(XLO, XHI, k)
            c = U * pow(2, k, q) % q
            u = 16 * c // q
            vv = word16(XLO - SHI, XHI - SLO, k)
            require(wx in ((u + vv) % 16, (u + vv + 1) % 16), "carry identity")
            if (u + vv) % 16 in (0, 1, 2, 3):
                protected.append(n)
            recs = []
            for name, R in heads:
                r = head_record(R, k)
                require(r["sign"] == (1 if name == "L" else -1), "opposite signs")
                if r["margin"] > 0:
                    require(r["word"] == wx, "certified word")
                    certified[name] += 1
                mm = floor(r["margin"] * pow(2, 32))
                minmargin[name] = mm if minmargin[name] is None else min(minmargin[name], mm)
                recs.append((name, r))
            if q == 9:
                for name, r in recs:
                    emit("[4] q=9 n=%d k=%d %s: den=%d num=%d word=%d err_sign=%+d err*4^n<=2^-%d (floor 2^32*err=%d)"
                         " dist16*2^32=%d margin>0=%s x_word=%d" %
                         (n, k, name, r["d"], r["a"], r["word"], r["sign"], r["ebits"], r["e32"], r["dist32"],
                          r["margin"] > 0, wx))
                emit("[4] q=9 n=%d gcd(den L, den S_n) for n=8,9,10,18: %s; u=%d v=%d total=%d protected=%s" %
                     (n, [gcd(recs[0][1]["d"], recs[i][1]["d"]) for i in range(1, 5)], u, vv, wx,
                      (u + vv) % 16 in (0, 1, 2, 3)))
            elif q == 27:
                emit("[4] q=27 n=%d x_word=%d u=%d v=%d | " % (n, wx, u, vv) + " ".join(
                    "%s:w%d,m%s,num%%10^6=%d" % (name, r["word"], "+" if r["margin"] > 0 else "-", r["a"] % 1000000)
                    for name, r in recs))
        gl = [gcd(odd(L.denominator), odd(R.denominator)) for _, R in heads[1:]]
        last = [head_record(R, 2 * n1)["ebits"] for _, R in heads]
        emit("[4] window (q,p)=(%d,%d) n=%d..%d: protected zero shifts %s; certified words %s;"
             " min margin*2^32 %s; err bits at last shift %s; odd gcd bits %s" %
             (q, p, n0, n1, protected, [certified[nm] for nm, _ in heads],
              [minmargin[nm] for nm, _ in heads], last, [g.bit_length() for g in gl]))
        summary.append(len(protected))
    require(summary == [2, 2, 12], "Phase 53 protected counts reproduced")


# ---------------------------------------------------------------- section 5: translation lattices

ALPHABETS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def phase_ints(k, W):
    """Outward integer enclosure [pl, ph] / 2^W of {2^k x}."""
    a = fpart(XLO * pow(2, k))
    b = a + (XHI - XLO) * pow(2, k)
    pl = floor(a * pow(2, W))
    ph = ceil(b * pow(2, W))
    require(ph - pl <= 2 and ph < pow(2, W) + 2, "phase enclosure")
    return pl, ph


def crange(G, A, d, W, pl, ph):
    """Ranges of c in [0,G) with {phi + c/G} possibly in [A/4^d, (A+1)/4^d), phi in [pl,ph]/2^W."""
    R = 1 << W
    step = R >> (2 * d)
    lo_num = A * step - ph
    hi_num = (A + 1) * step - pl
    out = []
    for j in (0, 1):
        cl = -((-(G * (lo_num + j * R))) >> W)
        cu = -((-(G * (hi_num + j * R))) >> W) - 1
        cl, cu = max(cl, 0), min(cu, G - 1)
        if cl <= cu:
            out.append((cl, cu))
    return out


def leaf_digits(G, c, D, W, pv):
    num = (pv * G + c * (1 << W)) << (2 * D)
    return (num // (G << W)) % pow(4, D)


def avoid_search(G, k, D, alphabet, W, first_only=False, admissible=None):
    """Translates x + c/G (G odd, c != 0) whose base-4 digits k/2+1..k/2+D lie in alphabet.

    The search runs over the phase index cp = [2^k c]_G; it returns pairs (c, cp)."""
    pl, ph = phase_ints(k, W)
    inv = pow(pow(2, k, G), -1, G) if G > 1 else 0
    found = []
    ambiguous = 0
    stack = [(0, 0)]
    nodes = 0
    while stack:
        d, A = stack.pop()
        nodes += 1
        rng = crange(G, A, d, W, pl, ph)
        if not rng:
            continue
        if d == D:
            for cl, cu in rng:
                for c in range(cl, cu + 1):
                    if c == 0:
                        continue
                    a, b = leaf_digits(G, c, D, W, pl), leaf_digits(G, c, D, W, ph)
                    if a == A and b == A:
                        cc = c * inv % G
                        if admissible is None or admissible(cc):
                            found.append((cc, c))
                            if first_only:
                                return found, ambiguous, nodes
                    elif a == A or b == A:
                        ambiguous += 1
            continue
        for digit in alphabet[::-1]:
            stack.append((d + 1, 4 * A + digit))
    return found, ambiguous, nodes


def lattice_parts(G, threshold):
    """Split odd G into the free part (3 and primes l>=5 with l^2 <= threshold) and the anchored rest."""
    free = 1
    for p in PRIMES:
        if p == 2 or p * p > threshold and p != 3:
            continue
        if G % p == 0:
            free *= pow(p, val(G, p))
    return free, G // free


def prod_list(xs):
    t = 1
    for x in xs:
        t *= x
    return t


def omega(n):
    return sum(1 for p in PRIMES if n % p == 0)


def section_lattices():
    emit("[5] anchored translation lattice: anchors = primes l>=5 with l^2 > max cutoff (explicit band residues);"
         " G_free = odd unanchored part of gcd")
    for q, p in ((27, 29), (81, 83), (243, 251)):
        m, n0, n1 = window(q, p)
        D = n1 - n0 + 2
        span = 2 * D
        k = 2 * n0
        W = 2 * D + 320
        L = HEADS[q]
        for n in orders(q):
            if q == 243 and n != q - 1:
                continue
            G = odd(gcd(L.denominator, get_leg(n).denominator))
            free, anch = lattice_parts(G, max(q, n))
            require(free * anch == G, "lattice split")
            pig = free < pow(2, span)
            S = get_leg(n)
            counts = []
            admissible = []
            ctrl = 0
            for A in ALPHABETS:
                found, amb, nodes = avoid_search(free, k, D, A, W)
                require(amb == 0, "ambiguous leaf")
                counts.append(len(found))
                good = 0
                for c, cp in found:
                    delta = Fraction(c, free)
                    require(set(digits_at(XLO + delta, XHI + delta, k, D)) <= set(A), "independent anchored digits")
                    if (L + delta).denominator == L.denominator and (S + delta).denominator == S.denominator:
                        good += 1
                        dg = digits_at(XLO + delta, XHI + delta, k, D)
                        if dg == avoider_digits("2/5", n0 + 1, D) or dg == avoider_digits("irr", n0 + 1, D):
                            ctrl += 1
                admissible.append(good)
            emit("[5] q=%d pair(L_q,S_%d) window n=%d..%d (%d digits): G_odd bits=%d, G_free=%d (bits %d, v3=%d),"
                 " pigeonhole universal-steering exclusion=%s, avoiding nonzero translates per alphabet %s,"
                 " of which denominator-preserving %s, control strings realized %d" %
                 (q, n, n0, n1, D, G.bit_length(), free, free.bit_length(), val(free, 3), pig, counts, admissible, ctrl))
            ANCHOR_COUNTS[(q, n)] = admissible
            if n == q - 1:
                require(counts == [0, 0, 0, 0, 0, 0] and pig, "no anchored avoiding translate for the order q-1 partner")
    # single-head L_q with Phase 53 anchors: band residues and Z_q mod 3^(m+6)
    for q in (27, 81, 243):
        free3 = pow(3, 3 * q - 6)
        emit("[5] single head L_%d with band residues and Z_q mod 3^(m+6) anchored: free 3-adic channel 3^%d (%d bits)"
             % (q, 3 * q - 6, free3.bit_length()))
    # elementary Theorem A bound
    rows = []
    for m in range(3, 9):
        q = pow(3, m)
        small = 1
        for p in PRIMES:
            if 5 <= p and p * p <= q:
                small *= pow(p, val_floor_log(q, p))
        bound = pow(3, m - 1) * small
        crude = pow(3, m - 1) * pow(q, (isqrt(q) + 1) // 2 + 1)
        require(bound <= crude and crude.bit_length() < q + 1, "Theorem A elementary bound")
        rows.append("m=%d:%d<%d<%d" % (m, bound.bit_length(), crude.bit_length(), q + 1))
    emit("[5] Theorem A bound bits(3^(m-1) prod_{5<=l<=sqrt q} l^floor(log_l q)) < bits(3^(m-1) q^(sqrt(q)/2+1)) < q+1 <= span: "
         + " ".join(rows))


def val_floor_log(q, p):
    e = 0
    t = p
    while t <= q:
        e += 1
        t *= p
    return e


# ---------------------------------------------------------------- section 6: explicit proxies (translation-invariant data)

def avoider_digits(kind, start, count):
    out = []
    for i in range(start, start + count):
        if kind == "2/5":
            out.append(1 if i % 2 else 2)
        else:
            t = (i + 1) // 2
            sq = isqrt(t) * isqrt(t) == t
            if i % 2:
                out.append(2 if sq else 1)
            else:
                out.append(1 if sq else 2)
    return out


def check_controls():
    y = Fraction(2, 5)
    dg = digits_at(y, y, 0, 40)
    require(dg == avoider_digits("2/5", 1, 40), "2/5 digits")
    irr = avoider_digits("irr", 1, 120)
    require(set(irr) == {1, 2} and irr[0:2] == [2, 1] and irr[2:4] == [1, 2] and irr[6:8] == [2, 1], "irrational avoider digits")
    emit("[6] controls: 2/5 = 0.(12)_4 and the BA-243 avoider (pair 21 at square pair indices, 12 elsewhere) both use only {1,2}")


def band_modulus(heads, lo, hi):
    M = 1
    for p in PRIMES:
        if lo <= p <= hi and all(R.denominator % p == 0 for R in heads):
            M *= p
    return M


def admissible_factory(heads, M):
    forb = {}
    for p in PRIMES:
        if M % p:
            continue
        cls = set()
        cof = M // p
        for R in heads:
            if val(R.denominator, p) == 1:
                cls.add((-residue(R, p) * cof) % p)
        forb[p] = cls

    def admissible(c):
        return all(c % p not in cls for p, cls in forb.items())
    return admissible


def steer(heads, M, k, D, target, W, admissible):
    pl, ph = phase_ints(k, W)
    A = 0
    for t in target:
        A = 4 * A + t
    for cl, cu in crange(M, A, D, W, pl, ph):
        for cp in range(cl, min(cu, cl + 5000) + 1):
            if leaf_digits(M, cp, D, W, pl) == A and leaf_digits(M, cp, D, W, ph) == A:
                c = cp * pow(pow(2, k, M), -1, M) % M
                if c and admissible(c):
                    return c
    return None


def verify_proxy(heads, delta, k, D, target):
    y_lo, y_hi = XLO + delta, XHI + delta
    require(digits_at(y_lo, y_hi, k, D) == target, "proxy digits")
    for R in heads:
        require((R + delta).denominator == R.denominator, "proxy preserves denominator")
        require((R + delta) - (y_lo) == R - XLO, "proxy preserves tail")
    require((heads[0] + delta) - (heads[1] + delta) == heads[0] - heads[1], "proxy preserves difference")


PROXY81 = {}


def section_proxies():
    check_controls()
    # (a) q=27 translation-invariant pair data: exhaustive avoider counts
    q, p = 27, 29
    m, n0, n1 = window(q, p)
    D = n1 - n0 + 2
    k = 2 * n0
    W = 2 * D + 320
    L, S = HEADS[q], get_leg(q - 1)
    M = band_modulus([L, S], 5, q)
    adm = admissible_factory([L, S], M)
    counts = []
    for A in ALPHABETS:
        found, amb, nodes = avoid_search(M, k, D, A, W, admissible=adm)
        require(amb == 0, "ambiguous")
        for c, cp in found:
            delta = Fraction(c, M)
            require(set(digits_at(XLO + delta, XHI + delta, k, D)) <= set(A), "independent proxy digits")
            require((L + delta).denominator == L.denominator and (S + delta).denominator == S.denominator, "proxy dens")
        counts.append(len(found))
    ctrl = []
    for kind in ("2/5", "irr"):
        tgt = avoider_digits(kind, n0 + 1, D)
        found, amb, nodes = avoid_search(M, k, D, sorted(set(tgt)), W, admissible=adm)
        ctrl.append(sum(1 for c, cp in found if leaf_digits(M, cp, D, W, phase_ints(k, W)[0]) == int("".join(str(t) for t in tgt), 4)))
    emit("[6] q=27 pair(L_27,S_26) translation-invariant data: M=%d (bits %d, primes %s); admissible nonzero translates"
         " avoiding each alphabet on n=%d..%d: %s; exact control strings realized: 2/5:%d irr:%d" %
         (M, M.bit_length(), [pp for pp in PRIMES if M % pp == 0], n0, n1, counts, ctrl[0], ctrl[1]))
    require(min(counts) > 0, "translation-invariant data admit avoiding proxies at q=27")
    # (b) q=81 translation-invariant pair data: steered proxies onto both controls
    q, p = 81, 83
    m, n0, n1 = window(q, p)
    D = n1 - n0 + 2
    k = 2 * n0
    W = 2 * D + 320
    L, S = HEADS[q], get_leg(q - 1)
    M = band_modulus([L, S], 5, q)
    adm = admissible_factory([L, S], M)
    for kind in ("2/5", "irr"):
        tgt = avoider_digits(kind, n0 + 1, D)
        c = steer([L, S], M, k, D, tgt, W, adm)
        require(c is not None, "steering succeeded")
        delta = Fraction(c, M)
        verify_proxy([L, S], delta, k, D, tgt)
        PROXY81[kind] = delta
        changed = [pp for pp in PRIMES if M % pp == 0 and pp * pp > q and c % pp and residue(L + delta, pp) != residue(L, pp)]
        inside = S + delta < XLO + delta < L + delta
        literal = S < XLO + delta < L
        emit("[6] q=81 pair(L_81,S_80) translation-invariant proxy onto %s: Delta=c/M, M bits %d, c bits %d; digits %d..%d"
             " all in {1,2} (zero escapes on n=%d..%d); both denominators, tails, difference preserved;"
             " anchored band residues changed at %d primes; literal-head bracket S_80<y<L_81 holds: %s (translated: %s)" %
             (kind, M.bit_length(), c.bit_length(), n0 + 1, n0 + D, n0, n1, len(changed), literal, inside))
        require(len(changed) > 0 and not literal and inside, "proxy rejected only by anchored data")
    # (c) q=81 single head with Phase 53 anchors: 3-adic proxy
    M3 = pow(3, 3 * q - 6)
    tgt = avoider_digits("2/5", n0 + 1, D)
    c = steer([L], M3, k, D, tgt, W, lambda c: c % 3 != 0)
    require(c is not None, "3-adic steering")
    delta = Fraction(c, M3)
    verify_proxy([L, L], delta, k, D, tgt)
    Z, Zp = L * pow(3, 3 * q + m), (L + delta) * pow(3, 3 * q + m)
    diff = (Zp - Z) * Fraction(1, pow(3, m + 6))
    require(diff.denominator % 3 != 0, "Z_q mod 3^(m+6) preserved")
    require(val((Zp + 2).numerator, 3) == m + 1 and (Zp + 2).denominator % 3 != 0, "v3(Z_q+2)=m+1 preserved")
    bands_ok = all(residue(L + delta, pp) == residue(L, pp) for pp in PRIMES if 5 <= pp <= q and pp * pp > q and L.denominator % pp == 0)
    s_den = val((S + delta).denominator, 3)
    emit("[6] q=81 single-head 3-adic proxy Delta=c/3^%d onto 2/5 digits: L_81 denominator, all band residues (%s),"
         " Z_q mod 3^(m+6) and v3(Z_q+2)=m+1 preserved; partner S_80+Delta has v3(den)=%d (S_80: %d) -> rejected by pairing" %
         (3 * q - 6, bands_ok, s_den, val(S.denominator, 3)))
    require(bands_ok and s_den == 3 * q - 6, "3-adic proxy")


# ---------------------------------------------------------------- section 7: translation statistics (C1)

def distinct_words(lo, hi, q, p):
    mw, n0, n1 = window(q, p)
    return len(set(word16(lo, hi, 2 * n) for n in range(n0, n1 + 1)))


def section_translation_stats():
    q, p = 27, 29
    mw, n0, n1 = window(q, p)
    L, S = HEADS[27], get_leg(26)
    delta = Fraction(2, 9784775)
    require(9784775 == 5 * band_modulus([L, S], 5, q), "9784775 = 5 M")
    kept = (L + delta).denominator == L.denominator and (S + delta).denominator == S.denominator
    require(kept and (L + delta) - (S + delta) == L - S and (L + delta) - (XLO + delta) == L - XLO, "invariants kept")
    w0, w1 = distinct_words(XLO, XHI, q, p), distinct_words(XLO + delta, XHI + delta, q, p)
    r0, r1 = head_record(L, 2 * n0), head_record(L + delta, 2 * n0, delta)
    m0, m1 = floor(r0["margin"] * pow(2, 32)), floor(r1["margin"] * pow(2, 32))
    require((w0, w1) == (11, 8) and (r0["dist32"], r1["dist32"]) == (74702442, 45772075) and r0["e32"] == r1["e32"]
            and m0 != m1, "C1 counterexample")
    one = Fraction(1, 9784775)
    require(val((S + one).denominator, 5) < val(S.denominator, 5) == 2 and (L + one).denominator % 11
            and L.denominator % 11 == 0, "1/9784775 cancels 5^2 in S_26 and 11 in L_27")
    emit("[7] C1: (L_27,S_26), Delta=2/9784775 keeps both denominators, the gcd, the difference and both tails, but"
         " distinct two-digit words on n=%d..%d go %d -> %d and floor(2^32 dist_L) at n=%d goes %d -> %d"
         " (floor 2^32 margin %d -> %d; error identical)" % (n0, n1, w0, w1, n0, r0["dist32"], r1["dist32"], m0, m1))
    emit("[7] C1 lemma: Delta=1/9784775 cancels the whole 5^2 of den S_26 (v5 -> %d) and the 11 of den L_27, so the"
         " denominator-preserving offsets form a proper subset of the odd grid" % val((S + one).denominator, 5))
    q, p = 81, 83
    wx = distinct_words(XLO, XHI, q, p)
    wr = distinct_words(XLO + PROXY81["2/5"], XHI + PROXY81["2/5"], q, p)
    wi = distinct_words(XLO + PROXY81["irr"], XHI + PROXY81["irr"], q, p)
    require((wx, wr, wi) == (14, 2, 4), "q=81 distinct-word changes")
    emit("[7] C1 at q=81: distinct two-digit words of x %d, of the 2/5 proxy %d, of the irrational-control proxy %d" % (wx, wr, wi))


# ---------------------------------------------------------------- section 8: engine objective demonstration

def cylinder_classes(G, k, D, target, W):
    """Exact phase indices cp in [0,G) with {2^k x} + cp/G in the base-4 cylinder of `target` (both endpoints agree)."""
    A = 0
    for t in target:
        A = 4 * A + t
    pl, ph = phase_ints(k, W)
    res = []
    for pv in (pl, ph):
        lo = Fraction(A, pow(4, D)) - Fraction(pv, pow(2, W))
        hi = Fraction(A + 1, pow(4, D)) - Fraction(pv, pow(2, W))
        res.append((ceil(G * lo), ceil(G * hi)))
    require(res[0] == res[1], "cylinder class count certified")
    return [cp % G for cp in range(res[0][0], res[0][1])]


def esym(vals, k):
    e = [Fraction(0)] * (k + 1)
    e[0] = Fraction(1)
    for v in vals:
        for j in range(k, 0, -1):
            e[j] += e[j - 1] * v
    return e


def bonferroni(heads, G, span):
    """Fifth-order Bonferroni lower bound for admissible indices among H = floor(G/2^span) consecutive ones."""
    H = G >> span
    rs = []
    for pp in PRIMES:
        if G % pp:
            continue
        e = val(G, pp)
        gp = G // pow(pp, e)
        cls = set()
        for R in heads:
            if val(R.denominator, pp) == e:
                y = R * pow(pp, e)
                cls.add((-(y.numerator * pow(y.denominator, -1, pp)) * gp) % pp)
        rs.append((pp, len(cls)))
    require(prod_list([pow(pp, val(G, pp)) for pp, _ in rs]) == G, "complete factorisation")
    ef = esym([Fraction(r, pp) for pp, r in rs], 5)
    ei = esym([Fraction(r) for _, r in rs], 5)
    dens = Fraction(0)
    for j in range(6):
        dens += ef[j] if j % 2 == 0 else -ef[j]
    main = floor(H * dens)
    err = sum(ei[1:6])
    return {"H": H, "main": main, "err": err, "certified": main - err > 1, "primes": len(rs),
            "r1": [pp for pp, r in rs if r == 1], "harmonic_gt_half": sum(Fraction(1, pp) for pp, _ in rs) > Fraction(1, 2)}


def size_test_counterexample():
    """M4: a packet with G = 3*5*7*11*13*17 passing G >= 48 V 2^4 although no nonzero offset is admissible.

    Head i has numerator a_i = 1 + (i mod (l-1)) modulo each prime l (CRT), so the classes -a_i cover every
    nonzero class modulo every l; the offset c/G cancels the l-pole of a_i/G exactly when a_i + c = 0 mod l."""
    ps = [3, 5, 7, 11, 13, 17]
    G = prod_list(ps)
    heads = []
    for i in range(16):
        a = 0
        for pp in ps:
            cof = G // pp
            a += (1 + i % (pp - 1)) * cof * pow(cof, -1, pp)
        heads.append(Fraction(a % G, G))
    require(all(R.denominator == G for R in heads), "each head has denominator G")
    V = 2 * len(heads) * len(ps) + 2
    require(V == 194 and G >= 48 * V * pow(2, 4), "size test passes")
    for pp in ps:
        require(set((-R.numerator) % pp for R in heads) == set(range(1, pp)), "forbidden classes cover all nonzero classes")
    for c in range(1, G):
        require(any(c % pp for pp in ps), "nonzero offset has a nonzero residue")
    for c in (1, 2, 1000, 123456, G - 1):
        require(any((R + Fraction(c, G)).denominator != G for R in heads), "explicit offset cancels a pole")
    return G, V


def section_engine():
    n = 18
    value = get_leg(n)
    lo, hi = XLO, XHI
    eps = max(abs(value - lo), abs(value - hi))
    clearing = val(value.denominator, 2)
    qq = value.denominator >> clearing
    width = (2 * qq - 1).bit_length()

    def card(off):
        shift = clearing
        out = []
        while 4 * qq * eps * pow(2, shift) <= 1 and pow(2, shift - clearing) <= qq:
            power = pow(2, shift + width)
            a, b = floor((lo + off) * power), floor((hi + off) * power)
            require(a == b, "card word certified")
            out.append(a % pow(2, width))
            shift += 1
        return out, shift - 1 + width
    words, prec = card(0)
    require(len(words) == 28 and width == 61 and clearing == 3 and len(set(words)) == 28 and prec == 91,
            "engine card replica")
    span_bits = len(words) + width - 1
    emit("[8] replica of legendre-window card ab002c1f (n=18): S_18=%d/%d, clearing %d, odd den %d (%d bits),"
         " precision floor %d, %d distinct words of width %d -> window bits %d..%d (%d bits)"
         % (value.numerator, value.denominator, clearing, qq, qq.bit_length(), prec, len(words), width,
            clearing + 1, clearing + span_bits, span_bits))
    # card proxy: base-4 digits 2..46 (bits 3..92) all in {1,2}, same denominator and error
    D = 45
    k = 2
    W = 2 * D + 320

    def adm(c):
        return (value + Fraction(c, qq)).denominator == value.denominator
    found, amb, nodes = avoid_search(qq, k, D, (1, 2), W, first_only=True, admissible=adm)
    require(len(found) == 1 and found[0][0] == 440082329556020601, "card proxy found")
    delta = Fraction(found[0][0], qq)
    pw, prec2 = card(delta)
    require(len(set(pw)) == 28 and prec2 == prec and not (set(pw) & set(words)), "proxy keeps the count, not the set")
    dg = digits_at(lo + delta, hi + delta, k, D)
    require(set(dg) <= {1, 2}, "proxy digits")
    emit("[8] card proxy Delta=%d/%d keeps den S_18, the signed error S_18-x, precision floor %d and the COUNT 28 of"
         " distinct width-61 words; word sets disjoint (first words %d vs %d); base-4 digits 2..46 of x+Delta: %s"
         % (found[0][0], qq, prec2, words[0], pw[0], "".join(str(t) for t in dg)))
    # literal control words on the card's 88 bits (bits 4..91) over the full cleared grid
    lit = []
    for kind in ("2/5", "irr"):
        dig = avoider_digits(kind, 1, 46)
        bits = []
        for t in dig:
            bits += [t >> 1, t & 1]
        T = 0
        for t in bits[3:91]:
            T = 2 * T + t
        cls = []
        for pv in (fpart(lo * 8), fpart(lo * 8) + (hi - lo) * 8):
            A, B = Fraction(T, pow(2, 88)) - pv, Fraction(T + 1, pow(2, 88)) - pv
            cls.append((ceil(qq * A), ceil(qq * B)))
        require(cls[0] == cls[1], "literal control count certified")
        cps = [cp % qq for cp in range(cls[0][0], cls[0][1])]
        cs = [cp * pow(8, -1, qq) % qq for cp in cps]
        info = [(c, adm(c), len(set(card(Fraction(c, qq))[0]))) for c in cs]
        lit.append((kind, info))
    require(lit[0][1] == [(228125149560644524, False, 4)] and lit[1][1] == [], "literal controls on the card")
    emit("[8] literal control bits 4..91 on the cleared grid: 2/5 -> one class c=%d (changes den S_18; %d distinct"
         " words), irrational control -> 0 classes; the {1,2} proxy matches neither control word"
         % (lit[0][1][0][0], lit[0][1][0][2]))
    # size-only steering test is not a valid predicate (M4)
    Gs, Vs = size_test_counterexample()
    emit("[8] M4: G=%d with 16 unit heads of denominator G passes G>=48*V*2^4 (V=%d) yet every nonzero offset c/G"
         " cancels a pole of some head; the size test is withdrawn" % (Gs, Vs))
    # unanchored q=243 pair: Bonferroni certificate and explicit control proxies
    L243, S242 = HEADS[243], get_leg(242)
    G243 = odd(gcd(L243.denominator, S242.denominator))
    m3, n0, n1 = window(243, 251)
    D243 = n1 - n0 + 2
    bon = bonferroni([L243, S242], G243, 2 * D243)
    require(bon["H"] == 3431667939656944756121798 and bon["main"] == 181051928194749238899299 and bon["err"] == 64705475
            and bon["certified"] and bon["primes"] == 50 and bon["r1"] == [19, 31], "q=243 Bonferroni certificate")
    js = []
    for kind in ("2/5", "irr"):
        tgt = avoider_digits(kind, n0 + 1, D243)
        T = 0
        for t in tgt:
            T = 4 * T + t
        hh = floor(G243 * (Fraction(2 * T + 1, 2 * pow(4, D243)) - XLO * pow(2, 2 * n0)))
        inv = pow(pow(2, 2 * n0, G243), -1, G243)
        for j in range(0, 64):
            c = (hh + j) * inv % G243
            dl = Fraction(c, G243)
            if (L243 + dl).denominator == L243.denominator and (S242 + dl).denominator == S242.denominator:
                require(digits_at(XLO + dl, XHI + dl, 2 * n0, D243) == tgt, "steered control word")
                js.append(j)
                break
    require(js == [19, 16], "least admissible offsets 19 and 16")
    emit("[8] unanchored (L_243,S_242): odd gcd %d bits, %d primes, sum 1/l > 1/2: %s; H=floor(G/2^252)=%d;"
         " fifth-order Bonferroni floor %d minus CRT error %d > 1 -> every 252-bit string is steerable;"
         " explicit control proxies at least offsets j=%d (2/5), j=%d (irrational)"
         % (G243.bit_length(), bon["primes"], bon["harmonic_gt_half"], bon["H"], bon["main"], bon["err"], js[0], js[1]))
    # margins through q = 243 (heads_certified: exact r["margin"] > 0, display floor(2^32 * margin))
    margins = {}
    margins_pos = {}
    for q, p, heads in ((27, 29, [HEADS[27], get_leg(27)]), (81, 83, [HEADS[81], get_leg(80)]),
                        (243, 251, [L243, S242])):
        mm, a0, a1 = window(q, p)
        mins = []
        pos_flags = []
        for R in heads:
            low = None
            all_pos = True
            for nn in range(a0, a1 + 1):
                r = head_record(R, 2 * nn)
                if not (r["margin"] > 0):
                    all_pos = False
                f = floor(r["margin"] * pow(2, 32))
                low = f if low is None else min(low, f)
            mins.append(low)
            pos_flags.append(all_pos)
        margins[q] = mins
        margins_pos[q] = pos_flags
    require(margins[243] == [4935774, 4935774] and all(all(v) for v in margins_pos.values()), "positive margins")
    emit("[8] heads_certified: min floor(2^32 margin) over every window shift: (L27,S27) %s, (L81,S80) %s,"
         " (L243,S242) %s" % (margins[27], margins[81], margins[243]))
    # verify both literal controls occur for L_81 alone under Phase 53 anchors (c / 3^237)
    mm81, a0_81, a1_81 = window(81, 83)
    D81 = a1_81 - a0_81 + 2
    c_ba243 = 105807503221062902332186846911793390430196037928236223414974258461663997090486857313386698230346615376398826047020
    dl_ba243 = Fraction(c_ba243, pow(3, 237))
    require(c_ba243 % 3 == 1 and (HEADS[81] + dl_ba243).denominator == HEADS[81].denominator, "L81 BA-243 denom")
    require(digits_at(XLO + dl_ba243, XHI + dl_ba243, 2 * a0_81, D81) == avoider_digits("irr", a0_81 + 1, D81),
            "L81 BA-243 digits")
    # literal control words for the anchored rows
    lit_anch = {}
    for q, p, n in ((27, 29, 27), (81, 83, 80), (243, 251, 242)):
        mm, a0, a1 = window(q, p)
        Dq = a1 - a0 + 2
        heads = [HEADS[q], get_leg(n)]
        G = odd(gcd(heads[0].denominator, heads[1].denominator))
        free = lattice_parts(G, max(q, n))[0]
        cnt = 0
        for kind in ("2/5", "irr"):
            for cp in cylinder_classes(free, 2 * a0, Dq, avoider_digits(kind, a0 + 1, Dq), 2 * Dq + 320):
                c = cp * pow(pow(2, 2 * a0, free), -1, free) % free
                dl = Fraction(c, free)
                if all((R + dl).denominator == R.denominator for R in heads):
                    cnt += 1
        lit_anch[q] = cnt
    emit("[8] literal control words realised by denominator-preserving anchored translates: %s" % lit_anch)
    # objective table with the full published predicate
    a27, a81, a243 = ANCHOR_COUNTS[(27, 27)], ANCHOR_COUNTS[(81, 80)], ANCHOR_COUNTS[(243, 242)]
    rows = []
    for label, heads, thr, q, p, anchored, proxy, counts, steer_cert, ctrl, cert in (
            ("card S_18 (margin 88)", [value], 18, None, None, False, True, None, False, 0, len(words) == 28),
            ("L_81 alone, Phase 53 anchors", [HEADS[81]], 81, 81, 83, True, True, None, False, 2, margins_pos[81][0]),
            ("L_81,S_80 unanchored", [HEADS[81], get_leg(80)], 81, 81, 83, False, True, None, False, 2, all(margins_pos[81])),
            ("L_243,S_242 unanchored", [L243, S242], 243, 243, 251, False, True, None, bon["certified"], 2,
             all(margins_pos[243])),
            ("L_27,S_27 anchored", [HEADS[27], get_leg(27)], 27, 27, 29, True, sum(a27) > 0, a27, False,
             lit_anch[27], all(margins_pos[27])),
            ("L_81,S_80 anchored", [HEADS[81], get_leg(80)], 81, 81, 83, True, sum(a81) > 0, a81, False,
             lit_anch[81], all(margins_pos[81])),
            ("L_243,S_242 anchored", [L243, S242], 243, 243, 251, True, sum(a243) > 0, a243, False,
             lit_anch[243], all(margins_pos[243]))):
        G = odd(heads[0].denominator)
        for R in heads[1:]:
            G = gcd(G, odd(R.denominator))
        if label.startswith("L_81 alone"):
            free = lattice_parts(G, thr)[0] // pow(3, 4 + 6)
        else:
            free = lattice_parts(G, thr)[0] if anchored else G
        if q is None:
            span = span_bits
        else:
            mm, a0, a1 = window(q, p)
            span = 2 * (a1 - a0 + 2)
        kappa = span - free.bit_length()
        exhaustive_zero = counts is not None and counts == [0, 0, 0, 0, 0, 0]
        reject = proxy or steer_cert or (not anchored and kappa <= 0)
        promote = (not reject and anchored and kappa >= 8 and exhaustive_zero and ctrl == 0 and cert)
        verdict = "REJECT" if reject else ("PROMOTE" if promote else "UNDECIDED")
        rows.append("%s: anchors %s, free bits %d, span %d, kappa %d, verified admissible proxy in a two-letter"
                    " alphabet/control %s, Bonferroni steering certificate %s, six exhaustive counts %s, literal"
                    " controls realised %d, positive margins %s -> %s"
                    % (label, "yes" if anchored else "none", free.bit_length(), span, kappa, proxy, steer_cert,
                       counts if counts is not None else "n/a", ctrl, cert, verdict))
    require(sum(a27) > 0 and sum(a81) == 0 and sum(a243) == 0, "objective table inputs")
    verdicts = [r.split("-> ")[-1] for r in rows]
    require(verdicts == ["REJECT"] * 5 + ["PROMOTE"] * 2, "verdicts")
    for r in rows:
        emit("[8] objective " + r)


def main():
    section_audit()
    section_identities()
    section_valuations()
    section_bands()
    section_matched()
    section_lattices()
    section_proxies()
    section_translation_stats()
    section_engine()
    emit("[end] all checks passed")
    sys.stdout.buffer.write(("\n".join(OUT) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
