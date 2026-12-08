"""Exact dyadic Padé closure and complete signed-product audit through 351."""

import ast
import json
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from math import gcd, lcm


M = 110880
PRIMES_321 = (149, 223, 593, 1481, 1777)
OLDER = (-305, 311, -313, 319, -321, 327, 335, 343)
FRONTIER = (-329, -337, -345, 351)
EXTENSIONS = {
    (5, -69, 1): (-3, (2, 19), 1, ()),
    (15, 23, 0): (3, (2, 613), 17, (103, 137, 239, 409, 613, 919)),
    (23, 15, 0): (2, (2, 11), 1, ()),
    (69, 5, 0): (1, (2, 37), 1, ()),
    (69, -5, 1): (3, (2, 19), 1, ()),
    (13, -27, 0): (3, (2, 367), 61, (367, 733, 977, 1709, 1831, 2441, 4027, 4271, 5857, 6833, 7321)),
    (27, -13, 0): (3, (2, 11, 83), 41, (83, 739, 821, 1231, 1723, 2297, 2707)),
}
PHASE54 = "scripts/phase54_w1_e_astra.py"
MOVING = "scripts/phase54_w2_ex_e_sol.py"
EXCHANGE = "scripts/phase55_w2_ex_e_astra.py"
SIGNED_WAVE1 = "scripts/phase55_w1_e_sol.py"
W2 = "scripts/phase55_hail_e_w2.py"
BATCH = "notes/phase54/manifests/euler-w2-hail-batch.json"
W1_PACKET = "notes/phase55/manifests/euler-open-branches-final.json"
W2_PACKET = "notes/phase55/manifests/w2-euler-results.json"
INPUTS = (PHASE54, MOVING, EXCHANGE, SIGNED_WAVE1, W2, "scripts/phase55_hail_e_worker.py",
          "scripts/phase55_hail_common.py", BATCH, W1_PACKET, W2_PACKET)


def stages(require, plan):
    require(plan == {"job": "P56-W1-D", "base_exponent_period": M, "signed_magnitude_cap": 351,
                     "fixed_prime_exclusive_cap": 1200, "anchor_prime_cap": 8000,
                     "inherited_anchor_prime_cap": 59308553}, "Euler plan")
    return ["seed", "moving-321", "orthogonal-321", "signed-through-351", "inherited"]


def roots(require, exchange, row, modulus, period):
    a, b, parity = row
    entries, finish = exchange.states(modulus, 2 * modulus)
    require(finish == entries[0] and 4 * (2 * modulus) % modulus == 0, "complete dyadic state cycle")
    hits = {k for k in range(parity, 2 * modulus, 2)
            if (a * entries[k][0] + b * entries[k][1]) % modulus == 0}
    reps = sorted({k % period for k in hits})
    require(2 * modulus % period == 0 and hits == {k for r in reps for k in range(r, 2 * modulus, period)},
            ("periodic root classes", row, modulus, period))
    return reps


def fixed(require, e, row, seed, factor, primes):
    a, b, parity = row
    e.prime(factor)
    live = list(range(factor))
    steps = []
    for p in primes:
        e.prime(p)
        require(pow(2, M, p) != 1 and pow(2, M * factor, p) == 1, ("exact multiplier period", p))
        targets = {pow(2, seed + M * i, p): i for i in live}
        require(len(targets) == len(live), ("distinct targets", p))
        col = e.column(a, b, parity, p, parity, 2, targets)
        live = sorted(targets[z] for z, hits in col.items() if hits)
        steps.append([p, live])
    return live, steps


def seed_321(require, e, exchange):
    require([e.denominator(k) for k in (1, 2, 3)] == [1, 7, 71], "Padé indexing")
    require(e.form(3, 107, 2) == 1 << 7 and e.form(3, 107, 4) == 10600, "early solution and cutoff")
    require(roots(require, exchange, (3, 107, 0), 256, 64) == [34], "complete late index domain")
    return {"early_solution": {"k": 2, "N": 7, "dyadic_shift_n": 6, "value": 128},
            "late_N_at_least": 8, "late_k_class": [34, 64], "F_4": 10600}


