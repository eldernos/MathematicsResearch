"""Checkpoint and replay complete finite Euler branch joins on Hail."""

import ast
import importlib.util
from contextlib import redirect_stdout
from io import StringIO
from itertools import islice
from math import gcd, lcm, prod
from pathlib import Path


def sibling(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


w = sibling("phase55_hail_e_worker")
common = w.common
LIMIT = 150000
TERNARY_PERIOD = 78093648
TERNARY_PRIMES = (19, 47, 103, 137, 139, 229, 277, 293, 307, 439, 457, 647, 761,
                  829, 877, 1289, 1597, 1657, 1753, 2347, 3359, 4969, 9929, 10513, 20149, 24967)
TERNARY_ANCHORS = ((-1, (2, 7)), (1, (2, 7)), (2, (2, 5)))
DYADIC_FACTORS = (43, 173, 42853)


def stages(e, plan):
    chunk = plan["ternary_slice"]
    e.require(type(chunk) is int and 1 <= chunk <= LIMIT, "ternary slice cap")
    e.require(set(plan["dyadic_primes"]) == set(map(str, DYADIC_FACTORS)), "dyadic factor plan")
    prime_stages = []
    for factor in DYADIC_FACTORS:
        primes = plan["dyadic_primes"][str(factor)]
        e.require(primes and primes == sorted(set(primes)) and
                  all(type(p) is int and 3 <= p <= 52000000 for p in primes), "bounded prime roster")
        prime_stages.extend(["dyadic-fixed", factor, p] for p in primes)
    return ([['controls']] + [["ternary", start, min(start + chunk, 307122)]
                              for start in range(0, 307122, chunk)] +
            prime_stages + [["dyadic-r9"], ["dyadic-r7"], ["result"]])


def ternary_context(e, batch, inherited):
    t, _, old_case, _ = w.context(e, batch)
    rebuilt = w.ternary_join(e, batch)
    e.require(rebuilt == inherited and rebuilt["joint_period"] == TERNARY_PERIOD and
              rebuilt["survivor_count"] == 307122, "Wave I ternary join")
    leaves = sorted(case[-2] for case, records in e.TERNARY if case[:4] == old_case[:4] and not records)
    e.require(leaves == [3, 435, 867, 1299], "all inherited positive-13 leaves")
    positive_thirteen = [case for case, records in e.TERNARY if not records and case[1] == 2 and
                         (1 if case[-2] % 2 else -1) * case[2] * case[3] == 13]
    e.require(len(positive_thirteen) == len(leaves) and all(case[:4] == old_case[:4] and
              case[-1] == 1728 for case in positive_thirteen), "all surviving +13 rows")
    roots = e.root_classes(1, 13, 6)
    e.require(roots == (651,), "ternary root at precision 729")
    indices = [e.crt(i % 64, 64, roots[0], 729) for i in leaves]
    cases = [(*old_case[:4], i, 64 * 729) for i in indices]
    e.require(all(e.two_adic_domain(2, 1, 13, i, 64) == (8, (4,)) for i in indices),
              "all four two-adic exponent projections")
    e.require(e.small_solutions(1, 13, 2, 3, 1, 4) == ((3, 4),) and e.form(1, 13, 4) > 162,
              "only positive solution in the n < 6 domain by monotonicity")
    late = t["anchors_at_seed"] + [{"r": r, "prime_support": ps} for r, ps in TERNARY_ANCHORS]

    def signature(case):
        models = [w.anchor_model(e, case, record) for record in late]
        return [(model[0], model[1], model[2] % 4, model[3]) for model in models]

    # The modulus is 2^6*3^6 and every moving prime is coprime to it.
    # The only representative-dependent reciprocity input in a local sign
    # is the stripped positive denominator mod 4. The fixed sign is explicit.
    e.require(all(signature(case) == signature(old_case) for case in cases),
              "anchor equivalence on all four lifted leaves")
    controls = [w.early_witness(e, old_case, w.anchor_model(e, old_case, record), 3, 4)
                for record in late]
    return cases, controls


def ternary_sieve(e, case, inherited, start, stop):
    small, large = inherited["small_period"], inherited["large_period"]
    by_mask = inherited["large_exponents_by_sign_mask"]
    e.require(gcd(small, large) == 8 and gcd(small, large // 8) == 1, "ternary CRT factors")
    classes = (e.crt(n, small, t, large // 8) for n, masks, _ in inherited["small_survivor_rows"]
               for mask in masks for t in by_mask[mask])
    current = list(islice(classes, start, stop))
    e.require(len(set(current)) == len(current) == stop - start <= LIMIT, "ternary slice coverage")
    scans = []
    for r, support in TERNARY_ANCHORS:
        model = w.anchor_model(e, case, {"r": r, "prime_support": support})
        p, = model[0][-1]
        order = e.order_of_unit(3, p)
        e.require(TERNARY_PERIOD % order == 0 and order % 2 == 0, "moving ternary period")
        columns = w.column(e, case, p, range(order))
        allowed = [n for n in range(order) if w.concrete_join(e, case, [model], n, {p: columns[n]})]
        # The joined row is unary. Join the overlapping p=7 anchor rows on
        # the same index residue before doing the exponent projection.
        if r == 1:
            other = w.anchor_model(e, case, {"r": -1, "prime_support": (2, 7)})
            allowed = [n for n in allowed if w.concrete_join(e, case, [other, model], n,
                                                            {p: columns[n]})]
        accepted = set(allowed)
        current = [n for n in current if n % order in accepted]
        scans.append(["anchor", r, order, len(current)])
    for p in TERNARY_PRIMES:
        e.prime(p)
        order = e.order_of_unit(3, p)
        e.require(TERNARY_PERIOD % order == 0 and gcd(p, case[-1]) == 1, "fixed ternary period")
        image = e.column(1, 13, 1, p, *case[-2:])
        exponents = {n % order for n in current}
        allowed = {n for n in exponents if image[2 * pow(3, n, p) % p]}
        current = [n for n in current if n % order in allowed]
        scans.append(["prime", p, order, len(current)])
    return {"slice": [start, stop], "input_count": stop - start, "filters": scans,
            "remaining": sorted(current)}


def dyadic_fixed(e, case, target, prior, factor, p, before):
    e.prime(factor)
    e.prime(p)
    e.require(gcd(p, case[-1]) == 1 and 0 < len(before) <= LIMIT and
              pow(2, prior, p) != 1 and pow(2, prior * factor, p) == 1,
              "exact prime multiplier period and lift cap")
    targets = {pow(2, target + prior * i, p): i for i in before}
    e.require(len(targets) == len(before), "distinct exponent lift targets")
    # Seed recurrence is an invariant for all fixed primes. A fixed prime
    # sieve should only narrow the large-index candidates to that seed class.
    e.require(targets.get(pow(2, target, p)) == 0 and e.form(7, -41, 4) == pow(2, target),
              "dyadic fixed seed target")
    image = e.column(7, -41, 0, p, *case[-2:])
    surviving = sorted(i for z, i in targets.items() if image[z])
    e.require(surviving and surviving[0] == 0, "dyadic fixed seed preserved")
    return {"prime": p, "multiplier_factor": factor, "input_count": len(before),
            "remaining": surviving}


def dyadic_r9(e, batch, inherited, residue_sets):
    _, d, _, case = w.context(e, batch)
    target, prior = d["exponent_class"]
    rule = d["priority"][0]
    model = w.anchor_model(e, case, rule)
    orders = [(p, w.order(e, 2, p, n)) for p, n in ((3, 2), (173, 172),
                                                    (59308553, rule["order_of_2"]))]
    joint = prod(DYADIC_FACTORS)
    e.require(lcm(prior, *(order for _, order in orders)) == prior * joint and
              tuple(p for p, _ in orders) == model[0][-1], "complete r9 exponent domain")
    small_factor, prefix, span = DYADIC_FACTORS
    lifts = [e.crt(e.crt(a, small_factor, b, prefix), small_factor * prefix, c, span)
             for a in residue_sets[small_factor] for b in residue_sets[prefix] for c in residue_sets[span]]
    e.require(len(set(lifts)) == len(lifts) <= LIMIT, "r9 CRT lift cap")
    exponents = [target + prior * i for i in sorted(lifts)]
    columns = {p: w.column(e, case, p, exponents) for p, _ in orders}
    original = inherited["stages"][3]["result"]
    e.require(original["joint_period"] == prior * joint and original["input_exponent_class"] == [target, prior],
              "Wave I r9 period")
    old_large = {i: m for m, items in enumerate(original["large_multiplier_by_sign_mask"]) for i in items}
    old_small = {i: m for m, items in enumerate(original["small_multiplier_by_sign_mask"]) for i in items}
    checks = []
    for n in exponents:
        i = (n - target) // prior
        residues = {p: columns[p][n] for p, _ in orders}
        literal = e.anchor_relation(case, model[0], residues, n)
        if i % prefix in original["covered_slices"]:
            large_mask = old_large[i % (prefix * span)]
            small_mask = old_small[i % small_factor]
            signs = [w.sign_mask(e, model, p, residues[p]) for p, _ in orders]
            e.require(large_mask == signs[2] and small_mask == w.multiply_masks(*signs[:2]) and
                      bool(literal) == ([large_mask, small_mask] in original["allowed_sign_mask_pairs"]),
                      "r9 fresh columns versus Wave I lifted masks")
        checks.append({"N": n, "multiplier": i, "columns": [[p, residues[p]] for p, _ in orders],
                       "admissible_index_rows": [sorted([p, z] for p, z in row.items()) for row in literal]})
    positive = [w.early_witness(e, case, model, k, n) for k, n in
                d["small_positive_solutions_through_k_25"]]
    return {"lift_period": joint, "exponent_period": prior * joint,
            "seed_witnesses": positive, "projected": checks,
            "remaining": [row["multiplier"] for row in checks if row["admissible_index_rows"]]}


def dyadic_r7(e, batch):
    _, d, _, case = w.context(e, batch)
    target, prior = d["exponent_class"]
    item = d["priority"][1]
    p, r = item["prime"], item["anchor"]
    model = w.anchor_model(e, case, {"r": r, "prime_support": (2, p)})
    e.prime(p)
    modulus = p * p
    value, previous = 1, modulus - 1
    z0 = pow(2, target, p)
    samples = {}
    for block in range(3):
        start = 2 * p * block
        for k in range(start, start + 2 * p, 2):
            z = (7 * value - 41 * previous) % modulus
            if z % p == z0:
                samples.setdefault(k - start, []).append(z)
            middle = ((4 * k + 2) * value + previous) % modulus
            value, previous = ((4 * k + 6) * middle + value) % modulus, middle
        e.require((value % p, previous % p) == (1, p - 1), "r7 exact prime cycle")
    e.require(sorted(samples) == [4, 76822], "full prime projection at r7")
    retained = [k for k in samples if e.anchor_relation(case, model[0], {p: (k,)}, target)]
    e.require(retained == [76822], "r7 anchor character")
    x, y, z = [(u - z0) // p for u in samples[retained[0]]]
    a = (z - 2 * y + x) * pow(2, -1, p) % p
    b = (y - x - a) % p
    unit = pow(2, prior, modulus)
    e.require(unit % p == 1 and pow(2, target) == z0, "r7 exponent square lift")
    slope = z0 * ((unit - 1) // p) % p
    c0, c1 = (b * b - 4 * a * x) % p, (4 * a * slope) % p
    e.require((a, b, x, slope, c0, c1) == (16384, 18010534, 18811888, 10050265, 2185356, 24852796)
              and [e.jacobi(c0 + c1 * i, p) for i in range(3)] == [-1, -1, 1], "Wave I discriminant")
    return {"anchor": r, "prime": p, "prime_projection": sorted(samples), "index_projection": retained,
            "square_samples": [[k, v] for k, v in sorted(samples.items())],
            "index_lift": [a, b, x], "exponent_slope": slope, "discriminant": [c0, c1],
            "excluded_count": (p - 1) // 2, "remaining_count": (p + 1) // 2,
            "seed_witnesses": [w.early_witness(e, case, model, k, n) for k, n in
                               d["small_positive_solutions_through_k_25"]]}


def summarize(stage, result):
    if stage[0] in ("ternary", "dyadic-fixed", "dyadic-r9"):
        return {"stage": stage, "remaining_count": len(result["remaining"]),
                **{k: result[k] for k in ("slice", "input_count", "prime") if k in result}}
    return {"stage": stage, **result}


def evaluate(e, batch, prior, stages_list, stage, records):
    kind = stage[0]
    if kind == "controls":
        cases, witnesses = ternary_context(e, batch, prior["stages"][1]["result"])
        result = {**w.controls(e, batch), "ternary_lifted_indices": [list(case[-2:]) for case in cases],
                  "ternary_anchor_seed_witnesses": witnesses}
        return {"stage": stage, "result": result}
    _, d, old_case, dcase = w.context(e, batch)
    target, period = d["exponent_class"]
    results = {tuple(record["stage"]): record["result"] for record in records}
    controls = results["controls",]
    residue_sets = {}
    for key, result in results.items():
        if key[0] == "dyadic-fixed":
            residue_sets[key[1]] = result["remaining"]
    if kind == "ternary":
        case = (*old_case[:4], *controls["ternary_lifted_indices"][0])
        result = ternary_sieve(e, case, prior["stages"][1]["result"], *stage[1:])
    elif kind == "dyadic-fixed":
        _, factor, p = stage
        result = dyadic_fixed(e, dcase, target, period, factor, p, residue_sets.get(factor, range(factor)))
    elif kind == "dyadic-r9":
        result = dyadic_r9(e, batch, prior, residue_sets)
    elif kind == "dyadic-r7":
        result = dyadic_r7(e, batch)
    else:
        e.require(kind == "result" and list(results) == list(map(tuple, stages_list[:-1])), "complete stage roster")
        ternary = [r for s, r in results.items() if s[0] == "ternary"]
        e.require(sum(r["input_count"] for r in ternary) == 307122, "ternary complete exponent coverage")
        r9, r7 = results["dyadic-r9",], results["dyadic-r7",]
        e.require(gcd(r9["lift_period"], r7["prime"]) == 1, "independent r7 and r9 exponent factors")
        ternary_live = sum(len(r["remaining"]) for r in ternary)
        # Recheck the complete additional signed rosters before any floor transfer.
        reviewer = sibling("phase55_w1_e_sol")
        reviewer.audit()
        with redirect_stdout(StringIO()) as signed_control:
            reviewer.check_modular_rows()
        e.require("+295, -297 and +303" in signed_control.getvalue(), "Wave I signed products")
        signed = [p for p in range(-304, 305) if p % 8 == 7 and abs(p) > 289]
        e.require(signed == [-297, 295, 303] and 4 * 287 > 311, "signed floor gap and even reduction")
        result = {"ternary_late_survivors_per_index_leaf": ternary_live,
                  "ternary_index_leaves": controls["ternary_lifted_indices"],
                  "dyadic_fixed_survivor_counts": [[f, len(residue_sets[f])] for f in DYADIC_FACTORS],
                  "dyadic_r9_survivors": len(r9["remaining"]),
                  "dyadic_combined_multiplier_period": r9["lift_period"] * r7["prime"],
                  "dyadic_combined_survivor_count": len(r9["remaining"]) * r7["remaining_count"],
                  "dyadic_combined_exponent_period": r9["exponent_period"] * r7["prime"],
                  "replayed_signed_products": [295, -297, 303]}
    return {"stage": stage, "result": result}


def main():
    args = common.commands(__doc__, "controls")
    cp = common.load(args.checkout, "arithmetic_engine/phase54_checkpoints.py")
    if args.command in ("status", "snapshot", "export"):
        print(cp.encode(common.checkpoint_command(cp, args)))
        return
    e = common.checker(args.checkout, w.CHECKER)
    tree = ast.parse(Path(__file__).read_bytes())
    e.require(not any(isinstance(n, ast.Assert) or
                      isinstance(n, ast.Constant) and isinstance(n.value, (float, complex))
                      for n in ast.walk(tree)), "integer-only Euler worker")
    source = args.checkout / w.SOURCE
    batch = common.read_json(source)
    name = "euler-open-branches-final.json"
    inherited_path = Path(__file__).resolve().parents[1] / "notes/phase55/manifests" / name
    if not inherited_path.exists():
        inherited_path = Path(__file__).with_name(name)
    prior = common.read_json(inherited_path)
    provenance = {"wave1_packet_sha256": cp.digest(inherited_path),
                  "wave1_worker_sha256": cp.digest(Path(w.__file__)),
                  "wave1_euler_sha256": cp.digest(Path(__file__).with_name("phase55_w1_e_sol.py"))}
    if args.command == "controls":
        print(cp.encode(evaluate(e, batch, prior, [], ["controls"], [])))
        return
    if args.command == "replay":
        packet = common.read_json(args.packet)
        run = packet["run"]
        planned = stages(e, run["plan"])
        pins = {**provenance, "spec_sha256": cp.digest(source),
                "checker_sha256": cp.digest(Path(e.__file__)), "worker_sha256": cp.digest(Path(__file__)),
                "checkpoint_sha256": cp.digest(Path(cp.__file__)), "common_sha256": cp.digest(Path(common.__file__))}
        e.require(all(run[key] == val for key, val in pins.items()), "Euler replay source hashes")
        e.require(run["cursor"] == len(packet["stages"]) == len(planned), "Euler complete replay cursor")
        verified = []
        for stage, expected in zip(planned, packet["stages"]):
            rebuilt = evaluate(e, batch, prior, planned, stage, verified)
            e.require(rebuilt == expected, ("Euler replay differs", stage))
            verified.append(rebuilt)
            print(cp.encode(summarize(stage, rebuilt["result"])), flush=True)
        return
    info = common.metadata(cp, args, "P55-E-OpenBranches-W2", source, e.__file__, __file__)
    info.update(provenance)
    planned = stages(e, info["plan"])
    cp.run(args.job, info, planned, args.batches or len(planned),
           lambda stage, db: evaluate(e, batch, prior, planned, stage, cp.records(db)),
           lambda record: summarize(record["stage"], record["result"]), 48)


if __name__ == "__main__":
    main()
