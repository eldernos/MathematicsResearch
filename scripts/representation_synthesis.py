"""Exact, bounded representation synthesis for the research toolbox."""

from collections import defaultdict, deque
from fractions import Fraction
from functools import cache
from itertools import combinations, product
import json
from math import factorial, gcd, isqrt, lcm, prod
from pathlib import Path
import re
import tomllib

from phase40_signed_lambert_astra import (
    SCALE as SIGNED_MARK_SCALE,
    costs as signed_price_cost,
    fan as symmetric_price_fan,
    mark_bounds,
)


ROOT = Path(__file__).resolve().parents[1]
GRAPH = "notes/phase38/representation-graph.json"
TEMPLATE_KINDS = {"normal_template", "nonnormal_template", "classification_template"}
EVIDENCE = {
    "lean": "Kernel-verified", "lean+paper": "Lean-supported paper proof",
    "paper": "Paper proof", "computation": "Finite certificate",
}
WAVE = "notes/phase38/"
REWRITE_NOTE = WAVE + "w1-rewrite-log2-sonnet.md"
SEARCH_NOTE = WAVE + "w1-search-log-pi-sol.md"
PARTITION_NOTE = WAVE + "w1-partitions-sol.md"
SHELL_NOTE = WAVE + "w1-shell-regrouping-sonnet.md"
DISCREPANCY_NOTE = WAVE + "w1-discrepancy-remainder-sol.md"
ENTROPY_NOTE = WAVE + "w1-collective-remainder-sonnet.md"
PHASE39 = "notes/phase39/"
MOMENT_NOTE = PHASE39 + "w1-moment-logs-sol.md"
FRONTIER_NOTE = PHASE39 + "w1-frontier-escape-sonnet.md"


class SearchLimit(ValueError):
    """An exact search exceeded the supported computation budget."""


def integer(value, label, low=0, high=100_000):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{label} must be an integer in [{low}, {high}]")
    return value


def rational(value):
    if type(value) is int:
        if abs(value) > 10**128:
            raise ValueError("integer magnitude exceeds 10^128")
        return Fraction(value)
    if isinstance(value, Fraction):
        return value
    if isinstance(value, str) and len(value) <= 128 and re.fullmatch(r"[+-]?[0-9]+(?:/[0-9]+)?", value):
        try:
            return Fraction(value)
        except ZeroDivisionError as error:
            raise ValueError("a rational denominator must be nonzero") from error
    raise ValueError("use an integer or an exact rational string of at most 128 characters such as '2/3'")


def rational_vector(values):
    if not isinstance(values, (list, tuple)):
        raise ValueError("a rational vector must be an array")
    return list(map(rational, values))


def unit(value):
    value = rational(value)
    if not 0 <= value <= 1:
        raise ValueError("dimension or probability bounds must lie in [0, 1]")
    return value


def fields(record, allowed, *, required="", label="input"):
    if not isinstance(record, dict):
        raise ValueError(f"{label} must be an object")
    unknown = record.keys() - set(allowed.split())
    if unknown:
        raise ValueError(f"unsupported fields: {', '.join(sorted(map(str, unknown)))}")
    missing = set(required.split()) - record.keys()
    if missing:
        raise ValueError(f"{label} is missing required fields: {', '.join(sorted(missing))}")


def array(value, label, low, high):
    if not isinstance(value, (list, tuple)) or not low <= len(value) <= high:
        count = str(low) if low == high else f"{low} to {high}"
        raise ValueError(f"{label} must be an array with {count} entries")
    return value


def factor(n):
    """Trial-factor exactly or report that the factor search exceeded its bound."""
    powers = {}
    if n % 2 == 0:
        powers[2] = (n & -n).bit_length() - 1
        n >>= powers[2]
    p = 3
    while p * p <= n:
        if p > 100_000:
            raise SearchLimit("prime factor search exceeded trial divisor 100000")
        while n % p == 0:
            powers[p] = powers.get(p, 0) + 1
            n //= p
        p += 2
    if n > 1:
        powers[n] = 1
    return powers


def depth(n, prime):
    power = 0
    while n % prime == 0:
        n //= prime
        power += 1
    return power


def mobius(n):
    powers = factor(n)
    return 0 if any(e > 1 for e in powers.values()) else (-1)**len(powers)


@cache
def inventory():
    graph = json.loads(ROOT.joinpath(GRAPH).read_text(encoding="utf-8"))
    return {node["id"]: node for node in graph["nodes"]}, graph["edges"]


@cache
def registry_family(family):
    path = f"docs/registry/{family}.toml"
    with ROOT.joinpath(path).open("rb") as stream:
        return path, {row["id"]: row for row in tomllib.load(stream)["result"]}


def registry_entry(identifier):
    path, rows = registry_family(identifier.split("-")[0])
    row = rows[identifier]
    return {
        "id": identifier, "statement": row["statement"], "scope": row["scope"],
        "source": path, "proof": row.get("proof", []),
        "evidence": EVIDENCE[row["status"]],
    }


TEMPLATE_RADICES = {
    "T-N-STONEHAM-POLY": "construction radix b",
    "T-N-STONEHAM-PRODUCTS": "common radix b; factor radices can be powers of b",
    "T-N-SINGLE-COMPONENT": "construction radix b",
    "T-N-LOCALIZED-LOG": "construction radix b",
    "T-N-WEIGHT-MASK": "construction radix b",
    "T-N-PROTECTED-POLE": "chosen construction radix b or simultaneous radices as specified",
    "T-N-INSERTION-SCHEDULE": "construction radix b",
    "T-N-CYCLOTOMIC-FINITE": "construction radix b coprime to the odd prime p",
    "T-N-FIXED-WIDTH": "2",
    "T-N-RAYS-JOINT": "2 for ln 2 and 16 for pi",
    "T-N-NORMAL-RECIPROCAL": "chosen construction radix b",
    "T-N-CAP-TWO": "all integer radices for the selected construction",
    "T-N-NORMAL-PLUS-KB": "common radix b for the normal source and the remainder",
    "T-N-DENSE-POWER-INTERVAL": "construction radix b coprime to c",
    "T-X-SIGNED-STONEHAM": "construction radix b and the moduli specified in each theorem",
    "T-X-KB-SPARSE": "construction radix b; the excluded normality order depends on b",
    "T-X-EULER-POWERS": "Euler value radix b; extension to its powers where specified",
    "T-X-THETA-MODULAR": "construction radix b",
    "T-X-LAMBERT-MULT": "construction radix and stretch specified in each theorem",
    "T-X-LAMBERT-DISJ": "powers of 2",
    "T-X-LAMBERT-SIMPLE": "powers of 2 with theorem-specific thresholds",
    "T-X-CYCLOTOMIC-RES": "construction radix b coprime to the odd prime p; binary for named examples",
    "T-X-ORDER-L-DIMENSION": "chosen radix b; order-L and power-radix witnesses as specified",
    "T-X-DISC-SPECTRUM": "radix or symbolic multiplication parameter specified in each theorem",
    "T-X-POINT-PROCESS": "the dyadic radix and stretch specified in each theorem",
    "T-X-MISSING-DIGIT": "witness construction radix b",
    "T-X-MAHLER": "construction radix b; power-radix transfer where specified",
    "T-X-RECIPROCAL": "construction radix b for the spectrum; coefficient claims have their own scopes",
    "T-C-LAMBERT-DPLUS": "2 for the stated dyadic values",
    "T-C-WORD-POSITIVITY": "2 and its powers as specified in each theorem",
    "T-C-RESTRICTED-DENOM": "integer b >= 2 under the stated denominator restriction",
    "T-C-LOG-TRANSITIONS": "2 for the logarithmic transition bound; see each exclusion",
}


def templates(spec):
    fields(spec, "id")
    nodes, _ = inventory()
    rows = [node for node in nodes.values() if node["kind"] in TEMPLATE_KINDS]
    if "id" in spec:
        rows = [node for node in rows if node["id"] == spec["id"]]
        if not rows:
            raise ValueError("unknown graph template ID")
    return {
        "source": GRAPH,
        "templates": [
            dict(node, required_radix=TEMPLATE_RADICES[node["id"]],
                 universal=node["quantifier"] == "universal",
                 selection_only=node["quantifier"] in {"existence", "selection"},
                 hypotheses=[registry_entry(key) for key in node["registry_ids"]])
            for node in rows
        ],
    }


def explain(spec):
    fields(spec, "target to")
    nodes, edges = inventory()
    start = spec["target"]
    end = spec.get("to")
    if start not in nodes or (end is not None and end not in nodes):
        raise ValueError("use a node ID from the representation graph")
    outgoing, blockers = defaultdict(list), defaultdict(list)
    for edge in edges:
        if edge["edge_type"] == "obstruction":
            blockers[edge["target"]].append(edge)
        else:
            outgoing[edge["source"]].append(edge)
    paths = {(start, False): ()}
    queue = deque(paths)
    gaps = {}
    while queue:
        source, has_gap = queue.popleft()
        path = paths[source, has_gap]
        for edge in outgoing[source]:
            target = edge["target"]
            route = path + (edge,)
            if edge["missing_hypotheses"] and edge["id"] not in gaps:
                gaps[edge["id"]] = (target, route)
            key = target, has_gap or bool(edge["missing_hypotheses"])
            if key not in paths:
                paths[key] = route
                queue.append(key)

    def describe(target, route):
        visited = [start] + [edge["target"] for edge in route]
        required = dict.fromkeys(key for edge in route for key in edge["required_hypotheses"])
        missing = dict.fromkeys(key for edge in route for key in edge["missing_hypotheses"])
        barriers = {edge["source"]: nodes[edge["source"]] for node in visited
                    for edge in blockers[node]}
        return {"target": target, "nodes": visited, "edges": list(route),
                "required_hypotheses": [nodes[key] for key in required],
                "missing_proof_obligations": [nodes[key] for key in missing],
                "barriers": list(barriers.values())}

    destinations = {end} if end is not None else {
        node for node, _ in paths if nodes[node]["kind"] in TEMPLATE_KINDS
    }
    routes = [describe(target, route) for (target, _), route in paths.items()
              if target in destinations]
    if end is None and not routes:
        routes = [describe(target, route) for (target, _), route in paths.items()]
    reachable = {node for node, _ in paths}
    return {
        "source": GRAPH, "start": nodes[start], "routes": routes,
        "open_routes": [describe(target, route) for target, route in gaps.values()],
        "blocking_barriers": [
            {"barrier": nodes[edge["source"]], "edge": edge}
            for node in sorted(reachable) for edge in blockers[node]
        ],
        "scope": "Directed graph routes; edge-specific hypotheses and properties still apply",
    }


def polynomial_remainder(poly, divisor):
    rest = list(poly)
    for i in range(len(rest) - 1, len(divisor) - 2, -1):
        lead = rest[i]
        for j, coefficient in enumerate(reversed(divisor)):
            rest[i - j] -= lead * coefficient
    rest = rest[:len(divisor) - 1]
    while rest and rest[-1] == 0:
        rest.pop()
    return rest


@cache
def cyclotomic(n):
    poly = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            divisor = cyclotomic(d)
            quotient = [0] * (len(poly) - len(divisor) + 1)
            for i in reversed(range(len(quotient))):
                quotient[i] = poly[i + len(divisor) - 1]
                for j, coefficient in enumerate(divisor):
                    poly[i + j] -= quotient[i] * coefficient
            poly = quotient
    return tuple(poly)


def cyclotomic_cells(base, p, rows):
    if p < 3 or factor(p) != {p: 1} or base % p == 0:
        raise ValueError("CR-01 requires an odd prime p not dividing the construction radix")
    order = next(d for d in range(1, p) if pow(base, d, p) == 1)
    phi = cyclotomic(order)
    coefficients = {}
    for m, a in rows:
        m = integer(m, "component index", 1, 2048)
        if m in coefficients:
            raise ValueError("cyclotomic component indices must be distinct")
        coefficients[m] = rational(a)
    scale = max(coefficients, default=1)
    if (p - 1) * scale > 4096:
        raise SearchLimit("CR-01 computation is bounded to 4096 cells")
    reductions = {m: polynomial_remainder([0] * (m % order) + [1], phi)
                  for m in coefficients}
    next_change = {m: m * p for m in coefficients}
    current = {m: Fraction(a, m) for m, a in coefficients.items()}
    cells = []
    for u in range(1, p * scale):
        for m in next_change:
            if next_change[m] == u:
                current[m] = Fraction(current[m], p)
                next_change[m] *= p
        if u >= scale:
            rest = [Fraction(0)] * (len(phi) - 1)
            for m, a in current.items():
                for i, coefficient in enumerate(reductions[m]):
                    rest[i] += a * coefficient
            cells.append({"u": u, "remainder": rest, "resonant": not any(rest)})
    return {"order": order, "cyclotomic_polynomial": phi, "scale": scale, "cells": cells}


MATCH_FIELDS = {
    "stoneham": "b c polynomial", "stoneham_component": "b c m",
    "stoneham_product": "b p factors", "stoneham_poles_removed": "b c",
    "cyclotomic": "b p components", "lambert": "kind k",
    "mahler_reciprocal": "b m", "sparse_radix": "b coefficient",
    "dense_gauge": "b", "squarefree_indicator": "b",
    "localized": "b order primes", "fixed_width_log": "primes width",
    "power_interval": "b c order polynomial", "named_constant": "",
    "cap_two": "", "protected_poles": "b", "countable_sum": "",
}
TARGET_SPECS = {
    "K-EP8": ("lambert", {"kind": "signed", "k": 3}),
    "K-EB": ("lambert", {"kind": "ordinary", "k": 1}),
    "K-E4": ("lambert", {"kind": "ordinary", "k": 2}),
}


def match(spec):
    family = spec["family"]
    radix = integer(spec["radix"], "observation radix", 2)
    target = spec.get("target")
    nodes, _ = inventory()
    candidates = {key: node for key, node in nodes.items() if node["kind"] in TEMPLATE_KINDS}
    passed, rejected, witness = {}, {}, {}
    supporting = []

    def accept(key, identifier, conclusion, evidence=None):
        if identifier not in candidates[key]["registry_ids"]:
            raise ValueError(f"{identifier} is outside graph template {key}")
        evidence = evidence or registry_entry(identifier)["evidence"]
        passed.setdefault(key, []).append({"id": identifier, "conclusion": conclusion,
                                           "radix": radix, "evidence": evidence})

    def reject(key, reason, barrier=None, kind="hypothesis_failed"):
        rejected[key] = {"hypothesis": reason, "reason_kind": kind,
                         "barriers": [barrier] if barrier else []}

    general = None
    general_kind = "hypothesis_failed"
    if spec.get("encoding", "canonical") != "canonical":
        general = "an isolated canonical arithmetic definition independent of the target digits is required"
        general_kind = "policy_refusal"
    elif family in {"cap_two", "protected_poles"}:
        general = "existence or selection supplies its own witness; no fixed or externally supplied witness is certified"
        general_kind = "policy_refusal"
    elif family == "countable_sum":
        general = "termwise normality or determinism does not supply a joint law or uniform tail estimate"
        general_kind = "policy_refusal"
    elif target == "K-SQRT2" and family == "stoneham":
        general = "a nonconstant rational polynomial in the transcendental Stoneham generator cannot equal algebraic sqrt 2"
        general_kind = "hypothesis_failed"
    elif family not in MATCH_FIELDS:
        general = "no exact definition checker for this representation family"
        general_kind = "no_checker"
    elif family == "named_constant" and target not in {"K-LN2", "K-E", "K-CAHEN"}:
        general = "no named-constant checker for the supplied graph node"
        general_kind = "no_checker"
    else:
        try:
            fields(spec, "family radix target encoding " + MATCH_FIELDS[family])
        except ValueError as error:
            general = str(error)
        if family != "named_constant" and target is not None and target != "K-SQRT2":
            parameters = {key: spec.get(key) for key in MATCH_FIELDS[family].split()}
            if (family, parameters) != TARGET_SPECS.get(target):
                general = "an exact identity binding the supplied representation to the fixed target is required"
                general_kind = "no_checker"
        elif target == "K-SQRT2":
            general = "an exact identity binding the supplied representation to algebraic sqrt 2 is required"
            general_kind = "no_checker"

    if general is None:
        try:
            witness, supporting = match_family(spec, radix, accept, reject)
        except ValueError as error:
            general = str(error)
    if general is not None:
        for key in candidates:
            reject(key, general, "BA-37" if family == "protected_poles" else None, general_kind)
    for key, node in candidates.items():
        if key not in passed and key not in rejected:
            reason = ("selected or constructed witness required" if node["quantifier"] in
                      {"selection", "existence"} else
                      f"no verified {family} instance of the theorem hypotheses in radix {radix}")
            reject(key, reason, kind="policy_refusal" if node["quantifier"] in {"selection", "existence"} else "no_checker")
    if passed or supporting:
        status = "matched"
    elif general_kind in {"policy_refusal", "no_checker"} and general is not None:
        status = "unsupported"
    else:
        status = "rejected"
    return {
        "status": status,
        "source": GRAPH, "matched_templates": list(passed),
        "applicable_theorems": [row for records in passed.values() for row in records] + supporting,
        "rejected_templates": rejected, "witness": witness,
    }


