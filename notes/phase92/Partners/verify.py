"""Exact zero-float finite verifier for Phase 92 Package B (coupled continuing partners).

Standard library only; zero floating-point operations and zero assert statements.
"""

import sys
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import comb, isqrt


THREE = (3, 1, 0, 1)
FIVE = (5, 1, 0, 1)
SCALED_FIVE = (5, -1, 0, -1)
SCALED_THREE = (3, 3, 0, 3)
REFLECTED_THREE = (3, -1, 0, 1)
COALESCING_THREE = (3, 1, 1, 1)
SAME_COSET_ELEVEN = (3, 1, 0, 11)


def check(ok, label):
    if not ok:
        raise ValueError(label)


def reject(label, operation, *args):
    try:
        operation(*args)
    except ValueError as error:
        check(error.args == (label,), ("wrong rejection", error))
        return
    raise ValueError(("accepted corruption", label))


def valuation2(n):
    check(n != 0, "zero valuation")
    return (n & -n).bit_length() - 1


def words(size):
    return product((0, 1), repeat=size)


def low(bits):
    return sum(b << i for i, b in enumerate(bits))


def direct(state, bits, tail=0):
    a, c, offset, slope = state
    y = offset + slope * (low(bits) + (tail << len(bits)))
    out = []
    for _ in bits:
        e = y & 1
        out.append(e)
        y = (a * y + c) // 2 if e else y // 2
    return tuple(out), y


def run(state, bits, inverse=False):
    a, c, offset, slope = state
    check((a & 1) == 1 and (c & 1) == 1, "odd parameters")
    check((slope & 1) == 1, "unit slope")
    out = []
    for x in bits:
        b = x ^ (offset & 1) if inverse else x
        y = offset + slope * b
        e = y & 1
        out.append(b if inverse else e)
        offset = ((a if e else 1) * y + (c if e else 0)) // 2
        slope *= a if e else 1
    return tuple(out), (a, c, offset, slope)


def qvalue(a, c, parity):
    q = 1 << len(parity)
    places = [i for i, bit in enumerate(parity) if bit]
    return (-c * sum((1 << i) * pow(a, -j - 1, q) for j, i in enumerate(places))) % q


def certify_coupled_cut(s1, s2, bits, e1, e2, f1, f2):
    check(f1[:2] == s1[:2] and f2[:2] == s2[:2], "parameters")
    rec1, end1 = direct(s1, bits)
    rec2, end2 = direct(s2, bits)
    check(rec1 == e1 and rec2 == e2, "record")
    check(f1[3] == s1[3] * (s1[0] ** sum(e1)), "slope")
    check(f2[3] == s2[3] * (s2[0] ** sum(e2)), "slope")
    check(end1 == f1[2] and end2 == f2[2], "lift")
    for tail in (-3, 2):
        r1, t1 = direct(s1, bits, tail)
        r2, t2 = direct(s2, bits, tail)
        check(r1 == e1 and r2 == e2, "record")
        check(t1 == f1[2] + f1[3] * tail and t2 == f2[2] + f2[3] * tail, "lift")
    q = 1 << len(bits)
    qv1 = qvalue(s1[0], s1[1], e1)
    qv2 = qvalue(s2[0], s2[1], e2)
    xb = low(bits)
    check(qv1 == (s1[2] + s1[3] * xb) % q, "inverse sum")
    check(qv2 == (s2[2] + s2[3] * xb) % q, "inverse sum")
    lhs = (s2[3] * qv1 - s1[3] * qv2) % q
    rhs = (s2[3] * s1[2] - s1[3] * s2[2]) % q
    check(lhs == rhs, "partner coupling")
    check(run(s1, e1, True) == (bits, f1), "inverse")
    check(run(s2, e2, True) == (bits, f2), "inverse")
    s1_mod = (s1[0], s1[1], s1[2] % q, s1[3] % q)
    s2_mod = (s2[0], s2[1], s2[2] % q, s2[3] % q)
    check(run(s1_mod, bits)[0] == e1 and run(s2_mod, bits)[0] == e2, "precision")


