"""Finite certificate for Phase 63 W1-F. All mathematical arithmetic is exact."""

import ast
from fractions import Fraction as F
from itertools import product
from math import comb, floor, gcd, lcm
from pathlib import Path
import sys


class Failure(RuntimeError):
    pass


checks = 0


def check(condition, where):
    global checks
    if not condition:
        raise Failure(where)
    checks += 1


def audit(source):
    """Syntactic guard for this closed source, not a sandbox."""
    forbidden = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise Failure("prohibited statement or division")
        if isinstance(node, ast.Constant) and type(node.value) not in (
            int, bool, str, bytes, type(None)
        ):
            raise Failure("prohibited literal")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise Failure("negative power")
        names = ()
        if isinstance(node, ast.Name):
            names = (node.id,)
        elif isinstance(node, ast.Attribute):
            names = (node.attr,)
        elif isinstance(node, ast.alias):
            names = (node.name, node.asname)
        if forbidden.intersection(names):
            raise Failure("prohibited identifier")


def rejected(fn, *args):
    try:
        fn(*args)
    except Failure:
        return True
    return False


def test_audit():
    source = Path(__file__).read_bytes()
    check(b"\r" not in source and source.endswith(b"\n"), "source LF")
    audit(source)
    negatives = (
        "x = 0.0", "x = 1j", "a = float(3)", "x = complex(2)",
        "a = 1 / 2", "x /= 7", "assert False", "eval('2')", "exec('x=3')",
        "x = builtins.eval", "from builtins import float as f", "x=2**-1",
    )
    for fixture in negatives:
        check(rejected(audit, fixture), fixture)
    audit("x = 3 // 2 + F(1, 2)")
    check(rejected(check, False, "sentinel"), "failure disabled")
    return len(negatives)


def vp(n, p):
    check(n != 0 and p > 1, "valuation domain")
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def floor_log(x, b):
    check(x >= 1 and b >= 2, "log domain")
    lo, hi = 0, x.bit_length()
    while hi > lo + 1:
        mid = (hi + lo) // 2
        if b**mid <= x:
            lo = mid
        else:
            hi = mid
    return lo


def digits(x, d, n):
    rem = x.numerator % x.denominator
    word = []
    for _ in range(n):
        a, rem = divmod(d * rem, x.denominator)
        word.append(a)
    return word


def marks(word):
    return [k for k in range(1, len(word)) if word[k - 1] != word[k]]


def prefix(x, d, m):
    word = digits(x, d, m + 1)
    n = max(marks(word), default=0)
    r = (d - 1) * floor(x * d**n) + word[n]
    check(n == 0 or r % d == (word[n] - word[n - 1]) % d != 0, "true length")
    cut = F(r, (d - 1) * d**n)
    check(abs(x - cut) * d**(m + 1) <= 1, "prefix error")
    return n, r, cut


