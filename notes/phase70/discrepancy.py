"""Extreme discrepancy of the five dyadic Lambert laws. Requires gmpy2 >= 2.2.
All probability computations use integers. Run with and without -O.
"""
from collections import defaultdict
from math import factorial, isqrt
from fractions import Fraction as F
from gmpy2 import mpz
import sys

B = 1 << 96
W = 25
MAXIMUM = 20_000_000
SMALL = 10_000
LIMIT = 3200
N = 60
LABELS = ('ordinary','odd','squarefree','plus','squarefree_plus')
BITS = [(507542910000,507545790000),(510826248421,510826610768),
        (514007173482,514007173484),(522164474511,522166157499),
        (532339118328,532339118470)]

def require(ok,msg):
    if not ok:
        raise ArithmeticError(msg)

def odd(v):
    return v // (abs(v) & -abs(v)) if v else 0

def local(p,sign=1):
    d=defaultdict(int)
    power=p
    v=0
    while (a:=B*(p-1)//power):
        d[odd(1+sign*v)]+=a
        power*=p
        v+=1
    return d

def product(a,b):
    z=defaultdict(int)
    for j,w in b.items():
        for i,v in a.items():
            if abs(i*j)<=LIMIT:
                z[i*j]+=v*w
    return {i:v//B for i,v in z.items() if v>=B}

def marks():
    sieve=bytearray([1])*(MAXIMUM+1)
    for p in range(2,isqrt(MAXIMUM)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes(1+(MAXIMUM-p*p)//p)
    a={1:B}
    s=count=0
    for p in range(3,MAXIMUM+1,2):
        if not sieve[p]:
            continue
        if p<=SMALL:
            a=product(a,local(p))
        else:
            s+=B//(p*p)
            count+=1
    # Every prime above MAXIMUM is coprime to 6. Both progressions
    # have reciprocal square sum at most 1/(6*(MAXIMUM-6)) each.
    bound=s+count+(B+3*(MAXIMUM-6)-1)//(3*(MAXIMUM-6))
    a=product(a,{1:B-bound,3:s*(SMALL-1)*(B-bound)//(SMALL*B)})
    return product(a,local(2)),a,{1:B},product(a,local(2,-1)),{1:B//2,0:B//4,-1:B//4}

def linear(a,b,den=B):
    # Exact linear convolution, sparse offsets allowed. Floor once per sum.
    require(min(a.values())>=0 and min(b.values())>=0 and
            sum(a.values())<=B and sum(b.values())<=B,'packing mass')
    def pack(d):
        off=min(d)
        high=max(d)
        buf=bytearray(W*(high-off+1))
        for i,t in d.items():
            j=(i-off)*W
            buf[j:j+W]=t.to_bytes(W,'little')
        return mpz.from_bytes(buf,'little'),off,high
    x,p,u=pack(a)
    y,q,v=pack(b)
    length=u+v-p-q+1
    buf=(x*y).to_bytes(length*W,'little')
    out={}
    for j in range(0,len(buf),W):
        val=int.from_bytes(buf[j:j+W],'little')//den
        if val:
            out[p+q+j//W]=val
    return out

def column(a):
    z={0:int(B*sum(F((-1)**j,factorial(j)) for j in range(32)))}
    law=defaultdict(int,z)
    for j in range(1,25):
        z={i:v for i,v in linear(z,a,j*B).items() if abs(i)<=LIMIT}
        for i,v in z.items():
            law[i]+=v
        if not z:
            break
    require(sum(law.values())<=B,'column mass')
    return dict(law)

def fold(d,fun):
    out=defaultdict(int)
    for i,t in d.items():
        out[fun(i)]+=t
    return dict(out)

def certify(label,u,m):
    s=column(u)
    c={0:B}
    for _ in range(N):
        c=fold(linear(c,s),lambda i:i//2)
    w={0:B}
    for j in range(1,m+1):
        w=fold(linear({2*i:t for i,t in w.items()},s),lambda i:i%(1<<j))
    M=1<<m
    z=fold(linear(w,c),lambda i:i%M)
    missing=B-sum(z.values())
    require(0<=missing<B,'mass')
    run=hi=lo=0
    maxi=mini=0
    for i in range(M):
        run+=z.get(i,0)-B//M
        if run>hi:
            hi,maxi=run,i+1
        if run<lo:
            lo,mini=run,i+1
    require(run==-missing,'end')
    f=F(missing,B)
    eps=5*F(5,8)**N
    d=F(hi-lo,B)
    bit=F(sum(x for i,x in z.items() if i<M//2),B)
    lower=d-f-eps
    upper=d+f+eps+F(2,M)
    bl,bu=bit-eps,bit+f+eps
    def enc(a,b):
        return a*10**12//1,-(-b*10**12//1)
    print(label,'D',*enc(lower,upper),'P0',*enc(bl,bu),'missing',missing,'min,max',mini,maxi,flush=True)
    # Full cells and cells meeting the two preimages of [0,1/2).
    both=[]
    for a in (1,2):
        lo=hi=0
        for i,v in z.items():
            r=(3*i+a*M)%(3*M)
            if 2*(r+3)<=3*M:
                lo+=v
            if 2*r<3*M or r+3>3*M:
                hi+=v
        both.append((F(lo,B)-eps,F(hi,B)+f+eps))
    print(label,'shift3',*enc(*(sum(t)/2 for t in zip(*both))),flush=True)
    return lower,upper,bl,bu

def tests(actual):
    a={-1:B//2,3:B//4}
    b={-2:B//3,1:B//2}
    require(linear(a,b)=={-3:B//6,0:B//4,1:B//12,4:B//8},'linear convolution')
    require(fold(a,lambda i:i//2)=={-1:B//2,1:B//4},'negative floor')
    try:
        linear({0:B,1:1},b)
    except ArithmeticError:
        pass
    else:
        raise ValueError('overflow accepted')
    def sfplus(d):
        require(d.get(-1)==B//4 and d.get(0)==B//4 and d.get(1)==B//2,'phase sign')
    sfplus(actual)
    try:
        sfplus({abs(i):v for i,v in actual.items()})
    except ArithmeticError:
        pass
    else:
        raise ValueError('wrong sign accepted')

def main(m):
    require(4<=m<=22,'grid width')
    laws=marks()
    tests(laws[-1])
    print('bits',m,'units 1e-12, missing mass numerator over',B,flush=True)
    prev=0
    for name,d,bit in zip(LABELS,laws,BITS):
        l,h,bl,bh=certify(name,d,m)
        require(bl<=F(bit[1],10**12) and bh>=F(bit[0],10**12),'incompatible bit')
        if m>=13:
            require(l>prev and h<1,'separation')
        prev=h
    print('PASS')

if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 20)
