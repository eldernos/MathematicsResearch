"""Exact zero-float finite certificate for Phase 97 Package C (GF-697 audit and two-gap search)."""

from fractions import Fraction
import hashlib
from math import isqrt
from pathlib import Path
import sys

EXPECTED_SHA256 = "71c6c77cfefcf508b1e0f05a46b65d9da8a933af858d6d4920eb587eea014e6b"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def reject(reason, action):
    try:
        action()
    except ValueError as exc:
        require(exc.args == (reason,), "wrong-rejection")
        return
    raise ValueError("corruption-accepted")


def two_gap_precision(n):
    require(n >= 1, "horizon")
    return n * (n - 1) + 5


def circle_dist(u, v):
    diff = abs(u - v)
    return min(diff, Fraction(1, 1) - diff)


def star_discrepancy(points):
    n = len(points)
    require(n >= 1, "empty-points")
    ordered = sorted(points)
    best = Fraction(0, 1)
    for idx, y in enumerate(ordered, 1):
        require(Fraction(0, 1) <= y < Fraction(1, 1), "unit-circle")
        hi = Fraction(idx, n) - y
        lo = y - Fraction(idx - 1, n)
        if hi > best:
            best = hi
        if lo > best:
            best = lo
    return best


def extreme_discrepancy(points):
    n = len(points)
    require(n >= 1, "empty-points")
    ordered = sorted(points)
    for y in ordered:
        require(Fraction(0, 1) <= y < Fraction(1, 1), "unit-circle")
    hi = max(Fraction(idx, n) - y for idx, y in enumerate(ordered, 1))
    lo = max(y - Fraction(idx - 1, n) for idx, y in enumerate(ordered, 1))
    return hi + lo


def extreme_bruteforce_intervals(points):
    # Independent check against all four limiting half-open interval regimes [a, c), [a, c+), (a, c), (a, c+).
    n = len(points)
    cuts = sorted(set(points) | {Fraction(0, 1), Fraction(1, 1)})
    best = Fraction(0, 1)
    for i, a in enumerate(cuts):
        for c in cuts[i + 1:]:
            for inc_a in (True, False):
                for inc_c in ((True, False) if c < Fraction(1, 1) else (False,)):
                    inside = sum(
                        (a <= y if inc_a else a < y) and (y <= c if inc_c else y < c)
                        for y in points
                    )
                    dev = abs(Fraction(inside, n) - (c - a))
                    if dev > best:
                        best = dev
        if a < Fraction(1, 1):
            ties_at_a = sum(y == a for y in points)
            dev_point = Fraction(ties_at_a, n)
            if dev_point > best:
                best = dev_point
    return best


def exec_twogap_accept_int(n, b, a_num, num_thr=3, den_thr=8, strict=True):
    require(n >= 1, "horizon")
    require(2 <= b <= (1 << n), "base-range")
    p = two_gap_precision(n)
    modulus = 1 << p
    samples = sorted(((b ** i) * a_num) % modulus for i in range(n))
    hi_max = max((idx + 1) * modulus - n * val for idx, val in enumerate(samples))
    lo_max = max(n * val - idx * modulus for idx, val in enumerate(samples))
    lhs = den_thr * (hi_max + lo_max)
    rhs = num_thr * n * modulus
    if strict:
        return lhs > rhs
    return lhs >= rhs


def certify_sample_movement(err):
    require(err <= Fraction(1, 32), "sample-movement")


def certify_star_stability(shift):
    require(shift <= Fraction(1, 16), "star-cut-instability")


