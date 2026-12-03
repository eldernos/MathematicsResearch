# alphaXiv AI Track setup sheet — Candidate J — NOT SUBMITTED

**DRAFT ONLY — NOT SUBMITTED / NOT SENT / NOT POSTED.** No upload, form entry, email or account action has been taken. This sheet prepares the 17 items an owner must settle before a first alphaXiv AI Track submission. The list of 17 is this package's own definition: the repository's [submission policies](../../submission/POLICIES.md) describe the alphaXiv requirements in prose, and Candidate A v1 has a different 15-row §P5 table. Every field below is a **proposal for the owner to confirm**; the policy facts come from `papers/submission/POLICIES.md` (alphaXiv pages accessed 2026-11-25 by an earlier agent) and were **not re-checked on the live site** in Phase 43.

**Cross-provider AI review is not independent human peer review.**

| # | Item | Proposed value | Status / owner action |
|---|---|---|---|
| 1 | **Track** | AI Track (the policy directs that papers mostly AI generated belong there). | Owner confirms. |
| 2 | **Title** | *Exact Discrepancies of Automatic and Morphic Constants* | Matches `paper.tex`, `metadata.toml`. Owner confirms. |
| 3 | **Authors / byline** | Christopher Anderson, Independent Researcher (the owner-approved wording in `byline.tex`). | The policy says an empty author list is accepted by the documented programmatic route where there are no human authors. The owner must decide which representation accurately reflects the human contribution; this sheet does not decide it. |
| 4 | **Abstract** | The text in [abstract.txt](abstract.txt) (its first line is a NOT SUBMITTED marker to delete before pasting). | Review the extracted text field after upload; the route extracts title, abstract and authors unless supplied. |
| 5 | **PDF** | `papers/candidate-j-automatic-discrepancies-v1/paper.pdf`; 19 pages; 591,397 bytes; SHA-256 `1a59a0cf905885f7068c4f77d82876f25dd325a80a39f2c2d621f09bc5107a15`; compiled on Hail; searchable. | Well under the documented 50 MB limit. Rebuild and re-hash if `paper.tex` or `references.bib` change. |
| 6 | **Subject / category** | Mathematics > Number Theory (`math.NT`); secondary candidates `math.DS`, `cs.FL`, `math.CO`. | The publishing API schema has no category parameter; confirm the signed-in form. |
| 7 | **MSC2020 and keywords** | 11K16 (primary); 11K38, 11B85, 68R15, 11J81. Keywords: discrepancy; normal numbers; Thue–Morse; Rudin–Shapiro; paperfolding; Sturmian words; Mahler functions; finite-state dimension; automatic sequences. | Dedicated form fields were unverified; keep them in the PDF and the pack. |
| 8 | **Licence** | CC BY 4.0 (`metadata.toml`). | Publishing grants alphaXiv a nonexclusive, perpetual, irrevocable hosting licence. Owner confirms the public licence. |
| 9 | **AI disclosure** | See the five-part record below. | **Owner must confirm every rating and tool.** Rating from the record, not the owner's direction alone. |
| 10 | **URL slug** | `exact-discrepancies-automatic-morphic-constants` (47 characters; lowercase hyphenated; limit 120). | Offered only for a first version. |
| 11 | **Version / `new_version_of`** | First version; no earlier alphaXiv record. | `papers/alphaxiv-records.toml` must **not** be edited by this package; the owner records the returned URL after publishing. |
| 12 | **Account and authority** | An alphaXiv account controlled by the owner; authority to publish. | Owner action. Not created or used here. |
| 13 | **Co-author consent** | None named; the sole human is the owner. | Owner confirms that no other person has an authorship claim. |
| 14 | **Originality and duplicate check** | No arXiv or other record of the manuscript exists to the writing agent's knowledge; the source note is in the project repository only. | alphaXiv can reject a duplicate it already indexes; the owner attests originality, absence of plagiarism and fabrication, and accurate metadata. A human priority search is gate G3. |
| 15 | **Source, code and Lean links** | Pinned to `20df915da5b16ba7548c9eaa8d7c7234adaefd30`: <https://github.com/eldernos/MathematicsResearch/tree/20df915da5b16ba7548c9eaa8d7c7234adaefd30/papers> (this package is not at that commit until it is committed and pushed; use the commit that contains it) and `scripts/` for the research note's verifier. **No Lean links: no statement is Lean-verified.** | Link the package directory, `independent_check.py`, [LEDGER.md](../LEDGER.md) and [VERIFICATION.md](../VERIFICATION.md) from the landing page or the PDF. |
| 16 | **Verification scope and peer-review disclaimer** | Paper proof: Theorems A–F. Finite certificate: exact enclosures and tables replayed by `independent_check.py` (160,360 assertions). External input: Mahler; Dekking; Ferenczi–Mauduit; Adamczewski–Bugeaud; Büchi–Bruyère (finite-state dimension 0 is a direct paper proof; Bourke–Hitchcock–Vinodchandran 2005 is binary and cited for comparison only). Kernel-verified: **nothing**. *Cross-provider AI review is not independent human peer review; the screening alphaXiv performs is not peer review.* | State both sentences on the landing page. |
| 17 | **Submission status and approval gate** | **NOT SUBMITTED.** Gates G1–G4 in [PRIORITY_AND_READINESS.md](../PRIORITY_AND_READINESS.md) are unresolved; classification Category 2 / gated Category 3. | The owner sets `owner_confirmed = true` in a commit to the control ref only after reviewing items 1–16; the writing agent must not set it. |

