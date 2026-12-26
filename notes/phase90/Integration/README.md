# Phase 90 · Integration evidence

The [inventory](inventory.py) compares remote `origin/main` (`c4cac311`), Phase 89 receipt (`d5dc80de`) and Phase 90 dispatch (`ab432f54`). The [baseline fingerprints](baseline-blurbs.tsv) hold all 942 pre-Phase-90 result blurbs unchanged. The [reviewer map](reviewer_map.py) exports immutable declaration and proof spans against both `origin/main` (cumulative Phases 89–90) and Phase 89 receipt `d5dc80de` (Phase 90 alone).

~~~sh
python3 -I -B notes/phase90/Integration/inventory.py --candidate HEAD
python3 -I -B notes/phase90/Integration/reviewer_map.py HEAD combined
python3 -I -B notes/phase90/Integration/reviewer_map.py HEAD since-89 --base d5dc80de1f326dd239d5dbde65f5d08aabc14926
python3 scripts/reader_schema.py fingerprint --check notes/phase90/Integration/baseline-blurbs.tsv
~~~

Run every Phase 90 Python checker from an isolated scratch copy in both `python3 -I -B` and `python3 -I -B -O` modes:
- `notes/phase90/Profile/certify_minimax.py` vs `certify_minimax_expected.txt`
- `notes/phase90/Extremizers/vertices.py` vs `expected.txt`
- `notes/phase90/Field/verify.py` vs `expected.txt`
- `notes/phase90/Logarithms/checker.py` vs `expected.txt` (plus all four `--negative` cases)
- `notes/phase90/Natural/check.py` vs `expected.txt`

The final verification receipt (`reviews/phase90/Verification.md`) records the full Hail gate counts, commit pins (`dispatch`, `S`, `C`), standalone unit tests, and checker replay hashes.
