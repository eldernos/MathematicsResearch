"""Exact controls for Phase 62 W2-Ex-TernaryA. No external data files."""
import ast
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
from pathlib import Path
import sys


# x^2 + b*x = c.  Last three fields are Delta, L, K.
ROWS = (("phi", -1, 1, 5, F(9, 4), 4),
        ("sqrt5", 0, 5, 20, F(9, 2), 5),
        ("sqrt2", 0, 2, 8, F(3), 4),
        ("sqrt8", 0, 8, 32, F(6), 5))
MARKERS = ("00202", "002002", "0020002")
BLOCKS = ("02022", "02222")


def check(test, why):
    if not test:
        raise ArithmeticError(why)


def audit(buf):
    forbidden = {"eval", "exec", "compile", "float", "complex", "__import__"}
    for node in ast.walk(ast.parse(buf)):
        check(not isinstance(node, (ast.Assert, ast.Div)), "assert or division")
        if isinstance(node, ast.Constant):
            check(type(node.value) in (int, str, bytes, bool, type(None)), "literal")
        if isinstance(node, ast.Name):
            check(node.id not in forbidden, "name")
        if isinstance(node, ast.Attribute):
            check(node.attr not in forbidden, "attribute")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            check(not isinstance(node.right, ast.UnaryOp), "signed exponent")


def source_check():
    buf = Path(__file__).read_bytes()
    check(buf.endswith(b"\n") and b"\r" not in buf, "line endings")
    audit(buf)
    for bad in ("assert False", "x /= 2", "x=1/2", "x=1.5", "x=3j", "float(1)",
                "eval('1')", "exec('')", "m.complex(1)", "3**-2"):
        try:
            audit(bad)
        except ArithmeticError:
            continue
        raise ArithmeticError("missed negative fixture")


def floor_x(row, i):
    _, b, _, d, _, _ = row
    q = 3**i
    return (isqrt(d*q*q) - b*q) // 2


def norm(row, p, i):
    _, b, c, _, _, _ = row
    q = 3**i
    return c*q*q - b*p*q - p*p


def passes(row, p, m):
    # Exact comparison for (sqrt(Delta)*f+t)/den against the nearest integer.
    _, _, _, d, upper, k = row
    q = 3**k
    answer = []
    for j in (0, 1):
        i = m + j
        a = 9**j
        v = p(2*m+k) - 3**(m-j)*q*p(i)
        u = p(i+k) % q
        f = a*q*v
        t = (p(i)**2 % a)*q*q - u*u
        den = a*q*q
        check(v >= 0, "negative word")
        sq = d*f*f
        z = (2*(isqrt(sq)+t)+den) // (2*den)
        lo = (z*den-t)*upper.denominator - upper.numerator*a*q
        hi = (z*den-t)*upper.denominator + upper.numerator*a*q
        scaled = sq*upper.denominator**2
        answer.append((lo < 0 or lo*lo < scaled) and hi > 0 and scaled < hi*hi)
    return tuple(answer)


def words(n):
    return map("".join, product("02", repeat=n))


def graph(row):
    name, _, _, _, upper, k = row
    q = 3**k
    centres = []
    for digit in "02":
        for w in words(k):
            if any(t in digit+"2"+w for t in MARKERS):
                continue
            r = int(digit+"2", 3)**2 % 9
            c = F(r, 9) + F(int("2"+w[:-1], 3), q)**2 - F(int(w, 3)**2, 9*q*q)
            centres.append((c % 1, digit+"2"+w))
    width = 2*upper*F(1, q)
    covered = {}
    for i in range(81):
        for c, word in centres:
            if any(c+s-width < F(i, 81) and F(i+1, 81) < c+s+width
                   for s in (-1, 0, 1)):
                covered[i] = word
                break
    bad = set(range(81)) - covered.keys()
    check(bad <= set(range(5, 12)) | set(range(29, 42)) | set(range(59, 66)),
          "common exception intervals")
    edge = {(i, (3*i+j) % 81) for i in bad for j in range(3)}
    core = bad
    while True:
        edge = {(i, j) for i, j in edge if i in core and j in core}
        new = {i for i, _ in edge} & {j for _, j in edge}
        if new == core:
            break
        core = new
    expected = {(10, 30), (30, 10), (37, 30), (39, 37), (40, 39), (40, 40)}
    check(edge == (set() if name == "sqrt2" else expected), "remaining edges")
    check(len(covered) == {"phi": 60, "sqrt5": 54, "sqrt2": 69, "sqrt8": 60}[name],
          "coverage")
    return covered, len(centres)


