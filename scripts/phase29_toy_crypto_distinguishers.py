#!/usr/bin/env python3
"""
Phase 29 Track E3 — Exact Cryptographic Distinguishers on Toy Seeded Generators
and Toy Hash Functions.

Strict scope:
  - Analyzes mathematically defined TOY seeded generators and TOY hash functions ONLY.
  - Makes ZERO claims of weakness in any deployed hash function (SHA-2, SHA-3, BLAKE)
    or cryptographic PRNG (ChaCha20, AES-CTR-DRBG).
  - Normality of a public computable number provides ZERO secret entropy and does NOT
    establish cryptographic security.
  - Cross-model review is not independent human peer review.

Precision discipline:
  - 100% exact int / fractions.Fraction arithmetic across the ENTIRE file.
  - Self-audited by AST inspection (`verify_ast_zero_floats`) with ZERO excluded
    functions: no float/complex literals, no `/` true-division, no float/complex/round
    calls, no negative-exponent `**`, and no floating-point `math.*` functions.

Standard library only. Run directly on Windows with:
    python -B scripts/phase29_toy_crypto_distinguishers.py
"""

import argparse
import ast
from collections import Counter
import contextlib
from fractions import Fraction
import io
from itertools import combinations
from pathlib import Path

CHECKS = 0
EXACT_CHECKS = 0


def check(cond, msg):
    global CHECKS, EXACT_CHECKS
    if not cond:
        raise AssertionError(f"FAILED [exact]: {msg}")
    CHECKS += 1
    EXACT_CHECKS += 1


# ===========================================================================
# Exact int / Fraction Primitives & Full-Space Walsh-Hadamard Engine
# ===========================================================================

