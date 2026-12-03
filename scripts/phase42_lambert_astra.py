"""Exact replay for Phase 42 Lambert placement, transport and carry bounds."""

import ast
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from pathlib import Path


def audit():
    """Check this script's syntax only. Exact floor division is allowed."""
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    allowed = {"ast", "bisect", "collections", "fractions", "functools",
               "itertools", "pathlib"}
    banned = {"float", "complex", "math", "eval", "exec", "__import__", "pow",
              "getattr", "setattr", "round", "Decimal", "compile", "__builtins__"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert all(item.name in allowed for item in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.module in allowed and not node.level
            assert all(item.name not in banned for item in node.names)
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}
        assert not isinstance(node, ast.Div)
        if isinstance(node, ast.Name):
            assert node.id not in banned
        if isinstance(node, ast.Attribute):
            assert node.attr not in banned
        if isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, ast.Pow)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            assert isinstance(node.right, ast.Constant) and type(node.right.value) is int
            assert node.right.value >= 0
    print("Exact-arithmetic AST audit passed")


def ceil(n, d):
    return -(-n // d)


def up(x, scale):
    return ceil(x.numerator * scale, x.denominator)


@cache
def fact(n):
    result = 1
    for j in range(2, n + 1):
        result *= j
    return result


def exp_sum(x, degree):
    term = F(1)
    total = term
    for j in range(1, degree + 1):
        term *= F(x, j)
        total += term
    return total


GRID = 1 << 64


@cache
def motion(q):
    """Upper one-source CDFs and stop losses on a nonuniform stick-breaking mesh."""
    unit = 64
    xgrid = [0]
    cdfs = [[GRID] * 20]
    stops = [[0] * 72]
    cdf_areas = [[0] * 20]
    stop_areas = [[0] * 72]
    end = unit << q
    while xgrid[-1] < end:
        prev = xgrid[-1]
        x = min(end, prev + max(1, prev // 512))
        step = x - prev
        if x <= unit:
            lower_event, excess = cdfs[-1], stops[-1]
        else:
            y = x - unit
            j = bisect_right(xgrid, y) - 1
            # At index j integrate the left (CDF) or right (stop-loss) step envelope.
            last = y - xgrid[j]
            lower_event = []
            for r, old in enumerate(cdfs[-1]):
                area = cdf_areas[j][r] + last * cdfs[j][r]
                self_area = cdf_areas[-1][r] + step * old - area
                pre = cdf_areas[j][r-1] + last*cdfs[j][r-1] if r else 0
                lower_event.append(min(old, ceil(self_area + pre, x)))
            # At level 0 use
            # log(x/unit) <= cumulative upper sums of dt/t.
            excess = [stops[-1][0] + ceil(step*GRID, prev)]
            self_width = min(unit, step)
            for b in range(1, len(stops[-1])):
                if y >= prev:
                    pre = stop_areas[-1][b-1] + (y-prev)*excess[b-1]
                    historical = 0
                else:
                    pre = stop_areas[j][b-1] + last*stops[j+1][b-1]
                    historical = stop_areas[-1][b] - stop_areas[j][b] - last*stops[j+1][b]
                excess.append(ceil(historical + pre, x - self_width))
        cdf_areas.append([v + step*p for v, p in zip(cdf_areas[-1], cdfs[-1])])
        stop_areas.append([v + step*p for v, p in zip(stop_areas[-1], excess)])
        xgrid.append(x)
        cdfs.append(lower_event)
        stops.append(excess)
    return tuple(F(n, GRID) for n in cdfs[-1]), tuple(F(n, GRID) for n in stops[-1])


def path_error(length, q):
    order = 6*length + 1
    degree = 64*order + 128
    m = (1 << q) // (8*order)
    assert F(1, 8) + F(2*degree+5, 1 << q) < 1
    assert length >= 160 and 3**160 < 1 << 260
    assert 7*m//5 - (48*order*m).bit_length() >= 3*length+63
    assert 4*degree-2*order-3 >= 3*length+63
    return F(1, 1 << 59)


WEIGHTS = [exp_sum(-1, 25)*GRID//fact(z) for z in range(16)]


@cache
def reflected(width, stride, need, left_stride=1):
    """Success in the reference path. Restarts are allowed only on the left grid."""
    cap = need + 20
    # Before the first allowed restart a negative running deficit is possible.
    bottom = 0 if left_stride == 1 else -cap
    values = [0]*(cap-bottom+1)
    for pos in range(width-1, -1, -1):
        if (pos+1) % stride == 0 or pos+1 == width:
            values[need-bottom:] = [GRID]*(cap-need+1)
        # Below the bottom send mass to a dead state. A restart at pos
        # makes every nonpositive state equivalent to zero at this step.
        ext = ([values[0]]*15 if left_stride == 1 else [0]*15) + values + [values[-1]]
        row = [sum(p*v for p,v in zip(WEIGHTS, ext[i+1:i+17][::-1]))//GRID
               for i in range(len(values))]
        if pos % left_stride == 0 and bottom < 0:
            row[: -bottom] = [row[-bottom]] * (-bottom)
        values = row
    return F(values[-bottom], GRID)

def leakage(stops, b):
    # Taper makes all stop-loss coefficients nonnegative after telescoping.
    return (F(1, 1 << b) + F(stops[0], 1 << b) + F(stops[b], 2)
            + sum(F(stops[i], 1 << (b-i+1)) for i in range(1,b)))


def raw_guard(width, inner, q):
    r = 48
    a = 64*r+128
    assert F(1,8) + F(2*a+5,1 << q) < 1
    k = (1 << q)//(8*r)
    # Use k! / k^k <= 2^-floor(k/2).
    delta = F(16*r, 1 << (k//2)) + F(2, 1 << (4*a-2*r-2))
    return exp_sum(-inner,r) + delta*exp_sum(inner,r) + motion(q)[1][width-inner]


def critical(w, q, b, left, ls, rs, extra):
    f, stops = motion(q)
    p = reflected(w,rs,b-left+1,ls)
    h = w + left + extra
    d = (p-path_error(w,q)-F(w,1 << 60)
         - ((w-1)//ls+1)*sum(f[:left]) - ceil(w,rs)*leakage(stops,b)
         - raw_guard(b+extra,10,16))
    eta = 1-F(1,1 << 31)
    loss = min(F(1,32), d, F(eta,4), *(F(s*d,h-1)+F(eta,1 << (s+1)) for s in range(2,h)))
    print("Critical directed floor and discrepancy ceiling (billionths)",
          d*10**9//1, up(1-loss,10**9))
    return d, 1-loss


def recovery(w,q,b,rs):
    p = reflected(w,rs,b+1)
    err = (1-p + path_error(w,q) + F(w,1 << 60)
           + ceil(w,rs)*leakage(motion(q)[1],b) + F(1,1 << w))
    print("Recovery width and error ceiling (billionths)", w,up(err,10**9))
    return err


def primes(bound):
    sieve = bytearray([1])*(bound+1)
    for p in range(2,bound+1):
        if sieve[p]:
            yield p
            start = p*p
            if start <= bound:
                sieve[start::p] = bytes(1+(bound-start)//p)


def odd(n):
    return n//(n & -n)


def pop_mean():
    """Finite Euler convolution followed by zero/one exceptional tail primes."""
    unit = 10**25
    masses = {1:unit}
    frozen = 0
    quiet = major = unit
    single = 0
    limit = 1000000
    for p in primes(limit):
        if p <= 503:
            cap = 48 if p < 16 else 12
            den = ipower(p,cap)
            factors = Counter()
            for e in range(cap):
                factors[odd(e+1)] += (p-1)*ipower(p,cap-e-1)
            # E[(e+1) 1_{e>=cap}] <= (cap+2)/den.
            full = sum(n.bit_count()*v for n,v in factors.items()) + cap+2
            new = Counter()
            lost = sum(m*n.bit_count() for n,m in masses.items())*(cap+2)
            for n,m in masses.items():
                for t,v in factors.items():
                    if n*t <= 16383:
                        new[n*t] += m*v
                    else:
                        lost += (n*t).bit_count()*m*v
            frozen = ceil(frozen*full+lost,den) + sum(n.bit_count() for n in new)
            masses = {n:v//den for n,v in new.items() if v>=den}
        else:
            # E popcount(e+1) <= 1+1/p^2 for p >= 503:
            # excess at e=2 is 1, at e=3 is zero, and at e>=4 is <= e.
            assert 4*(p-1)+1 <= p*(p-1)
            den = p*p
            single = single*(den-1)//den + quiet*(p-1)//(p*den)
            quiet = quiet*(den-1)//den
            major = ceil(major*(den+1),den)
    # Beyond the sieve, bound the whole product and the chance of any square.
    den = 2*(limit-1)
    retained = sum(m*n.bit_count() for n,m in masses.items())
    triple = sum(m*(3*n).bit_count() for n,m in masses.items())
    # Majorant after the small primes, minus the saving on one exceptional 3.
    upper = F((retained+frozen)*major - single*(2*retained-triple),unit*unit)*F(den,den-1)
    lower = F(quiet*retained + single*triple,unit*unit)*F(den-1,den)
    print("Mean ordinary popcount, enclosing trillionths",lower*10**12//1,up(upper,10**12))
    return lower, upper


def ipower(base,n):
    assert n >= 0
    value = 1
    while n:
        if n%2:
            value *= base
        base *= base
        n //= 2
    return value


def ordinary():
    lo,hi = pop_mean()
    assert lo*10**12//1 == 1339112146765 and up(hi,10**12) == 1339114424099
    # Phase 39 occupancy floors in trillionths: phase40_ordinary_lambert_sol.py:31-33.
    for k,g,occ in [(2,12,930136115537),(3,10,811922370593),(4,9,709211905533)]:
        slope = F(F(occ,10**12)-F(hi,k),g-1)
        tests = [(F(9,32),min(F(1,5),slope))]
        for r in range(1,9):
            for h in range(2,65):
                exclusion = F(1,h)
                if r>=2:
                    exclusion = max(exclusion,min(F(1,5),F(r,h+r-1)))
                tests.append((F((1 << (h-1))-1,1 << (h+r)),min(exclusion,(r+1)*slope)))
        edges = {a for a,b in tests} | {F(0)}
        gap = min(z+max((b for a,b in tests if a>z),default=0) for z in edges)
        assert up(1-gap,10**12) == {2:873994035096,3:815649731172,4:797087751103}[k]
        print("Ordinary stretch and discrepancy ceiling (trillionths)", k,up(1-gap,10**12))
    print("Critical ordinary carry threshold, enclosing trillionths",
          (lo-1)*10**12//2,up(F(hi-1,2),10**12))

def one_tag(u, last, mesh=1024):
    """Uniform-mesh lower and upper CDFs, cumulative sums in a rolling window."""
    unit = 10**24
    size = mesh+1
    low = [[0]*(last+1) for _ in range(size)]
    high = [[0]*(last+1) for _ in range(size)]
    oldlow = oldhigh = [0]*(last+1)
    for n in range(u*mesh+1):
        j = n % size
        if n<=mesh:
            a = b = [unit]*(last+1)
        else:
            l0,h0 = low[j],high[j]
            l1 = low[(j+1)%size]
            a = [(oldlow[i]-l1[i]+(l1[i-1]-unit if i else 0))//(n-1)
                 for i in range(last+1)]
            b = [ceil(oldhigh[i]-h0[i]+(h0[i-1] if i else 0),n)
                 for i in range(last+1)]
        assert all(0<=x<=y<=unit for x,y in zip(a,b))
        oldlow = low[j] = [x+y for x,y in zip(oldlow,a)]
        oldhigh = high[j] = [x+y for x,y in zip(oldhigh,b)]
    return [F(x,unit) for x in a],[F(x,unit) for x in b]


@cache
def cost(n,i,ell):
    minus = (6,5,3) if ell==3 else (2,1)
    if n < 2:
        return n*minus[i]
    j = (i+1)%ell
    if n%2 == 0:
        return cost(n//2,j,ell)
    return min(minus[i]+cost(n//2,j,ell),(1 << i)+cost((n+1)//2,j,ell))


@cache
def local_caps(phase,ell):
    caps = [0]
    states = {0:0}
    for h in range(10):
        nxt = {}
        i = (phase+h)%ell
        assert cost(4,i,ell) < 4*cost(1,i,ell)
        for z,n in states.items():
            for t in range(4):
                s = z+(t << h)
                if cost(s,phase,ell) == cost(z,phase,ell)+t*cost(1,i,ell):
                    nxt[s] = max(nxt.get(s,0),n+t)
        states = nxt
        caps.append(max(states.values()))
    return caps


@cache
def capacity(i,h,ell):
    if not h:
        return 0
    return min(local_caps(i,ell)[j] + capacity((i+j)%ell,h-j,ell) for j in range(1,min(10,h)+1))


def sieve_degree(r):
    # Bound exp(1) by its degree-nine sum plus a geometric tail of ratio 1/11.
    assert exp_sum(1,9) + F(11,10*fact(10)) < F(87,32)
    for j in range(2,12*r+40,2):
        m = F(3*r,4)
        rat = F(m*m,(j+1)*(j+2))
        if rat<1 and F(ipower(F(87,32),r)*ipower(m,j),fact(j)*(1-rat)) < F(999,10**6):
            return 2*j+4
    raise AssertionError("sieve degree")


def packet_saving(n,v,u,k=3,ell=3):
    gamma = F(1,6)
    assert gamma + F(sieve_degree(n),u)+F(1,2)<1
    assert 2*gamma + F(sieve_degree(2*n),u)<1
    beta = 1-F(n,gamma*u)
    distance = min(sum(max(0,n-capacity(i,h,ell)) for h in range(1,2*n+1)) for i in range(ell))
    ratio = F(1001,999)
    assert F(n*ratio,beta*((1 << 24)-1)) < F(1,10**5)
    logupper = next(F(j,100) for j in range(650) if exp_sum(F(j,100),32)>F(u,2))
    motion_mean = n*(1+ratio*logupper)
    offsets = [1]
    for _ in range(n):
        counts = [0]*(len(offsets)+v-1)
        for h,c in enumerate(offsets):
            for t in range(v):
                counts[h+t] += c
        offsets = counts
    success = F(sum(c*max(0,1-F(1,10**5)-F(motion_mean,distance-h))
                    for h,c in enumerate(offsets) if h<distance),ipower(v,n))
    # Thin fixed tags to the stated intensity, with vanishing approximation error.
    mass = F(13,64)
    for p in primes(97):
        if p!=2:
            mass *= 1-F(1,p*p)
    mass *= 1-F(1,192)
    lam = F(v*mass,k)
    nominal = F(ipower(lam,n),fact(n))
    first = F(999,1000)*beta*ipower(F(99,100),n)*success*nominal
    extra = F(1001,1000)*nominal*lam
    def choose(a,b):
        return fact(a)//(fact(b)*fact(a-b))
    bounded = max(F(first-F(extra,j+1),choose(n+j,j)) for j in range(20))
    # Only intersecting, distinct successful packets compete for a source.
    offdiag = F(1001,1000)*sum(F(ipower(lam,n+t),fact(n-t)*fact(t)**2) for t in range(1,n))
    second = F(first*first,first+offdiag)
    saving = F(ell*((1 << ell)-1),v)*max(0,bounded,second)
    return saving, distance, bounded > second

def negative_rates():
    scale = 10**24
    masses = {1:scale}
    for p in primes(8191):
        if p==2:
            continue
        den = ipower(p,32)
        groups = Counter()
        for e in range(32):
            groups[odd(e+1)] += (p-1)*ipower(p,31-e)
        new = Counter()
        for n,c in masses.items():
            for t,v in groups.items():
                if n*t<=63:
                    new[n*t] += c*v
        masses = {n:c//den for n,c in new.items() if c>=den}
    d = 2*(8191-1)
    rates = Counter()
    for a in range(2,41):
        for n,c in masses.items():
            t = odd(a-1)*n
            if t<=63:
                rates[t] += c*(d-1)//(d*(1 << (a+1)))
    return {n:F(c,15*scale) for n,c in rates.items() if c}


def atom(n,h,cap):
    return min(cap,F(n%(1 << h),1 << h)) if h>0 else F(0)


def pair_price(x,y):
    return min(1,x*y*(F(1,1-x)+F(1,1-y)))


def clamped(k):
    # Signed upper endpoints in billionths: phase41_signed_octal_binary_astra.py:351-354.
    if k==15:
        u,right,cap,pen,baseline = 24,7,F(3,4),F(13,3),502700256
        rates = negative_rates()
    else:
        u,right,cap,baseline = 22,6,F(1,2),507045813
        pen = 1+sum(F(1,(1 << h)-1) for h in range(1,13))+F(2,1 << 12)
        rates = {1:F(1,56)}
    oldlo,oldhi = one_tag(u,right,128)
    lo,hi = one_tag(u,18)
    miss = oldhi[0]+1-oldlo[right]
    gain = F(0)
    bands = Counter()
    for n,p in rates.items():
        clipmass = n.bit_count()-sum(max(0,F(n%(1 << h),1 << h)-cap)
                                     for h in range(1,n.bit_length()+1))
        # A one-sided dilation of a nonempty finite superlevel set
        # creates at least one point. Both endpoints are charged separately.
        marginal = sum(t*sum(pair_price(atom(n,h,cap),atom(m,h,cap))
                             for h in range(1,10)) for m,t in rates.items())
        candidates = []
        for r in range(right-2,right+1):
            lost = hi[0]+1-lo[r]-sum(F(max(0,lo[w]-hi[w-1]),1 << (w-r))
                                      for w in range(r+1,len(lo)))
            candidates.append((pen*(n.bit_count()*miss-clipmass*lost)
                               +(right-r)*marginal,r))
        g,r = max(candidates)
        gain += p*g
        bands[r] += 1
    ans = F(baseline,10**9)-gain
    print("Clamped signed ceiling in billionths",k,up(ans,10**9),"mark bands",dict(bands))
    return ans

def gap_certificate():
    w,q,b,jump = 216,25,45,7
    p = reflected(w,w,b+jump+1)
    inner,order,qg = 19,104,16
    degree = 64*order+128
    assert F(1,8)+F(2*degree+5,1 << qg)<1
    lim = F(1 << qg,8*order)
    k = lim//1
    delta = 16*order*F(fact(k),ipower(lim,k))+F(2,1 << (4*degree-2*order-2))
    guard = exp_sum(-inner,order)+delta*exp_sum(inner,order)+motion(qg)[1][b+jump-inner]
    # phase41_cross_track_exploitation_astra.py:233-235 certifies the depth-seven terminal bound.
    both = (p*p-path_error(2*w,q)-F(2*w,1 << 60)
            -2*(motion(q)[1][b]+F(46,10**17)+guard))
    freq = F(both,2*w)
    assert freq*10**15//1 == 7803
    print("Gap cutoff and union frequency floor (quadrillionths)",2*w,7803)


def local_checks():
    # At u=2 at most one omitted prime occurs; its limiting probability is log 2.
    cdf, stops = motion(1)
    log_lo = 2 * sum(F(1, (2*i+1)*ipower(3, 2*i+1)) for i in range(12))
    log_hi = log_lo + F(3, ipower(3, 25))
    assert stops[0] >= log_lo and max(stops[1:]) == 0
    assert cdf[0] >= 1-log_hi and min(cdf[1:]) == 1
    # Enumerate the killed reference transitions independently of the Bellman recursion.
    for ls in (1,2):
        total = 0
        for a,b,c in product(range(16),repeat=3):
            draws = (a,b,c)
            hit = any(r-l-sum(draws[l:r])>=2 for r in (2,3) for l in range(0,r,ls))
            if hit:
                total += WEIGHTS[a]*WEIGHTS[b]*WEIGHTS[c]
        # The DP stops at a successful checkpoint before a later killed transition.
        early = WEIGHTS[0]**2*(GRID-sum(WEIGHTS))
        assert 0 <= F(total+early,GRID**3)-reflected(3,2,2,ls) <= F(3,GRID)
    for t,b in product(range(12),range(1,12)):
        st = [max(0,t-i) for i in range(b+1)]
        expected = max(0,t-b) + F(1,1 << max(0,b-t))
        assert leakage(st,b)==expected
    for n,d in product(range(1,33,2),range(5)):
        hmax = n.bit_length()+d+4
        for cap in (F(1,2),F(3,4)):
            shared = sum(min(atom(n,h,cap),atom(n,h+d,cap)) for h in range(1,hmax))
            mass = sum(atom(n,h,cap) for h in range(1,hmax))
            assert shared*(1 << d)>=mass
    for shifts in product(range(-2,3),repeat=4):
        flux = [sum(int(i+s<=j)-int(i<=j) for i,s in enumerate(shifts)) for j in range(-3,6)]
        assert sum(z*z for z in flux)<=sum(d*d for d in shifts)
    print("Local recursion, leakage, clamping and squared-flux checks passed")


def main():
    audit()
    local_checks()
    d,upper = critical(750,26,34,6,12,25,6)
    assert d*10**9//1==386953985 and up(upper,10**9)==994447110
    assert up(recovery(22000,36,54,40),10**9)==1609059
    assert up(recovery(36000,37,57,30),10**9)==642566
    gap_certificate()
    ordinary()
    assert up(clamped(14),10**9)==506904887
    assert up(clamped(15),10**9)==502541799
    for k,ell,n,v,u,scale,floor in (
        (3,3,14,3,277,10**30,91243), (2,3,14,3,277,10**24,14),
        (1,3,14,3,277,10**20,5), (3,2,19,3,361,10**40,2622),
        (2,2,19,3,361,10**37,2813), (1,2,21,5,397,10**30,32),
    ):
        saving,distance,_ = packet_saving(n,v,u,k,ell)
        assert floor < saving*scale < floor+1
        print("Coupled saving",k,1 << ell,"distance",distance,"strict floor",F(floor,scale))
    print("All certificates passed")


if __name__ == "__main__":
    main()
