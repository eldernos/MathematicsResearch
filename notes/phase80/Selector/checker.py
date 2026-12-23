"""Finite checks only. Integer cuts and rational group algebra on Q/Z."""
import json
from collections import defaultdict
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

INPUT = json.loads(Path(__file__).with_name("inputs.json").read_text(encoding="utf-8"))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def outward(x, mode):
    with localcontext() as ctx:
        ctx.prec = 50
        ctx.rounding = mode
        value = Decimal(x.numerator) / Decimal(x.denominator)
        result = value.quantize(Decimal("0.00000001"), rounding=mode)
    check(Q(result) <= x if mode == ROUND_FLOOR else Q(result) >= x, "rounding")
    return str(result)


def cuts(r, k, n):
    return n - r - 2*k, n - r + k


def endpoints():
    count = 0
    for r, k in INPUT["shells"]:
        N = 3**r
        check(3 <= k and 4*k <= r, "schedule")
        for n in (N, N+1, 3*N-2, 3*N-1):
            lo, hi = cuts(r, k, n)
            check(N//3 <= lo < hi < 3*N and hi-lo == 3*k, "shell crossing")
            check(cuts(r, k, n-3*k)[1] == lo, "previous cut within same formula")
            check(3**(n-hi+k) <= 2*(hi+1), "tail")
            eta = (n-r-1) % 2
            kept = [n-r-eta-2*i for i in range(k)]
            actual = [m for m in range(lo+1, n-r+1) if m % 2]
            check(kept == actual[::-1] and len(actual) == k, "retained odds")
            if n == N:
                check(max(kept) < N, "first retained")
            if n == 3*N-1:
                check(min(kept) >= N, "last retained")
            # sin^2(pi z) has derivative bounded by pi < 22/7. h = 1.
            err = sum(Q(22, 7)*abs(Q(2*3**(n-m), m)-Q(2*3**(n-m), n))
                      for m in kept)
            check(err <= Q(44*(r+2*k)*9**k, 7*N), "geometric error")
            count += 1
        for offset in (0, 1):
            # One point in every closed cell, also on the shifted mesh.
            first, last = N+offset, 3*N-2+offset
            check((last-first)//2+1 == N and last < 3*N, "mesh ends")
            check((first-r-1) % 2 == (last-r-1) % 2, "mesh parity")
        for start in range(3*k):
            size = (2*N-1-start)//(3*k)+1
            check(3*k*size <= 3*N, "length for concentration")
        print(f"r={r} K={k} first={cuts(r,k,N)} last={cuts(r,k,3*N-1)}")
    print(f"cuts, parity, shell, tail and replacement checked at {count} starts")


def prob(m, N):
    # Rational fixtures with a downward step across the shell boundary.
    return Q(1, 3) if m < N else Q(1, 4)


def phase(n, h, m):
    return Q(-2*h*3**(n-m), m) % 1


def convolution(left, right, sign=1):
    out = defaultdict(Q)
    for a, x in left.items():
        for b, y in right.items():
            out[(a+sign*b) % 1] += x*y
    return dict(out)


def factor(z, p):
    return {0: 1} if z == 0 else {0: 1-p, z: p}


def certify_factor(z, p):
    # Squared modulus as a formal sum of characters, also for z = -z mod 1.
    actual = convolution(factor(z, p), factor(z, p), -1)
    target = defaultdict(Q, {0: 1 - 2*p*(1-p)})
    for sign in (1, -1):
        target[(sign*z) % 1] += p*(1-p)
    check(actual == target, "Bernoulli square")
    d = min(z, 1-z)
    lower, upper = 4*d*d, min(1, (Q(22, 7)*d)**2)
    check(0 <= lower <= upper <= 1 and 2*p*(1-p) >= Q(1, 4), "chord and exponent")
    return lower, upper


def finite_product(r, k, start, h):
    N = 3**r
    old = [3, 5]  # remaining early bits frozen at zero
    histories = 0
    previous = cuts(r, k, start)[0]
    for n in (start, start+3*k):
        lo, hi = cuts(r, k, n)
        check(N <= n < 3*N and previous == lo and max(old) <= lo, "filtration")
        fresh = [m for m in range(lo+1, hi+1) if m % 2]
        factors = {0: 1}
        low = high = Q(0)
        for m in fresh:
            z, p = phase(n, h, m), prob(m, N)
            factors = convolution(factors, factor(z, p))
            a, b = certify_factor(z, p)
            if m <= n-r:
                low += a
                high += b
        check(low > 0 and high <= k, "nontrivial retained sine bounds")
        print(f"n={n} h={h} retained sin^2 sum in "
              f"[{outward(low, ROUND_FLOOR)}, {outward(high, ROUND_CEILING)}]")
        for bits in product((0, 1), repeat=len(old)):
            offset = (Q(h*3**n, 7) + sum(phase(n, h, m)*i for m, i in zip(old, bits))) % 1
            predicted = convolution({offset: 1}, factors)
            observed = defaultdict(Q)
            for new in product((0, 1), repeat=len(fresh)):
                weight, y = Q(1), Q(1, 7)
                for m, i in zip(fresh, new):
                    weight *= prob(m, N) if i else 1-prob(m, N)
                for m, i in zip(old+fresh, bits+new):
                    y -= Q(2*i, m*3**m)
                observed[(h*3**n*y) % 1] += weight
            check(sum(observed.values()) == 1, "conditional mass")
            check(observed == predicted, "conditional mean, centered coefficients zero")
            histories += 1
        previous = hi
        old += fresh
    print(f"two-step conditional laws agree on {histories} histories")


def controls():
    r, k, n = INPUT["short"]
    lo, hi = cuts(r, k, n)
    overlap = cuts(r, k, n-(3*k-1))[1]
    check(lo+1 == overlap <= hi and overlap % 2 == 1, "overlap")
    check(phase(n, 1, overlap) != 0 and all(prob(m, 3**r) < Q(1, 2)
          for m in range(overlap, hi+1, 2)), "nonzero conditional difference")
    N = 3**r
    check(all(Q(3**i, 2*3**(2*N)) % 1 == Q(1, 2)
              for i in range(2*N, 3*N)), "coarse net")
    for r, _ in INPUT["shells"]:
        N = 3**r
        lo, hi = cuts(r, 1, 2*N)
        # Reverse triangle inequality for a bounded window at mean 1/r.
        lower = Q(1)
        for m in range(lo+1, hi+1):
            if m % 2:
                lower *= 1-Q(2, r)
        check(lower >= 1-Q(4, r) > Q(1, 2), "fixed width")
        check(cuts(r, 2*r, 3*N-1)[1] >= 3*N, "oversized window crosses shell")
    print(f"negative controls: overlap m={overlap}, fixed width, coarse net, large width")


def base_shells():
    # Exact floor(log_3 b^n) by integer comparisons, including powers of 3.
    observations = 0
    for r in INPUT["transfers"]:
        N, k = 3**r, r//4
        for b in INPUT["bases"]:
            power, threshold, exponent = 1, 3, 0
            upper = []
            while exponent < 3*N:
                if exponent >= N:
                    B = 2*((exponent-r)//2)
                    lo, hi = B-2*k, B+k
                    center_power = threshold // 3**(exponent+1-B)
                    check(center_power*N <= power < 9*center_power*N, "even center")
                    check(N//3 <= lo < hi < 3*N and B % 2 == 0, "transfer shell")
                    check(list(range(B-1, lo, -2)) ==
                          [m for m in range(B, lo, -1) if m % 2], "transfer odds")
                    check(power <= 18*center_power*(hi+1), "transfer tail")
                    if len(upper) >= 8*k:
                        check(upper[-8*k] <= lo, "nested filtration")
                    upper.append(hi)
                    observations += 1
                power *= b
                while power >= threshold:
                    threshold *= 3
                    exponent += 1
    print(f"other-base cuts and spacing checked at {observations} starts")


if __name__ == "__main__":
    endpoints()
    for case in INPUT["products"]:
        finite_product(*case)
    controls()
    base_shells()
    print("ALL FINITE CHECKS PASSED")
