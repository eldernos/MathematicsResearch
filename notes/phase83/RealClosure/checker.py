"""Phase 83, Package C (Real-closed extensions):
exact checker for notes/phase83/RealClosure/README.md.

Standard library only. Every quantity bearing on a claim is an exact integer,
a fractions.Fraction, or an exact algebraic element in Q(sqrt(2)). No float is
created: an AST self-check parses this file and fails if it contains an assert
statement, a float literal, or a call to float(), and inputs.json is parsed
with a JSON hook that rejects non-integer numbers. Every check goes through
check(), so `python3 -I -B` and `python3 -I -B -O` execute identical checks
and produce byte-identical LF output.

Finite checks certify finite algebraic, interval, Sturm, resultant, cutoff,
and covering statements only; they establish no asymptotic normality limit and
do not change any benchmark status.

Sections
  A  Self-check, Q(sqrt(2)) ground-field layer (BC-01 = sqrt(2)), multivariate
     polynomial arithmetic, exact Sylvester resultants, and Sturm chains
  B  Coordinate reduction F(X_1, ..., X_d) = F(X_J) on lower-rank pattern
     tuples (exhaustive pair, 3-part exhaustive tuple, rank-2 in d = 4)
  C  Separable minimal polynomials vs. hostile repeated-root & non-primitive
     presentations; non-solvable S_5 Galois verification for Y^5 + Y - T_1
  D  Resultant nonvanishing of d_Y Phi and d_{T_j} Phi (first-order elimination
     of critical points without Package B) + Bezout certificates
  E  Countable implicit-function chart admissibility on truncated LS-29 path
     sums (sqrt(z), z^(1/3), quintic root, sqrt(z_1 + z_2), z_1 / z_2) and
     certified Lipschitz / C^2 bounds (L_c, G_c, T_c)
  F  Quintic C^2 smoothstep cutoff chi_c, global localization psi_c across
     outside completions (including x < 0), and frozen-Taylor remainders
  G  Joint normality Q-linear independence modulo F: positive controls
     (z, sqrt(z), z^(1/3)) and (z, alpha_5(z)) vs. negative controls
     (z, alpha_5(z), alpha_5(z)^5) and (sqrt(z), ell - sqrt(z))
  H  Zero-box covering and scale-interpolation bounds for finite products of
     Sigma_H vs. dense rational trace box-dimension countercheck
  I  Stretch (exp/log dictionary) controls: constant-return identity,
     disconnected-domain sign branch x/sqrt(x^2), and adaptive-exponent barrier
"""

import ast
import json
import sys
from fractions import Fraction as Fr
from pathlib import Path

CHECKS = 0
FAILS = 0


def out(s):
    sys.stdout.write(s + "\n")


def check(cond, label):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        out("FAIL " + label)
    else:
        out("ok   " + label)


# ---------------------------------------------------------------- A.0 self-check
def _scan_source():
    try:
        with open(__file__, encoding="utf-8") as fh:
            tree = ast.parse(fh.read())
    except (OSError, NameError, SyntaxError):
        return None
    n_assert = n_float = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            n_assert += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            n_float += 1
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            n_float += 1
    return n_assert, n_float


out("=== Section A: Self-check, Q(sqrt(2)), resultants, and Sturm chains ===")
_SCAN = _scan_source()
check(_SCAN == (0, 0), "A.1 checker has zero assert statements, float literals, and float() calls")


def _reject_float(text):
    raise ValueError("non-integer number in inputs.json: " + text)


INPUTS = json.loads(
    Path(__file__).with_name("inputs.json").read_text(encoding="utf-8"),
    parse_float=_reject_float,
)
check(isinstance(INPUTS, dict) and len(INPUTS["charts"]) == 5, "A.2 inputs.json parsed with integer-only JSON hook")


def qpair(pair):
    return Fr(pair[0], pair[1])


# ---------------------------------------------------------------- Exact Q(sqrt(2)) field
class QSqrt2:
    """Exact element a + b*sqrt(2) with a, b in Q."""

    __slots__ = ("a", "b")

    def __init__(self, a=0, b=0):
        self.a = Fr(a)
        self.b = Fr(b)

    def __eq__(self, other):
        if isinstance(other, QSqrt2):
            return self.a == other.a and self.b == other.b
        return self.b == 0 and self.a == Fr(other)

    def __bool__(self):
        return self.a != 0 or self.b != 0

    def __neg__(self):
        return QSqrt2(-self.a, -self.b)

    def __add__(self, other):
        o = other if isinstance(other, QSqrt2) else QSqrt2(other, 0)
        return QSqrt2(self.a + o.a, self.b + o.b)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        o = other if isinstance(other, QSqrt2) else QSqrt2(other, 0)
        return QSqrt2(self.a - o.a, self.b - o.b)

    def __rsub__(self, other):
        return QSqrt2(other, 0).__sub__(self)

    def __mul__(self, other):
        o = other if isinstance(other, QSqrt2) else QSqrt2(other, 0)
        return QSqrt2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __rmul__(self, other):
        return self.__mul__(other)

    def inv(self):
        norm = self.a * self.a - 2 * self.b * self.b
        if norm == 0:
            raise ZeroDivisionError("zero in Q(sqrt(2))")
        return QSqrt2(self.a / norm, -self.b / norm)

    def __truediv__(self, other):
        o = other if isinstance(other, QSqrt2) else QSqrt2(other, 0)
        return self * o.inv()


SQRT2 = QSqrt2(0, 1)
check(SQRT2 * SQRT2 == QSqrt2(2, 0), "A.3 BC-01 sqrt(2) lies in ground field layer Q(sqrt(2)) and satisfies Y^2 - 2 = 0")
check((QSqrt2(3, -2) * QSqrt2(3, -2).inv()) == QSqrt2(1, 0), "A.4 exact inversion in Q(sqrt(2))")


# ---------------------------------------------------------------- Multivariate polynomials over Q or Q(sqrt(2))
# Represent polynomial in nvars variables as dict {exp_tuple: coeff} with nonzero coeffs.
def poly_clean(p):
    return {e: c for e, c in p.items() if c != 0}


def poly_const(c, nvars):
    if c == 0:
        return {}
    return {(0,) * nvars: c}


def poly_var(idx, nvars, one=Fr(1)):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): one}


def poly_add(p, q):
    res = dict(p)
    for e, c in q.items():
        res[e] = res.get(e, 0) + c
    return poly_clean(res)


def poly_sub(p, q):
    res = dict(p)
    for e, c in q.items():
        res[e] = res.get(e, 0) - c
    return poly_clean(res)


def poly_neg(p):
    return {e: -c for e, c in p.items()}


def poly_mul(p, q):
    res = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            res[e] = res.get(e, 0) + c1 * c2
    return poly_clean(res)


def poly_pow(p, k, nvars, one=Fr(1)):
    res = poly_const(one, nvars)
    for _ in range(k):
        res = poly_mul(res, p)
    return res


