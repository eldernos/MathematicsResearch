# alphaXiv setup: Candidate I, version 2.0

> **NOT SUBMITTED. NOT SENT.** This file prepares a manual submission by the repository owner. Nothing here has been uploaded, posted, emailed or registered, and no agent will submit it. Every owner-decision field below is a proposal, not a decision.
>
> **Cross-provider AI review is not independent human peer review.** No human specialist has reviewed this paper. Do not describe it as peer reviewed.

Release gating: [PRIORITY_AND_READINESS.md](../PRIORITY_AND_READINESS.md) classifies this package Category 3 (gated). The gates G1 to G6 there should be weighed before any public posting. This file does not lift them.

## 1. Exact PDF and pinned URL

* Local path: `papers/candidate-i-qseries-automata-v2/paper.pdf` (16 pages, letter).
* Pinned URL pattern (fill in after the owner merges this package): `https://github.com/eldernos/MathematicsResearch/blob/<COMMIT>/papers/candidate-i-qseries-automata-v2/paper.pdf`, where `<COMMIT>` is the 40-character hash printed by `git log -1 --format=%H -- papers/candidate-i-qseries-automata-v2/paper.pdf` on the merged history. The branch name is not a stable pin. Lean and script links inside the PDF are already pinned to `20df915da5b16ba7548c9eaa8d7c7234adaefd30`.

## 2. PDF SHA-256

`4913993ee3311e6bfcc054c180c7a50ac75040658eefbda6d8019ff3048108c6` (verified identical on Hail and locally; see [VERIFICATION.md](../VERIFICATION.md)). Re-check with `sha256sum paper.pdf` before uploading.

## 3. Final title

Exact Algebraic Digit Frequencies and Finite Orders of Normality in Quadratic-Exponent q-Series

## 4. Copy-ready abstract

The plain-text abstract is [abstract.txt](abstract.txt) (delete its first line, the NOT SUBMITTED banner, before pasting). It uses no TeX.

## 5. Author and affiliation (owner to confirm)

Christopher Anderson, Independent Researcher. This is the approved author block of the repository's earlier candidates (`byline.tex`). Confirm the name form, the affiliation string, whether to link an ORCID or a contact address, and that the repository issue tracker is an acceptable public contact. No email address is stored in this package.

## 6. Math categories

* Primary: arXiv math.NT (Number Theory).
* Secondary: math.CO (Combinatorics), cs.FL (Formal Languages and Automata Theory), math.DS (Dynamical Systems).
* MSC2020: 11K16 (primary); 11A63, 11B85, 68Q45, 05A05.

Confirm the category list offered by the alphaXiv form at submission time; it may differ.

## 7. Keywords

normal numbers; finite orders of normality; q-series; theta functions; algebraic digit frequencies; residue automata; finite-state dimension; joint digit laws.

## 8. AI Track classification

**Proposed classification: AI Track.** As read from the official alphaXiv submission policy page in this task (the owner should re-read it on the day of submission and correct this section if the policy has changed), alphaXiv distinguishes human-written submissions from an AI Track. The documented publish operation does require a structured `ai_disclosure`: a rating of `ai`, `mixed` or `human` for each of idea, literature, experiments, analysis and writing, and up to ten tool records (see `papers/submission/POLICIES.md`). An earlier draft of this sheet said that no structured five-part form exists; that contradicted the policy summary and was corrected in Phase 44 (section 18). The manuscript was drafted, its proofs and computations written, and its Lean statements produced by AI models under the owner's direction, so claiming a human-written classification would not be honest. The owner remains responsible for the submission.

## 9. AI contribution disclosure (five-part, owner-approvable text)

The following is honest descriptive text for the disclosure field or the paper comment, split by role. Edit freely; do not strengthen it.

* **Idea.** The research questions and the project direction (digit laws of quadratic-exponent q-series, sharp denominators and orders of normality) were set by the repository owner. The specific conjectures, the multi-clock exact algorithm and the algebraic-frequency theorem were proposed by AI models in earlier project phases.
* **Literature.** AI models searched and summarized the literature. No systematic search by a human was performed, and the primary texts of the cited classical sources were not read in producing this package. Priority statements are provisional.
* **Experiments.** All exact computations (automaton laws, algebraic frequencies, minimal denominators, joint laws, finite digit prefixes) were implemented by AI models in Python (repository verifiers and a separately written standard-library script) and in Lean 4. Finite computations are finite measurements of the instances checked.
* **Analysis.** The proofs were written by AI models. The finite automaton statements and the denominator-seven order-two exclusion were checked by the Lean kernel. The passage to infinite series, the multi-clock reductions and the algebraic spectrum are written proofs that have been reviewed only by AI models from other providers. No human expert has checked them.
* **Writing.** The manuscript, ledger and this setup text were written by AI models (Claude Sonnet 5.5 for this package) from the repository notes and the earlier candidate. The owner has not rewritten the manuscript.

## 10. Proposed URL slug

`exact-algebraic-digit-frequencies-quadratic-q-series` (owner may shorten or choose another).

## 11. License options (owner approval required)

* CC BY 4.0 (the value recorded in `metadata.toml`; permits reuse with attribution).
* CC BY-SA 4.0.
* CC BY-NC-SA 4.0.
* CC BY-NC-ND 4.0 or the alphaXiv default non-exclusive license, if the owner prefers to restrict reuse.
* CC0 only if the owner wants no attribution requirement.

No license has been selected on the owner's behalf.

## 12. Source and reproducibility links (replace `<COMMIT>` by the merge-time pin)

