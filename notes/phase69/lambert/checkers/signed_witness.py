"""Small dual certificate for the plus series, k=1. No imported tables.
All decisions are exact. Run under Python 3.11 or later.
"""
from fractions import Fraction as R
from math import factorial
from collections import defaultdict

def need(x):
    if not x:
        raise ArithmeticError("invalid witness")

def odd(x):
    while x and x % 2 == 0:
        x //= 2
    return x

def times(a, b, f, cap):
    out = defaultdict(R)
    for i,x in a.items():
        for j,y in b.items():
            t=f(i,j)
            if abs(t)<=cap:
                out[t]+=x*y
    return dict(out)

# Larger primes lie among odd integers 99,101,... .
# Sum 1/n^2 < sum 1/((n-1)(n+1)) = 1/196.
def build():
    marks={1:R(195,196)}
    for p in range(3,98,2):
        if any(p%j==0 for j in range(2,p)):
            continue
        loc=defaultdict(R)
        for v in range(7):
            loc[odd(v+1)]+=R(p-1,p**(v+1))
        marks=times(marks,loc,lambda x,y:x*y,15)
    loc=defaultdict(R)
    for v in range(11):
        if v!=1:
            loc[odd(1-v)]+=R(1,2**(v+1))
    marks=times(marks,loc,lambda x,y:x*y,15)
    need(sum(marks.values())<R(3,4))
    marks={x:R(int(a*100000),100000) for x,a in marks.items()}
    print("mark units / 100000",sorted((i,int(a*100000)) for i,a in marks.items()))
    # Thinned intensity 3/4. Products use unnormalized jump masses.
    z=sum((-R(3,4))**i/factorial(i) for i in range(12))
    need(z>R(47236,100000))
    term={0:R(47236,100000)}
    col=defaultdict(R)
    for i in range(7):
        for x,a in term.items():
            col[x]+=a/factorial(i)
        term=times(term,marks,lambda x,y:x+y,16)
    return [int(col[s]*100000) for s in range(-16,17)]

def certify(col):
    # i represents i-24, j represents j-16.
    # (i-24+j-16)//2 + 24 = (i+j+8)//2.
    def image(i,v):
        return sum(a*v[(i+j+8)//2] for j,a in enumerate(col))
    need(len(col)==33 and min(col)>=0 and sum(col)<100000)
    need(all((i+j+8)//2==(i-24+j-16)//2+24 for i in range(49) for j in range(33)))
    need((-1)//2==-1 and (-3)//2==-2)
    v=[0]*49
    for _ in range(12):
        v=[100000*(i%2==0)+image(i,v)//100000 for i in range(49)]
    scores=[100000**2*(i%2==0)+image(i,v)-100000*v[i] for i in range(49)]
    print("column",col,"retained",sum(col))
    print("potential",v)
    print("min score / 10^10", min(scores), "at",scores.index(min(scores))-24)
    need(min(scores)*11>6*100000**2)
    print("even mass lower",R(11,12)*R(min(scores),100000**2))
    return v

if __name__=="__main__":
    certify(build())