def check_coupled_cuts():
    # Verify unequal odd-step counts on B = 10 at (3,1,0,1) & (5,1,0,1)
    e3_10, f3_10 = run(THREE, (1, 0))
    e5_10, f5_10 = run(FIVE, (1, 0))
    check(e3_10 == (1, 0) and e5_10 == (1, 1), "unequal parities on 10")
    check((sum(e3_10), sum(e5_10)) == (1, 2), "unequal odd-step counts")
    check(f3_10[2:] == (1, 3) and f5_10[2:] == (8, 25), "two-step states on 10")

    pairs = (
        (THREE, FIVE),
        ((3, 1, -7, 5), (5, -3, 11, -3)),
        (THREE, REFLECTED_THREE),
    )
    cuts = 0
    flips = 0
    unequal_j = 0
    for s1, s2 in pairs:
        for r in range(1, 7):
            q = 1 << r
            for bits in words(r):
                e1, f1 = run(s1, bits)
                e2, f2 = run(s2, bits)
                certify_coupled_cut(s1, s2, bits, e1, e2, f1, f2)
                cuts += 1
                if sum(e1) != sum(e2):
                    unequal_j += 1
                # Instantaneous parity XOR identity along the trajectory
                c1_cur, m1_cur = s1[2], s1[3]
                c2_cur, m2_cur = s2[2], s2[3]
                for i, b in enumerate(bits):
                    check((e1[i] ^ e2[i]) == ((c1_cur & 1) ^ (c2_cur & 1)), "xor intercept")
                    c1_cur = ((s1[0] if e1[i] else 1) * (c1_cur + m1_cur * b) + (s1[1] if e1[i] else 0)) // 2
                    m1_cur *= s1[0] if e1[i] else 1
                    c2_cur = ((s2[0] if e2[i] else 1) * (c2_cur + m2_cur * b) + (s2[1] if e2[i] else 0)) // 2
                    m2_cur *= s2[0] if e2[i] else 1
                # Coordinated flip at site 0 in all 3 sampling directions R in {B, E1, E2}
                for mode in (0, 1, 2):
                    if mode == 0:
                        b_p = (1 - bits[0],) + bits[1:]
                        e1_p = run(s1, b_p)[0]
                        e2_p = run(s2, b_p)[0]
                    elif mode == 1:
                        e1_p = (1 - e1[0],) + e1[1:]
                        b_p = run(s1, e1_p, True)[0]
                        e2_p = run(s2, b_p)[0]
                    else:
                        e2_p = (1 - e2[0],) + e2[1:]
                        b_p = run(s2, e2_p, True)[0]
                        e1_p = run(s1, b_p)[0]
                    db = (low(b_p) - low(bits)) % q
                    check((db & 1) == 1, "unit flip delta")
                    inv_db = pow(db, -1, q)
                    dq1 = (qvalue(s1[0], s1[1], e1_p) - qvalue(s1[0], s1[1], e1)) % q
                    dq2 = (qvalue(s2[0], s2[1], e2_p) - qvalue(s2[0], s2[1], e2)) % q
                    u1 = (dq1 * inv_db) % q
                    u2 = (dq2 * inv_db) % q
                    check(u1 == (s1[3] % q) and u2 == (s2[3] % q), "two-slope recovery")
                    v1 = (qvalue(s1[0], s1[1], e1) - u1 * low(bits)) % q
                    v2 = (qvalue(s2[0], s2[1], e2) - u2 * low(bits)) % q
                    check(v1 == (s1[2] % q) and v2 == (s2[2] % q), "two-intercept recovery")
                    rel = (dq2 * pow(dq1, -1, q)) % q
                    check(rel == (u2 * pow(u1, -1, q)) % q, "relative slope")
                    flips += 1
                    # Verify a second flip at last bit gives 0 additional info beyond (v1, u1, v2, u2)
                    if mode == 0 and r >= 2:
                        b_pp = bits[:-1] + (1 - bits[-1],)
                        pred1 = run((s1[0], s1[1], v1, u1), b_pp)[0]
                        pred2 = run((s2[0], s2[1], v2, u2), b_pp)[0]
                        check(pred1 == run(s1, b_pp)[0] and pred2 == run(s2, b_pp)[0], "second flip redundant")

    b_test = (1, 0, 1)
    e1_t, f1_t = run(THREE, b_test)
    e2_t, f2_t = run(FIVE, b_test)
    reject("odd parameters", run, (2, 1, 0, 1), b_test)
    reject("unit slope", run, (3, 1, 0, 2), b_test)
    reject("record", certify_coupled_cut, THREE, FIVE, b_test, (1 - e1_t[0],) + e1_t[1:], e2_t, f1_t, f2_t)
    reject("lift", certify_coupled_cut, THREE, FIVE, b_test, e1_t, e2_t, f1_t[:2] + (f1_t[2] + 1, f1_t[3]), f2_t)
    reject("slope", certify_coupled_cut, THREE, FIVE, b_test, e1_t, e2_t, f1_t, f2_t[:3] + (f2_t[3] + 2,))
    print(f"coupled_cuts={cuts} unequal_J={unequal_j} flips_3dir={flips} corrupt_cuts=5 rejected")


def certify_state_det(a1, c1, a2, c2, state, k):
    c0_1, m1, c0_2, m2 = state
    pts = []
    for w in words(k):
        j1 = sum(run((a1, c1, c0_1, m1), w)[0])
        j2 = sum(run((a2, c2, c0_2, m2), w)[0])
        pts.append((j1, j2))
    # Check midpoint convexity identity on prefix length k-1
    half = 1 << (k - 1)
    for idx in range(half):
        w_pref = tuple((idx >> i) & 1 for i in range(k - 1))
        j1_p = sum(run((a1, c1, c0_1, m1), w_pref)[0])
        j2_p = sum(run((a2, c2, c0_2, m2), w_pref)[0])
        p_even = run((a1, c1, c0_1, m1), w_pref + (0,))[0], run((a2, c2, c0_2, m2), w_pref + (0,))[0]
        p_odd = run((a1, c1, c0_1, m1), w_pref + (1,))[0], run((a2, c2, c0_2, m2), w_pref + (1,))[0]
        check(sum(p_even[0]) + sum(p_odd[0]) == 2 * j1_p + 1, "midpoint1")
        check(sum(p_even[1]) + sum(p_odd[1]) == 2 * j2_p + 1, "midpoint2")
    uniq = sorted(set(pts))
    p0 = uniq[0]
    vecs = [(p[0] - p0[0], p[1] - p0[1]) for p in uniq[1:]]
    dets = [abs(v1[0] * v2[1] - v1[1] * v2[0]) for v1, v2 in combinations(vecs, 2)
            if v1[0] * v2[1] != v1[1] * v2[0]]
    check(bool(dets), "collinear state")
    return min(dets), min(valuation2(d) for d in dets)


