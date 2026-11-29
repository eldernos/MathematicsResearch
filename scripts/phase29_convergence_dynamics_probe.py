#!/usr/bin/env python3
"""Finite exact-enclosure experiment, not an asymptotic normality proof.
Run with Python 3 (standard library only).
Observe shifts n=2048,...,4095 in base 2. Each S_m contains m terms.
Positive tail bounds U_m follow from geometric upper bounds on successive
term ratios. All certification uses integers/Fraction, not floating point.
"""
from collections import Counter
from fractions import Fraction as F
from math import factorial

LO, HI = 2048, 4096
BITS = HI + 64
SCALE = 1 << BITS
NAMES = ['ln2 Taylor', 'ln2 atanh', 'pi BBP', 'e factorial',
         'Stoneham (2,3)', 'E(8)', 'Sparse powers']


def terms(name):
    m = 0
    while True:
        if name == 'ln2 Taylor':
            a = F(1, (m+1)*2**(m+1)); u = 2*a
        elif name == 'ln2 atanh':
            a = F(2, (2*m+1)*3**(2*m+1)); u = F(9,8)*a
        elif name == 'pi BBP':
            a = (F(4,8*m+1)-F(2,8*m+4)-F(1,8*m+5)-F(1,8*m+6))/16**m
            # The bracket is a positive, decreasing sum of differences.
            u = F(16,15)*a
        elif name == 'e factorial':
            a = F(1,factorial(m)); u = F(m+1,m)*a if m else F(3)
        elif name == 'Stoneham (2,3)':
            j = m+1; a = F(1,3**j*2**(3**j)); u = 2*a
        elif name == 'E(8)':
            a = F(1,8**(m+1)-1); u = F(8,7)*a
        elif name == 'Sparse powers':
            a = F(1,2**(2**(m+1))); u = 2*a
        else:
            raise ValueError(name)
        yield a,u
        m += 1


def ceil_scaled(q):
    return -(-q.numerator*SCALE//q.denominator)


def build(name):
    lower,upper,arrivals,tails = [0],[0],[],[]
    for a,u in terms(name):
        lower.append(lower[-1]+a.numerator*SCALE//a.denominator)
        upper.append(upper[-1]+ceil_scaled(a))
        arrivals.append(a); tails.append(u)
        if u <= F(1,1 << (HI+24)):
            return lower,upper,arrivals,tails


def stage(tails,m,n,target_bits=0):
    while tails[m].numerator << (n+target_bits) > tails[m].denominator:
        m += 1
    return m


def floor_cert(lower,upper,m,n):
    a,b = lower[m] >> (BITS-n),upper[m] >> (BITS-n)
    assert a == b, ('ambiguous partial-sum floor',m,n)
    return a


def experiment(name):
    lo,hi,arrivals,tails = build(name)
    m=p=0; flips=central=ambiguous=pred=0
    quartiles=Counter(); natural_floors=[]; quarter_labels=[]
    for n in range(LO,HI):
        m=stage(tails,m,n)
        a=floor_cert(lo,hi,m,n); b=floor_cert(lo,hi,m+1,n)
        assert b-a in (0,1)
        flips+=b-a; natural_floors.append(a)
        inc=arrivals[m]
        pred+=(inc.numerator << (n+40))//inc.denominator
        p=stage(tails,p,n,20)
        q0=lo[p]>>(BITS-n-2)
        q1=(hi[p]+ceil_scaled(tails[p]))>>(BITS-n-2)
        if q0!=q1:
            ambiguous+=1; quarter_labels.append(None)
        else:
            quartiles[q0%4]+=1; central+=int(q0%4 in (1,2))
            quarter_labels.append(q0)
    print(name, 'next-term corrections',flips,'/',HI-LO,
          'uniform-phase baseline (40-bit lower)',F(pred,(HI-LO)*2**40),
          'central band',central,'ambiguous',ambiguous,
          'quartiles',[quartiles[j] for j in range(4)])

    # Calibrated moving stage: choose first certified U_m <= 2^(-n-1).
    # The decoder only uses partial-sum floors, not the limit.
    m=0; prefix={}
    for n in range(LO,HI+18):
        m=stage(tails,m,n,1)
        prefix[n]=floor_cert(lo,hi,m,n)
    raw={n:prefix[n+1]-2*prefix[n] for n in range(LO,HI+17)}
    assert all(0<=a<=2 for a in raw.values())
    def decode(n,R):
        for j in range(n+1,n+R+1):
            if raw[j]!=1:
                return (raw[n]+int(raw[j]>=2))%2
        return None
    # Independent final-value enclosures used ONLY to check the decoder.
    p=0; true=[]
    for n in range(LO,HI):
        p=stage(tails,p,n,21)
        a=lo[p]>>(BITS-n-1)
        z=(hi[p]+ceil_scaled(tails[p]))>>(BITS-n-1)
        assert a==z
        true.append(a%2)
    for R in (8,16):
        out=[decode(n,R) for n in range(LO,HI)]
        assert all(x is None or x==y for x,y in zip(out,true))
        counts=Counter(out)
        print('  lookahead',R,'zeros',counts[0],'ones',counts[1],
              'unresolved',counts[None])
    return natural_floors,quarter_labels


if __name__=='__main__':
    results={name:experiment(name) for name in NAMES}
    a,x=results['ln2 Taylor']; b,y=results['ln2 atanh']
    assert all(abs(u-v)<=1 for u,v in zip(a,b))
    assert all(u is None or v is None or u==v for u,v in zip(x,y))
    print('Two ln2 frontiers differ at',sum(u!=v for u,v in zip(a,b)),
          'of',HI-LO,'positions; certified quarter labels agree.')
