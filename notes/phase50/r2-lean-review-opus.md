# Phase 50 R2 · Cross-provider Lean review of `ClassicalDigitBounds.lean` (Opus)

**Reviewer.** Anthropic Claude Opus 5.5, reviewing the OpenAI/Codex Sol formalization. Date 2026-12-05.

**Verdict: Accept with minor fixes.** I found **0 Critical** and **0 Major** findings. There are 4 Minor and 6 Nit findings. All of them concern documentation, API completeness or cosmetics. None affects the truth, the faithfulness or the scope of any kernel-checked statement.

> **Disclaimer.** This is a cross-provider AI review. It is not independent human peer review. The kernel checks below establish the formal statements. They do not establish that Ridout's theorem, the external input, has been formalized. It has not been.

Targets:

- [`NormalityChecker/ClassicalDigitBounds.lean`](../../NormalityChecker/ClassicalDigitBounds.lean) (3127 lines)
- [`w2-lean-classical-bounds-sol.md`](w2-lean-classical-bounds-sol.md)
- Cross-checked against [`w1-a1-log2-numerator-sol.md`](w1-a1-log2-numerator-sol.md), [`w1-b-quadratics-astra.md`](w1-b-quadratics-astra.md) and [`w1-e-discovery-transfer-neon.md`](w1-e-discovery-transfer-neon.md), and against the repository definitions of `shift` (`Basic.lean`), `phase` and `mean` (`Correlations.lean`), and `wordAt`, `wordCount`, `wordFreq` and `digitFreq` (`SimpleNormalityKernel.lean`).

## 1. Mechanical receipts

### 1.1 SHA-256 parity

| Copy | SHA-256 |
|---|---|
| Local `NormalityChecker/ClassicalDigitBounds.lean` | `ed9821cfa8ab875d665cd26c2221500b6026665e9cc2d93a0eb48762dae1d016` |
| Hail `~/phase38-full-gate/NormalityChecker/ClassicalDigitBounds.lean` | `ed9821cfa8ab875d665cd26c2221500b6026665e9cc2d93a0eb48762dae1d016` |
| Claimed in brief and W2 note | `ed9821cfa8ab875d665cd26c2221500b6026665e9cc2d93a0eb48762dae1d016` |

The file is untracked in both checkouts. Local HEAD is `59c262d`, and the Hail checkout HEAD is `33879f4`. The file uses LF line endings only (0 CR bytes).

### 1.2 Header, imports and forbidden tokens

- Line 1 is exactly `module` (bytes `m o d u l e \n`).
- The imports are `public import NormalityChecker.FourierTest` and `public import NormalityChecker.SimpleNormalityKernel`, plus the private imports `NormalityChecker.ConstraintSynthesis`, `NormalityChecker.NormalReciprocalCore`, `Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds`, `Mathlib.Analysis.SpecialFunctions.Integrals.Basic` and `Mathlib.Tactic`. All are project or Mathlib modules.
- A word-boundary scan `grep -nwE "sorry|admit|axiom|native_decide|unsafe|implemented_by|extern|partial|dbg_trace"` returned **no matches** (grep exit 1).
- A substring scan extended with `set_option|opaque|@[csimp|decreasing_by|termination_by` matched only three docstrings containing the word "external" (lines 16, 2213 and 2957). There were no code hits.
- `decide` appears 15 times, always as kernel `by decide` on closed facts (`2 ≤ 4`, `0 < 3`, `4 ≠ 0`, `Nat.Prime 5`, `(0:ℤ) ≤ 1`). None uses `native_decide`.

### 1.3 Read-only Hail run

The run used `export PATH="$HOME/.elan/bin:$HOME/.nvm/versions/node/v24.22.1/bin:$PATH"` inside `~/phase38-full-gate` with Lean 4.36.0 (commit `611c117b`). The scratch files `/tmp/r2opus_*` were uploaded as LF-only and **removed afterwards**; a final listing found 0 leftover files. The olean timestamp stayed at 15:12:57, and `git status` was unchanged.

