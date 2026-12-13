# Phase 64 R3: Lean referee report on `Phase64DecimalEuler.lean`

**Referee:** R3-DecimalEuler (Claude Opus 5.5), cross-provider referee of the Lean file written by Astra 6.3.
**Worktree:** `research/phase-64-classical-digit-laws` at `eb07a77d`. The audited file is untracked.
**Audited file:** `NormalityChecker/Phase64DecimalEuler.lean`, 1374 lines, SHA-256 `d0119fe45f56ea343e59fe7bab53b32481aefd75c33bb59e9aa62dd2ef1e354f` (LF line endings).
**Cross-references:**
- `ComplementaryRadixBounds.lean`: `pade_general_half_integer`, `padePrevious`, `padeThree_recurrence`, `pade_adjacent_power_two_bound`, `pade_valuation_two_{minus_seven,seven_minus}`.
- `Phase63DoublingWindowDiscrepancy.lean`: `scaledDist`, `doublingCenter`, `sharpCoeff`, `floor_to_doubling_eventually`, `sharp_threshold`.
- `SimpleNormalityKernel.lean`: `wordAt`, `distInt`.
- `GlobalArithmeticBounds.lean`: `padeDenominator`.
- `notes/phase64/w1-e1-decimal-e-opus.md` and `notes/phase64/r1-e1-decimal-e-review-astra.md`.

This is a cross-model review. It is not independent human peer review.

## Verdict

**PASS. No Critical, Major or Minor findings affect the mathematics.** All 13 public theorems compile in the Lean kernel on Hail and depend only on `[propext, Classical.choice, Quot.sound]`. The public def `signedDenominator` depends on no axioms. Every statement says what its name and the E1 note claim. None is vacuous. The decimal digit windows are indexed correctly. The `decide +kernel` sieve has a complete, proved bridge to `padeDenominator` and to the target 18·10ⁿ. It enumerates every pair with 1 ≤ *a*, *h* ≠ 0 and *a*·|*h*| ≤ 256, with both signs of *h* and both parities of *k*. I found no gap.

There is one **Minor** finding: the module is not yet registered in `NormalityChecker.lean` or `Audit.lean`, so `lake build` and the release gate do not cover it yet. There are also five **Notes**.

Evidence label for the headline results: **Kernel-verified.** The four survivor rows are excluded by Jacobi-symbol proofs in Lean. Every other non-hand row is excluded by kernel-checked computation. No step is a paper deduction or an external input.

## 1. Independent Hail verification

- **Inputs.** I copied the file byte-for-byte into a fresh `/tmp/r3-decimal-e-audit`. I also made a copy with 14 `#print axioms` lines appended after `end`, and `cmp` confirmed that this copy begins with the unmodified file.
- **Dependencies.** I compiled against `~/phase38-full-gate` (HEAD `3ef63df1`, clean, read-only), using its `lake env` `LEAN_PATH` and toolchain `leanprover/lean4:v4.36.0`. The worktree dependencies are identical to that tree after stripping CR:
  - `git diff b69a8690 HEAD -- NormalityChecker/` is empty;
  - the LF-normalised SHA-256 hashes of `Phase63DoublingWindowDiscrepancy`, `ComplementaryRadixBounds`, `GlobalArithmeticBounds`, `ClassicalDigitObstructions` and `SimpleNormalityKernel` match Hail exactly.
- **Command.** `lean +leanprover/lean4:v4.36.0 AuditCopy.lean`.
  - Exit 0, no errors, no warnings.
  - Wall time 37.35 s. Peak RSS 3.50 GB.
- **Axioms.**

| Declaration | Axioms |
|---|---|
| `padeDenominator_shift_congr` | propext, Classical.choice, Quot.sound |
| `padeDenominator_shift_congr_signed` | same |
| `pade_jacobi_one_seventeen` | same |
| `pade_jacobi_seventeen_one` | same |
| `pade_jacobi_one_neg_twentyThree` | same |
| `pade_jacobi_twentyThree_neg_one` | same |
| `euler_even_base_floor_nine_halves` | same |
| `euler_even_base_three_floor_seventeen_halves` | same |
| `euler_decimal_floor_257_halves` | same |
| `euler_decimal_scaledDist_257_eighteenths` | same |
| `euler_decimal_doublingCenter_257` | same |
| `euler_decimal_long_window_has_transition` | same |
| `euler_decimal_window_has_transition` | same |
| `signedDenominator` (def) | none |

