# Offline proof index and bounded proof search

This companion to the [arithmetic engine](../README.md) runs with Python 3.11 or newer and local files. Its SQLite file has its own application ID and schema. It does not ingest into the job store. Use the existing `adapters`, `query`, `frontiers`, `report`, `export`, `verify` and migration commands for old jobs. The `proof` subcommand works only on the companion. No server, inference system, credentials or model-specific package is used.

## Five minutes in a clean source export

Start at the project root of the supplied revision with the patch applied. Use a new directory *outside* the source and the permanent catalogue. All input and output paths below are local. Nothing is written on a lookup.

~~~sh
d=$(mktemp -d)
p() { python3 -S -B scripts/arithmetic_research_engine.py proof "$@"; }
p build "$d/work.db"
p status "$d/work.db"
p --human lookup "$d/work.db" GF-568 --kind result
p chain "$d/work.db" rule:five
p lookup "$d/work.db" BC-01 --where 'initialization=actual numerator' --where base=3
p lookup "$d/work.db" logarithm
p impact "$d/work.db" rule:ringer
p batch "$d/work.db" docs/engine/proof/queries.json
p search "$d/work.db" graph docs/engine/proof/graph.json --max-tasks 1
p search "$d/work.db" graph docs/engine/proof/graph.json --workers 2 > "$d/run.json"
id=$(python3 -S -c 'import sys,json;print(json.load(open(sys.argv[1]))["frontier"][0])' "$d/run.json")
p export "$d/work.db" "$id" "$d/proof.json"
p verify "$d/proof.json"
p search "$d/work.db" multiplier docs/engine/proof/heldout.json
p search "$d/work.db" filtered docs/engine/proof/filtered.json
p seal "$d/work.db" "$d/snapshot.db" > "$d/seal.json"
sha=$(python3 -S -c 'import sys,json;print(json.load(open(sys.argv[1]))["sha256"])' "$d/seal.json")
p restore "$d/snapshot.db" "$d/review.db" "$sha"
p withdraw "$d/review.db" rule:ringer "hypothetical review exercise"
p chain "$d/review.db" rule:crossings
p chain "$d/review.db" rule:boxes
~~~

All commands default to JSON. `proof --human` summarizes a chain or lookup. Failures return a structured diagnostic and exit 2. Empty and truncated searches are distinguished by the state in the result. The standalone candidate document contains the task, witness, independently recomputed statement, checker version and content ID. Replay needs neither database nor producer. Retain the exact checker version with a snapshot. The initial release has no previously released companion hashes to grandfather. Existing engine fingerprints and historical checker compatibility are unchanged.

## Two finite experiments

On Linux or Windows, use a new scratch directory outside the checkout. The search command enforces the platform memory limit in the CLI process. Use a separate process with an appropriate time and memory limit to replay untrusted files. Python 3.11 or later needs only the standard library including SQLite. The following examples use the shell function and work database created above.

~~~sh
p show "$d/work.db" BC-47
p show "$d/work.db" BC-48
p show "$d/work.db" lean:NormalityChecker.Phase77Original.middle
p show "$d/work.db" LS-19
p search "$d/work.db" sixbin docs/engine/proof/sixbin_holdout.json --workers 2
p search "$d/work.db" inject docs/engine/proof/inject_holdout.json --workers 2
~~~

Run these before sealing, or on the restored copy. Across the two examples and the corresponding files without the holdout suffix, 47 of 51 tasks produce certificates. Four six-bin controls are rejected, including one with unequal totals. The [six-bin analysis](../../../notes/phase77/Results.md) distinguishes a true split, a deletion and a different split of the unchanged sum. The injection checks use the full remaining pool and distinguish a fixed order from a choice made after seeing the sample.

A changed pin or checker produces a different candidate ID. Use the original snapshot with historical witnesses. Refuted and superseded are dispositions in the graph, not evidence grades. An experimental entry carries no mathematical implication.

## What claims mean

The index is built from a source digest manifest at 5f5ae01978e55dd856153190560e09c3211e1e7d. It reads TOML for each result, barrier, expansion and benchmark, the declaration index and note headings. Local paths and declaration keys are checked separately from mathematical truth. Bibliographic prose and external URLs are not treated as local files. A reading lead is never converted to a proof condition by text matching. The source and stable ID identify an authoritative fact, which may have several references. The full statement appears under `data` for a record returned by `show`. Note titles and headings are indexed, not entire paper texts.

