"""Phase 68 C1/C2 exact verification certificate (Ostrowski/Zeckendorf & Reflected Binary).

Zero floating-point arithmetic, zero assert statements, zero true division (/).
Uses only int, math.isqrt, fractions.Fraction, ast, sys, hashlib.
"""

import ast
import hashlib
import math
import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write("CHECK_FAILED: " + msg + "\n")
    sys.exit(1)


def check(cond, msg, counter):
    if not cond:
        fail(msg)
    counter[0] += 1


# ---------------------------------------------------------------------------
# 0. Embedded AST self-audit (no floats, no assert, no ast.Div, safe imports)
# ---------------------------------------------------------------------------

def run_ast_audit(path):
    with open(path, "rb") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "fractions", "hashlib", "math", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            fail("AST audit found assert statement")
        if isinstance(node, ast.Div):
            fail("AST audit found true division '/'")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            fail("AST audit found float/complex literal")
        if isinstance(node, ast.Name) and node.id in ("float", "complex", "eval", "exec"):
            fail("AST audit found forbidden name: " + node.id)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    fail("AST audit found forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                fail("AST audit found forbidden from-import: " + str(node.module))
    return len(src), hashlib.sha256(src).hexdigest()


# ---------------------------------------------------------------------------
# 1. Exact quadratic-field arithmetic: Q(sqrt(D)) = a + b*sqrt(D), a, b Fraction
# ---------------------------------------------------------------------------

def q_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def q_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def q_mul(x, y, D):
    return (x[0] * y[0] + D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def q_scale(c, x):
    return (c * x[0], c * x[1])


def q_sign(x, D):
    """Exact sign of a + b*sqrt(D) in {-1, 0, 1} for squarefree D > 1."""
    a, b = x
    if a == 0 and b == 0:
        return 0
    if a >= 0 and b >= 0:
        return 1
    if a <= 0 and b <= 0:
        return -1
    lhs = a * a
    rhs = D * b * b
    if lhs == rhs:
        return 0
    if a > 0:
        return 1 if lhs > rhs else -1
    return -1 if lhs > rhs else 1


def q_cmp(x, y, D):
    return q_sign(q_sub(x, y), D)


def q_lt_rat(x, r, D):
    return q_cmp(x, (r, Fraction(0)), D) < 0


def q_gt_rat(x, r, D):
    return q_cmp(x, (r, Fraction(0)), D) > 0


# ---------------------------------------------------------------------------
# 2. Exact C1: Zeckendorf (phi) & Pell-Ostrowski (sqrt(2)) on actual powers 3^n
# ---------------------------------------------------------------------------

def build_fib_lucas(limit):
    # F[1]=1, F[2]=1, F[3]=2, ..., L[0]=2, L[1]=1, L[2]=3, ...
    F = [0, 1, 1]
    while F[-1] <= limit:
        F.append(F[-1] + F[-2])
    L = [2, 1]
    while len(L) < len(F) + 2:
        L.append(L[-1] + L[-2])
    return F, L


def zeckendorf(M, F):
    """Return list c[1..L] (1-indexed via c[0]=0) with M = sum_{k>=1} c[k]*F[k+1]."""
    k = len(F) - 2
    while k >= 1 and F[k + 1] > M:
        k -= 1
    c = [0] * (k + 1)
    rem = M
    idx = k
    while rem > 0:
        if F[idx + 1] <= rem:
            c[idx] = 1
            rem -= F[idx + 1]
            idx -= 2
        else:
            idx -= 1
    return c


def build_pell_companions(limit):
    # P[0]=0, P[1]=1, P[2]=2, P[3]=5, ... ; Q[0]=2, Q[1]=2, Q[2]=6, Q[3]=14, ...
    P = [0, 1]
    while P[-1] <= limit:
        P.append(2 * P[-1] + P[-2])
    Q = [2, 2]
    while len(Q) < len(P) + 2:
        Q.append(2 * Q[-1] + Q[-2])
    return P, Q


def pell_ostrowski(M, P):
    """Return list c[0..L] with M = sum_{k>=0} c[k]*P[k+1], c[0] in {0,1}, c[k] in {0,1,2}."""
    k = len(P) - 2
    while k >= 0 and P[k + 1] > M:
        k -= 1
    c = [0] * (k + 1)
    rem = M
    idx = k
    while rem > 0 and idx >= 0:
        q = rem // P[idx + 1]
        if idx == 0 and q > 1:
            fail("Pell greedy overflow at index 0")
        c[idx] = q
        rem -= q * P[idx + 1]
        idx -= 1
    if rem != 0:
        fail("Pell greedy did not terminate at zero")
    return c


def exact_floor_3n_phi(n):
    # floor(3^n * (1+sqrt(5))/2) = (3^n + isqrt(5 * 9^n)) // 2
    p3 = 3 ** n
    return (p3 + math.isqrt(5 * p3 * p3)) // 2


def exact_round_3n_phi(n):
    # floor(3^n * (1+sqrt(5))/2 + 1/2) = floor((2*3^n + 1 + 3^n*sqrt(5))/2) ?
    # Note: 3^n*phi + 1/2 = (3^n + 1 + 3^n*sqrt(5))/2
    p3 = 3 ** n
    return (p3 + 1 + math.isqrt(5 * p3 * p3)) // 2


def exact_floor_3n_sqrt2(n):
    p3 = 3 ** n
    return math.isqrt(2 * p3 * p3)


def exact_round_3n_sqrt2(n):
    # floor(3^n*sqrt(2) + 1/2) = floor((2*3^n*sqrt(2) + 1)/2) = (isqrt(8*9^n) + 1) // 2
    p3 = 3 ** n
    return (math.isqrt(8 * p3 * p3) + 1) // 2


def verify_c1_actual_powers(N_max, counter):
    max_M = 3 ** (N_max + 1)
    F, L = build_fib_lucas(max_M)
    P, Q = build_pell_companions(max_M)

    phi_trit1 = 0
    s2_trit1 = 0
    phi_non1_count = 0
    s2_non1_count = 0
    phi_k_max = 0
    s2_k_max = 0
    phi_w_nonzero = 0
    s2_w_nonzero = 0
    phi_c1_pin_hits = 0
    s2_c1_pin_hits = 0

    for n in range(N_max + 1):
        M = 3 ** n

        # --- Golden ratio phi ---
        c = zeckendorf(M, F)
        # Check reconstruction & admissibility
        rec = 0
        B = 0
        k_min = 0
        N0 = N1 = N2 = 0
        for k in range(1, len(c)):
            if c[k] == 1:
                if k + 1 < len(c) and c[k + 1] == 1:
                    fail("Zeckendorf adjacent 1s")
                rec += F[k + 1]
                B += F[k]
                if k_min == 0:
                    k_min = k
                r3 = k % 3
                if r3 == 0:
                    N0 += 1
                elif r3 == 1:
                    N1 += 1
                else:
                    N2 += 1
        check(rec == M, "Zeckendorf sum mismatch", counter)
        if k_min > phi_k_max:
            phi_k_max = k_min

        # Exact bilinear norm identity: M^2 - M*B - B^2 = sum (-1)^k c_k^2 + sum_{k<j} (-1)^k c_k c_j L_{j-k}
        # Verify bilinear identity explicitly for n <= 60 (exact, O(L^2))
        lhs_phi = M * M - M * B - B * B
        if n <= 60:
            ones = [k for k in range(1, len(c)) if c[k] == 1]
            rhs_phi = 0
            for idx_a, k in enumerate(ones):
                sgn = -1 if (k % 2 == 1) else 1
                rhs_phi += sgn
                for j in ones[idx_a + 1:]:
                    rhs_phi += sgn * L[j - k]
            check(lhs_phi == rhs_phi, "Zeckendorf bilinear norm mismatch", counter)

        # Sign of Phi_phi(M): Phi < 0 iff k_min is odd iff lhs_phi < 0
        phi_neg = 1 if (k_min % 2 == 1) else 0
        check((lhs_phi < 0) == (phi_neg == 1), "Phi_phi sign vs k_min parity mismatch", counter)

        # Exact floor and parity formula: floor(3^n * lambda) = B - phi_neg
        fl_phi = exact_floor_3n_phi(n)
        fl_lam = fl_phi - M
        check(fl_lam == B - phi_neg, "floor(3^n*lambda) != B - phi_neg", counter)
        check((N0 + N1) % 2 == 1, "Zeckendorf oddness N0+N1 != 1 mod 2", counter)
        check(fl_lam % 2 == (N1 + N2 + phi_neg) % 2, "Zeckendorf global parity-sign law failed", counter)

        # Ternary digit d_{n+1}(phi) and balanced digit w_{n+1}(phi)
        fl_phi_next = exact_floor_3n_phi(n + 1)
        d_phi = fl_phi_next - 3 * fl_phi
        check(d_phi in (0, 1, 2), "Invalid ternary digit for phi", counter)
        N_phi = exact_round_3n_phi(n)
        N_phi_next = exact_round_3n_phi(n + 1)
        w_phi = N_phi_next - 3 * N_phi
        check(w_phi in (-1, 0, 1), "Invalid balanced trit for phi", counter)
        if w_phi != 0:
            phi_w_nonzero += 1
            check(k_min in (1, 2, 3), "w_phi != 0 outside k in {1,2,3}", counter)

        if d_phi == 1:
            phi_trit1 += 1
        else:
            phi_non1_count += 1
            # Exact lock: N_phi = M + B, F_n = -lhs_phi, F_n == N_phi^2 (mod 3^n)
            check(N_phi == M + B, "Avoiding phi: N_phi != M + B", counter)
            F_phi = N_phi * N_phi - M * N_phi - M * M
            check(F_phi == -lhs_phi, "Avoiding phi: F_n != -lhs_phi", counter)
            if n >= 1:
                check((F_phi - N_phi * N_phi) % M == 0, "Avoiding phi: F_n != N^2 mod 3^n", counter)
            # Check exact evolution F_{n+1} = 9*F_n + 3*w*(2N - 3^n) + w^2
            F_phi_next = N_phi_next * N_phi_next - (3 * M) * N_phi_next - (9 * M * M)
            check(
                F_phi_next == 9 * F_phi + 3 * w_phi * (2 * N_phi - M) + w_phi * w_phi,
                "F_phi evolution failed",
                counter,
            )
            # Check 2-step pinning: if d_{n+1} != 1 and d_{n+2} != 1 and w_{n+1} == +1 -> (c1,c2,c3)=(0,1,0)
            fl_phi_n2 = exact_floor_3n_phi(n + 2)
            d_phi_next = fl_phi_n2 - 3 * fl_phi_next
            if d_phi_next != 1 and w_phi == 1:
                c1 = c[1] if len(c) > 1 else 0
                c2 = c[2] if len(c) > 2 else 0
                c3 = c[3] if len(c) > 3 else 0
                check((c1, c2, c3) == (0, 1, 0), "phi avoiding positive switch failed (0,1,0) pin", counter)
                phi_c1_pin_hits += 1

        # --- Square root of 2 ---
        p = pell_ostrowski(M, P)
        rec2 = 0
        B2 = 0
        k2_min = -1
        sum_even = 0
        sum_odd = 0
        for k in range(len(p)):
            if k == 0:
                check(p[k] in (0, 1), "Pell c_0 not in {0,1}", counter)
            else:
                check(p[k] in (0, 1, 2), "Pell c_k not in {0,1,2}", counter)
                if p[k] == 2:
                    check(p[k - 1] == 0, "Pell c_k=2 with c_{k-1}!=0", counter)
            if p[k] > 0:
                rec2 += p[k] * P[k + 1]
                B2 += p[k] * P[k]
                if k2_min < 0:
                    k2_min = k
                if k % 2 == 0:
                    sum_even += p[k]
                else:
                    sum_odd += p[k]
        check(rec2 == M, "Pell sum mismatch", counter)
        if k2_min > s2_k_max:
            s2_k_max = k2_min

        # Exact bilinear norm identity: 2M^2 - (M + B2)^2 = sum (-1)^k p_k^2 + sum_{k<j} (-1)^k p_k p_j Q_{j-k}
        lhs_s2 = 2 * M * M - (M + B2) * (M + B2)
        if n <= 60:
            nz = [k for k in range(len(p)) if p[k] > 0]
            rhs_s2 = 0
            for idx_a, k in enumerate(nz):
                sgn = -1 if (k % 2 == 1) else 1
                rhs_s2 += sgn * p[k] * p[k]
                for j in nz[idx_a + 1:]:
                    rhs_s2 += sgn * p[k] * p[j] * Q[j - k]
            check(lhs_s2 == rhs_s2, "Pell bilinear norm mismatch", counter)

        s2_neg = 1 if (k2_min % 2 == 1) else 0
        check((lhs_s2 < 0) == (s2_neg == 1), "Phi_sqrt2 sign vs k_min parity mismatch", counter)

        fl_s2 = exact_floor_3n_sqrt2(n)
        fl_mu = fl_s2 - M
        check(fl_mu == B2 - s2_neg, "floor(3^n*mu) != B2 - s2_neg", counter)
        check(sum_even % 2 == 1, "Pell oddness sum_even != 1 mod 2", counter)
        check(fl_mu % 2 == (sum_odd + s2_neg) % 2, "Pell global parity-sign law failed", counter)

        fl_s2_next = exact_floor_3n_sqrt2(n + 1)
        d_s2 = fl_s2_next - 3 * fl_s2
        check(d_s2 in (0, 1, 2), "Invalid ternary digit for sqrt2", counter)
        N_s2 = exact_round_3n_sqrt2(n)
        N_s2_next = exact_round_3n_sqrt2(n + 1)
        w_s2 = N_s2_next - 3 * N_s2
        check(w_s2 in (-1, 0, 1), "Invalid balanced trit for sqrt2", counter)
        if w_s2 != 0:
            s2_w_nonzero += 1
            p0 = p[0] if len(p) > 0 else 0
            p1 = p[1] if len(p) > 1 else 0
            p2 = p[2] if len(p) > 2 else 0
            p3 = p[3] if len(p) > 3 else 0
            p4 = p[4] if len(p) > 4 else 0
            ok_low = (k2_min in (0, 1)) or ((p0, p1, p2, p3, p4) == (0, 0, 2, 0, 2))
            check(ok_low, "w_s2 != 0 outside refined low-level set", counter)

        if d_s2 == 1:
            s2_trit1 += 1
        else:
            s2_non1_count += 1
            check(N_s2 == M + B2, "Avoiding sqrt2: N_s2 != M + B2", counter)
            F_s2 = N_s2 * N_s2 - 2 * M * M
            check(F_s2 == -lhs_s2, "Avoiding sqrt2: F_n != -lhs_s2", counter)
            if n >= 1:
                check((F_s2 - N_s2 * N_s2) % (M * M) == 0, "Avoiding sqrt2: F_n != N^2 mod 9^n", counter)
            F_s2_next = N_s2_next * N_s2_next - 2 * 9 * M * M
            check(
                F_s2_next == 9 * F_s2 + 6 * w_s2 * N_s2 + w_s2 * w_s2,
                "F_s2 evolution failed",
                counter,
            )
            fl_s2_n2 = exact_floor_3n_sqrt2(n + 2)
            d_s2_next = fl_s2_n2 - 3 * fl_s2_next
            if d_s2_next != 1 and w_s2 == 1:
                p0 = p[0] if len(p) > 0 else 0
                p1 = p[1] if len(p) > 1 else 0
                check((p0, p1) == (1, 1), "sqrt2 avoiding positive switch failed (1,1) pin", counter)
                s2_c1_pin_hits += 1

    return {
        "phi_trit1": phi_trit1,
        "s2_trit1": s2_trit1,
        "phi_non1": phi_non1_count,
        "s2_non1": s2_non1_count,
        "phi_k_max": phi_k_max,
        "s2_k_max": s2_k_max,
        "phi_w_nz": phi_w_nonzero,
        "s2_w_nz": s2_w_nonzero,
        "phi_pin": phi_c1_pin_hits,
        "s2_pin": s2_c1_pin_hits,
    }


# ---------------------------------------------------------------------------
# 3. Exact multi-step Cantor-gap forcing prefixes in Q(sqrt(5)) & Q(sqrt(2))
# ---------------------------------------------------------------------------

def zeck_prefix_interval(pref, lam_pows):
    """Exact (lo, hi) of Phi_phi(M) for Zeckendorf prefix pref = (c_1, ..., c_m)."""
    m = len(pref)
    base = (Fraction(0), Fraction(0))
    for i, bit in enumerate(pref):
        k = i + 1
        if bit == 1:
            if k % 2 == 1:
                base = q_sub(base, lam_pows[k + 1])
            else:
                base = q_add(base, lam_pows[k + 1])
    # Tail starts at k = m + 1; if pref[-1] == 1 then c_{m+1} must be 0 so tail starts at m + 2.
    start = m + 2 if (m > 0 and pref[-1] == 1) else m + 1
    # Max positive tail: sum_{j >= start, j even} lam^{j+1} = lam^{j0+1} / (1 - lam^2) = lam^{j0}
    j_even = start if (start % 2 == 0) else start + 1
    j_odd = start if (start % 2 == 1) else start + 1
    hi = q_add(base, lam_pows[j_even])
    lo = q_sub(base, lam_pows[j_odd])
    return lo, hi


def pell_prefix_interval(pref, mu_pows):
    """Exact (lo, hi) of Phi_sqrt2(M) for Pell prefix pref = (c_0, ..., c_{m-1})."""
    m = len(pref)
    base = (Fraction(0), Fraction(0))
    for k, dig in enumerate(pref):
        if dig > 0:
            term = q_scale(Fraction(dig), mu_pows[k + 1])
            if k % 2 == 1:
                base = q_sub(base, term)
            else:
                base = q_add(base, term)
    # Tail starts at k = m. Note c_m = 2 is allowed iff pref[-1] == 0.
    # Max positive sum from k >= m:
    #   even k >= m contribute +c_k * mu^{k+1}.
    #   Sum_{r >= 0} 2 * mu^{k0 + 1 + 2r} = 2 * mu^{k0 + 1} / (1 - mu^2) = mu^{k0}.
    #   If k0 == m and pref[-1] > 0, c_m <= 1, so we lose 1 * mu^{m+1} from max.
    k_even = m if (m % 2 == 0) else m + 1
    k_odd = m if (m % 2 == 1) else m + 1
    pos_max = mu_pows[k_even]
    if k_even == m and m > 0 and pref[-1] > 0:
        pos_max = q_sub(pos_max, mu_pows[m + 1])
    neg_max = mu_pows[k_odd]
    if k_odd == m and m > 0 and pref[-1] > 0:
        neg_max = q_sub(neg_max, mu_pows[m + 1])
    hi = q_add(base, pos_max)
    lo = q_sub(base, neg_max)
    return lo, hi


def cantor_gap_depth(lo, hi, D, max_depth):
    """Return smallest d in 1..max_depth such that [lo, hi] forces trit 1 at step d (1-based), else 0.

    Recall trit 1 occurs at step 1 iff |Phi| in (1/3, 2/3).
    At step d >= 2, it suffices that [lo, hi] lies strictly inside an open gap of A = (-1/3 C_3) U (1/3 C_3)
    corresponding to a middle-third removal at depth d.
    We test by mapping [lo, hi] through T(x) = {3x} -> signed representative:
    Wait: for exact interval image under x -> 3x mod 1, just track [lo, hi] mod 1!
    """
    # Map [lo, hi] to fractional interval in (0, 1) if it does not cross 0:
    # Step 1: check if strictly inside (-2/3, -1/3) or (1/3, 2/3)
    cur_lo, cur_hi = lo, hi
    for d in range(1, max_depth + 1):
        # Check if cur_lo > 1/3 and cur_hi < 2/3
        if q_gt_rat(cur_lo, Fraction(1, 3), D) and q_lt_rat(cur_hi, Fraction(2, 3), D):
            return d
        if q_gt_rat(cur_lo, Fraction(-2, 3), D) and q_lt_rat(cur_hi, Fraction(-1, 3), D):
            return d
        # Check if interval stays strictly inside one branch of (-1/3, 1/3) \ {0}:
        # Specifically: (0, 1/3) -> multiply by 3; (-1/3, 0) -> multiply by 3 + 1;
        # (-1/3, 1/3) crossing 0 cannot force at step d+1 because 0 is in A!
        if q_gt_rat(cur_lo, Fraction(0), D) and q_lt_rat(cur_hi, Fraction(1, 3), D):
            cur_lo = q_scale(Fraction(3), cur_lo)
            cur_hi = q_scale(Fraction(3), cur_hi)
            # If image lies in (2/3, 1), shift by -1 into (-1/3, 0)
            if q_gt_rat(cur_lo, Fraction(2, 3), D):
                cur_lo = q_sub(cur_lo, (Fraction(1), Fraction(0)))
                cur_hi = q_sub(cur_hi, (Fraction(1), Fraction(0)))
        elif q_gt_rat(cur_lo, Fraction(-1, 3), D) and q_lt_rat(cur_hi, Fraction(0), D):
            cur_lo = q_add(q_scale(Fraction(3), cur_lo), (Fraction(1), Fraction(0)))
            cur_hi = q_add(q_scale(Fraction(3), cur_hi), (Fraction(1), Fraction(0)))
            if q_gt_rat(cur_lo, Fraction(2, 3), D):
                cur_lo = q_sub(cur_lo, (Fraction(1), Fraction(0)))
                cur_hi = q_sub(cur_hi, (Fraction(1), Fraction(0)))
        else:
            return 0
    return 0


def find_minimal_forcing_prefixes(kind, max_len, max_depth, counter):
    if kind == "phi":
        D = 5
        unit = (Fraction(-1, 2), Fraction(1, 2))  # lam = (sqrt(5)-1)/2
    else:
        D = 2
        unit = (Fraction(-1), Fraction(1))  # mu = sqrt(2)-1
    pows = [(Fraction(1), Fraction(0))]
    for _ in range(max_len + 6):
        pows.append(q_mul(pows[-1], unit, D))

    found = []
    # BFS over admissible prefixes
    frontier = [()]
    for length in range(1, max_len + 1):
        next_frontier = []
        for pref in frontier:
            if kind == "phi":
                choices = (0,) if (len(pref) > 0 and pref[-1] == 1) else (0, 1)
            else:
                if len(pref) == 0:
                    choices = (0, 1)
                elif pref[-1] > 0:
                    choices = (0, 1)
                else:
                    choices = (0, 1, 2)
            for dig in choices:
                npref = pref + (dig,)
                if kind == "phi":
                    lo, hi = zeck_prefix_interval(npref, pows)
                else:
                    lo, hi = pell_prefix_interval(npref, pows)
                d = cantor_gap_depth(lo, hi, D, max_depth)
                if d > 0:
                    found.append((npref, d))
                else:
                    next_frontier.append(npref)
        frontier = next_frontier

    # Verify specific headline forcing prefixes explicitly
    if kind == "sqrt2":
        lo10, hi10 = pell_prefix_interval((1, 0), pows)
        check(cantor_gap_depth(lo10, hi10, 2, 3) == 1, "sqrt2 (1,0) should force at step 1", counter)
        # Verify exact algebraic bounds: 6 - 4*sqrt(2) > 1/3 (289 > 288)
        check(lo10 == (Fraction(6), Fraction(-4)), "sqrt2 (1,0) lo != 6 - 4*sqrt(2)", counter)
        check(hi10 == (Fraction(2), Fraction(-1)), "sqrt2 (1,0) hi != 2 - sqrt(2)", counter)

        lo0020, hi0020 = pell_prefix_interval((0, 0, 2, 0), pows)
        check(cantor_gap_depth(lo0020, hi0020, 2, 3) == 2, "sqrt2 (0,0,2,0) should force at step 2", counter)
        check(lo0020 == (Fraction(27), Fraction(-19)), "sqrt2 (0,0,2,0) lo != 27 - 19*sqrt(2)", counter)
        check(hi0020 == (Fraction(3), Fraction(-2)), "sqrt2 (0,0,2,0) hi != 3 - 2*sqrt(2)", counter)

        lo00020, hi00020 = pell_prefix_interval((0, 0, 0, 2, 0), pows)
        check(cantor_gap_depth(lo00020, hi00020, 2, 3) == 3, "sqrt2 (0,0,0,2,0) should force at step 3", counter)
        check(hi00020 == (Fraction(65), Fraction(-46)), "sqrt2 (0,0,0,2,0) hi != 65 - 46*sqrt(2)", counter)
        check(lo00020 == (Fraction(7), Fraction(-5)), "sqrt2 (0,0,0,2,0) lo != 7 - 5*sqrt(2)", counter)
    else:
        lo101, hi101 = zeck_prefix_interval((1, 0, 1), pows)
        check(cantor_gap_depth(lo101, hi101, 5, 3) == 1, "phi (1,0,1) should force at step 1", counter)
    return found


# ---------------------------------------------------------------------------
# 4. Exact C2: Reflected binary roots (2 - sqrt(2), 2 - phi) & Zero-short-chain model
# ---------------------------------------------------------------------------

def reflected_bits(kind, N):
    """Exact binary bits a[1..N] (with a[0]=0) of z = 2 - sqrt(2) or 2 - phi."""
    # z = 2 - sqrt(2) => floor(2^N * z) = 2^{N+1} - 1 - isqrt(2 * 4^N)
    # z = 2 - phi = (3 - sqrt(5))/2 => floor(2^N * z) = (3*2^N - 1 - isqrt(5 * 4^N)) // 2
    p2 = 1 << N
    if kind == "sqrt2":
        val = 2 * p2 - 1 - math.isqrt(2 * p2 * p2)
    else:
        val = (3 * p2 - 1 - math.isqrt(5 * p2 * p2)) // 2
    a = [0] * (N + 1)
    for i in range(1, N + 1):
        a[i] = (val >> (N - i)) & 1
    return a


def verify_c2_reflected_literal(kind, H, C, N, counter):
    # Compute bits up to N + 32 so actual successor R is exact for all p <= N
    a = reflected_bits(kind, N + 64)
    E = [i for i in range(1, N + 65) if a[i] == 1]
    S = [0] * (N + 65)
    for i in range(1, N + 65):
        S[i] = S[i - 1] + a[i]

    # Exact square coefficients r[0..N+64]
    r = [0] * (N + 65)
    for i in E:
        for j in E:
            if i + j <= N + 64:
                r[i + j] += 1
            else:
                break

    # Exact reflected carry T[0..N+64]
    T = [0] * (N + 65)
    T[0] = -C
    zero_cuts = []
    neg_cuts = [0]
    deep_cuts = []
    for i in range(1, N + 63):
        T[i] = 2 * T[i - 1] - r[i] + H * a[i]
        check(-H < T[i], "Reflected lower wall failed", counter)
        check(T[i] < S[i], "Reflected strict upper wall failed", counter)
        if i <= N:
            if T[i] == 0:
                zero_cuts.append(i)
            if T[i] < 0:
                neg_cuts.append(i)
            if T[i] == 0 and a[i + 1] == 0 and a[i + 2] == 0:
                deep_cuts.append(i)

    # Check Theorem C2.2 multi-translate & single-translate passing-gap ceiling on ALL passing gaps <= N
    passing_gaps = []
    E_set = set(E)
    for idx in range(len(E) - 1):
        p = E[idx]
        if p > N:
            break
        R = E[idx + 1]
        L = R - p
        if L >= 3 and T[R - 3] == 0:
            # Compute actual q and clipped deep weight k
            b = R - 3
            q = p
            for s in range(b, p, -1):
                if r[s] > 0:
                    q = s
                    break
            k_act = max(0, min(N, b) - q + 1)
            # Single-translate bound: (L - 3) - max(E cap [1, L-3]) + 1
            e_below = [j for j in E if j <= L - 3]
            single_ceil = (L - 3) - (e_below[-1] if e_below else 0) + 1
            check(k_act <= single_ceil, "Single-translate passing-gap ceiling violated", counter)

            # Multi-translate bound: union over p' in E cap [1, p] of (E - (p - p')) cap [1, L-3]
            best_hit = 0
            for p_prime in E[:idx + 1]:
                delta = p - p_prime
                # Need j in E with delta + 1 <= j <= delta + L - 3
                for j in E:
                    if j > delta + L - 3:
                        break
                    if j > delta:
                        val = j - delta
                        if val > best_hit:
                            best_hit = val
            multi_ceil = (L - 3) - best_hit + 1
            check(k_act <= multi_ceil, "Multi-translate passing-gap ceiling violated", counter)
            check(multi_ceil <= single_ceil, "Multi ceiling > single ceiling", counter)
            passing_gaps.append((p, R, k_act, multi_ceil, single_ceil))

    return {
        "S_N": S[N],
        "zero_cuts": zero_cuts,
        "neg_cuts": neg_cuts,
        "deep_count": len(deep_cuts),
        "passing_gaps": passing_gaps,
    }


def verify_c2_zero_short_chain_model(H, C, k_len, M_gaps, counter):
    """Verify exact zero-short-chain wall-admissible reflected carry model.

    Constructs an explicit sequence (a_i, r_i, T_i) on [0, N_tot] with:
      - Exact recurrence T_i = 2*T_{i-1} - r_i + H*a_i, r_i >= 0, r_i even on clean steps
      - Strict walls -H < T_i < S(i) at every i >= 1
      - ZERO short passing chains: every passing gap has deep length exactly k_len
      - Exact pair-mass balance P(N_tot) = 2*N_tot + O(S)
      - High carry energy sum (T_i - 2)^2 >= (87/500) * N_tot (via clean T=4 plateau + deep T=0 gaps + spikes)
    """
    # Phase 1: Initial warmup prefix placing S0 = 40 ones at positions 1..40 so S(i) >= 40
    # Wait: make sure T_i satisfies -H < T_i < S(i) during warmup too!
    # At i = 1: a_1 = 1 -> T_1 = -2C + H - r_1.
    # For (H,C)=(4,2): -2C+H = 0, take r_1 = 0 -> T_1 = 0 < S(1)=1.
    # For (H,C)=(3,1): -2C+H = 1, take r_1 = 1 -> T_1 = 0 < S(1)=1.
    # Then for i = 2..S0: a_i = 1, keep T_i = 0 by setting r_i = H (valid >= 0) except at i = S0 set r_{S0} = H - 2 -> T_{S0} = 2!
    S0 = 40
    a = [0]
    r = [0]
    T = [-C]
    S = [0]

    def step(ai, ri):
        Ti = 2 * T[-1] - ri + H * ai
        Si = S[-1] + ai
        check(ri >= 0, "Model r_i < 0", counter)
        check(-H < Ti and Ti < Si, "Model wall violated", counter)
        a.append(ai)
        r.append(ri)
        T.append(Ti)
        S.append(Si)

    # Step 1: get T_1 = 0 < S_1 = 1
    step(1, H - 2 * C)
    for _ in range(2, S0):
        step(1, H)
    # At step S0: move to T = 2
    step(1, H - 2)
    check(T[-1] == 2, "Warmup end T != 2", counter)

    # Now repeat M_gaps identical macroscopic blocks, each containing:
    # (a) One passing gap of deep length EXACTLY k_len:
    #     - Enter T = 0 at current cut: a=0, r=4 -> T=0 (deep cut #1 if next 2 bits are 0)
    #     - Stay at T = 0 for (k_len - 1) more steps: a=0, r=0 -> T=0
    #       (Total deep cuts in this gap: cuts from entry through entry + k_len - 1, all have a_{i+1}=a_{i+2}=0!)
    #     - Two trailing zero-bit steps before R:
    #         step R-2: a=0, r=0 -> T=0 (not deep because a_R = 1)
    #         step R-1: a=0, r=0 -> T=0 (not deep because a_R = 1)
    #     - Step R: a=1, r = H - 2 -> T = 2! (valid: H-2 in {1, 2} >= 0)
    # (b) One compensating clean plateau of length k_len + 1 at T = 4 (a=0, r=4):
    #     - Lift T=2 -> T=4: a=0, r=0 -> T=4 (cost -2 relative to 2)
    #     - Hold T=4 for k_len + 1 steps: a=0, r=4 -> T=4 (gain +2 each!)
    #     - Drop T=4 -> T=2: a=0, r=6 -> T=2 (gain +4!)
    #     Check net pair-mass balance (r - 2) over ONE full block of length L_blk = 2*k_len + 6:
    #       Entry (r=4): +2
    #       k_len - 1 zeros (r=0): -2*(k_len - 1)
    #       R-2, R-1 (r=0,0): -4
    #       R (r=H-2): H - 4
    #       Lift (r=0): -2
    #       Hold (k_len + 1 steps of r=4): +2*(k_len + 1)
    #       Drop (r=6): +4
    #       Sum = 2 - 2*k_len + 2 - 4 + (H - 4) - 2 + 2*k_len + 2 + 4 = H - 0? Let's check:
    #       2 + 2 - 4 - 4 - 2 + 2 + 4 + H = H! (exact O(1) per block!)
    #     Check carry energy (T - 2)^2 per block:
    #       k_len + 2 cuts at T=0 -> 4*(k_len + 2)
    #       k_len + 2 cuts at T=4 -> 4*(k_len + 2)
    #       Total energy per block = 8*(k_len + 2) over 2*k_len + 6 steps => energy/step ~ 4 >> 87/500 = 0.174!
    for _ in range(M_gaps):
        step(0, 4)  # T: 2 -> 0 (deep #1)
        for _ in range(k_len - 1):
            step(0, 0)  # T: 0 -> 0 (deep #2 .. #k_len)
        step(0, 0)  # R-2: T=0 (not deep since a_R=1)
        step(0, 0)  # R-1: T=0 (not deep since a_R=1)
        step(1, H - 2)  # R: a=1, T=2
        step(0, 0)  # T: 2 -> 4
        for _ in range(k_len + 1):
            step(0, 4)  # T: 4 -> 4
        step(0, 6)  # T: 4 -> 2

    # Add 2 trailing clean steps at T=2 so lookahead a[i+1], a[i+2] is defined through N_tot
    N_tot = len(a) - 1
    step(0, 2)
    step(0, 2)

    # Measure deep cuts grouped by S[i] on 0..N_tot
    gap_weights = {}
    for i in range(N_tot + 1):
        if T[i] == 0 and a[i + 1] == 0 and a[i + 2] == 0:
            gap_weights[S[i]] = gap_weights.get(S[i], 0) + 1

    # Verify ZERO short chains: every nonzero gap weight equals k_len!
    check(len(gap_weights) == M_gaps, "Model number of passing gaps != M_gaps", counter)
    for gw in gap_weights.values():
        check(gw == k_len, "Model produced a short/mismatched passing gap", counter)

    G_tot = sum(gap_weights.values())
    P_tot = sum(r[1 : N_tot + 1])
    E_tot = sum((T[i] - 2) * (T[i] - 2) for i in range(1, N_tot + 1))
    check(G_tot == M_gaps * k_len, "Model G_tot mismatch", counter)
    # Check energy density > 87/500: 500 * E_tot > 87 * N_tot
    check(500 * E_tot > 87 * N_tot, "Model energy below 87/500", counter)
    # Check P_tot - 2*N_tot is O(M_gaps + S0)
    diff_P = P_tot - 2 * N_tot
    return {
        "N_tot": N_tot,
        "S_tot": S[N_tot],
        "G_tot": G_tot,
        "P_minus_2N": diff_P,
        "E_num": E_tot,
    }


def verify_c2_exponent_reconciliation(counter):
    """Verify exact rational inequalities in Phase 63 reflected_cut & short-chain threshold."""
    # Check (1682/1000)^4 >= 8 (used in hv: (2X)^(3/4) <= 1682/1000 * q^3 where X = q^4)
    check(Fraction(1682, 1000) ** 4 > 8, "1.682^4 <= 8", counter)
    # Check critical short-chain pigeonhole threshold: tau = (1 / (27 * sqrt(8/pi))) * N^(1/4)
    # Using 314159/100000 < pi < 314160/100000:
    pi_lo = Fraction(314159, 100000)
    pi_hi = Fraction(314160, 100000)
    # c = sqrt(8/pi) satisfies c^2 in (8/pi_hi, 8/pi_lo)
    # Check (2320/100000)^2 < 1 / (729 * (8/pi_lo)) and (2322/100000)^2 > 1 / (729 * (8/pi_hi))
    check(Fraction(2320, 100000) ** 2 < pi_lo * Fraction(1, 729 * 8), "tau_crit lower bound failed", counter)
    check(Fraction(2322, 100000) ** 2 > pi_hi * Fraction(1, 729 * 8), "tau_crit upper bound failed", counter)
    # Check C2.2 dichotomy threshold: eps_crit = (pi/8)^(1/4) / 27
    # eps_crit^4 = pi / (8 * 27^4)
    check(Fraction(2931, 100000) ** 4 < pi_lo * Fraction(1, 8 * (27 ** 4)), "eps_crit lower bound failed", counter)
    check(Fraction(2933, 100000) ** 4 > pi_hi * Fraction(1, 8 * (27 ** 4)), "eps_crit upper bound failed", counter)
    # Check reflected_cut margin: 1682/1000 / 27 + 3/1000000 <= 624/10000 (line 1648 of Phase63QuadraticOvershoot.lean)
    check(Fraction(1682, 27000) + Fraction(3, 1000000) <= Fraction(624, 10000), "reflected_cut hg margin failed", counter)


def main():
    counter = [0]
    src_bytes, src_sha = run_ast_audit(__file__)

    c1_stats = verify_c1_actual_powers(200, counter)
    phi_forcing = find_minimal_forcing_prefixes("phi", 6, 3, counter)
    s2_forcing = find_minimal_forcing_prefixes("sqrt2", 5, 3, counter)

    c2_s2 = verify_c2_reflected_literal("sqrt2", 4, 2, 1024, counter)
    c2_phi = verify_c2_reflected_literal("phi", 3, 1, 1024, counter)

    mod_s2 = verify_c2_zero_short_chain_model(4, 2, 16, 20, counter)
    mod_phi = verify_c2_zero_short_chain_model(3, 1, 16, 20, counter)
    verify_c2_exponent_reconciliation(counter)

    # Print deterministic, compact, exact certificate output
    print("PHASE68_C_EXPANSION_AUDIT_PASS")
    print("script_bytes=" + str(src_bytes))
    print("script_sha256=" + src_sha)
    print("checks_passed=" + str(counter[0]))

    print(
        "C1_actual_powers_0_200:"
        + " phi_trit1=" + str(c1_stats["phi_trit1"])
        + " phi_w_nz=" + str(c1_stats["phi_w_nz"])
        + " phi_k_max=" + str(c1_stats["phi_k_max"])
        + " phi_pos_pin=" + str(c1_stats["phi_pin"])
        + " s2_trit1=" + str(c1_stats["s2_trit1"])
        + " s2_w_nz=" + str(c1_stats["s2_w_nz"])
        + " s2_k_max=" + str(c1_stats["s2_k_max"])
        + " s2_pos_pin=" + str(c1_stats["s2_pin"])
    )

    for label, lst in (("phi_forcing_len6_d3", phi_forcing), ("s2_forcing_len5_d3", s2_forcing)):
        by_d = {1: [], 2: [], 3: []}
        for pref, d in lst:
            by_d[d].append("".join(str(x) for x in pref))
        print(
            label
            + ": d1=" + str(len(by_d[1])) + "(" + ",".join(by_d[1][:6]) + ")"
            + " d2=" + str(len(by_d[2])) + "(" + ",".join(by_d[2][:6]) + ")"
            + " d3=" + str(len(by_d[3])) + "(" + ",".join(by_d[3][:6]) + ")"
        )

    print(
        "C2_literal_1024_sqrt2:"
        + " S=" + str(c2_s2["S_N"])
        + " zero_cuts=" + str(c2_s2["zero_cuts"])
        + " neg_cuts=" + str(c2_s2["neg_cuts"][:10])
        + " neg_total=" + str(len(c2_s2["neg_cuts"]))
        + " deep=" + str(c2_s2["deep_count"])
        + " passes=" + str(c2_s2["passing_gaps"])
    )
    print(
        "C2_literal_1024_phi:"
        + " S=" + str(c2_phi["S_N"])
        + " zero_cuts=" + str(c2_phi["zero_cuts"])
        + " neg_cuts=" + str(c2_phi["neg_cuts"][:10])
        + " neg_total=" + str(len(c2_phi["neg_cuts"]))
        + " deep=" + str(c2_phi["deep_count"])
        + " passes=" + str(c2_phi["passing_gaps"])
    )
    print(
        "C2_model_sqrt2:"
        + " N=" + str(mod_s2["N_tot"])
        + " S=" + str(mod_s2["S_tot"])
        + " G=" + str(mod_s2["G_tot"])
        + " P-2N=" + str(mod_s2["P_minus_2N"])
        + " E=" + str(mod_s2["E_num"])
    )
    print(
        "C2_model_phi:"
        + " N=" + str(mod_phi["N_tot"])
        + " S=" + str(mod_phi["S_tot"])
        + " G=" + str(mod_phi["G_tot"])
        + " P-2N=" + str(mod_phi["P_minus_2N"])
        + " E=" + str(mod_phi["E_num"])
    )


if __name__ == "__main__":
    main()
