from collections import Counter
from fractions import Fraction as F
from math import factorial, isqrt
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def floor(value):
    return value.numerator // value.denominator


def cylinder(bounds, scale):
    lo, hi = (scale * bound for bound in bounds)
    require(lo <= hi, "inverted enclosure")
    p = floor(lo)
    require(hi < p + 1, "cylinder boundary")
    return p


def digits(p, base, length):
    p %= base**length
    result = []
    for _ in range(length):
        p, digit = divmod(p, base)
        result.append(str(digit))
    return "".join(reversed(result))


def atanh_twice(t, terms):
    head = 2 * sum(t**(2*j + 1) / (2*j + 1) for j in range(terms))
    tail = 2 * t**(2*terms + 1) / ((2*terms + 1) * (1 - t*t))
    return head, head + tail


def mercator_positive(t, terms):
    head = sum(t**j / j for j in range(1, terms + 1))
    return head, head + t**(terms + 1) / ((terms + 1) * (1 - t))


def alternating(t, terms, angle):
    if angle:
        coefficients = [(-1)**j * t**(2*j + 1) / (2*j + 1)
                        for j in range(terms + 1)]
    else:
        coefficients = [(-1)**j * t**(j + 1) / (j + 1)
                        for j in range(terms + 1)]
    head = sum(coefficients[:-1])
    return tuple(sorted((head, head + coefficients[-1])))


def combine(left, right, a=1, b=1):
    lhs = sorted(a*x for x in left)
    rhs = sorted(b*x for x in right)
    return lhs[0] + rhs[0], lhs[1] + rhs[1]


def gaussian_mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def cayley(t):
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


def factorial_head(terms):
    a, d = 1, 1
    for j in range(1, terms + 1):
        a, d = j*a + 1, j*d
    return a, d


def factorial_bounds(terms):
    a, d = factorial_head(terms)
    head = F(a, d)
    return head, head + F(1, terms*d)


def inverse_exp_bounds(terms):
    head = sum(F((-1)**j, factorial(j)) for j in range(terms + 1))
    neighbor = head + F((-1)**(terms+1), factorial(terms+1))
    lo, hi = sorted((head, neighbor))
    return 1/hi, 1/lo


def root_floor(name, q):
    if name == "sqrt2":
        return isqrt(2*q*q)
    return (q + isqrt(5*q*q)) // 2


def norm(name, p, q):
    if name == "sqrt2":
        return p*p - 2*q*q
    return p*p - p*q - q*q


def root_bounds(name):
    q = 2**96
    p = root_floor(name, q)
    return F(p, q), F(p+1, q)


def root_stream(name, base, length):
    q, p = 1, 1
    for _ in range(length):
        q, p = base*q, base*p
        p = max(p+d for d in range(base) if norm(name, p+d, q) < 0)
        require(norm(name, p+1, q) > 0, "quadratic upper wall")
    return p


def rounded_residue(bounds, n):
    p = cylinder(tuple(x + F(1, 2**(n+1)) for x in bounds), 2**n)
    lo, hi = (2**n * x - p for x in bounds)
    a = floor(2**24 * lo)
    b = -floor(-2**24 * hi)
    require(b-a <= 2, "signed residue precision")
    return f"{p}:{a}..{b}"


def discrepancy_bracket(binary, starts):
    grid_bits = len(binary) - starts
    q = 2**grid_bits
    points = sorted(int(binary[n:n+grid_bits], 2) for n in range(starts))
    upper = max(i*q-starts*y for i, y in enumerate(points, 1))
    lower = max(starts*y-(i-1)*q for i, y in enumerate(points, 1))
    # Independent pairwise span check, including repeated grid points.
    span = max((j-i+1)*q-starts*(points[j]-points[i])
               for i in range(starts) for j in range(starts))
    require(upper+lower == span, "extreme discrepancy cross-check")
    approx = F(span, starts*q)
    return max(F(0), approx-F(1, q)), min(F(1), approx+F(1, q))


def transition_count(binary):
    return sum(a != b for a, b in zip(binary, binary[1:]))


