"""Phase 62 Wave II logarithm exchange. Exact integer replay, standard library only."""

import ast
from collections import Counter, defaultdict
from hashlib import sha256, shake_256
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys


PACKETS = (81, 243, 729, 2187, 6561)
END = 3 * PACKETS[-1] - 1
NAMES = ("literal", "one-third", "fair", "B2", "BA-268", "star", "sparse6",
         "sparse3", "sparse0", "cap8", "cap10", "freeze")
RES = {6: (13, 14, 121, 122), 3: (25, 26, 61, 62), 0: (73, 74, 109, 110)}
WORDS = ((0, "030300", None), (0, "030310", -1),
         (0, "22202303102310", 0), (11, "11131030231023", 3))
LAGS = (1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 18, 27)


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def forbidden(src):
    names = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for n in ast.walk(ast.parse(src)):
        if isinstance(n, (ast.Div, ast.Assert, ast.Try, ast.TryStar)):
            return True
        if any(getattr(n, key, None) in names for key in ("id", "name", "attr", "asname")):
            return True
        if isinstance(n, ast.Constant) and type(n.value).__name__ in names:
            return True
        if isinstance(n, (ast.BinOp, ast.AugAssign)) and isinstance(n.op, ast.Pow):
            return True
        if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "pow" and len(n.args) != 3:
            return True
    return False


def audit():
    src = Path(__file__).read_bytes()
    bad = ("assert x", "f.eval(x)", "exec(x)", "float(x)", "x=1j", "x=0.1",
           "x/=2", "x=y/2", "x=3**-2", "pow(2,-2)", "from builtins import eval")
    check(b"\r" not in src and src.endswith(b"\n"), "source LF")
    check(not forbidden(src) and all(map(forbidden, bad)), "integer audit")


def distance(x):
    return min(x % 36, -x % 36)


def native(g, v):
    return (v - g - 1) % 36 // 9 == g // 3 % 4


def step(v, a, b):
    return (4 * v + a + b - 3) % 36