def check_determinant_certificates():
    # Primary pair (3,1) vs (5,1) at k = 3 across all 1024 states mod 8 (Lemma 2.3 & Theorem 2.8)
    k = 3
    q = 1 << k
    units = tuple(range(1, q, 2))
    all_w3 = tuple(words(k))
    rec3_1 = {(c0, m): [run((3, 1, c0, m), w)[0] for w in all_w3] for c0 in range(q) for m in units}
    rec3_2 = {(c0, m): [run((5, 1, c0, m), w)[0] for w in all_w3] for c0 in range(q) for m in units}
    hist_35 = Counter()
    max_v2_35 = 0
    min_off_words = 8
    min_on_words = 8
    min_fair_off = Fraction(1, 1)
    max_fair_off = Fraction(0, 1)
    for r1_list in rec3_1.values():
        l1 = [sum(e) for e in r1_list]
        for r2_list in rec3_2.values():
            l2 = [sum(e) for e in r2_list]
            uniq = sorted(set(zip(l1, l2)))
            p0 = uniq[0]
            vecs = [(p[0] - p0[0], p[1] - p0[1]) for p in uniq[1:]]
            dets = [abs(u[0] * v[1] - u[1] * v[0]) for u, v in combinations(vecs, 2)
                    if u[0] * v[1] != u[1] * v[0]]
            check(bool(dets), "collinear (3,1)x(5,1)")
            md = min(dets)
            mv = min(valuation2(d) for d in dets)
            hist_35[md] += 1
            if mv > max_v2_35:
                max_v2_35 = mv
            # Check Theorem 2.8 3-step off-diagonal word and bit bounds (independent of 3rd bit w_2)
            off_counts = [sum(a ^ b for a, b in zip(e1, e2)) for e1, e2 in zip(r1_list, r2_list)]
            for pref_idx in range(4):
                check(off_counts[2 * pref_idx] == off_counts[2 * pref_idx + 1], "w2 independence")
            off_w = sum(1 for d_off in off_counts if d_off > 0)
            on_w = sum(1 for d_off in off_counts if d_off < 3)
            if off_w < min_off_words:
                min_off_words = off_w
            if on_w < min_on_words:
                min_on_words = on_w
            rate = Fraction(sum(off_counts), 24)
            if rate < min_fair_off:
                min_fair_off = rate
            if rate > max_fair_off:
                max_fair_off = rate
    check(hist_35 == Counter({1: 896, 2: 128}) and max_v2_35 == 1, "Lemma 2.3 histogram")
    check(min_off_words == 2 and min_on_words == 2, "Theorem 2.8 witness word counts")
    check(min_fair_off == Fraction(1, 12) and max_fair_off == Fraction(11, 12), "Theorem 2.8 fair off-diag range")

    # Proposition 2.4(2) non-multiplicativity witnesses:
    # (a) Fair input at (0,1,0,1), r=4 (M=4), freq (1,1): E[Z_2] == 0 at n=6 while E[Z_3] == (1+3i)/128 != 0 at n=9
    z_moments = {}
    for n in (3, 6, 9):
        re_num = 0
        im_num = 0
        for x in range(1 << n):
            bits = tuple((x >> i) & 1 for i in range(n))
            res = (sum(run(THREE, bits)[0]) + sum(run(FIVE, bits)[0])) & 3
            if res == 0:
                re_num += 1
            elif res == 1:
                im_num += 1
            elif res == 2:
                re_num -= 1
            else:
                im_num -= 1
        den = 1 << n
        z_moments[n] = (Fraction(re_num, den), Fraction(im_num, den))
    check(z_moments[3] == (Fraction(1, 4), Fraction(-1, 4)), "Z_1 fair moment")
    check(z_moments[6] == (Fraction(0, 1), Fraction(0, 1)), "Z_2 fair moment vanishes")
    check(z_moments[9] == (Fraction(1, 128), Fraction(3, 128)), "Z_3 fair moment rebounds")
    # (b) Gibbs-tilt integer inequality 6 * 127^256 < 128^256
    check(6 * (127 ** 256) < (128 ** 256), "Gibbs-tilt integer bound")

    # Spot-check full midpoint + determinant verifier on boundary states
    for st in ((0, 1, 0, 1), (0, 1, 2, 5), (7, 7, 5, 3)):
        md, mv = certify_state_det(3, 1, 5, 1, st, 3)
        check(md in (1, 2) and mv <= 1, "spot det")
    reject("collinear state", certify_state_det, 5, 1, 5, -1, (0, 1, 0, -1), 3)

    # Additional distinct multiplier pairs & reflected invariant slope-coset certificate
    summary = []
    for (a1, c1), (a2, c2), prec, restrict_coset3 in (
        ((3, 1), (-3, 1), 3, False),
        ((3, 1), (9, 1), 3, False),
        ((5, 1), (7, 1), 3, False),
        ((3, 1), (7, 1), 4, False),
        ((3, 1), (3, -1), 4, True),
    ):
        qp = 1 << prec
        up = tuple(u for u in range(1, qp, 2) if (not restrict_coset3 or (u % 8) in (1, 3)))
        wp = tuple(words(prec))
        tab1 = {(c0, m): [sum(run((a1, c1, c0, m), w)[0]) for w in wp] for c0 in range(qp) for m in up}
        tab2 = {(c0, m): [sum(run((a2, c2, c0, m), w)[0]) for w in wp] for c0 in range(qp) for m in up}
        max_v = 0
        total = 0
        for l1 in tab1.values():
            for l2 in tab2.values():
                total += 1
                uniq = sorted(set(zip(l1, l2)))
                p0 = uniq[0]
                vecs = [(p[0] - p0[0], p[1] - p0[1]) for p in uniq[1:]]
                dets = [abs(u[0] * v[1] - u[1] * v[0]) for u, v in combinations(vecs, 2)
                        if u[0] * v[1] != u[1] * v[0]]
                check(bool(dets), "unexpected collinearity")
                mv = min(valuation2(d) for d in dets)
                if mv > max_v:
                    max_v = mv
        summary.append(f"({a1},{c1})x({a2},{c2})@k={prec}:{total}:v2<={max_v}")

    # Confirm all-state failure count on (3,1)x(3,-1) at k=4 is exactly the 128 anti-diagonal states (C, M, -C, -M) mod 16
    u16 = tuple(range(1, 16, 2))
    w16 = tuple(words(4))
    t3_pos = {(c0, m): [sum(run((3, 1, c0, m), w)[0]) for w in w16] for c0 in range(16) for m in u16}
    t3_neg = {(c0, m): [sum(run((3, -1, c0, m), w)[0]) for w in w16] for c0 in range(16) for m in u16}
    anti_collinear = []
    for (c1, m1), l1 in t3_pos.items():
        for (c2, m2), l2 in t3_neg.items():
            uniq = sorted(set(zip(l1, l2)))
            p0 = uniq[0]
            vecs = [(p[0] - p0[0], p[1] - p0[1]) for p in uniq[1:]]
            if not any(u[0] * v[1] != u[1] * v[0] for u, v in combinations(vecs, 2)):
                anti_collinear.append((c1, m1, c2, m2))
    expected_anti = [(c1, m1, (-c1) % 16, (-m1) % 16) for c1 in range(16) for m1 in u16]
    check(sorted(anti_collinear) == sorted(expected_anti) and len(anti_collinear) == 128, "anti-diagonal locus")

    print("det_3x5_mod8 states=1024 min_det={1:896,2:128} max_v2=1 "
          "off_diag_fair=[1/12,11/12] Z2=0_Z3=(1+3i)/128 "
          f"anti_diag_mod16={len(anti_collinear)}")
    print("det_general " + " ".join(summary))


