# Phase 86 reader engineering review

Reviewed `b53650885fbfa6a0af3c86e9d6218444ffa61fdd` under [dispatch G](../../docs/phase86-dispatch.md#g--a-results-library-people-can-read): the registry migration, digest generator, static reader and offline export, against the [earlier schema findings](G-schema.md), G1–G4 and the 872 registry rows. The mathematics of the summaries is outside this review. Cross-model review is not independent human peer review.

**Verdict: hold.** The migration preserves the registry and the import safeguards hold. The strict site build fails at this commit, which also stops the offline export and the full test run.

## Repairs

**R1 · Blocker. Two summaries name the private build host.** The `blurb` of GF-344 and of GF-346 contains the host name. `python3 -B scripts/site.py build --strict --out site` exits 1 and reports `groups/certificates`, `results/gf-344`, `results/gf-346`, `assets/search-v1.json` and `assets/reader-data.js`. Consequences at this commit:

- [`reader_bundle.py`](../../scripts/reader_bundle.py) produces no bundle;
- `python3 -B -m unittest discover -s scripts -p "test_*.py"` stops during a site test with no `Ran …` summary;
- the [Pages workflow](../../.github/workflows/pages.yml) runs the same strict build, so it would fail after a merge.

`portal.py check --strict` passes, so the registry checks do not see the problem. Replace the two summaries with `import --replace`. These strings pass the validator and clear the build:

~~~json
{
  "GF-344": "Finite offline tests replayed exact certificates for five arithmetic adapters, including Gould discrepancy and Taylor transitions, and rejected tampered witnesses. The recorded Linux run passed all 112 arithmetic tests.",
  "GF-346": "Finite Linux trials measured which checks ran and which reused dependency-keyed receipts across verification tiers. Linux regression fixtures also checked process-group cleanup after a timeout."
}
~~~

Also make [`reader_schema.blurb_problems`](../../scripts/reader_schema.py) reject what the site rejects (`site_glossary.public_leaks`), with a control. Leave the GF-346 title and other non-blurb fields unchanged.

**R2 · Major. The digest has no way in.** No tracked page outside `docs/digest/` links to it: not the README, the full registry, the subject page or the running review. G3 asks for clear front-page routes. Add them through the generators where the region is generated.

**R3 · Minor, visible. Corrupted separator on the site home page.** [`site_home.py` line 84](../../scripts/site_home.py#L84) has a literal `?` between “Search result summaries” and “All … results”. It appears in the built page. Use `·`.

**R4 · Minor. The preview validator still differs from the schema validator.** This is the remaining part of schema finding 4. `reader_digest.validate_blurb` accepts a double space, and accepts an unconditional kernel claim on a paper result with an unrefereed source. `reader_schema.blurb_problems` rejects both. Production is covered because `portal.py check` runs both validators. Share the schema rules with `reader_digest.py check --overlay`, or document the preview as weaker. Separately, the provisional rule is satisfied by any “if” or “given”, so it cannot establish that the unrefereed source is named.

**R5 · Minor. Two recovery gaps in the batch writer.** Both were injected at [`_batch`](../../scripts/reader_schema.py#L609):

- A `KeyboardInterrupt` after `os.replace` returns and before the path is recorded leaves that file replaced. Record the path first, and skip unchanged files during rollback.
- When rollback itself fails, cleanup deletes the staged backup copies while the message says to recover from a snapshot. Keep them and name them in the error. The [documented private snapshot](../../notes/phase86/Reader/Schema/README.md) does cover recovery.

## What passed

**Rows.** 872 records, being the 860 at `17e08383` plus CC-76, CC-77 and LS-51 to LS-60. Comparing `17e08383`, `295eb122`, `3628d3a8` and the reviewed commit: no identifier lost, reordered or moved between files, and no non-blurb field changed. All 872 have a summary of 122 to 280 characters. The baseline fingerprint reports no problem. Importing the current export or the pilot changes nothing.

**Generated files.** `portal.py build` on Linux leaves the tree clean. `reader_digest.py check --strict --on-disk` passes on Windows and Linux: 68 pages, largest `docs/digest/phases.md` at 193,676 of 204,800 bytes. No anchor of the full registry is lost, and no heading of the registry, subject page, README, chronology or state page.

**Import safety, on scratch copies.** Outputs aliasing the registry, ledger, source register or input patch were rejected in dry-run and write mode, including case, `..`, trailing-dot and alternate-stream spellings. So were a missing directory, a stale plan and a changed registry file list. A failed second or third replacement, a forced post-write check failure and a competing report file all restored the original bytes. Schema findings 1 to 3 are addressed, subject to R5.

**Command line.** `portal.py check` keeps `--strict` and `--require-blurbs` and adds `--strict-blurbs` as an alias. Export, merge and fingerprint refuse to overwrite a file, as the schema notes say.

**Site and bundle, with the two R1 strings applied to a throwaway clone.**

| Check | Result |
| --- | --- |
| Strict build and `site_acceptance.py` | 2,489 files; all eight checks pass |
| Reader rows and script-built benchmark links | 872 unique rows; 1,378 links, none broken |
| [Browser script](../../scripts/site_reader_browser.cjs), 320 px, scripting on and off | passes on the site and on the bundle |
| Two bundle exports | byte-identical; 2,490 manifest hashes match; 24 candidate editions |
| Bundle text | no checkout or home-directory path and no `main` blob or tree link |
| Largest HTML page | catalogue, 466,188 of 524,288 bytes |
| Full unit suite | 1,168 run, 5 skipped, 2 errors |

Both errors are `source pin mismatch: docs/benchmarks/classical-constants.toml`, in `test_proof_index` and `test_proof_lineage`. The proof-index lock refresh at closing should clear them; this review did not run it. The 108 tests of the schema, digest and site reader pass.

## Still open for G

- **Editorial coverage.** The committed reviews cover the 23 pilot entries. The [coverage ledger](../../docs/data/blurb-coverage.toml) records no corrections for the backfill. Mathematical reviews on separate branches (`4c85f098`, `d8394ece`, `10c6b4ac`, `a759c978`, `9a3fe49e`, `bacf27f8`, `acf6b7a0`) propose 118 replacements. Those patches are disjoint and import together with no validator error, a passing digest check and an unchanged fingerprint. They include GF-243 and GF-261, whose current summaries omit an unrefereed dependency. They do not include GF-344 or GF-346, so R1 remains after applying them. Record the integrated corrections, and the first-reader pass G2 asks for.
- **Running review.** [`review/phases/86.html`](../../review/phases/86.html) exists; `Review.html` has not been rebuilt with it.
- **Not checked here.** GitHub's own rendering of the digest, Lean builds and the proof-source refresh.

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

Linux runs used an isolated clone on Hail from a private bundle of the reviewed commit and its tags. No source or generated file of the reviewed checkout was changed.
