"""Exact, bounded representation synthesis for the Phase 38 research toolbox."""

from collections import defaultdict, deque
from fractions import Fraction
from functools import cache
from itertools import combinations
import json
from math import factorial, gcd, isqrt, lcm, prod
from pathlib import Path
import re
import tomllib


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
        return Fraction(value)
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


def fields(record, allowed):
    unknown = record.keys() - set(allowed.split())
    if unknown:
        raise ValueError(f"unsupported fields: {', '.join(sorted(unknown))}")


def factor(n):
    """Trial-factor exactly or report that the factor search exceeded its bound."""
    powers = {}
    if n % 2 == 0:
        powers[2] = (n & -n).bit_length() - 1
        n >>= powers[2]
    p = 3
    while p * p <= n:
        if p > 100_000:
            raise ValueError("prime factor search exceeded trial divisor 100000")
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
    graph = json.loads((ROOT / GRAPH).read_text(encoding="utf-8"))
    return {node["id"]: node for node in graph["nodes"]}, graph["edges"]


@cache
def registry_family(family):
    path = f"docs/registry/{family}.toml"
    with (ROOT / path).open("rb") as stream:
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
        raise ValueError("CR-01 computation is bounded to 4096 cells")
    reductions = {m: polynomial_remainder([0] * (m % order) + [1], phi)
                  for m in coefficients}
    next_change = {m: m * p for m in coefficients}
    current = {m: a / m for m, a in coefficients.items()}
    cells = []
    for u in range(1, p * scale):
        for m in next_change:
            if next_change[m] == u:
                current[m] /= p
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
        tv_square = width * (1 - floor) * log_bound / 2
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
                "gamma": gamma, "strict_radius": gamma / 2, "violating_pairs": violations,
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
        tv = (sum((abs(Fraction(count, n) - Fraction(1, size)) for count in counts.values()), Fraction(0))
              + Fraction(size - len(counts), size)) / 2
        return {"status": "certified", "start": start, "n": n, "word_counts": dict(counts),
                "outside_dictionary_mass": bad, "uniform_tv": tv,
                "source": DISCREPANCY_NOTE, "theorem": "GF-192 local word-law input",
                "evidence": "Finite certificate"}
    raise ValueError(f"unknown residual method {method!r}")


OPERATIONS = {function.__name__: function for function in
              (templates, match, rewrite, cancel, group, partition, residual, explain)}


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
    result = OPERATIONS[action](arguments)
    if formal and result["formal_series_equality"] is not True:
        result.update(status="rejected", failed_hypothesis="formal series equality is required")
    return {"schema": 1, "operation": action, "input": spec, **result}
