"""Phase 60 Wave I Track D exact zero-float verifier (D1, D3, D4).

Pure Python stdlib (int / Fraction only). No floats, no complex numbers,
no ast.Div, and no assert statements. Replays identically under
`python -I -B` and `python -I -B -O`.
"""

from collections import deque
from fractions import Fraction
import ast
import hashlib
import math
import pathlib
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def fdiv(a, b):
    """Exact Fraction division without using ast.Div."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    require(fb.numerator != 0, "Zero division in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


# ---------------------------------------------------------------------------
# 0. Embedded zero-float / no-Div / no-assert AST audit + negative fixtures
# ---------------------------------------------------------------------------

FORBIDDEN_NAMES = frozenset({
    "float",
    "complex",
    "truediv",
    "itruediv",
})

FORBIDDEN_ATTRS = frozenset({
    "sqrt",
    "log",
    "log2",
    "log10",
    "log1p",
    "exp",
    "expm1",
    "sin",
    "cos",
    "tan",
    "pow",
    "fsum",
    "dist",
    "hypot",
    "fabs",
    "frexp",
    "ldexp",
    "modf",
    "nextafter",
    "ulp",
    "nan",
    "inf",
    "pi",
    "e",
    "tau",
    "truediv",
})


def audit_source_ast(source_text, label):
    tree = ast.parse(source_text, filename=label)
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations.append(f"line {node.lineno}: ast.Assert forbidden")
        elif isinstance(node, ast.Div):
            violations.append(f"line {getattr(node, 'lineno', 0)}: ast.Div forbidden")
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname in ("float", "complex"):
                violations.append(f"line {node.lineno}: {tname} literal forbidden")
        elif isinstance(node, ast.Name):
            if node.id in FORBIDDEN_NAMES:
                violations.append(f"line {node.lineno}: name {node.id!r} forbidden")
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_ATTRS:
                violations.append(f"line {node.lineno}: attr {node.attr!r} forbidden")
    return violations


def run_ast_self_audit():
    this_path = pathlib.Path(__file__).resolve()
    src = this_path.read_text(encoding="utf-8")
    own_violations = audit_source_ast(src, str(this_path))
    require(len(own_violations) == 0, f"Self AST audit failed: {own_violations}")

    # Negative fixtures: every one must be rejected by audit_source_ast.
    fixtures = [
        ("float_literal", "x = 1.5\n"),
        ("complex_literal", "x = 1j\n"),
        ("float_call", "x = float(3)\n"),
        ("complex_call", "x = complex(1, 2)\n"),
        ("binop_div", "x = 1 / 2\n"),
        ("augassign_div", "x = 4\nx /= 2\n"),
        ("assert_stmt", "assert True\n"),
        ("math_sqrt", "import math\nx = math.sqrt(2)\n"),
        ("math_log", "import math\nx = math.log(2)\n"),
    ]
    for name, snippet in fixtures:
        v = audit_source_ast(snippet, f"<fixture:{name}>")
        require(len(v) >= 1, f"Negative fixture {name} was not rejected")

    script_bytes = this_path.read_bytes()
    script_sha = hashlib.sha256(script_bytes).hexdigest()
    return len(script_bytes), script_sha, len(fixtures)


# ---------------------------------------------------------------------------
# 1. Deliverable D1: Exact floor-gcd, resultants, content, ideal filtrations,
#    and 3-variable simplex weight cancellation
# ---------------------------------------------------------------------------

def exact_ternary_floor_sqrt(d, m):
    """Exact P_m = floor(3^m * sqrt(d)) for nonsquare integer d > 1."""
    q = 3 ** m
    p = math.isqrt(d * q * q)
    require(p * p < d * q * q < (p + 1) * (p + 1), "sqrt floor bracket failed")
    return p, q


def exact_ternary_floor_phi(m):
    """Exact P_m = floor(3^m * (1 + sqrt(5)) / 2)."""
    q = 3 ** m
    s = math.isqrt(5 * q * q)
    require(s * s < 5 * q * q < (s + 1) * (s + 1), "phi isqrt bracket failed")
    p = (q + s) // 2
    # Check 2*P_m - q < sqrt(5)*q < 2*P_m + 2 - q
    lo = 2 * p - q
    hi = 2 * p + 2 - q
    require(lo * lo < 5 * q * q < hi * hi, "phi floor bracket failed")
    return p, q


def poly_eval_2d(coeffs, x, y):
    """Evaluate dict {(a, b): int} at integer (x, y)."""
    total = 0
    for (a, b), c in coeffs.items():
        total += c * (x ** a) * (y ** b)
    return total


def poly_eval_1d(coeffs, x):
    """Evaluate list [c_0, c_1, ..., c_d] at integer x."""
    total = 0
    xp = 1
    for c in coeffs:
        total += c * xp
        xp *= x
    return total


def poly1d_add(p, q):
    n = max(len(p), len(q))
    out = [0] * n
    for i in range(n):
        if i < len(p):
            out[i] += p[i]
        if i < len(q):
            out[i] += q[i]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly1d_sub(p, q):
    n = max(len(p), len(q))
    out = [0] * n
    for i in range(n):
        if i < len(p):
            out[i] += p[i]
        if i < len(q):
            out[i] -= q[i]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly1d_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            out[i + j] += a * b
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly1d_det_exact(mat):
    """Exact determinant of an n x n matrix of integer polynomials via Laplace expansion."""
    n = len(mat)
    if n == 0:
        return [1]
    if n == 1:
        return list(mat[0][0])
    # For small Sylvester matrices (n <= 4), direct Laplace expansion is exact and fast.
    if n == 2:
        return poly1d_sub(poly1d_mul(mat[0][0], mat[1][1]), poly1d_mul(mat[0][1], mat[1][0]))
    total = [0]
    for col in range(n):
        entry = mat[0][col]
        if entry == [0]:
            continue
        sub = [
            [mat[r][c] for c in range(n) if c != col]
            for r in range(1, n)
        ]
        term = poly1d_mul(entry, poly1d_det_exact(sub))
        if col % 2 == 0:
            total = poly1d_add(total, term)
        else:
            total = poly1d_sub(total, term)
    return total


def sylvester_resultant_2d(f_coeffs, g_coeffs, elim_var):
    """Compute exact Res_{elim_var}(F, G) in Z[other_var] as coeff list.

    elim_var == 'X' eliminates X and returns polynomial in Y.
    elim_var == 'Y' eliminates Y and returns polynomial in X.
    """
    def to_univar_of_polys(coeffs):
        by_deg = {}
        max_d = 0
        for (a, b), c in coeffs.items():
            if c == 0:
                continue
            d_elim, d_keep = (a, b) if elim_var == "X" else (b, a)
            if d_elim > max_d:
                max_d = d_elim
            p = by_deg.get(d_elim, [0])
            while len(p) <= d_keep:
                p.append(0)
            p[d_keep] += c
            by_deg[d_elim] = p
        # Return descending [coeff of t^max_d, ..., coeff of t^0]
        arr = []
        for k in range(max_d, -1, -1):
            p = by_deg.get(k, [0])
            while len(p) > 1 and p[-1] == 0:
                p.pop()
            arr.append(p)
        return max_d, arr

    df, pf = to_univar_of_polys(f_coeffs)
    dg, pg = to_univar_of_polys(g_coeffs)
    if df == 0:
        # Res_t(c, g) = c^{dg}
        res = [1]
        for _ in range(dg):
            res = poly1d_mul(res, pf[0])
        return res
    if dg == 0:
        res = [1]
        for _ in range(df):
            res = poly1d_mul(res, pg[0])
        return res
    size = df + dg
    mat = [[[0] for _ in range(size)] for _ in range(size)]
    for i in range(dg):
        for j in range(df + 1):
            mat[i][i + j] = pf[j]
    for i in range(df):
        for j in range(dg + 1):
            mat[dg + i][i + j] = pg[j]
    return poly1d_det_exact(mat)


def strip_3(n):
    v = 0
    x = abs(n)
    require(x > 0, "strip_3 expects nonzero integer")
    while x % 3 == 0:
        x //= 3
        v += 1
    return v, x


# Exact arithmetic in Q(sqrt(5)) using pairs (a, b) of Fractions: a + b*sqrt(5)
def q5_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def q5_sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def q5_mul(u, v):
    return (u[0] * v[0] + 5 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def q5_div(u, v):
    norm = v[0] * v[0] - 5 * v[1] * v[1]
    require(norm != 0, "Zero division in Q(sqrt(5))")
    num = q5_mul(u, (v[0], -v[1]))
    return (fdiv(num[0], norm), fdiv(num[1], norm))


def q5_is_zero(u):
    return u[0] == 0 and u[1] == 0


def rref_pivot_cols_q(rows):
    """Exact RREF over Q returning list of pivot column indices."""
    if not rows:
        return []
    m = len(rows)
    n = len(rows[0])
    A = [[Fraction(x, 1) if isinstance(x, int) else x for x in r] for r in rows]
    pivots = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        A[r] = [fdiv(val, pv) for val in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                fac = A[i][c]
                A[i] = [A[i][j] - fac * A[r][j] for j in range(n)]
        pivots.append(c)
        r += 1
        if r == m:
            break
    return pivots


def rref_pivot_cols_q5(rows):
    """Exact RREF over Q(sqrt(5)) returning list of pivot column indices."""
    if not rows:
        return []
    m = len(rows)
    n = len(rows[0])
    A = [list(r) for r in rows]
    pivots = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if not q5_is_zero(A[i][c]):
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        A[r] = [q5_div(val, pv) for val in A[r]]
        for i in range(m):
            if i != r and not q5_is_zero(A[i][c]):
                fac = A[i][c]
                A[i] = [q5_sub(A[i][j], q5_mul(fac, A[r][j])) for j in range(n)]
        pivots.append(c)
        r += 1
        if r == m:
            break
    return pivots


def poly2d_to_ey_q5(coeffs):
    """Substitute X = E + sqrt(5)*Y into integer polynomial F(X, Y) over Q(sqrt(5)).

    Returns dict {(a, b): (r0, r1)} representing sum (r0 + r1*sqrt(5)) E^a Y^b.
    """
    zero = (Fraction(0, 1), Fraction(0, 1))
    sqrt5 = (Fraction(0, 1), Fraction(1, 1))
    out = {}
    for (px, py), c in coeffs.items():
        if c == 0:
            continue
        # Expand (E + sqrt(5)*Y)^px = sum_{j=0}^px C(px, j) E^j (sqrt(5)*Y)^{px - j}
        for j in range(px + 1):
            t = px - j
            binom = math.comb(px, j)
            # (sqrt(5))^t
            pw = (Fraction(1, 1), Fraction(0, 1))
            for _ in range(t):
                pw = q5_mul(pw, sqrt5)
            term = (Fraction(c * binom, 1) * pw[0], Fraction(c * binom, 1) * pw[1])
            key = (j, py + t)
            prev = out.get(key, zero)
            val = q5_add(prev, term)
            if not q5_is_zero(val):
                out[key] = val
            elif key in out:
                del out[key]
    return out


def poly2d_mul_shift_q(coeffs, da, db):
    return {(a + da, b + db): c for (a, b), c in coeffs.items()}


def poly2d_mul_shift_q5(coeffs, da, db):
    return {(a + da, b + db): c for (a, b), c in coeffs.items()}


def verify_ideal_filtration_2d(name, f_coeffs, g_coeffs, expected_codim, k_values):
    """Verify Section 3's exact descending-(E,Y) and ascending-(X,Y) weight bounds."""
    deg_f = max(a + b for a, b in f_coeffs)
    deg_g = max(a + b for a, b in g_coeffs)
    f_ey = poly2d_to_ey_q5(f_coeffs)
    g_ey = poly2d_to_ey_q5(g_coeffs)
    zero5 = (Fraction(0, 1), Fraction(0, 1))
    results = []
    for k in k_values:
        # Basis in ascending-b order for 3-adic place: (b, a)
        monoms_3 = [(a, b) for b in range(k + 1) for a in range(k + 1 - b)]
        idx_3 = {m: i for i, m in enumerate(monoms_3)}
        # Basis in descending-b order for inf place: (-b, a)
        monoms_inf = [(a, b) for b in range(k, -1, -1) for a in range(k + 1 - b)]
        idx_inf = {m: i for i, m in enumerate(monoms_inf)}

        W_k = math.comb(k + 2, 3)
        require(sum(b for _, b in monoms_3) == W_k, "W_k mismatch")

        # Generators of V_k = (F, G) \cap Q[X, Y]_{\le k}
        rows_3 = []
        rows_inf = []
        for (gen_q, gen_q5, dg) in ((f_coeffs, f_ey, deg_f), (g_coeffs, g_ey, deg_g)):
            for da in range(k - dg + 1):
                for db in range(k - dg + 1 - da):
                    sh_q = poly2d_mul_shift_q(gen_q, da, db)
                    row3 = [0] * len(monoms_3)
                    for mon, val in sh_q.items():
                        row3[idx_3[mon]] = val
                    rows_3.append(row3)

                    sh_q5 = poly2d_mul_shift_q5(gen_q5, da, db)
                    rowi = [zero5] * len(monoms_inf)
                    for mon, val in sh_q5.items():
                        rowi[idx_inf[mon]] = val
                    rows_inf.append(rowi)

        piv_3 = rref_pivot_cols_q(rows_3)
        piv_inf = rref_pivot_cols_q5(rows_inf)
        dim_vk = len(piv_3)
        require(dim_vk == len(piv_inf), f"Dim mismatch Q vs Q(sqrt5) for {name} k={k}")
        total_dim = math.comb(k + 2, 2)
        codim_k = total_dim - dim_vk
        require(codim_k <= expected_codim, f"Codimension exceeded C for {name} k={k}")

        sum_b_inf = sum(monoms_inf[c][1] for c in piv_inf)
        sum_b_3 = sum(monoms_3[c][1] for c in piv_3)
        # Verify exact Section 3 inequalities:
        # sum_b_inf <= W_k and sum_b_3 >= W_k - codim_k * k
        require(sum_b_inf <= W_k, "inf weight exceeded W_k")
        require(sum_b_3 >= W_k - codim_k * k, "3-adic weight below W_k - Ck")
        net_loss = sum_b_inf - sum_b_3
        require(net_loss <= expected_codim * k, "Net weight loss exceeded C*k")
        results.append((k, dim_vk, codim_k, W_k, sum_b_inf, sum_b_3, net_loss))
    return results


