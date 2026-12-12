"""Phase 62 W1-A2. Exact finite witnesses for two ternary projections."""

import ast
from fractions import Fraction as F
from itertools import product
from math import floor, isqrt
from pathlib import Path
import sys

# x^2 + b*x = c, with x the larger root.
ROWS = ((-1, 1), (0, 5), (0, 2), (0, 8))
BAD = ("00202", "002002", "0020002")
STATES = ("", "0", "00", "002", "0020", "00200", "002000")
EDGES = ((1, 0), (2, 0), (2, 3), (4, 0), (5, -1), (6, -1), (2, -1))


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def words(n, alphabet="02"):
    return map("".join, product(alphabet, repeat=n))


def trits(p, n):
    out = []
    for _ in range(n):
        p, digit = divmod(p, 3)
        out.append(str(digit))
    return "".join(reversed(out))


def disc(b, c):
    return b*b + 4*c


def floor_x(b, c, q):
    return (isqrt(disc(b, c)*q*q) - b*q) // 2


def norm(b, c, q, p):
    return c*q*q - p*(b*q+p)


def bracket(b, q, p, d):
    return 0 < d < 2*p + b*q + 1


def radical_between(d, w, lo, hi):
    return 0 <= lo < hi and lo*lo < d*w*w < hi*hi


def positive(d, q, u):
    z = u*u*F(1, q)
    return radical_between(d, u, F(1, 6)+z, F(5, 24)+z)


def rotation(w, a, p):
    r = p*p % a
    j = (isqrt(5*w*w*a*a) + r) // a
    return radical_between(5, w, j+F(19, 24)-F(r, a),
                           j+F(5, 6)+F(1, 100*a)-F(r, a))


def carry(b, c, i, p):
    """Compute the old square mass independently of the carry recursion."""
    q = 3**i
    integer, z = divmod(p, q)
    head = 0
    tail = 0
    high, low, power = z, 0, 1
    for digit in trits(z, i):
        a = int(digit)
        high, last = divmod(high, 3)
        low += last*power
        power *= 3
        head += a*high
        tail = 3*tail + a*low
    check(z*z == head*q+tail and 0 <= tail <= 2*i*q, "old columns")
    t = q*norm(b, c, 1, integer) - (2*integer+b)*z - head
    check(q*t == norm(b, c, q, p)+tail, "old carry")
    return t, tail


def column(p, i):
    digits = trits(p, i)
    return sum(int(a)*int(z) for a, z in zip(digits[:-1], digits[-2::-1]))


def arithmetic():
    pairs = bins = shifts = 0
    for b, c in ROWS:
        d = disc(b, c)
        data = []
        for i in range(121):
            q = 3**i
            p = floor_x(b, c, q)
            h = 2*p+b*q
            f = norm(b, c, q, p)
            check(bracket(b, q, p, f) and h*h+4*f == d*q*q, "true shift")
            v = 6*(h*h+4*f)
            for prime in ((2, 3, 5) if d in (5, 20) else (2, 3)):
                while v % prime == 0:
                    v //= prime
            check(v == 1, "prime support")
            t, s = carry(b, c, i, p)
            check((q*(t % 8)-s) % (8*q) == f, "lift mod 8")
            if i:
                a = p % 3
                g = data[-1]
                check(t == 3*g[4] - column(p, i) - data[0][2]*a, "recurrence")
                check(f == 9*g[3] - 3*g[2]*a - a*a, "defect step")
            data.append((q, p, h, f, t))
        for m in range(109):
            _, p, h, f, _ = data[m]
            shifted = f
            for j in range(1, 13):
                _, pn, hn, fn, _ = data[m+j]
                w = pn-3**j*p
                shifted = 3*shifted-h*(w % 3)-column(w, j)
                check(hn == 3**j*h+2*w and fn == norm(h, f, 3**j, w),
                      "shifted coefficients")
                check(shifted == carry(h, f, j, w)[0], "shifted square")
                shifts += 1
        for m, (q, p, h, f, _) in enumerate(data):
            for n in range(m+1, min(120, 2*m)+1):
                qn, pn, hn, fn, _ = data[n]
                a, z = 3**(2*m-n), 3**(n-m)
                w = pn-z*p
                # 2*u_i = q_i*sqrt(d) - h_i. Compare both coefficients
                # of 4*A times the two-cut identity in Q(sqrt(d)).
                check(qn == z*q and hn == z*h+2*w, "phase shift")
                check(fn == z*z*f-z*h*w-w*w and (f+p*p) % a == 0, "two norms")
                check(2*a*(2*w-hn)+2*q*h == 0 and
                      2*a*qn*d-q*q*d-h*h == 4*f, "two-cut identity")
                pairs += 1
        for k in range(1, 9):
            buckets = {}
            factors = {}
            for m in range(k, 121-k):
                q, p, _, f, _ = data[m]
                word = trits(data[m+k][1], k)
                if "1" in word:
                    continue
                j = 3**k*f // q
                check(buckets.setdefault(j, word) == word, "bin collision")
                factors.setdefault(word, set()).add(j)
                check(len(factors[word]) <= 8, "bin spread")
                bins += 1
    check(tuple(disc(*r) for r in ROWS) == (5, 20, 8, 32), "four rows")
    print("True cuts=484; shifted edges=%d; two-cut identities=%d; outer bin checks=%d" %
          (shifts, pairs, bins))


