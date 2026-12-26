"""One byte per bit (0 or 1), in chronological order. Encoders yield (B_i, E_i).
Supply an infinite iterable to an encoder. Decoders accept finite parity prefixes.
"""
from collections import Counter
from itertools import islice
from math import comb, isqrt


def _bits(row):
    for bit in row:
        if bit not in (0, 1):
            raise ValueError("nonbinary digit")
        yield bit


def _read(row, size):
    word = bytes(islice(row, size))
    if len(word) != size:
        raise ValueError("source exhausted inside an encoder request")
    return word


class Cut:
    def __init__(self, c=0, m=1):
        if not m & 1:
            raise ValueError("odd slope required")
        self.c, self.m = c, m

    def emit(self, b):
        y = self.c + self.m * b
        e = y & 1
        if e:
            y = 3 * y + 1
            self.m *= 3
        self.c = y // 2
        return b, e

    def force(self, e):
        return self.emit(e ^ (self.c & 1))


def inverse(parity, c=0, m=1):
    cut = Cut(c, m)
    for e in _bits(parity):
        yield cut.force(e)[0]


def passes(word, parity, level):
    """Complete starts, including the tests for missing words and pairs."""
    for width in range(1, level + 1):
        n = len(word) - width + 1
        q = 1 << width
        pairs = Counter((word[i:i+width], parity[i:i+width]) for i in range(n))
        left, right, degree = Counter(), Counter(), Counter()
        for (u, v), count in pairs.items():
            left[u] += count
            right[v] += count
            degree[u] += 1
        if len(right) < q and level > q:
            return False
        if any(level * abs(q * k - n) > q * n for k in right.values()):
            return False
        if any(degree[u] < q and level * k > q * n for u, k in left.items()):
            return False
        if any(level * abs(q * k - left[u]) > q * n for (u, _), k in pairs.items()):
            return False
    return True


def _ball(source, radius, start=0):
    """Tuple order with infeasible subtrees pruned."""
    if not radius or start == len(source):
        yield source[start:]
        return
    for b in (0, 1):
        for tail in _ball(source, radius - (source[start] ^ b), start + 1):
            yield bytes([b]) + tail


