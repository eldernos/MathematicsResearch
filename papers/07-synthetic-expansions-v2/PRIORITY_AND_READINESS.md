# Historical priority, plain summary and release readiness — Paper VII v2.0

[Manuscript](paper.tex) · [Changes](CHANGES.md) · [Claim ledger](LEDGER.md) · [Verification map](VERIFICATION.md)

**Cross-provider AI review is not independent human peer review.** No human specialist has read the proofs or assessed priority. The literature comparison is in [LEDGER.md](LEDGER.md) and is the work of AI models (Phases 20–23 audits and the 12 December 2026 publication pass); **no systematic literature search was performed**. "New" means "not found in the sources consulted", never "known to be new".

## 1. Status

Version 2.0 is an **unreleased candidate** that, once released, is intended to supersede version 1.0 (released in `manuscripts-v2.0.0`, archived unchanged in `papers/07-synthetic-expansions/`, alphaXiv record VII). No claim of version 1.0 is retracted: in particular, v1.0's archived Freezing Lemma (`lem:freeze`, `papers/07-synthetic-expansions/paper.tex` L921) already hypothesized `J(n) ≥ L + L/d ≥ L` and was unaffected by the Phase 21 multivariate-note freezing omission. The previous draft's all-prime polynomial normality and irrationality-exponent material (former §9) lives in the companion candidate [Paper XII](../12-all-prime-normality-exponents/).

## 2. What version 2.0 adds over version 1.0

1. **Theorem D upgraded:** discrepancy rate `O_P((log log N)^{-d/(d-1)})` for every nonconstant rational polynomial `P` of total degree `r < d` in several distinct orders (Lemma 7.23, Theorem 7.24), improved to `O_P(N^{-η_P})` when the maximal weighted degree is attained by a **unique maximizing monomial of ordinary degree one** (so ties such as `X_2 + X_1^2` at orders `1, 2` fall in the nonlinear branch).
2. **Boundary `d = r` (Theorem F, §9):** tightness in density of `p`-adic depths (Proposition 9.1), the denominator-only and exact-jump packet barriers (Lemmas 9.2–9.3, 9.15; Proposition 9.16), and absorption/retirement at `d = 2` (Theorems 9.6, 9.9; Corollary 9.8).
3. **Irrationality of `C(b,p,s,2)²`** for `s < (390/449) t log b` (Theorem 9.12), using Dietmann–Elsholtz–Kalmynin–Konyagin–Maynard Theorem 1 (**External input**, Theorem 9.11), and the innovation law on both residue classes of `p` modulo 4 (Theorem 9.13).
4. Cubic modulo 9 and the conditional cubic irrationality criterion (Propositions 9.17–9.18; Proposition 9.18 is **Paper proof; Conditional**).

## 3. Uncertain priority

