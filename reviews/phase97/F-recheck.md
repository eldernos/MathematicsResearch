# Phase 97 Package F independent recheck

**ACCEPT WITH MINOR NOTES · 0 Blocker · 0 Major · 5 Minor**

I reviewed [NativeSearch](../../notes/phase97/NativeSearch/README.md) at `a9d1c30cbb0fc343b6ab6a6fb2639263b81d84b6` against [the original twelve findings](F-review.md). HEAD matched the pin and the worktree was clean. The six major objections are resolved in substance. The five local qualifications below leave the quadratic theorems, rational-head obstruction and certified finite results intact. Line numbers refer to the pinned README unless specified.

## Closure of the original findings

| ID | Recheck | Evidence |
|---|---|---|
| M1 | Closed | Lines 89–112. With T = ⌈Δ(2A)^(N−1)/(2η)⌉ the first trace ≥ T+1 gives ε₁ᵏ > uₖ−1 ≥ T and uₖ < u₁(T+1), including k = 1. For η = 1/(4N) the length is N log₂(2A) + log₂ N + Oₓ(1), eventually within every fixed strictly larger slope. Linear iteration costs Oₓ(N²) bit operations before GF-696 §6 simulation adds a logarithmic factor. The inclusive capped solver is separate. |
| M2 | Closed with note 1 | Lines 142–172. The odd conjugate contributes a minus sign. Reading from r = s gives sign (−1)^(s+1) times the sign of x−x̄, with successive magnitude ratio (s−m)β⁻²/(s+m+2) < 1. The stated growth condition puts both odd classes within η of zero on the circle. The conclusions are lower bounds only. The finite L₂₃ = 64,079 example checks independently. |
| M3 | Closed with note 2 | Lines 182–200. Inversion of the coefficients of the s-th power gives a sum of squares for symmetric f and (−1)^s times that sum for genuinely antisymmetric g. Direct expansion of the mixed example gives 0, 0, 0, −12. The text requires odd collapse for the mixture and disclaims both a mixed-class density conclusion and any uniform lower bound on distance to an integer. |
| M4 | Closed | Lines 242–244. The old universal claim is withdrawn. I get M₂ = 10, 17 and heads 707, 61231500/17 at n = 7, 11. A uniform small tail would bound Rₙ above and below. In the successive ratio, an increment ≤ 1 gives growth of order at least n and ≥ 3 gives O(1/n). Eventual increment two contradicts the central binomial bound. Including (Mᵢ+1)! leaves a tail strictly below the geometric sum 1/(Mᵢ+1). The eleven full fractional parts are finite checks. |
| M5 | Closed with note 3 | Lines 245–248. For dyadic K ≥ 3 and ternary K ≥ 5 choose an odd prime above K/2 avoiding the radix. Exactly one summand has negative valuation after scaling. The ternary K = 4 head is 56. Machin uses separate geometric cutoffs with K₂₃₉ ≤ ⌊K₅/2⌋. The selected prime avoids 5 and 239, including the 233 and 241 substitutions, and exceeds m after lcm scaling. No distance or discrepancy bound follows. |
| M6 | Closed with note 4 | Lines 11–13, 292–330. Zero hits concern the specified lists at N = 48. The frozen test concerns one cutoff. The prefix-game comparison is confined to rules fixed before sampling and excludes source-specific information. General efficient search for π, ln 2 and e remains Open. |
| m1 | Closed | Lines 35–89 specify positive integral A, so Ax is integral by its monic polynomial. The odd bound is strict after i = 1, maximal at the last odd index, and has an extra factor 2A of slack for odd N. The guard is effective and rational. |
| m2 | Closed | Line 206 preserves algebraic integrality of both products. The denominators describe the rational trace terms before summation. For example at k = 1 the Fibonacci expression has rational part 7/5. No inference of nonintegrality of the full product is needed. |
| m3 | Closed | Lines 208–236. The determinant starts at −2 and reverses sign. Alternating signs in the recurrence give increasing magnitudes from index one. For the nearest p one adjacent determinant is nonzero. Minimality works at q = 1 since 4 < 6 ≤ 32. The strict 192 bound precedes the relaxation to 2⁻¹²q⁻², so equality in the last comparison at b = 2, N = 15 is harmless. |
| m4 | Closed | Lines 19, 263–269 count F_sur−2 rejections before a hit. GF-698 lines 90–96 and 161 give O(1+H/j+H/q) lifts, reduced for the quadratics. The block variable is h. The inclusive cap allows N+1 bits, attained at √15, N = 3. The uncapped precision uses ℓ(b−1). The verifier iterates linearly in k. |
| m5 | Closed | Lines 136–138 and verify.py 553–604 use the same (p+1)-bit floor for both roots and separately check the p-bit floor. The p+32 reference yields sufficient all-oracle bounds 18 and 13, distinct from sufficient true > 7/16 bounds 44 and 14. Neither sufficient test asserts minimality. |
| m6 | Closed with note 5 | Lines 256–261, 288, 336 and verify.py 77–87, 421–429, 649–687, 858–865, 955–958 agree on integer-root bridges, 128-bit exhaustive checks, 2,320-bit selected references, closed forms through 20 and recurrence Wronskians. The ternary denominator includes 3^(2n+1). Equal endpoint floors exclude wrap before the two one-sided window tests. |

## Five minor notes

