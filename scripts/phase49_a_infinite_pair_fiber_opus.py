"""Phase 49 W2-A: continuum pair-frequency fibres of binary Lambert chains.

    x(m) = sum_{i>=1} 1/(2^{a_i} - 1),  a_1 = 2,  a_{i+1} = m_i a_i.

D_k is the padded length-a_k binary word of w_k, with w_1 = 1 and
w_{k+1} = w_k (1 + B_k + ... + B_k^{m_k-1}) + 1, B_k = 2^{a_k}.  t_k is the
trailing run of ones of D_k, c_r = t_{4r+3} - 1, and C_k is the cyclic count
of overlapping `11` in D_k.  Block r assigns (b, q1, q2, j) to
(m_{4r}, m_{4r+1}, m_{4r+2}, m_{4r+3}) and p = q1 q2.

The script verifies, with exact integers and Fractions only:
  1. the exact 2-adic carry law c_r = 1 + v_2(r + theta),
     beta_r = bit 1 of the odd part of r + theta, theta = 1 + Omega/4,
     Omega = sum_h nu(h) 2^h, nu(h) = #{i : a_i | h};
  2. the per-block pair recursion V_r = [r even]/(b q1) + 1/(b p)
     + (delta_r + V_{r+1})/(b p j), delta_r = beta_r - c_r, against direct
     big-integer words;
  3. carry invariance at the branching block and the exact first block at
     which a factorization swap changes a later carry;
  4. the 10/17 Cantor family, uniform bounds, separation and enclosures;
  5. factorization branching for universal fixed residuals (rational
     families), residual branching at 3/5, delayed switching;
  6. the irrational repair/branch interval certificate and an exact
     Q(sqrt 2) run.
No floats, no assert statements.  Output is identical under python and
python -O.
"""

import ast
import sys
from bisect import bisect_right
from fractions import Fraction
from math import isqrt


CHECKS = [0]


def require(condition, message):
    CHECKS[0] += 1
    if not condition:
        raise RuntimeError(message)


def v2(value):
    require(value > 0, "valuation of a non-positive value")
    return (value & -value).bit_length() - 1


def floor_frac(x):
    return x.numerator // x.denominator


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def is_composite(n):
    return n >= 4 and not is_prime(n)


def smallest_factor(n):
    d = 2
    while n % d:
        d += 1
    return d


def is_branchable(n):
    """Composite with two ordered factorizations having distinct first factors."""
    if not is_composite(n):
        return False
    q = smallest_factor(n)
    return q * q != n


def fmt(x, digits=30):
    """Decimal rendering of a Fraction, truncated toward minus infinity."""
    sign = "-" if x < 0 else ""
    x = abs(x)
    whole = floor_frac(x)
    frac = x - whole
    scaled = floor_frac(frac * 10 ** digits)
    return "%s%d.%0*d" % (sign, whole, digits, scaled)


