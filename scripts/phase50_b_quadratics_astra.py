"""Exact finite checks for the Phase 50 quadratic digit arguments."""

from bisect import bisect_right
from itertools import accumulate
from math import isqrt
from random import Random
import sys


def check(ok, detail):
    if not ok:
        raise RuntimeError(detail)


def floor_prefix(q, c):
    return (isqrt((c * c + 4) * q * q) - c * q) // 2


def defect(h, q, c):
    return q * q - h * h - c * q * h


def check_prefixes(c, base, n):
    h, q, k = 0, 1, 1
    digits = []
    for pos in range(1, n + 1):
        nq = base * q
        nh = floor_prefix(nq, c)
        j = nh - base * h
        nk = defect(nh, nq, c)
        check(0 <= j < base and nk > 0 > defect(nh + 1, nq, c), (pos, j))
        check(nk == base**2 * k - base * (2 * h + c * q) * j - j * j, pos)
        check(nk * nk < (4 + c * c) * nq**2, pos)
        if base == 2:
            m = nq - nh
            check((c + 2) * nq * m - c * nq**2 - m**2 == nk, pos)
            check((m - 1).bit_count() == pos - nh.bit_count(), pos)
            if nh:
                check(nk & -nk == (nh & -nh) ** 2, pos)
            if c == 2:
                check(m * m // (4 * nq) == m - 1 - nq // 2, pos)
            else:
                # The initial fractional bit of phi is followed by sqrt(5)'s bits.
                check(nh == nq // 2 + isqrt(5 * (nq // 2)**2) - nq, pos)
        else:
            upper = -defect(nh + 1, nq, c)
            check((nk % 3 != 0 and upper % 3 != 0) == (j == 1), pos)
            if j == 0:
                check(nk == 9 * k, pos)
            if j == 2:
                check(upper == -9 * defect(h + 1, q, c), pos)
        digits.append(j)
        h, q, k = nh, nq, nk
    return digits


def check_columns(bits, linear, constant):
    n = len(bits)
    a = [0] + bits
    support = [i for i in range(1, n + 1) if a[i]]
    r = [0] * (n + 1)
    for i in support:
        for j in support:
            if i + j > n:
                break
            r[i + j] += 1
    tail = [-constant]
    for k in range(1, n + 1):
        tail.append(2 * tail[-1] - r[k] - linear * a[k])
        diagonal = a[k // 2] if k % 2 == 0 else 0
        check(r[k] % 2 == diagonal, k)
        check(tail[k] % 2 == (diagonal + linear * a[k]) % 2, k)
    # Independent square with widely spaced coefficients so no carries overlap.
    width = (n + 1).bit_length()
    square = sum(1 << (i * width) for i in support) ** 2
    mask = (1 << width) - 1
    for k, coeff in enumerate(r):
        check(coeff == (square >> (width * k)) & mask, k)

    # Compute the series from its far end, using 512 additional actual bits.
    depth = n + 512
    q = 1 << depth
    c = linear if linear > 0 else constant
    prefix = floor_prefix(q, c)
    if linear < 0:
        prefix = q - 1 - prefix
    extended = [0] + [int(bit) for bit in f"{prefix:0{depth}b}"]
    check(extended[:n + 1] == a, "extended prefix")
    stride = (depth + 1).bit_length()
    packed = sum(bit << (i * stride) for i, bit in enumerate(extended)) ** 2
    numerator = 0
    for j in range(depth, 0, -1):
        coeff = (packed >> (stride * j)) & ((1 << stride) - 1)
        numerator += (coeff + linear * extended[j]) << (depth - j)
        k = j - 1
        if k <= n:
            # After scaling, the omitted series has magnitude <= depth+2+|L|.
            error = depth + 2 + abs(linear)
            check(2 * error < 1 << (depth - k), ("unique integer", k))
            check(abs((tail[k] << (depth - k)) - numerator) <= error, k)

    if linear < 0:
        witnesses = 0
        for left, right in zip(support, support[1:] + [n + 1]):
            idx = bisect_right(support, right - left - 4)
            if idx:
                end = left + support[idx - 1]
                check(min(tail[left:end]) > 0, (left, right, end))
                witnesses += end - left
        positive = list(accumulate([max(t, 0) for t in tail], initial=0))
        mass = list(accumulate(r))
        for v in range(1, n + 1):
            h = (v + 1).bit_length()
            check(positive[max(0, v - h)] <= mass[v] + 1, v)
        return witnesses

    check(min(tail) > 0, "positive-polynomial tail")
    mass = list(accumulate(r[k] + linear * a[k] for k in range(n + 1)))
    odd = list(accumulate([t % 2 for t in tail], initial=0))
    for v in range(2, n + 1):
        h = (v + 1 + linear).bit_length()
        for u in range(1, v - h):
            bound = 2 * (v - h - u) - (odd[v - h] - odd[u]) - 1
            check(mass[v] - mass[u] >= bound, (u, v))
    return 0


def check_cycles(c):
    # This quotient check confirms finite-state cycling only.
    count = 0
    for modulus in range(1, 129):
        # A genuine seed at n=7, then a periodic 02 input in the quotient.
        q = 3**7
        h = floor_prefix(q, c)
        k = defect(h, q, c) % modulus
        q, h = q % modulus, h % modulus
        phase = 0
        seen = set()
        while (q, h, k, phase) not in seen:
            seen.add((q, h, k, phase))
            j = 2 * phase
            k = (9 * k - 3 * (2 * h + c * q) * j - j**2) % modulus
            h = (3 * h + j) % modulus
            q = 3 * q % modulus
            check(k == defect(h, q, c) % modulus, modulus)
            phase = 1 - phase
        count += 1
    return count


def check_ternary_periods(digits, c):
    n = len(digits)
    for period in range(1, 9):
        # Track the longest observed prefix at each start matching repetition
        # of its first period digits, even when the final copy is incomplete.
        equal = 0
        for start in range(n - period, -1, -1):
            if start + period < n and digits[start] == digits[start + period]:
                equal += 1
            else:
                equal = 0
            length = period + equal
            check(3**length < (c + 2) * 3**start * (3**period - 1)**2,
                  (start, period, length))


def check_finite_gaps():
    rng = Random(5002)
    cases = 0
    for _ in range(256):
        support = [1] + [i for i in range(2, 49) if rng.randrange(8) == 0]
        depth = 2 * support[-1]
        for linear in (3, 4):
            coeff = [0] * (depth + 1)
            for i in support:
                coeff[i] -= linear
                for j in support:
                    coeff[i + j] += 1
            scaled = [0] * (depth + 1)
            for j in range(depth, 0, -1):
                scaled[j - 1] = scaled[j] + (coeff[j] << (depth - j))
            for left, right in zip(support, support[1:] + [49]):
                for witness in support[:bisect_right(support, right - left - 4)]:
                    check(min(scaled[left:left + witness]) > 0, (left, right, witness))
                    cases += 1
    check(cases > 0, "finite gap coverage")
    return cases


def main():
    sys.stdout.reconfigure(newline="\n")
    print("finite gap witness triples", check_finite_gaps())
    for name, c in (("sqrt2", 2), ("phi", 1)):
        bits = check_prefixes(c, 2, 1024)
        ternary = check_prefixes(c, 3, 1024)
        check_ternary_periods(ternary, c)
        check_columns(bits, c, -1)
        covered = check_columns([1 - bit for bit in bits], -c - 2, c)
        changes = sum(a != b for a, b in zip(bits, bits[1:]))
        q = 1 << len(bits)
        tx = (isqrt(9 * (c * c + 4) * q * q) - 3 * c * q) // 2
        triple_bits = f"{tx % q:01024b}"
        for i in range(len(bits) - 2):
            if bits[i] != bits[i + 1] and bits[i + 1] != bits[i + 2]:
                check(triple_bits[i] == triple_bits[i + 1], i)
        print(name, "N=1024", "C0", bits.count(0), "C1", sum(bits),
              "changes", changes, "ternary1", ternary.count(1),
              "gap-certified indices", covered, "moduli", check_cycles(c))


if __name__ == "__main__":
    main()
