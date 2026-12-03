# alphaXiv setup: Candidate H, version 2.0

> **NOT SUBMITTED. NOT SENT.** This file prepares a manual submission by the repository owner. Nothing here has been uploaded, posted, emailed or registered, and no agent will submit it. Every owner-decision field below is a proposal, not a decision.
>
> **Cross-provider AI review is not independent human peer review.** No human specialist has reviewed this paper. Do not describe it as peer reviewed.
>
> **Note on the external inputs.** The principal bound N(log N)^4(log log N)^20 relies on Breuillard–Varjú Proposition 24 and Dobrowolski's bound. The Phase 43 audit `S0-Audit-Banks-CM-Automata-Sol` (`c8d554b`, cross-checked by `R1-Gemini`) verified both against the primary texts, so the earlier "unread sources" caveat is lifted; that verification is by AI models and is not human peer review, and the post should say so. The elementary bound N(log N)^7(log log N)^2 depends on neither input nor on the prime number theorem. The several-row, slot and localization statements are cited extensions with outline-only proofs in this manuscript; do not describe them as proved by the paper.

Release gating: [PRIORITY_AND_READINESS.md](../PRIORITY_AND_READINESS.md) classifies this package Category 3 (gated). Gates G1 to G6 there should be weighed before any public posting.

## 1. Exact PDF and pinned URL

* Local path: `papers/candidate-h-positive-partitions-v2/paper.pdf` (16 pages, letter).
* Pinned URL pattern (fill in after the owner merges this package): `https://github.com/eldernos/MathematicsResearch/blob/<COMMIT>/papers/candidate-h-positive-partitions-v2/paper.pdf`, where `<COMMIT>` is the 40-character hash printed by `git log -1 --format=%H -- papers/candidate-h-positive-partitions-v2/paper.pdf` on the merged history. A branch name is not a stable pin. Lean and script links inside the PDF are already pinned to `20df915da5b16ba7548c9eaa8d7c7234adaefd30`.

## 2. PDF SHA-256

`a6c398a7d0cb22f0f30cacbbdb631cabb81cd5b0cc31ffe5f866550d09d9699e` (verified identical on Hail and locally; see [VERIFICATION.md](../VERIFICATION.md)). Re-check with `sha256sum paper.pdf` before uploading.

## 3. Final title

Polylogarithmic Completion Bounds for Positive Arithmetic Partitions

## 4. Copy-ready abstract

The plain-text abstract is [abstract.txt](abstract.txt) (delete its first line, the NOT SUBMITTED banner, before pasting). It uses no TeX.

## 5. Author and affiliation (owner to confirm)

