# Phase 44 opportunistic discovery ledger

**Cross-provider AI review is not independent human peer review.** The ledger records discoveries outside the simplest path to the initial targets, their proof or replay scope, and the next mathematical obligation when one remains.

## Polynomial phases · W1-W1

**Lean-supported paper proof, GF-341.** For an irrational leading coefficient and degree *d*, the greedy phase digits use the Haar law on the affine subtorus defined by moment relations. At *d*+1 distinct offsets, the digit tuple is uniform exactly when some coefficient of the primitive integral relation is divisible by the radix. Prime-power degree *d* = *p*<sup>*a*</sup> in radix *p* is uniform through at least *d*+⌊*d*/2⌋. In radix three the cubic law has exact order four. A polytope calculation supplies a decision procedure for algebraic translated phase. Lean verifies the finite leading moment and Fourier factor, and the written proof applies the Weyl criterion. Commit `2bd920b3e00ccbd8e0655bb5be665b2e658685e2`. R3 scope and exact-arithmetic repairs landed in `458c179a27e17aa10e414f2db9f5db4c651fab14`. [Polynomial phase proof and priority](w1-wildcard-sol.md) · [Lean relation](../../NormalityChecker/ArithmeticBalance.lean#L1216)

## Divisibility-chain Lambert reflection · W1-W2

**Lean-supported paper proof, GF-342.** For a strict divisibility chain *a*₁, *a*₂, … with *a*₁ ≥ 2, write *R* = Σⱼ 1/(*b*<sup>*a*ⱼ</sup>−1). The first *a*ₖ digits spell the integer *w*ₖ = *k* + Σ₁≤ᵢ<ₐₖ ν(*i*)*b*ⁱ, where ν(*i*) counts chain lengths dividing *i*. Hence *w*ₖ−*k* tends *b*-adically to the dual Lambert value Σⱼ *b*<sup>*a*ⱼ</sup>/(1−*b*<sup>*a*ⱼ</sup>). This yields exact word frequencies from local prefix and suffix corrections, with O<sub>*L*</sub>(log² *N*) occurrence error for any fixed length *L*. The limiting measure is carried by a full-measure Borel set of Hausdorff dimension zero. BA-152 gives a universal finite-order cap in the defining radix.

**Finite certificate, GF-343.** Outward rounding after R5 puts the common discrepancy of the binary geometric member and its reciprocal Fermat complement in [0.211806683357029269532497753, 0.211806683357029269532497755]. The 27-place bounds use word depth 120 and cutoff 105. Closed forms for the limiting one-frequency and the apparent discrepancy minimizer remain **Open**. Commit `f5d16dcca0a07ce609e934a897d23a87c3a4f1ec`. R5 outward rounding was repaired in `8edbd9938890b58d6ee5d04ff527a685afc040e0`. [Reflection, rate and discrepancy](w1-wildcard-sonnet.md) · [Lean prefix ingredient](../../NormalityChecker/ArithmeticBalance.lean#L1365)

## Order stepping by a multiplier · W1-C

**Lean-supported paper proof, GF-316.** Concatenating the 12-bit blocks of 63 and 126 by Thue–Morse gives an irrational automatic *X* with binary pair counts (5,1,1,5) per complete block of starts and exact order one. Multiplying by thirteen gives blocks 819 and 1638, with uniform pair counts (3,3,3,3) and the word 111 absent. The new number has exact order two. GF-317’s de Bruijn and Thue–Morse construction realizes every exact order *k* ≥ 2 with O(*b*ᵏ/*N*) frequency error in radix *b*. Commit `ee11ad2f65f611e9e20b71e830eb629062f71a27`, with R3 repair `458c179a27e17aa10e414f2db9f5db4c651fab14`. [Order step and general controls](w1-order-extension-sol.md) · [Lean block replay](../../NormalityChecker/ArithmeticBalance.lean#L1413)

## Elementary sixth-power banks · W1-EF

**Paper proof, GF-323.** Trimming a sign collision and counting prime divisors of short extrapolates gives broad twisted banks of maximum cofactor O((log *p*)⁶(log log *p*)²). Colored disjoint allocation makes the native log-two partition close by O(*N*(log *N*)⁶(log log *N*)⁵) using elementary arguments. Simultaneous depth drops for fixed even tied-atom counts are a **Lean-supported paper proof** under GF-325. BA-156 quantifies growing overlap near *N* log *N*, and attaining that deadline is **Open**. Commit `e2f10265ca3177f1f84dbf3328af922c5a144bc1`, with R4 repair `1469d35bf258f4368b3beb0a2748b098f4109702`. [Bank, depth and deadline proofs](w1-partitions-lambert-sol.md)

## Stoneham, Gould and reciprocal Fermat · W1-GHJ

- **Lean-supported paper proof, GF-338.** At the parameter-two Stoneham number in every odd radix, rational polynomials of degree 256 and of degree 4*p*<sup>*r*</sup> for *p* in {616318177, 164511353}, *r*≥0, preserve normality. The 582-cell partition and the two closed residue orbits are **Finite certificates** for retention, followed by the existing Lean transfer. The degree-two descent has a zero-residue obstruction (BA-154). [Stoneham proof](w1-general-discovery-sol.md#51-degree-256-and-two-infinite-degree-four-descents) · [Formal retention transfer](../../NormalityChecker/StonehamPolynomialRetention.lean#L161)
- **Lean-supported paper proof, GF-337.** At every odd denominator *d* = 3<sup>*e*</sup>*m*, 3∤*m*, the positive Gould clock has limiting extreme discrepancy 1/(2<sup>*e*</sup>*m*) and binary zero-frequency 1/2 + 1/(2<sup>*e*+1</sup>*m*). [Gould formula](w1-general-discovery-sol.md#43-gould-discrepancy-at-every-odd-modulus) · [Lean height divisibility](../../NormalityChecker/ArithmeticBalance.lean#L1384)
- **Paper proof, GF-335.** The local edit law gives exact binary one-frequencies 0.53701074643456627… for the increment-doubling value and 0.46298925356543373… for the reciprocal Fermat complement. A **Finite certificate** encloses their common discrepancy between 0.211806683357029269532497 and 0.211806683357029269532498 at 24 decimal places. GF-343 gives the tighter chain replay. The ten-page Candidate L contains the reciprocal Fermat result. [Increment laws and enclosure](w1-general-discovery-sol.md#3-increment-clocks-affine-maps-and-substitutions) · [Candidate L](../../papers/candidate-l-reciprocal-fermat-v1/README.md)

W1-GHJ delivered in `81039365a6e5345179cc7599b0805227ff8e7122`. R4 verifier and scope repairs landed in `1469d35bf258f4368b3beb0a2748b098f4109702`. [R4](r4-review-defghj-sonnet.md)

## Theta reconstructions and checkpoint reuse · Pre-phase T and Wave II

**Finite certificate, GF-345.** Two saved theta evaluations exceeded the old 200,000 half-period cap. Exact zero-float reconstruction at cap 250,000 yielded zero drift and equal bit counts in both cases. With lexicographically ordered pair counts, the results are as follows.

| Denominator | Half-period | Oriented sites | Pair counts for 00, 01, 10, 11 |
| --- | ---: | ---: | --- |
| 1,001,155 = 5 × 200,231 | 200,230 | 80,184,105,800 | 20,046,186,636 · 20,045,866,264 · 20,045,866,264 · 20,046,186,636 |
| 1,001,755 = 5 × 200,351 | 200,350 | 80,280,245,000 | 20,070,421,884 · 20,069,700,616 · 20,069,700,616 · 20,070,421,884 |

GF-290 provides the **Paper proof** linking these two tables to exact binary order one. The two-case retry gives no coverage claim for the rest of the gap beyond one million. Separating identity and schedule caching preserved candidate IDs, coverage, counts and Pareto frontiers on the tested domains (GF-344). Production changes and R2 closure landed in `9fc178e506696467b9c89e7512dc8bfead875c2c` and `f16eb7926cf278e79444780b64127a45c976ee7b`. Wave II synchronized the drift-core checker in `9718c015b2e0fdffdf285293b2605b3c698a199d`. [Exact theta receipt](theta-extension-receipt.json) · [Handoff and provenance](computational-research-handoff.md) · [Wave II adapters](w1-engine-proof-accessibility-sol.md)
