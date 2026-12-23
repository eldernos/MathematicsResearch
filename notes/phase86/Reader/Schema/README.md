# Phase 86 · G1 · The `blurb` field, its validator and the pilot

*Package G1 (schema and editorial pilot). Base `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`. Implementation commit `50b6810c3b12ccb05f98b4def08f4c58bea9560f`; two later tests and this folder's README follow it. Evidence labels: **Finite certificate** for the software checks below; the blurbs are editorial text. No result record, status, evidence label, benchmark or generated file is changed, and no mathematical claim is made. Cross-model review is not independent human peer review: the pilot blurbs are proposals, written by the builder against each statement and scope, and have had no separate specialist or first-reader pass.*

## 1. Interface

Each `[[result]]` of `docs/registry/*.toml` may carry one `blurb`.

- `result["blurb"]` is a plain string of at most 280 Unicode characters. Nothing in it is Markdown, HTML or TeX, and it contains no identifier, link, status or project code. The views print those beside it.
- In the TOML file it is one ordinary basic-string line directly after `title`.

~~~toml
[[result]]
id = "LS-50"
title = "One labelling for countably many logarithm series and the paired series for π"
blurb = "One labelling of the odd terms serves the series for ln((q+1)/(q−1)) for every integer q ≥ 2 and …"
topic = "localized"
~~~

