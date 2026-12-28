"""Finite checks for the effective ordering theorem. All arithmetic is exact."""

from itertools import product
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def reject(reason, action):
    try:
        action()
    except ValueError as exc:
        if str(exc) == reason:
            return
        raise
    raise RuntimeError("accepted mutation: " + reason)


def repair(raw):
    used = set()
    least = 2
    out = []
    read_bits = written_bits = replacements = probes = advances = 0
    for value in raw:
        read_bits += value.bit_length()
        if value < 2 or value in used:
            value = least
            replacements += 1
        out.append(value)
        written_bits += value.bit_length()
        used.add(value)
        while True:
            probes += 1
            if least not in used:
                break
            advances += 1
            least += 1
    require(advances <= len(out) and probes == advances + len(out), "pointer cost")
    return tuple(out), (replacements, probes, read_bits, written_bits)


def injection(values):
    return all(x >= 2 for x in values) and len(set(values)) == len(values)


def check_output(values):
    require(injection(values), "invalid result")


def audit_repair():
    counts = [0] * 4
    cases = preserved = 0
    for raw in product((0, 1, 2, 3, 4, 5, 6, 1 << 90), repeat=5):
        out, costs = repair(raw)
        check_output(out)
        for j, (x, y) in enumerate(zip(raw, out), 1):
            prefix = out[:j-1]
            expected = x if x >= 2 and x not in prefix else min(
                set(range(2, j+2)).difference(prefix))
            require(y == expected, "wrong replacement")
        if injection(raw):
            require(out == raw and costs[0] == 0, "genuine injection changed")
            preserved += 1
        counts = [a+b for a, b in zip(counts, costs)]
        cases += 1
    require(preserved == 720 and cases == 8**5, "domain count")
    reject("invalid result", lambda: check_output((2, 2)))
    require(repair((1, 2, 3, 3))[0] == (2, 3, 4, 5), "repair cascade")
    return (f"repair prefixes={cases} genuine={preserved} replacements={counts[0]} "
            f"pointer-probes={counts[1]} bits-in={counts[2]} bits-out={counts[3]}")


