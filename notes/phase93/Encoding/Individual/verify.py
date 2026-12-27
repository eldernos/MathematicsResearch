"""Finite replay. Chronological binary strings, exact integers only."""
from collections import Counter
from functools import cache
from itertools import product
from math import isqrt
import sys


def check(ok, label):
    if not ok:
        raise RuntimeError(label)


def rejected(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise RuntimeError("accepted invalid field")


def words(n):
    return map("".join, product("01", repeat=n))


def toggle(x, i):
    return x[:i] + str(1 - int(x[i])) + x[i+1:]


def field(k, width):
    return format(k, f"0{width}b") if width else ""


def xor(x, y):
    return "".join(str(int(a != b)) for a, b in zip(x, y, strict=True))


def step(state, digit, inverse=False):
    c, u = state
    if digit not in ("0", "1") or not u % 2:
        raise ValueError("invalid digit or slope")
    other = str(int(digit) ^ (c & 1))
    x, e = (other, digit) if inverse else (digit, other)
    f = 1 + 2 * int(e)
    return other, ((f * (c + u * int(x)) + int(e)) // 2, f * u)


def run(state, row, inverse=False):
    out = []
    for digit in row:
        y, state = step(state, digit, inverse)
        out.append(y)
    return "".join(out), state


def passes(x, y, level):
    for a in range(1, level + 1):
        z, q = len(x) - a + 1, 1 << a
        left = Counter(x[i:i+a] for i in range(z))
        right = Counter(y[i:i+a] for i in range(z))
        pairs = Counter((x[i:i+a], y[i:i+a]) for i in range(z))
        for v in words(a):
            if level * abs(q * right[v] - z) > q * z:
                return False
            if any(level * abs(q * pairs[u, v] - total) > q * z
                   for u, total in left.items()):
                return False
    return True


@cache
def greedy(length, level, cap):
    size = 1 << length
    covers = {mask: set() for mask in words(length)
              if mask.count("1") * level <= length}
    unseen = set()
    for c, u, x in product(range(size), range(1, size, 2), words(length)):
        valid = passes(x, run((c, u), x)[0], level)
        unseen.add((c, u, x))
        if valid:
            for mask in covers:
                covers[mask].add((c, u, xor(x, mask)))
    menu = []
    for _ in range(cap):
        best = max(covers, key=lambda mask: len(unseen & covers[mask]))
        menu.append(best)
        unseen -= covers[best]
        if not unseen:
            return tuple(menu)
    return ()


@cache
def layout(s):
    ell = (s + 2).bit_length() - 1
    k = ((s + 4).bit_length() - 1).bit_length() - 1
    w = max(1, (k - 1).bit_length())
    size = min(s, (s*w*w + ell - 1) // ell)
    for j in range(isqrt(ell), 1, -1):
        if size >= ell:
            menu = greedy(ell, j, k)
            if menu:
                return size, j, menu
    return size, 0, ("0",)


def encode(source, flag, p=0, initial=(0, 1), plan=layout):
    """Encode a finite source ending exactly on a batch boundary."""
    s = max(1, p)
    if p < 0 or len(source) < s or set(source) - set("01"):
        raise ValueError("source")
    row, state = run(initial, source[:s])
    debt = ""
    while s < len(source):
        size, j, menu = plan(s)
        length, width = len(menu[0]), (len(menu) - 1).bit_length()
        indices = ""
        pos = s
        while pos + length <= s + size:
            block = source[pos:pos+length]
            for k, mask in enumerate(menu):
                x = xor(block, mask)
                y, end = run(state, x)
                if not j or (j * mask.count("1") <= length and passes(x, y, j)):
                    row += y
                    state = end
                    indices += field(k, width)
                    break
            else:
                raise ValueError("uncovered tile")
            pos += length
        frag, state = run(state, source[pos:s+size])
        row += frag
        body = indices + debt
        start = s + size
        s = start + len(body) + flag
        if s > len(source):
            raise ValueError("partial batch")
        debt = source[start:s]
        row += body
        _, state = run(state, body, True)
        if flag:
            bit = "0" if "1" in debt else "1"
            row += bit
            _, state = step(state, bit, True)
    return row


def decode(row, flag, p=0, initial=(0, 1), plan=layout):
    """Commit whole batches, exposing a known suffix without duplicating it."""
    if p < 0:
        raise ValueError("prefix")
    ordinary, _ = run(initial, row, True)
    s, r, last = max(1, p), 0, None
    base, known = ordinary[:s], ""
    while s < len(row):
        size, _, menu = plan(s)
        length, width = len(menu[0]), (len(menu) - 1).bit_length()
        at = s + size
        if at > len(row):
            break
        data = ""
        for i in range(size // length):
            if at + width > len(row):
                return base + known
            k = int(row[at:at+width] or "0", 2)
            if k >= len(menu):
                raise ValueError("index")
            at += width
            offset = s + i * length
            data += xor(ordinary[offset:offset+length], menu[k])
        data += ordinary[s+len(data):s+size]
        old = row[at:at+r]
        if last == "1" and "1" in old:
            raise ValueError("contradicts zero flag")
        if len(old) < r:
            break
        if last == "0" and "1" not in old:
            raise ValueError("contradicts nonzero flag")
        end = at + r + flag
        if end > len(row):
            break
        base += old + data
        s, r = end, end - s - size
        last = row[end-1] if flag else None
        known = "0"*r if last == "1" else "1" if last == "0" and r == 1 else ""
    return base + known


# Independent oracle. No cut recurrence, inverse, decoder or production layout.
def direct(ordinary, initial):
    c, u = initial
    value = c + u * sum((bit == "1") << i for i, bit in enumerate(ordinary))
    out = ""
    for _ in ordinary:
        out += str(value % 2)
        value = (3*value + 1) // 2 if value % 2 else value // 2
    return out


@cache
def acceptable(x, y):
    # Level two, evaluated by doubled signed counts including absent partners.
    for a in (1, 2):
        z = len(x) + 1 - a
        for v in words(a):
            signs = [(1 << a) * (y[i:i+a] == v) - 1 for i in range(z)]
            for u in ("", *words(a)):
                total = sum(t for i, t in enumerate(signs) if x.startswith(u, i))
                if 2 * abs(total) > (1 << a) * z:
                    return False
    return True


def verify_menu():
    trials = list(product(words(4), range(16), range(1, 16, 2)))
    remaining = set(trials)
    masks = []
    for _ in range(2):
        scores = []
        for mask in words(4):
            if mask.count("1") > 2:
                continue
            hits = set()
            for source, c, u in remaining:
                x = format(int(source, 2) ^ int(mask, 2), "04b")
                if acceptable(x, direct(x, (c, u))):
                    hits.add((source, c, u))
            scores.append((mask, hits))
        winner, hits = max(scores, key=lambda entry: len(entry[1]))
        remaining -= hits
        masks.append(winner)
    check(not remaining and masks == ["0000", "0001"], "oracle greedy")
    check(layout(14) == (4, 2, tuple(masks)), "public menu")
    return len(trials)


def oracle(source, initial, start, batches, flag):
    """Batches are independently specified (data size, tile length) pairs."""
    x = source[:start]
    lengths = list(range(start + 1))
    base = start
    headers, indices = [], []
    owed = ""
    for size, length in batches:
        s = len(x)
        body = ""
        for _ in range(size // length):
            raw = source[len(x):len(x)+length]
            if length == 4:
                for index in (0, 1):
                    trial = format(int(raw, 2) ^ index, "04b")
                    if acceptable(trial, direct(x + trial, initial)[-4:]):
                        x += trial
                        body += str(index)
                        indices.append(index)
                        break
                else:
                    raise RuntimeError("oracle coverage")
            else:
                x += raw
        x += source[len(x):s+size]
        begin = len(x)
        body += owed
        end = begin + len(body) + flag
        owed = source[begin:end]
        if flag:
            body += str(int(owed == "0" * len(owed)))
        for e in body:
            candidates = [b for b in "01" if direct(x + b, initial)[-1] == e]
            check(len(candidates) == 1, "forcing")
            x += candidates[0]
        lengths.extend([lengths[-1]] * (end - s - 1))
        base = begin
        known = flag and (len(owed) == 1 or "1" not in owed)
        lengths.append(end if known else base)
        headers.append((s, begin, end))
    check(len(x) == len(source), "fixture size")
    return direct(x, initial), lengths, headers, indices


def compare(source, p, state, batches, flag):
    row, lengths, headers, indices = oracle(source, state, max(1, p), batches, flag)
    check(encode(source, flag, p, state) == row, "whole integer parity")
    for cut, n in enumerate(lengths):
        check(decode(row[:cut], flag, p, state) == source[:n], ("cut", cut))
    return row, headers, indices


def isolation(table, n):
    """First isolating lengths for every source, by prefix partition."""
    result = {}
    for k in range(len(next(iter(table.values()))) + 1):
        fibers = {}
        for x, y in table.items():
            fibers.setdefault(y[:k], set()).add(x[:n])
        for x, y in table.items():
            if len(fibers[y[:k]]) == 1:
                result.setdefault(x, k)
    return result


def exhaustive(flag):
    sizes = (1, 2, 3) if flag else (1, 1, 2, 3, 3)
    total = 13 if flag else 11
    table = {}
    for x in words(total):
        row, headers, _ = compare(x, 0, (-3, 5), [(m, 1) for m in sizes], flag)
        table[x] = row
    for n in range(1, total + 1):
        iso = isolation(table, n)
        for cut in range(n + 1):
            count = sum(k <= cut for k in iso.values())
            check(count <= 1 << (total + cut - n), "fair counting")
        if not flag:
            check(set(iso.values()) == {n}, "unmodified copying profile")
        elif n <= 10:
            expected = n if n <= 5 else n + 5 if n <= 7 else 12
            check(max(iso.values()) == expected, ("deadline", n))
    successes = failures = 0
    if flag:
        for _, begin, end in headers:
            iso = isolation(table, end)
            for x, y in table.items():
                zero = "1" not in x[begin:end]
                check(y[end-1] == str(int(zero)), "flag meaning")
                if zero or end == begin + 1:
                    check(iso.get(x) == end, "exact isolation")
                else:
                    check(iso.get(x, total + 1) > end, "ambiguous nonzero")
                successes += zero
                failures += not zero
    return len(table), total + 1, successes, failures


def protected(flag):
    # Same two data lengths but different starts, debts and entering states.
    state = (3, -3)
    first = "01" * 7
    size = 29 if flag else 26
    seen = set()
    rows = {}
    for raw in words(11):
        x = (first + raw + "1011")[:size]
        y, headers, indices = compare(x, 14, state, [(4, 4), (5, 4)], flag)
        seen.update(indices)
        rows[x] = y
    check(seen == {0, 1}, "menu use")
    if flag:
        # Compare first-header originals differing in one bit, all else equal.
        for x, y in rows.items():
            for i in (18, 19):
                if x[37-i] == "1":
                    other = rows[toggle(x, i)]
                    pos = 26 + i - 18
                    check(other[:pos] == y[:pos] and other[pos] != y[pos],
                          "retransmission collision")
        iso = isolation(rows, 20)
        check(max(iso.values()) == 28, "protected worst case")
        check(all(iso[x] == 20 for x in rows if x[18:20] == "00"),
              "protected zero")
        check(all(max(isolation(rows, n).values()) == 28 for n in range(21, 26)),
              "data before last flag")
    return len(rows), size + 1


def corruptions():
    # Public transport fixture has a spare two-bit index.
    def spare(_):
        return 4, 2, ("0000", "0001", "0010")

    for flag in (False, True):
        check(decode("000001", flag, 0, (0, 1), spare) == "0", "partial field")
        rejected(decode, "0000011", flag, 0, (0, 1), spare)
        rejected(decode, "012", flag)
        rejected(encode, "0", flag, 0, (0, 2))
        rejected(encode, "Z", flag)
    for bits in ("00", "01", "11"):
        row = encode("0"*5 + bits + "0"*6, True)
        rejected(decode, toggle(row, 6), True)
        if bits != "11":
            rejected(decode, toggle(row, 11), True)
    # A legal substitution can still describe another source.
    row = encode("0"*13, True)
    check(decode(toggle(row, 12), True) == "0"*10, "legal substitution")


def squares():
    prev, n = 0, 4
    for _ in range(8):
        nxt = (2*n + 1)**2
        count = isqrt(nxt-1) - isqrt(n)
        check(count == 2*n - isqrt(n) > n - prev, "slots")
        check((isqrt(n) + n - prev)**2 < nxt, "last payload")
        prev, n = n, nxt
    table = {}
    for x in words(4):
        y = list("01"*18)  # arbitrary finite background
        y[3] = str(int(x == "0000"))
        for k, bit in enumerate(x, 3):
            y[k*k-1] = bit
        table[x] = "".join(y)
        check("".join(y[i-1] for i in (9, 16, 25, 36)) == x, "payload")
    iso = isolation(table, 4)
    check(iso["0000"] == 4 and min(v for x, v in iso.items() if "1" in x) > 4,
          "square isolation")


def budgets():
    # g(2^i) = cap. A complete group d has 2^d terms of weight 2^(-2d).
    # At i = 2^d - 1 the inclusive tail is exactly 2^(1-d).
    jumps = [(1 << (3*j + 1)) - 1 for j in range(1, 6)]
    previous = 0
    for j, i in enumerate(jumps, 1):
        d = (i + 1).bit_length() - 1
        check(d == 3*j + 1 and i >= 2*previous + 5, "tail and spacing")
        check(i.bit_length() - 1 < d, "strict jump")
        # Symbolic comparison in the exponent after the factor 2^j.
        check(1 - d + j == -2*j, "weighted tail")
        previous = i

    def h(i):
        return 2 * ((i+1).bit_length() - 1) - sum(t <= i for t in jumps)

    last = 0
    for i in range(jumps[-1] + 1):
        check(h(i) >= last, "monotone minorant")
        last = h(i)
    # Every cut through two epochs beyond the first flag exponent.
    limit = 1 << (jumps[0] + 3)
    starts, ends = [1], [1]
    for i in range(limit.bit_length()):
        size = max(8, h(i))
        for t in range(1 << i, 2 << i, size):
            starts.append(t + 1)
            ends.append(min(t + size, 2 << i))
    flag = 4 << jumps[0]
    check(flag in ends, "aligned suffix")
    p = q = 0
    for n in range(1, limit + 1):
        i = n.bit_length() - 1
        allowance = 2 * ((i+1).bit_length() - 1)
        deadline = n + allowance + 16
        core = deadline - int(deadline >= flag)
        while starts[p] <= n:
            p += 1
        while ends[q] <= core:
            q += 1
        check(q >= p and core - q >= n - p + h(i) + 3, "all-cut count")
        check(ends[p-1] >= n and not (starts[p-1] <= flag < n), "guard")
    # Exact finite model with a lookahead permutation of the retained bits.
    # Two blocks of four, a flag at eight and an optional longer test to 12.
    for stop in (8, 12):
        table = {}
        for x in words(12):
            rest = x[1:4] + x[5:8] + x[9:]
            row = rest[:3][::-1] + x[0] + rest[3:6][::-1]
            table[x] = row + str(int("1" not in x[4:stop])) + x[4] + rest[6:] + x[8]
        iso = isolation(table, stop)
        check(all(iso[x] == 8 for x in table if "1" not in x[4:stop]), "flag cut")
        if stop == 8:
            for n in range(1, 13):
                check(min(isolation(table, n).values()) >= n, "no early isolation")
    return jumps, limit


def main():
    squares()
    print("square schedules 8, first-block sources 16, zero cut 4")
    jumps, limit = budgets()
    print("jump exponents", *jumps, "deadline cuts", limit)
    print("delayed bits 4096 sources per test, zero cuts L(8)=8 L(12)=8")
    print("greedy oracle triples", verify_menu(), "menu", *layout(14)[2])
    for flag in (False, True):
        name = "flag" if flag else "original"
        sources, cuts, zero, nonzero = exhaustive(flag)
        print(name, "sources", sources, "cuts each", cuts,
              "zero flags", zero, "nonzero flags", nonzero)
        sources, cuts = protected(flag)
        print(name, "protected sources", sources, "cuts each", cuts, "indices 0 1")
    corruptions()
    print("spare index, invalid digit/slope and contradictory debt rejected")
    print("valid substitution accepted")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    main()
