# alphaXiv AI Track setup — Paper VII v2.0 — NEW VERSION of record VII — NOT SUBMITTED

**DRAFT ONLY — NOT SUBMITTED / NOT UPLOADED / NOT SENT.** No agent may submit this paper, upload the PDF to alphaXiv, or email anyone. The owner performs every external action by hand after confirming the 17 items below. Authority: alphaXiv submission policy (`https://www.alphaxiv.org/docs/submission-policy`), `papers/submission/POLICIES.md`, `docs/publishing-pipeline.md`.

> **Provenance of the checklist.** Derived from `papers/submission/POLICIES.md`, `docs/publishing-pipeline.md`, `papers/07-synthetic-expansions/submission/alphaxiv.toml`, and the alphaXiv AI Track submission policy. Reconcile with the live form on the day of posting.

**Cross-provider AI review is not independent human peer review. alphaXiv screening is not peer review.**

## Route: NEW VERSION of the existing record VII (never a duplicate)

* Existing record (`papers/alphaxiv-records.toml`, `id = "VII"`): `https://www.alphaxiv.org/abs/2611.synthetic-arithmetic-expansions-prescribed-discrepancy`, version 1.0, directory `07-synthetic-expansions`, posted 2026-11-26 by web form.
* This package is version **2.0**, directory `07-synthetic-expansions-v2`. It is posted with `new_version_of = <the record above>`, keeping one alphaXiv record per manuscript and its URL. Do **not** create a second record and do **not** change the title.
* After the owner posts, record `versions += { version = "2.0", release = "<tag chosen by the owner>", dir = "07-synthetic-expansions-v2", published = "<date>", route = "<web form or pipeline>" }` in `papers/alphaxiv-records.toml` by a separate owner-approved change. This package does not edit `papers/alphaxiv-records.toml`, `papers/manifest.toml`, `papers/SHA256SUMS`, `docs/registry/*`, or any tag.
* Because v2.0 is unreleased (no release tag yet), the links in item 13 must be pinned to the commit chosen by the owner, not to `main`.

## The 17 items

