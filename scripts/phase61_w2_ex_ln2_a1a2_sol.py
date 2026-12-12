"""Exact Phase 61 exchange replay using only this source and the standard library."""

import ast
from collections import Counter, deque
from fractions import Fraction as F
from hashlib import sha256, shake_256
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys


ORIGINS = ("literal", "one-third", "fair-Cantor", "B2-coupled", "BA-268", "X-star")
MODAL = (0, 12, 24)
PACKETS = (27, 81, 243, 729, 2187)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def forbidden(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            return True
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            return True
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            return True
        if isinstance(node, ast.Attribute) and node.attr in ("float", "complex"):
            return True
        if isinstance(node, ast.alias) and node.name in ("float", "complex"):
            return True
    return False


def audit():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source and source.endswith(b"\n"), "source must use LF")
    fixtures = ("x=0.5", "x=2j", "float(1)", "complex(1)", "api.float(1)",
                "api.complex(1)", "x=a/b", "x/=b", "assert x", "from a import float as f")
    require(not forbidden(source) and all(map(forbidden, fixtures)), "AST policy")
    require(not forbidden("x = F(-1, 2) + n // 2"), "AST positive fixture")
    print("AST policy passed; rejection fixtures", len(fixtures))


def floor(x):
    return x.numerator // x.denominator


def cut(lo, hi):
    """Common floor on the open interval, including an integer upper endpoint."""
    n = floor(lo)
    require(lo < hi and n == -floor(-hi) - 1, "unresolved open interval floor")
    return n


def power_term(i, m):
    return F(1 << max(0, i - m), m << max(0, m - i))


def shift(box, amount):
    return tuple(x + amount for x in box)


def scale(box, factor):
    return tuple(x * factor for x in box)


def subtract(left, right):
    return left[0] - right[1], left[1] - right[0]


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def cert_floor(box, factor, offset=0):
    return cut(*shift(scale(box, factor), offset))


def stoneham(limit):
    slots, head, m = [], F(0), 3
    while m <= limit:
        slots.append(m)
        head += power_term(0, m)
        m *= 3
    return set(slots), (head, head + 2 * power_term(0, m))


def dyadic_box(terms, unit):
    values = tuple(terms)
    total = sum(values)
    return F(total, unit), F(total + len(values), unit)


