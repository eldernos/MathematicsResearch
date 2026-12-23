"""Exact finite controls for the Phase 89 CrossBase note."""

import argparse
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def clock(source_base, source_start, target_base):
    """Return n with target_base**n <= source_base**source_start < target_base**(n+1)."""
    power = source_base**source_start
    low = 0
    high = power.bit_length()
    while high - low > 1:
        mid = (low + high) // 2
        if target_base**mid <= power:
            low = mid
        else:
            high = mid
    return low


def shell_positions(shell):
    r = shell.bit_length() - 1
    slots = 1 << max(0, r // 2 - (r - 1).bit_length())
    step = (1 << shell) // slots
    return [
        (1 << shell) + j * step
        for j in range(1, slots + 1)
        if ((j & -j).bit_length() - 1) % 2 == 0
    ]


def sparse_interval(base, first_shell, next_shell):
    partial = sum(
        (F(1, base**position) for shell in range(first_shell, next_shell)
         for position in shell_positions(shell)),
        F(0),
    )
    next_position = shell_positions(next_shell)[0]
    return partial, partial + F(1, (base - 1) * base**(next_position - 1))


def logarithm_interval(terms):
    partial = sum((F(1, k * 2**k) for k in range(1, terms + 1)), F(0))
    return partial, partial + F(1, (terms + 1) * 2**terms)


def floor_scaled(x, scale):
    return x.numerator * scale // x.denominator


def window(interval, base, start, size):
    low, high = interval
    factor = base**(start + size)
    index = floor_scaled(low, factor)
    require(index == floor_scaled(high, factor), "cylinder boundary")
    packed = index % base**size
    digits = []
    for _ in range(size):
        packed, digit = divmod(packed, base)
        digits.append(str(digit))
    word = "".join(reversed(digits))

    # Rebuild directly from each endpoint using remainder steps at the start.
    for endpoint in interval:
        d = endpoint.denominator
        remainder = endpoint.numerator * pow(base, start, d) % d
        direct = []
        for _ in range(size):
            digit, remainder = divmod(base * remainder, d)
            direct.append(str(digit))
        require("".join(direct) == word, "remainder reconstruction")
    return word


def miss_count(interval, base, start, starts, tolerance):
    low, high = interval
    low_den, high_den = low.denominator, high.denominator
    low_limit = tolerance.numerator * low_den
    high_limit = tolerance.numerator * high_den
    count = 0
    for index in range(start, start + starts):
        scale = base**index
        low_num, high_num = low.numerator * scale, high.numerator * scale
        nearest = (2 * low_num + low_den) // (2 * low_den)
        require(nearest == (2 * high_num + high_den) // (2 * high_den),
                "nearest-integer boundary")
        # Cross-multiply the signed errors against the tolerance and use monotonicity.
        e0 = (low_num - nearest * low_den) * tolerance.denominator
        e1 = (high_num - nearest * high_den) * tolerance.denominator
        inside = -low_limit < e0 and e1 < high_limit
        outside = e0 >= low_limit or e1 <= -high_limit
        require(inside or outside, "miss threshold boundary")
        count += inside
    return count


def window_line(name, interval, base, start):
    starts, width = 12, 4
    word = window(interval, base, start, starts + width - 1)
    matches = [word[i:i + width] == "0" * width for i in range(starts)]
    loose = miss_count(interval, base, start, starts, F(1, 16))
    tight = miss_count(interval, base, start, starts, F(1, 256))
    return (f"{name} b={base} s={start} digits={word} zero4={sum(matches)}/12"
            f" internal={sum(matches[:starts - width + 1])}/9 miss={loose},{tight}")


def sync_stage(parent, first, last):
    for m in range(first, last + 1):
        n = clock(2, m, 3)
        q, r = 2**m, 3**n
        inv = pow(r, -1, q)
        length_2, length_3 = m // 4, n // 4
        for j in range(1, min(1 << (3 * m // 4), 20_000) + 1):
            a = j * inv % q
            b, remainder = divmod(r * a - j, q)
            require(remainder == 0, "CRT reconstruction")
            anchor2, anchor3 = F(a, q), F(b, r)
            left = max(anchor2, anchor3, parent[0])
            right = min(anchor2 + F(1, q * 2**length_2),
                        anchor3 + F(1, r * 3**length_3), parent[1])
            if left < right:
                interval = ((2 * left + right) / 3, (left + 2 * right) / 3)
                require(j == q * r * (anchor2 - anchor3), "signed grid numerator")
                require(window(interval, 2, m, length_2) == "0" * length_2, "binary run")
                require(window(interval, 3, n, length_3) == "0" * length_3, "ternary run")
                record = (f"sync m={m} n={n} a={a} b={b} j={j}"
                          f" lengths={length_2},{length_3} J=[{interval[0]},{interval[1]}]")
                return record, interval, m
    raise ValueError("finite sync budget")


def controls():
    # Adjacent grid points, opposite signs, and a genuine separation.
    q, r = 4, 3
    a, b = F(1, q), F(1, r)
    x = (a + b) / 2
    require(b - a == F(gcd(q, r), q * r), "sharp separation")
    require((x - a, x - b) == (F(1, 24), -F(1, 24)), "opposite signs")
    require(a + F(1, 16) < b, "disjoint positive brackets")

    # Offset (periodic) targets and the dependent clock with an exact shared anchor.
    phase_anchor = F(1, 6)
    require(3 * phase_anchor == F(1, 2), "ternary .111... phase")
    phase_x = phase_anchor + F(1, 243)
    require(window((phase_x, phase_x), 3, 1, 2) == "11", "ternary phase placement")
    dependent = F(1, 2) + F(1, 2**22)
    require(F(4, 8) == F(2, 4) == F(8, 16), "shared anchor")
    require(window((dependent, dependent), 4, 1, 8) == "0" * 8, "dependent run")
    require(window((dependent, dependent), 2, 2, 16) == "0" * 16, "same dependent run")
    require(window((dependent, dependent), 16, 1, 4) == "0" * 4, "hex grouping")

    # Cofactors with equal total log weights can put all mass on different primes.
    q, r = 256, 243
    require(gcd(q, r) == 1 and (q + r) % q and (q + r) % r, "mixed content")
    small_x = F(3, 17)
    error2, error3 = 4 * small_x - 1, 3 * small_x - 1
    require((error2, error3) == (-F(5, 17), -F(8, 17)), "scaled errors")
    require(min(3 * abs(error2), 4 * abs(error3)) > F(1, 2), "product bound vacuity")
    require(window((F(1, 2), F(1, 2)), 2, 0, 4) == "1000", "terminating endpoint")
    return "controls separation=1/12 errors=1/24,-1/24 dependent=2,4,16 mixed-gcd=1"


def report():
    lines = [controls()]
    parent = (F(1, 5), F(1, 4))
    previous_m = 0
    for first, last in [(12, 26), (24, 36)]:
        record, parent, previous_m = sync_stage(parent, max(first, previous_m + 1), last)
        lines.append(record)

    for source in (2, 3):
        interval = sparse_interval(source, 16, 17)
        for source_start in (2**16, 2**17 - 8, 2**17 + 8):
            for base in (2, 3):
                start = clock(source, source_start, base)
                lines.append(window_line(f"B{source}@{source_start}", interval, base, start))

    interval = sparse_interval(2, 4, 5)
    shift = F(1, 6**12)
    first = tuple(F(1, 5) + value / 2 for value in interval)
    second = tuple(value + shift for value in first)
    for base in (2, 3):
        require(window(first, base, 0, 12) == window(second, base, 0, 12), "matched affine prefix")
        start = clock(2, 29, base)
        lines.append(window_line("affine-a", first, base, start))
        lines.append(window_line("affine-b", second, base, start))

    interval = logarithm_interval(160)
    for base in (2, 3):
        lines.append(window_line("ln2", interval, base, clock(2, 48, base)))
    return ("\n".join(lines) + "\n").encode("ascii")


def main(fixture=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print the recomputed fixture")
    parser.add_argument("--negative", choices=("endpoint", "threshold", "fixture"))
    args = parser.parse_args()
    try:
        if args.negative == "endpoint":
            window((F(15, 32), F(1, 2)), 2, 0, 4)
            raise ValueError("negative endpoint unexpectedly accepted")
        if args.negative == "threshold":
            miss_count((F(1, 32), F(3, 32)), 2, 0, 1, F(1, 16))
            raise ValueError("negative threshold unexpectedly accepted")
        result = report()
        if not args.emit:
            if fixture is None:
                fixture = Path(__file__).with_name("expected.txt").read_bytes()
            if args.negative == "fixture":
                fixture = fixture.replace(b"mixed-gcd=1", b"mixed-gcd=2", 1)
            require(result == fixture, "fixture mismatch")
        sys.stdout.buffer.write(result)
    except (OSError, ValueError) as error:
        print(f"rejected: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
