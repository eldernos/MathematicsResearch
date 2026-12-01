#!/usr/bin/env python3
"""Exact replay for the Phase 37 Wave I note `notes/phase37/w1-gamma-cahen-sonnet.md`.

Run from the repository root with `python3 -B scripts/phase37_gamma_cahen_sonnet.py`.

Zero-float policy: the script uses only Python integers and `fractions.Fraction`.  Every
real number (ln of an integer, Euler's constant) is carried as a rigorous integer-scaled
enclosure [lo, hi] with explicit rounding error, and every inequality about a real number
is decided on the enclosure.  Decimal strings are produced by integer division only.
No external library is imported.  Everything below is a *finite certificate* or an exact
replay of an algebraic identity; the asymptotic statements of the note rest on the written
proofs and on the external inputs identified there.

Sections
  A  enclosures for ln and Euler's gamma
  B  Track F1: Sondow's S_n, I_n and the criterion (arXiv:math/0209070), reconstructed
  C  Track F1: Sondow-Zudilin base-2 criterion (arXiv:math/0304021), reconstructed
  D  Track F2/F3: dyadic harmonic numbers, R_m, 2-adic valuation, prime shells, Romberg,
     Brent-McMillan at n = 2^m, Vacca
  E  Track F5: divisor summatory function
  F6 Track F6: digit-criteria sanity checks (rationals that are simply / L-normal)
  G  Track G: Sylvester denominators, Farey-neighbour structure, resonance bound
"""

import sys
from fractions import Fraction
from math import comb, gcd, isqrt, factorial, prod

# ---------------------------------------------------------------------------
# Section A. Utilities and rigorous enclosures
# ---------------------------------------------------------------------------

LOG = []


def check(cond, message):
    if not cond:
        raise AssertionError(message)


def say(line):
    print(line, flush=True)


def dec(fr, digits=6):
    """Decimal string of a Fraction, truncated toward zero, integer arithmetic only."""
    fr = Fraction(fr)
    sign = "-" if fr < 0 else ""
    fr = abs(fr)
    scaled = (fr.numerator * 10 ** digits) // fr.denominator
    whole, frac = divmod(scaled, 10 ** digits)
    return f"{sign}{whole}.{frac:0{digits}d}"


def dec_up(fr, digits=6):
    """Decimal string of a nonnegative Fraction rounded upward (outward upper endpoint)."""
    fr = Fraction(fr)
    assert fr >= 0
    scaled = (fr.numerator * 10 ** digits + fr.denominator - 1) // fr.denominator
    whole, frac = divmod(scaled, 10 ** digits)
    return f"{whole}.{frac:0{digits}d}"