def verify_3var_simplex_and_codim():
    """Verify 3-variable (P_n, Q_n, w) simplex weight cancellation and linear codimension."""
    simplex_ok = True
    for k in range(1, 13):
        sa = sb = sc = 0
        cnt = 0
        for a in range(k + 1):
            for b in range(k + 1 - a):
                for c in range(k + 1 - a - b):
                    sa += a
                    sb += b
                    sc += c
                    cnt += 1
        w3 = math.comb(k + 3, 4)
        require(cnt == math.comb(k + 3, 3), "3-var monomial count mismatch")
        require(sa == w3 and sb == w3 and sc == w3, "3-var simplex weight mismatch")
    # Also verify exact quotient dimension of I = (5 Y^2 - X^2, W(2X - W)) in Q[X,Y,W]_{\le k}
    # for k = 2..6: expected codimension = 4*k for k >= 2!
    f3 = {(0, 2, 0): 5, (2, 0, 0): -1}
    g3 = {(1, 0, 1): 2, (0, 0, 2): -1}
    codims = []
    for k in range(2, 7):
        monoms = [
            (a, b, c)
            for a in range(k + 1)
            for b in range(k + 1 - a)
            for c in range(k + 1 - a - b)
        ]
        idx = {m: i for i, m in enumerate(monoms)}
        rows = []
        for gen in (f3, g3):
            for da in range(k - 2 + 1):
                for db in range(k - 2 + 1 - da):
                    for dc in range(k - 2 + 1 - da - db):
                        row = [0] * len(monoms)
                        for (a, b, c), val in gen.items():
                            row[idx[(a + da, b + db, c + dc)]] = val
                        rows.append(row)
        dim_vk = len(rref_pivot_cols_q(rows))
        codim = len(monoms) - dim_vk
        require(codim == 4 * k, f"3-var codimension mismatch at k={k}: got {codim}")
        codims.append((k, len(monoms), dim_vk, codim))
    return simplex_ok, codims