`Lean.ofReduceBool` and `Lean.trustCompiler` are absent, so nothing uses `native_decide`.

- **Cleanup.** `/tmp/r3-decimal-e-audit` was removed afterwards, and `~/phase38-full-gate` still has a clean `git status`.

## 2. Forbidden-token scan

A case-sensitive grep for the following tokens found **zero** matches:

`sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`, `admit`, `set_option`, `local instance`, `opaque`, `macro`, `elab`, `@[csimp`, `ofReduceBool`, `run_cmd` and `#eval`

The file uses `decide +kernel` 31 times. Every use is the kernel-checked `decide` variant, not `native_decide`. Its trusted base is the ordinary Lean kernel with GMP-accelerated `Nat` literals: `+`, `*`, `%`, `/`, `|||`, `<<<` and `testBit`. The `@[expose] public section` and `import all` follow the house style of Phase 63.

## 3. Statement faithfulness and non-vacuity

Here *D* = `padeDenominator`, with *D*₀ = *D*₁ = 1 and *D*ₖ₊₂ = (4*k*+6)·*D*ₖ₊₁ + *D*ₖ. The previous-denominator column is `padePrevious k = if k = 0 then −1 else D (k−1)`.

1. **`padeDenominator_shift_congr (k u : ℕ)`** states *D*ₖ₊ᵤ ≡ (−1)ᵘ·*D*ₖ (mod *u*). The modulus is the whole shift, with no coprimality hypothesis, and the case *u* = 0 is trivially true. The private `shiftPair` proves the same congruence for the `padePrevious` column too. This matches E1 §4 and is stronger than any statement restricted to *w* coprime to 30.

2. **`padeDenominator_shift_congr_signed (k u : ℤ)`** states that `signedDenominator (k+u) ≡ (−1)^|u| · signedDenominator k [ZMOD |u|]`.
   - `signedDenominator k` is *D*ₖ for *k* ≥ 0 and −*D*₋ₖ₋₁ for *k* < 0, which is E1's reflection *D*₋ⱼ₋₁ = −*D*ⱼ with *D*₋₁ = −1.
   - The private lemma `backward` proves that the extension satisfies the three-term recurrence at every integer index, including across −1/2.
   - Negative *u* is reduced to positive *u* by shifting back and using ((−1)ᵘ)² = 1.
   - The statement is faithful and covers all signs.

3. **The four `pade_jacobi_*` theorems** each have hypotheses 8 ≤ *n*, 3 ≤ *k* and *k* even. All three are jointly satisfiable, so the theorems are not vacuous.

   | Theorem | Statement |
   |---|---|
   | `pade_jacobi_one_seventeen` | 1·*D*ₖ + 17·*D*ₖ₋₁ ≠ 18·10ⁿ |
   | `pade_jacobi_seventeen_one` | 17·*D*ₖ + 1·*D*ₖ₋₁ ≠ 18·10ⁿ |
   | `pade_jacobi_one_neg_twentyThree` | *D*ₖ − 23·*D*ₖ₋₁ ≠ 9·10ⁿ |
   | `pade_jacobi_twentyThree_neg_one` | 23·*D*ₖ − *D*ₖ₋₁ ≠ 9·10ⁿ |

   - The last two are equivalent to the sieve rows (2, −46) and (46, −2) with target 18·10ⁿ. `noException` performs this reduction with `linarith`.
   - The restriction to even *k* is correct. The private `exceptional` returns `true` only when *p* = 0, so all odd-*k* rows of these four pairs must be closed by the sieve, and `decide +kernel` confirms that they are.
   - Inside the proofs, every residue class used for *k* (mod 32, 27, 5 and 11) comes from a `projection` checked by `decide +kernel`. The lemma `project` transports each class back to *k*, and its side condition *d* | 2*m* holds in every use: 32 | 512, 5 | 50, 27 | 54 and 11 | 22.
   - The moduli *w* (`jac1_div` … `jac4_eleven`) are proved by `omega` to divide *k* − *r*. Their residues mod 8 (3, 5, 5 and 1) exclude *w* = 1, and in row 4 the residue mod 11 excludes *w* = 1.
   - The anchors are proved by `decide`: *F*(1) = 18, *F*(0) = 16, *F*(2) = −16·2 for the doubled row and *F*(1) = 44 for the doubled row. These match E1 §4 (F(2) = −16 and F(1) = 22 before doubling).

