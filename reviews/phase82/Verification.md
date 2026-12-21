# Phase 82 · Hail Verification Receipt

- **Branch:** `research/phase-82-arithmetic-independence`
- **Verified commit (`Lock C`):** `110dee4c4a97cf7d34599965d9be203d5a764c0e` (tree `9ef78c1e560c3e6503d88badf3dd9b02475377a9`)
- **Pinned running-review snapshot (`Snapshot S`):** `4019659d1f5b69070949cca92b0e102d15bb8e52`
- **Dispatch base:** `464dd94ba8af0211262d246bb9f5babe14c28a72` (`research/phase-82-dispatch`, untouched)
- **Verification host:** Remote Linux server **Hail** (`ssh -o BatchMode=yes hail`, `Linux Hail 7.0.0-43-generic #43-Ubuntu SMP PREEMPT_DYNAMIC x86_64 GNU/Linux`) — WSL was not used, and `~/wave3b-timing` was not touched.
- **Tool versions:** `Lean 4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), `Python 3.14.4`, `Node v24.22.1`.
- **Timestamp:** `2026-12-21T11:21:47Z` (duration `45m29s`, clean detached checkout in `~/phase82-hail`).
- **Evidence notice:** Lean 4 kernel checks verify the stated formal declarations only (`[propext, Classical.choice, Quot.sound]`); finite Python checkers verify finite certificates only; cross-model AI reviews are not independent human peer review. Zero benchmark statuses in `BC-01`–`BC-50` changed.

---

## 1. Repository Verification Suite (Clean Checkout of `110dee4c`)

| # | Command | Result | Key Metrics |
| --- | --- | --- | --- |
| 1 | `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | **PASS** | `449` executed checks, `408` deduplicated, `0` failures, fallback `no`: `lean:build` (4.184s), `lean:audit` (`Phases 73–82`, 45 modules, 7.753s), `lean:theorem-index` (`5,558` named public theorems/lemmas, 6.555s), `lean:source-coverage`, all `394` module kernel replays (`Phase82ExposureMartingale` 5.069s, `Phase82Extensions` 4.673s, `Phase82MovingWindow` 5.050s), `docs:portal`, `docs:site`, `docs:barriers`, `docs:inventory`, `papers:release`, all paper Lean/Python checks, and `python:unittest` (740.122s) |
| 2 | `python3 -B -m unittest discover -s scripts -p "test_*.py"` | **PASS** | `Ran 1005 tests in 738.483s — OK` (with `Node v24.22.1` on `PATH`) |
| 3 | `python3 -B scripts/portal.py check --strict` | **PASS** | `Portal verified: 835 registered results, 587 Markdown files, links, anchors, identifiers, topics and figures.` |
| 4 | `python3 -B scripts/site.py build --strict --out "$TMPSITE"` & `python3 -B scripts/site_acceptance.py "$TMPSITE"` | **PASS** | `Wrote 2386 files`; `coverage: ok`, `reach: ok`, `constants: ok`, `tex: ok`, `weight: ok`, `sources: ok`, `counts: ok` |
| 5 | `python3 -B scripts/refresh_proof_sources.py check . --snapshot 4019659d1f5b69070949cca92b0e102d15bb8e52 --only-lock-diff` | **PASS** | `"state": "verified"`, `5` lock files only (`docs/engine/proof/{README.md,rules.json,sources.json}`, `scripts/arithmetic_engine/proof_index.py`, `scripts/test_proof_index.py`), `835` results, `329` barriers, `5,558` declarations, `1,379` notes, `50` constants, `27` families |
| 6 | `python3 -B review/build.py --check` (at detached worktree `4019659d`) | **PASS** | `review is current` |
| 7 | `python3 -B scripts/phase29_constraint_synthesis.py` | **PASS** | `TOTAL [exact] assertions: 20025 (0 floats, 0 failures, elapsed 639 ms)` (`329` barrier records across 5 categories) |
| 8 | `python3 -B scripts/phase38_validate_inventory.py` | **PASS** | `OK: coverage 835/835, graph schema (754 nodes, 634 edges), identifier existence and composition checks all pass` |

