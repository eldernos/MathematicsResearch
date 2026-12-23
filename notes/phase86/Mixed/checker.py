"""Exact finite controls for the equal-rate proof, with artificial early widths."""
from fractions import Fraction as F
from itertools import product
from math import factorial


def require(condition, message):
    if not condition:
        raise ValueError(message)


def log_floor(q, z):
    k, a = 0, 1
    while q * a <= z:
        k, a = k + 1, q * a
    return k


def cuts(q, b, n, order, N, K, M):
    h = log_floor(q**order.denominator, N**order.numerator)
    B = 2 * ((log_floor(q, b**n) - h) // 2)
    H = K * M
    return B - 2 * H, B, B + H


def blocks():
    # Artificial K makes a tiny shell useful. Check nonintegral clocks too.
    N, K, w = 81, 6, 2
    starts = range(N, 3*N - 2*(N % w), 2*w)
    count = 0
    for q, b in [(2, 2), (2, 3), (5, 2)]:
        for order in [F(1), F(2), F(3), F(1, 2)]:
            for M in (1, 2):
                for n in range(log_floor(b, q**(3*N)) + 1):
                    if not q**N <= b**n < q**(3*N):
                        continue
                    l, B, u = cuts(q, b, n, order, N, K, M)
                    if l < N or u >= 3*N - 2*(N % w):
                        continue
                    count += 1
                    full = [m for m in starts if l < m and m + 2*(w-1) <= B]
                    require(len(full) >= M, "insufficient fresh blocks")
                    require(2*w*(sum(l < m <= u for m in starts)-1) <= 3*K*M,
                            "exposure count")
                    for m in range(l+1, B, 2):
                        i = (B-1-m)//2
                        require((m-1)//2 == B//2-1-i, "residue parity")
    # Actual cube-root schedule, no enumeration of the enormous shell.
    N = 3**216
    h = (N*N).bit_length()-1
    B = 2*N
    l, u = B-72, B+36
    first = N + 4*((l-N)//4+1)
    require(l >= N and u < 3*N-2 and (u-first)//4+1 == 27, "long window")
    print("retained", count, "actual r=216 order=2 M=6 shift", h, "exposed", 27)


def packet(m, s):
    return F(1, m**s) + F(1, 2*(m+1)**s)


def opposition():
    cases = 0
    for r in [4, 12, 32, 96, 216]:
        N = 3**r
        for k in range(6):
            m = 2*N-1-2*k
            a, b = F(1, m), F(1, m+1)
            R = a-b
            require(R == 3*a-2*packet(m, 1), "packet collision")
            require(m*m*R-1 == -b and m*R == b, "wrong Laurent pivot")
            for s in [1, 2, 3]:
                h = (N**s).bit_length()-1
                x = 2*N+h
                for f, c, D in [(packet(m, s), F(3, 2), s),
                                (R if s == 2 else F(1, m**s), F(1), 1)]:
                    error = abs(2**(x-m)*(f-c/x**s))
                    bound = F(2**(x-m), N**(s+1))*(D+abs(c)*s*(x-m))
                    require(error <= bound, "freezing error")
                    cases += 1
    print("freeze comparisons", cases, "opposing pivot 2")


D = 256  # r=4
PI = 4*sum((F((-1)**j, 2*j+1) for j in range(4*D)), F())
DEG = 8
while D * 8**(DEG+1) > factorial(DEG+1):
    DEG += 1


def phase(turns):
    """Integer grid coordinates, using the actual Taylor and flooring rule."""
    z = 2*PI*(turns % 1)
    # Horner evaluation of the real and imaginary components separately.
    a, b = F(0), F(0)
    for k in range(DEG, -1, -1):
        a, b = F(1, factorial(k))-z*b, z*a
    return (a*D)//1, (b*D)//1


def tree():
    # Every slot before 141 carries its prescribed earlier label, with
    # identity permutations from 81 through the full block starting at 137.
    starts = tuple(range(141, 158, 4))
    observations = []
    for n in (163, 167):
        l, _, u = cuts(2, 2, n, F(2), 81, 6, 1)
        s = sum(m <= l for m in starts)
        t = sum(m <= u for m in starts)
        observations.append((n, l, u, s, t))
    require(observations == [(163, 138, 156, 0, 4), (167, 142, 160, 1, 5)],
            "overlap geometry")

    def turns(obs, seq, pattern):
        n, l, u, s, t = obs
        x = y = z = F()
        intercept = F()
        for m in range(1, u+1, 2):
            j = (m-141)//4
            flag = seq[j] if j >= 0 else 0
            label = (flag ^ ((m-81)//2 % 2)) if m >= 81 else 0
            v = pattern[label]
            x += F(v, 2**m) * (F(1, m)-F(1, m+1))
            y += F(1-v, 2**m)*packet(m, 3)
            z += F(v, m*3**m)
            if m == l-1:
                intercept = x+y*y+z
        return 2**n*(x+y*y+z), 2**n*intercept

    leaves = list(product(range(2), repeat=len(starts)))
    patterns = [(0, 1), (1, 0), (1, 1)]
    values = {}
    for oi, obs in enumerate(observations):
        n, l, u, s, t = obs
        for pat in patterns:
            for seq in product(range(2), repeat=t):
                a, c = turns(obs, seq, pat)
                values[oi, pat, seq] = phase(a)
                if pat != (1, 1):
                    # Drop the cubic increment and the faster radix only,
                    # keeping the full head. The normalized turns are exact.
                    inc = sum(F(2**(n-m), m*(m+1)) *
                              pat[seq[(m-141)//4] ^ ((m-81)//2 % 2)
                                  if m >= 141 else 1]
                              for m in range(l+1, u+1, 2))
                    bound = 2**n*(F(6, 2**l*(l+1)**3)+F(1, 2*3**l*(l+1)))
                    require(abs(a-c-inc) <= bound, "head comparison")
                    require(abs(a-inc) > bound, "lost intercept undetected")
            unique = {values[oi, pat, leaf[:t]] for leaf in leaves}
            require((len(unique) == 1) == (pat == (1, 1)), "constant row")

    def mean(rows):
        return tuple(F(sum(col), len(col)) for col in zip(*rows))

    def avg(oi, pat, prefix):
        t = observations[oi][-1]
        return mean([values[oi, pat, prefix[:t]+tail]
                     for tail in product(range(2), repeat=max(0, t-len(prefix)))])

    def local(pat, length, prefix):
        out = [F(), F()]
        for oi in range(length):
            s = observations[oi][-2]
            if len(prefix) <= s:
                continue
            a, c = avg(oi, pat, prefix), avg(oi, pat, prefix[:s])
            out = [v+y-z for v, y, z in zip(out, a, c)]
        return tuple(out)

    # Independent oracle. Group all leaves by lower history, center each
    # leaf using these groups, then average those residuals under each node.
    scores = {}
    compared = 0
    for pat in patterns:
        residuals = {leaf: (0, 0) for leaf in leaves}
        for oi, (_, _, _, s, t) in enumerate(observations):
            for leaf in leaves:
                c = mean([values[oi, pat, other[:t]] for other in leaves
                          if other[:s] == leaf[:s]])
                a = values[oi, pat, leaf[:t]]
                residuals[leaf] = tuple(v+y-z for v, y, z in zip(residuals[leaf], a, c))
            for depth in range(len(starts)+1):
                for prefix in product(range(2), repeat=depth):
                    oracle = mean([residuals[leaf] for leaf in leaves if leaf[:depth] == prefix])
                    test = local(pat, oi+1, prefix)
                    require(oracle == test, "local versus global forecast")
                    if pat == (1, 1):
                        require(test == (0, 0), "constant residual")
                    scores[prefix] = scores.get(prefix, 0) + sum(v*v for v in test)
                    compared += 1
    path = ()
    require(scores[path] == 0, "root score")
    for _ in starts:
        path = min((path+(i,) for i in range(2)), key=lambda p: (scores[p], p))
    print("grid", D, "Taylor degree", DEG, "nodes times components", compared)
    print("minimizers", *path, "final score in grid units", scores[path])


if __name__ == "__main__":
    blocks()
    opposition()
    tree()
