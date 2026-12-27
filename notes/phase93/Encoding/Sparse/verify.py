"""Finite matching and transport checks. No files or external inputs."""
from collections import deque
from functools import lru_cache
from itertools import product
from math import isqrt
import sys


def check(ok, why):
    if not ok:
        raise RuntimeError(why)


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError as error:
        return str(error)
    raise RuntimeError("accepted corruption")


def words(n):
    return ["".join(x) for x in product("01", repeat=n)]


def run(state, x, inverse=False):
    c, u = state
    if not u % 2 or set(x) - set("01"):
        raise ValueError("input")
    out = ""
    for bit in x:
        t = int(bit)
        other = t ^ (c & 1)
        b, e = (other, t) if inverse else (t, other)
        out += str(other)
        c, u = (3**e * (c + u*b) + e)//2, 3**e * u
    return out, (c, u)


def direct(state, x):
    c, u = state
    z = c + u * sum(int(b) << i for i, b in enumerate(x))
    out = ""
    for _ in x:
        out += str(z % 2)
        z = (3*z+1)//2 if z % 2 else z//2
    return out, (z, u * 3**out.count("1"))


def good(y, e, j):
    for h in range(1, j+1):
        n, q = len(y)-h+1, 1 << h
        pairs = [(y[i:i+h], e[i:i+h]) for i in range(n)]
        for v in words(h):
            if j * abs(q * sum(b == v for _, b in pairs) - n) > q*n:
                return False
            for u in words(h):
                left = sum(a == u for a, _ in pairs)
                if j * abs(q*pairs.count((u, v)) - left) > q*n:
                    return False
    return True


def near(x, y, j):
    return j * sum(a != b for a, b in zip(x, y, strict=True)) <= len(x)


def match(rows, k, caps, j):
    # Tagged vertices (side, word). Reverse arcs follow positive flow.
    f = {(x, y): 0 for x in rows for y in rows if near(x, y, j)}
    demand, free = dict.fromkeys(rows, k), caps.copy()
    for _ in range(k * len(rows)):
        queue = deque((0, x) for x in rows if demand[x])
        prev = dict.fromkeys(queue)
        while queue:
            side, u = node = queue.popleft()
            if side and free[u]:
                free[u] -= 1
                while prev[node] is not None:
                    side, v = node
                    node = prev[node]
                    w = node[1]
                    if side:
                        f[w, v] += 1
                    else:
                        f[v, w] -= 1
                demand[node[1]] -= 1
                break
            for v in rows:
                nxt = (1-side, v)
                allowed = f.get((v, u), 0) > 0 if side else (u, v) in f
                if allowed and nxt not in prev:
                    prev[nxt] = node
                    queue.append(nxt)
        else:
            return None
    code, used = {}, dict.fromkeys(rows, 0)
    for x in rows:
        start = 0
        for y in rows:
            for _ in range(f.get((x, y), 0)):
                code[x, start] = (y, used[y])
                start += 1
                used[y] += 1
        check(start == k, "row coverage")
    return code


@lru_cache(maxsize=512)
def table(length, state, k):
    rows = words(length)
    for j in range(length, 1, -1):
        caps = {y: k+1 if good(y, run(state, y)[0], j)
                else max(0, k-j) for y in rows}
        code = match(rows, k, caps, j)
        if code is not None:
            return j, caps, code
    return 0, dict.fromkeys(rows, k), {(x, i): (x, i) for x in rows for i in range(k)}


def reduced(state, length):
    return tuple(v % (1 << length) for v in state)


