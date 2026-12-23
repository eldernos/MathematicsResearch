# Phase 86 · G3 reader digest generator

*Builder note for lane G (Reader), 22 December 2026. Base `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`. This lane adds no mathematics and registers no result. The digest pages are generated output: none is committed here, and the coordinator commits them through `portal.py build` after integration.*

## What it is

[`scripts/reader_digest.py`](../../../../scripts/reader_digest.py) turns the registry into short Markdown pages under `docs/digest/`. They replace the oversized [full registry](../../../../docs/results.md) (2.56 MB at the base) for readers, and the full registry stays the canonical long reference. The generator reads one plain string per record, `result["blurb"]`. Until the registry carries that field, every card shows a visible marker and the authoritative statement. The generator never writes to the registry.

| Path | Content |
| --- | --- |
| `docs/digest/README.md` | Landing page: how to read an entry, evidence labels and counts, the limits of the digest, the subject table, a phase link and identifier ranges by family |
| `docs/digest/phases.md`, `phases-2.md`, … | Every record of `docs/data/phases.toml` in order, with its headline and the results whose first proof it holds (identifier, title, evidence, summary) |
| `docs/digest/subjects/<group>.md`, `<group>-2.md`, … | One compact card per result of a subject group. The group's `leading` results come first, then the rest in identifier order. Each card gives the summary, evidence, phase, a link to the full entry, proof links and benchmark links |
| `docs/digest/id/<fam>-<lo>-<hi>.md` | Full entries for 25 consecutive identifiers: summary, evidence, subject, phase, paper, the statement verbatim, scope, Lean links at their line numbers, fully qualified names, proofs, computations, external inputs, the *Provisional* mark, benchmarks, typed relations in both directions, and a link back to `docs/results.md#<id>` |

**Stable links.** The anchor of every entry is the lower-case identifier, as in `docs/results.md`. So the deep link `docs/results.md#ls-45` has the short alternative `docs/digest/id/ls-26-50.md#ls-45`. Which page holds an identifier depends only on the identifier (`reader_digest.id_page`; `ID_BIN = 25` is permanent). A 25-identifier block that outgrows the budget continues in `<page>-2.md`, and the subject cards link to the part that actually holds the entry. Part numbers of subject and phase pages can shift as content grows, but their first parts are stable entry points. Phase anchors are the phase keys (`#phase-85`).

**Size.** Every page must stay at or under 200 KiB (`PART_BUDGET = 204800` bytes of UTF-8). Pages are split greedily by whole entries. Each part gets previous, next and numbered part links at the top and bottom, plus the digest navigation line.

## Interface for portal.py (coordinator integration)

`reader_digest` does not import `portal`; `portal` imports it. Its public functions:

```python
reader_digest.build_digest(results, groups, phases, *, resolve=None, provisional=None, paper_of=None,
                           benchmarks=(), budget=PART_BUDGET) -> dict[str, str]   # path -> page text
reader_digest.check_digest(files, results, groups, phases, *, root=ROOT, strict=False,
                           budget=PART_BUDGET, on_disk=False) -> list[str]        # error messages
reader_digest.validate_blurb(text, title=None) -> list[str]                       # mechanical contract
reader_digest.validate_records(results, groups, phases, *, strict=False) -> (errors, ids_without_blurb)
reader_digest.remove_stale(files, root) -> list[str]   # deletes orphaned generated parts only
reader_digest.benchmark_records(c_data, f_data) -> list[dict]
reader_digest.id_page(rid) -> str ; reader_digest.DIGEST_DIR == "docs/digest"
```

`build_digest` is a pure function. The same inputs give byte-identical output whatever the order of the records or groups, and it never raises on content problems. `check_digest` then reports:

- record errors: malformed or duplicate identifiers, an unknown status or group, an empty title, statement or scope, blurb contract violations, a missing blurb when `strict`, and a result listed under no phase, under several phases or with an unknown identifier;
- page errors: exact coverage (each registered identifier exactly once in the id, subject and phase views, nothing unregistered), the expected id page, the byte budget, the generated-file note, duplicate anchors and carriage returns;
- every local link and anchor: generated targets are checked against the generated text, and other targets against the checkout, including Markdown heading slugs, explicit `<a id>` anchors and `#L` line anchors past the end of a file. Links that leave the repository and missing generated pages are also reported;
- with `on_disk=True`: drift between the generated text and the checkout, and orphaned generated parts left on disk.