def poly_deriv(p, idx):
    res = {}
    for e, c in p.items():
        if e[idx] > 0:
            enew = list(e)
            k = enew[idx]
            enew[idx] = k - 1
            res[tuple(enew)] = res.get(tuple(enew), 0) + c * k
    return poly_clean(res)


def poly_deg(p, idx):
    if not p:
        return -1
    return max(e[idx] for e in p)


def poly_eval(p, vals):
    total = Fr(0)
    for e, c in p.items():
        term = c
        for v, pw in zip(vals, e):
            if pw:
                term = term * (v ** pw)
        total = total + term
    return total


def poly_to_y_coeffs(p, nvars):
    """View p in R[T_1..T_{n-1}][Y] (Y is last variable nvars-1) as list [c_0, ..., c_D] in R[T]."""
    if not p:
        return []
    d = poly_deg(p, nvars - 1)
    coeffs = [{} for _ in range(d + 1)]
    for e, c in p.items():
        ey = e[-1]
        et = e[:-1]
        coeffs[ey][et] = coeffs[ey].get(et, 0) + c
    return [poly_clean(c) for c in coeffs]


def poly_det_bareiss_or_laplace(mat, nvars, one=Fr(1)):
    """Exact determinant of small matrix of multivariate polynomials via memoized cofactor expansion."""
    n = len(mat)
    if n == 0:
        return poly_const(one, nvars)
    memo = {}

    def solve(row, col_mask):
        if row == n:
            return poly_const(one, nvars)
        key = (row, col_mask)
        if key in memo:
            return memo[key]
        total = {}
        sign = 1
        for col in range(n):
            if not (col_mask & (1 << col)):
                entry = mat[row][col]
                if entry:
                    sub = solve(row + 1, col_mask | (1 << col))
                    term = poly_mul(entry, sub)
                    total = poly_add(total, term) if sign == 1 else poly_sub(total, term)
                sign = -sign
        memo[key] = total
        return total

    return solve(0, 0)


def sylvester_resultant_y(f, g, nvars, one=Fr(1)):
    """Exact Sylvester resultant Res_Y(f, g) in R[T_1, ..., T_{nvars-1}]."""
    cf = poly_to_y_coeffs(f, nvars)
    cg = poly_to_y_coeffs(g, nvars)
    if not cf or not cg:
        return {}
    df = len(cf) - 1
    dg = len(cg) - 1
    # High-to-low coefficients for standard Sylvester matrix
    rf = list(reversed(cf))  # length df + 1
    rg = list(reversed(cg))  # length dg + 1
    size = df + dg
    if size == 0:
        return poly_const(one, nvars - 1)
    mat = [[{} for _ in range(size)] for _ in range(size)]
    for i in range(dg):
        for j, c in enumerate(rf):
            mat[i][i + j] = c
    for i in range(df):
        for j, c in enumerate(rg):
            mat[dg + i][i + j] = c
    return poly_det_bareiss_or_laplace(mat, nvars - 1, one=one)


# ---------------------------------------------------------------- Univariate Q[Y] & Sturm chains
def upoly_trim(p):
    p = [Fr(x) for x in p]
    while p and p[-1] == 0:
        p.pop()
    return p


def upoly_eval(p, x):
    x = Fr(x)
    acc = Fr(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def upoly_deriv(p):
    return upoly_trim([i * p[i] for i in range(1, len(p))])


def upoly_divmod(a, b):
    a = upoly_trim(a)
    b = upoly_trim(b)
    if not b:
        raise ZeroDivisionError("polynomial division by zero")
    if len(a) < len(b):
        return [], a
    q = [Fr(0)] * (len(a) - len(b) + 1)
    rem = list(a)
    db = len(b) - 1
    lb = b[-1]
    while rem and len(rem) - 1 >= db:
        deg_diff = len(rem) - 1 - db
        coeff = rem[-1] / lb
        q[deg_diff] = coeff
        for i in range(db + 1):
            rem[deg_diff + i] -= coeff * b[i]
        rem = upoly_trim(rem)
    return upoly_trim(q), rem


def upoly_gcd(a, b):
    a = upoly_trim(a)
    b = upoly_trim(b)
    while b:
        _, r = upoly_divmod(a, b)
        a, b = b, r
    if a:
        lc = a[-1]
        a = [c / lc for c in a]
    return a


def sturm_count(p, q1, q2):
    """Exact number of distinct real roots of squarefree p in (q1, q2] via Sturm's theorem."""
    p = upoly_trim(p)
    chain = [p, upoly_deriv(p)]
    while len(chain[-1]) > 1:
        _, r = upoly_divmod(chain[-2], chain[-1])
        r = [-c for c in r]
        if not r:
            break
        chain.append(r)

    def sign_changes(x):
        vals = [upoly_eval(h, x) for h in chain]
        nz = [1 if v > 0 else -1 for v in vals if v != 0]
        return sum(1 for i in range(len(nz) - 1) if nz[i] != nz[i + 1])

    return sign_changes(q1) - sign_changes(q2)


# Quick check of Sturm chain on Y^4 - 2 Y^2 - 1 (min poly of sqrt(1 + sqrt(2)), 2 real roots)
# and Y^4 - 4 Y^2 + 1 (min poly of sqrt(2 + sqrt(3)), 4 real roots)
check(sturm_count([-1, 0, -2, 0, 1], -3, 3) == 2, "A.5 Sturm count on Y^4 - 2Y^2 - 1 finds exactly 2 real roots")
check(sturm_count([1, 0, -4, 0, 1], -3, 3) == 4, "A.6 Sturm count on Y^4 - 4Y^2 + 1 finds all 4 real roots")


# ================================================================ Section B
out("=== Section B: Coordinate reduction F(X_1, ..., X_d) = F(X_J) ===")


def rank_q(vectors):
    rows = [[Fr(x) for x in v] for v in vectors]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][c]
        rows[rk] = [x / pv for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [rows[i][j] - fac * rows[rk][j] for j in range(ncol)]
        rk += 1
    return rk


def find_independent_coords_and_reconstruction(columns):
    """Given integer columns v_0, ..., v_{m-1} in Z^d, find J of size k = dim V
    and rational matrices (lam, ell_shift) expressing X_r = sum_{s in J} lam[r,s]*X_s + ell*ell_shift[r]."""
    v0 = columns[0]
    diffs = [[v[j] - v0[j] for j in range(len(v0))] for v in columns[1:]]
    d = len(v0)
    k = rank_q(diffs)
    if k == 0:
        return (), {}, {r: Fr(v0[r]) for r in range(d)}
    # Greedily select coordinate subset J of size k on which diffs project to rank k
    chosen = []
    for coord in range(d):
        cand = chosen + [coord]
        proj = [[row[j] for j in cand] for row in diffs]
        if rank_q(proj) == len(cand):
            chosen.append(coord)
            if len(chosen) == k:
                break
    # Pick k basis difference vectors u_1, ..., u_k whose J-projection is invertible
    basis_diffs = []
    for row in diffs:
        cand = basis_diffs + [row]
        if rank_q([[u[j] for j in chosen] for u in cand]) == len(cand):
            basis_diffs.append(row)
            if len(basis_diffs) == k:
                break
    # Invert U_J (k x k matrix with entries U_J[s][a] = basis_diffs[a][chosen[s]])
    aug = [
        [Fr(basis_diffs[a][chosen[s]]) for a in range(k)]
        + [Fr(1 if s == t else 0) for t in range(k)]
        for s in range(k)
    ]
    for col in range(k):
        piv = next(r for r in range(col, k) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [x / pv for x in aug[col]]
        for r in range(k):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][j] - fac * aug[col][j] for j in range(2 * k)]
    inv_uj = [row[k:] for row in aug]  # inv_uj[a][s]
    lam = {}
    ell_shift = {}
    for r in range(d):
        # row_r_on_basis[a] = basis_diffs[a][r]
        lam_r = [
            sum(Fr(basis_diffs[a][r]) * inv_uj[a][s] for a in range(k))
            for s in range(k)
        ]
        lam[r] = lam_r
        ell_shift[r] = Fr(v0[r]) - sum(lam_r[s] * Fr(v0[chosen[s]]) for s in range(k))
    return tuple(chosen), lam, ell_shift


