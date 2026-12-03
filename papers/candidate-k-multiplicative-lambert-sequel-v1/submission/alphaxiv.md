# alphaXiv draft — NOT SUBMITTED

**DRAFT ONLY — NOT SUBMITTED / NOT SENT.** Setup and the 17-item owner checklist: [ALPHAXIV_SETUP.md](ALPHAXIV_SETUP.md).

**Title.** Exact Discrepancy Laws and Radix Dependence in Multiplicative Lambert Series

**Abstract.** See [abstract.txt](abstract.txt).

**Authors.** Christopher Anderson, Independent Researcher (no contact details beyond the repository issue tracker).

**Categories (proposed).** math.NT (primary).

**Keywords.** normal numbers; extreme discrepancy; multiplicative Lambert series; radix dependence; real Dirichlet characters; short intervals; disjunctive numbers; binary quadratic forms.

**MSC2020.** 11K16 (primary); 11N37, 11N25, 11E25, 11A63, 11B85.

**Relation to earlier work.** Sequel to Paper VI (alphaXiv record VI, *Disjunctive but Nonnormal Multiplicative Lambert Series*). Paper VI's principal theorem is restated in §1.1 and is not claimed as new.

**Links (pinned to commit `20df915da5b16ba7548c9eaa8d7c7234adaefd30`).** [Lean sources](https://github.com/eldernos/MathematicsResearch/tree/20df915da5b16ba7548c9eaa8d7c7234adaefd30/NormalityChecker) · [claim ledger](../LEDGER.md) · [verification record](../VERIFICATION.md).

**Verification scope.** Kernel-verified: the finite inequalities (deficit and far-shift lemmas, the sharp translation identity, the displaced term identity, finite far counts, the width inequality, the Markov tail, the exact multiplicative first-moment decomposition and the valuation step). Lean-supported paper proof: Theorems A and B and the window gap on all windows with `a > 7/12`. Paper proof with external input, **route-only** in this manuscript: almost-all windows, exact window constants, odd-order characters in windows, the zero-block barrier, binary forms and Euler's square. Conditional: Dirichlet GRH extensions and the digit hypothesis `(R_b)` for odd radices above the threshold. One unrefereed preprint (Matomäki–Radziwiłł II) is used, only in Theorem C(iii)(c). Finite checks are finite measurements only. **No asymptotic statement is formalized.**

**AI-use disclosure.** This manuscript was produced in an AI-assisted research project. Large language models proposed conjectures and proof strategies, wrote the proofs and the text, implemented the exact computations and Lean 4 formalizations, searched the literature and reviewed drafts across several model providers. The repository owner directed the project and is responsible for its release. The Lean kernel checked the declarations listed in the claim ledger. The written proofs, literature comparisons and priority statements have been checked only by AI models. They have not been checked by an independent human expert. Cross-provider AI review is not independent human peer review.

**Status.** Unreleased candidate. Do not post before the gates G1–G5 in [PRIORITY_AND_READINESS.md](../PRIORITY_AND_READINESS.md) are decided.
