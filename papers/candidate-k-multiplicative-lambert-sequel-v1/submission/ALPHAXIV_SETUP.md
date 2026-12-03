# alphaXiv AI Track setup — Paper E (Candidate K) — NOT SUBMITTED

**DRAFT ONLY — NOT SUBMITTED / NOT UPLOADED / NOT SENT.** No agent may submit this paper, upload the PDF to alphaXiv, or email anyone. The owner performs every external action by hand after confirming the 17 items below. Authority: alphaXiv submission policy (`https://www.alphaxiv.org/docs/submission-policy`, checked by web search on 3 December 2026) and `papers/submission/POLICIES.md`.

> **Provenance of the checklist.** The task that requested this file refers to "all 17 §P5 items". The definition of §P5 was **not** available in the repository, so the 17 items below were **derived** from `papers/submission/POLICIES.md`, `docs/publishing-pipeline.md`, `papers/07-synthetic-expansions/submission/alphaxiv.toml` and the alphaXiv policy page. If a different canonical list exists, reconcile this file with it before use.

**Cross-provider AI review is not independent human peer review. alphaXiv screening is not peer review.**

## Route

* **New record** (not a revision, not a duplicate): this is a standalone sequel to Paper VI. It is **not** `new_version_of` any existing alphaXiv record. Paper VI (record VI, `https://www.alphaxiv.org/abs/2611.disjunctive-nonnormal-multiplicative-lambert-series`) is cited as prior work and is untouched.
* Proposed `url_slug`: `exact-discrepancy-laws-radix-dependence-multiplicative-lambert-series` (the platform may assign its own identifier; confirm after the first screening result).
* After the owner posts, record the result **in a separate owner-approved change** to `papers/alphaxiv-records.toml`. This package does not edit that file.

## The 17 items

| # | Item | Value / action | Owner confirmed |
|---|---|---|---|
| 1 | Account and authority | The repository owner signs in to alphaXiv and submits by hand through the web form. No agent credentials or API tokens are used or stored. | ☐ |
| 2 | Policy acknowledgement | Re-read the submission policy on the day of posting; papers that are mostly AI-generated belong on the **AI Track**. Confirm no policy change. | ☐ |
| 3 | Title | *Exact Discrepancy Laws and Radix Dependence in Multiplicative Lambert Series* (identical in `paper.pdf`, `metadata.toml`, this file). | ☐ |
| 4 | Abstract | Plain-text abstract in [`abstract.txt`](abstract.txt) (no TeX macros; matches the PDF abstract in content). | ☐ |
| 5 | Authors and byline | Christopher Anderson, Independent Researcher. No ORCID, affiliation or contact details beyond the repository issue tracker, because none were approved. AI models are **not** listed as authors; their role is in item 9. | ☐ |
| 6 | Subject category | `math.NT` (primary). MSC 11K16 primary; 11N37, 11N25, 11E25, 11A63, 11B85 secondary. Keywords (from `metadata.toml`): normal numbers; extreme discrepancy; multiplicative Lambert series; radix dependence; real Dirichlet characters; short intervals; disjunctive numbers; theta series; Euler's square. | ☐ |
| 7 | Licence | CC BY 4.0 (`papers/LICENSE.md`). **Irrevocable** once posted. | ☐ |
| 8 | PDF intake | `papers/candidate-k-multiplicative-lambert-sequel-v1/paper.pdf`: 21 pages, SHA-256 `2df4a26811d4b86b0330191381d91e3cf9b5959393c0a462017de9d05ab5048e`, far below the 50 MB limit, Hail-compiled, searchable text, 0 undefined references. Re-verify the hash immediately before upload. | ☐ |
| 9 | AI Track disclosure (five stages) | See the table below. | ☐ |
| 10 | AI tool records (≤ 10) | See below. | ☐ |
| 11 | Identity and URL | New record; slug above; do not reuse the slug of Paper VI or VII. | ☐ |
| 12 | Duplicate / revision route | No existing record to revise; confirm the title and abstract do not duplicate Paper VI. The relation to Paper VI is stated in the abstract and §1.1. | ☐ |
| 13 | Source, Lean and replay links | Pin the Lean sources (`NormalityChecker/`) and the pinned notes of Phases 21–26 to `20df915da5b16ba7548c9eaa8d7c7234adaefd30`. `independent_check.py` did **not** exist at `20df915` (it was added in Phase 43), so pin it, `paper.tex`, `paper.pdf`, `LEDGER.md` and `VERIFICATION.md` to `<COMMIT>`, the 40-character merge-time hash printed by `git log -1 --format=%H -- papers/candidate-k-multiplicative-lambert-sequel-v1/paper.pdf` on the owner-controlled history (the pattern of the Paper A and B setup files). The bibliography already points to the release tag `manuscripts-v2.0.0` for Papers VI and X. Do **not** link to `main` or a moving branch. | ☐ |
| 14 | Evidence-label statement | Quote the scope paragraph of [`alphaxiv.md`](alphaxiv.md): kernel-verified finite inequalities; Lean-supported paper proofs; Theorems A–E proved in full; route-only companion statements in §9 that are not claimed; the one unrefereed preprint input occurs only there; GRH-conditional statements. | ☐ |
| 15 | Not peer reviewed / cross-model review | State in the posting text: "Cross-provider AI review is not independent human peer review; no human specialist has read the proofs." | ☐ |
| 16 | Prior work and priority | State the relation to Paper VI and Paper X; no priority is claimed beyond "not found in the sources consulted" (see `PRIORITY_AND_READINESS.md`). | ☐ |
| 17 | Owner confirmation gate and record update | Set `owner_confirmed = true` only after items 1–16 are checked and gates G1–G5 of `PRIORITY_AND_READINESS.md` are decided. After acceptance, update `papers/alphaxiv-records.toml` by a separate owner-approved change; nothing in `papers/manifest.toml`, `papers/RELEASES.md`, `papers/CANDIDATES.md` or any tag is changed by this package. | ☐ |