def atanh_prefix(t, unit):
    length = (t + 3) // 3
    box = dyadic_box((2 * unit // (m * 3**m) for m in range(1, 2 * length, 2)), unit)
    bound = F(3, 4 * (2 * length + 1) * 9**length)
    require(bound < power_term(0, t + 1), "signed atanh tail comparison")
    return box, bound


def taylor_heads(end, full, t, unit, slots, log_prefix, square_core):
    taylor = dyadic_box((unit // (m << m) for m in range(1, t + 1)), unit)
    tail = dyadic_box((unit // (m << m) for m in range(end + 1, t + 1)), unit)
    den = [1] * (end + 1)
    nums = [0] * (end + 1)
    for m in range(1, end + 1):
        retained = m not in slots
        den[m] = lcm(den[m - 1], m) if retained else den[m - 1]
        nums[m] = 2 * nums[m - 1] * (den[m] // den[m - 1])
        if retained:
            nums[m] += den[m] // m
    error = scale(subtract(log_prefix, taylor), full << end)
    require(0 < error[0] < error[1] < F(1, 16 * (t + 1)), "strict signed origin enclosure")
    terminal = cert_floor(subtract(shift(log_prefix, -square_core), tail), den[end] << end, F(1, 2))
    require(terminal == nums[end], "unadjusted atanh recovered the terminal numerator")
    return (taylor[0], taylor[1] + F(1, (t + 1) << t)), den, nums, terminal


def peeled_rows(first, end, t, unit, rays, slots, log_lower):
    common = lcm(*rays)
    pending = {d: deque() for d in sorted(rays)}
    activations = Counter()
    prefix_terms = []
    initial = 0
    for m in range(1, t + 1):
        twopart = m & -m
        d = m // twopart
        if m in slots or d in rays:
            prefix_terms.append(unit // (m << m))
        if m in slots or d not in rays:
            continue
        event = m + twopart.bit_length() - 1
        weight = common // d
        if event <= first:
            initial += weight << (first - event)
        else:
            activations[event] += weight
            pending[d].append((m, event))
    removed = dyadic_box(prefix_terms, unit)
    ordinary_tail = F(1, (t + 1) << t)
    complement = log_lower - removed[1] - ordinary_tail
    complement_budget = 2 * ordinary_tail + removed[1] - removed[0]
    numerator = initial
    for i in range(first, end + 1):
        if i > first:
            numerator = 2 * numerator + activations[i]
        if i % 2:
            continue
        preview, second = F(numerator, common), t + 1
        for queue in pending.values():
            while queue and queue[0][1] <= i:
                queue.popleft()
            if queue:
                preview += power_term(i, queue[0][0])
            if len(queue) >= 2:
                require(queue[1][0] >= 2 * queue[0][0], "odd-part slot doubling")
                second = min(second, queue[1][0])
        require(second >= min(t + 1, 2 * (i - i.bit_length())), "second pending cut")
        preview += (1 << i) * complement
        residual = (1 << i) * complement_budget + 2 * power_term(i, second)
        yield i, preview, residual


def control_boxes(q, end, log, core):
    length = end // 2 + 48
    base = 1 << (2 * length)
    seed = shake_256(b"Phase 61 fair Cantor v1").digest((length + 7) // 8)
    word = cert_floor(core, 3 * base)
    fair = coupled = example = 0
    remaining, run, position = 1, 1, 0
    for k in range(length):
        fair = 4 * fair + 1 + ((seed[k // 8] >> (7 - k % 8)) & 1)
        coupled = 4 * coupled + 1 + int((word >> (2 * (length - 1 - k))) & 3 >= 2)
        example = 4 * example + position
        remaining -= 1
        if not remaining:
            if position:
                run += 1
            position = 1 - position
            remaining = run
    cantor = tuple((F(3 * head + 1, 3 * base), F(3 * head + 2, 3 * base))
                   for head in (fair, coupled))
    first = q + 1
    grid = lcm(*(k for k in range(1, (first + 2) // 3 + 1) if gcd(k, 210) == 1))
    lift = F(0)
    if grid > 1:
        fresh = 9 * prod(p for p in range(first + 1, 3 * q)
                         if all(p % d for d in range(2, isqrt(p) + 1)))
        aim = cert_floor(log, grid << first, F(1, 2))
        aim += int(aim % grid == 0)
        z = fresh * (-aim * pow(fresh, -1, grid) % grid)
        require(0 < z and z % grid and (z + aim) % grid == 0, "protected nonzero lift")
        lift = F(z, grid << first)
    totals = (log, shift(scale(core, 4), F(1, 3)),
              *(add(scale(core, 4), box) for box in cantor),
              shift(log, lift), (F(example, base), F(example + 1, base)))
    return totals, lift


def normalized_pairs(g, b, unit):
    return tuple((((g + 4 * h) // 3) % 4, ((b - 4 * h) // 9) % 4)
                 for h in ((unit * j) % 9 for j in range(9)))


def geometry():
    for g in range(36):
        for b in range(36):
            for unit in (1, 4, 7):
                pairs = normalized_pairs(g, b, unit)
                shifts = [j for j, (label, word) in enumerate(pairs) if label == word]
                k = (g + b + 1) % 12
                require(len(shifts) == min(k, 12 - k, 3), "nine-shift count")
                if len(shifts) == 3:
                    require({j % 3 for j in shifts} == {0, 1, 2}, "three residue classes")
    quiet = {0, 1, 2, 10, 11}
    for k in quiet:
        for a in range(4):
            for b in range(4):
                after = (4 * k + a + b - 3) % 12
                require(not (k and after == 0), "nonmodal to modal without a triple")
                if k and a == 1 and after in quiet:
                    require(after == 2, "clock digit 1")
                if k == 2 and a == 0:
                    require(after not in quiet, "clock word 10 forces triple")
    for rho, expected in ((F(1, 5), (5, F(16, 3), 12)), (F(2, 3), (F(3, 2), 5, 5))):
        cell = max(F(4, 3), F(1, rho))
        tv = min(max(F(16, 3), F(1, rho)), max(5, F(2, rho)))
        rank = min(max(48, F(1, rho)), max(12, F(2, rho)), max(5, F(3, rho)))
        require((cell, tv, rank) == expected, "window transfer constants")
    print("geometry: 3888 rank/time cases; clock word 10; cell, table and rank transfers")


def transport(first, end, early, totals, remainders, log, lift, den, nums, labels, bits):
    """Rebuild all sealed screen rates, including sign reversals of inherited heads."""
    unit = 1 << bits
    results = [{}, {}]
    for name, total, remainder in zip(ORIGINS[:5], totals, remainders):
        rates = (results[0].setdefault(name, {}), results[1].setdefault(name, {}))
        delta = (lift, lift) if name == "BA-268" else subtract(total, log)
        if name == "literal":
            delta = (F(0), F(0))
        whole = {b: cert_floor(total, b << (end + 1)) for b in (1, 3)}
        for j in range(9):
            offset = F(j, 9)
            rr = shift(remainder, -offset)
            diagonal = 0
            quarter = {b: cert_floor(rr, 4 * b << end) for b in (1, 3)}
            half = {b: cert_floor(rr, b << (end + 1)) for b in (1, 3)}
            moved = scale(shift(delta, -offset), unit)
            lo, hi = floor(moved[0]), -floor(-moved[1])
            exact = moved[0] == moved[1]
            exact_offset = delta[0] - offset
            flags = Counter()
            previous = {}
            for i in range(first, end + 1, 2):
                hops = end - i
                diagonal += ((quarter[1] >> hops) % 4 == labels[i, j])
                if exact:
                    grid = exact_offset.denominator
                    x0 = x1 = 2 * (nums[i] * grid + (den[i] << i) * exact_offset.numerator)
                else:
                    grid = unit >> i
                    x0 = 2 * (nums[i] * grid + den[i] * lo)
                    x1 = 2 * (nums[i] * grid + den[i] * hi)
                divisor = 2 * den[i] * grid
                for b in (1, 3):
                    def inherited(multiplier, half_up):
                        bias = half_up * (divisor // 2)
                        a = (multiplier * x0 + bias) // divisor
                        z = (multiplier * x1 + bias - int(not exact)) // divisor
                        require(a == z, "inherited rounding unresolved")
                        return a

                    raw = inherited(b, 1)
                    true = ((half[b] >> hops) + 1) // 2
                    restored = ((whole[b] >> hops) + 1) // 2
                    fields = {"quarter_carry": (quarter[b] >> hops) - inherited(4 * b, 0),
                              "half_up_carry": true - raw}
                    require(all(v in (0, 1) for v in fields.values()), "one-sided Taylor carry")
                    current = raw, true, restored
                    if b in previous:
                        for key, new, old in zip(("raw", "true", "restored"), current, previous[b]):
                            fields[key + "_signed_lag"] = new - 4 * old
                    previous[b] = current
                    for key, value in fields.items():
                        stem = f"j{j}.b{b}.{key}"
                        flags[stem + ".positive"] += value > 0
                        flags[stem + ".nonzero"] += value != 0
                if i in (early, end):
                    rate = rates[int(i == end)]
                    size = (i - first) // 2 + 1
                    rate[f"j{j}.diagonal"] = F(diagonal, size)
                    for rule, count in flags.items():
                        rate[rule] = F(count, size - int("_lag." in rule))
    return results


def packet(q):
    first, end, early = q + 1, 3 * q - 1, 2 * (5 * q // 8)
    full = lcm(*range(1, end + 1))
    t = max(end + full.bit_length() + 4, 4 * q + 4 * q.bit_length() + 96)
    bits, unit = t + 64, 1 << (t + 64)
    slots, core = stoneham(t)
    _, square_core_box = stoneham(q)
    f, _ = atanh_prefix(t, unit)
    log, den, nums, anchor = taylor_heads(end, full, t, unit, slots, f, square_core_box[0])
    require(log[0] < f[0] < f[1] < log[1], "independent dyadic prefix bracket")
    totals, lift = control_boxes(q, end, log, core)
    remainders = tuple(subtract(box, core) for box in totals)
    if not lift:
        require(q == 27, "only the trivial CRT fixture has zero displacement")
    else:
        lattice_lift = lift * (den[first] << first)
        require(lattice_lift.denominator == 1 and lattice_lift >= 1, "BA-268 lattice lift")
    offset = subtract(log, scale(core, 4))
    require(F(1, 2) < offset[0] < offset[1] < F(8, 15), "Cantor gap")
    for name, box in zip(ORIGINS[1:], totals[1:]):
        if name != "BA-268" or lift:
            lo, hi = scale(subtract(box, log), den[first] << first)
            require(hi < -F(3, 4) or lo > F(3, 4), "absolute control rejection")
    terminal_g = cert_floor(core, 36 << end)
    terminal_b = tuple(cert_floor(box, 36 << end) for box in remainders)
    native = Counter()
    difference = [Counter(), Counter()]
    triples = Counter()
    vcounts = [Counter(), Counter()]
    witness = {}
    labels = {}
    ranks = {}
    previous = None
    for i in range(first, end + 1, 2):
        n, hops = i // 2, end - i
        g = (terminal_g >> hops) % 36
        grid_g = (-pow(4, (i - first) // 2, q)) % q
        require(g == 36 * grid_g // q, "exact finite Stoneham clock")
        b = tuple((terminal >> hops) % 36 for terminal in terminal_b)
        v = tuple((g + value + 1) % 36 for value in b)
        if previous is not None:
            g0, b0, v0 = previous
            dg = (g - 4 * g0) % 36
            dr = (b[0] - 4 * b0) % 36
            require(dg < 4 and dr < 4 and v[0] == (4 * v0 + dg + dr - 3) % 36, "rank dynamics")
        previous = g, b[0], v[0]
        ranks[i] = b[0]
        pairs = [normalized_pairs(g, value, pow(4, n, 9)) for value in b]
        for j, (label, _) in enumerate(pairs[0]):
            labels[i, j] = label
        for k, name in enumerate(ORIGINS):
            native[name, "full"] += pairs[k][0][0] == pairs[k][0][1]
            if i <= early:
                native[name, "early"] += pairs[k][0][0] == pairs[k][0][1]
            if k and v[k] != v[0]:
                witness.setdefault(name, (i, v[0], v[k]))
                difference[1][name] += 1
                if i <= early:
                    difference[0][name] += 1
        if q >= 243 and i <= early:
            require(v[4] == 0, "BA-268 early lift")
        for part in (0, 1) if i <= early else (1,):
            triples[part] += 3 <= v[0] % 12 <= 9
            vcounts[part][v[0]] += 1
    for rays in ({1, 3, 5, 7}, set(range(1, isqrt(q) + 1, 2))):
        for i, preview, residual in peeled_rows(first, end, t, unit, rays, slots, f[0]):
            peeled = cert_floor((preview, preview + residual), 36)
            require(peeled == terminal_b[0] >> (end - i) and peeled % 36 == ranks[i],
                    "absolute pending-ray rank disagrees with independent Taylor bracket")
    for i in range(end, first, -1):
        require(anchor == nums[i], "backward literal numerator")
        previous_head = F(anchor * den[i - 1], 2 * den[i]) - F(den[i - 1], 2 * i)
        require(previous_head.denominator == 1, "backward lattice")
        anchor = previous_head.numerator
    require(anchor == nums[first], "entry numerator")
    require(all(name in witness for name in ORIGINS[1:] if name != "BA-268" or lift),
            "missing packet V-word separation")
    for name, box in zip(ORIGINS[1:], remainders[1:]):
        if name != "BA-268":
            require(cert_floor(box, 36) % 36 != terminal_b[0] >> end, "prefix row zero separator")
    for h in (1, q // 9, q // 3, q - 1):
        v3, z = 1, h
        while z % 3 == 0:
            v3 += 1
            z //= 3
        lag = 4**h - 1
        b = q // gcd(q, lag)
        require(gcd(q, lag) == 3**v3 and b * 3**v3 == q, "arbitrary-lag denominator profile")
    print("q", q, "early/full native", [[native[name, part] for name in ORIGINS]
                                         for part in ("early", "full")],
          "three-match", [triples[p] for p in (0, 1)])
    print("  modal counts", [[counts[v] for v in MODAL] for counts in vcounts],
          "V mismatches", [[counts[name] for name in ORIGINS[1:]] for counts in difference])
    print("  first V witnesses", [witness.get(name) for name in ORIGINS[1:]])
    return transport(first, end, early, totals, remainders, log, lift, den, nums, labels, bits)


def screen(stages):
    digest = sha256()
    for region in range(2):
        def contrasts(stage, key):
            rates = stage[region]
            return tuple(rates["literal"][key] - rates[name][key] for name in ORIGINS[1:5])

        tally = Counter()
        survivors = []
        for key in sorted(stages[0][region]["literal"]):
            signs = tuple((x > 0) - (x < 0) for x in contrasts(stages[0], key))
            results = [all(s * x > 0 for s, x in zip(signs, contrasts(stage, key)))
                       for stage in stages]
            if not all(results[:2]):
                continue
            digest.update(f"{region} {key} {signs} {tuple(results[2:])}\n".encode("ascii"))
            if key.endswith(".diagonal"):
                if all(results[2:]):
                    survivors.append(key)
            else:
                tally[tuple(results[2:])] += 1
                require(not all(results[2:]), "unexpected carry or lag survivor")
        expect = ({(False, False): 18, (True, False): 2},
                  {(False, False): 13, (False, True): 4})
        require(tally == expect[region], "sealed transport screen counts")
        require(survivors == (["j0.diagonal", "j6.diagonal"],
                              ["j0.diagonal", "j3.diagonal", "j4.diagonal"])[region], "sealed diagonals")
        print("screen", region, sorted(tally.items()), "both holdouts", survivors)
    sealed = "240bfa813a55426cb37621877afaf98f09613761a18eaa2a481a83116f8522b3"
    require(digest.hexdigest() == sealed, "sealed screen rule names, signs or held-out outcomes")
    print("screen digest", digest.hexdigest())


def main():
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    audit()
    geometry()
    stages = [packet(q) for q in PACKETS]
    screen(stages[1:])
    print("Finite certificate only; native recurrence and the literal discrepancy gap are open.")


if __name__ == "__main__":
    main()
