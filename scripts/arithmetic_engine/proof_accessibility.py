"""Proof hypotheses ordered by implication within a common objective and scope."""

from fractions import Fraction
from hashlib import sha256
import json

from .phase46_occurrence import OBJECTIVES as RESEARCH_OBJECTIVES


IDENTITY = "exact_classical_target_identity"
PRECISION = "valid_actual_precision"
WINDOW = "useful_observation_window"
SYMMETRY = "certified_digit_state_symmetry"
CARRY = "verified_first_order_carry_identity"
LAW = "exact_local_digit_law"
LOWER = "verified_lower_order_uniformity"
PARAMETERIZED = "parameterized_uniformity_certificate"
OBLIGATION = "remaining_arithmetic_obligation"
OBJECTIVES = {
    "classical_digit_observation": (IDENTITY, PRECISION, WINDOW),
    "first_order_balance": (IDENTITY, LAW, LOWER),
    "carry_and_state_symmetry": (IDENTITY, SYMMETRY, CARRY, LAW),
    "finite_order_extension": (LAW, LOWER, PARAMETERIZED),
}
OPTIONAL = {
    "first_order_balance": (PRECISION, WINDOW, SYMMETRY, CARRY, PARAMETERIZED),
    "carry_and_state_symmetry": (LOWER,),
}
CLASSICAL_CHECKERS = {
    "rational-log", "log-identity", "log-chamber", "gaussian-arctangent", "quadratic-l-value",
    "bbp-polylog", "legendre-window", "ln2-transition-menu", "ln2-twelve-node-endpoint",
}
CONDITION_NAMES = tuple(dict.fromkeys(k for keys in OBJECTIVES.values() for k in keys))
ALL_OBJECTIVES = set(OBJECTIVES) | RESEARCH_OBJECTIVES
OCCURRENCE_STAGES = {"Finite certificate": "finite", "Conditional": "conditional", "Paper proof": "paper"}
REAL_TARGET = "arithmetic_transfer_to_target_real"
SIEVE_TARGETS = {"binary-ln2": "BC-09", "ternary-ln2": "BC-09", "binary-ln3": "ln 3",
                 "bc24": "BC-24", "bc26": "BC-26", "bbp-pi": "pi"}
CARRY_CONCLUSION = "finite collective carry telescope for the submitted rational summands"


def subject_hash(spec):
    return sha256(json.dumps(spec, sort_keys=True, default=str, separators=(",", ":")).encode("utf-8")).hexdigest()


