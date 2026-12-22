# Phase 86 A · Challenge of the deterministic Bin modules

AI review, 22 December 2026. Cross-model review is not independent human peer review.
This was a review with the proof in hand, not a blind reconstruction.

## Verdict

**Accept the Lean content. Two changes to the notes are required before release.**
No error, missing premise or unexpected axiom was found in the nine modules.
The headline normality theorem is **Kernel-verified** and unconditional.

## Pins

Reviewed commit `4398667f1ea8aded50851529ae7f53dff7d109c4`, compared with
`926a11fd` (merge base `17e083832`). All nine `NormalityChecker/Phase86Det*.lean`
files and all five files in `notes/phase86/Deterministic/` have **identical blob
IDs** in the two commits, so this review applies to both. The rest of the two
trees differs. The twelve commits from `c4207039` to `4398667f` only add these
fourteen files.

## Required changes

### R1. The cited source pin is outside the reviewed history

[README.md](../../notes/phase86/Deterministic/README.md) (end of *Evidence and
replay*) and [Audit.md](../../notes/phase86/Deterministic/Audit.md) (first
paragraph) pin commit `603b50614c71b5b58516c0bee9710e6b8d84123c`. It belongs to
the `926a11fd` lineage. It is not an ancestor of `4398667f` or of
`research/phase-86-effective-normality` (checked at `b1143a11`), and no
remote-tracking branch contains it. A reader of the pushed branch could not
resolve it. Replace it in both files with `7d8b93a8`, the corresponding commit
in this lineage. Its nine sources, `replay.sh` and both `.lean.txt` files are
identical to those at `603b5061`.

### R2. Say what "executable" does and does not give

`labels` is computable in Lean's sense. No definition in its chain is
noncomputable. But the following holds, and the note does not say it.

* **Every label below index 3²¹⁶ is zero.** `labels m = 0` for all `m < 3^216`.
  All widths are one there, so no choice is made.
* Label 1 occurs at index 3²¹⁶ or 3²¹⁶ + 2. **Which one has not been computed.**
  `choose 216` minimizes over ⌊3²¹⁶/2⌋ blocks in turn, each time enumerating the
  completions of the remaining blocks. This cannot be run.

Both bullets are Lean theorems in the appendix (`review_zero_before`,
`review_first_nonzero`). So no nontrivial decision of this program has ever been
executed. The `labels` values at 1, 3 and 7 and the two `P 216` permutation
tests do not call `choose 216`. The title "An executable partition" invites the
opposite reading. Use "computable", or keep the title and state the first bullet
next to the headline theorem. The definition also has no memoization, since
`state (r+1)` recomputes `choose r (state r)` on each evaluation.

## Recommended changes

* **The tiny tree is a toy.** `tiny` exercises the actual `forecast`, `centered`,
  `pick` and `descend`, including a real tie. Its "unfinished block" and
  "omitted start" are stipulated by a `Fin 2` indicator and a hand-written filter.
  It does not call `view`, `turn`, `bin`, `cut` or `starts`. Dispatch A2 is met
  there only for the tree and the tie. The general facts about cuts and omitted
  starts are proved (`view_update`, `delta_inactive`, `starts_iff`, `geometry`,
  `grid_tail`). No feasible run of the observation code reaches width two.
  Say this in *Controls and limits*.
* **Two sentences are not statements of any of the nine modules.** The regrouping
  Xc = Σ cᵢWᵢ sits under the **Kernel-verified** header. It is a paper step from
  absolute convergence, so label it. "With all labels included the real is ln 2"
  is true and now checked (`review_constant`, giving *z* ln 2 for every constant
  row *z*). Consider adding that lemma to `Phase86DetControls`.

## Exact formal boundary

Namespace `NormalityChecker.Phase86Det`. `labels : ℕ → ℕ` takes no argument
depending on the base, the row or its height.

