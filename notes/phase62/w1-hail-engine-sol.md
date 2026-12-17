# Phase 62 Wave I Hail findings

**Finite certificate.** The four packets measure the stated finite ranges. Each result below is backed by a mode-0444 SQLite seal, exact stage data, and identical optimized and unoptimized replay output. [Run ledger and replay commands](search-runs.md)

## Ternary shallow runs and near doubling

Among 32,757 cuts from 12 through 32,768, the φ scan completes 4,578 odd-wide runs. The longest has length eight and 1,454 miss the original target on all four exit probes. At 31,991 cuts the scan sees either the original target through the next ten cuts or all three trits within the next ten trits. The corresponding direct all-three counts are 30,918 for φ and 31,038 for √5.

On the 59,049-cell depth-ten phase grid, 34,129 cells are certified to hit the original target at one of offsets 0, 1 or 2. A further 247 disjoint cells start with a positive exit, miss the old target through offset 4 and contain all three trits. The combined certified grid coverage is 34,376/59,049. The first additional cell is [4402,4403]/59049. This fraction measures certified phase intervals.

For positive source pairs with cuts *m*, *n* and 0 ≤ 2*m* − *n* ≤ 12, all 72 genuine pairs pass the exact test on the fractional part of √5*w* + *r/A*. Here *A* = 3^(2*m*−*n*), *w* is the ternary word integer between the cuts and *r* is the least residue of the earlier φ floor squared modulo *A*. Four pairs occur at exact doubling, with *m* = 5,850, 10,452, 12,611 and 13,120. Among 128 avoiding words in each of the five fixed endpoint tests at deficits 0–4, the numbers passing are 7, 7, 4, 5 and 2. At deficit zero, the word integer 1004765740417928000 is an exact failing witness.

