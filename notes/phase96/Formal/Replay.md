# Hail Replay and Kernel Audit of Phase 96 Package H

**Kernel-verified.** Both Lean 4.36 modules below were compiled cleanly from scratch with fatal warnings (`lake build --wfail` and `lake env lean -j2 -DwarningAsError=true`), replayed individually one module per invocation with `lake env leanchecker -v`, and audited exhaustively across every declaration (**630** total declarations, including **287** user-visible public declarations across **198** source-level public declarations plus all private and compiler-generated helpers) on **Hail** under `systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0` with `LEAN_NUM_THREADS=2` (never WSL, leaving all existing repository files, `Audit.lean`, `lakefile.toml`, `NormalityChecker.lean`, `NormalityChecker/Phase93*`, `NormalityChecker/Phase94*`, `NormalityChecker/Phase95*`, and `docs/data/lean-units.toml` untouched, and removing the temporary staging directory `~/p96-pkg-h` and temporary audit files `~/p96-h-*` immediately after verification).

- **Toolchain:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`
- **Worktree base commit:** `e012886d5c19185fff1f12a80607eb79680182f0` (tree `7cfae6f83e39ed5b6ba386998220cc5975dd0b68`)
- **Warnings / `sorry` / `native_decide` / non-standard axioms:** `0` / `0` / `0` / `0`

| Module | Git blob (`--no-filters`) | SHA-256 | Clean `lake build --wfail` | `-DwarningAsError=true` (`-j2`) | Individual `leanchecker -v` | Declarations checked (public) | Allowed axioms only |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| [`NormalityChecker.Phase96SlotScheduler`](../../../NormalityChecker/Phase96SlotScheduler.lean) | `3a13fa1a2e927281caf1db24f230f55cbccbe6fd` | `e440284a21c850fbe3037833fccfe4385fa98b2214f1723064757469340410d0` | 3.5 s | 5.19 s (pass) | 5.46 s (pass) | 367 (143) | pass |
| [`NormalityChecker.Phase96DescriptionCost`](../../../NormalityChecker/Phase96DescriptionCost.lean) | `2a0b2854d2299731e116bb1cd4138da983611b08` | `d1c5921319840797ec5990a07e197638251d631742eacda1a2fcd765159aade2` | 6.9 s | 7.77 s (pass) | 5.11 s (pass) | 263 (144) | pass |

All **630** declarations (**287** user-visible public declarations: **143** in `Phase96SlotScheduler` and **144** in `Phase96DescriptionCost`, corresponding to **115** + **83** = **198** source-level public declarations) passed `Lean.collectAxioms` against `[propext, Classical.choice, Quot.sound]` in `2.86 s` (zero occurrences of `Lean.ofReduceBool`, `Lean.trustCompiler`, or `sorryAx`; `slot_encoding_and_cantor_blowup_controls` depends only on `[propext]`).

---

## Reproduction Commands (Hail)

From an isolated staging checkout on Hail at commit `e012886d5c19185fff1f12a80607eb79680182f0` with the repository's `.lake` dependencies built and the two `NormalityChecker/Phase96*.lean` files present, save the Lean audit block below as `../p96-h-audit.lean` with LF line endings and run inside a physical-RAM-capped user scope (`MemoryMax=10G`, `MemorySwapMax=0`, `LEAN_NUM_THREADS=2`):

```bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=2
rm -rf .lake/build/lib/lean/NormalityChecker/Phase96* \
       .lake/build/ir/NormalityChecker/Phase96*
lake env lean --version
for f in NormalityChecker/Phase96SlotScheduler.lean NormalityChecker/Phase96DescriptionCost.lean
do
  git hash-object --no-filters "$f"
  sha256sum "$f"
done
systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0 \
  --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
  lake build --wfail NormalityChecker.Phase96SlotScheduler NormalityChecker.Phase96DescriptionCost
for f in NormalityChecker/Phase96SlotScheduler.lean NormalityChecker/Phase96DescriptionCost.lean
do
  systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0 \
    --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
    lake env lean -j2 -DwarningAsError=true "$f"
done
systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0 \
  --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
  lake env leanchecker -v NormalityChecker.Phase96SlotScheduler
systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0 \
  --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
  lake env leanchecker -v NormalityChecker.Phase96DescriptionCost
systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0 \
  --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
  lake env lean -j2 -DwarningAsError=true ../p96-h-audit.lean > ../p96-h-audit.log 2>&1
sha256sum ../p96-h-audit.lean ../p96-h-audit.log
```

The executed Hail verification exited with status `0`, producing:
- Individual `leanchecker -v` invocation 1 (`NormalityChecker.Phase96SlotScheduler`, `5.46 s`): `replaying NormalityChecker.Phase96SlotScheduler`
- Individual `leanchecker -v` invocation 2 (`NormalityChecker.Phase96DescriptionCost`, `5.11 s`): `replaying NormalityChecker.Phase96DescriptionCost`
- `p96-h-audit.lean` SHA-256: `70a2ffdff0bb39e1c36b633fac28b484588b5858c85833e56b37d68e6a72caa5`
- Raw `p96-h-audit.log` SHA-256 (reproducible Hail stdout/stderr of `lake env lean -j2 -DwarningAsError=true ../p96-h-audit.lean > ../p96-h-audit.log 2>&1` under `--quiet`): `9e501c694672e4217e5504e0fbb5d29d7d50d7700d53048a656c1977b9d0a2f0`
- Whitespace-normalized token-stream SHA-256 (`" ".join(s.split()) + "\n"` in UTF-8 LF): `67b24c100dbed1aaf541d136f9d702531ae96432c99c757e695ff6d9a4e16142` for `p96-h-audit.log` alone (`6,045` tokens: 3 count messages, 129 `#check` types, and 41 `#print axioms` dependency lines), and `0685a4427ed429c739d81aeb84aa1d25985ad0465b956c6f0dd46ab5543dd0fb` when prepended with the two individual `lake env leanchecker -v` stdout lines (`6,049` tokens, matching the combined block displayed below).

Temporary staging directory `~/p96-pkg-h` and `~/p96-h-*` were removed immediately after verification (`ls -ld ~/p96*` verified empty).

### Audit Script (`p96-h-audit.lean`)

