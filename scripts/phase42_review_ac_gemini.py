"""Independent exact-arithmetic verifier for Phase 42 Wave I Tracks A and C (R2-Gemini).

Zero floating-point arithmetic: stdlib only (ast, fractions, functools, itertools,
pathlib, re), enforced by an embedded AST audit on this file's own source.
"""

import ast
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]


def self_ast_audit():
    """Verify this script uses only exact integer and Fraction arithmetic."""
    source = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    allowed_imports = {"ast", "re"}
    allowed_from = {
        "fractions": {"Fraction"},
        "functools": {"lru_cache"},
        "itertools": {"combinations", "product"},
        "pathlib": {"Path"},
    }
    banned_names = {"float", "complex", "math", "cmath", "eval", "exec", "__import__"}
    banned_attrs = {"float", "complex", "__truediv__", "__float__"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value) in (int, bool, str) or node.value is None, node.value
        assert not isinstance(node, (ast.Div, ast.Pow)), f"Banned op {type(node).__name__}"
        if isinstance(node, ast.Import):
            assert all(a.name in allowed_imports for a in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0 and node.module in allowed_from
            assert all(a.name in allowed_from[node.module] for a in node.names)
        if isinstance(node, ast.Name):
            assert node.id not in banned_names, f"Banned name {node.id} at line {node.lineno}"
        if isinstance(node, ast.Attribute):
            assert node.attr not in banned_attrs, f"Banned attr {node.attr} at line {node.lineno}"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "pow":
            # Permit only ipow helper (checked nonneg int exp) or 3-arg modular pow
            assert not node.keywords and (len(node.args) == 3 or node.lineno == ipow_line()), node.lineno
    print("[AUDIT] Independent verifier AST check passed (zero floats, zero true division, zero infix **)")


def ipow_line():
    # Resolved dynamically from AST so line edits cannot break the audit.
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == "ipow":
            return node.body[-1].value.lineno
    raise AssertionError("ipow not found")


def ipow(base, exp):
    assert type(base) is int and type(exp) is int and exp >= 0
    return pow(base, exp)


def fpow(val, exp):
    assert isinstance(val, F) and type(exp) is int and exp >= 0
    return F(ipow(val.numerator, exp), ipow(val.denominator, exp))


def floor_q(q):
    return q.numerator // q.denominator


def ceil_q(q):
    return -((-q.numerator) // q.denominator)


def isqrt_ceil(n):
    assert type(n) is int and n >= 0
    if n <= 1:
        return n
    lo, hi = 0, n
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid * mid >= n:
            hi = mid
        else:
            lo = mid
    return hi


@lru_cache(maxsize=None)
def factor_int(n):
    assert type(n) is int and n > 0
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            n //= d
            out[d] = out.get(d, 0) + 1
        d += 1
    if n > 1:
        out[n] = 1
    return out


def primes_up_to(limit):
    if limit < 2:
        return []
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    p = 2
    while p * p <= limit:
        if sieve[p]:
            for m in range(p * p, limit + 1, p):
                sieve[m] = False
        p += 1
    return [i for i, flag in enumerate(sieve) if flag]


def v_p_int(n, p):
    assert n != 0 and p >= 2
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def v_p_frac(q, p):
    assert q != 0
    return v_p_int(q.numerator, p) - v_p_int(q.denominator, p)


def frac_valuations(q):
    assert q > 0
    out = dict(factor_int(q.numerator))
    for p, e in factor_int(q.denominator).items():
        out[p] = out.get(p, 0) - e
        if out[p] == 0:
            del out[p]
    return out


def ln_atanh_interval(r, terms=40):
    """Exact rational enclosure [lo, hi] for ln(r), r >= 1, via binary reduction + atanh."""
    assert isinstance(r, F) and r >= 1 and terms > 0
    e = 0
    while r >= 2:
        r = F(r, 2)
        e += 1

    def raw_ln(u, m):
        z = F(u - 1, u + 1)
        z2 = z * z
        pw = z
        lo = F(0)
        for j in range(m):
            lo += F(2 * pw, 2 * j + 1)
            pw *= z2
        hi = lo + F(2 * pw, (2 * m + 1) * (1 - z2))
        return lo, hi

    lo_u, hi_u = raw_ln(r, terms)
    lo_2, hi_2 = raw_ln(F(2), terms)
    return lo_u + e * lo_2, hi_u + e * hi_2


def ell_exact(x, m):
    total = F(0)
    pw = x
    for j in range(1, m + 1):
        total += F(pw, j)
        pw *= -x
    return total


def tail_bound(x, m):
    ax = abs(x)
    return F(fpow(ax, m + 1), (m + 1) * (1 - ax))


def floor_prec_bits(err):
    assert F(0) < err < F(1)
    b = max(0, err.denominator.bit_length() - err.numerator.bit_length() - 1)
    while err * (1 << (b + 1)) <= 1:
        b += 1
    assert err * (1 << b) <= 1 < err * (1 << (b + 1))
    return b


def mult_order_2(q):
    assert q >= 1 and q % 2 == 1
    if q == 1:
        return 1
    phi = q
    for p in factor_int(q):
        phi = (phi // p) * (p - 1)
    order = phi
    for p in factor_int(phi):
        while order % p == 0 and pow(2, order // p, q) == 1:
            order //= p
    assert pow(2, order, q) == 1
    return order


def rref_solve(rows, nvars):
    """Independent Gauss-Jordan over Q. Each row is a tuple of length nvars + 1."""
    mat = [[F(v) for v in row] for row in rows]
    pivots = []
    r = 0
    for c in range(nvars):
        piv = None
        for i in range(r, len(mat)):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = F(1, mat[r][c])
        mat[r] = [v * inv for v in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c] != 0:
                fac = mat[i][c]
                mat[i] = [u - fac * w for u, w in zip(mat[i], mat[r])]
        pivots.append(c)
        r += 1
    for i in range(r, len(mat)):
        if mat[i][-1] != 0:
            return None
    part = [F(0)] * nvars
    for i, c in enumerate(pivots):
        part[c] = mat[i][-1]
    free_cols = [c for c in range(nvars) if c not in pivots]
    null_basis = []
    for fc in free_cols:
        vec = [F(0)] * nvars
        vec[fc] = F(1)
        for i, c in enumerate(pivots):
            vec[c] = -mat[i][fc]
        null_basis.append(tuple(vec))
    return tuple(part), tuple(null_basis), tuple(free_cols)


# =============================================================================
# PART I: TRACK A INDEPENDENT VERIFICATION
# =============================================================================

def parse_24_node_table_from_note():
    """Parse the exact 24-node (k, j, h, a) table directly from w1-rep-search-sol.md."""
    note_text = ROOT.joinpath("notes", "phase42", "w1-rep-search-sol.md").read_text(encoding="utf-8")
    m = re.search(r"```text\s*\n\s*k\s+j\s+h\s+a\s+k\s+j\s+h\s+a\s*\n(.*?)```", note_text, re.S)
    assert m is not None, "Could not locate 24-node table in w1-rep-search-sol.md"
    rows = []
    for line in m.group(1).strip().splitlines():
        nums = [int(tok) for tok in line.split()]
        assert len(nums) == 8
        rows.append((nums[0], nums[1], nums[2], nums[3]))
        rows.append((nums[4], nums[5], nums[6], nums[7]))
    assert len(rows) == 24
    return rows


def verify_identity_full(name, spec_rows, expected_rho, expected_delta, expected_C2=None):
    """Independently check exact product=2, moments, band support, slopes, and 2-adic depth."""
    # spec_rows: list of (x: Fraction, h: int, a: Fraction)
    # 1. Exact prime-valuation identity: prod (1 + x_i)^{a_i} == 2
    common_den = 1
    for _, _, a in spec_rows:
        g = F(common_den, a.denominator).denominator
        common_den *= g
    val_totals = {}
    num_prod = 1
    den_prod = 1
    for x, _, a in spec_rows:
        assert F(0) < abs(x) < F(1)
        r = 1 + x
        assert r > 0
        for p, e in frac_valuations(r).items():
            val_totals[p] = val_totals.get(p, F(0)) + a * e
        exp_int = (a * common_den).numerator
        assert (a * common_den).denominator == 1
        if exp_int > 0:
            num_prod *= ipow(r.numerator, exp_int)
            den_prod *= ipow(r.denominator, exp_int)
        elif exp_int < 0:
            num_prod *= ipow(r.denominator, -exp_int)
            den_prod *= ipow(r.numerator, -exp_int)
    assert val_totals.get(2, F(0)) == F(1)
    assert all(v == 0 for p, v in val_totals.items() if p != 2)
    assert num_prod == ipow(2, common_den) * den_prod, f"{name}: exact big-int product check failed"

    # 2. Exact band support {t > 0 : R(t) != 0}
    lo2, hi2 = ln_atanh_interval(F(2), 40)
    eps = F(min(h for _, h, _ in spec_rows), 2)
    while sum(abs(a) * tail_bound(x, floor_q(F(h, eps))) for x, h, a in spec_rows) >= lo2:
        eps = F(eps, 2)
    breaks = {eps}
    for _, h, _ in spec_rows:
        for j in range(1, floor_q(F(h, eps)) + 1):
            breaks.add(F(h, j))
    edges = sorted(breaks)
    surviving = [(F(0), eps)]
    for left, right in zip(edges, edges[1:]):
        val = sum(a * ell_exact(x, floor_q(F(h, right))) for x, h, a in spec_rows)
        if val != 0:
            if surviving[-1][1] == left:
                surviving[-1] = (surviving[-1][0], right)
            else:
                surviving.append((left, right))
    alpha = sum(r - l for l, r in surviving)

    # 3. Exact precision slope kappa and both parity tail constants
    slow = max(fpow(abs(x), h) for x, h, _ in spec_rows)
    dom = [(x, h, a) for x, h, a in spec_rows if fpow(abs(x), h) == slow]
    assert slow.numerator == 1 and (slow.denominator & (slow.denominator - 1)) == 0
    kappa = F(slow.denominator.bit_length() - 1)
    parity_consts = []
    for par in (0, 1):
        c_par = sum(
            F(a * x, h * (1 + x)) * (ipow(-1, par * h) if x > 0 else 1)
            for x, h, a in dom
        )
        assert c_par != 0, f"{name}: parity {par} leading tail cancels"
        parity_consts.append(c_par)

    # 4. Exact maximal binary depth K and endpoint coefficient C_2
    for x, _, _ in spec_rows:
        assert (x.denominator & (x.denominator - 1)) == 0
    K = max(h * (x.denominator.bit_length() - 1) for x, h, _ in spec_rows)
    C2 = sum(F(a, h) for x, h, a in spec_rows if h * (x.denominator.bit_length() - 1) == K)
    assert C2 != 0
    if expected_C2 is not None:
        assert C2 == expected_C2, (C2, expected_C2)

    rho = F(alpha, kappa)
    delta = max(F(0), F(K, kappa) - 1)
    assert rho == expected_rho, (name, rho, expected_rho)
    assert delta == expected_delta, (name, delta, expected_delta)
    comb_lo = rho + delta * lo2
    comb_hi = rho + delta * hi2
    num_lo = 1 + delta + F(rho, hi2)
    num_hi = 1 + delta + F(rho, lo2)
    return {
        "surviving": surviving,
        "alpha": alpha,
        "kappa": kappa,
        "K": K,
        "C2": C2,
        "rho": rho,
        "delta": delta,
        "comb": (comb_lo, comb_hi),
        "num_rate": (num_lo, num_hi),
        "parity_consts": parity_consts,
        "dom": dom,
    }


def sample_check_at_shift(spec_rows, kappa_int, shift=120):
    step = (shift + kappa_int - 1) // kappa_int
    val = sum(a * ell_exact(x, h * step) for x, h, a in spec_rows)
    rem = sum(abs(a) * tail_bound(x, h * step) for x, h, a in spec_rows)
    lo2, hi2 = ln_atanh_interval(F(2), 140)
    d_lo = lo2 - val
    d_hi = hi2 - val
    err_lo = F(0) if d_lo <= 0 <= d_hi else min(abs(d_lo), abs(d_hi))
    err_hi = min(max(abs(d_lo), abs(d_hi)), rem)
    assert err_lo <= err_hi < 1
    prec_lo = floor_prec_bits(err_hi)
    prec_hi = floor_prec_bits(err_lo) if err_lo > 0 else None
    shifted = val * (1 << shift)
    den = shifted.denominator
    v2 = v_p_int(den, 2)
    odd = den >> v2
    per = mult_order_2(odd)
    win = max(0, prec_lo - shift - 3)
    return {
        "step": step,
        "prec": (prec_lo, prec_hi),
        "rem_bits": floor_prec_bits(rem),
        "odd": odd,
        "depth": v2,
        "period": per,
        "num_bits": shifted.numerator.bit_length(),
        "window": win,
    }


def verify_track_a_flagship_and_companions():
    # 1. Main 24-node witness parsed verbatim from w1-rep-search-sol.md
    raw24 = parse_24_node_table_from_note()
    best24 = [(F(j, 1 << k), h, F(a)) for k, j, h, a in raw24]
    info24 = verify_identity_full("24-node flagship", best24, F(1, 14), F(4, 7), expected_C2=F(-6318))
    assert info24["surviving"] == [(F(0), F(1))]
    assert len(info24["dom"]) == 2
    assert set(info24["parity_consts"]) == {F(-1335, 258) + F(2927, 16385), F(-1335, 258) - F(2927, 16385)}
    assert info24["comb"][0] > F(467512, 1000000) and info24["comb"][1] < F(467513, 1000000)
    assert info24["comb"][1] < F(1, 2)
    assert info24["num_rate"][0] > F(1674478, 1000000) and info24["num_rate"][1] < F(1674479, 1000000)

    # Check exact first moment == 0 and second moment != 0 on h=2 group
    m1 = sum(a * x for x, h, a in best24 if h == 2)
    m2 = sum(a * x * x for x, h, a in best24 if h == 2)
    assert m1 == 0 and m2 != 0
    # Check U(1) < 1/2
    assert sum(abs(a) * tail_bound(x, h) for x, h, a in best24) < F(1, 2)

    # Check exact 24 support primes and absence of any product-one proper subset
    all_primes = sorted(set().union(*(set(frac_valuations(1 + x)) for x, _, _ in best24)))
    assert len(all_primes) == 24 and {107, 137, 139, 271} <= set(all_primes)
    vrows = [
        tuple(frac_valuations(1 + x).get(p, 0) for x, _, _ in best24) + (1 if p == 2 else 0,)
        for p in all_primes
    ]
    sol_v = rref_solve(vrows, 24)
    assert sol_v is not None and len(sol_v[1]) == 1
    null_vec = sol_v[1][0]
    assert all(c != 0 for c in null_vec)
    ratios = {F(a, b) for (_, _, a), b in zip(best24, null_vec)}
    assert len(ratios) > 1  # No nonempty subset of weighted nodes has product 1

    # Direct verification of 2-adic endpoint formula along n = 1, 2, 4, 8
    v2_c2 = v_p_int(6318, 2)
    assert v2_c2 == 1
    for u in range(4):
        n = 1 << u
        s_n = sum(a * ell_exact(x, h * n) for x, h, a in best24)
        assert v_p_int(s_n.denominator, 2) == 22 * n + u - v2_c2

    # Direct verification of prime-band law p * S_n == R(p/n) mod p at n=9, 25
    pb_checks = 0
    for n in (9, 25):
        s_n = sum(a * ell_exact(x, h * n) for x, h, a in best24)
        lim = 2 * n
        for p in primes_up_to(lim):
            if p == 2 or p * p <= lim:
                continue
            r_val = sum(a * ell_exact(x, (h * n) // p) for x, h, a in best24)
            diff = p * s_n - r_val
            assert diff.denominator % p != 0 and diff.numerator % p == 0
            assert (s_n.denominator % p == 0) == (r_val.numerator % p != 0)
            pb_checks += 1

    # Finite sample at shift 120
    s120 = sample_check_at_shift(best24, 14, 120)
    assert s120["step"] == 9 and s120["prec"] == (128, 128) and s120["rem_bits"] == 125
    assert s120["odd"] == 315 and s120["period"] == 12 and s120["depth"] == 75
    assert s120["num_bits"] == 203 and s120["window"] == 5

    # Exact two-group chamber LP (m=1)
    top_max_inv = max(F(1, (x.denominator.bit_length() - 1)) for x, h, _ in best24 if h == 2 and abs(x).numerator == 1)
    assert all(fpow(abs(x), 7) <= F(1, 1 << 49) for x, h, _ in best24 if h == 2)  # |x| <= 2^{-7}
    assert all(fpow(abs(x), 1) <= F(1, 1 << 14) for x, h, _ in best24 if h == 1)  # |x| <= 2^{-14}
    A, C = F(1, 7), F(1, 14)
    assert top_max_inv == A
    B_star = max(C, F(A, 2))
    H_star = max(A, B_star)
    K_star = max(
        max(H_star * (x.denominator.bit_length() - 1) for x, h, _ in best24 if h == 2),
        max(B_star * (x.denominator.bit_length() - 1) for x, h, _ in best24 if h == 1),
    )
    assert (B_star, H_star, K_star) == (F(1, 14), F(1, 7), F(11, 7))

    # 2. Companion identities: 10-node, 13-node low-height, 13-node crossing, 24-node period-2
    compact10 = [
        (F(-1, 32), 2, F(-174)), (F(-3, 128), 2, F(-190)), (F(-1, 256), 2, F(174)),
        (F(-9, 32768), 1, F(-174)), (F(23, 65536), 1, F(-9)), (F(29, 65536), 1, F(174)),
        (F(31, 32768), 1, F(171)), (F(1, 1024), 1, F(192)), (F(1, 64), 2, F(-162)),
        (F(5, 256), 2, F(-342)),
    ]
    info10 = verify_identity_full("10-node compact", compact10, F(1, 10), F(3, 5))
    assert max(abs(a.numerator) for _, _, a in compact10) == 342
    assert sample_check_at_shift(compact10, 10, 120)["odd"] == 1155

    lowh13 = [
        (F(-1, 32), 2, F(-183)), (F(-3, 128), 2, F(-262)), (F(-1, 64), 2, F(-90)),
        (F(-3, 256), 2, F(252)), (F(-1, 256), 2, F(174)), (F(-9, 32768), 1, F(-264)),
        (F(7, 32768), 1, F(-90)), (F(29, 65536), 1, F(264)), (F(33, 65536), 1, F(90)),
        (F(15, 16384), 1, F(-81)), (F(1, 1024), 1, F(264)), (F(5, 256), 2, F(-90)),
        (F(1, 32), 2, F(-252)),
    ]
    verify_identity_full("13-node height-264", lowh13, F(1, 10), F(3, 5))
    assert max(abs(a.numerator) for _, _, a in lowh13) == 264

    cross13 = [
        (F(-7, 256), 24, F(-532)), (F(-3, 128), 24, F(-7)), (F(-1, 64), 24, F(22489, 16)),
        (F(-3, 256), 24, F(350)), (F(-1, 4096), 10, F(-33945, 16)), (F(-29, 131072), 10, F(-4)),
        (F(-95, 524288), 10, F(-358)), (F(-3, 65536), 10, F(179)), (F(3, 131072), 10, F(358)),
        (F(53, 262144), 10, F(532)), (F(7, 32768), 10, F(8)), (F(1, 64), 24, F(22569, 16)),
        (F(1, 32), 24, F(-342)),
    ]
    info_c13 = verify_identity_full("13-node crossing", cross13, F(1, 12), F(3, 5), expected_C2=F(-91, 12))
    assert info_c13["surviving"] == [(F(0), F(10))]
    assert info_c13["comb"][0] > F(499221, 1000000) and info_c13["comb"][1] < F(499222, 1000000)
    sc13_120 = sample_check_at_shift(cross13, 120, 120)
    assert sc13_120["odd"] == 315 and sc13_120["period"] == 12 and sc13_120["depth"] == 74

    orbit2_24 = [
        (F(-15, 2048), 2, F(-7142)), (F(-7, 1024), 2, F(-1397)), (F(-13, 2048), 2, F(-1448)),
        (F(-11, 2048), 2, F(1366)), (F(-1, 256), 2, F(4190)), (F(-7, 2048), 2, F(-1448)),
        (F(-1, 2048), 2, F(-2865)), (F(-103, 2097152), 1, F(1448)), (F(-3, 65536), 1, F(2814)),
        (F(-127, 4194304), 1, F(-1366)), (F(-3, 524288), 1, F(-1366)), (F(21, 4194304), 1, F(-4231)),
        (F(11, 524288), 1, F(2865)), (F(3, 131072), 1, F(7142)), (F(117, 4194304), 1, F(1366)),
        (F(5, 131072), 1, F(4231)), (F(1, 16384), 1, F(1397)), (F(1, 1024), 2, F(-2865)),
        (F(1, 512), 2, F(2880)), (F(7, 2048), 2, F(-2865)), (F(9, 2048), 2, F(41)),
        (F(5, 1024), 2, F(-5672)), (F(11, 2048), 2, F(-1397)), (F(1, 128), 2, F(-1499)),
    ]
    verify_identity_full("24-node period-2", orbit2_24, F(1, 14), F(4, 7))
    so2_120 = sample_check_at_shift(orbit2_24, 14, 120)
    assert so2_120["odd"] == 3 and so2_120["period"] == 2 and so2_120["depth"] == 73 and so2_120["prec"] == (127, 127)

    # 3. Aligned-budget apples-to-apples comparison at shift = 840 = lcm(14, 120, 6)
    cc01 = [(F(-1, 4), 3, F(-2)), (F(1, 8), 2, F(1))]
    phase41 = [
        (F(-1, 32), 24, F(-183)), (F(1, 32), 24, F(18)), (F(1, 64), 24, F(-180)),
        (F(-3, 128), 24, F(-172)), (F(-3, 256), 24, F(-18)), (F(-1, 256), 24, F(174)),
        (F(5, 256), 24, F(-360)), (F(1, 1024), 12, F(174)), (F(15, 16384), 12, F(9)),
        (F(-9, 32768), 11, F(-174)), (F(31, 32768), 12, F(180)), (F(29, 65536), 11, F(174)),
    ]
    # Note: for shift=840, check exact shifted denominator bit-length (proxy for log den)
    a_cc01 = sample_check_at_shift(cc01, 6, 840)
    a_p41 = sample_check_at_shift(phase41, 120, 840)
    a_best = sample_check_at_shift(best24, 14, 840)
    # Compare exact full shifted denominators at aligned shift=840 (exact integer comparison)
    den_cc01 = a_cc01["odd"] << a_cc01["depth"]
    den_p41 = a_p41["odd"] << a_p41["depth"]
    den_best = a_best["odd"] << a_best["depth"]
    assert den_best < den_cc01 < den_p41
    print(
        f"[TRACK A] Flagship 24-node + 4 companions verified in exact Q/Z; "
        f"prime-band replays={pb_checks}; aligned shift-840 den bits: "
        f"best={den_best.bit_length()} < CC-01={den_cc01.bit_length()} < Phase41={den_p41.bit_length()}"
    )


def verify_track_a_dual_exclusion():
    """Fresh full-column dual exclusion certificate for (H,B,P)=(24,10,120), D=191 vs 192."""
    def gen_pool(D):
        pool = []
        for h in (24, 10):
            for k in range(1, D // h + 1):
                den = 1 << k
                for j in range(1, den, 2):
                    x = F(j, den)
                    if fpow(x, h) * (1 << 120) > 1:
                        break
                    pool.append((-x, h))
                    pool.append((x, h))
        return pool

    pool191 = gen_pool(191)
    assert len(pool191) == 264
    assert sum(1 for _, h in pool191 if h == 24) == 8
    assert sum(1 for _, h in pool191 if h == 10) == 256

    primes = sorted(set().union({2}, *(set(frac_valuations(1 + x)) for x, _ in pool191)))
    assert len(primes) == 273
    v_rows = [
        tuple(F(frac_valuations(1 + x).get(p, 0)) for x, _ in pool191) + (F(1 if p == 2 else 0),)
        for p in primes
    ]
    # Cells above 10: (10, 12] (eval at 12: floor(24/12)=2, floor(10/12)=0)
    # and (12, 24] (eval at 24: floor(24/24)=1, floor(10/24)=0)
    cell_10_12 = tuple(ell_exact(x, 2) if h == 24 else F(0) for x, h in pool191) + (F(0),)
    cell_12_24 = tuple(ell_exact(x, 1) if h == 24 else F(0) for x, h in pool191) + (F(0),)

    # Verify full-system dual M^T y = 0, b^T y = 1 on unpruned 275 x 264 matrix
    full_rows = v_rows + [cell_10_12, cell_12_24]
    dual_eqs = [tuple(row[col] for row in full_rows) + (F(1 if col == 264 else 0),) for col in range(265)]
    dual_sol = rref_solve(dual_eqs, len(full_rows))
    assert dual_sol is not None
    y = dual_sol[0]
    for col in range(264):
        assert sum(y[r] * full_rows[r][col] for r in range(len(full_rows))) == 0
    assert sum(y[r] * full_rows[r][264] for r in range(len(full_rows))) == 1

    # Stronger audit check: (12, 24] ALONE already yields a dual certificate (dual weight on (10, 12] is 0)!
    assert y[-2] == 0 and y[-1] != 0
    assert rref_solve(v_rows, 264) is not None
    assert rref_solve(v_rows + [cell_10_12], 264) is not None
    assert rref_solve(v_rows + [cell_12_24], 264) is None

    # Sharpness at D = 192: feasible!
    pool192 = gen_pool(192)
    primes192 = sorted(set().union({2}, *(set(frac_valuations(1 + x)) for x, _ in pool192)))
    v_rows192 = [
        tuple(F(frac_valuations(1 + x).get(p, 0)) for x, _ in pool192) + (F(1 if p == 2 else 0),)
        for p in primes192
    ]
    c1_192 = tuple(ell_exact(x, 2) if h == 24 else F(0) for x, h in pool192) + (F(0),)
    c2_192 = tuple(ell_exact(x, 1) if h == 24 else F(0) for x, h in pool192) + (F(0),)
    assert rref_solve(v_rows192 + [c1_192, c2_192], len(pool192)) is not None
    print(
        f"[TRACK A] Dual exclusion verified on full unpruned 275x264 matrix "
        f"(nonzero dual entries={sum(1 for v in y if v != 0)}, cell (12,24] dual={y[-1]}, "
        f"cell (10,12] dual={y[-2]}); feasible at D=192"
    )


def verify_track_a_other_targets():
    """Independently verify the 44-argument alphabet, exact counts for ln 2, ln 3, ln 10, and arctan(1/2)."""
    near_one = {F(s, d) for s in (-1, 1) for d in range(2, 17)}
    smooth = {
        F(u, v) - 1
        for u in range(1, 17)
        for v in range(1, 17)
        if F(0) < abs(F(u, v) - 1) <= F(1, 2) and set(factor_int(u * v)) <= {2, 3, 5}
    }
    seeds = (F(-1, 4), F(1, 8), F(1, 4), F(1, 6), F(1, 7), F(1, 2))
    additions = {
        (1 + x) * (1 + y) - 1
        for x in seeds
        for y in seeds
        if F(0) < abs((1 + x) * (1 + y) - 1) <= F(1, 2)
    }
    alphabet = sorted(near_one | smooth | additions | set(seeds))
    assert len(alphabet) == 44
    max_r_height = max(max((1 + x).numerator, (1 + x).denominator) for x in alphabet)
    assert max_r_height == 81

    def count_identities(target):
        t_val = frac_valuations(F(target))
        found = set()
        for size in (1, 2, 3):
            for supp in combinations(alphabet, size):
                cols = [frac_valuations(1 + x) for x in supp]
                ps = sorted(set(t_val).union(*(set(c) for c in cols)))
                rows = [tuple(F(c.get(p, 0)) for c in cols) + (F(t_val.get(p, 0)),) for p in ps]
                sp = rref_solve(rows, size)
                if sp is None:
                    continue
                part, basis, _ = sp
                for coeffs in product(range(-6, 7), repeat=len(basis)):
                    w = tuple(part[i] + sum(c * b[i] for c, b in zip(coeffs, basis)) for i in range(size))
                    if all(v.denominator == 1 and 0 < abs(v.numerator) <= 6 for v in w):
                        found.add(tuple((x, v.numerator) for x, v in zip(supp, w)))
        return found

    c2 = count_identities(2)
    c3 = count_identities(3)
    c10 = count_identities(10)
    assert (len(c2), len(c3), len(c10)) == (1425, 1133, 629)
    assert ((F(1, 7), 1), (F(1, 6), 1), (F(1, 2), 1)) in c2
    assert ((F(-1, 4), -3), (F(1, 8), 2)) in c3
    assert ((F(-1, 4), -6), (F(1, 8), 3), (F(1, 4), 1)) in c10
    # Verify exact multiplicative identities directly
    assert F(7, 6) * F(8, 7) * F(3, 2) == F(2)
    assert fpow(F(4, 3), 3) * fpow(F(9, 8), 2) == F(3)
    assert fpow(F(4, 3), 6) * fpow(F(9, 8), 3) * F(5, 4) == F(10)

    # Gaussian witness: (1 + i/3)(1 + i/7) = 20/21 + 10i/21
    re_p = F(1) - F(1, 3) * F(1, 7)
    im_p = F(1, 3) + F(1, 7)
    assert re_p == F(20, 21) and im_p == F(10, 21) and F(im_p, re_p) == F(1, 2)
    print(f"[TRACK A] 44-arg alphabet (max height 81): ln2={len(c2)}, ln3={len(c3)}, ln10={len(c10)}; Gaussian arctan(1/2) exact")


# =============================================================================
# PART II: TRACK C INDEPENDENT VERIFICATION & ADVERSARIAL STRESS TESTS
# =============================================================================

def cyclic_subset_count(mod, vals):
    mask = (1 << mod) - 1
    bits = 1
    for v in vals:
        r = v % mod
        bits |= ((bits << r) & mask) | (bits >> (mod - r))
    return bits.bit_count()


def vector_subset_set(moduli, vecs):
    reached = {(0,) * len(moduli)}
    for v in vecs:
        reached |= {tuple((a + b) % m for a, b, m in zip(old, v, moduli)) for old in reached}
    return reached


def verify_track_a_frontier_audit():
    """Independently replay the 346 dyadic search candidates and audit the 15-metric frontier."""
    def gen_pruned_pool(top, bottom, depth, prec):
        pool = []
        for h in (top, bottom):
            for k in range(1, depth // h + 1):
                den = 1 << k
                for j in range(1, den, 2):
                    x = F(j, den)
                    if fpow(x, h) * (1 << prec) > 1:
                        break
                    pool.append((-x, h))
                    pool.append((x, h))
        while True:
            cols = [set(frac_valuations(1 + x)) - {2} for x, _ in pool]
            cnt = {}
            for c in cols:
                for p in c:
                    cnt[p] = cnt.get(p, 0) + 1
            nxt = [row for row, c in zip(pool, cols) if all(cnt[p] > 1 for p in c)]
            if nxt == pool:
                return pool
            pool = nxt

    def canonicalize(rows):
        acc = {}
        for x, h, a in rows:
            acc[(x, h)] = acc.get((x, h), F(0)) + a
        return tuple((x, h, a) for (x, h), a in sorted(acc.items()) if a != 0)

    def coeff_height(ident):
        return max(max(abs(a.numerator), a.denominator) for _, _, a in ident)

    found = {}
    for top, bottom in ((2, 1), (3, 1), (23, 11), (24, 10), (24, 11)):
        precs = range(10, 15) if top <= 3 else (120, 121, 124, 128, 132)
        for prec in precs:
            cap = (8 * prec) // 5
            depths = sorted({h * k for h in (top, bottom) for k in range(1, cap // h + 1) if 13 * prec <= 10 * h * k})
            for d_bud in depths:
                pool = gen_pruned_pool(top, bottom, d_bud, prec)
                if not pool:
                    continue
                nodes, sched = zip(*pool)
                primes = sorted(set().union({2}, *(set(frac_valuations(1 + x)) for x in nodes)))
                rows = [
                    tuple(F(frac_valuations(1 + x).get(p, 0)) for x in nodes) + (F(1 if p == 2 else 0),)
                    for p in primes
                ]
                breaks = {F(bottom)}
                for h in sched:
                    for j in range(1, floor_q(F(h, bottom)) + 1):
                        breaks.add(F(h, j))
                edges = sorted(breaks)
                for _, right in zip(edges, edges[1:]):
                    rows.append(tuple(ell_exact(x, floor_q(F(h, right))) for x, h in pool) + (F(0),))
                sp = rref_solve(rows, len(pool))
                if sp is None:
                    continue
                pt, basis, _ = sp
                cand_vecs = [pt]
                for bvec in basis:
                    for t in sorted({-F(a, b) for a, b in zip(pt, bvec) if a != 0 and b != 0}):
                        cand_vecs.append(tuple(a + t * b for a, b in zip(pt, bvec)))
                for vec in cand_vecs:
                    ident = canonicalize((x, h, a) for (x, h), a in zip(pool, vec))
                    if len(ident) <= 24 and coeff_height(ident) <= 100000:
                        found[ident] = max(prec, found.get(ident, 0))

    cc01 = canonicalize(((F(-1, 4), 3, F(-2)), (F(1, 8), 2, F(1))))
    phase41 = canonicalize((
        (F(-1, 32), 24, F(-183)), (F(1, 32), 24, F(18)), (F(1, 64), 24, F(-180)),
        (F(-3, 128), 24, F(-172)), (F(-3, 256), 24, F(-18)), (F(-1, 256), 24, F(174)),
        (F(5, 256), 24, F(-360)), (F(1, 1024), 12, F(174)), (F(15, 16384), 12, F(9)),
        (F(-9, 32768), 11, F(-174)), (F(31, 32768), 12, F(180)), (F(29, 65536), 11, F(174)),
    ))
    found[cc01] = 6
    found[phase41] = 120
    assert len(found) == 346

    lo2_32, hi2_32 = ln_atanh_interval(F(2), 32)
    lo2_128, hi2_128 = ln_atanh_interval(F(2), 128)

    @lru_cache(maxsize=None)
    def node_prec_iv(x, h):
        ax = abs(x)
        if ax.numerator == 1 and (ax.denominator & (ax.denominator - 1)) == 0:
            v = F(h * (ax.denominator.bit_length() - 1))
            return (v, v)
        lo_x, hi_x = ln_atanh_interval(F(1, ax), 32)
        return (F(h * lo_x, hi2_32), F(h * hi_x, lo2_32))

    records = {}
    odd_den_weight_count = 0
    weyl_lt_1_count = 0
    for ident, bud in found.items():
        if any((a.denominator & (a.denominator - 1)) != 0 for _, _, a in ident):
            odd_den_weight_count += 1
        # Slopes
        slow = max(fpow(abs(x), h) for x, h, _ in ident)
        dom = [(x, h, a) for x, h, a in ident if fpow(abs(x), h) == slow]
        assert all(
            sum(F(a * x, h * (1 + x)) * (ipow(-1, par * h) if x > 0 else 1) for x, h, a in dom) != 0
            for par in (0, 1)
        )
        K = max(h * (x.denominator.bit_length() - 1) for x, h, _ in ident)
        assert sum(F(a, h) for x, h, a in ident if h * (x.denominator.bit_length() - 1) == K) != 0
        kappa = node_prec_iv(dom[0][0], dom[0][1])
        # Band support
        eps = F(min(h for _, h, _ in ident), 2)
        while sum(abs(a) * tail_bound(x, floor_q(F(h, eps))) for x, h, a in ident) >= lo2_32:
            eps = F(eps, 2)
        bks = {eps}
        for _, h, _ in ident:
            for j in range(1, floor_q(F(h, eps)) + 1):
                bks.add(F(h, j))
        eds = sorted(bks)
        alpha = eps
        for l, r in zip(eds, eds[1:]):
            if sum(a * ell_exact(x, floor_q(F(h, r))) for x, h, a in ident) != 0:
                alpha += r - l
        rho = (F(alpha, kappa[1]), F(alpha, kappa[0]))
        delta = (max(F(0), F(K, kappa[1]) - 1), max(F(0), F(K, kappa[0]) - 1))
        comb = (rho[0] + delta[0] * lo2_32, rho[1] + delta[1] * hi2_32)
        nh = (1 + delta[0] + F(rho[0], hi2_32), 1 + delta[1] + F(rho[1], lo2_32))
        # Finite data at shift 120
        step = (120 + bud - 1) // bud
        val = sum(a * ell_exact(x, h * step) for x, h, a in ident)
        rem = sum(abs(a) * tail_bound(x, h * step) for x, h, a in ident)
        d_lo, d_hi = lo2_128 - val, hi2_128 - val
        err_hi = min(max(abs(d_lo), abs(d_hi)), rem)
        prec_floor = floor_prec_bits(err_hi)
        sh = val * (1 << 120)
        v2 = v_p_int(sh.denominator, 2)
        odd = sh.denominator >> v2
        per = mult_order_2(odd)
        prot = frozenset((p, e) for p, v in factor_int(odd).items() for e in range(1, v + 1))
        win = max(0, prec_floor - 120 - 3)
        clr = max(0, win - v2)
        cyc, res = divmod(clr, per)
        weyl = (
            F(min(win, win - clr + cyc * min(per, isqrt_ceil(odd)) + res + 7 * (1 << 120) * err_hi * ((1 << win) - 1)), win)
            if win else F(1)
        )
        if weyl < 1:
            weyl_lt_1_count += 1
        vec15 = (
            (-F(kappa[1], bud), -F(kappa[0], bud)),
            (F(-1), F(-1)),
            rho,
            delta,
            delta,
            comb,
            (F(coeff_height(ident)), F(coeff_height(ident))),
            nh,
            (F(len(ident)), F(len(ident))),
            (F(per), F(per)),
            prot,
            (F(-win), F(-win)),
            (weyl, weyl),
            (rem, rem),
            frozenset(("rational-prefix", "prime-band", "local-depth", "analytic-tail")),
        )
        records[ident] = (vec15, prec_floor)

    def dom(v1, v2, require_disjoint=False):
        strict = False
        for a, b in zip(v1, v2):
            if a == b:
                continue
            if isinstance(a, frozenset):
                if not a > b:
                    return False
                strict = True
            else:
                if require_disjoint:
                    if a[1] >= b[0]:
                        return False
                    strict = True
                else:
                    if a[1] > b[0]:
                        return False
                    if a[1] < b[0]:
                        strict = True
        return strict

    all_v = list(records.values())
    front15 = [i for i, (v, _) in enumerate(all_v) if not any(dom(o, v) for o, _ in all_v)]
    front15_disj = [i for i, (v, _) in enumerate(all_v) if not any(dom(o, v, True) for o, _ in all_v)]
    front16_prec = [
        i for i, (v, pf) in enumerate(all_v)
        if not any(dom(o + ((F(-opf), F(-opf)),), v + ((F(-pf), F(-pf)),)) for o, opf in all_v)
    ]
    assert len(front15) == 139
    assert front15 == front15_disj
    assert len(front16_prec) == 141  # Adding Metric 1's prose-stated sample precision floor changes 139 -> 141!
    assert odd_den_weight_count == 82 and weyl_lt_1_count == 0
    print(
        f"[TRACK A] Independent 346-candidate frontier audit: 15-tuple frontier={len(front15)} "
        f"(0 boundary-touch flips; Metrics 2/13/15 constant; M4==M5); "
        f"adding Metric-1 sample precision floor gives {len(front16_prec)}; "
        f"odd-den weights={odd_den_weight_count}"
    )


def verify_track_c_scalar_and_congruence_banks():
    # 1. Confirm small-prime boundary: p <= 13 fail uniform coverage for all h < p/2; p = 17 succeeds
    for p in (3, 5, 7, 11, 13):
        ok_any = False
        for h in range(1, (p - 1) // 2 + 1):
            invs = [pow(m, -1, p) for m in range(h, 2 * h)]
            if all(cyclic_subset_count(p, [v * pow(b, m, p) for m, v in zip(range(h, 2 * h), invs)]) == p for b in range(1, p)):
                ok_any = True
        assert not ok_any, f"Expected p={p} to fail uniform width < p/2"

    # 2. Verify uniform coverage for 17 <= p <= 199 and p = 503 (h=14) across ALL nonzero B
    checked_pairs = 0
    for p in primes_up_to(199):
        if p < 17:
            continue
        found_h = None
        for h in range(p.bit_length(), (p - 1) // 2 + 1):
            invs = [pow(m, -1, p) for m in range(h, 2 * h)]
            if all(cyclic_subset_count(p, [v * pow(b, m, p) for m, v in zip(range(h, 2 * h), invs)]) == p for b in range(1, p)):
                found_h = h
                break
        assert found_h is not None and 2 * found_h < p
        checked_pairs += p - 1

    # Explicit stress-test at p = 503 with claimed least universal width h = 14 (and confirm h = 13 fails)
    p = 503
    invs14 = [pow(m, -1, p) for m in range(14, 28)]
    assert all(cyclic_subset_count(p, [v * pow(b, m, p) for m, v in zip(range(14, 28), invs14)]) == p for b in range(1, p))
    invs13 = [pow(m, -1, p) for m in range(13, 26)]
    assert any(cyclic_subset_count(p, [v * pow(b, m, p) for m, v in zip(range(13, 26), invs13)]) < p for b in range(1, p))
    checked_pairs += p - 1

    # 3. Stress-test Theorem 1 congruence-class banks m == a (mod d):
    # Confirm d-dependent onset (failures at small p: (3,1,53), (4,1,89)) and full uniform coverage above onset
    for d, a, p_fail in ((3, 1, 53), (4, 1, 89)):
        h = (p_fail - 1) // 2
        ms = [m for m in range(h, 2 * h) if m % d == a]
        assert any(
            cyclic_subset_count(p_fail, [pow(b, (m - a) // d, p_fail) * pow(m, -1, p_fail) % p_fail for m in ms]) < p_fail
            for b in range(1, p_fail)
        )
    cong_checks = 0
    for d, a, p_list in ((2, 1, (43, 53, 67)), (3, 1, (67, 73)), (3, 2, (67, 73)), (4, 1, (101,)), (4, 3, (89, 101))):
        for p in p_list:
            h = (p - 1) // 2
            ms = [m for m in range(h, 2 * h) if m % d == a]
            for b in range(1, p):
                vals = [pow(b, (m - a) // d, p) * pow(m, -1, p) % p for m in ms]
                assert cyclic_subset_count(p, vals) == p
                cong_checks += 1

    # 4. Independent replay of Track C's reserved-stage construction for log 2 at cutoffs (1, 8, 64)
    widths = {}
    for q_p in primes_up_to(64):
        if q_p == 2:
            continue
        w = q_p
        for h in range(q_p.bit_length(), (q_p - 1) // 2 + 1):
            invs = [pow(m, -1, q_p) for m in range(h, 2 * h)]
            if all(cyclic_subset_count(q_p, [v * pow(b, m, q_p) for m, v in zip(range(h, 2 * h), invs)]) == q_p for b in range(1, q_p)):
                w = h
                break
        widths[q_p] = w
    used = set()
    prev_end = 0
    closings = []
    for cutoff in (1, 8, 64):
        active = [q_p for q_p in sorted(widths) if q_p <= cutoff]
        T = cutoff * max((widths[q_p] for q_p in active), default=1)
        assert T >= prev_end
        prev_end = 4 * T
        grp = set(range(1, cutoff + 1)) - used
        mass = sum((F(1, n << n) for n in grp), F(0))
        res_bank = set()
        for q_p in reversed(active):
            q = q_p
            while q * q_p <= cutoff:
                q *= q_p
            while q > 1:
                h = widths[q_p]
                if h == q_p:
                    bank = []
                    for m in range(1, q_p, 2):
                        n = q * m
                        while n <= T:
                            n *= 2
                        bank.extend((n, 2 * n))
                else:
                    sc = q
                    while sc * h <= T:
                        sc *= 2
                    bank = [sc * m for m in range(h, 2 * h)]
                assert all(T < n <= prev_end for n in bank)
                assert len(bank) == len(set(bank)) and res_bank.isdisjoint(bank)
                res_bank.update(bank)
                vals = [pow((n // q) * pow(2, n, q_p), -1, q_p) for n in bank]
                assert cyclic_subset_count(q_p, vals) == q_p
                qm = q * mass
                tgt = (-(qm.numerator * pow(qm.denominator, -1, q_p))) % q_p
                parent = {0: None}
                for n, v in zip(bank, vals):
                    if tgt in parent:
                        break
                    for old in list(parent):
                        nxt = (old + v) % q_p
                        if nxt not in parent:
                            parent[nxt] = (old, n)
                assert tgt in parent
                sel = []
                cur = tgt
                while cur != 0:
                    cur, n = parent[cur]
                    sel.append(n)
                grp.update(sel)
                mass += sum((F(1, n << n) for n in sel), F(0))
                assert ((q // q_p) * mass).denominator % q_p != 0
                q //= q_p
        assert grp.isdisjoint(used)
        used.update(grp)
        assert set(range(1, cutoff + 1)) <= used
        assert mass == sum((F(1, n << n) for n in grp), F(0))
        assert (mass.denominator & (mass.denominator - 1)) == 0
        closings.append(max(grp))
    assert closings == [1, 160, 3328]

    print(
        f"[TRACK C] Scalar & congruence banks verified: p<=13 boundary + d-dependent onset confirmed; "
        f"{checked_pairs} uniform (p,B) tests (p=503 least h=14), {cong_checks} congruence tests; "
        f"reserved stages closing={closings}"
    )


def verify_track_c_prime_power_and_joint_banks():
    # 1. Inverse-square banks mod p^2, including order-p bases B = 1 + k*p
    pp_checks = 0
    for p in (29, 31, 37, 43, 53):
        mod = p * p
        h = (p - 1) // 2
        bases = (1, mod - 1, 2, p + 1, 2 * p + 1, 3 * p + 1, pow(3, -1, mod))
        for b in bases:
            vals = [pow(b, m, mod) * pow(m, -2, mod) % mod for m in range(h, 2 * h)]
            assert cyclic_subset_count(mod, vals) == mod
            pp_checks += 1

    # 2. Joint vector banks in Z/p x Z/p^2 for p=43, 47 including adversarial B = 1, -1, 1+p, 2
    joint_checks = 0
    for p, bases in ((43, (1, 2, 43 * 43 - 1, 44)), (47, (1, 2))):
        moduli = (p, p * p)
        h = (p - 1) // 2
        for b in bases:
            vecs = [
                (pow(b, m, p) * pow(m, -1, p) % p, pow(b, m, p * p) * pow(m, -2, p * p) % (p * p))
                for m in range(h, 2 * h)
            ]
            assert len(vector_subset_set(moduli, vecs)) == p * p * p
            joint_checks += 1

    # 3. Direct finite sanity test of Theorem 2's companion-matrix Cayley-Hamilton decimation step:
    # Take an invertible recurrence over Z (both end coeffs +-1) and verify C^lam charpoly annihilates Z_{lam*i}.
    # P1(X) = X^3 - X^2 + X - 1 (monic, const term -1 -> invertible over Z)
    # Z_{n+3} = Z_{n+2} - Z_{n+1} + Z_n
    Z = [1, 2, 5]
    for _ in range(40):
        Z.append(Z[-1] - Z[-2] + Z[-3])
    C_mat = [[0, 1, 0], [0, 0, 1], [1, -1, 1]]

    def mat_mul(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    def mat_pow(M, e):
        res = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
        base = M
        while e:
            if e & 1:
                res = mat_mul(res, base)
            base = mat_mul(base, base)
            e >>= 1
        return res

    for lam in (2, 3, 5, 7):
        M = mat_pow(C_mat, lam)
        # Characteristic polynomial of 3x3 matrix M: X^3 - tr(M) X^2 + (sum 2x2 principal minors) X - det(M)
        tr = M[0][0] + M[1][1] + M[2][2]
        m2 = (
            (M[0][0] * M[1][1] - M[0][1] * M[1][0])
            + (M[0][0] * M[2][2] - M[0][2] * M[2][0])
            + (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        )
        det = (
            M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
        )
        assert abs(det) == 1  # invertible mod every prime lambda!
        for i in range(0, 4):
            if (i + 3) * lam < len(Z):
                assert Z[(i + 3) * lam] - tr * Z[(i + 2) * lam] + m2 * Z[(i + 1) * lam] - det * Z[i * lam] == 0

    print(
        f"[TRACK C] Prime-power & joint banks verified: {pp_checks} mod-p^2 tests, "
        f"{joint_checks} full Z/p x Z/p^2 tests (incl. B=-1, 1+p), Cayley-Hamilton decimation exact"
    )


def verify_track_c_exceptional_end_to_end_and_poles():
    # 1. Theorem 3 exceptional vector bank: radix 3 (l=3), p=2, S=2 -> det(V) = -2/9, K=1, D=4, P=16
    det_V = F(1) * F(1, 9) - F(1, 3) * F(1)
    assert det_V == F(-2, 9) and v_p_frac(det_V, 2) == 1

    # End-to-end exact 2-adic repair for rho = 1/3, S = 2, seed = {1, 2, 3, 4} (max e=2 at n=4).
    # Every index n in seed and shifted-depth banks is {2, 3}-smooth, so membership in Z[1/3]
    # is 100% equivalent to v_2(S^(j)) >= 0. Scaling by 2^16 makes every term 2-integral,
    # allowing exact certification modulo 2^32 even when 3^a is large.
    SCALE_BITS = 16
    MOD2 = 1 << 32

    def term_mod2(n, j):
        v2_n = v_p_int(n, 2)
        odd_n = n >> v2_n
        rem = odd_n
        while rem % 3 == 0:
            rem //= 3
        assert rem == 1  # no off-radix prime other than 2
        shift = SCALE_BITS - j * v2_n
        assert shift >= 0
        return ((1 << shift) * pow(3, -n, MOD2) * pow(odd_n, -j, MOD2)) % MOD2

    def val2_scaled(acc_mod):
        assert acc_mod % MOD2 != 0
        return v_p_int(acc_mod, 2) - SCALE_BITS

    seed = [1, 2, 3, 4]
    acc1 = sum(term_mod2(n, 1) for n in seed) % MOD2
    acc2 = sum(term_mod2(n, 2) for n in seed) % MOD2
    # Cross-check seed against exact Fraction sums
    s1_f = sum(F(1, ipow(3, n) * n) for n in seed)
    s2_f = sum(F(1, ipow(3, n) * n * n) for n in seed)
    assert val2_scaled(acc1) == v_p_frac(s1_f, 2) == -2
    assert val2_scaled(acc2) == v_p_frac(s2_f, 2) == -4

    used = set(seed)
    T = 16
    for e in (2, 1):
        q_shift = 1 << (e + 1)  # shifted depth 2^{e+K} with K=1
        bank = []
        for col_i in (0, 1):
            a = col_i
            while q_shift * ipow(3, a) <= T:
                a += 4
            for t in range(15):  # P - 1 = 15 units per column
                n = q_shift * ipow(3, a + 4 * t)
                assert n > T and n not in used and v_p_int(n, 2) == e + 1
                v1 = pow(3, -n, 16) * pow(n // q_shift, -1, 16) % 16
                v2 = pow(3, -n, 16) * pow(n // q_shift, -2, 16) % 16
                bank.append((n, (v1, v2)))
        bank.sort(key=lambda item: item[0])
        reached = vector_subset_set((16, 16), [v for _, v in bank])
        assert all((x, y) in reached for x in range(0, 16, 2) for y in range(0, 16, 2))
        # Compute target = (-q'^1 * s1, -q'^2 * s2) mod 16 from exact scaled 2-adic accumulators
        # Since acc_j == 2^SCALE_BITS * s_j (mod 2^32), q'^j * s_j == acc_j / 2^(SCALE_BITS - j*(e+1)).
        sh1 = SCALE_BITS - (e + 1)
        sh2 = SCALE_BITS - 2 * (e + 1)
        assert acc1 % (1 << sh1) == 0 and acc2 % (1 << sh2) == 0
        t1 = (-(acc1 >> sh1)) % 16
        t2 = (-(acc2 >> sh2)) % 16
        assert t1 % 2 == 0 and t2 % 2 == 0
        target = (t1, t2)
        parent = {(0, 0): None}
        for n, vec in bank:
            if target in parent:
                break
            for old in list(parent):
                nxt = ((old[0] + vec[0]) % 16, (old[1] + vec[1]) % 16)
                if nxt not in parent:
                    parent[nxt] = (old, n)
        assert target in parent
        chosen = []
        cur = target
        while cur != (0, 0):
            cur, n = parent[cur]
            chosen.append(n)
        assert len(chosen) == len(set(chosen)) and used.isdisjoint(chosen)
        used.update(chosen)
        acc1 = (acc1 + sum(term_mod2(n, 1) for n in chosen)) % MOD2
        acc2 = (acc2 + sum(term_mod2(n, 2) for n in chosen)) % MOD2
        assert acc1 % (1 << (SCALE_BITS - (e - 1))) == 0
        assert acc2 % (1 << (SCALE_BITS - 2 * (e - 1))) == 0
    # After e=2 and e=1, both scaled sums are divisible by 2^SCALE_BITS -> v_2(S^(1)) >= 0, v_2(S^(2)) >= 0!
    assert acc1 % (1 << SCALE_BITS) == 0 and acc2 % (1 << SCALE_BITS) == 0

    # Also verify a small literal-Fraction shifted-depth repair at e=1 (seed = {2}, q' = 4, exact Fraction sums!)
    # Using bank n = 4 * 3^a for a in {0, 1, 2, 3, ...} (all <= 1000) to confirm exact Fraction integrality:
    s1_lit = F(1, ipow(3, 2) * 2)
    s2_lit = F(1, ipow(3, 2) * 4)
    lit_bank = []
    for a in range(1, 6):
        n = 4 * ipow(3, a)
        v1 = pow(3, -n, 16) * pow(n // 4, -1, 16) % 16
        v2 = pow(3, -n, 16) * pow(n // 4, -2, 16) % 16
        lit_bank.append((n, (v1, v2)))
    # Check whether any subset of the 5 small shifted-depth atoms hits (-4*s1_lit, -16*s2_lit) mod 16;
    # if not, include a=0..6 (all 4*3^a <= 2916, still instant in Fraction).
    for a in (0, 6):
        n = 4 * ipow(3, a)
        v1 = pow(3, -n, 16) * pow(n // 4, -1, 16) % 16
        v2 = pow(3, -n, 16) * pow(n // 4, -2, 16) % 16
        lit_bank.append((n, (v1, v2)))
    lit_t = (
        ((-4 * s1_lit).numerator * pow((-4 * s1_lit).denominator, -1, 16)) % 16,
        ((-16 * s2_lit).numerator * pow((-16 * s2_lit).denominator, -1, 16)) % 16,
    )
    lit_parent = {(0, 0): None}
    for n, vec in sorted(lit_bank):
        for old in list(lit_parent):
            nxt = ((old[0] + vec[0]) % 16, (old[1] + vec[1]) % 16)
            if nxt not in lit_parent:
                lit_parent[nxt] = (old, n)
    assert lit_t in lit_parent
    lit_sel = []
    cur = lit_t
    while cur != (0, 0):
        cur, n = lit_parent[cur]
        lit_sel.append(n)
    f1 = s1_lit + sum((F(1, ipow(3, n) * n) for n in lit_sel), F(0))
    f2 = s2_lit + sum((F(1, ipow(3, n) * n * n) for n in lit_sel), F(0))
    assert f1.denominator % 2 != 0 and f2.denominator % 2 != 0
    assert set(factor_int(f1.denominator)) <= {3} and set(factor_int(f2.denominator)) <= {3}

    # 2. Theorem 3 pole-test checks: 2*v_p(n) <= n for S <= 2; necessity counterexample at S=3, rho=2/3, p=2
    for n in range(1, 2001):
        for p in factor_int(n):
            assert 2 * v_p_int(n, p) <= n
    neg_terms = [n for n in range(1, 50) if n - 3 * v_p_int(n, 2) < 0]
    assert neg_terms == [2, 4, 8]
    exc_sum = sum(fpow(F(2, 3), n) * F(1, ipow(n, 3)) for n in neg_terms)
    assert v_p_frac(exc_sum, 2) == -2  # fails 2-integrality -> no D_3-partition exists

    # 3. Theorem 4 group-generation checks and undamped harmonic telescoping
    def subgroup_generated(gens, d):
        sub = {1 % d}
        changed = True
        while changed:
            changed = False
            for g in gens:
                for x in list(sub):
                    y = (x * g) % d
                    if y not in sub:
                        sub.add(y)
                        changed = True
        return sub

    assert subgroup_generated([3], 2) == {1}
    assert subgroup_generated([2], 3) == {1, 2}
    assert subgroup_generated([3], 4) == {1, 3}
    assert subgroup_generated([3, 5], 8) == {1, 3, 5, 7}
    for b in (2, 3, 6, 10):
        for i in range(4):
            tot = sum(F(1, n) - F(1, n + 1) for n in range(ipow(b, i), ipow(b, i + 1)))
            assert tot == F(1, ipow(b, i)) - F(1, ipow(b, i + 1))

    # 4. Native paired BC-13 and BC-24 pole projections (336 cases) + positivity > 1/2
    proj_count = 0
    for c, w in ((F(1, 2), F(1, 4)), (F(2, 3), F(1, 3))):
        def signed_term(n):
            sgn = 1 if n % 4 == 1 else -1
            return sgn * fpow(w, (n - 1) // 2) * F(1, n)

        for p in primes_up_to(97):
            if p < 11:
                continue
            chi_p = 1 if p % 4 == 1 else -1
            common = c * chi_p * fpow(w, (p - 1) // 2)
            for mask in range(8):
                mults = [1] + [3 + 2 * i for i in range(3) if (mask >> i) & 1]
                starts = [1] + [4 * ((p * m - 1) // 4) + 1 for m in mults]
                pairs = [c * (signed_term(s) + signed_term(s + 2)) for s in starts]
                assert all(pr > 0 for pr in pairs)
                s_rat = sum((signed_term(m) for m in mults), F(0))
                assert s_rat > F(1, 2)
                lhs = p * sum(pairs, F(0))
                rhs = common * s_rat
                diff = lhs - rhs
                assert diff.denominator % p != 0 and diff.numerator % p == 0
                proj_count += 1
    assert proj_count == 336

    print(
        "[TRACK C] End-to-end shifted-depth 2-adic descent (radix 3, S=2, e=2->1->0) exact; "
        f"S=3 pole-test obstruction confirmed; {proj_count} BC-13/BC-24 pole projections exact"
    )


def main():
    self_ast_audit()
    verify_track_a_flagship_and_companions()
    verify_track_a_dual_exclusion()
    verify_track_a_other_targets()
    verify_track_a_frontier_audit()
    verify_track_c_scalar_and_congruence_banks()
    verify_track_c_prime_power_and_joint_banks()
    verify_track_c_exceptional_end_to_end_and_poles()
    print("ALL R2-GEMINI INDEPENDENT VERIFICATION CHECKS PASSED")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    main()