---

## 2. Independent Replay of All 8 Phase 82 Exact Python Checkers on Hail

Each package directory was extracted from `git archive 110dee4c` into an isolated private `mktemp -d` directory on Hail (cleaned up via `trap` on exit), run under both `python3 -I -B` and `python3 -I -B -O`, and verified byte-identical (`cmp plain.txt opt.txt` and `cmp plain.txt expected_output.txt`):

| Package | Script | Plain & `-O` Exit | Output Bytes (LF) | Output SHA-256 (`= expected_output.txt`) |
| --- | --- | --- | ---: | --- |
| **A (`Independence`)** | `notes/phase82/Independence/checker.py` | `0` / `0` | `6,330` | `cb56c238c0e120614fe484074f5bd507dbd2fc1c55f1d828ac8fb27fef9acbba` |
| **B (`Nonlinear`)** | `notes/phase82/Nonlinear/checker.py` | `0` / `0` | `526` | `5579d96ac7fb05c4a84a04fe19c3467e6f09239b6c26481b7aca596855203a2b` |
| **C (`Costs`)** | `notes/phase82/Costs/checker.py` | `0` / `0` | `2,406` | `3fdf87fa5cb2e3aa08fba5c00a3f5d4d3688b9887958e92f83cbd96cdf008bb7` |
| **D (`Joint`)** | `notes/phase82/Joint/check.py` | `0` / `0` | `1,239` | `85b93e88006f8a99354804ef7899731e04560062a1185c207dc9236ced86acee` |
| **E (`Primes`)** | `notes/phase82/Primes/check_prime_entropy_correlations.py` | `0` / `0` | `1,894` | `55c9a3470e94725593c609a8308db4201d4399218d2d462eb37ee09009b75b73` |
| **F1 (`Bases`)** | `notes/phase82/Bases/check_bases82.py` | `0` / `0` | `24,047` | `297c468e5421486a8230a38f0881265389e7bf807be3db09f91af16660319b9d` |
| **F2 (`Analytic`)** | `notes/phase82/Analytic/check.py` | `0` / `0` | `14,059` | `7056a393f9df1143d0754b0365207b2a3c2b9e9725184fd45ecc188986c4c815` |
| **F3 (`Sources`)** | `notes/phase82/Sources/check_sources.py` | `0` / `0` | `3,256` | `23fb309b1426a601f354d3ccc3ccfe57e6cb099beec0f0b4466e33511a0639b5` |

---

## 3. Scope, Leakage, and Local Manuscript Separation Check

- **Zero local-manuscript leakage:** Verified `0` files matching `notes/phase82/Manuscript/` across the entire ancestry `464dd94b..HEAD` on `research/phase-82-arithmetic-independence`.
- **Local-only manuscript lineage (`local/phase-82-manuscript`, NEVER pushed):** Retained separately at commit `461662a95f301833d940dd693bd4e5492bfd4397` (`v0.2.1`, 49 pages, `985,862` bytes, byte-identical 2-pass Hail PDF SHA-256 `26654427d25d8b89c70724c15947189e203eadb90b879ce2d949b7cad1f697a1`, exported to durable local folder `C:\Users\chaos\phase82-manuscript-delivery\`).
- **Frozen inventories preserved:** `main`, Phase 81 (`dc0fa1dd`), `research/phase-82-dispatch` (`464dd94b`), `papers/README.md`, and `papers/public-2612/` are completely untouched.
- **Benchmark statuses unchanged:** `BC-01`–`BC-50` retain their exact statuses; only `registry_ids` were linked for constants named in registered statements, and the inherited Phase 81 `BC-24` misattribution was corrected in `CC-73` and `BA-324` (`docs/registry/CC.toml`, `docs/atlas/barriers.toml`, `notes/phase38/representation-graph.json`) with the erratum for historical Group C Phase 81 files recorded in [`notes/phase82/Results.md`](../../notes/phase82/Results.md).
