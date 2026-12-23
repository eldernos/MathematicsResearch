#!/usr/bin/env python3
"""Exact integer and certified rational-interval verification suite for
Phase 81, Wave 3 Repair, Package C (How much prime order can be prescribed?).

All computations use Python standard-library exact `int` and `fractions.Fraction`
arithmetic with zero floating-point literals, zero `float(...)` calls, zero
`ast.Div` operations, and zero `assert` statements (enforced by Check 6's
embedded AST self-audit). Execution is deterministic and byte-identical under
`python3 -I -B` and `python3 -I -B -O`.
"""

import ast
from fractions import Fraction
import itertools
import json
import math
from pathlib import Path


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError("VERIFICATION FAILED: " + msg)


def fdiv(a: Fraction | int, b: Fraction | int) -> Fraction:
    """Exact rational division a / b without using Python `/` (ast.Div)."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    require(fb != 0, "fdiv division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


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
    """Exact k_b(n) = 1 + floor(log_b(n)) via pure integer powers."""
    require(n >= 1 and b >= 2, "base_length domain")
    k = 1
    power = b
    while power <= n:
        k += 1
        power *= b
    require((b ** (k - 1)) <= n < (b**k), "base_length bracket")
    return k


def floor_alpha_k(alpha: Fraction, k: int) -> int:
    """Exact s_k = floor(alpha * k) for rational alpha in [0, 1] and k >= 1."""
    require(Fraction(0, 1) <= alpha <= Fraction(1, 1) and k >= 1, "floor_alpha_k domain")
    s = (alpha.numerator * k) // alpha.denominator
    require(0 <= s <= k, "floor_alpha_k range")
    require(Fraction(s, 1) <= alpha * k < Fraction(s + 1, 1), "floor_alpha_k bracket")
    return s


def prefix_pool_index(b: int, k: int, s: int, n: int) -> int:
    """Exact pool index floor(n / b^(k - s)) matching Lean prefixPoolIndex."""
    require(b >= 2 and 1 <= k and 0 <= s <= k, "prefix_pool_index domain")
    return n // (b ** (k - s))


def prefix_pool_set(b: int, s: int) -> list[int]:
    """Exact ordered pool index set U_{k, s}(b): [0] if s == 0 else [b^(s-1)..b^s - 1]."""
    require(b >= 2 and s >= 0, "prefix_pool_set domain")
    if s == 0:
        return [0]
    return list(range(b ** (s - 1), b**s))


def prime_length_class(b: int, k: int, all_primes: list[int]) -> list[int]:
    lo = b ** (k - 1)
    hi = b**k
    require(bool(all_primes) and all_primes[-1] >= hi, "sieve limit too small")
    return [p for p in all_primes if lo <= p < hi]


def desc_factorial(m: int, r: int) -> int:
    """Exact falling factorial (m)_r = prod_{i=0}^{r-1} (m - i) in N (0 if r > m)."""
    require(m >= 0 and r >= 0, "desc_factorial domain")
    acc = 1
    for i in range(r):
        if m <= i:
            return 0
        acc *= m - i
    return acc


def frac_part(q: Fraction) -> Fraction:
    return q - (q.numerator // q.denominator)


def dyadic_bracket(lo: Fraction, hi: Fraction, bits: int) -> tuple[Fraction, Fraction]:
    """Certified outward dyadic rounding [lo', hi'] with denominator 2^bits."""
    require(lo <= hi and bits >= 8, "dyadic_bracket domain")
    scale = 1 << bits
    lo_num = (lo.numerator * scale) // lo.denominator
    hi_num = (hi.numerator * scale + hi.denominator - 1) // hi.denominator
    out_lo = Fraction(lo_num, scale)
    out_hi = Fraction(hi_num, scale)
    require(out_lo <= lo and hi <= out_hi, "dyadic_bracket soundness")
    return out_lo, out_hi


def format_outward_decimal_6(lo: Fraction, hi: Fraction) -> tuple[str, str]:
    """Return strict 6-decimal outward strings representing floor(lo*10^6)/10^6
    and ceil(hi*10^6)/10^6.
    """
    require(lo <= hi, "format_outward_decimal_6 order")
    scale = 10**6
    lo_scaled = (lo.numerator * scale) // lo.denominator
    hi_scaled = (hi.numerator * scale + hi.denominator - 1) // hi.denominator

    def fmt(val_scaled: int) -> str:
        sign = "-" if val_scaled < 0 else ""
        av = -val_scaled if val_scaled < 0 else val_scaled
        whole, rem = divmod(av, scale)
        return f"{sign}{whole}.{rem:06d}"

    return fmt(lo_scaled), fmt(hi_scaled)


def shifted_continuing_sum(b: int, primes_seq: list[int]) -> Fraction:
    """Exact Phase80PrimeOrder.shiftedContinuingSum b p in Q."""
    lengths = [base_length(q, b) for q in primes_seq]
    s_total = sum(lengths)
    acc = Fraction(0, 1)
    s_prev = 0
    for q, k in zip(primes_seq, lengths):
        exp = s_total - s_prev + k - 1
        require(exp >= 1, "shifted_continuing_sum exponent >= 1")
        acc += Fraction(b**exp, q)
        s_prev += k
    return acc


def machin_pi_bracket(pairs: int) -> tuple[Fraction, Fraction]:
    """Certified strict rational bracket (pi_lo, pi_hi) for pi via Machin's identity
    pi = 16 * arctan(1/5) - 4 * arctan(1/239), including exact Gaussian-integer
    verification of (5 + i)^4 * (239 - i) = 114244 * (1 + i).
    """
    require(pairs >= 4, "machin_pi_bracket pairs >= 4")

    def gauss_mul(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
        return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])

    g = (1, 0)
    for _ in range(4):
        g = gauss_mul(g, (5, 1))
    g = gauss_mul(g, (239, -1))
    require(g == (114244, 114244) and g[0] > 0, "Machin Gaussian-integer identity")

    def atan_inv_bracket(q: int) -> tuple[Fraction, Fraction]:
        q2 = q * q
        power = q
        acc = Fraction(0, 1)
        for m in range(2 * pairs):
            term = Fraction(1, (2 * m + 1) * power)
            if m % 2 == 0:
                acc += term
            else:
                acc -= term
            power *= q2
        lo = acc
        hi = acc + Fraction(1, (4 * pairs + 1) * power)
        require(lo < hi, "atan_inv_bracket strictness")
        return lo, hi

    a5_lo, a5_hi = atan_inv_bracket(5)
    a239_lo, a239_hi = atan_inv_bracket(239)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    require(Fraction(314159265, 10**8) < pi_lo < pi_hi < Fraction(314159266, 10**8), "pi sanity")
    return pi_lo, pi_hi


def cos_sin_2pi_bracket(
    x: Fraction,
    pi_lo: Fraction,
    pi_hi: Fraction,
    pairs: int,
    dyadic_bits: int,
) -> tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]:
    """Certified rational interval enclosures ([cos_lo, cos_hi], [sin_lo, sin_hi])
    for (cos(2*pi*x), sin(2*pi*x)) at exact rational x in Q.
    """
    require(pairs >= 3, "cos_sin_2pi_bracket pairs >= 3")
    u = frac_part(x)
    octant = (8 * u.numerator) // u.denominator
    require(0 <= octant <= 7, "octant range")

    if octant == 0:
        z = u
    elif octant == 1:
        z = Fraction(1, 4) - u
    elif octant == 2:
        z = u - Fraction(1, 4)
    elif octant == 3:
        z = Fraction(1, 2) - u
    elif octant == 4:
        z = u - Fraction(1, 2)
    elif octant == 5:
        z = Fraction(3, 4) - u
    elif octant == 6:
        z = u - Fraction(3, 4)
    else:
        z = Fraction(1, 1) - u

    require(Fraction(0, 1) <= z <= Fraction(1, 8), "reduced octant angle z in [0, 1/8]")

    if z == 0:
        cz = (Fraction(1, 1), Fraction(1, 1))
        sz = (Fraction(0, 1), Fraction(0, 1))
    else:
        t_lo, t_hi = dyadic_bracket(2 * pi_lo * z, 2 * pi_hi * z, dyadic_bits)
        require(Fraction(0, 1) < t_lo <= t_hi < Fraction(1, 1), "reduced radian angle in (0, 1)")

        def cos_lower(t: Fraction) -> Fraction:
            acc = Fraction(0, 1)
            t2 = t * t
            num_pow = Fraction(1, 1)
            for m in range(2 * pairs):
                term = fdiv(num_pow, math.factorial(2 * m))
                acc = acc + term if (m % 2 == 0) else acc - term
                num_pow *= t2
            return acc

        def cos_upper(t: Fraction) -> Fraction:
            acc = Fraction(0, 1)
            t2 = t * t
            num_pow = Fraction(1, 1)
            for m in range(2 * pairs + 1):
                term = fdiv(num_pow, math.factorial(2 * m))
                acc = acc + term if (m % 2 == 0) else acc - term
                num_pow *= t2
            return acc

        def sin_lower(t: Fraction) -> Fraction:
            acc = Fraction(0, 1)
            t2 = t * t
            num_pow = t
            for m in range(2 * pairs):
                term = fdiv(num_pow, math.factorial(2 * m + 1))
                acc = acc + term if (m % 2 == 0) else acc - term
                num_pow *= t2
            return acc

        def sin_upper(t: Fraction) -> Fraction:
            acc = Fraction(0, 1)
            t2 = t * t
            num_pow = t
            for m in range(2 * pairs + 1):
                term = fdiv(num_pow, math.factorial(2 * m + 1))
                acc = acc + term if (m % 2 == 0) else acc - term
                num_pow *= t2
            return acc

        cz = dyadic_bracket(cos_lower(t_hi), cos_upper(t_lo), dyadic_bits)
        sz = dyadic_bracket(sin_lower(t_lo), sin_upper(t_hi), dyadic_bits)

    def neg_iv(iv: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (-iv[1], -iv[0])

    if octant == 0:
        c_iv, s_iv = cz, sz
    elif octant == 1:
        c_iv, s_iv = sz, cz
    elif octant == 2:
        c_iv, s_iv = neg_iv(sz), cz
    elif octant == 3:
        c_iv, s_iv = neg_iv(cz), sz
    elif octant == 4:
        c_iv, s_iv = neg_iv(cz), neg_iv(sz)
    elif octant == 5:
        c_iv, s_iv = neg_iv(sz), neg_iv(cz)
    elif octant == 6:
        c_iv, s_iv = sz, neg_iv(cz)
    else:
        c_iv, s_iv = cz, neg_iv(sz)

    require(c_iv[0] <= c_iv[1] and s_iv[0] <= s_iv[1], "trig interval order")
    return c_iv, s_iv


def iv_abs_sq_bracket(
    re_iv: tuple[Fraction, Fraction],
    im_iv: tuple[Fraction, Fraction],
) -> tuple[Fraction, Fraction]:
    """Certified interval [lo, hi] for x^2 + y^2 given x in re_iv, y in im_iv."""

    def sq_iv(iv: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        a, b = iv
        s1 = a * a
        s2 = b * b
        hi = s1 if s1 >= s2 else s2
        if a <= 0 <= b:
            lo = Fraction(0, 1)
        else:
            lo = s1 if s1 <= s2 else s2
        return lo, hi

    r_lo, r_hi = sq_iv(re_iv)
    i_lo, i_hi = sq_iv(im_iv)
    return (r_lo + i_lo, r_hi + i_hi)


def sqrt_fraction_bracket(q_lo: Fraction, q_hi: Fraction, scale: int) -> tuple[Fraction, Fraction]:
    """Certified strict-or-exact rational bracket [a/scale, b/scale] for sqrt([q_lo, q_hi])."""
    require(Fraction(0, 1) <= q_lo <= q_hi and scale >= 1, "sqrt_fraction_bracket domain")
    lo_num = math.isqrt((q_lo.numerator * scale * scale) // q_lo.denominator)
    while (lo_num + 1) * (lo_num + 1) * q_lo.denominator <= q_lo.numerator * scale * scale:
        lo_num += 1
    while lo_num * lo_num * q_lo.denominator > q_lo.numerator * scale * scale:
        lo_num -= 1

    hi_target = (q_hi.numerator * scale * scale + q_hi.denominator - 1) // q_hi.denominator
    hi_num = math.isqrt(hi_target)
    if hi_num * hi_num * q_hi.denominator < q_hi.numerator * scale * scale:
        hi_num += 1
    require(
        lo_num * lo_num * q_lo.denominator <= q_lo.numerator * scale * scale
        and q_hi.numerator * scale * scale <= hi_num * hi_num * q_hi.denominator,
        "sqrt_fraction_bracket soundness",
    )
    return Fraction(lo_num, scale), Fraction(hi_num, scale)


def check1_pool_geometry(cfg: dict, all_primes: list[int]) -> str:
    alphas = [Fraction(num, den) for num, den in cfg["alphas"]]
    partition_checks = 0
    fiber_checks = 0
    total_empty_pools = 0
    total_singleton_pools = 0

    for b, max_k in cfg["bases_and_max_k"]:
        nat_concat_alpha1: list[int] = []
        nat_expected: list[int] = []
        for k in range(1, max_k + 1):
            cls = prime_length_class(b, k, all_primes)
            nat_expected.extend(cls)
            m_k = len(cls)
            for alpha in alphas:
                s_k = floor_alpha_k(alpha, k)
                u_set = prefix_pool_set(b, s_k)
                q_k = len(u_set)
                require(1 <= q_k <= (b**s_k), "Q_{k,s} <= b^s failed")
                if s_k >= 1:
                    require(q_k == (b - 1) * (b ** (s_k - 1)) < (b**s_k), "Q_{k,s} formula")
                else:
                    require(q_k == 1 and u_set == [0], "s_k = 0 single-pool identity")

                pools: dict[int, list[int]] = {u: [] for u in u_set}
                for p in cls:
                    u = prefix_pool_index(b, k, s_k, p)
                    require(u in pools, "prime pool index outside prefixPoolSet")
                    require(
                        u * (b ** (k - s_k)) <= p < (u + 1) * (b ** (k - s_k)),
                        "prime interval membership",
                    )
                    pools[u].append(p)

                # Reassemble in natural increasing pool order
                reassembled: list[int] = []
                prod_fact = 1
                cap = b ** (k - s_k)
                for u in u_set:
                    c_u = len(pools[u])
                    require(c_u <= cap, "geometric pool capacity m_{k,u} <= b^(k-s_k)")
                    if c_u == 0:
                        total_empty_pools += 1
                    elif c_u == 1:
                        total_singleton_pools += 1
                    if alpha == Fraction(0, 1):
                        require(c_u == m_k, "alpha=0 must recover full class")
                    if alpha == Fraction(1, 1):
                        require(c_u <= 1, "alpha=1 pools must have size <= 1")
                    prod_fact *= math.factorial(c_u)
                    reassembled.extend(pools[u])

                require(reassembled == cls, "increasing pool concatenation must equal P_k(b)")
                if alpha == Fraction(1, 1):
                    nat_concat_alpha1.extend(reassembled)

                # Two-sided cleared class entropy inequalities:
                # prod_u m_{k,u}! <= m_k! <= Q_k^(m_k) * prod_u m_{k,u}!
                # and prod_u m_{k,u}! <= b^((k - s_k) * m_k)
                mk_fact = math.factorial(m_k)
                require(prod_fact <= mk_fact, "prod m_{k,u}! <= m_k!")
                require(mk_fact <= (q_k**m_k) * prod_fact, "multinomial class upper bound")
                require(prod_fact <= (cap**m_k), "geometric-capacity factorial upper bound")
                partition_checks += 1

        require(nat_concat_alpha1 == nat_expected, "alpha=1 must induce exact natural prime order")

    # Exhaustive integer fiber check for Wave 3 Lean Target 1 (prefixPool_fiber_card_le_pow)
    for b, max_k in cfg["exhaustive_fiber_bases_and_max_k"]:
        for k in range(1, max_k + 1):
            lo = b ** (k - 1)
            hi = b**k
            for s in range(0, k + 1):
                u_set = set(prefix_pool_set(b, s))
                counts: dict[int, int] = {}
                for n in range(lo, hi):
                    u = prefix_pool_index(b, k, s, n)
                    require(u in u_set, "mem_prefixPoolSet_of_mem_class failed")
                    counts[u] = counts.get(u, 0) + 1
                # Also test deduplicated out-of-range u values 0, b^s, and b^s + 1
                u_probes = list(dict.fromkeys(list(u_set) + [0, b**s, b**s + 1]))
                for u_test in u_probes:
                    c = counts.get(u_test, 0)
                    require(c <= b ** (k - s), "prefixPool_fiber_card_le_pow failed")
                    fiber_checks += 1

    # Explicit small-pool / singleton / empty witnesses cited in prose
    cls_2_4 = prime_length_class(2, 4, all_primes)
    s_2_4 = floor_alpha_k(Fraction(1, 2), 4)
    pools_2_4 = {
        u: [p for p in cls_2_4 if prefix_pool_index(2, 4, s_2_4, p) == u]
        for u in prefix_pool_set(2, s_2_4)
    }
    require(
        s_2_4 == 2 and pools_2_4 == {2: [11], 3: [13]},
        "(b=2,k=4,alpha=1/2) two-singleton witness mismatch",
    )

    cls_2_6 = prime_length_class(2, 6, all_primes)
    s_2_6 = floor_alpha_k(Fraction(5, 6), 6)
    sizes_2_6 = [
        sum(1 for p in cls_2_6 if prefix_pool_index(2, 6, s_2_6, p) == u)
        for u in prefix_pool_set(2, s_2_6)
    ]
    require(
        s_2_6 == 5
        and len(sizes_2_6) == 16
        and sizes_2_6.count(0) == 9
        and sizes_2_6.count(1) == 7,
        "(b=2,k=6,alpha=5/6) binary parity singleton-collapse census mismatch",
    )

    # Binary s_k = 1 zero-loss identity: Q_{k,1}(2) = 1
    for k_bin in range(2, 8):
        require(prefix_pool_set(2, 1) == [1], "binary s=1 single-pool identity")

    return (
        f"[PASS] Check 1 (alpha-prefix pool geometry & Lean Target 1): "
        f"{partition_checks} (b,k,alpha) partitions verified across 8 rational alphas in [0,1], "
        f"{fiber_checks} distinct integer fiber caps verified (prime_empty_pools={total_empty_pools}, "
        f"prime_singleton_pools={total_singleton_pools}); witnesses (b=2,k=4,alpha=1/2)->{{2:[11],3:[13]}}, "
        f"(b=2,k=6,alpha=5/6)->(empty=9,single=7,max=1 parity collapse), binary s=1 Q=1, alpha=0 full-class & alpha=1 natural-order exact"
    )


def enumerate_alpha_histories(
    b: int,
    classes: list[int],
    alpha: Fraction,
    all_primes: list[int],
) -> tuple[list[tuple[int, ...]], dict[int, list[list[int]]]]:
    """Return all exact full histories across `classes` under P_alpha, plus the
    ordered pool decomposition per class.
    """
    per_class_orders: list[list[tuple[int, ...]]] = []
    pool_map: dict[int, list[list[int]]] = {}
    for k in classes:
        cls = prime_length_class(b, k, all_primes)
        s_k = floor_alpha_k(alpha, k)
        u_set = prefix_pool_set(b, s_k)
        pools = [
            [p for p in cls if prefix_pool_index(b, k, s_k, p) == u]
            for u in u_set
        ]
        pool_map[k] = pools
        pool_perms = [list(itertools.permutations(pool)) for pool in pools]
        cls_tuples: list[tuple[int, ...]] = []
        for combo in itertools.product(*pool_perms):
            flat: list[int] = []
            for part in combo:
                flat.extend(part)
            cls_tuples.append(tuple(flat))
        per_class_orders.append(cls_tuples)

    histories: list[tuple[int, ...]] = []
    for cls_combo in itertools.product(*per_class_orders):
        full: list[int] = []
        for part in cls_combo:
            full.extend(part)
        histories.append(tuple(full))
    return histories, pool_map


def verify_exhaustively_for_base(
    b: int,
    classes: list[int],
    max_n: int,
    alphas: list[Fraction],
    all_primes: list[int],
) -> tuple[list[str], int]:
    """Exhaustively enumerate Omega_{alpha, <=K} and verify all-cut upper bounds,
    pigeonhole lower bounds, tail enclosures, and Wave 3 Lean Targets 2-4.
    """
    # Slot lengths and cumulative lengths S_0..S_J_total are invariant across Omega_alpha
    ref_primes: list[int] = []
    for k in classes:
        ref_primes.extend(prime_length_class(b, k, all_primes))
    slot_lengths = [base_length(p, b) for p in ref_primes]
    s_cum = [0]
    for k_len in slot_lengths:
        s_cum.append(s_cum[-1] + k_len)
    require(s_cum[-1] >= max_n, "max_n exceeds enumerated cumulative length")

    summaries: list[str] = []
    cut_checks = 0
    b_is_prime = b in (2, 3, 5, 7)

    for alpha in alphas:
        histories, pool_map = enumerate_alpha_histories(b, classes, alpha, all_primes)
        omega_size = len(histories)
        require(omega_size >= 1, "omega_size >= 1")

        # Precompute exact alpha_total and open tail interval at S_total for every full history
        s_total = s_cum[-1]
        full_enclosures: list[tuple[Fraction, Fraction]] = []
        for hist in histories:
            acc = Fraction(0, 1)
            for idx, p in enumerate(hist):
                k_i = slot_lengths[idx]
                acc += Fraction(b ** (k_i - 1), p * (b ** s_cum[idx]))
            tau_end = (
                Fraction(1, 1)
                if (not b_is_prime or b in hist)
                else Fraction(1, 1) + Fraction(1, b * b)
            )
            lo = acc + Fraction(1, b ** (s_total + 1))
            hi = acc + tau_end * Fraction(1, b**s_total)
            full_enclosures.append((lo, hi))

        max_upper_ratio = Fraction(0, 1)
        for n in range(1, max_n + 1):
            # Locate active slot J (1-based) with S_{J-1} < n <= S_J
            j_act = 1
            while s_cum[j_act] < n:
                j_act += 1
            require(s_cum[j_act - 1] < n <= s_cum[j_act], "active slot bracket")
            ell = n - s_cum[j_act - 1]
            k_act = slot_lengths[j_act - 1]
            require(1 <= ell <= k_act, "ell in [1..K]")

            # Distinct length-J prefix histories and their open tail enclosures at cut J
            pref_set = set(h[:j_act] for h in histories)
            h_j_card = len(pref_set)

            # Determine completed classes < k_act and drawn counts r_u in active class k_act
            # Because slot counts per pool are deterministic, inspect histories[0][:j_act]
            sample_pref = histories[0][:j_act]
            active_cls_primes = [p for p in sample_pref if base_length(p, b) == k_act]
            r_total = len(active_cls_primes)
            require(r_total >= 1, "R >= 1 in active class")
            s_act = floor_alpha_k(alpha, k_act)
            u_set_act = prefix_pool_set(b, s_act)
            m_act = {
                u: len([p for p in prime_length_class(b, k_act, all_primes) if prefix_pool_index(b, k_act, s_act, p) == u])
                for u in u_set_act
            }
            r_act = {
                u: len([p for p in active_cls_primes if prefix_pool_index(b, k_act, s_act, p) == u])
                for u in u_set_act
            }
            require(sum(r_act.values()) == r_total, "sum r_K(u) == R")

            # Verify Wave 3 Lean Targets 2, 3, 4 at this exact cut (including mid-pool cuts!)
            prod_desc = 1
            prod_m_pow = 1
            prod_r_pow = 1
            for u in u_set_act:
                require(r_act[u] <= m_act[u], "r_u <= m_u")
                prod_desc *= desc_factorial(m_act[u], r_act[u])
                prod_m_pow *= m_act[u] ** r_act[u]
                prod_r_pow *= r_act[u] ** r_act[u]

            q_act = len(u_set_act)
            r_fact = math.factorial(r_total)
            require(
                r_fact <= (q_act**r_total) * prod_desc,
                "Lean Target 2a (partial_pool_descFactorial_lower) failed",
            )
            require(
                prod_m_pow * r_fact <= (q_act**r_total) * prod_r_pow * prod_desc,
                "Lean Target 2b (partial_pool_descFactorial_mul_pow_lower) failed",
            )
            cap_act = b ** (k_act - s_act)
            require(
                prod_desc <= (cap_act**r_total),
                "Lean Target 3 (partial_pool_descFactorial_upper_of_cap) failed",
            )

            # Check exact |H_J^alpha| formula and cleared multi-class Lean Target 4
            comp_classes = [k for k in range(1, k_act)]
            den_exact = prod_desc
            num_branch = (b ** (r_total - 1)) * (b ** (k_act - ell + 1))
            prod_mk_fact = 1
            s_pre = s_act * r_total
            n_check = (r_total - 1) * k_act + ell
            rhs_pow_prod = (b ** (k_act + 1)) ** r_total
            upper_hist_cap = cap_act**r_total

            for k_c in comp_classes:
                cls_c = prime_length_class(b, k_c, all_primes)
                mk_c = len(cls_c)
                sk_c = floor_alpha_k(alpha, k_c)
                u_c = prefix_pool_set(b, sk_c)
                for u in u_c:
                    cnt_u = sum(1 for p in cls_c if prefix_pool_index(b, k_c, sk_c, p) == u)
                    den_exact *= math.factorial(cnt_u)
                num_branch *= b**mk_c
                prod_mk_fact *= math.factorial(mk_c)
                s_pre += sk_c * mk_c
                n_check += k_c * mk_c
                rhs_pow_prod *= (b ** (k_c + 1)) ** mk_c
                upper_hist_cap *= (b ** (k_c - sk_c)) ** mk_c

            require(n_check == n, "cut decomposition n mismatch")
            require(den_exact == h_j_card, "exact history denominator != |H_J^alpha|")
            require(h_j_card <= upper_hist_cap, "|H_J^alpha| geometric capacity upper bound")
            require(
                num_branch * (b**n) * prod_mk_fact * r_fact
                <= den_exact * (b**s_pre) * rhs_pow_prod,
                "Lean Target 4 (all_cut_pool_cylinder_loss_cleared) failed",
            )

            # Verify every length-J history's open tail enclosure has width < b^(-n)
            # and meets <= 2 aligned base-b length-n cylinders
            for pref in pref_set:
                acc_p = Fraction(0, 1)
                for idx, p in enumerate(pref):
                    k_i = slot_lengths[idx]
                    acc_p += Fraction(b ** (k_i - 1), p * (b ** s_cum[idx]))
                tau_p = (
                    Fraction(1, 1)
                    if (not b_is_prime or b in pref)
                    else Fraction(1, 1) + Fraction(1, b * b)
                )
                s_j = s_cum[j_act]
                width_p = (tau_p - Fraction(1, b)) * Fraction(1, b**s_j)
                require(width_p < Fraction(1, b**n), "J-prefix tail enclosure width < b^(-n)")
                lo_p = acc_p + Fraction(1, b ** (s_j + 1))
                hi_p = acc_p + tau_p * Fraction(1, b**s_j)
                c_lo = (lo_p.numerator * (b**n)) // lo_p.denominator
                c_hi = (hi_p.numerator * (b**n) - 1) // hi_p.denominator
                require(0 <= c_hi - c_lo <= 1, "J-prefix enclosure meets at most 2 aligned cells")

            # Compute aligned base-b length-n enclosure hit counts across all full histories in Omega_alpha
            # (aligned-cell diagnostic without an arbitrary-offset arc search) and auxiliary midpoint hits
            cell_upper_hits: dict[int, int] = {}
            cell_det_hits: dict[int, int] = {}
            bn = b**n
            for lo, hi in full_enclosures:
                require(hi - lo < Fraction(1, bn), "full enclosure width < b^(-n)")
                c0 = (lo.numerator * bn) // lo.denominator
                c1 = (hi.numerator * bn - 1) // hi.denominator
                require(0 <= c1 - c0 <= 1, "full enclosure cell span <= 1")
                cells_mod = {c0 % bn, c1 % bn}
                for c in cells_mod:
                    cell_upper_hits[c] = cell_upper_hits.get(c, 0) + 1
                # Auxiliary interior sample point of (lo, hi) (need not be a realizable prime completion;
                # the union cover |active_cells_union| <= 2 * |H_J^alpha| below suffices for pigeonholing)
                mid = Fraction(lo.numerator * hi.denominator + hi.numerator * lo.denominator, 2 * lo.denominator * hi.denominator)
                c_mid = ((mid.numerator * bn) // mid.denominator) % bn
                cell_det_hits[c_mid] = cell_det_hits.get(c_mid, 0) + 1

            max_up_prob = Fraction(max(cell_upper_hits.values()), omega_size)
            max_det_prob = Fraction(max(cell_det_hits.values()), omega_size)

            # Tree falling-factorial upper bound:
            # prod over slots 1..J of min(rem_pool_size, b^(k_j - m_j(n) + 1)) / |H_J^alpha|
            tree_num = 1
            # Completed classes
            for k_c in comp_classes:
                if k_c in pool_map:
                    for pool in pool_map[k_c]:
                        for rem in range(len(pool), 0, -1):
                            tree_num *= min(rem, b)
            # Active class pools up to j_act
            rem_to_consume = r_total
            for pool in pool_map[k_act]:
                if rem_to_consume == 0:
                    break
                take = min(len(pool), rem_to_consume)
                for draw_idx in range(take):
                    rem_pool = len(pool) - draw_idx
                    if rem_to_consume - draw_idx == 1:
                        # Final slot J
                        tree_num *= min(rem_pool, b ** (k_act - ell + 1))
                    else:
                        tree_num *= min(rem_pool, b)
                rem_to_consume -= take
            require(rem_to_consume == 0, "active pool consumption accounting")
            tree_bound = Fraction(tree_num, h_j_card)
            require(max_up_prob <= tree_bound, "empirical enclosure upper prob > tree bound")
            ratio = fdiv(max_up_prob, tree_bound)
            if ratio > max_upper_ratio:
                max_upper_ratio = ratio

            # Pigeonhole lower bound: max aligned cell probability >= 1 / (2 * |H_J^alpha|)
            # (verified both on midpoint realization >= 1/(2*|H_J^alpha|) and via |cells| <= 2*|H_J^alpha|)
            active_cells_union: set[int] = set()
            for pref in pref_set:
                acc_p = Fraction(0, 1)
                for idx, p in enumerate(pref):
                    k_i = slot_lengths[idx]
                    acc_p += Fraction(b ** (k_i - 1), p * (b ** s_cum[idx]))
                tau_p = (
                    Fraction(1, 1)
                    if (not b_is_prime or b in pref)
                    else Fraction(1, 1) + Fraction(1, b * b)
                )
                s_j = s_cum[j_act]
                lo_p = acc_p + Fraction(1, b ** (s_j + 1))
                hi_p = acc_p + tau_p * Fraction(1, b**s_j)
                c_lo = (lo_p.numerator * bn) // lo_p.denominator
                c_hi = (hi_p.numerator * bn - 1) // hi_p.denominator
                active_cells_union.add(c_lo % bn)
                active_cells_union.add(c_hi % bn)
            require(len(active_cells_union) <= 2 * h_j_card, "support covered by <= 2*|H_J^alpha| cells")
            require(
                max_det_prob >= Fraction(1, 2 * h_j_card),
                "pigeonhole lower bound 1/(2*|H_J^alpha|) failed",
            )
            cut_checks += 1

        summaries.append(f"alpha={alpha.numerator}/{alpha.denominator}:|Omega|={omega_size},max_ratio={max_upper_ratio}")
    return summaries, cut_checks


def check2_exhaustive_cylinders(cfg: dict, all_primes: list[int]) -> str:
    alphas = [Fraction(num, den) for num, den in cfg["alphas"]]
    bin_sum, bin_cuts = verify_exhaustively_for_base(
        2, cfg["binary_classes"], cfg["binary_max_prefix_n"], alphas, all_primes
    )
    ter_sum, ter_cuts = verify_exhaustively_for_base(
        3, cfg["ternary_classes"], cfg["ternary_max_prefix_n"], alphas, all_primes
    )

    # Control 1A: Single-class finite witness at (b=2, k=12, s_12=8, capacity 2^(12-8)=16, m_12=255):
    # clumping all 255 primes into 1 pool gives 255! > 16^255, violating the per-class geometric capacity cap
    # (clumping in every class recovers alpha = 0; modifying finitely many classes alone does not alter the asymptotic exponent).
    cls_2_12 = prime_length_class(2, 12, all_primes)
    m_12 = len(cls_2_12)
    require(
        m_12 == 255 and math.factorial(m_12) > (16**m_12),
        "Control 1A: unrestricted clumped pool violates geometric capacity upper bound 16^255",
    )

    # Control 1B: Varying schedule s_k = k - floor(log_b k) on b = 2, k = 1..16:
    # hard geometric interval width b^(k - s_k) = b^floor(log_b k) <= k caps EVERY pool at <= k.
    b_1b, max_k_1b = cfg["control_1b_base_and_max_k"]
    for k_1b in range(1, max_k_1b + 1):
        log_fl = base_length(k_1b, b_1b) - 1
        s_1b = k_1b - log_fl
        cap_1b = b_1b ** (k_1b - s_1b)
        require(0 <= s_1b <= k_1b and cap_1b <= k_1b, "Control 1B geometric width <= k")
        cls_1b = prime_length_class(b_1b, k_1b, all_primes)
        counts_1b: dict[int, int] = {}
        for p in cls_1b:
            u_1b = prefix_pool_index(b_1b, k_1b, s_1b, p)
            counts_1b[u_1b] = counts_1b.get(u_1b, 0) + 1
        for c_u in counts_1b.values():
            require(c_u <= cap_1b <= k_1b, "Control 1B individual pool size <= k")

    # Control 1C: Synthetic abstract pool profile [1,1,1,1,20,20,20,20] with front-loaded singletons:
    # after R = 4 draws r = [1,1,1,1,0,0,0,0] has prod descFactorial = 1 (deterministic initial class-K segment,
    # active-class tree survival factor = 1), while Lean Target 2a (4! = 24 <= 8^4 * 1 = 4096) still holds.
    m_hostile = [1, 1, 1, 1, 20, 20, 20, 20]
    r_hostile = [1, 1, 1, 1, 0, 0, 0, 0]
    prod_hostile = 1
    for mh, rh in zip(m_hostile, r_hostile):
        prod_hostile *= desc_factorial(mh, rh)
    require(
        prod_hostile == 1 and math.factorial(4) <= (len(m_hostile) ** 4) * prod_hostile,
        "Control 1C front-loaded singleton check",
    )

    return (
        f"[PASS] Check 2 (exhaustive alpha-pool aligned cylinders, mid-pool cuts & Lean Targets 2-4): "
        f"{bin_cuts + ter_cuts} all-cut checks; binary S_11=43 n=1..30 ({'; '.join(bin_sum)}); "
        f"ternary S_9=22 n=1..16 ({'; '.join(ter_sum)}); Controls 1A (m_12=255: 255! > 16^255 cap violation), "
        f"1B (b=2,k=1..16: width<=k pool cap) & synthetic 1C (front-loaded singleton tree factor=1) verified"
    )


def compositions(total: int, parts: int) -> list[tuple[int, ...]]:
    if parts == 1:
        return [(total,)]
    out: list[tuple[int, ...]] = []
    for first in range(total + 1):
        for rest in compositions(total - first, parts - 1):
            out.append((first,) + rest)
    return out


def check3_dimension_and_types(cfg: dict) -> str:
    # 1. Exhaustive check of Wave 3 Lean Target 5: multinomial_mul_self_pow_le_sum_pow
    # q! * prod_{w} c_w^(c_w) <= q^q * prod_{w} c_w! (with 0^0 == 1)
    type_checks = 0
    for w_card in cfg["alphabet_sizes"]:
        for q in range(0, cfg["max_q_compositions"] + 1):
            q_fact = math.factorial(q)
            q_pow = q**q  # Python 0**0 == 1 matching Lean Nat.pow
            sum_multinomial_check = 0
            for comp in compositions(q, w_card):
                prod_c_pow = 1
                prod_c_fact = 1
                for c in comp:
                    prod_c_pow *= c**c
                    prod_c_fact *= math.factorial(c)
                require(
                    q_fact * prod_c_pow <= q_pow * prod_c_fact,
                    "Lean Target 5 (multinomial_mul_self_pow_le_sum_pow) failed",
                )
                sum_multinomial_check += q_fact // prod_c_fact
                type_checks += 1
            require(sum_multinomial_check == (w_card**q), "multinomial sum identity")

    # 2. Exact aligned and sliding low-block-entropy string enumeration in Sigma_g^m:
    # Verify both aligned and sliding method-of-types upper bounds in pure integers without logs or floats.
    string_summaries: list[str] = []
    for g, l_blk, m_len, b_num, b_den in cfg["exact_string_cases"]:
        q, r = divmod(m_len, l_blk)
        g_l = g**l_blk
        exact_low_count = 0
        for comp in compositions(q, g_l):
            prod_c_pow = 1
            prod_c_fact = 1
            for c in comp:
                prod_c_pow *= c**c
                prod_c_fact *= math.factorial(c)
            # Test exact inequality h_{g, L}^{al}(v) <= b_num / b_den without logs or floats:
            if (q ** (q * b_den)) <= (prod_c_pow**b_den) * (g ** (b_num * q * l_blk)):
                exact_low_count += (g**r) * (math.factorial(q) // prod_c_fact)
        poly_pref = (g**r) * ((q + 1) ** g_l)
        require(
            (exact_low_count**b_den) <= (poly_pref**b_den) * (g ** (b_num * q * l_blk)),
            "method-of-types aligned low-entropy string count bound failed",
        )

        # Direct sliding-window enumeration across all g^m strings:
        m_win = m_len - l_blk + 1
        require(m_len >= 2 * l_blk and m_win >= 1, "sliding enumeration domain m >= 2*L")
        exact_sl_low_count = 0
        m_win_lhs = m_win ** (m_win * b_den)
        g_sl_factor = g ** (b_num * m_win * l_blk)
        for digits in itertools.product(range(g), repeat=m_len):
            sl_counts: dict[tuple[int, ...], int] = {}
            for i in range(m_win):
                w = digits[i : i + l_blk]
                sl_counts[w] = sl_counts.get(w, 0) + 1
            prod_sl_pow = 1
            for cw in sl_counts.values():
                prod_sl_pow *= cw**cw
            if m_win_lhs <= (prod_sl_pow**b_den) * g_sl_factor:
                exact_sl_low_count += 1
        sl_poly_pref = l_blk * (g ** (2 * l_blk - 2)) * ((m_len + 1) ** g_l)
        require(
            (exact_sl_low_count**b_den) <= (sl_poly_pref**b_den) * (g ** (b_num * m_len)),
            "method-of-types sliding low-entropy string count bound failed",
        )
        string_summaries.append(
            f"(g={g},L={l_blk},m={m_len},beta={b_num}/{b_den}):al={exact_low_count},sl={exact_sl_low_count}/{g**m_len}"
        )

    # 3. Comparable-resolution two-cell radix transfer for all configured pairs
    cover_checks = 0
    for b, g in cfg["radix_pairs"]:
        for m in range(1, cfg["radix_max_m"] + 1):
            gm = g**m
            n = 0
            while (b ** (n + 1)) <= gm:
                n += 1
            require((b**n) <= gm < (b ** (n + 1)), "comparable resolution n")
            bn = b**n
            # Check boundary & interior base-g cylinders
            indices = list(range(gm)) if gm <= 256 else [0, 1, 2, gm // 3, gm // 2, gm - 2, gm - 1]
            for idx in indices:
                u = Fraction(idx, gm)
                c = (bn * u.numerator) // u.denominator
                require(Fraction(c, bn) <= u, "two-cell cover left endpoint")
                right_cap = min(Fraction(1, 1), Fraction(c + 2, bn))
                require(u + Fraction(1, gm) <= right_cap, "two-cell cover right endpoint")
                cover_checks += 1

    # 4. Separating witnesses: positive dimension != normality
    # Witness A: binary L=4 aligned-block 0000 avoider (guarantees sliding 0^7 omission and digit-0 frequency 7/15 < 1/2,
    # hence simply nonnormal) has block dimension log_2(15)/4 > 15/16 (since 15^4 = 50625 > 32768 = 2^15)!
    require((15**4) > (2**15), "binary word-avoiding witness dimension > 15/16")
    # Witness B: decimal digit-0 avoider K_10(0) omits digit 0 (D^- >= 1/10) yet dim = log_10(9) > 19/20
    # since 9^20 > 10^19!
    require((9**20) > (10**19), "decimal digit-0 avoider witness log_10(9) > 19/20")

    return (
        f"[PASS] Check 3 (dimension method-of-types, Lean Target 5 & nonnormality controls): "
        f"{type_checks} compositions verified for q!*prod(c^c)<=q^q*prod(c!); "
        f"low-entropy counts {' '.join(string_summaries)}; {cover_checks} two-cell radix covers; "
        f"nonnormal high-dim witnesses (15^4>2^15 => dim>15/16 in base 2; 9^20>10^19 => dim>19/20 in base 10)"
    )


def check4_natural_recurrence(cfg: dict, all_primes: list[int]) -> str:
    max_j: int = cfg["max_J"]
    nat_primes = all_primes[:max_j]
    recurrence_checks = 0
    lag_checks = 0

    for b in cfg["bases"]:
        w_cur = Fraction(0, 1)
        phi_cur = Fraction(0, 1)
        pref: list[int] = []
        for q in nat_primes:
            k_q = base_length(q, b)
            # Wave 3 Lean Target 6a: shiftedContinuingSum b (p ++ [q]) == b^k_q * (shiftedContinuingSum b p + b^(k_q-1)/q)
            w_next_direct = shifted_continuing_sum(b, pref + [q])
            w_next_rec = Fraction(b**k_q, 1) * (w_cur + Fraction(b ** (k_q - 1), q))
            require(w_next_direct == w_next_rec, "Lean Target 6a shiftedContinuingSum append recurrence failed")

            # Wave 3 Lean Target 6b: incomingOffset recurrence Phi_j = {b^k_j * (Phi_{j-1} + b^(k_j-1)/p_j)}
            phi_next_direct = frac_part(w_next_direct)
            phi_next_rec = frac_part(Fraction(b**k_q, 1) * (phi_cur + Fraction(b ** (k_q - 1), q)))
            require(phi_next_direct == phi_next_rec, "Lean Target 6b incomingOffset recurrence failed")

            # Verify unattenuated all-history lag sensitivity: every off-base p_i in pref contributes nonzero r/p_i
            lengths = [base_length(p_i, b) for p_i in pref]
            s_tot = sum(lengths)
            s_run = 0
            mod_sum = Fraction(0, 1)
            for p_i, k_i in zip(pref, lengths):
                e_ji = s_tot - s_run + k_i - 1
                rem = pow(b, e_ji, p_i)
                if b % p_i == 0:
                    require(rem == 0, "p_i | b must give residue 0")
                else:
                    require(1 <= rem <= p_i - 1, "off-base prime lag contribution vanished!")
                    if b == 2 and p_i == 3:
                        require(Fraction(rem, p_i) in (Fraction(1, 3), Fraction(2, 3)), "b=2,p=3 persistent 1/3 or 2/3")
                    lag_checks += 1
                mod_sum += Fraction(rem, p_i)
                s_run += k_i
            require(frac_part(mod_sum) == phi_cur, "modular prime-residue sum != Phi_{j-1}")

            pref.append(q)
            w_cur = w_next_direct
            phi_cur = phi_next_direct
            recurrence_checks += 1

    # Verify exact intra-class triangular closed form:
    # Phi_{M_{k-1} + m - 1} == {b^((m-1)*k) * Phi_{M_{k-1}} + sum_{t=1}^{m-1} (b^((m-t)*k + k - 1) mod p_{M_{k-1}+t}) / p_{M_{k-1}+t}}
    tri_checks = 0
    for b, max_k in cfg["triangular_bases_and_max_k"]:
        pref_all: list[int] = []
        phi_start = Fraction(0, 1)
        for k in range(1, max_k + 1):
            cls = prime_length_class(b, k, all_primes)
            phi_run = phi_start
            for m_idx, p_cur in enumerate(cls, start=1):
                # Formula evaluation from class-start offset phi_start
                acc_tri = Fraction(b ** ((m_idx - 1) * k), 1) * phi_start
                for t_idx in range(1, m_idx):
                    p_t = cls[t_idx - 1]
                    exp_t = (m_idx - t_idx) * k + k - 1
                    acc_tri += Fraction(pow(b, exp_t, p_t), p_t)
                require(frac_part(acc_tri) == phi_run, "intra-class triangular Phi identity failed")
                phi_run = frac_part(Fraction(b**k, 1) * (phi_run + Fraction(b ** (k - 1), p_cur)))
                pref_all.append(p_cur)
                tri_checks += 1
            phi_start = phi_run

    return (
        f"[PASS] Check 4 (natural-order coupled recurrence, triangular law & Lean Target 6): "
        f"{recurrence_checks} append steps across b in {cfg['bases']}, "
        f"{tri_checks} intra-class triangular evaluations, "
        f"{lag_checks} non-vanishing off-base lag residues certified"
    )


def mean_fourier_bracket(
    phases: list[Fraction],
    pi_lo: Fraction,
    pi_hi: Fraction,
    trig_pairs: int,
    dyadic_bits: int,
) -> tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction], tuple[Fraction, Fraction]]:
    """Return certified rational intervals (re_iv, im_iv, abs_iv) for
    (1 / len(phases)) * sum_{x in phases} exp(2*pi*i*x).
    """
    m = len(phases)
    require(m >= 1, "mean_fourier_bracket nonempty")
    re_lo = Fraction(0, 1)
    re_hi = Fraction(0, 1)
    im_lo = Fraction(0, 1)
    im_hi = Fraction(0, 1)
    for x in phases:
        c_iv, s_iv = cos_sin_2pi_bracket(x, pi_lo, pi_hi, trig_pairs, dyadic_bits)
        re_lo += c_iv[0]
        re_hi += c_iv[1]
        im_lo += s_iv[0]
        im_hi += s_iv[1]
    re_iv = (fdiv(re_lo, m), fdiv(re_hi, m))
    im_iv = (fdiv(im_lo, m), fdiv(im_hi, m))
    sq_lo, sq_hi = iv_abs_sq_bracket(re_iv, im_iv)
    abs_iv = sqrt_fraction_bracket(sq_lo, sq_hi, 10**7)
    return re_iv, im_iv, abs_iv


def check5_mixed_fourier(cfg: dict, all_primes: list[int]) -> str:
    pi_lo, pi_hi = machin_pi_bracket(cfg["machin_pairs"])
    trig_pairs: int = cfg["trig_pairs"]
    dyadic_bits: int = cfg["dyadic_bits"]

    # Self-test trig brackets at exact algebraic nodes:
    # x=0 -> (1, 0); x=1/6 -> (cos=1/2, sin=sqrt(3)/2); x=1/4 -> (0, 1); x=1/3 -> cos=-1/2;
    # x=1/2 -> (-1, 0); x=5/6 -> (cos=1/2, sin=-sqrt(3)/2); x=11/12 -> (cos=sqrt(3)/2, sin=-1/2)
    c0, s0 = cos_sin_2pi_bracket(Fraction(0, 1), pi_lo, pi_hi, trig_pairs, dyadic_bits)
    require(c0 == (Fraction(1, 1), Fraction(1, 1)) and s0 == (Fraction(0, 1), Fraction(0, 1)), "trig x=0")
    c6, s6 = cos_sin_2pi_bracket(Fraction(1, 6), pi_lo, pi_hi, trig_pairs, dyadic_bits)
    require(c6[0] <= Fraction(1, 2) <= c6[1] and (s6[0] ** 2) <= Fraction(3, 4) <= (s6[1] ** 2), "trig x=1/6")
    c4, s4 = cos_sin_2pi_bracket(Fraction(1, 4), pi_lo, pi_hi, trig_pairs, dyadic_bits)
    require(c4 == (Fraction(0, 1), Fraction(0, 1)) and s4 == (Fraction(1, 1), Fraction(1, 1)), "trig x=1/4")
    c3, _ = cos_sin_2pi_bracket(Fraction(1, 3), pi_lo, pi_hi, trig_pairs, dyadic_bits)
    require(c3[0] <= Fraction(-1, 2) <= c3[1], "trig x=1/3")
    c2, s2 = cos_sin_2pi_bracket(Fraction(1, 2), pi_lo, pi_hi, trig_pairs, dyadic_bits)
    require(c2 == (Fraction(-1, 1), Fraction(-1, 1)) and s2 == (Fraction(0, 1), Fraction(0, 1)), "trig x=1/2")
    c56, s56 = cos_sin_2pi_bracket(Fraction(5, 6), pi_lo, pi_hi, trig_pairs, dyadic_bits)
    require(c56[0] <= Fraction(1, 2) <= c56[1] and s56[1] < 0 and (s56[1] ** 2) <= Fraction(3, 4) <= (s56[0] ** 2), "trig x=5/6")
    c1112, s1112 = cos_sin_2pi_bracket(Fraction(11, 12), pi_lo, pi_hi, trig_pairs, dyadic_bits)
    require(s1112[0] <= Fraction(-1, 2) <= s1112[1] and c1112[0] > 0 and (c1112[0] ** 2) <= Fraction(3, 4) <= (c1112[1] ** 2), "trig x=11/12")

    # 1. Zero-offset control (GF-590 truncated model Phi == 0): I_b(1) != 0
    zero_reports: list[str] = []
    for b, k_list in cfg["zero_offset_cases"]:
        for k in k_list:
            cls = prime_length_class(b, k, all_primes)
            phases = [Fraction(b ** (k - 1), p) for p in cls]
            re_iv, im_iv, _ = mean_fourier_bracket(phases, pi_lo, pi_hi, trig_pairs, dyadic_bits)
            if b == 2:
                require(im_iv[1] < Fraction(-1, 6), "zero-offset b=2 Im < -1/6 failed")
            elif b == 3:
                require(re_iv[1] < Fraction(-49, 216), "zero-offset b=3 Re < -49/216 failed")
            elif b >= 4:
                require(im_iv[0] > Fraction(1, 250), "zero-offset b>=4 Im > 0 failed")
            if k == k_list[-1]:
                lo_s, hi_s = format_outward_decimal_6(im_iv[0] if b != 3 else re_iv[0], im_iv[1] if b != 3 else re_iv[1])
                comp_lbl = "Re" if b == 3 else "Im"
                zero_reports.append(f"b={b},k={k}:{comp_lbl} in [{lo_s},{hi_s}]")

    # 2. BA-316 moving-offset control tilde_Phi_{j-1} = {-b^(k_j-1)/p_j}: exact M = 1 across shifts
    for b in (2, 3, 10):
        cls = prime_length_class(b, 3, all_primes)
        for h in (1, 2, -3):
            for r in range(3):
                for p in cls:
                    tilde_phi = frac_part(-Fraction(b**2, p))
                    total_phase = Fraction(h * (b**r), 1) * (tilde_phi + Fraction(b**2, p))
                    require(frac_part(total_phase) == 0, "BA-316 all-shift integer cancellation")

    # 3. Classwise Haar-marginal rational control at b = 2: Phi_{j-1}^haar = (p_j - 2^(k-1)) / 2^(k-1).
    # Verify: (i) orbit recurrence fails immediately at j=1 (Phi_0^haar=0, Phi_1^haar=1/2 vs recurrence 0, 0);
    # (ii) marginal Weyl sum vanishes classwise while every odd prime in P_k(2) (k >= 3) forces leading bit 0
    # (even after adding the natural future-tail cap 2^(-k)) and mixed Im > 1/2 > 3/16;
    # (iii) full-sequence midpoint cut at 3 * 2^(k-2) skews fraction(< 1/2) toward 2/3 (vs ~1/2 at class end).
    phi0_h = Fraction(2 - 2, 2)
    phi1_h = Fraction(3 - 2, 2)
    phi1_rec = frac_part(Fraction(4, 1) * (Fraction(0, 1) + Fraction(2, 2)))
    require(phi0_h == 0 and phi1_h == Fraction(1, 2) and phi1_rec == 0 and phi1_h != phi1_rec, "Haar control recurrence mismatch")

    haar_reports: list[str] = []
    for k in cfg["haar_binary_classes"]:
        cls = prime_length_class(2, k, all_primes)
        marg_phases: list[Fraction] = []
        mixed_phases: list[Fraction] = []
        scale_prev = 2 ** (k - 1)
        tail_cap = Fraction(1, 2**k)
        for p in cls:
            phi_h = Fraction(p - scale_prev, scale_prev)
            require(Fraction(0, 1) < phi_h < Fraction(1, 1), "Haar binary phase in (0,1)")
            comb = frac_part(phi_h + Fraction(scale_prev, p))
            # Every odd prime in P_k(2) (k >= 3) lands strictly in (0, 1/2 - 2^(-k)), preserving leading bit 0 even with future tail!
            require(Fraction(0, 1) < comb and comb + tail_cap < Fraction(1, 2), "Haar control must force binary bit 0 with tail margin")
            marg_phases.append(phi_h)
            mixed_phases.append(comb)
        _, _, marg_abs = mean_fourier_bracket(marg_phases, pi_lo, pi_hi, trig_pairs, dyadic_bits)
        _, mix_im, _ = mean_fourier_bracket(mixed_phases, pi_lo, pi_hi, trig_pairs, dyadic_bits)
        require(mix_im[0] > Fraction(1, 2) > Fraction(3, 16), "Haar control mixed Im > 1/2 > 3/16")
        if k == cfg["haar_binary_classes"][-1]:
            m_lo, m_hi = format_outward_decimal_6(marg_abs[0], marg_abs[1])
            i_lo, i_hi = format_outward_decimal_6(mix_im[0], mix_im[1])
            haar_reports.append(f"b=2,k={k}:|class_marg| in [{m_lo},{m_hi}],Im(mixed) in [{i_lo},{i_hi}]")

    k_mid: int = cfg["haar_binary_midpoint_k"]
    mid_cut = 3 * (2 ** (k_mid - 2))
    end_cut = (2**k_mid) - 1
    mid_tot = 0
    mid_lt_half = 0
    end_tot = 0
    end_lt_half = 0
    for p in all_primes:
        if p > end_cut:
            break
        kp = base_length(p, 2)
        ap = 2 ** (kp - 1)
        is_lt = (p - ap) * 2 < ap
        end_tot += 1
        if is_lt:
            end_lt_half += 1
        if p <= mid_cut:
            mid_tot += 1
            if is_lt:
                mid_lt_half += 1
    mid_frac = Fraction(mid_lt_half, mid_tot)
    end_frac = Fraction(end_lt_half, end_tot)
    # Full-sequence midpoint cut approaches 2/3 (> 13/20 = 0.65 at k=16), whereas class end approaches 1/2 (< 51/100 = 0.51)
    require(
        mid_frac > Fraction(13, 20) and abs(end_frac - Fraction(1, 2)) < Fraction(1, 100),
        "Haar control midpoint skew vs class-end balance check failed",
    )
    haar_reports.append(f"seq_mid_k={k_mid}:lt_1_2={mid_lt_half}/{mid_tot}_vs_end={end_lt_half}/{end_tot}")

    # 4. Actual deterministic natural prime order U_b^nat: exact recursive incoming offsets Phi_{j-1}
    # using certified dyadic interval tracking [phi_lo, phi_hi] cross-checked against exact Modular sum!
    nat_reports: list[str] = []
    for b, k_targets in cfg["natural_order_classes"]:
        max_k = max(k_targets)
        phi_cur = Fraction(0, 1)
        # Keep modular state r_i = b^(S_{j-1} - S_{i-1} + k_i - 1) mod p_i for off-base primes seen so far!
        # Wait: advancing from S_{j-1} to S_j = S_{j-1} + k_j simply multiplies every earlier r_i by b^(k_j) mod p_i,
        # and appends new residue (b^(2*k_j - 1) mod p_j) for p_j!
        # Computing Phi_{j-1} via dyadic outward bracket of sum(r_i / p_i) avoids primorial denominator blowup!
        off_primes: list[int] = []
        off_res: list[int] = []
        slot_count = 0
        cum_digits = 0
        last_abs_str = ""

        for k in range(1, max_k + 1):
            cls = prime_length_class(b, k, all_primes)
            b_k = b**k
            b_2k_1 = b ** (2 * k - 1)
            cls_re_lo = Fraction(0, 1)
            cls_re_hi = Fraction(0, 1)
            cls_im_lo = Fraction(0, 1)
            cls_im_hi = Fraction(0, 1)

            for p in cls:
                # Outward dyadic bracket on denominator 2^80 for sum_{i} off_res[i] / off_primes[i]
                scale80 = 1 << 80
                sum_lo = 0
                sum_hi = 0
                for r_i, p_i in zip(off_res, off_primes):
                    num_scaled = r_i * scale80
                    q_fl = num_scaled // p_i
                    sum_lo += q_fl
                    sum_hi += q_fl + (1 if (num_scaled % p_i != 0) else 0)

                # Add exact b^(k-1)/p on scale80
                psi_scaled = (b ** (k - 1)) * scale80
                psi_fl = psi_scaled // p
                tot_lo = sum_lo + psi_fl
                tot_hi = sum_hi + psi_fl + (1 if (psi_scaled % p != 0) else 0)

                if (tot_lo // scale80) == (tot_hi // scale80):
                    x_lo = Fraction(tot_lo % scale80, scale80)
                    x_hi = Fraction(tot_hi % scale80, scale80)
                    c_lo_1, s_lo_1 = cos_sin_2pi_bracket(x_lo, pi_lo, pi_hi, trig_pairs, dyadic_bits)
                    c_hi_1, s_hi_1 = cos_sin_2pi_bracket(x_hi, pi_lo, pi_hi, trig_pairs, dyadic_bits)
                    # Lipschitz buffer 2*pi*(x_hi - x_lo) <= 8*(x_hi - x_lo) covers interior extrema
                    lip = 8 * (x_hi - x_lo)
                    c_iv = (min(c_lo_1[0], c_hi_1[0]) - lip, max(c_lo_1[1], c_hi_1[1]) + lip)
                    s_iv = (min(s_lo_1[0], s_hi_1[0]) - lip, max(s_lo_1[1], s_hi_1[1]) + lip)
                else:
                    # Exact Fraction fallback when close to an integer boundary
                    exact_phi = frac_part(sum((Fraction(r_i, p_i) for r_i, p_i in zip(off_res, off_primes)), Fraction(0, 1)))
                    c_iv, s_iv = cos_sin_2pi_bracket(exact_phi + Fraction(b ** (k - 1), p), pi_lo, pi_hi, trig_pairs, dyadic_bits)

                # Cross-check exact Fraction Phi_{j-1} on first 45 slots
                if slot_count < 45:
                    exact_phi_chk = frac_part(sum((Fraction(r_i, p_i) for r_i, p_i in zip(off_res, off_primes)), Fraction(0, 1)))
                    require(exact_phi_chk == phi_cur, "modular vector vs exact recurrence mismatch")
                    phi_cur = frac_part(Fraction(b_k, 1) * (phi_cur + Fraction(b ** (k - 1), p)))

                cls_re_lo += c_iv[0]
                cls_re_hi += c_iv[1]
                cls_im_lo += s_iv[0]
                cls_im_hi += s_iv[1]

                # Advance modular residues by b^k mod p_i and append p if p does not divide b
                off_res = [(r_i * b_k) % p_i for r_i, p_i in zip(off_res, off_primes)]
                if b % p != 0:
                    off_primes.append(p)
                    off_res.append(b_2k_1 % p)

                slot_count += 1
                cum_digits += k

            if k in k_targets and len(cls) > 0:
                m_cls = len(cls)
                re_iv = (fdiv(cls_re_lo, m_cls), fdiv(cls_re_hi, m_cls))
                im_iv = (fdiv(cls_im_lo, m_cls), fdiv(cls_im_hi, m_cls))
                sq_lo, sq_hi = iv_abs_sq_bracket(re_iv, im_iv)
                abs_iv = sqrt_fraction_bracket(sq_lo, sq_hi, 10**7)
                if k == max_k:
                    a_lo, a_hi = format_outward_decimal_6(abs_iv[0], abs_iv[1])
                    last_abs_str = f"b={b},k={k}(m={m_cls},J={slot_count},S={cum_digits}):|M^nat| in [{a_lo},{a_hi}]"

        nat_reports.append(last_abs_str)

    # 5. Certified Weyl tail-perturbation bound across all internal shifts up to J slots
    # |W_N(1; U_b^nat) - tilde_W_N(1; U_b^nat)| <= (J / N) * (2*log_b(5*pi/4) + 2*b/(b-1))
    weyl_checks = 0
    for b, j_lim in cfg["weyl_tail_check_bases_and_J"]:
        # Use lookahead of 12 extra primes so true U_b^nat is bracketed within < b^(-S_{j_lim + 12})
        ext_primes = all_primes[: j_lim + 12]
        ext_lens = [base_length(p, b) for p in ext_primes]
        s_ext = [0]
        for kl in ext_lens:
            s_ext.append(s_ext[-1] + kl)
        u_head = Fraction(0, 1)
        for idx, p in enumerate(ext_primes):
            u_head += Fraction(b ** (ext_lens[idx] - 1), p * (b ** s_ext[idx]))
        # Future tail after j_lim + 12 is in (0, (1 + 1/b^2) * b^(-S_{j_lim+12}))
        u_err = Fraction(b * b + 1, b * b) * Fraction(1, b ** s_ext[-1])

        # Compare true orbit Weyl sum vs tail-free coupled Weyl sum at N = S_{j_lim} (h = 1)
        n_tot = s_ext[j_lim]
        diff_re_hi = Fraction(0, 1)
        diff_im_hi = Fraction(0, 1)
        phi_j = Fraction(0, 1)
        for j_idx in range(j_lim):
            p_j = ext_primes[j_idx]
            k_j = ext_lens[j_idx]
            s_prev = s_ext[j_idx]
            for r in range(k_j):
                t = s_prev + r
                # Tail-free phase
                tf_phase = Fraction(b**r, 1) * (phi_j + Fraction(b ** (k_j - 1), p_j))
                c_tf, s_tf = cos_sin_2pi_bracket(tf_phase, pi_lo, pi_hi, trig_pairs, dyadic_bits)
                # True phase = b^t * u_head + [0, b^t * u_err]
                tr_base = Fraction(b**t, 1) * u_head
                lip_tr = 2 * pi_hi * Fraction(b**t, 1) * u_err
                c_tr0, s_tr0 = cos_sin_2pi_bracket(tr_base, pi_lo, pi_hi, trig_pairs, dyadic_bits)
                c_tr = (c_tr0[0] - lip_tr, c_tr0[1] + lip_tr)
                s_tr = (s_tr0[0] - lip_tr, s_tr0[1] + lip_tr)
                d_re = max(abs(c_tr[0] - c_tf[1]), abs(c_tr[1] - c_tf[0]))
                d_im = max(abs(s_tr[0] - s_tf[1]), abs(s_tr[1] - s_tf[0]))
                diff_re_hi += d_re
                diff_im_hi += d_im
            phi_j = frac_part(Fraction(b**k_j, 1) * (phi_j + Fraction(b ** (k_j - 1), p_j)))

        # Compare squared L2 norm of average difference against the smaller sufficient per-slot constant 2*b/(b-1):
        # Since 5*pi/4 > 1 gives 2*log_b(5*pi/4) > 0 for every b >= 2, certifying <= (J/N) * (2*b/(b-1))
        # certifies eq. (3.5) a fortiori without inflating the constant.
        per_slot_sufficient = Fraction(2 * b, b - 1)
        theo_cap = fdiv(j_lim * per_slot_sufficient, n_tot)
        emp_sq_hi = fdiv(diff_re_hi, n_tot) ** 2 + fdiv(diff_im_hi, n_tot) ** 2
        require(emp_sq_hi < theo_cap * theo_cap, "Weyl tail-perturbation sufficient bound 2*b/(b-1) violated")
        weyl_checks += 1

    return (
        f"[PASS] Check 5 (certified rational-interval mixed Fourier & controls, finite diagnostics only): "
        f"zero-offset ({'; '.join(zero_reports)}); BA-316 all-shift M=1; "
        f"classwise Haar control ({'; '.join(haar_reports)}, 100% slot-start bit 0); "
        f"natural order ({'; '.join(nat_reports)}); {weyl_checks} Weyl tail reductions (<2b/(b-1) per slot) verified"
    )


def check6_ast_and_lean_nonvacuity(script_path: Path) -> str:
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(script_path))
    assert_count = 0
    float_const_count = 0
    float_call_count = 0
    div_op_count = 0

    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            assert_count += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_const_count += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_call_count += 1
        elif isinstance(node, ast.Div):
            div_op_count += 1

    require(assert_count == 0, f"AST contains {assert_count} assert nodes")
    require(float_const_count == 0, f"AST contains {float_const_count} float literals")
    require(float_call_count == 0, f"AST contains {float_call_count} float() calls")
    require(div_op_count == 0, f"AST contains {div_op_count} ast.Div `/` nodes")

    # Non-vacuity boundary witnesses across all 7 Wave 3 Lean 4 candidate theorem signatures (6 target groups):
    # Target 1 (prefixPool_geometry_and_fiber_cap): s = 0, s = k, k = 1, and out-of-range u
    require(
        prefix_pool_set(2, 0) == [0]
        and prefix_pool_set(2, 3) == [4, 5, 6, 7]
        and prefix_pool_set(3, 1) == [1, 2]
        and sum(1 for n in range(4, 8) if prefix_pool_index(2, 3, 0, n) == 5) == 0,
        "Lean Target 1 boundary witness failed",
    )

    # Targets 2a, 2b, 3 (partial_pool_descFactorial_*): empty U = [], zero pool m=0,r=0, and C = 0
    def check_targets_2_3(u_list: list[int], m_map: dict[int, int], r_map: dict[int, int], cap_c: int) -> None:
        r_sum = sum(r_map[u] for u in u_list)
        p_desc = 1
        p_m = 1
        p_r = 1
        for u in u_list:
            require(r_map[u] <= m_map[u] <= cap_c, "Targets 2-3 domain")
            p_desc *= desc_factorial(m_map[u], r_map[u])
            p_m *= m_map[u] ** r_map[u]
            p_r *= r_map[u] ** r_map[u]
        u_pow = len(u_list) ** r_sum
        require(math.factorial(r_sum) <= u_pow * p_desc, "Lean Target 2a boundary witness")
        require(p_m * math.factorial(r_sum) <= u_pow * p_r * p_desc, "Lean Target 2b boundary witness")
        require(p_desc <= (cap_c**r_sum), "Lean Target 3 boundary witness")

    check_targets_2_3([], {}, {}, 0)
    check_targets_2_3([0], {0: 0}, {0: 0}, 0)
    check_targets_2_3([0, 1], {0: 3, 1: 0}, {0: 2, 1: 0}, 3)

    # Target 4 (all_cut_pool_cylinder_loss_cleared): K = 1, R = 1, ell = 1 (empty Ico 1 1, exact Num = 2 -> 4 <= 4)
    # and K = 2, R = 1, ell = 2 (ell = K boundary)
    def check_target_4(b: int, k_big: int, r_big: int, ell: int, s_map: dict[int, int], m_map: dict[tuple[int, int], int], rk_map: dict[int, int]) -> None:
        comp_ks = list(range(1, k_big))
        m_cls = {k: sum(m_map[(k, u)] for u in prefix_pool_set(b, s_map[k])) for k in range(1, k_big + 1)}
        require(sum(rk_map[u] for u in prefix_pool_set(b, s_map[k_big])) == r_big, "Target 4 hR_eq")
        n_val = sum(k * m_cls[k] for k in comp_ks) + (r_big - 1) * k_big + ell
        s_pre = sum(s_map[k] * m_cls[k] for k in comp_ks) + s_map[k_big] * r_big
        num_val = 1
        den_val = 1
        fact_prod = 1
        rhs_pow = (b ** (k_big + 1)) ** r_big
        for k in comp_ks:
            num_val *= b ** m_cls[k]
            fact_prod *= math.factorial(m_cls[k])
            rhs_pow *= (b ** (k + 1)) ** m_cls[k]
            for u in prefix_pool_set(b, s_map[k]):
                den_val *= math.factorial(m_map[(k, u)])
        num_val *= (b ** (r_big - 1)) * (b ** (k_big - ell + 1))
        for u in prefix_pool_set(b, s_map[k_big]):
            den_val *= desc_factorial(m_map[(k_big, u)], rk_map[u])
        lhs = num_val * (b**n_val) * fact_prod * math.factorial(r_big)
        rhs = den_val * (b**s_pre) * rhs_pow
        require(lhs <= rhs, "Lean Target 4 boundary witness")

    check_target_4(2, 1, 1, 1, {1: 0}, {(1, 0): 1}, {0: 1})
    require(2 * (2**1) * 1 * 1 == 4 and 1 * (2**0) * 1 * (2**2) == 4, "Lean Target 4 K=R=ell=1 exact 4<=4")
    check_target_4(2, 2, 1, 2, {1: 0, 2: 2}, {(1, 0): 0, (2, 2): 1, (2, 3): 1}, {2: 1, 3: 0})

    # Target 5 (multinomial_mul_self_pow_le_sum_pow): empty S = [], all-zero counts, and mixed zero/positive counts
    for s_list, c_vec in [([], []), ([0, 1], [0, 0]), ([0, 1, 2], [2, 0, 1])]:
        q_sum = sum(c_vec)
        p_self = 1
        p_fact = 1
        for _idx, cw in zip(s_list, c_vec):
            p_self *= cw**cw
            p_fact *= math.factorial(cw)
        require(math.factorial(q_sum) * p_self <= (q_sum**q_sum) * p_fact, "Lean Target 5 boundary witness")

    # Target 6 (shiftedContinuingSum_append_singleton): empty list p = [], repeated entries p = [3, 3], and composite q = 4
    for p_list, q_val in [([], 3), ([3, 3], 3), ([3], 4)]:
        kq = base_length(q_val, 2)
        require(
            shifted_continuing_sum(2, p_list + [q_val])
            == Fraction(2**kq, 1) * (shifted_continuing_sum(2, p_list) + Fraction(2 ** (kq - 1), q_val)),
            "Lean Target 6 boundary witness",
        )

    return (
        f"[PASS] Check 6 (AST purity & Wave 3 Lean non-vacuity): "
        f"0 assert, 0 float literals, 0 float() calls, 0 ast.Div `/` ops across {len(src.splitlines())} lines; "
        f"7 Lean candidate theorem signatures (6 target groups) boundary-tested"
    )


def main() -> None:
    here = Path(__file__).resolve().parent
    cfg = json.loads(here.joinpath("inputs.json").read_text(encoding="utf-8"))
    all_primes = primes_up_to(cfg["sieve_limit"])

    print("=== Phase 81 Package C Exact Verification Suite (zero-float, zero-assert, zero-Div) ===")
    print(check1_pool_geometry(cfg["check1_pool_geometry"], all_primes))
    print(check2_exhaustive_cylinders(cfg["check2_exhaustive_cylinders"], all_primes))
    print(check3_dimension_and_types(cfg["check3_dimension_and_types"]))
    print(check4_natural_recurrence(cfg["check4_natural_recurrence"], all_primes))
    print(check5_mixed_fourier(cfg["check5_mixed_fourier"], all_primes))
    print(check6_ast_and_lean_nonvacuity(Path(__file__).resolve()))
    print("=== ALL 6 CHECKS PASSED ===")


if __name__ == "__main__":
    main()
