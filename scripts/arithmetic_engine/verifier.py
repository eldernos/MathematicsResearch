"""Exportable certificates and an independent replay entry point."""

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import subprocess

import representation_synthesis as toolbox

from .discovery import candidate
from .math_adapters import CHECKERS, Unsupported

SCHEMA = 1
ROOT = Path(__file__).resolve().parents[2]
CHECKER_FILES = (
    "arithmetic_engine/math_adapters.py", "arithmetic_engine/discovery.py", "arithmetic_engine/verifier.py", "representation_synthesis.py",
    "research_tools.py", "phase40_signed_lambert_astra.py", "phase41_signed_octal_binary_astra.py",
    "phase43_automata_discrepancy_gemini.py", "phase43_intrinsic_transfer_sol.py", "phase43_wildcard_sonnet.py",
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


def certify(adapter, spec, source):
    if not isinstance(adapter, str) or adapter not in CHECKERS:
        raise Unsupported(f"no implemented checker for {adapter}")
    toolbox.validate_exact_input(spec)
    try:
        result = CHECKERS[adapter](spec)
    except Unsupported as error:
        result = candidate(spec, str(error))
    parameters = result["parameters"]
    return {
        "schema": SCHEMA, "id": digest([adapter, parameters, source["checker_sha256"]]), "adapter": adapter,
        "source_revision": source, "input": parameters,
        "reproduce": "python scripts/arithmetic_research_engine.py verify CERTIFICATE.json",
        "result": result,
    }


def replay(certificate):
    toolbox.fields(certificate, "schema id adapter source_revision input reproduce result",
                   required="schema id adapter source_revision input reproduce result")
    if type(certificate["schema"]) is not int or certificate["schema"] != SCHEMA:
        raise ValueError("unsupported certificate schema")
    source = certificate["source_revision"]
    toolbox.fields(source, "revision dirty_scripts checker_sha256", required="revision dirty_scripts checker_sha256")
    if (not re.fullmatch(r"[0-9a-f]{40,64}", source["revision"]) or type(source["dirty_scripts"]) is not bool
            or source["checker_sha256"] != fingerprint()):
        raise ValueError("certificate requires its recorded checker source")
    expected = certify(certificate["adapter"], certificate["input"], source)
    if encode(expected) != encode(certificate):
        raise ValueError("certificate differs from exact replay")
    return {"status": "verified", "id": expected["id"], "result_status": expected["result"]["status"]}
