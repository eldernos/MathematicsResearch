#!/usr/bin/env python3
"""Finite digit, stationary law, frontier, and carry tools (Python 3.11+)."""

import argparse
import ast
from collections import Counter, defaultdict
from fractions import Fraction
import json
from math import gcd, isqrt, lcm
from pathlib import Path
import re
import sys

from phase29_constraint_synthesis import (
    shift_polytope, simplex_min, verify_lp_infeasible, verify_lp_optimal,
)
from phase36_constraint_closure import build_binary_carry_polytope, sub_step


DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def integer(value, low, high, label):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{label} must be an integer in [{low}, {high}]")
    return value


def rational(value):
    if type(value) is int and abs(value) < 10**128:
        return Fraction(value)
    if isinstance(value, str) and len(value) <= 128 and re.fullmatch(r"[+-]?[0-9]+(?:/[0-9]+)?", value):
        return Fraction(value)
    raise ValueError("use an integer or a rational string such as '2/3'")


def load_json(path, **decoder):
    with Path(path).open("rb") as file:
        data = file.read(2_000_001)
    if len(data) > 2_000_000:
        raise ValueError("the input file exceeds 2 MB")
    return json.loads(data, **decoder)


def word_text(word):
    return "".join(DIGITS[digit] for digit in word)


def extreme_discrepancy(points):
    """Range of the empirical CDF minus the identity, including jump limits."""
    low = high = Fraction(0)
    for index, point in enumerate(sorted(points)):
        low = min(low, Fraction(index, len(points)) - point)
        high = max(high, Fraction(index + 1, len(points)) - point)
    return high - low


def analyze_digits(sequence, radix, width, orbit_precision):
    """Measure a finite digit sample, with an approximate Shannon entropy."""
    from math import log2

    integer(radix, 2, len(DIGITS), "radix")
    if not sequence or len(sequence) > 100_000 or set(sequence) - set(DIGITS[:radix]):
        raise ValueError("give 1–100,000 uppercase radix digits with no separators")
    width = min(2, len(sequence)) if width is None else integer(width, 1, min(32, len(sequence)), "word width")
    result = {"scope": "Finite sample", "radix": radix, "digits": len(sequence), "words": {}}
    for length in sorted({1, min(2, len(sequence)), width}):
        starts = len(sequence) - length + 1
        counts = Counter(sequence[index:index + length] for index in range(starts))
        result["words"][length] = {
            "starts": starts,
            "counts": dict(sorted(counts.items())),
            "frequencies": {word: Fraction(counts[word], starts) for word in sorted(counts)},
            "collision_probability": Fraction(sum(count**2 for count in counts.values()), starts**2),
            "shannon_entropy_bits_approx": -sum(
                count / starts * log2(count / starts) for count in counts.values()
            ),
        }
    if orbit_precision is not None:
        precision = integer(orbit_precision, 1, min(256, len(sequence)), "orbit precision")
        denominator = radix**precision
        count = len(sequence) - precision + 1
        suffix = int(sequence[:precision], radix)
        points = [Fraction(suffix, denominator)]
        for digit in sequence[precision:]:
            suffix = (radix * suffix + DIGITS.index(digit)) % denominator
            points.append(Fraction(suffix, denominator))
        discrepancy = extreme_discrepancy(points)
        error = Fraction(2, denominator)
        result["orbit"] = {
            "points": count,
            "digits_per_point": precision,
            "truncated_extreme_discrepancy": discrepancy,
            "true_extreme_discrepancy_bounds": [max(0, discrepancy - error), min(1, discrepancy + error)],
        }
    return result