def windows(starts, n, separation=0):
    s = starts + separation
    count = 0
    while 2*s+2 <= n+1:
        count += 1
        s = 2*s+2+separation
    # Closed-form count for the same endpoints, checked separately.
    numerator = n+3+2*separation
    denominator = starts+2+2*separation
    require(count == max(0, (numerator//denominator).bit_length()-1),
            "waiting-window endpoints")
    return count


def envelope_extra(starts, n):
    length = n-starts
    packing = [min(F(length, 8*2**k), windows(starts, n, k)*(k//2))
               for k in range(2, (length+1).bit_length())]
    complete_pairs = min(F(length, 4), windows(starts, n-1))
    return max([complete_pairs, *packing])


def fibonacci_error(bounds, n):
    m = 2**n
    next_fib, fib = 2, 1
    pairs = []
    while fib <= m:
        pairs.append((fib, next_fib))
        fib, next_fib = next_fib, fib + next_fib
    remaining, total = m, 0
    indices = []
    for j in reversed(range(2, len(pairs)+2)):
        f, g = pairs[j-2]
        if f <= remaining:
            indices.append(j)
            remaining -= f
            total += g
    require(remaining == 0 and all(a-b >= 2 for a, b in zip(indices, indices[1:])),
            "Zeckendorf decomposition")
    a, b = 1, 0
    errors = []
    for j in range(1, indices[0]+1):
        a, b = b-a, a
        if j in indices:
            errors.append(((-1)**(j+1)*a, (-1)**(j+1)*b))
    u, v = (sum(column) for column in zip(*errors))
    require((u, v) == (-total, m), "Fibonacci signed error")
    delta = cylinder(tuple(u + v*x for x in bounds), 1)
    require(total+delta == root_floor("phi", m), "Fibonacci floor")
    return f"F{'+F'.join(map(str, indices))} integer-part-correction={delta}"


def balanced_sqrt2(length):
    q, previous = 1, 1
    result = []
    for _ in range(length):
        q *= 3
        p = (isqrt(8*q*q)+1)//2
        require((2*p-1)**2 < 8*q*q < (2*p+1)**2, "centered square")
        digit = p-3*previous
        require(-1 <= digit <= 1, "balanced ternary digit")
        result.append("-0+"[digit+1])
        previous = p
    return "".join(result)


def run():
    ln2 = mercator_positive(F(1, 2), 96)
    ln3 = atanh_twice(F(1, 2), 48)
    angle = alternating(F(1, 2), 48, True)
    pi = combine(alternating(F(1, 5), 24, True),
                 alternating(F(1, 239), 10, True), 16, -4)
    exp = factorial_bounds(30)
    comparisons = {
        "ln2": (ln2, atanh_twice(F(1, 3), 32)),
        "ln3": (ln3, mercator_positive(F(2, 3), 168)),
        "pi": (pi, combine(angle, alternating(F(1, 3), 32, True), 4, 4)),
        "atan(1/2)": (angle, combine(alternating(F(1, 3), 32, True),
                                     alternating(F(1, 7), 20, True))),
        "e": (exp, inverse_exp_bounds(30)),
        "sqrt2": (root_bounds("sqrt2"), None),
        "phi": (root_bounds("phi"), None),
    }
    start = 40
    seeds = {}
    angle_center = cayley(F(1, 2))
    require(angle_center == (F(3, 5), F(4, 5)), "angle center")
    machin = cayley(F(1, 5))
    twice = gaussian_mul(machin, machin)
    fourth = gaussian_mul(twice, twice)
    leg = gaussian_mul(fourth, cayley(F(-1, 239)))
    require(leg == gaussian_mul(angle_center, cayley(F(1, 3))) == (0, 1),
            "Gaussian Machin center")
    print(f"Gaussian centers: angle={angle_center[0]}+{angle_center[1]}i pi/4=i pi=1")
    print("64 fractional bits, 32 trits, discrepancy for 40 shifts")
    print("nearest integer:signed phase bounds in units of 2^-24 at shifts 32,64")
    for name, (bounds, other) in comparisons.items():
        binary_p = cylinder(bounds, 2**64)
        extended_p = cylinder(bounds, 2**80)
        ternary_p = cylinder(bounds, 3**32)
        if other is None:
            require(extended_p == root_stream(name, 2, 80), "binary norm reader")
            require(ternary_p == root_stream(name, 3, 32), "ternary norm reader")
        else:
            require(max(bounds[0], other[0]) <= min(bounds[1], other[1]),
                    "independent enclosures disagree")
            require(extended_p == cylinder(other, 2**80), "binary independent prefix")
            require(ternary_p == cylinder(other, 3**32), "ternary independent prefix")
        require(binary_p == extended_p >> 16, "binary cylinder nesting")
        binary = digits(binary_p, 2, 64)
        ternary = digits(ternary_p, 3, 32)
        words = Counter(binary[j:j+2] for j in range(63))
        first = binary[:start+1]
        bracket = discrepancy_bracket(binary, start)
        seeds[name] = start * (1-bracket[1])
        print(f"{name} b2={binary} b3={ternary}")
        print(f"  ones={binary.count('1')} inside-2words="
              f"{','.join(str(words[w]) for w in ('00','01','10','11'))} "
              f"changes40={transition_count(first)} D40={bracket[0]}..{bracket[1]}")
        print(f"  {rounded_residue(bounds, 32)} {rounded_residue(bounds, 64)}")
        following = digits(extended_p, 2, 80)[64:]
        wait = next(j for j, d in enumerate(following[1:], 1) if d != following[0])
        print(f"  bits65..80={following} first-change-start={64+wait-1}")
        if name in ("sqrt2", "phi"):
            p = binary_p >> 32
            print(f"  P32={p} signed norms={norm(name, p, 2**32)},{norm(name, p+1, 2**32)}")

    # Test the actual signs around the same dyadic center in two log heads.
    for name, below in (("ln2", ln2), ("ln3", ln3)):
        # ln(1+1/2) and ln(1+1/3) sum to ln 2.
        upper = combine(alternating(F(1, 2), 55, False),
                        alternating(F(1, 3), 55, False))
        if name == "ln3":
            upper = combine(upper, alternating(F(1, 2), 55, False))
        p = cylinder(tuple(x + F(1, 2**33) for x in below), 2**32)
        floor_p = cylinder(below, 2**32)
        require(cylinder(upper, 2**32) == floor_p, "signed log head floor")
        require(below[0] < upper[1], "log heads in wrong order")
        print(f"{name} two heads at 32: floor={floor_p} nearest={p} "
              f"lower-floor={floor(2**56*below[0])-2**24*p} "
              f"upper-floor={floor(2**56*upper[1])-2**24*p}")

    a, d = factorial_head(14)
    require(d == factorial(14) and a == sum(d//factorial(i) for i in range(15)),
            "factorial numerator reconstruction")
    head_phase = 2**32*F(a, d)
    head_integer = floor(head_phase)
    residual = head_phase-head_integer
    require(residual+F(2**32, 14*d) < 1, "factorial carry not decided")
    require(cylinder(exp, 2**32) == head_integer, "short factorial head floor")
    print(f"e 14! state A={a} Q={d} floor32={head_integer} residue={residual}")
    print(f"sqrt2 balanced trits={balanced_sqrt2(32)}")
    print(f"phi 2^32={fibonacci_error(comparisons['phi'][0], 32)}")

    # Compare both splices through every window which begins before the seam.
    prefix = digits(cylinder(exp, 2**64), 2, 64)
    sparse = "".join("1" if j >= 2 and j & (j-1) == 0 else "0" for j in range(1, 67))
    periodic = "01"*33
    for label, tail in (("periodic", periodic), ("sparse", sparse)):
        graft = prefix+tail
        for s in range(64):
            require(len(set(graft[s:2*s+2])) == 2, "splice violates long wait")
            if s >= 1 and s != 5:
                require(len(set(graft[s:2*s+1])) == 2, "splice violates sharp wait")
        prefix72 = graft[:72]
        print(f"{label} after e64={tail[:32]} changes72={transition_count(prefix72)}")
    true_tail = digits(cylinder(exp, 2**96), 2, 96)[64:]
    require(all(true_tail != tail[:32] for tail in (periodic, sparse)), "splice equals e")
    print(f"actual after e64={true_tail}")

    for n in (40, 80, 81, 82, 4096, 2**20):
        extra = envelope_extra(start, n)
        print(f"N={n} windows={windows(start, n)} added-gap-mass={extra} "
              f"e-gap-mass>={seeds['e']+extra}")


if __name__ == "__main__":
    try:
        if sys.argv[1:] == ["--bad-carry"]:
            cylinder((F(7, 16), F(8, 16)), 2)
            raise RuntimeError("carry accepted")
        if sys.argv[1:] == ["--bad-precision"]:
            cylinder(factorial_bounds(4), 2**64)
            raise RuntimeError("low precision accepted")
        if sys.argv[1:] == ["--bad-norm"]:
            require(norm("sqrt2", 6_074_001_000, 2**32) < 0,
                    "edited quadratic numerator")
            raise RuntimeError("edited numerator accepted")
        require(not sys.argv[1:], "unexpected arguments")
        run()
    except ValueError as exc:
        print(f"REJECT {exc}", file=sys.stderr)
        sys.exit(1)
