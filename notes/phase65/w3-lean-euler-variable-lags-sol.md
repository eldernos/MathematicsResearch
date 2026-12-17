# Phase 65 · W3 Lean Euler variable lags

**Kernel-verified.** The module proves the GF-469 linear dyadic bounds, both Appendix B1 general-denominator floors, and the Appendix B2 word-match bridge and uniform variable-lag exclusions. The signed reduction proves the decimal floor for every *n* ≥ 449. Hail built the module, replayed it with standalone `leanchecker`, and audited all 25 public source theorems, four public definitions, and three generated public equations. [Lean module](../../NormalityChecker/Phase65EulerVariableLags.lean)

**Finite certificate.** The decimal range 2 ≤ *n* ≤ 448 and the literal repetition scan through *j* = 65,536 are covered by the Wave II exact verifier and its replay receipt. The kernel-verified nine radix tails use their stated size and dyadic hypotheses. Each of the nine concrete denominator comparisons is computed in Lean with `decide +kernel`. [Wave II proof and replay](w2-ex-e1e2-astra.md#8-evidence-and-replay)

**Paper proof.** The sharper odd-prime start tests, decimal residue restrictions and sparse-exception analysis from Wave II remain paper deductions supported by their documented finite checks. In particular, decimal *c* = 1 is outside the generic chord comparison because 10 exceeds 17/2. [Wave II decimal scope](w2-ex-e1e2-astra.md#4-the-extra-decimal-row-and-its-sparse-exceptions)

**Open.** The findings concern repeated words and restricted denominators. Euler's number retains its existing benchmark status in BC-16, including open normality and digit frequencies. Cross-model review is internal review and is not independent human peer review. [BC-16](../../docs/benchmarks/classical-constants.toml#L397) · [Wave I blueprint audit](r1-e2-euler-lags-review-neon.md#5-wave-iii-lean-4-blueprint-audit-5) · [Wave II blueprint audit](r2-ex-e1e2-review-neon.md#3-wave-iii-lean-4-blueprint-audit-7)

## Statements and scope

Let *Q*ₖ denote the Padé denominator at index *k*, and write *C*(*q*) = *q*‖*qe*‖, with ‖·‖ the distance to the nearest integer. For a radix difference *q* = *b*ʲ − *b*ⁱ, the index input *H* bounds every positive *k* with *Q*ₖ < 4*b*ʲ. The concrete bound *H* = *bj* + 3 works for every base considered here.

| Public declaration | Scope |
|---|---|
| `cap`, `indexBound`, `cost`, `chord` | The cutoff constants 16 and 32, the denominator index hypothesis, the cost *C*(*q*), and the larger sharp lattice-profile endpoint. |
| `evenDen_linear`, `adjacent_power_two_linear` | The 2-part of the Euler even denominator is at most 8(*t* + 2). Any power of two dividing a signed adjacent Padé sum is at most 16(*t* + 2). |
| `coincidence_sq`, `linear_cut_coincidence_sq` | The Padé coincidence inequality retains both factors of 2ᵛ. The cutoff implies 2²ᵛ > (*B*/2)(4*H* + 3). |
| `coordinates_linear` | Under the dyadic cutoff, a nonzero coordinate pair has product magnitude at least *B*, with *B* = 9 or *B* = 17 and the stated divisibility by 3. |
| `euler_general_floor`, `euler_general_floor_linear` | The original finite floor has error 64·129²/(*J* + 1). The linear cutoff gives a strict floor with error 16*B*²/(*J* + 1). |
| `euler_general_chord`, `euler_signed_floor` | The target cost is excluded by the endpoint-profile comparison or by a signed comparison at the last Padé index, respectively. |
| `wordAt_dist`, `euler_variable_lag_of_floor`, `euler_variable_lag` | Equal length-*L* words give *b*ᴸ‖*qx*‖ < 1. For *x* = *e* this turns a cost floor of *b*ᶜ into exclusion at length *j* − *c*, including the explicit chord conditions. |
| `euler_variable_lag_eventually`, `radix_index_bound`, `euler_even_base_variable_lag_eventually` | A uniform eventual theorem for *b*ᶜ < *B*/2 with the integer-power cutoff. In every even base, take *c* = 0 and any *w* ≥ 1 with 2ʷ dividing *b*, including the exact 2-adic valuation. The start test is 2ⁱʷ > 16(*bj* + 4). |
| `euler_decimal_floor_418_fifths_of_449` | The signed decimal theorem gives *C*(9·10ⁿ) > 418/5 for *n* ≥ 449. It uses *Q*₁₈₅ ≤ 36·10⁴⁴⁹ and reuses the Phase 64 modular and Jacobi checks from Padé index 185 onward. |

The nine explicit chord tails all assume *i* < *j* and the index bound on *H*. Each excludes equality of the two words of length *j* − *c*.

| Declaration | Base | *c* | *J* | Minimum *j* in theorem | Start test |
|---|---:|---:|---:|---:|---|
| `euler_variable_lag_base2_c0` | 2 | 0 | 4 | 16 | 2ⁱ > 16(*H* + 1) |
| `euler_variable_lag_base2_c1` | 2 | 1 | 12 | 57 | 2ⁱ > 16(*H* + 1) |
| `euler_variable_lag_base2_c2` | 2 | 2 | 255 | 2192 | 2ⁱ > 16(*H* + 1) |
| `euler_variable_lag_base2_c3` | 2 | 3 | 1023 | 10812 | 2ⁱ > 32(*H* + 1) and even *j* − *i* |
| `euler_variable_lag_base4_c0` | 4 | 0 | 4 | 8 | 4ⁱ > 32(*H* + 1) |
| `euler_variable_lag_base4_c1` | 4 | 1 | 27 | 76 | 4ⁱ > 32(*H* + 1) |
| `euler_variable_lag_base6_c0` | 6 | 0 | 4 | 6 | 2ⁱ > 32(*H* + 1) |
| `euler_variable_lag_base6_c1` | 6 | 1 | 114 | 330 | 2ⁱ > 32(*H* + 1) |
| `euler_variable_lag_base10_c0` | 10 | 0 | 4 | 5 | 2ⁱ > 32(*H* + 1) |

## Source and Hail environment

The source is on `research/phase-65-classical-repetitions` at base `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. The Windows source and Hail copy have the same SHA-256, 54,341 bytes and 1,100 LF bytes. Both use UTF-8 with zero CR bytes and no BOM. This receipt uses the same encoding and line endings. The Hail source and compiled module are available in `~/phase38-full-gate` for the read-only audit.

| Object | SHA-256 |
|---|---|
| Lean source | `09a7a08203dcc7635ea6929268a3cb460a4f69d9ee2880369eb8e06c1ad5d22f` |
| Hail `.olean` | `4b6e404c88836048e300226cad339b5b34d389d8ff4712bdb5c47fe539187d83` |

The source scan found zero occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by` and `partial`. Hail's tracked tree verified clean before and after the run. The three prior Phase 65 modules were checked against their pre-build source and `.olean` hashes and timestamps.

### Target build and kernel replay

Commands ran by SSH with LF Bash input. Both exited successfully with zero warnings and zero errors. The three `info` messages are Lake's replay from the existing `ClassicalDigitObstructions` dependency.

~~~bash
set -euo pipefail
cd ~/phase38-full-gate
export PATH="$HOME/.elan/bin:$PATH"
export LC_ALL=C.UTF-8
lake build NormalityChecker.Phase65EulerVariableLags
lake env leanchecker NormalityChecker.Phase65EulerVariableLags
~~~

~~~text
Hail gate tracked tree clean at 250deacac3e2a771e6ea40e00ef4a8fb92737f57
09a7a08203dcc7635ea6929268a3cb460a4f69d9ee2880369eb8e06c1ad5d22f  NormalityChecker/Phase65EulerVariableLags.lean
 1100 54341 NormalityChecker/Phase65EulerVariableLags.lean
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
$ lake build NormalityChecker.Phase65EulerVariableLags
ℹ [7626/7639] Replayed NormalityChecker.ClassicalDigitObstructions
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
✔ [7638/7639] Built NormalityChecker.Phase65EulerVariableLags (11s)
Build completed successfully (7639 jobs).
elapsed=13.34 s exit=0
$ lake env leanchecker NormalityChecker.Phase65EulerVariableLags
elapsed=7.31 s exit=0
4b6e404c88836048e300226cad339b5b34d389d8ff4712bdb5c47fe539187d83  .lake/build/lib/lean/NormalityChecker/Phase65EulerVariableLags.olean
NormalityChecker/Phase65DecimalEulerEffective.lean 40285 2026-12-13 06:27:24.564426770 -0600
edb2eddf75ab579f4ec29a26010c030ef28064fcd6562c0a6053bb34966c148e  NormalityChecker/Phase65DecimalEulerEffective.lean
.lake/build/lib/lean/NormalityChecker/Phase65DecimalEulerEffective.olean 96304 2026-12-13 06:27:32.662620538 -0600
6fe8acb3569f567bcdb4c8d40d39d9999bb94c2e2c0a8ef4333734eeac2621d3  .lake/build/lib/lean/NormalityChecker/Phase65DecimalEulerEffective.olean
NormalityChecker/Phase65HigherDegreeCarry.lean 62682 2026-12-13 07:01:58.224652492 -0600
a4486ebd571514b329e9b02ea0466761b437fd3ae7a6b73ed1e9a44bf4d1f2f0  NormalityChecker/Phase65HigherDegreeCarry.lean
.lake/build/lib/lean/NormalityChecker/Phase65HigherDegreeCarry.olean 115000 2026-12-13 07:02:04.729804821 -0600
299ddfa7b7640c1f9557117337833d4afe7e74b4072e13fdb5cf96bdf4728a68  .lake/build/lib/lean/NormalityChecker/Phase65HigherDegreeCarry.olean
NormalityChecker/Phase65SharpParity.lean 94261 2026-12-13 07:38:58.126457092 -0600
0537fe3bdfc3d0486ddeb8df1ad27c32d10bea729998816f44ecf3acabeaac5f  NormalityChecker/Phase65SharpParity.lean
.lake/build/lib/lean/NormalityChecker/Phase65SharpParity.olean 111952 2026-12-13 07:39:14.724853782 -0600
2f4a8ad912539704c668721585e9ae59c5c07d27c1bde5e57811e065fed9f696  .lake/build/lib/lean/NormalityChecker/Phase65SharpParity.olean
Tracked tree still clean; all three sibling sources and oleans match their pre-build hashes and timestamps.
~~~

### Exhaustive signatures and axiom audit

The inventory selected public theorem, definition and opaque declarations owned by this module in Lean's compiled environment. This includes `cap.eq_1`, `chord.eq_1` and `cost.eq_1`. The scan checked that the compiled inventory includes each public declaration in the source. A second Lean run issued both `#check` and `#print axioms` for each inventory name. All 32 entries use only subsets of `{propext, Classical.choice, Quot.sound}`. Three entries are axiom-free.

The following was the inventory input. The second run imported the same module and emitted the two commands for each name in sorted order.

~~~lean
import Lean
import NormalityChecker.Phase65EulerVariableLags

open Lean Elab Command
run_cmd do
  let env ← getEnv
  let some idx := env.getModuleIdx? `NormalityChecker.Phase65EulerVariableLags
    | throwError "module index missing"
  for (name, info) in env.constants.toList do
    if (env.getModuleIdxFor? name != some idx) || isPrivateName name || name.isInternal then
      continue
    match info with
    | .thmInfo _ | .defnInfo _ | .opaqueInfo _ => liftIO <| IO.println name
    | _ => pure ()
~~~

~~~bash
while IFS= read -r name; do
  printf '#check %s\n#print axioms %s\n' "$name" "$name"
done < "$receipt/names"
~~~

The transcript contains the exact signatures, including the public definitions, with casts and hypotheses as printed by Lean.

~~~text
$ lake env lean --stdin (compiled declaration inventory)
elapsed=3.51 s exit=0
NormalityChecker.Phase65EulerVariableLags.adjacent_power_two_linear
NormalityChecker.Phase65EulerVariableLags.cap
NormalityChecker.Phase65EulerVariableLags.cap.eq_1
NormalityChecker.Phase65EulerVariableLags.chord
NormalityChecker.Phase65EulerVariableLags.chord.eq_1
NormalityChecker.Phase65EulerVariableLags.coincidence_sq
NormalityChecker.Phase65EulerVariableLags.coordinates_linear
NormalityChecker.Phase65EulerVariableLags.cost
NormalityChecker.Phase65EulerVariableLags.cost.eq_1
NormalityChecker.Phase65EulerVariableLags.euler_decimal_floor_418_fifths_of_449
NormalityChecker.Phase65EulerVariableLags.euler_even_base_variable_lag_eventually
NormalityChecker.Phase65EulerVariableLags.euler_general_chord
NormalityChecker.Phase65EulerVariableLags.euler_general_floor
NormalityChecker.Phase65EulerVariableLags.euler_general_floor_linear
NormalityChecker.Phase65EulerVariableLags.euler_signed_floor
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base10_c0
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base2_c0
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base2_c1
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base2_c2
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base2_c3
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base4_c0
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base4_c1
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base6_c0
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base6_c1
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_eventually
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_of_floor
NormalityChecker.Phase65EulerVariableLags.evenDen_linear
NormalityChecker.Phase65EulerVariableLags.indexBound
NormalityChecker.Phase65EulerVariableLags.linear_cut_coincidence_sq
NormalityChecker.Phase65EulerVariableLags.radix_index_bound
NormalityChecker.Phase65EulerVariableLags.wordAt_dist
$ lake env lean --stdin (signature and axiom audit)
NormalityChecker.Phase65EulerVariableLags.adjacent_power_two_linear {j r : ℕ} (hj : 0 < j) (sgn : Bool)
  (hdiv :
    2 ^ r ∣
      ↑(NormalityChecker.GlobalArithmeticBounds.padeDenominator (j + 1)) +
        (if sgn = true then 1 else -1) * ↑(NormalityChecker.GlobalArithmeticBounds.padeDenominator j)) :
  2 ^ r ≤ 16 * (j + 2)
'NormalityChecker.Phase65EulerVariableLags.adjacent_power_two_linear' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.cap (B : ℕ) : ℕ
'NormalityChecker.Phase65EulerVariableLags.cap' does not depend on any axioms
NormalityChecker.Phase65EulerVariableLags.cap.eq_1 (B : ℕ) :
  NormalityChecker.Phase65EulerVariableLags.cap B = if B = 9 then 16 else 32
'NormalityChecker.Phase65EulerVariableLags.cap.eq_1' does not depend on any axioms
NormalityChecker.Phase65EulerVariableLags.chord (U : ℝ) (J : ℕ) : ℝ
'NormalityChecker.Phase65EulerVariableLags.chord' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65EulerVariableLags.chord.eq_1 (U : ℝ) (J : ℕ) :
  NormalityChecker.Phase65EulerVariableLags.chord U J =
    max (NormalityChecker.Phase65DecimalEulerEffective.latticeProfile U J (1 / 4))
      (NormalityChecker.Phase65DecimalEulerEffective.latticeProfile U J (4 * U))
'NormalityChecker.Phase65EulerVariableLags.chord.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65EulerVariableLags.coincidence_sq {q v t : ℕ} {p : ℤ} (hq : 0 < q) (ht : 0 < t) (hd : 2 ^ v ∣ q)
  (he :
    ↑(NormalityChecker.ClassicalDigitObstructions.padeNumerator t) * ↑q -
        ↑(NormalityChecker.GlobalArithmeticBounds.padeDenominator t) * p =
      0) :
  NormalityChecker.GlobalArithmeticBounds.padeDenominator t ≤ q ∧
    2 ^ (2 * v) ≤ (4 * ↑t + 3) * (↑q * |↑q * Real.exp 1 - ↑p|)
'NormalityChecker.Phase65EulerVariableLags.coincidence_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65EulerVariableLags.coordinates_linear {B k q v : ℕ} {a h : ℤ} (hB : B = 9 ∨ B = 17)
  (h3 : B = 17 → 3 ∣ q) (hk : 5 ≤ k) (hq : 0 < q) (hd : 2 ^ v ∣ q)
  (hg : NormalityChecker.Phase65EulerVariableLags.cap B * (k + 1) < 2 ^ v) (ha : a ≠ 0) (hh : h ≠ 0)
  (he :
    a * ↑(NormalityChecker.GlobalArithmeticBounds.padeDenominator k) +
        h * ↑(NormalityChecker.GlobalArithmeticBounds.padeDenominator (k - 1)) =
      2 * ↑q) :
  ↑B ≤ |a * h|
'NormalityChecker.Phase65EulerVariableLags.coordinates_linear' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.cost (q : ℕ) : ℝ
'NormalityChecker.Phase65EulerVariableLags.cost' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65EulerVariableLags.cost.eq_1 (q : ℕ) :
  NormalityChecker.Phase65EulerVariableLags.cost q =
    ↑q * NormalityChecker.SimpleNormalityKernel.distInt (↑q * Real.exp 1)
'NormalityChecker.Phase65EulerVariableLags.cost.eq_1' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_decimal_floor_418_fifths_of_449 {n : ℕ} (hn : 449 ≤ n) :
  418 / 5 < NormalityChecker.Phase65EulerVariableLags.cost (9 * 10 ^ n)
'NormalityChecker.Phase65EulerVariableLags.euler_decimal_floor_418_fifths_of_449' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_even_base_variable_lag_eventually {b w : ℕ} (hb : 2 ≤ b)
  (hw : 2 ^ w ∣ b) :
  ∃ N,
    ∀ j ≥ N,
      ∀ i < j,
        16 * (b * j + 4) < 2 ^ (i * w) →
          NormalityChecker.SimpleNormalityKernel.wordAt b j (Real.exp 1) i ≠
            NormalityChecker.SimpleNormalityKernel.wordAt b j (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_even_base_variable_lag_eventually' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_general_chord {B q H v J : ℕ} {U : ℝ} (hB : B = 9 ∨ B = 17)
  (h3 : B = 17 → 3 ∣ q) (hq : 7 ≤ q) (hH : NormalityChecker.Phase65EulerVariableLags.indexBound q H) (hd : 2 ^ v ∣ q)
  (hg : NormalityChecker.Phase65EulerVariableLags.cap B * (H + 1) < 2 ^ v) (hJ : 4 ≤ J)
  (hD : NormalityChecker.GlobalArithmeticBounds.padeDenominator (J + 1) ≤ q) (hu : 1 ≤ U)
  (hgap : NormalityChecker.Phase65EulerVariableLags.chord U J ≤ ↑B / 2 - U) :
  U < NormalityChecker.Phase65EulerVariableLags.cost q
'NormalityChecker.Phase65EulerVariableLags.euler_general_chord' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_general_floor {B q H v J : ℕ} (hB : B = 9 ∨ B = 17)
  (h3 : B = 17 → 3 ∣ q) (hq : 7 ≤ q) (hH : 4 * q ≤ 2 ^ (H - 1)) (hd : 2 ^ v ∣ q) (hv : 8 ≤ v)
  (hn : 129 * (4 * H + 3) < 2 ^ v) (hs : 8 * H ^ 2 < 2 ^ (v - 8)) (hJ : 260 ≤ J)
  (hD : NormalityChecker.GlobalArithmeticBounds.padeDenominator (J + 1) ≤ q) :
  ↑B / 2 - 64 * 129 ^ 2 / (↑J + 1) ≤ NormalityChecker.Phase65EulerVariableLags.cost q
'NormalityChecker.Phase65EulerVariableLags.euler_general_floor' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_general_floor_linear {B q H v J : ℕ} (hB : B = 9 ∨ B = 17)
  (h3 : B = 17 → 3 ∣ q) (hq : 7 ≤ q) (hH : NormalityChecker.Phase65EulerVariableLags.indexBound q H) (hd : 2 ^ v ∣ q)
  (hg : NormalityChecker.Phase65EulerVariableLags.cap B * (H + 1) < 2 ^ v) (hJ : 4 ≤ J)
  (hD : NormalityChecker.GlobalArithmeticBounds.padeDenominator (J + 1) ≤ q) :
  ↑B / 2 - 16 * ↑B ^ 2 / (↑J + 1) < NormalityChecker.Phase65EulerVariableLags.cost q
'NormalityChecker.Phase65EulerVariableLags.euler_general_floor_linear' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_signed_floor {B q k v : ℕ} {U : ℝ} (hB : B = 9 ∨ B = 17)
  (h3 : B = 17 → 3 ∣ q) (hq : 0 < q) (hk : 5 ≤ k)
  (hlo : NormalityChecker.GlobalArithmeticBounds.padeDenominator k ≤ 4 * q)
  (hhi : 4 * q < NormalityChecker.GlobalArithmeticBounds.padeDenominator (k + 1)) (hd : 2 ^ v ∣ q)
  (hg : NormalityChecker.Phase65EulerVariableLags.cap B * (k + 1) < 2 ^ v) (hu : 1 ≤ U)
  (hgap : ↑B ^ 2 ≤ (4 * ↑k - 2) * (↑B - 2 * U)) : U < NormalityChecker.Phase65EulerVariableLags.cost q
'NormalityChecker.Phase65EulerVariableLags.euler_signed_floor' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag {b i j c B H w J : ℕ} (hb : 2 ≤ b) (hij : i < j)
  (hc : c < j) (hw : 2 ^ w ∣ b) (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ b ^ j - b ^ i)
  (hH : ∀ (k : ℕ), 0 < k → NormalityChecker.GlobalArithmeticBounds.padeDenominator k < 4 * b ^ j → k ≤ H)
  (hg : NormalityChecker.Phase65EulerVariableLags.cap B * (H + 1) < 2 ^ (i * w)) (hJ : 4 ≤ J)
  (hD : NormalityChecker.GlobalArithmeticBounds.padeDenominator (J + 1) ≤ (b - 1) * b ^ (j - 1))
  (hgap : NormalityChecker.Phase65EulerVariableLags.chord (↑b ^ c) J ≤ ↑B / 2 - ↑b ^ c) :
  NormalityChecker.SimpleNormalityKernel.wordAt b (j - c) (Real.exp 1) i ≠
    NormalityChecker.SimpleNormalityKernel.wordAt b (j - c) (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_variable_lag' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base10_c0 {i j H : ℕ} (hij : i < j) (hj : 5 ≤ j)
  (hH : ∀ (k : ℕ), 0 < k → NormalityChecker.GlobalArithmeticBounds.padeDenominator k < 4 * 10 ^ j → k ≤ H)
  (hg : 32 * (H + 1) < 2 ^ i) :
  NormalityChecker.SimpleNormalityKernel.wordAt 10 j (Real.exp 1) i ≠
    NormalityChecker.SimpleNormalityKernel.wordAt 10 j (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base10_c0' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base2_c0 {i j H : ℕ} (hij : i < j) (hj : 16 ≤ j)
  (hH : ∀ (k : ℕ), 0 < k → NormalityChecker.GlobalArithmeticBounds.padeDenominator k < 4 * 2 ^ j → k ≤ H)
  (hg : 16 * (H + 1) < 2 ^ i) :
  NormalityChecker.SimpleNormalityKernel.wordAt 2 j (Real.exp 1) i ≠
    NormalityChecker.SimpleNormalityKernel.wordAt 2 j (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base2_c0' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base2_c1 {i j H : ℕ} (hij : i < j) (hj : 57 ≤ j)
  (hH : ∀ (k : ℕ), 0 < k → NormalityChecker.GlobalArithmeticBounds.padeDenominator k < 4 * 2 ^ j → k ≤ H)
  (hg : 16 * (H + 1) < 2 ^ i) :
  NormalityChecker.SimpleNormalityKernel.wordAt 2 (j - 1) (Real.exp 1) i ≠
    NormalityChecker.SimpleNormalityKernel.wordAt 2 (j - 1) (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base2_c1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base2_c2 {i j H : ℕ} (hij : i < j) (hj : 2192 ≤ j)
  (hH : ∀ (k : ℕ), 0 < k → NormalityChecker.GlobalArithmeticBounds.padeDenominator k < 4 * 2 ^ j → k ≤ H)
  (hg : 16 * (H + 1) < 2 ^ i) :
  NormalityChecker.SimpleNormalityKernel.wordAt 2 (j - 2) (Real.exp 1) i ≠
    NormalityChecker.SimpleNormalityKernel.wordAt 2 (j - 2) (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base2_c2' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base2_c3 {i j H : ℕ} (hij : i < j) (hj : 10812 ≤ j)
  (he : Even (j - i))
  (hH : ∀ (k : ℕ), 0 < k → NormalityChecker.GlobalArithmeticBounds.padeDenominator k < 4 * 2 ^ j → k ≤ H)
  (hg : 32 * (H + 1) < 2 ^ i) :
  NormalityChecker.SimpleNormalityKernel.wordAt 2 (j - 3) (Real.exp 1) i ≠
    NormalityChecker.SimpleNormalityKernel.wordAt 2 (j - 3) (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base2_c3' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base4_c0 {i j H : ℕ} (hij : i < j) (hj : 8 ≤ j)
  (hH : ∀ (k : ℕ), 0 < k → NormalityChecker.GlobalArithmeticBounds.padeDenominator k < 4 * 4 ^ j → k ≤ H)
  (hg : 32 * (H + 1) < 4 ^ i) :
  NormalityChecker.SimpleNormalityKernel.wordAt 4 j (Real.exp 1) i ≠
    NormalityChecker.SimpleNormalityKernel.wordAt 4 j (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base4_c0' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base4_c1 {i j H : ℕ} (hij : i < j) (hj : 76 ≤ j)
  (hH : ∀ (k : ℕ), 0 < k → NormalityChecker.GlobalArithmeticBounds.padeDenominator k < 4 * 4 ^ j → k ≤ H)
  (hg : 32 * (H + 1) < 4 ^ i) :
  NormalityChecker.SimpleNormalityKernel.wordAt 4 (j - 1) (Real.exp 1) i ≠
    NormalityChecker.SimpleNormalityKernel.wordAt 4 (j - 1) (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base4_c1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base6_c0 {i j H : ℕ} (hij : i < j) (hj : 6 ≤ j)
  (hH : ∀ (k : ℕ), 0 < k → NormalityChecker.GlobalArithmeticBounds.padeDenominator k < 4 * 6 ^ j → k ≤ H)
  (hg : 32 * (H + 1) < 2 ^ i) :
  NormalityChecker.SimpleNormalityKernel.wordAt 6 j (Real.exp 1) i ≠
    NormalityChecker.SimpleNormalityKernel.wordAt 6 j (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base6_c0' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base6_c1 {i j H : ℕ} (hij : i < j) (hj : 330 ≤ j)
  (hH : ∀ (k : ℕ), 0 < k → NormalityChecker.GlobalArithmeticBounds.padeDenominator k < 4 * 6 ^ j → k ≤ H)
  (hg : 32 * (H + 1) < 2 ^ i) :
  NormalityChecker.SimpleNormalityKernel.wordAt 6 (j - 1) (Real.exp 1) i ≠
    NormalityChecker.SimpleNormalityKernel.wordAt 6 (j - 1) (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_base6_c1' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_eventually {b c B w : ℕ} (hb : 2 ≤ b) (hw : 2 ^ w ∣ b)
  (hB : B = 9 ∨ B = 17) (hc : ↑b ^ c < ↑B / 2) :
  ∃ N,
    ∀ j ≥ N,
      ∀ i < j,
        ∀ (H : ℕ),
          (B = 17 → 3 ∣ b ^ j - b ^ i) →
            (∀ (k : ℕ), 0 < k → NormalityChecker.GlobalArithmeticBounds.padeDenominator k < 4 * b ^ j → k ≤ H) →
              NormalityChecker.Phase65EulerVariableLags.cap B * (H + 1) < 2 ^ (i * w) →
                NormalityChecker.SimpleNormalityKernel.wordAt b (j - c) (Real.exp 1) i ≠
                  NormalityChecker.SimpleNormalityKernel.wordAt b (j - c) (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_eventually' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_of_floor {b i j c : ℕ} (hb : 2 ≤ b) (hij : i < j)
  (hc : c ≤ j) (hf : ↑b ^ c ≤ NormalityChecker.Phase65EulerVariableLags.cost (b ^ j - b ^ i)) :
  NormalityChecker.SimpleNormalityKernel.wordAt b (j - c) (Real.exp 1) i ≠
    NormalityChecker.SimpleNormalityKernel.wordAt b (j - c) (Real.exp 1) j
'NormalityChecker.Phase65EulerVariableLags.euler_variable_lag_of_floor' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.evenDen_linear {t : ℕ} (ht : 0 < t) :
  2 ^ multiplicity 2 (NormalityChecker.GlobalArithmeticBounds.eulerEvenDenominator t) ≤ 8 * (t + 2)
'NormalityChecker.Phase65EulerVariableLags.evenDen_linear' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65EulerVariableLags.indexBound (q H : ℕ) : Prop
'NormalityChecker.Phase65EulerVariableLags.indexBound' does not depend on any axioms
NormalityChecker.Phase65EulerVariableLags.linear_cut_coincidence_sq {B H v : ℕ} (hB : B = 9 ∨ B = 17)
  (hg : NormalityChecker.Phase65EulerVariableLags.cap B * (H + 1) < 2 ^ v) : ↑B / 2 * (4 * ↑H + 3) < 2 ^ (2 * v)
'NormalityChecker.Phase65EulerVariableLags.linear_cut_coincidence_sq' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
NormalityChecker.Phase65EulerVariableLags.radix_index_bound {b j k : ℕ} (hk : 0 < k)
  (hD : NormalityChecker.GlobalArithmeticBounds.padeDenominator k < 4 * b ^ j) : k ≤ b * j + 3
'NormalityChecker.Phase65EulerVariableLags.radix_index_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase65EulerVariableLags.wordAt_dist {b i j L : ℕ} {x : ℝ} (hb : 2 ≤ b) (hij : i < j)
  (he : NormalityChecker.SimpleNormalityKernel.wordAt b L x i = NormalityChecker.SimpleNormalityKernel.wordAt b L x j) :
  ↑b ^ L * NormalityChecker.SimpleNormalityKernel.distInt (↑(b ^ j - b ^ i) * x) < 1
'NormalityChecker.Phase65EulerVariableLags.wordAt_dist' depends on axioms: [propext, Classical.choice, Quot.sound]
elapsed=2.91 s exit=0
29 public source declarations, 3 additional public compiled declarations.
3 declaration(s): (no axioms)
29 declaration(s): Classical.choice, Quot.sound, propext
Source bytes: 54341; LF: 1100; CR: 0; BOM: absent.
Source SHA-256: 09a7a08203dcc7635ea6929268a3cb460a4f69d9ee2880369eb8e06c1ad5d22f
Source exclusions and public declaration coverage verified.
~~~