def verify_stationary(record):
    if not isinstance(record, dict):
        raise ValueError("a stationary certificate is a JSON object")
    radix = integer(record["radix"], 2, 16, "radix")
    width = integer(record["width"], 1, 8, "word width")
    if radix**width > 256:
        raise ValueError("the stationary law may have at most 256 word variables")
    words, _, eq_rows, eq_rhs = shift_polytope(radix, width)
    labels = [word_text(word) for word in words]
    positions = {word: index for index, word in enumerate(labels)}
    bounds = record.get("bounds", [])
    if not isinstance(bounds, list) or len(bounds) > 128:
        raise ValueError("supply at most 128 cylinder bounds")
    ge_rows, ge_rhs = [], []
    for bound in bounds:
        if not isinstance(bound, dict):
            raise ValueError("each cylinder bound is a JSON object")
        pattern = bound["word"]
        if not 1 <= len(pattern) <= width or set(pattern) - set(DIGITS[:radix]):
            raise ValueError(f"invalid cylinder {pattern!r}")
        fields = {"lower", "upper"}.intersection(bound)
        if len(fields) != 1:
            raise ValueError("each bound requires exactly one of lower or upper")
        field = fields.pop()
        value = rational(bound[field])
        if not 0 <= value <= 1:
            raise ValueError("a frequency bound must be in [0, 1]")
        sign = 1 if field == "lower" else -1
        ge_rows.append([sign * word.startswith(pattern) for word in labels])
        ge_rhs.append(sign * value)

    claim = record.get("claim", {"type": "feasible"})
    if not isinstance(claim, dict):
        raise ValueError("the claim is a JSON object")
    kind = claim["type"]
    if kind not in {"feasible", "minimum", "infeasible"}:
        raise ValueError("claim type must be feasible, minimum, or infeasible")
    if kind == "feasible":
        eq_multipliers = [0] * len(eq_rows)
        ge_multipliers = [0] * len(ge_rows)
    else:
        eq_multipliers = [rational(value) for value in claim["equalities"]]
        ge_multipliers = [rational(value) for value in claim["inequalities"]]
        if len(eq_multipliers) != len(eq_rows) or len(ge_multipliers) != len(ge_rows):
            raise ValueError(f"expected {len(eq_rows)} equality and {len(ge_rows)} inequality multipliers")

    result = {"scope": "Exact stationary finite-law certificate", "claim": kind, "variables": len(words)}
    if kind == "infeasible":
        result["contradiction"] = verify_lp_infeasible(
            eq_rows, eq_rhs, ge_rows, ge_rhs, eq_multipliers, ge_multipliers, "stationary input"
        )
        return result

    law = record["law"]
    if not isinstance(law, dict):
        raise ValueError("the law maps words to masses in a JSON object")
    if set(law) - positions.keys():
        raise ValueError("law contains a word outside the chosen radix and width")
    mass = [rational(law.get(word, 0)) for word in labels]
    objective = [0] * len(words)
    value = Fraction(0)
    if kind == "minimum":
        pattern = claim["word"]
        if not 1 <= len(pattern) <= width or set(pattern) - set(DIGITS[:radix]):
            raise ValueError(f"invalid objective cylinder {pattern!r}")
        objective = [int(word.startswith(pattern)) for word in labels]
        value = rational(claim["value"])
        result.update(word=pattern, minimum=value)
    verify_lp_optimal(
        eq_rows, eq_rhs, ge_rows, ge_rhs, objective, value, mass, eq_multipliers, ge_multipliers,
        "stationary input",
    )
    return result


def frontier_example(name, levels):
    if name == "ln2":
        partial = Fraction(1, 2)
        approximants = []
        for level in range(levels):
            term = level + 2
            partial += Fraction(1, term * 2**term)
            approximants.append(partial)
        return approximants
    if name == "cycle":
        return [Fraction(1, 3)] * levels
    prefix = "".join(format(number, "b") for number in range(1, levels + 2))
    return [Fraction(int(prefix[:level + 1], 2), 2**(level + 1)) for level in range(levels)]


def analyze_frontier(approximants, radix, word_width):
    integer(radix, 2, len(DIGITS), "radix")
    integer(len(approximants), 2, 256, "number of approximations")
    integer(word_width, 1, min(32, len(approximants) - 1), "word width")
    if any(left > right for left, right in zip(approximants, approximants[1:])):
        raise ValueError("the lower approximations must be nondecreasing")
    lower = max(approximants)
    upper = min(value + Fraction(1, radix**(level + 1)) for level, value in enumerate(approximants))
    if upper < lower:
        raise ValueError("the closed enclosures have empty intersection")

    rows = []
    previous_raw = None
    for level, value in enumerate(approximants):
        scale = radix**level
        raw = (scale * value).__floor__()
        first, last = (scale * lower).__floor__(), (scale * upper).__floor__()
        row = {"level": level, "scaled_residual_bounds": [scale * (lower - value), scale * (upper - value)],
               "prefix_corrections": list(range(first - raw, last - raw + 1))}
        if previous_raw is not None:
            row["innovation"] = raw - radix * previous_raw
        if level >= word_width:
            modulus = radix**word_width
            words = [radix_word(prefix % modulus, radix, word_width) for prefix in range(first, last + 1)]
            row["allowed_words"] = words
            row["forced_word"] = words[0] if len(words) == 1 else None
        rows.append(row)
        previous_raw = raw
    return {"scope": "Closed finite enclosures under the supplied lower-error hypothesis",
            "radix": radix, "interval": [lower, upper], "levels": rows}


def radix_word(value, radix, width):
    digits = []
    for _ in range(width):
        value, digit = divmod(value, radix)
        digits.append(DIGITS[digit])
    return "".join(reversed(digits))


