# Revision history — Candidate O (`candidate-o-euler-cube-coverage-v1`)

Candidate O is an **unreleased candidate** (version 1.0, release license pending, held pending human gates). This file records both the repairs made in response to the Phase 49 cross-provider AI review R-E (`notes/phase49/r-e-euler-draft-review-astra.md`) and the revisions made during the 12 December 2026 publication-pass mathematical audit and specialist-packet preparation.

---

## Pass 2 — Publication-pass audit and specialist packet (12 December 2026)

Rebuilt PDF SHA-256: `8ff735455fad328d2ef58f7afbd7770182c95be7bc493252d8d1940f64f4fb57` (18 pages, 515,180 bytes, byte-identical across two fresh disposable Hail builds with `SOURCE_DATE_EPOCH=1795547923`, 0 TeX/BibTeX warnings, 30 distinct Lean targets / 65 `\leanpin` calls / 80 PDF URI annotations; updated after cross-provider review `review-1.md`).

1. **Authorship and pending-license byline (`byline.tex`, `paper.tex`, `metadata.toml`, `README.md`):**
   - Updated `byline.tex` to `Christopher Anderson`, `Independent Researcher`, `Unreleased candidate`, `Release license pending.` (removing the premature CC BY 4.0 release line until owner release approval).
   - Updated `metadata.toml` `license = "pending"`, `date = 2026-12-12`, and `lean_commit = "3a5340bcc04018353848c9b7a4bef005eb28b91f"` (preserving `research_commit = "fe205b578969a0dc7b1fb1749f0754317263a1cc"` and recording byte-identity of the three Lean modules between the two commits).
2. **Exact Lean pins at `3a5340bcc04018353848c9b7a4bef005eb28b91f`:**
   - Verified exact line numbers for all cited declarations in `NormalityChecker/EulerCubeCoverage.lean` (1,596 lines), `NormalityChecker/JacobiTripleProduct.lean` (2,756 lines), `NormalityChecker/EulerPentagonal.lean` (544 lines), and `NormalityChecker/SimpleNormalityKernel.lean` (2,476 lines).
   - Added `\leanpin` hyperlinks throughout `paper.tex` so all 30 distinct Lean targets (65 `\leanpin` calls, 80 PDF URI annotations) resolve to pinned file+line URLs.
3. **Residual R-E cleanup:**
   - Removed the remaining `"sparse"` wording for exceptional lengths in `metadata.toml` (`abstract`) and `README.md`, replacing it with lower density $1/8$ and upper density $1/5$ in the integers (matching `paper.tex`).
   - Tightened `metadata.toml` (`scope`) so it no longer conflates effective coverage bounds (already proved in GF-443) or rational-scaling discrepancy/simple-normality results (GF-16, GF-20) with the remaining Open questions.
4. **Mathematical and proof refinements in `paper.tex`:**
   - Added the uniform one-sentence **Lean-supported paper proof** of uniqueness of the last word $W(L)$ for **all** $L \ge 5$ (including $L = 5, 6, 7$) in Section 7, via the one-window prefix-extension argument from the kernel-verified coverage and missing-word theorems (retaining the strict hit table for $L \ge 8$ and brute-force enumeration for $L \le 12$ as corroboration).
   - Added the explicit one-line verification of $L \le J$ across every row in the proof of Proposition 5.1.
   - Tightened the infinite-occurrence argument in the proof of Corollary B(iv) via $0^{J_0}w$ (handling all words uniformly, including $0^L$).
   - Split mixed evidence rows in Section 9.2 so each statement carries a single official evidence label matching `VERIFICATION.md`.
5. **Primary-source bibliography audit (`references.bib`, `paper.tex`, `LEDGER.md`):**
   - Added missing page range `1319--1348` and Theorem 1 reference for `nesterenko1996`; added verified DOIs for `andrews1965`, `chan2011` (`10.1142/8129`, ISBN `978-981-4343-84-8`, Theorem 4.3), `bugeaud2012` (`10.1017/CBO9781139017732`, Ch. 5/§5.2), `ab2007` (`10.4007/annals.2007.165.547`, Theorem 1), `bbcp2004` (`10.5802/jtnb.457`, Theorem 7.1), `mathlib2020`, `demoura2021`; added Theorem 2.8 (Ch. 2, §2.2, p. 21) for `andrews1976`, URL for `erdos1948`, and Part II (§§64, 66) context for `jacobi1829`; explicitly flagged every remaining page/equation spot-check needed from a human reader.
