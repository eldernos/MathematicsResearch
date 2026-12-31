"""Exact, zero-float verification of the Phase 101 Track C sqrt(7) obstruction and controls."""

import argparse
from fractions import Fraction
from itertools import product
from math import comb, factorial, gcd
import sys


MOD = 7
ZERO = (0, 0)
ONE = (1, 0)


class VerificationError(Exception):
    pass


def equal(label, actual, expected):
    if actual != expected:
        raise VerificationError(f"{label}: got {actual!r}, expected {expected!r}")


# ---- Exact arithmetic in Q(sqrt(d)) represented as (a, b) = a + b*sqrt(d) ----


def conj_k(val):
    return (val[0], -val[1])


def mul_k(d, left, right):
    a, b = left
    c, e = right
    return (a * c + d * b * e, a * e + b * c)


def norm_k(d, val):
    return val[0] * val[0] - d * val[1] * val[1]


def div_k(d, left, right):
    num = mul_k(d, left, conj_k(right))
    den = norm_k(d, right)
    return (Fraction(num[0], den), Fraction(num[1], den))


def poly_mul_k(d, p, q):
    out = {}
    for e1, v1 in p.items():
        for e2, v2 in q.items():
            e = e1 + e2
            u0, u1 = mul_k(d, v1, v2)
            r0, r1 = out.get(e, ZERO)
            out[e] = (r0 + u0, r1 + u1)
    return {e: v for e, v in out.items() if v != ZERO}


def autocorr_k(d, g):
    gbar = {-e: conj_k(v) for e, v in g.items()}
    return poly_mul_k(d, g, gbar)


def moments_by_convolution(d, g, orders):
    """Method A: form A(Y) = g(Y)*bar(g)(Y^-1), take A^n, read [Y^0] A^n."""
    ac = autocorr_k(d, g)
    cur = {0: ONE}
    out = {}
    for n in range(1, max(orders) + 1):
        cur = poly_mul_k(d, cur, ac)
        if n in orders:
            val = cur.get(0, ZERO)
            equal("rational central coefficient", val[1], 0)
            out[n] = val[0]
    return out


def moments_by_norm_sum(d, g, orders):
    """Method B (independent): expand g(Y)^n directly and sum field norms."""
    cur = {0: ONE}
    out = {}
    for n in range(1, max(orders) + 1):
        cur = poly_mul_k(d, cur, g)
        if n in orders:
            out[n] = sum(norm_k(d, v) for v in cur.values())
    return out


def moments_direct_int_laurent(poly, orders):
    """Independent univariate integer Laurent power constant term."""
    cur = {0: 1}
    out = {}
    for n in range(1, max(orders) + 1):
        nxt = {}
        for e1, v1 in cur.items():
            for e2, v2 in poly.items():
                e = e1 + e2
                nxt[e] = nxt.get(e, 0) + v1 * v2
        cur = {e: v for e, v in nxt.items() if v != 0}
        if n in orders:
            out[n] = cur.get(0, 0)
    return out


# ---- Exact F_7 polynomial & composition / hyperplane-arrangement tools ----


def compositions(k, n):
    if k == 1:
        yield (n,)
        return
    for i in range(n + 1):
        for rest in compositions(k - 1, n - i):
            yield (i,) + rest


def multinom(n, tup):
    res = factorial(n)
    for x in tup:
        res //= factorial(x)
    return res


def is_mixed_sign(vec):
    return any(v > 0 for v in vec) and any(v < 0 for v in vec)


