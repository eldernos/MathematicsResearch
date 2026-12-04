# Priority and readiness — Candidate M v2

**Provisional, 4 December 2026. Cross-provider AI review is not independent human peer review.** No MathSciNet or zbMATH search. The items below are leads from the Phase 44 note, review R3, the Phase 45 reviews R6 and R8 and the Phase 46 writing agent's own reading. Theorem numbers for the bracket-word literature are as recorded by R6, which read those papers; the writing agent has not read them in detail. Version 2 keeps the version-1 priority text for everything that version 1 contained.

## What version 2 adds, and its priority status

* **Theorem H (GF-380): exact radix-*p* order *d* + (*d* + 1)/(*s* + 1) − 1 for degree *d* = *ps* with *s* + 1 | *p* − 1, in particular (3*p* − 1)/2 for degree *p*.** First written in the unpublished Phase 45 note [`notes/phase45/w3-escalation-named-targets-sol.md`](../../notes/phase45/w3-escalation-named-targets-sol.md), Theorem 8 (same program, not independent), and reviewed by a different model family in [R8](../../notes/phase45/r8-review-w3-escalation-sonnet.md), which re-derived the algebra, confirmed the Euler–Frobenius root claim by exact Sturm counts and compared the thresholds with fixed-point simulations for *p* = 3 and *p* = 5 (failure at length (3*p* + 1)/2 is genuine but small at *p* = 5, about 2.4·10⁻³ relative). **Not found in the bracket-word literature consulted; that literature was not searched exhaustively, and specialists may know it in some form.**
* **Components.** The Frobenius reduction (*X* − 1)^(*ps*) ≡ (*X*^*p* − 1)^*s* and the support count are elementary. The sparsity lemma (a nonzero relation has at least *d* + 1 nonzero entries) is the Vandermonde rank argument. The Euler–Frobenius real-rootedness is classical (Frobenius; Janson's arXiv:1305.3512 is cited for the recursion). The new content is the combination: the offsets *T*, the valuation computation giving a primitive relation with every entry prime to *p*, and the exact threshold *d* + (*d* + 1)/(*s* + 1) − 1.
* **Related, not claimed:** Remark 4.8 gives a one-sided lower bound *d* + ⌊*d*/(*s* + 1)⌋ for every prime *p* and 1 ≤ *s* ≤ *p* − 1; sharpness is not claimed and the case *s* + 1 ∤ *p* − 1 is open.

## Priority carried over from version 1 (unchanged)

* **Prior art: the family, the existence of frequencies and non-disjunctivity.** Adamczewski–Konieczny, *Bracket words*, Trans. AMS **376** (2023) 4979–5044 (Theorem A: polynomial subword complexity so every *X_b*(*P*) is non-disjunctive; Theorem 7.1: existence of word frequencies via Bergelson–Leibman, Acta Math. **198** (2007) 155–230, Theorem B; Proposition 12.3: exact decimal monomial coding with a degree-dependent lower bound). Existence of every word frequency and non-disjunctivity are prior, in greater generality.
* **Internal predecessor, Phase 45 note H/J** ([`notes/phase45/w1-hj-phases-chains-sol.md`](../../notes/phase45/w1-hj-phases-chains-sol.md)): already contains the binary quadratic classification stated as Theorem G; no priority is claimed for it.
* **Tools.** Weyl (1916; reproved in the manuscript). Janson, *Euler–Frobenius numbers and rounding* (arXiv:1305.3512). Morse–Hedlund (degree one).
* **Neighbouring discrepancy literature** (titles identified, not read in detail): Hofer–Ramaré 2016; Mukhopadhyay–Ramaré–Viswanadham 2018; Madritsch–Tichy arXiv:2509.19810; Davenport–Erdős 1952. These treat different quantities.
* **Submitted for priority review** (specialists may well know some of these): the if-and-only-if divisibility criterion at *d* + 1 offsets; the prime-power extension with its non-sharpness remark; the exact order 4 for every real cubic in base 3; **the exact orders of Theorem H in odd prime radices**; the terminating exact algorithm with the cutoff. Not claimed: the binary quadratic classification (H/J), existence of frequencies, non-disjunctivity.

## Readiness (honest)

* **Maturity.** Theorem H has one model review (R8) of the Phase 45 proof and one independent re-proof by the writing agent, together with exact replays of the finite algebra; the slice-measure and Euler–Frobenius steps rest on the version-1 proof of Theorem B. No human specialist has read any of it. The version-1 caveats stand: the proofs of Theorem B (binary case), Theorem G and the algorithm are long, with one model review each.
* **Remaining gaps.** (1) literature search beyond the identified titles, including a targeted search for exact orders of polynomial phases in prime radix; (2) the exact order for *s* + 1 ∤ *p* − 1, composite radices, and non-multiples of *p*; (3) the chamber method is replayed only for *d* = 2 and the cubic instance; (4) no second-model re-review of the version-2 exposition; (5) no Lean theorem for Theorem H (a Lean target is recorded in the Phase 45 note).
* **Venue and order.** After human review, a bracket-words or uniform-distribution venue (for instance *Uniform Distribution Theory* or *Acta Arithmetica*). Version 2 supersedes version 1 as the reviewable candidate; the batch review order is recorded in [`papers/CANDIDATES.md`](../CANDIDATES.md) (Phase 46 section).

## Human gate

A MathSciNet and zbMATH search for exact normality orders, bracket words and polynomial-phase digit sequences remains outstanding and cannot be performed by the writing agent.
