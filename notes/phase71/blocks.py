"""Integer certification of dyadic block averages. Python 3.11+."""
from fractions import Fraction as F
from math import comb, factorial
from collections import defaultdict

def require(ok, reason):
    if not ok: raise ArithmeticError(reason)

def poisson(lam, degree=52):
    # A Poisson count of symmetric signs. Discard the tail, no renormalization.
    e=sum((-lam)**j/factorial(j) for j in range(84))
    d=defaultdict(F)
    for n in range(degree+1):
        p=e*(lam/2)**n/factorial(n)
        for i in range(n+1):
            d[n-2*i]+=p*comb(n,i)
    return {j:int(v*Q) for j,v in d.items()}

def advance(c,a):
    require(min(a.values())>=0 and sum(a.values())<=Q,'invalid mass')
    v=defaultdict(int)
    for i,p in c.items():
        for j,q in a.items():
            if not (i+j)%2:
                v[(i+j)//2]+=p*q
    z={m:x//Q for m,x in v.items()}
    # Lost from input weight <= Q-sum(a), plus the actual division remainders.
    return z,Q-sum(a.values())+sum(x%Q!=0 for x in v.values())

def table(lam):
    a=poisson(lam)
    c={0:Q}
    err=0
    for j in range(1,65):
        c,cost=advance(c,a)
        err+=cost
        low=sum(c.values())
        high=low+err
        if j in (1,2,4,8,16,32,64):
            require(0<low<=high<=Q,'block enclosure')
            if j==1:
                require(low==sum(x for i,x in a.items() if i%2==0),'first lift')
            if j==2:
                require(low<=sum(p*q for i,p in a.items() for k,q in a.items() if (2*i+k)%4==0)//Q<=high,'second lift')
            print(str(lam),j,'lower',low,'upper',high,flush=True)
    return high

Q=1<<260
if __name__=='__main__':
    for lam in [F(1),F(3,4)]:
        h=table(lam)
        print('log certificate', next(t for t in range(1000,0,-1) if h**1000<<(64*t)<Q**1000))
    try:
        advance({0:Q},{0:Q,1:1})
    except ArithmeticError:pass
    else:raise ArithmeticError('accepted excess mass')
    require(sum(p for i,p in poisson(F(1)).items() if i%2==0)>Q//2,'wrong parity')
    print('PASS')
