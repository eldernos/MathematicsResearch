<!-- BEGIN SUPERSEDED -->
> **Superseded.** This directory keeps version 1.0 of *Binary Digit Counts of Quadratic and Higher-Degree Algebraic Numbers*, unchanged apart from this notice, so that links into it from posted-version records, preprints and closed phase notes stay valid. The newest version is in [candidate-p-quadratic-binary-digits-v7](../candidate-p-quadratic-binary-digits-v7) (version 7.0). All versions are listed in the [manuscript directories](../DIRECTORIES.md).
<!-- END SUPERSEDED -->

# Candidate P — Binary digit counts of quadratic and higher-degree algebraic numbers

**Unreleased candidate for independent mathematical review, 5 December 2026 (Phase 51, Track P).** Author: Christopher Anderson, Independent Researcher. [Metadata](metadata.toml). **No human specialist has read this manuscript. The manuscript has been compiled on Hail and cross-provider reviewed ([`r3-paper-review-astra.md`](../../notes/phase51/r3-paper-review-astra.md), all 10 findings repaired). Cross-provider AI review is not independent human peer review.**

## Headline theorem

Let *C<sub>e</sub>*(*N*; α) be the number of binary digits equal to *e* ∈ {0, 1} among the first *N* places after the binary point of an irrational α. If α is a real quadratic algebraic integer (for example √2 or the golden ratio), then for **both** digits

```math
\liminf_{N\to\infty}\frac{C_e(N;\alpha)}{\sqrt N}>\sqrt{\frac{220738}{100000}}>1.485725,\qquad
\limsup_{N\to\infty}\frac{C_e(N;\alpha)}{\sqrt N}\ge\sqrt{\frac{8}{\pi}} .
```

