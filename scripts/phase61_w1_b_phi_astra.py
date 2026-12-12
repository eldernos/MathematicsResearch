"""Exact companion exits, avoiding-word controls and signed Fibonacci placements."""

import ast
import sys
from collections import Counter
from fractions import Fraction as Rat
from itertools import product
from math import gcd, isqrt
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    forbidden = {"float", "complex", "eval", "exec", "compile", "__import__", "pow"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            return False
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            return False
        if isinstance(node, ast.Name) and node.id in forbidden:
            return False
        if isinstance(node, ast.Attribute) and node.attr in forbidden:
            return False
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                return False
    return True


def floors(q):
    s = isqrt(5 * q * q)
    return (q + s) // 2, s


def norms(q, p, s):
    return q * q + q * p - p * p, 5 * q * q - s * s


def region(q, t):
    if 81 * t < 4 * q:
        return "L"
    if 2 * t > q:
        return "H"
    return "O" if t % 2 else "E"


TENTHS = (0, 1, 7, 3, 9)
EDGES = (
    (),
    ("2E+", "2L+", "3H+", "3O+", "3O-"),
    ("1H+", "1O+", "1O-", "1L-", "2H-"),
    ("4H+", "4O+", "4O-", "4L-", "5H-"),
    ("2O+", "2O-", "2L-", "3H-", "3E-"),
)
SQ = 10**9
ROOT = isqrt(5 * SQ * SQ)
LO, HI = Rat(ROOT, SQ), Rat(ROOT + 1, SQ)
LOW, HIGH = Rat(4, 81), Rat(1, 2)


def exit_bounds():
    require(ROOT * ROOT < 5 * SQ * SQ < (ROOT + 1)**2, "root enclosure")
    squares = {x * x % 81 for x in range(81)}
    for j in range(1, 5):
        small = [k for k in range(-41, 42) if k % 81 in squares and k % 4 == 3
                 and (k - TENTHS[j]**2) % 5 == 0]
        require((min(k for k in small if k > 0), min(-k for k in small if k < 0))
                == ((31, 29) if j in (1, 4) else (19, 41)), "signed norm minima")
        b = (0, 0, 1, 1, 2)[j]
        cp = int(j >= 3)
        lower = 3 * (j - HIGH) - 2 * b * HI
        upper = 3 * (j - LOW) - 2 * b * LO + Rat(b * b + 2 * b, 243)
        cells = set()
        for dest in range(1, 6):
            wide = "E" if (dest - cp) % 2 == 0 else "O"
            for zone, left, right in (
                ("H", dest - 1, dest - HIGH),
                (wide, dest - HIGH, dest - LOW),
                ("L", dest - LOW, dest),
            ):
                # Include the closed wide endpoints; H has two open ends here.
                if zone == wide:
                    meets = lower <= right and left <= upper
                elif zone == "H":
                    meets = lower < right and left < upper
                else:
                    meets = lower <= right and left < upper
                if meets:
                    cells.add(f"{dest}{zone}")
        require(cells == {label[:2] for label in EDGES[j]}, "outer envelope")
        center = (3 * TENTHS[j]) % 10
        v = Rat(2 * center, 10) - cp
        dest = (0, 3, 1, 4, 2)[j]
        require(dest - HIGH < 2 * LO * v - v * v * Rat(1, 243)
                and 2 * HI * v < dest - LOW, "signed center")


def avoiding_exits():
    # The norm at the successor is between low and high. Enclose its tail.
    for cp, low, high, left, right in (
        (0, 1, Rat(3, 2), Rat(1, 9), Rat(2, 9)),
        (1, 4 - LOW, 4, Rat(25, 27), Rat(26, 27)),
        (1, 2 - LOW, 2, Rat(19, 27), Rat(20, 27)),
    ):
        require(4 * HI * left < 2 * HI * cp + low and
                high + Rat(1, 243) < 2 * LO * (2 * right - cp), "forced digit gap")
    targets = {(1, "2L+"), (1, "3H+"), (2, "1H+"), (2, "1L-"),
               (3, "4H+"), (3, "5H-"), (4, "3H-")}
    witnesses = {}
    cells = [("", Rat(0), Rat(1))]
    for _ in range(10):
        cells = [(word + str(d), lo + d * step, lo + (d + 1) * step)
                 for word, lo, hi in cells for step in ((hi - lo) * Rat(1, 3),)
                 for d in (0, 2)]
        for word, yl, yh in cells:
            for j, label in sorted(targets - witnesses.keys()):
                a, c = (0, 0) if j in (1, 3) else (2, 1)
                cp = int(j >= 3)
                ul, uh = (a + yl) * Rat(1, 3), (a + yh) * Rat(1, 3)
                vl, vh = 2 * ul - c, 2 * uh - c
                zl, zh = 2 * yl - cp, 2 * yh - cp
                if not (0 <= vl <= vh <= 1 and 0 <= zl <= zh <= 1):
                    continue
                if not (j - HIGH < 2 * LO * vl - vh * vh * Rat(1, 81)
                        and 2 * HI * vh < j - LOW):
                    continue
                dest = int(label[0])
                low, high = ((dest - 1, dest - HIGH) if label[1] == "H"
                             else (dest - LOW, dest))
                if not (low < 2 * LO * zl - zh * zh * Rat(1, 243)
                        and 2 * HI * zh < high):
                    continue
                positive = 10 * uh < TENTHS[j]
                negative = 10 * ul > TENTHS[j]
                if (label[2] == "+" and positive) or (label[2] == "-" and negative):
                    witnesses[j, label] = word
        if len(witnesses) == len(targets):
            break
    require(witnesses.keys() == targets, "all surviving Cantor cylinders")
    require(25 * 2 * HI < 27 * (HI + 2) and
            9 * (1 - LOW + Rat(4, 81**2)) < 4 * LO * Rat(26, 27),
            "incoming branch 1 forces 221 on the branch 5 exit")
    def odd_interval(j, ul, uh, qmin):
        c = 1 - j % 2
        vl, vh = 2 * ul - c, 2 * uh - c
        return (0 <= vl <= vh <= 1 and j - HIGH < 2 * LO * vl - vh * vh * Rat(1, qmin)
                and 2 * HI * vh < j - LOW)

    for j in range(1, 5):
        center = Rat(TENTHS[j], 10)
        require(odd_interval(j, center - Rat(1, 243), center + Rat(1, 243), 81),
                "deep inverse rotations")
    for (j, label), word in witnesses.items():
        if (j, label) == (3, "5H-"):
            continue
        den = 3**len(word)
        a = 2 if j in (2, 4) else 0
        vl = (a + Rat(int(word, 3), den)) * Rat(1, 3) - Rat(TENTHS[j], 10)
        vh = vl + Rat(1, 3 * den)
        pred = j
        for r in range(1, 5):
            pred = (0, 2, 4, 1, 3)[pred]
            center = Rat(TENTHS[pred], 10)
            require(odd_interval(pred, center + vl * Rat(1, 3**r),
                                 center + vh * Rat(1, 3**r), 3**8), "incoming rotation")
    print("successor cylinders", " ".join(f"{j}/{s}={witnesses[j,s]}" for j, s in sorted(targets)))
    depth = 10000
    top = 3**depth
    p, _ = floors(top)
    digits = []
    value = p - top
    for _ in range(depth):
        value, d = divmod(value, 3)
        digits.append(str(d))
    require(value == 0, "fractional prefix")
    expansion = "".join(reversed(digits))
    actual = []
    for (j, label), word in sorted(witnesses.items()):
        a = "0" if j in (1, 3) else "2"
        n = expansion.find(a + word, 4)
        require(n >= 4, "missing genuine surviving cylinder")
        q = 3**n
        p, s = floors(q)
        pp, ss = floors(3 * q)
        t, tp = s * s % q, ss * ss % (3 * q)
        _, e = norms(q, p, s)
        _, ep = norms(3 * q, pp, ss)
        x = 10 * p + TENTHS[j]
        positive = x * x - 10 * q * x - 100 * q * q > 0
        require(e + t == j * q and region(q, t) == "O"
                and ep + tp == int(label[0]) * 3 * q
                and region(3 * q, tp) == label[1] and positive == (label[2] == "+"),
                "fixed-root cylinder cross-check")
        actual.append(n)
    print("actual cuts for the seven cylinders", *actual)


def full_turn_witnesses():
    cuts = ((), (1975, 25539, 2940, 1381, 7442), (15740, 1380, 7441, 94025, 10508),
            (49883, 1972, 1571, 7443, 4657), (1973, 18190, 58668, 2814, 1572))
    for j in range(1, 5):
        for label, n in zip(EDGES[j], cuts[j], strict=True):
            q = 3**(n + 1)
            p, s = floors(q)
            three = floors(27 * q)[0] - 27 * p
            for step in range(6):
                f, e = norms(q, p, s)
                t = s * s % q
                branch = (e + t) // q
                zone = region(q, t)
                require(0 < f < 2 * p - q + 1 and 0 < e < 2 * s + 1, "full turn floors")
                if step == 0:
                    require(str(branch) + zone == label[:2], "full turn destination")
                else:
                    require(zone == "O", "missing incoming odd hit")
                if step == 1:
                    x = 10 * p + TENTHS[j]
                    require(branch == j and (x*x - 10*q*x - 100*q*q > 0) == (label[2] == "+"),
                            "full turn sign")
                q, p, s = q // 3, p // 3, s // 3
            if (j, label) == (3, "5H-"):
                require(three == int("221", 3), "full turn forbidden exit")
            elif label in ("2L+", "3H+", "1H+", "1L-", "4H+", "3H-"):
                require(all((three // z) % 3 != 1 for z in (1, 3, 9)), "three avoiding digits")
    print("full incoming turns: all 20 signed cells, six exits with three outer trits")


def genuine_exits(last):
    examples = [{} for _ in EDGES]
    hits = 0
    q = 3**(last + 1)
    p, s = floors(q)
    for n in range(last, 3, -1):
        pp, ss = p, s
        q //= 3
        p, a = divmod(pp, 3)
        s, b = divmod(ss, 3)
        f, e = norms(q, p, s)
        fp, ep = norms(3 * q, pp, ss)
        t, tp = s * s % q, ss * ss % (3 * q)
        c, cp = s - 2 * p + q, ss - 2 * pp + 3 * q
        require(p >= q and 0 < f < 2 * p - q + 1 and 0 < e < 2 * s + 1,
                "true floor brackets")
        require(c in (0, 1) and cp in (0, 1) and b == 2 * a + cp - 3 * c
                and e == 4 * f - c * (4 * p - 2 * q + c), "carry or paired norm")
        require(fp == 9 * f + 3 * a * (q - 2 * p) - a * a
                and ep == 9 * e - 6 * b * s - b * b, "transport")
        if region(q, t) != "O":
            continue
        j, r = divmod(e + t, q)
        dest, rp = divmod(ep + tp, 3 * q)
        require(r == rp == 0 and 1 <= j <= 4, "branches")
        require((a, b, cp) == ((0, 0, 0), (2, 1, 0), (0, 1, 1), (2, 2, 1))[j - 1],
                "digit labels")
        x = 10 * p + TENTHS[j]
        k = x * x - 10 * q * x - 100 * q * q
        require(k % 4 == 3 and k != 0, "signed integer")
        label = f"{dest}{region(3 * q, tp)}" + ("+" if k > 0 else "-")
        require(label in EDGES[j], "unlisted fixed-root successor")
        examples[j][label] = n
        hits += 1
    for j in range(1, 5):
        require(set(examples[j]) == set(EDGES[j]), "missing genuine witness")
    print("odd sources", hits, "over 4.." + str(last))
    for j in range(1, 5):
        print("source", j, " ".join(f"{s}={examples[j][s]}" for s in EDGES[j]))


def extended_target():
    windows = ("201", "0221", "2201")
    for word in windows:
        for gap in range(2, len(word)):
            require(all(not new.startswith(word[gap:]) for new in windows), "overlap")
    length = Rat(0)
    for n, num, den, last in ((7443, 229, 2187, 4), (4657, 691, 6561, 5)):
        q = 3**(n - 1)
        require(floors(q * den)[0] - den * floors(q)[0] == num, "actual added cylinder")
        ul, uh = Rat(num, den), Rat(num + 1, den)
        for i, j in enumerate((1, 3, last)):
            cp = (2 * ul).__floor__()
            require(cp == (2 * uh).__floor__(), "target carry")
            vl, vh = 2 * ul - cp, 2 * uh - cp
            err = Rat(1, 3**(12+i))
            tl, th = j - 2 * HI * vh, j - 2 * LO * vl + err * vh * vh
            raw_branch = (LO * ul).__floor__() + 1
            rl, rh = raw_branch - HI * uh, raw_branch - LO * ul + err * uh * uh
            require(0 < rl <= rh < 1 and Rat(1, 20000) < tl <= th < 1
                    and all(rh < Rat(a, 1000) or rl > Rat(b, 1000)
                            for a, b in ((345, 419), (669, 709), (172, 212))), "old target")
            if i < 2:
                require(LOW < tl <= th < HIGH and (j-cp) % 2 == 1, "incoming odd")
            else:
                lo, hi = (6364, 43173) if j == 4 else (981825, 994096)
                require(lo < tl * 10**6 <= th * 10**6 < hi, "marked non-wide exit")
            a = (3 * ul).__floor__()
            require(a == (3 * uh).__floor__(), "cylinder transport")
            ul, uh = 3 * ul - a, 3 * uh - a
        length += Rat(1, den)
    require(3 * 230 < 691 and length == Rat(4, 6561) and
            length + Rat(579024, 10**6) > Rat(579633, 10**6), "disjoint additional length")
    print("new three-cut target adds at least 4/6561 beyond the old union")


def symbolic_bands():
    l, h = Rat(9, 13), Rat(3, 4)
    windows = [(l * d, h * d) for d in (Rat(1, 3), Rat(1, 9))]
    windows += [((2 + x) * Rat(1, 3), (2 + y) * Rat(1, 3))
                for x, y in windows]
    for (u, w), j, wide in zip(windows, (3, 1, 3, 2), (False, True, False, True)):
        c = (2 * u).__floor__()
        require((2 * w).__floor__() == c, "carry enclosure")
        v, z = 2 * u - c, 2 * w - c
        a, b = j - 2 * HI * z, j - 2 * LO * v + Rat(1, 3**12)
        # In I/3, v reaches 1/2. In the 2-start short-gap interval
        # the branch can differ from the I/3 one; both lie above W.
        require(0 < a <= b < 1, "companion branch enclosure")
        if wide:
            require(LOW < a and b < HIGH and (j - c) % 2 == 1
                    and 10 * w < TENTHS[j], "symbolic odd signed band")
        else:
            require(a > HIGH or b < LOW, "symbolic wide exclusion")
        require(a > Rat(1, 20000), "symbolic narrow exclusion")
        i = (LO * u).__floor__() + 1
        ra, rb = i - HI * w, i - LO * u + Rat(1, 3**12)
        require(0 < ra <= rb < 1 and all(rb < Rat(lo, 1000) or ra > Rat(hi, 1000)
                for lo, hi in ((345, 419), (669, 709), (172, 212))), "symbolic A")


BLOCKS = (int("02002", 3), int("00202", 3))


def local_controls():
    cases = 0
    for words in product(BLOCKS, repeat=6):
        digits = "".join("02002" if w == BLOCKS[0] else "00202" for w in words) + "0"
        q, p = 1, 1
        for n, digit in enumerate(digits[:-1], 1):
            q, p = 3 * q, 3 * p + int(digit)
            c = int(digits[n] == "2")
            s = 2 * p - q + c
            if n < 5:
                continue
            for v in norms(q, p, s):
                require(v % 8 != 0 and v % 25 != 0 and v % 243 != 0,
                        "exceptional prime valuation")
            cases += 1
    roots = 0
    for d, bound in ((7, 2), (11, 2), (19, 2), (49, 2), (121, 2),
                     (77, 4), (133, 4), (7 * 11 * 19, 8)):
        for n in range(5):
            q = 3**n
            for c in (0, 1):
                values = [norms(q, p, 2 * p - q + c) for p in range(d)]
                for row in zip(*values):
                    require(sum(v % d == 0 for v in row) <= bound, "CRT roots")
                    roots += 1
    injections = 0
    for length in range(1, 13):
        d = 243**length + 2
        tails = [0]
        for _ in range(length):
            tails = [243 * tail + digit for tail in tails for digit in BLOCKS]
        for suffix in range(5):
            residues = {(3**suffix * (243**length * 17 + t) + 2) % d for t in tails}
            require(len(residues) == 2**length, "separated tails modulo divisor")
            injections += 1
    echo_count = 0
    for pre in (1, 4, 14):
        q0 = 1 if pre == 1 else 3 if pre == 4 else 9
        for length in range(1, 7):
            scale = 243**length
            tails = [0]
            for _ in range(length):
                tails = [243 * tail + digit for tail in tails for digit in BLOCKS]
            for tail in tails:
                for defect in (-36, 0, 36):
                    w = tail + defect
                    if not 0 <= w < scale:
                        continue
                    x, y = scale * (scale * pre + tail) + w, q0 * scale * scale
                    require((q0 * (x - w) - pre * y)**2 == q0 * y * (w - defect)**2,
                            "echo surface")
                    echo_count += 1
    print("BA controls: valuation cuts", cases, "CRT bounds", roots,
          "injections", injections, "echoes", echo_count)


def core(residue, b):
    if 40 * residue >= 23 * b and 12 * residue <= 7 * b:
        return "E"
    if 100 * residue >= 27 * b and 100 * residue <= 28 * b:
        return "A"
    return ""


def fib_checks(last):
    vl, vh = Rat(7, 50), Rat(53, 300)
    require(LOW + Rat(1, 10) < 1 - 2 * HI * vh and
            1 - 2 * LO * vl + Rat(1, 81) * vh * vh < HIGH - Rat(1, 10),
            "uniform even-wide core")
    ul, uh = Rat(53, 200), Rat(57, 200)
    require(Rat(345, 1000) + Rat(1, 200) < 1 - HI * uh and
            1 - LO * ul + Rat(1, 81) * uh * uh < Rat(419, 1000) - Rat(1, 200),
            "uniform A core")
    a, b = 1, 0
    counts, examples = Counter(), {}
    checks = 0
    for k in range(1, last + 1):
        a, b = a + b, a
        h = 2 * a - b
        sign = (-1)**k
        require(h * h - 5 * b * b == 4 * sign and (a * a - sign) % b == 0, "Cassini")
        r, v = b, 0
        while r % 3 == 0:
            r //= 3
            v += 1
        require(3**v <= 3 * k, "3-part bound")
        q, top = 1, 0
        while 300 * q <= b * b:
            q, top = 3 * q, top + 1
        if top < 4:
            continue
        for offset in range(min(5, top - 4) + 1):
            n = top - offset
            qn = q // 3**offset
            require(100 * qn <= b * b and n >= v, "early cut")
            p, z = divmod(qn * a, b)
            s, zc = divmod(qn * h, b)
            label = core(z, b)
            for raw, mult, num, den in ((z, 1, 7, 12), (zc, 2, 3, 20)):
                u = raw // 3**v
                require(raw % 3**v == 0 and u == (3**(n - v) * mult * a) % r, "seed")
                d = den * u - num * r
                g = gcd(mult * den, r)
                t = mult * den * 3**(n - v)
                require(gcd(d, r) == g and (d * d - sign * t * t) % r == 0,
                        "grid-defect congruence")
                checks += 1
            if not label:
                continue
            require((p, s) == floors(qn), "signed rational floor agreement")
            err = Rat(2 * qn, b * (h + 2 * b))
            lo, hi = (err, 0) if sign == 1 else (0, err)
            signed = min(Rat(z, b) - lo, 1 - Rat(z, b) - hi,
                         Rat(zc, b) - 2 * lo, 1 - Rat(zc, b) - 2 * hi)
            require(signed > Rat(1, 10), "joint signed margin")
            if label == "E":
                t = s * s % qn
                margin = min(Rat(t, qn) - LOW, HIGH - Rat(t, qn))
                require(t % 2 == 0 and margin > Rat(1, 10), "even-wide margin")
            else:
                raw = Rat(p * p % qn, qn)
                margin = min(raw - Rat(345, 1000), Rat(419, 1000) - raw)
                require(margin > Rat(1, 200), "A margin")
            kind = "Pell" if k % 6 == 0 else "down" if sign == 1 else "up"
            counts[kind, label] += 1
            examples[kind, label] = (k, n, offset)
    require(len(counts) == 6, "every signed/core combination")
    print("Fibonacci indices 1.." + str(last), "grid congruences", checks)
    for key in sorted(counts):
        print(*key, counts[key], "last (k,n,offset)", *examples[key])


def main():
    source = Path(__file__).read_text(encoding="utf-8")
    fixtures = ("x=0.5", "x=1j", "x=a/b", "assert x", "x=float(v)", "x=complex(v)",
                "x=builtins.float", "x=3**-2")
    require(audit(source) and all(not audit(s) for s in fixtures), "source AST")
    exit_bounds()
    avoiding_exits()
    genuine_exits(1600)
    full_turn_witnesses()
    extended_target()
    symbolic_bands()
    local_controls()
    fib_checks(480)
    print("AST and all exact checks passed")


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    main()
