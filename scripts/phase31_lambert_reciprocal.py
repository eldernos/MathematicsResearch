"""Exact identities and directed certificates for the Phase 31 Lambert notes."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd, isqrt, lcm


def odd(n):
    return n // (n & -n)


def check_e4_sieve_weights():
    """Test the coprime Möbius inversion, the quadratic form, and the final margin."""
    g, h, mu = {1: F(1)}, {1: F(1)}, {1: 1}
    for p in (7, 11, 13, 17):
        for d in list(g):
            g[p*d] = g[d] * F(2, p)
            h[p*d] = h[d] * F(2, p-2)
            mu[p*d] = -mu[d]
    for level in (1, 13, 80, 105, 222):
        divisors = [d for d in g if d <= level]
        normalizer = sum(h[d] for d in divisors)
        weights = {}
        for d in divisors:
            coprime_sum = sum(h[m] for m in divisors if d*m <= level and gcd(d, m) == 1)
            weights[d] = mu[d]*h[d]*coprime_sum/(g[d]*normalizer)
        assert weights[1] == 1 and all(abs(w) <= 1 for w in weights.values())
        form = sum(v*w*g[lcm(d, e)] for d, v in weights.items() for e, w in weights.items())
        assert form == 1/normalizer
    kept = 1-F(1,128)-F(6,256)-F(8,512)
    coverage = kept**2 / (F(2,8192) + F(48,47)*F(35,32)**2)
    assert coverage == F(174887,235247)
    assert (coverage-F(1339116,2000000))/8192 > F(1,2**17)
    print("ordinary E(4): five exact sieve forms; occupied-window fraction", coverage)


def naf(n):
    weight = 0
    while n:
        if n % 2:
            n -= 2 - n % 4
            weight += 1
        n //= 2
    return weight


def window_mass(n, width):
    """Count binary windows meeting a set bit, with zero padding at both ends."""
    mask = 0
    for shift in range(width):
        mask |= n << shift
    return mask.bit_count()


def nonzero_digits(n, radix):
    count = 0
    while n:
        n, d = divmod(n, radix)
        count += d != 0
    return count


def kernel_masses(prime_limit=2000, exponent_limit=22, product_limit=1501):
    """Lower probability masses at scale 2^80. Every discarded path costs zero."""
    scale = 1 << 80
    weights = {1: scale}
    for p in range(2, prime_limit + 1):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        local = Counter()
        for e in range(exponent_limit + 1):
            local[odd(e + 1)] += F(p - 1, p**(e + 1))
        next_weights = Counter()
        for factor, prob in local.items():
            for value, weight in weights.items():
                if factor * value <= product_limit:
                    mass = weight * prob.numerator // prob.denominator
                    if mass:
                        next_weights[factor * value] += mass
        weights = next_weights
    # Bonferroni, sum_{n>P} 1/n^2 <= 1/P. Tail and finite primes independent.
    return {v: F(w * (prime_limit - 1), scale * prime_limit)
            for v, w in weights.items()}


def endpoints(x):
    return x.numerator * 10**6 // x.denominator, -((-x.numerator * 10**6) // x.denominator)


def check_lambert():
    for width in range(1, 9):
        for a in range(256):
            assert window_mass(a, width) == sum(
                nonzero_digits(a << j, 1 << width) for j in range(width))
            for b in range(32):
                assert window_mass(a+b, width) <= window_mass(a, width) + window_mass(b, width)
    # Verify NAF weights independently by the minimum-weight recurrence.
    minimal = [0, 1]
    for n in range(2, 4097):
        minimal.append(minimal[n//2] if n % 2 == 0
                       else 1 + min(minimal[n//2], minimal[n//2 + 1]))
        assert naf(n) == minimal[n]
    weights = kernel_masses()
    lower = lambda fun: sum(w * fun(v) for v, w in weights.items())
    c_upper = F(1339116, 10**6)
    mu_upper = F(207632693, 10**8)
    savings = lower(lambda v: v.bit_count() - naf(v))
    signed_low = 1 + lower(lambda v: naf(v) - 1)
    savings_hi = c_upper - signed_low
    signed_hi = c_upper - savings
    beta_hi = (mu_upper - 1)/2 - lower(lambda v: (v-1)//2 - (v.bit_length()-1))
    beta_lo = lower(lambda v: v.bit_length()-1)
    print("F2 probability retained (lower millionths)", endpoints(sum(weights.values()))[0])
    print("F2 saving, signed mean, mean floor-log (outward millionths)",
          (endpoints(savings)[0], endpoints(savings_hi)[1]),
          (endpoints(signed_low)[0], endpoints(signed_hi)[1]),
          (endpoints(beta_lo)[0], endpoints(beta_hi)[1]))
    print("F2 GF-77 E(64) four zeros (lower millionths)", endpoints(1-(c_upper+3*signed_hi)/6)[0])
    assert F(22143,10**6) <= savings <= savings_hi <= F(22364,10**6)
    assert beta_hi <= F(436088,10**6)
    published_bounds = {(2,3):197468, (2,6):598734, (3,4):141062, (3,6):427375,
                        (4,5):112799, (4,6):260666, (5,6):93985}
    for width in (2, 3, 4, 5):
        extra_hi = (mu_upper-1)/2 - lower(lambda v: (v-1)//2 - (window_mass(v,width)-width))
        for k in sorted({width+1, 6}):
            bound = 1 - (width+extra_hi)/k
            assert bound >= F(published_bounds[width,k],10**6)
            print("F2 zeros, stretch, lower millionths", width, k, endpoints(bound)[0])
    assert beta_hi < F(1, 2) and savings > F(1, 150)
    # Joint saving need not add over primes: 7*3=21 and 3*5=15.
    assert naf(7*3) == (7*3).bit_count()
    assert (3*5).bit_count() - naf(3*5) == 2
    for stretch in (3,5,6):
        limit = 96
        tau = [0]*(limit+1)
        for d in range(1, limit+1):
            for n in range(d, limit+1, d):
                tau[n] += 1
        prefix_bits = stretch*limit
        prefix = sum(tau[n] << (prefix_bits-stretch*n) for n in range(1,limit+1))
        radix = 1 << stretch
        # Sum_{j>=1} (limit+j)/radix^j encloses the rescaled true tail.
        tail_max = F(limit,radix-1)+F(radix,(radix-1)**2)
        for w in (2,3,4,5):
            bound = sum(window_mass(v,w) for v in tau)
            for carry in range(tail_max.__floor__()+1):
                assert window_mass(prefix+carry,w) <= bound+window_mass(carry,w)


def check_collision():
    # Exact Parseval counts on overlapping H-source windows with triangular shift weights.
    H = 16
    for end in (1024, 4096, 16384):
        omega = [0] * (end + 1)
        for p in range(2, end+1):
            if not omega[p]:
                for n in range(p, end+1, p):
                    omega[n] += 1
        q = [2*n-omega[n] for n in range(end+1)]
        pairs = 0
        for start in range(end//2, end-H+1):
            counts = Counter(q[start:start+H])
            energy = sum(r*r for r in counts.values())
            hits = sum(q[i] == q[j] for i in range(start, start+H)
                       for j in range(i+1, start+H))
            assert energy == H + 2*hits
            pairs += hits
        print("F1 finite window-pair totals", end, H, pairs)


def check_run_certificate():
    from phase29_constraint_synthesis import shift_polytope, simplex_min, verify_lp_optimal

    for r in range(2,6):
        words, _, eqs, rhs = shift_polytope(2,r)
        cost = [(r-1)*int(any(word))-r*int(any(word) and word[0] == 0) for word in words]
        status, val, primal, dual, multipliers = simplex_min(eqs,rhs,[],[],cost)
        assert status == "optimal" and val == 0
        verify_lp_optimal(eqs,rhs,[],[],cost,val,primal,dual,multipliers,f"short zero runs {r}")
    print("F2 exact GF-76 sharp stationary window certificates, lengths 2 through 5")


def check_dead_columns():
    sources = 2048
    tau = [0]*(sources+1)
    for d in range(1,sources+1):
        for n in range(d,sources+1,d):
            tau[n] += 1
    for k in (2,3,6):
        bits = Counter()
        anchors = set()
        for n in range(1,sources+1):
            value = tau[n]
            anchors.add(k*n-valuation(value,2))
            for i in range(value.bit_length()):
                if (value >> i) & 1:
                    bits[k*n-i] += 1
        assert all(bits[j] for j in anchors)
        last = k*sources
        carries = [0]*(last+1)
        digits = [0]*(last+1)
        for j in range(last,0,-1):
            carries[j-1], digits[j] = divmod(bits[j]+carries[j],2)
        end = last//2
        nondead = sum(bits[j]+carries[j] > 0 for j in range(1,end+1))
        assert nondead <= sum(bits[j] for j in range(1,end+1))+carries[end]-carries[0]
        width = 12
        witnessed = 0
        for j in range(1,end-width):
            if bits[j] == carries[j] == 0:
                assert digits[j] == 0
                if any(i in anchors for i in range(j+1,j+width+1)):
                    assert any(digits[j+1:j+width+1])
                    witnessed += 1
        print("F4 finite bit arrivals: k, cutoff, nondead, witnessed exits (with multiplicity)",
              k, end, nondead, witnessed)


def check_signed(k, blocks):
    q = 1 << k
    scale = q**(blocks+8)
    terms = blocks+8
    low = sum(scale // (q**j+1) for j in range(1, terms+1))
    lo = low // q**8
    assert lo == (low+terms+1) // q**8
    bits = format(lo, f"0{blocks*k}b")
    partial = F(0)
    certified = ones = changes = 0
    for m in range(blocks-1):
        top = (partial + F(1, q**m*(q-1))) * q**(m+2)
        bot = top - F(q**(m+2), q**(2*m)*(q*q-1))
        left = bot.__floor__()
        right = top.__ceil__()-1
        if left == right:
            pair = format(left % (q*q), f"0{2*k}b")
            assert bits[k*m:k*(m+2)] == pair
            certified += 1
            ones += pair[:k].count("1")
            changes += sum(a != b for a,b in zip(pair[:k], pair[1:k+1]))
        elif m >= 2:
            end = min(blocks, 2*m+1)*k
            assert len(set(bits[(m+2)*k:end])) <= 1
        partial += F(1, q**(m+1)+1)
    print("F3 k, two-block tests, certified, ones, transitions", k, blocks-1, certified, ones, changes)
    total = sum(a != b for a,b in zip(bits[:(blocks-1)*k], bits[1:]))
    assert 0 <= total-changes <= 2*k*(blocks.bit_length()+2)


def check_carry(stretch):
    limit = 4096
    tau = [0]*(limit+1)
    for d in range(1, limit+1):
        for n in range(d, limit+1, d):
            tau[n] += 1
    marks = Counter()
    for n in range(1, limit+1):
        v = (tau[n] & -tau[n]).bit_length()-1
        marks[stretch*n-v] += odd(tau[n])
    width = 3 if stretch == 2 else 8
    extra = 4
    # Right-to-left carry in the finite source sum supplies an independent crossing test.
    carries = [0]*(stretch*limit+1)
    for i in range(len(carries)-1, 0, -1):
        carries[i-1] = (marks[i]+carries[i])//2
    hits = missed = 0
    for j in range(2048):
        block = lambda pos, size: sum(marks[pos+i] << (size-i) for i in range(1, size+1))
        residue = block(j,width) % (1<<width)
        lower = (residue + (block(j+width,extra)>>extra)) >> width
        actual = (residue+carries[j+width]) >> width
        assert 0 <= lower <= actual
        modulus = 1 << (width+extra)
        rem = ((residue << extra) + block(j+width,extra)) % modulus
        for cut in (1,modulus//4,modulus):
            assert (actual-lower)*cut <= cut*(rem >= modulus-cut)+carries[j+width+extra]
        hits += lower
        missed += actual-lower
    print("F4 finite carry sums: k, width, extension, witnessed, missed",
          stretch, width, extra, hits, missed)


def check_stoneham():
    u = 1
    for k in range(1, 7):
        t = 3**k
        base = 3 << (2*t)
        V = base*u
        a = F(u, t << t)
        eps = F(1, 3*t << (3*t))
        eta = F(1, 9*t << (9*t))
        previous = F(0)
        for d in range(7):
            z = previous + (-eps)**d / a**(d+1)
            previous = z
            h = max(0,(2*d-1)*t)
            s = (V**(d+1) + (-1)**d)//(V+1)
            n = (3**max(0,k-d)*s) << (t if d == 0 else 0)
            mod = 3**max(0,d-k)*u**(d+1)
            assert z == F(n, mod << h) and gcd(n, mod << h) == 1
            assert s*(V+1) == V**(d+1)+(-1)**d
            for j in range(1, d+2):
                assert (s-sum((-1)**(d-i)*V**i for i in range(j))) % u**j == 0
            remainder = (-eps)**(d+1) / (a**(d+1)*(a+eps))
            assert 1/(a+eps)-z == remainder
            # The rest after eta is positive and smaller than eta at every k here.
            err_lo = 1/(a+eps+2*eta)-z
            err_hi = 1/(a+eps+eta)-z
            if d == 1:
                assert err_lo > 0
            else:
                assert err_hi < 0
            if d in (1, 2) and k >= 2:
                start = 2*t if d == 1 else 3*t
                length = 2*start
                rem = n * pow(2,start-h,mod) % mod
                peak = count = 0
                for j in range(1,length+1):
                    count += 8*rem < mod
                    peak = max(peak, abs(8*count-j))
                    rem = (2*rem) % mod
                print("F5 actual orbit: k, degree, length, [0,1/8) count, max |8C-m|",
                      k, d, length, count, peak)
            if d == 3 and k >= 3:
                lifted = z-eta/(a*a)
                numer = 3**(k-3)*((s << (2*t))-3*u*u)
                denom = u**4 << (7*t)
                assert (numer,denom) == (lifted.numerator,lifted.denominator)
                later = F(1, 27*t << (27*t))
                lo = 1/(a+eps+eta+2*later) - lifted
                hi = 1/(a+eps+eta) - lifted
                assert 0 < lo < hi < 100000*eps*eta
        if k >= 2:
            for power in (2,3,4):
                q = u**power
                v = 2*(t//3)+valuation(power,2)
                assert valuation(q-1,2) == v
                # Independently test short periods against the proved integer threshold.
                threshold = q*((1<<v)-1)+1
                residue = 1
                for m in range(1,threshold.bit_length()):
                    residue = residue*2 % q
                    assert residue != 1
        u = V+1


def check_euler():
    from phase25_euler_theta import euler_square

    for limit in (2000, 6000, 16000):
        coeff = euler_square(limit)
        support = [m for m in range(1,limit+1) if coeff[m]]
        # K in [2.17722061862,2.17722061865], GF-74.
        h = limit*10**11 // (217722061865*len(support))
        assert h == limit*10**11 // (217722061862*len(support))
        excess = Counter()
        for prev,m in zip([0]+support,support):
            excess[coeff[m]>0] += max(0, m-prev-h)
        assert sum(excess.values()) >= support[-1]-h*len(support)
        print("F6 N, cutoff, overshoots (+,-), sum bit lengths", limit, h,
              excess[True], excess[False], sum(abs(coeff[m]).bit_length() for m in support))


def valuation(n, p):
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def check_cube():
    # Mod 9 polynomial of all unordered triples after rescaling by 3^(a-1).
    terms = Counter()
    for row in combinations_with_replacement(range(1,11),3):
        m = sum(x**3 for x in row)
        if m > 36*27:
            continue
        orbit = (1,3,6)[len(set(row))-1]
        weight = F(27*orbit, 3**sum(valuation(x,3) for x in row))
        assert weight.denominator == 1
        terms[m] = (terms[m]+int(weight)) % 9
    terms = sorted((m,w) for m,w in terms.items() if w)
    residues = {a: sum(w*pow(4, (783-m)*27**(a-1),9) for m,w in terms if m <= 783)%9
                for a in (1,2,3)}
    assert all(r == 3 for r in residues.values())
    for a in (1,2,3):
        scale = 27**(a-1)
        for left, right, residue in ((783,820,3),(820,881,0),(881,946,6),
                                     (946,953,3),(953,972,0),(972,973,2)):
            assert all(sum(w*pow(4,(M-m)*scale,9) for m,w in terms if m<=M)%9 == residue
                       for M in range(left,right))
    for a in (1,2):
        for M in (783, 784, 800, 945, 971, 972):
            scale = 27**(a-1)
            actual = F(0)
            for row in combinations_with_replacement(range(1,10*3**(a-1)+1),3):
                m = sum(x**3 for x in row)
                if m > M*scale:
                    continue
                orb = (1,3,6)[len(set(row))-1]
                actual += F(3**(3*a)*orb*pow(4,M*scale-m,9),
                            3**sum(valuation(x,3) for x in row))
            assert actual.denominator == 1
            assert actual % 9 == sum(w*pow(4,(M-m)*scale,9) for m,w in terms if m<=M)%9
    print("F7 normalized mod 9 terms", terms, "first-drop residues", residues)


if __name__ == "__main__":
    check_lambert()
    check_run_certificate()
    check_collision()
    for blocks in (32,96,192):
        for k in (3,6):
            check_signed(k,blocks)
    for stretch in (1,2):
        check_carry(stretch)
    check_dead_columns()
    check_e4_sieve_weights()
    check_stoneham()
    check_euler()
    check_cube()
