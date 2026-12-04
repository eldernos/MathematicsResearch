"""Exportable certificates and an independent replay entry point."""

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import subprocess

import representation_synthesis as toolbox

from .discovery import PHASE43_THEOREMS, PHASE44_ADAPTERS, PHASE45_ADAPTERS, PHASE46_ADAPTERS, candidate, order_extension
from .math_adapters import CHECKERS, Unsupported
from .proof_accessibility import profiles

SCHEMA = 1
PHASE44_CHECKPOINT_CHECKER = "a83fc68f288ec3c44918269649a9623f5503f95102d765c0973a44b14071ef2d"
PHASE44_BASE_CHECKER = "fc3aeeabd834d6e01228cf8a8c54498a0f155504ee07bd0a3aafee69b4323a9e"
PHASE45_CHECKER = "a2d906edcd09bfd3dea56e305feb5490620bd5578410b34596bafe717e6f8b4d"
PRE_PROFILE_CHECKERS = {PHASE44_CHECKPOINT_CHECKER, PHASE44_BASE_CHECKER}
COMPATIBLE_CHECKERS = PRE_PROFILE_CHECKERS | {PHASE45_CHECKER}
ROOT = Path(__file__).resolve().parents[2]
CHECKER_FILES = (
    "arithmetic_engine/math_adapters.py", "arithmetic_engine/discovery.py", "arithmetic_engine/verifier.py", "representation_synthesis.py",
    "research_tools.py", "phase40_signed_lambert_astra.py", "phase41_signed_octal_binary_astra.py",
    "phase43_automata_discrepancy_gemini.py", "phase43_intrinsic_transfer_sol.py", "phase43_wildcard_sonnet.py",
    "arithmetic_engine/phase44.py", "arithmetic_engine/phase44_balance.py", "arithmetic_engine/proof_accessibility.py",
    "arithmetic_engine/log_nullspace.py",
    "phase44_arithmetic_balance_sol.py", "phase44_order_extension_sol.py", "phase44_wildcard_sol.py",
    "arithmetic_engine/phase44_wave2.py", "phase44_classical_intrinsic_sol.py",
    "phase44_general_discovery_sol.py", "phase44_wildcard_sonnet.py",
    "arithmetic_engine/phase45_adapters.py", "phase45_ab_wrap_recurrence_sol.py",
    "arithmetic_engine/phase46_occurrence.py", "phase46_a_digit_recurrence_sol.py",
    "phase46_de_log_order_sol.py", "phase46_wildcard_sol.py",
)


def json_keys(value):
    if isinstance(value, dict):
        return {str(key): json_keys(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_keys(item) for item in value]
    if isinstance(value, Fraction):
        return str(value)
    if type(value) in (int, bool, str, type(None)):
        return value
    raise ValueError("certificate data must use exact JSON scalars")


def encode(value):
    return json.dumps(json_keys(value), sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(value):
    return hashlib.sha256(encode(value).encode("utf-8")).hexdigest()


def decode(data):
    return json.loads(data, parse_float=toolbox.reject_inexact, parse_constant=toolbox.reject_inexact,
                      object_pairs_hook=toolbox.unique_object)


def read(path):
    return decode(Path(path).read_text(encoding="utf-8-sig"))


def fingerprint():
    # Universal newlines give the same mathematical source hash on Windows and Linux.
    return digest([((ROOT / "scripts" / name).read_text(encoding="utf-8")) for name in CHECKER_FILES])


def source_record():
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain", "--", "scripts"],
                                         cwd=ROOT, text=True))
    return {"revision": revision, "dirty_scripts": dirty, "checker_sha256": fingerprint()}


def certify(adapter, spec, source, *, receipt=None):
    if not isinstance(adapter, str) or adapter not in CHECKERS:
        raise Unsupported(f"no implemented checker for {adapter}")
    checker = source["checker_sha256"]
    if ((checker in PRE_PROFILE_CHECKERS and (adapter in PHASE44_ADAPTERS or adapter in PHASE45_ADAPTERS))
            or (checker in COMPATIBLE_CHECKERS and adapter in PHASE46_ADAPTERS)):
        raise ValueError("adapter was unavailable in the recorded checker source")
    toolbox.validate_exact_input(spec)
    if receipt is not None and adapter != "order-extension-synthesis":
        raise ValueError("solver receipt requires the order-extension adapter")
    try:
        result = order_extension(spec, receipt=receipt) if receipt is not None else CHECKERS[adapter](spec)
    except Unsupported as error:
        result = candidate(spec, str(error))
    parameters = result["parameters"]
    if checker not in PRE_PROFILE_CHECKERS:
        result["proof_accessibility"] = profiles(adapter, parameters, result)
    return {
        "schema": SCHEMA, "id": digest([adapter, parameters, source["checker_sha256"]]), "adapter": adapter,
        "source_revision": source, "input": parameters,
        "reproduce": "python scripts/arithmetic_research_engine.py verify CERTIFICATE.json",
        "result": result,
    }


def certify_recorded(adapter, spec, source, *, receipt=None):
    checker = source["checker_sha256"]
    if checker not in COMPATIBLE_CHECKERS and checker != fingerprint():
        raise ValueError("certificate requires its recorded checker source")
    if checker == PHASE44_CHECKPOINT_CHECKER and adapter == "phi-undilated-order" and "max_half_period" in spec:
        raise ValueError("the recorded theta checker had a fixed half-period cap")
    certificate = certify(adapter, spec, source, receipt=receipt)
    if checker == PHASE44_CHECKPOINT_CHECKER and adapter in PHASE43_THEOREMS:
        result = certificate["result"]
        result["theorem_ids"] = []
        result.pop("scope_kind", None)
        result.pop("barrier_ids", None)
    return certificate


def replay(certificate):
    toolbox.fields(certificate, "schema id adapter source_revision input reproduce result",
                   required="schema id adapter source_revision input reproduce result")
    if type(certificate["schema"]) is not int or certificate["schema"] != SCHEMA:
        raise ValueError("unsupported certificate schema")
    source = certificate["source_revision"]
    toolbox.fields(source, "revision dirty_scripts checker_sha256", required="revision dirty_scripts checker_sha256")
    revision, checker = source["revision"], source["checker_sha256"]
    if (not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40,64}", revision)
            or type(source["dirty_scripts"]) is not bool
            or not isinstance(checker, str) or not re.fullmatch(r"[0-9a-f]{64}", checker)):
        raise ValueError("certificate requires its recorded checker source")
    result = certificate["result"]
    if not isinstance(result, dict):
        raise ValueError("certificate result must be an object")
    receipt = None
    if (certificate["adapter"] == "order-extension-synthesis" and isinstance(certificate["input"], dict)
            and not {"frequencies", "rational", "period"} & certificate["input"].keys()):
        witness = result.get("witness")
        receipt = witness.get("solver_receipt") if isinstance(witness, dict) else None
        if not isinstance(receipt, dict):
            raise ValueError("order extension requires a solver receipt")
    expected = certify_recorded(certificate["adapter"], certificate["input"], source, receipt=receipt)
    if encode(expected) != encode(certificate):
        raise ValueError("certificate differs from exact replay")
    return {"status": "verified", "id": expected["id"], "result_status": expected["result"]["status"]}
