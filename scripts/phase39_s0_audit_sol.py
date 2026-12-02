"""Exact finite witnesses for the Phase 39 Stage 0 audit."""

import contextlib
import io
from collections import Counter
from fractions import Fraction
from math import isqrt
from pathlib import Path


def odd_part(n):
    return n // (n & -n)


def term(n):
    return Fraction(1, n * 2**n)


def value(state):
    return sum((weight * term(n) for n, weight in state.items()), Fraction())


def release(before, after, n):
    change = Counter(before)
    change[n] += 1
    change.subtract(after)
    return {m: weight for m, weight in change.items() if weight}


def regrouping():
    path = Path("scripts/phase38_shell_regrouping_sonnet.py")
    source = path.read_text(encoding="utf-8").rstrip()
    assert source.endswith("\nsys.exit(0)")
    original = {"__file__": str(path), "__name__": "__main__"}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(source.removesuffix("\nsys.exit(0)"), str(path), "exec"), original)
    states = {0: {}, **original["SP"]}
    limit = len(states) - 1
    blocks = {n: release(states[n - 1], states[n], n) for n in range(1, limit + 1)}
    assert all(not block or max(block) == n for n, block in blocks.items())
    print(f"GF-203 actual-index normalization verified through {limit}")
    assert len(states[10]) == 2 < original["pi_odd"](10) == 3
    assert len(original["ray_open_state"](20)) > original["pi_odd"](20)
    assert original["ray_states"](5, 1)[1] == 0

    weights = Counter()
    for n, block in blocks.items():
        assert odd_part(value(block).denominator) == 1
        assert all(n <= 2 * m for m in block)
        weights.update(block)
    assert all(weights[m] == 1 for m in range(1, limit // 2 + 1))
    retained = value(dict.fromkeys((5, 10, 14, 21, 28), 1))
    assert retained == Fraction(20461349, 3 * 2**30)
    assert all((2, 4) != (2 * a % 3, (a + 4 * b) % 5)
               for a in (0, 1) for b in (0, 1))


def determinant(rows):
    work = [list(map(Fraction, row)) for row in rows]
    result = Fraction(1)
    for col in range(len(work)):
        pivot = next((i for i in range(col, len(work)) if work[i][col]), None)
        if pivot is None:
            return Fraction()
        if pivot != col:
            work[col], work[pivot] = work[pivot], work[col]
            result = -result
        entry = work[col][col]
        result *= entry
        for i in range(col + 1, len(work)):
            factor = work[i][col] / entry
            for j in range(col, len(work)):
                work[i][j] -= factor * work[col][j]
    return result


def hexadecimal():
    a = (4, 0, 0, -2, -1, -1, 0, 0)
    k = (-8, 8, 4, 8, 2, 2, -1, 0)
    z_powers = [(Fraction(1), Fraction())]
    for _ in range(8):
        real, imag = z_powers[-1]
        z_powers.append(((real - imag) / 2, (real + imag) / 2))
    even = [z_powers[2 * j] for j in range(1, 5)]
    even_rows = [[2 * Fraction(1, 2)**j, 2 * Fraction(-1, 2)**j, 2 * r, 2 * i]
                 for j, (r, i) in enumerate(even, 1)]
    odd_rows = [[*z_powers[2 * j + 1], Fraction(1, 2**j), Fraction((-1)**j, 2**j)]
                for j in range(4)]
    assert determinant(even_rows) and determinant(odd_rows)
    assert tuple(4 * imag for _, imag in z_powers[1:]) == tuple(
        Fraction(x) + Fraction(y, 4) for x, y in zip(a, k)
    )
    log_two = [0 if j % 2 else 2 * Fraction(1, 2)**(j // 2) for j in range(1, 9)]
    assert k == tuple(
        8 * log_two[j - 1] - 16 * z_powers[j][0]
        for j in range(1, 9)
    )
    checks = 0
    for h, retained in [(0, (1, 5)), (Fraction(1, 2), (3, 7))]:
        fiber = tuple(x + h * y for x, y in zip(a, k))
        assert tuple(j for j in range(1, 9, 2) if fiber[j - 1]) == retained
        assert all(fiber[(2 * j - 1) % 8] == 0 for j in retained)
        for n in range(1, 41):
            prefix = sum((fiber[(m - 1) % 8] * Fraction(1, m * 16**((m - 1) // 8))
                          for m in range(1, 8 * n + 1)), Fraction())
            for p in range(8 * n // 3 + 1, 8 * n + 1):
                if p % 8 in retained and all(p % d for d in range(2, isqrt(p) + 1)):
                    assert prefix.denominator % p == 0
                    checks += 1
    print(f"GF-207 exact hexadecimal prime survivals across both bands: {checks}")
    lost_rates = Counter()
    for r in (1, 3, 5, 7):
        character = 1 if r in (1, 7) else -1
        constant = slope = Fraction()
        for i in range(1, 7):
            j = (i * r - 1) % 8 + 1
            weight = Fraction(character**i, i) * Fraction(2)**((j - i) // 2)
            constant += a[j - 1] * weight
            slope += k[j - 1] * weight
            if slope:
                lost_rates[-constant / slope] += Fraction(2, i * (i + 1))
            else:
                assert constant
    assert lost_rates[0] == lost_rates[Fraction(1, 2)] == 2
    max_other = max(loss for h, loss in lost_rates.items() if h not in (0, Fraction(1, 2)))
    assert max_other == Fraction(2, 3)
    assert Fraction(48, 7) - max_other == Fraction(130, 21) > 6
    print(f"GF-207 maximum six-band loss away from the minimizers: {max_other}")


def other_witnesses():
    two_cycle = (Fraction(1, 3), Fraction(2, 3))
    cover = min(two_cycle[1] - two_cycle[0], 1 + two_cycle[0] - two_cycle[1])
    assert min(Fraction(1, 2), cover) == Fraction(1, 3)
    assert Fraction(63, 64) == 2 * Fraction(7, 8) * Fraction(3, 4)**2
    # Bounds on the actual slowest Taylor stride in the two examples.
    assert all(Fraction(2**k, abs(c))**16 > 2**70
               for k, c in ((7, -3), (8, -11), (13, 383)))
    assert all(Fraction(2**k, abs(c)) > 2**5 for k, c in ((7, -3), (11, -23), (14, 491)))
    log_two_upper = 2 * (Fraction(1, 3) + Fraction(1, 81) + Fraction(1, 1080))
    assert log_two_upper < Fraction(7, 10)
    assert 3 * log_two_upper / 200 < (Fraction(1, 8) - Fraction(22, 1000))**2
    assert 7 * log_two_upper / 200 < (Fraction(172, 1000) - Fraction(1, 64))**2
    harmonic = sum((Fraction(1, j) for j in range(1, 35)), Fraction())
    assert harmonic.denominator % 11 != 0


if __name__ == "__main__":
    regrouping()
    hexadecimal()
    other_witnesses()
    print("All finite Phase 39 Stage 0 audit witnesses passed.")
