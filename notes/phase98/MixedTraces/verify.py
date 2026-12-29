"""Finite arithmetic checks. No inputs, external modules or floating-point operations."""

import sys
from collections import defaultdict
from hashlib import sha256
from math import comb, isqrt


class Failure(Exception):
    pass


def require(condition, label):
    if not condition:
        raise Failure(label)


def reject(label, procedure, *args):
    try:
        procedure(*args)
    except Failure as exc:
        require(exc.args == (label,), "unexpected rejection")
        return
    raise Failure("accepted bad input: " + label)


# x = (a + s sqrt(d)) / h. Python integer division rounds down even for s = -1.
ROOTS = {"sqrt2": (0, 1, 2, 1), "phi": (1, 1, 5, 2),
         "sqrt3": (0, 1, 3, 1), "-sqrt3/2": (0, -1, 3, 2),
         "-sqrt2/2": (0, -1, 2, 2)}


def floor_multiple(name, t):
    a, s, d, h = ROOTS[name]
    require(t != 0 and isqrt(d)**2 < d, "irrational radical")
    r = isqrt(d * t * t)
    return (a * t + (r if s * t > 0 else -r - 1)) // h


def steer(name, factor, degree, width, circular=False):
    # floor(width * y) modulo width is the cell of {y}.
    for q in range(1, 200001):
        cell = floor_multiple(name, width * factor * q**degree) % width
        if cell == 0 or (circular and cell == width - 1):
            return q, "+" if cell == 0 else "-"
    raise Failure("finite scan exhausted")


def trace(t, norm, k):
    # Exponentiate X modulo X^2 - t X + norm, then trace the linear remainder.
    def mul(p, q):
        a, b = p
        c, d = q
        return a*c - norm*b*d, a*d + b*c + t*b*d

    v, w = (1, 0), (0, 1)
    while k:
        if k & 1:
            v = mul(v, w)
        w = mul(w, w)
        k >>= 1
    return 2*v[0] + t*v[1]


def first_trace(t, norm, bound, stride):
    k = 1
    while trace(t, norm, k) <= bound:
        k += stride
    return k


