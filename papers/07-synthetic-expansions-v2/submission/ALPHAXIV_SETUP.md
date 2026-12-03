# alphaXiv AI Track setup — Paper VII v2.0 — NEW VERSION of record VII — NOT SUBMITTED

**DRAFT ONLY — NOT SUBMITTED / NOT UPLOADED / NOT SENT.** No agent may submit this paper, upload the PDF to alphaXiv, or email anyone. The owner performs every external action by hand after confirming the 17 items below. Authority: alphaXiv submission policy (`https://www.alphaxiv.org/docs/submission-policy`, checked by web search on 3 December 2026), `papers/submission/POLICIES.md`, `docs/publishing-pipeline.md`.

> **Provenance of the checklist.** The task that requested this file refers to "all 17 §P5 items". The definition of §P5 was **not** available in the repository, so the 17 items below were **derived** from `papers/submission/POLICIES.md`, `docs/publishing-pipeline.md`, `papers/07-synthetic-expansions/submission/alphaxiv.toml` and the alphaXiv policy page. Reconcile with the canonical list if one exists.

**Cross-provider AI review is not independent human peer review. alphaXiv screening is not peer review.**

## Route: NEW VERSION of the existing record VII (never a duplicate)

* Existing record (`papers/alphaxiv-records.toml`, `id = "VII"`): `https://www.alphaxiv.org/abs/2611.synthetic-arithmetic-expansions-prescribed-discrepancy`, version 1.0, directory `07-synthetic-expansions`, posted 2026-11-26 by web form.
* This package is version **2.0**, directory `07-synthetic-expansions-v2`. It is posted with `new_version_of = <the record above>`, which keeps one alphaXiv record per manuscript and its URL. Do **not** create a second record and do **not** change the title.
* After the owner posts, record `versions += { version = "2.0", release = "<tag chosen by the owner>", dir = "07-synthetic-expansions-v2", published = "<date>", route = "<web form or pipeline>" }` in `papers/alphaxiv-records.toml` by a separate owner-approved change. This package does not edit that file, `papers/manifest.toml`, `papers/RELEASES.md` or any tag.
* Because v2.0 is unreleased (no release tag yet), the links in item 13 must be pinned to the commit that the owner records, not to `main`.

## The 17 items

| # | Item | Value / action | Owner confirmed |
|---|---|---|---|
| 1 | Account and authority | The repository owner signs in to alphaXiv and submits by hand. No agent credentials or tokens are used or stored. | ☐ |
| 2 | Policy acknowledgement | Re-read the submission policy on the day of posting; mostly AI-generated work belongs on the **AI Track**. | ☐ |
| 3 | Title | *Synthetic Arithmetic Expansions and Prescribed Discrepancy* (unchanged from v1.0). | ☐ |
| 4 | Abstract | [`abstract.txt`](abstract.txt) (plain text; matches the PDF abstract). | ☐ |
| 5 | Authors and byline | Christopher Anderson, Independent Researcher. No ORCID or contact details beyond the repository issue tracker. AI models are not listed as authors. | ☐ |
| 6 | Subject category | `math.NT` (primary), `math.DS` (cross-list, as for v1.0). MSC 11K16 primary; 11K38, 11L07, 11J81, 37A44, 11A63 secondary. | ☐ |
| 7 | Licence | CC BY 4.0. **Irrevocable** once posted. | ☐ |
| 8 | PDF intake | `papers/07-synthetic-expansions-v2/paper.pdf`: 48 pages, SHA-256 `309dddb605ff766a941a75f7fc5b9061ea4971e3405737467512c21077684f4f`, ≪ 50 MB, Hail-compiled. Re-verify the hash immediately before upload. | ☐ |
| 9 | AI Track disclosure (five stages) | Table below. | ☐ |
| 10 | AI tool records (≤ 10) | Below. | ☐ |
| 11 | Identity and URL | `new_version_of` the record URL above; same slug and title. | ☐ |
| 12 | Duplicate / revision route | Revision of record VII, **not** a new record. Confirm that alphaXiv shows v1.0 as the parent. State in the version note what changed (see [`alphaxiv.md`](alphaxiv.md)). | ☐ |
| 13 | Source, Lean and replay links | Pin to the owner-chosen commit. Lean pins: `e4809cf561573aef588e6ffc491a35cdb79fd9ec`, `c2c9da683666b3b9368e5d4b5cb858caccf528f5`, `347ec3fe631a3e7ab2ae25d53508a3a4c9ea9fa8`. Scripts: `scripts/phase19_grids.py`, `phase20_normality.py`, `phase22_short_orbits.py`, `phase22_nonlinear_boundary.py`, `phase23_nonlinear_short_orbits.py`. | ☐ |
| 14 | Evidence-label statement | Quote the scope paragraph of `alphaxiv.md`: kernel-verified finite cores; analytic theorems are written proofs; one external theorem (DEKKM) used as a black box; one conditional statement. | ☐ |
| 15 | Not peer reviewed / cross-model review | State: "Cross-provider AI review is not independent human peer review; no human specialist has read the proofs." | ☐ |
| 16 | Prior work, split and priority | State the relation to v1.0 and to the companion Paper XII (all-prime polynomial normality and irrationality exponents moved there). No priority claim beyond "not found in the sources consulted". | ☐ |
| 17 | Owner confirmation gate and record update | `owner_confirmed = true` only after items 1–16 and gates G3–G5 of `PRIORITY_AND_READINESS.md` are decided; then the separate record-keeping change above. | ☐ |

