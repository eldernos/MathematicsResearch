"""Replay the Phase 58 B1 prefix congruences and q=243 digit fixture."""

import ast
import sys
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit_ast():
    forbidden_names = {"float", "complex"}

    def forbidden(source):
        for node in ast.walk(ast.parse(source)):
            if isinstance(node, (ast.Assert, ast.Div)):
                return True
            if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden_names:
                return True
            if isinstance(node, ast.Name) and node.id in forbidden_names:
                return True
            if isinstance(node, ast.Attribute) and node.attr in forbidden_names:
                return True
            if isinstance(node, ast.alias) and {node.name, node.asname} & forbidden_names:
                return True
        return False

    controls = (
        "1.0", "2j", "float(1)", "complex(1)", "numeric.float(1)",
        "from builtins import complex as numeric", "1 / 2", "assert condition",
    )
    require(not forbidden(Path(__file__).read_bytes()), "inexact syntax in verifier")
    for source in controls:
        require(forbidden(source), f"AST accepted {source}")
    return len(controls)


def order_two(modulus):
    if modulus == 1:
        return 1
    order, residue = 1, 2 % modulus
    while residue != 1:
        residue = 2 * residue % modulus
        order += 1
    return order


def exponent(d, j):
    return (d << j) + j


def period_data(d):
    order = order_two(d)
    reduced_order = order // gcd(order, d)
    preperiod = (reduced_order & -reduced_order).bit_length() - 1
    odd_order = reduced_order >> preperiod
    return preperiod, lcm(order, order_two(odd_order))


def replay_periods():
    # Each triple gives the summand preperiod, the common minimal period of
    # the summands and prefix sums, and all eventual zero classes.
    expected = {
        1: (0, 1, (0,)),
        3: (1, 2, ()),
        5: (2, 4, (1,)),
        7: (0, 6, (5,)),
        9: (1, 6, ()),
        11: (1, 20, (5, 7, 14)),
        13: (2, 12, (3,)),
        15: (2, 4, ()),
        17: (3, 8, ()),
        21: (1, 6, ()),
        23: (0, 110, (21, 34, 48, 62, 96, 109)),
        25: (2, 20, (5,)),
        31: (0, 20, (6, 19)),
        35: (2, 12, (11,)),
        41: (2, 20, (2,)),
        49: (0, 42, (41,)),
    }
    residues = {}
    for d in (*expected, 343, 355):
        preperiod, period = period_data(d)
        terms = tuple(pow(2, -exponent(d, j), d) for j in range(preperiod + 2 * period))
        first_cycle = terms[preperiod:preperiod + period]
        require(terms[preperiod + period:] == first_cycle, f"summand cycle for d={d}")
        require(sum(first_cycle) % d == 0, f"summand cycle sum for d={d}")
        if preperiod:
            require(terms[preperiod - 1] != terms[preperiod - 1 + period], f"preperiod for d={d}")
        for stride in range(1, period):
            if period % stride == 0:
                require(first_cycle != first_cycle[stride:] + first_cycle[:stride],
                        f"shorter period for d={d}")

        prefix = sum(terms[:preperiod]) % d
        zeros = []
        for j in range(preperiod - 1, preperiod + period - 1):
            if prefix == 0:
                zeros.append(j % period)
            prefix = (prefix + terms[j + 1]) % d
        residues[d] = (period, tuple(sorted(zeros)))
        if d in expected:
            require((preperiod, *residues[d]) == expected[d], f"prefix classes for d={d}")

        prefix = 0
        for term in terms[:max(0, preperiod - 1)]:
            prefix = (prefix + term) % d
            require(prefix != 0, f"early prefix zero for d={d}")
        if d == 5:
            require(terms == (3, 2) + (4, 2, 1, 3) * 2, "mod-5 residue order")
        if d == 7:
            require(terms == (4, 1, 1, 2, 2, 4) * 2, "mod-7 residue order")

    extension_data = (
        ({5: 0, 7: 0, 23: -2}, 221, 660),
        ({5: 0, 7: 0, 343: -6, 355: -6}, 5, 2940),
    )
    summaries = []
    for offsets, base, step in extension_data:
        for d, offset in offsets.items():
            period, zeros = residues[d]
            require(step % period == 0 and (base + offset) % period in zeros,
                    f"extension prefix class for d={d}")
            coefficient = Fraction(d << max(offset, 0), 1 << max(-offset, 0))
            require(Fraction(37, 8) < coefficient < Fraction(36, 5),
                    f"extension has no gap on the prescribed strip for d={d}")
        summaries.append(f"D={','.join(map(str, offsets))} J={base} mod {step}")
    return len(residues), summaries


def odd_part(m):
    return m // (m & -m)


def taylor_sum(indices):
    return sum((Fraction(1, m << m) for m in indices), Fraction(0))


def interval_floor(lower, upper, multiplier):
    scaled = multiplier * lower
    cell = scaled.numerator // scaled.denominator
    require(multiplier * upper <= cell + 1, "enclosure spans two floor cells")
    return cell


def clearance(lower, upper, cell):
    return min(lower - Fraction(cell, 4), Fraction(cell + 1, 4) - upper)


