#!/usr/bin/env python3
"""Phase 45 Campaign IX Track T6 (Wave II): live agent workflow on the arithmetic research engine.

The script replays, in scratch directories only, the workflow a research agent follows after
discovering the repo-local `arithmetic-research-engine` skill:

  skill discovery -> seed deterministic fixtures through the engine -> catalogue queries and exact
  rational filters -> frontier, card and incomplete-evaluation inspection -> export and replay of
  certificates (CLI and HTTP) with independent Fraction checks -> read-only 403 rejection ->
  opt-in bounded request submission, deduplication and listing.

Every number the script checks is an integer, a Fraction or a string.  JSON read from the engine is
parsed with floats rejected, and a closing AST pass confirms that this file contains no float
literal, no numeric true division (`/` only joins paths) and no `float` call.  Nothing outside a temporary directory is written.
Finite digit measurements stay finite measurements.  Cross-provider AI review is not independent
human peer review.

Usage:  python scripts/phase45_t6_workflow_demo_sonnet.py            (exit 0 on success)
"""

import ast
from contextlib import closing
from fractions import Fraction
import hashlib
from http.client import HTTPConnection
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
import tomllib

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
CLI = SCRIPTS / "arithmetic_research_engine.py"
EXAMPLES = ROOT / "docs/engine/examples"
SKILLS = (ROOT / ".claude/skills/arithmetic-research-engine/SKILL.md",
          ROOT / ".agents/skills/arithmetic-research-engine/SKILL.md")
sys.path.insert(0, str(SCRIPTS))

from arithmetic_engine.api import ResearchAPI  # noqa: E402
from arithmetic_engine.config import Config  # noqa: E402
from arithmetic_engine.dashboard import ThreadingHTTPServer, make_handler  # noqa: E402
from arithmetic_engine.discovery import EvaluationLimit  # noqa: E402
from arithmetic_engine.verifier import COMPATIBLE_CHECKERS, certify, fingerprint  # noqa: E402

RECEIPT = {}
ENV = {}  # environment for owner-configured CLI calls; set by main() once fixtures exist
LN2_OBLIGATION = "all-scale control of the centered rational state sum and positive wrap duration"
UNPROVEN_PREMISE = "proof that all subsequential arithmetic word laws satisfy these premises"


class Failure(AssertionError):
    pass


def check(condition, message):
    if not condition:
        raise Failure(message)


def step(title):
    print(f"\n== {title}", flush=True)


def reject_float(text):
    raise ValueError(f"floating-point literal {text!r} in exact engine data")


def loads(text):
    return json.loads(text, parse_float=reject_float, parse_constant=reject_float)


# ---------------------------------------------------------------------------------------------
# Process and HTTP helpers
# ---------------------------------------------------------------------------------------------