The shared-endpoint test at (*m*, 2*m*) and (*m*+1, 2*m*) also checks cuts before trit 2, independently of the positive-exit condition. At lookahead depths 5, 8 and 10 both tests pass at all 669, 659, 683 and 678 sampled genuine checkpoints for φ, √5, √2 and √8 respectively. For each root the control follows the first 20 genuine trits with a deterministic concatenation of 02002 and 00202. Each has 811 checkpoints and zero double passes at depths 8 and 10. [Wave I shared-endpoint predicate](w1-a1-ternary-shallow-sol.md#2-two-tests-at-a-shared-endpoint)

The arbitrary-shift scan evaluates 18,788 pairs per profile, with thirteen fixed lags from 1 through 377 and terminal cuts at most 1,536. It verifies the exact affine and discriminant-norm transports before taking each gcd. Among pairs with a nonzero intervening word, stripping primes {2,3,5} for the φ and √5 profiles and {2,3} for √2 and √8 leaves the following results. A zero word multiplies the norm by the square of the shift factor and is counted separately.

| Profile | Nonzero word pairs | Coprime part = 1 | Largest coprime part |
|---|---:|---:|---:|
| φ | 17,996 | 16,860 | 30,439 |
| √5 | 17,981 | 16,896 | 16,111 |
| √2 | 18,059 | 16,235 | 9,401 |
| √8 | 18,028 | 15,956 | 49,151 |
| Avoiding φ control | 17,572 | 16,650 | 28,001 |
| Doubled companion of that control | 18,482 | 17,378 | 4,411 |

The controls therefore also give many supported gcds, while the genuine profiles have explicit nontrivial coprime witnesses. [Ternary packet](manifests/p62-ternary-shallow-results.json)

## Literal ln 2 and five control origins

The two independent logarithm enclosures certify the literal ranks through the fresh *q* = 6,561 packet. Each row retains *G*, the Stoneham clock rank determined by its exact numerator, the remainder rank *B*, and the lifted value *V* = (*G* + *B* + 1) mod 36. The physical column-0 rule is checked by its two quarter floors and independently by the native sector condition. The packet reports the individual 36-bin lifted counts, the 4-by-4 letter tables for columns 0, 3 and 6, and the two-endpoint lifted tables for a common set of literal pairs. The discovery packets use *q* = 81 and 243, inherited holdouts use 729 and 2,187, and the fresh holdout uses 6,561.

| Origin | Early native | Full native | Early pooled unequal pairs | Full pooled unequal pairs | Early/full activation-preserving lag six |
|---|---:|---:|---:|---:|---|
| ln 2 | 189 | 1,602 | 410 | 3,280 | 398 / 3,228 |
| One-third | 0 | 0 | 410 | 3,280 | 398 / 3,177 |
| Fair Cantor | 0 | 0 | 410 | 3,280 | 403 / 3,227 |
| B2-coupled | 0 | 0 | 410 | 3,280 | 398 / 3,203 |
| BA-268 | 0 | 1,288 | 0 | 3,178 | 0 / 2,468 |
| X★, successive 0^t 1^t blocks | 9 | 36 | 215 | 2,321 | 84 / 504 |

The fresh early window has 820 rows and the full packet 6,561. The pooled columns select endpoints greedily by increasing right endpoint, then increasing lag. At *q* = 6,561 literal ln 2 attains the endpoint-count bound in both pooled windows. Across all packets the native row count is strictly highest for the literal origin on both windows. This ordering fails for unequal-pair counts. For example, fair Cantor supplies 403 admissible lag-six pairs early, compared with 398 for literal ln 2. The one-third control hits physical column 3 on all 6,561 fresh full rows, while its column-0 count is zero. Literal full counts in columns 0, 3 and 6 are 1,602, 1,683 and 1,609.

Among the 3,280 full literal pooled pairs, 189 have native hits at both endpoints, compared with 161 for BA-268 on those same endpoints and one for X★. The pairwise native test ties every control on the early discovery packet *q* = 243, where its literal count is zero. The fresh BA-268 early lift is identically 0. In contrast, X★ has 412 rows at lift 0 and 380 at lift 12 in that window. Its unrestricted unequal-pair maximum is 408, compared with 84 on activation-preserving lag-six returns.

The odd-part tests use the activated Taylor rays with odd parts {1,3,5,7}, {1,3} and {5,7}, and require the same activation segment and residue at both endpoints. The first group uses modulus 105. Its fresh pooled multilag families contain 405 early and 3,269 full unequal pairs. The separate exact clock-denominator grouping uses *q*/gcd(*q*, 4^lag − 1). The fresh full count in the denominator-243 class is 3,236 pairs, with 200 native hits at both endpoints. The full packet has 2,186 unequal-lift triples out of 2,187 disjoint same-label triples, with zero complete triples on the early window. [Logarithm packet](manifests/p62-ln2-pairs-results.json) · [Wave I odd-part returns](w1-b1-ln2-pairs-sol.md)

## Reflected quadratics and balanced BA-285 controls

The gate uses the old ordered-pair columns, compares the exact score to the strict interval (1,7), and weights the passing gap by its clipped length. On the genuine roots it agrees with the direct signed recurrence at every eligible gap through 131,072. The isolated signed identity holds at all 477 eligible gaps for 2 − √2 and all 473 for 2 − φ at the last cut. The entire zero-carry sets are {1,4,6,9,10} and {5,12,21}, respectively.

| Root | N | Ones | Ungated weight | G(N) | Energy at X = N/2 |
|---|---:|---:|---:|---:|---:|
| 2 − √2 | 32,768 | 16,422 | 4,084 | 1 | 90,656,600,178 |
| 2 − √2 | 65,536 | 32,907 | 8,196 | 1 | 731,062,683,087 |
| 2 − √2 | 131,072 | 65,772 | 16,276 | 1 | 5,975,182,896,282 |
| 2 − φ | 32,768 | 16,350 | 4,147 | 1 | 93,251,465,278 |
| 2 − φ | 65,536 | 32,722 | 8,280 | 1 | 721,962,288,023 |
| 2 − φ | 131,072 | 65,512 | 16,539 | 1 | 5,818,598,420,502 |

All 57,345 integer *X* from 8,192 through 65,536 meet both energy screens for each root. On every such even cut, *G*(2*X*) = 1. The exact integer inequalities place these bounded values below both designated thresholds, (2*X*)^(3/5)/20 and 7(2*X*)^(3/5)/100. The search uses the literal binary supports and gives no asymptotic bound. [Wave I energy tests and hypotheses](w1-d2-quad-gate-astra.md)

The BA-285 control uses four one-window fixtures of the published mod-4*M* snap at *M* = 4, 5, 6 and 8. At *M* = 8 the 1,633 ones have mod-8 counts (202,208,203,203,204,204,204,205), with maximum relative error 31/1633. Its ungated weight is 14,116 and its combinatorial passing weight is 3,753. The actual signed-zero weight is zero. All 1,629 isolated signed-identity checks fail for each quadratic recurrence on that support. The result shows where the off-root numerical gate and the signed root recurrence separate, even with the balanced residue bins. [Quadratic packet](manifests/p62-quad-gate-results.json)

## Multibase digit changes and discrepancy envelopes

The multibase scan uses *R*₍*b*₎(*N*) = *N*(1 − *D*₍*N*₎)/(log *N*)² and evaluates the weighted sums Σ(log *b*)*R*₍*b*₎(*N*) for the requested groups. Certified 48-digit orbit-point intervals bound the finite CDF range. Rational logarithm enclosures carry those bounds through normalization. Test orbits include the alternating bases 6 and 12 lacunary series, dyadic and ternary power-square series, the common-prime double-exponential series, an Ostrowski-intercept mechanical word, the zero-intercept Sturmian word, and one real inside a surviving Fibonacci schedule cylinder.

At *N* = 8,192 the dyadic power-square orbit has digit-change counts (6, 5,424) in bases (2,3) and (149, 172, 7,669) in bases (6,10,15). The alternating 6–12 orbit has 1,803 and 134 changes in those two bases. On a single shared height range 2^1024 through 2^2048, the dyadic series has changes (0,0,244) in the aligned (6,10,15) intervals. Both directions of the coprime (2,3) Bugeaud test find a hit throughout the dyadic orbit’s sampled geometric ranges, including the seven binary-quiet ranges. The reversed-prefix checks independently certify 20 geometric ranges on the 6-to-12 rational fixtures and 25 on the 12-to-6 fixtures. [Bugeaud, Theorem 6.8 and proof](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=150)

For the alternating orbit, *R*₆ is in [27.720670,27.720671] at 6,860 while *R*₁₂ is in [1.947581,1.947582]. At 490 the order reverses, with *R*₆ in [1.336138,1.336139] and *R*₁₂ in [3.805419,3.805420]. On the common-prime double-exponential orbit at 8,192, the same envelopes are [0.197052,0.197053] and [0.098526,0.098527]. These are finite high and low samples for the limsup/liminf comparison.

The reciprocal log constant 1/log φ is in [2.078086,2.078087]. All 24 tested alternating Fibonacci schedule variants in bases 2 and 3 lose their interval intersection by the third imposed change. The longest surviving schedule conserves two changes, with the chosen irrational in (1/4,1/3). For that orbit the weighted two-base sum at *N* = 512 is in [22.617958,22.617959]. Across all sampled orbits and cuts *N* ≥ 512 the closest weighted two-base value to the constant is [8.635592,8.635593], on the ternary power-square orbit at 512. This falsifies the tested finite schedule routes to the coefficient. [Multibase packet](manifests/p62-multibase-results.json) · [Wave I multibase conventions](w1-c1-multibase-limsup-astra.md)

Cross-model review is not independent human peer review.