4. **`euler_even_base_floor_nine_halves`** has hypotheses `0 < s`, `2 ≤ b`, `2 ∣ b` and `0 < ε`, all quantified as requested. The conclusion is that eventually 9/2 − ε ≤ *q*·`distInt`(*q*·*e*), where *q* = *s*·*b*ⁿ is cast to ℝ. That is liminf ≥ 9/2.

5. **`euler_even_base_three_floor_seventeen_halves`** has the same hypotheses plus `∀ᶠ n in atTop, 3 ∣ s*b^n`, which is the eventual form of 3 | *s*·*b*ⁿ, and concludes the bound with 17/2 − ε. It is not vacuous: for example *s* = 3, or *b* = 6.

6. **`euler_decimal_floor_257_halves`** states that for each ε > 0, eventually 257/2 − ε ≤ 9·10ⁿ·`distInt`(9·10ⁿ·*e*). It is obtained from `evenFloor` with *s* = 9 and *b* = 10. The real literal `(9*10^n : ℝ)` is definitionally equal to the cast `((9:ℕ):ℝ)*((10:ℕ):ℝ)^n` through `instOfNat`/`Nat.cast`, and the kernel accepted the unification.

7. **`euler_decimal_scaledDist_257_eighteenths`** states that eventually 257/18 − ε ≤ `scaledDist 10 e n`.
   - By definition, `scaledDist 10 e n` = 10ⁿ·`distInt`(10ⁿ·9·*e*).
   - It follows exactly by dividing item 6 by 9 with slack 9ε. No factor moves across `distInt`.

8. **`euler_decimal_doublingCenter_257`** states that eventually log(257·*e*·ln 10/810)/(2 ln 10) − η ≤ `doublingCenter 10 e T`, for every η > 0.
   - The constant is literally the requested expression.
   - `hr` proves (257/18)/`sharpCoeff 10` = 257*e* ln 10/810, using `sharpCoeff 10` = 90/(2*e* ln 10).
   - The proof applies `sharp_threshold` and `floor_to_doubling_eventually` at *c* = 257/18 − δ.
   - **Positivity of the constant is not part of the Lean statement.** It is not needed for the statement to be true: it is a lower bound for every η > 0. Numerically, 257*e* ln 10/810 ≈ 1.98590 and the constant ≈ 0.148979 > 0, which agrees with E1's rational enclosure (> 1.985). See Note N2.

9. **`euler_decimal_window_has_transition`** states that eventually there is a *j* with *n* ≤ *j*, *j* + 1 < 2*n* and `wordAt 10 1 e j ≠ wordAt 10 1 e (j+1)`. See §4 for the indexing.

10. **`euler_decimal_long_window_has_transition`** is the same with *j* + 1 < 2*n* + 1. It is proved from the 17/2 floor alone, as E1 §5 says. It is logically implied by item 9 (Note N3).

## 4. Decimal digit indexing (critical check)

- **The digit function.** `wordAt 10 1 x j` is ⌊10·{10ʲ·*x*}⌋ (`wordAt`, `shift` in `Basic.lean:15`). This is the (*j*+1)-th fractional decimal digit, 1-indexed. For example, *j* = 0 gives ⌊10·0.71828…⌋ = 7, the first digit after the point of *e* = 2.71828….
- **Short window.** The pair (*j*, *j*+1) compares the digits at places *j*+1 and *j*+2. The range *n* ≤ *j* ≤ 2*n* − 2 therefore covers places *n*+1 through 2*n*, a window of length *n* with *n* − 1 adjacent comparisons. A transition exists if and only if places *n*+1 … 2*n* are not all equal. This is exactly E1's statement.
- **Long window.** *n* ≤ *j* ≤ 2*n* − 1 covers places *n*+1 … 2*n*+1, a window of length *n*+1. This is exactly the A4 corollary.
- **No off-by-one and no vacuity.** For *n* ≥ 2 the ranges are non-empty, and the `∀ᶠ` absorbs small *n*.
- **The bridge.** `repeatedBound x n L` takes the hypothesis "digits at *j* and *j*+1 agree whenever *n* ≤ *j* and *j*+1 < *n*+*L*", which means places *n*+1 … *n*+*L* are constant. It concludes 10ᴸ·‖9·10ⁿ*x*‖ ≤ 9. The proof uses the integer 9⌊10ⁿ*x*⌋ + *d* and the exact identity 9·*W* + *d* = *d*·10ᴸ for the repeated word (`repeatedWord`).
- **Short-window contradiction.** With *L* = *n*, the bound gives 9·10ⁿ‖·‖ ≤ 81 < 257/2 − 1.
- **Long-window contradiction.** With *L* = *n*+1, the bound gives ≤ 8.1 < 17/2 − 1/4.
- **Conclusion.** The hypotheses passed to `repeatedBound` (`h j hj (by omega)`) match the windows exactly.

