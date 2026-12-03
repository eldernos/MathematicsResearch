# Reviewer inquiry templates — DRAFTS, NOT SENT

**DRAFT ONLY — NOT SUBMITTED / NOT SENT.** Placeholders only; no real addresses and no named recipient. See also the longer draft in [PRIORITY_AND_READINESS.md](../PRIORITY_AND_READINESS.md).

## Template 1 — multiplicative functions and Halász-type mean values

Dear Professor ___,

I would be grateful if you, or someone you would recommend, could look at one step of a 23-page manuscript on digit frequencies of the signed Lambert series `sum 1/(2^(kn)+1)`. The radix floors and barriers use a least-bit phase law: for fixed sign, odd mark and `l >= 2`, the residue modulo `l` of `k m - v_2(c(m))` is asymptotically uniform over the indices carrying that mark. The input is the multiplicative case of Corollary 1 of Granville and Soundararajan (arXiv math/9911246; Canad. J. Math. 55 (2003)), which I have read only in the arXiv text. Is that corollary the right tool, or does the qualitative Halász–Delange theorem suffice for finitely many fixed multiplicative functions? The manuscript was produced with extensive AI assistance; AI review is not peer review, and no human has checked the analytic arguments.

## Template 2 — digit expansions and normality of Lambert-type series

Dear Professor ___,

I would be grateful for a short opinion on a manuscript about the signed Lambert series `E_+(2^k) = sum 1/(2^(kn)+1)`: an iterated one-third law for binary word frequencies, simple nonnormality for `k >= 16`, a classification of `E_+(8)` in bases `2^l`, `l >= 4`, and barrier theorems for base eight, with a new coupled recoding result. I am least sure of the one-third law (Section 4) and of whether the thresholds and barriers overlap earlier work on digit expansions of Erdős–Borwein-type series. The paper has not been submitted anywhere, and AI review is not peer review.

## Template 3 — Lean and Mathlib

Dear [Name],

The manuscript cites five new declarations in `NormalityChecker/ArithmeticOptimization.lean` (`mark_one_clamp_exact`, `mark_one_clamp_dyadic`, `octal_cyclic_carry`, `quaternary_cyclic_carry`, `carry_saving_ge_modulus`, at lines 1302, 1322, 1344, 1349, 1356 of the pinned checkpoint). Could you check that each statement says what the manuscript's lemma says? The kernel checks the declarations, not the correspondence.
