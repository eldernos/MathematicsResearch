"""Exact finite controls for notes/phase31/cap-two-fields.md. Run with python3 -B."""

from fractions import Fraction as Q
from itertools import product
from math import ceil, floor, isqrt

from phase27_classical_discovery import poly_gcd
from phase28_algebraic_normality import isolate, root_count, sylvester


def chart_and_roots():
    # P=(1+U)Y^2-(2+U). Its U-partial still has Y-degree two.
    coeffs = [{(0, 0): -2, (1, 0): -1}, {}, {(0, 0): 1, (1, 0): 1}]
    partial_u = [{(0, 0): -1}, {}, {(0, 0): 1}]
    partial_y = [{}, {(0, 0): 2, (1, 0): 2}]
    assert sylvester(coeffs, partial_u) == {(0, 0): 1}
    assert sylvester(coeffs, partial_y) == {
        (0, 0): -8, (1, 0): -20, (2, 0): -16, (3, 0): -4
    }
    # Two nonminimal descriptions of sqrt(2), each with another rational root.
    first = [-14, -2, 7, 1]
    second = [6, -2, -3, 1]
    gcd = poly_gcd(first, second)
    brackets = isolate(first, Q(-8), Q(4), Q(1, 128))
    others = isolate(second, Q(-8), Q(4), Q(1, 128))
    equal_pairs = []
    for i, (a, b) in enumerate(brackets):
        for j, (c, d) in enumerate(others):
            lo, hi = max(a, c), min(b, d)
            if lo < hi and root_count(gcd, lo, hi):
                equal_pairs.append((i, j))
    assert equal_pairs == [(1, 0), (2, 1)]
    # The zero at the first midpoint exercises rational-root splitting.
    rational_roots = isolate([-6, 11, -6, 1], Q(0), Q(4), Q(1, 256))
    assert all(lo < root < hi for (lo, hi), root in zip(rational_roots, (1, 2, 3)))
    assert len(rational_roots) == 3
    # (T^2-2)((1+X)T-1) has old roots +-sqrt(2) and a new root 1/(1+x).
    # At pair-coded x in [sqrt(2)-1, (sqrt(5)-1)/2], the latter is in (3/5,3/4).
    old_roots = poly_gcd([2, -2, -1, 1], [0, -2, 0, 1])
    assert root_count(old_roots, Q(7, 5), Q(3, 2)) == 1
    assert root_count(old_roots, Q(3, 5), Q(3, 4)) == 0
    assert len(poly_gcd([0, 0, 1], [-1])) == 1  # T^2-X has no old roots.
    print("Charts and root codes: 2 resultants, 2 shared roots, 3 rational isolators, 3 descent checks")


def digit(a, z):
    return 1 / (a + z)


def tail(digits, z):
    for a in reversed(digits):
        z = digit(a, z)
    return z


def sqrt_bracket(n):
    scale = 10**15
    lower = isqrt(n * scale**2)
    assert lower**2 < n * scale**2 < (lower + 1)**2
    return Q(lower, scale), Q(lower + 1, scale)


def distance_lower(lo, hi):
    if ceil(lo) <= floor(hi):
        return Q(0)
    return min(lo - floor(lo), ceil(hi) - hi)


def paired_constants():
    sqrt2_lo, sqrt2_hi = sqrt_bracket(2)
    sqrt5_lo, sqrt5_hi = sqrt_bracket(5)
    m_lo, m_hi = sqrt2_lo - 1, sqrt2_hi - 1
    max_lo, max_hi = (sqrt5_lo - 1) / 2, (sqrt5_hi - 1) / 2
    c0_lo, c0_hi = 1 / (Q(5, 2) + max_hi), 1 / (Q(5, 2) + max_lo)
    cinf_lo = 1 / (2 + m_hi + max_hi)
    cinf_hi = 1 / (2 + m_lo + max_lo)
    assert Q(4, 13) < Q(3207149, 10**7) < c0_lo < c0_hi < Q(3207150, 10**7)
    assert Q(3297883, 10**7) < cinf_lo < cinf_hi < Q(3297884, 10**7)
    # Independent q=2 computation at 22 followed by all ones.
    witness_lo, witness_hi = (tail((2, 2), z) for z in (max_lo, max_hi))
    assert Q(3, 4) < 2 * witness_lo < 2 * witness_hi < 1
    assert 2 * (1 - 2 * witness_hi) <= c0_hi
    assert c0_lo <= 2 * (1 - 2 * witness_lo)

    denominators = pivots = 0
    for blocks in product((1, 2), repeat=8):
        digits = tuple(a for block in blocks for a in (block, block))
        # Increasing even continuants enclose every infinite extension.
        lo, hi = tail(digits, m_lo), tail(digits, max_hi)
        for q in range(1, 65):
            target = Q(32978, 10**5) if blocks[0] == 1 else Q(32071, 10**5)
            assert q * distance_lower(q * lo, q * hi) > target
            denominators += 1
        # Perron's identity at both endpoint substitutions, including n=0,1.
        for z, x in ((m_lo, lo), (max_hi, hi)):
            p_last, p = 1, 0
            q_last, q = 0, 1
            for n, a in enumerate(digits):
                complete = a + tail(digits[n + 1 :], z)
                assert q * abs(q * x - p) * (complete + Q(q_last, q)) == 1
                p_last, p = p, a * p + p_last
                q_last, q = q, a * q + q_last
                pivots += 1

    # The first 2 at the interface 1^(24) 2^(24) gets close to 1/c_infty.
    left = tail((1,) * 24, Q(0))
    right = digit(2, tail((2,) * 22, Q(1, 2)))
    product_at_cut = 1 / (2 + left + right)
    assert cinf_lo < product_at_cut < cinf_hi + Q(1, 10**9)
    print(f"Paired fractions: {denominators} cylinder-denominator bounds, {pivots} pivot identities")
    print("Sharp constants enclosed in (0.3207149, 0.3207150) and (0.3297883, 0.3297884)")


