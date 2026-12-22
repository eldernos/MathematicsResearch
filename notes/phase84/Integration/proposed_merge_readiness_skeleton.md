# Proposed Phase 84 Merge Readiness skeleton

> **Proposal only; not a merge approval.** The coordinator owns `reviews/phase84/MergeReadiness.md`. Replace every `PENDING` from current evidence and repeat the exact-range and read-only mergeability checks at close. Do not modify `main`, merge, open a PR, publish, or claim CI without current evidence.

## 1. Verdict and scope

| Field | Dispatch baseline | Final coordinator entry |
| --- | --- | --- |
| Research merge disposition | **NOT READY — Phase 84 review, integration and verification pending** | **PENDING** |
| Preprint/release disposition | **SEPARATE AND PENDING; no release authority exercised** | **PENDING; report separately** |
| Reviewed source commit | Dispatch `0038506b2c787044850f7ccb90923564ae89d94f` | **PENDING exact Phase 84 SHA/tree** |
| Verification receipt | Phase 83 only; Phase 84 receipt does not yet exist | **PENDING real path and registration** |
| Cross-model review boundary | Not independent human peer review | Restate and record any remaining human-review requirement |

## 2. Merge base and exact range versus `main`

| Check | Verified dispatch value | Final value |
| --- | --- | --- |
| `origin/main` | `7823139193cb44a1836ba78dd343b43c3e3334b5` | **PENDING** |
| Candidate commit | `0038506b2c787044850f7ccb90923564ae89d94f` | **PENDING** |
| `git merge-base origin/main <candidate>` | `7823139193cb44a1836ba78dd343b43c3e3334b5` | **PENDING** |
| `git rev-list --count origin/main..<candidate>` | **245** | **PENDING** |
| `git rev-list --count <candidate>..origin/main` | **0** | **PENDING** |
| Exact commit range reviewed | `origin/main..0038506b` | **PENDING full range and per-commit coverage** |

Record the final commands, full SHAs and trees in the verification receipt. A short SHA is display-only.

## 3. Registry, result-index and phase-membership comparison

| Check | Dispatch result | Final result |
| --- | --- | --- |
| Registered results | **846** = 797 on `main` + 49 in Phases 78–83 | **PENDING** |
| Missing IDs from `main` | **0** | **PENDING** |
| Unexpected new IDs | **0** | **PENDING** |
| Duplicated registry IDs | **0** | **PENDING** |
| Duplicated/missing/extra phase memberships | **0 / 0 / 0** | **PENDING** |
| Generated result-index rows and registry set | **846; exact match** | **PENDING** |
| Phase additions | **78:6, 79:6, 80:9, 81:8, 82:9, 83:11** | **PENDING exact Phase 84 additions** |
| Family totals | `AC 11, CC 75, CR 7, DS 11, GF 613, LS 38, MW 10, OP 22, ST 35, SY 24` | **PENDING** |
| Barriers / Lean modules / declarations | **333 / 397 / 5,607** | **PENDING** |
| Fixed rosters | **BC 50, BF 27, EOP 15, OB 28** | **PENDING; no renumbering** |

List every accepted Phase 84 ID and family delta, follow each result to its proof, and distinguish registered theorems from conjectures in notes. Preserve all earlier snapshots and generated-output provenance.

## 4. Benchmark comparison and metadata dates

At dispatch all four files say `17 December 2026 (Phase 77)`; Phase 77 is the last genuine evidence review named by the dispatch. The comparison to `main` found zero label changes and 51 added `registry_ids` links (48 classical, 3 open-problem), with zero removed links.

| File | Records | Metadata date at dispatch | Label changes vs `main` | Link additions / removals | Final genuine-review audit |
| --- | ---: | --- | ---: | ---: | --- |
| `classical-constants.toml` | 50 | 17 December 2026 (Phase 77) | 0 | 48 / 0 | **PENDING** |
| `arithmetic-families.toml` | 27 | 17 December 2026 (Phase 77) | 0 | 0 / 0 | **PENDING** |
| `open-problems.toml` | 15 | 17 December 2026 (Phase 77) | 0 | 3 / 0 | **PENDING** |
| `occurrence-benchmarks.toml` | 28 | 17 December 2026 (Phase 77) | 0 | 0 / 0 | **PENDING** |

