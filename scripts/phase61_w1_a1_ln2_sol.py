"""Exact replay of Phase 61 Route A1. No inputs besides this source."""

import ast
import sys
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from pathlib import Path


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def forbidden(source):
    return [node for node in ast.walk(ast.parse(source)) if (
        isinstance(node, (ast.Div, ast.Assert))
        or isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex")
        or isinstance(node, ast.Name) and node.id in ("float", "complex")
        or isinstance(node, ast.Attribute) and node.attr in ("float", "complex")
    )]


def audit():
    require(not forbidden(Path(__file__).read_bytes()), "inexact or removable source")
    probes = ("x = 0.5", "x = 2j", "x = float(1)", "x = complex(1)",
              "x = api.float(1)", "x = a / b", "x /= b", "assert x")
    require(all(forbidden(probe) for probe in probes), "AST rejection probe")
    require(not forbidden("x = F(-1, 4) + n // 2"), "AST acceptance probe")
    print("AST float=0 complex=0 true_div=0 assert=0; rejection probes=8")


def floor(x):
    return x.numerator // x.denominator


def frac(x):
    return x - floor(x)


def digit(x):
    return floor(4 * x) % 4


def diagonal_count(table):
    return sum(table[z, z] for z in range(4))


def half_up_round(x):
    return floor(x + F(1, 2))


def open_floor(lo, hi):
    value = floor(lo)
    require(lo < hi and value == -floor(-hi) - 1, "unsettled open floor")
    return value


def split_support(n, primes):
    residual = n
    for prime in primes:
        while residual % prime == 0:
            residual //= prime
    return n // residual, residual


