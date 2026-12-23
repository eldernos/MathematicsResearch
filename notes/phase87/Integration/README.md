# Phase 87 comparison and review routes

Run from the root of a full-history checkout. The baseline captures main after the Phase 86 merge, its research parent, and the later dispatch. It verifies that the merge has the Phase 86 receipt as an ancestor and that the dispatch preserves the entire roster and all 876 old records. The historical Phase 86 tools and fixtures are unchanged.

~~~sh
python3 -I -B notes/phase87/Integration/inventory.py | cmp - notes/phase87/Integration/baseline.json
python3 -I -B notes/phase87/Integration/inventory.py --candidate HEAD
python3 scripts/reader_schema.py fingerprint --check notes/phase87/Integration/baseline-blurbs.tsv
python3 -I -B notes/phase87/Integration/reviewer_map.py HEAD ../phase87-map
python3 scripts/reader_bundle.py --out ../phase87-reader
~~~

Use fresh output paths outside the checkout. Repeat the comparison and map with Python optimization and compare the bytes. The [outgoing scanner](../../phase86/Integration/outgoing.py) requires an ancestor. For this phase supply the merge base, after checking that its tree equals main and that both outgoing commit sets are identical.

The [digest](../../../docs/digest/phases-3.md#phase-87) and [phase overview](../Results.md) are the short proof routes. The exported map uses the supplied revision for every source URL. The reader opens locally at open.html. Its result search and subject navigation work offline. GitHub files, general site search and public papers require a connection.