| Check | Command | Result |
|---|---|---|
| Build state | `lake build --no-build NormalityChecker.ClassicalDigitBounds` | exit 0, `All targets up-to-date (7603 jobs).` |
| Stored build log | `.lake/build/lib/lean/NormalityChecker/ClassicalDigitBounds.trace`, `log` field | Only the trace-level compiler command line. **No warnings or info messages are stored**, which is consistent with the W2 "zero warnings" claim. |
| Kernel replay | `lake env leanchecker NormalityChecker.ClassicalDigitBounds` | exit 0, 0 bytes of output |
| Downstream `module` import | `lake env lean /tmp/r2opus_probe.lean` with the contents `module` / `public import NormalityChecker.ClassicalDigitBounds` | exit 0, 0 bytes of output |
| Axiom audit | `lake env lean /tmp/r2opus_axioms.lean` (non-module file importing the module) | exit 0 |
| Definition and convention probe | `lake env lean /tmp/r2opus_defs.lean` (`#print`/`#check` plus 3 `example`s) | exit 0 |

I did not rebuild, so I could not reproduce the W2 line `[7602/7603] Built NormalityChecker.ClassicalDigitBounds (18s)`. The up-to-date state and the empty stored log are consistent with it.

### 1.4 Axiom audit

I used two independent methods.

1. **Explicit `#print axioms`.** The 102 names came from my own `grep -E "^(theorem|def|abbrev) "` over the source, not from the W2 inventory. All **102** printed `depends on axioms: [propext, Classical.choice, Quot.sound]`. The counts were 0 "does not depend on any axioms" and 0 `sorryAx`.
2. **Environment enumeration.** An `elab` command iterated over every constant whose module index is `NormalityChecker.ClassicalDigitBounds`. It dropped private names and internal details, classified each constant by kernel kind, and called `collectAxioms`.

| Quantity | Claimed (W2) | Observed |
|---|---|---|
| Public declarations | 102 | **102** |
| Theorems | 76 | **76** (`thmInfo`) |
| Definitions and abbreviations | 26 | **26** |
| Declarations outside `[propext, Classical.choice, Quot.sound]` | 0 | **0** (`offending=[]`) |
| Axiom-set histogram | n/a | `{'propext, Classical.choice, Quot.sound': 102}` |
| Private or internal constants in the module | n/a | 318 (their closures are included in the public closures above) |

`diff` confirmed three-way equality between my grep list, the `#print axioms` names and the environment enumeration. All 102 `#L` anchors in the W2 inventory point to the correct source line.

### 1.5 Elaborated statements (Hail `#print` / `#check`)

```text
RidoutDyadic y := ∀ (q : ℕ), 0 < q → ∃ M, ∀ (n : ℕ), M ≤ n → ∀ (p : ℤ), Odd p →
                    1 ≤ 2 ^ ((q + 1) * n) * |y - ↑p / 2 ^ n| ^ q
RidoutGap y    := ∀ (ε : ℝ), 0 < ε → ∃ D, ∀ (d : ℕ), D ≤ d →
                    ∃ i, binaryCoefficient y i = 1 ∧ i + 4 ≤ d ∧ (1 - ε) * ↑d ≤ ↑i
binaryCoefficient y 0 = 0,  binaryCoefficient y (n+1) = ↑(wordAt 2 1 y n)
digitFourier b x h N = mean (fun n => phase (↑h * shift b x n)) N
lowFourier b x N = max ‖F₁‖ (max ‖F₂‖ (if b = 4 then ‖F₃‖ else 0))
goldenRatio = (1 + √5) / 2
wordAt b L x n = ⌊↑b ^ L * shift b x n⌋₊,   shift b x n = Int.fract (↑b ^ n * x)
sqrt_two_binary_zeros_of_dyadic : RidoutDyadic (2 - √2) →
  (∀ r < √2, ∀ᶠ N in atTop, r ≤ ↑(wordCount 2 1 √2 0 N) / √↑N) ∧
  (∀ r < √(8/π), ∃ᶠ N in atTop, r ≤ ↑(wordCount 2 1 √2 0 N) / √↑N)
```

The convention probe compiled the following checks: `wordAt 2 1 (1/4) 0 = 0`, `wordAt 2 1 (1/4) 1 = 1` and `binaryCoefficient (1/4) 2 = 1`. Together they confirm that `wordAt b 1 x n` is the (n+1)-th fractional digit and that `binaryCoefficient` is one-based.

## 2. Definition conventions