def check_twogap_and_boundaries():
    # 1. Exhaustive precision, four-regime brute interval identity, and two-gap sandwich across
    #    all 456 (N, b, x, x_hat) cases for N=1..5 and 2 <= b <= 2^N (including i=0 at N=1, p=5).
    pairs_checked = 0
    true_hi_hits = 0
    accepted_hits = 0
    sources = (Fraction(1, 7), Fraction(3, 31), Fraction(3, 8), Fraction(11, 23))
    for n in range(1, 6):
        p = two_gap_precision(n)
        scale = 1 << p
        top_base = 1 << n
        # Zeroth sample movement <= 1/32 and top observation sharp ceiling 1/32.
        for i in range(n):
            certify_sample_movement(Fraction(top_base ** i, scale))
        require(32 * (top_base ** (n - 1)) == scale, "sharp-twogap-precision")
        reject("sample-movement", lambda n_cur=n, p_cur=p: certify_sample_movement(
            Fraction((1 << n_cur) ** (n_cur - 1), 1 << (p_cur - 1))
        ))
        for x in sources:
            a_floor = (x.numerator * scale) // x.denominator
            for a_num in (a_floor, a_floor + 1):
                x_hat = Fraction(a_num, scale)
                require(abs(x - x_hat) <= Fraction(1, scale), "dyadic-approx-bound")
                for b in range(2, top_base + 1):
                    true_pts = [(x * (b ** i)) % 1 for i in range(n)]
                    approx_pts = [(x_hat * (b ** i)) % 1 for i in range(n)]
                    for u_pt, v_pt in zip(true_pts, approx_pts):
                        certify_sample_movement(circle_dist(u_pt, v_pt))
                    d_true = extreme_discrepancy(true_pts)
                    d_approx = extreme_discrepancy(approx_pts)
                    require(d_true == extreme_bruteforce_intervals(true_pts), "interval-formula")
                    require(d_approx == extreme_bruteforce_intervals(approx_pts), "interval-formula")
                    require(abs(d_true - d_approx) <= Fraction(1, 16), "extreme-perturbation")
                    accepted = exec_twogap_accept_int(n, b, a_num)
                    require(accepted == (d_approx > Fraction(3, 8)), "int-frac-equivalence")
                    if d_true > Fraction(1, 2):
                        true_hi_hits += 1
                        require(d_approx > Fraction(7, 16) and accepted, "completeness-half")
                    if accepted:
                        accepted_hits += 1
                        require(d_true > Fraction(5, 16) and d_true > Fraction(1, 4), "soundness-quarter")
                    pairs_checked += 1
    require(pairs_checked == 456, "all-pairs-covered")

    # 2. Base range rejections at N=4 (valid 2..16).
    for bad_b in (0, 1, 17):
        reject("base-range", lambda b_val=bad_b: exec_twogap_accept_int(4, b_val, 0))

    # 3. Marginal rounding & ties around 3/8 (N=8 point configurations + executable orbit N=4, b=2, x=3/8).
    tie_pts = [Fraction(k, 8) for k in (0, 0, 0, 2, 3, 4, 5, 6)]
    require(extreme_discrepancy(tie_pts) == Fraction(3, 8), "tie-value")
    require(extreme_bruteforce_intervals(tie_pts) == Fraction(3, 8), "tie-bruteforce")
    p8 = two_gap_precision(8)
    eps8 = Fraction(1, 1 << p8)
    # Single-ULP (+/- 2^(-p)) transition across 3/8 via [0, 0, 1/16, c, 3/8, 4/8, 5/8, 6/8].
    marginal_below = [Fraction(0, 1), Fraction(0, 1), Fraction(1, 16), Fraction(1, 8) + eps8,
                      Fraction(3, 8), Fraction(4, 8), Fraction(5, 8), Fraction(6, 8)]
    marginal_equal = [Fraction(0, 1), Fraction(0, 1), Fraction(1, 16), Fraction(1, 8),
                      Fraction(3, 8), Fraction(4, 8), Fraction(5, 8), Fraction(6, 8)]
    marginal_above = [Fraction(0, 1), Fraction(0, 1), Fraction(1, 16), Fraction(1, 8) - eps8,
                      Fraction(3, 8), Fraction(4, 8), Fraction(5, 8), Fraction(6, 8)]
    require(extreme_discrepancy(marginal_below) == Fraction(3, 8) - eps8, "marginal-below")
    require(extreme_discrepancy(marginal_equal) == Fraction(3, 8), "marginal-equal")
    require(extreme_discrepancy(marginal_above) == Fraction(3, 8) + eps8, "marginal-above")

    p4 = two_gap_precision(4)
    a_tie4 = (3 << p4) // 8
    tie_orbit_pts = [(Fraction(3, 8) * (2 ** i)) % 1 for i in range(4)]
    require(extreme_discrepancy(tie_orbit_pts) == Fraction(3, 8), "tie-orbit-value")
    require(not exec_twogap_accept_int(4, 2, a_tie4), "tie-orbit-rejected")
    require(exec_twogap_accept_int(4, 2, a_tie4 - 1), "tie-orbit-minus-ulp")
    require(not exec_twogap_accept_int(4, 2, a_tie4 + 1), "tie-orbit-plus-ulp")
    reject("strict-threshold",
           lambda: require(not exec_twogap_accept_int(4, 2, a_tie4, strict=False), "strict-threshold"))

    # 4. Wrap-around-zero sharpness: max circular movement 1/32 shifts extreme discrepancy by exact 1/16,
    #    while star discrepancy jumps by 1/3 > 1/16 across the 0 == 1 cut on matched (1/3, 1/3, 63/64) -> (1/3, 1/3, 1/64).
    u_wrap = [Fraction(1, 64), Fraction(1, 8), Fraction(1, 4), Fraction(23, 64)]
    v_wrap = [Fraction(63, 64), Fraction(1, 8), Fraction(1, 4), Fraction(25, 64)]
    for u_pt, v_pt in zip(u_wrap, v_wrap):
        certify_sample_movement(circle_dist(u_pt, v_pt))
    require(extreme_discrepancy(u_wrap) == Fraction(21, 32), "wrap-extreme-before")
    require(extreme_discrepancy(v_wrap) == Fraction(19, 32), "wrap-extreme-after")
    require(extreme_discrepancy(u_wrap) - extreme_discrepancy(v_wrap) == Fraction(1, 16),
            "wrap-extreme-sharp")

    star_before = [Fraction(1, 3), Fraction(1, 3), Fraction(63, 64)]
    star_after = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 64)]
    for u_pt, v_pt in zip(star_before, star_after):
        certify_sample_movement(circle_dist(u_pt, v_pt))
    require(circle_dist(star_before[2], star_after[2]) == Fraction(1, 32), "star-wrap-step")
    d_star_before = star_discrepancy(star_before)
    d_star_after = star_discrepancy(star_after)
    require(d_star_before == Fraction(1, 3) and d_star_after == Fraction(2, 3), "star-cut-values")
    d_ext_before = extreme_discrepancy(star_before)
    d_ext_after = extreme_discrepancy(star_after)
    require(d_ext_before == Fraction(2, 3) and d_ext_after == Fraction(131, 192), "extreme-cut-values")
    require(d_ext_after - d_ext_before == Fraction(1, 64), "extreme-cut-stable")
    reject("star-cut-instability", lambda: certify_star_stability(abs(d_star_after - d_star_before)))

    # 5. Distinct star vs. extreme arithmetic orbit: x = 3/8, b = 7, N = 4 gives D_4* = 3/8 < 1/2
    #    while D_4 = 3/4 > 1/2 (accepted by two-gap verifier, missed by strict > 3/8 or > 1/2 star test).
    orbit_pts = [(Fraction(3, 8) * (7 ** i)) % 1 for i in range(4)]
    require(star_discrepancy(orbit_pts) == Fraction(3, 8), "orbit-star")
    require(extreme_discrepancy(orbit_pts) == Fraction(3, 4), "orbit-extreme")
    require(exec_twogap_accept_int(4, 7, a_tie4), "orbit-twogap-accepted")

    return (f"twogap checks={pairs_checked} hi-hits={true_hi_hits} accepted={accepted_hits} "
            f"wrap-shift=1/16 star-jump=1/3 orbit=3/8-vs-3/4")


