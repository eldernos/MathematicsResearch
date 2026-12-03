# Phase 44 Wave I — Publication preparation and public glossary (W1-P-Publication-Glossary-Sonnet)

**Agent.** Claude Sonnet 5.5, Claude Code in T3 Code. **Branch.** `t3/phase-44-publication-glossary-reciprocal-fermat`, from `research/phase-44-arithmetic-balance` at `d4879e9`. **Date.** 3 December 2026. Track P2–P5 of Campaign XII.

**Cross-provider AI review is not independent human peer review.** Nothing below was reviewed by a human mathematician. No submission, upload, email or reviewer contact took place. `papers/manifest.toml`, `papers/alphaxiv-records.toml`, release tags, archived manuscripts `papers/[0-9][0-9]-*/` and `main` are untouched.

## 1. Deliverables

| Item | Result |
|---|---|
| P5 glossary | 75 → **85** entries (`docs/data/glossary.toml`, regenerated `docs/glossary.md`, `scripts/test_site.py`). `glossary-doc --check`, the site tests and a strict site build to a temporary directory (deleted) pass. |
| P2 candidate L | `papers/candidate-l-reciprocal-fermat-v1/`: 10-page PDF (SHA-256 `f7c7d65e84dd604b7d972274895e08a319c7524291510bf10458836c22cc2336`, 467,056 bytes), `independent_check.py` (11,334 assertions, standard library, no floats, passes on Hail and Windows), `VERIFICATION.md`, `README.md`, `metadata.toml`, `submission/abstract.txt`, `submission/ALPHAXIV_SETUP.md`. |
| P3 audit and reconciliation | Section 3 below; two setup sheets corrected and addended (`candidate-i-qseries-automata-v2`, `candidate-h-positive-partitions-v2`), one keyword gap filled (`candidate-k-multiplicative-lambert-sequel-v1`). The six existing PDFs are byte-identical to before. |
| P4 strategy | Sections 4 and 5. |

## 2. Glossary (P5)

Ten Phase 44 terms were added: `arithmetic-balance`, `normality-through-order-k`, `conditional-word-balance`, `order-extension-constraints`, `proof-accessibility-frontier`, `finite-family-arithmetic-decomposition`, `complement-involution`, `collective-carry-balance`, `verification-dependency-closure` and `increment-doubling-word`. Every definition opens with the established meaning (where one exists) and separates what this project adds, with `Project-specific` and `Established` marks that `scripts/test_site.py` checks on the page. The classes are `standard` for `normality-through-order-k`, `convention` for `complement-involution`, `workflow` for `verification-dependency-closure`, and project definitions for the rest.

**Deviation from the brief.** The slug `exact-normality-order` already existed, so it was kept and its definition was amended to separate the established order of normality from the project's exact-order convention, rather than adding a duplicate. The tenth new term is `increment-doubling-word`, so the count is still 85. `scripts/test_site.py` now pins 85 and the upper bound is 90.

**Stale mention outside the owned files.** `docs/survey.md` line 15 still says "The 75-entry glossary". It was not edited because the file is not in the owned set. The coordinator should change it to 85, or let the site regeneration step do it.

## 3. Audit of the alphaXiv packets against the 11 items of Section P3

Legend: ✓ present and consistent; ◐ present with a gap noted below; ✗ missing.

| Item | I v2 (A) | H v2 (B) | J (C) | A v2 (D) | K (E) | 07 v2 | L (new) |
|---|---|---|---|---|---|---|---|
| 1 PDF and SHA-256 | ✓ 16 p, `9d84ee5d2cfd…` | ✓ 16 p, `a6c398a7d0cb…` | ✓ 18 p, `271636448c15…` | ✓ 19 p, `56a68c74964f…` | ✓ 21 p, `2df4a26811d4…` | ✓ 48 p, `309dddb605ff…` | ✓ 10 p, `f7c7d65e84dd…` |
| 2 Pinned source and verification links | ◐ `<COMMIT>` | ◐ `<COMMIT>` | ✓ | ✓ | ◐ `<COMMIT>` for post-`20df915` files | ✓ | ◐ `<COMMIT>` for package files, `9a22456…` for notes and Lean |
| 3 Complete abstract | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 4 Author and affiliation | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 5 Subject categories (arXiv and MSC) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 6 Keywords | ✓ | ✓ | ✓ | ✓ | ✓ after this change (was ✗ in the sheet; present in `metadata.toml`) | ◐ only in `metadata.toml` | ✓ |
| 7 AI Track disclosure (five ratings and tool records) | ✓ after this change (was text only) | ✓ after this change | ✓ | ✓ | ✓ | ✓ | ✓ |
| 8 Proposed URL slug or existing revision URL | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ revision of record VII | ✓ |
| 9 Licence decision | ✓ after this change (CC BY-NC-SA 4.0 was missing from the options) | ✓ same | ✓ CC BY 4.0 | ✓ | ✓ | ✓ | ✓ |
| 10 Review and priority status | ✓ | ✓ | ✓ gates G1–G4 | ✓ | ✓ gates G1–G5 | ✓ | ✓ gates G1–G4 |
| 11 Manual submission instructions | ✓ section 14 | ✓ section 14 | ◐ describes the documented programmatic route and its refusal conditions, no click-by-click steps | ◐ same | ✓ | ✓ | ✓ |