More generally, for a quadratic irrational whose primitive minimal polynomial has leading coefficient *A* = 2<sup>*r*</sup>*q* (*q* odd) the liminf exceeds √(κ(*q*)·110369/100000), where κ(*q*) is 2/*q* times the least cycle mean of doubling on {1, …, *q*} (*q* representing 0); κ(1) = 2. For real cubic algebraic integers (both digits of ∛2 and of the plastic constant) the liminf of *C<sub>e</sub>*/*N*<sup>1/3</sup> exceeds (3321/1000)<sup>1/3</sup> > 1.49195, and for every real quartic algebraic integer (both digits of √2 + √3 and of ⁴√2) the liminf of *C<sub>e</sub>*/*N*<sup>1/4</sup> exceeds (669/50)<sup>1/4</sup> > 1.91255.

The proof has two parts. (1) Ordered *D*-tuples of occupied digit positions summing into any interval (*u*, *v*] number at least κ(*v* − *u*) − *o*(*N*) uniformly, with no sparsity assumption (carries modulo *A*·*D*!; Ridout's theorem is used only to show that gaps between ones are *o*(position)). (2) A weak-limit argument reduces the digit count to β<sub>*D*</sub>, the least *D*th power of the mass of a positive measure on [0, 1] whose *D*-fold convolution dominates Lebesgue measure. Rational Fourier certificates give

```math
\beta_2>\frac{110369}{100000},\qquad \beta_3>\frac{1107}{1000},\qquad \beta_D>\frac{223}{200}\ \ (D\ge4),
```

against β<sub>*D*</sub> ≤ Γ(1 + 1/*D*)<sup>−*D*</sup> (so β<sub>2</sub> ≤ 4/π). The Abel density is exactly optimal among nonincreasing densities in degree 2 (and in a weighted-monotone class in every degree); for *D* ≥ 3 a positive-inverse obstruction is exhibited.

**No benchmark status changes.** `BC-01` √2, `BC-02` √3, `BC-03` √5, `BC-04` φ, `BC-05` ∛2, `BC-06` plastic constant and `BC-07` √2 + √3 remain **Open** for normality, frequency and discrepancy; ⁴√2 obeys the same quartic bound but is not on the 50-constant roster. Positive lower digit frequencies and normality are not claimed.

## Evidence

| Statement | Label |
|---|---|
| Conditional quadratic bound: eventually *C<sub>e</sub>*(*N*)/√*N* > √(10899/10000·κ(*q*)); for both digits of √2 and φ eventually > √(21798/10000) = 1.476414… (hence liminf ≥ √(21798/10000) > 1.476414) under `RidoutDyadic` (`GlobalArithmeticBounds.quadratic_binary_digits_strict_of_dyadic`, `sqrt_two_binary_digits_strict_of_dyadic`, `golden_ratio_binary_digits_strict_of_dyadic`) | **Kernel-verified** (conditional) |
| Unconditional eventual > √(21798/10000) (liminf > 1.476414) for √2 and φ (Ridout 1957 discharges `RidoutDyadic`) | **Lean-supported paper proof**; Ridout is **External input**, not formalized |
| Complement carry identity *T*′<sub>*k*</sub> − *T<sub>k</sub>* = *A*(*k* − 1 − 2*S*(*k*)) − *B*; κ(1) = 2, κ(9) = 1 | **Kernel-verified**; also **Finite certificate** |
| Degree-11 Bernstein bound β<sub>2</sub> ≥ 5633642896/5168950875 > 10899/10000 | **Paper proof**; finite atomic form **Kernel-verified**; **Finite certificate** |
| Theorem A (Convolution constants): β<sub>2</sub> > 110369/100000, β<sub>3</sub> > 1107/1000, β<sub>*D*</sub> > 223/200 (*D* ≥ 4); Abel enclosures | **Paper proof** + **Finite certificate** |
| Theorems B, C (Quadratic & higher-degree bounds: 1.485725, 1.49195, 1.91255, general (223κ<sub>*D*</sub>/200)<sup>1/*D*</sup>; limsup bounds); Theorem D and Prop. 8.1 (universal & signed interval theorems) | **Paper proof**, Ridout (1957) as **External input** |
| Theorem E (Abel optimality in restricted classes, obstruction for *D* ≥ 3), finite approximation, discrete–continuous equivalence, cross-scale rigidity at Λ = √(8/π) (conditional on saturation), base-*b* departures, 1/√5 and ternary-pair bounds | **Paper proof** (cycle constants **Finite certificate**) |
| Exact β<sub>*D*</sub> (is β<sub>2</sub> = 4/π?), Abel optimality for *D* ≥ 3, breaking the *N*<sup>1/*D*</sup> exponent for actual numbers, positive lower frequencies, normality | **Open** |

Finite digit statistics are finite measurements only. This package ran no `lake build`; the Lean receipts are those of the Phase 51 Wave II track and the end-of-phase Hail release gate.

## Files

| File | Content |
|---|---|
| [`paper.pdf`](paper.pdf) | compiled on Hail from `paper.tex` (reproducible build via TinyTeX TeX Live 2026) |
| [`paper.tex`](paper.tex), [`byline.tex`](byline.tex), [`references.bib`](references.bib) | LaTeX source (`byline.tex` is the owner-approved byline, byte-identical to Candidate O's) |
| [`independent_check.py`](independent_check.py) | exact replay of all finite certificates (standard library only; no project import) |
| [`VERIFICATION.md`](VERIFICATION.md) | script receipts, Lean declarations, build instructions, scope |
| [`PRIORITY_AND_READINESS.md`](PRIORITY_AND_READINESS.md) | prior art, new content, human gates |
| [`metadata.toml`](metadata.toml) | machine-readable record |

## Reproduce

```sh
python3 -I -B papers/candidate-p-quadratic-binary-digits-v1/independent_check.py
python3 -I -B -O papers/candidate-p-quadratic-binary-digits-v1/independent_check.py
```

Build the PDF on Hail (not WSL) in a throwaway directory: `pdflatex`, `bibtex`, `pdflatex` ×2 with `SOURCE_DATE_EPOCH=1796342400 TZ=UTC`. Details in [`VERIFICATION.md`](VERIFICATION.md).

## Licence and credits

CC BY 4.0. Source notes: `notes/phase51/w1-a1-quadratics-extremal-sol.md`, `w1-a2-quadratics-words-deg-astra.md`, `w2-exchange-quadratics-degree-d-astra.md`, `w2-lean-global-bounds-sol.md`; Phase 50 quadratic digit bounds (GF-461); Mathlib. The convolution mechanism and the ordered-pair count follow Dubickas (2019); see the paper for the full comparison.