def profiles(adapter, spec, result):
    if "occurrence" in result:
        return occurrence_profiles(adapter, spec, result)
    verified = set(result.get("proof_conditions", []))
    conclusions = set(result.get("supported_conclusions", []))
    obligations = set(result.get("missing_hypotheses", []))
    target = result.get("canonical_target", spec.get("target"))
    if result.get("target_prime_exponents") == {"2": "1"} or target in ({"2": "1"}, "ln 2"):
        target = "BC-09"
    if adapter == "arithmetic-balance-certificate" and spec.get("kind") in {"ln2-taylor", "reflection-obstruction"}:
        target = "BC-09"
    carry_model = None
    identity_evidence = None
    if adapter == "finite-family-sieve":
        target = SIEVE_TARGETS.get(spec["source"])
        identity_evidence = "External input" if target is not None else None
        # Older stored results used the parent target scope for these claims.
        verified.difference_update({IDENTITY, CARRY})
        conclusions.discard(CARRY_CONCLUSION)
        if "carry" in result.get("witness", {}):
            carry_model = subject_hash(spec["carry"])
    if adapter == "arithmetic-balance-certificate" and spec.get("kind") in {
        "ln2-taylor", "packet-budget", "local-model", "state-groups"
    }:
        verified.discard(LAW)
    subject = None
    if target is None:
        # Anonymous laws and model inputs retain their own proof subjects.
        target = adapter
        subject = subject_hash(spec)
    if (adapter in CLASSICAL_CHECKERS and result.get("status") == "exact_identity_verified" and isinstance(target, str) and
            target in {"BC-09", "BC-24", "BC-25", "BC-26", "pi", "pi/4"}):
        verified.add(IDENTITY)
    if IDENTITY in verified:
        conclusions.add("exact identity with the stated target")
    if result.get("actual_precision_bits") is not None:
        verified.add(PRECISION)
        conclusions.add("certified finite approximation precision")
    if Fraction(result.get("usable_post_clearing_window", 0)) > 0:
        verified.add(WINDOW)
        conclusions.add("positive finite post-clearing digit window")
    if adapter == "quadratic-digit-law" and result.get("marginals"):
        verified.add(LAW)
        if all(row["order"] >= 1 for row in result["marginals"]):
            verified.add(LOWER)
        conclusions.add("exact digit law on the specified start positions")
    if adapter in {"rational-log", "log-identity"} and not obligations:
        obligations.add("arithmetic law for the classical target digits")
    evidence = result.get("mathematical_evidence", "Finite certificate")
    radix = spec.get("b", spec.get("base"))
    if radix is None:
        radix = {"ternary-ln2": 3, "bbp-pi": 16}.get(spec.get("source"), 2) if adapter == "finite-family-sieve" else 2
    scope = dict(target=target, subject=subject, radix=radix,
                 starts=result.get("clock_scope", "all starts"), stride=spec.get("stride", 1),
                 offset=spec.get("offset", 0) if "stride" in spec else 0, proof_locator=result.get("proof_locator"),
                 evidence=evidence, order=spec.get("order", spec.get("max_order")),
                 finite_domain={key: spec[key] for key in ("length", "cutoff", "shift", "start", "stop", "N", "window_cap")
                                if key in spec})
    if identity_evidence:
        scope["target_identity_evidence"] = identity_evidence
    if carry_model:
        scope["submitted_carry_model"] = carry_model
    result_profiles = objective_profiles(scope, verified, conclusions, obligations)
    if carry_model:
        carry_scope = dict(scope, target="submitted rational carry model", subject=carry_model, radix=2, order=None,
                           finite_domain={"length": spec["carry"]["length"]})
        carry_scope.pop("target_identity_evidence", None)
        carry_profiles = objective_profiles(carry_scope, {CARRY}, {CARRY_CONCLUSION}, ())
        result_profiles.extend(p for p in carry_profiles if p["objective"] == "carry_and_state_symmetry")
    return result_profiles


def occurrence_scope(adapter, result):
    record = result["occurrence"]
    stage = OCCURRENCE_STAGES[result["mathematical_evidence"]]
    witness = result["witness"]
    kind = "real_number_family"
    objectives = record["objectives"]
    if stage == "finite":
        kind = "finite_window"
        # Older finite receipts used asymptotic objective names.
        if "lower_count" in objectives:
            objectives = ["finite_occurrence", "finite_lower_count"] + (
                ["finite_lower_frequency"] if adapter == "phase46-coverage-transfer" else [])
    elif adapter == "phase46-missing-digit-model":
        kind = "subshift_model"
    elif adapter == "phase46-order-lift" and "source_order" in witness:
        kind = "rational_period"
    word = record["target_word"]
    coverage = record["coverage"]
    finite_coverage = witness.get("finite_coverage")
    return dict(radix=record["radix"], target_word=None if word is None else list(word),
                target_digit=word[0] if word is not None and len(word) == 1 else None,
                coverage=str(coverage) if coverage is not None else None,
                finite_coverage=str(finite_coverage) if finite_coverage is not None else None,
                coverage_scope=stage if coverage is not None else None,
                conclusion_scope=stage, scope_kind=kind, objectives=objectives)


