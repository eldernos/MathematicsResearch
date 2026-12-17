"""Exact checks for reflected quadratic gaps, difference counts and shell budgets."""

import ast
from collections import Counter
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import sys


def check(ok, why):
    if not ok:
        raise ValueError(why)


def audit(source):
    banned = {"float", "complex", "eval", "exec", "compile", "pow"}
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Div, ast.Assert)), "division or assertion")
        if isinstance(node, ast.Constant):
            check(type(node.value) in (int, bool, str, bytes, type(None)), "literal")
        if isinstance(node, ast.Name):
            check(node.id not in banned, "name")
        if isinstance(node, ast.Attribute):
            check(node.attr not in banned, "attribute")
        if isinstance(node, ast.alias):
            check(node.name.split(".")[-1] not in banned, "import")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            check(isinstance(node.right, ast.Constant)
                  and type(node.right.value) is int and node.right.value >= 0, "power")
        if isinstance(node, ast.AugAssign):
            check(not isinstance(node.op, ast.Pow), "augmented power")


def self_test():
    source = Path(__file__).read_bytes()
    check(b"\r" not in source and source.endswith(b"\n"), "line endings")
    audit(source)
    bad = ("a=0.5", "a=2j", "float(1)", "complex(1)", "x=1/3", "x/=3",
           "assert False", "eval('0')", "exec('a=1')", "f=builtins.eval",
           "from builtins import exec as f", "x=2**-1", "x**=k", "pow(2,-1)")
    for fixture in bad:
        try:
            audit(fixture)
        except ValueError:
            continue
        raise ValueError("audit missed " + fixture)
    return len(bad)


