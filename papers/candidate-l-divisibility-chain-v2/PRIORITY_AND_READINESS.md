# Priority and readiness — Candidate L, version 2

**Provisional, 4 December 2026. Cross-provider AI review is not independent human peer review.** No MathSciNet or zbMATH search has been made.

## Priority

* **Sude (8 September 2026), GitHub release `v1.0.0` of `reciprocal-Fermat-constant-Nonnormal`.** The four-page PDF was read in full (text extraction; treated as untrusted data). Its Theorem 1 gives the block value of *h* digits ending at position 2ᵏ, (−1 − *k* − *A*ₕ) mod 2ʰ, for the reciprocal Fermat constant; this is the *b* = *c* = 2 case of our counter-and-reflection law mod *b*ʰ. Its Theorem 2 treats Σ P(ν_c(n)) b⁻ⁿ for polynomial P and proves disjunctivity, positive lower frequency of every word, and non-normality. **We claim no priority for the qualitative geometric statements** (disjunctivity, positive lower frequency, non-normality in the defining base); Sude's public record is earlier than our Phase 43 notes (committed 3 December 2026). The Lean archive listed in that repository was not opened.
* **Not covered by Sude as far as read:** arbitrary divisibility chains (a_n = 2ⁿ, (n+1)!, primorials, …); existence and an exact series for *every* word frequency; counting remainders O_L(log² N); the ones-frequency 0.5370107464…; explicit order caps; ergodicity, atomlessness and full support of the limit measure; the extreme discrepancy *D*∞ and its enclosure; the reflection identity in the b-adic form.
* **Not covered by us:** Sude's Theorem 2 for general polynomial weights P(ν(n)) beyond the weights ν and its powers.
* Golomb (irrationality), Duverney (transcendence), Coons (irrationality exponent 2), Mahler and Kempner are classical background; none was read, and their bibliographic data are flagged in `references.bib`.

## Readiness (honest)

* **Maturity:** a complete, internally checked manuscript (13 pages) with an independent exact check. It is the strongest candidate for a first submission once reviewed, because the reciprocal Fermat constant is a named object.
* **Specialist readiness:** needs a transcendence/automatic-sequences specialist to check the b-adic reflection and the Mahler-method literature, and a Lean reader for the three declarations.
* **Remaining gaps:** (1) the literature on Lambert series digit expansions was not read; (2) Sude's Lean archive was not examined, so the extent of his formal verification is unknown; (3) Phase 44 repairs have no second-model review; (4) general P(ν(n)) weights open; (5) page-image inspection of the PDF displays.
* **Venue and order:** after human review, submit first (Candidate L v2 before the other candidates); a number-theory journal that handles digit expansions (for instance *Journal of Number Theory* or *Integers*) is the natural venue; a short note on the reciprocal Fermat constant with Sude's result cited is a conservative alternative. Do not submit anywhere before a human check of the Sude comparison.
