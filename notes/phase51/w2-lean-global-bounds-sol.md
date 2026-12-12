# Phase 51 Wave II Track L Lean formalization

## Kernel-verified results

- **Quadratic binary counts.** Let $x$ be an irrational real root of an integral quadratic with positive leading coefficient $A=2^r q$. Under the dyadic Ridout hypothesis, both canonical greedy binary digit counts divided by $\sqrt N$ eventually exceed $\sqrt{(10899/10000)\kappa(q)}$. In Lean, `quadratic_binary_digits_strict_of_dyadic` requires only $q > 0$ (neither oddness of $q$ nor primitivity of the polynomial is assumed; odd $q$ on the primitive polynomial gives the sharp constant, whereas even $q$ still holds with a weaker value such as $\kappa(2)=1$ versus $\kappa(1)=2$). For odd $q$, the doubling permutation uses representatives $1,\ldots,q$, with $q$ representing zero. A totient-length sum repeats the underlying cycle and the minimum is attained. The kernel evaluates $\kappa(1)=2$ and $\kappa(9)=1$. For both digits of $\sqrt 2$ and the golden ratio (`ClassicalDigitBounds.goldenRatio = (1 + Real.sqrt 5)/2`), the threshold is $\sqrt{21798/10000}\approx1.476415$. The kernel proves that this exceeds the Phase 50 threshold $\sqrt{2(1+1/(4\pi(\pi+1)))}$, which exceeds $\sqrt 2$. The implication holds for any integral equation with the stated leading coefficient. Using the primitive polynomial fixes $q$ intrinsically. Revised after cross-provider adversarial Lean audit [`R2-Lean-Opus`](r2-lean-review-opus.md) (**Accept with minor fixes**, 0 Critical / 0 Major).
- **Uniform interval estimate.** The signed carry equals the shifted tail. An occupied ordered pair gives positive carries through the initial portion of a long gap, and the Ridout witness bounds the remaining portion. Good cuts give doubling modulo $2A$. After the dyadic factor has accumulated, a full block supplies the minimum cycle weight. A sliding-window estimate charges each bad cut by the windows it spoils. A right margin controls the tails beyond the upper endpoint. The resulting inequality holds for all $u\le v\le N$ with one error bound $\varepsilon N+D C_1(N)+P$. The sparse-scale corollary supplies the uniform little-o estimate. The complement carry satisfies $T'_k-T_k=A(k-1-2S(k))-B$ exactly.
- **Finite Fourier transfer.** The cosine transform of the atomic difference measure equals the squared norm of the atomic transform and the norm of the atomic sum transform. Eight dyadic Bernstein cells verify cosine positivity and fourteen verify the squared sine cap. Each cell checks an integer-scaled polynomial identity and uses the pointwise nonnegativity of the Bernstein basis. With $L=1000110$, the exact objective exceeds $5633642896/5168950875>10899/10000$. Mathlib's `Real.pi_lt_d20` implies $\pi<355/113$. A finite mesh transfers the interval estimate to tests with a uniform Lipschitz bound. The five even harmonics use their zero uniform integrals and the projection onto the norm of the atomic sum transform. The six odd harmonics use their exact sine integrals.
- **Euler denominator valuations.** The reversed finite Padé sum follows from the denominator recurrence. At odd $k$, the adjacent difference gives $v_2(B_k)=1+v_2(k+1)$. At positive even $k$, the adjacent sum factors by $k(k+2)$, and the remaining normalized sum has valuation two. The thirteen-term polynomial congruence holds for every integer substitution parameter modulo $8192$. Every later term has valuation at least three or vanishes. Growth excludes powers of two for $k\ge3$, leaving $B_1=4$ and $B_2=32$. The convergent denominator recurrence with Euler's coefficients has exactly the power-of-two values $1,4,32$.
- **Additive–multiplicative partition.** At every position the $b-1$ translated digits omit precisely the complement of the digit of $(b-1)x$. Summing the pointwise identity conserves every prefix, including $N=0$. The half-open convention covers all real $x$, including terminating expansions. At each prefix some tuple entry contributes at least $N/b$, and some fixed entry has upper frequency at least $1/b$.

