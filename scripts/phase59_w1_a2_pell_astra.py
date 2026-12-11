"""Exact moving-cut Pell certificates. Run with python -I -B, with or without -O."""

import ast
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
import sys


def check(condition, context):
    if not condition:
        raise ValueError(context)


def audit_source():
    banned = {"float", "complex"}
    for node in ast.walk(ast.parse(Path(__file__).read_bytes())):
        check(not isinstance(node, (ast.Div, ast.Assert)), type(node).__name__)
        check(getattr(node, "id", "") not in banned and getattr(node, "attr", "") not in banned,
              "inexact type")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in banned, "inexact literal")


@lru_cache(maxsize=256)
def pell(d, n):
    p, q = 1, 0
    a, b = isqrt(d), 1
    while n:
        if n % 2:
            p, q = p*a + d*q*b, p*b + q*a
        n //= 2
        a, b = a*a + d*b*b, 2*a*b
    return p, q


def valuation3(n):
    check(n > 0, "positive valuation input")
    v = 0
    while n % 3 == 0:
        v += 1
        n //= 3
    return v


def ilog(n, base):
    lo, hi = 0, n.bit_length()
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if base**mid <= n:
            lo = mid
        else:
            hi = mid
    return lo


def radical_floor(d, multiplier):
    root = isqrt(d*multiplier*multiplier)
    return root if multiplier >= 0 else -root-1


def word(integer, length):
    out = []
    for _ in range(length):
        integer, digit = divmod(integer, 3)
        out.append(str(digit))
    return "".join(reversed(out))


class Cut:
    def __init__(self, d, s, m):
        p, q = pell(d, s)
        h = 3**m
        v = valuation3(q)
        check(p*p - d*q*q == (-1)**s, "norm")
        check(v == (0 if s % 4 else valuation3(s) + (2 if d == 5 else 1)), "valuation")
        g = min(v, m)
        modulus = q // 3**g
        r = (pow(3, m-g, modulus)*p) % modulus
        check(3**g*r == h*p % q, "saturated or unsaturated residue")
        self.d, self.s, self.m = d, s, m
        self.p, self.q, self.h, self.v = p, q, h, v
        self.z = F(r, modulus)
        self.error = F(h, q*(p+isqrt(d)*q))

    def half_branch(self):
        k = self.s // 2
        check(2*k == self.s, "even index required")
        p, q = pell(self.d, k)
        sigma = (-1)**k
        check(self.q == 2*p*q and self.p == 2*p*p-sigma == 2*self.d*q*q+sigma,
              "doubling")
        lift = sigma + 2*q*((-sigma*pow(q, -1, p)) % p)
        check(lift % self.q == self.p % self.q and
              (lift+sigma) % (2*p) == (lift-sigma) % (2*q) == 0, "opposite CRT signs")
        t = 2*p-self.h
        check((self.h*self.p + t*self.p - 2*p*sigma) % self.q == 0
              and (2*q*self.p + 2*q*sigma) % self.q == 0
              and t % 2 == 1, "signed translation")
        return p, q, t

    def words(self, length):
        return word(radical_floor(self.d, self.h*3**length), length)

    def residue(self):
        return F(pow(radical_floor(self.d, self.h), 2, self.h), self.h)


J5 = (F(1, 8), F(1, 6))
J2 = (F(19, 27), F(13, 18))
WIDE = (F(4, 81), F(1, 2))


def contains(interval, value):
    return interval[0] <= value <= interval[1]


def verify_target(row):
    if row.d == 5:
        hit = contains(J5, row.z) and row.error <= F(1, 128)
        if hit:
            check(row.words(2) == "01" and contains(WIDE, row.residue()), "wide transfer")
    else:
        # The intervals are open at ternary cell boundaries. The Pell index is even.
        check(row.s % 2 == 0, "one-sided joint target")
        hit = J2[0] < row.z-row.error and row.z < J2[1]
        if hit:
            check(row.words(3) == "201" and
                  word(radical_floor(2, 54*row.h), 3) == "102", "joint direct words")
    return hit


def projected_floor(d, multiplier, grid):
    return radical_floor(d, grid*multiplier) - grid*radical_floor(d, multiplier)


