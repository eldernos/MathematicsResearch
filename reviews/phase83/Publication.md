# Phase 83 · Publication Status and Release Triage (`G1`–`G5`)

**Date:** 21 December 2026 · **Research branch:** `research/phase-83-normal-fields` · **Local-only manuscript branch (never pushed to `origin`):** `local/phase-83-manuscript` at `79b531c6976121514719e002bda94ae4e02c5905` (tree `1a308908d674513446c083c1be2674cdfb08cf93`; Phase 82 baseline `local/phase-82-manuscript` preserved untouched at `461662a95f301833d940dd693bd4e5492bfd4397`).

**Cross-model review is not independent human peer review.** No files were uploaded to alphaXiv or any external host, no outreach emails were sent, and `papers/README.md` and `papers/public-2612/` are unchanged.

---

## 1. Recommended Title, Review Question, and Scope (`G1`–`G2`)

- **Recommended title:** ***Absolutely normal rational functions of logarithm subsums*** (selected in [`notes/phase83/Priority/README.md`](../../notes/phase83/Priority/README.md) after locating ambient bare-field precedents in Kuba `arXiv:2612.24541v1` §6 Corollary 2 and Mycielski / Hirschfeldt–Jockusch–Schupp Theorem 2.13, so the title leads with the fixed odd-log-2 series and post-selected rational/nonlinear functions rather than bare field existence).
- **Focused review question for human specialists:** Does the simultaneous probability-one event for the uniform block-permutation partition of $\ln 2 = \sum_{m \ge 1\text{ odd}} 2/(m 3^m)$ hold without hidden conditioning or quantifier-order circularity across the moving-block real-frequency estimate, the nine-progression / Azuma concentration step, the affine-rank characterization, and the least-degree derivative descent for nonconstant rational functions off their poles?
- **Admitted vs. held-out claims (`G4`):**
  - **Admitted into the main text:** `LS-28`–`LS-32` baseline core (self-contained Lemma 8.8 marks proof), `LS-33` (`A1` boxed field corollary; `A2` appendix), `LS-38` (Package E boxed multiplicative factorization example $(z, a/z)$ for fixed nonzero $a \in F$ and exact additive orbit-measure pushforward remark), `LS-36` (`D1` appendix proof outline), and explicit `Appendix B` Lean 4 verification map covering all Phase 81–83 modules in `NormalityLogSeries` (keeping Theorem A `Lean-supported paper proof` and Theorems B–D `Paper proof` with named kernel-verified ingredients).
  - **Held out of the main theorems (explicitly disclosed in Remark 10.7 and the claim ledger):** countable real-analytic images (`LS-34`, Package B), real-closed and $(\exp, \ln)$-closed extensions (`LS-35`, Package C), slower-width nonlinear normality (`LS-37`, Package D2), and the combined `D1+D2` stretch under `(S′)`.

---

## 2. Local-Only `v0.5` Delivery Receipt (`G1`/`G5`)

The local-only preprint package (`notes/phase82/Manuscript/` on `local/phase-83-manuscript`, **never merged into `research/phase-83-normal-fields` and never pushed to `origin`**) was audited across three independent Wave 2 readers (`v0.3` Analyst `ACCEPT WITH MINOR REVISIONS`, Algebraist `ACCEPT WITH MINOR REVISIONS`, First Reader `REVISE` → revised to `v0.4`), audited again in Wave 4 (`G5-v04-delivery-audit.md`, `REVISE` on 5 concrete delivery-polish items), and repaired and rebuilt twice cleanly on Hail (`v0.5`, `79b531c6`):

| Deliverable (local-only) | Pages | Bytes | SHA-256 (Run 1 == Run 2 byte-identical on Hail) |
| --- | ---: | ---: | --- |
| `paper.pdf` | 57 | 1,065,577 | `3d67c5e4383e84d36355d12a30748b8758f4bee84c4267bdd7e777bae4175205` |
| `guide.pdf` (A4 2-page reader guide) | 2 | 333,553 | `a464d5b237db77a989da62378450e75656c37223b82a81bff95a8bcf129e5bcc` |
| `guide.txt` (plain-text reader guide) | — | 7,299 | `872f49bad666d1353107c89a320f5cf93b2d93ea5fd2d3d85b42771e318bd979` |

- **LaTeX diagnostics:** 0 errors, 0 undefined references or citations, 0 overfull boxes, 0 underfull boxes in final passes of both `paper.pdf` and `guide.pdf`; all 49 guide page references verified programmatically against the final `paper.pdf` text.
- **Privacy & policy checks:** Empty PDF Author, Creator, and Producer metadata; zero local paths, usernames, or internal registry IDs in the PDF text/bytes, plain-text guide, alphaXiv metadata draft, or outreach drafts; all author choices marked `[AUTHOR_DECISION_REQUIRED]`.
- **Local-only companion files (all kept exclusively on `local/phase-83-manuscript` and exported to the durable local delivery directory outside the repository):** `alphaxiv_metadata.md`, `release_checklist.md`, `outreach_drafts.md`, `reproducibility_manifest.md`, `prior_art_matrix.md`, `claim_ledger.md`, `revision_log.md`, `build_receipt.md`, `build.log`, and the four local referee/audit reports.

---

## 3. Two Separate Release Decisions (`G5`)

| Decision | Recommendation | Basis and remaining author-gated prerequisites |
| --- | --- | --- |
| **Decision A · Disclosed, unrefereed, review-seeking alphaXiv AI-Track preprint** | **READY FOR AUTHOR DECISION** (not uploaded) | Self-contained 57-page PDF + exact 2-page guide, deterministic Hail builds, full AI-assistance and AI-only-review disclosure, verified against public alphaXiv AI Track terms ([`notes/phase83/Priority/alphaxiv_policy_check.md`](../../notes/phase83/Priority/alphaxiv_policy_check.md)). Author must still fill `[AUTHOR_DECISION_REQUIRED]` items (author name/affiliation/contact, CC license — irrevocable per version — coauthor consent & publication rights check, public repo/tag URLs, and confirmation of authenticated submission form fields). Ordinary withdrawal leaves the URL and notice persistent; takedown is exceptional. |
| **Decision B · Formal journal submission / priority claim** | **HOLD** (not ready) | Requires (1) independent human refereeing of the analytic, probabilistic, and algebraic proofs (AI cross-model audits do not qualify), and (2) human MathSciNet and zbMATH literature searches using the exact query matrix in [`notes/phase83/Priority/README.md`](../../notes/phase83/Priority/README.md#search-record-and-remaining-human-queries) (including direct inspection of Mycielski 1967 and Kuba's eventual published version). |