## Lean-supported paper proof and external input

- **Lean-supported paper proof.** The named quadratic conclusions use Ridout's restricted-denominator theorem to discharge `RidoutDyadic`. The classification for the actual convergents of $e$ uses the established identification of its regular continued fraction. The canonical greedy digit identities and the denominator-column formulas are kernel-verified. The stronger mixed-frequency bound in Wave I remains a paper result. [Quadratic proof](w1-a1-quadratics-extremal-sol.md) · [Euler proof](w1-de-classical-labs-astra.md) · [Digit partition proof](w1-f-synthesis-obligations-neon.md)
- **External input.** The dyadic application of Ridout's theorem and Euler's regular continued-fraction expansion identify the arithmetic inputs for the named constants. The digit-partition theorem is unconditional. Cross-model review is not independent human peer review.

## Public source declarations

- [`digit_partition_at`](../../NormalityChecker/GlobalArithmeticBounds.lean#L155) at line 155
- [`digit_partition_count`](../../NormalityChecker/GlobalArithmeticBounds.lean#L185) at line 185
- [`digitPartitionCount`](../../NormalityChecker/GlobalArithmeticBounds.lean#L200) at line 200
- [`sum_digitPartitionCount`](../../NormalityChecker/GlobalArithmeticBounds.lean#L204) at line 204
- [`exists_digitPartitionCount_ge_mean`](../../NormalityChecker/GlobalArithmeticBounds.lean#L217) at line 217
- [`exists_digitPartitionCount_limsup_ge`](../../NormalityChecker/GlobalArithmeticBounds.lean#L230) at line 230
- [`quadraticCosineTest`](../../NormalityChecker/GlobalArithmeticBounds.lean#L728) at line 728
- [`quadraticSineTest`](../../NormalityChecker/GlobalArithmeticBounds.lean#L737) at line 737
- [`quadraticCosineTest_nonneg`](../../NormalityChecker/GlobalArithmeticBounds.lean#L743) at line 743
- [`quadraticSineTest_abs_le`](../../NormalityChecker/GlobalArithmeticBounds.lean#L776) at line 776
- [`quadraticFourier_rational_gain`](../../NormalityChecker/GlobalArithmeticBounds.lean#L786) at line 786
- [`atomPhase`](../../NormalityChecker/GlobalArithmeticBounds.lean#L801) at line 801
- [`atomicFourier`](../../NormalityChecker/GlobalArithmeticBounds.lean#L804) at line 804
- [`atomic_fourier_sum_difference`](../../NormalityChecker/GlobalArithmeticBounds.lean#L825) at line 825
- [`atomicPairTest`](../../NormalityChecker/GlobalArithmeticBounds.lean#L867) at line 867
- [`atomic_quadratic_dual`](../../NormalityChecker/GlobalArithmeticBounds.lean#L922) at line 922
- [`quadratic_threshold_gt_previous`](../../NormalityChecker/GlobalArithmeticBounds.lean#L956) at line 956
- [`padeDenominator`](../../NormalityChecker/GlobalArithmeticBounds.lean#L971) at line 971
- [`eulerEvenDenominator`](../../NormalityChecker/GlobalArithmeticBounds.lean#L977) at line 977
- [`padeEvenTerm`](../../NormalityChecker/GlobalArithmeticBounds.lean#L982) at line 982
- [`pade_polynomial_mod8192`](../../NormalityChecker/GlobalArithmeticBounds.lean#L989) at line 989
- [`padeDenominator_pos`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1002) at line 1002
- [`padeDenominator_odd`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1011) at line 1011
- [`eulerEvenDenominator_gt_dyadicBound`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1047) at line 1047
- [`eulerEvenDenominator_initial`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1066) at line 1066
- [`padeFactor`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1072) at line 1072
- [`padeCoefficient`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1112) at line 1112
- [`padeDenominator_eq_signed_sum`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1133) at line 1133
- [`padeCenter`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1169) at line 1169
- [`padeDenominator_adjacent`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1242) at line 1242
- [`padeEvenTerm_dvd_eight_pow`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1281) at line 1281
- [`padeNormalizedTerm`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1304) at line 1304
- [`padeNormalized_prefix_valuation`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1336) at line 1336
- [`padeNormalized_valuation`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1380) at line 1380
- [`eulerEvenDenominator_valuation_even`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1447) at line 1447
- [`eulerEvenDenominator_valuation_odd`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1610) at line 1610
- [`eulerEvenDenominator_power_two_iff`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1637) at line 1637
- [`euler_convergent_dyadic_values`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1684) at line 1684
- [`eulerConvergentDenominator`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1757) at line 1757
- [`eulerConvergentDenominator_columns`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1810) at line 1810
- [`eulerConvergentDenominator_power_two_iff`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1819) at line 1819
- [`signedQuadraticCarry`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1831) at line 1831
- [`complementBits`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1837) at line 1837
- [`signedQuadraticCarry_complement`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1875) at line 1875
- [`signedQuadraticCarry_modEq`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1887) at line 1887
- [`doublingRepresentative`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1898) at line 1898
- [`doublingOrbitWeight`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1901) at line 1901
- [`doublingMinimumWeight`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1904) at line 1904
- [`doublingKappa`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1908) at line 1908
- [`doublingMinimumWeight_le`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1924) at line 1924
- [`doublingKappa_one`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1928) at line 1928
- [`doublingKappa_nine`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1932) at line 1932
- [`doublingCycle_lower`](../../NormalityChecker/GlobalArithmeticBounds.lean#L1937) at line 1937
- [`signedQuadraticCarry_hasSum`](../../NormalityChecker/GlobalArithmeticBounds.lean#L2000) at line 2000
- [`signedQuadraticCarry_positive_of_gap`](../../NormalityChecker/GlobalArithmeticBounds.lean#L2056) at line 2056
- [`signedQuadraticCarry_gap_of_dyadic`](../../NormalityChecker/GlobalArithmeticBounds.lean#L2113) at line 2113
- [`signedQuadraticCarry_good_block`](../../NormalityChecker/GlobalArithmeticBounds.lean#L2146) at line 2146
- [`badQuadraticCut`](../../NormalityChecker/GlobalArithmeticBounds.lean#L2233) at line 2233
- [`signedQuadraticCarry_interval_lower`](../../NormalityChecker/GlobalArithmeticBounds.lean#L2239) at line 2239
- [`signedQuadraticCarry_interval_upper`](../../NormalityChecker/GlobalArithmeticBounds.lean#L2413) at line 2413
- [`badQuadraticCut_coverage`](../../NormalityChecker/GlobalArithmeticBounds.lean#L2626) at line 2626
- [`binaryPairs_interval_of_dyadic`](../../NormalityChecker/GlobalArithmeticBounds.lean#L2709) at line 2709
- [`quadraticSineTest_integral`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3074) at line 3074
- [`doublingKappa_pos`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3245) at line 3245
- [`binaryOnes_eventually_strict_of_interval`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3253) at line 3253
- [`ridoutDyadic_add_int`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3335) at line 3335
- [`ridoutDyadic_neg`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3359) at line 3359
- [`quadratic_binaryOnes_strict_of_dyadic`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3398) at line 3398
- [`quadratic_binary_digits_strict_of_dyadic`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3411) at line 3411
- [`sqrt_two_binary_digits_strict_of_dyadic`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3467) at line 3467
- [`golden_ratio_binary_digits_strict_of_dyadic`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3476) at line 3476
- [`doublingRepresentative_totient_period`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3493) at line 3493
- [`doublingMinimumWeight_attained`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3504) at line 3504
- [`binaryPairs_interval_eventually_of_sparse`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3534) at line 3534
- [`quadratic_threshold_comparison`](../../NormalityChecker/GlobalArithmeticBounds.lean#L3557) at line 3557

## Hail gate receipts

The final run used Hail's `~/phase38-full-gate` checkout at `5cb51ebd` and Lean 4.36.0. The remote path was initialized with the Elan and Node directories specified for this track. The final source was built and checked with the following outcomes.

```text
local SHA-256=4b158cb81a5e5220c193341c32b054a288b36c7d99fbc748d9e9a63ade3ab70b
SCP upload exit=0 (three LF-only files)
Hail checkout HEAD=5cb51ebd
Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
module header check exit=0
source SHA-256=4b158cb81a5e5220c193341c32b054a288b36c7d99fbc748d9e9a63ade3ab70b
local/remote SHA-256 equality exit=0
forbidden-token grep exit=1 (0 matches)
✔ [7612/7613] Built NormalityChecker.GlobalArithmeticBounds (28s)
Build completed successfully (7613 jobs).
lake build exit=0 warnings=0
lake env leanchecker exit=0
two-line public import probe exit=0
EXPORT_COUNT=137
import-based #print axioms audit exit=0 declarations=137 disallowed_axioms=0 warnings=0
scratch cleanup exit=0 (directory absent)
```

The build target was `lake build NormalityChecker.GlobalArithmeticBounds`. Kernel replay used `lake env leanchecker NormalityChecker.GlobalArithmeticBounds`. The import probe used `lake env lean` with this file.

```lean
module
public import NormalityChecker.GlobalArithmeticBounds
```

The audit imported the module, enumerated names under `NormalityChecker.GlobalArithmeticBounds` in the resulting environment, and issued `#print axioms` once per name. It covered all 75 source declarations listed above and 62 Lean-generated declarations. The list below normalizes line wrapping and records each dependency set with the relevant source line. For generated names, the line refers to the enclosing declaration.

```text
 801  atomPhase  [propext, Classical.choice, Quot.sound]
 801  atomPhase.eq_1  [propext, Classical.choice, Quot.sound]
 804  atomicFourier  [propext, Classical.choice, Quot.sound]
 867  atomicPairTest  [propext, Classical.choice, Quot.sound]
 867  atomicPairTest.eq_1  [propext, Classical.choice, Quot.sound]
 825  atomic_fourier_sum_difference  [propext, Classical.choice, Quot.sound]
 922  atomic_quadratic_dual  [propext, Classical.choice, Quot.sound]
2233  badQuadraticCut  [propext, Classical.choice, Quot.sound]
2233  badQuadraticCut.eq_1  [propext, Classical.choice, Quot.sound]
2626  badQuadraticCut_coverage  [propext, Classical.choice, Quot.sound]
3253  binaryOnes_eventually_strict_of_interval  [propext, Classical.choice, Quot.sound]
3534  binaryPairs_interval_eventually_of_sparse  [propext, Classical.choice, Quot.sound]
2709  binaryPairs_interval_of_dyadic  [propext, Classical.choice, Quot.sound]
1837  complementBits  []
1837  complementBits.eq_1  []
1837  complementBits.eq_2  []
 200  digitPartitionCount  [propext, Classical.choice, Quot.sound]
 200  digitPartitionCount.eq_1  [propext, Classical.choice, Quot.sound]
 155  digit_partition_at  [propext, Classical.choice, Quot.sound]
 185  digit_partition_count  [propext, Classical.choice, Quot.sound]
1937  doublingCycle_lower  [propext, Classical.choice, Quot.sound]
1908  doublingKappa  [propext, Classical.choice, Quot.sound]
1908  doublingKappa.eq_1  [propext, Classical.choice, Quot.sound]
1932  doublingKappa_nine  [propext, Classical.choice, Quot.sound]
1928  doublingKappa_one  [propext, Classical.choice, Quot.sound]
3245  doublingKappa_pos  [propext, Classical.choice, Quot.sound]
1904  doublingMinimumWeight  [propext, Classical.choice, Quot.sound]
3504  doublingMinimumWeight_attained  [propext, Classical.choice, Quot.sound]
1924  doublingMinimumWeight_le  [propext, Classical.choice, Quot.sound]
1901  doublingOrbitWeight  [propext, Classical.choice, Quot.sound]
1898  doublingRepresentative  [propext]
1898  doublingRepresentative.eq_1  [propext]
3493  doublingRepresentative_totient_period  [propext, Classical.choice, Quot.sound]
1757  eulerConvergentDenominator  []
1757  eulerConvergentDenominator._f  []
1757  eulerConvergentDenominator._sunfold  []
1757  eulerConvergentDenominator._unsafe_rec  []
1757  eulerConvergentDenominator.eq_1  []
1757  eulerConvergentDenominator.eq_2  []
1757  eulerConvergentDenominator.eq_3  []
1810  eulerConvergentDenominator_columns  [propext, Classical.choice, Quot.sound]
1819  eulerConvergentDenominator_power_two_iff  [propext, Classical.choice, Quot.sound]
 977  eulerEvenDenominator  []
 977  eulerEvenDenominator.eq_1  []
1047  eulerEvenDenominator_gt_dyadicBound  [propext, Classical.choice, Quot.sound]
1066  eulerEvenDenominator_initial  []
1637  eulerEvenDenominator_power_two_iff  [propext, Classical.choice, Quot.sound]
1447  eulerEvenDenominator_valuation_even  [propext, Classical.choice, Quot.sound]
1610  eulerEvenDenominator_valuation_odd  [propext, Classical.choice, Quot.sound]
1684  euler_convergent_dyadic_values  [propext, Classical.choice, Quot.sound]
 217  exists_digitPartitionCount_ge_mean  [propext, Classical.choice, Quot.sound]
 230  exists_digitPartitionCount_limsup_ge  [propext, Classical.choice, Quot.sound]
3476  golden_ratio_binary_digits_strict_of_dyadic  [propext, Classical.choice, Quot.sound]
1169  padeCenter  [propext, Classical.choice, Quot.sound]
1169  padeCenter.eq_1  [propext, Classical.choice, Quot.sound]
1112  padeCoefficient  [propext, Classical.choice, Quot.sound]
1112  padeCoefficient.eq_1  [propext, Classical.choice, Quot.sound]
 971  padeDenominator  []
 971  padeDenominator._f  []
 971  padeDenominator._sunfold  []
 971  padeDenominator._unsafe_rec  []
 971  padeDenominator.eq_1  []
 971  padeDenominator.eq_2  []
 971  padeDenominator.eq_3  []
 971  padeDenominator.match_1  []
1242  padeDenominator_adjacent  [propext, Classical.choice, Quot.sound]
1133  padeDenominator_eq_signed_sum  [propext, Classical.choice, Quot.sound]
1011  padeDenominator_odd  [propext, Quot.sound]
1002  padeDenominator_pos  [propext, Quot.sound]
 982  padeEvenTerm  [propext]
 982  padeEvenTerm._f  [propext]
 982  padeEvenTerm._sunfold  [propext]
 982  padeEvenTerm._unsafe_rec  [propext]
 982  padeEvenTerm.eq_1  [propext]
 982  padeEvenTerm.eq_2  [propext]
 982  padeEvenTerm.eq_3  [propext]
 982  padeEvenTerm.eq_4  [propext]
 982  padeEvenTerm.match_1  []
1281  padeEvenTerm_dvd_eight_pow  [propext, Classical.choice, Quot.sound]
1072  padeFactor  [propext, Classical.choice, Quot.sound]
1072  padeFactor.eq_1  [propext, Classical.choice, Quot.sound]
1304  padeNormalizedTerm  [propext, Classical.choice, Quot.sound]
1304  padeNormalizedTerm.eq_1  [propext, Classical.choice, Quot.sound]
1336  padeNormalized_prefix_valuation  [propext, Classical.choice, Quot.sound]
1380  padeNormalized_valuation  [propext, Classical.choice, Quot.sound]
 989  pade_polynomial_mod8192  [propext, Classical.choice, Quot.sound]
 728  quadraticCosineTest  [propext, Classical.choice, Quot.sound]
 728  quadraticCosineTest._proof_1  [propext]
 728  quadraticCosineTest._proof_10  [propext]
 728  quadraticCosineTest._proof_11  [propext]
 728  quadraticCosineTest._proof_12  [propext]
 728  quadraticCosineTest._proof_13  [propext]
 728  quadraticCosineTest._proof_14  [propext]
 728  quadraticCosineTest._proof_15  [propext]
 728  quadraticCosineTest._proof_16  [propext]
 728  quadraticCosineTest._proof_17  [propext]
 728  quadraticCosineTest._proof_18  [propext]
 728  quadraticCosineTest._proof_19  [propext]
 728  quadraticCosineTest._proof_2  [propext]
 728  quadraticCosineTest._proof_20  [propext]
 728  quadraticCosineTest._proof_21  [propext]
 728  quadraticCosineTest._proof_22  [propext]
 728  quadraticCosineTest._proof_3  [propext]
 728  quadraticCosineTest._proof_4  [propext]
 728  quadraticCosineTest._proof_5  [propext]
 728  quadraticCosineTest._proof_6  [propext]
 728  quadraticCosineTest._proof_7  [propext]
 728  quadraticCosineTest._proof_8  [propext]
 728  quadraticCosineTest._proof_9  [propext]
 743  quadraticCosineTest_nonneg  [propext, Classical.choice, Quot.sound]
 786  quadraticFourier_rational_gain  [propext, Classical.choice, Quot.sound]
 737  quadraticSineTest  [propext, Classical.choice, Quot.sound]
 776  quadraticSineTest_abs_le  [propext, Classical.choice, Quot.sound]
3074  quadraticSineTest_integral  [propext, Classical.choice, Quot.sound]
3398  quadratic_binaryOnes_strict_of_dyadic  [propext, Classical.choice, Quot.sound]
3411  quadratic_binary_digits_strict_of_dyadic  [propext, Classical.choice, Quot.sound]
3557  quadratic_threshold_comparison  [propext, Classical.choice, Quot.sound]
 956  quadratic_threshold_gt_previous  [propext, Classical.choice, Quot.sound]
3335  ridoutDyadic_add_int  [propext, Classical.choice, Quot.sound]
3359  ridoutDyadic_neg  [propext, Classical.choice, Quot.sound]
1831  signedQuadraticCarry  [propext, Classical.choice, Quot.sound]
1831  signedQuadraticCarry._f  [propext, Classical.choice, Quot.sound]
1831  signedQuadraticCarry._sunfold  [propext, Classical.choice, Quot.sound]
1831  signedQuadraticCarry._unsafe_rec  [propext, Classical.choice, Quot.sound]
1831  signedQuadraticCarry.eq_1  [propext, Classical.choice, Quot.sound]
1831  signedQuadraticCarry.eq_2  [propext, Classical.choice, Quot.sound]
1831  signedQuadraticCarry.match_1  []
1875  signedQuadraticCarry_complement  [propext, Classical.choice, Quot.sound]
2113  signedQuadraticCarry_gap_of_dyadic  [propext, Classical.choice, Quot.sound]
2146  signedQuadraticCarry_good_block  [propext, Classical.choice, Quot.sound]
2000  signedQuadraticCarry_hasSum  [propext, Classical.choice, Quot.sound]
2239  signedQuadraticCarry_interval_lower  [propext, Classical.choice, Quot.sound]
2413  signedQuadraticCarry_interval_upper  [propext, Classical.choice, Quot.sound]
1887  signedQuadraticCarry_modEq  [propext, Classical.choice, Quot.sound]
2056  signedQuadraticCarry_positive_of_gap  [propext, Classical.choice, Quot.sound]
3467  sqrt_two_binary_digits_strict_of_dyadic  [propext, Classical.choice, Quot.sound]
 204  sum_digitPartitionCount  [propext, Classical.choice, Quot.sound]
```


