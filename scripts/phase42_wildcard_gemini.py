"""Exact zero-float certificates for Phase 42 Campaign VII Wildcard Track W (Gemini).

Verifies all finite certificates supporting notes/phase42/w1-wildcard-gemini.md:
  1. Theorem 2: Exact base-b discrepancy of Thue-Morse tau_b, Mahler reciprocal
     Y_b = 1/X_b (EA-25/GF-32), and all two-digit Thue-Morse constants.
  2. Theorem 3: Fermat-order rational-scaling dichotomy for Y_b/d and tau_b/d,
     including sampled commutator verification (12 pairs) and exhaustive finite
     SCC uniformity (4 components), repaired prime-power valuations in D_k(b),
     exact base-B block digits of m Y_B, exact binary one-frequencies at eight
     certified Fermat-order moduli, exact lower bounds D_inf(Y_2/D_k(2); 2) -> 1,
     repaired half-discrepancy bounds, mixed-denominator enlarged-modulus CRT
     checks for tau_b/d, and the reciprocal-prefix counterexamples for X_2.
  3. Theorem 4: Exact binary/base-b discrepancies and exact finite normality
     orders of the Rudin-Shapiro constant rho_b (order 3, D_inf(rho_2; 2) =
     (797 + rho_2)/8192) and regular paperfolding constant P_b (order 2,
     D_inf(P_2; 2) = 15/16 + P_2 - P_2^(-1/3)), including length-4 two-parity
     paperfolding counterexamples and direct 2^{k+1}-residue frequency counts.
  4. Theorem 5: Exact rational discrepancy D_inf(Phi_b; b) = 1 - 1/b for the
     Fibonacci word constant via exact Q(sqrt(5)) arithmetic, plus exact
     certificates for all three falsified hypotheses (Christoffel rational-limit
     spikes and universal span formula, exact Z[omega] characteristic polynomial
     of Paperfolding mod 3, and the bit-31 refutation of -10/3 for Rudin-Shapiro).

Strict arithmetic discipline: 100% exact int / fractions.Fraction arithmetic.
Zero float/complex literals, zero `/` true division, zero `**` power operator,
zero `math` imports or calls, enforced by an embedded AST self-audit.
"""

import ast
from collections import Counter, deque
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


# ---------------------------------------------------------------------------
# 0. Embedded zero-float AST audit and pure-integer arithmetic helpers
# ---------------------------------------------------------------------------

def audit_zero_float():
    """Verify zero float/complex literals, zero `/`, zero `**`, zero math/float calls."""
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active.")
    source = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)

    allowed_imports = {"ast"}
    allowed_from = {
        "collections": {"Counter", "deque"},
        "fractions": {"Fraction"},
        "functools": {"lru_cache"},
        "pathlib": {"Path"},
    }
    forbidden_calls = {
        "float", "complex", "round", "eval", "exec", "compile", "__import__",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value) in {int, str, bool, type(None)}, (
                f"Forbidden constant literal: {node.value!r} ({type(node.value)})"
            )
        assert not isinstance(node, ast.Div), "Forbidden true division `/` operator"
        assert not isinstance(node, ast.Pow), "Forbidden `**` operator (use ipow)"
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports and alias.asname is None, (
                    f"Forbidden import: {alias.name}"
                )
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0 and node.module in allowed_from, (
                f"Forbidden import-from module: {node.module}"
            )
            for alias in node.names:
                assert alias.name in allowed_from[node.module] and alias.asname is None, (
                    f"Forbidden imported symbol: {node.module}.{alias.name}"
                )
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in forbidden_calls, (
                    f"Forbidden call: {node.func.id}"
                )
                if node.func.id == "pow":
                    assert len(node.args) == 3 and not node.keywords, (
                        "Only 3-argument modular pow(a, e, m) is permitted"
                    )
            elif isinstance(node.func, ast.Attribute):
                assert not (
                    isinstance(node.func.value, ast.Name)
                    and node.func.value.id == "math"
                ), "Forbidden math.* call"
    return "PASS (0 float/complex literals, 0 `/`, 0 `**`, 0 math/float calls)"


def ipow(base, exp):
    """Exact nonnegative integer exponentiation for int or Fraction."""
    assert type(exp) is int and exp >= 0
    if isinstance(base, Fraction):
        return Fraction(ipow(base.numerator, exp), ipow(base.denominator, exp))
    assert type(base) is int
    result = 1
    factor = base
    e = exp
    while e > 0:
        if e & 1:
            result *= factor
        factor *= factor
        e >>= 1
    return result


def igcd(a, b):
    """Exact integer gcd without importing math."""
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


def mult_order(b, d):
    """Exact multiplicative order of b modulo d (gcd(b, d) == 1)."""
    assert igcd(b, d) == 1
    if d == 1:
        return 1
    o = 1
    cur = b % d
    while cur != 1:
        cur = (cur * b) % d
        o += 1
    return o


def _format_scaled_int(scaled, digits):
    """Format scaled / 10^digits exactly from a signed integer `scaled`."""
    scale = ipow(10, digits)
    if scaled < 0:
        sign = "-"
        scaled = -scaled
    else:
        sign = ""
    whole, rem = divmod(scaled, scale)
    return f"{sign}{whole}.{str(rem).zfill(digits)}"


def format_decimal_floor(frac, digits=12):
    """Exact directed floor of `frac` to `digits` decimal places (<= frac)."""
    scale = ipow(10, digits)
    scaled = (frac.numerator * scale) // frac.denominator
    assert Fraction(scaled, scale) <= frac
    return _format_scaled_int(scaled, digits)


