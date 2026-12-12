# Reviewer packet

Lower bounds for the number of ones in binary expansions of quadratic irrationals  
Christopher Anderson · Independent Researcher · Unreleased candidate 1.0

[Full proof and certificate](../paper.pdf) · [TeX](../paper.tex) · [Reproduction and source pins](../VERIFICATION.md) · [Checker](../independent_check.py) · [Comparisons](../LEDGER.md)

Let x′ < x solve X² − sX + p = 0 with s,p integers and the polynomial irreducible over the rationals. Let S(N) count ones at fractional positions 1 through N of x. **Theorem A** gives S(N) > √(23N/10) for all sufficiently large N. **Theorem B** gives S(N) > √(8N/π) + N^(1/10)/480 at arbitrarily large N. Both are **Lean-supported paper proof** in this presentation. Formal family results are **Kernel-verified**. No external number-theoretic theorem enters the proof.

## Proof outline

1. Translating by the floor gives y² + By = C with B,C positive integers. The two conjugate fractional expansions are complementary. Tails of the product series are positive integers. Parity and summation control the total absolute deviation from two of the ordered representation counts by three times their signed excess plus O(S(N)+1).
2. At any sequence violating A, scaled pair measures of mass 23/20 dominate length asymptotically on every subinterval of [0,1]. Pass to a limit in 272 Fourier modes. The modulus of a sum mode is a difference cosine moment. The 24 rows of Appendix A make the resulting inequalities inconsistent. Run `python -I -B papers/candidate-p-quadratic-binary-ones-short-v1/independent_check.py` with the printed data in place.
3. Failure of B gives an upper envelope for every prefix, with a bounded allowance for early cuts. Integrating the triangular pair count twice yields L(N) ≤ (6√(8/π)/480)N^(3/5) + O(√N), so L(N) = o(N). Here L is the absolute deviation summed through N.
4. Under this last hypothesis Abel summation, the Gaussian integral and polynomial approximation give S(N) ~ √(8N/π). Orthogonality on the circle forces squared deviation at least 19N/10 infinitely often. A repeated shift creates a column with at least three ordered pairs. Cauchy–Schwarz bounds the mass in large columns, leaving enough energy to force L(2N) ≥ (40√3)^(−4/5) N^(3/5) on those cuts. This contradicts the upper bound at 2N. All analytic details are in §§5–6.

## Requested checks

Check the sign of both Fourier projections, arc endpoints and interpolation budget in A. For B check the doubled argument, the single diagonal case and the eventual-to-saturation implication. For both, check the distinction between Dubickas’s leading digit convention and these fractional cuts. Independent human specialist review remains outstanding. Cross-model review is not independent human peer review.
