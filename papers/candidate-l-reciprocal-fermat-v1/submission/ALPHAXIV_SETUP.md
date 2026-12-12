# alphaXiv AI Track setup — Candidate L (reciprocal Fermat constant) — NOT SUBMITTED

**DRAFT ONLY — NOT SUBMITTED / NOT UPLOADED / NOT SENT.** No agent may submit this paper, upload the PDF to alphaXiv, or email anyone. The owner performs every external action by hand after confirming the 17 items below. Authority: [`papers/submission/POLICIES.md`](../../submission/POLICIES.md), [`docs/publishing-pipeline.md`](../../../docs/publishing-pipeline.md) and the alphaXiv submission policy, which the owner re-reads on the day of posting.

> **Provenance of the checklist.** The list of 17 items is this package's own definition, the same as in the Candidate K sheet, derived from the policy summaries above. The wording of the alphaXiv form itself was not seen by the writing agent. If a different canonical list exists, reconcile this file with it before use.

**Cross-provider AI review is not independent human peer review. alphaXiv screening is not peer review.**

## Route

* **New record**, first version. No earlier alphaXiv record covers this manuscript, and `new_version_of` is empty.
* `scripts/alphaxiv_publish.py` does **not** accept a `candidate-*` directory, so the **manual web-form route** is the route; no safeguard of the script is bypassed. If the owner later wants the scripted route, the candidate first becomes a numbered release (see `notes/phase44/w1-publication-glossary-sonnet.md`).
* Proposed `url_slug`: `reciprocal-fermat-constant-increment-doubling-words` (49 characters). The platform may assign its own identifier.
* After the owner posts, the result is recorded **in a separate owner-approved change** to `papers/alphaxiv-records.toml`. This package does not edit that file or `papers/manifest.toml`.

## The 17 items

| # | Item | Value / action | Owner confirmed |
|---|---|---|---|
| 1 | Account and authority | The repository owner signs in to alphaXiv and submits by hand through the web form. No agent credentials or API tokens are used or stored. | ☐ |
| 2 | Policy acknowledgement | Re-read the submission policy on the day of posting; papers that are mostly AI-generated belong on the **AI Track**. Confirm no policy change. | ☐ |
| 3 | Title | *The Reciprocal Fermat Constant and Increment-Doubling Words* (identical in `paper.pdf`, `paper.tex`, `metadata.toml` and this file). | ☐ |
| 4 | Abstract | Plain text in [`abstract.txt`](abstract.txt): no TeX macros, same content as the PDF abstract. | ☐ |
| 5 | Authors and byline | Christopher Anderson, Independent Researcher (the wording in `byline.tex`). No ORCID or contact detail beyond the repository issue tracker, because none was approved. AI models are **not** listed as authors; their role is in items 9 and 10. The owner decides whether this representation reflects the human contribution. | ☐ |
| 6 | Subject category | `math.NT` (primary); `math.DS` as a secondary candidate. MSC 11K16 primary; 11K38, 11A63, 11J72, 28D05 secondary. Keywords (from `metadata.toml`): reciprocal Fermat constant; normal numbers; digit frequencies; increment-doubling words; disjunctive sequences; limiting orbit measure; extreme discrepancy; finite-state dimension; Thue–Morse recursion. Confirm the categories offered by the signed-in form. | ☐ |
| 7 | Licence | CC BY 4.0 (`metadata.toml`). Posting grants alphaXiv a nonexclusive, perpetual, irrevocable hosting licence. Other options the owner may prefer: CC BY-SA 4.0, CC BY-NC-SA 4.0, CC BY-NC-ND 4.0, or the alphaXiv default non-exclusive licence. | ☐ |
| 8 | PDF intake | `papers/candidate-l-reciprocal-fermat-v1/paper.pdf`: **10 pages**, **467,056 bytes**, SHA-256 `f7c7d65e84dd604b7d972274895e08a319c7524291510bf10458836c22cc2336`, compiled on Hail, searchable text, 0 undefined references or citations, 0 overfull boxes. Re-verify the hash immediately before upload. | ☐ |
| 9 | AI Track disclosure (five stages) | See the table below. | ☐ |
| 10 | AI tool records (≤ 10) | See below. | ☐ |
| 11 | Identity and URL | New record; slug above. | ☐ |
| 12 | Duplicate / revision route | No existing record to revise. The owner checks that no alphaXiv or arXiv record already contains this material, and that the manuscript does not duplicate Paper J (`candidate-j`, Thue–Morse and related discrepancies) or any released paper. | ☐ |
| 13 | Source, Lean and replay links | Pin the notes and Lean module to `9a22456fdad3d39dd9ec19500dc11494a24fa9d7` (`notes/phase43/`, `NormalityChecker/IntrinsicDiscovery.lean`, registry entries `GF-297`, `GF-298`). Pin `paper.tex`, `paper.pdf`, `independent_check.py` and `VERIFICATION.md` to `<COMMIT>`, the 40-character merge-time hash printed by `git log -1 --format=%H -- papers/candidate-l-reciprocal-fermat-v1/paper.pdf` on the owner-controlled history, and fill the other files with `git rev-parse origin/main` after the merge. Do **not** link to `main` or a moving branch. | ☐ |
| 14 | Evidence-label statement | Quote the evidence table of the paper: Paper proofs for Theorems A–F; Lean-verified integer ingredients only for the lemmas listed there (registry `GF-297`, `GF-298`); Finite certificates; one External input (finite-state dimension, Bourke–Hitchcock–Vinodchandran 2005, not rechecked); the coprime-quotient law only outlined in the paper. | ☐ |
| 15 | Not peer reviewed / cross-model review | Say in the posting text: "Cross-provider AI review is not independent human peer review; no human specialist has read the proofs." | ☐ |
| 16 | Prior work and priority | Sude announced a Lean proof that the reciprocal Fermat constant is disjunctive and nonnormal (`github.com/CaptainSude/reciprocal-Fermat-constant-Nonnormal`, September 2026). The repository was **not** opened by any model of this project; no priority comparison has been made. Golomb (1963) proved irrationality of the reciprocal Fermat sum. The paper claims only what its attribution section lists. A human priority search is gate G3 below. | ☐ |
| 17 | Owner confirmation gate and record update | Set `owner_confirmed = true` only after items 1–16 are checked and gates G1–G4 are decided. After acceptance, update `papers/alphaxiv-records.toml` by a separate owner-approved change; nothing in `papers/manifest.toml`, `papers/RELEASES.md`, `papers/CANDIDATES.md` or any tag is changed by this package. | ☐ |

