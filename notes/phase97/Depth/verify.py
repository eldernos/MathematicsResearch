"""Exact finite checks for the equal-cap paper argument."""

from fractions import Fraction as Q
from itertools import product
import sys


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def reject(action, reason):
    try:
        action()
    except ValueError as error:
        require(str(error) == reason, "wrong rejection")
        return
    raise ValueError("accepted bad control")


def star(x, b, n):
    points = sorted(x * b**i % 1 for i in range(n))
    jumps = max(max(Q(j + 1, n) - z, z - Q(j, n))
                for j, z in enumerate(points))
    cuts = set(points) | {Q(0), Q(1)}
    direct = max(abs(Q(sum(test(y, z) for y in points), n) - z)
                 for z in cuts for test in (int_less, int_at_most))
    require(jumps == direct, "star disagreement")
    return jumps


def int_less(y, z):
    return y < z


def int_at_most(y, z):
    return y <= z


def words(v, j):
    f = v**j
    cells = [z for z in range(1024) if 32 <= f * z % 1024 < 224]
    by_period = []
    for period in range(f):
        lo = -divmod(-1024 * period - 32, f)[0]
        hi = -divmod(-1024 * period - 224, f)[0]
        by_period.extend(range(lo, hi))
    require(cells == by_period and len(cells) == 192, "cell count")
    return cells


def witness(v, digits):
    require(len(digits) == 3, "window count")
    x = Q(1, 2)
    for j, z in enumerate(digits, 1):
        require(z in words(v, j), "window membership")
        x += Q(z, 1 << (10 * (j + 1)))
    base = v << 10
    for j in range(1, 4):
        require(x * base**j % 1 < Q(1, 4), "actual hit")
    return x


def catalogue():
    # The margins here are tested on these exact continuations only.
    payload = {v: tuple(words(v, j)[0] for j in range(1, 4)) for v in (4, 5)}
    payload.update({6: (6, 4, 62), 7: (5, 4, 90)})
    xs = {v: witness(v, payload[v]) for v in range(4, 8)}
    winners = {v: {u for u in xs if star(x, u << 10, 4) > Q(7, 16)}
               for v, x in xs.items()}
    require(all(v in winners[v] for v in xs), "own winner")
    # Minimize the chance of success for fast short programs first.
    risk = [Q(sum(bool(winners[v] & {4, 5}) for v in xs if v >> 1 == h), 2)
            for h in (2, 3)]
    require(risk == [1, 0], "first selection")
    high = 2 + risk.index(min(risk))
    low = min((int(6 in winners[2 * high + bit]), bit) for bit in (0, 1))[1]
    v = 2 * high + low
    require(v == 7 and winners[v] == {7}, "second selection")
    require(xs[v] == Q(274880530477, 549755813888), "wrong prefix")
    require(star(xs[v], v << 10, 4) == Q(290659, 524288), "star value")
    return {u << 10 for u in winners[v]}


def validate(trace):
    require(len({p for p, _, _ in trace}) == len(trace), "duplicate program")
    for p, out, t in trace:
        require(set(p) <= {"0", "1"}, "program bits")
        require(len(out) >= 2 and out[0] == "1" and set(out) <= {"0", "1"},
                "canonical output")
        require(len(out) <= t, "speed")
        if p.startswith("0"):
            require(p[1:] == out and t == len(out) + 2, "literal")


def minimum(trace, winners, time, cap):
    feasible = [len(p) for p, out, t in trace
                if t <= time and len(out) <= cap and int(out, 2) in winners]
    best = min(feasible, default=None)
    # Independent threshold sets. None represents an empty minimum.
    first = None
    for size in range(1 + max(len(p) for p, _, _ in trace)):
        image = {int(out, 2) for p, out, t in trace
                 if len(p) <= size and int(out, 2) < 1 << cap and t <= time}
        if image & winners:
            first = size
            break
    require(best == first, "threshold minimum")
    return best


def monotone(before, after):
    require(before is None or (after is not None and after <= before),
            "monotonicity")


def check_cost(value, expected):
    require(value == expected, "cost")


