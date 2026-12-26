"""Finite checks. Run with python -I -B verify.py, also with -O."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import islice, product
from math import comb, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lossless_codec as z


def check(ok, label):
    if not ok:
        raise RuntimeError(label)


def rejected(fn, message):
    try:
        fn()
    except ValueError as error:
        check(str(error) == message, str(error))
        return
    raise RuntimeError("accepted " + message)


def show(bits):
    return "".join(map(str, bits))


def words(n):
    return map(bytes, product((0, 1), repeat=n))


def direct(word, c, m):
    """Independent whole-integer orbit, including the terminal value."""
    y = c + m * sum(b << i for i, b in enumerate(word) if b)
    e = bytearray()
    for _ in word:
        e.append(y % 2)
        y = (3 * y + 1) // 2 if y % 2 else y // 2
    return bytes(e), (y, m * 3**sum(e))


def counts(x, y, width):
    return Counter((x[i:i+width], y[i:i+width]) for i in range(len(x)-width+1))


def errors(x, y, width):
    # Full Cartesian grid, including unobserved words.
    joint = counts(x, y, width)
    alphabet = list(words(width))
    q, n = len(alphabet), len(x) - width + 1
    right = {v: sum(joint[u, v] for u in alphabet) for v in alphabet}
    left = {u: sum(joint[u, v] for v in alphabet) for u in alphabet}
    marginal = max(abs(q * k - n) for k in right.values())
    paired = max(abs(q * joint[u, v] - left[u]) for u in alphabet for v in alphabet)
    return Fraction(marginal, q*n), Fraction(paired, q*n)


def oracle():
    for n in range(2, 5):
        for x, y in product(words(n), repeat=2):
            diffs = [max(errors(x, y, k)) for k in range(1, n+1)]
            for j in range(2, n+1):
                check(z.passes(x, y, j) == (max(diffs[:j])*j <= 1), "missing word")
    certified = 0
    n = 4
    for c, m in product(range(16), range(1, 16, 2)):
        pairs = [(x, direct(x, c, m)[0]) for x in words(n)]
        check(len(set(y for _, y in pairs)) == 16, "bijection")
        for reverse in (False, True):
            table = sorted((y, x) if reverse else (x, y) for x, y in pairs)
            for x, y in table:
                if reverse:
                    check(bytes(z.inverse(x, c, m)) == y, "reverse")
            good = [x for x, y in table if max(max(errors(x, y, k))
                                                for k in (1, 2))*2 <= 1]
            for a in words(n):
                witness = next(x for x in good if sum(i != j for i, j in zip(a, x)) <= 2)
                level, choice = z.choose(a, z.Cut(c, m), reverse=reverse)
                check(level >= 2 and (level > 2 or choice == witness), "tile")
                certified += 1
    print("all pairs widths through 4 | Cert(4,2) forward + reverse", certified)


def rank_checks():
    total = 0
    for n in range(1, 13):
        seen = Counter()
        for x in words(n):
            h = sum(x)
            k = seen[h]
            check(z.rank_mask(x) == k and z.unrank(n, h, k) == x, "rank order")
            code = z.header(x, b"")
            expected = format(h, "0%db" % n.bit_length())
            width = (comb(n, h)-1).bit_length()
            if width:
                expected += format(k, "0%db" % width)
            check(show(code) == expected, "field padding")
            seen[h] += 1
            total += 1
        for h in range(n+1):
            rejected(lambda: z.unrank(n, h, comb(n, h)), "invalid rank")
    # With protected length 5 the first data size is 3. Weight one, rank 3.
    rejected(lambda: bytes(z.decode_headers(bytes(8) + bytes([0, 1, 1, 1]), 5)),
             "invalid rank")
    # With protected length 2 the first data size is 2. Weight 3.
    rejected(lambda: bytes(z.decode_headers(bytes(4) + bytes([1, 1]), 2)),
             "invalid weight")
    rejected(lambda: z.Cut(0, -2), "odd slope required")
    print("masks", total, "| invalid rank, weight and even slope rejected")


def encode(stream, n):
    pairs = list(islice(stream, n))
    check(len(pairs) == n, "short output")
    b, e = zip(*pairs)
    return bytes(b), bytes(e)


def collision():
    x = bytes(9)
    y = bytes(8) + bytes([1])
    tail = bytes([1, 0, 1, 1]) * 28
    rows = [encode(z.original_c2(a + tail), 100) for a in (x, y)]
    b, e = rows[0]
    check(rows[0] == rows[1] and b[:9] == e[:9] == y, "collision")
    check(direct(y, 0, 1) == (y, (2, 3)), "collision state")
    check(direct(b, 0, 1)[0] == e, "continuation")
    b, e = encode(z.original_c2(tail, 5, 7, -3, reverse=True), 96)
    check(e[:5] == tail[:5] and direct(b, 7, -3)[0] == e, "reverse editor")
    for codec in (z.forced_headers, z.reservations):
        check(encode(codec(x + tail), 100) != encode(codec(y + tail), 100), "lost bit")
    print("C2 000000000 and 000000001 -> B=E=000000001 state=(2,3) same through 100")


def champernowne(n):
    out = bytearray()
    value = 1
    while len(out) < n:
        out.extend(map(int, bin(value)[2:]))
        value += 1
    return bytes(out[:n])


def valuation(x):
    return (x & -x).bit_length() - 1


def universal(i):
    """One-based GF-634 with zero initial digits and epochs 16+s^2."""
    if i <= 1 << 16:
        return 0
    m = (i-1).bit_length()-1
    r = m.bit_length()-1
    q = 1 << (m - max(0, r//2 - (r-1).bit_length()))
    d = i - (1 << m)
    s = isqrt(m-16)
    bit = 0
    if s:
        w = bin(2 + valuation(s))[3:]
        period = 1 << (len(w).bit_length()-1)
        bit = int(w[(d-1) % period])
    return bit ^ int(d % q == 0 and valuation(d//q) % 2 == 0)


def batches(e, p):
    """Parse boundaries using integer inequalities and text fields."""
    s, r = max(1, p), 0
    while s < len(e):
        n = isqrt(s * (r+1))
        n += int(n*n < s * (r+1))
        pos = s+n
        w = n.bit_length()
        if pos+w > len(e):
            break
        h = int(show(e[pos:pos+w]), 2)
        length = w + (comb(n, h)-1).bit_length() + r
        end = pos+length
        if end > len(e):
            break
        yield s, r, n, h, end
        s, r = end, length


def adversary(n):
    # Choose all originals at each header opposite to their forced B bits.
    # They can change subsequent headers, hence the successive re-encodings.
    a = bytearray(n + 32)
    start = 1
    while True:
        b, e = encode(z.forced_headers(a), n)
        item = next((row for row in batches(e, 0) if row[0] == start), None)
        if item is None:
            return bytes(a)
        s, _, size, _, end = item
        a[s+size:end] = bytes(1-x for x in b[s+size:end])
        start = end


def check_trace():
    a = bytes([0, 1])*128
    b, e = encode(z.forced_headers(a), 192)
    check(show(b[9:15]) == "001000" and show(e[9:25]) == "1001000101011010",
          "worked trace")
    bad = e[:18] + bytes([1])*4 + e[22:]
    rejected(lambda: bytes(z.decode_headers(bad)), "invalid rank")
    for k in range(len(e)+1):
        target = max([min(k, 1)] + [s+n for s, _, n, _, _ in batches(e[:k], 0)])
        check(bytes(z.decode_headers(e[:k])) == a[:target], "mid-header")
        if k:
            check(encode(z.forced_headers(a), k) == (b[:k], e[:k]), "cut")
    print("alternating s=9 r=3 M=6 B=001000 E=100100 header=010|1011|010")
    print("cuts 0..192 exact | corrupted rank 15 of 15 rejected")


def exhaustive():
    for x in words(6):
        a = x + bytes([1, 0])*40
        for p in (0, 3, 7):
            for schedule in (z.square, z.jlog):
                limit = 6 if p >= 6 else p + schedule(6) + 1
                _, e = encode(z.reservations(a, schedule, p, -3, -5), limit)
                for k in (limit-1, limit):
                    got = bytes(z.decode_reservations(e[:k], schedule, p, -3, -5))
                    check(got == x[:5+(k == limit)], "reservation deadline")
            b, e = encode(z.forced_headers(a, p, -3, -5), 64)
            check(direct(b, -3, -5)[0] == e, "negative slope")
            check(bytes(z.decode_headers(e, p, -3, -5))[:6] == x, "header round trip")
    print("64 six-bit sources x 3 prefixes x 3 codecs | reservation deadlines exact")


def case(name, a, length, p, c, m):
    for mode, schedule in (("square", z.square), ("jlog", z.jlog), ("header", None)):
        row = iter(a)
        stream = (z.reservations(row, schedule, p, c, m) if schedule
                  else z.forced_headers(row, p, c, m))
        b, e = encode(stream, length)
        used = len(a)-len(bytes(row))
        check(length <= used <= length+z.block_size(length), "lookahead")
        check(b[:p] == a[:p] and direct(b, c, m)[0] == e, "true orbit")
        check(bytes(z.inverse(e, c, m)) == b, "prefix inverse")
        if schedule:
            j = 1
            while p+schedule(j) < length:
                check(e[p+schedule(j)] == a[j-1], "reservation")
                j += 1
            got = bytes(z.decode_reservations(e, schedule, p, c, m))
            target = max(p, j-1)
        else:
            target = max(1, p)
            for s, r, n, h, end in batches(e, p):
                target = s+n
                mask = bytes(x ^ y for x, y in zip(a[s:target], b[s:target]))
                check(sum(mask) == h and e[target:end] == z.header(mask, a[s-r:s]),
                      "header content")
                if name == "adversary":
                    check(all(x != y for x, y in zip(a[target:end], b[target:end])),
                          "adversarial header")
            got = bytes(z.decode_headers(e, p, c, m))
        check(got == a[:target] and len(got) == target, "decoded source")
        marginal, err_a = errors(a[:length], e, 2)
        _, err_b = errors(b, e, 2)
        edits = sum(x != y for x, y in zip(a, b))
        print(name, mode, length, p, c, m, edits, target, marginal, err_a, err_b,
              sha256(b+e).hexdigest()[:16])


def main():
    oracle()
    rank_checks()
    collision()
    check_trace()
    exhaustive()
    for j in range(1, 513):
        k = z.jlog(j)
        check((1 << (k-1)) < (j+2)**j <= (1 << k), "log rounding")
    print("source mode N P c m edits recovered maxE2 maxAE2 maxBE2 sha256(B||E)[:16]")
    case("zero", bytes(1100), 1024, 0, 0, 1)
    case("alternating", bytes([0, 1])*550, 1024, 7, -19, 5)
    case("Champernowne", champernowne(1100), 1024, 13, 11, -7)
    case("adversary", adversary(512), 512, 0, 0, 1)
    a = bytes(universal(i+1) for i in range(132000))
    check(a.index(1) == 131071 and universal((1 << 20)+1) == 1, "epoch and grid")
    case("GF-634", a, 131900, 131060, 0, 1)


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    main()
