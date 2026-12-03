"""Exact finite witnesses for Phase 42 Track C. Run with ordinary Python 3."""
import ast
from fractions import Fraction
from pathlib import Path


def audit():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}
        assert not isinstance(node, (ast.Div, ast.Pow))
        if isinstance(node, ast.Import):
            assert all(item.name == "ast" for item in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0 and node.module in {"fractions", "pathlib"}
            assert all(item.name in {"Fraction", "Path"} for item in node.names)
        if isinstance(node, ast.Name):
            assert node.id not in {"math", "float", "complex", "eval", "exec", "__import__"}
        if isinstance(node, ast.Attribute):
            assert node.attr not in {"float", "complex", "__truediv__", "__float__"}
    print("AST audit passed (integer and Fraction arithmetic)")


def ipow(base, exponent):
    if type(exponent) is not int or exponent < 0:
        raise ValueError("ordinary powers require a nonnegative integer exponent")
    return pow(base, exponent)


def primes(limit):
    result = []
    for n in range(2, limit + 1):
        if all(n % p for p in result if p * p <= n):
            result.append(n)
    return result


def scalar_coverage(modulus, values):
    mask = (1 << modulus) - 1
    reached = 1
    for value in values:
        residue = value % modulus
        reached |= ((reached << residue) & mask) | (reached >> (modulus - residue))
    return reached.bit_count()


def uniform_width(p):
    for h in range(p.bit_length(), (p - 1) // 2 + 1):
        inverses = [pow(m, -1, p) for m in range(h, 2 * h)]
        if all(scalar_coverage(p, (v * pow(b, i + h, p) for i, v in enumerate(inverses))) == p
               for b in range(1, p)):
            return h
    return p


def scalar_banks():
    tests = 0
    largest = None
    for p in primes(503):
        if p >= 17:
            h = uniform_width(p)
            assert 2 * h < p
            tests += p - 1
            largest = (p, h)
    for p in (37, 43, 53):
        modulus = p * p
        h = (p - 1) // 2
        for b in (1, modulus - 1, 2, p + 1, pow(3, -1, modulus)):
            values = (pow(b, m, modulus) * pow(m, -2, modulus) for m in range(h, 2 * h))
            assert scalar_coverage(modulus, values) == modulus
    print(f"Uniform prime banks: {tests} successful base tests; last (p,h)={largest}")
    print("15 inverse-square banks modulo p squared, including bases of order p")


def add_vector(left, right, moduli):
    return tuple((a + b) % m for a, b, m in zip(left, right, moduli))


def vectors_and_witness(entries, moduli, target=None):
    zero = (0,) * len(moduli)
    parent = {zero: None}
    for i, vector in entries:
        if target is not None and target in parent:
            break
        for old in list(parent):
            new = add_vector(old, vector, moduli)
            if new not in parent:
                parent[new] = (old, i)
    if target is None:
        return len(parent)
    assert target in parent, (target, moduli, len(parent))
    selected = []
    while target != zero:
        target, i = parent[target]
        selected.append(i)
    assert len(selected) == len(set(selected))
    return selected


def joint_banks():
    for p in (43, 47):
        moduli = (p, p * p)
        indices = range((p - 1) // 2, p - 1)
        for b in (1, 2):
            residues = [tuple(pow(b, m, q) * pow(m, -s, q) % q
                              for s, q in enumerate(moduli, 1)) for m in indices]
            assert vectors_and_witness(zip(indices, residues), moduli) == ipow(p, 3)
    print("4 full joint banks in Z/p x Z/p^2, p=43,47 and B=1,2")


def exceptional_bank():
    # Radix 3, p=2, e=1, S=2. The column determinant is -2/9.
    # K=1 shifts helpers to q'=4. Measure actual scaled atoms modulo 16.
    modulus = 16
    q = 4
    entries = []
    for i in range(2):
        for t in range(modulus - 1):
            a = 4 + i + 4 * t
            n = q * ipow(3, a)
            values = tuple(pow(3, -n, modulus) * pow(n // q, -j, modulus) % modulus
                           for j in (1, 2))
            entries.append((n, values))
    assert len({n for n, _ in entries}) == len(entries)
    # Build all reached vectors once, then test the entire predicted submodule.
    reached = {(0, 0)}
    for _, values in entries:
        reached |= {add_vector(v, values, (16, 16)) for v in reached}
    assert all((x, y) in reached for x in range(0, 16, 2) for y in range(0, 16, 2))
    print("Shifted exceptional bank: all 64 even-coordinate targets reached modulo 16")


def supported(value, radix):
    n = value.denominator
    for p in primes(radix):
        if radix % p == 0:
            while n % p == 0:
                n //= p
    return n == 1


def project(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def paired_poles():
    count = 0
    for c, w in ((Fraction(1, 2), Fraction(1, 4)), (Fraction(2, 3), Fraction(1, 3))):
        def signed(n):
            sign = 1 if n % 4 == 1 else -1
            return sign * ipow(w, (n - 1) // 2) * Fraction(1, n)

        for p in primes(97):
            if p < 11:
                continue
            common = c * (1 if p % 4 == 1 else -1) * ipow(w, (p - 1) // 2)
            for mask in range(8):
                multipliers = [1] + [3 + 2*i for i in range(3) if mask & (1 << i)]
                starts = [1] + [4 * ((p*m - 1) // 4) + 1 for m in multipliers]
                pairs = [c * (signed(n) + signed(n + 2)) for n in starts]
                scaled = sum(map(signed, multipliers), Fraction())
                assert scaled > 0 and all(pair > 0 for pair in pairs)
                assert project(p * sum(pairs), p) == project(common * scaled, p)
                count += 1
    print(f"Native paired BC-13/BC-24 pole projections: {count} cases")


def reserved_stages():
    # Exact uniform-width stage construction, including unselected reservations.
    widths = {p: uniform_width(p) for p in primes(64) if p > 2}

    used = set()
    previous_end = 0
    groups = []
    for cutoff in (1, 8, 64):
        active = [p for p in widths if p <= cutoff]
        threshold = cutoff * max((widths[p] for p in active), default=1)
        assert threshold >= previous_end
        previous_end = 4 * threshold
        group = set(range(1, cutoff + 1)) - used
        reserved = set()
        mass = sum((Fraction(1, n << n) for n in group), Fraction())
        for p in reversed(active):
            q = p
            while q * p <= cutoff:
                q *= p
            while q > 1:
                h = widths[p]
                bank = []
                if h == p:
                    for m in range(1, p, 2):
                        n = q * m
                        while n <= threshold:
                            n *= 2
                        bank.extend((n, 2 * n))
                else:
                    scale = q
                    while scale * h <= threshold:
                        scale *= 2
                    bank = [scale * m for m in range(h, 2 * h)]
                assert all(threshold < n <= previous_end for n in bank)
                assert len(set(bank)) == len(bank) and not reserved.intersection(bank)
                reserved.update(bank)
                values = [pow((n // q) * pow(2, n, p), -1, p) for n in bank]
                assert scalar_coverage(p, values) == p
                target = (-project(q * mass, p) % p,)
                helpers = vectors_and_witness(zip(bank, ((v,) for v in values)), (p,), target)
                group.update(helpers)
                mass += sum((Fraction(1, n << n) for n in helpers), Fraction())
                assert ((q // p) * mass).denominator % p
                q //= p
        assert group.isdisjoint(used)
        used.update(group)
        assert set(range(1, cutoff + 1)) <= used
        assert supported(mass, 2) and mass == sum(Fraction(1, n << n) for n in group)
        groups.append(group)
        assert all(max(g) <= previous_end for g in groups)
    print("Disjoint reserved windows at 1,8,64; closing indices", [max(g) for g in groups])


def finite_groups(name, radix, stride, slot, ratio, orders, cutoffs):
    # The clock is the denominator index n, including for the native slots.
    def exponent(n):
        return n if stride == 1 else (n - slot) // stride

    def row(n, s):
        return ipow(ratio, exponent(n)) * Fraction(1, ipow(n, s))

    used = set()
    stages = []
    for cutoff in cutoffs:
        group = set(range(slot, cutoff + 1, stride)) - used
        masses = [sum((row(n, s) for n in group), Fraction()) for s in orders]
        for p in reversed(primes(cutoff)):
            if radix % p == 0 or ratio.numerator % p == 0:
                continue
            q = p
            while q * p <= cutoff:
                q *= p
            moduli = tuple(ipow(p, s) for s in orders)
            while q > 1:
                target = tuple(-project(v * ipow(q, s), m) % m
                               for v, s, m in zip(masses, orders, moduli))
                if any(target):
                    def candidates():
                        for n in range(q, 1000001, q):
                            if n <= cutoff or n in used or n % stride != slot % stride:
                                continue
                            unit = n // q
                            if unit % p == 0:
                                continue
                            for r in primes(radix):
                                if radix % r == 0:
                                    while unit % r == 0:
                                        unit //= r
                            if unit < p:
                                yield n

                    def residue(n):
                        return tuple(pow(ratio.numerator * pow(ratio.denominator, -1, m),
                                         exponent(n), m) * pow(n // q, -s, m) % m
                                     for s, m in zip(orders, moduli))

                    entries = ((n, residue(n)) for n in candidates())
                    helpers = vectors_and_witness(entries, moduli, target)
                    assert not group.intersection(helpers)
                    group.update(helpers)
                    masses = [v + sum((row(n, s) for n in helpers), Fraction())
                              for v, s in zip(masses, orders)]
                for v, s in zip(masses, orders):
                    assert (ipow(q // p, s) * v).denominator % p
                q //= p
        assert group and not used.intersection(group)
        assert all(supported(v, radix) for v in masses)
        assert masses == [sum((row(n, s) for n in group), Fraction()) for s in orders]
        if orders == (1, 2):
            # P(n)=3n^2+2n+5 on the same groups.
            weighted = sum(((3*n*n + 2*n + 5) * row(n, 2) for n in group), Fraction())
            assert supported(weighted, radix)
        used.update(group)
        assert all(n in used for n in range(slot, cutoff + 1, stride))
        stages.append((cutoff, len(group), max(group)))
    print(f"{name}: (cutoff, native atoms, last denominator) {stages}")


def main():
    audit()
    scalar_banks()
    joint_banks()
    exceptional_bank()
    paired_poles()
    reserved_stages()
    finite_groups("log 2", 2, 1, 1, Fraction(1, 2), (1,), (4, 16, 64, 128))
    finite_groups("simultaneous orders 1,2 and polynomial weight", 2, 1, 1,
                  Fraction(1, 2), (1, 2), (4, 10, 20))
    finite_groups("rational node 2/3", 3, 1, 1, Fraction(2, 3), (1, 2), (3, 9, 18))
    for slot in (1, 2):
        finite_groups(f"standalone octal stride-three slot {slot} in radix 2", 2, 3, slot,
                      Fraction(1, 8), (1,), (12, 27, 51))
    for slot in (1, 4, 5, 6):
        finite_groups(f"standalone hexadecimal slot {slot} in radix 30", 30, 8, slot,
                      Fraction(1, 16), (1,), (24, 72, 136))
    print("All finite certificates passed")


if __name__ == "__main__":
    main()
