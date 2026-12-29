"""Two independent source enclosures, two searches, and direct orbit checks."""

from fractions import Fraction as F
from math import comb, factorial, isqrt
import sys


KEYS = ("BC-01", "BC-04", "BC-08", "BC-09", "BC-16")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def bracket(a, b):
    return min(a, b), max(a, b)


def native(key, t):
    scale = 1 << t
    if key in KEYS[:2]:
        a, b = 1, 1
        for n in range(1, t + 4):
            c, d = (a + 2*b, a + b) if key == "BC-01" else (a + b, a)
            if b*d >= scale:
                return bracket(F(a, b), F(c, d)), n
            a, b = c, d
    if key == "BC-16":
        a, b = 1, 1
        for n in range(1, t + 4):
            a, b = n*a + 1, n*b
            if (n+1)*b >= 2*scale:
                return (F(a, b), F(a, b) + F(2, (n+1)*b)), n
    if key == "BC-09":
        a, u = F(0), F(2, 3)
        for n in range(1, t + 4):
            a += u
            u *= F(2*n-1, 9*(2*n+1))
            tail = u * F(9, 8)
            if tail*scale <= 1:
                return (a, a + tail), n
    if key == "BC-08":
        a, u, v = F(0), F(16, 5), F(-4, 239)
        for n in range(1, t + 4):
            a += u + v
            u *= F(1-2*n, 25*(2*n+1))
            v *= F(1-2*n, 239**2*(2*n+1))
            if (abs(u) + abs(v))*scale <= 1:
                return (a + min(u, 0) + min(v, 0), a + max(u, 0) + max(v, 0)), n
    raise ValueError("native budget")


