# Phase 91 · Integration evidence

The [inventory](inventory.py) compares remote `origin/main` (`c4cac311`), Phase 89 receipt (`d5dc80de`), Phase 90 receipt (`839efdb8`), and Phase 91 dispatch (`fc901ae5`). The [baseline fingerprints](baseline-blurbs.tsv) hold all 950 pre-Phase-91 result blurbs unchanged. The [reviewer map](reviewer_map.py) exports immutable declaration and proof spans against both `origin/main` (cumulative Phases 89–91) and Phase 90 receipt `839efdb8` (Phase 91 alone).

~~~sh
python3 -I -B notes/phase91/Integration/inventory.py --candidate HEAD
python3 -I -B notes/phase91/Integration/reviewer_map.py HEAD combined
python3 -I -B notes/phase91/Integration/reviewer_map.py HEAD since-90 --base 839efdb8fcbd9fd18d306e78540d074de41e467d
python3 scripts/reader_schema.py fingerprint --check notes/phase91/Integration/baseline-blurbs.tsv
~~~

Run every Phase 91 Python checker from an isolated scratch copy in both `python3 -I -B` and `python3 -I -B -O` modes:
- `notes/phase91/Binary/verify.py` vs `expected.txt`
- `notes/phase91/Collatz/Core/check.py` vs `expected.txt`
- `notes/phase91/Collatz/Edits/verify.py` vs `expected.txt`
- `notes/phase91/Distance/verify.py` vs `expected.txt`
- `notes/phase91/Transducers/verify.py` vs `expected.txt`
- `notes/phase91/Ternary/verify.py` vs `expected.txt` and `notes/phase91/Ternary/cones.py` vs `cones_expected.txt`
- `notes/phase91/Logs/verify.py` vs `expected.txt` (plus all seven `--negative` controls)

The final verification receipt (`reviews/phase91/Verification.md`) records the full Hail gate counts, commit pins (`dispatch`, `S`, `C`), standalone unit tests, and checker replay hashes.
