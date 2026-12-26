"""Finite replay for affine parity cuts and editing. Standard library only."""

import sys
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import comb, isqrt


MULTIPLIERS = (3, 5, 7, 9, -3, 1, -1)
FIVE = (5, 1, 0, 1)
NEGATED = (5, -1, 0, -1)
FAMILY = (FIVE, NEGATED, (7, 1, -7, 3), (-3, -5, 2, -1))


def check(ok, label):
    if not ok:
        raise ValueError(label)


def reject(label, operation, *args):
    try:
        operation(*args)
    except ValueError as error:
        check(error.args == (label,), ("wrong rejection", error))
        return
    raise ValueError(("accepted corruption", label))


def valuation(n):
    check(n != 0, "zero valuation")
    return (n & -n).bit_length() - 1


def order(a, r):
    if a == 1:
        return 1
    if a == -1:
        return 1 if r == 1 else 2
    s, t = valuation(a - 1), valuation(a + 1)
    return 1 if r <= s else 1 << max(1, r - s - t + 1)


def certify_order(a, r, length, index):
    q = 1 << r
    check(length > 0 and length * index == q // 2, "index")
    check(pow(a, length, q) == 1, "return")
    check(length == 1 or pow(a, length // 2, q) != 1, "minimality")


def check_orders():
    for a in MULTIPLIERS + (17, -17, 33, -33, 65, -65):
        indices = []
        for r in range(1, 17):
            q = 1 << r
            length = order(a, r)
            index = (q // 2) // length
            certify_order(a, r, length, index)
            x, orbit = 1, set()
            while x not in orbit:
                orbit.add(x)
                x = a * x % q
            check(x == 1 and len(orbit) == length, "enumerated order")
            if r == 3:
                residues = sorted(orbit)
            if abs(a) != 1:
                h = valuation(a * a - 1)
                check(index <= 1 << (h - 2), "index bound")
                if r >= h:
                    check(index == 1 << (h - 2), "stable index")
            indices.append(index)
        if a in MULTIPLIERS:
            print(f"a={a} mod8={residues} indices r=1..4,16 {indices[:4] + indices[-1:]}")
    reject("index", certify_order, 5, 4, 4, 4)
    reject("return", certify_order, 7, 5, 2, 8)
    reject("minimality", certify_order, -3, 4, 8, 1)


def words(size):
    return product((0, 1), repeat=size)


def low(bits):
    return sum(b << i for i, b in enumerate(bits))


def direct(state, bits, tail=0):
    a, c, offset, slope = state
    y = offset + slope * (low(bits) + (tail << len(bits)))
    out = []
    for _ in bits:
        out.append(y % 2)
        y = (a * y + c) // 2 if y % 2 else y // 2
    return tuple(out), y


def run(state, bits, inverse=False):
    a, c, offset, slope = state
    check(a % 2 and c % 2, "odd parameters")
    check(slope % 2, "unit")
    out = []
    for x in bits:
        b = x ^ (offset % 2) if inverse else x
        y = offset + slope * b
        e = y % 2
        out.append(b if inverse else e)
        offset = (a**e * y + c * e) // 2
        slope *= a**e
    return tuple(out), (a, c, offset, slope)


def qvalue(a, c, parity):
    q = 1 << len(parity)
    places = (i for i, bit in enumerate(parity) if bit)
    return -c * sum((1 << i) * pow(a, -j - 1, q)
                    for j, i in enumerate(places)) % q


def certify_cut(state, bits, parity, final):
    a, c, offset, slope = state
    check(final[:2] == (a, c), "parameters")
    record, offset_at_end = direct(state, bits)
    check(record == parity, "record")
    check(final[3] == slope * a**sum(parity), "slope")
    check(offset_at_end == final[2], "lift")
    for tail in (-3, 2):
        record, end = direct(state, bits, tail)
        check(record == parity, "record")
        check(end == final[2] + final[3] * tail, "lift")
    q = 1 << len(bits)
    check(qvalue(a, c, parity) == (offset + slope * low(bits)) % q, "inverse sum")
    check(run(state, parity, True) == (bits, final), "inverse")
    check(run(tuple(x % q for x in state), bits)[0] == parity, "precision")


def check_cuts():
    count = 0
    for a in MULTIPLIERS:
        for c, offset, slope in ((1, 0, 1), (-5, -7, 3), (3, 8, -5)):
            state = a, c, offset, slope
            for r in range(1, 9):
                seen = set()
                for bits in words(r):
                    parity, final = run(state, bits)
                    certify_cut(state, bits, parity, final)
                    seen.add(parity)
                    count += 1
                    for reverse, row in enumerate((bits, parity)):
                        flipped = (1 - row[0],) + row[1:]
                        other = run(state, flipped, reverse)[0]
                        b, e = (other, flipped) if reverse else (flipped, other)
                        dx = low(b) - low(bits)
                        dy = qvalue(a, c, e) - qvalue(a, c, parity)
                        q = 1 << r
                        check(dx % 2 and dy * pow(dx, -1, q) % q == slope % q, "flip")
                check(len(seen) == 1 << r, "prefix bijection")
    bits = (1, 0, 1)
    parity, final = run(FIVE, bits)
    reject("record", certify_cut, FIVE, bits, (1-parity[0],) + parity[1:], final)
    reject("lift", certify_cut, FIVE, bits, parity, (5, 1, final[2] + 1, final[3]))
    reject("slope", certify_cut, FIVE, bits, parity, final[:3] + (final[3] + 2,))
    print(f"cuts={count} tails=-3,0,2 flips={2*count} corrupt orders=3 cuts=3 rejected")


def check_controls():
    zeros, ones = (0,) * 32, (1,) * 32
    for a, first in ((1, 1), (-1, 2)):
        state = (a, 1, 0, 1)
        check(run(state, zeros)[0] == zeros, "constant zero")
        check(run(state, ones)[0] == ones[:first] + zeros[first:], "constant one")
        for bits in words(8):
            parity, (_, _, offset, slope) = run(state, bits)
            check(abs(offset) <= 2 and abs(slope) == 1, "bounded sign")
            if a == 1:
                check(low(parity) == -low(bits) % 256, "negation")
    for x, y in ((3, 7), (7, 11)):
        bits = tuple((x >> i) & 1 for i in range(8))
        check(low(run((-1, 1, 0, 1), bits)[0]) == y, "noninvolution")
    reject("odd parameters", run, (1, 0, 0, 1), ones)
    for m in (0, 2):
        reject("unit", run, (5, 1, 0, m), ones)
    for bits in words(8):
        for a in (1, 257):
            check(run((a, -1, 0, 1), bits)[0] == bits, "identity")
        e = direct(FIVE, bits)[0]
        check(direct((5, 1, 0, 2), bits)[0] == (0,) + e[:-1], "delay")
        for m in (0, 256):
            check(direct((5, 1, 0, m), bits)[0] == zeros[:8], "collapse")
        check(direct((5, 1, -low(bits), 1), bits)[0] == zeros[:8], "late offset")
    # All two-state synchronous binary machines, both constant inputs and starts.
    cases = 0
    for table in product(range(4), repeat=4):
        for start, b in words(2):
            state, out = start, []
            for _ in range(12):
                state, e = divmod(table[2 * state + b], 2)
                out.append(e)
            check(out[1:-2] == out[3:], "period dividing two")
            cases += 1
    print(f"controls signs, identity, delay, collapse, late offset OK autonomous={cases}")


def passes(bits, parity, level):
    for width in range(1, level + 1):
        n = len(bits) - width + 1
        fair = Fraction(1, 1 << width)
        bound = Fraction(n, level)
        pairs = Counter((bits[i:i+width], parity[i:i+width]) for i in range(n))
        left = Counter(bits[i:i+width] for i in range(n))
        right = Counter(parity[i:i+width] for i in range(n))
        for v in words(width):
            if abs(right[v] - n * fair) > bound:
                return False
            for u in left:
                if abs(pairs[u, v] - left[u] * fair) > bound:
                    return False
    return True


def choose(source, states):
    size = len(source)
    for level in range(size, 1, -1):
        for bits in words(size):
            if sum(x != y for x, y in zip(source, bits)) > size // level:
                continue
            if all(passes(bits, run(state, bits)[0], level) for state in states):
                return bits
    return source


def field(value, width):
    check(0 <= value < 1 << width, "field overflow")
    return tuple((value >> i) & 1 for i in reversed(range(width)))


def rank_mask(mask):
    h, rank = sum(mask), 0
    for i, bit in enumerate(mask):
        if bit:
            rank += comb(len(mask) - i - 1, h)
            h -= 1
    return rank


def unrank(size, h, rank):
    check(0 <= h <= size, "count")
    check(0 <= rank < comb(size, h), "rank")
    result = []
    for places in reversed(range(size)):
        split = comb(places, h)
        bit = int(rank >= split)
        result.append(bit)
        rank -= bit * split
        h -= bit
    return tuple(result)


def batch_size(s, debt):
    return 1 + isqrt(s * (debt + 1) - 1)


def encode(source, family, protected, batches):
    states = list(family)
    row, headers = [], []

    def emit(bits):
        row.extend(bits)
        for i, state in enumerate(states):
            states[i] = run(state, bits)[1]

    def data(end):
        while len(row) < end:
            t = len(row)
            size = (t + 2).bit_length() - 1
            block = source[t:min(end, t + size)]
            emit(choose(block, states) if len(block) == size else block)

    emit(source[:max(protected, int(batches > 0))])
    if not batches:
        data(len(source))
    debt = 0
    for _ in range(batches):
        s = len(row)
        size = batch_size(s, debt)
        end = s + size
        check(end <= len(source), "source exhausted")
        data(end)
        mask = tuple(x ^ y for x, y in zip(source[s:end], row[s:end]))
        h = sum(mask)
        w, d = size.bit_length(), (comb(size, h) - 1).bit_length()
        header = field(h, w) + field(rank_mask(mask), d) + source[s-debt:s]
        headers.append((end, size, h, w, d))
        emit(run(states[0], header, True)[0])
        debt = len(header)
        check(len(row) <= len(source), "header past source")
    for state, final in zip(family, states):
        certify_cut(state, tuple(row), run(state, row)[0], final)
    return tuple(row), headers


def decode(parity, designated, protected):
    bits = run(designated, parity, True)[0]
    s, debt = max(1, protected), 0
    result = list(bits[:s])
    while s < len(bits):
        size = batch_size(s, debt)
        end = s + size
        mid = end + size.bit_length()
        if mid > len(bits):
            break
        h = low(reversed(parity[end:mid]))
        check(h <= size, "count")
        last = mid + (comb(size, h) - 1).bit_length()
        if last > len(bits):
            break
        mask = unrank(size, h, low(reversed(parity[mid:last])))
        if last + debt > len(bits):
            break
        result.extend(parity[last:last+debt])
        result.extend(b ^ x for b, x in zip(bits[s:end], mask))
        s, debt = last + debt, last + debt - end
    return tuple(result)


def check_editing():
    for size in range(1, 10):
        counts = Counter()
        for mask in words(size):
            h = sum(mask)
            check(rank_mask(mask) == counts[h], "lex rank")
            check(unrank(size, h, counts[h]) == mask, "unrank")
            counts[h] += 1
    plain, _ = encode((0,) * 9, (FIVE,), 0, 0)
    check(plain == (0,) * 8 + (1,), "ordinary C2")
    check(run(FIVE, plain) == (plain, (5, 1, 3, 5)), "ordinary state")
    print("ordinary 000000000 -> B=E=000000001 final=(3,5)")
    rejected = set()
    for family, protected in (((FIVE,), 0), (FAMILY, 3)):
        source = ((0, 1) * 2048 if not protected else
                  tuple(i.bit_count() % 2 for i in range(4096)))
        bits, headers = encode(source, family, protected, 5)
        n = len(bits)
        check(bits[:protected] == source[:protected], "protected prefix")
        e = direct(FIVE, bits)[0]
        scaled = direct(NEGATED, bits)[0]
        check(e == scaled, "scaled records")
        check(set(zip(e, scaled)) == {(0, 0), (1, 1)}, "diagonal")
        for state in family:
            partner = direct(state, bits)[0]
            other = run(state, partner, True)[0]
            check(other == bits and direct(FIVE, other)[0] == e, "other partner")
            check(decode(run(FIVE, other)[0], FIVE, protected) == source[:headers[-1][0]],
                  "recovery via other partner")
        for cut in range(n + 1):
            target = min(cut, max(protected, 1))
            debt = 0
            for end, size, h, w, d in headers:
                debt += w + d
                if end + debt <= cut:
                    target = end
            check(decode(e[:cut], FIVE, protected) == source[:target], "deadline")
        for end, size, h, w, d in headers:
            for label, pos, width, limit in (
                ("count", end, w, size), ("rank", end+w, d, comb(size, h)-1)
            ):
                if limit + 1 < 1 << width:
                    damaged = e[:pos] + field(limit + 1, width) + e[pos+width:]
                    reject(label, decode, damaged, FIVE, protected)
                    rejected.add(label)
        recovered = decode(e, FIVE, protected)
        check(any(h for _, _, h, _, _ in headers), "edited data")
        digest = sha256(bytes(bits + e)).hexdigest()
        print(f"family={len(family)} P={protected} n={n} decoded={len(recovered)} "
              f"weights={[x[2] for x in headers]} diagonal only")
        print("B[:25]=" + "".join(map(str, bits[:25])) + " E[:25]=" + "".join(map(str, e[:25])))
        print(f"sha256(B||E)={digest}")
    check(rejected == {"count", "rank"}, "missing header rejections")
    print("all prefix deadlines OK corrupt count and rank rejected")


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    check_orders()
    check_cuts()
    check_controls()
    check_editing()