**Gates (owner decisions).**

* **G1.** Read the proofs of Theorems A–E, or name a human specialist who will.
* **G2.** Decide whether Theorem F (outlined only) stays in the posted version, or is reduced to a pointer to the pinned note.
* **G3.** Open Sude's repository, compare, and revise the attribution section if needed.
* **G4.** Decide whether Candidate L stands alone or is merged into a release with other Phase 44 results (see the notes file); avoid paper proliferation.

```toml
# Proposed machine-readable settings (mirror of the 07-synthetic-expansions convention). NOT USED BY ANY SCRIPT.
owner_confirmed = false
url_slug = "reciprocal-fermat-constant-increment-doubling-words"
status = "NOT SUBMITTED"
new_version_of = ""   # empty: this is a new record

[ai_disclosure.stages]
idea = "ai"            # proposed from the development record; the owner may change it to "mixed"
literature = "ai"
experiments = "ai"
analysis = "ai"
writing = "ai"
```

## AI Track disclosure (items 9–10) — owner must confirm each rating

| Stage | Proposed rating | Statement |
|---|---|---|
| Idea | `ai` (owner may choose `mixed`) | The Phase 43 research agents (notes `w1-wildcard-sonnet.md` and `w3-cross-track-exploitation-sol.md`) found the increment-doubling recursion, the ruler series and the Fermat complement. The owner set the standing objectives; the owner confirms from the development record whether that amounts to a human contribution to the idea. The policy summary says owner direction alone does not establish mixed authorship; the rule to apply across papers is an owner decision. |
| Literature | `ai` | Literature searches and comparisons were done by models and are not systematic. Several bibliographic details were recalled, not rechecked; each `references.bib` entry says which. |
| Experiments | `ai` | Exact computations and Lean 4 declarations for the integer ingredients were written by models; the Lean kernel checked those declarations (registry `GF-297`, `GF-298`). |
| Analysis | `ai` | The proofs were written by models and reviewed only by models. No human expert has read them. |
| Writing | `ai` | The manuscript, the check script and this packet were written by Claude Sonnet 5.5. |

Tool records (at most ten allowed; three used):

1. *Claude Sonnet 5.5, GPT-6.2 Sol and other models named in the Phase 43 notes* — harness: Claude Code and OpenAI Codex agents orchestrated in T3 Code — contribution: the underlying research notes (`GF-297`, `GF-298`), Lean 4 declarations and exact computations, and their model reviews (R1, R7, R8). The owner completes the exact model versions from the notes.
2. *Claude Sonnet 5.5* — harness: Claude Code (T3 Code), Phase 44 agent `W1-P-Publication-Glossary-Sonnet` — contribution: wrote this manuscript, the independent exact check script and this packet; compiled the PDF on Hail.
3. *(reserved)*

The Lean 4 kernel is not an AI tool.

## Posting text guardrails

* Do not call the paper "peer reviewed", "refereed", "verified" without the qualifiers of item 14, or "fully formalized".
* Say that the asymptotic, measure-theoretic and discrepancy theorems are **not** formalized in Lean, and that the dimension statement is an external theorem.
* Keep the two constants apart in every public sentence: *R*₂,₂ has ones-frequency 0.53701…, and its complement *F* = 1 − *R*₂,₂ has 0.46298… .
* Do not claim priority over Sude's disjunctivity result, and do not claim that any benchmark status changes; none does.
* Do not send the paper to named reviewers from this packet; no reviewer inquiry exists.

## Not done

Nothing was posted, uploaded, emailed or recorded. No reviewer was contacted. `papers/manifest.toml` and `papers/alphaxiv-records.toml` are untouched. This package ran no `lake build`.
