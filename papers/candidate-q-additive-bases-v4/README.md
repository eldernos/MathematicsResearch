# Unrestricted additive bases, version 4

Let *A* be a set of *k* nonnegative integers. If every integer from 0 through *n* is a sum of two elements of *A*, then **n + 1 < (10/23)(k² + 4k)**. Repetitions are allowed and *k* includes zero. This all-*k* bound has a Lean 4 kernel proof with zero external inputs. Its coefficient is below 0.435, the previous formal coefficient 500000/1118609 and Yu's reported unrestricted asymptotic coefficient 0.4585. [Manuscript](paper.pdf) · [LaTeX source](paper.tex) · [Yu comparison and outstanding primary-text checks](PRIORITY_AND_READINESS.md)

## Convolution bounds

For a positive measure μ on [0, 1] whose *h*-fold convolution dominates Lebesgue measure there, βₕ is the least possible *h*th power of its mass. If *nₕ(k)* is the largest endpoint covered by *h*-term sums, counting ordered tuples and passing to a weak limit gives limsup *nₕ(k)/kʰ* ≤ 1/(*h*! βₕ).

- **Kernel-verified.** In `NormalityChecker.Phase56Quadratic2320`, the atomic interval and midpoint exclusions at 23/20 = 1.15 yield `finite_additive_two_basis_23_20_unconditional`. Hail replayed the module with standalone `leanchecker`. All 19 public theorems use only `propext`, `Classical.choice` and `Quot.sound`. **Lean-supported paper proof.** Transporting a minimizing measure to a sufficiently fine grid gives the strict continuous bound β₂ > 23/20. [Lean declarations](../../NormalityChecker/Phase56Quadratic2320.lean) · [Build and replay](../../notes/phase56/w2-lean-2320-closure-sol.md) · [Axiom and hypothesis review](../../notes/phase56/r2-lean-2320-review-grok.md)
- **Paper proof with Finite certificate.** A 435-leaf angular cover gives β₂ > 585561/500000. Consequently limsup *n₂(k)/k²* < 250000/585561. Row 374 has the least favorable exact residual. Its ceiling in millionths is zero, though its exact sign is negative. [Certificate packet](../../notes/phase55/manifests/w2-q-best.json) · [Full replay receipt](../../notes/phase55/manifests/w2-q-audit.json)
- **Paper proof with Finite certificate.** β₃ > 289/250, β₄ ≥ β₂ > 117107/100000 and infₕ≥₅ βₕ ≥ 227/200. Each fixed *h* ≥ 5 satisfies the strict bound. [Higher-order proofs and replay](../../notes/phase55/w2-ex-q-conv-exchange-astra.md)
- **Paper proof with Finite certificate.** For the residual target of total mass 17238/15625, a positive convolution square matches moments through degree 11. The minus-sign four-copy dual therefore cannot exclude the target at that degree. The squared sixth Chebyshev polynomial excludes the target on the closed centered-moment box of radius 2⁻³⁴. A Taylor majorant gives a bidegree-(12,12) four-copy separator at the witness after integration. A pointwise Gram certificate and a full exclusion cover remain open. [Degree-11 obstruction](../../notes/phase56/w1-quad-discrete-dual-sol.md) · [Degree-12 test and Bernstein hierarchy](../../notes/phase56/w2-ex-quad-rescaling-astra.md)

## Reproduction

From the repository root on Hail, the first two commands replay the Phase 55 mass certificates. The last two verify the moment obstruction and separator using exact integers and fractions.

```sh
python3 -I -B scripts/phase55_hail_q_w2.py replay notes/phase55/manifests/w2-q-best.json
python3 -I -B scripts/phase55_w2_ex_q_astra.py
python3 -I -B scripts/phase56_w1_quad_sol.py
python3 -I -B scripts/phase56_w2_ex_quad_astra.py
```

For v4, both Phase 56 moment checkers exited zero on Hail with empty stderr. The obstruction checker verified all twelve positive pivots of the two order-11 matrices. The separator checker verified the 160-term Taylor polynomial, the closed radius-2⁻³⁴ exclusion and the exact upper ceiling −786408 in millionths.

- Degree-11 checker SHA-256 `215d2b0eb4343c48e71808849e305f4852f2880a08b03678c83197a086f8221e`. Hail stdout SHA-256 `423c3f3d60ffaa4c8acf2b0aaada1f26268becdc4145de80a08bb7d5a3e17525`. [Checker](../../scripts/phase56_w1_quad_sol.py)
- Degree-12 checker SHA-256 `7925814e72d982e1aa99bc1423abff807218e75828abfde889d5d6fde1af4599`. Hail stdout SHA-256 `7eca0b4a51441b6b1cb4cb84a4abfdaa6fac78e549573afd82d8e53a9d81946e`. [Checker](../../scripts/phase56_w2_ex_quad_astra.py)

The verification receipts above record the original Lean and finite arithmetic runs. Hail built this 7-page US Letter PDF in a fresh temporary directory using pdfLaTeX, BibTeX and two further pdfLaTeX passes, with UTC, `SOURCE_DATE_EPOCH=1796601600` and `FORCE_SOURCE_DATE=1`. The final logs contained zero errors, undefined references or citations, and overfull boxes. Every page was rendered for layout inspection. PDF SHA-256 `1f6a2e7f947a9e8af8e32923dec7456ba07df36bd92a7b18ffe248d6eb30687a`.

This is an unregistered internal manuscript. External submissions to date are zero. Cross-model review is not independent human peer review. [Priority and mandatory human review](PRIORITY_AND_READINESS.md) · [Version 3](../candidate-q-additive-bases-v3/README.md)