| Theorem | Hypotheses | Conclusion |
| --- | --- | --- |
| `normal_patterns` | `b : ℕ`, `2 ≤ b`, `bounded H c`, `∃ i j, c i ≠ c j` | `NormalIn b (value labels c)` |
| `normal_label` | `b : ℕ`, `2 ≤ b`, `i : ℕ` | `NormalIn b (value labels (singleLabel i))` |
| `normal_zero` | none | `NormalIn 3 (value labels (singleLabel 0))` |
| `normal_union` | `b : ℕ`, `2 ≤ b`, `S.Nonempty`, `Sᶜ.Nonempty` | `NormalIn b` of the indicator sum of `S` |
| `infinite_label` | `i : ℕ` | `{m \| m % 2 = 1 ∧ labels m = i}.Infinite` |
| `prefix_small` | `B : Mesh`, `2 ≤ B.b`, `bounded H c`, `∃ i j, c i ≠ c j`, `h ≠ 0` | `PrefixSmall B labels c h` |

* **Premises.** `Mesh` is not a disguised assumption. `radix b hb` constructs it
  for every `b ≥ 2`. The row `c` is an arbitrary function, so it need not be
  computable. `review_headline` restates the theorem with the series, parity,
  boundedness and infinitude written out, and it follows in one line.
* **True and centered sums.** `grid_total` bounds only centered bin counts.
  `mean_bound` separately bounds the resampled mean of the true phase by
  `majorant`, whose shell sum is *o*(3ʳ) (`majorant_small`). `all_prefixes`
  combines them for the **true uncentered** phases at every raw endpoint.
  `normal_of_truncated` then restores omitted starts and series tails. The
  resampling holds all other blocks fixed, including later ones. It is not a
  conditional mean given the past, and the note says so correctly.
* **Constant rows.** `constant_control` shows every centered score vanishes and
  `constant_projection` that the phase ignores the labels. The row sums are
  *z* ln 2. The theorems give nothing on the digits of ln 2.
