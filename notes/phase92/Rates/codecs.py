"""Chronological binary strings. Public parameters P, c, m. No external inputs."""
from collections import Counter
from itertools import islice, product


def field(x, width):
    if x < 0 or x >= 1 << width:
        raise ValueError("integer out of range")
    return format(x, "0%db" % width) if width else ""


def xor(x, y):
    return "".join("01"[a != b] for a, b in zip(x, y, strict=True))


def step(state, bit, inverse=False):
    c, m = state
    if not m % 2 or bit not in ("0", "1"):
        raise ValueError("invalid slope or bit")
    other = str(int(bit) ^ (c & 1))
    x, e = (other, bit) if inverse else (bit, other)
    f = 1 if e == "0" else 3
    return other, ((f * (c + m * int(x)) + int(e)) // 2, f * m)


def run(state, word, inverse=False):
    out = []
    for bit in word:
        digit, state = step(state, bit, inverse)
        out.append(digit)
    return "".join(out), state


def tests(x, y, j):
    if len(x) != len(y) or not 2 <= j <= len(x):
        raise ValueError("test dimensions")
    for a in range(1, j + 1):
        z, q = len(x) - a + 1, 1 << a
        pairs = Counter((x[i:i+a], y[i:i+a]) for i in range(z))
        left, right, partners = Counter(), Counter(), Counter()
        for (u, v), count in pairs.items():
            left[u] += count
            right[v] += count
            partners[u] += 1
        if len(right) < q and j > q:
            return False
        if any(j * abs(q * k - z) > q * z for k in right.values()):
            return False
        if any(partners[u] < q and j * k > q * z for u, k in left.items()):
            return False
        if any(j * abs(q*k - left[u]) > q*z for (u, _), k in pairs.items()):
            return False
    return True


def eligible(source, state, mask, j):
    if not j:
        return True  # transport-only fixtures or copy fallback
    if mask.count("1") * j > len(source):
        return False
    x = xor(source, mask)
    return tests(x, run(state, x)[0], j)


def words(length):
    return (field(k, length) for k in range(1 << length))


def coverage(length, j):
    """One integer bit set per admissible mask. Bit order is source, c, m."""
    if not 2 <= j <= length:
        raise ValueError("level")
    size = 1 << length
    good = []
    for x in words(length):
        row = bytearray()
        for c in range(size):
            for m in range(1, size, 2):
                row.append(tests(x, run((c, m), x)[0], j))
        good.append(int.from_bytes(row, "little"))
    shift = 8 * size * (size // 2)
    result = {}
    for mask in words(length):
        if mask.count("1") * j <= length:
            value = 0
            for source in reversed(range(size)):
                value = (value << shift) | good[source ^ int(mask, 2)]
            result[mask] = value
    target = int.from_bytes(b"\x01" * (size**3 // 2), "little")
    return result, target


def search(length, j, limit, exhaustive=False):
    covers, target = coverage(length, j)
    if exhaustive:
        for masks in product(covers, repeat=limit):
            seen = 0
            for mask in masks:
                seen |= covers[mask]
            if seen == target:
                return masks
        return None
    chosen = []
    for _ in range(limit):
        mask = max(covers, key=lambda x: (covers[x] & target).bit_count())
        target &= ~covers[mask]
        chosen.append(mask)
        if not target:
            return tuple(chosen)
    return None


def log(x):
    return x.bit_length() - 1


def layout(s, exhaustive=False):
    """Batch length, level and menu. Exact integer schedules."""
    l, cap = log(s + 2), log(log(s + 4))
    width = max(1, (cap - 1).bit_length())
    factor = (cap + 4)**2 if exhaustive else width**2
    batch = min(s, (s * factor + l - 1) // l)
    for j in range(l, 1, -1):
        for k in (range(1, cap + 1) if exhaustive else (cap,)):
            length = l // (k + 4) if exhaustive else l
            if length >= j*j and batch >= length:
                masks = search(length, j, k, exhaustive)
                if masks:
                    return batch, j, masks
    return batch, 0, ("0",)


def get_width(menu):
    if not menu or not menu[0] or any(len(x) != len(menu[0]) or
                                      set(x) - set("01") for x in menu):
        raise ValueError("invalid menu")
    return (len(menu) - 1).bit_length()


def encode(source, P=0, c=0, m=1, schedule=layout, trace=None):
    """Yield (ordinary, parity), reading at most the current tile ahead."""
    src, state, s = iter(source), (c, m), max(1, P)
    if P < 0 or not m % 2:
        raise ValueError("parameters")
    for bit in islice(src, s):
        e, state = step(state, bit)
        yield bit, e
    debt = ""
    while True:
        batch, j, menu = schedule(s)
        length, width = len(menu[0]), get_width(menu)
        indices = []
        for _ in range(batch // length):
            block = "".join(islice(src, length))
            if len(block) < length:
                return
            index = next((k for k, mask in enumerate(menu)
                          if eligible(block, state, mask, j)), None)
            if index is None:
                raise ValueError("uncovered triple")
            indices.append(field(index, width))
            if trace is not None:
                trace.append((s, state, block, menu[index], index))
            for bit in xor(block, menu[index]):
                e, state = step(state, bit)
                yield bit, e
        for _ in range(batch % length):
            bit = next(src, None)
            if bit is None:
                return
            e, state = step(state, bit)
            yield bit, e
        header, displaced = "".join(indices) + debt, []
        for e in header:
            a = next(src, None)
            if a is None:
                return
            displaced.append(a)
            bit, state = step(state, e, True)
            yield bit, e
        debt = "".join(displaced)
        s += batch + len(header)


def decode(parity, P=0, c=0, m=1, schedule=layout):
    """Maximal whole-batch commitment plus available startup."""
    if P < 0 or not m % 2:
        raise ValueError("parameters")
    ordinary, _ = run((c, m), parity, True)
    s, r = max(1, P), 0
    out = [ordinary[:s]]
    while s < len(parity):
        batch, _, menu = schedule(s)
        length, width = len(menu[0]), get_width(menu)
        pos = s + batch
        if pos > len(parity):
            break
        data = []
        for i in range(s, s + batch - batch % length, length):
            if pos + width > len(parity):
                return "".join(out)
            index = int(parity[pos:pos+width] or "0", 2)
            if index >= len(menu):
                raise ValueError("illegal menu index")
            data.append(xor(ordinary[i:i+length], menu[index]))
            pos += width
        if pos + r > len(parity):
            break
        out.append(parity[pos:pos+r])
        out.extend(data)
        out.append(ordinary[s + batch - batch % length:s + batch])
        s, r = pos + r, pos + r - s - batch
    return "".join(out)


def deadline(n, P=0, schedule=layout):
    s, r = max(1, P), 0
    if n <= s:
        return n
    while s - r < n:
        batch, _, menu = schedule(s)
        r += (batch // len(menu[0])) * get_width(menu)
        s += batch + r
    return s


def proposal(source, state, label, masks, debt=None, j=2):
    """One finite tree proposal. debt=None selects the general rule.

    In sparse mode source starts with the owed originals and debt
    gives the NEW header length.
    """
    h = 0 if debt is None else debt
    old = 0 if debt is None else h - len(label)
    if old < 0 or len(source) != sum(map(len, masks)) + h * len(masks):
        raise ValueError("proposal dimensions")
    _, state = run(state, label, True)
    parity = [label]
    bad = 0
    p = 0
    for mask in masks:
        forced = source[p:p+h]
        p += h
        block = source[p:p+len(mask)]
        p += len(mask)
        bad += not eligible(block, state, mask, j)
        row, state = run(state, xor(block, mask))
        parity.extend((row, forced))
        _, state = run(state, forced, True)
    return "".join(parity), state, bad


def recover_branch(parity, state, d, masks, debt=None):
    """Given the public table entry selected by the label, decode a cut."""
    b, _ = run(state, parity, True)
    p, parts = d, []
    for mask in masks:
        q = p + len(mask)
        if debt is None:
            available = b[p:q]
            parts.append(xor(available, mask[:len(available)]))
            p = q
        else:
            if q + debt > len(b):
                break
            parts.extend((parity[q:q+debt], xor(b[p:q], mask)))
            p = q + debt
    return "".join(parts)


def c2(source, state=(0, 1)):
    """Old unreserved control on a whole number of blocks."""
    s, row = 0, ""
    while s < len(source):
        length = log(s + 2)
        block = source[s:s+length]
        if len(block) != length:
            raise ValueError("truncated C2 block")
        x = next((x for j in range(length, 1, -1) for x in words(length)
                  if eligible(block, state, xor(x, block), j)), block)
        _, state = run(state, x)
        row += x
        s += length
    return row, state
