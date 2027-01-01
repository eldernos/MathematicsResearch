"""Width-four residue sieve and exact characteristic-zero polynomial checks."""
from collections import defaultdict
from itertools import product
from math import factorial


def require(p, why):
    if not p:
        raise ValueError(why)


def convolution(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i+j] += u*v
    return c


def moments(h):
    a = convolution(h, h[::-1])
    g = [1]
    result = []
    for n in range(1, 14):
        g = [x % 7 for x in convolution(g, a)]
        if n % 2:
            result.append(g[4*n])
    return result


def alternative(h):
    # Multinomial addition in the exponent basis of h; no autocorrelation table.
    f = {0: 1}
    result = []
    for n in range(1, 14):
        step = defaultdict(int)
        for e, c in f.items():
            for j, a in enumerate(h):
                step[e+j] += a*c
        f = step
        if n % 2:
            result.append(sum(c*c for c in f.values()) % 7)
    return result


def sieve():
    live = []
    counts = [0]*7
    for tail in product(range(7), repeat=4):
        h = (1,)+tail
        m = moments(h)
        require(m == alternative(h), "independent moments")
        if all(tail):
            for j in range(7):
                counts[j] += int(not any(m[:j+1]))
        if not any(m):
            live.append(h)
            require([i % 7 for i in convolution(h,h[::-1])] == [1]+[0]*7+[1], "lags")
    require(counts == [160,38,10,10,10,10,4], "sieve")
    require(len(live) == 4 and all(all(row) for row in live), "supports")
    print("unit tuples at odd orders 1..13:", *counts)
    print("survivors among all 2401 normalized tuples:", live)


def poly(k):
    # Coefficient dictionary with keys (power of x, power of c).
    d = defaultdict(int)
    for word in product((-4,-3,-2,-1,1,2,3,4),repeat=k):
        if sum(word):
            continue
        gaps = list(map(abs,word))
        d[gaps.count(1)+gaps.count(3),gaps.count(2)] += (-1)**gaps.count(3)
    return {i:a for i,a in d.items() if a}


def eliminate():
    require(poly(3) == {(0,2):6,(2,1):-6,(2,0):-12}, "cubic")
    q = {(0,4):-4,(2,3):4,(0,2):-6,(4,1):8,(2,1):6,(4,0):17,(2,0):12}
    require(poly(5) == {i:-10*a for i,a in q.items()}, "quintic")
    # Multiply by (c+2)^2 and reduce (c+2)x^2=c^2.
    r = defaultdict(int)
    for (i,j),a in q.items():
        for u in range(3-i//2):
            k = 2-i//2
            b = factorial(k)//(factorial(u)*factorial(k-u))
            r[i+j+u] += a*b*2**(k-u)
    require({k:a for k,a in r.items() if a} == {4:1}, "remainder")
    print("reciprocal cubic and quintic: remainder c^4")


def controls():
    require(convolution([1,2,2,-2,1],[1,-2,2,2,1]) == [1,0,0,0,14,0,0,0,1], "integer lift")
    a = 2
    for k in range(1,9):
        mod = 7**k
        b = a*a*pow(2,-1,mod) % mod
        g = [1,a,b,-a,1]
        require([x%mod for x in convolution(g,g[::-1])] == [1]+[0]*7+[1], "local lift")
        a += mod*((-(a**4+8*a*a+8)//mod)*pow(4*a**3+16*a,-1,7) % 7)
    # An extra-lag control with moment one zero and integer coefficients in K.
    # 1,2,2,-2,1+sqrt(7) has norm sum 7. Change the first 1 as well.
    u = [(1,1),(2,0),(2,0),(-2,0),(1,1)]
    z = [sum(x*x-7*y*y for x,y in u)]
    for j in range(1,5):
        z.append((sum(a*c-7*b*d for (a,b),(c,d) in zip(u[j:],u)),
                  sum(b*c-a*d for (a,b),(c,d) in zip(u[j:],u))))
    require(z == [0,(0,-4),(0,0),(0,4),(-6,0)], "extra lags")
    # A^3 from the actual signed lag dictionary, independently of the trace formula.
    lags = {i:z[i] for i in range(1,5)}
    lags.update({-i:(a,-b) for i,(a,b) in list(lags.items())})
    def mul(x, y):
        a,b=x
        c,d=y
        return a*c+7*b*d, a*d+b*c
    terms = [mul(mul(lags[i],lags[j]),lags[-i-j])
             for i,j in product(lags,repeat=2) if -i-j in lags]
    require(tuple(map(sum, zip(*terms))) == (8064,0), "cubic witness")
    # The tangent equation does not force the cubic term to disappear.
    b = [-2,2,1,0,1,2,-2]
    require(convolution(b,b)[10] == 0 and convolution(convolution(b,b),b)[9] == -36,
            "tangent control")
    require(moments((1,2,2,2,1))[0]==0 and any(moments((1,2,2,2,1))), "wrong sign")
    require(14 != 0 and 14 % 7 == 0 and 14 % 49 != 0, "wrong lift")
    print("precision 1..8; additional lags:", z)


if __name__ == "__main__":
    sieve()
    eliminate()
    controls()
