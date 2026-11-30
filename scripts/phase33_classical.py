#!/usr/bin/env python3
"""Certified comparisons on the GF-104 decimal clocks; no fitted stage choices."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt
import sys


def scale_interval(box, factor):
    lo, hi, exponent = box
    lo *= factor
    hi *= factor
    drop = max(0, hi.bit_length() - 96)
    return lo >> drop, -((-hi) >> drop), exponent + drop


def ratios(x, y):
    lo, hi, ex = x
    low, high, ey = y
    left = 1 << max(0, ex-ey)
    right = 1 << max(0, ey-ex)
    return Fraction(lo*left, high*right), Fraction(hi*left, low*right)


def band_candidates(limit):
    decimal = (1, 1, 0)
    m = k = 1
    machin = (625, 625, 0)
    candidates = []
    unresolved = []
    small_239 = Fraction(4, 239) * Fraction(5, 239)**4
    for n in range(1, limit + 1):
        decimal = scale_interval(decimal, 10)
        while True:
            al, ah = ratios(decimal, (1, 1, 4*m))
            if ah <= 4*m*m:
                break
            assert al > 4*m*m
            m += 1
        while True:
            bl, bh = ratios(decimal, machin)
            if 10*bh <= 13*k:
                break
            assert 10*bl > 13*k
            k += 1
            machin = scale_interval(machin, 625)
        al *= Fraction(16*225, (120*m+98)**2)
        ah *= Fraction(16, (8*m+1)**2)
        bl *= (Fraction(40, 13) - small_239)/(4*k+1)
        bh *= Fraction(10, 13*k)
        if 10*bl >= 7 and bh < al and 10*ah <= 8:
            candidates.append((n, m, k, al, ah, bl, bh))
        elif 10*bh >= 7 and bl <= ah and 10*al <= 8:
            unresolved.append(n)
    return candidates, unresolved


def arctan_sum(x, lo, hi):
    """Return the signed numerator and odd denominator, omitting x^(2*length-2)."""
    if hi - lo == 1:
        return 1, 2*lo + 1
    mid = (lo + hi)//2
    a, b = arctan_sum(x, lo, mid)
    c, d = arctan_sum(x, mid, hi)
    sign = -1 if (mid-lo) % 2 else 1
    return a*d*x**(2*(hi-mid)) + sign*b*c, b*d


def scaled_atan(x, scale):
    count = 1
    while x**(2*count+1) <= scale:
        count *= 2
    # Find the smallest even count giving a remainder below one unit.
    low = count//4
    high = (count+1)//2
    while high - low > 1:
        mid = (low+high)//2
        if x**(4*mid+1) > scale:
            high = mid
        else:
            low = mid
    count = 2*high
    assert x**(2*count+1) > scale
    numerator, den = arctan_sum(x, 0, count)
    floor = (scale*numerator)//(den*x**(2*count-1))
    return floor, floor+2


def pi_prefix(places):
    guard = 12
    scale = 10**(places+guard)
    a, b = scaled_atan(5, scale)
    c, d = scaled_atan(239, scale)
    lo, hi = 16*a - 4*d, 16*b - 4*c
    prefix = lo//10**guard
    assert prefix == hi//10**guard
    if hasattr(sys, 'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)
    return str(prefix)[1:]


def pi_witnesses(limit):
    events, undecided = band_candidates(limit)
    digits = pi_prefix(events[-1][0]+8)
    hits = []
    uncertain_phase = []
    for n, m, k, al, ah, bl, bh in events:
        phase = int(digits[n:n+8])
        low, high = Fraction(phase, 10**8), Fraction(phase+1, 10**8)
        if bh <= low and high <= al:
            assert digits[n] == '7'
            hits.append((n, m, k, phase))
        elif high > bl and low < ah:
            uncertain_phase.append(n)
    print('pi through', limit, 'certified bands', len(events), 'undecided band', undecided,
          'undecided phase in certified bands', uncertain_phase, 'hits', hits, flush=True)


@cache
def log_head(head):
    return (head**256).bit_length() - 1


def in_ground(c, n, target):
    scale = 1 << n
    if c == 5:
        whole = (scale + target)//2

        def norm(y, x):
            return x*x-x*y-y*y

        return norm(scale+1, whole+2) < 0 < norm(scale+2, whole+4)
    radicand = c//4
    whole = target//2
    i, j, k, l = (2, 3, 1, 2) if c == 8 else (1, 2, 3, 6)
    return radicand*(scale+i)**2 > (whole+j)**2 and radicand*(scale+k)**2 < (whole+l)**2


def trace_quadratic(c, cutoff):
    # All three v_n are the nearest odd integer to sqrt(c)*2^n at n>=1.
    root = isqrt(c << (2*cutoff))
    largest = []
    visits = []
    increments = Counter()
    max_common = 1
    lower = upper = 0
    for n in range(1, cutoff + 1):
        target = root >> (cutoff-n)
        odd = (target // 2)*2 + 1
        defect = abs(odd*odd - (c << (2*n)))
        excess = defect.bit_length()-15
        head = defect >> excess if excess >= 0 else defect << -excess
        lower += 256*(excess-n) + log_head(head)
        upper += 256*(excess-n) + log_head(head+1) + 1
        if in_ground(c, n, target):
            jump = 0
            if visits:
                prev, v, _, prev_jump = visits[-1]
                jump = odd - (v << (n-prev))
                assert abs(jump) == 1
                pair_gcd = gcd(visits[-1][2], defect)
                assert (2*odd-jump) % pair_gcd == 0
                assert (4*c*pow(4, n, pair_gcd)-1) % pair_gcd == 0
                increments[jump] += 1
                if len(visits) >= 2:
                    common = gcd(visits[-2][2], pair_gcd)
                    assert ((prev_jump << (n-prev)) + jump) % common == 0
                    if c == 8:
                        if prev_jump == jump:
                            assert common == 1
                        else:
                            assert (pow(2, gcd(2*prev+5, n-prev), common)-1) % common == 0
                    max_common = max(max_common, common)
            visits.append((n, odd, defect, jump))
        # floor(log2(2^n/J)) is n-ceil(log2 J).
        largest.append((n-(defect-1).bit_length(), n))
    den = 256*cutoff
    average = 1000*lower//den, -((-1000*upper)//den)
    print('quadratic c', c, 'through', cutoff, 'largest whole-bit deficits',
          sorted(largest, reverse=True)[:3], 'all-shift mean log2(J/M) in thousandths',
          average, 'increments', sorted(increments.items()), 'max triple gcd', max_common)


if __name__ == '__main__':
    pi_witnesses(262144)
    for radicand in (8, 12, 5):
        trace_quadratic(radicand, 8192)
