"""Exact objective rankings over stored certificates and enumeration coverage."""

from collections import Counter
from fractions import Fraction
import json
from math import comb, prod

import representation_synthesis as toolbox

from .search import Domain, alphabet
from .verifier import encode


OBJECTIVES = (
    "full_normalized_denominator_rate", "good_prime_denominator_rate", "combined_shifted_denominator_cost",
    "useful_post_clearing_observation_windows", "representation_complexity", "finite_order_normality",
    "exact_nonnormality_classifications", "proof_accessibility",
)
WINDOW = OBJECTIVES[3]
MARGIN = "signed_precision_minus_clearing_margin"


def schedule_family(slopes):
    if slopes is None:
        return "unspecified"
    return "common-cutoff" if len({Fraction(value) for value in slopes}) <= 1 else "mixed-cutoff"


def dimensions(spec):
    if not isinstance(spec, dict):
        return "unspecified", "unspecified"
    for name in ("nodes", "streams", "series"):
        if name in spec:
            return len(spec[name]), schedule_family(spec.get("slopes")) if name == "nodes" else name
    if "target" in spec and "rows" in spec and all(isinstance(row, list) and len(row) == 3 for row in spec["rows"]):
        return len(spec["rows"]), schedule_family([row[1] for row in spec["rows"]])
    return "unspecified", "unspecified"


def coverage(config, cursor, total):
    by_support, by_schedule = {}, {}

    def add(groups, key, count, done):
        row = groups.setdefault(str(key), dict(total=0, completed=0, remaining=0))
        row["total"] += count
        row["completed"] += done
        row["remaining"] += count - done

    def segment(start, end, size, family):
        done = max(0, min(end, cursor) - start)
        add(by_support, size, end - start, done)
        add(by_schedule, family, end - start, done)

    if config["mode"] == "log":
        bounds = config["bounds"]
        nodes = len(alphabet(bounds["alphabet"]))
        start = 0
        for size in range(bounds["support"][0], bounds["support"][1] + 1):
            schedules = {(Fraction(s),) * size for s in bounds.get("slopes", [1])}
            schedules.update(tuple(map(Fraction, row)) for row in bounds.get("schedules", {}).get(str(size), ()))
            for slopes in sorted(schedules):
                end = start + comb(nodes, size) * len(set(bounds.get("orders", [0])))
                segment(start, end, size, schedule_family(slopes))
                start = end
    elif config["mode"] == "verify":
        for start, row in enumerate(config["bounds"]):
            segment(start, start + 1, *dimensions(row["input"]))
    elif config["mode"] == "digit":
        segment(0, total, 2 if "right" in config["bounds"] else 1, "series")
    elif config["mode"] == "gaussian":
        domain = Domain(config)
        targets = len(domain.targets)
        for i, (start, end) in enumerate(zip(domain.starts, domain.starts[1:]), 1):
            segment(start * targets, end * targets, i, "gaussian")
    elif config["mode"] == "grid":
        axes = config["bounds"]["axes"]
        fixed = config["bounds"].get("fixed", {})
        if not axes.keys() & {"nodes", "slopes", "streams", "series"}:
            segment(0, total, *dimensions(fixed))
        else:
            for groups, relevant, which in ((by_support, ("nodes", "streams", "series"), 0),
                                           (by_schedule, ("nodes", "streams", "series", "slopes"), 1)):
                # Each dimension depends on at most one varying array. Count its
                # mixed-radix digit in the committed prefix without walking the grid.
                active = next((name for name in ("nodes", "streams", "series") if name in axes or name in fixed), None)
                varying = "slopes" if which == 1 and active == "nodes" else active
                if varying not in axes or varying not in relevant:
                    names = dict(fixed, **{name: values[0] for name, values in axes.items() if name in relevant})
                    add(groups, dimensions(names)[which], total, cursor)
                    continue
                suffix = prod(len(values) for name, values in axes.items() if name > varying)
                repeat = suffix * len(axes[varying])
                cycles, extra = divmod(cursor, repeat)
                for i, value in enumerate(axes[varying]):
                    names = dict(fixed, **{name: values[0] for name, values in axes.items() if name in relevant})
                    names[varying] = value
                    add(groups, dimensions(names)[which], total // len(axes[varying]),
                        cycles * suffix + max(0, min(suffix, extra - i * suffix)))
    else:
        segment(0, total, "unspecified", "unspecified")
    return dict(by_support_size=by_support, by_schedule_family=by_schedule)


def target_key(spec, result):
    target = result.get("canonical_target", spec.get("target"))
    if target == {"2": "1"} or target == "ln 2":
        return "BC-09"
    return target if isinstance(target, str) or target is None else encode(target)


