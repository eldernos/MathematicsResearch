"""Exact arithmetic checks for the Phase 41 G/H note. Run without -O."""

import ast
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path


def audit():
    if not __debug__:
        raise RuntimeError("Replay requires assertions")
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    functions = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
    calls = functions | set("F Path RuntimeError abs all any enumerate gcd int isinstance isqrt lcm len list max min next pow print prod range set sorted sum tuple zip".split())
    methods = set("append bit_length dump get items parse read_text split walk".split())
    imports = {"fractions": {("Fraction", "F")}, "math": {(s, None) for s in ("gcd", "lcm", "prod", "isqrt")}, "pathlib": {("Path", None)}}
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant):
            assert isinstance(n.value, (int, str)) or n.value is None
        assert not isinstance(n, ast.Div)
        if isinstance(n, ast.Import):
            assert all(a.name == "ast" and a.asname is None for a in n.names)
        if isinstance(n, ast.ImportFrom):
            assert n.level == 0 and all((a.name, a.asname) in imports[n.module] for a in n.names)
        if isinstance(n, ast.Call):
            f = n.func
            assert (isinstance(f, ast.Name) and f.id in calls or
                    isinstance(f, ast.Attribute) and f.attr in methods), ast.dump(f)


# Binary depth, odd numerator, cutoff multiplier, logarithm coefficient.
NODES = ((6, -1, 25, 441), (6, 1, 25, 318), (7, -3, 25, -82),
         (9, -5, 18, -159), (10, 5, 16, -147), (15, 37, 13, -72))


def val(n, p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def ell(x, m):
    return sum((F((-1)**(r-1)*x**r, r) for r in range(1, m+1)), F(0))


def prefix(scale):
    return sum(a*ell(F(j, 2**k), int(h*scale)) for k, j, h, a in NODES)


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**i*x*determinant([r[:i]+r[i+1:] for r in rows[1:]])
               for i, x in enumerate(rows[0]))


def order(b, q):
    if q == 1:
        return 1
    assert gcd(b, q) == 1
    r, t = b % q, 1
    while r != 1:
        r, t = r*b % q, t+1
    return t


def frontier():
    primes = (3, 5, 7, 13)
    cols = []
    for k, j, h, a in NODES:
        vs = [val(2**k+j, p) for p in primes]
        assert prod(p**v for p, v in zip(primes, vs)) == 2**k+j
        cols.append([-k]+vs+[F(j, 2**k) if h == 25 else F(0)])
    rows = list(zip(*cols))
    assert [sum(c*a for c, (_, _, _, a) in zip(r, NODES)) for r in rows] == [1, 0, 0, 0, 0, 0]
    assert determinant(rows) == F(1, 128)
    for mask in range(1, (1 << len(NODES))-1):
        assert any(sum(r[i]*NODES[i][3] for i in range(6) if (mask >> i) & 1) for r in rows[:5])
    assert prefix(F(1, 25)) == 0
    assert prefix(F(1, 18)) > 0 and prefix(F(1, 16)) > 0
    assert sum(F(abs(a)*j*j, 2**k*(2**k-abs(j))) for k, j, h, a in NODES) < F(1, 2)
    slow = F(5, 512)**18
    assert all(F(abs(j), 2**k)**h < slow for k, j, h, a in NODES if k != 9)
    assert slow*2**120 < 1 and max(k*h for k, j, h, a in NODES) == 195
    y = prefix(1)
    depth = val(y.denominator, 2)
    q = y.denominator >> depth
    low = 2*sum(F(1, (2*r+1)*3**(2*r+1)) for r in range(100))
    high = low + F(3, 3**201)
    assert (low-y)*(high-y) > 0
    assert all(2**123*abs(z-y) < 1 < 2**124*abs(z-y) for z in (low, high))
    assert (q, depth, (y*2**120).numerator.bit_length(), order(2, q)) == (17017, 192, 206, 120)
    count = 0
    for n in range(1, 13):
        y = prefix(n)
        for p in range(isqrt(25*n)+1, 25*n+1):
            if p > 2 and all(p % d for d in range(2, isqrt(p)+1)):
                z = prefix(F(n, p))
                diff = p*y-z
                assert diff.denominator % p and diff.numerator % p == 0
                count += 1
    print("G1-G3: surviving band (0,18], exact residue tests", count,
          "step 1: precision 123, odd 17017, shifted depth 72, numerator bits 206, period 120")


