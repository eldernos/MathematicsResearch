"""Exact finite tests for the continuing prime stream. Python 3.10+."""

from math import isqrt
import sys


CAP = 21
MERGE = 6186
STEP = 12
MASK = (1 << STEP) - 1


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def primes_by_width(cap):
    top = 1 << cap
    sieve = bytearray(b"\1") * top
    for p in range(2, isqrt(top - 1) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((top - 1 - p*p) // p + 1)
    return {k: [bin(p)[2:] for p in range(1 << (k - 1), 1 << k) if sieve[p]]
            for k in range(2, cap + 1)}


def direct(y, size):
    record = 0
    for t in range(size):
        if y & 1:
            record |= 1 << t
            y = 3 * y + 1
        y >>= 1
    return record, y, 3 ** record.bit_count()


TABLE = [direct(x, STEP) for x in range(1 << STEP)]
INVERSE = {direct(x, 2)[0]: x for x in range(4)}


def orbit(y, size, tail=False):
    """Return size parities of y, final carry and slope.

    At a terminal node needing no suffix, omit both state outputs.
    """
    if size <= 384:
        bits, power = 0, 1
        t = 0
        while t + STEP <= size:
            low, c, m = TABLE[y & MASK]
            y = c + m * (y >> STEP)
            bits |= low << t
            power *= m
            t += STEP
        last, y, mult = direct(y, size - t)
        return bits | (last << t), y, power * mult
    a = (size // (2 * STEP)) * STEP
    b = size - a
    left, c, m = orbit(y & ((1 << a) - 1), a)
    z = c + m * (y >> a)
    right, r, u = orbit(z & ((1 << b) - 1), b, tail)
    bits = left | (right << a)
    if tail:
        return bits, None, None
    return bits, r + u * (z >> b), m * u


def representative(word, out, slope):
    """Least residues at THIS entrance, obtained from two genuine parities."""
    x = int(word[::-1], 2)
    c = (INVERSE[out & 3] - slope * x) & 3
    y = c + slope * x
    low, carry, mult = TABLE[y & MASK]
    high = TABLE[(carry + mult * (y >> STEP)) & MASK][0]
    return c, (low | (high << STEP)) & ((1 << len(word)) - 1)


def perturbation(size):
    # Low size bits of -1/5. Four binary places are one period.
    return (((1 << (size + (-size) % 4)) - 1) // 5) & ((1 << size) - 1)


def merged(bits, zero):
    x = int(bits[:MERGE][::-1], 2)
    left, c, m = direct(x, MERGE)
    right, d, u = direct(x + 1, MERGE)
    check((c, m) == (d, u) and left.bit_count() == 3084, "no merger")
    check((left ^ right).bit_length() == MERGE, "earlier merger")
    check(int(zero[:MERGE][::-1], 2) == left, "wrong merge prefix")
    return format(right, f"0{MERGE}b")[::-1] + zero[MERGE:]


def bad(out, k):
    # Chronological 01 has the set bit at the higher position.
    count = (out & ~(out << 1) & ~1).bit_count()
    return int(2 * abs(4 * count - (k - 1)) > k - 1)


def check_prefix(classes, streams):
    """Independent unabridged forward update and expanded carry numerator."""
    for offset, stream in zip((0, 1, perturbation(6064)), streams, strict=True):
        c, m, t = offset, 1, 0
        prefix, weight = offset, 0
        for k in range(2, 13):
            for word in classes[k]:
                before = c, m
                block = stream[t:t+k]
                out = int(block[::-1], 2)
                for b, digit in zip(word, block, strict=True):
                    prefix += int(b) << t
                    c += m * int(b)
                    e = c & 1
                    check(str(e) == digit, "wrong continuing parity")
                    if e:
                        weight = 3 * weight + (1 << t)
                        c = 3 * c + 1
                        m *= 3
                    c >>= 1
                    t += 1
                    check(c << t == m * prefix + weight, "expanded carry")
                check(bad(out, k) == (2 * abs(4 * block.count("01") - k + 1) > k - 1),
                      "internal starts")
                c0, m0 = before
                short_c, prediction = representative(word, out, m0 & 3)
                check(short_c == c0 & 3, "actual truncated entrance")
                check(prediction == direct((c0 & 3) + (m0 & 3) * int(word[::-1], 2), k)[0],
                      "truncated prediction")
                check((prediction ^ out) & 3 == 0, "lost two-bit cut")
        check(t == 6064, "prefix length")
        check(orbit(prefix, t) == (int(stream[:t][::-1], 2), c, m), "affine composition")


def diagonal(flags, h, pairs):
    """Count cross-group pairs independently by a moving lower endpoint."""
    n = len(flags)
    total = sum(flags)
    earlier = square = across = 0
    for start in range(0, n, h + 1):
        group = flags[start:start+h+1]
        square += sum(group) ** 2
        for i, a in enumerate(group, start):
            if i > h:
                earlier -= flags[i - h - 1]
            across += a * earlier
        earlier = sum(group)
    groups = (n + h) // (h + 1)
    check(total + 2 * pairs == square + 2 * across, "diagonal identity")
    check(total ** 2 <= groups * square and pairs <= h * total, "lag bounds")


def diagnostics(flags, k):
    n = len(flags)
    log_h, root_h = k.bit_length() - 1, isqrt(n)
    mask = int(bytes(48 + a for a in flags), 2)
    counts = [(mask & (mask >> d)).bit_count() for d in range(1, max(8, log_h, root_h) + 1)]
    row = [sum(flags)]
    for h in (log_h, root_h):
        pairs = sum(counts[:h])
        diagonal(flags, h, pairs)
        row.extend((h, pairs))
    return row + counts[:8]


def phase_check():
    """Two-bit signed expansion, lift obstruction and phase decoder."""
    real = (1, 0, -1, 0)
    imag = (0, 1, 0, -1)
    for s in (0, 1):
        for c in range(4):
            for x in range(4):
                b = x & 1
                y = (c + 3**s * x) % 4
                out = direct(y, 2)[0]
                error = (4 * int(out == 2) - 1) ** 2
                signed = 3 + 2 * (-1)**y - 4 * real[y]
                check(error == signed, "square expansion")
                check(real[y] - imag[y] == (-1)**out.bit_count(), "transition sign")
                a = (-1)**(x >> 1)
                d = a * (-1)**b
                check(2 * real[y] == (a+d)*real[c] - (a-d)*(-1)**s*imag[c],
                      "mixed signs")
                nxt = (s + (out & 1)) % 2
                f = (-1)**s * (abs(real[c]) - abs(imag[c]))
                check(f * (-1)**nxt == (-1)**b, "adjacent phase decoder")


def self_test():
    phase_check()
    for n in range(2, 9):
        for v in range(1 << n):
            flags = [(v >> j) & 1 for j in range(n)]
            pairs = 0
            for h in range(1, n):
                pairs += sum(a * b for a, b in zip(flags, flags[h:]))
                diagonal(flags, h, pairs)
    for h, mask in ((1, 0b10101), (3, 0b11001)):
        try:
            diagonal([(mask >> j) & 1 for j in range(5)], h, 99)
        except ValueError as exc:
            check(str(exc) == "diagonal identity", "wrong rejection")
        else:
            raise ValueError("accepted corrupt pair count")


def run(cap):
    check(13 <= cap <= 2 * STEP, "width range")
    classes = primes_by_width(cap)
    bits = "".join(w for words in classes.values() for w in words)
    check(bits.startswith("10111011111011"), "prime order")
    size = len(bits)
    x = int(bits[::-1], 2)
    z = perturbation(size)
    check((5*z + 1) % (1 << size) == 0, "wrong perturbation")
    zero, fifth = [format(orbit((x + offset) & ((1 << size) - 1), size, True)[0],
                          f"0{size}b")[::-1] for offset in (0, z)]
    streams = zero, merged(bits, zero), fifth
    check_prefix(classes, streams)
    try:
        check_prefix(classes, ("0" + zero[1:], streams[1], fifth))
    except ValueError as exc:
        check(str(exc) == "wrong continuing parity", "wrong rejection")
    else:
        raise ValueError("accepted corrupt origin")
    lines = [f"prime words {sum(map(len, classes.values()))} bits {size}",
             "k run n B H R_H S R_S P1 P2 P3 P4 P5 P6 P7 P8"]
    t, slope = 0, 1
    for k, words in classes.items():
        rows = {name: [] for name in ("zero", "plus", "fifth", "cut")}
        for word in words:
            out = int(streams[0][t:t+k][::-1], 2)
            plus = int(streams[1][t:t+k][::-1], 2)
            changed = int(streams[2][t:t+k][::-1], 2)
            _, cut = representative(word, out, slope)
            rows["zero"].append(bad(out, k))
            rows["plus"].append(bad(plus, k))
            rows["fifth"].append(bad(changed, k))
            rows["cut"].append(bad(cut, k))
            if out.bit_count() & 1:
                slope = 4 - slope
            t += k
        for name, flags in rows.items():
            row = diagnostics(flags, k)
            if k == 12 and name == "zero":
                check((len(words), row[0], row[3], row[4]) == (255, 19, 15, 18), "GF-672")
            lines.append(" ".join(map(str, [k, name, len(words)] + row)))
    check(t == size, "lost sites")
    return "\n".join(lines) + "\nOK\n"


if __name__ == "__main__":
    check(sys.argv[1:] in ([], ["--extended"]), "usage: verify.py [--extended]")
    self_test()
    sys.stdout.buffer.write(run(24 if sys.argv[1:] else CAP).encode("ascii"))