1. **Count the larger strip once (164).** “Each boundary strip” overstates the count when N ≡ 2 or 3 modulo 4. At N = 6 the two counts are 2 and 1. Use the strip containing the class i ≡ 1 modulo 4. Its excess at the left or the complementary deficit at the right proves the printed star bound.
2. **Identify the empirical measure (200).** The stated hypotheses directly give the mixture for the formal residuals, with odd residuals zero. If the intended sequence is the actual orbit, specify vanishing trace errors as N grows. For example, with S the sum of absolute coefficients of f, pairing bounds the error at i by (AS)^i times the absolute conjugate difference times ε₁^(−k). Choosing k(N) so (AS)^N ε₁^(−k(N)) tends to zero suffices on the circle. Odd constant-term cancellation alone gives no such estimate at fixed k.
3. **Use K₅ for both Machin bases (248).** The claim that every matched cutoff is ≥ 2m+2 fails at m = 3, i = 2, b = 6·239³. Since 36 < 239, K₂₃₉ = 6, whereas K₅ = 22. Apply the lower bound only to K₂, K₃ and K₅ as appropriate. For either scaled Machin base, b ≥ 6·5ᵐ gives K₅ ≥ 2m+2. Keep the prime exclusions from line 247. The inequality p > m removes the lcm factor only.
4. **Specify the list rate (330).** [Package D §1](../../notes/phase97/PrefixGame/README.md) gives the coefficient a(ε) for one choice or a subexponential list. A prescribed budget alone need not have that rate. At positive list rate λ the boundary in bits is Hε(λ)/ln 2, and above I(ε) even an empty prefix suffices. This qualification does not change the stopping point for named constants.
5. **Label rounded values (329).** The frozen and live statistics are floored to ppm in verify.py 836–840. I obtain 0.168837300800 and 0.431546784183 truncated to twelve places. Use approximation signs or report the integer ppm floors. Both strict comparisons survive.

## Independent proof and computation checks

**Paper proof.** For each odd i, pairing with the conjugate leaves a common sign and total binomial weight 2^(i−1). The initial sample is unrestricted. The resulting star excess or deficit eventually exceeds each fixed tolerance below one half. With empty lists before N = 3 and a singleton thereafter, [GF-697 §4](../../notes/phase96/BinarySearch/README.md) gives request number at most N, deadline 2N·2^⌈√N⌉ or earlier, and inverse position at most 2(b−1). This yields zero limiting log rate for all four scans. [GF-696 §6](../../notes/phase96/Resources/README.md) charges O(T log T) simulation for fixed machines. For the capped rule the next trace is an integer ≥ 2^N+1. Subtracting its reciprocal term gives ε₁^(k+1) > 2^N. The analytic cutoffs check by 4/137 < 15/512 and 7/180 < 5/128. Circular displacement ≤ 1/32 costs ≤ 1/16 in extreme discrepancy by enlarging arcs in each direction.

**Finite certificate.** I used exact quadratic coefficient pairs for both roots, k = 1 through 8 and odd i = 1 through 15, with (A,B,C,u₁,v₁) equal to (1,0,−2,6,2), (1,−1,−1,3,1), (5,5,−1,7,1), (2,1,−4,46,8), (3,1,−1,11,3) and (3,3,−3,7,1). All 768 trace expansions agreed. Independent matrix powers gave (k, bit length) = (399,1015), (730,1014) at N = 1000 and (244,680) for A = 5, Δ = 45 at N = 200.

I recomputed extreme discrepancy as 1/N plus the range of j/N−yⱼ on the sorted grid. Across N = 4 through 136 and 4 through 89, both floor conventions gave exception lists 6,7,10,14,15,17 and 6,8,11,12 respectively. Subtracting twice the last power times the reference error, then also allowing the oracle error, reproduced both pairs of sufficient bounds. A separate 512-bit φ bracket gave the odd classes above 0.940 and below 0.225, extreme discrepancy in (0.406447, 0.406448) and star in (0.219852, 0.219853).

Using the verifier's source brackets and candidate lists, I checked the continued fractions at both endpoints through the first denominator exceeding 2^48. The range calculation reproduced the small scan hit counts and first hits, the length-16 family hits and the 316 native and 10,235 blind misses at length 48. These are surrogate decisions. Finite certificates cover only the tested inputs.

## Isolated replay and hygiene

The four package files, including the attributes file, matched their Git blobs byte for byte before and after replay. All had zero CR bytes and no private, host or local paths. The verifier AST contained zero floating or complex literals or constructors, true divisions or assertions.

On CPython 3.13.13 (Windows x86-64), each command ran in a fresh scratch directory containing just the verifier and, when required, the expected transcript.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

All four exited zero in 4.72–4.79 seconds each with empty stderr and identical 4,211-byte LF stdout matching [expected.txt](../../notes/phase97/NativeSearch/expected.txt). Its SHA-256 was `0361bcb5fba3c168566af3c827ae32508f568634f3382f94332507ebcdb0ce8b`. The [verifier](../../notes/phase97/NativeSearch/verify.py) SHA-256 was `57ba6fee6e8ee4357c29931f4119104b8168867640e0a6c4e9c1f52f5a7949ec`.

Both modes rejected each of eight separate scratch mutations with exit 1, empty stdout and the corresponding ValueError. I changed one transcript byte, removed one precision bit, accepted the 3/8 tie, halved the forward window, swapped the trace selector multipliers, tightened the right-of-zero endpoint to 1/5, changed 707 to 708 and inflated the oracle allowance from 2³²+1 to 2³⁸+1. All 16 negative tests behaved as expected.

This is a fresh agent recheck informed by the earlier findings. Cross-model review is not independent human peer review. No kernel verification, fixed-base normality verdict or benchmark status change is claimed.
