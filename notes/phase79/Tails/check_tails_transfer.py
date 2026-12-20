#!/usr/bin/env python3
"""Exact integer and rational verification suite for Phase 79, Package C
(Transfer between the prime sum P_b and its discarded tails R_b).

All checks use Python standard-library exact integers and fractions.Fraction
with zero floating-point arithmetic. Explicit `require(...)` guards are used
instead of `assert` so execution is identical under `python3 -I -B` and
`python3 -I -B -O`.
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


def next_prime_after(n: int) -> int:
    cand = n + 1
    while not is_prime(cand):
        cand += 1
    return cand


def base_length(n: int, b: int) -> int:
    """Exact k_b(n) = 1 + floor(log_b(n)) via integer powers."""
    require(n >= 1 and b >= 2, "base_length domain")
    k = 1
    power = b
    while power <= n:
        k += 1
        power *= b
    require(b ** (k - 1) <= n < b**k, "base_length bracket")
    return k


def block_value_mod(n: int, b: int) -> tuple[int, int]:
    """Return B_b(n) = floor(b^(2k-1)/n) mod b^k and k = k_b(n)."""
    k = base_length(n, b)
    val = (b ** (2 * k - 1) // n) % (b**k)
    return val, k


def shortened_binary_len(p: int, alpha_num: int, alpha_den: int) -> int:
    """Exact ell_alpha(p) = floor((alpha_num / alpha_den) * log_2(p))
    using pure integer powers: 2^(alpha_den * ell) <= p^alpha_num < 2^(alpha_den * (ell + 1)).
    """
    require(p >= 2 and alpha_num >= 1 and alpha_den >= 1, "shortened_binary_len domain")
    target = p**alpha_num
    ell = 0
    while (1 << (alpha_den * (ell + 1))) <= target:
        ell += 1
    require(
        (1 << (alpha_den * ell)) <= target < (1 << (alpha_den * (ell + 1))),
        "shortened_binary_len bracket",
    )
    return ell


def shortened_binary_block(p: int, alpha_num: int, alpha_den: int) -> tuple[int, int, int]:
    """Return (B_{2,alpha}(p), k_2(p), ell_alpha(p)) for prime p and rational alpha in (0, 1)."""
    require(0 < alpha_num < alpha_den, "alpha must lie in (0, 1)")
    k = base_length(p, 2)
    ell = shortened_binary_len(p, alpha_num, alpha_den)
    if ell == 0:
        return 0, k, 0
    require(p >= 3 and p % 2 == 1, "active prime for alpha < 1 in binary must be odd")
    val = (1 << (k - 1 + ell)) // p
    require((1 << (ell - 1)) <= val <= (1 << ell) - 1, "active binary shortened block range")
    return val, k, ell


def frac_part(q: Fraction) -> Fraction:
    return q - (q.numerator // q.denominator)


def pad_base_b(val: int, k: int, b: int) -> list[int]:
    require(0 <= val < b**k, "pad_base_b range")
    out = [0] * k
    cur = val
    for idx in range(k - 1, -1, -1):
        cur, out[idx] = divmod(cur, b)
    require(cur == 0, "pad_base_b quotient")
    return out


def digits_to_str(digits: list[int]) -> str:
    alphabet = "0123456789abcdef"
    return "".join(alphabet[d] for d in digits)


def log_certified_interval(m: int, terms: int = 40) -> tuple[Fraction, Fraction]:
    """Certified rational bracket [lo, hi] for natural log(m), m >= 2."""
    require(m >= 2, "log_certified_interval domain")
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
        rem = 2 * pow_u / ((2 * terms + 1) * (1 - u2))
        lo_total += 2 * partial
        hi_total += 2 * partial + rem
    require(lo_total < hi_total, "strict log interval")
    return lo_total, hi_total


def de_bruijn_sequence(b: int, order: int) -> list[int]:
    """Exact cyclic de Bruijn sequence of alphabet {0, ..., b-1} and word length `order`
    via Martin's greedy / Lyndon-word FKM construction (period b**order).
    """
    require(b >= 2 and order >= 1, "de_bruijn_sequence domain")
    a = [0] * (b * order)
    seq: list[int] = []

    def db(t: int, p: int) -> None:
        if t > order:
            if order % p == 0:
                seq.extend(a[1 : p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, b):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    require(len(seq) == b**order, "de Bruijn length")
    seen: set[tuple[int, ...]] = set()
    doubled = seq + seq[: order - 1]
    for i in range(len(seq)):
        seen.add(tuple(doubled[i : i + order]))
    require(len(seen) == b**order, "de Bruijn completeness")
    return seq


def certified_orbit_enclosures(
    b: int,
    n_max: int,
    primes_cut: list[int],
    shortened_alpha: tuple[int, int] | None = None,
) -> tuple[list[tuple[Fraction, Fraction]], list[tuple[Fraction, Fraction]], list[tuple[Fraction, Fraction]]]:
    """Return certified exact rational intervals [lo, hi] in [0, 1) for
    {b^n P_b}, {b^n R}, and {b^n T} across 0 <= n < n_max.

    Requires every omitted prime p > primes_cut[-1] to have p > n_max + 20, and
    certifies that none of the three partial sums plus its positive infinite-tail
    upper bound crosses an integer boundary after scaling by b^n.
    """
    p_last = primes_cut[-1]
    p_next = next_prime_after(p_last)
    require(p_next >= n_max + 25, "increase prime cutoff for orbit enclosures")

    p_sum = Fraction(0)
    t_sum = Fraction(0)
    for p in primes_cut:
        p_sum += Fraction(1, p * (b**p))
        if shortened_alpha is None:
            val, k = block_value_mod(p, b)
            e_p = p + 2 * k - 1
            t_sum += Fraction(val, b**e_p)
        else:
            require(b == 2, "shortened_alpha only used for b = 2")
            val, k, ell = shortened_binary_block(p, shortened_alpha[0], shortened_alpha[1])
            if ell >= 1:
                e_p = p + k + ell - 1
                t_sum += Fraction(val, 1 << e_p)
    r_sum = p_sum - t_sum

    # Rigorous positive upper bounds on omitted infinite tails for p >= p_next:
    # 1) sum_{p >= p_next} 1/(p b^p) <= (1/p_next) * b^{-p_next} * b/(b - 1)
    p_tail_hi = Fraction(b, p_next * (b - 1) * (b**p_next))
    # 2) sum_{p >= p_next} B(p) b^{-e(p)} < sum_{a >= a(p_next)} b^{-(a - 1)} = b^{-(a_next - 2)} / (b - 1)
    a_next = p_next + base_length(p_next, b)
    t_tail_hi = Fraction(1, (b - 1) * (b ** (a_next - 2)))
    # 3) R tail is strictly positive and <= P tail (since every prime >= p_next > b has 0 <= T_term <= P_term):
    r_tail_hi = p_tail_hi

    p_orbits: list[tuple[Fraction, Fraction]] = []
    r_orbits: list[tuple[Fraction, Fraction]] = []
    t_orbits: list[tuple[Fraction, Fraction]] = []

    scale = 1
    for n in range(n_max):
        for series_val, tail_hi, dest in (
            (p_sum, p_tail_hi, p_orbits),
            (r_sum, r_tail_hi, r_orbits),
            (t_sum, t_tail_hi, t_orbits),
        ):
            lo_raw = series_val * scale
            hi_raw = (series_val + tail_hi) * scale
            q_lo = lo_raw.numerator // lo_raw.denominator
            q_hi = hi_raw.numerator // hi_raw.denominator
            require(
                q_lo == q_hi,
                f"integer boundary crossing in orbit enclosure at b={b}, n={n}",
            )
            dest.append((lo_raw - q_lo, hi_raw - q_hi))
        scale *= b

    return p_orbits, r_orbits, t_orbits


def check_1_remainder_decomposition() -> None:
    print("=== CHECK 1: Exact finite remainder decomposition & prime-base exceptional term ===")
    all_primes = primes_up_to(100)
    tested_bases = [2, 3, 4, 5, 6, 7, 10]
    checked_pairs = 0

    for b in tested_bases:
        b_is_prime = is_prime(b)
        for x_cut in range(2, 101):
            p_set = [p for p in all_primes if p <= x_cut]
            p_partial = sum((Fraction(1, p * (b**p)) for p in p_set), Fraction(0))
            t_partial = Fraction(0)
            sub_sum = Fraction(0)
            for p in p_set:
                val, k = block_value_mod(p, b)
                e_p = p + 2 * k - 1
                t_partial += Fraction(val, b**e_p)
                if b % p != 0:
                    rem = (b ** (2 * k - 1)) % p
                    require(1 <= rem <= p - 1, f"remainder out of [1, p-1] at b={b}, p={p}")
                    term = Fraction(rem, p * (b**e_p))
                    require(
                        Fraction(1, p * (b**e_p)) <= term <= Fraction(p - 1, p * (b**e_p)),
                        "r_b(p) bracket",
                    )
                    sub_sum += term
                else:
                    require((b ** (2 * k - 1)) % p == 0, "p | b must have zero remainder")
                    if p == b:
                        require(k == 2 and val == 0, "p = b must have k=2, B_b(b)=0")
                    else:
                        require(k == 1 and val == b // p, "proper prime divisor p | b must have k=1, B=b/p")

            exc_term = Fraction(1, b ** (b + 1)) if (b_is_prime and b <= x_cut) else Fraction(0)
            r_partial = p_partial - t_partial
            require(r_partial == exc_term + sub_sum, f"Proposition 1.1 failed at b={b}, X={x_cut}")
            if b_is_prime and b <= x_cut:
                require(
                    r_partial - sub_sum == Fraction(1, b ** (b + 1)),
                    f"prime-base exceptional term mismatch at b={b}",
                )
            checked_pairs += 1

        # Orbit shift behavior of the prime-base exceptional term at X = 100:
        if b_is_prime:
            p_set = all_primes
            r_full = sum((Fraction(1, p * (b**p)) for p in p_set), Fraction(0)) - sum(
                (Fraction(block_value_mod(p, b)[0], b ** (p + 2 * block_value_mod(p, b)[1] - 1)) for p in p_set),
                Fraction(0),
            )
            r_sub = r_full - Fraction(1, b ** (b + 1))
            for n in range(0, b + 1):
                require(
                    frac_part(r_full * (b**n)) != frac_part(r_sub * (b**n)),
                    f"exceptional term must shift {0}..{b} at b={b}, n={n}",
                )
            for n in range(b + 1, b + 12):
                require(
                    frac_part(r_full * (b**n)) == frac_part(r_sub * (b**n)),
                    f"exceptional term must vanish mod 1 for n >= b+1 at b={b}, n={n}",
                )

    print(
        f"Verified exact Fraction remainder identity across b in {tested_bases} and all cutoffs 2 <= X <= 100 "
        f"({checked_pairs} partial-sum checks)."
    )
    print(
        "Prime-base exceptional terms b^{-(b+1)} confirmed: 1/8 (b=2), 1/81 (b=3), 1/15625 (b=5), 1/5764801 (b=7); "
        "at X=100, each shifts {b^n R_{b,<=100}} for 0 <= n <= b and vanishes modulo 1 across b+1 <= n <= b+11."
    )
    print("Composite-base proper prime divisors contribute 0 remainder: p=2 in b=4; p in {2,3} in b=6; p in {2,5} in b=10.")


def check_2_uncovered_runs_trimming_and_boundaries() -> None:
    print("\n=== CHECK 2: Uncovered runs, 1-place left buffer, two-sided margin trimming & boundaries ===")
    primes_1100 = primes_up_to(1100)
    bases = [2, 3, 4, 5, 6, 7, 10]
    margins = [1, 2, 3, 5]

    total_checks = 0
    incomplete_witnesses: list[tuple[int, int, int, int, int]] = []

    for b in bases:
        # Build infinite-union slice up to site 1050 (no prime p > 1050 can touch <= 1050 since a_b(p)-1 >= p).
        ext_union_1050: set[int] = set()
        for p in primes_1100:
            k = base_length(p, b)
            a_p, e_p = p + k, p + 2 * k - 1
            if p > 1050:
                require(a_p - 1 > 1050, "prime > 1050 cannot touch <= 1050")
                continue
            for pos in range(a_p - 1, min(e_p, 1050) + 1):
                ext_union_1050.add(pos)

        n_list = list(range(1, 201)) + [250, 500, 1000] if b in (2, 3, 10) else [1, 2, 10, 50, 100, 250, 500, 1000]
        for m in margins:
            # Fixed infinite-set membership n in A_m(b) for 0 <= n <= 1010 (i = n + 1 in G^(m)(b)):
            a_m_set = {
                n
                for n in range(0, 1015)
                if n + 1 >= m + 1 and all((pos not in ext_union_1050) for pos in range(n + 1 - m, n + 1 + m + 1))
            }
            for n_cut in n_list:
                pi_n = sum(1 for p in primes_1100 if p <= n_cut)
                u_n = {pos for pos in ext_union_1050 if 1 <= pos <= n_cut}
                g_n_card = n_cut - len(u_n)
                g_nm = [n + 1 for n in range(n_cut) if n in a_m_set]

                # Exact filter H_{N, 2m+1} of Phase78PrimeBlocks.uncovered_zero_run_card_ge with L = 2m + 1:
                lw = 2 * m + 1
                h_filter = [
                    i
                    for i in range(1, n_cut - lw + 2)
                    if all((pos not in u_n) for pos in range(i, i + lw))
                ]
                # Injection i -> i + m from H_{N, 2m+1} into G_N^(m)(b):
                mapped = [i + m for i in h_filter]
                require(set(mapped).issubset(set(g_nm)), f"window injection failed at b={b}, N={n_cut}, m={m}")

                lean_lb = n_cut - len(u_n) - 2 * m * (pi_n + 1)
                require(
                    lean_lb <= len(h_filter) <= len(g_nm) <= g_n_card,
                    f"trimming sandwich failed at b={b}, N={n_cut}, m={m}",
                )
                # Final incomplete interval difference |G_N^(m)| - |H_{N, 2m+1}| is at most m
                # (attained iff an uncovered run [u_t, v_t] satisfies u_t <= N - 2m + 1 and v_t >= N + m):
                diff_end = len(g_nm) - len(h_filter)
                require(0 <= diff_end <= m, f"final incomplete interval gap exceeded m at b={b}, N={n_cut}, m={m}")
                if b == 2 and n_cut == 1 and m == 1:
                    # Non-attainment control: first uncovered run is [1, 2] with v_1 = 2 >= N + m = 2,
                    # yet u_1 = 1 > 0 = N - 2m + 1, so both sets are empty and diff_end == 0 < m.
                    require(
                        (1 not in ext_union_1050)
                        and (2 not in ext_union_1050)
                        and (3 in ext_union_1050)
                        and len(h_filter) == 0
                        and len(g_nm) == 0
                        and diff_end == 0,
                        "non-attainment endpoint control at (b=2, N=1, m=1)",
                    )
                if b == 10 and m == 2 and diff_end == m and len(incomplete_witnesses) < 2:
                    incomplete_witnesses.append((b, n_cut, m, len(h_filter), len(g_nm)))

                # Boundary count B_N(A_m(b)) = #{0 <= n < N : 1_{A_m}(n) != 1_{A_m}(n+1)}:
                b_count = sum(1 for n in range(n_cut) if (n in a_m_set) != ((n + 1) in a_m_set))
                require(
                    b_count <= 2 * (pi_n + 1),
                    f"boundary count B_N(A_m) exceeded 2*(pi(N)+1) at b={b}, N={n_cut}, m={m}",
                )
                total_checks += 1

    require(len(incomplete_witnesses) >= 1, "must observe genuine incomplete final interval gap")
    w0 = incomplete_witnesses[0]
    print(
        f"Verified {total_checks} (b, N, m) configurations across b in {bases}, m in {margins}: "
        "exact Lean uncovered_zero_run_card_ge injection, deleted-fraction cap <= 2m(pi(N)+1)/N, "
        "and boundary bound B_N(A_m(b)) <= 2(pi(N)+1)."
    )
    print(
        f"Final incomplete interval witness (b={w0[0]}, N={w0[1]}, m={w0[2]}): "
        f"interior Lean filter |H_{{N,2m+1}}| = {w0[3]} vs infinite-set slice |G_N^(m)| = {w0[4]} "
        f"(difference {w0[4] - w0[3]} = m with u_t <= N-2m+1 and v_t >= N+m; "
        "non-attainment control (2,1,1) has [1,2] uncovered, |G_1^(1)|=|H_{1,3}|=0)."
    )
    for b in (3, 10):
        u_1000 = {
            pos
            for p in primes_1100
            if p <= 1000
            for pos in range(p + base_length(p, b) - 1, min(1000, p + 2 * base_length(p, b) - 1) + 1)
        }
        a_m2 = {
            n
            for n in range(1005)
            if n + 1 >= 3
            and all(
                not any(
                    p + base_length(p, b) - 1 <= pos <= p + 2 * base_length(p, b) - 1
                    for p in primes_1100
                    if p <= 1020
                )
                for pos in range(n - 1, n + 4)
            )
        }
        g_1000 = 1000 - len(u_1000)
        g_1000_m2 = sum(1 for n in range(1000) if n in a_m2)
        b_1000_m2 = sum(1 for n in range(1000) if (n in a_m2) != ((n + 1) in a_m2))
        print(
            f"  Diagnostic at N=1000, m=2 (b={b:2d}): |G_1000|={g_1000}, |A_2 cap [0,1000)|={g_1000_m2}, "
            f"B_1000(A_2)={b_1000_m2} <= 2*(pi(1000)+1)=338."
        )


def interval_definitely_in(iv: tuple[Fraction, Fraction], lo: Fraction, hi: Fraction) -> bool:
    return lo <= iv[0] and iv[1] < hi


def interval_definitely_out(iv: tuple[Fraction, Fraction], lo: Fraction, hi: Fraction) -> bool:
    return iv[1] < lo or iv[0] >= hi


def certified_mem(iv: tuple[Fraction, Fraction], lo: Fraction, hi: Fraction, ctx: str) -> bool:
    if interval_definitely_in(iv, lo, hi):
        return True
    if interval_definitely_out(iv, lo, hi):
        return False
    raise RuntimeError("Enclosure straddled cylinder boundary: " + ctx)


def check_3_circular_proximity_and_two_way_transfer() -> None:
    print("\n=== CHECK 3: Circular proximity, cut-at-zero endpoint control & both transfer directions ===")
    n_max = 300
    primes_cut = primes_up_to(360)
    skipped_thin_cylinders = 0

    for b in (3, 4, 10):
        p_orb, r_orb, t_orb = certified_orbit_enclosures(b, n_max, primes_cut)
        ext_u: set[int] = set()
        for p in primes_cut:
            k = base_length(p, b)
            for pos in range(p + k - 1, p + 2 * k):
                ext_u.add(pos)

        # Build test cylinders including the cut at 0 ([0, b^-L)) and the cut at 1 ([1 - b^-L, 1)):
        if b == 3:
            cylinders = [(Fraction(d, 3), Fraction(d + 1, 3)) for d in range(3)] + [
                (Fraction(w, 9), Fraction(w + 1, 9)) for w in range(9)
            ]
        elif b == 4:
            cylinders = [(Fraction(d, 4), Fraction(d + 1, 4)) for d in range(4)] + [
                (Fraction(0, 16), Fraction(1, 16)),
                (Fraction(5, 16), Fraction(6, 16)),
                (Fraction(15, 16), Fraction(16, 16)),
            ]
        else:
            cylinders = [(Fraction(d, 10), Fraction(d + 1, 10)) for d in range(10)] + [
                (Fraction(0, 100), Fraction(1, 100)),
                (Fraction(1, 100), Fraction(2, 100)),
                (Fraction(55, 100), Fraction(56, 100)),
                (Fraction(76, 100), Fraction(77, 100)),
                (Fraction(99, 100), Fraction(100, 100)),
            ]

        for m in (1, 2, 3, 4):
            eps_m = Fraction(1, (b - 1) * (b ** (m + 1)))
            a_m = {
                n
                for n in range(n_max)
                if n + 1 >= m + 1 and all((pos not in ext_u) for pos in range(n + 1 - m, n + 1 + m + 1))
            }
            for n in a_m:
                t_lo, t_hi = t_orb[n]
                require(0 <= t_lo <= t_hi < eps_m, f"circular proximity failed at b={b}, m={m}, n={n}")

            for u_iv, v_iv in cylinders:
                if v_iv - u_iv <= 2 * eps_m:
                    skipped_thin_cylinders += 1
                    continue
                u_in = u_iv + eps_m
                v_in = v_iv - eps_m
                require(0 < u_in < v_in < 1, "shrunk interval must lie strictly inside (0, 1)")

                p_full_hits = 0
                r_full_hits = 0
                p_shrunk_am_hits = 0
                r_shrunk_am_hits = 0
                for n in range(n_max):
                    p_in_full = certified_mem(p_orb[n], u_iv, v_iv, f"P full b={b} n={n}")
                    r_in_full = certified_mem(r_orb[n], u_iv, v_iv, f"R full b={b} n={n}")
                    if p_in_full:
                        p_full_hits += 1
                    if r_in_full:
                        r_full_hits += 1
                    if n in a_m:
                        p_in_sh = certified_mem(p_orb[n], u_in, v_in, f"P sh b={b} m={m} n={n}")
                        r_in_sh = certified_mem(r_orb[n], u_in, v_in, f"R sh b={b} m={m} n={n}")
                        if p_in_sh:
                            require(r_in_full, f"P->R pointwise inclusion failed at b={b}, m={m}, n={n}")
                            p_shrunk_am_hits += 1
                        if r_in_sh:
                            require(p_in_full, f"R->P pointwise inclusion failed at b={b}, m={m}, n={n}")
                            r_shrunk_am_hits += 1

                    # Check EVERY prefix N_0 = n + 1 in 1..300 in BOTH directions:
                    require(
                        r_full_hits >= p_shrunk_am_hits,
                        f"P->R prefix count inequality failed at b={b}, m={m}, N={n+1}",
                    )
                    require(
                        p_full_hits >= r_shrunk_am_hits,
                        f"R->P prefix count inequality failed at b={b}, m={m}, N={n+1}",
                    )

    # At b=3, m=1, 2*eps_1 = 2*(1/(2*9)) = 1/9 equals the width of the 9 two-digit ternary cylinders (all others have width > 2*eps_m):
    require(skipped_thin_cylinders == 9, f"expected 9 skipped width==2*eps_1 ternary L=2 cylinders, got {skipped_thin_cylinders}")

    # Synthetic cut-at-zero wrap-around witness showing that omitting either endpoint margin CAN send points outside [u, v):
    # On decimal first/last cylinders I_0 = [0, 1/10) and I_9 = [9/10, 1) with 0 < eta = 1/2000 < eps_1(10) = 1/900:
    eta_demo = Fraction(1, 2000)
    require(0 < eta_demo < Fraction(1, 900), "eta_demo must lie in (0, eps_1(10))")
    r_near_one = Fraction(3999, 4000)  # in I_9 = [9/10, 1), NOT in [9/10 + eps_1, 1 - eps_1)
    p_wrapped = frac_part(r_near_one + eta_demo)  # wraps across 1 equiv 0 to 1/4000 in I_0!
    require(
        Fraction(9, 10) <= r_near_one < 1 and Fraction(0, 1) <= p_wrapped < Fraction(1, 10),
        "cut-at-1 wrap-around witness",
    )
    p_near_zero = Fraction(1, 4000)  # in I_0 = [0, 1/10), NOT in [eps_1, 1/10 - eps_1)
    r_wrapped = frac_part(p_near_zero - eta_demo)  # wraps across 0 to 3999/4000 in I_9!
    require(
        Fraction(0, 1) <= p_near_zero < Fraction(1, 10) and Fraction(9, 10) <= r_wrapped < 1,
        "cut-at-0 wrap-around witness",
    )

    print(
        "Verified circular proximity 0 <= {b^n T_b} < b^{-(m+1)}/(b-1) on A_m(b) and BOTH all-prefix transfer "
        "inequalities (P_b -> R_b and R_b -> P_b) across every prefix 1 <= N <= 300, m in {1,2,3,4}, b in {3,4,10} "
        "on tested L=1,2 cylinders with width > 2*eps_m (9 ternary L=2 cylinders skipped at m=1 where width = 2*eps_1 = 1/9)."
    )
    print(
        "Synthetic cut-at-zero wrap-around witness confirmed: r = 3999/4000 in I_9 with eta = 1/2000 < 1/900 wraps "
        "frac(r + eta) = 1/4000 into I_0 (and inversely p = 1/4000 in I_0 wraps to 3999/4000 in I_9)."
    )


def check_4_shortened_binary_blocks() -> None:
    print("\n=== CHECK 4: Shortened binary block pairs (T_{2,alpha}, R_{2,alpha}) for 0 < alpha < log 2 ===")
    log2_lo, log2_hi = log_certified_interval(2)
    _, log5_hi = log_certified_interval(5)
    # Uniform p = 5 positivity witness in (4.4): log 5 < 2 forces alpha * log_2(5) < 2 for all 0 < alpha < log 2,
    # hence ell_alpha(5) in {0, 1}, B_2(5) = 6, e_2(5) = 10, omitted p=5 value in {6, 2}, contribution >= 2 * 2^-10 = 1/512:
    b5_full, k5_full = block_value_mod(5, 2)
    require(
        log5_hi < 2
        and (b5_full, k5_full) == (6, 3)
        and Fraction(b5_full, 1 << 10) == Fraction(3, 512)
        and Fraction(b5_full % (1 << (k5_full - 1)), 1 << 10) == Fraction(1, 512),
        "uniform p=5 strictness witness setup",
    )
    primes_120 = primes_up_to(120)
    primes_560 = primes_up_to(560)

    p2_120 = sum((Fraction(1, p * (1 << p)) for p in primes_120), Fraction(0))
    t2_full_120 = sum(
        (Fraction(block_value_mod(p, 2)[0], 1 << (p + 2 * block_value_mod(p, 2)[1] - 1)) for p in primes_120),
        Fraction(0),
    )
    r2_full_120 = p2_120 - t2_full_120

    for a_num, a_den in ((1, 3), (1, 2), (2, 3)):
        alpha = Fraction(a_num, a_den)
        require(0 < alpha < log2_lo, f"alpha={alpha} must be strictly below log 2")

        t_alpha_120 = Fraction(0)
        r_alpha_formula = Fraction(0)
        diff_middle_formula = Fraction(0)
        inactive_primes: list[int] = []

        for p in primes_120:
            b_full, k = block_value_mod(p, 2)
            e_full = p + 2 * k - 1
            b_sh, k_chk, ell = shortened_binary_block(p, a_num, a_den)
            require(k == k_chk and ell < k, f"must have ell_alpha(p) < k_2(p) for alpha < log 2 at p={p}")
            if ell == 0:
                inactive_primes.append(p)
                r_alpha_formula += Fraction(1, p * (1 << p))
                if p >= 3:
                    diff_middle_formula += Fraction(b_full, 1 << e_full)
            else:
                e_sh = p + k + ell - 1
                t_alpha_120 += Fraction(b_sh, 1 << e_sh)
                rem = (1 << (k - 1 + ell)) % p
                require(1 <= rem <= p - 1, "odd prime shortened remainder must lie in [1, p-1]")
                r_alpha_formula += Fraction(rem, p * (1 << e_sh))
                s_drop = k - ell
                require(b_sh == (b_full >> s_drop), "shortened block must be top ell bits of full block")
                mid_bits = b_full % (1 << s_drop)
                diff_middle_formula += Fraction(mid_bits, 1 << e_full)

        _, _, ell5 = shortened_binary_block(5, a_num, a_den)
        p5_contrib = Fraction(6, 1 << 10) if ell5 == 0 else Fraction(6 % (1 << (3 - ell5)), 1 << 10)
        require(
            ell5 in (0, 1) and p5_contrib >= Fraction(1, 512),
            f"p=5 witness contribution below 1/512 at alpha={alpha}",
        )
        r_alpha_120 = p2_120 - t_alpha_120
        require(r_alpha_120 == r_alpha_formula, f"R_{{2,alpha}} decomposition failed at alpha={alpha}")
        require(
            r_alpha_120 - r2_full_120 == t2_full_120 - t_alpha_120 == diff_middle_formula >= p5_contrib >= Fraction(1, 512),
            f"R_{{2,alpha}} - R_2 >= 1/512 lower bound failed at alpha={alpha}",
        )

        # Carry isolation (< 1/3 < 1/2) on 1..300 and two-way all-prefix cylinder transfer on 1..300:
        p_orb, r_orb, t_orb = certified_orbit_enclosures(2, 300, primes_560[:75], shortened_alpha=(a_num, a_den))
        ext_u_alpha: set[int] = set()
        raw_u_alpha: set[int] = set()
        for p in primes_560:
            _, k, ell = shortened_binary_block(p, a_num, a_den)
            if ell >= 1:
                for pos in range(p + k, p + k + ell):
                    raw_u_alpha.add(pos)
                for pos in range(p + k - 1, p + k + ell):
                    ext_u_alpha.add(pos)

        # Check carry isolation at every uncovered site 1 <= i <= 300 (n = i - 1):
        carry_into_buffer_count = 0
        for i in range(1, 301):
            t_lo, t_hi = t_orb[i - 1]
            if i not in ext_u_alpha:
                require(0 <= t_lo <= t_hi < Fraction(1, 3), f"binary carry margin < 1/3 failed at alpha={alpha}, i={i}")
            elif i not in raw_u_alpha:
                # Left-buffer site a_2(p) - 1 outside raw blocks: check if any carries set d_i = 1
                if t_lo >= Fraction(1, 2):
                    carry_into_buffer_count += 1

        if (a_num, a_den) == (1, 2):
            # All-ones shortened blocks occur (unlike full-length k>=2 blocks <= 2^k - 2) and make the
            # 1-place left buffer sharp: p=71, 73 have k=7, ell=3, B=7='111' on [78,80] and [80,82],
            # carrying into i=77=a_2(71)-1 outside all raw blocks (e_{2,1/2}(67)=76 < 77 < 78).
            b71, k71, ell71 = shortened_binary_block(71, 1, 2)
            b73, k73, ell73 = shortened_binary_block(73, 1, 2)
            require(
                (b71, k71, ell71) == (7, 7, 3)
                and (b73, k73, ell73) == (7, 7, 3)
                and 77 not in raw_u_alpha
                and 77 in ext_u_alpha
                and Fraction(1, 2) < Fraction(35, 64) <= t_orb[76][0] <= t_orb[76][1] < 1,
                "alpha=1/2 twin-prime (71,73) all-ones buffer carry witness at i=77",
            )

        # Check circular proximity (< (1/3)*2^{-m} < 2^{-(m+1)}) for m in {1, 2, 3} and two-way transfer on L=1,2 words:
        for m_chk in (1, 2, 3):
            eps_chk = Fraction(1, 1 << (m_chk + 1))
            for n in range(300):
                if n + 1 >= m_chk + 1 and all(
                    (pos not in ext_u_alpha) for pos in range(n + 1 - m_chk, n + 1 + m_chk + 1)
                ):
                    require(
                        0 <= t_orb[n][0] <= t_orb[n][1] < Fraction(1, 3 * (1 << m_chk)) < eps_chk,
                        "binary shortened circular proximity",
                    )

        m3 = 3
        eps_3 = Fraction(1, 1 << (m3 + 1))  # 1/16 < 1/8
        a_m3 = {
            n
            for n in range(300)
            if n + 1 >= m3 + 1 and all((pos not in ext_u_alpha) for pos in range(n + 1 - m3, n + 1 + m3 + 1))
        }
        for length_bits in (1, 2):
            denom = 1 << length_bits
            for w_val in range(denom):
                u_iv, v_iv = Fraction(w_val, denom), Fraction(w_val + 1, denom)
                u_in, v_in = u_iv + eps_3, v_iv - eps_3
                p_hits = r_hits = p_sh = r_sh = 0
                for n in range(300):
                    pf = certified_mem(p_orb[n], u_iv, v_iv, "bin P full")
                    rf = certified_mem(r_orb[n], u_iv, v_iv, "bin R full")
                    p_hits += int(pf)
                    r_hits += int(rf)
                    if n in a_m3:
                        ps = certified_mem(p_orb[n], u_in, v_in, "bin P sh")
                        rs = certified_mem(r_orb[n], u_in, v_in, "bin R sh")
                        if ps:
                            require(rf, "bin P->R_alpha inclusion")
                            p_sh += 1
                        if rs:
                            require(pf, "bin R_alpha->P inclusion")
                            r_sh += 1
                    require(r_hits >= p_sh and p_hits >= r_sh, "bin all-prefix transfer")

        uncov_300 = 300 - len([pos for pos in ext_u_alpha if 1 <= pos <= 300])
        delta_lo = 1 - alpha / log2_lo
        delta_hi = 1 - alpha / log2_hi
        lo_9 = (delta_lo * (10**9)).numerator // (delta_lo * (10**9)).denominator
        hi_9 = (delta_hi * (10**9)).numerator // (delta_hi * (10**9)).denominator + 1
        print(
            f"  alpha = {a_num}/{a_den}: inactive primes (ell=0) = {inactive_primes}; "
            f"R_{{2,alpha,<=120}} - R_{{2,<=120}} >= 1/512 (p=5 term {p5_contrib}); "
            f"uncovered in 1..300 = {uncov_300}/300 (diag buffer t_lo>=1/2: {carry_into_buffer_count}); "
            f"m=3 transfer verified; delta_{{2,alpha}} in ({lo_9}/10^9, {hi_9}/10^9)."
        )


def check_5_negative_controls() -> None:
    print("\n=== CHECK 5: Negative controls (digit-selected starts & carry-free adversarial sum) ===")
    # 5a. Digit-selected starts on exact cyclic de Bruijn orbits (b = 2 order 4, period 16; b = 3 order 3, period 27)
    for b, order in ((2, 4), (3, 3)):
        seq = de_bruijn_sequence(b, order)
        period = len(seq)
        # Periodic rational x_dB = sum_{r>=1} d_r b^{-r} = (val_b(seq)) / (b^period - 1)
        val_seq = 0
        for d in seq:
            val_seq = val_seq * b + d
        x_db = Fraction(val_seq, (b**period) - 1)

        n_tot = 4 * period  # 4 full periods
        orbits = [frac_part(x_db * (b**n)) for n in range(n_tot + 2)]
        digits = [int((orbits[n] * b).numerator // (orbits[n] * b).denominator) for n in range(n_tot + 2)]
        require(digits[:period] == seq, "de Bruijn rational digit expansion mismatch")

        # Full orbit is exactly uniform on all length-1 and length-2 cylinders:
        for d in range(b):
            cnt_d = sum(1 for n in range(n_tot) if Fraction(d, b) <= orbits[n] < Fraction(d + 1, b))
            require(Fraction(cnt_d, n_tot) == Fraction(1, b), "full orbit 1-uniformity")

        # Control A_dig = {n : d_{n+1}(x) = 0}:
        a_dig = {n for n in range(n_tot + 1) if digits[n] == 0}
        a_dig_n = [n for n in range(n_tot) if n in a_dig]
        b_dig = sum(1 for n in range(n_tot) if (n in a_dig) != ((n + 1) in a_dig))
        require(Fraction(len(a_dig_n), n_tot) == Fraction(1, b), "A_dig density 1/b")
        require(
            Fraction(b_dig, n_tot) == Fraction(2 * (b - 1), b * b),
            f"A_dig boundary ratio must equal 2(b-1)/b^2 at b={b}",
        )
        # Restricted measure puts mass 1 on [0, 1/b) and 0 on [1/b, 1), failing Lebesgue AND T_b-invariance:
        res_0 = sum(1 for n in a_dig_n if orbits[n] < Fraction(1, b))
        push_0 = sum(1 for n in a_dig_n if orbits[n + 1] < Fraction(1, b))
        require(res_0 == len(a_dig_n), "restricted measure must concentrate 100% on [0, 1/b)")
        require(
            Fraction(push_0, len(a_dig_n)) == Fraction(1, b),
            "T_b-pushforward of restricted measure must return to 1/b on [0, 1/b) (not T_b-invariant!)",
        )

        # Strictly isolated starts A_iso = {n : d_{n+1}(x) = 0 and d_{n+2}(x) = 1}:
        a_iso = {n for n in range(n_tot + 1) if digits[n] == 0 and digits[n + 1] == 1}
        require(all(((n + 1) not in a_iso) for n in a_iso), "A_iso must contain no adjacent integers")
        a_iso_n = [n for n in range(n_tot) if n in a_iso]
        b_iso = sum(1 for n in range(n_tot) if (n in a_iso) != ((n + 1) in a_iso))
        require(Fraction(len(a_iso_n), n_tot) == Fraction(1, b * b), "A_iso density 1/b^2")
        require(Fraction(b_iso, n_tot) == Fraction(2, b * b), "A_iso boundary ratio 2/b^2")
        require(
            all(Fraction(1, b * b) <= orbits[n] < Fraction(2, b * b) for n in a_iso_n),
            "A_iso restricted measure trapped inside I_{01} = [1/b^2, 2/b^2)",
        )
        print(
            f"  Digit-selected negative control (b={b}, N={n_tot}): "
            f"|A_dig|/N = 1/{b}, B_N(A_dig)/N = {2*(b-1)}/{b*b} != o(1), "
            f"mu_{{N,A_dig}}([0,1/{b})) = 1 != 1/{b} (T_b-pushforward = 1/{b}); "
            f"isolated A_iso has B_N/N = 2/{b*b} and support in [1/{b*b}, 2/{b*b})."
        )

    # 5b. Carry-free adversarial translation y = x + z in base 10 (order-2 de Bruijn period 100):
    seq10 = de_bruijn_sequence(10, 2)
    require(len(seq10) == 100, "decimal order-2 de Bruijn length 100")
    val_x10 = 0
    val_z10 = 0
    for d in seq10:
        val_x10 = val_x10 * 10 + d
        c = 1 if d == 0 else 0
        val_z10 = val_z10 * 10 + c
    x10 = Fraction(val_x10, (10**100) - 1)
    z10 = Fraction(val_z10, (10**100) - 1)
    y10 = x10 + z10

    z_small_hits = 0
    y_zero_digit_hits = 0
    for n in range(100):
        zn = frac_part(z10 * (10**n))
        yn = frac_part(y10 * (10**n))
        if zn <= Fraction(1, 90):
            z_small_hits += 1
        if yn < Fraction(1, 10):
            y_zero_digit_hits += 1
    # Supremum lower bound on D_100(z10; 10) from testing [0, 1/90 + eta) as eta -> 0+ (yielding 9/10 - 1/90 = 8/9),
    # and concrete single-interval excess at eta = 1/10^6 (yielding 8/9 - 1/10^6 > delta_10):
    disc_z_sup_lb = Fraction(z_small_hits, 100) - Fraction(1, 90)
    disc_z_concrete = disc_z_sup_lb - Fraction(1, 10**6)
    require(
        Fraction(z_small_hits, 100) == Fraction(9, 10)
        and disc_z_sup_lb == Fraction(8, 9)
        and disc_z_concrete > Fraction(565705519, 10**9)
        and y_zero_digit_hits == 0,
        "carry-free adversarial decimal sum control",
    )
    print(
        "  Carry-free adversarial periodic control (b=10, N=100): x is 2-uniform, "
        "{10^n z} <= 1/90 on 9/10 of starts (supremum excess 8/9 > delta_10 as eta -> 0+), "
        "yet y = x + z has ZERO occurrences of digit 0 (f_100(y; 0) = 0)!"
    )


def check_6_thresholds_and_logarithm_separation() -> None:
    print("\n=== CHECK 6: Rational transfer constants & finite partial-sum split of ln 2 ===")
    log2_lo, log2_hi = log_certified_interval(2)
    log3_lo, log3_hi = log_certified_interval(3)
    log10_lo, log10_hi = log_certified_interval(10)

    require(
        Fraction(693147180, 10**9) < log2_lo < log2_hi < Fraction(693147181, 10**9) and log2_hi < 1,
        "log(2) nine-digit bracket",
    )
    d2 = Fraction(0)  # max(0, 1 - 1/log 2) = 0 since 1/log 2 > 1
    d3_lo, d3_hi = 1 - Fraction(1, log3_lo), 1 - Fraction(1, log3_hi)
    d10_lo, d10_hi = 1 - Fraction(1, log10_lo), 1 - Fraction(1, log10_hi)
    require(
        Fraction(89760773, 10**9) < d3_lo < d3_hi < Fraction(89760774, 10**9),
        "delta_3 nine-digit bracket",
    )
    require(
        Fraction(910239226, 10**9) < 1 - d3_hi < 1 - d3_lo < Fraction(910239227, 10**9),
        "1 - delta_3 nine-digit bracket",
    )
    require(
        Fraction(565705518, 10**9) < d10_lo < d10_hi < Fraction(565705519, 10**9),
        "delta_10 nine-digit bracket",
    )
    require(
        Fraction(434294481, 10**9) < 1 - d10_hi < 1 - d10_lo < Fraction(434294482, 10**9),
        "1 - delta_10 nine-digit bracket",
    )
    # Guaranteed discrepancy bound b^-L - (1 - delta_b) with 1 - delta_b = min(1, 1/log b) is strictly negative even at L = 1:
    require(
        Fraction(1, 2) < 1 - d2 == 1 < Fraction(1, log2_hi)
        and Fraction(1, 3) < 1 - d3_hi
        and Fraction(1, 10) < 1 - d10_hi,
        "1/b < min(1, 1/log b) = 1 - delta_b",
    )

    # Explicit partial-sum separation of ln 2 through n <= 120:
    ln2_120 = sum((Fraction(1, n * (1 << n)) for n in range(1, 121)), Fraction(0))
    primes_120 = set(primes_up_to(120))
    p2_120 = sum((Fraction(1, p * (1 << p)) for p in sorted(primes_120)), Fraction(0))
    comp_120 = sum(
        (Fraction(1, n * (1 << n)) for n in range(4, 121) if n not in primes_120),
        Fraction(0),
    )
    require(ln2_120 == Fraction(1, 2) + p2_120 + comp_120, "ln 2 = 1/2 + P_2 + K_2^comp partial sum")

    # Composite extended blocks [n + k_2(n) - 1, n + 2 k_2(n) - 1] for 4 <= n <= 120 composite cover 100% of [6, 120]:
    comp_ext_u: set[int] = set()
    for n in range(4, 121):
        if n in primes_120:
            continue
        k = base_length(n, 2)
        for pos in range(n + k - 1, n + 2 * k):
            comp_ext_u.add(pos)
    uncov_comp_6_120 = [pos for pos in range(6, 121) if pos not in comp_ext_u]
    require(uncov_comp_6_120 == [], "composite extended blocks must leave zero gaps on [6, 120]")

    print(
        "Decimal (b=10): delta_10 in (565705518/10^9, 565705519/10^9), "
        "1 - delta_10 = 1/log(10) in (434294481/10^9, 434294482/10^9) > 1/10."
    )
    print(
        "Ternary (b= 3): delta_3  in (89760773/10^9, 89760774/10^9), "
        "1 - delta_3  = 1/log(3)  in (910239226/10^9, 910239227/10^9) > 1/3."
    )
    print(
        "Binary  (b= 2): log(2) in (693147180/10^9, 693147181/10^9), "
        "delta_2 = 0, 1 - delta_2 = min(1, 1/log(2)) = 1 > 1/2."
    )
    print(
        "Finite ln 2 split confirmed: sum_{n<=120} 1/(n 2^n) = 1/2 + P_{2,<=120} + K_{2,<=120}^comp, "
        "and nominal composite extended blocks [n+k_2(n)-1, n+2k_2(n)-1] cover 100% of places 6..120 (0 uncovered gaps)."
    )


def main() -> int:
    check_1_remainder_decomposition()
    check_2_uncovered_runs_trimming_and_boundaries()
    check_3_circular_proximity_and_two_way_transfer()
    check_4_shortened_binary_blocks()
    check_5_negative_controls()
    check_6_thresholds_and_logarithm_separation()
    print("\nALL PHASE 79 PACKAGE C CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