def moving_321(require, e):
    case = (2, 1, 3, 107, 34, 64)
    rule = e.anchor(case, 3, (2, 13, 37))
    require(rule == (3, -962, (2,), (13, 37)) and all(pow(2, M, p) == 1 for p in (13, 37)),
            "anchor 3 factorization and complete base exponent period")
    cols = {p: sorted(e.column(3, 107, 0, p, 34, 64, {128 % p})[128 % p]) for p in (13, 37)}
    rows = e.anchor_relation(case, rule, cols, 7)
    require(cols == {13: [2, 6], 37: [2, 6, 18, 29, 33]} and list(rows) == [{13: 2, 37: 18}, {13: 6, 37: 18}],
            "literal positive CRT Jacobi join")
    live, steps = fixed(require, e, (3, 107, 0), 7, 37, PRIMES_321)
    require(live == [0] and pow(2, M * 37, 37 * 37) == 1, "full lifted exponent domain")
    square = sorted(e.column(3, 107, 0, 37 * 37, 34, 64, {128})[128])
    require(2 in square and all(k % 37 != 18 for k in square), "prime-square exclusion and early local control")
    return {"signed_anchor": -962, "prime_columns": [[p, cols[p]] for p in cols],
            "jacobi_join": [[row[13], row[37]] for row in rows], "fixed_lifts": steps,
            "exponent_period": M * 37, "exponent_lifts_covered": 37,
            "square_column": square, "remaining_late_classes": []}


def reverse_cycle(require, q):
    """Walk a complete even-index column backwards using inverse transfers."""
    d, previous = 1, -1 % q
    for k in range(2 * q - 1, -1, -1):
        d, previous = previous, (d - (4 * k + 2) * previous) % q
        if k % 2 == 0:
            yield k, (3 * d + 107 * previous) % q
    require((d, previous) == (1, -1 % q), ("inverse index cycle", q))


def orthogonal_321(require):
    # Carry out the square and reciprocity projections first, then fixed tests in reverse.
    squares13 = {j * j % 13 for j in range(1, 13)}
    squares37 = {j * j % 37 for j in range(1, 37)}
    residues13 = [k % 13 for k, z in reverse_cycle(require, 13) if z == 128 % 13]
    require({(k - 3) % 13 for k in residues13} <= squares13 and len(residues13) == 2,
            "orthogonal positive characters at 13")
    modulus = 37 * 37
    all_lifts = range(37)
    targets = {pow(2, 7 + M * i, modulus): i for i in all_lifts}
    require(len(targets) == 37 and pow(2, M * 37, modulus) == 1, "orthogonal square period")
    square_hits = {targets[z] for k, z in reverse_cycle(require, modulus)
                   if z in targets and (k - 3) % 37 not in squares37 | {0}}
    require(0 not in square_hits and 0 < len(square_hits) < 37, "orthogonal seed near miss")
    fixed_images = [(p, {z for _, z in reverse_cycle(require, p)}) for p in reversed(PRIMES_321)]
    require(all(pow(2, M * 37, p) == 1 for p, _ in fixed_images), "orthogonal fixed periods")
    live = [i for i in sorted(square_hits) if all(pow(2, 7 + M * i, p) in image for p, image in fixed_images)]
    require(live == [], "orthogonal full lift exclusion")
    return {"exponent_lifts_covered": len(all_lifts), "square_and_character_lifts": sorted(square_hits),
            "fixed_primes_reverse_order": [p for p, _ in fixed_images], "remaining_late_classes": live}


