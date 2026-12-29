"""Exact finite checks for the Phase 96 coupled records. No external inputs."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
import sys


def check(ok, message):
    if not ok:
        raise ValueError(message)


def reject(test, message):
    try:
        test()
    except ValueError as exc:
        check(str(exc) == message, "wrong failure")
        emit("rejected " + message)
        return
    raise ValueError("accepted " + message)


def emit(line):
    sys.stdout.buffer.write((line + "\n").encode("ascii"))


def digest(table):
    h = sha256()
    for key, mass in sorted(table.items()):
        h.update(f"{key} {mass}\n".encode("ascii"))
    return h.hexdigest()


MAIN = (3, 5)
TRIPLES = ((3, 5, 7), (3, 5, 15))
CASES = (MAIN, (3, -81), (3, 9), (-3, -5), (3, -3)) + TRIPLES


def origin(maps):
    return ((0, 1),) * len(maps)


def step(maps, state, driver, bit):
    b = bit ^ (state[driver - 1][0] & 1 if driver else 0)
    rows = [b]
    new = []
    for a, (c, m) in zip(maps, state, strict=True):
        e = (c + b) & 1
        x = a**e * (c + m*b) + e
        check(x % 2 == 0, "division")
        new.append((x // 2, m * a**e))
        rows.append(e)
    return tuple(new), tuple(rows)


def itinerary(a, x, n):
    word = 0
    for i in range(n):
        bit = x & 1
        word |= bit << i
        x = (a**bit * x + bit) // 2
    return word, x


def reverse(a, word, n):
    y = 0
    modulus = 1 << n
    for i in reversed(range(n)):
        bit = (word >> i) & 1
        y = (2*y - bit) * pow(a, -bit, modulus) % modulus
    return y


def residue(state):
    return tuple((c % 32, m % 32) for c, m in state)


def finite_tables(maps, n):
    # Compare the whole distribution at each time, including time n.
    tables = [Counter() for _ in range(len(maps) + 1)]
    for t in range(n + 1):
        for x in range(1 << t):
            rows, state = [x], []
            for a in maps:
                word, c = itinerary(a, x, t)
                check(reverse(a, word, t) == x, "inverse itinerary")
                rows.append(word)
                state.append((c, a**word.bit_count()))
            for driver, word in enumerate(rows):
                tables[driver][t, residue(state)] += 3**(t-word.bit_count()) * 4**(n-t)
    for driver, table in enumerate(tables):
        actual = Counter()
        for word in range(1 << n):
            mass = 3**(n-word.bit_count())
            state = origin(maps)
            for t in range(n + 1):
                actual[t, residue(state)] += mass
                if t < n:
                    state, rows = step(maps, state, driver, (word >> t) & 1)
                    check(rows[driver] == ((word >> t) & 1), "driver")
        check(actual == table, "finite residues")
        cut = Counter()
        end = Counter()
        for (t, state), mass in actual.items():
            (cut if t < n else end)[state] += mass
        check((cut.total(), end.total()) == (n * 4**n, 4**n), "cut mass")
        emit(f"residue {maps} D={driver} cut={len(cut)} end={len(end)} {digest(actual)}")
    return tables[0]


def cycle(a, r):
    q = 1 << r
    order, x = [], 1
    while True:
        order.append(x)
        x = x*a % q
        if x == 1:
            break
    h = ((a*a-1) & -(a*a-1)).bit_length() - 1
    if r >= h:
        check(len(order) == 1 << (r-h+1), "order formula")
    return order


def first_return(a, b, r):
    left, right = cycle(a, r), cycle(b, r)
    index = {x: i for i, x in enumerate(left)}
    best = min(len(left), len(right))
    for y, s in enumerate(right):
        if y and s in index:
            best = min(best, max(index[s], y))
    return best


def rank(vectors):
    basis = {}
    for x in vectors:
        while x:
            i = x.bit_length()
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return len(basis)


def pair_test(maps, r):
    left, right = (cycle(a, r) for a in maps)
    full = set(product(left, right))
    bigger = [cycle(a, r+1) for a in maps]
    fibers = {}
    for x, y in product(*bigger):
        base = (x % (1 << r), y % (1 << r))
        fibers.setdefault(base, []).append((x >> r) + 2*(y >> r))
    check(set(fibers) == full and all(len(v) == 4 and rank(v) == 2
                                      for v in fibers.values()), "pair rank")
    # An artificial common exponent has both correct marginals.
    diagonal = {(left[j % len(left)], right[j % len(right)])
                for j in range(max(len(left), len(right)))}
    check(len(diagonal)*min(len(left), len(right)) == len(full), "pair deficit")
    for j in range(2):
        check(len(set(Counter(x[j] for x in diagonal).values())) == 1, "pair marginal")
    emit(f"pair {maps} r={r} full={len(full)} common={len(diagonal)} "
         f"rank=2 deficit=0/{min(len(left), len(right)).bit_length()-1}")


def prediction_norms():
    for a, b in (MAIN, MAIN[::-1]):
        for t in range(5):
            n = t + 1
            q = 1 << n
            arguments = [(reverse(a, word, n), 3**(n-word.bit_count()))
                         for word in range(q)]
            values = [2*(itinerary(b, x, n)[0] >> t)-1 for x in range(q)]
            total = 0
            for slope in range(1, q, 2):
                for intercept in range(q):
                    score = sum(weight*values[(intercept+slope*x) % q]
                                for x, weight in arguments)
                    total += score*score
            norm = Fraction(total, q*(q//2)*(2*4**n)**2)
            check(norm == Fraction(5, 8)**t * Fraction(1, 16), "prediction norm")
        emit(f"relative prediction {a}->{b} t=0..{t} last={norm}")


def triple_kernel(orders, q):
    return {x for x in product(*(range(n) for n in orders))
            if (x[0] + x[1] - x[2]) % q == 0}


def certify_kernel(kernel, orders):
    q = min(orders)
    for j in range(3):
        counts = Counter(x[:j] + x[j+1:] for x in kernel)
        check(len(counts) == orders[j-1]*orders[j-2] and
              set(counts.values()) == {orders[j] // q}, "pair projections")
    check(all((x+y-z) % q == 0 for x, y, z in kernel), "mixed character")


def triple_test(maps, r):
    orders = tuple(len(cycle(a, r)) for a in maps)
    q = min(orders)
    full = set(product(*(range(n) for n in orders)))
    kernel = triple_kernel(orders, q)
    certify_kernel(kernel, orders)
    expected = 3*r - (7 if maps[-1] == 7 else 8)
    check(len(full) == 1 << expected and len(kernel)*q == len(full), "deficit")
    phases = Counter((x+y-z) % q for x, y, z in full)
    check(len(phases) == q and set(phases.values()) == {len(kernel)}, "full character")
    bigger = tuple(len(cycle(a, r+1)) for a in maps)
    check(bigger == tuple(2*n for n in orders), "doubling")
    lift_cycles = [cycle(a, r+1) for a in maps]
    for base in kernel:
        directions, allowed = [], []
        for mask in range(8):
            y = tuple(x + ((mask >> j) & 1)*orders[j] for j, x in enumerate(base))
            bits = sum(((lift_cycles[j][v] >> r) & 1) << j for j, v in enumerate(y))
            directions.append(bits)
            if (y[0]+y[1]-y[2]) % (2*q) == 0:
                allowed.append(bits)
        for lifts, dimension in ((directions, 3), (allowed, 2)):
            check(len(lifts) == 1 << dimension and
                  rank(x ^ lifts[0] for x in lifts) == dimension, "lift rank")
    emit(f"triple {maps} r={r} orders={orders} full={len(full)} kernel={len(kernel)} "
         f"ranks=3/2 deficit=0/{q.bit_length()-1}")
    return kernel, orders


def transport(maps):
    # Given each driver bit, include every possible slope lift mod 4.
    s = len(maps)
    count = 0
    for slopes in product((1, 3), repeat=s):
        for driver, bit in product(range(s+1), range(2)):
            images = set()
            for carries in product(range(4), repeat=s):
                state, rows = step(maps, tuple(zip(carries, slopes)), driver, bit)
                images.add((rows[:driver] + rows[driver+1:], tuple(c % 2 for c, m in state)))
                count += 1
            check(len(images) == 4**s, "Haar carry transport")
    for a in maps:
        for r in range(1, 9):
            group = cycle(a, r)
            for m in (1, -1, 11):
                coset = {m*x % (1 << r) for x in group}
                check(len(coset) == len(group) and
                      {a*y % (1 << r) for y in coset} == coset, "slope permutation")
    return count


def block_lifts():
    # Two active coordinates. Compare changed tails after rescaling counts.
    t, d = 4, 3
    length = t + d
    modulus = 1 << length
    count = 0
    unscaled_failure = False
    for pivot, i, word in product((3, -3), range(t), range(modulus)):
        n = t - i
        delta = (reverse(pivot, word ^ (1 << i), length) -
                 reverse(pivot, word, length)) % modulus
        eta = delta >> i
        check(delta % (1 << i) == 0 and eta & 1, "flip valuation")
        for a, kappa in ((5, 1), (15, 2)):
            low = kappa * 7 % (1 << n)
            original = (word * 11 + 9) % modulus
            prefix = original % (1 << t)
            a0 = a**prefix.bit_count()
            argument = reverse(a, original, length)
            for lift in range(1 << d):
                changed = itinerary(a, argument + (low + (lift << n))*delta, length)[0]
                head = changed % (1 << t)
                raw = reverse(a, changed >> t, d)
                value = raw*a0*pow(a, -head.bit_count(), 1 << d) % (1 << d)
                if lift == 0:
                    fixed, intercept, before = head, value, raw
                check(head == fixed and
                      (value-intercept-a0*eta*lift) % (1 << d) == 0, "lift translation")
                if (raw-before-a0*eta*lift) % (1 << d):
                    unscaled_failure = True
                count += 1
    check(unscaled_failure, "missing rescaling control")
    return count


def escape():
    states = list(product(range(8), range(1, 8, 2)))
    histogram = Counter()
    for start in product(states, repeat=2):
        jumps = []
        for x in range(8):
            state, z = start, 0
            for i in range(3):
                state, (_, e, f) = step(MAIN, state, 0, (x >> i) & 1)
                z += e-f
            jumps.append(z)
        check(min(jumps) < 0 < max(jumps) and sum(jumps) == 0, "escape")
        histogram[sum(z != 0 for z in jumps)] += 1
    emit(f"escape states={histogram.total()} nonzero jumps={sorted(histogram.items())}")


def feedback(n):
    # All masses in units of 4^(-n). Track the actual carries and integer level.
    visits, moving, upward, downward, endpoint = (Counter() for _ in range(5))
    levels = Counter()
    cycles = [cycle(a, 7) for a in MAIN]
    stack = [(0, origin(MAIN), 0, 1)]
    while stack:
        t, state, z, mass = stack.pop()
        (c, a), (h, b) = state
        x, y = cycles[0].index(a % 128), cycles[1].index(b % 128)
        check((x-y-z) % 32 == 0, "counter residue")
        levels[t, z] += mass * 4**(n-t)
        if t == n:
            endpoint[z] += mass
            continue
        disagree = (c ^ h) & 1
        visits[t, z] += mass * 4**(n-t)
        if disagree:
            moving[t, z] += mass * 4**(n-t)
        weights = []
        for digit in (0, 1):
            new, (_, e, f) = step(MAIN, state, 0, digit)
            jump = e - f
            weight = 2 if not z*jump else (3 if z*jump < 0 else 1)
            weights.append(weight)
            total = mass * weight * 4**(n-t-1)
            if jump == 1:
                upward[z] += total
            if jump == -1:
                downward[z-1] += total
            stack.append((t+1, new, z+jump, mass*weight))
        check(sum(weights) == 4 and min(weights) >= 1, "past bound")
    check(endpoint.total() == 4**n and visits.total() == n*4**n, "feedback totals")
    for z in range(-n, n+1):
        signed = sum(w for level, w in endpoint.items() if level > z) - (z < 0)*4**n
        check(upward[z]-downward[z] == signed, "edge balance")
        mass = sum(moving[t, z] for t in range(n))
        check(upward[z]*4 == (2 if not z else (1 if z > 0 else 3))*mass,
              "feedback probabilities")
        for t in range(n-2):
            check(visits[t, z] <= 64*sum(moving[t+i, z] for i in range(3)), "charge")
    # Normalized stationary masses at disagreement times only.
    rho = [Fraction(1, 3)] + [Fraction(2, 3**(j+1)) for j in range(1, n+1)]
    check(rho[0] + 2*sum(rho[1:]) + rho[-1] == 1, "geometric tail")
    for i in range(n):
        check((2 if not i else 1)*rho[i] == 3*rho[i+1], "stationary flux")
    emit(f"feedback n={n} mass={endpoint.total()} levels={len(endpoint)} "
         f"disagreement={Fraction(moving.total(), visits.total())} {digest(levels)}")
    return upward[0], downward[0], sum(w for z, w in endpoint.items() if z > 0)


def controls():
    states = ((0, 1), (1, 1))
    for digit in (0, 0, 1):
        states, _ = step((3, 3), states, 0, digit)
    check(states == ((2, 3),)*2, "coalescence")
    check(11 in cycle(3, 8) and 255 not in cycle(3, 8), "normalized cosets")
    for x in range(256):
        for a in (3, -3):
            w = itinerary(a, x, 8)[0]
            y, other = 3*x, 0
            for t in range(8):
                e = y & 1
                other |= e << t
                y = (a**e*y+3*e) // 2
            check(w == other, "scaled rows")
    for n in range(3, 17):
        power = itinerary(3, 1, n)[0].bit_count()
        chance = Fraction(1, 1+3**power)
        check(power == (n+1)//2 and chance < Fraction(1, 4), "inverse floor")
    emit(f"inverse floor n={n} chance={chance} scaled rows=512 coalescence=001")


def main():
    for maps in CASES:
        emit(f"transport {maps} transitions={transport(maps)}")
        table = finite_tables(maps, 9)
        if len(maps) == 2:
            pair_test(maps, 7)
            returns = [first_return(*maps, r) for r in range(3, 17)]
            if maps == (3, -81):
                check(returns[-1] == 8 and 3**8 == (-81)**2, "shared powers")
            if maps in ((3, 9), (3, -3)):
                check(max(returns) == 2, "small returns")
            emit(f"returns {maps} r=3..16 {returns}")
    for maps in TRIPLES:
        for r in range(5, 8):
            kernel, orders = triple_test(maps, r)
    emit(f"rescaled translations={block_lifts()}")
    prediction_norms()
    escape()
    up, down, excess = feedback(12)
    controls()
    corrupted = table.copy()
    corrupted[next(iter(table))] += 1
    reject(lambda: check(corrupted == table, "finite residues"), "finite residues")
    reject(lambda: certify_kernel(kernel - {(0, 0, 0)}, orders), "pair projections")
    shifted = {((x+1) % orders[0], y, z) for x, y, z in kernel}
    reject(lambda: certify_kernel(shifted, orders), "mixed character")
    reject(lambda: check(up+1-down == excess, "edge balance"), "edge balance")
    reject(lambda: check(first_return(3, -81, 16) > 8, "long return"), "long return")
    reject(lambda: check(itinerary(3, 0, 1)[1] % 32 ==
                         itinerary(3, 32, 1)[1] % 32, "closed carry"), "closed carry")
    emit("OK")


if __name__ == "__main__":
    main()
