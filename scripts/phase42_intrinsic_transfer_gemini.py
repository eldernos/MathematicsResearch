"""Exact zero-float arithmetic verifier for Phase 42 Campaign I, Track B
(W1-B-IntrinsicTransfer-Gemini).

Strictly 100% exact int / fractions.Fraction arithmetic with an embedded
zero-float AST audit (zero float/complex literals, zero `/` true division,
zero `**` operator, zero `math`/`float`/`complex` imports or calls).
Run without -O: `python -B scripts/phase42_intrinsic_transfer_gemini.py`.
"""

import ast
from fractions import Fraction as F
from pathlib import Path


def audit(source):
    if not __debug__:
        raise RuntimeError("Replay requires assertions (run without -O)")
    tree = ast.parse(source)
    functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    allowed_builtins = {
        "AssertionError",
        "F",
        "Path",
        "RuntimeError",
        "abs",
        "all",
        "any",
        "divmod",
        "enumerate",
        "isinstance",
        "len",
        "list",
        "max",
        "min",
        "print",
        "range",
        "set",
        "sorted",
        "sum",
        "tuple",
        "type",
        "zip",
    }
    allowed_calls = set(functions) | allowed_builtins
    allowed_methods = {
        "append",
        "bit_length",
        "dump",
        "parse",
        "read_text",
        "sort",
        "walk",
    }
    allowed_imports = {
        "fractions": {("Fraction", "F")},
        "pathlib": {("Path", None)},
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value) in (int, bool, str, type(None)), (
                f"Disallowed constant type: {type(node.value)}"
            )
        assert not isinstance(node, (ast.Div, ast.Pow)), (
            f"Disallowed operator: {ast.dump(node)}"
        )
        if isinstance(node, ast.Import):
            assert all(a.name == "ast" and a.asname is None for a in node.names), (
                f"Disallowed import: {ast.dump(node)}"
            )
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0 and node.module in allowed_imports, (
                f"Disallowed import-from: {ast.dump(node)}"
            )
            assert all(
                (a.name, a.asname) in allowed_imports[node.module]
                for a in node.names
            ), f"Disallowed imported symbol: {ast.dump(node)}"
        if isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id == "pow":
                assert len(node.args) == 3 and not node.keywords, (
                    "Only 3-argument modular pow(a, e, m) is permitted"
                )
                assert not any(isinstance(a, ast.Starred) for a in node.args)
                assert not (
                    isinstance(node.args[2], ast.Constant)
                    and node.args[2].value is None
                )
            else:
                ok = (
                    (isinstance(fn, ast.Name) and fn.id in allowed_calls)
                    or (isinstance(fn, ast.Attribute) and fn.attr in allowed_methods)
                )
                assert ok, f"Disallowed call: {ast.dump(fn)}"


# ---------------------------------------------------------------------------
# Pure-integer / exact-Fraction helper primitives (zero `math` imports)
# ---------------------------------------------------------------------------

def igcd(a, b):
    assert type(a) is int and type(b) is int
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def ilcm(a, b):
    assert type(a) is int and type(b) is int
    if a == 0 or b == 0:
        return 0
    return abs(a) // igcd(a, b) * abs(b)


def ilcm_list(values):
    res = 1
    for v in values:
        res = ilcm(res, v)
    return res


def ipow(base, exp):
    assert type(base) in (int, F) and type(exp) is int and exp >= 0
    res = 1 if type(base) is int else F(1, 1)
    acc = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * acc
        acc = acc * acc
        e >>= 1
    return res


def icomb(n, k):
    assert type(n) is int and type(k) is int
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def isqrt_int(n):
    assert type(n) is int and n >= 0
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def is_prime(p):
    assert type(p) is int
    if p < 2:
        return False
    if p == 2:
        return True
    if p % 2 == 0:
        return False
    r = isqrt_int(p)
    d = 3
    while d <= r:
        if p % d == 0:
            return False
        d += 2
    return True


def val(n, p):
    assert type(n) is int and n != 0 and type(p) is int and p >= 2
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def flog(b, n):
    assert type(b) is int and b >= 2 and type(n) is int and n >= 1
    r = 0
    acc = b
    while acc <= n:
        r += 1
        acc *= b
    return r


def mult_order(b, q):
    assert type(b) is int and type(q) is int and q >= 1
    if q == 1:
        return 1
    assert igcd(b, q) == 1
    r = b % q
    t = 1
    while r != 1:
        r = (r * b) % q
        t += 1
    return t


