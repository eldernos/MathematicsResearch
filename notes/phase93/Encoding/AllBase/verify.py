"""Exact small controls for density, continuation tests and XOR tables."""
from fractions import Fraction as Q
from itertools import product
from math import floor, ceil
import sys


def check(ok, why):
    if not ok:
        raise RuntimeError(why)


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise RuntimeError("accepted corruption")


def words(n):
    return ["".join(p) for p in product("01", repeat=n)]


def cell(bits):
    if not bits or set(bits) - set("01"):
        raise ValueError("invalid binary word")
    k, d = int(bits, 2), 1 << len(bits)
    return Q(k, d), Q(k+1, d)


def scores(l, r, threshold):
    if l > r or not 0 < threshold < 1:
        raise ValueError("interval")
    p = floor(l)
    return int(r < p+threshold), int(l < p+threshold or r >= p+1)


def oracle(l, r, h):
    # Sample each boundary and each open component separately.
    points = {l, r}
    for k in range(floor(l), floor(r)+1):
        points.update(y for y in (k, k+h) if l <= y <= r)
    pts = sorted(points)
    vals = [int(x % 1 < h) for x in pts + [(a+b)/2 for a, b in zip(pts, pts[1:])]]
    return min(vals), max(vals)


def density():
    peak, wraps = Q(0), 0
    for d in range(1, 6):
        for b in (2, 3, 5, 7):
            n = 0
            while b**n < 2**d:
                n += 1
            for bits in words(d):
                l, r = (z * b**n for z in cell(bits))
                width, mass = r-l, Q(0)
                cuts = sorted({Q(0), Q(1), l % 1, r % 1})
                for a, c in zip(cuts, cuts[1:]):
                    mid = (a+c)/2
                    copies = ceil(r-mid)-ceil(l-mid)
                    ratio = copies/width
                    check(ratio <= 1+1/width <= 2, "wrap ratio")
                    mass += (c-a)*ratio
                    peak = max(peak, ratio)
                check(mass == 1, "periodized mass")
                wraps += 1
    check(peak > 1, "nonintegral wraps")
    print("wraps", wraps, "peak density", peak)


def bounds():
    cases = ambiguous = 0
    for bits in words(7):
        for f in (lambda x: x, lambda x: x*x+x, lambda x: -1/(1+x)):
            for b in (2, 3, 5):
                for n in range(4):
                    l, r = sorted(b**n*f(z) for z in cell(bits))
                    for h in (Q(1, 2), Q(1, 3), Q(2, 3)):
                        low, high = scores(l, r, h)
                        check((low, high) == oracle(l, r, h), "closed endpoints")
                        if r-l <= Q(1, b**2):
                            size = b**2
                            for z in (l, (l+r)/2, r):
                                k = floor(z*size)
                                near = [(k+i) % size for i in (-1, 0, 1)]
                                inner = int(all(Q(i+1, size) <= h for i in near))
                                outer = int(any(Q(i, size) < h for i in near))
                                check(inner <= low <= high <= outer, "digit proxies")
                        ambiguous += high-low
                        cases += 1
    check(scores(Q(-1, 2), Q(0), Q(1, 2)) == (0, 1), "integer wrap")
    check(scores(Q(1, 2), Q(1, 2), Q(1, 2)) == (0, 0), "right endpoint")
    print("intervals", cases, "ambiguous", ambiguous)


def test(bits, b, starts, h, tolerance):
    l, r = cell(bits)
    lower = upper = 0
    ok = True
    for m, n in enumerate(starts, 1):
        lo, hi = scores(l*b**n, r*b**n, h)
        lower += lo
        upper += hi
        ok &= lower >= m*h-tolerance and upper <= m*h+tolerance
    return ok, upper-lower


def continuations():
    accepted = rejected = 0
    starts, h, tol = range(5), Q(1, 3), Q(4, 3)
    for bits in words(8):
        ok, gap = test(bits, 3, starts, h, tol)
        if not ok:
            rejected += 1
            continue
        check(gap <= 2*tol, "ambiguity allowance")
        accepted += gap > 0
        l, r = cell(bits)
        for k in range(17):
            x = l+(r-l)*Q(k, 16)
            count = 0
            for n in starts:
                count += (x*3**n) % 1 < h
                check(abs(count-(n+1)*h) <= tol, "continuation")
    check(accepted and rejected, "both decisions")
    print("ternary accepted with ambiguity", accepted, "rejected", rejected)


def xor(x, mask):
    if set(x+mask) - set("01"):
        raise ValueError("bit")
    return "".join("01"[a != b] for a, b in zip(x, mask, strict=True))


def recover(history, cut, table):
    cell(history)
    if set(cut) - set("01") or len(cut) > 6:
        raise ValueError("cut")
    if not cut:
        return ""
    mask = table[history, cut[0]]
    if len(mask) != 5:
        raise ValueError("mask")
    return xor(cut[1:], mask[:len(cut)-1])


def passes(bits, tolerance=Q(3, 2)):
    return test(bits, 2, range(4, 8), Q(1, 2), tolerance)[0]


def tree():
    histories, extensions = ("001", "010"), words(5)
    keys = list(product(histories, "01"))
    table = {}
    for history in histories:
        # Two proposals per old history, at most one loss in each pair.
        def search(tolerance):
            good = {}
            for label, mask in product("01", extensions):
                good[label, mask] = {x for x in extensions
                                     if passes(history+label+xor(x, mask), tolerance)}
            return next(((a, b) for a, b in product(extensions, repeat=2)
                         if len(good["0", a] | good["1", b]) == len(extensions)), None)
        check(search(Q(1)) is None, "tight control")
        pair = search(Q(3, 2))
        check(pair is not None, "no covering pair")
        for label, mask in zip("01", pair):
            table[history, label] = mask
    cuts, mass = 0, Q(1)
    for x in extensions:
        check({xor(x, mask) for mask in extensions} == set(extensions), "fair fill")
        kept = 0
        for key in keys:
            history, label = key
            out = label+xor(x, table[key])
            kept += passes(history+out)
            for end in range(7):
                check(recover(history, out[:end], table) == x[:max(0, end-1)], "inverse")
                cuts += 1
        mass = min(mass, Q(kept, 4))
    check(Q(1, 2) <= mass < 1, "loss")
    reject(recover, "001", "002", table)
    reject(recover, "001", "0"*7, table)
    reject(recover, "001", "0", {keys[0]: "00"})
    reject(xor, "01", "1")
    reject(scores, Q(1), Q(0), Q(1, 2))
    check(not passes("001000000"), "failed frequency test")
    print("no pair at 1 | masks at 3/2", *table.values(), "cuts", cuts,
          "minimum mass", mass, "corruptions rejected")


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    density()
    bounds()
    continuations()
    tree()
