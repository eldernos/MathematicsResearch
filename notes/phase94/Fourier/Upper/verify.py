"""Exact finite controls for the Phase 94 A2 upper bound. No external data."""

import ast
import sys
from bisect import bisect_left, bisect_right
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt, prod
from pathlib import Path


def check(condition, label):
    if not condition:
        raise ValueError(label)


def rejected(label, function, *args):
    try:
        function(*args)
    except ValueError as error:
        check(str(error) == label, "wrong rejection")
    else:
        raise ValueError("accepted corruption: " + label)


def check_source(source):
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, ast.Assert), "removable check")
        check(not isinstance(node, ast.Div), "true division")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in ("float", "complex"), "literal")
        if isinstance(node, ast.Name):
            check(node.id not in ("float", "complex"), "conversion")


def tail(m, k, p):
    return sum(comb(m, r) * p**r * (1 - p)**(m - r) for r in range(k, m + 1))


def check_mass(a, m, k):
    p = Q(1, 3)
    q = Q(k, m)
    check(a == tail(m, k, p), "binomial tail")
    check(0 < q < 1, "interior mode")
    mode = comb(m, k) * q**k * (1 - q)**(m - k)
    tilt = Q(p, q)**k * Q(1 - p, 1 - q)**(m - k)
    check(mode >= Q(1, m + 1), "mode")
    check(a >= mode * tilt >= tilt * Q(1, m + 1), "modal lower bound")
    return tilt * Q(1, m + 1)


def tensor(K, N, s):
    """Use the rational Fourier coefficients of |sum e(rt)|^2 / (3(K+1))."""
    m = N - s
    k = (2*m + 2) // 3
    d = 3 * (K + 1)
    patterns = [bits for bits in product((0, 1), repeat=m) if sum(bits) >= k]
    coefficients = {}
    for h in product(range(-K, K + 1), repeat=m):
        factors = []
        counts = [1]
        for t in h:
            yes = K + 1 - abs(t)
            no = (d if t == 0 else 0) - yes
            factors.append((no, yes))
            # Multiply by no + yes*z and collect by success count.
            counts = [no*a + yes*b for a, b in zip(counts + [0], [0] + counts)]
        direct = sum(prod(f[bit] for f, bit in zip(factors, bits)) for bits in patterns)
        check(direct == sum(counts[k:]), "row coefficient")
        coefficients[h] = Q(direct, d**m)
    a = coefficients[(0,) * m]
    check_mass(a, m, k)
    norm = sum(map(abs, coefficients.values()))
    check(a <= norm <= (2*K + 1)**m <= (4*K + 2)**m <= (6*K)**N, "tensor norm")
    return coefficients, norm, a