def orbit(name, b, n, digest, precision=None):
    """Propagate open dyadic intervals for b^i x, keeping integer and fraction apart."""
    require(b >= 2 and n >= 1, "domain")
    p = precision if precision is not None else (n+1)*b.bit_length() + 96
    scale = 1 << p
    lower = floor_multiple(name, scale)
    whole, residue, error = 0, lower, 1
    rows = []
    for i in range(n):
        carry, residue = divmod(residue, scale)
        whole += carry
        require(residue + error <= scale, "ambiguous floor")
        if i < 3 or whole.bit_length() < 512:
            require(whole == floor_multiple(name, b**i), "direct floor")
        raw = whole.to_bytes(whole.bit_length() // 8 + 1, "big", signed=True)
        digest.update(len(raw).to_bytes(4, "big") + raw)
        rows.append((residue, residue + error))
        if i+1 < n:
            whole *= b
            residue *= b
            error *= b
    return rows, scale


def discrepancies(rows, scale):
    # Order statistics are monotone in each coordinate, even with overlapping bounds.
    n = len(rows)
    low, high = (sorted(values) for values in zip(*rows))

    def plus(xs):
        return max(j*scale - n*x for j, x in enumerate(xs, 1))

    def minus(xs):
        return max(n*x - j*scale for j, x in enumerate(xs))

    a, b = plus(high), plus(low)
    c, d = minus(low), minus(high)
    return (a+c, b+d), (max(a, c), max(b, d))


def ppm(interval, den):
    lo, hi = interval
    return f"{lo*10**6//den}..{-(-hi*10**6//den)}"


def edge(row, scale, width):
    low, high = row
    if high*width <= scale:
        return "+"
    if (scale-low)*width <= scale:
        return "-"
    require(low*width >= scale and (scale-high)*width >= scale, "uncertain edge")
    return "."


def window(rows, scale, indices, width, side=None):
    for i in indices:
        mark = edge(rows[i], scale, width)
        require(mark != ".", "outside arc")
        require(side is None or mark == side, "wrong side")


def constant(i):
    if i % 4:
        return 0
    return (-1)**(i//4) * comb(i, i//2) * comb(i//2, i//4)


def powers(m, n, small=-1, large=1):
    poly = {0: 1}
    for _ in range(n):
        yield poly
        result = defaultdict(int)
        for j, c in poly.items():
            result[j+1] += c
            result[j-1] += small*c
            result[j+m] += c
            result[j-m] += large*c
        poly = {j: c for j, c in result.items() if c}


def check_formal(m, n):
    for i, poly in enumerate(powers(m, n)):
        require(all(poly.get(-j) == (c if j % 2 == 0 else -c)
                    for j, c in poly.items()), "involution")
        require(poly.get(0, 0) == constant(i), "alias")


def guard(n, m, k, norm):
    require(n >= 5, "time four absent")
    require(m >= n, "frequency too small")
    require(m % 2 == 0, "odd frequency")
    require(k > 0 and k % 2 == 1, "even exponent")
    require(norm == -1, "wrong norm")


def mixed(name, n, digest, circular=True):
    a = 2 if name == "-sqrt2/2" else 1
    t = 1 if name == "phi" else 2
    q, sign = steer(name, -12*a**4, 4, 32*n, circular)
    m = n + n % 2
    # Explicit padded odd exponent for reproducibility of the sixteen examples.
    k = 5 + 2*((1024*n).bit_length() + n*(2 + (a*q).bit_length()))
    guard(n, m, k, -1)
    check_formal(m, n)
    small = trace(t, -1, k)
    require(small > 32*n*3*(4*a*q)**n, "trace guard")
    b = a*q*(small + trace(t, -1, k*m))
    rows, scale = orbit(name, b, n, digest)
    hit = [i for i in range(n) if i % 4 or i == 4]
    window(rows, scale, [i for i in hit if i != 4], 32*n)
    window(rows, scale, hit, 16*n)
    require(4*len(hit) == 3*n + (4, 1, 2, 3)[n % 4], "rounding")
    extreme, star = discrepancies(rows, scale)
    require(8*extreme[0] > (8*len(hit)-1)*scale >= (6*n+1)*scale, "margin")
    return (f"{name} N={n} q={q} side={sign} k={k} bits={b.bit_length()} "
            f"forced={len(hit)} E={ppm(extreme,n*scale)} S={ppm(star,n*scale)}")


def half(name, n, digest):
    _, s, d, a = ROOTS[name]
    q, _ = steer(name, 2*s*a*a, 2, 16*n)
    t = {2: 6, 3: 4}[d]
    k = first_trace(t, 1, 1 + 128*n*d*(2*a*q)**n, 1)
    b = a*q*trace(t, 1, k)
    rows, scale = orbit(name, b, n, digest)
    hit = [2, *range(1, n, 2)]
    window(rows, scale, hit, 8*n, "+" if s == 1 else "-")
    _, star = discrepancies(rows, scale)
    require(8*star[0] > (8*len(hit)-1)*scale > 4*n*scale, "half margin")
    return (f"{name} N={n} q={q} k={k} bits={b.bit_length()} "
            f"forced={len(hit)} S={ppm(star,n*scale)}")


def surrogate(name, digest):
    n, scale = 100, 1 << 9905
    t = 6 if name == "sqrt2" else 3
    k = first_trace(t, 1, 1 << n, 1) - 1
    b = trace(t, 1, k)
    require(2 <= b <= 1 << n < trace(t, 1, k+1), "cap")
    y = floor_multiple(name, scale) % scale
    samples = []
    for _ in range(n):
        samples.append(y)
        y = y*b % scale
    # Range of j/N - sorted_sample, plus one jump.
    vals = [j*scale - n*v for j, v in enumerate(sorted(samples))]
    g = max(vals) - min(vals) + scale
    require(8*g > 3*n*scale, "surrogate threshold")
    rows, den = orbit(name, b, n, digest)
    extreme, _ = discrepancies(rows, den)
    require(2*extreme[1] < n*den, "true half")
    return f"{name} N=100 b={b} surrogate_1e8={10**8*g//(n*scale)} E={ppm(extreme,n*den)}"


def split(name, n, digest):
    t, delta = (2, 8) if name == "sqrt2" else (1, 5)
    k = first_trace(t, -1, 8*n*delta*4**(n-1), 2)
    m = n + 2
    b = trace(t, -1, k) + trace(t, -1, m*k)
    rows, scale = orbit(name, b, n, digest)
    marks = "".join(edge(row, scale, 8*n) for row in rows)
    for i, poly in enumerate(powers(m, n)):
        if i % 4:
            e = 1 if i % 2 else 2
            leading = min(j for j in poly if j > 0)
            require(leading == e, "leading exponent")
            sign = "+" if poly[-e] > 0 else "-"
            require(sign == marks[i] == ".-+-.+-+"[i % 8], "period eight")
    extra = [i for i in range(0, n, 4) if marks[i] != "."]
    require(extra == ([16] if name == "sqrt2" and n >= 24 else []), "extra hits")
    extreme, star = discrepancies(rows, scale)
    require(2*star[1] < n*scale < 2*extreme[0], "finite split")
    return (f"{name} N={n} k={k} bits={b.bit_length()} edges={marks} "
            f"E={ppm(extreme,n*scale)} S={ppm(star,n*scale)}")


def unsteered(digest):
    count = 0
    for n in range(2, 18):
        m = n + n % 2
        check_formal(m, n)
        for name, t in (("sqrt2", 2), ("phi", 1)):
            k = first_trace(t, -1, 32*n*3*4**n, 2)
            b = trace(t, -1, k) + trace(t, -1, m*k)
            rows, scale = orbit(name, b, n, digest)
            forced = [i for i in range(n) if i % 4]
            for i in forced:
                window(rows, scale, [i], 32*n, ".-+-.+-+"[i % 8])
            extreme, star = discrepancies(rows, scale)
            require(16*extreme[0] > (16*len(forced)-1)*scale, "unsteered bound")
            if name == "phi" and n == 2:
                require(star[0] > scale, "short star counterexample")
            count += 1
    return f"q=1 minimal m N=2..17 count={count} period=.-+-.+-+ phi_N2_star>1/2"


def stretch():
    # Fourteen independent copies, two in a product and twelve added.
    blocks = [p.get(0, 0) for p in powers(34, 33)]
    total = [c*c for c in blocks]
    for _ in range(12):
        total = [sum(comb(i, j)*blocks[j]*total[i-j] for j in range(i+1))
                 for i in range(len(blocks))]
    require(total[4:13:4] == [0, -604800, 22046048640], "coupling")
    require([i for i, v in enumerate(total) if v] == [0, *range(8, 33, 4)],
            "coupled support")
    return "coupled i=4,8,12 moments=0,-604800,22046048640 nonzero=0,8,12,16,20,24,28,32"


def cubic():
    # Root of X^3-X-1 in (1,2), using monotonicity there.
    unit = 1 << 128
    left, right = unit, 2*unit
    while right-left > 1:
        mid = (left+right)//2
        if mid**3 < (mid+unit)*unit**2:
            left = mid
        else:
            right = mid
    tr = [3, 0, 2]
    while len(tr) <= 60:
        tr.append(tr[-2] + tr[-3])
    b = tr[60]
    cells = []
    for i in (1, 2):
        factor = 10**6 * b**i
        lo, hi = left*factor//unit, (right*factor-1)//unit
        require(lo == hi, "cubic bracket")
        cells.append(lo % 10**6)
    require(cells == [85, 781304], "cubic residual")
    return f"cubic k=60 b={b} fractional_ppm_floors={cells}"


def controls():
    require(list(powers(6, 8))[7][0] == 14, "cross resonance")
    reject("frequency too small", guard, 8, 6, 3, -1)
    reject("alias", check_formal, 6, 8)
    reject("odd frequency", guard, 6, 7, 3, -1)
    reject("involution", check_formal, 7, 6)
    reject("even exponent", guard, 6, 6, 2, -1)
    reject("wrong norm", guard, 6, 6, 3, 1)
    require(list(powers(7, 3, large=-1))[2][0] == -4, "both antisymmetric")
    require(list(powers(6, 3, small=1))[2][0] == 4, "both symmetric")
    require(all(a*a % 3 != 2 for a in range(3)), "negative norm mod three")
    # A correct trace sum with even k has lost the second hit.
    for t, norm, k, name in [(2, -1, 20, "sqrt2"), (4, 1, 21, "sqrt3")]:
        b = trace(t, norm, k) + trace(t, norm, 6*k)
        rows, scale = orbit(name, b, 6, sha256())
        reject("outside arc", window, rows, scale, [2], 96)
    reject("time four absent", guard, 4, 4, 5, -1)
    reject("ambiguous floor", orbit, "sqrt2", 5, 3, sha256(), 1)
    b = trace(2, -1, 31) + trace(2, -1, 186)
    rows, scale = orbit("sqrt2", b, 6, sha256())
    reject("wrong side", window, rows, scale, [1], 96, "+")
    reject("outside arc", window, rows, scale, [4], 96)
    reject("outside arc", window, rows, scale, [0], 96)
    return "reject: small m, alias, odd m, involution, even k, norm, two t=2 misses, onset, floor, side, q=1 at t=4, t=0"


def main():
    digest = sha256()
    lines = ["Mixed traces | E and S in ppm | all times start at zero"]
    names = ("sqrt2", "phi")
    lines.append("16 mixed circular searches")
    for n in (5, 8, 9, 12, 16, 17, 24, 32):
        lines.extend(mixed(name, n, digest) for name in names)
    lines.append("4 signed D1 searches")
    lines.extend(mixed("-sqrt2/2", n, digest, False) for n in range(5, 9))
    lines.append("18 D2 one-sided searches")
    for name in ("sqrt2", "sqrt3", "-sqrt3/2"):
        lines.extend(half(name, n, digest) for n in (5, 8, 9, 16, 25, 32))
    lines.append("2 GF-708 capped searches")
    lines.extend(surrogate(name, digest) for name in names)
    lines.append("8 E0 C3 splits (+ initial, - terminal, . interior)")
    for n in (8, 16, 24, 32):
        lines.extend(split(name, n, digest) for name in names)
    lines.extend([unsteered(digest), "orbit floors sha256=" + digest.hexdigest(), stretch(), cubic(),
                  controls(), "PASS"])
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
