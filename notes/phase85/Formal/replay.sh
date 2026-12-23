#!/usr/bin/env bash
# Run from the repository root on Hail, after building Phase84ConcreteMean.
set -euo pipefail
out=$(mktemp -d)
trap 'rm -r -- "$out"' EXIT
mkdir "$out/NormalityChecker"
# Lean resolves a root namespace in one search path. Link cached dependencies
# into the private overlay while excluding all previous Phase 85 outputs.
find "$PWD/.lake/build/lib/lean/NormalityChecker" -maxdepth 1 -mindepth 1 \
  ! -name 'Phase85*' -exec ln -s -t "$out/NormalityChecker" -- {} +
export LEAN_PATH="$out:${LEAN_PATH:-}"
for m in Phase85Normality Phase85Mesh Phase85Patterns Phase85Potential; do
  file="NormalityChecker/$m"
  sha256sum "$file.lean"
  lean -DwarningAsError=true -o "$out/$file.olean" "$file.lean"
done
lean -DwarningAsError=true --stdin <<'LEAN'
import NormalityChecker.Phase85Patterns
import NormalityChecker.Phase85Potential
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let permitted := [``propext, ``Classical.choice, ``Quot.sound]
  for m in [`NormalityChecker.Phase85Normality, `NormalityChecker.Phase85Mesh,
      `NormalityChecker.Phase85Patterns, `NormalityChecker.Phase85Potential] do
    let some i := env.getModuleIdx? m | throwError "Missing module {m}"
    let names := env.header.moduleData[i.toNat]!.constNames
    if names.isEmpty then throwError "Empty module {m}"
    for n in names do
      unless env.contains n do throwError "Missing declaration {n}"
      let axs ← collectAxioms n
      if axs.any (fun a => !permitted.contains a) then
        throwError "Unexpected dependency for {n}: {axs}"
    logInfo m!"Checked {names.size} declarations in {m}."

open Filter Topology MeasureTheory NormalityChecker
open Phase84ConcreteMean Phase85Normality Phase85Patterns

#check ae_normal_Ureal
#check ae_patterns
#check ae_absolute_Ureal
#check ae_proper_unions
#check normal_of_truncated
#check Phase85Potential.greedy_step
#print axioms ae_normal_Ureal
#print axioms ae_patterns
#print axioms ae_absolute_Ureal

example : ∀ᵐ ω ∂law, ∀ D ∈ ({-6,-2,2,3,5} : Finset ℤ),
    Tendsto (mean (fun n => phase ((D : ℝ) * ((3 : ℝ) ^ n * Ureal ω)))) atTop (𝓝 0) := by
  filter_upwards [ae_all_frequencies 0] with ω hω D hD
  have hd : D ≠ 0 := by
    intro he
    subst D
    norm_num at hD
  simpa using hω D hd

example : ∀ᵐ ω ∂law, NormalIn 2 (Ureal ω) ∧ NormalIn 10 (Ureal ω) := by
  filter_upwards [ae_absolute_Ureal] with ω hω
  exact ⟨hω 2 (by decide), hω 10 (by decide)⟩

example : ∀ ω : Om, label ω 1 = 0 := by
  intro ω
  apply ((label_zero_iff ω 1).mp ?_).2
  left
  refine ⟨(0,0),by decide,?_⟩
  have h := slotOf_lt (wc_pos 0) (ω (0,0))
  have he : slotOf (ω (0,0)) = 0 := by
    change slotOf (ω (0,0)) < 1 at h
    omega
  rw [he]
  decide

-- At r = 24 the width is two and there is one remainder slot.
example (ω : Om) : label ω (remIdx 24) = 0 := by
  simpa using label_rem ω 24 0 (by decide)

-- The squared size restriction fails at the old cutoff, succeeds at the new one.
example : 3 ^ 24 < (2 * 9 ^ Kc 24 : ℕ) ^ 2 ∧
    (2 * 9 ^ innerK 24 : ℕ) ^ 2 ≤ 3 ^ 24 := by decide

example : ∀ᵐ ω ∂law, NormalIn 5
    (series (fun j => if j = 0 then -2 else 3) ω) := by
  filter_upwards [ae_patterns] with ω hω
  apply hω 5 (by decide) 3
  · intro i
    by_cases hi : i = 0 <;> norm_num [hi]
  · exact ⟨0,1,by decide⟩

example : ¬bounded 0 (singleLabel 0) := by
  intro h
  simpa [singleLabel] using h 0
LEAN