- **`wordAt` is canonical.** The module uses the repository's `SimpleNormalityKernel.wordAt` directly, with no local redefinition. The digit at index n is ⌊b·{bⁿx}⌋. It is defined for every real x through `Int.fract`, so the `x ∈ [0,1)` problem the brief worried about does not arise. For x = √2 or φ, the integer part 1 is discarded, and index 0 is the first fractional bit. `digit_interval` states exactly that `wordAt b 1 x n = d ↔ d ≤ b·{bⁿx} < d+1`. That is the one-digit word `[d]` at start n, with no index shift.
- **`digitFourier` is the standard Weyl average.** `digitFourier_eq_raw` shows that it equals N⁻¹ Σ_{n<N} e(h·bⁿx), the expression F_h(N; x) used in W1-A1 and W1-E.
- **`average` and `digitFreq` agree.** The private lemma `average_hit` shows that `digitFreq b x d N` equals the average of the 0/1 hit indicator. The limsup and liminf statements are about bounded sequences: `lowFourier_le_one`, `digitFreq_le_one` and nonnegativity are proved and used for the coboundedness side conditions. So the `Filter.limsup` and `Filter.liminf` values are the genuine ones, not default junk values.

## 3. Pillar 1: orbit-collapsed Fourier criteria and obstructions