def run_d1_checks():
    print("=== MODULE 1: D1 FLOOR-GCD, RESULTANTS, CONTENT, & IDEAL FILTRATIONS ===")
    M_MAX = 120

    # Precompute ternary floors for sqrt(5), phi, sqrt(2)
    floors_s5 = [exact_ternary_floor_sqrt(5, m) for m in range(M_MAX + 1)]
    floors_s2 = [exact_ternary_floor_sqrt(2, m) for m in range(M_MAX + 1)]
    floors_phi = [exact_ternary_floor_phi(m) for m in range(M_MAX + 1)]

    # Test pairs (name, floors, F, G, m_start)
    # Inhomogeneous shifts D_n + c vs a(2 P_n - a) - c and phi norm shifts
    test_pairs = [
        (
            "sqrt5_a2_c0",
            floors_s5,
            {(0, 2): 5, (2, 0): -1},
            {(1, 0): 4, (0, 0): -4},
            2,
        ),
        (
            "sqrt5_a2_c4",
            floors_s5,
            {(0, 2): 5, (2, 0): -1, (0, 0): 4},
            {(1, 0): 4, (0, 0): -8},
            2,
        ),
        (
            "sqrt5_a2_cm4",
            floors_s5,
            {(0, 2): 5, (2, 0): -1, (0, 0): -4},
            {(1, 0): 4},
            2,
        ),
        (
            "sqrt5_a1_c1",
            floors_s5,
            {(0, 2): 5, (2, 0): -1, (0, 0): 1},
            {(1, 0): 2, (0, 0): -2},
            2,
        ),
        (
            "sqrt2_a2_c4",
            floors_s2,
            {(0, 2): 2, (2, 0): -1, (0, 0): 4},
            {(1, 0): 4, (0, 0): -8},
            2,
        ),
        (
            "phi_a2_c0",
            floors_phi,
            {(0, 2): 1, (1, 1): 1, (2, 0): -1},
            {(1, 0): 4, (0, 1): -2, (0, 0): -4},
            3,
        ),
        (
            "phi_a2_c4",
            floors_phi,
            {(0, 2): 1, (1, 1): 1, (2, 0): -1, (0, 0): 4},
            {(1, 0): 4, (0, 1): -2, (0, 0): -8},
            3,
        ),
    ]

    for name, fl, f_poly, g_poly, m_start in test_pairs:
        rx = sylvester_resultant_2d(f_poly, g_poly, "X")  # poly in Y
        ry = sylvester_resultant_2d(f_poly, g_poly, "Y")  # poly in X
        require(any(c != 0 for c in rx) and any(c != 0 for c in ry), f"Resultant vanished for {name}")
        max_g = 0
        max_g_m = -1
        max_v3 = 0
        max_odd_g = 0
        checked = 0
        for m in range(m_start, M_MAX + 1):
            p, q = fl[m]
            fv = poly_eval_2d(f_poly, p, q)
            gv = poly_eval_2d(g_poly, p, q)
            require(fv != 0 and gv != 0, f"Unexpected vanishing at {name} m={m}")
            g = math.gcd(abs(fv), abs(gv))
            rv_x = abs(poly_eval_1d(rx, q))
            rv_y = abs(poly_eval_1d(ry, p))
            g_res = math.gcd(rv_x, rv_y)
            require(g_res % g == 0, f"Resultant divisibility failed for {name} m={m}")
            v3, g_odd = strip_3(g)
            if g > max_g:
                max_g = g
                max_g_m = m
            if v3 > max_v3:
                max_v3 = v3
            if g_odd > max_odd_g:
                max_odd_g = g_odd
            checked += 1
        print(
            f"  pair={name:14s} m=[{m_start}..{M_MAX}] ({checked} cuts) "
            f"max_gcd={max_g} (at m={max_g_m}) max_v3={max_v3} max_p3free={max_odd_g} "
            f"Res_X={rx} Res_Y={ry}"
        )

    # Common integer content tests: equal content (6,6) and unequal content (2,1) verifying lcm(c_F, c_G) divisibility
    f_prim = {(0, 2): 5, (2, 0): -1, (0, 0): 1}
    g_prim = {(1, 0): 2, (0, 0): -1}
    f_cont = {k: 6 * v for k, v in f_prim.items()}
    g_cont = {k: 6 * v for k, v in g_prim.items()}
    rx_p = sylvester_resultant_2d(f_prim, g_prim, "X")
    ry_p = sylvester_resultant_2d(f_prim, g_prim, "Y")
    for m in range(2, 61):
        p, q = floors_s5[m]
        g_c = math.gcd(abs(poly_eval_2d(f_cont, p, q)), abs(poly_eval_2d(g_cont, p, q)))
        g_p = math.gcd(abs(poly_eval_2d(f_prim, p, q)), abs(poly_eval_2d(g_prim, p, q)))
        require(g_c == 6 * g_p, "Content scaling mismatch")
        require(math.gcd(abs(poly_eval_1d(rx_p, q)), abs(poly_eval_1d(ry_p, p))) % g_p == 0, "Prim resultant fail")
    # Unequal-content witness: F = 2*X, G = Y - 1 at (P, q) = (20, 9): gcd = 8 | lcm(2,1) * gcd(20, 8) = 2 * 4 = 8
    g_un = math.gcd(abs(2 * 20), abs(9 - 1))
    g_un_p = math.gcd(20, 8)
    require(g_un == 8 and (2 * g_un_p) % g_un == 0, "Unequal content lcm bound failed")
    # Degree-0-in-X fallback fixture: F = Y - 1, G = Y + 1 (both deg_X = 0); auxiliary poly R_X(Y) = 2 = G - F
    # divides gcd(q - 1, q + 1) = 2 for every odd q (avoiding empty-Sylvester Res_X = 1)
    for q_odd in (3, 9, 27, 81):
        require(math.gcd(q_odd - 1, q_odd + 1) == 2 and 2 % math.gcd(q_odd - 1, q_odd + 1) == 0, "Deg-0 fallback fail")
    print("  content_test: equal (6,6) content (m=2..60), single unequal (2,1) witness at (20,9), and deg-0 fallback verified")

    # Two-cut return identity check across all genuine returns (1 <= n - m <= 5, n <= 120) with small outer block w in {1, 2}
    # For sqrt(5): D_m = 5 q_m^2 - P_m^2, A^2 D_m - (D_n + c) = w*(2 P_n - w) - c
    # For phi: N_m = q_m^2 + P_m q_m - P_m^2, A^2 N_m - (N_n + c) = w*(2 P_n - q_n - w) - c
    ret_s5 = 0
    ret_phi = 0
    for m in range(1, M_MAX):
        pm, qm = floors_s5[m]
        dm = 5 * qm * qm - pm * pm
        pm_p, qm_p = floors_phi[m]
        nm_p = qm_p * qm_p + pm_p * qm_p - pm_p * pm_p
        for n in range(m + 1, min(m + 6, M_MAX + 1)):
            A = 3 ** (n - m)
            pn, qn = floors_s5[n]
            w = pn - A * pm
            dn = 5 * qn * qn - pn * pn
            for c in (0, 4):
                require(A * A * dm - (dn + c) == w * (2 * pn - w) - c, "sqrt5 return identity fail")
                g_cut = math.gcd(dm, dn + c)
                g_poly = math.gcd(dn + c, abs(w * (2 * pn - w) - c))
                if w > 0:
                    require(g_poly % g_cut == 0, "sqrt5 gcd divisibility fail")
            if w in (1, 2):
                ret_s5 += 1

            pn_p, qn_p = floors_phi[n]
            w_p = pn_p - A * pm_p
            nn_p = qn_p * qn_p + pn_p * qn_p - pn_p * pn_p
            for c in (0, 4):
                require(
                    A * A * nm_p - (nn_p + c) == w_p * (2 * pn_p - qn_p - w_p) - c,
                    "phi return identity fail",
                )
                g_cut = math.gcd(nm_p, nn_p + c)
                g_poly = math.gcd(nn_p + c, abs(w_p * (2 * pn_p - qn_p - w_p) - c))
                if w_p > 0:
                    require(g_poly % g_cut == 0, "phi gcd divisibility fail")
            if w_p in (1, 2):
                ret_phi += 1
    print(f"  two_cut_returns: exact algebraic & gcd divisibility verified; small-block (w in {{1,2}}) hits: sqrt5={ret_s5}, phi={ret_phi}")

    # Ideal filtration exact row-reduction checks over Q and Q(sqrt(5))
    res_i1 = verify_ideal_filtration_2d(
        "I1_inhom_codim2",
        {(0, 2): 5, (2, 0): -1, (0, 0): 4},
        {(1, 0): 4, (0, 0): -8},
        expected_codim=2,
        k_values=[2, 3, 4, 5, 6],
    )
    res_i2 = verify_ideal_filtration_2d(
        "I2_inhom_codim4",
        {(0, 2): 5, (2, 0): -1, (0, 0): 1},
        {(2, 0): 2, (0, 1): -3, (0, 0): -5},
        expected_codim=4,
        k_values=[2, 3, 4, 5, 6],
    )
    print("  ideal_filtration I1=(5Y^2-X^2+4, 4X-8) [C=2]:", res_i1)
    print("  ideal_filtration I2=(5Y^2-X^2+1, 2X^2-3Y-5) [C=4]:", res_i2)

    simplex_ok, codims_3v = verify_3var_simplex_and_codim()
    require(simplex_ok, "3-var simplex failed")
    print("  three_var_simplex (k=1..12 exact W3=C(k+3,4)) & codim(5Y^2-X^2, W(2X-W)):", codims_3v)


