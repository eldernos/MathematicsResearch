# Verification and reproduction — Candidate M

**Status on 4 December 2026.** Unreleased candidate for independent mathematical review. Notes and Lean module pinned to `fe02fa5f5837fac2fb73bfb2631565d0c3b98145`. Written by the Phase 45 agent `W1-P-Manuscripts-Priority-Sonnet` (Claude Sonnet 5.5) and revised after the Phase 45 cross-provider review R6 ([`notes/phase45/r6-review-p-manuscripts-sol.md`](../../notes/phase45/r6-review-p-manuscripts-sol.md)). [Metadata](metadata.toml).

**Cross-provider AI review is not independent human peer review.** No human specialist has reviewed the manuscript.

## 1. The PDF

`paper.pdf` was compiled **on Hail** (no WSL) from `paper.tex`, `byline.tex` and `references.bib` in a throwaway `/tmp` directory (deleted afterwards), TinyTeX `pdflatex` + `bibtex` + `pdflatex` ×2, `SOURCE_DATE_EPOCH=1796342400 TZ=UTC`, streamed over SSH and returned as gzip and base64 (no `scp`); the same recipe as [Candidate L v2](../candidate-l-divisibility-chain-v2/VERIFICATION.md).

| Check | Result |
|---|---|
| Pages | **14**, US Letter |
| Size | 525,732 bytes |
| Undefined references / citations | **0 / 0** |
| BibTeX warnings | none |
| Overfull / underfull boxes, font and package warnings | **none** (the only match of a log search for "warning" is the package banner of `infwarerr`) |
| SHA-256 of `paper.pdf` | `2f5c0e9b28c6905724745fbf9f05e7ec0f84692567a029e88b8ec793e1578836` |

The SHA-256 of the pulled bytes was recomputed locally and agrees with the value computed on Hail. An earlier build of this revision contained a mangled cross-reference in open question 4 (the text printed `ef{thm:E}` instead of "Theorem E"); a source scan found and repaired it, and the PDF above is the rebuild. The package has no page-image inspection, since the host has no PDF rasteriser; a reader should look at the rendered tables.

## 2. What is kernel-verified, and what is not

`NormalityChecker/ArithmeticBalance.lean`: `polynomial_phase_relation` (∑ cᵢ(X+sᵢ)ᵈ is the constant ∑ cᵢsᵢᵈ iff the moments of order < d vanish), `relation_geometric_factor` (∑_{j<a} zʲ = 0 iff b | a at a primitive b-th root) and `relation_fourier_divisibility`. R7 of Phase 44: true, nonvacuous, standard-axiom clean. **Not formalised:** Weyl equidistribution, the passage to digit boxes, the slice formula, the Euler–Frobenius argument, the polytope algorithm, the binary quadratic classification (Theorem G), the cutoff, the discrepancy. This package ran no `lake build`.

## 3. Reproducing the finite certificates

```sh
python3 -I -B papers/candidate-m-polynomial-phase-v1/independent_check.py
python3 -I -B -O papers/candidate-m-polynomial-phase-v1/independent_check.py
```

Standard library only; integers and `Fraction`; the script audits its own source (no float, no true division, no `math`, `eval`, `exec`) and imports no project module. It uses its own `ok` predicate rather than `assert`, so `-O` runs the same checks. Result on the Windows host: about 4 s, exit status 0, **36,820 assertions**, ending `all independent checks passed`, identical under `-O`. It checks:

* Newton rows *A*_j, *B*_j against explicit polynomials of degree 1–7; the primitive Lagrange relations and their moments; the consecutive-length uniformity table for *b* = 2…12, *d* = 1…10 (Table 1);
* a bounded search of 26,300 relations (*Z*−1)ᵈ*Q* in the prime-power cases, the (2,4), *L* = 7 coefficient algebra, and all 2,600 ternary-cubic relations of length 5 in a box;
* the slice density and slice mass against an independent exact polygon-clipping area for *d* = 2;
* **new in this revision, Theorem G:** a chamber replay for binary quadratics. Breakpoints are located as the concurrent line triples of the clipped polygons, each interval carries a quadratic in δ fitted at three or four points and validated at the others, and the piecewise formula *F*₄(0000) = 1/16 + *E*(τ)/4 is checked on 6 intervals; the (0,1,3,4) marginal on 2 intervals; *F*₃(000) on 4 breakpoints; the sign of the marginal excess at the exceptional phase (2τ* − 1/2 > 1/20);
* the **rational-leading-coefficient counterexample** *Q*(*n*) = *n*²/4 + α*n*: pair masses at offsets (0,1) and (0,2) replayed at 399 rational shifts and at α = 1/√2, showing the digits are not periodic;
* the quadratics in δ for *F*₄(0000) and *F*₃(000) and their reduction at 2δ² = 1; the cubic witness identity and 162δ > 113; the Euler–Frobenius recurrence, its closed form and nonvanishing at roots of unity (including the control *E*ₙ(−1, ½) = 0 for odd *n*); the cutoffs 8, 16, 32, 64; the degree-one pair laws for *b* = 2…8; grid discrepancies;
* a **labelled finite measurement** (*n* < 4·10⁵, integer arithmetic on ⌊10⁴⁰/√2⌋; and a stream of **1,600,000 digits certified** by consecutive scaled bounds on 1/√2, so that every digit is the same for every phase in the bracket). It is a finite measurement and is never used as evidence for a limit; the measured values do not enter any theorem.

**Not independently reproduced here:** the full polytope algorithm in dimension ≥ 4 (the checker's chamber method is run only for *d* = 2 and the cubic instance); and any statement about δ other than rational test points, 1/√2 and the located chamber boundaries. The value *F*₅(00000) = 1/32 for (*b*,*d*) = (2,4) is a consequence of Theorem C and is not recomputed.

## 4. Not verified

No second-model review of this exposition after the R6 repairs; no human specialist read; the bracket-word and discrepancy literature was not read in detail by the writing agent (see [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md)); no MathSciNet/zbMATH search; no Lean build in this package.