| Theorem | Expanded content | Audit |
|---|---|---|
| `quaternaryOuter_factor`, `quaternaryOuter_nonpos` | √5·G₄(t) = (2z+1)(z−1)(2z−(√5−1)/2)² with z = cos 2π(t−2/3). This is ≤ 0 on [1/3, 1] because z ≥ −1/2 there. | The coboundary Q(4t)−Q(t) with Q = cos(2π(t−2/3))/√5 telescopes. `average_coboundary` gives error 2‖Q‖∞/N = 2/(√5N). The coefficients 1, φ, φ, 1 give K = 2φ+1 = √5+2, so τ = 1/K = √5−2. **Correct.** |
| `quaternary_zero_of_limsup` | `limsup lowFourier 4 x < √5−2 → 0 < liminf digitFreq 4 x 0` | `lowFourier 4` is the maximum over h = 1, 2, 3, matching the W1-A1 statement. The widened zero region [0, 1/3) = [0, 1/(b−1)) is turned into actual zeros by `zero_in_lookahead`: a phase below (1−b⁻ᵐ)/(b−1) forces a 0 within m digits. The positive orbit mass then becomes positive digit density through `shifted_hit_sum` (multiplicity ≤ m). **Correct and strict.** |
| `ternaryOuter_factor`, `ternary_zero_of_limsup` | G₃ = √2·s·(s+1/√2)² with s = sin 2πt. This is ≤ 0 on [1/2, 1]. K = 1+√2, so τ = √2−1. | **Correct.** The sign of the coefficient √2·sin pairs correctly with the F₁ imaginary-part bound. |
| `quaternary_three_of_limsup`, `ternary_two_of_limsup` | The top digit follows from digit 0 of −x. | `wordAt_neg_add` needs {bⁿ⁺¹x} ≠ 0, which is a genuine requirement at b-adic rationals. That condition is derived from `limsup lowFourier < 1` (`no_integral_phase_of_fourier`: an eventually-zero orbit forces F₁ → 1). `lowFourier_neg` uses conjugation. **Correct; no hidden hypothesis.** |
| `ternary_one_prefix`, `ternary_one_of_limsup` | 1 − (3 Re F₁ − Re F₂) − (209/10)/N ≤ 26·digitFreq₃(1). The limsup of the signed score is < 1. | Digit 1 means 3t ∈ [1, 2). The complement t < 1/3 or t ≥ 2/3 is covered by `ternaryMiddle_nonpos`, using the factorization u²(4u²−2u−1)²R₁₂(u) with R₁₂ ≤ 0 on [−1/2, 1]. The on-digit bound is 1+3+1+2·(209/20) = 25.9 ≤ 26. The threshold 1 matches W1-E Theorem 3 exactly. **Correct.** |
| `ternary_all_of_limsup` | `limsup lowFourier 3 < 1/4 → ∀ d : Fin 3, 0 < liminf …` | 3\|F₁\|+\|F₂\| ≤ 4·low < 1, and 1/4 < √2−1 handles digits 0 and 2. **Correct, with a strict hypothesis.** |
| `quaternary_all_prefix`, `quaternary_all_of_limsup` (5/48), `…_one_twenty_fifth` (1/25) | quarterConstant − (19/20)·low − (1/4)/N ≤ 8·digitFreq₄(d) for every d, where quarterConstant = (3−√2)/16. | The minorant (u+1)(u−√2/2)(u+√2/4)² uses u = cos 2π(t−c_d) and centres c_d = (d+½)/4. Off-digit points satisfy ‖t−c_d‖ ≥ 1/8, so u ≤ √2/2. The ≤ 8 bound on the digit is proved. Mode 4 is folded into mode 1 by `digitFourier_radix_shift` (error 2/N). The weights add up to 31/80 + 5/16 + 1/4 = 19/20. Using √2 < 17/12, (3−17/12)/16·(20/19) = 5/48 exactly, so `≤ 5/48` is legitimately allowed. **Correct.** |
| `frequently_wordAt_of_positive_liminf` | A positive liminf gives infinitely many n with `wordAt b 1 x n = d`. | **Correct**, for any b. |
| `ternary_tenth_avoids_one` | `∀ n, wordAt 3 1 (1/10) n ≠ 1` | 3⁴/10 = 8 + 1/10 gives period 4. The phases are 1/10, 3/10, 9/10 and 7/10, so the digits are 0, 0, 2, 2. The proof reduces n mod 4 and covers **every** n, including n = 0. **Correct.** |
| `ternary_tenth_fourier` | F₁ → 1/4 and F₂ → −1/4 along all N. | (2cos 36° + 2cos 108°)/4 = 1/4 and (2cos 72° + 2cos 144°)/4 = −1/4. The proof uses `mean_periodic_limit` with no subsequence. This orbit shows that the strict hypotheses of `ternary_all_of_limsup` (unsigned limsup = 1/4) and `ternary_one_of_limsup` (signed score 3/4+1/4 = 1) cannot be relaxed to equality. **Correct.** |
| `quaternaryAvoidingAverage_*` | Weights (2√5−4)/3 on each of 1/3 and 1, (4√5−5)/15 on 2/3, and 4−8√5/5 on {7/15, 13/15}, shared equally. | All weights are positive and sum to 1. I checked ×4 mod 1 by hand: 1/3 and 2/3 are fixed, the atom 1 maps to 4 ≡ 1, and 7/15 ↔ 13/15. The 2-cycle carries equal weights, so the average is genuinely invariant. The support is all ≥ 1/3 (`_supported`). The norm is \|μ̂(h)\| = √5−2 for h = 1, 2, 3. This is not vacuous. |
| `ternaryAvoidingAverage_*` | Weights (√2−1)/2 on each of 1/2 and 1, and 2−√2 shared on {5/8, 7/8}. | The weights are positive and sum to 1. ×3 mod 1 maps 5/8 ↔ 7/8 (5/8 = 0.(12)₃). The values are μ̂(1) = −(√2−1)i and μ̂(2) = √2−1, so both norms equal √2−1. The support lies in [1/2, 1] by inspection, but no `_supported` lemma exists (see m2). |
| `right_endpoint_grid_fourier_zero`, `avoiding_fixed_grid` | For b ≥ 3, the points k/(b−1) with k = 1, …, b−1 are fixed under ×b mod 1 (b·t = t + k is stated). They lie in [1/(b−1), 1]. They annihilate frequencies 1 ≤ h ≤ b−2. | This matches W1-E Theorem B (S ⊆ {1, …, b−2}). Frequency b−1 is correctly excluded. **Correct.** |
| `static_digit_obstruction`, `static_digit_zero_obstruction` | Suppose c + Σ_{k=1}^{b−1} Re(u_k e(kt)) ≤ 0 off the **open** digit interval in [0, 1]. Then c ≤ 0. | The grid points (a+1)/b with a < b are all endpoints, so they lie off the open interval for every d. The closed-complement form is equivalent to the half-open one for continuous polynomials. **Correct.** |

**Realization scope.** In both dual averages the atom at 1 stands for the symbolic constant top-digit word. Its greedy fractional part is 0, whose digits are all 0. So these are invariant averages, not single greedy orbits, and the W2 note says this explicitly. The only kernel-verified *greedy-orbit* sharpness witness is the 1/10 orbit, and the note describes it accurately.