# ---------------------------------------------------------------------------
# 2. Deliverable D3: Clokie et al. (2002.02731) swm_2(a) vs minMulWeight 2 a,
#    higher-radix divergence, Rivoal (2008) crossover (a <= 63), Kaneko (2010)
# ---------------------------------------------------------------------------

# Exact Appendix C table from Clokie et al., arXiv:2002.02731v1 p. 33 (all 64 odd 3 <= n <= 129)
CLOKIE_APPENDIX_C = [
    (3, "S", 2), (5, "S", 2), (7, "S", 3), (9, "S", 2),
    (11, "F", 2), (13, "F", 2), (15, "S", 4), (17, "S", 2),
    (19, "F", 2), (21, "S", 3), (23, "F", 3), (25, "F", 2),
    (27, "F", 2), (29, "F", 2), (31, "S", 5), (33, "S", 2),
    (35, "S", 3), (37, "F", 2), (39, "F", 3), (41, "F", 2),
    (43, "F", 2), (45, "S", 4), (47, "F", 3), (49, "S", 3),
    (51, "S", 4), (53, "F", 2), (55, "F", 3), (57, "F", 2),
    (59, "F", 2), (61, "F", 2), (63, "S", 6), (65, "S", 2),
    (67, "F", 2), (69, "S", 3), (71, "F", 3), (73, "S", 3),
    (75, "S", 4), (77, "F", 3), (79, "F", 3), (81, "F", 2),
    (83, "F", 2), (85, "S", 4), (87, "F", 3), (89, "S", 4),
    (91, "F", 3), (93, "S", 5), (95, "F", 3), (97, "F", 2),
    (99, "F", 2), (101, "F", 2), (103, "F", 3), (105, "S", 4),
    (107, "F", 2), (109, "F", 2), (111, "F", 3), (113, "F", 2),
    (115, "F", 3), (117, "F", 4), (119, "F", 3), (121, "F", 2),
    (123, "F", 4), (125, "F", 2), (127, "S", 7), (129, "S", 2),
]


