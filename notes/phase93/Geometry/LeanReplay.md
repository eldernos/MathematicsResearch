# Hail Replay and Kernel Audit of Phase 93 Package D

**Kernel-verified.** Both Lean 4.36 modules below were compiled cleanly from scratch with fatal warnings (`-DwarningAsError=true`), replayed verbatim with `lake env leanchecker -v`, and audited exhaustively across every declaration (**241** total declarations, including **129** user-visible public declarations plus all private and compiler-generated helpers) on **Hail** under `systemd-run --user --scope -p MemoryMax=10G -p MemorySwapMax=0` with `-j2` (never WSL, leaving all existing `.lean` files, `Audit.lean`, `lakefile.toml`, `NormalityChecker.lean`, and `docs/data/lean-units.toml` untouched, and removing the temporary staging directory `~/p93-pkg-d` after verification).

- **Toolchain:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`
- **Worktree base commit:** `eae4c4b7d33afe429986a3058938a4b71b6d93da`
- **Warnings / `sorry` / `native_decide` / non-standard axioms:** `0` / `0` / `0` / `0`

| Module | Git blob (`--no-filters`) | SHA-256 | Clean compile (`-j2`) | Declarations checked (public) | `-DwarningAsError=true` | `leanchecker -v` | Allowed axioms only |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| [`NormalityChecker.Phase93RangeCore`](../../../NormalityChecker/Phase93RangeCore.lean) | `791a162fb1068c5915638d443d72e062d5388e2d` | `677a157104d83040c04cce824bc76d5c4c2a6fb22caf3d742287ca0b70b7127a` | 8.94 s | 165 (95) | pass | pass | pass |
| [`NormalityChecker.Phase93RangeTransfer`](../../../NormalityChecker/Phase93RangeTransfer.lean) | `3a7fc76b0b5e1dda20c93fea9688cca074ce244e` | `9847856b5c3ccf369547f1065ae5e4e953cdf8d3770e4ec0d9eb6afc9bf42bcb` | 11.81 s | 76 (34) | pass | pass | pass |

All **241** declarations (**129** user-visible public declarations: **95** in `Phase93RangeCore` and **34** in `Phase93RangeTransfer`) passed `Lean.collectAxioms` against `[propext, Classical.choice, Quot.sound]` (zero occurrences of `Lean.ofReduceBool` or `sorryAx`).

---

## Reproduction Commands (Hail)

From an isolated staging checkout on Hail with the repository's `.lake` dependencies built and the two `NormalityChecker/Phase93Range*.lean` files present, save the Lean audit block below as `../p93-d-audit.lean` with LF line endings and run inside a physical-RAM-capped user scope (`MemoryMax=10G`, `-j2`):

```bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=2
rm -f .lake/build/lib/lean/NormalityChecker/Phase93Range*.olean \
      .lake/build/lib/lean/NormalityChecker/Phase93Range*.ilean
lake env lean --version
for m in Core Transfer
do
  f=NormalityChecker/Phase93Range$m
  o=.lake/build/lib/lean/$f
  git hash-object --no-filters "$f.lean"
  sha256sum "$f.lean"
  systemd-run --user --scope -p MemoryMax=10G -p MemorySwapMax=0 \
    --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
    lake env lean -j2 -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
done
for m in Core Transfer
do
  lake env leanchecker -v NormalityChecker.Phase93Range$m
done
systemd-run --user --scope -p MemoryMax=10G -p MemorySwapMax=0 \
  --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
  lake env lean -j2 -DwarningAsError=true ../p93-d-audit.lean > ../p93-d-audit.log 2>&1
sha256sum ../p93-d-audit.lean ../p93-d-audit.log
```

The executed Hail verification exited with status `0`, producing:
- `p93-d-audit.lean` SHA-256: `c7f72e68004bf9e578d56967a439279ae5b959e28c98512f44e3778d405f94c0`
- Raw `p93-d-audit.log` SHA-256 (reproducible Hail stdout/stderr of `lake env lean -j2 -DwarningAsError=true ../p93-d-audit.lean > ../p93-d-audit.log 2>&1`): `69cc0e0ca74587afd3dc0e4aec0f49ee47aab93847ef32d6c4cde6fde6f50473`
- Whitespace-normalized token-stream SHA-256 (`" ".join(s.split()) + "\n"` in UTF-8 LF): `a840eb9cbd08a324ca32937dd83a18fed5a0a282bb2ca6f0fbbb60703fbabc57` for `p93-d-audit.log` alone (`3,653` tokens: 3 count messages, 85 `#check` types, and 42 `#print axioms` dependency lines), and `36d65c93b9504f8058b6be96627b92ebe9d02d86659f03642c02c1411466e9ce` when prepended with the two `lake env leanchecker -v` stdout lines (`3,657` tokens, matching the combined block displayed below).

Temporary staging directory `~/p93-pkg-d` and `~/p93-d-audit.*` were removed immediately after verification.

### Audit Script (`p93-d-audit.lean`)

