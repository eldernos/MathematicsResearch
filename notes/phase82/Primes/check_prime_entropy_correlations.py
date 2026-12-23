#!/usr/bin/env python3
"""Exact integer and certified rational-interval verification suite for
Phase 82, Package E (Prime-order entropy and deterministic correlations).

All computations use Python standard-library exact `int` and `fractions.Fraction`
arithmetic with zero floating-point literals, zero `float(...)` calls, zero
`ast.Div` (`/`) operations, and zero `assert` statements (enforced by Check 5's
embedded AST self-audit). Direct algebraic/separated-interval certifications
(`upper_lhs <= lower_rhs`), interval-consistency cross-checks, and finite
component/Weyl diagnostics are explicitly distinguished. Execution is
deterministic and byte-identical under `python3 -I -B` and `python3 -I -B -O`.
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


def binary_half_pools(k: int, all_primes: list[int]) -> tuple[int, int, dict[int, list[int]]]:
    """Return (s_k, y_k, {u: P_{k, u}}) for b = 2, alpha = 1/2, s_k = floor(k/2)."""
    require(k >= 1, "binary_half_pools domain")
    s_k = k // 2
    y_k = 1 << (k - s_k)
    cls = prime_length_class(2, k, all_primes)
    u_set = prefix_pool_set(2, s_k)
    pools: dict[int, list[int]] = {u: [] for u in u_set}
    for p in cls:
        u = p // y_k
        require(u in pools, "prime pool index out of range")
        pools[u].append(p)
    require(sum(len(v) for v in pools.values()) == len(cls), "pool partition count mismatch")
    return s_k, y_k, pools


def frac_part(q: Fraction) -> Fraction:
    return q - (q.numerator // q.denominator)


def circ_dist(q: Fraction) -> Fraction:
    """Exact distance ||q||_T = min({q}, 1 - {q}) in [0, 1/2]."""
    u = frac_part(q)
    alt = Fraction(1, 1) - u
    return u if u <= alt else alt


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
    """Return strict 6-decimal outward strings [floor(lo*10^6)/10^6, ceil(hi*10^6)/10^6]."""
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


def machin_pi_bracket(pairs: int) -> tuple[Fraction, Fraction]:
    """Certified strict rational bracket (pi_lo, pi_hi) for pi via Machin's identity
    pi = 16 * arctan(1/5) - 4 * arctan(1/239) and (5 + i)^4 * (239 - i) = 114244 * (1 + i).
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


def log2_bracket(terms: int) -> tuple[Fraction, Fraction]:
    """Certified strict rational bracket (ln2_lo, ln2_hi) for ln(2) via
    ln(2) = 2 * artanh(1/3) = sum_{m=0}^{N-1} 2 / ((2m+1)*3^(2m+1)) + R_N
    with 0 < R_N <= 9 / (4*(2N+1)*3^(2N+1)).
    """
    require(terms >= 6, "log2_bracket terms >= 6")
    acc = Fraction(0, 1)
    pow3 = 3
    for m in range(terms):
        acc += Fraction(2, (2 * m + 1) * pow3)
        pow3 *= 9
    lo = acc
    hi = acc + Fraction(9, 4 * (2 * terms + 1) * pow3)
    require(Fraction(693147180, 10**9) < lo < hi < Fraction(693147181, 10**9), "ln(2) sanity")
    return lo, hi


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


def iv_add(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] - b[1], a[1] - b[0])


def iv_mul(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    prods = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(prods), max(prods))


def complex_iv_mul(
    z1: tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]],
    z2: tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]],
) -> tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]:
    re_iv = iv_sub(iv_mul(z1[0], z2[0]), iv_mul(z1[1], z2[1]))
    im_iv = iv_add(iv_mul(z1[0], z2[1]), iv_mul(z1[1], z2[0]))
    return re_iv, im_iv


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


def pool_phase_z(k: int, perm: tuple[int, ...]) -> Fraction:
    """Exact Z_{k, u}(perm) = sum_{t=1}^m 2^((m - t + 2)*k - 1) / perm[t-1] mod 1."""
    m = len(perm)
    acc = Fraction(0, 1)
    for idx, p in enumerate(perm):
        exp = (m - idx + 1) * k - 1
        acc += Fraction(pow(2, exp, p), p)
    return frac_part(acc)


