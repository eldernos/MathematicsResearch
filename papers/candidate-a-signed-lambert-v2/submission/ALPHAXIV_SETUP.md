# alphaXiv AI Track setup sheet — Candidate A v2.0 — NOT SUBMITTED

**DRAFT ONLY — NOT SUBMITTED / NOT SENT / NOT POSTED.** No upload, form entry, email or account action has been taken. This sheet prepares the 17 items an owner must settle before a first alphaXiv AI Track submission of version 2.0 of *Digit Asymmetry and Simple Nonnormality in Signed Lambert Series*. The list of 17 is this package's own definition: the repository's [submission policies](../../submission/POLICIES.md) describe the alphaXiv requirements in prose, and v1.0 has a different 15-row §P5 table and a shorter `alphaxiv.md`. Every field below is a **proposal for the owner to confirm**; the policy facts come from `papers/submission/POLICIES.md` (alphaXiv pages accessed 2026-11-25 by an earlier agent) and were **not re-checked on the live site** in Phase 43.

**Cross-provider AI review is not independent human peer review.**

| # | Item | Proposed value | Status / owner action |
|---|---|---|---|
| 1 | **Track** | AI Track (the policy directs that papers mostly AI generated belong there). | Owner confirms. |
| 2 | **Title** | *Digit Asymmetry and Simple Nonnormality in Signed Lambert Series* | Matches `paper.tex` and `metadata.toml`. Owner confirms. |
| 3 | **Authors / byline** | Christopher Anderson, Independent Researcher (the owner-approved wording in `byline.tex`, unchanged from v1.0). | The policy says an empty author list is accepted by the documented programmatic route where there are no human authors. The owner must decide which representation accurately reflects the human contribution; this sheet does not decide it. |
| 4 | **Abstract** | The text in [abstract.txt](abstract.txt) (its first line is a NOT SUBMITTED marker to delete before pasting). | Review the extracted text field after upload; the route extracts title, abstract and authors unless supplied. |
| 5 | **PDF** | `papers/candidate-a-signed-lambert-v2/paper.pdf`; 23 pages; 596,271 bytes; SHA-256 `fbe9fddb2958920f0e9d5fe2318b0156eb240ca575f3c408d5a286056041af33`; compiled on Hail; searchable. | Well under the documented 50 MB limit. Rebuild and re-hash if `paper.tex` or `references.bib` change. |
| 6 | **Subject / category** | Mathematics > Number Theory (`math.NT`). | The publishing API schema has no category parameter; confirm the signed-in form. |
| 7 | **MSC2020 and keywords** | 11K16 (primary); 11A63, 11N37, 11J72. Keywords: Lambert series; simple nonnormality; signed digits; carries; Erdős–Borwein constant; Lean 4. | Dedicated form fields were unverified; keep them in the PDF and the pack. |
| 8 | **Licence** | CC BY 4.0 (`metadata.toml`). | Publishing grants alphaXiv a nonexclusive, perpetual, irrevocable hosting licence. Owner confirms the public licence. |
| 9 | **AI disclosure** | See the five-part record below. | **Owner must confirm every rating and tool.** Rate from the record, not the owner's direction alone. |
| 10 | **URL slug** | `digit-asymmetry-signed-lambert-series` (37 characters; lowercase hyphenated; limit 120). | Offered only for a first version. |
| 11 | **Version / `new_version_of`** | No alphaXiv record exists for the Lambert candidate (it was never submitted); post as a first alphaXiv version labelled 2.0, noting that v1.0 was an unreleased repository candidate. | `papers/alphaxiv-records.toml` must **not** be edited by this package; the owner records the returned URL after publishing. The repository's earlier alphaXiv-published manuscripts are different papers. |
| 12 | **Account and authority** | An alphaXiv account controlled by the owner; authority to publish. | Owner action. Not created or used here. |
| 13 | **Co-author consent** | None named; the sole human is the owner. The public notes credited in the paper (Mira Cult, Captain Sude, Campbell) are cited, not co-authors. | Owner confirms that no other person has an authorship claim; the owner may wish to inform the credited note authors before posting (not done). |
| 14 | **Originality and duplicate check** | No arXiv or other record of the manuscript exists to the writing agent's knowledge. | alphaXiv can reject a duplicate it already indexes; the owner attests originality, absence of plagiarism and fabrication, and accurate metadata. A human priority search is gate G3. |
| 15 | **Source, code and Lean links** | Pinned to `20df915da5b16ba7548c9eaa8d7c7234adaefd30`: [Lean sources](https://github.com/eldernos/MathematicsResearch/tree/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker) (including `ArithmeticOptimization.lean`, lines 1302, 1322, 1344, 1349, 1356) · [scripts](https://github.com/eldernos/MathematicsResearch/tree/20df915da5b16ba7548c9eaa8d7c7234adaefd30/scripts). This package is not at that commit until it is committed and pushed; use the commit that contains it for [LEDGER.md](../LEDGER.md), [VERIFICATION.md](../VERIFICATION.md) and `checks/replay_certificates.py`. | Link the package directory from the landing page or the PDF. |
| 16 | **Verification scope and peer-review disclaimer** | Kernel-verified: coefficient identities, carry conservation, block floors, simple nonnormality in radix 256 of `E_+(8)`, disjunctivity and full nonnormality of `E_+(2^k)` in every base `2^s`, `k ≥ 3`, the clamping and cyclic-carry lemmas. Lean-supported paper proof: radix floors; single-unit minimality. Paper proof: the one-third law, the barriers, the Stage 6 ceilings, the coupled saving. Finite certificate: enclosures and circulation bounds. External input: Mertens; Halász 1968; Granville–Soundararajan 1999 Cor. 1 (**journal Cor. 1 read by AI review only; no human check — conditional gate**); Billingsley 1972; Reitwiesner 1960. *Cross-provider AI review is not independent human peer review; the screening alphaXiv performs is not peer review.* | State both sentences and the Granville–Soundararajan gate on the landing page. |
| 17 | **Submission status and approval gate** | **NOT SUBMITTED.** Gates G1–G4 in [PRIORITY_AND_READINESS.md](../PRIORITY_AND_READINESS.md) are unresolved; classification Category 2 / gated Category 3. | The owner sets `owner_confirmed = true` in a commit to the control ref only after reviewing items 1–16; the writing agent must not set it. |

## AI Track disclosure — five stages and tools (proposal; owner confirms)

The documented publish operation requires `ai_disclosure`: rate each of idea, literature, experiments, analysis and writing as `ai`, `mixed` or `human`, and give up to ten tool records (model, harness, contribution).

| Stage | Proposed rating | Basis in the record |
|---|---|---|
| Idea | `ai` | The conjectures and strategies (the one-third law, the threshold descent, the barriers, the clamping and coupled-recoding ideas) were proposed by models in Phases 36–42. The owner directed the project; the policy says owner direction alone does not establish mixed authorship. The owner may revise to `mixed` only if a specific human intellectual contribution can be documented. |
| Literature | `ai` | Literature comparison and bibliographic checks were done by the models; no human searched. |
| Experiments | `ai` | All exact computations (project scripts and the replay script) were written and run by models. |
| Analysis | `ai` | Proofs were written by the models and reviewed by models from other providers (R5, R7, R8). No human interpreted the results. |
| Writing | `ai` | The manuscript, ledger and submission text were written by models; version 2.0 by Claude Sonnet 5.5. |

| Tool record | Harness | Contribution |
|---|---|---|
| GPT-6.2 Astra (the Phase 42 Lambert and cross-track notes) and the other Phase 36–41 research models named in the ledger's source notes | to be confirmed by the owner | Original proofs: one-third law, thresholds, radix classification, barriers, Stage 6 clamping and coupled recoding (`GF-176`…`GF-274`, `BA-108`…`BA-132`). |
| Gemini-family reviewer (R5, R7) | to be confirmed by the owner | Cross-provider review of the Phase 42 Lambert and cross-track notes; the dyadic-coin hypothesis and the minimality repair. |
| Claude Sonnet 5.5 | Claude Code (run inside T3 Code) | R8 Lean review; Phase 43: updated the manuscript to v2.0, added the Granville–Soundararajan provenance section, extended the replay script, compiled the PDF on Hail and wrote this package. |
| Lean 4 kernel | not an AI tool | Checked the finite declarations listed in `VERIFICATION.md`. |

The tool list above is a summary of the sources named in the ledger; the owner should reconcile it with the per-phase records in `papers/reviews/` and `notes/` before entering it, because the record names several models across Phases 36–42.

Prose used in the PDF and landing page: *This manuscript was produced in an AI-assisted research project. Large language models proposed conjectures and proof strategies, wrote the proofs and the text, implemented the exact computations and Lean 4 formalizations, searched the literature and reviewed drafts across several model providers. The repository owner directed the project and is responsible for its release. The Lean kernel checked the declarations listed in the verification map. The written proofs, literature comparisons and priority statements have been checked only by AI models from different providers and not by an independent human expert. Cross-model review is not peer review.*

## Not done

No account was created or accessed; no form was filled; no PDF was uploaded; `papers/alphaxiv-records.toml` and `papers/manifest.toml` were not edited; no email, post or message was sent; `papers/candidate-a-signed-lambert-v1/` was not modified.
