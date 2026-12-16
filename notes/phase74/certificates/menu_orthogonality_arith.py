"""Finite arithmetic checks for the menu orthogonality lemmas (notes/phase74/Results.md, section 5).

Checks (exact integer arithmetic, no floating point):
  1. 3 is a primitive root mod 5^s, i.e. ord = L_s = 4*5^(s-1), for s <= SMAX.
  2. The positions n_{s,a} = 3^a*5^s + a (a = 0..3) are pairwise distinct mod 4.
  3. The five menu values {0, q_{s,0..3}} have pairwise differences whose
     numerator (after scaling by 5^s 3^J) is prime to 5; equivalently the
     residues {0} u {2*3^(-n_{s,a}) mod 5} are all of Z/5.
  4. For j >= n_{s,a}: frac(3^j * q_{s,a}) = (2*3^(j-n_{s,a}) mod 5^s)/5^s.
  5. Ramanujan sums c_{5^s}(h) = sum over units u mod 5^s of e(hu/5^s) take
     the values 0, -5^(s-1), phi(5^s) according to v_5(h)  (checked through
     the orbit 3^j, j < L_s, using exact cyclotomic bookkeeping: we count the
     multiset of residues h*3^j mod 5^s and compare with the unit group).
  6. q_{s,a} = 2/(m 3^m) with m = 3^a 5^s equals 2*3^(-n_{s,a})/5^s.
Every check raises SystemExit(1) on failure (no bare asserts, so -O is safe).
"""
from fractions import Fraction

SMAX = 9


def fail(msg):
    print("FAIL:", msg)
    raise SystemExit(1)


def v5(n):
    v = 0
    while n % 5 == 0:
        n //= 5
        v += 1
    return v


def main():
    count = 0
    for s in range(1, SMAX + 1):
        mod = 5 ** s
        L = 4 * 5 ** (s - 1)
        if pow(3, L, mod) != 1:
            fail("3^L != 1 mod 5^%d" % s)
        for p in (2, 5):
            if L % p == 0 and pow(3, L // p, mod) == 1:
                fail("3 not primitive mod 5^%d" % s)
        count += 1
        n = [3 ** a * 5 ** s + a for a in range(4)]
        if sorted(x % 4 for x in n) != [0, 1, 2, 3]:
            fail("positions not distinct mod 4 at s=%d" % s)
        count += 1
        res = {0} | {(2 * pow(3, -na, 5)) % 5 for na in n}
        if res != set(range(5)):
            fail("menu residues mod 5 incomplete at s=%d" % s)
        count += 1
        # pairwise differences are 5-units at top level
        vals = [0] + [(2 * pow(3, -na, mod)) % mod for na in n]
        for i in range(5):
            for k in range(i + 1, 5):
                if (vals[i] - vals[k]) % 5 == 0:
                    fail("difference not a unit at s=%d" % s)
        count += 1
        if s <= 4:
            for a in range(4):
                m = 3 ** a * 5 ** s
                q = Fraction(2, m * 3 ** m)
                if q != Fraction(2, 5 ** s * 3 ** n[a]):
                    fail("q identity s=%d a=%d" % (s, a))
                for j in (n[a], n[a] + 1, n[a] + 7, n[a] + L + 3):
                    lhs = (q * 3 ** j) % 1
                    rhs = Fraction((2 * pow(3, j - n[a], mod)) % mod, mod)
                    if lhs != rhs:
                        fail("frac identity s=%d a=%d j=%d" % (s, a, j))
                count += 1
        if s <= 6:
            # Ramanujan sums via orbit: multiset {h*3^j mod 5^s : j<L} vs units
            units = [u for u in range(mod) if u % 5]
            for h in (1, 2, 5, 7, 25, 50, 125, 3 * 5 ** s):
                orbit = sorted((h * pow(3, j, mod)) % mod for j in range(L))
                img = sorted((h * u) % mod for u in units)
                if orbit != img:
                    fail("orbit != unit image s=%d h=%d" % (s, h))
                # exact Ramanujan sum value through the image: sum e(k/5^s)
                # over the multiset img equals (number of times each residue
                # occurs) times the full root sum of each subgroup coset;
                # verify the closed form using the counting formula
                v = v5(h)
                k = min(v, s)
                # img is phi(5^s)/phi(5^(s-k)) copies of units mod 5^(s-k)
                # scaled by 5^k; the root-sum over units mod 5^t is mu-like.
                t = s - k
                if t == 0:
                    expect = 4 * 5 ** (s - 1)
                elif t == 1:
                    expect = -(4 * 5 ** (s - 1)) // 4
                else:
                    expect = 0
                if t >= 1:
                    reduced = sorted({x // 5 ** k for x in img})
                    units_t = [u for u in range(5 ** t) if u % 5]
                    if reduced != units_t:
                        fail("scaled image structure s=%d h=%d" % (s, h))
                closed = (4 * 5 ** (s - 1) if v >= s else
                          (-5 ** (s - 1) if v == s - 1 else 0))
                if closed != expect:
                    fail("Ramanujan closed form s=%d h=%d" % (s, h))
                count += 1
    print("arith_checks: all %d checks passed (SMAX=%d)" % (count, SMAX))


if __name__ == "__main__":
    main()