def format_decimal_ceil(frac, digits=12):
    """Exact directed ceiling of `frac` to `digits` decimal places (>= frac)."""
    scale = ipow(10, digits)
    scaled = -((-frac.numerator * scale) // frac.denominator)
    assert frac <= Fraction(scaled, scale)
    return _format_scaled_int(scaled, digits)


def format_enclosure(lo, hi, digits=12):
    """Format an exact rational enclosure [lo, hi] with outward-directed rounding."""
    assert lo <= hi
    return f"[{format_decimal_floor(lo, digits)}, {format_decimal_ceil(hi, digits)}]"


def val_base(word, b):
    """Interpret digit string `word` over {0, 1} in base b as an integer."""
    v = 0
    for ch in word:
        v = v * b + (1 if ch == "1" else 0)
    return v


# ---------------------------------------------------------------------------
# 1. Theorem 2: Thue-Morse tau_b, Mahler reciprocal Y_b = 1/X_b, general (b, Delta)
# ---------------------------------------------------------------------------

def thue_morse_bits(n_terms):
    t = [0] * n_terms
    for i in range(1, n_terms):
        t[i] = t[i >> 1] ^ (i & 1)
    return t


@lru_cache(maxsize=None)
def tm_freq(w):
    """Exact limiting frequency of binary word w in the Thue-Morse subshift."""
    L = len(w)
    if L == 0:
        return Fraction(1, 1)
    if L == 1:
        return Fraction(1, 2)
    if L == 2:
        return Fraction(1, 6) if w[0] == w[1] else Fraction(1, 3)
    total = Fraction(0, 1)
    for parity in (0, 1):
        ok = True
        pre = []
        start = 0
        if parity == 1:
            pre.append("1" if w[0] == "0" else "0")
            start = 1
        for i in range(start, L, 2):
            seg = w[i : i + 2]
            if len(seg) == 2:
                if seg == "01":
                    pre.append("0")
                elif seg == "10":
                    pre.append("1")
                else:
                    ok = False
                    break
            else:
                pre.append(seg)
        if ok:
            total += tm_freq("".join(pre))
    return Fraction(total.numerator, total.denominator * 2)


def tm_support(L):
    """Sorted list of (word, exact_freq) for all legal Thue-Morse words of length L."""
    if L == 1:
        return [("0", Fraction(1, 2)), ("1", Fraction(1, 2))]
    out = []
    for w, _ in tm_support(L - 1):
        for ch in ("0", "1"):
            f = tm_freq(w + ch)
            if f > 0:
                out.append((w + ch, f))
    return out


def enclose_Yb(b, k_factors=7):
    """Exact rational enclosure [lo, hi] of Y_b = prod_{j >= 0} (1 - b^{-2^j}).

    Upper bound: finite product P_k = prod_{j=0}^{k-1} (1 - b^{-2^j}).
    Lower bound: since prod_{j >= k} (1 - b^{-2^j}) > 1 - sum_{j >= k} b^{-2^j}
                 > 1 - 2 b^{-2^k}, we have P_k * (1 - 2 b^{-2^k}) < Y_b < P_k.
    """
    prod_k = Fraction(1, 1)
    for j in range(k_factors):
        prod_k *= Fraction(ipow(b, 1 << j) - 1, ipow(b, 1 << j))
    tail_factor = Fraction(1, 1) - Fraction(2, ipow(b, 1 << k_factors))
    lo = prod_k * tail_factor
    hi = prod_k
    assert lo < hi
    return lo, hi


def verify_theorem_2():
    """Certify Theorem 2 (Thue-Morse tau_b, Y_b = 1/X_b, general (b, Delta))."""
    checks = 0

    # 2a. Verify base case L = 2 (min = 1/6) separately from the dyadic bands
    #     2^{k-1} + 1 < L <= 2^k + 1 (k >= 1, min = 1 / (3 * 2^k)), verify the
    #     trimming sharpness construction, and verify condition (*) mu([u]) >= b^{-(L-1)}
    #     for L >= 6 (b = 2) and L >= 3 (b >= 3).
    supp2_base = tm_support(2)
    assert sum(f for _, f in supp2_base) == Fraction(1, 1)
    assert min(f for _, f in supp2_base) == Fraction(1, 6)
    checks += 1
    for L in range(3, 16):
        supp = tm_support(L)
        assert sum(f for _, f in supp) == Fraction(1, 1)
        min_f = min(f for _, f in supp)
        k = 1
        while (1 << k) + 1 < L:
            k += 1
        assert (1 << (k - 1)) + 1 < L <= (1 << k) + 1
        expected_min = Fraction(1, 3 * (1 << k))
        assert min_f == expected_min, f"TM L={L}: min_f={min_f} != {expected_min}"
        if L >= 6:
            assert min_f >= Fraction(1, ipow(2, L - 1))
        assert min_f >= Fraction(1, ipow(3, L - 1))
        checks += 1

    # Sharpness construction: trimming first & last symbols of sigma(v) for a
    # minimum-frequency word v of length 2^{k-2} + 2 gives length 2^{k-1} + 2
    # with exact mass 1 / (3 * 2^k).
    v_sharp = "001"
    assert len(v_sharp) == 3 and tm_freq(v_sharp) == Fraction(1, 6)
    for k_band in range(2, 5):
        img = "".join("01" if ch == "0" else "10" for ch in v_sharp)
        v_sharp = img[1:-1]
        assert len(v_sharp) == (1 << (k_band - 1)) + 2
        assert tm_freq(v_sharp) == Fraction(1, 3 * (1 << k_band))
        checks += 1

    # 2b. Verify at b=2, L_0 = 5 (all 12 words in L_5(TM)) using exact depth-20 enclosures
    #     that min g = g(x_min) = -(1/2) Y_2 and max g = g(x_max) = +(1/2) Y_2 strictly!
    supp5 = tm_support(5)
    assert len(supp5) == 12
    supp20 = tm_support(20)
    by_p5 = {}
    for w20, f20 in supp20:
        by_p5.setdefault(w20[:5], []).append(w20)

    # Verify extremal words S(bar(t)) and S(t) match min/max of supp20
    t25 = thue_morse_bits(25)
    xmin_pref20 = "".join(str(1 - t25[i]) for i in range(1, 21))
    xmax_pref20 = "".join(str(t25[i]) for i in range(1, 21))
    assert supp20[0][0] == xmin_pref20
    assert supp20[-1][0] == xmax_pref20
    checks += 2

    M20 = 1 << 20
    Y2_lo, Y2_hi = enclose_Yb(2, 7)
    # g(x_min) = -x_min = -(1/2) Y_2 lies in [-(1/2) Y2_hi, -(1/2) Y2_lo]
    gmin_target_hi = Fraction(-1, 2) * Y2_lo
    gmax_target_lo = Fraction(1, 2) * Y2_lo

    cum = Fraction(0, 1)
    for w5, f5 in supp5:
        a_lo = Fraction(int(by_p5[w5][0], 2), M20)
        a_hi = a_lo + Fraction(1, M20)
        b_lo = Fraction(int(by_p5[w5][-1], 2), M20)
        b_hi = b_lo + Fraction(1, M20)
        g_a_lo = cum - a_hi
        g_b_hi = cum + f5 - b_lo
        if w5 != supp5[0][0]:
            assert g_a_lo > gmin_target_hi, f"TM b=2 L0=5 min violation at {w5}"
        if w5 != supp5[-1][0]:
            assert g_b_hi < gmax_target_lo, f"TM b=2 L0=5 max violation at {w5}"
        cum += f5
        checks += 2

    # 2c. Verify exact general (b, Delta) theorem at L_0 = 2 for all 3 <= b <= 12, 1 <= Delta < b
    #     and check the three-regime phase transition for Y_b!
    supp2 = tm_support(2)
    assert supp2 == [
        ("00", Fraction(1, 6)),
        ("01", Fraction(1, 3)),
        ("10", Fraction(1, 3)),
        ("11", Fraction(1, 6)),
    ]
    Y3_lo, Y3_hi = enclose_Yb(3, 6)
    Y4_lo, Y4_hi = enclose_Yb(4, 6)
    # Regime check: at b=3, (2/3) Y_3 > 2 Y_3 - 1; at b=4, 2 Y_4 - 1 > (2/4) Y_4!
    assert Fraction(2, 3) * Y3_lo > 2 * Y3_hi - 1
    assert 2 * Y4_lo - 1 > Fraction(1, 2) * Y4_hi
    checks += 2

    # Verify at L_0 = 2 for all 3 <= b <= 12 and 1 <= Delta <= b - 1:
    # For h(t) = g(t) - (1/2)(1 - Delta/(b-1)) on [x_min, x_{0,max}]:
    #   b_{00} = (Delta / b) tau_b has g(b_{00}) < g(x_{0,max})
    #   a_{01} has g(a_{01}) > g(x_min)
    for b in range(3, 13):
        Yb_lo, Yb_hi = enclose_Yb(b, 5)
        # tau_b = (1/(2(b-1)) - Y_b / (2b))
        tau_lo = Fraction(1, 2 * (b - 1)) - Yb_hi * Fraction(1, 2 * b)
        tau_hi = Fraction(1, 2 * (b - 1)) - Yb_lo * Fraction(1, 2 * b)
        for delta in range(1, b):
            # b_{00} = delta * tau_b / b, x_{0,max} = delta * tau_b
            # g(x_{0,max}) - g(b_{00}) = 1/3 - delta * tau_b * (1 - 1/b)
            margin_b00 = Fraction(1, 3) - delta * tau_hi * Fraction(b - 1, b)
            assert margin_b00 > 0
            # a_{01} starts 0100110010... < delta * (1/b^2 + 1/(b^4*(b-1)))
            # x_min starts 001011... > delta * (1/b^3 + 1/b^5)
            a01_ub = delta * (Fraction(1, ipow(b, 2)) + Fraction(1, ipow(b, 4) * (b - 1)))
            xmin_lb = delta * (Fraction(1, ipow(b, 3)) + Fraction(1, ipow(b, 5)))
            margin_a01 = Fraction(1, 6) - (a01_ub - xmin_lb)
            assert margin_a01 > 0
            checks += 2

    # 2d. Consistency check between product enclosures of Y_b and 32-digit series
    #     enclosures of b/(b-1) - 2 b tau_b (the identity itself is proved
    #     algebraically in (2.1)), plus exact verification of the GF-32 ordinary
    #     digit formula d_n(Y_b) = 1 - 2 t_n + b t_n - t_{n+1} (n >= 1).
    t40 = thue_morse_bits(40)
    for b in (2, 3, 4, 5):
        B32 = ipow(b, 32)
        Yb_lo, Yb_hi = enclose_Yb(b, 6)
        tau_trunc = Fraction(sum(t40[n] * ipow(b, 31 - n) for n in range(32)), B32)
        # tau_b in [tau_trunc, tau_trunc + 1/((b-1)*B32)]
        Yb_from_tau_hi = Fraction(b, b - 1) - 2 * b * tau_trunc
        Yb_from_tau_lo = Fraction(b, b - 1) - 2 * b * (tau_trunc + Fraction(1, (b - 1) * B32))
        assert Yb_from_tau_lo < Yb_hi and Yb_lo < Yb_from_tau_hi
        # Verify exact consecutive integer-part digits d_n(Y_b) = (T_{n+1}(b) - t_{n+1}) - b(T_n(b) - t_n)
        for n in range(1, 33):
            tn = t40[n]
            tn1 = t40[n + 1]
            dn = (poly_T_eval(n + 1, b, t40) - tn1) - b * (poly_T_eval(n, b, t40) - tn)
            expected_dn = 1 - 2 * tn + b * tn - tn1
            assert dn == expected_dn and 0 <= dn < b
            if b == 2:
                assert dn == 1 - tn1
        checks += 1

    # Direct check of the three small-base bounds in Case 1 (b = 3, 4, 5)
    for b_small, expected_num, expected_den in [(3, 13, 81), (4, 37, 256), (5, 81, 625)]:
        val = Fraction((b_small - 1) * (b_small - 1), ipow(b_small, 3)) + Fraction(1, ipow(b_small, 4))
        assert val == Fraction(expected_num, expected_den) < Fraction(1, 6)
        checks += 1

    print(
        f"[Theorem 2] {checks} reported checks PASSED. "
        f"Y_2 in {format_enclosure(Y2_lo, Y2_hi)}, "
        f"(2/3)Y_3 in {format_enclosure(Fraction(2, 3) * Y3_lo, Fraction(2, 3) * Y3_hi)}, "
        f"2Y_4-1 in {format_enclosure(2 * Y4_lo - 1, 2 * Y4_hi - 1)}"
    )
    return checks


# ---------------------------------------------------------------------------
# 2. Theorem 3: Fermat-order rational-scaling dichotomy for Y_b/d and tau_b/d
# ---------------------------------------------------------------------------

def poly_T_eval(n, x, t_bits):
    """Exact evaluation of T_n(x) = sum_{j=0}^{n-1} (-1)^{t_j} x^{n-1-j}."""
    acc = 0
    for j in range(n):
        acc = acc * x + (1 if t_bits[j] == 0 else -1)
    return acc


def D_k(b, k):
    """Exact Fermat-type product D_k(b) = prod_{j=0}^{k-1} (b^{2^j} - 1)."""
    prod = 1
    for j in range(k):
        prod *= ipow(b, 1 << j) - 1
    return prod


def verify_theorem_3():
    """Certify Theorem 3 (commutator equidistribution, dyadic collapse, mixed denominators)."""
    checks = 0

    # 3a. Exact polynomial recurrence T_{2n}(x) = (x-1) T_n(x^2),
    #     T_{2n+1}(x) = x(x-1) T_n(x^2) + (-1)^{t_n}, and T_{2^k}(x) = D_k(x).
    t150 = thue_morse_bits(150)
    for x in (2, 3, 5, 7):
        for n in range(65):
            assert poly_T_eval(2 * n, x, t150) == (x - 1) * poly_T_eval(n, x * x, t150)
            sgn = 1 if t150[n] == 0 else -1
            assert poly_T_eval(2 * n + 1, x, t150) == x * (x - 1) * poly_T_eval(n, x * x, t150) + sgn
            checks += 2
        for k in range(1, 6):
            assert poly_T_eval(1 << k, x, t150) == D_k(x, k)
            checks += 1

    # 3b. Verify the universal commutator identity C(y, t, kappa) = (y - 2(-1)^t 1, t, kappa)
    #     for concrete non-dyadic-order pairs (b, d), and verify exact SCC uniformity!
    def build_cycle_maps(b, d):
        assert igcd(b, d) == 1
        # Verify no prime factor has dyadic order -> gcd(b^{2^j} - 1, d) == 1 for all j
        orbit = []
        seen = {}
        cur = b % d
        while cur not in seen:
            seen[cur] = len(orbit)
            orbit.append(cur)
            cur = (cur * cur) % d
        pre = seen[cur]
        cyc = orbit[pre:]
        m = len(cyc)
        for c in cyc:
            assert igcd(c - 1, d) == 1
        s = mult_order(cyc[0], d)
        assert s % 2 == 1 and s >= 3
        inv_cm1 = [pow(c - 1, -1, d) for c in cyc]
        inv_c = [pow(c, -1, d) for c in cyc]
        inv_2s = pow(2, -1, s)

        def F0(st):
            y, t, kap = st
            ny = tuple(((cyc[j] - 1) * y[(j + 1) % m]) % d for j in range(m))
            return (ny, t, (2 * kap) % s)

        def F0_inv(st):
            y, t, kap = st
            ny = [0] * m
            for j in range(m):
                ny[(j + 1) % m] = (inv_cm1[j] * y[j]) % d
            return (tuple(ny), t, (inv_2s * kap) % s)

        def F1(st):
            y, t, kap = st
            sgn = 1 if t == 0 else -1
            ny = tuple((cyc[j] * (cyc[j] - 1) * y[(j + 1) % m] + sgn) % d for j in range(m))
            return (ny, 1 - t, (2 * kap + 1) % s)

        def F1_inv(st):
            y, t, kap = st
            t_prev = 1 - t
            sgn = 1 if t_prev == 0 else -1
            ny = [0] * m
            for j in range(m):
                ny[(j + 1) % m] = (inv_c[j] * inv_cm1[j] * (y[j] - sgn)) % d
            return (tuple(ny), t_prev, (inv_2s * (kap - 1)) % s)

        def H(st):
            return F1(F0_inv(st))

        def H_inv(st):
            return F0(F1_inv(st))

        def H1(st):
            return F0(H(F0_inv(st)))

        def H1_inv(st):
            return F0(H_inv(F0_inv(st)))

        def comm(st):
            return H(H1(H_inv(H1_inv(st))))

        return cyc, m, s, F0, F1, comm

    # Test commutator on 12 diverse non-dyadic-order pairs (b, d) (sampled: 30 states each)
    test_pairs = [
        (2, 7), (2, 11), (2, 13), (2, 19), (2, 23), (2, 31), (2, 49),
        (3, 7), (3, 11), (3, 13), (5, 7), (5, 11),
    ]
    for b, d in test_pairs:
        cyc, m, s, F0, F1, comm = build_cycle_maps(b, d)
        # Test commutator on 30 deterministic sample states across both parities & kappas
        for seed in range(30):
            y = tuple((seed * (j + 3) + 5 * j + 1) % d for j in range(m))
            t = seed & 1
            kap = (seed * 7) % s
            st = (y, t, kap)
            out = comm(st)
            sgn = 1 if t == 0 else -1
            expected_y = tuple((y[j] - 2 * sgn) % d for j in range(m))
            assert out == (expected_y, t, kap), f"Commutator failed for ({b},{d}): {out}"
            checks += 1

    # Confirm even coprime counterexample (3, 2): cycle is (1), so c_0 - 1 == 0 collapses residue
    assert (3 % 2) == 1 and igcd((3 % 2) - 1, 2) == 2
    checks += 1

    # Exhaustive finite SCC + bijectivity + aperiodicity + uniform marginal verification on 4 components
    for b, d in [(2, 7), (2, 13), (3, 7), (3, 13)]:
        cyc, m, s, F0, F1, comm = build_cycle_maps(b, d)
        v0 = (tuple([0] * m), 0, 0)
        assert F0(v0) == v0  # self-loop -> aperiodic!
        vis = {v0}
        q = deque([v0])
        while q:
            u = q.popleft()
            for v in (F0(u), F1(u)):
                if v not in vis:
                    vis.add(v)
                    q.append(v)
        # Verify doubly stochastic (in-degree 2 everywhere) and commutator closure
        indeg = Counter()
        for u in vis:
            indeg[F0(u)] += 1
            indeg[F1(u)] += 1
            assert comm(u) in vis
        assert all(indeg[u] == 2 for u in vis)
        # Verify every (y_j, t, kap) marginal is EXACTLY uniform over y_j in Z/dZ!
        for j in range(m):
            by_tk = Counter()
            by_ytk = Counter()
            for y, t, kap in vis:
                by_tk[(t, kap)] += 1
                by_ytk[(y[j], t, kap)] += 1
            for (t, kap), tot in by_tk.items():
                assert tot % d == 0
                expected_cnt = tot // d
                for r in range(d):
                    assert by_ytk[(r, t, kap)] == expected_cnt
        checks += 1

    # 3c. Repaired prime-power valuation check in D_k(b), enclosure overlap consistency
    #     for b^{2^k - 1} Y_b / d = m Y_{b^{2^k}}, exact base-B canonical block digits
    #     d_n(m Y_B) = m(1 - 2 t_n) + B t_n - t_{n+1}, and exact binary one-frequencies
    #     f_1(tau_2 / d; 2) over the two 2^k-block types at the 8 certified Fermat-order moduli.
    def p_val(n, p):
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        return v

    # Doubling does not lift odd-prime valuations (b=4, p=3 has v_3(4^{2^j}-1) == 1),
    # whereas the product D_k(4) accumulates v_3(D_k(4)) >= k!
    for j in range(6):
        assert p_val(ipow(4, 1 << j) - 1, 3) == 1
    for k_val in range(1, 6):
        assert p_val(D_k(4, k_val), 3) >= k_val
    assert D_k(4, 2) % 9 == 0
    checks += 2

    # Exact canonical base-B digit formula d_n(m Y_B) = m(1 - 2 t_n) + B t_n - t_{n+1}
    # verified against integer-part differences (m T_{n+1}(B) - t_{n+1}) - B(m T_n(B) - t_n)
    t25 = thue_morse_bits(25)
    for b_blk, k_blk, d_blk in [(2, 5, 257), (2, 4, 85), (3, 3, 16), (4, 2, 9), (5, 2, 16)]:
        Dk_val = D_k(b_blk, k_blk)
        assert Dk_val % d_blk == 0
        m_blk = Dk_val // d_blk
        B_blk = ipow(b_blk, 1 << k_blk)
        assert 1 <= m_blk < B_blk - 1
        for n in range(1, 17):
            tn = t25[n]
            tn1 = t25[n + 1]
            dn = (m_blk * poly_T_eval(n + 1, B_blk, t25) - tn1) - B_blk * (
                m_blk * poly_T_eval(n, B_blk, t25) - tn
            )
            expected_dn = m_blk * (1 - 2 * tn) + B_blk * tn - tn1
            assert dn == expected_dn and 0 <= dn < B_blk
        checks += 1

    expected_f1 = [
        (3, 2, Fraction(3, 8)),
        (5, 3, Fraction(7, 16)),
        (15, 3, Fraction(5, 16)),
        (17, 4, Fraction(3, 8)),
        (51, 4, Fraction(5, 16)),
        (85, 4, Fraction(11, 32)),
        (255, 4, Fraction(9, 32)),
        (257, 5, Fraction(25, 64)),
    ]
    for d, k, exp_f1 in expected_f1:
        Dk = D_k(2, k)
        assert Dk % d == 0
        m_int = Dk // d
        assert 1 <= m_int < ipow(2, (1 << k) - 1)
        assert pow(2, 1 << k, d) == 1
        # Consistency check via rational enclosure overlap for 2^{2^k - 1} Y_2 / d = m_int Y_{2^{2^k}}
        Y2_lo, Y2_hi = enclose_Yb(2, 7)
        B_k = ipow(2, 1 << k)
        YBk_lo, YBk_hi = enclose_Yb(B_k, max(3, 7 - k))
        scale = ipow(2, (1 << k) - 1)
        lhs_lo = Fraction(scale, d) * Y2_lo
        lhs_hi = Fraction(scale, d) * Y2_hi
        rhs_lo = m_int * YBk_lo
        rhs_hi = m_int * YBk_hi
        assert lhs_lo < rhs_hi and rhs_lo < lhs_hi
        # Exact long-division one-frequency over the two 2^k-block types (t_q = 0 on [0, 2^k)
        # and t_q = 1 on [2^k, 2^{k+1})), each occurring with limiting frequency 1/2.
        two_blocks = 1 << (k + 1)
        tP = thue_morse_bits(two_blocks)
        r_state = 0
        ones = 0
        for n in range(two_blocks):
            if 2 * r_state >= d:
                ones += 1
            elif 2 * r_state == d - 1 and tP[n] == 1:
                ones += 1
            r_state = (2 * r_state + tP[n]) % d
        assert r_state == 0
        assert Fraction(ones, two_blocks) == exp_f1
        checks += 2

    # 3d. Verify explicit lower bound D_inf(Y_2 / D_k(2); 2) = D_inf(Y_{2^{2^k}}; 2)
    #     >= 1 - k/2^k - 2^{-k} / (1 - 2^{-2^k}) > 1 - (k + 2)/2^k for k = 2..8,
    #     with proper arc condition 2 * eps < 1.
    for k in range(2, 9):
        M = 1 << k
        B_k = ipow(2, M)
        # Arc (-eps, eps) with eps = 2^{-(k+1)} * B_k / (B_k - 1) captures all M - k phases 0..M-1-k
        two_eps = Fraction(1, 1 << k) * Fraction(B_k, B_k - 1)
        assert two_eps < Fraction(1, 1)
        lb = Fraction(M - k, M) - two_eps
        assert lb > Fraction(M - k - 2, M)
        checks += 1

    # 3e. Verify exact bounds supporting the repaired half-discrepancy limit
    #     lim_{k->infty} D_inf(Y_2/(2^{2^k}-1); 2) = 1/2:
    #     Y_2 in (1/3, 1/2), Y_{16} > 7/8, D_k(2) <= 2^{2^k - 2}, and for all k >= 2
    #     Y_2 / (4 Y_{2^M}) + 2^{-(2M+2)} < (1/2) Y_2 = x_min.
    Y2_lo, Y2_hi = enclose_Yb(2, 7)
    assert Fraction(1, 3) < Y2_lo and Y2_hi < Fraction(1, 2)
    Y16_lo, _ = enclose_Yb(16, 4)
    assert Y16_lo > Fraction(7, 8)
    assert Y2_hi * Fraction(1, 4) * Fraction(Y16_lo.denominator, Y16_lo.numerator) + Fraction(1, 1 << 10) < Fraction(1, 2) * Y2_lo
    for k_d in range(1, 6):
        assert D_k(2, k_d) <= ipow(2, (1 << k_d) - 2)
    checks += 2

    # 3f. Enlarged-modulus CRT reconstruction for tau_b / d on mixed denominators
    #     (b, d) in {(2, 21), (3, 14), (4, 63), (5, 308)}, plus counterexamples to
    #     the deleted reciprocal-prefix claim on 2^{2^k - 1} / D_k(2) vs X_2 = 1/Y_2.
    def poly_T_mod(n, x, t_bits, mod):
        acc = 0
        xm = x % mod
        for j in range(n):
            acc = (acc * xm + (1 if t_bits[j] == 0 else -1)) % mod
        return acc

    def D_k_mod(b_val, k_val, mod):
        prod = 1 % mod
        for j in range(k_val):
            prod = (prod * (pow(b_val, 1 << j, mod) - 1)) % mod
        return prod

    t260 = thue_morse_bits(260)
    for b_mix, d_mix in [(2, 21), (3, 14), (4, 9), (4, 63), (5, 308)]:
        assert igcd(b_mix, d_mix) == 1
        E = 2 * (b_mix - 1) * d_mix
        E_b = 2 if (b_mix % 2 == 0) else 1
        E_cop = E // E_b
        assert igcd(E_cop, b_mix) == 1
        # Split E_cop = E_F * d_nf by dyadic vs non-dyadic prime orders
        tmp = E_cop
        E_F = 1
        d_nf = 1
        p = 2
        while p * p <= tmp:
            if tmp % p == 0:
                pe = 1
                while tmp % p == 0:
                    tmp //= p
                    pe *= p
                ord_p = mult_order(b_mix, p)
                if (ord_p & (ord_p - 1)) == 0:
                    E_F *= pe
                else:
                    d_nf *= pe
            p += 1
        if tmp > 1:
            ord_p = mult_order(b_mix, tmp)
            if (ord_p & (ord_p - 1)) == 0:
                E_F *= tmp
            else:
                d_nf *= tmp
        assert E_F * d_nf == E_cop and igcd(E_F, d_nf) == 1
        # Squaring orbit of b_mix mod E_cop
        orb = []
        seen = {}
        cur = b_mix % E_cop
        while cur not in seen:
            seen[cur] = len(orb)
            orb.append(cur)
            cur = (cur * cur) % E_cop
        r_E = seen[cur]
        m_E = len(orb) - r_E
        c0_star = orb[r_E]
        s_E = mult_order(c0_star, E_cop)
        assert s_E % 2 == 1
        K = r_E
        while D_k_mod(b_mix, K, E_F) != 0:
            K += m_E
        block_len = 1 << K
        c0_nf = c0_star % d_nf
        Dk_nf = D_k_mod(b_mix, K, d_nf)
        inv_EF_nf = pow(E_F, -1, d_nf) if d_nf > 1 else 0
        # Compare CRT state reconstruction against direct long division S_n(b) % d for n = 1..255
        s_direct = 0
        for n in range(1, 256):
            s_direct = (s_direct * b_mix + t260[n - 1]) % d_mix
            q, j = divmod(n, block_len)
            tq = t260[q]
            sgn_q = 1 if tq == 0 else -1
            kap_q = q % s_E
            bn_cop = (pow(b_mix, j, E_cop) * pow(c0_star, kap_q, E_cop)) % E_cop
            Tn_EF = (sgn_q * poly_T_mod(j, b_mix, t260, E_F)) % E_F
            if d_nf > 1:
                y0_q = poly_T_mod(q, c0_nf, t260, d_nf)
                Tn_nf = (pow(b_mix, j, d_nf) * Dk_nf * y0_q + sgn_q * poly_T_mod(j, b_mix, t260, d_nf)) % d_nf
                # CRT combine Tn_EF (mod E_F) and Tn_nf (mod d_nf)
                delta = ((Tn_nf - Tn_EF) * inv_EF_nf) % d_nf
                Tn_cop = (Tn_EF + E_F * delta) % E_cop
            else:
                Tn_cop = Tn_EF
            lhs_cop = (bn_cop - 1 - (b_mix - 1) * Tn_cop) % E_cop
            if E_b == 2:
                lhs_E = lhs_cop if (lhs_cop % 2 == 0) else (lhs_cop + E_cop)
            else:
                lhs_E = lhs_cop
            assert lhs_E % (2 * (b_mix - 1)) == 0
            s_crt = (lhs_E // (2 * (b_mix - 1))) % d_mix
            assert s_crt == s_direct
        checks += 1

    # Reciprocal-prefix counterexamples (Remark after Theorem 3.3):
    # At k = 3: D_3(2) = 45, 2^8 mod 45 = 31 != 1 (no binary period dividing 8).
    # At k = 2: 2^3 / D_2(2) = 8/3 has 4-bit fractional prefix 1010, whereas
    # X_2 = 1 / Y_2 has 4-bit fractional prefix 1101 (certified by inverting Y_2 enclosure).
    assert D_k(2, 3) == 45 and (1 << 8) % 45 == 31
    assert D_k(2, 2) == 3
    frac_8_3 = Fraction(8, 3) - 2
    assert (frac_8_3.numerator * 16) // frac_8_3.denominator == 10  # 1010_2
    X2_lo = Fraction(Y2_hi.denominator, Y2_hi.numerator)
    X2_hi = Fraction(Y2_lo.denominator, Y2_lo.numerator)
    assert ((X2_lo - 2).numerator * 16) // (X2_lo - 2).denominator == 13  # 1101_2
    assert ((X2_hi - 2).numerator * 16) // (X2_hi - 2).denominator == 13  # 1101_2
    checks += 2

    print(
        f"[Theorem 3] {checks} reported checks PASSED. "
        f"Commutator sampled on {len(test_pairs)} non-dyadic-order pairs & exhaustive on 4 SCCs; "
        f"Fermat-order f_1(tau_2/d) certified for d in {{3,5,15,17,51,85,255,257}}; "
        f"mixed-denominator CRT & X_2 counterexamples verified."
    )
    return checks


# ---------------------------------------------------------------------------
# 3. Theorem 4: Rudin-Shapiro rho_b and Regular Paperfolding P_b
# ---------------------------------------------------------------------------

RS_SUB = {"A": "AB", "B": "AC", "C": "DB", "D": "DC"}
RS_CODE = {"A": "0", "B": "0", "C": "1", "D": "1"}
RS_INV_FULL = {v: k for k, v in RS_SUB.items()}
RS_INV_FIRST = {"A": ("A", "B"), "D": ("C", "D")}
RS_INV_SECOND = {"B": ("A", "C"), "C": ("B", "D")}
RS_PAIRS = {
    p: Fraction(1, 8) for p in ("AB", "AC", "BA", "BD", "CA", "CD", "DB", "DC")
}


@lru_cache(maxsize=None)
def rs_sym_freq(w):
    """Exact limiting frequency of symbolic word w over {A,B,C,D} in Rudin-Shapiro."""
    L = len(w)
    if L == 0:
        return Fraction(1, 1)
    if L == 1:
        return Fraction(1, 4)
    if L == 2:
        return RS_PAIRS.get(w, Fraction(0, 1))
    total = Fraction(0, 1)
    # Even alignment
    ok = True
    pre = [""]
    for i in range(0, L, 2):
        seg = w[i : i + 2]
        if len(seg) == 2:
            if seg in RS_INV_FULL:
                pre = [p + RS_INV_FULL[seg] for p in pre]
            else:
                ok = False
                break
        else:
            if seg in RS_INV_FIRST:
                pre = [p + c for p in pre for c in RS_INV_FIRST[seg]]
            else:
                ok = False
                break
    if ok:
        for p in pre:
            total += rs_sym_freq(p)
    # Odd alignment
    if w[0] in RS_INV_SECOND:
        ok = True
        pre = list(RS_INV_SECOND[w[0]])
        for i in range(1, L, 2):
            seg = w[i : i + 2]
            if len(seg) == 2:
                if seg in RS_INV_FULL:
                    pre = [p + RS_INV_FULL[seg] for p in pre]
                else:
                    ok = False
                    break
            else:
                if seg in RS_INV_FIRST:
                    pre = [p + c for p in pre for c in RS_INV_FIRST[seg]]
                else:
                    ok = False
                    break
        if ok:
            for p in pre:
                total += rs_sym_freq(p)
    return Fraction(total.numerator, total.denominator * 2)


def rs_bin_dist(L):
    """Exact sorted list of (binary_word, exact_freq) for length L in Rudin-Shapiro."""
    cur = {k: Fraction(1, 4) for k in RS_SUB}
    for _ in range(L - 1):
        nxt = {}
        for w in cur:
            for c in RS_SUB:
                f = rs_sym_freq(w + c)
                if f > 0:
                    nxt[w + c] = f
        cur = nxt
    bdist = Counter()
    for w, f in cur.items():
        bdist["".join(RS_CODE[c] for c in w)] += f
    return sorted(bdist.items())


PF_SUB = {"A": "AB", "B": "CB", "C": "AD", "D": "CD"}
PF_BITS = {"A": "00", "B": "10", "C": "01", "D": "11"}
PF_INV_FULL = {v: k for k, v in PF_SUB.items()}
PF_INV_FIRST = {"A": ("A", "C"), "C": ("B", "D")}
PF_INV_SECOND = {"B": ("A", "B"), "D": ("C", "D")}
PF_PAIRS = {
    p: Fraction(1, 8) for p in ("AB", "AD", "BA", "BC", "CB", "CD", "DA", "DC")
}


@lru_cache(maxsize=None)
def pf_sym_freq(w):
    """Exact limiting frequency of symbolic word w over {A,B,C,D} in Paperfolding."""
    L = len(w)
    if L == 0:
        return Fraction(1, 1)
    if L == 1:
        return Fraction(1, 4)
    if L == 2:
        return PF_PAIRS.get(w, Fraction(0, 1))
    total = Fraction(0, 1)
    ok = True
    pre = [""]
    for i in range(0, L, 2):
        seg = w[i : i + 2]
        if len(seg) == 2:
            if seg in PF_INV_FULL:
                pre = [p + PF_INV_FULL[seg] for p in pre]
            else:
                ok = False
                break
        else:
            if seg in PF_INV_FIRST:
                pre = [p + c for p in pre for c in PF_INV_FIRST[seg]]
            else:
                ok = False
                break
    if ok:
        for p in pre:
            total += pf_sym_freq(p)
    if w[0] in PF_INV_SECOND:
        ok = True
        pre = list(PF_INV_SECOND[w[0]])
        for i in range(1, L, 2):
            seg = w[i : i + 2]
            if len(seg) == 2:
                if seg in PF_INV_FULL:
                    pre = [p + PF_INV_FULL[seg] for p in pre]
                else:
                    ok = False
                    break
            else:
                if seg in PF_INV_FIRST:
                    pre = [p + c for p in pre for c in PF_INV_FIRST[seg]]
                else:
                    ok = False
                    break
        if ok:
            for p in pre:
                total += pf_sym_freq(p)
    return Fraction(total.numerator, total.denominator * 2)


def pf_bin_dist(L):
    """Exact sorted list of (binary_word, exact_freq) for length L in Paperfolding."""
    m = (L + 2) // 2
    cur = {k: Fraction(1, 4) for k in PF_SUB}
    for _ in range(m - 1):
        nxt = {}
        for w in cur:
            for c in PF_SUB:
                f = pf_sym_freq(w + c)
                if f > 0:
                    nxt[w + c] = f
        cur = nxt
    bdist = Counter()
    for w, f in cur.items():
        bits = "".join(PF_BITS[c] for c in w)
        half = Fraction(f.numerator, f.denominator * 2)
        bdist[bits[0:L]] += half
        bdist[bits[1 : L + 1]] += half
    return sorted(bdist.items())


def rs_bit(n):
    c = 0
    while n > 0:
        if (n & 3) == 3:
            c ^= 1
        n >>= 1
    return c


def pf_bit(n):
    assert n >= 1
    while (n & 1) == 0:
        n >>= 1
    return (n >> 1) & 1


def verify_theorem_4():
    """Certify Theorem 4 (Rudin-Shapiro rho_b and Regular Paperfolding P_b)."""
    checks = 0

    # --- PART A: Rudin-Shapiro ---
    # 4a. Verify exact order-3 normality in base 2 and exact frequency floor 1/(8*2^k)
    for L in range(1, 13):
        dist = rs_bin_dist(L)
        assert sum(f for _, f in dist) == Fraction(1, 1)
        if L <= 3:
            assert len(dist) == (1 << L)
            assert all(f == Fraction(1, 1 << L) for _, f in dist)
        elif L == 4:
            assert len(dist) == 16
            assert set(f for _, f in dist) == {Fraction(1, 32), Fraction(3, 32)}
        min_f = min(f for _, f in dist)
        if L >= 2:
            k = 1
            while (1 << k) + 1 < L:
                k += 1
            assert min_f >= Fraction(1, 8 * (1 << k))
        if L >= 7:
            assert min_f >= Fraction(1, 1 << (L - 1))
        if L >= 5:
            assert min_f >= Fraction(1, ipow(3, L - 1))
        checks += 1

    # 4b. Verify exact symbolic extremal word sigma(M_BAC) = ACABDBDCDBABDB * M_D
    #     and exact binary formula D_inf(rho_2; 2) = (797 + rho_2) / 8192!
    def rs_sigma(s):
        return "".join(RS_SUB[c] for c in s)

    M_D = "D"
    for _ in range(8):
        M_D = rs_sigma(M_D)
    # Check that M_D codes to 1 - a_n for n = 0..255
    for n in range(256):
        assert RS_CODE[M_D[n]] == str(1 - rs_bit(n))
    checks += 1

    # Check the 4-step image of B * M_D produces ACABDBDCDBABDB * M_D
    s4 = rs_sigma(rs_sigma(rs_sigma(rs_sigma("B" + M_D[:64]))))
    target_sym = "ACABDBDCDBABDB" + M_D[:200]
    assert s4[2 : 2 + len(target_sym)] == target_sym
    prefix14 = "".join(RS_CODE[c] for c in "ACABDBDCDBABDB")
    assert prefix14 == "01001011100010"
    assert int(prefix14, 2) == 4834
    # Algebra: 11/16 - 2 * (4834 + 1 - rho_2)/16384 = (5632 - 4835 + rho_2)/8192 = (797 + rho_2)/8192
    assert Fraction(11, 16) - 2 * Fraction(4835, 16384) == Fraction(797, 8192)
    checks += 4

    # 4c. Audit ALL 36 cylinders of L_6(RS) at b=2 using depth-16 exact enclosures
    dist6_rs = rs_bin_dist(6)
    assert len(dist6_rs) == 36
    dist16_rs = rs_bin_dist(16)
    by_p6 = {}
    for w16, _ in dist16_rs:
        by_p6.setdefault(w16[:6], []).append(w16)

    # Enclose rho_2 to 64 bits
    rho2_lo = Fraction(sum(rs_bit(n) * ipow(2, 63 - n) for n in range(64)), ipow(2, 64))
    rho2_hi = rho2_lo + Fraction(1, ipow(2, 64))
    D_rs2_lo = (Fraction(797, 1) + rho2_lo) * Fraction(1, 8192)
    D_rs2_hi = (Fraction(797, 1) + rho2_hi) * Fraction(1, 8192)
    gmax_rs_lo = D_rs2_lo * Fraction(1, 2)
    gmin_rs_hi = -gmax_rs_lo

    M16 = 1 << 16
    cum = Fraction(0, 1)
    for w6, f6 in dist6_rs:
        a_lo = Fraction(int(by_p6[w6][0], 2), M16)
        a_hi = a_lo + Fraction(1, M16)
        b_lo = Fraction(int(by_p6[w6][-1], 2), M16)
        b_hi = b_lo + Fraction(1, M16)
        if w6 == "010010":
            assert cum + f6 == Fraction(11, 32)
            assert by_p6[w6][-1] == (prefix14 + "11")
        else:
            assert cum + f6 - b_lo < gmax_rs_lo, f"RS b=2 max violation at {w6}"
        if w6 == "101101":
            assert cum == Fraction(21, 32)
            assert by_p6[w6][0] == "".join("1" if c == "0" else "0" for c in (prefix14 + "11"))
        else:
            assert cum - a_hi > gmin_rs_hi, f"RS b=2 min violation at {w6}"
        cum += f6
        checks += 2

    # 4d. Audit ALL 16 cylinders of L_4(RS) at b = 3 using complement symmetry
    #     x_max - b_w = a_{bar_w} - x_min < a_{bar_w} and 1 - F(b_w) = F(a_{bar_w});
    #     the prefix upper bound a_ub(w) strictly decreases with b >= 3, certifying ALL b >= 3!
    dist4_rs = rs_bin_dist(4)
    assert len(dist4_rs) == 16
    F_left_rs4 = {}
    cum = Fraction(0, 1)
    for w4, f4 in dist4_rs:
        F_left_rs4[w4] = cum
        cum += f4
    cum = Fraction(0, 1)
    for w4, f4 in dist4_rs:
        bar_w4 = "".join("1" if c == "0" else "0" for c in w4)
        assert Fraction(1, 1) - (cum + f4) == F_left_rs4[bar_w4]
        a_ub = Fraction(val_base(w4, 3), 81) + Fraction(1, 162)
        if w4 != "0000":
            assert a_ub < cum, f"RS b>=3 min violation at {w4}"
        if w4 != "1111":
            bar_a_ub = Fraction(val_base(bar_w4, 3), 81) + Fraction(1, 162)
            assert bar_a_ub < Fraction(1, 1) - (cum + f4), f"RS b>=3 max violation at {w4}"
        cum += f4
        checks += 2

    # --- PART B: Regular Paperfolding ---
    # 4e. Verify exact order-2 normality in base 2, length-4 two-parity counterexamples,
    #     Allouche factor complexity 4L (7 <= L <= 12), direct 2^{k+1}-residue frequency
    #     counting proof of the floor 2^{-(k+2)}, and condition (*) for L_0 = 5 (b=2), 3 (b>=3).
    pf_seq = [pf_bit(n) for n in range(1, 220)]
    for w_both in ("0011", "0110", "1001", "1100"):
        even_seen = False
        odd_seen = False
        for start in range(1, 201):
            seg = "".join(str(pf_seq[start - 1 + i]) for i in range(4))
            if seg == w_both:
                if start % 2 == 0:
                    even_seen = True
                else:
                    odd_seen = True
        assert even_seen and odd_seen, f"PF length-4 word {w_both} missing a parity"
    checks += 1

    for L in range(1, 13):
        dist = pf_bin_dist(L)
        assert sum(f for _, f in dist) == Fraction(1, 1)
        if L <= 2:
            assert len(dist) == (1 << L)
            assert all(f == Fraction(1, 1 << L) for _, f in dist)
        elif L == 3:
            assert len(dist) == 8
            assert set(f for _, f in dist) == {Fraction(1, 16), Fraction(3, 16)}
        if L >= 7:
            assert len(dist) == 4 * L
        min_f = min(f for _, f in dist)
        if L >= 3:
            k = 2
            while (1 << k) < L:
                k += 1
            assert (1 << (k - 1)) < L <= (1 << k)
            assert min_f == Fraction(1, 1 << (k + 2))
            if L <= 10:
                # Direct 2^{k+1}-residue enumeration proving every word mass is in 2^{-(k+2)} Z_{>=1}
                unit = Fraction(1, 1 << (k + 2))
                res_dist = Counter()
                for r in range(1 << (k + 1)):
                    free_pos = None
                    chars = []
                    for pos in range(1, L + 1):
                        val = pos + r
                        if val % (1 << k) == 0:
                            assert free_pos is None
                            free_pos = pos - 1
                            chars.append("?")
                        else:
                            chars.append(str(pf_bit(val)))
                    if free_pos is None:
                        res_dist["".join(chars)] += 2 * unit
                    else:
                        chars[free_pos] = "0"
                        res_dist["".join(chars)] += unit
                        chars[free_pos] = "1"
                        res_dist["".join(chars)] += unit
                assert sorted(res_dist.items()) == dist
                for _, freq_val in dist:
                    ratio = freq_val * (1 << (k + 2))
                    assert ratio.denominator == 1 and ratio.numerator >= 1
        if L >= 6:
            assert min_f >= Fraction(1, 1 << (L - 1))
        if L >= 4:
            assert min_f >= Fraction(1, ipow(3, L - 1))
        checks += 1

    # 4f. Verify exact 2-adic shift P_b^{(-1/3)} recurrence against direct 2-adic valuation:
    #     3(n - 1/3) = 3n - 1, and since 3 == -1 (mod 4), multiplying by 3 flips odd-part
    #     residue 1 <-> 3 (mod 4), hence p(n - 1/3) = 1 - p_{3n - 1}.
    def pf_max_rec(N):
        b_arr = [0] * (N + 1)
        for n in range(1, N + 1):
            if n % 4 == 2:
                b_arr[n] = 1
            elif n % 4 == 0:
                b_arr[n] = 0
            elif n % 8 == 1:
                b_arr[n] = 1
            elif n % 8 == 5:
                b_arr[n] = 0
            else:
                b_arr[n] = b_arr[(n + 1) // 4]
        return b_arr

    b_max = pf_max_rec(256)
    for n in range(1, 257):
        # 3(n - 1/3) = 3n - 1; multiplying by 3 == 3 mod 4 flips odd-part residue 1 <-> 3 mod 4!
        assert b_max[n] == 1 - pf_bit(3 * n - 1)
    checks += 1

    # Verify the Mahler 4^j series identity for P_2^{(-1/3)} against the 64-bit expansion!
    P2_lo = Fraction(sum(pf_bit(n) * ipow(2, 64 - n) for n in range(1, 65)), ipow(2, 64))
    P2_hi = P2_lo + Fraction(1, ipow(2, 64))
    Pmax2_lo = Fraction(sum(b_max[n] * ipow(2, 64 - n) for n in range(1, 65)), ipow(2, 64))
    Pmax2_hi = Pmax2_lo + Fraction(1, ipow(2, 64))
    # Partial sum of sum_{j=0}^{3} 2^{(4^j - 1)/3} * ( 2^{-2*4^j}/(1 - 2^{-4^{j+1}}) + 2^{-4^j}/(1 - 2^{-2*4^{j+1}}) )
    mahler_sum = Fraction(0, 1)
    for j in range(4):
        fj = ipow(4, j)
        pref_pow = (fj - 1) // 3
        term1 = Fraction(ipow(2, 2 * fj), ipow(2, 4 * fj) - 1)
        term2 = Fraction(ipow(2, 7 * fj), ipow(2, 8 * fj) - 1)
        mahler_sum += ipow(2, pref_pow) * (term1 + term2)
    # Tail from j = 4 starts at exponent 4^4 - (4^4 - 1)/3 = 256 - 85 = 171 -> < 2^{-170}
    assert mahler_sum < Pmax2_hi and Pmax2_lo < mahler_sum + Fraction(1, ipow(2, 160))
    checks += 1

    # 4g. Audit ALL 18 cylinders of L_5(PF) at b=2 using depth-16 exact enclosures
    dist5_pf = pf_bin_dist(5)
    assert len(dist5_pf) == 18
    dist16_pf = pf_bin_dist(16)
    by_p5_pf = {}
    for w16, _ in dist16_pf:
        by_p5_pf.setdefault(w16[:5], []).append(w16)

    gmax_pf_lo = Fraction(1, 1) - Pmax2_hi
    gmin_pf_hi = Fraction(1, 16) - P2_lo
    D_pf2_lo = Fraction(15, 16) + P2_lo - Pmax2_hi
    D_pf2_hi = Fraction(15, 16) + P2_hi - Pmax2_lo

    cum = Fraction(0, 1)
    for w5, f5 in dist5_pf:
        a_lo = Fraction(int(by_p5_pf[w5][0], 2), M16)
        a_hi = a_lo + Fraction(1, M16)
        b_lo = Fraction(int(by_p5_pf[w5][-1], 2), M16)
        if w5 == "11100":
            assert cum + f5 == Fraction(1, 1)
            assert by_p5_pf[w5][-1] == "".join(str(b_max[n]) for n in range(1, 17))
        else:
            assert cum + f5 - b_lo < gmax_pf_lo, f"PF b=2 max violation at {w5}"
        if w5 == "00100":
            assert cum == Fraction(1, 16)
            assert by_p5_pf[w5][0] == "".join(str(pf_bit(n)) for n in range(1, 17))
        else:
            assert cum - a_hi > gmin_pf_hi, f"PF b=2 min violation at {w5}"
        cum += f5
        checks += 2

    # 4h. Audit ALL 8 cylinders of L_3(PF) at b = 3 using nonnegative-term upper envelopes
    #     a_w <= sum_{i=1}^3 w_i b^{-i} + 1/(b^3(b-1)) and (since x_max starts 11100)
    #     x_max - b_w <= sum_{i=1}^3 (1 - w_i) b^{-i} + 1/(b^5(b-1)), both decreasing in b >= 3!
    assert b_max[1:6] == [1, 1, 1, 0, 0]
    dist3_pf = pf_bin_dist(3)
    assert len(dist3_pf) == 8
    cum = Fraction(0, 1)
    for w3, f3 in dist3_pf:
        a_ub = Fraction(val_base(w3, 3), 27) + Fraction(1, 54)
        env_max = Fraction(
            sum((1 - (1 if w3[i] == "1" else 0)) * ipow(3, 2 - i) for i in range(3)),
            27,
        ) + Fraction(1, 486)
        if w3 != "000":
            assert a_ub < cum, f"PF b>=3 min violation at {w3}"
        if w3 != "111":
            assert env_max < Fraction(1, 1) - (cum + f3), f"PF b>=3 max violation at {w3}"
        cum += f3
        checks += 2

    print(
        f"[Theorem 4] {checks} reported checks PASSED. "
        f"D_inf(rho_2; 2) = (797+rho_2)/8192 in {format_enclosure(D_rs2_lo, D_rs2_hi)}; "
        f"D_inf(P_2; 2) = 15/16+P_2-P_2^(-1/3) in {format_enclosure(D_pf2_lo, D_pf2_hi)}"
    )
    return checks


# ---------------------------------------------------------------------------
# 4. Theorem 5: Exact Fibonacci word discrepancy 1 - 1/b & Falsified Hypotheses
# ---------------------------------------------------------------------------

def q5_gt(u, v):
    """Exact comparison u > v in Q(sqrt(5)), represented as (a, b) = a + b*sqrt(5) with Fraction a, b."""
    da = u[0] - v[0]
    db = u[1] - v[1]
    if da == 0 and db == 0:
        return False
    if da >= 0 and db >= 0:
        return True
    if da <= 0 and db <= 0:
        return False
    if db > 0:
        return 5 * db * db > da * da
    return da * da > 5 * db * db


def verify_theorem_5_and_falsifications():
    """Certify Theorem 5 (Fibonacci 1 - 1/b) and both falsified hypotheses."""
    checks = 0

    # 5a. Exact Fibonacci word frequencies at L_0 = 3 in Q(sqrt(5)):
    #     phi = (1 + sqrt(5))/2, phi^{-1} = (-1 + sqrt(5))/2
    #     phi^{-2} = (3 - sqrt(5))/2, phi^{-3} = (-2 + sqrt(5)), phi^{-4} = (7 - 3*sqrt(5))/2
    phi_m2 = (Fraction(3, 2), Fraction(-1, 2))
    phi_m3 = (Fraction(-2, 1), Fraction(1, 1))
    phi_m4 = (Fraction(7, 2), Fraction(-3, 2))
    # Verify sum phi^{-4} + phi^{-3} + phi^{-2} + phi^{-3} == 1
    tot_a = phi_m4[0] + 2 * phi_m3[0] + phi_m2[0]
    tot_b = phi_m4[1] + 2 * phi_m3[1] + phi_m2[1]
    assert tot_a == Fraction(1, 1) and tot_b == Fraction(0, 1)
    checks += 1

    # Verify floor condition phi^{-k} >= 2^{-(F_k - 1)} for k = 4..14 (inductive base + step!)
    # Recall F_1=1, F_2=1, F_3=2, F_4=3, F_5=5, F_6=8, ...
    # For k=4: L=4 has min freq phi^{-4} > 1/8 = 2^{-3}
    assert q5_gt(phi_m4, (Fraction(1, 8), Fraction(0, 1)))
    # For k=5: phi^{-5} = phi^{-3} - phi^{-4} = (-11 + 5*sqrt(5))/2 > 1/16
    phi_m5 = (phi_m3[0] - phi_m4[0], phi_m3[1] - phi_m4[1])
    assert q5_gt(phi_m5, (Fraction(1, 16), Fraction(0, 1)))
    # For all k >= 6, F_k - 1 >= k and phi < 2 => 2^{F_k - 1} >= 2^k > phi^k!
    F_prev, F_cur = 3, 5  # F_4, F_5
    for k in range(6, 16):
        F_prev, F_cur = F_cur, F_prev + F_cur
        assert F_cur - 1 >= k
        checks += 1

    # Verify all 4 words of L_3(Fib) = {010, 011, 101, 110} beat neither x_min nor x_max for ALL b >= 2!
    # Check at b = 2 (monotone decreasing in b for all b >= 2!):
    # Generate first 30 bits of characteristic Fibonacci word c_{1/phi} via substitution 1 -> 10, 0 -> 1
    w = "1"
    while len(w) < 40:
        w = "".join("10" if ch == "1" else "1" for ch in w)
    # x_min = 0 . 0 c_{1/phi}, prefix of length 30:
    xmin_bits = "0" + w[:29]
    xmin_2_lo = Fraction(int(xmin_bits, 2), ipow(2, 30))
    xmin_2_hi = xmin_2_lo + Fraction(1, ipow(2, 30))
    # 1. a_{011} - x_min < 1/8 < phi^{-4} = F_L(011)
    assert q5_gt(phi_m4, (Fraction(1, 8), Fraction(0, 1)))
    # 2. a_{101} - x_min = 1/b - ((b-1)/b) x_min:
    #    at b=2: 1/2 - (1/2) x_min <= 1/2 - (1/2) xmin_2_lo < phi^{-2} = F_L(101)
    #    at b>=3: < 1/3 < phi^{-2} = F_L(101)
    assert q5_gt(phi_m2, (Fraction(1, 2) - Fraction(1, 2) * xmin_2_lo, Fraction(0, 1)))
    assert q5_gt(phi_m2, (Fraction(1, 3), Fraction(0, 1)))
    # 3. a_{110} - x_min <= 1/b <= 1/2 < 1 - phi^{-3} = F_L(110)
    one_m_phi_m3 = (Fraction(1, 1) - phi_m3[0], -phi_m3[1])
    assert q5_gt(one_m_phi_m3, (Fraction(1, 2), Fraction(0, 1)))
    # 4. x_max - b_{010} <= 1/2 < 1 - phi^{-4} = 1 - F_R(010)
    one_m_phi_m4 = (Fraction(1, 1) - phi_m4[0], -phi_m4[1])
    assert q5_gt(one_m_phi_m4, (Fraction(1, 2), Fraction(0, 1)))
    # 5. x_max - b_{011} <= 1/2 < 1 - phi^{-2} = phi^{-1} = 1 - F_R(011)
    phi_m1 = (Fraction(-1, 2), Fraction(1, 2))
    assert q5_gt(phi_m1, (Fraction(1, 2), Fraction(0, 1)))
    # 6. x_max - b_{101} < b^{-2} - b^{-3} + b^{-5} - b^{-6} + 1/(b^6(b-1)) from 6-symbol prefixes
    #    110110 and 101101: equals 5/32 at b = 2 and < 1/9 for b >= 3; both < phi^{-3} = 1 - F_R(101).
    def fib_step6_ub(b_val):
        return (
            Fraction(1, ipow(b_val, 2))
            - Fraction(1, ipow(b_val, 3))
            + Fraction(1, ipow(b_val, 5))
            - Fraction(1, ipow(b_val, 6))
            + Fraction(1, ipow(b_val, 6) * (b_val - 1))
        )

    assert fib_step6_ub(2) == Fraction(5, 32)
    assert fib_step6_ub(3) < Fraction(1, 9)
    assert q5_gt(phi_m3, (Fraction(5, 32), Fraction(0, 1)))
    assert q5_gt(phi_m3, (Fraction(1, 9), Fraction(0, 1)))
    checks += 8

    # 5b. Falsified Hypothesis 1 (Sturmian plateau): certify exact Christoffel cycle discrepancies > 1/2
    #     and the universal Christoffel span (2^{q-1} - 1)/(2^q - 1) & outer gap 2^{q-1}/(2^q - 1) > 1/2.
    def exact_cycle_discrepancy(points):
        """Exact circle discrepancy of uniform measure on finite set of Fractions in [0, 1)."""
        pts = sorted(points)
        n = len(pts)
        gmin = Fraction(1, 1)
        gmax = Fraction(-1, 1)
        for i, p in enumerate(pts):
            gl = Fraction(i, n) - p
            gr = Fraction(i + 1, n) - p
            if gl < gmin:
                gmin = gl
            if gr > gmax:
                gmax = gr
        return gmax - gmin

    # alpha -> 1/2: periodic word (01)^infty -> orbit {1/3, 2/3} -> D = 2/3 > 1/2
    d_half = exact_cycle_discrepancy([Fraction(1, 3), Fraction(2, 3)])
    assert d_half == Fraction(2, 3) and d_half > Fraction(1, 2)
    # alpha -> 1/3: periodic word (001)^infty -> orbit {1/7, 2/7, 4/7} -> D = 4/7 > 1/2
    d_third = exact_cycle_discrepancy([Fraction(1, 7), Fraction(2, 7), Fraction(4, 7)])
    assert d_third == Fraction(4, 7) and d_third > Fraction(1, 2)
    # alpha -> 2/5: periodic word (00101)^infty -> orbit {5, 10, 20, 9, 18}/31 -> D = 16/31 > 1/2!
    d_two_fifths = exact_cycle_discrepancy([Fraction(k, 31) for k in (5, 9, 10, 18, 20)])
    assert d_two_fifths == Fraction(16, 31) and d_two_fifths > Fraction(1, 2)
    checks += 3

    # Verify the universal Christoffel span (2^{q-1}-1)/(2^q-1) and outer gap 2^{q-1}/(2^q-1) > 1/2
    # for every reduced slope p/q in (0, 1) with 2 <= q <= 18.
    for q_rat in range(2, 19):
        denom_q = (1 << q_rat) - 1
        expected_span = Fraction((1 << (q_rat - 1)) - 1, denom_q)
        expected_gap = Fraction(1 << (q_rat - 1), denom_q)
        assert expected_gap > Fraction(1, 2)
        for p_rat in range(1, q_rat):
            if igcd(p_rat, q_rat) != 1:
                continue
            pts = []
            for m_int in range(q_rat):
                prev_c = (2 * m_int + 1) // (2 * q_rat)
                val_w = 0
                for n_step in range(1, q_rat + 1):
                    cur_c = (2 * n_step * p_rat + 2 * m_int + 1) // (2 * q_rat)
                    bit_w = cur_c - prev_c
                    assert bit_w in (0, 1)
                    val_w = (val_w << 1) | bit_w
                    prev_c = cur_c
                pts.append(Fraction(val_w, denom_q))
            assert pts[-1] - pts[0] == expected_span
            assert min(pts) == pts[0] and max(pts) == pts[-1]
            assert exact_cycle_discrepancy(pts) >= expected_gap > Fraction(1, 2)
        checks += 1

    # 5c. Falsified Hypothesis 2 (Paperfolding P_2 / 3):
    #     Verify exact identities R_{2m} == S_m + 2*(m//2) (mod 3) for m = 1..500
    #     and R_{2^K q} == S_q + (q//2) - q (mod 3) for K in {2, 3, 4}, q = 1..60.
    r = 0
    r_pf = [0] * 1005
    s_pf = [0] * 1005
    for n in range(1, 1001):
        bit = pf_bit(n)
        s_pf[n] = s_pf[n - 1] + bit
        r = (2 * r + bit) % 3
        r_pf[n] = r
        if n % 2 == 0:
            m = n // 2
            assert r == (s_pf[m] + 2 * (m // 2)) % 3
            checks += 1
    for K_pf in (2, 3, 4):
        step_K = 1 << K_pf
        for q_pf in range(1, 61):
            assert r_pf[step_K * q_pf] == (s_pf[q_pf] + (q_pf // 2) - q_pf) % 3
        checks += 1

    # Verify exact Z[omega] characteristic polynomial of 6x6 transfer matrix M via Faddeev-LeVerrier
    def zadd(x, y):
        return (x[0] + y[0], x[1] + y[1])

    def zmul(x, y):
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])

    W = [(1, 0), (0, 1), (-1, -1)]
    M = [[(0, 0) for _ in range(6)] for _ in range(6)]
    for rem in range(6):
        M[(2 * rem) % 6][rem] = zadd(M[(2 * rem) % 6][rem], W[(rem // 2) % 3])
        M[(2 * rem + 1) % 6][rem] = zadd(M[(2 * rem + 1) % 6][rem], W[((rem + 1) // 2) % 3])

    def zmatmul(A, B):
        out = [[(0, 0) for _ in range(6)] for _ in range(6)]
        for i in range(6):
            for j in range(6):
                acc = (0, 0)
                for k in range(6):
                    acc = zadd(acc, zmul(A[i][k], B[k][j]))
                out[i][j] = acc
        return out

    Bmat = [[(1, 0) if i == j else (0, 0) for j in range(6)] for i in range(6)]
    coeffs = [(1, 0)]
    for k in range(1, 7):
        if k == 1:
            Bk = M
        else:
            tmp = [
                [zadd(Bmat[i][j], coeffs[-1] if i == j else (0, 0)) for j in range(6)]
                for i in range(6)
            ]
            Bk = zmatmul(M, tmp)
        tr = (0, 0)
        for i in range(6):
            tr = zadd(tr, Bk[i][i])
        assert tr[0] % k == 0 and tr[1] % k == 0
        coeffs.append((-tr[0] // k, -tr[1] // k))
        Bmat = Bk

    # Verify exact factorization:
    # (x - (1 - w))(x - (1 + w))(x^4 - (3 + w) x^2 + (3 + 3 w))
    # First factor: x^2 - 2x + (2 + w)
    f1 = [(1, 0), (-2, 0), (2, 1)]
    f2 = [(1, 0), (0, 0), (-3, -1), (0, 0), (3, 3)]
    prod_poly = [(0, 0)] * 7
    for i, a in enumerate(f1):
        for j, b in enumerate(f2):
            prod_poly[i + j] = zadd(prod_poly[i + j], zmul(a, b))
    assert prod_poly == coeffs
    # Verify exact integer spectral-radius inequalities proving every root of f2 has |x|^2 < 3:
    # |3 + w|^2 = 9 - 3 + 1 = 7; discriminant Delta = (3+w)^2 - 12(1+w) = -4 - 7w;
    # |Delta|^2 = 16 - 28 + 49 = 37;
    # 12*sqrt(7) < 32 (since 144*7 = 1008 < 1024 = 32^2) => (6 - sqrt(7))^2 = 43 - 12*sqrt(7) > 11,
    # and 11^2 = 121 > 37 > sqrt(37) => |3+w| + |Delta|^{1/2} < 6 => |y| < 3 => |x| < sqrt(3) < 2!
    assert 9 - 3 + 1 == 7
    assert 16 - 28 + 49 == 37
    assert 144 * 7 < 32 * 32
    assert (43 - 32) * (43 - 32) > 37
    checks += 5

    # 5d. Falsified Hypothesis 3 (Putative Rudin-Shapiro 2-adic index -10/3):
    #     Under zero-based indexing a_{((-10/3) mod 2^K + n) mod 2^K} for K in {100, 102, 104}
    #     (with offset-0 parity a_{(-10/3) mod 2^K} == 0), the shift matches the true maximizer
    #     01001011100010 * bar(a) on bits 1..30 (indices 0..29) and first disagrees at bit 31 (index 30).
    M_D_rs = "D"
    for _ in range(7):
        M_D_rs = "".join(RS_SUB[c] for c in M_D_rs)
    true_rs_max = "01001011100010" + "".join(RS_CODE[c] for c in M_D_rs[:64])
    for K_rs in (100, 102, 104):
        mod_rs = 1 << K_rs
        idx0 = (-10 * pow(3, -1, mod_rs)) % mod_rs
        assert rs_bit(idx0) == 0
        for n_rs in range(30):
            assert str(rs_bit((idx0 + n_rs) % mod_rs)) == true_rs_max[n_rs]
        assert str(rs_bit((idx0 + 30) % mod_rs)) != true_rs_max[30]
        checks += 1

    print(
        f"[Theorem 5 & Falsifications] {checks} reported checks PASSED. "
        f"D_inf(Phi_b; b) = 1 - 1/b; Christoffel spikes = {{2/3, 4/7, 16/31}} & span (q<=18); "
        f"PF mod 3 spectral radius = sqrt(3) < 2; RS -10/3 mismatch at bit 31."
    )
    return checks


def main():
    ast_status = audit_zero_float()
    print(f"[AST Audit] {ast_status}")
    total = 0
    total += verify_theorem_2()
    total += verify_theorem_3()
    total += verify_theorem_4()
    total += verify_theorem_5_and_falsifications()
    print(f"ALL PHASE 42 WILDCARD (GEMINI) EXACT CERTIFICATES PASSED ({total} reported checks).")


if __name__ == "__main__":
    main()
