#!/usr/bin/env python3
"""Exact finite replay for Phase 58 W1-C. No inputs or generated files."""

import ast
from fractions import Fraction
from math import isqrt
from pathlib import Path


def check(condition, *witness):
    if not condition:
        raise RuntimeError(witness)


def exact_ast(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            return False
        if isinstance(node, ast.Constant) and type(node.value) not in (
            int, bool, str, bytes, type(None)
        ):
            return False
        if isinstance(node, ast.Name) and node.id in {"float", "complex"}:
            return False
        if isinstance(node, ast.Attribute) and node.attr in {"float", "complex"}:
            return False
    return True


def root_prefix(poly, radix, n, upper=True):
    a, b, c = poly
    scale = radix**n
    disc = b * b - 4 * a * c
    s = isqrt(disc * scale**2)
    check(s * s < disc * scale**2 < (s + 1)**2, poly)
    return (-b * scale + (s if upper else -s - 1)) // (2 * a)


def digits(poly, radix, n, upper=True):
    cuts = [root_prefix(poly, radix, m, upper) for m in range(n + 1)]
    ds = [0] + [cuts[m] - radix * cuts[m - 1] for m in range(1, n + 1)]
    check(all(0 <= d < radix for d in ds), poly, radix, upper)
    return cuts, ds


def moments(digit):
    n = len(digit) - 1
    ordered = [0] * (n + 1)
    unordered = [0] * (n + 1)
    diag = [0] * (n + 1)
    support = [i for i in range(1, n + 1) if digit[i]]
    for k, i in enumerate(support):
        for j in support[k:]:
            if i + j > n:
                break
            unordered[i + j] += 1
            diag[i + j] += int(i == j)
            ordered[i + j] += 1 if i == j else 2
    weighted = [sum(digit[i] * digit[m - i] for i in range(1, m))
                for m in range(n + 1)]
    check(all(ordered[m] == 2 * unordered[m] - diag[m] for m in range(n + 1)))
    return ordered, unordered, diag, weighted


def carry(radix, linear, constant, digit, weighted):
    ts = [constant]
    for d, r in zip(digit[1:], weighted[1:]):
        ts.append(radix * ts[-1] - r - linear * d)
    return ts


def depth_parameters(b, length, refine):
    h = 2 if b % 2 == 0 else 1
    geom = sum(j * b**(j - 1) for j in range(1, length + 1))
    check((b - 1)**2 * geom == b**length * ((b - 1) * length - 1) + 1, b, length)
    extra = max(0, min(h * (b - 1) * b**length,
                       h * (b**(length + 1) - 1) - 2 * (b - 1)**2)) if refine else 0
    charge = h * (b - 1) * geom
    ratio = Fraction(2 * (h * b**length + extra), 2 * (b - 1) + charge + length * extra)
    return h, extra, charge, ratio


def coefficients():
    rows = []
    for b in range(2, 257):
        length = 2 if b % 2 else 1
        expected = (Fraction(2 * b**2, (b - 1) * (2 * b + 3)) if b % 2
                    else Fraction(b, b - 1))
        stronger = (Fraction(b**2 + b**3 - 2 * (b - 1)**2 - 1,
                             (b - 1) * (2 * b + 3) // 2 + b**3 - 2 * (b - 1)**2 - 1)
                    if b % 2 else Fraction(3 * b - 2, 2 * (b - 1)))
        check(depth_parameters(b, length, True)[3] == stronger, b)
        check((stronger > expected) == (b >= 4), b)
        for width in range(17):
            ratio = depth_parameters(b, width, False)[3]
            check(ratio <= expected, b, width, ratio)
            tied = width == length or (b, width) in {(2, 0), (3, 1)}
            check((ratio == expected) == tied, b, width, ratio)
            if width:
                prev = depth_parameters(b, width - 1, False)[3]
                h = 2 if b % 2 == 0 else 1
                sign = (2 * (b - 1)**2 + h) - h * b**width
                check((ratio > prev) == (sign > 0) and (ratio == prev) == (sign == 0), b, width)
        if b in (2, 3, 4, 5, 6, 8, 9, 10):
            rows.append(f"{b}:{expected}->{stronger}")
    return " ".join(rows)


def trial_interval(b, linear, ds, ts, q, diag, r, prefix, lo, hi, length):
    h, extra, charge, coefficient = depth_parameters(b, length, True)
    count = prefix[-1]
    # In the interval proof, q is zero outside (lo, hi].
    occ = [m for m in range(lo + 1, hi + 1) if q[m]]
    total_u = sum(q[lo + 1:hi + 1])
    total_p = 2 * total_u - sum(diag[lo + 1:hi + 1])
    check(2 * total_u <= total_p + count)
    weights = []
    last_l = []
    for m in range(lo + 1, hi + 1):
        empty = True
        val = h
        for j in range(1, length + 1):
            empty = empty and (m - j + 1 <= lo or q[m - j + 1] == 0)
            if empty:
                val += h * (b - 1) * b**(j - 1)
        weights.append(val)
        last_l.append(all(q[i] == 0 for i in range(max(lo + 1, m - length), m)))
    for j in range(1, length + 1):
        spoiled = sum(any(q[i] for i in range(max(lo + 1, m - j + 1), m + 1))
                      for m in range(lo + 1, hi + 1))
        check(spoiled <= j * len(occ) <= j * total_u, b, lo, hi, length, j)
    check(sum(weights) >= h * b**length * (hi - lo) - charge * len(occ))
    check(sum(last_l) >= hi - lo - length * len(occ))
    actual_bad = 0
    for m, val, prev_empty in zip(range(lo + 1, hi + 1), weights, last_l):
        bad = m <= lo + length + 1 or any(
            ds[i] or (h == 2 and i % 2 == 0 and ds[i // 2] % 2)
            for i in range(m - length - 1, m + 1)
        )
        actual_bad += int(bad)
        surplus = ts[m] - val
        if not bad:
            check(surplus >= 0, b, lo, hi, m, length, "nested")
            check(surplus + extra * max(q[m] - 1, 0) >= extra * prev_empty,
                  b, lo, hi, m, length, "after empty run")
    check(actual_bad <= 3 * (length + 2) * (count + 1))
    tsum = sum(ts[lo + 1:hi + 1])
    error = (h * b**length + extra) * actual_bad
    check(tsum >= (h * b**length + extra) * (hi - lo)
          - (charge + extra * length) * total_u - error, b, lo, hi, length)
    boundary = b * (ts[lo] - ts[hi]) - linear * sum(ds[lo + 1:hi + 1])
    assert_r = sum(r[lo + 1:hi + 1])
    check(assert_r == (b - 1) * tsum + boundary)
    check(assert_r <= (b - 1)**2 * total_p)
    cap = b * ((b - 1) * count + b + linear) + linear * (b - 1) * count
    check(boundary >= -cap)
    denom = (b - 1) * (2 * (b - 1) + charge + length * extra)
    err = 2 * cap + (b - 1) * (2 * error + (charge + length * extra) * count)
    check(total_p >= coefficient * (hi - lo) - Fraction(err, denom), b, lo, hi, length)


def root_trials():
    bases = (2, 3, 4, 5, 6, 8, 9, 10)
    roots = ((1, 0, -2), (1, -1, -1), (1, 0, -8), (1, 0, -12),
             (1, 11, 29), (1, 10**6, -1), (1, 10**6, -10**6))
    n, guard = 192, 16
    cuts = intervals = parity_edges = 0
    for b in bases:
        for poly in roots:
            floors, ds = digits(poly, b, n + guard)
            other, cs = digits(poly, b, n + guard, upper=False)
            (_, beta, gamma), floor = poly, floors[0]
            linear, constant = 2 * floor + beta, -(floor**2 + beta * floor + gamma)
            check(1 <= constant <= linear, poly, b, constant, linear)
            check(all(cs[m] + ds[m] == b - 1 for m in range(1, n + guard + 1)))
            check(all(floors[m] + other[m] == -beta * b**m - 1 for m in range(n + guard + 1)))
            _, q, diag, r = moments(ds)
            ts = carry(b, linear, constant, ds, r)
            prefix = [0]
            for d in ds[1:n + 1]:
                prefix.append(prefix[-1] + int(d != 0))
            for m in range(n + 1):
                den = b**m
                num = floors[m] - floor * den
                check(num**2 + linear * num * den < constant * den**2
                      < (num + 1)**2 + linear * (num + 1) * den)
                check(1 <= ts[m] <= (b - 1) * prefix[m] + b + linear)
                part = sum((r[m + j] + linear * ds[m + j]) * b**(guard - j)
                           for j in range(1, guard + 1))
                err = (b - 1) * (prefix[m] + guard) + b + linear
                check(part < ts[m] * b**guard <= part + err, poly, b, m, "tail")
                if m and b % 2 == 0:
                    diagonal_odd = ds[m // 2] % 2 if m % 2 == 0 else 0
                    check(r[m] % 2 == diagonal_odd)
                    check(ts[m] % 2 == (linear * ds[m] + diagonal_odd) % 2)
                    if m % 2 == 0 and ds[m // 2] and not diagonal_odd:
                        parity_edges += 1
                    check(ts[m] != 1 or ds[m] or diagonal_odd)
            cuts += n + 1
            fixture = {(0, m) for m in (0, 1, 2, 5, 17, 47, 96, 191, n)}
            fixture |= {(m // 3, m) for m in range(8, n + 1, 8)}
            fixture |= {(m - 1, m) for m in range(1, n + 1, 13)}
            for lo, hi in sorted(fixture):
                for length in (1, 2, 3, 4):
                    trial_interval(b, linear, ds, ts, q, diag, r, prefix, lo, hi, length)
                    intervals += 1
    check(parity_edges > 0)
    return cuts, intervals, parity_edges


def digit_weight(b, n):
    result = 0
    while n:
        n, d = divmod(n, b)
        result += int(d != 0)
    return result


def multiplier_trials():
    tested = 0
    for b in (2, 3, 4, 5, 6, 8, 9, 10):
        for a in (1, 2, 3, 5, 11, 15, 41, b, b**2, b**2 - 1):
            poly = (a, 11, -7)
            if isqrt(121 + 28 * a)**2 == 121 + 28 * a:
                continue
            s = 0
            while b**s < a:
                s += 1
            width = max(digit_weight(b, a * d) for d in range(1, b))
            check(1 <= width <= s + 1)
            shift = 0
            while shift <= 2 * s + 1 and b**shift % a:
                shift += 1
            for upper in (False, True):
                floors, ds = digits(poly, b, 96 + max(s, shift), upper)
                prod, out = digits((1, 11, -7 * a), b, 96, upper)
                if shift <= 2 * s + 1:
                    c = -7 * (b**(2 * shift) // a)
                    beta = 11 * (b**shift // a)
                    _, shifted = digits((1, beta, c), b, 96, upper)
                    check(shifted[1:] == ds[shift + 1:shift + 97])
                for m in range(1, 97):
                    check(0 <= prod[m] - a * floors[m] < a)
                    check(not out[m] or any(ds[m:m + s + 1]))
                    count = sum(bool(d) for d in out[1:m + 1])
                    check(count <= (s + 1) * sum(bool(d) for d in ds[1:m + s + 1]))
                    tail = prod[m] - a * floors[m]
                    check(count <= width * sum(bool(d) for d in ds[1:m + 1]) + digit_weight(b, tail))
                    tested += 1
    return tested


def aligned_trials():
    checked = 0
    for k in range(2, 129):
        q = k * k - 2 * k + 3
        best = max(1, (q - 1).bit_length() - 1)
        for length in range(1, best + 6):
            geom = sum(2**(j - 1) * (2 * k + j - 2) for j in range(1, length + 1))
            check(geom == 2**length * (2 * k + length - 3) - 2 * k + 3)
            ratio = Fraction(k * 2**(length + 1), k * k + geom)
            check(ratio == Fraction(2 * k * 2**length, (2 * k + length - 3) * 2**length + q))
            opt = Fraction(2 * k * 2**best, (2 * k + best - 3) * 2**best + q)
            check(ratio <= opt < Fraction(2**k, 2**k - 1))
        length = (k * k - 1).bit_length()
        check(q <= 2**length < 2 * k * k)
    for k in range(2, 9):
        for n in range(2, 9):
            m = k * n
            for i in range(1, m + 1):
                for j in range(1, m + 1):
                    x, y = (i + k - 1) // k, (j + k - 1) // k
                    check(k * (x + y - 2) + 2 <= i + j <= k * (x + y))
                    check(i + j > m or x + y <= n + 1)
                    checked += 1
            check(k * (n - 1) + 2 <= m)  # blocks 1 and n may enter at sum n+1
    return checked


def reflected_control():
    tested = 0
    for b in (2, 3, 4, 5, 6, 8, 9, 10):
        for m in (2, 3, 7, 16):
            poly = (1, -b**m, 1)
            floors, ds = digits(poly, b, 2 * m - 1, upper=False)
            check(floors[0] == 0)
            _, _, _, r = moments(ds)
            ts = carry(b, -b**m, -1, ds, r)
            check(ds == [0] * m + [1] + [0] * (m - 1))
            check(ts[m:2 * m] == [0] * m)
            tested += m
    return tested


def main():
    check(exact_ast(Path(__file__).read_bytes()))
    mutations = ("z = 1.0", "z = 1j", "z = 1 / 2", "assert True",
                 "z = float(1)", "z = complex(1)", "z = builtins.float(1)")
    for source in mutations:
        check(not exact_ast(source), "AST mutation", source)
    check(exact_ast("from fractions import Fraction\nx = Fraction(7, 3) + 10 // 4"))
    print(f"AST exact arithmetic: {len(mutations)} rejected mutations")
    print(f"window coefficients (proposal -> refined): {coefficients()}")
    cuts, intervals, parity_edges = root_trials()
    print(f"quadratic replay: {cuts} cuts, {intervals} intervals, {parity_edges} even nonzero diagonal edges")
    print(f"nonmonic multiplier identities: {multiplier_trials()} prefix checks")
    print(f"Phase 57 aligned geometry: {aligned_trials()} bit pairs")
    print(f"signed quadratic control: {reflected_control()} genuine zero carries")


if __name__ == "__main__":
    main()