## 5. Adversarial audit of the `decide +kernel` sieve

**State table.** `states m i` lists the triples (*i*′, *D*ᵢ′ mod *m*, `padePrevious` *i*′ mod *m*) for *i*′ ≤ *i*.
- `headState` proves the head is correct by induction. It seeds at (0, 1, *m*−1) = (0, *D*₀, −1 mod *m*) and steps by `padeThree_recurrence`.
- `memState` proves that every *i*′ ≤ *i* is present.

**Period wrap-around.** `stateAt` places the true state of an arbitrary *k* at index *k* mod 2*m* in `states m (2m−1)`. It writes *k* = *i* + *u* with *u* = 2*m*·⌊*k*/(2*m*)⌋, applies `shiftPair i u` to both columns (proved for every natural *u*), uses *m* | *u* and (−1)ᵘ = 1 because *u* is even, and reduces modulo *m*. It does not assume that the period divides anything further. Parity is preserved, since (*k* mod 2*m*) mod 2 = *k* mod 2.

**Hits and masks.** Three lemmas carry a hit from the arithmetic to the bitmask:
- `atForm` shows (*a*·res *D* + res *h*·res prev) mod *m* = res(*a*·*D*ₖ + *h*·prevₖ), for `res m x = (x % m).toNat` with *m* > 1.
- `hit` then shows that the true residue of `form a h k` is always hit at parity *k* mod 2.
- `maskHit` transfers a hit to the bitmask by induction on the list.

All three go in the sound direction: from the existence of a solution to "the bit is set".

**`row` disjuncts.** `coordinates` refutes each disjunct for a hypothetical solution:

| Disjunct | Why it is false for a solution |
|---|---|
| `hand` | `handBound` gives 2^(n−8) ≤ 8*k*², contradicting `growth`, which gives 8*k*² < 2^(n−8) |
| `!passes … 8 0` and `!passes … 256 0` | 2ⁿ \| *q* with *n* ≥ 8, so 256 \| 2*q* = form |
| `!passes … 3 0` (B = 17) | 3 \| *q* |
| `!passes … 25 0` and `!passes … 27 18` (B = 257) | `decimalMods` proves 18·10ⁿ ≡ 0 (mod 25) and ≡ 18 (mod 27) for *n* ≥ 8 |
| `exceptional` | `noException` applies the four Jacobi theorems |
| `reject` | `reject_sound` |

So for every (*a*, *h*, parity) covered by the sweep, `row = true` contradicts the existence of a solution.

**`reject` soundness.** Each witness triple (*m*, *o*, *f*) is validated at run time by the checks 1 < *m*, 0 < *f*, 0 < *o*, 10ᵒ ≡ 1 (mod *m*) and *o* | *d*·*f*. The theorem `reject_sound` proves by induction that, for a true solution with *n* = *r* + *d*·*t*:
- the branch *j* = *t* mod *f* has its mask bit set, because 10ⁿ ≡ 10^(s mod o) (mod *m*);
- its recursive call returns `false`.

The empty list returns `false`. So `reject … = true` can only certify that every exponent class is excluded. The witness table `witnesses` is untrusted data: a wrong or missing entry makes `decide +kernel` fail; it cannot make the proof unsound.