```lean
import NormalityChecker.Phase96SlotScheduler
import NormalityChecker.Phase96DescriptionCost
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut totalAll : Nat := 0
  let mut totalPub : Nat := 0
  for m in [`NormalityChecker.Phase96SlotScheduler, `NormalityChecker.Phase96DescriptionCost] do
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
open NormalityChecker.Phase95Order NormalityChecker.Phase96Cost Finset Filter MeasureTheory

#check @Program
#check @natToBits
#check @bitLen
#check @bitsToNat
#check @bitsToNat_natToBits
#check @natToBits_bitsToNat_true_cons
#check @bitLen_spec_and_log2
#check @natToBits_length_of_pos
#check @slotWord
#check @encodeSlot
#check @slotDeadline
#check @parseSlotWord
#check @decodeSlot
#check @encodeSlot_bounds_and_bits
#check @parseSlotWord_slotWord
#check @parseSlotWord_eq_some_iff
#check @decodeSlot_encodeSlot
#check @decodeSlot_eq_some_iff
#check @decodeSlot_eq_none_iff
#check @encodeSlot_injective
#check @slotDeadline_spec
#check @slotDeadline_injective
#check @slot_encoding_and_cantor_blowup_controls
#check @leastUnusedInList
#check @leastUnusedInList_spec
#check @repairedPrefix
#check @repairedSet
#check @repairedOrder
#check @repairedOrderZero
#check @repairedOrderBij
#check @repairedPrefix_length_and_nodup
#check @mem_repairedPrefix_iff
#check @two_le_repairedOrder
#check @repairedOrder_injective_on_pos
#check @repairedOrder_of_lt_two
#check @repairedOrder_of_reused
#check @repairedOrder_of_fresh
#check @repairedOrder_deadline_of_two_le
#check @repairedOrder_bijective_and_inverse_of_odd_lt_two
#check @interleaveEvenSlots
#check @repairedOrder_interleaveEvenSlots_deadline
#check @evenSlotRaw
#check @slotRepairedOrder
#check @evenSlotRaw_of_decodeSlot_none
#check @evenSlotRaw_at_deadline
#check @slotRepairedOrder_master
#check @slotRepairedOrder_first_failure_lt
#check @trialIndex_slotRepairedOrder_lt_pow
#check @b1_collision_and_filler_trace_control
#check @freeRank
#check @freeSelect
#check @freeSelect_spec
#check @freeSelect_le_and_eq_bounded
#check @freeSelect_freeRank
#check @complement_rank_select_inverses
#check @ActivePairTable
#check @ActivePairTable.freeRank_activeSlots_two_mul
#check @ActivePairTable.freeRank_activeTargets_two_mul_sub_one
#check @localPerm
#check @localInv
#check @localPermBij
#check @localPerm_master
#check @IsSparseRequestStream
#check @IsGloballyActivePair
#check @localActiveTable
#check @mem_localActiveTable_iff
#check @streamLocalPerm
#check @streamLocalInv
#check @streamLocalPermBij
#check @streamLocalPerm_master
#check @c1_half_slot_and_large_output_controls

#check @programsOfLen
#check @programsOfLenLe
#check @card_programsOfLen
#check @card_programsOfLenLe
#check @optionOutputs
#check @card_optionOutputs_le
#check @card_listOutputs_le
#check @MachineRun
#check @DescriptionMachine
#check @DescriptionMachine.plainEval
#check @DescriptionMachine.timedEval
#check @plainOutputs
#check @timedOutputs
#check @cumulativePlainOutputs
#check @cumulativeTimedOutputs
#check @outputs_properties_and_card_bounds
#check @ChargesOutputBits
#check @not_mem_timedOutputs_of_lt_bitLen
#check @plainDescCost
#check @timedDescCost
#check @plainDescCost_le_natCast_iff
#check @natCast_lt_plainDescCost_iff
#check @timedDescCost_le_natCast_iff
#check @natCast_lt_timedDescCost_iff
#check @plainDescCost_le_timedDescCost
#check @timedDescCost_antitone_clock
#check @machine_simulation_cost_transfer
#check @LiteralBranch
#check @referenceLiteralMachine
#check @referenceLiteralBranch
#check @referenceLiteralMachine_chargesOutputBits
#check @literal_winner_cost_sandwich
#check @bitLen_succ_carry_iff
#check @tailBitsAfterLeadingOne
#check @tailBitsAfterLeadingOne_spec
#check @CompiledOrderDecoder
#check @order_to_descCost_transfer
#check @plainExtremeCost
#check @plainStarCost
#check @plainPersistentExtremeCost
#check @plainPersistentStarCost
#check @timedExtremeCost
#check @timedStarCost
#check @timedPersistentExtremeCost
#check @timedPersistentStarCost
#check @four_descCosts_chain_and_mono_eps
#check @persistent_descCost_nonmonotone_in_N_control
#check @timedMachineOrder
#check @plainMachineOrder
#check @trialIndex_machineOrder_lt_of_descCost_le
#check @binaryRateA
#check @scaledDescCost
#check @liminf_scaledDescCost_ge_of_log_rank_bound
#check @pointwise_timedDescCost_liminf_ge_of_timedMachineOrder
#check @pointwise_descCost_limsup_le_of_naturalStarTrialIndex
#check @adequate_clock_of_superlinear
#check @ae_subexponential_plain_and_timed_descCost_lower_law
#check @ae_subexponential_plain_and_timed_descCost_twoSided_law
#check @measure_biUnion_split_small_large_le
#check @two_pow_floor_logb_add_one_le
#check @measure_biUnion_candidate_failures_le
#check @prob_biUnion_candidate_failures_le
#check @descCostLtReal
#check @descCostLeReal
#check @measure_descCost_lower_tail_le

#print axioms decodeSlot_encodeSlot
#print axioms decodeSlot_eq_some_iff
#print axioms decodeSlot_eq_none_iff
#print axioms encodeSlot_injective
#print axioms slotDeadline_spec
#print axioms slot_encoding_and_cantor_blowup_controls
#print axioms repairedOrder_of_lt_two
#print axioms repairedOrder_of_reused
#print axioms repairedOrder_of_fresh
#print axioms repairedOrder_deadline_of_two_le
#print axioms repairedOrder_bijective_and_inverse_of_odd_lt_two
#print axioms slotRepairedOrder_master
#print axioms slotRepairedOrder_first_failure_lt
#print axioms trialIndex_slotRepairedOrder_lt_pow
#print axioms b1_collision_and_filler_trace_control
#print axioms complement_rank_select_inverses
#print axioms localPerm_master
#print axioms streamLocalPerm_master
#print axioms c1_half_slot_and_large_output_controls
#print axioms card_programsOfLenLe
#print axioms card_optionOutputs_le
#print axioms card_listOutputs_le
#print axioms outputs_properties_and_card_bounds
#print axioms not_mem_timedOutputs_of_lt_bitLen
#print axioms plainDescCost_le_natCast_iff
#print axioms timedDescCost_le_natCast_iff
#print axioms machine_simulation_cost_transfer
#print axioms literal_winner_cost_sandwich
#print axioms bitLen_succ_carry_iff
#print axioms order_to_descCost_transfer
#print axioms four_descCosts_chain_and_mono_eps
#print axioms persistent_descCost_nonmonotone_in_N_control
#print axioms trialIndex_machineOrder_lt_of_descCost_le
#print axioms liminf_scaledDescCost_ge_of_log_rank_bound
#print axioms pointwise_timedDescCost_liminf_ge_of_timedMachineOrder
#print axioms pointwise_descCost_limsup_le_of_naturalStarTrialIndex
#print axioms adequate_clock_of_superlinear
#print axioms ae_subexponential_plain_and_timed_descCost_lower_law
#print axioms ae_subexponential_plain_and_timed_descCost_twoSided_law
#print axioms measure_biUnion_candidate_failures_le
#print axioms prob_biUnion_candidate_failures_le
#print axioms measure_descCost_lower_tail_le
```

---

## Hail Individual `leanchecker -v`, `#check` Types, and `#print axioms` Transcript

The combined transcript below prepends the two individual `lake env leanchecker -v` stdout lines to the output of `p96-h-audit.lean`, wrapping each `#print axioms` dependency list onto a single line. It preserves the exact whitespace-normalized token stream (`" ".join(s.split()) + "\n"`, `6,049` tokens, SHA-256 `0685a4427ed429c739d81aeb84aa1d25985ad0465b956c6f0dd46ab5543dd0fb`; without the two `leanchecker -v` lines, `6,045` tokens, SHA-256 `67b24c100dbed1aaf541d136f9d702531ae96432c99c757e695ff6d9a4e16142`, matching raw Hail `p96-h-audit.log` SHA-256 `9e501c694672e4217e5504e0fbb5d29d7d50d7700d53048a656c1977b9d0a2f0`).