def mult_order_smooth(b, q, max_prime):
    """Exact multiplicative order ord_q(b) for q smooth up to max_prime."""
    assert type(b) is int and type(q) is int and q >= 1 and igcd(b, q) == 1
    rem = q
    ord_acc = 1
    for r in range(2, max_prime + 1):
        if rem % r == 0:
            pe = 1
            while rem % r == 0:
                rem //= r
                pe *= r
            # ord_{r^e}(b) <= r^e <= max_prime for prime powers in lcm(1..S),
            # and even for larger pe, fast divisor reduction of phi(pe):
            phi_pe = (r - 1) * (pe // r)
            ord_pe = phi_pe
            # Factor phi_pe by trial division up to isqrt_int(phi_pe)
            tmp = phi_pe
            d = 2
            while d * d <= tmp:
                if tmp % d == 0:
                    while tmp % d == 0:
                        tmp //= d
                    while ord_pe % d == 0 and pow(b, ord_pe // d, pe) == 1:
                        ord_pe //= d
                d += 1
            if tmp > 1:
                if ord_pe % tmp == 0 and pow(b, ord_pe // tmp, pe) == 1:
                    ord_pe //= tmp
            assert pow(b, ord_pe, pe) == 1
            ord_acc = ilcm(ord_acc, ord_pe)
    assert rem == 1
    return ord_acc


def floor_frac(q):
    assert type(q) is F
    return q.numerator // q.denominator


def frac_part(q):
    assert type(q) is F
    return q - F(floor_frac(q), 1)


def dist_to_int(q):
    fp = frac_part(q)
    return min(fp, F(1, 1) - fp)


def ell(x, m):
    assert type(x) is F and type(m) is int and m >= 0
    s = F(0, 1)
    xp = x
    for r in range(1, m + 1):
        term = xp * F(1, r)
        s = s + term if (r & 1) else s - term
        xp = xp * x
    return s


# Phase 41 6-node and 12-node dyadic ln 2 identities (GF-249 / GF-250)
SIX_NODES = (
    (6, -1, 25, 441),
    (6, 1, 25, 318),
    (7, -3, 25, -82),
    (9, -5, 18, -159),
    (10, 5, 16, -147),
    (15, 37, 13, -72),
)

TWELVE_NODES = (
    (5, -1, 24, -183),
    (5, 1, 24, 18),
    (6, 1, 24, -180),
    (7, -3, 24, -172),
    (8, -3, 24, -18),
    (8, -1, 24, 174),
    (8, 5, 24, -360),
    (10, 1, 12, 174),
    (14, 15, 12, 9),
    (15, -9, 11, -174),
    (15, 31, 12, 180),
    (16, 29, 11, 174),
)


def ln2_enclosure(terms):
    """Exact rational enclosure [low, high] of ln 2 = 2 atanh(1/3)."""
    low = F(0, 1)
    p3 = 3
    for k in range(terms):
        low += F(2, (2 * k + 1) * p3)
        p3 *= 9
    # Tail: sum_{k >= terms} 2 / ((2k+1) 3^{2k+1}) < (2 / ((2*terms+1) * p3)) * (9/8)
    tail = F(9, 4 * (2 * terms + 1) * p3)
    return low, low + tail


def ln2_taylor(N):
    return sum((F(1, m * (1 << m)) for m in range(1, N + 1)), F(0, 1))


def ln2_cc01(N):
    s1 = sum((F(2, j * (1 << (2 * j))) for j in range(1, N // 2 + 1)), F(0, 1))
    s2 = sum(
        (F(1 if (j & 1) else -1, j * (1 << (3 * j))) for j in range(1, N // 3 + 1)),
        F(0, 1),
    )
    return s1 + s2


def ln2_atanh(M):
    s = F(0, 1)
    p3 = 3
    for k in range(M):
        s += F(2, (2 * k + 1) * p3)
        p3 *= 9
    return s


def ln2_nodes(nodes, n):
    return sum(
        (F(a, 1) * ell(F(j, 1 << k), h * n) for k, j, h, a in nodes),
        F(0, 1),
    )


def exact_discrepancy_sorted(points):
    """Exact extreme interval discrepancy D_N of a finite list of Fractions in [0, 1)."""
    pts = sorted(points)
    N = len(pts)
    assert N >= 1
    assert all(F(0, 1) <= p < F(1, 1) for p in pts)
    # D_N = max_{0 <= i <= j < N} max( (j-i+1)/N - (pts[j]-pts[i]), (pts[j]-pts[i]) - (j-i-1)/N )
    # Also handle intervals [0, pts[i]) and [pts[i], 1) and singletons.
    # For half-open [u, v): supremum over u < v of |count/N - (v-u)| equals
    # max( sup_{u<v} (count/N - (v-u)), sup_{u<v} ((v-u) - count/N) ).
    # Positive excess achieved on [pts[i], pts[j]+eps) -> (j-i+1)/N - (pts[j]-pts[i]).
    # Negative excess achieved on (pts[i], pts[j]) -> (pts[j]-pts[i]) - (j-i-1)/N,
    # plus boundary intervals [0, pts[j]) -> pts[j] - j/N,
    # (pts[i], 1) -> (1 - pts[i]) - (N-1-i)/N, and [0, 1) -> 0.
    # Group multiplicities at distinct points for 100% tie-safe exact discrepancy!
    uniq = []
    counts = []
    for p in pts:
        if uniq and uniq[-1] == p:
            counts[-1] += 1
        else:
            uniq.append(p)
            counts.append(1)
    m = len(uniq)
    pref = [0] * (m + 1)
    for idx in range(m):
        pref[idx + 1] = pref[idx] + counts[idx]
    best = F(0, 1)
    # Test all candidate endpoints in {0, 1} U uniq, both inclusive and open sides:
    # (a) Closed-closed [uniq[i], uniq[j]] (limit of [uniq[i], uniq[j]+eps))
    for i in range(m):
        for j in range(i, m):
            cnt = pref[j + 1] - pref[i]
            length = uniq[j] - uniq[i]
            excess = F(cnt, N) - length
            if excess > best:
                best = excess
    # (b) Open-open (uniq[i], uniq[j])
    for i in range(m):
        for j in range(i + 1, m):
            cnt = pref[j] - pref[i + 1]
            length = uniq[j] - uniq[i]
            deficit = length - F(cnt, N)
            if deficit > best:
                best = deficit
    # (c) Left boundary [0, uniq[j]) (open at uniq[j]) and [0, uniq[j]]
    for j in range(m):
        length = uniq[j]
        deficit = length - F(pref[j], N)
        if deficit > best:
            best = deficit
        excess = F(pref[j + 1], N) - length
        if excess > best:
            best = excess
    # (d) Right boundary (uniq[i], 1) and [uniq[i], 1)
    for i in range(m):
        length = F(1, 1) - uniq[i]
        deficit = length - F(N - pref[i + 1], N)
        if deficit > best:
            best = deficit
        excess = F(N - pref[i], N) - length
        if excess > best:
            best = excess
    return best


def binary_digits(q, count):
    """Exact first `count` binary digits of frac_part(q)."""
    x = frac_part(q)
    out = []
    for _ in range(count):
        x = x * 2
        if x >= 1:
            out.append(1)
            x -= 1
        else:
            out.append(0)
    return out


# ---------------------------------------------------------------------------
# B1: Actual Orbit Comparison & Sharp Usable Observation Horizon
# ---------------------------------------------------------------------------

def verify_b1_horizon():
    low, high = ln2_enclosure(120)
    assert high - low < F(1, 1 << 360)

    # 1. Certify exact floor(P_real) = 121 for 12-node step 1
    S1 = ln2_nodes(TWELVE_NODES, 1)
    assert S1 < low
    err1_lo = low - S1
    err1_hi = high - S1
    # 2^{-122} < ln 2 - S1 < 2^{-121}
    assert F(1, 1 << 122) < err1_lo and err1_hi < F(1, 1 << 121)

    # 2. Constructive finite rational witnesses for post-horizon divergence on S1:
    # Both exact Fraction witnesses x1 and x2 lie strictly in (S1, S1 + 2^{-121}),
    # matching S1 and ln 2 through bit 120, yet on the 60 post-horizon shifts [122, 182),
    # x1 has ALL 60 bits = 0 while x2 has the exact two-cycle 1/3, 2/3 (0101..., Theorem B1.2(2)).
    K = 122
    r0 = frac_part(S1 * (1 << K))
    # Choose delta1 in (0, 2^{-K}] so 2^K (S1 + delta1) is an integer (then add tiny 2^{-210})
    y1 = F(1, 1) - r0 if r0 > 0 else F(0, 1)
    x1 = S1 + y1 * F(1, 1 << K) + F(1, 1 << 210)
    # Choose delta2 in (0, 2^{-K}] so {2^K (S1 + delta2)} = 1/3
    y2 = frac_part(F(1, 3) - r0)
    if y2 == 0:
        y2 = F(1, 1)
    x2 = S1 + y2 * F(1, 1 << K)
    assert S1 < x1 < S1 + F(1, 1 << 121)
    assert S1 < x2 < S1 + F(1, 1 << 121)
    # Verify exact bit agreement on [1..120] and total divergence on [123..182]:
    # Note: S1 is slightly below a dyadic boundary only if bits after 120 are all 1; check directly!
    dS = binary_digits(S1, 185)
    d1 = binary_digits(x1, 185)
    d2 = binary_digits(x2, 185)
    # First 120 binary digits of S1, x1, x2, and ln 2 all match!
    d_lo = binary_digits(low, 120)
    d_hi = binary_digits(high, 120)
    assert d_lo == d_hi
    assert dS[:120] == d_lo and d1[:120] == d_lo and d2[:120] == d_lo
    # Post-horizon [122..182): x1 is pure 0^60, x2 is pure (01)^30 (1/3 = 0.010101...)
    assert d1[122:182] == [0] * 60
    assert d2[122:182] == [0, 1] * 30
    # Exact discrepancy of the 60 post-horizon orbit points:
    orb1 = [frac_part(x1 * (1 << j)) for j in range(122, 182)]
    orb2 = [frac_part(x2 * (1 << j)) for j in range(122, 182)]
    D_post_1 = exact_discrepancy_sorted(orb1)
    D_post_2 = exact_discrepancy_sorted(orb2)
    assert D_post_1 > F(999, 1000)
    assert D_post_2 == F(2, 3)

    # 3. Verify exact finite discrepancy transfer |D_N(x) - D_N(S)| <= (N - K)/N + 2 * 2^{-g}
    N_test = 64
    g_test = 6
    K_test = 48
    # Perturb S1 by eps = 2^{-(K_test + g_test)} = 2^{-54}
    x_pert = S1 + F(1, 1 << (K_test + g_test))
    orb_S = [frac_part(S1 * (1 << j)) for j in range(N_test)]
    orb_P = [frac_part(x_pert * (1 << j)) for j in range(N_test)]
    D_S = exact_discrepancy_sorted(orb_S)
    D_P = exact_discrepancy_sorted(orb_P)
    bound_disc = F(N_test - K_test, N_test) + F(2, 1 << g_test)
    assert abs(D_P - D_S) <= bound_disc

    print(
        "B1: finite rational horizon-converse witnesses certified on 12-node S_1 "
        f"(floor(P_real)=121, 120-bit match, post-horizon D1>{F(999,1000)}, D2={D_post_2}); "
        f"exact discrepancy transfer |D_P-D_S| <= {bound_disc} "
        f"(approx {(abs(D_P - D_S).numerator * 10000) // abs(D_P - D_S).denominator}/10000)"
    )


# ---------------------------------------------------------------------------
# B2: The Pre-Clearing Orbit Problem
# ---------------------------------------------------------------------------

def pi2_term(num, den):
    """Exact 2-adic principal part U / 2^a in [0, 1) of num / den."""
    q = F(num, den)
    a = val(q.denominator, 2)
    if a == 0:
        return F(0, 1)
    odd = q.denominator >> a
    u = (q.numerator * pow(odd, -1, 1 << a)) % (1 << a)
    return F(u, 1 << a)


def verify_b2_preclearing():
    # 1. Verify exact 12-node depth law a_n = 192*n + v_2(n) + 1, adelic split,
    # Euclidean-vs-adelic zero-carry identity, and additivity of pi_2 for n = 1..6.
    low, high = ln2_enclosure(260)
    assert high - low < F(1, 1 << 780)
    d_ln2 = binary_digits(low, 750)
    assert d_ln2 == binary_digits(high, 750)

    step_records = []
    for n in range(1, 7):
        S = ln2_nodes(TWELVE_NODES, n)
        a_n = val(S.denominator, 2)
        q_n = S.denominator >> a_n
        A_n = S.numerator
        assert igcd(A_n, 2 * q_n) == 1
        pred_a = 192 * n + val(n, 2) + 1
        assert a_n == pred_a

        # Adelic split S = I + U / 2^a + V / q
        mod2 = 1 << a_n
        U = (A_n * pow(q_n, -1, mod2)) % mod2
        V = (A_n * pow(mod2, -1, q_n)) % q_n
        I_int = (A_n - q_n * U - mod2 * V) // (mod2 * q_n)
        assert F(I_int, 1) + F(U, mod2) + F(V, q_n) == S

        # Exact Euclidean-vs-adelic zero-carry identity
        Q0, R0 = divmod(A_n, q_n)
        assert Q0 == mod2 * I_int + U + (mod2 * V) // q_n
        assert R0 == (mod2 * V) % q_n

        # Verify additivity of pi_2(S_n) directly term-by-term for n = 1, 2
        if n <= 2:
            pi2_sum = F(0, 1)
            for k, j, h, coeff in TWELVE_NODES:
                jp = j
                for r in range(1, h * n + 1):
                    sgn = 1 if (r & 1) else -1
                    pi2_sum = frac_part(pi2_sum + pi2_term(coeff * sgn * jp, r * (1 << (k * r))))
                    jp *= j
            assert pi2_sum == F(U, mod2)

        # Verify bit-for-bit equality of S_n and Q0 / 2^{a_n} across ALL a_n pre-clearing bits
        # (Theorem B2.1) and exact real approximation to ln 2 within 2^{-P_real} + 2^{-a_n}!
        P_obs = 120 * n
        assert a_n > P_obs
        P_real = flog(2, floor_frac(F(1, high - S)))
        assert P_real == flog(2, floor_frac(F(1, low - S))) and P_real >= P_obs + 1
        dS_pre = binary_digits(S, a_n)
        dQ_pre = binary_digits(F(Q0, mod2), a_n)
        assert dS_pre == dQ_pre
        assert F(Q0, mod2) < S < low
        assert high - F(Q0, mod2) < F(1, 1 << P_real) + F(1, 1 << a_n)
        step_records.append((n, a_n, P_real, a_n - P_real, q_n.bit_length()))

    # 2. Verify top-term 2-adic valuation congruence N(24*n) == 12 (mod 32) for 1 <= n <= 200
    # and full-interval unique maximum of 8*r + v_2(r) - v_2(N(r)) on [1, 24*n] for all 1 <= n <= 300
    # (using v_2(N(r)) >= 1 for all r and v_2(N(24*n)) = 2, i.e., 8*r + v_2(r) - 1 < 8*M + v_2(M) - 2).
    for n in range(1, 201):
        r = 24 * n
        # N(r) = -(-18 * 3^r + 174 - 360 * 5^r) mod 32
        nr_mod32 = (18 * pow(3, r, 32) - 174 + 360 * pow(5, r, 32)) % 32
        assert nr_mod32 == 12  # 204 mod 32 = 12 => v_2(N(24*n)) = 2 identically!
    for r in range(1, 256):
        assert (r & -r).bit_length() - 1 == val(r, 2)
    for n in range(1, 301):
        M = 24 * n
        top_score = 8 * M + ((M & -M).bit_length() - 1) - 2
        for r in range(1, M):
            assert 8 * r + ((r & -r).bit_length() - 1) - 1 < top_score

    # 2b. Verify exact all-n uniform overhang (fast-tail bound) and deep-band bound (Theorem B2.3)
    slow_count = 0
    fast_coeff_sum = F(0, 1)
    for k, j, h, coeff in TWELVE_NODES:
        abs_j = abs(j)
        # |x_i|^{h_i} vs 2^{-120}:
        pow_ratio = F(ipow(abs_j, h) * (1 << 120), 1 << (k * h))
        if pow_ratio == F(1, 1):
            slow_count += 1
            assert (h & 1) == 0
            # Signed leading remainder term (-1)^{h*n} * a_i * x_i^{h*n + 1} > 0
            assert coeff * j > 0
        else:
            assert pow_ratio < F(1, 1)
            # (|a_i| / h_i) * (|x_i| / (1 - |x_i|)) * (2^{120} * |x_i|^{h_i})
            term_bound = F(abs(coeff), h) * F(abs_j, (1 << k) - abs_j) * pow_ratio
            fast_coeff_sum += term_bound
    assert slow_count == 3
    assert fast_coeff_sum < F(183, 32 * 25) - F(1, 8)

    deep_tail_sum = F(0, 1)
    for k, j, h, coeff in TWELVE_NODES:
        if k == 8:
            abs_j = abs(j)
            x16 = ipow(F(abs_j, 1 << 8), 16)
            assert x16 < F(1, 1 << 80)
            deep_tail_sum += F(abs(coeff), 16) * x16 * F(1 << 8, (1 << 8) - abs_j)
    assert deep_tail_sum < F(1, 1 << 80)

    # 2c. Exact giant-index modular stress tests (Theorem B2.3):
    # n_win = (2^65 + 1)/3 => m = 1 beats endpoint by +1 (a_n = E + 1).
    # n_tie = (5*2^64 + 1)/3 => endpoint & m = 1 tie with normalized units == 3 (mod 4) each => a_n = E - 1.
    assert ((1 << 65) + 1) % 3 == 0
    n_win = ((1 << 65) + 1) // 3
    assert val(n_win, 2) == 0 and val(3 * n_win - 1, 2) == 65
    assert 3 * n_win - 2 < (1 << 128)  # no m >= 2 can reach E

    assert (5 * (1 << 64) + 1) % 3 == 0
    n_tie = (5 * (1 << 64) + 1) // 3
    assert val(n_tie, 2) == 0 and val(3 * n_tie - 1, 2) == 64
    assert 3 * n_tie - 2 < (1 << 127)  # no m >= 2 can even reach E - 1
    r0_tie = 24 * n_tie
    r1_tie = 24 * n_tie - 8
    for r_t in (r0_tie, r1_tie):
        assert r_t % 8 == 0
        nr_mod16 = (18 * pow(3, r_t, 16) - 174 + 360 * pow(5, r_t, 16)) % 16
        assert nr_mod16 == 12  # N(r)/4 == 3 (mod 4)
    odd_r0 = r0_tie >> val(r0_tie, 2)
    odd_r1 = r1_tie >> val(r1_tie, 2)
    assert odd_r0 % 4 == 1 and odd_r1 == 5 and odd_r1 % 4 == 1
    unit_r0 = (3 * pow(odd_r0, -1, 4)) % 4
    unit_r1 = (3 * pow(odd_r1, -1, 4)) % 4
    assert unit_r0 == 3 and unit_r1 == 3 and (unit_r0 + unit_r1) % 4 == 2

    # 3. Constructive verification of Theorem B2.2 (Pre-Clearing Adelic Masking Barrier)
    # on 12-node n = 1 (a = 193, P = 121, q = 1155) and n = 2 (a = 386, P = 240).
    masked_checks = 0
    for n, P in ((1, 121), (2, 240)):
        S = ln2_nodes(TWELVE_NODES, n)
        a = val(S.denominator, 2)
        q = S.denominator >> a
        A = S.numerator
        mod2 = 1 << a
        U = (A * pow(q, -1, mod2)) % mod2
        V = (A * pow(mod2, -1, q)) % q
        u_low = U & ((1 << (a - P)) - 1)
        assert u_low & 1 == 1
        alpha = frac_part(F(u_low, mod2) + F(V, q))
        K_alpha = floor_frac(alpha * (1 << P))

        # Four adversarial target prefixes of length P:
        # 0^P, 1^P, alternating (01)..., and true ln 2 prefix
        targets = [
            [0] * P,
            [1] * P,
            [i & 1 for i in range(P)],
            d_ln2[:P],
        ]
        for w in targets:
            W = 0
            for bit in w:
                W = (W << 1) | bit
            U_hi = (W - K_alpha) & ((1 << P) - 1)
            U_tilde = (U_hi << (a - P)) | u_low
            S_tilde = frac_part(F(U_tilde, mod2) + F(V, q))
            # Check identical reduced denominator 2^a * q!
            assert S_tilde.denominator == mod2 * q
            assert igcd(S_tilde.numerator, 2 * q) == 1
            # Check identical post-clearing odd orbit {2^a S_tilde} == {2^a S}!
            assert frac_part(S_tilde * mod2) == frac_part(S * mod2)
            # Check identical low (a - P) 2-adic digits: 2^a (S_tilde - S) in 2^{a-P} Z_2
            diff = S_tilde - S
            assert val(diff.denominator, 2) <= P
            # Check exact match with target prefix w!
            assert binary_digits(S_tilde, P) == w
            masked_checks += 1

    # 4. Verify Exact Real-vs-2-Adic Periodic Reversal Duality on n = 1 (q_1 = 1155, T = 60)
    S1 = ln2_nodes(TWELVE_NODES, 1)
    a1 = val(S1.denominator, 2)
    q1 = S1.denominator >> a1
    assert q1 == 1155
    T1 = mult_order(2, q1)
    assert T1 == 60
    V1 = (S1.numerator * pow(1 << a1, -1, q1)) % q1
    M_per = (V1 * ((1 << T1) - 1)) // q1
    assert F(V1, q1) == F(M_per, (1 << T1) - 1)
    # In Z_2: -V1/q1 = M_per / (1 - 2^T1) == M_per (mod 2^T1)
    neg_V1_mod = ((-V1) * pow(q1, -1, 1 << T1)) % (1 << T1)
    assert neg_V1_mod == M_per
    # Real binary digits of V1/q1 on [1..60] are the MSB-to-LSB bits of M_per
    real_bits_60 = binary_digits(F(V1, q1), T1)
    m_bits_msb = [(M_per >> (T1 - 1 - i)) & 1 for i in range(T1)]
    # 2-adic digits of -V1/q1 are LSB-to-MSB bits of M_per (exact reversal!)
    padic_bits_60 = [(neg_V1_mod >> i) & 1 for i in range(T1)]
    assert real_bits_60 == m_bits_msb
    assert padic_bits_60 == real_bits_60[::-1]

    # 5. Verify Positive Pre-Clearing Parity Exclusion (Theorem B2.4)
    for a_t, q_t, A_t, D_t in ((5, 3, 7, 3), (7, 5, 19, 7), (10, 11, 103, 15)):
        assert igcd(A_t, 2 * q_t) == 1 and (D_t & 1) == 1
        S_t = F(A_t, (1 << a_t) * q_t)
        for u in range(a_t):
            shifted = F(D_t * (1 << u), 1) * S_t
            assert shifted.denominator % (1 << (a_t - u)) == 0
            assert dist_to_int(shifted) >= F(1 << u, (1 << a_t) * q_t)

    # 6. Verify Phantom-Depth Cancellation on 12-node n = 1:
    # The deep k=8 terms (r = 16..24) have tiny real value < 2^{-80}, yet their
    # 2-adic part pi_2 and odd part pi_odd each sit in (1/10, 9/10) and cancel mod 1!
    T_deep = F(0, 1)
    for k, j, h, coeff in TWELVE_NODES:
        if k == 8:
            for r in range(16, 25):
                sgn = 1 if (r & 1) else -1
                T_deep += F(coeff * sgn * ipow(j, r), r * (1 << (8 * r)))
    assert abs(T_deep) < F(1, 1 << 80)
    a_dp = val(T_deep.denominator, 2)
    q_dp = T_deep.denominator >> a_dp
    assert a_dp == 193
    pi2_dp = F((T_deep.numerator * pow(q_dp, -1, 1 << a_dp)) % (1 << a_dp), 1 << a_dp)
    piodd_dp = F((T_deep.numerator * pow(1 << a_dp, -1, q_dp)) % q_dp, q_dp)
    assert F(1, 10) < pi2_dp < F(9, 10)
    assert F(1, 10) < piodd_dp < F(9, 10)
    assert dist_to_int(pi2_dp + piodd_dp) == abs(T_deep) < F(1, 1 << 80)

    # 7. Verify n = 4 carry-boundary edge case (P_real = 483, bit 480 flips via 4-bit carry)
    S4 = ln2_nodes(TWELVE_NODES, 4)
    dS4 = binary_digits(S4, 485)
    assert dS4[:479] == d_ln2[:479]
    assert dS4[479:484] == [0, 1, 1, 1, 1] and d_ln2[479:484] == [1, 0, 0, 0, 1]

    print(
        f"B2: 12-node exact depth law a_n=192n+v2(n)+1 verified for n=1..6 {step_records}; "
        f"full-interval [1,24n) unique-max verified for n=1..300; "
        f"all-n fast-tail/deep-band bounds and giant-index stress tests (E+1, E-1) certified; "
        f"{masked_checks} exact adelic masking witnesses verified; "
        f"60-bit real-vs-2-adic reversal duality verified at q_1={q1}; "
        f"n=1 deep-band cancellation certified (|T_deep|<2^-80, pi_2 and pi_odd in (1/10,9/10))"
    )


# ---------------------------------------------------------------------------
# B3: Simultaneous Multi-Representation Constraints & Scale Compatibility
# ---------------------------------------------------------------------------

def verify_b3_multirep():
    low, high = ln2_enclosure(120)
    assert high - low < F(1, 1 << 360)

    # 1. Compatible-scale comparison of FIVE ln 2 representations at P = 120:
    # Taylor(120), CC-01(120), 6-node(1), 12-node(1), atanh(1/3)(M=38)
    reps = [
        ("Taylor(120)", ln2_taylor(120)),
        ("CC-01(120)", ln2_cc01(120)),
        ("6-node(1)", ln2_nodes(SIX_NODES, 1)),
        ("12-node(1)", ln2_nodes(TWELVE_NODES, 1)),
        ("atanh(38)", ln2_atanh(38)),
    ]
    # Verify 3^76 > 2^120 so atanh(38) is at compatible precision >= 120 bits!
    assert ipow(3, 76) > (1 << 120)
    rep_summary = []
    for name, S in reps:
        assert S < low
        err_lo = low - S
        err_hi = high - S
        # Precision P = floor(-log_2(ln 2 - S))
        p_lo = flog(2, floor_frac(F(1, err_hi)))
        p_hi = flog(2, floor_frac(F(1, err_lo)))
        assert p_lo == p_hi and p_lo >= 120
        a_d = val(S.denominator, 2)
        q_d = S.denominator >> a_d
        full_bits = S.denominator.bit_length()
        # Every pure series approximant has full denominator bit length > precision P (non-irrationality-grade!)
        assert full_bits > p_lo
        rep_summary.append((name, p_lo, a_d, q_d.bit_length(), full_bits))
    # Specifically verify atanh(38) has ZERO 2-adic depth (100% post-clearing!)
    assert rep_summary[4][2] == 0

    # 2. Scale incompatibility witness: 12-node post-clearing starts at j = 193,
    # where {2^{193} S_1^{(12)}} has decoupled from {2^{193} ln 2} across the entire enclosure!
    S12 = reps[3][1]
    a12 = val(S12.denominator, 2)
    assert a12 == 193
    post_S12 = frac_part(S12 * (1 << a12))
    post_lo = frac_part(low * (1 << a12))
    encl_rad = (high - low) * (1 << a12)
    assert encl_rad < F(1, 1 << 160)
    circ_sep_lo = dist_to_int(post_S12 - post_lo) - encl_rad
    assert circ_sep_lo > F(123, 1000)  # Certified > 123/1000 across the entire enclosure!

    # 2b. Theorem B3.3 lcm-vs-product separating witness (x=5/8, S1=1/2, S2=3/4, D=4, eps=1/6):
    x_sep = F(5, 8)
    s1_sep, s2_sep = F(1, 2), F(3, 4)
    eps_sep = F(1, 6)
    D_sep = 4
    assert abs(x_sep - s1_sep) <= eps_sep and abs(x_sep - s2_sep) <= eps_sep
    lcm_sep_bd = min(
        F(1, ilcm(s1_sep.denominator, D_sep)) - eps_sep,
        F(1, ilcm(s2_sep.denominator, D_sep)) - eps_sep,
    )
    prod_sep_bd = min(
        F(1, s1_sep.denominator * D_sep) - eps_sep,
        F(1, s2_sep.denominator * D_sep) - eps_sep,
    )
    assert lcm_sep_bd == F(1, 12) > F(0, 1) and prod_sep_bd == F(-5, 48) < F(0, 1)

    # 3. Verify Theorem B3.2a (Same-Sign Interior-Visit & Transition Certifier):
    # Pair Taylor S^{(1)} = ln2_taylor(M1) and CC-01 S^{(2)} = ln2_cc01(j - k + 3) on 16 <= j <= 128.
    same_sign_hits = 0
    transition_hits = 0
    for j in range(16, 129):
        k = flog(2, j)
        M1 = j - k + 1
        S1 = ln2_taylor(M1)
        S2 = ln2_cc01(j - k + 3)
        assert S1 < S2 < low
        R1_lo = (low - S1) * (1 << j)
        R1_hi = (high - S1) * (1 << j)
        R2_lo = (low - S2) * (1 << j)
        R2_hi = (high - S2) * (1 << j)
        # Validate 0 < R2 < R1 < 1 across the ENTIRE enclosure!
        assert F(0, 1) < R2_lo <= R2_hi < R1_lo <= R1_hi < F(1, 1)
        chi = floor_frac(S2 * (1 << j)) - floor_frac(S1 * (1 << j))
        assert chi in (0, 1)
        # Certify single floor interval across the entire enclosure [low, high]:
        assert floor_frac(low * (1 << j)) == floor_frac(high * (1 << j))
        y_lo = frac_part(low * (1 << j))
        y_hi = frac_part(high * (1 << j))
        assert y_lo <= y_hi
        # Compare like endpoints (since y(x) - R_i(x) = 2^j S^{(i)} - M_j is constant on [low, high]):
        in_lo = R2_lo <= y_lo < R1_lo
        in_hi = R2_hi <= y_hi < R1_hi
        assert in_lo == in_hi == (chi == 1)
        if chi == 1:
            same_sign_hits += 1
            if R2_lo >= F(1, 4) and R1_hi <= F(3, 4):
                bits_lo = binary_digits(low * (1 << j), 2)
                bits_hi = binary_digits(high * (1 << j), 2)
                assert bits_lo == bits_hi and bits_lo in ([0, 1], [1, 0])
                transition_hits += 1

    # Calibrated pair where [R2, R1) lies inside [1/4, 3/4) across the full enclosure:
    cal_transitions = 0
    for j in range(16, 129):
        k = flog(2, j)
        S1 = ln2_taylor(j - k)
        S2 = ln2_cc01(j - k + 1)
        if not (S1 < S2 < low):
            continue
        R1_lo = (low - S1) * (1 << j)
        R1_hi = (high - S1) * (1 << j)
        R2_lo = (low - S2) * (1 << j)
        R2_hi = (high - S2) * (1 << j)
        if R2_lo >= F(1, 4) and R1_hi <= F(3, 4) and R2_hi < R1_lo:
            assert floor_frac(low * (1 << j)) == floor_frac(high * (1 << j))
            chi = floor_frac(S2 * (1 << j)) - floor_frac(S1 * (1 << j))
            y_lo = frac_part(low * (1 << j))
            y_hi = frac_part(high * (1 << j))
            assert (R2_lo <= y_lo < R1_lo) == (R2_hi <= y_hi < R1_hi) == (chi == 1)
            if chi == 1:
                bits_lo = binary_digits(low * (1 << j), 2)
                bits_hi = binary_digits(high * (1 << j), 2)
                assert bits_lo == bits_hi and bits_lo in ([0, 1], [1, 0])
                cal_transitions += 1
    assert same_sign_hits == 12 and cal_transitions == 2

    # 4. Verify Theorem B3.2b (Opposite-Sign Straddling Pair):
    # S_N^- = ln2_taylor(N) < ln 2 < S_N^+ = S_N^- + 1/((N+1) 2^N)
    straddle_interior = 0
    for j in range(16, 129):
        k = flog(2, j)
        N_cut = j - k + 2
        S_neg = ln2_taylor(N_cut)
        S_pos = S_neg + F(1, (N_cut + 1) * (1 << N_cut))
        assert S_neg < low and high < S_pos
        d_j = (S_pos - S_neg) * (1 << j)
        assert d_j < F(1, 2)
        psi = floor_frac(S_pos * (1 << j)) - floor_frac(S_neg * (1 << j))
        assert psi in (0, 1)
        R_neg_lo = (low - S_neg) * (1 << j)
        R_pos_lo = (S_pos - high) * (1 << j)
        assert R_neg_lo > F(0, 1) and R_pos_lo > F(0, 1)
        if psi == 0:
            straddle_interior += 1
            # Certify BOTH endpoints (hence the entire enclosure [low, high]) share the exact floor
            # and satisfy R_neg_lo <= {2^j x} < 1 - R_pos_lo!
            m_neg = floor_frac(S_neg * (1 << j))
            assert floor_frac(low * (1 << j)) == m_neg
            assert floor_frac(high * (1 << j)) == m_neg
            y_lo = frac_part(low * (1 << j))
            y_hi = frac_part(high * (1 << j))
            assert R_neg_lo <= y_lo <= y_hi < F(1, 1) - R_pos_lo
            assert dist_to_int(low * (1 << j)) >= min(R_neg_lo, R_pos_lo)
            assert dist_to_int(high * (1 << j)) >= min(R_neg_lo, R_pos_lo)
        else:
            for z_ep in (low, high):
                yz = frac_part(z_ep * (1 << j))
                rn_z = (z_ep - S_neg) * (1 << j)
                rp_z = (S_pos - z_ep) * (1 << j)
                assert yz < rn_z or yz >= F(1, 1) - rp_z
    assert straddle_interior == 98

    print(
        f"B3: 5 compatible ln 2 reps at P>=120 verified {rep_summary}; "
        f"12-node post-clearing decoupled across full enclosure by > "
        f"{(circ_sep_lo.numerator * 1000) // circ_sep_lo.denominator}/1000; "
        f"lcm-vs-product witness verified; "
        f"exact full-enclosure counts: same-sign hits={same_sign_hits}, "
        f"calibrated transitions={cal_transitions}, straddle interior certs={straddle_interior}"
    )


# ---------------------------------------------------------------------------
# B4: Breaking the Logarithm-Ray Cutoff Gap (1/16 -> 1 -> Super-Logarithmic)
# ---------------------------------------------------------------------------

def carmichael_lcm(S):
    """Exact Carmichael lambda(lcm(1..S))."""
    res = 1
    for p in range(2, S + 1):
        if is_prime(p):
            e = 1
            pe = p
            while pe * p <= S:
                e += 1
                pe *= p
            if p == 2:
                lam = 1 if e == 1 else (2 if e == 2 else (1 << (e - 2)))
            else:
                lam = (p - 1) * (pe // p)
            res = ilcm(res, lam)
    return res


def b4_block_constants_deg1(b, p, K, length, require_full_head_unit=False):
    """Exact degree-1 integer Z_w/omega evaluation and block constants (T, vT, A, B, D)."""
    S = K + length
    M = [m for m in range(K + 1, S + 1) if (m % p != 0) and (b == 2 or (m & 1) == 1)]
    if not M:
        return None
    D = ilcm_list(M)
    C = D // ipow(b, val(D, b))
    T = mult_order_smooth(b, C, S)
    vT = val(T, p)
    # Verify elementary bound v_p(T) <= floor(log_p(S - 1)) for S >= 2
    if S >= 2:
        assert vT <= flog(p, S - 1)
    A = 0
    B = 0
    c_fac = 1 if b == 2 else 2
    # Harmonic sum upper bound: sum_{m in M} 1/m
    harm = sum((F(1, m) for m in M), F(0, 1))
    for w in range(S, p * S):
        offsets = [flog(p, w // m) for m in M]
        U = max(offsets)
        if b == 2:
            z = sum(
                (D // m) * (-1 if (m & 1) else 1) * ipow(p, U - e)
                for m, e in zip(M, offsets)
            )
        else:
            z = sum(
                2 * (D // m) * (1 if (((m - 1) // 2) & 1) == 0 else -1) * ipow(p, U - e)
                for m, e in zip(M, offsets)
            )
        assert z != 0
        # Verify sharp degree-1 integer norm bound |z| <= c * D * harm * p^U!
        assert F(abs(z), 1) <= F(c_fac * D * ipow(p, U), 1) * harm
        if require_full_head_unit:
            # Direct p-adic unit assertion v_p(Z_w) = 0 and exact Theorem B4.2(1) residue!
            assert z % p != 0
            if b == 2:
                assert z % 3 in (D % 3, (-D) % 3)
            else:
                assert z % 5 in ((2 * D) % 5, (3 * D) % 5)
        v = val(z, p)
        if v - U > A:
            A = v - U
        if U > B:
            B = U
    return T, vT, A, B, D


def b4_discrepancy_bound(b, p, K, length, J, u):
    """Exact rational upper bound for D_N(F; b) at N = S * p^J via Theorem B4.1."""
    S = K + length
    T, vT, A, B, D = b4_block_constants_deg1(b, p, K, length)
    k0 = A + u + vT + 2
    assert k0 <= J
    N = S * ipow(p, J)
    g_left = val(D, b)
    g_right = J + 2
    V = (p - 1) * S * (J - k0 + 1)
    Cp = 5 if p == 3 else 8
    # Exact integer checks for Cp and ln(p) < 2:
    # (5 - 3)^2 = 4 > 3 => 3 + sqrt(3) < 5; (8 - 5)^2 = 9 > 5 => 5 + sqrt(5) < 8
    assert ipow(5 - 3, 2) > 3 and ipow(8 - 5, 2) > 5
    # e^2 > 1 + 2 + 2 + 4/3 + 2/3 + 4/15 = 109/15 > 5 => ln(3) < ln(5) < 2
    assert F(1, 1) + F(2, 1) + F(2, 1) + F(4, 3) + F(2, 3) + F(4, 15) > F(5, 1)
    term1 = F(S * ipow(p, k0) + (g_left + g_right) * V, N)
    term2 = F(8, ipow(b, g_right))
    term3 = F(1, ipow(p, u) + 1)
    half_exp = (J + B + 1) // 2
    term5 = F(
        3 * (1 + 2 * u) * Cp * S * T * ipow(p, half_exp) * (1 + 2 * (J + B)),
        N,
    )
    return term1 + term2 + term3 + term5


def verify_b4_ray_cutoff():
    # 1. Verify Exact Zero-Valuation Theorem v_p(Z_w) = 0 (direct unit check, hence A(0, S) = 0)
    # for ALL 1 <= S <= 40 in BOTH binary (b=2, p=3) and native ternary (b=3, p=5)!
    head_cells_checked = 0
    for b, p in ((2, 3), (3, 5)):
        for S in range(1, 41):
            T, vT, A, B, D = b4_block_constants_deg1(b, p, 0, S, require_full_head_unit=True)
            assert A == 0, f"A(0, {S}) != 0 for b={b}, p={p}"
            head_cells_checked += (p - 1) * S

    # 2. Verify sharp K >= 1 counterexamples where A(K, S) > 0:
    # Binary (1, 4]: A = 1; Ternary (1, 7]: A = 1.
    assert b4_block_constants_deg1(2, 3, 1, 3)[2] == 1
    assert b4_block_constants_deg1(3, 5, 1, 6)[2] == 1

    # 3. Verify degree-1 integer norm across all 106 Phase 41 consecutive blocks
    blocks_checked = 0
    for b, p in ((2, 3), (3, 5)):
        for K in range(12):
            for length in range(1, 6):
                res = b4_block_constants_deg1(b, p, K, length)
                if res is not None:
                    blocks_checked += 1
    assert blocks_checked == 106

    # 4. Verify Exact Complete-Period Kernel Vanishing algebraically:
    # For (b, p) in {(2,3), (3,5)}, verify b is primitive mod p^2, and for every
    # T with v = v_p(T) in {0, 1, 2} and f = v + 2, verify 1 + p^{f-1} lies in <b^T> mod p^f!
    kernel_checks = 0
    for b, p in ((2, 3), (3, 5)):
        assert mult_order(b, p * p) == p * (p - 1)
        for v in (0, 1, 2):
            f = v + 2
            P = ipow(p, f)
            for mult in (1, 2, 4, 7):
                if mult % p == 0:
                    continue
                T_test = mult * ipow(p, v)
                g = igcd(T_test, (p - 1) * ipow(p, f - 1))
                t = ((p - 1) * ipow(p, f - 1)) // g
                assert t % p == 0
                # Element (b^T)^(t/p) mod p^f must have order p, i.e., == 1 + c*p^{f-1} with p \nmid c
                gen_k = pow(b, T_test * (t // p), P)
                assert gen_k != 1 and pow(gen_k, p, P) == 1
                assert (gen_k - 1) % ipow(p, f - 1) == 0
                assert ((gen_k - 1) // ipow(p, f - 1)) % p != 0
                kernel_checks += 1

    # 5. Verify elementary bound T(S) | lambda(L_S) and sublinear decay of lambda(L_S) vs L_S
    for S in (50, 100, 200):
        L_S = ilcm_list(range(1, S + 1))
        lam_S = carmichael_lcm(S)
        # Check exact integer power comparison: lam_S^10 < L_S^3 (i.e. log lam / log L < 0.30!)
        assert ipow(lam_S, 10) < ipow(L_S, 3)
        # Check every prime r > S//2 does NOT divide lam_S (elementary 1/2 bound!)
        for r in range(S // 2 + 1, S + 1):
            if is_prime(r):
                assert lam_S % r != 0
        # Check T(S) divides lam_S for both binary and ternary full heads
        for b, p in ((2, 3), (3, 5)):
            M = [m for m in range(1, S + 1) if (m % p != 0) and (b == 2 or (m & 1) == 1)]
            D = ilcm_list(M)
            C = D // ipow(b, val(D, b))
            T = mult_order_smooth(b, C, S)
            assert lam_S % T == 0

    # 6. Certify slashed explicit all-N onsets for (12, 16] with D_N < 1/100 (vs Phase 41 J = 1024!):
    # Using 1/N <= 1/(16 * p^J), check BOTH parities J_0 and J_0 + 1 plus exact two-step
    # monotonicity conditions (J -> J + 2 strictly decreases every J-dependent term for all J >= J_0).
    onset_results = []
    for b, p, J0, u_fix, cap0, cap1, fl0, fl1 in (
        (2, 3, 33, 7, F(48, 10000), F(50, 10000), 4784, 4910),
        (3, 5, 21, 5, F(40, 10000), F(42, 10000), 3969, 4131),
    ):
        T_o, vT_o, A_o, B_o, D_o = b4_block_constants_deg1(b, p, 12, 4)
        k0_o = A_o + u_fix + vT_o + 2
        g_left_o = val(D_o, b)
        bd0 = b4_discrepancy_bound(b, p, 12, 4, J0, u_fix)
        bd1 = b4_discrepancy_bound(b, p, 12, 4, J0 + 1, u_fix)
        bd2 = b4_discrepancy_bound(b, p, 12, 4, J0 + 2, u_fix)
        bd3 = b4_discrepancy_bound(b, p, 12, 4, J0 + 3, u_fix)
        assert bd0 < cap0 < F(1, 100) and bd1 < cap1 < F(1, 100)
        assert (bd0.numerator * 1000000) // bd0.denominator == fl0
        assert (bd1.numerator * 1000000) // bd1.denominator == fl1
        # Exact algebraic two-step (J -> J + 2) monotonicity for ALL J >= J0:
        # Guard term ratio ((g_left + J + 4)*(J - k0 + 3)) / (p^2 * (g_left + J + 2)*(J - k0 + 1)) < 1,
        # and completion ratio (1 + 2*(J + B + 2)) / (p * (1 + 2*(J + B))) < 1 (both decrease with J).
        assert (g_left_o + J0 + 4) * (J0 - k0_o + 3) < p * p * (g_left_o + J0 + 2) * (J0 - k0_o + 1)
        assert 1 + 2 * (J0 + B_o + 2) < p * (1 + 2 * (J0 + B_o))
        assert bd2 < bd0 and bd3 < bd1
        onset_results.append((b, J0, fl0, fl1))

    print(
        f"B4: direct unit v_p(Z_w)=0 (A(0,S)=0) certified on {head_cells_checked} cells (1<=S<=40, b=2,3); "
        f"{blocks_checked} blocks degree-1 norm verified; {kernel_checks} order-p kernel-subgroup checks; "
        f"(12,16] all-N D_N<1/100 onsets slashed to J0=33 (bin: {onset_results[0][2]},{onset_results[0][3]} x 10^-6 "
        f"at J=33,34) and J0=21 (ter: {onset_results[1][2]},{onset_results[1][3]} x 10^-6 at J=21,22) "
        f"with two-step monotonicity vs Phase 41 J=1024"
    )


# ---------------------------------------------------------------------------
# B5: Self-Contained Laplace-Legendre Proof & Intrinsic Digit Laws for BC-24
# ---------------------------------------------------------------------------

def legendre_shifted(m):
    return [
        (1 if ((m - k) & 1) == 0 else -1) * icomb(m, k) * icomb(m + k, k)
        for k in range(m + 1)
    ]


def poly_divmod_monic_quad(P, q0, q1):
    """Exact integer division of P in Z[s] by monic s^2 + q1*s + q0."""
    rem = list(P)
    deg = len(rem) - 1
    quot = [0] * max(0, deg - 1)
    for i in range(deg, 1, -1):
        c = rem[i]
        quot[i - 2] = c
        rem[i] = 0
        rem[i - 1] -= c * q1
        rem[i - 2] -= c * q0
    if len(rem) < 2:
        rem.append(0)
    return quot, rem[:2]


def bc24_two_L_enclosure(terms):
    """Exact alternating rational enclosure [low, high] of 2*L(1, chi_{-3}) = 2*pi/(3*sqrt(3)).

    Uses 2*L(1, chi_{-3}) = 4 * sum_{k >= 0} (-1)^k / ((2k+1) * 3^{k+1}).
    For even `terms`, partial sum through k = terms - 1 is strictly below,
    and adding k = terms is strictly above.
    """
    assert (terms & 1) == 0 and terms >= 2
    s = F(0, 1)
    p3 = 3
    for k in range(terms):
        term = F(4, (2 * k + 1) * p3)
        s = s + term if (k & 1) == 0 else s - term
        p3 *= 3
    low = s
    high = s + F(4, (2 * terms + 1) * p3)
    assert low < high
    return low, high


def verify_b5_bc24():
    # 1. Exact rational enclosure of sqrt(3) and ln(2 + sqrt(3)) = 2*sqrt(3) * sum 1/((2k+1)*3^{k+1})
    s3_lo = F(17320508, 10000000)
    s3_hi = F(17320509, 10000000)
    assert s3_lo * s3_lo < F(3, 1) < s3_hi * s3_hi

    # Exact rational enclosure of sum_{k>=0} 1/((2k+1)*3^{k+1})
    sum_lo = F(0, 1)
    p3 = 3
    K_ln = 40
    for k in range(K_ln):
        sum_lo += F(1, (2 * k + 1) * p3)
        p3 *= 3
    # Tail bounded by (1 / ((2*K_ln+1) * p3)) * (3/2)
    sum_hi = sum_lo + F(3, 2 * (2 * K_ln + 1) * p3)
    ln_lo = F(2, 1) * s3_lo * sum_lo
    ln_hi = F(2, 1) * s3_hi * sum_hi

    # Certify mu_0 = 1 + (ln(2+sqrt(3)) + 1) / (ln(2+sqrt(3)) - 1) < 831/100
    assert ln_lo > F(1, 1)
    c0_hi = (ln_hi + F(1, 1)) * F(1, 1)
    c0_hi = F(c0_hi.numerator * (ln_lo - F(1, 1)).denominator, c0_hi.denominator * (ln_lo - F(1, 1)).numerator)
    mu0_hi = F(1, 1) + c0_hi
    assert c0_hi < F(731, 100) and mu0_hi < F(831, 100)

    # Certify transition coefficient 1 / ln(831/100) > 4722/10000:
    # Compute upper bound on ln(831/100) = 2*atanh(731/931)
    z = F(731, 931)
    z2 = z * z
    # Tail bound: sum_{k >= M} 2 * z^{2k+1}/(2k+1) < (2 * z^{2M+1}/(2M+1)) / (1 - z^2)
    ln831_hi = F(0, 1)
    zp = z
    M_t = 60
    for k in range(M_t):
        ln831_hi += F(2, 2 * k + 1) * zp
        zp = zp * z2
    one_sub_z2 = F(1, 1) - z2
    ln831_hi += F(2, 2 * M_t + 1) * zp * F(one_sub_z2.denominator, one_sub_z2.numerator)
    assert ln831_hi * F(4722, 10000) < F(1, 1)

    # Certify base-2 transition coefficient 1 / log_2(831/100) = ln(2) / ln(831/100) > 3273/10000
    ln2_lo, _ = ln2_enclosure(20)
    assert ln2_lo * F(10000, 3273) > ln831_hi

    # Certify short-prefix distinct L-word density 1 / 7.31 > 1367/10000
    assert F(100, 731) > F(1367, 10000)

    # Certify Hata 1993 derived constants (mu = 4.603, c = 3.603):
    # ln(4603/1000) = 2 * atanh(3603/5603) => 1 / ln(4.603) > 6549/10000 and 1 / 3.603 > 2775/10000
    zh = F(3603, 5603)
    zh2 = zh * zh
    ln4603_hi = F(0, 1)
    zhp = zh
    M_h = 40
    for k in range(M_h):
        ln4603_hi += F(2, 2 * k + 1) * zhp
        zhp = zhp * zh2
    one_sub_zh2 = F(1, 1) - zh2
    ln4603_hi += F(2, 2 * M_h + 1) * zhp * F(one_sub_zh2.denominator, one_sub_zh2.numerator)
    assert ln4603_hi * F(6549, 10000) < F(1, 1)
    assert F(1000, 3603) > F(2775, 10000)

    # Certify post-clearing window ratio 4*ln(2+sqrt(3)) / (2*ln(2+sqrt(3)) + 2) > 1136/1000
    assert F(4, 1) * ln_lo * F(1000, 1) > F(1136, 1) * (F(2, 1) * ln_hi + F(2, 1))

    # 2. Verify BC-24 symmetric shifted-Legendre linear forms for n = 0..16:
    # Exact oddness of A_n, evenness of Q_n, L_{2n-1}*B_n/2 integrality, sign (-1)^n,
    # Lyapunov/Holder growth |A_{n+1}| >= 5|A_n|, exact Laplace upper bound on |I_n|,
    # strict monotonic separation B_n/(2*A_n) < B_{n+1}/(2*A_{n+1}) < L(1, chi_{-3}),
    # and an explicit Theorem B3.3 product & lcm threshold replay on (S_15, S_16).
    twoL_lo, twoL_hi = bc24_two_L_enclosure(160)
    assert twoL_hi - twoL_lo < F(1, ipow(3, 155))
    # Rational bounds for (2 + sqrt(3))^2 = 7 + 4*sqrt(3) and (2 - sqrt(3))^2 = 7 - 4*sqrt(3)
    rho_plus_hi = F(7, 1) + F(4, 1) * s3_hi
    rho_minus_hi = F(7, 1) - F(4, 1) * s3_lo

    forms = []
    for n in range(17):
        P = legendre_shifted(2 * n)
        # Symmetry R_{2n}(s) = R_{2n}(1 - s) and mod-2 Lucas identity R_{2n}(s) == 1 (mod 2)
        assert P[0] == 1 and all((c & 1) == 0 for c in P[1:])
        quot, rem = poly_divmod_monic_quad(P, 1, -1)
        assert rem[1] == 0
        A = rem[0]
        # Exact parity theorem: A_n is odd, every coeff of Q_n is even!
        assert (A & 1) == 1
        assert all((c & 1) == 0 for c in quot)
        # Exact sign (-1)^n A_n > 0 and bounds 5^n <= |A_n| <= (2+sqrt(3))^{2n}
        sgn = 1 if (n & 1) == 0 else -1
        assert sgn * A > 0
        assert abs(A) >= ipow(5, n)
        assert F(abs(A), 1) <= ipow(rho_plus_hi, n)
        B = -sum((F(c, k + 1) for k, c in enumerate(quot)), F(0, 1))
        if n >= 1:
            L = ilcm_list(range(1, 2 * n))
            assert (B * F(L, 2)).denominator == 1  # L_{2n-1} * B_n / 2 in Z
            # S_n = B_n / (2 A_n) has 2-adic depth <= floor(log_2(2n - 1))!
            S_n = B * F(1, 2 * A)
            a_depth = val(S_n.denominator, 2)
            assert a_depth <= flog(2, 2 * n - 1)
        else:
            S_n = F(0, 1)
            a_depth = 0
        # Enclose I_n = A_n * (2*L) - B_n
        v1 = F(A, 1) * twoL_lo - B
        v2 = F(A, 1) * twoL_hi - B
        I_lo, I_hi = (v1, v2) if v1 <= v2 else (v2, v1)
        # Exact sign (-1)^n I_n > 0 and Laplace upper bound |I_n| <= (2*L) * (2-sqrt(3))^{2n}
        assert sgn * I_lo > 0 and sgn * I_hi > 0
        assert max(abs(I_lo), abs(I_hi)) <= twoL_hi * ipow(rho_minus_hi, n)
        forms.append((n, A, B, S_n, a_depth, I_lo, I_hi))

    # Verify strict monotonic separation, Lyapunov |A_{n+1}| >= 5|A_n|, and det != 0:
    L_lo = twoL_lo * F(1, 2)
    L_hi = twoL_hi * F(1, 2)
    for idx in range(len(forms) - 1):
        n, A0, B0, S0, _, _, _ = forms[idx]
        _, A1, B1, S1, _, _, _ = forms[idx + 1]
        assert abs(A1) >= 5 * abs(A0)
        assert A0 * B1 - A1 * B0 != 0
        assert S0 < S1 < L_lo
        # Monotonic separation check: L_lo - S0 > S1 - S0 > 0
        assert (L_lo - S0) > (S1 - S0) > F(0, 1)

    # Explicit Theorem B3.3 product & lcm threshold replay on the irrationality-grade pair (S_15, S_16):
    _, _, _, S15, _, _, _ = forms[15]
    _, _, _, S16, a16, _, _ = forms[16]
    Q15, Q16 = S15.denominator, S16.denominator
    eps15, eps16 = L_hi - S15, L_hi - S16
    assert S15 != S16
    for r_test in (forms[1][3], forms[2][3], F(3, 5), F(5, 8)):
        D_t = r_test.denominator
        # Verify BOTH product thresholds Q_i * D * eps_i < 1 (and hence lcm thresholds < 1):
        assert F(Q15 * D_t, 1) * eps15 < F(1, 1)
        assert F(Q16 * D_t, 1) * eps16 < F(1, 1)
        prod_bd = min(F(1, Q15 * D_t) - eps15, F(1, Q16 * D_t) - eps16)
        lcm_bd = min(F(1, ilcm(Q15, D_t)) - eps15, F(1, ilcm(Q16, D_t)) - eps16)
        assert F(0, 1) < prod_bd <= lcm_bd
        assert min(abs(L_lo - r_test), abs(L_hi - r_test)) >= lcm_bd

    # Verify irrationality-grade post-clearing window W_post > log_2(q_16) at n = 16!
    P16_lo = flog(2, floor_frac(F(1, L_hi - S16)))
    P16_hi = flog(2, floor_frac(F(1, L_lo - S16)))
    assert P16_lo == P16_hi
    q16_odd = S16.denominator >> a16
    W_post_16 = P16_lo - a16
    assert W_post_16 > q16_odd.bit_length()
    assert P16_lo > S16.denominator.bit_length()

    # 3. Finite sanity check of (5n, 2n) symmetric Rodrigues Lucas content for n = 1..4
    # (consistent with Hata 1993's sharper published mu(pi/sqrt(3)) <= 4.602)
    lucas_phis = []
    for n in range(1, 5):
        a, c = 5 * n, 2 * n
        deg = 2 * a - 2 * c
        coeffs = [0] * (deg + 1)
        for k in range(a + 1):
            m = a + k - 2 * c
            if m >= 0:
                coeffs[m] = icomb(a, k) * (-1 if (k & 1) else 1) * icomb(a + k, 2 * c)
        phi = 0
        for x in coeffs:
            phi = igcd(phi, abs(x))
        # Verify every prime in (4n, 5n] divides phi!
        for p in range(4 * n + 1, 5 * n + 1):
            if is_prime(p):
                assert phi % p == 0
        lucas_phis.append(phi)

    print(
        f"B5 (BC-24): self-contained Laplace-Legendre forms n=0..16 verified "
        f"(all A_n odd, Q_n even, L_{{2n-1}}*B_n/2 in Z, a_n<=floor(log2(2n-1)), |A_{{n+1}}|>=5|A_n|, "
        f"strict monotonic S_0<...<S_16<L; B3.3 product/lcm threshold replay on (S_15,S_16) passed; "
        f"at n=16 P_16={P16_lo} > full_den_bits={S16.denominator.bit_length()}, "
        f"W_post={W_post_16} > odd_den_bits={q16_odd.bit_length()}); "
        f"exact rational mu_0 < 831/100 and Hata derived constants certified; "
        f"(5n,2n) top-band Lucas content verified for n=1..4 (phis={lucas_phis})"
    )


if __name__ == "__main__":
    audit(Path(__file__).read_text(encoding="utf-8"))
    for bad in (
        "1 / 2",
        "0.5",
        "1j",
        "2 ** 3",
        "float(1)",
        "complex(1, 0)",
        "import math",
        "from math import gcd",
        "pow(2, 3)",
        "pow(2, -1)",
        "pow(2, 3, None)",
    ):
        try:
            audit(bad)
        except AssertionError:
            continue
        raise AssertionError(f"AST audit failed to reject: {bad}")
    print("AST zero-float audit: PASS (11/11 negative controls rejected)")
    verify_b1_horizon()
    verify_b2_preclearing()
    verify_b3_multirep()
    verify_b4_ray_cutoff()
    verify_b5_bc24()
    print("ALL PHASE 42 TRACK B (W1-B-IntrinsicTransfer-Gemini) EXACT CHECKS PASSED")