def occurrence_profiles(adapter, spec, result):
    research = occurrence_scope(adapter, result)
    objectives = research.pop("objectives")
    stage = research["conclusion_scope"]
    domain = None
    conditions = []
    obligations = list(result["missing_hypotheses"])
    if stage == "finite":
        domain = {key: result["witness"][key] for key in ("start", "stop", "prefix") if key in result["witness"]}
    elif stage == "conditional":
        conditions.append(OBLIGATION)
    if research["scope_kind"] == "rational_period":
        conditions.append(REAL_TARGET)
        obligations.append("prove the required limiting word frequencies for the intended real via its arithmetic expansion")
    elif research["scope_kind"] == "subshift_model":
        conditions.append(REAL_TARGET)
        obligations.append("prove that the intended real's canonical expansion belongs to the submitted subshift")
    scope = dict(target=result.get("canonical_target", adapter), subject=subject_hash(spec),
                 stride=spec.get("stride", 1), offset=spec.get("phase", 0) if adapter == "phase46-digit-word-hit" else 0,
                 open_problem_ids=[spec["open_problem"]] if "open_problem" in spec else [],
                 evidence=result["mathematical_evidence"], proof_locator=result["proof_locator"], finite_domain=domain,
                 **research)
    return [dict(objective=objective, scope=scope,
                 hypothesis_vector={"exact_predicate": "verified", **dict.fromkeys(conditions, "open")},
                 missing_conditions=conditions,
                 arithmetic_obligations=obligations, supported_conclusions=result["supported_conclusions"])
            for objective in objectives if objective in RESEARCH_OBJECTIVES]


def objective_profiles(scope, verified, conclusions, obligations):
    result_profiles = []
    for objective, required in OBJECTIVES.items():
        applicable = {*required, *OPTIONAL.get(objective, ())}
        if scope["subject"] is not None:
            applicable.discard(IDENTITY)
        states = {key: ("not_applicable" if key not in applicable else "verified" if key in verified else "open")
                  for key in CONDITION_NAMES}
        states[OBLIGATION] = "open" if obligations else "not_recorded"
        missing = [key for key in required if states.get(key) == "open"]
        if obligations:
            missing.append(OBLIGATION)
        result_profiles.append(dict(objective=objective, scope=scope, hypothesis_vector=states,
                                    missing_conditions=missing, arithmetic_obligations=sorted(obligations),
                                    supported_conclusions=sorted(conclusions)))
    return result_profiles


def coordinates(profile):
    return (
        frozenset(key for key, value in profile["hypothesis_vector"].items() if value == "verified"),
        frozenset(profile["missing_conditions"]), frozenset(profile["arithmetic_obligations"]),
        frozenset(profile["supported_conclusions"]),
    )


def improves(a, b):
    return a != b and a[0] >= b[0] and a[1] <= b[1] and a[2] <= b[2] and a[3] >= b[3]


class ProofFrontier:
    def __init__(self):
        self.groups = {}

    def add(self, identity, adapter, profile, scope_key):
        key = coordinates(profile)
        group = self.groups.setdefault((profile["objective"], scope_key), {})
        if key in group:
            row = group[key]
            row["equivalent_candidates"] += 1
            if identity < row["candidate"]:
                row.update(candidate=identity, adapter=adapter)
            return
        if any(improves(other, key) for other in group):
            return
        for other in [other for other in group if improves(key, other)]:
            del group[other]
        group[key] = dict(profile, candidate=identity, adapter=adapter, equivalent_candidates=1)

    def rows(self):
        return [row for _, group in sorted(self.groups.items())
                for row in sorted(group.values(), key=lambda row: row["candidate"])]

    def report(self, limit, *, objective=None, matches=None):
        objectives = (objective,) if objective else sorted(set(OBJECTIVES) | {key for key, _ in self.groups})
        counts = {name: dict(shown=0, omitted=0) for name in objectives}
        rows = []
        for row in self.rows():
            if row["objective"] not in counts or matches is not None and not matches(row):
                continue
            count = counts[row["objective"]]
            if count["shown"] < limit:
                rows.append(row)
                count["shown"] += 1
            else:
                count["omitted"] += 1
        return dict(proof_accessibility_frontier=rows, proof_accessibility_frontier_counts=counts)