def dot_f2(mask, word):
    return sum(x & y for x, y in zip(mask, word)) & 1


def walsh_avg_pair(e1, e2, beta, gamma):
    width = len(beta)
    z = len(e1) - width + 1
    tot = 0
    for i in range(z):
        s = dot_f2(beta, e1[i:i + width]) ^ dot_f2(gamma, e2[i:i + width])
        tot += -1 if s else 1
    return Fraction(tot, z)


def walsh_avg_triple(bits, e1, e2, alpha0, beta, gamma):
    width = len(beta)
    z = len(bits) - width + 1
    tot = 0
    for i in range(z):
        s = (dot_f2(alpha0, bits[i:i + width])
             ^ dot_f2(beta, e1[i:i + width])
             ^ dot_f2(gamma, e2[i:i + width]))
        tot += -1 if s else 1
    return Fraction(tot, z)


def check_mixed_walsh():
    # Inventory of marginal vs genuinely mixed characters for widths 1, 2, 3
    inv = []
    for width in (1, 2, 3):
        zero = (0,) * width
        all_m = tuple(words(width))
        mixed_pair = [(b, g) for b in all_m for g in all_m if b != zero and g != zero]
        marg_pair = [(b, g) for b in all_m for g in all_m if (b == zero) ^ (g == zero)]
        mixed_triple = [(a, b, g) for a in all_m for b, g in mixed_pair]
        check(len(mixed_pair) == ((1 << width) - 1) ** 2, "mixed pair count")
        check(len(marg_pair) == 2 * ((1 << width) - 1), "marginal pair count")
        check(1 + len(marg_pair) + len(mixed_pair) == 1 << (2 * width), "total pair characters")
        check(len(mixed_triple) == (1 << width) * (((1 << width) - 1) ** 2), "mixed triple count")
        inv.append(f"l={width}:mixed_pair={len(mixed_pair)},mixed_triple={len(mixed_triple)}")

    # Verify exact Walsh-Fourier indicator reconstruction for paired and triple discrepancies
    sample_bits = (1, 0, 1, 1, 0, 0, 1)
    e3_s = run(THREE, sample_bits)[0]
    e5_s = run(FIVE, sample_bits)[0]
    for width in (1, 2):
        zero = (0,) * width
        all_m = tuple(words(width))
        z = len(sample_bits) - width + 1
        q4 = Fraction(1, 1 << (2 * width))
        q8 = Fraction(1, 1 << (3 * width))
        pair_avgs = {(b, g): walsh_avg_pair(e3_s, e5_s, b, g)
                     for b in all_m for g in all_m if (b, g) != (zero, zero)}
        triple_avgs = {(a, b, g): walsh_avg_triple(sample_bits, e3_s, e5_s, a, b, g)
                       for a in all_m for b in all_m for g in all_m if (b, g) != (zero, zero)}
        for v in all_m:
            for w in all_m:
                emp_vw = Fraction(sum(1 for i in range(z)
                                      if e3_s[i:i + width] == v and e5_s[i:i + width] == w), z)
                recon_vw = q4 * sum((-1 if (dot_f2(b, v) ^ dot_f2(g, w)) else 1) * val
                                    for (b, g), val in pair_avgs.items())
                check(emp_vw - q4 == recon_vw, "pair Walsh inversion")
                for u in all_m:
                    emp_u = Fraction(sum(1 for i in range(z) if sample_bits[i:i + width] == u), z)
                    emp_uvw = Fraction(sum(1 for i in range(z)
                                           if sample_bits[i:i + width] == u
                                           and e3_s[i:i + width] == v
                                           and e5_s[i:i + width] == w), z)
                    recon_uvw = q8 * sum((-1 if (dot_f2(a, u) ^ dot_f2(b, v) ^ dot_f2(g, w)) else 1) * val
                                         for (a, b, g), val in triple_avgs.items())
                    check(emp_uvw - q4 * emp_u == recon_uvw, "triple Walsh inversion")

    # Exact rational fair-input expectations of mixed character chi_{1,1} across r = 2, 4, 6, 8, 10
    # plus verification of initial-site F2 identities E3_0 ^ E5_0 == 0 and E3_0 ^ E3_1 ^ E5_1 == 0
    chi11_curve = []
    lag1_r10 = Fraction(0, 1)
    max_w2_mixed_r8 = Fraction(0, 1)
    w2_mixed_masks = [(b, g) for b in words(2) for g in words(2) if b != (0, 0) and g != (0, 0)]
    for r in (2, 4, 6, 8, 10):
        n_words = 1 << r
        tot_chi11 = 0
        tot_lag1 = 0
        w2_sums = Counter()
        for x in range(n_words):
            bits = tuple((x >> i) & 1 for i in range(r))
            e1 = run(THREE, bits)[0]
            e2 = run(FIVE, bits)[0]
            check((e1[0] ^ e2[0]) == 0, "site-0 F2 relation")
            check((e1[0] ^ e1[1] ^ e2[1]) == 0, "site-1 F2 relation")
            for i in range(r):
                tot_chi11 += 1 if e1[i] == e2[i] else -1
            if r == 10:
                for i in range(r - 1):
                    tot_lag1 += 1 if e1[i] == e2[i + 1] else -1
            if r == 8:
                for b, g in w2_mixed_masks:
                    for i in range(r - 1):
                        s = dot_f2(b, e1[i:i + 2]) ^ dot_f2(g, e2[i:i + 2])
                        w2_sums[(b, g)] += -1 if s else 1
        avg_chi11 = Fraction(tot_chi11, n_words * r)
        chi11_curve.append(f"r={r}:{avg_chi11.numerator}/{avg_chi11.denominator}")
        if r == 10:
            lag1_r10 = Fraction(tot_lag1, n_words * (r - 1))
        if r == 8:
            max_w2_mixed_r8 = max(Fraction(abs(v), n_words * (r - 1)) for v in w2_sums.values())
    # Confirm monotone decay of exact fair mixed Walsh average E[overline{chi}_{1,1}] along r = 2,4,6,8,10
    vals = [Fraction(*(map(int, item.split(":")[1].split("/")))) for item in chi11_curve]
    check(all(vals[i] > vals[i + 1] > 0 for i in range(len(vals) - 1)), "chi11 decay")
    print("walsh_inventory " + " ".join(inv))
    print("fair_chi11 " + " ".join(chi11_curve)
          + f" lag1_r10={lag1_r10.numerator}/{lag1_r10.denominator}"
          + f" max_w2_mixed_r8={max_w2_mixed_r8.numerator}/{max_w2_mixed_r8.denominator}")


