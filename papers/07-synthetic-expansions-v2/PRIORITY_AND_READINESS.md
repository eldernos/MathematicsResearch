# Historical priority, plain summary and release readiness — Paper VII v2.0

[Manuscript](paper.tex) · [Changes](CHANGES.md) · [Claim ledger](LEDGER.md) · [Verification map](VERIFICATION.md)

**Cross-provider AI review is not independent human peer review.** No human has assessed priority. The literature comparison is in [LEDGER.md](LEDGER.md) and is the work of AI models (Phases 20–23 audits); **no systematic literature search was performed**. "New" means "not found in the sources consulted", never "known to be new".

## 1. Status

Version 2.0 is an **unreleased candidate** that, once released, is intended to supersede version 1.0 (released in `manuscripts-v2.0.0`, archived unchanged in `papers/07-synthetic-expansions/`, alphaXiv record VII). The previous draft's §9 (all-prime polynomial normality and irrationality exponents) now lives in the companion candidate [Paper XII](../12-all-prime-normality-exponents/).

## 2. What version 2.0 adds over version 1.0

1. **Theorem D upgraded:** rate `(log log N)^{-d/(d-1)}` for every rational polynomial of total degree `r < d` in several orders (Lemma 7.23, Theorem 7.24), and `N^{-η}` when a single linear monomial carries the maximal weighted degree.
2. **Boundary `d = r` (Theorem F):** tightness in density of `p`-adic depths, the packet barrier, and denominators alone cannot determine digits.
3. **Irrationality of `C(b,p,s,2)²`** for `s < (390/449) t log b` (Theorem 9.12), using Dietmann–Elsholtz–Kalmynin–Konyagin–Maynard (external input), and the innovation law on both residue classes of `p` modulo 4 (Theorem 9.13).
4. Cubic modulo 9 and the conditional cubic irrationality criterion (Propositions 9.17–9.18; **Conditional**).

## 3. Uncertain priority

* Normality of polynomial images and the rate-type statements overlap in spirit with the literature on Korobov and Stoneham-type numbers and on exponential sums over `p`-adic orbits; a human specialist should check whether the short-orbit estimate uniform in the base (Lemma 2.7) is already known.
* The long-gap input is used as a black box; the irrationality statement is only as good as that theorem's verified numbering (typeset numbering **unverified**).
* The Manai comparison (arXiv:2508.09319) belongs to Paper XII.

## 4. Plain summary

Insert the weight `p^{-s v_p(k)}` at binary position `k^d`-ish. With `s = 0` the number is as far from normal as possible; with any `s ≥ 1` it is normal, and sums and products of such numbers with different `s` are normal too, with a rate. The same family realizes any prescribed discrepancy limits. At the edge of the method (degree equal to `d`) we show that the denominators used cannot decide the digits, and we prove irrationality of the square of a basic number for small `s`. The finite steps are checked by Lean; the analysis is written proofs that no human expert has yet read.

## 5. Gates and readiness verdict

| Gate | Content | Status |
|---|---|---|
| G1 | Typeset PDF, 0 undefined references, 0 overfull boxes | **Done** (48 pages; SHA-256 `309dddb6…f4f`; Hail, 3 December 2026) |
| G2 | 31 / 31 Lean pins resolve; finite scripts rerun | **Done** |
| G3 | Independent human read of §§7.5–7.9 | **Open** |
| G4 | Primary-source checks listed in the LEDGER's "Outstanding checks" (items 3–6, DEKKM theorem numbering) | **Open** |
| G5 | Owner: manifest and registry entries, tag, AI Track ratings, new-version submission | **Owner action** |

**Verdict.** *Typeset and internally verified; ready as a new-version candidate for owner decision.* It should not be posted as a revision of record VII before G3 is at least scheduled, and the owner should decide whether the Paper XII split is stable. The new-version setup is in [`submission/ALPHAXIV_SETUP.md`](submission/ALPHAXIV_SETUP.md); nothing was submitted.
