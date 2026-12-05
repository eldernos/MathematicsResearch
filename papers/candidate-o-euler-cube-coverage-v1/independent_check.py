"""Independent exact check for Candidate O (exact binary word coverage of Euler's cube).

Standard library only.  Exact integers and fractions.Fraction; there is NO floating-point number anywhere.  The source
audits itself at start-up and rejects float or complex literals, true division, the math module, dynamic execution and
`assert` statements.  It imports no project module and reads no project file: every quantity is recomputed from the
definitions in the manuscript.  Predicates use the function ok(), which raises RuntimeError, so `python -O` executes
exactly the same checks and produces byte-identical output.

Run:  python -I -B independent_check.py          (about 1 minute)
      python -I -B -O independent_check.py       (identical output)

What the checks are, and what they are not.  They are FINITE CERTIFICATES.  Section 1 replays Jacobi's cube identity
coefficient by coefficient.  Section 2 brackets the infinite product (cubed) and the series by exact rational
inequalities and compares their binary digits.  Section 3 derives the first 8.8 million binary digits of X from
alternating partial-sum brackets only (no block formula), confirms the block theorem against them, and finds the exact
coverage thresholds for lengths 1..12 by brute force.  Sections 4-6 replay the combinatorial steps of the manuscript's
proof (hit table, seam lemma, interior uniqueness, boundary structure, type-A bounds).  None of this proves an infinite
statement: the theorem for every L >= 5 is a Paper proof in the manuscript and is Kernel-verified in Lean (see
VERIFICATION.md).
"""

import ast
import sys
from fractions import Fraction

COUNT = [0]