def arrival_example(kind, length):
    coefficients = [0] * length
    for divisor in range(1, length + 1):
        if kind == "squarefree" and any(divisor % (factor * factor) == 0
                                        for factor in range(2, isqrt(divisor) + 1)):
            continue
        for index in range(divisor - 1, length, divisor):
            coefficients[index] += 1
    return coefficients


def analyze_arrivals(coefficients, radix, stretch):
    integer(radix, 2, len(DIGITS), "radix")
    integer(stretch, 1, 32, "stretch")
    length = integer(len(coefficients), 1, 512, "number of coefficients")
    rightmost = length * stretch
    if rightmost > 2048:
        raise ValueError("the coefficient count times stretch may not exceed 2048")
    arrivals = defaultdict(list)
    direct = 0
    for source, coefficient in enumerate(coefficients, 1):
        integer(coefficient, 0, 10**32 - 1, "coefficient")
        direct += coefficient * radix**(rightmost - source * stretch)
        column = source * stretch
        while coefficient:
            coefficient, digit = divmod(coefficient, radix)
            if digit:
                arrivals[column].append([source, digit])
            column -= 1

    leftmost = min(1, min(arrivals, default=1))
    carry = 0
    rows = []
    reconstructed = 0
    for column in range(rightmost, leftmost - 1, -1):
        sources = arrivals.get(column, [])
        raw = sum(digit for _, digit in sources)
        outgoing, digit = divmod(raw + carry, radix)
        if raw or carry:
            rows.append({"column": column, "arrivals": sources, "raw_mass": raw,
                         "carry_in": carry, "digit": digit, "carry_out": outgoing})
        reconstructed += digit * radix**(rightmost - column)
        carry = outgoing
    reconstructed += carry * radix**(rightmost - leftmost + 1)
    if reconstructed != direct:
        raise ArithmeticError("carry conservation failed")
    integer_part, fraction_digits = divmod(reconstructed, radix**rightmost)
    return {"scope": "Finite nonnegative coefficient array", "radix": radix, "stretch": stretch,
            "columns": rows, "coincident_columns": sorted(i for i, sources in arrivals.items() if len(sources) > 1),
            "integer_part_decimal": str(integer_part), "fraction_digits": radix_word(fraction_digits, radix, rightmost),
            "exact_sum": Fraction(reconstructed, radix**rightmost), "mass_conserved": True}


