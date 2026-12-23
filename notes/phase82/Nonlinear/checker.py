"""Finite certificate for Phase 82 B. All phase arguments are in turns."""
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def weight(m):
    return Q(2, m * 3**m)


def shell_labels(widths):
    labels = {1: 0}
    for r, width in enumerate(widths, 1):
        N = 3**r
        for k in range(N):
            labels[N + 2*k] = k % width  # identity permutations and remainder
    return labels


def controls(labels, width, N, low, high):
    check(labels[1] == 0 and weight(1) == Q(2, 3), "deterministic first slot")
    check([labels[m] for m in (3, 5, 7)] == [0, 1, 2], "oversized first shell")
    check([labels[m] for m in (75, 77, 79)] == [0, 1, 2], "remainder")
    check(max(labels[m] for m in labels if m < 3*N) == width-1, "active labels")
    change = min(m for m in labels if labels[m] == width)
    check(change == 89 and change > high, "birth outside restriction")
    # Two patterns agreeing below width. Test every cutoff through the first change.
    left = right = Q(0)
    for m in range(1, change+1, 2):
        left += weight(m) * (labels[m] == 0)
        right += weight(m) * (labels[m] in (0, width))
        check(right-left == (weight(change) if m == change else 0), "outside label")
    check(low == 30 and high == 66, "cuts")
    check([m for m in range(low+1, N+2*width, 2) if labels[m] == 2] == [31],
          "known straddling increment")
    check(law([weight(1)]) == {Q(2, 3): 1}, "deterministic law")
    # A deterministic slot has modulus one even if the population mean is zero.
    signs = [1, 1, 1, -1, -1, -1]
    check(sum(signs) == 0 and abs(signs[0]) == 1 and sum(signs[:3])**2 > 9*Q(1, 2),
          "worst leftover subset cannot replace averaging")
    print("slots 1, 3..7, 75..79 and first inactive label at 89 OK")

    # Bracket ln 2 by its odd series and an all-integer geometric tail.
    ell = sum(weight(m) for m in range(1, high+1, 2))
    upper = ell + Q(1, (high+1)*3**high)
    check(Q(69, 100) < ell < upper < Q(7, 10), "log bracket")
    totals = [sum(weight(m) for m in range(1, high+1, 2) if labels[m] == i)
              for i in range(width)]
    for bits in product((0, 1), repeat=width):
        z = sum(a*c for a, c in zip(totals, bits))
        other = sum(a*(1-c) for a, c in zip(totals, bits))
        check(z + other == ell and z*other == z*(ell-z), "complement")
        tail = upper-ell
        check(upper < 2*z if bits[0] else ell > 2*(z+tail), "true slope sign")
        check((2*z == 0) == (not any(bits)), "vanishing square slope")
        for t in (ell, upper):
            # On (z,t-z) the sum is constant and its tangent derivative is zero.
            check(z + (t-z) == t != z + (t-z+1), "affine constant")
            repeated = sum(weight(m) for m in range(1, high+1, 2) if bits[labels[m]])
            check(z-repeated == 0 and (z+1)-repeated != 0, "repeat")
            for R in (Q(0), t/2, z, t):
                D = Q(-1, 17)
                check((z+D)**2 - z**2 - 2*R*D == 2*(z-R)*D + D**2, "square")
                f = lambda x: x*(t-x)
                check(f(z+D)-f(z)-(t-2*R)*D == -2*(z-R)*D-D**2, "complement sign")
                check((t-2*R == 0) == (R == t/2), "critical")
                E = Q(1, 19)
                check((z+D)*(other+E)-z*other-R*E-(t-R)*D ==
                      (z-R)*E+(other-t+R)*D+D*E, "product")
    print("16 unions, affine and repeated coordinates, signed and zero slopes OK")


def law(turns):
    """Formal average, with no identification except equal turns modulo one."""
    counts = Counter(x % 1 for x in turns)
    return {x: Q(c, counts.total()) for x, c in counts.items()}


def power(turns):
    return law(x-y for x in turns for y in turns)


def mix(laws):
    result = defaultdict(Q)
    for measure, probability in laws:
        for x, mass in measure.items():
            result[x] += probability*mass
    return dict(result)


def atan_bounds(k):
    partial = sum(Q((-1)**j, (2*j+1)*k**(2*j+1)) for j in range(16))
    return partial, partial + Q(1, 33*k**33)


# Machin's identity and the alternating-series bound.
p, q = atan_bounds(5)
a, c = atan_bounds(239)
PI_LO, PI_HI = 16*p-4*c, 16*q-4*a


def cosine(turn):
    # Reduce by symmetry, round the radian argument down, use |cos'| <= 1.
    y = 2*min(turn, 1-turn)
    x = Q((y*PI_LO*10**16)//1, 10**16)
    radius = y*PI_HI-x + x**32/factorial(32)
    center = sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(16))
    return center-radius, center+radius


