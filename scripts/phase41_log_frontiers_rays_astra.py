"""Exact arithmetic checks for the Phase 41 G/H note. Run without -O."""

import ast
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path


def audit(source):
    if not __debug__:
        raise RuntimeError("Replay requires assertions")
    tree = ast.parse(source)
    functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    checked_power = functions["power"].body[-1].value if "power" in functions else None
    calls = set(functions) | set("AssertionError F Path RuntimeError abs all any enumerate gcd isinstance isqrt lcm len list max min next print prod range set sorted sum tuple type zip".split())
    methods = set("append bit_length dump get items parse read_text split walk".split())
    imports = {"fractions": {("Fraction", "F")}, "math": {(s, None) for s in ("gcd", "lcm", "prod", "isqrt")}, "pathlib": {("Path", None)}}
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant):
            assert isinstance(n.value, (int, str)) or n.value is None
        assert not isinstance(n, (ast.Div, ast.Pow))
        if isinstance(n, ast.Import):
            assert all(a.name == "ast" and a.asname is None for a in n.names)
        if isinstance(n, ast.ImportFrom):
            assert n.level == 0 and all((a.name, a.asname) in imports[n.module] for a in n.names)
        if isinstance(n, ast.Call):
            f = n.func
            if isinstance(f, ast.Name) and f.id == "pow":
                if n is checked_power:
                    assert not n.keywords and len(n.args) == 2
                    assert tuple(a.id for a in n.args if isinstance(a, ast.Name)) == ("base", "exponent")
                else:
                    assert len(n.args) == 3 and not n.keywords
                    assert not any(isinstance(a, ast.Starred) for a in n.args)
                    assert not (isinstance(n.args[2], ast.Constant) and n.args[2].value is None)
            else:
                assert (isinstance(f, ast.Name) and f.id in calls or
                        isinstance(f, ast.Attribute) and f.attr in methods), ast.dump(f)


def power(base, exponent):
    assert type(base) in (int, F) and type(exponent) is int and exponent >= 0
    return pow(base, exponent)


def weighted_factor(x, weight):
    factor = 1+x
    if weight < 0:
        factor = F(factor.denominator, factor.numerator)
    return power(factor, abs(weight))


def floor(q):
    return q.numerator // q.denominator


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
    return sum((F(power(-1, r-1)*power(x, r), r) for r in range(1, m+1)), F(0))


def prefix(scale):
    return sum(a*ell(F(j, 1 << k), floor(h*scale)) for k, j, h, a in NODES)


def determinant(rows):
    if not rows:
        return 1
    return sum(power(-1, i)*x*determinant([r[:i]+r[i+1:] for r in rows[1:]])
               for i, x in enumerate(rows[0]))


def order(b, q):
    if q == 1:
        return 1
    assert gcd(b, q) == 1
    r, t = b % q, 1
    while r != 1:
        r, t = r*b % q, t+1
    return t


def shifted_data(y, shift):
    shifted = y*(1 << shift)
    depth = val(shifted.denominator, 2)
    odd = shifted.denominator >> depth
    return odd, depth, shifted.numerator.bit_length(), order(2, odd)


def enclosed_precision(y):
    low = 2*sum(F(1, (2*r+1)*power(3, 2*r+1)) for r in range(100))
    high = low + F(3, power(3, 201))
    assert (low-y)*(high-y) > 0
    bits = tuple(floor_log(2, floor(F(1, abs(z-y)))) for z in (low, high))
    assert bits[0] == bits[1]
    return bits[0]