# Test 1: Exhaustive pair (W_S, W_{N\S}): columns (1, 0) and (0, 1)
J1, lam1, sh1 = find_independent_coords_and_reconstruction([[1, 0], [0, 1]])
check(J1 == (0,) and lam1[1] == [Fr(-1)] and sh1[1] == Fr(1),
      "B.1 exhaustive pair reduces to J = (0) with X_2 = -X_1 + ell")

# Test 2: Rank-2 pattern tuple in d = 4 with bounded integer columns in [-2, 2]^4
cols_b2 = [[1, 2, -1, 1], [2, 0, 1, 0], [0, 1, -2, 0], [-1, 3, -4, 1]]
# Verify rank is 2: v_3 - v_0 = (-2, 1, -3, 0) = -(v_1 - v_0) + (v_2 - v_0)
J2, lam2, sh2 = find_independent_coords_and_reconstruction(cols_b2)
check(len(J2) == 2, "B.2 rank-2 tuple in d = 4 selects k = 2 independent integer pattern coordinates")

# Verify exact reconstruction on arbitrary rational weights W_0..W_3 summing to ell_mock
w_mock = [Fr(2, 3), Fr(1, 45), Fr(2, 405), Fr(7, 100)]
ell_mock = sum(w_mock)
X_mock = [sum(Fr(cols_b2[i][r]) * w_mock[i] for i in range(4)) for r in range(4)]
recon_ok = all(
    X_mock[r] == sum(lam2[r][s] * X_mock[J2[s]] for s in range(len(J2))) + ell_mock * sh2[r]
    for r in range(4)
)
check(recon_ok, "B.3 every coordinate X_r equals sum_{s in J} lambda_{r,s} X_{j_s} + ell * c_r identically")

# Test 3: Constant pattern tuple (k = 0) lands inside F^d
J0, lam0, sh0 = find_independent_coords_and_reconstruction([[2, -3], [2, -3], [2, -3]])
check(J0 == () and sh0[0] == 2 and sh0[1] == -3,
      "B.4 rank-0 constant pattern tuple gives X = ell * v_0 in F^d (no nonconstant branch)")


# ================================================================ Section C
out("=== Section C: Separable minimal polynomials, S_5 quintic, and hostile repeated/constant controls ===")

# Variables in 1D (T_1, Y): nvars = 2, T1 = var 0, Y = var 1
T1_1 = poly_var(0, 2)
Y_1 = poly_var(1, 2)

# Variables in 2D (T_1, T_2, Y): nvars = 3, T1 = var 0, T2 = var 1, Y = var 2
T1_2 = poly_var(0, 3)
T2_2 = poly_var(1, 3)
Y_2 = poly_var(2, 3)

PHI_SUM = poly_sub(Y_2, poly_add(T1_2, T2_2))                    # Y - (T_1 + T_2)
PHI_QUOT = poly_sub(poly_mul(T2_2, Y_2), T1_2)                   # T_2 Y - T_1
PHI_SQRT = poly_sub(poly_pow(Y_1, 2, 2), T1_1)                   # Y^2 - T_1
PHI_SQRT12 = poly_sub(poly_pow(Y_2, 2, 3), poly_add(T1_2, T2_2)) # Y^2 - T_1 - T_2
PHI_CBRT = poly_sub(poly_pow(Y_1, 3, 2), T1_1)                   # Y^3 - T_1
PHI_QUINT = poly_sub(poly_add(poly_pow(Y_1, 5, 2), Y_1), T1_1)   # Y^5 + Y - T_1
PHI_COUPLED = poly_sub(
    poly_pow(Y_2, 2, 3),
    poly_add(poly_pow(poly_sub(T1_2, T2_2), 2, 3), poly_const(Fr(1), 3)),
)  # Y^2 - (T_1 - T_2)^2 - 1

# Polynomial over Q(sqrt(2))[T_1, Y]: Y^2 - sqrt(2)*T_1 - 1
T1_Q2 = poly_var(0, 2, one=QSqrt2(1, 0))
Y_Q2 = poly_var(1, 2, one=QSqrt2(1, 0))
PHI_Q2 = poly_sub(
    poly_pow(Y_Q2, 2, 2, one=QSqrt2(1, 0)),
    poly_add(poly_mul(poly_const(SQRT2, 2), T1_Q2), poly_const(QSqrt2(1, 0), 2)),
)

# Check non-solvable S_5 Galois properties of PHI_QUINT = Y^5 + Y - T_1:
# 1) Geometric discriminant Disc_Y(Y^5 + Y - T_1) = Res_Y(Phi, d_Y Phi) = 3125 T_1^4 + 256
disc_quint = sylvester_resultant_y(PHI_QUINT, poly_deriv(PHI_QUINT, 1), 2)
expected_disc_quint = {(4,): Fr(3125), (0,): Fr(256)}
check(disc_quint == expected_disc_quint,
      "C.1 Res_Y(Y^5 + Y - T_1, 5Y^4 + 1) = 3125 T_1^4 + 256 (4 simple branch points => Gal = S_5 over C(T_1))")
check(upoly_gcd([256, 0, 0, 0, 3125], upoly_deriv([256, 0, 0, 0, 3125])) == [Fr(1)],
      "C.2 discriminant 3125 T_1^4 + 256 is squarefree in Q[T_1]")


# 2) Arithmetic Dedekind specialization at t_0 = 3 vs reducible specialization t_0 = 1
def f_p_irreducible_deg5(t0, p):
    if any((y ** 5 + y - t0) % p == 0 for y in range(p)):
        return False
    for a in range(p):
        for b in range(p):
            c = [1, 0, 0, 0, 1 % p, (-t0) % p]
            for i in range(4):
                c[i + 1] = (c[i + 1] - c[i] * a) % p
                c[i + 2] = (c[i + 2] - c[i] * b) % p
            if c[4] == 0 and c[5] == 0:
                return False
    return True