def safe(w):
    return all(b not in w for b in BAD)


def language():
    for w in words(7):
        u = F(int(w, 3), 3**7)
        v = u + F(1, 3**7)
        if w.startswith(BAD):
            check(5*u*u > (F(1, 6)+F(1, 3000)+u*u*F(1, 81))**2 and
                  5*v*v < (F(5, 24)-F(1, 3000))**2, "positive cell")
        else:
            check(5*v*v < F(1, 6)**2 or
                  5*u*u > (F(5, 24)+u*u*F(1, 81))**2, "negative cell")
    for i, state in enumerate(STATES):
        for j, a in enumerate("02"):
            w = state+a
            k = max((v for v, s in enumerate(STATES) if w.endswith(s)))
            check(EDGES[i][j] == (k if safe(w) else -1), "transition")
    v = [1]+[0]*6
    counts = []
    for k in range(31):
        counts.append(sum(v))
        if k <= 14:
            check(counts[k] == sum(map(safe, words(k))), "enumerated graph")
        v = [sum(v[i]*row.count(j) for i, row in enumerate(EDGES)) for j in range(7)]
    for t, sign in ((F(15, 8), -1), (F(19, 10), 1)):
        check(sign*((t**4*(t-1)-1)*(t*t-t-1)-t**3) > 0, "growth root")
    for i in range(len(counts)-7):
        check(sum(a*b for a, b in zip((1, 1, -1, -1, 1, 0, -2, 1), counts[i:])) == 0,
              "growth polynomial")
    size = 10
    marked = set()
    for a in range(size+1):
        for u, z in product(filter(safe, words(a)), filter(safe, words(size-a))):
            check(safe(u+"000022"+z), "separator")
            w = u+"000022"+"00202"+"22"+z
            check([i for i in range(len(w)) if w.startswith(BAD, i)] == [a+6],
                  "marker uniqueness")
            marked.add(w)
    check(len(marked) == sum(counts[i]*counts[size-i] for i in range(size+1)),
          "injective factor count")
    free = ("02002", "00202")
    census = ["00202"+w for w in words(7, free)]
    passed = sum(rotation(int(w, 3), 1, 0) for w in census)
    check(passed == 7, "phase 61 baseline")
    full = "".join(words(8, free))
    check(len({full[i:i+40] for i in range(0, len(full), 40)}) == 256,
          "single-word block complexity")
    check(all(sum(w.startswith(BAD, i) for i in range(5)) == 1
              for w in words(2, free)), "free exits")
    print("Cells=128; safe counts at 5,10,20,30=%s; marked words=%d" %
          (tuple(counts[j] for j in (5, 10, 20, 30)), len(marked)))
    print("Free five-trit factors at length 40=256; phase 61 replay=%d/128" % passed)


