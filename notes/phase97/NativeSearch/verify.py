"""Exact two-gap discrepancy verifier, quadratic conjugate-trace search, and controls."""

from fractions import Fraction as F
from math import comb, factorial, isqrt
import sys


KEYS = ("BC-01", "BC-04", "BC-08", "BC-09", "BC-16")


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def reject(reason, action):
    try:
        action()
    except ValueError as exc:
        require(exc.args == (reason,), "wrong rejection: " + str(exc))
        return
    raise ValueError("accepted corruption: " + reason)


def floor_frac(z):
    return z.numerator // z.denominator


def ceil_div(num, den):
    return -((-num) // den)


def ceil_frac(z):
    return ceil_div(z.numerator, z.denominator)


def frac_mod1(z):
    return F(z.numerator % z.denominator, z.denominator)


def inv_frac(z):
    require(z.numerator != 0, "zero reciprocal")
    return F(z.denominator, z.numerator)


def midpoint(interval):
    lo, hi = interval
    return F(lo.numerator * hi.denominator + hi.numerator * lo.denominator,
             2 * lo.denominator * hi.denominator)


def bracket(u, v):
    return (u, v) if u <= v else (v, u)


def native_enclosure(key, t):
    require(t >= 1, "precision")
    scale = 1 << t
    if key in ("BC-01", "BC-04"):
        a, b = 1, 1
        for n in range(1, 2 * t + 8):
            c, d = (a + 2 * b, a + b) if key == "BC-01" else (a + b, a)
            if b * d >= scale:
                return bracket(F(a, b), F(c, d)), n
            a, b = c, d
        raise ValueError("native quadratic budget")
    if key == "BC-16":
        a, b = 1, 1
        for n in range(1, t + 6):
            a, b = n * a + 1, n * b
            if (n + 1) * b >= 2 * scale:
                lo = F(a, b)
                return (lo, lo + F(2, (n + 1) * b)), n
        raise ValueError("native e budget")
    guard = (8 * (t + 8)).bit_length() + 4
    mesh = 1 << (t + guard)
    if key == "BC-09":
        lo = hi = 0
        p3 = 3
        for k in range(t + 6):
            den = (2 * k + 1) * p3
            if k >= 1 and 9 * (1 << (t + 2)) <= 4 * den:
                hi += ceil_div(9 * mesh, 4 * den)
                return (F(lo, mesh), F(hi, mesh)), k
            lo += (2 * mesh) // den
            hi += ceil_div(2 * mesh, den)
            p3 *= 9
        raise ValueError("native ln2 budget")
    if key == "BC-08":
        lo = hi = 0
        p5, p239 = 5, 239
        for k in range(t + 6):
            d5 = (2 * k + 1) * p5
            d239 = (2 * k + 1) * p239
            if k >= 2 and k % 2 == 0:
                if (16 * d239 + 4 * d5) * (1 << (t + 2)) <= d5 * d239:
                    hi += ceil_div(16 * mesh, d5)
                    lo -= ceil_div(4 * mesh, d239)
                    return (F(lo, mesh), F(hi, mesh)), k
            sign = 1 if k % 2 == 0 else -1
            lo += (sign * 16 * mesh) // d5 + (-sign * 4 * mesh) // d239
            hi += ceil_div(sign * 16 * mesh, d5) + ceil_div(-sign * 4 * mesh, d239)
            p5 *= 25
            p239 *= 239 * 239
        raise ValueError("native pi budget")
    raise ValueError("unknown key")


def independent_enclosure(key, t):
    require(t >= 1, "precision")
    scale = 1 << t
    if key == "BC-01":
        r = isqrt(2 * scale * scale)
        return (F(r, scale), F(r + 1, scale)), t
    if key == "BC-04":
        r = isqrt(5 * scale * scale)
        return (F(scale + r, 2 * scale), F(scale + r + 1, 2 * scale)), t
    if key == "BC-16":
        a0, b0, a1, b1 = 1, 1, -1, -3
        fac = 1
        p4 = 4
        for n in range(1, t + 6):
            a2 = -(4 * n + 2) * a1 + a0
            b2 = -(4 * n + 2) * b1 + b0
            require(a1 * b2 - a2 * b1 == ((-1) ** (n - 1)) * 2, "pade wronskian")
            a0, b0, a1, b1 = a1, b1, a2, b2
            fac *= n + 1
            p4 *= 4
            if p4 * fac * abs(a1) >= 3 * scale:
                require(a1 != 0, "pade denominator")
                u = F(b1, a1)
                v = F(b1 * p4 * fac + 3, a1 * p4 * fac)
                return bracket(u, v), n + 1
        raise ValueError("independent e budget")
    guard = (8 * (t + 8)).bit_length() + 4
    mesh = 1 << (t + guard)
    if key == "BC-09":
        lo = hi = 0
        for k in range(1, t + 6):
            den = k << k
            lo += mesh // den
            hi += ceil_div(mesh, den)
            if (k + 1) * (1 << k) >= (1 << (t + 2)):
                hi += ceil_div(mesh, (k + 1) << k)
                return (F(lo, mesh), F(hi, mesh)), k
        raise ValueError("independent ln2 budget")
    if key == "BC-08":
        lo = hi = 0
        p2, p3 = 2, 3
        for k in range(t + 8):
            d2 = (2 * k + 1) * p2
            d3 = (2 * k + 1) * p3
            if k >= 2 and k % 2 == 0:
                if 4 * (d2 + d3) * (1 << (t + 2)) <= d2 * d3:
                    hi += ceil_div(4 * mesh, d2) + ceil_div(4 * mesh, d3)
                    return (F(lo, mesh), F(hi, mesh)), k
            sign = 1 if k % 2 == 0 else -1
            lo += (sign * 4 * mesh) // d2 + (sign * 4 * mesh) // d3
            hi += ceil_div(sign * 4 * mesh, d2) + ceil_div(sign * 4 * mesh, d3)
            p2 *= 4
            p3 *= 9
        raise ValueError("independent pi budget")
    raise ValueError("unknown key")


def check_interval(interval, t, reference):
    lo, hi = interval
    require(F(0) < hi - lo <= F(1, 1 << t), "width")
    require(max(lo, reference[0]) <= min(hi, reference[1]), "source mismatch")


def intersect_intervals(first, second):
    lo = max(first[0], second[0])
    hi = min(first[1], second[1])
    require(lo <= hi, "source mismatch")
    return lo, hi


def dyadic_oracle(interval, p):
    # Given width <= 2^{-(p+1)}, floor lower endpoint to 2^{-(p+1)} grid so |x - z| <= 2^{-p}.
    lo, hi = interval
    require(F(0) < hi - lo <= F(1, 1 << (p + 1)), "insufficient precision")
    num = (lo.numerator << (p + 1)) // lo.denominator
    return num, p + 1


def required_precision(b, n):
    require(b >= 2 and n >= 1, "domain")
    cap_exp = (b - 1).bit_length()
    return (n - 1) * cap_exp + 5


def extreme_rational(points):
    n = len(points)
    require(n >= 1, "empty sample")
    ordered = sorted(points)
    top = max(F(i + 1, n) - y for i, y in enumerate(ordered))
    bot = max(y - F(i, n) for i, y in enumerate(ordered))
    return top + bot


def star_rational(points):
    n = len(points)
    require(n >= 1, "empty sample")
    ordered = sorted(points)
    return max(max(F(i + 1, n) - y, y - F(i, n)) for i, y in enumerate(ordered))


def extreme_grid_num(num, shift, b, n):
    # Returns D_N(num / 2^shift; b) * (N * 2^shift) using exact integers.
    scale = 1 << shift
    mask = scale - 1
    pts = []
    pw = 1
    for _ in range(n):
        pts.append((num * pw) & mask)
        pw *= b
    pts.sort()
    top = max((i + 1) * scale - n * y for i, y in enumerate(pts))
    bot = max(n * y - i * scale for i, y in enumerate(pts))
    return top + bot


def two_gap_eval(num, shift, p, b, n):
    # Certifies circular error <= 1/32 and discrepancy error <= 1/16 before comparing with 3/8.
    require(b >= 2 and n >= 1, "domain")
    require(shift == p + 1 and pow(b, n - 1) <= (1 << (p - 5)), "insufficient precision")
    scale = 1 << shift
    d_num = extreme_grid_num(num, shift, b, n)
    denom = n * scale
    accepted = 8 * d_num > 3 * denom
    # Two-gap status on [D_hat - 1/16, D_hat + 1/16] against 1/4 and 1/2:
    # D_hat - 1/16 > 1/4 <=> 16 * d_num > 5 * denom; D_hat + 1/16 <= 1/4 <=> 16 * d_num <= 3 * denom
    if 16 * d_num > 5 * denom:
        s14 = "GT14"
    elif 16 * d_num <= 3 * denom:
        s14 = "LE14"
    else:
        s14 = "UNDEC14"
    # D_hat - 1/16 > 1/2 <=> 16 * d_num > 9 * denom; D_hat + 1/16 <= 1/2 <=> 16 * d_num <= 7 * denom
    if 16 * d_num > 9 * denom:
        s12 = "GT12"
    elif 16 * d_num <= 7 * denom:
        s12 = "LE12"
    else:
        s12 = "UNDEC12"
    return accepted, F(d_num, denom), s14, s12


def direct_enclosure(interval, b, n, require_star=True):
    lo, hi = interval
    require(b >= 2 and n >= 1 and lo <= hi, "domain")
    amp = pow(b, n - 1) * (hi - lo)
    require(amp < F(1, 2), "insufficient precision")
    mid = midpoint(interval)
    mid_ext = extreme_rational([frac_mod1(mid * pow(b, i)) for i in range(n)])
    circ_lo = max(F(0), mid_ext - amp)
    circ_hi = min(F(1), mid_ext + amp)
    scaled = [(lo * pow(b, i), hi * pow(b, i)) for i in range(n)]
    wraps = any(floor_frac(a) != floor_frac(c) for a, c in scaled)
    if wraps:
        if require_star:
            raise ValueError("CENSORED star wrap")
        return None, (circ_lo, circ_hi)
    alphas = sorted(frac_mod1(a) for a, _ in scaled)
    gammas = sorted(frac_mod1(c) for _, c in scaled)
    star_lo = max(max(F(k, n) - gammas[k - 1], alphas[k - 1] - F(k - 1, n))
                  for k in range(1, n + 1))
    star_hi = min(F(1), max(max(F(k, n) - alphas[k - 1], gammas[k - 1] - F(k - 1, n))
                            for k in range(1, n + 1)))
    ext_lo = max(F(0), (max(F(k, n) - gammas[k - 1] for k in range(1, n + 1))
                        + max(alphas[k - 1] - F(k - 1, n) for k in range(1, n + 1))))
    ext_hi = min(F(1), (max(F(k, n) - alphas[k - 1] for k in range(1, n + 1))
                        + max(gammas[k - 1] - F(k - 1, n) for k in range(1, n + 1))))
    require(max(ext_lo, circ_lo) <= min(ext_hi, circ_hi), "enclosure mismatch")
    return (star_lo, star_hi), (max(ext_lo, circ_lo), min(ext_hi, circ_hi))


def verdict_tag(bounds, threshold, label):
    if bounds is None:
        return "CENSORED_WRAP"
    lo, hi = bounds
    if lo > threshold:
        return "GT" + label
    if hi <= threshold:
        return "LE" + label
    return "UNDEC" + label


def cf_denominators(interval, cap):
    lo, hi = interval
    a, b, c, d = 0, 1, 1, 0
    out = []
    while floor_frac(lo) == floor_frac(hi):
        k = floor_frac(lo)
        a, b, c, d = c, d, a + k * c, b + k * d
        require(abs(a * d - b * c) == 1, "cf determinant")
        if 2 <= d <= cap:
            out.append(d)
        if d > cap or lo == F(k):
            break
        lo, hi = inv_frac(hi - k), inv_frac(lo - k)
    return out


def norm_plus_trace_base(key, cap):
    # Linear-k Lucas trace iteration u_{k+1} = m * u_k - u_{k-1} <= cap (m=6 for sqrt(2), m=3 for phi).
    require(key in ("BC-01", "BC-04") and cap >= 6, "trace domain")
    mult = 6 if key == "BC-01" else 3
    u0, u1 = 2, mult
    steps = 1
    while mult * u1 - u0 <= cap:
        u0, u1 = u1, mult * u1 - u0
        steps += 1
    return u1, steps


def uncapped_trace_base(a_lead, disc, u1_init, n):
    # Exact M1 threshold T = 2 * N * Delta * (2A)^(N-1); stop at first linear-k step with u_k >= T + 1.
    require(a_lead >= 1 and disc >= 5 and u1_init >= 3 and n >= 3, "uncapped trace domain")
    threshold = 2 * n * disc * pow(2 * a_lead, n - 1)
    u0, u_cur = 2, u1_init
    steps = 1
    while u_cur < threshold + 1:
        u0, u_cur = u_cur, u1_init * u_cur - u0
        steps += 1
    require(u_cur >= threshold + 1 and u_cur < u1_init * (threshold + 1), "uncapped trace bracket")
    return a_lead * u_cur, steps, threshold


def verify_trace_identity(key, k, n, ref):
    # Direct verification of b_N^{2s+1} x = M_{2s+1} + delta_{2s+1} up to last odd observation.
    mult = 6 if key == "BC-01" else 3
    # Compute Pell/Lucas trace table u_r = eps_1^r + eps_1^{-r} through r = k * n
    u = [2, mult]
    for _ in range(2, k * n + 1):
        u.append(mult * u[-1] - u[-2])
    b = u[k]
    # Exact trace Tr(eps_1^r * x):
    # For sqrt(2): eps_1 = (1+sqrt(2))^2, eps_1^r = P_{2r} + Q_{2r}*sqrt(2), Tr(eps_1^r * sqrt(2)) = 4*Q_{2r}.
    # For phi: eps_1 = phi^2, Tr(eps_1^r * phi) = L_{2r+1}.
    if key == "BC-01":
        p0, q0 = 1, 0
        q_even = [0]
        for step in range(1, 2 * k * n + 1):
            p0, q0 = p0 + 2 * q0, p0 + q0
            if step % 2 == 0:
                q_even.append(q0)
        tr_x = lambda r: 4 * q_even[r]
        # Bound |x - x_bar| = 2*sqrt(2) < 3, eps_1^k = u_k - eps_1^{-k} > u_k - 1
        diff_hi = F(3, 1)
    else:
        l0, l1 = 2, 1
        lucas = [l0, l1]
        for _ in range(2, 2 * k * n + 2):
            lucas.append(lucas[-1] + lucas[-2])
        tr_x = lambda r: lucas[2 * r + 1]
        # Bound |x - x_bar| = sqrt(5) < 9/4
        diff_hi = F(9, 4)
    last_odd = n - 1 if (n - 1) % 2 == 1 else n - 2
    for i in range(1, n, 2):
        s = (i - 1) // 2
        m_int = sum(comb(i, r) * tr_x(k * (i - 2 * r)) for r in range(s + 1))
        lo_val = pow(b, i) * ref[0] - m_int
        hi_val = pow(b, i) * ref[1] - m_int
        # Proven bound: 0 < delta_i <= 2^{i-1} |x - x_bar| / (b - 1)
        bound = F(1 << (i - 1), b - 1) * diff_hi
        require(F(0) < lo_val and hi_val <= bound, "trace identity bound")
    return last_odd, F(1 << (last_odd - 1), b - 1) * diff_hi


def native_control_candidates(key, ref, cap):
    cands = list(cf_denominators(ref, cap))
    if key == "BC-08":
        for radix in (5, 239):
            v = radix
            while v <= cap:
                cands.append(v)
                v *= radix
    elif key == "BC-09":
        for radix in (2, 3):
            v = radix
            while v <= cap:
                cands.append(v)
                v *= radix
    elif key == "BC-16":
        n = 2
        while factorial(n) <= cap:
            cands.append(factorial(n))
            n += 1
        a0, a1, step = 1, -1, 1
        while True:
            a2 = -(4 * step + 2) * a1 + a0
            if abs(a2) > cap:
                break
            if abs(a2) >= 2:
                cands.append(abs(a2))
            a0, a1, step = a1, a2, step + 1
    return sorted(set(cands))


def section_two_gap_small(refs, refs_small):
    lines = ["[1] two-gap verifier (2..2^N, p=N(N-1)+5, threshold >3/8) & direct enclosures",
             "N key p scanned acc38 undec12AtP margin14AtP firstB emitBits firstSteps extLoPPM..extHiPPM starLoPPM..starHiPPM tags"]
    for n in (8, 10):
        p = n * (n - 1) + 5
        cap = 1 << n
        for key in KEYS:
            nat, _ = native_enclosure(key, p + 1)
            ind, _ = independent_enclosure(key, p + 1)
            check_interval(nat, p + 1, refs[key])
            check_interval(ind, p + 1, refs[key])
            num, shift = dyadic_oracle(nat, p)
            z = F(num, 1 << shift)
            require(refs[key][0] - z <= F(1, 1 << p) and z <= refs[key][1], "oracle error")
            acc38 = undec12 = margin14 = 0
            first_b = None
            first_steps = 0
            for idx, b in enumerate(range(2, cap + 1), 1):
                ok, d_hat, s14, s12 = two_gap_eval(num, shift, p, b, n)
                if n == 8:
                    # Cross-check exact grid numerator against Fraction modulo-1 arithmetic on every base
                    pts_f = [frac_mod1(z * pow(b, i)) for i in range(n)]
                    require(d_hat == extreme_rational(pts_f), "grid fraction mismatch")
                    _, ext_true = direct_enclosure(refs_small[key], b, n)
                    if ext_true[0] > F(1, 2):
                        require(ok, "missed >1/2 failure")
                    if ok:
                        require(ext_true[0] > F(1, 4), "false <=1/4 acceptance")
                if ok:
                    acc38 += 1
                    if s12 == "UNDEC12":
                        undec12 += 1
                    if first_b is None:
                        first_b = b
                        first_steps = idx * n
                else:
                    if s14 in ("UNDEC14", "GT14"):
                        margin14 += 1
            require(first_b is not None, "unexpected empty small scan")
            star_b, ext_b = direct_enclosure(refs[key], first_b, n)
            tags = ",".join((
                "E:" + verdict_tag(ext_b, F(1, 4), "14"),
                "E:" + verdict_tag(ext_b, F(1, 2), "12"),
                "S:" + verdict_tag(star_b, F(1, 4), "14"),
                "S:" + verdict_tag(star_b, F(1, 2), "12"),
            ))
            ext_ppm = f"{floor_frac(ext_b[0] * 10**6)}..{ceil_frac(ext_b[1] * 10**6)}"
            star_ppm = f"{floor_frac(star_b[0] * 10**6)}..{ceil_frac(star_b[1] * 10**6)}"
            lines.append(" ".join(map(str, (
                n, key, p, cap - 1, acc38, undec12, margin14, first_b,
                first_b.bit_length(), first_steps, ext_ppm, star_ppm, tags
            ))))
    return lines


def section_source_separation(refs):
    lines = ["[2] source-derived families at N=16 (p=245) and N=48 (p=2261) vs blind 2..2048 scan",
             "N key family tested hits selectedB kOrMax emitBits dHatPPM extLoPPM..extHiPPM starLoPPM..starHiPPM"]
    selected_48 = {}
    for n in (16, 48):
        p = n * (n - 1) + 5
        cap = 1 << n
        for key in KEYS:
            nat, _ = native_enclosure(key, p + 1)
            check_interval(nat, p + 1, refs[key])
            num, shift = dyadic_oracle(nat, p)
            if key in ("BC-01", "BC-04"):
                b_alg, steps = norm_plus_trace_base(key, cap)
                last_odd, odd_bound = verify_trace_identity(key, steps, n, refs[key])
                require(last_odd >= n - 2 and odd_bound > F(0), "odd trace check")
                ok, d_hat, _, _ = two_gap_eval(num, shift, p, b_alg, n)
                require(ok, "algebraic trace miss")
                star_b, ext_b = direct_enclosure(refs[key], b_alg, n)
                require(ext_b[0] > F(3, 8) and star_b[0] > F(1, 4), "algebraic direct audit")
                if n == 48:
                    selected_48[key] = b_alg
                lines.append(" ".join(map(str, (
                    n, key, "norm+1-trace", 1, 1, b_alg, steps, b_alg.bit_length(),
                    floor_frac(d_hat * 10**6),
                    f"{floor_frac(ext_b[0] * 10**6)}..{ceil_frac(ext_b[1] * 10**6)}",
                    f"{floor_frac(star_b[0] * 10**6)}..{ceil_frac(star_b[1] * 10**6)}",
                ))))
            # Naive CF denominators (for BC-01, BC-04) or full native series/CF/Pade controls (for BC-08, BC-09, BC-16)
            fam_name = "naive-cf-den" if key in ("BC-01", "BC-04") else "native-cf-series"
            cands = cf_denominators(refs[key], cap) if key in ("BC-01", "BC-04") else native_control_candidates(key, refs[key], cap)
            hits = []
            best_hat = F(0)
            for b in cands:
                ok, d_hat, _, _ = two_gap_eval(num, shift, p, b, n)
                if d_hat > best_hat:
                    best_hat = d_hat
                if ok:
                    hits.append((b, d_hat))
            if n == 48:
                require(len(hits) == 0, "unexpected control hit at N=48")
            if hits:
                b_hit, d_hit = hits[0]
                star_h, ext_h = direct_enclosure(refs[key], b_hit, n)
                ext_s = f"{floor_frac(ext_h[0] * 10**6)}..{ceil_frac(ext_h[1] * 10**6)}"
                star_s = f"{floor_frac(star_h[0] * 10**6)}..{ceil_frac(star_h[1] * 10**6)}"
                lines.append(" ".join(map(str, (
                    n, key, fam_name, len(cands), len(hits), b_hit, cands[-1].bit_length(),
                    b_hit.bit_length(), floor_frac(d_hit * 10**6), ext_s, star_s
                ))))
            else:
                lines.append(" ".join(map(str, (
                    n, key, fam_name, len(cands), 0, "NONE", cands[-1].bit_length(),
                    0, ceil_frac(best_hat * 10**6), "NONE", "NONE"
                ))))
            if n == 48:
                # Blind prefix scan 2..2048 at N=48: 2047 candidates tested, 0 hits on all 5 sources
                blind_hits = 0
                blind_max = F(0)
                for b in range(2, 2049):
                    ok, d_hat, _, _ = two_gap_eval(num, shift, p, b, n)
                    if d_hat > blind_max:
                        blind_max = d_hat
                    if ok:
                        blind_hits += 1
                require(blind_hits == 0, "unexpected blind prefix hit at N=48")
                lines.append(" ".join(map(str, (
                    n, key, "blind-2..2048", 2047, 0, "NONE", 11, 0,
                    ceil_frac(blind_max * 10**6), "NONE", "NONE"
                ))))
    # Cross-source specificity matrix at N=48
    lines.append("cross-source N=48 traceB owner targetKey accepted dHatPPM twoGap14 trueExt14")
    p48 = 48 * 47 + 5
    for owner in ("BC-01", "BC-04"):
        b_own = selected_48[owner]
        for target in KEYS:
            nat, _ = native_enclosure(target, p48 + 1)
            num, shift = dyadic_oracle(nat, p48)
            ok, d_hat, s14, _ = two_gap_eval(num, shift, p48, b_own, 48)
            require(ok == (owner == target), "cross-source specificity")
            _, ext_true = direct_enclosure(refs[target], b_own, 48)
            t14 = verdict_tag(ext_true, F(1, 4), "14")
            lines.append(" ".join(map(str, (
                "cross48", b_own, owner, target, ok, floor_frac(d_hat * 10**6), s14, t14
            ))))
    return lines


def section_bridges_and_barriers(refs):
    lines = ["[3] finite-to-asymptotic onset bridges & barrier audits"]
    # Verify repaired M1 uncapped rule T = 2 * N * Delta * (2A)^(N-1), first u_k >= T + 1 at N = 1000
    b1000_s2, k1000_s2, _ = uncapped_trace_base(1, 8, 6, 1000)
    b1000_phi, k1000_phi, _ = uncapped_trace_base(1, 5, 3, 1000)
    b200_nm, k200_nm, t200_nm = uncapped_trace_base(5, 45, 7, 200)
    require((k1000_s2, b1000_s2.bit_length()) == (399, 1015), "M1 sqrt2 N=1000 slope")
    require((k1000_phi, b1000_phi.bit_length()) == (730, 1014), "M1 phi N=1000 slope")
    require(5 * t200_nm < b200_nm < 35 * (t200_nm + 1) and k200_nm > 1, "M1 non-monic A=5 Delta=45")
    # Integer-root onset bridge: BC-01 up to analytic cutoff 137, and BC-04 up to analytic cutoff 90
    specs = (
        ("BC-01", 2, 137, [6, 7, 10, 14, 15, 17], 44, 18),
        ("BC-04", 5, 90, [6, 8, 11, 12], 14, 13),
    )
    for key, disc, analytic_n, expected_canon_misses, expected_gt716_onset, expected_all_oracle_onset in specs:
        canon_misses = []
        p_floor_misses = []
        gt716_misses = []
        all_oracle_misses = []
        for n in range(4, analytic_n):
            b, _ = norm_plus_trace_base(key, 1 << n)
            p = n * (n - 1) + 5
            # Unified canonical dyadic-floor oracle floor(2^(p+1) * x) / 2^(p+1) on 2^{-(p+1)} grid
            if disc == 2:
                num_p = isqrt(2 * (1 << (2 * (p + 1))))
                num_p_even = 2 * isqrt(2 * (1 << (2 * p)))
            else:
                rp = isqrt(5 * (1 << (2 * p)))
                num_p = (1 << p) + rp
                num_p_even = 2 * (((1 << p) + rp) >> 1)
            ok, _, _, _ = two_gap_eval(num_p, p + 1, p, b, n)
            if not ok:
                canon_misses.append(n)
            ok_even, _, _, _ = two_gap_eval(num_p_even, p + 1, p, b, n)
            if not ok_even:
                p_floor_misses.append(n)
            # High-precision dyadic floor z = floor(2^(p+32) * x) / 2^(p+32) with |z - x| <= 2^{-(p+32)}
            p_hi = p + 31
            s_hi = 1 << (p_hi + 1)
            if disc == 2:
                num_hi = isqrt(2 * (1 << (2 * (p_hi + 1))))
            else:
                num_hi = (1 << p_hi) + isqrt(5 * (1 << (2 * p_hi)))
            d_hi = extreme_grid_num(num_hi, p_hi + 1, b, n)
            amp_hi = pow(b, n - 1)
            # Sufficient D_N(x; b) > 7/16 test: D_N(z; b) - 2 * b^(N-1) * 2^{-(p+32)} > 7/16
            if not (16 * d_hi - 32 * n * amp_hi > 7 * n * s_hi):
                gt716_misses.append(n)
            # Sharper base-specific triangle-inequality test covering EVERY 2^{-p}-accurate oracle:
            # D_N(z; b) - 2 * b^(N-1) * (2^{-p} + 2^{-(p+32)}) > 3/8
            if not (8 * d_hi - 16 * n * amp_hi * ((1 << 32) + 1) > 3 * n * s_hi):
                all_oracle_misses.append(n)
        require(canon_misses == expected_canon_misses and p_floor_misses == expected_canon_misses,
                "canonical onset mismatch")
        require(max(gt716_misses) + 1 == expected_gt716_onset, "sufficient 7/16 onset mismatch")
        require(max(all_oracle_misses) + 1 == expected_all_oracle_onset, "all-oracle triangle onset mismatch")
        lines.append(
            f"bridge {key} analyticN={analytic_n} canonicalOnset={max(canon_misses) + 1} "
            f"canonExceptions={','.join(map(str, canon_misses))} "
            f"suffAllOracleOnset={expected_all_oracle_onset} suffGt716Onset={expected_gt716_onset}"
        )
    # Parity / Cauchy-integral barrier audit: symmetric f(z)=f(z^{-1}) and antisymmetric g(z)=-g(z^{-1})
    checked_sym = 0
    checked_anti = 0
    for c0 in range(-2, 3):
        for c1 in range(1, 3):
            for c2 in range(-2, 3):
                poly = {0: c0, 1: c1, -1: c1, 2: c2, -2: c2}
                cur = {0: 1}
                for power in range(1, 9):
                    nxt = {}
                    for k1, v1 in cur.items():
                        for k2, v2 in poly.items():
                            nxt[k1 + k2] = nxt.get(k1 + k2, 0) + v1 * v2
                    cur = nxt
                    if power % 2 == 0:
                        require(cur.get(0, 0) >= 1, "symmetric constant term")
                checked_sym += 1
                anti = {1: c1, -1: -c1, 2: c0, -2: -c0, 3: c2, -3: -c2}
                anti = {k: v for k, v in anti.items() if v != 0}
                cur_a = {0: 1}
                for power in range(1, 9):
                    nxt_a = {}
                    for k1, v1 in cur_a.items():
                        for k2, v2 in anti.items():
                            nxt_a[k1 + k2] = nxt_a.get(k1 + k2, 0) + v1 * v2
                    cur_a = nxt_a
                    if power % 2 == 1:
                        require(cur_a.get(0, 0) == 0, "antisymmetric odd constant term")
                    else:
                        s_half = power // 2
                        require(((-1) ** s_half) * cur_a.get(0, 0) >= 1, "antisymmetric even constant term")
                checked_anti += 1
    # Mixed h(-z^{-1}) = h(z) example z - z^{-1} + z^4 + z^{-4} has [z^0](h^r) = 0 for r = 1, 2, 3
    mixed = {1: 1, -1: -1, 4: 1, -4: 1}
    cur_m = {0: 1}
    mixed_zeros = []
    for power in range(1, 5):
        nxt_m = {}
        for k1, v1 in cur_m.items():
            for k2, v2 in mixed.items():
                nxt_m[k1 + k2] = nxt_m.get(k1 + k2, 0) + v1 * v2
        cur_m = nxt_m
        mixed_zeros.append(cur_m.get(0, 0))
    require(mixed_zeros[:3] == [0, 0, 0] and mixed_zeros[3] != 0, "mixed symmetry example")
    # Hermite-Pade closed-form (1..20) vs 3-term recurrence, Wronskian +-2, and all-denominator ||q*e|| > 2^{-12} q^{-2}
    a0, b0, a1, b1 = 1, 1, -1, -3
    for n in range(1, 21):
        terms = [comb(n, k) * (factorial(n + k) // factorial(n)) for k in range(n + 1)]
        a_cf = sum(terms[::2]) - sum(terms[1::2])
        b_cf = ((-1) ** n) * sum(terms)
        require(a1 == a_cf and b1 == b_cf, "pade closed form mismatch")
        a2 = -(4 * n + 2) * a1 + a0
        b2 = -(4 * n + 2) * b1 + b0
        require(a1 * b2 - a2 * b1 == ((-1) ** (n - 1)) * 2, "pade wronskian")
        a0, b0, a1, b1 = a1, b1, a2, b2
    ref_e = refs["BC-16"]
    for q in range(1, 129):
        near = floor_frac(ref_e[0] * q + F(1, 2))
        require(floor_frac(ref_e[1] * q + F(1, 2)) == near, "unresolved q*e nearest")
        dist_lo = min(abs(q * ref_e[0] - near), abs(q * ref_e[1] - near))
        ell = q.bit_length()
        require(dist_lo > F(1, 192 * (ell + 2) * (ell + 3) * q), "e linear form bound")
        require(dist_lo > F(1, 4096 * q * q), "e quadratic lower bound")
    # Finite full-fractional-part check on {(n!)^2 e} for n=2..12 plus M4/M5 head boundary checks
    for n in range(2, 13):
        b_fac = factorial(n)
        sq = b_fac * b_fac
        m2 = n
        while factorial(m2 + 1) <= sq:
            m2 += 1
        head_m2 = sum(F(sq, factorial(k)) for k in range(n + 1, m2 + 1))
        if n == 7:
            require(m2 == 10 and head_m2 == F(707, 1), "M4 n=7 integral M2 head")
        if n == 11:
            require(m2 == 17 and head_m2 == F(61231500, 17), "M4 n=11 prime-13 cancellation")
        full_prefix = sum(F(sq, factorial(k)) for k in range(0, m2 + 2))
        tail_lo = sq * ref_e[0] - full_prefix
        tail_hi = sq * ref_e[1] - full_prefix
        require(F(0) < tail_lo and tail_hi < F(1, m2 + 1), "M4 (M2+1)! tail bound")
        a_lo, a_hi = sq * ref_e[0], sq * ref_e[1]
        require(floor_frac(a_lo) == floor_frac(a_hi), "unresolved factorial wrap")
        f_lo, f_hi = frac_mod1(a_lo), frac_mod1(a_hi)
        require(F(1, 2 * n * n) < f_lo and f_hi < F(1) - F(1, 2 * n * n), "factorial full fractional part")
    # M5 single-series rational heads for ln 2: dyadic K>=3 non-integral; ternary K=4 is 56, K>=5 non-integral
    for k_cut in range(3, 31):
        h2 = sum(F(1 << (k_cut - k), k) for k in range(1, k_cut + 1))
        require(h2.denominator > 1, "dyadic ln2 head integrality")
    h3_4 = sum(F(2 * pow(3, 4 - odd), odd) for odd in range(1, 5, 2))
    require(h3_4 == F(56, 1), "M5 ternary K=4 integral head")
    for k_cut in range(5, 31):
        h3 = sum(F(2 * pow(3, k_cut - odd), odd) for odd in range(1, k_cut + 1, 2))
        require(h3.denominator > 1, "ternary ln2 head integrality")
    # M5 Machin finite prime-dodge check on 239 <= K_5 <= 477 using primes 233 and 241
    for p_cand in (233, 241):
        require(all(p_cand % d != 0 for d in range(2, isqrt(p_cand) + 1)), "machin dodge prime")
    for k_cut in range(239, 478):
        p_pick = 233 if k_cut <= 465 else 241
        require(k_cut < 2 * p_pick and p_pick <= k_cut and p_pick not in (2, 5, 239), "machin dodge window")
    lines.append(
        f"barriers symPolys={checked_sym} antiPolys={checked_anti} padeClosedForm=20 "
        f"eAllDenomQ=128 eFactFullFrac=2..12: OK"
    )
    return lines


def quadratic_family_tickets(n):
    # Natural positions t = b - 1 emitted in poly(N) time for (BC-01, BC-04) without querying digits of x.
    if n < 3 or n > 24:
        return ()
    cap = 1 << n
    b1, _ = norm_plus_trace_base("BC-01", cap)
    b2, _ = norm_plus_trace_base("BC-04", cap)
    return (b1 - 1, b2 - 1)


def scheduled_requests(limit, source):
    serial = 0
    for n in range(1, limit.bit_length() ** 2 + 1):
        scale = 1 << (1 + isqrt(n - 1))
        for target in source(n):
            serial += 1
            slot = 2 * serial * scale
            if slot > limit:
                return
            yield slot, target


def active_map(limit, source):
    active = {}
    seen = set()
    for slot, target in scheduled_requests(limit, source):
        if 2 * target > slot and target not in seen:
            active[slot] = target
        seen.add(target)
    return active


def free_count(holes, bound):
    return bound - sum(h <= bound for h in holes)


def free_select(holes, rank, bound):
    require(rank >= 1 and free_count(holes, bound) >= rank, "select range")
    lo, hi = 1, bound
    while lo < hi:
        mid = (lo + hi) // 2
        if free_count(holes, mid) < rank:
            lo = mid + 1
        else:
            hi = mid
    return lo


def poly_order(j, source=quadratic_family_tickets):
    active = active_map(4 * j, source)
    if j in active:
        return active[j] + 1
    return free_select(active.values(), free_count(active, j), 2 * j) + 1


def poly_inverse(b, source=quadratic_family_tickets):
    t = b - 1
    require(t >= 1, "base domain")
    active = active_map(2 * t, source)
    rev = {v: k for k, v in active.items()}
    if t in rev:
        return rev[t]
    return free_select(active, free_count(rev, t), 2 * t)


def repair_prefix(raw_bases):
    out = []
    used = set()
    least = 2
    for b in raw_bases:
        if b >= 2 and b not in used:
            emit = b
        else:
            while least in used:
                least += 1
            emit = least
        out.append(emit)
        used.add(emit)
    require(len(out) == len(set(out)), "duplicate base")
    return out


def check_unique_schedule(seq):
    require(len(seq) == len(set(seq)), "duplicate base")


def section_family_uniformity(refs):
    lines = ["[4] shared quadratic-family permutation, natural multi-horizon collisions & finite-index test"]
    size = 2048
    all_reqs = list(scheduled_requests(1 << 20, quadratic_family_tickets))
    raw_targets = [t for _, t in all_reqs]
    unique_targets = set(raw_targets)
    # Natural multi-horizon collisions occur because Pell/Lucas step ratios exceed 2 (e.g., b_8=b_9=b_10=198 on BC-01)
    require(len(raw_targets) > len(unique_targets), "expected natural collisions")
    b8, _ = norm_plus_trace_base("BC-01", 1 << 8)
    b9, _ = norm_plus_trace_base("BC-01", 1 << 9)
    b10, _ = norm_plus_trace_base("BC-01", 1 << 10)
    require(b8 == b9 == b10 == 198, "expected 198 triple collision")
    prefix = [poly_order(j) for j in range(1, size + 1)]
    check_unique_schedule(prefix)
    for j, b in enumerate(prefix, 1):
        inv_j = poly_inverse(b)
        require(inv_j == j, "inverse mismatch")
        require(inv_j <= 2 * (b - 1), "linear inverse bound")
    checked_deadlines = 0
    for slot, target in all_reqs:
        pos = poly_inverse(target + 1)
        require(pos <= slot, "deadline")
        require(poly_order(pos) == target + 1, "scheduled roundtrip")
        checked_deadlines += 1
    # Dense fixture exercising the full 4*j forward window (preventing 4*j -> 2*j shrinkage)
    dense = lambda n: (3, 5, 7, 9, 11, 13) if n == 1 else ()
    require(poly_order(7, dense) == 11 and poly_inverse(11, dense) == 7, "dense 4j window")
    # Single-table finite-index control: freezing N_max=12 base b_12(BC-01)=1154 misses >3/8 at N=24
    b12, _ = norm_plus_trace_base("BC-01", 1 << 12)
    require(b12 == 1154, "b12 value")
    p24 = 24 * 23 + 5
    nat24, _ = native_enclosure("BC-01", p24 + 1)
    num24, shift24 = dyadic_oracle(nat24, p24)
    frozen_ok, frozen_hat, _, _ = two_gap_eval(num24, shift24, p24, b12, 24)
    live_b24, _ = norm_plus_trace_base("BC-01", 1 << 24)
    live_ok, live_hat, _, _ = two_gap_eval(num24, shift24, p24, live_b24, 24)
    require((not frozen_ok) and live_ok, "frozen b12 control at N=24")
    # Least-unused repair control on duplicate raw stream
    repaired = repair_prefix([198, 198, 198, 1154, 1154])
    require(repaired == [198, 2, 3, 1154, 4], "repair sequence")
    lines.append(
        f"schedule requests={len(all_reqs)} distinct={len(unique_targets)} collisions={len(all_reqs) - len(unique_targets)} "
        f"prefixChecked={size} deadlinesChecked={checked_deadlines} "
        f"frozenB12At24={floor_frac(frozen_hat * 10**6)}PPM(FAIL) liveB24={floor_frac(live_hat * 10**6)}PPM(PASS)"
    )
    return lines


def section_controls(refs):
    lines = ["[5] mandatory edge and negative controls"]
    # 1 & 3. Wrap around zero + distinct star vs extreme behavior on genuine norm -1 Lucas base L_23 = 64079 <= 2^16 at N=16
    l0, l1 = 2, 1
    for _ in range(22):
        l0, l1 = l1, l0 + l1
    b_norm_minus = l1
    require(b_norm_minus == 64079 and b_norm_minus <= (1 << 16), "L23 value")
    p16 = 16 * 15 + 5
    nat_phi, _ = native_enclosure("BC-04", p16 + 1)
    num_phi, shift_phi = dyadic_oracle(nat_phi, p16)
    ok_nm, d_hat_nm, _, _ = two_gap_eval(num_phi, shift_phi, p16, b_norm_minus, 16)
    star_nm, ext_nm = direct_enclosure(refs["BC-04"], b_norm_minus, 16)
    # Verify mod-4 wrap-around split across 0 on BC-04 using both interval endpoints: i = 1,5,9,13 near 1-, i = 3,7,11,15 near 0+
    lo_phi, hi_phi = refs["BC-04"]
    scaled_phi = [(lo_phi * pow(b_norm_minus, i), hi_phi * pow(b_norm_minus, i)) for i in range(16)]
    require(all(floor_frac(a) == floor_frac(c) for a, c in scaled_phi), "norm -1 endpoint wrap")
    lo_mod1 = [frac_mod1(a) for a, _ in scaled_phi]
    hi_mod1 = [frac_mod1(c) for _, c in scaled_phi]
    require(all(lo_mod1[i] > F(9, 10) for i in (1, 5, 9, 13)), "norm -1 left of zero")
    require(all(hi_mod1[i] < F(1, 4) for i in (3, 7, 11, 15)), "norm -1 right of zero")
    require(lo_mod1[1] > F(9999, 10000) and hi_mod1[3] < F(1, 1000), "norm -1 tight wrap")
    # Extreme passes >3/8 (certified >1/4), whereas Star is strictly < 1/4!
    require(ok_nm and ext_nm[0] > F(2, 5) and star_nm[1] < F(11, 50), "norm -1 star vs extreme split")
    # Interval straddling integer triggers CENSORED star wrap while circular extreme succeeds
    wrap_iv = (F((1 << 24) - 1, 1 << 24), F((1 << 24) + 1, 1 << 24))
    reject("CENSORED star wrap", lambda: direct_enclosure(wrap_iv, 2, 4, require_star=True))
    star_none, ext_wrap = direct_enclosure(wrap_iv, 2, 4, require_star=False)
    require(star_none is None and ext_wrap[0] > F(3, 4), "circular stability across wrap")

    # 2. Marginal rounding near 3/8 (exercising both extreme_rational and production two_gap_eval at exact 3/8)
    tie_pts = [F(k, 8) for k in (0, 0, 0, 2, 3, 4, 5, 6)]
    require(extreme_rational(tie_pts) == F(3, 8) and not (extreme_rational(tie_pts) > F(3, 8)), "exact 3/8 tie")
    ok_grid_tie, hat_grid_tie, s14_tie, s12_tie = two_gap_eval(7 << 57, 62, 61, 2, 8)
    require((not ok_grid_tie) and hat_grid_tie == F(3, 8) and s14_tie == "GT14" and s12_tie == "LE12",
            "two-gap exact 3/8 tie")
    ulp = F(1, 1 << 40)
    tie2 = [F(0), F(1, 16), F(1, 8), F(1, 2), F(5, 8), F(3, 4), F(7, 8), F(15, 16)]
    require(extreme_rational(tie2) == F(3, 8), "interior 3/8 tie")
    above_tie = [F(0), F(1, 16), F(1, 8) - ulp, F(1, 2), F(5, 8), F(3, 4), F(7, 8), F(15, 16)]
    below_tie = [F(0), F(1, 16), F(1, 8) + ulp, F(1, 2), F(5, 8), F(3, 4), F(7, 8), F(15, 16)]
    require(extreme_rational(above_tie) == F(3, 8) + ulp and extreme_rational(above_tie) > F(3, 8), "above 3/8")
    require(extreme_rational(below_tie) == F(3, 8) - ulp and not (extreme_rational(below_tie) > F(3, 8)), "below 3/8")
    reject("accepted marginal tie",
           lambda: require(not (extreme_rational(tie2) >= F(3, 8)), "accepted marginal tie"))

    # 4. No-hit horizon control at N=2, tolerance 3/4 on BC-01 and BC-04 (sup_{b>=2} D_2^*(x; b) = max({x}, 1-{x}) < 3/4)
    for key in ("BC-01", "BC-04"):
        for b in (2, 3, 4):
            s2, _ = direct_enclosure(refs[key], b, 2)
            require(s2[1] < F(3, 4), "short horizon star cap")

    # 6 & 7. Phase 95 precision regression (N=16, b=2^32: 37 bits allows half turn 1/2 at i=15; 485 bits bounds by 1/32)
    n_reg = 16
    b_reg = 1 << 32
    p_old = 2 * n_reg + 5
    p_req = required_precision(b_reg, n_reg)
    require(p_old == 37 and p_req == 485, "regression parameters")
    power_last = pow(b_reg, n_reg - 1)
    delta_half = F(1, 2 * power_last)
    require(delta_half <= F(1, 1 << p_old) and power_last * delta_half == F(1, 2), "half turn at i=15")
    # Exhibit concrete corruption at 37 bits vs stability at 485 bits on x0 = 1/(2*b_reg) (true D_16 = 15/16 > 1/2)
    x_true = F(1, 2 * b_reg)
    # Wait: at x_true = 1 / (64 * power_last), b^i x_true in (0, 1/64] for all i<=15, so true D_16 >= 15/16!
    x0 = F(1, 64 * power_last)
    true_pts = [frac_mod1(x0 * pow(b_reg, i)) for i in range(n_reg)]
    pert_37 = [frac_mod1((x0 + delta_half) * pow(b_reg, i)) for i in range(n_reg)]
    pert_485 = [frac_mod1((x0 + F(1, 1 << p_req)) * pow(b_reg, i)) for i in range(n_reg)]
    require(extreme_rational(true_pts) > F(15, 16), "regression base orbit")
    require(abs(true_pts[-1] - pert_37[-1]) == F(1, 2), "last sample half turn")
    require(abs(extreme_rational(true_pts) - extreme_rational(pert_485)) <= F(1, 16), "485-bit stability")

    # Explicit negative-control rejections
    reject("insufficient precision", lambda: two_gap_eval(1, p_old + 1, p_old, b_reg, n_reg))
    reject("insufficient precision", lambda: two_gap_eval(1, p_req, p_req - 1, b_reg, n_reg))
    reject("insufficient precision", lambda: two_gap_eval(1, 245, 244, 1 << 16, 16))
    reject("insufficient precision", lambda: direct_enclosure((F(0), F(1, 2)), 2, 2))
    reject("duplicate base", lambda: check_unique_schedule([10, 5, 10]))
    reject("deadline", lambda: require(poly_inverse(199) <= 2, "deadline"))
    for key, other in zip(KEYS, KEYS[1:] + KEYS[:1]):
        nat_k, _ = native_enclosure(key, 64)
        reject("width", lambda nk=nat_k: check_interval((nk[1], nk[0]), 64, refs[key]))
        reject("source mismatch", lambda nk=nat_k, ot=other: check_interval(nk, 64, refs[ot]))

    lines.append(
        f"norm-1 wrap BC-04 N=16 b={b_norm_minus} dHatPPM={floor_frac(d_hat_nm * 10**6)} "
        f"extPPM={floor_frac(ext_nm[0] * 10**6)}..{ceil_frac(ext_nm[1] * 10**6)} "
        f"starPPM={floor_frac(star_nm[0] * 10**6)}..{ceil_frac(star_nm[1] * 10**6)}"
    )
    lines.append(
        f"regression N={n_reg} b=2^32 oldBits={p_old} lastErr=1/2 reqBits={p_req} bound=1/32: REJECTED_OLD_AND_1BIT_LOSS"
    )
    lines.append(
        "controls wrap-censored, marginal-3/8-tie, star-vs-extreme, no-hit-N2-N48, "
        "collisions, duplicate-reject, insufficient-precision, wrong-source: OK"
    )
    return lines


def build_references(t_ref=2320):
    refs = {}
    for key in KEYS:
        nat, _ = native_enclosure(key, t_ref)
        ind, _ = independent_enclosure(key, t_ref)
        require(F(0) < nat[1] - nat[0] <= F(1, 1 << t_ref), "width")
        require(F(0) < ind[1] - ind[0] <= F(1, 1 << t_ref), "width")
        refs[key] = intersect_intervals(nat, ind)
    return refs


def main():
    refs = build_references(2320)
    refs_small = build_references(128)
    for key in KEYS:
        intersect_intervals(refs[key], refs_small[key])
    lines = []
    lines.extend(section_two_gap_small(refs, refs_small))
    lines.extend(section_source_separation(refs))
    lines.extend(section_bridges_and_barriers(refs))
    lines.extend(section_family_uniformity(refs))
    lines.extend(section_controls(refs))
    data = ("\n".join(lines) + "\n").encode("ascii")
    if len(sys.argv) != 1:
        require(len(sys.argv) == 3 and sys.argv[1] == "--check", "arguments")
        with open(sys.argv[2], "rb") as stream:
            require(data == stream.read(), "transcript mismatch")
    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    main()