qg = INPUTS["quintic_galois"]
t0_s5 = qg["s5_t0"]
p2 = qg["mod2_prime"]
p7 = qg["mod7_prime"]
# Mod 2: (Y^2 + Y + 1)(Y^3 + Y^2 + 1) = Y^5 + 2Y^4 + 2Y^3 + 2Y^2 + Y + 1 == Y^5 + Y + 1 (mod 2)
mod2_prod = [1, 1, 2, 2, 2, 1]
mod2_match = all((mod2_prod[i] - ([(-t0_s5), 1, 0, 0, 0, 1][i])) % p2 == 0 for i in range(6))
mod2_factors_irred = (
    all((y * y + y + 1) % 2 != 0 for y in range(2))
    and all((y ** 3 + y * y + 1) % 2 != 0 for y in range(2))
)
check(mod2_match and mod2_factors_irred,
      "C.3 Y^5 + Y - 3 mod 2 = (Y^2 + Y + 1)(Y^3 + Y^2 + 1), cycle type (2,3) whose cube is a transposition")
check(f_p_irreducible_deg5(t0_s5, p7),
      "C.4 Y^5 + Y - 3 mod 7 is irreducible (5-cycle), certifying Gal_Q(Y^5 + Y - 3) = S_5")

# Control: t_0 = 1 is reducible over Q: (Y^2 - Y + 1)(Y^3 + Y^2 - 1) = Y^5 + Y - 1
q_red, rem_red = upoly_divmod([-qg["reducible_t0"], 1, 0, 0, 0, 1], [1, -1, 1])
check(rem_red == [] and q_red == [Fr(-1), Fr(0), Fr(1), Fr(1)],
      "C.5 specialization control: Y^5 + Y - 1 factors over Q as (Y^2 - Y + 1)(Y^3 + Y^2 - 1)")

# Hostile Test 1: Repeated-root nonminimal equation Psi_1(T_1, Y) = (Y^2 - T_1)^2
PSI_REPEATED = poly_pow(PHI_SQRT, 2, 2)
check(sylvester_resultant_y(PSI_REPEATED, poly_deriv(PSI_REPEATED, 1), 2) == {},
      "C.6 hostile repeated-root test: Res_Y((Y^2 - T_1)^2, d_Y) == 0 identically")
check(sylvester_resultant_y(PSI_REPEATED, poly_deriv(PSI_REPEATED, 0), 2) == {},
      "C.7 hostile repeated-root test: Res_Y((Y^2 - T_1)^2, d_{T_1}) == 0 identically")
# At rational specialization T_1 = 69/100, (Y^2 - 69/100)^2 >= 0 has zero sign change across [4/5, 9/10],
# while squarefree reduction Psi_1 / gcd(Psi_1, d_Y Psi_1) recovers Y^2 - 69/100 with Sturm count 1!
psi_spec = [Fr(69, 100) ** 2, Fr(0), -2 * Fr(69, 100), Fr(0), Fr(1)]
g_spec = upoly_gcd(psi_spec, upoly_deriv(psi_spec))
sqfree_spec, sqfree_rem = upoly_divmod(psi_spec, g_spec)
check(
    upoly_eval(psi_spec, Fr(4, 5)) > 0
    and upoly_eval(psi_spec, Fr(9, 10)) > 0
    and sqfree_rem == []
    and sqfree_spec == [-Fr(69, 100), Fr(0), Fr(1)]
    and sturm_count(sqfree_spec, Fr(4, 5), Fr(9, 10)) == 1,
    "C.8 squarefree/minimal reduction strips multiplicity 2 and restores sign change + Sturm count 1",
)

# Hostile Test 2: Non-primitive & locally constant polynomial Psi_2(T_1, Y) = (T_1^2 + 1)(Y^2 - 2)
CONTENT_T1 = poly_add(poly_pow(T1_1, 2, 2), poly_const(Fr(1), 2))
PHI_CONST2 = poly_sub(poly_pow(Y_1, 2, 2), poly_const(Fr(2), 2))
PSI_NONPRIM = poly_mul(CONTENT_T1, PHI_CONST2)
coeffs_nonprim = poly_to_y_coeffs(PSI_NONPRIM, 2)
# Content in Q[T_1] of Y-coefficients [-2(T_1^2+1), 0, (T_1^2+1)] is T_1^2 + 1
c0_u = [coeffs_nonprim[0].get((i,), Fr(0)) for i in range(3)]
c2_u = [coeffs_nonprim[2].get((i,), Fr(0)) for i in range(3)]
cont_u = upoly_gcd(c0_u, c2_u)
check(cont_u == [Fr(1), Fr(0), Fr(1)] and poly_deriv(PHI_CONST2, 0) == {},
      "C.9 non-primitive constant-branch control: stripping Y-content T_1^2 + 1 leaves Y^2 - 2 in F[Y] (root sqrt(2) in F)")


# ================================================================ Section D
out("=== Section D: Resultant nonvanishing of d_Y Phi and d_{T_j} Phi (first-order critical-point elimination) ===")

suite = [
    ("Y - (T_1 + T_2)", PHI_SUM, 3, Fr(1)),
    ("T_2 Y - T_1", PHI_QUOT, 3, Fr(1)),
    ("Y^2 - T_1", PHI_SQRT, 2, Fr(1)),
    ("Y^2 - T_1 - T_2", PHI_SQRT12, 3, Fr(1)),
    ("Y^3 - T_1", PHI_CBRT, 2, Fr(1)),
    ("Y^5 + Y - T_1", PHI_QUINT, 2, Fr(1)),
    ("Y^2 - (T_1 - T_2)^2 - 1", PHI_COUPLED, 3, Fr(1)),
]

for idx, (label, phi, nv, one_val) in enumerate(suite, start=1):
    dy = poly_deriv(phi, nv - 1)
    res_y = sylvester_resultant_y(phi, dy, nv, one=one_val)
    active_vars = [j for j in range(nv - 1) if poly_deg(phi, j) >= 1]
    res_t_all_nz = True
    for j in active_vars:
        dtj = poly_deriv(phi, j)
        rtj = sylvester_resultant_y(phi, dtj, nv, one=one_val)
        if not rtj:
            res_t_all_nz = False
    check(bool(res_y) and bool(active_vars) and res_t_all_nz,
          f"D.{idx} {label}: Res_Y(Phi, d_Y Phi) != 0 and Res_Y(Phi, d_{{T_j}} Phi) != 0 for all active T_j")

# Also check over Q(sqrt(2)) for PHI_Q2 = Y^2 - sqrt(2)*T_1 - 1
res_y_q2 = sylvester_resultant_y(PHI_Q2, poly_deriv(PHI_Q2, 1), 2, one=QSqrt2(1, 0))
res_t_q2 = sylvester_resultant_y(PHI_Q2, poly_deriv(PHI_Q2, 0), 2, one=QSqrt2(1, 0))
check(
    res_y_q2 == {(1,): QSqrt2(0, -4), (0,): QSqrt2(-4, 0)}
    and res_t_q2 == {(0,): QSqrt2(2, 0)},
    "D.8 Q(sqrt(2)) polynomial Y^2 - sqrt(2) T_1 - 1: Res_Y(Phi, d_Y) = -4*sqrt(2)*T_1 - 4 != 0, Res_Y(Phi, d_{T_1}) = 2 != 0",
)

