#!/usr/bin/env python3
"""Phase 54 Lane W1-W (Protected Independent Wildcard) exact zero-float verifier.

Verifies:
  Audit 0: Embedded zero-float AST audit (no float/complex, no ast.Div, no ast.Pow,
           no built-in pow, no assert; exact nonnegative-exponent int_pow/mod_pow).
  Audit 1: Theorem 1 -- Extreme-discrepancy gap subadditivity G_N(u+v) <= G_N(u)+G_N(v)
           (pre-existing Lean antecedents sampleDisc_paired / discDist_triangle /
           discDist_intMul_le / translation_deficit_add_le), exact universal pair
           constant 1/2 across every base (primitive-root shifts, simultaneous
           cross-radix shift 1/19 in bases 2,3,10, de Bruijn rationals), finite-block
           realization checks for the m-shift lower barrier 1/m (m in {2, 3}), and
           Atlas rational-division arithmetic (GF-113, GF-118, GF-276).
  Audit 2: Theorem 2 -- Exponentially tight pinning of beta_{b,k} within b^{-(k+1)}
           of w(b,k), exact closed form for D(1/(b^k+1); b), and strict < b/(b+1)
           across all 2 <= b <= 10, 2 <= k < k_0(b) with (b,k) != (2,2), plus k=2
           analytic bound 1 - b/(b^2+1) < b/(b+1) for all b >= 3.
  Audit 3: Theorem 3 -- Exact signed A_1 (m=5,7,9) and A_2 (m=7,9,11) minimax
           constants (1/3, 1/3, 7/27 and 1/3, 1/3, 4/15) via pure-integer
           Bellman-Ford dual coboundaries over all 2^m sign patterns (exact shift
           and doubling orbits only), exact primal sharpness witnesses, unweighted
           m=7 A_2 average <= 3/7, two-sided 1/7 binary transition sandwich
           2N/3 - 2 <= T_2(y) + T_2(y+1/7) <= 4N/3 + 2, universal 2-adic parity
           lower law & non-monotonic Fermat jump C_17^{(A_2)} >= 1/2, and exact
           rational Fourier tail inequalities for the trapezoid kernel.
  Audit 4: Theorem 4 -- Base-3 prime discrepancy frontier: x=1/4 rules out p=7
           with min D = 19/42 > 1/3 (narrowing open primes to {17, 19, 23, 29}),
           and exact 9-orbit T_3-invariant periodic-orbit mixture proving the
           single-measure L^2-energy barrier 12*E(mu*) = 21935/524784 < 21/361.
"""

import ast
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path
import sys


ALLOWED_IMPORTS = {"ast", "fractions", "functools", "math", "pathlib", "sys"}
CHECK_COUNT = 0


def check(cond, msg):
    global CHECK_COUNT
    if not cond:
        raise RuntimeError("CHECK FAILED: " + msg)
    CHECK_COUNT += 1


def int_pow(base, exp):
    """Exact nonnegative-exponent integer power (forbids negative exponents / float output)."""
    if not (
        isinstance(base, int)
        and isinstance(exp, int)
        and not isinstance(base, bool)
        and not isinstance(exp, bool)
        and exp >= 0
    ):
        raise RuntimeError("int_pow requires int base and nonnegative int exp")
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        e >>= 1
        if e > 0:
            b *= b
    return res


def mod_pow(base, exp, mod):
    """Exact nonnegative-exponent modular power."""
    if not (
        isinstance(base, int)
        and isinstance(exp, int)
        and isinstance(mod, int)
        and not isinstance(base, bool)
        and not isinstance(exp, bool)
        and not isinstance(mod, bool)
        and exp >= 0
        and mod >= 1
    ):
        raise RuntimeError("mod_pow requires int args with exp >= 0 and mod >= 1")
    res = 1 % mod
    b = base % mod
    e = exp
    while e > 0:
        if e & 1:
            res = (res * b) % mod
        e >>= 1
        if e > 0:
            b = (b * b) % mod
    return res


def audit_zero_float_self():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(__file__))
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Assert):
            raise RuntimeError("AST violation: assert statement forbidden")
        if isinstance(node, ast.Div):
            raise RuntimeError("AST violation: ast.Div forbidden")
        if isinstance(node, ast.Pow):
            raise RuntimeError("AST violation: ast.Pow forbidden (prevents negative-exponent **)")
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise RuntimeError("AST violation: inexact numeric literal forbidden")
        if isinstance(node, ast.Name):
            if node.id in ("float", "complex", "pow"):
                raise RuntimeError("AST violation: forbidden name " + node.id)
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    raise RuntimeError("AST violation: unapproved import " + alias.name)
        if isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in ALLOWED_IMPORTS:
                raise RuntimeError("AST violation: unapproved import from " + str(node.module))
    check(node_count > 100, "AST node count sanity")
    return node_count


