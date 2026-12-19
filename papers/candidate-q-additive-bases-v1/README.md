<!-- BEGIN SUPERSEDED -->
> **Superseded.** This directory keeps version 1 of *Sector-Splitting Convolution Bounds and Range Bounds for Unrestricted Additive h-Bases*, unchanged apart from this notice, so that links into it from posted-version records, preprints and closed phase notes stay valid. The newest version is in [candidate-q-additive-bases-v4](../candidate-q-additive-bases-v4) (version 4). All versions are listed in the [manuscript directories](../DIRECTORIES.md).
<!-- END SUPERSEDED -->

# Candidate Q — Sector-splitting convolution bounds and range bounds for unrestricted additive *h*-bases

**Internal standalone draft (Phase 53, Track §VII), 6 December 2026.** Author: Christopher Anderson, Independent Researcher. **Not registered in `papers/manifest.toml`; not submitted externally; no authors contacted. No human specialist has reviewed this draft. Cross-provider AI review is not independent human peer review.**

## Headline theorem

For an integer *h* ≥ 2 and *k* ≥ 1, let *n<sub>h</sub>*(*k*) be the largest integer *n* ≥ 0 such that some set *A* ⊂ ℤ<sub>≥0</sub> of size *k* (counting 0) satisfies {0, …, *n*} ⊆ *hA* (unrestricted nonnegative additive *h*-bases).

1. **Kernel-verified finite 2-basis bound (`ClassicalDigitObstructions.lean:finite_additive_two_basis_111`, zero external input):** for every finite *A* ⊂ ℤ<sub>≥0</sub> of cardinality *k* covering {0, …, *n*},
   ```math
   n + 1 < \frac{50}{111}(k^2 + 4k),
   ```
   implying limsup *n*<sub>2</sub>(*k*)/*k*<sup>2</sup> ≤ 50/111 < 0.45046 (and liminf *k*<sub>2</sub>(*n*)<sup>2</sup>/*n* ≥ 111/50 = 2.22).
2. **Octant-split Fourier sector bounds (`Paper proof` + `Finite certificate`, `GF-474`):**
   ```math
   \limsup_{k\to\infty}\frac{n_2(k)}{k^2} < \frac{1000}{2297} < 0.43536, \qquad
   \limsup_{k\to\infty}\frac{n_h(k)}{k^h} < \frac{1}{h!\,B_h}
   ```
   with (*B*<sub>3</sub>, *B*<sub>4</sub>, *B*<sub>*h*≥5</sub>) = (57/50, 229/200, 1121/1000).

**Scope exclusion:** applies only to unrestricted nonnegative bases (*A* ⊆ [0, *n*]). Does not improve the restricted-basis (*A* ⊆ [0, *n*/2]) constant 0.41983 (Yu 2009 Theorem 1.2, via KKR 2018) or difference bases.

## Files

- [`paper.tex`](paper.tex), [`byline.tex`](byline.tex), [`references.bib`](references.bib) — standalone LaTeX draft (compiled to `paper.pdf` on Hail with TinyTeX during Phase 53 Wave IV).
- [`PRIORITY_AND_READINESS.md`](PRIORITY_AND_READINESS.md) — audit summary, mandatory priority caveats, and pre-release human gates.
- Supporting exact verifiers in `scripts/`: [`phase52_w2_ex_q_sol.py`](../../scripts/phase52_w2_ex_q_sol.py) (Fourier sector certificates) and [`phase53_pub_additive_bases_sonnet.py`](../../scripts/phase53_pub_additive_bases_sonnet.py) (conventions, exact *n*<sub>2</sub>(*k*) for *k* ≤ 12, and benchmark comparison).
- Source audit and cross-provider review: [`w1-pub-additive-bases-audit-sonnet.md`](../../notes/phase53/w1-pub-additive-bases-audit-sonnet.md) and [`r1-pubw-review-sol.md`](../../notes/phase53/r1-pubw-review-sol.md).