def event(g, v, u, target):
    if target is None:
        return native(g, v) or distance(u - v) >= 9
    match = native(g, v) and (target == -1 or
                             (g // 3 % 4 == target and v % 12 in (3, 9)))
    return match or distance(u - v) >= 10 or (v % 12 != 0 and u % 12 == 0)


def automata():
    for g0, word, target in WORDS:
        g = g0
        states = {v for v in range(36) if v % 12}
        sizes = []
        for a in map(int, word):
            states = {u for v in states for b in range(4) for u in (step(v, a, b),)
                      if not event(g, v, u, target)}
            g = (4 * g + a) % 36
            sizes.append(len(states))
        check(not states and all(sizes[:-1]), "forcing word")
        print("word", g0, word, *sizes)

    # Compress V by subtracting 12*(G//3). Enumerate the reachable subsets to closure.
    def valid(t, w):
        return w % 12 != 0 and not t + 1 <= w <= t + 9

    queue = [(t, frozenset(w for w in range(36) if valid(t, w))) for t in range(3)]
    seen = set(queue)
    for t, states in queue:
        for a in range(4):
            rot, h = divmod(4 * t + a, 3)
            dest = frozenset(y for w in states for b in range(4)
                             for y in ((step(w, a, b) - 12 * rot) % 36,)
                             if distance(3 * w + a + b - 3) <= 10 and valid(h, y))
            check(dest, "cap10 dead end")
            if (h, dest) not in seen:
                queue.append((h, dest))
                seen.add((h, dest))
    check(len(queue) == len(seen) == 79, "closure")
    counts = []
    for v in range(36):
        if not valid(0, v):
            continue
        paths = Counter({v: 1})
        for _ in range(7):
            nxt = Counter()
            for w, count in paths.items():
                for b in range(4):
                    y = step(w, 0, b)
                    if valid(0, y) and distance(y - w) <= 10:
                        nxt[y] += count
            paths = nxt
        counts.extend(paths.values())
    check(min(counts) == 2, "independent replacements")
    print("cap10 subsets", len(seen), "min size", min(len(s) for _, s in queue),
          "branching pairs", len(counts), "min paths", min(counts))
    # Adding 3k to G and 12k to V preserves native status, jumps and recurrences.
    forced = {}
    for cap in (8, 9):
        tests = set()
        stack = [(g, g, "", {v for v in range(36) if v % 12}) for g in range(3)]
        while stack:
            initial, g, word, states = stack.pop()
            if len(word) == 6:
                if not states:
                    tests.add((initial, word))
                continue
            check(states, "no shorter word")
            for a in range(4):
                dest = {u for v in states if not native(g, v) for b in range(4)
                        for u in (step(v, a, b),) if u % 12 and distance(u - v) <= cap}
                stack.append((initial, (4 * g + a) % 36, word + str(a), dest))
        check(len(tests) == (240 if cap == 8 else 84), "all six-letter tests")
        forced[cap] = tests
    check(forced[9] < forced[8], "strict inclusion")
    print("minimal six-letter families", len(forced[8]), len(forced[9]))
    return forced


def bursts():
    # Place all three blocks on one exact signed clock, without scanning the packet.
    q, length = prod([3] * 32), 12
    p = q // 9
    residue = 4 * q // 5
    residue += (2 - residue) % 3
    j, modulus = 0, 3
    while modulus < q:
        j = next(j + k * (modulus // 3) for k in range(3)
                 if (-pow(4, j + k * (modulus // 3), modulus * 3) - residue) % (3 * modulus) == 0)
        modulus *= 3
    check(16 <= j % p < p - length - 16, "interior groups")
    for t, (prefix, pair, before, middle, last) in enumerate((
            ("01", "12", [0, 3, 12], [15, 21], [14, 18]),
            ("", "01", [0], [3, 9], [3, 9]),
            ("0010", "23", [0, 1, 2, 11, 6], [27, 33], [25, 27]))):
        word = "0" + prefix + pair * (length // 2)
        wanted = before + middle * (length // 2 - 1) + last
        start = j % p + (j // p + t) % 3 * p + 5 - len(prefix) - 1
        head = int(word, 4)
        for pos, v in enumerate(wanted):
            r = -pow(4, start + pos, q) % q
            g = 36 * r // q
            scale = 1 << (2 * (len(word) - pos))
            x = head % scale
            # Core error <1/q, next ten base-four digits zero after the block.
            den = scale * q * (1 << 20)
            lo = 36 * (x * q - scale * (r + 1)) * (1 << 20)
            hi = 36 * ((x * (1 << 20) + 1) * q - scale * r * (1 << 20))
            b = lo // den
            check(b * den < lo <= hi < (b + 1) * den and (g + b + 1) % 36 == v
                  and not native(g, v), "burst rank")
        check(sum(3 <= v % 12 <= 9 for v in wanted) == length, "burst T")
    print("burst q", q, "j at -5", j, "length", length, "T J H", 3 * length, length + 4, 0)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def sub(x, y):
    return x[0] - y[1], x[1] - y[0]


def hull(x, y):
    return min(x[0], y[0]), max(x[1], y[1])


def ratio(x, d):
    return x // d, -(-x // d)


def cut(box, scale, factor=1):
    lo, hi = box
    a = lo * factor // scale
    check(a * scale < lo * factor <= hi * factor < (a + 1) * scale, "strict floor")
    return a


def constants():
    specs = {}
    lattice = 1
    for q in PACKETS:
        e = 3 * q - 1
        lattice = lcm(lattice, *range(q, e + 1))
        t = max(e + lattice.bit_length() + 4, 4 * q + 4 * q.bit_length() + 96)
        specs[q] = (t, (t + 3) // 3, lattice)
    # Include indices below the first packet as well (they divide multiples in [q,3q)).
    unit = 1 << (t + 64)
    terms = [0] + [(unit >> m) // m for m in range(1, t + 1)]
    atanh = []
    power = 2 * unit // 3
    for k in range(specs[PACKETS[-1]][1]):
        atanh.append(power // (2 * k + 1))
        power //= 9
    data = {}
    for q, (t, length, lattice) in specs.items():
        f, ct = sum(atanh[:length]), sum(terms[:t + 1])
        u = ratio(unit >> t, t + 1)
        check(ct + t < f and f + length < ct + u[0], "signed Taylor gap")
        check(16 * (t + 1) * lattice * (f + length - ct) < unit >> (3 * q - 1),
              "absolute unadjusted residual")
        data[q] = t, (f, f + length), u[1]
    literal = ct, ct + t + u[1]
    powers = []
    m = 3
    while m <= t:
        powers.append(m)
        m *= 3
    check(2 * unit < m << m, "Stoneham tail")
    core = sum(terms[m] for m in powers)
    return unit, literal, (core, core + len(powers) + 1), powers, terms, data


def protected(q, unit, literal):
    s = q + 1
    grid = lcm(*(m for m in range(1, (s + 2) // 3 + 1) if gcd(m, 210) == 1))
    fresh = 9 * prod(p for p in range(s + 1, 3 * q)
                     if all(p % d for d in range(2, isqrt(p) + 1)))
    aim = (cut(literal, unit >> (s + 1), grid) + 1) // 2
    aim += int(aim % grid == 0)
    z = fresh * (-aim * pow(fresh, -1, grid) % grid)
    check(z > 0 and z % grid and (z + aim) % grid == 0, "BA-268 lift")
    return ratio(z * unit, grid << s)


def capped(core, unit, cap):
    length = END // 2 + 512
    raw = cut(core, unit >> (2 * length), 36)
    g = [(raw >> (2 * (length - n))) % 36 for n in range(length + 1)]
    digits = [(y - 4 * x) % 36 for x, y in zip(g, g[1:])]
    check(max(digits) < 4, "clock digits")
    mod = 12 if cap == 8 else 36

    def valid(n, v):
        if cap == 8:
            return v in (1, 2, 3, 9, 10, 11) and (n != 3353 or v == 1)
        return v % 12 != 0 and not native(g[n], v)

    def advance(n, states):
        dest = {}
        for v in sorted(states):
            for b in range(4):
                u = step(v, digits[n], b)
                if distance(u - v) <= cap and valid(n + 1, u % mod):
                    dest.setdefault(u % mod, (v, b))
        return dest

    end = END // 2 + 80
    possible = {v for v in range(mod) if valid(0, v)}
    history = []
    for n in range(end):
        history.append(advance(n, possible))
        possible = set(history[-1])
    # A continuation from one terminal state regains the full reachable set.
    starts = {v: {v} for v in possible}
    winner = None
    for n in range(end, length):
        possible = set(advance(n, possible))
        starts = {v: set(advance(n, group)) for v, group in starts.items() if group}
        winner = next((v for v in sorted(starts) if starts[v] == possible), None)
        if winner is not None:
            break
    check(winner is not None and possible, "extendible capped sample")
    print("cap", cap, "terminal", end, winner, "full set regained", n + 1)
    v, word = winner, 0
    for j, pred in enumerate(reversed(history)):
        v, b = pred[v]
        word += b << (2 * j)
    rank = (v - g[0] - 1) % 36
    head = (rank << (2 * end)) + word
    scale = 36 << (2 * end)
    return add(core, (head * unit // scale, -(-(head + 1) * unit // scale)))


def origins(unit, literal, core):
    length = END // 2 + 80
    scale = 1 << (2 * length)
    raw = cut(core, unit // scale, 3)
    seed = shake_256(b"Phase 61 fair Cantor v1").digest((length + 7) // 8)
    fair = coupled = star = 0
    size = left = 1
    digit = 0
    for n in range(length):
        fair = 4 * fair + 1 + (seed[n // 8] >> (7 - n % 8) & 1)
        coupled = 4 * coupled + 1 + (raw >> (2 * (length - 1 - n) + 1) & 1)
        star = 4 * star + digit
        left -= 1
        if not left:
            size += digit
            digit = 1 - digit
            left = size
    base = 4 * core[0], 4 * core[1]
    totals = [literal, add(base, ratio(unit, 3))]
    for head in (fair, coupled):
        totals.append(add(base, ((3 * head + 1) * unit // (3 * scale),
                                 -(-(3 * head + 2) * unit // (3 * scale)))))
    totals.extend([None, (star * unit // scale, (star + 1) * unit // scale)])
    picks = {j: set() for j in RES}
    for a, q in enumerate((27,) + PACKETS, 3):
        start = (q + 1) // 2
        m = isqrt(a)
        for x, y in ((0, q // 8), (q // 8, q)):
            for k in range(m):
                lo = start + x + (y - x) * k // m
                hi = start + x + (y - x) * (k + 1) // m
                used = set()
                for n in range(lo + 2, hi - 2):
                    t, frac = divmod(cut(core, unit >> (2 * n - 4), 4 * 576), 4)
                    for j in RES:
                        if j not in used and frac in (1, 2) and t % 144 in RES[j]:
                            picks[j].add(n)
                            used.add(j)
    for seq in picks.values():
        val = sum(unit >> (2 * n + 2) for n in seq)
        totals.append((val + unit // (4 * scale), val + unit // (2 * scale)))
    totals.extend(capped(core, unit, cap) for cap in (8, 10))
    # One rational translation works on the entire tested chain, centered at 1/3.
    s = PACKETS[0] + 1
    center = ((3 * cut(literal, unit >> s) + 1) * (unit >> s)) // 3
    offset = center - literal[0]
    totals.append(add(literal, (offset, offset)))
    check(len(totals) == len(NAMES), "all origins")
    return totals, picks, (offset, offset)


def peeled(q, unit, powers, terms, t, f, u):
    # Numerators over 105 in base units. A slot contributes exactly from m+v2(m).
    first, end = q + 1, 3 * q - 1
    events = defaultdict(int)
    slots = set(powers)
    selected = {}
    for d in (1, 3, 5, 7):
        ray = []
        m, v = d, 0
        while m <= t:
            if m not in slots:
                ray.append((m, m + v))
                events[m + v] += 105 // d
                slots.add(m)
            m *= 2
            v += 1
        selected[d] = ray
    removed = [terms[m] for m in slots if m <= t]
    complement = f[0] - sum(removed) - len(removed) - u
    active = segment = 0
    for i in range(end + 1):
        active = 2 * active + events[i]
        segment += int(events[i] > 0)
        if i < first or i % 2:
            continue
        pending, second = 0, t + 1
        for d, ray in selected.items():
            future = [(m, a) for m, a in ray if a > i]
            if future:
                pending += (105 // d) * (unit >> future[0][1])
            if len(future) > 1:
                check(future[1][0] >= 2 * future[0][0], "ray doubling")
                second = min(second, future[1][0])
        scale = unit >> i
        lo = active * scale + pending + 105 * complement
        err = 105 * (2 * u + len(removed) + ratio(2 * unit >> second, second)[1])
        yield i, lo, lo + err, (segment, active % 105)


def packet(q, constants_in, fixed):
    unit, literal, core, powers, terms, data = constants_in
    totals, picks, offset = fixed
    t, f, u = data[q]
    first, end = q + 1, 3 * q - 1
    totals = list(totals)
    lift = protected(q, unit, literal)
    totals[4] = add(literal, lift)
    changes = [sub(box, literal) for box in totals]
    changes[0], changes[4], changes[-1] = (0, 0), lift, offset
    short = [terms[m] for m in powers if m <= 3 * q]
    clock = hull(core, (sum(short), sum(short) + len(short)))
    boxes = [hull(box, add(f, shift)) for box, shift in zip(totals, changes)]
    scale = unit >> end
    g_end = cut(clock, scale, 36)
    b_end = [cut(sub(box, clock), scale, 36) for box in boxes]
    entry = lcm(*(m for m in range(1, first + 1) if m not in powers))
    for a, b in changes[1:]:
        check(2 * entry * a > unit >> first or 2 * entry * b < -(unit >> first),
              "literal anchor rejects translate")

    # Long zero runs of the sparse controls need extra bits for strict total floors.
    guard = min(1024, t - end - 16)
    trim = scale >> guard
    small = [(x // trim, -(-y // trim)) for x, y in boxes + [clock]]
    for pair in small:
        cut(pair, 1 << guard, 4)
    table = [[] for _ in NAMES]
    labels = []
    for i, lo, hi, label in peeled(q, unit, powers, terms, t, f, u):
        gap, n = end - i, i // 2
        labels.append(label)
        g = (g_end >> gap) % 36
        check(g == 36 * (-pow(4, (i - first) // 2, q) % q) // q, "exact clock")
        size = 1 << (gap + guard - 2)
        ds, ls = divmod(small[-1][0], size)
        hs = small[-1][1] - ds * size
        check(0 < ls <= hs < size, "clock digit")
        den = 105 * (unit >> i)
        for idx, name in enumerate(NAMES):
            a, b = changes[idx]
            abs_b = b_end[idx] >> gap
            # Compare signed absolute floors, before reduction modulo 36.
            base = (105 * abs_b) << (unit.bit_length() - 1 - i)
            check(base < 36 * (lo + 105 * a) <= 36 * (hi + 105 * b) < base + den,
                  ("peeled clearance", q, name, n))
            r = abs_b % 36
            v = (g + r + 1) % 36
            dx, lx = divmod(small[idx][0], size)
            hx = small[idx][1] - dx * size
            check(0 < lx <= hx < size and (hx < ls or hs < lx), "carry clearance")
            carry = int(hx < ls)
            check(dx - ds - carry == abs_b // 9, "unwrapped carry quotient")
            if idx == 0 and n == 6398:
                check((g, r, v, dx % 4, ds % 4, carry) == (26, 0, 27, 2, 2, 0),
                      "literal six-step carry witness")
            native_test = (dx - ds - carry) % 4 == g // 3 % 4
            h = pow(4, n, 9)
            hits = tuple(j for j in range(9)
                         if (g + 4 * h * j) // 3 % 4 == (r - 4 * h * j) // 9 % 4)
            check(len(hits) == min(3, v % 12, -v % 12) and native_test == (0 in hits),
                  "physical matches")
            eligible = g % 3 + 1 <= v % 12 <= g % 3 + 9
            sector = 3 * ((v // 12 - g // 3) % 3)
            check(tuple(j for j in hits if j % 3 == 0) == ((sector,) if eligible else ()),
                  "sector")
            if idx in (1, 2, 3, 10, 11):
                check(not native_test, "no native")
            if idx == 4 and q >= 243 and i <= 2 * (5 * q // 8):
                check(v == 0, "protected early")
            if 6 <= idx <= 8:
                j = (6, 3, 0)[idx - 6]
                check(v == (9 if n in picks[j] else 2 if n + 1 in picks[j] else 0)
                      and (not v or j in hits), "isolated placement")
            if idx in (9, 10):
                check(v % 12 != 0, "capped nonmodal")
            if idx == 11:
                check(v == 12, "freeze")
            rounded = (dx + 2) // 4
            z = None
            if gap:
                z = (small[idx][0] + size // 2) // size - 4 * rounded
                check(-2 <= z <= 2 and z == dx + int(2 * lx >= size) - 4 * rounded,
                      "half-up")
            far = None
            if gap >= 16:
                # Distance to the nearest integer on the same lag-six starts.
                small_lo, small_hi = small[idx]
                bottom = 9 * ((4095 * small_lo) % (4 * size))
                top = bottom + 9 * 4095 * (small_hi - small_lo)
                far = 8 * size < bottom <= top < 28 * size
                check(far or top < 8 * size or 28 * size < bottom <= top < 44 * size,
                      ("lag-six phase clearance", q, n, name))
            table[idx].append((g, r, v, hits, z, carry, dx % 4, far))
    check(len(labels) == q and all(len(rows) == q for rows in table), "all starts")
    return table, labels


def stats(rows, labels, q, idx, forced):
    m = len(rows)
    g, r, v, hits, z, carry, dx, far = zip(*rows)
    jumps = [distance(y - x) for x, y in zip(v, v[1:])]
    a = [(y - 4 * x) % 36 for x, y in zip(g, g[1:])]
    b = [(y - 4 * x) % 36 for x, y in zip(r, r[1:])]
    check(max(a + b) < 4 and all(step(v[j], a[j], b[j]) == v[j + 1] for j in range(m - 1)),
          "lift dynamics")
    if idx in (9, 10):
        check(max(jumps) <= (8 if idx == 9 else 10), "cap")
    h = [sum(j in hit for hit in hits) for j in (0, 3, 6)]
    t = sum(len(hit) == 3 for hit in hits)
    j_count = eq_native = 0
    p = q // 9
    if m == q:
        for part in range(3):
            for j in range(3 * part * p, (3 * part + 1) * p):
                ix = (j, j + p, j + 2 * p)
                check([(g[k] - g[j]) % 36 for k in ix] == [0, 24, 12], "clock rotation")
                if len({v[k] for k in ix}) > 1:
                    j_count += 1
                else:
                    count = sum(0 in hits[k] for k in ix)
                    check(count <= 1 and count * 3 == sum(j in hits[k] for k in ix
                                                        for j in (0, 3, 6)), "equal triple")
                    eq_native += count
        check(t <= sum(h) <= 3 * (j_count + eq_native) <= 3 * (j_count + h[0]), "group bound")
    used, packed, common, dp = set(), set(), 0, [0] * m
    for j in range(6, m):
        k = j - 6
        valid = v[j] != v[k] and labels[k] == labels[j]
        check((labels[k][0] != labels[j][0]) or labels[k][1] == labels[j][1], "return")
        dp[j] = max(dp[k], (dp[k - 6] if k >= 6 else 0) + int(valid))
        if valid and k not in used:
            used.update((k, j))
        if j + 2 < m and far[k]:
            check(distance(v[j] - v[k]) >= 7 and (z[k] != z[j] or z[k + 1] != z[j + 1]),
                  "phase separation forces both tests")
        if j + 2 < m and far[k] and labels[k][0] == labels[j + 2][0]:
            check(valid, "activation-preserving witness")
            vertices = {k, k + 1, k + 2, j, j + 1, j + 2}
            if not packed.intersection(vertices):
                packed.update(vertices)
                common += 1
    check(len(used) == 2 * sum(dp[-6:]), "optimal lag-six matching")
    counts = Counter(z[:m - 1])
    check(sum(counts.values()) == m - 1 and None not in counts, "packet interiors")
    for d in (0, 1, -1):
        check(m - 1 - counts[d] >= common, "simultaneous exceptions")
    pooled = set()
    lags = sorted(set(LAGS + (p, 2 * p, 3 * p, q - 1)))
    for j in range(m):
        if j in pooled:
            continue
        for lag in lags:
            if lag > j:
                break
            if j - lag not in pooled and v[j] != v[j - lag]:
                pooled.update((j - lag, j))
                break
    returns = sum(x % 12 != 0 and y % 12 == 0 for x, y in zip(v, v[1:]))
    large = [sum(d >= level for d in jumps) for level in (9, 10)]
    exact = [sum(0 in hit and x % 12 in (3, 9) and y // 3 % 4 == letter
                 for x, y, hit in zip(v, g, hits)) for letter in (0, 3)]
    word = "".join(map(str, a))
    triggers = []
    for g0, w, target in WORDS:
        count = 0
        for j in range(m - len(w)):
            if g[j] == g0 and v[j] % 12 and word.startswith(w, j):
                check(any(event(g[k], v[k], v[k + 1], target) for k in range(j, j + len(w))),
                      "forcing certificate on rows")
                count += 1
        triggers.append(count)
    for cap in (8, 9):
        windows = [j for j in range(m - 6) if v[j] % 12 and
                   (g[j] % 3, word[j:j + 6]) in forced[cap]]
        passed = [j for j in windows if max(jumps[j:j + 6]) <= cap
                  and all(x % 12 for x in v[j + 1:j + 7])]
        covered = {k for j in passed for k in range(j, j + 6) if 0 in hits[k]}
        check(all(any(k in covered for k in range(j, j + 6)) for j in passed),
              "six-letter native hit")
        triggers.extend((len(windows), len(passed), len(covered)))
        if idx == 0 and m == q and passed:
            j = passed[0]
            print("literal six", q, cap, (q + 1) // 2 + j, g[j], word[j:j + 6],
                  v[j:j + 7], "native offsets", [k for k in range(6) if j + k in covered])
    values = h + [t, j_count if m == q else "-", len(used) // 2, len(pooled) // 2,
                  common, *large, returns, *exact, sum(carry), *triggers]
    return values, counts


def main():
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    audit()
    forced = automata()
    bursts()
    data = constants()
    fixed = origins(*data[:3])
    digest = sha256()
    previous = {}
    print("q region name H0 H3 H6 T J K6 pooled joint J9 J10 return N0 N3 borrow words(4)",
          "cap8(entry pass hits) cap9(entry pass hits)")
    for pos, q in enumerate(PACKETS):
        table, labels = packet(q, data, fixed)
        digest.update(repr((q, table, labels)).encode("ascii"))
        for region, m in (("W", q // 8), ("B", q)):
            results = [stats(rows[:m], labels[:m], q, idx, forced)
                       for idx, rows in enumerate(table)]
            nums = [values for values, _ in results]
            check(nums[0][0] > max(row[0] for row in nums[1:6]), "Hail native order")
            check(nums[0][0] == ((3, 6, 26, 68, 189) if region == "W"
                                  else (24, 56, 192, 558, 1602))[pos], "native fixture")
            check(nums[0][5] == ((3, 12, 38, 134, 398) if region == "W"
                                  else (26, 108, 344, 1072, 3228))[pos], "lag-six fixture")
            if q == 6561 and m == q:
                check([row[0] for row in nums[:6]] == [1602, 0, 0, 0, 1288, 36]
                      and nums[0][1:3] == [1683, 1609] and nums[0][6] == 3280,
                      "fresh Hail fixture")
            for idx, (values, counts) in enumerate(results):
                print(q, region, NAMES[idx], *values)
                if region == "B":
                    if idx == 0:
                        print("z histogram", q, *(counts[x] for x in range(-2, 3)))
                    if idx in previous:
                        both = counts + previous[idx]
                        edges = 4 * (q // 3) - 2
                        exc = [edges - both[d] for d in (0, 1, -1)]
                        check(sum(both.values()) == edges, "no seam")
                        if idx == 0 and q == 2187:
                            check(min(exc) == 2106, "Wave I rounded count")
                        if idx == 11:
                            check(exc == [edges, 0, edges], "frozen differences")
                        print("exceptions 0 1 -1 min", q // 3, NAMES[idx], *exc, min(exc))
                    previous[idx] = counts
    print("row SHA-256", digest.hexdigest())
    print("Finite certificate. Literal discrepancy gap and native recurrence remain open.")


if __name__ == "__main__":
    main()
