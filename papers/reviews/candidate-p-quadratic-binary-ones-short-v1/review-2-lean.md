# Independent Referee Report: Lean 4 Translation and Formal Correspondence

- **Reviewer:** Grok 4.7 / Cursor
- **Role:** Independent Lean 4 Translation & Correspondence Referee (Referee 2)
- **Edition:** candidate-p-quadratic-binary-ones-short-v1, version 1.0
- **Date:** 2026-12-12
- **Pinned formal commit:** `3a5340bcc04018353848c9b7a4bef005eb28b91f` (repository HEAD; working tree of the audited Lean files is clean at this commit)
- **Manuscript:** `papers/candidate-p-quadratic-binary-ones-short-v1/`
- **Review status:** AI model review; not independent human peer review

Sources read: `paper.tex`, `VERIFICATION.md`, `metadata.toml`, `README.md`, `submission/alphaxiv.md`, `submission/reviewer-packet.md`, and the cited declarations in `NormalityChecker/Phase58AllRadixQuadratic.lean`, `Phase58SaturationEndpoint.lean`, `Phase57QuadraticFamily.lean`, `ClassicalDigitBounds.lean`, `Phase55ClassicalRecurrence.lean`, `Phase56Quadratic2320.lean`, `GlobalArithmeticBounds.lean`, `Basic.lean`, and `SimpleNormalityKernel.lean`.

---

## Verdict

**Accept.**

The printed statements of Theorem A and Theorem B are faithful specializations of kernel theorems at the pinned commit. Indexing, strictness, the endpoint discharge, the constant `1/480`, the two named quadratic pairs, and the evidence labels all match the Lean source. The appendix certificate is a separate finite test, and the manuscript says so.

No critical, major, or minor defects require a repair.

---

## Scope of the audit

The audit checked every Lean declaration cited in `paper.tex` and `VERIFICATION.md` against the source at `3a5340bcc04018353848c9b7a4bef005eb28b91f`, including the indexing translation for `C_1(N;x)`, the hypotheses under H, the discharge of `SaturationEndpoint`, the strictness of both displayed inequalities, the gap between `overshootConstant` and `1/480`, the appendix-versus-Phase-56 boundary, line-number pins, and `sorry` / `axiom` hygiene.

`metadata.toml` records the same pin and the identifiers GF-512 and GF-513. `README.md`, `submission/alphaxiv.md`, and `submission/reviewer-packet.md` use the same two labels as the verification map: Lean-supported paper proof for the printed theorems, and Kernel-verified for the paired family declarations.

---

## Critical findings

None.

## Major findings

None.

## Minor findings

None.

---

## Endpoint discharge

`SaturationEndpoint` is an interface at `Phase57QuadraticFamily.lean:665`:

```text
Saturated a → ∃ᶠ X, endpointConstant * X^(3/5) ≤ intervalDefect a 0 (2*X)
```

It is discharged in this order, with no remaining premise that any particular quadratic is saturated, and with no `sorry`.

| Step | Declaration | What it contributes |
| --- | --- | --- |
| 1 | `saturationEndpoint_proved` `Phase58SaturationEndpoint.lean:1555` | For every coefficient stream with `a 0 = 0` and `0 ≤ a i ≤ 1`, `SaturationEndpoint a`. The proof calls `saturationEndpoint_of_profile_and_energy` (`:1199`) on `saturated_prefix_profile` (`:1059`) and `saturated_frequent_energy` (`:1505`). |
| 2 | `binary_saturationEndpoint` `:1783` | `SaturationEndpoint (binaryCoefficient x)` for every real `x`, by `saturationEndpoint_proved rfl (binaryCoefficient_bounds x)`. The zero sentinel is `rfl`. The bit bounds are `binaryCoefficient_bounds`. |
| 3 | `monic_quadratic_overshoot_of_endpoint` `:1737` | Still takes an explicit `SaturationEndpoint (binaryCoefficient x)` premise and returns `QuadraticOvershoot`. |
| 4 | `monic_quadratic_overshoot` `:1788`, call at `:1791` | Passes `(binary_saturationEndpoint x)` into step 3. The statement that remains has irrationality of the larger root, `x' < x`, and integral sum and product. |
| 5 | `irreducible_monic_quadratic_overshoot` `:1801` | From irreducibility over `ℚ`, `x' < x`, and both monic equations, obtains Vieta (`quadratic_vieta` `:1933`) and irrationality (`irrational_of_irreducible_monic_quadratic` `:1942`), then calls step 4. |
| 6 | `binary_one_over_480_of_overshoot` `:1768` | From `QuadraticOvershoot`, instantiates the coefficient `1/480` because `overshootConstant_gt_one_over_480` (`Phase57QuadraticFamily.lean:587`) gives `1/480 < overshootConstant`. |