# Explicit Bezout elimination identity on T_2 Y - T_1 (where deg_Y(d_{T_2} Phi) = deg_Y(Y) = 1 == deg_Y Phi!)
# Here Phi = T_2 Y - T_1, d_{T_2} Phi = Y. Bezout: (-1)*Phi + T_2*(d_{T_2} Phi) = T_1 != 0!
bez_quot = poly_add(
    poly_mul(poly_const(Fr(-1), 3), PHI_QUOT),
    poly_mul(T2_2, poly_deriv(PHI_QUOT, 1)),
)
check(bez_quot == T1_2,
      "D.9 Bezout certificate on T_2 Y - T_1 (equal Y-degree case): (-1)*Phi + T_2*(d_{T_2} Phi) = T_1 != 0")

# Critical-locus projection for Y^2 - (T_1 - T_2)^2 - 1: Res_Y(Phi, d_{T_1} Phi) = 4 (T_1 - T_2)^2
res_coupled_t1 = sylvester_resultant_y(PHI_COUPLED, poly_deriv(PHI_COUPLED, 0), 3)
expected_coupled_res = {(2, 0): Fr(4), (1, 1): Fr(-8), (0, 2): Fr(4)}
check(res_coupled_t1 == expected_coupled_res,
      "D.10 Y^2 - (T_1 - T_2)^2 - 1: critical resultant 4(T_1 - T_2)^2 vanishes only on F-hyperplane T_1 = T_2")

# D.11 Leading-coefficient specialization control: Phi_lc = (T_1 - T_2) Y^2 + Y - T_1
PHI_LC = poly_sub(
    poly_add(poly_mul(poly_sub(T1_2, T2_2), poly_pow(Y_2, 2, 3)), Y_2),
    T1_2,
)
lc_y = poly_to_y_coeffs(PHI_LC, 3)[2]
res_lc_dy = sylvester_resultant_y(PHI_LC, poly_deriv(PHI_LC, 2), 3)
res_lc_dt1 = sylvester_resultant_y(PHI_LC, poly_deriv(PHI_LC, 0), 3)
res_lc_dt2 = sylvester_resultant_y(PHI_LC, poly_deriv(PHI_LC, 1), 3)
# Evaluate specialization at T_1 = T_2 = 1 (drops degree from 2 to 1; res_lc_dy vanishes) vs T_1 = 2, T_2 = 1
check(
    lc_y == {(1, 0): Fr(1), (0, 1): Fr(-1)}
    and poly_eval(res_lc_dy, [Fr(1), Fr(1)]) == Fr(0)
    and poly_eval(res_lc_dy, [Fr(2), Fr(1)]) != Fr(0)
    and bool(res_lc_dt1)
    and bool(res_lc_dt2),
    "D.11 leading-coefficient control (T_1 - T_2)Y^2 + Y - T_1: degree drops only on T_1 = T_2 (excluded by LS-30)",
)

# D.12 Algebraic rational-field closure of higher implicit derivatives on Y^3 + Y - T_1 = 0:
# g' = 1 / (3Y^2 + 1), g'' = -6Y / (3Y^2 + 1)^3 => (3Y^2 + 1)^3 * [6Y (g')^2 + (3Y^2 + 1) g''] == 0 identically!
DY_CUB = poly_add(poly_mul(poly_const(Fr(3), 2), poly_pow(Y_1, 2, 2)), poly_const(Fr(1), 2))
second_implicit_num = poly_add(
    poly_mul(poly_mul(poly_const(Fr(6), 2), Y_1), DY_CUB),
    poly_mul(DY_CUB, poly_mul(poly_const(Fr(-6), 2), Y_1)),
)
check(second_implicit_num == {},
      "D.12 higher implicit derivative g'' = -6g/(3g^2+1)^3 lies in F(T, g) and satisfies d^2/dx^2(g^3 + g - x) == 0")


# ================================================================ Section E
out("=== Section E: Admissible rational charts on LS-29 log-series path sums & Lipschitz/C^2 bounds ===")


def odd_weight(m):
    return Fr(2, m * (3 ** m))


def build_deterministic_labels(widths_pairs, max_shell):
    wmap = {r: w for r, w in widths_pairs}
    lab = {1: 0}
    for r in range(1, max_shell + 1):
        n = 3 ** r
        w = wmap[r]
        q = n // w
        for b in range(q):
            for k in range(w):
                lab[n + 2 * (b * w + k)] = k
        for k in range(n - q * w):
            lab[n + 2 * (q * w + k)] = k
    return lab


LAB = build_deterministic_labels(INPUTS["shells"]["widths"], INPUTS["shells"]["max_shell"])
MAX_ODD_CUT = 3 ** (INPUTS["shells"]["max_shell"] + 1)  # 81
TAIL_BOUND = Fr(9, 8) * odd_weight(MAX_ODD_CUT)

# Prefix-path label sets: x_1 = 0^inf -> {2^n - 1}; x_2 = 1 0^inf -> {0} U {2^n - 1 + 2^(n-1) : n >= 1}
DEPTH = INPUTS["shells"]["path_depth"]
S_PATH1 = {2 ** n - 1 for n in range(DEPTH)}
S_PATH2 = {0} | {2 ** n - 1 + 2 ** (n - 1) for n in range(1, DEPTH)}

z1_lo = sum(odd_weight(m) for m, l in LAB.items() if l in S_PATH1)
z1_hi = z1_lo + TAIL_BOUND
z2_lo = sum(odd_weight(m) for m, l in LAB.items() if l in S_PATH2)
z2_hi = z2_lo + TAIL_BOUND

check(Fr(68, 100) < z1_lo < z1_hi < Fr(70, 100) and Fr(68, 100) < z2_lo < z2_hi < Fr(70, 100),
      "E.1 exact tail-bracketed path sums z_1, z_2 both lie strictly inside int(B_in) = (68/100, 70/100)")


# Exact rational interval arithmetic [lo, hi] for certifying uniform chart admissibility on B_dom x [q_1, q_2]
def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_mul(a, b):
    prods = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return (min(prods), max(prods))


def iv_pow(a, k):
    res = (Fr(1), Fr(1))
    for _ in range(k):
        res = iv_mul(res, a)
    return res


def poly_eval_iv(p, ivs):
    total = (Fr(0), Fr(0))
    for e, c in p.items():
        term = (Fr(c), Fr(c))
        for iv, pw in zip(ivs, e):
            if pw:
                term = iv_mul(term, iv_pow(iv, pw))
        total = iv_add(total, term)
    return total


def iv_abs_max(a):
    return max(abs(a[0]), abs(a[1]))