6. **Completed specialist-packet schema:**
   - Rewrote `VERIFICATION.md` with split single-label rows using the 7 official labels.
   - Created `LEDGER.md` (WAVE2-CONTRACT novelty ledger + bibliography audit record), `CHANGES.md` (this file), and all 6 files in `submission/` (`abstract.txt`, `alphaxiv.md` visibly held, `announcement.md` visibly held, `summary.md`, `reviewer-inquiry.md`, `reviewer-packet.md` with exact section anchors and self-contained proof excerpt).
   - Independently replayed `independent_check.py` under `-I -B` and `-I -B -O` (exit 0, 933,320 checks, byte-identical 2,259-byte stdout).

---

## Pass 1 — Repairs after Phase 49 review R-E (5 December 2026)

From first draft (PDF SHA-256 `c677ad704592779957e772c10421af735a4a6e8344785dcee06726217e825483`, 15 pages) to R-E repaired draft (PDF SHA-256 `94f1c3814a8c5c4a14c8cdf0a75c17dd8932a65172ec1a532ece29dbb79b0178`, 17 pages), addressing [`notes/phase49/r-e-euler-draft-review-astra.md`](../../notes/phase49/r-e-euler-draft-review-astra.md) (0 Critical, 4 Major, Minor findings):

| R-E finding | Disposition |
| --- | --- |
| **Major 1:** False "neither attained" claim in Corollary B(iii) ($U(512) = 5$ gives $+\frac{1}{2}$ exactly); missing $L \ge 5$ guard in B(i) | Removed "neither attained"; proved $+\frac{1}{2}$ is attained at $N = 2^{2L-1}$ for all $L \ge 5$ and $-\frac{1}{2}$ is never attained for $N \ge 251$ (noting $N = 2$ attains $-\frac{1}{2}$ with $U(2) = 0$); added $L \ge 5$ in Corollary B(i). |
| **Major 2:** Open questions omitted GF-443 effective bounds, ternary parity limits $9/32, 81/200$, and binary strides $2, 4$ | Cited GF-443 in Section 8, Section 9.2, and Questions 10.1 & 10.3; reserved **Open** for exact thresholds, sharp constants for other strides, uniform-in-$r$ remainders, and the quaternary limit (finite measurement only). |
| **Major 3:** GF-16 discrepancy limit omitted reduced $a/d$, $d \ge 2$, $\gcd(d, b) = 1$ hypotheses ($X/2$ in base 2 has $D_N \to 1$) | Restored coprimality and reduced-fraction hypotheses for GF-16 and GF-20 in Section 8 with the $X/2$ counterexample. |
| **Major 4:** Novelty/credit overlooked Phase 20 (GF-04, Theorem 7(a)) and Phase 46 (Theorem 11) for the digit blocks | Credited Phase 20 and Phase 46 for the block structure, Phase 47 for the hit table/lower bounds/seam repair, Phase 48 for exact closure and Lean formalization; restricted provisional novelty claim to the exact coverage result. |
| **Minor findings** | Separated irrationality/disjunctivity (**Paper proof**) from coverage (**Kernel-verified**); fixed Lean declaration names (`eulerCube2_coverage_sharp_bounds`, `eulerCube2_coverage_rate`, `eulerProduct_cube_eq_eulerCubeSum`); defined $D_N$ explicitly; replaced "sparse" in `paper.tex` with densities $1/8, 1/5$; made C2 inequality exact; added Nesterenko transcendence remark and corrected Adamczewski–Bugeaud and BBCP statements; credited Formally Correct project and pinned upstream revision; clarified `independent_check.py` docstring/comments; fixed README TeX subscript. |