def analyze_carry_closure(cap, rho_lo, rho_hi, p_ge2=None, imm_lo=None, prop_lo=None, test_simple_normal=False):
    """Exact Cap-with-Overflow stationary carry-threshold feasibility and Farkas separation."""
    integer(cap, 1, 5, "cap")
    rho_lo, rho_hi = rational(rho_lo), rational(rho_hi)
    if rho_lo < 0 or rho_hi < rho_lo:
        raise ValueError("require 0 <= rho_lo <= rho_hi")

    def extra_ge(trans, n_vars, S1, i1, i2, i3):
        rows = []
        if p_ge2 is not None:
            val = rational(p_ge2)
            if not 0 <= val <= 1:
                raise ValueError("p_ge2 must lie in [0, 1]")
            rows.append(([Fraction(1 if R >= 2 else 0) for (_, R, _, _) in trans] + [Fraction(0)] * 3, val))
        if imm_lo is not None:
            val = rational(imm_lo)
            if val < 0:
                raise ValueError("imm_lo must be nonnegative")
            rows.append(([Fraction(R // 2) for (_, R, _, _) in trans] + [Fraction(0)] * 3, val))
        if prop_lo is not None:
            val = rational(prop_lo)
            if not 0 <= val <= 1:
                raise ValueError("prop_lo must lie in [0, 1]")
            rows.append(([Fraction(1 if (R % 2 == 1 and ci >= 1) else 0) for (ci, R, _, _) in trans]
                         + [Fraction(0)] * 3, val))
        return rows

    trans, n_vars, Ae, be, Ag, bg = build_binary_carry_polytope(cap, rho_lo, rho_hi, extra_ge=extra_ge)
    c_d = [Fraction(d) for (_, _, _, d) in trans] + [Fraction(0)] * 3
    st_min, v_min, x_min, u_min, y_min = simplex_min(Ae, be, Ag, bg, c_d)
    if st_min == "infeasible":
        contradiction = verify_lp_infeasible(Ae, be, Ag, bg, u_min, y_min, "carry closure input")
        return {"scope": "Exact Cap-with-Overflow countable-state carry closure", "mode": "carry",
                "cap": cap, "transitions": len(trans), "feasible": False, "contradiction": contradiction}
    verify_lp_optimal(Ae, be, Ag, bg, c_d, v_min, x_min, u_min, y_min, "carry closure min f1")
    st_max, v_max, x_max, u_max, y_max = simplex_min(Ae, be, Ag, bg, [-v for v in c_d])
    verify_lp_optimal(Ae, be, Ag, bg, [-v for v in c_d], v_max, x_max, u_max, y_max, "carry closure max f1")
    result = {
        "scope": "Exact Cap-with-Overflow countable-state carry closure",
        "mode": "carry",
        "cap": cap,
        "transitions": len(trans),
        "feasible": True,
        "f1_bounds": [v_min, -v_max],
    }
    if test_simple_normal:
        Ae_sn = Ae + [c_d]
        be_sn = be + [Fraction(1, 2)]
        st_sn, v_sn, x_sn, u_sn, y_sn = simplex_min(Ae_sn, be_sn, Ag, bg, [Fraction(0)] * n_vars)
        if st_sn == "infeasible":
            contradiction = verify_lp_infeasible(Ae_sn, be_sn, Ag, bg, u_sn, y_sn, "carry simple-normality test")
            result["simple_normality"] = {
                "feasible": False, "contradiction": contradiction,
                "farkas_eq": u_sn, "farkas_ge": y_sn,
            }
        else:
            verify_lp_optimal(Ae_sn, be_sn, Ag, bg, [Fraction(0)] * n_vars, v_sn, x_sn, u_sn, y_sn,
                              "carry simple-normality witness")
            support = {f"({ci},{R}->{co},{d})": x_sn[i]
                       for i, (ci, R, co, d) in enumerate(trans) if x_sn[i] > 0}
            result["simple_normality"] = {
                "feasible": True, "witness_support": support,
                "overflows": {"dR_rem": x_sn[-3], "dc_rem": x_sn[-2], "dc": x_sn[-1]},
            }
    return result


def analyze_signed_borrow_closure(c_hi, stretch, naf_hi, borrow_hi=None, test_simple_normal=False):
    """Exact Coupled Subtraction-Borrow + Reitwiesner NAF Transducer closure for E_+(2^k)."""
    integer(stretch, 1, 32, "stretch")
    c_hi, naf_hi = rational(c_hi), rational(naf_hi)
    if c_hi < 0 or not 0 <= naf_hi <= 1:
        raise ValueError("require c_hi >= 0 and naf_hi in [0, 1]")
    states = [(I, cn, d) for I in (0, 1) for cn in (0, 1) for d in (0, 1)]
    trans = []
    for st in states:
        I_in, cn_in, d_cur = st
        for a_l in (0, 1):
            for b_l in (0, 1):
                I_out, d_left = sub_step(a_l, b_l, I_in)
                s = d_cur + cn_in
                if s == 0:
                    nz, cn_out = 0, 0
                elif s == 2:
                    nz, cn_out = 0, 1
                else:
                    nz, cn_out = 1, d_left
                trans.append((st, a_l, b_l, (I_out, cn_out, d_left), nz))
    n_t = len(trans)
    Ae = [[Fraction(1)] * n_t]
    be = [Fraction(1)]
    for st in states[:-1]:
        Ae.append([Fraction(1 if t[0] == st else 0) - Fraction(1 if t[3] == st else 0) for t in trans])
        be.append(Fraction(0))
    Ag = [
        [-Fraction(t[1]) for t in trans],
        [-Fraction(t[2]) for t in trans],
        [-Fraction(t[4]) for t in trans],
    ]
    bg = [-c_hi / stretch, -c_hi / (2 * stretch), -naf_hi]
    c_d = [Fraction(t[0][2]) for t in trans]
    c_I = [Fraction(t[0][0]) for t in trans]
    if borrow_hi is not None:
        bh = rational(borrow_hi)
        if not 0 <= bh <= 1:
            raise ValueError("borrow_hi must lie in [0, 1]")
        Ag.append([-v for v in c_I])
        bg.append(-bh)
    st_min, v_min, x_min, u_min, y_min = simplex_min(Ae, be, Ag, bg, c_d)
    verify_lp_optimal(Ae, be, Ag, bg, c_d, v_min, x_min, u_min, y_min, "signed borrow min f1")
    st_max, v_max, x_max, u_max, y_max = simplex_min(Ae, be, Ag, bg, [-v for v in c_d])
    verify_lp_optimal(Ae, be, Ag, bg, [-v for v in c_d], v_max, x_max, u_max, y_max, "signed borrow max f1")
    result = {
        "scope": "Exact Coupled Subtraction-Borrow + Reitwiesner NAF Transducer closure",
        "mode": "signed-borrow",
        "stretch": stretch,
        "transitions": n_t,
        "f1_bounds": [v_min, -v_max],
    }
    if test_simple_normal:
        Ae_sn = Ae + [c_d]
        be_sn = be + [Fraction(1, 2)]
        st_sn, v_sn, x_sn, u_sn, y_sn = simplex_min(Ae_sn, be_sn, Ag, bg, c_I)
        if st_sn == "infeasible":
            contradiction = verify_lp_infeasible(Ae_sn, be_sn, Ag, bg, u_sn, y_sn, "signed simple-normality test")
            result["simple_normality"] = {"feasible": False, "contradiction": contradiction}
        else:
            verify_lp_optimal(Ae_sn, be_sn, Ag, bg, c_I, v_sn, x_sn, u_sn, y_sn, "signed simple-normality min borrow")
            result["simple_normality"] = {"feasible": True, "min_borrow": v_sn}
    return result


def analyze_naf_block_floor(block_length, signed_density=None):
    """Exact canonical-NAF block floor kappa(L) over all 2^L binary blocks.

    Mirrors NormalityChecker.SignedBorrowClosure.naf_block_floors: in canonical NAF,
    every block-boundary floor carry lies in {0, -1}, so the per-bit L1 signed-digit
    density of any base-(2^L) simply normal number is at least kappa(L).
    """
    if block_length < 1:
        raise ValueError("block_length must be >= 1")

    def step(diff, bit):
        w = (0, diff)
        nw = []
        for right in (0, 1):
            vals = [w[left] + abs(bit + right - 2 * left) for left in (0, 1) if abs(bit + right - 2 * left) <= 1]
            nw.append(min(vals))
        return nw[0], nw[1] - nw[0]

    state = {0: (1, 0)}
    for _ in range(block_length):
        next_state = {}
        for diff, (count, sum_w0) in state.items():
            for bit in (0, 1):
                add0, ndiff = step(diff, bit)
                oc, os = next_state.get(ndiff, (0, 0))
                next_state[ndiff] = (oc + count, os + sum_w0 + count * add0)
        state = next_state
    total_weight = sum(sum_w0 + count * min(0, diff) for diff, (count, sum_w0) in state.items())
    floor_val = Fraction(total_weight, block_length * (1 << block_length))
    result = {
        "scope": "Exact canonical-NAF block floor over all 2^L binary blocks (NormalityChecker.SignedBorrowClosure)",
        "mode": "naf-floor",
        "block_length": block_length,
        "radix": 1 << block_length,
        "total_min_weight": total_weight,
        "floor_per_bit": floor_val,
    }
    if signed_density is not None:
        rho = rational(signed_density)
        if rho < 0:
            raise ValueError("signed_density must be nonnegative")
        result["signed_density"] = rho
        result["base_power_simple_normality_excluded"] = rho < floor_val
        result["margin"] = floor_val - rho
    return result


def audit_zero_float(source, *, imports=None, checked_powers=False):
    """Reject inexact syntax and dynamic access in an exact computation module.

    ``imports`` maps module names to allowed from-import bindings. An empty
    set permits a plain import. By default import sites are all rejected.
    Set ``checked_powers`` for code that separately validates nonnegative
    exponent domains. Direct Fraction powers always require integer literals.
    """
    tree = ast.parse(source) if isinstance(source, (str, bytes)) else source
    imports = imports or {}
    forbidden = {"float", "complex", "round", "eval", "exec", "compile", "__import__",
                 "getattr", "setattr", "delattr", "vars", "globals", "locals", "breakpoint",
                 "__builtins__", "__dict__", "__getattribute__", "__getattr__", "__class__",
                 "__mro__", "__subclasses__", "__globals__", "__truediv__", "__rtruediv__",
                 "__itruediv__", "__pow__", "__rpow__", "__ipow__", "from_float", "truediv", "itruediv", "pow"}
    modular_calls = {id(node.func) for node in ast.walk(tree) if isinstance(node, ast.Call)
                     and isinstance(node.func, ast.Name) and node.func.id == "pow"
                     and len(node.args) == 3 and not node.keywords
                     and not any(isinstance(arg, ast.Starred) for arg in node.args)
                     and not (isinstance(node.args[2], ast.Constant) and node.args[2].value is None)}
    for node in ast.walk(tree):
        problem = None
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            problem = "inexact literal"
        elif isinstance(node, ast.Div):
            problem = "true division"
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Pow):
            exponent = node.right if isinstance(node, ast.BinOp) else node.value
            base = node.left if isinstance(node, ast.BinOp) else node.target
            fraction_base = (isinstance(base, ast.Call) and isinstance(base.func, ast.Name)
                             and base.func.id == "Fraction")
            signed = isinstance(exponent, ast.UnaryOp) and isinstance(exponent.op, (ast.UAdd, ast.USub))
            literal = exponent.operand if signed else exponent
            integer_literal = isinstance(literal, ast.Constant) and type(literal.value) is int
            negative = signed and isinstance(exponent.op, ast.USub)
            if fraction_base:
                allowed = integer_literal
            else:
                allowed = not negative and (integer_literal or (checked_powers and not isinstance(literal, ast.Constant)))
            if not allowed:
                problem = "unchecked exponentiation"
        elif isinstance(node, ast.Name) and node.id in forbidden and id(node) not in modular_calls:
            problem = f"forbidden reference {node.id}"
        elif isinstance(node, ast.Attribute) and node.attr in forbidden:
            problem = f"forbidden attribute {node.attr}"
        elif isinstance(node, ast.alias) and (node.name in forbidden or node.asname in forbidden):
            problem = "forbidden import binding"
        elif isinstance(node, ast.Import) and any(imports.get(alias.name) != set() for alias in node.names):
            problem = "unaudited import"
        elif isinstance(node, ast.ImportFrom) and (node.level or any(
                alias.name not in imports.get(node.module, set()) for alias in node.names)):
            problem = "unaudited from-import"
        if problem:
            line = node.lineno if hasattr(node, "lineno") else "operator"
            raise ValueError(f"zero-float audit at {line}: {problem}")
    return tree


def integer_power(base, exponent):
    """Power with a checked integer codomain, including when base is zero."""
    if type(base) is not int or type(exponent) is not int or exponent < 0:
        raise ValueError("integer power requires an integer base and a nonnegative integer exponent")
    return base**exponent


def residue_subset(modulus, entries, target):
    """Return reachable count and distinct entry positions for one residue target."""
    if modulus < 1:
        raise ValueError("residue modulus must be positive")
    previous = {0: None}
    for index, value in enumerate(entries):
        for residue in tuple(previous):
            previous.setdefault((residue + value) % modulus, (residue, index))
        if len(previous) == modulus:
            break
    cursor = target % modulus
    if cursor not in previous:
        return len(previous), None
    selected = []
    while cursor:
        cursor, index = previous[cursor]
        selected.append(index)
    return len(previous), list(reversed(selected))


def minimum_cost_flow(size, edges, source, sink, demand):
    """Exact integral min-cost flow on an initially acyclic capacitated network.

    Edges are (start, end, capacity, rational cost) in topological node order. Returns the amount sent,
    its cost, and flow in input-edge order. Successive shortest augmenting
    paths maintain the absence of negative residual cycles.
    """
    if not 0 <= source < sink < size or type(demand) is not int or demand < 0:
        raise ValueError("flow needs ordered endpoints and nonnegative integer demand")
    edges = list(edges)
    graph = [[] for _ in range(size)]
    forward = []
    for start, end, capacity, cost in edges:
        if (not 0 <= start < end < size or type(capacity) is not int or capacity < 0
                or not isinstance(cost, (int, Fraction))):
            raise ValueError("flow edges need topological order, nonnegative integer capacity and exact cost")
        arc = [end, capacity, cost, len(graph[end])]
        graph[end].append([start, 0, -cost, len(graph[start])])
        graph[start].append(arc)
        forward.append(arc)
    sent = 0
    total = Fraction(0)
    while sent < demand:
        distances = [None] * size
        parent = [None] * size
        distances[source] = 0
        for _ in range(size - 1):
            changed = False
            for start, distance in enumerate(distances):
                if distance is None:
                    continue
                for arc in graph[start]:
                    end, capacity, cost, _ = arc
                    if capacity and (distances[end] is None or distance + cost < distances[end]):
                        distances[end] = distance + cost
                        parent[end] = (start, arc)
                        changed = True
            if not changed:
                break
        if distances[sink] is None:
            break
        amount = demand - sent
        path = []
        end = sink
        while end != source:
            start, arc = parent[end]
            path.append(arc)
            amount = min(amount, arc[1])
            end = start
        for arc in path:
            arc[1] -= amount
            graph[arc[0]][arc[3]][1] += amount
        sent += amount
        total += amount * distances[sink]
    return sent, total, [edge[2] - arc[1] for edge, arc in zip(edges, forward)]


def integer_kernel(matrix, columns):
    """A basis over Z of the full integral kernel of rational rows."""
    basis = [[int(i == j) for i in range(columns)] for j in range(columns)]
    for row in matrix:
        row = list(map(Fraction, row))
        if len(row) != columns:
            raise ValueError("matrix row has the wrong number of columns")
        scale = lcm(*(a.denominator for a in row))
        integral = [int(a * scale) for a in row]
        values = [sum(a * b for a, b in zip(integral, vector)) for vector in basis]
        if not any(values):
            continue
        for i in range(1, len(basis)):
            a, b = values[0], values[i]
            if not b:
                continue
            common = gcd(a, b)
            x = pow(a // common, -1, abs(b) // common)
            y = (common - a * x) // b
            head, other = basis[0], basis[i]
            basis[0] = [x * u + y * v for u, v in zip(head, other)]
            basis[i] = [(a * v - b * u) // common for u, v in zip(head, other)]
            values[0] = common
        basis.pop(0)
    return [vector if next(x for x in vector if x) > 0 else [-x for x in vector] for vector in basis]


def prefix_rate_extrema(prime, start, rates):
    """Extrema of the prefix mean of a step profile repeating by scale prime."""
    mass = Fraction(sum(rates), prime - 1)
    candidates = [Fraction(mass, start)]
    for end, rate in enumerate(rates, start + 1):
        mass += rate
        candidates.append(Fraction(mass, end))
    if len(rates) != (prime - 1) * start or candidates[-1] != candidates[0]:
        raise ValueError("rates must cover a full multiplicative shell")
    return [min(candidates), max(candidates)]


def boundary_flux(motions, profile):
    """Evaluate a scalar piecewise-finite profile against signed source motion."""
    weights = defaultdict(Fraction, profile)
    jumps = {i: weights[i] - weights[i + 1] for i in set(weights) | {j - 1 for j in weights}}
    displacement = sum(weight * (weights[physical] - weights[nominal])
                       for nominal, physical, weight in motions)
    events = defaultdict(Fraction)
    for nominal, physical, weight in motions:
        events[physical] += weight
        events[nominal] -= weight
    flux = Fraction(0)
    terms = []
    positive = negative = Fraction(0)
    for cut in sorted(events.keys() | jumps.keys()):
        flux += events.get(cut, 0)
        if jumps.get(cut):
            contribution = flux * jumps[cut]
            positive += max(0, contribution)
            negative += max(0, -contribution)
            terms.append([cut, flux, jumps[cut]])
    if flux or displacement != positive - negative:
        raise AssertionError("boundary flux identity failed")
    return {"change": displacement, "positive_bound": positive, "negative_bound": negative, "terms": terms}


def main(argv=None):
    import representation_synthesis

    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    digits = commands.add_parser("digits", help="measure a finite digit string")
    digits.add_argument("sequence")
    digits.add_argument("--radix", type=int, default=2)
    digits.add_argument("--width", type=int)
    digits.add_argument("--orbit-precision", type=int)
    stationary = commands.add_parser("stationary", help="verify a rational finite-law certificate")
    stationary.add_argument("input", type=Path)
    frontier = commands.add_parser("frontier", help="analyze monotone rational enclosures")
    inputs = frontier.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--input", type=Path)
    inputs.add_argument("--example", choices=["ln2", "cycle", "champernowne"])
    frontier.add_argument("--levels", type=int, default=8)
    frontier.add_argument("--radix", type=int, default=2)
    frontier.add_argument("--width", type=int, default=2)
    arrivals = commands.add_parser("arrivals", help="complete finite coefficients by column carries")
    inputs = arrivals.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--input", type=Path)
    inputs.add_argument("--example", choices=["ordinary", "squarefree"])
    arrivals.add_argument("--length", type=int, default=12)
    arrivals.add_argument("--radix", type=int, default=2)
    arrivals.add_argument("--stretch", type=int, default=1)
    closure = commands.add_parser("closure", help="certify exact cap-with-overflow carry, signed-borrow, or NAF-floor closure")
    closure.add_argument("--mode", choices=["carry", "signed-borrow", "naf-floor"], required=True)
    closure.add_argument("--cap", type=int, default=3)
    closure.add_argument("--rho-lo", default="1339103/2000000")
    closure.add_argument("--rho-hi", default="1339116/2000000")
    closure.add_argument("--p-ge2")
    closure.add_argument("--imm-lo")
    closure.add_argument("--prop-lo")
    closure.add_argument("--c-hi", default="1339116/1000000")
    closure.add_argument("--stretch", type=int, default=3)
    closure.add_argument("--naf-hi", default="908184/3000000")
    closure.add_argument("--borrow-hi")
    closure.add_argument("--block-length", type=int, default=4)
    closure.add_argument("--signed-density")
    closure.add_argument("--test-simple-normal", action="store_true")
    synthesis = commands.add_parser("synthesis", help="check exact representation certificates")
    actions = synthesis.add_subparsers(dest="action", required=True)
    actions.add_parser("templates", help="list graph templates and registry hypotheses").add_argument("--id")
    explain = actions.add_parser("explain", help="trace routes from a graph node")
    explain.add_argument("target")
    explain.add_argument("--to")
    for action in ("match", "rewrite", "cancel", "group", "partition", "residual"):
        actions.add_parser(action).add_argument("input", type=Path)
    for action, summary in (
        ("moments", "verify or solve exact logarithm moment systems"),
        ("frontier", "compare exact binary prefix costs"),
        ("protect", "check finite protected-prime rays and selective CRT groups"),
        ("carry_dual", "verify carry bounds, recovery and weighted block floors"),
        ("entropy_rank", "compute Hall inequalities and minimum-weight matroid bases"),
        ("multicutoff", "certify per-node logarithm cutoffs and prime-band rates"),
        ("weight_cone", "evaluate and optimize periodic signed-digit prices"),
        ("reset_check", "check rational defects and cyclotomic packet resets"),
        ("partition_plan", "construct dyadic completions and protected-prime witnesses"),
        ("multi_prime", "check multi-prime resonance, ray rank and Hall constraints"),
        ("log-identity", "verify rational log identities and enclose dyadic denominator rates"),
        ("log-pareto", "compare exact 15-coordinate logarithm profiles"),
        ("log-dual", "verify an exact equality-system exclusion certificate"),
        ("dyadic-packet", "compute an ln 2 packet's reduced depth and two-term criterion"),
        ("quadratic-word-law", "solve exact multi-clock quadratic q-series word frequencies"),
        ("coupled-recoding", "check cyclic prices and source-disjoint packet savings"),
        ("stern-residues", "classify Stern partial-sum residue frequencies"),
        ("kempner-mahler", "compute polygonal word and discrepancy extrema and exact uniform order"),
    ):
        actions.add_parser(action, help=summary).add_argument("input", type=Path)
    for action in representation_synthesis.PHASE41_OPERATIONS:
        actions.add_parser(action).add_argument("input", type=Path)
    args = parser.parse_args(argv)

    try:
        if args.command == "digits":
            result = analyze_digits(args.sequence, args.radix, args.width, args.orbit_precision)
        elif args.command == "stationary":
            result = verify_stationary(load_json(args.input))
        elif args.command == "synthesis":
            if args.action == "templates":
                spec = {"id": args.id} if args.id else {}
            elif args.action == "explain":
                spec = {"target": args.target, "to": args.to}
            else:
                spec = load_json(args.input, parse_float=representation_synthesis.reject_inexact,
                                 parse_constant=representation_synthesis.reject_inexact,
                                 object_pairs_hook=representation_synthesis.unique_object)
            result = representation_synthesis.run(args.action, spec)
        elif args.command == "closure":
            if args.mode == "carry":
                result = analyze_carry_closure(
                    args.cap, args.rho_lo, args.rho_hi,
                    p_ge2=args.p_ge2, imm_lo=args.imm_lo, prop_lo=args.prop_lo,
                    test_simple_normal=args.test_simple_normal,
                )
            elif args.mode == "naf-floor":
                result = analyze_naf_block_floor(args.block_length, signed_density=args.signed_density)
            else:
                result = analyze_signed_borrow_closure(
                    args.c_hi, args.stretch, args.naf_hi,
                    borrow_hi=args.borrow_hi, test_simple_normal=args.test_simple_normal,
                )
        elif args.command == "frontier":
            if args.example and args.radix != 2:
                raise ValueError("built-in frontiers use binary")
            if args.input:
                values = load_json(args.input)
                if not isinstance(values, list):
                    raise ValueError("frontier input is a JSON array of rational numbers")
                integer(len(values), 2, 256, "number of approximations")
                approximants = [rational(value) for value in values]
            else:
                approximants = frontier_example(args.example, integer(args.levels, 2, 256, "levels"))
            result = analyze_frontier(approximants, args.radix, args.width)
        else:
            coefficients = (load_json(args.input) if args.input else
                            arrival_example(args.example, integer(args.length, 1, 512, "length")))
            if not isinstance(coefficients, list):
                raise ValueError("arrivals input is a JSON array of nonnegative integers")
            result = analyze_arrivals(coefficients, args.radix, args.stretch)
        if args.command == "synthesis" and args.action in representation_synthesis.BOUNDED_SOURCES:
            # Exact bounded certificates can contain numerators larger than the input parser's limit.
            limit = sys.get_int_max_str_digits()
            try:
                sys.set_int_max_str_digits(0)
                print(json.dumps(result, default=str, indent=2))
            finally:
                sys.set_int_max_str_digits(limit)
        else:
            print(json.dumps(result, default=str, indent=2))
    except ValueError as error:
        if args.command == "synthesis" and args.action in representation_synthesis.BOUNDED_SOURCES:
            parser.error(f"{args.action}: {error}")
        parser.error(str(error))
    except (AssertionError, AttributeError, IndexError, OSError, TypeError, KeyError, ZeroDivisionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
