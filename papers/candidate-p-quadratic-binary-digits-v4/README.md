<!-- BEGIN SUPERSEDED -->
> **Superseded.** This directory keeps version 4.0 of *Binary Digit Counts of Quadratic and Higher-Degree Algebraic Numbers*, unchanged apart from this notice, so that links into it from posted-version records, preprints and closed phase notes stay valid. The newest version is in [candidate-p-quadratic-binary-digits-v7](../candidate-p-quadratic-binary-digits-v7) (version 7.0). All versions are listed in the [manuscript directories](../DIRECTORIES.md).
<!-- END SUPERSEDED -->

# Binary digit counts, version 4

Let *Cₑ(N; x)* count the bit *e* among the first *N* fractional binary digits of *x*. For *x* = √2 or φ = (1 + √5)/2, **both counts eventually exceed √(23N/10)**. Lean 4 verifies this implication with `RidoutDyadic(x)` as its only arithmetic hypothesis. Ridout's theorem supplies that hypothesis for the actual numbers. The normalized constant √(23/10) > 1.516575 improves the earlier A16 threshold √(1118609/500000) ≈ 1.49573. [Manuscript](paper.pdf) · [LaTeX source](paper.tex) · [Phase 56 declarations](../../NormalityChecker/Phase56Quadratic2320.lean) · [Kernel replay and axiom audit](../../notes/phase56/w2-lean-2320-closure-sol.md)

## A second-order bound for ones

**Paper proof, zero external inputs.** For each of √2 and φ, the one-count exceeds its Abel-scale baseline by order *N*¹⁄¹⁰ along a subsequence. Put *c* = √(8/π). Then

```math
\limsup_{N\to\infty}\frac{C_1(N;x)-c\sqrt N}{N^{1/10}}
\ge \frac{(40\sqrt3)^{-4/5}}{6c\,2^{3/5}}>\frac1{480}.
```

Positive integral carries turn a bound on the excess count into an upper bound on the absolute ordered-pair defect. The defect lower bound under saturation then gives the displayed constant. The positivity proof covers the one-counts of the original expansions. [Proof](../../notes/phase56/w2-ex-quad-rescaling-astra.md) · [Proof review and constants](../../notes/phase56/r2-ex-quad-review-grok.md)

**Conditional · Paper proof with Finite certificate.** Along a subsequence attaining a finite lower limit for *C₁/√N*, suppose every fixed interior interval of rescaled positions has lower density at least 9/100 of distinct columns with at most one ordered pair. Then that lower limit exceeds *c*. The numerical implication uses the 435-leaf mass bound. Establishing the required density along an actual root remains **Open**. [Derivation and hypothesis](../../notes/phase56/w2-ex-quad-rescaling-astra.md)

## Further results

- **Paper proof with Finite certificate and External input.** For every real quadratic algebraic integer, both digits satisfy liminf *Cₑ/√N* > √585561/500. The phase 55 certificate gives the mass bound and Ridout gives gap spacing. [Mass certificate](../../notes/phase55/w2-hail-engine-sol.md) · [Companion additive-basis paper](../candidate-q-additive-bases-v4/paper.pdf)
- **Paper proof with External input.** For a fixed integer base *b* ≥ 2, let *D*<sub>*N*</sub> be the normalized extreme interval discrepancy of the first *N* fractional parts of *bʲx*, starting at *j* = 0. For a real algebraic irrational *x* of degree *d*, put *G*<sub>*N*</sub> = 1 − *D*<sub>*N*</sub>. Ridout gives the first limit below. The second uses the separated hits in the manuscript and Bugeaud–Evertse, Corollary 5.2. [Proof and normalization](../../notes/phase56/w1-allbase-discrepancy-astra.md) · [Corollary 5.2](https://arxiv.org/pdf/0709.1560v1#page=9)

  ```math
  \frac{N G_N}{(\log N)^2}\to+\infty,\qquad
  \liminf_{N\to\infty}\frac{N G_N\sqrt{\log\log N}}{(\log N)^{5/2}}
  \ge \frac{1}{16\sqrt{2^{35}\log(6d)}\,\log b}.
  ```
- **Ternary companions.** Middle trits of twice a number are exactly its doubling carry flips. Upward and downward flips select alternating outer trits in the input. At two cuts, square residues exclude at least 38, 63, 80 and 15 suffixes of the specified nine-trit dictionary for φ, √2, √5 and √8, respectively, at depths *n* ≥ 14. The suffix counts have a **Finite certificate**. Every-digit recurrence in the actual ternary expansion of √2 (OB-02) remains **Open**. [Carry and residue proofs](../../notes/phase56/w2-ex-ternary-norm-carry-sol.md)

This unregistered internal draft has had zero external submissions. Cross-model review is not independent human peer review. [Verification and exact checker](VERIFICATION.md) · [Priority and mandatory review](PRIORITY_AND_READINESS.md) · [Metadata](metadata.toml) · [Version 3](../candidate-p-quadratic-binary-digits-v3/README.md)