def frontier():
    primes = (3, 5, 7, 13)
    cols = []
    for k, j, h, a in NODES:
        numerator = (1 << k)+j
        vs = [val(numerator, p) for p in primes]
        assert prod(power(p, v) for p, v in zip(primes, vs)) == numerator
        cols.append([-k]+vs+[F(j, 1 << k) if h == 25 else F(0)])
    rows = list(zip(*cols))
    assert [sum(c*a for c, (_, _, _, a) in zip(r, NODES)) for r in rows] == [1, 0, 0, 0, 0, 0]
    assert determinant(rows) == F(1, 128)
    for mask in range(1, (1 << len(NODES))-1):
        assert any(sum(r[i]*NODES[i][3] for i in range(6) if (mask >> i) & 1) for r in rows[:5])
    assert prefix(F(1, 25)) == 0
    assert prefix(F(1, 18)) > 0 and prefix(F(1, 16)) > 0
    assert sum(F(abs(a)*j*j, (1 << k)*((1 << k)-abs(j))) for k, j, h, a in NODES) < F(1, 2)
    slow = power(F(5, 512), 18)
    assert all(power(F(abs(j), 1 << k), h) < slow for k, j, h, a in NODES if k != 9)
    assert slow*(1 << 120) < 1 and max(k*h for k, j, h, a in NODES) == 195
    y = prefix(1)
    step_one = (enclosed_precision(y), *shifted_data(y, 120))
    assert step_one == (123, 17017, 72, 206, 120)
    band_end = max(h for _, _, h, _ in NODES if prefix(F(1, h)))
    assert band_end == 18
    count = 0
    for n in range(1, 13):
        y = prefix(n)
        for p in range(isqrt(25*n)+1, 25*n+1):
            if p > 2 and all(p % d for d in range(2, isqrt(p)+1)):
                z = prefix(F(n, p))
                diff = p*y-z
                assert diff.denominator % p and diff.numerator % p == 0
                count += 1
    print(f"G1-G3: six-node surviving band (0,{band_end}], exact residue tests {count}")
    print("Six-node step 1 (precision, odd denominator, shifted depth, numerator bits, period):",
          step_one)


def local_and_groups():
    for n in (6, 36, 216):
        y = ell(F(1, 2), n)+ell(F(1, 3), n)
        assert all(val(y.denominator, p) == n+val(n, p) for p in (2, 3))
    for n in range(1, 17):
        x = F(1, 6)
        assert ell(x, 2*n)+ell(-x, 2*n) == ell(-x*x, n)
    def_rows = [sum(a*F(power(-1, r-1)*power(F(j, 1 << k), r), r) for k, j, h, a in NODES)
                - F(2, r*power(64, r)) for r in range(1, 33)]
    assert sum(def_rows[:6]) > 0 and all(z > 0 for z in def_rows[6:])
    assert sum(def_rows[:4]) > 0 and min(def_rows[4:6]) > 0
    assert 82*power(3, 7) > (2+sum(abs(a) for k, j, h, a in NODES if k != 7))*(1 << 7)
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
            new = z+sum(F(1, m*power(64, m)) for m in selected)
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
    print("G4 and G6: simultaneous 2,3 depths; exact equal-slope collapse; positive helpers", used)


WIDE = ((5,-1,24,-183), (5,1,24,18), (6,1,24,-180), (7,-3,24,-172),
        (8,-3,24,-18), (8,-1,24,174), (8,5,24,-360), (10,1,12,174),
        (14,15,12,9), (15,-9,11,-174), (15,31,12,180), (16,29,11,174))