def test_reverse(x, d, n, r, p):
    word = digits(x, d, n + 1)
    rev = word[:n][::-1]
    coeff = [word[n] - rev[0]] + [rev[j - 1] - rev[j] for j in range(1, n)]
    check(coeff[0] % d != 0, "nonzero constant")
    value = rev[-1]
    for a in reversed(coeff):
        value = value * d + a
    check(value == r, "signed numerator")
    js = [j for j in range(1, n) if coeff[j]]
    check([n - j for j in reversed(js)] + [n] == marks(word), "reflection")
    pairs = [j for j in range(n - 1) if rev[j] != rev[j + 1]]
    check([n - j - 1 for j in pairs] == marks(word)[-2::-1], "adjacent pair")
    e = vp(d, p)
    val = vp(r, p)
    check(16 * val >= e * n, "orientation margin")
    windows = 0
    for t in (1, 2, 4, 8, 16, 32, 64, 128, 256):
        h = 5 * t
        if h + 1 > n or e * (h + 1) > val:
            continue
        z0 = sum(coeff[j] * d**j for j in range(t + 1))
        z = sum(coeff[j] * d**j for j in range(h + 1))
        check(0 < abs(z0) < d**(t + 1) and z0 % d != 0, "reverse prefix")
        check(z != 0 and z % p**(e * (h + 1)) == 0, "reverse special place")
        check(p**(e * (h + 1)) > d**(t + 1), "one-dimensional exclusion")
        cut_marks = [j for j in js if t < j <= h]
        check(bool(cut_marks), "empty reverse window")
        for j in cut_marks:
            check(word[n - j] != word[n - j - 1], "true reflected change")
        groups = greedy(cut_marks, max(1, t // 2))
        parts = [z0] + [sum(coeff[j] * d**j for j in g) for g in groups]
        check(sum(parts) == z, "reverse grouping")
        subset_test(parts)
        windows += 1
    return windows


def subset_test(parts):
    check(1 <= len(parts) <= 14, "subset test range")
    sums = [0]
    for v in parts:
        more = [s + v for s in sums]
        check(0 not in more, "zero subsum")
        sums.extend(more)


def test_bugeaud():
    check(6**2 < 12**2 <= 6**3, "C=5")
    check(3**5 > 6**3 and 4**9 > 12**5, "prime weights")
    check(F(3, 5) + F(5, 9) - 1 > F(1, 8), "gamma")
    total = 0
    q = F(0)
    offsets = []
    for n in (32, 320, 3200):
        q += F(1, 6**n)
        N = 2 * n
        h = floor_log(6**(2 * N - n + 4), 12) - 1
        offsets.append(h)
        check(12**(h + 1) <= 6**(2 * N - n + 4) < 12**(h + 2), "(5.1)")
        check(h > n and (q * 6**n).denominator == 1, "padded length")
        P = (q * 6**n).numerator
        check(P % 6 == 1, "last digit")
        r = 5 * P
        rp = 11 * P * 12**h // 6**n
        check(r * 12**h * 11 == rp * 6**n * 5, "(5.3)")
        check(vp(r, 2) == vp(r, 3) == 0, "first numerator has neither valuation")
        for p in (2, 3):
            check(vp(r, p) - vp(rp, p) == n * vp(6, p) - h * vp(12, p) < 0,
                  "valuation sign at padded length")
        tail = F(2, 6**(10 * n))
        check(tail * 6**(2 * N + 6) < 1 and tail * 12**(h + 1) < 1, "quiet runs")
        # Endpoints preserve the same floors, so every point between does too.
        for d, end in ((6, 2 * N + 6), (12, h + 1)):
            check(floor(q * d**end) == floor((q + tail) * d**end),
                  "whole irrational tail enclosed")
        a = prefix(q, 6, 2 * N + 5)
        b = prefix(q, 12, h)
        check(a == (n, r, q) and b == (n, 11 * P * 2**n, q), "true 6 then 12")
        check(rp == b[1] * 12**(h - n) and rp % 12 == 0, "padding residue")
        check(vp(b[1], 2) == n and 12**b[0] > 6**a[0], "choose 12")
        total += test_reverse(q, 12, n, b[1], 2)
        y = F(1, 12**n)
        a, b = prefix(y, 6, 2 * n + 2), prefix(y, 12, n + 2)
        check(a == (2 * n, 5 * 3**n, y) and b == (n, 11, y), "true 12 then 6")
        check(6**a[0] > 12**b[0] and vp(a[1], 3) == n, "choose 6")
        total += test_reverse(y, 6, 2 * n, a[1], 3)
        y = F(1, 2**n)
        a, b = prefix(y, 6, n + 3), prefix(y, 10, n + 3)
        check(a[2] == b[2] == y and a[0] == b[0] == n, "unequal supports")
        check(vp(a[1], 3) == n + vp(b[1], 3) - vp(9, 3) == n, "(5.4) offset")
    return offsets, total


def greedy(xs, s):
    groups = []
    for x in xs:
        if not groups or x - groups[-1][0] >= s:
            groups.append([])
        groups[-1].append(x)
    return groups


def merge(groups, s, a):
    groups = [g[:] for g in groups]
    while True:
        for i in range(1, len(groups)):
            left, right = groups[i - 1:i + 1]
            if right[-1] - left[-1] <= a * (right[-1] - right[0] + s):
                groups[i - 1:i + 1] = [left + right]
                break
        else:
            return groups


def test_groups():
    grid = [0, 1, 3, 4, 10, 12, 103, 111, 116, 4063, 32000]
    cases = 0
    for mask in range(1, 1 << len(grid)):
        xs = [x for i, x in enumerate(grid) if mask & (1 << i)]
        for s in (1, 3, 6, 12):
            blocks = greedy(xs, s)
            groups = merge(blocks, s, 32)
            check(sum(groups, []) == xs, "group partition")
            for i, g in enumerate(groups):
                width = g[-1] - g[0]
                check(width + s <= 2 * s * 33**(len(blocks) - 1), "width recurrence")
                if i:
                    check(g[-1] - groups[i - 1][-1] > 32 * (width + s), "p-adic gap")
            cases += 1
    return cases


def test_forward():
    cases = 0
    for b, c in ((2, 3), (6, 12), (6, 10), (10, 15)):
        L = lcm(b - 1, c - 1)
        for x in (F(7, 29), F(17, 47), F(2, 19)):
            for t in (4, 9, 15):
                entries = []
                delta = 1
                z0 = last = F(0)
                for d, sign in ((b, 1), (c, -1)):
                    u, h = (floor_log(2**v, d) for v in (t, 5 * t))
                    delta *= d**h
                    z0 += sign * L * prefix(x, d, u)[2]
                    last += sign * L * prefix(x, d, h)[2]
                    word = digits(x, d, h + 1)
                    for g in greedy([k for k in marks(word) if k > u], t):
                        z = sum((word[j] - word[j - 1]) * d**(g[-1] - j) for j in g)
                        check(z % d and abs(z) < d**(g[-1] - g[0] + 1), "amplitude")
                        entries.append(sign * F(L * z, (d - 1) * d**g[-1]))
                check(z0 + sum(entries) == last and abs(last) * 2**(5 * t) < 2 * L,
                      "forward special form")
                check(delta <= 2**(10 * t) and z0.denominator <= 2**(2 * t), "height")
                for z in [z0] + entries:
                    check((delta * z).denominator == 1 and abs(z) <= L, "integral lift")
                if (b, c) == (2, 3) and z0 and t >= 9:
                    subset_test([z0] + entries)
                cases += 1
    return cases


def test_profiles():
    # Test the affine majorants at both ends of each rounding cell.
    cases = 0
    for J in range(2, 14):
        a = F(1, 16 * J)
        for reverse in (False, True):
            for w in (F(1, 2), F(3, 5), F(5, 9), F(1)):
                for m in range(2, J + 1):
                    if reverse:
                        cols = [(F(5, 4), -5 * w, 0)]
                    else:
                        cols = [(F(-19, 4), F(3, 2), F(3, 2))]
                    for i in range(1, m):
                        r = 1 + a * (64 * J * (i - 1) // max(1, m - 2))
                        u = w if reverse or i % 2 else 1 - w
                        if reverse:
                            upper = (r + 2 * a, -r * u, -r * (1 - u))
                        else:
                            upper = (a - r, (r + a) * u, (r + a) * (1 - u))
                        for t in (r, r + a):
                            x = t if reverse else -t
                            actual = (x + a, -x * u, -x * (1 - u))
                            check(all(y <= b for y, b in zip(actual, upper)), "rounding")
                        cols.append(upper)
                    check(sum(map(sum, cols)) <= F(-5, 8), "global saving")
                    budget = F(0)
                    means = F(0)
                    for row in zip(*cols):
                        mean = sum(row) * F(1, m)
                        c = [(v - mean) * F(1, 24) for v in row]
                        check(sum(c) == 0, "place centering")
                        check(all(v - 24 * e == mean for v, e in zip(row, c)), "twist")
                        budget += max(c)
                        means += mean
                    check(budget <= 1 and means <= -24 * F(1, 48 * m), "EF parameters")
                    cases += 1
    return cases


def test_towers():
    # Work at the log or double-log level, never materialize N_J.
    for J in range(1, 129):
        ell = 1 << (320 * J)
        check(2 * 64 * J * 32 * 33**J <= ell, "s=2 log N, T >= log^2 N")
        check(2 * 33**J * 32 * 32 * J <= ell // 2, "merged width budget")
        check(ell**2 >= 2 * J * J and ell**2 >= 8 * J * ell, "small Q, gaps")
        check(comb(81 * J + 1, J) * 2**J <= 2**(83 * J), "sorted profiles")
        per_type = 10**5 * 4**J * J**10 * (48 * J)**2 * (288 * J**2) * (288 * J**2)
        check(per_type == 10**5 * 576 * 24**4 * 4**J * J**16, "interval count")
        check(per_type * 2**(83 * J) <= 2**(160 * J), "total exceptions")
        check(2**(160 * J) * 16 <= ell, "exception budget")
        check(2 * (320 * J + 1) + 10 <= ell // 4, "window endpoints")
        check(320 * J + 1 <= 65536 * 2**(J - 1), "tower height induction")
    return 128


def test_troughs():
    for h in (16, 65536):
        H = 1 << h
        N = H // 8
        q = F(1, 16) + F(1, 65536)
        if h > 16:
            q += F(1, H)
        check(q.denominator == H and h < N and 8 * N == H, "trough schedule")
        check(4 * N <= H // 2 and (2 * N).bit_length() <= H // 2, "tail cost")
        check(H // 2 > h + 2, "odd-base obstruction scale")
        for d in (6, 12):
            check(d <= 2**4 and (q * d**h).denominator == 1, "integral part")
        for d in (3, 15):
            # Oddness alone gives a nonzero residue mod 2^h at every start.
            check(gcd(d, H) == 1 and q.numerator % 2 == 1 and d % 2 == 1,
                  "no odd-base collapse")
        if h == 16:
            for d in (3, 6, 12, 15):
                res = q.numerator
                for j in range(N):
                    if j >= h:
                        check((res == 0) == (d % 2 == 0), "start-level trough")
                    res = (d * res) % H
            check(2 * N < 2**(H // 2), "arc cost < 1")
    for exps in product(range(9), repeat=3):
        ds = (6, 10, 15)
        den = [(d - 1) * d**k for d, k in zip(ds, exps)]
        check(lcm(5, 9, 14) % gcd(*den) == 0, "collective gcd grid")
    check(gcd(6, 12) == 6 and gcd(2, 3) == gcd(6, 10, 15) == 1, "families")
    return 9**3


def union_mass(xs, K):
    return sum(min(K, y - x) for x, y in zip([0] + xs, xs))


def gap(x, d, N):
    den = x.denominator
    u = x.numerator % den
    pts = []
    for _ in range(N):
        pts.append(u)
        u = u * d % den
    levels = [den * i - N * v for i, v in enumerate(sorted(pts))]
    return N - 1 - F(max(levels) - min(levels), den)


def test_packing():
    for mask in range(1 << 10):
        xs = [k for k in range(1, 11) if mask & (1 << (k - 1))]
        for K in range(1, 6):
            cost = union_mass(xs, K)
            covered = {j for k in xs for j in range(max(0, k - K), k)}
            check(cost == len(covered), "clipped union")
            count = len(greedy([k for k in xs if k >= K], K))
            check(K * count <= cost <= (2 * K - 1) * count + K - 1, "packing bounds")
    cases = 0
    for d, x, N in product((2, 3, 6, 12), (F(1, 3), F(3, 13), F(25, 1031)),
                           (16, 128, 1024, 8192)):
        xs = marks(digits(x, d, N + 1))
        mass = gap(x, d, N)
        for K in range(1, 7):
            check(min(F(N, d**(K + 2)), N // 2, union_mass(xs, K)) <= mass,
                  "mass at common horizon")
            cases += 1
    for K in range(2, 20):
        check(union_mass([K, 2 * K - 1], K) == 2 * K - 1, "one packed pair")
        xs = list(range(K, K + K**2))
        check(union_mass(xs, K) == K**2 + K - 1 < K * len(xs), "burst overlap")
    return cases


def main():
    negatives = test_audit()
    if sys.argv[1:] == ["--fail"]:
        check(False, "requested negative control")
    check(not sys.argv[1:], "unexpected arguments")
    hs, rev = test_bugeaud()
    report = [
        f"AST negatives {negatives}, live failure control",
        f"Bugeaud h {hs}, reverse windows {rev}",
        f"merge sets {test_groups()}, forward vectors {test_forward()}",
        f"twisted profiles {test_profiles()}, tower quotas {test_towers()}",
        f"troughs h=16,65536, gcd triples {test_troughs()}",
        f"packing masks 1024, orbit tests {test_packing()}",
        f"PASS {checks} checks",
    ]
    sys.stdout.buffer.write(("\n".join(report) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
