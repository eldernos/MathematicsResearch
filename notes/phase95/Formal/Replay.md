# Hail Replay and Kernel Audit of Phase 95 Package H

**Kernel-verified.** Both Lean 4.36 modules below were compiled cleanly from scratch with fatal warnings (`-DwarningAsError=true`), replayed verbatim with `lake env leanchecker -v`, and audited exhaustively across every declaration (**500** total declarations, including **156** user-visible public declarations across **148** source-level public declarations plus all private and compiler-generated helpers) on **Hail** under `systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0` with `-j2` (never WSL, leaving all existing repository files, `Audit.lean`, `lakefile.toml`, `NormalityChecker.lean`, `NormalityChecker/Phase93*`, `NormalityChecker/Phase94*`, and `docs/data/lean-units.toml` untouched, and removing the temporary staging directory `~/p95-pkg-h` and temporary audit files `~/p95-h-*` immediately after verification).

- **Toolchain:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`
- **Worktree base commit:** `76e855a872779cce7d218b7ae7ef26040db4c1df`
- **Warnings / `sorry` / `native_decide` / non-standard axioms:** `0` / `0` / `0` / `0`

| Module | Git blob (`--no-filters`) | SHA-256 | Clean compile (`-j2`) | Declarations checked (public) | `-DwarningAsError=true` | `leanchecker -v` | Allowed axioms only |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| [`NormalityChecker.Phase95OrderIndex`](../../../NormalityChecker/Phase95OrderIndex.lean) | `490daba36a4734585fc7d75eef66392f7ee8e9d5` | `2b04ae1159d4e0672b87adb6adb6a91b22a5f6926aea006f179914ab71266673` | 45.73 s | 244 (73) | pass | pass | pass |
| [`NormalityChecker.Phase95Scheduler`](../../../NormalityChecker/Phase95Scheduler.lean) | `833b930560fcd96efaffdb199cb57cd684306dc3` | `0d63c896a9245f1c94ffc7fb3ff8238a729b8f9254ecd2c2e71f75fae7e62bbf` | 13.16 s | 256 (83) | pass | pass | pass |

All **500** declarations (**156** user-visible public declarations: **73** in `Phase95OrderIndex` and **83** in `Phase95Scheduler`, corresponding to **68** + **80** = **148** source-level public declarations) passed `Lean.collectAxioms` against `[propext, Classical.choice, Quot.sound]` (zero occurrences of `Lean.ofReduceBool` or `sorryAx`).

---

## Reproduction Commands (Hail)

From an isolated staging checkout on Hail at commit `76e855a872779cce7d218b7ae7ef26040db4c1df` with the repository's `.lake` dependencies built and the two `NormalityChecker/Phase95*.lean` files present, save the Lean audit block below as `../p95-h-audit.lean` with LF line endings and run inside a physical-RAM-capped user scope (`MemoryMax=10G`, `MemorySwapMax=0`, `-j2`):

```bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=2
rm -f .lake/build/lib/lean/NormalityChecker/Phase95*.olean \
      .lake/build/lib/lean/NormalityChecker/Phase95*.ilean
lake env lean --version
for m in OrderIndex Scheduler
do
  f=NormalityChecker/Phase95$m
  o=.lake/build/lib/lean/$f
  git hash-object --no-filters "$f.lean"
  sha256sum "$f.lean"
  systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0 \
    --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
    lake env lean -j2 -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
done
lake env leanchecker -v NormalityChecker.Phase95OrderIndex NormalityChecker.Phase95Scheduler
systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0 \
  --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
  lake env lean -j2 -DwarningAsError=true ../p95-h-audit.lean > ../p95-h-audit.log 2>&1
sha256sum ../p95-h-audit.lean ../p95-h-audit.log
```

The executed Hail verification exited with status `0`, producing:
- `p95-h-audit.lean` SHA-256: `190fcba6b78a41e406efd8c1d4539a7f13418a61da601d03cac9d751cde86e28`
- Raw `p95-h-audit.log` SHA-256 (reproducible Hail stdout/stderr of `lake env lean -j2 -DwarningAsError=true ../p95-h-audit.lean > ../p95-h-audit.log 2>&1` under `--quiet`): `142647fc32a7bade8f88f5c53122a8349226f542e02dcecfc657451775952372`
- Whitespace-normalized token-stream SHA-256 (`" ".join(s.split()) + "\n"` in UTF-8 LF): `c883ae0015e3e398a02669437d972e5567a82476e11d5ee289fd94f9e2436813` for `p95-h-audit.log` alone (`6,530` tokens: 3 count messages, 108 `#check` types, and 47 `#print axioms` dependency lines), and `7c885b731ce1305a05dd4dc26422974ab06bb165ebc06b7a4cf9c59841c8fb70` when prepended with the two `lake env leanchecker -v` stdout lines (`6,534` tokens, matching the combined block displayed below).

Temporary staging directory `~/p95-pkg-h` and `~/p95-h-*` were removed immediately after verification (`ls -ld ~/p95*` verified empty).

### Audit Script (`p95-h-audit.lean`)

