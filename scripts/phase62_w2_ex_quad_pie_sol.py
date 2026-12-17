"""Exact finite checks for Phase 62 Wave II's quadratic, pi, and e exchange."""

import ast
from fractions import Fraction as Q
from math import isqrt, lcm
from pathlib import Path
import sys


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def audit(source):
    forbidden = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Assert):
            raise ValueError("assert")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            raise ValueError("inexact literal")
        if isinstance(node, ast.Div):
            raise ValueError("true division")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise ValueError("negative exponent")
        if isinstance(node, ast.Name) and node.id in forbidden:
            raise ValueError("forbidden name")
        if isinstance(node, ast.Attribute) and node.attr in forbidden:
            raise ValueError("forbidden attribute")


def check_audit():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source and source.endswith(b"\n"), "source line endings")
    audit(source)
    failures = (
        "1.0", "1j", "float(1)", "x.complex(1)", "eval('0')", "exec('0')",
        "compile('0', '', 'eval')", "x /= 2", "1 / 2", "2 ** -1", "assert False",
    )
    for specimen in failures:
        try:
            audit(specimen)
        except ValueError:
            continue
        raise ArithmeticError(("audit accepted", specimen))
    return len(failures)


def energy_margins():
    cap, mass = Q(47, 50), Q(8, 5)
    rules = (
        (Q(3, 4), Q(7, 10), Q(1, 4), Q(63, 100), Q(4, 5), Q(123, 200), Q(1, 2)),
        (Q(4, 5), Q(3, 5), Q(1, 5), Q(18, 25), Q(17, 20), Q(18, 25), Q(4, 9)),
        (Q(9, 10), Q(1, 2), Q(7, 50), Q(9, 10), Q(19, 20), Q(87, 100), Q(37, 100)),
    )
    margins = []
    for a, b, q, sigma, high, low, cut in rules:
        require(a**2 > cap**2 * sigma and b**2 > 2 * q * cap**2, "sum locations")
        require(high**2 > sigma and low**2 < sigma - q and cut**2 <= q, "square roots")
        gap = a + b * Q(1, 2) - mass * (high - low) - mass * (1 - cut)
        require(gap > 0, "disjoint high-point capacity")
        margins.append(gap)

    a = rules[0][0]
    require(2 * a <= mass <= 3 * a, "small entries fill two slots")
    cap_squares = [2 * a**2 + (mass - 2 * a)**2]
    tops = (rules[1][0], rules[2][0], cap)
    for (left, other, *_), right in zip(rules, tops):
        require(other <= mass - right and mass - left <= 2 * other, "other entries fill one slot")
        cap_squares.append(max(a**2 + other**2 + (mass - a - other)**2
                               for a in (left, right)))
    macro = Q(59, 50)
    require(max(cap_squares) == macro, "macroscopic energy")
    abel_fifth = Q(2, 3)**5 * Q(1, 40**4 * 9 * 8)
    require(abel_fifth < Q(1, 67)**5, "Abel cost")
    long_budget = Q(11, 200)
    total_budget = long_budget + mass * Q(1, 100)
    slack = (Q(87, 50) - macro)**4 - 16 * mass**2 * (Q(1, 67) + 4 * total_budget)**5
    require(slack == Q(599611688672412176, 1030063710784912109375), "long-budget slack")
    return f"energy margins={','.join(map(str, margins))} macro={macro} long={long_budget} slack={slack}"


def polynomial(h, c, word, scale):
    return word * word - h * word * scale + c * scale * scale


def root_prefix(h, c, depth):
    radicand = h * h - 4 * c
    return ((h << depth) - isqrt(radicand << (2 * depth)) - 1) // 2


def bits(word, depth):
    return [0] + [word >> k & 1 for k in range(depth - 1, -1, -1)]


def signed_carries(h, c, digits):
    columns = [0]
    carries = [-c]
    for m in range(1, len(digits)):
        r = sum(digits[i] * digits[m - i] for i in range(1, m))
        columns.append(r)
        carries.append(2 * carries[-1] - r + h * digits[m])
    return columns, carries


