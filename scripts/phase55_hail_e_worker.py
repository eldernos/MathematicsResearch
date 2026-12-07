"""Exact bounded searches for the open Euler Padé branches."""

import importlib.util
from math import gcd, lcm
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    "phase55_hail_common", Path(__file__).with_name("phase55_hail_common.py"))
common = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(common)

SOURCE = "notes/phase54/manifests/euler-w2-hail-batch.json"
CHECKER = "phase54_w2_ex_e_sol.py"
LIMIT = 150000
STAGES = ("controls", "ternary-two-anchor", "dyadic-r9-seed", "dyadic-r9-lifts", "dyadic-r7-control")


def order(e, base, p, known):
    e.prime(p)
    e.require((p - 1) % known == 0 and pow(base, known, p) == 1, ("period", base, p))
    n, factor = known, 2
    while factor * factor <= n:
        if n % factor == 0:
            e.require(pow(base, known // factor, p) != 1, ("order factor", p, factor))
            while n % factor == 0:
                n //= factor
        factor += 1
    e.require(n == 1 or pow(base, known // n, p) != 1, ("order factor", p, n))
    return known


def context(e, batch):
    ternary = batch["ternary_followup"]
    dyadic = batch["dyadic"]
    seed = ternary["seed"]
    tcase = (3, seed["coefficient"], *ternary["endpoint_priority_pair"], seed["k"], 1728)
    dcase = (2, 1, 7, -41, *dyadic["index_class"])
    e.require((tcase, ()) in e.TERNARY and dcase == e.SECOND_DYADIC[0], "pinned branch identity")
    return ternary, dyadic, tcase, dcase


def controls(e, batch):
    t, d, tcase, dcase = context(e, batch)
    e.controls()
    seed = t["seed"]
    tstart = e.two_adic_domain(2, 1, 13, 3, 64)
    e.require(tstart == (8, (4,)) and seed["n"] == 4 and
              e.form(1, 13, seed["k"]) == 2 * 3**4, "ternary true seed")
    known = e.small_solutions(7, -41, 1, 2, 1, 25)
    e.require(known == tuple(map(tuple, d["small_positive_solutions_through_k_25"])),
              "dyadic positive controls")
    _, fixed_lifts, _ = e.SECOND_DYADIC
    narrow = e.compose(dcase, (110880, (12,)), fixed_lifts)
    e.require(narrow == (d["exponent_class"][1], (d["exponent_class"][0],)),
              "inherited dyadic exponent class")
    return {"true_ternary_seed": [3, 4, 2], "ternary_index_class": list(tcase[-2:]),
            "ternary_exponent_seed": [tstart[1][0], tstart[0]],
            "dyadic_positive_controls": [list(pair) for pair in known],
            "dyadic_index_class": list(dcase[-2:]), "dyadic_exponent_seed": d["exponent_class"]}


def anchor_model(e, case, record):
    r = record.get("r", record.get("anchor"))
    factors = record.get("prime_support", record.get("signed_anchor_prime_support"))
    rule = e.anchor(case, r, tuple(factors))
    _, kernel, support, primes = rule
    index, period = case[-2:]
    stripped = 1
    small_modulus = 24 if 3 in support else 8
    for p in support:
        e.require((index - r) % p**e.valuation(period, p) != 0, ("unknown valuation", r, p))
        stripped *= p**e.valuation(index - r, p)
    e.require(period % (small_modulus * stripped) == 0 and
              all(gcd(period * stripped, p) == 1 for p in primes), ("anchor CRT domain", r))
    # Compute the fixed sign at a positive representative. All remaining
    # factors depend only on one prime's index residue by reciprocity.
    delta = index + (abs(r) // period + 1) * period - r
    w = delta // stripped
    e.require(delta > 0 and delta % stripped == 0 and gcd(w, small_modulus) == 1,
              ("positive moving denominator", r))
    odd_kernel = kernel
    for p in primes:
        if odd_kernel % p == 0:
            odd_kernel //= p
    even_target_sign = e.jacobi(case[1], w) * e.jacobi(odd_kernel, w)
    e.require(even_target_sign in (-1, 1), ("target sign", r))
    return rule, stripped, w, even_target_sign


def local_sign(e, model, p, residue):
    rule, stripped, w, _ = model
    r, kernel, _, _ = rule
    if residue == r % p:
        return 0
    if kernel % p:
        return 1
    local_unit = (residue - r) * pow(stripped, -1, p) % p
    reciprocity = -1 if p % 4 == w % 4 == 3 else 1
    return reciprocity * e.jacobi(local_unit, p)


def sign_mask(e, model, p, residues):
    mask = 0
    for residue in residues:
        sign = local_sign(e, model, p, residue)
        mask |= 1 if sign == 1 else 2 if sign == -1 else 0
    return mask


def signs(mask):
    return tuple(sign for bit, sign in ((1, 1), (2, -1)) if mask & bit)


def multiply_masks(left, right):
    products = {a * b for a in signs(left) for b in signs(right)}
    return int(1 in products) + 2 * int(-1 in products)


def column(e, case, p, exponents):
    base, coefficient, a, b, index, period = case
    targets = {n: coefficient * pow(base, n, p) % p for n in exponents}
    rows = e.column(a, b, index % 2, p, index, period, set(targets.values()))
    return {n: sorted(set(rows[z])) for n, z in targets.items()}


def concrete_join(e, case, anchors, n, columns):
    relations = [e.anchor_relation(case, model[0], columns, n) for model in anchors]
    common = set(anchors[0][0][-1])
    for model in anchors[1:]:
        common &= set(model[0][-1])
    joined = sorted({tuple(x[p] for p in sorted(common)) for x in relations[0]
                     if e.compatible(relations[1:], x)})
    return [list(row) for row in joined]


def early_witness(e, case, model, k, n):
    """Use the actual positive denominator when k is below the anchor."""
    base, coefficient, a, b, _, _ = case
    rule = model[0]
    r, kernel, support, _ = rule
    value = e.form(a, b, k)
    delta = abs(k - r)
    e.require(delta > 0, ("anchor equals control index", k, r))
    w = delta
    for p in support:
        w //= p**e.valuation(w, p)
    signed = (-1 if (k - r) % 2 else 1) * e.form(a, b, r)
    symbol = e.jacobi(kernel, w)
    e.require(value == coefficient * base**n and (value - signed) % delta == 0 and
              symbol == e.jacobi(value, w), ("literal positive control", k, n, r))
    return {"k": k, "exponent": n, "anchor": r, "positive_unit_denominator": w, "symbol": symbol}


def ternary_join(e, batch):
    t, _, case, _ = context(e, batch)
    a, b = [anchor_model(e, case, item) for item in t["anchors_at_seed"]]
    periods = {p: order(e, 3, p, known) for p, known in
               ((13, 3), (37, 18), (17, 16), (409, 204), (255209, 255208))}
    e.require(a[0][-1] == (13, 37) and b[0][-1] == (13, 17, 409, 255209), "anchor roster")
    old, seed = 8, 4
    large = 255209
    small_period = lcm(old, *(q for p, q in periods.items() if p != large))
    large_period = periods[large]
    e.require(gcd(small_period, large_period) == old and seed % 2 == 0, "factorized exponent join")
    small_exponents = range(seed, small_period, old)
    large_exponents = range(seed, large_period, old)
    e.require(len(small_exponents) + len(large_exponents) <= LIMIT, "ternary lift cap")
    rows = {p: column(e, case, p, range(q)) for p, q in periods.items() if p != large}
    large_rows = column(e, case, large, large_exponents)
    by_mask = [[] for _ in range(4)]
    for n, residues in large_rows.items():
        by_mask[sign_mask(e, b, large, residues)].append(n)

    small_rows = []
    for n in small_exponents:
        local = {p: rows[p][n % periods[p]] for p in rows}
        mask37 = sign_mask(e, a, 37, local[37])
        mask171409 = multiply_masks(sign_mask(e, b, 17, local[17]), sign_mask(e, b, 409, local[409]))
        allowed = {}
        for z in local[13]:
            a13, b13 = local_sign(e, a, 13, z), local_sign(e, b, 13, z)
            if a13 and b13 and a[3] * a13 in signs(mask37):
                needed = {b[3] * b13 * sign for sign in signs(mask171409)}
                if needed:
                    allowed[z] = sorted(needed)
        allowed_masks = [m for m in range(1, 4)
                         if any(set(signs(m)).intersection(needed) for needed in allowed.values())]
        if allowed_masks:
            small_rows.append([n, allowed_masks, [[z, need] for z, need in sorted(allowed.items())]])

    def count_for(record):
        return sum(len(by_mask[mask]) for mask in record[1])

    seed_columns = {p: rows[p][seed % periods[p]] for p in rows}
    seed_columns[large] = large_rows[seed]
    seed_join = concrete_join(e, case, (a, b), seed, seed_columns)
    seed_mask = sign_mask(e, b, large, large_rows[seed])
    seed_tail_in_factored_join = any(n == seed and seed_mask in allowed for n, allowed, _ in small_rows)
    e.require(all(3 in zs for zs in seed_columns.values()) and
              bool(seed_join) == seed_tail_in_factored_join, "ternary seed calibration")
    early = [early_witness(e, case, model, case[-2], seed) for model in (a, b)]
    e.require(0 < case[-2] < a[0][0] < case[-2] + case[-1], "sole pre-anchor index")
    # Compare the factored signs with the literal product relation on complete
    # columns for one compatible exponent in each nonempty large sign group.
    checks = []
    for mask, classes in enumerate(by_mask):
        if not classes:
            continue
        n = e.crt(seed, small_period, classes[0], large_period // old)
        test = {p: rows[p][n % periods[p]] for p in rows}
        test[large] = large_rows[n % large_period]
        actual = concrete_join(e, case, (a, b), n, test)
        allowed = next((record[2] for record in small_rows if record[0] == seed), [])
        expected = [z for z, needed in allowed if set(signs(mask)).intersection(needed)]
        e.require(actual == [[z] for z in expected], ("direct ternary join", mask, n))
        checks.append([n, actual])
    return {
        "index_class": list(case[-2:]), "tail_minimum_index": case[-2] + case[-1],
        "input_exponent_class": [seed, old],
        "prime_orders": [[p, q] for p, q in periods.items()],
        "anchor_rules": [{"r": m[0][0], "signed_kernel": m[0][1], "primes": list(m[0][-1]),
                          "stripped": m[1], "positive_unit_representative": m[2],
                          "target_sign": m[3]} for m in (a, b)],
        "small_period": small_period, "large_period": large_period,
        "joint_period": lcm(small_period, large_period),
        "classes_covered": len(small_exponents) * len(large_exponents),
        "survivor_count": sum(map(count_for, small_rows)),
        "local_exponent_visits": len(small_exponents) + len(large_exponents),
        "large_exponents_by_sign_mask": by_mask, "small_survivor_rows": small_rows,
        "seed_columns": [[p, zs] for p, zs in sorted(seed_columns.items())],
        "tail_seed_shared_residues": seed_join, "literal_join_checks": checks,
        "preserved_pre_anchor_witness": early,
    }


def dyadic_seed(e, batch):
    _, d, _, case = context(e, batch)
    target, prior = d["exponent_class"]
    item = d["priority"][0]
    model = anchor_model(e, case, item)
    p = item["prime"]
    p_order = order(e, 2, p, item["order_of_2"])
    e.require(p_order // gcd(p_order, prior) == 173 * 42853 and target % 2 == 0,
              "dyadic lift factors")
    columns = {q: column(e, case, q, [target])[target] for q in model[0][-1]}
    assignments = e.anchor_relation(case, model[0], columns, target)
    e.require(all(4 % q in residues for q, residues in columns.items()), "positive dyadic seed projection")
    early = [early_witness(e, case, model, k, n)
             for k, n in d["small_positive_solutions_through_k_25"]]
    return {
        "anchor": model[0][0], "signed_kernel": model[0][1], "prime": p, "order": p_order,
        "prime_index_period": 2 * p, "positive_unit_representative": model[2],
        "index_class": list(case[-2:]), "input_exponent_class": [target, prior],
        "projection_exponent_class": [target, lcm(prior, p_order, 172)],
        "column_target": pow(2, target, p),
        "columns": [[q, zs] for q, zs in sorted(columns.items())],
        "late_seed_assignments": [sorted([q, z] for q, z in x.items()) for x in assignments],
        "late_seed_survives": bool(assignments), "preserved_pre_anchor_witnesses": early,
    }


def dyadic_lifts(e, batch, slices):
    _, d, _, case = context(e, batch)
    target, prior = d["exponent_class"]
    item = d["priority"][0]
    model = anchor_model(e, case, item)
    p = item["prime"]
    factor, span = item["new_exponent_lift_factors"]
    p_order = order(e, 2, p, item["order_of_2"])
    small_order = order(e, 2, 173, 172)
    small_factor = small_order // gcd(prior, small_order)
    e.require(model[0][-1] == (3, 173, p) and p_order // gcd(prior, p_order) == factor * span
              and gcd(small_factor, factor * span) == 1 and prior % 2 == target % 2 == 0,
              "dyadic CRT exponent factors")
    visited = len(slices) * span
    e.require(visited + small_factor <= LIMIT, "dyadic lift cap")
    multipliers = sorted(z + factor * t for z in slices for t in range(span))
    small = column(e, case, 173, [target + prior * t for t in range(small_factor)])
    fixed = column(e, case, 3, [target])[target]
    fixed_mask = sign_mask(e, model, 3, fixed)
    small_by_sign = [[], [], [], []]
    for t in range(small_factor):
        mask = multiply_masks(fixed_mask, sign_mask(e, model, 173, small[target + prior * t]))
        small_by_sign[mask].append(t)
    large = column(e, case, p, [target + prior * t for t in multipliers])
    large_by_sign = [[], [], [], []]
    for t in multipliers:
        large_by_sign[sign_mask(e, model, p, large[target + prior * t])].append(t)
    combinations = [[x, y] for x in range(1, 4) for y in range(1, 4)
                    if model[3] in signs(multiply_masks(x, y))]
    return {
        "index_class": list(case[-2:]), "input_exponent_class": [target, prior],
        "slice_modulus": factor, "covered_slices": slices,
        "unvisited_slices": [z for z in range(factor) if z not in slices],
        "large_multiplier_modulus": factor * span, "small_multiplier_modulus": small_factor,
        "joint_period": prior * factor * span * small_factor,
        "large_multiplier_by_sign_mask": large_by_sign, "small_multiplier_by_sign_mask": small_by_sign,
        "allowed_sign_mask_pairs": combinations,
        "local_exponent_visits": visited + small_factor, "joint_classes_covered": visited * small_factor,
        "survivor_count": sum(len(large_by_sign[x]) * len(small_by_sign[y]) for x, y in combinations),
    }


def dyadic_r7(e, batch, seed):
    if not seed["late_seed_survives"]:
        return {"status": "deferred", "reason": "r9 already excludes its seed class"}
    _, d, _, case = context(e, batch)
    item = d["priority"][1]
    p, (target, period) = item["prime"], d["already_excluded_exponent_class"]
    e.require(item["anchor"] == 7 and pow(2, period, p * p) == 1, "r7 square period")
    _, _, old_stage = e.SECOND_DYADIC
    e.require(old_stage[:3] == (period, (target,), period), "r7 inherited stage")
    rows = e.square_column(7, -41, 0, p, case[-2], case[-1], {pow(2, target, p * p)})
    indices = sorted(rows[pow(2, target, p * p)])
    e.require(indices == item["square_projection_at_seed"], "r7 square projection")
    rule = e.anchor(case, 7, (2, p))
    joined = e.anchor_relation(case, rule, {p: indices}, target)
    e.require(not joined, "r7 seed exclusion")
    return {"status": "replayed", "anchor": 7, "prime": p, "exponent_class": [target, period],
            "prime_square_projection": indices, "late_seed_survives": False}


def evaluate(e, batch, stage, plan, previous):
    if stage == "controls":
        result = controls(e, batch)
    elif stage == "ternary-two-anchor":
        result = ternary_join(e, batch)
    elif stage == "dyadic-r9-seed":
        result = dyadic_seed(e, batch)
    elif stage == "dyadic-r9-lifts":
        result = dyadic_lifts(e, batch, plan["dyadic_slices"])
    elif stage == "dyadic-r7-control":
        result = dyadic_r7(e, batch, previous[2]["result"])
    else:
        raise ValueError(f"unexpected stage: {stage}")
    return {"stage": stage, "result": result}


def validated_plan(plan):
    slices = plan["dyadic_slices"]
    if not (type(slices) is list and len(slices) in (1, 2, 3) and slices[0] == 0 and
            all(type(x) is int and 0 <= x < 173 for x in slices) and slices == sorted(set(slices))):
        raise ValueError("invalid bounded dyadic slices")
    return plan


def summary(record):
    ignored = {"large_exponents_by_sign_mask", "small_survivor_rows",
               "large_multiplier_by_sign_mask", "small_multiplier_by_sign_mask"}
    return {"stage": record["stage"], **{key: value for key, value in record["result"].items()
                                        if key not in ignored}}


def main():
    args = common.commands(__doc__, "controls")
    cp = common.load(args.checkout, "arithmetic_engine/phase54_checkpoints.py")
    if args.command in ("status", "snapshot", "export"):
        print(cp.encode(common.checkpoint_command(cp, args)))
        return
    e = common.checker(args.checkout, CHECKER)
    source = args.checkout / SOURCE
    batch = common.read_json(source)
    if args.command == "controls":
        print(cp.encode(controls(e, batch)))
    elif args.command == "replay":
        packet = common.read_json(args.packet)
        plan = validated_plan(packet["run"]["plan"])
        records = packet["stages"]
        e.require(0 < len(records) <= len(STAGES), "invalid Euler cursor")
        e.require(packet["run"]["cursor"] == len(records), "Euler cursor mismatch")
        for stage, record in zip(STAGES, records):
            rebuilt = evaluate(e, batch, stage, plan, records)
            e.require(rebuilt == record, ("Euler replay differs", stage))
            print(cp.encode(summary(rebuilt)), flush=True)
    else:
        info = common.metadata(cp, args, "P55-E-OpenBranches", source, e.__file__, __file__)
        plan = validated_plan(info["plan"])
        batches = len(STAGES) if args.batches is None else args.batches
        cp.run(args.job, info, STAGES, batches,
               lambda stage, db: evaluate(e, batch, stage, plan, cp.records(db)), summary, 48)


if __name__ == "__main__":
    main()