def local_and_groups():
    for n in (6, 36, 216):
        y = ell(F(1, 2), n)+ell(F(1, 3), n)
        assert all(val(y.denominator, p) == n+val(n, p) for p in (2, 3))
    for n in range(1, 17):
        x = F(1, 6)
        assert ell(x, 2*n)+ell(-x, 2*n) == ell(-x*x, n)
    def_rows = [sum(a*F((-1)**(r-1)*F(j, 2**k)**r, r) for k, j, h, a in NODES)
                - F(2, r*64**r) for r in range(1, 33)]
    assert sum(def_rows[:6]) > 0 and all(z > 0 for z in def_rows[6:])
    assert sum(def_rows[:4]) > 0 and min(def_rows[4:6]) > 0
    assert 82*3**7 > (2+sum(abs(a) for k, j, h, a in NODES if k != 7))*2**7
    # Positive helper bank, including a nontrivial closure of the initial six rows.
    X = 6
    z = sum(def_rows[:X])
    before = z.denominator
    used = []
    for p in (5, 3):
        helpers = []
        for k in range(1, p, 2):
            m = p*k
            while m <= X*X:
                m *= 2
            helpers += [m, 2*m]
        for mask in range(1 << len(helpers)):
            selected = [m for i, m in enumerate(helpers) if (mask >> i) & 1]
            new = z+sum(F(1, m*64**m) for m in selected)
            if new.denominator % p:
                used += selected
                z = new
                break
        assert z.denominator % p
    assert before & (before-1) and not z.denominator & (z.denominator-1)
    # Large-prime branch of the subquadratic bank at X=256 and prime 157.
    p = 157
    H = 6*13
    T = 12*256*16
    stride = p
    while stride*H <= T:
        stride *= 2
    labels = {k*pow(64, stride*k, p) % p for k in range(H, 2*H)}
    half = len(labels)//2
    assert 2*H <= p and stride*(2*H-1) <= 4*T
    assert len(labels) > H//3 and half*(len(labels)-half)+1 >= p
    print("G4-G6: simultaneous 2,3 depths; exact equal-slope collapse; positive helpers", used)


WIDE = ((5,-1,24,-183), (5,1,24,18), (6,1,24,-180), (7,-3,24,-172),
        (8,-3,24,-18), (8,-1,24,174), (8,5,24,-360), (10,1,12,174),
        (14,15,12,9), (15,-9,11,-174), (15,31,12,180), (16,29,11,174))


