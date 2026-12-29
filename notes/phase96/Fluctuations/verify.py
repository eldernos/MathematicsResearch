"""Exact zero-float finite controls for Phase 96 Package E (Fluctuations)."""

from bisect import bisect_left, bisect_right
from fractions import Fraction as Q
from itertools import product
from math import comb, lcm
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def log_bounds(y, terms=28):
    """Certified rational bounds for ln(y), y > 0, via power-of-two reduction."""
    y = Q(y)
    require(y > 0, "nonpositive log argument")
    shift = 0
    while y >= 2:
        y /= 2
        shift += 1
    while y < 1:
        y *= 2
        shift -= 1

    def series(val):
        z = Q(val - 1, val + 1)
        z2 = z * z
        acc = Q(0)
        zp = z
        for idx in range(terms):
            acc += zp / (2 * idx + 1)
            zp *= z2
        rem = Q(0) if z == 0 else zp / ((2 * terms + 1) * (1 - z2))
        return 2 * acc, 2 * (acc + rem)

    lo_y, hi_y = series(y)
    lo_2, hi_2 = series(Q(2))
    if shift >= 0:
        return lo_y + shift * lo_2, hi_y + shift * hi_2
    return lo_y + shift * hi_2, hi_y + shift * lo_2


def margin_order_stats(nums, denom, kind, eps_num, eps_den):
    """Exact discrepancy excess minus eps_num/eps_den from sorted numerators."""
    n = len(nums)
    eps = Q(eps_num, eps_den)
    if kind == "positive":
        return Q(sum(4 * u < denom for u in nums), n) - (Q(1, 4) + eps)
    ordered = sorted(nums)
    up = max(idx * denom - n * z for idx, z in enumerate(ordered, 1))
    dn = max(n * z - (idx - 1) * denom for idx, z in enumerate(ordered, 1))
    if kind == "star":
        return Q(max(up, dn), n * denom) - eps
    if kind == "extreme":
        return Q(up + dn, n * denom) - eps
    raise ValueError("unknown test kind")


