"""Whole-period integer sieves for the ternary windows (no numerical tolerance)."""
from math import isqrt

def need(test):
    if not test:
        raise ArithmeticError("sieve validation failed")

def cycle(seed, M, step):
    v=seed
    seen=set()
    while v not in seen:
        seen.add(v)
        yield v
        v=tuple(x%M for x in step(*v))
    need(v==seed)

def allowed(a,p):
    return {x for x in range(0,a*p,a) if x%p in {pow(3,i,p) for i in range(p)}}

def run():
    need([(isqrt(2*y*y+7),y) for y in range(6) if isqrt(2*y*y+7)**2==2*y*y+7]==[(3,1),(5,3)])
    for seed in ((3,1),(5,3)):
        for a in (9,27):
            M=a*73
            states=list(cycle(seed,M,lambda x,y:(3*x+4*y,2*x+3*y)))
            hits=sorted({y for x,y in states}&allowed(a,73))
            print("norm 7",seed,M,"period",len(states),"survivors",hits)
            need(not hits if a==27 else 9 in hits)
    for a in (3,27):
        M=61*a
        states=list(cycle((2,3),M,lambda x,y:(y,3*y-x)))
        hits=sorted({x for x,y in states}&allowed(a,61))
        print("Lucas",M,"period",len(states),"survivors",hits)
        need(not hits if a==27 else 3 in hits)
    for c,A in [(0,2),(-1,1)]:
        q=3**8000
        z=((isqrt((c*c+4*A)*q*q)-c*q)//2)%q
        trits=[]
        for _ in range(8000):
            z,d=divmod(z,3)
            trits.append(d)
        trits.reverse()
        need(trits[:3]==([1,0,2] if c==0 else [1,2,1]))
        for loss in (0,1):
            exceptions=[n for n in range(loss+1,4001) if len(set(trits[n:2*n-loss]))<2]
            need(exceptions==[loss+1])
            print("c,A",c,A,"loss",loss,"sole exception through 4000",exceptions)
    print("PASS")
if __name__=="__main__":
    run()