## 4. Pillar 2: quadratic binary zeros under Ridout

### 4.1 Is `RidoutDyadic` a faithful formulation of Ridout's theorem?

**Yes.** The hypothesis 1 ≤ 2^{(q+1)n}·|y − p/2ⁿ|^q is equivalent to |y − p/2ⁿ| ≥ 2^{−n(1+1/q)}. The checks:

- **Quantifier order.** The order is ∀q ∃M ∀n ≥ M ∀p odd. Ridout (1957), specialized to denominators supported on S = {2}, says this: for real algebraic y and ε > 0, only finitely many pairs (p, 2ⁿ) satisfy |y − p/2ⁿ| < 2^{−n(1+ε)}. With ε = 1/q, take M above the largest exceptional n. Every ε > 0 is dominated by some 1/q, so ranging over q loses nothing.
- **Oddness.** Restricting to odd p makes p/2ⁿ reduced. That only **weakens** the hypothesis, since Ridout's finiteness holds for all integer p. So the oddness cannot strengthen the assumption. It is also exactly what the proof uses: `odd_dyadic_prefix_of_one` shows that ⌊2ⁿy⌋ is odd when bit n is 1.
- **Sign, exponent and strictness.** There is an absolute value, so there is no sign problem. The exponent is 1+1/q, not 1/q. The exceptional set in Ridout is defined by `<`, and its complement `≥` is what is stated.
- **Not vacuous.** For a Liouville-type number such as Σ 2^{−k!}, the hypothesis fails, so it is not trivially true. It does not hold for every real.
- **No smuggled conclusion.** `RidoutDyadic` is a pure Diophantine-approximation statement with no digit-count content. Irrationality is a separate argument of `ridoutGap_of_dyadic`, and it is discharged inside the `_of_dyadic` theorems from `irrational_sqrt_two` and from `irrational_goldenRatio` (via the primality of 5). Note that rationals with odd denominator, and even 1/2, also satisfy `RidoutDyadic`. That is why irrationality is genuinely needed and is supplied.

`RidoutGap` is the derived gap-witness form: for d ≥ D there is a 1-bit at an absolute index i with (1−ε)d ≤ i ≤ d−4. `ridoutGap_of_dyadic` derives it by taking the last one at or before d−4 (`A.max'`). It then applies `dyadic_error_of_gap` (|y − ⌊2ᵖy⌋/2ᵖ| < 2^{−(d−4)}) and compares exponents, which gives (d−4)q < (q+1)p. All of this is kernel-checked.

### 4.2 Carry machinery

| Item | Content | Audit |
|---|---|---|
| `binaryCoefficient`, `binaryCoefficient_hasSum` | a₀ = 0 and a_{n+1} = bit n. y = Σ aₙ/2ⁿ for y ∈ [0, 1). | **Correct.** The one-based convention was confirmed by the Hail probe. |
| `squareCoefficient`, `squareCoefficient_diagonal` | s_k = Σ over the antidiagonal of a_i·a_j, ordered pairs including the diagonal. It equals 2·(i<j part) + [2∣k]·a_{k/2}². | **Correct.** |
| `quadraticCarry`, `quadraticTail_hasSum`, `quadraticTail_eq_carry` | T₀ = −c and T_{k+1} = 2T_k − s_{k+1} + L·a_{k+1}. If y² − Ly + c = 0, then T_k = Σ_j (s_{k+j+1} − L·a_{k+j+1})/2^{j+1}. | **Correct.** There is no restriction on L, as the note says. |
| `sum_quadraticCarry_eq_pairs` | Σ_{k<N} T_{k+1} = P(N) − L·S(N) + 2(T_N + c). | **Correct.** |
| `quadraticCarry_positive_of_gap` | 0 ≤ L ≤ 7, a 1 at p, a 1 at i, zeros on (p, b), p+i+4 ≤ b, and p ≤ k < p+i together give T_k ≥ 1. | Uses tail ≥ 2^{−d} from the pair (p, i) against L·{2ᵏy} < 7·2^{−d}/8. **Correct.** |
| `sum_positiveCarry_le_pairs` | Σ_{k<K} max(0, T_k) ≤ P(K+m) + 2(K+m+3)/2ᵐ, for L ≥ 0. | **Correct**, and the error term is explicit as claimed. |
| `binaryPairs_eventually_two_of_Ridout` | P(N) ≥ (2−ε)N eventually. | Parity (`quadraticCarry_ge_two_of_even`) plus coverage. **Correct.** |
| `binaryOnes_sqrt_two_of_pairs` | P ≤ S², so S/√N ≥ r eventually for every r < √2. | **Correct.** The r ≤ 0 case is trivial and handled. |
| `binaryPairs_pi_over_four`, `binaryOnes_sqrt_eight_pi_of_pairs` | If S(N) ≤ ρ√N for all N, then P(N) ≤ (π/4)ρ²N, so S/√N ≥ r infinitely often for every r < √(8/π). | Uses the quarter-circle Riemann sum against ∫₀¹√(1−t²) = π/4, with initial truncation `truncate_pairs` at cost 2K·S(N). **Correct.** |

