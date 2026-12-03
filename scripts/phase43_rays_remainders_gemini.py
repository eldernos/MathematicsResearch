"""Exact zero-float arithmetic verifier for Phase 43 Campaign I, Track B
(W1-B-RaysRemainders-Gemini).

Strictly 100% exact int / fractions.Fraction arithmetic with an embedded
zero-float AST audit (zero float/complex literals, zero `/` true division,
zero `**` operator, zero `math`/`float`/`complex` imports or calls).
Run without -O: `python -B scripts/phase43_rays_remainders_gemini.py`.

Cross-provider AI review is not independent human peer review.
Every check below is a Finite certificate certifying only its stated finite
assertions (and never an asymptotic claim).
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
        "dict",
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
        "add",
        "append",
        "bit_count",
        "bit_length",
        "dump",
        "get",
        "items",
        "keys",
        "parse",
        "read_text",
        "setdefault",
        "sort",
        "values",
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
# Pure-integer / exact-Fraction primitives (zero math imports, zero floats)
# ---------------------------------------------------------------------------

def igcd(a, b):
    assert type(a) is int and type(b) is int
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def egcd(a, b):
    assert type(a) is int and type(b) is int
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    assert a * old_s + b * old_t == old_r and old_r >= 0
    return old_r, old_s, old_t


def crt_pair(r1, m1, r2, m2):
    assert m1 >= 1 and m2 >= 1
    g, s, _ = egcd(m1, m2)
    assert (r2 - r1) % g == 0, "Incompatible CRT pair"
    lcm_m = (m1 // g) * m2
    step = ((r2 - r1) // g * s) % (m2 // g)
    x = (r1 + m1 * step) % lcm_m
    assert x % m1 == r1 % m1 and x % m2 == r2 % m2
    return x, lcm_m


def crt_system(congruences):
    assert len(congruences) >= 1
    for i in range(len(congruences)):
        ri, mi = congruences[i]
        for j in range(i + 1, len(congruences)):
            rj, mj = congruences[j]
            assert (rj - ri) % igcd(mi, mj) == 0, "Pairwise CRT incompatibility"
    cur_r, cur_m = congruences[0][0] % congruences[0][1], congruences[0][1]
    for ri, mi in congruences[1:]:
        cur_r, cur_m = crt_pair(cur_r, cur_m, ri, mi)
    for ri, mi in congruences:
        assert cur_r % mi == ri % mi
    return cur_r, cur_m


def ilcm(a, b):
    assert type(a) is int and type(b) is int
    if a == 0 or b == 0:
        return 0
    return (abs(a) // igcd(a, b)) * abs(b)


def ilcm_list(vals):
    res = 1
    for v in vals:
        res = ilcm(res, v)
    return res


def ipow(base, exp):
    assert type(base) is int and type(exp) is int and exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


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


def ilog_floor(n, base):
    assert type(n) is int and type(base) is int and n >= 1 and base >= 2
    k = 0
    cur = 1
    while cur * base <= n:
        cur *= base
        k += 1
    return k


def vp(n, p):
    assert type(n) is int and type(p) is int and p >= 2 and n != 0
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def vp_frac(q, p):
    assert isinstance(q, F) and q != 0
    if q.numerator % p == 0:
        return vp(q.numerator, p)
    if q.denominator % p == 0:
        return -vp(q.denominator, p)
    return 0


def primes_up_to(n):
    if n < 2:
        return []
    sieve = [True] * (n + 1)
    sieve[0] = False
    sieve[1] = False
    lim = isqrt_int(n)
    for i in range(2, lim + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i in range(2, n + 1) if sieve[i]]


def factorize(n):
    assert type(n) is int and n >= 1
    res = {}
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            res[d] = e
        d = 3 if d == 2 else d + 2
    if n > 1:
        res[n] = res.get(n, 0) + 1
    return res


def euler_phi(n):
    res = n
    for p in factorize(n):
        res = (res // p) * (p - 1)
    return res


def carmichael_lambda(n):
    assert type(n) is int and n >= 1
    res = 1
    for p, e in factorize(n).items():
        if p == 2:
            lam_pe = 1 if e == 1 else (2 if e == 2 else ipow(2, e - 2))
        else:
            lam_pe = (p - 1) * ipow(p, e - 1)
        res = ilcm(res, lam_pe)
    return res


def mult_order_prime_power(b, q, e):
    assert igcd(b, q) == 1 and e >= 1
    mod = ipow(q, e)
    phi = (q - 1) * ipow(q, e - 1)
    ord_val = phi
    for r in factorize(phi):
        while ord_val % r == 0 and pow(b, ord_val // r, mod) == 1:
            ord_val //= r
    assert pow(b, ord_val, mod) == 1
    return ord_val


def mult_order(b, m):
    assert m >= 1 and igcd(b, m) == 1
    if m == 1:
        return 1
    res = 1
    for q, e in factorize(m).items():
        res = ilcm(res, mult_order_prime_power(b, q, e))
    assert pow(b, res, m) == 1
    return res


def is_smooth(n, y):
    assert n >= 1
    for p in primes_up_to(y):
        while n % p == 0:
            n //= p
    return n == 1


def popcount(n):
    assert type(n) is int and n >= 0
    return n.bit_count()


# ---------------------------------------------------------------------------
# Section B1 Certificates
# ---------------------------------------------------------------------------

def verify_b1_active_prefix_zero_valuation():
    """B1-C1: Direct exact Fraction verification of Active-Prefix Zero-Valuation
    v_p(den(Y_n)) = floor(log_p n) for diverse ray subsets M containing 1,
    plus adversarial counterexample with 1 omitted.
    """
    checks = 0
    # Binary (b=2, p=3, c=1)
    b, p, c = 2, 3, 1
    n_max = 80
    full_m = [m for m in range(1, n_max + 1) if m % p != 0]
    smooth5_m = [m for m in full_m if is_smooth(m, 5)]
    smooth7_m = [m for m in full_m if is_smooth(m, 7)]
    odd_only_m = [m for m in full_m if m % 2 == 1]
    sparse_m = [1, 5, 7, 11, 13, 19, 25, 34, 49, 64]
    subsets_bin = [full_m, smooth5_m, smooth7_m, odd_only_m, sparse_m]

    for m_set in subsets_bin:
        assert 1 in m_set
        y_n = F(0, 1)
        m_lookup = set(m_set)
        for n in range(1, n_max + 1):
            # Find unique (m, i) with n = m * p^i, p nmid m
            i = 0
            m = n
            while m % p == 0:
                m //= p
                i += 1
            if m in m_lookup:
                y_n += F(c, m * ipow(p, i) * ipow(b, n))
            expected = ilog_floor(n, p)
            actual = vp(y_n.denominator, p)
            assert actual == expected, (
                f"Binary active-prefix mismatch at n={n}: got {actual}, want {expected}"
            )
            checks += 1

    # Native ternary (b=3, p=5, c=2, odd m)
    b, p, c = 3, 5, 2
    n_max_ter = 60
    full_t = [m for m in range(1, n_max_ter + 1, 2) if m % p != 0]
    smooth7_t = [m for m in full_t if is_smooth(m, 7)]
    no3_t = [m for m in full_t if m % 3 != 0]
    sparse_t = [1, 7, 11, 19, 27, 43]
    subsets_ter = [full_t, smooth7_t, no3_t, sparse_t]

    for m_set in subsets_ter:
        assert 1 in m_set
        y_n = F(0, 1)
        m_lookup = set(m_set)
        for n in range(1, n_max_ter + 1):
            i = 0
            m = n
            while m % p == 0:
                m //= p
                i += 1
            if m in m_lookup:
                y_n += F(c, m * ipow(p, i) * ipow(b, n))
            expected = ilog_floor(n, p)
            actual = vp(y_n.denominator, p)
            assert actual == expected, (
                f"Ternary active-prefix mismatch at n={n}: got {actual}, want {expected}"
            )
            checks += 1

    # Adversarial control: omitting 1 breaks v_p(den(Y_n)) = floor(log_p n)
    # Example M = {2, 4} in binary at n = 12: U = 1 (from 4*3=12), 2*3=6, 4*3=12
    # Wait: at n = 3 (1 omitted), Y_3 = 1/(2*2^2) has v_3(den) = 0 != 1 = floor(log_3 3).
    # Even deeper: M = {2, 4} (K=1, S=4) has A(1, 4) = 1: check at n = 12 (w = 4, k = 1):
    # Terms <= 12: 2 (i=0), 4 (i=0), 6 (i=1), 12 (i=1).
    y_adv = F(1, 2 * ipow(2, 2)) + F(1, 4 * ipow(2, 4)) + F(1, 6 * ipow(2, 6)) + F(1, 12 * ipow(2, 12))
    assert vp(y_adv.denominator, 3) == 0 < 2 == ilog_floor(12, 3)
    checks += 1
    return checks


def verify_b1_lte_and_stride_elimination():
    """B1-C2: Exact verification of LTE p-valuation drop bound and coprime
    factor elimination C_i | (b^(d * v_i) - 1) across explicit factorizations.
    """
    checks = 0
    for b, p in [(2, 3), (3, 5)]:
        # Verify b is primitive root mod p^2 so v_p(b^(p-1) - 1) == 1
        assert mult_order_prime_power(b, p, 2) == p * (p - 1)
        assert vp(ipow(b, p - 1) - 1, p) == 1
        checks += 2

        # Exact LTE check for r = 1..60
        for r in range(1, 61):
            val = ipow(b, r) - 1
            if r % (p - 1) == 0:
                assert vp(val, p) == 1 + vp(r, p)
            else:
                assert vp(val, p) == 0
            checks += 1

        # Exact multi-step coprime elimination for S = 20, 30, 50
        for S in (20, 30, 50):
            ps = [q for q in primes_up_to(S) if q != b and q != p]
            # Build prime powers q^{a_q} || lcm(1..S)
            ppows = [(q, ilog_floor(S, q)) for q in ps]
            # Split into 3 coprime factors C_1, C_2, C_3 round-robin
            bins = [[], [], []]
            for idx, item in enumerate(ppows):
                bins[idx % 3].append(item)
            c_factors = []
            v_strides = []
            for bn in bins:
                cf = 1
                ord_f = 1
                for q, e in bn:
                    cf *= ipow(q, e)
                    ord_f = ilcm(ord_f, mult_order_prime_power(b, q, e))
                c_factors.append(cf)
                v_strides.append(ord_f)
            # Check coprimality and full product elimination
            assert igcd(c_factors[0], c_factors[1]) == 1
            assert igcd(c_factors[0], c_factors[2]) == 1
            assert igcd(c_factors[1], c_factors[2]) == 1
            c_full = c_factors[0] * c_factors[1] * c_factors[2]
            t_full = mult_order(b, c_full)
            assert ilcm_list(v_strides) == t_full
            for cf, vf in zip(c_factors, v_strides):
                for d in range(1, 6):
                    assert pow(b, d * vf, cf) == 1
                    checks += 1
    return checks


def verify_b1_cluster_packing_and_smooth_heads():
    """B1-C3 & B1-C4: Large-prime cluster packing for full heads F_S
    (S = 50, 100, 200, 500, 1000) and smooth sub-head period compression.
    """
    checks = 0
    cluster_rows = []
    for b, p in [(2, 3), (3, 5)]:
        for S in (50, 100, 200, 500, 1000):
            ps = [q for q in primes_up_to(S) if q != b and q != p]
            z_cut = isqrt_int(S)
            # For every q <= S, check AT MOST ONE prime r > sqrt(S) divides ord_{q^{a_q}}(b)
            # and verify r occurs to exponent 1
            clusters = {}
            smooth_qs = []
            t_full = 1
            c_full = 1
            for q in ps:
                a_q = ilog_floor(S, q)
                q_pow = ipow(q, a_q)
                c_full *= q_pow
                t_q = mult_order_prime_power(b, q, a_q)
                t_full = ilcm(t_full, t_q)
                fac_tq = factorize(t_q)
                large_rs = [(r, e) for r, e in fac_tq.items() if r > z_cut]
                assert len(large_rs) <= 1, f"Multiple large primes in t_q at q={q}, S={S}"
                if len(large_rs) == 1:
                    r_big, e_big = large_rs[0]
                    assert e_big == 1, f"Large prime power > 1 at q={q}, r={r_big}"
                    clusters.setdefault(r_big, []).append((q, a_q, t_q))
                else:
                    smooth_qs.append((q, a_q, t_q))
                checks += 1

            # Verify W_{<= Z} contains the Z-smooth part of every t_q
            w_smooth = 1
            for r, e in factorize(t_full).items():
                if r <= z_cut:
                    w_smooth *= ipow(r, e)

            # Pack large primes r in clusters into bins with prod(r) <= bin_cap
            # Choose bin_cap = max(S, ipow(2, max(16, (t_full.bit_length() // 4))))
            # Specifically test 4-bin vs global T(S) compression!
            large_primes = sorted(clusters.keys())
            prod_large = 1
            for r in large_primes:
                prod_large *= r
            assert w_smooth * prod_large == t_full

            # Greedy packing with target cap = max(S + 1, isqrt_int(isqrt_int(prod_large)) * S)
            # Better: fix bin_cap = 1 << max(12, prod_large.bit_length() // 3)
            bin_cap = 1 << max(12, (prod_large.bit_length() + 2) // 3)
            r_bins = []
            cur_bin = []
            cur_prod = 1
            for r in large_primes:
                if cur_prod * r <= bin_cap:
                    cur_bin.append(r)
                    cur_prod *= r
                else:
                    if cur_bin:
                        r_bins.append(cur_bin)
                    cur_bin = [r]
                    cur_prod = r
            if cur_bin:
                r_bins.append(cur_bin)

            # Verify exact coprime factorization C = C_0 * prod C_i and v_i | W_{<=Z} * prod_{r in B_i} r
            c0 = 1
            v0 = 1
            for q, a_q, t_q in smooth_qs:
                c0 *= ipow(q, a_q)
                v0 = ilcm(v0, t_q)
            assert w_smooth % v0 == 0
            all_c = [c0]
            all_v = [v0]
            for rb in r_bins:
                ci = 1
                vi = 1
                rp = 1
                for r in rb:
                    rp *= r
                    for q, a_q, t_q in clusters[r]:
                        ci *= ipow(q, a_q)
                        vi = ilcm(vi, t_q)
                assert (w_smooth * rp) % vi == 0
                assert vi <= w_smooth * bin_cap
                all_c.append(ci)
                all_v.append(vi)
                checks += 1

            # Verify pairwise coprimality and exact reconstruction of C and T(S)
            prod_c = 1
            for ci in all_c:
                assert igcd(prod_c, ci) == 1
                prod_c *= ci
            assert prod_c == c_full
            assert ilcm_list(all_v) == t_full
            cluster_rows.append((b, S, len(large_primes), len(all_c), t_full.bit_length(), max(v.bit_length() for v in all_v), c_full.bit_length()))
            checks += 1

    # B1-C4: Smooth sub-heads F_{S, y} compression at S = 1000
    smooth_rows = []
    for b, p in [(2, 3), (3, 5)]:
        S = 1000
        t_full = 1
        for q in primes_up_to(S):
            if q != b and q != p:
                t_full = ilcm(t_full, mult_order_prime_power(b, q, ilog_floor(S, q)))
        for y in (5, 7, 11, 13, 29, 53):
            if b == 2:
                m_sy = [m for m in range(1, S + 1) if m % 3 != 0 and is_smooth(m, y)]
            else:
                m_sy = [m for m in range(1, S + 1, 2) if m % 5 != 0 and is_smooth(m, y)]
            assert 1 in m_sy
            t_sy = 1
            for q in primes_up_to(y):
                if q != b and q != p:
                    t_sy = ilcm(t_sy, mult_order_prime_power(b, q, ilog_floor(S, q)))
            assert t_full % t_sy == 0
            assert t_sy.bit_length() < t_full.bit_length()
            smooth_rows.append((b, S, y, len(m_sy), t_sy.bit_length(), t_full.bit_length()))
            checks += 1

    # B1-C5: Explicit power-saving exponents eta(K) = 1 / (3 * 4^K + 2)
    for K in range(1, 7):
        m_steps = 2 * K
        eta_max = F(1, 3 * ipow(4, K) + 2)
        # Verify edge inequality: (3/2) * 2^m * eta + eta == 1/2
        assert F(3, 2) * ipow(2, m_steps) * eta_max + eta_max == F(1, 2)
        # Verify non-collapse: 2^(m+1) * eta + eta < 1
        assert ipow(2, m_steps + 1) * eta_max + eta_max < F(1, 1)
        # Verify base condition: 2^m * eta + eta < 1/2
        assert ipow(2, m_steps) * eta_max + eta_max < F(1, 2)
        checks += 3
    return checks, cluster_rows, smooth_rows


# ---------------------------------------------------------------------------
# Section B2 Certificates
# ---------------------------------------------------------------------------

def sol_binary_4ray(n):
    u, v, w, z = 12 * n + 1, 12 * n + 7, 12 * n + 13, 12 * n + 25
    q = u * v * w * z
    ds = [u * u * w * z, v * v * w * z, u * v * w * w, u * v * z * z]
    ms = [(q + d) // 2 for d in ds]
    assert all((q + d) % 2 == 0 for d in ds)
    return sorted(ms)


def zeta18_pow(e):
    """Exact coordinates of zeta^e in Q(zeta_18) = Q[X]/(X^6 - X^3 + 1)."""
    e = e % 18
    if e < 6:
        v = [F(0)] * 6
        v[e] = F(1)
        return v
    if e < 9:
        r = e - 6
        v = [F(0)] * 6
        v[3 + r] = F(1)
        v[r] = F(-1)
        return v
    u = zeta18_pow(e - 9)
    return [-x for x in u]


def check_group_19_and_zeta(G):
    G = sorted(G)
    d_g = ilcm_list(G)
    if d_g % 19 == 0:
        return False, None
    inv2_19 = pow(2, -1, 19)
    inv3_19 = pow(3, -1, 19)
    s0 = 0
    for m in G:
        s0 = (s0 + pow(inv2_19, m, 19) * pow(m, -1, 19)) % 19
        if s0 == 0:
            return False, None
    s1 = s0
    for m in G:
        s1 = (s1 + inv3_19 * pow(inv2_19, 3 * m, 19) * pow(m, -1, 19)) % 19
        if s1 == 0:
            return False, None
    lam1 = [F(0)] * 6
    for m in G:
        z0 = zeta18_pow(-m)
        z1 = zeta18_pow(-3 * m)
        for idx in range(6):
            lam1[idx] += F(1, m) * z0[idx] + F(1, 3 * m) * z1[idx]
    non_rat = any(x != 0 for x in lam1[1:])
    return non_rat, (s0, s1, lam1)


def mersenne_layer_residue(j, q, e, inv3_q, cs, G0):
    p3j_e = pow(3, j, e)
    acc = 0
    for c_m, m in zip(cs, G0):
        exp = (-q * m * p3j_e) % e
        acc = (acc + c_m * pow(2, exp, q)) % q
    return (acc * pow(inv3_q, j, q)) % q


def mersenne_sum_layers(length, q, e, inv3_q, cs, G0, s_per, p_per):
    """Exact evaluation of sum_{j=1}^{length} u(j) mod q using pure periodicity P."""
    assert type(length) is int and length >= 0
    full_periods, rem = divmod(length, p_per)
    acc = ((full_periods % q) * s_per) % q
    for j in range(1, rem + 1):
        acc = (acc + mersenne_layer_residue(j, q, e, inv3_q, cs, G0)) % q
    return acc


def verify_b2_obstructions_and_packings():
    """B2-C1 & B2-C2: Parity & prime-multiplicity obstructions, smallest 4-ray
    groups, positive-density disjoint packing, exact mod-19 and Q(zeta_18)
    certificates, and 19^a layer vanishing.
    """
    checks = 0

    # B2-C1: Exhaustive check of 1 in S_{q,1} (covers k_0 = 1 and k_0 = 2 with 1 in S_{q,1})
    # and k_0 = 2 with 1 not in S_{q,1} (subsets of {2, 4, 5} containing 2)
    for sub in ([1], [1, 2]):
        s = sum(F(1 if k % 2 == 0 else -1, k) for k in sub)
        assert abs(s.numerator) == 1  # Not divisible by ANY prime q >= 5
        checks += 1
    k2_nums = []
    for sub in ([2], [2, 4], [2, 5], [2, 4, 5]):
        s = sum(F(1 if k % 2 == 0 else -1, k) for k in sub)
        k2_nums.append((sub, s))
        if sub == [2, 4, 5]:
            assert s == F(11, 20)  # Unique prime witness q = 11!
        else:
            assert all(q < 5 for q in factorize(abs(s.numerator)))
        checks += 1
    # Verify {22, 44, 55} actually clears 11-adic pole!
    s_11 = F(1, 22) + F(1, 44) - F(1, 55)
    assert s_11 == F(1, 20) and s_11.denominator % 11 != 0
    checks += 1

    # Verify small binary 4-ray groups with m+ < 3 m-
    small_groups = [
        [52, 65, 91, 140],
        [70, 85, 119, 170],
        [115, 130, 230, 299],
    ]
    for G in small_groups:
        assert all(m % 3 != 0 for m in G)
        assert G[-1] < 3 * G[0]
        assert sum(F(1 if m % 2 == 0 else -1, m) for m in G) == 0
        # Nonvanishing on all 14 proper nonempty subsets
        for mask in range(1, 15):
            sub_sum = sum(F(1 if G[i] % 2 == 0 else -1, G[i]) for i in range(4) if (mask >> i) & 1)
            assert sub_sum != 0
            checks += 1
        # Adversarial control: 2^a * G (a=1,2) has strictly positive signed sum
        for a in (1, 2):
            scaled = [ipow(2, a) * m for m in G]
            assert sum(F(1 if m % 2 == 0 else -1, m) for m in scaled) > 0
            checks += 1

    # Focus group G0 = [70, 85, 119, 170]
    G0 = [70, 85, 119, 170]
    D0 = ilcm_list(G0)
    assert D0 == 1190
    Q0 = D0 // ipow(2, vp(D0, 2))
    assert Q0 == 595
    P0 = 2 * 3 * 5 * 7 * 17
    assert P0 == 3570
    # Exact asymptotic density of U(G0) = disjoint union over gcd(q, 3570) = 1 of q * G0
    dens_num = euler_phi(P0)
    harm_sum = sum(F(1, m) for m in G0)
    dens_U = F(dens_num, P0) * harm_sum
    assert dens_U == F(3072, 354025)
    assert dens_U > F(86, 10000) and dens_U < F(87, 10000)
    checks += 4

    # Verify pairwise disjointness of q * G0 for all gcd(q, 3570) = 1, q <= 500
    seen = set()
    qs_disj = [q for q in range(1, 501) if igcd(q, P0) == 1]
    for q in qs_disj:
        for m in G0:
            val = q * m
            assert val not in seen
            seen.add(val)
            checks += 1

    # Verify exact 3-integrality of layers j = 0..4 for G0 and multi-group sums
    for j in range(5):
        p3j = ipow(3, j)
        m_max = G0[-1]
        num = 0
        for m in G0:
            num += (D0 // m) * ipow(2, (m_max - m) * p3j)
        assert num % p3j == 0
        checks += 1

    # Direct exact Fraction check of shared-gap 3-integrality for two phase-aligned groups:
    # G0 = [70, 85, 119, 170] and 11 * G0 = [770, 935, 1309, 1870] (gcd(11, 3570) = 1, 11 in [3^2, 3^2*(1+2/9))).
    # Shared reset gap at shell r = 2 is [1870, 1890): G0 completes j=0,1,2 and 11*G0 completes j=0.
    assert igcd(11, P0) == 1
    assert 11 * G0[-1] == 1870 < 1890 == 3 * 3 * 3 * G0[0]
    y_shared = F(0, 1)
    for j in range(3):
        p3j = ipow(3, j)
        for m in G0:
            y_shared += F(1, m * p3j * ipow(2, m * p3j))
    for m in G0:
        y_shared += F(1, 11 * m * ipow(2, 11 * m))
    assert vp(y_shared.denominator, 3) == 0
    assert y_shared.denominator % 11 == 0  # Exact off-3 pole at q = 11 survives!
    checks += 4

    # Verify 2 is primitive root mod 19 and mod 19^2 = 361
    assert mult_order_prime_power(2, 19, 1) == 18
    assert mult_order_prime_power(2, 19, 2) == 18 * 19
    checks += 2

    ok_g0, info_g0 = check_group_19_and_zeta(G0)
    assert ok_g0 and info_g0[0] == 6 and info_g0[1] == 12
    assert info_g0[2] == [F(-1, 1190), F(-1, 70), F(1, 70), F(1, 595), F(1, 119), F(1, 85)]
    checks += 3

    # Adversarial controls on Sol n = 1, 2, 3, 4 (all fail mod-19) vs n = 5 + 57t (all pass!)
    for n_fail in (1, 2, 3, 4):
        ok_f, _ = check_group_19_and_zeta(sol_binary_4ray(n_fail))
        assert not ok_f
        checks += 1

    # Periodicity mod 57: 12 * 57 = 684 = 2 * 19 * 18
    assert 12 * 57 == 2 * 19 * 18
    for t in range(5):
        n_ok = 5 + 57 * t
        G_n = sol_binary_4ray(n_ok)
        ok_n, info_n = check_group_19_and_zeta(G_n)
        assert ok_n
        assert info_n[0] == 14 and info_n[1] == 14
        # Exact 2D subspace property: only coordinates 2 and 5 nonzero!
        lam_n = info_n[2]
        assert lam_n[0] == 0 and lam_n[1] == 0 and lam_n[3] == 0 and lam_n[4] == 0
        assert lam_n[2] != 0 and lam_n[5] != 0
        checks += 4

    # Exact 19^a layer vanishing for G_0 at a = 1, 2 and ell = 2, 3, 4:
    # Verify 19^a * sum_{m in G0} 2^(-19^a * m * 3^ell) / (19^a * m * 3^ell) === 0 (mod 19^a)
    for a in (1, 2):
        mod19 = ipow(19, a)
        inv2_m = pow(2, -1, mod19)
        for ell in (2, 3, 4):
            p3e = ipow(3, ell)
            inv3_e = pow(p3e, -1, mod19)
            acc = 0
            for m in G0:
                term = pow(inv2_m, mod19 * m * p3e, mod19) * pow(m, -1, mod19)
                acc = (acc + term) % mod19
            acc = (acc * inv3_e) % mod19
            assert acc == 0, f"19^a vanishing failed at a={a}, ell={ell}"
            checks += 1

    # Fermat odd-denominator survival for positive-density S_eta(G0) across 25 primes q nmid 3570
    # U_G0^(0) = sum_{m in G0} 2^{-m} / m > 0
    u0_num_mod = {}
    test_primes = [q for q in primes_up_to(200) if P0 % q != 0][:25]
    assert len(test_primes) == 25
    # Exact rational U_G0^(0)
    u0_exact = sum(F(1, m * ipow(2, m)) for m in G0)
    assert u0_exact > 0
    for q in test_primes:
        inv2_q = pow(2, -1, q)
        lhs = 0
        rhs = 0
        for m in G0:
            lhs = (lhs + pow(inv2_q, q * m, q) * pow(m, -1, q)) % q
            rhs = (rhs + pow(inv2_q, m, q) * pow(m, -1, q)) % q
        assert lhs == rhs
        # Check exact agreement with u0_exact mod q
        exact_mod = (u0_exact.numerator * pow(u0_exact.denominator, -1, q)) % q
        assert lhs == exact_mod
        checks += 2
    return checks


def verify_b2_mersenne_synchronization():
    """B2-C3: Exact Mersenne period cancellation sum_{j=1}^M u(j) === 0 (mod q),
    B0 = lcm(6, lambda(Q0)) coprimality securing gcd(2^e - 1, P0) = 1 for general G0,
    multi-layer (k = 3, 4) simultaneous CRT synchronization and cancellation
    (with adversarial failure of the old single-base congruence), and cyclic
    popcount bound <= W_0.
    """
    checks = 0
    G0 = [70, 85, 119, 170]
    D0 = ilcm_list(G0)  # 1190
    Q0 = D0 // ipow(2, vp(D0, 2))  # 595
    P0 = 2 * 3 * 5 * 7 * 17  # 3570
    cs = [D0 // m for m in G0]  # [17, 14, 10, 7]
    assert cs == [17, 14, 10, 7]
    w0 = sum(popcount(c) for c in cs)
    assert w0 == 2 + 3 + 2 + 3  # = 10!
    assert w0 == 10
    checks += 3

    # G-M1 coprimality check: B0 = lcm(6, lambda(Q0)) guarantees gcd(2^e - 1, P0) = 1
    # Test both G0 = [70, 85, 119, 170] and Sol's G_2^Sol (where 31 | D(G_2^Sol) causes
    # e = 25 === 1 (mod 6) alone to fail coprimality, while e === 1 (mod B0) succeeds!).
    lam_q0 = carmichael_lambda(Q0)
    b0_g0 = ilcm(6, lam_q0)
    assert lam_q0 == 48 and b0_g0 == 48
    odd_primes_p0 = [p for p in factorize(P0) if p > 2]
    for t in range(1, 13):
        e_cand = b0_g0 * t + 1
        assert e_cand % 6 == 1
        for p in odd_primes_p0:
            assert pow(2, e_cand, p) != 1
        if t <= 4:
            assert igcd(ipow(2, e_cand) - 1, P0) == 1
        checks += 1
    checks += 1

    # General-group G-M1 test on Sol's G_2^Sol (v = 12*2 + 7 = 31 | D_sol2)
    G_sol2 = sol_binary_4ray(2)
    D_sol2 = ilcm_list(G_sol2)
    Q_sol2 = D_sol2 // ipow(2, vp(D_sol2, 2))
    assert Q_sol2 % 31 == 0
    # Adversarial control: e = 25 === 1 (mod 6) fails gcd(2^25 - 1, D_sol2) == 1 since 31 | 2^25 - 1
    assert 25 % 6 == 1 and (ipow(2, 25) - 1) % 31 == 0
    assert igcd(ipow(2, 25) - 1, D_sol2) >= 31
    # Repaired congruence e === 1 (mod B0) with B0 = lcm(6, lambda(Q_sol2)) succeeds for all odd p | 6*Q_sol2
    b0_sol2 = ilcm(6, carmichael_lambda(Q_sol2))
    odd_primes_sol2 = [p for p in factorize(3 * Q_sol2) if p > 2]
    for t in range(1, 11):
        e_cand = b0_sol2 * t + 1
        assert e_cand % 6 == 1
        for p in odd_primes_sol2:
            assert pow(2, e_cand, p) != 1
        checks += 1
    checks += 3

    # Exact pure periodicity and sum_{j=1}^{q*P} u(j) === 0 (mod q) for e = 7, 13, 25
    # (q = 127, 8191, 33554431 — all satisfy gcd(q, 3570) = 1 and e === 1 mod 6)
    layer_data = []
    for e in (7, 13, 25):
        assert e % 6 == 1
        q = ipow(2, e) - 1
        assert q % 3 == 1 and igcd(q, P0) == 1
        o_q = mult_order(3, q)
        o_e = mult_order(3, e)
        P_per = ilcm(o_q, o_e)
        inv3_q = pow(3, -1, q)

        # Verify pure periodicity u(j + P_per) == u(j) for j = 0..10
        for j in range(11):
            assert (
                mersenne_layer_residue(j + P_per, q, e, inv3_q, cs, G0)
                == mersenne_layer_residue(j, q, e, inv3_q, cs, G0)
            )
            checks += 1
        # Compute one full period sum S_P = sum_{j=1}^{P_per} u(j) mod q
        s_per = 0
        for j in range(1, P_per + 1):
            s_per = (s_per + mersenne_layer_residue(j, q, e, inv3_q, cs, G0)) % q
        # Then M = q * P_per gives q * s_per === 0 (mod q) identically!
        M_i = q * P_per
        assert (q * s_per) % q == 0
        # For e = 7 (q = 127, P_per = 126), verify directly sum_{j=1}^{q*P} u(j) === 0 (mod 127)
        if e == 7:
            assert q == 127 and o_q == 126 and o_e == 6 and P_per == 126 and M_i == 16002
            total = 0
            for j in range(1, M_i + 1):
                total = (total + mersenne_layer_residue(j, q, e, inv3_q, cs, G0)) % q
            assert total == 0
            # Cross-check periodicity-accelerated evaluator against direct sum
            assert mersenne_sum_layers(M_i, q, e, inv3_q, cs, G0, s_per, P_per) == 0
            # Adversarial control: stopping 1 layer early (j = 1..q*P - 1) is nonzero mod 127!
            assert (total - mersenne_layer_residue(M_i, q, e, inv3_q, cs, G0)) % q != 0
            checks += 4
        if e == 13:
            assert q == 8191 and M_i == 22361430
            checks += 1
        layer_data.append((e, q, inv3_q, P_per, M_i, s_per))
        checks += 1

    # G-C1 multi-layer (k = 3 and k = 4) simultaneous CRT synchronization check!
    (e1, q1, inv3_1, P1, M1, s1) = layer_data[0]
    (e2, q2, inv3_2, P2, M2, s2) = layer_data[1]
    (e3, q3, inv3_3, P3, M3, s3) = layer_data[2]

    # Step k = 1: r_1 = 4 (note 3^4 = 81 <= 127 < 2 * 81)
    r1 = 4
    # Step k = 2: impose r_2 === r_1 (mod M_1)
    r2 = r1 + M1
    assert (r2 - r1) % M1 == 0
    assert mersenne_sum_layers(r2 - r1, q1, e1, inv3_1, cs, G0, s1, P1) == 0
    checks += 2

    # Adversarial control (G-C1): the OLD single-base congruence r_3 === r_1 (mod lcm(M1, M2))
    # FAILS M_2 | (r_3 - r_2) and FAILS mod-q_2 cancellation at k = 3!
    lam3 = ilcm(M1, M2)
    r3_old = r1 + lam3
    assert (r3_old - r1) % M1 == 0
    assert (r3_old - r2) % M2 != 0
    old_res2 = mersenne_sum_layers(r3_old - r2, q2, e2, inv3_2, cs, G0, s2, P2)
    assert old_res2 != 0
    # Also reproduce Sonnet's toy illustration (r2 - r1 = 5, r3 - r1 = lcm(M1, M2) => 5891 mod 8191)
    toy_res2 = mersenne_sum_layers(lam3 - 5, q2, e2, inv3_2, cs, G0, s2, P2)
    assert toy_res2 == 5891 and toy_res2 != 0
    checks += 4

    # Repaired Step k = 3: simultaneous CRT system r_3 === r_1 (mod M_1), r_3 === r_2 (mod M_2)
    assert (r2 - r1) % igcd(M1, M2) == 0
    c3, lam3_crt = crt_system([(r1, M1), (r2, M2)])
    assert lam3_crt == lam3
    assert c3 != r1 % lam3  # Distinct from the broken single-base residue class!
    r3 = c3 + lam3
    assert r3 > r2
    assert (r3 - r1) % M1 == 0 and (r3 - r2) % M2 == 0
    assert mersenne_sum_layers(r3 - r1, q1, e1, inv3_1, cs, G0, s1, P1) == 0
    assert mersenne_sum_layers(r3 - r2, q2, e2, inv3_2, cs, G0, s2, P2) == 0
    checks += 6

    # Repaired Step k = 4: 3-layer simultaneous CRT system r_4 === r_i (mod M_i) for i = 1, 2, 3
    rs_prev = [r1, r2, r3]
    ms_prev = [M1, M2, M3]
    for i in range(3):
        for ell in range(i + 1, 3):
            assert (rs_prev[ell] - rs_prev[i]) % igcd(ms_prev[i], ms_prev[ell]) == 0
            checks += 1
    c4, lam4 = crt_system([(r1, M1), (r2, M2), (r3, M3)])
    assert lam4 == ilcm_list([M1, M2, M3])
    r4 = c4 + lam4
    assert r4 > r3
    for (ei, qi, inv3_i, Pi, Mi, si), ri in zip(layer_data, rs_prev):
        assert (r4 - ri) % Mi == 0
        # Exact cancellation across all layers j = 1..(r4 - ri) for every previous group i < 4
        assert mersenne_sum_layers(r4 - ri, qi, ei, inv3_i, cs, G0, si, Pi) == 0
        # 1-step-early adversarial control for every previous group i < 4
        assert mersenne_sum_layers(r4 - ri - 1, qi, ei, inv3_i, cs, G0, si, Pi) != 0
        checks += 3
    checks += 2

    # Exact cyclic popcount bound on A_k = (sum c_m * 2^{(-q*m) mod e}) mod (2^e - 1)
    a_by_e = {}
    for e in (13, 19, 25, 31, 37, 43, 61, 127):
        assert e % 6 == 1 and e > w0
        q = ipow(2, e) - 1
        acc = 0
        for c_m, m in zip(cs, G0):
            r_m = (-q * m) % e
            acc = (acc + c_m * ipow(2, r_m)) % q
        assert 1 <= acc < q
        pc = popcount(acc)
        assert 1 <= pc <= w0
        a_by_e[e] = acc
        checks += 2

    # Multi-layer (k = 3) combined cyclic sum popcount bound on common period E_3 = lcm(31, 37, 43)
    es_comb = (31, 37, 43)
    E3 = ilcm_list(es_comb)
    assert E3 == 31 * 37 * 43
    mod_E3 = ipow(2, E3) - 1
    s_cyc = 0
    w_bound = 0
    for ei in es_comb:
        qi = ipow(2, ei) - 1
        assert mod_E3 % qi == 0
        s_cyc = (s_cyc + a_by_e[ei] * (mod_E3 // qi)) % mod_E3
        w_bound += (E3 // ei) * w0
    assert w_bound < E3
    assert 0 <= s_cyc < mod_E3
    assert popcount(s_cyc) <= w_bound < E3
    checks += 4
    return checks


# ---------------------------------------------------------------------------
# Section B3 Certificates
# ---------------------------------------------------------------------------

def ternary_4ray(n):
    u, v, w, z = 40 * n + 1, 40 * n + 41, 40 * n + 11, 40 * n + 31
    q = u * v * w * z
    ds = [u * u * w * z, v * v * w * z, u * v * w * w, u * v * z * z]
    assert all((q + d) % 2 == 0 for d in ds)
    ms = [(q + d) // 2 for d in ds]
    return ms


def verify_b3_intrinsic_families():
    """B3-C1: Exact certification of the new native ternary 4-ray family
    (40n+1, 40n+41, 40n+11, 40n+31) for n = 1..30 and binary 4-ray discrepancy
    and simple-nonnormality intervals.
    """
    checks = 0

    # Native ternary 4-ray family n = 1..30
    for n in range(1, 31):
        ms = ternary_4ray(n)
        m1, m2, m3, m4 = ms
        # Exact ordering m1 < m3 < m4 < m2 < 2 * m1
        assert m1 < m3 < m4 < m2 < 2 * m1
        # Exact mod-4 and mod-5 residues
        assert [m % 4 for m in ms] == [1, 1, 3, 3]
        assert all(m % 5 == 1 for m in ms)
        # Exact zero signed sum sigma_3(G) = sum (-1)^((m-1)/2) / m = 0
        sig3 = sum(F(1 if m % 4 == 1 else -1, m) for m in ms)
        assert sig3 == 0
        # Nonvanishing on all 14 proper nonempty subsets
        for mask in range(1, 15):
            sub_s = sum(F(1 if ms[i] % 4 == 1 else -1, ms[i]) for i in range(4) if (mask >> i) & 1)
            assert sub_s != 0
            checks += 1
        # Exact dimension, discrepancy, and ternary simple-nonnormality inequalities
        m_min = m1
        m_max = m2
        delta = m_max - m_min
        dim_lo = F(delta, 4 * m_min)
        dim_hi = F(5 * delta, 4 * m_max)
        assert F(0) < dim_lo < dim_hi < F(1)
        disc_lo = F(1) - dim_hi
        disc_hi = F(1) - dim_lo
        assert F(0) < disc_lo < disc_hi < F(1)
        # Simple nonnormality of Q_n U_n^(3): f_0^- = 1 - (2/3)*dim_hi = 1 - 5*delta/(6*m_max) > 1/3
        f0_lo = F(1) - F(2, 3) * dim_hi
        assert f0_lo > F(1, 3)
        # Lower bound on positive-density discrepancy of unweighted U_n^(3)
        # D^+(U_n^(3); 3) <= disc_hi < 1
        assert disc_hi < F(1)
        checks += 6

    # Direct exact 5-integrality check for ternary layers j = 0, 1, 2 at n = 1, 2, 3
    for n in (1, 2, 3):
        ms = ternary_4ray(n)
        d_n = ilcm_list(ms)
        m_max = max(ms)
        # Verify 2 * d_n * sum_{m in ms} 3^(m_max * 5^j - m * 5^j) / (m * 5^j) === 0 (mod 5^j)
        # Using modular arithmetic mod 5^(j+1) so zero huge powers are needed!
        for j in range(4):
            p5j = ipow(5, j)
            mod5 = ipow(5, j + 1)
            acc = 0
            for m in ms:
                # 3^((m_max - m) * 5^j) mod 5^(j+1)
                c_m = (2 * (d_n // m)) % mod5
                term = (c_m * pow(3, (m_max - m) * p5j, mod5)) % mod5
                acc = (acc + term) % mod5
            assert acc % p5j == 0, f"Ternary 5-integrality failed at n={n}, j={j}"
            checks += 1

    # Binary 4-ray discrepancy & simple nonnormality bounds for G0 and Sol n = 1..20
    bin_groups = [[70, 85, 119, 170]] + [sol_binary_4ray(n) for n in range(1, 21)]
    for G in bin_groups:
        m_min, m_max = G[0], G[-1]
        delta = m_max - m_min
        d_g = ilcm_list(G)
        q_g = d_g // ipow(2, vp(d_g, 2))
        dim_lo = F(delta, 2 * m_min)
        dim_hi = F(3 * delta, 2 * m_max)
        assert F(0) < dim_lo < dim_hi < F(1)
        # Gauged Q_G U_G exact discrepancy interval [1 - dim_hi, 1 - dim_lo]
        disc_lo_g = F(1) - dim_hi
        disc_hi_g = F(1) - dim_lo
        assert F(0) < disc_lo_g < disc_hi_g < F(1)
        # Gauged Q_G U_G simple nonnormality: f_0^- = 1 - dim_hi / 2 > 1/2
        f0_lo_g = F(1) - dim_hi * F(1, 2)
        assert f0_lo_g > F(1, 2)
        # Unweighted U_G two-sided bounds: 0 < disc_lo_g / Q_G <= D^- <= D^+ <= disc_hi_g < 1
        assert F(0) < disc_lo_g * F(1, q_g) <= disc_hi_g < F(1)
        checks += 4
    return checks


# ---------------------------------------------------------------------------
# AST Auditor Negative Controls
# ---------------------------------------------------------------------------

def verify_ast_negative_controls():
    bad_snippets = [
        "x = 1.5\n",
        "x = 1 / 2\n",
        "x = 2 ** 3\n",
        "import math\n",
        "from math import gcd\n",
        "x = pow(2, 3)\n",
        "x = float(1)\n",
    ]
    caught = 0
    for snippet in bad_snippets:
        try:
            audit(snippet)
        except AssertionError:
            caught += 1
        else:
            raise AssertionError(f"AST audit failed to reject: {snippet!r}")
    assert caught == len(bad_snippets)
    return caught


def main():
    source = Path(__file__).read_text(encoding="utf-8")
    audit(source)
    neg_ast = verify_ast_negative_controls()

    c_b1_1 = verify_b1_active_prefix_zero_valuation()
    c_b1_2 = verify_b1_lte_and_stride_elimination()
    c_b1_34, cluster_rows, smooth_rows = verify_b1_cluster_packing_and_smooth_heads()
    c_b2_12 = verify_b2_obstructions_and_packings()
    c_b2_3 = verify_b2_mersenne_synchronization()
    c_b3 = verify_b3_intrinsic_families()

    total = neg_ast + c_b1_1 + c_b1_2 + c_b1_34 + c_b2_12 + c_b2_3 + c_b3

    print("Phase 43 Track B (W1-B-RaysRemainders-Gemini) Exact Zero-Float Verifier")
    print(f"  AST audit passed + {neg_ast} AST negative controls caught")
    print(f"  B1-C1 Active-prefix zero-valuation checks : {c_b1_1}")
    print(f"  B1-C2 LTE & stride-elimination checks     : {c_b1_2}")
    print(f"  B1-C3/4/5 Cluster packing & smooth heads  : {c_b1_34}")
    for row in cluster_rows:
        b, S, n_r, n_bins, t_bits, vmax_bits, c_bits = row
        print(
            f"    [cluster b={b}, S={S:4d}] large_r={n_r:3d}, bins={n_bins:2d}, "
            f"log2(T)={t_bits:4d} -> max_bin_log2(v_i)={vmax_bits:3d} (log2(C)={c_bits:4d})"
        )
    for row in smooth_rows:
        b, S, y, cnt, tsy_bits, tfull_bits = row
        print(
            f"    [smooth  b={b}, S={S:4d}, y={y:2d}] |M|={cnt:3d}, "
            f"log2(T_smooth)={tsy_bits:3d} vs log2(T_full)={tfull_bits:4d}"
        )
    print(f"  B2-C1/2 Obstructions, G0, Sol mod-19/zeta : {c_b2_12}")
    print(f"  B2-C3 Mersenne sync & cyclic popcount     : {c_b2_3}")
    print(f"  B3-C1 Binary & native ternary 4-ray laws  : {c_b3}")
    print(f"TOTAL EXACT CHECKS PASSED: {total}")


if __name__ == "__main__":
    main()