def fdiv(a, b):
    """Exact Fraction division without using the `/` operator."""
    fa = Fraction(a)
    fb = Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("exact division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def fmt_dec(q, places=6):
    """Format an exact Fraction to a fixed decimal string using integer arithmetic only."""
    q = Fraction(q)
    sign = "-" if q < 0 else ""
    q = abs(q)
    scale = 10 ** places
    # Round half to even using pure integer arithmetic
    num = q.numerator * scale
    den = q.denominator
    quot, rem = divmod(num, den)
    twice_rem = 2 * rem
    if twice_rem > den or (twice_rem == den and (quot & 1) == 1):
        quot += 1
    whole, frac = divmod(quot, scale)
    return f"{sign}{whole}.{frac:0{places}d}"


def parity_u(x):
    """Exact parity (popcount mod 2) of nonnegative integer x."""
    return x.bit_count() & 1


def bit_at(val, idx):
    """Return bit idx (0 = LSB) of nonnegative integer val."""
    return (val >> idx) & 1


def mask_to_str(alpha, width):
    """Format bitmask alpha as bit-0-first tuple string (b_0 b_1 ... b_{width-1})."""
    return "".join(str(bit_at(alpha, i)) for i in range(width))


def build_counts(gen_fn, n_bits, out_bits):
    """Exhaustively evaluate gen_fn on the full seed space {0, 1}^{n_bits}."""
    n_seeds = 1 << n_bits
    n_out = 1 << out_bits
    counts = [0] * n_out
    for s in range(n_seeds):
        y = gen_fn(s)
        if not (0 <= y < n_out):
            raise ValueError(f"Output {y} out of range [0, {n_out})")
        counts[y] += 1
    return counts


def fwht_int(vec):
    """Exact integer Fast Walsh-Hadamard Transform: out[a] = sum_y vec[y] * (-1)^<a, y>."""
    a = list(vec)
    n = len(a)
    if n == 0 or (n & (n - 1)) != 0:
        raise ValueError("FWHT length must be a power of 2")
    h = 1
    while h < n:
        step = h << 1
        for i in range(0, n, step):
            for j in range(i, i + h):
                u = a[j]
                v = a[j + h]
                a[j] = u + v
                a[j + h] = u - v
        h = step
    return a


def fwht_naive_int(vec):
    """Direct O(N^2) integer Walsh-Hadamard transform for independent cross-check of FWHT."""
    n = len(vec)
    out = [0] * n
    for alpha in range(n):
        acc = 0
        for y, val in enumerate(vec):
            if val:
                acc += -val if parity_u(alpha & y) else val
        out[alpha] = acc
    return out


def exact_distribution_profile(gen_fn, n_bits, out_bits, label, cross_check_naive=False):
    """
    Compute exact full-space statistics for a map {0, 1}^{n_bits} -> {0, 1}^{out_bits}:
      - output counts and exact probabilities p(y)
      - exact TV distance to U_{out_bits}
      - exact Walsh-Fourier spectrum p_hat(alpha) = E[(-1)^<alpha, Y>]
      - exact collision probability sum_y p(y)^2 and distinct-pair collision probability
      - exact Plancherel / Parseval / Walsh-inversion / Cauchy-Schwarz certificates
    """
    n_seeds = 1 << n_bits
    n_out = 1 << out_bits
    counts = build_counts(gen_fn, n_bits, out_bits)
    check(sum(counts) == n_seeds, f"{label}: total seed count == 2^{n_bits}")

    # Exact Walsh-Hadamard transform of integer counts
    walsh_num = fwht_int(counts)
    if cross_check_naive:
        check(walsh_num == fwht_naive_int(counts), f"{label}: FWHT matches direct O(N^2) Walsh transform")
    check(walsh_num[0] == n_seeds, f"{label}: Walsh DC term == 2^{n_bits}")
    walsh = [Fraction(w, n_seeds) for w in walsh_num]

    # Exact Walsh inversion check: FWHT(walsh_num)[y] == n_out * counts[y]
    inv_check = fwht_int(walsh_num)
    check(
        all(inv_check[y] == n_out * counts[y] for y in range(n_out)),
        f"{label}: exact Walsh-Fourier inversion holds at all {n_out} outputs",
    )

    # Exact TV distance: (1/2) * sum_y |counts[y]/2^n - 1/2^m|
    # Multiply inside by 2^(n + m) to stay in pure integers:
    # |counts[y] * 2^m - 2^n| / (2 * 2^(n + m))
    tv_num = sum(abs(c * n_out - n_seeds) for c in counts)
    tv = Fraction(tv_num, 2 * n_seeds * n_out)

    # Exact collision probability (with replacement): sum_y p(y)^2
    coll_num = sum(c * c for c in counts)
    coll_prob = Fraction(coll_num, n_seeds * n_seeds)

    # Exact distinct-pair collision probability: Pr_{x != x'}[f(x) == f(x')]
    distinct_coll = Fraction(sum(c * (c - 1) for c in counts), n_seeds * (n_seeds - 1))

    # Exact Plancherel / Parseval identity:
    # sum_y p(y)^2 == 2^{-m} * sum_alpha p_hat(alpha)^2
    walsh_sq_sum_num = sum(w * w for w in walsh_num)
    plancherel_rhs = Fraction(walsh_sq_sum_num, n_out * n_seeds * n_seeds)
    check(coll_prob == plancherel_rhs, f"{label}: exact Plancherel identity sum p(y)^2 == 2^-m sum p_hat^2")

    # Exact L2 / chi-square excess: sum_y (p(y) - 2^-m)^2 == 2^-m sum_{alpha != 0} p_hat(alpha)^2
    chi2 = Fraction(walsh_sq_sum_num - n_seeds * n_seeds, n_seeds * n_seeds)
    l2_sq = coll_prob - Fraction(1, n_out)
    check(l2_sq == fdiv(chi2, n_out), f"{label}: exact L2-to-chi2 Plancherel identity")
    check(coll_prob >= Fraction(1, n_out), f"{label}: Cauchy-Schwarz collision bound >= 2^-m")

    # Exact Cauchy-Schwarz / Vazirani upper bound: 4 * TV^2 <= chi^2 = sum_{alpha != 0} p_hat(alpha)^2
    check(4 * tv * tv <= chi2, f"{label}: exact Cauchy-Schwarz bound 4*TV^2 <= sum_{{a!=0}} p_hat(a)^2")

    # Max Walsh coefficient by Hamming weight
    max_by_weight = {}
    max_nonzero_abs = Fraction(0)
    max_nonzero_mask = 0
    for alpha in range(1, n_out):
        wt = alpha.bit_count()
        val = abs(walsh[alpha])
        if wt not in max_by_weight or val > max_by_weight[wt]:
            max_by_weight[wt] = val
        if val > max_nonzero_abs:
            max_nonzero_abs = val
            max_nonzero_mask = alpha

    # Universal lower bound: Adv(parity_alpha) = (1/2)|p_hat(alpha)| <= TV
    check(
        fdiv(max_nonzero_abs, 2) <= tv,
        f"{label}: sharp parity lower bound (1/2)|p_hat(alpha)| <= TV",
    )

    return {
        "n_bits": n_bits,
        "out_bits": out_bits,
        "counts": counts,
        "walsh": walsh,
        "tv": tv,
        "coll_prob": coll_prob,
        "distinct_coll": distinct_coll,
        "chi2": chi2,
        "max_by_weight": max_by_weight,
        "max_nonzero_abs": max_nonzero_abs,
        "max_nonzero_mask": max_nonzero_mask,
    }


def parity_distinguisher_adv(counts, n_bits, out_bits, alpha):
    """Compute exact distinguishing advantage of A_alpha(y) = <alpha, y> directly from counts."""
    assert alpha != 0
    n_seeds = 1 << n_bits
    n_out = 1 << out_bits
    p_one_gen = Fraction(
        sum(c for y, c in enumerate(counts) if parity_u(alpha & y) == 1),
        n_seeds,
    )
    p_one_unif = Fraction(
        sum(1 for y in range(n_out) if parity_u(alpha & y) == 1),
        n_out,
    )
    check(p_one_unif == Fraction(1, 2), f"uniform parity prob == 1/2 for nonzero mask {alpha}")
    return abs(p_one_gen - p_one_unif)


def check_k_wise_independence(counts, n_bits, out_bits, k, label):
    """
    Exhaustively certify exact k-wise independence: for EVERY subset of k output coordinates
    and EVERY k-bit word w in {0,1}^k, Pr[(y_{i_1},...,y_{i_k}) = w] == 2^{-k}.
    """
    n_seeds = 1 << n_bits
    target = Fraction(1, 1 << k)
    subsets_checked = 0
    for idxs in combinations(range(out_bits), k):
        word_counts = [0] * (1 << k)
        for y, c in enumerate(counts):
            if c == 0:
                continue
            w = 0
            for pos, bit_idx in enumerate(idxs):
                w |= ((y >> bit_idx) & 1) << pos
            word_counts[w] += c
        for w in range(1 << k):
            check(
                Fraction(word_counts[w], n_seeds) == target,
                f"{label}: {k}-wise balance failed on coords {idxs}, word {w}",
            )
        subsets_checked += 1
    return subsets_checked


def fixed_word_max_bias(counts, n_bits, out_bits, width):
    """
    Find the maximum exact fixed-position contiguous word bias over all windows
    [pos, pos + width) and all words w in {0, 1}^{width}.
    """
    n_seeds = 1 << n_bits
    target = Fraction(1, 1 << width)
    mask = (1 << width) - 1
    best_bias = Fraction(-1)
    best_info = None
    for pos in range(out_bits - width + 1):
        wcounts = [0] * (1 << width)
        for y, c in enumerate(counts):
            if c:
                wcounts[(y >> pos) & mask] += c
        for w in range(1 << width):
            prob = Fraction(wcounts[w], n_seeds)
            bias = abs(prob - target)
            if bias > best_bias:
                best_bias = bias
                best_info = (pos, w, prob, bias)
    return best_info


def word_count_distinguisher_adv(counts, n_bits, out_bits, width, target_word, threshold, ge=True):
    """
    Explicit word-count distinguisher A(y) = 1[count(target_word in y) >= threshold] (or <=).
    Returns exact (Pr[A(G(U_n))=1], Pr[A(U_l)=1], Adv_A).
    """
    n_seeds = 1 << n_bits
    n_out = 1 << out_bits
    mask = (1 << width) - 1
    n_windows = out_bits - width + 1

    def test_y(y):
        hits = 0
        for pos in range(n_windows):
            if ((y >> pos) & mask) == target_word:
                hits += 1
        return hits >= threshold if ge else hits <= threshold

    gen_hits = 0
    unif_hits = 0
    for y in range(n_out):
        if test_y(y):
            unif_hits += 1
            gen_hits += counts[y]

    p_gen = Fraction(gen_hits, n_seeds)
    p_unif = Fraction(unif_hits, n_out)
    return p_gen, p_unif, abs(p_gen - p_unif)


# ===========================================================================
# Construction 1: Linear / LFSR / Parity-Augmented Toy PRGs
# ===========================================================================

def gen_lfsr_4_8(s):
    """
    Toy Seeded Generator 1A: 4-bit primitive LFSR (x^4 + x + 1) expanded to 8 bits.
    y_0..y_3 = s_0..s_3; y_t = y_{t-4} xor y_{t-3} for t = 4..7.
    """
    bits = [(s >> i) & 1 for i in range(4)]
    for t in range(4, 8):
        bits.append(bits[t - 4] ^ bits[t - 3])
    out = 0
    for i, b in enumerate(bits):
        out |= b << i
    return out


def make_parity_k_gen(n_bits, k):
    """
    Toy Seeded Generator 1B: G^{(k)} : {0,1}^n -> {0,1}^{n+1} appending parity of first k seed bits.
    Exact k-wise independent, broken at weight k+1 with |p_hat| = 1 and Adv = 1/2.
    """
    k_mask = (1 << k) - 1

    def gen(s):
        par = parity_u(s & k_mask)
        return s | (par << n_bits)

    return gen


def verify_c1_linear_generators():
    # 1A: 4-to-8 primitive LFSR
    prof = exact_distribution_profile(gen_lfsr_4_8, 4, 8, "C1A-LFSR(4->8)", cross_check_naive=True)
    c1_pairs = check_k_wise_independence(prof["counts"], 4, 8, 1, "C1A-LFSR(4->8)")
    c2_pairs = check_k_wise_independence(prof["counts"], 4, 8, 2, "C1A-LFSR(4->8)")
    check(c1_pairs == 8 and c2_pairs == 28, "C1A-LFSR checked all 8 marginals and 28 pairs")
    check(prof["max_by_weight"][1] == 0, "C1A-LFSR: all weight-1 Walsh coeffs == 0")
    check(prof["max_by_weight"][2] == 0, "C1A-LFSR: all weight-2 Walsh coeffs == 0")

    # Explicit weight-3 linear mask: y_0 xor y_1 xor y_4 = 0
    alpha_lin = (1 << 0) | (1 << 1) | (1 << 4)
    check(prof["walsh"][alpha_lin] == Fraction(1), "C1A-LFSR: p_hat(11001000) == 1")
    adv_lin = parity_distinguisher_adv(prof["counts"], 4, 8, alpha_lin)
    check(adv_lin == Fraction(1, 2), "C1A-LFSR: parity distinguisher exact Adv == 1/2")

    # Dual subspace dimension = 8 - 4 = 4 => exactly 15 nonzero masks with p_hat = 1
    unit_masks = [a for a in range(1, 256) if prof["walsh"][a] == Fraction(1)]
    zero_masks = [a for a in range(1, 256) if prof["walsh"][a] == Fraction(0)]
    check(len(unit_masks) == 15 and len(zero_masks) == 240, "C1A-LFSR: 15 dual unit masks, 240 zero masks")
    check(prof["tv"] == Fraction(15, 16), "C1A-LFSR: exact TV == 15/16")

    # Subspace-membership distinguisher checking the 4 recurrence equations
    def subspace_test(y):
        b = [(y >> i) & 1 for i in range(8)]
        return all(b[t] == (b[t - 4] ^ b[t - 3]) for t in range(4, 8))

    p_sub_gen = Fraction(sum(c for y, c in enumerate(prof["counts"]) if subspace_test(y)), 16)
    p_sub_unif = Fraction(sum(1 for y in range(256) if subspace_test(y)), 256)
    adv_sub = abs(p_sub_gen - p_sub_unif)
    check(p_sub_gen == 1 and p_sub_unif == Fraction(1, 16) and adv_sub == Fraction(15, 16),
          "C1A-LFSR: O(l) subspace distinguisher achieves exact TV = 15/16")

    # 1B: Exact k-wise independent parity-augmented family G^{(k)} : {0,1}^6 -> {0,1}^7
    parity_summary = []
    for k in (2, 3, 4, 5, 6):
        g_k = make_parity_k_gen(6, k)
        pk = exact_distribution_profile(g_k, 6, 7, f"C1B-Parity(6->7,k={k})")
        for wt in range(1, k + 1):
            check(pk["max_by_weight"][wt] == 0, f"C1B k={k}: all weight-{wt} Walsh coeffs == 0")
        check_k_wise_independence(pk["counts"], 6, 7, k, f"C1B-Parity(6->7,k={k})")
        alpha_k = ((1 << k) - 1) | (1 << 6)
        check(alpha_k.bit_count() == k + 1, f"C1B k={k}: mask weight == {k + 1}")
        check(pk["walsh"][alpha_k] == Fraction(1), f"C1B k={k}: p_hat(alpha_k) == 1")
        adv_k = parity_distinguisher_adv(pk["counts"], 6, 7, alpha_k)
        check(adv_k == Fraction(1, 2) and pk["tv"] == Fraction(1, 2),
              f"C1B k={k}: sharp equality Adv == TV == 1/2 == (1/2)|p_hat|")
        parity_summary.append((k, mask_to_str(alpha_k, 7), pk["walsh"][alpha_k], adv_k, pk["tv"]))

    return {
        "lfsr": prof,
        "alpha_lin": alpha_lin,
        "adv_lin": adv_lin,
        "adv_sub": adv_sub,
        "parity_summary": parity_summary,
    }


# ===========================================================================
# Construction 2: Truncated LCG / Modular-Bias Toy PRGs
# ===========================================================================

def gen_mod_lcg_251(s):
    """
    Toy Seeded Generator 2A: Odd-prime modular truncated LCG.
    Seed s in {0, ..., 255}, state x_0 = s mod 251, x_{t+1} = (5 * x_t + 1) mod 251,
    output 10 MSB-truncated bits y_t = (x_t >> 7) & 1 for t = 0..9.
    """
    x = s % 251
    out = 0
    for t in range(10):
        out |= ((x >> 7) & 1) << t
        x = (5 * x + 1) % 251
    return out


def gen_pow2_lcg_256(s):
    """
    Toy Seeded Generator 2B: Power-of-two truncated LCG (full period 256).
    Seed s in {0, ..., 255}, x_0 = s, x_{t+1} = (5 * x_t + 1) mod 256,
    output 10 MSB-truncated bits y_t = (x_t >> 7) & 1 for t = 0..9.
    """
    x = s
    out = 0
    for t in range(10):
        out |= ((x >> 7) & 1) << t
        x = (5 * x + 1) & 255
    return out


def verify_c2_modular_generators():
    # 2A: Odd-prime modulus M = 251 truncated LCG
    p251 = exact_distribution_profile(gen_mod_lcg_251, 8, 10, "C2A-ModLCG251(8->10)")
    # Exact 1-bit bias at bit 0: {128..250} has 123 elements (each multiplicity 1) => Pr[y_0=0] = 133/256
    w1_pos, w1_word, w1_prob, w1_bias = fixed_word_max_bias(p251["counts"], 8, 10, 1)
    # Verify bit-0 specifically
    bit0_zero = Fraction(sum(c for y, c in enumerate(p251["counts"]) if (y & 1) == 0), 256)
    check(bit0_zero == Fraction(133, 256), "C2A-ModLCG251: exact Pr[y_0 = 0] == 133/256")
    check(p251["walsh"][1] == Fraction(5, 128), "C2A-ModLCG251: exact p_hat(e_0) == 5/128")
    check(w1_bias >= Fraction(5, 256), "C2A-ModLCG251: max 1-bit bias >= 5/256")

    w2_info = fixed_word_max_bias(p251["counts"], 8, 10, 2)
    w3_info = fixed_word_max_bias(p251["counts"], 8, 10, 3)

    # Explicit word-count distinguisher on C2A: count occurrences of '00' across 9 overlapping 2-bit windows
    best_wc_251 = None
    for thr in range(1, 10):
        pg, pu, adv = word_count_distinguisher_adv(p251["counts"], 8, 10, 2, 0, thr, ge=True)
        check(adv <= p251["tv"], f"C2A-ModLCG251: word-count Adv <= TV at thr={thr}")
        if best_wc_251 is None or adv > best_wc_251[3]:
            best_wc_251 = (thr, pg, pu, adv)
    # Also 1-bit zero-count distinguisher: #{t : y_t == 0} >= threshold
    best_zc_251 = None
    for thr in range(1, 11):
        pg, pu, adv = word_count_distinguisher_adv(p251["counts"], 8, 10, 1, 0, thr, ge=True)
        check(adv <= p251["tv"], f"C2A-ModLCG251: zero-count Adv <= TV at thr={thr}")
        if best_zc_251 is None or adv > best_zc_251[3]:
            best_zc_251 = (thr, pg, pu, adv)

    # Check exact parity distinguisher at best Walsh mask
    adv_walsh_251 = parity_distinguisher_adv(p251["counts"], 8, 10, p251["max_nonzero_mask"])
    check(adv_walsh_251 == fdiv(p251["max_nonzero_abs"], 2), "C2A-ModLCG251: Adv == (1/2)|p_hat|")

    # 2B: Power-of-two modulus M = 256 truncated LCG
    p256 = exact_distribution_profile(gen_pow2_lcg_256, 8, 10, "C2B-Pow2LCG256(8->10)")
    # Exact 1-bit marginal balance on EVERY bit (since x -> 5x+1 mod 256 is a bijection)
    check_k_wise_independence(p256["counts"], 8, 10, 1, "C2B-Pow2LCG256(8->10)")
    check(p256["max_by_weight"][1] == 0, "C2B-Pow2LCG256: all 1-bit marginals identically balanced")
    # Exact 2-bit word (y_0, y_1) = 00 has probability 77/256 (bias 13/256!)
    p00_256 = Fraction(sum(c for y, c in enumerate(p256["counts"]) if (y & 3) == 0), 256)
    check(p00_256 == Fraction(77, 256), "C2B-Pow2LCG256: exact Pr[(y_0, y_1) = 00] == 77/256")
    w2_256 = fixed_word_max_bias(p256["counts"], 8, 10, 2)
    check(w2_256[3] == Fraction(13, 256), "C2B-Pow2LCG256: exact max 2-bit word bias == 13/256")
    # Weight-2 Walsh mask alpha = (1, 1, 0, ..., 0): <alpha, y> = y_0 xor y_1
    # Since y_0, y_1 balanced, Pr[y_0 = y_1] = 2 * (77/256) = 154/256 => p_hat(110..0) = 154/256 - 102/256 = 52/256 = 13/64
    check(p256["walsh"][3] == Fraction(13, 64), "C2B-Pow2LCG256: exact p_hat(1100000000) == 13/64")
    adv_w2_256 = parity_distinguisher_adv(p256["counts"], 8, 10, 3)
    check(adv_w2_256 == Fraction(13, 128), "C2B-Pow2LCG256: parity Adv(y_0 xor y_1) == 13/128")

    # Explicit 2-word count distinguisher on C2B: count '00' across 9 overlapping windows
    best_wc_256 = None
    for thr in range(1, 10):
        pg, pu, adv = word_count_distinguisher_adv(p256["counts"], 8, 10, 2, 0, thr, ge=True)
        check(adv <= p256["tv"], f"C2B-Pow2LCG256: word-count Adv <= TV at thr={thr}")
        if best_wc_256 is None or adv > best_wc_256[3]:
            best_wc_256 = (thr, pg, pu, adv)

    # Also exact fixed-window word distinguisher at (pos=0, w=00)
    check(abs(p00_256 - Fraction(1, 4)) == Fraction(13, 256), "C2B-Pow2LCG256: fixed-word Adv == 13/256")
    check(p251["tv"] >= Fraction(3, 4) and p256["tv"] >= Fraction(3, 4),
          "C2: expanding 8->10 generators satisfy theoretical floor TV >= 1 - 2^(8-10) = 3/4")

    return {
        "p251": p251,
        "w1_251": (w1_pos, w1_word, w1_prob, w1_bias),
        "w2_251": w2_info,
        "w3_251": w3_info,
        "best_wc_251": best_wc_251,
        "best_zc_251": best_zc_251,
        "adv_walsh_251": adv_walsh_251,
        "p256": p256,
        "w2_256": w2_256,
        "best_wc_256": best_wc_256,
    }


# ===========================================================================
# Construction 3: 2-Round Unbalanced Feistel / Pairwise-Balanced Nonlinear Expansion
# ===========================================================================

def gen_feistel_nonlinear_6_8(s):
    """
    Toy Seeded Generator 3A: 2-round unbalanced Feistel nonlinear expander {0,1}^6 -> {0,1}^8.
    Seed s = (a, b, c, d, e, f).
      Round 1: u = a xor b xor (c & d)
      Round 2: v = e xor f xor (u & c)
      Output : (a, b, c, d, e, f, u, v).
    Exact marginal & pairwise (2-word) balance; genuinely nonlinear (max |p_hat| = 1/2 < 1);
    broken at weight-3 Walsh masks (a,b,u) and (e,f,v) with |p_hat| = 1/2, Adv = 1/4.
    """
    a = (s >> 0) & 1
    b = (s >> 1) & 1
    c = (s >> 2) & 1
    d = (s >> 3) & 1
    e = (s >> 4) & 1
    f = (s >> 5) & 1
    u = a ^ b ^ (c & d)
    v = e ^ f ^ (u & c)
    return s | (u << 6) | (v << 7)


def gen_nonlinear_3wise_7_8(s):
    """
    Toy Seeded Generator 3B: 3-wise independent nonlinear expander {0,1}^7 -> {0,1}^8.
    Seed s = (x_0, ..., x_6).
      y_7 = x_0 xor x_1 xor x_2 xor (x_3 & x_4).
    Exact 1-, 2-, and 3-wise independence; genuinely nonlinear (max |p_hat| = 1/2 < 1);
    first nonzero Walsh correlation at weight k = 4 with |p_hat| = 1/2, Adv = 1/4.
    """
    x0 = (s >> 0) & 1
    x1 = (s >> 1) & 1
    x2 = (s >> 2) & 1
    x3 = (s >> 3) & 1
    x4 = (s >> 4) & 1
    y7 = x0 ^ x1 ^ x2 ^ (x3 & x4)
    return s | (y7 << 7)


def verify_c3_nonlinear_feistel():
    # 3A: 2-round unbalanced Feistel (6 -> 8)
    pf = exact_distribution_profile(gen_feistel_nonlinear_6_8, 6, 8, "C3A-FeistelNL(6->8)")
    c1 = check_k_wise_independence(pf["counts"], 6, 8, 1, "C3A-FeistelNL(6->8)")
    c2 = check_k_wise_independence(pf["counts"], 6, 8, 2, "C3A-FeistelNL(6->8)")
    check(c1 == 8 and c2 == 28, "C3A-FeistelNL: certified all 8 marginals and 28 pairs")
    check(pf["max_by_weight"][1] == 0, "C3A-FeistelNL: all weight-1 Walsh coeffs == 0")
    check(pf["max_by_weight"][2] == 0, "C3A-FeistelNL: all weight-2 Walsh coeffs == 0")

    # Genuine nonlinearity: strictly no mask has |p_hat| == 1
    check(pf["max_nonzero_abs"] == Fraction(1, 2), "C3A-FeistelNL: max nonzero |p_hat| == 1/2 < 1 (no linear parity!)")

    # Check the two round-witness weight-3 masks:
    # alpha_r1 = (a, b, u) => bits 0, 1, 6
    # alpha_r2 = (e, f, v) => bits 4, 5, 7
    alpha_r1 = (1 << 0) | (1 << 1) | (1 << 6)
    alpha_r2 = (1 << 4) | (1 << 5) | (1 << 7)
    check(pf["walsh"][alpha_r1] == Fraction(1, 2), "C3A-FeistelNL: p_hat(a,b,u) == 1/2")
    check(pf["walsh"][alpha_r2] == Fraction(1, 2), "C3A-FeistelNL: p_hat(e,f,v) == 1/2")
    adv_r1 = parity_distinguisher_adv(pf["counts"], 6, 8, alpha_r1)
    adv_r2 = parity_distinguisher_adv(pf["counts"], 6, 8, alpha_r2)
    check(adv_r1 == Fraction(1, 4) and adv_r2 == Fraction(1, 4),
          "C3A-FeistelNL: weight-3 parity distinguishers achieve exact Adv == 1/4")
    check(pf["tv"] == Fraction(3, 4), "C3A-FeistelNL: exact TV == 3/4 (injective 6->8)")

    # Count nonzero Walsh masks by weight and certify the exact 12-mask closed-form spectrum
    nz_by_wt = Counter(a.bit_count() for a in range(1, 256) if pf["walsh"][a] != 0)
    check(nz_by_wt[1] == 0 and nz_by_wt[2] == 0 and nz_by_wt[3] > 0,
          "C3A-FeistelNL: zero masks at weights 1,2; nonzero masks appear at weight 3")
    expected_feistel_nz = {
        # Round-1 family: (a^b^u) ^ beta(c, d)
        (1 << 0) | (1 << 1) | (1 << 6): Fraction(1, 2),
        (1 << 0) | (1 << 1) | (1 << 2) | (1 << 6): Fraction(1, 2),
        (1 << 0) | (1 << 1) | (1 << 3) | (1 << 6): Fraction(1, 2),
        (1 << 0) | (1 << 1) | (1 << 2) | (1 << 3) | (1 << 6): Fraction(-1, 2),
        # Round-2 family: (e^f^v) ^ gamma(u, c)
        (1 << 4) | (1 << 5) | (1 << 7): Fraction(1, 2),
        (1 << 2) | (1 << 4) | (1 << 5) | (1 << 7): Fraction(1, 2),
        (1 << 4) | (1 << 5) | (1 << 6) | (1 << 7): Fraction(1, 2),
        (1 << 2) | (1 << 4) | (1 << 5) | (1 << 6) | (1 << 7): Fraction(-1, 2),
        # Combined family: (a^b^u) ^ (e^f^v) ^ delta(c, d^u)
        (1 << 0) | (1 << 1) | (1 << 4) | (1 << 5) | (1 << 6) | (1 << 7): Fraction(1, 2),
        (1 << 0) | (1 << 1) | (1 << 2) | (1 << 4) | (1 << 5) | (1 << 6) | (1 << 7): Fraction(1, 2),
        (1 << 0) | (1 << 1) | (1 << 3) | (1 << 4) | (1 << 5) | (1 << 7): Fraction(1, 2),
        (1 << 0) | (1 << 1) | (1 << 2) | (1 << 3) | (1 << 4) | (1 << 5) | (1 << 7): Fraction(-1, 2),
    }
    actual_feistel_nz = {a: pf["walsh"][a] for a in range(1, 256) if pf["walsh"][a] != 0}
    check(actual_feistel_nz == expected_feistel_nz,
          "C3A-FeistelNL: exact 12-mask closed-form signed Walsh spectrum matches FWHT")

    # 3B: 3-wise independent nonlinear expander (7 -> 8)
    p3 = exact_distribution_profile(gen_nonlinear_3wise_7_8, 7, 8, "C3B-NL3wise(7->8)", cross_check_naive=True)
    check_k_wise_independence(p3["counts"], 7, 8, 1, "C3B-NL3wise(7->8)")
    check_k_wise_independence(p3["counts"], 7, 8, 2, "C3B-NL3wise(7->8)")
    c3 = check_k_wise_independence(p3["counts"], 7, 8, 3, "C3B-NL3wise(7->8)")
    check(c3 == 56, "C3B-NL3wise: certified all 56 triples (3-wise independent)")
    check(p3["max_by_weight"][1] == 0 and p3["max_by_weight"][2] == 0 and p3["max_by_weight"][3] == 0,
          "C3B-NL3wise: all Walsh coeffs of weights 1, 2, 3 vanish identically")
    alpha_wt4 = (1 << 0) | (1 << 1) | (1 << 2) | (1 << 7)
    check(p3["walsh"][alpha_wt4] == Fraction(1, 2), "C3B-NL3wise: weight-4 mask p_hat == 1/2")
    check(p3["max_nonzero_abs"] == Fraction(1, 2), "C3B-NL3wise: max nonzero |p_hat| == 1/2 < 1")
    expected_nl3_nz = {
        (1 << 0) | (1 << 1) | (1 << 2) | (1 << 7): Fraction(1, 2),
        (1 << 0) | (1 << 1) | (1 << 2) | (1 << 3) | (1 << 7): Fraction(1, 2),
        (1 << 0) | (1 << 1) | (1 << 2) | (1 << 4) | (1 << 7): Fraction(1, 2),
        (1 << 0) | (1 << 1) | (1 << 2) | (1 << 3) | (1 << 4) | (1 << 7): Fraction(-1, 2),
    }
    actual_nl3_nz = {a: p3["walsh"][a] for a in range(1, 256) if p3["walsh"][a] != 0}
    check(actual_nl3_nz == expected_nl3_nz,
          "C3B-NL3wise: exact 4-mask closed-form signed Walsh spectrum matches FWHT")
    adv_wt4 = parity_distinguisher_adv(p3["counts"], 7, 8, alpha_wt4)
    check(adv_wt4 == Fraction(1, 4) and p3["tv"] == Fraction(1, 2),
          "C3B-NL3wise: exact weight-4 Adv == 1/4, TV == 1/2")

    return {
        "feistel": pf,
        "alpha_r1": alpha_r1,
        "alpha_r2": alpha_r2,
        "adv_r1": adv_r1,
        "nz_by_wt_feistel": dict(sorted(nz_by_wt.items())),
        "nl3": p3,
        "alpha_wt4": alpha_wt4,
        "adv_wt4": adv_wt4,
    }


# ===========================================================================
# Construction 4: Toy Hash Function 1 — Exact Linear Compression h_A(x) = A x mod 2
# ===========================================================================

# Systematic full-rank 4 x 8 matrix A = [I_4 | B] over F_2 (each entry is a row bitmask)
HASH_A_ROWS = (
    0b10110001,  # row 0: x_0 ^ x_4 ^ x_5 ^ x_7
    0b11010010,  # row 1: x_1 ^ x_4 ^ x_6 ^ x_7
    0b11100100,  # row 2: x_2 ^ x_5 ^ x_6 ^ x_7
    0b01111000,  # row 3: x_3 ^ x_4 ^ x_5 ^ x_6
)


def hash_linear_A(x):
    """Toy Hash Function 1: h_A(x) = A x mod 2 mapping {0,1}^8 -> {0,1}^4."""
    out = 0
    for i, row_mask in enumerate(HASH_A_ROWS):
        out |= parity_u(row_mask & x) << i
    return out


def verify_c4_linear_hash():
    ph = exact_distribution_profile(hash_linear_A, 8, 4, "C4-LinearHash(8->4)", cross_check_naive=True)

    # Perfect uniformity: TV == 0, every Walsh coeff == 0, every word of every length uniform!
    check(ph["tv"] == Fraction(0), "C4-LinearHash: exact TV == 0")
    check(ph["max_nonzero_abs"] == Fraction(0), "C4-LinearHash: ALL 15 nonzero Walsh coeffs == 0")
    check(ph["coll_prob"] == Fraction(1, 16), "C4-LinearHash: exact collision prob == 2^-4 = 1/16")
    check(ph["distinct_coll"] == Fraction(1, 17), "C4-LinearHash: exact distinct-pair collision prob == 1/17")
    for k in (1, 2, 3, 4):
        check_k_wise_independence(ph["counts"], 8, 4, k, f"C4-LinearHash(k={k})")

    # Compute full kernel ker(A) = {e in {0,1}^8 : h_A(e) == 0}
    kernel = [e for e in range(256) if hash_linear_A(e) == 0]
    nonzero_kernel = [e for e in kernel if e != 0]
    check(len(kernel) == 16 and len(nonzero_kernel) == 15, "C4-LinearHash: |ker A| == 16 (15 nonzero vectors)")

    # Explicit basis vectors from columns of B:
    e_basis = (
        0b00011011,  # bits 0,1,3,4
        0b00101101,  # bits 0,2,3,5
        0b01001110,  # bits 1,2,3,6
        0b10000111,  # bits 0,1,2,7
    )
    for eb in e_basis:
        check(eb != 0 and hash_linear_A(eb) == 0, f"C4-LinearHash: basis vector {eb:#010b} in ker(A)")

    # O(1) collision attack succeeds with probability 1 for EVERY x in {0,1}^8 and EVERY nonzero e in ker(A)
    e0 = e_basis[0]
    for x in range(256):
        x_prime = x ^ e0
        check(x != x_prime and hash_linear_A(x) == hash_linear_A(x_prime),
              f"C4-LinearHash: O(1) collision h_A({x}) == h_A({x_prime})")

    # O(1) preimage attack: since left 4x4 block is I_4, h_A(y) == y for every y in {0, ..., 15}!
    for y in range(16):
        check(hash_linear_A(y) == y, f"C4-LinearHash: O(1) preimage h_A({y}) == {y}")

    return {
        "prof": ph,
        "kernel_size": len(kernel),
        "e_basis": e_basis,
    }


# ===========================================================================
# Construction 5: Toy Hash Function 2 — Biased Modular & Parity-Leakage Hashes
# ===========================================================================

def hash_mod_13(x):
    """Toy Hash Function 2A: Modular reduction hash {0,1}^8 -> {0,1}^4, h(x) = x mod 13."""
    return x % 13


def hash_parity_leak(x):
    """
    Toy Hash Function 2B: Full-support, 3-wise-independent parity-leakage hash {0,1}^8 -> {0,1}^4.
    u_0 = x_0^x_4, u_1 = x_1^x_5, u_2 = x_2^x_6, z = x_3 & x_7;
    output y = (u_0, u_1, u_2, u_0 ^ u_1 ^ u_2 ^ z).
    """
    u0 = ((x >> 0) & 1) ^ ((x >> 4) & 1)
    u1 = ((x >> 1) & 1) ^ ((x >> 5) & 1)
    u2 = ((x >> 2) & 1) ^ ((x >> 6) & 1)
    z = ((x >> 3) & 1) & ((x >> 7) & 1)
    y3 = u0 ^ u1 ^ u2 ^ z
    return u0 | (u1 << 1) | (u2 << 2) | (y3 << 3)


def verify_c5_biased_hashes():
    # 5A: Modular reduction hash x mod 13
    pm = exact_distribution_profile(hash_mod_13, 8, 4, "C5A-Mod13Hash(8->4)", cross_check_naive=True)
    check(pm["tv"] == Fraction(3, 16), "C5A-Mod13Hash: exact TV == 3/16")
    check(pm["coll_prob"] == Fraction(1261, 16384), "C5A-Mod13Hash: exact coll_prob == 1261/16384")
    check(pm["coll_prob"] - Fraction(1, 16) == Fraction(237, 16384),
          "C5A-Mod13Hash: exact collision excess == 237/16384 > 0")
    check(pm["distinct_coll"] == Fraction(399, 5440), "C5A-Mod13Hash: exact distinct-pair coll == 399/5440")
    check(pm["distinct_coll"] > Fraction(1, 17), "C5A-Mod13Hash: distinct-pair coll > balanced minimum 1/17")

    # Verify exact Walsh-Plancherel collision excess
    excess_walsh_m = fdiv(sum(w * w for w in pm["walsh"][1:]), 16)
    check(excess_walsh_m == Fraction(237, 16384),
          "C5A-Mod13Hash: exact 2^-4 sum_{a!=0} p_hat(a)^2 == 237/16384")

    # 5B: Full-support, 3-wise-independent parity-leakage hash
    pp = exact_distribution_profile(hash_parity_leak, 8, 4, "C5B-ParityLeakHash(8->4)")
    check(all(c > 0 for c in pp["counts"]), "C5B-ParityLeakHash: full support (every digest hit)")
    for k in (1, 2, 3):
        check_k_wise_independence(pp["counts"], 8, 4, k, f"C5B-ParityLeakHash(k={k})")
    # Only mask 1111 (= 15) has nonzero Walsh coeff = 1/2
    for a in range(1, 16):
        expected = Fraction(1, 2) if a == 15 else Fraction(0)
        check(pp["walsh"][a] == expected, f"C5B-ParityLeakHash: p_hat({a}) == {expected}")
    check(pp["tv"] == Fraction(1, 4), "C5B-ParityLeakHash: exact TV == 1/4 == (1/2)|p_hat(1111)|")
    check(pp["coll_prob"] == Fraction(5, 64), "C5B-ParityLeakHash: exact coll_prob == 5/64 == 2^-4*(1 + 1/4)")
    check(pp["coll_prob"] - Fraction(1, 16) == Fraction(1, 64),
          "C5B-ParityLeakHash: exact collision excess == 1/64 > 0")
    check(pp["distinct_coll"] == Fraction(19, 255), "C5B-ParityLeakHash: exact distinct-pair coll == 19/255 > 15/255")

    return {
        "mod13": pm,
        "par_leak": pp,
    }


# ===========================================================================
# AST Self-Audit: 100% ZERO floats across the ENTIRE script!
# ===========================================================================

def verify_ast_zero_floats():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_funcs = {"float", "complex", "round"}
    allowed_math = {"floor", "isqrt", "comb", "gcd", "lcm"}
    checked_fns = 0
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            checked_fns += 1
            scope = node.name
        else:
            scope = "<module>"
        for sub in ast.walk(node):
            if isinstance(sub, ast.Constant) and isinstance(sub.value, (float, complex)):
                raise AssertionError(f"AST float/complex literal {sub.value} in {scope}:{sub.lineno}")
            if isinstance(sub, (ast.BinOp, ast.AugAssign)) and isinstance(sub.op, ast.Div):
                raise AssertionError(f"AST true-division `/` in {scope}:{sub.lineno}")
            if isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Pow):
                if isinstance(sub.right, ast.UnaryOp) and isinstance(sub.right.op, ast.USub):
                    raise AssertionError(f"AST negative exponent `**` in {scope}:{sub.lineno}")
            if isinstance(sub, ast.Call):
                if isinstance(sub.func, ast.Name) and sub.func.id in forbidden_funcs:
                    raise AssertionError(f"AST {sub.func.id}() call in {scope}:{sub.lineno}")
                if isinstance(sub.func, ast.Name) and sub.func.id == "pow" and len(sub.args) == 2:
                    raise AssertionError(f"AST 2-arg pow() call in {scope}:{sub.lineno}")
            if (
                isinstance(sub, ast.Attribute)
                and isinstance(sub.value, ast.Name)
                and sub.value.id == "math"
                and sub.attr not in allowed_math
            ):
                raise AssertionError(f"AST math.{sub.attr} in {scope}:{sub.lineno}")
    check(checked_fns > 0, f"AST self-audit clean across ALL {checked_fns} top-level functions (0 excluded)")
    return checked_fns