def passes_joint_fast(bits, e1, e2, level):
    d = len(bits)
    for width in range(1, level + 1):
        z = d - width + 1
        q4 = 1 << (2 * width)
        rhs = q4 * z
        pair_cnt = Counter((e1[i:i + width], e2[i:i + width]) for i in range(z))
        if len(pair_cnt) < q4 and level > q4:
            return False
        for c_vw in pair_cnt.values():
            if level * abs(q4 * c_vw - z) > rhs:
                return False
        left_cnt = Counter(bits[i:i + width] for i in range(z))
        triple_cnt = Counter((bits[i:i + width], e1[i:i + width], e2[i:i + width]) for i in range(z))
        seen_per_u = Counter()
        for (u, _, _), c_uvw in triple_cnt.items():
            seen_per_u[u] += 1
            if level * abs(q4 * c_uvw - left_cnt[u]) > rhs:
                return False
        for u, cu in left_cnt.items():
            if seen_per_u[u] < q4 and level * cu > rhs:
                return False
    return True


def passes_joint_oracle(bits, e1, e2, level):
    d = len(bits)
    for width in range(1, level + 1):
        z = d - width + 1
        fair4 = Fraction(1, 1 << (2 * width))
        bound = Fraction(z, level)
        pair_cnt = Counter((e1[i:i + width], e2[i:i + width]) for i in range(z))
        left_cnt = Counter(bits[i:i + width] for i in range(z))
        triple_cnt = Counter((bits[i:i + width], e1[i:i + width], e2[i:i + width]) for i in range(z))
        all_w = tuple(words(width))
        for v in all_w:
            for w in all_w:
                if abs(pair_cnt[(v, w)] - z * fair4) > bound:
                    return False
                for u in all_w:
                    if abs(triple_cnt[(u, v, w)] - left_cnt[u] * fair4) > bound:
                        return False
    return True


