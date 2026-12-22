"""Finite certificate. Compare local forecasts with a separate whole-tree calculation."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, floor
from pathlib import Path
import sys

# Support python -I without adding the caller's working directory.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import selector as ref


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


D = 8192
blocks = tuple(permutations((0, 1, 2)))
leaves = tuple(product(blocks, repeat=3))


def oracle_phase(turn):
    # For D=8192, three common Machin terms and Taylor degree checked below.
    pi = sum(F((-1)**i * c, (2*i+1) * q**(2*i+1))
             for i in range(3) for c, q in ((16, 5), (-4, 239)))
    x = F(floor(2*pi*D*(turn-floor(turn))), D)
    components = [F(0), F(0)]
    for j in range(degree + 1):
        components[j % 2] += (-1)**(j//2) * x**j / factorial(j)
    return tuple(floor(D*y) for y in components)


degree = next(k for k in range(7, 100) if F(7**(k+1), factorial(k+1)) <= F(1, D))


def brute_force(columns):
    """No cut generator, local means, phase evaluator or greedy rule from selector."""
    raw = {}
    totals = Counter()
    for leaf in leaves:
        labels = (0,)*4 + sum(leaf, ())
        for n in range(18, 26):
            upper = n - n % 2 + 1
            turn = sum(F(2*columns[labels[m//2]], m) * F(3)**(n-m)
                       for m in range(1, upper+1, 2))
            z = oracle_phase(turn)
            raw[leaf, n] = z
            lower_node = leaf[:1 if n < 24 else 2]
            for a in (0, 1):
                totals[lower_node, n, a] += z[a]

    # Prefix vector at each leaf in units 1/(36D), then aggregate by ancestry.
    grouped = defaultdict(lambda: [0]*16)
    for leaf in leaves:
        cumulative = [0, 0]
        for i, n in enumerate(range(18, 26)):
            ancestor = leaf[:1 if n < 24 else 2]
            for a in (0, 1):
                cumulative[a] += 36*raw[leaf, n][a] - (1 if n < 24 else 6)*totals[ancestor, n, a]
                for depth in range(4):
                    grouped[leaf[:depth]][2*i+a] += cumulative[a]
    return {node: F(sum(x*x for x in vector), (6**(3-len(node)))**2)
            for node, vector in grouped.items()}


def report(title, choices):
    nums = [score*36**2 for score, p in choices]
    check(all(x.denominator == 1 for x in nums), title)
    winner, p = min(choices)
    if winner:
        # Compare sqrt(scores) after allowing 150/D error on either side.
        second = sorted(choices)[1][0]
        gap = second - winner - 300**2
        check(gap > 0 and gap**2 > 4*300**2*winner, title)
    print(title, *(int(x) for x in nums), '->', ''.join(map(str, p)))
    return p


def tree_check():
    for length in range(1, 4):
        error = sum(F(c, (2*length+1)*q**(2*length+1)) for c, q in ((16, 5), (4, 239)))
        check((error <= F(1, 2*D)) == (length == 3), "Machin length")
    expected = brute_force((0, 1, 2))
    check(len(expected) == 259 and expected[()] == 0, "root")
    check(set(brute_force((1, 1, 1)).values()) == {0}, "all classes")
    comparisons = Counter()
    for j in range(3):
        for node in product(blocks, repeat=j):
            scores = list(ref.scores(2, True, [0]*4, list(node), comparisons))
            check([p for score, p in scores] == list(blocks), node)
            for score, p in scores:
                check(score * 36**2 == expected[node+(p,)], (node, p))
    trace, work = [], Counter()
    labels = ref.prefix('Early', 25, trace=trace, visits=work)
    print("D", D, "degree", degree, "leaves", len(leaves), "scored nodes", len(expected)-1)
    print("oracle phases per row", len(leaves)*8, "local phases all nodes",
          comparisons['phase'], "greedy phases", work['phase'])
    print("columns 012 021 102 120 201 210 in units 1/(36D)^2")
    winners = [report("block"+str(i), row) for i, row in enumerate(trace, 1)]
    forced = report("after012012", list(ref.scores(2, True, [0]*4, [blocks[0]]*2)))
    check(winners == [blocks[0], blocks[3], blocks[2]] and forced == blocks[1], "influence")
    check(tuple(labels[4:]) == sum(winners, ()), "stream")


def continuation_checks():
    check([ref.schedule(r, True)[2] for r in (1, 2, 3, 215, 216, 728, 729, 1728)]
          == [1, 3, 1, 1, 2, 2, 3, 4], "width")
    for early, width in ((True, 3), (False, 2)):
        b, h, cols, template = next(ref.tests(216, early, 6, 2))
        check((b, h, len(cols), template) == (2, -216, width, None), "history")
    check(list(ref.windows(9, 3, 3, 2, 3)) ==
          [(3**n, (n//2)*2+1, 1 + (n >= 24), 2 + (n >= 20))
           for n in range(18, 26)], "cuts")
    # A valid -x/2 template and its malformed extension.
    bits = "10" + "10" + "0" + "10" + "10" + "11110" + "0" + "0" + "0"
    value = ref.evaluator(ref.decode(bits, 1), 2, 9, 3, D)
    check(value([F(2, 3)]) == F(-1, 3), "negative coefficient")
    for bad in (bits[:-1], bits+'1', ''):
        check(ref.decode(bad, 1) == ([], [], 0), "parse")
    for y in (F(-1), F(0), F(1, 2), F(1)):
        value = ref.evaluator(([(1, [0, 0])], [(1, [0, 1])], 0), 2, 9, 3, D)
        check(value([y]) == 3*y-3*y**3+y**5, "splice")
    for turn in (F(-13, 7), F(-1), F(0), F(999, 1000)):
        check(ref.rounding(2)[1](turn) == oracle_phase(turn), "negative/floor")
    for q in (2, 3, 5):
        def actual(m):
            if q != 5:
                return F(2, m*q**m)
            return (-1)**((m-1)//2)*(F(16, m*5**m) - F(4, m*239**m))
        delta = (-actual(3)-actual(5), actual(3), actual(5))
        check(sum(delta) == 0 and (delta[1] < 0) == (q == 5), "total/sign")
        print("Seed change", q, *delta)


def certify(name):
    labels = ref.prefix(name, 101)
    print(name, "through 25", *labels[:13])
    check(labels[13:] == [0]*38, "forced suffix")
    if name == 'Seed':
        check(labels[:13] == [0, 1, 2] + [0]*10, "Seed")
    partial = [sum(ref.weight(m) for m, label in zip(range(1, 102, 2), labels) if label == i)
               for i in range(3)]
    tail = F(1, 102*3**101)
    total = sum(partial)
    binary = sum(F(1, j*2**j) for j in range(1, 201))
    check(total < binary < binary + F(1, 201*2**200) < total+tail, "log(2)")
    for i, x in enumerate(partial):
        other = sum(F(2, m*3**m) for m in range(1, 102, 2) if labels[m//2] != i)
        check(x + other == total, "complement")
        for bits in (64, 128):
            lo = floor(x * 2**bits)
            check(lo == floor((x+tail)*2**bits), "dyadic boundary")
            print(i, bits, lo, format(lo, '0'+str(bits//4)+'x'))
        check(floor(x*10**38) == floor((x+tail)*10**38), "decimal boundary")
        print(i, f"{floor(x*10**38):038d}")
    print("total and complements OK")


if __name__ == '__main__':
    tree_check()
    continuation_checks()
    certify('Seed')
    certify('Early')
