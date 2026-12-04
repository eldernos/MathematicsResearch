# Verification and reproduction — Candidate M

**Status on 4 December 2026.** Unreleased candidate for independent mathematical review. Notes and Lean module pinned to `fe02fa5f5837fac2fb73bfb2631565d0c3b98145`. Written by the Phase 45 agent `W1-P-Manuscripts-Priority-Sonnet` (Claude Sonnet 5.5). [Metadata](metadata.toml).

**Cross-provider AI review is not independent human peer review.** No human specialist has reviewed the manuscript.

## 1. The PDF

`paper.pdf` was compiled **on Hail** (no WSL) from `paper.tex`, `byline.tex` and `references.bib` in a throwaway `/tmp` directory (deleted afterwards), TinyTeX `pdflatex` + `bibtex` + `pdflatex` ×2, `SOURCE_DATE_EPOCH=1796342400 TZ=UTC`; the same recipe as [Candidate L v2](../candidate-l-divisibility-chain-v2/VERIFICATION.md).

| Check | Result |
|---|---|
| Pages | **12**, US Letter |
| Size | 502,428 bytes |
| Undefined references / citations | **0 / 0** |
| BibTeX warnings | none |
| Overfull / underfull boxes, font and package warnings | **none** (`paper.log` has no warning lines) |
| SHA-256 of `paper.pdf` | `bc7538413da7d1ce98c13650a8186ea3ba018efbfdb2871280767b80309cc1a1` |

A first build showed `T1/lmr/m/scit` font warnings (small caps inside italic theorem text); the macro `\evidence` now forces upright shape and the final build is clean. No page image was inspected, since the host has no PDF rasteriser; a reader should look at the rendered tables.

## 2. What is kernel-verified, and what is not

`NormalityChecker/ArithmeticBalance.lean`: `polynomial_phase_relation` (∑ cᵢ(X+sᵢ)ᵈ is the constant ∑ cᵢsᵢᵈ iff the moments of order < d vanish), `relation_geometric_factor` (∑_{j<a} zʲ = 0 iff b | a at a primitive b-th root) and `relation_fourier_divisibility`. R7 of Phase 44: true, nonvacuous, standard-axiom clean. **Not formalised:** Weyl equidistribution, the passage to digit boxes, the slice formula, the Euler–Frobenius argument, the polytope algorithm, the cutoff, the discrepancy. This package ran no `lake build`.

## 3. Reproducing the finite certificates

```sh
python3 -I -B papers/candidate-m-polynomial-phase-v1/independent_check.py
```

Standard library only; integers and `Fraction`; the script audits its own source (no float, no true division, no `math`, `eval`, `exec`) and imports no project module (it does **not** read `scripts/phase44_wildcard_sol.py`). Result on the Windows host: about 4 s, exit status 0, **36,379 assertions**, `all independent checks passed`. It checks: Newton rows *A*_j, *B*_j against explicit polynomials of degree 1–7; the primitive Lagrange relations and their moments; the consecutive-length uniformity table for *b* = 2…12, *d* = 1…10 (Table 1); a bounded search of 26,300 relations (𝑍−1)ᵈ𝑄 in the prime-power cases and the (2,4), *L* = 7 coefficient algebra; all 2,600 ternary-cubic relations of length 5 in a box; the slice density (3) and slice mass (2) against an independent exact polygon-clipping area for *d* = 2; the quadratics in δ for *F*₄(0000) (7/6 − 3δ + 2δ²) and *F*₃(000) (−7/36 + δ/2 − δ²/4) with exact fit at three points validated at six others, and their reduction at 2δ² = 1; the cubic witness identity and 162δ > 113; the Euler–Frobenius recurrence, its closed form and nonvanishing at roots of unity (including the control *E*ₙ(−1, ½) = 0 for odd *n*); the cutoffs 8, 16, 32, 64; the degree-one pair laws for *b* = 2…8; grid discrepancies; and a **labelled finite measurement** (n < 4·10⁵, integer arithmetic on ⌊10⁴⁰/√2⌋) which is never used as evidence for a limit.

**Not independently reproduced here:** the binary-quartic value *F*₅(00000) = 1/32, the full polytope algorithm in dimension ≥ 4, and any statement about δ other than rational test points and 1/√2.

## 4. Not verified

No second-model review of this exposition; no human specialist read; the bracket-word and discrepancy literature was not read (see [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md)); no MathSciNet/zbMATH search.
