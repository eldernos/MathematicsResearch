"""Exact finite checks for Phase 53 W2-Ex-Q. Run with -I -B and -I -B -O.

Stdlib only; integers and Fraction; no floats, no true division, no assert.
"""

import ast
from fractions import Fraction
from math import comb, isqrt
import sys


def require(condition, context):
    if not condition:
        raise RuntimeError(context)


def audit_source():
    with open(__file__, encoding="utf-8") as source:
        tree = ast.parse(source.read(), filename=__file__)
    allowed_modules = {"ast", "fractions", "math", "sys"}
    forbidden_names = {"float", "complex", "eval", "exec", "__import__"}
    for node in ast.walk(tree):
        require(not isinstance(node, (ast.Assert, ast.Div)), "assert or true division")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in {"float", "complex"}, "inexact literal")
        if isinstance(node, ast.Name):
            require(node.id not in forbidden_names, "forbidden constructor or evaluator")
        if isinstance(node, ast.Import):
            require(all(alias.name in allowed_modules for alias in node.names), "import")
        if isinstance(node, ast.ImportFrom):
            require(node.level == 0 and node.module in allowed_modules, "from import")


# ---------------------------------------------------------------- binary part


def binary_constants():
    mstar_upper = Fraction(8, 3) * (9 - 6 * Fraction(7, 5))
    require(mstar_upper < 2, "M_* < 2")
    require(1 < 2 < Fraction(9, 4), "1 < sqrt2 < 3/2")
    exponents = []
    for a in (Fraction(1, 3), Fraction(2, 5), Fraction(9, 20)):
        require(0 < a < Fraction(1, 2), "a in (0,1/2)")
        e = (1 + a) * (2 + a) ** -1
        require(e == 1 - (2 + a) ** -1 and e < 1, "exponent identity")
        theta = (2 + a) ** -1
        require(Fraction(1, 2) + a * theta * Fraction(1, 2) == 1 - theta, "balance")
        exponents.append(e)
    require(exponents == [Fraction(4, 7), Fraction(7, 12), Fraction(29, 49)], "named exponents")
    require(Fraction(1, 2) < exponents[0] < exponents[1] < exponents[2] < Fraction(3, 5), "monotone in a")
    print("binary constants: M_* < 8/5; exponents (a=1/3,2/5,9/20) =",
          *[str(e) for e in exponents], "; limit 3/5")


def lcg_stream(seed):
    state = seed
    while True:
        state = (1103515245 * state + 12345) % 2147483648
        yield state >> 8