```lean
import NormalityChecker.Phase93RangeTransfer
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut totalAll : Nat := 0
  let mut totalPub : Nat := 0
  for m in [`NormalityChecker.Phase93RangeCore, `NormalityChecker.Phase93RangeTransfer] do
    let some i := env.getModuleIdx? m | throwError "Missing module {m}"
    let names := env.header.moduleData[i.toNat]!.constNames
    if names.isEmpty then throwError "Empty module {m}"
    let mut pubCount : Nat := 0
    for n in names do
      unless env.contains n do throwError "Missing declaration {n}"
      if !n.isInternalDetail && !isPrivateName n then
        pubCount := pubCount + 1
      let axs ← collectAxioms n
      if axs.any (fun a => !allowed.contains a) then
        throwError "Unexpected dependency for {n}: {axs}"
    totalAll := totalAll + names.size
    totalPub := totalPub + pubCount
    logInfo m!"Checked {names.size} declarations ({pubCount} user-visible public) in {m}."
  logInfo m!"Total declarations checked across both modules: {totalAll} ({totalPub} user-visible public)."

open NormalityChecker NormalityChecker.Phase93Range Finset Filter Topology

#check @seqDiscrepancy
#check @starDiscrepancy
#check @AbsoluteNormal
#check @starDiscrepancy_le_radixDiscrepancy
#check @radixDiscrepancy_le_two_mul_starDiscrepancy
#check @one_div_le_radixDiscrepancy
#check @liouville_base_discrepancy_lower
#check @normalIn_iff_radixDiscrepancy_tendsto_zero
#check @normalIn_iff_starDiscrepancy_tendsto_zero
#check @inCircularArc
#check @arcFrequency
#check @arcExcess
#check @inCircularArc_complement_iff
#check @arcFrequency_complement
#check @arcExcess_complement
#check @seqDiscrepancy_eq_sSup_arcExcess
#check @radixDiscrepancy_eq_sSup_arcExcess
#check @gridArcMaxExcess
#check @seqDiscrepancy_le_gridArcMaxExcess_add
#check @abs_seqDiscrepancy_sub_le_of_one_sided
#check @digitApprox
#check @leadingDigitApprox
#check @abs_radixDiscrepancy_sub_digitApprox_le
#check @radixDiscrepancy_le_grid_add_digit_pow
#check @radixDiscrepancy_le_grid_add_inv_base
#check @firstBadBase
#check @baseRange
#check @persistentFirstBadBase
#check @persistentBaseRange
#check @baseRange_eq_firstBadBase_sub_one
#check @persistentBaseRange_eq_persistentFirstBadBase_sub_one
#check @persistentBaseRange_eq_iInf
#check @baseRange_mono_eps
#check @persistentBaseRange_mono_eps
#check @persistentBaseRange_mono_N
#check @persistentBaseRange_le_finsetInf
#check @persistentBaseRange_le_finsetInf'
#check @finsetInf_baseRange_antitone_horizon
#check @exists_nonmonotone_baseRange
#check @persistentOnset
#check @natCast_le_persistentBaseRange_iff_persistentOnset
#check @scheduleOfModulus
#check @scheduleOfModulus_le_persistentBaseRange
#check @scheduleOfModulus_tendsto_atTop
#check @modulusOfSchedule
#check @modulusOfSchedule_spec
#check @cappedNatRange
#check @tendsto_nhds_top_iff_tendsto_cappedNatRange
#check @tendsto_zero_all_bases_iff_persistentBaseRange
#check @tendsto_zero_all_bases_iff_baseRange_rat
#check @absoluteNormal_iff_persistentExtremeBaseRange
#check @absoluteNormal_iff_cappedExtremeRange_atTop
#check @absoluteNormal_iff_extremeBaseRange_rat
#check @absoluteNormal_iff_persistentStarBaseRange

#check @zero_radix_relation_of_lt_base
#check @zero_ico_radix_relation_of_lt_base
#check @injective_radix_freq_of_two_mul_lt
#check @freqBox
#check @radixFreq
#check @tensorTrigPoly
#check @integral_phase_int
#check @integral_tensorTrigPoly_eq_const
#check @NoBoundedResonance
#check @integral_tensorTrigPoly_mul_eq_mul_const
#check @integral_tensorTrigPoly_mul_factors
#check @covariance_tensorTrigPoly_eq_zero
#check @integral_ico_tensorTrigPoly_mul_factors
#check @leading_power_resonance_inequality
#check @fourier_of_jointUniform
#check @scalar_normal_of_jointUniform
#check @jointUniform_iff_scalar_normal
#check @not_normalIn_rat
#check @not_jointUniform_of_not_normal_comb
#check @not_jointUniform_of_rat_linear_comb
#check @aeval_ne_zero_of_all_poly_normal
#check @polyClearedNum
#check @polyClearedDen
#check @univariate_rat_image_collapse_iff
#check @jointUniform_rat_tuple_of_weyl
#check @all_poly_normal_iff_jointUniform_powers
#check @monomial_ne_const_add_mul_sq_sub
#check @monomial_not_in_span_sq_sub
#check @one_ne_monomial_mul_const_add_sq_sub
#check @poly_not_in_span_inv
#check @powers_normal_not_jointUniform_of_sq_sub_span

#print axioms liouville_base_discrepancy_lower
#print axioms normalIn_iff_radixDiscrepancy_tendsto_zero
#print axioms inCircularArc_complement_iff
#print axioms seqDiscrepancy_eq_sSup_arcExcess
#print axioms seqDiscrepancy_le_gridArcMaxExcess_add
#print axioms abs_seqDiscrepancy_sub_le_of_one_sided
#print axioms radixDiscrepancy_le_grid_add_inv_base
#print axioms baseRange_eq_firstBadBase_sub_one
#print axioms persistentBaseRange_eq_persistentFirstBadBase_sub_one
#print axioms persistentBaseRange_eq_iInf
#print axioms persistentBaseRange_mono_N
#print axioms persistentBaseRange_le_finsetInf
#print axioms exists_nonmonotone_baseRange
#print axioms natCast_le_persistentBaseRange_iff_persistentOnset
#print axioms scheduleOfModulus
#print axioms scheduleOfModulus_le_persistentBaseRange
#print axioms scheduleOfModulus_tendsto_atTop
#print axioms modulusOfSchedule_spec
#print axioms tendsto_zero_all_bases_iff_persistentBaseRange
#print axioms absoluteNormal_iff_persistentExtremeBaseRange
#print axioms absoluteNormal_iff_cappedExtremeRange_atTop
#print axioms zero_radix_relation_of_lt_base
#print axioms injective_radix_freq_of_two_mul_lt
#print axioms integral_tensorTrigPoly_eq_const
#print axioms integral_tensorTrigPoly_mul_eq_mul_const
#print axioms integral_tensorTrigPoly_mul_factors
#print axioms covariance_tensorTrigPoly_eq_zero
#print axioms integral_ico_tensorTrigPoly_mul_factors
#print axioms leading_power_resonance_inequality
#print axioms fourier_of_jointUniform
#print axioms scalar_normal_of_jointUniform
#print axioms jointUniform_iff_scalar_normal
#print axioms not_normalIn_rat
#print axioms not_jointUniform_of_not_normal_comb
#print axioms univariate_rat_image_collapse_iff
#print axioms jointUniform_rat_tuple_of_weyl
#print axioms all_poly_normal_iff_jointUniform_powers
#print axioms monomial_ne_const_add_mul_sq_sub
#print axioms monomial_not_in_span_sq_sub
#print axioms one_ne_monomial_mul_const_add_sq_sub
#print axioms poly_not_in_span_inv
#print axioms powers_normal_not_jointUniform_of_sq_sub_span
```