def check_segment(b, c, start, p, word, correction, modulus):
    """Continue one bounded carry, retaining the entire earlier prefix."""
    q = 3**start
    orig = p
    root_b = 2*(p//q)+b
    t, _ = carry(b, c, start, p)
    small = t-correction
    check(bracket(b, q, p, norm(b, c, q, p)-q*correction), "lift at start")
    old = 0
    for j, digit in enumerate(word, 1):
        a = int(digit)
        i = start+j
        q *= 3
        p = 3*p+a
        correction *= 3
        f = norm(b, c, q, p)
        r = column(p, i)
        old += r != column(p, j)
        small = 3*small-r-root_b*a
        full, s = carry(b, c, i, p)
        check(full-small == correction and correction % modulus == 0, "lift transport")
        check(0 < small <= 2*i+6 and q*small-s == f-q*correction, "lift bounds")
        check(bracket(b, q, p, f-q*correction), "panel floor")
        check((2*p+b*q)**2 + 4*f == disc(b, c)*q*q, "formal discriminant")
        check(((2*p+b*q)**2 + 4*(f-q*correction)-disc(b, c)*q*q)
              % (4*q*modulus*3**j) == 0, "lift discriminant")
        check(p//3**j == orig, "prehistory")
    return old


def bridge(b, c, change, word):
    h0, t, e, k = 96, 128, 16, 4
    h = 8*t
    n = 2*h
    q = 3**n
    r = 40*3**e
    u = 3**e*(3**k-1)
    anchor = floor_x(b, c, 3**h0)
    if change:
        anchor = 3*(anchor//3)-2
        check(anchor % 3 == 1 and anchor//3**(h0-24) == floor_x(b, c, 3**24),
              "bridge after genuine anchor")
    theta = F(4*int(word, 3)+1, 4*3**len(word))
    suffix = 8
    p0 = anchor*3**(n-h0)+u*(3**(2*t)+3**(5*t))+suffix
    omega = norm(b, c, q, p0+theta)*F(1, q)
    j = ((omega % r)*3**t)//(4*u)
    digits = trits(j, t)
    parts = (int("".join("2" if a != "0" else "0" for a in digits), 3),
             int("".join("2" if a == "2" else "0" for a in digits), 3))
    check(sum(parts) == 2*j, "Cantor sum")
    p = p0
    for d, v in zip((2*t, 5*t), parts):
        padded = v*3**t+3**t-1-v
        p += padded*3**(n-d-2*t)
    check(p//3**(n-h0) == anchor and "1" not in trits(p, n-h0), "outer bridge")
    check(p % 9 == 8 and (p-p0) % r == 0, "suffix")
    omega1 = norm(b, c, q, p+theta)*F(1, q)
    correction = r*((omega1+F(r, 2))//r)
    check(abs(omega1-correction)*3**t < 20*(u+suffix+1), "mesh")
    check(abs(omega1-correction) < F(1, 3**(len(word)+5)), "precision")
    check(correction > 0 and not bracket(b, q, p, norm(b, c, q, p)), "wrong root")
    old = check_segment(b, c, n, p, word, correction, r)
    check(old > 0, "old columns retained")
    # Rational continuation .0202... supplies the test phases. At each cut
    # test the most amplified residual, which bounds every shorter pair.
    lifted = p+theta
    hits = []
    for i in range(len(word)+1):
        scale = 3**i
        pi = floor(scale*lifted)
        ui = scale*lifted-pi
        qi = q*scale
        center = (norm(b, c, qi, pi)+ui*ui)*F(1, qi) - scale*correction
        radius = F(1, 10**5*3**(len(word)-i))
        check(radical_between(disc(b, c), ui, center-radius, center+radius),
              "amplified phase error")
        if (b, c) == (-1, 1) and positive(5, qi, ui):
            hits.append(i)
    passed = 0
    for i, j in product(hits, repeat=2):
        if i < j:
            pi = p*3**i+int("0"+word[:i], 3)
            check(rotation(int(word[i:j], 3), 3**(n+2*i-j), pi), "panel rotation")
            passed += 1
    return old, passed


def panels():
    word = "0200200202"+"".join(words(4))
    check({word[i:i+4] for i in range(len(word)-3)} == set(words(4)), "factor panel")
    data = [bridge(b, c, change, word) for b, c in ROWS for change in (False, True)]
    print("Panels=8; length=%d; modulus=%d; old-column changes=%d; rotations=%d" %
          (len(word), 40*3**16, sum(v for v, _ in data), sum(v for _, v in data)))


def paired():
    # Two stages of the separated-return construction. Each bit selects
    # 02022 or 02222. These masks are witnesses, not a search oracle.
    cuts = (360, 720, 1580, 3157)
    masks = ("000000000000000111111101010000", "010111111001010010011111111110",
             "000000000000000111101100010001", "010000010000010010010111101110")
    w = trits(floor_x(-1, 1, 3**8), 8)+"000022"
    blocks = ("02022", "02222")
    w += "".join(blocks[int((i*i+3*i) % 37 < 19)] for i in range(37))
    for m, mask in zip(cuts, masks):
        w += "2"*(m-len(w)-5*len(mask))+"".join(blocks[int(a)] for a in mask)
        check(len(w) == m, "mask")
        w += "002022202"+"2"*8
    check([i for i in range(8, len(w)) if w.startswith(BAD, i)] == list(cuts),
          "all positive exits")
    check([(i, j) for i in cuts for j in cuts if i < j <= 2*i] ==
          [(360, 720), (1580, 3157)], "all eligible pairs")
    qlast = 3**len(w)
    y = F(int("1"+w, 3), qlast)
    check(y+F(1, qlast) < F(floor_x(-1, 1, qlast), qlast), "off root")
    p = {i: int("1"+w[:i], 3) for i in cuts}
    u = {i: 3**i*y-p[i] for i in cuts}
    f = {i: norm(-1, 1, 3**i, p[i]) for i in cuts}

    def close(v, z):
        # |v - sqrt(5)*z| modulo 24. The finite tail uncertainty is <3^-17.
        approx = F(isqrt(5*z.numerator**2), z.denominator)
        h = 24*((v-approx+12)//24)
        check(radical_between(5, z, v-h-F(1, 128), v-h+F(1, 128)), "rotation lift")
        return h

    for m in cuts:
        q = 3**m
        h = close((f[m]+u[m]**2)*F(1, q), u[m])
        # Rational and sqrt(5) coefficients of the error at a 2-edge.
        pp = p[m]
        for a in (0, 0, 2):
            v = q*y-pp
            z = (norm(-1, 1, q, pp)+v*v)*F(1, q)
            check(z == q*(1+y-y*y)+(2*y-1)*v, "error decomposition")
            pp, q = 3*pp+a, 3*q
            vn = q*y-pp
            zn = (norm(-1, 1, q, pp)+vn*vn)*F(1, q)
            check(zn-3*z == -(2*y-1)*a and 3*v-vn == a, "adjacent error")
        q = 3**m
        check(h > 0 and not bracket(-1, q, p[m], f[m]), "formal floor fails")
        check_segment(-1, 1, m-1, p[m]//3, w[m-1:m+1], h//3, 8)
        check(positive(5, q, u[m]), "marked cut")
    for m, n in zip(cuts[::2], cuts[1::2]):
        a = 3**(2*m-n)
        v = p[n]-3**(n-m)*p[m]
        h = close((f[m]+u[m]**2)*F(1, a), v+u[n])
        check(rotation(v, a, p[m]), "near doubling")
        if a == 1:
            check(f[m]-h == isqrt(5*v*v)+1, "projected rounding")
    print("Paired markers=%s; offsets=0,3; lifted windows=4; true brackets failed=4" %
          (cuts,))


def main():
    sys.stdout.reconfigure(newline="\n")
    src = Path(__file__).read_bytes()
    check(b"\r" not in src and src.endswith(b"\n"), "source line endings")
    for node in ast.walk(ast.parse(src)):
        check(not isinstance(node, (ast.Assert, ast.Div)), "unsafe arithmetic")
        if isinstance(node, ast.Constant):
            check(not isinstance(node.value, (float, complex)), "inexact literal")
    arithmetic()
    language()
    panels()
    paired()


if __name__ == "__main__":
    main()