def check_precision_regressions():
    # Phase 95 quadratic-cap regression (N=16, b=2^32): 37 bits allows 1/2 turn, 485 bits sharp 1/32.
    n = 16
    b_quad = 1 << 32
    pow_quad = b_quad ** (n - 1)
    old_quad = 2 * n + 5
    p_quad = 2 * n * (n - 1) + 5
    delta_quad = Fraction(1, 2 * pow_quad)
    require(old_quad == 37 and p_quad == 485, "quad-params")
    require(delta_quad <= Fraction(1, 1 << old_quad) and pow_quad * delta_quad == Fraction(1, 2),
            "quad-half-turn")
    reject("half-turn", lambda: require(pow_quad * delta_quad <= Fraction(1, 32), "half-turn"))
    reject("sample-movement", lambda: certify_sample_movement(Fraction(pow_quad, 1 << (p_quad - 1))))
    certify_sample_movement(Fraction(pow_quad, 1 << p_quad))
    require(32 * pow_quad == (1 << p_quad), "quad-sharp")

    # Phase 97 C2 linear-cap precision (N=16, b=2^16): 21 bits allows 1/2 turn, 245 bits sharp 1/32.
    b_lin = 1 << 16
    pow_lin = b_lin ** (n - 1)
    old_lin = n + 5
    p_lin = two_gap_precision(n)
    delta_lin = Fraction(1, 2 * pow_lin)
    require(old_lin == 21 and p_lin == 245, "lin-params")
    require(delta_lin <= Fraction(1, 1 << old_lin) and pow_lin * delta_lin == Fraction(1, 2),
            "lin-half-turn")
    reject("half-turn", lambda: require(pow_lin * delta_lin <= Fraction(1, 32), "half-turn"))
    reject("sample-movement", lambda: certify_sample_movement(Fraction(pow_lin, 1 << (p_lin - 1))))
    certify_sample_movement(Fraction(pow_lin, 1 << p_lin))
    require(32 * pow_lin == (1 << p_lin), "lin-sharp")

    return f"regression N={n} quad={old_quad}->485 lin={old_lin}->{p_lin} ceiling=1/32"


