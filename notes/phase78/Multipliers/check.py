"""Finite regression cases only. All inputs are below."""
from itertools import product


def close_centers(t, d, M, D):
    for q in range(1, M + 1):
        a, r = divmod(t*q, d)
        if D*min(r, d-r) < d:
            yield q, a + int(2*r > d)


def separation():
    pairs = cuts = 0
    for b, M in product(range(2, 6), range(1, 8)):
        D = (b+1)*M
        B = 1
        while B <= D:
            B *= b
        assert B//b < D < B
        for d in range(1, 81):
            for t in range(-d, d+1):
                first = list(close_centers(t, d, M, D))
                for (q, a), (r, c) in product(first, close_centers(b*t, d, M, D)):
                    assert b*a*r == c*q
                    assert q*(b*t*r-c*d) == b*r*(t*q-a*d)
                    pairs += 1
                if first:
                    continue
                cuts += 1
                points = [(m*t) % d for m in range(10**15+3, 10**15+3+M)]
                assert len({B*u//d for u in points}) == M
                for i, u in enumerate(points):
                    for j, v in enumerate(points[:i]):
                        gap = min(abs(u-v), d-abs(u-v))
                        assert gap*D >= d and gap == min((t*(i-j)) % d, (t*(j-i)) % d)
    # Closed bad neighborhoods would permit a jump at 1/3 in binary.
    assert not list(close_centers(1, 3, 1, 3))
    assert 3*abs(1-0) == 3*abs(2-3) == 3
    print("successor pairs", pairs, "separated cuts", cuts)


def strings():
    assert sum("01" not in format(m, "08b") for m in range(256)) == 9
    assert "01" not in "11" and "01" in "001100"
    assert sum("111" not in format(m, "02b") for m in range(4)) == 4
    assert [i for i in range(3) if "1111".startswith("11", i)] == [0, 1, 2]
    cases = 0
    for b, h in product(range(3, 6), range(1, 6)):
        counts = [0]*b
        for m in range(1, b**h):
            digits = [m//b**i % b for i in reversed(range(h))]
            # Two copies ending at positions 6 and 24, extracted by long division.
            rem = m*(b**18+1)
            out = []
            for _ in range(24):
                digit, rem = divmod(b*rem, b**24)
                out.append(digit)
            assert out == [0]*(6-h)+digits+[0]*(18-h)+digits
            assert b**24-1-m*(b**18+1) == sum(
                (b-1-v)*b**i for i, v in enumerate(reversed(out)))
            for a in range(1, b):
                counts[a] += a not in out
            counts[0] += all(b-1-v != 0 for v in out)
            cases += 1
        assert counts == [(b-1)**h-1]*b
    print("finite copy tests", cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    separation()
    strings()
