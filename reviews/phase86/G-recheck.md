# Phase 86 reader engineering recheck

Rechecked `5c457a8c4ce5cf0a6eba89371c647d64ba8dc24d` against R1 to R5 of the [first engineering review](G-engineering.md), which examined `b53650885fbfa6a0af3c86e9d6218444ffa61fdd` under [dispatch G](../../docs/phase86-dispatch.md#g--a-results-library-people-can-read). The scope is those repairs, the reader schema on the current records, and the preview and recovery paths. The mathematics of the summaries is outside this recheck. Cross-model review is not independent human peer review.

**Verdict: accept.** The blocker is repaired and the strict site build, offline export and browser script pass. Three minor items remain and none blocks G.

## R1 to R5

| Item | Result | Evidence |
| --- | --- | --- |
| R1, private host name in two summaries | **Repaired** | GF-344 and GF-346 no longer name it. The strict build writes 2,495 files and `site_acceptance.py` passes. `blurb_problems` now applies `site_glossary.public_leaks`: plain and percent-encoded host names, home and drive paths, loopback addresses, the private port and a database file name are all rejected. The two public phrases the site allows stay allowed. |
| R2, no route to the digest | **Front page repaired** | The README links the digest and four entries, and [research directions](../../docs/research-directions.md) links it too. The full registry and subject page still do not (R2a below). |
| R3, `?` separator on the site home page | **Repaired** | The built page has `·`. |
| R4, preview weaker than the schema check | **Repaired** | `reader_digest.py --overlay` runs `reader_schema.plan_import` first. A double space, an unconditional kernel claim on an unrefereed paper result, a private host, an unknown identifier and a duplicate all exit 1. A rejected `build` writes nothing. Valid and empty overlays pass, also under `-I`. |
| R5, two recovery gaps | **Repaired** | With three registry files in the batch, `KeyboardInterrupt` before or after each of the three renames restored every file and left no temporary file, as did an `OSError` on the second. An intervening edit and a failed rollback rename both kept the original bytes in backups named in the error. Same results on Linux and Windows. |

## Current records

876 records, all with a summary. No identifier of the 872 at the first review is lost. LS-61 to LS-64 are new. Among the shared records the only change outside a summary is the statement of CC-77, which now spells out the two thresholds it took from CC-76; 216 summaries changed. `reader_schema.py check --strict` reports no error, and the fingerprint against the `17e08383` baseline reports no problem (that baseline predates LS-61 to LS-64 and CC-77).

55 results rest on an unrefereed source. The provisional rule still accepts any *if* or *given*, as the first review noted; [the schema](../../docs/registry/SCHEMA.md#editorial-contract) calls the mechanical rules necessary, not sufficient. One live summary, GF-560, has no other cue. Its *If* is a mathematical hypothesis of the Lean core, which the record's scope separates from the source-dependent instantiations, so this is no breach.

## Remaining, all minor

- **R2a.** [The full registry](../../docs/results.md) and the [subject page](../../docs/groups.md) have no link to the digest. G3 asks for a short-page alternative to the oversized registry, so one generated line at the top of each would help.
- **R5a.** A second interrupt *during* rollback escapes the handler. The injected case left all three files replaced and deleted the backups. It needs two interrupts and the registry is tracked by Git, but calling `recovery.pop_all()` before the rollback loop, and removing the backups after it succeeds, would keep them.
- **R4a.** No unit test covers a rejected `--overlay`. The behaviour above was checked by direct probes.

## Gates

On a clean clone of the pinned commit on Hail:

| Check | Result |
| --- | --- |
| `reader_schema.py check --strict` and baseline fingerprint | pass |
| `reader_digest.py check --strict --on-disk` | 68 pages; largest `docs/digest/phases-2.md`, 195,092 of 204,800 bytes |
| `portal.py check --strict` and `--require-blurbs` | pass, with `lean+paper` and audit-listing warnings on five GF records |
| `portal.py build` | tree stays clean |
| Strict site build and acceptance | pass; largest HTML page 467,712 bytes |
| Two bundle exports | byte-identical; 2,496 manifest hashes match |
| [Browser script](../../scripts/site_reader_browser.cjs), site and bundle | passes at 320 px with scripting on and off |
| `test_reader_*.py`, normal and `-O` | 105 pass |
| Full unit suite | 1,171 run, 5 skipped, 2 errors |

The two errors are `source pin mismatch: docs/atlas/barriers.toml` in `test_proof_index` and `test_proof_lineage`. In a scratch clone, `refresh_proof_sources.py apply . 5c457a8c… --write` cleared them and both files passed (15 tests). That refresh is not committed, and the full suite was not rerun after it.

## Left to the coordinator

The running review, the full tests after the lock commit and the editorial coverage index are separate tasks and were not checked. For the coverage index: the applied LS-64 summary differs from the replacement proposed in [the late reader check](Reader/late.md) and omits its closing sentence that the digits of the totals stay open. GitHub's rendering, Lean builds and the mathematics of LS-61 to LS-64 were not checked here.

## Replay

~~~sh
python3 -B scripts/reader_schema.py check --strict
python3 -B scripts/reader_schema.py fingerprint --check notes/phase86/Reader/Schema/baseline-17e08383.tsv
python3 -B scripts/reader_digest.py check --strict --on-disk
python3 -B scripts/portal.py check --strict
python3 -B scripts/site.py build --strict --out site
python3 -B scripts/site_acceptance.py site
python3 -B -m unittest discover -s scripts -p "test_*.py"
~~~
