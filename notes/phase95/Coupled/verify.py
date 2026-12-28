"""Exact finite checks for Phase 95 F1. No files or network needed."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import product
import sys


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def reject(test, reason):
    try:
        test()
    except ValueError as error:
        check(str(error) == reason, "wrong rejection")
        return
    raise ValueError("accepted " + reason)


def emit(line):
    sys.stdout.buffer.write((line + "\n").encode("ascii"))


ORIGIN = (0, 1, 0, 1)
HORIZON = 16
SCALE = 1 << 60
UNITS = 10**9


def step(state, driver, letter):
    c, m, h, k = state
    b = letter ^ ((0, c, h)[driver] & 1)
    e, f = (c ^ b) & 1, (h ^ b) & 1
    x, y = 3**e * (c + m*b) + e, 5**f * (h + k*b) + f
    check((x | y) & 1 == 0, "division")
    return (x // 2, m * 3**e, y // 2, k * 5**f), (b, e, f)


def run(state, driver, word, n):
    b = e = f = 0
    for j in range(n):
        state, (u, v, w) = step(state, driver, word >> j & 1)
        b += u << j
        e += v << j
        f += w << j
    return state, (b, e, f)


def itinerary(a, x, n):
    w = 0
    for j in range(n):
        bit = x & 1
        w += bit << j
        x = (a**bit * x + bit) // 2
    return w, x


def inverse(a, word, n):
    mod = 1 << n
    inv = pow(a, -1, mod)
    x = 0
    for j in reversed(range(n)):
        bit = word >> j & 1
        x = (2*x - bit) * inv**bit % mod
    return x


def relative(t, r, e, mod):
    f = (e ^ t) & 1
    s = r * 5**f * pow(3**e, -1, 2*mod) % (2*mod)
    u = 5**f * t + f - s*e
    check(u % 2 == 0, "relative division")
    return u // 2 % mod, s % mod, f


def controls():
    drift = []
    for x in range(4):
        _, (_, e, f) = run(ORIGIN, 0, x, 2)
        drift.append(e.bit_count() - f.bit_count())
    check(drift == [0, -1, 0, 1], "digit drift")
    total = 0
    for state in product(range(8), range(1, 8, 2), range(8), range(1, 8, 2)):
        c, m, h, k = state
        jumps = []
        for x in range(8):
            e, _ = itinerary(3, c + m*x, 3)
            f, _ = itinerary(5, h + k*x, 3)
            out, rows = run(state, 0, x, 3)
            check(rows == (x, e, f), "direct itinerary")
            for driver in (1, 2):
                check(run(state, driver, rows[driver], 3) == (out, rows), "bijection")
            jumps.append(e.bit_count() - f.bit_count())
            r = k * pow(m, -1, 8) % 8
            t = (h - r*c) % 8
            for j in range(3):
                t, r, bit = relative(t, r, e >> j & 1, 4 >> j)
                check(bit == f >> j & 1, "relative itinerary")
        check(sum(jumps) == 0 and min(jumps) < 0 < max(jumps), "fair escape")
        total += 1
    check(total == 1024, "state count")
    emit("mod8 states=1024 all directions escape=yes B drift(2)=-1/8")

    # Push the parity law to digit prefixes, then sum off the last
    # digit repeatedly. At every stage test both past-conditioned bits.
    weights = [3**(16-itinerary(3, x, 16)[0].bit_count()) for x in range(1 << 16)]
    for n in reversed(range(1, 17)):
        ones = itinerary(3, 1, n)[0].bit_count()
        check(ones == (n+1)//2, "orbit of one")
        post = Q(weights[1], weights[0] + weights[1])
        check(post == Q(1, 1 + 3**ones), "two-sided posterior")
        if n >= 3:
            reject(lambda: check(post >= Q(1, 4), "two-sided"), "two-sided")
        half = 1 << (n-1)
        pairs = list(zip(weights[:half], weights[half:]))
        check(all(max(a, b) == 3*min(a, b) for a, b in pairs), "past floor")
        weights = [a+b for a, b in pairs]
    check(weights == [4**16], "prefix mass")
    for r in range(1, 11):
        mod = 1 << r
        a = step(ORIGIN, 1, 0)[0][2]
        b = step((0, 1, mod, 1), 1, 0)[0][2]
        reject(lambda: check(a % mod == b % mod, "lost bit"), "lost bit")
        check((b-a) % mod == mod//2, "lift separation")
    emit("rejected: two-sided floor N=3..16 (N=16 posterior=1/6562), lost bit r=1..10")


def flips():
    count = 0
    for t in range(1, 6):
        size = 1 << (t+1)
        q = [inverse(3, w, t+1) for w in range(size)]
        y = [inverse(5, w, t+1) for w in range(size)]
        out = [itinerary(5, x, t+1)[0] for x in range(size)]
        for i in range(t):
            lift = 1 << (t-i)
            for e, f, r in product(range(size), range(size//2), range(1, lift, 2)):
                diff = q[e ^ (1 << i)] - q[e]
                base = out[(y[f] + r*diff) % size]
                check(diff % (2 << i) == 1 << i, "flip valuation")
                for k, bit in product(range(2), repeat=2):
                    new = out[(y[f + (bit << t)] + (r + k*lift)*diff) % size]
                    check(new == base ^ ((k ^ bit) << t), "flip toggle")
                    count += 1
    emit(f"moving flip t=1..5 cases={count}")


def correction():
    prev = {}
    for t in range(6):
        size = 1 << (t+1)
        # Numerator of 4^(t+1) g_t after averaging the final letter.
        words = [(inverse(3, w, t+1), 3**(t-w.bit_count())) for w in range(1 << t)]
        sign = [2*(itinerary(5, x, t+1)[0] >> t)-1 for x in range(size)]
        values = {}
        for u, r in product(range(size), range(1, size, 2)):
            num = sum(weight * sign[(u + r*x) % size] for x, weight in words)
            if t:
                nxt = [relative(u, r, bit, size//2)[:2] for bit in range(2)]
                check(num == 3*prev[nxt[0]] + prev[nxt[1]], "carry recursion")
            values[u, r] = num
        norm = Q(sum(x*x for x in values.values()), len(values)*16**(t+1))
        check(norm == Q(5, 8)**t * Q(1, 16), "carry norm")
        prev = values
        emit(f"relative t={t} squared_norm={norm}")


def powers(a, mod):
    cycle = [1]
    while (x := cycle[-1]*a % mod) != 1:
        check(len(cycle) < mod, "order")
        cycle.append(x)
    return cycle


def stationary(r):
    # The fixed-letter transport factors into a mod-4 carry table
    # and one permutation of the slope pair per parity pair.
    mod = 1 << r
    left, right = powers(3, mod), powers(5, mod)
    atoms = len(left)*len(right)
    check(atoms == (1 if r == 1 else 2 if r == 2 else 1 << (2*r-4)), "orders")
    for e, f in product(range(2), repeat=2):
        image = {(m * 3**e % mod, k * 5**f % mod) for m in left for k in right}
        check(len(image) == atoms and image == set(product(left, right)), "slope permutation")
    for m, k, driver, letter in product((1, 3), (1, 3), range(3), range(2)):
        table = Counter()
        for c, h in product(range(4), repeat=2):
            state, rows = step((c, m, h, k), driver, letter)
            a, b = [x for j, x in enumerate(rows) if j != driver]
            table[a, b, state[0] % 2, state[2] % 2] += 1
        check(table == Counter(product(range(2), repeat=4)), "carry transport")
    # Exhaust all nonnegative pairs through the first possible return.
    bound = min(len(left), len(right))
    length = min(max(x, y) for x, y in product(range(bound+1), repeat=2)
                 if (x or y) and left[x % len(left)] == right[y % len(right)])
    return atoms, length


def ln_scaled(x, y):
    # 1 <= x/y <= 2. Outward integer rounding of the atanh series.
    check(y <= x <= 2*y, "log range")
    a, b = x-y, x+y
    u, v = 2*SCALE*a, b
    total = 0
    for k in range(24):
        total += u // ((2*k+1)*v)
        u *= a*a
        v *= b*b
    check(9*u < 8*49*v, "log tail")
    return total, total+25


LN2_LOW, LN2_HIGH = ln_scaled(2, 1)


@lru_cache(None)
def log_bounds(x):
    shift = x.bit_length()-1
    y = 1 << shift
    if x == y:
        return shift*SCALE, shift*SCALE
    lo, hi = ln_scaled(x, y)
    return shift*SCALE + lo*SCALE//LN2_HIGH, shift*SCALE - (-hi*SCALE//LN2_LOW)


def entropy(weights, total):
    check(sum(weights) == total and min(weights) > 0, "probability mass")
    lo, hi = log_bounds(total)
    lower = lo*total
    upper = hi*total
    for w in weights:
        a, b = log_bounds(w)
        lower -= w*b
        upper -= w*a
    den = total*SCALE
    a, b = lower*UNITS//den, -(-upper*UNITS//den)
    check(0 <= a <= b <= a+2, "entropy width")
    return a, b


def finite():
    n = HORIZON
    # Score every digit prefix by its actual driver prefix. A cut at j
    # has 4^(n-j) units of remaining quarter-biased word mass.
    laws = ("fair", "B", "E", "F")
    tables = {(law, at): Counter() for law in laws for at in ("cut", "end")}
    for j in range(n+1):
        at = "end" if j == n else "cut"
        for x in range(1 << j):
            e, c = itinerary(3, x, j)
            f, h = itinerary(5, x, j)
            a, b = e.bit_count(), f.bit_count()
            key = (a, b)
            tables["fair", at][key] += 1 << (n-j)
            for name, weight in zip(laws[1:], (x.bit_count(), a, b)):
                tables[name, at][key] += 3**(j-weight)*4**(n-j)
            if j == n:
                check(inverse(3, e, n) == inverse(5, f, n) == x, "prefix inversion")
                check(run(ORIGIN, 1, e, n) == ((c, 3**a, h, 5**b), (x, e, f)), "endpoint")
    # Independent traversal in the sampled direction for all biased laws.
    for driver, name in enumerate(laws[1:]):
        cut, end = Counter(), Counter()
        todo = [(ORIGIN, 0, 0, 0, 1)]
        while todo:
            state, j, a, b, mass = todo.pop()
            if j == n:
                end[a, b] += mass
                continue
            cut[a, b] += mass*4**(n-j)
            for bit in range(2):
                nxt, (_, e, f) = step(state, driver, bit)
                todo.append((nxt, j+1, a+e, b+f, mass*(3-2*bit)))
        check(cut == tables[name, "cut"] and end == tables[name, "end"], "driver law")
    return tables


def main():
    check(sys.argv[1:] in ([], ["--tables"]), "arguments")
    dump = len(sys.argv) == 2
    controls()
    flips()
    correction()
    tables = finite()
    emit(f"origin N={HORIZON} slope residues; entropy bounds in 1/{UNITS} bits")
    emit("r law cut_or_end support denominator lower upper")
    for r in range(1, 11):
        atoms, length = stationary(r)
        bounds = entropy([1]*atoms, atoms)
        check(bounds == ((atoms.bit_length()-1)*UNITS,)*2, "uniform entropy")
        emit(f"r={r} L={length} stationary_atoms={atoms} H={atoms.bit_length()-1}")
        mod = 1 << r
        digest = sha256()
        for (law, at), source in tables.items():
            hist = Counter()
            for (a, b), w in source.items():
                hist[pow(3, a, mod), pow(5, b, mod)] += w
            total = (2 if law == "fair" else 4)**HORIZON
            if at == "cut":
                total *= HORIZON
            lo, hi = entropy(hist.values(), total)
            check(hi <= bounds[1]+1, "entropy cap")
            emit(f"{r} {law} {at} {len(hist)} {total} {lo} {hi}")
            for (x, y), w in sorted(hist.items()):
                row = f"mass {r} {law} {at} {x} {y} {w} {total}"
                digest.update((row+"\n").encode("ascii"))
                if dump:
                    emit(row)
        emit(f"r={r} mass_sha256={digest.hexdigest()}")


if __name__ == "__main__":
    main()
