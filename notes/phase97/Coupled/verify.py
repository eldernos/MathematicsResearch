"""Finite checks for coupled inverse records. Only exact integer arithmetic."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from math import prod
import sys


def require(ok, label):
    if not ok:
        raise ValueError(label)


def reject(test, label):
    try:
        test()
    except ValueError as exc:
        require(str(exc) == label, "wrong rejection")
        emit("rejected " + label)
        return
    raise ValueError("accepted " + label)


def emit(line):
    sys.stdout.buffer.write((line + "\n").encode("ascii"))


def words(n):
    return product((0, 1), repeat=n)


def undo(w, a, modulus):
    y = 0
    for e in reversed(w):
        y = ((y << 1) - e) * pow(a, -e, modulus) % modulus
    return y


def advance(a, c, m, b):
    e = (c & 1) ^ b
    return e, ((a**e) * (c + m*b) + e) >> 1, m * a**e


def relative(a, d, t, r, e, modulus):
    f = e ^ (t & 1)
    r = d**f * r * pow(a, -e, modulus) % modulus
    numerator = (d**f * t + f - r*e) % modulus
    require(numerator & 1 == 0, "odd carry numerator")
    return f, numerator >> 1, r % (modulus >> 1)


def check_path(w, t0, keep):
    a, d = 9, 3
    c, m, h, s = 0, 1, t0, 1
    t, r = t0, 1
    modulus = 1 << (len(w) + keep)
    out, digits = [], 0
    for i, e in enumerate(w):
        b = e ^ (c & 1)
        digits += b << i
        letter, c, m = advance(a, c, m, b)
        f, h, s = advance(d, h, s, b)
        predicted, t, r = relative(a, d, t, r, e, modulus)
        modulus >>= 1
        require((letter, predicted) == (e, f), "inverse letter")
        require((r*m - s) % modulus == 0, "slope lift")
        require((h - r*c) % modulus == t, "carry lift")
        out.append(f)
    low = 1 << len(w)
    require(undo(w, a, low) == digits, "digit inverse")
    require(undo(out, d, low) == (digits + t0) % low, "partner inverse")
    require(r == pow(3, sum(out) - 2*sum(w), modulus), "resonant exponent")
    return tuple(out), t, r


def resonance():
    n, keep = 8, 6
    hist = Counter()
    trace = sha256()
    returns = [0] * n
    for w in words(n):
        seen = set()
        weight = 3**(n - sum(w))
        for t0 in range(1 << n):
            out, t, r = check_path(w, t0, keep)
            seen.add(out)
            trace.update(bytes((*w, t0, *out, t, r)))
            z = 0
            for i, (e, f) in enumerate(zip(w, out)):
                z += f - 2*e
                if z == 0:
                    returns[i] += weight
            hist[z] += weight
        require(len(seen) == 1 << n, "carry permutation")
    model = Counter({0: 1})
    for i in range(n):
        nxt = Counter()
        for z, mass in model.items():
            for jump, count in ((1, 3), (0, 3), (-1, 1), (-2, 1)):
                nxt[z + jump] += mass*count
        model = nxt
        require(returns[i] == model[0] * 8**(n-i-1), "return mass")
    require(hist == model and sum(hist.values()) == 8**n, "weighted paths")
    require(sum(z*m for z, m in hist.items()) == 0, "zero drift")
    emit(f"9 -> 3 n={n} paths={1 << (2*n)} mass={8**n} Z=0 prefix masses={returns}")
    emit("inverse trace sha256 " + trace.hexdigest())
    # Equal low residues, unequal retained bits after an all-zero word.
    low, high = (check_path((0,)*n, t, keep)[1] for t in (0, 1 << (n+keep-1)))
    require((low, high) == (0, 1 << (keep-1)), "precision witness")
    reject(lambda: require(high == low, "discarded carry bit"), "discarded carry bit")
    reject(lambda: require(sum(z*z*m for z, m in hist.items()) == 0, "frozen exponent"),
           "frozen exponent")


def escape(a, d):
    least = 8
    for t in range(8):
        for r in range(1, 8, 2):
            gaps = []
            for w in words(3):
                h, s, gap = t, r, 0
                for i, e in enumerate(w):
                    f, h, s = relative(a, d, h, s, e, 8 >> i)
                    gap += f - e
                gaps.append(gap)
            require(min(gaps) < 0 < max(gaps), "escape signs")
            least = min(least, sum(g != 0 for g in gaps))
    require(least == 2, "escape multiplicity")
    emit(f"{a} -> {d} mod8 starts=32 min unequal counts={least} of 8")


def delayed():
    # Synthetic argument h + 2**l s [w]. Strip l letters before using w.
    cases = 0
    for delay in (1, 2, 3):
        for h, s in product(range(8), (1, 3, 5, 7)):
            c, m = h, s
            for _ in range(delay):
                e = c & 1
                c, m = (c * (-3)**e + e) >> 1, m * (-3)**e
            for w in words(5):
                x = sum(b << i for i, b in enumerate(w))
                y = h + (s*x << delay)
                for _ in range(delay):
                    e = y & 1
                    y = (y * (-3)**e + e) >> 1
                require(y == c + m*x, "delayed input")
                cases += 1
    emit(f"synthetic -3 delayed argument identities={cases}")


def cycle(a, r):
    modulus = 1 << r
    values, x = [], 1
    while True:
        values.append(x)
        x = x*a % modulus
        if x == 1:
            return values


def shortest(a, d, r):
    first, second = cycle(a, r), cycle(d, r)
    positions = {x: i for i, x in enumerate(first)}
    return min([len(first), len(second)] +
               [max(positions[x], j) for j, x in enumerate(second)
                if j and x in positions])


def direction_tests():
    for a, d in ((3, 5), (3, 7), (5, 7), (3, 15), (5, 15),
                 (5, -3), (3, -3), (9, 3)):
        lengths = [shortest(a, d, r) for r in range(5, 17)]
        for r, length in enumerate(lengths[:5], 5):
            modulus = 1 << r
            require(any(pow(a, x, modulus) == pow(d, y, modulus)
                        for x, y in product(range(length+1), repeat=2)
                        if max(x, y) == length), "missing return")
            require(all(pow(a, x, modulus) != pow(d, y, modulus)
                        for x, y in product(range(length), repeat=2) if x or y),
                    "earlier return")
        if (a, d) in ((9, 3), (3, -3)):
            require(set(lengths) == {2}, "shared powers")
        else:
            require(any(length**3 >= 1 << r for r, length in enumerate(lengths, 5)),
                    "finite subsequence witness")
        emit(f"L {a},{d} r=5..16 {lengths}")
    reject(lambda: require(shortest(9, 3, 16) > 2, "long resonant return"),
           "long resonant return")


def project(points, cycles, pivot, targets, modulus):
    fibers = Counter()
    for x in points:
        slopes = [1] + [c[e] for c, e in zip(cycles, x)]
        unit = pow(slopes[pivot], -1, modulus)
        fibers[tuple(slopes[j]*unit % modulus for j in targets)] += 1
    require(len(set(fibers.values())) == 1, "unequal fibers")
    return len(fibers), fibers[(1,)*len(targets)]


def phase(x, q):
    return (x[0]+x[1]-x[2]) % q


def groups():
    for bases, loss in (((3, 5, 7), 7), ((3, 5, 15), 8), ((5, 3, -3), 6),
                        ((9, 3), 5)):
        for r in range(5, 8):
            modulus = 1 << r
            cycles = [cycle(a, r) for a in bases]
            orders = tuple(map(len, cycles))
            size = prod(orders)
            require(size == 1 << (len(bases)*r-loss), "product order")
            full = list(product(*(range(o) for o in orders)))
            rows = range(len(bases)+1)
            for i in rows:
                targets = tuple(j for j in rows if j != i)
                require(project(full, cycles, i, targets, modulus) == (size, 1),
                        "all relative coordinates")
            fibers = []
            for i, j in combinations(rows, 2):
                image, kernel = project(full, cycles, i, (j,), modulus)
                subgroup = {1} if i == 0 else set(cycles[i-1])
                overlap = len(subgroup.intersection(cycles[j-1]))
                pair_size = len(subgroup)*orders[j-1]
                require(image*overlap == pair_size and kernel*image == size,
                        "direction kernel")
                fibers.append(kernel)
            emit(f"{bases} r={r} orders={orders} single kernels={fibers}")
            if bases[:2] != (3, 5):
                continue
            q = min(orders)
            partition = Counter(phase(x, q) for x in full)
            require(len(partition) == q and set(partition.values()) == {size >> (q.bit_length()-1)},
                    "collective phase")
            locked = [x for x in full if phase(x, q) == 0]
            shifted = [x for x in full if phase(x, q) == 1]
            require(q*len(locked) == size and (1, 0, 0) in shifted, "index")
            for i, j in combinations(range(3), 2):
                marginal = Counter((x[i], x[j]) for x in full)
                for points in (locked, shifted):
                    counts = Counter((x[i], x[j]) for x in points)
                    require(marginal == {k: q*n for k, n in counts.items()}, "pair law")
                image, kernel = project(locked, cycles, i+1, (j+1,), modulus)
                require(q*kernel == project(full, cycles, i+1, (j+1,), modulus)[1]
                        and image*kernel == len(locked), "locked kernel")
            for x in locked:
                lifts = (tuple(v + b*o for v, b, o in zip(x, bits, orders))
                         for bits in words(3))
                require(sum(phase(y, 2*q) == 0 for y in lifts) == 4, "rank two")
            emit(f"phase index={q} locked={len(locked)} pair laws=full lifts=4")
            if bases[-1] == 15 and r == 7:
                reject(lambda: require(all(phase(x, q) == 0 for x in shifted),
                                       "shifted kernel"), "shifted kernel")
                reject(lambda: require(len(locked) == size, "pairs imply product"),
                       "pairs imply product")
                reject(lambda: require(kernel == 1, "free projection"), "free projection")


def feedback():
    n = 12
    visits, moves, final = Counter(), Counter(), Counter()
    jumps = set()

    def traverse(i, c, m, h, s, z, mass):
        require(m == 3**(z + exponent[s]), "feedback difference")
        if i == n:
            final[z] += mass
            return
        scale = 4**(n-i)
        if i < n-2:
            visits[z] += mass*scale
        if (c ^ h) & 1:
            moves[z] += mass*scale
        for b in (0, 1):
            e, a, x = advance(3, c, m, b)
            f, d, y = advance(5, h, s, b)
            jumps.add((e, f))
            delta = z*(e-f)
            weight = 2 if not delta else (3 if delta < 0 else 1)
            traverse(i+1, a, x, d, y, z+e-f, mass*weight)

    exponent = {5**k: k for k in range(n+1)}
    traverse(0, 0, 1, 0, 1, 0, 1)
    require(sum(final.values()) == 4**n and jumps == set(words(2)), "feedback paths")
    for z, count in visits.items():
        require(count <= 3*64*moves[z], "three-step charge")

    def balance():
        for sign in (1, -1):
            for k in range(n):
                tail = sum(v for z, v in final.items() if sign*z > k)
                require((2 if k == 0 else 1)*moves[sign*k] - 3*moves[sign*(k+1)]
                        == 4*tail, "crossing flux")

    balance()
    emit(f"feedback n={n} mass={4**n} move mass={sum(moves.values())} jumps={len(jumps)}")
    moves[0] += 1
    reject(balance, "crossing flux")
    # At equal precision the difference is the quotient by the diagonal.
    for r in (5, 6, 7):
        cycles = [cycle(a, r) for a in (3, 5)]
        order = len(cycles[0])
        diagonal = [(i, i) for i in range(order)]
        image, kernel = project(diagonal, cycles, 1, (2,), 1 << r)
        require(2*image == order and kernel == 2, "diagonal ratio")
        require(len({(x-y) % order for x, y in diagonal}) == 1, "diagonal phase")
        emit(f"feedback r={r} difference kernel={order} diagonal ratio image={image} kernel={kernel}")


if __name__ == "__main__":
    resonance()
    for pair in ((9, 3), (3, -3), (3, 5)):
        escape(*pair)
    delayed()
    direction_tests()
    groups()
    feedback()
