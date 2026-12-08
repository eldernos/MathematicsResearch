# Phase 57 Wave III — Ternary carry transfer and the √5 square-residue test

Module: [`NormalityChecker.Phase57TernaryCarry`](../../NormalityChecker/Phase57TernaryCarry.lean).
Inputs: [W1-W Theorems 2(1) and 4(2b)](w1-w-wildcard-neon.md), [W1-A2 §2](w1-a2-ternary-square-astra.md), and the [Phase 56 recurrence lemmas](../../NormalityChecker/Phase56ClassicalRecurrence.lean).
Local branch: `research/phase-57-classical-digit-distribution`, base receipt `4b81542ecccd4a93427e3f1e45fbecca6b431c0b`.

## What the module proves

- **Doubling.** An aligned `102` in `2x` pulls back to `012` or `201` in `x`; `120` pulls back to `021` or `210`. The triggers start with `1` and have no further `1` in the window, so they cannot overlap. Injecting each trigger into a position of any chosen original digit gives the exact combined count bound through `N + 2` starts. The theorem includes negative reals and terminating expansions. Integer translation gives the √5 companion of the golden ratio; an exact square-root identity gives the √8 companion of √2.
- **Dyadic multipliers.** Squaring lifts the congruence by one power of two and toggles the two lifts of each odd residue. Modulo `2^(k+1)`, the order of `3` is `2^(k-1)`, and the orbit of an odd residue is exactly its class `1,3 mod 8` or `5,7 mod 8`. Explicit representatives in all three open thirds work for every `k ≥ 3`, including `k = 3`. For a word of `2^(k-1)` ones, the preimage is close enough to the odd-numerator dyadic center that each of those three representatives still determines the native digit. The proof uses a non-strict lower bound and a strict upper bound, as required by the greedy cylinders. At `k = 3`, the shorter trigger `111` forces the alphabet within five places by a kernel-reduced finite check of the integer interval bounds. Its trigger length is minimal: `x = 56/81 = 0.2002₃` has no `1` anywhere, while `8x` starts with `11`.
- **Every √5 cut.** If the two following digits are outer, their word code `j` is one of `0, 2, 6, 8`. For `h = 3^m`, fractional tail `v`, and `w = 2√5·v − v²/h`, the proof bounds `w − j/2` strictly between `−4/81` and `1/2` using `h ≥ 81`. The modular square identity makes `r_m + w − j/2` an integer; if `4/81 ≤ r_m ≤ 1/2` it would be strictly between `0` and `1`. All four outer branches are covered, with no restriction on the preceding digit.
- **Discrepancy.** A fixed extreme-discrepancy bound `θ < 1/2` on arbitrarily long prefixes gives each carry state upper visiting density at least `1/2 − θ`. In particular `D⁻ < 1/2` yields positive upper visiting density for each state. Both directions of flip recur; Phase 56’s carry relation and `ternary_outer_recurrence_iff` then give the claimed digits. Mere strict discrepancy `< 1/2` *on the two half-circle intervals* without a uniform margin is insufficient: for `y = 2/3` the right half is visited only at `n = 0`, but its frequency is `1/N` and the left-half frequency is `1 − 1/N`, so both errors are strictly below `1/2` for every `N ≥ 2`. The result does not assign a positive density to the flips.

Non-vacuity is checked in Lean: `1111` occurs at `n = 0` for `8·(1/16)` and at `n = 2` for the genuine golden-ratio companion `4√5`. At the genuine cut `m = 8`, `P₈ = 14670`, `r₈ = 1539/6561`, and the next two trits are `21`. These are **Kernel-verified** finite instances, not evidence that the hypotheses occur infinitely often in either classical constant. The recurrence/transfer implications are **Kernel-verified**; the required infinite-trigger antecedents for the named constants remain **Open** here. No benchmark status changes. Cross-model review is not independent human peer review.

## Exact public signatures

All names below live in `NormalityChecker.Phase57TernaryCarry`. `wordAt` uses zero-based starts: digit `wordAt 3 1 x n` is the `(n+1)`st trit after the radix point. `TernaryRecurs x d` means a digit `d` is found at arbitrarily late starts.

