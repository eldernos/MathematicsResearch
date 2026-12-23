"""Finite controls for periodic backgrounds. No floating-point tests."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter


def require(value, message):
    if not value:
        raise ValueError(message)


def flip(j):
    # Determine parity by successive exact division.
    result = 1
    while j % 2 == 0:
        j //= 2
        result ^= 1
    return result


def sample(w, q, i):
    return w[(i-1) % len(w)] ^ (flip(i//q) if i % q == 0 else 0)


def suffix(w, q, s, n):
    return tuple(sample(w, q, s + i) for i in range(1, n+1))


def code(bits):
    return sum(b << i for i, b in enumerate(reversed(bits)))


def tour(r):
    stack = [(0, 0)]
    used = Counter()
    back = []
    while stack:
        u, bit = stack[-1]
        if used[u] == 2:
            stack.pop()
            back.append(bit)
        else:
            a = used[u]
            used[u] += 1
            stack.append(((2*u+a) % (1 << (r-1)), a))
    return tuple(reversed(back[:-1]))


def period(s):
    n = (s & -s).bit_length()+1
    bits = bin(n)[3:]
    return bits[:1 << (len(bits).bit_length()-1)]


def main():
    total = 0
    for q in (4, 8):
        for r in range(q.bit_length()):
            for w in product(range(2), repeat=2**r):
                for p in (1, 2, 4, 8):
                    K = p*q
                    for t in range(4):
                        s = (4*t+1)*K
                        a, b = (suffix(w, q, i, K+1) for i in [s, s+K])
                        require([i for i in range(K+1) if a[i] != b[i]] == [K-1],
                                "comparison failed")
                        for edge in (-1, 1):
                            gap = Q(abs(code(a)-code(b)+edge), 1 << (K+1))
                            require(Q(1, 1 << (K+1)) <= gap <= Q(1, 1 << (K-1)),
                                    "tail bound failed")
                        total += 1
    # Removing the period hypothesis can erase the desired mismatch.
    bad = tuple(1 if i == 11 else 0 for i in range(16))
    require(suffix(bad, 4, 4, 5) == suffix(bad, 4, 8, 5), "negative control")
    print("paired suffixes", total, "both tail extremes; period-16 control loses mismatch")
    for r in range(1, 12):
        cycle = tour(r)
        for j in range(1, r+1):
            wrap = cycle + cycle[:j-1]
            words = Counter(code(wrap[i:i+j]) for i in range(2**r))
            require(words == Counter({i: 2**(r-j) for i in range(2**j)}), "cycle")
    print("cyclic word counts verified through order 11")
    for k in (1, 2, 4, 8):
        for w in product("01", repeat=k):
            i = int("1"+"".join(w), 2)-1
            for j in (1, 3, 7):
                require(period(j << (i-1)) == "".join(w), "schedule")
    print("period schedule: three occurrences of every word of length 1, 2, 4, 8")
    for m in range(16, 65536):
        r = m.bit_length()-1
        logh = max(0, r//2-(r-1).bit_length())
        require(r <= m-logh, "period does not divide spacing")
    print("divisibility on shells 16..65535")


if __name__ == "__main__":
    main()