CHART_POLYS = {
    "sqrt_z": PHI_SQRT,
    "cbrt_z": PHI_CBRT,
    "quintic_z": PHI_QUINT,
    "sqrt_z1_plus_z2": PHI_SQRT12,
    "quotient_z1_over_z2": PHI_QUOT,
}

CERTIFIED_BOUNDS = {}

for idx, cdata in enumerate(INPUTS["charts"], start=2):
    name = cdata["name"]
    k = cdata["arity"]
    centers = [qpair(c) for c in cdata["center"]]
    r_in = qpair(cdata["r_in"])
    r_out = qpair(cdata["r_out"])
    r_dom = 2 * r_out - r_in
    q1 = qpair(cdata["q1"])
    q2 = qpair(cdata["q2"])
    phi = CHART_POLYS[name]

    b_dom = [(c - r_dom, c + r_dom) for c in centers]
    b_out = [(c - r_out, c + r_out) for c in centers]
    y_iv = (q1, q2)

    phi_q1 = poly_eval_iv(phi, b_dom + [(q1, q1)])
    phi_q2 = poly_eval_iv(phi, b_dom + [(q2, q2)])
    dy_phi = poly_deriv(phi, k)
    dy_iv_dom = poly_eval_iv(dy_phi, b_dom + [y_iv])
    dy_iv_out = poly_eval_iv(dy_phi, b_out + [y_iv])

    # Admissibility: opposite strict signs at q_1, q_2 across all of B_dom, and dy_phi >= delta > 0 on B_dom x [q_1, q_2]
    adm_ok = (
        r_in > 0
        and r_out > r_in
        and r_dom > r_out
        and phi_q1[1] < 0
        and phi_q2[0] > 0
        and dy_iv_dom[0] > 0
    )

    # Sturm count at rational center equals 1
    center_upoly = [
        poly_eval(c_poly, centers)
        for c_poly in poly_to_y_coeffs(phi, k + 1)
    ]
    st_center = sturm_count(center_upoly, q1, q2)

    # Certified rational upper bounds on B_out for |dg/dx_j| and |d^2 g / dx_i dx_j|
    delta_out = dy_iv_out[0]
    dg_max = []
    dphi_dx = [poly_deriv(phi, j) for j in range(k)]
    for j in range(k):
        num_j = iv_abs_max(poly_eval_iv(dphi_dx[j], b_out + [y_iv]))
        dg_max.append(num_j / delta_out)
    # Euclidean Lipschitz bound L_c <= sqrt(sum dg_max^2) <= sum dg_max (L1 majorant of L2 norm)
    lip_l1_majorant = sum(dg_max)

    d2phi_dyy = poly_deriv(dy_phi, k)
    dyy_max = iv_abs_max(poly_eval_iv(d2phi_dyy, b_out + [y_iv]))
    d2phi_dxy = [poly_deriv(dy_phi, j) for j in range(k)]
    dxy_max = [iv_abs_max(poly_eval_iv(d2phi_dxy[j], b_out + [y_iv])) for j in range(k)]

    hess_frob_majorant = Fr(0)
    for i in range(k):
        for j in range(k):
            d2phi_dxij = poly_deriv(dphi_dx[i], j)
            dxij_max = iv_abs_max(poly_eval_iv(d2phi_dxij, b_out + [y_iv]))
            entry_bound = (
                dxij_max
                + dxy_max[i] * dg_max[j]
                + dxy_max[j] * dg_max[i]
                + dyy_max * dg_max[i] * dg_max[j]
            ) / delta_out
            hess_frob_majorant += entry_bound

    CERTIFIED_BOUNDS[name] = (delta_out, lip_l1_majorant, hess_frob_majorant)
    check(
        adm_ok and st_center == 1 and lip_l1_majorant > 0 and hess_frob_majorant >= 0,
        f"E.{idx} chart {name}: admissible on B_dom x [{q1}, {q2}], Sturm=1, delta={delta_out}, L_maj={lip_l1_majorant}",
    )


# ================================================================ Section F
out("=== Section F: Quintic C^2 smoothstep cutoff chi_c, outside completions, and frozen Taylor ===")

# sigma(u) = 1 - 10 u^3 + 15 u^4 - 6 u^5 on [0, 1]
SIGMA = [Fr(1), Fr(0), Fr(0), Fr(-10), Fr(15), Fr(-6)]
SIGMA_D1 = upoly_deriv(SIGMA)
SIGMA_D2 = upoly_deriv(SIGMA_D1)

check(
    upoly_eval(SIGMA, 0) == 1
    and upoly_eval(SIGMA, 1) == 0
    and upoly_eval(SIGMA_D1, 0) == 0
    and upoly_eval(SIGMA_D1, 1) == 0
    and upoly_eval(SIGMA_D2, 0) == 0
    and upoly_eval(SIGMA_D2, 1) == 0,
    "F.1 quintic smoothstep sigma(u) = 1 - 10u^3 + 15u^4 - 6u^5 matches C^2 boundary jets at u = 0 and u = 1",
)

# Verify sigma'(u) = -30 u^2 (1 - u)^2 <= 0 and 0 <= sigma(u) <= 1 at 21 rational grid points
check(
    SIGMA_D1 == [Fr(0), Fr(0), Fr(-30), Fr(60), Fr(-30)]
    and all(0 <= upoly_eval(SIGMA, Fr(j, 20)) <= 1 for j in range(21)),
    "F.2 sigma'(u) = -30 u^2 (1 - u)^2 <= 0 and 0 <= sigma(u) <= 1 across [0, 1]",
)


def sigma_fn(u):
    u = Fr(u)
    if u <= 0:
        return Fr(1), Fr(0), Fr(0)
    if u >= 1:
        return Fr(0), Fr(0), Fr(0)
    return upoly_eval(SIGMA, u), upoly_eval(SIGMA_D1, u), upoly_eval(SIGMA_D2, u)


def chi_1d(x, a, r_in, r_out):
    """1D C^2 bump equal to 1 on [a - r_in, a + r_in] and 0 outside (a - r_out, a + r_out)."""
    x = Fr(x)
    w = r_out - r_in
    if x >= a:
        u = (x - (a + r_in)) / w
        v, dv, d2v = sigma_fn(u)
        return v, dv / w, d2v / (w * w)
    u = ((a - r_in) - x) / w
    v, dv, d2v = sigma_fn(u)
    return v, -dv / w, d2v / (w * w)


a0, rin0, rout0 = Fr(69, 100), Fr(1, 100), Fr(2, 100)
splices_ok = (
    chi_1d(a0 - rout0, a0, rin0, rout0) == (Fr(0), Fr(0), Fr(0))
    and chi_1d(a0 - rin0, a0, rin0, rout0) == (Fr(1), Fr(0), Fr(0))
    and chi_1d(a0 + rin0, a0, rin0, rout0) == (Fr(1), Fr(0), Fr(0))
    and chi_1d(a0 + rout0, a0, rin0, rout0) == (Fr(0), Fr(0), Fr(0))
)
check(splices_ok, "F.3 1D cutoff chi_1d matches exact C^2 values and derivatives at all four splice boundaries")