def replay_fixture():
    q, cutoff, last = 243, 450, 288
    j = 5
    ds = (5, 7)
    rows = range(q + 1, last + 1, 2)
    require(q == 3 ** 5 and len(rows) == 23, "wrong packet or row count")
    require(q * 5 > 37 * (1 << j) and last * 4 <= 5 * q, "wrong fixture ratio or window")
    core_indices = {3, 9, 27, 81, 243}
    require(core_indices == {3 ** a for a in range(1, 6)} and cutoff < 3 * q,
            "wrong original-index core truncation")
    retained = [m for m in range(1, cutoff + 1) if m not in core_indices]
    filtered = [m for m in retained if odd_part(m) not in ds]
    removed = [m for m in retained if odd_part(m) in ds]
    ray_indices = sorted(d << k for d in ds for k in range(j + 2))
    require(removed == ray_indices, "original-index ray truncation")
    core = taylor_sum(sorted(core_indices))
    restored = taylor_sum(retained)
    filtered_sum = taylor_sum(filtered)
    require(restored - filtered_sum == taylor_sum(removed), "ray decomposition")
    tail = Fraction(1, (cutoff + 1) << cutoff)
    atanh_first_omitted = 321
    atanh_lower = sum((Fraction(2, m * 3 ** m) for m in range(1, atanh_first_omitted, 2)),
                      Fraction(0))
    atanh_tail = Fraction(9, 4 * atanh_first_omitted * 3 ** atanh_first_omitted)
    require(tuple(exponent(d, j) for d in ds) == (165, 229), "last ray head exponents")
    require(tuple(exponent(d, j + 1) for d in ds) == (326, 454), "first ray tail exponents")

    output = ["q=243 original cutoff=450 first tail exponents=326,454",
              "i label R Z single match clearance_lower/4096"]
    hits, single_rows = [], []
    for i in rows:
        scale = 1 << i
        error = scale * tail
        r, z, s = scale * restored, scale * filtered_sum, scale * core
        old_cell = interval_floor(r, r + error, 4)
        new_cell = interval_floor(z, z + error, 4)
        target_cell = interval_floor(s, s + error, 12)
        independent_lower = scale * (atanh_lower - core - tail)
        independent_upper = scale * (atanh_lower - core + atanh_tail)
        require(interval_floor(independent_lower, independent_upper, 4) == old_cell,
                f"atanh digit at i={i}")
        core_numerator = sum((q // m) << (i - m) for m in core_indices)
        target_from_packet_head = (12 * (core_numerator % q) // q) % 4
        require(target_from_packet_head == target_cell % 4, f"packet label at i={i}")

        old_head = scale * taylor_sum(m for m in retained if m <= i)
        new_head = scale * taylor_sum(m for m in filtered if m <= i)
        removed_head = Fraction(0)
        removed_tail = Fraction(0)
        tail_bound = Fraction(0)
        for d in ds:
            end, first = exponent(d, j), exponent(d, j + 1)
            require(end < i < (d << (j + 1)) and first - i >= 38, f"gap at i={i}")
            ray_head = sum((Fraction(1 << (i - exponent(d, k)), d) for k in range(j + 1)),
                           Fraction(0))
            require(ray_head.denominator == 1, f"nonintegral d={d} head at i={i}")
            removed_head += ray_head
            removed_tail += Fraction(1, d << (first - i))
            tail_bound += Fraction(2, d << (first - i))
        require(old_head - new_head == removed_head, f"head difference at i={i}")
        grid = lcm(*range(1, i + 1))
        old_numerator, new_numerator = grid * old_head, grid * new_head
        require(old_numerator.denominator == new_numerator.denominator == 1,
                f"head lattice at i={i}")
        require(old_numerator % grid == new_numerator % grid, f"old-grid control at i={i}")
        require(r - z - removed_head == removed_tail and removed_tail + error < tail_bound,
                f"signed restoration at i={i}")
        require(tail_bound < Fraction(1, 1 << 38), f"uniform fixture error at i={i}")
        require(old_cell == new_cell + 4 * removed_head, f"integer-aligned quarter at i={i}")
        require(clearance(z, z + error, new_cell) > tail_bound,
                f"filtered clearance fails transfer at i={i}")

        target, old_digit, new_digit = target_cell % 4, old_cell % 4, new_cell % 4
        dyadic_modulus = 1 << (i.bit_length() - 1)
        surviving_terms = [m for m in retained if m <= i and
                           (i - m) < (m & -m).bit_length() - 1]
        single = i % 4 == 2 and surviving_terms == [i]
        if single:
            require(old_numerator % dyadic_modulus == dyadic_modulus // 2,
                    f"single-term half at i={i}")
            single_rows.append(i)
        joint_clearance = min(clearance(r, r + error, old_cell),
                              clearance(z, z + error, new_cell))
        match = old_digit == target
        if match:
            require(joint_clearance > Fraction(1, 64), f"match clearance at i={i}")
            hits.append(i)
        lower_units = (4096 * joint_clearance.numerator) // joint_clearance.denominator
        output.append(f"{i} {target} {old_digit} {new_digit} {int(single)} {int(match)} {lower_units}")

    require(hits == [252, 262, 266, 272, 278], "match rows")
    require(single_rows == [246, 254, 270, 278, 286], "dyadically eligible rows")
    require(set(hits) & set(single_rows) == {278}, "eligible match rows")
    output.append("agreement=23/23 matches=5/23 with clearance>1/64 eligible_match=278")
    return output


def main():
    controls = audit_ast()
    period_count, extensions = replay_periods()
    output = [f"AST negative controls={controls}", f"exact residue cycles={period_count}",
              *extensions, *replay_fixture()]
    sys.stdout.buffer.write(("\n".join(output) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
