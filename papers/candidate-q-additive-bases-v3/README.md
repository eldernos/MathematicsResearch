<!-- BEGIN SUPERSEDED -->
> **Superseded.** This directory keeps version 3 of *Sector-Splitting Convolution Bounds and Range Bounds for Unrestricted Additive h-Bases*, unchanged apart from this notice, so that links into it from posted-version records, preprints and closed phase notes stay valid. The newest version is in [candidate-q-additive-bases-v4](../candidate-q-additive-bases-v4) (version 4). All versions are listed in the [manuscript directories](../DIRECTORIES.md).
<!-- END SUPERSEDED -->

# Unrestricted nonnegative additive bases, version 3

Let *nₕ(k)* be the greatest *n* such that some set of *k* nonnegative integers represents every integer from 0 to *n* as a sum of *h* of its elements. Repetitions are allowed and *k* counts zero. Then **limsup n₂(k)/k² < 250000/585561 ≈ 0.426941**. [Manuscript](paper.pdf) · [LaTeX source](paper.tex)

## From convolution to representation counts

For a positive measure μ on [0, 1] whose *h*-fold convolution dominates Lebesgue measure there, let βₕ be the least possible *h*th power of its mass. Ordered midpoint sums, with an error for repeated summands, give limsup nₕ(k)/kʰ ≤ 1/(*h*! βₕ).

- **Paper proof and Finite certificate.** At squared mass 585561/500000 the 435-leaf test rules out every angular cell. The least favorable row (374, zero-based) has strictly negative rational upper bound with ceiling zero in millionths. Attainment makes the lower bound on β₂ strict. The 411-leaf refinement separately gives β₂ > 117107/100000. [435-leaf data](../../notes/phase55/manifests/w2-q-best.json) · [Exact replay receipt](../../notes/phase55/manifests/w2-q-audit.json) · [411-leaf proof](../../notes/phase55/w2-ex-q-conv-exchange-astra.md)
- **Higher orders.** β₃ > 289/250 and β₄ ≥ β₂ > 117107/100000 give strict upper range coefficients 125/867 and 25000/702642. Each βₕ for *h* ≥ 5 strictly exceeds 227/200. Their infimum is at least 227/200. The range coefficient for each fixed such *h* is strictly below 200/(227 *h*!). [Fixed orders, divisor argument and uniform exponent interval](../../notes/phase55/w2-ex-q-conv-exchange-astra.md)
- **Kernel-verified.** Phase 54 A16 proves *n* + 1 < (500000/1118609)(*k*² + 4*k*) for every unrestricted nonnegative 2-basis. This all-*k* inequality uses no external input. [Lean source](../../NormalityChecker/Phase54ArithmeticCertificates.lean) · [Hail kernel receipt](../../notes/phase54/w3-lean-formalization-sol.md)
- **Compact formalization target.** The 24-row table for squared mass 23/20 gives the limiting multiplier 10/23. The recorded Lean runs checked finite mesh bounds and row slacks. The analytic implication for approximate domination is a Wave III target. [Finite certificate](../../notes/phase55/manifests/w2-q-lean-target.json) · [Statement and kernel replay scope](../../notes/phase55/w2-ex-q-conv-exchange-astra.md)

## Verification

From the repository root on Hail:

```sh
python3 -I -B scripts/phase55_hail_q_w2.py replay notes/phase55/manifests/w2-q-best.json
python3 -I -B scripts/phase55_w2_ex_q_astra.py
```

Both commands exited zero with empty stderr. The respective stdout SHA-256 digests were `b9f5f67b45ccd90b4e2b30f79bc749b4e2b30f79bc749b4aacd7730580c0ae4` and `c0d188166f3670778ab7404874fe8a0999c292b01d8024853bb359c6c3740fe4`. Hail built the seven-page US Letter PDF with TinyTeX, pdfLaTeX, BibTeX and two further pdfLaTeX passes. The environment used UTC, `SOURCE_DATE_EPOCH=1796601600` and `FORCE_SOURCE_DATE=1`. The final logs contained zero LaTeX errors, undefined references or citations, and overfull boxes. PDF SHA-256: `a2eee04501e0afdf7fa558c80b7dd89649dc18076208057d350197284d9c908b`.

This unregistered standalone internal draft has never been submitted externally. Cross-provider AI review is not independent human peer review. [Priority and readiness](PRIORITY_AND_READINESS.md) · [Version 2](../candidate-q-additive-bases-v2/README.md)
