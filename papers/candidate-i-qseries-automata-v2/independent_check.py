"""Independent exact check of the core certificates of Candidate I (v2).

Standard library only.  Integers and fractions.Fraction only: no floats, no true division.
Does not import any repository verifier.  Every output line is a finite exact computation.  A digit-prefix
comparison is a finite measurement and proves nothing about a limit; the limiting laws come from the proofs.
Run:  python3 -I -B independent_check.py
"""
import ast
import sys
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path


def audit():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}
        assert not isinstance(node, ast.Div)
        if isinstance(node, ast.Name):
            assert node.id not in {"float", "complex", "eval", "exec", "__import__"}
    print("AST audit passed: no float or complex literal, no true division")


def lcm(a, b):
    return a * b // gcd(a, b)


def order_mod(b, d):
    if d == 1:
        return 1
    o, x = 1, b % d
    while x != 1:
        x = x * b % d
        o += 1
    return o


def dec(fr, places=6):
    """Decimal rendering of a Fraction with integer arithmetic only."""
    sign = "-" if fr < 0 else ""
    fr = abs(fr)
    n = (fr.numerator * 10 ** places) // fr.denominator
    s = str(n).rjust(places + 1, "0")
    return sign + s[:-places] + "." + s[-places:]


# ---------------------------------------------------------------- one clock class: oriented residue automaton
def states(b, ds, jumps, n0, T):
    """jumps(n) -> list of (exponent, coefficient tuple, weight) in exponent order for row n.
    Returns the (row, heads, signs, weight) data of the jumps of rows n0..n0+T-1 and verifies that
    the next T rows repeat them."""
    nser = len(ds)
    betas = [pow(b, -1, d) if d > 1 else 0 for d in ds]
    flat = []
    for n in range(n0 + 2 * T + 3):
        for (e, cs, lam) in jumps(n):
            flat.append((n, e, cs, lam))
    heads = [0] * nser
    out = []
    for idx, (n, e, cs, lam) in enumerate(flat):
        for s in range(nser):
            if ds[s] > 1:
                heads[s] = (heads[s] + cs[s] * pow(betas[s], e, ds[s])) % ds[s]
        signs = []
        for s in range(nser):
            j = idx + 1
            while j < len(flat) and flat[j][2][s] == 0:
                j += 1
            if j == len(flat):
                break
            signs.append(1 if flat[j][2][s] > 0 else -1)
        if len(signs) < nser:
            break
        out.append((n, tuple(heads), tuple(signs), lam))
    first = [x for x in out if n0 <= x[0] < n0 + T]
    second = [x for x in out if n0 + T <= x[0] < n0 + 2 * T]
    assert [x[1:] for x in first] == [x[1:] for x in second], "state sequence is not periodic"
    return first


def site(z, sg, d):
    return d if (z == 0 and sg < 0) else z


def law_by_clock(b, ds, st):
    """(O, dict clock u -> dict site tuple -> Fraction) with O the lcm of the radix orders."""
    O = 1
    for d in ds:
        O = lcm(O, order_mod(b, d))
    tot = sum(x[3] for x in st)
    res = {}
    for u in range(O):
        acc = {}
        for (_, hs, sgs, lam) in st:
            key = tuple(site(pow(b, u, d) * h % d if d > 1 else 0, sg, d) for h, sg, d in zip(hs, sgs, ds))
            acc[key] = acc.get(key, 0) + F(lam, tot)
        res[u] = acc
    return O, res


def mean_law(b, ds, st):
    O, res = law_by_clock(b, ds, st)
    acc = {}
    for u in range(O):
        for k, v in res[u].items():
            acc[k] = acc.get(k, 0) + v * F(1, O)
    return acc