**Enumeration completeness.** `sweep B l count` covers *a* ∈ [*l*, *l*+count) and *h* = ±(*j*+1) for *j* < ⌊(*B*−1)/*a*⌋. That is exactly the set 1 ≤ |*h*| ≤ (*B*−1)/*a*, which is the same as *a*·|*h*| ≤ *B* − 1. Each pair is tested for both signs and both parities (`row … b 0`, `b 1`, `-b 0`, `-b 1`). The blocks are contiguous:
- *B* = 257: 1, 2, 3, 4–5, 6–8, 9–13, 14–21, 22–31, 32–49, 50–75, 76–111, 112–159, 160–209 and 210–256, ending at 210 + 47 = 257.
- *B* = 9: *a* ∈ [1, 9).
- *B* = 17: *a* ∈ [1, 17).

The lemma `checked` picks the right block by a `by_cases` ladder. It derives *a* < *B* from *a* ≤ *a*·|*h*| < *B*, and recovers |*h*| ≤ (*B*−1)/*a* by `Nat.le_div_iff_mul_le`.

- **The edge |*ah*| = 256.** It is included, because *a*·|*h*| < 257.
- **The sign of *a*.** It is not assumed. `positiveCoord` proves *a* > 0 from *k* ≥ 260, |*h*| ≤ 256 and form > 0, using *D*ₖ > 256·*D*ₖ₋₁.
- **Parity.** The sweep does not impose *a* ≡ *h* (mod 2). It checks all pairs, which is a superset of E1's 1472 equal-parity pairs.

**Hand cases.** `hand` covers *h* = ±*a* at both parities, and *h* = −7*a* and *a* = −7*h* at even *k* only. Odd-*k* rows and the plus-seven rows must fail the local mod-8 or mod-256 tests, and the kernel confirms that they do.

`handBound` reduces each case to the kernel-verified upstream lemmas `pade_adjacent_power_two_bound` (with `sgn` = true or false), `pade_valuation_two_minus_seven` and `pade_valuation_two_seven_minus`. It strips the 2-part of the common factor with `strip`, using *c* ≤ 256 ⇒ v₂(*c*) ≤ 8. The exponent loss of 8 is absorbed by `growth`, which supplies 8*k*² < 2^(n−8).

**Lattice step.** `evenFloor` instantiates `pade_general_half_integer` with *U* = 129 ≥ 257/2, *J* = max(260, *C*) and *q* ≥ 7 from `growth`. Two earlier gaps are now closed:
- Non-coincidence is proved for all *i* ≥ 1 (`noCoincidence`) by the 2ⁿ | *q* argument, so the gcd discussion in E1 §6 is not needed.
- The returned identity 2*q* = *a*·*D*ⱼ₊₁ + *h*·*D*ⱼ is matched to `form a h (j+1)` by `padePrevious_step`.

The final triangle inequality uses the returned error bound 64·129²/(*j*+1) < ε for *j* ≥ *C*.

**Conclusion.** I found no missing sign, factor, parity, boundary pair, unhandled hand case or unproved `Nat`/`Int`/`mod` bridge.

## 6. Findings

**Critical:** none.
**Major:** none.

**Minor**

- **M1 — Not yet integrated.** `NormalityChecker.lean` does not import `NormalityChecker.Phase64DecimalEuler`, and `Audit.lean` has no `#print axioms` block for it. The sibling file `Phase64MonicQuadraticAndWindows.lean` is in the same state. Until both are added, `lake build`, `Audit.lean`, `leanchecker` and the README theorem index will not cover these theorems. The integrator should:
  1. add the import;
  2. add the 13 theorems and `signedDenominator` to `Audit.lean`;
  3. rerun the full Hail gate.

  The standalone cost observed here was 37 s and 3.5 GB peak RSS.

**Notes**

- **N1 — Private upstream dependency.** The proof depends through `import all` on private declarations in `ComplementaryRadixBounds`, among them `pade_general_half_integer` and `padePrevious`. This is acceptable and matches earlier phases. Renaming those private lemmas would break this file silently, without any change to its public API.
- **N2 — Positivity is numerical only.** Positivity of the doubling-centre constant (≈ 0.149) is not stated in Lean. If the registry or README calls the constant "positive", label that clause as a finite numerical check (E1's rational enclosure), or add a one-line Lean lemma.
- **N3 — The long-window theorem is redundant.** `euler_decimal_long_window_has_transition` follows from `euler_decimal_window_has_transition`, since the longer window contains the shorter. Its value is that it needs only the 17/2 floor, without the sieve. The docstring says this somewhat tersely.
- **N4 — Missing docstrings.** `euler_decimal_scaledDist_257_eighteenths` and `euler_decimal_doublingCenter_257` have no docstrings. This is cosmetic.
- **N5 — Scope.** Every result here is a liminf lower bound on a scaled distance, or an eventual digit-change statement. None says anything about digit frequencies, normality, attainment of 257/2 or optimality. No benchmark status should change on the strength of this file alone.

## 7. Scope statement

- I checked the statements, the proof architecture, the trust boundary and the kernel compilation.
- I did not run a second implementation of the sieve. The kernel's `decide +kernel` evaluation is itself the certificate, and E1 and R1 already supply independent Python replays of the counts.
- This is a cross-model review (Claude Opus 5.5 reviewing Astra 6.3's formalization). It is not independent human peer review.
