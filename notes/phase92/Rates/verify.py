"""Finite integer oracles. Run from any directory with python -I -B [-O]."""
from functools import lru_cache
from itertools import islice, product
from pathlib import Path
from types import SimpleNamespace
import runpy
import sys

codec = SimpleNamespace(**runpy.run_path(str(Path(__file__).with_name("codecs.py"))))


def check(ok, detail):
    if not ok:
        raise RuntimeError(detail)


def words(n):
    for seq in product("01", repeat=n):
        yield "".join(seq)


def direct(x, state):
    c, m = state
    z = c + m * sum(int(b) << i for i, b in enumerate(x))
    parities = ""
    for _ in x:
        e = z % 2
        parities += str(e)
        z = (z if not e else 3*z + 1) // 2
    return parities, (z, m * 3**parities.count("1"))


def oracle(x, y, j):
    for a in range(1, j+1):
        starts = range(len(x)-a+1)
        for v in words(a):
            for u in [None, *words(a)]:
                score = sum((2**a * (y[i:i+a] == v) - 1)
                            for i in starts if u is None or x[i:i+a] == u)
                if j * abs(score) > 2**a * len(starts):
                    return False
    return True


def masks():
    for n in range(2, 6):
        for x, y in product(words(n), repeat=2):
            for j in range(2, n+1):
                check(codec.tests(x, y, j) == oracle(x, y, j), (x, y, j))
    menu = codec.search(4, 2, 2)
    check(menu == codec.search(4, 2, 2, True) == ("0000", "0001"), menu)
    check(codec.search(4, 2, 1, True) is None, "singleton")
    rows, target = codec.coverage(4, 2)
    index = 0
    for x, c, m in product(words(4), range(16), range(1, 16, 2)):
        passing = set()
        for mask in words(4):
            z = "".join(str(int(b != t)) for b, t in zip(x, mask))
            e, state = direct(z, (c, m))
            check(codec.run((c, m), z) == (e, state), "cut")
            ok = mask.count("1") <= 2 and oracle(z, e, 2)
            check((rows.get(mask, 0) >> (index * 8)) & 255 == ok, "coverage")
            if ok:
                passing.add(mask)
        check(passing.intersection(menu), "uncovered")
        index += 1
    check(target.bit_count() == index == 2048, "size")
    check(codec.layout(14)[1:] == (2, menu), "greedy layout")
    check(codec.layout((1 << 24) - 2, True)[1:] == (2, menu), "exhaustive layout")
    print("L=4 j=2 triples", index, "masks", *menu)
    for c, want in [(0, (False, True)), (4, (True, False))]:
        got = tuple(oracle(x, direct(x, (c, 1))[0], 2) for x in ["000", "001"])
        check(got == want, "switching control")
    for x in ["000000000", "000000001"]:
        b, state = codec.c2(x)
        e, end = direct(b, (0, 1))
        check(b == e == "000000001" and end == state == (2, 3), "C2")
        print("C2", x, b, e, state)


def sample(s):
    # One fragment, non-power-of-two menu, then two singleton transports.
    if s == 2:
        return 5, 2, ("0001", "0000", "0010")
    if s == 9:
        return 2, 0, ("11",)
    if s == 13:
        return 2, 0, ("00",)
    return 4, 2, ("0000", "0001")


def verify_cuts(source, P, state, schedule, size, show=False):
    trace = []
    read = []
    def bits():
        for b in source:
            read.append(b)
            yield b
    generator = codec.encode(bits(), P, *state, schedule, trace)
    b, e, delays = "", "", []
    ends = [codec.deadline(n, P, schedule) for n in range(size+1)]
    for cut in range(size+1):
        if cut:
            digit, y = next(generator)
            b += digit
            e += y
            check(len(read) <= cut + 4, "lookahead on small schedules")
        check(direct(b, state)[0] == e, "true parity")
        check(source[:min(cut, P)] == b[:P], "protected")
        original = codec.decode(e, P, *state, schedule)
        expected = max(n for n, end in enumerate(ends) if end <= cut)
        check(original == source[:expected], (cut, b, e, original, expected))
        delays.append(cut - expected)
    if schedule is sample:
        check(b[9:11] == codec.xor(source[9:11], "11"), "all edits")
        check(b[13:15] == source[13:15], "no edits")
        check(e[11:13] == source[7:9] and e[15:17] == source[11:13], "debt")
        check(ends[3:8] == [9]*5 and ends[8:12] == [13]*4, "ends")
        check(ends[12:16] == [17]*4 and ends[16:22] == [24]*6, "ends")
    if show:
        print("A B E", source[:size], b, e)
        print("lag by cut", *delays)
        for s, start, block, mask, index in trace:
            print("batch state A mask index", s, start, block, mask, index)
    return e


def headers():
    state = (-7, 5)
    seen = set()
    for x in words(9):
        e = verify_cuts(x+"011010"*4, 2, state, sample, 24, x == "101011010")
        seen.add(e[7:9])
    check(seen == {"00", "01"}, "selected indices")
    for field in ("00", "01", "10"):
        y = e[:7]+field
        b = next(x for x in words(7) if direct(x, state)[0] == y[:7])
        mask = sample(2)[2][int(field, 2)]
        restored = "".join(str(int(x != t)) for x, t in zip(b[2:6], mask))
        check(codec.decode(y, 2, *state, sample) == b[:2]+restored+b[6:], "legal")
    for y in (e[:7]+"11", e[:7]+"11"+e[9:]):
        try:
            codec.decode(y, 2, *state, sample)
        except ValueError as error:
            check(str(error) == "illegal menu index", error)
        else:
            raise RuntimeError("illegal index accepted")
    check(codec.field(0, 0) == "", "singleton width")
    # Production greedy rule at every small cut, with a protected prefix.
    verify_cuts("01"*20, 14, (3, -3), lru_cache(None)(codec.layout), 27, True)
    print("transport 512 sources x 25 cuts, legal 0 1 2, rejected 3")


def branches():
    state = (-7, 5)
    for debt in (None, 2):
        h = debt or 0
        good = {}
        for label, mask in product("01", words(4)):
            passing = set()
            for x in words(4):
                b = next(t for t in "01" if direct(t, state)[0] == label)
                y = "".join(str(int(u != v)) for u, v in zip(x, mask))
                e = direct(b+y, state)[0][1:]
                if mask.count("1") <= 2 and oracle(y, e, 2):
                    passing.add(x)
            good[label, mask] = passing
        table = next((u, v) for u, v in product(words(4), repeat=2)
                     if len(good["0", u] | good["1", v]) == 16)
        for source in words(4 + h):
            for label, mask in zip("01", table):
                e, end, bad = codec.proposal(source, state, label, (mask,), debt)
                check(bad == int(source[h:] not in good[label, mask]), "branch")
                b = next(x for x in words(len(e)) if direct(x, state)[0] == e)
                check(direct(b, state)[1] == end, "branch state")
                for cut in range(len(e)+1):
                    got = codec.recover_branch(e[:cut], state, 1, (mask,), debt)
                    n = max(0, cut-1) if not h or cut == len(e) else 0
                    check(got == source[:n], "branch cut")
        print("tree debt", debt, "table", *table)


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    masks()
    headers()
    branches()