All seven PDF hashes were recomputed from the committed bytes in this task and each equals the hash in its sheet. Page counts agree with the sheets.

### Corrections made to the existing sheets

1. **`candidate-i-qseries-automata-v2` and `candidate-h-positive-partitions-v2`, section 8.** Both said that alphaXiv "does not provide a structured five-part contribution form". That contradicts `papers/submission/POLICIES.md`, which says the documented publish operation takes `ai_disclosure` with five ratings and at most ten tool records. The sentence now says so, and says that it was corrected.
2. **Same files, section 11.** CC BY-NC-SA 4.0 was missing from the list of licence options in these two files and is now listed.
3. **Same files, new section 18.** A reconciliation addendum with the five-stage rating table (`ai` for literature, experiments, analysis and writing; `ai` or `mixed` for the idea, left to the owner), tool records, the instruction for filling the `<COMMIT>` pins, and the route (the manual form).
4. **`candidate-k-…`, item 6.** Added the keywords from `metadata.toml`.

The h-v2 and i-v2 working copies have CRLF line endings through `core.autocrlf`; the index holds LF, and the edits preserve each file's endings.

### Gaps left for the owner (not fixable by an agent)

* **`<COMMIT>` placeholders** in I v2, H v2, K and L. The correct value does not exist until the package is merged. After the merge, run `git log -1 --format=%H -- papers/<dir>/paper.pdf` for the PDF pin and `git rev-parse origin/main` for the other files. Never link to `main` or a branch.
* **Idea rating.** The proposals for the ideas differ by packet (`ai` for J, A v2 and L; `mixed` for K and 07 v2; `ai` or `mixed` for I v2 and H v2). The policy summary says owner direction alone does not establish mixed authorship. One rule for all papers should be chosen by the owner and applied everywhere; this is item 3 of Section 5 of `notes/phase43/publication-batch.md`.
* **Model versions in tool records.** The sheets give model families from the notes; the exact versions must be read from the development record.
* **07 v2 keywords.** The sheet does not list keywords; `metadata.toml` does. The sheet was left alone because the directory is a versioned release candidate for an existing record, and the gap does not affect correctness. Add the line if the owner wants it.
* **Candidates J and A v2 (Papers C and D)** describe the programmatic route in prose and have no click-by-click manual steps. The manual route in the sheets of I v2, H v2, K, L and 07 v2 is the one to use for any `candidate-*` directory; the two shorter sheets can be extended in the same style if the owner wants parity.

## 4. Permanent manuscript identifier and release strategy

The `candidate-*` directories are working names. A candidate becomes a public, permanent paper only through these steps, all by the owner, none by an agent:

1. **Choose the identifier.** Roman numerals I–X are used in `papers/manifest.toml` (IX and X included); `papers/CANDIDATES.md` already refers to XIV, XV and XVI for other candidates. The next free numeral for a candidate must be agreed with the coordinator, who holds that ledger. Identifiers are permanent and never reused. A revised manuscript keeps its numeral and gets a version label (`new_version_of`); it is not renumbered.
2. **Release directory.** Copy `papers/candidate-<name>/` to `papers/NN-<slug>/` (or `NN-<slug>-v2`), set `id` and `dir` in `metadata.toml`, add the entry to `papers/manifest.toml`, regenerate `SHA256SUMS`, run `python -B papers/check_release.py --require-all`, and tag the release. The archived directories and tags are never modified afterwards.
3. **Control reference.** Create `submission/alphaxiv.toml` from the proposed settings in the sheet with `owner_confirmed = false`. `scripts/alphaxiv_publish.py` reads `owner_confirmed` from the control ref `origin/main`, so the owner flips it to `true` in a commit that reaches that ref. The publishing agent must never set it. The script's safeguards (directory and identifier checks, the PDF hash check, the refusal when a record already exists, the duplicate check) must not be bypassed or patched; if one refuses, the cause is fixed instead.
4. **Manual route.** Until a candidate is a numbered release, `scripts/alphaxiv_publish.py` cannot process it, and the manual web-form route in the sheet applies. The owner enters the items, checks the extracted title, abstract and authors after upload, and keeps the screenshot or URL.
5. **Record.** After alphaXiv accepts the paper, the owner adds a `[[record]]` to `papers/alphaxiv-records.toml`, keyed by the permanent identifier, in a separate change, with the returned URL.
6. **Never.** Do not reuse a slug of a posted record, do not post a duplicate of a record when `new_version_of` applies, and do not describe an alphaXiv posting as peer review.

