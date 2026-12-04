# alphaXiv setup text — Candidate N (copy-ready, NOT submitted)

**No external submission was made.** This file only holds text the owner may paste into the alphaXiv web form, or into `submission/alphaxiv.toml` for [`scripts/alphaxiv_publish.py`](../../../scripts/alphaxiv_publish.py), after human review and an explicit owner decision. `papers/alphaxiv-records.toml` has no entry for this package, and `owner_confirmed` must remain unset until the owner changes it on the default branch.

## Fields

* **Title:** Positive Word Frequencies and Discrepancy Bounds for Stoneham Numbers in Cross-Radix Expansions
* **Authors:** Christopher Anderson (Independent Researcher)
* **Primary subject (suggested):** math.NT (Number Theory); cross-list math.DS is optional. Subject class: MSC 11K16 (primary), 11L07, 11K38, 11A07.
* **Licence (as in `metadata.toml`):** CC-BY-4.0
* **PDF:** `papers/candidate-n-cross-radix-stoneham-v1/paper.pdf`, 12 pages, SHA-256 `5a21411ed6599f290be50e161ee4372ca3ae9d698c32c331c8e0c766955a0a27` (recompute before any upload)
* **Abstract:** paste the plain text of [`abstract.txt`](abstract.txt) (everything after the title line).

## AI disclosure (structured text)

This manuscript was produced in an AI-assisted research project. Large language models proposed conjectures and proof strategies, wrote the proofs and text, implemented exact computations and searched the literature. The Phase 45 notes behind the main theorems were written by GPT-6.2 Sol and reviewed by Claude Sonnet 5.5; Claude Sonnet 5.5 rewrote the proofs, sharpened the constants, wrote the exact check script and compiled the PDF. The repository owner directed the project and is responsible for release. Independent human specialist review is outstanding. Cross-provider AI review is not independent human peer review.

## Preconditions before the owner pastes anything

1. A human has performed the MathSciNet and zbMATH search recorded as outstanding in [`PRIORITY_AND_READINESS.md`](../PRIORITY_AND_READINESS.md).
2. A human reader has checked the incomplete-cycle estimate (Theorem A) and the window arguments.
3. The review order in [`papers/CANDIDATES.md`](../../CANDIDATES.md) has been consulted.
4. The recorded SHA-256 matches the PDF to be uploaded.
