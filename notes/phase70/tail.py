"""Tail certificate for the fourth-divisor parity law. Python 3.11+."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'phase69'))
from fourth import Q, product, piece, ensure

def moment():
    v = 1
    for p in range(2, 101):
        if any(p % d == 0 for d in range(2, p)):
            continue
        x = F(1,p)
        # The v>=40 crude series has term ratios <= (44/41)/p.
        tail = comb(43,3) * x**40 / (1 - F(44,41)*x)
        v *= (1-x)*(sum(piece(i,False)[0]*x**i for i in range(40)) + tail)
    # p>100: E u <= (1-x)^-3 - 3x(1-x) <= 1 + 10 x^2
    x = F(1,100)
    ensure((1-x)**-3 - 3*x*(1-x) < 1 + 10*x*x,'remainder')
    upper = v/(1-F(10,100))
    ensure(upper < 12,'moment')
    print('mean mark <', -(-upper*10**7//1), 'in units 1e-7')

def signed_coefficient(k,n,shift=0):
    # The coefficient of the first-order term in Z_0-Z_1. Only marks
    # with an actual one at the queried bit enter each side.
    law=product(1200,700,k)
    d=0
    for i in range(1,n+1):
        j=(i+shift)%2
        d+=sum(v-w for u,(v,w) in enumerate(zip(law[1-j],law[j])) if (u>>(i-1))&1)
    f=Q-sum(map(sum,law))
    ensure(0<=f<Q,'deficit')
    # Each discarded outcome has at most n net signed bits.
    lower = F(2*((-1)**k*d-n*f),Q)
    return lower

def main():
    moment()
    n=12
    for k in [2,1]:
        c=signed_coefficient(k,n)
        print('sheet', k, 'directed slope >',c*10**7//1,'in units 1e-7')
        ensure(c>F(47,100),'sign')
        ensure(signed_coefficient(k,n,1)<0,'negative phase test')
    k=256
    # exp(12*12/k) < 1/(1-144/k) < 3.
    ensure(F(1,1-F(144,k))<3,'exponential')
    gap=F(47,100)*(1-F(n,k))-F(n*n,2*k)-F(48*3,2**(n-1))
    ensure(gap>F(1,20),'all k tail')
    print('scaled gap >', gap, '> 1/20; PASS')

if __name__ == '__main__':
    main()