Christopher Anderson, Independent Researcher (the approved author block of the repository's earlier candidates, `byline.tex`). Confirm the name form, affiliation string, whether to add an ORCID or contact address, and that the repository issue tracker is an acceptable public contact. No email address is stored in this package.

## 6. Math categories

* Primary: arXiv math.NT (Number Theory).
* Secondary: math.CO (Combinatorics).
* MSC2020: 11B13 (primary); 11B75, 11A07, 11L40, 11N05.

Confirm against the category list offered by the alphaXiv form at submission time.

## 7. Keywords

subset sums; positive partition; dyadic rationals; logarithm series; twisted reciprocals; Breuillard–Varjú; Dobrowolski; polylogarithmic completion.

## 8. AI Track classification

**Proposed classification: AI Track.** As read from the official alphaXiv submission policy page in this task (re-read it on the day of submission and correct this section if the policy has changed), alphaXiv distinguishes human-written submissions from an AI Track and the documented publish operation does require a structured `ai_disclosure`: a rating of `ai`, `mixed` or `human` for each of idea, literature, experiments, analysis and writing, and up to ten tool records (see `papers/submission/POLICIES.md`). An earlier draft of this sheet said that no structured five-part form exists; that contradicted the policy summary and was corrected in Phase 44 (section 18). The manuscript was drafted, its proofs and computations written, and its Lean statements produced by AI models under the owner's direction. A human-written classification would not be honest. The owner remains responsible for the submission.

## 9. AI contribution disclosure (five-part, owner-approvable text)

Honest descriptive text for the disclosure field or a comment. Edit freely; do not strengthen it.

* **Idea.** The research question (positive dyadic partitions of the log 2 series, with the closing index as the measure) and the project direction were set by the repository owner. The polylogarithmic bank, the elementary joint bank and the application results were proposed by AI models in earlier project phases.
* **Literature.** AI models searched and summarized the literature. No systematic human search was performed. The primary texts of Breuillard–Varjú and Dobrowolski were checked by the separate Phase 43 AI audit `S0-Audit-Banks-CM-Automata-Sol` (an AI reading, not human verification); the classical sources cited (Davenport, Erdős–Heilbronn, Størmer, Kronecker, Selberg and others) were not read in producing this package.
* **Experiments.** All exact computations (least universal bank widths for primes up to 503, descent replays, factorial subset searches, pole valuations) were implemented by AI models in Python and the Lean 4 declarations by AI models. Finite computations are finite measurements of their instances.
* **Analysis.** The proofs were written by AI models. The 16N^2 partition, the Fermat and depth lemmas and the factorial prime-support lemmas were checked by the Lean kernel. The bank theorems, the polylogarithmic construction and the lower bound are written proofs reviewed only by AI models from other providers. No human expert has checked them.
* **Writing.** The manuscript, ledger and this setup text were written by AI models (Claude Sonnet 5.5 for this package) from the repository notes and the earlier candidate. The owner has not rewritten the manuscript.

## 10. Proposed URL slug

`polylogarithmic-completion-positive-partitions` (owner may shorten or choose another).

## 11. License options (owner approval required)

* CC BY 4.0 (the value recorded in `metadata.toml`).
* CC BY-SA 4.0.
* CC BY-NC-SA 4.0.
* CC BY-NC-ND 4.0 or the alphaXiv default non-exclusive license.
* CC0 only if the owner wants no attribution requirement.

No license has been selected on the owner's behalf.

## 12. Source and reproducibility links (replace `<COMMIT>` by the merge-time pin)

* Manuscript source: `papers/candidate-h-positive-partitions-v2/paper.tex`.
* Independent exact check: `papers/candidate-h-positive-partitions-v2/independent_check.py` (standard library, no floats; about 4 s).
* Claim ledger and verification record: `LEDGER.md`, `VERIFICATION.md` in the same directory.
* Lean sources at the pin: `https://github.com/eldernos/MathematicsResearch/tree/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker`.
* Repository verifier: `scripts/phase42_partitions_astra.py` at the same pin; research note `notes/phase42/w1-partitions-astra.md`.
* Repository: `https://github.com/eldernos/MathematicsResearch`.

## 13. Version information

Version 2.0, 3 December 2026, "unreleased candidate". It supersedes the version 1 candidate directory `candidate-h-positive-partitions-v1` (the N^(1+o(1)) bound), which remains unchanged. The GF-270 packet-overlap results are deferred to a separate sequel.

## 14. Step-by-step manual alphaXiv web-form instructions

1. Re-read the alphaXiv submission policy and the AI Track requirements on the site and compare with sections 8 and 9.
2. Confirm that the audit `S0-Audit-Banks-CM-Automata-Sol` (`c8d554b`) is in the history the owner controls and that its verdict on Breuillard–Varjú Proposition 24 and Dobrowolski still supports the manuscript. Confirm that gates G2 to G6 in `PRIORITY_AND_READINESS.md` have been weighed.
3. Merge this package into the history the owner controls and compute the pinned commit URL (section 1). Recompute the PDF SHA-256 and compare with section 2.
4. Sign in to alphaXiv with the owner's own account.
5. Open the submission page and choose the AI Track if that is still the correct classification.
6. Upload `paper.pdf` (and `paper.tex`, `byline.tex`, `references.bib` only if TeX source is required).
7. Enter the title (3), abstract (4, banner line removed), author and affiliation (5), categories (6) and keywords (7).
8. Paste the AI contribution disclosure (9) into the disclosure field, or the description field if no such field exists.
9. Select the license (11) the owner has approved.
10. Add the source and reproducibility links (12).
11. Preview and read the rendered PDF once, checking the abstract, the author block, the scope paragraph and the statement that cross-provider AI review is not peer review.
12. Submit. Record the record URL and identifiers in a new repository commit (do not edit the archived manifests unless the owner directs).

## 15. Post-submission verification checklist

* [ ] The record page shows the exact title and the author block approved in section 5.
* [ ] The downloadable PDF has SHA-256 `a6c398a7d0cb22f0f30cacbbdb631cabb81cd5b0cc31ffe5f866550d09d9699e`.
* [ ] The AI Track label and disclosure are visible and unmodified.
* [ ] The abstract renders with no TeX artefacts; links in the PDF resolve to the pinned commit.
* [ ] License and categories match sections 6 and 11.
* [ ] The statement that the Breuillard–Varjú and Dobrowolski inputs were verified only by AI audit, the note that the extensions are cited with outline-only proofs, and the statement that AI review is not peer review are visible.
* [ ] The owner has recorded the alphaXiv URL and date in the repository.

## 16. Optional short announcement

See [announcement.md](announcement.md) (NOT SENT). Post only after the record is live and verified.

## 17. Specialist summary

See [summary.md](summary.md), written for a reader in additive or analytic number theory. It states exactly which parts are kernel-verified, which rest on external inputs and which are only described.

## 18. Phase 44 reconciliation addendum (Candidate H v2; no submission, no owner decision made)

Added by the Phase 44 publication reconciler (`W1-P-Publication-Glossary-Sonnet`) to bring this sheet in line with the 17-item sheet of Candidate L and with [`papers/submission/POLICIES.md`](../../submission/POLICIES.md). Nothing was uploaded, entered in a form, sent or recorded, and `papers/manifest.toml` and `papers/alphaxiv-records.toml` were not edited. The corrections in section 8 and in the licence list of section 11 are the only edits to the earlier text. Cross-provider AI review is not independent human peer review.

**Structured AI disclosure (proposal; the owner confirms every rating and tool from the development record).** Sections 8 and 9 hold the descriptive text. The publish operation needs one rating per stage:

| Stage | Proposed rating | Basis |
|---|---|---|
| Idea | `ai` or `mixed` (owner decides; the owner set the research question, the models proposed the polylogarithmic bank, the elementary joint bank and the applications) | Section 9. The policy summary says owner direction alone does not establish mixed authorship; whether to apply one rule to all papers is an owner decision (`notes/phase43/publication-batch.md`, section 5). |
| Literature | `ai` | Section 9: models searched and summarized; no systematic human search. |
| Experiments | `ai` | Section 9: all exact computations and Lean declarations were written by models. |
| Analysis | `ai` | Section 9: proofs were written by models and reviewed only by models. |
| Writing | `ai` | Section 9: manuscript, ledger and setup text were written by models. |

Tool records (at most ten): the models named in this package's `LEDGER.md` and source notes, plus Claude Sonnet 5.5 (Claude Code, run inside T3 Code) as the Phase 43 writer of this package. The owner completes harness, model and contribution per model from the ledger. The Lean 4 kernel is not an AI tool.

**Placeholders that remain.** The `<COMMIT>` occurrences (sections 1 and 12) cannot be filled until the package is merged. After the merge, `git log -1 --format=%H -- papers/candidate-h-positive-partitions-v2/paper.pdf` gives the pin for the PDF and `git rev-parse origin/main` the pin for the other files. Never link to a branch name or to `main`.

**Route.** `scripts/alphaxiv_publish.py` does not accept a `candidate-*` directory, so the manual web-form route in section 14 is the route. After alphaXiv accepts the paper, the owner adds the record to `papers/alphaxiv-records.toml` in a separate change. A candidate receives a permanent Roman-numeral identifier only when the owner assigns one at release time; see `notes/phase44/w1-publication-glossary-sonnet.md`.