def exact_metrics(certificate):
    spec, result = certificate["input"], certificate["result"]
    radix = spec.get("b", spec.get("base", 2))
    starts = result.get("clock_scope", "all starts")
    if spec.get("stride", 1) != 1:
        starts = f"{starts}/stride={spec['stride']}/offset={spec.get('offset', 0)}"
    seen = set()
    for profile in result.get("profiles", ()):
        name = profile["profile"]
        if name.startswith("combined/"):
            continue  # Its constituent coordinates are already emitted individually.
        metrics = profile["objectives"]
        if name.startswith("finite/") and {"matched_window", "radix_depth"} <= metrics.keys():
            depth = Fraction(metrics["radix_depth"]["bounds"][0])
            signed = [Fraction(bound) - depth for bound in metrics["matched_window"]["bounds"]]
            yield (MARGIN, "matched_window_minus_shifted_clearing", metrics["matched_window"]["unit"],
                   profile["evidence"], "finite_measurement", name, "max", signed, None)
            seen.add("matched_window")
        for key, metric in metrics.items():
            unit = metric["unit"]
            if key == "denominator_rate":
                objective = OBJECTIVES[int("/good-primes/" in name)]
            elif key in {"total_denominator_rate", "shifted_denominator_log"}:
                objective = OBJECTIVES[2]
            elif key == "usable_post_clearing_window":
                objective = WINDOW
            elif key in {"support", "node_height", "numerator_height", "coefficient_height"}:
                objective = OBJECTIVES[4]
            else:
                continue
            if objective == OBJECTIVES[4] and not name.startswith("finite/"):
                continue
            if name.startswith("finite/"):
                scope = "finite_measurement"
            elif "upper bound" in unit or "bound" in name:
                scope = "certified_bound"
            elif "limsup" in unit:
                scope = "asymptotic_limsup"
            else:
                scope = "asymptotic_limit"
            seen.add(key)
            yield objective, key, unit, profile["evidence"], scope, name, metric["direction"], metric["bounds"], metric.get("order_key")

    def value(objective, metric, unit, number, scope="finite_measurement", direction="max", definition=None,
              evidence=None, bounds=None):
        return (objective, metric, unit, evidence or result.get("mathematical_evidence", result.get("evidence", "Open")), scope,
                definition or f"radix={radix}", direction, bounds or [number, number], None)

    if result.get("off_exceptional_rate_nats_per_native_index") is not None:
        exceptions = result["exceptional_primes"]
        yield value(OBJECTIVES[1], "off_exceptional_rate_nats_per_native_index", "nats per native odd index",
                    result["off_exceptional_rate_nats_per_native_index"], "asymptotic_limit", "min",
                    definition=f"GF-251/off-exceptional-primes={exceptions}")
    if certificate["adapter"] == "quadratic-l-value" and "target_enclosure" in result:
        prefix = Fraction(result["prefix"])
        lo, hi = map(Fraction, result["target_enclosure"])
        remaining = toolbox.depth(prefix.denominator, 2)
        precision = toolbox.precision_bits(max(abs(prefix - lo), abs(hi - prefix)))
        if precision is not None:
            lower = precision - remaining
            yield value(MARGIN, "finite_prefix_precision_lower_minus_clearing", "binary digits", lower,
                        "certified_bound", definition="finite quadratic L-value prefix",
                        evidence="Finite certificate", bounds=[lower, None])

    if "usable_post_clearing_window" in result and "usable_post_clearing_window" not in seen:
        yield value(WINDOW, "usable_post_clearing_window", "radix digits, capped", result["usable_post_clearing_window"],
                    evidence="Finite certificate")
    if "post_clearing_window_floor_lower" in result:
        yield value(WINDOW, "post_clearing_window_floor_lower", "radix digits, denominator-graded lower bound",
                    result["post_clearing_window_floor_lower"], "certified_bound")
        floor = result["precision_floor_lower"] - result["clearing_shift"]
        exact = result.get("precision_floor")
        yield value(MARGIN, "precision_floor_lower_minus_clearing", "radix digits", floor, "certified_bound",
                    bounds=[floor, None if exact is None else exact - result["clearing_shift"]])
        q = int(result["coprime_denominator"])
        if radix == 2 and q > 1 and floor >= 0:
            denominator_lo, denominator_hi = toolbox.odd_log_enclosure(q)
            ln2_lo, ln2_hi = toolbox.log_near_one(2, 16)
            ratio = floor * ln2_lo / denominator_hi
            upper = None if exact is None else (exact - result["clearing_shift"]) * ln2_hi / denominator_lo
            yield value(WINDOW, "precision_floor_minus_clearing_per_log2_q", "binary digits per log2(q)",
                        ratio, "certified_bound", definition="finite Legendre prefix", bounds=[ratio, upper])
    if "actual_precision_bits" in result and radix == 2 and result["actual_precision_bits"][0] is not None:
        depth = result["pre_clearing"]["unshifted_radix_depth"]
        lo, hi = result["actual_precision_bits"]
        yield value(MARGIN, "actual_precision_floor_minus_unshifted_clearing", "binary digits", lo - depth,
                    "certified_bound", evidence="Finite certificate", bounds=[lo - depth, None if hi is None else hi - depth])
    if "finite_window" in result and "matched_window" not in seen:
        depth = result.get("pre_clearing", {}).get("unshifted_radix_depth")
        if depth is not None:
            depth = max(0, depth - result.get("shift", spec.get("shift", 0)))
            yield value(MARGIN, "matched_window_minus_shifted_clearing", "radix digits, capped",
                        result["finite_window"] - depth, definition=f"radix={radix}/cap={spec.get('window_cap')}",
                        evidence="Finite certificate")

    support, family = dimensions(spec)
    if isinstance(support, int) and "support" not in seen:
        yield value(OBJECTIVES[4], "support", f"{family} count", support, direction="min", evidence="Finite certificate")
    orders = []
    for key in ("exact_normality_order", "exact_word_uniformity_order", "normality_order_lower",
                "word_uniformity_order_lower"):
        order = result.get(key)
        if type(order) is int:
            orders.append((key, radix, order, starts))
    for i, row in enumerate(result.get("marginals", [])):
        if "order" in row:
            key = "exact_normality_order" if certificate["adapter"] == "quadratic-digit-law" else "word_uniformity_order_lower"
            scope = f"{starts}/coordinate={i + 1}" if len(result["marginals"]) > 1 else starts
            orders.append((key, row.get("base", radix), row["order"], scope))
    for key, base, order, scope in sorted(set(orders)):
        definition = f"radix={base}/{scope}"
        scope = "asymptotic_classification" if key.startswith("exact_") else "certified_bound"
        yield value(OBJECTIVES[5], key, "word length", order, scope, definition=definition)
        if key.startswith("exact_"):
            yield value(OBJECTIVES[6], "first_nonuniform_word_width", "word length", order + 1,
                        scope, "min", definition=definition)
    if result.get("simple_nonnormality_certified"):
        yield value(OBJECTIVES[6], "simple_nonnormality", "word length", 1, "certified_bound", "min")
    yield value(OBJECTIVES[7], "missing_hypotheses", "recorded hypothesis count", len(result.get("missing_hypotheses", [])),
                "proof_metadata", "min", definition=f"{certificate['adapter']}/{result.get('status', 'unknown')}")