def audit_budget():
    # Unit mass. Scale 2^(-i-3) row budgets by 2^(rows+3).
    rows = 20
    scale = 1 << (rows+3)
    q = [scale >> (i+3) for i in range(1, rows+1)]

    def check_rows(schedule):
        require(sum(schedule) + 1 == scale // 8, "geometric remainder")

    check_rows(q)
    reject("geometric remainder", lambda: check_rows([q[0]]*rows))
    # In units of one row times 2^(-rows-1), the first half is shared.
    shared = 1 << rows
    lists = sum(1 << (rows-e) for e in range(1, rows+1))

    def check_charge(charge):
        require(charge + lists + 1 == 2*shared, "shared budget")

    check_charge(shared)
    reject("shared budget", lambda: check_charge(rows*shared))
    # Rational model of the analytic tail, with x=1/2 in the ratio bound.
    # T(L) = 2^(1-L) + S_L(1/2) + 1/(L-1).
    def tail(n):
        power = 1 << n
        gap = 2*n*n - (n+1)**2
        require(gap > 0, "ratio")
        return (2*gap*(n-1) + 2*n**4*(n-1) + power*gap, power*gap*(n-1))

    def within(n, budget):
        num, den = tail(n)
        return num*scale <= den*budget

    starts = []
    for budget in q[:6]:
        n = 3
        while not within(n, budget):
            n += 1
        require(n > 3 and not within(n-1, budget), "onset")
        # A finite direct sum of both geometric terms and telescope bound
        # 1/k^2 <= 1/(k-1)-1/k for the square-index tail.
        end = n+24
        total = sum((1+k*k) << (end-k) for k in range(n, end))
        num, den = tail(n)
        require((total*(n-1) + (1 << end))*den <= num*(1 << end)*(n-1),
                "geometric tail")
        starts.append(n)
    return (f"budget rows={rows} scale={scale} sum={sum(q)} remainder=1 "
            f"shared={shared} lists={lists} starts={','.join(map(str, starts))}")


def transduce(j, multiplier, offset, swap):
    # Read least significant bit first. State = carry and a first-bit flag.
    carry = offset
    n = j.bit_length()
    out = 0
    for i in range(n):
        total = carry + multiplier*((j >> i) & 1)
        carry, bit = divmod(total, 2)
        require(0 <= carry <= max(multiplier, offset), "state bound")
        out |= (bit ^ int(swap and i == 0)) << i
    result = out | (carry << n)
    require(result.bit_length() == n + carry.bit_length(), "noncanonical")
    return result


def audit_orders():
    end = 4096
    for m, c, swap in ((1, 1, False), (1, 1, True), (3, 2, False)):
        out = tuple(transduce(j, m, c, swap) for j in range(1, end+1))
        require(injection(out) and repair(out)[0] == out, "transducer")
        for j, b in enumerate(out, 1):
            expected = 3*j+2 if m == 3 else j+1
            if swap:
                expected += 1 if j % 2 else -1
            require(b == expected and j <= b <= 5*j, "arithmetic control")
            if m == 1:
                require((b ^ int(swap))-1 == j, "inverse")
        if m == 1:
            require(set(out) == set(range(2, end+2)), "even prefix coverage")
    return f"finite-state orders=3 positions={end} inverse-checks={2*end}"


def extreme(points, denominator):
    # Return n*denominator times extreme discrepancy, including ties.
    n = len(points)
    values = sorted(points)
    return (max((i+1)*denominator - n*z for i, z in enumerate(values))
            + max(n*z - i*denominator for i, z in enumerate(values)))


def audit_trap():
    # At x=1/7 and N=3 the natural winner can be hard-coded.
    scores = [extreme([pow(b, i, 7) for i in range(3)], 7) for b in range(2, 9)]
    winner = next(b for b, score in enumerate(scores, 2) if 10*score > 9*21)
    require(winner == 8 and scores[-1] == 21, "winner")
    changed = [winner if b == 2 else 2 if b == winner else b for b in range(2, 10)]
    require(sorted(changed) == list(range(2, 10)), "transposition")
    require(changed[0] == winner and scores[0]*10 <= 9*21, "trial one")
    other = extreme([pow(winner, i, 13) for i in range(3)], 13)

    def check_failure(score, scale):
        require(10*score > 9*scale, "no extreme failure")

    check_failure(scores[winner-2], 21)
    reject("no extreme failure", lambda: check_failure(other, 39))
    return (f"finite trap natural-rank={winner-1} swapped-rank=1 "
            f"other-score={other}/39")


def audit_precision():
    n = 16
    base = 1 << 32
    old = 2*n + 5
    bits = 2*n*(n-1) + 5
    power = base**(n-1)
    # An admissible input error 1/(2*power) gives a half turn modulo one.
    denominator = 2*power
    require(1 << old < denominator, "inadmissible witness")
    residue = power % denominator
    distance = min(residue, denominator-residue)

    def check_error(num, den):
        require(32*num <= den, "circular error")

    reject("circular error", lambda: check_error(distance, denominator))
    # Bound the unreduced error for every exponent, including equality at n-1.
    for i in range(n):
        check_error(base**i, 1 << bits)
    require(32*power == 1 << bits, "precision boundary")
    return (f"precision N={n} b={base} i={n-1} rejected={old} bits (error=1/2) "
            f"passed={bits} bits (bound=1/32)")


def main():
    lines = [audit_repair(), audit_budget(), audit_orders(), audit_trap(), audit_precision(),
             "rejected duplicate constant-budget repeated-shared-cost hard-coded-transfer"]
    data = ("\n".join(lines) + "\n").encode("ascii")
    if sys.argv[1:]:
        if len(sys.argv) != 3 or sys.argv[1] != "--check":
            raise SystemExit("usage: verify.py [--check TRANSCRIPT]")
        if Path(sys.argv[2]).read_bytes() != data:
            raise SystemExit("transcript mismatch")
    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    main()