`paper.tex:482–483` states that the endpoint implication is proved for every binary stream with `a_0 = 0`. That is the content of steps 1–2. The bit bounds are part of `binaryCoefficient_bounds`, which holds for every real input.

The printed proof of Theorem B (`paper.tex:341–342`) discharges the same hypothesis in the opposite expository order: an assumed failure produces `L(N) = o(N)`, which is `Saturated`, and Proposition 5.1 then applies. Both routes close the premise.

---

## Strictness and the constant `1/480`

| Claim | Lean inequality | Quantifier | Printed form |
| --- | --- | --- | --- |
| Theorem A | `sqrt((23/20) * radixK b) * sqrt N < nonzeroCount b x N` at `monic_allRadix_eventually_23_20` `:1320` | `∀ᶠ N` (all sufficiently large `N`) | `C_1(N;x) > √(23N/10)` for every `N ≥ N_0` (`paper.tex:37–41`) |
| Binary factor | `radixK 2 = 2` at `radixK_base2` `:1568` | equality | `√((23/20)·2) √N = √(23N/10)`, recorded in `VERIFICATION.md:26` |
| Theorem B | `(1/480) * N^(1/10) < wordCount 2 1 x 1 N - sqrt(8*N/π)` at `binary_one_over_480_of_overshoot` `:1768–1773` | `∃ᶠ N` (arbitrarily large `N`) | `C_1(N;x) > √(8N/π) + N^(1/10)/480` for some `N ≥ M`, every `M ≥ 1` (`paper.tex:43–47`) |
| Endpoint defect | `endpointConstant * X^(3/5) ≤ intervalDefect a 0 (2*X)` at `SaturationEndpoint` `:665–667` and `finite_endpoint_of_column_estimates` `:468–474` | frequent, non-strict | Proposition 5.1 uses `L(2N) ≥ η N^(3/5)` (`paper.tex:239–241`) |
| Exact coefficient | `overshootConstant = endpointConstant * 2^(-(3/5)) / (6 * leadingConstant)` at `:25–30` | definition | `η/(6c·2^(3/5))`, with `c = √(8/π)` and `η = (40√3)^(-4/5)` |
| Rational threshold | `1/480 < overshootConstant` at `:587` | strict | The printed addend is `1/480`, which is admissible because `QuadraticOvershoot` allows every `K < overshootConstant` (`:1702–1705`) |

The strictness of Theorem B comes from `K < overshootConstant`, not from the endpoint inequality. The endpoint lower bound on `L(2N)` is non-strict. The envelope upper bound is `L(N) ≤ 6 c K N^(3/5) + H √N` (`defect_from_overshoot_envelope` `:688–696`). Their comparison is strict once `K = 1/480`.

`leadingConstant * sqrt N = sqrt(8*N/π)` is the identity proved inside `binary_one_over_480_of_overshoot` (`:1775–1778`). The normalized ratio of the addend to `√N` is `N^(-2/5)/480`, as in `paper.tex:50–51` and `VERIFICATION.md:30`.

`sqrtCountBounds` (`Phase58AllRadixQuadratic.lean:71–75`) is a different statement. Its eventual clause gives every constant strictly below `√K`, and its frequent clause gives every constant strictly below `2√(K/π)`. At `K = 2` the frequent threshold is `√(8/π)`, with no `N^(1/10)` excess. The warning in `VERIFICATION.md:26` is accurate: line 1320 is the declaration that carries the strict `23/20` bound.