def rankings(rows, limit):
    groups = {}
    total = positive = 0
    source_counts = Counter()
    for (data,) in rows:
        certificate = json.loads(data)
        spec, result = certificate["input"], certificate["result"]
        total += 1
        positive += Fraction(result.get("usable_post_clearing_window", 0)) > 0
        revision = certificate["source_revision"]["checker_sha256"]
        source_counts[revision] += 1
        target = target_key(spec, result)
        support, schedule = dimensions(spec)
        entry = dict(id=certificate["id"], adapter=certificate["adapter"], input=spec, target=target,
                     support_size=support, schedule_family=schedule,
                     theorem_ids=result.get("theorem_ids", []), barrier_ids=result.get("barrier_ids", []),
                     missing_hypotheses=result.get("missing_hypotheses", []),
                     verified_hypotheses=result.get("verified_hypotheses", []), checker_sha256=revision)
        for objective, metric, unit, evidence, scope, definition, direction, bounds, order_key in exact_metrics(certificate):
            key = (objective, metric, unit, evidence, scope, definition, direction, target, revision)
            group = groups.setdefault(key, dict(objective=objective, metric=metric, unit=unit, evidence_class=evidence,
                                                scope_kind=scope, definition=definition, direction=direction,
                                                target=target, checker_sha256=revision, count=0, leaders=[]))
            group["count"] += 1
            # Sort by the guaranteed endpoint, with deterministic tie breaking.
            score = Fraction(order_key if order_key is not None else bounds[direction == "min"])
            rank = (score if direction == "min" else -score, certificate["id"])
            leaders = group["leaders"]
            if not leaders or rank < leaders[-1][0] or len(leaders) < max(1, limit):
                leaders.append((rank, dict(entry, bounds=[None if bound is None else str(bound) for bound in bounds])))
                leaders.sort(key=lambda row: row[0])
                del leaders[max(1, limit):]
    tables = {objective: [] for objective in (*OBJECTIVES, MARGIN)}
    for group in sorted(groups.values(), key=lambda g: tuple(str(g[key]) for key in
                        ("objective", "metric", "definition", "unit", "evidence_class", "target", "checker_sha256"))):
        group["leaders"] = [entry for _, entry in group["leaders"]]
        tables[group["objective"]].append(group)
    benchmarks = compare_benchmarks(tables)
    margins = tables.pop(MARGIN)
    for group in tables.values():
        for table in group:
            table["leaders"] = table["leaders"][:limit]
    return dict(candidates_scanned=total, checker_revision_counts=dict(source_counts),
                positive_usable_post_clearing_window_scope="Finite usable_post_clearing_window measurements",
                positive_usable_post_clearing_window_count=positive,
                positive_usable_post_clearing_window_leaders=[
                    {**group, "leaders": [row for row in group["leaders"] if Fraction(row["bounds"][0]) > 0][:limit]}
                    for group in tables[WINDOW] if group["metric"] == "usable_post_clearing_window"
                    and group["leaders"] and Fraction(group["leaders"][0]["bounds"][0]) > 0],
                best_signed_precision_minus_clearing_margins=margins,
                objective_rankings=tables, benchmark_comparisons=benchmarks)