def pad_bits(width, value):
    require(value >= 0, "negative-value")
    raw = "" if value == 0 else bin(value)[2:]
    require(len(raw) <= width, "missing-top-base")
    return ("0" * (width - len(raw))) + raw


def decode_padded_base(n, word):
    if len(word) != n + 1 or not (set(word) <= {"0", "1"}):
        return None
    val = int(word, 2)
    if 2 <= val <= (1 << n):
        return val
    return None


def parse_twogap_tuple(raw):
    # Canonical self-delimiting binary encoding 1^N 0 z with N >= 1 and |z| <= N + 1.
    if not raw or not (set(raw) <= {"0", "1"}) or "0" not in raw:
        raise ValueError("malformed-tuple")
    sep = raw.index("0")
    if sep < 1:
        raise ValueError("malformed-tuple")
    n = sep
    prefix = raw[sep + 1:]
    if len(prefix) > n + 1:
        raise ValueError("malformed-tuple")
    return n, prefix


def decide_twogap_tuple_total(raw, approx_table, num_thr=3, den_thr=8):
    try:
        n, prefix = parse_twogap_tuple(raw)
    except ValueError:
        return False
    a_num = approx_table(n)
    rem = (n + 1) - len(prefix)
    for mask in range(1 << rem):
        suffix = "" if rem == 0 else ("0" * rem + bin(mask)[2:])[-rem:]
        b = decode_padded_base(n, prefix + suffix)
        if b is not None and exec_twogap_accept_int(n, b, a_num, num_thr, den_thr):
            return True
    return False


def prefix_search_from_oracle(n, oracle):
    require(n >= 1, "horizon")
    queries = [""]
    if not oracle(""):
        require(len(queries) <= n + 2, "query-budget")
        return [], queries
    prefix = ""
    for _ in range(n + 1):
        cand_zero = prefix + "0"
        queries.append(cand_zero)
        if oracle(cand_zero):
            prefix = cand_zero
        else:
            prefix = prefix + "1"
    require(len(queries) == n + 2, "query-budget")
    decoded = decode_padded_base(n, prefix)
    require(decoded is not None, "invalid-completion")
    return [decoded], queries


