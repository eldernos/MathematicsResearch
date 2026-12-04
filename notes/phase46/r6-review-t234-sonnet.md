# Phase 46 Review R6 · Adversarial security and exactness audit of W2-T234

**Reviewer:** `claude-sonnet-5-5` (high), cross-provider review of the Phase 46 occurrence adapters (T2), research-objective frontier filters (T3) and bounded scratch workflow (T4). **Commit reviewed:** `ce51f38` on `t3/phase46-r6-review-t234`. **Checker SHA-256 at that commit:** `3d98ca03faddabe23546042968804e27fd75099acc1ea0113c9aab9df417d3e6`. **Audited files:** [phase46_occurrence.py](../../scripts/arithmetic_engine/phase46_occurrence.py), [scratch.py](../../scripts/arithmetic_engine/scratch.py), the Phase 46 diffs of `math_adapters`, `discovery`, `verifier`, `requests_queue`, `proof_accessibility`, `catalogue`, `api` and `cli`, [the engine note](../../docs/engine/phase46-occurrence-search.md), [the tests](../../scripts/test_arithmetic_phase46_occurrence.py) and [the T2–T4 note](w2-t234-occurrence-adapters-sol.md). No audited file was edited. Cross-provider AI review is not independent human peer review.

## Verdict

**Accept with three Moderate follow-ups. There is no Critical finding.** No probe wrote outside the scratch tree, no adapter runtime value is a float, and every exact check I attacked either held or failed closed. The three Moderate items concern labelling and availability. They weaken the finite-versus-asymptotic separation or make the scratch queue brittle. None makes a certificate unsound.

| Severity | Count | Items |
| --- | --- | --- |
| Critical | 0 | none |
| Moderate | 3 | M1 finite receipts carry asymptotic objective labels · M2 `min_coverage` mixes computed and asserted coverage · M3 scratch claims are burnt by failed runs and the registry has no reset |
| Minor | 7 | m1–m7 below |

## 1. Test runs

| Command | Where | Result |
| --- | --- | --- |
| `python -O -m unittest discover -s scripts -p "test_arithmetic_phase46_occurrence.py"` | Hail (Linux, Python 3.14.4), throwaway `git archive` copy of `HEAD` under `/tmp`, `HOME` redirected into it, `git init` snapshot so `source_record` works | 7 tests, OK |
| same | Windows host (Python 3.13.13, exercises `msvcrt` locking and reparse-point checks) | 7 tests, OK |
| `python -O -m unittest discover -s scripts -p "test_arithmetic_api_skill.py"` | Hail | 23 tests, OK |

The first Hail run failed two tests because a bare `git archive` has no repository for `git rev-parse HEAD`. That was a harness problem in my copy, not a defect. I never touched `/home/eldernos/NormalitySearch` or any `MathematicsResearch-arithmetic-engine` checkout, and I removed my scratch copy afterwards.

## 2. T2 · Exactness of the five adapters

**Zero floats.** An AST walk of `phase46_occurrence.py`, `scratch.py` and the three Phase 46 helper modules finds no float literal, no `float`, no `math` use and no `assert` (all guards use `require`, so `python -O` cannot disable them). The only true divisions on the adapter path are `Fraction / int` (`sum(prices) / size`, `radius / 2`) and `grid_cycles`, whose numerator is a `Fraction`. The adapters call no other helper that divides. Every input goes through `integer` (`type(x) is int`, rejecting `bool` and floats) or `rational` (int, `Fraction`, or a regex-checked string of at most 128 characters), and `decode` rejects JSON floats. Floats and bools were rejected in every field I tried.

