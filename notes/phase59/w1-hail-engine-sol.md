# Phase 59 Wave I Hail results and handoffs

**Finite certificate.** Three bounded searches on Hail, with source-bound replays against mathematical baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`. [Run ledger and replay commands](search-runs.md)

## A1 and C0–C2 · Ternary return gaps and prime parts

For √*d*, each row contains *q* = 3ᵐ, encoded by the cut *m*, the exact prefix *P* = ⌊*q*√*d*⌋ and deficit *D* = *dq*² − *P*². The φ rows use *Z* = 2⌊*q*φ⌋ − *q* and *D* = 5*q*² − *Z*², four times the native φ deficit. The floor enclosure has width one for √*d* and width two for *Z*. For appended block value *w* and length *t*, the packet verifies

```math
3^{2t}D_m-D_{m+t}-w^2=2\,3^t wP_m.
```

For φ, replace *P* by *Z* and double the ordinary block value. The worker cross-multiplies the equations for different block lengths so zero words stay within the test. The independent consecutive nonzero-return tests include the mod-8 sieve, the three-cut elimination and the smaller-denominator upper norm when the return gap is at least three. Through 400 there were 140 tested triples for √5 and 143 for √2. The long-gap digit-trigger hypotheses in A1 had zero instances in this scan. [A1 derivation](w1-a1-ternary-multicut-sol.md) · [Exact rows](manifests/p59-ternary-multicut-div-v2-results.json)

The prime support is *T* = {2, 3, 5, 7, 11, 13}. The largest observed supported square roots *s*, with *s*² dividing *D*, were 243 for √5 at cut 389, 81 for √2 (attained at six cuts: 178, 216, 311, 326, 345, and 364), and 486 for φ at cut 190. The corresponding maxima of the full supported part of *D* over all cuts were 3,247,695, 91,854, and 288,684. Each row also checks every integer *s* from 2 to 257, including integers with primes outside *T*. For the selected ν = ⌊10 log(*D*)/log(*q*)⌋ bins, exact integer powers put 394 of 399 √5 cuts, 391 of 399 √2 cuts and 388 of 399 φ cuts in bins 9 or 10. The φ bins refer to the lifted deficit.

For √5, 255 cuts avoid the sampled union of raw residue bands, and the largest *T*-supported square root among those cuts is still 243. For √2, 397 cuts avoid its narrow band and the corresponding maximum remains 81. For φ, 225 cuts avoid the same *lifted* raw bands as √5 and the maximum in that subset is 162 at cut 254. The packet provides observations for C0 and C2, while the asymptotic subpower, radical and avoidance questions use the separate C proofs or hypotheses. [C0–C2](w1-c-subspace-abc-sol.md)

**Wave II handoff.** Use the paired nonzero-return rows to study consecutive linked gaps and the raw-band column to compare divisibility on genuine avoiding cuts. The BA-267 bridges at anchors 20, 56 and 90 retain 12, 20 and 24 outer trits at moduli 8, 16 and 32, with grafts at 52, 84 and 124. They pass the modular carries and violate the fixed √5 floor bound. The varying quadratic prefixes realize `1,3` through cuts 12–16, 48–64, 192–256 and 600–800 with genuine floors for their own polynomials. An unbounded fixed-root selector must use the real floor or equivalent fixed-root data.

## A2 · Early Pell visits of the specified numerator

The doubling tests cover *s* = 2*k* for *k* = 1,…,24 in both fields. They reconstruct the specified numerator from the two signed residues modulo 2*p*ₖ and 2*Q*ₖ, remove the ternary part from *Q*ₛ, and inspect all post-saturation cuts in the weak window 3ᵐ ≤ *Q*ₛ². For moduli up to 100,000, the worker enumerates units and checks containment of all avoiders in the Phase 58 cover, along with the exact rational bound 2*R*(79/81)ʲ. The weak window gives 43 specified-seed visits for √5 and 16 for √2. Direct radical floors show a middle trit in the next two places at 40 and 15 of those visits. The other visits illustrate the difference between the weak rational window and a certified irrational phase forcing interval.

At *s* = 6 for √5, the seed is 305 mod 1292, with branches 1 mod 76 and −1 mod 34. The fake unit 1 obeys the squared norm congruence and fails the second signed branch. Both miss in the accuracy window 0–13, even though 248 of the 576 units hit. Their full period is 144. The specified seed hits at 16, 113, 115 and 122, and the fake seed at 41, 43, 50 and 88. The one-block cover contains 561 unit seeds, including all 328 early avoiders and both test seeds.

**Wave II handoff.** Work with the signed seed and a cut tending to infinity. Several Pell indices revisit the same cut, so counts indexed by Pell pairs conflate repeated evidence at a fixed cut with new trit positions. The packet keeps the index, signs, modulus, cover status and actual two-trit word together. [Pell stage data](manifests/p59-ternary-multicut-div-v2-results.json)

## B1–B2 · Literal logarithm matches

The labels are the actual Stoneham labels *b*ₙ at each even binary shift *i* = 2*n*. A short hit *M* uses the original short rational phase *Y*ᵢ⁰, an eligible hit additionally has a zero among the next *h* = ⌊log₄*q*⌋ − 1 labels, and a genuine hit *H* uses the literal ln 2 remainder. For the two samples, the triples below are (*M*, eligible, *H*).

- *q* = 9, *h* = 0. *W* has 1 row and (0, 0, 0). *B* has (2, 0, 2).
- *q* = 27, *h* = 1. *W* has 3 rows and (0, 0, 0). *B* has (12, 4, 12).
- *q* = 81, *h* = 2. *W* has 10 rows and (3, 2, 3). *B* has (24, 9, 24).
- *q* = 243, *h* = 2. *W* has 30 rows and (6, 2, 6). *B* has (56, 25, 56). The two eligible starts in *W* are 272 and 294.
- *q* = 729, *h* = 3. *W* has 91 rows and (26, 14, 26). *B* has (192, 107, 192).
- *q* = 2187, *h* = 4. *W* has 273 rows and (68, 53, 68). *B* has (559, 390, 558). At shift 5168 the short digit 0 matches the label 0, the literal digit is 1, and the four forward labels are `2,1,2,2`.

For each row set let δ be the least residue of the short digit minus the label mod 4. The packet records *S*₁ as the pair (count δ = 0 minus count δ = 2, count δ = 1 minus count δ = 3), and *S*₂ as the count of even δ minus the count of odd δ. It verifies 4*M* = *L* + 2 Re *S*₁ + *S*₂ on each sample. For *B*₂₁₈₇ the sums are (10, −21) and 29. All eligibility counts happened to have a witnessing zero still inside the full packet. Both words coincide in every tested *W* and *B*.

None of the six powers meet the {5,7} asymptotic ratio strip. At *q* = 243 exact integer cancellation covers all 30 *W* rows and 38 *B* rows. The original-grid BA-268 translates certify zero true hits on 5, 42, 157, 499 and 1,545 starts at the five successive powers from 27 to 2187. Literal counts on those same sets are 1, 15, 32, 135 and 398. The grid at *q* = 9 is trivial. On each full packet the enlarged-grid control has zero restored hits and retains the fresh-prime numerator divisibility. Its larger grid is explicitly recorded.

**Wave II handoff.** Use the literal short residues and forward labels together for B2 placement. Shift 5168 rejects dropping the eligibility guard in a rowwise hit transfer. On an unbounded sequence, the B1/B2 argument still needs recurrence of eligible short hits, recurrence of common-word hits, or infinitely many disagreeing windows, according to the desired conclusion. [B2 placement test](w1-b2-log-placed-hit-astra.md) · [Full log packet](manifests/p59-log-same-origin-results.json)

## D1 and D2 · Paid shifts and signed carries

For each leading coefficient *a* and radix *b*, the worker computes the minimum of *W*ᵦ(*k*) = max₁≤*d*<*b* *w*ᵦ(*kd*) over positive multiples of *a*. It removes the factors supported on the radix, bounds the ordinary digit weight via shortest paths on residues, and exhausts the necessary caps with a finite search on the residue, exponent, multiplication carries and per-product counts. It retains a witness and records each rejected cap. For example, the ternary minimum for *a* = 19 is 2 with *k* = 19684, beyond the 4096 scan. At *b* = 4, *a* = 63 the minimum is 4, and the cap-3 search closes after 528 states. At *b* = 10, *a* = 49 a witness of weight 2 is 10²¹ + 1. These are optima for the universal multiplier objective.

The paired audit chooses the first common shift *t* with divisibility and *W A*ᵦ(*t*; *z*) > *L*ᵦ(*k*) for both *z* = *x* and *z* = −*x′*. It checks against the exact shifted output count, then checks the strict version where the shifted count exceeds the exact `23/20` square-root threshold. The largest paid shift was 20, and every pair had positive prefix payment.

In the fixed reflected orientations, the latest sampled zero is at cut 23 for √2 in base 3 and cut 21 for φ in base 2. The longest observed fixed-root zero stretch is three cuts, at cuts 1–3 for reflected √2 in base 4. All corresponding direct orientations had positive carries through 8192. In each varying-root BA-271 case, the zero stretch has length *m*, including 500 consecutive zeros for the smallest tested root at that scale in each radix.

**Wave II handoff.** Use the multiplier automaton when the coefficient-only transfer is the intended claim, and the common paid shift when comparing thresholds for the two conjugates. For D2, the sampled zeros refute pointwise positivity even for the specific binary roots. The unresolved estimate concerns the tail number of exceptional cuts at the fixed root on the *N*³⁄⁵ scale. [D1 and D2 derivation](w1-d-quad-nonmonic-sol.md) · [Quadratic packet](manifests/p59-quad-nonmonic-audit-v3-results.json)
