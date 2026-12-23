"""Exact grid and partial-cut checks for the signed formula."""
from fractions import Fraction as F
from itertools import accumulate


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def length(u):
    return (u-1)*(1 << u)+1


def bins(width, k):
    n = length(width)
    digits = ''.join(bin(a)[2:] for a in range(1, (1 << width)+2))
    require(len(digits) >= n+k-1, 'lookahead')
    mask = (1 << k)-1
    counts = [0]*(mask+1)
    w = int(digits[:k-1] or '0', 2)
    for c in digits[k-1:n+k-1]:
        w = ((w << 1) & mask) + int(c)
        counts[w] += 1
    require(sum(counts) == n, 'count')
    return counts


def takagi(i, q):
    # q times the function on this grid.
    total = 0
    while q > 1:
        j = i % q
        total += min(j, q-j)
        q //= 2
    return total


def residual(counts, u):
    q = len(counts)
    return [q*c-i*length(u)+(1 << u)*takagi(i, q)
            for i, c in enumerate(accumulate(counts, initial=0))]


def signed(t, x):
    a, b = x, t
    value = F(0)
    weight = F(1)
    while a or b:
        value += weight*(-min(a, 1-a) + min(t, max(0, 2*a-1)) - t*a
                         + min(b, x) - b*x)
        weight /= 2
        a = (2*a) % 1
        b = (2*b) % 1
    return value


def check_small():
    tested = 0
    for k in range(2, 6):
        q = 1 << k
        for r in range(k+1, 10):
            L = 1 << (r-1)
            counts = bins(r-1, k)
            delta = residual(counts, r-1)
            digits = ''.join(bin(a)[2:] for a in range(L, 2*L+1))
            for A in range(L):
                t = F(A, L)
                h = [q*c-(length(r-1)+r*A)*i
                     for i, c in enumerate(accumulate(counts, initial=0))]
                for i in range(q+1):
                    z = F(i, q)
                    value = signed(t, z)
                    require(-F(2, 3)*(1+t) <= value <= 0, 'sign')
                    require(abs(h[i]-delta[i]-L*q*value) <= q*(q+3*r+2), 'profile')
                    tested += 1
                for j in range(r*A, r*A+r):
                    counts[int(digits[j:j+k], 2)] += 1
            require(counts == bins(r, k), 'carry')
            require(delta == residual(counts, r), 'complete width')
            corrupt = counts.copy()
            corrupt[0] += 1
            corrupt[-1] -= 1
            require(sum(corrupt) == sum(counts) and residual(corrupt, r) != delta,
                    'same-total corruption')
    print('partial grid comparisons', tested, 'including whole-width carry and corruption controls')


def main():
    check_small()
    k = 16
    q = 1 << k
    # Literal overlapping windows, then a second width via population identity.
    start = bins(k-1, k)
    delta = residual(start, k-1)
    width16 = bins(k, k)
    require(all(b-a == i.bit_count() for i, (a, b) in enumerate(zip(start, width16))),
            'word formula')
    require(delta == residual(width16, k), 'transport')
    W = F(max(delta)-min(delta), q)
    print('grid', q, 'initial starts', length(k-1), 'residual oscillation', W)
    require(W <= 2**40, 'initial margin')
    for u, cap in ((32, 46), (64, 94)):
        r = u+1
        bound = F(2, 3*(r-2)) + (W+2*(q+3*r+2))/((r-2)*2**u) + F(2, q)
        require(bound < F(1, cap), 'cutoff bound')
        if u == 64:
            require(bound+(2**40-W)/((r-2)*2**u) < F(1, cap), 'coarse certificate')
        require(F(3, 4)-F(1, length(u)) > F(1, cap), 'zero prefix')
        print('all later starts', length(u), 'bound', bound, '< 1/'+str(cap))
    require(signed(F(1, 2), F(1, 2)) == F(-1, 2), 'midpoint value')


if __name__ == '__main__':
    main()