```toml
# Proposed machine-readable settings (mirror of papers/07-synthetic-expansions/submission/alphaxiv.toml). NOT USED BY ANY SCRIPT YET.
owner_confirmed = false
status = "NOT SUBMITTED"
url_slug = "synthetic-arithmetic-expansions-prescribed-discrepancy"
new_version_of = "https://www.alphaxiv.org/abs/2611.synthetic-arithmetic-expansions-prescribed-discrepancy"

[ai_disclosure.stages]
idea = "mixed"         # the owner chose the questions and directions; models proposed the conjectures
literature = "ai"
experiments = "ai"     # exact computations and Lean 4 formalization by models
analysis = "ai"        # proofs and their checking by models; no independent human check
writing = "ai"
```

## AI Track disclosure — owner must confirm each rating

| Stage | Rating | Statement |
|---|---|---|
| Idea | mixed | The owner chose the questions and directions; models proposed the conjectures and proof strategies. |
| Literature | ai | Comparisons and audits by models; not systematic; several primary-source checks are open (LEDGER). |
| Experiments | ai | Exact computations and Lean 4 formalization by models; the Lean kernel checked the pinned finite cores. |
| Analysis | ai | Proofs written and cross-checked by models from several providers; no independent human expert has read them. |
| Writing | ai | Drafted and revised by Claude models; completion and typesetting in Phase 43 by Claude Sonnet 5.5. |

Tool records (≤ 10 allowed; four used):

1. *Claude, GPT and Gemini models (several versions)* — Claude Code, OpenAI Codex and Antigravity agents orchestrated in T3 Code — conjectures, proofs, Lean 4 formalization and exact computations in Phases 1–23.
2. *Claude Opus 5.5* — Claude Code (T3 Code) — drafted, restructured (split of manuscript XII) and revised the manuscript and proofs.
3. *GPT-6.2 Astra* and *Gemini 4 Argon* — OpenAI Codex and Antigravity (T3 Code) — independent AI referee reports on version 1.0 and on the source notes (as recorded for v1.0; **no referee report on the assembled v2.0 manuscript exists**).
4. *Claude Sonnet 5.5* — Claude Code (T3 Code) — Phase 43 completion: Hail typesetting, Lean pin check, finite-check reruns, Crossref bibliographic data, package files.

## Posting text guardrails

* Do not call v2.0 "peer reviewed", "refereed" or "fully formalized".
* Say that v2.0 changes the statements of v1.0 (see `CHANGES.md`): Theorem D upgraded, new Theorem F items, irrationality results; and that part of the previous draft moved to Paper XII.
