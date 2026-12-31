"""Rational controls for the half-tolerance proof. No floating point."""
from fractions import Fraction as F
from itertools import product
from math import comb


def check(ok, why):
    if not ok:
        raise ValueError(why)


def reject(ok, why):
    try:
        check(ok, why)
    except ValueError as err:
        if str(err) == why:
            return
        raise
    raise ValueError("mutant accepted: " + why)


def exp_bounds(x):
    # After term 24 the successive ratios are at most x/26 after term 25.
    x = F(x)
    check(0 <= x <= 5, "exponential domain")
    y = z = F(1)
    for k in range(1, 25):
        z *= x/k
        y += z
    return y, y + z*x/25/(1-x/26)


def constants():
    check(exp_bounds(F(128,55))[0] > F(143,15), "left derivative")
    check(exp_bounds(F(9,4))[1] < 10, "right derivative")
    check(exp_bounds(F(694,1000))[0] > 2, "log two")
    e = exp_bounds(1)[1]
    check(e < F(68,25) and exp_bounds(2)[1] < 8, "tilt")
    check(27+40*(e-1) < 100 and 7+F(52,5)*(e-1) < 25, "flags")
    check(F(1,512)*2+F(1,64) < F(1,2)-F(15,32), "grid")
    check(1+F(7,256) < exp_bounds(F(1,16))[0], "Fejer mean")
    check(1+7*(1+F(1,512)+F(2,3)*(1+18*F(694,1000))) <
          exp_bounds(4+F(15,16))[0], "absolute sum")
    check(F(169,64)>F(6,25) and 169*6>25**2 and F(3*63,8*64)>F(6,25), "blocks")
    check(F(25,32) < F(9,10)**2 and F(1,2) < F(5,7)**2, "geometric majorant")
    check(2*F(9,10)/(1-F(5,7)) < F(105,16) and F(105,16)+F(3,80)==F(33,5), "budget")
    for cost, gamma in [(F(43,5),F(6,25)),(F(66,5),F(1,2))]:
        check((cost*F(694,1000)+F(1,40))**2 < 169*gamma, "frequency margin")
    reject((F(66,5)*F(69,100))**2 <= 12**2*F(1,2), "smaller coefficient")
    check(exp_bounds(F(69,100))[1]<2, "lower log bound")
    print("entropy, blocks, flags, prefix and both Fourier margins: pass")


def hat(t, y, r):
    delta = (t-y) % 1
    return max(0, 1-min(delta,1-delta)/r)


def weights():
    r = F(1,8)
    for j in range(128):
        t = F(j,128)
        check(sum(hat(t,k*r,r) for k in range(8)) == 1, "unity")
        check(hat(t,0,r) == sum(w*hat(t,k*r/2,r/2) for k,w in
              [(-1,F(1,2)),(0,1),(1,F(1,2))]), "refinement")
    reject(sum(hat(F(1,32), k*r, r) > 0 for k in range(8)) == 1, "disjoint supports")
    # Expand two independent center paths. Reveal the second step only at active centers.
    mass = {}
    for i, j in product(range(8), repeat=2):
        for u,v in product((-1,0,1),repeat=2):
            key = ((2*i+u)%16, (2*j+v)%16)
            mass[key] = mass.get(key,0)+F((2-abs(u))*(2-abs(v)),1024)
    check(len(mass)==256 and set(mass.values())=={F(1,256)}, "weighted paths")
    for start, v in [(F(25,32),F(1,3)),(F(1,32),F(1,64)),(F(11,32),F(15,16))]:
        delta = F(1,1024)
        centers = [k*r for k in range(8)]
        endpoints = [start, (start+v)%1]
        dist = lambda x,y: min((x-y)%1,(y-x)%1)
        check(all(dist(x,y)>delta for x in centers for y in endpoints), "translation")
        active = [x for x in centers if any(dist(x,y)<=r+delta for y in endpoints)]
        w = r*sum((x-start)%1 < v or x in active for x in centers)
        check(v <= w <= min(1,v+3*r) and len(active)<=4, "active centers")
    print("128 hat positions, 256 center pairs and three clipped arcs: pass")


def controls():
    # At N=8 six hits of a quarter-arc only give equality.
    check(F(6,8)-F(1,4)==F(1,2), "equality passes")
    reject(F(6,8)-F(1,4)>F(1,2), "strict failure")
    # Near powers and lower-order signed perturbations, without floating roots.
    a = 101
    check((a**3)**2 == (a**2)**3, "common powers")
    for b,c in [(a**3,a**2),(a**3+1,a**2),(a**3,a**2+1),(a**5,a**2)]:
        for i,j in [(2,3),(2,5)]:
            for u,v in product((1,2),repeat=2):
                x,y=u*b**i,v*c**j
                if abs(x-y)*(c-1) <= 6*max(x,y):
                    check(v*(c-24)**j <= x <= v*(c+24)**j, "integer root window")
    check(sum(0<abs(b-2000)<128 for b in range(2000,2256))==127, "time one")
    reject(abs(2001-2000)>=128, "reinserting time one")
    n=256
    mass=F(sum(comb(n,k) for k in range(230,n+1)),2**n)
    reject(F(1,n**4) <= mass, "absolute instead of relative")
    reject(mass <= mass**2, "diagonal at product rate")
    print("rounding, powers, time one, rare mass and diagonal: pass")
    print("six mutations rejected")


if __name__ == "__main__":
    constants()
    weights()
    controls()