def build_sets():
    limit = 3000
    sets = {}
    for tag, scale, seed in (("random_a", 800000, 12345), ("random_b", 400000, 777)):
        stream = lcg_stream(seed)
        chosen = []
        for x in range(1, limit + 1):
            threshold = scale * 1000 // isqrt(x * 1000000)
            if next(stream) % 1000000 < threshold:
                chosen.append(x)
        sets[tag] = chosen
    even_bits = [v for v in range(0, limit + 1) if all(((v >> (2 * i + 1)) & 1) == 0 for i in range(13))]
    sets["split_bit"] = sorted(set(v for v in even_bits if 0 < v <= limit)
                               | set(2 * v for v in even_bits if 0 < 2 * v <= limit))
    sets["two_scale"] = sorted(set(range(1, 55)) | set(range(54, limit + 1, 54)))
    sets["schedule"] = sorted(set(-(-355 * j * j // 904) for j in range(1, 100)
                                  if -(-355 * j * j // 904) <= limit))
    sets["squares"] = [j * j for j in range(1, 55) if j * j <= limit]
    sets["interval"] = list(range(1, 61))
    return sets, limit


def column_profile(elements, upper):
    r = [0] * (upper + 1)
    for a in elements:
        for b in elements:
            if a + b > upper:
                break
            r[a + b] += 1
    return r


def difference_maximum(window):
    counts = {}
    for i, a in enumerate(window):
        for b in window[i + 1:]:
            counts[b - a] = counts.get(b - a, 0) + 1
    return max(counts.values()) if counts else 0


def binary_checks():
    sets, limit = build_sets()
    n = limit // 2
    instances = {"two": 0, "three": 0, "four": 0, "lemma_m": 0, "lemma_m_active": 0}
    for tag in sorted(sets):
        elements = sets[tag]
        r = column_profile(elements, limit)
        window = [a for a in elements if a <= n]
        s_total = len(window)
        d_max = difference_maximum(window)
        excess = sum(max(r[j] - 2, 0) for j in range(1, limit + 1))
        h_mass = sum(r[j] for j in range(1, limit + 1) if r[j] > 2)
        require(d_max * (d_max - 1) <= h_mass <= 3 * excess, "(2) " + tag)
        instances["two"] += 1
        columns = sorted(((r[s], s) for s in range(1, n + 1)), reverse=True)
        running = 0
        for count in range(1, min(60, n) + 1):
            running += columns[count - 1][0]
            require(running <= s_total + comb(count, 2) * d_max, "(3) " + tag)
            instances["three"] += 1
        prefix = [0] * (n + 1)
        for a in window:
            prefix[a] += 1
        for x in range(1, n + 1):
            prefix[x] += prefix[x - 1]
        for s in range(2, n + 1):
            require(r[s] <= 1 + 2 * (prefix[s - 1] - prefix[s // 2]), "(4) " + tag)
            instances["four"] += 1
        top = max(r[1:n + 1])
        for m in range(1, top + 1):
            columns_m = sum(1 for s in range(1, n + 1) if r[s] >= m)
            threshold = (3 * s_total + m - 1) // m
            if columns_m >= threshold:
                instances["lemma_m_active"] += 1
                require(4 * m * m <= 9 * s_total * d_max, "Lemma M contrapositive " + tag)
            instances["lemma_m"] += 1
    print("binary finite inequalities: sets", len(sets), "N", n,
          "(2)", instances["two"], "(3)", instances["three"], "(4)", instances["four"],
          "Lemma M", instances["lemma_m"], "active", instances["lemma_m_active"])


# --------------------------------------------------------------- ternary part

KINDS = {"phi": (-1, -1), "sqrt2": (0, -2)}


def nearest_integers(kind, count):
    out = []
    for j in range(count + 1):
        if kind == "phi":
            out.append((3 ** j + 1 + isqrt(5 * 9 ** j)) // 2)
        elif kind == "phi_half":
            out.append((2 * 3 ** j + 1 + isqrt(5 * 9 ** j)) // 2)
        else:
            out.append((isqrt(8 * 9 ** j) + 1) // 2)
    return out


def balanced_digits(rounds):
    digits = [0] * len(rounds)
    for j in range(1, len(rounds)):
        digits[j] = rounds[j] - 3 * rounds[j - 1]
        require(digits[j] in (-1, 0, 1), "balanced digit")
    return digits


def gray_from_balanced(digits, limit):
    gray = [0] * (limit + 1)
    next_sign = 0
    for j in range(len(digits) - 1, 0, -1):
        if j <= limit:
            if digits[j] == 0:
                gray[j] = 0
            else:
                require(next_sign != 0, "lookahead exhausted")
                gray[j] = 2 if next_sign == digits[j] else 1
        if digits[j] != 0:
            next_sign = digits[j]
    return gray


def direct_gray(kind, n):
    shift = n + 80
    if kind == "phi":
        scaled = (3 ** shift + isqrt(5 * 9 ** shift)) // 2
        centre = (3 ** n + 1 + isqrt(5 * 9 ** n)) // 2
    elif kind == "phi_half":
        scaled = (2 * 3 ** shift + isqrt(5 * 9 ** shift)) // 2
        centre = (2 * 3 ** n + 1 + isqrt(5 * 9 ** n)) // 2
    else:
        scaled = isqrt(2 * 9 ** shift)
        centre = (isqrt(8 * 9 ** n) + 1) // 2
    deviation = abs(scaled - centre * 3 ** 80)
    value = 6 * deviation
    if value < 3 ** 80:
        return 0
    return 1 if value < 2 * 3 ** 80 else 2


def common_extension(gray, n, p, limit):
    length = 0
    while n + 1 + length + p <= limit and gray[n + 1 + length] == gray[n + 1 + length + p]:
        length += 1
    return length


def signed_copy_sign(digits, n, p, length):
    sigma = 0
    for j in range(n + 1, n + length + 1):
        if digits[j] != 0:
            product = digits[j] * digits[j + p]
            require(product in (-1, 1), "zero pattern")
            if sigma == 0:
                sigma = product
            require(product == sigma, "sign pattern")
    for j in range(n + 1, n + length + 1):
        require(digits[j + p] == (sigma or 1) * digits[j], "signed copy")
    return sigma or 1


def ternary_gray_bridge(kind, cut_limit, depth):
    rounds = nearest_integers(kind, depth + 80)
    digits = balanced_digits(rounds)
    limit = depth
    gray = gray_from_balanced(digits, limit)
    other = gray_from_balanced(digits[:depth + 40], limit - 20)
    require(gray[1:limit - 19] == other[1:limit - 19], "lookahead independent")
    for n in range(0, 301):
        require(direct_gray(kind, n) == gray[n + 1], "Theorem G direct " + kind)
    linear, constant = KINDS[kind]
    pairs = copies = norm_checks = 0
    maximum = (0, 0, 0)
    refined = 0
    for n in range(1, cut_limit + 1):
        for p in range(1, limit - n):
            length = common_extension(gray, n, p, limit)
            pairs += 1
            if length < 3:
                continue
            sigma = signed_copy_sign(digits, n, p, length)
            copies += 1
            a = rounds[n + p] - sigma * rounds[n]
            q = 3 ** n * (3 ** p - sigma)
            norm = a * a + linear * a * q + constant * q * q
            require(norm != 0, "norm nonzero")
            require(3 ** length * abs(norm) <= 3 * q, "Liouville test " + kind)
            require(length <= n + p + 1, "Liouville ceiling " + kind)
            norm_checks += 1
            if sigma == -1:
                if kind == "phi":
                    bound = n + p - 2 if (p % 2 == 1 and p >= 3) else n + p - 1
                    require(length <= bound, "W1-Q golden ceiling")
                    refined += 1
                elif n + p + 2 <= 3 ** (n - 1):
                    require(length <= n + p - 1, "W1-Q sqrt2 ceiling")
                    refined += 1
            if length > maximum[0]:
                maximum = (length, n, p)
    print("ternary Gray bridge", kind, ": pairs", pairs, "copies(L>=3)", copies,
          "norm tests", norm_checks, "W1-Q ceilings", refined,
          "max common extension", maximum[0], "at (n,p)=", (maximum[1], maximum[2]))
    return rounds, digits, gray


def triple_transfer(phi_digits, phi_gray, depth):
    half_rounds = nearest_integers("phi_half", depth + 80)
    half_digits = balanced_digits(half_rounds)
    half_gray = gray_from_balanced(half_digits, depth)
    for n in range(0, 201):
        require(direct_gray("phi_half", n) == half_gray[n + 1], "half direct")
    for j in range(1, depth + 1):
        require(half_gray[j] == 2 - phi_gray[j], "Gray flip for phi+1/2")
    transferred = 0
    for n in range(1, 151):
        for p in range(1, 41):
            length = common_extension(phi_gray, n, p, depth)
            if length < 3:
                continue
            sigma = signed_copy_sign(phi_digits, n, p, length)
            sigma_half = signed_copy_sign(half_digits, n, p, length)
            require(sigma == sigma_half, "same sign for phi+1/2")
            require((3 ** n * (3 ** p - sigma)) % 2 == 0, "q even")
            transferred += 1
    print("triple (phi, phi+1/2): Gray flip 0<->2 on", depth, "places; signed copies with equal sign", transferred,
          "; common denominator q even")


def morse_bits(length):
    return [i.bit_count() % 2 for i in range(length)]


def wq_model():
    bits = []
    cuts = []
    for order in range(1, 4):
        start = 4 ** (order + 2) + 4 * len(bits)
        bits.extend(morse_bits(start - len(bits) - order * (1 << order)))
        for word in range(1 << order):
            bits.extend((word >> shift) & 1 for shift in reversed(range(order)))
        require(len(bits) == start, "model length")
        block = morse_bits(start)
        bits.extend(block)
        bits.extend(1 - b for b in block)
        bits.extend(block)
        cuts.append(start)
    return bits, cuts


def model_gray_check():
    bits, cuts = wq_model()
    gray = [0] * (len(bits))
    for j in range(1, len(bits)):
        gray[j] = 1 if bits[j - 1] != bits[j] else 0
    signs = []
    for j in range(1, len(bits)):
        if bits[j] != bits[j - 1]:
            signs.append(bits[j] - bits[j - 1])
    require(all(x == -y for x, y in zip(signs, signs[1:])), "alternating signs")
    report = []
    for n in cuts:
        ordinary_exact = 0
        while 2 * n + ordinary_exact < len(bits) and bits[n + ordinary_exact] + bits[2 * n + ordinary_exact] == 1:
            ordinary_exact += 1
        length = common_extension(gray, n, n, len(bits) - 2)
        require(ordinary_exact == 2 * n, "ordinary complementary copy 2n")
        if n != cuts[-1]:
            require(length == 2 * n - 1, "Gray extension is 2n-1")
            require(length == n + n - 1, "equals the W1-Q ceiling n+p-1 for p=n")
        else:
            require(length == len(bits) - 2 - 2 * n, "last stage is truncated by the string end")
        report.append((n, ordinary_exact, length))
    print("W1-Q model: (cut, ordinary complementary length, Gray length) =", report,
          "; first two cuts: Gray length equals n+p-1 exactly, so the bridge does not exclude it; last cut truncated by the string end")


def bit_length_pairs():
    total = Fraction(0)
    for s in range(2, 401):
        total += Fraction(s - 1, s ** 3)
    require(total + Fraction(1, 400) < 1, "Borel-Cantelli sum")
    return total


def random_gray_measurement():
    stream = lcg_stream(424242)
    length = 1300
    gray = [0] + [(next(stream) >> 12) & 1 for _ in range(length)]
    worst = (0, 0, 0)
    exceed = 0
    last_exceptional = 0
    for n in range(1, length // 2):
        for p in range(1, length - n):
            extension = common_extension(gray, n, p, length)
            if extension > worst[0]:
                worst = (extension, n, p)
            if extension >= 3 * (n + p).bit_length():
                exceed += 1
                last_exceptional = max(last_exceptional, n + p)
    require(last_exceptional <= 64, "random word: exceptional pairs only at small n+p")
    total = bit_length_pairs()
    print("generic {0,1} Gray word (LCG, length", length, "): max extension", worst[0], "at", (worst[1], worst[2]),
          "; pairs with extension >= 3*bitlength(n+p):", exceed, "(largest n+p among them:", last_exceptional, "); Borel-Cantelli partial sum < 1:", total < 1)


def main():
    audit_source()
    binary_constants()
    binary_checks()
    depth = 700
    _, phi_digits, phi_gray = ternary_gray_bridge("phi", 340, depth)
    ternary_gray_bridge("sqrt2", 340, depth)
    triple_transfer(phi_digits, phi_gray, depth)
    model_gray_check()
    random_gray_measurement()
    print("all W2-Ex-Q checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
