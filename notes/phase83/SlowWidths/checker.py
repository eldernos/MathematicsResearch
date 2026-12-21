"""Finite arithmetic tests only. All checks remain active with python -O."""

from fractions import Fraction as F
from itertools import combinations, permutations
from math import isqrt


def check(condition, label):
    if not condition:
        raise ValueError(label)


def scaling():
    # For t = 2^a bracket log(t) using log(2) = 2 atanh(1/3).
    # The positive omitted series is bounded by its geometric majorant.
    m = 80
    lo = sum(F(2, (2*i+1)*3**(2*i+1)) for i in range(m))
    hi = lo + F(9, 4*3**(2*m+1))
    check(F(2, 3) < lo < hi < 1, "log bracket")
    for a in (16, 36, 64, 100):
        t = 2**a
        for c in (1, 3):
            # K = floor(c t sqrt(log t)), w = floor(K/3).
            def width_square(log2):
                return (c*t)**2 * a * log2
            K = isqrt(int(width_square(lo)))
            check(K*K <= width_square(lo) < width_square(hi) < (K+1)**2,
                  "exact floor")
            w = K//3
            check(3*w <= K < 3*w+3 and t < K < t*t, "width factor")
            # For entropy N/t, K/t grows but K/(t log K) <= c/sqrt(log t).
            check(F(K, t)**2 > F(c*c*a, 2), "S cost")
            check(F(K, t)**2 <= c*c*a*lo, "S prime cost")
            endpoint = int(t*a*lo)
            check(endpoint == int(t*a*hi) and t < endpoint < t*t,
                  "endpoint floor")
            check(F(endpoint, t) > 2*a*hi/3, "endpoint ratio > 1/3")
    # Model log t by z^q. Compare normalized powers at z and 2z.
    for theta in (F(1, 4), F(1, 2), F(7, 8), F(1), F(5, 4)):
        p, q = theta.numerator, theta.denominator
        ratios = [F(z**p, z**q) for z in (3, 6)]
        check(ratios[1]/ratios[0] == F(2)**(p-q), "log power")
        check((ratios[1] < ratios[0]) == (theta < 1), "log power threshold")
    print("widths: 8 exact floors, both normalizations, S and endpoint controls")


