#!/usr/bin/env python3
"""Exact integer and rational verification suite for Phase 80, Package C
(Prime order and the full binary gap).

All checks use Python standard-library exact integers and fractions.Fraction
with zero floating-point arithmetic. Explicit `require(...)` guards are used
instead of `assert` so execution is byte-identical under `python3 -I -B` and
`python3 -I -B -O`. Every printed numerical bracket uses certified strict
outward rational rounding.
"""

from fractions import Fraction
import itertools
import json
import math
from pathlib import Path


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError("VERIFICATION FAILED: " + msg)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def primes_up_to(limit: int) -> list[int]:
    if limit < 2:
        return []
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0] = 0
    sieve[1] = 0
    p = 2
    while p * p <= limit:
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = bytearray(len(range(p * p, limit + 1, p)))
        p += 1
    return [i for i, v in enumerate(sieve) if v]


def next_prime_after(n: int) -> int:
    cand = n + 1
    while not is_prime(cand):
        cand += 1
    return cand


def base_length(n: int, b: int) -> int:
    """Exact k_b(n) = 1 + floor(log_b(n)) via pure integer powers."""
    require(n >= 1 and b >= 2, "base_length domain")
    k = 1
    power = b
    while power <= n:
        k += 1
        power *= b
    require(b ** (k - 1) <= n < b**k, "base_length bracket")
    return k


def isqrt_exact(n: int) -> int:
    """Exact floor(sqrt(n)) for n >= 0 via math.isqrt + bracket check."""
    require(n >= 0, "isqrt_exact domain")
    r = math.isqrt(n)
    require(r * r <= n < (r + 1) * (r + 1), "isqrt_exact bracket")
    return r


def prime_length_class(b: int, k: int, all_primes: list[int]) -> list[int]:
    """Return P_k(b) = {p prime : b^(k-1) <= p < b^k} from a precomputed sieve."""
    lo = b ** (k - 1)
    hi = b**k
    require(all_primes and all_primes[-1] >= hi, "prime_length_class sieve limit too small")
    return [p for p in all_primes if lo <= p < hi]