def check1_pool_abundance(cfg: dict, all_primes: list[int], ln2_lo: Fraction, ln2_hi: Fraction) -> str:
    min_k: int = cfg["min_k"]
    max_k: int = cfg["max_k"]
    erdos_k0: int = cfg["erdos_binomial_explicit_min_k"]

    class_checks = 0
    pool_checks = 0
    last_summary = ""

    # Verify Erdos-Kalmar primorial induction base: prod_{p <= X} p <= 4^(X - 1) for 2 <= X <= 128
    primorial = 1
    p_set = set(primes_up_to(128))
    for x in range(2, 129):
        if x in p_set:
            primorial *= x
        require(primorial <= (4 ** (x - 1)), "Erdos-Kalmar primorial bound failed")

    # Universal reverse-Markov lower bound log(2) / (24 - log(2)) > 1/35 at tau_k^(0) = y_k / (6*k)
    lb_35 = fdiv(ln2_lo, Fraction(24, 1) - ln2_lo)
    require(lb_35 > Fraction(1, 35), "ln(2) / (24 - ln(2)) > 1/35 failed")

    for k in range(min_k, max_k + 1):
        s_k, y_k, pools = binary_half_pools(k, all_primes)
        q_k = len(pools)
        m_k = sum(len(v) for v in pools.values())
        require(q_k == (1 << (s_k - 1)) if s_k >= 1 else 1, "Q_k formula mismatch")
        require(q_k * y_k == (1 << (k - 1)) if k >= 2 else 1, "Q_k * y_k == 2^(k-1) mismatch")

        # 1. Finite class prime lower bound on tested range: k * m_k >= 2^(k-1) >= 2^k / 6
        require(k * m_k >= (1 << (k - 1)), f"k * m_k >= 2^(k-1) failed at k={k}")
        require(6 * k * m_k >= (1 << k), f"m_k >= 2^k / (6*k) failed at k={k}")

        # 2. For k >= 13, verify the inline Erdos central-binomial explicit inequality
        # (1/3)*2^k - k*2^(k/2) - k >= (1/6)*2^k without floats (squaring k * 2^(k/2)):
        # Equivalent to: (2^k - 6*k)^2 >= 36 * k^2 * 2^k and 2^k > 6*k.
        if k >= erdos_k0:
            lhs_lin = (1 << k) - 6 * k
            rhs_sq = 36 * k * k * (1 << k)
            if k == 13:
                require(lhs_lin * lhs_lin == 65836996 and rhs_sq == 49840128, "k=13 exact Erdos test integers")
            require(lhs_lin > 0 and lhs_lin * lhs_lin >= rhs_sq, "Erdos binomial explicit k>=13 bound")

        if k >= 3:
            # 3. Montgomery-Vaughan (1973, Thm. 2, eq. (1.10) at q=a=1) strict Brun-Titchmarsh upper bound:
            # m_{k, u} < 2 * y_k / ((k - s_k) * ln 2) <= (4 / ln 2) * (y_k / k).
            bt_cap_strict = fdiv(2 * y_k, (k - s_k) * ln2_hi)
            bt_cap_asymp = fdiv(4 * y_k, k * ln2_hi)
            require(bt_cap_strict <= bt_cap_asymp, "Brun-Titchmarsh cap monotonicity")

            mean_m = Fraction(m_k, q_k)
            tau = fdiv(mean_m, 2)
            tau_0 = Fraction(y_k, 6 * k)
            large_count = 0
            large_count_0 = 0
            max_pool = 0
            for u, p_list in pools.items():
                mu_sz = len(p_list)
                require(0 <= mu_sz <= (y_k // 2), "parity cap m_{k, u} <= y_k / 2")
                require(Fraction(mu_sz, 1) < bt_cap_strict, f"Brun-Titchmarsh pool bound failed at k={k}, u={u}")
                if Fraction(mu_sz, 1) >= tau:
                    large_count += 1
                if Fraction(mu_sz, 1) >= tau_0:
                    large_count_0 += 1
                if mu_sz > max_pool:
                    max_pool = mu_sz
                pool_checks += 1

            # 4. Exact finite reverse-Markov large-pool abundance inequalities at both tau_k^(0) and mean_m / 2:
            m_cap = fdiv(4 * y_k, k * ln2_lo)
            require(Fraction(max_pool, 1) < m_cap, "M_cap upper bound")
            emp_frac_0 = Fraction(large_count_0, q_k)
            require(emp_frac_0 >= lb_35 and emp_frac_0 > Fraction(1, 35), "Proposition 1.2(2) >1/35 bound failed")

            rev_markov_rhs = fdiv(mean_m - tau, m_cap - tau)
            emp_frac = Fraction(large_count, q_k)
            require(emp_frac >= rev_markov_rhs and rev_markov_rhs > Fraction(1, 14), "reverse-Markov pool abundance")

            if k == max_k:
                lo_rm, _ = format_outward_decimal_6(rev_markov_rhs, rev_markov_rhs)
                last_summary = (
                    f"k={k}:Q={q_k},y={y_k},m_k={m_k},max_pool={max_pool},"
                    f"large(>={tau.numerator}/{tau.denominator})={large_count}/{q_k}>=rev_markov({lo_rm})"
                )

        class_checks += 1

    return (
        f"[PASS] Check 1 (E1 pool abundance & reverse-Markov bounds): "
        f"{class_checks} binary classes (k={min_k}..{max_k}) & {pool_checks} pools verified; "
        f"all tested k m_k>=2^(k-1)/k & |L_k(y_k/(6k))|/Q_k>1/35, Erdos binomial k>={erdos_k0}, "
        f"Brun-Titchmarsh m_{{k,u}}<2y_k/((k-s_k)ln2); {last_summary}"
    )


def check2_conditional_fourier(
    cfg: dict,
    all_primes: list[int],
    pi_lo: Fraction,
    pi_hi: Fraction,
    trig_pairs: int,
    dyadic_bits: int,
) -> str:
    inc_offsets = [Fraction(a, b) for a, b in cfg["incoming_offsets"]]
    freqs: list[int] = cfg["frequencies"]
    max_m: int = cfg["max_exact_pool_m"]
    feat_map: dict[tuple[int, int], list[int]] = {
        (fk, fu): f_list for fk, fu, f_list in cfg["featured_large_pools_k_u_freqs"]
    }
    classes_to_scan = sorted(set(cfg["exact_pool_classes"]) | {fk for fk, _fu in feat_map})

    # 1. Exhaustive exact recurrence vs closed-form pool transition across ALL m! permutations of every tested pool,
    # separated upper<=lower certification of Theorem 1.3(1) for m >= 3, and exact algebraic swap equality for m == 2.
    pool_evals = 0
    strict_pair_evals = 0
    exact_m2_evals = 0
    factor_checks = 0
    sample_reports: list[str] = []

    for k in classes_to_scan:
        _, _, pools = binary_half_pools(k, all_primes)
        for u, p_list in pools.items():
            m = len(p_list)
            is_featured = (k, u) in feat_map
            if (k not in cfg["exact_pool_classes"]) and (not is_featured):
                continue
            if m == 0:
                continue
            if m == 1:
                # Singleton pool: deterministic phase shift, exact conditional modulus 1
                p_only = p_list[0]
                for phi_in in inc_offsets:
                    phi_out = frac_part(Fraction(1 << k, 1) * phi_in + Fraction(1 << (2 * k - 1), p_only))
                    lhs_phase = frac_part(phi_out - (Fraction(1 << k, 1) * phi_in + Fraction(1 << (2 * k - 1), p_only)))
                    require(lhs_phase == 0, "singleton pool outgoing offset identity")
                continue
            if m > max_m and not is_featured:
                continue

            perms = list(itertools.permutations(p_list))
            require(len(perms) == math.factorial(m), "permutation count")
            z_phases = [pool_phase_z(k, perm) for perm in perms]
            n_k = (1 << (2 * k - 1)) * ((1 << k) - 1)

            # Verify exact last-pair swap phase difference on adjacent lexicographic permutations perms[0], perms[1]
            require(
                perms[0][:-2] == perms[1][:-2] and perms[0][-2:] == (perms[1][-1], perms[1][-2]),
                "adjacent lexicographic transposition structure",
            )
            require(
                frac_part((z_phases[0] - z_phases[1]) - (Fraction(n_k, perms[0][-2]) - Fraction(n_k, perms[0][-1]))) == 0,
                "exact last-pair swap phase identity failed",
            )

            # Verify exact recurrences perm-by-perm against closed-form Z_{k, u}(perm) across ALL m! permutations
            scale_mk = 1 << (m * k)
            for phi_in in inc_offsets:
                rot_base = Fraction(scale_mk, 1) * phi_in
                for perm, z_val in zip(perms, z_phases):
                    phi_run = phi_in
                    for p_cur in perm:
                        phi_run = frac_part(Fraction(1 << k, 1) * (phi_run + Fraction(1 << (k - 1), p_cur)))
                    phi_closed = frac_part(rot_base + z_val)
                    require(phi_run == phi_closed, "pool outgoing offset recurrence vs closed form mismatch")
                    factor_checks += 1

            # Evaluate Psi_{k, u}(h) and single-pair swap / quadratic bounds across frequencies
            num_pairs = (m * (m - 1)) // 2
            active_freqs = feat_map[(k, u)] if is_featured else freqs
            for h in active_freqs:
                h_phases = [frac_part(Fraction(h, 1) * z_val) for z_val in z_phases]
                psi_re, psi_im, psi_abs = mean_fourier_bracket(h_phases, pi_lo, pi_hi, trig_pairs, dyadic_bits)

                # Exact rational phase factorization at phi_test = 3/7 plus complex interval-consistency cross-check
                if h == 1 and (m <= 4 or is_featured):
                    phi_test = inc_offsets[2]
                    out_phases = [
                        frac_part(Fraction(h * scale_mk, 1) * phi_test + Fraction(h, 1) * z_val)
                        for z_val in z_phases
                    ]
                    for z_val, out_p in zip(z_phases, out_phases):
                        require(
                            out_p == frac_part(Fraction(h, 1) * frac_part(Fraction(scale_mk, 1) * phi_test + z_val)),
                            "exact rational h-phase factorization failed",
                        )
                    out_re, out_im, out_abs = mean_fourier_bracket(out_phases, pi_lo, pi_hi, trig_pairs, dyadic_bits)
                    rot_c, rot_s = cos_sin_2pi_bracket(
                        Fraction(h * scale_mk, 1) * phi_test, pi_lo, pi_hi, trig_pairs, dyadic_bits
                    )
                    prod_re, prod_im = complex_iv_mul((rot_c, rot_s), (psi_re, psi_im))
                    require(
                        max(out_re[0], prod_re[0]) <= min(out_re[1], prod_re[1])
                        and max(out_im[0], prod_im[0]) <= min(out_im[1], prod_im[1])
                        and max(out_abs[0], psi_abs[0]) <= min(out_abs[1], psi_abs[1]),
                        "conditional Fourier factorization interval-consistency check failed",
                    )

                # Certified [pair_bound_lo, pair_bound_hi] over unordered pairs p_a < p_b:
                pair_cos_lo = Fraction(0, 1)
                pair_cos_hi = Fraction(0, 1)
                for idx_a in range(m):
                    p_a = p_list[idx_a]
                    for p_b in p_list[idx_a + 1 :]:
                        half_diff = fdiv(Fraction(h * n_k, p_a) - Fraction(h * n_k, p_b), 2)
                        c_iv, _ = cos_sin_2pi_bracket(half_diff, pi_lo, pi_hi, trig_pairs, dyadic_bits)
                        abs_c_lo = max(Fraction(0, 1), c_iv[0], -c_iv[1])
                        abs_c_hi = max(-c_iv[0], c_iv[1])
                        pair_cos_lo += abs_c_lo
                        pair_cos_hi += abs_c_hi
                pair_bound_lo = fdiv(pair_cos_lo, num_pairs)
                pair_bound_hi = fdiv(pair_cos_hi, num_pairs)

                theta_phases = [frac_part(Fraction(h * n_k, p_a)) for p_a in p_list]
                z_re, z_im, _ = mean_fourier_bracket(theta_phases, pi_lo, pi_hi, trig_pairs, dyadic_bits)
                z_sq_lo, z_sq_hi = iv_abs_sq_bracket(z_re, z_im)
                quad_bound_lo = Fraction(3, 4) + fdiv(z_sq_lo, 4)
                quad_bound_hi = Fraction(3, 4) + fdiv(z_sq_hi, 4)
                require(quad_bound_lo <= quad_bound_hi, "quadratic bracket order")

                # Direct separated upper<=lower certification against quadratic bound for ALL 83 cases:
                require(
                    pair_bound_hi <= quad_bound_lo and psi_abs[1] <= quad_bound_lo,
                    "separated upper<=lower quadratic bound failed",
                )
                if m == 2:
                    # For m = 2, the two permutations form a single transposition pair, so |Psi| == pair_bound algebraically
                    require(
                        frac_part(
                            Fraction(h, 1) * (z_phases[0] - z_phases[1])
                            - (Fraction(h * n_k, p_list[0]) - Fraction(h * n_k, p_list[1]))
                        )
                        == 0,
                        "m=2 exact algebraic swap equality failed",
                    )
                    require(
                        max(psi_abs[0], pair_bound_lo) <= min(psi_abs[1], pair_bound_hi),
                        "m=2 norm vs pair interval consistency failed",
                    )
                    exact_m2_evals += 1
                else:
                    # For m >= 3, certify strict separated upper<=lower inequality psi_abs[1] <= pair_bound_lo
                    require(psi_abs[1] <= pair_bound_lo, "m>=3 separated upper<=lower pair-swap bound failed")
                    strict_pair_evals += 1

                pool_evals += 1

                if (k, u, h) in ((7, 6, 1), (8, 13, 1), (10, 18, 1)):
                    lo_s, hi_s = format_outward_decimal_6(psi_abs[0], psi_abs[1])
                    sample_reports.append(f"(k={k},u={u},m={m},h={h}):[{lo_s},{hi_s}]")

    require(pool_evals == strict_pair_evals + exact_m2_evals, "pool evaluation partition mismatch")

    # 2. Finite rational support obstruction: exact least period D_{k, u} and Parseval floor >= 1 / m!
    pk, pu = cfg["periodicity_pool_k_u"]
    _, _, p_pools = binary_half_pools(pk, all_primes)
    per_list = p_pools[pu]
    m_per = len(per_list)
    d_ku = 1
    for p in per_list:
        d_ku *= p
    per_perms = list(itertools.permutations(per_list))
    per_z = [pool_phase_z(pk, perm) for perm in per_perms]
    atom_counts: dict[Fraction, int] = {}
    for z_val in per_z:
        require(z_val.denominator == d_ku, "every atom must have exact reduced denominator D_{k, u}")
        atom_counts[z_val] = atom_counts.get(z_val, 0) + 1
        for q_mult in (1, -1, 2, 5):
            require(frac_part(Fraction(q_mult * d_ku, 1) * z_val) == 0, "Psi(q * D_{k,u}) == 1 phase")
        for h_base in (1, 3, 7):
            require(
                frac_part(Fraction(h_base + d_ku, 1) * z_val) == frac_part(Fraction(h_base, 1) * z_val),
                "D_{k, u}-periodicity phase",
            )
    m_fact = math.factorial(m_per)
    parseval_l2 = sum(Fraction(cnt * cnt, m_fact * m_fact) for cnt in atom_counts.values())
    require(
        len(atom_counts) == m_fact and parseval_l2 == Fraction(1, m_fact),
        "distinct CRT pool atoms & exact Parseval floor 1/m!",
    )

    # 3. Finite component checks for Theorem 1.3(2)-(3): non-vacuous Kusmin-Landau second-difference sums
    # (including terminal increment n = X + L_2 - 1 and separated sum_abs_hi <= 1/Lambda_- < L_2) & Fejer arc majorant.
    kl_checks = 0
    for k_kl, u_kl, xi_kl, d1_kl, d2_kl in cfg["kusmin_landau_cases"]:
        s_kl = k_kl // 2
        y_kl = 1 << (k_kl - s_kl)
        x_start = u_kl * y_kl
        n_len = y_kl - d1_kl - d2_kl
        require(n_len >= 4, "Kusmin-Landau non-empty range")
        m_num = xi_kl * (1 << (2 * k_kl - 1)) * ((1 << k_kl) - 1)

        def d2_func(n_pt: int) -> Fraction:
            return (
                Fraction(m_num, n_pt + d1_kl + d2_kl)
                - Fraction(m_num, n_pt + d1_kl)
                - Fraction(m_num, n_pt + d2_kl)
                + Fraction(m_num, n_pt)
            )

        lam_minus = Fraction(2 * xi_kl * d1_kl * d2_kl, 1 << k_kl)
        lam_plus = Fraction(48 * xi_kl * d1_kl * d2_kl, 1 << k_kl)
        require(lam_plus < Fraction(1, 2), "Kusmin-Landau lambda_+ < 1/2 domain")
        prev_abs_delta: Fraction | None = None
        phases_kl: list[Fraction] = []
        for idx_n in range(n_len):
            n_cur = x_start + idx_n
            phases_kl.append(d2_func(n_cur))
            # Check EVERY increment 0 <= idx_n < n_len, including terminal n = X + L_2 - 1
            delta_n = d2_func(n_cur + 1) - d2_func(n_cur)
            require(delta_n < 0, "second-difference step must be negative")
            abs_d = -delta_n
            require(lam_minus <= abs_d < lam_plus, "second-difference derivative bracket")
            if prev_abs_delta is not None:
                require(abs_d < prev_abs_delta, "strict monotonicity of |delta_n|")
            prev_abs_delta = abs_d

        re_kl, im_kl, abs_kl = mean_fourier_bracket(phases_kl, pi_lo, pi_hi, trig_pairs, dyadic_bits)
        _ = (re_kl, im_kl)
        sum_abs_hi = abs_kl[1] * n_len
        kl_cap = fdiv(1, lam_minus)
        require(kl_cap < Fraction(n_len, 1), "Kusmin-Landau cap must be non-vacuous (< n_len)")
        require(sum_abs_hi <= kl_cap, "Kusmin-Landau separated sum_abs_hi <= 1/Lambda_- bound violated")
        kl_checks += 1

    # Fejer arc majorant component check: exact square-convolution nonnegativity + interior grid majorant > 1
    m_fej, grid_n = cfg["fejer_majorant_M_and_grid"]
    for ell_signed in range(-(m_fej - 1), m_fej):
        conv_cnt = sum(1 for a_i in range(m_fej) for b_i in range(m_fej) if a_i - b_i == ell_signed)
        require(conv_cnt == m_fej - abs(ell_signed), "Fejer kernel square-convolution nonnegativity identity")
    delta_fej = Fraction(1, 2 * m_fej)
    arc_nodes = 0
    for g_idx in range(grid_n):
        x_pt = Fraction(g_idx, grid_n)
        acc_lo = Fraction(1, 1)
        for ell in range(1, m_fej):
            weight = Fraction(m_fej - ell, m_fej)
            c_iv, _ = cos_sin_2pi_bracket(Fraction(ell, 1) * x_pt, pi_lo, pi_hi, trig_pairs, dyadic_bits)
            acc_lo += 2 * weight * c_iv[0]
        maj_lo = fdiv(5, 2 * m_fej) * acc_lo
        if circ_dist(x_pt) < delta_fej:
            require(maj_lo > Fraction(1, 1), "Fejer majorant >= 1 on arc failed")
            arc_nodes += 1
    require(arc_nodes == 19, "expected 19 interior arc nodes on 160-grid at M=8")

    return (
        f"[PASS] Check 2 (E1 conditional outgoing-offset Fourier law & rational-support barrier): "
        f"{pool_evals} (pool,h) bounds ({strict_pair_evals} m>=3 upper<=lower + {exact_m2_evals} m=2 exact swap) "
        f"& {factor_checks} all-perm transitions verified; D_{{7,4}}={d_ku} least-period & Parseval=1/{m_fact} exact; "
        f"{kl_checks} non-vacuous Kusmin-Landau & {arc_nodes}/{grid_n}-node Fejer component checks; "
        f"samples {' '.join(sample_reports)}"
    )


def check3_entropy_obstructions_and_bridge(
    cfg: dict,
    all_primes: list[int],
    pi_lo: Fraction,
    pi_hi: Fraction,
    trig_pairs: int,
    dyadic_bits: int,
) -> str:
    # 1. Exact shift-1 escape T_2(K_{1/2}) not subset K_{1/2}:
    # Every completion of admissible prefix (2, 3, 5, 7) has alpha_4 = 4103/3360 ({alpha_4} = 743/3360) and
    # Tail_4 in (2^(-11), 2^(-10)), so {U_2} lies in I cap K_{1/2} with I = (47657/215040, 23881/107520) subset (1/6, 1/4),
    # while T_2({U_2}) = 2*{U_2} lies in 2*I = (47657/107520, 23881/53760) subset (1/4, 91/96), disjoint from K_{1/2}.
    p_b1 = cfg["non_invariance_branch_p1_2"] + [5, 7]
    s_b1 = [0, 2, 4, 7, 10]
    alpha4 = sum(
        (Fraction(1 << (base_length(p_b1[i], 2) - 1), p_b1[i] * (1 << s_b1[i])) for i in range(4)),
        Fraction(0, 1),
    )
    require(alpha4 == Fraction(4103, 3360) and frac_part(alpha4) == Fraction(743, 3360), "alpha4 exact 4103/3360")
    u_lo = alpha4 - Fraction(1, 1) + Fraction(1, 1 << 11)
    u_hi = alpha4 - Fraction(1, 1) + Fraction(1, 1 << 10)
    require(
        u_lo == Fraction(47657, 215040)
        and u_hi == Fraction(23881, 107520)
        and Fraction(1, 6) < u_lo < u_hi < Fraction(1, 4),
        "(2,3,5,7) cylinder interval I inside (1/6, 1/4)",
    )
    t2_lo = 2 * u_lo
    t2_hi = 2 * u_hi
    require(Fraction(1, 4) < t2_lo < t2_hi < Fraction(91, 96), "T_2(I cap K_{1/2}) escapes K_{1/2} at shift t=1")

    # 2. Exact all-shift intra-pool phase identity (2.4) across classes 2..5 (using reversed pool orderings):
    shift_checks = 0
    phi_in = Fraction(0, 1)
    for k in cfg["intra_pool_expansion_classes"]:
        _, _, pools = binary_half_pools(k, all_primes)
        for _u, p_list in pools.items():
            if not p_list:
                continue
            perm = list(reversed(p_list))
            phi_pool_start = phi_in
            phi_slot = phi_pool_start
            for q_idx, pi_q in enumerate(perm, start=1):
                for r in range(k):
                    direct_phase = frac_part(Fraction(1 << r, 1) * (phi_slot + Fraction(1 << (k - 1), pi_q)))
                    dilated_pool_term = Fraction(1 << ((q_idx - 1) * k + r), 1) * phi_pool_start
                    intra_sum = Fraction(0, 1)
                    for i_prev in range(1, q_idx):
                        exp_i = (q_idx - i_prev + 1) * k - 1 + r
                        intra_sum += Fraction(1 << exp_i, perm[i_prev - 1])
                    cur_term = Fraction(1 << (k - 1 + r), pi_q)
                    expanded_phase = frac_part(dilated_pool_term + intra_sum + cur_term)
                    require(direct_phase == expanded_phase, "(2.4) intra-pool all-shift expansion failed")
                    shift_checks += 1
                phi_slot = frac_part(Fraction(1 << k, 1) * (phi_slot + Fraction(1 << (k - 1), pi_q)))
            phi_in = phi_slot

    # 3. Decoupled controls A1 (BA-316 slot cancellation) & A2 (decoupled pool-boundary uniform / top-half zero buffer):
    y1_a1 = Fraction(1, 6)
    require(frac_part(Fraction(2, 3)) == Fraction(2, 3) and y1_a1 * 4 == Fraction(2, 3), "A1 orbit recurrence defect 2/3")
    for p_a1 in prime_length_class(2, 5, all_primes):
        tilde_phi = frac_part(-Fraction(1 << 4, p_a1))
        require(frac_part(tilde_phi + Fraction(1 << 4, p_a1)) == 0, "A1 slot cancellation")

    # Certify exact vanishing of uniform torsion Fourier modes 1 <= h < D via uniform subgroup coset multiplicity
    # (plus interval-consistency enclosure cross-check):
    d_mod: int = cfg["pool_boundary_modulus"]
    for h_mode in range(1, d_mod):
        g_div = math.gcd(h_mode, d_mod)
        ord_sub = d_mod // g_div
        require(ord_sub >= 2, "nontrivial subgroup order >= 2")
        res_hist: dict[int, int] = {}
        for a in range(d_mod):
            r_mod = (h_mode * a) % d_mod
            res_hist[r_mod] = res_hist.get(r_mod, 0) + 1
        require(
            len(res_hist) == ord_sub and all(cnt == g_div for cnt in res_hist.values()),
            "exact uniform subgroup coset partition for geometric-sum vanishing",
        )
        grid_phases = [Fraction(h_mode * a, d_mod) for a in range(d_mod)]
        re_g, im_g, _ = mean_fourier_bracket(grid_phases, pi_lo, pi_hi, trig_pairs, dyadic_bits)
        require(re_g[0] <= 0 <= re_g[1] and im_g[0] <= 0 <= im_g[1], "torsion mode interval-consistency check")

    half_cancel_primes = 0
    for k in cfg["half_cancel_classes"]:
        s_k, _, pools = binary_half_pools(k, all_primes)
        require(k >= 4 and s_k >= 2, "half_cancel_classes requires k >= 4, s_k >= 2")
        top_zeros_cap = Fraction(1, 1 << (s_k - 2))
        shift_buf = Fraction(1, 1 << (s_k - 1))
        tail_cap = Fraction(1, 1 << k)
        for u, p_list in pools.items():
            phi_half = frac_part(shift_buf - Fraction(1 << (s_k - 1), u))
            for p in p_list:
                base_rem = frac_part(phi_half + Fraction(1 << (k - 1), p))
                require(
                    Fraction(0, 1) < base_rem and base_rem + tail_cap < top_zeros_cap,
                    f"Phi^half top-(s_k-2) zeros lock failed at k={k}, u={u}, p={p}",
                )
                half_cancel_primes += 1

    # 4. Classwise-uniform rational control B (Phi^haar = (p - 2^(k-1)) / 2^(k-1)) across Omega_{1/2}:
    haar_summaries: list[str] = []
    for k in cfg["haar_pool_midpoint_classes"]:
        s_k, y_k, pools = binary_half_pools(k, all_primes)
        require(s_k >= 2, "haar_pool_midpoint_classes requires s_k >= 2")
        u_mid = 3 * (1 << (s_k - 2))
        require(u_mid * y_k == 3 * (1 << (k - 2)), "exact pool boundary at 3 * 2^(k-2)")

        scale_prev = 1 << (k - 1)
        tail_cap_h = Fraction(1, 1 << k)
        cls_lt_count = 0
        cls_tot_count = 0
        for u, p_list in pools.items():
            for p in p_list:
                phi_h = Fraction(p - scale_prev, scale_prev)
                comb_h = frac_part(phi_h + Fraction(scale_prev, p))
                require(
                    Fraction(0, 1) < comb_h and comb_h + tail_cap_h < Fraction(1, 2),
                    "Control B slot-start bit 0 with tail margin failed",
                )
                cls_tot_count += 1
                if u < u_mid:
                    require(phi_h < Fraction(1, 2), "first-half pool prime must have Phi^haar < 1/2")
                    cls_lt_count += 1
                else:
                    require(phi_h > Fraction(1, 2), "second-half odd pool prime must have Phi^haar > 1/2")
        r_mid_draws = sum(len(pools[u]) for u in pools if u < u_mid)
        require(
            r_mid_draws == cls_lt_count and Fraction(cls_lt_count, cls_tot_count) < Fraction(3, 5),
            "alpha=0 vs alpha=1/2 intra-class midpoint contrast failed",
        )

        if k == cfg["haar_pool_midpoint_classes"][-1]:
            mid_cut = u_mid * y_k
            end_cut = (1 << k) - 1
            mid_tot = 0
            mid_lt = 0
            end_tot = 0
            end_lt = 0
            for p in all_primes:
                if p > end_cut:
                    break
                kp = base_length(p, 2)
                ap = 1 << (kp - 1)
                lt = (p - ap) * 2 < ap
                end_tot += 1
                if lt:
                    end_lt += 1
                if p < mid_cut:
                    mid_tot += 1
                    if lt:
                        mid_lt += 1
            require(
                Fraction(mid_lt, mid_tot) > Fraction(13, 20)
                and abs(Fraction(end_lt, end_tot) - Fraction(1, 2)) < Fraction(1, 100),
                "Omega_{1/2} invariant midpoint pool-cut skew failed",
            )
            haar_summaries.append(f"k={k}:mid={mid_lt}/{mid_tot}_vs_end={end_lt}/{end_tot}")

    # 5. Exhaustive verification of aligned <= sliding block counts on (2,10), (3,9), (4,8)
    # and separated upper<=lower evaluation of Fejer convolution polynomials P_M^-(x) <= 1_{[1/2,1)}(x) <= P_M^+(x)
    al_sl_checks = 0
    for l_blk, m_len in cfg["aligned_vs_sliding_cases"]:
        q_blk = m_len // l_blk
        m_win = m_len - l_blk + 1
        for bits in itertools.product((0, 1), repeat=m_len):
            al_counts: dict[tuple[int, ...], int] = {}
            sl_counts: dict[tuple[int, ...], int] = {}
            for t_b in range(q_blk):
                w = bits[t_b * l_blk : (t_b + 1) * l_blk]
                al_counts[w] = al_counts.get(w, 0) + 1
            for i_s in range(m_win):
                w = bits[i_s : i_s + l_blk]
                sl_counts[w] = sl_counts.get(w, 0) + 1
            for w, c_al in al_counts.items():
                c_sl = sl_counts.get(w, 0)
                require(c_al <= c_sl, "c_w^al <= c_w^sl violated")
                require(
                    Fraction(c_al, q_blk) <= Fraction(l_blk * c_sl, m_win),
                    "P_al(w) <= L * P_sl(w) violated",
                )
            al_sl_checks += 1

    inv_pi_iv = (fdiv(1, pi_hi), fdiv(1, pi_lo))
    c8_hi = fdiv(2, pi_lo) * sum((Fraction(9 - h, 9 * h) for h in range(1, 9)), Fraction(0, 1))
    require(c8_hi < Fraction(31, 25), "c_8 < 1.24 bound failed")

    grid_g: int = cfg["fejer_bridge_grid"]
    fejer_poly_checks = 0
    for h0 in cfg["fejer_bridge_bandwidths"]:
        m_deg = h0 + 1
        d_lo, _ = sqrt_fraction_bracket(Fraction(1, 8 * m_deg), Fraction(1, 8 * m_deg), 10**4)
        require(Fraction(0, 1) < d_lo < Fraction(1, 4), "Fejer bridge delta range")
        err_val = 2 * d_lo + fdiv(1, 4 * m_deg * d_lo)
        if h0 >= 8:
            require(err_val < Fraction(1, 2), "Fejer bandwidth H0>=8 smoothing allowance < 1/2 failed")

        w0 = Fraction(1, 4) - d_lo
        tail_allow = fdiv(1, 4 * m_deg * d_lo)
        coeff_ivs: list[tuple[Fraction, Fraction]] = []
        for h in range(1, h0 + 1):
            _, sin_hw_iv = cos_sin_2pi_bracket(Fraction(h, 1) * w0, pi_lo, pi_hi, trig_pairs, dyadic_bits)
            scale_h = Fraction(2 * (m_deg - h), m_deg * h)
            coeff_iv = iv_mul((scale_h * sin_hw_iv[0], scale_h * sin_hw_iv[1]), inv_pi_iv)
            cap_h = fdiv(scale_h, pi_lo)
            require(max(-coeff_iv[0], coeff_iv[1]) <= cap_h + Fraction(1, 1 << 40), "Fejer polynomial mode bound")
            coeff_ivs.append(coeff_iv)

        base_mean = (2 * w0, 2 * w0)
        for g_idx in range(grid_g):
            x_pt = Fraction(g_idx, grid_g)
            g_minus_iv = base_mean
            g_comp_iv = base_mean
            for h, coeff_iv in enumerate(coeff_ivs, start=1):
                c_min_iv, _ = cos_sin_2pi_bracket(
                    Fraction(h, 1) * (x_pt - Fraction(3, 4)), pi_lo, pi_hi, trig_pairs, dyadic_bits
                )
                c_cmp_iv, _ = cos_sin_2pi_bracket(
                    Fraction(h, 1) * (x_pt - Fraction(1, 4)), pi_lo, pi_hi, trig_pairs, dyadic_bits
                )
                g_minus_iv = iv_add(g_minus_iv, iv_mul(coeff_iv, c_min_iv))
                g_comp_iv = iv_add(g_comp_iv, iv_mul(coeff_iv, c_cmp_iv))
            p_min_hi = g_minus_iv[1] - tail_allow
            q_min_hi = g_comp_iv[1] - tail_allow
            p_maj_lo = Fraction(1, 1) - q_min_hi
            ind_val = Fraction(1, 1) if x_pt >= Fraction(1, 2) else Fraction(0, 1)
            require(p_min_hi <= ind_val <= p_maj_lo, f"Fejer minorant<=1_I<=majorant failed at H0={h0}, x={x_pt}")
            fejer_poly_checks += 1

    return (
        f"[PASS] Check 3 (E2 non-invariance, obstructions, controls & Fejer bridge): "
        f"T_2(I cap K_{{1/2}}) in ({t2_lo},{t2_hi}) disjoint from K_{{1/2}}; "
        f"{shift_checks} all-shift intra-pool expansions; "
        f"Control A2 ({half_cancel_primes} primes buffered despite exact D={d_mod} zero pool modes); "
        f"Control B ({' '.join(haar_summaries)}); {al_sl_checks} aligned<=sliding & {fejer_poly_checks} Fejer poly checks"
    )


def check4_coupled_weyl_comparison(
    cfg: dict,
    all_primes: list[int],
    pi_lo: Fraction,
    pi_hi: Fraction,
    trig_pairs: int,
    dyadic_bits: int,
) -> str:
    k_cmp: int = cfg["kernel_comparison_k"]
    shifts_cmp: list[int] = cfg["kernel_comparison_shifts"]
    s_cmp, _, pools_cmp = binary_half_pools(k_cmp, all_primes)
    cls_cmp = prime_length_class(2, k_cmp, all_primes)
    first_pool_u = min(pools_cmp.keys())
    first_pool = pools_cmp[first_pool_u]
    p_first_nat = cls_cmp[0]

    # 1. Compare top-half & bottom-half single-slot kernel |K_{2, k, 1}^{(alpha)}(1, r)| across alpha = 0, 1/2, 1
    # retaining incoming phase Phi_{M_{k-1}}:
    k0_r2_str = ""
    khalf_r2_str = ""
    for r in shifts_cmp:
        phases_a0 = [Fraction(1 << (k_cmp - 1 + r), p) for p in cls_cmp]
        phases_ahalf = [Fraction(1 << (k_cmp - 1 + r), p) for p in first_pool]
        phases_a1 = [Fraction(1 << (k_cmp - 1 + r), p_first_nat)]

        _, _, abs_a0 = mean_fourier_bracket(phases_a0, pi_lo, pi_hi, trig_pairs, dyadic_bits)
        _, _, abs_ahalf = mean_fourier_bracket(phases_ahalf, pi_lo, pi_hi, trig_pairs, dyadic_bits)
        _, _, abs_a1 = mean_fourier_bracket(phases_a1, pi_lo, pi_hi, trig_pairs, dyadic_bits)

        require(abs_a1[0] <= Fraction(1, 1) <= abs_a1[1], "alpha=1 kernel modulus 1")

        if r <= s_cmp - 3:
            require(abs_ahalf[0] > Fraction(9, 10), f"alpha=1/2 top-half frozen kernel failed at r={r}")
        if r == 2:
            require(abs_a0[1] < Fraction(1, 2) and abs_ahalf[0] > Fraction(9, 10), "alpha=0 vs 1/2 separation at r=2")
            lo0, hi0 = format_outward_decimal_6(abs_a0[0], abs_a0[1])
            loh, hih = format_outward_decimal_6(abs_ahalf[0], abs_ahalf[1])
            k0_r2_str = f"[{lo0},{hi0}]"
            khalf_r2_str = f"[{loh},{hih}]"

    # 1b. Exhaustive 3-regime comparison (alpha = 0: 120 perms, alpha = 1/2: 12 perms, alpha = 1: 1 perm):
    # modulus of the conditional expectation E_{P_alpha}[(1/5) sum_{r=0}^4 M_{2,5}(1, r) | Phi_6^nat].
    phi_pre5 = Fraction(0, 1)
    for p_pre in all_primes[:6]:
        kp_pre = base_length(p_pre, 2)
        phi_pre5 = frac_part(Fraction(1 << kp_pre, 1) * (phi_pre5 + Fraction(1 << (kp_pre - 1), p_pre)))
    _, _, pools5 = binary_half_pools(5, all_primes)
    cls5 = prime_length_class(2, 5, all_primes)
    perms5_a0 = list(itertools.permutations(cls5))
    perms5_ahalf = [p_a + p_b for p_a in itertools.permutations(pools5[2]) for p_b in itertools.permutations(pools5[3])]
    perms5_a1 = [tuple(cls5)]
    require(len(perms5_a0) == 120 and len(perms5_ahalf) == 12 and len(perms5_a1) == 1, "k=5 regime sizes")

    reg5_strs: list[str] = []
    for lbl, p_set5 in (("0", perms5_a0), ("1/2", perms5_ahalf), ("1", perms5_a1)):
        all_phases5: list[Fraction] = []
        for perm5 in p_set5:
            phi_run5 = phi_pre5
            for p5 in perm5:
                for r5 in range(5):
                    all_phases5.append(frac_part(Fraction(1 << r5, 1) * (phi_run5 + Fraction(16, p5))))
                phi_run5 = frac_part(Fraction(32, 1) * (phi_run5 + Fraction(16, p5)))
        _, _, abs5 = mean_fourier_bracket(all_phases5, pi_lo, pi_hi, trig_pairs, dyadic_bits)
        lo5, hi5 = format_outward_decimal_6(abs5[0], abs5[1])
        reg5_strs.append(f"a={lbl}:[{lo5},{hi5}]")

    # 2. Deterministic natural prime order (alpha = 1): evaluate coupled mixed Weyl terms M_{2, k}^{nat}(1; r)
    # retaining the exact deterministic incoming phase Phi_{M_{k-1}}^{nat} across multiple shifts r.
    max_nat_k = max(cfg["natural_mixed_classes"])
    off_primes: list[int] = []
    off_res: list[int] = []
    scale80 = 1 << 80
    nat_shift_reports: list[str] = []

    for k in range(1, max_nat_k + 1):
        cls = prime_length_class(2, k, all_primes)
        b_k = 1 << k
        b_2k_1 = 1 << (2 * k - 1)
        shifts_to_eval = cfg["natural_mixed_shifts_for_k10"] if k == max_nat_k else [0]
        acc_re_lo = {r: Fraction(0, 1) for r in shifts_to_eval}
        acc_re_hi = {r: Fraction(0, 1) for r in shifts_to_eval}
        acc_im_lo = {r: Fraction(0, 1) for r in shifts_to_eval}
        acc_im_hi = {r: Fraction(0, 1) for r in shifts_to_eval}

        cls_start_primes = list(off_primes)
        cls_start_res = list(off_res)

        for m_idx, p in enumerate(cls, start=1):
            if k <= 8 and m_idx <= 10:
                phi_direct = frac_part(sum((Fraction(r_i, p_i) for r_i, p_i in zip(off_res, off_primes)), Fraction(0, 1)))
                phi_cls_start = frac_part(
                    sum((Fraction(r_i, p_i) for r_i, p_i in zip(cls_start_res, cls_start_primes)), Fraction(0, 1))
                )
                tri_sum = Fraction(1 << ((m_idx - 1) * k), 1) * phi_cls_start
                for i_prev in range(1, m_idx):
                    p_prev = cls[i_prev - 1]
                    exp_prev = (m_idx - i_prev + 1) * k - 1
                    tri_sum += Fraction(pow(2, exp_prev, p_prev), p_prev)
                require(frac_part(tri_sum) == phi_direct, "E3 retained pre-class phase triangular identity")

            for r in shifts_to_eval:
                mult_r = 1 << r
                sum_lo = 0
                sum_hi = 0
                for r_i, p_i in zip(off_res, off_primes):
                    rem_ir = (r_i * mult_r) % p_i
                    num_sc = rem_ir * scale80
                    q_fl = num_sc // p_i
                    sum_lo += q_fl
                    sum_hi += q_fl + (1 if (num_sc % p_i != 0) else 0)

                psi_rem = (1 << (k - 1 + r)) % p
                psi_sc = psi_rem * scale80
                psi_fl = psi_sc // p
                tot_lo = sum_lo + psi_fl
                tot_hi = sum_hi + psi_fl + (1 if (psi_sc % p != 0) else 0)

                if (tot_lo // scale80) == (tot_hi // scale80):
                    x_lo = Fraction(tot_lo % scale80, scale80)
                    x_hi = Fraction(tot_hi % scale80, scale80)
                    c1, s1 = cos_sin_2pi_bracket(x_lo, pi_lo, pi_hi, trig_pairs, dyadic_bits)
                    c2, s2 = cos_sin_2pi_bracket(x_hi, pi_lo, pi_hi, trig_pairs, dyadic_bits)
                    lip = 8 * (x_hi - x_lo)
                    c_iv = (min(c1[0], c2[0]) - lip, max(c1[1], c2[1]) + lip)
                    s_iv = (min(s1[0], s2[0]) - lip, max(s1[1], s2[1]) + lip)
                else:
                    ex_phi = frac_part(
                        sum(
                            (Fraction((r_i * mult_r) % p_i, p_i) for r_i, p_i in zip(off_res, off_primes)),
                            Fraction(0, 1),
                        )
                    )
                    c_iv, s_iv = cos_sin_2pi_bracket(
                        ex_phi + Fraction(psi_rem, p), pi_lo, pi_hi, trig_pairs, dyadic_bits
                    )

                acc_re_lo[r] += c_iv[0]
                acc_re_hi[r] += c_iv[1]
                acc_im_lo[r] += s_iv[0]
                acc_im_hi[r] += s_iv[1]

            off_res = [(r_i * b_k) % p_i for r_i, p_i in zip(off_res, off_primes)]
            if p != 2:
                off_primes.append(p)
                off_res.append(b_2k_1 % p)

        if k == max_nat_k:
            m_cls = len(cls)
            for r in shifts_to_eval:
                re_iv = (fdiv(acc_re_lo[r], m_cls), fdiv(acc_re_hi[r], m_cls))
                im_iv = (fdiv(acc_im_lo[r], m_cls), fdiv(acc_im_hi[r], m_cls))
                sq_lo, sq_hi = iv_abs_sq_bracket(re_iv, im_iv)
                abs_iv = sqrt_fraction_bracket(sq_lo, sq_hi, 10**7)
                alo, ahi = format_outward_decimal_6(abs_iv[0], abs_iv[1])
                nat_shift_reports.append(f"r={r}:[{alo},{ahi}]")

    # 3. Lag-1 exact non-deletion control: {Phi_{j-1}^{nat} - Phi_{j-1}^{lag1}} == {2^{k_{j-1}} * Phi_{j-2}^{nat}}
    # has exact reduced denominator prod_{2 <= i <= j-2} p_i across all 4 <= j <= max_J (exact arithmetic non-deletion,
    # while individual residues can still cancel nearly mod 1, e.g. 1/1000 < ||Delta_41^(1)||_T < 11/10000 at j = 42).
    lag_max_j: int = cfg["lag1_truncation_max_J"]
    nat_ps = all_primes[:lag_max_j]
    phi_hist: list[Fraction] = [Fraction(0, 1)]
    for p in nat_ps:
        kp = base_length(p, 2)
        phi_hist.append(frac_part(Fraction(1 << kp, 1) * (phi_hist[-1] + Fraction(1 << (kp - 1), p))))

    lag1_checks = 0
    expected_den = 1
    for j_slot in range(4, lag_max_j + 1):
        p_newly_old = nat_ps[j_slot - 3]
        if p_newly_old != 2:
            expected_den *= p_newly_old
        k_prev = base_length(nat_ps[j_slot - 2], 2)
        phi_true = phi_hist[j_slot - 1]
        phi_lag1 = frac_part(Fraction(1 << (2 * k_prev - 1), nat_ps[j_slot - 2]))
        diff_mod1 = frac_part(phi_true - phi_lag1)
        expected_rem = frac_part(Fraction(1 << k_prev, 1) * phi_hist[j_slot - 2])
        require(diff_mod1 == expected_rem, "lag-1 phase remainder identity failed")
        require(diff_mod1.denominator == expected_den and diff_mod1 != 0, "lag-1 omitted history denominator collapse")
        if j_slot == 42:
            cd42 = circ_dist(diff_mod1)
            require(
                Fraction(1, 1000) < cd42 < Fraction(11, 10000),
                "j=42 near-cancellation witness for non-deletion vs metric distance",
            )
        lag1_checks += 1

    # 4. All-shift tail-free coupled Weyl evaluation tilde_W_N(1; U_2^nat) up to J = 32 slots (finite diagnostic)
    j_weyl: int = cfg["all_shift_weyl_J"]
    weyl_phases: list[Fraction] = []
    for idx_j in range(j_weyl):
        p_cur = all_primes[idx_j]
        k_cur = base_length(p_cur, 2)
        phi_in_j = phi_hist[idx_j]
        for r in range(k_cur):
            weyl_phases.append(frac_part(Fraction(1 << r, 1) * (phi_in_j + Fraction(1 << (k_cur - 1), p_cur))))
    _, _, w_abs = mean_fourier_bracket(weyl_phases, pi_lo, pi_hi, trig_pairs, dyadic_bits)
    w_lo, w_hi = format_outward_decimal_6(w_abs[0], w_abs[1])

    return (
        f"[PASS] Check 4 (E3 coupled mixed Weyl term across alpha=0,1/2,1 & lag-1 non-deletion, finite diagnostics only): "
        f"k=5_allshift({' '.join(reg5_strs)}); "
        f"k={k_cmp},r=2 |K^(0)|={k0_r2_str} vs frozen |K^(1/2)|={khalf_r2_str} vs |K^(1)|=1; "
        f"M_{{2,{max_nat_k}}}^nat(1;r) ({' '.join(nat_shift_reports)}); "
        f"all-shift |tilde_W_{len(weyl_phases)}(1)| in [{w_lo},{w_hi}]; "
        f"{lag1_checks} lag-1 omitted-history primorial denominators certified"
    )


def check5_ast_purity(script_path: Path) -> str:
    raw = script_path.read_bytes()
    require(b"\r" not in raw, "script contains CR bytes (must be pure LF)")
    src = raw.decode("utf-8")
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

    return (
        f"[PASS] Check 5 (AST & LF purity self-audit): "
        f"0 assert, 0 float literals, 0 float() calls, 0 ast.Div `/` ops, 0 CR bytes across {len(src.splitlines())} lines"
    )


def main() -> None:
    here = Path(__file__).resolve().parent
    cfg = json.loads(here.joinpath("inputs.json").read_text(encoding="utf-8"))
    require(cfg["construction_radix"] == 2 and cfg["target_alpha"] == [1, 2], "config (b=2, alpha=1/2)")

    all_primes = primes_up_to(cfg["sieve_limit"])
    pi_lo, pi_hi = machin_pi_bracket(cfg["machin_pairs"])
    ln2_lo, ln2_hi = log2_bracket(cfg["log2_terms"])
    trig_pairs: int = cfg["trig_pairs"]
    dyadic_bits: int = cfg["dyadic_bits"]

    # Self-test trig brackets at exact algebraic nodes
    c0, s0 = cos_sin_2pi_bracket(Fraction(0, 1), pi_lo, pi_hi, trig_pairs, dyadic_bits)
    require(c0 == (Fraction(1, 1), Fraction(1, 1)) and s0 == (Fraction(0, 1), Fraction(0, 1)), "trig x=0")
    c6, s6 = cos_sin_2pi_bracket(Fraction(1, 6), pi_lo, pi_hi, trig_pairs, dyadic_bits)
    require(c6[0] <= Fraction(1, 2) <= c6[1] and (s6[0] ** 2) <= Fraction(3, 4) <= (s6[1] ** 2), "trig x=1/6")
    c4, s4 = cos_sin_2pi_bracket(Fraction(1, 4), pi_lo, pi_hi, trig_pairs, dyadic_bits)
    require(c4 == (Fraction(0, 1), Fraction(0, 1)) and s4 == (Fraction(1, 1), Fraction(1, 1)), "trig x=1/4")
    c2, s2 = cos_sin_2pi_bracket(Fraction(1, 2), pi_lo, pi_hi, trig_pairs, dyadic_bits)
    require(c2 == (Fraction(-1, 1), Fraction(-1, 1)) and s2 == (Fraction(0, 1), Fraction(0, 1)), "trig x=1/2")

    print("=== Phase 82 Package E Exact Verification Suite (zero-float, zero-assert, zero-Div) ===")
    print(check1_pool_abundance(cfg["check1_pool_abundance"], all_primes, ln2_lo, ln2_hi))
    print(check2_conditional_fourier(cfg["check2_conditional_fourier"], all_primes, pi_lo, pi_hi, trig_pairs, dyadic_bits))
    print(
        check3_entropy_obstructions_and_bridge(
            cfg["check3_entropy_obstructions_and_bridge"], all_primes, pi_lo, pi_hi, trig_pairs, dyadic_bits
        )
    )
    print(
        check4_coupled_weyl_comparison(
            cfg["check4_coupled_weyl_comparison"], all_primes, pi_lo, pi_hi, trig_pairs, dyadic_bits
        )
    )
    print(check5_ast_purity(Path(__file__).resolve()))
    print("=== ALL 5 CHECKS PASSED ===")


if __name__ == "__main__":
    main()
