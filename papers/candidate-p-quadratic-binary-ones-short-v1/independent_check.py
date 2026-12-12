"""Exact replay for the short paper. Python 3.10+, no third-party imports.
The numerical witness is the verbatim table in paper.tex, not a Lean import.
"""
from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path
from itertools import product
from string import digits, ascii_uppercase, ascii_lowercase


def check(test, message):
    if not test:
        raise ArithmeticError(message)


def root_test(s, p, n=256):
    # Roots (s +/- sqrt(delta))/2. Strict inequalities certify every floor.
    delta = s*s-4*p
    check(delta >= 5 and isqrt(delta)**2 < delta, "not irrational")
    q = isqrt(delta)
    a = (s+q)//2
    b, c = 2*a-s, s*a-a*a-p
    check((b, c) == (2-s, 1) and a == 1, "translated equation")
    prev, prev_neg = a, s-a-1
    bits, pref = [0], [0]
    support = []
    for i in range(1, n+1):
        z, d = s << i, delta << (2*i)
        v, w = (z+isqrt(d))//2, (z-isqrt(d)-1)//2
        check(0 <= 2*v-z and (2*v-z)**2 < d < (2*v+2-z)**2, "upper floor")
        check(0 <= z-2*w-2 and (z-2*w-2)**2 < d < (z-2*w)**2, "lower floor")
        bit = v-2*prev
        check(bit in (0, 1) and bit+w-2*prev_neg == 1, "complement")
        prev, prev_neg = v, w
        bits.append(bit)
        pref.append(pref[-1]+bit)
        if bit:
            support.append(i)
    # Direct enumeration, including the diagonal and both orders.
    r = [0]*(2*n+1)
    for i, j in product(support, repeat=2):
        r[i+j] += 1
    check(sum(r) == len(support)**2, "pair mass")
    t, prefix_mass, defect = c, [0], [0]
    for j in range(1, n+1):
        check(r[j] == sum(bits[i]*bits[j-i] for i in range(1, j)), "column")
        check(r[j] % 2 == (bits[j//2] if j % 2 == 0 else 0), "parity")
        t = 2*t-r[j]-b*bits[j]
        # Recompute the exact scaled polynomial remainder by truncation.
        integer = sum((r[k]+b*bits[k]) << (j-k) for k in range(1, j+1))
        check(t == (c << j)-integer and 1 <= t <= pref[j]+b+2, "carry")
        prefix_mass.append(prefix_mass[-1]+r[j])
        defect.append(defect[-1]+abs(r[j]-2))
        allowance = (8+2*b)*pref[j]+2*b+5
        for l in range(j):
            excess = prefix_mass[j]-prefix_mass[l]-2*(j-l)
            check(defect[j]-defect[l] <= 3*excess+2*allowance, "interval")
    print(f"s={s}, p={p}, B={b}, C={c}: {n} bits, {pref[-1]} ones, "
          f"{prefix_mass[n]} pairs through cut, {n*(n+1)//2} intervals")


def endpoint():
    # c < 8/5, (2-sqrt(2))c < 1, incidence and energy budgets.
    check(8/Q(25, 8) == Q(8, 5)**2 and 7*7 < 2*5*5 and Q(8, 5)*Q(3, 5) < 1, "column cap")
    check(Q(8, 5) < Q(7, 4)*(1-Q(8, 125)), "incidence")
    check(Q(19, 10)-Q(7, 4) == Q(3, 20), "energy gap")
    check(5*20 < 40*3, "packing")
    check(40**2*3 < 70**2 and 70**4 < 30**5, "endpoint")
    check(2**3*5**5 < 8**5 and 6*Q(5, 3)*Q(8, 5)*30 == 480, "strict excess")
    check(2*Q(23, 20) == Q(23, 10) > Q(2119, 1000) > 2, "coefficients")


# Fixed point cosine enclosures, including all rounding, in units of 1/S.
S, M = 10**18, 4096
P = 3141592653589793238
E = 100


def arctan(n, length):
    return sum(Q((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(length))


def cosine_table():
    lo = 16*arctan(5, 16)-4*arctan(239, 17)
    hi = 16*arctan(5, 17)-4*arctan(239, 16)
    check(P < lo*S < hi*S < P+1 and lo > Q(25, 8) and hi**2 < 10, "Machin")
    check(Q(8, 5)**26*S < factorial(26), "Taylor")
    # The argument x/S differs by <2/S. First recurrence factor
    # <= 1.28, all later ones < 1/4. Each integer division loses <1.
    quarter = []
    for j in range(8*M+1):
        x = P*j//(16*M)
        value = term = S
        for i in range(2, 25, 2):
            term = -term*x*x//(S*S*i*(i-1))
            value += term
        quarter.append(value)
    half = quarter + [-v for v in reversed(quarter[:-1])]
    return half + half[-2:0:-1]


def decode(s, size):
    alphabet = digits+ascii_uppercase+ascii_lowercase
    check(len(s) % size == 0, "bad field")
    for start in range(0, len(s), size):
        value = 0
        for char in s[start:start+size]:
            value = 62*value+alphabet.index(char)
        yield value


def read_rows():
    src = Path(__file__).with_name("paper.tex").read_text(encoding="utf8")
    raw = src.split(r"\begin{verbatim}")[1].split(r"\end{verbatim}")[0].strip()
    for line in raw.replace("\n         ", "").splitlines():
        sector, terms = line.split()
        arcs = [divmod(i, 17) for i in decode(sector, 2)]
        terms_out = []
        for code in decode(terms, 6):
            code, w = divmod(code, 65536)
            code, a = divmod(code, 153)
            f, k = divmod(code, 9)
            terms_out.append((f, k, a-32, w))
        yield arcs, terms_out


def cover(rows):
    # Each mask identifies rows containing the entire closed cell.
    masks = []
    for j in range(4):
        axis = set()
        for i in range(64):
            mask = 0
            for r, (arcs, _) in enumerate(rows):
                if j >= len(arcs) or (i-arcs[j][0]+arcs[j][1]) % 64 < 2*arcs[j][1]:
                    mask |= 1 << r
            axis.add(mask)
        masks.append(axis)
    for a, b, c, d in product(*masks):
        check(a & b & c & d, "uncovered cell")


def maximum(waves, length, cos):
    # (frequency, phase, lower coefficient, upper coefficient).
    # Mesh evaluation is entirely integer. Error includes rounding the
    # coefficient down, the cosine table and the secant interpolation.
    err = Q(0)
    grid = [0]*(length*M+1)
    for f, phase, lo, hi in waves:
        check(lo <= hi, "interval orientation")
        v = lo*S//1
        err += hi-Q(v, S)+Q(abs(v)*E, S*S)
        err += max(abs(lo), abs(hi))*Q(10*f*f, 8*16**2*M**2)
        j = -(M//4)*phase
        for i in range(len(grid)):
            grid[i] += v*cos[j % (32*M)]
            j += f
    return Q(max(grid), S*S)+err


def upper(row, cos):
    arcs, terms = row
    check(1 <= len(arcs) <= 4 and all(c < 64 for c, h in arcs), "arc")
    d = Q(3, 20)
    cost = Q(0)
    diff, residual = [], []

    def cp(a):
        return cos[(a*(M//4)) % (32*M)]

    for f, k, a, w in terms:
        check(0 < f <= 272 and w > 0, "frequency or weight")
        w = Q(w)
        phase = a
        sign = {0:-1, 1:-1, 2:1, 5:0, 7:-1, 8:1}[k]
        diff.append((f, 0, sign*w, sign*w))
        if k in (0, 1, 5, 8):
            check(f % 32 == 0, "harmonic")
        else:
            check(f % 32 != 0, "nonharmonic")
            phase = 2*f+64*(f//32)
            sine = cp(32-2*(f % 32))
            low = Q(32*(sine-E), f*(P+1))
            high = Q(32*(sine+E), f*P)
            check(0 < low <= high, "radius")
        if k == 0:
            cost += w*d
            continue
        if k in (1, 5):
            c, h = arcs[f//32-1]
            if k == 1:
                check(a == 2*c and h < 16, "secant")
                check(cp(2*h) > E, "secant denominator")
                lo, hi = w*S/(cp(2*h)+E), w*S/(cp(2*h)-E)
            else:
                check(abs(a-2*c) == 2*(16-h), "boundary")
                lo = hi = w
        elif k == 7:
            check(a > 0, "tangent")
            u = Q(a, 64)
            cost += w*(high**2+d*d+u*u)/(2*u)
            lo, hi = w*low/u, w*high/u
        else:
            if k == 2:
                check(abs(a) <= 32, "projection")
                phase -= a
                cost -= w*low*max(0, cp(a)-E)/S
            lo = hi = -w
        residual.append((f, phase, lo, hi))
    return cost+(1+d)*maximum(diff, 1, cos)+d*maximum(residual, 2, cos)


if __name__ == "__main__":
    root_test(0, -2)
    root_test(1, -1)
    endpoint()
    rows = list(read_rows())
    check(len(rows) == 24 and sum(len(t) for _, t in rows) == 428, "table")
    cover(rows)
    cos = cosine_table()
    bounds = [upper(row, cos) for row in rows]
    print("24 rows, 428 terms, 64^4 closed cells, mesh 1/%d" % M)
    print("upper bounds rounded up (millionths):", *[-((-b*10**6)//1) for b in bounds])
    check(max(bounds) < -Q(3, 8), "insufficient grid margin")
    print("PASS: exact finite checks and endpoint constants")