def check_controls_and_classification():
    # 1. Odd-unit scaled controls: (5,1,0,1) vs (5,-1,0,-1) and (3,1,0,1) vs (3,3,0,3)
    for s1, s2 in ((FIVE, SCALED_FIVE), (THREE, SCALED_THREE)):
        for bits in words(8):
            e1 = run(s1, bits)[0]
            e2 = run(s2, bits)[0]
            check(e1 == e2, "scaled equality")
            check(walsh_avg_pair(e1, e2, (1,), (1,)) == 1, "scaled chi11 == 1")
            check((0, 1) not in zip(e1, e2) and (1, 0) not in zip(e1, e2), "off-diagonal absent")

    # 2. Global bitwise complementation at a=1: c_{0,2} = lam * (c_{0,1} - c_1) (Controls Prop. 1.2)
    for c1, c0_1, m1, lam in ((-1, 0, 1, 1), (1, 2, 1, -1), (3, -1, 1, 3)):
        q1 = (1, c1, c0_1, m1)
        q2 = (1, -lam * c1, lam * (c0_1 - c1), lam * m1)
        for bits in words(6):
            e1 = run(q1, bits)[0]
            e2 = run(q2, bits)[0]
            check(e2 == tuple(1 - x for x in e1), "a=1 complementation formula")
    # Confirm wrong offset sign lam*(c_{0,1} + c_1) at (1,-1,0,1), lam=1 gives (1,1,-1,1), failing on 00
    check(run((1, 1, -1, 1), (0, 0))[0] == (1, 0), "wrong sign fails complementation")
    for bits in words(8):
        e_id = run((1, -1, 0, 1), bits)[0]
        e_comp = run((1, 1, 1, 1), bits)[0]
        check(e_id == bits and e_comp == tuple(1 - x for x in e_id), "a=1 complementation")
        # Reflected equivalence: (3,-1,0,1) on X equals (3,1,0,-1) on X for every input
        check(run(REFLECTED_THREE, bits)[0] == run((3, 1, 0, -1), bits)[0], "reflected scaling equivalence")

    # 3. Delayed even-slope shift-conjugate control: (3,1,0,1) vs (3,1,0,2)
    # E2[0] == 0 and E2[i+1] == E1[i], so width-2 pair (00, 01) never occurs and chi_{10,01} == 1 on [1, r)
    w1_delayed = Counter()
    for bits in words(10):
        e1 = direct(THREE, bits)[0]
        e2 = direct((3, 1, 0, 2), bits)[0]
        check(e2 == (0,) + e1[:-1], "even-slope shift")
        for i in range(10):
            w1_delayed[(e1[i], e2[i])] += 1
        for i in range(1, 9):
            check((e1[i:i + 2], e2[i:i + 2]) != ((0, 0), (0, 1)), "width-2 forbidden pair")
            check((e1[i] ^ e2[i + 1]) == 0, "width-2 mixed chi_{10,01} == 1")

    # 4. Tier III same-multiplier same-coset coalescence: (3,1,0,1) vs (3,1,1,1)
    coalesced_r10 = 0
    for x in range(1024):
        bits = tuple((x >> i) & 1 for i in range(10))
        e1, f1 = run(THREE, bits)
        e2, f2 = run(COALESCING_THREE, bits)
        check(e1[0] != e2[0], "site-0 opposite")
        if bits[:3] == (0, 0, 1):
            check(run(THREE, bits[:3])[1] == (3, 1, 2, 3), "001 coalescence state 1")
            check(run(COALESCING_THREE, bits[:3])[1] == (3, 1, 2, 3), "001 coalescence state 2")
            check(e1[3:] == e2[3:], "001 suffix coalescence")
        if f1 == f2:
            coalesced_r10 += 1
    check(coalesced_r10 == 351, "step-10 coalescence count")
    coalesced_r13 = 0
    intercept_eq_r13 = 0
    for x in range(1 << 13):
        bits = tuple((x >> i) & 1 for i in range(13))
        _, f1 = run(THREE, bits)
        _, f2 = run(COALESCING_THREE, bits)
        if f1 == f2:
            coalesced_r13 += 1
        if f1[2] == f2[2]:
            intercept_eq_r13 += 1
    check(coalesced_r13 == 3012 and intercept_eq_r13 == 3017, "step-13 full vs intercept coalescence")

    # 5. Tier IV same-coset non-power slope: (3,1,0,1) vs (3,1,0,11) hitting mod-16 and mod-32 diagonals
    diag_mod16_hits = 0
    for x in range(1 << 13):
        bits = tuple((x >> i) & 1 for i in range(13))
        _, f1 = run(THREE, bits)
        _, f2 = run(SAME_COSET_ELEVEN, bits)
        check(f1[3] != f2[3], "no exact integer slope match")
        if (f1[2] % 16, f1[3] % 16) == (f2[2] % 16, f2[3] % 16):
            diag_mod16_hits += 1
    check(diag_mod16_hits == 89, "Tier IV mod-16 hit count")
    diag_mod32_hits = 0
    for x in range(1 << 15):
        bits = tuple((x >> i) & 1 for i in range(15))
        _, f1 = run(THREE, bits)
        _, f2 = run(SAME_COSET_ELEVEN, bits)
        if (f1[2] % 32, f1[3] % 32) == (f2[2] % 32, f2[3] % 32):
            diag_mod32_hits += 1
    check(diag_mod32_hits == 48, "Tier IV mod-32 hit count")
    # Explicit 15-bit witness x = 929 reaching (188, 6561) and (6140, 216513) == (28, 1) mod 32,
    # where E1 == E2 on all 32 5-bit continuations so level j = 5 (tolerance 1/5 < 1/4) fails on length 5
    w15_929 = tuple((929 >> i) & 1 for i in range(15))
    _, f1_929 = run(THREE, w15_929)
    _, f2_929 = run(SAME_COSET_ELEVEN, w15_929)
    check(f1_929 == (3, 1, 188, 6561) and f2_929 == (3, 1, 6140, 216513), "Tier IV 929 states")
    check((f1_929[2] % 32, f1_929[3] % 32) == (28, 1), "Tier IV 929 mod-32 residue 1")
    check((f2_929[2] % 32, f2_929[3] % 32) == (28, 1), "Tier IV 929 mod-32 residue 2")
    for w5 in words(5):
        p1 = run(f1_929, w5)[0]
        p2 = run(f2_929, w5)[0]
        check(p1 == p2, "mod-32 diagonal forces 5-bit equality")
        check(not passes_joint_fast(w5, p1, p2, 5), "level-5 blocked on length 5 at Tier IV witness")

    # 6. Bounded-state |a|=1 and post-word offset controls
    for bits in words(6):
        _, (_, _, c_neg, m_neg) = run((-1, 1, 0, 1), bits)
        check(abs(c_neg) <= 2 and abs(m_neg) == 1, "bounded a=-1 state")
        xb = low(bits)
        check(direct((3, 1, -xb, 1), bits)[0] == (0,) * 6, "post-word offset 3")
        check(direct((5, 1, -xb, 1), bits)[0] == (0,) * 6, "post-word offset 5")

    print(f"controls scaled, a=1_complement, delay_w1={dict(sorted(w1_delayed.items()))}, "
          f"coalesced_r10={coalesced_r10}/1024, coalesced_r13={coalesced_r13}/8192(c_eq={intercept_eq_r13}), "
          f"tier4_mod16={diag_mod16_hits}/8192, tier4_mod32={diag_mod32_hits}/32768 "
          "witness15=929->mod32(28,1)")