* Normality of polynomial images and the rate-type statements overlap in spirit with the literature on Korobov and Stoneham-type numbers and on exponential sums over `p`-adic orbits; a human specialist should check whether an explicit base-uniform short-orbit estimate like Lemma 2.7 already appears in Korobov (1972), Postnikov, or Bourgain–Chang (2006) (we claim no novelty for Lemma 2.7's method).
* The long-gap input (DEKKM Theorem 1) is used as a black box; the theorem number `Theorem 1` and constant `390/449` were checked in the accepted manuscript in the Oxford Research Archive and secondary citations of the published IMRN article, while the paywalled typeset OUP PDF page itself has not been visually inspected.
* The Manai comparison (`arXiv:2508.09319`) and irrationality-exponent literature belong to Paper XII.

## 4. Plain summary

Insert the weight `p^{-s v_p(k)}` at base-`b` position `t k^d` (for odd prime `p ∤ b`). With `s = 0` the number is as far from normal as possible; with any integer `s ≥ 1` it is normal, and every nonconstant rational polynomial of total degree `r < d` in such numbers with distinct positive integer orders `s_a` is normal too, with discrepancy `O_P((log log N)^{-d/(d-1)})` (and `O_P(N^{-η_P})` when a unique maximizing monomial has ordinary degree one). Varying the rational coefficients on the same cubic schedule `t k^3` realizes every admissible set of limiting discrepancies and invariant measures. At the edge of the method (`d = r`) denominator data alone cannot decide the digits even across logarithmic packets with exact jumps, and `C(b,p,s,2)²` is irrational for integer `1 ≤ s < (390/449) t log b`. The linear switch, fixed-support short-orbit bound, and named finite cores are checked by Lean 4; the upgraded §7 analysis, rates, and boundary proofs are written proofs that no human specialist has yet read.

## 5. Gates and readiness verdict

| Gate | Content | Status |
|---|---|---|
| G1 | Typeset PDF on Hail, 0 undefined references/citations, 0 BibTeX warnings, 0 overfull boxes, `abstract.txt` ≤ 250 words (247 words), clean candidate byline (licence pending) | **Done** (49 pages, 803,632 bytes, byte-identical double-build, SHA-256 `45d474c5…971ab91`; Hail, 12 December 2026) |
| G2 | 31 / 31 Lean pin link occurrences (29 distinct targets) resolve at pinned commits; finite scripts rerun (exit 0); §§7.5–7.9 & referee-report repairs applied | **Done** (12 December 2026) |
| G3 | Independent human specialist read of §§7.5–7.9 (Lemma 2.7, Lemma 7.16, Theorem 7.18, Lemma 7.23, Theorem 7.24) | **Open (unscheduled)** — reviewer inquiry is drafted but unsent |
| G4 | Primary-source checks listed in [LEDGER.md](LEDGER.md) ("Outstanding checks"): paywalled full texts of Colebrook (1970), Wagner (1995), Korobov (1972)/Bourgain–Chang (2006) check for Lemma 2.7, non-contiguous Kano–Shiokawa/Wagner test, visual inspection of paywalled OUP typeset DEKKM PDF page | **Open (narrowed)** — DOIs/records for Hooley (1971), Wooley (2015), DHL (2006), Landau (1908), Bambah–Chowla (1947), Wall (1949), and Kuipers–Niederreiter Ch. 2 Thm 2.5 verified; `HR74` confirmed moved to Paper XII |
| G5 | Owner decision and release actions: confirm Paper XII split stability, decide next action on G3 outreach, update manifest/registry entries, release tag, AI Track ratings, `new_version_of` submission | **Owner action (Chris decides)** |

**Verdict.** *Typeset, audited, and internally verified; ready as a new-version candidate for owner decision.* Because **G3 is Open (unscheduled)** (an unsent reviewer inquiry is unscheduled), v2.0 should not be posted as a revision of alphaXiv record VII until Chris decides whether to schedule/complete G3 first and confirms whether the Paper XII split is final. The new-version setup is in [`submission/ALPHAXIV_SETUP.md`](submission/ALPHAXIV_SETUP.md); nothing has been submitted or sent.

## 6. Companion Paper XII handoff notes (out of scope for VII)

The 12 December 2026 cross-provider referee report (`papers/reviews/07-synthetic-expansions-v2/review-1.md`) also logged two transfer issues in companion Paper XII (`papers/12-all-prime-normality-exponents/`, not edited in this Paper VII pass; neither feeds back into VII):

1. **Single-linear small-ball quantifier (`XII/paper.tex:530–538`, `XII/VERIFICATION.md:51`):** Paper XII quotes Paper VII for arbitrary $w$ even in the single-linear case $r_*=1$, whereas Paper VII Theorem 7.24 (`paper.tex` L2015–L2031) proves only that the zero fibre ($w=0$) is empty for $L>v_p(A_{\nu^*})$ when $r_*=1$. Paper XII Proposition/Lemma 5.2 should be restricted to the two branches actually supplied (giving the linear congruence modulus $p^{v_p(A_{a_*})+1}$, which suffices for XII L578–580) or prove the stronger linear claim locally.
2. **Trimmed-tail coefficient bound (`XII/paper.tex:574–575`):** Paper XII claims a $2\log_b N$ buffer from $O((j+1)^r)$ (which gives only $O(N^{r-2})$); it should import Paper VII's sharper $O((m+1)^{(r-1)/d})$ coefficient bound from Theorem 7.24 (`paper.tex` L2043–L2044).
