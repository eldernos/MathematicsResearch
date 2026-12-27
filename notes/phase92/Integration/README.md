# Phase 92 · Integration evidence

The [inventory](inventory.py) compares remote `origin/main` (`c4cac311`), Phase 89 receipt (`d5dc80de`), Phase 90 receipt (`839efdb8`), Phase 91 receipt (`9277b266`), and Phase 92 dispatch (`e2dc66fd`). The [baseline fingerprints](baseline-blurbs.tsv) hold all 959 pre-Phase-92 result blurbs unchanged. The [reviewer map](reviewer_map.py) exports immutable declaration and proof spans against both `origin/main` (cumulative Phases 89–92) and Phase 91 receipt `9277b266` (Phase 92 alone).

~~~sh
python3 -I -B notes/phase92/Integration/inventory.py --candidate HEAD
python3 -I -B notes/phase92/Integration/reviewer_map.py HEAD combined
python3 -I -B notes/phase92/Integration/reviewer_map.py HEAD since-91 --base 9277b2668e0ea0101f9d2a98731a38f44b11def0
python3 scripts/reader_schema.py fingerprint --check notes/phase92/Integration/baseline-blurbs.tsv
~~~

Run every Phase 92 Python checker from an isolated scratch copy in both `python3 -I -B` and `python3 -I -B -O` modes:
- `notes/phase92/Converse/verify.py` vs `expected.txt`
- `notes/phase92/Rates/verify.py` vs `expected.txt`
- `notes/phase92/Partners/verify.py` vs `expected.txt`
- `notes/phase92/Radices/verify.py` vs `expected.txt` and `notes/phase92/Radices/independent.py` vs `independent_expected.txt`
- `notes/phase92/Binary/verify.py` vs `expected.txt`
- `notes/phase92/Continuing/verify.py` vs `expected.txt`

The final verification receipt (`reviews/phase92/Verification.md`) records the full Hail gate counts, commit pins (`dispatch`, `S`, `C`), standalone unit tests, and checker replay hashes.