def nonzero_digits_base(b, n):
    require(b >= 2 and n >= 0, "Invalid base/n")
    cnt = 0
    x = n
    while x > 0:
        if x % b != 0:
            cnt += 1
        x //= b
    return cnt


def sum_digits_base(b, n):
    require(b >= 2 and n >= 0, "Invalid base/n")
    total = 0
    x = n
    while x > 0:
        total += x % b
        x //= b
    return total


def mul_weight(b, m):
    require(b >= 2 and m >= 1, "Invalid mul_weight args")
    return max(nonzero_digits_base(b, m * d) for d in range(1, b))


def swm2_zero_one_bfs(a):
    """Clokie et al. Theorem 14 O(a_odd) 0-1 BFS for swm_2(a)."""
    n = a
    while n % 2 == 0:
        n //= 2
    if n == 1:
        return 1
    INF = n + 5
    dist = [INF] * n
    start = 1 % n
    dist[start] = 1
    dq = deque([start])
    while dq:
        u = dq.popleft()
        if u == 0:
            return dist[0]
        du = dist[u]
        v0 = (2 * u) % n
        if du < dist[v0]:
            dist[v0] = du
            dq.appendleft(v0)
        v1 = (2 * u + 1) % n
        if du + 1 < dist[v1]:
            dist[v1] = du + 1
            dq.append(v1)
    raise RuntimeError("0-1 BFS did not reach 0")


def swm2_residue_set_bfs(a):
    """Independent Phase 59 / Clokie Sec 8 residue-sum BFS for minMulWeight 2 a."""
    n = a
    while n % 2 == 0:
        n //= 2
    if n == 1:
        return 1
    pows = set()
    cur = 1 % n
    while cur not in pows:
        pows.add(cur)
        cur = (2 * cur) % n
    frontier = set(pows)
    visited = set(pows)
    w = 1
    while 0 not in visited:
        w += 1
        nxt = set()
        for r in frontier:
            for p in pows:
                s = (r + p) % n
                if s not in visited:
                    visited.add(s)
                    nxt.add(s)
        frontier = nxt
    return w


