<!-- BEGIN SUPERSEDED -->
> **Superseded.** This directory keeps version 2 of *Sector-Splitting Convolution Bounds and Range Bounds for Unrestricted Additive h-Bases*, unchanged apart from this notice, so that links into it from posted-version records, preprints and closed phase notes stay valid. The newest version is in [candidate-q-additive-bases-v4](../candidate-q-additive-bases-v4) (version 4). All versions are listed in the [manuscript directories](../DIRECTORIES.md).
<!-- END SUPERSEDED -->

# Unrestricted nonnegative additive bases, version 2

Let *nₕ(k)* be the largest *n* for which some *k*-element subset of the nonnegative integers represents every integer from 0 to *n* as a sum of *h* members. Repetition is allowed, and *k* counts zero. For every such 2-basis, **n + 1 < (500000/1118609)(k² + 4k)**. A separate certificate gives **limsup n₂(k)/k² < 50/117**. [Manuscript](paper.pdf) · [LaTeX source](paper.tex)

## Bounds and evidence

- **Kernel-verified.** A16 proves the finite 2-basis inequality without external input. Dividing by *k²* gives a limiting upper coefficient at most 500000/1118609 ≈ 0.44698, below 447/1000. The continuous consequence β₂ > 1118609/1000000 uses an attained minimizer and a mass-preserving atomic approximation. The finite coefficient in v1 was 50/111. [Lean declarations and Hail receipt](../../notes/phase54/w3-lean-formalization-sol.md) · [Formal source](../../NormalityChecker/Phase54ArithmeticCertificates.lean)
- **Paper proof + Finite certificate.** βₕ is the least *h*th power of the mass of a positive measure on [0, 1] whose *h*-fold convolution dominates Lebesgue measure there. The pointwise Jensen estimate (1) and joint sum–difference shell inequality (2) exclude β₂ ≤ 117/100 using 16 shells and 406 rows covering 64⁷ angular cells. The strict range bound 50/117 ≈ 0.42735 improves on 1000/2297. [Proof and replay receipt](../../notes/phase54/w2-ex-q-conv-astra.md)
- **Paper proof + Finite certificate.** The cubic threshold β₃ > 231/200 gives a strict upper range coefficient of 100/693. Divisor monotonicity gives β₄ ≥ β₂ > 117/100 and a strict upper coefficient of 25/702. Each βₕ for *h* ≥ 5 exceeds 5667/5000, so inf βₕ over these orders is at least 5667/5000 > 17/15. For each such *h*, the limiting range coefficient is strictly below 5000/(5667 *h*!) < 15/(17 *h*!). [Certificate data](../../notes/phase54/manifests/q-jensen-shell-hail-spec.json)

## Reproduction

Run from the repository root.

```sh
python -I -B scripts/phase54_w2_ex_q_astra.py
python -I -B -O scripts/phase54_w2_ex_q_astra.py
```

Both invocations exited 0 with empty stderr and identical 1,305-byte stdout, SHA-256 `a90243cc119769752fe704a0f29427fa2e333307bdc45e1a57b39b010660a3ea`. The least favorable quadratic row is 341 (zero-based), with upper ceiling −631/10⁶. The separate `--lean` export includes the 16 compact rows. [Exact verifier](../../scripts/phase54_w2_ex_q_astra.py)

Version 2 was built on Hail with TinyTeX using pdfLaTeX, BibTeX and two further pdfLaTeX passes, with `SOURCE_DATE_EPOCH=1796515200` and `TZ=UTC`. The internal draft is unregistered in `papers/manifest.toml` and has not been submitted externally. Primary-source and forward-citation checks and independent human specialist review are outstanding. Cross-provider AI review is not independent human peer review. [Priority and readiness](PRIORITY_AND_READINESS.md) · [Version 1](../candidate-q-additive-bases-v1/README.md)