---

## Definitions and indexing

Paper definition (`paper.tex:28–35`):

```text
a_j(z) = ⌊2^j z⌋ - 2⌊2^(j-1) z⌋
C_1(N;z) = #{1 ≤ j ≤ N : a_j(z) = 1}
```

The count uses fractional positions `1` through `N`. The integer part is excluded. Starts are `0 ≤ n < N`.

| Lean object | Location | Correspondence |
| --- | --- | --- |
| `shift b x n = Int.fract(b^n * x)` | `Basic.lean:15` | Fractional part after `n` shifts, including negative `x`. Mathlib `Int.fract` lies in `[0,1)`. |
| `wordAt b L x n = ⌊b^L * shift b x n⌋₊` | `SimpleNormalityKernel.lean:65–66` | Length `1`, base `2`: `⌊2 {2^n x}⌋`. For every real `x` this equals `a_{n+1}(x)`, because `⌊2{t}⌋ = ⌊2t⌋ - 2⌊t⌋` with `t = 2^n x`. |
| `wordCount b L x v N` | `:69–70` | Number of starts `n ∈ {0,…,N-1}` with that word. No factor `1/N`. For `v = 1`, `L = 1`, `b = 2` this is `C_1(N;x)`. |
| `binaryCoefficient y 0 = 0`, `binaryCoefficient y (n+1) = wordAt 2 1 y n` | `ClassicalDigitBounds.lean:550–552` | Sentinel at index `0`. Positions `1` through `N` are the fractional bits. |
| `binaryOnes a N = ∑_{j < N} a(j+1)` | `:1585` | Sum of coefficients `1` through `N`. With bits in `{0,1}` this is the one-count. |
| `binaryOnes_eq_one_count` | `Phase57QuadraticFamily.lean:803–804` | `binaryOnes (binaryCoefficient x) N = wordCount 2 1 x 1 N`. |
| `binaryPairs a N = ∑_{k < N} squareCoefficient a (k+1)` | `ClassicalDigitBounds.lean:1588` | Ordered pairs with column in `1` through `N`, including the diagonal. Matches `V(N) = V_{(0,N]}`. |
| `squareCoefficient` | `:608–609` | Antidiagonal convolution. With `a_0 = 0` this is the paper's `r_j`. |
| `digitCount` / `nonzeroCount` / `nonmaxCount` | `Phase57QuadraticFamily.lean:874–884` | Counts of starts `n < N`. In base `2`, a nonzero digit is `1` and a nonmaximal digit is `0`. |
| `nonmaxCount_eq_nonzeroCount_conjugate` | `Phase58AllRadixQuadratic.lean:1275–1277` | `nonmaxCount b x' = nonzeroCount b x` when `x + x'` is an integer and `x` is irrational. In base `2` this is `C_0(N;x') = C_1(N;x)` for every `N`. |
| `trace_digit_complement` | `Phase57QuadraticFamily.lean:134–136` | `wordAt b 1 x' n + wordAt b 1 x n = b - 1`. In base `2` the fractional bits sum to `1`. |
| `intervalDefect` / `intervalPairMass` | `Phase57QuadraticFamily.lean:32–36` | Sums over `Ico l u` of the column `n+1`, that is columns `l+1` through `u`, the paper's interval `(l,u]`. |
| `carryAllowance` | `:38–39` | `(8 + 2B) * binaryOnes a N + 2B + 5`, the paper's `A`. |
| `quadraticCarry a (-B) (-C)` | `ClassicalDigitBounds.lean:639–641` | `T_0 = C` and `T_{k+1} = 2 T_k - r_{k+1} - B a_{k+1}`. |
| `positiveCarry_bounds` | `Phase57QuadraticFamily.lean:184–188` | `1 ≤ T_n ≤ binaryOnes a n + B + 2` for every `n ≥ 0`, including the initial cut. |