def quadrant():
    depth = 512
    for h, c, expected_zeros in ((4, 2, [1, 4, 6, 9, 10]), (3, 1, [5, 12, 21])):
        word = root_prefix(h, c, depth)
        digits = bits(word, depth)
        columns, carries = signed_carries(h, c, digits)
        points = [j for j, bit in enumerate(digits) if bit]
        zeros = [m for m, carry in enumerate(carries) if carry == 0]
        require(zeros == expected_zeros, "literal zero positions")
        head, low_square, ones = 0, 0, 0
        for m, (digit, r, carry) in enumerate(zip(digits, columns, carries)):
            head, low_square = 2 * head + digit, 2 * low_square + r
            ones += digit
            scale = 1 << m
            defect = polynomial(h, c, head, scale)
            require(head == root_prefix(h, c, m), "independent dyadic floor")
            require(defect > 0 > polynomial(h, c, head + 1, scale), "root sign bracket")
            old_tail = head * head - scale * low_square
            require(old_tail >= 0 and (not ones or old_tail < scale * ones), "old-pair tail")
            require(scale * carry == old_tail - defect, "global carry identity")
            require(-h < carry < ones, "literal invariant")
        eligible = passing = total = 0
        for k, (p, right) in enumerate(zip(points, points[1:]), 1):
            gap = right - p
            if gap < 3:
                continue
            eligible += 1
            lookahead = (k - 1).bit_length()
            old = set(points[:k])
            score = columns[right] + 2 * columns[right - 1] + 4 * columns[right - 2]
            for j in range(1, lookahead + 1):
                score = 2 * score + sum((right + j - i) in old for i in old)
            gate = (1 << lookahead) < score < (7 << lookahead)
            require(gate == (carries[right - 3] == 0), "literal old-column gate")
            passing += gate
            if gate:
                last = max(j for j in range(right - 2) if columns[j] or j == 0)
                weight = right - 2 - max(last, p)
                require(weight == sum(carries[m] == 0 for m in range(p, right - 2)),
                        "literal zero run")
                total += weight
        require(all(carry != 0 for carry in carries[points[-1]:]), "terminal gap adds no weight")
        require(total == 1, "literal measured gate weight")
        yield f"quadratic H={h} depth={depth} eligible={eligible} passes={passing} G={total} zeros={zeros}"


def control_exits():
    pi_low = bbp_term(0)
    pi_high = pi_low + Q(1, 64)
    for j, index in ((2, 1), (3, 3), (5, 9), (6, 14)):
        require(index < pi_low * Q(j * j, 8) < pi_high * Q(j * j, 8) < index + 1,
                "control baseline positions")
    fixtures = (
        ("planted", 4, 2, 10, (1, 4, 6, 8, 9), -4),
        ("planted", 3, 1, 8, (2, 3, 7, 8), 5),
        ("BA-285", 4, 2, 3, (1, 3), 2),
        ("BA-285", 3, 1, 1, (1,), 1),
    )
    for name, h, c, m, points, expected in fixtures:
        prefix = sum(1 << (m - p) for p in points)
        require(prefix != root_prefix(h, c, m), "off-root cylinder")
        _, carries = signed_carries(h, c, bits(prefix, m))
        exit_test = lambda carry, ones: carry <= -h or carry >= max(1, ones)
        require(carries[-1] == expected and exit_test(expected, len(points)), "signed exit")
        require(all(not exit_test(carries[j], sum(p <= j for p in points)) for j in range(m)),
                "first exit")
        extra = 8
        for suffix in range(1 << extra):
            digits = bits((prefix << extra) + suffix, m + extra)
            _, extension = signed_carries(h, c, digits)
            require(all(exit_test(extension[j], sum(digits[:j + 1])) for j in range(m, m + extra + 1)),
                    "continued signed exit")
        yield f"control={name} H={h} exit={m} T={expected} S={len(points)} suffixes={1 << extra}"


