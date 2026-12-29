# Phase 96 · Integration & Audit Scripts

- [`baseline-blurbs.tsv`](baseline-blurbs.tsv): SHA-256 fingerprint baseline of all **997** pre-Phase-96 blurbs captured at dispatch base `9c7a976738d475a56345b849159cd21bb94def30` (verified unchanged by `python3 scripts/reader_schema.py fingerprint --check notes/phase96/Integration/baseline-blurbs.tsv`).
- [`baseline-benchmarks.json`](baseline-benchmarks.json): Frozen snapshot of all four permanent benchmark rosters (`BC` 50, `BF` 27, `EOP` 15, `OB` 28) at dispatch base `9c7a976738d475a56345b849159cd21bb94def30`.
- [`inventory.py`](inventory.py): Immutable Git-tree comparator pinning `origin/main` (`c4cac311`), Phase 89–95 receipts (`d5dc80de`, `839efdb8`, `9277b266`, `f7d960d0`, `a871c08d`, `d0402dae`, `05d256be`), Phase 96 dispatch (`9c7a9767`), and `--candidate HEAD` across all registries, barriers, four permanent benchmark rosters, Lean modules, and `declarations.json`. Tested under both `python3 -I -B` and `python3 -I -B -O`.
- [`reviewer_map.py`](reviewer_map.py): Exports clean GitHub blob-pinned Markdown reviewer maps from any pinned `--base` (`c4cac311` cumulative vs. `origin/main` or `05d256be` incremental vs. Phase 95 receipt) to a target directory without mutating the checkout.

Finite checks verify only their stated finite inputs. Cross-model review is not independent human peer review.
