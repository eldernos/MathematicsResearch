"""Phase 62 B2. Standalone, exact replay. Only the standard library is used."""

import ast
from collections import Counter, deque
from hashlib import sha256, shake_256
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys


PACKETS = (27, 81, 243, 729, 2187)
NAMES = ("literal", "one-third", "fair-Cantor", "B2-coupled", "BA-268", "X-star",
         "sparse-6", "sparse-3", "sparse-0", "cap-8")
TARGETS = {6: (13, 14, 121, 122), 3: (25, 26, 61, 62), 0: (73, 74, 109, 110)}
MODES = (0, 12, 24)
ACTIVE = (1, 2, 3, 9, 10, 11)


def check(test, reason):
    if not test:
        raise ValueError(reason)


def forbidden(source):
    bad = {"float", "complex", "exec", "eval"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            return True
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad:
            return True
        if any(getattr(node, attr, None) in bad for attr in ("id", "attr", "name")):
            return True
    return False


def audit():
    data = Path(__file__).read_bytes()
    trials = ("x=0.1", "x=3j", "assert x", "x=a/b", "a/=b", "f.eval(x)",
              "exec(x)", "eval(x)", "float(x)", "from builtins import exec")
    check(data.endswith(b"\n") and b"\r" not in data, "source LF")
    check(not forbidden(data) and all(map(forbidden, trials)), "exact arithmetic policy")


def circular(x):
    return min(x % 36, -x % 36)


def matches(g, b, unit):
    return tuple(j for j in range(9) if (g + 4 * unit * j) // 3 % 4 ==
                 (b - 4 * unit * j) // 9 % 4)


def advance(states, a, cap, g=None):
    out = set()
    for v in states:
        if g is not None and 0 in matches(g, (v - g - 1) % 36, 1):
            continue
        for b in range(4):
            u = (4 * v + a + b - 3) % 36
            if circular(u - v) <= cap:
                out.add(u)
    return out


def predecessors(a, target):
    return [(k, b) for k in ACTIVE for b in range(4)
            if (4 * k + a + b - 3) % 12 == target and circular(3 * k + a + b - 3) <= 8]


def path_counts(start, word):
    paths = Counter({start: 1})
    for a in word:
        paths = Counter({v: sum(paths[k] for k, _ in predecessors(a, v)) for v in ACTIVE})
    return [paths[v] for v in ACTIVE]


def geometry():
    for g in range(36):
        for b in range(36):
            k = (g + b + 1) % 12
            for unit in (1, 4, 7):
                hits = matches(g, b, unit)
                check(len(hits) == min(k, 12 - k, 3), "nine columns")
                check(len({j % 3 for j in hits}) == len(hits), "distinct classes")
                check((0 in hits) == (g // 3 % 4 == b // 9), "native quotient")
                for j in (0, 3, 6):
                    check((j in hits) == (g // 3 % 4 == (b - 4 * j) // 9 % 4),
                          "class zero changes only the remainder digit")
    initial = set(range(36)) - set(MODES)
    check(all(not advance(initial, a, 8).intersection(MODES) for a in range(4)),
          "no small return to modal")
    reach = initial
    trace = []
    for a in (0, 2, 0, 0, 2):
        reach = advance(reach, a, 7)
        trace.append(sorted({v % 12 for v in reach}))
    check(trace == [list(range(1, 11)), list(range(2, 10)), list(range(5, 11)),
                    [3, 4], []], "jump threshold eight")
    g = 0
    reach = initial
    sizes = []
    for a in (0, 3, 0, 3, 0, 0):
        reach = advance(reach, a, 8, g)
        sizes.append(len(reach))
        g = (4 * g + a) % 36
    check(sizes == [29, 22, 18, 11, 7, 0], "native or nine")
    check(816 * 4**9 <= 1451 * 36 * 4**6 < 1452 * 36 * 4**6 <= 817 * 4**9,
          "nine-place cylinder")
    for j, residues in TARGETS.items():
        for t in range(576):
            if t % 144 not in residues:
                continue
            check(t % 16 >= 9 and t % 4 >= 1, "sparse carry")
            for divisor, v in ((16, 0), (4, 2), (1, 9)):
                g = t // divisor % 36
                hits = matches(g, (v - g - 1) % 36, 1)
                check([h for h in hits if h % 3 == 0] == ([j] if v else []),
                      "sparse native class")
    check(all(predecessors(a, v) for a in range(4) for v in ACTIVE), "backward extension")
    check(path_counts(1, (0, 0)) == [1] * 6, "extension across 00")
    top, bottom, empty = [3, 3, 3, 4, 2, 2], [2, 2, 2, 3, 2, 2], [0] * 6
    check([path_counts(k, (0, 1, 1, 0, 1, 1)) for k in ACTIVE] ==
          [top, empty, top, empty, bottom, empty], "branching word")
    print("geometry 3888; 02002 and 030300; sparse residues; cap-8 branching 011011")


# All enclosures below have integer endpoints in units 2^(-bits).
# The code requires the same floor even at BOTH endpoints.
def cut(box, unit, factor=1):
    lo, hi = box
    a = lo * factor // unit
    check(lo <= hi and a == hi * factor // unit, "ambiguous floor")
    return a


def minus(x, y):
    return x[0] - y[1], x[1] - y[0]


def plus(x, y):
    return x[0] + y[0], x[1] + y[1]


def fraction_box(num, den):
    return num // den, -(-num // den)


def constants():
    e = 3 * PACKETS[-1] - 1
    t = max(e + lcm(*range(1, e + 1)).bit_length() + 4,
            4 * PACKETS[-1] + 4 * PACKETS[-1].bit_length() + 96)
    unit = 1 << (t + 64)
    length = (t + 3) // 3
    f = sum(2 * unit // (m * 3**m) for m in range(1, 2 * length, 2))
    check((3 * (t + 1) << (t + 1)) < 4 * (2 * length + 1) * 9**length, "atanh tail")
    ordinary = [0] + [(unit >> m) // m for m in range(1, t + 1)]
    ct = sum(ordinary)
    u = -(-(unit >> t) // (t + 1))
    check(ct + t < f and f + length < ct + u, "signed unadjusted prefix")
    literal = ct, ct + t + u
    check(lcm(*range(1, e + 1)) * (f + length - ct) * 16 * (t + 1) < unit >> e,
          "absolute recovery margin")
    slots = set()
    m = 3
    while m <= t:
        slots.add(m)
        m *= 3
    core = sum(ordinary[k] for k in slots)
    check(2 * unit < (m << m), "core tail")
    return unit, ordinary, f, u, literal, slots, (core, core + len(slots) + 1)


def fixed_origins(unit, core):
    digits = (3 * PACKETS[-1] - 1) // 2 + 64
    scale = 4**digits
    word = cut(core, unit, 3 * scale)
    seed = shake_256(b"Phase 61 fair Cantor v1").digest((digits + 7) // 8)
    fair = coupled = star = 0
    left, size, digit = 1, 1, 0
    for k in range(digits):
        fair = 4 * fair + 1 + ((seed[k // 8] >> (7 - k % 8)) & 1)
        coupled = 4 * coupled + 1 + int((word >> (2 * (digits - k - 1))) & 3 >= 2)
        star = 4 * star + digit
        left -= 1
        if not left:
            size += digit
            digit = 1 - digit
            left = size
    base = tuple(4 * v for v in core)
    boxes = [plus(base, fraction_box(unit, 3))]
    for head in (fair, coupled):
        boxes.append(plus(base, ((3 * head + 1) * unit // (3 * scale),
                                 -(-(3 * head + 2) * unit // (3 * scale)))))
    boxes.append((star * unit // scale, (star + 1) * unit // scale))
    return boxes


def protected(q, unit, literal):
    s = q + 1
    grid = lcm(*(k for k in range(1, (s + 2) // 3 + 1) if gcd(k, 210) == 1))
    if grid == 1:
        check(q == 27, "trivial BA-268")
        return 0, 0
    fresh = 9 * prod(p for p in range(s + 1, 3 * q)
                     if all(p % d for d in range(2, isqrt(p) + 1)))
    aim = (cut(literal, unit, grid << (s + 1)) + 1) // 2
    aim += int(aim % grid == 0)
    z = fresh * (-aim * pow(fresh, -1, grid) % grid)
    check(z > 0 and z % grid and not (z + aim) % grid, "protected CRT class")
    check(lcm(*range(1, s + 1)) % grid == 0, "entry lattice")
    return fraction_box(unit * z, grid << s)


def capped_sample(unit, core):
    # Backward path ending at k=1 immediately before 00, which admits every successor.
    count = (3 * PACKETS[-1] - 1) // 2 + 256
    raw = cut(core, unit, 36 << (2 * count))
    digits = [(raw >> (2 * j)) % 4 for j in reversed(range(count))]
    end = next(n for n in range(count - 192, count - 1) if digits[n:n+2] == [0, 0])
    k = 1
    word = 0
    for n in reversed(range(end)):
        k, b = predecessors(digits[n], k)[0]
        word += b << (2 * (end - 1 - n))
    rank = (k - cut(core, unit, 36) - 1) % 36
    base = 4**end
    head = rank * base + word
    box = head * unit // (36 * base), -(-(head + 1) * unit // (36 * base))
    print("cap-8 extension at", end, "initial k", k)
    return plus(core, box)


def sparse_samples(unit, core):
    choices = {j: [] for j in TARGETS}
    for a, q in enumerate(PACKETS, 3):
        start, w = (q + 1) // 2, q // 8
        m = isqrt(a)
        for lo, hi in ((start, start + w), (start + w, start + q)):
            for r in range(m):
                left = lo + (hi - lo) * r // m
                right = lo + (hi - lo) * (r + 1) // m
                pools = {j: [] for j in choices}
                for n in range(left + 2, right - 2):
                    whole, frac = divmod(cut(core, unit, 4 * 576 << (2 * n - 4)), 4)
                    for j in pools:
                        if frac in (1, 2) and whole % 144 in TARGETS[j]:
                            pools[j].append(n)
                for j, pool in pools.items():
                    if pool:
                        choices[j].append(pool[0])
    boxes = []
    for seq in choices.values():
        check(seq and all(y - x >= 4 for x, y in zip(seq, seq[1:])), "isolated positions")
        z = sum(unit >> (2 * n + 2) for n in seq)
        # A finite cylinder with all later digits free after 64 further places.
        boxes.append((z, z + (unit >> (3 * PACKETS[-1] - 1 + 128))))
    print("finite sparse positions", choices)
    return choices, boxes


def clock(q, g_rows):
    """Verify clocks, complete cycles and the reduced autocorrelation identity."""
    p, w = q // 9, q // 8
    residues = [(-pow(4, k, q)) % q for k in range(q)]
    check([36 * x // q for x in residues] == g_rows, "literal clock and absolute tail")
    check(w == p + p // 8 and w < 3 * p, "period fit")
    check(all((g_rows[k + p] - g_rows[k]) % 36 == 24 for k in range(q - p)),
          "three-valued lift rotation")
    check(g_rows[:3 * p] * 3 == g_rows, "full clock")
    check(len({x % (q // 3) for x in residues[:p]}) == p, "label period")
    for length in (w, q):
        for span, alphabet in ((p, 12), (3 * p, 36)):
            cycles, rem = divmod(length, span)
            keys = [x % alphabet for x in g_rows[:length]]
            whole = Counter(x % alphabet for x in g_rows[:span])
            check(Counter(keys) == Counter({x: whole[x] * cycles for x in whole})
                  + Counter(keys[:rem]), "incomplete histogram")
    modulus = q
    while modulus >= 9:
        period = modulus // 3
        check(sorted(x % modulus for x in residues[:period]) == list(range(2, modulus, 3)),
              "unit orbit")
        nonzero = [(h, (pow(4, h, modulus) - 1) % modulus) for h in range(period)
                   if (pow(4, h, modulus) - 1) % period == 0]
        check(nonzero == [(k * period // 3, k * period) for k in range(3)],
              "autocorrelation support and phase")
        modulus //= 3


def peel(q, unit, ordinary, slots, f, u, depth=1):
    """Literal lower preview, with a common denominator for every pending ray."""
    first, end, t = q + 1, 3 * q - 1, len(ordinary) - 1
    rays = set(range(1, max(7, isqrt(q)) + 1, 2))
    den = lcm(*rays)
    queues = {d: deque() for d in sorted(rays)}
    events = Counter()
    removed = count = num = 0
    for m in range(1, t + 1):
        low = m & -m
        d = m // low
        if m in slots or d in rays:
            removed += ordinary[m]
            count += 1
        if m in slots or d not in rays:
            continue
        event = m + low.bit_length() - 1
        if event <= first:
            num += (den // d) << (first - event)
        else:
            queues[d].append((m, event))
            events[event] += den // d
    complement = f - removed - count - u
    for i in range(first, end + 1):
        if i > first:
            num = 2 * num + events[i]
        if i % 2:
            continue
        pending = 0
        second = t + 1
        for queue in queues.values():
            while queue and queue[0][1] <= i:
                queue.popleft()
            for j in range(min(depth, len(queue))):
                m, event = queue[j]
                pending += (den // (m // (m & -m))) * (unit >> event)
            if len(queue) > depth:
                check(queue[1][0] >= 2 * queue[0][0], "doubling")
                second = min(second, queue[depth][0])
        check(second >= min(t + 1, 2 * (i - i.bit_length())), "second pending slot")
        scale = unit >> i
        low = num * scale + pending + den * complement
        error = den * (2 * u + count - (-(2 * unit >> second) // second))
        yield i, den, low, low + error


def rows(q, data, fixed, samples):
    unit, ordinary, f, u, literal, slots, core = data
    first, end = q + 1, 3 * q - 1
    choices, sparse = samples
    lift = protected(q, unit, literal)
    boxes = [literal, *fixed[:3], plus(literal, lift), fixed[3], *sparse, fixed[4]]
    delta = [(0, 0)] + [minus(box, literal) for box in boxes[1:]]
    delta[4] = lift
    lattice = lcm(*(m for m in range(1, first + 1) if m not in slots))
    for k, (a, b) in enumerate(delta):
        if k and (k != 4 or q != 27):
            check((2 * lattice * a << first) > unit or (2 * lattice * b << first) < -unit,
                  "absolute recovery exclusion")
    g_last = cut(core, unit, 36 << end)
    b_last = [cut(minus(box, core), unit, 36 << end) for box in boxes]
    f_box = f, f + (len(ordinary) + 2) // 3
    sq3 = sum(ordinary[m] for m in slots if m <= 3 * q)
    s_box = sq3, sq3 + len(slots)
    direct = cut(minus(f_box, s_box), unit, 36 << end)
    check(direct == b_last[0] and cut(s_box, unit, 36 << end) == g_last,
          "short absolute prefixes")
    absolute = cut(f_box, unit, 1 << (end + 1))
    check(absolute == cut(literal, unit, 1 << (end + 1)), "literal half-up decisions")
    innovations = []
    table = [[] for _ in NAMES]
    g_rows = []
    extra = {i: (lo, hi) for i, _, lo, hi in peel(q, unit, ordinary, slots, f, u, 2)} if q == 27 else {}
    refined = []
    for i, den, lo, hi in peel(q, unit, ordinary, slots, f, u):
        n, gap = i // 2, end - i
        g = (g_last >> gap) % 36
        g_rows.append(g)
        digit_x = cut(f_box, unit, 4 << i)
        digit_s = cut(s_box, unit, 4 << i)
        carry = digit_x - digit_s - (direct >> gap) // 9
        check(carry in (0, 1) and (digit_x - digit_s - carry) % 4 ==
              ((b_last[0] >> gap) % 36) // 9, "unadjusted native carry")
        if gap:
            z = (((absolute >> (gap - 2)) + 1) // 2
                 - 4 * (((absolute >> gap) + 1) // 2))
            check(-2 <= z <= 2, "centered increment")
            innovations.append(z)
        scale = den * (unit >> i)
        for k, (a, b) in enumerate(delta):
            b_abs = b_last[k] >> gap
            lower, upper = 36 * (lo + den * a), 36 * (hi + den * b)
            if i in extra and not b_abs * scale < lower <= upper < (b_abs + 1) * scale:
                refined.append((i, NAMES[k]))
                low2, high2 = extra[i]
                lower, upper = 36 * (low2 + den * a), 36 * (high2 + den * b)
            check(b_abs * scale < lower <= upper < (b_abs + 1) * scale,
                  ("same-start peeled rank and strict two-sided clearance", q, i,
                   NAMES[k], lower // scale - b_abs, upper // scale - b_abs))
            rank = b_abs % 36
            v = (g + rank + 1) % 36
            hits = matches(g, rank, pow(4, n, 9))
            if k in (1, 2, 3):
                check(0 not in hits, "Cantor or one-third native avoidance")
            if k == 4 and q >= 243 and i <= 2 * (5 * q // 8):
                check(v == 0, "BA early modal lift")
            if 6 <= k <= 8:
                target = (6, 3, 0)[k - 6]
                seq = choices[target]
                expected = 9 if n in seq else 2 if n + 1 in seq else 0
                check(v == expected and [j for j in hits if j % 3 == 0] ==
                      ([target] if expected else []), "isolated lifted profile")
            if k == 9:
                check(v % 12 in ACTIVE and (not table[k] or circular(v - table[k][-1][2]) <= 8),
                      "nonmodal bounded jumps")
            if table[k]:
                g0, b0, v0, _ = table[k][-1]
                da, db = (g - 4 * g0) % 36, (rank - 4 * b0) % 36
                check(da < 4 and db < 4 and v == (4 * v0 + da + db - 3) % 36, "transition")
                if v0 % 12 in range(3, 10) or v % 12 in range(3, 10):
                    check(circular(v - v0) >= 2, "two-sided triple jump")
                if k == 0 and v0 == v and v in MODES:
                    check(innovations[-1] == {0: 0, 12: 1, 24: -1}[v], "modal innovation")
            table[k].append((g, rank, v, hits))
    clock(q, g_rows)
    check(refined == ([(i, "one-third") for i in range(28, 37, 2)] if q == 27 else []),
          "one-preview exceptions")
    if refined:
        print("second preview", refined)
    for length in (q // 8, q):
        counts = Counter(innovations[:length-1])
        print("rounded", q, length, *(counts[x] for x in range(-2, 3)))
    check(all(len(row) == q for row in table), "packet length")
    return table


def statistics(rows_in, q):
    vals = [row[2] for row in rows_in]
    m = len(vals)
    hist = Counter(vals)
    h = [sum(j in row[3] for row in rows_in) for j in (0, 3, 6)]
    cap = min(m // 2, m - max(hist.values()))
    edges = [circular(x - y) for x, y in zip(vals, vals[1:])]
    jumps = [sum(x >= d for x in edges) for d in (8, 9)]
    adjacent = [sum(x > 0 for x in edges[t::2]) for t in (0, 1)]
    reverse = sum(vals[k] != vals[-1-k] for k in range(m // 2))
    bounded = sum(vals[k] != vals[k + lag] for lag in (1, q // 9, q // 3)
                  for k in range(m - lag))
    check(max(*adjacent, reverse) <= cap and bounded <= 6 * (m - max(hist.values())),
          "pair bounds")
    # Attaining matching by sorting and pairing two halves.
    ordered = sorted(vals)
    check(sum(ordered[k] != ordered[k + (m + 1) // 2] for k in range(m // 2)) == cap,
          "optimal matching")
    return h + [hist[0], hist[12], hist[24], cap, *adjacent, reverse, bounded, *jumps]


def main():
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    audit()
    geometry()
    data = constants()
    fixed = fixed_origins(data[0], data[-1])
    fixed.append(capped_sample(data[0], data[-1]))
    samples = sparse_samples(data[0], data[-1])
    digest = sha256()
    print("q window origin H0 H3 H6 M0 M12 M24 maxPairs adj0 adj1 mirror lagSum J8 J9")
    for idx, q in enumerate(PACKETS):
        table = rows(q, data, fixed, samples)
        for name, packet in zip(NAMES, table):
            digest.update(repr((q, name, packet)).encode("ascii"))
        for window, length in (("W", q // 8), ("B", q)):
            results = [statistics(packet[:length], q) for packet in table]
            expected = ((0, 0, 3, 6, 26, 68) if window == "W" else (2, 12, 24, 56, 192, 558))
            check(results[0][0] == expected[idx + 1], "literal Phase 61 comparison")
            if idx >= 3:
                check(results[4][0] == (0 if window == "W" else (134, 454)[idx - 3]),
                      "held-out protected counts")
            for name, values in zip(NAMES, results):
                print(q, window, name, *values)
    print("row SHA-256", digest.hexdigest())
    print("Finite certificate only. Literal native recurrence and discrepancy gap open.")


if __name__ == "__main__":
    main()