The blurb text for the example is quoted from [pilot.json](pilot.json), which is the only copy. The rules, the staged requirement and the import are specified in [SCHEMA.md](../../../../docs/registry/SCHEMA.md#plain-language-blurb) and enforced by [`scripts/reader_schema.py`](../../../../scripts/reader_schema.py) and [`scripts/portal.py check`](../../../../scripts/portal.py). The [digest](../../../../scripts/reader_digest.py) can render registry blurbs. Its preview overlay has separate checks at this pin. Run the schema check on the imported registry and generate production views from that registry without an overlay.

Why this shape: a canonical one-line spelling means an import can insert or replace exactly one line and prove that every other byte is unchanged; plain text means no view has to guess what to escape; 280 characters counted as code points after NFC, with astral characters excluded, gives one count in Python, JavaScript and a screen reader; and a single source with views generated from it keeps the blurb from drifting from the statement.

## 2. The pilot

[pilot.json](pilot.json) holds 23 proposed blurbs keyed by identifier, in registry order and canonical form. Use `reader_schema.py import pilot.json --replace` without `--write` to validate the examples even if live wording has changed.

| Group | IDs | Why |
| --- | --- | --- |
| Phase 85 results | LS-44 to LS-50 | The seven examples G1 must begin with: paper, Lean, a barrier, a conditional implication, a decision procedure. Each blurb says what is not proved about ln 2 itself |
| Lean, unconditional | ST-01, LS-01, LS-40, DS-02, MW-07, CR-03 | Short and long statements, explicit values, a narrow theorem and two counterexamples |
| Mixed Lean and paper | LS-25, CC-73 | The formal part and the written part are named separately |
| Paper | LS-21, LS-39 | An obstruction result and a benchmark-facing ln 2 construction |
| Finite computation | CC-18, GF-361, GF-411, GF-435 | Each blurb says that the evidence is finite and what is not claimed |
| Provisional | CC-51, CC-73, GF-127 | Each names its dependence on an unrefereed source. One reconstructs an outside claim |

By status the pilot has 9 `paper`, 8 `lean`, 4 `computation` and 2 `lean+paper`. It covers 5 of the 9 topics and 7 of the 10 families (LS, ST, DS, MW, CR, CC, GF). **No result in the registry at the base is `pending` or `withdrawn`** (860 results: 466 `paper`, 218 `lean+paper`, 156 `lean`, 20 `computation`), so those statuses are exercised only by the synthetic fixtures and controls below. The three provisional results are the unrefereed-source cases available without choosing a benchmark-facing family.

What the validator cannot decide, and the pilot does not claim: that a blurb is true. Each was written from the statement and scope. A specialist must check them, and a first reader must check clarity, before any is distributed (G2).

## 3. What is checked, and what failed on the way

Rules and codes are tabulated in SCHEMA.md. The ones that found real defects in my own first drafts of the pilot:

| Draft | Rule that rejected it | Disposition |
| --- | --- | --- |
| LS-48 mentioned ln 2 | `number`: "2" occurs in none of the title, statement and scope. LS-48 speaks of "the weighted odd logarithm series" | Reworded to the statement's own words. The ln 2 specialization is in LS-44, not LS-48 |
| LS-21 at 308 characters | `length` | Cut to 279 |
| LS-44 "ln 2 itself is not settled" | `inflation` matched *settled* | The pattern was too wide: *settled* and *resolved* (passive, usually negated) were dropped, *settles*, *resolves*, *solves* and *solved* kept |
| A pending blurb "has not yet been checked in Lean" | `status`: kernel-claim pattern matched the negated clause | Negated clauses are removed before the kernel-claim test. Tested both ways |

Limits worth knowing. The sentence count is a heuristic (a full stop followed by a capital letter or digit). The CamelCase rule also rejects a personal name such as McDonald; reword it. The number check is a substring check at digit boundaries after NFKD, so `10¹²` matches `10^12` and `1/3` must occur as `1/3`; it checks provenance, not meaning. Nothing checks that a condition in the statement survives into the blurb, which is the specialist's job. Routes not taken: allowing italic markup (rejected: every consumer would need a renderer), multi-line TOML strings (rejected: the import could not stay one line), a length measured in bytes or graphemes (rejected: the site and Python would disagree), and a per-record escape hatch for a failing rule (rejected: it would be fail-open; reword instead).

## 4. Controls and failures

[controls.json](controls.json) records 42 blurb controls (9 accepted, 33 rejected, with the exact set of rule codes each must produce) and 9 malformed patches. Every blurb-text rule code of the SCHEMA.md table except `type`, `empty` and `duplicate` (unit tests) is hit by a rejecting control, and `test_reader_schema.py` replays them. The accepted controls include exactly 280 characters, `π`, superscripts and fractions, a withdrawn, a pending, a finite and a provisional result, and a negated formal claim. The rejected ones include 281 characters, a project code, a phase label, a Lean name, Markdown, TeX, a pipe, an entity, a link, a missing full stop, an ellipsis, a lower-case start, three sentences, a repeated title, a truncated statement, a number absent from the record, a kernel claim on a paper result, each status mismatch, an unconditional provisional claim, a model that "solved" a problem, a no-break space, a zero-width space, an emoji, a decomposed accent, a double space and a line break. The malformed patches are a duplicate key, an array, an empty object, a lower-case identifier, one with a leading zero, a non-string value, `NaN`, a trailing comma and a byte order mark.

Controls of the registry mechanics, in `test_reader_schema.py`: the missing-blurb count under `--require-blurbs`; a ledger range, an inverted, overlapping, unknown-family or unregistered range and a ledger that is not TOML; a duplicate identifier in the registry; a duplicate blurb; a blurb moved below another key, written with single quotes, with a `\u` escape, twice or as a multi-line string; a statement line that begins `blurb = "x"`; a byte order mark, mixed line endings and invalid UTF-8; an unknown identifier in a patch; a status mismatch against the record; a patch with one bad entry among good ones (nothing is written and no temporary file remains); and a fingerprint check that detects a status change, an edited statement, a changed group, a lost identifier and a reordering while ignoring a changed blurb.

## 5. Import utility and the unchanged-identifier guarantee

~~~sh
python3 scripts/reader_schema.py import patch.json            # dry run, prints a JSON report
python3 scripts/reader_schema.py import patch.json --write    # writes
python3 scripts/reader_schema.py import patch.json --replace --write   # also rewrites an existing, different blurb
python3 scripts/reader_schema.py merge a.json b.json --out all.json    # disjoint ranges only
python3 scripts/reader_schema.py export --out current.json
python3 scripts/reader_schema.py missing
python3 scripts/reader_schema.py fingerprint --check notes/phase86/Reader/Schema/baseline-17e08383.tsv
~~~

The patch is one JSON object `{"LS-44": "…", …}`. Duplicate keys, non-string values, unknown identifiers, a byte order mark and any blurb that breaks a rule reject the whole patch before any file is touched. For each file the utility works on bytes, keeps its line ending (the working tree here is CRLF and Hail is LF), inserts or replaces only the blurb line, then re-parses and proves that (a) the file differs only in blurb lines, (b) removing them restores the original bytes, (c) every record equals the original apart from `blurb`, (d) every blurb round-trips through TOML and sits on the canonical line. Writing goes through a temporary sibling and `os.replace`, and a second run of the same patch writes nothing. The report gives the SHA-256 of each touched file before and after.

[baseline-17e08383.tsv](baseline-17e08383.tsv) lists the 860 identifiers at the base with their status and the SHA-256 of the record without its blurb, so `fingerprint --check` fails on a missing or reordered identifier, a changed status and any other edit to a record, unless the identifier is named in `--allow`. The digests are the same for the CRLF working tree and for the LF blobs of the base. A permanent test checks the structural part (no identifier lost, reordered or duplicated) against the live registry.

### Safe import and recovery

Use an exclusive integration checkout. Stop other writers until verification finishes. Each named report, export, merge or fingerprint output requires a fresh filename in an existing directory outside the registry. This includes dry runs. Publication uses a hard link to a staged sibling, so use a filesystem that supports hard links. A competing output is preserved.

1. Before writing, copy the entire registry byte for byte to a private directory outside the checkout. Record the file list and SHA-256 hashes. Save the old map with `export --out before.json` and the record fingerprint with `fingerprint --write before.tsv` there. Keep these files until the reviewed registry and ledger are committed together.
2. Inspect a dry run and write with a different report name. The writer stages new and old bytes, checks the registry file set and original bytes, then checks each target again before replacement. If replacement, the registry check or report publication fails, it attempts to restore written files in reverse order. A changed target is left alone and reported as an incomplete rollback.
3. After an interruption or incomplete rollback, stop writes and preserve the failed tree for comparison. Reconcile any intervening edits separately. Restore the registry from the private copy, including original line endings. Compare the complete filename list and every hash, compare a fresh export with `before.json` including absent IDs, then run `fingerprint --check before.tsv` and `check`. Inspect leftover `.reader-*` siblings before removing them. Repeat the dry run from the verified state.

Replacement is atomic per file. The batch has no crash journal or lock against concurrent editors. An edit between the last read and replacement can still be lost. The fingerprint excludes blurbs, and importing the old map with `--replace` cannot delete newly inserted fields.

## 6. Implementation evidence

| Check | Result |
| --- | --- |
| `scripts/test_reader_schema.py` on Windows, Python 3.12.2, working tree CRLF | 58 tests pass in about 29 s at `50b6810c`, 60 at `d56cfc21` |
| The same on Hail, Python 3.14.4, `python3 -I -B` and `python3 -I -B -O` | `50b6810c`: 58 tests, both modes (that archive was exported on Windows and its files were CRLF). `d56cfc21`: 60 tests in 19 s and 18 s on an LF archive (`git -c core.autocrlf=false archive`), both modes |
| `reader_schema.py check`, normal and `-O`, on Hail at `d56cfc21` | identical output: 0 blurbs, 0 errors; `fingerprint --check` 0 problems |
| Pilot import with `--write` into the Hail copy of the real registry | 23 inserted into 7 files. `check`: 23 blurbs, 0 errors. `export` equals `pilot.json` byte for byte. `fingerprint --check` 0 problems. Deleting every `blurb = ` line of `LS.toml` gives SHA-256 `360a3ab2…a7be`, the digest of `LS.toml` at the base. A second `--write` reports 23 `unchanged` and touches no file |
| All 860 real records have `id` then a one-line `title` directly after `[[result]]` | tested for every file; the fingerprint is identical for the CRLF working tree and the LF base blobs |
| Hail, whole suite `python3 -I -B -m unittest discover -s scripts -p "test_*.py"` on archives (not Git checkouts) of the base and of `50b6810c` | base: 1020 tests, 40 failures, 13 errors, 5 skipped. Head: 1078 tests (the 58 new ones pass), 40 failures, 13 errors, 5 skipped. The 53 failing or erroring tests are the same set in both runs (arithmetic-engine and proof-index tests that need a Git history, and three site tests). This shows that the change adds no failure there; it is **not** the phase verification, which needs the full Hail checkout and sequence of J1 |
| `portal.py check --skip-figures` at `d56cfc21` | the new hook runs and passes; the only error is `scripts/README.md is stale`: that file is generated from script docstrings, and I did not regenerate it (see §8). `--require-blurbs` reports `blurb missing for 860 required results`, as it should |

The suite-wide comparison used private directories under `/tmp` on Hail, removed afterwards. `d56cfc21` differs from the final head of this package only in this README, so its replay stands for the head.

## 7. Exact replay

On any checkout of the implementation commit:

~~~sh
python3 -B -m unittest discover -s scripts -p "test_reader_schema.py"
python3 -I -B -O scripts/reader_schema.py check
python3 -I -B scripts/reader_schema.py import notes/phase86/Reader/Schema/pilot.json
python3 -I -B scripts/reader_schema.py fingerprint --check notes/phase86/Reader/Schema/baseline-17e08383.tsv
~~~

At the original pre-import pin, the second and fourth commands print `0 errors` and `0 problems`; the third prints `"inserted": 23` and `"mode": "dry run"`. On Hail the replay used a private directory under `/tmp` from `git -c core.autocrlf=false archive d56cfc21… scripts docs notes/phase86 Audit.lean` and nothing outside it. To regenerate the baseline at another pin: `reader_schema.py fingerprint --write FILE`.

## 8. Migration instructions for the coordinator

1. Cherry-pick the implementation commit (it touches only `docs/registry/SCHEMA.md`, `scripts/portal.py`, `scripts/reader_schema.py`, `scripts/test_reader_schema.py` and this folder). Run `python3 scripts/portal.py build` once so that the generated `scripts/README.md` lists the two new scripts, and commit that generated file.
2. **Pilot.** `python3 scripts/reader_schema.py import notes/phase86/Reader/Schema/pilot.json --write`, then create `docs/data/blurb-coverage.toml` with `complete = false` and one range, `LS` 44 to 50 (the seven Phase 85 examples). Commit the registry edits and the ledger together. The other 16 pilot blurbs are optional until reviewed; if imported, add their ranges too (`CC` 18 18, …) or leave them outside the ledger, where they are still validated.
3. **Review before distribution.** G2 review of the pilot blurbs (specialist for the mathematics, first reader for clarity; an extra independent pass on CC-51, CC-73, GF-127 and the benchmark-facing LS-39). Edits go into a patch and `import --replace --write`.
4. **Backfill by disjoint ranges.** Each editor writes `ranges/<FAMILY>-<first>-<last>.json` keyed by identifier. The integrating editor runs `merge` (it fails if two patches claim one identifier), then `import --write`, then extends the ledger by the imported ranges in the same commit. `reader_schema.py missing` lists what remains as compact ranges. Re-run `fingerprint --check` against the baseline after each integration; pass `--allow` only for identifiers whose record this phase deliberately edited, and say which in the commit message.
5. **Newly added results** (Phase 86 registrations) enter with their blurb, and their range is added to the ledger in the same commit.
6. **Closing.** When every result has a blurb, set `complete = true`. From then on `portal.py check` fails for any result without a blurb, with no flag. The dispatch's `portal.py check --strict` then passes only if the ledger is complete or `--require-blurbs` is also given; the coordinator should run both before the final pin.
7. Generators (`portal.py build`, `site.py`, the digest and search index) must read `result["blurb"]` and print it as plain text, escaped for their output format. They may not shorten, reword or fall back to the statement.

## 9. Remaining steps and open points

- G2 review of the 23 pilot blurbs and the backfill of the other 837. This package writes no blurb outside the pilot and edits no record.
- Verify portal, site and digest integration against the same imported registry. The digest still needs the shared contextual validator.
- The ledger file does not exist yet; with none, nothing is required and `check` warns once blurbs are present. Creating it is step 2.
- The heuristics (sentence count, CamelCase names, the inflation list) were tuned on 23 blurbs. The first backfill batches will find false positives. Widen a rule only in `reader_schema.py` with a control in `controls.json`; never add a per-record exemption.
- A one-sentence blurb of a result whose statement has several independent conclusions (CC-73, LS-47) necessarily chooses; the scope in the registry remains the authority.
