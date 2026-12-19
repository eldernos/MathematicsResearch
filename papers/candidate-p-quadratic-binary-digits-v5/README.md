<!-- BEGIN SUPERSEDED -->
> **Superseded.** This directory keeps version 5.0 of *Binary Digit Counts of Quadratic and Higher-Degree Algebraic Numbers*, unchanged apart from this notice, so that links into it from posted-version records, preprints and closed phase notes stay valid. The newest version is in [candidate-p-quadratic-binary-digits-v7](../candidate-p-quadratic-binary-digits-v7) (version 7.0). All versions are listed in the [manuscript directories](../DIRECTORIES.md).
<!-- END SUPERSEDED -->

# Binary digit counts, version 5

Let *Cₑ(N; x)* count the bit *e* among the first *N* fractional binary digits of *x*. For *x* = √2 or φ = (1 + √5)/2, **both counts eventually exceed √(23N/10)**. Lean 4 verifies this implication with `RidoutDyadic(x)` as its only arithmetic hypothesis, and Ridout's theorem supplies that hypothesis for the actual numbers. Version 5 adds the Phase 57 family, higher-radix and ternary results below. [Manuscript](paper.pdf) · [LaTeX source](paper.tex) · [Phase 56 declarations](../../NormalityChecker/Phase56Quadratic2320.lean) · [Phase 57 family declarations](../../NormalityChecker/Phase57QuadraticFamily.lean) · [Phase 57 ternary declarations](../../NormalityChecker/Phase57TernaryCarry.lean)

## A family theorem in Lean, with no external input

**Kernel-verified, zero external inputs.** Let *x′* < *x* be the real roots of 2ʳ*X*² − *sX* + *p* with integers *s*, *p*, *r* ≥ 0 and *x* irrational. This covers every monic real irreducible integer quadratic, such as √*m* for every nonsquare *m* ≥ 2, and every such quadratic with leading coefficient a power of two. Put *c* = √(8/π). For every *c*₁ < *c*, infinitely many *N* satisfy both *c*₁√*N* < *C*₁(*N*; *x*) and *c*₁√*N* < *C*₀(*N*; *x′*). In base four, the count of nonzero digits of *x* and the count of digits of *x′* different from 3 each exceed (*c* + 17/200)/√2 · √*N* for infinitely many *N*; this coefficient exceeds 1.1884. [Statements and receipt](../../notes/phase57/w3-lean-quad-family-sol.md) · [Wave I proof](../../notes/phase57/w1-b-quad-family-sol.md)

## A second-order bound across the family

**Paper proof, zero external inputs.** For the ones of *x* and the zeros of *x′*,

```math
\limsup_{N\to\infty}\frac{C_1(N;x)-c\sqrt N}{N^{1/10}}
\ge \frac{(40\sqrt3)^{-4/5}}{6c\,2^{3/5}}>\frac1{480},
```

and the same bound holds for *C*₀(*N*; *x′*). Phase 56 proved it for the ones of √2 and φ. The Lean module proves the normalization, the carry bounds and the reduction of this bound to one named analytic endpoint, `SaturationEndpoint`, whose proof remains on paper. The zeros of the larger root *x* and odd leading coefficients are **Open**. [Proof](../../notes/phase57/w1-b-quad-family-sol.md) · [Phase 56 source](../../notes/phase56/w2-ex-quad-rescaling-astra.md)

**Conditional · Paper proof with Finite certificate.** Along a subsequence attaining a finite lower limit for *C*₁/√*N*, suppose every fixed interior interval of rescaled positions has lower density at least 9/100 of distinct columns with at most one ordered pair. Then that lower limit exceeds *c*. Establishing the density along an actual root remains **Open**. [Derivation](../../notes/phase56/w2-ex-quad-rescaling-astra.md)

## Higher radices

**Paper proof, zero external inputs.** Let *Aₖ*(*N*; *x*) count nonzero digits among the first *N* base-2ᵏ digits of *x*, for a monic larger root. Aligned grouping gives the excess *K*₀ *k*<sup>−9/10</sup> on the scale *N*¹⁄¹⁰ above (*c*/√*k*) √*N*. An empty-run charge gives, for all *k* ≥ 2 and *L* ≥ 1,

