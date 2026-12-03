# alphaXiv draft (NEW VERSION of record VII) — NOT SUBMITTED

**DRAFT ONLY — NOT SUBMITTED / NOT SENT.** Setup and the 17-item owner checklist: [ALPHAXIV_SETUP.md](ALPHAXIV_SETUP.md). Route: `new_version_of` the existing record `https://www.alphaxiv.org/abs/2611.synthetic-arithmetic-expansions-prescribed-discrepancy`.

**Title.** Synthetic Arithmetic Expansions and Prescribed Discrepancy

**Abstract.** See [abstract.txt](abstract.txt).

**Authors.** Christopher Anderson, Independent Researcher.

**Categories (proposed).** math.NT (primary), math.DS (cross-list).

**MSC2020.** 11K16 (primary); 11K38, 11L07, 11J81, 37A44, 11A63.

**Version note (proposed text).** Version 2.0 replaces version 1.0. New: rates for rational polynomials of total degree `r < d` in several orders (Theorem D, Lemma 7.23, Theorem 7.24); the boundary `d = r` (packet barrier, denominator data cannot determine digits); irrationality of `C(b,p,s,2)²` for `s < (390/449) t log b` via a theorem of Dietmann–Elsholtz–Kalmynin–Konyagin–Maynard; the innovation law on both residue classes of `p` modulo 4; a conditional cubic irrationality criterion. The all-prime polynomial normality and irrationality-exponent results of an earlier draft moved to the companion manuscript *All-Prime Polynomial Normality and Optimal Irrationality Exponents* (unreleased). Several statements of version 1.0 are strengthened; none is retracted.

**Links.** Pin to the commit chosen by the owner (v2.0 has no release tag yet): manuscript, [claim ledger](../LEDGER.md), [verification map](../VERIFICATION.md), [changes](../CHANGES.md). Lean pins: [`e4809cf…`](https://github.com/eldernos/MathematicsResearch/tree/e4809cf561573aef588e6ffc491a35cdb79fd9ec/NormalityChecker), [`c2c9da6…`](https://github.com/eldernos/MathematicsResearch/tree/c2c9da683666b3b9368e5d4b5cb858caccf528f5/NormalityChecker), [`347ec3f…`](https://github.com/eldernos/MathematicsResearch/tree/347ec3fe631a3e7ab2ae25d53508a3a4c9ea9fa8/NormalityChecker).

**Verification scope.** Kernel-verified: the finite cores named in the verification map (31 pinned declarations, all resolve). Paper proof: every exponential-sum estimate, small-ball estimate, short-orbit bound, rate and Diophantine statement. External input: Dietmann–Elsholtz–Kalmynin–Konyagin–Maynard Theorem 1 (the typeset numbering is unverified); Selberg–Delange with Legendre twists. Conditional: the cubic irrationality criterion (Proposition 9.18). Open: normality of `ξ³` and of `C(b,p,s,2)²`. Finite checks are finite measurements only.

**AI-use disclosure.** This manuscript was produced in an AI-assisted research project. Large language models proposed conjectures and proof strategies, wrote the proofs and the text, implemented exact computations and Lean 4 formalizations, searched the literature and reviewed drafts across several model providers. The repository owner directed the project and is responsible for its release. The Lean kernel checked the declarations listed in the verification map. The written proofs, literature comparisons and priority statements have been checked only by AI models. They have not been checked by an independent human expert. Cross-provider AI review is not independent human peer review.

**Status.** Unreleased candidate. Do not post before gates G3–G5 in [PRIORITY_AND_READINESS.md](../PRIORITY_AND_READINESS.md) are decided.