def extension(require, e, exchange, row, seeds):
    r, support, factor, primes = EXTENSIONS[row]
    a, b, parity = row
    period = 4096 if parity else 16384
    index_reps = roots(require, exchange, row, 65536, period)
    require(index_reps and all((root - r) % period for root in index_reps), "anchor index precision")
    exponent_period = M * factor
    require(lcm(M, *(e.order_of_unit(2, p) for p in support if p != 2)) == exponent_period,
            "full extension anchor exponent period")
    projections = []
    for seed in seeds:
        live, steps = fixed(require, e, row, seed, factor, primes) if primes else ([0], [])
        require(live == [0], ("extension fixed seed class", row, seed))
        for root in index_reps:
            case = (2, 1, a, b, root, period)
            rule = e.anchor(case, r, support)
            targets = {p: pow(2, seed, p) for p in rule[-1]}
            columns = {p: sorted(e.column(a, b, parity, p, root, period, {z})[z]) for p, z in targets.items()}
            require(not e.anchor_relation(case, rule, columns, seed), ("extension anchor", row, seed, root))
            projections.append({"index": root, "N": seed, "columns": [[p, col] for p, col in columns.items()],
                                "fixed_lifts": steps})
    require(r < 8 and a * (4 * 8 - 2) + b > 0 and
            (a * (4 * 8 - 2) + b) * e.denominator(7) > 65536, ("small-index cutoff", row))
    seeds_at_small_indices = [[k, n] for k, n in e.small_solutions(a, b, 1, 2, 1, 7) if k % 2 == parity]
    return {"anchor": r, "signed_anchor": (-1 if (parity - r) % 2 else 1) * e.form(a, b, r),
            "support": list(support), "index_period": period, "exponent_period": exponent_period,
            "index_projections": projections, "early_positive_solutions": seeds_at_small_indices}


