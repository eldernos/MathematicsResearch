"""Exact integer/Fraction certificate for Phase 42 Campaign II Track C (W1-C-Partitions-Gemini).

Covers:
  S0: Embedded zero-float AST audit (zero float/complex literals, zero '/', zero '**',
      zero math/float/complex/decimal imports or dynamic calls).
  S1: Independent C1 angle — universal bank widths for {B^m/m} and {B^{(m-1)/2}/m},
      Landau-Mignotte Blaschke identity checks, and exact rational verification of the
      stretched-exponential bank constants C=5 (Chebyshev) and C=4 (PNT).
  S2: Track C4 — preimage tower and disjoint-union density of f(n) = n + v_2(n),
      explicit refutations of R_G >= M_G (G_91, G_171 sharp k=2, G_715 k=3 cascade),
      exact deep-tail depth-drop bound, and unbounded-drop cubic family E = x^3.
  S3: Track C4 — exact reduced supports [alpha_G, R_G], greedy-variant recursive mu<=2 / Omega<=2
      positive dyadic partition (stages 0..4 exact Fraction, plus first nontrivial marker stage),
      exact overlaps and carries, complete 2-term dyadic group classification (nontrivial d>1 vs
      power-of-2 pairs), 1-bit non-singleton obstructions, and denominator-bit-length vs
      finite-state-dimension decoupling witness (N=3..10).
  S4: Track C5 — selective Z[1/S] partitions (S={2}, {2,3}, {2,5}, {2,7}, {2,3,5}),
      {2,3}-smooth logarithmic-density lifts, Stoneham-isolating Z[1/6] partition,
      separate released-marker 3-adic depth retention, and Z[1/6] rescue of Li_3(2/3) & Li_4(3/4).
  S5: Track C5 — scoped template-match obstruction replay (preperiod R_F vs absolute-error
      ceiling t_max, circle counterexample {1} at shift 4, hypothetical full-retention period
      ord_{3^7}(2) vs t_max, arithmetic comparisons with external Marcovecchio bound, and exact
      unprotected-prime conservation for U_N^{(S)}).
  S6: Track C6 — deadline x group-size counting bounds, group-size x open-groups and
      overlap-multiplicity trade-offs, and integer-floor accuracy floor(-log2 U_N) /
      unfinished odd-denominator / efficiency-ratio censuses.

All arithmetic is 100% exact int / fractions.Fraction. Finite checks certify only their
stated finite instances; asymptotic theorems are Paper proofs in
notes/phase42/w1-partitions-gemini.md.
"""

import ast
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


# ---------------------------------------------------------------------------
# S0: Embedded zero-float AST audit
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = {"ast", "collections", "fractions", "pathlib"}
FORBIDDEN_NAMES = {
    "float",
    "complex",
    "math",
    "cmath",
    "decimal",
    "Decimal",
    "random",
    "statistics",
    "numpy",
    "scipy",
    "eval",
    "exec",
    "compile",
    "getattr",
    "setattr",
    "delattr",
    "__import__",
    "from_float",
    "from_decimal",
    "as_integer_ratio",
    "limit_denominator",
}


def audit_source() -> int:
    source_path = Path(__file__)
    source_text = source_path.read_text(encoding="utf-8")
    tree = ast.parse(source_text, filename=str(source_path))
    checks = 0
    for node in ast.walk(tree):
        checks += 1
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), (
                f"Forbidden numeric literal at line {node.lineno}: {node.value!r}"
            )
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.Pow, ast.MatMult)):
            raise AssertionError(
                f"Forbidden operator {type(node.op).__name__} at line {node.lineno}"
            )
        if isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.Pow, ast.MatMult)):
            raise AssertionError(
                f"Forbidden aug-operator {type(node.op).__name__} at line {node.lineno}"
            )
        if isinstance(node, (ast.Div, ast.Pow, ast.MatMult)):
            raise AssertionError(f"Forbidden operator node {type(node).__name__}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in ALLOWED_IMPORTS, (
                    f"Forbidden import {alias.name!r} at line {node.lineno}"
                )
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0, f"Relative import at line {node.lineno}"
            assert node.module in ALLOWED_IMPORTS, (
                f"Forbidden from-import {node.module!r} at line {node.lineno}"
            )
        if isinstance(node, ast.Name):
            assert node.id not in FORBIDDEN_NAMES, (
                f"Forbidden identifier {node.id!r} at line {node.lineno}"
            )
        if isinstance(node, ast.Attribute):
            assert node.attr not in FORBIDDEN_NAMES, (
                f"Forbidden attribute {node.attr!r} at line {node.lineno}"
            )
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "pow":
                assert len(node.args) == 3 and not node.keywords, (
                    f"pow() must be 3-arg modular pow at line {node.lineno}"
                )
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                raise AssertionError(f"Forbidden open() call at line {node.lineno}")
    return checks


# ---------------------------------------------------------------------------
# Pure-integer exact arithmetic utilities (zero math module!)
# ---------------------------------------------------------------------------