def counted_prefix_search(n, raw_oracle, extra_unlogged_call=False):
    actual_calls = []

    def tracked_oracle(prefix):
        require(len(prefix) <= n + 1, "query-width")
        actual_calls.append(prefix)
        require(len(actual_calls) <= n + 2, "query-budget")
        return raw_oracle(prefix)

    if extra_unlogged_call:
        tracked_oracle("")
    out, reported_log = prefix_search_from_oracle(n, tracked_oracle)
    require(reported_log == actual_calls, "unlogged-oracle-call")
    expected_calls = 1 if out == [] else n + 2
    require(len(actual_calls) == expected_calls, "query-budget")
    return out, actual_calls


def requests_stream(limit, source):
    serial = 0
    for n in range(1, limit.bit_length() ** 2 + 1):
        scale = 1 << (1 + isqrt(n - 1))
        for target in source(n):
            serial += 1
            slot = 2 * serial * scale
            if slot > limit:
                return
            yield slot, target


def local_active(limit, source, suppress_dups=True, strict_halfslot=True):
    active = {}
    seen = set()
    for slot, target in requests_stream(limit, source):
        cond_slot = (2 * target > slot) if strict_halfslot else (2 * target >= slot)
        cond_dup = (target not in seen) if suppress_dups else True
        if cond_slot and cond_dup:
            active[slot] = target
        seen.add(target)
    return active


def free_count(holes, bound):
    return bound - sum(h <= bound for h in holes)


def free_select(holes, rank, bound):
    require(rank >= 1 and free_count(holes, bound) >= rank, "select-range")
    lo, hi = 1, bound
    while lo < hi:
        mid = (lo + hi) // 2
        if free_count(holes, mid) < rank:
            lo = mid + 1
        else:
            hi = mid
    return lo


def compiled_order(j, source, window_mult=4):
    active = local_active(window_mult * j, source)
    if j in active:
        return active[j] + 1
    return free_select(active.values(), free_count(active, j), 2 * j) + 1


def compiled_inverse(b, source):
    t = b - 1
    active = local_active(2 * t, source)
    rev = {v: k for k, v in active.items()}
    if t in rev:
        return rev[t]
    return free_select(active, free_count(rev, t), 2 * t)