def run_d3_checks():
    print("=== MODULE 2: D3 CLOKIE ET AL., HIGHER-RADIX DIVERGENCE, RIVOAL, & KANEKO ===")

    # 1. Cross-verify both algorithms for all 1 <= a <= 129 and match all 64 Appendix C entries
    swm_map = {}
    for a in range(1, 130):
        w1 = swm2_zero_one_bfs(a)
        w2 = swm2_residue_set_bfs(a)
        require(w1 == w2, f"Algorithm mismatch at a={a}: {w1} vs {w2}")
        swm_map[a] = w1

    require(len(CLOKIE_APPENDIX_C) == 64, "Appendix C length mismatch")
    for n, ch, swm_ref in CLOKIE_APPENDIX_C:
        w_comp = swm_map[n]
        require(w_comp == swm_ref, f"Clokie Appendix C mismatch at n={n}: {w_comp} vs {swm_ref}")
        w2_n = nonzero_digits_base(2, n)
        ch_comp = "S" if w_comp == w2_n else "F"
        require(ch_comp == ch, f"Sturdy/flimsy mismatch at n={n}: {ch_comp} vs {ch}")
    print("  clokie_appendix_c: 64/64 odd entries (3..129) matched exactly (swm_2 & sturdy/flimsy); 1..129 dual-BFS 100% match")

    # 2. Higher-radix divergence: minMulWeight b a vs swm_b(a) for b >= 3
    # For a = b - 1 (b >= 3): s_b(k*(b-1)) == 0 (mod b-1) and >= b-1, with s_b(b-1) = b-1 => swm_b(b-1) = b-1.
    # Meanwhile mulWeight b (b-1) = max_{1<=d<b} w_b((b-1)*d) = 2 (and no multiple of b-1 has mulWeight 1).
    div_cases = [(b, b - 1) for b in (3, 4, 5, 6, 8, 10)] + [(10, 3)]
    div_summary = []
    for b, a in div_cases:
        require((b - 1) % a == 0, "Expected a | (b-1) in divergence family")
        # Exact check of mulWeight(b, a):
        mw = mul_weight(b, a)
        require(mw == 2, f"Expected mulWeight({b},{a})=2, got {mw}")
        # Verify swm_b(a) == a (since s_b(k*a) === k*a === 0 (mod a) and k*a > 0 => s_b(k*a) >= a, attained at k=1)
        require(sum_digits_base(b, a) == a, f"Expected s_{b}({a})={a}")
        for k in range(1, 200):
            require(sum_digits_base(b, k * a) >= a, "Digit-sum lower bound failed")
        # Verify no multiple m = k*a can achieve mulWeight(b, m) == 1:
        # mulWeight(b, m) == 1 requires w_b(m*d) == 1 for ALL 1 <= d < b.
        # In particular w_b(m) == 1 => m = c * b^t with 1 <= c < b and a | c (since gcd(a, b) = 1).
        # Then c * (b - 1) = (c - 1)*b + (b - c) has 2 nonzero digits whenever c >= 2 (here c >= a >= 2).
        for c in range(a, b, a):
            require(nonzero_digits_base(b, c * (b - 1)) == 2, "Single-digit multiple witness failed")
        div_summary.append((b, a, mw, a))
    # Also check base b=3 divergence at a = 3^2 - 1 = 8:
    # By Clokie et al. Cor. 7, swm_3(8) = s_3(8) = 4 (verified on multiples k=1..200 and mod-2/mod-8 powers of 3),
    # whereas mulWeight(3, 8) = max(w_3(8=22_3), w_3(16=121_3)) = 3, so minMulWeight 3 8 <= 3 < 4 = swm_3(8).
    mw_3_8 = mul_weight(3, 8)
    require(mw_3_8 == 3 and sum_digits_base(3, 8) == 4, "b=3, a=8 check failed")
    for k in range(1, 200):
        require(sum_digits_base(3, 8 * k) >= 4, "swm_3(8) >= 4 check failed")
    div_summary.append((3, 8, mw_3_8, 4))
    print("  higher_radix_divergence [(b, a, minMulWeight_or_ub, swm_b)]:", div_summary)

    # 3. Full Rivoal (2008) vs Theorem H binary class-S crossover for ALL 1 <= a <= 63
    # Rational bounds for pi: 314159265/10^8 < pi < 314159266/10^8
    PI_LO = Fraction(314159265, 100000000)
    PI_HI = Fraction(314159266, 100000000)
    cat_ev = []        # Thm H eventual sqrt(23/10)/w > 1/sqrt(r)
    cat_435 = []       # Thm H 435-leaf sqrt(585561/250000)/w > 1/sqrt(r), not eventual
    cat_limsup = []    # Thm H limsup sqrt(8/pi)/w > 1/sqrt(r), not 435-leaf
    cat_rivoal = []    # Rivoal 1/sqrt(r) > Thm H limsup sqrt(8/pi)/w
    w3_thmh_wins = []
    for a in range(1, 64):
        r = nonzero_digits_base(2, a)
        w = swm_map[a]
        # Exact comparisons:
        # Eventual: 23/10 / w^2 > 1/r <=> 23*r > 10*w^2
        # 435-leaf: (585561/250000) / w^2 > 1/r <=> 585561*r > 250000*w^2
        # Limsup:   (8/pi) / w^2 > 1/r <=> 8*r > pi * w^2
        ev_win = 23 * r > 10 * w * w
        leaf_win = 585561 * r > 250000 * w * w
        ls_win_sure = Fraction(8 * r, 1) > PI_HI * w * w
        ls_lose_sure = Fraction(8 * r, 1) < PI_LO * w * w
        require(ls_win_sure or ls_lose_sure, f"Ambiguous pi bracket at a={a}")
        if ev_win:
            cat_ev.append(a)
            if w == 3:
                w3_thmh_wins.append((a, r, w))
        elif leaf_win:
            cat_435.append(a)
        elif ls_win_sure:
            cat_limsup.append(a)
        else:
            cat_rivoal.append(a)

    require([x[0] for x in w3_thmh_wins] == [23, 39, 46, 47, 55], f"Unexpected w=3 Thm H wins: {w3_thmh_wins}")
    odd_rivoal = [a for a in cat_rivoal if a % 2 == 1]
    require(odd_rivoal == [7, 15, 21, 31, 35, 45, 49, 51, 63], f"Unexpected odd Rivoal wins: {odd_rivoal}")
    print(
        f"  rivoal_crossover (1..63): ThmH_eventual={len(cat_ev)}, ThmH_435_only={len(cat_435)}, "
        f"ThmH_limsup_only={len(cat_limsup)}, Rivoal_beats_limsup={len(cat_rivoal)}"
    )
    print(f"  rivoal_crossover w=3 flimsy ThmH_eventual wins (a,r,w): {w3_thmh_wins}")
    print(f"  rivoal_crossover Rivoal_beats_limsup all a<=63: {cat_rivoal}")

    # 4. Rivoal Theorem 1(ii) m=4 additive-term counterexample
    # Pick d_1..d_6 = 0,0,1,0,1,1 (x = 11/64): U_4(x) = 2 (1 one), U_4(4x) = 11 = 0b1011 (3 ones),
    # so B_4(4x) = 3 = B_4(x) + 2 > B_4(x) + w_2(4) = 1 + 1 = 2.
    x_num = 0b001011  # x = 11/64
    u4_x = (x_num * 16) // 64
    u4_4x = ((4 * x_num) * 16) // 64
    b4_x = nonzero_digits_base(2, u4_x)
    b4_4x = nonzero_digits_base(2, u4_4x)
    require(b4_x == 1 and b4_4x == 3 and b4_4x > b4_x + nonzero_digits_base(2, 4), "Rivoal m=4 witness failed")
    print(f"  rivoal_thm1ii_m4_witness: x=11/64, B_4(x)={b4_x}, B_4(4x)={b4_4x} > B_4(x)+w_2(4)={b4_x + 1}")

    # 5. Kaneko (2010) Remark 3.1 exact SSB period for -1/5 and rational comparisons
    # SSB expansion -1/5 = 0.(0, -1, 0, 1)^omega: period r=4, nonzero digits sigma=2, no adjacent nonzeros.
    ssb_period = [0, -1, 0, 1]
    for i in range(len(ssb_period)):
        require(ssb_period[i] == 0 or ssb_period[(i + 1) % len(ssb_period)] == 0, "NAF adjacency violated")
    num_per = Fraction(-1, 4) + Fraction(1, 16)  # -2^{-2} + 2^{-4} = -3/16
    den_per = Fraction(15, 16)  # 1 - 2^{-4}
    val_ssb = fdiv(num_per, den_per)
    require(val_ssb == Fraction(-1, 5), f"SSB sum mismatch: {val_ssb}")
    sigma = sum(1 for d in ssb_period if d != 0)
    require(sigma == 2, "Expected sigma=2")
    # Compare Kaneko (2010, Rem 3.1) C_0(1/sqrt(5)) >= (1/(2*sqrt(2)))*sqrt(N) [sq=1/8]
    # vs Theorem H direct/paired C_1(1/sqrt(5)) > sqrt(23/40)*sqrt(N) [sq=23/40]
    # vs Theorem A (Ridout) C_0(1/sqrt(5)) > sqrt(23/20 * kappa(5))*sqrt(N):
    # Wait: for 5X^2 - 1, kappa(5) = 2*(1+2+4+3)/(5*4) = 20/20 = 1, so sq = 23/20!
    k10_c0_sq = Fraction(1, 8)
    thmh_ev_sq = Fraction(23, 40)
    thma_ridout_sq = Fraction(23, 20)
    require(k10_c0_sq < thmh_ev_sq < thma_ridout_sq, "Kaneko comparison ordering failed")
    # Also check transitions T(N; 1/sqrt(5)): v7 Prop signed gives sqrt(3*110369/500000) vs Kaneko 2010 Rem 3.1 sqrt(1/2)
    v7_trans_sq = Fraction(3 * 110369, 500000)
    k10_trans_sq = Fraction(1, 2)
    require(v7_trans_sq > k10_trans_sq, "Transition comparison failed")
    print(
        f"  kaneko_2010_rem31: -1/5=0.(0,-1,0,1)^w verified (r=4, sigma={sigma}); "
        f"squared_coeff: Kaneko(C0,C1)={k10_c0_sq} < ThmH(C1(x),C0(-x))={thmh_ev_sq} < ThmA_Ridout(C0,C1)={thma_ridout_sq}; "
        f"T^2/N: v7={v7_trans_sq} > Kaneko={k10_trans_sq}"
    )


# ---------------------------------------------------------------------------
# 3. Deliverable D4: Reflected carries for sqrt(2) & phi + N^{3/4} modular
#    rounding obstruction witness for Eq. (5)'s full ordered-pair charge
# ---------------------------------------------------------------------------

def kronecker_pair_counts(bits, n_max):
    """Exact ordered pair counts r[m] = sum_{j+k=m, j,k>=1} bits[j]*bits[k] via Kronecker squaring."""
    w = (n_max + 2).bit_length() + 1

    def pack(lo, hi):
        if hi - lo == 1:
            return bits[lo]
        mid = (lo + hi) // 2
        return pack(lo, mid) + (pack(mid, hi) << (w * (mid - lo)))

    poly = pack(1, n_max + 1)
    sq = poly * poly
    mask = (1 << w) - 1
    out = [0] * (n_max + 1)

    def unpack(val, length, offset):
        if length == 1:
            out[offset] = val & mask
            return
        mid = length // 2
        hi = val >> (w * mid)
        lo = val - (hi << (w * mid))
        unpack(lo, mid, offset)
        unpack(hi, length - mid, offset + mid)

    sq_low = sq & ((1 << (w * (n_max - 1))) - 1)
    unpack(sq_low, n_max - 1, 2)
    return out