def audit_source(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise SystemExit("audit: float or complex literal")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise SystemExit("audit: true division")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise SystemExit("audit: augmented true division")
        if isinstance(node, ast.Name) and node.id in {"float", "complex", "eval", "exec", "__import__", "round"}:
            raise SystemExit("audit: forbidden name " + node.id)
        if isinstance(node, ast.Import) and any(a.name not in {"ast", "sys"} for a in node.names):
            raise SystemExit("audit: unexpected import")
        if isinstance(node, ast.ImportFrom) and not (
            node.module == "fractions" and [a.name for a in node.names] == ["Fraction"]
        ):
            raise SystemExit("audit: unexpected from-import")
        if isinstance(node, ast.Assert):
            raise SystemExit("audit: assert statement")


def ok(cond, msg):
    COUNT[0] += 1
    if not cond:
        raise RuntimeError("check failed: " + msg)


# ---------------------------------------------------------------------------------------------------------------
# Definitions (all exact integer arithmetic)
# ---------------------------------------------------------------------------------------------------------------

def T(n):
    return n * (n + 1) // 2


def A(n):
    """Signed block coefficient: 2n for even n, -(2n+1) for odd n."""
    return 2 * n if n % 2 == 0 else -(2 * n + 1)


def isqrt(x):
    if x < 2:
        return x
    r = 1 << ((x.bit_length() + 1) // 2)
    while True:
        s = (r + x // r) // 2
        if s >= r:
            return r
        r = s


def block_of(x):
    """Smallest m >= 1 with T(m) >= x (x >= 1): the block containing position x."""
    m = (isqrt(8 * x + 1) - 1) // 2
    while T(m) < x:
        m += 1
    while m > 1 and T(m - 1) >= x:
        m -= 1
    return m


def block_int(m):
    """The m-bit integer whose binary digits form block m (block 1 is the single digit 0)."""
    if m == 1:
        return 0
    return A(m) % (1 << m)


def window_value(a, b):
    """Integer value of the binary digits at positions a..b (1-based) of the concatenation 0 B_2 B_3 ..."""
    val = 0
    pos = a
    m = block_of(a)
    while pos <= b:
        end = min(b, T(m))
        seg_len = end - pos + 1
        seg = (block_int(m) >> (T(m) - end)) & ((1 << seg_len) - 1)
        val = (val << seg_len) | seg
        pos = end + 1
        m += 1
    return val


def code_materialized(J, L):
    return window_value(J - L + 1, J)


def top_bits(n, s):
    """First s digits of block n (1 <= s <= n, n >= 3) as an integer, in closed form."""
    if n % 2 == 1:
        return (1 << s) - 1 - ((2 * n) >> (n - s))
    return (2 * n) >> (n - s)


def code_formula(J, L):
    """Window code via the closed forms of the block theorem; never materialises a block."""
    n = block_of(J)
    h = T(n) - J
    if h + L <= n:
        return (A(n) >> h) % (1 << L)
    s = J - T(n - 1)
    if not (1 <= s <= L - 1 and L - s <= n - 1 and s <= n and n >= 3):
        raise RuntimeError("window outside the supported two-block range")
    low = A(n - 1) % (1 << (L - s))
    return (low << s) | top_bits(n, s)


def type_a_witness(L, r, hi=None):
    """An odd n with L-1 <= n <= hi and floor(2n / 2^(n-L+1)) = 2^r, or None."""
    if hi is None:
        hi = 2 * L - 2
    for n in range(L - 1, hi + 1):
        if n % 2 == 1 and (2 * n) >> (n - L + 1) == (1 << r):
            return n
    return None


def type_a(L, r=2):
    return L >= 6 and type_a_witness(L, r) is not None


def threshold(L):
    M = 1 << L
    return T(M - 18) - 2 if type_a(L) else T(M - 10) - 2


def hard_word(L):
    return (1 << (L - 1)) - (9 if type_a(L) else 5)


# ---------------------------------------------------------------------------------------------------------------
# 1. Jacobi's cube identity and Euler's pentagonal theorem, coefficient by coefficient
# ---------------------------------------------------------------------------------------------------------------

def section1():
    NQ = 1000
    E = [0] * (NQ + 1)
    E[0] = 1
    for k in range(1, NQ + 1):
        for i in range(NQ, k - 1, -1):
            E[i] -= E[i - k]
    pent = [0] * (NQ + 1)
    pent[0] = 1
    j = 1
    while j * (3 * j - 1) // 2 <= NQ:
        sg = -1 if j % 2 == 1 else 1
        for e in (j * (3 * j - 1) // 2, j * (3 * j + 1) // 2):
            if e <= NQ:
                pent[e] += sg
        j += 1
    ok(E == pent, "Euler pentagonal coefficients through q^1000")
    sq = [0] * (NQ + 1)
    for i, ei in enumerate(E):
        if ei:
            for k in range(NQ + 1 - i):
                sq[i + k] += ei * E[k]
    cube = [0] * (NQ + 1)
    for i, si in enumerate(sq):
        if si:
            for k in range(NQ + 1 - i):
                cube[i + k] += si * E[k]
    want = [0] * (NQ + 1)
    m = 0
    while T(m) <= NQ:
        want[T(m)] = (2 * m + 1) * (-1 if m % 2 == 1 else 1)
        m += 1
    ok(cube == want, "Jacobi cube identity coefficients through q^1000")
    ok(sum(1 for c in want if c) == m, "number of triangular terms")
    # negative control: dropping the factor 3 in the exponent of the Euler product is detected
    sq2 = [0] * (NQ + 1)
    for i, ei in enumerate(E):
        if ei:
            for k in range(NQ + 1 - i):
                sq2[i + k] += ei * E[k]
    ok(sq2 != want, "negative control: E^2 is not the triangular series")
    print("1. q-series: pentagonal and cube coefficients agree through q^1000 (%d triangular terms)" % m)


# ---------------------------------------------------------------------------------------------------------------
# 2. Exact bracketing of X = (prod (1 - 2^-n))^3 and of the series
# ---------------------------------------------------------------------------------------------------------------

def series_acc(Kmax):
    """acc_K = sum_{k<=K} (-1)^k (2k+1) 2^(T_K - T_k), so S_K = acc_K / 2^T_K.  Returns a list for K = 0..Kmax."""
    acc = 1
    out = [1]
    for k in range(1, Kmax + 1):
        acc = (acc << k) + (-(2 * k + 1) if k % 2 == 1 else (2 * k + 1))
        out.append(acc)
    return out


def section2():
    KP = 400
    num = 1
    for n in range(1, KP + 1):
        num *= (1 << n) - 1
    Ep = 3 * T(KP)
    hi_n, hi_e = num ** 3, Ep
    lo_n, lo_e = num ** 3 * ((1 << KP) - 1) ** 3, Ep + 3 * KP
    # tail: prod_{n>KP} (1-2^-n) lies in [1 - 2^-KP, 1) because the sum of the terms is 2^-KP (Weierstrass product inequality)
    Mx = 60
    accs = series_acc(Mx + 1)
    a = accs[Mx] << (Mx + 1)
    b = accs[Mx + 1]
    E = T(Mx + 1)
    lo_s, hi_s = (a, b) if a < b else (b, a)
    D = 380
    f = [(lo_n << D) >> lo_e, (hi_n << D) >> hi_e, (lo_s << D) >> E, (hi_s << D) >> E]
    ok(f[0] == f[1] == f[2] == f[3], "product bracket and series bracket give the same first 380 binary digits of X")
    # exact comparison of rationals (the two brackets intersect): lo_p <= hi_s and lo_s <= hi_p
    ok(Fraction(lo_n, 1 << lo_e) <= Fraction(hi_s, 1 << E) and Fraction(lo_s, 1 << E) <= Fraction(hi_n, 1 << hi_e),
       "product and series brackets intersect")
    ok(Fraction(hi_n, 1 << hi_e) - Fraction(lo_n, 1 << lo_e) < Fraction(1, 1 << 395), "product bracket width < 2^-395")
    # negative control: replacing (2k+1) by 2k in the series is detected by the digit comparison
    bad = 1
    for k in range(1, Mx + 2):
        bad = (bad << k) + (-(2 * k) if k % 2 == 1 else (2 * k))
    ok((bad << D) >> E != f[0], "negative control: wrong coefficient is detected")
    first = format(f[0], "b").zfill(D)
    ok(first[:24] == "000001100010101001100111", "first 24 binary digits of X")
    print("2. X = (prod (1-2^-n))^3 = sum (-1)^m (2m+1) 2^-T_m: both exact brackets give the same first %d binary digits" % D)
    print("   digits 1..24 of X: " + first[:24])


# ---------------------------------------------------------------------------------------------------------------
# 3. Digits from alternating brackets only; block theorem; brute-force coverage for L = 1..12
# ---------------------------------------------------------------------------------------------------------------

def scan_first_ends(bs, L, full):
    mask = (1 << L) - 1
    first = [0] * (1 << L)
    cnt = 0
    c = 0
    J = 0
    for ch in bs:
        J += 1
        c = ((c << 1) | (ch & 1)) & mask
        if J >= L and first[c] == 0:
            first[c] = J
            cnt += 1
            if cnt == full:
                break
    return first, cnt


def section3():
    K = 4200
    acc = 1
    accK = 1
    for k in range(1, K + 2):
        acc = (acc << k) + (-(2 * k + 1) if k % 2 == 1 else (2 * k + 1))
        if k == K:
            accK = acc
    a = accK << (K + 1)
    b = acc
    D = T(K + 1)
    lo, hi = (a, b) if a < b else (b, a)
    certain = D - (lo ^ hi).bit_length()
    ok(certain > 8349739 + 1000, "enough certain digits for L = 12")
    bits_str = format(lo, "b").zfill(D)[:certain]
    # block concatenation
    parts = ["0"]
    total = 1
    n = 2
    while total < certain:
        parts.append(format(block_int(n), "0%db" % n))
        total += n
        n += 1
    blocks_str = "".join(parts)[:certain]
    ok(blocks_str == bits_str, "block theorem: 0 B_2 B_3 ... equals the bracket digits (%d digits)" % certain)
    print("3. alternating brackets (K = %d): %d certain binary digits; the concatenation 0 B_2 B_3 ... matches them exactly" % (K, certain))
    bs = bits_str.encode("ascii")
    expect = {1: 6, 2: 8, 3: 24, 4: 43, 5: 251, 6: 1483, 7: 7019, 8: 28439, 9: 126251, 10: 514603, 11: 2077739,
              12: 8349739}
    lastw = {5: 11, 6: 27, 7: 59, 8: 119, 9: 251, 10: 507, 11: 1019, 12: 2043}
    print("   L  N_min(L)   last word   in binary          type A")
    for L in range(1, 13):
        first, cnt = scan_first_ends(bs, L, 1 << L)
        ok(cnt == (1 << L), "all words of length %d occur in the certain digits" % L)
        nmin = max(first)
        ok(nmin == expect[L], "N_min(%d) brute force" % L)
        lw = [w for w in range(1 << L) if first[w] == nmin]
        ok(len(lw) == 1, "unique last word at L=%d" % L)
        if L >= 5:
            ok(nmin == threshold(L), "closed form equals brute force at L=%d" % L)
            ok(lw[0] == lastw[L] and lw[0] == hard_word(L), "last word equals the hard word at L=%d" % L)
            # the word H-5 and H-9
            H = 1 << (L - 1)
            if type_a(L):
                ok(first[H - 9] == nmin, "w_{L,3} is the last word at a type-A length")
                nA = type_a_witness(L, 2)
                ok(first[H - 5] == T(nA - 1) + L - 1, "w_{L,2} first occurs at the type-A seam")
            else:
                ok(first[H - 5] == nmin, "w_{L,2} is the last word at an ordinary length")
            # one digit earlier it is absent: the first occurrence of the last word is exactly N_min
            ok(first[lw[0]] == nmin, "first occurrence of the last word is at the threshold")
            print("  %2d %10d %10d   %s %s" % (L, nmin, lw[0], format(lw[0], "0%db" % L).rjust(12), "yes" if type_a(L) else "no"))
        else:
            print("  %2d %10d" % (L, nmin))
    # negative control: carry omitted (even blocks use 2n+1 instead of 2n) is detected at digit 3
    wrong = ["0"]
    total = 1
    n = 2
    while total < 40000:
        v = (2 * n + 1 if n % 2 == 0 else -(2 * n + 1)) % (1 << n)
        wrong.append(format(v, "0%db" % n))
        total += n
        n += 1
    ws = "".join(wrong)[:40000]
    mism = [i + 1 for i in range(40000) if ws[i] != bits_str[i]]
    ok(mism[0] == 3, "negative control: carry-omitted digits first differ at position 3")
    ok(len(mism) > 0, "negative control: carry-omitted digits differ")
    print("   negative control (carry omitted): first wrong digit at position %d, %d wrong digits among the first 40000" % (mism[0], len(mism)))
    return bits_str


# ---------------------------------------------------------------------------------------------------------------
# 4. Type-A lengths, witness bound, exclusion, closed forms
# ---------------------------------------------------------------------------------------------------------------

def section4():
    # witness bound: any odd n >= L-1 with floor(2n/2^(n-L+1)) = 4 satisfies n <= 2L-2 (exhaustive to 60 L)
    # NOTE: this compares the FIRST witness returned by two search ranges; it cannot by itself exclude further, later
    # witnesses when an early one exists.  The mathematical bound n <= 2L-2 for every witness is the hand proof of Proposition 6.2.
    for L in range(5, 301):
        w = type_a_witness(L, 2, hi=60 * L)
        w0 = type_a_witness(L, 2)
        ok(w == w0, "witness bound n <= 2L-2 at L=%d" % L)
    # no type A for L = 5, 6, 7 (and L = 5 explicitly)
    for L in (5, 6, 7):
        ok(type_a_witness(L, 2) is None, "no type-A witness at L=%d" % L)
    # antitone quotient
    for L in range(2, 60):
        prev = None
        for n in range(L - 1, L + 80):
            q = (2 * n) >> (n - L + 1)
            if prev is not None:
                ok(q <= prev, "antitone quotient")
            prev = q
    # exclusion: never both r=2 and r=3 for L in 6..4000
    both = 0
    for L in range(6, 4001):
        if type_a_witness(L, 2) is not None and type_a_witness(L, 3, hi=2 * L + 20) is not None:
            both += 1
    ok(both == 0, "type A for r = 2 and r = 3 never both, 6 <= L <= 4000")
    lst = [L for L in range(5, 101) if type_a(L)]
    ok([L for L in lst if L < 41] == [8, 15, 17, 30, 32, 34, 36], "type-A lengths below 41")
    lst3 = [L for L in range(6, 101) if type_a_witness(L, 3, hi=2 * L + 20) is not None]
    print("4. type-A lengths (r = 2) up to 100: " + " ".join(str(x) for x in lst))
    print("   lengths with a type-A seam for r = 3 up to 100: " + " ".join(str(x) for x in lst3))
    ok(not any(x in lst for x in lst3), "disjoint lists")
    print("   witnesses n: " + " ".join("L=%d:n=%d" % (L, type_a_witness(L, 2)) for L in lst if L < 40))
    # closed forms and table
    table = {5: 251, 6: 1483, 7: 7019, 8: 28439, 9: 126251, 10: 514603, 11: 2077739, 12: 8349739, 13: 33476651,
             14: 134062123, 15: 536297623, 16: 2146861099, 17: 8587640983, 18: 34357248043}
    for L, v in table.items():
        ok(threshold(L) == v, "threshold table L=%d" % L)
    ok(threshold(5) == 251 and hard_word(5) == 11, "control L=5")
    ok(threshold(8) == 28439 and hard_word(8) == 119, "control L=8")
    ok(threshold(10) == 514603 and hard_word(10) == 507, "control L=10")
    ok(threshold(15) == 536297623 and hard_word(15) == 16375, "control L=15")
    for L in range(5, 61):
        M = 1 << L
        if type_a(L):
            ok(2 * threshold(L) == M * M - 35 * M + 302, "closed form (type A)")
        else:
            ok(2 * threshold(L) == M * M - 19 * M + 86, "closed form (ordinary)")
        ok(threshold(L) < (1 << (2 * L - 1)), "N_min(L) < 2^(2L-1)")
        ok(threshold(L) >= T(M - 18) - 2, "lower envelope")
        ok(threshold(L + 1) > threshold(L), "monotone thresholds")
    # oscillation: U(N_min(L)) - log2(N)/2 > 1/2 and U(N_min(L) - 1) - log2(N)/2 > -1/2 are both equivalent to N < 2^(2L-1)
    # and the gap 2^(2L-1) - N_min(L) is o(2^(2L-1)); print the relative gap at L = 60 as an exact fraction
    M = 1 << 60
    gap = Fraction((1 << 119) - threshold(60), 1 << 119)
    ok(gap < Fraction(1, 1 << 54), "relative gap at L=60")
    print("   closed forms: 2*N_min = M^2 - 19 M + 86 (ordinary), M^2 - 35 M + 302 (type A), M = 2^L: verified for 5 <= L <= 60")
    print("   thresholds L = 13..18: " + " ".join(str(threshold(L)) for L in range(13, 19)))


# ---------------------------------------------------------------------------------------------------------------
# 5. Hit table for the upper bound (exhaustive for L = 8..16, boundaries and strides to L = 100)
# ---------------------------------------------------------------------------------------------------------------

def route(L, c, v, nA):
    """The manuscript's hit table: returns the end position J of a window with code v (cut c = 5 or 9)."""
    M = 1 << L
    H = M >> 1
    tau = (L + 3) // 2
    sig = (L + 2) // 2
    g = (L + 3).bit_length()
    d = v - H
    if v < tau:
        n = 2 * (((v + 1) << g) - 1)
        return T(n) - (g + 2)
    if v <= H - c:
        return T(2 * v) - 2
    if -c < d < c:
        if d % 2 == 0:
            return T(H + d) - 1
        if d % 4 == 1:
            n = (H >> 1) - (d + 1) // 2
            return T(n)
        if d == -1:
            return T(2 * L) + L - 1
        if d == 3:
            return T((1 << (L - 4))) + 2
        if d == 7:
            return T((1 << (L - 5))) + 3
        if d == -5:
            return T(nA - 1) + L - 1
        raise RuntimeError("unrouted central offset")
    t = M - 1 - v
    if v >= H + c and t >= sig:
        return T(2 * t + 1) - 2
    n = 2 * (((t + 1) << g) - 1) + 1
    return T(n) - (g + 2)


def check_route(L, c, v, nA, mat):
    J = route(L, c, v, nA)
    M = 1 << L
    ok(L <= J <= T(M - 2 * c) - 2, "route end within deadline L=%d c=%d v=%d" % (L, c, v))
    ok(J < T(M - 2 * c) - 2 or v == (M >> 1) - c, "only the word 2^(L-1) - c needs the full deadline, L=%d c=%d v=%d" % (L, c, v))
    got = code_materialized(J, L) if mat else code_formula(J, L)
    ok(got == v, "route code L=%d c=%d v=%d" % (L, c, v))


def section5():
    total = 0
    for L in range(8, 17):
        M = 1 << L
        nA = type_a_witness(L, 2)
        mat = L <= 12
        cuts = (5, 9) if nA is not None else (5,)
        for c in cuts:
            for v in range(M):
                check_route(L, c, v, nA, mat)
                total += 1
    # the formula-based and materialised window codes agree on every hit of L = 8..12 (done above for mat) and on L = 13, 14
    for L in (13, 14):
        nA = type_a_witness(L, 2)
        for v in range(0, 1 << L, 7):
            J = route(L, 5, v, nA)
            ok(code_materialized(J, L) == code_formula(J, L), "materialised equals formula at L=%d" % L)
    for L in range(17, 101):
        M = 1 << L
        H = M >> 1
        nA = type_a_witness(L, 2)
        tau = (L + 3) // 2
        sig = (L + 2) // 2
        for c in ((5, 9) if nA is not None else (5,)):
            pts = set()
            for base in (0, tau, H - c, H, H + c, M - 1 - sig, M - 1):
                for e in range(-16, 17):
                    if 0 <= base + e < M:
                        pts.add(base + e)
            step = M // 997 + 1
            for v in range(0, M, step):
                pts.add(v)
            for v in sorted(pts):
                check_route(L, c, v, nA, False)
                total += 1
    print("5. hit table for the upper bound: %d (width, cut, word) triples verified (exhaustive for 8 <= L <= 16, boundaries and strides to L = 100)" % total)
    # the seam lemma: closed forms agree with the materialised digits
    cnt = 0
    for n in range(3, 400):
        for s in range(1, min(n, 40) + 1):
            ok(top_bits(n, s) == window_value(T(n - 1) + 1, T(n - 1) + s), "top_bits closed form n=%d s=%d" % (n, s))
            cnt += 1
    for n in range(4, 300):
        for L in range(6, 25):
            for s in range(1, L):
                if L - s <= n - 1 and s <= n:
                    J = T(n - 1) + s
                    ok(code_formula(J, L) == code_materialized(J, L), "seam closed form n=%d L=%d s=%d" % (n, L, s))
                    cnt += 1
    print("   seam lemma: %d closed-form versus materialised digit comparisons" % cnt)
    # seam hits of the table: preconditions
    for L in range(8, 200):
        n1, n2, n3 = 2 * L + 1, (1 << (L - 4)) + 1, (1 << (L - 5)) + 1
        ok(n1 % 2 == 1 and L - (L - 1) <= n1 - 1 and (2 * n1).bit_length() <= n1 - (L - 1), "seam d=-1 preconditions")
        ok(n2 % 2 == 1 and L - 2 <= n2 - 1 and (2 * n2).bit_length() <= n2 - 2, "seam d=3 preconditions")
        ok(n3 % 2 == 1 and L - 3 <= n3 - 1 and (2 * n3).bit_length() <= n3 - 3, "seam d=7 preconditions")
    # the d = 7 seam needs L >= 8: at L = 7 the precondition fails; the d = 3 seam needs L >= 7: fails at L = 6
    ok(not (2 * ((1 << 2) + 1) + 1 <= (1 << (((1 << 2) + 1) - 3))), "d=7 seam fails at L=7")
    ok(not (2 * ((1 << 2) + 1) + 1 <= (1 << (((1 << 2) + 1) - 2))), "d=3 seam fails at L=6")
    # size inequalities of the small/large routes
    for L in range(9, 400):
        ok(2 * (L + 3) * (L + 4) + 19 <= (1 << L), "small/large route size inequality")
    ok(2 * 5 * 16 - 2 + 19 <= 256, "small route size at L=8")
    print("   seam and size preconditions verified")


# ---------------------------------------------------------------------------------------------------------------
# 6. Lower bound: interior uniqueness, boundary structure, early windows
# ---------------------------------------------------------------------------------------------------------------

def section6(bits_str):
    for L in range(6, 14):
        M = 1 << L
        for r in (2, 3):
            v = (M >> 1) - (1 << r) - 1
            n0 = 2 * v
            ok(n0 == M - (1 << (r + 1)) - 2, "n0 formula")
            hits = []
            for n in range(2, 2 * M + 40):
                top = (2 * n).bit_length() + 2
                for h in range(0, min(top, n - L) + 1):
                    if h + L <= n and (A(n) >> h) % M == v:
                        hits.append((n, h))
            ok((n0, 2) in hits, "interior hit exists at n0")
            small = [x for x in hits if T(x[0]) - x[1] <= T(n0) - 2]
            ok(small == [(n0, 2)], "interior hits at or before J0 consist of (n0, 2) alone, L=%d r=%d" % (L, r))
            ok(all(x[0] >= M for x in hits if x != (n0, 2)), "every other interior hit has n >= 2^L")
    print("6. interior occurrences of w_{L,r} (6 <= L <= 13, r = 2, 3): only (n, h) = (2^L - 2^(r+1) - 2, 2) up to that end; all others have n >= 2^L")
    # boundary structure of blocks
    for n in range(6, 3000):
        ell = (2 * n).bit_length()
        ok(n - ell >= 2, "n - ell_n >= 2 for n >= 6")
        Bn = block_int(n)
        Bp = block_int(n - 1)
        if n % 2 == 0:
            ok(Bn >> (n - 2) == 0, "even block starts 00")
            ok(Bp & 3 == 1, "block before an even block ends 01")
        else:
            ok(Bn >> (n - 2) == 3, "odd block starts 11")
            ok(Bp & 3 == 0, "block before an odd block ends 00")
        ok(Bn == (1 << n) - 2 * n - 1 if n % 2 == 1 else Bn == 2 * n, "block integers for n >= 3")
    print("   block boundaries for 6 <= n < 3000: even block = 00..., preceded by ...01; odd block = 11..., preceded by ...00")
    # early windows: ends J <= 28
    first28 = bits_str[:28]
    ok(first28 == "0000011000101010011001110001", "first 28 digits")
    bad = []
    for L in range(6, 29):
        for J in range(L, 29):
            w = first28[J - L:J]
            if "00" not in w:
                bad.append((L, J, w))
    ok(bad == [(6, 15, "010101"), (6, 16, "101010"), (7, 16, "0101010")],
       "the only 00-free windows of length >= 6 ending by 28 are 010101, 101010, 0101010")
    ok(all("11" not in w for (_, _, w) in bad), "none of them contains 11")
    for L in range(6, 29):
        H = 1 << (L - 1)
        for J in range(L, 29):
            val = int(first28[J - L:J], 2)
            ok(val != H - 5 and val != H - 9, "hard words absent from the first 28 digits")
    print("   first 28 digits: " + first28 + "; the only 00-free windows of length >= 6 are 010101, 101010, 0101010 (none contains 11)")
    # w_{L,r} has no 00 and ends with at least two ones
    for L in range(6, 200):
        for r in (2, 3):
            if L - 2 - r >= 1:
                s = format((1 << (L - 1)) - (1 << r) - 1, "0%db" % L)
                ok("00" not in s and s.endswith("11") and s[0] == "0", "shape of w_{L,r}")
    # a seam occurrence of w_{L,r} in the digit string beyond position 28 appears only at the type-A seam (brute force over the scanned digits)
    for L in range(6, 13):
        H = 1 << (L - 1)
        for r in (2, 3):
            wstr = format(H - (1 << r) - 1, "0%db" % L)
            p0 = bits_str.find(wstr)
            # p0 is the FIRST occurrence (str.find); only first occurrences are compared with the predicted ends below
            hits = [p0 + L] if p0 >= 0 else []
            ok(len(hits) >= 1, "w occurs")
            n0 = (1 << L) - (1 << (r + 1)) - 2
            wA = type_a_witness(L, r)
            if wA is None:
                ok(hits[0] == T(n0) - 2, "no seam: first occurrence at the interior end, L=%d r=%d" % (L, r))
            else:
                ok(hits[0] == T(wA - 1) + L - 1, "type-A seam is the first occurrence, L=%d r=%d" % (L, r))
    print("   first occurrences of w_{L,2}, w_{L,3} (6 <= L <= 12) in the digit string: interior end T(2^L - 2^(r+1) - 2) - 2, or the type-A seam")


def main():
    audit_source(__file__)
    section1()
    section2()
    bits_str = section3()
    section4()
    section5()
    section6(bits_str)
    print("checks run: %d" % COUNT[0])
    print("all independent checks passed")


if __name__ == "__main__":
    main()
    sys.exit(0)
