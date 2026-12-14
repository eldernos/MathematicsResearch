# Two lag classes for exceptional match lengths

Lean verifies the result for a stream over any alphabet. A match of length *n* at offsets *i* and *j* means the values at *i* + *t* and *j* + *t* agree for every 0 ≤ *t* < *n*. The ceiling says that a match at *a* < *b* ≤ 2*T* has length at most *b* + *F*.

Suppose 16*K* ≤ *T* and 16*F* ≤ *T*. A length *n* is exceptional in the window if some match has *i* < *j*, *T* ≤ *j*, 16*j* ≤ 17*T*, and *j* ≤ *n* + *K*. All such lengths are contained in the union of two intervals of *K* + *F* + 1 consecutive integers. Thus there are at most 2(*K* + *F* + 1) distinct lengths. The Lean statement also allows *T* = 0, when the window has no witnesses.

## Proof

Write *p* = *j* − *i*. A lag is short when 4*p* ≤ *T* and long when 4*p* > *T*. Order two witnesses in the same class by *j*₁ ≤ *j*₂ and put Δ = *j*₂ − *j*₁. Then Δ ≤ *T*/16 and both match lengths are at least *T* − *K*.

- **Long lags.** The two matches agree through their common later block at *j*₂ for at least *T* − *K* − Δ symbols. This gives a match at *i*₁ + Δ and *i*₂ of that length. Both of these earlier offsets are strictly below 13*T*/16, and the common length is at least 14*T*/16. Since *F* ≤ *T*/16, distinct earlier offsets would violate the ceiling. The starts therefore align. Since Δ ≤ *n*₁, the two equalities join to give a match at *i*₁ and *j*₁ of length Δ + *n*₂.
- **Short lags.** The first match gives the equality of the values at *x* and *x* − *p*₁ for *j*₁ ≤ *x* < *j*₁ + *n*₁. Extend this equality through *x* < *j*₂ + *n*₂ by strong induction. For *x* ≥ *j*₁ + *n*₁, both *x* and *x* − *p*₁ are at least *j*₂ because Δ + *p*₁ ≤ *n*₁. The second match shifts both positions back by *p*₂. The shifted right endpoint *x* − *p*₂ is at least *j*₁ and strictly below *x*, so the induction hypothesis applies. This again gives a match at *i*₁ and *j*₁ of length Δ + *n*₂.

In either case the ceiling gives Δ + *n*₂ ≤ *j*₁ + *F*. Choose the least larger offset *a* among witnesses in each nonempty lag class. The conclusion and the near-diagonal condition place every exceptional length in that class in the inclusive interval from *a* − *K* to *a* + *F*.

## Global bound

Take an integer *S* ≥ max(1, *K*, *F*) and a nonnegative integer *E*. Set *J* = 16*S* · 2ᴱ and assume the same uniform ceiling for larger offsets at most 2*J*. There are at most

 16*S* + *F* + 32*E*(*K* + *F* + 1)

distinct exceptional lengths with a witness satisfying *j* < *J* and *j* ≤ *n* + *K*. The offsets below 16*S* contribute at most 16*S* + *F* lengths by the ceiling. Each band from 16*s* to 32*s* (upper endpoint excluded), with *s* = *S* · 2ᵉ and 0 ≤ *e* < *E*, is covered by 16 windows at *T* = (16 + *u*)*s* for 0 ≤ *u* < 16. Each window contributes at most 2(*K* + *F* + 1) lengths.

For positive lengths up to *X*, it suffices to have *X* + *K* < *J*. The declaration `logarithmic_ncard` chooses *E* = 1 + ⌊log₂(⌊(*X* + *K*)/(16*S*)⌋)⌋, with Lean's logarithm on natural numbers taking value zero at zero. The count uses the match ceiling as a hypothesis for the given stream.

## Verification

The standalone Lean file imports Mathlib. Hail accepted the window theorems and the global count. The axiom audit reports `propext`, `Quot.sound`, and, for the interval and counting declarations, `Classical.choice`. The verification receipt records the command, source hash, and audit output.