`root_translate_positive` (`Phase57QuadraticFamily.lean:70–75`) produces `0 < {x} < 1`, integral `B = 2⌊x⌋ - s > 0`, integral `C = s⌊x⌋ - ⌊x⌋² - p > 0`, and `{x}² + B{x} = C`, for an irrational larger root, without a sign assumption on `x`. The paper's floor-difference digits agree with `wordAt` for negative inputs because `2⌊t⌋` is an integer. The same theorem also proves `C ≤ B`, which the printed text does not need.

---

## Hypotheses, Vieta, and the two examples

H in `VERIFICATION.md` is: `s, p ∈ ℤ`, `x' < x`, both roots of `X² - sX + p = 0`, and the polynomial irreducible over `ℚ`.

| Printed hypothesis | Lean discharge |
| --- | --- |
| Irreducibility implies the larger root is irrational | `irrational_of_irreducible_monic_quadratic` `:1942–1945` |
| Sum `s` and product `p` | `quadratic_vieta` `:1933–1936`, specialized at `A = 1` inside `irreducible_monic_quadratic_overshoot` `:1806–1808` |
| `y = x - ⌊x⌋ ∈ (0,1)`, `B > 0`, `C > 0`, `y² + By = C` | `root_translate_positive` `:70–75` |
| Complementary fractional bits | `trace_digit_complement` `:134–136` and `trace_fract` `:119` |
| Root order `x' < x` | Explicit hypothesis of the family theorems. Both example proofs discharge it. |

`concrete_radical_quadratic_overshoot` (`Phase58SaturationEndpoint.lean:2021–2024`) proves `QuadraticOvershoot (sqrt 2) (-sqrt 2)` by showing `2` is not a square and calling `monic_quadratic_overshoot` with sum `0` and product `-2`. `golden_ratio_quadratic_overshoot` (`:2059–2064`) proves `QuadraticOvershoot goldenRatio (1 - goldenRatio)` with sum `1` and product `-1`. `golden_ratio_data` (`:2048–2056`) proves `1 < φ < 2` and `φ² - φ - 1 = 0`.

The row in `VERIFICATION.md:11` labels the explicit data `(s,p) = (0,-2), (1,-1)`, floors `1`, and `(B,C) = (2,1), (1,1)` as **Paper proof**, and calls the two Lean theorems related witnesses. That split is accurate. Those theorems prove the overshoot predicate for the pairs. The discriminant arithmetic, the floors, and the pairs `(B,C)` are the prose calculations in `paper.tex:116–127`. For `a = ⌊x⌋ = 1` they are `B = 2a - s` and `C = sa - a² - p`.

The kernel route for these two pairs uses irrationality of `√2` and of `φ`, then `monic_quadratic_overshoot`. It does not pass through the `Irreducible` predicate. The general theorem `irreducible_monic_quadratic_overshoot` does. Both are closed.

---

## Projections and the appendix boundary

The family theorems return two conjuncts on the same cuts:

- Theorem A, `monic_allRadix_eventually_23_20`: `nonzeroCount b x` and `nonmaxCount b x'`.
- Theorem B, `QuadraticOvershoot` and `binary_one_over_480_of_overshoot`: ones of `x` and zeros of `x'`, and also the aligned-radix excesses.

The displayed theorems state only `C_1(N;x)`. `VERIFICATION.md:7–8` and `:26` say to use the first conjunct, and they say that the projected statement has no separate declaration in this package. `paper.tex:131–134` records that the same cuts count zeros of the conjugate, and that counting ones of `x'` counts zeros of `x`. `README.md` states the conjugate-zero transfer in the same terms. The equality `C_0(N;x') = C_1(N;x)` holds for every `N`, by `trace_digit_complement` in base `2`, so it transfers any lower bound on the same cuts.

Evidence labels for the steps that leave the kernel:

| Step | Label in the map | Assessment |
| --- | --- | --- |
| Printed Theorem A, including the limiting-measure argument and Appendix A | Lean-supported paper proof (`VERIFICATION.md:7`, `paper.tex:474–488`) | The inequality itself is the first conjunct of `monic_allRadix_eventually_23_20` at `b = 2`. The written proof is a different argument. The label matches the written proof. |
| Printed Theorem B | Lean-supported paper proof (`VERIFICATION.md:8`) | `irreducible_monic_quadratic_overshoot` plus `binary_one_over_480_of_overshoot` give the paired count inequality. The printed proof is the exposition in §§5–6, ending at the rational threshold. |
| Subsequence measures of mass `23/20` | Paper proof (`VERIFICATION.md:14`) | The kernel route is `normalized_eventually_23_20` `:1212` via `binaryOnes_eventually_strict_23_20_of_interval_of_atomic` `:770` and `AtomicApproxExclusion23_20` `:751`. The map names that route and keeps the printed subsequence argument as a paper proof. |
| First inequality of (2), residual mass `3/20` | Paper proof (`VERIFICATION.md:15`) | Related to `compact_selector_23_20` `:179`, `analytic_dual_term` `:1376`, and `row_fourier` `:2147`. The Lean row inequality uses a norm budget `150001/1000000` (`Phase56Quadratic2320.lean:2148`), not the exact residual `d = 3/20` of `paper.tex:187` and `:379`. |
| 24 rows, 428 terms, mesh `1/4096`, upper bound `< -3/8` | Finite certificate (`VERIFICATION.md:16`) | Sectors are the Phase 56 arcs: the first printed block `4S4S4S` decodes, under the paper's base-62 rule `17b+h`, to `(16,4),(16,4),(16,4)`, which is `compactSectors2320` row 0 (`Phase56Quadratic2320.lean:25`). The sign test is the Python grid, and `atomicApproxExclusion23_20` `:2184` is a different mesh and error allowance. The map says there is no kernel claim for the Python test. |
| `η/(6c·2^(3/5)) > 1/480` | Kernel-verified (`VERIFICATION.md:21`) | This is `overshootConstant_gt_one_over_480`. The elementary comparisons in `paper.tex:344–346` (`40√3 < 70`, `70^4 < 30^5`, `c < 5/3`, `2^(3/5) < 8/5`) are the same comparisons the Lean proof uses (`Phase57QuadraticFamily.lean:587–616`). |
| Proposition 5.1 and the prefix, energy, and packing inputs | Kernel-verified (`VERIFICATION.md:17–19`) | See the correspondence table. The statements match, including non-strict `≥` for energy `19N/10` and for `L(2N)`. |
| Carry bounds `1 ≤ T_n ≤ S(n)+B+2` | Kernel-verified (`VERIFICATION.md:12`) | Direct reading of `positiveCarry_bounds` once `binaryOnes` is the one-count. |
| Lemma 3.1 as a pair of inequalities | Lean-supported paper proof (`VERIFICATION.md:13`) | `interval_carry_stability` `:302–307` is the second inequality, with allowance `carryAllowance`. The first inequality is the one-line consequence of `L_I ≥ 0` and `A ≥ 0` recorded in the map. |

`paper.tex:473–488` separates the kernel-verified family statements from the written limit argument and the independent grid. That paragraph matches the map.

Replay of `independent_check.py` from the repository root exited 0 and reproduced the recorded transcript in `VERIFICATION.md:63–67`, including both 256-bit prefixes, 24 rows, 428 terms, `64^4` cells, and the 24 negative upper bounds.

---

## Pin accuracy and axiom hygiene

Every declaration-start pin in `VERIFICATION.md`, the five `\leanat` pins in `paper.tex:477–482`, and the three formal links in `submission/alphaxiv.md` land on the named declaration at `3a5340bcc04018353848c9b7a4bef005eb28b91f`. The audited files are byte-identical to their content in the Phase 58 Hail commit `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`.

SHA-256 checks against `VERIFICATION.md:52`:

| File | LF | CRLF (this Windows checkout) |
| --- | --- | --- |
| `Phase58SaturationEndpoint.lean` | `b1b87ae0a53b22eddfa60972e46713fa38ca6ede7134bf7457cc45c5253184be` | `e1bcfc18f89885b8106b4488f9479fc541165294e89f464032137f5c0628137d` |
| `Phase58AllRadixQuadratic.lean` | `92a80f01a79b9ce91882fe4c2a63b69976e2d2508b4131efc71aafd7ff4f85aa` | `ed7c1c089a85531437fa6bf8b055056b4d0b68a34a8263da492a9e03ed34a3f0` |