def choose(source, cut, *, reverse=False):
    """Original single-state C2. Trial states are disposable."""
    n = len(source)
    mask = (1 << n) - 1
    c, m = cut.c & mask, cut.m & mask
    for level in range(n, 1, -1):
        for word in _ball(source, n // level):
            trial = Cut(c, m)
            if reverse:
                partner = bytes(trial.force(e)[0] for e in word)
            else:
                partner = bytes(trial.emit(b)[1] for b in word)
            if passes(word, partner, level):
                return level, word
    return 0, source


def block_size(t):
    return (t + 2).bit_length() - 1


def original_c2(source, p=0, c=0, m=1, *, reverse=False):
    """If reverse, edit a supplied parity row and emit (ordinary, edited parity)."""
    row, cut = _bits(source), Cut(c, m)
    if p < 0:
        raise ValueError("negative prefix")
    step = cut.force if reverse else cut.emit
    for _ in range(p):
        yield step(_read(row, 1)[0])
    t = p
    while True:
        n = block_size(t)
        x = _read(row, n)
        _, word = choose(x, cut, reverse=reverse)
        for digit in word:
            yield step(digit)
        t += n


def square(j):
    return j * j


def jlog(j):
    # ceil(log2((j+2)^j)), exact also at powers of two
    return ((j + 2)**j - 1).bit_length()


def reservations(source, schedule=square, p=0, c=0, m=1):
    row, cut = _bits(source), Cut(c, m)
    saved = bytearray()
    if p < 0:
        raise ValueError("negative prefix")
    for _ in range(p):
        saved.extend(_read(row, 1))
        yield cut.emit(saved[-1])
    t, j = p, 1
    while True:
        stop = p + schedule(j)
        if stop < t:
            raise ValueError("reservations must increase")
        while t < stop:
            n = min(stop - t, block_size(t))
            x = _read(row, n)
            saved.extend(x)
            _, word = choose(x, cut)
            for b in word:
                yield cut.emit(b)
            t += n
        saved.extend(_read(row, 1))
        yield cut.force(saved[j - 1])
        t, j = stop + 1, j + 1


def decode_reservations(parity, schedule=square, p=0, c=0, m=1):
    """Use the protected prefix directly, then only read the reserved digits."""
    row, cut = _bits(parity), Cut(c, m)
    if p < 0:
        raise ValueError("negative prefix")
    for _ in range(p):
        e = next(row, None)
        if e is None:
            return
        yield cut.force(e)[0]
    j = p + 1
    stop = None
    for t, e in enumerate(row, p):
        if stop is None:
            stop = p + schedule(j)
        if t == stop:
            yield e
            j += 1
            stop = None


def batch_size(s, r):
    return 1 + isqrt(s * (r + 1) - 1)


def _subset(n, h, *, mask=None, rank=None):
    """Walk weight-h masks in tuple order, zero branch first."""
    if not 0 <= h <= n:
        raise ValueError("invalid weight")
    count = comb(n, h)
    encoding = mask is not None
    if encoding:
        rank = 0
    elif rank is None or not 0 <= rank < count:
        raise ValueError("invalid rank")
    out = bytearray()
    for k in range(n, 0, -1):
        zeros = count * (k - h) // k
        bit = mask[n-k] if encoding else int(rank >= zeros)
        if bit:
            rank += zeros if encoding else -zeros
            h -= 1
            count -= zeros
        else:
            count = zeros
        out.append(bit)
    return rank if encoding else bytes(out)


def unrank(n, h, rank):
    return _subset(n, h, rank=rank)


def rank_mask(mask):
    mask = bytes(_bits(mask))
    return _subset(len(mask), sum(mask), mask=mask)


def field(value, width):
    if value < 0 or value.bit_length() > width:
        raise ValueError("integer does not fit")
    return bytes((value >> i) & 1 for i in reversed(range(width)))


def number(bits):
    value = 0
    for bit in bits:
        value = 2 * value + bit
    return value


def header(mask, previous):
    n, h = len(mask), sum(mask)
    width = (comb(n, h) - 1).bit_length()
    return field(h, n.bit_length()) + field(rank_mask(mask), width) + previous


def forced_headers(source, p=0, c=0, m=1):
    row, cut = _bits(source), Cut(c, m)
    s, previous = max(1, p), b""
    if p < 0:
        raise ValueError("negative prefix")
    for _ in range(s):
        yield cut.emit(_read(row, 1)[0])
    while True:
        n = batch_size(s, len(previous))
        mask = bytearray()
        while len(mask) < n:
            size = block_size(s + len(mask))
            x = _read(row, min(n - len(mask), size))
            word = choose(x, cut)[1] if len(x) == size else x
            for a, b in zip(x, word):
                mask.append(a ^ b)
                yield cut.emit(b)
        payload = header(mask, previous)
        deferred = bytearray()
        for e in payload:
            deferred.extend(_read(row, 1))
            yield cut.force(e)
        s += n + len(payload)
        previous = bytes(deferred)


def decode_headers(parity, p=0, c=0, m=1):
    """Commit complete batches only. Stop safely on any incomplete field."""
    row, cut = _bits(parity), Cut(c, m)
    if p < 0:
        raise ValueError("negative prefix")
    s, r = max(1, p), 0
    for _ in range(s):
        e = next(row, None)
        if e is None:
            return
        yield cut.force(e)[0]

    def take(width):
        bits = bytes(islice(row, width))
        for e in bits:
            cut.force(e)
        return bits

    while True:
        n = batch_size(s, r)
        data = bytes(cut.force(e)[0] for e in islice(row, n))
        if len(data) != n:
            return
        weight = take(n.bit_length())
        if len(weight) < n.bit_length():
            return
        h = number(weight)
        if h > n:
            raise ValueError("invalid weight")
        width = (comb(n, h) - 1).bit_length()
        code = take(width)
        if len(code) < width:
            return
        mask = unrank(n, h, number(code))
        previous = take(r)
        if len(previous) < r:
            return
        yield from previous
        for b, flip in zip(data, mask):
            yield b ^ flip
        r += len(weight) + width
        s += n + r