```lean
import NormalityChecker.Phase95Scheduler
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut totalAll : Nat := 0
  let mut totalPub : Nat := 0
  for m in [`NormalityChecker.Phase95OrderIndex, `NormalityChecker.Phase95Scheduler] do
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

open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier
open NormalityChecker.Phase95Order Finset Filter MeasureTheory

#check @trialIndex
#check @persistentTrialIndex
#check @passingPrefixLen
#check @extremeTrialIndex
#check @starTrialIndex
#check @persistentExtremeTrialIndex
#check @persistentStarTrialIndex
#check @naturalBaseList
#check @natCast_lt_trialIndex_iff
#check @trialIndex_le_natCast_iff
#check @natCast_lt_persistentTrialIndex_iff
#check @four_trialIndices_chain
#check @trialIndex_naturalBaseList_add_one
#check @persistentTrialIndex_naturalBaseList_add_one
#check @passingPrefixLen_naturalBaseList_add_one
#check @index_vs_base_vs_running_max_control
#check @card_retained_large_bases_ge
#check @one_nonzero_row_abs_ge_pow
#check @IsNearBasePair
#check @nearPairFinset
#check @smallerNearPartners
#check @nearPartnerConstant
#check @isNearBasePair_comm
#check @isNearBasePair_self
#check @oriented_near_pair_leading_bounds
#check @partnerCenter
#check @partnerCenter_pos_and_pow
#check @abs_width_of_ratio_bound
#check @oriented_partner_abs_width_le
#check @oriented_partner_pair_diameter_le
#check @card_smallerNearPartners_le
#check @card_nearPairFinset_eq_two_sum_sub
#check @card_nearPairFinset_le
#check @reversePartnerInt
#check @reversePartnerSet
#check @reverse_larger_partners_exponential
#check @reverse_larger_partners_j10_exceeds_cap
#check @concrete_near_pair_witness_controls
#check @retainedUpperPoly
#check @retainedUpperL1
#check @norm_integral_retainedUpperPoly_sub_const_le
#check @abs_covariance_retainedUpperPoly_far_le
#check @covariance_retainedUpperPoly_near_le
#check @normalized_variance_retainedUpperSum_le
#check @card_strict_star_failures_ge_of_sum_ge
#check @ae_subexponential_orderFree_lower_trialIndex_law
#check @UpperTaperTestHypothesis
#check @ae_subexponential_orderFree_twoSided_trialIndex_law

#check @leastUnusedBase
#check @leastUnusedBase_spec
#check @schedStep
#check @schedPrefix
#check @schedSet
#check @schedOutput
#check @isFillerStep
#check @fillerCount
#check @schedPrefix_length_and_nodup
#check @schedOutput_injective
#check @schedOutput_fresh_and_reused_branches
#check @filler_coverage_icc
#check @surjective_schedOutput_of_unbounded_fillers
#check @odd_blank_fillerCount_and_inverse_bound
#check @schedOutput_le_cap
#check @cap_feasibility_lower_bound
#check @intCeilRoot
#check @intCeilRoot_spec
#check @singleDeadlines
#check @singleDeadlines_properties
#check @singleDeadlines_eq_sup_and_running_max
#check @singleStreamReq
#check @singlePolySched
#check @singlePolySched_master
#check @trialIndex_singlePolySched_le_deadline
#check @twoVal
#check @twoVal_pow_two_mul_odd
#check @nextStreamSlot
#check @multiDeadlines
#check @multiDeadlines_properties
#check @multiStreamReq
#check @multiPolySched
#check @multiPolySched_master
#check @necessary_cost_comparison
#check @reused_target_17_17_d2_control
#check @starDiscrepancy_ge_of_concentrated_tail
#check @starDiscrepancy_ge_of_stage_concentration
#check @rat_tol_lt_concentration_bound_iff
#check @strict_star_failure_and_trialIndex_of_stage_concentration
#check @b1StageReq
#check @b1StageSched
#check @b1StageSched_master
#check @zeroth_charge_19_div_24_and_equality_controls
#check @laurentUnitℤ
#check @laurentSumVecℤ
#check @laurentUnitℚ
#check @laurentSumVecℚ
#check @laurent_support_equiv_int
#check @laurent_support_equiv_rat
#check @laurentSumVecℚ_not_affine_of_two_le_card
#check @IsEligiblePowerFamily
#check @minimalExclusions
#check @prescribedExclusions
#check @minimalExclusions_spec
#check @ineligible_iff_hits_prescribed_laurent_spaces
#check @c1_triple_1_2_3_control
#check @c1_five_exponent_overlap_span_contrast
#check @not_jointUniform_zpow_of_excluded_subset
#check @not_jointUniform_zpow_of_zero_exp
#check @not_jointUniform_zpow_of_duplicate_exp

#print axioms four_trialIndices_chain
#print axioms trialIndex_naturalBaseList_add_one
#print axioms passingPrefixLen_naturalBaseList_add_one
#print axioms index_vs_base_vs_running_max_control
#print axioms card_retained_large_bases_ge
#print axioms one_nonzero_row_abs_ge_pow
#print axioms oriented_near_pair_leading_bounds
#print axioms abs_width_of_ratio_bound
#print axioms oriented_partner_abs_width_le
#print axioms oriented_partner_pair_diameter_le
#print axioms card_smallerNearPartners_le
#print axioms card_nearPairFinset_eq_two_sum_sub
#print axioms card_nearPairFinset_le
#print axioms reverse_larger_partners_exponential
#print axioms reverse_larger_partners_j10_exceeds_cap
#print axioms concrete_near_pair_witness_controls
#print axioms abs_covariance_retainedUpperPoly_far_le
#print axioms normalized_variance_retainedUpperSum_le
#print axioms card_strict_star_failures_ge_of_sum_ge
#print axioms ae_subexponential_orderFree_lower_trialIndex_law
#print axioms ae_subexponential_orderFree_twoSided_trialIndex_law
#print axioms leastUnusedBase_spec
#print axioms schedOutput_injective
#print axioms schedOutput_fresh_and_reused_branches
#print axioms filler_coverage_icc
#print axioms odd_blank_fillerCount_and_inverse_bound
#print axioms cap_feasibility_lower_bound
#print axioms singlePolySched_master
#print axioms trialIndex_singlePolySched_le_deadline
#print axioms multiPolySched_master
#print axioms necessary_cost_comparison
#print axioms reused_target_17_17_d2_control
#print axioms starDiscrepancy_ge_of_concentrated_tail
#print axioms rat_tol_lt_concentration_bound_iff
#print axioms strict_star_failure_and_trialIndex_of_stage_concentration
#print axioms b1StageSched_master
#print axioms zeroth_charge_19_div_24_and_equality_controls
#print axioms laurent_support_equiv_int
#print axioms laurent_support_equiv_rat
#print axioms laurentSumVecℚ_not_affine_of_two_le_card
#print axioms minimalExclusions_spec
#print axioms ineligible_iff_hits_prescribed_laurent_spaces
#print axioms c1_triple_1_2_3_control
#print axioms c1_five_exponent_overlap_span_contrast
#print axioms not_jointUniform_zpow_of_excluded_subset
#print axioms not_jointUniform_zpow_of_zero_exp
#print axioms not_jointUniform_zpow_of_duplicate_exp
```

---

## Hail `leanchecker -v`, `#check` Types, and `#print axioms` Transcript

The combined transcript below prepends the two `lake env leanchecker -v` stdout lines to the output of `p95-h-audit.lean`, compacting blank lines and wrapping each `#print axioms` dependency list onto a single line. It preserves the exact whitespace-normalized token stream (`" ".join(s.split()) + "\n"`, `6,534` tokens, SHA-256 `7c885b731ce1305a05dd4dc26422974ab06bb165ebc06b7a4cf9c59841c8fb70`; without the two `leanchecker -v` lines, `6,530` tokens, SHA-256 `c883ae0015e3e398a02669437d972e5567a82476e11d5ee289fd94f9e2436813`, matching raw Hail `p95-h-audit.log` SHA-256 `142647fc32a7bade8f88f5c53122a8349226f542e02dcecfc657451775952372`).

