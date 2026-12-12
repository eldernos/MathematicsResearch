"""Exact replay for Phase 51, lane W1-DE. Run with python -B and -B -O."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial, isqrt


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def valuation(n):
    need(n != 0, "valuation at zero")
    return (n & -n).bit_length() - 1


def stoneham():
    for base, prime in ((3, 5), (2, 3)):
        prefix = Fraction()
        last = []
        for k in range(1, 6):
            q = prime**k
            denominator = q * base**q
            prefix += Fraction(1, denominator)
            s, power = 0, 1
            while power < denominator:
                s += 1
                power *= 6
            guard = Fraction(2 * 6**q, prime * q * base**(prime*q))
            head = prefix * 6**q
            need(int(head) == int(head + guard), "endpoint guard")
            m = min(q - s, 33)
            if m < 1:
                continue
            modulus = 6**m
            word = int(head) % modulus
            if base == 3:
                rho = (-pow(2, q-2, q)) % q
                need((q*word + rho - pow(2, q, modulus)) % modulus == 0, "dictionary")
                if last:
                    old_q, old_rho, old_word, depth = last
                    a, rem = divmod(rho-old_rho, old_q)
                    need(rem == 0 and 0 <= a < 5, "lift digit")
                    for r in range(depth):
                        width = depth-r
                        mod = 6**depth
                        forcing = ((pow(2, q, mod)-pow(2, old_q, mod))*pow(old_q,-1,mod)) % mod
                        low = 6**r
                        num = old_word%low - 5*(word%low) - a + forcing%low
                        carry, rem = divmod(num, low)
                        need(rem == 0 and -4 <= carry <= 1, "slice carry")
                        need((5*(word//low)-old_word//low-carry-forcing//low) % 6**width == 0, "slice")
                last = [q, rho, word, m]
            else:
                num = pow(3, q-k-m, 2**m)
                need(word == 3**m*num, "binary Stoneham CRT")
    print("actual Stoneham endpoints k=1..5; positive-width dictionaries and offset carries passed")


def forcing_phases():
    for m in range(4, 10):
        p = 3**m
        period = 2*(p//3)
        phases = []
        for x in range(1, p):
            if x%3:
                # U=-2 removes the parity ambiguity in representatives of x.
                residue = (pow(-2, x, p)-pow(-2, 5*x, p))*pow(x,-1,p) % p
                phases.append(residue*pow(2,-m,p) % p)
        actual = []
        x = pow(5, m)
        for _ in range(period):
            exp = x % period
            # exp is sufficient modulo 3^m; powers vanish modulo 2^m.
            raw = (pow(2, 5*exp, p)-pow(2, exp, p))*pow(x,-1,p) % p
            actual.append(raw*pow(2,-m,p) % p)
            x = 5*x % (period*p)
        need(Counter(actual) == Counter(phases), "CRT phase histogram")
        minimal = 2*3**(m-3)
        need(actual == actual[:minimal]*(period//minimal), "period")
        for divisor in (2,3):
            step = minimal//divisor
            need(actual != actual[:step]*(period//step), "least period")
    for m in range(3, 15):
        period = 2**(m-2)
        exps = [(pow(3,k,period)-k)%period for k in range(period)]
        need(len(set(exps)) == period, "permutation of exponents")
        need({pow(3,e-m,2**m) for e in exps} ==
             {u for u in range(2**m) if u%8 in (1,3)}, "exact other Stoneham grid")
    print("complete CRT periods: ternary depths 4..9, dyadic depths 3..14")


def character_fibres():
    # A finite cyclotomic sum at 3^m vanishes if residue counts occur
    # equally at j, j+3^(m-1), j+2*3^(m-1). No complex evaluation.
    weights = (1, -2, 3)
    counts = []
    for m in (8, 9, 10, 11):
        p = 3**m
        step = 3**((m+1)//2)
        period = 2*(p//3)
        unit = pow(2,-m,p)
        values = {}
        for x in range(1,p):
            if x%3 == 0:
                continue
            total = 0
            y = x
            first = pow(-2,y,p)
            for h in weights:
                second = pow(first,5,p)
                total += h*(first-second)*pow(y,-1,p)
                first = second
                y *= 5
            values[x] = total*unit%p
        cancelled = 0
        for z in range(1,step):
            if z%3 == 0:
                continue
            increments = (values[z+step]-values[z])%p
            orbit = [values[x] for x in range(z,p,step)]
            need(all((v-orbit[0]-t*increments)%p == 0 for t,v in enumerate(orbit)),
                 "linearization on complete character fibre")
            if increments:
                freq = Counter(orbit)
                need(all(freq[j] == freq[(j+p//3)%p] for j in freq),
                     "exact cyclotomic cancellation")
                cancelled += len(orbit)
        need(cancelled > 0, "nonconstant tested character")
        counts.append((cancelled,period))
    print("three-coordinate character (1,-2,3), exactly cancelled inputs/units:", counts)


def path_count():
    # Exhaust all paths for one allowed carry sequence at a small width.
    # Independently enumerate forcing words and initial states.
    mod = 36
    bad = {i for i in range(mod) if 0 not in divmod(i,6)}
    for carries in ((-4,1),(0,0)):
        total = 0
        for u,v in product(range(mod),repeat=2):
            for start in bad:
                mid = (start+u+carries[0])*pow(5,-1,mod)%mod
                end = (mid+v+carries[1])*pow(5,-1,mod)%mod
                total += int(mid in bad and end in bad)
        need(total == len(bad)**3, "counting paths by forced edges")
    print("carry-path count: two exhaustive width-2, three-row controls")


def pade():
    den = [1,1]
    num = [1,3]
    for k in range(1,401):
        for seq in (den,num):
            seq.append((4*k+2)*seq[-1]+seq[-2])
    qprev,qcur = 0,1
    qs = [1]
    for j in range(1,1204):
        a = 2*((j+1)//3) if j%3 == 2 else 1
        qprev,qcur = qcur,a*qcur+qprev
        qs.append(qcur)
    for k in range(1,401):
        minus,plus = (den[k+1]-den[k])//2,(den[k+1]+den[k])//2
        need((den[k],minus,plus) == tuple(qs[3*k-2:3*k+1]), "Euler interleaving")
        even = plus if k%2 else minus
        expected = 1+valuation(k+1) if k%2 else 2+valuation(k*(k+2))
        need(valuation(even) == expected, "exact even denominator valuation")
        need(num[k]*den[k-1]-num[k-1]*den[k] == 2*(-1)**(k-1), "determinant")
    f = factorial(13)
    coeff = [-f]+[0]*12
    poly = [1,8]
    for ell in range(2,14):
        for j, val in enumerate(poly):
            coeff[j] += (-1)**ell*(f//factorial(ell))*val
        poly = [(1-ell**2)*a+8*b for a,b in zip(poly+[0],[0]+poly)]
    need([c%8192 for c in coeff] == [4096]+[0]*12, "universal odd-n certificate")
    lo = sum((Fraction(1,factorial(i)) for i in range(15)),Fraction())
    hi = lo+Fraction(2,factorial(15))
    for n, run in ((2,2),(5,6)):
        def bitrun(value):
            bits = (int(value*2**(n+8))%256)
            digits = format(bits,"08b")
            return len(digits)-len(digits.lstrip(digits[0]))
        need(int(lo*2**(n+8)) == int(hi*2**(n+8)), "e guard")
        need(bitrun(lo) == run, "e small runs")
    need(4*(11-4*hi) > Fraction(1,2), "q=4 dyadic error exceeds half")
    need(0 < 32*(87-32*hi) < 32*(87-32*lo) < Fraction(1,2),
         "q=32 uniquely improves half")
    print("Euler denominator pairs k=1..400; universal 13! polynomial modulo 8192; e run exceptions")


def pi_and_theta():
    lo = Fraction()
    for j in range(1,61):
        lo += Fraction(18, j*j*comb(2*j,j))
    term = Fraction(18,61**2*comb(122,61))
    hi = lo+4*term/3
    for scale, expected in ((1,314159265358979323846),(27,60459978807807261686)):
        def scaled_root(value):
            return isqrt((10**40*value.numerator)//(scale*value.denominator))
        need(scaled_root(lo) == scaled_root(hi) == expected, "squared interval digit test")
    for n in range(3,105):
        digits = [int(isqrt(i+1)**2 == i+1) for i in range(1,n+1)]
        h = isqrt(n+1)
        for width in range(1,n+1):
            gapcount = sum(max(2*r-width+1,0) for r in range(1,h))
            gapcount += max(n-(h*h-1)-width+1,0)
            direct = sum(not any(digits[i:i+width]) for i in range(n-width+1))
            need(gapcount == direct, "theta zero-word count")
    print("square intervals: 20 decimal places for pi and L(1,chi_-3); exact theta counts N=3..104")


if __name__ == "__main__":
    stoneham()
    forcing_phases()
    character_fibres()
    path_count()
    pade()
    pi_and_theta()
