# Candidate S v1 · Verification

**A sharp lower bound for the gap from maximal discrepancy of radix orbits, with applications to π and log 2**  
Christopher Anderson · Version 1.0 · 11 December 2026 · Unreleased  
**Status · Pending independent R3 paper referees**

The Phase 60 math baseline is `dc66de084ebdd7c1cdebc60345387cb59e72e637`, with verification receipt `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43`. The packing source first appeared in Phase 56 on 7 December 2026 at `b7123b76723c036204ee905e2da5aa63d40df88f`. [Phase 60 receipt](../../notes/phase60/verification.md) · [Phase 56 packing](../../NormalityChecker/Phase56ClassicalRecurrence.lean)

## Theorem-by-theorem status

| Manuscript result | Evidence and scope |
| --- | --- |
| Theorem 1, all-radix lower bound | **Kernel-verified** in Lean 4.36.0. [Phase60AllRadixDiscrepancy.lean](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean) declares `tendsto_radix_gap_of_radixApprox`, `tendsto_radix_gap_of_smoothBound` and `tendsto_radix_gap_affine_of_smoothBound`. Axioms `[propext, Classical.choice, Quot.sound]`. There are zero external approximation inputs. |
| Theorem 2, π and its affine family | **Kernel-verified** in Lean 4.36.0. [Phase61PiComposition.lean](../../scripts/phase61_lean_compositions/pi_composition/Phase61PiComposition.lean) declares `Phase61.PiComposition.pi_all_radix_discrepancy_gap` and `Phase61.PiComposition.pi_affine_all_radix_discrepancy_gap`. Axioms `[propext, Classical.choice, Quot.sound]`. |
| Yu leaf for Theorem 2 | **External input.** `PiPower.prime_support_bound` in `lean/Main.lean` at `96ae451c6e9d88c68289832334c981ebd6b1bf74`. Unrefereed AI-assisted December 2026 preprint. Lean 4.36.0, axioms `[propext, Classical.choice, Quot.sound]`. [Pinned source](https://github.com/YinkaiYu/pi-base-b-irrationality-exponent/blob/96ae451c6e9d88c68289832334c981ebd6b1bf74/lean/Main.lean) · [Hexagon v3](https://hexagonmath.org/pdf/2612.00356v3) · [arXiv v1](https://arxiv.org/abs/2612.06532v1) |
| Theorem 2, log 2 and the affine logarithm family | **Kernel-verified** in Lean 4.34.1. [Phase61LogComposition.lean](../../scripts/phase61_lean_compositions/log_composition/Phase61LogComposition.lean) declares `Phase61.LogComposition.log2_all_radix_discrepancy_gap` and `Phase61.LogComposition.log_affine_all_radix_discrepancy_gap`. Axioms `[propext, Classical.choice, Quot.sound]`. The port preserves the orbit, frequency and discrepancy definitions. |
| Krisman leaf for Theorem 2 | **External input.** `MuBLog.theoremB` in `MuBLog/Final.lean` at `7c531763a45e8d40ad13b902afd3579614e035c6`. Unrefereed AI-assisted December 2026 preprint. Lean 4.34.1, axioms `[propext, Classical.choice, Quot.sound]`. [Pinned source](https://github.com/telaviv/log-base-b-irrationality-exponent/blob/7c531763a45e8d40ad13b902afd3579614e035c6/MuBLog/Final.lean) · [Hexagon v1](https://hexagonmath.org/pdf/2612.00426v1) |
| Theorem 3, denominator-form sharpness | **Kernel-verified** in Lean 4.36.0. [Phase61DiscrepancySharpness.lean](../../NormalityChecker/Phase61DiscrepancySharpness.lean) declares `exists_discrepancy_sharpness`. Axioms `[propext, Classical.choice, Quot.sound]`. The declaration gives `Transcendental ℤ`, `SmoothBound`, `ordinaryIrrationalityExponentTwo` and the three limits in bases 2 and 16. Theorem 1 supplies all-base lower divergence via `SmoothBound`. The implication from μ ≤ 2 to μ = 2 for this irrational witness uses Dirichlet on paper. |
| Theorem 4, two-sided finite-prime sharpness | **Paper proof.** The almost-sure statement, overlapping prime sets, unreduced presentations and upper concentration in every power-of-two base are outside the Lean formalization. [Repaired proof](../../notes/phase61/w1-p1-sharpness-twosided-astra.md) |
| Corollary 1, finite ordinary exponent | **Paper proof.** The deductions from the ordinary exponent, including the Euler, Marcovecchio, and Zeilberger–Zudilin specializations, are outside the Lean formalization. |
| Corollary 2, algebraic irrationals | **Paper proof.** The Ridout divergence and the quantitative Bugeaud–Evertse deduction are outside the Lean formalization. [Ridout 1957](https://doi.org/10.1112/S0025579300001182) · [Bugeaud–Evertse 2008, Corollary 5.2 and Theorem 3.1](https://www.impan.pl/shop/en/publication/transaction/download/product/83574) |

Lean 4.36.0 is pinned at `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` and Mathlib at `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Lean 4.34.1 is pinned at `5045d0056413266e57c625dcd7c365b10e377c52` and Mathlib at `d13f23b723b8a846827a245b89c10fc7d3f11612`. The Lean claims use the prior Phase 60 and 61 kernel replay receipts, checked against the SHA-256 values below. [Bridge receipt](../../notes/phase60/w3-lean-allradix-sol.md) · [Composition receipt](../../notes/phase61/w1-f1-lean-compositions-sol.md) · [Composition audit](../../notes/phase61/r1-f1-lean-comp-review-neon.md) · [Sharpness receipt](../../notes/phase61/w1-f2-lean-sharpness-sol.md) · [Sharpness audit](../../notes/phase61/r1-f2-lean-sharpness-review-neon.md)

The comparison uses Yu’s stronger product-form result and his §6.4 grouping, and Krisman’s stronger denominator form and specific full-row-rank obstruction in §6. Those follow-ups were checked as literature. The pinned arithmetic leaves above determine the composition evidence. Cross-model review is not independent human peer review. [Yu, arXiv:2612.11441v1](https://arxiv.org/pdf/2612.11441v1) · [Krisman, Hexagon 2612.00577v1](https://hexagonmath.org/pdf/2612.00577v1) · [Scope and literature audit](../../notes/phase61/w1-l-lit-novelty-neon.md)

## Deterministic PDF build

Two fresh isolated directories on an x86-64 Linux build host each received the same three source files. The tools were pdfTeX 1.40.29 and BibTeX 0.99e from TeX Live 2026.

```sh
export TZ=UTC LC_ALL=C SOURCE_DATE_EPOCH=1700000000 FORCE_SOURCE_DATE=1
pdflatex -halt-on-error -file-line-error -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -halt-on-error -file-line-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -file-line-error -interaction=nonstopmode paper.tex
```

Both final LaTeX logs had **0 warnings**, **0 overfull or underfull boxes**, and **0 undefined references or citations**. Both BibTeX logs had **0 warnings and errors**. The final PDFs were byte-identical by `cmp` and SHA-256. The packaged PDF matches both. It has **11 US Letter pages** and **418,392 bytes**. All pages were rendered with `pdftoppm` at 105 dpi and inspected. [PDF](paper.pdf) · [LaTeX source](paper.tex)

## SHA-256

- `paper.pdf` (418,392 bytes) `ca23783944205de63fd1e5f56cf779a3459499bbd70e693c093a5bde22abe2eb`
- `paper.tex` `39f33403012c377a196d4fbaca9b3f9db595a508ad82a513bd09964246f560bb`
- `references.bib` `475ed0cdac2a6ac66c89b0238de27f9e8b818aa47c51aa9415eb3c00cd9588fd`
- `byline.tex` `5ef9541849cb0bd734982ee316237856712d6defa140ce7950e8441868157b61`
- `independent_check.py` `5ddbe612c81f4ae61a22ea4f437755362a2980e20dc401675386c7e50a45fe03`
- `Phase60AllRadixDiscrepancy.lean` `798faad04b99cfd484c3c2879dc6820305857ff07e946efd6f7f396ecc90961c`
- `Phase61DiscrepancySharpness.lean` `260b00cd018ac8f0d2aa8f00db8ded16fcb823b6efa84829ba3dfac1904e35fd`
- `Phase61PiComposition.lean` `fc5d9d39191247474d23bde1d5fd1947b23eb8e8bee46ebcc802ec2b4b1ae686`
- `Phase61LogComposition.lean` `e1a949cf1cd046099e45af4990f2808b2da46b1d38f8e71f67193fdd5f5ea177`
- `Checker stdout` (343 bytes in each mode) `a117bc0573abd7f0c5e07d50afe1331ace9c357d1f3875137dc5d7cde189502e`
- `Checker stderr` (0 bytes in each mode) `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

## Standalone finite checker

```sh
python -I -B independent_check.py
python -I -B -O independent_check.py
```

Windows CPython 3.13.13 and Linux CPython 3.14.4 both exited 0 in both modes, with the same 343 stdout bytes and empty stderr across all four runs. The checker uses standard-library integers and exact fractions, with AST checks for imports, inexact literals and conversions, dynamic evaluation, true division and optimization-sensitive assertions. It checks 21,513 quiet intervals, 450 signed affine cases, 60 packing cases, 30 conditional spacing cases, and 30 groups of two-scale inequalities. It also checks 13,568 separated and 3,683 repeated adjacent centers, including 1,217 separated pairs with overlapping prime parts and both presentations unreduced, and 32 groups whose separation scale is greater than one. The 16,368 exact prefix checks cover lengths 2 through 1,024 in bases 2, 8, 16 and 32 across four deterministic cell selections. These checks are a **Finite certificate**. The manuscript supplies the asymptotic and probability arguments. [Checker](independent_check.py)