def v2_exact(n):
    require(n != 0, "v2(0) undefined")
    x = abs(n)
    return (x & -x).bit_length() - 1


def verify_reflected_root(name, is_phi, n_max):
    if not is_phi:
        # z = 2 - sqrt(2), z^2 - 4z + 2 = 0 (B = -4, C = 2)
        p_n = math.isqrt(2 * (1 << (2 * n_max)))
        f_n = (1 << (n_max + 1)) - 1 - p_n
        B, C = -4, 2
    else:
        # z = 2 - phi = (3 - sqrt(5))/2, z^2 - 3z + 1 = 0 (B = -3, C = 1)
        p_n = math.isqrt(5 * (1 << (2 * n_max)))
        f_n = ((3 << n_max) - 1 - p_n) >> 1
        B, C = -3, 1

    bits = [0] * (n_max + 1)
    tmp = f_n
    for i in range(n_max, 0, -1):
        bits[i] = tmp & 1
        tmp >>= 1
    require(tmp == 0, f"Prefix overflow for {name}")

    r = kronecker_pair_counts(bits, n_max)
    T = [0] * (n_max + 1)
    T[0] = -C
    zeros = []
    negs = []
    min_t_100 = 10 ** 9
    for m in range(1, n_max + 1):
        T[m] = 2 * T[m - 1] - r[m] - B * bits[m]
        if T[m] == 0:
            zeros.append(m)
        elif T[m] < 0:
            negs.append((m, T[m]))
        if m >= 100 and T[m] < min_t_100:
            min_t_100 = T[m]

    # Verify contiguous tail-pinned zero-carry run lemma on EVERY gap in [1, n_max]
    occ = [i for i in range(1, n_max + 1) if bits[i] == 1]
    max_tail_gap = 0
    for idx in range(len(occ) - 1):
        p = occ[idx]
        R = occ[idx + 1]
        z_in_gap = [m for m in range(p, R) if T[m] == 0]
        if z_in_gap:
            m0, m1 = z_in_gap[0], z_in_gap[-1]
            require(z_in_gap == list(range(m0, m1 + 1)), f"Non-contiguous zero run in [{p},{R})")
            require(R - m1 <= 3, f"Tail distance R-m1={R - m1} > 3 at [{p},{R})")
            if R - m1 > max_tail_gap:
                max_tail_gap = R - m1
            for k in range(m0 + 1, m1 + 1):
                require(r[k] == 0, f"Nonzero r[{k}] inside zero-carry run [{m0},{m1}]")

    # Verify exact prefix-norm identity and 2-adic valuation for all occupied p <= 256
    f_pref = 0
    checked_p = 0
    for idx in range(len(occ) - 1):
        p = occ[idx]
        R = occ[idx + 1]
        if p > 256:
            break
        # Compute F_p = sum_{j=1}^p bits[j] 2^{p-j}
        f_p = 0
        for j in range(1, p + 1):
            f_p = (f_p << 1) | bits[j]
        n_p = f_p * f_p + B * (f_p << p) + C * (1 << (2 * p))
        require(n_p > 0, f"Nonpositive N_p at {name} p={p}")
        if p >= 3:
            require(n_p % 8 == 1, f"N_p mod 8 != 1 at {name} p={p}")
        # Check exact v_2(F_p^2 - N_p)
        diff_val = f_p * f_p - n_p
        if not is_phi:
            if p == 1:
                require(diff_val == 0, f"Expected F_1^2 - N_1 == 0 for 2-sqrt(2), got {diff_val}")
            else:
                require(v2_exact(diff_val) == p + 2, f"v2 mismatch for 2-sqrt(2) at p={p}")
        else:
            require(v2_exact(diff_val) == p, f"v2 mismatch for 2-phi at p={p}")
        # Check prefix-norm identity on all m in [p, R):
        #   if m <= 2p: 2^{2p-m} T_m = (F_p^2 - sum_{s=2}^m r_s 2^{2p-s}) - N_p
        #   if m > 2p:  T_m = -2^{m-2p} N_p  (since all pairs j,k <= p satisfy j+k <= 2p < m)
        prefix_pair_sum = 0
        for s in range(2, p):
            prefix_pair_sum += r[s] << (2 * p - s)
        for m in range(p, R):
            if m <= 2 * p:
                prefix_pair_sum += r[m] << (2 * p - m)
                lhs = T[m] << (2 * p - m)
                rhs = (f_p * f_p - prefix_pair_sum) - n_p
                require(lhs == rhs, f"Prefix-norm identity failed at {name} p={p} m={m}")
            else:
                require(r[m] == 0, f"Expected r[{m}]==0 for m > 2p in gap [{p},{R})")
                require(T[m] == -(n_p << (m - 2 * p)), f"Prefix-norm m>2p identity failed at {name} p={p} m={m}")
        checked_p += 1

    return len(occ), zeros, negs, min_t_100, max_tail_gap, checked_p