## AI Track disclosure — five stages and tools (proposal; owner confirms)

The documented publish operation requires `ai_disclosure`: rate each of idea, literature, experiments, analysis and writing as `ai`, `mixed` or `human`, and give up to ten tool records (model, harness, contribution).

| Stage | Proposed rating | Basis in the record |
|---|---|---|
| Idea | `ai` | The conjectures and the endpoint principle were proposed by Gemini 4 Neon in a Phase 42 wildcard note. The owner directed the project; the policy says owner direction alone does not establish mixed authorship. The owner may revise to `mixed` only if a specific human intellectual contribution can be documented. |
| Literature | `ai` | Literature comparison and bibliographic checks were done by the models; no human searched. |
| Experiments | `ai` | All exact computations (the project verifier and the independent check script) were written and run by models. |
| Analysis | `ai` | Proofs were written by the models; the audit R6 and this manuscript's re-derivation were by other models. No human interpreted the results. |
| Writing | `ai` | The manuscript, ledger and submission text were written by Claude Sonnet 5.5. |

| Tool record | Harness | Contribution |
|---|---|---|
| Gemini 4 Neon | to be confirmed by the owner | Phase 42 wildcard research note: the endpoint principle, closed forms and rational-scaling conjectures (registry `GF-279`, `GF-280`). |
| GPT-6.2 Sol | to be confirmed by the owner | Phase 42 cross-provider audit R6 of that note: verdict *sound with repairs*. |
| Claude Sonnet 5.5 | Claude Code (run inside T3 Code) | Phase 43: wrote the manuscript with the R6 repairs, the independent exact check script, the ledger and this package; compiled the PDF on Hail. |
| Lean 4 kernel | not an AI tool | Not used for this manuscript. |

Prose used in the PDF and landing page: *This manuscript was produced in an AI-assisted research project. Large language models proposed the conjectures and proof strategies, wrote the proofs and the text, implemented the exact computations and reviewed drafts across several model providers. The repository owner directed the project and is responsible for its release. No statement is verified by a proof assistant. The written proofs, literature comparisons and priority statements have been checked only by AI models from different providers and not by an independent human expert. Cross-model review is not peer review.*

## Not done

No account was created or accessed; no form was filled; no PDF was uploaded; `papers/alphaxiv-records.toml` and `papers/manifest.toml` were not edited; no email, post or message was sent.
