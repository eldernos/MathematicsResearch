"""Finite witnesses for the initialized natural reciprocal sum. Standard library only."""

from fractions import Fraction as F
from hashlib import sha256
from math import isqrt


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def primes(stop):
    """Segmented sieve of [2,stop), ascending."""
    root = isqrt(stop - 1)
    small = [p for p in range(2, root + 1)
             if all(p % d for d in range(2, isqrt(p) + 1))]
    width = 1 << 15
    for start in range(2, stop, width):
        end = min(start + width, stop)
        live = bytearray(b"\1") * (end - start)
        for p in small:
            if p * p >= end:
                break
            first = max(p * p, (start + p - 1) // p * p)
            if first < end:
                live[first - start::p] = bytes(1 + (end - 1 - first) // p)
        for i, flag in enumerate(live):
            if flag:
                yield start + i


def slots(b, stop):
    k, B, S = 1, b, 0
    for p in primes(stop):
        while p >= B:
            k += 1
            B *= b
        yield p, k, S
        S += k


def inside(arc, window):
    a, c = arc
    lo, hi = window
    if lo < a <= c < hi:
        return True
    check(c <= lo or a >= hi, ("unresolved comparison", arc, window))
    return False


def circular(total, rounded, scale):
    """Closed outer lift. Split if the right endpoint reaches the cut."""
    check(0 <= rounded < scale, "insufficient precision")
    a = F(total % scale, scale)
    c = a + F(rounded, scale)
    return [(a, c)] if c < 1 else [(a, F(1)), (F(0), c - 1)]


def locate(arc, d=10):
    """Certify floor(10**d * x) on a whole interval."""
    a, c = arc
    n = a * 10**d // 1
    check(n == c * 10**d // 1, ("digit ambiguity", arc))
    return n


def windows(b, k, triple):
    B = b**k
    x, y, z = [F(B // b, p) for p in triple]
    g = x - y
    coarse = g - F(2, B**2), g + F(2, B)
    center = g + (y - z) / B + z / B**2
    width = F(B - 1, B**3)
    sharp = center - width, center - width / b
    check(0 < coarse[0] < sharp[0] < sharp[1] < coarse[1] < 1, triple)
    return coarse, sharp


def increment(b, k, target):
    """Stream the residue for Delta directly, rounding once per nonzero residue."""
    B, scale = b**k, 10**32
    stream = slots(b, B)
    total = rounded = count = 0
    for p, m, s in stream:
        check(s <= target, "target not a slot start")
        e = target - s + m - 1
        r = ((B - 1) * pow(b, e, p) if s < target else B * b**(k - 1)) % p
        count += 1
        q, rem = divmod(scale * r, p)
        total += q
        rounded += int(rem != 0)
        if s == target:
            check(m == k and B > 2*b, target)
            arcs = circular(total, rounded, scale)
            check(len(arcs) == 1, ("ambiguous wrap", target))
            return p, stream, arcs[0], count, rounded
    raise ValueError("missing target")


def witness(b, k, target):
    p, stream, arc, count, rounded = increment(b, k, target)
    triple = p, next(stream)[0], next(stream)[0]
    tests = tuple(inside(arc, window) for window in windows(b, k, triple))
    return triple, arc, count, rounded, tests


def boundary(b, k, target):
    p, stream, arc, _, _ = increment(b, k, target)
    q = next(stream)[0]
    check(next(stream, None) is None, "not last pair")
    B = b**k
    top = F(B//b, p) - F(B-1, B)*F(B//b, q)
    w = F(B-1, B**2)
    window = top-w, top-w/b
    # D is in (-1,1), so Delta can only lift to Delta or Delta-1.
    for n in (0, 1):
        check(not inside(tuple(x-n for x in arc), window), "boundary survivor")
    print(f"last pair S={target} ({p}, {q}) floor(10^10 delta)={locate(arc)} both lifts fail")


def exact(b, K):
    """Independent trial division, direct prefix and forward phase at small lengths."""
    V = phase = F(0)
    S = 0
    records = {}
    for p in range(2, b**K):
        if any(p % d == 0 for d in range(2, p)):
            continue
        k = 1
        while p >= b**k:
            k += 1
        A = F(b**(k - 1), p)
        V += A / b**S
        new = (b**k * (phase + A)) % 1
        check(new == (b**(S+k) * V) % 1, p)
        records[S] = p, (new - phase) % 1
        phase, S = new, S + k
        if (b, p) == (10, 71):
            check(len(records) == 20 and S == 36, "decimal cut")
            n = locate((V, V + F(2, 10**S)), 32)
            check(n == 53556787473329158140799188049858, "decimal prefix")
            print(f"U10 first 32 places from 20 slots: {n}")
    return records


def small_controls():
    check(circular(99, 2, 100) == [(F(99, 100), 1), (0, F(1, 100))], "wrap")
    cases = [(2, 7), (3, 4), (5, 3), (6, 2), (9, 2), (10, 3)]
    references = {}
    for b, K in cases:
        data = exact(b, K)
        references[b] = data
        check([(s, p) for p, k, s in slots(b, b**K)] ==
              [(s, p) for s, (p, d) in data.items()], "sieve or indexing")
        S = checked = 0
        sizes = []
        for k in range(1, K+1):
            size = sum(b**(k-1) <= p < b**k for p, d in data.values())
            sizes.append(size)
            if b**k > 2*b:
                for i in range(size - 2):
                    s = S + k*i
                    triple, (a, c), _, _, tests = witness(b, k, s)
                    check(triple == tuple(data[s+k*j][0] for j in range(3)), s)
                    check(a <= data[s][1] <= c, ("exact", b, k, s))
                    checked += 1
            S += k * size
        if b == 2:
            check(sizes[:4] == [0, 2, 2, 2], "short classes")
        if b == 5:
            check(S - 3*K == 70 and witness(5, K, 70)[4] == (True, False),
                  "last triple needs sharper test")
            print("b=5 k=3 S=70 (107, 109, 113) last triple coarse passes, sharp fails")
        print(f"b={b} class sizes={sizes} exact triples={checked}")
    for b, k, s in [(2, 7, 106), (6, 2, 9), (9, 2, 4)]:
        triple, arc, _, _, tests = witness(b, k, s)
        d, e = [references[b][u][1] for u in (s, s+k)]
        check(tests == (True, False) and d + e < 1, (b, k, s))
        print(f"b={b} k={k} S={s} {triple} coarse passes, sharp fails,"
              f" floors x10^10 delta={locate(arc)} two-step={locate((d+e, d+e))}")


def synthetic():
    """Prescribed rational prefix, genuine local slots, rational free continuation."""
    S = 4
    for h, block, L in [(1, 0, S), (2, 12, S), (2, 12, S+1), (3, 123, S)]:
        ps = [983, 991, 997, 1009] if h == 3 else [11, 13, 17, 19]
        U = F(3, 10**S) + (1 + F(block, 10**h - 1)) / 10**L

        def shift(n):
            return (10**n * U) % 1

        check(shift(L+h) == shift(L) and shift(L-1+h) != shift(L-1), L)
        check(all(shift(L+r) != shift(L) for r in range(1, h)), h)
        k = len(str(ps[0]))
        B = 10**k
        tail = F(1, 2)
        for p in reversed(ps):
            m = len(str(p))
            tail = F(10**(m-1), p) + tail / 10**m
        V = U - tail / 10**S
        check(V > 0, "positive prefix")
        phase = (10**S * V) % 1
        ds = []
        for i, p in enumerate(ps[:2]):
            new = (B * (phase + F(B // 10, p))) % 1
            d = (new - phase) % 1
            ds.append(d)
            phase = new
            if h == 3 and i == 1:
                continue  # last pair
            coarse, sharp = windows(10, k, ps[i:i+3])
            for w in (coarse, sharp):
                check(inside((d, d), w) == (S+i*k >= L), ("straddle", h, i, L))
        if h == 3:
            check(sum(ds) > 1 and ds[1] > F(99, 100), "last pair wrap")
        elif L == S:
            check(0 < sum(ds) < 1, "travel")
            # Change the suffix after the four local slots, retaining every tested phase.
            changed = U + F(1, 10**(S+4*k+2))
            check(((B-1)*10**S*changed) % 1 != 0, "false converse")
        print(f"synthetic h={h} L={L} increments={ds[0]},{ds[1]}")


def decimal():
    sizes = [0]*8
    for p, k, s in slots(10, 10**7):
        sizes[k] += 1
    check(sum(sizes) == 664579, "decimal sieve size")
    S = sizes[1]
    print("decimal k position S triple terms rounded floor(10^10 delta), both tests fail")
    for k, expected in enumerate([4, 46, 475, 4719, 46534, 459970], 2):
        check(S == expected, k)
        last = sizes[k] - 3
        arcs = {}
        for name, i in [("first", 0), ("second", 1), ("middle", last//2),
                        ("penultimate", last-1), ("last", last)]:
            s = S + k*i
            triple, arc, count, rounded, tests = witness(10, k, s)
            check(tests == (False, False) and count == sum(sizes[:k])+i+1, s)
            arcs[i] = arc
            print(k, name, s, triple, count, rounded, locate(arc))
        for i in (0, last-1):
            a, c = [x+y for x, y in zip(arcs[i], arcs[i+1])]
            check(c < 1 or a > 1, ("turn undecided", k))
            print(f"k={k} pair at S={S+k*i} floor(10^10 travel)={locate((a,c))}"
                  f" turn={a>1}")
        S += k*sizes[k]
        boundary(10, k, S-2*k)
    return S


def suffix(S):
    """Directly test every candidate period against one certified shifted word."""
    H, length, digits = 4096, 4128, 4144
    scale = 10**digits
    total = rounded = count = 0
    for p, k, s in slots(10, 10020000):
        e = S - s + k - 1
        if e >= 0:
            q, r = divmod(scale * pow(10, e, p), p)
        else:
            check(digits + e >= 0, "future precision")
            q, r = divmod(10**(digits + e), p)
        count += 1
        total += q
        rounded += int(r != 0)
        if s+k >= S+digits:
            break
    check(s+k == S+digits, "missing suffix")
    # Omitted tail after the final slot contributes strictly less than 2 units.
    arcs = circular(total, rounded+2, scale)
    check(len(arcs) == 1, "suffix wrap")
    word = str(locate(arcs[0], length)).zfill(length)
    check(len(word) == length, "word length")
    # The final 32 places must repeat h places earlier.
    check(word.find(word[-32:]) == H, "possible period")
    check(all(word[-5:] != word[-5-h:-h] for h in range(1, H+1)), "short suffix")
    print(f"decimal S={S} terms={count} rounded={rounded} places={length}"
          f" sha256={sha256(word.encode('ascii')).hexdigest()}")
    print(f"last 32={word[-32:]} unique, excluded 1<=h<={H}, 0<=L<={S+H}-h")
    print(f"last 5={word[-5:]} unmatched for shifts 1..{H}, excluded 0<=L<={S+length-5}-h")


if __name__ == "__main__":
    small_controls()
    synthetic()
    suffix(decimal())