def margin_direct_spans(nums, denom, kind, eps_num, eps_den):
    """Independent direct count of initial/terminal cuts and directed spans."""
    n = len(nums)
    eps = Q(eps_num, eps_den)
    if kind == "positive":
        hits = sum(1 for u in nums if 0 <= u < denom // 4)
        return Q(hits, n) - Q(1, 4) - eps
    if kind == "star":
        best = 0
        for cut in set(nums) | {0, denom}:
            if cut > 0:
                best = max(best, denom * sum(u < cut for u in nums) - n * cut)
                best = max(best, n * cut - denom * sum(u < cut for u in nums))
            if cut < denom:
                best = max(best, denom * sum(u <= cut for u in nums) - n * cut)
                best = max(best, n * cut - denom * sum(u <= cut for u in nums))
        return Q(best, n * denom) - eps
    if kind == "extreme":
        best = 0
        for start in nums:
            gaps = [(u - start) % denom for u in nums]
            for span in gaps:
                best = max(best, denom * sum(g <= span for g in gaps) - n * span)
        return Q(best, n * denom) - eps
    raise ValueError("unknown test kind")


def checked_margin(x, base, n, kind, eps_num=1, eps_den=2):
    denom = x.denominator
    num = x.numerator
    pts = [(pow(base, i, denom) * num) % denom for i in range(n)]
    m1 = margin_order_stats(pts, denom, kind, eps_num, eps_den)
    m2 = margin_direct_spans(pts, denom, kind, eps_num, eps_den)
    require(m1 == m2, "discrepancy formula mismatch")
    return m1


def cantor_words(depth):
    words = [()]
    for _ in range(depth):
        words = [w + (d,) for w in words for d in (0, 2)]
    return words


def module1_continuum_and_cantor_controls():
    """Exact 14400-cell continuum distributions and GF-665 Cantor image masses."""
    lines = ["[1] Continuum cell laws and GF-665 Cantor image controls"]
    bases = (2, 3, 4, 5, 6)
    primes = {2, 3, 5}
    n = 3
    # Fixed interval J = [0, 1/4) or J_hi = [1/2, 3/4), p = 1/4, eps = 1/4 => k_3 = 2.
    mesh = 4 * lcm(*(b ** (n - 1) for b in bases))
    require(mesh == 14400, "unexpected continuum mesh")

    # Certify continuum support and exact rational masses for both GF-665 laws:
    # mu_1: X_1 = sqrt(1 + Y) - 1, mu_2: X_2 = {1 / (1 + Y)}.
    words8 = cantor_words(8)
    require(len(words8) == 256, "Cantor word count")
    denom8 = 3 ** 8
    denom9 = 3 ** 9
    mu1_in_j0 = 0
    mu1_out_j0 = 0
    mu1_in_jhi = 0
    mu1_in_half = 0
    cantor_g_points = []
    for w in words8:
        num_u = sum(d * (3 ** (7 - idx)) for idx, d in enumerate(w))
        lo_y = Q(num_u, denom8)
        hi_y = Q(num_u + 1, denom8)
        # Check [sqrt(1+lo_y)-1, sqrt(1+hi_y)-1] <= sqrt(2)-1 < 1/2 via squaring.
        require(1 + hi_y < Q(9, 4), "mu_1 upper support bound")
        mu1_in_half += 1
        # Compare sqrt(1+y)-1 against 1/4 <=> 1+y against 25/16 <=> y against 9/16.
        if (1 + hi_y) < Q(25, 16):
            mu1_in_j0 += 1
        elif (1 + lo_y) > Q(25, 16):
            mu1_out_j0 += 1
        else:
            raise ValueError("Cantor cylinder straddles 9/16")
        if (1 + hi_y) <= Q(9, 4):
            # Entire cylinder < 1/2, so disjoint from [1/2, 3/4).
            pass
        else:
            mu1_in_jhi += 1
        # True Cantor rational point y_w = lo_y + 2 * 3^-9 in C_inf \ {0}.
        yw = lo_y + Q(2, denom9)
        require(0 < yw < 1, "Cantor point range")
        gw = Q(1, 1 + yw)
        require(Q(1, 2) < gw < 1, "G(y_w) support")
        cantor_g_points.append(gw)

    require((mu1_in_j0, mu1_out_j0, mu1_in_jhi, mu1_in_half) == (128, 128, 0, 256),
            "mu_1 exact Cantor interval masses")
    beta_mu1_j0 = Q(mu1_in_j0, 256)
    beta_mu1_jhi = Q(mu1_in_jhi, 256)
    w1_half, w0_half = Q(3), Q(1, 3)  # p = 1/4, eps = 1/2 => q = 3/4
    mean_w_mu1_j0 = beta_mu1_j0 * w1_half + (1 - beta_mu1_j0) * w0_half
    mean_w_mu1_jhi = beta_mu1_jhi * w1_half + (1 - beta_mu1_jhi) * w0_half
    require(beta_mu1_j0 == Q(1, 2) and mean_w_mu1_j0 == Q(5, 3), "mu_1 nonunit mean")
    require(beta_mu1_jhi == 0 and mean_w_mu1_jhi == Q(1, 3), "mu_1 degenerate J_hi")

    mu2_j0 = Q(sum(1 for g in cantor_g_points if g < Q(1, 4)), 256)
    mu2_jhi = Q(sum(1 for g in cantor_g_points if Q(1, 2) <= g < Q(3, 4)), 256)
    mu2_upper_half = Q(sum(1 for g in cantor_g_points if Q(1, 2) <= g < 1), 256)
    require((mu2_j0, mu2_jhi, mu2_upper_half) == (Q(0), Q(1, 2), Q(1)),
            "mu_2 Cantor rational masses")
    lines.append(
        f"GF-665 support masses: mu1([0,1/4))={beta_mu1_j0} E[W]={mean_w_mu1_j0}; "
        f"mu1([1/2,3/4))={beta_mu1_jhi} E[W]={mean_w_mu1_jhi}; "
        f"mu2_C([0,1/4))={mu2_j0}, mu2_C([1/2,3/4))={mu2_jhi}, mu2_C([1/2,1))={mu2_upper_half}"
    )

    # Precompute cell bitmasks on the 14400-cell continuum partition for J = [0, 1/4)
    # and J_hi = [1/2, 3/4) at N = 3, eps = 1/4 (threshold k_3 = 2 hits).
    powers = {b: (1, b, b * b) for b in bases}
    first_j0 = []
    first_jhi = []
    count_j0 = []
    cell_in_j0 = []
    for ell in range(mesh):
        in0 = (4 * ell) < mesh
        cell_in_j0.append(in0)
        winner0 = 0
        hits0 = 0
        winner_hi = 0
        for b in bases:
            c0 = 0
            chi = 0
            for pw in powers[b]:
                q_idx = ((4 * pw * ell) // mesh) % 4
                if q_idx == 0:
                    c0 += 1
                elif q_idx == 2:
                    chi += 1
            if c0 >= 2:
                hits0 += 1
                if winner0 == 0:
                    winner0 = b
            if chi >= 2 and winner_hi == 0:
                winner_hi = b
        first_j0.append(winner0)
        first_jhi.append(winner_hi)
        count_j0.append(hits0)

    # Independent check of E_mu[Z_H] via per-base submeshes m_b = 4 * b^(N-1) (E0 sec 4).
    # Test continuum/grid laws on the 14400 cells:
    #   leb: w_ell = 1 / 14400
    #   c2_spline: C^2(T) smooth periodic density rho(x) = 1/2 + 15*x^2*(1-x)^2 (sigma = 3)
    def antideriv_c2(x):
        return Q(1, 2) * x + 5 * (x ** 3) - Q(15, 2) * (x ** 4) + 3 * (x ** 5)

    pts_mesh = [Q(ell, mesh) for ell in range(mesh + 1)]
    cdf_c2 = [antideriv_c2(x) for x in pts_mesh]
    weights_leb = [Q(1, mesh)] * mesh
    weights_c2 = [cdf_c2[ell + 1] - cdf_c2[ell] for ell in range(mesh)]
    require(sum(weights_leb) == 1 and sum(weights_c2) == 1, "measure normalization")
    require(all(w > 0 for w in weights_c2) and antideriv_c2(Q(1, 4)) == Q(181, 1024),
            "C^2 periodic density positivity and quarter mass")

    # Verify shifted midpoint grid matches continuum cell outcomes identically.
    for spot in (0, mesh // 4 - 1, mesh // 4, mesh // 2, mesh - 1):
        x_mid = Q(2 * spot + 1, 2 * mesh)
        w_mid = 0
        for b in bases:
            if checked_margin(x_mid, b, n, "positive", 1, 4) > 0:
                w_mid = b
                break
        require(w_mid == first_j0[spot], "midpoint vs continuum cell mismatch")

    for label, wts, want_ord in (("leb", weights_leb, 1), ("c2_periodic_spline", weights_c2, 1)):
        mass_j0 = sum(w for w, ok in zip(wts, cell_in_j0) if ok)
        ez_cells = sum(w * c for w, c in zip(wts, count_j0))
        ez_submesh = Q(0)
        for b in bases:
            mb = 4 * (b ** (n - 1))
            step = mesh // mb
            for r in range(mb):
                # Left endpoint r / mb determines constant indicator on [r/mb, (r+1)/mb).
                hits = sum(1 for i in range(n) if ((r * (b ** i)) % mb) * 4 < mb)
                if hits >= 2:
                    ez_submesh += sum(wts[r * step:(r + 1) * step])
        require(ez_cells == ez_submesh, "cell vs submesh mean mismatch")
        p_prime = sum(w for w, win in zip(wts, first_j0) if win in primes)
        p_void = sum(w for w, win in zip(wts, first_j0) if win == 0)
        cond_in = sum(w for w, ok, win in zip(wts, cell_in_j0, first_j0)
                      if ok and win > 0) / mass_j0
        cond_out = sum(w for w, ok, win in zip(wts, cell_in_j0, first_j0)
                       if (not ok) and win > 0) / (1 - mass_j0)
        require(want_ord == 1 and cond_in > cond_out, "shared-point cell ordering")
        lines.append(
            f"{label}: mu(J)={mass_j0} E[Z]={ez_cells} P(F prime)={p_prime} "
            f"P(F>6)={p_void} P(hit|J)={cond_in} P(hit|Jc)={cond_out}"
        )

    # Exact discrete Cantor law mu_2^C on the 256 true Cantor points G(y_w):
    # test both J = [0, 1/4) (where mu_2^C(J) = 0!) and J_hi = [1/2, 3/4) (mu_2^C = 1/2).
    win_g_j0 = []
    win_g_jhi = []
    for gw in cantor_g_points:
        w0 = 0
        whi = 0
        for b in bases:
            if w0 == 0 and checked_margin(gw, b, n, "positive", 1, 4) > 0:
                w0 = b
            # Direct check on J_hi = [1/2, 3/4).
            pts = [(pow(b, i, gw.denominator) * gw.numerator) % gw.denominator
                   for i in range(n)]
            hits_hi = sum(1 for u in pts if gw.denominator <= 2 * u and 4 * u < 3 * gw.denominator)
            if whi == 0 and Q(hits_hi, n) > Q(1, 2):
                whi = b
        win_g_j0.append(w0)
        win_g_jhi.append(whi)
    hit_g_j0 = Q(sum(1 for w in win_g_j0 if w > 0), 256)
    prime_g_j0 = Q(sum(1 for w in win_g_j0 if w in primes), 256)
    hit_g_jhi_in = Q(sum(1 for g, w in zip(cantor_g_points, win_g_jhi)
                         if g < Q(3, 4) and w > 0), 128)
    hit_g_jhi_out = Q(sum(1 for g, w in zip(cantor_g_points, win_g_jhi)
                          if g >= Q(3, 4) and w > 0), 128)
    require(hit_g_jhi_in > hit_g_jhi_out, "Cantor G conditional ordering")
    lines.append(
        f"mu2_C N=3 eps=1/4: J=[0,1/4) hit={hit_g_j0} prime={prime_g_j0} (all in Jc); "
        f"J=[1/2,3/4) P(hit|J)={hit_g_jhi_in} P(hit|Jc)={hit_g_jhi_out}"
    )

    # Reject paying/shifting the common zeroth point twice independently across rows (b=2, c=4).
    p2 = sum(w for ell, w in enumerate(weights_leb)
             if sum(1 for pw in powers[2] if ((4 * pw * ell) // mesh) % 4 == 0) >= 2)
    p4 = sum(w for ell, w in enumerate(weights_leb)
             if sum(1 for pw in powers[4] if ((4 * pw * ell) // mesh) % 4 == 0) >= 2)
    # Use coprime pair (3, 5) at N=3 so positive digits don't share powers, isolating shared y_0!
    p3 = sum(w for ell, w in enumerate(weights_leb)
             if sum(1 for pw in powers[3] if ((4 * pw * ell) // mesh) % 4 == 0) >= 2)
    p5 = sum(w for ell, w in enumerate(weights_leb)
             if sum(1 for pw in powers[5] if ((4 * pw * ell) // mesh) % 4 == 0) >= 2)
    p35 = sum(w for ell, w in enumerate(weights_leb)
              if sum(1 for pw in powers[3] if ((4 * pw * ell) // mesh) % 4 == 0) >= 2
              and sum(1 for pw in powers[5] if ((4 * pw * ell) // mesh) % 4 == 0) >= 2)
    require(p2 == Q(3, 16) and p4 == Q(5, 32) and p35 > p3 * p5,
            "denominator-multiple and shared zeroth observation controls")
    lines.append(
        f"digit-overlap & shared-y0 controls: P(X2)={p2} != a3={p4}=P(X4); "
        f"P(X3=X5=1)={p35} > P(X3)P(X5)={p3 * p5}"
    )
    return lines, weights_leb, powers, mesh


def build_orders(limit=32):
    natural = tuple(range(2, limit + 1))
    composites = {a * b for a in natural for b in natural}
    primes = tuple(sorted(set(natural) - composites))
    powers = set()
    for a in natural:
        val = a * a
        while val <= limit:
            powers.add(val)
            val *= a
    powers_t = tuple(sorted(powers))
    nonpowers = [b for b in range(limit, 1, -1) if b not in powers]
    mixed = []
    for idx in range(min(8, len(nonpowers))):
        mixed.extend((2 ** (idx + 1), nonpowers[idx]))
    return {
        "natural": natural,
        "primes": primes,
        "powers": powers_t,
        "mixed": tuple(mixed),
    }


def first_failure(x, bases, lengths, kind, eps_num=1, eps_den=2):
    for rank, b in enumerate(bases, 1):
        best = max(checked_margin(x, b, n, kind, eps_num, eps_den) for n in lengths)
        if best > 0:
            prev_max = 0 if rank == 1 else max(bases[:rank - 1])
            return rank, b, prev_max, best
    return 0, 0, max(bases), None


def module2_exact_searches_and_ties():
    """Exact small searches across instantaneous vs bounded-persistent and 4 orders."""
    lines = ["[2] Exact instantaneous vs bounded-persistent searches and boundary ties"]
    orders = build_orders(32)
    # Four shifted-grid rationals + two exact Cantor G(y_w) rationals (w_1=0 and w_1=2).
    sources = (
        ("grid_q0", Q(37, 512)),
        ("grid_q1", Q(128 + 53, 512)),
        ("grid_q2", Q(256 + 71, 512)),
        ("grid_q3", Q(384 + 99, 512)),
        ("cantor_G_w0", Q(1, 1 + Q(2, 3 ** 9))),
        ("cantor_G_w2", Q(1, 1 + Q(2, 3) + Q(2, 3 ** 9))),
    )
    inst_hits = 0
    pers_hits = 0
    strict_pers_gains = 0
    for sname, x in sources:
        for oname, bases in orders.items():
            for kind in ("positive", "star", "extreme"):
                r_i, b_i, pm_i, _ = first_failure(x, bases, (6,), kind)
                r_p, b_p, pm_p, _ = first_failure(x, bases, (6, 7, 8), kind)
                if r_i > 0:
                    inst_hits += 1
                    require(0 < r_p <= r_i, "persistence failed to precede instantaneous")
                    if r_p < r_i:
                        strict_pers_gains += 1
                if r_p > 0:
                    pers_hits += 1
                if sname in ("grid_q0", "cantor_G_w0", "cantor_G_w2") and oname in ("natural", "mixed"):
                    tag_i = f"R={r_i}(b={b_i},prev={pm_i})" if r_i else "CENS"
                    tag_p = f"R={r_p}(b={b_p},prev={pm_p})" if r_p else "CENS"
                    lines.append(f"{sname} {oname} {kind}: inst={tag_i} pers6..8={tag_p}")
    require(pers_hits >= inst_hits > 0 and strict_pers_gains > 0,
            "expected strict persistent rank reductions")
    lines.append(
        f"totals across 72 (source,order,test) triples: inst_hits={inst_hits} "
        f"pers_hits={pers_hits} strict_pers_gains={strict_pers_gains}"
    )

    # Boundary-jump and strict-vs-equality tie controls.
    require(checked_margin(Q(1, 2), 2, 2, "star") == 0, "half base-2 star tie")
    require(checked_margin(Q(1, 2), 2, 2, "extreme") == 0, "half base-2 extreme tie")
    require(checked_margin(Q(1, 2), 3, 2, "star") == 0, "half base-3 star tie")
    require(checked_margin(Q(1, 2), 3, 2, "extreme") == Q(1, 2), "half base-3 extreme hit")
    require(checked_margin(Q(1, 8), 4, 4, "positive") == 0, "eighth base-4 positive tie")
    require(checked_margin(Q(1, 8), 8, 4, "positive") == Q(1, 4), "eighth base-8 positive hit")
    # Jump of W(t) at x = 1/4 for J = [0, 1/4): x_left = 1/4 - 1/2^16 vs x_right = 1/4.
    x_left = Q(1, 4) - Q(1, 2 ** 16)
    x_right = Q(1, 4)
    # At base 4, N=3, eps=1/4 (k_3 = 2): {4^i * 1/4} = (1/4, 0, 0) has 2 hits in [0,1/4) -> FAIL,
    # Wait: for x_left = 1/4 - 2^-16, y_0 in J, y_1 = 1 - 4*2^-16 not in J, y_2 = 1 - 16*2^-16 not in J -> 1 hit (PASS)!
    m_left = checked_margin(x_left, 4, 3, "positive", 1, 4)
    m_right = checked_margin(x_right, 4, 3, "positive", 1, 4)
    require(m_left < 0 < m_right, "boundary jump across x=1/4")
    lines.append(
        f"boundary jump at 1/4 (b=4,N=3,eps=1/4): margin(1/4-2^-16)={m_left}, margin(1/4)={m_right}"
    )
    return lines


def exact_fixed_ratios(n, p, eps):
    q = p + eps
    k_n = int(n * q) + 1
    a_n = sum(comb(n, j) * (p ** j) * ((1 - p) ** (n - j)) for j in range(k_n, n + 1))
    r1 = sum(comb(n - 1, j) * (p ** j) * ((1 - p) ** (n - 1 - j))
             for j in range(max(0, k_n - 1), n))
    r0 = sum(comb(n - 1, j) * (p ** j) * ((1 - p) ** (n - 1 - j))
             for j in range(k_n, n))
    require(p * r1 + (1 - p) * r0 == a_n, "total probability identity")
    return k_n, a_n, r1 / a_n, r0 / a_n


def persistent_fixed_dp(n_start, horizon, p, eps):
    """Exact rational Markov DP for persistent fixed-interval ratios over [N, N+M]."""
    q = p + eps

    def req(m):
        return int(m * q) + 1

    # Conditional on y_0 in J (s=1) vs y_0 not in J (s=0).
    out = {}
    for s in (1, 0):
        # Distribution over surviving counts < req(n_start) at length n_start.
        k0 = req(n_start)
        surv = {}
        hit_prob = Q(0)
        for j in range(n_start):
            prob = comb(n_start - 1, j) * (p ** j) * ((1 - p) ** (n_start - 1 - j))
            cnt = j + s
            if cnt >= k0:
                hit_prob += prob
            else:
                surv[cnt] = surv.get(cnt, Q(0)) + prob
        for step in range(1, horizon + 1):
            m = n_start + step
            km = req(m)
            nxt = {}
            for cnt, prob in surv.items():
                for bit, bp in ((1, p), (0, 1 - p)):
                    nc = cnt + bit
                    if nc >= km:
                        hit_prob += prob * bp
                    else:
                        nxt[nc] = nxt.get(nc, Q(0)) + prob * bp
            surv = nxt
        require(hit_prob + sum(surv.values()) == 1, "DP total mass")
        out[s] = hit_prob
    a_pers = p * out[1] + (1 - p) * out[0]
    return a_pers, out[1] / a_pers, out[0] / a_pers


def module3_predictor_ratios_and_monotonicity():
    """Exact predictor ratios, lattice defects, persistent DP, and scan monotonicity."""
    lines = ["[3] Predictor ratios, lattice defects, persistent DP, and scan monotonicity"]
    p, eps = Q(1, 4), Q(1, 2)
    w1, w0 = (p + eps) / p, (1 - p - eps) / (1 - p)
    require((w1, w0) == (Q(3), Q(1, 3)), "limiting weights")

    prev_err = None
    for base_n in (20, 40, 60):
        row_items = []
        max_err = Q(0)
        for rem in range(4):
            n = base_n + rem
            defect = 1 - ((n * (p + eps)) - int(n * (p + eps)))
            _, _, ratio1, ratio0 = exact_fixed_ratios(n, p, eps)
            max_err = max(max_err, abs(ratio1 - w1), abs(ratio0 - w0))
            row_items.append(f"N={n}(d={defect}):({ratio1 - w1},{ratio0 - w0})")
        if prev_err is not None:
            require(max_err < prev_err, "predictor convergence stalled")
        prev_err = max_err
    _, a61, r1_61, r0_61 = exact_fixed_ratios(61, p, eps)
    _, a64, r1_64, r0_64 = exact_fixed_ratios(64, p, eps)
    require(abs(r1_61 - 3) < Q(1, 15) and abs(r0_64 - Q(1, 3)) < Q(1, 20),
            "fixed instantaneous ratio accuracy")
    lines.append(
        f"inst fixed ratios (p=1/4,eps=1/2): N=61(d=1/4) r1/a={r1_61}, r0/a={r0_61}; "
        f"N=64(d=1) r1/a={r1_64}, r0/a={r0_64}"
    )

    a_p0, rp1_0, rp0_0 = persistent_fixed_dp(16, 0, p, eps)
    a_p8, rp1_8, rp0_8 = persistent_fixed_dp(16, 8, p, eps)
    require(a_p8 > a_p0 and abs(rp1_8 - 3) < Q(1, 3) and abs(rp0_8 - Q(1, 3)) < Q(1, 6),
            "persistent DP ratio check")
    lines.append(
        f"pers fixed DP (N=16,M=8): a_pers/a_inst={a_p8 / a_p0} r1/a={rp1_8} r0/a={rp0_8}"
    )

    # Mixture curvature identity: Var_mu(W) = beta * (1 - beta) * (w1 - w0)^2.
    for beta in (Q(0), Q(1, 4), Q(1, 2), Q(1)):
        ew = beta * w1 + (1 - beta) * w0
        ew2 = beta * w1 * w1 + (1 - beta) * w0 * w0
        curv = ew2 - ew * ew
        require(curv == beta * (1 - beta) * (w1 - w0) ** 2, "curvature formula")
        require((curv == 0) == (beta in (Q(0), Q(1))), "degenerate mixture characterization")

    # Discrete post-zero cyclic uniform mesh M=18 at N=3, eps=1/2:
    # verify r_N^+(t) nonincreasing, r_N^-(t) nondecreasing, r_N^ext(t) constant!
    m_grid = 18
    denom = m_grid
    post = list(range(m_grid))
    t_grid = list(range(m_grid))
    r_init = []
    r_term = []
    r_ext = []
    for t0 in t_grid:
        c_init = 0
        c_term = 0
        c_ext = 0
        for u1 in post:
            for u2 in post:
                pts = sorted((t0, u1, u2))
                up = max(idx * denom - 3 * z for idx, z in enumerate(pts, 1))
                dn = max(3 * z - (idx - 1) * denom for idx, z in enumerate(pts, 1))
                if Q(up, 3 * denom) > Q(1, 2):
                    c_init += 1
                if Q(dn, 3 * denom) > Q(1, 2):
                    c_term += 1
                if margin_direct_spans([t0, u1, u2], denom, "extreme", 1, 2) > 0:
                    c_ext += 1
        r_init.append(Q(c_init, m_grid * m_grid))
        r_term.append(Q(c_term, m_grid * m_grid))
        r_ext.append(Q(c_ext, m_grid * m_grid))
    require(all(r_init[i] >= r_init[i + 1] for i in range(len(t_grid) - 1)),
            "initial star predictor not nonincreasing")
    require(all(r_term[i] <= r_term[i + 1] for i in range(len(t_grid) - 1)),
            "terminal star predictor not nondecreasing")
    require(len(set(r_ext)) == 1 and r_ext[0] > 0,
            "extreme predictor not rotation-invariant")
    lines.append(
        f"scan mesh N=3,M=18: r_init[0..end]=({r_init[0]}..{r_init[-1]}) nonincreasing; "
        f"r_term[0..end]=({r_term[0]}..{r_term[-1]}) nondecreasing; r_ext={r_ext[0]} constant"
    )
    return lines


def module4_cantor_sigma_and_barriers():
    """Exact parameter certifications for sigma=1/36 and universal sqrt-log barriers."""
    lines = ["[4] Parameter inequalities for sigma=1/36 and sqrt-log barriers"]
    sigma = Q(1, 36)
    theta = Q(1, 72)
    require(0 < theta < sigma, "Holder exponent ordering")

    # GF-665 curvature constants for H(y)=sqrt(1+y) and G(y)=1/(1+y) on [0,1].
    # H''(y) = -1 / (4*(1+y)^(3/2)) => c1 = 1 / (8*sqrt(2)), c1^-2 = 128 => ceil(1/c1) = 12.
    require(11 * 11 < 128 < 12 * 12, "ceil(1/c1) check")
    ceil_inv_c1 = 12
    d1_curv = Q(1, 4)
    ceil_27_d1 = 7
    require(ceil_27_d1 - 1 < 27 * d1_curv <= ceil_27_d1, "ceil(27*D1) check")
    k_h = 130 * (2 + ceil_inv_c1) * (2 + ceil_27_d1)
    a_h = 2 * (k_h + int(108 * d1_curv))

    c2_curv = Q(1, 4)
    ceil_inv_c2 = int(1 / c2_curv)
    d2_curv = 2
    ceil_27_d2 = 27 * d2_curv
    k_g = 130 * (2 + ceil_inv_c2) * (2 + ceil_27_d2)
    a_g = 2 * (k_g + 108 * d2_curv)
    require((k_h, a_h, k_g, a_g) == (16380, 32814, 43680, 87792),
            "GF-665 Fourier constants")
    require(Q(9, 10) ** 12 < Q(1, 3) and 3 < 2 ** 12,
            "GF-665 1/36 decay exponent inequalities")
    lines.append(f"GF-665 sigma=1/36 constants: A_H={a_h} (K={k_h}), A_G={a_g} (K={k_g})")

    # Small-base residue step D_0 in E0 sec 3 at sigma=1/36, K_0=2, C_0=4, delta=1/32.
    k0_maj = 2
    c0_maj = 4
    delta = Q(1, 32)
    ln2_lo, ln2_hi = log_bounds(2)
    ln_c0_lo, ln_c0_hi = log_bounds(c0_maj)
    # Require 2^D_0 > K_0 and ln(C_0)/D_0 < sigma * delta * ln(2) / 2.
    rhs_lo = sigma * delta * ln2_lo / 2
    d0_step = int(ln_c0_hi / rhs_lo) + 1
    require((2 ** d0_step) > k0_maj and Q(ln_c0_hi, d0_step) < rhs_lo,
            "small-base residue step D_0 failed")
    lines.append(f"sec 3 small-base residue step at sigma=1/36,K0=2,C0=4,delta=1/32: D0={d0_step}")

    # Shift bandwidth and d=1 frequency-cost vs rare-event volume at sigma=1/36, B=4:
    # D_1 * theta > B + 12 = 16 => D_1 = 1153.
    b_pow = 4
    d1_shift = int((b_pow + 12) / theta) + 1
    require(d1_shift == 1153 and d1_shift * theta > b_pow + 12, "shift exponent D_1")
    # For J=[0,1/4), eps=1/2: L = D(3/4 || 1/4) = (3/4)*ln(3).
    ln3_lo, ln3_hi = log_bounds(3)
    l_rate_lo, l_rate_hi = Q(3, 4) * ln3_lo, Q(3, 4) * ln3_hi
    # With xi < L (take xi = 1/4 < L), global TV rate sigma*xi = 1/144 < k*L for every k>=1,
    # proving TV without rare-event volume O(a_N^k) fails, while rare-event integration succeeds!
    xi = Q(1, 4)
    require(xi < l_rate_lo and sigma * xi < l_rate_lo,
            "TV vs rare-event rate comparison")
    # Explicit onset N_0 where (k*d + 1)*ln(2*K + 1) < (1/2)*sigma*xi*N*d for ALL d >= 1 at k=2:
    # Note M = N^1155, K = N*(M-1) < N^1156, 2K+1 <= 3*N^1156.
    # Test N_0 = 2^25 = 33554432: (2*1 + 1)*ln(3 * 2^(25*1156)) = 3*(ln 3 + 28900*ln 2).
    n0 = 2 ** 25
    lhs_deg_hi = 3 * (ln3_hi + 25 * 1156 * ln2_hi)
    rhs_decay_lo = Q(1, 2) * sigma * xi * n0
    require(lhs_deg_hi < rhs_decay_lo, "d=1 bandwidth vs polynomial decay onset")
    lines.append(
        f"d=1 rare-event check (B=4,D1={d1_shift},xi={xi}): sigma*xi={sigma * xi} < L_lo "
        f"(global TV fails), while at N=2^25 deg_cost<{int(lhs_deg_hi)+1} < {int(rhs_decay_lo)}=decay/2"
    )

    # Universal sqrt-log class main-shell bandwidth barrier at d=N:
    # K >= N => (2K+1)^N >= (2N+1)^N => log row count = N*ln(2N+1), beating A*sqrt(L)*N for every fixed A
    # past 2N+1 > exp(A*sqrt(L)). Certify at A=4, L<=1 for N=2^8=256: ln(513) > 4.
    ln513_lo, _ = log_bounds(513)
    require(ln513_lo > 4, "sqrt-log bandwidth barrier witness")
    lines.append("sqrt-log barrier control (A=4,N=256): ln(2N+1) > 6 > 4 >= A*sqrt(L)")
    return lines


def det_fraction(mat):
    """Exact determinant over Q by Gaussian elimination."""
    m = len(mat)
    grid = [[Q(v) for v in row] for row in mat]
    sign = 1
    for col in range(m):
        piv = None
        for r in range(col, m):
            if grid[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Q(0)
        if piv != col:
            grid[col], grid[piv] = grid[piv], grid[col]
            sign = -sign
        pval = grid[col][col]
        for r in range(col + 1, m):
            fac = grid[r][col] / pval
            for c in range(col, m):
                grid[r][c] -= fac * grid[col][c]
    ans = Q(sign)
    for idx in range(m):
        ans *= grid[idx][idx]
    return ans


def module5_near_relations_vandermonde_and_moments():
    """Near-relation scans, generalized Vandermonde bounds, Stirling & 4th moments."""
    lines = ["[5] Near-relations, generalized Vandermonde, and 4th-moment identities"]

    # 1. Exact k=2 near-relation scan on (7,19,31,43,56,68,80,92), K=1, N=4,
    # threshold T_d = 5^d (includes exact mixed-power relation 7^2 + 7 - 56 = 0)!
    bases = (7, 19, 31, 43, 56, 68, 80, 92)
    k_deg = 1
    rows = list(product((-1, 0, 1), repeat=3))
    near_direct = 0
    near_bisect = 0
    single_row_bad = 0
    for b in bases:
        for r1 in rows:
            if any(r1):
                d = max(idx + 1 for idx, c in enumerate(r1) if c != 0)
                val = sum(c * (b ** (idx + 1)) for idx, c in enumerate(r1))
                if abs(val) < (5 ** d) + k_deg + 1:
                    single_row_bad += 1
    require(single_row_bad == 0, "single large row had near-relation")

    for b in bases:
        for c in bases:
            found_direct = False
            for r1 in rows:
                for r2 in rows:
                    if not any(r1) and not any(r2):
                        continue
                    d = max([idx + 1 for idx, v in enumerate(r1) if v != 0]
                            + [idx + 1 for idx, v in enumerate(r2) if v != 0])
                    s_pos = (sum(v * (b ** (idx + 1)) for idx, v in enumerate(r1))
                             + sum(v * (c ** (idx + 1)) for idx, v in enumerate(r2)))
                    if abs(s_pos) <= 5 ** d:
                        found_direct = True
                        break
                if found_direct:
                    break
            found_bisect = False
            for d in (1, 2, 3):
                sub = list(product((-1, 0, 1), repeat=d))
                vals_c = sorted(sum(v * (c ** (idx + 1)) for idx, v in enumerate(rc))
                                for rc in sub)
                vals_c_top = sorted(sum(v * (c ** (idx + 1)) for idx, v in enumerate(rc))
                                    for rc in sub if rc[-1] != 0)
                for rb in sub:
                    sb = sum(v * (b ** (idx + 1)) for idx, v in enumerate(rb))
                    pool = vals_c if rb[-1] != 0 else vals_c_top
                    lo = bisect_left(pool, -(5 ** d) - sb)
                    hi = bisect_right(pool, (5 ** d) - sb)
                    if lo < hi:
                        found_bisect = True
                        break
                if found_bisect:
                    break
            require(found_direct == found_bisect, "direct vs bisect near-relation mismatch")
            if found_direct:
                near_direct += 1
            if found_bisect:
                near_bisect += 1
    require(8 < near_direct == near_bisect < 32,
            "near-relation pair count not nontrivial-sparse")

    # Distinct vs repeated-base k=3 scan on (7, 31, 56, 80), positive times i=1,2 (N=3), T_d=4^d.
    bases3 = (7, 31, 56, 80)
    rows2 = list(product((-1, 0, 1), repeat=2))
    distinct_k3 = 0
    distinct_near_k3 = 0
    repeated_k3 = 0
    repeated_near_k3 = 0
    for b1, b2, b3 in product(bases3, repeat=3):
        is_distinct = len({b1, b2, b3}) == 3
        if is_distinct:
            distinct_k3 += 1
        else:
            repeated_k3 += 1
        hit3 = False
        for r1 in rows2:
            for r2 in rows2:
                for r3 in rows2:
                    if not (any(r1) or any(r2) or any(r3)):
                        continue
                    d = max([idx + 1 for idx, v in enumerate(r1) if v != 0]
                            + [idx + 1 for idx, v in enumerate(r2) if v != 0]
                            + [idx + 1 for idx, v in enumerate(r3) if v != 0])
                    s_pos = (sum(v * (b1 ** (idx + 1)) for idx, v in enumerate(r1))
                             + sum(v * (b2 ** (idx + 1)) for idx, v in enumerate(r2))
                             + sum(v * (b3 ** (idx + 1)) for idx, v in enumerate(r3)))
                    if abs(s_pos) <= 4 ** d:
                        hit3 = True
                        break
                if hit3:
                    break
            if hit3:
                break
        if is_distinct and hit3:
            distinct_near_k3 += 1
        elif (not is_distinct) and hit3:
            repeated_near_k3 += 1
    require(repeated_near_k3 == repeated_k3 == 40 and 0 < distinct_near_k3 < distinct_k3 == 24,
            "k=3 repeated vs distinct near-relation split")
    lines.append(
        f"near-relation scans: k=2 near={near_direct}/64 (off_diag={near_direct - 8}); "
        f"k=3 on (7,31,56,80) distinct_near={distinct_near_k3}/24, repeated_near={repeated_near_k3}/40"
    )

    # 2. Oriented smaller-partner width across mixed scales (GF-684 / E0 sec 6, d >= 2):
    # |u*b^i - v*c^j| <= (3*K/(c-1))*(b^i + c^j) => j*|c2 - c1| <= 48*K for c1, c2 < b.
    mixed_bases = (16, 17, 18, 25, 27, 32, 64, 81, 125, 128, 243, 256)
    max_scaled_gap = 0
    witness_pairs = 0
    for b in mixed_bases:
        for i in (1, 2, 3, 4):
            for j in (2, 3, 4):
                for u in (1, 2):
                    for v in (1, 2):
                        partners = []
                        for c in mixed_bases:
                            if c >= b:
                                continue
                            lhs = abs(u * (b ** i) - v * (c ** j)) * (c - 1)
                            rhs = 3 * 2 * ((b ** i) + (c ** j))
                            if lhs <= rhs:
                                partners.append(c)
                        if partners:
                            witness_pairs += len(partners)
                            gap = j * (max(partners) - min(partners))
                            require(gap <= 48 * 2, "oriented partner width exceeded")
                            max_scaled_gap = max(max_scaled_gap, gap)
    require(witness_pairs > 0, "expected mixed-scale near witnesses")
    lines.append(
        f"mixed-scale oriented partners (K=2,d>=2): witnesses={witness_pairs}, "
        f"max j*(c_max-c_min)={max_scaled_gap} <= 96"
    )

    # 3. Generalized Vandermonde determinant lower bound (GF-690 eq (6) / E0 sec 5):
    # For 0 < delta <= z_1 < ... < z_m, 0 = n_1 < ... < n_m <= M:
    # |det(z_l^(n_r))| >= (1 / prod_{r=1}^{m-1} r!) * delta^(m*M) * prod_{l<l'} (z_{l'} - z_l).
    for bases_v, exps in (((10, 11, 13), (0, 2, 5)),
                          ((20, 21, 23, 25), (0, 1, 3, 6))):
        m = len(bases_v)
        ba = bases_v[-1]
        nodes = [Q(b, ba) for b in bases_v]
        delta_v = nodes[0]
        m_top = exps[-1]
        mat = [[z ** e for z in nodes] for e in exps]
        det_val = abs(det_fraction(mat))
        vdm = Q(1)
        for l1 in range(m):
            for l2 in range(l1 + 1, m):
                vdm *= nodes[l2] - nodes[l1]
        denom_fac = 1
        for r in range(1, m):
            for t in range(1, r + 1):
                denom_fac *= t
        floor_val = Q(1, denom_fac) * (delta_v ** (m * m_top)) * vdm
        require(det_val >= floor_val > 0, "generalized Vandermonde lower bound failed")
    lines.append("generalized Vandermonde m=3,4 nonconsecutive-exponent bounds certified")

    # 4. Stirling falling-factorial decomposition of Z^4 and Binomial 4th central moment.
    for z in range(10):
        f1 = z
        f2 = z * (z - 1)
        f3 = f2 * (z - 2)
        f4 = f3 * (z - 3)
        require(z ** 4 == f4 + 6 * f3 + 7 * f2 + f1, "Stirling S(4,.) identity")
    for m_trials in (5, 12, 25):
        for p_hit in (Q(1, 10), Q(1, 4), Q(3, 7)):
            u_mean = m_trials * p_hit
            mom4 = sum(comb(m_trials, j) * (p_hit ** j) * ((1 - p_hit) ** (m_trials - j))
                       * ((j - u_mean) ** 4) for j in range(m_trials + 1))
            exact_formula = (u_mean * (1 - p_hit) * (1 - 3 * p_hit * (1 - p_hit))
                             + 3 * m_trials * (m_trials - 1) * (p_hit ** 2) * ((1 - p_hit) ** 2))
            require(mom4 == exact_formula <= u_mean + 3 * (u_mean ** 2),
                    "binomial 4th central moment bound")
    lines.append("Stirling Z^4 falling-factorial and binomial E[(U-u)^4] <= u + 3u^2 certified")
    return lines


def expect_rejection(fn, label):
    try:
        fn()
    except ValueError:
        return label
    raise ValueError(f"corruption not rejected: {label}")


def module6_negative_controls(weights_leb, powers, mesh):
    """Deliberate corruptions that must raise ValueError."""
    lines = ["[6] Deliberate corruption and negative-control rejections"]
    rejected = []

    # 1. Paying/shifting the common zeroth point twice independently on (3, 5).
    def bad_double_shift():
        p3 = sum(w for ell, w in enumerate(weights_leb)
                 if sum(1 for pw in powers[3] if ((4 * pw * ell) // mesh) % 4 == 0) >= 2)
        p5 = sum(w for ell, w in enumerate(weights_leb)
                 if sum(1 for pw in powers[5] if ((4 * pw * ell) // mesh) % 4 == 0) >= 2)
        p35 = sum(w for ell, w in enumerate(weights_leb)
                  if sum(1 for pw in powers[3] if ((4 * pw * ell) // mesh) % 4 == 0) >= 2
                  and sum(1 for pw in powers[5] if ((4 * pw * ell) // mesh) % 4 == 0) >= 2)
        require(p35 == p3 * p5, "assumed independent zeroth points")

    rejected.append(expect_rejection(bad_double_shift, "double_shifted_y0"))

    # 2. Claiming nondegenerate two-component curvature when mu(J) = 0.
    def bad_zero_mass_mixture():
        beta = Q(0)
        curv = beta * (1 - beta) * (Q(3) - Q(1, 3)) ** 2
        require(curv > 0, "claimed two-component curvature at mu(J)=0")

    rejected.append(expect_rejection(bad_zero_mass_mixture, "degenerate_mu_J_zero"))

    # 3. Global total-variation bound at sigma=1/36, d=1 without rare-event volume O(a_N^k).
    def bad_global_tv_at_d1():
        sigma = Q(1, 36)
        l_lo, _ = log_bounds(3)
        l_lo *= Q(3, 4)
        xi = Q(1, 4)  # admissible xi < L
        require(sigma * xi > l_lo, "claimed global TV beats a_N without volume factor")

    rejected.append(expect_rejection(bad_global_tv_at_d1, "global_tv_without_volume"))

    # 4. Weakening strict failure > to >= at x=1/2, b=2, N=2.
    def bad_weak_inequality():
        m = checked_margin(Q(1, 2), 2, 2, "extreme")
        require(not (m >= 0), "weak inequality passed tie")

    rejected.append(expect_rejection(bad_weak_inequality, "weak_tie_inequality"))

    # 5. Reversing the oriented near-partner bound (counting larger b per fixed smaller c=10).
    def bad_reverse_partner_bound():
        # GF-684 sec 4: c=10, j=5, b = 10^5 + sum_{l=1}^4 d_l 10^l, d_l in {-1,0,1} -> 81 exact partners!
        c = 10
        partners = set()
        for digits in product((-1, 0, 1), repeat=4):
            b = (10 ** 5) + sum(d * (10 ** (idx + 1)) for idx, d in enumerate(digits))
            # Exact relation: 1*b^1 - 1*c^5 - sum d_l c^l = 0.
            rem = b - (c ** 5) - sum(d * (c ** (idx + 1)) for idx, d in enumerate(digits))
            require(rem == 0, "broken witness")
            partners.add(b)
        # At K=1, j=5, forward per-(i,j,u,v) bound is 1 + 48*1 // 5 = 10 < 81.
        require(len(partners) <= 1 + (48 * 1) // 5, "reverse partner count exceeded forward bound")

    rejected.append(expect_rejection(bad_reverse_partner_bound, "reverse_partner_count"))

    # 6. Omitting repeated-base Stirling diagonal terms in Z^4 (treating Z^4 as (Z)_4).
    def bad_omit_stirling_diagonals():
        z = 3
        require(z ** 4 == z * (z - 1) * (z - 2) * (z - 3), "dropped Stirling diagonals")

    rejected.append(expect_rejection(bad_omit_stirling_diagonals, "missing_stirling_diagonals"))

    # 7. Violating 2^D_0 > K_0 in sec 3 at b=2, K_0=2, D_0=1 (spurious zero frequency 2*2^1 - 2^2 = 0).
    def bad_small_base_step():
        b, k0, d0 = 2, 2, 1
        zero_rows = [row for row in product(range(-k0, k0 + 1), repeat=2)
                     if any(row) and row[0] * (b ** d0) + row[1] * (b ** (2 * d0)) == 0]
        require(not zero_rows, "spurious zero frequency at b=2, D_0=1")

    rejected.append(expect_rejection(bad_small_base_step, "violated_2_pow_D0_gt_K0"))

    require(len(rejected) == 7, "unexpected negative-control count")
    lines.append("rejected corruptions (7/7): " + ", ".join(rejected))
    return lines


def build_transcript():
    out = ["Phase 96 Package E (Fluctuations) exact zero-float verification transcript"]
    m1_lines, weights_leb, powers, mesh = module1_continuum_and_cantor_controls()
    out.extend(m1_lines)
    out.extend(module2_exact_searches_and_ties())
    out.extend(module3_predictor_ratios_and_monotonicity())
    out.extend(module4_cantor_sigma_and_barriers())
    out.extend(module5_near_relations_vandermonde_and_moments())
    out.extend(module6_negative_controls(weights_leb, powers, mesh))
    out.append("ALL CHECKS PASSED")
    return ("\n".join(out) + "\n").encode("ascii")


def main(argv):
    check_target = None
    if len(argv) == 3 and argv[1] == "--check":
        check_target = Path(argv[2])
    elif len(argv) != 1:
        raise SystemExit("usage: verify.py [--check FILE]")
    result = build_transcript()
    if check_target is not None:
        try:
            expected = check_target.read_bytes()
        except OSError as exc:
            raise SystemExit(f"transcript mismatch: {exc}") from exc
        if expected != result:
            raise SystemExit("transcript mismatch")
    sys.stdout.buffer.write(result)


if __name__ == "__main__":
    main(sys.argv)