def prim_sign_norm(vec):
    g = 0
    for v in vec:
        g = gcd(g, abs(v))
    if g == 0:
        return vec
    out = tuple(v // g for v in vec)
    for v in out:
        if v != 0:
            if v < 0:
                out = tuple(-x for x in out)
            break
    return out


def x_vector(k, n, comp):
    if k == 3:
        return (n - comp[0], comp[2])
    if k == 4:
        return (n - comp[0], comp[2] + comp[3], comp[3])
    raise VerificationError(f"unsupported term count {k}")


def build_relation_table(k, n, x_fn=x_vector):
    """Group ordered composition pairs (i, j) by primitive sign-normalized x_i - x_j."""
    comps = list(compositions(k, n))
    xs = [x_fn(k, n, c) for c in comps]
    equal(f"injective x_i map (k={k}, n={n})", len(set(xs)), len(comps))
    mns = [multinom(n, c) % MOD for c in comps]
    rel_pairs = {}
    dim = k - 1
    for a in range(len(comps)):
        for b in range(len(comps)):
            if a == b:
                continue
            d = tuple(xs[a][t] - xs[b][t] for t in range(dim))
            if not is_mixed_sign(d):
                continue
            key = prim_sign_norm(d)
            rel_pairs.setdefault(key, []).append((a, b))
    return comps, xs, mns, rel_pairs


def eval_relation_weights(comps, mns, rel_pairs, coeff):
    ws = []
    for idx, comp in enumerate(comps):
        w = mns[idx]
        for j, exp in enumerate(comp):
            if exp:
                w = (w * pow(coeff[j], exp, MOD)) % MOD
        ws.append(w)
    diag = sum(w * w for w in ws) % MOD
    rel_w = {
        key: sum(ws[a] * ws[b] for a, b in pairs) % MOD
        for key, pairs in rel_pairs.items()
    }
    return diag, rel_w


def m_f7_sparse_direct(coeff, z, n):
    """Independent direct sparse Laurent multiplication over F_7."""
    exps = [0]
    acc = 0
    for gap in z:
        acc += gap
        exps.append(acc)
    base = tuple((e, c % MOD) for e, c in zip(exps, coeff))
    poly = {0: 1}
    for _ in range(n):
        nxt = {}
        for e1, v1 in poly.items():
            for e2, v2 in base:
                e = e1 + e2
                nxt[e] = (nxt.get(e, 0) + v1 * v2) % MOD
        poly = {e: v for e, v in nxt.items() if v}
    return sum(v * v for v in poly.values()) % MOD


def m_f7_dense_pow(coeff, z, n):
    """Second independent F_7 evaluator: dense array binary exponentiation."""
    exps = [0]
    acc = 0
    for gap in z:
        acc += gap
        exps.append(acc)
    deg = exps[-1]
    base = [0] * (deg + 1)
    for e, c in zip(exps, coeff):
        base[e] = (base[e] + c) % MOD

    def dense_mul(a, b):
        res = [0] * (len(a) + len(b) - 1)
        for i, va in enumerate(a):
            if va:
                for j, vb in enumerate(b):
                    if vb:
                        res[i + j] = (res[i + j] + va * vb) % MOD
        return res

    res = [1]
    sq = base
    exp = n
    while exp > 0:
        if exp & 1:
            res = dense_mul(res, sq)
        exp >>= 1
        if exp:
            sq = dense_mul(sq, sq)
    return sum(v * v for v in res) % MOD


# ---- Section 1: Local descents and exact C.1 / C.2 / C.3 controls ----


def check_local_and_controls():
    # Mod-7 descent for norms -1, -2
    squares_mod7 = sorted({a * a % 7 for a in range(7)})
    equal("mod-7 squares", squares_mod7, [0, 1, 2, 4])
    for m in (1, 2):
        mod_zeros = [
            (x, z)
            for x, z in product(range(7), repeat=2)
            if (x * x + m * z * z) % 7 == 0
        ]
        equal(f"mod-7 norm -{m} conic", mod_zeros, [(0, 0)])
        h16 = [
            (x, y, z)
            for x, y, z in product(range(-16, 17), repeat=3)
            if x * x + m * z * z == 7 * y * y
        ]
        equal(f"height-16 norm -{m} conic", h16, [(0, 0, 0)])

    # Mod-8 / mod-4 descent for d=2 sublattice (negative sum of two squares: x^2+u^2+v^2 = 7*y^2)
    prim_mod8 = [
        (x, u, v, y)
        for x, u, v, y in product(range(8), repeat=4)
        if (x & 1 or u & 1 or v & 1 or y & 1)
        and (x * x + u * u + v * v - 7 * y * y) % 8 == 0
    ]
    equal("mod-8 primitive three-square conic", prim_mod8, [])
    h12_three = [
        (x, u, v, y)
        for x, u, v, y in product(range(-12, 13), repeat=4)
        if x * x + u * u + v * v == 7 * y * y
    ]
    equal("height-12 three-square conic", h12_three, [(0, 0, 0, 0)])

    odd13 = (1, 3, 5, 7, 9, 11, 13)

    # Known norm -1 positive control: Q(sqrt(34)), g = 5 + (3 + sqrt(34)) Y
    g_n1 = {0: (5, 0), 1: (3, 1)}
    equal("norm -1 ratio", norm_k(34, div_k(34, (3, 1), (5, 0))), Fraction(-1, 1))
    m_n1_conv = moments_by_convolution(34, g_n1, odd13)
    m_n1_norm = moments_by_norm_sum(34, g_n1, odd13)
    equal("norm -1 conv vs norm-sum", m_n1_conv, m_n1_norm)
    equal("norm -1 odd moments vanish", [m_n1_conv[n] for n in odd13], [0] * 7)

    # Symmetry invariance checks on norm -1 control (translation, dilation/reversal, scaling, conjugation, sign twist)
    g_n1_trans = {e + 7: v for e, v in g_n1.items()}
    g_n1_rev = {-3 * e: v for e, v in g_n1.items()}
    g_n1_conj = {e: conj_k(v) for e, v in g_n1.items()}
    g_n1_twist = {e: (v[0] * (-1) ** e, v[1] * (-1) ** e) for e, v in g_n1.items()}
    lam = (6, 1)  # norm 36 - 34 = 2
    g_n1_scale = {e: mul_k(34, lam, v) for e, v in g_n1.items()}
    base_even = moments_by_norm_sum(34, g_n1, (2, 4))
    for label, poly in [
        ("translation", g_n1_trans),
        ("negative dilation", g_n1_rev),
        ("conjugation", g_n1_conj),
        ("sign twist", g_n1_twist),
    ]:
        equal(f"symmetry {label}", moments_by_norm_sum(34, poly, (1, 2, 3, 4)),
              {1: 0, 2: base_even[2], 3: 0, 4: base_even[4]})
    scaled_even = moments_by_norm_sum(34, g_n1_scale, (1, 2, 3, 4))
    nu_lam = norm_k(34, lam)
    equal("symmetry field scaling", scaled_even,
          {1: 0, 2: nu_lam**2 * base_even[2], 3: 0, 4: nu_lam**4 * base_even[4]})

    # Known norm -2 positive control & naive 2-compression counterexample: Q(sqrt(3))
    g_n2 = {0: (1, 0), 1: (1, 1), 2: (2, 1)}
    ac_n2 = autocorr_k(3, g_n2)
    equal("norm -2 autocorrelation", ac_n2, {2: (2, 1), -2: (2, -1)})
    equal("norm -2 lags are 2 mod 4", sorted(ac_n2.keys()), [-2, 2])
    m_n2_conv = moments_by_convolution(3, g_n2, odd13)
    m_n2_norm = moments_by_norm_sum(3, g_n2, odd13)
    equal("norm -2 conv vs norm-sum", m_n2_conv, m_n2_norm)
    equal("norm -2 odd moments vanish", [m_n2_conv[n] for n in odd13], [0] * 7)
    # Q(sqrt(3)) has no rational norm -1 (mod 3: x^2 + z^2 = 0 mod 3 => x=z=0)
    mod3_n1 = [(x, z) for x, z in product(range(3), repeat=2) if (x * x + z * z) % 3 == 0]
    equal("Q(sqrt(3)) no norm -1 mod 3", mod3_n1, [(0, 0)])

    # C.2 odd-support vs odd-moments counterexample: Q(sqrt(2)) cubic control
    g_cub = {0: (1, 0), 1: (1, 0), 2: (-4, 3)}
    ac_cub = autocorr_k(2, g_cub)
    equal("cubic control has even lags", sorted(ac_cub.keys()), [-2, -1, 1, 2])
    m_cub_conv = moments_by_convolution(2, g_cub, odd13)
    m_cub_norm = moments_by_norm_sum(2, g_cub, odd13)
    equal("cubic control conv vs norm-sum", m_cub_conv, m_cub_norm)
    equal("cubic control odd moments vanish", [m_cub_conv[n] for n in odd13], [0] * 7)

    # C.2 vanishing at +-1 factorization control: g(Y) = (Y^2 - 1)(1 + (1+sqrt(2)) Y)
    g1_factor = {0: (1, 0), 1: (1, 1)}
    g_van = poly_mul_k(2, {0: (-1, 0), 2: (1, 0)}, g1_factor)
    ac_van = autocorr_k(2, g_van)
    equal("C.2 vanishing example has odd lags only", all(e % 2 != 0 for e in ac_van), True)
    ac_y2m1 = autocorr_k(2, {0: (-1, 0), 2: (1, 0)})
    equal("autocorr of Y^2-1 is even", ac_y2m1, {-2: (-1, 0), 0: (2, 0), 2: (-1, 0)})
    g1_at_1 = (g1_factor[0][0] + g1_factor[1][0], g1_factor[0][1] + g1_factor[1][1])
    g1_at_m1 = (g1_factor[0][0] - g1_factor[1][0], g1_factor[0][1] - g1_factor[1][1])
    equal("C.2 reduced ratio has norm -1", norm_k(2, div_k(2, g1_at_m1, g1_at_1)), Fraction(-1, 1))

    # Nonvanishing reciprocal 4-term control: Q(sqrt(2))
    g_rec = {0: (1, 0), 1: (1, 1), 2: (1, 1), 3: (1, 0)}
    m_rec_conv = moments_by_convolution(2, g_rec, (1, 2, 3, 4, 5))
    m_rec_norm = moments_by_norm_sum(2, g_rec, (1, 2, 3, 4, 5))
    equal("reciprocal 4-term conv vs norm-sum", m_rec_conv, m_rec_norm)
    equal("reciprocal 4-term moments", [m_rec_conv[n] for n in (1, 2, 3, 4, 5)],
          [0, 12, 36, 428, 2400])

    # Previously missed signed four-step Sidon resonance control
    p_sidon = {10: 5, -10: 5, 1: 3, -1: -3, 3: 4, -3: -4}
    m_sidon = moments_direct_int_laurent(p_sidon, (2, 4))
    equal("Sidon signed resonance moments", (m_sidon[2], m_sidon[4]), (0, -6636))
    uncorrected_pred = -6 * (5**4 + 3**4 + 4**4)
    equal("Sidon discrepancy from 1+1+1-3=0", m_sidon[4] - uncorrected_pred, -8 * 3**3 * 4)

    return [
        "local: mod-7 squares 0,1,2,4 exclude norms -1,-2 (height 16); mod-8 excludes x^2+u^2+v^2=7y^2 (height 12)",
        "controls: norm -1 (sqrt34) and norm -2 (sqrt3, 2-compressed odd lags) vanish at odd orders 1..13",
        "controls: cubic (sqrt2) has lags -2,-1,1,2 yet odd moments 1..13 vanish; C.2 (Y^2-1) cancellation verified",
        "controls: reciprocal 4-term (sqrt2) moments 1..5 are 0,12,36,428,2400; Sidon CT2=0 CT4=-6636",
    ]


# ---- Section 2: sqrt(7)-valuation reduction, k <= 2, and k = 3 all-gaps obstruction ----


def check_k123():
    # Scaling by sqrt(7) invariance check on a negative-valuation polynomial
    # Take g = sqrt(7)^(-1) * g_12 where g_12 has min valuation 0
    g_12 = {0: (3, 3), 1: (9, 0), 3: (-1, -2)}
    g_scaled = {e: div_k(7, v, (0, 1)) for e, v in g_12.items()}
    m_base = moments_by_convolution(7, g_12, (1, 3, 5))
    m_base_ns = moments_by_norm_sum(7, g_12, (1, 3, 5))
    equal("k=3 1:2 conv vs norm-sum", m_base, m_base_ns)
    equal("k=3 1:2 exact rational zeros at 1,3 and nonzero at 5",
          (m_base[1], m_base[3], m_base[5], m_base[5] % 7),
          (0, 0, -44768589840, 5))
    m_sc = moments_by_norm_sum(7, g_scaled, (1, 3, 5))
    for n in (1, 3, 5):
        equal(f"sqrt(7) scaling power {n}", m_sc[n], Fraction(m_base[n], (-7) ** n))

    # k = 1, 2 impossibility mod 7
    sq = (1, 2, 4)
    equal("k=1 square sums mod 7", [s for s in sq if s % 7 == 0], [])
    equal("k=2 square sums mod 7", [(a, b) for a, b in product(sq, repeat=2) if (a + b) % 7 == 0], [])

    # k = 3 complete all-gaps obstruction mod 7
    ms3 = sorted({tuple(sorted(s)) for s in product(sq, repeat=3) if sum(s) % 7 == 0})
    equal("k=3 unique square multiset", ms3, [(1, 2, 4)])
    all_c3 = [c for c in product(range(1, 7), repeat=3) if sum(x * x for x in c) % 7 == 0]
    equal("k=3 valid coefficient count", len(all_c3), 48)

    comps3_3, _, mns3_3, rel3_3 = build_relation_table(3, 3)
    comps3_5, _, mns3_5, rel3_5 = build_relation_table(3, 5)
    R3_3 = set(rel3_3.keys())
    R3_5 = set(rel3_5.keys())
    equal("k=3 R3 subset of R5", R3_3.issubset(R3_5), True)
    R3_all = sorted(R3_3 | R3_5)
    equal("k=3 relation key counts", (len(R3_3), len(R3_5), len(R3_all)), (3, 9, 9))

    # Rank 0 witness for k=3: z=(1, 7) satisfies no r in R3_all
    z3_r0 = (1, 7)
    equal("k=3 rank-0 witness active set", [r for r in R3_all if r[0] * z3_r0[0] + r[1] * z3_r0[1] == 0], [])
    r0_surv3 = 0
    r1_surv3_rays = set()
    r1_surv3_cnt = 0
    r1_surv35_cnt = 0
    for coeff in all_c3:
        d3, w3 = eval_relation_weights(comps3_3, mns3_3, rel3_3, coeff)
        d5, w5 = eval_relation_weights(comps3_5, mns3_5, rel3_5, coeff)
        equal("k=3 rank-0 direct cross-check n=3", d3, m_f7_sparse_direct(coeff, z3_r0, 3))
        equal("k=3 rank-0 direct cross-check n=5", d5, m_f7_sparse_direct(coeff, z3_r0, 5))
        if d3 == 0:
            r0_surv3 += 1
        for r in R3_all:
            z = (-r[1], r[0])  # primitive positive ray orthogonal to r (since r[0]>0, r[1]<0)
            m3 = (d3 + w3.get(r, 0)) % MOD
            m5 = (d5 + w5.get(r, 0)) % MOD
            equal("k=3 rank-1 direct cross-check n=3", m3, m_f7_sparse_direct(coeff, z, 3))
            equal("k=3 rank-1 direct cross-check n=5", m5, m_f7_sparse_direct(coeff, z, 5))
            if m3 == 0:
                r1_surv3_cnt += 1
                r1_surv3_rays.add(z)
                if m5 == 0:
                    r1_surv35_cnt += 1

    equal("k=3 rank-0 survivors at n=3", r0_surv3, 0)
    equal("k=3 rank-1 n=3 survivors are strictly 1:2 and 2:1", sorted(r1_surv3_rays), [(1, 2), (2, 1)])
    equal("k=3 rank-1 n=3 survivor count", r1_surv3_cnt, 24)
    equal("k=3 rank-1 n=3&5 survivor count", r1_surv35_cnt, 0)

    return [
        "k<=2: impossible at order 1 mod 7 (0 solutions in {1,2,4})",
        "k=3: unique square multiset (1,2,4), 48 coeffs, |R3|=3, |R5|=9, rank-0 0/48 at n=3, rank-1 24/432 at n=3 (rays (1,2),(2,1)) -> 0/432 at n=5",
        "k=3 1:2 Q(sqrt7) witness: (3+3s7)+9Y+(-1-2s7)Y^3 has [Y^0]A=0, [Y^0]A^3=0, [Y^0]A^5=-44768589840 (5 mod 7)",
    ]


# ---- Section 3: Frozen budget k = 4 complete all-gaps obstruction ----


def canonical_k4_coeffs():
    out = []
    for s1, s2, s3 in product((1, 6), repeat=3):
        out.append((2, s1, s2, s3))
    for s1 in (2, 5):
        for s2, s3 in product((1, 6), repeat=2):
            out.append((1, s1, s2, s3))
    return out


def verify_k4_orbit_completeness(reps):
    all_valid = {
        c for c in product(range(1, 7), repeat=4) if sum(x * x for x in c) % MOD == 0
    }
    equal("k=4 total valid F7* tuples", len(all_valid), 192)
    covered = set()
    for rep in reps:
        orbit = set()
        for lam in range(1, 7):
            scaled = tuple((lam * x) % MOD for x in rep)
            orbit.add(scaled)
            orbit.add(scaled[::-1])
        equal("k=4 free orbit size", len(orbit), 12)
        equal("k=4 disjoint orbits", len(covered & orbit), 0)
        covered |= orbit
    equal("k=4 orbits partition all 192 tuples", covered, all_valid)
    return len(all_valid)


def find_rank1_witness(r, all_rels):
    a, b, c = r
    for p1 in range(1, 35):
        for p2 in range(1, 35):
            if c != 0:
                num = -(a * p1 + b * p2)
                if num != 0 and num % c == 0:
                    p3 = num // c
                    if p3 > 0:
                        z = (p1, p2, p3)
                        if all((q == r) == (q[0] * z[0] + q[1] * z[1] + q[2] * z[2] == 0) for q in all_rels):
                            return z
            elif b != 0:
                z = (-b, a, p1 + 35 * p2)
                if all((q == r) == (q[0] * z[0] + q[1] * z[1] + q[2] * z[2] == 0) for q in all_rels):
                    return z
    raise VerificationError(f"no rank-1 witness found for {r}")


def build_positive_cross_rays(rel_list):
    rays = set()
    for i in range(len(rel_list)):
        a1, a2, a3 = rel_list[i]
        for j in range(i + 1, len(rel_list)):
            b1, b2, b3 = rel_list[j]
            cx = a2 * b3 - a3 * b2
            cy = a3 * b1 - a1 * b3
            cz = a1 * b2 - a2 * b1
            if cx > 0 and cy > 0 and cz > 0:
                g = gcd(cx, gcd(cy, cz))
                rays.add((cx // g, cy // g, cz // g))
            elif cx < 0 and cy < 0 and cz < 0:
                cx, cy, cz = -cx, -cy, -cz
                g = gcd(cx, gcd(cy, cz))
                rays.add((cx // g, cy // g, cz // g))
    return sorted(rays)


def run_k4_obstruction(reps=None, x_fn=x_vector, use_r5=True, drop_zero_weights=False, max_order=13):
    if reps is None:
        reps = canonical_k4_coeffs()
    verify_k4_orbit_completeness(reps)

    comps3, _, mns3, rel3 = build_relation_table(4, 3, x_fn=x_fn)
    comps5, _, mns5, rel5 = build_relation_table(4, 5, x_fn=x_fn)
    equal("k=4 composition counts", (len(comps3), len(comps5)), (20, 56))
    R3 = set(rel3.keys())
    R5 = set(rel5.keys())
    if use_r5:
        R_union = sorted(R3 | R5)
    else:
        R_union = sorted(R3)

    # Precompute weights for all reps
    weights3 = {c: eval_relation_weights(comps3, mns3, rel3, c) for c in reps}
    weights5 = {c: eval_relation_weights(comps5, mns5, rel5, c) for c in reps}

    zero_w3_all = sorted(r for r in R3 if all(weights3[c][1][r] == 0 for c in reps))
    zero_w5_all = sorted(r for r in R5 if all(weights5[c][1][r] == 0 for c in reps))

    if drop_zero_weights:
        R_active = sorted(
            r for r in R_union
            if not ((r not in R3 or r in zero_w3_all) and (r not in R5 or r in zero_w5_all))
        )
    else:
        R_active = R_union

    equal("k=4 relation key counts", (len(R3), len(R5), len(R_active)), (20, 95, 95))
    equal("k=4 R3 subset of R5", R3.issubset(R5), True)
    equal("k=4 zero-weight-all keys preserved", (zero_w3_all, zero_w5_all),
          ([(1, 0, -1)], [(1, 0, -2), (1, 2, -2)]))

    # Rank 0: test each coeff directly + cross-check with concrete rank-0 witness
    z_r0 = (1, 7, 53)
    equal("k=4 rank-0 witness active set",
          [r for r in R_active if r[0] * z_r0[0] + r[1] * z_r0[1] + r[2] * z_r0[2] == 0], [])
    r0_surv3 = 0
    r0_surv35 = 0
    for c in reps:
        d3 = weights3[c][0]
        d5 = weights5[c][0]
        equal("k=4 rank-0 direct cross-check n=3", d3, m_f7_sparse_direct(c, z_r0, 3))
        equal("k=4 rank-0 direct cross-check n=5", d5, m_f7_sparse_direct(c, z_r0, 5))
        equal("k=4 rank-0 D3=2, D5=6", (d3, d5), (2, 6))
        if d3 == 0:
            r0_surv3 += 1
            if d5 == 0:
                r0_surv35 += 1
    equal("k=4 rank-0 survivors", (r0_surv3, r0_surv35), (0, 0))

    # Rank 1: test all 16 x 95 = 1520 pairs directly + cross-check with concrete rank-1 witness for every r
    r1_witnesses = {r: find_rank1_witness(r, R_active) for r in R_active}
    r1_surv3 = 0
    r1_surv35 = 0
    for c in reps:
        d3, w3 = weights3[c]
        d5, w5 = weights5[c]
        for r in R_active:
            m3 = (d3 + w3.get(r, 0)) % MOD
            m5 = (d5 + w5.get(r, 0)) % MOD
            z = r1_witnesses[r]
            equal("k=4 rank-1 direct cross-check n=3", m3, m_f7_sparse_direct(c, z, 3))
            equal("k=4 rank-1 direct cross-check n=5", m5, m_f7_sparse_direct(c, z, 5))
            if m3 == 0:
                r1_surv3 += 1
                if m5 == 0:
                    r1_surv35 += 1
    equal("k=4 rank-1 survivors", (r1_surv3, r1_surv35), (40, 0))

    # Rank 2: primitive positive cross products
    rays = build_positive_cross_rays(R_active)
    equal("k=4 rank-2 primitive positive rays", len(rays), 663)

    # Precompute active relation lists for each ray (speed + clarity)
    ray_active3 = {
        z: [r for r in R3 if r[0] * z[0] + r[1] * z[1] + r[2] * z[2] == 0]
        for z in rays
    }
    ray_active5 = {
        z: [r for r in R5 if r[0] * z[0] + r[1] * z[1] + r[2] * z[2] == 0]
        for z in rays
    }

    # Evaluate all 16 x 663 = 10,608 pairs via relation tables AND independent direct expansion
    surv35 = []
    for c in reps:
        d3, w3 = weights3[c]
        d5, w5 = weights5[c]
        for z in rays:
            m3 = (d3 + sum(w3[r] for r in ray_active3[z])) % MOD
            m5 = (d5 + sum(w5[r] for r in ray_active5[z])) % MOD
            equal("k=4 rank-2 direct cross-check n=3", m3, m_f7_sparse_direct(c, z, 3))
            equal("k=4 rank-2 direct cross-check n=5", m5, m_f7_sparse_direct(c, z, 5))
            if m3 == 0 and m5 == 0:
                surv35.append((c, z))
    equal("k=4 survivors after 3&5", len(surv35), 66)

    # Verify Frobenius M_7 = M_1 = 0 on all 66 survivors (both sparse direct and dense pow)
    for c, z in surv35:
        m7_s = m_f7_sparse_direct(c, z, 7)
        m7_d = m_f7_dense_pow(c, z, 7)
        equal("Frobenius M_7=0", (m7_s, m7_d), (0, 0))

    # Cascade through orders 9, 11, 13 using BOTH independent F_7 evaluators
    surv9 = []
    for c, z in surv35:
        v_s = m_f7_sparse_direct(c, z, 9)
        v_d = m_f7_dense_pow(c, z, 9)
        equal("k=4 order-9 sparse vs dense", v_s, v_d)
        if v_s == 0:
            surv9.append((c, z))
    equal("k=4 survivors after 9", len(surv9), 30)

    surv11 = []
    for c, z in surv9:
        v_s = m_f7_sparse_direct(c, z, 11)
        v_d = m_f7_dense_pow(c, z, 11)
        equal("k=4 order-11 sparse vs dense", v_s, v_d)
        if v_s == 0:
            surv11.append((c, z))
    equal("k=4 survivors after 11", len(surv11), 8)

    if max_order < 13:
        equal("k=4 zero survivors at truncated order", len(surv11), 0)

    surv13 = []
    m13_values = []
    for c, z in surv11:
        v_s = m_f7_sparse_direct(c, z, 13)
        v_d = m_f7_dense_pow(c, z, 13)
        equal("k=4 order-13 sparse vs dense", v_s, v_d)
        m13_values.append((c, z, v_s))
        if v_s == 0:
            surv13.append((c, z))
    equal("k=4 survivors after 13", len(surv13), 0)

    # Verify exact Q(sqrt(7)) lifts of order-11 survivor c=(1,2,6,6), z=(1,1,2)
    # 4-term lift: g_*(Y) = 1 + 2Y - Y^2 + (-1 + sqrt(7)) Y^4
    g4_lift = {0: (1, 0), 1: (2, 0), 2: (-1, 0), 4: (-1, 1)}
    m4_conv = moments_by_convolution(7, g4_lift, (1, 3, 5))
    m4_norm = moments_by_norm_sum(7, g4_lift, (1, 3, 5, 7, 9, 11, 13))
    for n in (1, 3, 5):
        equal(f"k=4 lift conv vs norm-sum n={n}", m4_conv[n], m4_norm[n])
    equal("k=4 lift exact [Y^0]A=0 and mod-7 congruence",
          (m4_norm[1], [m4_norm[n] % 7 for n in (1, 3, 5, 7, 9, 11, 13)], m4_norm[13]),
          (0, [0, 0, 0, 0, 0, 0, 4], 44496683462088))

    # 5-term lift with higher-valuation 5th term 7*Y^5 (still 4 minimum-valuation terms!)
    g5_lift = {0: (1, 0), 1: (2, 0), 2: (-1, 2), 4: (-1, 2), 5: (7, 0)}
    m5_conv = moments_by_convolution(7, g5_lift, (1, 3))
    m5_norm = moments_by_norm_sum(7, g5_lift, (1, 3, 5, 7, 9, 11, 13))
    for n in (1, 3):
        equal(f"k=4 5-term lift conv vs norm-sum n={n}", m5_conv[n], m5_norm[n])
    equal("k=4 5-term higher-valuation lift matches mod-7 reduction",
          (m5_norm[1], [m5_norm[n] % 7 for n in (1, 3, 5, 7, 9, 11, 13)]),
          (0, [0, 0, 0, 0, 0, 0, 4]))

    order11_summary = ",".join(
        f"{''.join(map(str, c))}@{z[0]}:{z[1]}:{z[2]}=>{v}"
        for c, z, v in m13_values
    )
    return [
        "k=4 coeffs: 3 square multisets, 192 valid F7* tuples, 16 canonical orbits of size 12",
        "k=4 arrangement: |C4(3)|=20, |C4(5)|=56, |R3|=20, |R5|=95, |R3 u R5|=95 (zero weights kept)",
        "k=4 rank 0: 0/16 at n=3 (D3=2, D5=6); rank 1: 40/1520 at n=3 -> 0/1520 at n=3&5 (95/95 concrete witnesses)",
        "k=4 rank 2: 663 primitive positive rays (10608 direct cross-checks); survivors 66,30,8,0 after 3&5,9,11,13",
        f"k=4 order-11 survivors M13: {order11_summary}",
        "k=4 Q(sqrt7) lifts: 4-term g_* and 5-term higher-val g_5 both satisfy [Y^0]A=0, mod7=[0,0,0,0,0,0,4] at 1,3,5,7,9,11,13",
    ]


# ---- Section 4: Fail-closed corruption / mutation tests (--self-test) ----


def reject(label, fn):
    try:
        fn()
    except VerificationError as err:
        actual_label = str(err).split(":")[0]
        equal("mutation failed at intended check", actual_label, label)
        return
    raise VerificationError(f"mutation was accepted: {label}")


def self_test():
    g_n2 = {0: (1, 0), 1: (1, 1), 2: (2, 1)}
    expected_n2 = {2: (2, 1), -2: (2, -1)}

    # 1. Reversal without conjugation
    reject("reversal only", lambda: equal(
        "reversal only", poly_mul_k(3, g_n2, {-e: v for e, v in g_n2.items()}), expected_n2))

    # 2. Conjugation without reversal
    reject("conjugation only", lambda: equal(
        "conjugation only", poly_mul_k(3, g_n2, {e: conj_k(v) for e, v in g_n2.items()}), expected_n2))

    # 3. Odd support substituted for odd moments (Dispatch D required control)
    ac_cub = autocorr_k(2, {0: (1, 0), 1: (1, 0), 2: (-4, 3)})
    reject("odd support substituted for odd moments", lambda: equal(
        "odd support substituted for odd moments", all(e % 2 != 0 for e in ac_cub), True))

    # 4. Naive 2-compression asserting Q(sqrt(3)) represents norm -1
    reject("naive 2-compression norm -1", lambda: equal(
        "naive 2-compression norm -1",
        any((x * x + z * z) % 3 == 0 and (x, z) != (0, 0) for x, z in product(range(3), repeat=2)),
        True))

    # 5. Uncorrected Sidon quartic formula
    p_sidon = {10: 5, -10: 5, 1: 3, -1: -3, 3: 4, -3: -4}
    reject("Sidon uncorrected formula", lambda: equal(
        "Sidon uncorrected formula",
        moments_direct_int_laurent(p_sidon, (4,))[4],
        -6 * (5**4 + 3**4 + 4**4)))

    # 6. Wrong local exclusion (norm -3 IS a square mod 7: 2^2 - 7*1^2 = -3)
    reject("wrong local exclusion", lambda: equal(
        "wrong local exclusion",
        [(x, z) for x, z in product(range(7), repeat=2) if (x * x + 3 * z * z) % 7 == 0],
        [(0, 0)]))

    # 7. Incomplete coefficient normalization (omitting (1, +-2, +-1, +-1))
    half_reps = [(2, s1, s2, s3) for s1, s2, s3 in product((1, 6), repeat=3)]
    reject("k=4 orbits partition all 192 tuples", lambda: verify_k4_orbit_completeness(half_reps))

    # 8. Corrupted composition vector formula x_i = (i_1, i_2, i_3)
    bad_x = lambda k, n, comp: (comp[1], comp[2], comp[3])
    reject("k=4 relation key counts", lambda: run_k4_obstruction(x_fn=bad_x))

    # 9. Direct-expansion cross-check mismatch (corrupted relation weight vs direct F_7 expansion)
    comps3, _, mns3, rel3 = build_relation_table(4, 3)
    d3_bad, w3_bad = eval_relation_weights(comps3, mns3, rel3, (1, 2, 6, 6))
    z_test = (1, 1, 2)
    m3_corrupt = (d3_bad + 1 + sum(val for r, val in w3_bad.items()
                                   if r[0] * z_test[0] + r[1] * z_test[1] + r[2] * z_test[2] == 0)) % MOD
    reject("corrupted relation weight vs direct", lambda: equal(
        "corrupted relation weight vs direct", m3_corrupt, m_f7_sparse_direct((1, 2, 6, 6), z_test, 3)))

    # 10. Dropped relation keys (using R3 only OR dropping zero-weight keys)
    reject("k=4 relation key counts", lambda: run_k4_obstruction(use_r5=False))
    reject("k=4 relation key counts", lambda: run_k4_obstruction(drop_zero_weights=True))

    # 11. Truncated order budget (stopping at order 11 leaves 8 survivors)
    reject("k=4 zero survivors at truncated order", lambda: run_k4_obstruction(max_order=11))

    return "self-test: 12 mutations rejected"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    options = parser.parse_args()
    try:
        lines = check_local_and_controls() + check_k123() + run_k4_obstruction()
        if options.self_test:
            lines.append(self_test())
    except VerificationError as error:
        parser.exit(1, f"verification failed: {error}\n")
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