def bbp_term(n):
    return Q(4, 8 * n + 1) - Q(2, 8 * n + 4) - Q(1, 8 * n + 5) - Q(1, 8 * n + 6)


def floor(value):
    return value.numerator // value.denominator


def prime_to_three(whole):
    while whole % 3 == 0:
        whole //= 3
    return whole


def pi_mesh(n, k, head, denominator):
    require(denominator % 2 and (head * denominator).denominator == 1, "odd BBP grid")
    power = denominator // prime_to_three(denominator)
    require(power > 16**(2 * k), "pi mesh spacing")
    step = Q(16, power)
    tails = [bbp_term(n + j) for j in range(1, 2 * k)]
    denominators = [denominator]
    for tail in tails:
        denominators.append(lcm(denominators[-1], tail.denominator))
    prime_parts = [prime_to_three(value) for value in denominators]
    beta = Q(1, 64 * (n + 1)**2)
    for word in range(16**k):
        cell = 0
        for j in reversed(range(k)):
            cell = 256 * cell + 16 * (word >> (4 * j) & 15) + 4
        scale = 16**(2 * k - 1)
        left, right = Q(cell, scale), Q(cell + 1, scale)
        shift = step * (floor((left - head) * Q(power, 16)) + 1)
        translated, native = head + shift, head
        require(left < translated and translated + beta < right, "guarded cylinder mesh")
        for j, (row_denominator, whole) in enumerate(zip(denominators, prime_parts)):
            change = (translated - native) * row_denominator
            require(change.denominator == 1 and change.numerator % (16 * whole) == 0,
                    "transported prime-to-three residue")
            if j % 2 == 0:
                phase = translated % 16
                digit = word >> (4 * (k - 1 - j // 2)) & 15
                require(digit + Q(1, 8) <= phase <= digit + Q(3, 8), "guarded BBP digit")
                require(floor(phase + Q(1, 2)) % 2 == digit % 2, "rounded parity")
            if j + 1 < 2 * k:
                translated, native = 16 * translated + tails[j], 16 * native + tails[j]
    return f"pi n={n} even_rows={k} patterns={16**k} mesh_denominator={power}"


def pi_examples():
    denominator, head = 1, Q()
    for j in range(129):
        slot = bbp_term(j)
        head = 16 * head + slot
        denominator = lcm(denominator, slot.denominator)
    yield pi_mesh(128, 1, head, denominator)
    # A synthetic old numerator permits a two-row fiber check with the true
    # slot denominators and BBP recursion, without a second large literal scan.
    n = 66430
    denominator = bbp_term(n).denominator
    yield "synthetic " + pi_mesh(n, 2, Q(31, denominator), denominator)


def e_geometry():
    require(17**8 < 2 * 16**8 and 10**8 > 2 * 9**8, "e rational eighth-root brackets")
    cases = 0
    for u in range(2, 66):
        lag = (7 * u) // 8
        exponent = 8 * (lag + 1) - 7 * u
        require(1 <= exponent <= 8, "first possible lag")
        for restart in range(5, 13):
            w = 1 << restart
            c = (w + 2) // 3
            require(w <= 3 * c < 2 * w, "first-hit integer")
            require((3 * c)**8 < w**8 * (1 << exponent), "inside strict departure clip")
            cases += 1
    # K=4, u=9, and the first possible lag give a nonempty band
    # whose upper endpoint is below 160/27, still clear of 6.
    u, w = 9, 16
    lag = 7 * u // 8
    v = u + lag + 4
    require(8 * (lag + 1) - 7 * u == 1 and v >= 8, "K=4 example")
    require(Q(2, 3 * 128) < min(Q(w, 3) - 5, 6 - Q(160, 27)), "K=4 clearance")
    return f"e first_lag_cases={cases} K=5..12 K=4_empty_integer_window=(u={u},v={v})"


def main():
    rows = [f"AST rejected={check_audit()}", energy_margins(), *quadrant(), *control_exits(),
            *pi_examples(), e_geometry()]
    sys.stdout.buffer.write(("\n".join(rows) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
