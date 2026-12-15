"""Lower subprobability arithmetic for the five dyadic laws. No dependencies."""
from fractions import Fraction as F
from math import isqrt
from collections import defaultdict

B = 1 << 96
SMALL, LAST = 10000, 20000000
CASES = ('ordinary', 'odd', 'plus', 'squarefree', 'squarefree_plus')

def require(ok, message):
    if not ok:
        raise ArithmeticError(message)

def odd(v):
    return 0 if not v else v // (v & -v)

def primes(n):
    sieve = bytearray(b'\1') * (n+1)
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n-p*p)//p+1)
    return (p for p in range(3,n+1,2) if sieve[p])

def geometric(p, f):
    d = defaultdict(int)
    power, v = p, 0
    while (w := B*(p-1)//power):
        d[f(v)] += w
        power *= p
        v += 1
    return d

def multiply(a, b, limit):
    out = defaultdict(int)
    for y,w in b.items():
        for x,t in a.items():
            if abs(x*y) <= limit:
                out[x*y] += w*t
    return {x:t//B for x,t in out.items() if t >= B}

def odd_primes(limit):
    d = {1:B}
    s = count = 0
    for p in primes(LAST):
        if p <= SMALL:
            d = multiply(d, geometric(p, lambda v:odd(v+1)), limit)
        else:
            s += B//(p*p)
            count += 1
    # No exception, or just a single valuation 2, among all p > SMALL.
    upper = s + count + (B+LAST-1)//LAST
    loss = (upper*upper+B-1)//B + (upper+SMALL-1)//SMALL
    require(0 < loss < s < upper < B, 'prime tail')
    return multiply(d, {1:B-upper, 3:s-loss}, limit)

def marks(case, w, limit):
    if case == 'squarefree':
        return {1:B}
    if case == 'squarefree_plus':
        return {1:B//2, 0:B//4, -1:B//4}
    if case == 'odd':
        return w
    require(case in ('ordinary','plus'), 'case')
    return multiply(w, geometric(2, lambda v:odd(1+v if case=='ordinary' else 1-v)), limit)

def exponential(x, degree=35):
    require(0 <= x <= 2 and degree % 2 == 1, 'exponential argument')
    t = z = F(1)
    for j in range(1,degree+1):
        t *= -F(x)/j
        z += t
    return z, z-t*F(x)/(degree+1)

def column(u,k,limit):
    # Include the Poisson coefficient in the vector, so signed paths
    # leaving the chosen range are killed even if they might return.
    layer = {0:int(B*exponential(F(1,k))[0])}
    out = defaultdict(int,layer)
    for j in range(1,25):
        tmp = defaultdict(int)
        for a,p in u.items():
            for b,t in layer.items():
                if abs(a+b) <= limit:
                    tmp[a+b] += p*t
        den = B*j*k
        layer = {a:t//den for a,t in tmp.items() if t>=den}
        for a,t in layer.items():
            out[a] += t
        if not layer:
            break
    require(0 < sum(out.values()) <= B, 'column mass')
    return dict(out)

from operator import mul
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import csv

def matrix(s, states, bits=(0,1)):
    # Row r, column c for output carry r and incoming carry c.
    rows = []
    for r in states:
        row = [sum(s.get(2*r+d-c,0) for d in bits) for c in states]
        start = next((i for i,a in enumerate(row) if a),len(row))
        end = len(row)
        while end>start and not row[end-1]:
            end -= 1
        rows.append((start,end,row[start:end]))
    return rows

def step(rows,v):
    return [sum(map(mul,weights,v[a:b]))//B for a,b,weights in rows]

def parity(case,k):
    nz = F(3,4) if case in ('plus','squarefree_plus') else F(1)
    return exponential(2*nz/k)

def depth(zhi):
    q = -(-(1+zhi)*B//2)
    n,err = 0,9*B
    while err*10**10 > B:
        err = (err*q + B-1)//B
        n += 1
        require(n<2000,'tail depth')
    return n,err

def grid(s,states,v,m):
    # Each new bit is MORE significant than those already produced.
    branches = [matrix(s,states,(bit,)) for bit in (0,1)]
    vecs = [v]
    for _ in range(m):
        vecs = [step(branch,u) for branch in branches for u in vecs]
    return [sum(u) for u in vecs]

def fixed(a,up=False):
    scale = 10**12
    i = -(-a*scale//1) if up else a*scale//1
    require(i>=0, 'negative output')
    return f'{i//scale}.{i%scale:012d}'

def solve(args):
    case,k,u,m = args
    if case.startswith('squarefree'):
        L,H = 24,20
    elif m:
        L,H = 180,96
    else:
        L,H = {'ordinary':(500,260),'odd':(256,135),'plus':(400,210)}[case]
    states = range(-H if min(u)<0 else 0,H+1)
    s = column(u,k,L)
    zlo,zhi = parity(case,k)
    n,err = depth(zhi)
    A = matrix(s,states)
    v = [B*int(c==0) for c in states]
    for _ in range(n):
        v = step(A,v)
    if not m:
        mass = sum(v)
        ev = sum(a for a,c in zip(v,states) if c%2==0)
        # Exact parity of the independent first column.
        xs = [F(t,B)-F(1,2) for t in (ev,ev+B-mass)]
        terms = [x*z for x in xs for z in (zlo,zhi)]
        lo = F(1,2)+min(terms)-F(err,B)
        hi = F(1,2)+max(terms)+F(err,B)
        require(0<=lo<=hi<=1 and hi-lo<F(19,10**6),'probability width '+case+str(k))
        bounds = [fixed(lo),fixed(hi,True),fixed(1-hi),fixed(1-lo,True)]
    else:
        cells = grid(s,states,v,m)
        mass = sum(cells)
        delta = [0]
        for a in cells:
            delta.append(delta[-1]+a-(B>>m))
        d = max(delta)-min(delta)
        radius = B-mass+err
        lo,hi = F(d-radius,B),F(d+radius+2*(B>>m),B)
        require(0<=lo<=hi<=1 and hi-lo<F(9,1000),'D width')
        bounds = [fixed(lo),fixed(hi,True),'','']
        Path(f'grid_{case}_{k}.txt').write_text(''.join(f'{a}\n' for a in cells),encoding='ascii')
    require(0<mass<=B,'propagated mass')
    return [case,k,*bounds,m,n,L,states.start,H,B-sum(u.values()),B-sum(s.values()),B-mass,err]

def main():
    w = odd_primes(729)
    us = {c:marks(c,w,729) for c in CASES}
    work = [(c,k,us[c],0) for c in CASES for k in range(1,20)]
    work += [(c,k,us[c],10) for c,k in [('ordinary',2),('ordinary',3),('squarefree',1)]]
    with ProcessPoolExecutor(max_workers=6) as pool:
        jobs = [pool.submit(solve,a) for a in sorted(work,key=lambda a:-a[1])]
        rows = [j.result() for j in jobs]
    require(len(rows)==98,'coverage')
    with open('results.csv','w',newline='',encoding='ascii') as fp:
        writer = csv.writer(fp,lineterminator='\n')
        writer.writerow('case,k,lower,upper,complement_lower,complement_upper,grid_bits,n,L,c_min,c_max,mark_deficit,column_deficit,final_deficit,tail_bound'.split(','))
        writer.writerows(sorted(rows,key=lambda r:(r[6],CASES.index(r[0]),r[1])))

if __name__=='__main__':
    main()