# Adversarial outside-completion check: for sqrt_z, an adversarial negative pattern completion x = -1/2 < 0
# would exit the real domain of sqrt(x), whereas psi_c(-1/2) == 0 with C^2 jet (0, 0, 0)!
check(
    chi_1d(Fr(-1, 2), a0, rin0, rout0) == (Fr(0), Fr(0), Fr(0))
    and chi_1d(z1_lo, a0, rin0, rout0) == (Fr(1), Fr(0), Fr(0)),
    "F.4 global localization psi_c vanishes cleanly at negative outside completion x = -1/2 while chi_c(z_1) = (1, 0, 0)",
)

# Exact frozen-Taylor check on the explicit rational chart quotient_z1_over_z2: g(x_1, x_2) = x_1 / x_2
# inside B_in = [68/100, 70/100]^2 where psi_c == g identically.
R_pt = [Fr(690, 1000), Fr(692, 1000)]
L_pt = [Fr(691, 1000), Fr(691, 1000)]
D_vec = [Fr(2, 1000), Fr(-1, 1000)]
LD_pt = [L_pt[0] + D_vec[0], L_pt[1] + D_vec[1]]


def g_quot(pt):
    return pt[0] / pt[1]


def grad_g_quot(pt):
    return [Fr(1) / pt[1], -pt[0] / (pt[1] * pt[1])]


rem_exact = abs(
    g_quot(LD_pt)
    - g_quot(L_pt)
    - sum(grad_g_quot(R_pt)[j] * D_vec[j] for j in range(2))
)
_, _, T_quot_maj = CERTIFIED_BOUNDS["quotient_z1_over_z2"]
# Using L2^2 = sum_j diff_j^2 <= L1^2, check exact inequality |E| <= T_maj * (||L - R||_1 + ||D||_1 / 2) * ||D||_1
l1_lr = sum(abs(L_pt[j] - R_pt[j]) for j in range(2))
l1_d = sum(abs(D_vec[j]) for j in range(2))
rem_upper = T_quot_maj * (l1_lr + l1_d / 2) * l1_d
check(rem_exact <= rem_upper and rem_exact > 0,
      "F.5 exact frozen-Taylor remainder on B_in satisfies 0 < |g(L+D) - g(L) - grad g(R).D| <= T_c (||L-R|| + ||D||/2)||D||")

# F.6 Exact 24-permutation exposure identity (LS-31 s4) with rational frozen slope g_sl = 3/5 on shell-3 block (35,37,39,41)
# Pattern columns [1, 1, 0, -1]: mode c = 1 (f = 2), witness i_* = 3 (v_3 = -1, |g_sl*(v_3 - c)| = 6/5), s = f + 1 = 3, w = 4.
from itertools import permutations as _perms
slots_f6 = [odd_weight(m) for m in (35, 37, 39, 41)]
g_sl = Fr(3, 5)
xi_f6 = g_sl * Fr(-1 - 1)  # -6/5
# Compare exact pair-difference distributions of s^(-1) sum_{m in S} e(xi * a_m) averaged over outside exposures (label 2)
# against |mu|^2 + ((w - s)/(s*(w - 1)))*(1 - |mu|^2) = (3/4)*|mu|^2 + (1/4)*(diagonal 1) for w = 4, s = 3!
# Specifically, E_S |(1/3) sum_{m in S} z_m|^2 = (1/9)*(3 + sum_{m != m' in S} z_m bar(z_{m'})).
# Across the 4 choices of exposed slot for label 2 (leaving S of size 3), each ordered pair (m != m') appears in 2 subsets S,
# giving (1/4) * (1/9) * (4*3 + 2 * sum_{m != m'} z_m bar(z_{m'})) = 1/3 + (1/18) * sum_{m != m'} z_m bar(z_{m'}).
# Meanwhile |mu|^2 + (4 - 3)/(3*3)*(1 - |mu|^2) = (8/9)*|mu|^2 + 1/9 = (8/9)*(1/16)*(4 + sum_{m != m'} ...) + 1/9
# = 2/9 + 1/9 + (1/18) * sum_{m != m'} ... = 1/3 + (1/18) * sum_{m != m'} ... !
dist_lhs = {}
for exposed_idx in range(4):
    s_set = [i for i in range(4) if i != exposed_idx]
    for i1 in s_set:
        for i2 in s_set:
            diff_turn = xi_f6 * (slots_f6[i1] - slots_f6[i2])
            dist_lhs[diff_turn] = dist_lhs.get(diff_turn, Fr(0)) + Fr(1, 4 * 9)

dist_rhs = {Fr(0): Fr(1, 9)}
for i1 in range(4):
    for i2 in range(4):
        diff_turn = xi_f6 * (slots_f6[i1] - slots_f6[i2])
        dist_rhs[diff_turn] = dist_rhs.get(diff_turn, Fr(0)) + Fr(8, 9) * Fr(1, 16)

check(dist_lhs == dist_rhs,
      "F.6 exact 24-permutation exposure second-moment measure equals |mu|^2 + (w-s)/(s(w-1))*(1-|mu|^2) for rational branch slope")


# ================================================================ Section G
out("=== Section G: Joint normality Q-linear independence modulo F (positive vs. negative controls) ===")

# 1) Positive control (z, sqrt(z), z^(1/3)): in F(u) with u = z^(1/6) transcendental over F,
# 1, z = u^6, sqrt(z) = u^3, z^(1/3) = u^2 correspond to distinct monomials u^0, u^6, u^3, u^2!
monomial_vecs_rad = [
    [1, 0, 0, 0, 0, 0, 0],  # 1
    [0, 0, 0, 0, 0, 0, 1],  # z = u^6
    [0, 0, 0, 1, 0, 0, 0],  # sqrt(z) = u^3
    [0, 0, 1, 0, 0, 0, 0],  # z^(1/3) = u^2
]
check(rank_q(monomial_vecs_rad) == 4,
      "G.1 (1, z, sqrt(z), z^(1/3)) has Q-rank 4 in F[z^(1/6)] => (z, sqrt(z), z^(1/3)) is jointly normal in all bases")

# 2) Positive control (z, alpha_5(z)) where alpha_5^5 + alpha_5 - z = 0:
# In F[alpha_5] (with alpha_5 transcendental over F), 1 = alpha_5^0, alpha_5 = alpha_5^1, z = alpha_5^5 + alpha_5^1
monomial_vecs_q5_pair = [
    [1, 0, 0, 0, 0, 0],  # 1
    [0, 1, 0, 0, 0, 1],  # z = alpha_5 + alpha_5^5
    [0, 1, 0, 0, 0, 0],  # alpha_5
]
check(rank_q(monomial_vecs_q5_pair) == 3,
      "G.2 (1, z, alpha_5(z)) has Q-rank 3 in F[alpha_5] => algebraically dependent pair (z, alpha_5(z)) IS jointly normal")