def certify_universal_tile_4_2(pair_table_1, pair_table_2, pass_table_4):
    nbr_masks = [sum(1 << k for k in range(16) if (x ^ k).bit_count() <= 2) for x in range(16)]
    for l1 in pair_table_1:
        for l2 in pair_table_2:
            good_mask = 0
            for k in range(16):
                if pass_table_4[(k << 8) | (l1[k] << 4) | l2[k]]:
                    good_mask |= 1 << k
            for nm in nbr_masks:
                if (good_mask & nm) == 0:
                    raise ValueError("tile certificate failed")


def choose_joint(source, s1, s2):
    size = len(source)
    q = 1 << size
    s1_mod = (s1[0], s1[1], s1[2] % q, s1[3] % q)
    s2_mod = (s2[0], s2[1], s2[2] % q, s2[3] % q)
    for level in range(size, 1, -1):
        budget = size // level
        for bits in words(size):
            if sum(x != y for x, y in zip(source, bits)) > budget:
                continue
            if passes_joint_fast(bits, run(s1_mod, bits)[0], run(s2_mod, bits)[0], level):
                return bits
    return source


def field(value, width):
    check(0 <= value < (1 << width), "field overflow")
    return tuple((value >> i) & 1 for i in reversed(range(width)))


def rank_mask(mask):
    h, rank = sum(mask), 0
    for i, bit in enumerate(mask):
        if bit:
            rank += comb(len(mask) - i - 1, h)
            h -= 1
    return rank


def unrank(size, h, rank):
    check(0 <= h <= size, "count")
    check(0 <= rank < comb(size, h), "rank")
    result = []
    for places in reversed(range(size)):
        split = comb(places, h)
        bit = int(rank >= split)
        result.append(bit)
        rank -= bit * split
        h -= bit
    return tuple(result)


def batch_size(s, debt):
    return 1 + isqrt(s * (debt + 1) - 1)


def encode_joint(source, q1, q2, protected, batches):
    s1, s2 = q1, q2
    row, headers = [], []

    def emit(bits):
        nonlocal s1, s2
        row.extend(bits)
        s1 = run(s1, bits)[1]
        s2 = run(s2, bits)[1]

    def data(end):
        while len(row) < end:
            t = len(row)
            size = max(1, (t + 2).bit_length() - 1)
            block = source[t:min(end, t + size)]
            emit(choose_joint(block, s1, s2) if len(block) == size and size >= 2 else block)

    emit(source[:max(protected, int(batches > 0))])
    if not batches:
        data(len(source))
    debt = 0
    for _ in range(batches):
        s = len(row)
        size = batch_size(s, debt)
        end = s + size
        check(end <= len(source), "source exhausted")
        data(end)
        mask = tuple(x ^ y for x, y in zip(source[s:end], row[s:end]))
        h = sum(mask)
        w = size.bit_length()
        d = (comb(size, h) - 1).bit_length()
        header = field(h, w) + field(rank_mask(mask), d) + source[s - debt:s]
        headers.append((end, size, h, w, d))
        # Force header SOLELY through designated record s1; s2 advances passively on the same bits
        forced_bits = run(s1, header, True)[0]
        emit(forced_bits)
        debt = len(header)
        check(len(row) <= len(source), "header past source")

    full_bits = tuple(row)
    e1 = run(q1, full_bits)[0]
    e2 = run(q2, full_bits)[0]
    certify_coupled_cut(q1, q2, full_bits, e1, e2, s1, s2)
    return full_bits, e1, e2, s1, s2, headers


def decode_from_designated(parity1, q1, protected):
    bits = run(q1, parity1, True)[0]
    s, debt = max(1, protected), 0
    result = list(bits[:s])
    while s < len(bits):
        size = batch_size(s, debt)
        end = s + size
        mid = end + size.bit_length()
        if mid > len(bits):
            break
        h = low(tuple(reversed(parity1[end:mid])))
        check(h <= size, "count")
        last = mid + (comb(size, h) - 1).bit_length()
        if last > len(bits):
            break
        mask = unrank(size, h, low(tuple(reversed(parity1[mid:last]))))
        if last + debt > len(bits):
            break
        result.extend(parity1[last:last + debt])
        result.extend(b ^ x for b, x in zip(bits[s:end], mask))
        s, debt = last + debt, last + debt - end
    return tuple(result)


def decode_from_partner(parity2, q1_designated, q2_partner, protected):
    ordinary_bits = run(q2_partner, parity2, True)[0]
    reconstructed_e1 = run(q1_designated, ordinary_bits)[0]
    return decode_from_designated(reconstructed_e1, q1_designated, protected)