def bounds(measure):
    lo = hi = Q(0)
    for turn, mass in measure.items():
        l, u = cosine(turn)
        lo += mass*l
        hi += mass*u
    check(0 <= lo <= hi <= 1 and hi-lo < Q(1, 10**12), "cosine enclosure")
    return lo, hi


def display(interval):
    lo, hi = interval
    return f"[{lo*10**9//1},{-((-hi*10**9)//1)}]"


def sampling(data, slots, factor):
    columns = list(map(tuple, data["columns"]))
    slope = list(map(Q, data["slope"]))
    projected = [sum(x*y for x, y in zip(col, slope)) for col in columns]
    w = len(columns)
    mode, f = Counter(columns).most_common(1)[0]
    baseline = projected[columns.index(mode)]
    u, v = data["pair"]
    eta = 2*abs(projected[u]-projected[v])
    star = max((u, v), key=lambda i: abs(projected[i]-baseline))
    gap = projected[star]-baseline
    check(abs(gap) >= eta/4 > 0 and f*3**2 >= w and gap.denominator > 1, "projection")
    group = {i for i, col in enumerate(columns) if col == mode} | {star}
    s = len(group)
    phases = {j: factor*weight(j) for j in slots}
    fibres = defaultdict(list)
    for perm in permutations(slots):
        exposed = tuple((i, j) for i, j in enumerate(perm) if i not in group)
        fibres[exposed].append(sum(projected[i]*phases[j] for i, j in enumerate(perm)))
    moments = []
    full = []
    subsets = Counter()
    for exposed, turns in fibres.items():
        unused = frozenset(slots) - {j for i, j in exposed}
        subsets[unused] += 1
        offset = sum(projected[i]*phases[j] for i, j in exposed)
        offset += baseline*sum(phases[j] for j in unused)
        check(len(turns) == factorial(s), "fibre count")
        check(law(turns) == law(offset+gap*phases[j] for j in unused), "conditional mean")
        moments.append((power(turns), Q(len(turns), factorial(w))))
        full.extend(turns)
    check(set(subsets.values()) == {factorial(w-s)}, "uniform subsets")
    mu2 = power([gap*phases[j] for j in slots])
    ratio = Q(w-s, s*(w-1))
    expected = mix([(mu2, 1-ratio), ({0: 1}, ratio)])
    check(mix(moments) == expected, "conditional second moment")
    lhs, rhs = bounds(power(full)), bounds(expected)
    check(lhs[1] < rhs[0], "averaged modulus squared")
    print(f"24 permutations, {len(fibres)} fibres, |mean|^2 {display(lhs)} < E|conditional|^2 {display(rhs)}")


def square(data, labels, slots, N, low, high, factor):
    selected = data["square_label"]
    partial = lambda t: sum(weight(m) for m in range(1, t+1, 2) if labels[m] == selected)
    R, L = partial(N-1), partial(low)
    check(R > 0 and L > R, "intercept differs")
    turns, linear, errors = [], [], []
    for perm in permutations(slots):
        for i, j in enumerate(perm):
            labels[j] = i
        X = partial(high)
        D = X-L
        check(D == weight(perm[selected]) + sum(
            weight(m) for m in range(low+1, high+1, 2)
            if m not in slots and labels[m] == selected), "other blocks")
        error = X**2 - L**2 - 2*R*D
        check(error == 2*(L-R)*D + D**2 and
              abs(factor*error) <= 6*abs(factor*D)*Q(1, 3**N), "scaled error")
        turns.append(factor*X**2)
        linear.append(factor*(L**2 + 2*R*D))
        errors.append(abs(factor*error))
    check(abs(factor*(L**2-R**2)) > 1, "lost intercept")
    check((factor*(L**2-R**2)) % 1 != 0, "lost phase")
    check(power(linear) == power([2*factor*R*weight(m) for m in slots]), "square block")
    actual, frozen = bounds(power(turns)), bounds(power(linear))
    check(max(actual[1], frozen[1])-min(actual[0], frozen[0]) <
          4*PI_HI*max(errors), "square means")
    print(f"square |mean|^2 {display(actual)}, frozen {display(frozen)}")


def main():
    data = json.loads(Path(__file__).with_name("inputs.json").read_text(encoding="utf8"))
    labels = shell_labels(data["widths"])
    n, K, r = data["n"], data["K"], 3
    N, width = 3**r, K//3
    B = 2*((n-r)//2)
    low, high = B-2*K, B+K
    slots = tuple(range(35, 43, 2))
    check(width == len(slots) == len(data["columns"]) == data["widths"][r-1]
          and N <= low < slots[0] < slots[-1] < B < high < 75
          and (slots[0]-N) % (2*width) == 0, "fresh block")
    controls(labels, width, N, low, high)
    print("outward intervals in units of 10^-9")
    for h in data["frequencies"]:
        print(f"h={h}")
        sampling(data, slots, h*3**n)
        square(data, labels.copy(), slots, N, low, high, h*3**n)
    print("PASS (finite instances only)")


if __name__ == "__main__":
    main()