### 4.3 Specialization to √2 and φ

- **Golden ratio.** `goldenRatio = (1+√5)/2`, which is the positive root. 2−φ ≈ 0.382 satisfies y² − 3y + 1 = 0, and 2−√2 ≈ 0.586 satisfies y² − 4y + 2 = 0. I checked both by hand, and both are kernel-proved. Both values of L (3 and 4) lie in [0, 7], and both values of y lie in (0, 1). These side conditions are discharged by `nlinarith` and `decide` inside the theorems, not assumed.
- **Complement identity.** `binary_complement_of_irrational` gives `binaryCoefficient (2−x) (n+1) = 1 ↔ wordAt 2 1 x n = 0` for irrational x. The proof reduces {2ⁿ(2−x)} = {−2ⁿx} and uses the reflection `wordAt_neg_add` (irrationality rules out integral phases). `binaryOnes_complement_eq_zero_count` then gives `binaryOnes (binaryCoefficient (2−x)) N = wordCount 2 1 x 0 N` **exactly**. That is the repository's greedy zero count among fractional bits at indices 0, …, N−1, with no off-by-one: `binaryOnes` sums a_{j+1} for j < N.
- **Normalization.** The conclusions are stated with the exact `wordCount … / √N` normalization. At N = 0, √0 = 0 and the quotient is 0, but `∀ᶠ` and `∃ᶠ` along `atTop` make that value irrelevant. The `∀ r < c` form correctly expresses "liminf ≥ √2" and "limsup ≥ √(8/π)". It also does not fail if the normalized count is unbounded.
- `sqrt_two_binary_zeros_of_dyadic` and `golden_ratio_binary_zeros_of_dyadic` have **exactly one** hypothesis, `RidoutDyadic (2 − ·)`. It is explicit and has no hidden companions.

## 5. W2 note versus the Lean source

| W2 claim | Lean | Status |
|---|---|---|
| Strict outer thresholds √5−2 (base 4) and √2−1 (base 3); signed ternary digit-1 criterion | `quaternary_zero_of_limsup`, `ternary_zero_of_limsup`, `ternary_one_of_limsup` | Accurate |
| Base-4 all-digit criterion allows equality at 5/48, with 1/25 as a corollary | `quaternary_all_of_limsup`, `…_one_twenty_fifth` | Accurate |
| Ternary digit-one constant 26; fixed lookahead and arbitrary positive boundary allowance | `ternary_one_prefix`, `quaternary_zero_prefix`, `ternary_zero_prefix` | Accurate |
| Dual averages attain the thresholds; the right-endpoint atom is symbolic; single-orbit realization remains a paper proof | `quaternaryAvoidingAverage_fourier_norm`, `ternaryAvoidingAverage_fourier` | Accurate, no overclaim |
| The actual 1/10 orbit omits digit 1, with moments 1/4 and −1/4 | `ternary_tenth_*` | Accurate |
| Carry series, parity, pairing, signed sum and cutoff error | §4.2 | Accurate |
| Conditional √2 and √(8/π) constants for the greedy zero counts of √2 and φ; L ∈ [0, 7] | §4.3 | Accurate |
| External input `hRidout : RidoutDyadic (2 − x)`, with `RidoutGap` derived | `ridoutGap_of_dyadic` | Accurate |
| `sqrt(2H)` (W2-B general-quadratic constant) | Absent from the module | The W2 Lean note does **not** claim it. This is correct. |
| Hail receipts (102 / 76 / 26, axiom triple, leanchecker, probe, SHA) | Reproduced in §1 | Confirmed, except the rebuild timing line, which I did not rebuild to check |
| Cross-model review disclaimer | Present (line 13) | OK |