| # | Item | Value / action | Owner confirmed |
|---|---|---|---|
| 1 | Account and authority | The repository owner signs in to alphaXiv and submits by hand. No agent credentials or tokens are used or stored. | ☐ |
| 2 | Policy acknowledgement | Re-read the submission policy on the day of posting; mostly AI-generated work belongs on the **AI Track**. | ☐ |
| 3 | Title | *Synthetic Arithmetic Expansions and Prescribed Discrepancy* (unchanged from v1.0). | ☐ |
| 4 | Abstract | [`abstract.txt`](abstract.txt) (247 words, ≤ 250; plain text matching the PDF abstract). | ☐ |
| 5 | Authors and byline | Christopher Anderson, Independent Researcher. Byline on p. 1 displays `Version 2.0 (preprint draft) · 12 December 2026 · candidate draft, not yet released` (does not display `manuscripts-v2.0.0`). AI models are not listed as authors. | ☐ |
| 6 | Subject category | `math.NT` (primary), `math.DS` (cross-list, as for v1.0). MSC 11K16 primary; 11K38, 11L07, 11J81, 37A44, 11A63 secondary. | ☐ |
| 7 | Licence | Proposed CC BY 4.0 (pending explicit owner decision; **irrevocable** once posted; note PDF p. 1 currently reads `Release licence pending owner decision.`). | ☐ |
| 8 | PDF intake | `papers/07-synthetic-expansions-v2/paper.pdf`: **49 pages**, 803,632 bytes, SHA-256 `45d474c5f7f0d985970f4197b4732a9ceccb07394786291ee89de9457971ab91`, ≪ 50 MB, deterministically double-built on Hail (12 December 2026, `SOURCE_DATE_EPOCH=1795547923`). Re-verify hash immediately before upload. | ☐ |
| 9 | AI Track disclosure (five stages) | Table below. | ☐ |
| 10 | AI tool records (≤ 10) | Below. | ☐ |
| 11 | Identity and URL | `new_version_of` the record URL above; same slug and title. | ☐ |
| 12 | Duplicate / revision route | Revision of record VII, **not** a new record. Confirm alphaXiv shows v1.0 as parent. Paste version note from [`alphaxiv.md`](alphaxiv.md). | ☐ |
| 13 | Source, Lean and replay links | Pin to owner-chosen commit. Lean pins: `e4809cf561573aef588e6ffc491a35cdb79fd9ec`, `c2c9da683666b3b9368e5d4b5cb858caccf528f5`, `347ec3fe631a3e7ab2ae25d53508a3a4c9ea9fa8`. Scripts: `scripts/phase19_grids.py`, `phase20_normality.py`, `phase22_short_orbits.py`, `phase22_nonlinear_boundary.py`, `phase23_nonlinear_short_orbits.py`. | ☐ |
| 14 | Evidence-label statement | Quote the seven-label verification scope from `alphaxiv.md`: Kernel-verified finite cores; Lean-supported paper proofs; Paper proofs for analysis/rates; Finite certificate for Proposition 7.17; External inputs (Titchmarsh 5.13, DEKKM Thm 1, Selberg–Delange, etc.); Conditional Proposition 9.18; Open Questions 10.1–10.4. | ☐ |
| 15 | Not peer reviewed / cross-model review | State: "Cross-provider AI review is not independent human peer review; no human specialist has read the proofs (gate G3 is Open, unscheduled)." | ☐ |
| 16 | Prior work, split and priority | State the relation to v1.0 (no v1.0 claim retracted; `lem:freeze` unaffected) and to companion Paper XII (all-prime polynomial normality and irrationality exponents moved there). No priority claim beyond "not found in the sources consulted". | ☐ |
| 17 | Owner confirmation gate and record update | `owner_confirmed = true` only after items 1–16 and gates G3–G5 of `PRIORITY_AND_READINESS.md` are decided by Chris (including Paper XII split stability and G3 outreach); then update `alphaxiv-records.toml` separately. | ☐ |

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
analysis = "ai"        # proofs and their checking by models; no independent human check (G3 Open, unscheduled)
writing = "ai"
```

## AI Track disclosure — owner must confirm each rating

| Stage | Rating | Statement |
|---|---|---|
| Idea | mixed | The owner chose the questions and directions; models proposed the conjectures and proof strategies. |
| Literature | ai | Comparisons, DOI/record verification and audits by models; not systematic; remaining primary-text gaps recorded in `LEDGER.md`. |
| Experiments | ai | Exact computations and Lean 4 formalization by models; the Lean kernel checked the pinned declarations listed in `VERIFICATION.md` (all 31 pinned link occurrences / 29 distinct source targets verified against Git). |
| Analysis | ai | Proofs written and audited by models from several providers; no independent human expert has read them (G3 Open, unscheduled). |
| Writing | ai | Drafted and revised by Claude models (Phases 21–23, 43) and edited/audited in the 12 December 2026 publication pass. |

Tool records (≤ 10 allowed; five used):

1. *Claude, GPT and Gemini models (several versions)* — Claude Code, OpenAI Codex and Antigravity agents orchestrated in T3 Code — conjectures, proofs, Lean 4 formalization and exact computations in Phases 1–23.
2. *Claude Opus 5.5* — Claude Code (T3 Code) — drafted, restructured (Paper XII split) and revised the manuscript and proofs.
3. *GPT-6.2 Astra* and *Gemini 4 Neon/Argon* — OpenAI Codex and Antigravity (T3 Code) — cross-provider AI referee reports on v1.0, the 26 November pre-split v2.0 draft, and the Phase 22–23 source notes.
4. *Claude Sonnet 5.5* — Claude Code (T3 Code) — Phase 43 completion: initial Hail typesetting, Lean pin check, finite-check reruns, Crossref bibliographic data, initial package files.
5. *Antigravity (Google DeepMind)* — T3 Code — 12 December 2026 publication-pass mathematical audit and revision of §§7.5–7.9, Lemma 7.23, Theorem 7.24, Theorem D wording, bibliography/DOIs, Hail rebuild, and reviewer packet.

## Posting text guardrails

* Do not call v2.0 "peer reviewed", "refereed" or "fully formalized".
* State that v2.0 strengthens v1.0 without retracting any v1.0 statement (`CHANGES.md`), that gate G3 is **Open (unscheduled)**, and that all-prime polynomial normality and irrationality exponents live in companion Paper XII.
