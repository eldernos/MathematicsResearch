"""Exact same-row rank, entropy and odd-part peeling certificates for ln(2)."""

import ast
from collections import deque
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, lcm, prod
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            raise ValueError("division or removable assertion")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise ValueError("inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute)):
            name = node.id if isinstance(node, ast.Name) else node.attr
            if name in ("float", "complex"):
                raise ValueError("inexact constructor")


def floor(x):
    return x.numerator // x.denominator


def digit(x):
    return floor(4 * x) % 4


def rank_pairs(a, b, unit):
    return [(((a + 4 * k) // 3) % 4, ((b - 4 * k) // 9) % 4)
            for k in ((unit * j) % 9 for j in range(9))]


def match_count(pairs):
    return sum(l == c for l, c in pairs)


def geometry():
    reference = [0] * 16
    signatures = set()
    for b in range(36):
        g = F(71 - 2 * b, 72)
        pairs = rank_pairs((-1 - b) % 12, b, 1)
        require(pairs == [(digit(3 * (g + F(j, 9))), digit(-g - F(j, 9)))
                          for j in range(9)], "graph columns")
        l, c = pairs[0]
        reference[4 * l + c] += 1
        for a in range(12):
            k = (a + b + 1) % 12
            for unit in (1, 4, 7):
                pairs = rank_pairs(a, b, unit)
                actual = [(digit(3 * (F(a, 36) + F(unit * j, 9))),
                           digit(F(b, 36) - F(unit * j, 9))) for j in range(9)]
                require(pairs == actual, "left-closed boundary decoding")
                require(match_count(pairs) == min(k, 12 - k, 3), "multiplicity")
                if unit == 1:
                    signatures.add(tuple(pairs))
    require(reference == [0 if i % 5 == 0 else 3 for i in range(16)], "graph law")
    require(len(signatures) == 12*36, "nine-shift encoding loses rank information")
    reference_graph = sorted(((-b-1) % 12, b) for b in range(36))
    for fixed in (0, 12, 24):
        graph = []
        for g in range(36):
            # The midpoint offset stays off every rank boundary.
            b = floor(F(2*fixed-2*g-1, 2)) % 36
            graph.append((g % 12, b))
            require((g+b+1) % 36 == fixed, "missing fixed-point lift")
        require(sorted(graph) == reference_graph, "indistinguishable graph laws")


def log_bounds(x):
    """Natural logarithm enclosure by binary reduction and positive atanh series."""
    require(x > 0, "positive logarithm argument")
    exponent = 0
    while x < 1:
        x *= 2
        exponent -= 1
    while x > 2:
        x *= F(1, 2)
        exponent += 1

    def reduced(value):
        t = F(value - 1, value + 1)
        p = t
        total = 0
        for k in range(12):
            total += F(2 * p, 2 * k + 1)
            p *= t * t
        return total, total + F(2 * p, 25 * (1 - t * t))

    lo, hi = reduced(x)
    l2, u2 = reduced(F(2))
    terms = (exponent * l2, exponent * u2)
    return lo + min(terms), hi + max(terms)


def sign(x):
    return (x > 0) - (x < 0)


def metrics(counts):
    m = sum(counts)
    p = [F(v, m) for v in counts]
    q = [F(0) if i % 5 == 0 else F(1, 12) for i in range(16)]
    hit = sum(p[::5])
    tv = F(sum(abs(x - y) for x, y in zip(p, q)), 2)
    centered = sum((x - y) ** 2 for x, y in zip(p, q))
    require(centered == sum(x*x for x in p) - F(1, 12) + F(hit, 6), "collision identity")
    require(tv >= hit and F(tv*tv, 4) <= centered <= 2*tv*tv, "TV moments")
    rows = [sum(counts[i:i+4]) for i in range(0, 16, 4)]
    cols = [sum(counts[i::4]) for i in range(4)]
    collision = sum(F(v*v, m*rows[i//4]) for i, v in enumerate(counts) if v)
    require(collision >= hit**2 + F((1-hit)**2, 3), "sharp diagonal bound")
    cells = prod(v**v for v in counts)
    row_product = prod(v**v for v in rows)
    entropy_sign = sign(row_product - 3**m * cells)
    col_product = prod(v**v for v in cols)
    mi_sign = sign(3**m * m**m * cells - 4**m * row_product * col_product)
    require(not (hit == 0 and entropy_sign > 0), "entropy diagonal test")
    require(hit or col_product <= 3**m * cells, "reverse conditional entropy diagonal test")
    require(hit or len(set(rows)) > 1 or mi_sign >= 0, "uniform-label mutual information test")
    js_lo = js_hi = 0
    for x, y in zip(p, q):
        for value in (x, y):
            if value:
                lo, hi = log_bounds(F(2*value, x+y))
                js_lo += F(value*lo, 2)
                js_hi += F(value*hi, 2)
    # Positive-width certificates for the nontrivial samples. Equality in
    # the upper bound can occur for disjoint support (handled symbolically).
    if tv not in (0, 1):
        require(js_lo >= F(tv*tv, 2) and js_hi <= log_bounds(F(2))[0]*tv, "JS/Pinsker")
    if not hit and tv:
        kl_lo = sum(x * log_bounds(F(x, y))[0] for x, y in zip(p, q) if x)
        require(kl_lo >= 2 * tv**2, "off-diagonal KL/Pinsker")
    return hit, tv, collision, entropy_sign, mi_sign


def controls():
    def increment(weights):
        return [weights[(c-l) % 4] for l in range(4) for c in range(4)]

    cases = (
        ("fair-Cantor", increment((0, 1, 2, 1)), F(3, 8)),
        ("one-third", increment((0, 2, 1, 0)), F(5, 9)),
        ("digit-coupled", [int((c-l-(1 if l < 2 else 2)) % 4 < 2)
                           for l in range(4) for c in range(4)], F(1, 2)),
        ("BA268-limit", increment((0, 1, 1, 1)), F(1, 3)),
    )
    for name, counts, expected in cases:
        p, tv, collision, entropy, mi = metrics(counts)
        require(p == 0 and collision == expected and entropy == -int(tv > 0), name)
        print(name, "native counts", counts, "TV K H-sign I-sign", tv, collision, entropy, mi)
    # A rare hit makes forward KL infinite even at arbitrarily small TV.
    counts = increment((0, 100, 100, 100))
    counts[0], counts[1] = 1, 99
    require(metrics(counts)[:2] == (F(1, 1200), F(1, 1200)), "singular KL example")


def is_core(m):
    if m < 3:
        return False
    while m % 3 == 0:
        m //= 3
    return m == 1


def odd_part(m):
    return m // (m & -m)


def atanh_bracket(bits):
    scale = 1 << bits
    denominator_power = 3
    k = 0
    head = 0
    while denominator_power <= 4*scale:
        head += (2*scale) // ((2*k+1) * denominator_power)
        denominator_power *= 9
        k += 1
    # Each floor costs < 1. The scaled geometric remainder is < 1.
    return head, head+k+1


def rank_from_bracket(lo, hi, scale, i):
    low = ((36*lo) << i) // scale
    high = ((36*hi) << i) // scale
    require(low == high, "independent rank bracket straddles a boundary")
    return low % 36


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def ba_translation(q, lo, hi, scale):
    s = q+1
    grid = lcm(*range(1, (s+2)//3+1))
    for divisor in (2, 3, 5, 7):
        while grid % divisor == 0:
            grid //= divisor
    low = ((2*grid*lo << s) + scale) // (2*scale)
    high = ((2*grid*hi << s) + scale) // (2*scale)
    require(low == high, "BA grid rounding")
    multiple = 9 * prod(p for p in range(s+1, 3*q) if prime(p))
    z = multiple * ((-low * pow(multiple, -1, grid)) % grid)
    require(z % multiple == 0 and (z+low) % grid == 0, "CRT origin")
    return F(z, (1 << s)*grid)


def peeling(q, bits, rays):
    """One absolute complement prefix and exact activation events on the packet."""
    s, e, guard = q+1, 3*q-1, q.bit_length()
    denominator = lcm(*rays)
    complement = 0
    initial = 0
    activations = {}
    excluded = set()
    selected = []
    anchor = bits + bits.bit_length()
    future = {d: deque() for d in rays}
    for m in range(1, bits+1):
        if is_core(m):
            continue
        d = odd_part(m)
        if d not in rays:
            complement += (1 << (bits-m)) // m
            continue
        t = m + (m & -m).bit_length()-1
        selected.append((m, t))
        if t > s:
            future[d].append((m, t, (denominator // d) << (anchor-t)))
        if t <= s:
            initial += (denominator // d) << (s-t)
        elif t <= e:
            activations[t] = activations.get(t, 0) + denominator // d
        excluded.update(range(max(s, m-guard), min(e+1, t)))
    numerator = initial
    pending = 0
    for i in range(s, e+1):
        if i > s:
            numerator = 2*numerator + activations.get(i, 0)
        if i % 2 == 0:
            approximate = F(numerator, denominator) + F(complement, 1 << (bits-i))
            rounding = F(bits+1, 1 << (bits-i))
            budget = rounding + F(1, (1 << guard)*(i+guard+1))
            while pending < len(selected) and selected[pending][1] <= i:
                pending += 1
            first = selected[pending][0] if pending < len(selected) else bits+1
            adaptive = rounding + F(1 << max(i-first+1, 0), first << max(first-i-1, 0))
            pending_weight = 0
            second = bits+1
            for queue in future.values():
                while queue and queue[0][1] <= i:
                    queue.popleft()
                if queue:
                    pending_weight += queue[0][2]
                if len(queue) > 1:
                    second = min(second, queue[1][0])
            preview = approximate + F(pending_weight, denominator << (anchor-i))
            residual = rounding + F(1 << max(i-second+1, 0), second << max(second-i-1, 0))
            require(second >= min(bits+1, 2*(i-i.bit_length())), "second pending slot")
            yield i, i in excluded, approximate, budget, adaptive, preview, residual


def packet(q, digest):
    s, w, e = q+1, 2*(5*q//8), 3*q-1
    bits = 4*q + 96 + 4*q.bit_length()
    scale = 1 << bits
    xlo, xhi = atanh_bracket(bits)
    core_slots = [m for m in range(1, bits+1) if is_core(m)]
    slo = sum((1 << (bits-m)) // m for m in core_slots)
    shi = slo + len(core_slots) + 1
    rlo, rhi = xlo-shi, xhi-slo
    translated = ba_translation(q, xlo, xhi, scale) if q >= 243 else None
    records = []
    for i in range(s, e+1, 2):
        g = rank_from_bracket(slo, shi, scale, i)
        b = rank_from_bracket(rlo, rhi, scale, i)
        unit = pow(4, i//2, 9)
        pairs = rank_pairs(g % 12, b, unit)
        m = match_count(pairs)
        k = (g+b+1) % 36
        require(m == min(k%12, (-k)%12, 3), "literal rank identity")
        if translated is not None and i <= w:
            moved = (translated*(1 << i)) % 1
            tlo = 36*(F(rlo, 1 << (bits-i))+moved)
            thi = 36*(F(rhi, 1 << (bits-i))+moved)
            require(floor(tlo) == floor(thi), "BA rank ambiguity")
            rank = floor(tlo) % 36
            require((g+rank+1) % 36 == 0 and match_count(rank_pairs(g, rank, unit)) == 0,
                    "BA all nine shifts or fixed-point lift")
        records.append((i, g, b, pairs, k, m))

    for end in (w, e):
        sample = [r for r in records if r[0] <= end]
        mult = [sum(r[5] == m for r in sample) for m in range(4)]
        lift = [sum(r[4] == t for r in sample) for t in (0, 12, 24)]
        print("q end rows multiplicities fixed-lifts", q, end, len(sample), mult, lift)
        for j in range(9):
            cells = [0] * 16
            for row in sample:
                l, c = row[3][j]
                cells[4*l+c] += 1
            digest.update((",".join(map(str, cells))+"\n").encode("ascii"))
            p, tv, collision, ent, mi = metrics(cells)
            print(" j", j, cells, "p TV K H-sign I-sign", p, tv, collision, ent, mi)

    for rays in ({1, 5, 7}, set(range(1, isqrt(q)+1, 2))):
        excluded = ambiguous = stable_hits = 0
        adaptive_ambiguous = adaptive_hits = 0
        preview_ambiguous = preview_hits = 0
        for predicted, literal in zip(peeling(q, bits, rays), records, strict=True):
            i, bad, approx, budget, adaptive, preview, residual = predicted
            require(i == literal[0], "different peeling starts")
            require(preview < F(rhi, 1 << (bits-i)) and
                    F(rlo, 1 << (bits-i)) < preview+residual, "one pending term per ray")
            if floor(36*preview) != floor(36*(preview+residual)):
                preview_ambiguous += 1
            else:
                require(floor(36*preview) % 36 == literal[2], "one-term lookahead rank")
                preview_hits += int(literal[3][0][0] == literal[3][0][1])
            a = floor(36*approx)
            require(approx < F(rhi, 1 << (bits-i)) and
                    F(rlo, 1 << (bits-i)) < approx+adaptive, "absolute adaptive enclosure")
            if a != floor(36*(approx+adaptive)):
                adaptive_ambiguous += 1
            else:
                require(a % 36 == literal[2], "adaptive rank")
                adaptive_hits += int(literal[3][0][0] == literal[3][0][1])
            if translated is not None and i <= w:
                moved = (translated * (1 << i)) % 1
                low = floor(36*(approx+moved))
                if low == floor(36*(approx+moved+adaptive)):
                    require((literal[1]+low+1) % 36 == 0, "peeled translated complement")
            if bad:
                excluded += 1
                continue
            require(adaptive <= budget, "guard did not cover first pending slot")
            # Independently reconstructed logarithm/core bracket must overlap
            # the one-sided peeling bracket, even before reduction modulo one.
            require(approx < F(rhi, 1 << (bits-i)) and
                    F(rlo, 1 << (bits-i)) < approx+budget, "signed absolute tail budget")
            a, b = floor(36*approx), floor(36*(approx+budget))
            if a != b:
                ambiguous += 1
                continue
            require(a % 36 == literal[2], "stable peeled rank")
            stable_hits += int(literal[3][0][0] == literal[3][0][1])
        bound = 3 * len(rays) * (q.bit_length() + (e+q.bit_length()).bit_length()+1)
        require(excluded <= bound, "exceptional-row bound")
        print(" peel rays excluded ambiguous stable-native adaptive-ambiguous adaptive-native",
              len(rays), excluded, ambiguous, stable_hits, adaptive_ambiguous, adaptive_hits)
        print(" one-pending-term ambiguous native", preview_ambiguous, preview_hits)


def main():
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    audit(Path(__file__).read_bytes())
    for sample in ("x=1.0", "x=1j", "float(1)", "complex(1)", "x/=2", "x=1/2", "assert x"):
        try:
            audit(sample)
        except ValueError:
            continue
        raise ValueError("audit missed " + sample)
    geometry()
    controls()
    digest = sha256()
    for q in (9, 27, 81, 243, 729, 2187):
        packet(q, digest)
    actual = digest.hexdigest()
    require(actual == "174ce9fedeaaa7f4777e8ddaa268c1b533da0fc322e15ec733490ea598cc6b12",
            "independent Phase 60 table digest")
    print("verified 108 same-row tables; SHA-256", actual)


if __name__ == "__main__":
    main()