def sieve(n):
    flags = bytearray([1]) * (n + 1)
    flags[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if flags[i]:
            flags[i * i::i] = bytearray(len(flags[i * i::i]))
    return [i for i in range(2, n + 1) if flags[i]]


def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def lcm_upto(n):
    r = 1
    for i in range(2, n + 1):
        r = r * i // gcd(r, i)
    return r


def rsum(a, b):
    if b - a == 1:
        return 1, a
    mid = (a + b) // 2
    n1, d1 = rsum(a, mid)
    n2, d2 = rsum(mid, b)
    return n1 * d2 + n2 * d1, d1 * d2


def harmonic(n):
    if n == 0:
        return Fraction(0)
    num, den = rsum(1, n + 1)
    g = gcd(num, den)
    return Fraction(num // g, den // g)


def vtwo_int(x):
    check(x != 0, "valuation of zero")
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def vtwo(fr):
    fr = Fraction(fr)
    return vtwo_int(fr.numerator) - vtwo_int(fr.denominator)


def vp_int(x, p):
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


_LN_CACHE = {}


def atanh_inv(q, bits):
    """Integer enclosure of 2*atanh(1/q) = ln((q+1)/(q-1)), scaled by 2^bits (q >= 3)."""
    total = 0
    j = 0
    q2 = q * q
    pw = q  # q^(2j+1)
    one2 = 2 << bits
    while True:
        term = one2 // ((2 * j + 1) * pw)
        if term == 0:
            break
        total += term
        pw *= q2
        j += 1
    # each floor loses < 1; the omitted tail is < 2 (geometric, ratio <= 1/9)
    return total, total + (j + 1) + 2


def ln_int(n, bits):
    """Enclosure (lo, hi) of ln n scaled by 2^bits."""
    key = (n, bits)
    if key in _LN_CACHE:
        return _LN_CACHE[key]
    if n == 1:
        res = (0, 0)
    else:
        f = factor(n)
        if len(f) == 1 and next(iter(f.values())) == 1:
            if n == 2:
                res = atanh_inv(3, bits)
            else:
                a = ln_int(n - 1, bits)
                b = atanh_inv(2 * n - 1, bits)
                res = (a[0] + b[0], a[1] + b[1])
        else:
            lo = hi = 0
            for p, e in f.items():
                a = ln_int(p, bits)
                lo += e * a[0]
                hi += e * a[1]
            res = (lo, hi)
    _LN_CACHE[key] = res
    return res


_BERN = [Fraction(1)]


def bernoulli_upto(m):
    while len(_BERN) <= m:
        k = len(_BERN)
        _BERN.append(-sum(comb(k + 1, j) * _BERN[j] for j in range(k)) / (k + 1))
    return _BERN


_GAMMA_CACHE = {}


def gamma_encl(bits):
    """Enclosure of Euler's constant scaled by 2^bits via Euler-Maclaurin at N = 2^14.

    H_N = ln N + g + 1/(2N) - sum_{k<=K} B_2k/(2k N^2k) + rho,  |rho| < |B_{2K+2}|/((2K+2) N^{2K+2})
    (standard remainder estimate for the Euler-Maclaurin expansion of 1/x; external input).
    """
    if bits in _GAMMA_CACHE:
        return _GAMMA_CACHE[bits]
    nexp = 14
    N = 1 << nexp
    one = 1 << bits
    K = 10
    while True:
        B = bernoulli_upto(2 * K + 2)
        rem = abs(B[2 * K + 2]) / ((2 * K + 2) * Fraction(N) ** (2 * K + 2))
        if rem * one < 1:
            break
        K += 10
    B = bernoulli_upto(2 * K + 2)
    val = harmonic(N) - Fraction(1, 2 * N)
    for k in range(1, K + 1):
        val += B[2 * k] / (2 * k * Fraction(N) ** (2 * k))
    ln2 = ln_int(2, bits)
    lo = val * one - nexp * ln2[1] - 3
    hi = val * one - nexp * ln2[0] + 3
    res = (lo.__floor__(), hi.__ceil__())
    _GAMMA_CACHE[bits] = res
    return res


def enclose_sum(terms):
    """terms: list of (Fraction coefficient, (lo, hi) enclosure).  Returns (lo, hi) Fractions."""
    lo = hi = Fraction(0)
    for c, (a, b) in terms:
        c = Fraction(c)
        if c >= 0:
            lo += c * a
            hi += c * b
        else:
            lo += c * b
            hi += c * a
    return lo, hi


def frac_part_encl(lo, hi, one):
    """Fractional part enclosure of a quantity in [lo, hi] (scaled by `one`); requires one integer cell."""
    fl = (lo // one)
    check((hi // one) == fl, "fractional part straddles an integer: precision too low")
    return Fraction(lo - fl * one, one), Fraction(hi - fl * one, one)


def ratio_str(a, b, digits=3):
    return dec(Fraction(a, b), digits)


# ---------------------------------------------------------------------------
# Section B. Sondow's criterion (F1)
# ---------------------------------------------------------------------------

SBITS = 2600
NS = 200  # largest n used for the criterion statistics
HS = None


def hs_table(top):
    global HS
    if HS is None or len(HS) <= top:
        HS = [Fraction(0)]
        acc = Fraction(0)
        for i in range(1, top + 1):
            acc += Fraction(1, i)
            HS.append(acc)
    return HS


def sondow(n):
    """d_{2n}, integer exponents e_m (m = n+k) of the logarithms in d_{2n} L_n, and A_n.

    L_n = sum_{k=1}^n c_k log(n+k), c_k = 2 sum_{i<k} C(n,i)^2 (H_{n-i} - H_i)   (Sondow (19)),
    A_n = sum_i C(n,i)^2 H_{n+i}.
    """
    H = hs_table(2 * NS + 4)
    d2n = lcm_upto(2 * n)
    acc = Fraction(0)
    exps = {}
    for k in range(1, n + 1):
        i = k - 1
        acc += comb(n, i) ** 2 * (H[n - i] - H[i])
        e = 2 * acc * d2n
        check(e.denominator == 1, f"d_2n c_k not integral at n={n}, k={k}")
        exps[n + k] = int(e)
    A = sum(comb(n, i) ** 2 * H[n + i] for i in range(n + 1))
    check((d2n * A).denominator == 1, f"d_2n A_n not integral at n={n}")
    return d2n, exps, A


def log_S_encl(exps, bits):
    lo = hi = 0
    for m, e in exps.items():
        a = ln_int(m, bits)
        if e >= 0:
            lo += e * a[0]
            hi += e * a[1]
        else:
            lo += e * a[1]
            hi += e * a[0]
    return lo, hi


def prime_exponents(exps):
    out = {}
    for m, e in exps.items():
        for p, k in factor(m).items():
            out[p] = out.get(p, 0) + k * e
    return out


def series_integral_encl(n, bits, X):
    """I_n = sum_{nu >= n+1} int_nu^inf (n!/(x(x+1)...(x+n)))^2 dx, truncated at nu = X with tail bound.

    int_nu^inf R = sum_i a_i/(nu+i) - sum_i b_i ln(nu+i) by partial fractions (b_i sum to zero).
    Independent of the combinatorial identity for L_n.  Returns Fractions (lo, hi).
    """
    nf2 = factorial(n) ** 2
    coef = []
    for i in range(n + 1):
        prod2 = 1
        s = Fraction(0)
        for j in range(n + 1):
            if j != i:
                prod2 *= (j - i) ** 2
                s += Fraction(1, j - i)
        a = Fraction(nf2, prod2)
        coef.append((a, -2 * a * s))
    check(sum(b for _, b in coef) == 0, "partial fraction residues do not cancel")
    lo = hi = Fraction(0)
    one = 1 << bits
    for nu in range(n + 1, X + 1):
        rat = sum(a / (nu + i) for i, (a, _) in enumerate(coef))
        terms = [(-b, ln_int(nu + i, bits)) for i, (_, b) in enumerate(coef)]
        l, h = enclose_sum(terms)
        lo += rat * one + l
        hi += rat * one + h
    tail = Fraction(nf2, 2 * n * (2 * n + 1) * X ** (2 * n)) * one
    return lo, hi + tail


def section_B():
    say("== B. Sondow criterion (F1) ==")
    G = gamma_encl(SBITS)
    one = 1 << SBITS
    pis = {}
    primes = sieve(2 * NS + 2)

    # B1: identity I_n = C(2n,n) gamma + L_n - A_n against the series-integral, n <= 8
    for n in range(1, 9):
        d2n, exps, A = sondow(n)
        # L_n = (1/d2n) * sum e_m ln m
        lo, hi = log_S_encl(exps, SBITS)
        C = comb(2 * n, n)
        Ilo = C * G[0] + Fraction(lo, d2n) - A * one
        Ihi = C * G[1] + Fraction(hi, d2n) - A * one
        slo, shi = series_integral_encl(n, SBITS, 120 * n)
        check(Ilo <= shi and Ihi >= slo, f"identity (7) fails at n={n}")
        check(shi - slo < Ihi / 1000 + 0, f"series enclosure too loose at n={n}")
        check(Ilo > 0, "I_n positive")
    say("  B1 identity I_n = C(2n,n) g + L_n - A_n confirmed against the independent series-integral, n=1..8")

    # B2: integrality, Table 1 of Sondow, perfect-power structure, Lemma 3, criterion statistics
    table = {1: "0.7725", 2: "0.4566", 3: "0.3446", 4: "0.7212", 5: "0.9645", 6: "0.5546"}
    fr = {}
    minscaled = None
    heights = {}
    unit_missing = []
    for n in range(1, NS + 1):
        d2n, exps, A = sondow(n)
        lo, hi = log_S_encl(exps, SBITS)
        f_lo, f_hi = frac_part_encl(lo, hi, one)
        fr[n] = (f_lo, f_hi, d2n)
        if n in table:
            check(dec(f_lo, 4) == table[n], f"Table 1 value at n={n}: {dec(f_lo, 4)}")
        check(f_lo > Fraction(1, 2 ** n), f"{{ln S_n}} > 2^-n fails at n={n}")
        # perfect power: S_n = s_n^{2 r_n}, r_n = d_2n/d_n
        r = d2n // lcm_upto(n)
        Ep = prime_exponents(exps)
        check(all(v % (2 * r) == 0 for v in Ep.values()), f"S_n not a 2r_n power at n={n}")
        # Lemma 3 of Sondow: d_2n < 8^n and 0 < d_2n I_n < 2^-n, with d_2n I_n = ln S_n - a_n + u_n gamma
        check(1 < d2n < 8 ** n, f"d_2n < 8^n at n={n}")
        u = d2n * comb(2 * n, n)
        a_n = int(d2n * A)
        dl = Fraction(lo, 1) - a_n * one + u * Fraction(G[0])
        dh = Fraction(hi, 1) - a_n * one + u * Fraction(G[1])
        check(dl > 0 and dh < Fraction(one, 2 ** n), f"0 < d2n I_n < 2^-n fails at n={n}")
        # height of the integer linear form
        H_n = max([u, abs(a_n)] + [abs(v) for v in Ep.values()])
        heights[n] = (H_n, dl, dh)
        scaled = f_lo * 2 ** n
        if n > 5 and (minscaled is None or scaled < minscaled[0]):
            minscaled = (scaled, n)
        # which primes <= 2n carry a nonzero exponent
        miss = [p for p in primes if p <= 2 * n and Ep.get(p, 0) == 0]
        if miss:
            unit_missing.append((n, miss))
    say("  B2 n=1..6 reproduce Sondow's Table 1 (4 decimals); S_n is a perfect 2*(d_2n/d_n)-th power for n<=%d;"
        % NS)
    say("     Lemma 3 (0<d_2n I_n<2^-n) and {ln S_n} > 2^-n hold for every n<=%d (finite measurement, no claim about n>%d);"
        % (NS, NS))
    say("     minimum of 2^n {ln S_n} over 6<=n<=%d is %s (at n=%d)" % (NS, dec(minscaled[0], 3), minscaled[1]))
    say("     primes <= 2n with zero exponent in S_n: %s" % (unit_missing[:6] if unit_missing else "none"))

    # B3: explicit S_3 and S_4 against Sondow's Table 1
    d2n, exps, A = sondow(3)
    Ep = prime_exponents(exps)
    check({p: v // 20 for p, v in Ep.items()} == {2: 33, 3: 11, 5: 38}, "S_3 factorisation")
    d2n, exps, A = sondow(4)
    Ep = prime_exponents(exps)
    check({p: v // 140 for p, v in Ep.items()} == {2: 260, 3: 185, 5: 25, 7: 185}, "S_4 factorisation")
    d2n, exps, A = sondow(5)
    Ep = prime_exponents(exps)
    check({p: v // 84 for p, v in Ep.items()} == {2: 11560, 3: 3661, 5: 137, 7: 1762}, "S_5 factorisation")
    say("  B3 S_3=(24^11 5^38)^20, S_4=(40^25 42^185)^140, S_5=(60^137 63^1762 8^3762)^84 recovered exactly")

    # B4: quality calibration: ln(1/delta_n) / ln(height) for the integer linear form
    one_bits = SBITS
    say("  B4 quality of the integer linear form u_n g - a_n + sum_p E_p ln p = d_2n I_n (bits of 1/value over bits of height)")
    for n in (10, 20, 50, 100, 200):
        H_n, dl, dh = heights[n]
        inv_bits = (Fraction(one) / dh).__floor__().bit_length() - 1
        say("     n=%3d  bits(height)=%4d  bits(1/value)=%4d  ratio=%s  #logs=%d"
            % (n, H_n.bit_length(), inv_bits, ratio_str(inv_bits, H_n.bit_length()),
               len([p for p in primes if p <= 2 * n])))
    # limit exponent (4 ln 2 - 2)/(2 ln 2 + 2)
    l2 = ln_int(2, 200)
    lo_nu = Fraction(4 * l2[0] - 2 * (1 << 200), 2 * l2[1] + 2 * (1 << 200))
    hi_nu = Fraction(4 * l2[1] - 2 * (1 << 200), 2 * l2[0] + 2 * (1 << 200))
    say("     predicted limit nu_inf = (4 ln2 - 2)/(2 ln2 + 2) in [%s, %s]" % (dec(lo_nu, 4), dec_up(hi_nu, 4)))

    # B5: ratio I_n / I_{n+1} > 16 (Sondow Lemma 3) and Cor. 8 statistics
    Ivals = {}
    for n in range(1, 61):
        d2n, exps, A = sondow(n)
        lo, hi = log_S_encl(exps, SBITS)
        C = comb(2 * n, n)
        Ivals[n] = (C * G[0] + Fraction(lo, d2n) - A * one, C * G[1] + Fraction(hi, d2n) - A * one)
    for n in range(1, 60):
        check(Ivals[n][0] > 16 * Ivals[n + 1][1], f"I_n > 16 I_(n+1) at n={n}")
    say("  B5 I_n > 16 I_(n+1) verified n=1..59; I_59/I_60 in [%s, %s]"
        % (dec(Ivals[59][0] / Ivals[60][1], 4), dec_up(Ivals[59][1] / Ivals[60][0], 4)))
    same = 0
    holds = 0
    viol = []
    for n in range(1, NS):
        if fr[n][2] == fr[n + 1][2]:
            same += 1
            if fr[n][1] <= 16 * fr[n + 1][0]:
                holds += 1
            else:
                check(fr[n][0] > 16 * fr[n + 1][1], "undecided pair at n=%d" % n)
                viol.append(n)
    say("     Corollary 8 data, n<%d with d_2n = d_(2n+2): %d pairs; hypothesis {ln S_n} <= 16{ln S_(n+1)} holds for %d, fails for n=%s"
        % (NS, same, holds, viol))
    check(holds > same * 9 // 10, "unexpected pair statistics")

    # B6: Lemma F1.1 (phase transfer) on random-like finite data: ||z|| >= theta  =>  {delta - z} > theta
    def phase_transfer(delta, z, theta):
        """exact Fractions: {delta - z} computed directly and compared with the lemma."""
        y = (delta - z) % 1
        dist = min(z % 1, 1 - (z % 1))
        if dist >= theta:
            check(y > theta, "phase transfer (forward)")
        if y <= theta:
            check(dist < theta, "phase transfer (converse)")
        return y, dist
    theta = Fraction(1, 64)
    checked = 0
    for dn in range(1, 64):
        for zn in range(0, 256):
            delta = Fraction(dn, 64 * 64 * 2)  # in (0, theta)
            check(0 < delta < theta, "delta range")
            phase_transfer(delta, Fraction(zn, 256), theta)
            checked += 1
    say("  B6 phase-transfer lemma {delta - z} > theta when ||z|| >= theta (0<delta<theta<=1/2): %d exact cases" % checked)
    return fr


# ---------------------------------------------------------------------------
# Section C. Sondow-Zudilin base-2 criterion
# ---------------------------------------------------------------------------

def alt_partial(l):
    return sum(Fraction((-1) ** (i - 1), i) for i in range(1, 2 ** l))


def qlog_encl(n, k, bits):
    """Enclosure (scaled 2^bits) of ln_2(1 + k/2^n) = sum_{l>n} k/(2^l + k)."""
    one = 1 << bits
    top = bits + k.bit_length() + 3
    s = 0
    for l in range(n + 1, top + 1):
        s += (k * one) // ((1 << l) + k)
    return s, s + (top - n) + 2


def sz_L(n, m, bits, d=1):
    """Enclosure of d*L_{n,m} (as Fractions scaled 2^bits) and the exact rational d*A_{n,m}."""
    ln2 = ln_int(2, bits)
    terms = [(d * (2 ** m) * n, ln2)]
    tail = [0] * (m + 2)
    acc = 0
    for j in range(m, -1, -1):
        tail[j] = acc
        acc += comb(m, j)
    for k in range(1, m):
        c = Fraction(d * (-1) ** (k - 1) * tail[k], k)
        terms.append((c, qlog_encl(n, k, bits)))
    lo, hi = enclose_sum(terms)
    A = (2 ** m) * sum(alt_partial(l) for l in range(1, n + 1)) + Fraction(2 ** m - 1, 2 ** n)
    return lo, hi, A


def polydiv_x_plus_1(coeffs):
    n = len(coeffs) - 1
    a = list(coeffs)
    q = [0] * n
    for deg in range(n, 0, -1):
        q[deg - 1] = a[deg]
        a[deg - 1] -= a[deg]
        a[deg] = 0
    return q, a[0]


def sz_I_series(n, m, bits, lmax=11):
    """I_{n,m} = sum_{l>n} int_0^1 (1-x)^m x^(2^l - 1)/(1+x) dx; Fractions (lo, hi) scaled 2^bits."""
    q, r = polydiv_x_plus_1([(-1) ** i * comb(m, i) for i in range(m + 1)])
    check(r == 2 ** m, "(1-x)^m mod (1+x)")
    one = 1 << bits
    ln2 = ln_int(2, bits)
    lo = hi = Fraction(0)
    for l in range(n + 1, lmax + 1):
        a = 2 ** l
        rat = sum(Fraction(qi, a + i) for i, qi in enumerate(q)) + 2 ** m * alt_partial(l)
        lo += rat * one - 2 ** m * ln2[1]
        hi += rat * one - 2 ** m * ln2[0]
    # omitted l > lmax: each int <= Beta(2^l, m+1) <= m!/2^(l(m+1)); sum <= 2 m!/2^((lmax+1)(m+1))
    tail = Fraction(2 * factorial(m), 2 ** ((lmax + 1) * (m + 1))) * one
    return lo, hi + tail


def section_C():
    say("== C. Sondow-Zudilin base-2 criterion (F1) ==")
    bits = 900
    G = gamma_encl(bits)
    one = 1 << bits
    # C1: identity I_{n,m} = 2^m g + L_{n,m} - A_{n,m}, all 2^(n-1) <= m <= 2^(n+1), n <= 3
    cnt = 0
    for n in range(1, 4):
        for m in range(2 ** (n - 1), 2 ** (n + 1) + 1):
            lo, hi, A = sz_L(n, m, bits)
            Ilo = 2 ** m * G[0] + lo - A * one
            Ihi = 2 ** m * G[1] + hi - A * one
            slo, shi = sz_I_series(n, m, bits)
            check(Ilo <= shi and Ihi >= slo, f"SZ identity fails (n={n}, m={m})")
            check(Ilo > 0 or n == 1 and m == 1, "I_{n,m} positive")
            check((lcm_upto(2 ** n) * A).denominator == 1, f"d_(2^n) A_(n,m) integral (n={n}, m={m})")
            cnt += 1
    say("  C1 I_{n,m} = 2^m g + L_{n,m} - A_{n,m} confirmed against the series definition for %d pairs (n<=3)" % cnt)
    # C2: criterion values at m = 2^n
    vals = []
    for n in range(1, 10):
        m = 2 ** n
        bn = 4 * m + 300
        d = lcm_upto(2 ** n)
        lo, hi, A = sz_L(n, m, bn, d)
        check((d * A).denominator == 1, "d A integral at m=2^n")
        f_lo, f_hi = frac_part_encl(lo.__floor__(), hi.__ceil__(), 1 << bn)
        thr = 6 * Fraction(128, 729) ** (2 ** (n - 1))
        vals.append((n, f_lo, f_hi, thr))
        if n >= 3:
            check(f_lo > thr, f"SZ test {{d L_n,2^n}} > 6 (128/729)^(2^(n-1)) fails at n={n}")
    say("  C2 values {d_(2^n) L_{n,2^n}} (SZ's Theorem 3 test): " +
        "; ".join("n=%d: %s" % (n, dec(f, 4)) for n, f, _, _ in vals))
    say("     the inequality of Theorem 3 holds at every n=3..9 (it fails at n=1,2, outside 'n large')")
    # C2b: strongest SZ range m = 2^(n+1) (r = 1): threshold 6 * 8^(2^(n-1)) * (1/4)^m = 6 * 2^(-5 * 2^(n-1))
    vals2 = []
    for n in range(3, 9):
        m = 2 ** (n + 1)
        bn = 4 * m + 300
        d = lcm_upto(2 ** n)
        lo, hi, A = sz_L(n, m, bn, d)
        check((d * A).denominator == 1, "d A integral at m=2^(n+1)")
        f_lo, f_hi = frac_part_encl(lo.__floor__(), hi.__ceil__(), 1 << bn)
        thr = 6 * Fraction(1, 2 ** (5 * 2 ** (n - 1)))
        check(f_lo > thr, f"SZ test at m=2^(n+1) fails at n={n}")
        vals2.append((n, f_lo))
    say("  C2b m = 2^(n+1): {d_(2^n) L_{n,2^(n+1)}} > 6*2^(-5*2^(n-1)) holds for n=3..8: " +
        "; ".join("n=%d: %s" % (n, dec(f, 4)) for n, f in vals2))
    # decay exponents tau = lim ln(1/theta)/ln(multiplier) of the three SZ ranges and Sondow's
    l2 = ln_int(2, 200)
    l3 = ln_int(3, 200)
    one200 = 1 << 200
    tau1_lo = Fraction(5, 2) * Fraction(l2[0], one200) / (1 + 2 * Fraction(l2[1], one200))
    tau1_hi = Fraction(5, 2) * Fraction(l2[1], one200) / (1 + 2 * Fraction(l2[0], one200))
    # m = 2^n (r=2): (ln(27/4) - (3/2) ln 2)/(1 + ln 2) = (3 ln 3 - (7/2) ln 2)/(1 + ln 2)
    tau2_lo = (3 * Fraction(l3[0], one200) - Fraction(7, 2) * Fraction(l2[1], one200)) / (1 + Fraction(l2[1], one200))
    tau2_hi = (3 * Fraction(l3[1], one200) - Fraction(7, 2) * Fraction(l2[0], one200)) / (1 + Fraction(l2[0], one200))
    # Sondow: threshold 2^-n against height (4 e^2)^n: ln 2 / (2 ln 2 + 2)
    tauS_lo = Fraction(l2[0], one200) / (2 * Fraction(l2[1], one200) + 2)
    tauS_hi = Fraction(l2[1], one200) / (2 * Fraction(l2[0], one200) + 2)
    say("     escape-threshold exponents tau (threshold = height^(-tau)): Sondow in [%s, %s]; SZ m=2^n in [%s, %s]; SZ m=2^(n+1) in [%s, %s]"
        % (dec(tauS_lo, 4), dec_up(tauS_hi, 4), dec(tau2_lo, 4), dec_up(tau2_hi, 4), dec(tau1_lo, 4), dec_up(tau1_hi, 4)))

    # C3: window parameters: multiplier M_n = d_(2^n) 2^(2^n) = 2^(2^n + n) o_n, o_n odd
    for n in (3, 6, 9):
        d = lcm_upto(2 ** n)
        oddpart = d >> vtwo_int(d)
        check(vtwo_int(d) == n, "v_2(d_(2^n)) = n")
        # window length w_n: threshold 6 (128/729)^(2^(n-1)) = 2^(-w_n) up to the integer part
        thr = 6 * Fraction(128, 729) ** (2 ** (n - 1))
        w = (Fraction(1) / thr).__floor__().bit_length() - 1
        say("     n=%d: shift N_n = 2^n + n = %d, bits(o_n) = %d, window length w_n = %d bits" %
            (n, 2 ** n + n, oddpart.bit_length(), w))
    return vals


# ---------------------------------------------------------------------------
# Section D. Dyadic harmonic numbers
# ---------------------------------------------------------------------------

def solve_exact(rows, rhs):
    n = len(rows)
    M = [list(map(Fraction, r)) + [Fraction(b)] for r, b in zip(rows, rhs)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[r][n] for r in range(n)]


def section_D():
    say("== D. Dyadic harmonic frontier (F2, F3, F4) ==")
    MMAX = 14
    DB = 600
    G = gamma_encl(DB)
    one = 1 << DB
    ln2 = ln_int(2, DB)
    Hd = {m: harmonic(2 ** m) for m in range(0, MMAX + 2)}

    # D1: algebra and 2-adic structure
    sign_plus = True
    for m in range(1, MMAX + 1):
        R = (m + 1) * Hd[m] - m * Hd[m + 1]
        U = Hd[m + 1] - Hd[m]
        check(R == Hd[m] - m * U, "R_m = H_(2^m) - m U_m")
        X = 2 ** m * Hd[m]
        X1 = 2 ** (m + 1) * Hd[m + 1]
        check(vtwo(X) == 0, f"X_m is a 2-adic unit (m={m})")
        Dl = X1 - X
        check(Dl == 2 ** (m + 1) * sum(Fraction(1, j) for j in range(1, 2 ** (m + 1), 2)) if m <= 6 else True,
              "Delta_m = 2^(m+1) * sum over odd reciprocals")
        check(vtwo(Dl) >= 2 * m + 2, f"v_2(X_(m+1) - X_m) >= 2m+2 (m={m})")
        check(2 ** (m + 1) * R == (m + 2) * X - m * Dl, "2^(m+1) R_m = (m+2) X_m - m Delta_m")
        check(vtwo(R) == vtwo(m + 2) - m - 1, f"v_2(R_m) at m={m}")
        # real expansion
        e_lo = R * one - G[1] - Fraction((m + 2) * one, 2 ** (m + 2)) + Fraction((3 * m + 4) * one, 48 * 4 ** m) \
            - Fraction((15 * m + 16) * one, 1920 * 16 ** m)
        e_hi = R * one - G[0] - Fraction((m + 2) * one, 2 ** (m + 2)) + Fraction((3 * m + 4) * one, 48 * 4 ** m) \
            - Fraction((15 * m + 16) * one, 1920 * 16 ** m)
        bound = Fraction((m + 1) * one, 200 * 64 ** m)
        check(abs(e_lo) < bound and abs(e_hi) < bound, f"expansion of R_m at m={m}")
        # signs: R_m above gamma, R_m - (m+2)/2^(m+2) below gamma
        check(R * one > G[1], "R_m > gamma")
        lowR = R - Fraction(m + 2, 2 ** (m + 2))
        check(lowR * one < G[0], "R_m - (m+2)/2^(m+2) < gamma")
        # coupling: 0 < 2^m g - Theta_m < 2^-m/12 with Theta_m = X_m - 1/2 - m 2^m ln 2
        Th_lo = X * one - Fraction(one, 2) - m * 2 ** m * ln2[1]
        Th_hi = X * one - Fraction(one, 2) - m * 2 ** m * ln2[0]
        check(2 ** m * G[0] - Th_hi > 0 and 2 ** m * G[1] - Th_lo < Fraction(one, 12 * 2 ** m),
              f"coupling inequality at m={m}")
    say("  D1 m=1..%d exact: R_m = H_(2^m) - m U_m; X_m = 2^m H_(2^m) is a 2-adic unit; v_2(X_(m+1) - X_m) >= 2m+2;" % MMAX)
    say("     2^(m+1) R_m = (m+2) X_m - m (X_(m+1) - X_m); v_2(R_m) = v_2(m+2) - m - 1 (all m<=%d, incl. m = 2 mod 4)" % MMAX)
    say("     R_m = g + (m+2)/2^(m+2) - (3m+4)/(48 4^m) + (15m+16)/(1920 16^m) + O((m+1)/(200 64^m)); R_m > g > R_m - (m+2)/2^(m+2);")
    say("     coupling: 0 < 2^m g - (2^m H_(2^m) - 1/2 - m 2^m ln 2) < 2^-m/12 for every m<=%d" % MMAX)

    # 2-adic limit of X_m: X_m = X_14 (mod 2^(2m+2)) for m <= 13
    X14 = 2 ** 14 * Hd[14]
    modulus = 2 ** 30
    x14 = X14.numerator * pow(X14.denominator, -1, modulus) % modulus
    for m in range(1, 14):
        Xm = 2 ** m * Hd[m]
        xm = Xm.numerator * pow(Xm.denominator, -1, 2 ** (2 * m + 2)) % 2 ** (2 * m + 2)
        check(xm == x14 % 2 ** (2 * m + 2), f"2-adic stabilisation at m={m}")
    say("  D1b X_m = 2^m H_(2^m) stabilises 2-adically: X_m = X_14 (mod 2^(2m+2)); X_infinity = 0x%x (mod 2^30)" % x14)

    # D2: prime shells in the denominator of R_m
    P = sieve(2 ** (MMAX + 1))
    exceptions = []
    for m in range(1, MMAX + 1):
        R = (m + 1) * Hd[m] - m * Hd[m + 1]
        den = R.denominator
        shell = [p for p in P if 2 ** (m - 1) < p <= 2 ** (m + 1) and p > 2]
        bad = [p for p in shell if den % p != 0]
        if m >= 7:
            check(not bad, f"prime shell fully present at m={m}")
            check(all(vp_int(den, p) == 1 for p in shell), "exponent one")
        else:
            exceptions.append((m, bad))
        # p in (2^m, 2^(m+1)]: v_p(R) = -1 always (m < p); p in (2^(m-1),2^m]: polar coefficient (m+1)h_a - m h_b
        for p in [q for q in P if 2 ** m < q <= 2 ** (m + 1)]:
            check(den % p == 0, "upper shell prime divides den(R_m)")
        for p in [q for q in P if 2 ** (m - 1) < q <= 2 ** m and q > 2]:
            a, b = 2 ** m // p, 2 ** (m + 1) // p
            coef = (m + 1) * harmonic(a) - m * harmonic(b)
            polar_num = coef.numerator
            predicted_present = (coef != 0) and (polar_num % p != 0)
            check(predicted_present == (den % p == 0), f"p-polar coefficient at p={p}, m={m}")
    say("  D2 for every m=7..%d each prime in (2^(m-1), 2^(m+1)] divides den(R_m) exactly once; polar-coefficient formula checked;" % MMAX)
    say("     small-m exceptions (m, primes in the shell absent from den): %s" % [e for e in exceptions if e[1]])
    for m in (8, 11, 14):
        R = (m + 1) * Hd[m] - m * Hd[m + 1]
        lcmb = lcm_upto(2 ** (m + 1)).bit_length()
        say("     m=%2d: bits(den R_m) = %5d, bits(lcm(1..2^(m+1))) = %5d, bits(prod primes in (2^m,2^(m+1)]) = %5d"
            % (m, R.denominator.bit_length(), lcmb,
               prod(p for p in P if 2 ** m < p <= 2 ** (m + 1)).bit_length()))

    # D3: top-shell obstruction for arbitrary rational weights
    wsets = [
        [Fraction(1)] * 11,
        [Fraction(3, 7), Fraction(-5, 11), Fraction(2), Fraction(13, 4), Fraction(-1, 3), Fraction(7), Fraction(1, 9),
         Fraction(-17), Fraction(5, 2), Fraction(23, 5), Fraction(-31, 6)],
        [Fraction((-1) ** j * (j + 1), 3 * j + 2) for j in range(11)],
    ]
    Mtop = 10
    for w in wsets:
        Phi = sum(wj * Hd[j] for j, wj in enumerate(w))
        wM = w[Mtop]
        for p in [q for q in P if 2 ** (Mtop - 1) < q <= 2 ** Mtop]:
            if wM.numerator % p != 0 and wM.denominator % p != 0:
                check(Phi.denominator % p == 0 and vp_int(Phi.denominator, p) - vp_int(Phi.numerator, p) == 1,
                      "top-shell prime survives")
    say("  D3 top-shell obstruction: for three arbitrary rational weight vectors with top index 10, every prime in (2^9, 2^10]")
    say("     not dividing num/den of the top weight stays in the denominator to the first power (it occurs only in H_(2^10))")

    # D4: Richardson/Romberg tower
    exps_list = [1, 2, 4, 6, 8, 10, 12, 14]
    rows_out = []
    for J in range(1, 5):
        for m in range(1, 9 - J + 1):
            rows = [[Fraction(1)] * (J + 1), [Fraction(m + j) for j in range(J + 1)]]
            rhs = [Fraction(1), Fraction(0)]
            for k in exps_list[: J - 1]:
                rows.append([Fraction(1, 2 ** (j * k)) for j in range(J + 1)])
                rhs.append(Fraction(0))
            w = solve_exact(rows, rhs)
            val = sum(wj * Hd[m + j] for j, wj in enumerate(w))
            elo = val * one - G[1]
            ehi = val * one - G[0]
            sign = "+" if elo > 0 else ("-" if ehi < 0 else "?")
            absmax = max(abs(elo), abs(ehi))
            errbits = one.bit_length() - 1 - (absmax.__ceil__().bit_length() - 1)
            hbits = max(val.numerator.bit_length(), val.denominator.bit_length())
            rows_out.append((J, m, sign, errbits, hbits))
            if J == 1:
                check(val == (m + 1) * Hd[m] - m * Hd[m + 1], "J=1 Richardson equals R_m")
    say("  D4 Romberg tower from H_(2^m..2^(m+J)) (kills ln 2 and the first J-1 powers 2^-k, k in {1,2,4,6,...}); exact weights:")
    say("     (J,m): sign of error, bits of accuracy, bits of height, ratio")
    best = Fraction(0)
    for J, m, sign, eb, hb in rows_out:
        best = max(best, Fraction(eb, hb))
    for J in range(1, 5):
        sel = [r for r in rows_out if r[0] == J]
        say("     J=%d: " % J + " ".join("m=%d[%s %d/%d=%s]" % (m, s, e, h, ratio_str(e, h, 2)) for _, m, s, e, h in sel))
    say("     largest accuracy/height ratio over the table: %s (< 1; ratio decays with m for each fixed J)" % dec(best, 3))
    check(best < 1, "no tower member beats ratio 1")

    # D5: Brent-McMillan at n = 2^m
    say("  D5 Brent-McMillan A/B at n=2^m, K = floor(3.6 n) + 12 terms; A/B - ln n - g > 0 and ~ pi e^(-4n)")
    for n in (1, 2, 4, 8, 16, 32):
        K = 36 * n // 10 + 12
        A = Fraction(0)
        B = Fraction(0)
        Hk = Fraction(0)
        for k in range(0, K + 1):
            if k:
                Hk += Fraction(1, k)
            t = Fraction(n ** k, factorial(k)) ** 2
            B += t
            A += t * Hk
        r = A / B
        ln_n = ln_int(n, DB)
        e_lo = r * one - ln_n[1] - G[1]
        e_hi = r * one - ln_n[0] - G[0]
        check(e_lo > 0, "BM error positive")
        errbits = one.bit_length() - 1 - (e_hi.__ceil__().bit_length())
        # e^(-4n) = 2^(-4n/ln 2): compare bits: error < 4 e^(-4n) and > e^(-4n)/4
        l2 = ln_int(2, DB)
        lim_lo = (4 * n * one) // l2[1]
        lim_hi = (4 * n * one) // l2[0] + 1
        check(lim_lo - 3 <= errbits <= lim_hi + 3, "BM error rate 4n/ln2 bits")
        hb = max(r.numerator.bit_length(), r.denominator.bit_length())
        say("     n=%2d: sign +, accuracy %4d bits (4n/ln2 = %s), height %5d bits, ratio %s"
            % (n, errbits, dec(Fraction(4 * n * one, l2[1]), 1), hb, ratio_str(errbits, hb, 3)))

    # D6: Vacca partial sums
    say("  D6 Vacca series sum (-1)^k floor(log2 k)/k, partial sums at N=2^j (exact):")
    out = []
    acc = Fraction(0)
    k = 0
    nxt = 4
    for j in range(2, 13):
        N = 2 ** j
        while k < N:
            k += 1
            acc += Fraction((-1) ** k * (k.bit_length() - 1), k)
        e = abs(acc * one - G[0])
        eb = one.bit_length() - 1 - (e.__ceil__().bit_length() - 1)
        hb = max(acc.numerator.bit_length(), acc.denominator.bit_length())
        out.append("j=%d:%d/%d" % (j, eb, hb))
    say("     accuracy bits / height bits: " + " ".join(out))
    return rows_out


# ---------------------------------------------------------------------------
# Section E. Divisor summatory function
# ---------------------------------------------------------------------------

def divisor_sum(N):
    s = isqrt(N)
    return 2 * sum(N // k for k in range(1, s + 1)) - s * s


def section_E():
    say("== E. Divisor summatory function and gamma (F5) ==")
    bits = 300
    G = gamma_encl(bits)
    one = 1 << bits
    for N in range(1, 400):
        check(divisor_sum(N) == sum(N // k for k in range(1, N + 1)), f"hyperbola identity at N={N}")
    ln2 = ln_int(2, bits)
    rows = []
    for j in range(4, 27, 2):
        N = 2 ** j
        D = divisor_sum(N)
        # Delta = D - N ln N - (2 g - 1) N
        lo = D * one - j * N * ln2[1] - (2 * G[1] - one) * N
        hi = D * one - j * N * ln2[0] - (2 * G[0] - one) * N
        check(abs(lo) < 2 * isqrt(N) * one + one and abs(hi) < 2 * isqrt(N) * one + one, "Dirichlet bound |Delta| < 2 sqrt(N) + 1")
        # quarter-power scale
        q4 = isqrt(isqrt(N))
        rows.append("2^%d:%s" % (j, dec(Fraction(lo, one) / q4, 3)))
    say("  E1 hyperbola identity D(N) = 2 sum_(k<=sqrt N) floor(N/k) - floor(sqrt N)^2 exact for N<400;")
    say("     Delta(N)/N^(1/4) at N=2^j (finite measurement, Delta = D(N) - N ln N - (2g-1)N): " + " ".join(rows))
    # exact relation at squares: Delta(s^2) = s - 1/6 + theta/(60 s^2) - 2 sum {s^2/k}
    for s in (10, 31, 64, 100, 257):
        N = s * s
        fsum = sum(Fraction(N % k, k) for k in range(1, s + 1))
        # 2 s^2 H_s = 2 s^2 ln s + 2 g s^2 + s - 1/6 + theta/(60 s^2), 0<theta<1 (E-M)
        D = divisor_sum(N)
        # D(s^2) = 2 s^2 H_s - 2 fsum - s^2  exactly
        check(D == 2 * N * harmonic(s) - 2 * fsum - N, "D(s^2) = 2 s^2 H_s - 2 sum{s^2/k} - s^2")
    say("  E2 D(s^2) = 2 s^2 H_s - 2 sum_(k<=s) {s^2/k} - s^2 exact (s=10,31,64,100,257): the constant 2g-1 is the mean value 1/2 of {x}")
    # equality (1 - g) = int_1^inf {x}/x^2 dx is classical (external input)


# ---------------------------------------------------------------------------
# Section F6. Digit criteria sanity checks
# ---------------------------------------------------------------------------

def section_F6():
    say("== F6. digit-criteria sanity checks ==")
    # a rational that is simply normal in base 10 but not 2-normal: 0.(0123456789)
    r = Fraction(123456789, 9999999999)
    digits = []
    x = r
    for _ in range(40):
        x *= 10
        d = x.__floor__()
        digits.append(d)
        x -= d
    check(digits[:10] == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] and digits[10:20] == digits[:10], "digits of 123456789/9999999999")
    check(all(digits[:30].count(d) == 3 for d in range(10)), "each digit equally often")
    # two-digit words: only 10 of the 100 occur
    words = {(digits[i], digits[i + 1]) for i in range(30)}
    check(len(words) == 10, "only 10 length-2 words occur")
    say("  F6 123456789/9999999999 has period 0123456789: every digit has frequency 1/10 but only 10 of 100 two-digit words occur")
    # de Bruijn cycles: 1/5 = 0.(0011)_2 has every binary 2-word with frequency 1/4 (rational, 2-normal in the
    # frequency sense); more generally a rational whose period is a de Bruijn cycle of order L is L-normal
    one_fifth = Fraction(1, 5)
    x = one_fifth
    bits = []
    for _ in range(16):
        x *= 2
        d = x.__floor__()
        bits.append(d)
        x -= d
    check(bits[:4] == [0, 0, 1, 1] and bits[:4] * 4 == bits, "binary digits of 1/5")
    words2 = [(bits[i], bits[(i + 1) % 4]) for i in range(4)]
    check(sorted(words2) == [(0, 0), (0, 1), (1, 0), (1, 1)], "cyclic 2-words of the period 0011")
    # order 3: the binary de Bruijn cycle 00010111 (period 8) gives the rational 23/255
    cyc = [0, 0, 0, 1, 0, 1, 1, 1]
    words3 = sorted(tuple(cyc[(i + k) % 8] for k in range(3)) for i in range(8))
    check(len(set(words3)) == 8, "de Bruijn cycle of order 3")
    r3 = Fraction(sum(c * 2 ** (7 - i) for i, c in enumerate(cyc)), 255)
    check(r3 == Fraction(23, 255), "value of 0.(00010111)_2")
    say("     1/5 = 0.(0011)_2 and 23/255 = 0.(00010111)_2 have all binary words of length 2, resp. 3, with equal frequency:")
    say("     simple normality and L-normality for any fixed L do not exclude rationality; full normality, disjunctivity,")
    say("     positive lower finite-state dimension and unbounded factor complexity do")


# ---------------------------------------------------------------------------
# Section G. Cahen's constant and Sylvester numbers
# ---------------------------------------------------------------------------

KSYL = 14


def sylvester(count):
    s = [2]
    while len(s) < count:
        s.append(s[-1] * s[-1] - s[-1] + 1)
    return s


def D_of(s, k):
    r = 1
    for i in range(k):
        if (k - i) % 2 == 1:
            r *= s[i]
    return r


def cahen_partial(s, k):
    f = sum(Fraction((-1) ** j, s[j] - 1) for j in range(k + 1))
    return f


def ilogb_below(b, x):
    """largest t with b^t < x (x >= 2)."""
    t = (x.bit_length() - 1) * 1000 // {2: 1000, 3: 1585, 10: 3322}[b]
    while b ** (t + 1) < x:
        t += 1
    while b ** t >= x:
        t -= 1
    return t


def cahen_digits(b, nd, Ck, err):
    lo = (Ck - err) * b ** nd
    hi = (Ck + err) * b ** nd
    check(lo.__floor__() == hi.__floor__(), "precision insufficient for digit extraction")
    v = lo.__floor__()
    ds = []
    while v:
        ds.append(v % b)
        v //= b
    ds = ds[::-1]
    return [0] * (nd - len(ds)) + ds


def section_G():
    say("== G. Cahen's constant and Sylvester arithmetic (G1, G2) ==")
    s = sylvester(KSYL + 4)
    D = [1] + [D_of(s, k) for k in range(1, KSYL + 3)]
    # G1: exact structure
    for k in range(1, 13):
        Ck = cahen_partial(s, k)
        check(Ck.denominator == D[k], f"reduced denominator D_k at k={k}")
    for k in range(0, 12):
        check(D[k] * D[k + 1] == s[k + 1] - 1, "D_k D_(k+1) = s_(k+1) - 1")
    for k in range(2, 13):
        check(D[k] == D[k - 2] * (D[k - 1] * D[k - 2] + 1), "D_k = D_(k-2)(D_(k-1) D_(k-2) + 1)")
        check(s[k - 1] == D[k - 1] * D[k - 2] + 1, "s_(k-1) = D_(k-1) D_(k-2) + 1")
    nums = {k: cahen_partial(s, k).numerator for k in range(1, 14)}
    for k in range(2, 13):
        det = nums[k] * D[k - 1] - nums[k - 1] * D[k]
        check(det == (-1) ** k, f"Lemma G.0: N_k D_(k-1) - N_(k-1) D_k = (-1)^k at k={k}")
    for k in range(2, 13):
        for i in range(k):
            if (k - i) % 2 == 1:
                check((nums[k] * D[i]) % s[i] == ((-1) ** (i + 1)) % s[i], f"N_k D_i = (-1)^(i+1) mod s_i  (k={k}, i={i})")

    def cf(fr):
        a, b = fr.numerator, fr.denominator
        out = []
        while b:
            q = a // b
            out.append(q)
            a, b = b, a - q * b
        return out
    for k in range(3, 11):
        a = cf(cahen_partial(s, k))
        p0, q0, p1, q1 = 1, 0, a[0], 1
        qs = [1]
        for x in a[1:]:
            p0, q0, p1, q1 = p1, q1, x * p1 + p0, x * q1 + q0
            qs.append(q1)
        check(qs[-2] == D[k - 1], f"penultimate convergent denominator of C_k is D_(k-1) at k={k}")
        check(a[:7] == [0, 1, 1, 1, 4, 9, 196][: min(7, len(a))] or k < 6, "partial quotient head")
    say("  G1 (k<=12) D_k = reduced denominator of C_k; D_k D_(k+1) = s_(k+1)-1; D_k = D_(k-2)(D_(k-1) D_(k-2) + 1);")
    say("     N_k D_(k-1) - N_(k-1) D_k = (-1)^k (consecutive partial sums are Farey neighbours);")
    say("     N_k D_i = (-1)^(i+1) (mod s_i) for all i<k, k-i odd; denominator of the penultimate convergent of C_k is D_(k-1) (3<=k<=10)")

    # G2: resonance bound on the actual digits
    Kc = 12
    Ck = cahen_partial(s, Kc)
    err = Fraction(1, s[Kc + 1] - 1)
    total_checked = 0
    for b, nd in ((2, 5000), (3, 3000), (10, 1500)):
        ds = cahen_digits(b, nd, Ck, err)
        lead = {2: [1, 0, 1, 0, 0, 1], 3: [1, 2, 2],
                10: [int(c) for c in "64341054628833802618"]}[b]
        check(ds[:len(lead)] == lead, "leading digits of Cahen's constant (published decimal 0.64341054628833802618...)")
        longest = 0
        for u in range(0, nd - 60):
            t = 1
            while u + t < nd and ds[u + t] == ds[u]:
                t += 1
            longest = max(longest, t)
            X = (b - 1) * b ** u
            k = 1
            while D[k + 1] < 2 * X:
                k += 1
            if X % D[k] == 0:
                continue
            # exact numerator a of the rational r = A/b^u + d/((b-1) b^u)
            A_prefix = 0
            for x in ds[:u]:
                A_prefix = A_prefix * b + x
            a = A_prefix * (b - 1) + ds[u]
            check(k in nums, "need the numerator of C_k at k=%d" % k)
            j = abs(a * D[k] - nums[k] * X)
            check(j >= 1, "determinant is nonzero")
            # Theorem G.1 (refined): (2j - 1) b^t < 2 (b-1) D_k
            check((2 * j - 1) * b ** t < 2 * (b - 1) * D[k], f"refined run bound fails (b={b}, u={u}, t={t})")
            total_checked += 1
        say("     base %2d: %4d shifts checked, longest constant run among them has length %d (bound is 2(b-1)D_k scale)"
            % (b, nd - 60, longest))
    # near-resonance scan: j_min(u) = || X N_k / D_k || D_k for the window X in [D_k/64, 64 D_k]
    for b in (2, 3, 10):
        deficits = []
        for k in range(4, 13):
            Dk = D[k]
            Nk = nums[k]
            u = 0
            while (b - 1) * b ** u < Dk // 64:
                u += 1
            best = None
            hits = []
            while (b - 1) * b ** u <= 64 * Dk:
                X = (b - 1) * b ** u
                r = (X * Nk) % Dk
                j = min(r, Dk - r)
                # Proposition G.2: X = +/- j D_(k-1) (mod D_k)
                check((X - j * D[k - 1]) % Dk == 0 or (X + j * D[k - 1]) % Dk == 0, "X = +-j D_(k-1) mod D_k")
                if best is None or j < best[0]:
                    best = (j, u)
                if 2 * j * D[k - 1] < Dk:
                    hits.append(u)
                u += 1
            check(not hits, f"no near-resonant shift in the window at (b={b}, k={k})")
            deficits.append(Dk.bit_length() - best[0].bit_length())
        say("     base %2d, k=4..12: bits(D_k) - bits(min_u j(u)) over the window X in [D_k/64, 64 D_k] = %s; no u with 2 j D_(k-1) < D_k"
            % (b, deficits))
    say("  G2 refined run bound (2j-1) b^t < 2(b-1) D_k verified for %d (base, shift) pairs; Proposition G.2 congruence X = +-j D_(k-1) (mod D_k) verified" % total_checked)

    # G3: worst-case chain allowed by the refined bound: still doubles
    s = sylvester(24)
    D = [1] + [D_of(s, k) for k in range(1, 22)]
    for b in (2, 3, 10):
        u = 40
        steps = 0
        trace = []
        while u < 2 ** 16:
            X2 = 2 * (b - 1) * b ** u
            k = 1
            while D[k + 1] < X2:
                k += 1
            t = ilogb_below(b, 2 * (b - 1) * D[k])
            trace.append((u, t))
            u += t
            steps += 1
        say("  G3 base %2d: worst-case chain u -> u + t_max(u) from u=40 reaches %d after %d steps (log2 ratio %d); first steps %s"
            % (b, u, steps, (u // 40).bit_length() - 1, trace[:3]))
        check(steps <= (u // 40).bit_length() + 3, "chain grows at most doubly per step")
        check(trace[-1][1] * 4 >= trace[-1][0] * 3, "late steps remain near-doubling")


def main():
    say("Phase 37 Wave I: gamma and Cahen exact replay (zero floats)")
    section_B()
    section_C()
    section_D()
    section_E()
    section_F6()
    section_G()
    say("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
