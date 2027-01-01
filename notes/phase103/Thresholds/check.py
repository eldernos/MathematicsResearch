"""Exact checks for sufficient margins, the grid path and finite statistical identities."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def check(ok, label):
    if not ok:
        raise ValueError(label)


def reject(ok, label):
    try:
        check(ok, label)
    except ValueError as e:
        if str(e) == label:
            return
        raise
    raise ValueError("missed mutation: "+label)


def exp_box(x):
    x = Q(x)
    check(0 < x < 26, "exponential input")
    s = t = Q(1)
    for k in range(1, 25):
        t *= x/k
        s += t
    return s, s+t*x/25/(1-x/26)


def log_box(x):
    check(x >= 1, "logarithm input")
    u = (x-1)/(x+1)
    s = 2*sum((u**j/j for j in range(1, 161, 2)),Q())
    return s, s+2*u**161/(161*(1-u*u))


def entropy():
    # Dual minorant on every v, by upper bounding exp(t), then exponentiating.
    t = Q(57,25)
    r = (exp_box(t)[1]-1)/t
    y = 1+t/2-1/r-Q(133,250)
    check(exp_box(y)[0] > r > 1, "dual lower bound")
    # Independent tangent at p=32461/100000. Use a derivative bracket to locate
    # the minimizer, then evaluate the tangent over that bracket.
    left = Q(32461,100000)
    right = Q(32462,100000)
    def derivative(p):
        x = (p+Q(1,2))*(1-p)/(p*(Q(1,2)-p))
        return tuple(t-1/(2*p*(1-p)) for t in log_box(x))
    def bounds(p):
        q = p+Q(1,2)
        a,b = log_box(q/p)
        c,d = log_box((1-p)/(1-q))
        return q*a-(1-q)*d,q*b-(1-q)*c
    check(derivative(left)[1] < 0 < derivative(right)[0], "stationary bracket")
    tangent = bounds(left)[0]+derivative(left)[0]*(right-left)
    check(tangent>Q(133,250) and bounds(left)[1]<Q(533,1000), "entropy interval")
    check(tangent > Q(53229790859,10**11), "bracketed tangent")
    reject(tangent > Q(53229790860,10**11), "overprecise tangent")
    print("I strictly between 133/250 and 533/1000 by dual and tangent checks")


def costs():
    l,u = log_box(Q(2))
    check(u<Q(6932,10000) and exp_box(Q(6932,10000))[0]>2, "log two")
    check(1+Q(7,256)<exp_box(Q(7,16)-Q(41,100))[0], "mean")
    # pi > 31/10 follows from the inscribed regular 12-gon.
    check((2-Q(31,60)**2)**2>3, "dodecagon")
    check(1+7*(1+Q(1,512)+Q(20,31)*(1+18*u))<exp_box(Q(15,16)+Q(10,3))[0], "norm")
    for c,g,A,r,B,d in [(10,Q(9,25),Q(14,5),Q(3,8),4,Q(1,40)),
                        (Q(47,5),Q(403,1000),Q(5,2),Q(41,100),Q(10,3),Q(1,200))]:
        check(r*A>1 and r*Q(63,64)>g, "constant terms")
        check(c*c>64*g and 2*A*c*c>(1+2*A*B)**2, "two endpoints")
        check(c*c*g>(Q(43,5)*u+d)**2, "covering")
    check(Q(105,16)+Q(3,400)==Q(657,100), "unrounded budget")
    check(Q(133,250)>Q(7293,10000)**2 and
          Q(25,2)*Q(7293,10000)-2*Q(657,100)*u>Q(1,200), "forcing")
    reject((Q(66,5)*l)**2<Q(25,2)**2*Q(533,1000), "old budget")
    reject((Q(43,5)*l)**2<Q(47,5)**2*Q(2,5), "old cutoff")
    check(1600**2>5*680**2 and 1600>1360, "dyadic cost")
    check(Q(32)+32*u/16<34 and 3+4*(exp_box(1)[1]-1)<32, "averaged flag")
    check(Q(4,1)*784+Q(5,4)*4435<10000 and 784**2>300*2048 and
          4435**2>2048*9600, "spread budget")
    check(50000**2>5*(20000*u)**2 and 300*exp_box(1)[1]<1024, "rectangle")
    print("lower 10 and 47/5; pair 25/2; blocks 1600; rectangles 50000")


def statistical():
    n,v,k = 8,Q(2,5),3
    # An intentionally nonuniform family of subsets. The weighted count
    # law still depends only on k and the family must be normalized exactly.
    family = [s for s in combinations(range(n), k) if sum(i<3 for i in s)<=1]
    check(0<len(family)<comb(n,k), "family")
    masses = [Q(0)]*(n+1)
    centered = Q(0)
    alpha = Q(1,17)
    for x in product(range(2),repeat=n):
        s = sum(x)
        raw = sum(all(x[i] for i in a) for a in family)
        weight = Q(raw,len(family))/v**k
        mass = v**s*(1-v)**(n-s)*weight
        masses[s] += mass
        centered += mass*(s-k-(n-k)*v)**4
        poly = sum(alpha**j*comb(s,j) for j in range(s+1))
        check(poly == (1+alpha)**s, "positive expansion")
    for j in range(n-k+1):
        check(masses[k+j] == comb(n-k,j)*v**j*(1-v)**(n-k-j), "count law")
    var = (n-k)*v*(1-v)
    check(centered == 3*var**2+var*(1-6*v*(1-v)), "fourth moment")
    reject(sum(masses)*len(family)/comb(n,k)==1, "full-family denominator")
    check(sum(masses)==1, "mean")
    print("weighted count: family",len(family),"of",comb(n,k),"fourth moment",centered)


def paths():
    # Closed enlarged support codes at levels 2 and 3, cut grid 1 -> 2.
    # n=2 and a toy flag rule: flag only at step 1 with >0 ambiguous sites.
    def label(x,r,m):
        return (x<=m or x==r-1, 0<x and x+1<m)
    def undecided(t):
        return sum(u for u,v in t)>=1 and sum(v for u,v in t)<1
    def active(t):
        return t[0] and not t[1]
    exact=completed=Q(0)
    for row in product(range(4),repeat=2):
        first=[label(i,4,1) for i in row]
        if not undecided(first):
            continue
        options=[(-1,0,1) if active(t) else (0,) for t in first]
        for shifts in product(*options):
            terms=[label((2*x+d)%8,8,2) if active(t) else t
                   for x,d,t in zip(row,shifts,first)]
            if undecided(terms) and any(map(active,terms)):
                mass=Q(1,16)
                for d,t in zip(shifts,first):
                    if active(t):
                        mass*=Q(1,4) if d else Q(1,2)
                exact+=mass
        for shifts in product((-1,0,0,1),repeat=2):
            terms=[label((2*x+d)%8,8,2) for x,d in zip(row,shifts)]
            completed+=Q(int(undecided(terms) and any(map(active,terms))),256)
    check(exact==completed and 0<exact<1,"path identity")
    reject(3*Q(1,4)==1,"lost central child")
    reject(Q(1,2)+2*Q(1,2)==1,"unscaled neighbors")
    print("toy weighted flags and completed paths:",exact)
    print("six corruption controls rejected")


if __name__ == "__main__":
    entropy()
    costs()
    statistical()
    paths()
