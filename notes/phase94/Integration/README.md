# Phase 94 · Integration & Audit Scripts

- [`baseline-blurbs.tsv`](baseline-blurbs.tsv): SHA-256 fingerprint baseline of all **977** pre-Phase-94 blurbs captured at dispatch base `42d477798221d332b017fc03dbfe5cdf68801013` (verified unchanged by `python3 scripts/reader_schema.py fingerprint --check notes/phase94/Integration/baseline-blurbs.tsv`).
- [`inventory.py`](inventory.py): Immutable Git-tree comparator pinning `origin/main` (`c4cac311`), Phase 89–93 receipts (`d5dc80de`, `839efdb8`, `9277b266`, `f7d960d0`, `a871c08d`), Phase 94 dispatch (`42d47779`), and `--candidate HEAD` across all registries, barriers, four permanent benchmark rosters, Lean modules, and `declarations.json`. Tested under both `python3 -I -B` and `python3 -I -B -O`.
- [`reviewer_map.py`](reviewer_map.py): Exports clean GitHub blob-pinned Markdown reviewer maps from any pinned `--base` (`c4cac311` cumulative vs. `origin/main` or `a871c08d` incremental vs. Phase 93 receipt) to a target directory without mutating the checkout.

Finite checks verify only their stated finite inputs. Cross-model review is not independent human peer review.