* **Not proved.** No explicit onset, discrepancy rate, class count or density,
  running time, digit extraction, nonlinear or rational image, or identification
  of Bin's labels with LS-44's. The sampling term decays only like
  √((2*H*+1)/*w*) with *w* of order the cube root of *r*.

## Comparison with LS-44 and LS-48

Checked against [LS-44 §§1–3](../../notes/phase85/Efficient/README.md) and
[LS-48](../../notes/phase85/Formal/Deterministic.md).

* **Same.** *K*, *w*, *q*, the remainder labels *k* − *qw*, *E*, the lower test,
  the strict upper test, the inclusive cut and the label at index 1.
* **Ties.** Both take the first permutation in slot order. With *w* = 3 the Lean
  order was confirmed to be lexicographic on the slot-to-label list, and two tied
  3-cycles separate it from the order on the inverse.
* **Different, as the note's table says.** Tests, centering, prefix grid, rounding
  and evaluation. Bin also tests fewer bases per shell (2 to *K* + 1).
  Its stream has its own name and no equality or cost bound is inherited.
* **LS-48.** `prefix_small` is exactly its premise. `greedy_step_of_min` is not
  used, and Bin proves its own potential step (`descend_le`).
* **Mathematical content.** LS-44 already claims the linear conclusion as a
  **Paper proof**. The new content is its kernel-verified proof for a different,
  simpler selector. It is not progress on an original constant.

## Integration state

At `4398667f` itself `python3 scripts/lean_units.py check` fails with nine
unregistered-module errors. At `b1143a11` the modules are in `lean-units.toml`
and `NormalityLogSeries`. At that commit `docs/registry` has no entry naming
them, and `notes/phase86/Results.md` does not yet report the result. These are
coordinator closeout items. No benchmark status should change. I found no digest
entry for Bin, so the "unconditional" check was applied to the note's lead claim.

## Evidence

Hail, Lean 4.36.0. I copied `~/p85-coord-88ea2dba/final85` (at `b31fefe0`) to
`~/p86-a-review-7kLzsOwm/repo` and overlaid the fourteen files from `4398667f`
with `git archive`. The blobs of all 25 transitive project modules and the five
note files then matched `4398667f`. The original copy was afterwards still clean
and had no `Phase86Det` build output.

| Check | Result |
| --- | --- |
| `lake build NormalityChecker.Phase85Deterministic` | success |
| `notes/phase86/Deterministic/replay.sh` (fatal warnings) | exit 0 |
| Axiom allowlist, all declarations including generated | 248 passed |
| `leanchecker` on the nine modules (in the script) | passed |
| `leanchecker` on the 16 upstream project modules | 16 exit 0 |
| `permutations.lean.txt` | exit 0, `2`, `[0, 1]`, `[7, 1, 0, 0]` |
| Appendix controls (fatal warnings) | exit 0 |
| Source search for `sorry`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque`, `partial` | none |

The only `set_option` in the nine files is `autoImplicit false`. `leanchecker`
was not run with `--fresh`, so Mathlib was not replayed. The only axioms are
`propext`, `Classical.choice` and `Quot.sound`. A planted axiom was detected by
the same allowlist test. The first run of my control file stopped on a deprecated
lemma name in that file, which I fixed.

The controls also check the following.

* 43 project definitions are reachable from `labels` through definition bodies.
  None is noncomputable, and `cavg` is correctly reported as noncomputable.
* `descend` agrees with an independent brute-force greedy search on 300 test
  families with three children and three blocks. 57 of them tie at the first
  step. `forecast` agrees with brute-force averaging on 40 families at every
  depth and leaf.
* Exact clocks for bases 2, 3, 9 and 27 below *n* = 200, and width one for every
  *r* < 216.

**Asymptotics, read separately from the executable checks.** I followed the
exposure locality, the 8*K* incidence bound, the 16*K* increment, the test budget,
the bin errors 2π/*K* and 4π/*K*, the factorization through the designated block
and the constant 3 + 20π, and found no gap. The Phase 82 sampling bound and the
Phase 83 shell estimate were taken from their kernel-checked statements and not
re-derived. The section *Paper proof of locality* is correctly labeled and the
program does not use it.

## Appendix · Control source

Saved as `Review.lean` one level above the checkout root and run there with
`lake env lean -j2 -DwarningAsError=true ../Review.lean`.
SHA-256 `250f67d1eef85d1547f29e34ef2076281c8395a801ba2d44b1e8b719dc32395f`.

~~~lean
import NormalityChecker.Phase86DetControls
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Lean.Util.CollectAxioms

open NormalityChecker NormalityChecker.Phase86Det NormalityChecker.Phase85Deterministic
open NormalityChecker.Phase85Patterns NormalityChecker.Phase84ConcreteMean Finset

/-! 1. The headline, restated without `value`, `aval` or `bounded`. -/
theorem review_headline :
    ∃ lam : ℕ → ℕ,
      (∀ i, {m | m % 2 = 1 ∧ lam m = i}.Infinite) ∧
      ∀ b : ℕ, 2 ≤ b → ∀ c : ℕ → ℤ, (∃ H : ℕ, ∀ i, |c i| ≤ H) → (∃ i j, c i ≠ c j) →
        NormalIn b (∑' m : ℕ,
          if m % 2 = 1 then (c (lam m) : ℝ) * (2 / ((m : ℝ) * 3 ^ m)) else 0) :=
  ⟨labels, infinite_label, fun b hb _ ⟨_, hc⟩ hv => normal_patterns b hb hc hv⟩

/-! 2. Every label below index 3^216 is zero. -/
theorem review_zero_before (m : ℕ) (hm : m < 3 ^ 216) : labels m = 0 := by
  have h215 : width 215 = 1 := by decide
  have hs : labels m = state 216 m := stable hm
  have h : state 216 m < width 215 := by
    show view 215 (state 215) (choose 215 (state 215)) m < width 215
    exact view_lt _ _ _ (state_lt 215) m
  omega

theorem review_first_block {r : ℕ} (hc : 0 < count r) (t : Fin (width r))
    (ht : 3 ^ r + 2 * t.val < 3 ^ (r + 1)) :
    labels (3 ^ r + 2 * t.val) = ((choose r (state r) 0).symm t).val := by
  have h : place r 0 t.val = 3 ^ r + 2 * t.val := by simp [place, first]
  rw [← h] at ht ⊢
  rw [stable ht]
  exact view_place r (state r) (choose r (state r)) hc t

/-! 3. Label one appears at index 3^216 or 3^216+2 (which one is not computed). -/
theorem review_first_nonzero :
    (labels (3 ^ 216) = 1 ∧ labels (3 ^ 216 + 2) = 0) ∨
    (labels (3 ^ 216) = 0 ∧ labels (3 ^ 216 + 2) = 1) := by
  have hw : width 216 = 2 := by decide
  have h3 : 3 ≤ 3 ^ 216 := Nat.le_self_pow (by norm_num) 3
  have hc : 0 < count 216 := by
    unfold count
    exact Nat.div_pos (by omega) (by omega)
  have h0 := review_first_block (r := 216) hc ⟨0, by omega⟩ (by rw [pow3_succ]; simp only; omega)
  have h1 := review_first_block (r := 216) hc ⟨1, by omega⟩ (by rw [pow3_succ]; simp only; omega)
  simp only [mul_zero, add_zero, mul_one] at h0 h1
  have hne : ((choose 216 (state 216) 0).symm ⟨0, by omega⟩).val ≠
      ((choose 216 (state 216) 0).symm ⟨1, by omega⟩).val := by
    intro e
    have := (choose 216 (state 216) 0).symm.injective (Fin.ext e)
    exact absurd (congrArg Fin.val this) (by simp)
  have l0 := ((choose 216 (state 216) 0).symm ⟨0, by omega⟩).isLt
  have l1 := ((choose 216 (state 216) 0).symm ⟨1, by omega⟩).isLt
  omega

/-! 4. The excluded constant rows are exactly integer multiples of ln 2. -/
theorem review_constant (lam : ℕ → ℕ) (z : ℤ) : value lam (fun _ => z) = z * Real.log 2 := by
  have hg : Function.Injective (fun k : ℕ => 2 * k + 1) := fun a b h => by
    simp only at h; omega
  unfold value
  rw [← hg.tsum_eq (f := oddTerm lam (fun _ => z))]
  · have h := (Real.hasSum_log_sub_log_of_abs_lt_one (x := 1 / 3)
      (by rw [abs_of_pos] <;> norm_num)).mul_left (z : ℝ)
    rw [show Real.log (1 + 1 / 3) - Real.log (1 - 1 / 3) = Real.log 2 by
      rw [← Real.log_div (by norm_num) (by norm_num)]; norm_num] at h
    rw [← h.tsum_eq]
    refine tsum_congr fun k => ?_
    have : (2 * k + 1) % 2 = 1 := by omega
    simp only [oddTerm, this, ite_true, aval]
    push_cast
    rw [one_div_pow]
    field_simp
  · intro m hm
    simp only [Function.mem_support, oddTerm] at hm
    split at hm
    next h => exact ⟨m / 2, by show 2 * (m / 2) + 1 = m; omega⟩
    · exact absurd rfl hm

/-! 5. Computability of the label chain. -/
open Lean in
run_cmd do
  let env ← getEnv
  let mut todo : List Name := [``NormalityChecker.Phase86Det.labels]
  let mut seen : NameSet := {}
  while !todo.isEmpty do
    let n := todo.head!
    todo := todo.tail!
    if seen.contains n then continue
    seen := seen.insert n
    if let some (.defnInfo d) := env.find? n then
      todo := d.value.getUsedConstants.toList ++ todo
  let mine := seen.toList.filter fun n => (`NormalityChecker).isPrefixOf n
  let bad := mine.filter fun n => isNoncomputable env n
  unless bad.isEmpty do throwError "noncomputable in labels closure: {bad}"
  unless isNoncomputable env ``NormalityChecker.Phase86Det.cavg do
    throwError "positive control failed"
  logInfo m!"labels closure ({mine.length} project constants): {mine}"

/-! 6. Schedule, exact clock and feasible labels. -/
#guard (List.range 216).all fun r => width r == 1
#guard width 216 == 2 && width 729 == 3
#guard (List.range 200).all fun n => clock 3 n == n && clock 9 n == 2 * n && clock 27 n == 3 * n
#guard (List.range 200).all fun n => 3 ^ clock 2 n ≤ 2 ^ n && 2 ^ n < 3 ^ (clock 2 n + 1)
#guard labels 0 == 0 && labels 1 == 0 && labels (10 ^ 9 + 1) == 0
#guard labels (3 ^ 215) == 0 && labels (3 ^ 216 - 2) == 0

/-! 7. Tie order: lexicographic on the slot-to-label list, not on the permutation. -/
attribute [local instance] order
def slots (p : P 729) : List ℕ := List.ofFn fun t => (p.symm t).val

#guard ((Finset.univ : Finset (P 729)).sort (· ≤ ·)).map slots ==
  [[0,1,2], [0,2,1], [1,0,2], [1,2,0], [2,0,1], [2,1,0]]
#guard slots (pick (fun _ : P 729 => 0)) == [0,1,2]
#guard slots (pick (fun a : P 729 => if slots a = [1,2,0] ∨ slots a = [2,0,1] then 0 else 1))
  == [1,2,0]

/-! 8. Independent brute-force oracle for `forecast` and `descend` (q = 3, three children). -/
def leaf (s t : ℕ) (l : List (Fin 3)) : ℚ :=
  let a := (l.getD 0 0).val
  let b := (l.getD 1 0).val
  let c := (l.getD 2 0).val
  ((((s + 7 * a + 3 * b + 5 * c + 2 * t) * (b + 2 * c + s % 5 + 1) + a * c) % (2 + s % 9) : ℕ) : ℚ)
    - (s % 3 : ℕ)

def words : ℕ → List (List (Fin 3))
  | 0 => [[]]
  | k + 1 => (words k).flatMap fun w => [w ++ [0], w ++ [1], w ++ [2]]

def brute (s t : ℕ) (pre : List (Fin 3)) : ℚ :=
  ((words (3 - pre.length)).map fun w => leaf s t (pre ++ w)).sum / 3 ^ (3 - pre.length)

def bruteStep (s : ℕ) (pre : List (Fin 3)) : List (Fin 3) :=
  let e (a : Fin 3) := brute s 0 (pre ++ [a]) ^ 2 + brute s 1 (pre ++ [a]) ^ 2
  let best : Fin 3 := if e 1 < e 0 then 1 else 0
  let best : Fin 3 := if e 2 < e best then 2 else best
  pre ++ [best]

def test (s : ℕ) (t : Fin 2) (x : Path (Fin 3)) : ℚ := leaf s t.val [x 0, x 1, x 2]
def mk (l : List (Fin 3)) : Path (Fin 3) := fun n => l.getD n 0

#guard (List.range 300).all fun s =>
  let got := descend 3 univ (test s) 3 (fun _ => 0)
  [got 0, got 1, got 2] == bruteStep s (bruteStep s (bruteStep s []))
#guard (List.range 40).all fun s => (List.range 4).all fun k =>
  (words 3).all fun w => (List.finRange 2).all fun t =>
    forecast 3 (test s t) k (mk w) == brute s t.val (w.take (3 - k))
/-- Number of seeds with a genuine first-step tie, to show the tie rule is exercised. -/
def ties : ℕ := ((List.range 300).filter fun s =>
  let e (a : Fin 3) := brute s 0 [a] ^ 2 + brute s 1 [a] ^ 2
  let m := min (e 0) (min (e 1) (e 2))
  decide (2 ≤ ((List.finRange 3).filter fun a => e a = m).length)).length
#eval ties

/-! 9. Printed definitions and axioms. -/
#print NormalityChecker.Phase86Det.choose
#print NormalityChecker.Phase85Deterministic.PrefixSmall
#check @NormalityChecker.Phase86Det.stable
#check @NormalityChecker.Phase86Det.view_update
#check @NormalityChecker.Phase86Det.delta_inactive
#check @NormalityChecker.Phase86Det.total_step
#check @NormalityChecker.Phase86Det.incidence
#check @NormalityChecker.Phase86Det.synthesis
#check @NormalityChecker.Phase86Det.majorant_small
#print axioms NormalityChecker.Phase86Det.labels
#print axioms review_headline
#print axioms review_zero_before
#print axioms review_first_nonzero
#print axioms review_constant

/-! 10. The axiom test discriminates: a planted axiom is reported. -/
axiom review_canary : False
theorem review_uses_canary : False := review_canary
open Lean in
run_cmd do
  let axs ← collectAxioms ``review_uses_canary
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  unless axs.any (fun a => !allowed.contains a) do throwError "canary not detected"
  logInfo m!"canary detected: {axs}"
~~~
