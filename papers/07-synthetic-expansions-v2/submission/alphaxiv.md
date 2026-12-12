# alphaXiv draft (NEW VERSION of record VII) — NOT SUBMITTED

**DRAFT ONLY — NOT SUBMITTED / NOT SENT.** Setup and the 17-item owner checklist: [ALPHAXIV_SETUP.md](ALPHAXIV_SETUP.md). Route: `new_version_of` the existing record `https://www.alphaxiv.org/abs/2611.synthetic-arithmetic-expansions-prescribed-discrepancy`.

**Title.** Synthetic Arithmetic Expansions and Prescribed Discrepancy

**Abstract.** See [abstract.txt](abstract.txt) (247 words, matching the PDF abstract).

**Authors.** Christopher Anderson, Independent Researcher.

**Categories (proposed).** math.NT (primary), math.DS (cross-list).

**MSC2020.** 11K16 (primary); 11K38, 11L07, 11J81, 37A44, 11A63.

**Version note (proposed text).** Version 2.0 replaces version 1.0. New: for odd `p ∤ b`, discrepancy rates `O_P((log log N)^{-d/(d-1)})` for every nonconstant rational polynomial `P` of total degree `r < d` in numbers `C(b,p,s_a,d)` with distinct positive integer orders `s_a`, improved to `O_P(N^{-η_P})` when the maximal weighted degree is attained by a unique monomial of ordinary degree one (Theorem D, Lemma 7.23, Theorem 7.24); the boundary `d = r` for odd `p` and integer `s ≥ 1` (Theorem F, §9: tight depth, denominator-only and exact-jump packet barriers, absorption at `d = 2`); irrationality of `C(b,p,s,2)²` for odd `p` and integer `1 ≤ s < (390/449) t log b` via Dietmann–Elsholtz–Kalmynin–Konyagin–Maynard Theorem 1; the innovation law on both residue classes of `p` modulo 4 (for odd `p` and integer `s ≥ 1`); and a conditional cubic irrationality criterion (Proposition 9.18). All-prime polynomial normality and irrationality exponents from an earlier draft live in the companion manuscript *All-Prime Polynomial Normality and Optimal Irrationality Exponents* (Paper XII, unreleased). Several statements of version 1.0 are strengthened; none is retracted (in particular, v1.0's archived Freezing Lemma `lem:freeze` was unaffected).

**Links.** Pin to the commit chosen by the owner (v2.0 has no release tag yet): manuscript, [claim ledger](../LEDGER.md), [verification map](../VERIFICATION.md), [changes](../CHANGES.md). Lean pins: [`e4809cf…`](https://github.com/eldernos/MathematicsResearch/tree/e4809cf561573aef588e6ffc491a35cdb79fd9ec/NormalityChecker), [`c2c9da6…`](https://github.com/eldernos/MathematicsResearch/tree/c2c9da683666b3b9368e5d4b5cb858caccf528f5/NormalityChecker), [`347ec3f…`](https://github.com/eldernos/MathematicsResearch/tree/347ec3fe631a3e7ab2ae25d53508a3a4c9ea9fa8/NormalityChecker).

**Verification scope.** Uses the project's seven official evidence labels:
- **Kernel-verified:** Theorems A / 4.5, 4.2, 2.6; Proposition 4.1; Lemmas 4.3, 5.1 (31 pinned Lean link occurrences / 29 distinct targets, all resolve).
- **Lean-supported paper proof:** named finite algebraic/combinatorial cores only (see [VERIFICATION.md](../VERIFICATION.md)).
- **Paper proof:** all analytic steps in the upgraded §7 analysis and §§2.1, 9 (exponential-sum estimates beyond the kernel-verified fixed-support Lemma 4.3, small-ball estimates, base-uniform short-orbit bound Lemma 2.7, polynomial normality beyond the kernel-verified linear switch Theorem A / 4.5, rates, and Diophantine statements).
- **Finite certificate:** Proposition 7.17 net certificate (`scripts/phase21_nonlinear.py`); exact check scripts listed in [VERIFICATION.md](../VERIFICATION.md) (finite digit counts are finite measurements only).
- **External input:** Titchmarsh Theorem 5.13, p. 107 ($q \ge 4$; $q = 3$ is Lemma 7.6); Dietmann–Elsholtz–Kalmynin–Konyagin–Maynard Theorem 1 (accepted manuscript checked; paywalled OUP typeset PDF page not visually opened); Selberg–Delange with Legendre twists; Landau, Hooley, Bambah–Chowla, Wooley, DHL, Ghidelli.
- **Conditional:** cubic irrationality criterion (Proposition 9.18).
- **Open:** Questions 10.1–10.4, including normality of `ξ³` and `C(b,p,s,2)²` and irrationality of `ξ³`.

**AI-use disclosure.** This manuscript was produced in an AI-assisted research project. Large language models proposed conjectures and proof strategies, wrote the proofs and the text, implemented exact computations and Lean 4 formalizations, searched the literature and reviewed drafts across several model providers. The repository owner directed the project and is responsible for its release. The Lean kernel checked the declarations listed in the verification map. The written proofs, literature comparisons and priority statements have been checked only by AI models. They have not been checked by an independent human expert. Cross-provider AI review is not independent human peer review.

**Status.** Unreleased candidate. Gate G3 (independent human read of §§7.5–7.9) is **Open (unscheduled)**. Do not post before gates G3–G5 in [PRIORITY_AND_READINESS.md](../PRIORITY_AND_READINESS.md) are decided by the owner.