def parameters():
    p, eps, rho = Q(3, 8), Q(1, 16), Q(1, 72)
    delta, sigma, tau = Q(1, 4), Q(1, 12), Q(2, 3)
    eta, K = Q(1, 2**48), 36 * 2**48
    check(4*rho < p and p - 3*rho == Q(1, 3), "taper mean")
    check(2*rho*(K + 1)*eta > 1, "taper leakage")
    check(p + eps == (1 - delta) * (tau - sigma), "prefix slack")
    check(2 < Q(3, 2)**3, "entropy slack")
    # Twelfth power of exp(-D(sigma || eta)), with sigma = 1/12.
    chernoff = Q(eta, sigma) * Q(1 - eta, 1 - sigma)**11
    check(chernoff <= Q(1, 2**36), "Chernoff rate")
    for N in (12, 16, 17, 18, 19, 24, 32, 64, 127):
        m = N - N//4
        k = (2*m + 2) // 3
        check(k - N*(p + eps) >= sigma*m, "rounded threshold")
        a = tail(m, k, Q(1, 3))
        check(check_mass(a, m, k) >= Q(2, 3)**N, "full length exponent")
        leak = tail(m, (m + 11)//12, eta)
        check(leak**12 <= chernoff**m <= Q(1, 2**(24*N)), "passing bound")
        check(2 * Q(1, 4)**N < a, "passing gap")
    check(tail(4, 3, Q(1, 3)) < Q(2, 3)**5, "onset is needed")
    return K


def decay_controls(K):
    # H = 2^N. Store log_2 L, never L. The first supporting index
    # j with 2^(j^4) >= L gives -log_2 T(L) = j^r in the two examples.
    check(2**114 < (6*K)**2 * 16 < 2**116, "coefficient budget")
    for N in (2**20, 2**24):
        for s in (N.bit_length() - 1, N//4):
            z = N * (s - 1)
            j = isqrt(isqrt(z - 1)) + 1
            check((j - 1)**4 < z <= j**4, "first supported frequency")
            check(j**2 < 110*N, "small fixed A fails even before error margin")
            if s == N//4:
                check(j**3 > 116*N, "all A with linear cut")
                check(384**2 * z > (116*N)**2, "sufficient fixed test budget")
            else:
                check(j**3 < 110*N, "all A with logarithmic cut")
                check(2 * 384**2 * z < (110*N)**2, "fixed test with logarithmic cut")
                check(8*z > 116*N, "polynomial comparison")
                check(256*z > 116*N*z.bit_length(), "subpolynomial comparison")


def frequency(b, s, row):
    return sum(d * b**i for i, d in enumerate(row, s))


def leading(s, row):
    return next((i, row[i-s]) for i in range(s + len(row) - 1, s - 1, -1) if row[i-s])


def check_witness(H, K, s, witness):
    b, c, h, k = witness
    check(any(h) and any(k), "zero row")
    i, u = leading(s, h)
    j, v = leading(s, k)
    check(u*v < 0, "same sign")
    check(abs(frequency(b, s, h) + frequency(c, s, k)) < H**(s-1), "strict cutoff")
    check((H-1)*abs(u*b**i + v*c**j) <= 2*K*(b**i + c**j), "leading powers")


def check_partners(pairs, witnesses):
    check(pairs == {(b, c) for b, c, _, _ in witnesses}, "partner set")


def shell(H, K, N, s):
    check(H >= 4*K + 2 and 1 <= s < N, "shell conditions")
    bases = range(H, 2*H)
    rows = list(product(range(-K, K + 1), repeat=N-s))
    L = H**(s-1)
    records = []
    for b in bases:
        for h in rows:
            x = frequency(b, s, h)
            check((x == 0) == (not any(h)), "single zero")
            check(x % (b**s) == 0, "divisibility")
            records.append((x, b, h))
    # Include both orientations of every one-zero pair in the direct scan.
    direct = set()
    for x, b, h in records:
        lo, hi = -L-x, L-x
        for y, c, k in records:
            if lo < y < hi and (x or y):
                direct.add((b, c, h, k))
    # Independent sorted search using only nonzero rows.
    ordered = sorted(record for record in records if record[0])
    values = [x for x, _, _ in ordered]
    found = set()
    for x, b, h in ordered:
        left = bisect_right(values, -x-L)
        right = bisect_left(values, -x+L)
        for _, c, k in ordered[left:right]:
            found.add((b, c, h, k))
    check(found == direct, "exhaustive search")
    for witness in found:
        check_witness(H, K, s, witness)
    pairs = {(b, c) for b, c, _, _ in found}
    exact = sum(frequency(b, s, h) == -frequency(c, s, k) for b, c, h, k in found)
    powers = {b: {b**i for i in range(s, N)} for b in bases}
    maximum = 0
    for b in bases:
        check(all(powers[b].isdisjoint(powers[c]) for c in bases if c != b),
              "distinct pure powers")
        partners = {c for c in bases if (b, c) in pairs}
        maximum = max(maximum, len(partners))
        candidates = set()
        for i, j, u, v in product(range(s, N), range(s, N), range(1, K+1), range(1, K+1)):
            choices = {c for c in bases
                       if (H-1)*abs(u*b**i - v*c**j) <= 2*K*(b**i + c**j)}
            check(j * (len(choices) - 1) <= 26*K, "interval count")
            candidates.update(choices)
        check(b in partners and partners <= candidates, "leading coverage")
        check(len(candidates) <= (1+26*K)*K**2*(N-s)**2, "partner bound")
    if H == 449:
        check((1 + 26*K)*K**2*N**2 < H, "nonvacuous bound")
    if H == 6:
        check((11, 6, (1, 0, 0), (0, -1, 0)) in found, "near unequal powers")
        rejected("partner set", check_partners, pairs - {(11, 6)}, found)
    if H == 40:
        check((40, 60, (9,), (-4,)) in found, "weighted squares")
    if H == 10:
        check((18, 19, (-1, -2, -1), (1, -2, 1)) in found, "lower terms")
        boundary = (11, 10, (1, -1, 0), (2, 1, 0))
        check(frequency(11, s, boundary[2]) + frequency(10, s, boundary[3]) == -L,
              "boundary value")
        check(boundary not in found, "boundary excluded")
        rejected("strict cutoff", check_witness, H, K, s, boundary)
        rejected("same sign", check_witness, H, K, s, (11, 10, (1, 0, 0), (1, 0, 0)))
        rejected("zero row", check_witness, H, K, s, (11, 10, (0, 0, 0), (1, 0, 0)))
    return pairs, maximum, exact, len(found) - exact


def moments(pairs, coefficients, a):
    """d mu = (1 + cos(2*pi*x)) dx, on the H=10, K=2, N=5, s=2 shell."""
    spectra = {}
    for b in range(10, 20):
        spectrum = {frequency(b, 2, h): value for h, value in coefficients.items()}
        check(len(spectrum) == len(coefficients), "finite injectivity")
        check(spectrum[0] == a and -1 not in spectrum and 1 not in spectrum, "mean")
        spectra[b] = spectrum
    variance = 0
    for b, left in spectra.items():
        for c, right in spectra.items():
            constant = sum(v * right.get(-x, 0) for x, v in left.items())
            shift = sum(v * (right.get(1-x, 0) + right.get(-1-x, 0)) for x, v in left.items())
            joint = constant + Q(shift, 2)
            check(0 <= joint <= a, "near charge")
            if (b, c) not in pairs:
                check(joint == a*a, "far product")
            if (b, c) == (17, 12):
                check(constant == a*a and shift != 0, "missed by exact resonance")
            variance += joint - a*a
    check(0 < variance <= len(pairs)*a, "variance")
    return variance


def compare(data, reference):
    check(data == reference, "transcript mismatch")


def main(args):
    check(len(args) <= 1, "usage: verify.py [expected.txt]")
    check_source(Path(__file__).read_bytes())
    for label, source in (("removable check", "assert True"), ("literal", "x = 0.5"),
                          ("conversion", "x = float(1)"), ("true division", "x = 1/3")):
        rejected(label, check_source, source)
    K = parameters()
    decay_controls(K)
    check(frequency(2, 2, (2, -1)) == 0, "small-base collision")
    check(frequency(8, 3, (0, 1)) + frequency(16, 3, (-1, 0)) == 0,
          "shared power at excluded endpoint")
    lines = [
        "A2 | exact finite certificate",
        "prefix=1/4 mean=1/3 threshold=2/3 | 9 modal and leakage checks | N=5 early failure",
        f"degree={K} | N=2^20,2^24 | log cut fails r=3, linear cut fails r=2",
        "linear cut passes r=3 | log cut passes polynomial and subpolynomial comparisons",
    ]
    tensors = {}
    for K, N, s in ((1, 6, 1), (2, 6, 1), (2, 5, 2)):
        coefficients, norm, a = tensor(K, N, s)
        tensors[K, N, s] = coefficients, a
        lines.append(f"tensor K={K} N={N} s={s} | rows={len(coefficients)} norm={norm} a={a}")
    coefficients, a = tensors[2, 5, 2]
    rejected("binomial tail", check_mass, a + Q(1, 27), 3, 2)
    lines.append("H K N s | ordered near pairs | max partners | zero / nonzero near frequencies (with multiplicity)")
    shells = {}
    for spec in ((6, 1, 6, 3), (10, 2, 5, 2), (14, 3, 4, 2), (40, 9, 3, 2), (449, 1, 4, 2)):
        pairs, maximum, exact, near = shell(*spec)
        shells[spec] = pairs
        lines.append(f"{' '.join(map(str, spec))} | {len(pairs)} | {maximum} | {exact} / {near}")
    variance = moments(shells[10, 2, 5, 2], coefficients, a)
    lines.append(f"H=10 cosine density | Var(S)={variance} | shift at (17,12) detected")
    lines.append("source, mass, partner, witness and transcript corruptions rejected")
    data = ("\n".join(lines) + "\n").encode("ascii")
    rejected("transcript mismatch", compare, data, data[:-1] + b"!")
    if args:
        compare(data, Path(args[0]).read_bytes())
    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    main(sys.argv[1:])
