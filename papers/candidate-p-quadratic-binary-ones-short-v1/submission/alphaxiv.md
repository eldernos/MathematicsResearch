# Lower bounds for the number of ones in binary expansions of quadratic irrationals

Christopher Anderson · Independent Researcher · Unreleased candidate 1.0

Let $x$ be the larger real root of an irreducible monic quadratic over the integers, for example $\sqrt{2}$ or $(1+\sqrt{5})/2$. Write $C_1(N;x)$ for the number of ones in fractional binary positions 1 through $N$. We prove $C_1(N;x)>\sqrt{23N/10}$ for all sufficiently large $N$. For infinitely many $N$ we prove $C_1(N;x)>\sqrt{8N/\pi}+N^{1/10}/480$. The latter addition grows without bound and becomes negligible after division by $\sqrt N$. Positive integral carries control the number of ordered pairs of occupied positions whose sum lies in an interval. A finite Fourier test gives the eventual bound. For the second theorem, failure would force almost every sum to have exactly two representations. A Fourier energy estimate and a bound on intersections of representation sets force a larger total deviation than this failure permits. Neither conclusion gives a positive lower density of ones.

**Categories**  Mathematics → Number Theory (`math.NT`)  
**Suggested slug**  `quadratic-binary-ones` (verified HTTP 404 / available on 12 December 2026)  
**Keywords**  binary expansion, quadratic irrational, digit counts, square root of two, golden ratio, additive representations, Lean 4  
**MSC 2020**  11A63 (primary); 11K16, 11B13 (secondary)

## Source and scope

[Local manuscript](../paper.tex) · [Verification map](../VERIFICATION.md) · [Formal source for A](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/Phase58AllRadixQuadratic.lean#L1320) · [Formal source for B (irreducible polynomial)](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/Phase58SaturationEndpoint.lean#L1801) · [Formal source for B (family)](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/Phase58SaturationEndpoint.lean#L1788) · [Strict excess](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/NormalityChecker/Phase58SaturationEndpoint.lean#L1768) · [Verification receipt](https://github.com/eldernos/MathematicsResearch/blob/3a5340bcc04018353848c9b7a4bef005eb28b91f/notes/phase58/verification.md)

Both displayed conclusions have Lean-supported paper proofs. The linked kernel-verified declarations give the paired family bounds. The paper translates the count convention, specializes the constants and gives a separate finite Fourier calculation. The new manuscript and map await a release commit. The source pins above are for the formal mathematics.

## Use of AI tools

This manuscript was produced in an AI-assisted research project. Large language models proposed conjectures and proof strategies, wrote the proofs and the text, implemented the exact computations and Lean 4 formalizations, searched the literature and reviewed drafts across several model providers. The repository owner directed the project and is responsible for its release. The Lean kernel checked the declarations listed in the verification map. The written proofs, literature comparisons and priority statements have not been checked by an independent human expert. Cross-model review is not independent human peer review.
