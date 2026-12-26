"""Exact rational verifier for Phase 91 Package C (Digit Geometry & Collatz Sparse-Edit Intersection).

Pure standard-library exact int/Fraction arithmetic. Zero floats, zero asserts.
"""

from fractions import Fraction as F
from math import gcd, lcm
import sys


def check(cond, msg):
    if not cond:
        raise ValueError(f"CHECK FAILED: {msg}")


# ---------------------------------------------------------------------------
# 1. Exact multivariate polynomial and rational-function reducer (LS-82 presentation)
# ---------------------------------------------------------------------------
# A polynomial is dict[tuple[int, ...], F] mapping sorted variable-index tuples
# (with multiplicity, e.g. (0, 0, 1) for w_0^2 * w_1, () for constant) to nonzero F.


def poly_clean(p):
    return {m: c for m, c in p.items() if c != 0}


def poly_const(c):
    c = F(c)
    return {} if c == 0 else {(): c}


def poly_var(idx):
    if not isinstance(idx, int) or idx < 0:
        raise ValueError(f"invalid generator index: {idx!r}")
    return {(idx,): F(1)}


def poly_add(a, b):
    res = dict(a)
    for m, c in b.items():
        nv = res.get(m, F(0)) + c
        if nv == 0:
            res.pop(m, None)
        else:
            res[m] = nv
    return res


def poly_sub(a, b):
    res = dict(a)
    for m, c in b.items():
        nv = res.get(m, F(0)) - c
        if nv == 0:
            res.pop(m, None)
        else:
            res[m] = nv
    return res


def poly_mul(a, b):
    if not a or not b:
        return {}
    res = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(sorted(m1 + m2))
            nv = res.get(m, F(0)) + c1 * c2
            if nv == 0:
                res.pop(m, None)
            else:
                res[m] = nv
    return res


def poly_pow(a, k):
    if not isinstance(k, int) or k < 0:
        raise ValueError(f"invalid exponent: {k!r}")
    res = poly_const(1)
    base = a
    e = k
    while e > 0:
        if e & 1:
            res = poly_mul(res, base)
        e >>= 1
        if e:
            base = poly_mul(base, base)
    return res


def eval_expr(expr):
    """Evaluate symbolic AST over Q(w_0, w_1, ...) checking every divisor before cancellation.

    AST forms:
      ('rat', num, den)
      ('var', idx)
      ('neg', e)
      ('add', e1, e2)
      ('sub', e1, e2)
      ('mul', e1, e2)
      ('div', e1, e2)
      ('pow', e, k)  # k >= 0 integer; base evaluated first even when k == 0
    Returns (num_poly, den_poly) with den_poly nonzero, or raises ValueError on bad/undefined input.
    """
    if not isinstance(expr, tuple) or not expr:
        raise ValueError("malformed expression node")
    op = expr[0]
    if op == "rat":
        if len(expr) != 3 or not isinstance(expr[1], int) or not isinstance(expr[2], int) or expr[2] == 0:
            raise ValueError("malformed rational literal")
        return poly_const(F(expr[1], expr[2])), poly_const(1)
    if op == "var":
        if len(expr) != 2:
            raise ValueError("malformed var node")
        return poly_var(expr[1]), poly_const(1)
    if op == "neg":
        if len(expr) != 2:
            raise ValueError("malformed neg node")
        n, d = eval_expr(expr[1])
        return poly_sub({}, n), d
    if op in ("add", "sub", "mul", "div"):
        if len(expr) != 3:
            raise ValueError(f"malformed binary node {op}")
        n1, d1 = eval_expr(expr[1])
        n2, d2 = eval_expr(expr[2])
        if op == "add":
            return poly_add(poly_mul(n1, d2), poly_mul(n2, d1)), poly_mul(d1, d2)
        if op == "sub":
            return poly_sub(poly_mul(n1, d2), poly_mul(n2, d1)), poly_mul(d1, d2)
        if op == "mul":
            return poly_mul(n1, n2), poly_mul(d1, d2)
        # Division: check formal zero of divisor numerator BEFORE any cancellation.
        if not n2:
            raise ValueError("UNDEFINED: division by formal zero")
        return poly_mul(n1, d2), poly_mul(d1, n2)
    if op == "pow":
        if len(expr) != 3 or not isinstance(expr[2], int) or expr[2] < 0:
            raise ValueError("malformed pow node")
        n, d = eval_expr(expr[1])
        return poly_pow(n, expr[2]), poly_pow(d, expr[2])
    raise ValueError(f"unknown operator: {op!r}")


def rat_is_const(num, den):
    """Return rational constant c if num == c * den as polynomials, else None."""
    check(bool(den), "zero denominator polynomial")
    if not num:
        return F(0)
    m0 = next(iter(den))
    c = num.get(m0, F(0)) / den[m0]
    scaled = {m: coeff * c for m, coeff in den.items() if coeff * c != 0}
    return c if scaled == num else None