def clean_environment(**extra):
    env = {key: value for key, value in os.environ.items() if not key.startswith("ARITHMETIC_ENGINE_")}
    env.update(PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    # Ignore any owner configuration file (for example a configured research API URL): the demonstration
    # must see only the scratch fixtures it seeds.
    if "config_home" in ENV:
        env["XDG_CONFIG_HOME"] = ENV["config_home"]
    env.update(extra)
    return env


def cli(*args, env=None, expect=(0,)):
    result = subprocess.run([sys.executable, str(CLI), *map(str, args)], capture_output=True, text=True,
                            encoding="utf-8", cwd=ROOT, env=env or ENV.get("current") or clean_environment())
    check(result.returncode in expect, f"cli {args[0]} exited {result.returncode}: {result.stderr.strip()[:400]}")
    return result


def cli_json(*args, env=None):
    return loads(cli(*args, env=env).stdout)


def http(port, path, method="GET", value=None, headers=None):
    body = None if value is None else json.dumps(value).encode("utf-8")
    headers = dict(headers or {})
    if body is not None:
        headers.setdefault("Content-Type", "application/json")
    with closing(HTTPConnection("127.0.0.1", port, timeout=30)) as connection:
        connection.request(method, path, body, headers)
        with connection.getresponse() as response:
            return response.status, loads(response.read().decode("utf-8"))


class Listener:
    """`api-serve` as an owner would launch it: a loopback-only subprocess on an ephemeral port."""

    def __init__(self, data, state, *flags):
        self.command = [sys.executable, str(CLI), "api-serve", "--host", "127.0.0.1", "--port", "0",
                        "--data-dir", str(data), "--state-dir", str(state), *flags]

    def __enter__(self):
        self.process = subprocess.Popen(self.command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                                        encoding="utf-8", cwd=ROOT, env=clean_environment())
        line = self.process.stdout.readline()
        found = re.fullmatch(r"Research API listening on http://127\.0\.0\.1:([0-9]+)\s*", line)
        check(found is not None, f"api-serve did not announce a loopback port: {line!r}")
        self.port = int(found[1])
        return self

    def __exit__(self, *exc):
        self.process.terminate()
        try:
            self.process.wait(timeout=20)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()
        for stream in (self.process.stdout, self.process.stderr):
            stream.close()


# ---------------------------------------------------------------------------------------------
# Exact-arithmetic helpers
# ---------------------------------------------------------------------------------------------

def decimal_string(value, places):
    """Truncate a Fraction to `places` decimal digits using integers only."""
    sign = "-" if value < 0 else ""
    scaled = abs(value.numerator) * 10 ** places // value.denominator
    digits = str(scaled).rjust(places + 1, "0")
    return f"{sign}{digits[:-places]}.{digits[-places:]}"


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def snapshot(directory):
    return {path.name: sha256_file(path) for path in sorted(Path(directory).iterdir())}


def paged(*filters, env=None):
    rows, offset = [], 0
    while True:
        page = cli_json("query", *filters, "--limit", "200", "--offset", str(offset), env=env)
        rows.extend(page["certificates"])
        offset += 200
        if offset >= page["total"]:
            check(len(rows) == page["total"], "paged rows differ from the reported total")
            return rows


def fractions_of(rows, key):
    return {row["id"]: Fraction(row[key]) for row in rows if row[key] is not None}


# ---------------------------------------------------------------------------------------------
# Independent (engine-free) replays: integers and Fractions only
# ---------------------------------------------------------------------------------------------

def independent_ln2_taylor(certificate):
    """Rational states frac(2^k T_k) and binary digits of ln 2, from the series sum 1/(j 2^j)."""
    length = certificate["input"]["length"]
    witness = certificate["result"]["witness"]
    partial, states = Fraction(0), []
    for k in range(1, length + 1):
        partial += Fraction(1, k * 2 ** k)
        scaled = partial * 2 ** k
        states.append(str(scaled - (scaled.numerator // scaled.denominator)))
    check(states == witness["rational_states"], "independent ln 2 rational states differ from the certificate")
    terms = 60
    low = sum(Fraction(1, j * 2 ** j) for j in range(1, terms + 1))
    high = low + Fraction(1, 2 ** terms)      # the tail of the series is below 2^-terms
    digits = []
    for i in range(1, length + 1):
        floor_low, floor_high = (low * 2 ** i) // 1, (high * 2 ** i) // 1
        check(floor_low == floor_high, "series enclosure does not decide a binary digit")
        digits.append(floor_low % 2)
    check(digits == witness["digits"], "independent binary digits of ln 2 differ from the certificate")
    check(sum(digits) == witness["ones"][0], "independent count of ones differs from the certificate")
    return {"rational_states": states, "digits": digits}


def cyclic_orders(period, widths):
    """Exact periodic word frequencies and the largest width with uniform frequencies."""
    exact = 0
    table = {}
    for width in widths:
        counts = {}
        for start in range(len(period)):
            word = tuple(period[(start + offset) % len(period)] for offset in range(width))
            counts[word] = counts.get(word, 0) + 1
        frequencies = {word: Fraction(count, len(period)) for word, count in counts.items()}
        table[width] = sorted(str(value) for value in frequencies.values())
        if len(frequencies) == 2 ** width and set(frequencies.values()) == {Fraction(1, 2 ** width)} and exact == width - 1:
            exact = width
    return exact, table


def independent_gaussian_unit(certificate):
    """Product of (1 + i x)^c over Gaussian rationals equals a positive multiple of 1 + i (angle pi/4)."""
    spec = certificate["input"]
    check(spec["target"] == "pi/4", "expected a pi/4 arctangent identity")
    real, imaginary = Fraction(1), Fraction(0)
    for node, coefficient in zip(spec["nodes"], spec["coefficients"]):
        base = (Fraction(1), Fraction(node))
        power = int(coefficient)
        if power < 0:
            norm = base[0] ** 2 + base[1] ** 2
            base, power = (base[0] * norm ** -1, -base[1] * norm ** -1), -power
        for _ in range(power):
            real, imaginary = real * base[0] - imaginary * base[1], real * base[1] + imaginary * base[0]
    check(real == imaginary and real > 0, "Gaussian product is not a positive multiple of 1 + i")
    return {"product": [str(real), str(imaginary)]}


def independent_theta_counts(certificate):
    counts = certificate["result"]["word_counts"]
    if not counts:
        result = certificate["result"]
        check(result["exact_normality_order"] == result["order_ceiling"] == 1, "no counts recorded but ceiling exceeds one")
        return {"word_counts": "none recorded", "exact_order": 1, "basis": "order ceiling 1 from the odd-order obstruction"}
    totals = {sum(values) for values in counts.values()}
    check(len(totals) == 1, "word counts of different widths cover different periods")
    exact = 0
    for width in sorted(counts, key=int):
        values = counts[width]
        check(len(values) == 2 ** int(width), "word-count table has the wrong number of words")
        if len(set(values)) == 1 and exact == int(width) - 1:
            exact = int(width)
    check(exact == certificate["result"]["exact_normality_order"], "exact order differs from the recorded word counts")
    return {"period": str(totals.pop()), "exact_order": exact}


# ---------------------------------------------------------------------------------------------
# The workflow
# ---------------------------------------------------------------------------------------------

def skill_discovery():
    step("1. Skill discovery and manifest check")
    check(sys.version_info >= (3, 11), "the skill requires Python 3.11 or later")
    manifests = [path.read_bytes() for path in SKILLS]
    check(manifests[0] == manifests[1], "the .claude and .agents skill manifests differ")
    text = manifests[0].decode("utf-8").replace(chr(13) + chr(10), chr(10))   # checkouts may apply CRLF
    front = re.match(r"---\nname: ([a-z-]+)\ndescription: (.+)\n---\n", text)
    check(front is not None and front[1] == "arithmetic-research-engine", "skill frontmatter is malformed")
    usage = cli("--help").stdout
    spans = re.findall(r"`(?:python scripts/arithmetic_research_engine\.py )?([a-z]+(?:-[a-z]+)*)(?: [^`]*)?`", text)
    commands = sorted({word for word in spans if word in {"catalog", "query", "card", "jobs", "frontiers", "export",
                                                          "verify", "request-submit"}})
    check(commands == ["card", "catalog", "export", "frontiers", "jobs", "query", "request-submit", "verify"],
          f"skill omits a core command: {commands}")
    missing = [command for command in commands if command not in usage]
    check(not missing, f"skill names commands absent from the CLI: {missing}")
    links = re.findall(r"\]\(((?:\.\./)+docs/engine/[a-z-]+\.md)\)", text)
    check(links and all((SKILLS[0].parent / link).resolve().is_file() for link in links), "skill links do not resolve")
    RECEIPT["skill"] = {"manifests_identical": True, "name": front[1], "sha256": hashlib.sha256(manifests[0]).hexdigest(),
                        "commands_checked": commands, "linked_docs": len(links)}
    print("  both manifests identical; commands exist:", ", ".join(commands))


def seed_fixtures(data, budget_data, work):
    step("2. Seed deterministic scratch fixtures through the engine CLI")
    database = data / "research.sqlite"
    theta = work / "theta-window.json"
    theta.write_text(json.dumps({"mode": "verify", "bounds": [
        {"adapter": "phi-undilated-order", "label": "odd core 3 ceiling 1", "input": {"d": 1002825, "max_k": 3}},
        {"adapter": "phi-undilated-order", "label": "ceiling 3 candidate", "input": {"d": 1000035, "max_k": 3}},
        {"adapter": "phi-undilated-order", "label": "ceiling 5 candidate", "input": {"d": 1003561, "max_k": 3}}]}),
        encoding="utf-8")
    jobs = []
    for name in ("regressions", "logarithms", "phase44-first-order-balance", "phase44-order-extension",
                 "mixed-clocks-v2", "digit-discovery"):
        jobs.append(EXAMPLES / f"{name}.json")
    jobs.append(theta)
    totals = 0
    for config in jobs:
        submitted = cli_json("submit", database, config)
        totals += submitted["work_units"]
    report = cli_json("run", database, "--workers", "1", "--memory-mib", "512", "--disk-mib", "128")
    states = [job["status"] for job in report["jobs"]]
    check(states and set(states) == {"completed"}, f"seed jobs did not all complete: {states}")
    RECEIPT["seed"] = {"jobs": len(jobs), "work_units": totals, "job_status": "all completed"}
    print(f"  {len(jobs)} jobs, {totals} work units, all completed")

    # A separate database whose half-period budget is deliberately too small: unevaluated, not obstructed.
    budget = budget_data / "budget.sqlite"
    cli_json("submit", budget, theta)
    cli("run", budget, "--workers", "1", "--memory-mib", "512", "--disk-mib", "128", "--max-half-period", "100",
        expect=(0, 3))
    return database, budget


def catalogue_survey(env):
    step("3. Catalogue, problems and exact filters")
    catalog = cli_json("catalog", env=env)
    check(catalog["data_root_status"] == "available" and len(catalog["databases"]) == 1, "unexpected catalogue")
    problems = cli_json("problems", env=env)
    by_family = {row["id"]: sum(row["counts"].values()) for row in problems["theorem_family"]}
    rows = paged(env=env)
    check(len(rows) == catalog["databases"][0]["candidate_count"], "catalogue count differs from the query total")
    adapters = {}
    for row in rows:
        adapters[row["adapter"]] = adapters.get(row["adapter"], 0) + 1
    for adapter in ("rational-log", "mixed-degree-word-law", "quadratic-digit-law", "arithmetic-balance-certificate",
                    "order-extension-synthesis", "polynomial-phase-order", "gaussian-arctangent",
                    "quadratic-l-value", "phi-undilated-order"):
        check(adapters.get(adapter, 0) > 0 and by_family.get(adapter) == adapters[adapter],
              f"problems and query disagree about {adapter}")
    RECEIPT["catalogue"] = {"databases": 1, "certificates": len(rows), "by_adapter": dict(sorted(adapters.items()))}
    print("  certificates by adapter:", dict(sorted(adapters.items())))

    # Constant lookups: the name "ln 2" and the roster identifier BC-09 select the same rows.
    by_name = {row["id"] for row in paged("--target-constant", "ln 2")}
    by_roster = {row["id"] for row in paged("--target-constant", "BC-09")}
    check(by_name == by_roster and len(by_name) > 40, "ln 2 and BC-09 select different certificates")
    pi_over_four = paged("--target-constant", "pi/4")
    check(len(pi_over_four) == 1 and pi_over_four[0]["adapter"] == "gaussian-arctangent", "Machin lookup failed")

    # Exact rational filters against an independent Fraction computation, including inclusive boundaries.
    ln2_rows = [row for row in paged("--target-constant", "ln 2") if row["adapter"] == "rational-log"]
    margins, denominators = fractions_of(ln2_rows, "margin"), fractions_of(ln2_rows, "denominator")
    check(len(margins) > 20, "too few exact margins for a threshold test")
    ordered = sorted(margins.values())
    threshold = ordered[len(ordered) // 2]
    ceiling = sorted(denominators.values())[len(denominators) * 3 // 4]
    expected = {key for key, margin in margins.items() if margin >= threshold and denominators.get(key, ceiling + 1) <= ceiling}
    got = {row["id"] for row in paged("--target-constant", "ln 2", "--theorem-family", "rational-log",
                                      "--min-margin", str(threshold), "--max-denom", str(ceiling))}
    check(got == expected and expected, "CLI exact filter differs from the independent Fraction filter")
    above = decimal_string(threshold, 40)
    if Fraction(above) <= threshold:
        above = decimal_string(threshold + Fraction(1, 10 ** 38), 40)
    strict = {row["id"] for row in paged("--target-constant", "ln 2", "--theorem-family", "rational-log",
                                         "--min-margin", above)}
    check(strict == {key for key, margin in margins.items() if margin >= Fraction(above)}, "boundary filter is not exact")
    check(len(strict) < len({key for key, margin in margins.items() if margin >= threshold}), "boundary did not exclude a row")
    RECEIPT["exact_filter"] = {"min_margin": str(threshold), "max_denom": str(ceiling), "matches": len(expected),
                               "boundary_excluded_by": above, "float_used": False}
    print(f"  --min-margin {threshold} --max-denom {ceiling}: {len(expected)} rows; boundary {above} is exact")

    # Sorting and pagination.
    ascending = [Fraction(row["margin"]) for row in paged("--target-constant", "ln 2", "--theorem-family", "rational-log",
                                                          "--sort=margin") if row["margin"] is not None]
    check(ascending == sorted(ascending), "margin sort is not ascending")
    first = cli_json("query", "--target-constant", "ln 2", "--limit", "10")
    seen, page = list(first["certificates"]), first
    while page["next_cursor"]:
        page = cli_json("query", "--target-constant", "ln 2", "--limit", "10", "--cursor", page["next_cursor"])
        seen.extend(page["certificates"])
    check(len({row["id"] for row in seen}) == len(seen) == first["total"], "cursor pagination duplicated or lost rows")

    # Stored replay flags are leads: nothing in a fresh database carries an ingestion receipt.
    check(cli_json("query", "--replay-verified", "true")["total"] == 0, "unexpected stored replay receipts")
    check(cli_json("query", "--replay-verified", "false")["total"] == len(rows), "replay-false count mismatch")
    return rows


def friction_probes(rows, env):
    step("4. Friction probes (observations, not assertions about intended behaviour)")
    registry = tomllib.loads((ROOT / "docs/benchmarks/open-problems.toml").read_text(encoding="utf-8"))
    registered = [entry["id"] for entry in registry["problem"]]
    catalogue = cli_json("problems", env=env)
    eop = cli_json("query", "--open-problem", registered[0], env=env)
    RECEIPT["probe_open_problem_registry"] = {
        "registered_ids_in_toml": registered, "ids_exposed_by_catalogue": [row["id"] for row in catalogue["open_problem_registry"]],
        "query_for_first_id_total": eop["total"], "query_error": None}
    print("  EOP registry:", len(registered), "ids in TOML;", len(catalogue["open_problem_registry"]), "exposed;",
          registered[0], "->", eop["total"], "rows")
    incomplete = [row for row in rows if row["status"] == "incomplete"]
    engine_status = {}
    for row in incomplete:
        engine_status[row["engine_status"]] = engine_status.get(row["engine_status"], 0) + 1
    RECEIPT["probe_status_mapping"] = {"rows_reported_incomplete": len(incomplete), "by_engine_status": engine_status}
    print("  rows reported 'incomplete' by engine_status:", engine_status)
    descending = cli("query", "--sort", "-normality_order", expect=(2,))
    RECEIPT["probe_sort_flag"] = {"space_separated_descending_sort_exit": descending.returncode}
    print("  `--sort -normality_order` exit", descending.returncode, "(use `--sort=-normality_order`)")


def research_inspection(env):
    step("5. Cards, frontiers, missing hypotheses and incomplete evaluations")
    balance = [row for row in paged("--theorem-family", "arithmetic-balance-certificate", "--target-constant", "ln 2")
               if row["evidence"] == "Finite certificate"]
    check(len(balance) == 1, "expected exactly one finite ln 2 balance certificate")
    ln2 = balance[0]
    card_text = cli("card", ln2["id"], "--format", "markdown", env=env).stdout
    card = cli_json("card", ln2["id"], env=env)
    check("## Missing hypotheses" in card_text and LN2_OBLIGATION in card_text, "ln 2 card lost its open obligation")
    check(card["evidence"] == "Finite certificate" and card["missing_hypotheses"] == [LN2_OBLIGATION], "ln 2 card scope")
    RECEIPT["ln2_card"] = {"catalogue_id": ln2["id"], "certificate_id": ln2["certificate_id"], "evidence": card["evidence"],
                           "missing_hypotheses": card["missing_hypotheses"], "replay": card["replay"]["status"]}

    frontiers = cli_json("frontiers", "--limit", "10", env=env)["proof_accessibility_frontier"]
    ln2_frontier = [entry for entry in frontiers if entry["scope"]["target"] == "BC-09"]
    obligations = {item for entry in ln2_frontier for item in entry["arithmetic_obligations"]}
    check(LN2_OBLIGATION in obligations, "ln 2 frontier does not record the centered-state obligation")
    objectives = sorted({entry["objective"] for entry in frontiers})
    one_objective = cli_json("frontiers", "--objective", "carry_and_state_symmetry", "--limit", "1", env=env)
    check(len(one_objective["proof_accessibility_frontier"]) == 1, "--limit 1 should cap rows per objective")
    RECEIPT["frontiers"] = {"objectives": objectives, "ln2_rows": len(ln2_frontier),
                            "ln2_missing_conditions": sorted({m for e in ln2_frontier for m in e["missing_conditions"]}),
                            "ln2_arithmetic_obligations": sorted(obligations)}
    print("  ln 2 frontier obligations:", sorted(obligations))

    return ln2


def missing_hypothesis_census(data, state):
    """In-process census over every card (same code path as the HTTP route)."""
    step("6. Missing-hypothesis census over every stored card")
    api = ResearchAPI(Config.load(data_dir=data, state_dir=state, environ={}))
    ids, offset = [], 0
    while True:
        _, page = api.handle("GET", "/api/v1/certificates", {"limit": "200", "offset": str(offset)})
        ids.extend(row["id"] for row in page["certificates"])
        offset += 200
        if offset >= page["total"]:
            break
    census, empty = {}, 0
    mixed = []
    for identity in ids:
        _, card = api.handle("GET", f"/api/v1/certificates/{identity}", {})
        statements = card["missing_hypotheses"] or []
        empty += not statements
        for statement in statements:
            census[statement] = census.get(statement, 0) + 1
        if card["adapter"] == "mixed-degree-word-law":
            mixed.append(card)
    check(census.get(LN2_OBLIGATION, 0) >= 1 and census.get(UNPROVEN_PREMISE, 0) >= 1, "expected missing hypotheses are absent")
    RECEIPT["missing_hypothesis_census"] = {"cards": len(ids), "cards_with_none_recorded": empty,
                                            "statements": dict(sorted(census.items()))}
    print(f"  {len(ids)} cards; {empty} record no missing hypothesis;", len(census), "distinct statements")

    # Mixed-clock frequency field: independent Fraction checks on the recorded width-two frequency tables.
    field = {}
    uniform_ids = set()
    for card in mixed:
        table = card["result"]["frequencies"]
        if card["parameters"]["width"] != 2 or any(set(entry) != {"1"} for entry in table.values()):
            continue
        values = tuple(Fraction(table[str(word)]["1"]) if str(word) in table else Fraction(0) for word in range(4))
        check(sum(values) == 1 and set(table) <= {"0", "1", "2", "3"}, "a width-two frequency table does not sum to one")
        field[values] = field.get(values, 0) + 1
        if set(values) == {Fraction(1, 4)}:
            uniform_ids.add(card["id"])
    flagged = {row["id"] for row in paged("--theorem-family", "mixed-degree-word-law", "--normality-order", "2",
                                          env=clean_environment(ARITHMETIC_ENGINE_DATA_DIR=str(data),
                                                                ARITHMETIC_ENGINE_STATE_DIR=str(state)))}
    check(flagged == uniform_ids and len(flagged) >= 1, "--normality-order 2 disagrees with exactly uniform width-two tables")
    RECEIPT["mixed_clock_field"] = {
        "width_two_tables": {"[" + ", ".join(map(str, key)) + "]": count for key, count in sorted(field.items())},
        "exactly_uniform_cards": len(uniform_ids)}
    print("  width-two frequency tables:", RECEIPT["mixed_clock_field"]["width_two_tables"])
    return api, mixed, uniform_ids


def mixed_clock_extension(mixed, uniform_ids):
    """Width-three/four re-evaluation of the exactly uniform width-two inputs (the research question)."""
    source = {"revision": "0" * 40, "dirty_scripts": False, "checker_sha256": fingerprint()}
    outcome = []
    for card in mixed:
        if card["id"] not in uniform_ids:
            continue
        for width in (3, 4):
            result = certify("mixed-degree-word-law", dict(card["parameters"], width=width), source)["result"]
            values = {str(value) for entry in result["frequencies"].values() for value in entry.values()}
            check(values == {"1/4"} and len(result["frequencies"]) == 4, "expected four equally likely words")
            check(result["exact_word_uniformity_order"] == 2, "expected exact word-uniformity order two")
            outcome.append({"d": card["parameters"]["d"], "finite_head": card["parameters"]["finite_head"],
                            "width": width, "words_occurring": 4, "each_frequency": "1/4", "exact_order": 2})
    check(outcome, "no uniform mixed clock to extend")
    RECEIPT["mixed_clock_extension"] = outcome
    print("  uniform d=5 clocks: only 4 words occur at widths 3 and 4, so exact order is 2:", len(outcome), "checks")


def incomplete_evaluations(budget_data, state):
    step("7. Unevaluated candidates versus obstructions (half-period budget 100)")
    env = clean_environment(ARITHMETIC_ENGINE_DATA_DIR=str(budget_data), ARITHMETIC_ENGINE_STATE_DIR=str(state))
    jobs = cli_json("jobs", env=env)["jobs"]
    check(len(jobs) == 1 and jobs[0]["domain_enumerated"] and not jobs[0]["evaluation_completed"], "budget job should be unevaluated")
    receipts = jobs[0]["incomplete_evaluations"]
    check(len(receipts) == 2 and all(r["error_type"] == "EvaluationLimit" for r in receipts), "expected two budget receipts")
    need = {r["required_resources"]["d"]: r["required_resources"]["half_period"] for r in receipts}
    check(need == {1000035: 210, 1003561: 476}, f"unexpected half-period needs {need}")
    card = cli_json("card", receipts[0]["card_id"], env=env)
    check(card["status"] == "incomplete" and card["incomplete_evaluation_reasons"] == ["theta half-period exceeds 100 rows"],
          "receipt card does not state the incomplete reason")
    job = jobs[0]["id"]
    retry = cli_json("retry-incomplete", budget_data / "budget.sqlite", "--job", job, "--max-half-period", "1000",
                     "--memory-mib", "512", "--disk-mib", "128", "--state-dir", state / "retry")
    check(retry["status"] == "completed" and not retry["incomplete_evaluations"], "retry did not complete")
    after = cli_json("jobs", env=env)["jobs"][0]
    check(after["evaluation_completed"] and after["incomplete_evaluation_count"] == 0, "job still unevaluated after retry")
    # Two production-shaped cases: the odd d = 1001155 and 1001755 exceed the default half-period cap of 200000
    # rows.  The engine refuses to evaluate them (a resource limit), which is not a mathematical obstruction.
    source = {"revision": "0" * 40, "dirty_scripts": False, "checker_sha256": fingerprint()}
    unevaluated = []
    for d in (1001155, 1001755):
        try:
            certify("phi-undilated-order", {"d": d, "max_k": 3}, source)
        except EvaluationLimit as limit:
            check("200000" in str(limit), "unexpected evaluation limit")
            unevaluated.append({"d": d, "reason": str(limit)})
        else:
            raise Failure(f"d={d} was evaluated; the default cap should leave it unevaluated")
    RECEIPT["incomplete_evaluations"] = {"default_cap_unevaluated": unevaluated, "reason": "theta half-period exceeds 100 rows", "required_half_periods": {str(k): v for k, v in sorted(need.items())},
                                         "retry_budget": 1000, "after_retry": "completed, 0 incomplete"}
    print("  unevaluated at budget 100; need half-periods", dict(sorted(need.items())), "-> complete at budget 1000")


def export_and_replay(data, state, rows, work):
    step("8. Export certificates (CLI and HTTP) and replay them independently")
    env = clean_environment(ARITHMETIC_ENGINE_DATA_DIR=str(data), ARITHMETIC_ENGINE_STATE_DIR=str(state))

    def pick(adapter, **match):
        found = [row for row in rows if row["adapter"] == adapter and all(row.get(k) == v for k, v in match.items())]
        return found

    ln2 = [row for row in pick("arithmetic-balance-certificate", evidence="Finite certificate") if "BC-09" in row["target_constants"]]
    machin = pick("gaussian-arctangent", target_constants=["pi/4"])
    extension = [row for row in pick("order-extension-synthesis") if row["normality_order"] == 2]
    theta = []
    for row in pick("phi-undilated-order"):
        theta.append(row)
    check(len(ln2) == 1 and len(machin) == 1 and len(extension) == 1 and len(theta) == 3, "fixture rows are missing")
    chosen = {"ln2-taylor-balance": ln2[0], "machin-pi-over-4": machin[0], "period-0011-order-two": extension[0]}
    for index, row in enumerate(theta):
        chosen[f"theta-window-{index}"] = row

    receipts, exported = [], {}
    for label, row in chosen.items():
        path = work / f"{label}.json"
        cli("export", row["id"], "--output", path, env=env)
        certificate = loads(path.read_text(encoding="utf-8"))
        exported[label] = certificate
        replay = cli_json("verify", path, env=env)
        check(replay["status"] == "verified" and replay["id"] == certificate["id"], f"replay of {label} failed")
        recorded = certificate["source_revision"]["checker_sha256"]
        check(recorded == fingerprint() or recorded in COMPATIBLE_CHECKERS, "recorded checker is not replayable here")
        receipts.append({"label": label, "catalogue_id": row["id"], "certificate_id": certificate["id"],
                         "adapter": certificate["adapter"], "result_status": replay["result_status"],
                         "checker_sha256": recorded, "source_revision": certificate["source_revision"]["revision"],
                         "dirty_scripts": certificate["source_revision"]["dirty_scripts"], "replay": replay["status"]})
        print(f"  replayed {label}: {replay['result_status']}")
        if label == "ln2-taylor-balance":
            tampered = loads(path.read_text(encoding="utf-8"))
            tampered["result"]["witness"]["digits"][0] = 1 - tampered["result"]["witness"]["digits"][0]
            bad = work / "ln2-tampered.json"
            bad.write_text(json.dumps(tampered), encoding="utf-8")
            rejected = cli("verify", bad, env=env, expect=(2,))
            check("differs from exact replay" in rejected.stderr, "tampering was not detected")
            receipts[-1]["tamper_check"] = "flipped first digit rejected: " + rejected.stderr.strip()
    RECEIPT["export_replay"] = receipts

    independent = {
        "ln2-taylor-balance": independent_ln2_taylor(exported["ln2-taylor-balance"]),
        "machin-pi-over-4": independent_gaussian_unit(exported["machin-pi-over-4"]),
    }
    period = exported["period-0011-order-two"]["input"]["period"]
    exact, table = cyclic_orders(period, (1, 2, 3))
    check(exact == exported["period-0011-order-two"]["result"]["exact_normality_order"] == 2, "period 0011 order differs")
    independent["period-0011-order-two"] = {"period": period, "exact_order": exact, "word_frequencies": table}
    for label in ("theta-window-0", "theta-window-1", "theta-window-2"):
        independent[label] = independent_theta_counts(exported[label])
    RECEIPT["independent_replay"] = independent
    print("  independent Fraction replays agree:", ", ".join(independent))
    return exported, chosen


def http_surface(data, state, chosen, work, snapshot_before):
    step("9. Read-only HTTP: queries, export parity and 403 on the request queue")
    results = {}
    with Listener(data, state) as server:
        status, health = http(server.port, "/api/v1/health")
        check(status == 200 and health["source_read_only"] is True and health["requests_enabled"] is False, "health")
        status, listing = http(server.port, "/api/v1/requests")
        check(status == 403, "GET /requests must be forbidden by default")
        body = {"adapter": "rational-log", "inputs": [{"target": "ln 2", "nodes": ["-1/2"], "coefficients": [-1],
                                                       "slopes": [1], "N": 8}], "max_candidates": 1, "max_wall_seconds": 30}
        status, refusal = http(server.port, "/api/v1/requests", "POST", body)
        check(status == 403 and "explicit permission" in refusal["error"], "POST must return 403 while read-only")
        results["read_only_post"] = {"status": status, "error": refusal["error"]}
        print("  POST /api/v1/requests ->", status, refusal["error"])

        # The CLI over HTTP matches the CLI over local files.
        api_env = clean_environment(ARITHMETIC_ENGINE_API_URL=f"http://127.0.0.1:{server.port}",
                                    ARITHMETIC_ENGINE_STATE_DIR=str(state / "client"), ARITHMETIC_ENGINE_DATA_DIR=str(data))
        local_env = clean_environment(ARITHMETIC_ENGINE_DATA_DIR=str(data), ARITHMETIC_ENGINE_STATE_DIR=str(state / "local"))
        via_http = cli_json("query", "--target-constant", "ln 2", "--limit", "5", env=api_env)
        via_files = cli_json("query", "--target-constant", "ln 2", "--limit", "5", "--local", env=api_env)
        via_local = cli_json("query", "--target-constant", "ln 2", "--limit", "5", env=local_env)
        check(via_http == via_files == via_local, "HTTP and local CLI queries differ")
        (work / "refused.json").write_text(json.dumps(body), encoding="utf-8")
        refused = cli("request-submit", work / "refused.json", env=api_env, expect=(2,))
        check("403" in refused.stderr, "CLI submission over the read-only API did not report 403")
        results["cli_over_http_submit"] = refused.stderr.strip()

        # Export parity for every certificate that the CLI exported.
        for label, row in chosen.items():
            status, over_http = http(server.port, f"/api/v1/certificates/{row['id']}/export")
            local = loads((work / f"{label}.json").read_text(encoding="utf-8"))
            check(status == 200 and over_http == local, f"HTTP export of {label} differs from the CLI export")
        results["export_parity"] = sorted(chosen)
        status, frontier = http(server.port, "/api/v1/frontiers?objective=carry_and_state_symmetry&limit=2")
        check(status == 200 and frontier["proof_accessibility_frontier"], "frontier route")
        for bad in ("/api/v1/certificates?min_margin=0.1e1", "/api/v1/certificates?status=maybe",
                    "/api/v1/certificates/" + "0" * 64, "/api/v1/nope", "/api/v1/health?x=1"):
            status, _ = http(server.port, bad)
            check(status in (400, 404), f"{bad} should be rejected, got {status}")
        results["rejected_inputs"] = 5

    # The dashboard serves the same routes and the same permission model.
    api = ResearchAPI(Config.load(data_dir=data, state_dir=state / "dashboard", environ={}))
    dashboard = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(None, api))
    thread = Thread(target=dashboard.serve_forever, kwargs={"poll_interval": 1}, daemon=True)
    thread.start()
    try:
        port = dashboard.server_port
        status, health = http(port, "/api/v1/health")
        check(status == 200 and health["requests_enabled"] is False, "dashboard health")
        status, _ = http(port, "/api/v1/requests", "POST", body)
        check(status == 403, "dashboard must also refuse requests by default")
        results["dashboard_post_status"] = status
    finally:
        dashboard.shutdown()
        dashboard.server_close()
        thread.join()
    check(snapshot(data) == snapshot_before, "read-only phase changed the permanent data directory")
    results["data_directory_unchanged"] = sorted(snapshot_before)
    RECEIPT["read_only_http"] = results
    print("  data directory byte-identical before and after all read-only traffic:", sorted(snapshot_before))


def bounded_requests(data, state, work):
    step("10. Opt-in bounded search requests, deduplication and listing")
    source = {"revision": "0" * 40, "dirty_scripts": False, "checker_sha256": fingerprint()}
    uniform = {"base": 2, "d": 5, "finite_head": 1, "width": 3,
               "streams": [{"coeff": [10395, -10395], "poly": [0, 0, 1]}, {"coeff": [0, 10395], "poly": [0, 0, 0, 1]}]}
    requests = {
        "theta-next-window": {"adapter": "phi-undilated-order", "max_candidates": 4, "max_wall_seconds": 30,
                              "inputs": [{"d": d, "max_k": 3} for d in (1004097, 1004099, 1004101, 1004103)]},
        "ln2-two-node-balance": {"adapter": "rational-log", "max_candidates": 2, "max_wall_seconds": 30,
                                 "inputs": [{"target": "ln 2", "nodes": ["1/3", "-1/3"], "coefficients": [1, -1], "slopes": [1, 1], "N": n}
                                            for n in (8, 16)]},
        "mixed-clock-width-three": {"adapter": "mixed-degree-word-law", "max_candidates": 2, "max_wall_seconds": 60,
                                    "inputs": [uniform, dict(uniform, finite_head=-2)]},
    }
    # Each proposed input must replay through the engine's own checker before it is worth an owner's time.
    prevalidated = {}
    for name, request in requests.items():
        statuses = [certify(request["adapter"], spec, source)["result"]["status"] for spec in request["inputs"]]
        check(len(statuses) == len(request["inputs"]), "pre-validation failed")
        prevalidated[name] = statuses
    check(prevalidated["theta-next-window"] == ["asymptotic_result_certified"] * 4, "unexpected theta pre-validation")
    queue_state = state / "owner-opt-in"
    before = snapshot(data)
    receipts = {}
    with Listener(data, queue_state, "--allow-requests") as server:
        status, health = http(server.port, "/api/v1/health")
        check(status == 200 and health["requests_enabled"] is True, "opt-in listener should enable requests")
        for name, request in requests.items():
            status, receipt = http(server.port, "/api/v1/requests", "POST", request)
            check(status == 201 and receipt["status"] == "queued" and receipt["duplicate"] is False, f"{name} not queued")
            check(re.fullmatch(r"[0-9a-f]{64}", receipt["id"]) is not None, "receipt id is not a SHA-256")
            receipts[name] = receipt["id"]
            status, again = http(server.port, "/api/v1/requests", "POST", request)
            check(status == 200 and again["duplicate"] is True and again["id"] == receipt["id"], f"{name} not deduplicated")
        status, listing = http(server.port, "/api/v1/requests")
        check(status == 200 and sorted(r["id"] for r in listing["requests"]) == sorted(receipts.values()), "queue listing mismatch")
        check(all(r["status"] == "queued" for r in listing["requests"]), "all receipts should be queued proposals")
        # Rejections: adapter outside the allowlist, wrong media type, cross-origin and over-budget requests.
        outside = dict(requests["theta-next-window"], adapter="polynomial-phase-order")
        status, _ = http(server.port, "/api/v1/requests", "POST", outside)
        check(status == 400, "adapter outside the allowlist must be rejected")
        status, _ = http(server.port, "/api/v1/requests", "POST", dict(requests["theta-next-window"], max_wall_seconds=301))
        check(status == 400, "wall budget over 300 seconds must be rejected")
        status, _ = http(server.port, "/api/v1/requests", "POST", requests["theta-next-window"], {"Origin": "http://evil.invalid"})
        check(status == 403, "cross-origin submission must be rejected")
        status, _ = http(server.port, "/api/v1/requests", "POST", requests["theta-next-window"], {"Content-Type": "text/plain"})
        check(status == 415, "non-JSON submission must be rejected")

    # The same queue through the CLI with explicit opt-in, against a second scratch state directory.
    cli_state = state / "cli-opt-in"
    env = clean_environment(ARITHMETIC_ENGINE_DATA_DIR=str(data), ARITHMETIC_ENGINE_STATE_DIR=str(cli_state))
    for name, request in requests.items():
        (work / f"{name}.request.json").write_text(json.dumps(request), encoding="utf-8")
    cli("request-submit", work / "theta-next-window.request.json", env=env, expect=(2,))      # no opt-in: refused
    queued = cli_json("request-submit", work / "theta-next-window.request.json", "--allow-requests", env=env)
    duplicate = cli_json("request-submit", work / "theta-next-window.request.json", "--allow-requests", env=env)
    check(queued["id"] == receipts["theta-next-window"] and duplicate["duplicate"] and not queued["duplicate"],
          "CLI and HTTP receipts for the same body differ")
    listed = cli_json("request-list", "--allow-requests", env=env)
    check([r["id"] for r in listed["requests"]] == [queued["id"]], "CLI request-list mismatch")
    files = sorted(path.name for path in (queue_state / "research-requests-v1").iterdir())
    check(files == sorted(f"{identity}.json" for identity in receipts.values()), "receipt files differ from the queue listing")
    check(snapshot(data) == before, "queue submission touched the permanent data directory")
    RECEIPT["bounded_requests"] = {"receipts": receipts, "prevalidated_through_engine_checker": prevalidated,
                                   "duplicate_http": 200, "first_submission_http": 201,
                                   "allowlist_rejection": 400, "wall_budget_rejection": 400,
                                   "cross_origin_rejection": 403, "media_type_rejection": 415,
                                   "cli_without_opt_in_exit": 2, "cli_duplicate": True}
    print("  queued:", {name: identity[:12] for name, identity in receipts.items()}, "; duplicates return 200 with the same id")


def no_floats_in_this_file():
    step("11. Static audit: no float literal, numeric true division or float() call in this script")
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            right = node.right
            # `/` is permitted only as a pathlib join: a string, an f-string or a path-component name.
            joins = (isinstance(right, ast.Constant) and isinstance(right.value, str)) or isinstance(right, ast.JoinedStr)                 or (isinstance(right, ast.Name) and right.id in {"name", "link"})
            if not joins:
                bad.append(node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in {"float", "complex"}:
            bad.append(node.lineno)
    check(not bad, f"floating-point constructs at lines {bad}")
    RECEIPT["static_float_audit"] = "no float literal, numeric true division or float() call; `/` only joins paths"
    print("  clean")


def main():
    head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    RECEIPT["repository_head"] = head
    RECEIPT["checker_sha256_current"] = fingerprint()
    with TemporaryDirectory(prefix="phase45-t6-") as scratch_name:
        scratch = Path(scratch_name).resolve()
        data, budget_data, state, work, config_home = (
            scratch / name for name in ("data", "budget-data", "state", "work", "config-home"))
        for directory in (data, budget_data, state, work, config_home):
            directory.mkdir()
        ENV["config_home"] = str(config_home)  # an empty configuration home, so no owner config file applies
        skill_discovery()
        _, _ = seed_fixtures(data, budget_data, work)
        before = snapshot(data)
        env = clean_environment(ARITHMETIC_ENGINE_DATA_DIR=str(data), ARITHMETIC_ENGINE_STATE_DIR=str(state / "survey"))
        ENV["current"] = env
        rows = catalogue_survey(env)
        friction_probes(rows, env)
        research_inspection(env)
        _, mixed, uniform = missing_hypothesis_census(data, state / "census")
        mixed_clock_extension(mixed, uniform)
        incomplete_evaluations(budget_data, state / "budget")
        exported, chosen = export_and_replay(data, state / "replay", rows, work)
        http_surface(data, state / "http", chosen, work, before)
        bounded_requests(data, state, work)
    no_floats_in_this_file()
    print("\n== RECEIPT (exact, float-free JSON)")
    print(json.dumps(RECEIPT, indent=2, sort_keys=True))
    print("\nPhase 45 T6 workflow demonstration: all checks passed. Cross-provider AI review is not independent human peer review.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Failure as failure:
        print(f"\nFAILED: {failure}", file=sys.stderr)
        sys.exit(1)