```text
replaying NormalityChecker.Phase96SlotScheduler
replaying NormalityChecker.Phase96DescriptionCost

Checked 367 declarations (143 user-visible public) in NormalityChecker.Phase96SlotScheduler.
Checked 263 declarations (144 user-visible public) in NormalityChecker.Phase96DescriptionCost.
Total declarations checked across both modules: 630 (287 user-visible public).
Program : Type
natToBits : ℕ → List Bool
bitLen : ℕ → ℕ
bitsToNat : List Bool → ℕ
bitsToNat_natToBits : ∀ (N : ℕ), bitsToNat (natToBits N) = N
natToBits_bitsToNat_true_cons : ∀ (tl : List Bool), natToBits (bitsToNat (true :: tl)) = true :: tl
@bitLen_spec_and_log2 : ∀ {N : ℕ},
  0 < N → 1 ≤ bitLen N ∧ 2 ^ (bitLen N - 1) ≤ N ∧ N < 2 ^ bitLen N ∧ bitLen N = N.log2 + 1
@natToBits_length_of_pos : ∀ {N : ℕ}, 0 < N → (natToBits N).length = N.log2 + 1
slotWord : ℕ → Program → List Bool
encodeSlot : ℕ → Program → ℕ
slotDeadline : ℕ → Program → ℕ
parseSlotWord : List Bool → Option (ℕ × Program)
decodeSlot : ℕ → Option (ℕ × Program)
@encodeSlot_bounds_and_bits : ∀ {N : ℕ},
  1 ≤ N →
    ∀ (p : Program),
      0 < encodeSlot N p ∧
        natToBits (encodeSlot N p) = slotWord N p ∧
          bitLen (encodeSlot N p) = List.length p + 2 * bitLen N + 1 ∧
            bitLen (encodeSlot N p) = List.length p + 2 * N.log2 + 3 ∧
              2 ^ (List.length p + 2 * bitLen N) ≤ encodeSlot N p ∧
                encodeSlot N p < 2 ^ (List.length p + 2 * bitLen N + 1) ∧
                  encodeSlot N p < 2 ^ (List.length p + 2 * N.log2 + 3)
@parseSlotWord_slotWord : ∀ {N : ℕ}, 1 ≤ N → ∀ (p : Program), parseSlotWord (slotWord N p) = some (N, p)
parseSlotWord_eq_some_iff : ∀ (z : List Bool) (N : ℕ) (p : Program),
  parseSlotWord z = some (N, p) ↔ 1 ≤ N ∧ z = slotWord N p
@decodeSlot_encodeSlot : ∀ {N : ℕ}, 1 ≤ N → ∀ (p : Program), decodeSlot (encodeSlot N p) = some (N, p)
decodeSlot_eq_some_iff : ∀ (s N : ℕ) (p : Program), decodeSlot s = some (N, p) ↔ 1 ≤ N ∧ s = encodeSlot N p
decodeSlot_eq_none_iff : ∀ (s : ℕ), decodeSlot s = none ↔ ∀ (N : ℕ) (p : Program), 1 ≤ N → s ≠ encodeSlot N p
@encodeSlot_injective : ∀ {N₁ N₂ : ℕ} {p₁ p₂ : Program},
  1 ≤ N₁ → 1 ≤ N₂ → encodeSlot N₁ p₁ = encodeSlot N₂ p₂ → N₁ = N₂ ∧ p₁ = p₂
@slotDeadline_spec : ∀ {N : ℕ},
  1 ≤ N →
    ∀ (p : Program),
      0 < slotDeadline N p ∧
        slotDeadline N p % 2 = 0 ∧
          slotDeadline N p / 2 = encodeSlot N p ∧
            bitLen (slotDeadline N p) = List.length p + 2 * N.log2 + 4 ∧
              slotDeadline N p < 2 ^ (List.length p + 2 * bitLen N + 2) ∧
                slotDeadline N p < 2 ^ (List.length p + 2 * N.log2 + 4)
@slotDeadline_injective : ∀ {N₁ N₂ : ℕ} {p₁ p₂ : Program},
  1 ≤ N₁ → 1 ≤ N₂ → slotDeadline N₁ p₁ = slotDeadline N₂ p₂ → N₁ = N₂ ∧ p₁ = p₂
slot_encoding_and_cantor_blowup_controls : [encodeSlot 1 [], encodeSlot 1 [false], encodeSlot 1 [false, false]] =
    [5, 10, 20] ∧
  [slotDeadline 1 [], slotDeadline 1 [false], slotDeadline 1 [false, false]] = [10, 20, 40] ∧
    decodeSlot 5 = some (1, []) ∧
      decodeSlot 10 = some (1, [false]) ∧
        decodeSlot 20 = some (1, [false, false]) ∧
          (∀ s ∈ [0, 1, 2, 3, 4], decodeSlot s = none) ∧
            (∀
                z ∈
                  [[], [false], [false, true], [true], [true, true, true, true], [true, false], [true, false, false],
                    [true, true, false], [true, true, false, true], [true, true, false, false, true],
                    [true, true, true, false, true, true]],
                parseSlotWord z = none) ∧
              have p9 := List.replicate 9 false;
              have k := 2 ^ p9.length;
              have cantorDeadline := 2 * ((1 + k) * (2 + k) / 2 + k);
              slotDeadline 1 p9 = 5120 ∧
                2 ^ (p9.length + 2 * Nat.log2 1 + 4) = 8192 ∧
                  cantorDeadline = 264706 ∧ 2 ^ (p9.length + 2 * Nat.log2 1 + 4) ≤ cantorDeadline
leastUnusedInList : List ℕ → ℕ
leastUnusedInList_spec : ∀ (S : List ℕ),
  2 ≤ leastUnusedInList S ∧
    leastUnusedInList S ≤ S.length + 2 ∧ leastUnusedInList S ∉ S ∧ ∀ (b : ℕ), 2 ≤ b → b < leastUnusedInList S → b ∈ S
repairedPrefix : (ℕ → ℕ) → ℕ → List ℕ
repairedSet : (ℕ → ℕ) → ℕ → Finset ℕ
repairedOrder : (ℕ → ℕ) → ℕ → ℕ
repairedOrderZero : (ℕ → ℕ) → ℕ → ℕ
repairedOrderBij : (ℕ → ℕ) → ℕ → { b // 2 ≤ b }
repairedPrefix_length_and_nodup : ∀ (raw : ℕ → ℕ) (j : ℕ),
  (repairedPrefix raw j).length = j ∧ (repairedPrefix raw j).Nodup
mem_repairedPrefix_iff : ∀ (raw : ℕ → ℕ) (j b : ℕ),
  b ∈ repairedPrefix raw j ↔ ∃ i, 1 ≤ i ∧ i ≤ j ∧ repairedOrder raw i = b
two_le_repairedOrder : ∀ (raw : ℕ → ℕ) {j : ℕ}, 1 ≤ j → 2 ≤ repairedOrder raw j
repairedOrder_injective_on_pos : ∀ (raw : ℕ → ℕ) {i j : ℕ},
  1 ≤ i → 1 ≤ j → repairedOrder raw i = repairedOrder raw j → i = j
repairedOrder_of_lt_two : ∀ (raw : ℕ → ℕ) (j : ℕ),
  raw (j + 1) < 2 → repairedOrder raw (j + 1) = leastUnusedInList (repairedPrefix raw j)
repairedOrder_of_reused : ∀ (raw : ℕ → ℕ) (j : ℕ),
  raw (j + 1) ∈ repairedPrefix raw j →
    repairedOrder raw (j + 1) = leastUnusedInList (repairedPrefix raw j) ∧
      repairedOrder raw (j + 1) ≠ raw (j + 1) ∧ ∃! pos, 1 ≤ pos ∧ pos ≤ j ∧ repairedOrder raw pos = raw (j + 1)
repairedOrder_of_fresh : ∀ (raw : ℕ → ℕ) (j : ℕ),
  2 ≤ raw (j + 1) → raw (j + 1) ∉ repairedPrefix raw j → repairedOrder raw (j + 1) = raw (j + 1)
repairedOrder_deadline_of_two_le : ∀ (raw : ℕ → ℕ) {j : ℕ},
  1 ≤ j → 2 ≤ raw j → raw j ∈ repairedPrefix raw j ∧ ∃! pos, 1 ≤ pos ∧ pos ≤ j ∧ repairedOrder raw pos = raw j
repairedOrder_bijective_and_inverse_of_odd_lt_two : ∀ (raw : ℕ → ℕ),
  (∀ (h : ℕ), raw (2 * h + 1) < 2) →
    (∀ (b : ℕ),
        2 ≤ b → b ∈ repairedPrefix raw (2 * b - 3) ∧ ∃! pos, 1 ≤ pos ∧ pos ≤ 2 * b - 3 ∧ repairedOrder raw pos = b) ∧
      Function.Injective (repairedOrderBij raw) ∧
        Function.Surjective (repairedOrderBij raw) ∧
          Function.Bijective (repairedOrderBij raw) ∧ Set.range (repairedOrderZero raw) = {b | 2 ≤ b}
interleaveEvenSlots : (ℕ → ℕ) → ℕ → ℕ
repairedOrder_interleaveEvenSlots_deadline : ∀ (rawSlot : ℕ → ℕ) {s : ℕ},
  1 ≤ s → 2 ≤ rawSlot s → ∃! j, 1 ≤ j ∧ j ≤ 2 * s ∧ repairedOrder (interleaveEvenSlots rawSlot) j = rawSlot s
evenSlotRaw : (ℕ → Program → ℕ) → ℕ → ℕ
slotRepairedOrder : (ℕ → Program → ℕ) → ℕ → ℕ
evenSlotRaw_of_decodeSlot_none : ∀ (out : ℕ → Program → ℕ) {s : ℕ}, decodeSlot s = none → evenSlotRaw out (2 * s) = 0
evenSlotRaw_at_deadline : ∀ (out : ℕ → Program → ℕ) {N : ℕ},
  1 ≤ N → ∀ (p : Program), evenSlotRaw out (slotDeadline N p) = out N p
slotRepairedOrder_master : ∀ (out : ℕ → Program → ℕ),
  (∀ (j : ℕ), 1 ≤ j → 2 ≤ slotRepairedOrder out j) ∧
    (∀ (i j : ℕ), 1 ≤ i → 1 ≤ j → slotRepairedOrder out i = slotRepairedOrder out j → i = j) ∧
      Function.Bijective (repairedOrderBij (evenSlotRaw out)) ∧
        (∀ (b : ℕ),
            2 ≤ b →
              b ∈ repairedPrefix (evenSlotRaw out) (2 * b - 3) ∧
                ∃! pos, 1 ≤ pos ∧ pos ≤ 2 * b - 3 ∧ slotRepairedOrder out pos = b) ∧
          (∀ (N : ℕ) (p : Program),
              1 ≤ N →
                out N p < 2 →
                  slotRepairedOrder out (slotDeadline N p) =
                    leastUnusedInList (repairedPrefix (evenSlotRaw out) (slotDeadline N p - 1))) ∧
            ∀ (N : ℕ) (p : Program),
              1 ≤ N →
                2 ≤ out N p →
                  ∃! j,
                    1 ≤ j ∧
                      j ≤ slotDeadline N p ∧
                        j < 2 ^ (List.length p + 2 * N.log2 + 4) ∧ slotRepairedOrder out j = out N p
slotRepairedOrder_first_failure_lt : ∀ (out : ℕ → Program → ℕ) {Fails : ℕ → Prop} {N J : ℕ} {p : Program},
  1 ≤ N →
    2 ≤ out N p →
      Fails (out N p) →
        (∀ (i : ℕ), 1 ≤ i → Fails (slotRepairedOrder out i) → J ≤ i) →
          J ≤ slotDeadline N p ∧ J < 2 ^ (List.length p + 2 * N.log2 + 4)
trialIndex_slotRepairedOrder_lt_pow : ∀ (D : ℕ → ℕ → ℝ) (out : ℕ → Program → ℕ) {N : ℕ} {ε : ℝ} {p : Program},
  1 ≤ N →
    2 ≤ out N p →
      (ε < D N (out N p) →
          trialIndex D (slotRepairedOrder out) N ε ≤ ↑(slotDeadline N p) ∧
            trialIndex D (slotRepairedOrder out) N ε < ↑(2 ^ (List.length p + 2 * N.log2 + 4))) ∧
        ((∃ M ≥ N, ε < D M (out N p)) →
          persistentTrialIndex D (slotRepairedOrder out) N ε ≤ ↑(slotDeadline N p) ∧
            persistentTrialIndex D (slotRepairedOrder out) N ε < ↑(2 ^ (List.length p + 2 * N.log2 + 4)))
b1_collision_and_filler_trace_control : have out := fun N p =>
  if N = 1 ∧ p = [] then 100 else if N = 1 ∧ p = [false] then 100 else if N = 1 ∧ p = [false, false] then 2 else 0;
slotDeadline 1 [] = 10 ∧
  slotDeadline 1 [false] = 20 ∧
    slotDeadline 1 [true] = 22 ∧
      slotDeadline 1 [false, false] = 40 ∧
        evenSlotRaw out 10 = 100 ∧
          slotRepairedOrder out 10 = 100 ∧
            evenSlotRaw out 20 = 100 ∧
              slotRepairedOrder out 20 ≠ 100 ∧
                slotRepairedOrder out 20 = leastUnusedInList (repairedPrefix (evenSlotRaw out) 19) ∧
                  slotRepairedOrder out 1 = 2 ∧
                    evenSlotRaw out 40 = 2 ∧
                      slotRepairedOrder out 40 ≠ 2 ∧
                        evenSlotRaw out 22 = 0 ∧
                          slotRepairedOrder out 22 = leastUnusedInList (repairedPrefix (evenSlotRaw out) 21)
freeRank : Finset ℕ → ℕ → ℕ
freeSelect : Finset ℕ → ℕ → ℕ
freeSelect_spec : ∀ (A : Finset ℕ) {k : ℕ},
  1 ≤ k →
    1 ≤ freeSelect A k ∧
      freeSelect A k ∉ A ∧ freeRank A (freeSelect A k) = k ∧ ∀ (u : ℕ), k ≤ freeRank A u → freeSelect A k ≤ u
@freeSelect_le_and_eq_bounded : ∀ {A : Finset ℕ} {k B : ℕ},
  1 ≤ k →
    k ≤ freeRank A B →
      freeSelect A k ≤ B ∧
        ∃ (hne : {v ∈ Icc 1 B | k ≤ freeRank A v}.Nonempty), freeSelect A k = {v ∈ Icc 1 B | k ≤ freeRank A v}.min' hne
freeSelect_freeRank : ∀ (A : Finset ℕ) {v : ℕ}, 1 ≤ v → v ∉ A → 1 ≤ freeRank A v ∧ freeSelect A (freeRank A v) = v
complement_rank_select_inverses : ∀ (S T : Finset ℕ),
  (∀ (j : ℕ),
      1 ≤ j →
        j ∉ S →
          1 ≤ freeSelect T (freeRank S j) ∧
            freeSelect T (freeRank S j) ∉ T ∧ freeSelect S (freeRank T (freeSelect T (freeRank S j))) = j) ∧
    ∀ (t : ℕ),
      1 ≤ t →
        t ∉ T →
          1 ≤ freeSelect S (freeRank T t) ∧
            freeSelect S (freeRank T t) ∉ S ∧ freeSelect T (freeRank S (freeSelect S (freeRank T t))) = t
ActivePairTable : Type
ActivePairTable.freeRank_activeSlots_two_mul : ∀ (tab : ActivePairTable) (k : ℕ), k ≤ freeRank tab.activeSlots (2 * k)
ActivePairTable.freeRank_activeTargets_two_mul_sub_one : ∀ (tab : ActivePairTable) {k : ℕ},
  1 ≤ k → k ≤ freeRank tab.activeTargets (2 * k - 1)
localPerm : ActivePairTable → ℕ → ℕ
localInv : ActivePairTable → ℕ → ℕ
localPermBij : ActivePairTable → ℕ → { b // 2 ≤ b }
localPerm_master : ∀ (tab : ActivePairTable),
  (∀ (j : ℕ), 1 ≤ j → 2 ≤ localPerm tab j) ∧
    (∀ (b : ℕ), 2 ≤ b → 1 ≤ localInv tab b ∧ localInv tab b ≤ 2 * (b - 1)) ∧
      (∀ (j : ℕ), 1 ≤ j → localInv tab (localPerm tab j) = j) ∧
        (∀ (b : ℕ), 2 ≤ b → localPerm tab (localInv tab b) = b) ∧
          (∀ (j : ℕ), 1 ≤ j → j ∉ tab.activeSlots → localPerm tab j ≤ 2 * j) ∧ Function.Bijective (localPermBij tab)
IsSparseRequestStream : (ℕ → ℕ × ℕ) → Prop
IsGloballyActivePair : (ℕ → ℕ × ℕ) → ℕ × ℕ → Prop
localActiveTable : (reqs : ℕ → ℕ × ℕ) → IsSparseRequestStream reqs → ℕ → ActivePairTable
@mem_localActiveTable_iff : ∀ {reqs : ℕ → ℕ × ℕ} (hreqs : IsSparseRequestStream reqs) (V : ℕ) (p : ℕ × ℕ),
  p ∈ (localActiveTable reqs hreqs V).pairs ↔ IsGloballyActivePair reqs p ∧ p.1 ≤ V
streamLocalPerm : (reqs : ℕ → ℕ × ℕ) → IsSparseRequestStream reqs → ℕ → ℕ
streamLocalInv : (reqs : ℕ → ℕ × ℕ) → IsSparseRequestStream reqs → ℕ → ℕ
streamLocalPermBij : (reqs : ℕ → ℕ × ℕ) → IsSparseRequestStream reqs → ℕ → { b // 2 ≤ b }
@streamLocalPerm_master : ∀ {reqs : ℕ → ℕ × ℕ} (hreqs : IsSparseRequestStream reqs),
  (∀ (j : ℕ), 1 ≤ j → 2 ≤ streamLocalPerm reqs hreqs j) ∧
    (∀ (b : ℕ), 2 ≤ b → 1 ≤ streamLocalInv reqs hreqs b ∧ streamLocalInv reqs hreqs b ≤ 2 * (b - 1)) ∧
      (∀ (j : ℕ), 1 ≤ j → streamLocalInv reqs hreqs (streamLocalPerm reqs hreqs j) = j) ∧
        (∀ (b : ℕ), 2 ≤ b → streamLocalPerm reqs hreqs (streamLocalInv reqs hreqs b) = b) ∧
          (∀ (j : ℕ), 1 ≤ j → (¬∃ t, IsGloballyActivePair reqs (j, t)) → streamLocalPerm reqs hreqs j ≤ 2 * j) ∧
            Function.Bijective (streamLocalPermBij reqs hreqs) ∧
              ∀ (u : ℕ),
                1 ≤ u →
                  have b := (reqs u).2 + 1;
                  1 ≤ streamLocalInv reqs hreqs b ∧
                    streamLocalInv reqs hreqs b ≤ (reqs u).1 ∧
                      streamLocalPerm reqs hreqs (streamLocalInv reqs hreqs b) = b
c1_half_slot_and_large_output_controls : have reqBoundary := fun u => (4 * u, if u = 1 then 2 else 1);
have reqActive := fun u => (4 * u, if u = 1 then 3 else 1);
have reqLarge := fun u => (1024 * u, if u = 1 then 2 ^ 256 else 1);
∃ (hB : IsSparseRequestStream reqBoundary) (hA : IsSparseRequestStream reqActive) (hL : IsSparseRequestStream reqLarge),
  localActivePairs reqBoundary 4 = [] ∧
    streamLocalInv reqBoundary hB 3 = 2 ∧
      localActivePairs reqActive 4 = [(4, 3)] ∧
        streamLocalPerm reqActive hA 4 = 4 ∧
          streamLocalInv reqActive hA 4 = 4 ∧
            streamLocalPerm reqActive hA 3 = 5 ∧
              streamLocalPerm reqLarge hL 1024 = 2 ^ 256 + 1 ∧ streamLocalInv reqLarge hL (2 ^ 256 + 1) = 1024
programsOfLen : ℕ → Finset Program
programsOfLenLe : ℕ → Finset Program
card_programsOfLen : ∀ (n : ℕ), #(programsOfLen n) = 2 ^ n
card_programsOfLenLe : ∀ (L : ℕ), #(programsOfLenLe L) = 2 ^ (L + 1) - 1 ∧ #(programsOfLenLe L) < 2 ^ (L + 1)
optionOutputs : (Program → Option ℕ) → ℕ → Finset ℕ
card_optionOutputs_le : ∀ (f : Program → Option ℕ) (L : ℕ),
  #(optionOutputs f L) ≤ 2 ^ (L + 1) - 1 ∧ #(optionOutputs f L) < 2 ^ (L + 1) ∧ #(optionOutputs f L) ≤ 2 ^ (L + 1)
card_listOutputs_le : ∀ (g : Program → Finset ℕ) (L k : ℕ),
  (∀ (p : Program), List.length p ≤ L → #(g p) ≤ k) →
    #((programsOfLenLe L).biUnion g) ≤ k * (2 ^ (L + 1) - 1) ∧ #((programsOfLenLe L).biUnion g) ≤ k * 2 ^ (L + 1)
MachineRun : Type
DescriptionMachine : Type
DescriptionMachine.plainEval : DescriptionMachine → ℕ → Program → Option ℕ
DescriptionMachine.timedEval : DescriptionMachine → ℕ → ℕ → Program → Option ℕ
plainOutputs : DescriptionMachine → ℕ → ℕ → Finset ℕ
timedOutputs : DescriptionMachine → ℕ → ℕ → ℕ → Finset ℕ
cumulativePlainOutputs : DescriptionMachine → ℕ → ℕ → Finset ℕ
cumulativeTimedOutputs : DescriptionMachine → (ℕ → ℕ) → ℕ → ℕ → Finset ℕ
outputs_properties_and_card_bounds : ∀ (U : DescriptionMachine) (budget N M L : ℕ) (t : ℕ → ℕ),
  (∀ b ∈ plainOutputs U N L, 2 ≤ b ∧ ∃ p, List.length p ≤ L ∧ U.plainEval N p = some b) ∧
    (∀ b ∈ timedOutputs U budget N L, 2 ≤ b ∧ ∃ p, List.length p ≤ L ∧ U.timedEval budget N p = some b) ∧
      timedOutputs U budget N L ⊆ plainOutputs U N L ∧
        (∀ budget' ≥ budget, timedOutputs U budget N L ⊆ timedOutputs U budget' N L) ∧
          (∀ L' ≥ L,
              plainOutputs U N L ⊆ plainOutputs U N L' ∧ timedOutputs U budget N L ⊆ timedOutputs U budget N L') ∧
            #(plainOutputs U N L) ≤ 2 ^ (L + 1) - 1 ∧
              #(plainOutputs U N L) ≤ 2 ^ (L + 1) ∧
                #(timedOutputs U budget N L) ≤ 2 ^ (L + 1) - 1 ∧
                  #(timedOutputs U budget N L) ≤ 2 ^ (L + 1) ∧
                    #(cumulativePlainOutputs U M L) ≤ M * (2 ^ (L + 1) - 1) ∧
                      #(cumulativeTimedOutputs U t M L) ≤ M * (2 ^ (L + 1) - 1)
ChargesOutputBits : DescriptionMachine → Prop
@not_mem_timedOutputs_of_lt_bitLen : ∀ {U : DescriptionMachine},
  ChargesOutputBits U → ∀ {budget N L b : ℕ}, budget < bitLen b → b ∉ timedOutputs U budget N L
plainDescCost : DescriptionMachine → (ℕ → Prop) → ℕ → ℕ∞
timedDescCost : DescriptionMachine → (ℕ → ℕ) → (ℕ → Prop) → ℕ → ℕ∞
plainDescCost_le_natCast_iff : ∀ (U : DescriptionMachine) (Fails : ℕ → Prop) (N L : ℕ),
  plainDescCost U Fails N ≤ ↑L ↔ ∃ b ∈ plainOutputs U N L, Fails b
natCast_lt_plainDescCost_iff : ∀ (U : DescriptionMachine) (Fails : ℕ → Prop) (N L : ℕ),
  ↑L < plainDescCost U Fails N ↔ ∀ b ∈ plainOutputs U N L, ¬Fails b
timedDescCost_le_natCast_iff : ∀ (U : DescriptionMachine) (t : ℕ → ℕ) (Fails : ℕ → Prop) (N L : ℕ),
  timedDescCost U t Fails N ≤ ↑L ↔ ∃ b ∈ timedOutputs U (t N) N L, Fails b
natCast_lt_timedDescCost_iff : ∀ (U : DescriptionMachine) (t : ℕ → ℕ) (Fails : ℕ → Prop) (N L : ℕ),
  ↑L < timedDescCost U t Fails N ↔ ∀ b ∈ timedOutputs U (t N) N L, ¬Fails b
plainDescCost_le_timedDescCost : ∀ (U : DescriptionMachine) (t : ℕ → ℕ) (Fails : ℕ → Prop) (N : ℕ),
  plainDescCost U Fails N ≤ timedDescCost U t Fails N
timedDescCost_antitone_clock : ∀ (U : DescriptionMachine) {t₁ t₂ : ℕ → ℕ},
  (∀ (N : ℕ), t₁ N ≤ t₂ N) → ∀ (Fails : ℕ → Prop) (N : ℕ), timedDescCost U t₂ Fails N ≤ timedDescCost U t₁ Fails N
machine_simulation_cost_transfer : ∀ (U V : DescriptionMachine) (d : ℕ) (h : ℕ → ℕ),
  (∀ (T N b : ℕ) (p : Program),
      V.timedEval T N p = some b → ∃ q, List.length q ≤ List.length p + d ∧ U.timedEval (h T) N q = some b) →
    ∀ (Fails : ℕ → Prop) (t : ℕ → ℕ) (N : ℕ),
      plainDescCost U Fails N ≤ plainDescCost V Fails N + ↑d ∧
        timedDescCost U (fun M => h (t M)) Fails N ≤ timedDescCost V t Fails N + ↑d
LiteralBranch : DescriptionMachine → Type
referenceLiteralMachine : DescriptionMachine
referenceLiteralBranch : LiteralBranch referenceLiteralMachine
referenceLiteralMachine_chargesOutputBits : ChargesOutputBits referenceLiteralMachine
@literal_winner_cost_sandwich : ∀ {U : DescriptionMachine} (lit : LiteralBranch U) {Fails : ℕ → Prop} {N b : ℕ},
  1 ≤ N →
    2 ≤ b →
      Fails b →
        plainDescCost U Fails N ≤ ↑(bitLen b + lit.c_lit) ∧
          plainDescCost U Fails N ≤ ↑(b.log2 + 1 + lit.c_lit) ∧
            ∀ (t : ℕ → ℕ),
              lit.stepBound N b ≤ t N →
                plainDescCost U Fails N ≤ timedDescCost U t Fails N ∧
                  timedDescCost U t Fails N ≤ ↑(bitLen b + lit.c_lit) ∧
                    timedDescCost U t Fails N ≤ ↑(b.log2 + 1 + lit.c_lit)
@bitLen_succ_carry_iff : ∀ {J : ℕ},
  1 ≤ J →
    bitLen J ≤ bitLen (J + 1) ∧
      bitLen (J + 1) ≤ bitLen J + 1 ∧ (bitLen (J + 1) = bitLen J + 1 ↔ ∃ k, 1 ≤ k ∧ J + 1 = 2 ^ k)
tailBitsAfterLeadingOne : ℕ → Program
@tailBitsAfterLeadingOne_spec : ∀ {j : ℕ},
  1 ≤ j →
    List.length (tailBitsAfterLeadingOne j) = j.log2 ∧
      bitsToNat (true :: tailBitsAfterLeadingOne j) = j ∧
        tailBitsAfterLeadingOne 1 = [] ∧ tailBitsAfterLeadingOne 8 = [false, false, false]
CompiledOrderDecoder : DescriptionMachine → (ℕ → ℕ) → Type
@order_to_descCost_transfer : ∀ {U : DescriptionMachine} {L : ℕ → ℕ} (dec : CompiledOrderDecoder U L) (D : ℕ → ℕ → ℝ)
  (t : ℕ → ℕ) {N J : ℕ} {ε : ℝ},
  1 ≤ N →
    1 ≤ J →
      (∀ j ∈ Icc 1 J, dec.stepBound N j ≤ t N) →
        (trialIndex D L N ε ≤ ↑J →
            plainDescCost U (fun b => 2 ≤ b ∧ ε < D N b) N ≤ ↑(J.log2 + dec.c_ord) ∧
              timedDescCost U t (fun b => 2 ≤ b ∧ ε < D N b) N ≤ ↑(J.log2 + dec.c_ord)) ∧
          (persistentTrialIndex D L N ε ≤ ↑J →
            plainDescCost U (fun b => 2 ≤ b ∧ ∃ M ≥ N, ε < D M b) N ≤ ↑(J.log2 + dec.c_ord) ∧
              timedDescCost U t (fun b => 2 ≤ b ∧ ∃ M ≥ N, ε < D M b) N ≤ ↑(J.log2 + dec.c_ord))
plainExtremeCost : DescriptionMachine → ℝ → ℕ → ℝ → ℕ∞
plainStarCost : DescriptionMachine → ℝ → ℕ → ℝ → ℕ∞
plainPersistentExtremeCost : DescriptionMachine → ℝ → ℕ → ℝ → ℕ∞
plainPersistentStarCost : DescriptionMachine → ℝ → ℕ → ℝ → ℕ∞
timedExtremeCost : DescriptionMachine → (ℕ → ℕ) → ℝ → ℕ → ℝ → ℕ∞
timedStarCost : DescriptionMachine → (ℕ → ℕ) → ℝ → ℕ → ℝ → ℕ∞
timedPersistentExtremeCost : DescriptionMachine → (ℕ → ℕ) → ℝ → ℕ → ℝ → ℕ∞
timedPersistentStarCost : DescriptionMachine → (ℕ → ℕ) → ℝ → ℕ → ℝ → ℕ∞
four_descCosts_chain_and_mono_eps : ∀ (U : DescriptionMachine) (t : ℕ → ℕ) (x : ℝ) (N : ℕ) (ε : ℝ),
  (plainPersistentExtremeCost U x N ε ≤ plainExtremeCost U x N ε ∧
      plainPersistentExtremeCost U x N ε ≤ plainPersistentStarCost U x N ε ∧
        plainExtremeCost U x N ε ≤ plainStarCost U x N ε ∧ plainPersistentStarCost U x N ε ≤ plainStarCost U x N ε) ∧
    (timedPersistentExtremeCost U t x N ε ≤ timedExtremeCost U t x N ε ∧
        timedPersistentExtremeCost U t x N ε ≤ timedPersistentStarCost U t x N ε ∧
          timedExtremeCost U t x N ε ≤ timedStarCost U t x N ε ∧
            timedPersistentStarCost U t x N ε ≤ timedStarCost U t x N ε) ∧
      ∀ ε' ≥ ε,
        plainPersistentExtremeCost U x N ε ≤ plainPersistentExtremeCost U x N ε' ∧
          plainExtremeCost U x N ε ≤ plainExtremeCost U x N ε' ∧
            plainPersistentStarCost U x N ε ≤ plainPersistentStarCost U x N ε' ∧
              plainStarCost U x N ε ≤ plainStarCost U x N ε' ∧
                timedPersistentExtremeCost U t x N ε ≤ timedPersistentExtremeCost U t x N ε' ∧
                  timedExtremeCost U t x N ε ≤ timedExtremeCost U t x N ε' ∧
                    timedPersistentStarCost U t x N ε ≤ timedPersistentStarCost U t x N ε' ∧
                      timedStarCost U t x N ε ≤ timedStarCost U t x N ε'
persistent_descCost_nonmonotone_in_N_control : ∃ U,
  plainPersistentExtremeCost U 0 1 (1 / 2) = 0 ∧ plainPersistentExtremeCost U 0 2 (1 / 2) = ⊤
timedMachineOrder : DescriptionMachine → (ℕ → ℕ) → ℕ → ℕ
plainMachineOrder : DescriptionMachine → ℕ → ℕ
trialIndex_machineOrder_lt_of_descCost_le : ∀ (U : DescriptionMachine) (t : ℕ → ℕ) (D : ℕ → ℕ → ℝ) {N c : ℕ} {ε : ℝ},
  1 ≤ N →
    (timedDescCost U t (fun b => 2 ≤ b ∧ ε < D N b) N ≤ ↑c →
        trialIndex D (timedMachineOrder U t) N ε < ↑(2 ^ (c + 2 * N.log2 + 4))) ∧
      (timedDescCost U t (fun b => 2 ≤ b ∧ ∃ M ≥ N, ε < D M b) N ≤ ↑c →
          persistentTrialIndex D (timedMachineOrder U t) N ε < ↑(2 ^ (c + 2 * N.log2 + 4))) ∧
        (plainDescCost U (fun b => 2 ≤ b ∧ ε < D N b) N ≤ ↑c →
            trialIndex D (plainMachineOrder U) N ε < ↑(2 ^ (c + 2 * N.log2 + 4))) ∧
          (plainDescCost U (fun b => 2 ≤ b ∧ ∃ M ≥ N, ε < D M b) N ≤ ↑c →
            persistentTrialIndex D (plainMachineOrder U) N ε < ↑(2 ^ (c + 2 * N.log2 + 4)))
binaryRateA : ℝ → ℝ
scaledDescCost : (ℕ → ℕ∞) → ℕ → EReal
@liminf_scaledDescCost_ge_of_log_rank_bound : ∀ {J C : ℕ → ℕ∞} {lam : ℝ},
  (∀ (N : ℕ), 1 ≤ J N) →
    (∀ (N c : ℕ), 1 ≤ N → C N ≤ ↑c → J N < ↑(2 ^ (c + 2 * N.log2 + 4))) →
      ↑lam ≤ liminf (scaledLogRange J) atTop → ↑lam / ↑(Real.log 2) ≤ liminf (scaledDescCost C) atTop
pointwise_timedDescCost_liminf_ge_of_timedMachineOrder : ∀ (U : DescriptionMachine) (t : ℕ → ℕ) (x ε lam : ℝ),
  ↑lam ≤ liminf (scaledLogRange fun N => persistentExtremeTrialIndex (timedMachineOrder U t) x N ε) atTop →
    ↑lam / ↑(Real.log 2) ≤ liminf (scaledDescCost fun N => timedPersistentExtremeCost U t x N ε) atTop ∧
      ↑lam / ↑(Real.log 2) ≤ liminf (scaledDescCost fun N => timedExtremeCost U t x N ε) atTop ∧
        ↑lam / ↑(Real.log 2) ≤ liminf (scaledDescCost fun N => timedPersistentStarCost U t x N ε) atTop ∧
          ↑lam / ↑(Real.log 2) ≤ liminf (scaledDescCost fun N => timedStarCost U t x N ε) atTop
@pointwise_descCost_limsup_le_of_naturalStarTrialIndex : ∀ {U : DescriptionMachine} (lit : LiteralBranch U)
  (x ε lam : ℝ),
  limsup (scaledLogRange fun N => starTrialIndex naturalBaseList x N ε) atTop ≤ ↑lam →
    limsup (scaledDescCost fun N => plainStarCost U x N ε) atTop ≤ ↑lam / ↑(Real.log 2) ∧
      ∀ (t : ℕ → ℕ),
        (∀ᶠ (N : ℕ) in atTop,
            ∀ (F : ℕ), firstBadBase (fun M b => starDiscrepancy b x M) N ε = ↑F → lit.stepBound N F ≤ t N) →
          limsup (scaledDescCost fun N => timedStarCost U t x N ε) atTop ≤ ↑lam / ↑(Real.log 2)
@adequate_clock_of_superlinear : ∀ {U : DescriptionMachine} (lit : LiteralBranch U) (A : ℕ),
  (∀ (N b : ℕ), 1 ≤ N → 2 ≤ b → lit.stepBound N b ≤ A * (1 + bitLen N + bitLen b)) →
    ∀ (x ε lam : ℝ),
      0 < lam →
        limsup (scaledLogRange fun N => starTrialIndex naturalBaseList x N ε) atTop ≤ ↑lam →
          ∀ {t : ℕ → ℕ},
            Tendsto (fun N => ↑(t N) / ↑N) atTop atTop →
              ∀ᶠ (N : ℕ) in atTop,
                ∀ (F : ℕ), firstBadBase (fun M b => starDiscrepancy b x M) N ε = ↑F → lit.stepBound N F ≤ t N
ae_subexponential_plain_and_timed_descCost_lower_law : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ],
  (∀ (A : ℝ),
      0 < A →
        ∃ H_A, 1 ≤ H_A ∧ ∀ (h : ℤ), H_A ≤ |↑h| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * √(Real.log |↑h|))) →
    ∀ (U : DescriptionMachine),
      ∃ Ω,
        MeasurableSet Ω ∧
          μ Ω = 1 ∧
            ∀ x ∈ Ω,
              AbsoluteNormal x ∧
                ∀ ε ∈ Set.Ioo 0 1,
                  ↑(binaryRateA ε) ≤ liminf (scaledDescCost fun N => plainPersistentExtremeCost U x N ε) atTop ∧
                    ↑(binaryRateA ε) ≤ liminf (scaledDescCost fun N => plainExtremeCost U x N ε) atTop ∧
                      ↑(binaryRateA ε) ≤ liminf (scaledDescCost fun N => plainPersistentStarCost U x N ε) atTop ∧
                        ↑(binaryRateA ε) ≤ liminf (scaledDescCost fun N => plainStarCost U x N ε) atTop ∧
                          ∀ (t : ℕ → ℕ),
                            ↑(binaryRateA ε) ≤
                                liminf (scaledDescCost fun N => timedPersistentExtremeCost U t x N ε) atTop ∧
                              ↑(binaryRateA ε) ≤ liminf (scaledDescCost fun N => timedExtremeCost U t x N ε) atTop ∧
                                ↑(binaryRateA ε) ≤
                                    liminf (scaledDescCost fun N => timedPersistentStarCost U t x N ε) atTop ∧
                                  ↑(binaryRateA ε) ≤ liminf (scaledDescCost fun N => timedStarCost U t x N ε) atTop
ae_subexponential_plain_and_timed_descCost_twoSided_law : ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ],
  (∀ (A : ℝ),
      0 < A →
        ∃ H_A, 1 ≤ H_A ∧ ∀ (h : ℤ), H_A ≤ |↑h| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * √(Real.log |↑h|))) →
    (∀ (r q q' : ℚ), 0 < ↑r → ↑r < 1 → bernoulliRateI ↑r < ↑q' → ↑q' < ↑q → UpperTaperTestHypothesis ↑r ↑q ↑q') →
      ∀ {U : DescriptionMachine} (lit : LiteralBranch U),
        ∃ Ω,
          MeasurableSet Ω ∧
            μ Ω = 1 ∧
              ∀ x ∈ Ω,
                AbsoluteNormal x ∧
                  ∀ ε ∈ Set.Ioo 0 1,
                    Tendsto (scaledDescCost fun N => plainPersistentExtremeCost U x N ε) atTop (nhds ↑(binaryRateA ε)) ∧
                      Tendsto (scaledDescCost fun N => plainExtremeCost U x N ε) atTop (nhds ↑(binaryRateA ε)) ∧
                        Tendsto (scaledDescCost fun N => plainPersistentStarCost U x N ε) atTop
                            (nhds ↑(binaryRateA ε)) ∧
                          Tendsto (scaledDescCost fun N => plainStarCost U x N ε) atTop (nhds ↑(binaryRateA ε)) ∧
                            ∀ (t : ℕ → ℕ),
                              (∀ᶠ (N : ℕ) in atTop,
                                  ∀ (F : ℕ),
                                    firstBadBase (fun M b => starDiscrepancy b x M) N ε = ↑F →
                                      lit.stepBound N F ≤ t N) →
                                Tendsto (scaledDescCost fun N => timedPersistentExtremeCost U t x N ε) atTop
                                    (nhds ↑(binaryRateA ε)) ∧
                                  Tendsto (scaledDescCost fun N => timedExtremeCost U t x N ε) atTop
                                      (nhds ↑(binaryRateA ε)) ∧
                                    Tendsto (scaledDescCost fun N => timedPersistentStarCost U t x N ε) atTop
                                        (nhds ↑(binaryRateA ε)) ∧
                                      Tendsto (scaledDescCost fun N => timedStarCost U t x N ε) atTop
                                        (nhds ↑(binaryRateA ε))
@measure_biUnion_split_small_large_le : ∀ {α : Type u_1} [inst : MeasurableSpace α] (μ : Measure α)
  (S S_small : Finset ℕ) (G : ℕ → Set α) {v E_small : ℝ},
  0 ≤ v →
    0 ≤ E_small →
      μ (⋃ b ∈ S ∩ S_small, G b) ≤ ENNReal.ofReal E_small →
        (∀ b ∈ S \ S_small, μ (G b) ≤ ENNReal.ofReal v) →
          μ (⋃ b ∈ S, G b) ≤ ENNReal.ofReal (v * ↑(#(S \ S_small)) + E_small) ∧
            μ (⋃ b ∈ S, G b) ≤ ENNReal.ofReal (v * ↑(#S) + E_small)
@two_pow_floor_logb_add_one_le : ∀ {h_N u : ℝ},
  0 < h_N → 0 ≤ Real.logb 2 h_N - u → ↑(2 ^ (⌊Real.logb 2 h_N - u⌋₊ + 1)) ≤ 2 * h_N * 2 ^ (-u)
@measure_biUnion_candidate_failures_le : ∀ {α : Type u_1} [inst : MeasurableSpace α] (μ : Measure α)
  (S S_small : Finset ℕ) (G : ℕ → Set α) {h_N C E_small u : ℝ},
  0 < h_N →
    0 ≤ C →
      0 ≤ E_small →
        0 ≤ Real.logb 2 h_N - u →
          #S ≤ 2 ^ (⌊Real.logb 2 h_N - u⌋₊ + 1) →
            μ (⋃ b ∈ S ∩ S_small, G b) ≤ ENNReal.ofReal E_small →
              (∀ b ∈ S \ S_small, μ (G b) ≤ ENNReal.ofReal (C / h_N)) →
                μ (⋃ b ∈ S, G b) ≤ ENNReal.ofReal (2 * C * 2 ^ (-u) + E_small)
@prob_biUnion_candidate_failures_le : ∀ {α : Type u_1} [inst : MeasurableSpace α] (μ : Measure α) [IsFiniteMeasure μ]
  (S S_small : Finset ℕ) (G : ℕ → Set α) {h_N C E_small u : ℝ},
  0 < h_N →
    0 ≤ C →
      0 ≤ E_small →
        0 ≤ Real.logb 2 h_N - u →
          #S ≤ 2 ^ (⌊Real.logb 2 h_N - u⌋₊ + 1) →
            μ (⋃ b ∈ S ∩ S_small, G b) ≤ ENNReal.ofReal E_small →
              (∀ b ∈ S \ S_small, μ (G b) ≤ ENNReal.ofReal (C / h_N)) →
                (μ (⋃ b ∈ S, G b)).toReal ≤ 2 * C * 2 ^ (-u) + E_small
descCostLtReal : ℕ∞ → ℝ → Prop
descCostLeReal : ℕ∞ → ℝ → Prop
@measure_descCost_lower_tail_le : ∀ {α : Type u_1} [inst : MeasurableSpace α] (μ : Measure α) (U : DescriptionMachine)
  (t : ℕ → ℕ) (Fails : α → ℕ → Prop) (N : ℕ) (S_small : Finset ℕ) {h_N C E_small : ℝ} (u : ℝ),
  0 < h_N →
    0 ≤ C →
      0 ≤ E_small →
        μ (⋃ b ∈ S_small, {x | Fails x b}) ≤ ENNReal.ofReal E_small →
          (∀ (b : ℕ), 2 ≤ b → b ∉ S_small → μ {x | Fails x b} ≤ ENNReal.ofReal (C / h_N)) →
            μ {x | descCostLtReal (plainDescCost U (Fails x) N) (Real.logb 2 h_N - u)} ≤
                ENNReal.ofReal (2 * C * 2 ^ (-u) + E_small) ∧
              μ {x | descCostLeReal (plainDescCost U (Fails x) N) (Real.logb 2 h_N - u)} ≤
                  ENNReal.ofReal (2 * C * 2 ^ (-u) + E_small) ∧
                μ {x | descCostLtReal (timedDescCost U t (Fails x) N) (Real.logb 2 h_N - u)} ≤
                    ENNReal.ofReal (2 * C * 2 ^ (-u) + E_small) ∧
                  μ {x | descCostLeReal (timedDescCost U t (Fails x) N) (Real.logb 2 h_N - u)} ≤
                    ENNReal.ofReal (2 * C * 2 ^ (-u) + E_small)
'NormalityChecker.Phase96Cost.decodeSlot_encodeSlot' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.decodeSlot_eq_some_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.decodeSlot_eq_none_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.encodeSlot_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.slotDeadline_spec' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.slot_encoding_and_cantor_blowup_controls' depends on axioms: [propext]
'NormalityChecker.Phase96Cost.repairedOrder_of_lt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.repairedOrder_of_reused' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.repairedOrder_of_fresh' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.repairedOrder_deadline_of_two_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.repairedOrder_bijective_and_inverse_of_odd_lt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.slotRepairedOrder_master' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.slotRepairedOrder_first_failure_lt' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.trialIndex_slotRepairedOrder_lt_pow' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.b1_collision_and_filler_trace_control' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.complement_rank_select_inverses' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.localPerm_master' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.streamLocalPerm_master' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.c1_half_slot_and_large_output_controls' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.card_programsOfLenLe' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.card_optionOutputs_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.card_listOutputs_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.outputs_properties_and_card_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.not_mem_timedOutputs_of_lt_bitLen' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.plainDescCost_le_natCast_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.timedDescCost_le_natCast_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.machine_simulation_cost_transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.literal_winner_cost_sandwich' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.bitLen_succ_carry_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.order_to_descCost_transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.four_descCosts_chain_and_mono_eps' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.persistent_descCost_nonmonotone_in_N_control' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.trialIndex_machineOrder_lt_of_descCost_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.liminf_scaledDescCost_ge_of_log_rank_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.pointwise_timedDescCost_liminf_ge_of_timedMachineOrder' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.pointwise_descCost_limsup_le_of_naturalStarTrialIndex' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.adequate_clock_of_superlinear' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.ae_subexponential_plain_and_timed_descCost_lower_law' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.ae_subexponential_plain_and_timed_descCost_twoSided_law' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.measure_biUnion_candidate_failures_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.prob_biUnion_candidate_failures_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase96Cost.measure_descCost_lower_tail_le' depends on axioms: [propext, Classical.choice, Quot.sound]
p96-h-audit.lean: 2.86 s
```
