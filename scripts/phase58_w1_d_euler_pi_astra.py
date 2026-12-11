"""Exact Phase 58 Euler column and hexadecimal common-origin certificates."""

import ast
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    forbidden = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Assert, ast.Div)), "forbidden syntax")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in forbidden, "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias)):
            for key in ("id", "attr", "name", "asname"):
                require(getattr(node, key, None) not in forbidden, "inexact name")


def ceildiv(n, d):
    return -((-n) // d)


def nearest(x):
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)


def centered(n, q):
    return (n + q // 2) % q - q // 2


def val(n, p):
    require(n != 0, "infinite valuation")
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def euler_columns():
    previous, current = (1, 0), (2, 1)
    k = 0
    while True:
        yield current
        k += 1
        a = 2 * ((k + 1) // 3) if k % 3 == 2 else 1
        h, q = current
        previous, current = current, (a * h + previous[0], a * q + previous[1])


def balanced(u):
    threshold = isqrt(isqrt(3 ** (3 * u)))
    columns = euler_columns()
    lower = next(columns)
    for upper in columns:
        if upper[1] > threshold:
            return lower, upper
        lower = upper


def box_row(columns, Q, B):
    (h, q), (j, v) = columns
    sign = h * v - j * q
    require(abs(sign) == 1 and B < q, "unimodular unique-box range")
    z = centered(sign * Q * pow(v, -1, q), q)
    w, rem = divmod(v * z - sign * Q, q)
    require(rem == 0 and (Q * h - z) % q == 0, "signed lattice")
    m = (Q * h - z) // q
    require((z, w) == (Q * h - m * q, Q * j - m * v), "both columns")
    fits = -B <= 2 * z < B and -B <= 2 * w < B
    return fits, z, w, m


def euler_checks():
    g = euler_columns()
    qs = [next(g)[1] for _ in range(1539)]
    for m in range(1, 513):
        a, b, c = qs[3*m-1:3*m+2]
        expected2 = ((2 + val(m * (m + 2), 2), 0, 0) if m % 2 == 0
                     else (0, 1 + val(m + 1, 2), 0))
        require(tuple(val(x, 2) for x in (a,b,c)) == expected2, "dyadic triple")
        for prime in (3, 5):
            expect = (val(m, prime) + val(m + 2, prime), val(m + 1, prime), 0)
            require(tuple(val(x, prime) for x in (a,b,c)) == expect, "odd triple")
    counts = []
    for r,s in [(1,s) for s in range(5)] + [(0,1)]:
        coeff = ((r,-r-2*s),(r-s,r+s),(2*r-s,-s))
        counts.append(sum((a*t + b) % 5 == 0 for a,b in coeff for t in (4,1,2,3,1)))
    require(counts == [3,3,1,3,2,3], "five-adic multiplicity")
    pade = [1] + [qs[3*j+1] for j in range(64)]
    comparisons = 0
    for j in range(1,65):
        for i in range(j-5,0,-5):
            det = pade[j]*pade[i-1]-pade[i]*pade[j-1]
            require(val(det,5) == val(j-i,5), "five-adic distance")
            comparisons += 1
    # Compare the signed box with exhaustive integer numerators on small cells.
    g = euler_columns()
    pair = next(g), next(g)
    samples = successes = 0
    for _ in range(8):
        pair = pair[1], next(g)
        h,q = pair[0]
        j,v = pair[1]
        for B in range(1,min(30,q)):
            for Q in range(1,101):
                hits = [m for m in range(Q*h//q-1, Q*h//q+3)
                        if -B <= 2*(Q*h-m*q) < B and -B <= 2*(Q*j-m*v) < B]
                fits,z,w,m = box_row(pair,Q,B)
                require(hits == ([m] if fits else []), "exhaustive signed box")
                samples += 1
                successes += fits
    require(0 < successes < samples, "box was exercised in both directions")
    print("Euler valuation triples", 512, "primes", 2, 3, 5, "five counts", *counts)
    print("five-adic distances", comparisons, "signed boxes", samples, "nonempty", successes)


def guarded_controls():
    path = Path(__file__).with_name("phase57_w2_ex_euler_disc_sol.py")
    source = path.read_bytes()
    require(sha256(source).hexdigest() ==
            "6871b9cbd1011c1aa8ed62b21eb161c27912918b4ed7fb655d659cc8ee9a9c30",
            "BA-264 source revision")
    audit(source)
    spec = spec_from_file_location("ba264_reference", path)
    old = module_from_spec(spec)
    spec.loader.exec_module(old)
    compared = []

    def compare(interval, p, u):
        carry, qb, vb = reference(interval,p,u)
        B, Q = 3**(u-p), 2*3**u
        own = old.column_pair(interval,isqrt(isqrt(3**(3*u))))
        # BA-264 need not have B < q on its own columns. Its exact forward
        # check applies without that restriction.
        m = old.floor_and_errors(interval,Q)[0]
        require(all(centered(-carry*q,B) == Q*h-m*q for h,q in own), "own projection")
        pair = balanced(u)
        fits,z,w,_ = box_row(pair,Q,B)
        require(not fits and 2*abs(z) > B, "all carries excluded on Euler columns")
        # This lower bound also rules out the opposite choice at an exact tie.
        compared.append((p,u,(2*abs(z)//B).bit_length()-1))
        return carry,qb,vb

    reference = old.check_pair
    old.check_pair = compare
    old.test_controls()
    require(len(compared) == 6 and len(set(compared)) == 6, "six guards")
    print("all-carry rejection log2 lower bounds", *(x[2] for x in compared))


def finite_euler_digits():
    # A single factorial-series interval, evaluated by binary splitting.
    def block(a,b):
        if b-a == 1:
            return a,1
        m = (a+b)//2
        p,l = block(a,m)
        q,r = block(m,b)
        return p*q,l*q+r

    last = 65536
    fac,num = block(1,16385)
    # e is between 1 + num/fac and that value plus 1/(16384*fac).
    def digits(n,width,base):
        if width <= 24:
            out = bytearray(width)
            for i in range(width-1,-1,-1):
                n,out[i] = divmod(n,base)
            require(n == 0, "digit width")
            return out
        half = width//2
        q,r = divmod(n,base**half)
        return digits(q,width-half,base) + digits(r,half,base)

    for b in (2,3,5):
        width = last + 32
        scale = b**width
        lo = (b-1)*(fac+num)*scale
        value = lo//fac
        require(value == (lo*16384+(b-1)*scale)//(16384*fac), "certified digits")
        word = digits(value % scale,width,b)
        run = longest = 0
        # For p >= 64 a hit below threshold implies the next 31 digits of
        # (b-1)e are all zero or all b-1.
        for j in range(len(word)-1,63,-1):
            if word[j] in (0,b-1):
                run = run+1 if j+1 < len(word) and word[j] == word[j+1] else 1
            else:
                run = 0
            if j <= last:
                longest = max(longest,run)
        require(longest < 31, "long endpoint run")
        hits = []
        for p in range(64):
            den = b**(width-p)
            r = value % den
            # Whole rational cylinder [r/den,(r+1)/den]; distance is
            # 1-Lipschitz even at the antipode and at the circle origin.
            near = min(r,den-r)
            A = (b+1)**2 * b**p
            if A*(near+1)**2 < b*b*den*den:
                hits.append(p)
            else:
                require(A*max(0,near-1)**2 >= b*b*den*den, "exception boundary")
        print("base", b, "exceptional shifts through", last, hits,
              "maximum endpoint run from shifts 64 onward", longest)


def primes_through(n):
    return [p for p in range(2,n+1) if all(p % d for d in range(2,isqrt(p)+1))]


def coeff(k):
    return F(120*k*k+151*k+47,(8*k+1)*(2*k+1)*(8*k+5)*(4*k+3))


def atan_interval(a,b,m,unit):
    lo,hi = a*unit//b,ceildiv(a*unit,b)
    total_lo = total_hi = 0
    for j in range(m):
        d = 2*j+1
        left,right = lo//d,ceildiv(hi,d)
        if j % 2:
            total_lo -= right
            total_hi -= left
        else:
            total_lo += left
            total_hi += right
        lo,hi = lo*a*a//(b*b),ceildiv(hi*a*a,b*b)
    return total_lo,total_hi


def companion(P,t):
    q = (1 << (t+3))*P
    m = 2*ceildiv(t+4,4)
    unit = 1 << (t+24)
    a,c = atan_interval(q,2*q+1,m,unit)
    b,d = atan_interval(q*q,3*q*q+3*q+1,m,unit)
    return F(4*(a+b),unit),F(4*(c+d)+(unit >> t),unit)


def small_exact_companion(P):
    t = 8
    q = (1 << (t+3))*P
    m = 2*ceildiv(t+4,4)
    nodes = F(q,2*q+1),F(q*q,3*q*q+3*q+1)
    return 4*sum((-1)**j * x**(2*j+1)*F(1,2*j+1) for x in nodes for j in range(m))


def prime_data(p):
    if p % 8 == 1:
        return (p-1)//8,4
    if p % 8 == 5:
        return (p-5)//8,-1
    return (p-3)//4,-pow(2,-1,p)


def bbp_checks():
    N = 128
    primes = primes_through(4*N)
    heads,denoms = [],[]
    h,E = F(0),1
    for k in range(N):
        c = coeff(k)
        require(c == F(4,8*k+1)-F(2,8*k+4)-F(1,8*k+5)-F(1,8*k+6),
                "whole coefficient")
        h,E = 16*h+c,lcm(E,c.denominator)
        heads.append(h)
        denoms.append(E)
    t = 4*N + E.bit_length() + 12
    lo,hi = companion(prod(p for p in primes if p > 2),t)
    require(hi-lo < F(2,1 << t), "arctangent interval width")
    tail_length = ceildiv(E.bit_length(),4)+3
    error = F(4,15*16**tail_length)
    def tail(n):
        result = F(0)
        for k in range(tail_length,0,-1):
            result = (result+coeff(n+k))*F(1,16)
        return result
    tails = [tail(n) for n in range(N)]
    counts = [0,0]
    pairs = poles = 0
    norm_lower = F(0)
    for n in range(6,N-1):
        band = [p for p in primes if 3*(n+1) < p <= 4*n]
        if not band:
            continue
        E = denoms[n+1]
        R = prod(band)
        M,rem = divmod(E,R)
        require(rem == 0 and gcd(M,R) == 1, "common pole band")
        W = 0
        for p in band:
            k,w = prime_data(p)
            v = (E//p)*15*w*pow(16,n-k,p)
            W += (R//p)*pow(R//p,-1,p)*v
        W %= R
        slope = 15*16**n
        correction = tails[n]-tails[n+1]
        left = M*(slope*lo + correction-error) - F(W,R)
        right = M*(slope*hi + correction+error) - F(W,R)
        J = ceildiv(left.numerator,left.denominator)
        require(J == right.numerator//right.denominator, "unique lag integer")
        delta = F(W+J*R,E)
        require(delta == heads[n+1]-heads[n], "literal BBP lag")
        mid = delta-correction
        signed = mid-nearest(mid)
        require(abs(signed)+error < F(1,2), "signed circle representative")
        norm_lower += max(F(0),abs(signed)-error)
        if abs(signed)-error >= F(1,4):
            counts[int(signed > 0)] += 1
        else:
            require(abs(signed)+error < F(1,4), "threshold boundary")
        pairs += 1
        poles += len(band)
    print("pi prefix",N,"lag 1 prime-bearing pairs",pairs,"pole incidences",poles,
          "genuine signed hits (-,+)",*counts)
    print("certified lag mean lower bound in units of 1/100000", (100000*norm_lower)//N)

    full_primes = primes_through(8*N+5)
    grid_cases = []
    for width_den in (2,3):
        small_radius = 0
        for a in range(24,N):
            width = a//2 if width_den == 2 else 2*a//3
            b = a+width
            grid = denoms[a-1]
            for p in full_primes:
                if p > 3*a or (p <= b and 210 % p != 0):
                    while grid % p == 0:
                        grid //= p
            expected = prod(p**val(denoms[a-1],p) for p in (3,5,7))
            expected *= prod(p for p in full_primes if b < p <= 3*a)
            require(grid == expected, "maximal entry grid")
            small_radius += 16**(width-1) < 2*grid
        grid_cases.append(small_radius)
    print("maximal grids 104 entries per width; radius below one", *grid_cases)

    # One sparse target and a single entry adjustment on each adjacent packet.
    target = F(3) + sum(F(1,16**(1 << j)) for j in range(10))
    target_tail = F(2,16**1024)
    adjusted_E = 1
    old_adjustment = F(0)
    start,stop = 24,36
    packets = changes = 0
    strict_hits = 0
    for n in range(108):
        if n == start:
            entry = start
            mask = prod(p for p in primes if stop < p <= 3*start)
            require(denoms[n-1] % mask == 0, "entry lattice")
            factor = mask*16**n
            j = nearest(factor*(target-hi))
            require(j == nearest(factor*(target+target_tail-lo)), "entry lift")
            adjustment = F(j,mask)
            entry_delta = adjustment
            companion_mask = prod(p for p in primes
                                  if (p <= stop and 210 % p != 0) or
                                  any(3*r < p <= 4*r for r in range(n,stop)))
            require(gcd(mask,companion_mask) == 1, "whole packet exclusions")
            old_companion = small_exact_companion(companion_mask)
            new_companion = old_companion + entry_delta*F(1,16**n)
            require(gcd(new_companion.denominator,companion_mask) == 1,
                    "adjusted arctangent denominator")
            for r in range(n,stop):
                require(gcd(mask,prod(p for p in primes if 3*r < p <= 4*r)) == 1,
                        "companion pole exclusion")
            packets += 1
            start,stop = stop,3*stop//2
        else:
            adjustment = 16*old_adjustment
        adjusted_c = coeff(n)+adjustment-16*old_adjustment
        changes += int(adjusted_c != coeff(n))
        adjusted_E = lcm(adjusted_E,adjusted_c.denominator)
        require(adjusted_E == denoms[n], "literal coefficient lcm retained")
        for p in primes:
            if n >= 6 and 3*n < p <= 4*n:
                k,w = prime_data(p)
                total = p*(heads[n]+adjustment)
                require(total.numerator*pow(total.denominator,-1,p) % p ==
                        w*pow(16,n-k,p) % p, "same normalized pole")
        if n >= 24:
            require(heads[n]+adjustment-16**n*new_companion ==
                    heads[n]-16**n*old_companion, "exact signed interformula difference")
            scale = 16**n
            require(max(abs(scale*(target-hi)-adjustment),
                        abs(scale*(target+target_tail-lo)-adjustment))
                    <= F(16**(n-entry),2*mask), "entry rounding propagated")
            diff = 15*16**n*target
            require(abs(abs(diff-nearest(diff))-F(1,4)) > 15*16**n*target_tail,
                    "sparse target clearance")
            strict_hits += abs(diff-nearest(diff)) > F(1,4)
        old_adjustment = adjustment
    require(changes == packets, "only entry coefficients changed")
    print("control through 107 packets",packets,"changed coefficients",changes,
          "sparse lag-one hits on 24..107",strict_hits)


def main():
    audit(Path(__file__).read_bytes())
    euler_checks()
    guarded_controls()
    finite_euler_digits()
    bbp_checks()


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    main()