def word_of(z, d, b, L):
    return min(b ** L - 1, b ** L * z // d)


def word_law(nu, d, b, L):
    acc = {}
    for (z,), w in nu.items():
        wd = word_of(z, d, b, L)
        acc[wd] = acc.get(wd, 0) + w
    return acc


def exact_order(nu, d, b, kmax=8):
    k = 0
    while k < kmax:
        wl = word_law(nu, d, b, k + 1)
        if len(wl) == b ** (k + 1) and all(v == F(1, b ** (k + 1)) for v in wl.values()):
            k += 1
        else:
            break
    return k


def arc_discrepancy(nu, d):
    w = [F(0)] * d
    for (z,), v in nu.items():
        w[0 if z == d else z] += v
    best = F(0)
    for i in range(d):
        acc = F(0)
        for h in range(1, d + 1):
            acc += w[(i + h - 1) % d]
            best = max(best, acc - F(h - 1, d))
    return best


def phi_jumps(a, h):
    def j(n):
        return [(h * n * n, ((a if n == 0 else 2 * a * (-1) ** n),), 1)]
    return j


def phi_law(b, a, h, d):
    o = order_mod(b, d)
    P = lcm(2, o // gcd(o, h))
    st = states(b, (d,), phi_jumps(a, h), 1, P * d)
    return mean_law(b, (d,), st)


def sharp_law(b, k):
    d = b ** k - 1

    def j(n):
        return [(k * n * n, ((-d if n % (d + 1) == 0 else 1),), 1)]
    o = order_mod(b, d)
    st = states(b, (d,), j, 0, lcm(d + 1, o // gcd(o, k)) * d)
    return d, mean_law(b, (d,), st)


# ---------------------------------------------------------------- finite digit prefixes (finite measurements)
def digits_phi(b, a, h, d, nd, extra=200):
    K = nd + extra
    S = a * b ** K
    n = 1
    while h * n * n <= K:
        S += 2 * a * (-1) ** n * (b ** K // b ** (h * n * n))
        n += 1
    frac = (S // d) % b ** K
    ds = []
    q = b ** K
    for _ in range(nd):
        q //= b
        ds.append(frac // q)
        frac %= q
    return ds


def freq_words(ds, L):
    cnt = {}
    for i in range(len(ds) - L + 1):
        w = tuple(ds[i:i + L])
        cnt[w] = cnt.get(w, 0) + 1
    return cnt, len(ds) - L + 1


# ---------------------------------------------------------------- the multiquadratic field
class Alg:
    """Element of Q(sqrt p_1, ..., sqrt p_r): dict frozenset-of-primes -> Fraction (squarefree monomials)."""

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}

    @staticmethod
    def const(c):
        return Alg({frozenset(): F(c)})

    @staticmethod
    def sqrt_inv(p):
        return Alg({frozenset([p]): F(1, p)})

    def __add__(self, o):
        r = dict(self.d)
        for k, v in o.d.items():
            r[k] = r.get(k, 0) + v
        return Alg(r)

    def scale(self, c):
        return Alg({k: v * c for k, v in self.d.items()})

    def __mul__(self, o):
        r = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                sq = 1
                for p in k1 & k2:
                    sq *= p
                key = k1 ^ k2
                r[key] = r.get(key, 0) + v1 * v2 * sq
        return Alg(r)

    def __eq__(self, o):
        return self.d == o.d


def win_probability(primes):
    """integral_0^1 prod_j (1 - z/sqrt p_j) dz in the multiquadratic field."""
    poly = [Alg.const(1)]
    for p in primes:
        r = Alg.sqrt_inv(p)
        new = [Alg() for _ in range(len(poly) + 1)]
        for i, c in enumerate(poly):
            new[i] = new[i] + c
            new[i + 1] = new[i + 1] + (c * r).scale(-1)
        poly = new
    tot = Alg()
    for i, c in enumerate(poly):
        tot = tot + c.scale(F(1, i + 1))
    return tot


def interval(alg, scale=10 ** 40):
    lo = hi = F(0)
    for k, v in alg.d.items():
        sq = 1
        for p in k:
            sq *= p
        r = isqrt(sq * scale * scale)
        lo_r, hi_r = F(r, scale), F(r + 1, scale)
        if v >= 0:
            lo += v * lo_r
            hi += v * hi_r
        else:
            lo += v * hi_r
            hi += v * lo_r
    return lo, hi


def mid(lo, hi):
    return (lo + hi) * F(1, 2)


def digits_square_sum(terms, nd, extra=512):
    """Binary digits of the fractional part of sum_n sum_(a,c) c * 2^(-a n^2), n >= 1."""
    K = nd + extra
    S = 0
    for (a, c) in terms:
        n = 1
        while a * n * n <= K:
            S += c * (2 ** K >> (a * n * n))
            n += 1
    frac = S % 2 ** K
    low = frac % 2 ** extra
    assert 2 ** 10 < low < 2 ** extra - 2 ** 10, "digit window too close to a carry boundary"
    return bin(frac)[2:].zfill(K)[:nd]


def rect_discrepancy(nu, d1, d2):
    best = F(0)
    for a in range(d1 + 1):
        for z in range(a, d1 + 1):
            for c in range(d2 + 1):
                for e in range(c, d2 + 1):
                    area = F((z - a) * (e - c), d1 * d2)
                    closed = sum(v for (i, j), v in nu.items() if a <= i <= z and c <= j <= e)
                    opened = sum(v for (i, j), v in nu.items() if a < i < z and c < j < e)
                    best = max(best, closed - area, area - opened)
    return best


def main():
    audit()
    b = 2
    print("[1] Jacobi dilations, exact oriented laws")
    cases = [((3, 4, 15), 2, F(2, 5), "phi(-2^-4)/5"), ((1, 4, 15), 3, F(7, 30), "phi(-2^-4)/15"),
             ((23, 8, 255), 3, F(46, 255), "23 phi(-2^-8)/255"), ((11, 8, 255), 4, None, "11 phi(-2^-8)/255")]
    for (a, h, d), want, disc, name in cases:
        nu = phi_law(b, a, h, d)
        k = exact_order(nu, d, b)
        assert k == want, (name, k)
        if disc is not None:
            assert arc_discrepancy(nu, d) == disc, (name, arc_discrepancy(nu, d))
        print("   %-20s exact order %d, discrepancy %s" % (name, k, arc_discrepancy(nu, d)))
    nu = phi_law(b, 11, 8, 255)
    assert word_law(nu, 255, b, 5).get(0, F(0)) == 0
    nu = phi_law(b, 1, 8, 527)
    assert exact_order(nu, 527, b) == 4
    z5 = word_law(nu, 527, b, 5).get(0, F(0))
    assert z5 == F(7, 200), z5
    print("   phi(-2^-8)/527 has exact order 4; the mass of 00000 is %s" % z5)

    print("[2] minimal denominators in the binary Jacobi family (exhaustive over a and h = 1..ord)")
    mins = {}
    for d in range(1, 16, 2):
        best = 0
        for h in range(1, order_mod(b, d) + 1):
            for a in range(1, max(2, d)):
                best = max(best, exact_order(phi_law(b, a, h, d), d, b))
        assert 2 ** best <= d + 1
        mins.setdefault(best, d)
        if d == 7:
            assert best < 2
            print("   d = 7: the maximal order over all a, h is %d, so order two is excluded" % best)
    assert mins[1] == 1 and mins[2] == 5 and mins[3] == 15, mins
    print("   least denominators for orders 1, 2, 3: %d, %d, %d" % (mins[1], mins[2], mins[3]))
    for d in range(1, 64, 2):
        o = order_mod(b, d)
        for h in (1, o):
            for a in (1, max(1, d - 1)):
                assert 2 ** exact_order(phi_law(b, a, h, d), d, b) <= d + 1
    print("   ceiling 2^k <= d + 1 checked for odd d < 64, h in {1, ord}, a in {1, d-1}")

    print("[3] sharp series with Q = k n^2 and coefficients -d, 1, ..., 1")
    for (bb, k, want) in ((2, 2, F(1, 2)), (2, 3, F(1, 4)), (3, 2, F(2, 9))):
        d, nu = sharp_law(bb, k)
        assert exact_order(nu, d, bb) == k and arc_discrepancy(nu, d) == want == F(2, bb ** k)
        assert len(nu) == d + 1 and all(v == F(1, d + 1) for v in nu.values())
        print("   b=%d k=%d d=%d: uniform on d+1 sites, exact order %d, discrepancy %s" % (bb, k, d, k, want))

    print("[4] fixed functions at q = 1/2, odd d <= 101")
    worst = F(0)
    for d in range(1, 102, 2):
        o = order_mod(2, d)

        def j(n):
            return [(n * (n + 1) // 2, (1,), 1)]
        nu = mean_law(2, (d,), states(2, (d,), j, 1, 2 * o * d))
        one = sum(v for (z,), v in nu.items() if word_of(z, d, 2, 1) == 1)
        assert one < F(1, 2), d
        worst = max(worst, one)
    print("   psi(1/2)/d: one-frequency < 1/2 for every odd d <= 101 (largest value %s)" % dec(worst))
    count = 0
    for d in range(1, 102, 2):
        assert exact_order(phi_law(2, 1, 1, d), d, 2) == 1, d
        count += 1
    print("   phi(-1/2)/d: exact binary order 1 for all %d odd d <= 101" % count)

    print("[5] algebraic frequencies of sums of square-exponent series (binary)")
    W = win_probability([2, 3])
    assert W == Alg({frozenset(): F(1), frozenset([2]): F(-1, 4), frozenset([3]): F(-1, 6), frozenset([2, 3]): F(1, 18)})
    w1 = win_probability([2])
    assert w1 == Alg({frozenset(): F(1), frozenset([2]): F(-1, 4)})
    lo, hi = interval(W)
    print("   -S1+S2: one-frequency 1 - sqrt2/4;  -S1+S2+S3: W = 1 - sqrt2/4 - sqrt3/6 + sqrt6/18")
    print("   W lies in [%s, %s]" % (dec(lo, 12), dec(hi, 12)))
    for r in (1, 2, 3, 4):
        A = win_probability([2, 3, 5, 7][:r])
        assert len(A.d) == 2 ** r
    print("   -S1+S_p1+...+S_pr with p = 2,3,5,7: all 2^r radical coefficients are nonzero for r <= 4")
    nd = 4096
    bits = digits_square_sum([(1, -1), (2, 1), (3, 1)], nd)
    fr = F(bits.count("1"), nd)
    assert abs(fr - mid(lo, hi)) < F(1, 25)
    print("   finite measurement, -S1+S2+S3: %s of 4096 digits are 1; limit %s" % (dec(fr, 4), dec(mid(lo, hi), 4)))
    bits = digits_square_sum([(1, -1), (2, 1)], nd)
    fr = F(bits.count("1"), nd)
    lo1, hi1 = interval(w1)
    assert abs(fr - mid(lo1, hi1)) < F(1, 25)
    print("   finite measurement, -S1+S2: %s of 4096 digits are 1; limit %s" % (dec(fr, 4), dec(mid(lo1, hi1), 4)))
    print("   density: for u = sqrt(m/n) the negative stream wins with probability 1 - u/2 (u <= 1) or 1/(2u) (u >= 1)")

    print("[6] same-argument joint laws at q = 1/2")

    def psi_j(n):
        return [(n * (n + 1) // 2, ((-1) ** n,), 1)]

    def U_j(n):
        return [(n * (3 * n + 1) // 2, (1,), 2), ((n + 1) * (3 * n + 2) // 2, (-1,), 1)]
    O1, L1 = law_by_clock(2, (3,), states(2, (3,), psi_j, 24, 4))
    O2, L2 = law_by_clock(2, (3,), states(2, (3,), U_j, 24, 12))
    assert O1 == O2 == 2
    J = {}
    for u in range(2):
        for (i,), x in L1[u].items():
            for (j,), y in L2[u].items():
                J[(i, j)] = J.get((i, j), 0) + x * y * F(1, 2)
    pm = {}
    for (i, j), v in J.items():
        key = (word_of(i, 3, 2, 1), word_of(j, 3, 2, 1))
        pm[key] = pm.get(key, 0) + v
    assert [pm[(x, y)] for x in (0, 1) for y in (0, 1)] == [F(2, 8), F(3, 8), F(1, 8), F(2, 8)]
    D = rect_discrepancy(J, 3, 3)
    assert D == F(9, 16), D
    print("   (Psi/3, U/3): pair masses (2,3,1,2)/8, extreme rectangle discrepancy %s" % D)

    def E_j(n):
        s = (-1) ** n
        e1, e2 = n * (3 * n + 1) // 2, (n + 1) * (3 * n + 2) // 2
        return [(e1, (s * e1, s), 2), (e2, (-s * e2, s), 1)]
    nu = mean_law(2, (3, 3), states(2, (3, 3), E_j, 24, 12))
    mat = [[nu.get((i, j), F(0)) * 72 for j in range(4)] for i in range(4)]
    assert mat == [[12, 4, 4, 0], [0, 8, 8, 6], [0, 8, 8, 6], [0, 4, 4, 0]], mat
    mat = [[int(x) for x in row] for row in mat]
    pm = {}
    for (i, j), v in nu.items():
        key = (word_of(i, 3, 2, 1), word_of(j, 3, 2, 1))
        pm[key] = pm.get(key, 0) + v
    assert [pm[(x, y)] for x in (0, 1) for y in (0, 1)] == [F(4, 12), F(3, 12), F(2, 12), F(3, 12)]
    D = rect_discrepancy(nu, 3, 3)
    assert D == F(5, 9), D
    print("   (DE/3, V/3): grid x72 = %s, digit masses (4,3,2,3)/12, discrepancy %s" % (mat, D))

    print("[7] finite digit prefixes, 100,000 binary digits (finite measurements)")
    for (a, h, d, name) in ((3, 4, 15, "phi(-2^-4)/5"), (1, 4, 15, "phi(-2^-4)/15")):
        ds = digits_phi(2, a, h, d, 100000)
        nu = phi_law(2, a, h, d)
        for L in (1, 2, 3):
            cnt, tot = freq_words(ds, L)
            wl = word_law(nu, d, 2, L)
            for w in range(2 ** L):
                key = tuple((w >> (L - 1 - i)) & 1 for i in range(L))
                assert abs(F(cnt.get(key, 0), tot) - wl.get(w, F(0))) < F(1, 100), (name, L, key)
        print("   %s: all words of length 1..3 are within 1/100 of the exact law" % name)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    sys.exit(main())
