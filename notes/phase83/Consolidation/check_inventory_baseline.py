#!/usr/bin/env python3
"""Replay the Phase 83 Package H inventory from immutable Git objects."""

import argparse
import collections
import json
import re
import subprocess
import tomllib
from pathlib import Path

EXPECTED_HEAD = "eca1a074bcfb61366b5fab529272bad5f64ad726"
EXPECTED_TREE = "074404c384b5f84be40290abbc08c6943f22f9a9"
TAG = "research-phase77"
PHASE78_START = "7823139193cb44a1836ba78dd343b43c3e3334b5"
PHASE81_REGISTRY = "2fd07ee0d856aaa616aa06da14f5667692593eb5"
STATUS_FIELDS = (
    "full_normality",
    "simple_normality",
    "disjunctivity",
    "discrepancy_status",
    "digit_frequency_status",
    "barrier_status",
    "evidence",
)
STATUS_ORDER = ("lean", "lean+paper", "paper", "computation", "pending", "withdrawn")
PHASE_RESULTS = {
    73: ["GF-580", "GF-581"],
    74: ["LS-11", "CC-69", "GF-582", "GF-583", "GF-584"],
    75: ["LS-12", "LS-13", "LS-14", "GF-585"],
    76: ["LS-15", "LS-16", "LS-17", "LS-18", "CC-70"],
    77: ["LS-19", "LS-20", "GF-586", "GF-587"],
    78: ["GF-588", "GF-589", "GF-590", "GF-591", "LS-21", "LS-22"],
    79: ["GF-592", "GF-593", "GF-594", "LS-23", "LS-24", "CC-71"],
    80: ["LS-25", "LS-26", "LS-27", "GF-595", "GF-596", "GF-597", "GF-598", "GF-599", "CC-72"],
    81: ["LS-28", "LS-29", "GF-600", "GF-601", "GF-602", "GF-603", "GF-604", "CC-73"],
    82: ["LS-30", "LS-31", "LS-32", "GF-605", "GF-606", "GF-607", "GF-608", "GF-609", "CC-74"],
}
NEW_MODULES = {
    78: ["Phase78Multipliers", "Phase78PrimeBlocks"],
    79: ["Phase79GridRuns", "Phase79LambertTransfer", "Phase79TailsTransfer"],
    80: ["Phase80LambertObservables", "Phase80PrimeOrder", "Phase80SelectorWindow"],
    81: ["Phase81AnalyticDeform", "Phase81BlockPartitions", "Phase81JointTails", "Phase81RatesTransfer"],
    82: ["Phase82ExposureMartingale", "Phase82Extensions", "Phase82MovingWindow"],
}
MANIFEST_COUNTS = {
    "Phase78Multipliers": 21,
    "Phase78PrimeBlocks": 8,
    "Phase79GridRuns": 16,
    "Phase79LambertTransfer": 6,
    "Phase79TailsTransfer": 12,
    "Phase80LambertObservables": 5,
    "Phase80PrimeOrder": 6,
    "Phase80SelectorWindow": 34,
    "Phase81AnalyticDeform": 9,
    "Phase81BlockPartitions": 17,
    "Phase81JointTails": 4,
    "Phase81RatesTransfer": 4,
    "Phase82ExposureMartingale": 43,
    "Phase82Extensions": 16,
    "Phase82MovingWindow": 21,
}
PHASE78_BENCHMARK_LINKS = {
    "BC-01": ["GF-588", "GF-592"],
    "BC-04": ["GF-598", "GF-603", "GF-608"],
    "BC-05": ["GF-605"],
    "BC-06": ["GF-608"],
    "BC-08": ["GF-599", "GF-604", "GF-609"],
    "BC-09": ["LS-29", "LS-30", "LS-31", "LS-32"],
    "BC-14": ["GF-603", "GF-608"],
    "BC-15": ["GF-603", "GF-608"],
    "BC-16": ["GF-599", "GF-604", "GF-609"],
    "BC-19": ["GF-603", "GF-608"],
    "BC-20": ["GF-603", "GF-608"],
    "BC-37": ["CC-74"],
    "BC-38": ["CC-74"],
    "BC-39": ["CC-74"],
    "BC-49": ["GF-602", "GF-606"],
}
OBJECTIVE_1 = {
    "GF-590", "LS-22", "LS-24", "LS-25", "LS-26", "LS-27",
    "GF-595", "LS-28", "LS-29", "LS-30", "LS-31", "LS-32",
}
OBJECTIVE_2 = {"GF-590", "GF-591", "LS-21", "LS-23", "GF-600", "GF-607"}
OBJECTIVE_3 = {
    "GF-589", "GF-591", "GF-596", "GF-600", "GF-601",
    "GF-603", "GF-605", "GF-606", "GF-607", "GF-608",
}
OBJECTIVE_4_EXTRA = {"GF-589", "GF-604"}
CONDITIONAL_OBJECTIVES = {
    1: {"CC-71", "CC-72", "GF-607"},
    2: {"GF-596", "CC-72", "CC-73"},
    3: {"GF-593", "CC-72", "CC-73"},
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


class Inventory:
    def __init__(self, repo):
        self.repo = repo

    def git(self, *args):
        raw = subprocess.check_output(
            ["git", *args], cwd=self.repo, env={"LC_ALL": "C", "PATH": "/usr/bin:/bin"}
        )
        return raw.decode("utf-8")

    def show(self, ref, path):
        return self.git("show", f"{ref}:{path}")

    def toml(self, ref, path):
        return tomllib.loads(self.show(ref, path))

    def json(self, ref, path):
        return json.loads(self.show(ref, path))

    def paths(self, ref, prefix):
        text = self.git("ls-tree", "-r", "--name-only", ref, prefix)
        return sorted(line for line in text.splitlines() if line)

    def registry(self, ref):
        rows = {}
        for path in self.paths(ref, "docs/registry"):
            if path.endswith(".toml") and not path.endswith("/papers.toml"):
                for row in self.toml(ref, path).get("result", []):
                    require(row["id"] not in rows, f"duplicate result {row['id']} at {ref}")
                    rows[row["id"]] = row
        return rows

    def modules(self, ref):
        prefix = "NormalityChecker/"
        return {
            path[len(prefix):-5].replace("/", ".")
            for path in self.paths(ref, prefix)
            if path.startswith(prefix) and path.endswith(".lean")
        }

    def benchmark(self, ref, filename, key):
        return {row["id"]: row for row in self.toml(ref, f"docs/benchmarks/{filename}")[key]}


def status_counts(rows):
    counter = collections.Counter(row["status"] for row in rows.values())
    return {key: counter.get(key, 0) for key in STATUS_ORDER if counter.get(key, 0)}


def added_links(old, new):
    before = old.get("registry_ids", [])
    after = new.get("registry_ids", [])
    require(after[:len(before)] == before, "registry_ids are not append-only")
    return after[len(before):]


def changed_fields(old, new):
    return {key for key in set(old) | set(new) if old.get(key) != new.get(key)}


def check_acyclic(new_ids, registry):
    visiting = set()
    visited = set()

    def visit(node):
        if node in visited:
            return
        require(node not in visiting, f"dependency cycle through {node}")
        visiting.add(node)
        for parent in registry[node].get("depends_on", []):
            if parent in new_ids:
                visit(parent)
        visiting.remove(node)
        visited.add(node)

    for node in sorted(new_ids):
        visit(node)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path)
    args = parser.parse_args()
    repo = args.repo if args.repo is not None else Path(__file__).resolve().parents[3]
    inv = Inventory(repo.resolve())
    require(inv.git("rev-parse", "HEAD").strip() == EXPECTED_HEAD, "unexpected HEAD")
    require(inv.git("rev-parse", "HEAD^{tree}").strip() == EXPECTED_TREE, "unexpected tree")
    require(inv.git("rev-parse", f"{TAG}^{{commit}}").strip() == "48c368852ae5cb5ae2f9336eab583d2d94b0880f", "unexpected Phase 77 tag")
    print(f"BASE head={EXPECTED_HEAD} tree={EXPECTED_TREE}")
    print("SNAPSHOTS tag=48c368852ae5cb5ae2f9336eab583d2d94b0880f phase78_start=7823139193cb44a1836ba78dd343b43c3e3334b5 head=eca1a074bcfb61366b5fab529272bad5f64ad726")

    phases = inv.toml("HEAD", "docs/data/phases.toml")["phase"]
    bridge_module_counts = {73: 7, 74: 5, 75: 6, 76: 7, 77: 5}
    bridge_modules = []
    for number, expected in PHASE_RESULTS.items():
        phase = next(row for row in phases if row.get("key") == f"phase-{number}")
        require(phase["results"] == expected, f"Phase {number} result chronology mismatch")
        if number >= 78:
            require(phase["lean_modules"] == NEW_MODULES[number], f"Phase {number} module chronology mismatch")
        else:
            require(len(phase["lean_modules"]) == bridge_module_counts[number], f"Phase {number} bridge module count")
            bridge_modules.extend(phase["lean_modules"])
    after77 = next(row for row in phases if row.get("key") == "after-phase-77")
    require(after77["commits"] == 26, "after-Phase-77 commit count")
    new_ids = [node for number in range(78, 83) for node in PHASE_RESULTS[number]]
    bridge_ids = [node for number in range(73, 78) for node in PHASE_RESULTS[number]]
    require(len(new_ids) == 38 and len(set(new_ids)) == 38, "new ID count")
    require(len(bridge_ids) == 20 and len(set(bridge_ids)) == 20, "bridge ID count")

    registries = {ref: inv.registry(ref) for ref in (TAG, PHASE78_START, "HEAD")}
    old = registries[TAG]
    start = registries[PHASE78_START]
    current = registries["HEAD"]
    require(set(current) - set(old) == set(new_ids), "tag-to-head result additions")
    require(not set(old) - set(current), "tag-to-head result removals")
    require(set(bridge_ids) <= set(old), "bridge IDs absent from tag")
    require(set(current) - set(start) == set(new_ids), "Phase 78–82 result additions")
    for ref, rows in registries.items():
        for node in set(rows) & set(current):
            require(rows[node]["status"] == current[node]["status"], f"evidence change {node} at {ref}")
    require(not [row for row in current.values() if row["status"] == "withdrawn"], "withdrawn results present")
    require(not [row for row in current.values() if row["status"] == "pending"], "pending results present")
    bridge_status = status_counts({node: old[node] for node in bridge_ids})
    require(bridge_status == {"lean": 16, "lean+paper": 1, "paper": 3}, "bridge evidence split")
    print(f"RESULTS tag={len(old)} head={len(current)} delta={len(current)-len(old)} active={sum(row['status'] != 'withdrawn' for row in current.values())} withdrawn=0 evidence_changes=0")
    print(f"RESULT_STATUS tag={encode(status_counts(old))}")
    print(f"RESULT_STATUS head={encode(status_counts(current))}")
    print(f"BRIDGE results=20 lean=16 lean+paper=1 paper=3 modules=30 barriers=BA-309 consolidation_commits=26")
    for number in range(78, 83):
        subset = {node: current[node] for node in PHASE_RESULTS[number]}
        print(f"PHASE_RESULTS phase={number} count={len(subset)} statuses={encode(status_counts(subset))} ids={','.join(subset)}")

    old_barriers = inv.toml(TAG, "docs/atlas/barriers.toml")["barrier"]
    new_barriers = inv.toml("HEAD", "docs/atlas/barriers.toml")["barrier"]
    old_barrier_ids = {row["id"] for row in old_barriers}
    new_barrier_ids = {row["id"] for row in new_barriers}
    require("BA-309" in old_barrier_ids, "BA-309 absent from tag")
    expected_barriers = {f"BA-{number}" for number in range(310, 330)}
    require(len(old_barriers) == 309 and len(new_barriers) == 329, "barrier totals")
    require(new_barrier_ids - old_barrier_ids == expected_barriers, "new barrier IDs")
    require(not old_barrier_ids - new_barrier_ids, "removed barriers")
    print("BARRIERS tag=309 head=329 delta=20 added=BA-310..BA-329 withdrawn=0")

    old_modules = inv.modules(TAG)
    new_modules = inv.modules("HEAD")
    expected_modules = {node for rows in NEW_MODULES.values() for node in rows}
    require(len(bridge_modules) == 30 and len(set(bridge_modules)) == 30, "bridge module total")
    require(set(bridge_modules) <= old_modules, "bridge modules absent from tag")
    require(len(old_modules) == 379 and len(new_modules) == 394, "module totals")
    require(new_modules - old_modules == expected_modules, "module additions")
    require(not old_modules - new_modules, "module removals")
    units = inv.toml("HEAD", "docs/data/lean-units.toml")["unit"]
    assigned = [module for unit in units for module in unit["modules"]]
    require(len(units) == 7 and len(assigned) == 394 and len(set(assigned)) == 394, "Lean units")
    require(set(assigned) == new_modules, "Lean unit/file mismatch")
    print("LEAN_MODULES tag=379 head=394 delta=15 units_at_head=7 assigned_unique=394 tag_count_source=git_tree")

    old_declarations = inv.json(TAG, "docs/data/declarations.json")
    new_declarations = inv.json("HEAD", "docs/data/declarations.json")
    require(len(old_declarations) == 5336 and len(new_declarations) == 5558, "declaration totals")
    require(len({row["name"] for row in old_declarations}) == 5336, "old duplicate declarations")
    require(len({row["name"] for row in new_declarations}) == 5558, "new duplicate declarations")
    require({row["kind"] for row in new_declarations} <= {"theorem", "lemma"}, "declaration kinds")
    print("DECLARATIONS tag=5336 head=5558 delta=222 unique_names=5558 source=docs/data/declarations.json")
    for phase, modules in NEW_MODULES.items():
        counts = {}
        for module in modules:
            count = sum(row["module"] == f"NormalityChecker.{module}" for row in new_declarations)
            require(count == MANIFEST_COUNTS[module], f"declaration count {module}")
            counts[module] = count
        require(sum(counts.values()) == {78: 29, 79: 34, 80: 45, 81: 34, 82: 80}[phase], "phase declaration subtotal")
        print(f"DECLARATION_MODULES phase={phase} total={sum(counts.values())} counts={encode(counts)}")

    review80 = inv.show("HEAD", "review/phases/80.html")
    review81 = inv.show("HEAD", "review/phases/81.html")
    review82 = inv.show("HEAD", "review/phases/82.html")
    publication = inv.show("HEAD", "reviews/phase82/Publication.md")
    require("41 public declarations in <code>Phase80SelectorWindow.lean</code>" in review80, "Phase 80 source claim")
    require("8 public declarations in <code>Phase80PrimeOrder.lean</code>" in review80, "Phase 80 prime source claim")
    require("7 public declarations in <code>Phase80LambertObservables.lean</code>" in review80, "Phase 80 Lambert source claim")
    require("four new Lean 4 modules (41 public declarations" in review81, "Phase 81 source claim")
    require("98 new public declarations" in review82, "Phase 82 source claim")
    require("**75** earlier declarations" in publication, "publication earlier-declaration claim")
    require("9 Part A declarations" in current["LS-30"]["scope"], "LS-30 Part A source count")
    require("(24 decls" in current["LS-31"]["scope"], "LS-31 moving-window source count")
    require("(54 decls" in current["LS-31"]["scope"], "LS-31 exposure source count")
    require("5 Part B decls" in current["LS-31"]["scope"], "LS-31 Part B source count")
    require("6 Part C declarations" in current["LS-32"]["scope"], "LS-32 Part C source count")
    print("DOC_COUNT_DIVERGENCE phase80 source_claim=56 manifest=45; phase81 source_claim=41 manifest=34; phase82 source_claim=98 manifest=80")
    print("DOC_COUNT_ARITHMETIC publication_claim=75 listed_components=16+21+18 sum=55")

    dependency_edges = [(node, parent) for node in new_ids for parent in current[node].get("depends_on", [])]
    internal = sum(parent in new_ids for _, parent in dependency_edges)
    require(len(dependency_edges) == 65 and internal == 43, "dependency edge totals")
    roots = {node for node in new_ids if "depends_on" not in current[node]}
    require(roots == {"GF-589", "GF-590", "GF-591", "GF-594", "GF-599", "CC-71"}, "dependency roots")
    require(sum(len(current[node].get(key, [])) for node in new_ids for key in ("improves", "specializes", "formalizes")) == 0, "unexpected other typed edges")
    require(sum(len(current[node].get("lean", [])) for node in new_ids) == 131, "registry Lean links")
    check_acyclic(set(new_ids), current)
    print("DEPENDENCIES nodes=38 edges=65 internal=43 prior=22 roots=6 other_typed=0 registry_lean_links=131 acyclic=yes")
    for number in range(78, 83):
        for node in PHASE_RESULTS[number]:
            row = current[node]
            print(f"RESULT_EDGE phase={number} id={node} status={row['status']} group={row['group']} lean_links={len(row.get('lean', []))} depends_on={','.join(row.get('depends_on', [])) or '-'}")

    old_constants = inv.benchmark(TAG, "classical-constants.toml", "constant")
    start_constants = inv.benchmark(PHASE78_START, "classical-constants.toml", "constant")
    new_constants = inv.benchmark("HEAD", "classical-constants.toml", "constant")
    require(len(old_constants) == len(new_constants) == 50, "classical roster")
    require(set(old_constants) == set(new_constants), "classical roster IDs")
    status_diffs = {}
    note_diffs = set()
    link_only = set()
    unchanged = set()
    for node in sorted(old_constants):
        changed = changed_fields(old_constants[node], new_constants[node])
        statuses = changed & set(STATUS_FIELDS)
        if statuses:
            status_diffs[node] = statuses
        elif changed - {"registry_ids"}:
            note_diffs.add(node)
        elif changed:
            link_only.add(node)
        else:
            unchanged.add(node)
        if node in PHASE78_BENCHMARK_LINKS:
            require(added_links(start_constants[node], new_constants[node]) == PHASE78_BENCHMARK_LINKS[node], f"Phase 78–82 links {node}")
        else:
            require(not added_links(start_constants[node], new_constants[node]), f"unexpected Phase 78–82 links {node}")
        require(not changed_fields(start_constants[node], new_constants[node]) & set(STATUS_FIELDS), f"Phase 78–82 status change {node}")
    require(status_diffs == {"BC-12": {"barrier_status"}, "BC-36": {"barrier_status"}}, "tag status diff")
    require(note_diffs == {"BC-10", "BC-11", "BC-13", "BC-17", "BC-24", "BC-26"}, "tag note diff")
    require(len(link_only) == 34, "tag link-only count")
    require(unchanged == {"BC-18", "BC-21", "BC-23", "BC-31", "BC-32", "BC-35", "BC-43", "BC-47"}, "tag unchanged IDs")
    require(sum(row["full_normality"] == "open" for row in new_constants.values()) == 34, "open full-normality count")
    require(sum(row["discrepancy_status"] == "open" for row in new_constants.values()) == 33, "open discrepancy count")
    print("BC_HEAD_HISTOGRAM full_normality_open=34 discrepancy_open=33")
    print("BC_PHASE78_82 status_changes=0 evidence_changes=0 linked_rows=15 arithmetic_family_changes=0")
    for node, links in PHASE78_BENCHMARK_LINKS.items():
        print(f"BC_PHASE_LINK id={node} registry_ids={','.join(links)} status=unchanged")
    print("BC_TAG_HEAD status_changes=BC-12:barrier_status,BC-36:barrier_status note_only=BC-10,BC-11,BC-13,BC-17,BC-24,BC-26 link_only_rows=34 unchanged_rows=8")
    for node in sorted(old_constants):
        all_links = added_links(old_constants[node], new_constants[node])
        phase_links = PHASE78_BENCHMARK_LINKS.get(node, [])
        changed = changed_fields(old_constants[node], new_constants[node])
        if all_links or changed:
            other = ",".join(sorted(changed - {"registry_ids"})) or "-"
            print(f"BC_TAG_ROW id={node} documentation_links={len(all_links)-len(phase_links)} phase78_82_links={len(phase_links)} total_links={len(all_links)} other_fields={other}")

    old_families = inv.benchmark(TAG, "arithmetic-families.toml", "family")
    start_families = inv.benchmark(PHASE78_START, "arithmetic-families.toml", "family")
    new_families = inv.benchmark("HEAD", "arithmetic-families.toml", "family")
    require(len(old_families) == len(new_families) == 27, "family roster")
    family_link_only = set()
    family_unchanged = set()
    for node in sorted(old_families):
        require(not changed_fields(start_families[node], new_families[node]), f"Phase 78–82 family edit {node}")
        require(not changed_fields(old_families[node], new_families[node]) & set(STATUS_FIELDS), f"family status change {node}")
        changed = changed_fields(old_families[node], new_families[node])
        require(changed <= {"registry_ids"}, f"unexpected family field {node}")
        if changed:
            family_link_only.add(node)
            print(f"BF_TAG_ROW id={node} documentation_links={len(added_links(old_families[node], new_families[node]))} phase78_82_links=0")
        else:
            family_unchanged.add(node)
    require(len(family_link_only) == 11 and len(family_unchanged) == 16, "family diff counts")
    print("BF_TAG_HEAD status_changes=0 link_only_rows=11 unchanged_rows=16 phase78_82_edits=0")

    old_cc = {row["id"]: row for row in inv.toml(PHASE81_REGISTRY, "docs/registry/CC.toml")["result"]}
    old_ba = {row["id"]: row for row in inv.toml(PHASE81_REGISTRY, "docs/atlas/barriers.toml")["barrier"]}
    require(old_cc["CC-73"]["status"] == current["CC-73"]["status"] == "lean+paper", "CC-73 evidence erratum")
    require(changed_fields(old_cc["CC-73"], current["CC-73"]) == {"scope"}, "CC-73 erratum fields")
    require(old_ba["BA-324"]["evidence_level"] == "Lean-supported paper proof", "BA-324 old evidence")
    current_ba = {row["id"]: row for row in new_barriers}
    require(changed_fields(old_ba["BA-324"], current_ba["BA-324"]) == {"benchmarks"}, "BA-324 erratum fields")
    require(current_ba["BA-324"]["benchmarks"] == ["BC-37", "BC-38", "BC-39"], "BA-324 benchmarks")
    require("not in BC-01–BC-50" in current["CC-73"]["scope"], "CC-73 cleanup text")
    print("ERRATA CC-73 scope_only evidence=lean+paper; BA-324 benchmarks_only BC-24_removed evidence=Lean-supported paper proof; historical_phase81_files=preserved")

    barrier_results = {node for row in new_barriers if row["id"] in expected_barriers for node in row["registry_ids"]}
    require(len(barrier_results) == 32, "barrier-linked result count")
    objective4 = barrier_results | OBJECTIVE_4_EXTRA
    for objective, nodes in ((1, OBJECTIVE_1), (2, OBJECTIVE_2), (3, OBJECTIVE_3), (4, objective4)):
        require(nodes <= set(new_ids), f"objective {objective} ID outside Phase 78–82")
        print(f"OBJECTIVE objective={objective} strict_count={len(nodes)} ids={','.join(sorted(nodes))}")
    for objective, nodes in CONDITIONAL_OBJECTIVES.items():
        require(nodes <= set(new_ids), f"conditional objective {objective} ID error")
        print(f"CONDITIONAL_OBJECTIVE objective={objective} count={len(nodes)} ids={','.join(sorted(nodes))}")
    require(set(new_ids) - (OBJECTIVE_1 | OBJECTIVE_2 | OBJECTIVE_3 | objective4) == {"GF-593"}, "strict objective residual")

    sources = inv.toml("HEAD", "docs/data/external-inputs.toml")["source"]
    require(len(sources) == 39, "external source total")
    for status, source_count, result_count in (("preprint", 19, 49), ("unrefereed-claim", 3, 5), ("published", 17, 22), ("withdrawn", 0, 0)):
        keys = {row["key"] for row in sources if row["review_status"] == status}
        dependent = {node for node, row in current.items() if keys & set(row.get("input_sources", []))}
        require(len(keys) == source_count and len(dependent) == result_count, f"external status {status}")
        print(f"EXTERNAL status={status} sources={len(keys)} unique_results={len(dependent)}")
    provisional_new = {node for node in new_ids if any(source["review_status"] != "published" for source in sources if source["key"] in current[node].get("input_sources", []))}
    require(provisional_new == {"GF-596", "CC-73", "CC-74"}, "new provisional results")
    ringer_results = {node for node, row in current.items() if "ringer-2026" in row.get("input_sources", [])}
    expected_ringer = {f"CC-{number:02d}" for number in list(range(51, 63)) + [64, 65, 66, 68, 69, 73, 74]}
    require(ringer_results == expected_ringer, "Ringer dependent IDs")
    print("EXTERNAL_TOTAL sources=39")
    print("PROVISIONAL_NEW ids=CC-73,CC-74,GF-596 ringer=19_results dlz=CC-73,CC-74,GF-596 openai=CC-74,GF-555,GF-560")

    priority = inv.show("HEAD", "notes/phase82/Priority/README.md")
    unverified = [line for line in priority.splitlines() if line.startswith("|") and "UNVERIFIED" in line]
    require(len(unverified) == 17, "UNVERIFIED priority rows")
    hold_section = publication.split("## 3. Remaining Hold Conditions", 1)[1]
    hold_items = re.findall(r"^\d+\. \*\*", hold_section, flags=re.MULTILINE)
    require(len(hold_items) == 5, "publication hold items")
    print("OPEN_ITEMS priority_unverified_rows=17 publication_hold_items=5 registry_pending=0 external_withdrawn=0")
    print("INVENTORY_OK all counts verified directly from Git/TOML/JSON; zero floating-point operations")


if __name__ == "__main__":
    main()
