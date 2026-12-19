<!-- BEGIN SUPERSEDED -->
> **Superseded.** This directory keeps version 6.0 of *Binary Digit Counts of Quadratic and Higher-Degree Algebraic Numbers*, unchanged apart from this notice, so that links into it from posted-version records, preprints and closed phase notes stay valid. The newest version is in [candidate-p-quadratic-binary-digits-v7](../candidate-p-quadratic-binary-digits-v7) (version 7.0). All versions are listed in the [manuscript directories](../DIRECTORIES.md).
<!-- END SUPERSEDED -->

# Binary and all-radix digit counts of quadratic irrationals, version 6

Let *x*′ < *x* be the real roots of a monic irreducible integer quadratic and let *b* ≥ 2 be an integer. Let *A*<sub>*b*</sub>(*N*; *x*) count the nonzero digits among the first *N* greedy fractional base-*b* digits of *x* (negative *x* included), and let *A*′<sub>*b*</sub>(*N*; *x*′) count the digits of *x*′ different from *b* − 1. Put *D*<sub>*b*</sub> = *b*³ − 2(*b* − 1)² − 1 and

For even *b*,

```math
K_b=\frac{3b-2}{2(b-1)},
```

and for odd *b*,

```math
K_b=\frac{b^2+D_b}{(b-1)(2b+3)/2+D_b}.
```

(The paper writes *K*<sub>*b*</sub><sup>+</sup>.) Then *K*<sub>2</sub> = 2, *K*<sub>3</sub> = 1, *K*<sub>4</sub> = 5/3, *K*<sub>5</sub> = 117/118, *K*<sub>8</sub> = 11/7, *K*<sub>9</sub> = 227/228 and *K*<sub>10</sub> = 14/9.

**Theorem G (every radix; Kernel-verified, zero external inputs).** For *A* equal to *A*<sub>*b*</sub> or *A*′<sub>*b*</sub>, every *c* < √*K*<sub>*b*</sub> satisfies *A*(*N*) > *c*√*N* for all large *N*, and every *c* < 2√(*K*<sub>*b*</sub>/π) satisfies *A*(*N*) > *c*√*N* for infinitely many *N*. In limit form,

```math
\liminf_{N\to\infty}\frac{A(N)}{\sqrt N}\ge\sqrt{K_b},\qquad
\limsup_{N\to\infty}\frac{A(N)}{\sqrt N}\ge 2\sqrt{\frac{K_b}{\pi}}.
```

Moreover, for all large *N*,

```math
A(N)>\sqrt{\frac{23}{20}K_b}\,\sqrt N.
```

In binary this is **without Ridout's theorem**: the ones of √2 and φ eventually exceed √(23*N*/10), and √(23/10) > 1.516575. A **Paper proof with a 435-leaf Finite certificate** gives the strict limit inferior √((585561/500000) *K*<sub>*b*</sub>), which is √585561/500 > 1.530439 in binary. Ridout's theorem remains an **External input** only for the opposite orientation (for example the zeros of √2 and φ) and for leading coefficients with an odd prime factor. [Manuscript](paper.pdf) · [All-radix Lean module](../../NormalityChecker/Phase58AllRadixQuadratic.lean) (41 theorems, receipt [here](../../notes/phase58/w3-lean-allradix-sol.md)) · [Paper proof](../../notes/phase58/w1-c-allradix-quad-sol.md) · [Review](../../notes/phase58/r3-lean-allradix-review-grok.md)

| *b* | *K*<sub>*b*</sub> | √*K*<sub>*b*</sub> | √(23*K*<sub>*b*</sub>/20) | √(585561*K*<sub>*b*</sub>/500000) | 2√(*K*<sub>*b*</sub>/π) | 1/(*b* − 1) (Bugeaud, Ridout) |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 1.41421 | 1.516575 | 1.530439 | 1.59576 | 1 |
| 3 | 1 | 1.00000 | 1.07238 | 1.08218 | 1.12837 | 0.5 |
| 4 | 5/3 | 1.29099 | 1.38443 | 1.39709 | 1.45673 | 0.33333 |
| 5 | 117/118 | 0.99575 | 1.06782 | 1.07758 | 1.12358 | 0.25 |
| 8 | 11/7 | 1.25356 | 1.34430 | 1.35658 | 1.41449 | 0.14285 |
| 9 | 227/228 | 0.99780 | 1.07002 | 1.07980 | 1.12590 | 0.125 |
| 10 | 14/9 | 1.24721 | 1.33749 | 1.34972 | 1.40733 | 0.11111 |

Every decimal is rounded **down**. The columns √*K*, √(23*K*/20) and 2√(*K*/π) are Kernel-verified (the second as an eventual strict inequality); the fourth column is the Paper proof with the Finite certificate. Along even *b*, *K*<sub>*b*</sub> = 3/2 + 1/(2(*b* − 1)) decreases to 3/2 and the limit-superior coefficient tends to √(6/π) ≈ 1.38198; along odd *b*, *K*<sub>*b*</sub> tends to 1 and the coefficient tends to 2/√π ≈ 1.12838. These are statements for each fixed *b* as *N* → ∞, with no joint statement in (*b*, *N*).