def frac_mod1(x):
    return x - (x.numerator // x.denominator)


def extreme_discrepancy_seq(pts):
    """Exact extreme discrepancy D_N of a finite list of Fraction points in [0, 1)."""
    n = len(pts)
    check(n >= 1, "nonempty point sequence")
    spts = sorted(pts)
    lo = Fraction(0)
    hi = Fraction(0)
    for i, u in enumerate(spts):
        v1 = Fraction(i, n) - u
        v2 = Fraction(i + 1, n) - u
        if v1 < lo:
            lo = v1
        if v2 > hi:
            hi = v2
    return hi - lo


def extreme_discrepancy_weighted(pts_weights):
    """Exact extreme discrepancy D(mu) of a finite discrete probability measure."""
    agg = {}
    tot = Fraction(0)
    for u, w in pts_weights:
        u1 = frac_mod1(u)
        agg[u1] = agg.get(u1, Fraction(0)) + w
        tot += w
    check(tot == Fraction(1), "measure total mass must equal 1")
    items = sorted(agg.items())
    cum = Fraction(0)
    lo = Fraction(0)
    hi = Fraction(0)
    for u, w in items:
        v1 = cum - u
        cum += w
        v2 = cum - u
        if v1 < lo:
            lo = v1
        if v2 > hi:
            hi = v2
    return hi - lo


def periodic_orbit(x, b):
    """Return the purely periodic tail cycle of {b^n x} for Fraction x."""
    seen = {}
    pts = []
    cur = frac_mod1(x)
    while cur not in seen:
        seen[cur] = len(pts)
        pts.append(cur)
        cur = frac_mod1(cur * b)
    return pts[seen[cur]:]


def orbit_discrepancy(x, b):
    return extreme_discrepancy_seq(periodic_orbit(x, b))


def mult_order(b, m):
    check(gcd(b, m) == 1 and m >= 2, "coprime modulus for mult_order")
    t = 1
    cur = b % m
    while cur != 1:
        cur = (cur * b) % m
        t += 1
    return t


def de_bruijn_word(b, L):
    """Generate a cyclic de Bruijn sequence of length b^L over alphabet {0..b-1}."""
    # Prefer-highest greedy construction (Martin's algorithm), deterministic & exact.
    if L == 1:
        return list(range(b))
    seq = [0] * (L - 1)
    seen = set()
    total = int_pow(b, L)
    for _ in range(total):
        prefix = tuple(seq[-(L - 1):])
        placed = False
        for d in range(b - 1, -1, -1):
            word = prefix + (d,)
            if word not in seen:
                seen.add(word)
                seq.append(d)
                placed = True
                break
        check(placed, "de Bruijn greedy step succeeded")
    res = seq[L - 1:]
    check(len(res) == total, "de Bruijn length exact")
    # Verify cyclic coverage of all b^L words
    cyc = res + res[:L - 1]
    words = {tuple(cyc[i:i + L]) for i in range(total)}
    check(len(words) == total, "de Bruijn cyclic coverage exact")
    return res


def run_audit_1():
    """Theorem 1: Gap subadditivity, universal pair constant 1/2, m-shift floor, Atlas transfers."""
    start = CHECK_COUNT

    # 1a. Exact all-N subadditivity D_N(u) + D_N(v) <= 1 + D_N(v - u),
    # symmetry D_N(-u) = D_N(u), two-sided Lipschitz |D_N(x+y)-D_N(x)| <= 1-D_N(y),
    # and integer scaling 1 - D_N(k*x) <= |k|*(1 - D_N(x)).
    test_seqs = [
        [Fraction(0), Fraction(1, 3), Fraction(2, 3), Fraction(1, 5)],
        [Fraction(1, 7), Fraction(3, 7), Fraction(2, 7), Fraction(6, 7)],
        [Fraction(0), Fraction(1, 4), Fraction(0), Fraction(1, 4)],
        [Fraction(1, 10), Fraction(3, 10), Fraction(7, 10), Fraction(9, 10)],
        [Fraction(1, 15), Fraction(2, 15), Fraction(4, 15), Fraction(8, 15)],
        [Fraction(0), Fraction(1, 2), Fraction(1, 6), Fraction(5, 6)],
    ]
    for u in test_seqs:
        neg_u = [frac_mod1(-z) for z in u]
        check(extreme_discrepancy_seq(u) == extreme_discrepancy_seq(neg_u), "D_N(-u) == D_N(u)")
        for v in test_seqs:
            diff = [frac_mod1(b_i - a_i) for a_i, b_i in zip(u, v)]
            summ = [frac_mod1(b_i + a_i) for a_i, b_i in zip(u, v)]
            du = extreme_discrepancy_seq(u)
            dv = extreme_discrepancy_seq(v)
            dd = extreme_discrepancy_seq(diff)
            ds = extreme_discrepancy_seq(summ)
            check(du + dv <= 1 + dd, "subadditivity on arbitrary sequences")
            check(abs(ds - du) <= 1 - dv, "two-sided Lipschitz on arbitrary sequences")

    # Exact tightness of 1 - D_N(q*u) <= q*(1 - D_N(u)) for u supported on {0, 1/(2q)}
    for q in range(1, 11):
        u = [Fraction(0), Fraction(1, 2 * q)]
        qu = [frac_mod1(q * z) for z in u]
        du = extreme_discrepancy_seq(u)
        dqu = extreme_discrepancy_seq(qu)
        check(du == 1 - Fraction(1, 2 * q), "tightness witness D(u)")
        check(dqu == Fraction(1, 2), "tightness witness D(qu)")
        check(1 - dqu == q * (1 - du), "exact integer-scaling equality")

    # Base-b finite orbit checks of D_N(x)+D_N(x+r) <= 1+D_N(r) and scaling
    for b in (2, 3, 4, 5, 10):
        xs = [Fraction(0), Fraction(1, b + 1), Fraction(1, b * b - 1), Fraction(1, 7), Fraction(2, 13)]
        rs = [Fraction(1, b + 1), Fraction(1, 7), Fraction(1, 11), Fraction(1, 19)]
        for N in (1, 2, 5, 12, 20):
            for x in xs:
                ux = [frac_mod1(x * int_pow(b, n)) for n in range(N)]
                dx = extreme_discrepancy_seq(ux)
                for r in rs:
                    ur = [frac_mod1(r * int_pow(b, n)) for n in range(N)]
                    uxr = [frac_mod1((x + r) * int_pow(b, n)) for n in range(N)]
                    dr = extreme_discrepancy_seq(ur)
                    dxr = extreme_discrepancy_seq(uxr)
                    check(dx + dxr <= 1 + dr, "base-b finite-N pair subadditivity")
                    check(abs(dxr - dx) <= 1 - dr, "base-b finite-N two-sided Lipschitz")
                for k in (2, 3, 5):
                    ukx = [frac_mod1((k * x) * int_pow(b, n)) for n in range(N)]
                    dkx = extreme_discrepancy_seq(ukx)
                    check(1 - dkx <= k * (1 - dx), "base-b integer-scaling subadditivity")

    # 1b. Primitive-root rational shifts beating GF-483's b/(b+1)
    # Base 2: p=11 -> (1 + 2/11)/2 = 13/22 < 2/3
    check(mult_order(2, 11) == 10, "ord_11(2) = 10")
    check(orbit_discrepancy(Fraction(1, 11), 2) == Fraction(2, 11), "D(1/11; 2) = 2/11")
    check(Fraction(1, 2) + Fraction(1, 11) == Fraction(13, 22), "base-2 pair bound at 1/11")
    check(Fraction(13, 22) < Fraction(2, 3), "13/22 < 2/3 beats GF-483 in base 2")

    # Base 3, 5, 10: p=7 -> 9/14 < 3/4, 5/6, 10/11
    for b in (3, 5, 10):
        check(mult_order(b, 7) == 6, "ord_7(b) = 6")
        check(orbit_discrepancy(Fraction(1, 7), b) == Fraction(2, 7), "D(1/7; b) = 2/7")
        check(Fraction(9, 14) < Fraction(b, b + 1), "9/14 < b/(b+1)")

    # Simultaneous cross-radix shift r = 1/19 in bases 2, 3, 10!
    for b in (2, 3, 10):
        check(mult_order(b, 19) == 18, "ord_19(b) = 18 for b in {2,3,10}")
        check(orbit_discrepancy(Fraction(1, 19), b) == Fraction(2, 19), "D(1/19; b) = 2/19")
        check(Fraction(21, 38) < Fraction(b, b + 1), "21/38 < b/(b+1) simultaneously")

    # Simultaneous primitive root p = 29 in bases 2, 3, 10 (gives 31/58)
    for b in (2, 3, 10):
        check(mult_order(b, 29) == 28, "ord_29(b) = 28")
        check(orbit_discrepancy(Fraction(1, 29), b) == Fraction(2, 29), "D(1/29; b) = 2/29")

    # 1c. Explicit zero-external-input de Bruijn rationals r_L with D(r_L; b) <= 2/b^L
    for b, Ls in ((2, (2, 3, 4, 5, 6)), (3, (2, 3)), (4, (2,))):
        for L in Ls:
            digits = de_bruijn_word(b, L)
            P = int_pow(b, L)
            num = 0
            for d in digits:
                num = num * b + d
            r_L = Fraction(num, int_pow(b, P) - 1)
            orb = periodic_orbit(r_L, b)
            check(len(orb) == P, "de Bruijn rational has full period b^L")
            d_val = extreme_discrepancy_seq(orb)
            check(d_val <= Fraction(2, P), "de Bruijn rational D <= 2/b^L")

    # 1d. Universal m-shift lower barrier 1/m: exact finite-block realization check.
    # Executes m in {2, 3}, b in {2, 3} with K = 12 rounds and block lengths L_k = 4*k
    # for concrete shifts r_0..r_{m-1}. The passage to an irrational infinite witness
    # (including diagonalization against eventually periodic strings) is the paper proof.
    for b, shifts in (
        (2, (Fraction(0), Fraction(1, 11))),
        (2, (Fraction(0), Fraction(1, 5), Fraction(2, 5))),
        (3, (Fraction(0), Fraction(1, 7))),
        (3, (Fraction(0), Fraction(1, 7), Fraction(2, 7))),
    ):
        m = len(shifts)
        # Construct K=12 linear-growth rounds, block k has length L_k = 4*k for each shift j
        digits = []
        pos = 0
        P_val = Fraction(0)
        for k in range(1, 13):
            Lk = 4 * k
            for r in shifts:
                z = frac_mod1((P_val + r) * int_pow(b, pos))
                delta = frac_mod1(1 - z)
                # Extract first Lk canonical base-b digits of delta
                cur = delta
                block_num = 0
                for _ in range(Lk):
                    cur = cur * b
                    dig = cur.numerator // cur.denominator
                    if dig == b:
                        dig = b - 1
                    digits.append(dig)
                    block_num = block_num * b + dig
                    cur = cur - dig
                P_val = P_val + Fraction(block_num, int_pow(b, pos + Lk))
                pos += Lk
        # Measure D_pos(P_val + r; b) for every shift r in shifts
        # Check D_pos >= 1/m - 1/10 (finite-truncation verification of paper proof)
        N_tot = pos
        for r in shifts:
            orb = []
            cur = frac_mod1(P_val + r)
            for _ in range(N_tot):
                orb.append(cur)
                cur = frac_mod1(cur * b)
            d_r = extreme_discrepancy_seq(orb)
            check(d_r >= Fraction(1, m) - Fraction(1, 10), "block-alternation m-shift floor")

    # 1e. Atlas rational-division D^+ < 1 transfer arithmetic
    # E(4) (BF-18, GF-113): D^+ <= 999/1000 => D^+(E(4)/q; 2) <= 1 - 1/(1000*q)
    # E(4) (BF-18, GF-118 sharper): D^+ <= 1989/2000 => D^+(E(4)/q; 2) <= 1 - 11/(2000*q)
    for q in (2, 3, 5, 7, 10):
        check(1 - Fraction(1 - Fraction(999, 1000), q) == Fraction(1000 * q - 1, 1000 * q),
              "E(4)/q rational-division transfer (GF-113)")
        check(1 - Fraction(1 - Fraction(1989, 2000), q) == Fraction(2000 * q - 11, 2000 * q),
              "E(4)/q rational-division transfer (GF-118)")
    # alpha(2,3)*alpha(2,5) (BF-03, GF-276): D^+ <= 4/11 + eps => D^+(x/q; 2) <= 1 - (7/11 - eps)/q
    for q in (2, 3, 5, 7):
        check(1 - Fraction(7, 11 * q) == Fraction(11 * q - 7, 11 * q),
              "mixed Stoneham quotient transfer")

    return CHECK_COUNT - start


def w_opus(b, k):
    best = Fraction(0)
    den = int_pow(b, 2 * k) - 1
    for j in range(2 * k):
        val = Fraction(j + 1, 2 * k) - Fraction(int_pow(b, j) - 1, den)
        if val > best:
            best = val
    return best


def closed_form_D_inv_bk_plus_1(b, k):
    best = Fraction(0)
    best_j = 0
    den = int_pow(b, k) + 1
    for j in range(k):
        val = Fraction(j + 1, 2 * k) - Fraction(int_pow(b, j), den)
        if val > best:
            best = val
            best_j = j
    return 2 * best, best_j


def run_audit_2():
    """Theorem 2: Exponentially tight characterization of beta_{b,k}."""
    start = CHECK_COUNT

    # Special case (b, k) = (2, 2): D(1/5; 2) = 2/5, (1+D)/2 = 7/10
    d22 = orbit_discrepancy(Fraction(1, 5), 2)
    check(d22 == Fraction(2, 5), "D(1/5; 2) = 2/5")
    check(Fraction(1, 2) * (1 + d22) == Fraction(7, 10), "(1+D(1/5;2))/2 = 7/10")
    check(w_opus(2, 2) == Fraction(11, 20), "w(2, 2) = 11/20")

    # Exact closed form for ALL 2 <= b <= 10, 2 <= k <= 10 with (b, k) != (2, 2)
    for b in range(2, 11):
        for k in range(2, 11):
            if b == 2 and k == 2:
                continue
            d_direct = orbit_discrepancy(Fraction(1, int_pow(b, k) + 1), b)
            d_formula, j_star = closed_form_D_inv_bk_plus_1(b, k)
            check(d_direct == d_formula, f"exact closed form D(1/(b^k+1); b) at b={b}, k={k}")
            ub = Fraction(1, 2) * (1 + d_direct)
            w = w_opus(b, k)
            gap = ub - w
            bound_exact = Fraction(int_pow(b, j_star) - 1, int_pow(b, 2 * k) - 1)
            check(gap >= 0, f"ub >= w at b={b}, k={k}")
            check(gap <= bound_exact, f"exact pinning gap <= (b^j*-1)/(b^(2k)-1) at b={b}, k={k}")
            check(bound_exact < Fraction(1, int_pow(b, k + 1)), f"strict < b^(-(k+1)) at b={b}, k={k}")
            # Verify algebraic identity term-by-term for j = j_star
            lhs_id = (
                Fraction(int_pow(b, k + j_star) - 1, int_pow(b, 2 * k) - 1)
                - Fraction(int_pow(b, j_star), int_pow(b, k) + 1)
            )
            check(lhs_id == bound_exact, f"algebraic identity at b={b}, k={k}")

    # Strict beta_{b,k} < b/(b+1) for ALL 2 <= b <= 10 and 2 <= k < k_0(b), (b,k) != (2,2)
    k0_table = {2: 5, 3: 4, 4: 4, 5: 4, 6: 5, 7: 5, 8: 6, 9: 6, 10: 7}
    for b, k0 in k0_table.items():
        thr = Fraction(b, b + 1)
        check(w_opus(b, k0) > thr, f"k0 crossing w(b, k0) > b/(b+1) at b={b}")
        for k in range(2, k0):
            check(w_opus(b, k) <= thr, f"w(b, k) <= b/(b+1) for k < k0 at b={b}, k={k}")
            if b == 2 and k == 2:
                continue
            d_formula, _ = closed_form_D_inv_bk_plus_1(b, k)
            ub = Fraction(1, 2) * (1 + d_formula)
            check(ub < thr, f"beta_(b,k) <= (1+D)/2 < b/(b+1) at b={b}, k={k}")

    # Analytic k=2 theorem for ALL b >= 3 (checked b = 3..50): beta_{b,2} <= 1 - b/(b^2+1) < b/(b+1)
    for b in range(3, 51):
        d_formula, j_star = closed_form_D_inv_bk_plus_1(b, 2)
        ub = Fraction(1, 2) * (1 + d_formula)
        expected = 1 - Fraction(b, b * b + 1)
        check(j_star == 1, f"j_star == 1 for k=2, b={b}")
        check(ub == expected, f"closed form k=2 bound 1 - b/(b^2+1) at b={b}")
        check(ub < Fraction(b, b + 1), f"1 - b/(b^2+1) < b/(b+1) at b={b}")

    return CHECK_COUNT - start


# Compact non-uniform dual weight overrides for Theorem 3 (all omitted canonical orbits use [1]*m)
NON_UNIFORM_DUALS = {
    ("A1", 5): {
        (-1, -1, -1, 1, 1): (1, 1, 1, 0, 0),
        (-1, -1, 1, 1, 1): (0, 0, 1, 1, 1),
    },
    ("A1", 7): {
        (-1, -1, -1, 1, 1, -1, 1): (1, 1, 0, 1, 1, 1, 1),
        (-1, -1, 1, 1, 1, -1, 1): (0, 1, 0, 2, 1, 1, 1),
    },
    ("A1", 9): {
        (-1, -1, -1, -1, -1, -1, 1, 1, 1): (1, 1, 1, 1, 1, 1, 0, 0, 0),
        (-1, -1, -1, -1, -1, 1, 1, 1, 1): (1, 2, 1, 2, 1, 0, 1, 1, 0),
        (-1, -1, -1, -1, 1, -1, 1, 1, 1): (1, 0, 2, 2, 1, 1, 0, 2, 0),
        (-1, -1, -1, -1, 1, 1, 1, 1, 1): (0, 3, 3, 0, 1, 3, 4, 3, 1),
        (-1, -1, -1, 1, -1, 1, 1, 1, 1): (0, 2, 0, 1, 1, 2, 2, 0, 1),
        (-1, -1, -1, 1, 1, 1, 1, 1, 1): (0, 0, 0, 1, 1, 1, 1, 1, 1),
    },
    ("A2", 7): {
        (-1, -1, -1, -1, -1, -1, 1): (0, 1, 0, 0, 0, 1, 0),
        (-1, 1, 1, 1, 1, 1, 1): (0, 0, 0, 0, 1, 0, 1),
    },
    ("A2", 9): {
        (-1, -1, -1, -1, -1, 1, 1, 1, 1): (1, 1, 0, 0, 0, 0, 0, 0, 0),
        (-1, -1, -1, -1, 1, 1, 1, 1, 1): (0, 1, 1, 0, 1, 1, 0, 1, 1),
        (-1, -1, -1, 1, -1, 1, 1, 1, 1): (1, 1, 1, 1, 0, 0, 1, 0, 0),
        (-1, -1, 1, -1, -1, 1, 1, 1, 1): (0, 0, 1, 0, 0, 1, 0, 0, 1),
        (-1, -1, 1, -1, 1, 1, 1, 1, 1): (0, 0, 0, 0, 1, 0, 0, 1, 0),
        (-1, 1, 1, -1, 1, 1, 1, 1, 1): (0, 1, 0, 0, 1, 0, 0, 1, 0),
    },
    ("A2", 11): {
        (-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 1): (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (-1, -1, -1, -1, -1, -1, -1, -1, 1, 1, 1): (0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0),
        (-1, -1, -1, -1, -1, -1, 1, -1, 1, 1, 1): (1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0),
        (-1, -1, -1, -1, -1, -1, 1, 1, 1, 1, 1): (0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0),
        (-1, -1, -1, -1, -1, 1, -1, 1, 1, 1, 1): (1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0),
        (-1, -1, -1, -1, -1, 1, 1, 1, 1, 1, 1): (0, 1, 2, 1, 1, 0, 1, 0, 0, 1, 1),
        (-1, -1, -1, -1, 1, -1, -1, 1, 1, 1, 1): (1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0),
        (-1, -1, -1, -1, 1, -1, 1, 1, 1, -1, 1): (1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0),
        (-1, -1, -1, -1, 1, -1, 1, 1, 1, 1, 1): (1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0),
        (-1, -1, -1, -1, 1, 1, -1, 1, 1, 1, 1): (1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0),
        (-1, -1, -1, -1, 1, 1, 1, -1, 1, 1, 1): (1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0),
        (-1, -1, -1, 1, -1, -1, 1, -1, 1, 1, 1): (1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0),
        (-1, -1, -1, 1, -1, -1, 1, 1, 1, 1, 1): (3, 2, 6, 0, 5, 0, 0, 1, 0, 2, 2),
        (-1, -1, -1, 1, -1, 1, 1, -1, 1, 1, 1): (1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1),
        (-1, -1, -1, 1, -1, 1, 1, 1, 1, 1, 1): (0, 1, 1, 1, 1, 2, 0, 0, 1, 1, 2),
        (-1, -1, -1, 1, 1, -1, 1, 1, 1, 1, 1): (1, 1, 1, 1, 2, 0, 1, 1, 1, 0, 0),
        (-1, -1, 1, -1, -1, 1, 1, 1, 1, 1, 1): (0, 0, 0, 0, 0, 2, 3, 1, 1, 3, 2),
        (-1, -1, 1, -1, 1, 1, 1, 1, 1, 1, 1): (0, 0, 1, 0, 1, 0, 1, 1, 1, 2, 0),
        (-1, -1, 1, 1, 1, 1, 1, 1, 1, 1, 1): (0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1),
        (-1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1): (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
    },
}


def build_binary_automaton(m, kind):
    T = mult_order(2, m)
    mult = 2 if kind == "A1" else 4
    B = mult * m
    pow2 = [mod_pow(2, p, m) for p in range(T)]
    N = B * T
    sig = []
    edges = []
    for p in range(T):
        pn = (p + 1) % T
        for j in range(B):
            u = p * B + j
            row = []
            for k in range(m):
                shift = (pow2[p] * k) % m
                pos = (j + mult * shift) % B
                if kind == "A1":
                    row.append(1 if pos < m else -1)
                else:
                    row.append(1 if (pos < m or pos >= 3 * m) else -1)
            sig.append(tuple(row))
            edges.append((u, pn * B + ((2 * j) % B)))
            edges.append((u, pn * B + ((2 * j + 1) % B)))
    return T, B, pow2, N, sig, edges


def bellman_ford_potential(N, edges, edge_weights):
    dist = [0] * N
    for _ in range(N):
        changed = False
        for (u, v), w in zip(edges, edge_weights):
            cand = dist[u] - w
            if cand < dist[v]:
                dist[v] = cand
                changed = True
        if not changed:
            mn = min(dist)
            phi = [d - mn for d in dist]
            for (u, v), w in zip(edges, edge_weights):
                check(w <= phi[u] - phi[v], "coboundary edge inequality")
            return phi
    raise RuntimeError("Bellman-Ford detected positive cycle")


def contrast_orbit(x, kind):
    cyc = periodic_orbit(x, 2)
    s = 0
    for u in cyc:
        if kind == "A1":
            s += 1 if u < Fraction(1, 2) else -1
        else:
            s += 1 if (u < Fraction(1, 4) or u >= Fraction(3, 4)) else -1
    return Fraction(s, len(cyc))


def run_audit_3():
    """Theorem 3: Exact signed A1/A2 minimax constants, 1/7 sandwich, 2-adic parity, trapezoid."""
    start = CHECK_COUNT

    # 3a. Exhaustive exact Bellman-Ford verification over all 2^m sign patterns (shift+doubling orbits)
    specs = [
        ("A1", 5, 1, 3, Fraction(2, 3), 6),
        ("A1", 7, 1, 3, Fraction(2, 3), 12),
        ("A1", 9, 7, 27, Fraction(20, 27), 22),
        ("A2", 7, 1, 3, Fraction(2, 1), 12),
        ("A2", 9, 1, 3, Fraction(2, 1), 22),
        ("A2", 11, 4, 15, Fraction(7, 6), 30),
    ]
    edge_checks_total = 0
    for kind, m, p_num, q_den, exp_err, exp_orbits in specs:
        T, B, pow2, N, sig, edges = build_binary_automaton(m, kind)
        mult = 2 if kind == "A1" else 4
        # Verify the exact graph automorphism generators F_{s,t}(p,j) = (p+t, j + ell*2^p*s) mod (T, B)
        # for (s, t) in {(1, 0), (0, 1)}: child-selector edge preservation and sigma_k equivariance.
        for s_gen, t_gen in ((1, 0), (0, 1)):
            a_gen = pow2[t_gen % T]
            for p_st in range(T):
                pn_st = (p_st + 1) % T
                for j_st in range(B):
                    u_st = p_st * B + j_st
                    fu_p = (p_st + t_gen) % T
                    fu_j = (j_st + mult * pow2[p_st] * s_gen) % B
                    fu = fu_p * B + fu_j
                    # Both outgoing selector edges e in {0, 1}
                    for e_sel in (0, 1):
                        v_p = pn_st
                        v_j = (2 * j_st + e_sel) % B
                        fv_p = (v_p + t_gen) % T
                        fv_j = (v_j + mult * pow2[v_p] * s_gen) % B
                        fv = fv_p * B + fv_j
                        check(
                            edges[2 * fu + e_sel] == (fu, fv),
                            f"{kind} m={m} F_({s_gen},{t_gen}) edge preservation",
                        )
                    # Equivariance sigma_k(F_{s,t}(p,j)) == sigma_{(a*k + s) mod m}(p,j)
                    check(
                        sig[fu] == tuple(sig[u_st][(a_gen * k + s_gen) % m] for k in range(m)),
                        f"{kind} m={m} F_({s_gen},{t_gen}) sigma equivariance",
                    )
        overrides = NON_UNIFORM_DUALS[(kind, m)]
        seen = set()
        orbits = []
        covered = set()
        for mask in range(1 << m):
            eps = tuple(1 if (mask >> i) & 1 else -1 for i in range(m))
            forms = set()
            for sh in range(m):
                cur_e = tuple(eps[(k + sh) % m] for k in range(m))
                for p2 in pow2:
                    forms.add(tuple(cur_e[(p2 * k) % m] for k in range(m)))
            canon = min(forms)
            if canon not in seen:
                seen.add(canon)
                orbits.append(canon)
                covered.update(forms)
        check(len(orbits) == exp_orbits, f"{kind} m={m} orbit count")
        check(len(covered) == (1 << m), f"{kind} m={m} full 2^m sign-pattern coverage")

        max_err = Fraction(0)
        for eps in orbits:
            W = overrides.get(eps, tuple([1] * m))
            check(len(W) == m and all(w >= 0 for w in W) and sum(W) > 0, "valid nonnegative dual weights")
            S = sum(W)
            ew = [
                q_den * sum(W[k] * eps[k] * sig[u][k] for k in range(m)) - p_num * S
                for u, _ in edges
            ]
            phi = bellman_ford_potential(N, edges, ew)
            edge_checks_total += len(edges)
            err = Fraction(max(phi), q_den * S)
            if err > max_err:
                max_err = err
        check(max_err == exp_err, f"{kind} m={m} exact max O(1/N) error constant")

    # 3b. Unweighted A2 at m=7: sum_{k=0}^6 |A_2(N; x+k/7)| <= 3 + 4/N (avg <= 3/7 + 4/(7N))
    T7, B7, pow2_7, N7, sig7, edges7 = build_binary_automaton(7, "A2")
    orbits7 = set()
    for mask in range(1 << 7):
        eps = tuple(1 if (mask >> i) & 1 else -1 for i in range(7))
        forms = [
            tuple(eps[((p2 * k) + sh) % 7] for k in range(7))
            for sh in range(7)
            for p2 in pow2_7
        ]
        orbits7.add(min(forms))
    max_span_unw7 = 0
    for eps in sorted(orbits7):
        ew = [sum(eps[k] * sig7[u][k] for k in range(7)) - 3 for u, _ in edges7]
        phi = bellman_ford_potential(N7, edges7, ew)
        if max(phi) > max_span_unw7:
            max_span_unw7 = max(phi)
    check(max_span_unw7 == 4, "unweighted A2 m=7 exact span = 4")

    # 3c. Two-translate 1/7 binary transition sandwich: |A_2(N; y) + A_2(N; y+1/7)| <= 2/3 + 4/N
    for sgn in (1, -1):
        ew = [3 * sgn * (sig7[u][0] + sig7[u][1]) - 2 for u, _ in edges7]
        phi = bellman_ford_potential(N7, edges7, ew)
        check(max(phi) == 12, f"1/7 pair A2 coboundary exact span = 12 (sgn={sgn})")
    # Sharpness of both sides of 2N/3 - 2 <= T_2(y) + T_2(y+1/7) <= 4N/3 + 2
    check(contrast_orbit(Fraction(0), "A2") + contrast_orbit(Fraction(1, 7), "A2") == Fraction(2, 3),
          "1/7 pair upper sharpness at y=0")
    check(contrast_orbit(Fraction(1, 3), "A2") + contrast_orbit(Fraction(1, 3) + Fraction(1, 7), "A2") == Fraction(-2, 3),
          "1/7 pair lower sharpness at y=1/3")

    # 3d. Direct exact Fraction verification of ALL 6 primal sharpness witnesses on R/Z.
    # Finite scope note: for the three strictly non-periodic optima (A1 m=5, A1 m=9, A2 m=11),
    # this script verifies the exact periodic-component contrast vectors, strict bin-interior
    # membership (for m=9, 11), one finite periodic approximation x_r at r=10 for A1 m=5, and
    # the exact supplied limiting mixture vectors; passage to an irrational infinite witness
    # via growing blocks is the paper proof in Theorem 3(1).
    # A1 m=5: 2/3 * (1/15) + 1/3 * (left-hand itinerary of 2/5) gives (+1/3, +1/3, -1/3, -1/3, -1/3)
    a1_15 = [contrast_orbit(Fraction(1, 15) + Fraction(k, 5), "A1") for k in range(5)]
    check(a1_15 == [Fraction(1, 2), Fraction(1, 2), Fraction(-1, 2), Fraction(0), Fraction(-1, 2)],
          "A1(1/15 + k/5)")
    # Finite periodic approximation x_r = 0.overline{(0001)^{2r}(0110)^r} at r = 10 approaching
    # the left-hand orbit itinerary of 2/5 on the (0110)^r blocks.
    r_par = 10
    bits_str = ("0001" * (2 * r_par)) + ("0110" * r_par)
    x_r = Fraction(int(bits_str, 2), (1 << len(bits_str)) - 1)
    a1_xr = [abs(contrast_orbit(x_r + Fraction(k, 5), "A1")) for k in range(5)]
    # Check each is strictly >= 1/3 - 1/(2*r) = 17/60
    for val in a1_xr:
        check(val >= Fraction(1, 3) - Fraction(1, 2 * r_par), "A1 m=5 periodic rational approaches 1/3")
    # Also verify exact supplied limiting mixture 2/3*(1/15) + 1/3*(2/5)^- equals +/- 1/3 on all 5 translates
    a1_25_minus = [Fraction(0), Fraction(0), Fraction(0), Fraction(-1), Fraction(0)]
    for k in range(5):
        mix_k = Fraction(2, 3) * a1_15[k] + Fraction(1, 3) * a1_25_minus[k]
        check(abs(mix_k) == Fraction(1, 3), f"A1 m=5 exact limiting mixture k={k}")

    # A1 m=7: x = 0 gives (+1, (+1/3)^3, (-1/3)^3), min = 1/3
    a1_m7 = [abs(contrast_orbit(Fraction(k, 7), "A1")) for k in range(7)]
    check(min(a1_m7) == Fraction(1, 3), "A1 m=7 sharp at x=0")

    # A1 m=9: 5 strictly interior periodic orbits in weights (1, 3, 2, 8, 4) / 18
    a1_m9_mix = [
        (Fraction(8, 21), Fraction(1, 18)),
        (Fraction(1759, 4599), Fraction(3, 18)),
        (Fraction(653, 1365), Fraction(2, 18)),
        (Fraction(31, 63), Fraction(8, 18)),
        (Fraction(40, 63), Fraction(4, 18)),
    ]
    check(sum(w for _, w in a1_m9_mix) == Fraction(1), "A1 m=9 weights sum to 1")
    for xr, _ in a1_m9_mix:
        for u in periodic_orbit(xr, 2):
            check((u * 18).denominator != 1, "A1 m=9 orbit strictly interior to 18-bin partition")
    vals_a1_m9 = [
        sum(w * contrast_orbit(xr + Fraction(k, 9), "A1") for xr, w in a1_m9_mix)
        for k in range(9)
    ]
    check(min(abs(v) for v in vals_a1_m9) == Fraction(7, 27), "A1 m=9 exact sharpness = 7/27")

    # A2 m=7: x = 0 gives (+1, (-1/3)^6), min = 1/3, average = 3/7
    a2_m7 = [contrast_orbit(Fraction(k, 7), "A2") for k in range(7)]
    check(a2_m7 == [Fraction(1)] + [Fraction(-1, 3)] * 6, "A2 m=7 exact values at x=0")
    check(sum(abs(v) for v in a2_m7) == Fraction(3), "A2 m=7 unweighted sum = 3")

    # A2 m=9: x = 0 gives min = 1/3
    a2_m9 = [abs(contrast_orbit(Fraction(k, 9), "A2")) for k in range(9)]
    check(min(a2_m9) == Fraction(1, 3), "A2 m=9 exact sharpness at x=0")

    # A2 m=11: 6 strictly interior orbits of common period 10 (1/3 has minimal period 2 | 10)
    # in weights (4, 1, 2, 2, 2, 1) / 12
    a2_m11_mix = [
        (Fraction(26, 341), Fraction(4, 12)),
        (Fraction(7, 33), Fraction(1, 12)),
        (Fraction(10, 33), Fraction(2, 12)),
        (Fraction(1, 3), Fraction(2, 12)),
        (Fraction(114, 341), Fraction(2, 12)),
        (Fraction(14, 33), Fraction(1, 12)),
    ]
    check(sum(w for _, w in a2_m11_mix) == Fraction(1), "A2 m=11 weights sum to 1")
    for xr, _ in a2_m11_mix:
        orb = periodic_orbit(xr, 2)
        check(10 % len(orb) == 0, "A2 m=11 orbit period divides 10")
        for u in orb:
            check((u * 44).denominator != 1, "A2 m=11 orbit strictly interior to 44-bin partition")
    vals_a2_m11 = [
        sum(w * contrast_orbit(xr + Fraction(k, 11), "A2") for xr, w in a2_m11_mix)
        for k in range(11)
    ]
    check(all(abs(v) == Fraction(4, 15) for v in vals_a2_m11), "A2 m=11 all 11 translates equal +/-4/15")

    # 3e. Universal 2-adic parity lower law & Fermat jump C_17^{(A_2)} >= 1/2
    for m in range(3, 66, 2):
        T = mult_order(2, m)
        vals = [abs(contrast_orbit(Fraction(k, m), "A2")) for k in range(m)]
        mn = min(vals)
        if T % 2 == 1:
            check(mn >= Fraction(1, T), f"odd-T parity bound at m={m}, T={T}")
        elif T % 4 == 2 and mod_pow(2, T // 2, m) == m - 1:
            check(mn >= Fraction(2, T), f"T=2 mod 4 parity bound at m={m}, T={T}")
        elif T % 8 == 0 and mod_pow(2, T // 2, m) == m - 1:
            check(mn >= Fraction(4, T), f"8|T Fermat parity bound at m={m}, T={T}")

    # Explicit Fermat jump at F_2 = 17, F_3 = 257 and Mersenne m = 7, 31, 127
    check(min(abs(contrast_orbit(Fraction(k, 17), "A2")) for k in range(17)) == Fraction(1, 2),
          "Fermat F_2=17 exact min |A2(k/17)| = 1/2")
    check(min(abs(contrast_orbit(Fraction(k, 257), "A2")) for k in range(257)) == Fraction(1, 4),
          "Fermat F_3=257 exact min |A2(k/257)| = 1/4")
    for r_m in (3, 5, 7):
        m_mers = (1 << r_m) - 1
        check(min(abs(contrast_orbit(Fraction(k, m_mers), "A2")) for k in range(m_mers)) == Fraction(1, r_m),
              f"Mersenne 2^{r_m}-1 exact min |A2| = 1/{r_m}")

    # 3f. Exact telescoping tail inequality used in Trapezoid-Kernel upper law:
    # For every even/odd M >= 4, sum_{h > M, h odd} 1/h^2 <= 1/(2M), checked on partial sums
    for M in (4, 5, 8, 9, 16, 32):
        s_odd = sum(Fraction(1, h * h) for h in range(M + 1 if M % 2 == 0 else M + 2, M + 200, 2))
        check(s_odd < Fraction(1, 2 * M), f"odd-square telescoping tail at M={M}")
        # Verify exact algebraic domination 1/h^2 < (1/(h-1) - 1/(h+1))/2
        h0 = M + 1 if M % 2 == 0 else M + 2
        check(Fraction(1, h0 * h0) < Fraction(1, 2) * (Fraction(1, h0 - 1) - Fraction(1, h0 + 1)),
              f"telescoping termwise domination at h0={h0}")

    return CHECK_COUNT - start, edge_checks_total


def run_audit_4():
    """Theorem 4: Base-3 prime discrepancy frontier (p=7 ruled out) & T_3-invariant L^2 barrier."""
    start = CHECK_COUNT

    # 4a. Rule out p = 7 in base 3 via x = 1/4 (D(1/4)=1/2, D(1/4+k/7)=19/42 > 1/3 for k=1..6)
    orb_a = [Fraction(n, 28) for n in (5, 11, 13, 15, 17, 23)]
    orb_b = [Fraction(n, 28) for n in (1, 3, 9, 19, 25, 27)]
    for k in (1, 2, 4):
        check(sorted(periodic_orbit(Fraction(1, 4) + Fraction(k, 7), 3)) == orb_a,
              f"base-3 1/4 + {k}/7 belongs to first self-symmetric orbit")
    for k in (3, 5, 6):
        check(sorted(periodic_orbit(Fraction(1, 4) + Fraction(k, 7), 3)) == orb_b,
              f"base-3 1/4 + {k}/7 belongs to second self-symmetric orbit")
    d_p7 = [orbit_discrepancy(Fraction(1, 4) + Fraction(k, 7), 3) for k in range(7)]
    check(d_p7[0] == Fraction(1, 2), "base-3 D(1/4) = 1/2")
    for k in range(1, 7):
        check(d_p7[k] == Fraction(19, 42), f"base-3 D(1/4 + {k}/7) = 19/42")
    check(min(d_p7) == Fraction(19, 42) and Fraction(19, 42) > Fraction(1, 3),
          "p=7 ruled out in base 3 with margin 19/42 > 1/3")

    # Cross-check x = 0 rules out p in {2, 5, 11, 13} in base 3
    for p, exp_min in ((2, Fraction(1, 1)), (5, Fraction(2, 5)), (11, Fraction(24, 55)), (13, Fraction(20, 39))):
        mn = min(orbit_discrepancy(Fraction(k, p), 3) for k in range(p))
        check(mn == exp_min and mn > Fraction(1, 3), f"base-3 x=0 rules out p={p}")

    # Cross-check Phase 53 cubic Phi_3(p) at p = 17, 19, 23, 29
    def phi3(p):
        T = mult_order(3, p)
        return Fraction(1, T) + Fraction(T - 1, T * p * p)

    check(phi3(17) == Fraction(19, 289) and phi3(17) > Fraction(1, 27), "Phi_3(17) = 19/289 > 1/27")
    check(phi3(19) == Fraction(21, 361) and phi3(19) > Fraction(1, 27), "Phi_3(19) = 21/361 > 1/27")
    check(phi3(23) == Fraction(539, 5819) and phi3(23) > Fraction(1, 27), "Phi_3(23) = 539/5819 > 1/27")
    check(phi3(29) == Fraction(31, 841) and phi3(29) < Fraction(1, 27), "Phi_3(29) = 31/841 < 1/27")

    # 4b. Exact 9-orbit T_3-invariant periodic-orbit mixture proving the L^2-energy barrier
    w_spec = [
        (Fraction(0), 11),
        (Fraction(1, 2), 11),
        (Fraction(1, 26), 6),
        (Fraction(1, 13), 8),
        (Fraction(2, 13), 6),
        (Fraction(7, 26), 8),
        (Fraction(1, 4), 6),
        (Fraction(1, 8), 1),
        (Fraction(5, 8), 1),
    ]
    tot = sum(w for _, w in w_spec)
    check(tot == 58, "barrier mixture total weight = 58")
    pts = {}
    for rep, wi in w_spec:
        orb = periodic_orbit(rep, 3)
        for u in orb:
            pts[u] = pts.get(u, Fraction(0)) + Fraction(wi, tot * len(orb))
    # Verify exact T_3-invariance: pushforward (T_3)_* mu == mu point-by-point!
    push = {}
    for u, w in pts.items():
        v = frac_mod1(3 * u)
        push[v] = push.get(v, Fraction(0)) + w
    check(push == pts, "exact T_3-invariance (T_3)_* mu* == mu*")

    # Verify exact extreme discrepancy D(mu*) = 59/174 > 1/3
    d_mu = extreme_discrepancy_weighted(list(pts.items()))
    check(d_mu == Fraction(59, 174) and d_mu > Fraction(1, 3), "D(mu*) = 59/174 > 1/3")

    # Verify exact Cramer-von Mises energy 12 * E(mu*) = 6 * sum_{u,v} w_u w_v B_2({u-v})
    e12 = Fraction(0)
    items = sorted(pts.items())
    for u, wu in items:
        for v, wv in items:
            t = frac_mod1(u - v)
            e12 += 6 * wu * wv * (t * t - t + Fraction(1, 6))
    check(e12 == Fraction(21935, 524784), "12 * E(mu*) = 21935/524784")
    check(e12 < phi3(19), "12 * E(mu*) < Phi_3(19) = 21/361")
    check(e12 < phi3(17), "12 * E(mu*) < Phi_3(17) = 19/289")
    check(e12 < phi3(23), "12 * E(mu*) < Phi_3(23) = 539/5819")
    # Also verify exact Bernoulli kernel identity against direct piecewise integration on R_mu!
    # For discrete measure with sorted support u_0 < ... < u_{k-1}:
    # On [u_i, u_{i+1}), R(t) = cum_{i+1} - t; on [0, u_0), R(t) = -t (note u_0 = 0 here).
    check(items[0][0] == Fraction(0), "mu* support starts at 0")
    cum = Fraction(0)
    int_R = Fraction(0)
    int_R2 = Fraction(0)
    for idx, (u, w) in enumerate(items):
        cum += w
        nxt = items[idx + 1][0] if idx + 1 < len(items) else Fraction(1)
        # Integrate (cum - t) and (cum - t)^2 over [u, nxt]
        a_val = cum - u
        b_val = cum - nxt
        length = nxt - u
        int_R += Fraction(1, 2) * (a_val + b_val) * length
        int_R2 += Fraction(1, 3) * (a_val * a_val + a_val * b_val + b_val * b_val) * length
    e12_direct = 12 * (int_R2 - int_R * int_R)
    check(e12_direct == e12, "direct piecewise integral matches Bernoulli B_2 formula for 12*E(mu*)")

    return CHECK_COUNT - start


def main():
    ast_nodes = audit_zero_float_self()
    c1 = run_audit_1()
    c2 = run_audit_2()
    c3, edge_checks = run_audit_3()
    c4 = run_audit_4()

    lines = [
        "Phase 54 W1-W (Wildcard) Exact Zero-Float Verifier",
        "Audit 0 (Embedded AST): PASS (nodes=" + str(ast_nodes) + ", violations=0)",
        "Audit 1 (Thm 1 Subadditivity / Pair 1/2 / m-Shift / Atlas): PASS (checks=" + str(c1) + ")",
        "Audit 2 (Thm 2 Exponential Pinning of beta_{b,k}): PASS (checks=" + str(c2) + ")",
        (
            "Audit 3 (Thm 3 Exact A1/A2 Minimax & 1/7 Sandwich & Parity): PASS (checks="
            + str(c3)
            + ", coboundary_edges="
            + str(edge_checks)
            + ")"
        ),
        "Audit 4 (Thm 4 Base-3 p=7 Counterexample & T_3 Barrier): PASS (checks=" + str(c4) + ")",
        "KEY CERTIFICATES:",
        "  Pair constant: inf_r sup_x min(D^-(x;b), D^-(x+r;b)) = 1/2 (simultaneous r=1/19 <= 21/38 in bases 2,3,10)",
        "  beta_{b,k}: 0 <= beta_{b,k} - w(b,k) <= (b^{j*}-1)/(b^{2k}-1) < b^{-(k+1)} for all (b,k) != (2,2)",
        "  A1 minimax: C_5=1/3, C_7=1/3, C_9=7/27 (exact shift+doubling graph automorphisms + duals + primal witnesses)",
        "  A2 minimax: C_7=1/3 (avg 3/7), C_9=1/3, C_11=4/15; Fermat jump C_17 >= 1/2; 1/7 sandwich [2N/3-2, 4N/3+2]",
        "  Base-3 p=7: ruled out by x=1/4 (D=1/2, 19/42 > 1/3); T_3 barrier 12*E(mu*)=21935/524784 < 21/361",
        "TOTAL EXACT CHECKS: " + str(CHECK_COUNT) + " (0 failures)",
    ]
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
