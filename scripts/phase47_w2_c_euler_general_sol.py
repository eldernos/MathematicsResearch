#!/usr/bin/env python3
"""Integer replay for the Phase 47 Wave 2 Euler cube audit and coverage bounds."""

import ast
from math import gcd
from pathlib import Path


def require(condition, context):
    if not condition:
        raise RuntimeError(context)


def tri(n):
    return n * (n + 1) // 2


def coefficient(n):
    return -(2 * n + 1) if n % 2 else 2 * n


def radix_string(value, base, width):
    if base == 2:
        return format(value, f"0{width}b")
    if base == 10:
        # Convert only small chunks to strings, even for very wide prefixes.
        chunks = []
        while width:
            places = min(18, width)
            value, chunk = divmod(value, 10**places)
            chunks.append(format(chunk, f"0{places}d"))
            width -= places
        return "".join(reversed(chunks))
    digits = bytearray(width)
    for index in range(width - 1, -1, -1):
        value, digit = divmod(value, base)
        digits[index] = 48 + digit
    return digits.decode("ascii")


def bracket_prefix(base, width):
    """Scale consecutive exact alternating sums to certify one prefix."""
    n = 1
    numerator = base - 3
    while tri(n) < width + 24:
        n += 1
        numerator = numerator * base**n + (-1)**n * (2 * n + 1)
    successor = numerator * base**(n + 1) + (-1)**(n + 1) * (2 * n + 3)
    left = numerator // base**(tri(n) - width)
    right = successor // base**(tri(n + 1) - width)
    require(left == right, ("bracket ambiguous", base, width))
    return radix_string(left, base, width)


def block_value(base, n):
    if base == 2 and n == 1:
        return 0
    return coefficient(n) % base**n


def block_prefix(base, width):
    pieces = []
    n = 0
    while tri(n) < width:
        n += 1
        pieces.append(radix_string(block_value(base, n), base, n))
    return "".join(pieces)[:width]


def prefix_threshold(digits, base, width, stride=1, phase=0):
    modulus = base**width
    seen = bytearray(modulus)
    missing = modulus
    code = 0
    for end, digit in enumerate(digits, 1):
        code = (base * code + ord(digit) - 48) % modulus
        if end >= width and (end - width) % stride == phase and not seen[code]:
            seen[code] = 1
            missing -= 1
            if missing == 0:
                return end
    return None


def signed_piece(base, n, offset, width):
    """Extract an interior piece without computing large radix powers."""
    a = 0 if base == 2 and n == 1 else coefficient(n)
    if offset >= abs(a).bit_length():
        quotient = -1 if a < 0 else 0
    else:
        quotient = a // base**offset
    return quotient % base**width


def ending_code(base, width, n, offset):
    """Read a window backwards, consuming full earlier blocks when needed."""
    code = 0
    place = 1
    while width:
        count = min(width, n - offset)
        code += place * signed_piece(base, n, offset, count)
        place *= base**count
        width -= count
        n -= 1
        offset = 0
    return code


def structured_threshold(base, width, max_block, stride=1, phase=0):
    modulus = base**width
    seen = bytearray(modulus)
    missing = modulus
    for n in range(1, max_block + 1):
        start = tri(n - 1)
        top = tri(n)
        seam_stop = min(width - 1, n)
        for s in range(max(1, width - start), seam_stop + 1):
            end = start + s
            if (end - width) % stride == phase:
                code = ending_code(base, width, n, n - s)
                if not seen[code]:
                    seen[code] = 1
                    missing -= 1
                    if not missing:
                        return end
        # All offsets at or beyond this cutoff give the same extreme code.
        # Visit the earliest phase-compatible one, then every smaller offset.
        cutoff = abs(coefficient(n)).bit_length()
        residue = (top - width - phase) % stride
        last_offset = n - width - (n - width - residue) % stride
        representative = cutoff + (residue - cutoff) % stride
        first_offset = min(last_offset, representative)
        for offset in range(first_offset, -1, -stride):
            end = top - offset
            if offset == representative:
                end = top - last_offset
            code = signed_piece(base, n, offset, width)
            if not seen[code]:
                seen[code] = 1
                missing -= 1
                if not missing:
                    return end
    return None


def cover_binary(width, code):
    midpoint = 1 << (width - 1)
    modulus = 2 * midpoint
    tau = (width + 3) // 2
    sigma = (width + 2) // 2
    complement = modulus - 1 - code
    if code < tau or complement < sigma:
        g = 0
        while 1 << (g + 1) < width + g + 4:
            g += 1
        odd = code >= tau
        t = complement if odd else code
        return (t + 1) * (1 << (g + 1)) - 2 + odd, g + 2
    if code < midpoint - 5:
        return 2 * code, 2
    if code > midpoint + 4:
        return 2 * complement + 1, 2
    d = code - midpoint
    if d % 2 == 0:
        return code, 1
    if d in (-3, 1):
        return complement // 2, 0
    if d == -5:
        return 2 * code, 2
    if d == -1:
        return 2 * width + 1, width + 2
    n = (1 << (width - 4)) + 1
    return n, n - 2


