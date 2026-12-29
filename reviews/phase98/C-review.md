# Phase 98 Wave 2 · Independent Track C review

**ACCEPT WITH MINOR NOTES** · 0 Blocker · 0 Major · 4 Minor

**Claim read before the source.** Fix an irrational real root of Ax² + Bx + C = 0 with integral coefficients and A ≥ 1. There is one integer t ≥ 3 defining T₀ = 2, T₁ = t, Tₖ₊₂ = tTₖ₊₁ − Tₖ. For each fixed 0 < ε < 1/2 and every sufficiently large N, some k ≥ 1 makes b = ATₖ ≥ 2 and both first-N discrepancies strictly greater than ε. Separately, for monic unit data the largest trace ≤ 2ᴺ eventually gives both true discrepancies above 7/16 and extreme discrepancy above 3/8 at every sufficiently accurate approximation. Neither statement implies a fixed-base digit law or a true value above 1/2.

I checked [the note](../../notes/phase98/QuadraticLean/README.md) and [the brief](../../docs/phase98-dispatch.md#c--second-lean-track--the-original-quadratic-trace-theorem) at clean base `131edca0378e0bb0dec8c891feed8376292803e9`, then audited [the module](../../NormalityChecker/Phase98QuadraticTrace.lean) against those claims, [GF-708 §§1–2](../../notes/phase97/NativeSearch/README.md) and the [Phase 97 recheck](../phase97/F-recheck.md). Below, C denotes that Lean file and Q the note. Other Lean filenames are relative to `NormalityChecker`.

| Component | Verdict | Decisive check |
|---|---|---|
| GeneralTheorem | ACCEPT | Both root signs, original A, Pell discharged, one t before ε |
| ConcreteSqrt2Phi | ACCEPT | Closed data with first traces 8 and 4 |
| HeightCappedSurrogate | ACCEPT | Inclusive cap, strict comparisons, both N = 100 instances |
| Controls | ACCEPT | Sign, multiplier, even centre and acceptance converse tested |
| DocsScope | ACCEPT WITH MINOR NOTES | Four omitted qualifications below |
| HailReplay | ACCEPT | Strict compilation, module replay and exhaustive axiom checks |

## Findings and resolution tests

All four concern the prose in `notes/phase98/QuadraticLean/README.md`. The Lean results are proved as written.

1. **Minor · QuadraticLean/README.md:57, C:149–166.** Specify a positive integer threshold R for the size bound. At R = 0 the least positive index is 1, yet T₁ = t > tR = 0. Test R = 0 and R = 1 separately. Only the latter satisfies the size lemma's premise, with equality. The thresholds at C:477–485 and 504 are always positive.
2. **Minor · QuadraticLean/README.md:84, C:885–894, Phase97Complexity.lean:133–153.** Qualify “arbitrary accepted input” by the accuracy bound in Q:72. Acceptance alone mentions no true x. At N = 4, b = 5, the input 0 has discrepancy 1, while x = 1/16 gives the equally spaced residues 1, 5, 9, 13 divided by 16 and extreme discrepancy 1/4. Test that the corrected implication excludes this pair and still covers the exact input 1/5 at b = 2.
3. **Minor · QuadraticLean/README.md:99, C:1113–1136.** State u ≥ 1 and the schedule cutoffs N ≥ 145 for √2 and N ≥ 113 for φ. The stream constraints ignore request zero. Setting its slot to zero and its target to b − 1 would give an impossible deadline for a one-based trial. Test that the statement excludes u = 0 and that neither schedule theorem is cited at N = 100.
4. **Minor · QuadraticLean/README.md:113, C:804–816.** Include the guard |oddError| < δ ≤ 1 for the interval conclusion. At k = 1, m = 0, δ = 1/4 the negative-root sample is 9 − 6√2 < 3/4. Test that this instance is excluded and that the threshold choice at C:477–499 supplies the missing smallness for 0 < δ ≤ 1.

## Dependency and premise audit

**Kernel-verified.** I read all source declarations, including the private lemmas. The following ranges cover the proof from definitions to endpoints.

- **Observations.** Basic.lean:15–19 takes the fractional part of bⁱx and counts indices 0 ≤ i < N in [a,c), divided by N. BinaryDiscrepancy.lean:11–13 takes the supremum of absolute errors over 0 ≤ a < c ≤ 1. Phase93RangeCore.lean:61–73,132–159 anchors a = 0 for star, permits the harmless empty interval c = 0, and proves star ≤ extreme. Signs and endpoint ownership therefore matter.
- **Recurrences and search, C:35–180.** Two-step induction gives the weighted closed form, hence Tₖ = uᵏ + u⁻ᵏ. Strict growth and Tₖ > 2ᵏ rule out truncation by integer-to-natural conversion. The first positive hit takes at most max(1, ⌈log₂ R⌉) pair steps, with Tₖ ≤ tR for R ≥ 1. Each pair step uses one multiplication and subtraction. This bounds iterations. The recursively defined trace itself repeats work.
- **Premises, C:186–215.** The fields are A ≥ 1, a real conjugate candidate, u > 1, integer t ≥ 3 with u + 1/u = t, and integers Sₙ = A(xuⁿ + x̄u⁻ⁿ). The last identity reduces to two initial equalities by `ofInitial`. It assumes no sample counts, orbit concentration or error bound. For x = x̄ = 0 and Sₙ = 0 the interface is inhabited and the errors vanish. The irrational-root construction proves x ≠ x̄.
- **Pairing, C:220–346.** At i = 2m + 1 reflection pairs j with i − j. The integer head uses Aⁱ⁻¹S at index k(i − 2j). The residual is Aⁱ(x − x̄) times a positive sum of inverse powers with weights summing to 4ᵐ. Thus its sign is fixed and its magnitude is at most (2A)ⁱ|x − x̄|/(2uᵏ), with equality for i = 1. The last odd index is N − 1 for even N ≥ 2 and N − 2 for odd N ≥ 3. Both are covered.
- **Counts and limits, C:352–576.** The conversion lemmas at C:362?395 and 423?460 take concentration or small errors as hypotheses. The threshold proof discharges them by uᵏ > Tₖ − 1. A nonnegative error gives excess on [0,δ), a negative one gives a deficit on [0,1 − δ). Exactly ⌊N/2⌋ odd indices count. Zero and all even indices stay unrestricted. With natural g ≥ |x − x̄|, R = 2N(2A)ᴺ⁻¹g + 1 gives the lower bound ⌊N/2⌋/N − 1/(4N) ≥ 1/2 − 3/(4N). At N = 1 the bound is −1/4 and no odd hit is required. N = 0 is excluded. Choosing N beyond 3/(4(1/2 − ε)) gives strict excess. The unused positivity premise on ε restricts the statement to the intended range.
- **Pell, C:584–670.** Irrationality excludes every integer value of 2Ax + B. Its square Δ = B² − 4AC is therefore positive and nonsquare. Mathlib `Mathlib/NumberTheory/Pell.lean:324–385` proves `Pell.exists_of_not_isSquare` with exactly these hypotheses. From a² − Δc² = 1 and c ≠ 0, take u = |a| + |c|√Δ, inverse |a| − |c|√Δ and t = 2|a|. The two signs of 2Ax + B give S₀ = −B and S₁ = −B|a| ± |c|Δ for x̄ = −B/A − x. No unit, squarefree discriminant or chosen root sign is assumed. The final order is ∃t ∀ε ∃N₀ ∀N ≥ N₀ ∃k, with the same base for both bounds.
- **Concrete data and controls, C:674–860.** Square-root identities give the inverses 3 − 2√2 and (3 − √5)/2, and φ² = (3 + √5)/2. Substitution proves (t,S₀,S₁) = (6,0,8) and (3,1,4), with g = 3 sufficient for both. Neither has a hidden trace or Pell premise. Negating √2 yields S₁ = −8. For √2/2 the multiplier 2 works although 1 already gives (0,4). For φ/2 the natural conjugate gives S₀ = 1/2 at A = 1, whereas A = 2 gives (1,4). This tests the specified trace interface. At i = 2 dropping 2A²x loses an irrational summand for irrational x. With UW = −1 and −1 < W < 0, W and W³ − 3W have opposite signs (try U = 2, W = −1/2). This tests the sign mechanism only.
- **Height cap, C:864–1029.** With t ≤ 2ᴺ, bounded greatest-index search is valid and Tₖ ≤ 2ᴺ < Tₖ₊₁. Integrality gives Tₖ₊₁ ≥ 2ᴺ + 1, so uᵏ⁺¹ > 2ᴺ. For A = 1, choose r with |x − x̄|u < 2ʳ/8. When N > 16(r + 1), the first ⌊(N − r)/2⌋ odd errors are below 1/32 and their fraction exceeds 15/32. Subtraction yields strict 7/16. The eventual proof supplies r and the fit condition. Taking r = 8 and 6 gives N ≥ 145 and 113. The smaller cutoffs 137 and 90 belong to the paper.
- **Verifier, C:885–926.** Phase97Complexity.lean:17–153 uses circular distance min({z},1 − {z}) for the sample difference z. At precision p = N(N − 1) + 5 the cap limits motion to 1/32. Enlarging half-open arcs on both ends costs at most 1/16 in extreme discrepancy (Phase93RangeCore.lean:370–382,568–605). `AcceptsTwoGap` requires 2 ≤ b ≤ 2ᴺ and strict surrogate extreme > 3/8. A tie fails. True > 7/16 suffices for every input within 2⁻ᵖ. Acceptance with this accuracy guarantees true > 5/16. For x = x̂ = 1/5, b = 2, N = 4, [1/5,81/100) has excess 39/100 and star ≤ 1/5 gives extreme ≤ 2/5. Thus acceptance fails to imply true > 1/2 even at zero input error.
- **Schedule, C:1113–1136.** Phase95OrderIndex.lean:82–96,158–162 tests instantaneous strict failure at a positive trial. Phase96SlotScheduler.lean:1010–1057,1157–1172,1239–1253,1530–1553,1688–1697,1736–1747,1965–1977 uses increasing even slots sᵤ ≥ 4u and positive targets b − 1. It reserves first eligible occurrences, fills free ranks and proves the permutation and deadlines. The assumptions are realizable, for example with slots 4u and constant target b − 1. Phase97Complexity.lean:539–548 transfers acceptance to a true > 1/4 hit by the slot. C uses x̂ = x. The common stream with the paper's deadline formula, machine time, simulation overhead and description-length bounds remain paper arguments.

## Two bases at N = 100

**Kernel-verified, C:1033–1111.** `decide +kernel` proves both adjacent trace pairs. Strict monotonicity pins the two indices. The private `hundred_core` uses Tₖ ≥ 7·10²⁹, gap ≤ 3 and i ≤ 93 for 47 errors below 1/40. Thus 47/100 − 1/40 = 89/200 > 7/16. Both public theorems include the cap comparisons, both true lower bounds and acceptance for every approximation within 2⁻⁹⁹⁰⁵.

**Finite certificate.** Independently of the recurrence, I multiplied the units in the basis (1,√d), checked norm one and took twice the rational coefficient through k + 1. I enclosed each root by integer square root at 10,300 and 12,000 binary places. For all 100 exponents at each precision, both scaled endpoints had the same floor and the sorted fractional intervals were disjoint. For one-based ranks j I bounded max(j/100 − yⱼ) + max(yⱼ − (j − 1)/100) by opposite endpoints in the two maxima. Both precisions gave these outward bounds.

| x | k | Tₖ ≤ 2¹⁰⁰ | Tₖ₊₁ > 2¹⁰⁰ | True extreme interval |
|---|---:|---:|---:|---|
| √2 | 39 | 718626877583933638536009393798 | 4188464385881858665384054620674 | [0.4993111272, 0.4993111273] |
| φ | 72 | 1242282009792667284144565908482 | 3252336525249732662226888342243 | [0.4968481904, 0.4968481905] |

The intervals confirm Q:95 for these two inputs only. The upper bounds below 1/2 are independent finite arithmetic, outside the Lean conclusions. The temporary Python 3.14.4 check completed in 0.18 s with a validated run record. Its source SHA-256 was `c8cbc3a254c852fbe53a565b828d6322c960882175858455e44e564a18e6fb5f`.

## Independent replay

I used a fresh, isolated Linux x86-64 staging tree on Hail. I discarded an initial checkout with converted line endings, verified every replacement source and configuration file against the pinned Git blobs, checked all nine dependency revisions and rebuilt the project dependencies from source using the Mathlib cache. Lean 4.36.0 at `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` used Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The module SHA-256 was `0b2e340e144fb64dfc2420bef273c293a68898c6fd10bf9277f70c972f042e8a`.

```sh
lake build --wfail NormalityChecker.Phase98QuadraticTrace
lake env lean -DwarningAsError=true NormalityChecker/Phase98QuadraticTrace.lean
lake env leanchecker -v NormalityChecker.Phase98QuadraticTrace
```

All three exited zero without warnings. The checker reported replaying the individual module. Separate temporary Lean tests confirmed the zero-threshold failure, the approximation and negative-root counterexamples and the impossibility of the proposed first traces 4 and 2.

| Count | Method |
|---|---|
| 101 public source declarations | After stripping comments, 80 theorems, 20 definitions and one structure. All 101 names matched the imported environment. Another 8 lemmas are private. |
| 123 user-visible, including 89 theorems | Exclude `isPrivateName` and `Name.isInternalDetail`. Using only `Name.isInternal` with the private filter retains 13 more equation theorems and one matcher, giving 137 and 102. |
| 241 audited constants | Select by exact defining module via `getModuleIdxFor?` and `env.header.moduleNames`, without namespace, visibility or kind exclusions. |

A fresh Lean command ran `Lean.collectAxioms` on every selected constant before filtering. Of these, 29 used none, 10 only `propext`, 35 only `propext` and `Quot.sound`, and 167 all three of `propext`, `Classical.choice`, `Quot.sound`. A separate traversal of types and bodies with `ConstantInfo.getUsedConstantsAsSet` visited 16,523 distinct constants and recovered the same union. The general proof reaches Pell through `exists_unitData_of_quadratic`. The data-only theorem and concrete proofs do not depend on Pell. No `sorryAx`, `ofReduceBool`, `trustCompiler` or custom axiom occurred. The source scan also found no `sorry`, `admit` or `native_decide`.

I removed the staging tree, including temporary scripts and the finite run record, and confirmed its absence. This was a separate, informed OpenAI `gpt-6.3-astra` review of the pinned source. Cross-model review and Lean kernel replay are not independent human peer review.