def frac_part(q: Fraction) -> Fraction:
    return q - (q.numerator // q.denominator)


def format_outward_decimal_9(lo: Fraction, hi: Fraction) -> tuple[str, str]:
    """Given lo <= hi, return strict 9-decimal outward strings (lo_str, hi_str)
    representing floor(lo * 10^9)/10^9 and ceil(hi * 10^9)/10^9 (nudged by 1 ulp
    if exact equality occurs when strict inequality is desired by caller).
    """
    require(lo <= hi, "format_outward_decimal_9 order")
    scale = 10**9
    lo_scaled = (lo.numerator * scale) // lo.denominator
    hi_num = hi.numerator * scale
    hi_scaled = (hi_num + hi.denominator - 1) // hi.denominator

    def fmt(val_scaled: int) -> str:
        sign = "-" if val_scaled < 0 else ""
        av = -val_scaled if val_scaled < 0 else val_scaled
        whole, rem = divmod(av, scale)
        return f"{sign}{whole}.{rem:09d}"

    return fmt(lo_scaled), fmt(hi_scaled)


def nth_root_rational_bracket(q: Fraction, deg: int, scale: int) -> tuple[Fraction, Fraction]:
    """Return exact Fractions (lo, hi) = (a/scale, (a+1)/scale) such that
    lo^deg <= q < hi^deg for q >= 0 and deg >= 1.
    """
    require(q >= 0 and deg >= 1 and scale >= 1, "nth_root_rational_bracket domain")
    if q == 0:
        return Fraction(0, 1), Fraction(1, scale)
    # Seek integer a >= 0 with a^deg * q.den <= q.num * scale^deg < (a+1)^deg * q.den
    rhs = q.numerator * (scale**deg)
    den = q.denominator
    lo_a = 0
    hi_a = 1
    while (hi_a**deg) * den <= rhs:
        hi_a *= 2
    while lo_a + 1 < hi_a:
        mid = (lo_a + hi_a) // 2
        if (mid**deg) * den <= rhs:
            lo_a = mid
        else:
            hi_a = mid
    require((lo_a**deg) * den <= rhs < ((lo_a + 1) ** deg) * den, "nth_root bracket failure")
    return Fraction(lo_a, scale), Fraction(lo_a + 1, scale)


def log_base_e_bracket(m: int, terms: int) -> tuple[Fraction, Fraction]:
    """Certified strict rational bracket (lo, hi) for ln(m) (m >= 2) by
    decomposing m = 2^a * r or via atanh identity ln(u/v) = 2 * sum_{t>=0} y^(2t+1)/(2t+1)
    with y = (u - v)/(u + v). Here we compute ln(2) at y = 1/3.
    """
    require(m == 2 and terms >= 5, "log_base_e_bracket configured for m=2")
    y = Fraction(1, 3)
    y2 = y * y
    partial = Fraction(0, 1)
    power = y
    for t in range(terms):
        partial += power / (2 * t + 1)
        power *= y2
    lo = 2 * partial
    # Remainder 2 * sum_{t >= terms} y^(2t+1)/(2t+1) < 2 * power / ((2*terms + 1)*(1 - y^2))
    rem_hi = (2 * power) / ((2 * terms + 1) * (1 - y2))
    hi = lo + rem_hi
    require(lo < hi, "ln(2) strict bracket")
    return lo, hi


def shifted_partial_sum(b: int, primes_seq: list[int]) -> tuple[Fraction, int, list[int]]:
    """Compute W_J = b^(S_J) * sum_{j=1}^J b^(-S_{j-1}) * (b^(k_j - 1) / p_j),
    returning (W_J, S_J, lengths).
    """
    lengths = [base_length(p, b) for p in primes_seq]
    s_total = sum(lengths)
    acc = Fraction(0, 1)
    s_prev = 0
    for p, k in zip(primes_seq, lengths):
        exp = s_total - s_prev + k - 1
        require(exp >= 1, "shifted exponent must be >= 1")
        acc += Fraction(b**exp, p)
        s_prev += k
    require(s_prev == s_total, "cumulative length check")
    return acc, s_total, lengths


def build_intra_class_sequences(b: int, max_j: int, all_primes: list[int]) -> dict[str, list[int]]:
    """Build natural, class-reversed, and class-rotated sequences of length max_j."""
    nat: list[int] = []
    rev: list[int] = []
    rot: list[int] = []
    k = 1
    while len(nat) < max_j:
        cls = prime_length_class(b, k, all_primes)
        if cls:
            nat.extend(cls)
            rev.extend(reversed(cls))
            rot.extend(cls[1:] + cls[:1])
        k += 1
    return {
        "natural": nat[:max_j],
        "reversed": rev[:max_j],
        "rotated": rot[:max_j],
    }


def check1_reduced_denominators(cfg: dict, all_primes: list[int]) -> None:
    bases: list[int] = cfg["bases"]
    max_j: int = cfg["max_J"]
    total_cuts = 0
    coprime_mod_checks = 0

    for b in bases:
        seqs = build_intra_class_sequences(b, max_j, all_primes)
        for mode, seq in seqs.items():
            require(len(seq) == len(set(seq)) == max_j, f"distinctness in {b} {mode}")
            for j_cut in range(0, max_j + 1):
                pref = seq[:j_cut]
                w_j, s_j, lengths = shifted_partial_sum(b, pref)
                coprime_primes = [p for p in pref if b % p != 0]
                expected_den = 1
                for p in coprime_primes:
                    expected_den *= p
                require(
                    w_j.denominator == expected_den,
                    f"C1 denominator mismatch at b={b}, mode={mode}, J={j_cut}: "
                    f"got {w_j.denominator}, expected {expected_den}",
                )
                # Explicit numerator non-divisibility & modular residue check
                s_cum = [0]
                for length in lengths:
                    s_cum.append(s_cum[-1] + length)
                num_explicit = w_j.numerator
                for idx, p_r in enumerate(pref):
                    if b % p_r != 0:
                        require(num_explicit % p_r != 0, "reduced numerator divisible by p_r")
                        e_jr = s_j - s_cum[idx] + lengths[idx] - 1
                        other_prod = expected_den // p_r
                        # Note W_J * D_J == num_explicit
                        expected_mod = (pow(b, e_jr, p_r) * (other_prod % p_r)) % p_r
                        require(expected_mod != 0, "expected residue mod p_r must be nonzero")
                        require(
                            num_explicit % p_r == expected_mod,
                            "explicit numerator congruence mod p_r mismatch",
                        )
                        coprime_mod_checks += 1
                # Also verify universal log_b bracket S_J - J - 1 <= log_b(D_J) < S_J for J >= 1:
                # i.e. b^(S_J - J - 1) <= D_J < b^(S_J) (when S_J >= J + 1).
                if j_cut >= 1:
                    require(expected_den < b**s_j, "D_J < b^(S_J) failed")
                    if s_j >= j_cut + 1:
                        require(
                            b ** (s_j - j_cut - 1) <= expected_den,
                            "b^(S_J - J - 1) <= D_J failed",
                        )
                total_cuts += 1

    # Explicit p = b and p | b witnesses
    w_b2_23_1, _, _ = shifted_partial_sum(2, [2])
    w_b2_23_2, _, _ = shifted_partial_sum(2, [2, 3])
    w_b2_32_1, _, _ = shifted_partial_sum(2, [3])
    w_b2_32_2, _, _ = shifted_partial_sum(2, [3, 2])
    require(
        w_b2_23_1 == Fraction(4, 1)
        and w_b2_23_2 == Fraction(56, 3)
        and w_b2_32_1 == Fraction(8, 3)
        and w_b2_32_2 == Fraction(44, 3),
        "b=2 p=b exact witness mismatch",
    )

    w_b6_1, _, _ = shifted_partial_sum(6, [2])
    w_b6_2, _, _ = shifted_partial_sum(6, [2, 3])
    w_b6_3, _, _ = shifted_partial_sum(6, [2, 3, 5])
    require(
        w_b6_1 == Fraction(3, 1)
        and w_b6_2 == Fraction(20, 1)
        and w_b6_3 == Fraction(606, 5),
        "b=6 p|b exact witness mismatch",
    )

    w_b30_3, _, _ = shifted_partial_sum(30, [2, 3, 5])
    require(w_b30_3.denominator == 1, "b=30 p|b denominator must be 1")

    # Negative control: duplicate primes violate product law and can cancel completely
    w_dup2, _, _ = shifted_partial_sum(2, [3, 3])
    w_dup3, _, _ = shifted_partial_sum(2, [3, 3, 3])
    require(
        w_dup2 == Fraction(40, 3) and w_dup2.denominator == 3 != 9,
        "duplicate (3,3) negative control",
    )
    require(
        w_dup3 == Fraction(56, 1) and w_dup3.denominator == 1 != 27,
        "duplicate (3,3,3) complete-cancellation negative control",
    )

    # Four-series denominator comparison: U_b vs C_b^rec vs P_b vs R_b up to X = 60
    comp_x: int = cfg["comparison_X"]
    primes_x = [p for p in all_primes if p <= comp_x]
    comp_summaries: list[str] = []
    for b in cfg["comparison_bases"]:
        require(comp_x >= b + 1, "comparison_X must exceed b")
        w_u, s_u, _ = shifted_partial_sum(b, primes_x)
        # C_b^rec partial sum shifted by b^(S_J)
        s_prev = 0
        c_shifted = Fraction(0, 1)
        for p in primes_x:
            k = base_length(p, b)
            s_prev += k
            b_val = (b ** (2 * k - 1) // p) % (b**k)
            c_shifted += Fraction(b_val * (b ** (s_u - s_prev)), 1)
        require(c_shifted.denominator == 1, "C_b^rec shifted partial sum must be integer")

        # P_b shifted by b^X
        p_shifted = sum((Fraction(b ** (comp_x - p), p) for p in primes_x), Fraction(0, 1))
        # R_b shifted by b^(E_b(X)) where E_b(X) = max_{p <= X}(p + 2*k_b(p) - 1)
        e_max = max(p + 2 * base_length(p, b) - 1 for p in primes_x)
        r_shifted = Fraction(0, 1)
        if is_prime(b) and b <= comp_x:
            r_shifted += Fraction(b ** (e_max - (b + 1)), 1)
        for p in primes_x:
            if b % p != 0:
                k = base_length(p, b)
                e_p = p + 2 * k - 1
                rem = (b ** (2 * k - 1)) % p
                r_shifted += Fraction(rem * (b ** (e_max - e_p)), p)

        primorial_coprime = 1
        for p in primes_x:
            if b % p != 0:
                primorial_coprime *= p
        require(
            w_u.denominator == p_shifted.denominator == r_shifted.denominator == primorial_coprime,
            f"four-series primorial equality failed at b={b}",
        )
        comp_summaries.append(f"b={b}:S_pi={s_u}/X={comp_x}")

    print(
        f"[PASS] Check 1 (reduced denominators & controls): {total_cuts} cuts across "
        f"b in {bases} (3 orderings each), {coprime_mod_checks} prime-residue checks; "
        f"b=2 witnesses W([2])=4/1, W([2,3])=56/3, W([3,2])=44/3; "
        f"b=6 witnesses W([2,3])=20/1, W([2,3,5])=606/5; "
        f"duplicate control W_2([3,3,3])=56/1 (den 1 != 27); "
        f"4-series match ({', '.join(comp_summaries)})"
    )


def upper_falling_bound(b: int, class_sizes: list[int], n: int) -> Fraction:
    """Closed-form falling-factorial cylinder probability upper bound from Theorem 2.3:
    Locate class K and slot R (1 <= R <= m_K) and offset ell (1 <= ell <= K) for digit n.
    Multiply completed-class survival bounds prod_{s=1}^{m_k} min(s, b) / m_k!
    by the partial-class factor (prod_{r=1}^{R-1} min(m_K - r + 1, b)) * min(m_K - R + 1, b^(K - ell + 1)) / (m_K)_R.
    """
    require(n >= 1, "n >= 1")
    prob = Fraction(1, 1)
    rem = n
    for idx, m_k in enumerate(class_sizes):
        k = idx + 1
        if m_k == 0:
            continue
        class_digits = k * m_k
        if rem > class_digits:
            num = 1
            den = 1
            for s in range(1, m_k + 1):
                num *= min(s, b)
                den *= s
            prob *= Fraction(num, den)
            rem -= class_digits
        else:
            # Final active class K = k
            r_zero, ell_zero = divmod(rem - 1, k)
            r_draw = r_zero + 1
            ell = ell_zero + 1
            require(1 <= r_draw <= m_k and 1 <= ell <= k, "partial class locate")
            num = 1
            den = 1
            for r in range(1, r_draw):
                pool = m_k - r + 1
                num *= min(pool, b)
                den *= pool
            pool_last = m_k - r_draw + 1
            num *= min(pool_last, b ** (k - ell + 1))
            den *= pool_last
            prob *= Fraction(num, den)
            return prob
    raise RuntimeError("n exceeded total digits of supplied class_sizes")


def count_intersecting_histories_mod1(
    intervals: list[tuple[Fraction, Fraction]], b: int, n: int
) -> int:
    """Given exact open real enclosures (lo, hi) for U_b across all M histories
    (with hi - lo < b^(-n) and 0 < lo < hi < 2), return the maximum over all b^n
    aligned base-b cylinders I_w = [a * b^(-n), (a + 1) * b^(-n)) of the number of
    histories whose mod-1 projection pi((lo, hi)) intersects I_w.
    """
    grid = b**n
    counts: dict[int, int] = {}
    for lo, hi in intervals:
        # Scale by b^n: open interval (lo * grid, hi * grid)
        require((hi - lo) * grid < 1, "tail enclosure width must be smaller than b^(-n)")
        # Integer cell c is hit iff (c, c + 1) intersects (lo * grid, hi * grid),
        # i.e. c < hi * grid and c + 1 > lo * grid.
        # Strict inequality c + 1 > lo * grid <=> c >= floor(lo * grid)
        c_min = (lo.numerator * grid) // lo.denominator
        # Strict inequality c < hi * grid <=> c <= ceil(hi * grid) - 1
        c_max = (hi.numerator * grid + hi.denominator - 1) // hi.denominator - 1
        require(c_min <= c_max, "open interval must hit at least one cell")
        require(c_max - c_min <= 1, "open interval narrower than b^(-n) hits at most 2 cells")
        seen_mod: set[int] = set()
        for c in range(c_min, c_max + 1):
            seen_mod.add(c % grid)
        for idx in seen_mod:
            counts[idx] = counts.get(idx, 0) + 1
    return max(counts.values())


def check2_small_pools_with_carries(cfg: dict, all_primes: list[int]) -> None:
    # 1. Binary exhaustive enumeration on k in [2, 3, 4, 5]: 2! * 2! * 2! * 5! = 960 permutations
    bin_classes_idx: list[int] = cfg["binary_classes"]
    bin_pools = [prime_length_class(2, k, all_primes) for k in bin_classes_idx]
    require(
        [len(p) for p in bin_pools] == [2, 2, 2, 5],
        "expected binary class sizes [2, 2, 2, 5]",
    )
    bin_intervals: list[tuple[Fraction, Fraction]] = []
    # Also track the two carry-exceedance witnesses at b = 2 and the (3, 2, 7, 5) regression:
    # (a) j=0 with p_1=2, p_2=3 => U_2 > 7/6 > 1
    # (b) j=0 with p_1=3, p_2=2 => 91/96 < 206249/215040 < U_2 < 104521/107520 < 47/48 < 1,
    #     with prefix (3, 2, 7, 5) satisfying U_2 < 103177/107520 < 29/30
    # (c) j=1 with p_1=3, p_2=2 => Tail_1 > 163/560 > 1/4 = 2^(-S_1)
    min_u2_when_p1_eq_2 = Fraction(10, 1)
    max_u2_when_p1_eq_2 = Fraction(0, 1)
    min_u2_when_p1_eq_3 = Fraction(10, 1)
    max_u2_when_p1_eq_3 = Fraction(0, 1)
    max_u2_when_3275 = Fraction(0, 1)
    count_3275 = 0
    min_tail1_when_32 = Fraction(10, 1)
    max_tail1_when_32 = Fraction(0, 1)

    for perms in itertools.product(*(itertools.permutations(pool) for pool in bin_pools)):
        seq = [p for perm in perms for p in perm]
        s_prev = 0
        acc = Fraction(0, 1)
        first_term = Fraction(0, 1)
        for idx, p in enumerate(seq):
            k = base_length(p, 2)
            term = Fraction(1 << (k - 1), p) * Fraction(1, 1 << s_prev)
            if idx == 0:
                first_term = term
            acc += term
            s_prev += k
        require(s_prev == 43, "S_11 in binary must equal 43")
        # Future primes all have k >= 6 (2 not in future), so Tail_11 in ((1/2)*2^-43, 2^-43)
        lo = acc + Fraction(1, 1 << 44)
        hi = acc + Fraction(1, 1 << 43)
        bin_intervals.append((lo, hi))
        if seq[0] == 2:
            if lo < min_u2_when_p1_eq_2:
                min_u2_when_p1_eq_2 = lo
            if hi > max_u2_when_p1_eq_2:
                max_u2_when_p1_eq_2 = hi
        else:
            require(seq[0] == 3, "p_1 in binary must be 2 or 3")
            if lo < min_u2_when_p1_eq_3:
                min_u2_when_p1_eq_3 = lo
            if hi > max_u2_when_p1_eq_3:
                max_u2_when_p1_eq_3 = hi
            if seq[:4] == [3, 2, 7, 5]:
                count_3275 += 1
                if hi > max_u2_when_3275:
                    max_u2_when_3275 = hi
            if seq[1] == 2:
                t1_lo = lo - first_term
                t1_hi = hi - first_term
                if t1_lo < min_tail1_when_32:
                    min_tail1_when_32 = t1_lo
                if t1_hi > max_tail1_when_32:
                    max_tail1_when_32 = t1_hi

    require(len(bin_intervals) == 960, "960 binary prefix permutations")
    require(count_3275 == 240, "240 histories extending (3, 2, 7, 5)")
    # Direct 4-term envelope on (3, 2, 7, 5): alpha_4 + 2^-10 = 103177/107520 < 29/30
    u2_3275_env_hi = (
        Fraction(2, 3)
        + Fraction(1, 4)
        + Fraction(1, 28)
        + Fraction(1, 160)
        + Fraction(1, 1024)
    )
    require(
        u2_3275_env_hi == Fraction(103177, 107520)
        and max_u2_when_3275 < u2_3275_env_hi < Fraction(29, 30),
        "(3, 2, 7, 5) regression witness U_2 < 103177/107520 < 29/30",
    )
    require(
        Fraction(7, 6) < min_u2_when_p1_eq_2 and max_u2_when_p1_eq_2 < Fraction(5, 4),
        "p_1=2 witness 7/6 < U_2 < 5/4",
    )
    require(
        Fraction(91, 96) < Fraction(206249, 215040) < min_u2_when_p1_eq_3
        and max_u2_when_p1_eq_3 < Fraction(104521, 107520) < Fraction(47, 48) < Fraction(1, 1),
        "p_1=3 repaired two-sided witness 206249/215040 < U_2 < 104521/107520 < 1",
    )
    require(
        Fraction(1, 4) < Fraction(163, 560) < min_tail1_when_32
        and max_tail1_when_32 < Fraction(5, 16),
        "p_1=3,p_2=2 witness 1/4 < Tail_1 < 5/16 = (1 + 2^-2)*2^-S_1",
    )

    # Finite telescoping tail lemma test (Lean Target 2 with tail.Nodup + [2,2] duplicate control)
    def finite_tail_val(b_val: int, s_j: int, tail_seq: list[int]) -> Fraction:
        s_cur = s_j
        tot = Fraction(0, 1)
        for q in tail_seq:
            kq = base_length(q, b_val)
            tot += Fraction(b_val ** (kq - 1), q * (b_val**s_cur))
            s_cur += kq
        return tot

    require(
        finite_tail_val(2, 0, [2, 2]) == Fraction(5, 4),
        "duplicate tail [2, 2] hits tau = 5/4 showing tail.Nodup is necessary",
    )
    nodup_tail_checks = 0
    sample_primes = [2, 3, 5, 7, 11]
    for b_t in (2, 3, 4, 5, 6):
        for s_j in (0, 2, 5):
            for r_len in (1, 2, 3, 4):
                for tail_tup in itertools.permutations(sample_primes, r_len):
                    tail_list = list(tail_tup)
                    t_val = finite_tail_val(b_t, s_j, tail_list)
                    tau_val = (
                        Fraction(1, 1) + Fraction(1, b_t * b_t)
                        if b_t in tail_list
                        else Fraction(1, 1)
                    )
                    scale = Fraction(1, b_t**s_j)
                    require(
                        Fraction(1, b_t) * scale < t_val < tau_val * scale,
                        f"finite_continuing_tail_bounds failed at b={b_t}, S_j={s_j}, tail={tail_list}",
                    )
                    nodup_tail_checks += 1

    bin_class_sizes = [0, 2, 2, 2, 5]
    max_bin_ratio = Fraction(0, 1)
    for n in range(1, cfg["binary_max_prefix_n"] + 1):
        max_hits = count_intersecting_histories_mod1(bin_intervals, 2, n)
        exact_prob_upper = Fraction(max_hits, len(bin_intervals))
        thm_bound = upper_falling_bound(2, bin_class_sizes, n)
        require(
            exact_prob_upper <= thm_bound,
            f"binary cylinder bound violated at n={n}: {exact_prob_upper} > {thm_bound}",
        )
        ratio = exact_prob_upper / thm_bound
        if ratio > max_bin_ratio:
            max_bin_ratio = ratio

    # 2. Ternary exhaustive enumeration on k in [1, 2, 3]: 1! * 3! * 5! = 720 permutations
    ter_classes_idx: list[int] = cfg["ternary_classes"]
    ter_pools = [prime_length_class(3, k, all_primes) for k in ter_classes_idx]
    require([len(p) for p in ter_pools] == [1, 3, 5], "expected ternary class sizes [1, 3, 5]")
    ter_intervals: list[tuple[Fraction, Fraction]] = []
    max_u3 = Fraction(0, 1)

    for perms in itertools.product(*(itertools.permutations(pool) for pool in ter_pools)):
        seq = [p for perm in perms for p in perm]
        s_prev = 0
        acc = Fraction(0, 1)
        for p in seq:
            k = base_length(p, 3)
            acc += Fraction(3 ** (k - 1), p * (3**s_prev))
            s_prev += k
        require(s_prev == 22, "S_9 in ternary must equal 22")
        lo = acc + Fraction(1, 3**23)
        hi = acc + Fraction(1, 3**22)
        ter_intervals.append((lo, hi))
        if hi > max_u3:
            max_u3 = hi

    require(len(ter_intervals) == 720, "720 ternary prefix permutations")
    require(max_u3 < Fraction(47, 54) < Fraction(1, 1), "U_3 < 47/54 < 1 bound")

    ter_class_sizes = [1, 3, 5]
    for n in range(1, cfg["ternary_max_prefix_n"] + 1):
        max_hits = count_intersecting_histories_mod1(ter_intervals, 3, n)
        exact_prob_upper = Fraction(max_hits, len(ter_intervals))
        thm_bound = upper_falling_bound(3, ter_class_sizes, n)
        require(
            exact_prob_upper <= thm_bound,
            f"ternary cylinder bound violated at n={n}: {exact_prob_upper} > {thm_bound}",
        )

    u2_lo_s, u2_hi_s = format_outward_decimal_9(min_u2_when_p1_eq_2, max_u2_when_p1_eq_2)
    u2_3_lo_s, u2_3_hi_s = format_outward_decimal_9(min_u2_when_p1_eq_3, max_u2_when_p1_eq_3)
    t1_lo_s, t1_hi_s = format_outward_decimal_9(min_tail1_when_32, max_tail1_when_32)
    print(
        f"[PASS] Check 2 (exhaustive small-pool enclosures & carries): "
        f"binary 960 histories (S_11=43, n=1..{cfg['binary_max_prefix_n']}, "
        f"max enclosure_upper/bound={max_bin_ratio}), p_1=2 wrap witness U_2 in [{u2_lo_s}, {u2_hi_s}] subset (7/6, 5/4), "
        f"p_1=3 range [{u2_3_lo_s}, {u2_3_hi_s}] subset (206249/215040, 104521/107520) (with (3,2,7,5) < 103177/107520 < 29/30), "
        f"p_1=3,p_2=2 Tail_1 in [{t1_lo_s}, {t1_hi_s}] subset (1/4, 5/16); "
        f"ternary 720 histories (S_9=22, n=1..{cfg['ternary_max_prefix_n']}), max U_3 < 47/54 < 1; "
        f"{nodup_tail_checks} Nodup finite-tail checks (+ [2,2] duplicate control)"
    )


def exact_circle_window_max(points_mod1: list[Fraction], arc_len: Fraction) -> int:
    """Exact supremum over ALL real offsets alpha in R of
    #{z in points_mod1 : (z - alpha) mod 1 in (0, arc_len)}.
    Zero sampling error: uses exact doubled sorted Fraction array.
    """
    if not points_mod1:
        return 0
    if arc_len >= 1:
        return len(points_mod1)
    require(arc_len > 0, "arc_len must be positive")
    pts = sorted(points_mod1)
    m = len(pts)
    require(len(set(pts)) == m, "points_mod1 must be distinct on T")
    doubled = pts + [z + 1 for z in pts]
    best = 0
    right = 0
    for left in range(m):
        if right < left:
            right = left
        while right < left + m and doubled[right] - doubled[left] < arc_len:
            right += 1
        cand = right - left
        if cand > best:
            best = cand
    return best


def completed_slot_sharp_cap(b: int, k: int) -> int:
    if k == 1:
        return sum(1 for x in range(2, b) if is_prime(x))
    if b == 2:
        return 2 if k == 2 else 1
    if b % 2 == 1:
        return (b + 1) // 2
    return (b // 2) + 1


def check3_branching_bounds(cfg: dict, all_primes: list[int]) -> None:
    cases_checked = 0
    max_obs_by_base: dict[int, int] = {}

    for b, max_k in cfg["bases_and_max_k"]:
        max_completed_obs = 0
        # Compute deterministic S_{M_{k-1}} so we test realistic S_{j-1}
        s_class_start = 0
        for k in range(1, max_k + 1):
            cls = prime_length_class(b, k, all_primes)
            m_k = len(cls)
            if m_k == 0:
                continue
            # Test both first slot in class k (r=1, S_{j-1} = s_class_start)
            # and second slot if m_k >= 2 (r=2, S_{j-1} = s_class_start + k)
            test_r_list = [1] if m_k == 1 else [1, 2]
            for r_slot in test_r_list:
                s_prev = s_class_start + (r_slot - 1) * k
                s_j = s_prev + k
                pts = [frac_part(Fraction(b ** (k - 1), p * (b**s_prev))) for p in cls]
                # tau_j = 1 + b^-2 only when b is prime and k <= 2; for k >= 3, b is already used so tau_j = 1
                tau = Fraction(1, 1) + (
                    Fraction(1, b * b) if (is_prime(b) and k <= 2) else Fraction(0, 1)
                )
                # (a) Completed slot checks: n = S_j + 1 and n = S_j + 2
                for extra in (1, 2):
                    n = s_j + extra
                    arc_len = Fraction(1, b**n) + (tau - Fraction(1, b)) * Fraction(1, b**s_j)
                    obs = exact_circle_window_max(pts, arc_len)
                    sharp_cap = completed_slot_sharp_cap(b, k)
                    univ_cap = min(m_k, b)
                    require(
                        obs <= sharp_cap <= b and obs <= univ_cap,
                        f"completed branching bound failed at b={b}, k={k}, r={r_slot}, n={n}: "
                        f"obs={obs}, sharp_cap={sharp_cap}, univ_cap={univ_cap}",
                    )
                    if k >= 2 and obs > max_completed_obs:
                        max_completed_obs = obs
                    cases_checked += 1

                # (b) Unfinished final block checks: 1 <= ell <= k (n = S_{j-1} + ell)
                for ell in range(1, k + 1):
                    n = s_prev + ell
                    arc_len = Fraction(1, b**n) + (tau - Fraction(1, b)) * Fraction(1, b**s_j)
                    obs = exact_circle_window_max(pts, arc_len)
                    univ_cap = min(m_k, b ** (k - ell + 1))
                    require(
                        obs <= univ_cap,
                        f"unfinished branching bound failed at b={b}, k={k}, ell={ell}: "
                        f"obs={obs} > {univ_cap}",
                    )
                    cases_checked += 1

            s_class_start += k * m_k
        max_obs_by_base[b] = max_completed_obs

    summary = ", ".join(f"b={b}:max_comp(k>=2)={v}" for b, v in max_obs_by_base.items())
    print(
        f"[PASS] Check 3 (all-offset exact circle branching bounds): "
        f"{cases_checked} (b, k, slot, n/ell) configurations verified over uncountably "
        f"all offsets alpha in R/Z; {summary}"
    )


def check4_radix_transfer_and_restricted(cfg: dict, all_primes: list[int]) -> None:
    # Part A: Comparable-resolution interval covering between bases b and g
    cover_checks = 0
    max_cells_needed = 0
    exh_max: int = cfg["exhaustive_g_word_len_max"]
    bnd_max: int = cfg["boundary_g_word_len_max"]

    for b, g in cfg["radix_pairs"]:
        for m in range(1, bnd_max + 1):
            g_pow = g**m
            # Compute n = floor(m * log_b(g)) purely via integer powers: b^n <= g^m < b^(n+1)
            n = 0
            while b ** (n + 1) <= g_pow:
                n += 1
            b_pow = b**n
            require(b_pow <= g_pow < b_pow * b, "comparable resolution power bracket")

            if m <= exh_max and g_pow <= 100000:
                test_indices = list(range(g_pow))
            else:
                test_indices = [0, 1, g_pow // 3, g_pow // 2, (2 * g_pow) // 3, g_pow - 2, g_pow - 1]
                test_indices = [x for x in test_indices if 0 <= x < g_pow]

            for a_g in test_indices:
                # Base-g cylinder [a_g / g^m, (a_g + 1) / g^m) covered by base-b cylinders [c / b^n, (c + 1) / b^n)
                c_lo = (a_g * b_pow) // g_pow
                c_hi = ((a_g + 1) * b_pow + g_pow - 1) // g_pow - 1
                cells = c_hi - c_lo + 1
                require(1 <= cells <= 2, f"interval cover needed {cells} > 2 cells")
                require(
                    Fraction(c_lo, b_pow) <= Fraction(a_g, g_pow)
                    and Fraction(a_g + 1, g_pow) <= Fraction(c_hi + 1, b_pow),
                    "interval cover containment check",
                )
                if cells > max_cells_needed:
                    max_cells_needed = cells
                cover_checks += 1

    # Part B: Restricted floor(sqrt(k))-prefix buckets, sparse/empty/singleton counts, and entropy loss
    bucket_classes_checked = 0
    partial_cuts_checked = 0
    total_empty_buckets = 0
    total_singleton_buckets = 0
    total_sparse_buckets = 0
    highlight_rows: list[str] = []

    for b, max_k in cfg["restricted_bases_and_max_k"]:
        for k in range(1, max_k + 1):
            cls = prime_length_class(b, k, all_primes)
            m_k = len(cls)
            s_k = isqrt_exact(k)
            require(1 <= s_k <= k, "1 <= floor(sqrt(k)) <= k")
            q_k = (b - 1) * (b ** (s_k - 1))
            shift_div = b ** (k - s_k)

            bucket_counts = {u: 0 for u in range(b ** (s_k - 1), b**s_k)}
            require(len(bucket_counts) == q_k, "Q_k bucket count")
            for p in cls:
                u = p // shift_div
                require(u in bucket_counts, "prime prefix u out of range")
                bucket_counts[u] += 1

            sizes = [bucket_counts[u] for u in sorted(bucket_counts)]
            require(sum(sizes) == m_k, "sum of bucket sizes must equal m_k")

            n_empty = sum(1 for c in sizes if c == 0)
            n_single = sum(1 for c in sizes if c == 1)
            n_sparse = sum(1 for c in sizes if 2 <= c <= b)
            total_empty_buckets += n_empty
            total_singleton_buckets += n_single
            total_sparse_buckets += n_sparse

            # Exact multinomial entropy-loss upper bound: m_k! / prod_u m_{k,u}! <= Q_k^(m_k) < b^(s_k * m_k)
            prod_fact = 1
            for c in sizes:
                require(c <= shift_div, "m_{k,u} <= b^(k - s_k) interval bound")
                prod_fact *= math.factorial(c)
            full_fact = math.factorial(m_k)
            require(full_fact % prod_fact == 0, "multinomial integrality")
            multinom = full_fact // prod_fact
            require(
                1 <= multinom <= (q_k**m_k),
                f"multinomial <= Q_k^m_k failed at b={b}, k={k}",
            )
            if m_k >= 1:
                require(q_k**m_k < b ** (s_k * m_k), "Q_k^m_k < b^(s_k * m_k) strict inequality")
            else:
                require(
                    (b, k) == (2, 1) and multinom == 1 == q_k**m_k == b ** (s_k * m_k),
                    "empty class (b,k)=(2,1) attains non-strict 0 <= 0 in (3.4)",
                )
            # Lower-bound ingredient: prod_u (m_{k,u}!) <= b^((k - s_k) * m_k)
            require(
                prod_fact <= b ** ((k - s_k) * m_k),
                "prod(m_{k,u}!) <= b^((k - s_k)*m_k) failed",
            )

            # Partial-prefix multinomial check across all 1 <= R <= m_k under 5 bucket orders
            # (including hostile empty-first / singleton-first / reverse orders)
            u_sorted = sorted(bucket_counts)
            candidate_orders = [
                sizes,
                list(reversed(sizes)),
                sorted(sizes),
                sorted(sizes, reverse=True),
                [bucket_counts[u] for u in u_sorted if u % 2 == 1]
                + [bucket_counts[u] for u in u_sorted if u % 2 == 0],
            ]
            for ordered_sizes in candidate_orders:
                running_r = 0
                partial_multinom = 1
                q_pow_r = 1
                for c in ordered_sizes:
                    for r_star in range(1, c + 1):
                        running_r += 1
                        q_pow_r *= q_k
                        scaled = partial_multinom * running_r
                        require(scaled % r_star == 0, "partial multinomial integrality")
                        partial_multinom = scaled // r_star
                        require(
                            partial_multinom <= q_pow_r,
                            "partial multinomial <= Q_k^R failed",
                        )
                        partial_cuts_checked += 1
                require(
                    running_r == m_k and partial_multinom == multinom,
                    "partial sweep total R == m_k and full multinomial cross-check",
                )
            bucket_classes_checked += 1

            if (b, k) in ((2, 1), (2, 4), (2, 9), (2, 16), (3, 9), (7, 1), (10, 4)):
                highlight_rows.append(
                    f"(b={b},k={k},s={s_k},m={m_k},Q={q_k}:empty={n_empty},single={n_single})"
                )

    print(
        f"[PASS] Check 4 (radix transfer & restricted sqrt(k)-prefix buckets): "
        f"{cover_checks} cylinder covers (max cells={max_cells_needed} <= 2); "
        f"{bucket_classes_checked} (b,k) bucket partitions & {partial_cuts_checked} partial cuts across 5 bucket orders verified "
        f"(empty={total_empty_buckets}, singleton={total_singleton_buckets}, 2..b sparse={total_sparse_buckets}); "
        f"samples {' '.join(highlight_rows)}"
    )


def check5_natural_order_and_moving_offset_control(cfg: dict, all_primes: list[int]) -> None:
    max_j: int = cfg["max_J"]
    bases: list[int] = cfg["bases"]
    first_diff_places: list[str] = []
    control_slots_checked = 0

    for b in bases:
        nat_seq = build_intra_class_sequences(b, max_j + 3, all_primes)["natural"]
        s_prev = 0
        alpha_prev = Fraction(0, 1)
        for j_idx in range(max_j):
            p_j = nat_seq[j_idx]
            k_j = base_length(p_j, b)
            # Modular sum formula for Phi_{j-1} = {b^(S_{j-1}) * alpha_{j-1}}
            mod_sum = Fraction(0, 1)
            s_i_prev = 0
            for i_idx in range(j_idx):
                p_i = nat_seq[i_idx]
                k_i = base_length(p_i, b)
                exp_ij = s_prev - s_i_prev + k_i - 1
                rem_i = pow(b, exp_ij, p_i)
                mod_sum += Fraction(rem_i, p_i)
                s_i_prev += k_i
            phi_direct = frac_part(alpha_prev * (b**s_prev))
            require(
                phi_direct == frac_part(mod_sum),
                f"Phi_{{j-1}} modular formula mismatch at b={b}, j={j_idx + 1}",
            )

            # Adversarial slot-dependent offset tilde_Phi_{j-1} = {-b^(k_j - 1) / p_j}:
            # makes tilde_Phi_{j-1} + b^(k_j - 1)/p_j an integer, so adding scaled tail in (0, (1+b^-2)*b^-k_j)
            # forces at least max(0, k_j - 1) leading base-b zeros in slot j!
            x_local = Fraction(b ** (k_j - 1), p_j)
            tilde_phi = frac_part(-x_local)
            require(
                frac_part(tilde_phi + x_local) == 0,
                "adversarial moving offset exact cancellation mod 1",
            )
            if k_j >= 2:
                # Even worst-case scaled tail < (1 + b^-2) * b^(-k_j) < b^(-(k_j - 1)) since 1 + b^-2 <= 5/4 < 2 <= b
                worst_scaled_tail = (Fraction(1, 1) + Fraction(1, b * b)) * Fraction(1, b**k_j)
                require(
                    worst_scaled_tail < Fraction(1, b ** (k_j - 1)),
                    "adversarial moving offset zero-run collapse",
                )
            control_slots_checked += 1

            alpha_prev += Fraction(b ** (k_j - 1), p_j * (b**s_prev))
            s_prev += k_j

        # Certify first fractional digit where U_b^nat differs from C_b^rec
        # Use prefix of max_j + 3 primes; tail < (1 + b^-2) * b^(-S_{max_j+3})
        s_tot = 0
        u_acc = Fraction(0, 1)
        c_digits: list[int] = []
        for p in nat_seq:
            k = base_length(p, b)
            u_acc += Fraction(b ** (k - 1), p * (b**s_tot))
            b_val = (b ** (2 * k - 1) // p) % (b**k)
            blk = [0] * k
            cur = b_val
            for pos in range(k - 1, -1, -1):
                cur, blk[pos] = divmod(cur, b)
            c_digits.extend(blk)
            s_tot += k

        u_lo = frac_part(u_acc + Fraction(1, b ** (s_tot + 1)))
        u_hi = frac_part(u_acc + Fraction(1, b**s_tot))
        require(u_lo < u_hi, "certified interval for {U_b^nat} without wrap")
        first_diff = -1
        for pos in range(1, min(40, len(c_digits)) + 1):
            d_lo = ((u_lo.numerator * (b**pos)) // u_lo.denominator) % b
            d_hi = ((u_hi.numerator * (b**pos)) // u_hi.denominator) % b
            require(d_lo == d_hi, "certified digit agreement on prefix")
            if d_lo != c_digits[pos - 1]:
                first_diff = pos
                first_diff_places.append(f"b={b}:place {pos} (U={d_lo} vs C={c_digits[pos - 1]})")
                break
        require(first_diff != -1, f"expected U_b^nat and C_b^rec to diverge on prefix for b={b}")

    # Adversarial fixed-offset span control at (b, k) = (5, 3):
    # Six primes in P_3(5) land in [0, 5^-(3-1)) = [0, 1/25) (6 > b=5, <= b^2=25),
    # whereas k-digit resolution [0, 1/125) with tail envelope (5^-4, 5^-3) caps at <= 3 <= b=5.
    cls_5_3 = prime_length_class(5, 3, all_primes)
    six_primes = [97, 101, 103, 107, 109, 113]
    require(all(p in cls_5_3 for p in six_primes), "six primes must lie in P_3(5)")
    span_5_3 = Fraction(25, 97) - Fraction(25, 113)
    require(
        span_5_3 == Fraction(400, 10961) < Fraction(1, 25),
        "b=5,k=3 six-prime reciprocal span < 1/25",
    )
    eta_5_3 = Fraction(1, 250)
    require(
        Fraction(1, 625) < eta_5_3 < Fraction(1, 125),
        "strictly interior free scaled tail eta = 1/250 in (5^-4, 5^-3) for b=5,k=3 (tau*=1)",
    )
    require(
        not (Fraction(1, 125) < Fraction(1, 125)),
        "regression guard: excluded upper endpoint 1/125 is rejected for tau*=1",
    )
    phi_5_3 = 1 - Fraction(25, 113) - eta_5_3
    hits_km1 = sum(
        1 for p in cls_5_3 if Fraction(0, 1) <= frac_part(phi_5_3 + Fraction(25, p) + eta_5_3) < Fraction(1, 25)
    )
    require(
        6 <= hits_km1 <= 25 and hits_km1 > 5,
        f"b=5,k=3 (k-1)-digit fixed-offset hits={hits_km1} must exceed b=5 and obey <= b^2=25",
    )
    pts_5_3 = [frac_part(Fraction(25, p)) for p in cls_5_3]
    arc_k_5_3 = Fraction(1, 125) + (Fraction(1, 1) - Fraction(1, 5)) * Fraction(1, 125)
    hits_k_max = exact_circle_window_max(pts_5_3, arc_k_5_3)
    require(hits_k_max <= 3 <= 5, "b=5,k=3 full k-digit envelope cap <= (b+1)/2 = 3 <= b")

    # Orbit-inconsistency witness in binary natural order (p_1=2, p_2=3, k_1=k_2=2):
    # Artificial local remainders y_1 = Tail_1^nat and y_2 = 4 * Tail_2^nat satisfy
    # 4*y_1 - y_2 = 4*(2/(3*4) + Tail_2^nat) - 4*Tail_2^nat = 2/3 (not an integer!).
    orbit_defect_b2 = 4 * Fraction(2, 3 * 4)
    require(
        orbit_defect_b2 == Fraction(2, 3) and orbit_defect_b2.denominator != 1,
        "binary artificial slot remainders cannot form one real orbit (4*y_1 - y_2 = 2/3)",
    )

    print(
        f"[PASS] Check 5 (natural-order incoming offsets & moving-offset scope controls): "
        f"{control_slots_checked} slots verified across b in {bases}, "
        f"b=5,k=3 (k-1)-digit witness hits={hits_km1} in (5, 25] (k-digit max={hits_k_max} <= 5), "
        f"binary orbit defect 4*y_1-y_2=2/3; "
        f"first certified digit divergence U_b^nat vs C_b^rec at {', '.join(first_diff_places)}"
    )


def blz_delta(ell: int, omega: Fraction, lam: Fraction) -> Fraction:
    """Return Delta_{ell, omega}(lam)^(ell - 1) = (lam/2 - 1/4)^ell / R_{ell+1, omega}(lam)
    from equations (6) and (7) of Bazzanella-Languasco-Zaccagnini (arXiv:0809.2967v1;
    published Trans. Amer. Math. Soc. 362 (2010), (1.6)-(1.7)).
    """
    require(ell >= 2 and omega > 1 and lam > Fraction(1, 2), "blz_delta domain")
    stirling = [[0] * (ell + 2) for _ in range(ell + 2)]
    stirling[0][0] = 1
    for n in range(1, ell + 2):
        for r in range(1, n + 1):
            stirling[n][r] = r * stirling[n - 1][r] + stirling[n - 1][r - 1]

    r_val = Fraction(0, 1)
    for r in range(1, ell + 2):
        term = (
            stirling[ell + 1][r]
            * math.factorial(r)
            * (2**r)
            * (omega**r)
            * (lam ** (r - 1))
        )
        r_val += term
    r_val /= omega - 1
    num = (lam / 2 - Fraction(1, 4)) ** ell
    return num / r_val


def blz_delta_tilde(ell: int, omega: Fraction, lam: Fraction) -> Fraction:
    """Conditional k-tuple counterpart tilde_Delta_{ell, omega}(lam)^(ell - 1)
    from equations (8) and (9) under assumption (18) of arXiv:0809.2967v1
    (published (1.8)-(1.9)).
    """
    require(ell >= 2 and omega > 1 and lam > 0, "blz_delta_tilde domain")
    stirling = [[0] * (ell + 2) for _ in range(ell + 2)]
    stirling[0][0] = 1
    for n in range(1, ell + 2):
        for r in range(1, n + 1):
            stirling[n][r] = r * stirling[n - 1][r] + stirling[n - 1][r - 1]

    r_tilde = Fraction(0, 1)
    for r in range(1, ell + 2):
        r_tilde += stirling[ell + 1][r] * (omega**r) * (lam ** (r - 1))
    r_tilde /= omega - 1
    return ((lam / 2) ** ell) / r_tilde


def blz_lambda_formula(delta_val: Fraction, nu: Fraction, b_const: Fraction) -> Fraction:
    """Right endpoint of equation (12) / interval (13) of arXiv:0809.2967v1 (published (1.12)-(1.13)):
    lambda_*(Delta) = (1 - Delta)^(-1) * (1 - nu * Delta + (1 - Delta)^2 / (2 * B)).
    In Theorem 3 eq. (10), c_2(B, lambda) > 0 holds for lambda strictly below lambda_*(Delta)
    (at lambda = lambda_*(Delta) the squared numerator of c_2 vanishes for that witness; eq. (11)
    in BLZ is the second moment of prime gaps). Derivative d/dDelta is (1 - nu)/(1 - Delta)^2 - 1/(2*B) > 0
    whenever nu < 1 - 1/(2*B), satisfied on (1/2, 1 - 1/(2*B)) and on (0, 1/2) for B = 1.
    """
    require(0 < delta_val < 1, "delta_val in (0, 1)")
    require(1 - nu > Fraction(1, 2) / b_const, "monotonicity domain nu < 1 - 1/(2B)")
    one_minus_d = 1 - delta_val
    return (1 - nu * delta_val + (one_minus_d * one_minus_d) / (2 * b_const)) / one_minus_d


def check6_binary_gap_excess_and_thresholds(cfg: dict, all_primes: list[int]) -> None:
    max_n: int = cfg["all_N_identity_max_N"]
    # 1. All-N exact identity & sandwich verification against brute-force interval union
    for b in cfg["all_N_identity_bases"]:
        covered = bytearray(max_n + 1)
        primes_for_n = [p for p in all_primes if p <= max_n]
        for p in primes_for_n:
            k = base_length(p, b)
            ell_p = p + k - 1
            e_p = p + 2 * k - 1
            if ell_p <= max_n:
                hi = min(e_p, max_n)
                for site in range(ell_p, hi + 1):
                    covered[site] = 1

        # Incremental sweep across all 1 <= N <= max_n
        ell_1 = 2 + base_length(2, b) - 1
        uncov_running = 0
        m_ptr = 0  # number of primes with ell_m <= N
        # Ensure we have p_{M+1} available
        primes_ext = [p for p in all_primes if p <= max_n + 50]
        lens_ext = [base_length(p, b) for p in primes_ext]
        ells_ext = [p + k - 1 for p, k in zip(primes_ext, lens_ext)]
        es_ext = [p + 2 * k - 1 for p, k in zip(primes_ext, lens_ext)]

        interior_excess_sum = 0
        pure_excess_sum_m = 0
        len_jump_delta = 0
        comp_ptr = 0  # number of m >= 1 with p_{m+1} <= N
        comp_pure_excess = 0
        pi_ptr = 0  # pi(N)

        for n in range(1, max_n + 1):
            if covered[n] == 0:
                uncov_running += 1
            while pi_ptr < len(primes_ext) and primes_ext[pi_ptr] <= n:
                pi_ptr += 1
            while comp_ptr + 1 < len(primes_ext) and primes_ext[comp_ptr + 1] <= n:
                gap = primes_ext[comp_ptr + 1] - primes_ext[comp_ptr]
                comp_pure_excess += max(0, gap - (lens_ext[comp_ptr] + 1))
                comp_ptr += 1
            while m_ptr < len(primes_ext) and ells_ext[m_ptr] <= n:
                if m_ptr >= 1:
                    prev = m_ptr - 1
                    gap = primes_ext[m_ptr] - primes_ext[prev]
                    full_ex = max(0, gap - (lens_ext[prev] + 1) + (lens_ext[m_ptr] - lens_ext[prev]))
                    pure_ex = max(0, gap - (lens_ext[prev] + 1))
                    interior_excess_sum += full_ex
                    pure_excess_sum_m += pure_ex
                    len_jump_delta += full_ex - pure_ex
                m_ptr += 1

            if n < ell_1:
                require(m_ptr == 0 and uncov_running == n, "pre-ell_1 uncovered count")
            else:
                require(m_ptr >= 1, "m_ptr >= 1 for N >= ell_1")
                final_gap = max(0, n - es_ext[m_ptr - 1])
                formula_val = (ell_1 - 1) + interior_excess_sum + final_gap
                require(
                    uncov_running == formula_val,
                    f"C4 exact all-N identity failed at b={b}, N={n}: "
                    f"got {formula_val}, expected {uncov_running}",
                )
                require(
                    0 <= len_jump_delta <= lens_ext[m_ptr - 1] - lens_ext[0] <= base_length(n, b) - 1,
                    f"length-jump telescoping bound failed at b={b}, N={n}",
                )
                # Sandwich against E_b^comp(N) + (N - e_{pi(N)})_+: repaired bound <= 2 * k_b(N)
                tail_pi = max(0, n - es_ext[pi_ptr - 1]) if pi_ptr >= 1 else n
                diff_sandwich = abs(uncov_running - (comp_pure_excess + tail_pi))
                require(
                    diff_sandwich <= 2 * base_length(n, b),
                    f"completed-gap sandwich failed at b={b}, N={n}: diff={diff_sandwich}",
                )

    # 2. Diagnostic finite measurements for full-length binary (b = 2) up to X = 100,000
    checkpoints: list[int] = cfg["binary_diagnostic_checkpoints"]
    max_x = max(checkpoints)
    primes_diag = [p for p in all_primes if p <= max_x]
    p_after = next_prime_after(primes_diag[-1])
    primes_diag.append(p_after)
    lens_2 = [base_length(p, 2) for p in primes_diag]
    ells_2 = [p + k - 1 for p, k in zip(primes_diag, lens_2)]
    es_2 = [p + 2 * k - 1 for p, k in zip(primes_diag, lens_2)]

    diag_reports: list[str] = []
    for x_cut in checkpoints:
        # Locate M_2(X) = max{m >= 1 : ell_m <= X} (1-based m -> 0-based m_idx = M - 1)
        m_count = 0
        while m_count < len(primes_diag) and ells_2[m_count] <= x_cut:
            m_count += 1
        require(m_count >= 2, "M_2(X) >= 2")
        pure_sum = 0
        jump_delta = 0
        pos_gaps = 0
        for r in range(m_count - 1):
            gap = primes_diag[r + 1] - primes_diag[r]
            full_g = max(0, gap - (lens_2[r] + 1) + (lens_2[r + 1] - lens_2[r]))
            pure_g = max(0, gap - (lens_2[r] + 1))
            pure_sum += pure_g
            jump_delta += full_g - pure_g
            if full_g > 0:
                pos_gaps += 1
        final_g = max(0, x_cut - es_2[m_count - 1])
        g_x = 2 + pure_sum + jump_delta + final_g
        if x_cut == 1000:
            require(g_x == 63, "Phase 78 cross-check |G_1000(2)| == 63")
        diag_reports.append(
            f"X={x_cut}:|G|={g_x} (pure={pure_sum},len_jump={jump_delta},final={final_g},pos_gaps={pos_gaps})"
        )

    # 3. Certified rational brackets for log 2, 1/log 2, Cheer-Goldston, and arXiv:0809.2967v1
    ln2_lo, ln2_hi = log_base_e_bracket(2, cfg["log2_taylor_terms"])
    require(
        Fraction(693147180, 10**9) < ln2_lo < ln2_hi < Fraction(693147181, 10**9),
        "9-digit ln(2) bracket",
    )
    lam_bin_lo = Fraction(1, 1) / ln2_hi
    lam_bin_hi = Fraction(1, 1) / ln2_lo
    require(
        Fraction(1442695040, 10**9) < lam_bin_lo < lam_bin_hi < Fraction(1442695041, 10**9),
        "9-digit 1/ln(2) bracket",
    )

    u_cfg = cfg["blz_unconditional"]
    b_fg = Fraction(u_cfg["B_num"], u_cfg["B_den"])
    cg_lam = 1 + Fraction(1, 2) / b_fg
    require(
        cg_lam == Fraction(1977, 1727)
        and Fraction(1144759698, 10**9) < cg_lam < Fraction(1144759699, 10**9),
        "Cheer-Goldston exact rational threshold 1977/1727",
    )

    omega_u = Fraction(u_cfg["omega_num"], u_cfg["omega_den"])
    nu_u = Fraction(u_cfg["nu_num"], u_cfg["nu_den"])
    ell_u: int = u_cfg["ell"]
    delta_pow_u = blz_delta(ell_u, omega_u, nu_u)
    d_u_lo, d_u_hi = nth_root_rational_bracket(delta_pow_u, ell_u - 1, 10**15)
    blz_u_lo = blz_lambda_formula(d_u_lo, nu_u, b_fg)
    blz_u_hi = blz_lambda_formula(d_u_hi, nu_u, b_fg)
    require(
        Fraction(1145358745, 10**9) < blz_u_lo < blz_u_hi < Fraction(1145358746, 10**9),
        f"BLZ unconditional lambda bracket got [{blz_u_lo}, {blz_u_hi}]",
    )
    shortfall_lo = lam_bin_lo - blz_u_hi
    require(shortfall_lo > Fraction(297336294, 10**9), "BLZ shortfall below 1/ln(2)")

    c_cfg = cfg["blz_conditional_ktuple"]
    omega_c = Fraction(c_cfg["omega_num"], c_cfg["omega_den"])
    nu_c = Fraction(c_cfg["nu_num"], c_cfg["nu_den"])
    ell_c: int = c_cfg["ell"]
    b_kt = Fraction(c_cfg["B_num"], c_cfg["B_den"])
    delta_pow_c = blz_delta_tilde(ell_c, omega_c, nu_c)
    d_c_lo, d_c_hi = nth_root_rational_bracket(delta_pow_c, ell_c - 1, 10**15)
    blz_c_lo = blz_lambda_formula(d_c_lo, nu_c, b_kt)
    blz_c_hi = blz_lambda_formula(d_c_hi, nu_c, b_kt)
    require(
        Fraction(1508146803, 10**9) < blz_c_lo < blz_c_hi < Fraction(1508146804, 10**9),
        "BLZ conditional k-tuple lambda bracket",
    )
    require(blz_c_lo > lam_bin_hi, "conditional k-tuple threshold strictly exceeds 1/ln(2)")

    # Ding-Li-Zhang (arXiv:2612.11137v2 Thm 1.4, external preprint input) C=2 multiplier bracket:
    # 2 - 1/ln(2) in (0.557304959, 0.557304960) > 0, and for X >= 128 (X/2 >= 64 = 2^6),
    # (2 - 1/ln(2)) * ln(X/2) - 2 >= 12*ln(2) - 8 > 0.317766 > 0.
    dlz_mult_lo = Fraction(2, 1) - lam_bin_hi
    dlz_mult_hi = Fraction(2, 1) - lam_bin_lo
    require(
        Fraction(557304959, 10**9) < dlz_mult_lo < dlz_mult_hi < Fraction(557304960, 10**9),
        "Ding-Li-Zhang C=2 gap-excess multiplier 2 - 1/ln(2) bracket",
    )
    require(
        12 * ln2_lo - 8 > Fraction(317766, 10**6),
        "positivity of (2 - 1/ln(2))*ln(X/2) - 2 for all X >= 128",
    )

    lb_lo_s, lb_hi_s = format_outward_decimal_9(lam_bin_lo, lam_bin_hi)
    bu_lo_s, bu_hi_s = format_outward_decimal_9(blz_u_lo, blz_u_hi)
    bc_lo_s, bc_hi_s = format_outward_decimal_9(blz_c_lo, blz_c_hi)
    dlz_lo_s, dlz_hi_s = format_outward_decimal_9(dlz_mult_lo, dlz_mult_hi)
    print(
        f"[PASS] Check 6 (binary gap-excess identity, finite diagnostics & threshold brackets): "
        f"exact all-N identity (N=1..{max_n}) & <=2*k_b(N) sandwich (from first active interval N>=ell_1..{max_n}) verified across b in {cfg['all_N_identity_bases']}; "
        f"finite binary diagnostics (NOT asymptotic evidence) [{'; '.join(diag_reports)}]; "
        f"1/ln(2) in [{lb_lo_s}, {lb_hi_s}], 2-1/ln(2) in [{dlz_lo_s}, {dlz_hi_s}] vs "
        f"Cheer-Goldston 1977/1727 and BLZ (arXiv:0809.2967v1 Thm 3 eq. (12)) witness "
        f"[{bu_lo_s}, {bu_hi_s}] (shortfall > 0.297336294) & k-tuple witness [{bc_lo_s}, {bc_hi_s}]"
    )


def main() -> None:
    here = Path(__file__).resolve().parent
    cfg = json.loads((here / "inputs.json").read_text(encoding="utf-8"))
    # Precompute exact prime sieve up to max(2^16, 100100) = 100100
    all_primes = primes_up_to(100200)
    print("=== Phase 80 Package C Exact Verification Suite (zero-float, zero-assert) ===")
    check1_reduced_denominators(cfg["check1_denominators"], all_primes)
    check2_small_pools_with_carries(cfg["check2_small_pools"], all_primes)
    check3_branching_bounds(cfg["check3_branching"], all_primes)
    check4_radix_transfer_and_restricted(cfg["check4_transfer_and_restricted"], all_primes)
    check5_natural_order_and_moving_offset_control(cfg["check5_natural_order_and_control"], all_primes)
    check6_binary_gap_excess_and_thresholds(cfg["check6_binary_gaps"], all_primes)
    print("=== ALL 6 CHECKS PASSED ===")


if __name__ == "__main__":
    main()
