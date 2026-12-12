# A sharp lower bound for the gap from maximal discrepancy of radix orbits, with applications to π and log 2

For each integer base *b* ≥ 2, let *D*<sub>*N*</sub>(*x*; *b*) be the supremum, over half-open intervals in [0, 1), of the absolute difference between the proportion of the first *N* radix tails in the interval and its length. The tails are the fractional parts of *b*<sup>*n*</sup>*x* for 0 ≤ *n* < *N*. Suppose that for every finite prime set *S* and every ε > 0, all sufficiently large positive *S*-smooth denominators *q* satisfy |*x* − *p*/*q*| > *q*<sup>−1−ε</sup> for every integer *p*. Theorem 1 proves, with natural logarithms,

```math
R_N(x;b)=\frac{N(1-D_N(x;b))}{(\log N)^2}\longrightarrow+\infty.
```

**Kernel-verified.** The unconditional implication also applies to each nonconstant rational-affine image of *x*. The paper includes classical corollaries for finite irrationality exponent and algebraic irrationality. [Manuscript, Theorem 1 and §§2–3](paper.pdf) · [Lean bridge](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean)

- **Theorem 2 · Kernel-verified with External input.** The same all-base limit holds for *u*π + *v* and *u* log *s* + *v*, with rational parameters, *u* ≠ 0 and *s* positive and different from 1. The closed compositions import Yin-Kai Yu’s and Shawn Krisman’s pinned proofs from unrefereed AI-assisted December 2026 preprints. [Lean π composition](../../scripts/phase61_lean_compositions/pi_composition/Phase61PiComposition.lean) · [Lean logarithm composition](../../scripts/phase61_lean_compositions/log_composition/Phase61LogComposition.lean)
- **Theorem 3 · Kernel-verified.** For every positive nondecreasing *G* tending to infinity, a transcendental witness satisfies the smooth and ordinary exponent-two bounds and has *D*<sub>*N*</sub> → 1 and *R*<sub>*N*</sub> = *o*(*G*(*N*)) along all prefixes in bases 2 and 16. Theorem 1 gives divergence of *R*<sub>*N*</sub> in every base, and Dirichlet’s theorem completes the ordinary exponent equality. [Lean sharpness](../../NormalityChecker/Phase61DiscrepancySharpness.lean)
- **Theorem 4 · Paper proof.** Almost every draw from the sparse product measure satisfies the full two-sided finite-prime Ridout bounds, with overlapping prime sets and unreduced fractions. The same draw has *R*<sub>*N*</sub> → ∞ in every integer base and both all-prefix upper sharpness limits in every power-of-two base. [Manuscript, §4](paper.pdf) · [Phase 61 proof](../../notes/phase61/w1-p1-sharpness-twosided-astra.md)

**Open.** A strict ceiling for the lower-limit discrepancy of π or log 2 in a specified base remains open, as does simultaneous all-base concentration at discrepancy 1 under ordinary exponent 2. Concentration at discrepancy 1 in non-power-of-two bases remains open for this measure.

The package is unreleased and pending independent R3 paper referees. Cross-model review is not independent human peer review. [Verification and SHA-256 record](VERIFICATION.md) · [Machine-readable metadata](metadata.toml) · [Finite checker](independent_check.py) · [AI Track metadata](ALPHAXIV_METADATA.md) · [Release decision](RELEASE_DECISION.md)