def check_joint_editing_and_recovery():
    # 1. Cross-check fast joint predicate against full 8^width Fraction oracle
    oracle_cases = 0
    for d in range(2, 6):
        for bits in words(d):
            e1 = run(THREE, bits)[0]
            e2 = run(FIVE, bits)[0]
            for lvl in range(2, d + 1):
                oracle_cases += 1
                check(passes_joint_fast(bits, e1, e2, lvl) == passes_joint_oracle(bits, e1, e2, lvl),
                      "joint predicate mismatch")

    # Precompute all 4096 4-bit (u, v, w) level-2 outcomes and cross-check EVERY entry against the Fraction oracle
    all_w4 = tuple(words(4))
    pass_table_4 = [False] * 4096
    for iu, u in enumerate(all_w4):
        for iv, v in enumerate(all_w4):
            for iw, w in enumerate(all_w4):
                fast_ok = passes_joint_fast(u, v, w, 2)
                check(fast_ok == passes_joint_oracle(u, v, w, 2), "4-bit table oracle mismatch")
                pass_table_4[(iu << 8) | (iv << 4) | iw] = fast_ok
                oracle_cases += 1

    # 2. Exhaustive verification of Cert_joint(4, 2) = True over all 16,384 joint states mod 16 for (3,1) & (5,1)
    w_idx = {w: idx for idx, w in enumerate(all_w4)}
    u16 = tuple(range(1, 16, 2))
    t1_4 = [[w_idx[run((3, 1, c0, m), w)[0]] for w in all_w4] for c0 in range(16) for m in u16]
    t2_4 = [[w_idx[run((5, 1, c0, m), w)[0]] for w in all_w4] for c0 in range(16) for m in u16]
    certify_universal_tile_4_2(t1_4, t2_4, pass_table_4)
    # Deliberate rejection on a zeroed pass table
    reject("tile certificate failed", certify_universal_tile_4_2, t1_4[:1], t2_4[:1], [False] * 4096)
    print(f"joint_predicate_oracle={oracle_cases} Cert_joint(4,2)=16384/16384 OK empty_table rejected")

    # 3. Explicit 9-bit unreserved joint C2 collision on 000000000 vs 000000001
    b0, e3_0, e5_0, s1_0, s2_0, _ = encode_joint((0,) * 9, THREE, FIVE, 0, 0)
    b1, e3_1, e5_1, s1_1, s2_1, _ = encode_joint((0,) * 8 + (1,), THREE, FIVE, 0, 0)
    target9 = (0,) * 8 + (1,)
    check(b0 == target9 and b1 == target9, "9-bit joint collision B")
    check(e3_0 == target9 and e5_0 == target9 and e3_1 == target9 and e5_1 == target9,
          "9-bit joint collision parities")
    check(s1_0 == (3, 1, 2, 3) and s2_0 == (5, 1, 3, 5) and s1_0 == s1_1 and s2_0 == s2_1,
          "9-bit joint collision states")
    print("unreserved_collision 000000000 & 000000001 -> B=E3=E5=000000001 states=((3,1,2,3),(5,1,3,5))")

    # 4. Forced-header joint editing, dual-state carry, prefix deadlines, symmetries, and decoder negative tests
    configs = (
        ("B1_default", THREE, FIVE, 0, (0, 1) * 2048),
        ("B1_shifted", (3, 1, -5, 3), (5, -1, 7, -3), 3, tuple(i.bit_count() & 1 for i in range(4096))),
        ("Tier2_reflected", THREE, REFLECTED_THREE, 2, tuple(i.bit_count() & 1 for i in range(4096))),
    )
    rejected = set()
    wrong_offset_trials = 0
    for tag, q1, q2, protected, source in configs:
        bits, e1, e2, f1, f2, headers = encode_joint(source, q1, q2, protected, 5)
        n = len(bits)
        committed_len = headers[-1][0]
        check(bits[:protected] == source[:protected], "protected prefix")
        check(any(h for _, _, h, _, _ in headers), "nontrivial edits")
        # Confirm all 4 paired symbols occur in (E1, E2)
        check(set(zip(e1, e2)) == {(0, 0), (0, 1), (1, 0), (1, 1)}, "all 4 paired bits")
        # Verify odd-unit scaling invariance (lam = 3 on Q1, lam = -1 on Q2) and P in {0, 1} startup symmetry
        q1_scaled = (q1[0], 3 * q1[1], 3 * q1[2], 3 * q1[3])
        q2_scaled = (q2[0], -q2[1], -q2[2], -q2[3])
        check(decode_from_designated(e1, q1_scaled, protected) == source[:committed_len],
              "scaled designated decode")
        check(decode_from_partner(e2, q1_scaled, q2_scaled, protected) == source[:committed_len],
              "scaled partner decode")
        if protected == 0:
            check(encode_joint(source, q1, q2, 1, 5)[:3] == (bits, e1, e2), "P=0/1 startup symmetry")
            check(decode_from_designated(e1, q1, 1) == source[:committed_len], "P=0/1 designated decode")
        # Every prefix cut deadline check from BOTH designated E1 and partner E2
        for cut in range(n + 1):
            target = min(cut, max(protected, 1))
            debt = 0
            for end, _, _, w, d in headers:
                debt += w + d
                if end + debt <= cut:
                    target = end
            rec1 = decode_from_designated(e1[:cut], q1, protected)
            rec2 = decode_from_partner(e2[:cut], q1, q2, protected)
            check(rec1 == source[:target] and rec2 == source[:target], "prefix deadline")
        # Negative tests of decode_from_partner when given perturbed offsets c_{0,1}+1 or c_{0,2}+1
        for bad_q1, bad_q2 in (((q1[0], q1[1], q1[2] + 1, q1[3]), q2),
                               (q1, (q2[0], q2[1], q2[2] + 1, q2[3]))):
            failed_as_expected = False
            try:
                wrong_out = decode_from_partner(e2, bad_q1, bad_q2, protected)
                if wrong_out != source[:committed_len]:
                    failed_as_expected = True
            except ValueError:
                failed_as_expected = True
            check(failed_as_expected, "decoder perturbed-offset negative test")
            wrong_offset_trials += 1
        # Corrupt header count and rank rejections
        for end, size, h, w, d in headers:
            for label, pos, width, limit in (
                ("count", end, w, size),
                ("rank", end + w, d, comb(size, h) - 1),
            ):
                if limit + 1 < (1 << width):
                    damaged = e1[:pos] + field(limit + 1, width) + e1[pos + width:]
                    reject(label, decode_from_designated, damaged, q1, protected)
                    rejected.add(label)
        digest = sha256(bytes(bits + e1 + e2)).hexdigest()
        print(f"{tag} P={protected} n={n} decoded={committed_len} "
              f"weights={[x[2] for x in headers]} J=({sum(e1)},{sum(e2)}) "
              f"sha256={digest[:24]}")
    check(rejected == {"count", "rank"} and wrong_offset_trials == 6, "header & decoder rejections")
    print("all_prefix_deadlines_both_records=OK symmetries=OK "
          "perturbed_offset_decoder_tests=6 corrupt_count_rank=rejected")


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    check_coupled_cuts()
    check_determinant_certificates()
    check_mixed_walsh()
    check_controls_and_classification()
    check_joint_editing_and_recovery()