def nonlinearity():
    r1 = r2 = Q(0)
    for _ in range(64):
        r1, r2 = tail((1, 1), r1), tail((2, 2), r2)
        # The minimum of the difference on I is at the right endpoint.
        z = Q(3, 4)
        gap = 2 * (r1 - r2) / ((1 + r1 * z) * (1 + r2 * z))
        assert Q(1, 2) <= r1 < Q(5, 8) and 0 < r2 < Q(5, 12)
        assert gap > Q(1, 12)
    # tr(AB)=15 and the common-eigenline comparison is 9+2 sqrt(10).
    sqrt10_lo, sqrt10_hi = sqrt_bracket(10)
    assert Q(3245, 10000) < 2 * sqrt10_lo - 6 < 2 * sqrt10_hi - 6 < Q(3246, 10000)
    print("Nonlinearity: 64 power pairs on the full interval; trace gap in (0.3245, 0.3246)")


def fair_tree():
    depth = 5
    levels = [[()]]
    masses = {(): Q(1)}
    floors = [Q(1)]
    for d in range(depth):
        levels.append([])
        floors.append(floors[-1] * Q(1, 3 * 2 ** (d + 4)))
        for u in levels[d]:
            # Include zero-mass subtrees and much smaller positive siblings.
            small = Q(0) if sum(u) % 2 == 0 else Q(1, 2 ** (4 * d + 12))
            for i, probability in enumerate((small, (1 - small) / 3, 2 * (1 - small) / 3)):
                child = (*u, i)
                levels[-1].append(child)
                masses[child] = masses[u] * probability

    # Strategy 0 includes the whole positive finite observable. The other
    # guesses undercount it or omit it entirely. All splits must still be fair.
    integrals = []
    for cutoff in (depth, 2, 0):
        values = {
            u: masses[u] * sum((j + 1) * (a + 1) for j, a in enumerate(u[:cutoff]))
            for u in levels[-1]
        }
        for layer in reversed(levels[:-1]):
            for u in layer:
                values[u] = sum(values[(*u, i)] for i in range(3))
        integrals.append(values)

    capitals = [{(): Q(1)} for _ in integrals]
    fair_splits = tiny_edges = zero_edges = 0
    for d, layer in enumerate(levels[:-1]):
        for u in layer:
            children = [(*u, i) for i in range(3)]
            mass = masses[u]
            reserve = max(0, floors[d] - mass)
            tiny_edges += sum(0 < masses[v] <= floors[d + 1] for v in children)
            zero_edges += sum(masses[v] == 0 for v in children)
            for values, capital in zip(integrals, capitals):
                guesses = [1 + values[v] / max(masses[v], floors[d + 1]) for v in children]
                denom = reserve + sum(masses[v] * a for v, a in zip(children, guesses))
                assert denom >= floors[d]
                for v, a in zip(children, guesses):
                    capital[v] = capital[u] * (reserve + mass * a) / denom
                    if mass == 0:
                        assert capital[v] == capital[u]
                assert sum(masses[v] * capital[v] for v in children) == mass * capital[u]
                fair_splits += 1

    def pool(u):
        return sum(w * capital[u] for w, capital in zip((Q(1, 2), Q(1, 3), Q(1, 6)), capitals))

    path = ()
    for d in range(depth):
        children = [(*path, i) for i in range(3)]
        delta = Q(1, 2 ** (d + 4))
        retained = [v for v in children if masses[v] > floors[d + 1]]
        chosen = min(retained, key=pool)
        assert pool(chosen) < pool(path) / (1 - 2 * delta)
        parent_mean = 1 + integrals[0][path] / masses[path]
        child_mean = 1 + integrals[0][chosen] / masses[chosen]
        assert capitals[0][chosen] * parent_mean >= capitals[0][path] * child_mean
        path = chosen
    assert zero_edges and tiny_edges
    print(f"Unequal branching: {fair_splits} fair splits, {zero_edges} zero and {tiny_edges} small positive edges")


def dyadic_maximum():
    levels = 3
    horizon = 2**levels
    count = 0
    for signs in product((-1, 1), repeat=horizon):
        prefixes = [0]
        for s in signs:
            prefixes.append(prefixes[-1] + s)
        energy = 0
        for k in range(levels + 1):
            width = 2**k
            energy += sum((prefixes[i + width] - prefixes[i])**2 for i in range(0, horizon, width))
        assert max(z**2 for z in prefixes) <= (levels + 1) * energy
        count += 1
    # Exact finite Fourier second moments on the uniform cyclic group.
    # Orthogonality makes the integral the number of equal frequency pairs.
    modulus = 65537
    moments = 0
    for h in range(1, 17):
        residues = [(h * 2**n) % modulus for n in range(16)]
        for start in range(16):
            for end in range(start + 1, 17):
                block = residues[start:end]
                assert sum(block.count(r) for r in block) == end - start
                moments += 1
    print(f"Discrepancy controls: {count} dyadic maxima, {moments} finite cyclic second moments")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable exact assertions.")
    chart_and_roots()
    paired_constants()
    nonlinearity()
    fair_tree()
    dyadic_maximum()