def check_prefix_search_and_compiler():
    # 1. Bijection of fixed-width (N + 1)-bit padding onto [2, 2^N] and N-bit truncation failure.
    for n in range(1, 7):
        seen_words = set()
        for b in range(2, (1 << n) + 1):
            w = pad_bits(n + 1, b)
            require(len(w) == n + 1 and decode_padded_base(n, w) == b, "pad-roundtrip")
            seen_words.add(w)
        require(len(seen_words) == (1 << n) - 1, "pad-bijection")
        valid_decoded = [
            decode_padded_base(n, ("0" * (n + 1) + bin(m)[2:])[-(n + 1):])
            for m in range(1 << (n + 1))
        ]
        require([v for v in valid_decoded if v is not None] == list(range(2, (1 << n) + 1)),
                "pad-filter-exact")
        reject("missing-top-base", lambda n_cur=n: pad_bits(n_cur, 1 << n_cur))

    # 2. Hit trace at N=5 (m=6 bits, N+2=7 live oracle calls) on x = 3/31: least hit is b = 5 ("000101"),
    #    exercising both 0- and 1-extensions and rejecting dead prefix "0000" (bases 0..3).
    def approx_3_31(n_val):
        return (3 << two_gap_precision(n_val)) // 31

    oracle_hit = lambda z: decide_twogap_tuple_total(("1" * 5) + "0" + z, approx_3_31)
    require(not oracle_hit("0000"), "dead-prefix")
    out_hit, log_hit = counted_prefix_search(5, oracle_hit)
    brute_5 = [
        b for b in range(2, 33)
        if exec_twogap_accept_int(5, b, approx_3_31(5))
    ]
    require(brute_5[0] == 5 and out_hit == [5] and len(log_hit) == 7, "hit-search-trace")
    require(log_hit == ["", "0", "00", "000", "0000", "00010", "000100"], "hit-query-sequence")

    # 3. Synthetic top-endpoint witness b = 2^N ("1" + "0"*N) trace requiring bit N+1 (6 live calls at N=4).
    n_top = 4
    oracle_top = lambda z: len(z) <= n_top + 1 and ("1" + ("0" * n_top)).startswith(z)
    out_top, log_top = counted_prefix_search(n_top, oracle_top)
    require(out_top == [1 << n_top] and len(log_top) == n_top + 2, "top-endpoint-search")

    # 4. Genuine arithmetic no-hit trace: x = 985/1393 at N=5 under parameterized two-gap
    #    threshold 11/16 (separating > 3/4 from > 5/8) has zero hits in [2, 32] -> 1 live call, [].
    def approx_985_1393(n_val):
        return (985 << two_gap_precision(n_val)) // 1393

    oracle_nohit = lambda z: decide_twogap_tuple_total(
        ("1" * 5) + "0" + z, approx_985_1393, num_thr=11, den_thr=16
    )
    out_nohit, log_nohit = counted_prefix_search(5, oracle_nohit)
    require(out_nohit == [] and log_nohit == [""], "nohit-search-trace")

    # Synthetic empty oracle at default 3/8 interface directly -> 1 live call, [].
    out_empty, log_empty = counted_prefix_search(6, lambda _z: False)
    require(out_empty == [] and log_empty == [""], "empty-oracle-trace")

    reject("query-budget", lambda: counted_prefix_search(5, oracle_hit, extra_unlogged_call=True))
    reject("unlogged-oracle-call", lambda: counted_prefix_search(5, oracle_nohit, extra_unlogged_call=True))

    # 5. Malformed tuple rejections (empty, missing 0 delimiter, N=0 leading 0, overlong prefix, non-binary).
    malformed = ("", "1", "1111", "0", "010", "111000000", "1101a")
    for bad in malformed:
        require(not decide_twogap_tuple_total(bad, approx_3_31), "total-rejects-malformed")
        reject("malformed-tuple", lambda s=bad: parse_twogap_tuple(s))

    # 6. Compile prefix-search generator across horizons 1..5 into stateless permutation + C1-m1 4j control.
    def gen_targets(n_val):
        if n_val > 5:
            return ()
        res, _ = counted_prefix_search(
            n_val, lambda z, nh=n_val: decide_twogap_tuple_total(("1" * nh) + "0" + z, approx_3_31)
        )
        return tuple(b - 1 for b in res)

    prefix_vals = [compiled_order(j, gen_targets) for j in range(1, 257)]
    require(sorted(prefix_vals) == list(range(2, 258)), "compiled-bijection")
    for j_idx, b_val in enumerate(prefix_vals, 1):
        require(compiled_inverse(b_val, gen_targets) == j_idx, "compiled-inverse")
        require(j_idx <= 2 * (b_val - 1), "compiled-linear-inv")
    pos_5 = compiled_inverse(5, gen_targets)
    # At N=5, serial <= 5, scale = 2^3 = 8, so deadline <= 2 * 5 * 8 = 80.
    require(pos_5 <= 80 and exec_twogap_accept_int(5, compiled_order(pos_5, gen_targets), approx_3_31(5)),
            "compiled-hit-deadline")

    # 7. Active-table duplicate suppression & exact half-slot boundary (2 * target == slot):
    #    targets (9, 9, 6, 10) at N=1 get slots (4, 8, 12, 16) -> active table is precisely {(4, 9), (16, 10)}.
    def boundary_dup_source(n_val):
        return (9, 9, 6, 10) if n_val == 1 else ()

    active_bd = tuple(sorted(local_active(64, boundary_dup_source).items()))
    require(active_bd == ((4, 9), (16, 10)), "active-dup-halfslot")
    bd_prefix = [compiled_order(j, boundary_dup_source) for j in range(1, 33)]
    require(sorted(bd_prefix) == list(range(2, 34)), "bd-bijection")
    for j_idx, b_val in enumerate(bd_prefix, 1):
        require(compiled_inverse(b_val, boundary_dup_source) == j_idx, "bd-inverse")
    require(compiled_inverse(10, boundary_dup_source) == 4, "bd-active-first")
    require(compiled_inverse(7, boundary_dup_source) == 7 and 7 <= 12, "bd-halfslot-deadline")
    require(compiled_inverse(11, boundary_dup_source) == 16, "bd-active-last")

    def dup_unsuppressed_corrupt():
        bad_act = local_active(64, boundary_dup_source, suppress_dups=False)
        require(len(set(bad_act.values())) == len(bad_act), "duplicate-target")

    def halfslot_weak_corrupt():
        bad_act = local_active(64, boundary_dup_source, strict_halfslot=False)
        require(all(2 * t_val > s_val for s_val, t_val in bad_act.items()), "halfslot-boundary")

    reject("duplicate-target", dup_unsuppressed_corrupt)
    reject("halfslot-boundary", halfslot_weak_corrupt)

    # 8. C1-m1 regression control: dense(1) = (3, 5, 7, 9, 11, 13) requires 4*j forward cutoff at j=7.
    def dense_source(n_val):
        return (3, 5, 7, 9, 11, 13) if n_val == 1 else ()

    dense_prefix = [compiled_order(j, dense_source) for j in range(1, 33)]
    require(sorted(dense_prefix) == list(range(2, 34)), "dense-bijection")
    for j_idx, b_val in enumerate(dense_prefix, 1):
        require(compiled_inverse(b_val, dense_source) == j_idx, "dense-inverse")
    require(compiled_order(7, dense_source) == 11, "dense-4j-exact")
    require(compiled_order(16, dense_source) == 10, "dense-slot16")

    def distant_source(n_val):
        return (1 << 256,) if n_val == 81 else ()

    require(compiled_order(1024, distant_source) == (1 << 256) + 1, "distant-quadratic-horizon")
    require(compiled_inverse((1 << 256) + 1, distant_source) == 1024, "distant-inverse")

    def half_window_corrupt():
        wrong = compiled_order(7, dense_source, window_mult=2)
        require(wrong != compiled_order(16, dense_source), "window-cutoff")

    reject("window-cutoff", half_window_corrupt)

    return (f"prefix hit-base={out_hit[0]} queries={len(log_hit)} nohit-queries={len(log_nohit)} "
            f"malformed={len(malformed)} compiled-pos5={pos_5} active=((4,9),(16,10)) dense7=11")