def signed_roster(require, load, checkout, e, exchange):
    prior = load(checkout.joinpath(PHASE54))
    wave1 = load(checkout.joinpath(SIGNED_WAVE1))
    old_leaves = prior.expected_roster(289)
    complete = []
    for magnitude, sign in product(range(1, 352, 2), (-1, 1)):
        signed = sign * magnitude
        rows = list(exchange.rows(signed, 1, 2))
        direct = [(a, sign * (2 * parity - 1) * (magnitude // a), parity)
                  for a in range(1, magnitude + 1, 2) if magnitude % a == 0 and gcd(a, magnitude // a) == 1
                  for parity in (0, 1) if signed % 8 == 7
                  and (a - sign * (2 * parity - 1) * (magnitude // a) if parity == 0
                       else a + sign * (2 * parity - 1) * (magnitude // a)) % (8 if parity == 0 else 64) == 0]
        require(rows == direct and bool(rows) == (signed % 8 == 7), ("full signed factor roster", signed))
        complete.append([signed, [list(row) for row in rows]])
        if 9 <= magnitude <= 289:
            require(all((a, b, leaf) in old_leaves for a, b, parity in rows
                        for leaf in ((1, 3) if parity else (0,))), ("inherited phase 54 roster", signed))
        if signed in (295, -297, 303):
            require(rows == list(wave1.coefficient_rows(signed, True)), ("inherited wave I roster", signed))
    old_count = sum(1 + parity for signed, rows in complete if 9 <= abs(signed) <= 289 for _, _, parity in rows)
    require(old_count == len(old_leaves) == 272, "complete inherited Phase 54 coverage")
    late = []
    primes = [p for p in range(3, 1200, 2) if exchange.prime(p)]
    used_extensions = set()
    for signed in (*OLDER, *FRONTIER):
        for row in exchange.rows(signed, 1, 2):
            alive, used = exchange.fixed_cover(2, 1, row, M, primes)
            result = {"signed": signed, "row": list(row), "fixed_primes": used, "fixed_exponents": list(alive)}
            if signed == -321 and row == (3, 107, 0):
                require(list(alive) == [7], "inherited -321 exponent class")
                result["proof_stage"] = "moving-321"
            elif alive:
                require(row in EXTENSIONS and signed in FRONTIER, ("unexpected surviving signed row", signed, row))
                result["closure"] = extension(require, e, exchange, row, alive)
                used_extensions.add(row)
            late.append(result)
    require(used_extensions == set(EXTENSIONS), "every specified extension used")
    require({s for s, rows in complete if rows and abs(s) > 289} == set((*OLDER, *FRONTIER, 295, -297, 303)),
            "no skipped signed lattice product")
    up = next(p for p in range(353, 361, 2) if -p % 8 == 7)
    down = next(p for p in range(353, 361, 2) if p % 8 == 7)
    require((up, down) == (353, 359) and 4 * 287 > down, "next signed products and even cancellation")
    return {"signed_products_checked": len(complete), "complete_roster": complete,
            "phase54_leaf_count": old_count, "fixed_and_moving_rows": late,
            "lower_bounds": {"absolute": [min(up, down), 2], "round_up": [up, 2], "round_down": [down, 2]}}


def inherited(require, load, checkout, e):
    p54 = load(checkout.joinpath(PHASE54))
    p54.audit_source()
    leaves, stages_checked = p54.replay()
    e.audit(ast.parse(checkout.joinpath(MOVING).read_bytes()))
    # Replay the first dyadic closure and the parity-complete earlier signed extension.
    case, proof = e.DYADIC[0]
    require(case[2:4] == (31, -9) and e.compose(case, (M, (5,)), proof) == (10549234080, ()),
            "inherited +279 moving cover")
    wave1 = load(checkout.joinpath(SIGNED_WAVE1))
    wave1.audit()
    with redirect_stdout(StringIO()) as output:
        wave1.check_modular_rows()
    require("+295, -297 and +303" in output.getvalue(), "inherited signed rows")

    # Recompute only the dyadic portion of the sealed Wave II packet.
    w2 = load(checkout.joinpath(W2))
    batch, prior, packet = (json.loads(checkout.joinpath(path).read_bytes()) for path in (BATCH, W1_PACKET, W2_PACKET))
    _, d, _, case = w2.w.context(e, batch)
    target, period = d["exponent_class"]
    seeds = e.compose(case, (M, (12,)), e.SECOND_DYADIC[1])
    require((target, period) == (12, 591988320) and seeds == (period, (target,)),
            "inherited bridge from the full Phase 54 +287 class")
    sets = {}
    fixed_stages = 0
    for entry in packet["stages"]:
        kind, *details = entry["stage"]
        if kind == "dyadic-fixed":
            factor, p = details
            result = w2.dyadic_fixed(e, case, target, period, factor, p, sets.get(factor, range(factor)))
            require(result == entry["result"], ("inherited +287 fixed column", p))
            sets[factor] = result["remaining"]
            fixed_stages += 1
        if kind == "dyadic-r9":
            require(set(sets) == set(w2.DYADIC_FACTORS), "inherited full +287 projections")
            result = w2.dyadic_r9(e, batch, prior, sets)
            require(result == entry["result"] and result["remaining"] == [], "inherited +287 anchor 9 closure")
            return {"phase54_roster": leaves, "phase54_sieve_stages": stages_checked,
                    "closed_279": True, "replayed_wave1_signed": [295, -297, 303],
                    "fixed_stages_287": fixed_stages, "remaining_late_287": result["remaining"]}
    raise ValueError("missing inherited dyadic anchor stage")


def evaluate(require, load, checkout, stage):
    e = load(checkout.joinpath(MOVING))
    if stage == "moving-321":
        return moving_321(require, e)
    if stage == "orthogonal-321":
        return orthogonal_321(require)
    if stage == "inherited":
        return inherited(require, load, checkout, e)
    exchange = load(checkout.joinpath(EXCHANGE))
    exchange.audit()
    if stage == "seed":
        return seed_321(require, e, exchange)
    require(stage == "signed-through-351", stage)
    return signed_roster(require, load, checkout, e, exchange)


def summarize(record):
    result = record["result"]
    if record["stage"] == "signed-through-351":
        result = {key: result[key] for key in ("signed_products_checked", "phase54_leaf_count", "lower_bounds")}
    return {"stage": record["stage"], **result}