def fmt_up(x, digits):
    """Decimal rendering of a positive Fraction, rounded up (outward for upper bounds)."""
    require(x > 0, "fmt_up needs x > 0")
    scaled = ceil_frac(x * 10 ** digits)
    return "%d.%0*d" % (scaled // 10 ** digits, digits, scaled % 10 ** digits)


# ----------------------------------------------------------------------------
# 1. Chains, direct words, low-bit model and the exact carry law
# ----------------------------------------------------------------------------

class Chain:
    """A chain built causally: rule(i, chain) returns m_i, and may call
    chain.carry(r) for blocks whose carry is already determined."""

    def __init__(self, rule, levels):
        self.rule = rule
        self.m = {}
        self.a = {1: 2}
        self.levels = levels
        self.carries = {}
        for i in range(1, levels):
            mi = rule(i, self)
            require(mi >= 2, "multiplier below 2")
            self.m[i] = mi
            self.a[i + 1] = mi * self.a[i]

    def denominators_upto(self, bound):
        return [self.a[i] for i in sorted(self.a) if self.a[i] <= bound]

    def carry(self, r):
        if r not in self.carries:
            self.carries[r] = carry_law(self.denominators_upto(4 * r + 12), r)
        return self.carries[r]


def omega_mod(denoms, bits):
    total = 0
    for a in denoms:
        h = a
        while h < bits:
            total += 1 << h
            h += a
    return total % (1 << bits)


def theta_mod(denoms, bits):
    omega = omega_mod(denoms, bits + 2)
    require(omega % 4 == 0, "Omega not divisible by 4")
    return (1 + omega // 4) % (1 << bits)


def carry_law(denoms, r):
    """(c_r, beta_r) from the denominators <= 4r+12 (all of them must be given)."""
    bits = 4 * r + 8
    s = (r + theta_mod(denoms, bits)) % (1 << bits)
    v = v2(s)
    require(v + 2 < bits, "carry law precision")
    return (1 + v, (s >> (v + 1)) & 1)


def direct_words(chain, top):
    """w_k, C_k, N_k, t_k for k <= top by big-integer construction."""
    out = {}
    w = 1
    for k in range(1, top + 1):
        a = chain.a[k]
        rot = (w >> 1) | ((w & 1) << (a - 1))
        out[k] = (w, (w & rot).bit_count(), w.bit_count(), v2(w + 1))
        if k < top:
            mk = chain.m[k]
            big = 1 << a
            geo = ((1 << (a * mk)) - 1) // (big - 1)
            w = w * geo + 1
    return out


def lowbit_trailing(chain, top, bits):
    """t_k from the recursion modulo 2^bits (valid while t_k < bits)."""
    mask = (1 << bits) - 1
    w = 1
    res = {}
    for k in range(1, top + 1):
        t = v2((w + 1) & mask) if (w + 1) & mask else bits
        require(t < bits, "low-bit precision exhausted")
        res[k] = (t, w)
        if k < top:
            a = chain.a[k]
            geo = 0
            i = 0
            while i < chain.m[k] and i * a < bits:
                geo += 1 << (i * a)
                i += 1
            w = (w * geo + 1) & mask
    return res


# ----------------------------------------------------------------------------
# 2. Block descriptions and the pair recursion
# ----------------------------------------------------------------------------

def stem_rule(stem, block):
    """block(r, chain) -> (b, q1, q2, j)."""
    def rule(i, chain):
        if i <= 3:
            return stem[i - 1]
        r, pos = divmod(i, 4)
        return block(r, chain)[pos]
    return rule


def memo_block(fn):
    cache = {}

    def block(r, chain):
        key = (id(chain), r)
        if key not in cache:
            cache[key] = fn(r, chain)
        return cache[key]
    return block


def block_params(chain, r):
    return (chain.m[4 * r], chain.m[4 * r + 1], chain.m[4 * r + 2], chain.m[4 * r + 3])


def v_step(r, params, carry_beta, v_next):
    b, q1, q2, j = params
    c, beta = carry_beta
    p = q1 * q2
    even = 1 if r % 2 == 0 else 0
    return Fraction(even, b * q1) + Fraction(1, b * p) + (beta - c + v_next) / (b * p * j)


def p11_enclosure(chain, blocks, c4, lo, hi):
    """p11 in [C_4 + V_1(lo)]/a_4 .. [C_4 + V_1(hi)]/a_4 with V_{blocks+1} in [lo, hi]."""
    vlo, vhi = lo, hi
    for r in range(blocks, 0, -1):
        params = block_params(chain, r)
        cb = chain.carry(r)
        vlo = v_step(r, params, cb, vlo)
        vhi = v_step(r, params, cb, vhi)
    a4 = chain.a[4]
    return (c4 + vlo) / a4, (c4 + vhi) / a4


def table_delta(chain, k):
    r, pos = divmod(k, 4)
    if pos == 0:
        return 0
    if pos == 1:
        return 1 if r % 2 == 0 else 0
    if pos == 2:
        return 1
    c, beta = chain.carry(r)
    return beta - c


def check_chain_against_words(name, chain, top):
    words = direct_words(chain, top)
    low = lowbit_trailing(chain, top, 2048)
    for k in range(1, top + 1):
        require(words[k][3] == low[k][0], name + ": low-bit trailing mismatch")
        # exact carry law for t_k, any k: t_k = v_2(k + 1 + Omega)
        bits = k + 4
        om = omega_mod(chain.denominators_upto(bits + 2), bits)
        require(v2((k + 1 + om) % (1 << bits)) == words[k][3], name + ": t_k law")
    for k in range(4, top):
        delta = words[k + 1][1] - chain.m[k] * words[k][1]
        require(delta == table_delta(chain, k), name + ": Delta table at k=%d" % k)
        r, pos = divmod(k, 4)
        if pos == 3:
            c, beta = chain.carry(r)
            require(words[k][3] == c + 1, name + ": carry law c_r")
            z = words[k + 1][0]
            require(((z >> (c + 2)) & 1) == beta, name + ": beta law")
    # V recursion closes the count exactly at the last full block
    rmax = (top - 4) // 4
    if rmax >= 1:
        vtail = Fraction(0)
        k_end = 4 * rmax + 4
        # exact: C_{k_end}/a_{k_end} = C_4/a_4 + sum_{4<=k<k_end} Delta_k/a_{k+1}
        acc = Fraction(words[4][1], chain.a[4])
        for k in range(4, k_end):
            acc += Fraction(table_delta(chain, k), chain.a[k + 1])
        require(acc == Fraction(words[k_end][1], chain.a[k_end]), name + ": telescoped count")
        vexact = Fraction(0)
        for r in range(rmax, 0, -1):
            vexact = v_step(r, block_params(chain, r), chain.carry(r), vexact)
        require(Fraction(words[4][1], chain.a[4]) + vexact / chain.a[4] == acc,
                name + ": V recursion equals count")
        del vtail
    return words


# ----------------------------------------------------------------------------
# Chain families
# ----------------------------------------------------------------------------

STEM = (2, 2, 5)


def family_1017(choice):
    """Blocks (2, q1, 16/q1, 17 c_r - 9); choice(r) -> q1 in {2,4,8}."""
    def block(r, chain):
        q1 = choice(r)
        return (2, q1, 16 // q1, 17 * chain.carry(r)[0] - 9)
    return stem_rule(STEM, memo_block(block))


def chain_b_rule():
    def block(r, chain):
        if r == 1:
            return (2, 3, 3, 2)
        return (18, 4, 4, 17 * chain.carry(r)[0] - 1)
    return stem_rule(STEM, memo_block(block))


def delayed_rule(R):
    """Chain A for r < R, (2,3,3,2) at odd R (carry 1), then (18,4,4,17c-1)."""
    def block(r, chain):
        if r < R:
            return (2, 4, 4, 17 * chain.carry(r)[0] - 9)
        if r == R:
            return (2, 3, 3, 2)
        return (18, 4, 4, 17 * chain.carry(r)[0] - 1)
    return stem_rule(STEM, memo_block(block))


def fixed_rule(stem, A, B, b, factor_choice):
    def block(r, chain):
        q1, q2 = factor_choice(r)
        return (b, q1, q2, B * chain.carry(r)[0] - A)
    return stem_rule(stem, memo_block(block))


def three_fifths_rule(branch):
    """Stem (2,2,9), state 1/5; at r = 1 mod 4 with branch(r)=1 go to 3/5."""
    def block(r, chain):
        c = chain.carry(r)[0]
        if r % 4 == 1 and branch(r):
            return (6, 2, 2, 5 * c - 3)
        if r % 4 == 2 and branch(r - 1):
            return (2, 2, 2, 5 * c - 1)
        return (6, 2, 2, 5 * c - 1)
    return stem_rule((2, 2, 9), memo_block(block))


def residual_trace(chain, blocks, u1):
    """Check u_r = blockMap(u_{r+1}) backwards is consistent forwards:
    u_{r+1} = M u_r - K with K = (p+1) j - c_r, M = b p j."""
    u = u1
    seq = [u]
    for r in range(1, blocks + 1):
        b, q1, q2, j = block_params(chain, r)
        p = q1 * q2
        c = chain.carry(r)[0]
        u = b * p * j * u - ((p + 1) * j - c)
        seq.append(u)
    return seq


def ones_residual(chain, top, words, target):
    """R_i = num*a_i - den*N_i for a target num/den; returns list."""
    out = []
    for i in range(1, top + 1):
        out.append(target.numerator * chain.a[i] - target.denominator * words[i][2])
    return out


# ----------------------------------------------------------------------------
# main sections
# ----------------------------------------------------------------------------

def section_words():
    print("[1] exact carry law and pair recursion against direct words")
    cases = [
        ("A (q1=4 all)", Chain(family_1017(lambda r: 4), 13), 12),
        ("A, q1=2 at r=2", Chain(family_1017(lambda r: 2 if r == 2 else 4), 13), 12),
        ("A, q1=8 at r=2", Chain(family_1017(lambda r: 8 if r == 2 else 4), 13), 12),
        ("A, q1=2 at r=1", Chain(family_1017(lambda r: 2 if r == 1 else 4), 12), 11),
        ("B", Chain(chain_b_rule(), 12), 11),
        ("3/5 branch at r=1", Chain(three_fifths_rule(lambda r: 1), 12), 11),
        ("3/5 base", Chain(three_fifths_rule(lambda r: 0), 12), 11),
        ("u=4/7 (2,2,3)", Chain(fixed_rule(STEM, 4, 7, 2, lambda r: (2, 3)), 12), 11),
        ("u=4/7 (2,3,2)", Chain(fixed_rule(STEM, 4, 7, 2, lambda r: (3, 2)), 12), 11),
    ]
    out = {}
    for name, chain, top in cases:
        words = check_chain_against_words(name, chain, top)
        out[name] = (chain, words)
        print("  %-20s levels<=%2d  a_top=%d  C_top=%d  N_top=%d" % (
            name, top, chain.a[top], words[top][1], words[top][2]))
    # one-frequency residual pattern of the 10/17 family: R = 10 a - 17 N
    for name in ("A (q1=4 all)", "A, q1=2 at r=2", "A, q1=8 at r=2", "A, q1=2 at r=1"):
        chain, words = out[name]
        res = ones_residual(chain, len(words), words, Fraction(10, 17))
        for i in range(4, len(words) + 1):
            r, pos = divmod(i, 4)
            if pos == 2:
                expect = chain.m[4 * r + 1]
            else:
                expect = {0: 9, 1: 1, 3: -1}[pos]
            require(res[i - 1] == expect, name + ": residual R_i pattern")
        require(max(abs(x) for x in res) <= 9, name + ": |R_i| <= 9")
    print("  R_i = 10 a_i - 17 N_i follows (9, 1, q1, -1) on every block of all four 10/17 chains")
    # pair counts of the r=2 branches at level 12 (a_12 common)
    c12 = [out[n][1][12][1] for n in ("A, q1=2 at r=2", "A (q1=4 all)", "A, q1=8 at r=2")]
    a12 = out["A (q1=4 all)"][0].a[12]
    require(all(out[n][0].a[12] == a12 for n in ("A, q1=2 at r=2", "A, q1=8 at r=2")),
            "a_12 independent of the factorization")
    require(c12[0] > c12[1] > c12[2], "level-12 pair counts ordered by q1")
    print("  level 12 (a_12=%d): C_12 = %d (q1=2), %d (q1=4), %d (q1=8)" % (
        a12, c12[0], c12[1], c12[2]))
    # exact closed differences: C_12 differences = a_12 (1/(2q1) - 1/(2q1')) / a_8 ... check
    a8 = out["A (q1=4 all)"][0].a[8]
    require(Fraction(c12[0] - c12[1], a12) == Fraction(1, a8) * (Fraction(1, 4) - Fraction(1, 8)),
            "level-12 shift q1=2 vs 4")
    require(Fraction(c12[1] - c12[2], a12) == Fraction(1, a8) * (Fraction(1, 8) - Fraction(1, 16)),
            "level-12 shift q1=4 vs 8")
    print("  exact level-12 shifts: (C(2)-C(4))/a_12 = (1/8)/a_8, (C(4)-C(8))/a_12 = (1/16)/a_8")
    return out


def section_carry_invariance():
    print("[2] carry invariance and the change law at the first differing denominator L")
    # (a) within the horizon every carry agrees across the 10/17 family
    chains = [Chain(family_1017(lambda r, s=s: s[r % len(s)]), 4 * 61) for s in
              ((2,), (4,), (8,), (2, 8), (8, 2, 4))]
    for r in range(1, 61):
        vals = set(ch.carry(r) for ch in chains)
        require(len(vals) == 1, "carries differ inside the horizon")
    print("  c_r, beta_r agree for r <= 60 on five branch patterns:",
          [chains[0].carry(r)[0] for r in range(1, 17)])
    # causal check by low-bit model (true t_{4r+3}) for r <= 59
    for ch in chains[:3]:
        low = lowbit_trailing(ch, 4 * 60, 4096)
        for r in range(1, 60):
            require(low[4 * r + 3][0] - 1 == ch.carry(r)[0], "low-bit carry vs law")
            require(((low[4 * r + 4][1] >> (ch.carry(r)[0] + 2)) & 1) == ch.carry(r)[1],
                    "low-bit beta vs law")
    print("  carry law = low-bit model t_{4r+3}-1 and beta for r < 60 on three chains")
    # (b) exact first block where a swap changes a carry
    results = []
    for label, base, alt in (
            ("odd block r=1, (4,4) vs (2,8): a_6 = 320 vs 160", [2, 4, 8, 40, 80, 320],
             [2, 4, 8, 40, 80, 160]),
            ("even block r=2, (4,4) vs (2,8): a_10 = 81920 vs 40960",
             [2, 4, 8, 40, 80, 320, 1280, 10240, 20480, 81920],
             [2, 4, 8, 40, 80, 320, 1280, 10240, 20480, 40960])):
        L = min(set(base) ^ set(alt))
        e = L - 2
        th0 = theta_mod([a for a in base if a <= e + 3], e + 1)
        th1 = theta_mod([a for a in alt if a <= e + 3], e + 1)
        require(v2((th0 - th1) % (1 << (e + 1))) == e, "theta difference valuation")
        rstar = (-th0) % (1 << e)
        if rstar == 0:
            rstar = 1 << e
        s0 = (rstar + th0) % (1 << (e + 1))
        s1 = (rstar + th1) % (1 << (e + 1))
        require(s0 % (1 << e) == 0 and s1 % (1 << e) == 0, "both valuations >= e")
        require((s0 >> e) & 1 != (s1 >> e) & 1, "exactly one valuation equals e")
        # every smaller block has equal carries: v_2(r + theta) < e for r < r*
        require(rstar >= (L - 5) // 4, "first change respects the run bound")
        # first block where the pair (c_r, beta_r) changes: r** = -theta0 mod 2^(e-1)
        rr = (-th0) % (1 << (e - 1))
        if rr == 0:
            rr = 1 << (e - 1)
        t0 = (rr + th0) % (1 << (e + 1))
        t1 = (rr + th1) % (1 << (e + 1))
        if v2(t0) == e - 1:
            require(v2(t1) == e - 1, "c equal at r**")
            require(((t0 >> e) & 1) != ((t1 >> e) & 1), "beta differs at r**")
            kind = "beta changes, c = %d equal" % e
        else:
            require(rr == rstar, "r** = r* when the carry itself changes")
            kind = "carry changes"
        require(4 * rr + 2 >= e, "r** respects c_r <= 4r+2")
        results.append((label, e, rstar))
        print("  %s: theta0 - theta1 has valuation %d; carries agree for r < r* and differ"
              " at r* (and on the class r = r* mod 2^%d)" % (label, e, e))
        print("    r* has %d bits; r* mod 10^12 = %d" % (rstar.bit_length(), rstar % 10 ** 12))
        print("    (c_r, beta_r) agree for r < r** = -theta0 mod 2^%d: r** has %d bits,"
              " r** mod 10^12 = %d (%s)" % (e - 1, rr.bit_length(), rr % 10 ** 12, kind))
    return results


def bound_interval_1017():
    lo = Fraction(7, 255)
    hi = Fraction(9, 32)
    # odd block (c=1, j=8, delta in {0,-1}) maps [lo,hi] into itself
    for delta in (0, -1):
        for v in (lo, hi):
            out = Fraction(1, 32) + (delta + v) / 256
            require(lo <= out <= hi, "odd block leaves I")
    require(Fraction(1, 32) + (-1 + lo) / 256 == lo, "odd lower end is the fixed point")
    # even block (c>=2, j=17c-9, delta in {-c,1-c}), q1 in {2,4,8}
    alpha_lo = lo
    require(9 * 255 - 17 * 7 > 0, "lower quotient increasing in c")
    require(9 * 32 - 17 * 41 < 0, "upper quotient decreasing in c")
    elo = (-2 + alpha_lo) / 25
    ehi = (Fraction(41, 32) - 2) / 25
    require(ehi < 0, "even tail term negative")
    for c in range(2, 400):
        j = 17 * c - 9
        require((-c + lo) / j >= elo and (1 - c + hi) / j <= ehi, "even tail monotone check")
    sep = []
    for q1 in (2, 4, 8):
        low = Fraction(1, 2 * q1) + Fraction(1, 32) + elo / 32
        high = Fraction(1, 2 * q1) + Fraction(1, 32) + ehi / 32
        require(lo <= low and high < hi, "even block leaves I")
        sep.append((q1, low, high))
    require(sep[2][2] < sep[1][1] and sep[1][2] < sep[0][1], "separation intervals overlap")
    gap = min(sep[1][1] - sep[2][2], sep[0][1] - sep[1][2])
    return lo, hi, sep, gap


def section_1017(words_out):
    print("[3] the 10/17 Cantor family: blocks (2, q1, 16/q1, 17c-9), q1 in {2,4,8}")
    lo, hi, sep, gap = bound_interval_1017()
    print("  uniform V_r in [7/255, 9/32]; even-block intervals:")
    for q1, a, b in sep:
        print("    q1=%d: V_r in J = [%s, %s] = [%s.., %s..]" % (q1, a, b, fmt(a, 8), fmt_up(b, 8)))
    print("  minimal separation between branch intervals = %s = %s" % (gap, fmt(gap, 8)))
    require(gap == Fraction(1, 16) - Fraction(503, 204000) + Fraction(23, 25600),
            "gap closed form")
    # residual identity: u_r = 9/17 for every branch, any carries
    for c in range(1, 60):
        for q1 in (2, 4, 8):
            j = 17 * c - 9
            u = Fraction(9, 17)
            out = Fraction(1, 2) + Fraction(1, 32) * (1 - (c - u) / j)
            require(out == u, "9/17 not fixed")
    print("  block map fixes 9/17 for c = 1..59 and every q1 (depends on q1 q2 only)")
    # enclosures of explicit branches
    patterns = [("all q1=2", lambda r: 2), ("all q1=4 (chain A)", lambda r: 4),
                ("all q1=8", lambda r: 8), ("q1=2 at even r=2 mod 4, else 8",
                                           lambda r: 2 if r % 4 == 2 else 8),
                ("q1=8 at r=2, else 2", lambda r: 8 if r == 2 else 2)]
    encl = []
    for name, ch in patterns:
        chain = Chain(family_1017(ch), 4 * 31)
        e = p11_enclosure(chain, 30, 13, lo, hi)
        require(e[1] - e[0] < Fraction(1, 10 ** 60), "enclosure too wide")
        encl.append((name, e))
        print("  p11[%s] = %s..." % (name, fmt(e[0], 32)))
    # chain A agrees with W1-A1's published enclosure digits
    require(fmt(encl[1][1][0], 30) == "0.325796365498088603156422563128",
            "chain A enclosure differs from W1-A1")
    order = [0, 3, 1, 4, 2]
    for i in range(4):
        require(encl[order[i]][1][0] > encl[order[i + 1]][1][1],
                "branch enclosures not in the predicted order")
    print("  order (lexicographic in q1 at r = 2, 4, ...): all-2 > (2 at r=2 mod 4, else 8)"
          " > chain A > (8 at r=2, else 2) > all-8")
    # the r=2 swap moves p11 by at least gap/a_8
    a8 = 10240
    d = encl[0][1][0] - encl[4][1][1]
    require(d >= gap / a8, "r=2 swap shift below gap/a_8")
    print("  p11(all-2) - p11(8 at r=2, else 2) = %s >= gap/a_8 = %s" % (fmt(d, 12), fmt(gap / a8, 12)))
    print("  Hausdorff-dimension bound log 3 / log(256*800): 3 < (256*800)^(1/11) check")
    require(3 ** 11 < 256 * 800, "dimension bound check")
    return encl


def universal_v_bound(b, pmin, kappa):
    """Smallest M with |V| <= 1/(2b) + 1/(b pmin) + kappa (1+M)/(b pmin) for b >= ... (b given as min)."""
    num = Fraction(1, 2 * b) + Fraction(1, b * pmin) + kappa / (b * pmin)
    return num / (1 - kappa / (b * pmin))


def section_rational_families():
    print("[4] factorization branching at universal fixed residuals")
    instances = []
    for B in range(7, 42, 2):                      # u = (B+1)/(2B), p = B-1 = 2 * (B-1)/2
        instances.append(("odd B=%d" % B, (B + 1) // 2, B, 2, 2, (B - 1) // 2, STEM))
    for P in range(4, 50):                          # D2.3: u = 1/B, B = P+1, b = P+2
        if is_branchable(P):
            q = smallest_factor(P)
            instances.append(("D2.3 B=%d" % (P + 1), 1, P + 1, P + 2, q, P // q, STEM))
    for n in (4, 8, 9):                             # even family with 6n+1 composite
        s = 6 * n + 1
        require(is_composite(s), "even family needs composite 6n+1")
        P = s * s
        B = 7 * P + 1
        A = (B + 7) // 3
        q = smallest_factor(s)
        instances.append(("even n=%d" % n, A, B, 3, q, P // q, STEM))
    instances.append(("10/17", 9, 17, 2, 2, 8, STEM))
    count = 0
    for name, A, B, b, q1, q2, stem in instances:
        P = q1 * q2
        require(q1 != q2 and q1 >= 2 and q2 >= 2, name + ": factorization")
        require(P * (b * A) + 1 == (P + 1) * B, name + ": universal fixed identity")
        require(A + 2 <= B and Fraction(A, B) < Fraction(5, 8), name + ": residual range")
        kappa = Fraction(1, B - A)
        require(kappa <= Fraction(1, 2), name + ": B - A >= 2")
        M = universal_v_bound(2, 6, kappa)
        require(M <= Fraction(9, 23), name + ": uniform bound")
        # separation: |1/q1 - 1/q2| b = |q2 - q1|/(b P) >= 1/(bP) > 2 M kappa /(bP)
        require(abs(q2 - q1) >= 1 and 2 * M * kappa < 1, name + ": separation")
        for c in range(1, 8):
            j = B * c - A
            require(j >= 2, name + ": j >= 2")
            u = Fraction(A, B)
            require(Fraction(1, b) + Fraction(1, b * P) * (1 - (c - u) / j) == u, name + ": fixed")
        f = Fraction(1, 2) + Fraction(1, 2 * stem[0] * stem[1]) - (2 - Fraction(A, B)) / (
            2 * stem[0] * stem[1] * stem[2])
        count += 1
        if name in ("odd B=7", "odd B=41", "D2.3 B=7", "even n=4", "10/17"):
            print("  %-10s u=%s p=%d=(%d,%d)|(%d,%d) b=%d  f=%s" % (
                name, Fraction(A, B), P, q1, q2, q2, q1, b, f))
    print("  %d universal-fixed instances verified (identity, bound M<=9/23, separation)" % count)
    # direct enclosure: odd B = 7 with the two factorizations everywhere
    ch1 = Chain(fixed_rule(STEM, 4, 7, 2, lambda r: (2, 3)), 4 * 21)
    ch2 = Chain(fixed_rule(STEM, 4, 7, 2, lambda r: (3, 2)), 4 * 21)
    Mb = universal_v_bound(2, 6, Fraction(1, 3))
    e1 = p11_enclosure(ch1, 20, 13, -Mb, Mb)
    e2 = p11_enclosure(ch2, 20, 13, -Mb, Mb)
    require(e1[0] > e2[1], "odd B=7 branches not separated")
    seq = residual_trace(ch1, 20, Fraction(4, 7))
    require(all(x == Fraction(4, 7) for x in seq), "4/7 residual not fixed along chain")
    print("  f = 47/80 + 1/560 = %s: p11 (2,3) = %s..., p11 (3,2) = %s..." % (
        Fraction(47, 80) + Fraction(1, 560), fmt(e1[0], 20), fmt(e2[0], 20)))
    return count


def section_three_fifths():
    print("[5] residual branching at 3/5 (p = 4 = 2*2 admits no factorization swap)")
    # block identities
    u15, u35 = Fraction(1, 5), Fraction(3, 5)
    for c in range(1, 40):
        require(Fraction(1, 6) + Fraction(1, 24) * (1 - (c - u15) / (5 * c - 1)) == u15, "1/5 fixed")
        require(Fraction(1, 2) + Fraction(1, 8) * (1 - (c - u15) / (5 * c - 1)) == u35, "3/5 -> 1/5")
    require(Fraction(1, 6) + Fraction(1, 24) * (1 - (1 - u35) / 2) == u15, "1/5 -> 3/5 at c=1")
    f = Fraction(1, 2) + Fraction(1, 8) - (2 - u15) / 72
    require(f == Fraction(3, 5), "3/5 stem")
    # uniform bound: blocks have b in {6,2}, p = 4, j >= 2; |delta|/j <= 1/4 except
    # branch blocks (delta = 0)
    M = Fraction(1, 2)
    for b, j, dj in ((6, 2, 0), (6, 4, 0), (6, 4, Fraction(1, 4)), (2, 9, Fraction(2, 9))):
        bound = Fraction(1, 2 * b) + Fraction(1, 4 * b) + (dj + M / j) / (4 * b)
        require(bound <= M, "3/5 uniform bound")
    # separation at a branch block r = 1 mod 4 (c=1, delta=0), r+1 even with c' >= 2:
    # V_r = 1/24 + V_{r+1}/(24 j), branch 0: j=4, b'=6 ; branch 1: j=2, b'=2
    def vnext_interval(bp, cmin):
        # V_{r+1} = 1/(2b') + 1/(4b') + (delta + V)/(4 b' j'), j' = 5c'-1, delta in [-c', 1-c']
        lo_t = min((-c - M) / (5 * c - 1) for c in range(cmin, 200))
        hi_t = max((1 - c + M) / (5 * c - 1) for c in range(cmin, 200))
        return (Fraction(3, 4 * bp) + lo_t / (4 * bp), Fraction(3, 4 * bp) + hi_t / (4 * bp))
    i0 = vnext_interval(6, 2)
    i1 = vnext_interval(2, 2)
    v0 = (Fraction(1, 24) + i0[0] / 96, Fraction(1, 24) + i0[1] / 96)
    v1 = (Fraction(1, 24) + i1[0] / 48, Fraction(1, 24) + i1[1] / 48)
    require(v1[0] > v0[1], "3/5 branch intervals overlap")
    # (-c - M)/(5c - 1) increases in c (numerator of derivative 1 + 5M > 0) and
    # (1 - c + M)/(5c - 1) decreases (numerator -4 - 5M < 0): extremes at c = 2
    require(1 + 5 * M > 0 and -4 - 5 * M < 0, "tail monotone range")
    require(v0 == (Fraction(1777, 41472), Fraction(1781, 41472)), "3/5 stay interval")
    require(v1 == (Fraction(337, 6912), Fraction(341, 6912)), "3/5 excursion interval")
    require(v1[0] - v0[1] == Fraction(241, 41472) and Fraction(241, 41472) > Fraction(58, 10 ** 4),
            "3/5 gap")
    print("  branch at r = 1 mod 4: V_r in [%s, %s] (stay) vs [%s, %s] (via 3/5); gap %s > 0.0058" % (
        v0[0], v0[1], v1[0], v1[1], v1[0] - v0[1]))
    ch0 = Chain(three_fifths_rule(lambda r: 0), 4 * 25)
    ch1 = Chain(three_fifths_rule(lambda r: 1 if r == 1 else 0), 4 * 25)
    ch2 = Chain(three_fifths_rule(lambda r: 1), 4 * 25)
    for ch in (ch0, ch1, ch2):
        seq = residual_trace(ch, 24, u15)
        require(all(x in (u15, u35) for x in seq), "3/5 residual path left {1/5,3/5}")
    e0 = p11_enclosure(ch0, 24, words_c4(ch0), -M, M)
    e1 = p11_enclosure(ch1, 24, words_c4(ch1), -M, M)
    e2 = p11_enclosure(ch2, 24, words_c4(ch2), -M, M)
    require(e2[0] > e1[1] and e1[0] > e0[1], "3/5 enclosures not ordered")
    print("  p11 at f=3/5: base %s..., branch r=1 %s..., branch every r=1 mod 4 %s..." % (
        fmt(e0[0], 18), fmt(e1[0], 18), fmt(e2[0], 18)))


def words_c4(chain):
    return direct_words(chain, 4)[4][1]


def section_delayed():
    print("[6] delayed switching along 9/17 -> 1/17 (mechanism (a))")
    M = Fraction(9, 32)
    lo17, hi17 = Fraction(0), Fraction(1, 50)
    # 1/17 family uniform interval: V = [even]/72 + 1/288 + (delta+V)/(288 j), j = 17c-1
    for even in (0, 1):
        for c in range(1, 300):
            j = 17 * c - 1
            dlo = -c if c >= 2 or even == 0 else -c
            for delta in (-c, 1 - c):
                for v in (lo17, hi17):
                    out = Fraction(even, 72) + Fraction(1, 288) + (delta + v) / (288 * j)
                    require(lo17 <= out <= hi17, "1/17 family interval")
            del dlo
    # all c: lower end (1/288)(1 - c/(17c-1)) >= (1/288)(15/16) > 0, upper end
    # <= 5/288 + (1/50)/(288*16) < 1/50 (c/(17c-1) is decreasing)
    require(Fraction(1, 288) * (1 - Fraction(1, 16)) > lo17, "1/17 lower all c")
    require(Fraction(5, 288) + Fraction(1, 50) / (288 * 16) < hi17, "1/17 upper all c")
    vals = []
    for R in (1, 3, 5, 7, 9):
        ch = Chain(delayed_rule(R), 4 * 31)
        cA = Chain(family_1017(lambda r: 4), 4 * 31)
        require(ch.carry(R)[0] == 1, "switch needs carry 1")
        seq = residual_trace(ch, 30, Fraction(9, 17))
        require(seq[R] == Fraction(1, 17) and all(x == Fraction(9, 17) for x in seq[:R])
                and all(x == Fraction(1, 17) for x in seq[R:]), "delayed residual path")
        e = p11_enclosure(ch, 30, 13, lo17, hi17)
        eA = p11_enclosure(cA, 30, 13, Fraction(7, 255), M)
        require(e[1] - e[0] < Fraction(1, 10 ** 50), "delayed enclosure width")
        shift_lo = (e[0] - eA[1]) * cA.a[4 * R]
        shift_hi = (e[1] - eA[0]) * cA.a[4 * R]
        require(shift_lo > 0, "delayed switch shift not positive")
        vals.append((R, e, shift_lo, shift_hi))
        print("  R=%d (R mod 4 = %d): p11 = %s..., a_{4R}(p11 - p11(A)) = %s" % (
            R, R % 4, fmt(e[0], 24), fmt(shift_lo, 8)))
    for i in range(len(vals) - 1):
        require(vals[i][1][0] > vals[i + 1][1][1], "delayed values not strictly decreasing")
    # analytic shift interval for every odd R
    vA_even = (Fraction(1, 8) + Fraction(1, 32) + Fraction(-503, 6375) / 32,
               Fraction(1, 8) + Fraction(1, 32))
    v17_even = (Fraction(1, 72) + Fraction(1, 288) + (Fraction(-2, 33) - Fraction(1, 33 * 50)) / 288,
                Fraction(1, 72) + Fraction(1, 288))
    worst = Fraction(7, 288) - (Fraction(1, 36) - Fraction(1, 256)) + v17_even[0] / 36 - vA_even[1] / 256
    # upper: R+1 is even, so V^17_{R+1} <= 1/72 + 1/288 = 5/288 (delta <= -1, tail <= 1/50)
    best = Fraction(7, 288) + v17_even[1] / 36 - Fraction(7, 255) / 256
    require(v17_even[1] == Fraction(5, 288), "1/17 even upper end")
    require(worst == Fraction(164243, 547430400) and best == Fraction(43501, 1762560),
            "delayed shift interval exact")
    require(worst > 0, "R = 3 mod 4 shift not positive")
    require(best / worst < 83, "shift ratio exceeds 83")
    require(best / worst < 256 * 800, "shift ratio exceeds block growth")
    for R, e, slo, shi in vals:
        require(worst <= slo and shi <= best, "replayed shift outside analytic interval")
    print("  every odd R: a_{4R}(p11(x_R) - p11(x_A)) in [%s, %s] = [%s.., %s..]; ratio < 83 < 256*800" % (
        worst, best, fmt(worst, 8), fmt_up(best, 8)))
    cancel = Fraction(7, 288) - (Fraction(1, 36) - Fraction(1, 256))
    require(cancel == Fraction(1, 2304), "R = 3 mod 4 cancellation")
    print("  at R = 3 mod 4 the first-order shift 7/288 is cancelled to %s by delta_R=-1" % cancel)


# ----------------------------------------------------------------------------
# 7. Irrational certificate
# ----------------------------------------------------------------------------

PMAX = 64
COMP = [p for p in range(4, PMAX + 1) if is_composite(p)]
P2 = [p for p in range(4, PMAX + 1) if is_branchable(p)]
DSTAR = Fraction(1, 6)
ZETA = Fraction(1, 6)


def merge(intervals):
    out = []
    for a, c in sorted(intervals):
        if c <= a:
            continue
        if out and a <= out[-1][1]:
            if c > out[-1][1]:
                out[-1] = (out[-1][0], c)
        else:
            out.append((a, c))
    return out


class Target:
    def __init__(self, intervals):
        self.iv = merge(intervals)
        self.lefts = [a for a, _ in self.iv]

    def find(self, y):
        i = bisect_right(self.lefts, y) - 1
        if i >= 0 and self.iv[i][0] <= y < self.iv[i][1]:
            return self.iv[i]
        return None

    def measure(self, lo, hi):
        tot = Fraction(0)
        for a, c in self.iv:
            a2, c2 = max(a, lo), min(c, hi)
            if c2 > a2:
                tot += c2 - a2
        return tot


def best_option(x0, target, c, plist, tau, kappa, jmax):
    """Best witness at x0 for a block with carry c: w = b x - 1, d = 1 - p w,
    output c - j d.  Families: ('tiny', b) if w < tau; ('small', b, p) if d < kappa
    (then j = floor(c/d), output in (0, d)); ('fin', b, p, j)."""
    best = None
    b = max(2, ceil_frac(1 / x0))
    while b * x0 - 1 < Fraction(1, 4):
        w0 = b * x0 - 1
        if w0 < tau:
            r = (1 + tau) / b
            if best is None or r > best[0]:
                best = (r, ("tiny", b))
        for p in plist:
            if p * w0 >= 1:
                break
            d0 = 1 - p * w0
            if d0 < kappa:
                r = Fraction(p + 1, p * b)
                if best is None or r > best[0]:
                    best = (r, ("small", b, p))
            jtop = min(jmax, floor_frac(c / d0))
            for j in range(2, jtop + 1):
                iv = target.find(c - j * d0)
                if iv is not None:
                    r = (iv[1] - c + j + j * p) / (j * p * b)
                    if best is None or r > best[0]:
                        best = (r, ("fin", b, p, j, iv))
        b += 1
    return best


def verify_witness(x_lo, x_hi, tag, target, c, plist, tau, kappa, tiny_ok, small_ok):
    """Exact verification that every irrational x in (x_lo, x_hi) has a valid option."""
    kind = tag[0]
    b = tag[1]
    require(b >= 2, "b < 2")
    if kind == "tiny":
        require(Fraction(1, b) <= x_lo and x_hi <= (1 + tau) / b, "tiny witness range")
        require(tiny_ok, "tiny family not allowed here")
        return
    p = tag[2]
    require(p in plist, "p not admissible")
    if kind == "small":
        require((p + 1 - kappa) / (p * b) <= x_lo and x_hi <= Fraction(p + 1, p * b),
                "small witness range")
        require(small_ok, "small family not allowed here")
        return
    j = tag[3]
    iv = tag[4]
    require(j >= 2, "j < 2")
    # output y = c - j + j p (b x - 1) is increasing in x; image inside one target piece
    y_lo = c - j + j * p * (b * x_lo - 1)
    y_hi = c - j + j * p * (b * x_hi - 1)
    require(iv[0] <= y_lo and y_hi <= iv[1], "finite witness image")
    require(target.find(y_lo) == iv or y_lo == iv[0], "finite witness piece")
    require(b * x_lo - 1 >= 0 and p * (b * x_hi - 1) <= 1, "finite witness domain")


def sweep(lo, hi, target, c, plist, tau, kappa, jmax, allow_gaps):
    x = lo
    witnesses = []
    gaps = []
    while x < hi:
        best = best_option(x, target, c, plist, tau, kappa, jmax)
        if best is None:
            require(allow_gaps, "unexpected gap at %s" % x)
            s = Fraction(1, 2 ** 24)
            y = x + s
            while y < hi and best_option(y, target, c, plist, tau, kappa, jmax) is None:
                s *= 2
                y = x + s
            if y >= hi:
                gaps.append((x, hi))
                break
            lo2 = y - s / 2 if s > Fraction(1, 2 ** 24) else x
            hi2 = y
            while hi2 - lo2 > Fraction(1, 2 ** 30):
                mid = (lo2 + hi2) / 2
                if best_option(mid, target, c, plist, tau, kappa, jmax) is None:
                    lo2 = mid
                else:
                    hi2 = mid
            gaps.append((x, hi2))
            x = hi2
            continue
        r = min(best[0], hi)
        witnesses.append((x, r, best[1]))
        x = r
    return witnesses, gaps


def check_tiling(witnesses, target, c, plist, tau, kappa):
    """Every witness is exact; tiny/small outputs lie in (0, max(2 tau, kappa)),
    which must be the start of the first target piece; j = floor(c/d) >= 2 there."""
    bound = max(2 * tau, kappa)
    require(target.iv[0][0] == 0 and target.iv[0][1] >= bound, "target misses (0, 2tau|kappa)")
    require(c / bound >= 2, "analytic families need j >= 2")
    require(1 / tau >= 12, "tiny families need p >= 10")
    pieces = set(target.iv)
    prev = None
    for x_lo, x_hi, tag in witnesses:
        require(x_lo < x_hi, "empty witness")
        if prev is not None:
            require(x_lo >= prev, "witnesses overlap or are unsorted")
        prev = x_hi
        if tag[0] == "fin":
            require(tag[4] in pieces, "witness piece not in target")
        verify_witness(x_lo, x_hi, tag, target, c, plist, tau, kappa, True, True)


def section_irrational():
    print("[7] irrational certificate: repair pairs (4t+1,4t+2), branch pairs (4t+3,4t+4)")
    # analytic families: proofs are elementary; here their inequalities are checked
    # tiny-w family for Y_comp: w < D*/2 -> even p in ((1-D*)/w, 1/w), p >= 12
    require(2 * (1 - DSTAR) / DSTAR >= 10, "tiny-w composite range")
    # union over b >= 13 of (1/b, (1 + D*/2)/b) covers (0, 1/12)
    for b in range(13, 200):
        require((1 + DSTAR / 2) / b >= Fraction(1, b - 1), "tiny-w overlap")
    yc = [(Fraction(0), Fraction(1, 12))]
    for b in range(2, 80):
        yc.append((Fraction(1, b), (1 + DSTAR / 2) / b))
        for p in COMP:
            yc.append(((1 + (1 - DSTAR) / p) / b, (1 + Fraction(1, p)) / b))
    YC = Target([iv for iv in yc if iv[0] < Fraction(5, 8)])
    # E' : odd step (c=1) into Y_comp
    for b in range(25, 200):
        require((1 + Fraction(1, 24)) / b >= Fraction(1, b - 1), "odd tiny overlap")
    ew, egaps = sweep(Fraction(1, 24), Fraction(5, 8), YC, 1, COMP, Fraction(1, 24),
                      Fraction(1, 12), 16, True)
    check_tiling(ew, YC, 1, COMP, Fraction(1, 24), Fraction(1, 12))
    EP = Target([(Fraction(0), Fraction(1, 24))] + [(a, r) for a, r, _ in ew])
    require(EP.iv[0][0] == 0 and EP.iv[0][1] > ZETA, "E' must contain (0, 1/6)")
    print("  Y_comp: %d pieces; E': %d witnesses, %d pieces, first piece (0, %s)" % (
        len(YC.iv), len(ew), len(EP.iv), fmt(EP.iv[0][1], 8)))
    # repair even step: D < D* -> j = floor(c/D) >= 18 for c >= 3, output in (0, D*)
    require(floor_frac(3 / DSTAR) >= 18, "repair j range")
    # branch even step (c = 2 exactly, p branchable) into E'
    for b in range(13, 200):
        require((1 + ZETA / 2) / b >= Fraction(1, b - 1), "branch tiny overlap")
    require(2 * (1 - ZETA) / ZETA >= 6, "branch tiny p >= 6 (even, branchable)")
    yw, ygaps = sweep(Fraction(1, 12), Fraction(5, 8), EP, 2, P2, ZETA / 2, ZETA, 40, True)
    check_tiling(yw, EP, 2, P2, ZETA / 2, ZETA)
    YB = Target([(Fraction(0), Fraction(1, 12))] + [(a, r) for a, r, _ in yw])
    sw, sgaps = sweep(Fraction(1, 24), Fraction(5, 8), YB, 1, COMP, Fraction(1, 24),
                      Fraction(1, 12), 40, True)
    check_tiling(sw, YB, 1, COMP, Fraction(1, 24), Fraction(1, 12))
    SP = Target([(Fraction(0), Fraction(1, 24))] + [(a, r) for a, r, _ in sw])
    require(SP.iv[0][0] == 0 and SP.iv[0][1] > DSTAR, "S' must contain (0, D*)")
    print("  branch pair: Y_br %d witnesses; S' %d witnesses, first piece (0, %s) contains (0, 1/6)" % (
        len(yw), len(sw), fmt(SP.iv[0][1], 8)))
    # known-carry entry pair (stem (2,2,m3): c_1 = 1, c_2 = 3) into S'
    c2 = carry_law([2, 4, 8, 16], 2)[0]
    require(c2 == 3, "c_2 for stems (2,2,m3)")
    for m3 in range(2, 40):
        require(carry_law([a for a in (2, 4, 8, 8 * m3) if a <= 20], 2)[0] == 3, "c_2 stem")
    y3w, _ = sweep(Fraction(1, 48), Fraction(5, 8), SP, 3, COMP, Fraction(1, 24), Fraction(1, 6), 60, True)
    check_tiling(y3w, SP, 3, COMP, Fraction(1, 24), Fraction(1, 6))
    Y3 = Target([(Fraction(0), Fraction(1, 24))] + [(a, r) for a, r, _ in y3w])
    e3w, _ = sweep(Fraction(1, 48), Fraction(5, 8), Y3, 1, COMP, Fraction(1, 48), Fraction(1, 24), 60, True)
    check_tiling(e3w, Y3, 1, COMP, Fraction(1, 48), Fraction(1, 24))
    E3 = Target([(Fraction(0), Fraction(1, 48))] + [(a, r) for a, r, _ in e3w])
    # entry over g = y - 1/2 in (0, 1/8)
    A3 = sorted(set(2 * m1 * m2 for m1 in range(2, 60) for m2 in range(2, 60) if 2 * m1 * m2 <= 240))
    for a in range(24, 240, 4):
        require(Fraction(1, a + 4) > (1 - ZETA) / a, "entry analytic overlap")

    def entry_best(g0):
        best = None
        for a in A3:
            if a * g0 >= 1:
                break
            d0 = 1 - a * g0
            if d0 < ZETA:
                if best is None or Fraction(1, a) > best[0]:
                    best = (Fraction(1, a), ("small", a))
            for m3 in range(2, min(80, floor_frac(2 / d0)) + 1):
                u0 = 2 - m3 * d0
                for tg, nm in ((EP, "E'"), (E3, "E3")):
                    if nm == "E3" and a != 8:
                        continue
                    iv = tg.find(u0)
                    if iv is not None:
                        r = (iv[1] - 2 + m3) / (m3 * a)
                        if best is None or r > best[0]:
                            best = (r, ("fin", a, m3, nm, iv))
        return best

    g = Fraction(1, 24)
    entry = []
    windows = []
    while g < Fraction(1, 8):
        best = entry_best(g)
        if best is None:
            s = Fraction(1, 2 ** 40)
            y = g + s
            while y < Fraction(1, 8) and entry_best(y) is None:
                s *= 2
                y = g + s
            windows.append((g, y))
            g = y
            continue
        r = min(best[0], Fraction(1, 8))
        tag = best[1]
        if tag[0] == "fin":
            a, m3, iv = tag[1], tag[3 - 1], tag[4]
            m3 = tag[2]
            u_lo = 2 - m3 + m3 * a * g
            u_hi = 2 - m3 + m3 * a * r
            require(iv[0] <= u_lo and u_hi <= iv[1] and m3 >= 2, "entry witness")
        else:
            a = tag[1]
            require((1 - ZETA) / a <= g and r <= Fraction(1, a), "entry small witness")
        entry.append((g, r, tag))
        g = r
    wlen = sum((b - a for a, b in windows), Fraction(0))
    require(len(windows) == 176, "window count")
    require(wlen == Fraction(2557, 34359738368) and wlen < Fraction(7442, 10 ** 11),
            "exceptional windows total length")
    gstars = (Fraction(7, 80), Fraction(13, 140), Fraction(131, 1400), Fraction(31, 320),
              Fraction(1, 10))
    for a, b in windows:
        require(any(gs - Fraction(8, 10 ** 5) < a and b < gs + Fraction(3, 10 ** 5) for gs in gstars),
                "window outside the five neighbourhoods")
    print("  entry over g in (1/24, 1/8): %d witnesses; the complement is %d open windows (an outer"
          " cover of the unresolved set), total length %s < 7.442e-8 (g = y - 1/2)" % (
              len(entry), len(windows), wlen))
    print("  every window lies in (g* - 8e-5, g* + 3e-5) for some g* in {7/80, 13/140, 131/1400,"
          " 31/320, 1/10}")
    # the cover is not tight: a subinterval of one window is covered by stem (2,2,6) via E3
    den = 8284708446142464
    s_lo, s_hi = Fraction(724341228290242, den), Fraction(724341228611731, den)
    require(any(a <= s_lo and s_hi <= b for a, b in windows), "test subinterval not in a window")
    piece = E3.find(48 * s_lo - 4)
    require(piece is not None and 48 * s_hi - 4 <= piece[1], "stem (2,2,6) does not cover it")
    require(carry_law([2, 4, 8], 1)[0] == 1 and carry_law([2, 4, 8], 2)[0] == 3, "entry carries")
    print("  not tight: g in (%s, %s), length %s, inside a window, has u_1 = 48g - 4 in the E3 piece"
          " (%s, %s) for stem (2,2,6)" % (s_lo, s_hi, s_hi - s_lo, piece[0], piece[1]))
    clusters = []
    for a, b in windows:
        if not clusters or a - clusters[-1][1] > Fraction(1, 10 ** 4):
            clusters.append([a, b])
        else:
            clusters[-1][1] = b
    print("  windows lie in %d clusters (g-range; stems (2,2,m3) and their u_1-ranges, outward):" % len(clusters))
    for a, b in clusters:
        require(a > Fraction(1, 12), "window below 1/12")
        d_lo, d_hi = 1 - 8 * b, 1 - 8 * a
        m3s = sorted(set(m for m in range(2, 12)
                         if Fraction(0) < 2 - m * d_hi and 2 - m * d_lo < Fraction(5, 8)))
        desc = ", ".join("m3=%d: u1 in [%s, %s]" % (m, fmt(2 - m * d_hi, 6), fmt_up(2 - m * d_lo, 6))
                         for m in m3s)
        print("    g in [%s, %s]; %s" % (fmt(a, 9), fmt_up(b, 9), desc))
    for m3, u in ((6, Fraction(1, 5)), (7, Fraction(1, 5)), (8, Fraction(1, 5)), (9, Fraction(1, 5)),
                  (7, Fraction(6, 25))):
        gstar = (1 - (2 - u) / m3) / 8
        require(any(a <= gstar <= b + Fraction(1, 10 ** 9) for a, b in clusters),
                "accumulation point outside clusters")
    print("  accumulation points g* = 7/80, 13/140, 31/320, 1/10 (u_1 = 1/5) and 131/1400 (u_1 = 6/25)")
    # uniform V bound and separation for the irrational scheme
    M = Fraction(8, 15)
    require(Fraction(1, 4) + Fraction(1, 8) + (2 + M) / 16 <= M, "irrational uniform bound")
    # block types: odd (c=1, |delta|<=1, b>=2, p>=4, j>=2); repair even (c>=3,
    # j=floor(c/D), D<1/6: |delta|/j <= cD/(c-D) <= 3/17); branch even (c=2, p>=6, j>=2)
    require(Fraction(1, 8) + (1 + M) / 16 <= M, "odd block bound")
    require(3 * DSTAR / (3 - DSTAR) == Fraction(3, 17), "repair delta/j bound")
    require(Fraction(1, 4) + Fraction(1, 8) + (Fraction(3, 17) + M / 18) / 8 <= M, "repair bound")
    require(Fraction(1, 4) + Fraction(1, 12) + (2 + M) / 24 <= M, "branch bound")
    require(2 * M / 2 < 1, "irrational separation 2M/j < 1 with j >= 2")
    print("  uniform |V_r| <= 8/15; branch shift >= (1 - 8/15)/(b p) > 0 at every branch block")
    def tl(w):
        return (w, [x[0] for x in w])
    return {"entry": entry, "ew": tl(ew), "sw": tl(sw), "yw": tl(yw), "e3w": tl(e3w),
            "y3w": tl(y3w), "windows": windows}


# ----------------------------------------------------------------------------
# 8. exact Q(sqrt 2) run through the certified tilings with true carries
# ----------------------------------------------------------------------------

class Q2:
    """a + b sqrt(2) with Fraction coordinates."""

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def _c(self, o):
        return o if isinstance(o, Q2) else Q2(o)

    def __add__(self, o):
        o = self._c(o)
        return Q2(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __sub__(self, o):
        o = self._c(o)
        return Q2(self.a - o.a, self.b - o.b)

    def __rsub__(self, o):
        return self._c(o) - self

    def __mul__(self, o):
        o = self._c(o)
        return Q2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    __rmul__ = __mul__

    def inv(self):
        n = self.a * self.a - 2 * self.b * self.b
        require(n != 0, "Q2 inverse of zero")
        return Q2(self.a / n, -self.b / n)

    def sign(self):
        a, b = self.a, self.b
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0 or (a > 0) == (b > 0):
            return 1 if (a > 0 or (a == 0 and b > 0)) else -1
        if a * a > 2 * b * b:
            return 1 if a > 0 else -1
        return 1 if b > 0 else -1

    def less(self, r):
        return (self - r).sign() < 0

    def approx(self):
        """A Fraction within 2^-64 of a + b sqrt 2 (coefficients may be huge)."""
        bn, bd = self.b.numerator, self.b.denominator
        k = abs(bn).bit_length() + 64
        return self.a + Fraction(bn * isqrt(2 << (2 * k)), bd << k)

    def floor(self):
        n = floor_frac(self.approx()) - 2
        while (self - (n + 1)).sign() >= 0:
            n += 1
        require((self - n).sign() >= 0 and (self - (n + 1)).sign() < 0, "Q2 floor")
        return n


def locate(witnesses, lefts, x):
    """Witness tag covering x; below the first witness (x < tau of that tiling)
    the analytic tiny family with b = ceil(1/x) applies, since then w < x < tau."""
    if x.less(lefts[0]):
        require(x.sign() > 0, "locate: x <= 0")
        return ("tiny", x.inv().floor() + 1)
    i = bisect_right(lefts, x.approx()) - 3
    i = max(i, 0)
    while i < len(witnesses):
        lo, hi, tag = witnesses[i]
        if (x - lo).sign() > 0 and (x - hi).sign() < 0:
            return tag
        if (x - lo).sign() < 0:
            return None
        i += 1
    return None


def largest_even_below(x):
    n = x.floor()
    return n if n % 2 == 0 else n - 1


def realize(tag, x, c, family):
    """Block (b, p, j) and output for state x under witness tag; family names
    the tiny rule ('odd': even p in {floor(1/w), floor(1/w)-1}; 'even': largest
    even p below 1/w)."""
    kind, b = tag[0], tag[1]
    w = b * x - 1
    require(w.sign() > 0, "w <= 0")
    if kind == "tiny":
        p = largest_even_below(w.inv())
        if family == "odd":
            require(p >= w.inv().floor() - 1, "odd tiny p")
    else:
        p = tag[2]
    d = 1 - p * w
    require(d.sign() > 0 and p >= 4 and is_composite(p), "d <= 0 or p not composite")
    j = tag[3] if kind == "fin" else (d.inv() * c).floor()
    require(j >= 2, "j < 2")
    out = c - j * d
    require(out.sign() > 0 and out.less(Fraction(5, 8)), "residual out of range")
    require(out.b != 0, "residual became rational")
    return b, p, j, out


def run_target(label, y, cert, branch_bits, blocks_total):
    g = y - Fraction(1, 2)
    require(g.sign() > 0 and g.less(Fraction(1, 8)), label + ": target range")
    tag = None
    if g.less(Fraction(1, 24)):
        for a in range(24, 2000, 4):
            d0 = 1 - a * g
            if d0.sign() > 0 and d0.less(ZETA):
                tag = ("small", a)
                break
    else:
        lefts = [w[0] for w in cert["entry"]]
        i = bisect_right(lefts, g.approx()) - 1
        for k in range(max(i - 2, 0), min(i + 3, len(cert["entry"]))):
            lo, hi, tg = cert["entry"][k]
            if (g - lo).sign() > 0 and (g - hi).sign() < 0:
                tag = tg
    require(tag is not None, label + ": target in an exceptional window")
    a3 = tag[1]
    # a_3 = 2 m_1 m_2 with m_1, m_2 >= 2 (route E3 needs a_3 = 8, i.e. stem (2,2,m_3))
    half = a3 // 2
    require(2 * half == a3 and is_composite(half), label + ": stem a_3")
    m1 = 2 if half % 2 == 0 else smallest_factor(half)
    m2 = half // m1
    require(m1 >= 2 and m2 >= 2 and 2 * m1 * m2 == a3, label + ": stem factorization")
    d0 = 1 - a3 * g
    m3 = tag[2] if tag[0] == "fin" else (d0.inv() * 2).floor()
    route = tag[3] if tag[0] == "fin" else "E'"
    u = 2 - m3 * d0
    require((Fraction(1, 2) + Q2(Fraction(1, a3)) - (2 - u) * Fraction(1, a3 * m3) - y).sign() == 0,
            label + ": stem identity")
    mults = {1: m1, 2: m2, 3: m3}
    a = {1: 2, 2: 2 * m1, 3: a3, 4: a3 * m3}
    blocks = []
    x = u
    for r in range(1, blocks_total + 1):
        denoms = sorted(v for v in a.values() if v <= 4 * r + 12)
        c, beta = carry_law(denoms, r)
        phase = r % 4
        if phase == 1:
            tl = cert["e3w" if (r == 1 and route == "E3") else "ew"]
            tg = locate(tl[0], tl[1], x)
            require(tg is not None, label + ": odd step not covered at r=%d" % r)
            require(c == 1, "odd carry")
            b, p, j, out = realize(tg, x, c, "odd")
        elif phase == 2:
            require(c >= 3, "carry at r = 2 mod 4")
            if r == 2 and route == "E3":
                require(c == 3, "entry carry c_2 = 3")
                tl = cert["y3w"]
                tg = locate(tl[0], tl[1], x)
                require(tg is not None, label + ": entry even step")
                b, p, j, out = realize(tg, x, c, "odd")
            else:
                # Y_comp membership: tiny-w (w < D*/2, p = largest even below 1/w)
                # or a listed composite p with 1 - p w in (0, D*)
                found = None
                b0 = max(2, x.inv().floor() + 1)
                for bb in range(b0, b0 + 40):
                    w = bb * x - 1
                    if w.sign() <= 0 or not w.less(Fraction(1, 4)):
                        continue
                    if w.less(DSTAR / 2):
                        pp = largest_even_below(w.inv())
                        require((1 - pp * w).less(DSTAR) and pp >= 10, "tiny-w repair")
                        found = (bb, pp)
                        break
                    for pp in COMP:
                        dd = 1 - pp * w
                        if dd.sign() > 0 and dd.less(DSTAR):
                            found = (bb, pp)
                            break
                    if found:
                        break
                require(found is not None, label + ": repair even step not in Y_comp")
                b, p = found
                d = 1 - p * (b * x - 1)
                j = (d.inv() * c).floor()
                out = c - j * d
                require(out.sign() > 0 and out.less(DSTAR) and j >= 2, label + ": repair output")
        elif phase == 3:
            require(c == 1, "odd carry")
            tl = cert["sw"]
            tg = locate(tl[0], tl[1], x)
            require(tg is not None, label + ": branch odd step not covered")
            b, p, j, out = realize(tg, x, c, "odd")
        else:
            require(c == 2, "carry at r = 0 mod 4 must be 2")
            tl = cert["yw"]
            tg = locate(tl[0], tl[1], x)
            require(tg is not None, label + ": branch even step not covered")
            b, p, j, out = realize(tg, x, c, "even")
            require(is_branchable(p), label + ": branch p not branchable")
        # block identity x = 1/b + (1 - (c - out)/j)/(b p)
        lhs = Fraction(1, b) + (1 - (c - out) * Fraction(1, j)) * Fraction(1, b * p)
        require((lhs - x).sign() == 0, label + ": block identity")
        q = smallest_factor(p)
        if phase == 0 and branch_bits(r):
            q = p // q
        blocks.append((b, q, p // q, j, c, beta))
        base = a[4 * r]
        mults[4 * r], mults[4 * r + 1], mults[4 * r + 2], mults[4 * r + 3] = b, q, p // q, j
        a[4 * r + 1] = base * b
        a[4 * r + 2] = base * b * q
        a[4 * r + 3] = base * b * p
        a[4 * r + 4] = base * b * p * j
        x = out
    # p11 enclosure with |V_{R+1}| <= 8/15
    class Stem:
        pass
    st = Stem()
    st.a = {1: 2, 2: 2 * m1, 3: a3, 4: a3 * m3}
    st.m = {1: m1, 2: m2, 3: m3}
    c4 = direct_words(st, 4)[4][1]
    M = Fraction(8, 15)
    vlo, vhi = -M, M
    for r in range(blocks_total, 0, -1):
        b, q1, q2, j, c, beta = blocks[r - 1]
        vlo = v_step(r, (b, q1, q2, j), (c, beta), vlo)
        vhi = v_step(r, (b, q1, q2, j), (c, beta), vhi)
    return (m1, m2, m3, route), blocks, ((c4 + vlo) / a[4], (c4 + vhi) / a[4])


def section_q2_run(cert):
    print("[8] exact Q(sqrt 2) runs through the certified tilings, with true carries")
    targets = [("y=(3+sqrt2)/8", Q2(Fraction(3, 8), Fraction(1, 8))),
               ("y=(1+sqrt2)/4", Q2(Fraction(1, 4), Fraction(1, 4))),
               ("y=(4+sqrt2)/10", Q2(Fraction(4, 10), Fraction(1, 10)))]
    R = 16
    for label, y in targets:
        encl = []
        for name, bits in (("q1=smallest prime", lambda r: 0), ("q1=p/smallest prime", lambda r: 1),
                           ("alternate", lambda r: (r // 4) % 2)):
            stem, blocks, e = run_target(label, y, cert, bits, R)
            encl.append((name, e))
        require(encl[0][1][0] > encl[2][1][1] and encl[2][1][0] > encl[1][1][1],
                label + ": branch enclosures not separated")
        print("  %s: stem (%d,%d,%d) route %s; branch blocks r=4,8,12,16 use p = %s" % (
            label, stem[0], stem[1], stem[2], stem[3],
            [blocks[r - 1][1] * blocks[r - 1][2] for r in (4, 8, 12, 16)]))
        for name, e in encl:
            wid = e[1] - e[0]
            print("    p11 = %s...  enclosure width < 2^-%d  (%s)" % (
                fmt(e[0], 14), (wid.denominator // wid.numerator).bit_length() - 1, name))
        gaps = (encl[0][1][0] - encl[2][1][1], encl[2][1][0] - encl[1][1][1])
        print("    order: smallest prime > alternate > p/smallest prime; separation gaps > 2^-%d, 2^-%d" % tuple(
            (gp.denominator // gp.numerator).bit_length() for gp in gaps))


def section_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        tree = ast.parse(handle.read())
    asserts = sum(isinstance(n, ast.Assert) for n in ast.walk(tree))
    floats = sum(isinstance(n, ast.Constant) and isinstance(n.value, float) for n in ast.walk(tree))
    calls = sum(isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
                for n in ast.walk(tree))
    require(asserts == 0 and floats == 0 and calls == 0, "audit failed")
    print("[9] AST audit: 0 assert statements, 0 float literals, 0 float() calls")


def main():
    words = section_words()
    section_carry_invariance()
    section_1017(words)
    section_rational_families()
    section_three_fifths()
    section_delayed()
    cert = section_irrational()
    section_q2_run(cert)
    section_audit()
    print("ALL %d CHECKS PASSED" % CHECKS[0])


if __name__ == "__main__":
    main()
    sys.stdout.flush()
