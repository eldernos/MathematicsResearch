# Phase 95 · Integration & Audit Scripts

- [`baseline-blurbs.tsv`](baseline-blurbs.tsv): SHA-256 fingerprint baseline of all **987** pre-Phase-95 blurbs captured at dispatch base `a8d0fbcaef1298664b1b450fdec321ce885a53d5` (verified unchanged by `python3 scripts/reader_schema.py fingerprint --check notes/phase95/Integration/baseline-blurbs.tsv`).
- [`inventory.py`](inventory.py): Immutable Git-tree comparator pinning `origin/main` (`c4cac311`), Phase 89–94 receipts (`d5dc80de`, `839efdb8`, `9277b266`, `f7d960d0`, `a871c08d`, `d0402dae`), Phase 95 dispatch (`a8d0fbca`), and `--candidate HEAD` across all registries, barriers, four permanent benchmark rosters, Lean modules, and `declarations.json`. Tested under both `python3 -I -B` and `python3 -I -B -O`.
- [`reviewer_map.py`](reviewer_map.py): Exports clean GitHub blob-pinned Markdown reviewer maps from any pinned `--base` (`c4cac311` cumulative vs. `origin/main` or `d0402dae` incremental vs. Phase 94 receipt) to a target directory without mutating the checkout.

Finite checks verify only their stated finite inputs. Cross-model review is not independent human peer review.