def layout(s):
    return max(1, ((s+2).bit_length()-1)//16), 1+isqrt(s-1)


def fixture(s):
    return 3, 4


def encode(src, state, start, schedule):
    s, debt, ends = start, "", []
    e, state = run(state, src[:s])
    while s < len(src):
        length, t = schedule(s)
        pos, k, index = s, 1, 0
        for _ in range(t):
            _, caps, code = table(length, reduced(state, length), k)
            x = src[pos:pos+length]
            y, index = code[x, index]
            k = caps[y]
            bits, state = run(state, y)
            e += bits
            pos += length
        field = format(index, "0%db" % t.bit_length())
        hdr = field + debt
        _, state = run(state, hdr, True)
        e += hdr
        s = pos+len(hdr)
        debt = src[pos:s]
        ends.append((s, pos, k))
    check(s == len(src), "fixture length")
    return e, ends


def decode(e, state, start, schedule):
    s, r = start, 0
    out, state = run(state, e[:s], True)
    while s < len(e):
        length, t = schedule(s)
        pos, k, records = s, 1, []
        if len(e) < s+t*length:
            break
        for _ in range(t):
            residue = reduced(state, length)
            y, state = run(state, e[pos:pos+length], True)
            _, caps, _ = table(length, residue, k)
            records.append((y, residue, k))
            k = caps[y]
            if not k:
                raise ValueError("zero capacity")
            pos += length
        end = pos+t.bit_length()
        if end > len(e):
            break
        index = int(e[pos:end], 2)
        if index >= k:
            raise ValueError("range")
        data = ""
        for y, residue, old in reversed(records):
            code = table(length, residue, old)[2]
            inverse = {v: u for u, v in code.items()}
            if (y, index) not in inverse:
                raise ValueError("unused")
            x, index = inverse[y, index]
            data = x + data
        check(index == 0, "initial index")
        if end+r > len(e):
            break
        out += e[end:end+r] + data
        _, state = run(state, e[pos:end+r], True)
        s, r = end+r, end+r-pos
    return out


def local():
    rows, successes, bad, slots = words(3), 0, 0, 0
    for c in (0, 4):
        flags = [good(y, direct((c, 1), y)[0], 2) for y in ("000", "001")]
        check(flags == [c == 4, c == 0], "incompatible states")
    for state in product(range(8), range(1, 8, 2)):
        for k in range(1, 7):
            j, caps, code = table(3, state, k)
            check(len(code) == len(set(code.values())) == 8*k, "injective")
            successes += bool(j)
            for (x, i), (y, z) in code.items():
                check(0 <= i < k and 0 <= z < caps[y], "capacity")
                check(near(x, y, j) if j else x == y, "sparse edge")
                if j:
                    ok = good(y, direct(state, y)[0], j)
                    check(caps[y] == (k+1 if ok else k-j), "public update")
                    bad += not ok
                slots += 1
            # Independent Hall test for each skipped level.
            for h in range(3, max(j, 1), -1):
                cap = {y: k+1 if good(y, direct(state, y)[0], h)
                       else max(0, k-h) for y in rows}
                def deficient(mask):
                    chosen = [x for i, x in enumerate(rows) if mask >> i & 1]
                    total = sum(cap[y] for y in rows if any(near(x, y, h) for x in chosen))
                    return total < k*len(chosen)
                check(any(deficient(mask) for mask in range(1, 256)), "unjustified fallback")
    check(successes and bad, "missing branch")
    print("incompatible 01 10 | positive tables", successes, "slots", slots, "bad slots", bad)


def replay(src, state, start, schedule):
    e, ends = encode(src, state, start, schedule)
    y, final = run(state, e, True)
    check(direct(state, y) == (e, final) and y[:start] == src[:start], "whole integer")
    for cut in range(len(e)+1):
        committed = max([min(cut, start)] + [p for end, p, _ in ends if end <= cut])
        check(decode(e[:cut], state, start, schedule) == src[:committed], "partial cut")
    return e, ends


def transport():
    state, errors = (-7, -3), set()
    for prefix in words(8):
        src = prefix + "010011"*8
        e, ends = replay(src, state, 2, fixture)
        check([z[:2] for z in ends] == [(17, 14), (35, 29), (56, 47)], "debt")
        if prefix == "00010100":
            check(e[:17] == "10101011000101001" and ends[0][2] == 2, "worked parity")
            y = run(state, e[:17], True)[0]
            check(y == "00010100010010111" and src[14:17] == "010", "worked edit")
            check(all(table(3, reduced(direct(state, y[:p])[1], 3), old)[1][y[p:p+3]] == new
                      for p, old, new in [(2, 1, 2), (5, 2, 3), (8, 3, 1), (11, 1, 2)]),
                  "worked capacities")
        for i in range(8):
            field = e[:14] + format(i, "03b")
            try:
                decode(field, state, 2, fixture)
            except ValueError as error:
                errors.add(str(error))
    check(errors == {"range", "unused"}, "spare field and unused slot")
    check(reject(decode, "2", state, 2, fixture) == "input", "invalid bit")
    check(reject(run, (1, 2), "0") == "input", "even slope")
    print("fixture 256 x 57 cuts | ends 17 35 56 | rejected", *sorted(errors))
    s, r = 1, 0
    for _ in range(7):
        length, t = layout(s)
        r += t.bit_length()
        s += length*t+r
    _, ends = replay(("001"*s)[:s], (3, 5), 1, layout)
    print("scheduled ends", *(z[0] for z in ends), "owed", r)


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    local()
    transport()