For the final diff, report evidence-label changes separately from new links and factual prose. Change a status only when a registered result or named published theorem warrants it; never from finite statistics, conditional results, heuristics or cross-model review. Refresh metadata from TOML sources only after statement checking.

## 5. Source-lock pin and generated evidence

| Item | Phase 83 verified baseline | Phase 84 final entry |
| --- | --- | --- |
| Review snapshot *S* | `d96ba2f39aa8354d05529cef57077e4227454fd9` | **PENDING SHA/tree** |
| Verified proof-index lock *C* | `c9804fad001386beb1bd73b16a42b1e9e1fe95ab` | **PENDING SHA/tree** |
| Lock tree | `5d8b01b3ad167c8a9a866f855e3cc18d35b48b85` | **PENDING** |
| Lock validation | `refresh_proof_sources.py check . --snapshot d96ba2f3… --only-lock-diff` passed at Phase 83 | **PENDING exact command/result** |
| Portal/site | Phase 83 strict build and acceptance passed | **PENDING current logs** |
| Declaration manifest / Lean units | 5,607 declarations; 397 modules at dispatch | **PENDING regeneration and checks if sources changed** |

Re-pin and retest affected gates if any source changes after *S* or *C*. Never hand-edit generated registries, indexes, units or figures.

## 6. Chronology, snapshot and receipt coverage

- Dispatch confirms all six links `reviews/phase78/Verification.md` through `reviews/phase83/Verification.md` in `docs/chronology.md`, with every target present: **PASS**.
- `docs/principal-results.md` retains the Phase 46 snapshot marker and is byte-identical to `origin/main`: **PASS**.
- Phase 84 phase card, review page and verification receipt: **PENDING actual files**. Do not link a nonexistent receipt as passed; add and verify the link only after the real file exists and is registered.
- README survey, living research directions, rendered review and site: **PENDING coordinator inspection**.

## 7. Running-review coverage and pending commits

The dispatch ledger has 1,231 unique rows and ends at `ddc29ae624b8822d91122ef79ae422a12b4165ea`. Nine commits in the main-to-dispatch range are absent; six are `review/`-only and exempt under the running-review procedure. These three are non-exempt and must be appended when Phase 84 updates the review:

1. `c9804fad001386beb1bd73b16a42b1e9e1fe95ab` — proof-index lock refresh, 5 changed paths.
2. `6d1d85f02e88f32e8e1422d5f54800f5b393bc3b` — Phase 83 Hail verification receipt, 1 changed path.
3. `0038506b2c787044850f7ccb90923564ae89d94f` — Phase 84 dispatch/planning, 8 changed paths.

**Final coverage:** **PENDING** exact ordinals, categories, contributions, all later integration/review/receipt commits, `review/phases/84.html`, affected sections, `review/build.py --pdf`, and `review/build.py --check`.

## 8. Package review and mathematical coverage

| Package | Required final evidence |
| --- | --- |
| A / A-blind | Exact claim/quantifier review, independent first-gap report, combined reconciliation, source SHA and rechecks |
| B | Lean declaration scope, `hmean`/`hW`/transfer status, kernel/build/axiom checks and independent review |
| C1 / C2 | Original-ln 2 versus transferred-series separation, endpoint quantifiers, hostile controls and independent C1 valuation check |
| D | Initialized-seed conventions, counterexample tests, stop-rule disposition and exact EOP-01 boundary |
| E | Fixed-translation/all-cutoff/all-class quantifiers, BA-320 boundary and stop-rule disposition |
| F | Coupled-average estimate, CRT obstruction, final-attempt/pause decision and benchmark non-upgrade |
| G | Separate local mathematical/editorial/release reviews; no private material in the research branch |
| H | Fresh independent audit of registry, benchmarks, review ledger, lock, range and mergeability |

For every accepted result record claim, strongest prior result, change, quantifiers, evidence, source SHA, objection, formal declaration and next missing step. Keep all tentative claims **Open**.

## 9. Known warnings and limitations

Phase 83 baseline, to be rechecked rather than assumed for Phase 84:

- 8 pre-existing legacy strict-portal warnings (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`, `GF-558`, `GF-559` `lean+paper without inputs`; `GF-526` main declaration note); zero Phase 83 warnings.
- 3 intentional Markdown hard-break trailing-space reports in historical Phase 83 reviews; no code/TOML/note whitespace errors.
- Unrefereed external inputs and pending published-clause comparisons remain as recorded in the Phase 83 receipt.
- `Phase83ShellAssembly.ae_tendsto_prefix_avg_of_azuma` remains conditional on `hmean`; independent human peer review remains outstanding.

**Final warnings/skips:** **PENDING exact current command output, disposition and any newly introduced warning.**

## 10. Competing branch and worktree changes

At dispatch the merge base equals `origin/main`, so the reverse range is zero and this comparison shows no competing `main` commits. Package worktrees and the local-only manuscript lineage are separate and not integrated by this baseline.

Final coordinator checklist:

- **PENDING** fresh `origin/main` tip and exact forward/reverse ranges.
- **PENDING** all active package branch/worktree heads, bases, trees and exclusive-scope checks.
- **PENDING** remote phase tips and full release/research tags; preserve unrelated edits and earlier tags.
- **PENDING** diff each competing change that affects shared registry, review, lock, README, generated outputs or verification.
- **PENDING** confirm no local-only manuscript, credentials, contact data or private delivery files entered the research branch.

## 11. Release isolation

Research readiness and preprint release readiness are independent. The local manuscript revision, reader guide, review contacts, API credentials and release action remain outside this research merge record except for a public-safe status. No pending author decision or API prerequisite may block an otherwise verified research receipt; conversely, research verification does not authorize publication.

| Release gate | Status |
| --- | --- |
| Corrected local revision and unchanged headline review | **PENDING** |
| Independent mathematical/editorial review | **PENDING** |
| Author-specific decisions | **PENDING** |
| API/readiness conditions and secret handling | **PENDING; no secrets in Git or reports** |
| Actual release outcome | **NOT PERFORMED BY H; PENDING separate authorized owner** |

## 12. Read-only mergeability result

Dispatch command:

```sh
git merge-tree --write-tree origin/main 0038506b2c787044850f7ccb90923564ae89d94f
```

Result: exit **0**, single output tree `f7b291441b341fbaf90616f9e069ced1497ca727`, exactly the candidate tree. `HEAD` and `origin/main` were unchanged before/after. This is a read-only mergeability check, not a merge, CI run or approval.

Final candidate: **PENDING** rerun against the fresh `origin/main`, record exit/stdout/stderr and conflicts if any, and verify refs/worktree remain unchanged.

## 13. Verification evidence required before readiness

- **PENDING** clean full-history Hail checkout of final lock *C*, required tags and pinned packages; no WSL.
- **PENDING** prescribed Lean, portal, site, exact-checker and replay commands with logs and exit codes.
- **PENDING** `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache`.
- **PENDING** `python3 -B -m unittest discover -s scripts -p "test_*.py"`.
- **PENDING** review build/check, source-lock check and final registry comparison.
- **PENDING** current CI evidence if cited; absence must be stated rather than inferred.
- **PENDING** committed `reviews/phase84/Verification.md` containing dispatch, *S*, *C*, trees, warnings, skips, replay hashes, blockers and exact receipt diff.

## 14. Blockers and closeout decision

Current blockers to any Phase 84 merge-ready claim:

1. Phase 84 mathematical packages and independent reviews are incomplete; all proposed claims remain Open.
2. The running review still needs the three named post-snapshot commits plus every subsequent Phase 84 commit.
3. Phase 84 snapshot *S*, proof-index lock *C*, Hail verification, receipt, generated-output checks and final range do not yet exist.
4. Benchmark metadata requires a genuine evidence-review audit before any refresh; no label upgrade is authorized by the new links.
5. Fresh read-only mergeability and competing-branch checks are required at the actual final candidate.
6. Preprint/release decisions are separate and remain pending; they neither establish nor substitute for research readiness.

**Final blockers / author decisions / Phase 85 stop decisions:** **PENDING coordinator closeout. Do not launch Phase 85 from this skeleton.**
