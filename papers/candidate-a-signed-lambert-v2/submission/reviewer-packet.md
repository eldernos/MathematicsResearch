# Reviewer packet — version 2.0 (draft, not sent)

**DRAFT ONLY — NOT SUBMITTED / NOT SENT.**

**What to read.** `../paper.pdf` (19 pages). Priority questions: (1) Lemma 4.1 and the five-step proof structure of Theorem A, including the interchange of limits; (2) the radix transfer in Section 7, which uses a Halász-type phase equidistribution; (3) **new in v2.0:** the Stage 6 accounting (Section 6: displacement and clamping lemmas, the Stage 6 proposition) and the coupled-recoding packet argument (Section 8.4), whose size is irrelevant to base eight but whose structure shows that separate-source pricing is not optimal; (4) Section 11, the provenance of the Granville–Soundararajan input, and whether Corollary 1 of the journal version says what the manuscript quotes; (5) whether the novelty paragraph in Section 12 matches the literature you know.

**Claim map.** `../LEDGER.md` maps each theorem to its proof notes, scripts and Lean declarations at research commit `20df915`, with a table of the changes from v1.0.

**Verification.** `../VERIFICATION.md`: Hail build (19 pages), the Lean declarations with pinned line numbers (23 from v1.0 plus 5 new in `ArithmeticOptimization.lean`), exact replay script `../checks/replay_certificates.py` (section 7 is new). The large project certificates were not re-run in the writing of this package.

**Evidence labels.** Kernel-verified, Lean-supported paper proof, Paper proof, Finite certificate, Conditional, External input, Open.

**Not claimed.** Exact one-frequency 1/3 for any fixed k; any digit law from the conditional fixed-stretch Poisson model; full normality of any constant discussed; that the coupled saving decides any radix.

**Caveat.** Cross-model review is not independent human peer review. No human has refereed this manuscript.