def hard_code(width, tail):
    return (1 << (width - 1)) - (1 << tail) - 1


def type_a(width, tail):
    return [
        n for n in range(3, 2 * width + 5, 2)
        if n - (2 * n).bit_length() == width - 2 - tail
        and bin(2 * n)[2:].startswith("1" + "0" * tail)
    ]


def audit_binary():
    prefix = bracket_prefix(2, 1 << 21)
    require(prefix == block_prefix(2, len(prefix)), "binary bracket comparison")
    require(prefix[:28] == "0000011000101010011001110001", "early binary digits")
    require("1011" not in prefix[:31], "binary L=4 necessary prefix")
    endpoints = (6, 8, 24, 43, 251, 1483, 7019, 28439, 126251, 514603, 2077739,
                 8349739, 33476651, 134062123, 536297623, 2146861099, 8587640983,
                 34357248043)
    for width, expected in enumerate(endpoints, 1):
        require(structured_threshold(2, width, 1 << (width + 2)) == expected,
                ("binary structured threshold", width))
        if width <= 11:
            require(prefix_threshold(prefix, 2, width) == expected,
                    ("binary direct threshold", width))
        if width >= 5:
            modulus = 1 << width
            require(tri(modulus - 18) - 2 <= expected <= tri(modulus - 10) - 2,
                    ("binary sandwich", width))
    for width in range(8, 65):
        modulus = 1 << width
        midpoint = modulus // 2
        if width <= 16:
            codes = range(modulus)
        else:
            edge = width + 4
            codes = sorted(set(range(edge)) | set(range(modulus - edge, modulus))
                           | set(range(midpoint - 6, midpoint + 6)))
        for code in codes:
            n, offset = cover_binary(width, code)
            end = tri(n) - offset
            is_last = code == midpoint - 5
            require(0 <= offset < n and width <= end and n >= 2
                    and ending_code(2, width, n, offset) == code
                    and n <= modulus - 11 + is_last
                    and end <= tri(modulus - 10) - 2,
                    ("binary covering row", width, code, n, offset))

    for width in range(3, 35):
        regular = width + (4 * width - 1).bit_length()
        for n in range(regular, regular + 120):
            for s in range(1, width):
                suffix = ending_code(2, 3, n, n - s)
                if s == 1:
                    require(suffix == (1 if n % 2 else 2), ("binary seam s=1", width, n))
                else:
                    require(suffix % 4 == (3 if n % 2 else 0), ("binary seam s>=2", width, n))

    for width in range(5, 101):
        types = []
        for tail in (2, 3):
            if width < tail + 3:
                continue
            word = format(hard_code(width, tail), f"0{width}b")
            hits = []
            for n in range(2, 4 * width + 25):
                for s in range(1, min(width - 1, n) + 1):
                    end = tri(n - 1) + s
                    if end >= width and prefix[end - width:end] == word:
                        hits.append((n, s))
            expected = [(n, width - 1) for n in type_a(width, tail)]
            require(hits == expected, ("seam classification", width, tail, hits, expected))
            types.append(bool(expected))
        require(not all(types), ("simultaneous exceptional types", width))

    for width in range(6, 15):
        modulus = 1 << width
        desired = {hard_code(width, tail) for tail in (2, 3)}
        hits = set()
        for n in range(width, modulus + 1):
            cutoff = min(n - width, (2 * n + 1).bit_length())
            for h in range(cutoff + 1):
                if signed_piece(2, n, h, width) in desired:
                    hits.add((n, h))
        require(hits == {(modulus - 10, 2), (modulus - 18, 2)},
                ("interior hard words", width, hits))
    require(signed_piece(2, 28, 3, 5) == hard_code(5, 3),
            "sharp common lower width for the interior classification")
    # Integer ingredients of the logarithm bound and its smallest endpoint.
    require(2 * 251 * 25 > (5 * 32 - 88)**2, "corollary L=5 endpoint")
    for width in range(6, 129):
        m = 1 << width
        require(50 * (tri(m - 18) - 2) > (5 * m - 88)**2,
                ("corollary displacement", width))
    require(140**2 < 2 * 99**2 and 140 * 842 * 45 > 44 * 99 * 1215,
            "corollary rational logarithm bound")
    print("PASS binary coverage rows, interior hits, seams, and endpoint certificates")


def supported_divisor(base, stride):
    rest = 4 * stride
    result = 1
    while (factor := gcd(rest, base)) > 1:
        rest //= factor
        result *= factor
    return result