[The rulebook](rules.json) is a deliberately small set of curated, directed implications. Each slot requires an exact source ID **and** the full type, including the clock, convention, multiplier, quantifier, sign, normalization and exceptional set. Transfer between different types needs a separately recorded derivation. Changing a slot or substituting an arbitrary conclusion is not logical inference. `chain` walks backward and reports unmet obligations and external hypotheses. `forward` follows explicit dependencies to affected conclusions. `match DB SOURCE GOAL SLOT` gives the first incompatible field. A documented route means the cited proof ingredients were recorded. It cannot validate the mathematical content of a written lemma, infer the converse, merge arbitrary subsequences or certify Lean. Read the listed assumptions. `rank DB sign2` compares explicit routes by inclusion of outstanding obligations, surviving controls and external inputs in identical scopes. A strict inclusion discards no incomparable route. `impact` is transitive. `withdraw` appends a review flag and preserves prior rows. The downstream claims become review-required even when the underlying statement is unchanged.

Private research uses a separate database created with `build DB --private`. Private rule imports require the locally pinned manifest and the same base. Untranslated deposits are reading leads in a separate namespace. They require their original file and raw digest. Public databases reject private imports. Do not distribute a private snapshot as a public one. A witness export is limited to adapter data, without catalogue notes, paths, run history or private commentary. Read-only handles use SQLite mode=ro. Treat the digest as an integrity check against a trusted detached receipt, not as authentication of a source.

## Refreshing the source lock

The pin above names the commit whose files the index reads. When an indexed source changes, the build refuses to run until the lock is moved to a new committed snapshot. [The refresh procedure](source-lock.md) recomputes the lock from the snapshot's Git objects, reports each change and checks a checkout against the result. It leaves the rule statements and the private allowlist unchanged. Candidate documents made under an earlier pin remain records of that pin and are not relabelled.

## Bounds and reproducibility

* The graph search compares the same two cosine coefficients on ternary 3–6 digit windows. It feeds the tight cycle into value and derivative matching, bounds each closed cell with exact integer arithmetic and then seeks a potential in tenths. The Phase 46 LP cap of 256 variables remains. Inconclusive rounded negative cycles can trigger local memory refinement. Only a witness accepted by the separate checker counts as a certificate. The independent checker inverts the triple-angle polynomial and uses integer polynomial signs. The alternate filtered search allows depths 5–7 and four-letter payments between 1 and 7, in millionths. It ranks certificates for the common statistic D minus half the alternating count. A larger regular payment does not increase the price of a plain bad triple.
* The multiplier search enumerates cyclic seed windows. Use signed nonzero integers with magnitude at most 729, bases 2–10, lags 1–8, and at most 59,049 complete cells. Each seed is an ASCII digit string. Repeated inputs are deduplicated. It uses open interiors and separately checks the endpoints. Right endpoint carry values extend the original window's first digit formally. At that point the ordinary digit may already belong to a different window. The replay statement specifies precisely which domain is certified. A rejected local forcing property need not refute an inequality with extra boundary cost.
* A job covers up to 64 tasks, or 32 for filtered profiles. Fixed task counts and sorted keys define checkpoints. Identical calls resume rather than duplicate. Jobs commit each checked answer with a digest. On interruption rerun the same domain. A second process can read progress via `proof jobs DB` then `proof report DB JOB_ID`. Use one writer at a time. Work budgets and clock budgets differ. `--seconds` limits scheduling between groups, not the length of a single task. Put a process timeout around the CLI when required. The defaults are 600 seconds, 768 MiB address space on supported hosts, one worker, 128 MiB database pages. Up to four worker threads may share that memory. The ordinary engine's worker, disk, wall, queue and scratch policies are unchanged. No durable daemon is started.
* The logical digest excludes timing, paths, seal state and thread order. A file digest covers physical SQLite bytes instead. Candidate IDs bind the exact task and checked result. Run IDs also bind generator versions. Seals produce new files and reject writes. Restore verifies the detached hash and writes to a fresh path. The audit log is append-only by API. Never supply an operational data directory as scratch.

The proof scope ends at the recorded inequalities. The upper bounds for the individual initialized orbits are unresolved.