def verify_exclusion(row):
    p, q, t = row.half_branch()
    size = abs(t)
    bmax = isqrt(q // (20*size))
    if bmax == 0:
        return 0
    # Independent literal floors for the two irrational phases, including the negative lift.
    for b in range(1, bmax+1):
        bz = b*row.z
        num, den = bz.numerator % bz.denominator, bz.denominator
        check(10*b*size*min(num, den-num) > den, "rational phase exclusion")
        mult = b*row.h
        floor = radical_floor(row.d, mult)
        scale = 10*b*size
        squared = row.d*(mult*scale)**2
        check((scale*floor+1)**2 < squared < (scale*(floor+1)-1)**2,
              "radical phase exclusion")
    gate = isqrt(q // (10*size))
    for grid in range(1, gate+1):
        check(projected_floor(row.d, row.h, grid) == (grid*row.z)//1 ==
              projected_floor(row.d, -t, grid), "common projected cell")
    if 0 < t < 2*p:
        unit = F(row.h % row.q, row.q)
        check(10*size*min(unit, 1-unit) < 1, "unit violates the genuine b=1 bound")
    return bmax


def family(lines):
    for d in (2, 5):
        a = isqrt(d)
        p, q, m, h = 1, 0, 0, 1
        members = []
        winners = []
        for k in range(1, 16001):
            p, q = a*p+d*q, p+a*q
            while 3*h <= 2*p:
                h *= 3
                m += 1
            t = 2*p-h
            if k*t > 3*p or 20*t > q:
                continue
            row = Cut(d, 2*k, m)
            check(pell(d, k) == (p, q) and h <= 2*p < 3*h, "independent cut")
            bmax = verify_exclusion(row)
            members.append((k, m, bmax))
            R = row.q // 3**row.v
            j = ilog(R, 81)
            check(row.m >= row.v and j > 0 and 81**j <= R < 81**(j+1)
                  and (h*3**(4*j-1))**2 <= row.q**3, "complete cover horizon")
            unit = F(h, row.q)
            sigma = (-1)**k
            check((1+sigma) % (2*p) != 0 or (1-sigma) % (2*q) != 0,
                  "unit fails prescribed signs")
            check(not contains(J5, unit) and not contains(J2, unit), "unit at the anchor")
            first_blocks = ilog(10*t-1, 81)+1
            mesh = 81**first_blocks
            check(first_blocks <= j and 1 <= (mesh*row.z)//1 < mesh-1,
                  "genuine prefix excludes both constant branches of the cover")
            if (d, k) == (5, 14281):
                shorter = 3**ilog(isqrt(q//(10*t)), 3)
                check((shorter*row.z)//1 != (shorter*unit)//1,
                      "unit fails common-cell conclusion")
                lines.append(f"d=5 k={k} cover j={j} constant-prefix blocks={first_blocks} "
                             f"common ternary grid={shorter}")
            if verify_target(row):
                winners.append(k)
                if d == 2:
                    check(J2[0]+F(1, 2187) <= row.z <= J2[1]-F(1, 2187)
                          and row.error < F(1, 2187) and not contains(J2, 1-row.z),
                          "compact joint core and reversed signs")
        lines.append(f"d={d} k=1..16000 qualified (k,m,B)={members}; target at anchor={winners}")
        check(winners == ([885] if d == 2 else []), "family anchor census")
    # A genuine escape from the aligned Phase 58 cover at offset 8.
    broad = Cut(5, 726, 485)
    check(11 <= (81*broad.z)//1 <= 12 and verify_target(broad), "aligned hit")
    verify_exclusion(broad)
    lines.append("d=5 s=726 anchor=477 offset=8: aligned four-trit cylinder, wide word 01")


def four_trit_transfer(lines):
    # Selected high-depth tests. Cross-multiplication avoids reducing huge fractions.
    for d, k, m, gate, expected, family_member in (
        (5, 373277, 490506, 88, 24, True), (2, 439665, 352726, 91, 55, False)
    ):
        p, q = pell(d, k)
        num, den = pell(d, 2*k)
        h = 3**m
        t = 2*p-h
        sigma = (-1)**k
        check(0 < t < 2*h and (k*t <= 3*p) == family_member and
              isqrt(q//(10*t)) == gate, "labelled integer filters")
        check(den == 2*p*q and num == 2*p*p-sigma == 2*d*q*q+sigma, "full lift")
        v = valuation3(den)
        reduced = den//3**v
        rem = h*num % den
        check(m >= v and rem == 3**v*(pow(3, m-v, reduced)*num % reduced),
              "specified reduced numerator")
        check(81*rem//den == projected_floor(d, h, 81) == projected_floor(d, -t, 81)
              == expected, "one full aligned four-trit block")
        check(81*h//den == 0 and expected != 0, "opposite unit control")
        lines.append(f"d={d} k={k} m={m} grid limit={gate} matched block={word(expected, 4)} "
                     f"resonance filter={family_member}")


def prior_controls(lines):
    for s, m, digits in ((16500, 32415, "110002"), (27000, 52432, "220011"),
                         (34000, 66087, "200010")):
        row = Cut(5, s, m)
        check(row.m >= row.v and row.h**2 <= row.q**3 and row.words(6) == digits,
              "old narrow word and window")
        check(verify_exclusion(row) == 0 and not verify_target(row), "separate narrow target")
        floor = (row.h*row.p)//row.q
        check(floor == radical_floor(5, row.h) and row.residue() <= F(1, 20000),
              "narrow residue and signed floor lock")
        phi_floor = (radical_floor(5, row.h*3**13)+row.h*3**13)//2
        check(set(word(phi_floor, 13)) == set("012"), "half-lift")
        lines.append(f"d=5 s={s} narrow m={m} word={digits}")
    for s, m in ((128, 41), (16500, 32414), (16500, 32416), (128, 128), (1286, 1286)):
        row = Cut(5, s, m)
        verify_exclusion(row)
        core = verify_target(row)
        check(contains(WIDE, row.residue()) and "1" in row.words(2)
              and row.h*row.p//row.q == radical_floor(5, row.h), "old wide hit")
        if (s, m) == (128, 41):
            check(core, "old rational core")
    for m in (128, 1286):
        row = Cut(2, m, m)
        verify_exclusion(row)
        verify_target(row)
        check(row.residue() <= F(1, 350) and set(row.words(6)) == set("012")
              and set(word(radical_floor(2, 54*row.h), 3)) == set("012"), "old joint hit")
    row = Cut(5, 6, 3)
    check((row.p, row.q) == (2889, 1292) and verify_exclusion(row) == 0, "adverse branch")
    period = 1
    while pow(3, period, row.q) != 1:
        period += 1
    visits = []
    for m in range(period):
        c = Cut(5, 6, m)
        verify_exclusion(c)
        verify_target(c)
        if contains(J5, c.z):
            visits.append(m)
    check(period == 144 and visits == [16, 113, 115, 122]
          and ilog(row.q**2, 3) == 13, "full cycle misses horizon")
    lines.append("prior wide m=41,32414,32416,128,1286; joint sqrt2 m=128,1286")
    lines.append(f"2889/1292 period={period} unrestricted J5={visits} last h<=Q^2 cut=13")


def old_wide_census(lines):
    # Reconstruct the closed Phase 58 2^28-grid inner windows at the actual
    # endpoints by rounding the signed bracket outwards, then testing the polynomial.
    grid = 1 << 28
    slope = isqrt(20*grid**2)
    pairs = wide = core = even = 0
    for s in range(1, 97):
        p, q = pell(5, s)
        h, m = 81, 4
        while h**10 <= q**19:
            row = Cut(5, s, m)
            low, high = ((row.z-row.error, row.z) if s % 2 == 0
                         else (row.z, row.z+row.error))
            left, right = (grid*low)//1, -((-grid*high)//1)
            denom = grid*grid*h
            lower = slope*left*h-left**2
            upper = (slope+1)*right*h-right**2
            stable = (0 <= left <= right <= grid and
                      any(2*lower >= (2*j-1)*denom and 81*upper <= (81*j-4)*denom
                          for j in range(1, 6)))
            pairs += 1
            wide += stable
            core += J5[0] <= low <= high <= J5[1]
            verify_target(row)
            if stable:
                check(contains(WIDE, row.residue()) and "1" in row.words(2), "Hail wide control")
                if s % 2 == 0:
                    verify_exclusion(row)
                    even += 1
            h, m = 3*h, m+1
    check((pairs, wide, core) == (11045, 4346, 282), "Phase 58 wide totals")
    lines.append(f"prior d=5 wide pairs={pairs} stable={wide} even={even} bracketed J5={core}")


def main():
    audit_source()
    lines = []
    family(lines)
    four_trit_transfer(lines)
    prior_controls(lines)
    old_wide_census(lines)
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