## 6. Findings

### Critical

None.

### Major

None.

### Minor

- **m1 (evidence labelling, W2 note).** The note labels the quadratic result **Conditional** and Ridout **External input**. That is defensible, but the conditional *implication* `RidoutDyadic (2 − x) ⇒ conclusions` is itself **Kernel-verified**. The unconditional statement is a **Lean-supported paper proof** with Ridout (1957) as External input. Please state both layers explicitly. Also add the classical form of Ridout's theorem with S = {2}, a citation link, and one sentence explaining that restricting to odd p only weakens the hypothesis (§4.1). This lets a reader check the faithfulness without opening the Lean source.
- **m2 (API completeness).** `quaternaryAvoidingAverage_supported` exists, but there is no `ternaryAvoidingAverage_supported` (f vanishing on [1/2, 1] ⇒ average 0). The support can be read off the definition, so nothing is false. Still, the W2 claim that the dual averages are supported on the avoiding sets is kernel-stated only for base 4. Add the two-line ternary analogue, or say in the note that ternary support is by inspection.
- **m3 (scope list, W2 note).** The note does not list the W1 results that are **not** formalized: the stronger base-4 all-digit threshold 2472/15445 (> 4/25) of W1-E Theorem 2, Theorem A minimax duality, the "every nonempty proper subset" barriers of Theorem B for b = 3, 4, the degree-10 decimal criterion, and the irrational single-orbit realization of the W1-A1 sharpness claim (the last is mentioned). A reader may otherwise take 5/48 for the best published base-4 all-digit threshold in Phase 50. Add a short "not formalized" sentence.
- **m4 (literature context, W2 note).** The Lean note does not mention the unconditional published comparators for zero counts: BBCP Theorem 7.1 (constant 1/√2) and the Ridout remark in Bugeaud 2012 (p. 177, constant 1). Without them the reader cannot see what the formalized √2 and √(8/π) constants add. The comparison exists in `w1-b-quadratics-astra.md` and only needs a link and a sentence.

### Nits

- **n1.** "The unsigned ternary all-digit threshold is strictly below 1/4" reads as if the threshold value were below 1/4. Suggested wording: "requires limsup < 1/4 (strict). The 1/10 orbit shows equality is not enough."
- **n2.** `lowFourier b` is a public definition with an `if b = 4` special case. For other bases it silently uses only F₁ and F₂. Document it as "base-3/base-4 specific", or split it into `lowFourier3` and `lowFourier4`.
- **n3.** In `binaryPairs_eventually_two_of_Ridout` the local constant 2(D+3) is named `phaseCos₀`. The name is misleading and looks like an automated rename. It is cosmetic.
- **n4.** `ClassicalDigitBounds.goldenRatio` duplicates Mathlib's `goldenRatio` (same definition). A bridge lemma `goldenRatio = _root_.goldenRatio`, or reuse of Mathlib's, would avoid ambiguity if a downstream file opens both namespaces.
- **n5.** In `outer_average_le_prefix`, `quaternary_zero_prefix` and `ternary_zero_prefix`, the proof chooses m and M from G, b and ε alone, but the statement is `∀ x, ∃ m M`. It could be strengthened to `∃ m M, ∀ x` at no cost. The docstring's "uniform" means uniform in N only.
- **n6.** I did not reproduce the W2 receipt line `[7602/7603] Built … (18s)` because the review was read-only (`--no-build`). The up-to-date state and the warning-free stored trace log are consistent with it.

## 7. What was not checked

- I did not rebuild the module or upstream modules. I relied on the existing Hail artifacts plus the `leanchecker` replay.
- I did not re-verify the paper-level realization arguments in W1-E Theorem A(2) or Ridout's theorem itself. Ridout remains unformalized External input.
- I did not re-open BBCP, Bugeaud (2012) or Rivoal (2008). For m4 I relied on `w1-b-quadratics-astra.md` and `r-b-quadratics-review-sonnet.md` for their statements.

**Cross-provider AI review is not independent human peer review.**