def rref_nullspace(matrix):
    """Exact RREF over Q; returns (rank, basis_of_right_nullspace)."""
    if not matrix:
        return 0, []
    rows = [list(r) for r in matrix]
    m = len(rows)
    n = len(rows[0])
    pivots = []
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, m):
            if rows[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        scale = rows[r][col]
        rows[r] = [v / scale for v in rows[r]]
        for i in range(m):
            if i != r and rows[i][col] != 0:
                factor = rows[i][col]
                rows[i] = [rows[i][j] - factor * rows[r][j] for j in range(n)]
        pivots.append(col)
        r += 1
        if r == m:
            break
    piv_set = set(pivots)
    basis = []
    for free in range(n):
        if free in piv_set:
            continue
        vec = [F(0)] * n
        vec[free] = F(1)
        for row_idx, pcol in enumerate(pivots):
            vec[pcol] = -rows[row_idx][free]
        basis.append(vec)
    return len(pivots), basis


def classify_pair(expr1, expr2):
    """Classify (R1, R2) in LS-82 field E = Q(W_0, W_1, ...).

    Returns a tuple:
      ('case1_both_rat', c1, c2)
      ('case2_one_rat', rat_idx, rat_val)   # rat_idx in {0, 1}
      ('case3_indep',)
      ('case4_dep_irr', q, p, c)            # y = (p/q) x + c, q > 0, gcd(|p|,q)=1, p != 0
    """
    n1, d1 = eval_expr(expr1)
    n2, d2 = eval_expr(expr2)
    c1 = rat_is_const(n1, d1)
    c2 = rat_is_const(n2, d2)
    if c1 is not None and c2 is not None:
        return ("case1_both_rat", c1, c2)
    if c1 is not None:
        return ("case2_one_rat", 0, c1)
    if c2 is not None:
        return ("case2_one_rat", 1, c2)
    # Both irrational; bring 1, R1, R2 to common denominator D = d1 * d2
    D = poly_mul(d1, d2)
    N1 = poly_mul(n1, d2)
    N2 = poly_mul(n2, d1)
    monoms = sorted(set(D.keys()) | set(N1.keys()) | set(N2.keys()))
    mat = [[D.get(m, F(0)), N1.get(m, F(0)), N2.get(m, F(0))] for m in monoms]
    rank, null = rref_nullspace(mat)
    if rank == 3:
        return ("case3_indep",)
    check(rank == 2 and len(null) == 1, "expected 1D relation between two irrationals")
    k0, k1, k2 = null[0]
    check(k1 != 0 and k2 != 0, "both irrational coefficients must be nonzero")
    slope = -k1 / k2
    shift = -k0 / k2
    q = slope.denominator
    p = slope.numerator
    check(q > 0 and p != 0 and gcd(abs(p), q) == 1, "reduced slope invariants")
    return ("case4_dep_irr", q, p, shift)


# ---------------------------------------------------------------------------
# 2. Exact base-b periodic orbits, interval-partition integrator, and closed form
# ---------------------------------------------------------------------------


def validate_base(b):
    if not isinstance(b, int) or b < 2:
        raise ValueError(f"base must be integer >= 2, got {b!r}")


def strip_base_primes(D, b):
    """Factor D = D_b * q with all primes of D_b dividing b and gcd(q, b) == 1."""
    validate_base(b)
    if not isinstance(D, int) or D <= 0:
        raise ValueError(f"denominator must be positive int, got {D!r}")
    q = D
    while True:
        g = gcd(q, b)
        if g == 1:
            break
        q //= g
    return D // q, q


def rational_orbit(c, b):
    """Return (preperiod, period, phases) for {b^m * c} (m >= 0), exact Fraction phases."""
    validate_base(b)
    c = F(c)
    frac = c - (c.numerator // c.denominator)
    num = frac.numerator
    den = frac.denominator
    D_b, q = strip_base_primes(den, b)
    r = 0
    b_pow = 1
    while b_pow % D_b != 0:
        b_pow *= b
        r += 1
    cur = F((num * b_pow) % den, den)
    phases = []
    seen = {}
    while cur not in seen:
        seen[cur] = len(phases)
        phases.append(cur)
        cur = (cur * b) % 1
    check(seen[cur] == 0, "post-preperiod orbit must be purely periodic")
    return r, len(phases), phases


def norm_dist(x):
    """Exact distance ||x|| to the nearest integer."""
    r = F(x) % 1
    return r if r <= F(1, 2) else 1 - r


def canonical_digit(frac_val, b):
    """Canonical base-b first digit floor(b * {frac_val})."""
    r = F(frac_val) % 1
    t = r * b
    return t.numerator // t.denominator


def canonical_word(frac_val, b, L):
    """Canonical length-L base-b word starting at frac_val."""
    r = F(frac_val) % 1
    digits = []
    for _ in range(L):
        t = r * b
        d = t.numerator // t.denominator
        digits.append(d)
        r = t - d
    return tuple(digits)


def integrate_pair_words(q, p, alpha, b, L):
    """Exact interval-partition integral of 1_{I_u}({qu}) * 1_{I_v}({pu + alpha}) over [0, 1).

    Returns dict[(u_tuple, v_tuple), F] for all nonzero aligned pair-word probabilities.
    """
    validate_base(b)
    if not isinstance(q, int) or q <= 0:
        raise ValueError(f"q must be positive int, got {q!r}")
    if not isinstance(p, int) or p == 0:
        raise ValueError(f"p must be nonzero int, got {p!r}")
    if not isinstance(L, int) or L <= 0:
        raise ValueError(f"L must be positive int, got {L!r}")
    alpha = F(alpha) % 1
    B = b ** L
    pts = {F(0), F(1)}
    for k in range(q * B + 1):
        pts.add(F(k, q * B))
    lo = min(0, p) + alpha
    hi = max(0, p) + alpha
    k_lo = (lo * B).numerator // (lo * B).denominator - 2
    k_hi = (hi * B).numerator // (hi * B).denominator + 3
    for k in range(k_lo, k_hi + 1):
        u = (F(k, B) - alpha) / p
        if 0 < u < 1:
            pts.add(u)
    spts = sorted(pts)
    probs = {}
    for left, right in zip(spts, spts[1:]):
        mid = (left + right) / 2
        w1 = canonical_word(q * mid, b, L)
        w2 = canonical_word(p * mid + alpha, b, L)
        key = (w1, w2)
        probs[key] = probs.get(key, F(0)) + (right - left)
    check(sum(probs.values(), F(0)) == 1, "pair word probabilities must sum to 1")
    return probs


def integrate_overlap_exact(q, p, alpha, b):
    """Exact interval-partition integral of 1[floor(b{qu}) == floor(b{pu + alpha})]."""
    probs = integrate_pair_words(q, p, alpha, b, 1)
    return sum((v for (u, w), v in probs.items() if u == w), F(0))


def formula_overlap(q, p, alpha, b):
    """Exact closed-form Fourier/Bernoulli overlap formula S(q, p, alpha; b)."""
    validate_base(b)
    if not isinstance(q, int) or q <= 0 or not isinstance(p, int) or p == 0:
        raise ValueError("invalid (q, p)")
    d = gcd(abs(p), q)
    qr, pr = q // d, p // d
    g = gcd(b, abs(pr - qr))
    delta = norm_dist(F(qr, g))
    t = norm_dist(F((b // g) * qr) * F(alpha))
    excess = (delta - t if delta > t else F(0)) - delta * delta
    return F(1, b) + F(g * g, b * pr * qr) * excess


def pair_hamming_distance(expr1, expr2, b):
    """Exact symbolic limiting Hamming distance H(R1, R2; b) on LS-82 presentation."""
    validate_base(b)
    kind = classify_pair(expr1, expr2)
    tag = kind[0]
    if tag == "case1_both_rat":
        _, c1, c2 = kind
        r1, P1, _ = rational_orbit(c1, b)
        r2, P2, _ = rational_orbit(c2, b)
        r = max(r1, r2)
        P = lcm(P1, P2)
        x = (c1 * (b ** r)) % 1
        y = (c2 * (b ** r)) % 1
        mismatches = 0
        for _ in range(P):
            if canonical_digit(x, b) != canonical_digit(y, b):
                mismatches += 1
            x = (x * b) % 1
            y = (y * b) % 1
        return F(mismatches, P), kind
    if tag in ("case2_one_rat", "case3_indep"):
        return F(b - 1, b), kind
    _, q, p, c = kind
    _, P, phases = rational_orbit(c, b)
    avg_overlap = sum((formula_overlap(q, p, a, b) for a in phases), F(0)) / P
    return 1 - avg_overlap, kind


# ---------------------------------------------------------------------------
# 3. Exact 2D rational convex polygon clipper (for C1.4 finite-tuple polytopes)
# ---------------------------------------------------------------------------


def clip_polygon_halfplane(poly, a1, a2, rhs):
    """Clip convex polygon (list of (F, F)) to a1*x + a2*y <= rhs in exact Fraction."""
    if not poly:
        return []

    def val(pt):
        return a1 * pt[0] + a2 * pt[1] - rhs

    out = []
    n = len(poly)
    for i in range(n):
        curr = poly[i]
        nxt = poly[(i + 1) % n]
        vc = val(curr)
        vn = val(nxt)
        inc = vc <= 0
        inn = vn <= 0
        if inc and inn:
            out.append(nxt)
        elif inc and not inn:
            t = vc / (vc - vn)
            out.append((curr[0] + t * (nxt[0] - curr[0]), curr[1] + t * (nxt[1] - curr[1])))
        elif not inc and inn:
            t = vc / (vc - vn)
            out.append((curr[0] + t * (nxt[0] - curr[0]), curr[1] + t * (nxt[1] - curr[1])))
            out.append(nxt)
    return out


def polygon_area(poly):
    if len(poly) < 3:
        return F(0)
    s = F(0)
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def tuple_rank2_block_probs(A_rows, c_vec, b, L):
    """Exact joint block probabilities for x = A * (w0, w1)^T + c in base b, word length L.

    Handles both rational (degenerate zero-row) coordinates and nondegenerate coordinates.
    """
    validate_base(b)
    B = b ** L
    d = len(A_rows)
    check(len(c_vec) == d, "dimension mismatch")
    orbits = [rational_orbit(c, b) for c in c_vec]
    m0 = max(r for r, _, _ in orbits)
    P = 1
    for _, per, _ in orbits:
        P = lcm(P, per)
    # Build phases at m0 + j for j = 0..P-1
    phases_all = []
    for j in range(P):
        row = [(F(c_vec[i]) * (b ** (m0 + j))) % 1 for i in range(d)]
        phases_all.append(row)

    rat_coords = [i for i in range(d) if A_rows[i] == (0, 0)]
    irr_coords = [i for i in range(d) if A_rows[i] != (0, 0)]

    unit_sq = [(F(0), F(0)), (F(1), F(0)), (F(1), F(1)), (F(0), F(1))]
    totals = {}

    # Enumerate integer word indices 0..B-1 for each irrational coordinate
    def int_to_word(val):
        digs = []
        v = val
        for _ in range(L):
            digs.append(v % b)
            v //= b
        return tuple(reversed(digs))

    words_list = [int_to_word(v) for v in range(B)]

    for alpha in phases_all:
        # Fixed words for rational coordinates (exact half-open convention)
        rat_words = {i: canonical_word(alpha[i], b, L) for i in rat_coords}

        # Recursive clipping across irrational coordinates
        def rec(pos, poly, chosen):
            if not poly or polygon_area(poly) == 0:
                return
            if pos == len(irr_coords):
                area = polygon_area(poly)
                if area > 0:
                    full = [None] * d
                    for idx, w in rat_words.items():
                        full[idx] = w
                    for idx, w in zip(irr_coords, chosen):
                        full[idx] = w
                    key = tuple(full)
                    totals[key] = totals.get(key, F(0)) + area / P
                return
            ci = irr_coords[pos]
            a1, a2 = A_rows[ci]
            al = alpha[ci]
            lo_val = min(0, a1) + min(0, a2) + al
            hi_val = max(0, a1) + max(0, a2) + al
            k_min = lo_val.numerator // lo_val.denominator - 1
            k_max = hi_val.numerator // hi_val.denominator + 1
            for w_idx in range(B):
                w_lo = F(w_idx, B)
                w_hi = F(w_idx + 1, B)
                for k in range(k_min, k_max + 1):
                    # w_lo + k <= a1*x + a2*y + al <= w_hi + k
                    p1 = clip_polygon_halfplane(poly, a1, a2, w_hi + k - al)
                    if not p1:
                        continue
                    p2 = clip_polygon_halfplane(p1, -a1, -a2, -(w_lo + k - al))
                    if p2:
                        rec(pos + 1, p2, chosen + [words_list[w_idx]])

        rec(0, unit_sq, [])

    check(sum(totals.values(), F(0)) == 1, "tuple probabilities must sum to 1")
    return totals


# ---------------------------------------------------------------------------
# 4. Exact Collatz shortcut affine-state engine (Part C2)
# ---------------------------------------------------------------------------


def collatz_shortcut(y):
    return y // 2 if (y & 1) == 0 else (3 * y + 1) // 2


def collatz_prefix_stream(bits, c=0, m=1):
    """Run exact affine-state Collatz parity map on chronological bits B_0..B_{n-1}."""
    check(m % 2 == 1, "slope m must be odd")
    C, M = c, m
    Y = []
    states = [(C, M)]
    X_prefix = 0
    for i, b_i in enumerate(bits):
        check(b_i in (0, 1), "bit must be 0 or 1")
        e_i = (C + M * b_i) & 1
        Y.append(e_i)
        num = (3 if e_i else 1) * (C + M * b_i) + e_i
        check((num & 1) == 0, "exact divisibility by 2 in affine recurrence")
        C = num // 2
        M = (3 if e_i else 1) * M
        states.append((C, M))
        X_prefix += b_i << i
        # Independently verify the affine cut identity T^{i+1}(c + m*(X_{i+1} + 2^{i+1} z)) == C + M*z
        for z in (0, 1, 2):
            val = c + m * (X_prefix + (z << (i + 1)))
            for _ in range(i + 1):
                val = collatz_shortcut(val)
            check(val == C + M * z, f"cut identity mismatch at i={i}, z={z}")
    return Y, states


def collatz_inverse_from_parity(Y, c=0, m=1):
    """Exact inverse prefix map recovering B uniquely from parity partner Y."""
    check(m % 2 == 1, "slope m must be odd")
    C, M = c, m
    B = []
    for e_i in Y:
        # Since M is odd, e_i == (C + M * b_i) mod 2  <=>  b_i == (e_i - C) mod 2
        b_i = (e_i - C) & 1
        B.append(b_i)
        num = (3 if e_i else 1) * (C + M * b_i) + e_i
        check((num & 1) == 0, "inverse recurrence divisibility")
        C = num // 2
        M = (3 if e_i else 1) * M
    return B


# ---------------------------------------------------------------------------
# 5. Main verification suite
# ---------------------------------------------------------------------------


def run_symbolic_and_corrupt_tests():
    # Symbolic classification fixtures on LS-82 presentation
    w0 = ("var", 0)
    w1 = ("var", 1)
    w2 = ("var", 2)
    r = lambda a, b=1: ("rat", a, b)

    passed = 0

    # Disguised rationals (Case 1)
    e_one = ("add", ("div", w0, ("add", w0, w1)), ("div", w1, ("add", w0, w1)))
    e_third = ("div", ("add", w0, ("add", w0, w0)), ("mul", r(9), w0))
    H_val, kind = pair_hamming_distance(e_one, e_third, 2)
    check(kind == ("case1_both_rat", F(1), F(1, 3)) and H_val == F(1, 2), "case1 disguised rat")
    passed += 1

    # Rational non-dyadic pair (0, 1/(b^L - 1)) exact 1/L for (b, L) != (2, 1), and excluded (2, 1) -> 0
    h_excl, _ = pair_hamming_distance(r(0), r(1, 1), 2)
    check(h_excl == F(0), "excluded (b,L)=(2,1) gives H(0,1;2)=0")
    passed += 1
    for L in (2, 3, 4, 5, 6):
        h_rat, _ = pair_hamming_distance(r(0), r(1, (1 << L) - 1), 2)
        check(h_rat == F(1, L), f"rational 1/(2^L-1) L={L}")
        passed += 1
    for L in (1, 2, 3):
        h_rat3, _ = pair_hamming_distance(r(0), r(1, 3 ** L - 1), 3)
        check(h_rat3 == F(1, L), f"rational 1/(3^L-1) L={L}")
        passed += 1

    # One rational, one irrational (Case 2)
    H_val, kind = pair_hamming_distance(r(1, 3), w0, 2)
    check(kind == ("case2_one_rat", 0, F(1, 3)) and H_val == F(1, 2), "case2 binary")
    passed += 1
    H_val3, _ = pair_hamming_distance(w0, r(1, 7), 3)
    check(H_val3 == F(2, 3), "case2 ternary")
    passed += 1

    # Independent irrationals (Case 3)
    for pair in [
        (w0, w1),
        (w0, ("pow", w0, 2)),
        (("div", w0, w1), ("div", w1, w0)),
        (("div", ("sub", ("pow", w0, 2), ("pow", w1, 2)), ("sub", w0, w1)), w2),
    ]:
        h2, k2 = pair_hamming_distance(pair[0], pair[1], 2)
        h3, _ = pair_hamming_distance(pair[0], pair[1], 3)
        check(k2 == ("case3_indep",) and h2 == F(1, 2) and h3 == F(2, 3), "case3 indep")
        passed += 1

    # Dependent irrationals with repeated labels and removable poles (Case 4)
    # x = (w0^2 - w1^2)/(w0 - w1) = w0 + w1; y = 3*(w0 + w1)
    x_rem = ("div", ("sub", ("pow", w0, 2), ("pow", w1, 2)), ("sub", w0, w1))
    y_3x = ("add", ("mul", r(3), w0), ("mul", r(3), w1))
    h_3x, k_3x = pair_hamming_distance(x_rem, y_3x, 2)
    check(k_3x == ("case4_dep_irr", 1, 3, F(0)) and h_3x == F(1, 3), "case4 removable pole 3x")
    passed += 1

    # x = w0/(w0+w1), y = w1/(w0+w1) => y = -x + 1 => complementary in even base!
    x_f = ("div", w0, ("add", w0, w1))
    y_f = ("div", w1, ("add", w0, w1))
    h_comp2, k_comp = pair_hamming_distance(x_f, y_f, 2)
    h_comp3, _ = pair_hamming_distance(x_f, y_f, 3)
    check(k_comp == ("case4_dep_irr", 1, -1, F(1)), "case4 complementary relation")
    check(h_comp2 == F(1) and h_comp3 == F(2, 3), "case4 complementary base 2 vs 3")
    passed += 1

    # Corrupt / undefined input rejections
    bad_exprs = [
        ("div", w0, ("sub", w1, w1)),
        ("mul", r(0), ("div", w0, ("sub", w1, w1))),
        ("pow", ("div", w0, ("sub", w1, w1)), 0),
        ("div", w0, ("sub", ("pow", ("add", w0, w1), 2),
                     ("add", ("add", ("pow", w0, 2), ("mul", r(2), ("mul", w0, w1))), ("pow", w1, 2)))),
        ("rat", 1, 0),
        ("var", -1),
        ("pow", w0, -2),
        ("bogus", w0),
    ]
    rejected = 0
    for be in bad_exprs:
        try:
            eval_expr(be)
        except ValueError:
            rejected += 1
        else:
            raise ValueError(f"failed to reject bad expression: {be!r}")
    check(rejected == len(bad_exprs), "all bad expressions rejected")

    # Reject invalid bases and parameters
    bad_param_calls = [
        lambda: validate_base(1),
        lambda: validate_base(0),
        lambda: validate_base(-2),
        lambda: integrate_pair_words(1, 0, F(0), 2, 1),
        lambda: integrate_pair_words(0, 1, F(0), 2, 1),
        lambda: integrate_pair_words(1, 1, F(0), 2, 0),
        lambda: collatz_prefix_stream([0, 1], c=0, m=2),
        lambda: collatz_prefix_stream([2], c=0, m=1),
    ]
    for fn in bad_param_calls:
        try:
            fn()
        except ValueError:
            pass
        else:
            raise ValueError("failed to reject invalid parameter")

    print(f"symbolic_and_corrupt_tests passed={passed} rejected_bad_exprs={rejected} rejected_bad_params={len(bad_param_calls)}")


def run_overlap_formula_and_extremal_tests():
    # 1. Exhaustive exact cross-check of interval-partition integration vs closed form
    formula_checks = 0
    for b in (2, 3, 4, 5, 6):
        for q in range(1, 7):
            for p in range(-7, 8):
                if p == 0 or gcd(abs(p), q) != 1:
                    continue
                for den in (1, 2, 3, 4, 5, 7):
                    for num in range(min(den, 4)):
                        alpha = F(num, den)
                        s_int = integrate_overlap_exact(q, p, alpha, b)
                        s_frm = formula_overlap(q, p, alpha, b)
                        check(s_int == s_frm, f"formula mismatch b={b} q={q} p={p} a={alpha}")
                        formula_checks += 1

    # 2. Unreduced scaling invariance S(k*q, k*p, alpha; b) == S(q, p, alpha; b)
    for b in (2, 3, 4):
        for q, p, alpha in [(1, 3, F(0)), (2, -3, F(1, 5)), (1, -1, F(1, 3))]:
            base_val = integrate_overlap_exact(q, p, alpha, b)
            for k in (2, 3):
                check(integrate_overlap_exact(k * q, k * p, alpha, b) == base_val, "scaling invariance")

    # 3. Symmetry H(x, y; b) == H(y, x; b) via symbolic pair calculator (including negative slopes & rational shifts)
    w0 = ("var", 0)
    r = lambda a, b=1: ("rat", a, b)
    sym_checks = 0
    for b in (2, 3, 4, 5):
        for q, p, c in [(1, 3, F(0)), (1, -1, F(1, 3)), (2, -3, F(1, 4)), (3, 5, F(2, 7)), (1, -2, F(1, 2))]:
            ex = ("mul", r(q), w0)
            ey = ("add", ("mul", r(p), w0), r(c.numerator, c.denominator))
            h1, _ = pair_hamming_distance(ex, ey, b)
            h2, _ = pair_hamming_distance(ey, ex, b)
            check(h1 == h2, f"symmetry failed b={b} q={q} p={p} c={c}")
            sym_checks += 1

    # 4. Sharp infimum (b-1)/(b+1) and exact witnesses in bases 2, 3, 4, 5, 6, 7, 10
    witness_summary = []
    for b in (2, 3, 4, 5, 6, 7, 10):
        target = F(b - 1, b + 1)
        # Positive witness: y = (b+1)*x
        h_pos, _ = pair_hamming_distance(w0, ("mul", r(b + 1), w0), b)
        check(h_pos == target, f"positive witness b={b}")
        # Negative witness
        if b % 2 == 0:
            h_neg, _ = pair_hamming_distance(w0, ("add", ("neg", w0), r(1, b + 1)), b)
        else:
            m = (b - 1) // 2
            h_neg, _ = pair_hamming_distance(
                ("mul", r(m), w0),
                ("add", ("mul", r(-(m + 1)), w0), r(1, b - 1)),
                b,
            )
        check(h_neg == target, f"negative witness b={b}")
        # Global maximum H = 1 witness: x = w0, y = -(b-1)*w0 (reduced coprime family, Cor 4.4(4))
        h_max, _ = pair_hamming_distance(w0, ("mul", r(-(b - 1)), w0), b)
        check(h_max == F(1), f"max H=1 witness b={b}")
        # Negation y = -x: H = 1 in even bases (Cor 4.4(3)), 1 - 1/b in odd bases
        h_neg_zero, _ = pair_hamming_distance(w0, ("neg", w0), b)
        check(h_neg_zero == (F(1) if b % 2 == 0 else F(b - 1, b)), f"negation witness b={b}")
        # Shift y = b*x always has H = 1 - 1/b
        h_shift, _ = pair_hamming_distance(w0, ("mul", r(b), w0), b)
        check(h_shift == F(b - 1, b), f"y=bx witness b={b}")
        witness_summary.append(f"b={b}:{target}")

    # 5. Search verification: H(qw, pw + c; b) >= (b-1)/(b+1) over grid of irrational-diff pairs
    grid_checks = 0
    for b in (2, 3, 4, 5):
        bound = F(b - 1, b + 1)
        for q in range(1, 9):
            for p in range(-9, 10):
                if p == 0 or gcd(abs(p), q) != 1 or (q == 1 and p == 1):
                    continue
                for den in (1, 2, 3, 4, 5, 6, 7, 9, 11):
                    for num in range(min(den, 4)):
                        c = F(num, den)
                        _, P, phases = rational_orbit(c, b)
                        avg_s = sum((formula_overlap(q, p, a, b) for a in phases), F(0)) / P
                        h = 1 - avg_s
                        check(h >= bound, f"infimum violated b={b} q={q} p={p} c={c}: {h} < {bound}")
                        grid_checks += 1

    # 6. p/q -> 1 families: (q, q+1) identically 1 - 1/b; (q, q+b) -> 1 - 1/b at O(1/q^2)
    for b in (2, 3, 4, 5):
        for q in range(1, 21):
            check(1 - formula_overlap(q, q + 1, F(0), b) == F(b - 1, b), f"(q,q+1) b={b} q={q}")
        for q in range(1, 25):
            if gcd(q, b) == 1:
                delta = norm_dist(F(q, b))
                expected_h = F(b - 1, b) - F(b, q * (q + b)) * delta * (1 - delta)
                check(1 - formula_overlap(q, q + b, F(0), b) == expected_h, f"(q,q+b) b={b} q={q}")

    # 7. Long rational periods y = x + 1/(b^L - 1) -> 0 (negative control: drops below (b-1)/(b+1) and 1/4)
    for L in (2, 3, 4, 5, 8):
        # b = 2
        h2, _ = pair_hamming_distance(w0, ("add", w0, r(1, (1 << L) - 1)), 2)
        check(h2 == F(2 * ((1 << L) - 2), L * ((1 << L) - 1)), f"long period b=2 L={L}")
        if L == 8:
            check(h2 == F(127, 510) and h2 < F(1, 4), "negative control: rational shift drops below 1/4")
        # b = 3, 4
        for b in (3, 4):
            hb, _ = pair_hamming_distance(w0, ("add", w0, r(1, b ** L - 1)), b)
            check(hb == F(b ** (L + 1) - 2 * b + 1, L * (b - 1) * (b ** L - 1)), f"long period b={b} L={L}")

    # 7b. Elementary C1.1 bound max_k (1 - 2*b^(-k))/k strictly below sharp C1.3 bound (b-1)/(b+1)
    for b, best_k, elem_val in [(2, 2, F(1, 4)), (3, 2, F(7, 18)), (4, 1, F(1, 2)), (5, 1, F(3, 5)), (10, 1, F(4, 5))]:
        got = max(F(1 - F(2, b ** k), k) for k in range(1, 8))
        check(got == elem_val and elem_val < F(b - 1, b + 1), f"C1.1 vs C1.3 bound b={b}")
    # Exact L=1 pair probabilities for (w, 3w) in base 2 (witnessing H_1 = 1/3 + log_2(3) irrational)
    p_3w_L1 = integrate_pair_words(1, 3, F(0), 2, 1)
    check(
        p_3w_L1 == {((0,), (0,)): F(1, 3), ((0,), (1,)): F(1, 6), ((1,), (0,)): F(1, 6), ((1,), (1,)): F(1, 3)},
        "L=1 (w,3w) exact distribution",
    )

    # 8. Even-base orbit inequality b*||beta|| + ||{b*beta}|| <= b/2
    even_orbit_checks = 0
    for b in (2, 4, 6):
        half_b = F(b, 2)
        for den in range(1, 41):
            for num in range(den):
                beta = F(num, den)
                lhs = b * norm_dist(beta) + norm_dist(beta * b)
                check(lhs <= half_b, f"even-base orbit inequality b={b} beta={beta}")
                even_orbit_checks += 1

    # 9. Aligned pair-word frequencies at L = 2 for (w, 3w) and (w, -w + 1/3) in base 2
    p_3w_L2 = integrate_pair_words(1, 3, F(0), 2, 2)
    # Check marginals equal 1/4 for all 4 binary 2-words
    words2 = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for u in words2:
        check(sum((p_3w_L2.get((u, v), F(0)) for v in words2), F(0)) == F(1, 4), "L=2 left marginal")
        check(sum((p_3w_L2.get((v, u), F(0)) for v in words2), F(0)) == F(1, 4), "L=2 right marginal")
    check(p_3w_L2[(0, 0), (0, 0)] == F(1, 12) and p_3w_L2.get(((0, 0), (1, 1)), F(0)) == F(0), "L=2 (w,3w) exact")

    # (w, -w + 1/3) in base 2: average over phases {1/3, 2/3}
    p_neg_a = integrate_pair_words(1, -1, F(1, 3), 2, 2)
    p_neg_b = integrate_pair_words(1, -1, F(2, 3), 2, 2)
    p_neg_avg = {
        (u, v): (p_neg_a.get((u, v), F(0)) + p_neg_b.get((u, v), F(0))) / 2
        for u in words2 for v in words2
    }
    check(sum(p_neg_avg.values(), F(0)) == 1, "L=2 (w,-w+1/3) sum=1")
    check(p_neg_avg[(0, 0), (0, 1)] == F(1, 12) and p_neg_avg[(0, 0), (0, 0)] == F(1, 12), "L=2 (w,-w+1/3) exact")

    print(
        f"overlap_and_extremal formula_checks={formula_checks} sym_checks={sym_checks} "
        f"grid_checks={grid_checks} even_orbit_checks={even_orbit_checks}"
    )
    print("sharp_infima " + " ".join(witness_summary))
    print(f"L2_samples (w,3w)[00,00]={p_3w_L2[(0,0),(0,0)]} (w,3w)[00,11]={p_3w_L2.get(((0,0),(1,1)), F(0))} (w,-w+1/3)[00,00]={p_neg_avg[(0,0),(0,0)]}")


def run_finite_tuple_polytope_tests():
    # Test 1: (w0, w1, w0 + w1) in base 2 at L = 1 and L = 2
    A1 = [(1, 0), (0, 1), (1, 1)]
    c1 = [F(0), F(0), F(0)]
    p_L1 = tuple_rank2_block_probs(A1, c1, 2, 1)
    check(len(p_L1) == 8 and all(v == F(1, 8) for v in p_L1.values()), "(w0,w1,w0+w1) L=1 uniform 1/8")

    p_L2 = tuple_rank2_block_probs(A1, c1, 2, 2)
    check(p_L2[((0, 0), (0, 0), (0, 0))] == F(1, 32), "(w0,w1,w0+w1) L=2 (00,00,00)=1/32")
    check(p_L2[((0, 0), (0, 0), (0, 1))] == F(1, 32), "(w0,w1,w0+w1) L=2 (00,00,01)=1/32")
    check(p_L2.get(((0, 0), (0, 0), (1, 0)), F(0)) == F(0), "(w0,w1,w0+w1) L=2 (00,00,10)=0")
    check(p_L2.get(((0, 0), (0, 0), (1, 1)), F(0)) == F(0), "(w0,w1,w0+w1) L=2 (00,00,11)=0")
    # Pairwise marginals of (w0, w1, w0+w1) at L=2 must all be uniform 1/16 (pairwise independent!)
    words2 = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        for u in words2:
            for v in words2:
                marg = sum((prob for k, prob in p_L2.items() if k[i] == u and k[j] == v), F(0))
                check(marg == F(1, 16), f"pairwise marginal ({i},{j}) must be 1/16")

    # Test 2: Mixed tuple with boundary-concentrated rational coordinate x1 = 0,
    # shifted irrational x2 = w0 + 1/3, and independent x3 = w1 in base 2, L = 1
    A2 = [(1, 0), (0, 0), (1, 0), (0, 1)]
    c2 = [F(0), F(0), F(1, 3), F(0)]
    p_mix = tuple_rank2_block_probs(A2, c2, 2, 1)
    # Coordinate 1 is identically 0 (degenerate boundary coordinate)
    check(all(k[1] == (0,) for k in p_mix.keys()), "rational coordinate 0 stays digit 0")
    # Marginal match rate between coord 0 (w0) and coord 2 (w0 + 1/3) must equal 1 - H(w0, w0+1/3; 2) = 1/3
    match_02 = sum((prob for k, prob in p_mix.items() if k[0] == k[2]), F(0))
    w0 = ("var", 0)
    h_02, _ = pair_hamming_distance(w0, ("add", w0, ("rat", 1, 3)), 2)
    check(1 - match_02 == h_02 and h_02 == F(2, 3), "mixed tuple marginal matches C1.2")

    print(
        f"finite_tuple_polytopes L1_support={len(p_L1)} L2_support={len(p_L2)} "
        f"L2_000000={p_L2[((0,0),(0,0),(0,0))]} mix_support={len(p_mix)} mix_H02={1 - match_02}"
    )


def run_c2_collatz_and_crossbase_tests():
    # 1. Exact Collatz affine-state propagation with disjoint sparse forced-flip schedules:
    #    ordinary C2 schedule s_k = P + k^2, and Tier 1 disjoint schedule s_k = P + k^2 + 1
    #    (disjoint from square reservations r_j = P + j^2).
    P_prot = 4
    N_len = 40
    res_sites = {P_prot + j * j for j in range(1, 6)}          # {5, 8, 13, 20, 29}
    flip_sites_ord = {P_prot + k * k for k in range(1, 6)}     # {5, 8, 13, 20, 29}
    flip_sites_t1 = {P_prot + k * k + 1 for k in range(1, 6)}  # {6, 9, 14, 21, 30}
    check(flip_sites_t1.isdisjoint(res_sites), "Tier 1 forced flips must avoid square reservations")
    sources = {
        "zero": [0] * N_len,
        "ones": [1] * N_len,
        "alt": [i & 1 for i in range(N_len)],
        "pattern": [((i // 2) + (i % 3)) & 1 for i in range(N_len)],
    }
    for sched_name, flip_sites in (("ord", flip_sites_ord), ("tier1", flip_sites_t1)):
        for name, A_bits in sources.items():
            B_bits = [1 - A_bits[i] if i in flip_sites else A_bits[i] for i in range(N_len)]
            # Protected prefix preserved
            check(B_bits[:P_prot] == A_bits[:P_prot], f"{sched_name}/{name}: protected prefix")
            # Exact forced mismatches at every s_k
            diffs = {i for i in range(N_len) if A_bits[i] != B_bits[i]}
            check(diffs == flip_sites, f"{sched_name}/{name}: exact forced mismatch set")
            # Run affine-state Collatz map for default (0,1) and shifted (5, 7)
            for c_off, m_sl in ((0, 1), (5, 7)):
                Y_bits, states = collatz_prefix_stream(B_bits, c=c_off, m=m_sl)
                B_rec = collatz_inverse_from_parity(Y_bits, c=c_off, m=m_sl)
                check(B_rec == B_bits, f"{sched_name}/{name}: exact inverse recovery c={c_off} m={m_sl}")
                # Final state M is m_sl * 3^(number of odd outputs)
                check(states[-1][1] == m_sl * (3 ** sum(Y_bits)), f"{sched_name}/{name}: exact slope growth")

    # 1b. Canonical vs raw Hamming distance control (Major 1):
    #     A = 1^infinity represents x_A = 1 (canonical fractional tail 0^infinity),
    #     while sparse-flipped B has canonical digits 1 outside flip_sites_ord.
    A_ones = sources["ones"]
    B_from_ones = [1 - A_ones[i] if i in flip_sites_ord else A_ones[i] for i in range(N_len)]
    raw_diff = F(sum(1 for a, b in zip(A_ones, B_from_ones) if a != b), N_len)
    x_A_canon = canonical_word(F(1), 2, N_len)  # (0, 0, ..., 0)
    canon_diff = F(sum(1 for a, b in zip(x_A_canon, B_from_ones) if a != b), N_len)
    check(raw_diff == F(len(flip_sites_ord), N_len) and canon_diff == 1 - raw_diff, "canonical vs raw mismatch control")

    # 1c. Carry-indexing boundary control (Minor 5):
    #     L = N = 1, x = .011_2 = 3/8, delta^+ = 2^-3 = 1/8 => x_1 = 1/2 = .100_2.
    #     H_1(x, x_1; 2) = 1 while S^+ cap [0, 2) = empty and f_1(x; 1; 2) = 0; +1/N restores the bound.
    x_carry = F(3, 8)
    d_plus = F(1, 8)
    x1_carry = x_carry + d_plus
    d0_x = canonical_digit(x_carry, 2)
    d0_x1 = canonical_digit(x1_carry, 2)
    h1_carry = F(1 if d0_x != d0_x1 else 0, 1)
    # Check exact carry recurrence c_{j+1} = floor({2^{j+1} x} + {2^{j+1} delta^+}) on j = 0..4
    for j in range(5):
        c_next = ((F(1 << (j + 1)) * x_carry) % 1 + (F(1 << (j + 1)) * d_plus) % 1)
        c_bit = c_next.numerator // c_next.denominator
        dj_x = canonical_digit(F(1 << j) * x_carry, 2)
        dj_d = canonical_digit(F(1 << j) * d_plus, 2)
        dj_x1 = canonical_digit(F(1 << j) * x1_carry, 2)
        check(dj_x1 == ((dj_x + dj_d + c_bit) & 1), f"carry digit recurrence j={j}")
    # Check exact borrow recurrence b_{j+1} = 1[{2^{j+1} x1} < {2^{j+1} delta^-}] on x1 - 1/8 = x
    for j in range(5):
        b_bit = 1 if ((F(1 << (j + 1)) * x1_carry) % 1 < (F(1 << (j + 1)) * d_plus) % 1) else 0
        dj_x1 = canonical_digit(F(1 << j) * x1_carry, 2)
        dj_d = canonical_digit(F(1 << j) * d_plus, 2)
        dj_x = canonical_digit(F(1 << j) * x_carry, 2)
        check(dj_x == ((dj_x1 - dj_d - b_bit) & 1), f"borrow digit recurrence j={j}")
    check(h1_carry == F(1) and d0_x == 0 and h1_carry <= F(1, 1) + F(0), "carry boundary +1/N control")

    # 2. Cross-base determinism obstruction: exact full-period base-3 equidistribution of A / 2^n
    # Verifies ord_{2^n}(3) = 2^{n-2} and interval count error <= 2 for all L=1,2,3 ternary words.
    period_checks = 0
    for n in (3, 5, 7, 9, 11):
        mod = 1 << n
        expected_ord = 1 << (n - 2)
        # Check order of 3 mod 2^n
        val = 3 % mod
        cur = 1
        seen_residues = []
        for _ in range(expected_ord):
            seen_residues.append(cur)
            cur = (cur * val) % mod
        check(cur == 1 and len(set(seen_residues)) == expected_ord, f"ord_2^{n}(3) == 2^{n-2}")
        # Check exact mod-8 residue characterization: exactly residues 1 and 3 mod 8
        check(set(seen_residues) == {u for u in range(mod) if u % 8 in (1, 3)}, f"mod 8 residues n={n}")
        # Check interval discrepancy for odd A_k (e.g., A_k = 1 and A_k = 5 and partial sum sum 2^{n-n_j})
        for A_k in (1, 5, (mod // 4) + 1):
            orbit_nums = [(A_k * r) % mod for r in seen_residues]
            for L in (1, 2, 3):
                B3 = 3 ** L
                counts = [0] * B3
                for num in orbit_nums:
                    # word index = floor(B3 * num / mod)
                    idx = (B3 * num) // mod
                    counts[idx] += 1
                expected_mean = F(expected_ord, B3)
                for cnt in counts:
                    check(abs(F(cnt) - expected_mean) <= 2, f"base-3 discrepancy bound n={n} A={A_k} L={L}")
                    period_checks += 1

    print(
        f"c2_collatz_and_crossbase sources={len(sources)} schedules=2 forced_flips={len(flip_sites_ord)} "
        f"N={N_len} raw_vs_canon={raw_diff}:{canon_diff} base3_period_word_checks={period_checks}"
    )


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(newline="\n")
    run_symbolic_and_corrupt_tests()
    run_overlap_formula_and_extremal_tests()
    run_finite_tuple_polytope_tests()
    run_c2_collatz_and_crossbase_tests()
    print("ALL PHASE 91 PACKAGE C EXACT VERIFICATIONS PASSED")


if __name__ == "__main__":
    main()
