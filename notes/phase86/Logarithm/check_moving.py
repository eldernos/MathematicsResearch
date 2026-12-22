"""Finite controls for the moving threshold. Only integer and rational operations."""
from fractions import Fraction as Q
from math import prod


def check(condition):
    if not condition:
        raise ArithmeticError("moving threshold control failed")


def h(b, depth):
    if depth == 0:
        return Q(b, b + 1)
    return 1 - Q(1, 2*b) + Q(b-1, b*(b+1)) * (h(b*b, depth-1) - Q(1, 2))


for b in range(2, 13):
    prefix = 1
    for r in range(8):
        x = Q(1, b**(2**r))
        check(2*h(b, r)-1 == (b-1)*(1-prefix/(1+x)))
        check(h(b, r) < h(b, r+1) < 1)
        prefix *= 1-x

check((h(2, 4)-h(2, 3))/2 == Q(45, 16843009))
for i in range(10):
    u = 2**i
    d = prod(2**(2**j)+1 for j in range(i+1))
    check(d == 2**(2*u)-1)
    for z in (Q(0), Q(2**u, 2**u+1)):
        for j in reversed(range(i)):
            b = 2**(2**j)
            z = (b-(b-1)*z)/(b+1)
        check((d*z).denominator == 1)
    check(sum(Q(133*2**j, 36**(j+1)) for j in range(i+1)) < 4)

for r in (2, 3, 4):
    c = h(2, r)/2
    orbit = [min(t, 1-t) for n in range(2**r)
             for t in [(c*2**n) % 1]]
    check(max(orbit) == c)
    check(min((3*c) % 1, 1-(3*c) % 1) == 3*c-1)
    print(r, c, 3*c-1, len(orbit))
print("88 product comparisons, 10 denominator levels, 3 boundary cycles")
