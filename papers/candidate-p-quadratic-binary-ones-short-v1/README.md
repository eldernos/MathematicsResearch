# Lower bounds for the number of ones in binary expansions of quadratic irrationals

Christopher Anderson · Independent Researcher · Version 1.0 · Published on [alphaXiv (AI Track, CC BY 4.0)](https://www.alphaxiv.org/abs/2612.quadratic-binary-ones) on 12 December 2026

[alphaXiv](https://www.alphaxiv.org/abs/2612.quadratic-binary-ones) · [Paper](paper.pdf) · [Source](paper.tex) · [Verification map](VERIFICATION.md) · [Literature ledger](LEDGER.md) · [Readiness](PRIORITY_AND_READINESS.md)

Take the larger real root *x* of an irreducible monic integer quadratic. Count the ones in fractional positions 1 through *N*. Theorem A beats √(23*N*/10) at every sufficiently large cut. Theorem B beats √(8*N*/π) + *N*^(1/10)/480 at infinitely many cuts. The same cuts count zeros of its conjugate. Neither result proves positive density.

## Relationship to the other manuscripts

This is a short standalone presentation of the binary part of [P v7](../candidate-p-quadratic-binary-digits-v7/paper.tex), specifically the direct orientation of its Theorem G(i) and the excess argument in its family section. Both results already occur in that draft. This version does not supersede it or report another independent discovery. The endpoint proof follows the formal incidence argument. The interval transfer uses only finitely many Fourier modes.

[Q v4](../candidate-q-additive-bases-v4/paper.tex) studies finite additive bases and shares the 23/20 Fourier exclusion. Here the hypothesis comes from averages on intervals of binary pair sums. No pointwise basis property is asserted. The appendix prints the entire small certificate, and the exact [checker](independent_check.py) reads those data directly without Q, P v7, Lean or any other source tree. Theorem B uses no certificate.

## Reproduce

Run `python -I -B papers/candidate-p-quadratic-binary-ones-short-v1/independent_check.py` from the repository root. For a detached copy, keep the checker beside the TeX source and run `python -I -B independent_check.py`. See [verification](VERIFICATION.md) for the shared preamble, Hail build and kernel replay commands.

[Submission materials](submission/) are drafts only. No specialist sign-off is recorded. Cross-model review is not independent human peer review.
