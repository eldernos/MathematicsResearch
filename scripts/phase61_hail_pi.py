"""Unadjusted Machin and BBP diagnostics for pi and the BA-278 cylinder."""

from fractions import Fraction as F
from math import isqrt, lcm, prod


LAST = 255
SPIKES = (26, 48, 96, 192, 384, 768)
CONTRACT = {"hexadecimal_starts": [0, LAST], "successor_guard": LAST + 1,
            "control_spikes": SPIKES, "control_splice_first": 24, "control_cylinder_last": 1023}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nearest(x):
    return (x + F(1, 2)) // 1


def rounded(lo, hi):
    require(nearest(lo) == nearest(hi), "unresolved half-up enclosure")
    return nearest(lo)


def atan_box(q, unit):
    lo = hi = k = 0
    power = q
    while (2*k+1) * power <= unit:
        term, remainder = divmod(unit, (2*k+1) * power)
        ceiling = term + bool(remainder)
        if k % 2:
            lo, hi = lo - ceiling, hi - term
        else:
            lo, hi = lo + term, hi + ceiling
        k += 1
        power *= q*q
    return lo - k % 2, hi + (1-k % 2)


def coefficient(n):
    k = 8*n
    return F(4, k+1) - F(2, k+4) - F(1, k+5) - F(1, k+6)


def runs(column):
    result = []
    for index, value in enumerate(column, 1):
        if result and result[-1][2] == value:
            result[-1][1] = index
        else:
            result.append([index, index, value])
    return result


def diagnostics(head, target, check_crossings):
    left = [head[n] - 16*head[n-1] for n in range(1, LAST+2)]
    right = [target[n] - 16*target[n-1] for n in range(1, LAST+2)]
    differences = [m-r for m, r in zip(target, head)]
    crossings = []
    if check_crossings:
        require(all(c in (0, 1) for c in differences), "crossing magnitude")
        for n, value in enumerate(differences[:LAST+1]):
            if value == 1:
                require(differences[n+1] == 0 and left[n] == 8 and right[n] == -8, "crossing successor")
                crossings.append([n, n+1, left[n], right[n], head[n+1] % 16])
    signed = [a-b for a, b in zip(left, right)]
    require(sum(signed[:LAST]) == 15*sum(differences[1:LAST+1]) + 16*(differences[0]-differences[LAST]),
            "signed crossing-sum identity")
    require(sum(v << (4*(LAST-n)) for n, v in enumerate(signed[:LAST], 1)) ==
            (differences[0] << (4*LAST)) - differences[LAST], "radix-weighted telescoping")
    return {"crossing_pairs": crossings if check_crossings else None,
            "head_runs": runs(left[:LAST]), "target_runs": runs(right[:LAST]),
            "unweighted_signed_sums": [sum(x[:LAST]) for x in (left, right, signed)],
            "row_weighted_signed_sums": [sum(n*v for n, v in enumerate(x[:LAST], 1))
                                        for x in (left, right, signed)],
            "radix_weighted_signed_sums_hex": [hex(sum(v << (4*(LAST-n)) for n, v in enumerate(x[:LAST], 1)))
                                               for x in (left, right, signed)]}, {
        "head_increments": left, "target_increments": right, "target_minus_head": differences}