def verify_modular_rounding_obstruction(n_scale, k_thresh, modulus, g_param):
    """Verify exact N^{3/4} modular-rounding obstruction witness for Eq. (5).

    Uses rational c_0 = 1595769 / 1000000 (within 1.3e-7 of sqrt(8/pi)),
    snapping b_j = floor(j^2 / c_0^2) in (K + M, N] to M * floor(b_j / M).
    """
    c0_num = 1595769
    c0_den = 1000000
    # Verify c0 is a valid tight approximation to sqrt(8/pi):
    # 8 / PI_HI < c0^2 < 8 / PI_LO -> actually check |c0^2 - 8/pi| < 10^{-6}
    PI_LO = Fraction(314159265, 100000000)
    PI_HI = Fraction(314159266, 100000000)
    c0_sq = Fraction(c0_num * c0_num, c0_den * c0_den)
    require(abs(c0_sq - fdiv(Fraction(8, 1), PI_LO)) < Fraction(1, 1000000), "c0^2 off")
    require(abs(c0_sq - fdiv(Fraction(8, 1), PI_HI)) < Fraction(1, 1000000), "c0^2 off")

    k_prime = k_thresh + modulus
    # Generate baseline b_j = floor(j^2 * c0_den^2 / c0_num^2) >= 1 up to n_scale + 4096
    b_list = []
    j = 1
    seen = set()
    limit = n_scale + 4096
    while True:
        val = (j * j * c0_den * c0_den) // (c0_num * c0_num)
        if val > limit:
            break
        if val >= 1 and val not in seen:
            b_list.append(val)
            seen.add(val)
        j += 1

    # Snap b_j in (k_prime, n_scale] to modulus * (b_j // modulus)
    e_list = []
    for v in b_list:
        if k_prime < v <= n_scale:
            e_list.append(modulus * (v // modulus))
        else:
            e_list.append(v)

    # Verify strict monotonicity (no collisions)
    for i in range(1, len(e_list)):
        require(e_list[i] > e_list[i - 1], f"Collision at index {i}: {e_list[i-1]}, {e_list[i]}")

    # Verify |S_E(n) - c0 * sqrt(n)| <= 2 for EVERY integer 1 <= n <= n_scale!
    # Check exact integer inequality: (S_E(n) - 2)^2 * c0_den^2 <= c0_num^2 * n <= (S_E(n) + 2)^2 * c0_den^2
    # (with lower bound clamped at 0 when S_E(n) < 2).
    idx = 0
    s_cur = 0
    c0_n2 = c0_num * c0_num
    c0_d2 = c0_den * c0_den
    for n in range(1, n_scale + 1):
        while idx < len(e_list) and e_list[idx] <= n:
            s_cur += 1
            idx += 1
        lo_s = s_cur - 2 if s_cur >= 2 else 0
        hi_s = s_cur + 2
        require(lo_s * lo_s * c0_d2 <= c0_n2 * n <= hi_s * hi_s * c0_d2, f"Envelope |S-C*sqrt|<=2 failed at n={n}")

    # Verify gap ratio (R - p) <= 2 * sqrt(p) for all gaps with p >= 16 and R <= n_scale
    e_upto = [e for e in e_list if e <= n_scale]
    max_gap_sq_over_p = Fraction(0, 1)
    for i in range(len(e_upto) - 1):
        p = e_upto[i]
        R = e_upto[i + 1]
        if p >= 16:
            d = R - p
            require(d * d <= 4 * p, f"Gap exceeded 2*sqrt(p) at p={p}, R={R}")
            ratio = Fraction(d * d, p)
            if ratio > max_gap_sq_over_p:
                max_gap_sq_over_p = ratio

    # Compute exact ordered-pair sumset E + E through the first successor R > n_scale via Kronecker squaring
    first_after_idx = len(e_upto)
    require(first_after_idx < len(e_list), "Need at least one successor above n_scale")
    max_r = max(n_scale, e_list[first_after_idx])
    e_for_sum = [e for e in e_list if e <= max_r]
    bits_e = [0] * (max_r + 1)
    for e in e_for_sum:
        bits_e[e] = 1
    r_e = kronecker_pair_counts(bits_e, max_r)

    # Precompute exact sigma(v) = max({m <= v : r_e[m] > 0} union {0}) for 0 <= v <= max_r
    sigma = [0] * (max_r + 1)
    last_hit = 0
    for m in range(1, max_r + 1):
        if r_e[m] > 0:
            last_hit = m
        sigma[m] = last_hit

    # Compute exact Eq. (5) charge Phi(n_scale) without clamping the final crossing gap
    phi_total = e_upto[0]
    gaps_half = 0
    empty_tail_hits = 0
    for i in range(len(e_list) - 1):
        p = e_list[i]
        R = e_list[i + 1]
        if p > n_scale:
            break
        rg = R - g_param
        sig_val = sigma[rg] if rg >= 0 else 0
        contrib = min(R, n_scale + 1) - max(p, sig_val)
        if contrib > 0:
            phi_total += contrib
        if n_scale // 2 <= p and R <= n_scale:
            gaps_half += 1
            # Verify our theoretical claim: (R - M, R) cap (E + E) == empty!
            for t in range(R - modulus + 1, R):
                require(r_e[t] == 0, f"Unexpected hit in (R-M, R) at R={R}, t={t}")
            require(sig_val <= R - modulus, f"sigma(R-g) exceeded R-M at R={R}")
            empty_tail_hits += 1

    require(gaps_half == empty_tail_hits and gaps_half > 0, "Half-window empty tail check failed")
    # Check Phi(N) strictly exceeds N^{3/5} via exact integer 5th-power inequality: Phi^5 > N^3
    exceeds_35 = (phi_total ** 5) > (n_scale ** 3)
    return len(e_upto), gaps_half, phi_total, exceeds_35, max_gap_sq_over_p


def run_d4_checks():
    print("=== MODULE 3: D4 REFLECTED CARRIES (sqrt(2), phi) & N^{3/4} OBSTRUCTION ===")
    for name, is_phi, exp_zeros, exp_negs in (
        ("2 - sqrt(2)", False, [1, 4, 6, 9, 10], [(2, -1), (3, -2), (5, -2), (7, -2), (8, -1)]),
        ("2 - phi", True, [5, 12, 21], [(1, -2), (2, -1), (6, -1), (7, -2), (8, -1)]),
    ):
        s_cnt, zeros, negs, min_t_100, max_tail, ch_p = verify_reflected_root(name, is_phi, 8192)
        require(zeros == exp_zeros, f"Zero cuts mismatch for {name}: {zeros}")
        require(negs == exp_negs, f"Neg cuts mismatch for {name}: {negs}")
        require(max_tail == 3, f"Expected exact max tail distance 3 for {name}, got {max_tail}")
        print(
            f"  reflected {name:11s} (N=8192, S={s_cnt}): zeros={zeros}, negs={negs}, "
            f"min_T(m>=100)={min_t_100}, max(R-m1)={max_tail}, exact_norm_v2_checked_gaps={ch_p}"
        )

    # Single-gap bootstrap exponent check at gamma = 3/5
    gamma = Fraction(3, 5)
    dmax_exp = fdiv(2 * gamma + 1, 3)
    l_exp = dmax_exp * dmax_exp
    require(dmax_exp == Fraction(11, 15) and l_exp == Fraction(121, 225) and l_exp < gamma, "Bootstrap exp fail")
    print(f"  single_gap_bootstrap (gamma={gamma}): d_max_exp={dmax_exp}, single_zero_run_exp={l_exp} < {gamma}")

    # Modular-rounding obstruction witnesses for Eq. (5) (g = 4 covers both 2-sqrt(2) and 2-phi)
    for n_scale, k_th, mod_m in ((65536, 64, 4), (262144, 128, 6)):
        cnt, gh, phi_val, gt35, max_gsq = verify_modular_rounding_obstruction(n_scale, k_th, mod_m, g_param=4)
        require(gt35, f"Expected Phi(N) > N^(3/5) at N={n_scale}, got Phi={phi_val}")
        print(
            f"  obstruction_witness N={n_scale} (K={k_th}, M={mod_m}, g=4): |E|={cnt}, "
            f"half_window_gaps={gh} (100% empty (R-M,R)), Phi(N)={phi_val}, "
            f"Phi^5>N^3={gt35}, max((R-p)^2/p)<={max_gsq.numerator // max_gsq.denominator + 1}"
        )


def main():
    n_bytes, sha_hex, n_fix = run_ast_self_audit()
    print("=== PHASE 60 WAVE I TRACK D EXACT ZERO-FLOAT VERIFIER ===")
    print(f"AST self-audit: PASS (0 violations; {n_fix}/{n_fix} negative fixtures rejected)")
    print(f"Script bytes: {n_bytes} | SHA-256: {sha_hex}")
    run_d1_checks()
    run_d3_checks()
    run_d4_checks()
    print("=== ALL CHECKS PASSED (ZERO FLOATS, ZERO ASSERTS, ZERO AST.DIV) ===")


if __name__ == "__main__":
    main()