def wider_frontier():
    values = [(F(j, 2**k), h, a) for k, j, h, a in WIDE]
    assert prod((1+x)**a for x, h, a in values) == 2
    # Meet in the middle: exclude every nonempty zero-log subpacket.
    sides = []
    for half in (values[:6], values[6:]):
        sides.append([prod((1+x)**a for i, (x, h, a) in enumerate(half) if mask >> i & 1)
                      for mask in range(64)])
    assert sum(u*v == 1 for u in sides[0] for v in sides[1]) == 1
    assert sum(a*x for x, h, a in values if h == 24) == 0
    assert sum(a*ell(x, h//12) for x, h, a in values) == F(18573, 32768)
    assert sum(F(abs(a)*abs(x)**(1+h//11), 1-abs(x)) for x, h, a in values) < F(1, 2)
    # At every t <= 1/10, all schedules with one bit of termwise precision
    # include at least this many terms at each node.
    residual = F(0)
    for x, h, a in values:
        m = 0
        while abs(x)**(m+1)*2**10 >= 1:
            m += 1
        residual += F(abs(a)*abs(x)**(m+1), (m+1)*(1-abs(x)))
    assert residual < F(1, 2)
    shallow = [a*F(j,2**k) for k,j,h,a in WIDE if k < 8]
    assert all(sum(y for i,y in enumerate(shallow) if mask >> i & 1)
               for mask in range(1, 1 << len(shallow)))
    assert max(abs(x)**h for x, h, a in values) == F(1, 2**120)
    tied = [(x, h, a) for x, h, a in values if abs(x)**h == F(1, 2**120)]
    assert all(h % 2 == 0 for x, h, a in tied)
    assert sum(F(a*x, h*(1+x)) for x, h, a in tied) > 0
    assert max(k*h for k, j, h, a in WIDE) == 192
    assert sum(F(a,h) for k,j,h,a in WIDE if k*h == 192) == F(-17,2)
    y = sum(a*ell(x, h) for x, h, a in values)
    q = y.denominator >> val(y.denominator, 2)
    assert (q, val(y.denominator, 2), (2**120*y).numerator.bit_length(), order(2,q)) == (1155,193,203,60)
    low = 2*sum(F(1, (2*r+1)*3**(2*r+1)) for r in range(100))
    assert all(2**121*abs(z-y) < 1 < 2**122*abs(z-y) for z in (low, low+F(3,3**201)))
    assert (low-y)*(low+F(3,3**201)-y) > 0
    print("G1-G4: twelve-node full odd rate 1/10, shifted limsup 3/5, step 1 period 60")


def ceil_log(b, n):
    r, x = 0, 1
    while x < n:
        r, x = r+1, x*b
    return r


MIXED = (
    (3, 23, 7, 6, -180), (3, 26, -103, 6, 360),
    (1, 5, -1, 24, -363), (1, 5, 1, 24, 378),
    (1, 6, -1, 24, -360), (1, 6, 1, 24, -1440),
    (1, 7, -3, 24, 368), (1, 8, -3, 24, -378),
    (1, 8, -1, 24, 534), (1, 10, 1, 12, 174),
    (1, 14, 15, 12, 369), (1, 15, -9, 11, -174),
    (1, 15, 7, 10, -360), (1, 16, 29, 11, 174),
)


def mixed_frontier():
    values = [(F(j, d*2**k), h, a) for d,k,j,h,a in MIXED]
    assert prod((1+x)**a for x,h,a in values) == 2
    # The empty subset supplies the unique product-one subset.
    halves = [[prod((1+x)**a for i,(x,h,a) in enumerate(half) if mask >> i & 1)
               for mask in range(1 << len(half))] for half in (values[:7], values[7:])]
    reciprocals = {F(1,u) for u in halves[0][1:]}
    assert 1 not in reciprocals and 1 not in halves[1][1:]
    assert not any(v in reciprocals for v in halves[1])
    assert sum(a*x for x,h,a in values if h == 24) == 0
    assert sum(F(abs(a)*abs(x)**(h//12+1),1-abs(x)) for x,h,a in values) < F(1,2)
    assert max(abs(x)**h for x,h,a in values) == F(1,2**120)
    assert all(h % 2 == 0 for x,h,a in values if abs(x)**h == F(1,2**120))
    assert sum(F(a*x,h*(1+x)) for x,h,a in values if abs(x)**h == F(1,2**120)) == F(2738381,2796200)
    assert max(k*h for d,k,j,h,a in MIXED) == 192
    assert sum(F(a,h) for d,k,j,h,a in MIXED if k*h == 192) == F(13,2)
    assert sum(F(a,h) for d,k,j,h,a in MIXED if d == 3) == 30
    assert sum(F(9,8)**r * F(1,prod(range(1,r+1))) for r in range(6)) > 3
    y = sum(a*ell(x,h) for x,h,a in values)
    q = y.denominator >> val(y.denominator,2)
    assert (q,val(y.denominator,2),(2**120*y).numerator.bit_length(),order(2,q)) == (93555,193,209,1620)
    n = 36
    y = sum(a*ell(x, n*h) for x, h, a in values)
    assert val(y.denominator, 2) == 192*n+val(n, 2)+1
    assert val(y.denominator, 3) == 6*n+val(n, 3)-1
    print("G3-G4: mixed good rate 1/10; synchronized exceptional 3-slope 6 and binary slope 192")


def floor_log(b, n):
    return ceil_log(b, n+1)-1


def gaps():
    # Compute floor(b^L S_next) from the previous cleared residue, modulo b^(L-L0).
    for b, c, d, p, s in ((5, 3, 5, 7, 1), (16, 3, 16, 3, 1), (6, 1, 2, 5, 2)):
        L0, y = 1, F(c, d)
        for j in range(4):
            M = p**j
            L = p*L0
            Q = p**(s*j)
            r = (b**L0*Q*y)
            assert r.denominator == 1
            r = r.numerator % Q
            num = p**s*b**(L-L0)*r + c**(p*M)*(b**L//d**(p*M))
            y += F(c**(p*M), d**(p*M)*Q*p**s)
            quotient, modulus = num//(Q*p**s), b**(L-L0)
            assert quotient % modulus == int(b**L*y) % modulus
            if c % p:
                assert val((b**L*y).denominator, p) == s*(j+1)
            else:
                assert (b**L*y).denominator == 1
            L0 = L
    assert 5**7 > 3**10 and 16**2 > 3**5
    print("H1-H2: 12 uncovered-window integers, unit poles and BA-111 integral resets")


def block_constants(b, p, K, length):
    S = K+length
    M = [m for m in range(K+1, S+1) if m % p and (b == 2 or m % 2)]
    if not M:
        return None
    witness = next(q for q in range(2, S+8) if q != p and (b == 2 or q != 2)
                   and all(q % d for d in range(2, isqrt(q)+1))
                   and sum(val(m, q) == max(val(u, q) for u in M) for m in M) == 1)
    D = lcm(*M)
    C = D//b**val(D, b)
    T = order(b, C)
    A, B = 0, 0
    # Work modulo a power larger than the archimedean norm bound.
    for w in range(S, p*S):
        offsets = [floor_log(p, w//m) for m in M]
        U = max(offsets)
        size = 2*len(M)*D*p**U
        exponent = ceil_log(p, size**2+1)
        mod = p**exponent
        omega = pow(pow(b, -1, mod), p**exponent, mod)
        z = sum((1 if b == 2 else 2)*(D//m)*p**(U-e)*pow(omega, m, mod)
                for m, e in zip(M, offsets)) % mod
        assert z
        v = val(z, p)
        A, B = max(A, v-U), max(B, U)
        k = max(1, v+1)
        # Independently accumulate the scaled prefix modulo p^(k+U+1).
        modulus = p**(k+U+1)
        inv = pow(b, -1, modulus)
        residue = sum((1 if b == 2 else 2)*(D//m)*p**(k+U-i)*pow(inv, m*p**i, modulus)
                      for m, e in zip(M, offsets) for i in range(k+e+1)) % modulus
        assert residue and val(residue, p) == v
    return witness, T, A, B


def block_replay():
    for b, p in ((2, 3), (3, 5)):
        assert order(b, p*p) == p*(p-1)
        checked = 0
        for K in range(12):
            for length in range(1, 6):
                result = block_constants(b, p, K, length)
                if result:
                    checked += 1
        example = block_constants(b, p, 12, 4)
        q, T, A, B = example
        J = 1024
        assert J >= max(128, 16, 8*(A+2), 2*B)
        assert 100*p*p*(T+1)*(J+2)**3*100 < p**(J//16)
        print("H3-H4: radix", b, "nonempty blocks", checked, "(12,16] q,T,A,B", example,
              "uniform discrepancy < 1/100 from N=16*p^1024")


if __name__ == "__main__":
    audit()
    frontier()
    wider_frontier()
    mixed_frontier()
    local_and_groups()
    gaps()
    block_replay()