```text
replaying NormalityChecker.Phase95Scheduler
replaying NormalityChecker.Phase95OrderIndex

Checked 244 declarations (73 user-visible public) in NormalityChecker.Phase95OrderIndex.
Checked 256 declarations (83 user-visible public) in NormalityChecker.Phase95Scheduler.
Total declarations checked across both modules: 500 (156 user-visible public).
trialIndex : (ℕ → ℕ → ℝ) → (ℕ → ℕ) → ℕ → ℝ → ℕ∞
persistentTrialIndex : (ℕ → ℕ → ℝ) → (ℕ → ℕ) → ℕ → ℝ → ℕ∞
passingPrefixLen : ℕ∞ → ℕ∞
extremeTrialIndex : (ℕ → ℕ) → ℝ → ℕ → ℝ → ℕ∞
starTrialIndex : (ℕ → ℕ) → ℝ → ℕ → ℝ → ℕ∞
persistentExtremeTrialIndex : (ℕ → ℕ) → ℝ → ℕ → ℝ → ℕ∞
persistentStarTrialIndex : (ℕ → ℕ) → ℝ → ℕ → ℝ → ℕ∞
naturalBaseList : ℕ → ℕ
natCast_lt_trialIndex_iff : ∀ (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N M : ℕ) (ε : ℝ),
  ↑M < trialIndex D L N ε ↔ ∀ (j : ℕ), 1 ≤ j → j ≤ M → D N (L j) ≤ ε
trialIndex_le_natCast_iff : ∀ (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N M : ℕ) (ε : ℝ),
  trialIndex D L N ε ≤ ↑M ↔ ∃ j, 1 ≤ j ∧ j ≤ M ∧ ε < D N (L j)
natCast_lt_persistentTrialIndex_iff : ∀ (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N M : ℕ) (ε : ℝ),
  ↑M < persistentTrialIndex D L N ε ↔ ∀ (j : ℕ), 1 ≤ j → j ≤ M → ∀ n ≥ N, D n (L j) ≤ ε
four_trialIndices_chain : ∀ (L : ℕ → ℕ) (x : ℝ) (N : ℕ) (ε : ℝ),
  persistentExtremeTrialIndex L x N ε ≤ extremeTrialIndex L x N ε ∧
    persistentExtremeTrialIndex L x N ε ≤ persistentStarTrialIndex L x N ε ∧
      extremeTrialIndex L x N ε ≤ starTrialIndex L x N ε ∧ persistentStarTrialIndex L x N ε ≤ starTrialIndex L x N ε
trialIndex_naturalBaseList_add_one : ∀ (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ),
  trialIndex D naturalBaseList N ε + 1 = firstBadBase D N ε
persistentTrialIndex_naturalBaseList_add_one : ∀ (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ),
  persistentTrialIndex D naturalBaseList N ε + 1 = persistentFirstBadBase D N ε
passingPrefixLen_naturalBaseList_add_one : ∀ (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ),
  passingPrefixLen (trialIndex D naturalBaseList N ε) + 1 = baseRange D N ε
index_vs_base_vs_running_max_control : ∃ L D,
  (∀ (i j : ℕ), 1 ≤ i → 1 ≤ j → L i = L j → i = j) ∧
    (∀ (j : ℕ), 1 ≤ j → 2 ≤ L j) ∧
      trialIndex D L 1 (1 / 2) = 2 ∧ passingPrefixLen (trialIndex D L 1 (1 / 2)) = 1 ∧ L 2 = 3 ∧ (Icc 1 2).sup L = 100
@card_retained_large_bases_ge : ∀ {L : ℕ → ℕ} {M : ℕ},
  Set.InjOn L ↑(Icc 1 M) →
    (∀ j ∈ Icc 1 M, 2 ≤ L j) →
      have P := image L (Icc 1 M);
      have B := {b ∈ P | M / 2 ≤ b};
      (∀ b ∈ B, M / 2 ≤ b ∧ 2 ≤ b) ∧ M - M / 2 ≤ #B ∧ ↑M / 2 ≤ ↑(#B) ∧ (4 ≤ M → M - M / 2 + 2 ≤ #B)
@one_nonzero_row_abs_ge_pow : ∀ {s r K H b c : ℕ},
  K < H →
    2 ≤ H →
      1 ≤ s →
        H ≤ b →
          H ≤ c →
            ∀ {h l : Fin r → ℤ},
              h ∈ freqBox r K →
                l ∈ freqBox r K →
                  h ≠ 0 ∧ l = 0 ∨ h = 0 ∧ l ≠ 0 →
                    ↑H ^ s ≤ |shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| ∧
                      ↑H ^ (s - 1) < |shiftedRadixFreq s r b h + shiftedRadixFreq s r c l|
IsNearBasePair : ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → Prop
nearPairFinset : ℕ → ℕ → ℕ → ℕ → Finset ℕ → Finset (ℕ × ℕ)
smallerNearPartners : ℕ → ℕ → ℕ → ℕ → Finset ℕ → ℕ → Finset ℕ
nearPartnerConstant : ℕ → ℕ
@isNearBasePair_comm : ∀ {s r K H b c : ℕ}, IsNearBasePair s r K H b c ↔ IsNearBasePair s r K H c b
@isNearBasePair_self : ∀ {s r K H b : ℕ}, 1 ≤ r → 1 ≤ K → 1 ≤ H → IsNearBasePair s r K H b b
@oriented_near_pair_leading_bounds : ∀ {s r K H b c : ℕ},
  1 ≤ K →
    4 * K + 2 ≤ H →
      1 ≤ s →
        H ≤ c →
          c ≤ b →
            ∀ {h l : Fin r → ℤ},
              h ∈ freqBox r K →
                l ∈ freqBox r K →
                  h ≠ 0 →
                    l ≠ 0 →
                      |shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| < ↑H ^ (s - 1) →
                        ∃ i_off j_off,
                          h i_off ≠ 0 ∧
                            (∀ (m : Fin r), i_off < m → h m = 0) ∧
                              l j_off ≠ 0 ∧
                                (∀ (m : Fin r), j_off < m → l m = 0) ∧
                                  h i_off * l j_off < 0 ∧
                                    1 ≤ (h i_off).natAbs ∧
                                      (h i_off).natAbs ≤ K ∧
                                        1 ≤ (l j_off).natAbs ∧
                                          (l j_off).natAbs ≤ K ∧
                                            2 * ↑c * ↑H ^ (s - 1) ≤ ↑b ^ (s + ↑i_off) + ↑c ^ (s + ↑j_off) ∧
                                              |↑(h i_off).natAbs * ↑b ^ (s + ↑i_off) -
                                                      ↑(l j_off).natAbs * ↑c ^ (s + ↑j_off)| ≤
                                                  2 * ↑K / (↑c - 1) * (↑b ^ (s + ↑i_off) + ↑c ^ (s + ↑j_off)) ∧
                                                |↑(h i_off).natAbs * ↑b ^ (s + ↑i_off) -
                                                        ↑(l j_off).natAbs * ↑c ^ (s + ↑j_off)| ≤
                                                    2 * ↑K / (↑c - 1) *
                                                      (↑(h i_off).natAbs * ↑b ^ (s + ↑i_off) +
                                                        ↑(l j_off).natAbs * ↑c ^ (s + ↑j_off)) ∧
                                                  |↑(h i_off).natAbs * ↑b ^ (s + ↑i_off) -
                                                          ↑(l j_off).natAbs * ↑c ^ (s + ↑j_off)| *
                                                      (↑c - 1) ≤
                                                    8 * ↑K *
                                                      min (↑(h i_off).natAbs * ↑b ^ (s + ↑i_off))
                                                        (↑(l j_off).natAbs * ↑c ^ (s + ↑j_off))
partnerCenter : ℕ → ℕ → ℕ → ℕ → ℕ → ℝ
@partnerCenter_pos_and_pow : ∀ {b i j u v : ℕ},
  1 ≤ b → 1 ≤ j → 1 ≤ u → 1 ≤ v → 0 < partnerCenter b i j u v ∧ ↑v * partnerCenter b i j u v ^ j = ↑u * ↑b ^ i
@abs_width_of_ratio_bound : ∀ {K c j v : ℕ} {X z : ℝ},
  1 ≤ j →
    2 ≤ c →
      1 ≤ v →
        0 < z →
          ↑v * z ^ j = X →
            |X - ↑v * ↑c ^ j| * (↑c - 1) ≤ 8 * ↑K * min X (↑v * ↑c ^ j) →
              ↑j * |z - ↑c| ≤ 8 * ↑K * ↑c / (↑c - 1) ∧ ↑j * |z - ↑c| ≤ 16 * ↑K ∧ |z - ↑c| ≤ 16 * ↑K / ↑j
@oriented_partner_abs_width_le : ∀ {s r K H b c : ℕ},
  1 ≤ K →
    4 * K + 2 ≤ H →
      1 ≤ s →
        H ≤ c →
          c ≤ b →
            ∀ {h l : Fin r → ℤ},
              h ∈ freqBox r K →
                l ∈ freqBox r K →
                  h ≠ 0 →
                    l ≠ 0 →
                      |shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| < ↑H ^ (s - 1) →
                        ∃ i_off j_off u v,
                          1 ≤ u ∧
                            u ≤ K ∧
                              1 ≤ v ∧
                                v ≤ K ∧
                                  ↑(s + ↑j_off) * |partnerCenter b (s + ↑i_off) (s + ↑j_off) u v - ↑c| ≤ 16 * ↑K ∧
                                    |partnerCenter b (s + ↑i_off) (s + ↑j_off) u v - ↑c| ≤ 16 * ↑K / ↑(s + ↑j_off) ∧
                                      ↑v * max 0 (↑(s + ↑j_off) * ↑c - 16 * ↑K) ^ (s + ↑j_off) ≤
                                          ↑u * ↑b ^ (s + ↑i_off) * ↑(s + ↑j_off) ^ (s + ↑j_off) ∧
                                        ↑u * ↑b ^ (s + ↑i_off) * ↑(s + ↑j_off) ^ (s + ↑j_off) ≤
                                          ↑v * (↑(s + ↑j_off) * ↑c + 16 * ↑K) ^ (s + ↑j_off)
@oriented_partner_pair_diameter_le : ∀ {K j c₁ c₂ : ℕ} {z : ℝ},
  c₁ ≤ c₂ → ↑j * |z - ↑c₁| ≤ 16 * ↑K → ↑j * |z - ↑c₂| ≤ 16 * ↑K → j * (c₂ - c₁) ≤ 32 * K
@card_smallerNearPartners_le : ∀ {s r K H : ℕ},
  1 ≤ K →
    4 * K + 2 ≤ H →
      1 ≤ s →
        ∀ (B : Finset ℕ),
          (∀ c ∈ B, H ≤ c) →
            ∀ {b : ℕ},
              H ≤ b →
                #(smallerNearPartners s r K H B b) ≤ (1 + 32 * K) * K ^ 2 * r ^ 2 ∧
                  #(smallerNearPartners s r K H B b) ≤ nearPartnerConstant K * r ^ 2
@card_nearPairFinset_eq_two_sum_sub : ∀ {s r K H : ℕ},
  1 ≤ r →
    1 ≤ K →
      1 ≤ H →
        ∀ (B : Finset ℕ),
          #(nearPairFinset s r K H B) + #B = 2 * ∑ b ∈ B, #(smallerNearPartners s r K H B b) ∧
            #(nearPairFinset s r K H B) = 2 * ∑ b ∈ B, #(smallerNearPartners s r K H B b) - #B
@card_nearPairFinset_le : ∀ {s r N K H : ℕ},
  1 ≤ K →
    4 * K + 2 ≤ H →
      1 ≤ s →
        1 ≤ r →
          s + r ≤ N →
            ∀ (B : Finset ℕ),
              (∀ b ∈ B, H ≤ b) →
                #(nearPairFinset s r K H B) ≤ 2 * nearPartnerConstant K * #B * r ^ 2 ∧
                  #(nearPairFinset s r K H B) ≤ 2 * ((1 + 64 * K) * K ^ 2) * #B * N ^ 2
reversePartnerInt : (j : ℕ) → (Fin (j - 1) → ℤ) → ℤ
reversePartnerSet : ℕ → Finset ℕ
@reverse_larger_partners_exponential : ∀ {j : ℕ},
  2 ≤ j →
    #(reversePartnerSet j) = 3 ^ (j - 1) ∧
      ∀ b ∈ reversePartnerSet j,
        10 < b ∧
          IsNearBasePair 1 j 1 10 b 10 ∧
            ∃ h ∈ freqBox j 1,
              ∃ l ∈ freqBox j 1, h ≠ 0 ∧ l ≠ 0 ∧ shiftedRadixFreq 1 j b h + shiftedRadixFreq 1 j 10 l = 0
reverse_larger_partners_j10_exceeds_cap : #(reversePartnerSet 10) = 19683 ∧
  nearPartnerConstant 1 * 11 ^ 2 = 7865 ∧
    nearPartnerConstant 1 * 11 ^ 2 < #(reversePartnerSet 10) ∧
      ∀ b ∈ reversePartnerSet 10, 10 < b ∧ IsNearBasePair 1 10 1 10 b 10
concrete_near_pair_witness_controls : IsNearBasePair 2 3 1 6 16 8 ∧
  IsNearBasePair 3 2 1 6 11 6 ∧
    (¬∃ h ∈ freqBox 2 1, ∃ l ∈ freqBox 2 1, h ≠ 0 ∧ l ≠ 0 ∧ shiftedRadixFreq 3 2 11 h + shiftedRadixFreq 3 2 6 l = 0) ∧
      (shiftedRadixFreq 2 2 11 ![-1, 1] + shiftedRadixFreq 2 2 10 ![-2, -1] = 10 ^ (2 - 1) ∧
          ¬|shiftedRadixFreq 2 2 11 ![-1, 1] + shiftedRadixFreq 2 2 10 ![-2, -1]| < 10 ^ (2 - 1)) ∧
        shiftedRadixFreq 0 1 6 ![1] + shiftedRadixFreq 0 1 100 ![-1] = 0 ∧
          6 ≤ |shiftedRadixFreq 2 1 6 ![1] + shiftedRadixFreq 2 1 100 ![-1]|
retainedUpperPoly : ℕ → (r : ℕ) → ℕ → ℕ → ((Fin r → ℤ) → ℂ) → ℝ → ℂ
retainedUpperL1 : (r : ℕ) → ℕ → ((Fin r → ℤ) → ℂ) → ℝ
norm_integral_retainedUpperPoly_sub_const_le : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {s r K H b : ℕ},
  K < H →
    1 ≤ s →
      H ≤ b →
        ∀ (α : (Fin r → ℤ) → ℂ) {T_L : ℝ},
          0 ≤ T_L →
            (∀ (ξ : ℤ), ↑H ^ (s - 1) ≤ |ξ| → ξ ≠ 0 → ‖Phase94Fourier.fourierCoeff μ ξ‖ ≤ T_L) →
              ‖∫ (x : ℝ), retainedUpperPoly s r K b α x ∂μ - α 0‖ ≤ retainedUpperL1 r K α * T_L ∧
                |∫ (x : ℝ), (retainedUpperPoly s r K b α x).re ∂μ - (α 0).re| ≤ retainedUpperL1 r K α * T_L
abs_covariance_retainedUpperPoly_far_le : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {s r K H b c : ℕ},
  K < H →
    2 ≤ H →
      1 ≤ s →
        H ≤ b →
          H ≤ c →
            ¬IsNearBasePair s r K H b c →
              ∀ {α : (Fin r → ℤ) → ℂ} {T_L E : ℝ},
                (∀ (x : ℝ), (retainedUpperPoly s r K b α x).im = 0) →
                  (∀ (x : ℝ), (retainedUpperPoly s r K c α x).im = 0) →
                    (∀ (x : ℝ), 0 ≤ (retainedUpperPoly s r K b α x).re ∧ (retainedUpperPoly s r K b α x).re ≤ 1) →
                      (∀ (x : ℝ), 0 ≤ (retainedUpperPoly s r K c α x).re ∧ (retainedUpperPoly s r K c α x).re ≤ 1) →
                        (α 0).im = 0 →
                          0 ≤ (α 0).re ∧ (α 0).re ≤ 1 →
                            0 ≤ T_L →
                              retainedUpperL1 r K α * T_L ≤ E →
                                retainedUpperL1 r K α ^ 2 * T_L ≤ E →
                                  (∀ (ξ : ℤ), ↑H ^ (s - 1) ≤ |ξ| → ξ ≠ 0 → ‖Phase94Fourier.fourierCoeff μ ξ‖ ≤ T_L) →
                                    |∫ (x : ℝ),
                                              (retainedUpperPoly s r K b α x).re *
                                                (retainedUpperPoly s r K c α x).re ∂μ -
                                            (α 0).re ^ 2| ≤
                                        E ∧
                                      |∫ (x : ℝ),
                                              (retainedUpperPoly s r K b α x).re *
                                                (retainedUpperPoly s r K c α x).re ∂μ -
                                            (∫ (x : ℝ), (retainedUpperPoly s r K b α x).re ∂μ) *
                                              ∫ (x : ℝ), (retainedUpperPoly s r K c α x).re ∂μ| ≤
                                        3 * E
covariance_retainedUpperPoly_near_le : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {W_b W_c : ℝ → ℝ} {a E : ℝ},
  Integrable W_b μ →
    Integrable W_c μ →
      Integrable (fun x => W_b x * W_c x) μ →
        (∀ (x : ℝ), 0 ≤ W_b x ∧ W_b x ≤ 1) →
          (∀ (x : ℝ), 0 ≤ W_c x ∧ W_c x ≤ 1) →
            |∫ (x : ℝ), W_b x ∂μ - a| ≤ E →
              E ≤ a / 4 → ∫ (x : ℝ), W_b x * W_c x ∂μ - (∫ (x : ℝ), W_b x ∂μ) * ∫ (x : ℝ), W_c x ∂μ ≤ 5 * a / 4
normalized_variance_retainedUpperSum_le : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {s r N K H : ℕ},
  1 ≤ K →
    4 * K + 2 ≤ H →
      1 ≤ s →
        1 ≤ r →
          s + r ≤ N →
            ∀ {B : Finset ℕ},
              B.Nonempty →
                (∀ b ∈ B, H ≤ b) →
                  ∀ {α : (Fin r → ℤ) → ℂ} {T_L E : ℝ},
                    (∀ b ∈ B, ∀ (x : ℝ), (retainedUpperPoly s r K b α x).im = 0) →
                      (∀ b ∈ B,
                          ∀ (x : ℝ), 0 ≤ (retainedUpperPoly s r K b α x).re ∧ (retainedUpperPoly s r K b α x).re ≤ 1) →
                        (α 0).im = 0 →
                          0 < (α 0).re →
                            (α 0).re ≤ 1 →
                              0 ≤ T_L →
                                0 ≤ E →
                                  E ≤ (α 0).re / 4 →
                                    retainedUpperL1 r K α * T_L ≤ E →
                                      retainedUpperL1 r K α ^ 2 * T_L ≤ E →
                                        (∀ (ξ : ℤ),
                                            ↑H ^ (s - 1) ≤ |ξ| → ξ ≠ 0 → ‖Phase94Fourier.fourierCoeff μ ξ‖ ≤ T_L) →
                                          have W := fun b x => (retainedUpperPoly s r K b α x).re;
                                          have S := fun x => ∑ b ∈ B, W b x;
                                          have m := ↑(#B);
                                          have a := (α 0).re;
                                          have meanS := ∫ (x : ℝ), S x ∂μ;
                                          have varS := ∫ (x : ℝ), (S x - meanS) ^ 2 ∂μ;
                                          3 / 4 * m * a ≤ meanS ∧
                                            varS / meanS ^ 2 ≤
                                                40 * ↑(nearPartnerConstant K) * ↑N ^ 2 / (9 * m * a) +
                                                  16 * E / (3 * a ^ 2) ∧
                                              (μ {x | S x < m * a / 2}).toReal ≤
                                                40 * ↑(nearPartnerConstant K) * ↑N ^ 2 / (m * a) + 48 * E / a ^ 2
@card_strict_star_failures_ge_of_sum_ge : ∀ {B : Finset ℕ} {W : ℕ → ℝ} {x ε a L_pass : ℝ} {N : ℕ},
  (∀ b ∈ B, W b ≤ 1) →
    (∀ b ∈ B, starDiscrepancy b x N ≤ ε → W b ≤ L_pass) →
      ↑(#B) * a / 2 ≤ ∑ b ∈ B, W b →
        (B.Nonempty → L_pass < a / 2 → ∃ b ∈ B, ε < starDiscrepancy b x N) ∧
          (0 ≤ L_pass → L_pass ≤ a / 6 → ↑(#B) * a / 3 ≤ ↑(#({b ∈ B | ε < starDiscrepancy b x N})))
ae_subexponential_orderFree_lower_trialIndex_law : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ],
  (∀ (A : ℝ),
      0 < A →
        ∃ H_A, 1 ≤ H_A ∧ ∀ (h : ℤ), H_A ≤ |↑h| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * √(Real.log |↑h|))) →
    ∀ (L : ℕ → ℕ),
      (∀ (j : ℕ), 1 ≤ j → 2 ≤ L j) →
        ∃ Ω,
          MeasurableSet Ω ∧
            μ Ω = 1 ∧
              ∀ x ∈ Ω,
                AbsoluteNormal x ∧
                  ∀ ε ∈ Set.Ioo 0 1,
                    (∀ (lam : ℝ),
                        0 < lam →
                          lam < bernoulliRateI ε →
                            (∀ᶠ (N : ℕ) in atTop, ↑⌈Real.exp (lam * ↑N)⌉₊ < persistentExtremeTrialIndex L x N ε) ∧
                              (∀ᶠ (N : ℕ) in atTop, ↑⌈Real.exp (lam * ↑N)⌉₊ < extremeTrialIndex L x N ε) ∧
                                (∀ᶠ (N : ℕ) in atTop, ↑⌈Real.exp (lam * ↑N)⌉₊ < persistentStarTrialIndex L x N ε) ∧
                                  ∀ᶠ (N : ℕ) in atTop, ↑⌈Real.exp (lam * ↑N)⌉₊ < starTrialIndex L x N ε) ∧
                      ↑(bernoulliRateI ε) ≤ liminf (scaledLogRange fun N => persistentExtremeTrialIndex L x N ε) atTop ∧
                        ↑(bernoulliRateI ε) ≤ liminf (scaledLogRange fun N => extremeTrialIndex L x N ε) atTop ∧
                          ↑(bernoulliRateI ε) ≤
                              liminf (scaledLogRange fun N => persistentStarTrialIndex L x N ε) atTop ∧
                            ↑(bernoulliRateI ε) ≤ liminf (scaledLogRange fun N => starTrialIndex L x N ε) atTop
UpperTaperTestHypothesis : ℝ → ℝ → ℝ → Prop
ae_subexponential_orderFree_twoSided_trialIndex_law : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ],
  (∀ (A : ℝ),
      0 < A →
        ∃ H_A, 1 ≤ H_A ∧ ∀ (h : ℤ), H_A ≤ |↑h| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * √(Real.log |↑h|))) →
    (∀ (r q q' : ℚ), 0 < ↑r → ↑r < 1 → bernoulliRateI ↑r < ↑q' → ↑q' < ↑q → UpperTaperTestHypothesis ↑r ↑q ↑q') →
      ∀ (L : ℕ → ℕ),
        (∀ (i j : ℕ), 1 ≤ i → 1 ≤ j → L i = L j → i = j) →
          (∀ (j : ℕ), 1 ≤ j → 2 ≤ L j) →
            ∃ Ω,
              MeasurableSet Ω ∧
                μ Ω = 1 ∧
                  ∀ x ∈ Ω,
                    AbsoluteNormal x ∧
                      ∀ ε ∈ Set.Ioo 0 1,
                        Tendsto (scaledLogRange fun N => persistentExtremeTrialIndex L x N ε) atTop
                            (nhds ↑(bernoulliRateI ε)) ∧
                          Tendsto (scaledLogRange fun N => extremeTrialIndex L x N ε) atTop (nhds ↑(bernoulliRateI ε)) ∧
                            Tendsto (scaledLogRange fun N => persistentStarTrialIndex L x N ε) atTop
                                (nhds ↑(bernoulliRateI ε)) ∧
                              Tendsto (scaledLogRange fun N => starTrialIndex L x N ε) atTop (nhds ↑(bernoulliRateI ε))
leastUnusedBase : Finset ℕ → ℕ
leastUnusedBase_spec : ∀ (S : Finset ℕ),
  2 ≤ leastUnusedBase S ∧
    leastUnusedBase S ≤ #S + 2 ∧ leastUnusedBase S ∉ S ∧ ∀ (b : ℕ), 2 ≤ b → b < leastUnusedBase S → b ∈ S
schedStep : (ℕ → Option ℕ) → ℕ → Finset ℕ → ℕ
schedPrefix : (ℕ → Option ℕ) → ℕ → List ℕ
schedSet : (ℕ → Option ℕ) → ℕ → Finset ℕ
schedOutput : (ℕ → Option ℕ) → ℕ → ℕ
isFillerStep : (ℕ → Option ℕ) → ℕ → Bool
fillerCount : (ℕ → Option ℕ) → ℕ → ℕ
schedPrefix_length_and_nodup : ∀ (q : ℕ → Option ℕ) (j : ℕ), (schedPrefix q j).length = j ∧ (schedPrefix q j).Nodup
schedOutput_injective : ∀ (q : ℕ → Option ℕ) {i j : ℕ}, 1 ≤ i → 1 ≤ j → schedOutput q i = schedOutput q j → i = j
schedOutput_fresh_and_reused_branches : ∀ (q : ℕ → Option ℕ) {j t : ℕ},
  1 ≤ j →
    q j = some t →
      2 ≤ t →
        ((t ∉ schedSet q (j - 1) → schedOutput q j = t ∧ isFillerStep q j = false) ∧
            (t ∈ schedSet q (j - 1) →
              schedOutput q j = leastUnusedBase (schedSet q (j - 1)) ∧ schedOutput q j ≠ t ∧ isFillerStep q j = true)) ∧
          t ∈ schedSet q j ∧ ∃ pos, 1 ≤ pos ∧ pos ≤ j ∧ schedOutput q pos = t
filler_coverage_icc : ∀ (q : ℕ → Option ℕ) (j : ℕ), Icc 2 (fillerCount q j + 1) ⊆ schedSet q j
surjective_schedOutput_of_unbounded_fillers : ∀ (q : ℕ → Option ℕ),
  (∀ (h : ℕ), ∃ j, h ≤ fillerCount q j) → ∀ (b : ℕ), 2 ≤ b → ∃! pos, 1 ≤ pos ∧ schedOutput q pos = b
odd_blank_fillerCount_and_inverse_bound : ∀ (q : ℕ → Option ℕ),
  (∀ (m : ℕ), q (2 * m + 1) = none) →
    (∀ (j : ℕ), (j + 1) / 2 ≤ fillerCount q j) ∧
      ∀ (b : ℕ), 2 ≤ b → b ∈ schedSet q (2 * (b - 1)) ∧ ∃! pos, 1 ≤ pos ∧ schedOutput q pos = b ∧ pos ≤ 2 * (b - 1)
schedOutput_le_cap : ∀ (q : ℕ → Option ℕ) (g : ℕ → ℕ),
  (∀ (j : ℕ), 1 ≤ j → j + 1 ≤ g j) →
    (∀ (j t : ℕ), 1 ≤ j → q j = some t → 2 ≤ t → t ≤ g j) → ∀ (j : ℕ), 1 ≤ j → schedOutput q j ≤ g j
@cap_feasibility_lower_bound : ∀ {L : ℕ → ℕ},
  (∀ (i j : ℕ), 1 ≤ i → 1 ≤ j → L i = L j → i = j) →
    (∀ (j : ℕ), 1 ≤ j → 2 ≤ L j) →
      (∀ (j : ℕ), 1 ≤ j → ∃ i ∈ Icc 1 j, j + 1 ≤ L i) ∧
        (∀ (g : ℕ → ℕ),
            (∀ (i j : ℕ), 1 ≤ i → i ≤ j → g i ≤ g j) →
              (∀ (j : ℕ), 1 ≤ j → L j ≤ g j) → ∀ (j : ℕ), 1 ≤ j → j + 1 ≤ g j) ∧
          ∀ (C : ℝ) (d : ℕ), C < 2 → ¬∀ (j : ℕ), 1 ≤ j → ↑(L j) ≤ C * ↑j ^ d
intCeilRoot : ℕ → ℕ → ℕ
@intCeilRoot_spec : ∀ {d t : ℕ},
  1 ≤ d → 1 ≤ t → 1 ≤ intCeilRoot d t ∧ t ≤ intCeilRoot d t ^ d ∧ (intCeilRoot d t - 1) ^ d < t
singleDeadlines : ℕ → (ℕ → ℕ) → ℕ → ℕ
singleDeadlines_properties : ∀ (d : ℕ) (targets : ℕ → ℕ) (N : ℕ),
  2 ∣ singleDeadlines d targets N ∧
    2 * N ≤ singleDeadlines d targets N ∧
      singleDeadlines d targets N + 2 ≤ singleDeadlines d targets (N + 1) ∧
        (1 ≤ d → 1 ≤ N → 1 ≤ targets N → targets N ≤ (singleDeadlines d targets N / 2) ^ d)
singleDeadlines_eq_sup_and_running_max : ∀ (d : ℕ) (targets : ℕ → ℕ) {N : ℕ},
  1 ≤ N →
    (∀ i ∈ Icc 1 N, 1 ≤ intCeilRoot d (targets i)) →
      (singleDeadlines d targets N = (Icc 1 N).sup fun i => 2 * intCeilRoot d (targets i) + 2 * (N - i)) ∧
        singleDeadlines d targets N ≤ 2 * N + 2 * (Icc 1 N).sup fun i => intCeilRoot d (targets i)
singleStreamReq : ℕ → (ℕ → ℕ) → ℕ → Option ℕ
singlePolySched : ℕ → (ℕ → ℕ) → ℕ → ℕ
@singlePolySched_master : ∀ {d : ℕ},
  1 ≤ d →
    ∀ (targets : ℕ → ℕ),
      (∀ (N : ℕ), 1 ≤ N → 2 ≤ targets N) →
        (∀ (j : ℕ), 1 ≤ j → 2 ≤ singlePolySched d targets j) ∧
          (∀ (i j : ℕ), 1 ≤ i → 1 ≤ j → singlePolySched d targets i = singlePolySched d targets j → i = j) ∧
            (∀ (b : ℕ), 2 ≤ b → ∃! pos, 1 ≤ pos ∧ singlePolySched d targets pos = b ∧ pos ≤ 2 * (b - 1)) ∧
              (∀ (j : ℕ), 1 ≤ j → singlePolySched d targets j ≤ 2 * j ^ d) ∧
                ∀ (N : ℕ),
                  1 ≤ N → ∃ pos, 1 ≤ pos ∧ pos ≤ singleDeadlines d targets N ∧ singlePolySched d targets pos = targets N
trialIndex_singlePolySched_le_deadline : ∀ (D : ℕ → ℕ → ℝ) {d N : ℕ} {ε : ℝ},
  1 ≤ d →
    ∀ (targets : ℕ → ℕ),
      (∀ (M : ℕ), 1 ≤ M → 2 ≤ targets M) →
        1 ≤ N → ε < D N (targets N) → trialIndex D (singlePolySched d targets) N ε ≤ ↑(singleDeadlines d targets N)
twoVal : ℕ → ℕ
twoVal_pow_two_mul_odd : ∀ (k h : ℕ), twoVal (2 ^ k * (2 * h + 1)) = k
nextStreamSlot : ℕ → ℕ → ℕ
multiDeadlines : ℕ → ℕ → (ℕ → ℕ) → ℕ → ℕ
multiDeadlines_properties : ∀ (d k : ℕ) (targets : ℕ → ℕ) {N : ℕ},
  1 ≤ N →
    (∃ h, multiDeadlines d k targets N = 2 ^ k * (2 * h + 1)) ∧
      twoVal (multiDeadlines d k targets N) = k ∧
        N ≤ multiDeadlines d k targets N ∧
          multiDeadlines d k targets (N - 1) < multiDeadlines d k targets N ∧
            2 * intCeilRoot d (targets N) ≤ multiDeadlines d k targets N ∧
              multiDeadlines d k targets N ≤ N * 2 ^ (k + 1) + 2 * (Icc 1 N).sup fun i => intCeilRoot d (targets i)
multiStreamReq : ℕ → (ℕ → ℕ → ℕ) → ℕ → Option ℕ
multiPolySched : ℕ → (ℕ → ℕ → ℕ) → ℕ → ℕ
@multiPolySched_master : ∀ {d : ℕ},
  1 ≤ d →
    ∀ (streams : ℕ → ℕ → ℕ),
      (∀ (k N : ℕ), 1 ≤ k → 1 ≤ N → 2 ≤ streams k N) →
        (∀ (j : ℕ), 1 ≤ j → 2 ≤ multiPolySched d streams j) ∧
          (∀ (i j : ℕ), 1 ≤ i → 1 ≤ j → multiPolySched d streams i = multiPolySched d streams j → i = j) ∧
            (∀ (b : ℕ), 2 ≤ b → ∃! pos, 1 ≤ pos ∧ multiPolySched d streams pos = b ∧ pos ≤ 2 * (b - 1)) ∧
              (∀ (j : ℕ), 1 ≤ j → multiPolySched d streams j ≤ 2 * j ^ d) ∧
                ∀ (k N : ℕ),
                  1 ≤ k →
                    1 ≤ N →
                      ∃ pos,
                        1 ≤ pos ∧ pos ≤ multiDeadlines d k (streams k) N ∧ multiPolySched d streams pos = streams k N
necessary_cost_comparison : ∀ (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ),
  (∀ (j : ℕ), 1 ≤ j → 2 ≤ L j) →
    (∀ (b : ℕ), 2 ≤ b → ∃ pos, 1 ≤ pos ∧ L pos = b) →
      ∀ {N F : ℕ} {ε : ℝ},
        firstBadBase D N ε = ↑F →
          ∃ J, 1 ≤ J ∧ trialIndex D L N ε = ↑J ∧ F ≤ L J ∧ ∀ (pos : ℕ), 1 ≤ pos → L pos = F → J ≤ pos
reused_target_17_17_d2_control : intCeilRoot 2 17 = 5 ∧
  singleDeadlines 2 (fun x => 17) 1 = 10 ∧
    singleDeadlines 2 (fun x => 17) 2 = 12 ∧
      schedPrefix (singleStreamReq 2 fun x => 17) 12 = [2, 3, 4, 5, 6, 7, 8, 9, 10, 17, 11, 12] ∧
        singlePolySched 2 (fun x => 17) 10 = 17 ∧
          isFillerStep (singleStreamReq 2 fun x => 17) 10 = false ∧
            singlePolySched 2 (fun x => 17) 12 = 12 ∧ isFillerStep (singleStreamReq 2 fun x => 17) 12 = true
starDiscrepancy_ge_of_concentrated_tail : ∀ (b : ℕ) (x : ℝ) {N L : ℕ} {w : ℝ},
  1 ≤ N →
    N ≤ L →
      0 ≤ w →
        w ≤ 1 →
          (∀ (i : ℕ), 1 ≤ i → i < L → shift b x i < w) →
            N - 1 ≤ #({i ∈ range N | 0 ≤ shift b x i ∧ shift b x i < w}) ∧
              1 - 1 / ↑N - w ≤ starDiscrepancy b x N ∧ 1 - 1 / ↑N - w ≤ radixDiscrepancy b x N
starDiscrepancy_ge_of_stage_concentration : ∀ (b : ℕ) (x : ℝ) {N L j : ℕ},
  1 ≤ N →
    N ≤ L →
      2 ≤ j →
        (∀ (i : ℕ), 1 ≤ i → i < L → shift b x i < 1 / ↑j) →
          1 - 1 / ↑N - 1 / ↑j ≤ starDiscrepancy b x N ∧ 1 - 1 / ↑N - 1 / ↑j ≤ radixDiscrepancy b x N
@rat_tol_lt_concentration_bound_iff : ∀ {N j : ℕ} {a c : ℤ},
  1 ≤ N → 1 ≤ j → 0 < c → (↑a / ↑c < 1 - 1 / ↑N - 1 / ↑j ↔ a * ↑N * ↑j < c * (↑j * (↑N - 1) - ↑N))
strict_star_failure_and_trialIndex_of_stage_concentration : ∀ (L_bases : ℕ → ℕ) {pos b N L j : ℕ} {x : ℝ} {a c : ℤ},
  1 ≤ pos →
    L_bases pos = b →
      1 ≤ N →
        N ≤ L →
          2 ≤ j →
            0 < c →
              (∀ (i : ℕ), 1 ≤ i → i < L → shift b x i < 1 / ↑j) →
                a * ↑N * ↑j < c * (↑j * (↑N - 1) - ↑N) →
                  ↑a / ↑c < starDiscrepancy b x N ∧
                    persistentExtremeTrialIndex L_bases x N (↑a / ↑c) ≤ ↑pos ∧
                      extremeTrialIndex L_bases x N (↑a / ↑c) ≤ ↑pos ∧
                        persistentStarTrialIndex L_bases x N (↑a / ↑c) ≤ ↑pos ∧
                          starTrialIndex L_bases x N (↑a / ↑c) ≤ ↑pos
b1StageReq : (ℕ → ℕ) → ℕ → Option ℕ
b1StageSched : (ℕ → ℕ) → ℕ → ℕ
b1StageSched_master : ∀ (hits : ℕ → ℕ),
  (∀ (j : ℕ), 2 ≤ j → 2 ≤ hits j) →
    (∀ (i k : ℕ), 1 ≤ i → 1 ≤ k → b1StageSched hits i = b1StageSched hits k → i = k) ∧
      (∀ (b : ℕ), 2 ≤ b → ∃! pos, 1 ≤ pos ∧ b1StageSched hits pos = b ∧ pos ≤ 2 * (b - 1)) ∧
        ∀ (x ε : ℝ) (j N : ℕ),
          2 ≤ j →
            1 ≤ N →
              N ≤ 2 ^ j →
                (∀ (i : ℕ), 1 ≤ i → i < 2 ^ j → shift (hits j) x i < 1 / ↑j) →
                  ε < 1 - 1 / ↑N - 1 / ↑j → starTrialIndex (b1StageSched hits) x N ε ≤ ↑(2 * j - 3)
zeroth_charge_19_div_24_and_equality_controls : (shift 9 (19 / 24) 0 = 19 / 24 ∧
    (∀ i ∈ {1, 2, 3}, shift 9 (19 / 24) i = 1 / 8) ∧
      starDiscrepancy 9 (19 / 24) 4 = 5 / 8 ∧
        1 - 1 / 4 - 1 / 4 ≤ starDiscrepancy 9 (19 / 24) 4 ∧ starDiscrepancy 9 (19 / 24) 4 < 3 / 4) ∧
  starDiscrepancy 3 (1 / 4) 2 = 1 / 4 ∧ ¬1 / 4 < starDiscrepancy 3 (1 / 4) 2
laurentUnitℤ : ℤ → ℤ →₀ ℤ
laurentSumVecℤ : Finset ℤ → ℤ →₀ ℤ
laurentUnitℚ : ℤ → ℤ →₀ ℚ
laurentSumVecℚ : Finset ℤ → ℤ →₀ ℚ
@laurent_support_equiv_int : ∀ {S T : Finset ℤ},
  0 ∉ S →
    0 ∉ T → T.Nonempty → ((∃ a c w, w ≠ 0 ∧ w.support ⊆ S ∧ w = a • laurentUnitℤ 0 + c • laurentSumVecℤ T) ↔ T ⊆ S)
@laurent_support_equiv_rat : ∀ {S T : Finset ℤ},
  0 ∉ S →
    0 ∉ T →
      T.Nonempty →
        ((∃ q a c, (∃ k ∈ S, q k ≠ 0) ∧ ∑ k ∈ S, q k • laurentUnitℚ k = a • laurentUnitℚ 0 + c • laurentSumVecℚ T) ↔
          T ⊆ S)
@laurentSumVecℚ_not_affine_of_two_le_card : ∀ {T : Finset ℤ},
  0 ∉ T → 2 ≤ #T → (∃ k ∈ T, k ≠ 0 ∧ k ≠ 1) ∧ ∀ (a b : ℚ), laurentSumVecℚ T ≠ a • laurentUnitℚ 0 + b • laurentUnitℚ 1
IsEligiblePowerFamily : Finset ℤ → Finset (Finset ℤ) → Prop
minimalExclusions : Finset ℤ → Finset (Finset ℤ) → Finset (Finset ℤ)
prescribedExclusions : Finset ℤ → Finset (Finset ℤ) → Finset (Finset ℤ)
@minimalExclusions_spec : ∀ {V : Finset ℤ} {K : Finset (Finset ℤ)},
  IsEligiblePowerFamily V K →
    (∀ T ∈ minimalExclusions V K, T ⊆ V ∧ 0 ∉ T ∧ 2 ≤ #T) ∧
      (∀ T₁ ∈ minimalExclusions V K, ∀ T₂ ∈ minimalExclusions V K, T₁ ⊆ T₂ → T₁ = T₂) ∧
        ∀ S ⊆ V, S ∉ K ↔ ∃ T ∈ minimalExclusions V K, T ⊆ S
@ineligible_iff_hits_prescribed_laurent_spaces : ∀ {V : Finset ℤ} {K : Finset (Finset ℤ)},
  IsEligiblePowerFamily V K →
    ∀ {S : Finset ℤ},
      S ⊆ V →
        (prescribedExclusions V K).Nonempty ∧
          (S ∉ K ↔
            ∃ T ∈ prescribedExclusions V K,
              ∃ a c w, w ≠ 0 ∧ w.support ⊆ S ∧ w = a • laurentUnitℤ 0 + c • laurentSumVecℤ T)
c1_triple_1_2_3_control : have T := {1, 2, 3};
(∀ P ∈ {{1, 2}, {1, 3}, {2, 3}}, ¬∃ a c w, w ≠ 0 ∧ w.support ⊆ P ∧ w = a • laurentUnitℤ 0 + c • laurentSumVecℤ T) ∧
  ∃ a c w, w ≠ 0 ∧ w.support ⊆ T ∧ w = a • laurentUnitℤ 0 + c • laurentSumVecℤ T
c1_five_exponent_overlap_span_contrast : have T₁ := {-2, 1};
have T₂ := {-2, -1, 2};
have T₃ := {-1, 1, 3};
have S := {-1, 1, 2};
(∀ T ∈ {T₁, T₂, T₃}, ¬∃ a c w, w ≠ 0 ∧ w.support ⊆ S ∧ w = a • laurentUnitℤ 0 + c • laurentSumVecℤ T) ∧
  have w := laurentSumVecℤ T₂ - laurentSumVecℤ T₁;
  w ≠ 0 ∧ w.support = S ∧ w = 1 • laurentSumVecℤ T₂ + -1 • laurentSumVecℤ T₁
@not_jointUniform_zpow_of_excluded_subset : ∀ {b D : ℕ},
  2 ≤ b →
    ∀ {e : Fin D → ℤ},
      Function.Injective e →
        ∀ {T : Finset ℤ},
          T.Nonempty → T ⊆ image e univ → ∀ {x : ℝ}, ¬NormalIn b (∑ k ∈ T, x ^ k) → ¬JointUniform b fun i => x ^ e i
@not_jointUniform_zpow_of_zero_exp : ∀ {b D : ℕ},
  2 ≤ b → ∀ {e : Fin D → ℤ} {i₀ : Fin D}, e i₀ = 0 → ∀ {x : ℝ}, x ≠ 0 → ¬JointUniform b fun i => x ^ e i
@not_jointUniform_zpow_of_duplicate_exp : ∀ {b D : ℕ},
  2 ≤ b → ∀ {e : Fin D → ℤ} {i₁ i₂ : Fin D}, i₁ ≠ i₂ → e i₁ = e i₂ → ∀ (x : ℝ), ¬JointUniform b fun i => x ^ e i
'NormalityChecker.Phase95Order.four_trialIndices_chain' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.trialIndex_naturalBaseList_add_one' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.passingPrefixLen_naturalBaseList_add_one' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.index_vs_base_vs_running_max_control' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.card_retained_large_bases_ge' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.one_nonzero_row_abs_ge_pow' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.oriented_near_pair_leading_bounds' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.abs_width_of_ratio_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.oriented_partner_abs_width_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.oriented_partner_pair_diameter_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.card_smallerNearPartners_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.card_nearPairFinset_eq_two_sum_sub' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.card_nearPairFinset_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.reverse_larger_partners_exponential' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.reverse_larger_partners_j10_exceeds_cap' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.concrete_near_pair_witness_controls' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.abs_covariance_retainedUpperPoly_far_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.normalized_variance_retainedUpperSum_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.card_strict_star_failures_ge_of_sum_ge' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.ae_subexponential_orderFree_lower_trialIndex_law' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.ae_subexponential_orderFree_twoSided_trialIndex_law' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.leastUnusedBase_spec' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.schedOutput_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.schedOutput_fresh_and_reused_branches' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.filler_coverage_icc' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.odd_blank_fillerCount_and_inverse_bound' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.cap_feasibility_lower_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.singlePolySched_master' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.trialIndex_singlePolySched_le_deadline' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.multiPolySched_master' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.necessary_cost_comparison' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.reused_target_17_17_d2_control' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.starDiscrepancy_ge_of_concentrated_tail' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.rat_tol_lt_concentration_bound_iff' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.strict_star_failure_and_trialIndex_of_stage_concentration' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.b1StageSched_master' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.zeroth_charge_19_div_24_and_equality_controls' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.laurent_support_equiv_int' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.laurent_support_equiv_rat' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.laurentSumVecℚ_not_affine_of_two_le_card' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.minimalExclusions_spec' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.ineligible_iff_hits_prescribed_laurent_spaces' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.c1_triple_1_2_3_control' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase95Order.c1_five_exponent_overlap_span_contrast' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.not_jointUniform_zpow_of_excluded_subset' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.not_jointUniform_zpow_of_zero_exp' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase95Order.not_jointUniform_zpow_of_duplicate_exp' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
```
