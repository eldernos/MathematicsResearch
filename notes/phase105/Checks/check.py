"""Small exact controls. No sample is evidence of an asymptotic law."""
from fractions import Fraction as F
from itertools import product
from math import prod


def require(ok, why):
    if not ok:
        raise ValueError(why)


def controls():
    # Three coordinate cells, lower endpoints in units of 1/32.
    for a, b, c in product(range(32), repeat=3):
        s = (a+b+c) % 32
        safe = 4 <= s and s+3 <= 28
        lifts = [(a+b+c+j) % 32 for j in range(3)]
        require(safe == all(4 <= j < 28 for j in lifts), "grid lift")
        require(not any(8 <= j < 24 for j in lifts) or safe, "change coverage")
    print("32768 triples: simultaneous grid and transition containment")

    for n in range(1, 10):
        for d in range(2**(n+1)):
            x = F(d, 2**(n+1))
            y = [2**j*x % 1 for j in range(n)]
            bits = f"{d:0{n+1}b}"[:n]
            v = sum(i != j for i, j in zip(bits, bits[1:]))
            require(v == sum(F(1,4) <= t < F(3,4) for t in y[:-1]), "lookahead")
            mass = sum(min(t, 1-t) for t in y)
            require(F(v,4) <= mass <= v+1, "unfinished run")
    require(F(1,4) > 0 and F(1,4) < F(1,2), "last run at N=1")
    print("prefixes through 9 bits: half-open transitions and clipped final run")

    # Tail after four vs complement of pair two. A diagonal mode at x=0
    # is exactly 1 even with nonzero signed coordinates.
    a, b, u, v = F(1,3), F(1,5), F(1,7), -F(1,11)
    tail = -(a+b+u+v)
    w = -u-v
    require((tail-w) % 1 != 0 and (u+v+w) % 1 == 0, "wrong remainder or diagonal")
    # Alternating growing blocks of disjoint hits, always one hit per time.
    counts = [0, 0]
    for j in range(6):
        counts[j % 2] += 2**(2**j)
        require(F(sum(counts), 2*sum(counts)) == F(1,2), "averaged event")
        if j >= 4:
            require(100*min(counts) < sum(counts), "single split selected")
    print("tail, lost diagonal at zero total and single-split selection distinguished")

    # Finite slices of a triangular array, first K per fixed horizon and vice versa.
    def mean(n, k):
        return F(sum(i > j for i in range(k) for j in range(n)), n*k)
    require(mean(4, 128) > F(9,10) and mean(128, 4) < F(1,10), "order")
    for h in (2, 4, 16, 32):
        require(all(abs(F(z,h)-1) >= F(1,h) for z in range(1,2*h) if z != h),
                "height restriction")
    print("opposite finite averages and denominator spacing checked")

    # The highest actual time, not its position after a delay.
    r, j, base = 5, 2, 11
    h = base**(r+j) - base**(r+1)
    require(h >= base**(r+j-1) > base**j, "unshifted frequency")
    require(F(1,4) == (1-2*F(2,5))/(2-3*F(2,5)), "one-quarter boundary")
    # The sufficient coefficient has to precede every positive slack.
    payments = []
    wrong = []
    # In units of D_beta, test R = 1 and c / (5^beta D_beta) = 8.
    for rho in (F(1,2), F(1,10), F(1,1000)):
        t = 4+rho/8
        require(t*t/8+t*rho/128 <= 2+rho/2, "score cap")
        payments.append(8)
        wrong.append(8/rho)
    require(len(set(payments)) == 1 and len(set(wrong)) > 1, "slack-dependent coefficient")
    require(prod([-2, -2]) > prod([0, 0]), "signed lower products")
    print("actual frequency, boundary, score, slack order and signed labels checked")


if __name__ == "__main__":
    controls()
