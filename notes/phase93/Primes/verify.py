"""Replay increasing prime words, including earlier widths, with integer arithmetic."""

from collections import Counter
from hashlib import sha256
from math import isqrt
import sys


def check(ok, message):
    if not ok:
        raise ValueError(message)


def step(c, slope, b):
    y = c + slope * b
    e = y & 1
    if e:
        y = 3 * y + 1
        slope *= 3
    return y // 2, slope, str(e)


def orbit(y, size):
    out = []
    for _ in range(size):
        out.append(str(y & 1))
        y = (3 * y + 1) // 2 if y & 1 else y // 2
    return "".join(out)


def lift(bits, target):
    """Construct a single initial offset modulo 2^len(bits), one bit at a time."""
    check(len(bits) == len(target), "length")
    c, slope, offset = 0, 1, 0
    for i, (b, e) in enumerate(zip(bits, target)):
        if ((c + slope * int(b)) & 1) != int(e):
            offset += 1 << i
            c += slope
        c, slope, got = step(c, slope, int(b))
        check(got == e, "lift")
    return offset


def trace(words, offset):
    c, slope = offset, 1
    rows = []
    for word in words:
        incoming = c, slope
        block = ""
        for b in word:
            c, slope, e = step(c, slope, int(b))
            block += e
        rows.append((*incoming, block))
    bits = "".join(words)
    y = offset + int(bits[::-1], 2)
    check(orbit(y, len(bits)) == "".join(row[2] for row in rows), "whole orbit")
    return rows


def bad(block):
    # Occurrences of 01 cannot overlap one another.
    h = len(block) - 1
    return int(2 * abs(4 * block.count("01") - h) > h)


def transition_check():
    for size in range(1, 11):
        for last in ("", "0", "1"):
            attained = [set() for _ in range(size + 1)]
            for x in range(1 << size):
                tail = format(x, f"0{size}b")
                attained[tail.count("1")].add((last + tail).count("01"))
            for ones, values in enumerate(attained):
                zeros = size - ones
                maximum = min(ones, zeros + int(last == "0"))
                check(max(values) == maximum, "transition maximum")
                for a in range(1, maximum + 1):
                    b = int(a > zeros)
                    tail = "1" * b + "01" * (a - b) + "1" * (ones - a) + "0" * (zeros - a + b)
                    check(a in values and (last + tail).count("01") == a, "transition synthesis")


def control(words, rows, mode):
    # m = 2 at all cuts. The order of 3 modulo 4 is 2.
    targets = []
    for i, (_, _, block) in enumerate(rows):
        k = len(block)
        if k < 10:
            targets.append(block)
            continue
        prefix, tail = block[:2], block[2:]
        if mode == "sorted" or (mode == "mixed" and i % 2):
            new = "1" * tail.count("1") + "0" * tail.count("0")
            want = 1
        else:
            a = (k + 1) // 4 - prefix.count("01")
            r = (tail.count("1") - a) % 2
            check(a >= 1 and 2 * a + r <= k - 2, "capacity")
            new = "01" * a + "1" * r + "0" * (k - 2 - 2 * a - r)
            want = 0
        check(bad(prefix + new) == want, "control status")
        targets.append(prefix + new)
    bits = "".join(words)
    offset = lift(bits, "".join(targets))
    early = sum(len(w) for w in words if len(w) < 10)
    check(offset != 0 and offset % (1 << (early + 2)) == 0, "initial precision")
    derived = trace(words, offset)
    for (c, s, _), (u, v, out), target in zip(rows, derived, targets):
        check(out == target, "unreset replay")
        check((c - u) % 4 == (s - v) % 4 == 0, "truncated cut")
        if mode == "sorted":
            check(s == v, "exact slope")
    print(mode, "offset-sha256", sha256(offset.to_bytes((len(bits) + 7) // 8, "little")).hexdigest())
    return derived


def fibres(rows, k):
    maxima = []
    for m in range(1, k + 1):
        d = 1 << m
        counts = Counter((c % d, s % d) for c, s, _ in rows)
        maximum = max(counts.values())
        maxima.append(maximum)
        order = 1 if m == 1 else 2 if m == 2 else d // 4
        cap = (1 << (k - m)) + 1 + k * (len(rows) - 1) // order
        check(maximum <= cap, "truncated fibre cap")
    check(maxima[-1] <= 6, "finite full fibre")
    return len(counts), maxima


def covariance(rows, xs, k):
    mask = (1 << k) - 1
    diagonal = product = 0
    for (c, s, block), x in zip(rows, xs):
        check(orbit((c + s * x) & mask, k) == block, "diagonal")
        diagonal += bad(block)
        product += sum(bad(orbit((c + s * r) & mask, k)) for r in xs)
    return diagonal, product, len(rows) * diagonal - product


def lag_test(rows, xs, k):
    n = len(rows)
    h = isqrt(n)
    pairs = 0
    for i, (c, s, block) in enumerate(rows):
        packed = 0
        expected = ""
        for j in range(i, min(n, i + h + 1)):
            packed += xs[j] << ((j - i) * k)
            expected += rows[j][2]
            if j == i:
                continue
            size = len(expected)
            mask = (1 << size) - 1
            y = (c & mask) + (s & mask) * packed
            got = orbit(y & mask, size)
            check(got == expected, "consecutive prime lift")
            other = orbit((y ^ (1 << (size - 1))) & mask, size)
            check(other[:-1] == got[:-1] and other[-1] != got[-1], "lost precision")
            pairs += bad(block) * bad(got[-k:])
    flags = [bad(row[2]) for row in rows]
    check(pairs == sum(x * sum(flags[i + 1:i + h + 1]) for i, x in enumerate(flags)), "lags")
    check(sum(flags) ** 2 <= ((n + h) // (h + 1)) * (sum(flags) + 2 * pairs), "pair bound")
    return h, pairs


def main():
    sys.stdout.reconfigure(newline="\n")
    transition_check()
    words = [format(p, "b") for p in range(2, 1 << 12)
             if all(p % j for j in range(2, isqrt(p) + 1))]
    rows = trace(words, 0)
    check(words[:5] == ["10", "11", "101", "111", "1011"], "prime order")
    check(rows[1] == (1, 3, "01") and rows[2] == (8, 9, "100"), "history")
    check(int(words[4][::-1], 2) == 13, "orientation")
    check(not bad("011111111") and bad("000000000"), "strict tolerance")
    check(lift("".join(words), "".join(t[2] for t in rows)) == 0, "origin")
    controls = [control(words, rows, mode) for mode in ("sorted", "good", "mixed")]
    print("k n states max-fibres(m=1..k) bad product cov h pairs")
    for k in range(2, 13):
        indices = [i for i, w in enumerate(words) if len(w) == k]
        xs = [int(words[i][::-1], 2) for i in indices]
        shell = [rows[i] for i in indices]
        states, maxima = fibres(shell, k)
        result = covariance(shell, xs, k)
        print(k, len(shell), states, ",".join(map(str, maxima)), *result, *lag_test(shell, xs, k))
        if k == 12:
            check(len(shell) == 255 and sum(4 * abs(2 * b.count("1") - k) > 2 * k
                                           for _, _, b in shell) == 14, "phase 92")
        if k >= 10:
            for name, other in zip(("sorted", "good", "mixed"), controls):
                sample = [other[i] for i in indices]
                fibres(sample, k)
                print(name, k, *covariance(sample, xs, k))
    print("OK")


if __name__ == "__main__":
    main()
