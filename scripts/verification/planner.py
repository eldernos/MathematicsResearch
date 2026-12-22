"""Resolve changed inputs into one deduplicated verification DAG."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import PurePosixPath
import re

from .cache import Fingerprints, ReceiptStore, digest_json, git, git_commit
from .graph import (CORE_VERIFIERS, EXTERNAL_REQUIREMENTS, GLOBAL_FILES, GLOBAL_PREFIXES,
                    RepositoryGraph, lean_module, paper_directory)


BUILD = "lean:build"
AUDIT = "lean:audit"
INDEX = "lean:theorem-index"
STRAY = "lean:source-coverage"
ROOT_MODULE = "NormalityChecker"
TEMP_OUTPUT = "{verification-temp-output}"
_UNITTEST = ("python", "-B", "-m", "unittest")
_LEAN = ("lake", "env", "lean")
_SAFE_MODULE = re.compile(r"[\w.'!?]+")
_DEV_SCOPE_NOTE = ("Reverse-closure dependents are not built, replayed, or audited in dev; "
                   "run --tier integration before merging.")
_AXIOM_PROBE = """module
import all {module}
import Lean.Util.CollectAxioms
open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let some moduleIdx := env.getModuleIdx? `{module}
    | throwError "could not locate the audited module in the environment"
  let constNames := env.header.moduleData[moduleIdx.toNat]!.constNames
  let permitted := [``propext, ``Classical.choice, ``Quot.sound]
  let mut count : Nat := 0
  for (name, _) in env.constants.toList do
    let some idx := env.getModuleIdxFor? name | continue
    if idx.toNat != moduleIdx.toNat then continue
    count := count + 1
    let axioms ← collectAxioms name
    let unexpected := axioms.filter fun a => !permitted.contains a
    unless unexpected.isEmpty do
      throwError "{{name}} depends on unexpected axioms {{unexpected}}"
  logInfo m!"Verification audited {{count}} of {{constNames.size}} declarations."
"""


@dataclass(frozen=True)
class Check:
    id: str
    kind: str
    target: str
    command: tuple[str, ...] = ()
    requires: tuple[str, ...] = ()
    sources: tuple[str, ...] = ()
    inputs: tuple[str, ...] = ()
    env: tuple[tuple[str, str], ...] = ()
    stdin: str | None = None
    cwd: str = "."
    git_sensitive: bool = False
    external_requirements: tuple[str, ...] = ()
    exclusive: bool = False

    @property
    def timeout(self) -> int:
        # Full discovery now runs over 1,100 cases in one subprocess.
        # Phase 86 measured 1,240 s on the build host with Node enabled.
        if self.kind == "unittest":
            return 1800
        return 900 if self.kind == "python" else 3600


@dataclass
class CheckPlan:
    check: Check
    key: str
    payload: dict
    receipt: dict | None
    cache_read: bool


@dataclass
class Plan:
    tier: str
    effective_tier: str
    fallback_reasons: list[str]
    baseline: dict
    changed_files: list[str]
    lean_reverse_closure: list[str]
    entries: dict[str, CheckPlan]
    skipped: list[dict]
    eliminated_duplicates: int
    optional_verifiers_excluded: int = 0
    timing: dict = field(default_factory=dict)

    def report(self, *, dry_run: bool) -> dict:
        reused = [{"check_id": check_id, "key_prefix": entry.key[:12],
                   "baseline": entry.receipt["baseline"], "timestamp_utc": entry.receipt["timestamp_utc"]}
                  for check_id, entry in self.entries.items() if entry.receipt]
        return {"tier": self.tier, "effective_tier": self.effective_tier,
                "fallback_triggered": bool(self.fallback_reasons), "fallback_reasons": self.fallback_reasons,
                "baseline": self.baseline, "changed_files": self.changed_files,
                "lean_reverse_closure": self.lean_reverse_closure,
                "eliminated_duplicates": self.eliminated_duplicates, "reused_receipts": reused,
                "optional_verifiers_excluded": self.optional_verifiers_excluded,
                **({"dev_scope_note": _DEV_SCOPE_NOTE}
                   if self.effective_tier == "dev" and self.lean_reverse_closure else {}),
                "skipped": list(self.skipped), "executed": [], "timing": self.timing.copy(),
                **({"would_execute": [{"check_id": check_id, "kind": entry.check.kind,
                                       "command": list(entry.check.command), "requires": list(entry.check.requires),
                                       "cache_read": entry.cache_read, "cache_key": entry.key}
                                      for check_id, entry in self.entries.items() if not entry.receipt]}
                   if dry_run else {})}


def _changed_paths(root, base: str | None, explicit) -> list[str]:
    if explicit is None:
        changed = git(root, "diff", "--name-only", "--no-renames", "-z", base, "--") if base else ""
        untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z")
        explicit = filter(None, (changed + untracked).split("\0"))
    result = set()
    for file in explicit:
        path = PurePosixPath(file.replace("\\", "/"))
        if path.is_absolute() or ".." in path.parts or not path.parts or ":" in path.parts[0]:
            raise ValueError(f"expected a repository-relative changed file: {file}")
        result.add(path.as_posix())
    return sorted(result)


def _base(graph, fingerprints, store, tier, ref, max_baseline_age_days):
    root = graph.root
    reasons = []
    if ref is not None:
        commit = git_commit(root, ref)
        if not commit:
            reasons.append(f"Explicit base {ref!r} cannot be resolved to a commit")
        if tier == "integration" and max_baseline_age_days is not None:
            reasons.append("The baseline age limit requires a trusted full-gate receipt instead of --base")
        return commit, {"source": "explicit", "ref": ref, "commit_sha": commit, "trusted": False}, reasons
    trusted = store.baseline() if tier != "full" else None
    if trusted:
        commit = git_commit(root, trusted["commit_sha"])
        tree = git(root, "rev-parse", f"{commit}^{{tree}}", required=False) if commit else None
        if not tree or tree.strip() != trusted["tree_sha"]:
            reasons.append("Trusted baseline commit or tree is unavailable")
        if trusted["toolchain_fingerprint"] != fingerprints.toolchain_fingerprint:
            reasons.append("Trusted baseline toolchain fingerprint differs from the current toolchain")
        if trusted["verifier_fingerprint"] != fingerprints.verifier_fingerprint:
            reasons.append("Trusted baseline verifier fingerprint differs from the current verifier")
        if tier == "integration" and max_baseline_age_days is not None:
            age = datetime.now(timezone.utc) - datetime.fromisoformat(trusted["timestamp_utc"])
            if age.total_seconds() / 86400 > max_baseline_age_days:
                reasons.append(f"Trusted baseline is older than {max_baseline_age_days} day(s)")
        if not reasons or tier == "integration":
            return commit, {**trusted, "source": "trusted", "trusted": not reasons}, reasons
    if tier == "integration":
        reasons.append("No trusted full-gate baseline receipt is available")
    head = git_commit(root, "HEAD")
    return head, {"source": "HEAD" if head else "unavailable", "commit_sha": head, "trusted": False}, (
        reasons if tier == "integration" else [])


# These historical programs require a plan, a checkout or a packet on the
# command line. Keep their original check IDs and source dependencies. Only
# this explicit list goes through isolated drivers. New scripts run directly.
_REPLAY_INPUTS = {
    "replay54": (
        "phase54_hail_euler_worker", "phase54_hail_legendre", "phase54_hail_q_diagnostics",
        "phase54_hail_q_jensen_worker", "phase54_hail_q_worker",
        "phase55_hail_e_w2", "phase55_hail_e_worker", "phase55_hail_q_w2", "phase55_hail_q_worker",
        "phase56_hail_worker",
    ),
    "replay57": (
        "phase57_hail_worker", "phase58_hail_worker",
        "phase60_hail_crosscheck",
    ),
    "replay61": ("phase61_hail_checks", "phase61_hail_worker", "phase62_hail_worker", "phase63_hail_worker"),
}
REPLAY_DRIVERS = {
    f"scripts/{program}.py": f"scripts/verification/{driver}.py"
    for driver, programs in _REPLAY_INPUTS.items()
    for program in programs
}


def _fixed_checks(graph: RepositoryGraph):
    config = graph.artifacts
    all_artifacts = set().union(*config.values())
    lean = set(graph.lean_paths.values())
    paper_inputs = config["paper_support"] | config["manuscript_metadata"]
    docs = (all_artifacts - config["script_resources"]) | lean
    registry = config["atlas"] | config["registry"] | config["benchmarks"]

    def python(check_id, path, *args, inputs=(), git_sensitive=False):
        sources = (path,)
        dependencies = set(inputs) | graph.python_imports_of(sources)
        return Check(check_id, "python", path, ("python", "-B", path, *args), sources=sources,
                     inputs=tuple(sorted(dependencies)), git_sensitive=git_sensitive,
                     external_requirements=EXTERNAL_REQUIREMENTS.get(path, ()))

    def lean_script(check_id, path, kind="lean", env=()):
        inputs = graph.lean_sources({lean_module(path)})
        if check_id == INDEX:
            inputs |= docs | graph.python_imports_of({"scripts/portal.py"}) | {"scripts/portal.py"}
        return Check(check_id, kind, path, (*_LEAN, path), (BUILD,), (path,),
                     tuple(sorted(inputs)), env, exclusive=check_id == AUDIT)

    yield Check(STRAY, "coverage", ROOT_MODULE, sources=("NormalityChecker.lean",),
                inputs=tuple(sorted(lean)))
    yield lean_script(AUDIT, "Audit.lean", "axioms-full")
    yield lean_script(INDEX, "scripts/readme_theorems.lean", env=(("NORMALITY_UPDATE_THEOREM_INDEX", "0"),))
    yield lean_script("lean:localized-joint", "scripts/test_localized_joint.lean")
    for path in sorted(graph.files("scripts/*.lean") - {"scripts/readme_theorems.lean", "scripts/test_localized_joint.lean"}):
        yield lean_script(f"lean:script:{path}", path)
    yield python("docs:portal", "scripts/portal.py", "check", "--strict", inputs=docs, git_sensitive=True)
    yield python("docs:citation", "scripts/check_citation.py", inputs=("CITATION.cff",))
    for action in ("bib", "tools-doc", "glossary-doc"):
        yield python(f"docs:{action}", "scripts/site.py", action, "--check", inputs=docs, git_sensitive=True)
    yield python("docs:site", "scripts/site.py", "build", "--strict", "--out", TEMP_OUTPUT,
                 inputs=docs, git_sensitive=True)
    yield python("docs:barriers", "scripts/phase29_constraint_synthesis.py", inputs=registry | lean)
    yield python("docs:inventory", "scripts/phase38_validate_inventory.py", inputs=registry | config["inventory"])
    yield python("papers:release", "papers/check_release.py", "--require-all", "--verify-history", "--verify-pins",
                 inputs=paper_inputs, git_sensitive=True)

    # Use the filesystem's actual spelling before applying legacy precedence.
    # An exact Path.glob pattern can synthesize the requested case on Windows.
    paper_entrypoints = ("check.sh", "Check.lean", "check.lean")
    paths = {path for path in config["numbered_papers"]
             if path.count("/") == 2 and PurePosixPath(path).name in paper_entrypoints}
    for folder in sorted({paper_directory(path) for path in paths}):
        entry = next(f"{folder}/{name}" for name in paper_entrypoints
                     if f"{folder}/{name}" in paths)
        local = {path for path in paper_inputs if path.startswith(f"{folder}/")}
        imports = graph.lean_sources({lean_module(path) for path in local if path.endswith(".lean")})
        command = ("bash", entry) if entry.endswith(".sh") else (*_LEAN, entry)
        yield Check(f"papers:lean:{folder}", "lean-paper", entry, command, (BUILD,), (entry,),
                    tuple(sorted(local | imports)))
    for path in sorted(graph.paper_verifiers):
        folder = paper_directory(path)
        local = {file for file in paper_inputs if file.startswith(f"{folder}/")}
        yield python(f"papers:python:{path}", path, inputs=local)
    for path in sorted(graph.phase_verifiers - CORE_VERIFIERS):
        check_id = f"python:verifier:{path}"
        if path == "scripts/phase61_lean_compositions/check_replay.py":
            # Check the actual seven embedded definitions against this checkout.
            # The two third-party toolchains are a separate, opt-in replay.
            driver_path = "scripts/phase61_lean_compositions/log_composition/Phase61LogComposition.lean"
            yield python(check_id, path, "definitions", ".", driver_path,
                         inputs=all_artifacts | lean | {driver_path})
            continue
        if path.startswith("scripts/phase64_lean_compositions/abc_composition/") and \
                PurePosixPath(path).name in ("check_axioms.py", "closure_makefile.py"):
            helper = "scripts/verification/replay_composition.py"
            sources = (path, helper)
            inputs = all_artifacts | lean | graph.python_imports_of(sources)
            inputs.add("scripts/phase64_lean_compositions/abc_composition/Phase64AbcComposition.lean")
            yield Check(check_id, "python", path, ("python", "-I", "-B", helper, path),
                        sources=sources, inputs=tuple(sorted(inputs)))
            continue
        driver = REPLAY_DRIVERS.get(path)
        if driver is None:
            yield python(check_id, path, inputs=all_artifacts)
            continue
        # The workers load siblings by filename. The transitive import graph
        # alone would miss changes to those files.
        sources = (path, driver)
        deps = all_artifacts | graph.python_imports_of(sources) | graph.phase_verifiers
        yield Check(check_id, "python", path, ("python", "-I", "-B", driver, path),
                    sources=sources, inputs=tuple(sorted(deps)), git_sensitive=True)


def _replay(graph, module):
    if not _SAFE_MODULE.fullmatch(module):
        raise ValueError(f"unsupported Lean module name for replay: {module}")
    return Check(f"lean:replay:{module}", "replay", module, (*_LEAN, "--stdin"), (BUILD,),
                 (graph.lean_paths[module],), tuple(sorted(graph.lean_sources({module}))),
                 stdin=f"import LeanChecker\n#eval replayFromImports `{module}\n", exclusive=module == ROOT_MODULE)


