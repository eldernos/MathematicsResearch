"""Phase 49 W1-A1: exact replay for the pair-frequency separation at binary
one-frequency 10/17 between two divisibility-chain Lambert sums.

    x(m) = sum_{i>=1} 1/(2^{a_i} - 1),  a_1 = 2,  a_{i+1} = m_i a_i.

Chain A: stem (2,2,5), blocks (2,4,4,17 c_r - 9) for r >= 1.
Chain B: stem (2,2,5), block (2,3,3,2) at r = 1, blocks (18,4,4,17 c_r - 1)
for r >= 2.  Here c_r = t_{4r+3} - 1 and t_k is the trailing run of ones of
the padded length-a_k word D_k, with D_1 = 01 and
D_{k+1} = D_k^{m_k - 1} (D_k + 1).

Exact integer and Fraction arithmetic only; no floats, no assert statements.
Run under both `python` and `python -O`; stdout must be identical.
"""

import sys
from fractions import Fraction


LOW_BITS = 4096          # precision of the low-bit (2-adic) chain model
FULL_LEVEL = 12          # direct big-integer construction up to D_12
STRING_LEVEL = 11        # independent character-string counting up to D_11
BLOCKS = 60              # blocks r = 1..BLOCKS-1 for the exact enclosures
TARGET = Fraction(163, 500)
TEN_17 = Fraction(10, 17)
CHECKS = [0]


def require(condition, message):
    CHECKS[0] += 1
    if not condition:
        raise RuntimeError(message)


def v2(value):
    require(value > 0, "2-adic valuation of a non-positive value")
    return (value & -value).bit_length() - 1


def popcount(value):
    return bin(value).count("1")


def trailing_ones(value):
    return v2(value + 1)


def bit(value, index):
    return (value >> index) & 1


# ----------------------------------------------------------------------------
# Multiplier rules.  The carry c_r is supplied by the caller, who must compute
# it from the chain built so far (causality is checked separately).
# ----------------------------------------------------------------------------

STEM = (2, 2, 5)