def independent(key, t):
    s = 1 << t
    if key in KEYS[:2]:
        r = isqrt((2 if key == "BC-01" else 5)*s*s)
        if key == "BC-04":
            return F(s+r, 2*s), F(s+r+1, 2*s)
        return F(r, s), F(r+1, s)
    if key == "BC-16":
        n = t + 1
        terms = [comb(n, k)*(factorial(n+k)//factorial(n)) for k in range(n+1)]
        a = sum(terms[::2]) - sum(terms[1::2])
        b = (-1)**n * sum(terms)
        require(a != 0, "integral coefficient")
        return bracket(F(b, a), F(b, a) + F(3, 4**n * factorial(n) * a))
    if key == "BC-09":
        z = sum(F(1, k << k) for k in range(1, t+1))
        return z, z + F(1, (t+1)*s)
    if key == "BC-08":
        # Even partial sums, tangent addition at 1/2 and 1/3.
        n = 2*((t+5)//2)
        z = sum(F(4*(-1)**k, (2*k+1)*m**(2*k+1)) for m in (2, 3) for k in range(n))
        return z, z + sum(F(4, (2*n+1)*m**(2*n+1)) for m in (2, 3))
    raise ValueError("unknown key")


def check_interval(interval, t, reference):
    a, b = interval
    require(0 < b-a <= F(1, 1 << t), "width")
    require(max(a, reference[0]) <= min(b, reference[1]), "source mismatch")


def floor(z):
    return z.numerator // z.denominator


def convergents(interval):
    low, high = interval
    a, b, c, d = 0, 1, 1, 0
    while floor(low) == floor(high):
        k = floor(low)
        a, b, c, d = c, d, a+k*c, b+k*d
        require(abs(a*d-b*c) == 1, "determinant")
        yield F(c, d)
        if low == k:
            break
        low, high = 1/(high-k), 1/(low-k)


def radius(interval, z):
    return max(abs(v-z) for v in interval)


def approximants(interval, h, p):
    cap = 1 << h
    coarse = fine = None
    for z in convergents(interval):
        q = z.denominator
        error = radius(interval, z)
        if q <= cap and error*q*cap <= 1:
            coarse = z
        if fine is None and error*(1 << p) <= 1:
            fine = z
        if q > cap and fine is not None:
            break
    require(coarse is not None and fine is not None, "fallback needed")
    return coarse, fine


def shortlist(z, h, d, j):
    p, q = z.numerator, z.denominator
    half = 1 << (h-1)
    inv = pow(p, -1, q)
    left = 1 + q // (j*half**(d-1))
    right = 1 + q // j
    bases = []
    for r in range(-left, right+1):
        start = half+1 + (r*inv-half-1) % q
        bases.extend(range(start, 2*half+1, q))
    ordered = sorted(bases)
    unique = [b for i, b in enumerate(ordered) if not i or b != ordered[i-1]]
    return unique, left+right+1, len(bases)


def residue_test(b, z, d, w, guard):
    a, q = z.numerator, z.denominator
    r = b*a % q
    if F(min(r, q-r)*b**(d-1), q) + guard < w:
        return "edge", 1
    for i in range(1, d+1):
        if not guard < F(r, q) < w-guard:
            return None, i
        if i < d:
            r = r*b % q
    return "box", d


def dyadic_test(b, z, d, w, guard):
    y = b*z
    if abs(y-floor(y+F(1, 2)))*b**(d-1) + guard < w:
        return "edge", 1
    for i in range(1, d+1):
        if not guard < y-floor(y) < w-guard:
            return None, i
        if i < d:
            y *= b
    return "box", d


def direct(interval, b, d, w):
    # Recompute the actual unguarded predicate. No modular recurrence.
    lo, hi = interval
    k = floor(lo*b+F(1, 2))
    require(floor(hi*b+F(1, 2)) == k, "UNRESOLVED nearest")
    left, right = (lo*b-k)*b**(d-1), (hi*b-k)*b**(d-1)
    if -w < left and right < w:
        return "edge", min(w+left, w-right)
    if left < w and right > -w:
        raise ValueError("UNRESOLVED edge")
    margin = w
    for i in range(1, d+1):
        a, c = lo*b**i, hi*b**i
        m = floor(a)
        require(c < m+1, "UNRESOLVED wrap")
        if a >= m+w:
            return None, None
        require(m < a and c < m+w, "UNRESOLVED box")
        margin = min(margin, a-m, m+w-c)
    return "box", margin


def search(key, j, reference):
    d, w = 2**j-1, F(1, j)
    g = (256*j-1).bit_length()
    guard = F(1, 1 << g)
    counts = [0]*6
    peak = 0
    for h in range(1, 14):
        p = h*d+g
        dy = independent(key, p+1)
        check_interval(dy, p+1, reference)
        z = F(floor(dy[0]*(1 << (p+1))), 1 << (p+1))
        interval, n = native(key, 2*p+8)
        check_interval(interval, 2*p+8, reference)
        peak = max(peak, *(v.denominator.bit_length() for v in interval))
        coarse, fine = approximants(interval, h, p)
        short, classes, lifts = shortlist(coarse, h, d, j)
        bases = range((1 << (h-1))+1, (1 << h)+1)
        counts[0] += len(bases)
        counts[1] += classes
        counts[2] += lifts
        counts[3] += len(short)
        generic, guided = [], []
        for b in bases:
            hit, cost = dyadic_test(b, z, d, w, guard)
            counts[4] += cost
            if hit:
                generic.append((b, hit))
        for b in short:
            hit, cost = residue_test(b, fine, d, w, guard)
            counts[5] += cost
            if hit:
                guided.append((b, hit))
        # Audit skipped candidates separately from the two search costs.
        all_hits = [(b, mode) for b in bases
                    if (mode := residue_test(b, fine, d, w, guard)[0])]
        require(guided == all_hits, "sieve loss")
        require(generic[:1] == guided[:1], "different first guarded hits")
        if guided:
            b, mode = guided[0]
            for box in (reference, interval, dy):
                actual, margin = direct(box, b, d, w)
                require(actual == mode and margin > 0, "false hit")
            require(all(direct(reference, a, d, w)[0] is None for a in range(2, b)),
                    "earlier unguarded hit")
            require(radius(interval, fine)*b**d <= guard, "magnification")
            gap = floor(direct(reference, b, d, w)[1]*10**6)
            require(gap > 0, "insufficient separation")
            amplified = -floor(-radius(interval, fine)*b**d*10**6)
            return (b, mode, h, p, n, peak, *counts, coarse, fine, amplified, gap)
    raise ValueError("UNRESOLVED block cap")


def star(interval, b):
    pts = []
    for i in range(8):
        a, c = (v*b**i for v in interval)
        require(floor(a) == floor(c), "UNRESOLVED star wrap")
        pts.append((a % 1, c % 1))
    pts.sort()
    require(all(p[1] < q[0] for p, q in zip(pts, pts[1:])), "UNRESOLVED ranks")
    lower = max(max(F(i+1, 8)-c, a-F(i, 8)) for i, (a, c) in enumerate(pts))
    upper = max(max(F(i+1, 8)-a, c-F(i, 8)) for i, (a, c) in enumerate(pts))
    return lower, upper


def rejected(test, reason):
    try:
        test()
    except ValueError as exc:
        require(str(exc) == reason, "unexpected rejection")
        return
    raise ValueError("accepted corruption")


def validate(interval, z, b):
    require(radius(interval, z)*b**7 <= F(1, 1024), "magnification")
    require(residue_test(b, z, 7, F(1, 3), F(1, 1024))[0] == "box", "residue")


def failure(low, high, tolerance):
    if low > tolerance:
        return True
    require(high <= tolerance, "UNRESOLVED threshold")
    return False


def controls(key, other, refs, record):
    b, p = record[0], record[3]
    coarse, fine = record[-4:-2]
    ref = refs[key]
    source, _ = native(key, 2*p+8)
    validate(source, fine, b)
    validate(ref, fine, b)
    require(min(abs(v-coarse) for v in ref)*b**7 > 1 and not ref[0] <= coarse <= ref[1],
            "coarse scale")
    miss, step = residue_test(b, coarse, 7, F(1, 3), F(1, 1024))
    require(miss is None, "expected coarse miss")
    # Retain four base-b digits, then prescribe four different digits.
    prefix = floor(ref[0]*b**4)
    require(prefix == floor(ref[1]*b**4), "UNRESOLVED prefix")
    y = F(prefix, b**4) + sum(F(k*b//10, b**i) for i, k in enumerate((9, 8, 7, 6), 5))
    require(all(floor(v*2**32) == floor(y*2**32) for v in ref), "prefix mismatch")
    good = min(star(interval, b)[0] for interval in (source, ref))
    wrong = star(refs[other], b)[1]
    matched = star((y, y), b)[1]
    require(failure(good, 1, F(1, 2)) and not failure(0, max(wrong, matched), F(1, 2)),
            "star verdict")
    rejected(lambda: check_interval(source[::-1], 2*p+8, ref), "width")
    rejected(lambda: check_interval(source, 2*p+8, refs[other]), "source mismatch")
    rejected(lambda: validate(source, coarse, b), "magnification")
    rejected(lambda: validate(source, fine, b+1), "residue")
    return (key, floor(1000*good), other, -floor(-1000*wrong), -floor(-1000*matched), step)


def main():
    refs = {k: independent(k, 240) for k in KEYS}
    for ref in refs.values():
        check_interval(ref, 240, ref)
    lines = ["j key b mode h P n denBits scanned classes lifts listed dySteps cfSteps coarse fine errPPM gapPPM"]
    order = []
    final = {}
    for j in (2, 3):
        for key in KEYS:
            row = search(key, j, refs[key])
            lines.append(" ".join(map(str, (j, key, *row))))
            b = row[0]
            require(b not in order, "unexpected fixture collision")
            order.append(b)
            final[key] = row
        order.append(next(i for i in range(2, len(order)+3) if i not in order))
    require(len(order) == len(set(order)) == 12 and {2, 3} <= set(order), "schedule")
    lines.append("order " + " ".join(map(str, order)))
    lines.append("key starLower wrongKey wrongUpper matchedUpper coarseMissAt (star units 1/1000)")
    for key, other in zip(KEYS, KEYS[1:]+KEYS[:1]):
        lines.append(" ".join(map(str, controls(key, other, refs, final[key]))))
    require(direct((F(1), F(1)), 2, 3, F(1, 2))[0] == "edge", "zero")
    require(direct((F(127, 128),)*2, 2, 3, F(1, 2))[0] == "edge", "negative")
    require(residue_test(2, F(1, 16), 3, F(1, 2), 0)[0] is None, "equality")
    require(not failure(F(1, 2), F(1, 2), F(1, 2)), "strict threshold")
    rejected(lambda: failure(F(1, 4), F(3, 4), F(1, 2)), "UNRESOLVED threshold")
    lines.append("rejected per key: reversed endpoints, wrong source, coarse substitution, base+1")
    lines.append("zero, negative side, strict equality: OK")
    data = ("\n".join(lines)+"\n").encode("ascii")
    if len(sys.argv) != 1:
        require(len(sys.argv) == 3 and sys.argv[1] == "--check", "arguments")
        with open(sys.argv[2], "rb") as stream:
            require(data == stream.read(), "transcript mismatch")
    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    main()