The exact `scripts/portal.py` patch that was tested is preserved in [the original integration patch](https://github.com/eldernos/MathematicsResearch/blob/c8366e5d3da18e8beb0de2f51feaea863bf16e77/notes/phase86/Reader/Digest/portal-integration.patch) (`git apply --check` passes at the base). It does five things:

1. `import reader_digest` beside `lean_units`;
2. in `derived()`: `files.update(build_digest_pages(results, papers, manifest, sources, groups, phases))`. The new helper passes `resolve(name, manifest)`, `provisional_text(r, sources)`, `paper_of(rid, papers)` and `benchmark_records(*load_benchmarks())`;
3. in `cmd_build`: `reader_digest.remove_stale(files, ROOT)` before writing, so that a page that has shrunk leaves no orphan part;
4. in `cmd_check`: `errors.extend(reader_digest.check_digest(<docs/digest files>, registered, load_groups(), load_phases(), root=ROOT, strict=args.strict_blurbs, on_disk=True))` and a new flag `--strict-blurbs`;
5. in `check_registry`: `reader_digest.validate_blurb(r["blurb"], r["title"])` for every record that has the field.

`docs/registry/SCHEMA.md` still needs a `blurb` row (G1, outside this lane's paths): *optional during backfill, then required; plain text, at most 280 Unicode code points after NFC, one or two sentences, no TeX, Markdown, HTML or project codes*. Once the backfill is complete, switch on `--strict-blurbs` in `scripts/verify.sh` or make `strict=True` the default.

## Commands

```sh
python3 -B -m unittest scripts/test_reader_digest.py          # 38 deterministic tests
python3 scripts/reader_digest.py check                        # live registry, in memory
python3 scripts/reader_digest.py check --overlay BLURBS.toml --strict
python3 scripts/reader_digest.py build --out /tmp/digest-preview [--overlay BLURBS.toml]   # refuses paths in the repo
python3 scripts/portal.py build && python3 scripts/portal.py check [--strict-blurbs]      # after integration
```

An overlay is a TOML file with a `[blurbs]` table mapping identifiers to strings, for example `"LS-45" = "…"`. It is applied to copies of the records. An unregistered identifier in it is rejected.

## The blurb contract: what is checked mechanically

`validate_blurb` enforces the mechanical part of G2:

- the text is a string in NFC form with no outer whitespace, no line break, tab or invisible control character;
- it has between 40 and 280 code points;
- it ends with terminal punctuation, not an ellipsis;
- it has at most two sentences (counted heuristically; *e.g.*, *i.e.*, *cf.*, *resp.* and decimals are ignored);
- it contains no `$` or backslash and no Markdown or HTML markup;
- it contains no project code such as `LS-40`, `BA-337` or `BC-09`;
- it does not credit a model or agent with solving or proving something;
- it does not merely repeat the title.

The generator also escapes every Markdown-active character (`\ ` `` ` `` `* _ [ ] < > | ~ $ &`, and `#`, `-`, `+` or `1.` at the start of a line). A blurb therefore renders literally whatever it contains. Fidelity to the statement and scope, claim strength, conditions stated in words and clarity are **not** mechanically checkable. They remain the specialist and first-reader reviews and the coverage ledger of G2.

## Evidence (at the base, before any blurb exists)

| Check | Result |
| --- | --- |
| `python3 -B -m unittest scripts/test_reader_digest.py` at `1c99c74b` | 38 tests OK on Windows (Python 3.14, markdown-it-py 4.0) and on Hail (Python 3.14.4, markdown-it-py 3.0) |
| Live check, no blurbs | 860 results, all pending; 66 pages; largest `docs/digest/phases.md` 195,695 bytes; 3.65 MB in total; 0 errors |
| Live check, a 279-character blurb full of escapable characters on every record (test overlay) | 67 pages (the phase index splits into 3 parts); largest 198,119 bytes; 0 errors; second generation byte-identical |
| Scratch export of the base with the patch applied: `portal.py build`, `portal.py check --skip-figures` | `Portal verified: 860 registered results, 665 Markdown files`. The portal's own link, anchor and identifier-mention checks pass on the digest |
| The same, after an orphan `subjects/denominators-2.md` was added | `check` reports it as a stale generated page; `build` removes it |
| The same, with `blurb = …` inserted into every record of the scratch copy's registry (simulating the backfill) | `portal.py check --strict-blurbs` and `reader_digest.py check --strict --on-disk` pass: 860 of 860 with a blurb, 67 pages, largest 195,392 bytes |
| Hail, a full-history clone at `1c99c74b` with the patch applied and committed locally (never pushed) | `portal.py build` writes the 66 digest pages and `scripts/README.md`; a second build writes nothing; `portal.py check` (figures included) prints `Portal verified: 860 registered results, 665 Markdown files`; `--strict-blurbs` reports 860 missing blurbs, as expected before backfill |
| Cross-platform stability | The 66 pages built on Windows and on Hail are byte-identical (per-file SHA-256 lists agree) |
| Hail, `python3 -B -m unittest discover -s scripts -p "test_*.py"` at `1c99c74b` | 1,089 tests, 5 skipped, 2 errors: `test_proof_index` (setUpClass) and `test_proof_lineage.test_chronology`, both `notes source set differs from pin`. At the base `17e08383` both pass. The errors come only from this new note under `notes/`; refreshing the proof-index lock at closing step 7 clears them |

The scratch export was never committed, and the registry of this branch is unchanged (the live tests hash `docs/registry`, `docs/results.md` and `docs/data` before and after).

## Controls

The synthetic suite builds nine records covering all six statuses, including withdrawn and pending, a missing blurb, a TeX `math` fence, π, superscripts, a 30-digit quantity, accented and typographic-quote titles, a `|` in a group title, relative links inside a statement, links inside code spans, external links, provisional inputs, benchmarks and every typed relation. It then breaks the output on purpose:

- an identifier missing, duplicated or unregistered in a view;
- a mistaken status or an unknown group (these go to an *unassigned* subject page, which is reported);
- a result in several phases or in none, or a phase naming an unknown identifier;
- a blurb that is overlong (281 code points) or violates any contract rule above;
- links to a missing anchor, a missing file, a missing generated page, a line past the end of a file, or outside the repository (and code-span, external and valid same-page links that must *not* be reported);
- a page over budget, a missing generated note, a single oversized entry;
- stale and edited pages on disk, and a hand-written page that `remove_stale` must not delete.

A budget of 9,000 bytes forces continuation parts in all three views. The suite checks that cards then link to the part holding the entry, and that generation is stable. Consistency tests pin the digest's copies of `FAMILIES`, `ID_RE`, the evidence labels and the GitHub slug rule to `portal.py`.

The two bugs the controls found during development are fixed. Relative links in registry statements are written for `docs/results.md`, and they are now rebased to each page (`rebase_links`). Range titles such as "AC-01 to AC-25" named unregistered identifiers and failed `check_id_mentions`; they now read "AC 01–25".

## Examples

A card on `docs/digest/subjects/logarithm-selections.md` at the base (blurb not yet written):

```markdown
<a id="ls-12"></a>

### LS-12 · One sparse subsum for a countable list of translations

*Plain-language summary not yet written; the statement below is authoritative.*

**Kernel-verified** · [Phase 75](../phases-2.md#phase-75) · [statement, scope and proofs](../id/ls-01-25.md#ls-12) · proof: [phase75/Results.md](../../../notes/phase75/Results.md) · benchmark: [BF-06 Localized logarithms and polylogarithms](../../benchmarks/progress.md#arithmetic-families-bf-01-)
```

The full entry of LS-45 is at `docs/digest/id/ls-26-50.md#ls-45`. It includes the statement verbatim, *Scope*, the five Lean declarations linked to their lines, *Proof* (`notes/phase85/Formal/README.md`), *Improves* LS-40, *Formalizes* LS-29 and the link back to the full registry.

## Limitations

- Rendering was checked locally with markdown-it-py (CommonMark plus tables): tables, `math` fences, escaped blurbs and explicit anchors. It was **not** checked with GitHub's own renderer or MathJax. Before publication, run `python3 scripts/github_render.py OUTDIR docs/digest/README.md docs/digest/id/ls-26-50.md …`; it needs authenticated `gh`, network access and Chrome, so it is left to the coordinator. Statements are copied verbatim from the registry, as in `docs/results.md`, so a statement that breaks there breaks here too.
- GitHub serves explicit anchors as `user-content-<id>` and resolves `#<id>` with its page script, the same mechanism `docs/results.md` already relies on.
- Sentence counting and the model-claim filter are heuristics. They catch the common failures; a reviewer has the last word.
- Proof and Lean links are relative, so they follow whatever ref is browsed. Pinned commit links for papers belong to the G3 reader bundle and the reviewer map, not to these pages.
- The site mirror, the review overview, the local reader bundle and the G1/G2 backfill are other parts of lane G and are not done here.
- This note is a new `notes/**/*.md` file, so `scripts/refresh_proof_sources.py` will report it as unlisted until the coordinator refreshes the proof-index lock at the phase's closing step 7.
