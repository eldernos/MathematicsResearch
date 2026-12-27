# Phase 93 · Integration & Audit Scripts

- [`baseline-blurbs.tsv`](baseline-blurbs.tsv): SHA-256 fingerprint baseline of all **966** pre-Phase-93 blurbs captured at dispatch base `3072f0828fbd036f84fd2870eabb5c00796429d4` (verified unchanged by `python3 scripts/reader_schema.py fingerprint --check notes/phase93/Integration/baseline-blurbs.tsv`).
- [`inventory.py`](inventory.py): Immutable Git-tree comparator pinning `origin/main` (`c4cac311`), Phase 89–92 receipts (`d5dc80de`, `839efdb8`, `9277b266`, `f7d960d0`), Phase 93 dispatch (`3072f082`), and `--candidate HEAD` across all registries, barriers, four permanent benchmark rosters, Lean modules, and `declarations.json`. Tested under both `python3 -I -B` and `python3 -I -B -O`.
- [`reviewer_map.py`](reviewer_map.py): Exports clean GitHub blob-pinned Markdown reviewer maps from any pinned `--base` (`c4cac311` cumulative vs. `origin/main` or `f7d960d0` incremental vs. Phase 92 receipt) to a target directory without mutating the checkout.

Finite checks verify only their stated finite inputs. Cross-model review is not independent human peer review.
