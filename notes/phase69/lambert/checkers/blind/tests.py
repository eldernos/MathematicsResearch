"""Finite exact test oracles, independent of the production parameter choices."""
from itertools import product
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import runpy

api = runpy.run_path(str(Path(__file__).with_name('blind.py')))
B = api['B']
check = api['require']
odd = api['odd']
check([odd(i) for i in (-12,-8,-7,0,1,2,6,12)] == [-3,-1,-7,0,1,1,3,3], 'odd')
check(list(api['primes'](31)) == [3,5,7,11,13,17,19,23,29,31], 'sieve')
for p in (2,3,5,13):
    u = api['geometric'](p,lambda v:v)
    check(all(a==B*(p-1)//p**(v+1) for v,a in u.items()), 'valuation')
    check(B*(p-1)<p**(len(u)+1), 'last valuation')

# Exhaustive signed transition test against a single integer numerator.
# Every sequence has exactly representable weight, so equality is required.
s = {-3:B//8,-1:B//4,0:B//4,1:B//8,2:B//4}
states = range(-3,3)
A = api['matrix'](s,states)
for start in states:
    v = [B*int(c==start) for c in states]
    for m in range(1,6):
        out = [0]*(1<<m)
        carries = [0]*len(states)
        for seq in product(s,repeat=m):
            a,t = start,B
            for j,x in enumerate(seq):
                a += (1<<j)*x
                t = t*s[x]//B
            c,r = divmod(a,1<<m)
            out[r] += t
            carries[c-states.start] += t
        actual = api['grid'](s,states,v,m)
        check(actual == out, 'grid order')
        w = v
        for _ in range(m):
            w = api['step'](A,w)
        check(w==carries, 'carry matrix')
        check(sum(out[:1<<(m-1)]) == sum(t for j,t in enumerate(out) if 2*j<1<<m), 'half-open')
for a in (-12,-10,-9,-8,-7,-6,-5,-4,-3,-2,-1,0,1,2,3,4):
    c,r=divmod(a,4)
    check((r<2) == (F(a,4)-c<F(1,2)), 'signed boundary')
    check((r<2) == ((a//2)%2==0), 'signed parity')

# Exact mark identities and Poisson checks via positive-series bounds for e^x.
for case in api['CASES']:
    u = api['marks'](case,{1:B},729)
    if case in ('plus','squarefree_plus'):
        check(u[0]==B//4, 'zero atom')
    check(all(x==0 or x%2==1 for x in u), 'mark parity')
    for k in (1,2,19):
        x = F(3,2*k) if case in ('plus','squarefree_plus') else F(2,k)
        e = sum(x**j/factorial(j) for j in range(51))
        tail = x**51/factorial(51)/(1-x/52)
        lo,hi = api['parity'](case,k)
        check(lo<=1/(e+tail)<=1/e<=hi,'Taylor')
        n,err = api['depth'](hi)
        check(9*((1+hi)/2)**n<=F(err,B), 'tail rounding')
for k in (1,3,19):
    s = api['column']({1:B},k,24)
    x = F(1,k)
    e = sum(x**j/factorial(j) for j in range(51))
    tail = x**51/factorial(51)/(1-x/52)
    for j in range(25):
        y = x**j/factorial(j)
        a = s.get(j,0)
        check(a<=B*y/(e+tail)<=B*y/e<=a+3,'Poisson')
print('PASS: signed odd factors, sieve, geometric masses, exhaustive signed matrices and grids, endpoints, Taylor enclosures, tail rounding, Poisson masses')