## 5. Assessment of the remaining candidates (P2)

The aim is to avoid proliferation. Each result is placed either in the existing queue, in a current release, or left in the repository.

| Candidate | Assessment (sources: `notes/phase43/p2-additional-manuscripts-sonnet.md`, `notes/phase43/publication-batch.md`) | Recommendation |
|---|---|---|
| **L, the reciprocal Fermat constant** (new, this task) | Short and self-contained, with a clear headline (the ones-frequency of R₂,₂ against its complement F) and finite certificates a reader can run. The coprime-quotient theorem is only outlined, and the priority question against Sude's announcement is open. | Keep as a separate short paper ranked after the primary batch, or fold it into one paper with Paper C if the owner prefers fewer papers (gate G4). Do not post before the priority check (gate G3). |
| **candidate-k (Paper E), multiplicative Lambert sequel** | 21 pages, a sequel to record VI that depends on VI's constants and on GRH-conditional statements. Setup sheet complete. Phase 43 classes it as an owner-decision paper. | Keep as one paper. Do not split it. |
| **07-synthetic-expansions-v2** | A revision of record VII, 48 pages. It must be posted as a new version of VII, never as a duplicate. | Treat as the update of VII only. Do not carve parts into new papers. |
| **Localized logs** (Paper II v2, `02-localized-normality-v2`) | Phase 43 judged it operationally the most ready paper (released PDF, complete packet, mostly kernel-verified) and weakest on priority, because public unrefereed notes by Mira, Mira Cult and Sude overlap its headline. It claims only the extension and the formal verification. | Already in the release queue. No new paper. Reread the overlap table before any posting decision. |
| **Euler G1** (Euler digit laws) | Phase 43: not yet draftable; the boundary with Candidate I v2 was fixed and G1 should wait until I v2 stabilizes. No directory exists. | Hold. Commission after I v2, as one paper, not several. |
| **Kempner–Mahler standalone** (`GF-278`, ternary order 1,000, two-clock binary) | Phase 43: viable standalone Category 3 candidate, medium priority, draft after I v2. No directory exists. | Hold. Commission after I v2, in parallel with G1 if the owner wants both. |
| **Stoneham** | Records I and VII v2 and Paper VIII cover it; the Paper I v3 revision proposed in Phase 43 is minor. | No new paper; `new_version_of` record I if the owner authorizes the v3. |

Phase 43's suggested order (all subject to the owner) is Paper II, then Paper I v3, then Candidate I v2, then G1 and Kempner–Mahler in parallel, then the Paper X sequel. Candidate L is new and was not ranked there; the table above places it after the primary batch.

These are recommendations from the writing agent from the repository notes, not decisions, and no human has checked them.

## 6. Verification record

| Check | Result |
|---|---|
| `python -B papers/candidate-l-reciprocal-fermat-v1/independent_check.py` | 11,334 assertions pass; also run on Hail from a temporary copy (deleted); also by the AST audit of its own source |
| `pdfinfo` on Hail from the committed bytes | 10 pages, letter, 467,056 bytes; SHA-256 equals the hash above |
| LaTeX build on Hail | 0 undefined references or citations, no BibTeX warnings, 0 overfull boxes; build directory deleted |
| `python -B scripts/site.py glossary-doc --check` | current, 85 entries |
| `python -B scripts/test_site.py` | pass, with the new Phase 44 test |
| Strict site build to a temporary directory | built, directory deleted |
| `PYTHONUTF8=1 python -B scripts/portal.py check --strict` | see the final report of this task |
| `python -B papers/check_release.py --require-all` | see the final report of this task |
| `git diff --check` | see the final report of this task |

No Lean build was run: no Lean statement changed in this task, so the theorem index was not regenerated, and the Lean claims in candidate L rest on the registry records `GF-297` and `GF-298` and on the module at the pinned commit.