def cuts_and_taylor():
    # Small physical shell for exact powers. The asymptotic frequency cap
    # is checked separately. Earlier shells can have width one, label 0.
    r, K, H = 7, 9, 2
    N, w = 3**r, K//3
    E = 3*N - 2*(N % w)
    for b in (2, 3, 10, 27):
        n, power = 0, 1
        while power < 3**(N+r+2*K+2):
            n += 1
            power *= b
        B = N+2*K+1
        cuts = []
        for i in range(10*K):
            while 3**(B+2+r) <= power:
                B += 2
            l, u = B-2*K, B+K
            check(3**(B+r) <= power < 3**(B+r+2), "floor")
            check(N <= l < u < E and power < 3**(3*N), "safe")
            start = N + 2*w*((l+1-N+2*w-1)//(2*w))
            J = tuple(range(start, start+2*w, 2))
            check(l < J[0] <= J[-1] < B, "fresh block")
            cuts.append((l, u, J, power))
            power *= b
        check(cuts[K-1][1] <= cuts[9*K][0], "last upper to next lower")
        for p in range(0, 10*K, K):
            for a, k in combinations(range(p, p+K), 2):
                l, u, J, bn = cuts[a]
                lk, uk, _, bk = cuts[k]
                check(cuts[p][0] <= l <= lk and J[-1] <= u <= uk, "two tops")
                check(bk == bn*b**(k-a), "lag multiplier")
        l, u, J, bn = cuts[0]
        lk, uk, _, bk = cuts[K-1]
        if b == 3:
            check(J[0] <= lk < J[-1], "later lower straddles block")
        if b > 3:
            check(J[-1] <= lk, "later lower includes block")
        intercepts = set()
        for perm in permutations((1, 0, 2)):
            def column(slot):
                if slot in J:
                    return perm[J.index(slot)]
                return (1 + (slot-N)//2) % w
            def increment(left, right):
                return sum((F(2*column(s), s*3**s)
                            for s in range(N, right+1, 2) if s > left), F())
            A = increment(N-1, l)  # L_n - R
            intercepts.add(increment(N-1, lk))
            common = sum(F(2*column(s), s*3**s) for s in J)
            errors = []
            for top, scale in ((u, bn), (uk, bk)):
                D = increment(l, top)
                check(D == common + sum(F(2*column(s), s*3**s)
                                        for s in range(l+1, top+1, 2) if s not in J),
                      "split after common cut")
                # Square f. R disappears after subtracting 2R D.
                error = (A+D)**2 - A*A
                check(error == 2*A*D+D*D, "square remainder")
                check(A+D <= F(3*H, N*3**N) and bn*D <= 9*H*9**K, "tails")
                errors.append(scale*error)
            bound = F(27*2*H*H*9**K, N*3**N)
            check(errors[0] <= bound and errors[1] <= b**(K-1)*bound,
                  "later Taylor factor")
            check(abs(errors[0]-errors[1]) <= (1+b**(K-1))*bound, "pair")
            if b == 27:
                check(errors[1] > bound, "dropping later multiplier must fail")
        if b >= 3:
            check(len(intercepts) == 6, "later intercept is not constant")
    print("cuts: 1440 pairs in 4 bases, 24 square permutations, later-cut controls")


def frequencies():
    # A shell-constant nonintegral projection, both signs, all lags.
    K, r, h, B, G, eta = 12, 150, -5, 3, 2, F(1, 3)
    for b in (2, 3, 10, 27):
        check((2*abs(h)*B*G*b**K*9**K)**2 <= 3**r, "uniform cap")
        for gap in (eta/4, -eta/4, F(2*B*G)):
            for j in range(1, K):
                xi = h*(1-b**j)*gap
                check(abs(xi) >= abs(h)*eta/4 and (xi*9**K)**2 <= 3**r,
                      "real frequency")
    check((abs(h)*(27**(K-1)-1)*9**K)**2 > 3**(4*K), "linear cap fails")
    print("frequencies: 132 signed lag tests, linear-width cap failure")


def moments():
    # Toy unit phases, b=3, turns t/4, t in {0,1,2,3}. Reuse one
    # uniform exceptional position throughout a chunk. Work in Z[i].
    K, w = 18, 6
    roots = ((1, 0), (0, 1), (-1, 0), (0, -1))
    turns = (0, 1, 2, 3, 0, 1)

    def norm2(exponents):
        points = [roots[t % 4] for t in exponents]
        return sum(sum(axis)**2 for axis in zip(*points))

    direct = F(sum(norm2(t*3**n for n in range(K)) for t in turns), w*K*K)
    lag_sum = 0
    for j in range(1, K):
        for n in range(K-j):
            phases = [t*3**n*(1-3**j) for t in turns]
            mu2 = F(norm2(phases), w*w)
            check(mu2 == int(j % 2 == 0), "lag modulus squared")
            lag_sum += mu2  # here the means themselves are 0 or 1
            for s in (3, w):
                samples = [F(norm2(S), s*s) for S in combinations(phases, s)]
                formula = mu2 + F(w-s, s*(w-1))*(1-mu2)
                check(sum(samples)/len(samples) == formula, "subset average")
                if j == 1 and s == 3:
                    check(max(samples) > formula, "bad fixed subset")
    check(direct == F(K+2*lag_sum, K*K) == F(1, 2), "lag exchange")
    check(direct > F(K+lag_sum, K*K), "missing conjugate")
    # Prefix triangle bound, including an unfinished full chunk.
    path = [1]*K + [1, -1]*(K//2) + [1]*(K-1)
    total = sum(abs(sum(path[i:i+K])) for i in range(0, 2*K, K))
    check(max(abs(sum(path[:i])) for i in range(len(path)+1)) == total+K-1,
          "partial chunk charge")
    print("moments: 153 lag pairs, subset identities, second moment 1/2, prefix equality")


def thresholds():
    rate, tilt = F(1, 8), F(1, 32)
    check(rate/2-tilt == F(1, 32) and 9/tilt == 288, "Markov exponent")
    eps = F(1, 4)
    for m in (1, 2, 4, 8, 16):
        # K = 2^(32m), N/K replaced by one unit. Model shell constants 1.
        K = 2**(32*m)
        V, root, exp_lambda = F(1, 2**(4*m)), F(1, 2**(2*m)), 2**m
        check(root**2 == V and V**8*K == 1, "Cauchy rate")
        check((exp_lambda*root)**32*K == 1, "moment correction")
        check((exp_lambda**3*root) > 1, "overlarge tilt")
        # 2/3 < log 2 < 1. Compare eps log K/288 with correction,
        # allowing a further equal charge for entropy.
        check((eps*32*m*F(2, 3)/288 > 2*exp_lambda*root) == (m >= 8),
              "sufficient margin")
        # Concrete union budget, d=2, H=1, log net size <= N/K * root.
        # log(9) < 3, log(3) < 2. N=3^(K^2) >= K^3.
        if m >= 8:
            normalized_cost = F(3+4*(K//3), K*K) + root + exp_lambda*root
            check(normalized_cost < eps*32*m*F(2, 3)/576, "half exponent left")
    print("tilt: 1/32, denominator 288, exact margin and oversized-tilt controls")


if __name__ == "__main__":
    scaling()
    cuts_and_taylor()
    frequencies()
    moments()
    thresholds()