---

## Hail `leanchecker -v`, `#check` Types, and `#print axioms` Transcript

The combined excerpt below prepends the two `lake env leanchecker -v` stdout messages to the output of `p93-d-audit.lean`, compacting blank lines and wrapping each `#print axioms` dependency list onto a single line. It preserves the exact whitespace-normalized token stream (`" ".join(s.split()) + "\n"`, `3,657` tokens, SHA-256 `36d65c93b9504f8058b6be96627b92ebe9d02d86659f03642c02c1411466e9ce`; without the two `leanchecker -v` lines, `3,653` tokens, SHA-256 `a840eb9cbd08a324ca32937dd83a18fed5a0a282bb2ca6f0fbbb60703fbabc57`, matching raw Hail `p93-d-audit.log` SHA-256 `69cc0e0ca74587afd3dc0e4aec0f49ee47aab93847ef32d6c4cde6fde6f50473`), and the 85-declaration `#check` type section matches `p93-d-audit.log` verbatim after trimming outer blank lines.

```text
replaying NormalityChecker.Phase93RangeCore
replaying NormalityChecker.Phase93RangeTransfer

Checked 165 declarations (95 user-visible public) in NormalityChecker.Phase93RangeCore.
Checked 76 declarations (34 user-visible public) in NormalityChecker.Phase93RangeTransfer.
Total declarations checked across both modules: 241 (129 user-visible public).

seqDiscrepancy : (ℕ → ℝ) → ℕ → ℝ
starDiscrepancy : ℕ → ℝ → ℕ → ℝ
AbsoluteNormal : ℝ → Prop
starDiscrepancy_le_radixDiscrepancy : ∀ (b : ℕ) (x : ℝ) (N : ℕ), starDiscrepancy b x N ≤ radixDiscrepancy b x N
radixDiscrepancy_le_two_mul_starDiscrepancy : ∀ (b : ℕ) (x : ℝ) (N : ℕ),
  radixDiscrepancy b x N ≤ 2 * starDiscrepancy b x N
one_div_le_radixDiscrepancy : ∀ (b : ℕ) (x : ℝ) {N : ℕ}, 1 ≤ N → 1 / ↑N ≤ radixDiscrepancy b x N
@liouville_base_discrepancy_lower : ∀ {q N m : ℕ} {p : ℤ} {x : ℝ},
  3 ≤ q → 2 ≤ N → N + 1 ≤ m → |x - ↑p / ↑q| ≤ 1 / ↑q ^ m → 1 - 2 / ↑q - 1 / ↑N ≤ radixDiscrepancy q x N
@normalIn_iff_radixDiscrepancy_tendsto_zero : ∀ {b : ℕ},
  2 ≤ b → ∀ (x : ℝ), NormalIn b x ↔ Tendsto (radixDiscrepancy b x) atTop (𝓝 0)
@normalIn_iff_starDiscrepancy_tendsto_zero : ∀ {b : ℕ},
  2 ≤ b → ∀ (x : ℝ), NormalIn b x ↔ Tendsto (starDiscrepancy b x) atTop (𝓝 0)
inCircularArc : ℝ → ℝ → ℝ → Prop
arcFrequency : (ℕ → ℝ) → ℝ → ℝ → ℕ → ℝ
arcExcess : (ℕ → ℝ) → ℝ → ℝ → ℕ → ℝ
@inCircularArc_complement_iff : ∀ {s ℓ y : ℝ},
  0 ≤ s → s < 1 → 0 < ℓ → ℓ < 1 → 0 ≤ y → y < 1 → (inCircularArc (Int.fract (s + ℓ)) (1 - ℓ) y ↔ ¬inCircularArc s ℓ y)
@arcFrequency_complement : ∀ {u : ℕ → ℝ} {s ℓ : ℝ} {N : ℕ},
  1 ≤ N →
    (∀ n < N, u n ∈ Set.Ico 0 1) →
      0 ≤ s → s < 1 → 0 < ℓ → ℓ < 1 → arcFrequency u (Int.fract (s + ℓ)) (1 - ℓ) N = 1 - arcFrequency u s ℓ N
@arcExcess_complement : ∀ {u : ℕ → ℝ} {s ℓ : ℝ} {N : ℕ},
  1 ≤ N →
    (∀ n < N, u n ∈ Set.Ico 0 1) →
      0 ≤ s → s < 1 → 0 < ℓ → ℓ < 1 → arcExcess u (Int.fract (s + ℓ)) (1 - ℓ) N = -arcExcess u s ℓ N
@seqDiscrepancy_eq_sSup_arcExcess : ∀ {u : ℕ → ℝ} {N : ℕ},
  1 ≤ N →
    (∀ n < N, u n ∈ Set.Ico 0 1) →
      seqDiscrepancy u N = sSup {d | ∃ s ℓ, 0 ≤ s ∧ s < 1 ∧ 0 ≤ ℓ ∧ ℓ ≤ 1 ∧ d = arcExcess u s ℓ N}
radixDiscrepancy_eq_sSup_arcExcess : ∀ (b : ℕ) (x : ℝ) {N : ℕ},
  1 ≤ N → radixDiscrepancy b x N = sSup {d | ∃ s ℓ, 0 ≤ s ∧ s < 1 ∧ 0 ≤ ℓ ∧ ℓ ≤ 1 ∧ d = arcExcess (shift b x) s ℓ N}
gridArcMaxExcess : (ℕ → ℝ) → ℕ → ℕ → ℝ
@seqDiscrepancy_le_gridArcMaxExcess_add : ∀ {u : ℕ → ℝ} {g N : ℕ},
  1 ≤ g → 1 ≤ N → (∀ n < N, u n ∈ Set.Ico 0 1) → seqDiscrepancy u N ≤ gridArcMaxExcess u g N + 2 / ↑g
@abs_seqDiscrepancy_sub_le_of_one_sided : ∀ {u v : ℕ → ℝ} {N : ℕ} {η : ℝ},
  0 ≤ η → (∀ n < N, 0 ≤ v n ∧ v n ≤ u n ∧ u n < 1 ∧ u n - v n ≤ η) → |seqDiscrepancy u N - seqDiscrepancy v N| ≤ η
digitApprox : ℕ → ℕ → ℝ → ℕ → ℝ
leadingDigitApprox : ℕ → ℝ → ℕ → ℝ
@abs_radixDiscrepancy_sub_digitApprox_le : ∀ {b : ℕ},
  1 ≤ b → ∀ (k : ℕ) (x : ℝ) (N : ℕ), |radixDiscrepancy b x N - seqDiscrepancy (digitApprox b k x) N| ≤ 1 / ↑b ^ k
@radixDiscrepancy_le_grid_add_digit_pow : ∀ {b g k N : ℕ},
  1 ≤ b →
    1 ≤ g → 1 ≤ N → ∀ (x : ℝ), radixDiscrepancy b x N ≤ gridArcMaxExcess (digitApprox b k x) g N + 2 / ↑g + 1 / ↑b ^ k
@radixDiscrepancy_le_grid_add_inv_base : ∀ {b g N : ℕ},
  1 ≤ b →
    1 ≤ g → 1 ≤ N → ∀ (x : ℝ), radixDiscrepancy b x N ≤ gridArcMaxExcess (leadingDigitApprox b x) g N + 2 / ↑g + 1 / ↑b
firstBadBase : (ℕ → ℕ → ℝ) → ℕ → ℝ → ℕ∞
baseRange : (ℕ → ℕ → ℝ) → ℕ → ℝ → ℕ∞
persistentFirstBadBase : (ℕ → ℕ → ℝ) → ℕ → ℝ → ℕ∞
persistentBaseRange : (ℕ → ℕ → ℝ) → ℕ → ℝ → ℕ∞
baseRange_eq_firstBadBase_sub_one : ∀ (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ), baseRange D N ε = firstBadBase D N ε - 1
persistentBaseRange_eq_persistentFirstBadBase_sub_one : ∀ (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ),
  persistentBaseRange D N ε = persistentFirstBadBase D N ε - 1
persistentBaseRange_eq_iInf : ∀ (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ),
  persistentBaseRange D N ε = ⨅ M, ⨅ (_ : N ≤ M), baseRange D M ε
baseRange_mono_eps : ∀ (D : ℕ → ℕ → ℝ) (N : ℕ) {ε₁ ε₂ : ℝ}, ε₁ ≤ ε₂ → baseRange D N ε₁ ≤ baseRange D N ε₂
persistentBaseRange_mono_eps : ∀ (D : ℕ → ℕ → ℝ) (N : ℕ) {ε₁ ε₂ : ℝ},
  ε₁ ≤ ε₂ → persistentBaseRange D N ε₁ ≤ persistentBaseRange D N ε₂
persistentBaseRange_mono_N : ∀ (D : ℕ → ℕ → ℝ) {N₁ N₂ : ℕ},
  N₁ ≤ N₂ → ∀ (ε : ℝ), persistentBaseRange D N₁ ε ≤ persistentBaseRange D N₂ ε
persistentBaseRange_le_finsetInf : ∀ (D : ℕ → ℕ → ℝ) (N T : ℕ) (ε : ℝ),
  persistentBaseRange D N ε ≤ (Icc N T).inf fun M => baseRange D M ε
persistentBaseRange_le_finsetInf' : ∀ (D : ℕ → ℕ → ℝ) {N T : ℕ} (hNT : N ≤ T) (ε : ℝ),
  persistentBaseRange D N ε ≤ (Icc N T).inf' ⋯ fun M => baseRange D M ε
finsetInf_baseRange_antitone_horizon : ∀ (D : ℕ → ℕ → ℝ) (N : ℕ) {T₁ T₂ : ℕ},
  T₁ ≤ T₂ → ∀ (ε : ℝ), ((Icc N T₂).inf fun M => baseRange D M ε) ≤ (Icc N T₁).inf fun M => baseRange D M ε
exists_nonmonotone_baseRange : ∃ D,
  (∀ (N b : ℕ), 0 ≤ D N b ∧ D N b ≤ 1) ∧
    (∀ b ≥ 2, Tendsto (fun N => D N b) atTop (𝓝 0)) ∧
      baseRange D 5 (1 / 2) = 1 ∧ baseRange D 6 (1 / 2) = 3 ∧ baseRange D 7 (1 / 2) = 1
persistentOnset : (ℕ → ℕ → ℝ) → ℕ → ℝ → ℕ∞
@natCast_le_persistentBaseRange_iff_persistentOnset : ∀ {D : ℕ → ℕ → ℝ} {N B : ℕ} {ε : ℝ},
  1 ≤ N → 1 ≤ B → (↑B ≤ persistentBaseRange D N ε ↔ ∀ (b : ℕ), 2 ≤ b → b ≤ B → persistentOnset D b ε ≤ ↑N)
scheduleOfModulus : (ℕ → ℚ → ℕ) → ℕ → ℚ → ℕ
@scheduleOfModulus_le_persistentBaseRange : ∀ {D : ℕ → ℕ → ℝ} {Nmod : ℕ → ℚ → ℕ} {q : ℚ},
  (∀ (b : ℕ), 2 ≤ b → ∀ M ≥ Nmod b q, D M b ≤ ↑q) →
    ∀ (N : ℕ), ↑(scheduleOfModulus Nmod N q) ≤ persistentBaseRange D N ↑q
scheduleOfModulus_tendsto_atTop : ∀ (Nmod : ℕ → ℚ → ℕ) (q : ℚ),
  Tendsto (fun N => scheduleOfModulus Nmod N q) atTop atTop
modulusOfSchedule : (L : ℕ → ℚ → ℕ) → (∀ (q : ℚ), 0 < q → q < 1 → Tendsto (fun N => L N q) atTop atTop) → ℕ → ℚ → ℕ
@modulusOfSchedule_spec : ∀ {D : ℕ → ℕ → ℝ} {L : ℕ → ℚ → ℕ},
  (∀ (N : ℕ) (q : ℚ), 0 < q → q < 1 → ↑(L N q) ≤ persistentBaseRange D N ↑q) →
    ∀ (hdiv : ∀ (q : ℚ), 0 < q → q < 1 → Tendsto (fun N => L N q) atTop atTop) {b : ℕ},
      2 ≤ b → ∀ {q : ℚ}, 0 < q → q < 1 → ∀ M ≥ modulusOfSchedule L hdiv b q, D M b ≤ ↑q
cappedNatRange : (ℕ → ℕ∞) → ℕ → ℕ
tendsto_nhds_top_iff_tendsto_cappedNatRange : ∀ (R : ℕ → ℕ∞),
  Tendsto R atTop (𝓝 ⊤) ↔ Tendsto (cappedNatRange R) atTop atTop
@tendsto_zero_all_bases_iff_persistentBaseRange : ∀ {D : ℕ → ℕ → ℝ},
  (∀ (N b : ℕ), 2 ≤ b → 0 ≤ D N b) →
    ((∀ (b : ℕ), 2 ≤ b → Tendsto (fun N => D N b) atTop (𝓝 0)) ↔
      ∀ (ε : ℝ), 0 < ε → Tendsto (fun N => persistentBaseRange D N ε) atTop (𝓝 ⊤))
@tendsto_zero_all_bases_iff_baseRange_rat : ∀ {D : ℕ → ℕ → ℝ},
  (∀ (N b : ℕ), 2 ≤ b → 0 ≤ D N b) →
    ((∀ (b : ℕ), 2 ≤ b → Tendsto (fun N => D N b) atTop (𝓝 0)) ↔
      ∀ (q : ℚ), 0 < q → q < 1 → Tendsto (fun N => baseRange D N ↑q) atTop (𝓝 ⊤))
absoluteNormal_iff_persistentExtremeBaseRange : ∀ (x : ℝ),
  AbsoluteNormal x ↔ ∀ (ε : ℝ), 0 < ε → Tendsto (fun N => persistentExtremeBaseRange x N ε) atTop (𝓝 ⊤)
absoluteNormal_iff_cappedExtremeRange_atTop : ∀ (x : ℝ),
  AbsoluteNormal x ↔ ∀ (ε : ℝ), 0 < ε → Tendsto (cappedNatRange fun N => persistentExtremeBaseRange x N ε) atTop atTop
absoluteNormal_iff_extremeBaseRange_rat : ∀ (x : ℝ),
  AbsoluteNormal x ↔ ∀ (q : ℚ), 0 < q → q < 1 → Tendsto (fun N => extremeBaseRange x N ↑q) atTop (𝓝 ⊤)
absoluteNormal_iff_persistentStarBaseRange : ∀ (x : ℝ),
  AbsoluteNormal x ↔ ∀ (ε : ℝ), 0 < ε → Tendsto (fun N => persistentStarBaseRange x N ε) atTop (𝓝 ⊤)
@zero_radix_relation_of_lt_base : ∀ {d K b : ℕ},
  K + 1 ≤ b → ∀ {h : Fin d → ℤ}, (∀ (i : Fin d), |h i| ≤ ↑K) → ∑ i, h i * ↑b ^ (↑i + 1) = 0 → h = 0
@zero_ico_radix_relation_of_lt_base : ∀ {K N b : ℕ},
  K + 1 ≤ b → ∀ {h : ℕ → ℤ}, (∀ i ∈ Ico 1 N, |h i| ≤ ↑K) → ∑ i ∈ Ico 1 N, h i * ↑b ^ i = 0 → ∀ i ∈ Ico 1 N, h i = 0
@injective_radix_freq_of_two_mul_lt : ∀ {d K b : ℕ},
  2 * K + 1 ≤ b →
    ∀ {h₁ h₂ : Fin d → ℤ},
      (∀ (i : Fin d), |h₁ i| ≤ ↑K) →
        (∀ (i : Fin d), |h₂ i| ≤ ↑K) → ∑ i, h₁ i * ↑b ^ (↑i + 1) = ∑ i, h₂ i * ↑b ^ (↑i + 1) → h₁ = h₂
freqBox : (d : ℕ) → ℕ → Finset (Fin d → ℤ)
radixFreq : (d : ℕ) → ℕ → (Fin d → ℤ) → ℤ
tensorTrigPoly : (d : ℕ) → ℕ → ℕ → ((Fin d → ℤ) → ℂ) → ℝ → ℂ
integral_phase_int : ∀ (m : ℤ), ∫ (x : ℝ) in 0..1, phase (↑m * x) = if m = 0 then 1 else 0
@integral_tensorTrigPoly_eq_const : ∀ {d K b : ℕ},
  K + 1 ≤ b → ∀ (α : (Fin d → ℤ) → ℂ), ∫ (x : ℝ) in 0..1, tensorTrigPoly d K b α x = α 0
NoBoundedResonance : ℕ → ℕ → ℕ → ℕ → Prop
@integral_tensorTrigPoly_mul_eq_mul_const : ∀ {d K b c : ℕ},
  NoBoundedResonance d K b c →
    ∀ (α β : (Fin d → ℤ) → ℂ), ∫ (x : ℝ) in 0..1, tensorTrigPoly d K b α x * tensorTrigPoly d K c β x = α 0 * β 0
@integral_tensorTrigPoly_mul_factors : ∀ {d K b c : ℕ},
  K + 1 ≤ b →
    K + 1 ≤ c →
      NoBoundedResonance d K b c →
        ∀ (α β : (Fin d → ℤ) → ℂ),
          ∫ (x : ℝ) in 0..1, tensorTrigPoly d K b α x * tensorTrigPoly d K c β x =
            (∫ (x : ℝ) in 0..1, tensorTrigPoly d K b α x) * ∫ (x : ℝ) in 0..1, tensorTrigPoly d K c β x
@covariance_tensorTrigPoly_eq_zero : ∀ {d K b c : ℕ},
  K + 1 ≤ b →
    K + 1 ≤ c →
      NoBoundedResonance d K b c →
        ∀ (α β : (Fin d → ℤ) → ℂ),
          ∫ (x : ℝ) in 0..1, (tensorTrigPoly d K b α x - α 0) * (tensorTrigPoly d K c β x - β 0) = 0
@integral_ico_tensorTrigPoly_mul_factors : ∀ {N K b c : ℕ},
  1 ≤ K →
    2 ≤ N →
      K + 1 ≤ b →
        K + 1 ≤ c →
          (∀ h ∈ freqBox (N - 1) K,
              ∀ k ∈ freqBox (N - 1) K, ∑ i, h i * ↑b ^ (↑i + 1) + ∑ j, k j * ↑c ^ (↑j + 1) = 0 → h = 0 ∧ k = 0) →
            ∀ (α β : (Fin (N - 1) → ℤ) → ℂ),
              ∫ (x : ℝ) in 0..1, tensorTrigPoly (N - 1) K b α x * tensorTrigPoly (N - 1) K c β x =
                (∫ (x : ℝ) in 0..1, tensorTrigPoly (N - 1) K b α x) * ∫ (x : ℝ) in 0..1, tensorTrigPoly (N - 1) K c β x
@leading_power_resonance_inequality : ∀ {K N H b c : ℕ},
  1 ≤ K →
    2 ≤ N →
      K + 1 ≤ H →
        H ≤ b →
          H ≤ c →
            ∀ {h k : ℕ → ℤ},
              (∀ r ∈ Ico 1 N, |h r| ≤ ↑K) →
                (∀ s ∈ Ico 1 N, |k s| ≤ ↑K) →
                  ((∃ r ∈ Ico 1 N, h r ≠ 0) ∨ ∃ s ∈ Ico 1 N, k s ≠ 0) →
                    ∑ r ∈ Ico 1 N, h r * ↑b ^ r + ∑ s ∈ Ico 1 N, k s * ↑c ^ s = 0 →
                      ∃ i ∈ Ico 1 N,
                        ∃ j ∈ Ico 1 N,
                          h i ≠ 0 ∧
                            (∀ r ∈ Ico (i + 1) N, h r = 0) ∧
                              k j ≠ 0 ∧
                                (∀ s ∈ Ico (j + 1) N, k s = 0) ∧
                                  h i * k j < 0 ∧
                                    1 ≤ (h i).natAbs ∧
                                      (h i).natAbs ≤ K ∧
                                        1 ≤ (k j).natAbs ∧
                                          (k j).natAbs ≤ K ∧
                                            |↑(h i).natAbs * ↑b ^ i - ↑(k j).natAbs * ↑c ^ j| <
                                                ↑K / (↑H - 1) * (↑b ^ i + ↑c ^ j) ∧
                                              |↑(h i).natAbs * ↑b ^ i - ↑(k j).natAbs * ↑c ^ j| ≤
                                                ↑K / (↑H - 1) * (↑b ^ i + ↑c ^ j)
@fourier_of_jointUniform : ∀ {b m : ℕ} {x : Fin m → ℝ},
  JointUniform b x → ∀ {t : Fin m → ℤ}, t ≠ 0 → Tendsto (mean fun n => phase (∑ j, ↑(t j) * (↑b ^ n * x j))) atTop (𝓝 0)
@scalar_normal_of_jointUniform : ∀ {b m : ℕ},
  2 ≤ b → ∀ {x : Fin m → ℝ}, JointUniform b x → ∀ {t : Fin m → ℤ}, t ≠ 0 → NormalIn b (∑ j, ↑(t j) * x j)
@jointUniform_iff_scalar_normal : ∀ {b m : ℕ},
  2 ≤ b → ∀ (x : Fin m → ℝ), JointUniform b x ↔ ∀ (t : Fin m → ℤ), t ≠ 0 → NormalIn b (∑ j, ↑(t j) * x j)
@not_normalIn_rat : ∀ {b : ℕ}, 2 ≤ b → ∀ (q : ℚ), ¬NormalIn b ↑q
@not_jointUniform_of_not_normal_comb : ∀ {b m : ℕ},
  2 ≤ b →
    ∀ {x : Fin m → ℝ} {t : Fin m → ℤ}, t ≠ 0 → ∀ {α : ℝ}, ∑ j, ↑(t j) * x j = α → ¬NormalIn b α → ¬JointUniform b x
@not_jointUniform_of_rat_linear_comb : ∀ {b m : ℕ},
  2 ≤ b → ∀ {x : Fin m → ℝ} {t : Fin m → ℤ}, t ≠ 0 → ∀ (q : ℚ), ∑ j, ↑(t j) * x j = ↑q → ¬JointUniform b x
@aeval_ne_zero_of_all_poly_normal : ∀ {b : ℕ},
  2 ≤ b →
    ∀ {x : ℝ},
      (∀ (P : Polynomial ℚ), 1 ≤ P.natDegree → NormalIn b ((Polynomial.aeval x) P)) →
        ∀ {Q : Polynomial ℚ}, Q ≠ 0 → (Polynomial.aeval x) Q ≠ 0
@polyClearedNum : {m : ℕ} → (Fin m → Polynomial ℚ) → (Fin m → Polynomial ℚ) → Fin m → Polynomial ℚ
@polyClearedDen : {m : ℕ} → (Fin m → Polynomial ℚ) → Polynomial ℚ
@univariate_rat_image_collapse_iff : ∀ {b m : ℕ},
  2 ≤ b →
    ∀ {x : ℝ},
      (∀ (A B : Polynomial ℚ),
          B ≠ 0 → (∀ (c : ℚ), A ≠ Polynomial.C c * B) → NormalIn b ((Polynomial.aeval x) A / (Polynomial.aeval x) B)) →
        ∀ (P Q : Fin m → Polynomial ℚ),
          (∀ (j : Fin m), Q j ≠ 0) →
            (∀ (j : Fin m), (Polynomial.aeval x) (Q j) ≠ 0) ∧
              ((JointUniform b fun j => (Polynomial.aeval x) (P j) / (Polynomial.aeval x) (Q j)) ↔
                ∀ (t : Fin m → ℤ),
                  t ≠ 0 →
                    ∀ (c : ℚ), ∑ j, Polynomial.C ↑(t j) * polyClearedNum P Q j ≠ Polynomial.C c * polyClearedDen Q)
@jointUniform_rat_tuple_of_weyl : ∀ {b m : ℕ} (R : Fin m → ℝ),
  (∀ (t : Fin m → ℤ), t ≠ 0 → Tendsto (mean fun n => phase (↑b ^ n * ∑ j, ↑(t j) * R j)) atTop (𝓝 0)) → JointUniform b R
@all_poly_normal_iff_jointUniform_powers : ∀ {b : ℕ},
  2 ≤ b →
    ∀ (x : ℝ),
      (∀ (P : Polynomial ℚ), 1 ≤ P.natDegree → NormalIn b ((Polynomial.aeval x) P)) ↔
        ∀ (d : ℕ), JointUniform b fun k => x ^ (↑k + 1)
@monomial_ne_const_add_mul_sq_sub : ∀ {k : ℕ},
  1 ≤ k → ∀ (a c : ℚ), Polynomial.X ^ k ≠ Polynomial.C a + Polynomial.C c * (Polynomial.X ^ 2 - Polynomial.X)
monomial_not_in_span_sq_sub : ∀ (k : ℕ),
  1 ≤ k → ∀ (a c : ℚ), c ≠ 0 → Polynomial.X ^ k ≠ Polynomial.C a + Polynomial.C c * (Polynomial.X ^ 2 - Polynomial.X)
@one_ne_monomial_mul_const_add_sq_sub : ∀ {k : ℕ},
  1 ≤ k → ∀ (a c : ℚ), 1 ≠ Polynomial.X ^ k * (Polynomial.C a + Polynomial.C c * (Polynomial.X ^ 2 - Polynomial.X))
poly_not_in_span_inv : ∀ (P : Polynomial ℚ),
  1 ≤ P.natDegree → ∀ (a c : ℚ), Polynomial.X * P ≠ Polynomial.C a * Polynomial.X + Polynomial.C c
@powers_normal_not_jointUniform_of_sq_sub_span : ∀ {X : ℝ},
  (∀ (P : Polynomial ℚ),
      (∀ (a c : ℚ), P ≠ Polynomial.C a + Polynomial.C c * (Polynomial.X ^ 2 - Polynomial.X)) →
        AbsoluteNormal ((Polynomial.aeval X) P)) →
    ¬NormalIn 3 (X ^ 2 - X) → (∀ (k : ℕ), 1 ≤ k → AbsoluteNormal (X ^ k)) ∧ ¬JointUniform 3 ![X, X ^ 2]

'NormalityChecker.Phase93Range.liouville_base_discrepancy_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.normalIn_iff_radixDiscrepancy_tendsto_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.inCircularArc_complement_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.seqDiscrepancy_eq_sSup_arcExcess' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.seqDiscrepancy_le_gridArcMaxExcess_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.abs_seqDiscrepancy_sub_le_of_one_sided' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.radixDiscrepancy_le_grid_add_inv_base' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.baseRange_eq_firstBadBase_sub_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.persistentBaseRange_eq_persistentFirstBadBase_sub_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.persistentBaseRange_eq_iInf' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.persistentBaseRange_mono_N' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.persistentBaseRange_le_finsetInf' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.exists_nonmonotone_baseRange' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.natCast_le_persistentBaseRange_iff_persistentOnset' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.scheduleOfModulus' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.scheduleOfModulus_le_persistentBaseRange' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.scheduleOfModulus_tendsto_atTop' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.modulusOfSchedule_spec' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.tendsto_zero_all_bases_iff_persistentBaseRange' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.absoluteNormal_iff_persistentExtremeBaseRange' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.absoluteNormal_iff_cappedExtremeRange_atTop' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.zero_radix_relation_of_lt_base' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.injective_radix_freq_of_two_mul_lt' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.integral_tensorTrigPoly_eq_const' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.integral_tensorTrigPoly_mul_eq_mul_const' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.integral_tensorTrigPoly_mul_factors' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.covariance_tensorTrigPoly_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.integral_ico_tensorTrigPoly_mul_factors' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.leading_power_resonance_inequality' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.fourier_of_jointUniform' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.scalar_normal_of_jointUniform' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.jointUniform_iff_scalar_normal' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.not_normalIn_rat' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.not_jointUniform_of_not_normal_comb' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.univariate_rat_image_collapse_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.jointUniform_rat_tuple_of_weyl' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.all_poly_normal_iff_jointUniform_powers' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.monomial_ne_const_add_mul_sq_sub' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.monomial_not_in_span_sq_sub' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.one_ne_monomial_mul_const_add_sq_sub' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.poly_not_in_span_inv' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase93Range.powers_normal_not_jointUniform_of_sq_sub_span' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Project-wide unit integration (`docs/data/lean-units.toml`, `lakefile.toml`, `Audit.lean`, declaration index, registry, and full-suite verification) is separate coordinator work. Cross-model or automated verification is not independent human peer review.