def genuine(row):
    name, b, c, d, upper, k = row
    check(d == b*b+4*c and 4 < d < upper**2, "row")
    check((2*upper+2)*10 < 3**k, "gap two")
    check(32*upper < 3**k or (name == "sqrt2" and 16*(upper+2) < 3**k),
          "dyadic clearance")
    p = [floor_x(row, i) for i in range(2*256+k+1)]
    digits = [0]+[p[i]-3*p[i-1] for i in range(1, 257)]
    carry = norm(row, p[0], 0)
    column_prefix = 0
    bins, stripped = {}, {}
    hits = 0
    for i in range(1, 257):
        q = 3**i
        a = digits[i]
        b_i = 2*p[i]+b*q
        f = norm(row, p[i], i)
        check(0 < f < b_i+1 and b_i*b_i+4*f == d*q*q, "genuine bracket")
        col = sum(digits[j]*digits[i-j] for j in range(1, i))
        column_prefix = 3*column_prefix+col
        carry = 3*carry-(2*p[0]+b)*a-col
        old_num = (p[i]-q*p[0])**2-q*column_prefix
        check(0 <= old_num <= 2*i*q and q*carry-old_num == f, "old square")
        z = ((carry % 8)*q-old_num) % (8*q)
        check(z == f, "initialized residue")
        if a == 2:
            core = f
            for prime in (2, 3, 5):
                while core % prime == 0:
                    core //= prime
            factor = f//core
            allowed = {"phi": (1, 5), "sqrt5": (1, 4, 5, 20),
                       "sqrt2": (1, 2), "sqrt8": (1, 4, 8)}
            check(factor in allowed[name], "primitive local part")
            for start in {0, i//2, i-1}:
                h = 3**(i-start)
                v = p[i]-h*p[start]
                check(v % 3 == 2 and h*h*norm(row, p[start], start)
                      - h*(2*p[start]+b*3**start)*v-v*v == f, "shift")
            if i > 1:
                check(all(passes(row, p.__getitem__, i-1)), "genuine checkpoint")
                hits += 1
            if 40 <= i <= 160:
                bins[i] = 3**40*z//q
                stripped[i] = 3**40*core//q
    # The last checkpoint is m=256, whose trit is at 257.
    if p[257] % 3 == 2:
        check(all(passes(row, p.__getitem__, 256)), "last genuine checkpoint")
        hits += 1
    n = len(bins)
    for sample in (bins, stripped):
        sums, products = set(), set()
        for u, v in combinations(sample.values(), 2):
            sums.add(u+v)
            products.add(u*v)
        check(len(products) == len(sums) == n*(n-1)//2, "finite distinctness")
    return hits, n, n*(n-1)//2


def padding(n):
    check(n >= 0, "pad length")
    return BLOCKS[0]*(n//5)+"2"*(n % 5)


def partial(row, covered):
    # Locate a productive cut, then try a finite set of final block choices.
    _, _, _, d, _, k = row
    a = floor_x(row, 8)
    for m in range(84, 125):
        cell = isqrt(4*d*3**(2*(m+3))) % 81
        if cell not in covered:
            continue
        pre = padding(m-1-8)+covered[cell]+"000022"
        pre += padding(2*m-8-len(pre)-60)
        for bits in product((0, 1), repeat=12):
            tail = pre+"".join(BLOCKS[t] for t in bits)+BLOCKS[0][:k]
            n = 8+len(tail)
            check(n == 2*m+k, "endpoint")
            val = a*3**len(tail)+int(tail, 3)

            def prefix(i):
                return val//3**(n-i)

            if all(passes(row, prefix, m)):
                check(prefix(m+1) % 3 == 2 and prefix(8) == a, "anchored partial")
                check(prefix(m) != floor_x(row, m), "off root")
                check(not any(marker in tail for marker in MARKERS), "unwanted exit")
                return m, int("".join(map(str, bits)), 2)
    raise ArithmeticError("no finite partial witness")


def omission():
    row, m = ROWS[0], 14483
    check(floor_x(row, m+5) % 243 == int("20102", 3), "genuine patch")

    def p(i):
        return floor_x(row, i)+(3**(i-m-3) if i >= m+3 else 0)

    check(p(m+5) % 243 == int("20202", 3), "trial patch")
    check(p(m+1) == floor_x(row, m+1), "fixed anchor")
    result = [passes(row, p, m+j) for j in (0, 2, 4)]
    check(result == [(True, True), (False, False), (True, True)], "one omission")
    print("phi patch 14483: 20102 -> 20202, 11 00 11")


def horizon():
    row = ROWS[3]
    anchor = floor_x(row, 7)
    check(anchor == 6185 and anchor % 3 == 2, "sqrt8 anchor")
    hist = [0]*5
    kept = []
    for tail in words(16):
        if "00" in tail[:4]:
            continue
        v = anchor*3**16+int(tail, 3)

        def p(i):
            return v//3**(23-i)

        first = next((j for j in range(4) if p(7+j) % 3 == 2
                      and not all(passes(row, p, 6+j))), 4)
        hist[first] += 1
        if first == 4:
            kept.append(tail)
    check(hist == [32320, 416, 0, 30, 2] and sum(hist) == 8*2**12, "census")
    check(kept == ["2022002022020220", "2022022200000200"], "survivors")
    for tail in kept:
        for extra in words(2):
            v = anchor*3**18+int(tail+extra, 3)

            def longer(i):
                return v//3**(25-i)

            check(longer(11) == floor_x(row, 11) and longer(11) % 3 == 2, "anchor 11")
            check(floor_x(row, 12) % 3 == 1 and longer(12) % 3 != 1, "first change")
            check(not all(passes(row, longer, 10)), "extension survived")
    print("sqrt8 first failures and survivors:", *hist, "extensions 0/8")


def positive_control():
    # Insert two prescribed pairs after a genuine eight-trit anchor on one path.
    row = ROWS[0]
    anchor = floor_x(row, 8)
    tail = "000022"
    sources = []
    masks = []
    for m, gap in ((100, 0), (420, 3)):
        n = 2*m-gap
        tail += padding(m-8-len(tail))
        p = anchor*3**len(tail)+int(tail, 3)
        a = 3**gap
        r = p*p % a
        modulus = 8 if gap == 0 else 1
        between = "0020222"+padding(n-m-7-60)
        for bits in product((0, 1), repeat=12):
            w = between+"".join(BLOCKS[t] for t in bits)
            sq = 5*int(w, 3)**2
            floor = (a*isqrt(sq)+r)//a
            low = 24*(a*floor-r)+19*a
            high = 300*(a*floor-r)+250*a+3
            if (low*low < (24*a)**2*sq and (300*a)**2*sq < high*high
                    and (floor+1-norm(row, p, m)) % modulus == 0):
                tail += w+"0020222"
                masks.append(int("".join(map(str, bits)), 2))
                sources.extend((m, n))
                break
        else:
            raise ArithmeticError("positive mask")
    check([8+j for j in range(len(tail)) if tail.startswith(MARKERS, j)] == sources,
          "unexpected positive checkpoint")
    check([(i, j) for i, j in combinations(sources, 2) if j <= 2*i]
          == [(100, 200), (420, 837)], "positive census")
    print("phi positive pairs 100/200 420/837 masks", *masks)


def balanced():
    alphabet = [v for v in product((0, 1), repeat=4) if sum(v[:2]) == sum(v[2:])]
    check(len(alphabet) == 6 and int(BLOCKS[1], 3)-int(BLOCKS[0], 3) == 18, "alphabet")
    distinct = 0
    for cols in product(alphabet, repeat=5):
        strings = ["".join(BLOCKS[t] for t in lane) for lane in zip(*cols)]
        a, b, c, d = (int(word, 3) for word in strings)
        check(a+b == c+d and "00" not in "".join(strings), "balanced panel")
        distinct += int(len({a, b, c, d}) == 4)
    print("balanced panels", 6**5, "four distinct", distinct)


def main():
    sys.stdout.reconfigure(newline="\n")
    source_check()
    print("row centres covered paired_genuine bins pairs_raw_and_stripped partial_m mask")
    for row in ROWS:
        covered, count = graph(row)
        print(row[0], count, len(covered), *genuine(row), *partial(row, covered))
    omission()
    horizon()
    positive_control()
    balanced()


if __name__ == "__main__":
    main()
