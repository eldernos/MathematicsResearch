"""Finite prime-order controls. All comparisons are exact, also under -O."""

from collections import Counter
from hashlib import sha256
from itertools import groupby, product
from math import isqrt
import sys


SHORT = (3, 1, 0, 1)
EXTRA = ((-3, 5, -7, -3), (5, -3, 2, 5), (7, 1, -5, 1), (9, -1, 0, 3))


def check(condition, label):
    if not condition:
        raise ValueError(label)


def primes(k):
    return [p for p in range(1 << (k - 1), 1 << k)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def word(p, row):
    k = p.bit_length()
    x = p if row == 0 else ((1 << (2*k - 1)) // p) % (1 << k)
    return format(x, f"0{k}b")


def value(w):
    return int(w[::-1], 2)


def cut(data, state, w):
    a, d, _, _ = data
    c, m = state
    check(a % 2 and abs(a) >= 3 and d % 2 and m % 2, "affine data")
    bits = []
    for b in w:
        y = c + m * int(b)
        e = y % 2
        bits.append(str(e))
        c = ((a*y + d) if e else y) // 2
        if e:
            m *= a
    return "".join(bits), (c, m)


def orbit(data, state, w):
    """Compute on the entire chronological integer, without bitwise carries."""
    a, d, _, _ = data
    c, m = state
    y = c + m * value(w)
    bits = []
    for _ in w:
        bits.append(str(y & 1))
        y = (a*y + d) // 2 if y & 1 else y // 2
    return "".join(bits), (y, m * a**bits.count("1"))


def low(state, k):
    return tuple(x % (1 << k) for x in state)


def bad(s, w):
    record = orbit(SHORT, s, w)[0]
    return int(4 * abs(2*record.count("1") - len(w)) > 2*len(w))


def ordered():
    state = (0, 1)
    history = ""
    digest = sha256()
    print("F1 k n states max-fibre bad product-numerator covariance-numerator forced")
    for k in range(2, 13):
        pool = primes(k)
        states = []
        words = [word(p, 0) for p in pool]
        selected = []
        for p, w in zip(pool, words):
            s = low(state, k)
            states.append(s)
            e, state = cut(SHORT, state, w)
            check(e == orbit(SHORT, s, w)[0], "incoming residues")
            forced = ((-s[1]*value(w)) % (1 << k), s[1])
            check(cut(SHORT, forced, w)[0] == "0"*k, "forced zeros")
            selected.append(forced)
            history += w
            digest.update(f"{p} {s} {w} {e} {forced}\n".encode("ascii"))
        check(state == orbit(SHORT, (0, 1), history)[1], "ordered prefix")
        n = len(pool)
        fibre = max(Counter(states).values())
        if k >= 3:
            check(fibre <= 2*(1 + k*(n-1)//(1 << (k-2))), "fibre bound")
        check(len(set(selected)) == n, "post-selection injectivity")
        diagonal = sum(bad(s, w) for s, w in zip(states, words))
        independent = sum(bad(s, w) for s in states for w in words)
        forced_bad = sum(bad(s, w) for s, w in zip(selected, words))
        check(forced_bad == n, "failed adaptive control")
        print("F1", k, n, len(set(states)), fibre, diagonal, independent,
              n*diagonal - independent, forced_bad)
    print("F1 trace", digest.hexdigest())


def passes(row, q, j, ell):
    h = len(row) - ell + 1
    counts = Counter(row[i:i+ell] for i in range(h))
    size = q**ell
    lo = min(counts.values()) if len(counts) == size else 0
    hi = max(counts.values())
    return (j+2) * max(h - size*lo, size*hi - h) <= h*size


def passes_reference(row, q, j, ell):
    # Independent enumeration of every word, absent words included.
    h = len(row) - ell + 1
    for letters in product("0123"[:q], repeat=ell):
        w = "".join(letters)
        count = sum(row.startswith(w, i) for i in range(h))
        if (j+2)*abs(q**ell*count - h) > h*q**ell:
            return False
    return True


def level(records, k, test):
    for j in range(1, k+1):
        for index, w, e in records:
            if index > j:
                continue
            pair = "".join(str(2*int(x) + int(y)) for x, y in zip(w, e))
            for ell in range(1, j+1):
                if not all(test(row, q, j, ell) for row, q in
                           ((w, 2), (e, 2), (pair, 4))):
                    return j-1
    return k


def score(p, states, reference):
    records = []
    for (row, index, data), state in states.items():
        w = word(p, row)
        e = (orbit(data, state, w) if reference
             else cut(data, low(state, len(w)), w))[0]
        records.append((index, w, e))
    return level(records, p.bit_length(), passes_reference if reference else passes)


def choose(scores):
    return max(scores, key=lambda p: (scores[p], -p))


def greedy(name, rows, extras, schedule):
    states = {}
    histories = ["", ""]
    outputs = {}
    digest = sha256()
    order = []
    moved = singletons = ties = losses = admissions = 0
    for k in range(2, 11):
        for row in range(rows):
            for index, data in enumerate((SHORT,) + extras[:k.bit_length()]):
                key = row, index, data
                if key not in states:
                    outputs[key], states[key] = cut(data, data[2:], histories[row])
                    admissions += int(bool(histories[row]))
        width = primes(k)
        check(len({word(p, 1) for p in width}) == len(width), "reciprocal collision")
        s = schedule(k)
        chosen = []
        trace = []
        visits = 0
        for prefix, group in groupby(width, key=lambda p: word(p, 0)[:s]):
            pool = list(group)
            singletons += int(len(pool) == 1)
            while pool:
                scores = {p: score(p, states, False) for p in pool}
                visits += len(pool)
                check(scores == {p: score(p, states, True) for p in pool},
                      "independent score")
                p = choose(scores)
                j = scores[p]
                winners = [q for q in sorted(pool) if scores[q] == max(scores.values())]
                check(p == winners[0], "tie rule")
                check(p >> (k-s) == int(prefix or "0", 2), "pool crossing")
                ties += int(len(winners) > 1)
                losses += int(j == 0)
                moved += int(p != pool[0])
                chosen.append(p)
                trace.append(f"{p}/{j}")
                digest.update(f"{k} {prefix} {sorted(scores.items())} {p}\n".encode("ascii"))
                pool.remove(p)
                for key, state in states.items():
                    row, _, data = key
                    w = word(p, row)
                    e, new = cut(data, state, w)
                    check((e, new) == orbit(data, state, w), "chosen state")
                    check(e == cut(data, low(state, k), w)[0], "chosen precision")
                    c, m = state
                    digest.update(f"{key} {c:x} {m:x} {w} {e}\n".encode("ascii"))
                    outputs[key] += e
                    states[key] = new
                for row in range(rows):
                    histories[row] += word(p, row)
        check(sorted(chosen) == width, "lost or repeated prime")
        order.extend(chosen)
        for key, state in states.items():
            row, _, data = key
            check((outputs[key], state) == orbit(data, data[2:], histories[row]),
                  "whole history including before admission")
        print(name, k, s, len(chosen), visits, " ".join(trace))
    print(name, "moved singleton tie zero late", moved, singletons, ties, losses, admissions)
    print(name, "trace", digest.hexdigest())
    check(losses > 0, "level zero")
    if extras:
        check(admissions > 0, "late replay")
    if name == "singleton":
        check(singletons == len(order) and moved == 0, "tiny pools")
    else:
        check(moved and ties, "nontrivial choices")
    return tuple(order)


def controls():
    check(word(2, 1) == "00" and word(3, 1) == "10", "reciprocal padding")
    check(value(word(11, 0)) == 13, "orientation")
    check(word(13, 1) == word(14, 1), "integer collision control")
    left = cut(SHORT, (0, 1), "1011")[1]
    right = cut(SHORT, (0, 1), "1110")[1]
    check((left, right) == ((8, 9), (13, 27)), "history swap")
    check([cut(SHORT, s, "101")[0] for s in (left, right)] == ["100", "001"],
          "history effect")
    check(cut(SHORT, (0, 1), "1011")[0] == "1001", "continuing")
    check(cut(SHORT, (0, 1), "11")[0] == "11", "reset")
    # Reusing a depleted residue after a cut can change the *next* record.
    check(cut(SHORT, right, "101")[0] != cut(SHORT, low(right, 2), "101")[0],
          "truncated carry")
    check(not passes("012", 4, 3, 1), "unseen word")
    check(passes("0001", 2, 2, 1) and not passes("0001", 2, 3, 1), "threshold")
    check(choose({7: 1, 5: 1, 3: 0}) == 5, "priority")
    for data in ((1, -1, 0, 1), (3, 2, 0, 1), (3, 1, 0, 2)):
        try:
            cut(data, data[2:], "101")
        except ValueError:
            continue
        raise ValueError("invalid parameters accepted")
    print("controls OK")


def main():
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    controls()
    ordered()
    print("order k s primes visits prime/level ...")
    ordinary = greedy("ordinary", 1, (), isqrt)
    dual = greedy("dual", 2, (), isqrt)
    many = greedy("many", 2, EXTRA, isqrt)
    fixed = greedy("singleton", 1, (), lambda k: k if k <= 10 else isqrt(k))
    check(len({ordinary, dual, many, fixed}) == 4, "orders indistinguishable")
    print("finite checks OK")


if __name__ == "__main__":
    main()