## Version 6 changes

- **All-radix theorem (new).** Above. For *b* = 4 and *b* = 8 it supersedes the version 5 paper constants 2√(8/(7π)) and 2√(12/(13π)) by the kernel-verified 2√(5/(3π)) and 2√(11/(7π)), and it supersedes the Lean base-four coefficient (√(8/π) + 17/200)/√2.
- **Unconditional saturation endpoint (new Lean module, 29 theorems).** The analytic endpoint that version 5 carried as the hypothesis `SaturationEndpoint` is now proved for every real number (`binary_saturationEndpoint`). So the second-order bound, with constant *K*₀ > 1/480, and its aligned base-2<sup>*k*</sup> form *K*₀*k*<sup>−9/10</sup> hold for the ones of the larger root and the zeros of the smaller root of every monic and every power-of-two-leading real irreducible quadratic, **Kernel-verified, zero external inputs**. [Module](../../NormalityChecker/Phase58SaturationEndpoint.lean) · [Receipt](../../notes/phase58/w3-lean-saturation-sol.md) · [Review](../../notes/phase58/r3-lean-saturation-review-grok.md)
- **Ternary update.** Sharp two-trit and six-trit forcing bands for √5, nonvanishing of the square residue (*m* ≥ 2, and *m* ≥ 3 for the reflection), dual-constant narrow-residue windows (residue ≤ 1/20000 forces all three trits within 6 trits of √5 and 13 of φ; residue ≤ 1/350 forces them within 6 of √2 and 3 of √8), the Corvaja–Zannier Pell-period obstruction (**External input**), and a **Conditional** omission dichotomy (coefficient 2 for an even norm class, 1 for an odd one with the 1, 3 carry cycle, 2 under omission of the trit 2). OB-02 remains **Open**. [Notes](../../notes/phase58/w1-a1-ternary-union-sol.md) · [Pell windows](../../notes/phase58/w1-a2-pell-convergents-astra.md) · [Omission](../../notes/phase58/w2-ex-ternary-ac-sol.md)
- **Literature and priority.** Vandehey's Remark 7.1 (an unproved announcement of the √(8/π) limit superior), Bugeaud's Theorem 8.5 with the Ridout remark and Theorem 8.7, the relation ν ≥ γ/2 + O(1) between nonzero digits and digit changes, and Adamczewski–Faverjon (constants unread). Priority remains **Open**. [Audit](../../notes/phase58/w1-e-lit-audit-sonnet.md) · [Review](../../notes/phase58/r1-e-lit-review-grok.md) · [Priority notes](PRIORITY_AND_READINESS.md)

## Results carried over from version 5

- **Family theorem in Lean, no external input.** Let *x*′ < *x* be the real roots of 2<sup>*r*</sup>*X*² − *sX* + *p* with *x* irrational (every monic real irreducible integer quadratic, and every such quadratic with leading coefficient a power of two). With *c* = √(8/π), for every *c*₁ < *c* infinitely many *N* satisfy both *c*₁√*N* < *C*₁(*N*; *x*) and *c*₁√*N* < *C*₀(*N*; *x*′).

**Second-order bound.** With *c* = √(8/π) put

```math
K_0=\frac{(40\sqrt3)^{-4/5}}{6c\,2^{3/5}}>\frac1{480}.
```

For the family above, the one-count of *x* exceeds √(8*N*/π) by at least (*K*₀ − ε)*N*<sup>1/10</sup> along a subsequence, and the aligned base-2<sup>*k*</sup> count by (*K*₀ − ε)*k*<sup>−9/10</sup>*N*<sup>1/10</sup>. This is now Kernel-verified (version 5: Paper proof with a Lean reduction). The zeros of the larger root *x*, odd leading coefficients and exponents above 1/10 remain **Open**.

- **Further results.** For every real quadratic algebraic integer both digits satisfy liminf *C*ₑ/√*N* > √585561/500 (**Paper proof**, **Finite certificate**, **External input**: Ridout for the opposite orientation; Ridout-free in the direct orientation, above). Interval-discrepancy bounds in every integer base (**Paper proof**, **External input**). Ternary Kernel-verified implications of version 5 (102/120 permutations, the power-of-two theorem, the √5 residue band [4/81, 1/2]), whose antecedents are not known to occur.

## Scope

None of this proves a positive lower frequency, normality or disjunctivity of any number, and no benchmark status (`BC-01`–`BC-50`, `OB-02`, `EOP-13`, `EOP-14`) changes. Finite digit statistics are finite measurements. This unregistered internal draft has had zero external submissions. Cross-model review is **not** independent human peer review. [Verification and exact checker](VERIFICATION.md) · [Priority and mandatory review](PRIORITY_AND_READINESS.md) · [Metadata](metadata.toml) · [Version 5](../candidate-p-quadratic-binary-digits-v5/README.md)