* Manuscript source: `papers/candidate-i-qseries-automata-v2/paper.tex`.
* Independent exact check: `papers/candidate-i-qseries-automata-v2/independent_check.py` (standard library, no floats; about 75 s).
* Claim ledger: `papers/candidate-i-qseries-automata-v2/LEDGER.md`; verification: `VERIFICATION.md` in the same directory.
* Lean sources at the pin: `https://github.com/eldernos/MathematicsResearch/tree/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker`.
* Repository verifier: `scripts/phase42_automata_astra.py` at the same pin.
* Repository: `https://github.com/eldernos/MathematicsResearch`.

## 13. Version information

Version 2.0, 3 December 2026, "unreleased candidate". It supersedes the version 1 candidate directory `candidate-i-qseries-automata-v1` (one clock), which remains unchanged. Suggested alphaXiv version label for a first posting: v1 of this paper's alphaXiv record (the first public version is whatever the owner decides), with this manuscript's internal "2.0" explained in a version note.

## 14. Step-by-step manual alphaXiv web-form instructions

1. Re-read the alphaXiv submission policy and the AI Track requirements on the site and compare with sections 8 and 9 above.
2. Confirm that gates G1 to G6 in `PRIORITY_AND_READINESS.md` have been weighed and that the owner accepts the Category 3 status.
3. Merge this package into the history the owner controls and compute the pinned commit URL (section 1). Recompute the PDF SHA-256 and compare with section 2.
4. Sign in to alphaXiv with the owner's own account.
5. Open the submission page and choose the AI Track if that is still the correct classification for AI-written work.
6. Upload `paper.pdf` (not `paper.tex` unless the form requires TeX source; if it does, upload the exact `paper.tex`, `byline.tex` and `references.bib`).
7. Enter the title (section 3), the abstract (section 4, banner line removed), author and affiliation (section 5), categories (section 6) and keywords (section 7).
8. Paste the AI contribution disclosure (section 9) into the disclosure field, or into the first comment or description field if no field exists.
9. Select the license (section 11) the owner has approved.
10. Add the source and reproducibility links (section 12) in the description field.
11. Preview, and read the rendered PDF once. Check the TeX-free abstract, the author block and the statement that cross-provider AI review is not peer review.
12. Submit. Record the resulting record URL and identifiers in a new repository commit (do not edit the archived manifests unless the owner directs).

## 15. Post-submission verification checklist

* [ ] The record page shows the exact title and the author block approved in section 5.
* [ ] The downloadable PDF has SHA-256 `4913993ee3311e6bfcc054c180c7a50ac75040658eefbda6d8019ff3048108c6`.
* [ ] The AI Track label and the disclosure text are visible and unmodified.
* [ ] Abstract renders with no TeX artefacts; links in the PDF resolve to the pinned commit.
* [ ] Selected license and categories match sections 6 and 11.
* [ ] The statement "cross-provider AI review is not independent human peer review" is visible in the PDF.
* [ ] Repository record updated by the owner with the record URL and date.

## 16. Optional short announcement

See [announcement.md](announcement.md) (NOT SENT). Post only after the record is live and verified.

## 17. Specialist summary

See [summary.md](summary.md). It is written for a reader in metric number theory or automata theory and states exactly what is kernel-verified and what is a written proof.

## 18. Phase 44 reconciliation addendum (Candidate I v2; no submission, no owner decision made)

Added by the Phase 44 publication reconciler (`W1-P-Publication-Glossary-Sonnet`) to bring this sheet in line with the 17-item sheet of Candidate L and with [`papers/submission/POLICIES.md`](../../submission/POLICIES.md). Nothing was uploaded, entered in a form, sent or recorded, and `papers/manifest.toml` and `papers/alphaxiv-records.toml` were not edited. The corrections in section 8 and in the licence list of section 11 are the only edits to the earlier text. Cross-provider AI review is not independent human peer review.

**Structured AI disclosure (proposal; the owner confirms every rating and tool from the development record).** Sections 8 and 9 hold the descriptive text. The publish operation needs one rating per stage:

| Stage | Proposed rating | Basis |
|---|---|---|
| Idea | `ai` or `mixed` (owner decides; the owner set the research questions, the models proposed the conjectures, the multi-clock algorithm and the theorem) | Section 9. The policy summary says owner direction alone does not establish mixed authorship; whether to apply one rule to all papers is an owner decision (`notes/phase43/publication-batch.md`, section 5). |
| Literature | `ai` | Section 9: models searched and summarized; no systematic human search. |
| Experiments | `ai` | Section 9: all exact computations and Lean declarations were written by models. |
| Analysis | `ai` | Section 9: proofs were written by models and reviewed only by models. |
| Writing | `ai` | Section 9: manuscript, ledger and setup text were written by models. |

Tool records (at most ten): the models named in this package's `LEDGER.md` and source notes, plus Claude Sonnet 5.5 (Claude Code, run inside T3 Code) as the Phase 43 writer of this package. The owner completes harness, model and contribution per model from the ledger. The Lean 4 kernel is not an AI tool.

**Placeholders that remain.** The `<COMMIT>` occurrences (sections 1 and 12) cannot be filled until the package is merged. After the merge, `git log -1 --format=%H -- papers/candidate-i-qseries-automata-v2/paper.pdf` gives the pin for the PDF and `git rev-parse origin/main` the pin for the other files. Never link to a branch name or to `main`.

**Route.** `scripts/alphaxiv_publish.py` does not accept a `candidate-*` directory, so the manual web-form route in section 14 is the route. After alphaXiv accepts the paper, the owner adds the record to `papers/alphaxiv-records.toml` in a separate change. A candidate receives a permanent Roman-numeral identifier only when the owner assigns one at release time; see `notes/phase44/w1-publication-glossary-sonnet.md`.