def _test_suite(graph, tests, full):
    inputs = set().union(*graph.artifacts.values()) | graph.python_imports_of(tests)
    # Test modules can use fixtures and subprocesses rather than Python imports.
    if full:
        command = (*_UNITTEST, "discover", "-s", "scripts", "-p", "test_*.py")
    else:
        command = ("python", "-B", "-c", "import sys, unittest; sys.path.insert(0, 'scripts'); "
                   "unittest.main(module=None)", *(PurePosixPath(path).stem for path in sorted(tests)))
    # The whole suite shares one subprocess timeout. Schedule it alone to
    # avoid contention with a cold Lake build while preserving test discovery.
    return Check("python:unittest", "unittest", "scripts", command, sources=tuple(sorted(tests)),
                 inputs=tuple(sorted(inputs)), git_sensitive=True, exclusive=True)


def _is_doc(path):
    return path.endswith(".md") and ("/" not in path or path.startswith(("docs/", "notes/", ".github/", "papers/")))


def create_plan(graph: RepositoryGraph, fingerprints: Fingerprints, store: ReceiptStore, *, tier: str,
                base: str | None = None, changed_files=None, no_cache=False, include_verifiers=False,
                require_external=False, max_baseline_age_days: int | None = None) -> Plan:
    commit, baseline, reasons = _base(graph, fingerprints, store, tier, base, max_baseline_age_days)
    if tier == "full":
        reasons = []
    changed = set(_changed_paths(graph.root, commit, changed_files))
    changed_lean = {lean_module(path) for path in changed if path.endswith(".lean")}
    reverse = graph.lean_dependents(changed_lean)
    published = set(graph.library) | ({ROOT_MODULE} & graph.lean.keys())
    checks = {check.id: check for check in _fixed_checks(graph)}
    for module in sorted(published):
        check = _replay(graph, module)
        checks[check.id] = check
    shared_data = set().union(*graph.artifacts.values()) - set(graph.python) - set(graph.lean_paths.values())
    selected_tests = {test for test in graph.tests if test in changed or graph.python_imports_of({test}) & changed}
    if changed & shared_data or any(_is_doc(path) for path in changed):
        # Tests can read registries, ledgers or papers directly without importing a helper.
        selected_tests |= set(graph.tests)

    if tier != "full":
        global_edits = {path for path in changed if path in GLOBAL_FILES or path.startswith(GLOBAL_PREFIXES)}
        if tier == "dev":
            global_edits.discard("Audit.lean")  # A direct audit change selects the full audit below.
        if global_edits:
            reasons.append("Global verification input changed: " + ", ".join(sorted(global_edits)))
        # Document checks hash broad input groups for links and generated data.
        # That does not establish coverage for new executable or config files.
        executable_paths = (set(graph.lean_paths.values()) | graph.tests | graph.phase_verifiers
                            | {path for check in checks.values() for path in check.sources})
        executable_paths |= graph.python_imports_of(executable_paths)
        covered = executable_paths | GLOBAL_FILES | global_edits | {
            path for path in shared_data if PurePosixPath(path).suffix not in {".py", ".lean", ".sh"}}
        covered -= {path for path in covered if path.endswith(".toml") and path.startswith("scripts/")}
        unknown = {path for path in changed - covered if not _is_doc(path)}
        if unknown:
            reasons.append("Unmapped changed input: " + ", ".join(sorted(unknown)))
    effective = "full" if tier == "full" or reasons else tier

    selected = set()
    duplicates = 0
    forced = set()

    def request(check_id):
        nonlocal duplicates
        if check_id in selected:
            duplicates += 1
            return
        selected.add(check_id)
        for dependency in checks[check_id].requires:
            request(dependency)

    # The build target is materialized after consolidating all Lean requirements.
    checks[BUILD] = Check(BUILD, "build", ROOT_MODULE, requires=(STRAY,))
    affected_library = reverse & published
    if effective == "full":
        selected_tests = graph.tests.copy()
        checks["python:unittest"] = _test_suite(graph, selected_tests, True)
        for check_id, check in checks.items():
            if not check_id.startswith("python:verifier:") or include_verifiers or (
                    tier != "full" and changed & (set(check.sources) | graph.python_imports_of(check.sources))):
                request(check_id)
    else:
        if selected_tests:
            checks["python:unittest"] = _test_suite(graph, selected_tests, False)
            request("python:unittest")
        if changed_lean:
            request(STRAY)
        if effective == "integration" and affected_library:
            affected_library.add(ROOT_MODULE)
            # Run the aggregate root separately. It is otherwise a dependency
            # sink that would pull every unrelated library module into this tier.
            dependency_roots = affected_library - {ROOT_MODULE}
            if ROOT_MODULE in changed_lean:
                dependency_roots.add(ROOT_MODULE)
            scope = affected_library | (graph.lean_imports_of(dependency_roots) & published)
            for module in sorted(scope):
                request(f"lean:replay:{module}")
            forced.update(f"lean:replay:{module}" for module in affected_library)
            request(AUDIT)
            request(INDEX)
        if effective == "dev":
            for module in sorted(changed_lean & published):
                request(f"lean:replay:{module}")
                if "Audit.lean" not in changed:
                    check = Check(f"lean:axioms:{module}", "axioms-targeted", module, (*_LEAN, "--stdin"),
                                  (BUILD,), (graph.lean_paths[module],), tuple(sorted(graph.lean_sources({module}))),
                                  stdin=_AXIOM_PROBE.format(module=module))
                    checks[check.id] = check
                    request(check.id)
        for check_id, check in checks.items():
            if check_id in {BUILD, STRAY, "python:unittest"} or check.kind in {"replay", "axioms-targeted"}:
                continue
            if check_id in {AUDIT, INDEX} and changed_lean:
                if check_id == AUDIT and "Audit.lean" in changed:
                    request(check_id)
                elif check_id == INDEX and ("README.md" in changed or "scripts/readme_theorems.lean" in changed
                                             or "docs/data/declarations.json" in changed):
                    request(check_id)
                continue
            if check_id.startswith("python:verifier:") and not include_verifiers:
                inputs = set(check.sources) | graph.python_imports_of(check.sources)
            else:
                inputs = set(check.inputs) | set(check.sources)
            if changed & inputs or (check_id.startswith("docs:") and any(_is_doc(path) and not (graph.root / path).exists()
                                                                        for path in changed)):
                request(check_id)

    if BUILD in selected:
        # Standalone Lean scripts may import the aggregate module. Lake can
        # build the union of required modules in one invocation.
        lean_checks = [checks[check_id] for check_id in selected if BUILD in checks[check_id].requires]
        modules = {lean_module(path) for check in lean_checks for path in (*check.sources, *check.inputs)
                   if path.endswith(".lean")} & published
        full_build = effective == "full" or ROOT_MODULE in modules
        targets = () if full_build else tuple(sorted(module for module in modules
                                                     if not (graph.lean_dependents({module}) - {module}) & modules))
        build_modules = published if full_build else modules
        checks[BUILD] = Check(BUILD, "build", ROOT_MODULE if full_build else " ".join(targets),
                              ("lake", "build", *targets), requires=(STRAY,),
                              sources=tuple(sorted(graph.lean_sources(build_modules))))

    unselected = checks.keys() - selected
    skipped = [{"check_id": check_id, "reason": "optional exact verifier (use --include-verifiers)"
                if check_id.startswith("python:verifier:") and effective == "full" else "no selected input affects this check"}
               for check_id in sorted(unselected)]
    skipped.extend({"check_id": f"python:test:{path}", "reason": "no selected input affects this test module"}
                   for path in sorted(graph.tests - selected_tests))
    optional_excluded = sum(check_id.startswith("python:verifier:") for check_id in unselected) if effective == "full" else 0
    entries = {}

    def visit(check_id):
        if check_id in entries:
            return
        check = checks[check_id]
        for dependency in check.requires:
            visit(dependency)
        payload = fingerprints.payload(check)
        key = digest_json(payload)
        cache_read = effective != "full" and not no_cache and check_id not in forced
        entries[check_id] = CheckPlan(check, key, payload, store.get(check_id, key, payload) if cache_read else None,
                                      cache_read)

    for check_id in sorted(selected):
        versions = fingerprints.external_versions(checks[check_id].external_requirements)
        if missing := [package for package, version in versions.items() if version is None]:
            skipped.append({"check_id": check_id, "status": "skipped", "required": require_external,
                            "reason": "missing optional external dependency: " + ", ".join(missing)})
            continue
        visit(check_id)
    if BUILD in entries and any(not entry.receipt and BUILD in entry.check.requires for entry in entries.values()):
        # A build receipt proves a prior build succeeded. Run Lake when current
        # consumers need artifacts, even after someone removed .lake/build.
        entries[BUILD].receipt = None
        entries[BUILD].cache_read = False

    return Plan(tier, effective, reasons, baseline, sorted(changed), sorted(reverse), entries, skipped, duplicates,
                optional_verifiers_excluded=optional_excluded)
