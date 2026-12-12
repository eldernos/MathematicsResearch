> **STATUS: HELD PENDING HUMAN GATES — DO NOT UPLOAD.**
> This draft is prepared for owner review only. Candidate O is an **unreleased candidate** (`license = "pending"`). Do not submit to alphaXiv or arXiv until all four human gates in `../PRIORITY_AND_READINESS.md` are cleared: (1) systematic MathSciNet/zbMATH search, (2) independent human specialist reading of the hand proofs (seam analysis, hit table, exceptional lengths, uniqueness/oscillations), (3) bibliography spot-checks against original printings, and (4) owner release and license decision.

# Exact Binary Word Coverage of the Cube of Euler's Product

**Authors:** Christopher Anderson (Independent Researcher)

**Version:** 1.0 (unreleased candidate — HELD PENDING HUMAN GATES), 12 December 2026

**Categories:** math.NT (primary); math.CO (secondary)

**Keywords:** Euler product; Jacobi cube identity; binary expansion; disjunctive number; word coverage; triangular numbers; two's complement; Lean 4

**MSC2020:** 11A63 (primary); 11K16, 11B85, 11F20, 33D15 (secondary)

## Abstract

Let $X = (\prod_{n \ge 1} (1 - 2^{-n}))^3 = 0.0240845\ldots$, the cube of Euler's product at $q = 1/2$, and let $T_n = n(n+1)/2$. For every integer $L \ge 5$, we determine exactly the least prefix length $N_{\min}(L)$ such that every binary word of length $L$ occurs in the first $N_{\min}(L)$ fractional binary digits of $X$. We show that $N_{\min}(L) = T_{2^L - 10} - 2$ except on an explicit set of exceptional lengths $L = 8, 15, 17, 30, 32, 34, 36, 61, 63, \ldots$ (with lower density $1/8$ and upper density $1/5$ in the integers), where $N_{\min}(L) = T_{2^L - 18} - 2$. For every $L \ge 5$, a unique word $W(L)$ ($2^{L-1} - 9$ when $L$ is exceptional, $2^{L-1} - 5$ otherwise) is absent from the first $N_{\min}(L) - 1$ digits and first ends at $N_{\min}(L)$. For $L = 8$, all $256$ bytes occur by digit $28{,}439$, with $01110111$ completing last. Via Jacobi's cube identity, the binary expansion after digit $1$ concatenates $n$-bit two's-complement blocks of $2n$ (even $n$) and $-(2n+1)$ (odd $n$). Consequently, the largest covered width $U(N)$ satisfies $U(N) = \frac{1}{2}\log_2 N + O(1)$ with oscillation limits $\pm 1/2$, and $X$ is disjunctive and irrational. The exact coverage equivalence for $X$ is kernel-verified in Lean 4 (standard axioms only), while the missing-word theorem is kernel-verified for the triangular series and transfers to $X$ via the verified identity; uniqueness of $W(L)$, exceptional-length densities, oscillations, and disjunctivity/irrationality are written deductions. Independent human specialist review is outstanding.

## Source and verification

- Manuscript packet (`paper.pdf`, `paper.tex`, `VERIFICATION.md`, `LEDGER.md`, `PRIORITY_AND_READINESS.md`, `CHANGES.md`, `independent_check.py`): `papers/candidate-o-euler-cube-coverage-v1/` (unreleased candidate; commit/tag to be finalized upon release).
- Lean declarations (pinned to commit `3a5340bcc04018353848c9b7a4bef005eb28b91f`, byte-identical to Phase 48 Hail full-gate commit `fe205b578969a0dc7b1fb1749f0754317263a1cc`):
  - [`eulerCube2_product_coverage_exact`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/JacobiTripleProduct.lean#L2544) (exact coverage equivalence for the actual infinite product $X = E_2^3$, $L \ge 5$)
  - [`jacobi_triple_product`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/JacobiTripleProduct.lean#L2441), [`jacobi_cube_identity`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/JacobiTripleProduct.lean#L2452), [`eulerProduct_cube_eq_eulerCubeSum`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/JacobiTripleProduct.lean#L2521)
  - [`eulerCube2_coverage_exact`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1369), [`eulerCube2_coverage_exact_iff_wordAt`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1388)
  - [`eulerCube2_exact_missing_word`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1338), [`eulerCube2_coverage_upper_of_typeA`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1030), [`no_typeA_five_to_seven`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1243), [`eulerCube2_typeA_exclusion`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1057)
  - [`eulerCube2_coverage_exact_small`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1250), [`eulerCube2_exact_controls`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1395)
  - [`eulerCube2_coverage_sharp_bounds`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1476), [`eulerCube2_coverage_rate`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerCubeCoverage.lean#L1582)
  - [`eulerCube_discrepancy_tendsto_one`](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/EulerPentagonal.lean#L464)
- Finite certificate: `python3 -I -B papers/candidate-o-euler-cube-coverage-v1/independent_check.py` (standard library only, exact integer/`Fraction` arithmetic, zero floats, zero `assert`, 933,320 checks, byte-identical output under `-O`).

## Verification scope

Lean 4 (standard axioms `propext`, `Classical.choice`, `Quot.sound` only, zero external analytic inputs) kernel-verifies the exact binary word-coverage equivalence for the actual infinite product $X = (\prod_{j \ge 0}(1 - 2^{-(j+1)}))^3$ for all $L \ge 5$ (`eulerCube2_product_coverage_exact`), Jacobi's triple product and cube identities (`jacobi_triple_product`, `jacobi_cube_identity`, `eulerProduct_cube_eq_eulerCubeSum`), the series-form exact coverage and missing-word theorems (`eulerCube2_coverage_exact`, `eulerCube2_exact_missing_word`), the small-width thresholds $L = 1, \dots, 7$ (`eulerCube2_coverage_exact_small`), the controls at $L = 5, 8, 10, 15$ (`eulerCube2_exact_controls`), and the sharp logarithmic bounds and $1/2$ growth rate for `eulerCubeSum 2` (`eulerCube2_coverage_sharp_bounds`, `eulerCube2_coverage_rate`). The independent hand proof in Sections 2–7 uses Jacobi's triple product as an external input; mechanical equivalence between the hand proof and Lean proof has not been checked. Uniqueness of the last word $W(L)$ (one-window deduction from the verified coverage and missing-word theorems), the parametrization and $1/8, 1/5$ densities of exceptional lengths, the $\pm 1/2$ oscillation limits and attainment of $+1/2$ at $N = 2^{2L-1}$, and the deductions of disjunctivity and irrationality from coverage are written proofs (not Lean declarations). Independent human specialist review and MathSciNet/zbMATH search remain outstanding.

## Use of AI tools

This manuscript was produced in an AI-assisted research project. Large language models proposed conjectures and proof strategies, wrote the proofs and the text, implemented the exact computations and Lean 4 formalizations, searched the literature and reviewed drafts across several model providers. The repository owner directed the project and is responsible for its release. The Lean kernel checked the declarations listed in the verification map. The written proofs, literature comparisons and priority statements have been checked only by AI models from different providers. They have not been checked by an independent human expert. Cross-model review is not peer review.

## Licence

**Pending owner decision** (unreleased candidate; copyright 2026 Christopher Anderson). Select final license only after owner release approval.