These are the three digests named in the verification map. The Hail receipt `notes/phase58/verification.md:39–40` records the CRLF digest for the saturation file and the LF digest for the all-radix file. The map states that distinction explicitly. The receipt's axiom line is the standard triple `propext`, `Classical.choice`, `Quot.sound`. The manuscript attributes the kernel replay to that receipt and does not claim a new Lean run (`VERIFICATION.md:52`).

Searches of the nine audited `.lean` files found no `sorry`, `axiom`, `admit`, or `opaque`. Several cited helpers are `private` (`overlap_charge` `:105`, `incidence_total_le` `:240`, `binarySumTest_eventually_lower` `GlobalArithmeticBounds.lean:2987`, `analytic_dual_term` `:1376`, `row_fourier` `:2147`, `dualTerms` `:1066`). Each pin still points at the declaration, and each is proved in the same module.

`K_2^+ = 2` is `radixK 2 = 2`. The name `K_b^+` is the quantity defined by `radixK` and described at `radixK_pairInterval` (`Phase58AllRadixQuadratic.lean:61–64`, with the even closed form used by `radixK_base2`).

---

## Line-by-line formal-to-prose correspondence

| Printed claim | Lines | Lean declaration and line | Match |
| --- | --- | --- | --- |
| `C_1` counts fractional places `1` through `N`; starts `0 ≤ n < N` read `a_{n+1}` | `paper.tex:28–35` | `shift` `:15`, `wordAt` `:65`, `wordCount` `:69`, `binaryCoefficient` `:550`, `binaryOnes` `:1585`, `binaryOnes_eq_one_count` `:803` | Exact. Index `0` is the unused sentinel. Integer bits are removed by `Int.fract`. |
| Theorem A, strict eventual `√(23N/10)` | `paper.tex:37–41` | `monic_allRadix_eventually_23_20` `:1320` and `radixK_base2` `:1568` | Exact on the first conjunct at `b = 2`. The second conjunct is the conjugate nonmaximal count, omitted from the display and recorded in the map. |
| Theorem B, strict frequent excess `N^(1/10)/480` | `paper.tex:43–47` | `irreducible_monic_quadratic_overshoot` `:1801`, `monic_quadratic_overshoot` `:1788`, `binary_one_over_480_of_overshoot` `:1768` | Exact on the first conjunct. `∃ᶠ` is the stated quantifier "for every `M ≥ 1` some `N ≥ M`". |
| Ratio `N^(-2/5)/480 → 0` | `paper.tex:50–51` | Algebraic consequence of the displayed addend | Exact. |
| `x+x' = s`, `xx' = p`, `Δ = s²-4p` | `paper.tex:115–117` | `quadratic_vieta` `:1933` gives the sum and product. The discriminant lower bound `Δ ≥ 5` is prose; positivity of `B` and `C` is `root_translate_positive` `:70` | The kernel statement is the positivity and the translated equation. The `√Δ` formula is the paper's expression for the same `B`. |
| `(√2,-√2)` and `(φ,1-φ)`, data `(B,C)` | `paper.tex:123–127` | `concrete_radical_quadratic_overshoot` `:2021`, `golden_ratio_quadratic_overshoot` `:2059` | The overshoot predicates match the pairs and the integer coefficients `(s,p)`. Floors and `(B,C)` are paper proof, as labeled. |
| Complementary bits; ones of `x'` count zeros of `x` | `paper.tex:129–134` | `trace_digit_complement` `:134`, `nonmaxCount_eq_nonzeroCount_conjugate` `:1275` | Exact in base `2`. The reflected polynomial `-(B+2)` is the prose reason the positive-carry argument is one-sided. |
| `1 ≤ T_n ≤ S(n)+B+2` | `paper.tex:152–159` | `positiveCarry_bounds` `:184`, `quadraticCarry` `:639` with inputs `-B`, `-C` | Exact, including `n = 0`. |
| Lemma 3.1: `A = (8+2B)S(N)+2B+5`, `V_I ≥ 2\|I\|-A`, `L_I ≤ 3(V_I-2\|I\|)+2A` on `I = (l,u]` | `paper.tex:145–149` | `carryAllowance` `:38`, `interval_carry_stability` `:302` | The second inequality is the Lean theorem. The first follows from it. The prose accounting of `A` (`paper.tex:162–174`) produces this same expression. |
| Measures of mass `23/20 = 1 + 3/20` along `S(N)² ≤ 23N/10` | `paper.tex:184–197` | Formal route: `normalized_eventually_23_20` `:1212`, fed by `binarySumTest_eventually_lower` `:2987` and `AtomicApproxExclusion23_20` `:751` | Same constant `23/20`. The printed argument is the subsequence route and is labeled Paper proof. |
| Appendix rows and residual `\|U_f\| ≤ 3/20` | `paper.tex:351–385`, table `:421–469` | `compactSectors2320` `:22`, `dualTerms` `:1066`, `atomicApproxExclusion23_20` `:2184` | Sectors match Phase 56. The sign test and the residual `3/20` are the finite certificate, with a different error budget from the kernel exclusion. |
| `S(N)/√N → √(8/π)` under `L(N)=o(N)` | `paper.tex:244–262` | `Saturated` `:661`, `saturated_prefix_profile` `:1059–1061`, with `saturated_abel_limit` `:644` and `saturated_exponential_moment` `:722` | Exact. `leadingConstant = sqrt(8/π)`. |
| Eventually `S(N) ≤ (8/5)√N` and `r_j ≤ √N` | `paper.tex:263–271` | Input side of `finite_endpoint_of_column_estimates` `:470–471`. `leadingConstant < 8/5` is the comparison used to reach the cap. | Exact on columns `1` through `N`. |
| Infinitely often `∑_{j=1}^N (r_j-2)² ≥ 19N/10` | `paper.tex:273–288`, `VERIFICATION.md:17` | `saturated_frequent_energy` `:1505–1508` | Exact and non-strict. The Abel series in the paper starts at `j ≥ 1`, so the partial sum is columns `1` through `N`. |
| `L(2N) ≥ η N^(3/5)` with `η = (40√3)^(-4/5)` | `paper.tex:236–241`, `:290–319` | `endpointConstant` `:27`, `finite_endpoint_of_column_estimates` `:468–474`, `saturationEndpoint_proved` `:1555` | Exact and non-strict. `overlap_charge` `:105` is `d(d-1) ≤ 3 L(2N)`. `incidence_total_le` `:240` is the incidence bound used to reach `T ≤ (7/4)√N` in the written packing. |
| Failure of B forces `L(N) ≤ 6cK N^(3/5) + O(√N)` and saturation | `paper.tex:323–342` | `defect_from_overshoot_envelope` `:688–696`, via `pairMass_le_abel_envelope` `:521` and `pairDefect_le_envelope` `:549` | Exact, with an explicit `H ≥ 0` in Lean. |
| `η > 1/30 > 6cK 2^(3/5)` at `K = 1/480` | `paper.tex:344–346` | `overshootConstant_gt_one_over_480` `:587` | Exact. This is where the non-strict endpoint lower bound becomes a strict contradiction. |
| Family statements kernel-verified; written Fourier test separate | `paper.tex:473–488` | Pins `:1320`, `:1568`, `:1788`, `:1768`, `:1555` | The five pins are the declaration lines named above. |

---

## Conclusion

The manuscript's formal correspondence is accurate at commit `3a5340bcc04018353848c9b7a4bef005eb28b91f`. Theorem A is the base-2 first conjunct of `monic_allRadix_eventually_23_20`, with a separate written certificate. Theorem B is the base-2 first conjunct of `binary_one_over_480_of_overshoot` applied to `irreducible_monic_quadratic_overshoot`, after `binary_saturationEndpoint` has removed the endpoint premise. Both displayed inequalities are strict, the endpoint defect inequality is non-strict, and `1/480` is a proved strict lower bound for `overshootConstant`. The seven evidence labels are used in the direction the repository requires.

Cross-model review is not independent human peer review.