def match_family(spec, radix, accept, reject):
    family = spec["family"]
    if "b" in MATCH_FIELDS[family].split():
        base = integer(spec["b"], "construction radix", 2)
        if base != radix:
            raise ValueError("this checker requires the observation radix to equal the construction radix")
    if family in {"stoneham", "stoneham_component"}:
        c = integer(spec["c"], "c", 2)
        if gcd(base, c) != 1:
            raise ValueError(f"gcd(b, c) = 1 is required; got gcd({base}, {c}) = {gcd(base, c)}")
        if family == "stoneham_component":
            integer(spec["m"], "m", 1)
            if c < 3 or c % 2 == 0:
                raise ValueError("ST-08 requires odd c >= 3")
            accept("T-N-SINGLE-COMPONENT", "ST-08", "normality")
            return {"gcd": 1, "first_j": 0}, []
        coefficients = rational_vector(spec.get("polynomial", [0, 1]))
        degree = max((i for i, a in enumerate(coefficients) if a), default=-1)
        if degree < 1:
            raise ValueError("Stoneham polynomial must have degree at least one")
        powers = factor(c)
        degree_factors = factor(degree)
        if c > 2:
            theorem = "ST-01" if c % 2 and len(powers) == 1 else "ST-11"
        elif degree == 2 and coefficients[1] == 0:
            theorem = "ST-12"
        elif degree == 1 or (degree % 2 and len(degree_factors) == 1):
            theorem = "ST-13"
        else:
            raise ValueError("parameter two requires degree one, a rational-affine square, or odd prime-power degree")
        accept("T-N-STONEHAM-POLY", theorem, "normality")
        return {"gcd": 1, "degree": degree, "first_j": 1, "off_radix_primes": powers}, []
    if family == "stoneham_product":
        p = integer(spec["p"], "common odd prime", 3)
        if factor(p) != {p: 1} or base % p == 0:
            raise ValueError("ST-02 requires one common odd prime not dividing b")
        factors = [(integer(m, "radix dilation", 1), integer(e, "stride", 1))
                   for m, e in spec["factors"]]
        if not factors:
            raise ValueError("ST-02 requires at least one factor")
        accept("T-N-STONEHAM-PRODUCTS", "ST-02", "normality")
        return {"factors": factors, "common_prime": p, "first_j": 1}, []
    if family == "stoneham_poles_removed":
        c = integer(spec["c"], "c", 2)
        if gcd(base, c) != 1:
            raise ValueError("pole comparison requires gcd(b, c) = 1 in the original series")
        accept("T-X-KB-SPARSE", "GF-01", "K_b membership and nonnormality")
        reject("T-N-STONEHAM-POLY", "the factor c^j in each denominator was removed")
        return {"canonical_value": "sum_{j>=1} b^(-c^j)", "removed_primes": factor(c)}, []
    if family in {"localized", "fixed_width_log"}:
        primes = [integer(p, "support prime", 2) for p in spec["primes"]]
        if len(set(primes)) != len(primes) or any(factor(p) != {p: 1} for p in primes):
            raise ValueError("the finite prime list must contain distinct primes")
        if family == "fixed_width_log":
            if radix != 2 or 3 not in primes:
                raise ValueError("CC-37 requires radix 2 and a prime set containing 3")
            integer(spec["width"], "fixed cofactor width", 1)
            accept("T-N-FIXED-WIDTH", "CC-37", "normality")
            return {"protected_prime": 3}, []
        integer(spec["order"], "polylog order", 1)
        off_radix = [p for p in primes if base % p]
        if off_radix:
            accept("T-N-LOCALIZED-LOG", "LS-01", "normality")
            return {"retained_off_radix_primes": off_radix}, []
        reject("T-N-LOCALIZED-LOG", "LS-01 requires at least one prime outside the radix")
        return {"retained_off_radix_primes": []}, [
            dict(registry_entry("LS-01"), conclusion="K_b membership and nonnormality", radix=radix)
        ]
    if family == "power_interval":
        c = integer(spec["c"], "c", 2)
        order = integer(spec["order"], "order", 1)
        coefficients = rational_vector(spec["polynomial"])
        degree = max((i for i, a in enumerate(coefficients) if a), default=-1)
        if degree < 0 or degree >= order or gcd(base, c) != 1:
            raise ValueError("MW-04 requires nonzero P, order > deg P, and gcd(b, c) = 1")
        accept("T-N-DENSE-POWER-INTERVAL", "MW-04", "normality")
        return {"degree": degree, "order": order, "gcd": 1}, []
    if family == "named_constant":
        target = spec["target"]
        if target == "K-LN2" and radix == 2:
            accept("T-C-LOG-TRANSITIONS", "CC-05", "at least floor(log_34 N) - O(1) transitions")
        elif target == "K-CAHEN":
            accept("T-C-RESTRICTED-DENOM", "GF-183",
                   "restricted-denominator lower bound and at least log_2 N - O_b(1) transitions")
        elif target == "K-E" and any(radix % p == 0 for p in (2, 3, 5)):
            accept("T-C-RESTRICTED-DENOM", "GF-183",
                   "restricted-denominator lower bound and paired power-radix factorial-schedule transition count")
        else:
            raise ValueError("no single-radix transition theorem selected for this constant and radix")
        return {"graph_node": target}, []
    if family == "cyclotomic":
        p = integer(spec["p"], "p", 3, 257)
        witness = cyclotomic_cells(base, p, spec["components"])
        resonant = [cell["u"] for cell in witness["cells"] if cell["resonant"]]
        witness["resonant_cells"] = resonant
        if resonant:
            accept("T-X-CYCLOTOMIC-RES", "CR-01", "nonnormality")
            reject("T-N-CYCLOTOMIC-FINITE", "Phi_d divides the cell polynomial in the listed resonant cells")
        else:
            accept("T-N-CYCLOTOMIC-FINITE", "CR-01", "normality")
            reject("T-X-CYCLOTOMIC-RES", "Phi_d divides none of the cell polynomials")
        return witness, []
    if family == "lambert":
        k = integer(spec["k"], "Lambert stretch", 1)
        kind = spec["kind"]
        if kind not in {"ordinary", "signed", "signed_squarefree"}:
            raise ValueError("unknown Lambert family")
        if radix & (radix - 1):
            raise ValueError("these Lambert templates require a power-of-two observation radix")
        simple = "T-X-LAMBERT-SIMPLE"
        if kind in {"ordinary", "signed"}:
            accept("T-X-LAMBERT-DISJ", "GF-57", "disjunctivity")
        if kind == "signed" and k >= 3:
            accept("T-X-LAMBERT-DISJ", "GF-66", "nonnormality")
        threshold = {"ordinary": 3, "signed": 20, "signed_squarefree": 19}[kind]
        if k >= threshold:
            identifier = "GF-36" if kind == "ordinary" else "GF-188"
            accept(simple, identifier, "simple_nonnormality",
                   "Kernel-verified" if kind == "ordinary" else None)
        elif kind == "signed" and k == 3 and radix == 256:
            accept(simple, "GF-66", "simple_nonnormality", "Kernel-verified")
        else:
            reject(simple, f"{kind} needs k >= {threshold} for the general simple-nonnormality theorem")
        if radix == 2 and kind == "ordinary" and k in {2, 3, 4}:
            accept("T-C-LAMBERT-DPLUS", "GF-178", "strict_upper_discrepancy")
        if radix == 2 and kind == "signed" and k >= 16:
            accept("T-C-LAMBERT-DPLUS", "GF-69", "strict_upper_discrepancy")
        return {"stretch": k, "power_radix_exponent": radix.bit_length() - 1}, []
    if family == "mahler_reciprocal":
        integer(spec["m"], "Mahler parameter m", 3)
        accept("T-X-MAHLER", "GF-32", "K_b membership and nonnormality")
        return {}, []
    if family in {"sparse_radix", "dense_gauge"}:
        coefficient = integer(spec.get("coefficient", 1), "lacunary coefficient", 1)
        accept("T-X-KB-SPARSE", "GF-01", "K_b membership and nonnormality")
        source = DISCREPANCY_NOTE
        witness = {
            "canonical_value": "sum_{j>=1} coefficient*b^(-2^j)",
            "coefficient": coefficient,
            "integer_offset": int(family == "dense_gauge"),
        }
        if family == "dense_gauge":
            witness["gauge"] = "g_n=1; coefficients d_n+(b-1)"
        return witness, [{"id": "E8", "conclusion": "strong finite-state dimension zero",
             "source": source, "radix": radix, "evidence": "Paper proof"}]
    return {"canonical_value": "sum_{n>=1} mu(n)^2*b^(-n)"}, [
        {"id": "E8 squarefree indicator", "conclusion": "strong finite-state dimension zero",
         "source": ENTROPY_NOTE, "radix": radix, "evidence": "Paper proof"},
    ]


BBP_ZERO = (-8, 8, 4, 8, 2, 2, -1, 0)


def log_relation(rows, target):
    """Clear rational weights and compare positive rational products."""
    pairs = [(rational(x), rational(a)) for x, a in rows]
    if any(x <= 0 for x, _ in pairs) or target <= 0:
        raise ValueError("real logarithm arguments must be strictly positive")
    scale = lcm(*(a.denominator for _, a in pairs))
    powers = [int(a * scale) for _, a in pairs]
    work = target.denominator.bit_length() + target.numerator.bit_length()
    work *= scale
    work += sum(abs(k) * (x.numerator.bit_length() + x.denominator.bit_length())
                for (x, _), k in zip(pairs, powers))
    if work > 8000:
        raise ValueError("cleared log product exceeds the 8000-bit work bound")
    left = prod((x**k for (x, _), k in zip(pairs, powers)), start=Fraction(1))
    right = target**scale
    return {"equal": left == right, "weight_scale": scale, "integer_powers": powers,
            "left_product": left, "right_product": right}