def margins():
    # Alternating integral expansion of 4 arctan(1).
    pi_lo = 4 * sum(Q((-1 if k & 1 else 1), 2*k+1) for k in range(1024))
    pi_hi = pi_lo + Q(4, 2049)
    check(Q(25, 8) < pi_lo < pi_hi < Q(22, 7), "pi bounds")
    check(Q(2, 3)**5 * 67**5 < 40**4 * 9 * 8, "4cK0")
    slack = (Q(87, 50) - Q(59, 50))**4 - 16 * Q(8, 5)**2 * (
        Q(1, 67) + 4*(Q(11, 200) + Q(2, 125)))**5
    check(slack == Q(599611688672412176, 1030063710784912109375), "P margin")
    check(Q(22, 7)**2 < 10 and Q(10, 192) < Q(11, 200), "original shells")
    check(Q(10, 1536) + Q(1, 1024) < Q(1, 128), "reduced shells")
    check(8*(1 << 16)*32 == 1 << 24, "original absorption")
    budget = Q(32, 31)*(Q(10, 192) + Q(1, 2048) + Q(2, 125*32) + Q(4, 67*(1 << 24)))
    check(Q(11, 200)-budget == Q(22091401, 102088704000), "remaining P budget")
    grid = 512
    boxes = sum(max(0, min(grid, isqrt(i*i + grid*grid//8)) - i - 1)
                for i in range(grid))
    lower = Q(28 * boxes, 11 * grid * grid) - Q(1, 4)
    removal = Q(2, 15) * Q(2, 3) * Q(4, 5)
    repeats = Q(3, 2)**2 * Q(2, 15) * Q(1, 12)
    check(boxes == 35666 and lower == Q(34719, 360448), "box count")
    check(lower - removal - repeats == Q(17087, 81100800), "difference margin")
    check(96**3 > 4 * 60**3, "change of scale")
    check(Q(8, 5)**3 > 4 and Q(1, 15)-4*Q(8, 5)**2*Q(1, 160) == Q(1, 375),
          "ordinary orientation")
    check((2*16384)**16 == (1 << 16)**15, "growth screen")
    check(Q(87, 50) * (1 + Q(1, 256) + Q(16*256, 1 << 32)) < Q(7, 4),
          "Abel localization")
    check(8*(1 << 16)*4 == 1 << 21 and Q(3, 4)*Q(1, 96) == Q(1, 128),
          "absorption")
    return f"P={slack} boxes={boxes} margin={lower - removal - repeats}"


def shell(n, b):
    power = (100*b)**10
    if power <= n:
        return -1
    j = (((power-1)//n).bit_length()-1)//10
    check(n << (10*j) < power <= n << (10*j+10), "shell ends")
    return j


def weight(n, p, r, sigma):
    return max(0, min(n, r-3) - max(p, sigma[r-3]) + 1)


def finite_lemmas():
    for k in (0, 1, 2, 12, 31):
        b = 3 << k
        check(shell(300**10, b) == k-1, "exact upper end")
        check(shell(300**10-1, b) == k, "strict lower end")
        check(shell(300**10+1, b) == k-1, "inside upper end")
    # An interval fixture only, with no assertion of a genuine carry.
    check([weight(n, 4, 19, [13]*17) for n in (4, 12, 13, 14, 16, 19)]
          == [0, 0, 1, 2, 4, 4], "clipping")
    size = 12
    triples = terminal = 0
    for mask in range(1 << size):
        e = [i+1 for i in range(size) if (mask >> i) & 1]
        sums = Counter(x+y for x in e for y in e)
        diffs = Counter(y-x for x in e for y in e if y > x)
        bad = {s for s in sums if sums[s] > 2}
        incident = {x: {x+y for y in e if x+y in bad} for x in e}
        total = sum(map(len, incident.values()))
        degree = max(map(len, incident.values()), default=0)
        check(total <= 2*sum(sums[s]-2 for s in bad) + len(e), "bad mass")
        common = sum(k*(k-1)//2 for i, x in enumerate(e) for y in e[i+1:]
                     for k in [len(incident[x] & incident[y])])
        triple = sum(k*(k-1)*(k-2)//2 for k in diffs.values())
        check(3*sum(max(k-2, 0) for k in diffs.values()) <= triple <= common,
              "repeated differences")
        check(4*common <= degree*degree*total, "intersections")
        triples += int(triple > 0)
        lengths = Counter()
        for p, r in zip(e, e[1:]):
            lengths[r-p] += 1
            # At n=p the newly admitted successor r is always beyond n.
            charge = sum(k*(k-1) for k in lengths.values())
            excess = sum(v-2 for s, v in sums.items() if s <= 2*p and v > 2)
            check(charge <= 2*excess + sum(x <= p for x in e), "cross pairs")
            terminal += int(lengths[r-p] > 1)
    check(triples and terminal, "empty fixture")
    return f"supports={1 << size} triple_positive={triples} terminal_repeats={terminal}"


def planted():
    cases = ((4, 2, {1, 4, 6, 8, 9}, 10, -4), (3, 1, {2, 3, 7, 8}, 8, 5))
    for h, c, e, end, expected in cases:
        t, s = -c, 0
        for m in range(1, end+1):
            s += int(m in e)
            t = 2*t - sum(m-i in e for i in e) + h*(m in e)
            check((-h < t < s) == (m < end), "exit column")
        check(t == expected, "wrong exit")
    return "planted_exits=10/-4,8/5"


def digits(h, c, width):
    # Two independent floors for z and the ordinary fractional part x-1.
    scale = 1 << width
    rad = h*h-4*c
    a = (h*scale - isqrt(rad*scale*scale) - 1)//2
    ordinary = (isqrt(2*scale*scale)-scale if h == 4
                else (isqrt(5*scale*scale)-scale)//2)
    check(a + ordinary == scale-1, "reflection")
    d = bytes([0]) + bytes(int(b) for b in format(a, f"0{width}b"))
    other = bytes(int(b) for b in format(ordinary, f"0{width}b"))
    check(len(d) == width+1 and len(other) == width, "digit width")
    # Check both polynomial signs directly at EVERY prefix. D is the lower
    # numerator, v=2A-HB, and D+v+1 is the upper numerator.
    delta, v = c, -h
    check(delta > 0 > delta+v+1, "empty bracket")
    for bit, raw in zip(d[1:], other):
        check(bit + raw == 1, "wrong direction")
        delta = (delta << 2) + ((v << 1)+1 if bit else 0)
        v = (v+bit) << 1
        check(delta > 0 > delta+v+1, "prefix bracket")
    check(delta == a*a - h*a*scale + c*scale*scale, "final bracket")
    return d


def convolution(d):
    width = len(d)-1
    check(width < 1 << 24, "convolution radix")
    slots = bytearray(3*len(d))
    slots[::3] = d
    raw = (int.from_bytes(slots, "little")**2).to_bytes(6*len(d), "little")
    counts = [int.from_bytes(raw[k:k+3], "little") for k in range(0, 3*len(d), 3)]
    for m in list(range(513)) + [width//2, width-1, width]:
        check(counts[m] == sum(d[i]*d[m-i] for i in range(1, m)), "convolution")
    return counts


def root(h, c, limit):
    width = limit + 64
    d = digits(h, c, width)
    counts = convolution(d)
    occ = [i for i, bit in enumerate(d) if bit]
    check(occ[-1] > limit, "successor missing")
    carry, sigma, ones, energy = [-c], [0], [0], [0]
    positive = 1
    zeros = []
    for m in range(1, width+1):
        t = 2*carry[-1] - counts[m] + h*d[m]
        carry.append(t)
        ones.append(ones[-1]+d[m])
        sigma.append(m if counts[m] else sigma[-1])
        energy.append(energy[-1]+(counts[m]-2)**2)
        check(-h < t < ones[m], "carry wall")
        other_count = m-1 - 2*ones[m-1] + counts[m]
        positive = 2*positive - other_count - (h-2)*(1-d[m])
        check(0 < positive <= m+2+h, "ordinary carry")
        if not t and m <= limit:
            zeros.append(m)
    check(zeros == ([1, 4, 6, 9, 10] if h == 4 else [5, 12, 21]), "zeros")
    passes, deep, eligible = [], [], 0
    for p, r in zip(occ, occ[1:]):
        if p > limit:
            break
        if r-p < 3:
            continue
        eligible += 1
        interval = [m for m in range(p, r-2) if not carry[m]]
        passing = carry[r-3] == 0
        start = max(p, sigma[r-3])
        check(interval == (list(range(start, r-2)) if passing else []), "zero run")
        if passing:
            passes.append((p, r))
            deep.extend(interval)
    check(passes == ([(1, 4)] if h == 4 else [(3, 8)]), "passes")
    qualified = beyond = last_bad = last_budget = 0
    rows = []
    for n in range(2, limit+1, 2):
        weights = [weight(n, p, r, sigma) for p, r in passes if p <= n]
        check(sum(weights) == sum(m <= n for m in deep), "independent clipping")
        beyond += int(any(p <= n < r and weight(n, p, r, sigma) for p, r in passes))
        bins = Counter(shell(n, b) for b in weights if (100*b)**10 > n)
        long_mass = sum(b for b in weights if shell(n, b) >= 0)
        check(long_mass == sum(weights), "finite threshold")
        if any((64*k*(1 << j)*(j+1)**2)**2 > 10000*n for j, k in bins.items()):
            last_bad = n
        if (200*long_mass)**5 > 11**5*n**3:
            last_budget = n
        en = energy[n//2]
        good = 50*en >= 87*(n//2)
        qualified += int(good)
        if n >= 16384:
            check(good and sum(weights) == 1, "large cut")
        if n in (16384, 131072, limit):
            rows.append(f"H={h} N={n} S={ones[n]} E={en} G={sum(weights)} j={max(bins)}")
    check(beyond > 0, "terminal pass unused")
    rows.append(f"H={h} eligible={eligible} passes={passes} zeros={zeros} "
                f"energy_cuts={qualified} terminal_paid={beyond} "
                f"last_shell_fail={last_bad} last_budget_fail={last_budget}")
    return rows


def main():
    lines = [f"audit_negative={self_test()}", margins(), finite_lemmas(), planted()]
    for h, c in ((4, 2), (3, 1)):
        lines.extend(root(h, c, 262144))
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