def packet(q):
    start, end = q + 1, 3 * q - 1
    rows = tuple(range(start, end + 1, 2))
    core = []
    power = 3
    while power <= q:
        core.append(power)
        power *= 3
    s = sum(F(1, k * 2**k) for k in core)
    v = F(2, 3 * q * 2**(3 * q))
    s_lo = s + F(1, 3 * q * 2**(3 * q))
    s_hi = s_lo + F(2, 9 * q * 2**(9 * q))
    require(s < s_lo < s_hi < s + v, "nested Stoneham bracket")

    e_full = lcm(*range(1, end + 1))
    t = end + e_full.bit_length() + 4
    m = (t + 3) // 3
    f = sum(F(2, k * 3**k) for k in range(1, 2 * m, 2))
    f_err = F(9, 4 * (2 * m + 1) * 3**(2 * m + 1))
    require(0 < f_err < F(1, 2**t), "atanh tail")
    require(3 * (t + 1) * 2**(t + 1) < 4 * (2 * m + 1) * 9**m,
            "atanh error is smaller than the first omitted dyadic term")
    ct = sum(F(1, k * 2**k) for k in range(1, t + 1))
    ct_err = F(1, (t + 1) * 2**t)
    require(0 < f - ct < ct_err, "positive literal recovery error")
    x_lo, x_hi = max(f, ct), min(f + f_err, ct + ct_err)
    require(x_lo < x_hi, "independent logarithm brackets")
    offset_lo, offset_hi = x_lo - 4 * s_hi, x_hi - 4 * s_lo
    require(F(1, 2) < offset_lo < offset_hi < F(8, 15),
            "literal minus four times the core lies in the Cantor gap")
    require(offset_lo - F(1, 3) > F(1, 6), "one-third origin rejection")
    for cant_digit, arm in ((1, (F(1, 3), F(5, 12))), (2, (F(7, 12), F(2, 3)))):
        require(tuple(F(cant_digit + x, 4) for x in (F(1, 3), F(2, 3))) == arm,
                "fair and digit-coupled Cantor arm")
        require(max(offset_lo - arm[1], arm[0] - offset_hi) > F(1, 20), "Cantor origin rejection")

    denoms = [1] * (end + 1)
    head = F(0)
    for i in range(1, end + 1):
        denoms[i] = denoms[i - 1]
        head *= 2
        if i not in core:
            denoms[i] = lcm(denoms[i], i)
            head += F(1, i)
    direct_end = head
    unrounded_end = 2**end * (f - ct) + direct_end
    end_num = half_up_round(denoms[end] * unrounded_end)
    require(end_num == denoms[end] * direct_end, "absolute terminal recovery")
    heads = {end: F(end_num, denoms[end])}
    for i in range(end, start, -1):
        heads[i - 1] = F(heads[i] - F(1, i), 2)

    # Compute the exact ordinary tail cut independently of the backward head.
    trunc_tail = sum(F(1, k * 2**(k - start)) for k in range(start + 1, t + 1))
    require(trunc_tail == 2**start * ct - sum(F(2**(start - k), k)
                                             for k in range(1, start + 1)),
            "entry tail at the ordinary Taylor cut")
    da, db = x_lo - f, x_hi - f
    phase_proofs = {}
    tables = [Counter() for _ in range(9)]
    table_window = [Counter() for _ in range(9)]
    w = 2 * (5 * q // 8)
    for i in range(start, end + 1):
        if i % 2 == 0:
            g = 2**i * s
            h = heads[i]
            e_i = denoms[i]
            num = e_i * h
            comparison = e_i * (2**i * (f - s) - trunc_tail)
            err = comparison - num
            require(num.denominator == 1 and half_up_round(comparison) == num,
                    "absolute row recovery")
            require(err == e_i * 2**i * (f - ct) and 0 < err < F(1, 16 * (t + 1)),
                    "signed recovery error")
            require(frac(g) == F((-pow(4, (i - start) // 2, q)) % q, q),
                    "absolute Stoneham clock")
            omega_lo, omega_hi = 2**i * da, 2**i * db
            remainder_lo, remainder_hi = 2**i * (f - s_hi) + omega_lo, 2**i * (f - s_lo) + omega_hi
            tau_lo, tau_hi = remainder_lo - h, remainder_hi - h
            first_retained = 1 if i < end else 2
            require(F(1, 2**first_retained * (i + first_retained)) < tau_lo
                    and tau_lo < tau_hi < F(1, i + 1),
                    "retained tail bracket")
            for j in range(9):
                shift = F(2**i * j, 9)
                label = open_floor(12 * (2**i * s_lo + shift), 12 * (2**i * s_hi + shift)) % 4
                require(label == digit(3 * (g + shift)), "true shifted label")
                short_floor = floor(4 * (h - shift))
                true_floor = open_floor(4 * (remainder_lo - shift), 4 * (remainder_hi - shift))
                carry = open_floor(frac(4 * (h - shift)) + 4 * tau_lo,
                                   frac(4 * (h - shift)) + 4 * tau_hi)
                require(carry in (0, 1) and true_floor == short_floor + carry, "digit carry")
                phase_proofs[i, j] = label, short_floor, carry
                cell = label, true_floor % 4
                tables[j][cell] += 1
                if i <= w:
                    table_window[j][cell] += 1
        if i < end:
            trunc_tail = 2 * trunc_tail - F(1, i + 1)

    returns = 0
    if q >= 27:
        for step in (q // 9, q // 3):
            returns += replay_returns(q, start, end, rows, step, s, x_lo, x_hi,
                                      s_lo, s_hi, f, ct, heads, denoms, phase_proofs)
    if q == 729:
        for entry, expected in ((738, (0, 3, 0)), (900, (0, 0, 1))):
            guarded = [phase_proofs[entry + 2 * k, 0] for k in range(6)]
            require(tuple(lab for lab, _, _ in guarded) == (3, 3, 0, 2, 1, 0), "guarded label word")
            require(tuple((short + carry) % 4 for _, short, carry in guarded[:3]) == expected,
                    "guarded literal remainder word")
    window_rows = tuple(i for i in rows if i <= w)
    verify_fourier(rows, phase_proofs, tables)
    verify_fourier(window_rows, phase_proofs, table_window)
    early_signed_cell = internal_cell_surplus(window_rows, phase_proofs, table_window)
    full_signed_cell = internal_cell_surplus(rows, phase_proofs, tables)
    g, lift = translated_origin(start, end, x_lo, x_hi)
    for i in rows:
        comparison = denoms[i] * 2**i * (f - ct)
        lift_num = denoms[i] * 2**i * lift
        require(lift_num.denominator == 1 and lift_num >= 1, "translated lattice numerator")
        require(comparison - lift_num < -F(15, 16), "unadjusted origin rejects BA-268")
        require(denoms[i] * 2**i * F(1, 20) > F(1, 8), "fixed-control clearance")
    ba_hits = 0
    for i in rows:
        if i <= w:
            lo, hi = 4 * 2**i * (x_lo + lift - s_hi), 4 * 2**i * (x_hi + lift - s_lo)
            ba_hits += open_floor(lo, hi) % 4 == phase_proofs[i, 0][0]

    n_full, n_window = end // 2 + 1, w // 2 + 1
    m_full = len(rows) - 1
    m_window = len(window_rows) - 1
    verify_fraction(q, m_full, n_full, m_window, n_window)
    print(f"q={q} cutoff={t} signed_pairs={returns} ba268_grid_bits={g.bit_length()} ba268_early_hits={ba_hits}")
    print("  genuine early hits=" + ",".join(str(diagonal_count(table)) for table in table_window))
    print("  genuine full hits=" + ",".join(str(diagonal_count(table)) for table in tables))
    print(f"  internal fractions early={F(m_window, n_window)} full={F(m_full, n_full)}")
    print(f"  internal 12F-M at j=0 L=0 C=1: early={early_signed_cell} full={full_signed_cell}")
    verify_exponents(q, start, end, v)


def replay_returns(q, start, end, rows, step, s, x_lo, x_hi, s_lo, s_hi, f, ct, heads, denoms, phases):
    scale = 4**step
    drift = sum(F(2**(2 * step - k), start + k) for k in range(1, 2 * step + 1))
    total = 0
    for i in rows:
        later = i + 2 * step
        if later > end:
            break
        a = 2**later - 2**i
        expect = F(0) if step == q // 3 else F(2, 3)
        require(frac(a * s) == expect, "signed finite-core offset")
        j0, j1 = denoms[i] * heads[i], denoms[later] * heads[later]
        require(j1 - scale * (denoms[later] // denoms[i]) * j0 == denoms[later] * drift,
                "paired numerator recurrence")
        delta = heads[later] - heads[i]
        anchored = delta - a * (f - s)
        signed_lo = delta + a * (s - x_hi)
        signed_hi = delta + a * (s - x_lo)
        lower, upper = F(step, (i + 1) * (later + 1)), F(2 * step, (i + 1) * (later + 1))
        require(lower < signed_lo < signed_hi <= anchored and signed_hi < upper,
                "strict signed ordinary-tail difference and absolute offset")
        require(0 < a * (f - ct) < F(1, denoms[i]), "signed two-entry recovery offset")
        require(0 < a * (s_lo - s) < a * (s_hi - s), "negative genuine core correction")
        for j in range(9):
            label, short, carry = phases[i, j]
            label_1, short_1, carry_1 = phases[later, j]
            require(label == label_1, "repeated shifted label")
            y = heads[i] - F(2**i * j, 9)
            offset = floor(scale * frac(4 * y) + 4 * drift)
            require(short_1 - short == (scale - 1) * short + offset, "unwrapped short-word offset")
            signed = (scale - 1) * short + offset + carry_1 - carry
            require(short_1 + carry_1 - short - carry == signed, "signed genuine-word offset")
            require((short_1 + carry_1 - label) % 4 == (short + carry - label + signed) % 4,
                    "paired comparison at the shared label")
            total += 1
        if later + 2 <= end:
            for k in (i, i + 1):
                drift = 2 * drift - F(scale, k + 1) + F(1, k + 2 * step + 1)
    return total


def verify_fourier(rows, phases, tables):
    for j, table in enumerate(tables):
        for label in range(4):
            values = [(short + carry) % 4 for i in rows
                      for lab, short, carry in (phases[i, j],) if lab == label]
            real = sum((1, 0, -1, 0)[d] for d in values)
            imag = sum((0, 1, 0, -1)[d] for d in values)
            parity = sum((1, -1)[d % 2] for d in values)
            for digit_value, projection in enumerate((real, imag, -real, -imag)):
                require(4 * table[label, digit_value] - len(values)
                        == 2 * projection + (-1)**digit_value * parity, "signed cell Fourier inversion")


def internal_cell_surplus(rows, phases, tables):
    internal_tables = [table.copy() for table in tables]
    for j, table in enumerate(internal_tables):
        label, short, carry = phases[rows[-1], j]
        table[label, (short + carry) % 4] -= 1
    verify_fourier(rows[:-1], phases, internal_tables)
    return 12 * internal_tables[0][0, 1] - (len(rows) - 1)


def translated_origin(start, end, lo, hi):
    r = (start + 2) // 3
    _, g = split_support(lcm(*range(1, r + 1)), (2, 3, 5, 7))
    protected = 9
    for p in range(start + 1, end + 1):
        if all(p % d for d in range(2, isqrt(p) + 1)):
            protected *= p
    require(gcd(g, protected) == 1, "protected BA-268 grid")
    aim = -open_floor(g * 2**start * lo + F(1, 2), g * 2**start * hi + F(1, 2))
    coefficient = aim * pow(protected, -1, g) % g if g > 1 else 0
    z = protected * (coefficient or g)
    require(z > 0 and z % protected == 0 and (z - aim) % g == 0, "nonzero BA-268 lift")
    require(g * (r + 1) * r**4 >= 2**r, "BA-268 grid size")
    return g, F(z, g * 2**start)


def verify_fraction(q, m_full, n_full, m_window, n_window):
    u = 5 * q // 8
    require(F(m_full, n_full) == F(2 * (q - 1), 3 * q + 1), "full internal window fraction")
    require(F(m_window, n_window) == F(u - (q + 1) // 2, u + 1), "early internal window fraction")
    for m, n in ((m_full, n_full), (m_window, n_window)):
        require(max(F(4 * m, 3), n) == n, "single-cell gap is window fraction times bias")


def in_right_closed_arc(x, right, length):
    return frac(right - x) < length


def verify_geometry():
    mesh = 120
    for c in (F(0), F(1, 3), F(2, 3)):
        pairs = {(digit(3 * (c + F(2 * k + 1, 24))), digit(-F(2 * k + 1, 24))) for k in range(12)}
        require(pairs == {(l, d) for l in range(4) for d in range(4) if l != d}, "reference cells")
        for dl, dr in ((0, 0), (0, 12), (12, 0), (8, 16), (12, 12)):
            left, right = F(dl, mesh), F(dr, mesh)
            for k in range(mesh):
                g = c + F(k, mesh)
                before = digit(c - g)
                for shift in range(-dl, dr + 1):
                    after = digit(c - g + F(shift, mesh))
                    if after == before:
                        continue
                    for target in (before, after):
                        l, r = c - F(target, 4), c - F(target + 1, 4)
                        if target == after:
                            swept = in_right_closed_arc(g, l + right, right) or in_right_closed_arc(g, r, left)
                        else:
                            swept = in_right_closed_arc(g, l, left) or in_right_closed_arc(g, r + right, right)
                        require(swept, "one-sided cell sweep containment")
    for d in range(4):
        for y in (F(1, 3), F(5, 12), F(7, 12), F(2, 3), F(2, 5), F(3, 5)):
            for k in range(1, 10):
                x = F(d, 4) + F(k, 40)
                require(digit(x) != digit(x + y), "fixed-control native displacement")
    print("single cell: directed sweep <= 4 ell / 3; limiting gaps early=delta/5 full=2delta/3")


def verify_exponents(q, i, end, v):
    if q < 27:
        return
    for h in (q // 9, q // 3):
        b = 1 if h == q // 3 else 3
        a = 2**i * (4**h - 1)
        denominator = b * a
        smooth, cofactor = split_support(denominator, (2, 3))
        require(smooth == 2**i * q and q * cofactor == b * (4**h - 1), "exact denominator profile")
        m = h + (q + 31) // 32
        if i + 2 * h + 2 * (m - 1) <= end:
            normalized_error = (F(1, a * 4**m) + v) * denominator * cofactor
            require(normalized_error == F(b * b * (4**h - 1), q * 4**m) + denominator * cofactor * v,
                    "same-cut normalized error")
            require(normalized_error**64 * denominator < 1, "finite super-return threshold at epsilon=1/64")
        short_length = (q.bit_length() - 1) // 2
        short_obstruction = F(b * cofactor, 4**short_length)
        require(short_obstruction == F(b * b * (4**h - 1), q * 4**short_length), "short-word term")
        if q >= 81:
            require(short_obstruction > 1, "logarithmic word misses even the limiting critical exponent")
        for cutoff in (0, 1, 4, h):
            denominator_factor = 2**cutoff * lcm(*range(i + 1, i + cutoff + 1),
                                                *range(i + 2 * h + 1, i + 2 * h + cutoff + 1))
            unreduced = denominator * denominator_factor
            _, larger_cofactor = split_support(unreduced, (2, 3))
            scaled_first_tail = F(2 * h, 2**(cutoff + 1) * (i + cutoff + 1) * (i + 2 * h + cutoff + 1))
            exact_lower = scaled_first_tail * unreduced * larger_cofactor * F(1, a)
            require(exact_lower >= F(b * h * cofactor, (i + cutoff + 1) * (i + 2 * h + cutoff + 1)),
                    "smoothing correction costs at least the new power of two")
    print("  Ridout: exact smooth/residual profile and same-cut repeated-word threshold checked")


def verify_metric_argument():
    # In denominator shells, distinct fractions have spacing at least 1/(4*s*R^2).
    for s in (1, 8, 9, 72):
        for r in (1, 2, 4, 8, 16):
            spacing = F(1, 4 * s * r * r)
            mesh = 1
            cylinders = 1
            while F(1, mesh) > spacing:
                mesh *= 4
                cylinders *= 2
            require(F(1, mesh) <= spacing and cylinders**2 * spacing < 4, "Cantor cover count")
            for d in range(r, 2 * r):
                for e in range(r, 2 * r):
                    require(F(1, s * d * e) > spacing, "rational shell spacing")
    require(32**2 * 8 < 96**2, "shell exceptional-mass constant")
    print("Cantor denominator-form control: shell spacing, covering count and mass constant checked")


def main():
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    audit()
    verify_geometry()
    verify_metric_argument()
    for exponent in range(2, 7):
        packet(3**exponent)
    print("Finite certificate only. Native recurrence and the literal discrepancy gap are open.")


if __name__ == "__main__":
    main()