def divisor_sum(n):
    return prod((p**(e + 1) - 1) // (p - 1) for p, e in factor(n).items())


def mobius_rows(limit, order, mode):
    rows = []
    for n in range(1, limit + 1):
        terms = {d: mobius(d) * (d * divisor_sum(n // d) if mode == "mobius_log" else 1)
                 for d in range(1, n + 1) if n % d == 0}
        rows.append({"exponent": n, "divisor_terms": terms,
                     "coefficient": Fraction(sum(terms.values()), n**order)})
    return rows


def rewrite(spec):
    rule = spec["rule"]
    source, kind, formal, prefixes = REWRITE_NOTE, "R", True, True
    equal, value, at, witness = True, None, None, {}
    barriers, failure = [], None
    if rule in {"product_log", "mobius_polylog", "mobius_log"}:
        fields(spec, "rule at degree " + ("r" if rule == "product_log" else "order"))
        at = rational(spec.get("at", "1/2"))
        if abs(at) >= 1:
            equal = None
            failure = "the special-value rule requires |t| < 1"
        degree = integer(spec.get("degree", 8), "degree", 1, 512)
        if rule == "product_log":
            r = integer(spec.get("r", 2), "r", 2)
            identity = "sum_{j>=0} log(P_r(t^(r^j))) = -log(1-t), P_r(v)=1+v+...+v^(r-1)"
            witness = {"r": r, "row_identity": "P_r(v)=(1-v^r)/(1-v)",
                       "chronological_coefficients": [Fraction(1, n) for n in range(1, degree + 1)]}
            convergence = "Finite products telescope; log rows are absolutely summable for |t| < 1."
        else:
            order = integer(spec.get("order", 1), "polylog order", 0, 4)
            if rule == "mobius_log":
                if order != 1:
                    raise ValueError("the Möbius log regrouping has order one")
                identity = "sum_d mu(d) F(t^d) = -log(1-t), F(v)=sum_{k>=1} -log(1-v^k)"
            else:
                identity = "sum_d mu(d)/d^s Li_s(t^d) = t"
                if equal:
                    value = at
            witness = {"order": order, "coefficients": mobius_rows(degree, order, rule)}
            convergence = "Divisor inversion proves each coefficient. Absolute convergence holds for |t| < 1 by geometric decay with polynomially many divisor terms."
        if rule != "mobius_polylog" and at == Fraction(1, 2):
            barriers = ["BA-10", "BA-37", "BA-52"]
    elif rule in {"log_relation", "bbp_slots", "telescoping"}:
        kind, prefixes = "S", False
        if rule == "log_relation":
            fields(spec, "rule logs target")
            target = rational(spec["target"])
            witness = log_relation(spec["logs"], target)
            equal = witness["equal"]
            if not equal:
                failure = "the cleared positive rational products differ"
            formal = None
            identity = "sum a_i log(x_i) = log(target)"
            convergence = "Finite positive-real logarithms; the cleared product has no branch ambiguity."
        elif rule == "bbp_slots":
            fields(spec, "rule left right order")
            source = SEARCH_NOTE
            order = integer(spec.get("order", 1), "BBP order", 1, 20)
            left, right = (rational_vector(spec[key]) for key in ("left", "right"))
            if len(left) != 8 or len(right) != 8:
                raise ValueError("the hexadecimal clock requires eight rational slots")
            difference = [a - b for a, b in zip(left, right)]
            multiplier = -difference[6]
            formal = not any(difference)
            equal = True if formal else (
                difference == [multiplier * a for a in BBP_ZERO] if order == 1 else None)
            if not equal:
                failure = ("slot difference is outside the first-order zero lattice over Q" if order == 1 else
                           "special-value comparison of distinct slot vectors is available only at order one")
            prefixes = formal
            at = Fraction(1, 16)
            witness = {"order": order, "difference": difference, "zero_vector": BBP_ZERO,
                       "candidate_multiplier": multiplier}
            identity = "C_s(a)=sum_{n>=0} 16^(-n) sum_{j=1}^8 a_j/(8n+j)^s"
            convergence = "The geometric clock gives absolute convergence. The value-kernel calculation covers only order one; identical vectors work at every supported order."
        else:
            fields(spec, "rule start degree")
            start = integer(spec.get("start", 1), "start", 1)
            length = integer(spec.get("degree", 8), "prefix length", 1, 512)
            value = Fraction(1, start)
            formal = None
            witness = {"prefix": value - Fraction(1, start + length),
                       "remaining_tail": Fraction(1, start + length)}
            identity = "sum_{n>=start} 1/(n(n+1)) = 1/start"
            convergence = "Positive summands; partial fractions telescope and the terminal 1/(n+1) tends to zero."
    elif rule in {"signed_lambert", "disjoint_lambert"}:
        fields(spec, "rule q degree squarefree")
        source = WAVE + "w1-lambert-closure-sol.md"
        q = integer(spec["q"], "Q", 2, 2**63)
        degree = integer(spec.get("degree", 8), "degree", 1, 512)
        squarefree = spec.get("squarefree", False)
        if type(squarefree) is not bool:
            raise ValueError("squarefree must be Boolean")
        at = Fraction(1, q)
        rows = []
        for n in range(1, degree + 1):
            # For the starred convention both Lambert sums use the same index mask.
            x = sum(1 for d in range(1, n + 1) if n % d == 0 and
                    (not squarefree or mobius(d) != 0))
            y = 2 * rows[n // 2 - 1]["ordinary"] if n % 2 == 0 else 0
            common = min(x, y)
            rows.append({"exponent": n, "ordinary": x, "twice_even": y,
                         "overlap": common, "positive": x - common,
                         "negative": y - common, "signed": x - y})
        witness = {"coefficients": rows, "squarefree": squarefree}
        identity = ("E_+(Q) = E(Q) - 2E(Q^2)" if rule == "signed_lambert" else
                    "E_+(Q) = P - M, with disjoint positive and negative exponent supports")
        convergence = "Termwise geometric expansions converge absolutely at 1/Q. Subtracting the coefficientwise minimum gives disjoint support."
    else:
        raise ValueError(f"unknown rewrite rule {rule!r}")
    if rule == "log_relation":
        evidence = "Finite certificate"
    elif rule == "bbp_slots" and not equal and order == 1:
        evidence = "Paper proof; External input (Baker)"
    else:
        evidence = "Paper proof"
    return {"status": "certified" if equal else "rejected", "rule": rule, "class": kind,
            "identity": identity, "evaluation_point": at, "value": value,
            "formal_series_equality": formal, "special_value_equality": equal,
            "chronological_prefixes_invariant": prefixes, "chronological_clock": "formal exponent",
            "convergence": convergence, "barriers": barriers, "source": source,
            "evidence": evidence, "witness": witness, "failed_hypothesis": failure}


def bit_positions(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def subset_sums(weights):
    sums = [0]
    for weight in weights:
        sums += [subtotal + weight for subtotal in sums]
    return sums


def taylor(n):
    return Fraction(1, n * 2**n)


def fractions_record(value, base):
    primes = factor(value.denominator)
    return {"value": value, "numerator": value.numerator, "denominator": value.denominator,
            "denominator_primes": primes, "odd_primes": {p: e for p, e in primes.items() if p != 2},
            "off_radix_primes": {p: e for p, e in primes.items() if base % p},
            "bit_width": abs(value.numerator).bit_length()}


class TermPool:
    """Finite indexed terms on a common integral scale."""

    def __init__(self, spec):
        self.base = integer(spec.get("radix", 2), "radix", 2)
        mode = spec.get("mode", "positive")
        if mode not in {"positive", "signed"}:
            raise ValueError("mode must be positive or signed")
        family = spec.get("family", "rational")
        if family == "rational":
            if "indices" in spec:
                raise ValueError("rational terms already supply their indices")
            rows = [(i, rational(x)) for i, x in spec["terms"]]
        elif family in {"ln2", "factorial"}:
            if "terms" in spec:
                raise ValueError("canonical Taylor and factorial terms only take indices")
            indices = [integer(i, "index", int(family == "ln2"), 512) for i in spec["indices"]]
            rows = [(i, taylor(i) if family == "ln2" else Fraction(1, factorial(i)))
                    for i in indices]
        else:
            raise ValueError("pool family must be rational, ln2, or factorial")
        if not 1 <= len(rows) <= 30:
            raise ValueError("the finite pool must have 1 to 30 terms")
        self.indices = tuple(sorted(integer(i, "index") for i, _ in rows))
        if len(set(self.indices)) != len(rows):
            raise ValueError("term indices must be distinct")
        self.terms = dict(rows)
        if mode == "positive" and any(x <= 0 for x in self.terms.values()):
            raise ValueError("positive mode requires strictly positive weights")
        self.full = (1 << len(rows)) - 1
        self.scale = lcm(*(x.denominator for x in self.terms.values()))
        self.weights = [int(self.terms[i] * self.scale) for i in self.indices]
        self.retention = {}
        allowed = set(factor(self.base))
        for raw_p, e in [(p, None) for p in spec.get("keep_primes", [])] + list(spec.get("retain", {}).items()):
            p = integer(int(raw_p) if isinstance(raw_p, str) else raw_p, "prime", 2)
            if factor(p) != {p: 1}:
                raise ValueError(f"{p} is not prime")
            allowed.add(p)
            if e is not None:
                self.retention[p] = integer(e, "retention depth")
        self.modulus = self.scale
        for p in allowed:
            self.modulus //= p**depth(self.modulus, p)

    def decode(self, mask):
        return tuple(self.indices[i] for i in bit_positions(mask))

    def mask(self, indices):
        indices = list(indices)
        for index in indices:
            integer(index, "selected index")
        if len(indices) != len(set(indices)) or set(indices) - self.terms.keys():
            raise ValueError("selected indices must be distinct members of the pool")
        return sum(1 << self.indices.index(index) for index in indices)

    def eligible(self, total):
        if total % self.modulus:
            return False
        reduced = self.scale // gcd(self.scale, total)
        return all(depth(reduced, p) == e for p, e in self.retention.items())

    def groups(self, available):
        active = list(bit_positions(available))
        split = len(active) // 2
        left, right = active[:split], active[split:]
        residues = defaultdict(list)
        for mask, total in enumerate(subset_sums([self.weights[i] for i in left])):
            residues[total % self.modulus].append((mask, total))
        examined = 0
        groups = []
        for high, subtotal in enumerate(subset_sums([self.weights[i] for i in right])):
            for low, total in residues[-subtotal % self.modulus]:
                examined += 1
                if examined > 250_000:
                    raise ValueError("subset search exceeded 250000 cancellation candidates")
                if (low or high) and self.eligible(total + subtotal):
                    mask = low | (high << split)
                    groups.append(sum(1 << active[i] for i in bit_positions(mask)))
        return sorted(groups, key=lambda mask: (mask.bit_length(), mask.bit_count(), self.decode(mask)))

    def describe(self, mask):
        indices = self.decode(mask)
        value = sum((self.terms[i] for i in indices), Fraction(0))
        total = int(self.scale * value)
        coords = []
        for prime, e in sorted(factor(self.scale).items()):
            depths = {i: depth(self.terms[i].denominator, prime) for i in indices}
            maximum = max(depths.values(), default=0)
            coords.append({"prime": prime, "scale_depth": e, "residue": total % prime**e,
                           "retained_depth": depth(value.denominator, prime),
                           "deepest_indices": [i for i in depths if maximum and depths[i] == maximum],
                           "deepest_indices_on_scale": [i for i in depths if depths[i] == e]})
        return dict(fractions_record(value, self.base), indices=indices,
                    completion_index=max(indices) if indices else None,
                    completion_delay=indices[-1] - indices[0] if indices else 0,
                    common_denominator=self.scale, scaled_numerator=total,
                    unwanted_modulus=self.modulus, crt_coordinates=coords,
                    required_depths=self.retention, eligible=self.eligible(total))

    def unfinished(self, available, groups):
        finished = 0
        for group in groups:
            finished |= group
        total = sum((self.terms[i] for i in self.decode(available)), Fraction(0))
        remaining = sum((self.terms[i] for i in self.decode(available ^ finished)), Fraction(0))
        before = fractions_record(total, self.base)
        after = fractions_record(remaining, self.base)
        return {"original_prefix": before, "unfinished": after,
                "unfinished_indices": self.decode(available ^ finished),
                "odd_denominator_preserved": before["odd_primes"] == after["odd_primes"],
                "off_radix_denominator_preserved": before["off_radix_primes"] == after["off_radix_primes"]}


POOL_FIELDS = "radix mode family terms indices keep_primes retain"


def cancel(spec):
    method = spec["method"]
    source = PARTITION_NOTE
    if method in {"rank_two", "log_relation"}:
        source = REWRITE_NOTE if method == "rank_two" else SEARCH_NOTE
        if method == "log_relation":
            fields(spec, "method logs target")
            witness = log_relation(spec["logs"], rational(spec["target"]))
        else:
            fields(spec, "method coefficients")
            coefficients = {int(k): rational(a) for k, a in spec["coefficients"].items()}
            for k in coefficients:
                integer(k, "log index", 1, 4096)
            if len(coefficients) != len(spec["coefficients"]) or any(a.denominator != 1 for a in coefficients.values()):
                raise ValueError("rank-two lattice requires distinct indices and integer coefficients")
            alpha, beta = coefficients.get(1, 0), coefficients.get(6, 0)
            basis = {1: alpha, 6: beta, 3: -beta, 2: -2 * beta}
            residual = {k: coefficients.get(k, 0) - basis.get(k, 0)
                        for k in sorted(coefficients.keys() | basis.keys())}
            equal = not any(residual.values())
            witness = {"equal": equal, "coordinates": [alpha, beta], "remainder": residual,
                       "log2_multiple": beta - alpha if equal else None,
                       "theorem_input": "Zsigmondy–Bang"}
        status = "certified" if witness["equal"] else "rejected"
    elif method == "mobius":
        fields(spec, "method order degree")
        source = REWRITE_NOTE
        order = integer(spec.get("order", 1), "polylog order", 0, 4)
        limit = integer(spec["degree"], "degree", 1, 512)
        witness = {"coefficients": mobius_rows(limit, order, "mobius_polylog")}
        status = "certified"
    elif method == "modular":
        fields(spec, "method moduli vectors target")
        moduli = [integer(q, "modulus", 2) for q in spec["moduli"]]
        rows = spec["vectors"]
        if not 1 <= len(rows) <= 16 or not 1 <= len(moduli) <= 16:
            raise ValueError("use 1 to 16 vectors and moduli")

        def residues(vector):
            if len(vector) != len(moduli):
                raise ValueError("each vector must have one entry per modulus")
            return tuple(integer(a, "residue", -100_000) % q for a, q in zip(vector, moduli))

        vectors, target = list(map(residues, rows)), residues(spec["target"])
        matches = []
        for count in range(1, len(vectors) + 1):
            for indices in combinations(range(len(vectors)), count):
                if tuple(sum(vectors[i][j] for i in indices) % q
                         for j, q in enumerate(moduli)) == target:
                    matches.append(indices)
        witness = {"matching_subsets": matches, "target_residues": target, "moduli": moduli}
        status = "certified" if matches else "rejected"
    elif method in {"prime_local", "crt"}:
        fields(spec, "method select required " + POOL_FIELDS)
        pool = TermPool(spec)
        if "select" in spec:
            if "required" in spec:
                raise ValueError("select cannot be combined with required indices")
            chosen = pool.mask(spec["select"])
            if not chosen:
                raise ValueError("select at least one term")
            row = pool.describe(chosen)
            witness = {"tested_subset": row}
            status = "certified" if row["eligible"] else "rejected"
        else:
            required = pool.mask(spec.get("required", []))
            matches = [mask for mask in pool.groups(pool.full) if mask & required == required]
            witness = {"eligible_count": len(matches),
                       "first_eligible_subset": pool.describe(matches[0]) if matches else None,
                       "full_pool": pool.describe(pool.full)}
            status = "certified" if matches else "rejected"
    else:
        raise ValueError(f"unknown cancellation method {method!r}")
    if method == "rank_two" and status == "rejected":
        evidence = "Paper proof; External input (Zsigmondy–Bang)"
    else:
        evidence = "Finite certificate"
    return {"status": status, "method": method, "source": source, "witness": witness,
            "evidence": evidence}


def ray_group(spec):
    fields(spec, "method odd cutoff")
    cutoff = integer(spec["cutoff"], "cutoff", 1, 512)
    odd = integer(spec["odd"], "odd ray parameter", 1, cutoff)
    if odd % 2 == 0:
        raise ValueError("the binary ray parameter must be odd")
    values = {}
    groups = []
    m, state = odd, 1
    while m <= cutoff:
        values[m] = taylor(m)
        if odd == 1:
            groups.append(dict(fractions_record(values[m], 2), indices=[m],
                               weights=[1], completion_index=m, completion_delay=0))
        elif m > odd:
            new_state = (pow(2, m // 2 + 1, odd) * state + 1) % odd
            if 2 * new_state > odd:
                new_state -= odd
            amount = state * values[m // 2] + (1 - new_state) * values[m]
            groups.append(dict(fractions_record(amount, 2), indices=[m // 2, m],
                               weights=[state, 1 - new_state], completion_index=m,
                               completion_delay=m // 2))
            state = new_state
        m *= 2
    unfinished = state * values[m // 2] if odd > 1 else Fraction(0)
    original = fractions_record(sum(values.values(), Fraction(0)), 2)
    open_record = fractions_record(unfinished, 2)
    balance_ok = sum((row["value"] for row in groups), unfinished) == original["value"]
    dyadic_ok = all(not row["odd_primes"] for row in groups)
    return {"status": "certified" if (balance_ok and dyadic_ok) else "rejected",
            "groups": groups, "original_prefix": original,
            "unfinished": open_record,
            "unfinished_weight": state if odd > 1 else 0,
            "unfinished_completion_index": m if odd > 1 and state else None,
            "odd_denominator_preserved": original["odd_primes"] == open_record["odd_primes"],
            "balance": balance_ok,
            "source": SHELL_NOTE + "#33-the-ray-transducer-theorem-b2", "evidence": "Finite certificate"}


def factorial_group(spec):
    fields(spec, "method coefficients mode")
    mode = spec.get("mode", "positive")
    if mode not in {"positive", "signed"}:
        raise ValueError("mode must be positive or signed")
    terms = {}
    for i, a in spec["coefficients"]:
        i = integer(i, "factorial index", 0, 512)
        a = integer(a, "factorial weight", -100_000)
        if i in terms or a == 0 or (mode == "positive" and a != 1):
            raise ValueError("use distinct indices and nonzero weights (all +1 in positive mode)")
        terms[i] = a
    if not terms:
        raise ValueError("supply at least one factorial index")
    m = max(terms)
    odd = m // (m & -m) if m else 1
    value = sum((Fraction(a, factorial(i)) for i, a in terms.items()), Fraction(0))
    result = fractions_record(value, 2)
    return {"status": "rejected" if result["odd_primes"] else "certified",
            "group": result, "max_index": m, "leading_weight": terms[m],
            "required_leading_divisor": odd, "leading_divisibility": terms[m] % odd == 0,
            "SY-15_applies": mode == "positive" and m >= 3,
            "source": SHELL_NOTE + "#5-factorial-series", "evidence": "Finite certificate"}


def group(spec):
    method = spec.get("method", "subset")
    if method == "ray":
        return ray_group(spec)
    if method == "factorial":
        return factorial_group(spec)
    if method != "subset":
        raise ValueError(f"unknown grouping method {method!r}")
    fields(spec, "method select required limit " + POOL_FIELDS)
    pool = TermPool(spec)
    if "select" in spec:
        if "required" in spec or "limit" in spec:
            raise ValueError("select cannot be combined with subset search filters")
        selected = pool.mask(spec["select"])
        if not selected:
            raise ValueError("select at least one term")
        masks = [selected]
        count = int(pool.describe(selected)["eligible"])
    else:
        required = pool.mask(spec.get("required", []))
        limit = integer(spec.get("limit", 16), "report limit", 1, 128)
        eligible = [mask for mask in pool.groups(pool.full) if mask & required == required]
        masks = eligible[:limit]
        count = len(eligible)
    rows = [dict(pool.describe(mask), **pool.unfinished(pool.full, [mask])) for mask in masks]
    return {"status": "certified" if count else "rejected", "eligible_count": count,
            "groups": rows, "source": PARTITION_NOTE, "evidence": "Finite certificate"}


def partition(spec):
    fields(spec, "objective required cutoff max_delay max_width " + POOL_FIELDS)
    pool = TermPool(spec)
    objective = spec.get("objective", "delay")
    if objective not in {"delay", "cover", "mass"}:
        raise ValueError("partition objective must be delay, cover, or mass")
    cutoff = integer(spec.get("cutoff", max(pool.indices)), "cutoff")
    available = pool.mask(i for i in pool.indices if i <= cutoff)
    required = pool.mask(spec.get("required", [] if objective == "mass" else pool.decode(available)))
    if required & available != required:
        raise ValueError("required terms must be available at the observation cutoff")
    max_delay = integer(spec.get("max_delay", cutoff), "maximum delay")
    max_width = spec.get("max_width")
    if max_width is not None:
        max_width = integer(max_width, "maximum numerator width")
    by_position = defaultdict(list)
    span, mass = {}, {}
    for mask in pool.groups(available):
        indices = pool.decode(mask)
        delay = indices[-1] - indices[0]
        width = abs(sum((pool.terms[i] for i in indices), Fraction(0)).numerator).bit_length()
        if delay <= max_delay and (max_width is None or width <= max_width):
            span[mask] = delay
            mass[mask] = sum(abs(pool.weights[i]) for i in bit_positions(mask))
            for position in bit_positions(mask):
                by_position[position].append(mask)

    states = 0

    @cache
    def solve(remaining):
        nonlocal states
        states += 1
        if states > 250_000:
            raise ValueError("partition search exceeded 250000 states")
        focus = remaining if objective == "mass" else remaining & required
        if not focus:
            return 0, ()
        bit = focus & -focus
        candidates = []
        if objective == "mass" and not bit & required:
            candidates.append(solve(remaining ^ bit))
        for mask in by_position[bit.bit_length() - 1]:
            if mask & remaining != mask:
                continue
            tail = solve(remaining ^ mask)
            if tail is not None:
                score = tail[0] - mass[mask] if objective == "mass" else max(tail[0], span[mask])
                candidates.append((score, (mask,) + tail[1]))
        feasible = [candidate for candidate in candidates if candidate is not None]
        return min(feasible, default=None)

    optimum = solve(available)
    greedy = []
    unused = available
    for position in bit_positions(available if objective == "mass" else required):
        bit = 1 << position
        if not unused & bit:
            continue
        mask = next((mask for mask in by_position[position] if mask & unused == mask), None)
        if mask is not None:
            greedy.append(mask)
            unused ^= mask
        elif bit & required:
            greedy = None
            break
        else:
            unused ^= bit

    def summarize(choice):
        if choice is None:
            return None
        groups = [pool.describe(mask) for mask in choice]
        remainder = pool.unfinished(available, choice)
        return {"groups": groups, "max_delay": max((row["completion_delay"] for row in groups), default=0),
                "unfinished_absolute_mass": sum((abs(pool.terms[i]) for i in
                                                 remainder["unfinished_indices"]), Fraction(0)),
                **remainder}

    return {"status": "certified" if optimum is not None else "rejected",
            "objective": objective, "cutoff": cutoff, "required_indices": pool.decode(required),
            "global": summarize(optimum[1]) if optimum is not None else None,
            "greedy": summarize(greedy), "eligible_groups": len(span), "search_states": states,
            "source": PARTITION_NOTE + "#d2d3-exact-cover-and-competing-completion-objectives",
            "evidence": "Finite certificate"}


def orbit(value, base, start, count):
    numerator, denominator = value.numerator, value.denominator
    numerator = numerator * pow(base, start, denominator) % denominator
    for _ in range(count):
        yield Fraction(numerator, denominator)
        numerator = numerator * base % denominator


def discrepancy(points):
    points = sorted(points)
    low = high = Fraction(0)
    count = len(points)
    for i, point in enumerate(points):
        low = min(low, Fraction(i, count) - point)
        high = max(high, Fraction(i + 1, count) - point)
    return high - low


def square_root_bound(square, scale):
    numerator = square.numerator * scale**2
    root = isqrt(numerator // square.denominator)
    return Fraction(root + (root**2 * square.denominator < numerator), scale)


def discrepancy_budget(spec):
    fields(spec, "method radix samples")
    base = integer(spec.get("radix", 2), "radix", 2)
    rows = []
    for sample in spec["samples"]:
        fields(sample, "n start y components cutoff remainder tail_bound near_shifts")
        n = integer(sample["n"], "sample size", 1, 20_000)
        start = integer(sample.get("start", 0), "first shift", 0, 1_000_000)
        y = rational(sample["y"])
        parts = rational_vector(sample.get("components", []))
        cutoff = integer(sample.get("cutoff", len(parts)), "component cutoff", 0, len(parts))
        if len(parts) > 128:
            raise ValueError("at most 128 finite components per sample")
        head, remaining = parts[:cutoff], parts[cutoff:]
        remainder = rational(sample.get("remainder", 0)) + sum(remaining)

        def measure(x):
            return discrepancy(orbit(x, base, start, n))

        y_disc = measure(y)
        head_disc = measure(y + sum(head))
        tail_cost = 1 - measure(remainder)
        costs = [1 - measure(part) for part in head]
        observed = measure(y + sum(parts) + rational(sample.get("remainder", 0)))
        row = {"n": n, "start": start, "cutoff": cutoff, "D_y": y_disc,
               "D_head": head_disc, "D_sum": observed, "component_costs": costs,
               "tail_cost": tail_cost, "termwise_budget": min(1, y_disc + sum(costs) + tail_cost),
               "grouped_head_budget": min(1, head_disc + tail_cost)}
        if "tail_bound" in sample:
            bound = rational(sample["tail_bound"])
            if bound < abs(remainder):
                raise ValueError("supplied absolute tail bound is smaller than the exact remainder")
            m = integer(sample.get("near_shifts", n), "near shifts", 1, n)
            row["real_tail_cost_bound"] = min(1, Fraction(n - m, n) +
                                              base**start * (base**(m - 1) - 1) * bound)
        elif "near_shifts" in sample:
            raise ValueError("near_shifts requires tail_bound")
        rows.append(row)
    if not rows:
        raise ValueError("supply at least one discrepancy sample")
    return {"status": "certified", "samples": rows, "source": DISCREPANCY_NOTE,
            "theorems": ["SY-04", "OP-05", "E4"], "evidence": "Finite certificate"}


def residual(spec):
    method = spec["method"]
    if method == "discrepancy":
        return discrepancy_budget(spec)
    if method == "entropy":
        fields(spec, "method radix dim_y_lower Dim_z_upper width precision")
        base = integer(spec.get("radix", 2), "radix", 2)
        lower = unit(spec["dim_y_lower"])
        upper = unit(spec["Dim_z_upper"])
        width = integer(spec.get("width", 3), "word width", 1, 256)
        scale = integer(spec.get("precision", 10_000), "sqrt denominator", 1, 1_000_000)
        # ln(2) < 7/10 follows by summing atanh(1/3) with a geometric tail.
        log_bound = Fraction(7, 10) * (base - 1).bit_length()
        floor = max(0, lower - upper)
        tv_square = Fraction(width * (1 - floor) * log_bound, 2)
        tv = min(1, square_root_bound(tv_square, scale))
        cylinder = Fraction(1, base**width)
        return {"status": "conditional", "dimension_floor": floor,
                "ln_radix_upper_bound": log_bound, "pinsker_squared_bound": tv_square,
                "limiting_word_law_tv_upper_bound": tv,
                "word_frequency_floor": max(0, cylinder - tv),
                "limsup_discrepancy_upper_bound": min(1, tv + 2 * cylinder),
                "source": ENTROPY_NOTE, "theorem": "E5", "evidence": "Conditional"}
    if method == "packing":
        fields(spec, "method gamma tails strict")
        gamma = unit(spec["gamma"])
        if gamma == 0 or len(spec["tails"]) < 2:
            raise ValueError("packing needs positive separation and at least two distinct tails")
        uppers = {key: unit(value) for key, value in spec["tails"].items()}
        strict = set(spec.get("strict", []))
        if strict - uppers.keys() or any(uppers[key] == 0 for key in strict):
            raise ValueError("strict bounds require known tail names and positive upper bounds")
        violations = []
        for a, b in combinations(uppers, 2):
            total = uppers[a] + uppers[b]
            if total < gamma or (total == gamma and (a in strict or b in strict)):
                violations.append([a, b])
        return {"status": "rejected" if violations else "necessary_condition_passed",
                "gamma": gamma, "strict_radius": Fraction(gamma, 2), "violating_pairs": violations,
                "other_tail_lower_bounds": {key: max(0, gamma - value) for key, value in uppers.items()},
                "premise": "The indexed tails are distinct and every pairwise difference has lower dimension at least gamma.",
                "source": DISCREPANCY_NOTE, "theorem": "E7", "evidence": "Conditional"}
    if method == "window":
        fields(spec, "method radix start n width remainder dictionary")
        base = integer(spec.get("radix", 2), "radix", 2)
        start = integer(spec.get("start", 0), "first shift", 0, 1_000_000)
        n = integer(spec["n"], "sample size", 1, 20_000)
        width = integer(spec["width"], "word width", 1, 64)
        size = base**width
        dictionary = {integer(word, "dictionary word", 0, size - 1) for word in spec["dictionary"]}
        remainder = rational(spec["remainder"])
        counts = defaultdict(int)
        for phase in orbit(remainder, base, start, n):
            counts[(phase * size).__floor__()] += 1
        bad = Fraction(sum(count for word, count in counts.items() if word not in dictionary), n)
        tv = Fraction(sum(abs(Fraction(count, n) - Fraction(1, size)) for count in counts.values())
                      + Fraction(size - len(counts), size), 2)
        return {"status": "certified", "start": start, "n": n, "word_counts": dict(counts),
                "outside_dictionary_mass": bad, "uniform_tv": tv,
                "source": DISCREPANCY_NOTE, "theorem": "GF-192 local word-law input",
                "evidence": "Finite certificate"}
    raise ValueError(f"unknown residual method {method!r}")


def reduced_rows(rows, columns):
    """RREF with a designated coefficient block, leaving any RHS unpivoted."""
    matrix = [list(map(Fraction, row)) for row in rows]
    pivots = []
    for col in range(columns):
        rank = len(pivots)
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i][col]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        row = matrix[rank]
        matrix[rank] = row = [Fraction(value, row[col]) for value in row]
        for i, other in enumerate(matrix):
            if i != rank and other[col]:
                matrix[i] = [a - other[col] * b for a, b in zip(other, row)]
        pivots.append(col)
    return matrix, pivots


def column_rank(rows, columns):
    return len(reduced_rows([[row[i] for i in columns] for row in rows], len(columns))[1])


def solve_columns(rows, rhs, columns, nonzero_row=None):
    matrix, pivots = reduced_rows(
        [[row[i] for i in columns] + [value] for row, value in zip(rows, rhs)], len(columns))
    if any(row[-1] for row in matrix[len(pivots):]):
        return None
    solution = [Fraction(0)] * len(columns)
    for row, pivot in zip(matrix, pivots):
        solution[pivot] = row[-1]
    if nonzero_row is None:
        return solution
    linear = [nonzero_row[i] for i in columns]
    if sum(a * b for a, b in zip(solution, linear)):
        return solution
    for j in sorted(set(range(len(columns))) - set(pivots)):
        if linear[j] != sum(linear[p] * row[j] for p, row in zip(pivots, matrix)):
            solution[j] = Fraction(1)
            for p, row in zip(pivots, matrix):
                solution[p] -= row[j]
            return solution
    return None


def prime_key(key):
    if isinstance(key, str) and re.fullmatch(r"[1-9][0-9]{0,5}", key):
        key = int(key)
    p = integer(key, "prime", 2)
    if factor(p) != {p: 1}:
        raise ValueError(f"{p} is not prime")
    return p


def exponent_vector(target):
    if target == "ln 2":
        return {2: Fraction(1)}
    if not isinstance(target, dict):
        raise ValueError("target must be 'ln 2' or a prime-exponent object")
    if len(target) > 32:
        raise ValueError("use at most 32 target primes")
    values = {}
    for key, value in target.items():
        p = prime_key(key)
        if p in values:
            raise ValueError("target primes must be distinct")
        values[p] = rational(value)
    return {p: a for p, a in values.items() if a}


def node_vector(values):
    nodes = rational_vector(values)
    if not 1 <= len(nodes) <= 16 or any(not 0 < abs(x) < 1 for x in nodes):
        raise ValueError("use 1 to 16 nodes with 0 < |x| < 1")
    return nodes


def active_nodes(nodes, coefficients):
    if len(nodes) != len(coefficients):
        raise ValueError("one coefficient per node is required")
    weights = defaultdict(Fraction)
    for x, a in zip(nodes, coefficients):
        weights[x] += a
    return [(x, a) for x, a in weights.items() if a]


def log_system(nodes, target):
    factors = [(factor((1 + x).numerator), factor(x.denominator)) for x in nodes]
    primes = sorted(set(target).union(*(num.keys() | den.keys() for num, den in factors)))
    return primes, [[num.get(p, 0) - den.get(p, 0) for num, den in factors] for p in primes]


def log_tail(rows, cutoffs):
    return sum((Fraction(abs(a) * abs(x)**(m + 1), (m + 1) * (1 - abs(x)))
                for (x, a), m in zip(rows, cutoffs)), Fraction(0))


@cache
def log_near_one(value, terms):
    """Enclose ln(value) for 1 <= value <= 2 using the positive atanh series."""
    z = Fraction(value - 1, value + 1)
    power = 2 * z
    square = z * z
    prefix = Fraction(0)
    for j in range(terms):
        prefix += Fraction(power, 2 * j + 1)
        power *= square
    return prefix, prefix + Fraction(power, (2 * terms + 1) * (1 - square))


def log_integer(n, terms):
    bits = n.bit_length() - 1
    low, high = log_near_one(Fraction(n, 1 << bits), terms)
    ln2_low, ln2_high = log_near_one(2, terms)
    return low + bits * ln2_low, high + bits * ln2_high


def target_enclosure(target, terms):
    lower = upper = Fraction(0)
    scale = 1 << (4 * terms)
    for p, exponent in target.items():
        lo, hi = log_integer(p, terms)
        endpoints = [Fraction((lo * scale).__floor__(), scale) * exponent,
                     Fraction((hi * scale).__ceil__(), scale) * exponent]
        lower += min(endpoints)
        upper += max(endpoints)
    return lower, upper


def logarithm_prefix(x, cutoff):
    power = -x
    total = Fraction(0)
    for k in range(1, cutoff + 1):
        total -= Fraction(power, k)
        power *= -x
    return total


def zero_target_separation(rows, h):
    """Prove all subsequent remainders nonzero, on both cutoff parities."""
    radius = max(abs(x) for x, _ in rows)
    dominant = [(x, a) for x, a in rows if abs(x) == radius]
    smaller = [(x, a) for x, a in rows if abs(x) < radius]
    ratios = [(Fraction(abs(x), radius), Fraction(abs(a), 1 - abs(x))) for x, a in smaller]
    if any((h + 3) * ratio > h + 2 for ratio, _ in ratios):
        return False
    smaller_error = sum(a * ratio**(h + 1) for ratio, a in ratios)
    mass = sum(abs(a) for _, a in dominant)
    first_error = Fraction(mass * radius, (1 - radius)**2 * (h + 2))
    second_error = Fraction(2 * mass * radius**2, (1 - radius)**3 * (h + 3))
    for sign in (-1, 1):
        weighted = [(x, a if x > 0 else sign * a) for x, a in dominant]
        at_one = sum(Fraction(a, 1 + x) for x, a in weighted)
        if at_one:
            if abs(at_one) <= first_error + smaller_error:
                return False
        else:
            slope = sum(Fraction(-a * x, (1 + x)**2) for x, a in weighted)
            if abs(slope) <= second_error + (h + 2) * smaller_error:
                return False
    return True


def band_certificate(rows, target, tolerance, cap):
    lower, upper = target_enclosure(target, 128)
    separation = max(lower, -upper, 0)
    powers = [x for x, _ in rows]
    running = partial = Fraction(0)
    zeros, prefixes = [], []
    no_future_zeros_from = None
    node_scale_bits = lcm(*(x.denominator for x, _ in rows)).bit_length()
    cap = min(cap, max(1, 10_000 // node_scale_bits))
    for h in range(1, cap + 1):
        moment = sum(a * power for (_, a), power in zip(rows, powers))
        running += Fraction((-1)**(h - 1) * moment, h)
        powers = [power * x for (x, _), power in zip(rows, powers)]
        tail = sum((Fraction(abs(a * power), (h + 1) * (1 - abs(x)))
                    for (x, a), power in zip(rows, powers)), Fraction(0))
        prefixes.append(running)
        if running:
            partial += Fraction(1, h * (h + 1))
        else:
            zeros.append(h)
        if no_future_zeros_from is None and (tail < separation or
                (not target and rows and zero_target_separation(rows, h))):
            no_future_zeros_from = h
        remainder = Fraction(1, h + 1)
        if remainder < tolerance and (no_future_zeros_from is not None or not rows):
            break
    alpha = partial + remainder if no_future_zeros_from is not None else None
    if not rows:
        alpha = Fraction(0)
    tolerance_met = remainder < tolerance
    excluded = sorted({p for x, _ in rows for p in factor(x.denominator) if p != 2})
    full_established = alpha is not None and not excluded
    return {"status": "verified" if alpha is not None else "unsupported",
            "reason_kind": None if alpha is not None else "no_checker",
            "K0": h, "prefixes": prefixes, "zero_bands": zeros,
            "partial_rate": partial, "band_tail_bound": remainder,
            "tolerance_met": tolerance_met, "log_tail_bound": tail,
            "target_log_enclosure": [lower, upper], "nonzero_from": no_future_zeros_from,
            "alpha": alpha, "good_prime_rate": alpha,
            "full_odd_rate": alpha if full_established else None,
            "full_odd_rate_established": full_established,
            "full_odd_rate_reason": "exceptional_primes" if (alpha is not None and excluded) else None,
            "alpha_enclosure": [alpha, alpha] if alpha is not None
            else [partial, partial + remainder],
            "excluded_odd_node_primes": excluded,
            "scope": ("Asymptotic rate per common index for good odd primes; full odd rate for dyadic nodes. "
                      "Non-radix node denominator primes (e.g. p = 3 for atanh(1/3) in base 2, v_3(den) = M + r "
                      "per R1-Sol EF-C1) can add linear denominator growth outside the band rate."),
            "asymptotic_input": "Prime number theorem (External input)"}


def moments(spec):
    fields(spec, "nodes coefficients target order exact_order tolerance max_prefix")
    nodes = node_vector(spec["nodes"])
    order = integer(spec.get("order", 0), "moment order", 0, 16)
    exact_order = spec.get("exact_order", False)
    if type(exact_order) is not bool:
        raise ValueError("exact_order must be Boolean")
    target = exponent_vector(spec.get("target", "ln 2"))
    tolerance = unit(spec.get("tolerance", "1/32"))
    if not tolerance:
        raise ValueError("band tail tolerance must be positive")
    cap = integer(spec.get("max_prefix", 512), "band prefix cap", 1, 1024)
    coefficients = rational_vector(spec["coefficients"]) if "coefficients" in spec else None
    if coefficients is None and len(set(nodes)) != len(nodes):
        raise ValueError("support search requires distinct nodes")
    try:
        primes, valuations = log_system(nodes, target)
    except SearchLimit as error:
        return {"status": "unsupported", "reason_kind": "no_checker", "reason": str(error)}
    power_rows = [[x**j for x in nodes] for j in range(1, order + 2)]
    matrix = valuations + power_rows[:order]
    rhs = [target.get(p, 0) for p in primes] + [0] * order
    columns = tuple(range(len(nodes)))
    _, pivots = reduced_rows(matrix, len(nodes))
    reduced, _ = reduced_rows([row + [v] for row, v in zip(matrix, rhs)], len(nodes))
    consistent = not any(row[-1] for row in reduced[len(pivots):])
    report = {"source": MOMENT_NOTE, "evidence": "Finite certificate", "nodes": nodes,
              "target_prime_exponents": target, "prime_rows": dict(zip(primes, valuations)),
              "prime_rank": column_rank(valuations, columns),
              "vandermonde_rank": column_rank(power_rows[:order], columns),
              "system_rank": len(pivots), "augmented_rank": len(pivots) + int(not consistent)}
    if coefficients is None:
        minimum = order + 1 if target or exact_order else 0
        nonzero_row = power_rows[-1] if exact_order else None
        full_solution = solve_columns(matrix, rhs, columns, nonzero_row) if consistent else None
        if full_solution is None:
            return dict(report, status="rejected", reason_kind="hypothesis_failed",
                        reason="No solution meets the requested moment and target equations.")
        if len(columns) > 12:
            return dict(report, status="unsupported", reason_kind="no_checker",
                        reason="Minimum support search is bounded to 12 nodes.")
        for size in range(minimum, len(columns) + 1):
            for subset in combinations(columns, size):
                solution = solve_columns(matrix, rhs, subset, nonzero_row)
                if solution is not None:
                    coefficients = [Fraction(0)] * len(nodes)
                    for i, a in zip(subset, solution):
                        coefficients[i] = a
                    break
            if coefficients is not None:
                break
        report["minimum_support"] = sum(a != 0 for a in coefficients)
    rows = active_nodes(nodes, coefficients)
    observed = {p: sum(a * value for a, value in zip(coefficients, row))
                for p, row in zip(primes, valuations)}
    values = [sum((a * x**j for x, a in rows), Fraction(0))
              for j in range(1, max(order + 1, len(rows)) + 1)]
    first = next((j for j, v in enumerate(values, 1) if v), None)
    actual = None if first is None else first - 1
    identity = all(observed[p] == target.get(p, 0) for p in primes)
    matches_order = (actual == order if exact_order else actual is None or actual >= order)
    report.update(coefficients=coefficients, support=len(rows), prime_exponents=observed,
                  identity_verified=identity, moments=values, vanishing_order=actual,
                  identically_zero_series=not rows, order_verified=matches_order)
    if not identity or not matches_order:
        return dict(report, status="rejected", reason_kind="hypothesis_failed",
                    reason="The supplied coefficients failed the target or moment equations.")
    bands = band_certificate(rows, target, tolerance, cap)
    report["bands"] = bands
    if bands["status"] == "unsupported" or not bands["tolerance_met"]:
        return dict(report, status="unsupported", reason_kind="no_checker",
                    reason="The band prefix cap did not certify the exact rate and requested tail tolerance.")
    return dict(report, status="verified")


LOG_PRESETS = {
    "Taylor": (("-1/2",), (-1,)),
    "CC-01": (("-1/4", "1/8"), (-2, 1)),
    "I3": (("-3/128", "-11/256", "383/8192"), (-1, -9, 6)),
    "I5": (("-3/128", "-23/2048", "491/16384"), (-10, -9, 12)),
    "W1-E-Sol": (("-1/64", "-1/16", "3/32", "-1/8", "1/8"), (44, -2, 2, -46, -43)),
    "W1-EF-Sonnet-K1": (("1/8", "-5/32", "-1/4"), (-19, 20, -22)),
    "W1-EF-Sonnet-K2": (("-13/256", "1/8", "-5/32", "-1/4"),
                       ("-25856/85", "8081/85", "43716/85", "-3606/17")),
    "W1-EF-Sonnet-K3": (("-13/256", "139/2048", "1/8", "-5/32", "-1/4"),
                       ("-75860833024/12229035", "8534228992/2445807", "-427250731/239785",
                        "3500788268/940695", "-63307782/62713")),
}


def template_verdicts(preset, rows):
    templates = ("LS-01", "ST-01", "CC-37", "CR-01")
    nonunit = [x for x, _ in rows if abs(x.numerator) != 1]
    if nonunit:
        reason = ("A reduced node numerator is not ±1. Its powers introduce an exponent-dependent "
                  "numerator in the submitted series.")
        return {key: {"status": "rejected", "reason_kind": "hypothesis_failed", "reason": reason,
                      "obstructing_nodes": nonunit} for key in templates}
    if preset == "Taylor":
        reasons = (
            "The complete index set is not smooth over a fixed finite prime set.",
            "The complete series uses infinitely many rays; the single ray m=1 has Stoneham form.",
            "The complete series has no fixed cofactor bound; fixed-width binary heads have CC-37 form.",
            "The complete series uses infinitely many rays; fixed finite p-ray heads can be tested with protect.",
        )
    elif preset == "CC-01":
        reasons = (
            "The periodic signed coefficient mask is outside the smooth-index localized sum.",
            "The periodic coefficient mask supplies no fixed Stoneham polynomial.",
            "The periodic signed mask is not a fixed-width Taylor restriction.",
            "The complete signed mask uses infinitely many ray seeds for every fixed p.",
        )
    else:
        return {key: {"status": "unsupported", "reason_kind": "no_checker",
                      "reason": "Unit numerators alone do not furnish the required index or ray representation."}
                for key in templates}
    return {key: {"status": "rejected", "reason_kind": "hypothesis_failed", "reason": reason}
            for key, reason in zip(templates, reasons)}


def binary_period(odd, known_primes):
    remaining, period = odd, 1
    for p in sorted(known_primes - {2}):
        e = depth(remaining, p)
        if e:
            modulus = p**e
            remaining //= modulus
            local = (p - 1) * p**(e - 1)
            for q in factor(p - 1).keys() | {p}:
                while local % q == 0 and pow(2, local // q, modulus) == 1:
                    local //= q
            period = lcm(period, local)
    if remaining != 1:
        raise AssertionError("prefix denominator contains a prime outside its exact scale")
    return period


def precision_bits(error):
    if error == 0:
        return None
    bits = error.denominator.bit_length() - error.numerator.bit_length()
    threshold = Fraction(2)**(-bits)
    return bits - int(error > threshold)


def odd_log_enclosure(odd):
    e = odd.bit_length() - 1
    if odd == 1 << e:
        return [e * bound for bound in log_near_one(2, 16)]
    # Enclose the normalized integer on a fixed dyadic grid before applying log.
    scale = 1 << 48
    rounded, rest = divmod(odd * scale, 1 << e)
    low = log_near_one(Fraction(rounded, scale), 16)[0]
    high = log_near_one(Fraction(rounded + bool(rest), scale), 16)[1]
    ln2_low, ln2_high = log_near_one(2, 16)
    return [low + e * ln2_low, high + e * ln2_high]


def frontier_row(representation, n, shift, mode, orbit_metric):
    if isinstance(representation, str):
        preset = label = representation
        if preset not in LOG_PRESETS:
            raise ValueError(f"unknown frontier preset {preset!r}")
        nodes, weights = LOG_PRESETS[preset]
    else:
        fields(representation, "name nodes coefficients")
        preset, label = None, representation["name"]
        if not isinstance(label, str) or not label:
            raise ValueError("a custom representation requires a nonempty name")
        nodes, weights = representation["nodes"], representation["coefficients"]
    rows = active_nodes(node_vector(nodes), rational_vector(weights))
    nodes, weights = zip(*rows) if rows else ((), ())
    templates = template_verdicts(preset, rows)
    report = {"name": label, "template_compatibility": templates}
    try:
        primes, valuations = log_system(nodes, {2: 1})
        if any(sum(a * v for a, v in zip(weights, row)) != int(p == 2)
               for p, row in zip(primes, valuations)):
            return dict(report, status="rejected", reason_kind="hypothesis_failed",
                        reason="The representation fails the prime-exponent equations for ln 2.")
        node_scale = lcm(*(x.denominator for x in nodes))
        coefficient_scale = lcm(*(a.denominator for a in weights))
        # Cap denominator growth and JSON integer field sizes on the exact path.
        cap = min(512, 10_000 // node_scale.bit_length())

        def cutoffs(clock):
            return [clock // 2, clock // 3] if preset == "CC-01" else [clock] * len(rows)

        def tail(clock):
            if preset == "CC-01":
                return Fraction(4, (clock + 1) * 2**clock)
            return log_tail(rows, cutoffs(clock))

        clock = n
        if mode == "bit_budget":
            threshold = Fraction(1, 2**n)
            if tail(cap) > threshold:
                raise SearchLimit("the clock cap cannot certify the requested bit budget")
            left, right = 0, cap
            while left < right:
                mid = (left + right) // 2
                if tail(mid) <= threshold:
                    right = mid
                else:
                    left = mid + 1
            clock = left
        if clock > cap:
            raise SearchLimit("prefix exceeds the supported clock or denominator growth")
        cuts = cutoffs(clock)
        value = sum(a * logarithm_prefix(x, m) for (x, a), m in zip(rows, cuts))
        low, high = log_near_one(2, 256)
        error = min(tail(clock), max(abs(low - value), abs(high - value)))
        denominator = value.denominator
        two = depth(denominator, 2)
        odd = denominator >> two
        period_or_support = len(rows)
        if orbit_metric == "period":
            known_primes = factor(coefficient_scale).keys() | factor(node_scale).keys()
            known_primes.update(p for k in range(1, max(cuts) + 1) for p in factor(k))
            period_or_support = binary_period(odd, known_primes)
    except SearchLimit as error:
        return dict(report, status="unsupported", reason_kind="no_checker", reason=str(error))
    bits = precision_bits(error)
    quadruple = [odd.bit_length(), max(0, two - shift), bits, period_or_support]
    return dict(report, status="verified", prefix=value, clock=clock, cutoffs=cuts,
                shift=shift, odd_denominator=odd, ln_q_enclosure=odd_log_enclosure(odd),
                error_bound=error, odd_denom_bits=quadruple[0], shifted_2adic_depth=quadruple[1],
                guaranteed_precision_bits=bits, period_or_support=period_or_support,
                quadruple=quadruple)


def frontier(spec):
    fields(spec, "representations N shift mode odd_metric orbit_metric")
    n = integer(spec["N"], "N", 1, 512)
    shift = integer(spec.get("shift", n), "binary shift", 0, 512)
    mode = spec.get("mode", "cutoff")
    odd_metric = spec.get("odd_metric", "bits")
    orbit_metric = spec.get("orbit_metric", "period")
    if mode not in {"cutoff", "bit_budget"} or odd_metric not in {"bits", "ln_q"}:
        raise ValueError("use cutoff or bit_budget mode and bits or ln_q for the odd metric")
    if orbit_metric not in {"period", "support"}:
        raise ValueError("orbit metric must be period or support")
    representations = spec["representations"]
    if not isinstance(representations, (list, tuple)) or not 1 <= len(representations) <= 16:
        raise ValueError("use 1 to 16 representations")
    rows = [frontier_row(row, n, shift, mode, orbit_metric) for row in representations]
    if len({row["name"] for row in rows}) != len(rows):
        raise ValueError("frontier names must be distinct")
    verified = [row for row in rows if row["status"] == "verified"]

    def objectives(row):
        odd = row["odd_denominator"] if odd_metric == "ln_q" else row["odd_denom_bits"]
        return odd, row["shifted_2adic_depth"], -row["guaranteed_precision_bits"], row["period_or_support"]

    for row in verified:
        objective = objectives(row)
        row["dominated_by"] = [other["name"] for other in verified
                               if objectives(other) != objective
                               and all(a <= b for a, b in zip(objectives(other), objective))]
    status = "verified"
    if len(verified) != len(rows):
        status = "unsupported" if any(row["status"] == "unsupported" for row in rows) else "rejected"
    return {"status": status, "evidence": "Finite certificate", "source": FRONTIER_NOTE,
            "mode": mode, "odd_metric": odd_metric, "orbit_metric": orbit_metric,
            "rows": rows, "comparison_scope": "Verified input rows only",
            "non_dominated": [row["name"] for row in verified if not row["dominated_by"]],
            "dominated": [row["name"] for row in verified if row["dominated_by"]]}


def valuation(value, p):
    return depth(abs(value.numerator), p) - depth(value.denominator, p)


def unique_minimum(rows, p):
    if len(rows) == 1:
        m, a = rows[0]
        q = 2
        return {"status": "verified", "witness": [q, m, valuation(Fraction(a, m), q)]}
    try:
        factors = {m: (factor(abs(a.numerator)), factor(a.denominator))
                   for m, a in ((m, Fraction(a, m)) for m, a in rows)}
    except SearchLimit as error:
        return {"status": "unsupported", "reason_kind": "no_checker", "reason": str(error)}
    candidates = sorted(set().union(*(num.keys() | den.keys() for num, den in factors.values())) - {p})
    report = {"candidate_primes": candidates, "witness": None}
    for q in candidates:
        values = {m: num.get(q, 0) - den.get(q, 0) for m, (num, den) in factors.items()}
        minimum = min(values.values())
        indices = [m for m, v in values.items() if v == minimum]
        if len(indices) == 1:
            return dict(report, status="verified", witness=[q, indices[0], minimum],
                        valuations=values)
    return dict(report, status="rejected", reason_kind="hypothesis_failed",
                reason="No prime q other than p has a unique minimum.")


def fraction_mod(value, modulus):
    if modulus == 1:
        return 0
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def protected_ray(spec, b, p):
    """Construct a group by the anchored residue expansion of I5–I6."""
    fields(spec, "seed level weight order residues")
    seed = integer(spec["seed"], "ray seed", 1, 4096)
    start = integer(spec.get("level", 0), "anchor level", 0, 4096)
    weight = rational(spec.get("weight", 1))
    order = integer(spec.get("order", 1), "denominator order", 1, 8)
    if seed % p == 0 or not weight:
        raise ValueError("use a p-free seed and a nonzero constant ray weight")
    head = Fraction(weight, seed**order)
    raw_residues = spec.get("residues", {})
    prescribed = {prime_key(q): value for q, value in raw_residues.items()}
    if len(prescribed) != len(raw_residues):
        raise ValueError("protected residue primes must be distinct")
    modulus = head.denominator
    for q in factor(b).keys() | {p}:
        modulus //= q**depth(modulus, q)
    target = 0
    for q, residue in prescribed.items():
        qpower = q**depth(modulus, q)
        if qpower == 1:
            raise ValueError("requested residue needs an available prime power outside bp")
        if type(residue) is not int or not 0 <= residue < qpower:
            raise ValueError("a protected residue must be in its prime-power residue range")
        other = modulus // qpower
        target += residue * other * pow(other, -1, qpower)
    target %= modulus
    if modulus > 4096:
        raise SearchLimit("protected ray modulus exceeds 4096")

    def index(level):
        n = seed * p**level
        if n > 4096 or n * b.bit_length() > 10_000:
            raise SearchLimit("protected ray index or denominator growth exceeds the exact computation cap")
        return n

    scaled_head = modulus * head

    def residue(level):
        n = index(level)
        if modulus == 1:
            return 0
        scale = pow(p, level * order, modulus) * pow(b, n, modulus)
        return fraction_mod(scaled_head, modulus) * pow(scale, -1, modulus) % modulus

    reachable = {residue(start): (start,)}
    for level in range(start + 1, start + modulus):
        if target in reachable:
            break
        step = residue(level)
        for r, levels in list(reachable.items()):
            reachable.setdefault((r + step) % modulus, levels + (level,))
    levels = reachable[target]
    indices = [index(level) for level in levels]
    value = sum((Fraction(weight, n**order * b**n) for n in indices), Fraction(0))
    actual = fraction_mod(modulus * value, modulus)
    expected = valuation(head, p) - levels[-1] * order
    retained = depth(value.denominator, p)
    if actual != target or not value or valuation(value, p) != expected:
        raise AssertionError("selective CRT group certificate failed")
    return {"status": "verified", "evidence": "Finite certificate",
            "source": PHASE39 + "w1-partitions-states-sol.md", "levels": levels, "indices": indices,
            "value": value, "modulus": modulus, "target_residue": target, "actual_residue": actual,
            "prescribed_residues": prescribed, "protected_prime": p,
            "protected_valuation": expected, "retained_depth": retained,
            "scope": "One anchored group of original terms on a constant-weight ray."}


def protect(spec):
    fields(spec, "p b components block cyclotomic ray target encoding")
    source = {"source": FRONTIER_NOTE, "theorem": "F-1 / CR-01"}
    if "target" in spec or spec.get("encoding", "canonical") != "canonical":
        return dict(source, status="unsupported", reason_kind="policy_refusal",
                    reason="Classification requires a canonical finite sum specified by its own ray components.")
    p = prime_key(integer(spec["p"], "protected prime", 2))
    b = integer(spec["b"], "radix", 2)
    if b % p == 0:
        return dict(source, status="rejected", reason_kind="hypothesis_failed",
                    reason="The protected prime must be coprime to the radix.")
    if "ray" in spec:
        if any(key in spec for key in ("components", "block", "cyclotomic")):
            raise ValueError("give one protected CRT ray or one finite CR-01 instance")
        try:
            return protected_ray(spec["ray"], b, p)
        except SearchLimit as error:
            return dict(source, status="unsupported", reason_kind="no_checker", reason=str(error))
    if p == 2:
        return dict(source, status="rejected", reason_kind="hypothesis_failed",
                    reason="F-1 and CR-01 require an odd prime.")
    if ("components" in spec) == ("block" in spec):
        raise ValueError("specify either components or a block (K, K']")
    if "cyclotomic" in spec and type(spec["cyclotomic"]) is not bool:
        raise ValueError("cyclotomic must be Boolean")
    if "block" in spec:
        first, last = spec["block"]
        first = integer(first, "K", 0, 9999)
        last = integer(last, "K'", first + 1, 10_000)
        rows = [(m, Fraction(1)) for m in range(first + 1, last + 1) if m % p]
    else:
        rows = [(integer(m, "component index", 1, 10_000), rational(a)) for m, a in spec["components"]]
        if len({m for m, _ in rows}) != len(rows):
            raise ValueError("component indices must be distinct")
        rows = sorted((m, a) for m, a in rows if a)
    if not rows:
        return dict(source, status="established", evidence="Paper proof", classification="nonnormal",
                    reason="The specified finite sum is zero.", radix=b, p=p, components=rows)
    criterion = unique_minimum(rows, p)
    scale = rows[-1][0]
    within_cell_budget = p <= 127 and scale <= 2048 and (p - 1) * scale <= 4096
    check = spec.get("cyclotomic", True)
    cells = {"status": "unsupported", "reason_kind": "no_checker",
             "reason": "Cyclotomic calculation skipped or outside the automatic bounds."}
    classification = "normal" if criterion["status"] == "verified" else None
    if check and within_cell_budget:
        cells = cyclotomic_cells(b, p, rows)
        resonances = [cell["u"] for cell in cells["cells"] if cell["resonant"]]
        if resonances and classification == "normal":
            raise AssertionError("F-1 witness contradicts exact CR-01 cells")
        cells.update(status="verified", resonant_cells=resonances,
                     nonresonant=not resonances, evidence="Finite certificate")
        classification = "nonnormal" if resonances else "normal"
    return dict(source, status="established" if classification else "unsupported",
                reason_kind=None if classification else "no_checker",
                evidence="Paper proof" if classification else "Finite certificate",
                classification=classification, radix=b, p=p, components=rows,
                unique_minimum=criterion, cyclotomic=cells,
                scope="Classification of the specified fixed finite ray sum in the construction radix.")


def raw_window(values, width):
    if not isinstance(values, (list, tuple)) or len(values) != width:
        raise ValueError("each arrival window must match the specified width")
    return tuple(integer(a, "raw arrival", 0, 10**128) for a in values)


def packed_arrivals(word):
    width = len(word)
    return sum(a << (width - i - 1) for i, a in enumerate(word))


def carry_recovery(spec, default_width):
    fields(spec, "arrivals incoming")
    width = integer(len(spec["arrivals"]), "recovery width", 1, 64)
    if default_width is not None and width != default_width:
        raise ValueError("recovery window must match width")
    arrivals = raw_window(spec["arrivals"], width)
    incoming = integer(spec["incoming"], "incoming carry", 0, 10**128)
    carry, digits = incoming, 0
    for i, a in enumerate(reversed(arrivals)):
        carry, digit = divmod(a + carry, 2)
        digits |= digit << i
    scale = 1 << width
    packed = packed_arrivals(arrivals)
    truncated = packed // scale
    correction = (max(0, incoming - digits) + scale - 1) // scale
    if packed + incoming != digits + scale * carry or carry - truncated != correction:
        raise AssertionError("finite carry recovery identity failed")
    return {"status": "verified", "width": width, "V_W": packed, "X": incoming, "D_W": digits,
            "carry": carry, "truncated_carry": truncated, "recovery": correction}


def periodic_naf(weights):
    weights = rational_vector(weights)
    length = integer(len(weights), "weight period", 1, 16)
    if any(w <= 0 or weights[(i + 1) % length] > 2 * w for i, w in enumerate(weights)):
        return {"status": "rejected", "reason_kind": "hypothesis_failed",
                "reason": "Weights must be positive and meet the cyclic inequality w[i+1] <= 2*w[i]."}
    scale = lcm(*(w.denominator for w in weights))
    costs = [int(w * scale) for w in weights]
    total = maximum = 0
    for word in product((0, 1), repeat=length):
        zero = one = 0
        for bit, w in zip(word, costs):
            if bit == 0:
                zero, one = min(zero, one + w), one + w
            else:
                zero, one = zero + w, min(one, zero + w)
        cost = min(zero, one)
        total += cost
        maximum = max(maximum, cost)
    return {"status": "verified", "weights": weights, "word_count": 1 << length,
            "kappa": Fraction(total, (1 << length) * sum(costs)),
            "maximum_normalized_cost": Fraction(maximum, sum(costs)),
            "source": PHASE39 + "w1-signed-lambert-sol.md"}


def window_dual(spec, width):
    if "pmf" in spec:
        pmf = {integer(a, "raw arrival", 0, 10**128): unit(mass) for a, mass in spec["pmf"]}
        if len(pmf) != len(spec["pmf"]) or sum(pmf.values()) != 1:
            raise ValueError("the raw-arrival pmf needs distinct outcomes with total mass one")
        pmf = {a: mass for a, mass in pmf.items() if mass}
        if len(pmf)**width > 65_536:
            raise SearchLimit("independent pmf expands to more than 65536 cylinders")
        lower = {word: prod(pmf[a] for a in word) for word in product(pmf, repeat=width)}
    else:
        lower = {raw_window(word, width): unit(mass) for word, mass in spec["cylinders"]}
        if len(lower) != len(spec["cylinders"]):
            raise ValueError("cylinders must be distinct")
    mass = sum(lower.values(), Fraction(0))
    if mass > 1:
        return {"status": "rejected", "reason_kind": "hypothesis_failed",
                "reason": "Cylinder lower bounds exceed total mass one."}
    zero = (0,) * width
    rows = []
    for word in lower.keys() | {zero}:
        ell = lower.get(word, Fraction(0))
        cost = packed_arrivals(word) >> width
        rows.append({"arrivals": word, "lower_bound": ell, "cost": cost, "dual_y": cost,
                     "primal_mass": ell + (1 - mass if word == zero else 0)})
    dual = sum((row["lower_bound"] * row["dual_y"] for row in rows), Fraction(0))
    primal = sum((row["primal_mass"] * row["cost"] for row in rows), Fraction(0))
    if (sum(row["primal_mass"] for row in rows) != 1 or dual != primal
            or any(row["primal_mass"] < row["lower_bound"] or not 0 <= row["dual_y"] <= row["cost"]
                   for row in rows)):
        raise AssertionError("one-sided carry LP certificate failed")
    return {"status": "verified", "width": width, "lower_carry_mean": dual,
            "normalization_multiplier": 0, "primal_objective": primal, "dual_objective": dual,
            "cylinders": sorted(rows, key=lambda row: row["arrivals"]),
            "law": "independent product of the supplied pmf" if "pmf" in spec else "cylinder lower bounds"}


def carry_dual(spec):
    fields(spec, "width cylinders pmf recovery weights")
    if not spec.keys() & {"cylinders", "pmf", "recovery", "weights"}:
        raise ValueError("supply cylinders, a pmf, a recovery window, or periodic weights")
    if "pmf" in spec and "cylinders" in spec:
        raise ValueError("choose either cylinder lower bounds or a pmf")
    width = integer(spec["width"], "width", 1, 64) if "width" in spec else None
    results = {}
    if "pmf" in spec or "cylinders" in spec:
        if width is None:
            raise ValueError("cylinder and pmf inputs require width")
        try:
            results["dual"] = window_dual(spec, width)
        except SearchLimit as error:
            results["dual"] = {"status": "unsupported", "reason_kind": "no_checker", "reason": str(error)}
    if "recovery" in spec:
        results["recovery"] = carry_recovery(spec["recovery"], width)
    if "weights" in spec:
        results["naf"] = periodic_naf(spec["weights"])
    statuses = {row["status"] for row in results.values()}
    status = "rejected" if "rejected" in statuses else "unsupported" if "unsupported" in statuses else "verified"
    return dict(results, status=status, evidence="Finite certificate",
                source=PHASE39 + "w1-squarefree-closure-sonnet.md")


def hall_inputs(spec):
    fields(spec, "matrix dimensions weights", required="matrix")
    matrix = array(spec["matrix"], "matrix", 1, 16)
    m = len(array(matrix[0], "matrix row", 1, 12))
    matrix = [[integer(x, "matrix entry", -10**128, 10**128) for x in array(row, "matrix row", m, m)]
              for row in matrix]
    dimensions = list(map(unit, array(spec["dimensions"], "dimensions", m, m))) if "dimensions" in spec else None
    weights = rational_vector(array(spec["weights"], "weights", m, m)) if "weights" in spec else None
    if weights is not None and any(w < 0 for w in weights):
        raise ValueError("use one nonnegative weight per column")
    return matrix, dimensions, weights


def entropy_rank(spec):
    return hall_constraints(*hall_inputs(spec))


def hall_constraints(matrix, dimensions, weights):
    m = len(matrix[0])
    row_sums = list(map(sum, matrix))
    report = {"source": PHASE39 + "w1-entropy-rank-sonnet.md",
              "evidence": "Finite certificate", "row_sums": row_sums}
    if any(row_sums):
        return dict(report, status="rejected", reason_kind="hypothesis_failed",
                    reason="Every row must sum to zero.")
    indices = tuple(range(m))
    rank = column_rank(matrix, indices)
    _, independent = reduced_rows(list(zip(*matrix)), len(matrix))
    norms = [sum(map(abs, row)) for row in matrix]
    hall = []
    for size in range(m + 1):
        for v in combinations(indices, size):
            complement_rank = column_rank(matrix, sorted(set(indices) - set(v)))
            required = rank - complement_rank
            record = {"V": v, "complement_rank": complement_rank, "required": required}
            if dimensions is not None:
                record["actual"] = sum((dimensions[i] for i in v), Fraction(0))
                record["slack"] = record["actual"] - required
            hall.append(record)
    violation = next((row for row in hall if row.get("slack", 0) < 0), None)
    report.update(status="rejected" if violation else "verified",
                  reason_kind="hypothesis_failed" if violation else None,
                  rank=rank, independent_rows=independent, row_l1_norms=norms,
                  carry_budget=prod(norms), independent_row_carry_budget=prod(norms[i] for i in independent),
                  hall=hall, violation=violation,
                  dimensions_pass_hall=None if dimensions is None else violation is None,
                  premise="The independent rows of Ay are jointly uniform, where z_i = x - y_i.")
    if weights is not None:
        basis = []
        for i in sorted(indices, key=lambda i: (weights[i], i)):
            if column_rank(matrix, [*basis, i]) > len(basis):
                basis.append(i)
        report["greedy"] = {"basis": basis, "minimum_weight": sum((weights[i] for i in basis), Fraction(0))}
        if dimensions is not None:
            report["greedy"]["weighted_dimensions"] = sum(a * b for a, b in zip(weights, dimensions))
    return report


PHASE40 = "notes/phase40/"
CUTOFF_NOTE = PHASE40 + "w1-joint-log-rays-astra.md"
WINDOW_NOTE = PHASE40 + "w1-joint-log-rays-sonnet.md"
WEIGHT_NOTE = PHASE40 + "w1-signed-lambert-astra.md"
PACKET_NOTE = PHASE40 + "w1-packets-information-sonnet.md"
COMPLETION_NOTE = PHASE40 + "w1-packets-partitions-astra.md"
MULTI_PRIME_NOTE = PHASE40 + "w1-cyclotomic-classical-sol.md"


def phase40_result(status, source, **details):
    return {"status": status, "source": source, **details}


def cutoff_bands(rows, slopes, cap):
    """Enumerate right-closed cells above a certified nonzero terminal interval."""
    cutoff = 1
    while log_tail(rows, [cutoff] * len(rows)) >= Fraction(1, 2):
        if cutoff == cap:
            raise SearchLimit("Taylor tail did not certify the terminal band within max_cutoff")
        cutoff = min(2 * cutoff, cap)
    terminal = Fraction(min(slopes), cutoff)
    limits = [s // terminal for s in slopes]
    if max(limits) > cap or sum(limits) > 4096:
        raise SearchLimit("prime-band enumeration exceeds max_cutoff or 4096 breakpoints")
    changes = defaultdict(list)
    for i, (slope, limit) in enumerate(zip(slopes, limits)):
        for j in range(1, limit + 1):
            point = Fraction(slope, j)
            if point > terminal:
                changes[point].append(i)
    points = sorted(changes, reverse=True)
    value = Fraction(0)
    rho = terminal
    cutoffs = [0] * len(rows)
    powers = [-x for x, _ in rows]
    cells = []
    for hi, lo in zip(points, points[1:] + [terminal]):
        for i in changes[hi]:
            cutoffs[i] += 1
            x, a = rows[i]
            value -= Fraction(a * powers[i], cutoffs[i])
            powers[i] *= -x
        cells.append({"lo": lo, "hi": hi, "cutoffs": cutoffs.copy(), "value": value})
        if value:
            rho += hi - lo
    return rho, terminal, cells


def cutoff_error(rows, cutoffs):
    """Enclose log(2) minus the prefix, using signed integral remainder bounds."""
    lower = upper = Fraction(0)
    for (x, a), cutoff in zip(rows, cutoffs):
        power = -((-x)**(cutoff + 1))
        extra = Fraction(0)
        for j in range(cutoff + 1, cutoff + 9):
            extra += Fraction(power, j)
            power *= -x
        term = Fraction(power, cutoff + 9)
        endpoints = [a * (extra + Fraction(term, bound)) for bound in (1, 1 + x)]
        lower += min(endpoints)
        upper += max(endpoints)
    return lower, upper


def cutoff_precision(rows, slopes):
    ln2_lo, ln2_hi = log_near_one(2, 16)
    intervals = []
    for (x, _), slope in zip(rows, slopes):
        bits = abs(x).denominator.bit_length() - 1
        if abs(x) == Fraction(1, 1 << bits):
            intervals.append((bits * slope, bits * slope))
            continue
        nlo, nhi = log_integer(x.denominator, 16)
        dlo, dhi = log_integer(abs(x.numerator), 16)
        intervals.append((Fraction(slope * (nlo - dhi), ln2_hi),
                          Fraction(slope * (nhi - dlo), ln2_lo)))
    lower = min(interval[0] for interval in intervals)
    upper = min(interval[1] for interval in intervals)
    unique_slowest = sum(lo <= upper for lo, _ in intervals) == 1
    cc_nodes = {Fraction(-1, 4): -2, Fraction(1, 8): 1}
    cc_schedule = len(rows) == 2 and dict(rows) == cc_nodes and lower == upper and all(
        lo == hi == lower for lo, hi in intervals)
    # A unique slowest integral remainder dominates. The balanced CC-01 tail has nonnegative weights.
    return [lower, upper], unique_slowest or cc_schedule


def multicutoff(spec):
    fields(spec, "preset nodes coefficients slopes b N shift max_cutoff")
    presets = {
        "Astra": (("-23/2048", "29/4096", "-49/16384", "37/32768"), (-41, 24, -12, 22), (15, 14, 12, 10)),
        "CC-01": (*LOG_PRESETS["CC-01"], ("1/2", "1/3")),
    }
    preset = spec.get("preset")
    if preset is not None:
        if not isinstance(preset, str) or preset not in presets or {"nodes", "coefficients"} & spec.keys():
            raise ValueError("use preset Astra or CC-01 without custom nodes or coefficients")
        nodes, coefficients, default_slopes = presets[preset]
    else:
        fields(spec, "preset nodes coefficients slopes b N shift max_cutoff", required="nodes coefficients slopes")
        nodes, coefficients, default_slopes = spec["nodes"], spec["coefficients"], None
    nodes = node_vector(nodes)
    coefficients = rational_vector(coefficients)
    slopes = rational_vector(spec.get("slopes", default_slopes))
    if not len(nodes) == len(coefficients) == len(slopes) or any(s <= 0 for s in slopes):
        raise ValueError("use one coefficient and one positive slope per node")
    weights = defaultdict(Fraction)
    for x, a, slope in zip(nodes, coefficients, slopes):
        weights[x, slope] += a
    active = [(x, a, slope) for (x, slope), a in weights.items() if a]
    rows = [(x, a) for x, a, _ in active]
    slopes = [s for _, _, s in active]
    base = integer(spec.get("b", 2), "radix", 2)
    n = integer(spec.get("N", 1), "N", 1)
    cap = integer(spec.get("max_cutoff", 512), "maximum cutoff", 1, 2048)
    shift = integer(spec["shift"], "shift", 0) if "shift" in spec else None
    primes, matrix = log_system([x for x, _ in rows], {2: 1})
    exponents = {p: sum(a * e for (_, a), e in zip(rows, row)) for p, row in zip(primes, matrix)}
    if any(a != int(p == 2) for p, a in exponents.items()):
        return phase40_result("proven_mathematical_rejection", CUTOFF_NOTE, prime_exponents=exponents,
                              reason="The submitted combination does not equal ln 2.")
    cutoffs = [s * n // 1 for s in slopes]
    if max(cutoffs) > cap:
        raise SearchLimit("finite Taylor prefix exceeds max_cutoff")
    rho, terminal, cells = cutoff_bands(rows, slopes, cap)
    value = sum((a * logarithm_prefix(x, m) for (x, a), m in zip(rows, cutoffs)), Fraction(0))
    err_lo, err_hi = cutoff_error(rows, cutoffs)
    absolute_hi = max(abs(err_lo), abs(err_hi))
    absolute_lo = min(abs(err_lo), abs(err_hi)) if err_lo * err_hi > 0 else None
    guaranteed = precision_bits(absolute_hi)
    max_precision = precision_bits(absolute_lo) if absolute_lo else None
    if shift is None:
        shift = integer(max(0, guaranteed or 0) if base == 2 else 0, "shift", 0)
    shifted = value * base**shift
    radix_primes = factor(base)
    prefix_depths = {p: depth(value.denominator, p) for p in radix_primes}
    shift_depths = {p: max(0, e - shift * radix_primes[p]) for p, e in prefix_depths.items()}
    node_factors = [factor(x.denominator) for x, _ in rows]
    coefficient_primes = set().union(*(factor(a.denominator) for _, a in rows))
    node_primes = set().union(*node_factors)
    node_exceptional = node_primes - radix_primes.keys()
    coefficient_exceptional = coefficient_primes - radix_primes.keys()
    exceptional_odd_nodes = node_exceptional - {2}
    off_radix = shifted.denominator // prod(p**e for p, e in shift_depths.items())
    odd = off_radix >> depth(off_radix, 2)
    (slope_lo, slope_hi), precision_slope_established = cutoff_precision(rows, slopes)
    rate = [Fraction(rho, slope_hi), Fraction(rho, slope_lo)] if slope_lo > 0 else None
    radix_slopes = {p: max(s * fs.get(p, 0) for s, fs in zip(slopes, node_factors))
                    for p in radix_primes}
    shifted_slope_upper = max(0, radix_slopes[2] - slope_lo) if base == 2 else None
    return phase40_result(
        "proven_exact_identity", CUTOFF_NOTE, evidence="Lean-supported paper proof", prime_exponents=exponents,
        finite_evidence="Finite certificate", rows=active, cutoffs=cutoffs, prefix=value,
        cells=cells, terminal_nonzero_through=terminal, rho=rho,
        exceptional_node_primes=sorted(node_exceptional), exceptional_coefficient_primes=sorted(coefficient_exceptional),
        full_odd_rate_established=not exceptional_odd_nodes,
        full_odd_rate=rho if not exceptional_odd_nodes else None,
        full_off_radix_rate_established=not node_exceptional,
        excluded_good_primes=sorted({2} | radix_primes.keys() | node_primes | coefficient_primes),
        precision_slope_bits=[slope_lo, slope_hi], actual_precision_slope_established=precision_slope_established,
        good_rate_nats_per_bit=rate,
        full_odd_rate_nats_per_bit=rate if not exceptional_odd_nodes else None,
        radix_prime_depth_slopes_upper=radix_slopes, precision_shifted_depth_slope_upper=shifted_slope_upper,
        precision_shifted_depth_per_bit_upper=(Fraction(shifted_slope_upper, slope_lo)
                                               if base == 2 and slope_lo > 0 else None),
        coefficient_height=max(abs(a) for _, a in rows), coefficient_l1=sum(abs(a) for _, a in rows),
        signed_error_enclosure=[err_lo, err_hi], precision_bits=[guaranteed, max_precision],
        precision_bits_per_step=Fraction(guaranteed, n) if guaranteed is not None else None,
        shift=shift, shifted_prefix=shifted, shifted_numerator_bits=abs(shifted.numerator).bit_length(),
        unshifted_radix_prime_depths=prefix_depths, shifted_radix_prime_depths=shift_depths,
        unshifted_radix_depth=max(-(-e // radix_primes[p]) for p, e in prefix_depths.items()),
        shifted_radix_depth=max(-(-e // radix_primes[p]) for p, e in shift_depths.items()),
        odd_denominator=odd, off_radix_denominator=off_radix)


def cyclic_prices(prices):
    return all(prices[(i + 1) % len(prices)] <= 2 * v for i, v in enumerate(prices))


@cache
def lambert_price_law():
    return [(dict(masses), Fraction(1, SIGNED_MARK_SCALE), Fraction(missing, SIGNED_MARK_SCALE))
            for masses, missing in mark_bounds()]


def price_score(p_plus, p_minus, potential, law, stretch, padding):
    width = len(p_plus)
    profile = [signed_price_cost(digit, p_plus, p_minus, 0, width, True, potential) for digit in range(1 << width)]
    floor = Fraction(sum(profile), len(profile))
    report = {"p_plus": p_plus, "p_minus": p_minus, "potential": potential, "profile": profile,
              "uniform_floor": floor, "range": max(profile) - min(profile)}
    if law is None:
        return report
    lower = upper = Fraction(0)
    for (masses, scale, residual), plus, minus in zip(law, (p_plus, p_minus), (p_minus, p_plus)):
        for n, mass in masses.items():
            # At a leading zero, delaying beyond one period repeats a resolution phase at extra cost.
            best = sum(signed_price_cost(n, plus, minus, i, n.bit_length() + width, False) for i in range(width))
            chosen = (best if padding == width else
                      sum(signed_price_cost(n, plus, minus, i, n.bit_length() + padding, False) for i in range(width)))
            lower += mass * scale * best
            upper += mass * scale * chosen
        upper += residual * sum(plus)
    lower, upper = Fraction(lower, stretch), Fraction(upper, stretch)
    report.update(source_cost=[lower, upper], margin=[floor - upper, floor - lower])
    if report["range"] and floor > upper:
        report["total_variation_lower"] = Fraction(floor - upper, report["range"])
    return report


def weight_cone(spec):
    fields(spec, "mode width p_plus p_minus potential grid potentials symmetric source marks stretch padding")
    mode = spec.get("mode", "evaluate")
    if mode not in ("evaluate", "bounded", "symmetric_eplus8", "astra_eplus8"):
        raise ValueError("unknown weight_cone mode")
    if mode == "evaluate":
        fields(spec, "mode p_plus p_minus potential source marks stretch padding", required="p_plus")
        plus = rational_vector(spec["p_plus"])
        minus = rational_vector(spec.get("p_minus", plus))
        width = integer(len(plus), "period", 1, 10)
        if len(minus) != width or min(plus + minus) <= 0:
            raise ValueError("both price vectors must be positive and have the same length")
        candidates = [(plus, minus, rational(spec.get("potential", 0)))]
    elif mode == "bounded":
        fields(spec, "mode width grid potentials symmetric source marks stretch padding", required="width grid")
        width = integer(spec["width"], "period", 1, 10)
        grid = sorted(set(rational_vector(spec["grid"])))
        potentials = sorted(set(rational_vector(spec.get("potentials", [0]))))
        symmetric = spec.get("symmetric", False)
        if not grid or grid[0] <= 0 or not potentials or type(symmetric) is not bool:
            raise ValueError("use positive grid prices, at least one potential, and Boolean symmetric")
        if len(grid)**(width if symmetric else 2 * width) * len(potentials) * (1 << width) > 262_144:
            raise SearchLimit("bounded price grid exceeds the block enumeration budget")
        vectors = [v for v in product(grid, repeat=width) if cyclic_prices(v)]
        pairs = ((v, v) for v in vectors) if symmetric else product(vectors, repeat=2)
        candidates = [(p, m, h) for p, m in pairs for h in potentials]
    elif mode == "astra_eplus8":
        fields(spec, "mode")
        width = 4
        candidates = [((2, 1, 2, 1), (1, 2, 4, 2), -1)]
    else:
        fields(spec, "mode width")
        width = integer(spec.get("width", 4), "period", 1, 4)
        fan = symmetric_price_fan(width)
        candidates = [(v, v, 0) for v in sorted(set().union(*fan))]

    source = "E_+(8)" if mode.endswith("eplus8") else spec.get("source", "finite" if "marks" in spec else None)
    stretch = integer(spec.get("stretch", 3 if source == "E_+(8)" else 1), "stretch", 1)
    padding = integer(spec.get("padding", 1 if mode == "astra_eplus8" else width), "leading zero padding", 1, width)
    law = None
    if source == "E_+(8)":
        if "marks" in spec or stretch != 3:
            raise ValueError("E_+(8) uses its own mark law and stretch 3")
        law = lambert_price_law()
    elif source == "finite":
        if "marks" not in spec:
            raise ValueError("finite source requires marks")
        marks = array(spec["marks"], "marks", 1, 256)
        signed = {1: defaultdict(Fraction), -1: defaultdict(Fraction)}
        for item in marks:
            n, mass = array(item, "mark", 2, 2)
            n = integer(n, "signed mark", -10**9, 10**9)
            if not n:
                raise ValueError("signed marks must be nonzero")
            signed[1 if n > 0 else -1][abs(n)] += unit(mass)
        if sum(sum(masses.values()) for masses in signed.values()) > 1:
            raise ValueError("joint mark masses must sum to at most one")
        law = [(masses, 1, 0) for masses in signed.values()]
    elif source is not None or "marks" in spec:
        raise ValueError("source must be finite or E_+(8)")
    if mode == "evaluate" and (not cyclic_prices(plus) or not cyclic_prices(minus)):
        return phase40_result("proven_mathematical_rejection", WEIGHT_NOTE,
                              reason="A cyclic same-sign carry would increase cost.")
    if law is not None and len(candidates) * width * sum(len(m) for m, _, _ in law) > 120_000:
        raise SearchLimit("source cost evaluation exceeds the price grid budget")
    scores = [price_score(p, m, h, law, stretch, padding) for p, m, h in candidates]
    if mode == "symmetric_eplus8":
        for row in scores:
            normalization = Fraction(1, sum(row["p_plus"]))
            row["normalized_margin"] = [x * normalization for x in row["margin"]]
        lo = max(row["normalized_margin"][0] for row in scores)
        hi = max(row["normalized_margin"][1] for row in scores)
        return phase40_result("proven_mathematical_rejection" if hi < 0 else "incomplete_search", WEIGHT_NOTE,
                              evidence="Paper proof", finite_evidence="Finite certificate", width=width,
                              source_law=source, chambers=len(fan), rays=len(scores), optimum_enclosure=[lo, hi],
                              possible_maximizers=[row["p_plus"] for row in scores if row["normalized_margin"][1] >= lo])
    if mode == "bounded":
        key = "certified_margin" if law else "uniform_floor"
        objectives = [row["margin"][0] if law else row["uniform_floor"] for row in scores]
        best = max(objectives)
        optimum = [best, max(row["margin"][1] for row in scores)] if law else [best, best]
        return phase40_result("valid_finite_certificate", WEIGHT_NOTE, evidence="Finite certificate", width=width,
                              source_law=source, objective=key, optimum=best, true_optimum_enclosure=optimum,
                              evaluated=len(scores), winners=[r for r, v in zip(scores, objectives) if v == best])
    return phase40_result("valid_finite_certificate", WEIGHT_NOTE, evidence="Finite certificate", width=width,
                          source_law=source, leading_zero_padding=padding, **scores[0])


def coprime_part(denominator, base):
    while (common := gcd(denominator, base)) > 1:
        denominator //= common
    return denominator


def phase_class(value, base):
    denominator = value.denominator
    coprime = coprime_part(denominator, base)
    supported = denominator // coprime
    delay = 0
    while supported > 1:
        supported //= gcd(supported, base)
        delay += 1
    kind = ("zero" if denominator == 1 else "radix_adic" if coprime == 1 else
            "mixed" if delay else "coprime")
    return {"kind": kind, "radix_delay": delay, "coprime_denominator": coprime}


def packet_phases(base, packets, initial=Fraction(0), start=0):
    phase = initial % 1
    end = start
    rows = []
    for length, total, expected in packets:
        end += length
        whole, defect = divmod(total, 1)
        memory = phase_class(phase, base)
        advanced = (base**length * phase) % 1
        phase = (advanced + defect) % 1
        rows.append({"end": end, "length": length, "sum": total, "N": whole, "delta": defect,
                     "phase": phase, "defect": phase_class(defect, base),
                     "phase_class": phase_class(phase, base), "inherited_phase": advanced,
                     "inherited_radix_part_forgotten": memory["radix_delay"] <= length,
                     "inherited_coprime_part_persists": memory["coprime_denominator"] > 1,
                     "expected_phase_matches": None if expected is None else phase == expected})
    return rows


def ray_components(raw):
    rows = {}
    for item in array(raw, "ray components", 1, 32):
        m, coefficient = array(item, "ray component", 2, 2)
        m = integer(m, "ray component index", 1, 2048)
        if m in rows:
            raise ValueError("ray component indices must be distinct within each sum")
        rows[m] = rational(coefficient)
    if not any(rows.values()):
        raise ValueError("use at least one nonzero ray coefficient")
    return {m: a for m, a in rows.items() if a}


def ray_end(m, prime, u):
    while m * prime <= u:
        m *= prime
    return m


def ray_order(base, prime):
    if base % prime == 0:
        raise ValueError("an off-radix prime is required")
    order = prime - 1
    for q in factor(order):
        while order % q == 0 and pow(base, order // q, prime) == 1:
            order //= q
    return order


def ray_remainder(rows, ends, order, phi):
    polynomial = [Fraction(0)] * order
    for m, a in rows.items():
        polynomial[m % order] += Fraction(a, ends[m])
    return polynomial_remainder(polynomial, phi)


def cyclotomic_reset(spec, base):
    fields(spec, "mode b p components u levels", required="p components")
    p = prime_key(spec["p"])
    components = ray_components(spec["components"])
    scale = max(components)
    u = integer(spec.get("u", scale), "cell u", scale, p * scale - 1)
    levels = integer(spec.get("levels", 0), "packet levels", 0, 16)
    if p == 2 or base % p == 0:
        return phase40_result("missing_theorem_hypothesis", PACKET_NOTE,
                              reason="The reset theorem requires an odd off-radix prime.")
    order = ray_order(base, p)
    if order > 256:
        raise SearchLimit("cyclotomic order exceeds 256")
    phi = cyclotomic(order)
    ends = {m: ray_end(m, p, u) for m in components}
    remainder = ray_remainder(components, ends, order, phi)
    report = {"order": order, "cyclotomic_polynomial": phi, "u": u, "ends": ends,
              "remainder": remainder, "cyclotomic_divides": not remainder}
    if remainder:
        return phase40_result("proven_mathematical_rejection", PACKET_NOTE, **report)
    c_min = min(ends.values())
    denominators = [Fraction(a, ends[m]).denominator for m, a in components.items()]
    q0 = p**max(0, max(depth(d, p) for d in denominators) - 1) * lcm(
        *(coprime_part(d, p) for d in denominators))
    report.update(c_min=c_min, packets=[])
    if levels:
        if u * p**levels * base.bit_length() > 30_000:
            raise SearchLimit("cyclotomic packet exponents exceed the exact computation budget")
        initial = Fraction(0)
        for m, a in components.items():
            n = m
            while n <= u:
                initial += a * Fraction(base**(u - n), n)
                n *= p
        packets = []
        for k in range(1, levels + 1):
            power = p**k
            total = sum((a * Fraction(base**((u - ends[m]) * power), ends[m] * power)
                         for m, a in components.items()), Fraction(0))
            packets.append((u * (power - power // p), total, None))
        report.update(initial_sum=initial, initial_phase=initial % 1, packets=packet_phases(base, packets, initial, u))
        if any(q0 % row["sum"].denominator for row in report["packets"]):
            return phase40_result("missing_theorem_hypothesis", PACKET_NOTE, **report,
                                  reason="A replayed packet denominator does not divide Q0.")
    report["denominator_bound_divisor"] = q0
    if any(a < 0 for a in components.values()):
        return phase40_result("missing_theorem_hypothesis", PACKET_NOTE, **report,
                              reason="The dimension bound requires nonnegative coefficients.")
    bounds = {"Dim_FS": Fraction(p * (u - c_min), (p - 1) * u),
              "dim_FS": Fraction(u - c_min, (p - 1) * c_min)}
    return phase40_result("valid_finite_certificate", PACKET_NOTE, **report, evidence="Finite certificate",
                          dimension_evidence="Paper proof", dimension_upper_bounds=bounds)


def reset_check(spec):
    base = integer(spec.get("b", 2), "radix", 2)
    mode = spec.get("mode", "rational")
    if mode == "cyclotomic":
        return cyclotomic_reset(spec, base)
    if mode != "rational":
        raise ValueError("reset_check mode must be rational or cyclotomic")
    fields(spec, "mode b packets require_exact", required="packets")
    require_exact = spec.get("require_exact", False)
    if type(require_exact) is not bool:
        raise ValueError("require_exact must be Boolean")
    packets = []
    position = 0
    for item in array(spec["packets"], "packets", 1, 128):
        fields(item, "length sum terms expected_phase", required="length", label="packet")
        length = integer(item["length"], "packet length", 1, 4096)
        position += length
        if position * base.bit_length() > 30_000:
            raise SearchLimit("packet exponents exceed the exact computation budget")
        if ("sum" in item) == ("terms" in item):
            raise ValueError("use exactly one of sum and terms in each packet")
        if "terms" in item:
            terms = [array(term, "packet term", 2, 2) for term in array(item["terms"], "packet terms", 0, 256)]
            offsets = [integer(offset, "packet offset", 1, length) for offset, _ in terms]
            if len(set(offsets)) != len(offsets):
                raise ValueError("packet term offsets must be distinct")
            total = sum((rational(a) * base**(length - offset) for offset, (_, a) in zip(offsets, terms)), Fraction(0))
        else:
            total = rational(item["sum"])
        expected = rational(item["expected_phase"]) if "expected_phase" in item else None
        if expected is not None and not 0 <= expected < 1:
            raise ValueError("expected phase must lie in [0, 1)")
        packets.append((length, total, expected))
    rows = packet_phases(base, packets)
    exact = not any(row["delta"] for row in rows)
    failed = any(row["expected_phase_matches"] is False for row in rows) or (require_exact and not exact)
    return phase40_result("proven_mathematical_rejection" if failed else "valid_finite_certificate", PACKET_NOTE,
                          evidence="Finite certificate", packets=rows, all_packet_sums_integral=exact,
                          finite_defect_denominator_lcm=lcm(*(row["delta"].denominator for row in rows)))


def odd_prime_powers(limit, minimum=3):
    for p in range(limit if limit % 2 else limit - 1, minimum - 1, -2):
        if factor(p) != {p: 1}:
            continue
        powers = []
        q = p
        while q <= limit:
            powers.append(q)
            q *= p
        for q in reversed(powers):
            yield p, q


def eliminate_prime_depth(total, term, p, q, offered, residues):
    """Select an exact subset sum modulo p, then verify the lifted cancellation."""
    scale = q * total
    if (scale.denominator % p == 0 or len(offered) != p - 1 or len(set(offered)) != len(offered)
            or not all(residues)):
        raise AssertionError("invalid prime-descent state")
    target = fraction_mod(-scale, p)
    previous = {0: None}
    for m, residue in zip(offered, residues):
        if target in previous:
            break
        for old in tuple(previous):
            previous.setdefault((old + residue) % p, (old, m))
    chosen = []
    cursor = target
    while cursor:
        cursor, m = previous[cursor]
        chosen.append(m)
    new_total = total + sum(term(m) for m in chosen)
    before, after = (depth(s.denominator, p) for s in (total, new_total))
    if after >= depth(q, p) or fraction_mod(q * new_total, p):
        raise AssertionError("prime depth was not eliminated")
    return new_total, {"p": p, "power": q, "target": target, "offered": offered, "chosen": sorted(chosen),
                       "before_depth": before, "after_depth": after}


def complete_dyadic(limit, anchors, used):
    offered_all = set()
    group = set(anchors)
    total = sum((taylor(m) for m in group), Fraction(0))
    steps = []
    for p, q in odd_prime_powers(limit) if group else ():
        offered = []
        for k in range(1, p, 2):
            m = q * k
            while m <= limit**2:
                m *= 2
            offered.extend((m, 2 * m))
        if (set(offered) & (used | group | offered_all) or
                any(not limit**2 < m <= 4 * limit**2 or depth(m, p) != depth(q, p) for m in offered)):
            raise AssertionError("dyadic helper interval or distinctness failed")
        offered_all.update(offered)
        residues = [pow((m // q) * pow(2, m, p), -1, p) for m in offered]
        total, step = eliminate_prime_depth(total, taylor, p, q, offered, residues)
        group.update(step["chosen"])
        steps.append(step)
    if (used & group or total.denominator.bit_count() != 1 or (group and total <= 0) or
            total != sum(taylor(m) for m in group)):
        raise AssertionError("the positive completion failed exact dyadic verification")
    return {"X": limit, "anchors": sorted(anchors), "helpers": sorted(group - set(anchors)),
            "indices": sorted(group), "closing_index": max(group, default=0), "sum": total, "descent": steps}


def protected_partition_rows(spec):
    fields(spec, "mode anchors max_index", required="anchors")
    anchors = [integer(n, "protected anchor", 2, 128) for n in array(spec["anchors"], "anchors", 1, 8)]
    if len(set(anchors)) != len(anchors):
        raise ValueError("protected anchors must be distinct")
    max_index = integer(spec.get("max_index", 50_000), "max_index", 2, 100_000)
    used = set()
    groups = []
    previous_depth = 0
    nodes, weights = LOG_PRESETS["W1-E-Sol"]
    rows = list(zip(map(rational, nodes), weights))

    @cache
    def term(m):
        total = sum(a * x**m for x, a in rows)
        value = Fraction(-total if m % 2 == 0 else total, m)
        if value <= 0:
            raise AssertionError("a nonzero GF-215 row was not positive")
        return value

    for n in anchors:
        if n in used:
            raise ValueError("an anchor is already used by a protected group")
        if n > max_index:
            raise SearchLimit("protected anchor exceeds max_index")
        group = {n}
        total = term(n)
        steps = []
        for p, q in odd_prime_powers(n, 7):
            if not fraction_mod(-q * total, p):
                continue
            m = q * (p - 1)
            offered = []
            while len(offered) < p - 1:
                if m > max_index:
                    raise SearchLimit("protected-prime helper exceeds max_index")
                if m > n and m not in used | group:
                    offered.append(m)
                m *= 2
            # Here m is even and divisible by p-1, so the signed numerator is 45 modulo p.
            residues = [(45 * pow(m // q, -1, p)) % p for m in offered]
            total, step = eliminate_prime_depth(total, term, p, q, offered, residues)
            group.update(step["chosen"])
            steps.append(step)
        exponent = max(previous_depth, *(depth(m, p) for m in group for p in (3, 5))) + 1
        marker = 2 * 15**exponent
        while marker <= max(used | group):
            marker *= 15
            exponent += 1
        if marker > max_index:
            raise SearchLimit("protected marker exceeds max_index")
        total += term(marker)
        group.add(marker)
        if used & group or coprime_part(total.denominator, 2) != 15**exponent:
            raise AssertionError("protected depths or group distinctness failed")
        used.update(group)
        previous_depth = exponent
        groups.append({"anchor": n, "marker": marker, "indices": sorted(group), "depth_3_and_5": exponent,
                       "odd_denominator": 15**exponent, "sum": total, "descent": steps})
    return phase40_result("valid_finite_certificate", COMPLETION_NOTE, evidence="Finite certificate", groups=groups)


def partition_window(spec):
    fields(spec, "mode block p filter", required="block")
    left, right = array(spec["block"], "block endpoints", 2, 2)
    left = integer(left, "left endpoint", 0)
    right = integer(right, "right endpoint", left + 1)
    if spec.get("filter") == "coprime10" and "p" not in spec:
        excluded = {2, 5}
        p = None
    elif "filter" not in spec and "p" in spec:
        p = prime_key(spec["p"])
        if p == 2:
            raise ValueError("the single-deletion window requires an odd prime")
        excluded = {p}
    else:
        raise ValueError("use p or the coprime10 filter")
    if right - left > 8192:
        raise SearchLimit("protected-prime block exceeds 8192 indices")
    retained = [m for m in range(left + 1, right + 1) if all(m % q for q in excluded)]
    maximizers = defaultdict(list)
    for m in retained:
        for q, e in factor(m).items():
            maximizers[q].append((e, m))
    witnesses = []
    for q, values in sorted(maximizers.items()):
        best = max(e for e, _ in values)
        found = [m for e, m in values if e == best]
        if len(found) == 1:
            witnesses.append([q, found[0], best])
    report = {"retained": retained, "witnesses": witnesses}
    if p is not None and retained:
        bit = (left ^ right).bit_length() - 1
        peak = (right >> bit) << bit
        l, r = peak - left - 1, right - peak
        side_threshold = 1 << (max(l, r).bit_length() - 1) if max(l, r) else 0
        formula = bool(peak % p or not side_threshold or min(l, r) < side_threshold)
        maximum = max(depth(m, 2) for m in retained)
        direct = sum(depth(m, 2) == maximum for m in retained) == 1
        if formula != direct:
            raise AssertionError("the 2-adic window formula disagreed with the direct maximum")
        report.update(peak=peak, left_size=l, right_size=r, side_threshold=side_threshold, two_is_witness=formula)
    source = WINDOW_NOTE if p is not None else CUTOFF_NOTE
    if not witnesses:
        reason = ("no prime has a unique positive maximal exponent in the retained block" if retained else
                  "block empty after deletion")
        return phase40_result("missing_theorem_hypothesis", source, evidence="Finite certificate", reason=reason,
                              **report)
    return phase40_result("valid_finite_certificate", source, evidence="Finite certificate", **report)


def partition_plan(spec):
    mode = spec.get("mode", "dyadic")
    if mode == "window":
        return partition_window(spec)
    if mode == "protected_rows":
        return protected_partition_rows(spec)
    if mode == "weighted_head":
        fields(spec, "mode b p K", required="p K")
        base = integer(spec.get("b", 2), "radix", 2, 3)
        p = prime_key(spec["p"])
        k = integer(spec["K"], "head cutoff", 1, 2048)
        if p < 5:
            return phase40_result("missing_theorem_hypothesis", WINDOW_NOTE, reason="Use a protected prime p ≥ 5.")
        rows = []
        for m in range(1, k + 1):
            weight = 4 * (m % 2 == 0) + 3 * (m % 3 == 0) - 6 * (m % 6 == 0) if base == 2 else 2 * (m % 2)
            if m % p and weight:
                rows.append((m, weight))
        witness = unique_minimum(rows, p) if rows else {"status": "rejected", "witness": None}
        status = {"verified": "valid_finite_certificate", "rejected": "missing_theorem_hypothesis",
                  "unsupported": "incomplete_search"}[witness["status"]]
        return phase40_result(status, WINDOW_NOTE, evidence="Finite certificate", components=rows,
                              unique_minimum=witness)
    if mode != "dyadic":
        raise ValueError("unknown partition_plan mode")
    if "X" in spec:
        fields(spec, "mode X indices")
        limit = integer(spec["X"], "X", 1, 128)
        indices = array(spec.get("indices", tuple(range(1, limit + 1))), "indices", 0, limit)
        selected = [integer(n, "anchor index", 1, limit) for n in indices]
        if len(set(selected)) != len(selected):
            raise ValueError("completion indices must be distinct")
        group = complete_dyadic(limit, selected, set())
        return phase40_result("valid_finite_certificate", COMPLETION_NOTE, evidence="Finite certificate", group=group)
    fields(spec, "mode N", required="N")
    n = integer(spec["N"], "N", 1, 128)
    last_stage = 1 << (n - 1).bit_length()
    used = set()
    groups = []
    for stage in range(last_stage.bit_length()):
        limit = 1 << stage
        new = set(range(1, limit + 1)) - used
        if new:
            group = complete_dyadic(limit, new, used)
            used.update(group["indices"])
            groups.append(group)
    closing = max(group["closing_index"] for group in groups if group["anchors"][0] <= n)
    if not set(range(1, n + 1)) <= used or not closing <= 4 * last_stage**2 <= 16 * n**2:
        raise AssertionError("quadratic deadline did not hold")
    return phase40_result("valid_finite_certificate", COMPLETION_NOTE, evidence="Finite certificate", groups=groups,
                          M_N=closing, dyadic_stage_bound=4 * last_stage**2, quadratic_bound=16 * n**2)


def log_phase_relation(primes, harmonic, terms):
    support = [(p, h) for p, h in zip(primes, harmonic) if h]
    report = {"harmonic": harmonic, "annihilates": None}
    if not support:
        return dict(report, status="proven_exact_identity", annihilates=True)
    if len(support) <= 2:
        # Two distinct prime logarithms cannot have a rational ratio by unique factorization.
        return dict(report, status="proven_mathematical_rejection", annihilates=False,
                    method="unique prime factorization")
    lower = upper = Fraction(0)
    for p, h in support:
        lo, hi = log_integer(p, terms)
        endpoints = (Fraction(h, lo), Fraction(h, hi))
        lower += min(endpoints)
        upper += max(endpoints)
    separated = lower > 0 or upper < 0
    return dict(report, status="proven_mathematical_rejection" if separated else "missing_theorem_hypothesis",
                annihilates=False if separated else None, reciprocal_log_enclosure=[lower, upper])


def sparse_resonance(axis, base, p):
    order = ray_order(base, p)
    rows = ray_components(axis["seeds"])
    if any(m % p == 0 or m % order or a.denominator != 1 for m, a in rows.items()):
        raise ValueError("use p-free multiples of ord_p(b) with integer weights for the sparse family")
    jumps = defaultdict(int)
    initial = 0
    for m, a in rows.items():
        power = ray_end(1, p, m)
        moment = a.numerator * power
        mantissa = Fraction(m, power)
        initial += moment if mantissa == 1 else p * moment
        if mantissa != 1:
            jumps[mantissa] -= (p - 1) * moment
    points = [Fraction(1), *sorted(jumps), Fraction(p)]
    cells = []
    value = initial
    for lo, hi in zip(points, points[1:]):
        value += jumps.get(lo, 0)
        cells.append({"lo": lo, "hi": hi, "value": value, "resonant": value == 0})
    return {"p": p, "order": order, "cells": cells, "has_resonant_cell": any(c["resonant"] for c in cells)}


def ray_rank_profile(sums, base, p):
    if p == 2:
        return {"p": p, "status": "missing_theorem_hypothesis",
                "reason": "The CR-01 rank theorem used here requires an odd prime."}
    order = ray_order(base, p)
    if order > 256:
        raise SearchLimit("cyclotomic order exceeds 256")
    phi = cyclotomic(order)
    dimension = len(phi) - 1
    count = len(sums)
    indices = set().union(*sums)
    scale = max(indices)
    ends = {m: ray_end(m, p, scale) for m in indices}
    changes = defaultdict(list)
    for m, end in ends.items():
        if end * p < scale * p:
            changes[end * p].append(m)
    points = [scale, *sorted(changes), p * scale]
    if len(points) * count**2 * order > 2_000_000:
        raise SearchLimit("cyclotomic rank profile exceeds the exact linear algebra budget")
    cells = []
    dependency = None
    for lo, hi in zip(points, points[1:]):
        for m in changes.get(lo, ()):
            ends[m] *= p
        vectors = [ray_remainder(rows, ends, order, phi) for rows in sums]
        padded = [v + [Fraction(0)] * (dimension - len(v)) for v in vectors]
        reduced, pivots = reduced_rows(zip(*padded), count)
        cells.append({"lo": lo, "hi": hi, "rank": len(pivots)})
        if dependency is None and len(pivots) < count:
            free = next(i for i in range(count) if i not in pivots)
            kernel = [Fraction(int(i == free)) for i in range(count)]
            for row, pivot in zip(reduced, pivots):
                kernel[pivot] = -row[free]
            multiplier = lcm(*(a.denominator for a in kernel))
            dependency = {"u": lo, "integer_coefficients": [int(a * multiplier) for a in kernel]}
    return {"p": p, "order": order, "phi_d": dimension, "cell_ranks": cells,
            "minimum_rank": min(row["rank"] for row in cells), "full_rank": dependency is None,
            "dependency": dependency, "status": "valid_finite_certificate" if dependency is None else
            "proven_mathematical_rejection"}


def condition_status(passed):
    return "valid_finite_certificate" if passed else "proven_mathematical_rejection"


def multi_prime(spec):
    fields(spec, "b primes relations log_terms resonance cuts ray_families dense hall target")
    if "target" in spec and (not isinstance(spec["target"], str) or not spec["target"].strip()):
        raise ValueError("target must be a nonempty string")
    base = integer(spec.get("b", 2), "radix", 2)
    primes = [prime_key(p) for p in array(spec.get("primes", []), "primes", 0, 16)]
    if len(set(primes)) != len(primes) or any(base % p == 0 for p in primes):
        raise ValueError("use up to 16 distinct off-radix primes")
    terms = integer(spec.get("log_terms", 24), "log enclosure terms", 1, 128)
    relation_rows = array(spec.get("relations", []), "relations", 0, 32)
    if relation_rows and not primes:
        raise ValueError("declare a prime list when testing log-phase relations")
    harmonics = [[integer(h, "log-phase coefficient", -10**128, 10**128)
                  for h in array(row, "log-phase relation", len(primes), len(primes))] for row in relation_rows]
    axes = {}
    for key, data in (("resonance", "seeds"), ("ray_families", "sums"), ("dense", "K")):
        pairs = []
        for item in array(spec.get(key, []), key, 0, 16):
            fields(item, f"p {data}", required=f"p {data}", label=f"{key} entry")
            pairs.append((prime_key(item["p"]), item))
        if len(dict(pairs)) != len(pairs) or any(base % p == 0 or (primes and p not in primes) for p, _ in pairs):
            raise ValueError("each family needs distinct off-radix primes from the declared list, if given")
        axes[key] = pairs
    resonance = [sparse_resonance(item, base, p) for p, item in axes["resonance"]]
    cuts = [integer(x, "phase cut", 1, 10**12) for x in array(spec.get("cuts", []), "phase cuts", 0, 128)]
    if cuts and not resonance:
        raise ValueError("finite phase cuts require sparse resonance axes")
    ray_families = [(p, [ray_components(rows) for rows in array(item["sums"], "ray sums", 1, 16)])
                    for p, item in axes["ray_families"]]
    dense = [(p, integer(item["K"], "coefficient cap", 1, 10**2048)) for p, item in axes["dense"]]
    candidates = {}
    for candidate in array(spec.get("hall", []), "Hall candidates", 0, 8):
        fields(candidate, "name matrix dimensions weights", required="name matrix", label="Hall candidate")
        name = candidate["name"]
        if not isinstance(name, str) or not name or name in candidates:
            raise ValueError("Hall candidate names must be nonempty and distinct")
        candidates[name] = hall_inputs({key: value for key, value in candidate.items() if key != "name"})
    if "target" in spec:
        return phase40_result("missing_checker", MULTI_PRIME_NOTE,
                              reason="No checker binds these representation candidates to a named target.")
    if not (primes or resonance or ray_families or dense or candidates):
        raise ValueError("submit at least one prime axis, relation or Hall candidate")

    relations = [log_phase_relation(primes, row, terms) for row in harmonics]
    for axis in resonance:
        axis["status"] = condition_status(axis["has_resonant_cell"])
    samples = []
    for x in cuts:
        values = {}
        for axis in resonance:
            p = axis["p"]
            t = Fraction(x, ray_end(1, p, x))
            values[p] = next(c["value"] for c in axis["cells"] if c["lo"] <= t < c["hi"])
        simultaneous = not any(values.values())
        samples.append({"cut": x, "values": values, "simultaneous_resonance": simultaneous,
                        "status": condition_status(simultaneous)})
    ranks = [ray_rank_profile(sums, base, p) for p, sums in ray_families]
    thresholds = []
    for p, coefficient_cap in dense:
        order = ray_order(base, p)
        if order > 256:
            raise SearchLimit("dense radix order exceeds 256")
        radix = base**order
        threshold = radix * (radix - 1) + 1 if p != 2 else radix**2 + (radix - 1) // 2
        fills = coefficient_cap >= threshold
        thresholds.append({"p": p, "B": radix, "K": coefficient_cap, "threshold": threshold,
                           "fills_convex_hull": fills, "status": condition_status(fills), "evidence": "Paper proof"})
    hall = []
    for name, inputs in candidates.items():
        result = hall_constraints(*inputs)
        if "rank" not in result or result.get("dimensions_pass_hall") is None:
            status = "missing_theorem_hypothesis"
        elif result["violation"]:
            status = "proven_mathematical_rejection"
        else:
            status = "valid_finite_certificate"
        hall.append(dict(result, name=name, status=status, pruned=status == "proven_mathematical_rejection"))
    statuses = {row["status"] for row in [*relations, *resonance, *samples, *ranks, *thresholds, *hall]}
    status = next((s for s in ("missing_theorem_hypothesis", "proven_mathematical_rejection") if s in statuses),
                  "valid_finite_certificate")
    return phase40_result(status, MULTI_PRIME_NOTE, evidence="Finite certificate",
                          relations=relations, declared_phase_torus_dimension=len(primes) if 0 < len(primes) <= 2 else None,
                          resonance=resonance, cut_samples=samples,
                          simultaneous_resonance_excluded=bool(resonance) and any(not a["has_resonant_cell"] for a in resonance),
                          ray_ranks=ranks, dense_thresholds=thresholds, hall=hall)


PHASE40_OPERATIONS = {function.__name__: function for function in
                      (multicutoff, weight_cone, reset_check, partition_plan, multi_prime)}
PHASE40_SOURCES = {"multicutoff": CUTOFF_NOTE, "weight_cone": WEIGHT_NOTE, "reset_check": PACKET_NOTE,
                   "partition_plan": COMPLETION_NOTE, "multi_prime": MULTI_PRIME_NOTE}


OPERATIONS = {function.__name__: function for function in
              (templates, match, rewrite, cancel, group, partition, residual, explain,
               moments, frontier, protect, carry_dual, entropy_rank)}
OPERATIONS.update(PHASE40_OPERATIONS)


def reject_inexact(token):
    raise ValueError(f"non-integer JSON number {token!r}; use an exact rational string")


def unique_object(items):
    result = dict(items)
    if len(result) != len(items):
        raise ValueError("synthesis JSON objects must have distinct keys")
    return result


def validate_exact_input(value):
    if isinstance(value, dict):
        for item in value.values():
            validate_exact_input(item)
    elif isinstance(value, (list, tuple)):
        for item in value:
            validate_exact_input(item)
    elif value is not None and not isinstance(value, (bool, int, str, Fraction)):
        raise ValueError("synthesis inputs use integers and exact rational strings")


def run(action, spec):
    """Run an operation on a JSON-style object, preserving exact fractions."""
    if not isinstance(spec, dict):
        raise ValueError("synthesis input must be a JSON object")
    if action not in OPERATIONS:
        raise ValueError(f"unknown synthesis action {action!r}")
    validate_exact_input(spec)
    arguments = spec.copy()
    formal = arguments.pop("require_formal", False) if action == "rewrite" else False
    if type(formal) is not bool:
        raise ValueError("require_formal must be Boolean")
    try:
        result = OPERATIONS[action](arguments)
    except SearchLimit as error:
        if action not in PHASE40_OPERATIONS:
            raise
        source = PHASE40_SOURCES[action]
        if action == "partition_plan" and arguments.get("mode") == "window":
            source = CUTOFF_NOTE if arguments.get("filter") == "coprime10" else WINDOW_NOTE
        result = phase40_result("incomplete_search", source, reason=str(error))
    if formal and result["formal_series_equality"] is not True:
        result.update(status="rejected", failed_hypothesis="formal series equality is required")
    return {"schema": 1, "operation": action, "input": spec, **result}