def ipow(base: int, exp: int) -> int:
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def isqrt_int(n: int) -> int:
    assert n >= 0
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def gcd_int(a: int, b: int) -> int:
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm_int(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return abs(a // gcd_int(a, b) * b)


def lcm_iter(vals) -> int:
    acc = 1
    for v in vals:
        acc = lcm_int(acc, v)
    return acc


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def odd_part(n: int) -> int:
    assert n > 0
    return n >> v2(n)


def vp(n: int, p: int) -> int:
    assert n > 0 and p >= 2
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    lim = isqrt_int(n)
    f = 3
    while f <= lim:
        if n % f == 0:
            return False
        f += 2
    return True


def primes_up_to(n: int) -> list[int]:
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0] = sieve[1] = 0
    lim = isqrt_int(n)
    for i in range(2, lim + 1):
        if sieve[i]:
            sieve[i * i : n + 1 : i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(2, n + 1) if sieve[i]]


def odd_primes_up_to(n: int) -> list[int]:
    return [p for p in primes_up_to(n) if p >= 3]


def factorize(n: int) -> dict[int, int]:
    assert n >= 1
    out: dict[int, int] = {}
    if n % 2 == 0:
        e = v2(n)
        out[2] = e
        n >>= e
    f = 3
    while f * f <= n:
        if n % f == 0:
            e = 0
            while n % f == 0:
                n //= f
                e += 1
            out[f] = e
        f += 2
    if n > 1:
        out[n] = 1
    return out


def strip_primes(n: int, prime_set: tuple[int, ...]) -> int:
    for p in prime_set:
        while n % p == 0:
            n //= p
    return n


def mult_order(base: int, mod: int) -> int:
    assert mod >= 1 and gcd_int(base, mod) == 1
    if mod == 1:
        return 1
    # Compute phi(mod) by factoring mod
    facs = factorize(mod)
    phi = mod
    for p in facs:
        phi = (phi // p) * (p - 1)
    order = phi
    for p in factorize(phi):
        while order % p == 0 and pow(base, order // p, mod) == 1:
            order //= p
    return order


def atom_ln2(n: int) -> Fraction:
    return Fraction(1, n << n)


def sum_ln2_group(indices) -> Fraction:
    indices = list(indices)
    if not indices:
        return Fraction(0)
    common_odd = lcm_iter(odd_part(n) for n in indices)
    depths = [n + v2(n) for n in indices]
    max_e = max(depths)
    num = 0
    for n, e in zip(indices, depths):
        num += (common_odd // odd_part(n)) << (max_e - e)
    return Fraction(num, common_odd << max_e)


def binom_int(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def popcount(n: int) -> int:
    return n.bit_count()


def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def floor_log2(n: int) -> int:
    assert n >= 1
    return n.bit_length() - 1


def exact_alpha_R(val: Fraction) -> tuple[int, int, int]:
    """Return (alpha, R, bitlen_A) for positive dyadic rational val = A / 2^R."""
    assert val > 0 and odd_part(val.denominator) == 1
    R = v2(val.denominator)
    A = val.numerator
    w = A.bit_length()
    alpha = R - w + 1
    # Verify 2^(-alpha) <= val < 2^(1-alpha)
    assert val >= Fraction(1, 1 << alpha)
    assert val < Fraction(1, 1 << (alpha - 1)) if alpha >= 1 else val < (1 << (1 - alpha))
    return alpha, R, w


# ---------------------------------------------------------------------------
# S1: Independent C1 Angle — Stretched-exponential bank ingredients
# ---------------------------------------------------------------------------

def bank_covers(p: int, base: int, h: int, odd_only: bool) -> bool:
    mask = (1 << p) - 1
    reached = 1
    for m in range(h, 2 * h):
        if odd_only and (m % 2 == 0):
            continue
        if m % p == 0:
            continue
        exp = (m - 1) // 2 if odd_only else m
        r = (pow(base, exp, p) * pow(m, -1, p)) % p
        reached |= ((reached << r) & mask) | (reached >> (p - r))
        if reached == mask:
            return True
    return reached == mask


def universal_bank_width(p: int, odd_only: bool) -> int:
    for h in range(1, (p - 1) // 2 + 1):
        if all(bank_covers(p, b, h, odd_only) for b in range(1, p)):
            return h
    return p


def verify_s1() -> tuple[int, dict]:
    checks = 0
    # 1a. Universal bank widths for both banks on odd primes <= 43
    w_full = {}
    w_odd = {}
    for p in odd_primes_up_to(43):
        w_full[p] = universal_bank_width(p, False)
        w_odd[p] = universal_bank_width(p, True)
        # Counting lower bound: number of terms >= ceil(log2 p) whenever width < p
        if w_full[p] < p:
            assert w_full[p] >= ceil_log2(p)
        if w_odd[p] < p:
            cnt_odd = len([m for m in range(w_odd[p], 2 * w_odd[p]) if m % 2 == 1])
            assert cnt_odd >= ceil_log2(p)
        checks += 2

    # 1b. Verify Blaschke-product / Landau-Mignotte coefficient bound ||f||_inf <= 2^(deg f) * ||P||_2
    # on concrete factorizations P = f * g in Z[x]:
    poly_pairs = [
        ([1, -3, 2], [1, 2, -1]),
        ([2, -5, 1, 3], [3, 1, -4, 2]),
        ([1, 0, 1, -2, 1], [1, -1, 3, -1]),
        ([3, -7, 4, -2, 5], [2, 3, -5, 1]),
    ]
    for f, g in poly_pairs:
        P = [0] * (len(f) + len(g) - 1)
        for i, fi in enumerate(f):
            for j, gj in enumerate(g):
                P[i + j] += fi * gj
        deg_f = len(f) - 1
        norm_f_inf = max(abs(c) for c in f)
        norm_P_l2_sq = sum(c * c for c in P)
        # Check ||f||_inf^2 <= 4^(deg f) * ||P||_2^2
        assert norm_f_inf * norm_f_inf <= (1 << (2 * deg_f)) * norm_P_l2_sq
        checks += 1

    # 1c. Exact rational verification of the stretched-exponential bank constant inequalities!
    # We prove in the note that for H = ceil(exp(C * L^(2/3) * l^(1/3))),
    # the coefficient of Psi/l in the log-ratio margin is:
    #   M(C, b, lam, c_pi) = -b + (8 * ln 2)/C^3 + c_pi * lam + (3/2) * exp(2b/3) * lam^(-1/2) * C^(-3/2)
    # where c_pi = 3 (Chebyshev pi(Q) <= 2Q/ln Q) or c_pi = 3/2 (PNT pi(Q) ~ Q/ln Q).
    # Using exact rational upper enclosures:
    #   ln 2 < 693148 / 1000000  (since 2 < exp(0.693148))
    #   exp(3/2) < 448169 / 100000  (Taylor series of e^(3/2) through k=16 plus remainder!)
    # Verify e^(3/2) upper bound in exact Fractions:
    e_3_2_sum = Fraction(0)
    fact = 1
    for k in range(20):
        if k > 0:
            fact *= k
        e_3_2_sum += Fraction(ipow(3, k), ipow(2, k) * fact)
    # Tail for k >= 20 is < term_20 * 2:
    term_20 = Fraction(ipow(3, 20), ipow(2, 20) * (fact * 20))
    e_3_2_upper = e_3_2_sum + 2 * term_20
    assert e_3_2_upper < Fraction(448169, 100000)
    checks += 1

    # Verify ln 2 < 693148 / 1000000 via exp(693148 / 1000000) > 2 (exact positive partial sum):
    x_ln2 = Fraction(693148, 1000000)
    exp_x = Fraction(0)
    fact = 1
    x_pow = Fraction(1)
    for k in range(15):
        if k > 0:
            fact *= k
            x_pow *= x_ln2
        exp_x += x_pow * Fraction(1, fact)
    assert exp_x > 2
    ln2_upper = x_ln2
    checks += 1

    # Check Chebyshev C = 5 with b = 9/4, lam = 4/25 (so lam^(-1/2) = 5/2 exact rational!):
    # Wait: C = 5 has C^(-3/2) = 1/(5*sqrt(5)). Bound 1/sqrt(5) < 447214/1000000 (check 447214^2 * 5 > 10^12):
    inv_sqrt5_upper = Fraction(447214, 1000000)
    assert 5 * ipow(447214, 2) > ipow(10, 12)
    b_val = Fraction(9, 4)
    lam_cheb = Fraction(4, 25)  # sqrt(lam) = 2/5, lam^(-1/2) = 5/2
    margin_cheb_5 = (
        -b_val
        + 8 * ln2_upper * Fraction(1, ipow(5, 3))
        + 3 * lam_cheb
        + Fraction(3, 2) * e_3_2_upper * Fraction(5, 2) * Fraction(1, 5) * inv_sqrt5_upper
    )
    assert margin_cheb_5 < Fraction(-1, 5)  # Strict negative margin < -0.2!
    checks += 1

    # Check PNT C = 4 with b = 9/4, lam = 4/9 (sqrt(lam) = 2/3, lam^(-1/2) = 3/2) and C^(-3/2) = 1/8 exact!
    lam_pnt = Fraction(4, 9)
    margin_pnt_4 = (
        -b_val
        + 8 * ln2_upper * Fraction(1, ipow(4, 3))
        + Fraction(3, 2) * lam_pnt
        + Fraction(3, 2) * e_3_2_upper * Fraction(3, 2) * Fraction(1, 8)
    )
    assert margin_pnt_4 < Fraction(-1, 5)  # Strict negative margin < -0.2!
    checks += 1

    return checks, {
        "w_full": w_full,
        "w_odd": w_odd,
        "margin_cheb_5": margin_cheb_5,
        "margin_pnt_4": margin_pnt_4,
    }


# ---------------------------------------------------------------------------
# S2: Track C4 — Preimage tower, disproof of R_G >= M_G, deep-tail drop bound
# ---------------------------------------------------------------------------

def verify_deep_tail_bound(G: list[int]) -> tuple[int, int, int, int, int]:
    """Verify exact dyadicity and exact deep-tail depth-drop bound on group G."""
    s = sum_ln2_group(G)
    assert odd_part(s.denominator) == 1, f"Group not dyadic: odd den = {odd_part(s.denominator)}"
    M = max(G)
    E = max(n + v2(n) for n in G)
    R = v2(s.denominator)
    deep = sorted([(n + v2(n), n) for n in G if n + v2(n) > R])
    k = len(deep)
    if k == 0:
        assert R == E
        return M, E, R, 0, 0
    assert k >= 2
    assert deep[-1][0] == deep[-2][0] == E
    # Exact sum bound over depth gaps
    bound_sum = 0
    prev_f = R
    for i in range(k - 1):
        fi = deep[i][0]
        if fi > prev_f:
            Vi = [pair[1] for pair in deep[i:]]
            mi = min(Vi)
            Di = lcm_iter(odd_part(x) for x in Vi)
            ratio = Di // odd_part(mi)
            assert Di % odd_part(mi) == 0
            step_bound = 1 + floor_log2(ratio)
            assert fi - prev_f <= step_bound
            bound_sum += step_bound
            prev_f = fi
    assert E - R <= bound_sum
    # Also check polynomial-in-k bound: E - R <= k(k-1)/2 * ceil(log2 M) + (k - 1)
    assert E - R <= (k * (k - 1) // 2) * ceil_log2(M) + (k - 1)
    return M, E, R, k, bound_sum


def verify_s2() -> tuple[int, dict]:
    checks = 0
    # 2a. Preimage tower of f(n) = n + v_2(n) on 1..4096
    pre = defaultdict(list)
    for n in range(1, 4097):
        pre[n + v2(n)].append(n)
    im_set = set(pre.keys())

    for E in range(1, 4097):
        expected_v = []
        v = 0
        while v + (1 << v) <= E:
            if (E - v - (1 << v)) % (1 << (v + 1)) == 0:
                expected_v.append(v)
            v += 1
        actual_v = sorted(v2(n) for n in pre[E])
        assert actual_v == expected_v
        # Verify recursive compatibility: for every v1 < v2 in expected_v, v1 solves E' = v2
        for i in range(len(expected_v)):
            for j in range(i + 1, len(expected_v)):
                v1, v2_val = expected_v[i], expected_v[j]
                assert v2_val - v1 > 0 and v2(v2_val - v1) == v1
        checks += 1

    # Verify exact tower records E^(1)=1, E^(2)=3, E^(3)=11, E^(4)=2059
    assert pre[1] == [1]
    assert pre[3] == [2, 3]
    assert pre[11] == [8, 10, 11]
    assert pre[2059] == [2048, 2056, 2058, 2059]
    # Verify first missed depths and disjoint-union density sum
    missed_small = [E for E in range(0, 32) if E not in im_set]
    assert missed_small[:10] == [0, 2, 4, 8, 10, 12, 16, 18, 24, 26]
    # Verify exact disjoint-union decomposition of im(f) on [1, 4096]:
    union_classes = set()
    for v in missed_small:
        step = 1 << (v + 1)
        start = v + (1 << v)
        if start > 4096:
            break
        cls_v = set(range(start, 4097, step))
        assert union_classes.isdisjoint(cls_v)
        union_classes.update(cls_v)
    im_4096 = {E for E in range(1, 4097) if E in im_set}
    assert union_classes == im_4096
    # Exact density partial sum over v in missed_small (v <= 31), with tail < 2^(-32):
    dens_num = sum(1 << (32 - (v + 1)) for v in missed_small)
    dens_frac = Fraction(dens_num, 1 << 32)
    im_count_4096 = len(im_4096)
    assert Fraction(65882, 100000) < dens_frac < Fraction(65883, 100000)
    assert dens_frac + Fraction(1, 1 << 32) < Fraction(65883, 100000)
    checks += 8

    # 2b. Explicit refutations of R_G >= M_G + exact deep-tail bound checks
    witnesses = {
        "G_10_tie": [5, 8, 10],
        "G_91": [3, 6, 7, 9, 10, 52, 78, 90, 91],
        "G_171": [3, 6, 9, 15, 17, 18, 38, 51, 114, 170, 171],
        "G_715": [7, 11, 14, 17, 22, 26, 33, 39, 55, 71, 213, 284, 355, 426, 710, 714, 715],
    }
    witness_stats = {}
    for name, G in witnesses.items():
        M, E, R, k, bsum = verify_deep_tail_bound(G)
        witness_stats[name] = (len(G), M, E, R, M - R, k, bsum)
        checks += 1

    assert witness_stats["G_10_tie"][:5] == (3, 10, 11, 10, 0)
    assert witness_stats["G_91"][:5] == (9, 91, 91, 88, 3)
    assert witness_stats["G_171"][:5] == (11, 171, 171, 163, 8)
    assert witness_stats["G_171"][4] == floor_log2(171) + 1  # Exact k=2 equality!
    assert witness_stats["G_715"][:5] == (17, 715, 715, 702, 13)
    assert witness_stats["G_715"][4] > floor_log2(715) + 1  # Strictly beats k=2 ceiling!
    checks += 6

    # 2c. Exact k=2 extremal pairs E_r = (2^(2r+1) + 1) / 3 for r = 1..6
    for r in range(1, 7):
        Er = ((1 << (2 * r + 1)) + 1) // 3
        pair_sum = atom_ln2(Er - 1) + atom_ln2(Er)
        R_pair = v2(pair_sum.denominator)
        assert Er - R_pair == 2 * r == floor_log2(Er) + 1
        checks += 1

    # 2d. Cubic unbounded-drop family E = x^3 (finite seed arithmetic only, L = 4..10):
    # Verify unique cube root x0 of 3^(-1) mod 2^L, CRT lift x = 5^r * v, v_2(a_{E-1}+a_E) >= -(E-L+1),
    # and every odd prime power q | E(E-1) satisfies q <= 40 * E^(2/3) (checked as q^3 <= 64000 * E^2).
    cubic_rows = []
    for L in range(4, 11):
        mod2 = 1 << L
        inv3 = pow(3, -1, mod2)
        # Since gcd(3, 2^(L-1)) = 1, cube root mod 2^L is inv3^(3^(-1) mod 2^(L-1)) mod 2^L
        inv3_phi = pow(3, -1, 1 << (L - 1))
        x0 = pow(inv3, inv3_phi, mod2)
        assert (3 * ipow(x0, 3)) % mod2 == 1
        assert x0 % 4 == 3
        # Choose r with 5^r in [2^(L//2), 5 * 2^(L//2))
        r = 1
        while ipow(5, r) < (1 << (L // 2)):
            r += 1
        p5r = ipow(5, r)
        p5r1 = p5r * 5
        # CRT: x == p5r (mod p5r1) and x == x0 (mod mod2), shifted into [p5r1*mod2, 2*p5r1*mod2)
        # Solve p5r + t * p5r1 == x0 (mod mod2)
        t = ((x0 - p5r) * pow(p5r1, -1, mod2)) % mod2
        x = p5r + t * p5r1 + p5r1 * mod2
        assert x % p5r1 == p5r and x % mod2 == x0
        v_cof = x // p5r
        assert v_cof % 5 != 0
        E = ipow(x, 3)
        assert (3 * E - 1) % mod2 == 0
        # Exact 2-adic drop of a_{E-1} + a_E is v2(3E - 1) - 1 >= L - 1
        drop = v2(3 * E - 1) - 1
        assert drop >= L - 1
        # Bound odd prime powers of E = 5^(3r) * v^3 and E-1 = (x-1)*(x^2+x+1):
        # We verify both algebraically (exact inequalities 5^(3r), v^3, 3*(x^2+x+1) <= 40 * E^(2/3)):
        cands_q = [ipow(5, 3 * r), ipow(v_cof, 3), 3 * (x * x + x + 1)]
        for q_bound in cands_q:
            assert ipow(q_bound, 3) <= ipow(40, 3) * E * E
        cubic_rows.append((L, r, x, drop))
        checks += 1

    return checks, {
        "im_count_4096": im_count_4096,
        "dens_frac": dens_frac,
        "witness_stats": witness_stats,
        "cubic_rows": cubic_rows,
    }


# ---------------------------------------------------------------------------
# S3: Track C4 — mu<=2 / Omega<=2 partition, exact carries, 2-term & 1-bit classification
# ---------------------------------------------------------------------------

def build_greedy_stage_group(
    X: int,
    used: set[int],
    S_odd: tuple[int, ...] = (),
    isolate_smooth: bool = False,
) -> tuple[list[list[int]], list[int]]:
    """Build stage-X group(s) completing all unused indices <= X in Z[1/({2} U S_odd)]."""
    base = [n for n in range(1, X + 1) if n not in used]
    sing_groups: list[list[int]] = []
    if isolate_smooth:
        rem = []
        for n in base:
            if strip_primes(odd_part(n), S_odd) == 1:
                used.add(n)
                sing_groups.append([n])
            else:
                rem.append(n)
    else:
        rem = base

    if not rem:
        return sing_groups, []

    G = set(rem)
    for n in rem:
        used.add(n)

    primes_X = [p for p in odd_primes_up_to(X) if p not in S_odd]
    D: dict[int, int] = {}
    for p in primes_X:
        e = 0
        q = 1
        while q * p <= X:
            q *= p
            e += 1
        D[p] = e

    Y: dict[int, int] = {}
    for p in primes_X:
        mod = ipow(p, D[p])
        tot = 0
        for n in G:
            if n % p == 0:
                v = vp(n, p)
                t = n // ipow(p, v)
                tot = (tot + ipow(p, D[p] - v) * pow(t * pow(2, n, mod), -1, mod)) % mod
        Y[p] = tot

    for p in reversed(primes_X):
        mod = ipow(p, D[p])
        for e in range(D[p], 0, -1):
            scale = ipow(p, D[p] - e)
            assert Y[p] % scale == 0
            digit = (Y[p] // scale) % p
            if digit == 0:
                continue
            targ = (-digit) % p
            q = ipow(p, e)
            parent: dict[int, tuple[int, int] | None] = {0: None}
            m = X // q + 1
            while targ not in parent:
                cur_m = m
                n = q * cur_m
                m += 1
                if n in used or cur_m % p == 0:
                    continue
                u = strip_primes(odd_part(cur_m), S_odd)
                ok = True
                if u > 1:
                    facs = factorize(u)
                    for l_pr, el in facs.items():
                        if l_pr >= p or ipow(l_pr, el) > X:
                            ok = False
                            break
                if not ok:
                    continue
                r = pow(cur_m * pow(2, cur_m, p), -1, p)
                for prev in list(parent):
                    nxt = (prev + r) % p
                    if nxt not in parent:
                        parent[nxt] = (prev, n)
            cur = targ
            while cur != 0:
                prev_state = parent[cur]
                assert prev_state is not None
                prev, n = prev_state
                G.add(n)
                used.add(n)
                u_n = strip_primes(odd_part(n), S_odd)
                for l_pr, v_l in factorize(u_n).items():
                    lmod = ipow(l_pr, D[l_pr])
                    t = n // ipow(l_pr, v_l)
                    Y[l_pr] = (
                        Y[l_pr]
                        + ipow(l_pr, D[l_pr] - v_l) * pow(t * pow(2, n, lmod), -1, lmod)
                    ) % lmod
                cur = prev
        assert Y[p] == 0

    return sing_groups, sorted(G)


def verify_s3() -> tuple[int, dict]:
    checks = 0
    # 3a. Adaptive greedy variant of the recursive mu<=2, Omega<=2 cutoff rule: X_0=1, X_{k+1} = R_{G_k} + 1
    # (without power-of-two markers; the first nontrivial marker stage is checked separately below).
    used: set[int] = set()
    stages_info = []
    stage_groups = []
    X = 1
    for stage_idx in range(5):
        sings, G = build_greedy_stage_group(X, used, S_odd=(), isolate_smooth=False)
        assert not sings and G
        val = sum_ln2_group(G)
        alpha, R, w = exact_alpha_R(val)
        M = max(G)
        E = max(n + v2(n) for n in G)
        u_min = min(G)
        # Verify exact alpha_G formula
        if odd_part(u_min) == 1:
            assert alpha == u_min + v2(u_min)
        else:
            assert alpha in (u_min + floor_log2(u_min), u_min + ceil_log2(u_min))
        stages_info.append((stage_idx, X, len(G), u_min, M, E, alpha, R, w, popcount(val.numerator)))
        stage_groups.append((G, val, alpha, R))
        checks += 2
        X = R + 1

    # Verify pairwise disjointness of G_0..G_4 and complete cover of [1, 60]
    all_covered = set()
    for G, _, _, _ in stage_groups:
        assert all_covered.isdisjoint(G)
        all_covered.update(G)
    assert set(range(1, 61)).issubset(all_covered)
    checks += 2

    # Verify exact overlap multiplicity mu(t) <= 2 and open-group count Omega(N) <= 2 on 1..475
    max_R = stage_groups[-1][3]
    max_mu = 0
    max_omega = 0
    for t in range(1, max_R + 1):
        mu_t = sum(1 for _, _, a_g, r_g in stage_groups if a_g <= t <= r_g)
        assert mu_t <= 2
        if mu_t > max_mu:
            max_mu = mu_t
        omega_t = sum(1 for G, _, _, _ in stage_groups if min(G) <= t < max(G))
        assert omega_t <= 2
        if omega_t > max_omega:
            max_omega = omega_t
        checks += 2
    assert max_mu == 2 and max_omega == 2

    # Verify exact incoming prefix carries C_t on columns 1..60 using exact tail enclosure
    # Sum of all future groups G_5, G_6, ... is strictly in (0, sum_{n >= 61} a_n) < (0, 1/(61 * 2^60))!
    tail_upper = Fraction(1, 61 << 60)
    exact_carries = {}
    max_carry_60 = 0
    nonzero_carries_60 = 0
    for t in range(1, 61):
        frac_sum = Fraction(0)
        for _, val, _, _ in stage_groups:
            scaled = val * (1 << t)
            frac_sum += scaled - (scaled.numerator // scaled.denominator)
        # Lower bound: floor(frac_sum); Upper bound: floor(frac_sum + 2^t * tail_upper)
        lo_c = frac_sum.numerator // frac_sum.denominator
        hi_val = frac_sum + tail_upper * (1 << t)
        hi_c = hi_val.numerator // hi_val.denominator
        assert lo_c == hi_c, f"Carry enclosure ambiguous at t={t}"
        assert 0 <= lo_c <= 1
        exact_carries[t] = lo_c
        if lo_c > max_carry_60:
            max_carry_60 = lo_c
        if lo_c > 0:
            nonzero_carries_60 += 1
        checks += 1

    # Also verify exact universal-bank-with-marker mu<=2, Omega<=2 construction for stages 0..2!
    # Stage 0: X=1 -> G={1}, R=1. Stage 1: X=2 -> G={2}, R=3.
    # Stage 2: X=4 -> unused {3,4}; bank for q=3 (h=3 sentinel: lifts of 3*1 above T=12 are 24, 48);
    # marker m_4 = 64 (> 48), R = 64 + 6 = 70!
    G_bank_2 = [3, 4, 24, 48, 64]
    # Check if {3, 24} or {3, 48} cancels 3:
    # 3*a_3 mod 3 = 2, 3*a_24 (m=8) mod 3 = 2, 3*a_48 (m=16) mod 3 = 1 -> {3, 48} cancels 3!
    G_bank_2 = [3, 4, 48, 64]
    s_b2 = sum_ln2_group(G_bank_2)
    a_b2, r_b2, _ = exact_alpha_R(s_b2)
    assert r_b2 == 70 and a_b2 == 5 and a_b2 > 3  # Strictly disjoint from stage 1!
    checks += 2

    # 3b. Complete 2-term positive dyadic group classification on 1 <= n1 < n2 <= 200
    # Tracks both nontrivial pairs (d > 1: 21 pairs) and trivial power-of-2 pairs (d == 1: 28 pairs; 49 total).
    two_term_groups = []
    pow2_pair_count = 0
    for n1 in range(1, 201):
        for n2 in range(n1 + 1, 201):
            d1, d2 = odd_part(n1), odd_part(n2)
            a1, a2 = v2(n1), v2(n2)
            # Only d1 == d2 can possibly cancel odd primes (verified exhaustively for n2 <= 80)
            if n2 <= 80 and d1 != d2:
                s = atom_ln2(n1) + atom_ln2(n2)
                assert odd_part(s.denominator) > 1
                checks += 1
            if d1 == d2:
                d = d1
                if d == 1:
                    # Two powers of 2 are trivially dyadic
                    s = atom_ln2(n1) + atom_ln2(n2)
                    assert odd_part(s.denominator) == 1
                    pow2_pair_count += 1
                    checks += 1
                    continue
                E_exp = d * ((1 << a2) - (1 << a1)) + (a2 - a1)
                div_ok = (pow(2, E_exp, d) == d - 1)
                s = atom_ln2(n1) + atom_ln2(n2)
                is_dyad = (odd_part(s.denominator) == 1)
                assert div_ok == is_dyad
                if is_dyad:
                    # Check all prime factors of d share the same v2(ord_p(2)) >= 1
                    p_facs = list(factorize(d).keys())
                    v2_ords = {v2(mult_order(2, p)) for p in p_facs}
                    assert len(v2_ords) == 1
                    assert next(iter(v2_ords)) >= 1
                    for p in p_facs:
                        assert p % 8 != 7
                    # Exact half-period complementation and popcount formula:
                    P_ord = mult_order(2, d)
                    assert P_ord % 2 == 0
                    half_P = P_ord // 2
                    assert pow(2, half_P, d) == d - 1
                    assert E_exp % half_P == 0 and (E_exp // half_P) % 2 == 1
                    m_full = E_exp // P_ord
                    w0 = (1 << half_P) // d
                    assert popcount(s.numerator) == m_full * half_P + popcount(w0 + 1)
                    two_term_groups.append((n1, n2, d, E_exp, popcount(s.numerator)))
                checks += 1
    assert len(two_term_groups) == 21 and pow2_pair_count == 28
    checks += 1

    # Check 1-bit non-singleton obstruction at u = 3 and u = 5:
    # For u = 3: target 1/16. Verify a_3 + sum_{n=5..40} a_n + tail_40 < 1/16,
    # and a_3 + a_4 + sum_{n=6..40} a_n + tail_40 < 1/16.
    tail_40 = Fraction(1, 41 << 40)
    s_no4 = atom_ln2(3) + sum(atom_ln2(n) for n in range(5, 41)) + tail_40
    assert s_no4 < Fraction(1, 16)
    s_no5 = atom_ln2(3) + atom_ln2(4) + sum(atom_ln2(n) for n in range(6, 41)) + tail_40
    assert s_no5 < Fraction(1, 16)
    # And a_3 + a_4 + a_5 > 1/16, ruling out every subset with min G = 3!
    assert atom_ln2(3) + atom_ln2(4) + atom_ln2(5) > Fraction(1, 16)
    # Same exhaustive branch exclusion for u = 5 (target 1/128):
    # Case 1: 6 in G -> too big; Case 2: 6,7 not in G -> too small;
    # Case 3: 7,8 in G -> too big; Case 4: 7 in G, 6,8 not in G -> too small!
    assert atom_ln2(5) + atom_ln2(6) > Fraction(1, 128)
    assert atom_ln2(5) + sum(atom_ln2(n) for n in range(8, 41)) + tail_40 < Fraction(1, 128)
    assert atom_ln2(5) + atom_ln2(7) + atom_ln2(8) > Fraction(1, 128)
    assert atom_ln2(5) + atom_ln2(7) + sum(atom_ln2(n) for n in range(9, 41)) + tail_40 < Fraction(1, 128)
    checks += 7

    # 3c. Decoupling witness: z_sq = sum_{k>=1} 1/(2^(k^2) - 1) has superlinear odd-denominator
    # bit length at scale M = N^2 (top-band cyclotomic Phi_{k^2}(2) uncancelled primitive mass),
    # yet Dim_FS(z_sq; 2) = 0 by the Raw Popcount Criterion (Theorem 2.4(b.1)) with C_M = O(sqrt(M)).
    expected_sq_bits = {3: 13, 4: 23, 5: 48, 6: 74, 7: 123, 8: 168, 9: 237, 10: 311}
    for N in range(3, 11):
        P_sq = sum(Fraction(1, (1 << (k * k)) - 1) for k in range(1, N + 1))
        assert P_sq.denominator % 2 == 1
        assert P_sq.denominator.bit_length() == expected_sq_bits[N]
        # Verify odd denominator bit length exceeds binary scale N^2 once N >= 4:
        if N >= 4:
            assert P_sq.denominator.bit_length() > N * N
        checks += 1
    # Verify raw bit density tail bound for k > J on M = 2000 columns:
    for J in [4, 8, 16]:
        M_col = 2000
        raw_bits = 0
        k = J + 1
        while k * k <= M_col:
            raw_bits += M_col // (k * k)
            k += 1
        # Upper bound: sum_{k > J} M_col / k^2 < M_col / J (since sum_{k>J} 1/k^2 < 1/J)
        assert raw_bits * J < M_col
        checks += 1

    return checks, {
        "stages_info": stages_info,
        "max_carry_60": max_carry_60,
        "nonzero_carries_60": nonzero_carries_60,
        "two_term_count": len(two_term_groups),
        "pow2_pair_count": pow2_pair_count,
        "two_term_sample": two_term_groups[:8],
    }


# ---------------------------------------------------------------------------
# S4: Track C5 — Selective Z[1/S] partitions, smooth lifts, Stoneham isolation, polylog rescue
# ---------------------------------------------------------------------------

def verify_s4() -> tuple[int, dict]:
    checks = 0

    # 4a. {2, 3}-smooth logarithmic-density lifts: every consecutive {2, 3}-smooth pair
    # with 48 <= a_s <= 4096 has b_s / a_s <= 32/27 (< 5/4 < 2!), and for a_s >= 2048 has <= 9/8!
    smooth23 = []
    p3 = 1
    while p3 <= 6000:
        p2 = p3
        while p2 <= 6000:
            smooth23.append(p2)
            p2 <<= 1
        p3 *= 3
    smooth23.sort()
    for i in range(len(smooth23) - 1):
        a_s, b_s = smooth23[i], smooth23[i + 1]
        if 48 <= a_s <= 4096:
            assert 27 * b_s <= 32 * a_s, f"Gap {a_s}->{b_s} exceeds ratio 32/27"
            if a_s >= 2048:
                assert 8 * b_s <= 9 * a_s, f"Gap {a_s}->{b_s} exceeds ratio 9/8"
            checks += 1

    # 4b. Side-by-side adaptive greedy comparison across S={2}, {2,3}, {2,5}, {2,7}, {2,3,5}
    # through X = 256 (with exact Fraction verification for every group through X = 64!)
    stages = [4, 8, 16, 32, 64, 128, 256]
    ring_specs = [
        ("Z[1/2]", ()),
        ("Z[1/6]", (3,)),
        ("Z[1/10]", (5,)),
        ("Z[1/14]", (7,)),
        ("Z[1/30]", (3, 5)),
    ]
    ring_results = {}
    for label, S_odd in ring_specs:
        used: set[int] = set()
        all_groups: list[tuple[int, list[int]]] = []
        for X in stages:
            sings, G = build_greedy_stage_group(X, used, S_odd=S_odd, isolate_smooth=True)
            for sg in sings:
                all_groups.append((X, sg))
            if G:
                all_groups.append((X, G))
            # Exact Fraction check for all groups with X <= 64
            if X <= 64:
                for st_X, grp in all_groups:
                    if st_X == X:
                        s_val = sum_ln2_group(grp)
                        assert strip_primes(odd_part(s_val.denominator), S_odd) == 1
                        checks += 1
        # Check disjointness and coverage of [1, 256]
        seen = set()
        for _, grp in all_groups:
            assert seen.isdisjoint(grp)
            seen.update(grp)
        assert set(range(1, 257)).issubset(seen)
        # Compute M_X for each X in stages, plus total singletons & total indices used
        M_by_X = {}
        for X in stages:
            M_by_X[X] = max(max(grp) for _, grp in all_groups if min(grp) <= X)
        n_sing = sum(1 for _, grp in all_groups if len(grp) == 1)
        n_helpers = sum(1 for n in seen if n > 256)
        ring_results[label] = {
            "M_by_X": M_by_X,
            "singletons": n_sing,
            "helpers_gt_256": n_helpers,
            "groups": all_groups,
        }
        checks += 2

    # Verify exact small-cutoff speedup at N = 4 and N = 6 (optimal cover of [1, 6]):
    # In Z[1/2]: Phase 38 certifies M_6 = 24 (groups {1},{2},{4},{5,10},{3,6,24});
    # In Z[1/6]: {1},{2},{3},{4},{6},{5,10} covers [1, 6] with M_6 = 10!
    for grp in [[1], [2], [3], [4], [6], [5, 10]]:
        s_val = sum_ln2_group(grp)
        assert strip_primes(odd_part(s_val.denominator), (3,)) == 1
        checks += 1
    assert ring_results["Z[1/6]"]["M_by_X"][4] == 4
    assert ring_results["Z[1/2]"]["M_by_X"][4] == 12
    assert ring_results["Z[1/6]"]["singletons"] > 3 * ring_results["Z[1/2]"]["singletons"]
    checks += 3

    # 4c. Stoneham-isolating Z[1/6] partition & separate released-marker 3-adic depth check!
    # In the full smooth-singleton-isolating Z[1/6] partition up to X = 64, {1}, {3}, {9}, {27} are
    # exact singletons summing to the 4-term prefix of Stoneham T_1^{(3)}. Separately (releasing the
    # smooth integer 9), adjoining 9 to a group of incumbent 3-depth 1 gives strictly dominant 3-depth 2.
    z6_groups = [grp for _, grp in ring_results["Z[1/6]"]["groups"]]
    for p3_pow in [1, 3, 9, 27]:
        assert [p3_pow] in z6_groups
        checks += 1
    # Separate released-marker check: {5, 10, 14, 21, 28} (depth 1 at 3) -> adjoin 9 (strictly dominant depth 2):
    g_ret1 = [5, 10, 14, 21, 28]
    s_ret1 = sum_ln2_group(g_ret1)
    assert odd_part(s_ret1.denominator) == 3
    g_ret2 = [5, 9, 10, 14, 21, 28]
    s_ret2 = sum_ln2_group(g_ret2)
    assert odd_part(s_ret2.denominator) == 9
    checks += 2

    # 4d. Polylog rescue:
    # (i) Li_3(2/3) = sum 2^n / (n^3 * 3^n):
    #     In Z[1/3], 2-adic valuation of term n is n - 3*v2(n):
    #     n=1: 1, n=2: -1, n=3: 3, n=4: -2 (UNIQUE DEEPEST 2-POLE!), n=8: -1, n>=16: >=0.
    #     So NO Z[1/3]-partition exists!
    #     In Z[1/6], 2 is retained! Complete prefix [1, 4] (need to cancel only p=3? No, 3 is in Z[1/6]!).
    #     So EVERY term n in {1, 2, 3, 4} is ALREADY in Z[1/6], and for n=5 (prime 5),
    #     find a concrete positive Z[1/6]-group for Li_3(2/3) containing n=5!
    for n in range(1, 256):
        val2 = n - 3 * v2(n)
        if n == 4:
            assert val2 == -2
        else:
            assert val2 >= -1
        checks += 1

    # Construct explicit Z[1/6] group containing n=5 for Li_3(2/3):
    # Term n is 2^n / (n^3 * 3^n). For n = 5*m (5 nmid m), 5^3 * term = 2^(5m) / (m^3 * 3^(5m)) mod 125.
    # Use {2, 3}-smooth multiples m = 2^a * 3^b (unit mod 5, introduces zero new primes outside {2, 3}!)
    # and Cauchy-Davenport mod 125 (124 units suffice — find a compact subset via DP mod 125!).
    def li_term(n: int, u_num: int, b_rad: int, s_ord: int) -> Fraction:
        return Fraction(ipow(u_num, n), ipow(n, s_ord) * ipow(b_rad, n))

    mod125 = 125
    r5_1 = (pow(2, 5, mod125) * pow(pow(3, 5, mod125), -1, mod125)) % mod125
    targ125 = (-r5_1) % mod125
    parent125: dict[int, tuple[int, int] | None] = {0: None}
    for m in smooth23:
        if m == 1:
            continue
        if m % 5 == 0:
            continue
        n = 5 * m
        r = (pow(2, n, mod125) * pow(ipow(m, 3) * pow(3, n, mod125), -1, mod125)) % mod125
        for prev in list(parent125):
            nxt = (prev + r) % mod125
            if nxt not in parent125:
                parent125[nxt] = (prev, n)
        if targ125 in parent125:
            break
    assert targ125 in parent125
    G_li3 = [5]
    cur = targ125
    while cur != 0:
        prev_st = parent125[cur]
        assert prev_st is not None
        prev, n = prev_st
        G_li3.append(n)
        cur = prev
    G_li3.sort()
    assert G_li3 == [5, 10, 30, 90]
    s_li3 = sum(li_term(n, 2, 3, 3) for n in G_li3)
    assert strip_primes(s_li3.denominator, (2, 3)) == 1
    assert s_li3.denominator == ipow(3, 96)
    checks += 4

    # (ii) Li_4(3/4) = sum 3^n / (n^4 * 4^n):
    #      In Z[1/2], 3-adic valuation is n - 4*v3(n): n=3 gives -1 (UNIQUE 3-POLE!), all other n >= 0!
    for n in range(1, 256):
        val3 = n - 4 * vp(n, 3)
        if n == 3:
            assert val3 == -1
        else:
            assert val3 >= 0
        checks += 1
    # In Z[1/6], n=1,2,3,4 are already in Z[1/6]! Verify exact Fraction sum of {1,2,3,4} has den 2^16 * 3.
    s_li4_prefix = sum(li_term(n, 3, 4, 4) for n in [1, 2, 3, 4])
    assert strip_primes(s_li4_prefix.denominator, (2, 3)) == 1
    assert s_li4_prefix.denominator == (1 << 16) * 3
    checks += 2

    return checks, {
        "ring_results": ring_results,
        "G_li3": G_li3,
        "G_li3_len": len(G_li3),
        "G_li3_max": max(G_li3),
    }


# ---------------------------------------------------------------------------
# S5: Track C5 — Crucial Template-Match Obstruction Replay
# ---------------------------------------------------------------------------

def verify_s5(ring_results: dict) -> tuple[int, dict]:
    checks = 0
    obstruction_table = []
    # For S = {2, 3} and S = {2, 5}, take the finite union U_F of all groups meeting [1, N_0]
    # for N_0 in {8, 16, 32, 64}. Compute exact Fraction W_F = sum_{n in U_F} a_n:
    # Check Obstruction I (R_F vs absolute-shifted-real-error ceiling t_max = N_0 + ceil_log2(N_0 + 1)).
    for label, p_prot in [("Z[1/6]", 3), ("Z[1/10]", 5)]:
        groups = [grp for _, grp in ring_results[label]["groups"]]
        for N0 in [8, 16, 32, 64]:
            union_U = sorted(set(n for grp in groups if min(grp) <= N0 for n in grp))
            # Find maximal contiguous covered prefix N0_eff
            N0_eff = 0
            u_set = set(union_U)
            while (N0_eff + 1) in u_set:
                N0_eff += 1
            assert N0_eff >= N0
            t_max = N0_eff + ceil_log2(N0_eff + 1)
            M_F = max(union_U)
            W_F = sum_ln2_group(union_U)
            # Confirm W_F in Z[1/{2, p_prot}]
            assert strip_primes(odd_part(W_F.denominator), (p_prot,)) == 1
            R_F = v2(W_F.denominator)
            e_F = vp(W_F.denominator, p_prot)
            per_F = mult_order(2, ipow(p_prot, e_F)) if e_F > 0 else 1
            # Obstruction I: R_F > t_max! (periodic p-orbit starts STRICTLY AFTER absolute-error window ends!)
            assert R_F > t_max
            obstruction_table.append((label, N0, N0_eff, t_max, M_F, R_F, e_F, per_F))
            checks += 2

    # Verify circle-vs-real-lift counterexample for Obstruction I:
    # For U_F = {1} (W_F = 1/2, N_0 = 1, t_max = 2), at shift n = 4 we have 16*(ln 2 - 1/2) in (3, 31/10),
    # so the circle distance ||16*(ln 2 - 1/2)|| < 1/10 even though 4 > t_max!
    s_40 = sum_ln2_group(range(1, 41))
    tail_40 = Fraction(1, 41 << 40)
    lo_shift4 = 16 * (s_40 - Fraction(1, 2))
    hi_shift4 = 16 * (s_40 + tail_40 - Fraction(1, 2))
    assert Fraction(3, 1) < lo_shift4 and hi_shift4 < Fraction(31, 10)
    checks += 2

    # Verify Obstruction IV: exact unprotected-prime conservation at chronological cutoffs N = 16, 32, 64, 128
    # for S = {2, 3} and S = {2, 5}!
    for label, S_odd in [("Z[1/6]", (3,)), ("Z[1/10]", (5,))]:
        groups = [grp for _, grp in ring_results[label]["groups"]]
        for N in [16, 32, 64, 128]:
            closed_indices = set()
            for grp in groups:
                if max(grp) <= N:
                    closed_indices.update(grp)
            unfin_indices = [n for n in range(1, N + 1) if n not in closed_indices]
            P_N = sum_ln2_group(range(1, N + 1))
            U_N = sum_ln2_group(unfin_indices)
            # Exact conservation outside {2} U S_odd:
            den_P_out = strip_primes(odd_part(P_N.denominator), S_odd)
            den_U_out = strip_primes(odd_part(U_N.denominator), S_odd)
            assert den_P_out == den_U_out
            # Check every prime p in (N/2, N] outside S_odd divides den_U_out:
            for q_pr in odd_primes_up_to(N):
                if q_pr > N // 2 and q_pr not in S_odd:
                    assert den_U_out % q_pr == 0
                    checks += 1
            checks += 1

    # Hypothetical full-retention period check for Obstruction II: setting e = floor(log_3(2519)) = 7
    # checks ord_{3^7}(2) = 1458 > t_max(256) = 265 (this tests the period formula under hypothetical
    # full retention at M = 2519; it does NOT compute depth 7 for the greedy union at M = 2519).
    e_hyp_3 = 7
    assert ipow(3, e_hyp_3) <= 2519 < ipow(3, e_hyp_3 + 1)
    ord_3_7 = mult_order(2, ipow(3, e_hyp_3))
    assert ord_3_7 == 2 * ipow(3, 6) == 1458
    assert ord_3_7 > 256 + ceil_log2(257)
    checks += 3

    # Finite arithmetic comparisons against the external Marcovecchio bound mu(ln 2) < 3.57455391
    # (the proof of mu(ln 2) < 3.57455391 is external; this checks p > p - 1 > 35746/10000 for 5 <= p < 100):
    for p in odd_primes_up_to(100):
        if p >= 5:
            assert Fraction(p, 1) > Fraction(35746, 10000)
            assert Fraction(p - 1, 1) > Fraction(35746, 10000)
            checks += 1

    return checks, {"obstruction_table": obstruction_table}


# ---------------------------------------------------------------------------
# S6: Track C6 — Partition Trade-Off Verifications
# ---------------------------------------------------------------------------

def verify_s6(ring_results: dict, stages_info: list) -> tuple[int, dict]:
    checks = 0
    # 6a. Exact Deadline x Group-Size counting inequality (Theorem 4.1)
    # For N in {256, 1024, 4096} and fixed group-size cap r in {2, 3, 4}:
    # Compute exact lower bound on k = floor(M_N / Y) where Y = N - N // max(1, floor(0.7 * log2 N)):
    tradeoff_k_table = []
    all_primes_4096 = odd_primes_up_to(4096)
    for N in [256, 1024, 4096]:
        # Choose Y = floor(N - N / (floor_log2(N)))
        Y = N - N // floor_log2(N)
        P_band = [p for p in all_primes_4096 if Y < p <= N]
        band_cnt = len(P_band)
        # Upper bound on prime factors > Y of num(c_S) for |S| <= r, S subset [1, k]:
        # num(c_S) < 2^k * k^r, so number of prime factors > Y is at most floor(log_Y(2^k * k^r))
        for r_cap in [2, 3, 4]:
            # Find least k >= 2 such that (sum_{j=0}^{r_cap-1} C(k-1, j)) * max_div >= band_cnt
            k = 2
            while True:
                if k >= Y:
                    break
                subsets_cnt = sum(binom_int(k - 1, j) for j in range(r_cap))
                # max_div: largest d such that Y^d < 2^k * k^r_cap
                rhs_val = (1 << k) * ipow(k, r_cap)
                d = 0
                y_pow = 1
                while y_pow * Y < rhs_val:
                    y_pow *= Y
                    d += 1
                if subsets_cnt * d >= band_cnt:
                    break
                k += 1
            M_lb = min(Y * Y, Y * k)
            tradeoff_k_table.append((N, Y, band_cnt, r_cap, k, M_lb))
            checks += 1
        # Verify monotonicity: smaller r_cap forces larger k!
        k_r2, k_r3, k_r4 = [row[4] for row in tradeoff_k_table[-3:]]
        assert k_r2 >= k_r3 >= k_r4
        checks += 1

    # 6b. Verify Group-Size x Open-Groups trade-off: Omega(N) * max_{open} |G| >= pi(N) - pi(N/2)
    # and Group-Size x Overlap-Multiplicity mu(t_N) * K_N on Z[1/2] greedy partition!
    z2_groups = [grp for _, grp in ring_results["Z[1/2]"]["groups"]]
    # Precompute exact [alpha_G, R_G] for all groups with max G <= 500 (exact Fraction!)
    z2_supports = []
    for grp in z2_groups:
        if max(grp) <= 500:
            val = sum_ln2_group(grp)
            a_g, r_g, _ = exact_alpha_R(val)
            z2_supports.append((grp, a_g, r_g))
    for N in [16, 32, 64, 128, 256]:
        open_gs = [grp for grp in z2_groups if min(grp) <= N < max(grp)]
        omega_N = len(open_gs)
        max_open_sz = max(len(grp) for grp in open_gs)
        top_primes = len([p for p in odd_primes_up_to(N) if p > N // 2])
        assert omega_N * max_open_sz >= top_primes
        if N <= 64:
            t_N = N + floor_log2(N) + 1
            mu_tN = sum(1 for _, a_g, r_g in z2_supports if a_g <= t_N <= r_g)
            K_N = max(len(grp) for grp in z2_groups if min(grp) <= N)
            assert mu_tN * K_N >= top_primes
            checks += 1
        checks += 1

    # 6c. Exact integer-floor accuracy floor(-log2 U_N) vs Unfinished Odd-Denominator Bit Length
    # vs Efficiency floor(-log2 U_N)/R(D_N) on Z[1/2] greedy partition for N in {16, 32, 64, 128, 256}:
    eff_census = []
    for N in [16, 32, 64, 128, 256]:
        closed_idx = set()
        for grp in z2_groups:
            if max(grp) <= N:
                closed_idx.update(grp)
        unfin_idx = [n for n in range(1, N + 1) if n not in closed_idx]
        D_N = sum_ln2_group(closed_idx)
        U_N = sum_ln2_group(unfin_idx)
        P_N = sum_ln2_group(range(1, N + 1))
        assert U_N > 0 and U_N >= atom_ln2(N)
        assert odd_part(D_N.denominator) == 1
        assert odd_part(U_N.denominator) == odd_part(P_N.denominator)
        R_DN = v2(D_N.denominator) if D_N > 0 else 0
        den_odd_bits = odd_part(U_N.denominator).bit_length()
        top_band_prod = 1
        for p in odd_primes_up_to(N):
            if p > N // 2:
                top_band_prod *= p
        assert odd_part(U_N.denominator) % top_band_prod == 0
        # Exact integer floor L_N_fl = floor(-log2(U_N)) (so 2^(-(L_N_fl+1)) < U_N <= 2^(-L_N_fl))
        # Using exact integer arithmetic: U_N = num/den, find L_N_fl with num * 2^L_N_fl <= den < num * 2^(L_N_fl+1)
        u_num, u_den = U_N.numerator, U_N.denominator
        L_N_fl = u_den.bit_length() - u_num.bit_length()
        if (u_num << L_N_fl) > u_den:
            L_N_fl -= 1
        assert (u_num << L_N_fl) <= u_den < (u_num << (L_N_fl + 1))
        eff_census.append((N, den_odd_bits, top_band_prod.bit_length(), L_N_fl, R_DN))
        checks += 4

    return checks, {
        "tradeoff_k_table": tradeoff_k_table,
        "eff_census": eff_census,
    }


def main() -> None:
    c0 = audit_source()
    print(f"[S0] Source AST audit passed ({c0} AST nodes verified: 0 floats, 0 '/', 0 '**', 0 math calls)")

    c1, r1 = verify_s1()
    print(f"[S1] Independent C1 bank & constant checks passed ({c1} exact checks)")
    print(f"     Chebyshev C=5 margin = {r1['margin_cheb_5']} (< -1/5); PNT C=4 margin = {r1['margin_pnt_4']} (< -1/5)")
    print(f"     Universal bank widths p<=29 (full, sentinel=p): {[(p, r1['w_full'][p]) for p in odd_primes_up_to(29)]}")
    print(f"     Universal bank widths p<=29 (odd,  sentinel=p): {[(p, r1['w_odd'][p]) for p in odd_primes_up_to(29)]}")

    c2, r2 = verify_s2()
    print(f"[S2] Track C4 preimage tower & R_G < M_G refutations passed ({c2} exact checks)")
    print(f"     im(f) count in [1,4096] = {r2['im_count_4096']}; disjoint-union density approx = {r2['dens_frac'].numerator * 10000 // r2['dens_frac'].denominator}/10000")
    for name, st in r2["witness_stats"].items():
        print(f"     {name:8s}: |G|={st[0]:2d}, M={st[1]:3d}, E={st[2]:3d}, R={st[3]:3d}, M-R={st[4]:2d}, k_deep={st[5]}, exact_bound={st[6]}")

    c3, r3 = verify_s3()
    print(f"[S3] Track C4 greedy-variant mu<=2/Omega<=2 partition & simple packet checks passed ({c3} exact checks)")
    for row in r3["stages_info"]:
        print(f"     Greedy Stage {row[0]}: X={row[1]:2d}, |G|={row[2]:2d}, min={row[3]:2d}, M={row[4]:3d}, E={row[5]:3d}, [alpha,R]=[{row[6]:2d},{row[7]:3d}], w={row[8]:3d}, pop={row[9]:3d}")
    print(f"     Exact prefix carries on cols 1..60: max C_t = {r3['max_carry_60']}, nonzero cols = {r3['nonzero_carries_60']}/60")
    print(
        f"     2-term dyadic groups in [1,200]: {r3['two_term_count']} nontrivial (d>1) + "
        f"{r3['pow2_pair_count']} power-of-2 = {r3['two_term_count'] + r3['pow2_pair_count']} total; "
        f"first 5 nontrivial = {[(g[0], g[1], g[2]) for g in r3['two_term_sample'][:5]]}"
    )

    c4, r4 = verify_s4()
    print(f"[S4] Track C5 selective Z[1/S] partitions & polylog rescue passed ({c4} exact checks)")
    for label, res in r4["ring_results"].items():
        m_str = " ".join(f"M_{X}={res['M_by_X'][X]}" for X in [4, 8, 16, 64, 256])
        print(f"     {label:7s}: sing={res['singletons']:2d}, helpers>256={res['helpers_gt_256']:3d} | {m_str}")
    print(f"     Li_3(2/3) Z[1/6] rescue for n=5: |G|={r4['G_li3_len']}, max G={r4['G_li3_max']}, G={r4['G_li3']}")

    c5, r5 = verify_s5(r4["ring_results"])
    print(f"[S5] Track C5 scoped template-match obstruction replay passed ({c5} exact checks)")
    for row in r5["obstruction_table"]:
        label, N0, N0_eff, t_max, M_F, R_F, e_F, per_F = row
        print(f"     {label:7s} N0={N0:2d} (eff={N0_eff:2d}): abs-err t_max={t_max:2d} < R_F={R_F:3d} (M_F={M_F:3d}), e_p={e_F}, ord={per_F}")

    c6, r6 = verify_s6(r4["ring_results"], r3["stages_info"])
    print(f"[S6] Track C6 trade-off limitations passed ({c6} exact checks)")
    for row in r6["tradeoff_k_table"]:
        N, Y, bc, rc, k, mlb = row
        print(f"     N={N:4d} (Y={Y:4d}, |P|={bc:3d}), cap r={rc}: k >= {k:3d}, M_N >= {mlb}")
    for row in r6["eff_census"]:
        N, dob, tbb, ln_fl, rdn = row
        print(f"     N={N:3d}: den_odd_bits={dob:3d} (top_band={tbb:3d}), floor(-log2 U_N)={ln_fl:2d}, R(D_N)={rdn:3d}")

    total = c0 + c1 + c2 + c3 + c4 + c5 + c6
    print(f"ALL CHECKS PASSED: {total} exact checks (0 floats, exit 0)")


if __name__ == "__main__":
    main()