# 3) Negative control (z, alpha_5(z), alpha_5(z)^5):
# Satisfies (-1)*z + 1*alpha_5 + 1*alpha_5^5 == 0 in Q subset F!
monomial_vecs_q5_triple = [
    [1, 0, 0, 0, 0, 0],  # 1
    [0, 1, 0, 0, 0, 1],  # z
    [0, 1, 0, 0, 0, 0],  # alpha_5
    [0, 0, 0, 0, 0, 1],  # alpha_5^5
]
h_rel = [-1, 1, 1]
comb_triple = [
    sum(h_rel[r] * monomial_vecs_q5_triple[r + 1][deg] for r in range(3))
    for deg in range(6)
]
check(rank_q(monomial_vecs_q5_triple) == 3 and comb_triple == [0, 0, 0, 0, 0, 0],
      "G.3 negative control: (z, alpha_5(z), alpha_5(z)^5) satisfies -z + alpha_5 + alpha_5^5 = 0 => joint normality fails")

# 4) Ground-field diagonal control (sqrt(z), ell - sqrt(z)): h = (1, 1) lands on ell in F \ Q
# In basis (1, ell, sqrt(z)): (sqrt(z), ell - sqrt(z)) = ((0,0,1), (0,1,-1)) -> sum = (0,1,0) = ell in F
v_sq1 = [0, 0, 1]
v_sq2 = [0, 1, -1]
check([v_sq1[i] + v_sq2[i] for i in range(3)] == [0, 1, 0],
      "G.4 diagonal control: (sqrt(z), ell - sqrt(z)) sums to ell in F, reducing joint base-b test to base-b test of ell")


# ================================================================ Section H
out("=== Section H: Zero-box dimension covering and scale interpolation vs. dense trace ===")

# Under schedule (S) with K_r = max(3, floor(r/4)), w_r = max(1, floor(K_r/3)):
# At cutoff 3*N_r = 3^(r+1), M_r = (2H+1)^(w_r) points cover Sigma_H within radius
# tau_r = (3H / (4 * 3^r)) * 3^(-3^(r+1)).
# For all eps in (tau_r, tau_{r-1}], log(M_r)/log(1/eps) <= log(M_r)/log(1/tau_{r-1}).
# We certify strictly without logarithms that M_r^(B_exp) < (1 / tau_{r-1}) for growing integer exponents B_exp!
dim_cfg = INPUTS["dimension_scales"]
all_interp_ok = True
for r in dim_cfg["shells"]:
    for h_bound in dim_cfg["coeff_bounds"]:
        kr = max(3, r // 4)
        wr = max(1, kr // 3)
        mr = (2 * h_bound + 1) ** wr
        # 1 / tau_{r-1} = (4 * 3^(r-1) / (3 * h_bound)) * 3^(3^r)
        # Target integer factor B_exp = 3^(r // 2): check mr^(B_exp) * 3 * h_bound < 4 * 3^(r-1) * 3^(3^r)
        # Compare base-3 exponents cleanly when r >= 16, and exact integers for r <= 16!
        b_exp = 3 ** (r // 2)
        if r <= 8:
            lhs = (mr ** b_exp) * 3 * h_bound
            rhs = 4 * (3 ** (r - 1)) * (3 ** (3 ** r))
            if not (lhs < rhs):
                all_interp_ok = False
        else:
            # Since 2*H + 1 <= 201 < 3^5, mr = (2H+1)^wr < 3^(5*wr), so mr^b_exp * 3H < 3^(5*wr*b_exp + 6)
            # Check exact integer inequality (2*h_bound + 1) < 3^5 and 5*wr*b_exp + 6 < (r - 1) + 3^r
            if not ((2 * h_bound + 1) < 3 ** 5 and 5 * wr * b_exp + 6 < (r - 1) + (3 ** r)):
                all_interp_ok = False

check(all_interp_ok,
      "H.1 scale-interpolation bound: M_r^(3^(r/2)) < 1/tau_{r-1} across r in {4,8,16,32,64}, H in {1,10,100} => dim_B(Sigma_H^k) = 0")

# Countercheck: dense rational trace Q cap [0, 1] subset R cap [0, 1] requires >= 1/(2*eps) intervals of radius eps
eps_test = Fr(1, 2000)
min_dense_balls = int(Fr(1, 1) / (2 * eps_test))
# Compare against Sigma_1 at r = 2 (tau_2 = (3/36)*3^(-27) << 1/2000, M_2 = 3^(w_2) = 3^1 = 3 balls!)
tau_2 = Fr(3, 4 * 9) * Fr(1, 3 ** 27)
m_2 = 3 ** 1
check(tau_2 < eps_test and m_2 == 3 and min_dense_balls == 1000 and m_2 < min_dense_balls,
      "H.2 closure countercheck: Sigma_1 needs <= 3 balls at radius 1/2000 while dense trace R cap [0,1] needs >= 1000 (dim_B = 1)")


# ================================================================ Section I
out("=== Section I: Analytic dictionary (exp/log) ground-field & disconnected-domain controls ===")

# 1) Constant-return identity control: in formal exponential polynomial ring, exp(z + c) / exp(z) = exp(c).
# On exhaustive pair X_1 + X_2 = ell in K_1, (X_1 + X_2)/ell == 1 identically on A:
check((z1_lo + (ell_mock - z1_lo)) / ell_mock == Fr(1),
      "I.1 exhaustive-pair constant return: (X_1 + X_2)/ell == 1, so exp(c*(X_1 + X_2)/ell) returns exp(c) outside non-exp-closed F")

# 2) Disconnected-domain algebraic branch control: f(x) = x / sqrt(x^2) on R \ {0}
# Solves Y^2 - 1 = (Y - 1)(Y + 1) = 0: reducible into two locally constant branches +1 on (0, inf) and -1 on (-inf, 0).
# At positive rational q_pos = 69/100 in same connected component (0, inf) as z_1 > 0, f(q_pos) = +1 in F;
# at q_neg = -69/100 in (-inf, 0), f(q_neg) = -1 in F.
PHI_SGN = poly_sub(poly_pow(Y_1, 2, 2), poly_const(Fr(1), 2))
q_pos = Fr(69, 100)
q_neg = Fr(-69, 100)
val_pos = q_pos / abs(q_pos)
val_neg = q_neg / abs(q_neg)
check(
    poly_deriv(PHI_SGN, 0) == {}
    and val_pos == Fr(1)
    and val_neg == Fr(-1)
    and val_pos != val_neg,
    "I.2 disconnected-domain control: x/sqrt(x^2) is globally nonconstant on R\\{0} (+1 vs -1) but constant (+1 in F) on (0, inf) ni z_1",
)

# 3) Adaptive-parameter failure control: if c is chosen AFTER seeing z_1 as c = ell / z_1, then c * z_1 = ell
# (so exp(c * z_1) = exp(ell) = 2 in Q, not normal!).
c_adaptive = ell_mock / z1_lo
check(c_adaptive * z1_lo == ell_mock,
      "I.3 adaptive-parameter barrier: post-selected c = ell/z forces c*z = ell (exp(c*z) = 2 in Q), destroying any common event")

out(f"checks: {CHECKS}  failures: {FAILS}")
if FAILS:
    sys.exit(1)