def phase_hit(base, width, stride, phase, code, c=0):
    smooth = supported_divisor(base, stride)
    h = 0
    power = 1
    while power % smooth:
        h += 1
        power *= base
    h += (tri(c) - phase - width - h) % stride
    power = base**h
    modulus = base**width
    first = width + h + (c - width - h) % (2 * stride)
    period = power * modulus // smooth
    step = 4 * stride if not c % 2 else -4 * stride
    origin = coefficient(first)
    target = code * power + (origin - code * power) % smooth
    index = ((target - origin) // smooth * pow(step // smooth, -1, period)) % period
    n = first + 2 * stride * index
    end = tri(n) - h
    require(n >= width + h and (base != 2 or n >= 2) and (end - width) % stride == phase
            and signed_piece(base, n, h, width) == code,
            ("progression hit", base, stride, phase, width, code, c, n, h))
    return end, n, h, period


def audit_radices_and_phases():
    for base in (3, 4, 5, 6, 10):
        require(bracket_prefix(base, 16_000) == block_prefix(base, 16_000),
                ("general bracket comparison", base))
    cases = ((2, 1, 9), (3, 1, 7), (4, 1, 4), (5, 1, 3), (6, 1, 3),
             (10, 1, 2), (2, 2, 9), (2, 3, 9), (2, 4, 9), (3, 2, 6))
    for base, stride, max_width in cases:
        smooth = supported_divisor(base, stride)
        h0 = 0
        while base**h0 % smooth:
            h0 += 1
        h_max = h0 + stride - 1
        coarse_constant = 2 * stride * base**h_max // smooth + h_max + 1
        end_values = []
        for width in range(1, max_width + 1):
            modulus = base**width
            for phase in range(stride):
                # Minimize the constructive bound over all parity classes.
                plans = []
                for c in range(2 * stride):
                    _, _, h, period = phase_hit(base, width, stride, phase, 0, c)
                    plans.append((width + h + 2 * stride * period - 1, c))
                cap, c = min(plans)
                for code in range(modulus):
                    _, n, _, _ = phase_hit(base, width, stride, phase, code, c)
                    require(n <= cap, ("progression cap", base, stride, phase, width, code))
                minimal = structured_threshold(base, width, cap, stride, phase)
                inverse_constant = 8 if base == 2 else base**5
                require(minimal is not None and minimal <= tri(cap)
                        and tri(cap) <= (coarse_constant * modulus)**2
                        and inverse_constant * minimal >= modulus**2,
                        ("general coverage threshold", base, stride, phase, width, minimal))
                if minimal <= 16_000:
                    direct = bracket_prefix(base, minimal)
                    require(prefix_threshold(direct, base, width, stride, phase) == minimal,
                            ("independent direct threshold", base, stride, phase, width))
                if width == max_width:
                    end_values.append(minimal)
        print(f"PASS base={base}, stride={stride}, widths=1..{max_width}, final ends={end_values}")


def audit_sharp_constants():
    # Check the ternary residue-table entries using coefficient intervals.
    tables = {
        1: ((0, 2, True, True), (3, 3, True, True), (2, 0, True, True), (1, 1, False, False)),
        3: ((0, 0, True, True), (1, 3, True, False), (2, 2, True, True), (3, 1, False, True)),
    }
    for m, table in tables.items():
        for v, row in enumerate(table):
            w = m - 1 - v
            even_wrap = next(j for j in range(4) if (v + j * m) % 4 == 0)
            odd_wrap = next(j for j in range(4) if (w + j * m) % 4 == 2)
            even_one = any((3 * v + k) % 4 == 0 for k in range(3))
            odd_one = any((3 * w + k) % 4 == 2 for k in range(3))
            require(row == (even_wrap, odd_wrap, even_one, odd_one),
                    ("ternary residue table", m, v))
    for width in range(8, 14):
        modulus = 3**width
        center = modulus // 2 if width % 2 == 0 else (4 * modulus) // 5
        residue = 7 if width % 2 == 0 else 1
        v = center - (center - residue) % 12
        require(v % 3 == 1 and v % 4 == (3 if width % 2 == 0 else 1),
                ("ternary witness residues", width))
        best = 10 * modulus
        for factor in (1, 3, 9, 27):
            for parity, u in enumerate((v, modulus - 1 - v)):
                for wrap in range(4):
                    lo = factor * (u + wrap * modulus)
                    coefficient_value = lo + (2 * parity - lo) % 4
                    if coefficient_value < lo + factor:
                        best = min(best, coefficient_value // 2)
        numerator, denominator = (3, 4) if width % 2 == 0 else (9, 10)
        require(abs(denominator * best - numerator * modulus) <= 120 * denominator,
                ("ternary interior witness scale", width, best))

    misses = {2: (5, 6), 4: (5, 11, 6, 6)}
    for stride, residues in misses.items():
        h_star = (4 * stride).bit_length() - 1
        for p, v in enumerate(residues):
            for h in range(h_star):
                mask = (4 * stride) >> h
                for c in range(2 * stride):
                    if (tri(c) - p - h) % stride == 0:
                        q = coefficient(c) // (1 << h)
                        require((q - v) % mask != 0,
                                ("small binary stride offsets", stride, p, h, c, v))
    print("PASS ternary parity and binary stride residue certificates")


def main(source=None):
    if source is None:
        source = Path(__file__).read_text(encoding="utf-8")
    syntax = ast.parse(source)
    require(not any(isinstance(node, ast.Assert) or
                    (isinstance(node, ast.Constant) and isinstance(node.value, float))
                    for node in ast.walk(syntax)),
            "floating-point literal or disabled assertion in certificate")
    audit_binary()
    audit_radices_and_phases()
    audit_sharp_constants()
    print("PASS all Phase 47 Wave 2 Euler cube checks")


if __name__ == "__main__":
    main()
