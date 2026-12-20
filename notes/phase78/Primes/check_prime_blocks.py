#!/usr/bin/env python3
"""Exact integer and rational verification suite for Phase 78, Package D
(Reciprocal-prime blocks: consecutive concatenation vs. logarithm placement).

All consequential checks use exact Python integers and fractions.Fraction
(no floating-point trust). Explicit `require(...)` checks are used instead
of `assert` so verification executes identically under `python3 -I -B -S`
and `python3 -I -B -S -O`.
"""

import sys
from fractions import Fraction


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


def base_length(n: int, b: int) -> int:
    """Return k = 1 + floor(log_b(n)) using exact integer powers."""
    require(n >= 1 and b >= 2, "base_length domain")
    k = 1
    power = b
    while power <= n:
        k += 1
        power *= b
    require(b ** (k - 1) <= n < b**k, "base_length bracket")
    return k


def block_value_mod(n: int, b: int) -> tuple[int, int]:
    """Primary definition: B_b(n) = floor(b^(2k-1) / n) mod b^k, and k."""
    k = base_length(n, b)
    val = (b ** (2 * k - 1) // n) % (b**k)
    return val, k


def block_value_frac_part(n: int, b: int) -> int:
    """Second definition: floor(b^k * {b^(k-1) / n}) via exact Fraction."""
    k = base_length(n, b)
    q = Fraction(b ** (k - 1), n)
    frac_part = q - (q.numerator // q.denominator)
    scaled = frac_part * (b**k)
    return scaled.numerator // scaled.denominator


def block_digits_long_division(n: int, b: int) -> list[int]:
    """Third definition: exact fractional digits k through 2k-1 of 1/n in base b.

    Note: for n = 1 (k = 1), 1/1 = 1.000..., whose fractional part {1/1} = 0
    has digit 0 at fractional place 1. For all n >= 2, 0 < 1/n < 1 so {1/n} = 1/n.
    """
    k = base_length(n, b)
    rem = 1 % n
    digits: list[int] = []
    for pos in range(1, 2 * k):
        rem *= b
        d, rem = divmod(rem, n)
        if pos >= k:
            digits.append(d)
    require(len(digits) == k, "long division block length")
    return digits


def pad_base_b(val: int, k: int, b: int) -> list[int]:
    """Padded k-place base-b digit tuple (most significant first)."""
    require(0 <= val < b**k, f"val={val} out of [0, {b}^{k})")
    out = [0] * k
    cur = val
    for idx in range(k - 1, -1, -1):
        cur, out[idx] = divmod(cur, b)
    require(cur == 0, "pad_base_b quotient")
    return out


def digits_to_str(digits: list[int]) -> str:
    alphabet = "0123456789abcdef"
    return "".join(alphabet[d] for d in digits)


def digits_to_int(digits: list[int], b: int) -> int:
    acc = 0
    for d in digits:
        acc = acc * b + d
    return acc


def certified_prefix_digits_Tb(
    b: int, n_places: int, primes: list[int], omit_primes: set[int] | None = None
) -> tuple[list[int], Fraction]:
    """Compute certified exact canonical base-b digits 1..n_places of T_b.

    Uses exact integer scaling at precision E = max_{p in primes} e(p), and
    certifies that the entire omitted infinite tail (for p > max(primes)) is
    strictly smaller than the headroom to the next carry across place n_places.
    """
    if omit_primes is None:
        omit_primes = set()
    require(len(primes) >= 2, "need primes for T_b prefix")
    p_last = primes[-1]
    # Find next prime after p_last to bound infinite tail rigorously.
    p_next = p_last + 1
    while not is_prime(p_next):
        p_next += 1
    a_next = p_next + base_length(p_next, b)
    require(
        a_next >= n_places + 6,
        f"increase prime cutoff: a(p_next)={a_next} too close to N={n_places}",
    )

    e_max = max(p + 2 * base_length(p, b) - 1 for p in primes)
    e_max = max(e_max, a_next + 2)
    scale = b**e_max

    scaled_num = 0
    for p in primes:
        if p in omit_primes:
            continue
        val, k = block_value_mod(p, b)
        e_p = p + 2 * k - 1
        scaled_num += val * (b ** (e_max - e_p))

    require(0 <= scaled_num < scale, "T_b partial sum must lie in [0, 1)")

    # Infinite tail sum_{p >= p_next} B_b(p) b^{-e(p)} < sum_{a >= a_next} b^{-(a-1)}
    # = b^{-(a_next - 2)} / (b - 1).
    # In units of b^{-e_max}, tail_scaled < b^{e_max - a_next + 2} // (b - 1) + 1.
    tail_bound_num = (b ** (e_max - a_next + 2) + (b - 2)) // (b - 1)

    # Check that adding tail_bound_num cannot change floor(b^n_places * T_b).
    unit_n = b ** (e_max - n_places)
    q_lo = scaled_num // unit_n
    q_hi = (scaled_num + tail_bound_num) // unit_n
    require(
        q_lo == q_hi,
        f"tail carry ambiguity at b={b}, N={n_places}: q_lo={q_lo} != q_hi={q_hi}",
    )

    digits = pad_base_b(q_lo, n_places, b)
    return digits, Fraction(scaled_num, scale)


def log_certified_interval(m: int, terms: int = 40) -> tuple[Fraction, Fraction]:
    """Return certified rational bracket [lo, hi] for natural log(m), m >= 2,
    using log(m) = sum_{r=1}^R log((j+1)/j) and the alternating-free series
    log((1+u)/(1-u)) = 2 * sum_{t>=0} u^(2t+1)/(2t+1) with u = 1/(2j+1) <= 1/3.
    """
    require(m >= 2, "log_certified_interval requires m >= 2")
    lo_total = Fraction(0)
    hi_total = Fraction(0)
    for j in range(1, m):
        u = Fraction(1, 2 * j + 1)
        u2 = u * u
        partial = Fraction(0)
        pow_u = u
        for t in range(terms):
            partial += pow_u / (2 * t + 1)
            pow_u *= u2
        # Remainder: 2 * sum_{s >= terms} u^(2s+1)/(2s+1)
        # <= 2 * u^(2*terms+1) / ((2*terms+1) * (1 - u^2))
        rem = 2 * pow_u / ((2 * terms + 1) * (1 - u2))
        lo_total += 2 * partial
        hi_total += 2 * partial + rem
    require(lo_total < hi_total, "strict interval for log")
    return lo_total, hi_total


def check_1_conventions_and_examples() -> None:
    print("=== CHECK 1: Block conventions, base powers, padding, terminating reciprocals ===")
    # 1a. Equivalence of all three definitions across bases and n = 1..500
    bases = [2, 3, 4, 5, 6, 10, 12]
    for b in bases:
        for n in range(1, 501):
            v_mod, k = block_value_mod(n, b)
            v_fp = block_value_frac_part(n, b)
            d_ld = block_digits_long_division(n, b)
            d_pad = pad_base_b(v_mod, k, b)
            require(v_mod == v_fp, f"mod vs frac_part mismatch at b={b}, n={n}")
            require(d_pad == d_ld, f"pad vs long_div mismatch at b={b}, n={n}")

            is_base_power = n == b ** (k - 1)
            has_leading_zero = d_pad[0] == 0
            require(
                is_base_power == has_leading_zero,
                f"leading-zero dichotomy failed at b={b}, n={n}",
            )
            if is_base_power:
                require(v_mod == 0 and d_pad == [0] * k, "base power must map to 0^k")
            else:
                require(b ** (k - 1) <= v_mod <= b**k - 1, "interior range failed")
            if k >= 2:
                require(v_mod <= b**k - 2, f"all-(b-1) block impossible for k>=2: b={b}, n={n}")

    print("Verified 3-way equivalence and leading-zero dichotomy for b in {2,3,4,5,6,10,12}, 1 <= n <= 500.")

    # 1b. Prime bases p = b
    for b in [2, 3, 5, 7, 11, 13]:
        val, k = block_value_mod(b, b)
        d_str = digits_to_str(pad_base_b(val, k, b))
        require(k == 2 and val == 0 and d_str == "00", f"prime base p=b failed at b={b}")
    print("Prime bases b in {2,3,5,7,11,13}: p = b -> k = 2, B_b(b) = 0, padded block = '00'.")

    # 1c. Terminating prime reciprocals in composite bases and composite terminating examples
    for b, expected in [(4, [(2, "2")]), (6, [(2, "3"), (3, "2")]), (10, [(2, "5"), (5, "2")]), (12, [(2, "6"), (3, "4")])]:
        for p, exp_str in expected:
            val, k = block_value_mod(p, b)
            got = digits_to_str(pad_base_b(val, k, b))
            tail = Fraction(1, p * (b**p)) - Fraction(val, b ** (p + 2 * k - 1))
            require(k == 1 and got == exp_str and tail == 0, f"composite base terminating prime failed b={b}, p={p}")
    # Composite integers n in (10, 100) with terminating 1/n in base 10
    comp_10 = {}
    for n in [16, 20, 25, 32, 40, 50, 64, 80]:
        val, k = block_value_mod(n, 10)
        rem_frac = Fraction(10 ** (2 * k - 1), n) - val
        comp_10[n] = (digits_to_str(pad_base_b(val, k, 10)), str(rem_frac))
    require(comp_10[20] == ("50", "0") and comp_10[25] == ("40", "0") and comp_10[16] == ("62", "1/2"), "composite terminating check")
    print("Composite-base terminating primes: b=10 (2->'5', 5->'2', tail=0); composite n=20->'50' (tail=0), n=16->'62' (tail=1/2).")

    # 1d. Decimal worked examples and placements (places 7-8 vs 15-16 for p=13)
    p_small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    concat_digits: list[int] = []
    pos_cursor = 0
    placement_rows = []
    for p in p_small[:7]:
        val, k = block_value_mod(p, 10)
        digs = pad_base_b(val, k, 10)
        c_start, c_end = pos_cursor + 1, pos_cursor + k
        t_start, t_end = p + k, p + 2 * k - 1
        concat_digits.extend(digs)
        pos_cursor += k
        placement_rows.append((p, k, digits_to_str(digs), (c_start, c_end), (t_start, t_end)))

    require(placement_rows[4] == (11, 2, "90", (5, 6), (13, 14)), "11 placement")
    require(placement_rows[5] == (13, 2, "76", (7, 8), (15, 16)), "13 placement")
    require(placement_rows[6] == (17, 2, "58", (9, 10), (19, 20)), "17 placement")

    t10_digits_20, _ = certified_prefix_digits_Tb(10, 20, primes_up_to(60))
    require(digits_to_str(concat_digits[6:8]) == "76", "C_10^rec places 7-8")
    require(digits_to_str(t10_digits_20[14:16]) == "76", "T_10 places 15-16")
    print(f"C_10^rec first 10 digits: 0.{digits_to_str(concat_digits)}")
    print(f"T_10     first 20 digits: 0.{digits_to_str(t10_digits_20)}")
    for p, k, bstr, c_rng, t_rng in placement_rows[4:7]:
        print(
            f"  p={p:2d} (k={k}): block='{bstr}', C_10^rec places {c_rng[0]}-{c_rng[1]}, "
            f"T_10 places {t_rng[0]}-{t_rng[1]}"
        )


def check_2_preimage_multiplicity() -> None:
    print("\n=== CHECK 2: Preimage multiplicity bounds (derivative & exact algebra) ===")
    all_primes = set(primes_up_to(20000))
    configs = [(2, 14), (3, 8), (10, 4)]
    for b, k_max in configs:
        max_int_mult = 0
        max_int_witness = None
        max_prime_mult = 0
        max_prime_witness = None
        for k in range(1, k_max + 1):
            int_buckets: dict[int, list[int]] = {}
            prime_buckets: dict[int, list[int]] = {}
            lo, hi = b ** (k - 1), b**k
            for n in range(lo, hi):
                val, _ = block_value_mod(n, b)
                int_buckets.setdefault(val, []).append(n)
                if n in all_primes:
                    prime_buckets.setdefault(val, []).append(n)
            for val, ns in int_buckets.items():
                require(len(ns) <= b, f"integer multiplicity exceeded b at b={b}, k={k}")
                if len(ns) > max_int_mult:
                    max_int_mult = len(ns)
                    max_int_witness = (k, digits_to_str(pad_base_b(val, k, b)), ns)
            for val, ps in prime_buckets.items():
                require(len(ps) <= b, f"prime multiplicity exceeded b at b={b}, k={k}")
                if b == 2:
                    require(len(ps) == 1, f"binary prime map failed injectivity at k={k}, ps={ps}")
                if b >= 3 and k >= 2:
                    require(
                        len(ps) <= (b + 1) // 2,
                        f"prime multiplicity exceeded ceil(b/2) at b={b}, k={k}",
                    )
                if len(ps) > max_prime_mult:
                    max_prime_mult = len(ps)
                    max_prime_witness = (k, digits_to_str(pad_base_b(val, k, b)), ps)
        print(
            f"Base b={b:2d} (1 <= k <= {k_max:2d}): "
            f"max_int_mult={max_int_mult} <= {b} (witness k={max_int_witness[0]}, block='{max_int_witness[1]}', n={max_int_witness[2]}); "
            f"max_prime_mult={max_prime_mult} (witness k={max_prime_witness[0]}, block='{max_prime_witness[1]}', p={max_prime_witness[2]})"
        )

    # 2b. Check of Lemma 2.3 (overlapping words, partial length classes, incomplete final blocks, crossing starts)
    primes_600 = primes_up_to(600)
    for b, test_words in [
        (2, [[0], [0, 0], [1, 0, 1]]),
        (3, [[0], [1, 2], [0, 0, 2]]),
        (10, [[0], [7, 6], [9, 0, 7]]),
    ]:
        blocks: list[list[int]] = []
        lengths: list[int] = []
        stream: list[int] = []
        cum_s = [0]
        for p in primes_600:
            val, k = block_value_mod(p, b)
            digs = pad_base_b(val, k, b)
            blocks.append(digs)
            lengths.append(k)
            stream.extend(digs)
            cum_s.append(cum_s[-1] + k)
        for w in test_words:
            lw = len(w)
            block_nu = [
                sum(1 for i in range(0, len(bl) - lw + 1) if bl[i : i + lw] == w)
                for bl in blocks
            ]
            for n_cut in range(1, 181):
                # Locate unique J >= 1 with S_{J-1} < n_cut <= S_J
                j_idx = 1
                while cum_s[j_idx] < n_cut:
                    j_idx += 1
                require(cum_s[j_idx - 1] < n_cut <= cum_s[j_idx], "S_{J-1} < N <= S_J")
                # Orbit count N * f_N(w): starts 0 <= s < N where stream[s : s+L] == w
                orbit_hits = sum(1 for s in range(n_cut) if stream[s : s + lw] == w)
                # Prefix-interior count V_N(w): starts 0 <= s <= N - L where stream[s : s+L] == w
                prefix_hits = sum(
                    1 for s in range(max(0, n_cut - lw + 1)) if stream[s : s + lw] == w
                )
                internal_sum = sum(block_nu[: j_idx - 1])
                k_j = lengths[j_idx - 1]
                diff_orbit = orbit_hits - internal_sum
                sharper_cap = sum(min(lengths[m], lw - 1) for m in range(j_idx - 1)) + (
                    n_cut - cum_s[j_idx - 1]
                )
                coarse_cap = (j_idx - 1) * (lw - 1) + k_j
                require(
                    0 <= diff_orbit <= sharper_cap <= coarse_cap,
                    f"Lemma 2.3 orbit decomposition failed at b={b}, w={w}, N={n_cut}",
                )
                require(
                    0 <= orbit_hits - prefix_hits <= lw - 1,
                    f"orbit vs prefix count gap exceeded L-1 at b={b}, w={w}, N={n_cut}",
                )
    print(
        "Verified Lemma 2.3 prefix decomposition (sum-of-minima & coarse crossing bounds, orbit-vs-interior gap) "
        "on 3 words per base for b in {2,3,10} (L in {1,2,3}), all 1 <= N <= 180."
    )


def check_3_discarded_tail_identity() -> None:
    print("\n=== CHECK 3: Exact discarded-tail identity R_b = P_b - T_b & negative control ===")
    primes = primes_up_to(80)
    for b in [2, 3, 4, 5, 6, 10]:
        pb_partial = sum((Fraction(1, p * (b**p)) for p in primes), Fraction(0))
        tb_partial = Fraction(0)
        rb_formula = Fraction(1, b ** (b + 1)) if (is_prime(b) and b <= primes[-1]) else Fraction(0)
        rb_naive_no_exceptional = Fraction(0)
        for p in primes:
            val, k = block_value_mod(p, b)
            e_p = p + 2 * k - 1
            tb_partial += Fraction(val, b**e_p)
            if b % p != 0:
                rem = (b ** (2 * k - 1)) % p
                require(rem > 0, "p not dividing b must have positive remainder")
                term = Fraction(rem, p * (b**e_p))
                rb_formula += term
                rb_naive_no_exceptional += term
            else:
                require((b ** (2 * k - 1)) % p == 0, "p dividing b must have zero remainder")

        diff = pb_partial - tb_partial
        require(diff == rb_formula, f"tail identity failed at b={b}")
        if is_prime(b):
            # Negative control: omitting the p = b exceptional term b^{-(b+1)} fails by exactly b^{-(b+1)}.
            err = diff - rb_naive_no_exceptional
            require(err == Fraction(1, b ** (b + 1)), f"negative control mismatch at prime base b={b}")
    print(
        "Verified exact Fraction identity sum_{p<=80} (1/(p b^p) - B_b(p) b^{-(p+2k-1)}) "
        "= 1_{b prime} b^{-(b+1)} + sum_{p<=80, p not| b} ((b^{2k-1} mod p)/p) b^{-(p+2k-1)} for b in {2,3,4,5,6,10}."
    )
    print("Negative control confirmed: omitting 1_{b prime} b^{-(b+1)} fails by 1/8 (b=2), 1/81 (b=3), 1/15625 (b=5).")


def check_4_overlaps_carries_and_controls() -> None:
    print("\n=== CHECK 4: Overlapping blocks, deliberate collisions, and carry controls ===")
    primes_small = primes_up_to(150)

    # 4a. Binary T_2 prefix N = 30: twin primes 17, 19 overlap on 24..26 and carry into place 21 = a(17) - 1!
    t2_digits, _ = certified_prefix_digits_Tb(2, 30, primes_small)
    raw_u2: set[int] = set()
    ext_u2: set[int] = set()
    for p in primes_small:
        val, k = block_value_mod(p, 2)
        a_p, e_p = p + k, p + 2 * k - 1
        for pos in range(a_p, e_p + 1):
            if 1 <= pos <= 30:
                raw_u2.add(pos)
        for pos in range(a_p - 1, e_p + 1):
            if 1 <= pos <= 30:
                ext_u2.add(pos)
    require(21 not in raw_u2 and 21 in ext_u2, "place 21 in binary must lie in ext_u2 \\ raw_u2")
    require(t2_digits[20] == 1, "place 21 of T_2 must be 1 via carry from p=17,19")
    for pos in range(1, 31):
        if pos not in ext_u2:
            require(t2_digits[pos - 1] == 0, f"uncovered binary site {pos} had nonzero digit")
    print(f"Binary T_2 places 1..30:  0.{digits_to_str(t2_digits)}")
    print(
        "  Carry witness in T_2: place 21 is outside all raw blocks I(p) (e(13)=20 < 21 < 22=a(17)), "
        "yet d_21(T_2) = 1 due to carry from overlapping twin primes 17 ('11110' at 22..26) and 19 ('11010' at 24..28)."
    )
    print(
        f"  Uncovered places in 1..30 outside extended blocks: {sorted(set(range(1, 31)) - ext_u2)} -> all certified 0."
    )

    # 4b. Ternary T_3 prefix N = 40: twin primes 11, 13 collide at place 16; twin primes 29, 31 carry into place 32 = a(29) - 1!
    t3_digits, _ = certified_prefix_digits_Tb(3, 40, primes_small)
    raw_u3: set[int] = set()
    ext_u3: set[int] = set()
    for p in primes_small:
        _, k = block_value_mod(p, 3)
        a_p, e_p = p + k, p + 2 * k - 1
        raw_u3.update(pos for pos in range(a_p, e_p + 1) if 1 <= pos <= 40)
        ext_u3.update(pos for pos in range(a_p - 1, e_p + 1) if 1 <= pos <= 40)
    require(32 not in raw_u3 and 32 in ext_u3, "place 32 in ternary must lie in ext_u3 \\ raw_u3")
    require(t3_digits[31] == 1, "place 32 of T_3 must be 1 via carry from p=29,31")
    for pos in range(1, 41):
        if pos not in ext_u3:
            require(t3_digits[pos - 1] == 0, f"uncovered ternary site {pos} had nonzero digit")
    print(f"Ternary T_3 places 1..40: 0.{digits_to_str(t3_digits)}")
    print(
        "  Collision & carry witnesses in T_3: p=11 ('211' at 14..16) and p=13 ('200' at 16..18) sum to '22000' on 14..18; "
        "p=29 ('2210' at 33..36) and p=31 ('2121' at 35..38) carry into unplaced site 32 = a(29)-1 (d_32(T_3) = 1)."
    )

    # 4c. Decimal T_10 overlap at prime quadruplet 101, 103, 107, 109 (places 103..114) and carry into unplaced site 10011 at 10007, 10009!
    t10_115, _ = certified_prefix_digits_Tb(10, 115, primes_small)
    require(
        digits_to_str(t10_115[102:114]) == "099970094317",
        f"T_10 around 103..114 got {digits_to_str(t10_115[102:114])}",
    )
    # Local exact check around p = 10007, 10009 (prev prime is 9973 with e(9973) = 9973 + 7 = 9980 < 10011;
    # next primes after 10009 are >= 10037 with a(10037) = 10042, contributing < 10^{-10040}).
    require(is_prime(9973) and all(not is_prime(m) for m in range(9974, 10007)), "gap before 10007")
    require(is_prime(10007) and is_prime(10009) and all(not is_prime(m) for m in range(10010, 10037)), "10007,10009 cluster")
    v_10007, k5 = block_value_mod(10007, 10)
    v_10009, _ = block_value_mod(10009, 10)
    require(k5 == 5 and v_10007 == 99930 and v_10009 == 99910, "blocks for 10007, 10009")
    # Scale by 10^10010 to inspect fractional place 10011 = a(10007) - 1:
    # Earlier primes p <= 9973 have e(p) <= 9980 <= 10010, so 10^10010 * term is an exact integer.
    # Later primes p >= 10037 have a(p) >= 10042, contributing < 10^{10010 - 10041} / (1 - 1/10) = 10^{-30} / 9.
    eta_10011_lo = Fraction(v_10007, 10**6) + Fraction(v_10009, 10**8)
    eta_10011_hi = eta_10011_lo + Fraction(1, 9 * (10**30))
    require(Fraction(1, 10) < eta_10011_lo < eta_10011_hi < Fraction(2, 10), "place 10011 digit must be 1")
    print(
        f"Decimal T_10 places 103..114: '{digits_to_str(t10_115[102:114])}' "
        "(101->'990' at 104..106 + 103->'970' at 106..108 -> '99970'; gap 0 at 109; 107->'934' at 110..112 + 109->'917' at 112..114 -> '94317')."
    )
    print(
        "Decimal carry witness into unplaced site: twin primes 10007->'99930' (10012..10016) and 10009->'99910' (10014..10018) "
        "force d_10011(T_10) = 1 even though e(9973)=9980 < 10011 < 10012=a(10007)."
    )

    # 4d. Deliberate-collision & binary-strictness toy comparison (exact Fraction)
    # Three identical blocks '90' (b=10, k=2): concatenated -> 0.909090 (0% zeros at odd places, 50% zeros overall);
    # placed at starts a = 3, 4, 5 (deliberate collision + overlap): 90*10^-4 + 90*10^-5 + 90*10^-6 = 999*10^-5 = 0.009990...
    toy_concat = Fraction(909090, 10**6)
    toy_shifted = Fraction(90, 10**4) + Fraction(90, 10**5) + Fraction(90, 10**6)
    require(toy_shifted == Fraction(999, 10**5), "toy deliberate collision sum")
    # Now three identical blocks '95' at starts a = 3, 4, 5: 95*10^-4 + 95*10^-5 + 95*10^-6 = 10545*10^-6 = 0.010545:
    # carry enters place 2 = a_1 - 1, while place 1 = a_1 - 2 stays 0!
    toy_carry = Fraction(95, 10**4) + Fraction(95, 10**5) + Fraction(95, 10**6)
    require(toy_carry == Fraction(10545, 10**6), "toy carry into a_1 - 1")
    # Binary strictness negative control at i = 1:
    # Valid max blocks B_j = 2^k - 1 (k=2, B_j=3) at distinct starts a = 3, 4, ..., 14 give < 1/2 (d_1 = 0).
    # Hypothetical unclipped blocks B_j = 2^k = 4 at starts a = 3..infinity sum to 4 * 2^-4 / (1 - 1/2) = 1/2 (d_1 = 1!).
    bin_valid = sum((Fraction(3, 2 ** (a + 1)) for a in range(3, 15)), Fraction(0))
    bin_unclipped_inf = Fraction(4, 2**4) / (1 - Fraction(1, 2))
    require(bin_valid < Fraction(1, 2) and bin_unclipped_inf == Fraction(1, 2), "binary strictness control")
    print(
        "Deliberate-collision controls: 3x'90' at starts 3,4,5 -> 0.009990 (vs 0.909090 concatenated); "
        "3x'95' at starts 3,4,5 -> 0.010545 (carry reaches a_1-1=2, never a_1-2=1); "
        "b=2 strictness negative control reaches {2^0 x} = 1/2 (d_1=1) if B_j <= 2^k-1 is relaxed to B_j <= 2^k."
    )

    # 4e. Hostile exponential-collision control (Theorem 2.5):
    # (i) check the exact finite binomial-KL lower bound
    #     binom(m, r) * (b - 1)^(m - r) >= b^m / (m + 1) * (p/q)^r * ((1-p)/(1-q))^(m-r),
    # (ii) run the exact nonincreasing rational-t construction of Theorem 2.5 for b = 2, c = 1/2 < log 2
    #      (eta = 1/12, rational t = 1/8 in (eta, 2*eta), threshold K_0 = 6) across 2 <= k <= 12,
    #      verifying range [2^(k-1), 2^k - 2], nonincreasing order, and cap M_k <= ceil(e^(c*k)).
    from math import comb

    for b in [2, 3, 10]:
        p = Fraction(1, b)
        for m in [5, 10, 16]:
            for r in range(1, m):
                q = Fraction(r, m)
                lhs = Fraction(comb(m, r) * ((b - 1) ** (m - r)), 1)
                rhs_exact_kl = (
                    Fraction(b**m, m + 1)
                    * ((p / q) ** r)
                    * (((1 - p) / (1 - q)) ** (m - r))
                )
                require(lhs >= rhs_exact_kl, f"exact binomial-KL bound failed at b={b}, m={m}, r={r}")

    primes_4096 = primes_up_to(4095)
    hostile_digits: list[int] = []
    max_mult_seen = 0
    # Lower bound e > 1 + 1 + 1/2 + 1/6 + 1/24 + 1/120 = 163/60 certifies M_k^2 < (163/60)^k < e^k => M_k <= ceil(e^(k/2)).
    e_lo = Fraction(163, 60)
    for k in range(2, 13):
        pk = [p for p in primes_4096 if 2 ** (k - 1) <= p < 2**k]
        class_images: list[list[int]] = []
        if k == 2:
            # Theorem 2.5 base case (b, k) = (2, 2): P_2 = {2, 3} -> '10' (value 2 in [2, 2]).
            class_images = [[1, 0] for _ in pk]
        elif k < 6:
            # Theorem 2.5 finite classes 3 <= k < K_0: strictly decreasing injection into [2^(k-1), 2^k - 2].
            top_val = (2**k) - 2
            class_images = [pad_base_b(top_val - idx, k, 2) for idx, _ in enumerate(pk)]
        else:
            # Theorem 2.5 large classes k >= K_0 = 6 with rational t = 1/8 in (1/12, 1/6):
            # exact r = ceil((1/2 + 1/8) * m) = ceil(5*m / 8) zeros in middle m = k - 2 bits,
            # ordered in decreasing lexicographic order inside {1} x {0, 1}^(k-2) x {0}.
            m = k - 2
            r_exact = (5 * m + 7) // 8
            pool: list[list[int]] = []
            for mask in range((2**m) - 1, -1, -1):
                mid = pad_base_b(mask, m, 2)
                if mid.count(0) == r_exact:
                    pool.append([1] + mid + [0])
            require(len(pool) == comb(m, r_exact), "exact pool size binom(m, r)")
            mult_k = max(1, (len(pk) + len(pool) - 1) // len(pool))
            class_images = [pool[idx // mult_k] for idx in range(len(pk))]

        # Verify Theorem 2.5(1)-(2) invariants on every class 2 <= k <= 12:
        vals = [digits_to_int(img, 2) for img in class_images]
        require(
            all(len(img) == k and (2 ** (k - 1)) <= v <= (2**k) - 2 for img, v in zip(class_images, vals)),
            f"Theorem 2.5 range [2^(k-1), 2^k - 2] violated at k={k}",
        )
        require(
            all(vals[i] >= vals[i + 1] for i in range(len(vals) - 1)),
            f"Theorem 2.5 nonincreasing order violated at k={k}",
        )
        if k >= 6:
            require(
                all(img[0] == 1 and img[-1] == 0 for img in class_images),
                f"Theorem 2.5 boundary digits 1..0 violated at k={k}",
            )
        counts_by_val: dict[int, int] = {}
        for v in vals:
            counts_by_val[v] = counts_by_val.get(v, 0) + 1
        class_mult = max(counts_by_val.values())
        require(
            Fraction(class_mult * class_mult, 1) < (e_lo**k),
            f"Theorem 2.5 exponential cap M_k <= ceil(e^(k/2)) violated at k={k}",
        )
        max_mult_seen = max(max_mult_seen, class_mult)
        for img in class_images:
            hostile_digits.extend(img)

    z_hostile = hostile_digits.count(0)
    require(
        Fraction(z_hostile, len(hostile_digits)) > Fraction(7, 12),
        "hostile zero fraction must exceed 1/2 + eta = 7/12 on tested prefix",
    )
    print(
        f"Hostile exponential-collision control (Theorem 2.5 at b=2, c=1/2, t=1/8, 2<=k<=12, {len(hostile_digits)} digits): "
        f"verified 84 exact binomial-KL inequalities, range [2^(k-1), 2^k-2], nonincreasing order, and cap max M_k = {max_mult_seen} <= ceil(e^(k/2)); "
        f"illustrative finite prefix zero fraction {z_hostile}/{len(hostile_digits)} > 7/12 > 1/2."
    )


def check_5_base_thresholds_and_diagnostics() -> None:
    print("\n=== CHECK 5: Certified rational threshold intervals across bases & finite diagnostics ===")
    log2_lo, log2_hi = log_certified_interval(2)
    log3_lo, log3_hi = log_certified_interval(3)
    log4_lo, log4_hi = log_certified_interval(4)
    log10_lo, log10_hi = log_certified_interval(10)

    # b = 2: 693147180/1000000000 < log(2) < 693147181/1000000000 < 1
    require(
        Fraction(693147180, 1000000000) < log2_lo < log2_hi < Fraction(693147181, 1000000000),
        "log 2 nine-digit bracket",
    )
    # b = 3: 1/27 < 89760773/1000000000 < 1 - 1/log(3) < 89760774/1000000000 < 1/9 < 1/3
    require(Fraction(1) < log3_lo and log3_hi < Fraction(3, 2), "1 < log 3 < 3/2")
    require((Fraction(11, 4) ** 13) < (3**12), "elementary (11/4)^13 < 3^12 => log 3 > 13/12")
    lb3_lo = 1 - Fraction(1, log3_lo)
    lb3_hi = 1 - Fraction(1, log3_hi)
    require(
        Fraction(1, 27)
        < Fraction(89760773, 1000000000)
        < lb3_lo
        < lb3_hi
        < Fraction(89760774, 1000000000)
        < Fraction(1, 9)
        < Fraction(1, 3),
        "ternary nine-digit & L=3 full-nonnormality bracket",
    )

    # b = 4: 1/4 < 278652479/1000000000 < 1 - 1/log(4) < 278652480/1000000000
    require(log4_lo > Fraction(4, 3), "log 4 > 4/3")
    lb4_lo = 1 - Fraction(1, log4_lo)
    lb4_hi = 1 - Fraction(1, log4_hi)
    require(
        Fraction(1, 4) < Fraction(278652479, 1000000000) < lb4_lo < lb4_hi < Fraction(278652480, 1000000000),
        "quaternary nine-digit bracket",
    )

    # b = 10: 1/10 < 565705518/1000000000 < 1 - 1/log(10) < 565705519/1000000000
    lb10_lo = 1 - Fraction(1, log10_lo)
    lb10_hi = 1 - Fraction(1, log10_hi)
    require(
        Fraction(1, 10) < Fraction(565705518, 1000000000) < lb10_lo < lb10_hi < Fraction(565705519, 1000000000),
        "decimal nine-digit bracket",
    )

    print("Certified rational brackets (0 floating-point trust):")
    print("  b= 2: 693147180/1000000000 < log(2) < 693147181/1000000000 < 1 => delta_2 = 0 < 1/2 (simple & full normality OPEN)")
    print(
        "  b= 3: 1/27 < 89760773/1000000000 < 1-1/log(3) < 89760774/1000000000 < 1/9 < 1/3 => "
        "FULL NONNORMALITY SETTLED via 0^3 (D^- > 89760773/10^9); simple normality OPEN"
    )
    print(
        "  b= 4: 1/4 < 278652479/1000000000 < 1-1/log(4) < 278652480/1000000000 => "
        "SIMPLE & FULL NONNORMALITY SETTLED (all b >= 4; D^-(T_4;4) > 278652479/10^9)"
    )
    print(
        "  b=10: 1/10 < 565705518/1000000000 < 1-1/log(10) < 565705519/1000000000 => "
        "SIMPLE & FULL NONNORMALITY SETTLED (D^-(T_10;10) > 565705518/10^9)"
    )

    # Finite prefix diagnostics (N = 1000) for b = 2, 3, 4, 10 checking all of Lemma 3.2 and uncovered-run 0^L bounds
    n_diag = 1000
    primes_diag = primes_up_to(n_diag + 50)
    primes_le_n = [p for p in primes_diag if p <= n_diag]
    pi_n = len(primes_le_n)
    require(pi_n == 168, "pi(1000) must equal 168")
    primorial_n = 1
    for p in primes_le_n:
        primorial_n *= p
    print(
        f"\nFinite-prefix Lemma 3.2, uncovered-run, and 0^L diagnostic at N = {n_diag} "
        "(STRICTLY FINITE MEASUREMENTS; inconclusive for b=2 normality and b=3 simple normality):"
    )
    for b in [2, 3, 4, 10]:
        digs_ext, _ = certified_prefix_digits_Tb(b, n_diag + 4, primes_diag)
        digs = digs_ext[:n_diag]
        z_n = digs.count(0)
        u_raw: set[int] = set()
        u_ext: set[int] = set()
        m_full = 0
        m_clip = 0
        m_ext_clip = 0
        for p in primes_diag:
            _, k = block_value_mod(p, b)
            a_p, e_p = p + k, p + 2 * k - 1
            if p <= n_diag:
                m_full += k
            ov_raw = [pos for pos in range(a_p, e_p + 1) if 1 <= pos <= n_diag]
            ov_ext = [pos for pos in range(a_p - 1, e_p + 1) if 1 <= pos <= n_diag]
            if p > n_diag:
                require(not ov_raw and not ov_ext, f"p={p} > N intersected 1..N at b={b}")
            u_raw.update(ov_raw)
            u_ext.update(ov_ext)
            m_clip += len(ov_raw)
            m_ext_clip += len(ov_ext)

        kb_n = base_length(n_diag, b)
        # Lemma 3.2(1)-(2) raw and extended union, multiplicity, and clipping bounds:
        require(len(u_raw) <= m_clip <= m_full, f"raw union vs multiplicity inequality failed at b={b}")
        require(
            len(u_ext) <= m_ext_clip <= m_full + pi_n,
            f"extended union vs multiplicity inequality failed at b={b}",
        )
        require(0 <= m_full - m_clip <= (2 * kb_n - 1) * kb_n, f"raw end-effect bound failed at b={b}")
        require(
            0 <= (m_full + pi_n) - m_ext_clip <= (2 * kb_n - 1) * (kb_n + 1),
            f"extended end-effect bound failed at b={b}",
        )
        require(z_n >= n_diag - len(u_ext), f"Z_N >= N - |U_ext| failed at b={b}")
        # Lemma 3.2(3) exact integer primorial equivalent of theta(N)/log(b) < M_N(b) <= theta(N)/log(b) + pi(N):
        require(
            (b ** (m_full - pi_n)) <= primorial_n < (b**m_full),
            f"Lemma 3.2(3) theta(N)/log(b) bracket failed at b={b}",
        )
        require(
            (b ** max(0, len(u_ext) - 2 * pi_n)) <= primorial_n,
            f"Lemma 3.2(3) extended union theta bound failed at b={b}",
        )

        # Uncovered zero runs and 0^L word counts (1 <= L <= 4):
        uncovered = sorted(set(range(1, n_diag + 1)) - u_ext)
        runs: list[tuple[int, int]] = []
        for pos in uncovered:
            require(digs[pos - 1] == 0, f"uncovered site {pos} nonzero at b={b}")
            if not runs or pos > runs[-1][1] + 1:
                runs.append((pos, pos))
            else:
                runs[-1] = (runs[-1][0], pos)
        require(
            sum(v - u + 1 for u, v in runs) == n_diag - len(u_ext),
            f"uncovered run length sum mismatch at b={b}",
        )
        require(len(runs) <= pi_n + 1, f"uncovered run count exceeded pi(N)+1 at b={b}")
        orbit_counts: dict[int, int] = {}
        for lw in (1, 2, 3, 4):
            z_word = [0] * lw
            orbit_0l = sum(1 for s in range(n_diag) if digs_ext[s : s + lw] == z_word)
            interior_0l = sum(1 for s in range(n_diag - lw + 1) if digs[s : s + lw] == z_word)
            run_lb = sum(max(0, (v - u + 1) - (lw - 1)) for u, v in runs)
            coarse_run_lb = (n_diag - len(u_ext)) - (lw - 1) * (pi_n + 1)
            require(
                orbit_0l
                >= interior_0l
                >= run_lb
                >= (n_diag - len(u_ext)) - (lw - 1) * len(runs)
                >= coarse_run_lb,
                f"uncovered-run 0^{lw} bound failed at b={b}",
            )
            orbit_counts[lw] = orbit_0l
        require(orbit_counts[1] == z_n, f"orbit 0^1 must equal Z_N at b={b}")

        print(
            f"  b={b:2d}: M_N={m_full:4d}, M_N^clip={m_clip:4d}, M_N^ext_clip={m_ext_clip:4d}, "
            f"#U_N={len(u_raw):4d}, #U_N^ext={len(u_ext):4d}, N-#U_N^ext={n_diag - len(u_ext):4d} "
            f"(runs={len(runs):2d} <= {pi_n + 1}), Z_N={z_n:4d}, N*f_N(000)={orbit_counts[3]:3d}"
        )


def main() -> int:
    check_1_conventions_and_examples()
    check_2_preimage_multiplicity()
    check_3_discarded_tail_identity()
    check_4_overlaps_carries_and_controls()
    check_5_base_thresholds_and_diagnostics()
    print("\nALL PHASE 78 PACKAGE D CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
