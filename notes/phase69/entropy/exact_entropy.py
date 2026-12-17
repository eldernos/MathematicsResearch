"""Lower certificate by thinning, nonnegative cyclic convolution and conditional entropy.
Only standard-library integer and rational arithmetic. No sine, FFT or logarithm library.
"""
from fractions import Fraction as F
from math import isqrt
import sys
from functools import lru_cache

Q = 1 << 96
WIDTH = 26  # 208 bits, larger than two 96-bit units

def require(cond, what):
    if not cond:
        raise ValueError(what)

def floor_unit(x):
    return x.numerator * Q // x.denominator

def odd(n):
    return n // (n & -n) if n else 0

def primes(P):
    fl = bytearray([1]) * (P+1)
    for p in range(2, P+1):
        if fl[p]:
            if p > 2:
                yield p
            for j in range(p*p, P+1, p):
                fl[j] = 0

def multiply(a,b,M):
    out = {}
    for i,u in a.items():
        for j,v in b.items():
            t = i*j % M
            out[t] = out.get(t,0) + u*v
    return {i:v//Q for i,v in out.items() if v>=Q}

def factor(p,mark,M):
    r,power,v = {},p,0
    while power <= p*Q:
        i = mark(v) % M
        if i:
            r[i] = r.get(i,0) + (Q*(p-1))//power
        v += 1
        power *= p
    return r

def common(M,P):
    # All primes beyond P have trivial mark with probability >= 1-1/P.
    a={1:Q-Q//P-1}
    for p in primes(P):
        a=multiply(a,factor(p,lambda v:odd(v+1),M),M)
    return a

def marks(M,W):
    return [('ordinary',multiply(W,factor(2,lambda v:odd(v+1),M),M)),
            ('odd',W),
            ('plus',multiply(W,factor(2,lambda v:odd(1-v),M),M)),
            ('squarefree',{1:Q}),
            ('squarefree_plus',{1:Q//2,M-1:Q//4})]

def packed(a):
    return int.from_bytes(b''.join(x.to_bytes(WIDTH,'little') for x in a),'little')

def conv(a,b):
    M=len(a)
    require(len(b)==M and min(a+b)>=0 and max(sum(a),sum(b))<=Q,'mass')
    y=(packed(a)*packed(b))%((1<<(8*WIDTH*M))-1)
    bb=y.to_bytes(WIDTH*M,'little')
    return [int.from_bytes(bb[j:j+WIDTH],'little')//Q for j in range(0,len(bb),WIDTH)]

def exp_neg(x):
    a=t=F(1)
    for j in range(1,32):
        t*=-x/j
        a+=t
    return floor_unit(a)

def column(rate,M):
    total=sum(rate.values())
    require(0<total<=Q,'rate')
    v=[exp_neg(F(total,Q))]+[0]*(M-1)
    acc=list(v)
    b=[rate.get(i,0) for i in range(M)]
    for j in range(1,31):
        v=[x//j for x in conv(v,b)]
        acc=[x+y for x,y in zip(acc,v)]
    require(Q-10**10<sum(acc)<=Q,'Poisson mass')
    return acc

def atanh2(a,b):
    # Lower bound in units 1/Q for 2 atanh(a/b), 0 <= a/b <= 1/3
    require(0<=3*a<=b,'log range')
    t=Q*a//b
    y=0
    for j in range(32):
        y+=(2*t)//(2*j+1)
        t=(t*a*a)//(b*b)
    return y

LN2=atanh2(1,3)

def log2ratio(b,a,upper):
    require(0<a<=b,'ratio')
    n=b.bit_length()-a.bit_length()
    if a<<n>b:
        n-=1
    a <<= n
    t=atanh2(b-a,b+a)
    if upper:
        return n*Q+((t+256)*Q)//LN2+1
    return n*Q+(t*Q)//(LN2+256)

def cost(a,b,upper=False):
    if min(a,b)==0:
        return 0
    return a*log2ratio(a+b,a,upper)+b*log2ratio(a+b,b,upper)

def solve(rate,m):
    M=1<<m
    c=column(rate,M)
    v=[Q]+[0]*(M-1)
    for _ in range(m):
        u=[0]*M
        for i,x in enumerate(v):
            u[(2*i)%M]+=x
        v=conv(u,c)
    L=sum(cost(a,b) for a,b in zip(v,v[M//2:]))
    lo,hi=0,50000000
    while hi-lo>1:
        j=(lo+hi)//2
        if cost(j,100000000-j,True)*Q<100000000*L:
            lo=j
        else:
            hi=j
    return L*10**10//(Q*Q),lo

def test():
    x=[Q//8,0,Q//4,Q//2]
    y=[0,Q//2,Q//8,0]
    ref=[sum(x[i]*y[(j-i)%4] for i in range(4))//Q for j in range(4)]
    require(conv(x,y)==ref,'cyclic check')
    require(exp_neg(F(1))>36787944*Q//10**8,'calibration')
    require(cost(1,1)<=2*Q<=cost(1,1,True),'unit entropy')
    try:
        conv([Q,1],[1,0])
    except ValueError:
        pass
    else:
        raise ValueError('excess mass accepted')

if __name__=='__main__':
    test()
    m=int(sys.argv[1]) if len(sys.argv)>1 else 10
    P=int(sys.argv[2]) if len(sys.argv)>2 else 10000
    require(2<=m<=14 and P>=10,'parameters')
    print('width',m,'prime cutoff',P,'entropy units 1e-10, error units 1e-8')
    M=1<<m
    W=common(M,P)
    for row,rates in marks(M,W):
        print(row,*solve(rates,m),flush=True)