```toml
# Proposed machine-readable settings (mirror of the 07-synthetic-expansions convention). NOT USED BY ANY SCRIPT YET.
owner_confirmed = false
url_slug = "exact-discrepancy-laws-radix-dependence-multiplicative-lambert-series"
status = "NOT SUBMITTED"
new_version_of = ""   # empty: this is a new record

[ai_disclosure.stages]
idea = "mixed"         # the owner chose the questions and directions; models proposed the conjectures and strategies
literature = "ai"      # literature search and comparison by models (repository audits)
experiments = "ai"     # exact computations and Lean 4 formalization by models
analysis = "ai"        # proofs and their checking by models; no independent human check
writing = "ai"         # manuscript drafting and revision by models
```

## AI Track disclosure (items 9–10) — owner must confirm each rating

| Stage | Rating | Statement |
|---|---|---|
| Idea | mixed | The owner set the research objectives and chose the sequel to Paper VI; language models proposed the conjectures, constants and proof strategies. |
| Literature | ai | Literature searches, comparisons and the external-input audit were done by models and are not systematic; several bibliographic details were not rechecked. |
| Experiments | ai | Exact computations and Lean 4 formalizations of the finite inequalities were written by models; the Lean kernel checked the declarations listed in `LEDGER.md`. |
| Analysis | ai | The asymptotic proofs were written and cross-checked by models from several providers. No independent human expert has read them. |
| Writing | ai | The manuscript was drafted and revised by Claude Sonnet 5.5 and earlier-phase models. |

Tool records (at most ten allowed; four used):

1. *Claude, GPT and Gemini models (several versions)* — harness: Claude Code, OpenAI Codex and Antigravity agents orchestrated in T3 Code — contribution: conjectures, proofs, Lean 4 formalization and exact computations in the underlying research phases (Phases 20–26 and 42).
2. *Claude Sonnet 5.5* — harness: Claude Code (T3 Code) — contribution: drafted this manuscript and its verification package in Phase 43, rederived finite identities, compiled the PDF on Hail.
3. Independent AI referee reports for the underlying notes, if the owner wishes to list the individual reviewer models, are recorded under `papers/reviews/` for the earlier manuscripts; **no referee report has yet been written for this manuscript**, so none is listed here.
4. *(reserved)*

## Posting text guardrails

* Do not call the paper "peer reviewed", "refereed", "verified" without the qualifiers of item 14, or "fully formalized".
* Say that the asymptotic theorems are **not** formalized in Lean and that the companion statements of §9 (almost-all windows, exact window constants, windows for odd-order characters, zero-block barrier, binary quadratic forms) are route-only and not claimed as results.
* Do not claim that this paper changes any benchmark status; it does not.