**Independent brute-force soundness checks** (separate code, not the adapters' own predicates):

| Adapter | Probe | Result |
| --- | --- | --- |
| `digit-word-hit` finite | up to 300 random enclosures (bases 2, 3, 10, negative and zero-width boxes, open and closed upper end, strides) compared with 40 random rationals plus both endpoints per box | 0 count bounds violated |
| `digit-word-hit` cube | 400 random `(base, word, offset, stride, phase)`; for every Paper-proof receipt, 12 scheduled levels checked against `A_n // b^h mod b^L = word`, the start-rule congruence, `n ≥ max(4, h+L)` and a nonnegative start | 336 Paper-proof receipts, 0 violations; 64 Conditional |
| `digit-word-hit` cube completeness | 300 more instances where the adapter says Conditional; searched levels 4 to 3999 for any solution | none exists, so the Conditional branch is not a false negative |
| `stationary-lp` | tampered dual (scaled ×2), negative inequality price, negative primal, short or boolean or float entries, missing or blank justification, 33 rows | every one rejected with the expected `ValueError`. A sampled feasible-point check gave margin 1/8 below every sampled frequency (minimum 1/2), consistent with a valid lower bound |
| `coverage-transfer` | 300 random truths, random disjoint windows with uncertain offsets, random words | `count_lower ≤ actual ≤ count_upper` always. Overlapping windows, coverage above 1 and missing justification are rejected |
| `order-lift` | 200 random lifts compared with a separate order routine; wrong destination orders must be rejected | no mismatch and no wrong claim accepted |
| `missing-digit-model` | the test compares the automaton count with brute force; the dual-counting argument (KMP border chain, submultiplicativity) is sound | no issue |

**Dual soundness (Farkas).** For free multipliers α on equalities and β ≥ 0 on `row · f ≥ rhs` rows, the code checks `(αA)_i ≤ g_i` for every coordinate, `β ≥ 0` and `f ≥ 0`, then reports `margin = (α, β) · rhs > 0`. For any feasible `f ≥ 0`, `g·f ≥ Σ f_i (αA)_i ≥ margin`. This is a valid lower bound and cannot be overstated by the receipt. The generated normalization and flow rows have the correct prefix and suffix indexing (`i // b` against `i % b^(w−1)`). A missing extra row only weakens the bound, and any submitted extra row flips the evidence to Conditional. Replay re-derives the margin; it is not taken from the receipt.

**Replay.** `replay` calls `certify_recorded` and requires byte equality with the submitted certificate after canonical encoding. A forged `witness`, `proof_locator` or evidence label therefore fails with "differs from exact replay" (the suite covers a witness key, and its `-O` verify case passes). The checker fingerprint covers the new module and the three helper modules. Phase 46 adapters are refused under the Phase 44 and Phase 45 checker hashes, and legacy certificates still replay.

**Resource caps.** Near-maximal inputs (256 starts at shift 2047 with 128-digit box endpoints, cube offset 64 at stride 256, a 16 384-prefix coverage with 128 windows, a 256-digit period in base 36, 35 phases of 36 prices) each finished in under 0.1 s. The stationary-LP and order-lift probes at their size limits were rejected by their exactness checks after the main row construction, so I did not time an accepted maximal LP.

## 3. T3 · Research-objective frontiers

Exact filtering holds. `min_coverage` accepts only integers and exact strings (`"2/3"`, `"0.5"`), rejects floats, exponents (`"5e-1"`), `True`, empty and oversized strings, `"1/0"` and values outside [0, 1]. The comparison is `Fraction` against `Fraction`, and a 19-digit boundary test in the suite passes. Radix, digit and word filters reject bools, floats, unicode digits, trailing whitespace and newlines, and digits at or above the radix. `EOP-*` filters validate the identifier and reject unknown ones. Query and frontier outputs contain no floats and no probability or score field; ordering is by the existing dominance relation over exact hypothesis sets.

### M1 · Finite receipts carry asymptotic objective labels (Moderate)

`finite_hits` records the objectives `infinite_occurrence` and `lower_count` with evidence "Finite certificate", and the finite branch of `coverage_transfer` records `positive_lower_frequency`. The receipt is honest on its face: `supported_conclusions` says "finite count bounds", `conclusion_scope` is `finite`, and the profile lists `asymptotic_argument` as an open condition. Even so, `query --objective infinite_occurrence` returns the finite hit, and a scratch manifest with `objective: "infinite_occurrence"` and `evidence: "Finite certificate"` completes with exit 0 and publishes the certificate (probe S16). A reader who filters by objective and skims the row will see a finite measurement filed under an asymptotic claim.
*Recommendation:* tag finite receipts with a distinct objective such as `finite_occurrence` or make scratch reject asymptotic objectives with "Finite certificate" evidence. At minimum expose `conclusion_scope` as a filter.

### M2 · `min_coverage` mixes computed and asserted coverage (Moderate)

For a conditional transfer receipt, `occurrence.coverage` is the user-supplied ρ, while `witness.finite_coverage` is the computed fraction. With `coverage = 1` over a prefix whose certified windows give 0 usable starts, `query --min-coverage 1` returns that receipt and nothing else; the finite 3/5 receipt is filtered out. The row's `coverage_scope` reads `conditional`, so the data are labelled, but no filter lets a caller restrict to `coverage_scope = finite`. A mechanical consumer therefore ranks an unverified assertion above a measurement.
*Recommendation:* add a `coverage_scope` filter (or apply `min_coverage` to finite coverage only by default).

## 4. T4 · Scratch isolation and security

All probes ran in throwaway directories on Hail with `ARITHMETIC_ENGINE_DATA_DIR` set to a marker directory, and again with a Windows junction in a scratch folder (removed link-only with `rmdir`).

| Probe | Outcome |
| --- | --- |
| `..` in `--scratch-dir` | rejected |
| symlink to the data directory, symlink below it, symlink child of the scratch root | rejected |
| scratch root equal to the data directory or inside it | rejected |
| `phase46-scratch-v1` control directory symlinked to the data directory | rejected ("separate directory free of links") |
| `claims` symlinked to the data directory | rejected |
| `run.lock` symlinked to a production file; `run.lock` hard-linked to a production file | rejected; marker bytes unchanged |
| claim name pre-planted as a symlink to the data directory | rejected as duplicate; no write through it |
| Windows junction pointing at the data directory, and a path below it | rejected; data directory contents unchanged |
| oversized manifest (over 64 KiB) | rejected |
| duplicate inputs, duplicate submission across two scratch roots | rejected |
| concurrent run (lock held) | rejected with "already running"; the Windows `msvcrt` lock also works |
| data directory snapshot before and after every probe | identical |

Path-based isolation holds on both platforms. The worker receives its input on stdin only and never opens the database. It writes nothing itself, and every adapter is pure.

### M3 · Claims are burnt by any failed run, and the registry has no reset (Moderate)

The claim directory is created before the worker runs and the identity omits `resource_budget`. A run that returns `certificate_budget_exceeded`, `wall_budget_exceeded` or `worker_failed` therefore consumes the claim permanently. Re-submitting the same search with a larger budget fails with "duplicate scratch submission" (probe S12). The registry also stops at 1024 claims (`reached capacity`, probe S15) and the CLI offers no way to list, retire or reset claims. This is an availability and usability defect, not a security one, and the engine note states that claims survive interruptions.
*Recommendation:* mark a claim `completed` only after a completed receipt and let a new submission replace an unfinished claim; include a retention policy or a `scratch-claims` maintenance command.

## 5. Minor findings

- **m1 · Worker stdin truncation.** The worker reads `MAX_REQUEST_BYTES * 2` (131 072) bytes, but the parent writes canonical JSON with ASCII escapes. A 58 KB manifest of astral characters (14 conditional LP inputs with emoji justifications) escapes to about 170 KB; the worker gets a truncated document and the run ends `worker_failed` with the claim burnt (probe S13). It fails closed.
- **m2 · The parent trusts worker output.** `scratch_run` writes `{certificate["id"]}.json` without checking that `id` is 64 hex characters and does not replay the certificates itself. Today the worker is this module's own code, but a hex check and a parent-side replay would make the isolation boundary self-contained.
- **m3 · Time-of-check/time-of-use gaps.** `checked_root` validates the path, and `mkdir`, `mkdtemp` and the lock `open` follow later without `O_NOFOLLOW`. A local attacker able to swap a directory for a symlink inside the narrow window between the check and the use could redirect a write. I did not attempt a race. The production-directory comparison also relies on `Path` equality, which is case-sensitive on macOS, a platform I did not test.
- **m4 · Over-strict link rule.** Any symlinked ancestor of the scratch root is rejected (probe S3), even when it points somewhere harmless. A system whose temporary directory sits behind a link will need an explicit unlinked path.
- **m5 · "Independently replays" overstates.** Replay re-executes the same adapter and compares bytes. It catches tampering and drift but would replicate a bug shared by the adapter. The independent evidence is the brute-force probes above. The engine note's phrase "independently replays each accepted certificate" should read "re-executes".
- **m6 · Scope conflation in profile rows.** `order-lift` rows carry objectives `first_order_normality` and `higher_order_normality` with no missing conditions and `conclusion_scope: paper`, yet the conclusion concerns two rational periods, which are never normal numbers. `missing-digit-model` rows carry `nonnormality` and `strict_discrepancy` with no missing condition although no named real is tied to the subshift (the target field is the adapter name). The `supported_conclusions` text states the true scope, but the empty `missing_conditions` can read as a closed question. A `scope_kind` such as `rational_period` or `subshift_model` would remove the ambiguity.
- **m7 · Documentation notes.** (a) The cube adapter does not enforce Theorem 11's "word is neither `0^L` nor `(b−1)^L`" hypothesis. That hypothesis belongs to the sharp asymptotic formula; the adapter's lower count only needs the exact floor identity and extra constant-run hits can only add, and 336 random receipts (constant words included) verified. The note should say so. (b) The Paper-proof branch of `stationary-lp` with no extra rows is unreachable, since a stationary measure avoiding any word always exists for base 2 or more, so the margin cannot be positive. It is harmless dead code but could be removed.

## 6. Scope and limits

This audit re-derived the arithmetic of the adapters and probed the engine's filesystem and query boundaries. It did not re-prove the paper theorems behind the "Paper proof" labels (Euler cube Theorem 11, the multiplier concentration bound, the entropy–discrepancy argument); those rest on the cited notes. The finite brute-force probes are finite measurements and say nothing asymptotic. This is cross-provider AI review, not independent human peer review.
