# Integration evidence

The [inventory](inventory.py) compares the post-merge main c4cac311, Phase 88 receipt 75c0243a and Phase 89 dispatch 44e76ecf. The first two trees are identical. The dispatch only introduces the brief and updates chronology and directions. At opening main was 3e93272f. The [baseline fingerprints](baseline-blurbs.tsv) allow no earlier record edits. The [map](reviewer_map.py) checks the declaration spans against the chosen tip.

~~~sh
python3 -I -B notes/phase89/Integration/inventory.py --candidate HEAD
python3 -I -B notes/phase89/Integration/reviewer_map.py HEAD combined
python3 -I -B notes/phase89/Integration/reviewer_map.py HEAD since-88 --base 75c0243a559623b3b23e68ced9c41fbc029798be
python3 scripts/reader_schema.py fingerprint --check notes/phase89/Integration/baseline-blurbs.tsv
~~~

Run the phase checkers from empty scratch with absolute paths, python3 -I -B, and repeat with -O. Guarded uses --check. The [profile calculation](../Persistence/Profile.md) has a second checker in independent.py. The historical baseline fixture is [baseline.json](baseline.json). The final receipt records ordinary, optimized and deliberate rejection outcomes. It is added after verification, with the chronology pointer due at the next refresh.
