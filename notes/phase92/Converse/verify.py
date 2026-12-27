"""Finite controls for the prefix converse. Run with -I -B, optionally -O."""

from fractions import Fraction
from itertools import product
import sys


def check(test, label):
    if not test:
        raise ArithmeticError(label)


def weight(g):
    return Fraction(1, 1 << g)


def partitions(k, b, d):
    """Each slot is absent (-1) or owned by exactly one source child."""
    children = 1 << b
    width = 1 << (b + d)
    ceiling = k << d
    valid = strict = equal = 0
    for owners in product(range(-1, children), repeat=k * width):
        counts = [owners.count(i) for i in range(children)]
        smallest = min(counts)
        if not smallest:
            continue
        valid += 1
        missing = owners.count(-1)
        check(sum(counts) + missing == k * width, "disjoint total")
        check(smallest <= ceiling, "weak selection")
        if missing:
            strict += 1
            check(smallest + 1 <= ceiling, "single hole")
        if smallest >= ceiling:
            equal += 1
            check(not missing and max(counts) == ceiling, "complete coverage")
    check(0 < strict < valid and equal > 0, "vacuous enumeration")
    print(f"k={k} b={b} d={d} nonempty={valid} hole={strict} equal={equal}")


def budget():
    # Maximal allowed child sizes, including a skip and a large jump.
    g = [0, 2, 5, 5, 5, 12, 12]
    k = 1
    paid = Fraction()
    for j, (a, z) in enumerate(zip(g, g[1:])):
        charge = int(a <= 1 << j)
        k = (k << (z - a)) - charge
        paid += charge * weight(z)
        check(k > 0 and k * weight(z) + paid == 1, "destination discount")
        if not charge:
            check(weight(z) <= weight(1 << j), "discarded destination")
    print(f"budget paid={paid} remaining={k * weight(g[-1])}")
    # Two children, eight suffixes, one absent. The old weight overcharges.
    counts = (3, 4)
    check(sum(counts) == 8 - 1, "jump capacity")
    drop = 1 - min(counts) * weight(2)
    check(drop == weight(2) < weight(0), "wrong endpoint accepted")
    # Decreasing overhead 1 -> 0, b=3. Three old words have four
    # extensions each. Omit one per word and use eight remaining slots.
    slots = [(i, t) for i in range(3) for t in range(1, 4)][:8]
    check(len(set(slots)) == 8, "disjoint decrease")
    check(1 > 3 * weight(1) - weight(0), "unjustified whole unit")
    print(f"jump drop={drop} rejected=1 decreasing drop=1/2 rejected=1")


def grids():
    for s in range(1, 5):
        depth = s + (1 << s)
        start = 1 << (depth - s)
        total = Fraction()
        last = weight(s)
        for i in range(start - 1, start // 2 - 1, -1):
            zeros = (i & -i).bit_length() - 1
            k, h = i >> zeros, depth - zeros
            q = k * weight(h)
            check(last - q == weight(depth), "uneven grid")
            check(q <= last * (1 - weight(depth)), "allocation failed")
            if k != 1:
                total += weight(h)
            last = q
        check(last == weight(s + 1), "no synchronization")
        check(total == Fraction((1 << s) - 1, 1 << (s + 2)), "grid mass")
        print(f"grid s={s} transitions={start // 2} interior mass={total}")


def paths():
    # A discontinuous tag for eventual zero. Each length-n prefix admits
    # both continuations, so every length-(n+1) word occurs, but the
    # infinite pair (tag=0, tail=all zero) is absent.
    def encode(u, n, tail):
        return ((1 - tail) << n) | u, tail

    for n in range(1, 10):
        realized = set()
        infinite = set()
        for u in range(1 << n):
            for constant_tail in (0, 1):
                y, tail = encode(u, n, constant_tail)
                check(y % (1 << n) == u, "tag decoder")
                realized.add(y)
                infinite.add((y, tail))
        check(len(realized) == 1 << (n + 1) and 0 in realized, "density")
        check((0, 0) not in infinite and (0, 1) in infinite, "excluded limit")
    # First mismatch locations use zero-based indexing.
    delayed = {4**i for i in range(1, 6)}
    worst = -1
    peaks = []
    for i in range(1 + 2 * max(delayed)):
        worst = max(worst, 2 * i if i in delayed else i)
        if i in delayed:
            peaks.append(worst - i)
        if i in {2 * j for j in delayed}:
            check(worst == i, "missed delay reset")
    check(peaks == sorted(delayed), "delay peaks")
    print(f"dense tag depths=1..9 excluded=0^infinity peaks={peaks} resets=5")


def main():
    sys.stdout.reconfigure(newline="\n")
    for case in [(1, 2, 1), (2, 1, 0), (2, 2, 0), (1, 1, 2)]:
        partitions(*case)
    budget()
    grids()
    paths()


if __name__ == "__main__":
    main()
