# Phase 43 Wave I ? Arithmetic Research Engine

Branch `t3/arithmetic-engine-integration`, based on Phase 43 commit `428e434`. The independent engine source was recovered from committed objects at `40df7d5`. Imports and tests used isolated synthetic SQLite files. The separate live checkout and its database were outside the work.

## Track T handoff

- **T1.** Recovered the committed engine package, CLI, dashboard, benchmark, tests and guide. Reconciled the rational prime-vector and cutoff changes with the 32 Phase 42 synthesis actions. Wave IV website changes are specified below.
- **T2.** Added all eight Phase 42 adapters to certificate generation and replay. Arithmetic uses integers and fractions, and the certificate serializer rejects inexact scalar types.
- **T3.** Added the 24-node and crossing 13-node fixtures, height-342 and height-264 variants, two-group chamber optimization, the D = 191 full-alphabet dual exclusion, exact prime-band and finite prime-depth cancellation, parity-sensitive finite endpoint estimates, and BA-127 numerator/masking checks. The frontier retains odd rate, supported depth, combined rate, actual error, post-clearing window, overhang, heights, retained-prime arithmetic and template compatibility as distinct objectives.
- **T4.** Rational log domains accept many targets in a common system. Gaussian arctangents, right-half-plane Gaussian logs, real quadratic-field logs, and supported BBP/polylogarithm identities have exact checkers. The generic grid can vary their target and representation inputs.
- **T5.** Evaluates multi-clock quadratic exponent sums, Euler derivatives and residue-class polynomials, Jacobi and false theta families, denominator grids, Kempner?Mahler cycles and positive Stern polynomial clocks. Covered inputs return complete results for their requested widths and sampling scope. Uncovered candidates carry an explicit missing theorem hypothesis.
- **T6.** Added `snapshot` and `ingest-snapshot`. Import replays current certificates field by field; known historical inputs are reissued under the current checker. It records original source and config provenance, deduplicates current result IDs, recomputes frontier memberships, and returns a concise JSON handoff. Regression fixtures cover a WAL write in progress, idempotence, false objective/evidence fields, legacy reissuance and atomic abort with inconsistent source metadata.
- **T7.** Retained deterministic work-unit indexing, bounded multiprocessing and durable checkpoints. The benchmark compares candidate IDs, frontier rows and counters at one and two workers.
- **T8.** Added transactionally versioned schema 2, migration and rollback. Populated schema 1, failed migration, rollback with no receipts and provenance-preserving rollback refusal are tested. Original jobs resume only with their recorded checker and scheduler.
- **T9.** Shipped the [engine guide](../../docs/engine/README.md), [architecture](../../docs/engine/architecture.md), [migration and rollback](../../docs/engine/migration-and-rollback.md), [capability limits](../../docs/engine/capabilities.md), [verification](../../docs/engine/verification.md) and example JSON inputs.

The fixture identities and digit laws exercise the existing theorem corpus. No overnight discovery or benchmark reclassification is attributed to the integration. Cross-model review is not independent human peer review.

## Verification

The Hail Python suite passed 433 tests. The smoke benchmark passed all seven configurations with one and two workers. The portal verified the 461-result registry. An isolated run of the historical engine produced 14 regression certificates that successfully reissued through schema 1 snapshot import. The original standalone synthesis tests remain in the full suite. [Verification detail](../../docs/engine/verification.md)

## Wave IV tools page changes

Insert this block in `docs/data/tools.toml` after the `synthesis` utility and before the first route.

~~~toml
[[utility]]
id = "arithmetic-research-engine"
name = "Offline arithmetic research engine"
question = "Which representations and digit laws can a bounded exact search certify?"
command = "python3 scripts/arithmetic_research_engine.py adapters"
code = "scripts/arithmetic_research_engine.py"
guide = "docs/engine/README.md"
input = "An exact JSON search domain, an exported certificate, or a sealed SQLite snapshot."
reports = "Exact identities, compatible Pareto frontiers, limiting laws, missing hypotheses, and checkpointed coverage."
guarantee = "Local replay recomputes integer and rational arithmetic and checks theorem hypotheses."
fails = "Classical constant digit laws and unsupported exceptional-prime rates remain open."
example_input = "Submit the Phase 42 frontier or Stern clock grid from the engine guide."
example_result = "Replays the D = 191 full-alphabet exclusion and finds exact Stern word laws."
related = ["GF-235", "GF-251", "GF-255", "GF-257", "GF-264", "GF-265", "GF-266", "GF-272", "GF-277", "GF-278", "GF-281"]
~~~

Apply these three edits in `scripts/site_pages.py`.

~~~diff
@@ validate_tools, utility loop
-        if u.get("code") and not (ROOT / u["code"]).is_file():
-            errors.append(f"{TOOLS_TOML}: utility {u['id']} cites missing file {u['code']}")
+        for field in ("code", "guide"):
+            if u.get(field) and not (ROOT / u[field]).is_file():
+                errors.append(f"{TOOLS_TOML}: utility {u['id']} cites missing file {u[field]}")
@@ tools_page, utility sources paragraph
-<p class="sources">{('Related results: ' + related + ' ? ') if related else ''}{repo_link(u.get('code', script), 'Script')} ? {repo_link(note, 'Usage, mathematics and caveats')}</p>
+<p class="sources">{('Related results: ' + related + ' ? ') if related else ''}{repo_link(u.get('code', script), 'Script')} ? {repo_link(u.get('guide', note), 'Usage, mathematics and caveats')}</p>
@@ tools_markdown, after the utility Script link
         out.append(f"- [Script](../{u.get('code', script)})")
+        if u.get("guide"):
+            out.append(f"- [Usage, mathematics and caveats](../{u['guide']})")
~~~

Then regenerate `docs/tools.md` with `python3 scripts/site.py tools-doc` and run the website tests and strict portal check in Wave IV.