# ===========================================================================
# Main Driver & Deterministic Exact Certificate Report
# ===========================================================================

def run_report():
    global CHECKS, EXACT_CHECKS
    CHECKS = 0
    EXACT_CHECKS = 0
    c0 = CHECKS
    r1 = verify_c1_linear_generators()
    c1 = CHECKS
    r2 = verify_c2_modular_generators()
    c2 = CHECKS
    r3 = verify_c3_nonlinear_feistel()
    c3 = CHECKS
    r4 = verify_c4_linear_hash()
    c4 = CHECKS
    r5 = verify_c5_biased_hashes()
    c5 = CHECKS
    n_fns = verify_ast_zero_floats()
    c6 = CHECKS

    print("Phase 29 Track E3 — Exact Toy Cryptographic Distinguisher Certificates (ZERO floats)")
    print("=" * 84)
    print(f"[exact] C1A LFSR(4->8, x^4+x+1): marginals=balanced, 2-wise=exact(28/28), "
          f"mask={mask_to_str(r1['alpha_lin'], 8)} p_hat={r1['lfsr']['walsh'][r1['alpha_lin']]} "
          f"Adv_parity={r1['adv_lin']} Adv_subspace={r1['adv_sub']} TV={r1['lfsr']['tv']}")
    for k, mstr, phat, adv, tv in r1["parity_summary"]:
        print(f"[exact] C1B Parity(6->7, k={k}): {k}-wise=exact, mask={mstr} wt={k + 1} "
              f"p_hat={phat} Adv_parity={adv} TV={tv}")

    p251 = r2["p251"]
    w1p, w1w, w1pr, w1b = r2["w1_251"]
    w2p, w2w, w2pr, w2b = r2["w2_251"]
    w3p, w3w, w3pr, w3b = r2["w3_251"]
    wc_thr, wc_pg, wc_pu, wc_adv = r2["best_wc_251"]
    zc_thr, zc_pg, zc_pu, zc_adv = r2["best_zc_251"]
    print(f"[exact] C2A ModLCG251(8->10, MSB): TV={p251['tv']} ({fmt_dec(p251['tv'])}), "
          f"max1bit(pos={w1p},w={w1w})={w1pr} bias={w1b} ({fmt_dec(w1b)}), "
          f"max2word(pos={w2p},w={mask_to_str(w2w, 2)})={w2pr} bias={w2b} ({fmt_dec(w2b)}), "
          f"max3word(pos={w3p},w={mask_to_str(w3w, 3)})={w3pr} bias={w3b} ({fmt_dec(w3b)})")
    print(f"[exact] C2A ModLCG251 distinguishers: "
          f"zero-count(#0>={zc_thr}) p_gen={zc_pg} p_unif={zc_pu} Adv={zc_adv} ({fmt_dec(zc_adv)}); "
          f"00-count(#00>={wc_thr}) p_gen={wc_pg} p_unif={wc_pu} Adv={wc_adv} ({fmt_dec(wc_adv)}); "
          f"maxWalsh(mask={mask_to_str(p251['max_nonzero_mask'], 10)}) |p_hat|={p251['max_nonzero_abs']} "
          f"Adv_parity={r2['adv_walsh_251']} ({fmt_dec(r2['adv_walsh_251'])})")

    p256 = r2["p256"]
    w2p6, w2w6, w2pr6, w2b6 = r2["w2_256"]
    wc6_thr, wc6_pg, wc6_pu, wc6_adv = r2["best_wc_256"]
    print(f"[exact] C2B Pow2LCG256(8->10, MSB): 1-bit=balanced, TV={p256['tv']} ({fmt_dec(p256['tv'])}), "
          f"max2word(pos={w2p6},w={mask_to_str(w2w6, 2)})={w2pr6} bias={w2b6} ({fmt_dec(w2b6)}), "
          f"00-count(#00>={wc6_thr}) p_gen={wc6_pg} p_unif={wc6_pu} Adv={wc6_adv} ({fmt_dec(wc6_adv)}), "
          f"maxWalsh(mask={mask_to_str(p256['max_nonzero_mask'], 10)}) |p_hat|={p256['max_nonzero_abs']}")

    pf = r3["feistel"]
    p3 = r3["nl3"]
    print(f"[exact] C3A FeistelNL(6->8): 1-wise=exact, 2-wise=exact(28/28), "
          f"max|p_hat|={pf['max_nonzero_abs']} (<1 nonlinear), "
          f"masks={mask_to_str(r3['alpha_r1'], 8)},{mask_to_str(r3['alpha_r2'], 8)} Adv_parity={r3['adv_r1']} "
          f"TV={pf['tv']} nz_by_wt={r3['nz_by_wt_feistel']}")
    print(f"[exact] C3B NL3wise(7->8): 1-,2-,3-wise=exact(56/56 triples), "
          f"max|p_hat|={p3['max_nonzero_abs']} (<1 nonlinear), "
          f"wt4_mask={mask_to_str(r3['alpha_wt4'], 8)} Adv_parity={r3['adv_wt4']} TV={p3['tv']}")

    ph = r4["prof"]
    print(f"[exact] C4 LinearHash(8->4): TV={ph['tv']}, max|p_hat|={ph['max_nonzero_abs']}, "
          f"all k=1..4 word bias=0, coll={ph['coll_prob']}, distinct_coll={ph['distinct_coll']}, "
          f"|ker A|={r4['kernel_size']} (O(1) collision & preimage break, Pr=1)")

    pm = r5["mod13"]
    pp = r5["par_leak"]
    print(f"[exact] C5A Mod13Hash(8->4): TV={pm['tv']} ({fmt_dec(pm['tv'])}), "
          f"coll={pm['coll_prob']} ({fmt_dec(pm['coll_prob'])}) > 1/16 ({fmt_dec(Fraction(1, 16))}), "
          f"excess={pm['coll_prob'] - Fraction(1, 16)} ({fmt_dec(pm['coll_prob'] - Fraction(1, 16))}), "
          f"distinct_coll={pm['distinct_coll']} ({fmt_dec(pm['distinct_coll'])}) > 1/17 ({fmt_dec(Fraction(1, 17))}), "
          f"chi2={pm['chi2']} ({fmt_dec(pm['chi2'])})")
    print(f"[exact] C5B ParityLeakHash(8->4): full_support=True, 3-wise=exact, "
          f"only_nonzero_mask=1111 p_hat={pp['walsh'][15]}, TV={pp['tv']}, "
          f"coll={pp['coll_prob']} ({fmt_dec(pp['coll_prob'])}) > 1/16, "
          f"excess={pp['coll_prob'] - Fraction(1, 16)}, "
          f"distinct_coll={pp['distinct_coll']} ({fmt_dec(pp['distinct_coll'])}) > 1/17")

    print("-" * 84)
    print(f"Summary: C1={c1 - c0}, C2={c2 - c1}, C3={c3 - c2}, C4={c4 - c3}, C5={c5 - c4}, "
          f"AST={c6 - c5} ({n_fns} functions, 0 excluded, ZERO floats), TOTAL [exact] checks={EXACT_CHECKS}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-note",
        action="store_true",
        help="verify every [exact] certificate line against notes/phase29/cryptographic-distinguisher-scope.md",
    )
    args = parser.parse_args()
    if args.check_note:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            run_report()
        actual = [line for line in buf.getvalue().splitlines() if line.startswith("[exact] ")]
        note_path = Path(__file__).resolve().parents[1].joinpath(
            "notes", "phase29", "cryptographic-distinguisher-scope.md"
        )
        reference = [line for line in note_path.read_text(encoding="utf-8").splitlines() if line.startswith("[exact] ")]
        if actual != reference:
            raise AssertionError(f"[exact] transcript mismatch against {note_path}")
        print(f"Verified {len(actual)} [exact] lines and {EXACT_CHECKS} exact checks against {note_path.name}.")
    else:
        run_report()


if __name__ == "__main__":
    main()
