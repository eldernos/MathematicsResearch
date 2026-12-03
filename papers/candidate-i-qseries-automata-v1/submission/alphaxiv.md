# alphaXiv draft — NOT SUBMITTED

**DRAFT ONLY — NOT SUBMITTED / NOT SENT.**

**Title.** Exact digit laws and arbitrary finite orders of normality for quadratic-exponent q-series

**Abstract.** See [abstract.txt](abstract.txt).

**Authors.** Christopher Anderson, Independent Researcher (author placeholder only; no contact details beyond the repository issue tracker).

**Categories (proposed).** math.NT (primary), math.CO, cs.FL.

**Keywords.** normal numbers; finite orders of normality; q-series; theta functions; finite-state dimension; residue automata; digit distributions.

**MSC2020.** 11K16 (primary); 11A63, 11B85, 68Q45, 05A05.

**Links (pinned to commit `b4c8865f9730b58d84492848d8964e804d87f74b`).** [Lean sources](https://github.com/eldernos/MathematicsResearch/tree/b4c8865f9730b58d84492848d8964e804d87f74b/NormalityChecker) · [replay scripts](https://github.com/eldernos/MathematicsResearch/tree/b4c8865f9730b58d84492848d8964e804d87f74b/scripts) · [claim ledger](../LEDGER.md) · [verification record](../VERIFICATION.md).

**Verification scope.** Kernel-verified: the finite oriented-site statements in `NormalityChecker/ArithmeticSynthesis.lean` (ceiling `b^k <= d + 1`, sharp head cycle and word uniformity, the denominator-5 theta law, the triangular–pentagonal tables and the `9/16` rectangle maximum). Paper proof: the transfer from the automaton to the infinite series, Theorems A–C, the Jacobi dilation construction and the discrepancy formulas. External input: the block-entropy characterization of finite-state dimension (Bourke–Hitchcock–Vinodchandran 2005), whose finite-alphabet normalization has not been rechecked against the publisher's text. Finite certificates: exact replays and finite digit prefixes; these are finite measurements only. The `5/9` pair is a Paper proof with a Finite certificate and is not Lean-checked.

**AI-use disclosure.** This manuscript was produced in an AI-assisted research project. Large language models proposed conjectures and proof strategies, wrote the proofs and the text, implemented the exact computations and Lean 4 formalizations, searched the literature and reviewed drafts across several model providers. The repository owner directed the project and is responsible for its release. The Lean kernel checked the declarations listed in the verification map. The written proofs, literature comparisons and priority statements have been checked only by AI models from different providers. They have not been checked by an independent human expert. Cross-model review is not peer review.

**Status.** Unreleased candidate. Do not post before the gates G1–G4 in [PRIORITY_AND_READINESS.md](../PRIORITY_AND_READINESS.md) are resolved.
