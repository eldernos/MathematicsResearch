"""Exact finite controls for the resource proofs. No universal-machine oracle."""
from fractions import Fraction as F
from itertools import product
from sys import stdout


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def rejects(reason, function, *args):
    try:
        function(*args)
    except ValueError as error:
        require(str(error) == reason, "wrong rejection")
        return
    raise ValueError("accepted corruption: " + reason)


def binary(word):
    return all(bit in "01" for bit in word)


def deadline(n, p):
    require(n >= 1 and binary(p), "input")
    w = format(n, "b")
    return 2 * int("1" * len(w) + "0" + w + p, 2)


def parse(word):
    cut = word.find("0")
    if cut < 1 or not binary(word):
        return None
    start = cut + 1
    if len(word) < start + cut or word[start] != "1":
        return None
    return int(word[start:start + cut], 2), word[start + cut:]


def slot(j):
    return parse(format(j // 2, "b")) if j > 0 and j % 2 == 0 else None


def cost_bound(n, length, j):
    bound = length + 2 * (n.bit_length() - 1) + 4
    require(0 < j < 1 << bound, "bit cost")


def check_slots():
    seen = set()
    for n in range(1, 65):
        for length in range(10):
            for digits in product("01", repeat=length):
                p = "".join(digits)
                j = deadline(n, p)
                require(j > 0 and j % 2 == 0 and j not in seen, "even injection")
                seen.add(j)
                require(slot(j) == (n, p) and slot(j - 1) is None, "round trip")
                cost_bound(n, length, j)
                require(j.bit_length() == length + 2 * n.bit_length() + 2, "width")
    require(len(seen) == 65472, "slot total")
    require([deadline(1, p) for p in ("", "0", "00")] == [10, 20, 40], "zeros")
    bad = ("", "0", "01", "1", "1111", "10", "100", "110", "1101",
           "11001", "111011", "101x")
    for word in bad:
        require(parse(word) is None, "malformed")
    for j in range(1, 8193):
        if slot(j) is not None:
            require(deadline(*slot(j)) == j, "inverse")
    rejects("input", deadline, 0, "")
    rejects("input", deadline, 1, "2")
    # Cantor pairing on the length-lex number of the nine-zero program.
    k = 1 << 9
    wrong = 2 * ((1 + k) * (2 + k) // 2 + k)
    rejects("bit cost", cost_bound, 1, 9, wrong)
    return f"slots={len(seen)} malformed={len(bad)} quadratic_deadline={wrong} rejected"


def bounded(word, halt, budget):
    """Trace with a specified final word and halt time, or no halt."""
    if halt is None or halt > budget:
        return 0
    require(len(word) <= halt, "output time")
    if len(word) < 2 or not word.startswith("1") or not binary(word):
        return 0
    return int(word, 2)


def repair(raw):
    used = set()
    result = []
    gap = 2
    for b in raw:
        while gap in used:
            gap += 1
        value = b if b >= 2 and b not in used else gap
        result.append(value)
        used.add(value)
    return result


def check_prefix(raw, row):
    require(len(raw) == len(row), "size")
    positions = {}
    for j, (b, value) in enumerate(zip(raw, row), 1):
        require(value >= 2 and value not in positions, "fresh")
        if b < 2 or b in positions:
            expected = min(set(range(2, j + 2)) - positions.keys())
            require(value == expected, "gap")
        else:
            require(value == b, "request")
        positions[value] = j
        if b >= 2:
            require(b in positions and positions[b] <= j, "deadline")
        if j % 2:
            require(b == 0 and (j + 3) // 2 in positions, "odd coverage")
    for b in range(2, (len(raw) + 3) // 2 + 1):
        require(positions[b] <= 2 * b - 3, "inverse bound")


def check_traces():
    for b in (2, 3, 4, 7, 8, 127, 128, 255, 256, 65536):
        word = format(b, "b")
        length = len(word)
        require(bounded(word, length, length) == b, "output floor")
        require(bounded(word, length, length - 1) == 0, "short output")
        require(bounded(word, length + 2, length + 2) == b, "literal")
        require(bounded(word, length + 2, length + 1) == 0, "short cutoff")
    rejects("output time", bounded, "1000", 3, 3)
    for word in ("", "0", "1", "01", "0010", "10 11", "1x"):
        require(bounded(word, 8, 8) == 0, "invalid output")
    require(bounded("10", None, 999) == 0, "no halt")
    # A fresh request, a collision with it, a collision with a filler,
    # a late halt, and a noncanonical answer.
    traces = {(1, ""): ("1100100", 8), (1, "0"): ("1100100", 7),
              (1, "00"): ("10", 2), (1, "1"): ("1100101", 9),
              (2, ""): ("010", 4)}
    raw = [bounded(*traces.get(slot(j), ("", None)), 8) for j in range(1, 101)]
    row = repair(raw)
    check_prefix(raw, row)
    require(raw[9] == row[9] == raw[19] == 100 and raw[39] == row[0] == 2,
            "collisions")
    require(row[19] != 100 and row[39] != 2 and 101 not in raw, "repaired")
    rejects("fresh", check_prefix, raw, row[:19] + [100] + row[20:])
    rejects("gap", check_prefix, raw, [222] + row[1:])
    rejects("request", check_prefix, raw, row[:9] + [222] + row[10:])
    count = 0
    for entries in product((0, 1, 2, 3, 6, 50), repeat=5):
        stream = [v for b in entries for v in (0, b)]
        check_prefix(stream, repair(stream))
        count += 1
    return f"trace_trials={len(row)} exhaustive_repairs={count} cutoff_and_cost=pass"


def forced(d, q, h):
    return {j * d + i for j in range(1, q + 1) for i in range(1, h + 1)}


def check_windows(zeros, d, q, h, n, width, tolerance):
    # The largest possible value with h leading zeros is bounded by 2^-h.
    # The infinitely many later zeros exclude the right endpoint.
    for j in range(1, q + 1):
        require(all(j * d + i in zeros for i in range(1, h + 1)), "missing bit")
    require(F(1, 1 << h) <= width, "precision")
    require(F(q, n) - width > tolerance, "strict excess")


def check_forcing():
    n = 256
    payload = "0" * 15 + "1"
    d = int("1" + payload, 2)
    q, h = n // 2 + 1, (4 * n - 1).bit_length()
    require(len(payload) == n // 16 and d == 65537, "payload")
    zeros = forced(d, q, h)
    params = (d, q, h, n, F(1, 4 * n), F(1, 2))
    check_windows(zeros, *params)
    rejects("missing bit", check_windows, zeros - {d + h}, *params)
    rejects("precision", check_windows, zeros, d, q, h, n, F(1, 1025), F(1, 2))
    rejects("strict excess", check_windows, zeros, d, q, h, n, F(1, 4 * n),
            F(q, n) - F(1, 4 * n))
    fixed = set()
    for m in range(5, 33):
        stride = 1 << (m * m)
        width = (m - 1).bit_length()
        fixed.update(forced(stride, m - 1, width))
        check_windows(fixed, stride, m - 1, width, m, F(1, m), F(1, 2))
    # Toy stride for an exact terminating sample with time zero outside the arc.
    m, stride = 5, 7
    x = F(1, 2) + sum(F(1, 1 << (j * stride + 4)) for j in range(1, m))
    orbit = [(x * (1 << (i * stride))) % 1 for i in range(m)]
    require(sum(y < F(1, m) for y in orbit) == 4, "orbit")
    return f"payload={len(payload)} forced_hits={q} fixed_lengths=28 orbit_hits=4"


def possible(low, high, start, width):
    # Some integral translate of [start,start+width] intersects [low,high].
    return -((start + width - low) // 1) <= (high - start) // 1


def check_cells():
    cases = truncations = 0
    for scale in (32, 37, 49, 63):
        n = scale.bit_length() - 1
        s = 4
        for prefix in range(1 << (n - s)):
            for start, width in ((F(0), F(1, 8)), (F(7, 8), F(1, 4)),
                                 (F(2, 5), F(1, 7)), (F(1), F(0))):
                count = 0
                for child in range(1 << (2 * s)):
                    index = (prefix << (2 * s)) + child
                    low = F(index * scale, 1 << (n + s))
                    high = low + F(scale, 1 << (n + s))
                    hit = possible(low, high, start, width)
                    require(hit == any(low <= z + start + width and z + start <= high
                                       for z in range(low // 1 - 2, high // 1 + 2)),
                            "closed arc")
                    count += hit
                require(F(count, 1 << (2 * s)) <= width + F(5, 1 << s), "cell bound")
                cases += 1
    # Check the scaled truncation bound on a finite sample in several bases.
    for b in range(2, 12):
        x, m = F(19, 37), 9
        precision = (b ** m).bit_length() + 10
        z = F((x * (1 << precision)) // 1, 1 << precision)
        for i in range(m):
            require(0 <= b ** i * (x - z) < F(1, 128), "truncation")
            truncations += 1
    return f"closed_cell_cases={cases} truncations={truncations}"


def interference(i, j, d, other_i, other_j, other_d, m, radius):
    require(abs(other_i * j * d - i * other_j * other_d) <= 2 * m * radius,
            "two scales")


def check_interference():
    m, radius = 12, 2
    cases = endpoints = 0
    for slope in range(32, 65):
        contacts = [(i, j, d) for i in range(1, m) for j in range(1, 7)
                    for d in range(32, 64) if abs(i * slope - j * d) <= radius]
        for first, second in product(contacts, repeat=2):
            interference(*first, *second, m, radius)
            cases += 1
    rejects("two scales", interference, 1, 1, 32, 1, 4, 63, m, radius)
    require(1 + F(1, 4) + F(1, 32) * F(12, 11) < 1 + F(2, 7), "tilt")
    require(2 * F(26, 64) ** 2 / 6 > F(7, 160), "union margin")
    for length in range(1, 129):
        for c in range(1, length + 1):
            for p in (0, 1):
                exponent = -F(length * p - c, 4) - F(length, 8) + F(2, 7) * (length - c) * p
                require(exponent <= max(-F(length, 8) + F(c, 4), -F(5 * length, 56)),
                        "endpoint")
                endpoints += 1
    return f"paired_contacts={cases} tilt_endpoints={endpoints}"


def check_persistence():
    # Toy rows specified by clock budgets, each trace specific to its input.
    traces = {(5, "0"): ("100", 4), (6, "0"): ("101", 5), (7, ""): ("10", 6)}
    rows = []
    for clock in (lambda n: n - 2, lambda n: n - 1, lambda n: 1 << n):
        raw = []
        for j in range(1, 513):
            pair = slot(j)
            raw.append(bounded(*traces[pair], clock(pair[0])) if pair in traces else 0)
        check_prefix(raw, repair(raw))
        rows.append(set(raw) - {0})
    require(rows == [set(), {2, 4, 5}, {2, 4, 5}], "clock rows")
    earlier = {bounded(*trace, 1 << n) for (n, _), trace in traces.items() if n <= 7}
    current = {bounded(*trace, 1 << n) for (n, _), trace in traces.items() if n == 7}
    # At x=1/6 base 4 passes twice (including a tie), then fails.
    def star(b, n):
        points = sorted(F(b ** i, 6) % 1 for i in range(n))
        return max(max(F(i + 1, n) - y, y - F(i, n)) for i, y in enumerate(points))

    require(4 in earlier - current and [star(4, n) for n in (5, 6, 7)] ==
            [F(7, 15), F(1, 2), F(11, 21)], "earlier output")
    require(current == {2} and star(2, 7) == F(1, 3), "current only")
    return "clock_rows=3 earlier_output=4 current_only_misses=pass"


def main():
    lines = [check_slots(), check_traces(), check_forcing(), check_cells(),
             check_interference(), check_persistence(),
             "finite controls and corruption rejections passed"]
    stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
