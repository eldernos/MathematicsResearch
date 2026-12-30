"""Compare immutable Git trees for Phase 100. Run from the repository root with Python 3.11+."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import tomllib


MAIN = "c4cac31130434e490ffc1970884824e136cd8652"
RECEIPT_89 = "d5dc80de1f326dd239d5dbde65f5d08aabc14926"
RECEIPT_90 = "839efdb8fcbd9fd18d306e78540d074de41e467d"
RECEIPT_91 = "9277b2668e0ea0101f9d2a98731a38f44b11def0"
RECEIPT_92 = "f7d960d003a24743be47155681524e452f19a5de"
RECEIPT_93 = "a871c08d0b1db12933536debbfd81c385c69e1a4"
RECEIPT_94 = "d0402daebb20ddb8d9c2e33dbdec30315055187f"
RECEIPT_95 = "05d256be909cf3089cf84c827a5b905072cbd24a"
RECEIPT_96 = "3b7889feed0bd25e56f1c399d6e5b43615994bb8"
RECEIPT_97 = "35f0a26e83e52f8ecee339281fd2070e106a7316"
RECEIPT_98 = "c6f2d20bc2556c0b878c7ab413f9f6dca94cfe67"
DISPATCH_99 = "ef980039ddc9ba6355cbdf17fb016039bec28827"
RECEIPT_99 = "65a3bf843b7c07d71e77f7608e8ef91a53c0d4b8"
DISPATCH_100 = "1b3ce0676e97a6639fcb9f7eadc6a3e9ca47cb26"
ROSTERS = {
    "classical-constants": ("constant", 50),
    "arithmetic-families": ("family", 27),
    "open-problems": ("problem", 15),
    "occurrence-benchmarks": ("occurrence", 28),
}


def git(*args):
    return subprocess.check_output(["git", *args]).decode("utf-8").strip()


def indexed(rows):
    records = {r["id"]: r for r in rows}
    if len(records) != len(rows):
        raise ValueError("duplicate ID")
    return records


def fingerprint(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, default=str).encode()).hexdigest()


def inventory(pin):
    def read(path):
        return git("show", f"{pin}:{path}")

    paths = git("ls-tree", "-r", "--name-only", pin, "docs/registry", "NormalityChecker").splitlines()
    results = indexed([r for path in paths if path.endswith(".toml")
                       for r in tomllib.loads(read(path)).get("result", [])])
    barriers = indexed(tomllib.loads(read("docs/atlas/barriers.toml"))["barrier"])
    benchmarks = {}
    for filename, (kind, size) in ROSTERS.items():
        rows = indexed(tomllib.loads(read(f"docs/benchmarks/{filename}.toml"))[kind])
        if len(rows) != size or benchmarks.keys() & rows.keys():
            raise ValueError(f"roster mismatch: {kind}")
        benchmarks.update(rows)
    modules = [path for path in paths if path.endswith(".lean") and path.startswith("NormalityChecker/")]
    declarations = json.loads(read("docs/data/declarations.json"))
    summary = dict(commit=pin, tree=git("rev-parse", pin + "^{tree}"),
                   results=len(results), barriers=len(barriers), modules=len(modules),
                   declarations=len(declarations), families=Counter(k.split("-")[0] for k in results),
                   statuses=Counter(v["status"] for v in results.values()),
                   blurbs=sum(bool(v.get("blurb", "").strip()) for v in results.values()),
                   roster_counts=Counter(k.split("-")[0] for k in benchmarks),
                   roster_sha256=fingerprint(sorted(benchmarks)),
                   benchmark_records_sha256=fingerprint(benchmarks),
                   result_ids_sha256=fingerprint(sorted(results)),
                   lean=read("lean-toolchain"), lake_manifest_blob=git("rev-parse", pin + ":lake-manifest.json"))
    return summary, results, barriers, benchmarks


def difference(base, target):
    _, old, barriers, roster = base
    _, new, now, after = target
    if set(roster) != set(after) or old.keys() - new.keys() or barriers.keys() - now.keys():
        raise ValueError("roster changed or permanent identifier missing")
    changes = {k: sorted(f for f in roster[k].keys() | after[k].keys()
                         if roster[k].get(f) != after[k].get(f)) for k in roster}
    return dict(added_results=sorted(new.keys() - old.keys()), added_barriers=sorted(now.keys() - barriers.keys()),
                changed_benchmark_fields={k: v for k, v in changes.items() if v},
                changed_result_statuses=sorted(k for k in old if old[k]["status"] != new[k]["status"]))


def check_opening(data):
    """Reconstruct each published baseline record from the immutable dispatch."""
    summary, results, _, benchmarks = data
    here = Path(__file__).resolve().parent
    baseline = json.loads((here / "baseline-fingerprints.json").read_bytes())
    if summary["commit"] != baseline["dispatch_commit"] or summary["tree"] != baseline["dispatch_tree"]:
        raise ValueError("baseline pin mismatch")
    graph = git("rev-parse", DISPATCH_100 + ":notes/phase38/representation-graph.json")
    if hashlib.sha256(subprocess.check_output(["git", "cat-file", "blob", graph])).hexdigest() != baseline["representation_graph_sha256"]:
        raise ValueError("representation graph changed")
    if record_hashes(results) != baseline["result_fingerprints"]:
        raise ValueError("dispatch result fingerprints differ")
    with (here / "baseline-blurbs.tsv").open(encoding="utf-8", newline="") as stream:
        rows = indexed(list(csv.DictReader(stream, delimiter="\t")))
    if rows.keys() != results.keys():
        raise ValueError("blurb roster mismatch")
    for key, row in rows.items():
        text = results[key]["blurb"]
        if (row["status"] != results[key]["status"] or row["blurb"] != text
                or row["sha256"] != hashlib.sha256(text.encode()).hexdigest()):
            raise ValueError(f"incorrect baseline blurb for {key}")
    sets = json.loads((here / "baseline-benchmarks.json").read_bytes())
    if {k: row for group in sets.values() for k, row in group.items()} != benchmarks:
        raise ValueError("dispatch benchmark snapshot differs")


def record_hashes(records):
    return {k: hashlib.sha256(json.dumps(row, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
            for k, row in records.items()}


def exceptions(old, new):
    before, after = record_hashes(old), record_hashes(new)
    return {k: dict(before=before[k], after=after[k],
                    fields=sorted(f for f in old[k].keys() | new[k].keys()
                                  if old[k].get(f) != new[k].get(f)))
            for k in old if before[k] != after[k]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", help="also compare this descendant of dispatch")
    args = parser.parse_args()
    if git("rev-parse", DISPATCH_100 + "^") != RECEIPT_99:
        raise ValueError("dispatch ancestry mismatch")
    pins = [MAIN, RECEIPT_89, RECEIPT_90, RECEIPT_91, RECEIPT_92, RECEIPT_93, RECEIPT_94,
            RECEIPT_95, RECEIPT_96, RECEIPT_97, RECEIPT_98, RECEIPT_99, DISPATCH_100]
    a, b89, b90, b91, b92, b93, b94, b95, b96, b97, b98, b99, c = map(inventory, pins)
    if [c[0][k] for k in ("results", "barriers", "declarations")] != [1026, 384, 7586]:
        raise ValueError("dispatch count mismatch")
    if b99[1:] != c[1:]:
        raise ValueError("dispatch changed results, barriers or benchmark records")
    check_opening(c)
    out = dict(main=a[0], phase89=b89[0], phase90=b90[0], phase91=b91[0], phase92=b92[0], phase93=b93[0],
               phase94=b94[0], phase95=b95[0], phase96=b96[0], phase97=b97[0], phase98=b98[0], phase99=b99[0],
               dispatch=c[0], main_to_dispatch=difference(a, c), receipt99_to_dispatch=difference(b99, c))
    if args.candidate:
        pin = git("rev-parse", "--verify", "--end-of-options", args.candidate + "^{commit}")
        if git("merge-base", DISPATCH_100, pin) != DISPATCH_100:
            raise ValueError("candidate does not descend from dispatch")
        candidate = inventory(pin)
        out.update(candidate=candidate[0], dispatch_to_candidate=difference(c, candidate),
                   result_exceptions=exceptions(c[1], candidate[1]),
                   barrier_exceptions=exceptions(c[2], candidate[2]),
                   main_to_candidate=difference(a, candidate))
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
