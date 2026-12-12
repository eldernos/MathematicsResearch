# Priority and readiness — Candidate O

**Provisional, 5 December 2026 (revised after the cross-provider review R-E). Cross-provider AI review is not independent human peer review.** No MathSciNet or zbMATH search has been made (a human gate, see the end).

## Components and their priority status

| Component | Status | Notes |
|---|---|---|
| Jacobi's triple product and cube identity | Prior art | Jacobi, *Fundamenta nova* (1829); Andrews, Proc. AMS 16 (1965) 333–334 (bibliographic data checked, text not re-read); Andrews, *The Theory of Partitions* (1976). Section numbers and theorem numbers not checked. |
| Method of reading digit blocks of a lacunary series | Prior art (method) | Erdős, J. Indian Math. Soc. 12 (1948) 63–66, arbitrarily long blocks in the binary expansion of Σ1/(2^*n* − 1); title, pages and method confirmed against the original by R-E; **not re-read** by this author. |
| General results on algebraic / structured numbers | Context | Bailey–Borwein–Crandall–Pomerance (2004), Adamczewski–Bugeaud (2007), Bugeaud (2012): none concerns Euler's product at a rational nome; read from abstracts and listings only. |
| Digit blocks of *X* (even/odd blocks; signed window formula and interior quotient) | Repository prior | GF-04, Phase 20, Theorem 7(a): blocks 4*j* and 2^(2*j*+1) − 4*j* − 3 for *j* ≥ 2, equal to the blocks here from index 4 at *b* = 2; Phase 46, Theorem 11. This paper re-derives them from *n* = 2. |
| Disjunctivity, simple normality and discrepancy of *X* | Repository prior | GF-04, GF-16, GF-20 (earlier phases); GF-16 and GF-20 for rational scalings only with gcd(*d*, *b*) = 1 (not for *X*/2 in base 2, whose discrepancy tends to 1). |
| Effective coverage bounds for all radices, strides and phases; ternary parity limits; binary strides 2 and 4 | Repository prior (Paper proof) | GF-443 (Phase 47): order-*b*^(2*L*) bounds, 9/32 and 81/200 in base 3, ½*r*²4^*L* at strides 2 and 4. Cited, not reproved. |
| Transcendence of *X* | External (Nesterenko 1996) | Recorded in Phase 20 §4; not re-derived, not used. |
| Exact thresholds *N*<sub>min</sub>(*L*), unique last words, exceptional lengths (lower density 1/8, upper density 1/5), the coverage analysis built on Phase 47, oscillation ±½ of *U*(*N*) − ½ log₂ *N* | New content (provisional) | New in the sources consulted; the novelty claim is confined to the exact coverage result. **This is not a literature review.** |
| Kernel-verified product statement | New to the repository | Phase 48 Lean modules; the triple-product proof adapts the upstream Lean formalization (credited). |

## Readiness (honest)

* **Maturity.** Hand proofs written by one model from the classical triple product (quoted) and finite base cases; the Lean statements were reviewed across providers in Phase 48 (no Critical or Major defects). The first draft of this manuscript was reviewed by a model of another provider (R-E, `notes/phase49/r-e-euler-draft-review-astra.md`): 0 Critical and 4 Major findings, all repaired in this version. That review is **not** independent human peer review; the repaired version has had no second AI review, and no human has read it.
* **Specialist readiness.** Needs a reader in q-series / partitions and one in normal numbers and digit expansions.
* **Remaining gaps.** (1) literature search; (2) human reading of the hand proofs, in particular the seam analysis, the hit table and the exceptional-length description; (3) mechanical equivalence of the hand proof and the Lean proof is unchecked; (4) the uniqueness of the last word, the deduction of disjunctivity and irrationality, and the oscillation limits and their attainment are Paper proofs, not Lean declarations; (5) exact thresholds for other radices and restricted phases, sharp constants for other strides, Euler's square and coverage of rational multiples are open (GF-443 proves effective bounds in radices, strides and phases).
* **Venue.** After human review, a number theory or experimental/computational mathematics venue (for instance *Integers*, *Experimental Mathematics* or *Acta Arithmetica*).

## Human gates

1. MathSciNet and zbMATH search (keywords: Euler product, Jacobi cube identity, binary expansion, disjunctive number, digit blocks, pentagonal/cube identity expansions).
2. A human specialist must read the hand proofs (single-model draft; one cross-provider AI review of the first draft, R-E, is not a substitute).
3. Bibliography items marked in `references.bib` as not re-read need checking against the originals: Jacobi 1829 and Andrews 1976 (section and theorem numbers), Andrews 1965, Chan 2011, Adamczewski–Bugeaud 2007 and Bailey et al. 2004 (statements as confirmed by R-E, not re-read here), Nesterenko 1996 (DOI recorded in the repository note). Erdős 1948 and the Mathlib and Lean 4 records were confirmed by R-E, not by this author.
4. The brief for this draft named GF-449 as an Euler entry; GF-449 is the Lambert 2-adic ruler law. The Euler-relevant entries are GF-442 (coverage), GF-450 (Jacobi triple product) and GF-04, which are used here. The brief's note `notes/phase48/w1-a-euler-exact-coverage-sol.md` does not exist; the Phase 48 note is `w1-a-euler-exact-audit-sonnet.md`.