def traces(winners):
    outs = [format(v << 10, "b") for v in range(4, 8)]
    runs = [("0" + out, out, len(out) + 2) for out in outs]
    runs += [("10", outs[0], 14), ("11", outs[1], 15),
             ("110", outs[2], 30), ("1111", outs[3], 31)]
    validate(runs)
    grid = {}
    for time, cap in product(range(34), range(16)):
        val = minimum(runs, winners, time, cap)
        grid[time, cap] = val
        if time:
            monotone(grid[time - 1, cap], val)
        if cap:
            monotone(grid[time, cap - 1], val)
        if min(time, cap) < 13:
            check_cost(val, None)
    require(all(len(out) == 13 for out in outs), "reachable catalogue")
    check_cost(grid[15, 13], 14)
    check_cost(grid[31, 13], 4)
    check_cost(grid[14, 13], None)
    check_cost(grid[31, 12], None)
    other = runs + [("100", outs[3], 13)]
    validate(other)
    check_cost(minimum(other, winners, 13, 13), 3)
    reject(lambda: validate(runs + [runs[0]]), "duplicate program")
    reject(lambda: validate([("1", "01", 9)]), "canonical output")
    reject(lambda: validate([("1", outs[0], 12)]), "speed")
    reject(lambda: validate([("010", "10", 3)]), "literal")
    reject(lambda: monotone(4, 14), "monotonicity")
    reject(lambda: check_cost(grid[14, 13], 14), "cost")
    reject(lambda: check_cost(grid[31, 12], 4), "cost")
    return len(grid)


def forced(m):
    positions = set()
    d = 1
    while d <= m:
        for j in range(min(d, 1 + divmod(m, d)[0])):
            positions.update(i for i in (j * d + 1, j * d + 2) if i <= m)
        d *= 2
    return positions


def compatible(w, m):
    return not any(w & (1 << (m - i)) for i in forced(m))


def check_forcing(positions, m):
    direct = {i for i in range(1, m + 1)
              if any(0 <= i - j * d - 1 <= 1
                     for d in range(1, m + 1) if d & (d - 1) == 0
                     for j in range(d))}
    require(positions == direct, "forced set")


def prefix_test():
    m = 16
    positions = forced(m)
    check_forcing(positions, m)
    free = m - len(positions)
    support = [w for w in range(1 << m) if compatible(w, m)]
    require(len(support) == 1 << free, "support")
    require(len(support) * Q(1 << len(positions), 1 << m) == 1, "capital")
    for w in support:
        x = Q(w, 1 << m)
        for n in range(1, 5):
            d = 1 << (n - 1).bit_length()
            require(d + 1 <= 2 * n, "linear cap")
            require(all(x * (1 << (d * j)) % 1 < Q(1, 4) for j in range(n)),
                    "cheap witness")
            require(star(x, 1 << d, n) > Q(1, 2), "cheap star")
    for z in range(1, 9):
        length = 1 << (2 * z)
        require(1 << z <= len(forced(length)) <= 8 << z, "square scale")
    reject(lambda: check_forcing(positions - {1}, m), "forced set")
    return free, len(support)


def strict_hit(x, b, n, gap):
    require(star(x, b, n) > gap, "strict threshold")


def main():
    winners = catalogue()
    cases = traces(winners)
    free, size = prefix_test()
    reject(lambda: witness(7, (5, 4)), "window count")
    reject(lambda: witness(7, (5, 4, 0)), "window membership")
    reject(lambda: strict_hit(Q(1, 6), 4, 6, Q(1, 2)), "strict threshold")
    strict_hit(Q(1, 6), 4, 7, Q(1, 2))
    rows = [
        "catalogue 4 factors, 3 windows each, 192 admissible cells per window",
        "suffix selection high 3 low 1, sole winner " + str(min(winners)),
        "clock-cap pairs " + str(cases) + ", cap 13, costs 14 then 4",
        "underpowered literal excluded, alternative cost 3 at time 13",
        f"16-bit prefixes: {free} free bits, {size} witnesses at lengths 1..4",
        "8 square scales checked, 11 corruptions rejected",
    ]
    sys.stdout.buffer.write(("\n".join(rows) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