```math
\limsup_{N\to\infty}\frac{A_k(N;x)}{\sqrt N}\ge 2\sqrt{\frac{K_{k,L}}{\pi}},\qquad
K_{k,L}=\frac{2k}{2k+L-3+(k^2-2k+3)\,2^{-L}}.
```

The coefficient is at least 2√(8/(7π)) > 1.2062 in base four and 2√(12/(13π)) > 1.0841 in base eight. Since *K*<sub>*k*,2</sub> = 8*k*/(*k*² + 6*k* − 1) > 2/*k*, it strictly exceeds √(8/(π*k*)) for every *k* ≥ 2. Only the weaker base-four constant above is in Lean. [Proof](../../notes/phase57/w2-ex-quad-ab-astra.md)

## Further results

- **Paper proof with Finite certificate and External input.** For every real quadratic algebraic integer, both digits satisfy liminf *Cₑ/√N* > √585561/500. The phase 55 certificate gives the mass bound and Ridout gives gap spacing. [Mass certificate](../../notes/phase55/w2-hail-engine-sol.md) · [Companion additive-basis paper](../candidate-q-additive-bases-v4/paper.pdf)
- **Paper proof with External input.** For a fixed integer base *b* ≥ 2, let *D*<sub>*N*</sub> be the normalized extreme interval discrepancy of the first *N* fractional parts of *bʲx*, starting at *j* = 0. For a real algebraic irrational *x* of degree *d*, put *G*<sub>*N*</sub> = 1 − *D*<sub>*N*</sub>. Ridout gives the first limit below. The second uses the separated hits in the manuscript and Bugeaud–Evertse, Corollary 5.2. [Proof and normalization](../../notes/phase56/w1-allbase-discrepancy-astra.md) · [Corollary 5.2](https://arxiv.org/pdf/0709.1560v1#page=9)

  ```math
  \frac{N G_N}{(\log N)^2}\to+\infty,\qquad
  \liminf_{N\to\infty}\frac{N G_N\sqrt{\log\log N}}{(\log N)^{5/2}}
  \ge \frac{1}{16\sqrt{2^{35}\log(6d)}\,\log b}.
  ```
- **Ternary, Kernel-verified implications.** An aligned 102 in 2*x* pulls back to 012 or 201 in *x*, and 120 to 021 or 210. For every power of two 2ᵏ with *k* ≥ 3, a block of 2ᵏ⁻¹ ones in 2ᵏ*x* places every trit within that many starts of *x*; 111 in 8*x* suffices at *k* = 3, and 11 does not. For √5, a residue (*P*² mod 3ᵐ)/3ᵐ in [4/81, 1/2] at any cut *m* ≥ 4 forces a 1 among the next two trits. The antecedents are not known to recur in √2, φ, √5 or √8. [Lean receipt](../../notes/phase57/w3-lean-ternary-sol.md)
- **Ternary, Paper proof with Finite certificate.** Synchronized two-trit square-residue tests from a genuine anchor pass at most two outer words of each length, and a period-eight integral carry leaves at most one. A base-nine pair coefficient 27/34 is **Conditional** on eventual omission of the trit 1. Every-digit recurrence in the actual ternary expansion of √2 (OB-02) remains **Open**. [Proofs](../../notes/phase57/w2-ex-quad-ab-astra.md) · [Phase 56 carry and residue proofs](../../notes/phase56/w2-ex-ternary-norm-carry-sol.md)

## Comparison with Dubickas

Dubickas (2019) proves a leading-order limit superior √(8/π) for the ones of √*d* with square-free *d* > 1, with a loss ε√*N* at the sampled *N*. The *N*¹⁄¹⁰ term above is an additive gain over √(8*N*/π) along a subsequence. It holds for every monic and every power-of-two-leading real irreducible quadratic and does not change the constant √(8/π). The full text of Dubickas awaits human library verification; only the limit-superior statement was confirmed from the publisher abstract. [Audit](../../notes/phase57/w1-e1-farey-lit-audit-sonnet.md) · [Priority notes](PRIORITY_AND_READINESS.md)

This unregistered internal draft has had zero external submissions. Cross-model review is not independent human peer review. [Verification and exact checker](VERIFICATION.md) · [Priority and mandatory review](PRIORITY_AND_READINESS.md) · [Metadata](metadata.toml) · [Version 4](../candidate-p-quadratic-binary-digits-v4/README.md)