def check_kl_entropy_bounds():
    # Exact rational brackets via (1/2) ln((1+t)/(1-t)) = sum_{k>=0} t^(2k+1)/(2k+1):
    #   t = 1/2 -> (1/2) ln 3 = D_KL(3/4 || 1/4) (midpoint upper bound at eps=1/2, NOT the minimizer!);
    #   t = 1/3 -> (1/2) ln 2, so ln 2 = 2 * sum_{k>=0} 1/((2k+1)*3^(2k+1)).
    half_ln3_lower = sum(Fraction(1, (2 * k + 1) * (1 << (2 * k + 1))) for k in range(6))
    # Geometric remainder k >= 6: <= (1 / (13 * 2^13)) * (1 / (1 - 1/4)) = 4 / (39 * 2^13).
    half_ln3_upper = half_ln3_lower + Fraction(4, 39 * (1 << 13))

    ln2_lower = 2 * sum(Fraction(1, (2 * k + 1) * (3 ** (2 * k + 1))) for k in range(5))
    # Exact geometric remainder k >= 5: <= 2 * (1 / (11 * 3^11)) * (9 / 8) = 9 / (44 * 3^11) = 1 / (44 * 3^9).
    ln2_rem = Fraction(9, 44 * (3 ** 11))
    require(ln2_rem == Fraction(1, 44 * (3 ** 9)), "ln2-remainder-exact")
    ln2_upper = ln2_lower + ln2_rem

    require(Fraction(1, 2) < half_ln3_lower < half_ln3_upper < ln2_lower < ln2_upper, "kl-separation")
    # Midpoint p = (1 - eps)/2 = 1/4 is NOT the minimizer of f(p) = D_KL(p + 1/2 || p):
    # f'(1/4) = 2 ln 3 - 8/3 < 0.
    require(4 * half_ln3_upper < Fraction(8, 3), "midpoint-deriv-negative")
    # Witness p = 1/3 gives 6 f(1/3) = ln(5^5 / 2^7) < ln 27 = 6 * (1/2) ln 3 < 6 ln 2:
    # 5^5 = 3125 < 3456 = 27 * 2^7, and 3 < 2^2 = 4.
    require((5 ** 5) < (3 ** 3) * (1 << 7) and 3 < (1 << 2), "witness-third-below-half-ln3")
    # Rigorous rate-ratio bracket a(1/2) = I(1/2) / ln 2 in (72/100, 79/100):
    # lower bound I(1/2) >= 1/2 and 36 * ln 2 < 25 => (1/2)/ln 2 > 72/100;
    # upper bound I(1/2) <= f(1/3) and 5^500 < 2^1174 => f(1/3)/ln 2 < 79/100 < 1.
    require(36 * ln2_upper < 25, "rate-a-half-lower-72")
    require((5 ** 500) < (1 << 1174), "rate-a-half-upper-79")

    # Parameterized eps = 1/4: 1/8 <= I(1/4) <= f(3/8) = (1/4) ln(5/3) < ln 2 since 5 < 3 * 2^4.
    require(5 < 3 * (1 << 4), "quarter-midpoint-below-ln2")

    # Parameterized eps = 3/4:
    #   Pinsker lower bound I(3/4) >= 2*(3/4)^2 = 9/8 > ln 2 (linear cap 2^N fails eventually);
    #   asymmetric witness p = 1/5 gives 20 f(1/5) = ln(19^19 / 2^42) < 40 ln 2 since 19^19 < 2^82
    #   (so I(3/4) <= f(1/5) < 2 ln 2: quadratic cap 2^(2N) and cubic cap 2^(3N) succeed eventually,
    #    whereas midpoint p = 1/8 had f(1/8) = (3/4) ln 7 > 2 ln 2 via 2^8 < 7^3 < 2^9).
    require(ln2_upper < Fraction(9, 8), "three-quarters-above-ln2")
    require((19 ** 19) < (1 << 82), "quadratic-cap-succeeds")
    require((1 << 8) < (7 ** 3) < (1 << 9), "midpoint-seventh-between-2-and-3")
    reject("cap-too-small", lambda: require(Fraction(9, 8) <= ln2_lower, "cap-too-small"))

    return ("entropy 1/2<=I(1/2)<=f(1/3)<(1/2)ln3<ln2 a(1/2)in(72/100,79/100) "
            "ln2<9/8<=I(3/4)<=f(1/5)<2ln2")