def compute(stage):
    require(stage == "rows", "unknown stage")
    unit = 16**1060
    a, b = atan_box(5, unit)
    c, d = atan_box(239, unit)
    pl, pu = F(16*a - 4*d, unit), F(16*b - 4*c, unit)
    require((pl * 16**8) // 1 == (pu * 16**8) // 1 == 0x3243F6A88, "Machin prefix fixture")
    yl = 3 + sum(F(8, 16**p) for p in SPIKES)
    yu = yl + F(8, 15*16**1023)
    primes = [p for p in range(2, 4*(LAST+1)+1) if all(p % z for z in range(2, isqrt(p)+1))]
    denominators = []
    head = lift = F(0)
    den = model_den = 1
    entry = 24
    raw, model, machin, own, rows = [], [], [], [], []
    literal_veto, same_round, splice = [], [], []
    checks = 0
    # The finite BBP tail is evaluated independently of Machin at each shift.
    slots = [coefficient(n) for n in range(LAST+34)]
    for n in range(LAST+2):
        power = 16**n
        coeff = slots[n]
        head = 16*head + coeff
        propagated = lift = 16*lift
        if n == entry:
            entry = 3*n//2
            grid = prod(p for p in primes if entry < p <= 3*n)
            require(den % grid == 0, "old lcm contains splice grid")
            lift = F(rounded(power*grid*(yl-pu), power*grid*(yu-pl)), grid)
            denominators.append((lift-propagated).denominator)
            splice.append((n, grid, denominators[-1]))
        modified = head + lift
        den = lcm(den, coeff.denominator)
        model_den = lcm(model_den, (coeff + lift - propagated).denominator)
        require(den == model_den and den % 2, "identical odd coefficient lcm")
        for p in primes:
            if n >= 24 and 3*n < p <= 4*n:
                require(all(v % p for v in denominators), "protected prime incidence")
                checks += n <= LAST
        beta = F(1, 64*(n+1)**2)
        lower, upper = power*pl-head, power*pu-head
        tail = sum(F(slots[n+j], 16**j) for j in range(1, 33))
        tail_hi = tail + F(1, 64*(n+33)**2 * 16**32)
        require(0 < lower <= upper < beta and 0 < tail < tail_hi < beta, "positive literal BBP tail")
        require(lower < tail_hi and tail < upper, "Machin and BBP rational intervals overlap")
        raw.append(nearest(head))
        model.append(nearest(modified))
        machin.append(rounded(power*pl, power*pu))
        own.append(rounded(power*yl, power*yu))
        require(machin[-1] == rounded(head+tail, head+tail_hi), "independent BBP rounding")
        if n >= 24:
            require(model[-1] == (power*yl)//1 == (power*yu)//1 and
                    own[-1]-model[-1] == int(n+1 in SPIKES), "control floor and spike rounding")
        verdict = 0 < power*pl-modified <= power*pu-modified < beta
        require(verdict or power*pl-modified > beta or power*pu-modified <= 0, "ambiguous veto")
        require(verdict == (n < 24), "absolute unadjusted separation")
        if n <= LAST:
            if not verdict:
                literal_veto.append(n)
            if model[-1] == machin[-1]:
                same_round.append(n)
        rows.append([n, str(head), str(modified), str(tail), str(tail_hi),
                     hex(raw[-1]), hex(model[-1]), hex(machin[-1]), hex(own[-1]), verdict])
    literal, literal_detail = diagnostics(raw, machin, True)
    fixed, fixed_detail = diagnostics(model, machin, False)
    # Before the first splice the control head is still the literal head. For
    # the own-origin comparison, use the post-splice rows without that transient.
    control_pairs = []
    for n in range(24, LAST+1):
        if own[n] != model[n]:
            d = model[n+1]-16*model[n]
            g = own[n+1]-16*own[n]
            require(d == 8 and g == -8 and model[n+1] == own[n+1], "own control crossing")
            control_pairs.append([n, n+1, d, g, model[n+1] % 16])
    own_summary, own_detail = diagnostics(model, own, False)
    own_summary["post_splice_crossing_pairs"] = control_pairs
    return {"literal": literal, "control_unadjusted": fixed, "control_own_phase": own_summary,
            "unadjusted_veto_rows": literal_veto, "same_rounded_rows_control_BBP_and_Machin": same_round,
            "splices": splice, "protected_prime_incidences": checks}, {
        "Machin_box": [str(pl), str(pu)], "y8_box": [str(yl), str(yu)], "rows": rows,
        "literal": literal_detail, "control_unadjusted": fixed_detail, "control_own_phase": own_detail}