def wider_frontier():
    values = [(F(j, 1 << k), h, a) for k, j, h, a in WIDE]
    assert prod(weighted_factor(x, a) for x, h, a in values) == 2
    # Meet in the middle: exclude every nonempty zero-log subpacket.
    sides = []
    for half in (values[:6], values[6:]):
        sides.append([prod(weighted_factor(x, a) for i, (x, h, a) in enumerate(half) if mask >> i & 1)
                      for mask in range(64)])
    assert sum(u*v == 1 for u in sides[0] for v in sides[1]) == 1
    assert sum(a*x for x, h, a in values if h == 24) == 0
    assert sum(a*ell(x, h//12) for x, h, a in values) == F(18573, 32768)
    assert sum(F(abs(a)*power(abs(x), 1+h//11), 1-abs(x)) for x, h, a in values) < F(1, 2)
    # At every t <= 1/10, all schedules with one bit of termwise precision
    # include at least this many terms at each node.
    residual = F(0)
    for x, h, a in values:
        m = 0
        while power(abs(x), m+1)*(1 << 10) >= 1:
            m += 1
        residual += F(abs(a)*power(abs(x), m+1), (m+1)*(1-abs(x)))
    assert residual < F(1, 2)
    shallow = [a*F(j, 1 << k) for k, j, h, a in WIDE if k < 8]
    assert [128*z for z in shallow] == [732, 72, -360, 516]
    assert all(sum(y for i,y in enumerate(shallow) if mask >> i & 1)
               for mask in range(1, 1 << len(shallow)))
    slow = max(power(abs(x), h) for x, h, a in values)
    precision_slope = floor_log(2, slow.denominator)
    assert precision_slope == 120 and slow == F(1, 1 << precision_slope)
    tied = [(x, h, a) for x, h, a in values if power(abs(x), h) == slow]
    assert all(h % 2 == 0 for x, h, a in tied)
    assert sum(F(a*x, h*(1+x)) for x, h, a in tied) > 0
    depth_slope = max(k*h for k, j, h, a in WIDE)
    assert depth_slope == 192
    assert sum(F(a,h) for k,j,h,a in WIDE if k*h == depth_slope) == F(-17,2)
    y = sum(a*ell(x, h) for x, h, a in values)
    step_one = (enclosed_precision(y), *shifted_data(y, precision_slope))
    assert step_one == (121, 1155, 73, 203, 60)
    band_end = max(h for _, h, _ in values if sum(a*ell(x, m//h) for x, m, a in values))
    odd_rate = F(band_end, precision_slope)
    shifted_rate = F(depth_slope-precision_slope, precision_slope)
    assert (odd_rate, shifted_rate) == (F(1, 10), F(3, 5))
    print("G1-G4: twelve-node full odd rate", odd_rate, "shifted depth limsup", shifted_rate)
    print("Twelve-node step 1 (precision, odd denominator, shifted depth, numerator bits, period):",
          step_one)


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
    values = [(F(j, d*(1 << k)), h, a) for d, k, j, h, a in MIXED]
    assert prod(weighted_factor(x, a) for x, h, a in values) == 2
    # The empty subset supplies the unique product-one subset.
    halves = [[prod(weighted_factor(x, a) for i, (x, h, a) in enumerate(half) if mask >> i & 1)
               for mask in range(1 << len(half))] for half in (values[:7], values[7:])]
    reciprocals = {F(1,u) for u in halves[0][1:]}
    assert 1 not in reciprocals and 1 not in halves[1][1:]
    assert not any(v in reciprocals for v in halves[1])
    assert sum(a*x for x,h,a in values if h == 24) == 0
    assert sum(F(abs(a)*power(abs(x), h//12+1), 1-abs(x)) for x, h, a in values) < F(1, 2)
    slow = max(power(abs(x), h) for x, h, a in values)
    precision_slope = floor_log(2, slow.denominator)
    assert precision_slope == 120 and slow == F(1, 1 << precision_slope)
    tied = [(x, h, a) for x, h, a in values if power(abs(x), h) == slow]
    assert all(h % 2 == 0 for x, h, a in tied)
    assert sum(F(a*x, h*(1+x)) for x, h, a in tied) == F(2738381, 2796200)
    binary_slope = max(k*h for d, k, j, h, a in MIXED)
    ternary_slope = max(h for d, k, j, h, a in MIXED if d == 3)
    assert (binary_slope, ternary_slope) == (192, 6)
    assert sum(F(a,h) for d,k,j,h,a in MIXED if k*h == binary_slope) == F(13,2)
    assert sum(F(a,h) for d,k,j,h,a in MIXED if d == 3) == 30
    assert sum(power(F(9, 8), r) * F(1, prod(range(1, r+1))) for r in range(6)) > 3
    y = sum(a*ell(x,h) for x,h,a in values)
    step_one = shifted_data(y, precision_slope)
    assert step_one == (93555, 73, 209, 1620)
    n = 36
    y = sum(a*ell(x, n*h) for x, h, a in values)
    assert val(y.denominator, 2) == binary_slope*n+val(n, 2)+1
    assert val(y.denominator, 3) == ternary_slope*n+val(n, 3)-1
    band_end = max(h for _, h, _ in values if sum(a*ell(x, m//h) for x, m, a in values))
    good_rate = F(band_end, precision_slope)
    assert good_rate == F(1, 10)
    print("G3-G4: mixed good rate", good_rate, "synchronized exceptional 3-slope",
          ternary_slope, "and binary slope", binary_slope)
    print("Mixed step 1 (odd denominator, shifted depth, numerator bits, period):", step_one)


def floor_log(b, n):
    return ceil_log(b, n+1)-1


def gaps():
    cases = ((5, 3, 5, 7, 1, 1), (16, 3, 16, 3, 1, 1), (6, 1, 2, 5, 2, 1),
             (12, -3, 8, 5, 1, 2), (12, -3, 8, 5, 1, 3))
    checked = 0
    for b, c, d, p, s, m in cases:
        primes = [l for l in range(2, d+1) if d % l == 0
                  and all(l % i for i in range(2, isqrt(l)+1))]
        tau = max(F(val(d, l), val(b, l)) for l in primes)
        ratio = F(d, abs(c))
        assert 1 < power(ratio, tau.denominator) < power(b, tau.numerator)
        assert power(b, tau.numerator) < power(ratio, p*tau.denominator)

        M, Q, r = m, 1, 0
        y = power(F(c, d), M)
        L0 = -floor(-tau*M)
        p_step = power(p, s)
        for j in range(4):
            M *= p
            L = -floor(-tau*M)
            modulus = power(b, L-L0)
            scale = power(b, L)
            denominator = power(d, M)
            assert scale % denominator == 0
            num = p_step*modulus*r + power(c, M)*(scale//denominator)
            Q *= p_step
            quotient, r = num//Q, num % Q

            y += F(power(c, M), denominator*Q)
            direct = scale*y
            assert quotient % modulus == floor(direct) % modulus
            cleared = Q*direct
            assert cleared.denominator == 1 and r == cleared.numerator % Q
            if c % p:
                assert direct.denominator == Q == power(p, s*(j+1))
            else:
                assert direct.denominator == 1
            if c < 0 and m % 2:
                assert direct < 0 and direct.denominator > 1  # Flooring changes the digit slab.
            L0 = L
            checked += 1
    assert power(5, 7) > power(3, 10) and power(16, 2) > power(3, 5)
    print(f"H1-H2: {checked} singleton uncovered-window integers and reset residues")


def block_constants(b, p, K, length):
    S = K+length
    M = [m for m in range(K+1, S+1) if m % p and (b == 2 or m % 2)]
    if not M:
        return None
    witness = next(q for q in range(2, S+8) if q != p and (b == 2 or q != 2)
                   and all(q % d for d in range(2, isqrt(q)+1))
                   and sum(val(m, q) == max(val(u, q) for u in M) for m in M) == 1)
    D = lcm(*M)
    C = D//power(b, val(D, b))
    T = order(b, C)
    A, B = 0, 0
    # Work modulo a power larger than the archimedean norm bound.
    for w in range(S, p*S):
        offsets = [floor_log(p, w//m) for m in M]
        U = max(offsets)
        size = 2*len(M)*D*power(p, U)
        exponent = ceil_log(p, size*size+1)
        mod = power(p, exponent)
        omega = pow(pow(b, -1, mod), mod, mod)
        z = sum((1 if b == 2 else 2)*(D//m)*power(p, U-e)*pow(omega, m, mod)
                for m, e in zip(M, offsets)) % mod
        assert z
        v = val(z, p)
        A, B = max(A, v-U), max(B, U)
        k = max(1, v+1)
        # Independently accumulate the scaled prefix modulo p^(k+U+1).
        modulus = power(p, k+U+1)
        inv = pow(b, -1, modulus)
        residue = sum((1 if b == 2 else 2)*(D//m)*power(p, k+U-i)*pow(inv, m*power(p, i), modulus)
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
        K, length, J, target = 12, 4, 1024, F(1, 100)
        S = K+length
        example = block_constants(b, p, K, length)
        _, T, A, B = example
        assert J >= max(128, S, 8*(A+2), 2*B)
        assert F(100*p*p*(T+1)*power(J+2, 3), power(p, J//16)) < target
        print(f"H3-H4: radix {b} nonempty blocks {checked} ({K},{S}] q,T,A,B {example}",
              f"uniform discrepancy < {target} from N={S}*p^{J}")


if __name__ == "__main__":
    audit(Path(__file__).read_text(encoding="utf-8"))
    for snippet in ("2**-1", "pow(2, -1)", "1/2", "0.5", "float(1)"):
        try:
            audit(snippet)
        except AssertionError:
            continue
        raise AssertionError(snippet)
    try:
        power(2, -1)
    except AssertionError:
        pass
    else:
        raise AssertionError("negative exponent accepted")
    frontier()
    wider_frontier()
    mixed_frontier()
    local_and_groups()
    gaps()
    block_replay()