def build_transcript():
    summary = [
        check_twogap_and_boundaries(),
        check_precision_regressions(),
        check_prefix_search_and_compiler(),
        check_kl_entropy_bounds(),
        ("rejected sample-movement base-range strict-threshold star-cut-instability "
         "half-turn missing-top-base malformed-tuple query-budget unlogged-oracle-call "
         "duplicate-target halfslot-boundary window-cutoff cap-too-small"),
    ]
    return ("\n".join(summary) + "\n").encode("ascii")


def main(argv_list):
    output = build_transcript()
    require(b"\r" not in output, "cr-byte")
    if argv_list:
        if argv_list == ["--check"]:
            require(hashlib.sha256(output).hexdigest() == EXPECTED_SHA256, "transcript-mismatch")
            sibling = Path(__file__).with_name("expected.txt")
            if sibling.is_file():
                require(sibling.read_bytes() == output, "transcript-mismatch")
        elif len(argv_list) == 2 and argv_list[0] == "--check":
            require(Path(argv_list[1]).read_bytes() == output, "transcript-mismatch")
            require(hashlib.sha256(output).hexdigest() == EXPECTED_SHA256, "transcript-mismatch")
        elif len(argv_list) == 1 and not argv_list[0].startswith("-"):
            require(Path(argv_list[0]).read_bytes() == output, "transcript-mismatch")
            require(hashlib.sha256(output).hexdigest() == EXPECTED_SHA256, "transcript-mismatch")
        else:
            raise ValueError("cli-arguments")
    sys.stdout.buffer.write(output)


if __name__ == "__main__":
    main(sys.argv[1:])