```lean
ternary_double_102_forces_perm (x : ℝ) (n : ℕ)
    (h : wordAt 3 3 (2 * x) n = 11) :
    wordAt 3 3 x n = 5 ∨ wordAt 3 3 x n = 19

ternary_double_120_forces_perm (x : ℝ) (n : ℕ)
    (h : wordAt 3 3 (2 * x) n = 15) :
    wordAt 3 3 x n = 7 ∨ wordAt 3 3 x n = 21

ternary_double_perm_full_alphabet (x : ℝ) (n : ℕ)
    (h : wordAt 3 3 (2 * x) n = 11 ∨ wordAt 3 3 (2 * x) n = 15) :
    ∀ d < 3, ∃ t < 3, wordAt 3 1 x (n + t) = d

ternary_double_perm_count (x : ℝ) (N d : ℕ) (hd : d < 3) :
    wordCount 3 3 (2 * x) 11 N + wordCount 3 3 (2 * x) 15 N ≤ wordCount 3 1 x d (N + 2)

ternary_perm_count_goldenRatio (N d : ℕ) (hd : d < 3) :
    wordCount 3 3 (Real.sqrt 5) 11 N + wordCount 3 3 (Real.sqrt 5) 15 N ≤
      wordCount 3 1 goldenRatio d (N + 2)

ternary_perm_count_sqrt_two (N d : ℕ) (hd : d < 3) :
    wordCount 3 3 (Real.sqrt 8) 11 N + wordCount 3 3 (Real.sqrt 8) 15 N ≤
      wordCount 3 1 (Real.sqrt 2) d (N + 2)

orderOf_three_dyadic (k : ℕ) (hk : 3 ≤ k) :
    orderOf (3 : ZMod (2 ^ (k + 1))) = 2 ^ (k - 1)

ternary_dyadic_cosets (k a b : ℕ) (hk : 3 ≤ k) (ha : a % 2 = 1)
    (hb : b % 2 = 1) (hbM : b < 2 ^ (k + 1)) :
    (∃ t < 2 ^ (k - 1), (3 ^ t * a) % (2 ^ (k + 1)) = b) ↔
      a % 8 / 4 = b % 8 / 4

ternary_dyadic_cosets_meet_thirds (k a d : ℕ) (hk : 3 ≤ k) (ha : a % 2 = 1)
    (hd : d < 3) :
    let M := 2 ^ (k + 1)
    ∃ b < M, b % 2 = 1 ∧ a % 8 / 4 = b % 8 / 4 ∧ d * M < 3 * b ∧ 3 * b < (d + 1) * M

ternary_pow2_ones_full_alphabet (k : ℕ) (hk : 3 ≤ k) (x : ℝ) (n : ℕ)
    (h : wordAt 3 (2 ^ (k - 1)) ((2 : ℝ) ^ k * x) n = (3 ^ (2 ^ (k - 1)) - 1) / 2) :
    ∀ d < 3, ∃ t < 2 ^ (k - 1), wordAt 3 1 x (n + t) = d

ternary_eight_1111_full_alphabet (x : ℝ) (n : ℕ) (h : wordAt 3 4 (8 * x) n = 40) :
    ∀ d < 3, ∃ t < 4, wordAt 3 1 x (n + t) = d

ternary_eight_1111_witness : wordAt 3 4 (8 * ((1 : ℝ) / 16)) 0 = 40

ternary_eight_111_full_alphabet (x : ℝ) (n : ℕ) (h : wordAt 3 3 (8 * x) n = 13) :
    ∀ d < 3, ∃ t < 5, wordAt 3 1 x (n + t) = d

ternary_eight_11_counterexample :
    wordAt 3 1 (8 * ((56 : ℝ) / 81)) 0 = 1 ∧ wordAt 3 2 (8 * ((56 : ℝ) / 81)) 0 = 4 ∧
      ∀ n : ℕ, wordAt 3 1 ((56 : ℝ) / 81) n ≠ 1

ternary_1111_full_alphabet_goldenRatio (n : ℕ)
    (h : wordAt 3 4 (4 * Real.sqrt 5) n = 40) :
    ∀ d < 3, ∃ t < 4, wordAt 3 1 goldenRatio (n + t) = d

ternary_1111_full_alphabet_sqrt_two (n : ℕ) (h : wordAt 3 4 (Real.sqrt 128) n = 40) :
    ∀ d < 3, ∃ t < 4, wordAt 3 1 (Real.sqrt 2) (n + t) = d

ternary_111_full_alphabet_goldenRatio (n : ℕ)
    (h : wordAt 3 3 (4 * Real.sqrt 5) n = 13) :
    ∀ d < 3, ∃ t < 5, wordAt 3 1 goldenRatio (n + t) = d

ternary_111_full_alphabet_sqrt_two (n : ℕ) (h : wordAt 3 3 (Real.sqrt 128) n = 13) :
    ∀ d < 3, ∃ t < 5, wordAt 3 1 (Real.sqrt 2) (n + t) = d

ternary_1111_goldenRatio_witness : wordAt 3 4 (4 * Real.sqrt 5) 2 = 40

noncomputable def sqrtFivePrefix (m : ℕ) : ℕ := ⌊(3 : ℝ) ^ m * Real.sqrt 5⌋₊

noncomputable def sqrtFiveSquareResidue (m : ℕ) : ℝ :=
    ((sqrtFivePrefix m ^ 2 % (3 ^ m : ℕ) : ℕ) : ℝ) / ((3 ^ m : ℕ) : ℝ)

ternary_sqrt_five_square_residue (m : ℕ) (hm : 4 ≤ m)
    (hl : 4 / 81 ≤ sqrtFiveSquareResidue m) (hu : sqrtFiveSquareResidue m ≤ 1 / 2) :
    wordAt 3 1 (Real.sqrt 5) m = 1 ∨ wordAt 3 1 (Real.sqrt 5) (m + 1) = 1

ternary_sqrt_five_square_residue_at_eight :
    sqrtFiveSquareResidue 8 = 1539 / 6561 ∧
      wordAt 3 1 (Real.sqrt 5) 8 = 2 ∧ wordAt 3 1 (Real.sqrt 5) 9 = 1

ternary_doubleCarry_half_iff (y : ℝ) (n : ℕ) :
    (ternaryDoubleCarry y n = 0 ↔ shift 3 y n < 1 / 2) ∧
      (ternaryDoubleCarry y n = 1 ↔ 1 / 2 ≤ shift 3 y n)

ternary_recurrence_of_half_visits (y : ℝ)
    (h₀ : ∃ᶠ n : ℕ in atTop, shift 3 y n < 1 / 2)
    (h₁ : ∃ᶠ n : ℕ in atTop, 1 / 2 ≤ shift 3 y n) :
    (∃ᶠ n : ℕ in atTop, ternaryDoubleCarry y n = 0 ∧ ternaryDoubleCarry y (n + 1) = 1) ∧
    (∃ᶠ n : ℕ in atTop, ternaryDoubleCarry y n = 1 ∧ ternaryDoubleCarry y (n + 1) = 0) ∧
    TernaryRecurs y 0 ∧ TernaryRecurs y 2 ∧ TernaryRecurs (2 * y) 1

ternary_carry_state_density (y θ : ℝ)
    (h : ∃ᶠ N : ℕ in atTop, radixDiscrepancy 3 y N ≤ θ) :
    1 / 2 - θ ≤ limsup (frequency (shift 3 y) 0 (1 / 2)) atTop ∧
    1 / 2 - θ ≤ limsup (frequency (shift 3 y) (1 / 2) 1) atTop

ternary_carry_state_density_of_disc_lt_half (y : ℝ)
    (h : liminf (radixDiscrepancy 3 y) atTop < 1 / 2) :
    0 < limsup (frequency (shift 3 y) 0 (1 / 2)) atTop ∧
    0 < limsup (frequency (shift 3 y) (1 / 2) 1) atTop

ternary_outer_recurrence_of_disc_lt_half (y : ℝ)
    (h : liminf (radixDiscrepancy 3 y) atTop < 1 / 2) :
    (∃ᶠ n : ℕ in atTop, ternaryDoubleCarry y n = 0 ∧ ternaryDoubleCarry y (n + 1) = 1) ∧
    (∃ᶠ n : ℕ in atTop, ternaryDoubleCarry y n = 1 ∧ ternaryDoubleCarry y (n + 1) = 0) ∧
    TernaryRecurs y 0 ∧ TernaryRecurs y 2 ∧ TernaryRecurs (2 * y) 1
```

## Hail verification receipt

Hail Linux x86-64, `~/phase38-full-gate`, Lean 4.36.0 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), 2026-12-08 UTC. Hail was at `b7123b76`; the local base receipt changes only two Phase 56 notes relative to that commit, so the tracked Lean input is the same.

| Check | Result |
|---|---|
| `lake build NormalityChecker.Phase57TernaryCarry` | Exit `0`; module compiled in `5.6 s`, `7639` jobs overall, zero warnings and zero errors. |
| `/usr/bin/time -p lake env leanchecker NormalityChecker.Phase57TernaryCarry` | Exit `0`, no diagnostics; `real 7.03`, `user 3.09`, `sys 3.96` seconds. |
| `#print axioms` via `lake env lean --stdin` | Exit `0`; all 26 public theorems and both public definitions listed above depend on exactly `[propext, Classical.choice, Quot.sound]`. |
| Source scan | No `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, or `unsafe` in the module. |
| Local `Get-FileHash` and Hail `sha256sum` | Both `52a4d05125f5683adb93ce9e73b1c4d7909f81b1242c6fbef9cc03b0396dc144`. |
