# Phase 65 · W3 Lean decimal effective verification

**Evidence** Kernel-verified. Lean 4.36.0 elaborated the module on Hail and standalone `leanchecker` replayed it. The audit covered all 34 source theorems and seven generated equations recorded under this module. Every audited declaration uses only a subset of `propext`, `Classical.choice`, and `Quot.sound`. In particular, the audit found zero references to `Lean.ofReduceBool`, `Lean.trustCompiler`, `sorryAx`, or custom axioms.

The result concerns decimal digit changes and a restricted-denominator Diophantine bound. The [BC-16 benchmark](../../docs/benchmarks/classical-constants.toml#L397) has no status change. Normality of *e* remains open. The Wave I cross-model review was an AI review. Independent human peer review remains outstanding. [Wave I proof](w1-e1-decimal-effective-opus.md) · [Wave I review](r1-e1-decimal-effective-review-sol.md)

## Statements and proof scope

Write *d*₁, *d*₂, … for the fractional decimal digits of *e*. In Lean, `wordAt 10 1 (Real.exp 1) j` is *d*<sub>*j*+1</sub>. Let *T*(*N*) count the unequal adjacent pairs among the first *N* digits. Let *D*<sub>*k*</sub> and *P*<sub>*k*</sub> be the Padé denominators and numerators from Phase 64. Write *q* = 9·10<sup>*n*</sup> and *C*(*q*) = *q*‖*qe*‖, where ‖·‖ is distance to the nearest integer.

For every *n* ≥ 2, the window in positions *n* + 1 through 2*n* contains an unequal adjacent pair. For every *N* ≥ 3, *T*(*N*) ≥ 2 + ⌊log₂(*N* − 2)⌋, with equality at *N* = 3 and 4. The count combines changes at positions 1 and 2 with one change per disjoint dyadic interval supplied by the window theorem.

A constant window would force *C*(*q*) ≤ 81. With *U* = 81, the chord inequality bounds the Padé lattice error by the larger of the profile values at 1/4 and 324. The profile decreases with the lattice index. At *J* = 1104 that larger endpoint is at most 95/2. The Phase 64 coordinate bound gives |*ab*| ≥ 257, so the half-integer has magnitude at least 257/2, contradicting the strict lattice error bound and *C*(*q*) ≤ 81. The denominator comparison *D*₁₁₀₅ ≤ 4419<sup>1105</sup> ≤ 9·10<sup>4028</sup> supplies the scale condition for *n* ≥ 4028. This replaces the 50,005 cutoff for the tail. The 12 witness pairs starting at positions 3 through 4065 in the table cover 2 ≤ *n* ≤ 4064. The last pair uses digits 4065 and 4066. The Taylor enclosure, its digit extraction bridge, both denominator comparisons and every concrete digit certificate are checked in Lean. The two denominator comparisons and the concrete digit certificates use `decide +kernel`. The same lattice argument with *U* = 418/5 and *J* = 1244 proves *C*(*q*) > 418/5 for *n* ≥ 4602. [Lean module](../../NormalityChecker/Phase65DecimalEulerEffective.lean)

The exact signatures are the `#check` entries in the transcript. Names in the table are relative to `NormalityChecker.Phase65DecimalEulerEffective`.

| Public theorem | Mathematical meaning |
|---|---|
| `convex_profile_le_max` | For α ≥ 0 and 0 < *l* ≤ *x* ≤ *u*, α/*x* + β + γ*x* is bounded by the larger endpoint value. |
| `pade_lattice_half_integer_sharp` | Under the stated scale, noncoincidence and error hypotheses, gives nonzero same-parity coordinates *a*, *b* at some *k* ≥ *J*, the denominator bounds, the identity 2*q* = *aD*<sub>*k*+1</sub> + *bD*<sub>*k*</sub>, and a strict endpoint-profile bound on the distance from *q*(*qe* − *p*) to (−1)<sup>*k*</sup>*ab*/2. |
| `padeDenominator_succ_le_pow` | *D*<sub>*k*+1</sub> ≤ (4*k* + 3)<sup>*k*+1</sup>. |
| `decimal_growth_explicit` | For *n* ≥ 64 and positive *i* with *D*<sub>*i*</sub> ≤ 4*q*, gives 129(4*i* + 3) < 2<sup>*n*</sup> and 8*i*² < 2<sup>*n*−8</sup>. |
| `decimal_tail_size_4028` | *D*₁₁₀₅ ≤ *q* for *n* ≥ 4028. |
| `decimal_tail_size_4602` | *D*₁₂₄₅ ≤ *q* for *n* ≥ 4602. |
| `euler_decimal_floor_418_fifths_of_4602` | *C*(*q*) > 418/5 for *n* ≥ 4602. |
| `euler_decimal_floor_418_fifths` | *C*(*q*) > 418/5 for *n* ≥ 50005. |
| `euler_decimal_window_tail_4028` | Positions *n* + 1 through 2*n* contain a change for *n* ≥ 4028. |
| `euler_decimal_window_tail_50005` | The same window conclusion for *n* ≥ 50005. |
| `taylorNum_div_factorial` | *A*<sub>*M*</sub>/*M*! is the Taylor sum through the term 1/*M*!, where *A*<sub>*M*</sub> is `taylorNum M`. |
| `exp_one_taylor_enclosure` | *A*<sub>*M*</sub>/*M*! < *e* < (*A*<sub>*M*</sub> + 1)/*M*! for *M* ≥ 1. |
| `affineComp_fst` | With *M* ≤ 2<sup>fuel</sup>, the slope returned by the affine composition from 1 through *M* is *M*!. |
| `affineComp_fst_add_snd` | With the same fuel condition, the slope plus intercept is *A*<sub>*M*</sub>. |
| `digitCert_sound` | A true certificate with *M* ≥ 1, *M* ≤ 2<sup>fuel</sup> and *P* ≥ 2 identifies the digits in positions *P* − 1 and *P*. |
| `euler_decimal_digit_pair_1` | The pair starting at position 1 is 7, 1. |
| `euler_decimal_digit_pair_3` | The pair starting at position 3 is 8, 2. |
| `euler_decimal_digit_pair_5` | The pair starting at position 5 is 8, 1. |
| `euler_decimal_digit_pair_9` | The pair starting at position 9 is 8, 4. |
| `euler_decimal_digit_pair_17` | The pair starting at position 17 is 3, 5. |
| `euler_decimal_digit_pair_33` | The pair starting at position 33 is 2, 4. |
| `euler_decimal_digit_pair_65` | The pair starting at position 65 is 2, 4. |
| `euler_decimal_digit_pair_128` | The pair starting at position 128 is 9, 6. |
| `euler_decimal_digit_pair_255` | The pair starting at position 255 is 4, 8. |
| `euler_decimal_digit_pair_509` | The pair starting at position 509 is 1, 5. |
| `euler_decimal_digit_pair_1017` | The pair starting at position 1017 is 4, 3. |
| `euler_decimal_digit_pair_2033` | The pair starting at position 2033 is 7, 8. |
| `euler_decimal_digit_pair_4065` | The pair starting at position 4065 is 2, 3. |
| `euler_decimal_window_finite` | Positions *n* + 1 through 2*n* contain a change for 2 ≤ *n* < 4065. |
| `euler_decimal_change_all_n` | Positions *n* + 1 through 2*n* contain a change for every *n* ≥ 2. |
| `euler_decimal_change_at_two` | Positions 3 and 4 differ. |
| `euler_decimal_change_count` | *T*(*N*) ≥ 2 + ⌊log₂(*N* − 2)⌋ for every *N* ≥ 3. |
| `euler_decimal_change_count_at_three` | *T*(3) = 2. |
| `euler_decimal_change_count_at_four` | *T*(4) = 3. |

The compiled environment also attributes these public equational theorems to the module.

| Generated theorem | Mathematical meaning |
|---|---|
| `affineComp.eq_1` | Zero-fuel identity and single-map branches of the affine composition. |
| `affineComp.eq_2` | Successor-fuel base cases and the composition of the two recursively computed halves. |
| `digitCert.eq_1` | Boolean equality of the integer endpoint floors and matching of the final two digits. |
| `latticeProfile.eq_1` | Formula for the Padé lattice error profile. |
| `taylorNum.eq_1` | *A*₀ = 1. |
| `taylorNum.eq_2` | *A*<sub>*M*+1</sub> = (*M* + 1)*A*<sub>*M*</sub> + 1. |
| `NormalityChecker.ConvergenceDynamics.intPrefix.eq_1` | Unfolds the imported integer prefix to ⌊*b*<sup>*m*</sup>*x*⌋. |

## Verified source and environment

The Hail checkout at `~/phase38-full-gate` started clean at `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. Its existing `.lake` was used for the build. The only source added there was `NormalityChecker/Phase65DecimalEulerEffective.lean`. The verified source and built `.olean` were left there for replay. The Hail commands were run over SSH with LF Bash input and the setup below.

```bash
set -euo pipefail
cd "$HOME/phase38-full-gate"
export PATH="$HOME/.elan/bin:$PATH"
export LC_ALL=C.UTF-8
```

| Source measurement | Windows and Hail |
|---|---|
| Bytes | 40,285 |
| Lines | 809, with a final LF |
| CR bytes | 0 |
| SHA-256 | `edb2eddf75ab579f4ec29a26010c030ef28064fcd6562c0a6053bb34966c148e` |

The source scan found zero occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `partial`, and `decide +revert`. The fixes preserve the public statements. They remove tactic steps after closed goals, use the exact successor-power identity, prove monotonicity before specializing the large decimal exponents, and use the natural-number successor inequality before casting in the digit-floor proof.

## Hail build and standalone kernel replay

The final build produced zero warnings and zero errors. Lake replayed three informational tactic messages from the frozen dependency `ClassicalDigitObstructions`. Each command was timed with `/usr/bin/time -f 'elapsed=%e s exit=%x'`.

```text
Hail gate tracked tree verified clean at 250deacac3e2a771e6ea40e00ef4a8fb92737f57
NormalityChecker/Phase65DecimalEulerEffective.lean: OK
edb2eddf75ab579f4ec29a26010c030ef28064fcd6562c0a6053bb34966c148e  NormalityChecker/Phase65DecimalEulerEffective.lean
  809 40285 NormalityChecker/Phase65DecimalEulerEffective.lean
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
$ lake build NormalityChecker.Phase65DecimalEulerEffective
ℹ [7626/7637] Replayed NormalityChecker.ClassicalDigitObstructions
info: NormalityChecker/ClassicalDigitObstructions.lean:1948:4: Try this:
  [apply] ring_nf
  
  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.
    
  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
info: NormalityChecker/ClassicalDigitObstructions.lean:1955:4: Try this:
  [apply] ring_nf
  
  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.
    
  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
info: NormalityChecker/ClassicalDigitObstructions.lean:2137:2: Try this:
  [apply] ring_nf
  
  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.
    
  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
✔ [7636/7637] Built NormalityChecker.Phase65DecimalEulerEffective (6.8s)
Build completed successfully (7637 jobs).
elapsed=8.46 s exit=0
$ lake env leanchecker NormalityChecker.Phase65DecimalEulerEffective
elapsed=6.21 s exit=0
```

## Hail axiom audit and exact signatures

The compiled declaration inventory used Lean's constant map, selecting theorem declarations owned by the Phase 65 module and excluding private and internal names. It returned the 34 source declarations and seven generated equations listed above. The 41 `#print axioms` results reported the full standard set for 34 declarations, `propext` and `Quot.sound` for two, `propext` alone for one, and no axioms for four.

### Input to `lake env lean --stdin`

```lean
import NormalityChecker.Phase65DecimalEulerEffective
#check NormalityChecker.Phase65DecimalEulerEffective.convex_profile_le_max
#print axioms NormalityChecker.Phase65DecimalEulerEffective.convex_profile_le_max
#check NormalityChecker.Phase65DecimalEulerEffective.pade_lattice_half_integer_sharp
#print axioms NormalityChecker.Phase65DecimalEulerEffective.pade_lattice_half_integer_sharp
#check NormalityChecker.Phase65DecimalEulerEffective.padeDenominator_succ_le_pow
#print axioms NormalityChecker.Phase65DecimalEulerEffective.padeDenominator_succ_le_pow
#check NormalityChecker.Phase65DecimalEulerEffective.decimal_growth_explicit
#print axioms NormalityChecker.Phase65DecimalEulerEffective.decimal_growth_explicit
#check NormalityChecker.Phase65DecimalEulerEffective.decimal_tail_size_4028
#print axioms NormalityChecker.Phase65DecimalEulerEffective.decimal_tail_size_4028
#check NormalityChecker.Phase65DecimalEulerEffective.decimal_tail_size_4602
#print axioms NormalityChecker.Phase65DecimalEulerEffective.decimal_tail_size_4602
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_floor_418_fifths_of_4602
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_floor_418_fifths_of_4602
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_floor_418_fifths
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_floor_418_fifths
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_window_tail_4028
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_window_tail_4028
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_window_tail_50005
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_window_tail_50005
#check NormalityChecker.Phase65DecimalEulerEffective.taylorNum_div_factorial
#print axioms NormalityChecker.Phase65DecimalEulerEffective.taylorNum_div_factorial
#check NormalityChecker.Phase65DecimalEulerEffective.exp_one_taylor_enclosure
#print axioms NormalityChecker.Phase65DecimalEulerEffective.exp_one_taylor_enclosure
#check NormalityChecker.Phase65DecimalEulerEffective.affineComp_fst
#print axioms NormalityChecker.Phase65DecimalEulerEffective.affineComp_fst
#check NormalityChecker.Phase65DecimalEulerEffective.affineComp_fst_add_snd
#print axioms NormalityChecker.Phase65DecimalEulerEffective.affineComp_fst_add_snd
#check NormalityChecker.Phase65DecimalEulerEffective.digitCert_sound
#print axioms NormalityChecker.Phase65DecimalEulerEffective.digitCert_sound
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_1
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_1
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_3
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_3
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_5
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_5
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_9
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_9
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_17
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_17
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_33
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_33
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_65
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_65
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_128
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_128
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_255
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_255
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_509
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_509
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_1017
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_1017
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_2033
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_2033
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_4065
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_4065
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_window_finite
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_window_finite
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_all_n
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_all_n
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_at_two
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_at_two
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_count
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_count
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_count_at_three
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_count_at_three
#check NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_count_at_four
#print axioms NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_count_at_four
#check NormalityChecker.ConvergenceDynamics.intPrefix.eq_1
#print axioms NormalityChecker.ConvergenceDynamics.intPrefix.eq_1
#check NormalityChecker.Phase65DecimalEulerEffective.affineComp.eq_1
#print axioms NormalityChecker.Phase65DecimalEulerEffective.affineComp.eq_1
#check NormalityChecker.Phase65DecimalEulerEffective.affineComp.eq_2
#print axioms NormalityChecker.Phase65DecimalEulerEffective.affineComp.eq_2
#check NormalityChecker.Phase65DecimalEulerEffective.digitCert.eq_1
#print axioms NormalityChecker.Phase65DecimalEulerEffective.digitCert.eq_1
#check NormalityChecker.Phase65DecimalEulerEffective.latticeProfile.eq_1
#print axioms NormalityChecker.Phase65DecimalEulerEffective.latticeProfile.eq_1
#check NormalityChecker.Phase65DecimalEulerEffective.taylorNum.eq_1
#print axioms NormalityChecker.Phase65DecimalEulerEffective.taylorNum.eq_1
#check NormalityChecker.Phase65DecimalEulerEffective.taylorNum.eq_2
#print axioms NormalityChecker.Phase65DecimalEulerEffective.taylorNum.eq_2
```

### Output and post-audit source check

```text
$ lake env lean --stdin
NormalityChecker.Phase65DecimalEulerEffective.convex_profile_le_max {α β γ l x u : ℝ} (hα : 0 ≤ α) (hl : 0 < l)
  (hlx : l ≤ x) (hxu : x ≤ u) : α / x + β + γ * x ≤ max (α / l + β + γ * l) (α / u + β + γ * u)
'NormalityChecker.Phase65DecimalEulerEffective.convex_profile_le_max' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.pade_lattice_half_integer_sharp {q J : ℕ} {p : ℤ} {U : ℝ} (hU : 1 ≤ U)
  (hq₀ : 7 ≤ q) (hJ : 1 ≤ J) (hj₀ : NormalityChecker.GlobalArithmeticBounds.padeDenominator (J + 1) ≤ q)
  (hnz :
    ∀ i ≥ J,
      ↑(NormalityChecker.ClassicalDigitObstructions.padeNumerator i) * ↑q -
          ↑(NormalityChecker.GlobalArithmeticBounds.padeDenominator i) * p ≠
        0)
  (hsmall : ↑q * |↑q * Real.exp 1 - ↑p| ≤ U) :
  ∃ k a b,
    J ≤ k ∧
      a ≠ 0 ∧
        b ≠ 0 ∧
          a % 2 = b % 2 ∧
            ↑(NormalityChecker.GlobalArithmeticBounds.padeDenominator (k + 1)) / 4 ≤ ↑q ∧
              ↑q ≤ 4 * U * ↑(NormalityChecker.GlobalArithmeticBounds.padeDenominator (k + 1)) ∧
                2 * ↑q =
                    a * ↑(NormalityChecker.GlobalArithmeticBounds.padeDenominator (k + 1)) +
                      b * ↑(NormalityChecker.GlobalArithmeticBounds.padeDenominator k) ∧
                  |↑q * (↑q * Real.exp 1 - ↑p) - (-1) ^ k * ↑a * ↑b / 2| <
                    max (NormalityChecker.Phase65DecimalEulerEffective.latticeProfile U k (1 / 4))
                      (NormalityChecker.Phase65DecimalEulerEffective.latticeProfile U k (4 * U))
'NormalityChecker.Phase65DecimalEulerEffective.pade_lattice_half_integer_sharp' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.padeDenominator_succ_le_pow (k : ℕ) :
  NormalityChecker.GlobalArithmeticBounds.padeDenominator (k + 1) ≤ (4 * k + 3) ^ (k + 1)
'NormalityChecker.Phase65DecimalEulerEffective.padeDenominator_succ_le_pow' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.decimal_growth_explicit {n i : ℕ} (hn : 64 ≤ n) (hi : 0 < i)
  (hD : NormalityChecker.GlobalArithmeticBounds.padeDenominator i ≤ 4 * (9 * 10 ^ n)) :
  129 * (4 * i + 3) < 2 ^ n ∧ 8 * i ^ 2 < 2 ^ (n - 8)
'NormalityChecker.Phase65DecimalEulerEffective.decimal_growth_explicit' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.decimal_tail_size_4028 {n : ℕ} (hn : 4028 ≤ n) :
  NormalityChecker.GlobalArithmeticBounds.padeDenominator 1105 ≤ 9 * 10 ^ n
'NormalityChecker.Phase65DecimalEulerEffective.decimal_tail_size_4028' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.decimal_tail_size_4602 {n : ℕ} (hn : 4602 ≤ n) :
  NormalityChecker.GlobalArithmeticBounds.padeDenominator 1245 ≤ 9 * 10 ^ n
'NormalityChecker.Phase65DecimalEulerEffective.decimal_tail_size_4602' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_floor_418_fifths_of_4602 {n : ℕ} (hn : 4602 ≤ n) :
  418 / 5 < 9 * 10 ^ n * NormalityChecker.SimpleNormalityKernel.distInt (9 * 10 ^ n * Real.exp 1)
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_floor_418_fifths_of_4602' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_floor_418_fifths {n : ℕ} (hn : 50005 ≤ n) :
  418 / 5 < 9 * 10 ^ n * NormalityChecker.SimpleNormalityKernel.distInt (9 * 10 ^ n * Real.exp 1)
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_floor_418_fifths' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_window_tail_4028 {n : ℕ} (hn : 4028 ≤ n) :
  ∃ j,
    n ≤ j ∧
      j + 1 < 2 * n ∧
        NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) j ≠
          NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) (j + 1)
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_window_tail_4028' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_window_tail_50005 {n : ℕ} (hn : 50005 ≤ n) :
  ∃ j,
    n ≤ j ∧
      j + 1 < 2 * n ∧
        NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) j ≠
          NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) (j + 1)
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_window_tail_50005' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.taylorNum_div_factorial (M : ℕ) :
  ↑(NormalityChecker.Phase65DecimalEulerEffective.taylorNum M) / ↑M.factorial =
    ∑ i ∈ Finset.range (M + 1), 1 / ↑i.factorial
'NormalityChecker.Phase65DecimalEulerEffective.taylorNum_div_factorial' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.exp_one_taylor_enclosure {M : ℕ} (hM : 1 ≤ M) :
  ↑(NormalityChecker.Phase65DecimalEulerEffective.taylorNum M) / ↑M.factorial < Real.exp 1 ∧
    Real.exp 1 < (↑(NormalityChecker.Phase65DecimalEulerEffective.taylorNum M) + 1) / ↑M.factorial
'NormalityChecker.Phase65DecimalEulerEffective.exp_one_taylor_enclosure' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.affineComp_fst {fuel M : ℕ} (h : M ≤ 2 ^ fuel) :
  (NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).1 = M.factorial
'NormalityChecker.Phase65DecimalEulerEffective.affineComp_fst' depends on axioms: [propext, Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.affineComp_fst_add_snd {fuel M : ℕ} (h : M ≤ 2 ^ fuel) :
  (NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).1 +
      (NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).2 =
    NormalityChecker.Phase65DecimalEulerEffective.taylorNum M
'NormalityChecker.Phase65DecimalEulerEffective.affineComp_fst_add_snd' depends on axioms: [propext, Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.digitCert_sound {fuel M P d₁ d₂ : ℕ} (hM : 1 ≤ M) (hf : M ≤ 2 ^ fuel)
  (hP : 2 ≤ P) (h : NormalityChecker.Phase65DecimalEulerEffective.digitCert fuel M P d₁ d₂ = true) :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) (P - 2) = d₁ ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) (P - 1) = d₂
'NormalityChecker.Phase65DecimalEulerEffective.digitCert_sound' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_1 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 0 = 7 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 1 = 1
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_3 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 2 = 8 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 3 = 2
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_3' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_5 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 4 = 8 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 5 = 1
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_5' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_9 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 8 = 8 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 9 = 4
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_9' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_17 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 16 = 3 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 17 = 5
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_17' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_33 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 32 = 2 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 33 = 4
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_33' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_65 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 64 = 2 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 65 = 4
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_65' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_128 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 127 = 9 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 128 = 6
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_128' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_255 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 254 = 4 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 255 = 8
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_255' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_509 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 508 = 1 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 509 = 5
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_509' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_1017 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 1016 = 4 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 1017 = 3
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_1017' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_2033 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 2032 = 7 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 2033 = 8
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_2033' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_4065 :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 4064 = 2 ∧
    NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) 4065 = 3
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_digit_pair_4065' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_window_finite {n : ℕ} (h2 : 2 ≤ n) (hn : n < 4065) :
  ∃ j,
    n ≤ j ∧
      j + 1 < 2 * n ∧
        NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) j ≠
          NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) (j + 1)
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_window_finite' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_all_n {n : ℕ} (hn : 2 ≤ n) :
  ∃ j,
    n ≤ j ∧
      j + 1 < 2 * n ∧
        NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) j ≠
          NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) (j + 1)
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_all_n' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_at_two :
  ∃ j,
    2 ≤ j ∧
      j + 1 < 2 * 2 ∧
        NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) j ≠
          NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) (j + 1)
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_at_two' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_count {N : ℕ} (hN : 3 ≤ N) :
  2 + Nat.log 2 (N - 2) ≤
    {j ∈ Finset.range (N - 1) |
        NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) j ≠
          NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) (j + 1)}.card
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_count' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_count_at_three :
  {j ∈ Finset.range 2 |
        NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) j ≠
          NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) (j + 1)}.card =
    2
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_count_at_three' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_count_at_four :
  {j ∈ Finset.range 3 |
        NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) j ≠
          NormalityChecker.SimpleNormalityKernel.wordAt 10 1 (Real.exp 1) (j + 1)}.card =
    3
'NormalityChecker.Phase65DecimalEulerEffective.euler_decimal_change_count_at_four' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.ConvergenceDynamics.intPrefix.eq_1 (b : ℕ) (x : ℝ) (n : ℕ) :
  NormalityChecker.ConvergenceDynamics.intPrefix b x n = ⌊↑b ^ n * x⌋
'NormalityChecker.ConvergenceDynamics.intPrefix.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.affineComp.eq_1 (x✝ x✝¹ : ℕ) :
  NormalityChecker.Phase65DecimalEulerEffective.affineComp 0 x✝ x✝¹ = if x✝¹ = 0 then (1, 0) else (x✝, 1)
'NormalityChecker.Phase65DecimalEulerEffective.affineComp.eq_1' does not depend on any axioms
NormalityChecker.Phase65DecimalEulerEffective.affineComp.eq_2 (x✝ x✝¹ fuel : ℕ) :
  NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel.succ x✝ x✝¹ =
    if x✝¹ ≤ 1 then if x✝¹ = 0 then (1, 0) else (x✝, 1)
    else
      have x := NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel x✝ (x✝¹ / 2);
      have y := NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel (x✝ + x✝¹ / 2) (x✝¹ - x✝¹ / 2);
      (y.1 * x.1, y.1 * x.2 + y.2)
'NormalityChecker.Phase65DecimalEulerEffective.affineComp.eq_2' does not depend on any axioms
NormalityChecker.Phase65DecimalEulerEffective.digitCert.eq_1 (fuel M P d₁ d₂ : ℕ) :
  NormalityChecker.Phase65DecimalEulerEffective.digitCert fuel M P d₁ d₂ =
    (((NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).1 +
                (NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).2) *
              10 ^ P /
            (NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).1 ==
          ((NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).1 +
                  (NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).2 +
                1) *
              10 ^ P /
            (NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).1 &&
        ((NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).1 +
                    (NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).2) *
                  10 ^ P /
                (NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).1 /
              10 %
            10 ==
          d₁ &&
      ((NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).1 +
                (NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).2) *
              10 ^ P /
            (NormalityChecker.Phase65DecimalEulerEffective.affineComp fuel 1 M).1 %
          10 ==
        d₂)
'NormalityChecker.Phase65DecimalEulerEffective.digitCert.eq_1' depends on axioms: [propext]
NormalityChecker.Phase65DecimalEulerEffective.latticeProfile.eq_1 (U : ℝ) (k : ℕ) (r : ℝ) :
  NormalityChecker.Phase65DecimalEulerEffective.latticeProfile U k r =
    U ^ 2 / (2 * (4 * ↑k + 2) * r ^ 2) + 2 * U / ((4 * ↑k + 2) * (4 * ↑k + 6)) +
      (2 / ((4 * ↑k + 2) * (4 * ↑k + 6) ^ 2) + 2 / (4 * ↑k + 6)) * r ^ 2
'NormalityChecker.Phase65DecimalEulerEffective.latticeProfile.eq_1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65DecimalEulerEffective.taylorNum.eq_1 :
  NormalityChecker.Phase65DecimalEulerEffective.taylorNum 0 = 1
'NormalityChecker.Phase65DecimalEulerEffective.taylorNum.eq_1' does not depend on any axioms
NormalityChecker.Phase65DecimalEulerEffective.taylorNum.eq_2 (M : ℕ) :
  NormalityChecker.Phase65DecimalEulerEffective.taylorNum M.succ =
    (M + 1) * NormalityChecker.Phase65DecimalEulerEffective.taylorNum M + 1
'NormalityChecker.Phase65DecimalEulerEffective.taylorNum.eq_2' does not depend on any axioms
elapsed=2.69 s exit=0
$ sha256sum NormalityChecker/Phase65DecimalEulerEffective.lean
edb2eddf75ab579f4ec29a26010c030ef28064fcd6562c0a6053bb34966c148e  NormalityChecker/Phase65DecimalEulerEffective.lean
$ wc -cl NormalityChecker/Phase65DecimalEulerEffective.lean
  809 40285 NormalityChecker/Phase65DecimalEulerEffective.lean
CR bytes: 0
```
