# Reviewer packet (version 2.0) — NOT SENT

**What to read.** `paper.pdf`; [`CHANGES.md`](../CHANGES.md) (what moved and what is new); [`VERIFICATION.md`](../VERIFICATION.md) (statement-by-statement evidence labels); [`LEDGER.md`](../LEDGER.md) (literature comparison and outstanding checks).

**Highest-value checks.** (1) Lemma 2.7 (short orbits on prime-power moduli, uniform in the base) and Lemma 7.23 / Theorem 7.24 (weighted averaged isolation and rates for several orders). (2) Theorem 9.12 (irrationality of `C(b,p,s,2)²`) with its black-box input. (3) The exact-jump packet barrier (Lemma 9.15, Proposition 9.16).

**What was and was not checked.** Kernel: finite cores (31 pinned declarations, all resolve to the cited lines). Mechanical: the PDF builds on Hail with 0 undefined references/citations, 0 BibTeX warnings, 0 overfull boxes; five finite-check scripts exit 0. **Not checked by any human.** Cross-provider AI review is not independent human peer review. **Open:** primary-source checks of several classical citations (LEDGER outstanding items 3–6), the DEKKM typeset theorem numbering.

**Reproduction.** `python -B scripts/phase23_nonlinear_short_orbits.py` (about 2 s) and the other four scripts listed in `VERIFICATION.md`; the Lean build is described in the repository `README.md` and was not rerun for this candidate.