def rule_a(i, carry):
    if i <= 3:
        return STEM[i - 1]
    pos = i % 4
    if pos == 3:
        return 17 * carry(i // 4) - 9
    return (2, 4, 4)[pos]


def rule_b(i, carry):
    if i <= 3:
        return STEM[i - 1]
    r, pos = divmod(i, 4)
    if r == 1:
        return (2, 3, 3, 2)[pos]
    if pos == 3:
        return 17 * carry(r) - 1
    return (18, 4, 4)[pos]


# ----------------------------------------------------------------------------
# Direct construction of the padded words D_k as big integers (MSB = first
# binary digit after the point).
# ----------------------------------------------------------------------------

def repeat_word(word, length, copies):
    acc, acc_len, block, block_len, left = 0, 0, word, length, copies
    while left:
        if left & 1:
            acc = (acc << block_len) | block
            acc_len += block_len
        block = (block << block_len) | block
        block_len *= 2
        left >>= 1
    require(acc_len == length * copies, "repeat length mismatch")
    return acc


def rotl(word, length):
    mask = (1 << length) - 1
    return ((word << 1) | (word >> (length - 1))) & mask


def cyclic_11(word, length):
    """Cyclic overlapping count of 11: starts n = 0..length-1, pair (n, n+1 mod length)."""
    return popcount(word & rotl(word, length))


def linear_11(word, length):
    """Overlapping starts n = 0..length-2 only (no wrap)."""
    return popcount(word & (word >> 1))


def string_cyclic_11(word, length):
    text = format(word, "0{}b".format(length))
    require(len(text) == length, "padded word overflow")
    count = 0
    for n in range(length):
        if text[n] == "1" and text[(n + 1) % length] == "1":
            count += 1
    return count, text


def build_full(rule, top_level):
    """Return lists indexed by k = 1..top_level of (a_k, w_k), plus multipliers."""
    a = {1: 2}
    w = {1: 1}
    m = {}

    def carry(r):
        k = 4 * r + 3
        require(k in w, "carry requested before D_{4r+3} exists")
        return trailing_ones(w[k]) - 1

    for k in range(1, top_level):
        m[k] = rule(k, carry)
        require(m[k] >= 2, "inadmissible multiplier m_%d = %d" % (k, m[k]))
        base = repeat_word(w[k], a[k], m[k])
        a[k + 1] = a[k] * m[k]
        w[k + 1] = base + 1
        require(w[k + 1] < (1 << (a[k + 1] - 1)), "D_{k+1} must start with 0")
    return a, w, m


# ----------------------------------------------------------------------------
# Low-bit (mod 2^LOW_BITS) model of an arbitrary long prefix of the chain.
# ----------------------------------------------------------------------------

def build_low(rule, top_level):
    mod = 1 << LOW_BITS
    a = {1: 2}
    w = {1: 1}
    m = {}
    carry_early = {}

    def carry(r):
        k = 4 * r + 3
        value = w[k] + 1
        require(value % mod != 0, "precision exhausted")
        t = v2(value)
        require(t + 2 < LOW_BITS, "precision exhausted")
        return t - 1

    for k in range(1, top_level):
        if k % 4 == 0:
            # c_{k/4} computed before m_{4r}, m_{4r+1}, m_{4r+2}, m_{4r+3}
            carry_early[k // 4] = v2((w[k] + 4) % mod) - 1
        m[k] = rule(k, carry)
        require(m[k] >= 2, "inadmissible multiplier m_%d = %d" % (k, m[k]))
        geom = 0
        for i in range(m[k]):
            shift = i * a[k]
            if shift >= LOW_BITS:
                break
            geom |= 1 << shift
        a[k + 1] = a[k] * m[k]
        w[k + 1] = (w[k] * geom + 1) % mod
    return a, w, m, carry_early


def level_data(a, w, top_level):
    """t_k, beta_k = bit_{t_k+1}(w_{k+1}), Delta_k = beta_k - max(t_k-1,0)."""
    t, beta, delta = {}, {}, {}
    for k in range(1, top_level):
        t[k] = trailing_ones(w[k])
        beta[k] = bit(w[k + 1], t[k] + 1)
        delta[k] = beta[k] - max(t[k] - 1, 0)
    return t, beta, delta


# ----------------------------------------------------------------------------
# Section 1: direct words, stem, supplied level-11 values, edit audit.
# ----------------------------------------------------------------------------

def direct_section(name, rule, supplied_a11, supplied_c11):
    print("== Chain %s: direct construction to level %d ==" % (name, FULL_LEVEL))
    a, w, m = build_full(rule, FULL_LEVEL)
    stem_words = {1: "01", 2: "0110", 3: "01100111",
                  4: "0110011101100111011001110110011101101000"}
    for k, text in stem_words.items():
        require(format(w[k], "0{}b".format(a[k])) == text, "stem word D_%d" % k)
    require((a[2], a[3], a[4]) == (4, 8, 40), "stem periods")
    require(cyclic_11(w[4], 40) == 13 and popcount(w[4]) == 23, "stem counts C_4=13, ones=23")

    counts, ones = {}, {}
    for k in range(1, FULL_LEVEL + 1):
        counts[k] = cyclic_11(w[k], a[k])
        ones[k] = popcount(w[k])
        require(counts[k] == linear_11(w[k], a[k]), "wrap pair must be 00/10 since D_k starts with 0")
        if k <= STRING_LEVEL:
            scount, text = string_cyclic_11(w[k], a[k])
            require(scount == counts[k], "string count disagrees at level %d" % k)
            require(text[0] == "0", "D_k starts with 0")
    print("  multipliers m_1..m_%d = %s" % (FULL_LEVEL - 1, [m[k] for k in range(1, FULL_LEVEL)]))
    print("  periods a_k: " + ", ".join("a_%d=%d" % (k, a[k]) for k in range(1, FULL_LEVEL + 1)))
    print("  cyclic 11 counts: " + ", ".join("C_%d=%d" % (k, counts[k]) for k in range(1, FULL_LEVEL + 1)))
    require(a[11] == supplied_a11 and counts[11] == supplied_c11, "supplied level-11 values")
    print("  supplied level-11 values confirmed: a_11=%d, C_11=%d" % (a[11], counts[11]))

    t, beta, delta = level_data(a, w, FULL_LEVEL)
    for k in range(1, FULL_LEVEL):
        mk = m[k]
        base = repeat_word(w[k], a[k], mk)
        length = a[k + 1]
        require(cyclic_11(base, length) == mk * counts[k], "cyclic count of D_k^m is m C_k")
        require(popcount(base) == mk * ones[k], "ones of D_k^m")
        changed_bits = popcount(base ^ w[k + 1])
        changed_starts = popcount((base & rotl(base, length)) ^ (w[k + 1] & rotl(w[k + 1], length)))
        require(changed_bits == t[k] + 1, "exactly t_k + 1 bits change")
        require(t[k] <= k, "trailing run bound t_k <= k")
        require(changed_starts <= t[k] + 2, "changed cyclic starts <= t_k + 2")
        require(t[k] + 2 <= k + 2 <= 2 * (k + 1), "t_k+2 <= k+2 <= 2(k+1)")
        require(counts[k + 1] - mk * counts[k] == delta[k], "Delta formula at level %d" % k)
        require(abs(delta[k]) <= max(1, t[k] - 1), "|Delta_k| <= max(1, t_k - 1)")
        require(ones[k + 1] - mk * ones[k] == 1 - t[k], "ones increment 1 - t_k")
        require(a[k + 1] >= t[k] + 2 and (k < 2 or a[k] >= t[k] + 2), "edit window fits")
    # actual digits: w_k = floor(2^{a_k} x) for k <= 7, enclosing x between
    # P = sum_{i <= k+2} 1/(2^{a_i}-1) and P + 4/2^{a_{k+3}} (tail majorant).
    for k in range(1, 8):
        lower = sum((Fraction(1, 2 ** a[i] - 1) for i in range(1, k + 3)), Fraction(0))
        upper = lower + Fraction(4, 2 ** a[k + 3])
        scale = 2 ** a[k]
        require((lower * scale).__floor__() == w[k] == (upper * scale).__floor__(),
                "floor identity w_k = floor(2^{a_k} x) at k=%d" % k)
    print("  floor identity w_k = floor(2^(a_k) x) checked for k <= 7 by rational enclosure")
    print("  t_k  = %s" % [t[k] for k in range(1, FULL_LEVEL)])
    print("  D_k  = %s (Delta_k = C_{k+1} - m_k C_k)" % [delta[k] for k in range(1, FULL_LEVEL)])
    print("  edit audit: changed bits = t_k+1, changed cyclic starts <= t_k+2, |Delta_k| <= max(1,t_k-1)")
    # causality: c_r = v2(w_{4r}+4) - 1, independent of the block's own multipliers
    for r in (1, 2):
        early = v2((w[4 * r] + 4) % (1 << a[4 * r])) - 1
        require(early == t[4 * r + 3] - 1, "causal carry formula at r=%d" % r)
    print("  causal carries c_1=%d, c_2=%d (= v2(w_{4r}+4)-1, fixed before m_{4r})"
          % (t[7] - 1, t[11] - 1))
    return a, w, m, counts, ones, t, delta


# ----------------------------------------------------------------------------
# Section 2: long low-bit chain, residue laws, frequency identities, enclosures.
# ----------------------------------------------------------------------------

def tail_bound(j, a_j):
    """Rigorous |p - C_j/a_j| <= j / a_j for j >= 2 (from |Delta_k| <= k-1)."""
    require(j >= 2, "tail bound needs j >= 2")
    return Fraction(j, a_j)


def decimal(value, digits):
    sign = "-" if value < 0 else ""
    value = abs(value)
    scaled = value.numerator * 10 ** digits // value.denominator
    whole, frac = divmod(scaled, 10 ** digits)
    return "%s%d.%s" % (sign, whole, str(frac).rjust(digits, "0"))


def low_section(name, rule, full, residual_rule):
    a_f, w_f, m_f, counts_f, ones_f, t_f, delta_f = full
    top = 4 * BLOCKS
    a, w, m, carry_early = build_low(rule, top + 1)
    t, beta, delta = level_data(a, w, top + 1)
    mod = 1 << LOW_BITS
    for k in range(1, FULL_LEVEL):
        require(m[k] == m_f[k] and a[k] == a_f[k], "low/full multiplier agreement")
        require(w[k] == w_f[k] % mod, "low/full word agreement")
        require(t[k] == t_f[k] and delta[k] == delta_f[k], "low/full t, Delta agreement")
    # level-counter congruence and residue laws
    for k in range(2, top + 1):
        require(w[k] % 16 == (k + 4) % 16, "w_k = k + 4 mod 16 for k >= 2")
    for k in range(2, top):
        require(w[k + 1] % (1 << min(a[k], LOW_BITS)) == (w[k] + 1) % (1 << min(a[k], LOW_BITS)),
                "w_{k+1} = w_k + 1 mod 2^{a_k}")
    for r in range(1, BLOCKS):
        c = t[4 * r + 3] - 1
        require(carry_early[r] == c, "causal carry at block %d" % r)
        require(t[4 * r] == 0 and t[4 * r + 1] == 1 and t[4 * r + 2] == 0, "t residue law")
        require(delta[4 * r] == 0, "Delta_{4r} = 0")
        require(delta[4 * r + 1] == (1 if r % 2 == 0 else 0), "Delta_{4r+1} = [r even]")
        require(delta[4 * r + 2] == 1, "Delta_{4r+2} = 1")
        if r % 2 == 1:
            require(c == 1, "odd block: c_r = 1")
            require(delta[4 * r + 3] == (0 if r % 4 == 1 else -1),
                    "odd block: Delta_{4r+3} = 0 (r = 1 mod 4), -1 (r = 3 mod 4)")
        else:
            require(c >= 2, "even block: c_r >= 2")
            if r % 4 == 0:
                require(c == 2, "r = 0 mod 4: c_r = 2")
            else:
                require(c >= 3, "r = 2 mod 4: c_r >= 3")
            require(delta[4 * r + 3] in (1 - c, -c), "even block Delta = beta - c")
    carries = [t[4 * r + 3] - 1 for r in range(1, BLOCKS)]
    print("== Chain %s: low-bit model to level %d (mod 2^%d) ==" % (name, top, LOW_BITS))
    print("  carries c_1..c_24 = %s" % carries[:24])
    print("  last multipliers m_{4r+3}, r=1..12: %s" % [m[4 * r + 3] for r in range(1, 13)])
    require(min(m[k] for k in range(1, top + 1)) >= 2, "all multipliers >= 2")

    # one-frequency: exact telescoping identity with the prescribed residuals
    partial = Fraction(1, 2)
    for k in range(1, top + 1):
        partial += Fraction(1 - t[k], a[k + 1])
        if k % 4 == 3:
            R = k // 4
            u_next = residual_rule(R + 1)
            require(partial + u_next / a[k + 1] == TEN_17,
                    "one-frequency telescoping identity at R=%d" % R)
    # residual block maps u_r = F(u_{r+1})
    for r in range(1, BLOCKS):
        base = a[4 * r]
        c = t[4 * r + 3] - 1
        image = (Fraction(base, a[4 * r + 1]) + Fraction(base, a[4 * r + 3])
                 + (residual_rule(r + 1) - c) * Fraction(base, a[4 * r + 4]))
        require(image == residual_rule(r), "residual fixed-point identity at r=%d" % r)
    print("  one-frequency: 1/2 + sum_{k<=4R+3}(1-t_k)/a_{k+1} + u_{R+1}/a_{4R+4} = 10/17 for R=0..%d"
          % (BLOCKS - 1))

    # pair frequency: exact partial sums and rigorous enclosures
    C4 = Fraction(13, 40)
    partial11 = {4: C4}
    run = C4
    for k in range(4, top):
        run += Fraction(delta[k], a[k + 1])
        partial11[k + 1] = run
    require(partial11[11] == Fraction(counts_f[11], a_f[11]), "C_11/a_11 from Delta recurrence")
    require(partial11[12] == Fraction(counts_f[12], a_f[12]), "C_12/a_12 from Delta recurrence")
    lo = partial11[top] - tail_bound(top, a[top])
    hi = partial11[top] + tail_bound(top, a[top])
    width = hi - lo
    require(width * 10 ** 40 < 1, "enclosure width below 1e-40")
    print("  p_11 in [%s, %s] (width < 1e-40, tail bound K/a_K at K=%d)"
          % (decimal(lo, 30), decimal(hi, 30), top))
    return a, w, m, t, delta, lo, hi, partial11


def residual_a(r):
    return Fraction(9, 17)


def residual_b(r):
    return Fraction(9, 17) if r == 1 else Fraction(1, 17)


# ----------------------------------------------------------------------------
# Section 3: tail-bound constants.
# ----------------------------------------------------------------------------

def tail_constants():
    print("== Tail constants ==")
    for j in range(1, 41):
        for n_max in range(1, 61):
            s_cons = sum((Fraction(j + n, 2 ** n) for n in range(1, n_max + 1)), Fraction(0))
            s_win = sum((Fraction(j + n + 1, 2 ** n) for n in range(1, n_max + 1)), Fraction(0))
            s_exact = sum((Fraction(j + n - 2, 2 ** n) for n in range(1, n_max + 1)), Fraction(0))
            require(s_cons == (j + 2) - Fraction(j + n_max + 2, 2 ** n_max), "sum (j+n)/2^n")
            require(s_win == (j + 3) - Fraction(j + n_max + 3, 2 ** n_max), "sum (j+n+1)/2^n")
            require(s_exact == j - Fraction(j + n_max, 2 ** n_max), "sum (j+n-2)/2^n")
    print("  sum_{n>=1} 2(j+n)/2^n = 2(j+2)   [B_i = 2(i+1): handoff bound 2(j+2)/a_j]")
    print("  sum_{n>=1} (j+n+1)/2^n = j+3     [B_i = t_i+2 <= i+2 window bound (j+3)/a_j]")
    print("  sum_{n>=1} (j+n-2)/2^n = j       [B_i = |Delta_i| <= i-1 exact bound j/a_j, j>=2]")
    for j in range(1, 41):
        require(2 * (j + 2) >= j + 3 >= j, "ordering of constants")


# ----------------------------------------------------------------------------
# Section 4: final inequalities.
# ----------------------------------------------------------------------------

def final_inequalities(data_a, data_b):
    print("== Final inequalities ==")
    a11a, c11a = 327680, 106757
    a11b, c11b = 414720, 135365
    e11 = 2 * (11 + 2)
    require(e11 == 26, "E_11 = 2(11+2) = 26")
    require((c11a + e11) * 500 < 163 * a11a, "A upper bound at j=11")
    require((c11b - e11) * 500 > 163 * a11b, "B lower bound at j=11")
    print("  (106757 + 26) * 500 = %d < %d = 163 * 327680" % ((c11a + e11) * 500, 163 * a11a))
    print("  (135365 - 26) * 500 = %d > %d = 163 * 414720" % ((c11b - e11) * 500, 163 * a11b))
    max_ea = (163 * a11a - 1) // 500 - c11a
    max_eb = c11b - (163 * a11b // 500 + 1)
    require((c11a + max_ea) * 500 < 163 * a11a and (c11a + max_ea + 1) * 500 >= 163 * a11a, "max E_A")
    require((c11b - max_eb) * 500 > 163 * a11b and (c11b - max_eb - 1) * 500 <= 163 * a11b, "max E_B")
    print("  largest admissible integer E: A %d, B %d; conservative 26, window 14, exact 11"
          % (max_ea, max_eb))
    for e in (14, 11):
        require((c11a + e) * 500 < 163 * a11a and (c11b - e) * 500 > 163 * a11b, "sharper E")

    # structural proof: p_A < 3337/10240 < 163/500 < 47/144 < p_B
    a_a, t_a, d_a = data_a[0], data_a[3], data_a[4]
    a_b, t_b, d_b = data_b[0], data_b[3], data_b[4]
    require(a_a[7] == 1280 and a_a[8] == 10240 and a_b[7] == 720 and a_b[8] == 1440, "a_7, a_8")
    require(data_a[7][8] == Fraction(13, 40) + Fraction(1, 1280) == Fraction(417, 1280), "C_8/a_8 for A")
    require(data_b[7][8] == Fraction(13, 40) + Fraction(1, 720) == Fraction(47, 144), "C_8/a_8 for B")
    require(d_a[11] == -2 and d_b[11] == -2, "Delta_11 = -2 (c_2 = 3, beta_2 = 1)")
    require(a_a[12] == 1344 * a_a[8] and a_b[12] == 14400 * a_b[8], "a_12/a_8")
    v3 = Fraction(12)          # |V_3| <= 12 from the j/a_j bound at j = 12
    v2a_hi = Fraction(1, 8) + Fraction(1, 32) + (Fraction(-2) + v3) / 1344
    v2b_lo = Fraction(1, 72) + Fraction(1, 288) + (Fraction(-2) - v3) / 14400
    pa_hi = Fraction(417, 1280) + v2a_hi / 10240
    pb_lo = Fraction(47, 144) + v2b_lo / 1440
    require(v2a_hi < 1 and v2b_lo > 0, "block-2 normalized tails")
    require(pa_hi < Fraction(3337, 10240) < TARGET < Fraction(47, 144) < pb_lo, "structural chain")
    print("  structural: p_A <= 417/1280 + V_2/10240 with V_2 <= %s < 1, so p_A < 3337/10240" % v2a_hi)
    print("  structural: p_B >= 47/144 + V_2/1440 with V_2 >= %s > 0, so p_B > 47/144" % v2b_lo)
    print("  3337/10240 < 163/500 < 47/144:  %d < %d,  %d < %d"
          % (3337 * 500, 163 * 10240, 163 * 144, 47 * 500))

    lo_a, hi_a = data_a[5], data_a[6]
    lo_b, hi_b = data_b[5], data_b[6]
    require(hi_a < TARGET < lo_b, "enclosure separation")
    require(lo_a > Fraction(13, 40) and hi_b < Fraction(10, 17), "sanity ranges")
    print("  enclosures: p_11(x_A) < 163/500 < p_11(x_B) with gap >= %s" % decimal(lo_b - hi_a, 12))


def check_python_mode():
    # The verdict must not depend on -O; no assert statements are used.
    print("== Mode ==")
    print("  checks independent of optimization flag; Python %d.%d" % sys.version_info[:2])


def main():
    full_a = direct_section("A", rule_a, 327680, 106757)
    full_b = direct_section("B", rule_b, 414720, 135365)
    low_a = low_section("A", rule_a, full_a, residual_a)
    low_b = low_section("B", rule_b, full_b, residual_b)
    # the carries agree for both chains while 4r+4 <= a_6(B) = 240 (same a_i < 240)
    for r in range(1, 59):
        require(low_a[3][4 * r + 3] == low_b[3][4 * r + 3], "common carries for r <= 58")
    print("== Common carries: c_r(A) = c_r(B) for 1 <= r <= 58 ==")
    tail_constants()
    final_inequalities(low_a, low_b)
    check_python_mode()
    print("ALL %d CHECKS PASSED" % CHECKS[0])


if __name__ == "__main__":
    main()