def compare_benchmarks(tables):
    references = (
        ("BC-09", "GF-265", "full odd-denominator rate per bit", "1/14", "nats per bit", "asymptotic_limit"),
        ("BC-09", "GF-265", "combined shifted rate per bit, 24-node limsup", ["467512/1000000", "467513/1000000"],
         "nats per bit", "asymptotic_limsup"),
        ("BC-09", "GF-284", "Legendre eventual window per log2(q)", "127/100", "binary digits per log2(q)", "certified_bound"),
        ("BC-24", "GF-284", "Legendre eventual window per log2(q)", "142/125", "binary digits per log2(q)", "certified_bound"),
        ("BC-26", "GF-284", "step-18 precision-minus-clearing floor", "118", "binary digits", "certified_bound"),
        ("BC-09", "GF-269", "positive dyadic partition deadline", "O(N (log N)^4 (log log N)^20)", "native atom index", "certified_bound"),
        ("BC-09", "GF-282", "elementary positive dyadic partition deadline", "O(N (log N)^7 (log log N)^2)", "native atom index", "certified_bound"),
        ("BC-09", "GF-287", "positive dyadic partition deadline", "O(N (log N)^4 (log log N)^14/(log log log N)^9)",
         "native atom index", "certified_bound"),
        ("BC-26", "GF-288", "unsplit positive Taylor localization in radix three", "O(N (log N)^5 (log log N)^3)",
         "native atom index", "certified_bound"),
        ("BC-24", "GF-288", "common binary character-block dissection", "O(N (log N)^16 log log N)",
         "native atom index", "certified_bound"),
        ("BF-23", "GF-282", "global digit laws for logarithms of rationals", "Open", "digit law", "open"),
    )
    comparisons = []
    for target, theorem, quantity, baseline, unit, scope in references:
        observed = []
        for objective in (*OBJECTIVES[:4], MARGIN):
            for group in tables[objective]:
                if group["target"] != target and not (target == "BF-23" and group["target"] == "BC-09"):
                    continue
                row = group["leaders"][0]
                comparison = "different quantity or normalization"
                same_rate = (theorem == "GF-265" and group["scope_kind"] == scope
                             and group["unit"].startswith(unit + ",") and objective == (
                                 OBJECTIVES[2] if scope == "asymptotic_limsup" else OBJECTIVES[0])
                             and (scope == "asymptotic_limsup" or "/radix=2/" in group["definition"]))
                if same_rate:
                    lo, hi = map(Fraction, row["bounds"])
                    lower, upper = map(Fraction, baseline if isinstance(baseline, list) else [baseline, baseline])
                    comparison = "below baseline" if hi < lower else "above baseline" if lo > upper else "overlaps baseline"
                if theorem == "GF-284" and unit == group["unit"] == "binary digits per log2(q)":
                    lo = Fraction(row["bounds"][0])
                    comparison = ("finite lower bound exceeds eventual threshold" if lo > Fraction(baseline)
                                  else "finite lower bound does not exceed eventual threshold")
                if theorem == "GF-284" and target == "BC-26" and unit == group["unit"] == "binary digits":
                    lo = Fraction(row["bounds"][0])
                    comparison = ("finite lower bound exceeds step-18 reference floor" if lo > Fraction(baseline)
                                  else "finite lower bound does not exceed step-18 reference floor")
                observed.append(dict(objective=objective, metric=group["metric"], unit=group["unit"],
                                     scope_kind=group["scope_kind"], evidence_class=group["evidence_class"],
                                     leader=row, comparison=comparison))
        comparisons.append(dict(benchmark=target, theorem_ids=[theorem], quantity=quantity, baseline=baseline,
                                unit=unit, scope_kind=scope, evidence_class="Open" if scope == "open" else "Paper proof",
                                observed_leaders=observed))
    return comparisons
