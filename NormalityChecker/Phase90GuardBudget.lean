module

public import NormalityChecker.Phase89JointPolynomial

/-!
# Phase 90 Guard Budget: Forced-Choice Stability on the Real Score Tree

Proves that permitting an arbitrary budget of forced choices on the exact
Phase 86/89 score tree (`descendWith`) preserves the energy/square-root bound,
retains all earlier history (including earlier forced choices) in every
conditional mean (`forecast`), contributes a vanishing normalized error
whenever the forced count per shell is `o(K r * 3^(r/2))` (in particular, at
most `r` forced choices per shell at arbitrary locations), and preserves all
Phase 89 joint-normality, word-frequency, polynomial-normality, and
transcendence conclusions (including the lower-degree derivative descent) on
the perturbed history.
-/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase90Guard
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly Phase89Joint Phase88Boxes SimpleNormalityKernel
open Phase87Square (zero_bounded lower cuts tail_coarse cost cost_small tangent tangent_mean
  real_mass real_mesh_small)

open Function
attribute [local instance] order

section ForcedTree
variable {A T : Type} [Fintype A] [Inhabited A] [LinearOrder A]

/-- Tree descent on `Path A` allowing an arbitrary `override j x : Option A`
at each disclosure `j = q - 1 - k`. When `override j x = some a`, block `j` is
forced to `a`; when `none`, block `j` uses the ordinary greedy `pick`. -/
def descendWith (q : ℕ) (s : Finset T) (f : T → Path A → ℚ)
    (override : ℕ → Path A → Option A) : ℕ → Path A → Path A
  | 0, x => x
  | k + 1, x =>
    let j := q - 1 - k
    let chosen := match override j x with
      | some a => a
      | none => pick fun a => energy q s f k (update x j a)
    descendWith q s f override k (update x j chosen)

/-- Exact count of forced (non-greedy) choices made along `descendWith`. -/
def forcedSteps (q : ℕ) (s : Finset T) (f : T → Path A → ℚ)
    (override : ℕ → Path A → Option A) : ℕ → Path A → ℕ
  | 0, _ => 0
  | k + 1, x =>
    let j := q - 1 - k
    match override j x with
    | some a => 1 + forcedSteps q s f override k (update x j a)
    | none =>
      let chosen := pick fun a => energy q s f k (update x j a)
      forcedSteps q s f override k (update x j chosen)

theorem forcedSteps_le (q : ℕ) (s : Finset T) (f : T → Path A → ℚ)
    (override : ℕ → Path A → Option A) (k : ℕ) (x : Path A) :
    forcedSteps q s f override k x ≤ k := by
  induction k generalizing x with
  | zero => exact le_rfl
  | succ k ih =>
    dsimp only [forcedSteps]
    cases override (q - 1 - k) x with
    | some a =>
      dsimp only
      have := ih (update x (q - 1 - k) a)
      omega
    | none => exact (ih _).trans (Nat.le_succ _)

/-- Earlier disclosed blocks (`i < q - k`) are never modified by `descendWith`. -/
theorem descendWith_lt (q : ℕ) (s : Finset T) (f : T → Path A → ℚ)
    (override : ℕ → Path A → Option A) {k : ℕ} (hk : k ≤ q) (x : Path A)
    {i : ℕ} (hi : i < q - k) :
    descendWith q s f override k x i = x i := by
  induction k generalizing x with
  | zero => rfl
  | succ k ih =>
    have hne : i ≠ q - 1 - k := by omega
    unfold descendWith
    dsimp only
    rw [ih (by omega) _ (by omega), update_of_ne hne]

/-- If `override` returns `none` outside a finite set `R`, then the number of
forced steps during `descendWith` is bounded by the number of elements of `R`
in `[q - k, q)`. -/
theorem forcedSteps_le_filter_card (q : ℕ) (s : Finset T) (f : T → Path A → ℚ)
    (override : ℕ → Path A → Option A) (R : Finset ℕ)
    (hR : ∀ j x, j ∉ R → override j x = none) {k : ℕ} (hk : k ≤ q) (x : Path A) :
    forcedSteps q s f override k x ≤ (R.filter (fun j => q - k ≤ j)).card := by
  induction k generalizing x with
  | zero => simp [forcedSteps]
  | succ k ih =>
    let j0 := q - 1 - k
    unfold forcedSteps
    dsimp only
    cases ho : override j0 x with
    | some a =>
      have hj0 : j0 ∈ R := by
        by_contra hnot
        rw [hR j0 x hnot] at ho
        cases ho
      have hsplit : R.filter (fun j => q - (k + 1) ≤ j) =
          insert j0 (R.filter (fun j => q - k ≤ j)) := by
        ext j
        simp only [mem_filter, mem_insert]
        constructor
        · intro ⟨h1, h2⟩
          by_cases he : j = j0
          · exact Or.inl he
          · exact Or.inr ⟨h1, by omega⟩
        · rintro (rfl | ⟨h1, h2⟩)
          · exact ⟨hj0, by omega⟩
          · exact ⟨h1, by omega⟩
      have hnotmem : j0 ∉ R.filter (fun j => q - k ≤ j) := by
        simp only [mem_filter, not_and]
        intro _
        omega
      rw [hsplit, card_insert_of_notMem hnotmem]
      dsimp only
      have hih := ih (by omega) (update x (q - 1 - k) a)
      omega
    | none =>
      refine (ih (by omega) _).trans (card_le_card fun j hj => ?_)
      simp only [mem_filter] at hj ⊢
      exact ⟨hj.1, by omega⟩

theorem forcedSteps_le_card (q : ℕ) (s : Finset T) (f : T → Path A → ℚ)
    (override : ℕ → Path A → Option A) (R : Finset ℕ)
    (hR : ∀ j x, j ∉ R → override j x = none) {k : ℕ} (hk : k ≤ q) (x : Path A) :
    forcedSteps q s f override k x ≤ R.card :=
  (forcedSteps_le_filter_card q s f override R hR hk x).trans (card_le_card (filter_subset _ _))

/-- If `override` always returns `none`, `descendWith` reduces identically to
the original greedy `descend`. -/
theorem descendWith_none (q : ℕ) (s : Finset T) (f : T → Path A → ℚ)
    (k : ℕ) (x : Path A) :
    descendWith q s f (fun _ _ => none) k x = descend q s f k x := by
  induction k generalizing x with
  | zero => rfl
  | succ k ih =>
    simp only [descendWith, descend, ih]

/-- Elementary Euclidean triangle inequality for finite sums of squares:
if `|v t - u t| ≤ L` on `s`, then `√(∑ v^2) ≤ √(∑ u^2) + √(s.card) * L`. -/
private lemma sqrt_sum_sq_step {s : Finset T} {u v : T → ℝ} {L : ℝ} (hL : 0 ≤ L)
    (hdiff : ∀ t ∈ s, |v t - u t| ≤ L) :
    Real.sqrt (∑ t ∈ s, v t ^ 2) ≤
      Real.sqrt (∑ t ∈ s, u t ^ 2) + Real.sqrt (s.card : ℝ) * L := by
  have hu0 : 0 ≤ ∑ t ∈ s, u t ^ 2 := sum_nonneg fun _ _ => sq_nonneg _
  have hd0 : 0 ≤ ∑ t ∈ s, (v t - u t) ^ 2 := sum_nonneg fun _ _ => sq_nonneg _
  have hdv : ∑ t ∈ s, (v t - u t) ^ 2 ≤ (s.card : ℝ) * L ^ 2 := by
    calc
      ∑ t ∈ s, (v t - u t) ^ 2 ≤ ∑ _t ∈ s, L ^ 2 := by
        refine sum_le_sum fun t ht => ?_
        rw [← sq_abs (v t - u t)]
        exact sq_le_sq.mpr (by rw [abs_of_nonneg hL, abs_abs]; exact hdiff t ht)
      _ = (s.card : ℝ) * L ^ 2 := by simp [nsmul_eq_mul]
  have hcs : (∑ t ∈ s, u t * (v t - u t)) ^ 2 ≤
      (∑ t ∈ s, u t ^ 2) * (∑ t ∈ s, (v t - u t) ^ 2) :=
    sum_mul_sq_le_sq_mul_sq s u (fun t => v t - u t)
  have hcross : ∑ t ∈ s, u t * (v t - u t) ≤
      Real.sqrt (∑ t ∈ s, u t ^ 2) * Real.sqrt (∑ t ∈ s, (v t - u t) ^ 2) := by
    rw [← Real.sqrt_mul hu0]
    exact Real.le_sqrt_of_sq_le hcs
  have hsq : ∑ t ∈ s, v t ^ 2 ≤
      (Real.sqrt (∑ t ∈ s, u t ^ 2) + Real.sqrt (s.card : ℝ) * L) ^ 2 := by
    have hexp : ∑ t ∈ s, v t ^ 2 =
        ∑ t ∈ s, u t ^ 2 + 2 * (∑ t ∈ s, u t * (v t - u t)) + ∑ t ∈ s, (v t - u t) ^ 2 := by
      rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib]
      refine sum_congr rfl fun t _ => ?_
      ring
    have hsqrt_d : Real.sqrt (∑ t ∈ s, (v t - u t) ^ 2) ≤ Real.sqrt (s.card : ℝ) * L := by
      calc
        Real.sqrt (∑ t ∈ s, (v t - u t) ^ 2) ≤ Real.sqrt ((s.card : ℝ) * L ^ 2) :=
          Real.sqrt_le_sqrt hdv
        _ = Real.sqrt (s.card : ℝ) * L := by
          rw [Real.sqrt_mul (Nat.cast_nonneg _), Real.sqrt_sq hL]
    have hsq_rhs : (Real.sqrt (∑ t ∈ s, u t ^ 2) + Real.sqrt (s.card : ℝ) * L) ^ 2 =
        (∑ t ∈ s, u t ^ 2) + 2 * (Real.sqrt (∑ t ∈ s, u t ^ 2) * (Real.sqrt (s.card : ℝ) * L)) +
          (s.card : ℝ) * L ^ 2 := by
      rw [add_sq, Real.sq_sqrt hu0, mul_pow, Real.sq_sqrt (Nat.cast_nonneg _)]
      ring
    rw [hexp, hsq_rhs]
    have h2 : ∑ t ∈ s, u t * (v t - u t) ≤
        Real.sqrt (∑ t ∈ s, u t ^ 2) * (Real.sqrt (s.card : ℝ) * L) :=
      hcross.trans (mul_le_mul_of_nonneg_left hsqrt_d (Real.sqrt_nonneg _))
    linarith
  exact Real.sqrt_le_iff.mpr ⟨by positivity, hsq⟩

/-- Monotonicity shift under square roots: if `√a ≤ √b + d` with `a, b, c, d ≥ 0`,
then `√(a + c) ≤ √(b + c) + d`. -/
private lemma sqrt_add_shift {a b c d : ℝ} (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (h : Real.sqrt a ≤ Real.sqrt b + d) :
    Real.sqrt (a + c) ≤ Real.sqrt (b + c) + d := by
  have ha : a ≤ (Real.sqrt b + d) ^ 2 := by
    by_cases ha0 : 0 ≤ a
    · calc
        a = (Real.sqrt a) ^ 2 := (Real.sq_sqrt ha0).symm
        _ ≤ (Real.sqrt b + d) ^ 2 := sq_le_sq' (by linarith [Real.sqrt_nonneg a, Real.sqrt_nonneg b]) h
    · nlinarith [sq_nonneg (Real.sqrt b + d)]
  have hbc : Real.sqrt b ≤ Real.sqrt (b + c) := Real.sqrt_le_sqrt (by linarith)
  have hsq : a + c ≤ (Real.sqrt (b + c) + d) ^ 2 := by
    have h1 : (Real.sqrt b + d) ^ 2 = b + 2 * d * Real.sqrt b + d ^ 2 := by
      rw [add_sq, Real.sq_sqrt hb]; ring
    have h2 : (Real.sqrt (b + c) + d) ^ 2 = b + c + 2 * d * Real.sqrt (b + c) + d ^ 2 := by
      rw [add_sq, Real.sq_sqrt (by linarith)]; ring
    nlinarith
  exact Real.sqrt_le_iff.mpr ⟨by positivity, hsq⟩

/-- Single-step greedy energy bound (identical to `Phase86DetTree.descend_le`). -/
theorem greedy_energy_step {q : ℕ} {s : Finset T} {f : T → Path A → ℚ} {L : ℚ}
    {k : ℕ} {x : Path A}
    (inc : ∀ a, ∀ t ∈ s,
      |forecast q (f t) k (update x (q - 1 - k) a) - forecast q (f t) (k + 1) x| ≤ L) :
    let j := q - 1 - k
    let chosen := pick fun a => energy q s f k (update x j a)
    energy q s f k (update x j chosen) ≤ energy q s f (k + 1) x + s.card * L ^ 2 := by
  dsimp only
  let y := fun a : A => update x (q - 1 - k) a
  let g := fun a => energy q s f k (y a)
  have hm : g (pick g) ≤ avg g :=
    (avg_const (A := A) _).symm.le.trans (avg_mono fun b => (pick_spec g b).1)
  have hb : avg g ≤ energy q s f (k + 1) x + s.card * L ^ 2 := by
    unfold g energy
    rw [avg_sum, ← nsmul_eq_mul, ← sum_const, ← sum_add_distrib]
    refine sum_le_sum fun t ht => ?_
    let z := fun a => forecast q (f t) k (y a)
    let m := avg z
    change avg (fun a => z a ^ 2) ≤ m ^ 2 + L ^ 2
    have h : avg (fun a => z a ^ 2) ≤ avg (fun a => 2 * m * z a - (m ^ 2 - L ^ 2)) := by
      apply avg_mono
      intro a
      have h' : |z a - m| ≤ L := inc a t ht
      nlinarith [(abs_le.mp h').1, (abs_le.mp h').2]
    rw [avg_sub, avg_const, show avg (fun a => 2 * m * z a) = 2 * m * m by
      unfold m avg; rw [← mul_sum, mul_div_assoc]] at h
    linarith
  exact hm.trans hb

omit [Inhabited A] [LinearOrder A] in
/-- Single-step forced-choice square-root energy bound: an ARBITRARY choice `a : A`
increases `√energy` by at most `√(s.card) * L`. -/
theorem forced_energy_step {q : ℕ} {s : Finset T} {f : T → Path A → ℚ} {L : ℚ} (hL : 0 ≤ L)
    {k : ℕ} {x : Path A} (a : A)
    (inc : ∀ t ∈ s,
      |forecast q (f t) k (update x (q - 1 - k) a) - forecast q (f t) (k + 1) x| ≤ L) :
    Real.sqrt (energy q s f k (update x (q - 1 - k) a) : ℝ) ≤
      Real.sqrt (energy q s f (k + 1) x : ℝ) + Real.sqrt (s.card : ℝ) * (L : ℝ) := by
  have hcast : ∀ y, (energy q s f k y : ℝ) = ∑ t ∈ s, (forecast q (f t) k y : ℝ) ^ 2 := by
    intro y; simp [energy]
  have hcast' : (energy q s f (k + 1) x : ℝ) = ∑ t ∈ s, (forecast q (f t) (k + 1) x : ℝ) ^ 2 := by
    simp [energy]
  rw [hcast, hcast']
  refine sqrt_sum_sq_step (by exact_mod_cast hL) fun t ht => ?_
  exact_mod_cast inc t ht

/-- **Robust Forced-Choice Budget Lemma on the Real Score Tree.**
Starting from depth `k ≤ q`, after `g = k - f₀` greedy steps and `f₀ = forcedSteps`
arbitrary forced steps, the terminal square-root energy satisfies
`√E_0 ≤ √(E_k + g * s.card * L^2) + f₀ * √(s.card) * L`. -/
theorem descendWith_sqrt_energy_le (q : ℕ) (s : Finset T) (f : T → Path A → ℚ)
    (override : ℕ → Path A → Option A) {L : ℚ} (hL : 0 ≤ L)
    (inc : ∀ k < q, ∀ x a, ∀ t ∈ s,
      |forecast q (f t) k (update x (q - 1 - k) a) - forecast q (f t) (k + 1) x| ≤ L)
    {k : ℕ} (hk : k ≤ q) (x : Path A) :
    let leaf := descendWith q s f override k x
    let f0 := forcedSteps q s f override k x
    Real.sqrt (energy q s f 0 leaf : ℝ) ≤
      Real.sqrt ((energy q s f k x : ℝ) +
        ((k - f0 : ℕ) : ℝ) * ((s.card : ℝ) * (L : ℝ) ^ 2)) +
      (f0 : ℝ) * (Real.sqrt (s.card : ℝ) * (L : ℝ)) := by
  induction k generalizing x with
  | zero =>
    simp [descendWith, forcedSteps]
  | succ k ih =>
    let j := q - 1 - k
    have hEk0 : (0 : ℝ) ≤ (energy q s f (k + 1) x : ℝ) := by
      exact_mod_cast (sum_nonneg fun _ _ => sq_nonneg _ : (0 : ℚ) ≤ energy q s f (k + 1) x)
    have hL0 : (0 : ℝ) ≤ (L : ℝ) := by exact_mod_cast hL
    cases ho : override j x with
    | some a =>
      have hstep := forced_energy_step hL a (inc k (by omega) x a)
      have hih := ih (by omega) (update x j a)
      dsimp only [descendWith, forcedSteps] at hih ⊢
      rw [ho]
      have hf_le : forcedSteps q s f override k (update x j a) ≤ k :=
        forcedSteps_le q s f override k (update x j a)
      have hsub : k + 1 - (1 + forcedSteps q s f override k (update x j a)) =
          k - forcedSteps q s f override k (update x j a) := by omega
      rw [hsub]
      have hshift := sqrt_add_shift hEk0
        (by positivity : (0 : ℝ) ≤
          ((k - forcedSteps q s f override k (update x j a) : ℕ) : ℝ) *
            ((s.card : ℝ) * (L : ℝ) ^ 2))
        (by positivity : (0 : ℝ) ≤ Real.sqrt (s.card : ℝ) * (L : ℝ))
        hstep
      push_cast
      linarith
    | none =>
      let chosen := pick fun a => energy q s f k (update x j a)
      have hstepQ := greedy_energy_step (q := q) (s := s) (f := f) (L := L) (k := k) (x := x)
        (fun a t ht => inc k (by omega) x a t ht)
      have hstep : (energy q s f k (update x j chosen) : ℝ) ≤
          (energy q s f (k + 1) x : ℝ) + (s.card : ℝ) * (L : ℝ) ^ 2 := by
        exact_mod_cast hstepQ
      have hih := ih (by omega) (update x j chosen)
      dsimp only [descendWith, forcedSteps] at hih ⊢
      rw [ho]
      have hf_le : forcedSteps q s f override k (update x j chosen) ≤ k :=
        forcedSteps_le q s f override k (update x j chosen)
      have hsub : k + 1 - forcedSteps q s f override k (update x j chosen) =
          (k - forcedSteps q s f override k (update x j chosen)) + 1 := by omega
      rw [hsub]
      have hrad : (energy q s f k (update x j chosen) : ℝ) +
          ((k - forcedSteps q s f override k (update x j chosen) : ℕ) : ℝ) *
            ((s.card : ℝ) * (L : ℝ) ^ 2) ≤
          (energy q s f (k + 1) x : ℝ) +
            (((k - forcedSteps q s f override k (update x j chosen)) + 1 : ℕ) : ℝ) *
              ((s.card : ℝ) * (L : ℝ) ^ 2) := by
        push_cast
        linarith
      linarith [Real.sqrt_le_sqrt hrad]

/-- Corollary from a zero-energy root: every individual test score at the leaf is
bounded in absolute value by `(√q + forcedSteps) * √(s.card) * L`. -/
theorem descendWith_score_le (q : ℕ) (s : Finset T) (f : T → Path A → ℚ)
    (override : ℕ → Path A → Option A) {L : ℚ} (hL : 0 ≤ L)
    (inc : ∀ k < q, ∀ x a, ∀ t ∈ s,
      |forecast q (f t) k (update x (q - 1 - k) a) - forecast q (f t) (k + 1) x| ≤ L)
    (x : Path A) (hz : energy q s f q x = 0) {t : T} (ht : t ∈ s) :
    |(f t (descendWith q s f override q x) : ℝ)| ≤
      (Real.sqrt (q : ℝ) + (forcedSteps q s f override q x : ℝ)) *
        (Real.sqrt (s.card : ℝ) * (L : ℝ)) := by
  have hL0 : (0 : ℝ) ≤ (L : ℝ) := by exact_mod_cast hL
  have h1 := descendWith_sqrt_energy_le q s f override hL inc le_rfl x
  dsimp only at h1
  rw [hz, Rat.cast_zero, zero_add] at h1
  have hsingle : (f t (descendWith q s f override q x) : ℝ) ^ 2 ≤
      (energy q s f 0 (descendWith q s f override q x) : ℝ) := by
    have hq : f t (descendWith q s f override q x) ^ 2 ≤
        energy q s f 0 (descendWith q s f override q x) :=
      single_le_sum (f := fun u => f u (descendWith q s f override q x) ^ 2)
        (fun _ _ => sq_nonneg _) ht
    exact_mod_cast hq
  have habs : |(f t (descendWith q s f override q x) : ℝ)| ≤
      Real.sqrt (energy q s f 0 (descendWith q s f override q x) : ℝ) := by
    rw [← Real.sqrt_sq_eq_abs]
    exact Real.sqrt_le_sqrt hsingle
  have hle_q : ((q - forcedSteps q s f override q x : ℕ) : ℝ) ≤ (q : ℝ) := by
    exact_mod_cast Nat.sub_le q _
  have hrad : Real.sqrt (((q - forcedSteps q s f override q x : ℕ) : ℝ) *
      ((s.card : ℝ) * (L : ℝ) ^ 2)) ≤
      Real.sqrt (q : ℝ) * (Real.sqrt (s.card : ℝ) * (L : ℝ)) := by
    rw [Real.sqrt_mul (Nat.cast_nonneg _), Real.sqrt_mul (Nat.cast_nonneg _), Real.sqrt_sq hL0]
    exact mul_le_mul_of_nonneg_right (Real.sqrt_le_sqrt hle_q) (by positivity)
  calc
    |(f t (descendWith q s f override q x) : ℝ)|
        ≤ Real.sqrt (energy q s f 0 (descendWith q s f override q x) : ℝ) := habs
    _ ≤ Real.sqrt (((q - forcedSteps q s f override q x : ℕ) : ℝ) *
          ((s.card : ℝ) * (L : ℝ) ^ 2)) +
        (forcedSteps q s f override q x : ℝ) * (Real.sqrt (s.card : ℝ) * (L : ℝ)) := h1
    _ ≤ Real.sqrt (q : ℝ) * (Real.sqrt (s.card : ℝ) * (L : ℝ)) +
        (forcedSteps q s f override q x : ℝ) * (Real.sqrt (s.card : ℝ) * (L : ℝ)) :=
      add_le_add hrad le_rfl
    _ = _ := by ring

end ForcedTree

section PerturbedNormality

/-- A shell-by-shell override rule: given shell `r`, the disclosed past `past`
from shells `< r`, block index `j`, and the current partial path `x` in shell `r`,
optionally force a permutation in `P r`. -/
abbrev Override := (r : ℕ) → (ℕ → ℕ) → ℕ → Path (P r) → Option (P r)

def perturbedChoose (ov : Override) (r : ℕ) (past : ℕ → ℕ) : Path (P r) :=
  if width r = 1 then fun _ => 1
  else descendWith (count r) univ (jointScore r past) (ov r past) (count r) (fun _ => 1)

def perturbedState (ov : Override) : ℕ → ℕ → ℕ
  | 0 => fun _ => 0
  | r + 1 => view r (perturbedState ov r) (perturbedChoose ov r (perturbedState ov r))

def perturbedLabels (ov : Override) (m : ℕ) : ℕ :=
  perturbedState ov (Nat.log 3 m + 1) m

def perturbedPath (ov : Override) (r : ℕ) : Path (P r) :=
  perturbedChoose ov r (perturbedState ov r)

def forcedCount (ov : Override) (r : ℕ) : ℕ :=
  if width r = 1 then 0
  else forcedSteps (count r) univ (jointScore r (perturbedState ov r))
    (ov r (perturbedState ov r)) (count r) (fun _ => 1)

noncomputable def perturbedX (ov : Override) : ℝ :=
  value (perturbedLabels ov) (singleLabel 0)

/-- The vanishing normalized forced-choice budget condition:
`forcedCount ov r / (K r * √(3^r)) → 0`. Note that ANY `forcedCount ov r ≤ r`
(or even `≤ 3^(r/2)`) satisfies this automatically. -/
def BudgetSmall (ov : Override) : Prop :=
  Tendsto (fun r : ℕ => (forcedCount ov r : ℝ) / ((K r : ℝ) * Real.sqrt ((3 : ℝ) ^ r)))
    atTop (𝓝 0)

theorem nat_sq_le_three_pow (r : ℕ) : r ^ 2 ≤ 3 ^ r := by
  induction r with
  | zero => decide
  | succ r ih =>
    match r with
    | 0 => decide
    | 1 => decide
    | 2 => decide
    | r + 3 =>
      rw [pow_succ]
      have h3 : (r + 3 + 1) ^ 2 ≤ (r + 3) ^ 2 * 3 := by
        simp only [sq]
        nlinarith
      exact h3.trans (Nat.mul_le_mul_right 3 ih)

theorem budgetSmall_of_eventually_le_r (ov : Override)
    (h : ∀ᶠ r in atTop, forcedCount ov r ≤ r) : BudgetSmall ov := by
  have hk : Tendsto (fun r : ℕ => (1 : ℝ) / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  refine squeeze_zero' (Eventually.of_forall fun r => by positivity) ?_ hk
  filter_upwards [h] with r hr
  have hsq : (r : ℝ) ≤ Real.sqrt ((3 : ℝ) ^ r) := by
    refine Real.le_sqrt_of_sq_le ?_
    exact_mod_cast nat_sq_le_three_pow r
  have hf : (forcedCount ov r : ℝ) ≤ Real.sqrt ((3 : ℝ) ^ r) :=
    (Nat.cast_le.mpr hr).trans hsq
  have hk0 : (0 : ℝ) < K r := by exact_mod_cast kpos r
  have hs0 : (0 : ℝ) < Real.sqrt ((3 : ℝ) ^ r) := Real.sqrt_pos.mpr (by positivity)
  rw [div_le_div_iff₀ (by positivity) hk0]
  nlinarith

theorem perturbedStable (ov : Override) {r m : ℕ} (hm : m < 3 ^ r) :
    perturbedLabels ov m = perturbedState ov r m := by
  induction r with
  | zero =>
    have : m = 0 := by simpa using hm
    subst m
    simp [perturbedLabels, perturbedState, view]
  | succ r ih =>
    by_cases h : m < 3 ^ r
    · rw [ih h, perturbedState, view, ite_eq_left h]
    · have hp : m ≠ 0 := by
        have : 0 < 3 ^ r := by positivity
        omega
      rw [perturbedLabels, (Nat.log_eq_iff (Or.inr ⟨by decide, hp⟩)).mpr ⟨le_of_not_gt h, hm⟩]

theorem perturbedLabels_one (ov : Override) : perturbedLabels ov 1 = 0 := by
  have hlog : Nat.log 3 1 = 0 := by decide
  have hw0 : width 0 = 1 := by decide
  have hc0 : count 0 = 1 := by decide
  simp [perturbedLabels, hlog, perturbedState, perturbedChoose, hw0, view, index, hc0]
  rfl

theorem perturbedX_lower (ov : Override) : 2 / 3 ≤ perturbedX ov := by
  have h1 : oddTerm (perturbedLabels ov) (singleLabel 0) 1 = 2 / 3 := by
    norm_num [oddTerm, singleLabel, perturbedLabels_one ov, aval]
  rw [← h1]
  apply (summable_oddTerm (perturbedLabels ov) zero_bounded).le_tsum 1
  intro m _
  unfold oddTerm singleLabel
  have := aval_nonneg m
  split_ifs <;> simp_all

theorem perturbedX_pos (ov : Override) : 0 < perturbedX ov := by
  linarith [perturbedX_lower ov]

theorem perturbed_selected_score (ov : Override) {r : ℕ} (h : 20 ≤ K r) (t : Tests r) :
    |(jointScore r (perturbedState ov r) t (perturbedPath ov r) : ℝ)| * (K r : ℝ) ^ 2 ≤
      (3 : ℝ) ^ r + (forcedCount ov r : ℝ) * Real.sqrt ((3 : ℝ) ^ r) := by
  have hw : width r ≠ 1 := by unfold width; omega
  let q := count r
  have hz (u : Tests r) (x : Path (P r)) :
      forecast q (jointScore r (perturbedState ov r) u) q x = 0 := by
    unfold jointScore jointTotal
    rw [forecast_sum]
    refine sum_eq_zero fun n hn => ?_
    obtain ⟨_, _, hu, hl, _⟩ := mem_filter.mp hn
    exact forecast_cancel _ _ _ le_rfl (by omega) (geometry hl hu).1 _
  have h0 : energy q univ (jointScore r (perturbedState ov r)) q (fun _ => 1) = 0 := by
    simp [energy, hz]
  have hstep : ∀ k < q, ∀ x a, ∀ u ∈ (univ : Finset (Tests r)),
      |forecast q (jointScore r (perturbedState ov r) u) k (update x (q - 1 - k) a) -
       forecast q (jointScore r (perturbedState ov r) u) (k + 1) x| ≤ (16 * K r : ℚ) :=
    fun _ hk x a u _ => jointTotal_step (by omega) hk _ _ _ x a
  have hsc := descendWith_score_le q univ (jointScore r (perturbedState ov r))
    (ov r (perturbedState ov r)) (L := (16 * K r : ℚ)) (by positivity) hstep
    (fun _ => 1) h0 (mem_univ t)
  have hpath : perturbedPath ov r =
      descendWith q univ (jointScore r (perturbedState ov r))
        (ov r (perturbedState ov r)) q (fun _ => 1) := by
    simp [perturbedPath, perturbedChoose, hw, q]
  have hf : forcedCount ov r =
      forcedSteps q univ (jointScore r (perturbedState ov r))
        (ov r (perturbedState ov r)) q (fun _ => 1) := by
    simp [forcedCount, hw, q]
  rw [← hpath, ← hf, card_univ] at hsc
  have hbud : (Fintype.card (Tests r) : ℝ) * (16 * K r : ℝ) ^ 2 * (K r : ℝ) ^ 4 ≤ (3 : ℝ) ^ r := by
    exact_mod_cast budget h
  have hD : Real.sqrt (Fintype.card (Tests r) : ℝ) * (16 * K r : ℝ) * (K r : ℝ) ^ 2 ≤
      Real.sqrt ((3 : ℝ) ^ r) := by
    refine Real.le_sqrt_of_sq_le ?_
    rw [mul_pow, mul_pow, Real.sq_sqrt (Nat.cast_nonneg _), ← pow_mul]
    simpa [show 2 * 2 = 4 by decide] using hbud
  have hq : Real.sqrt (q : ℝ) ≤ Real.sqrt ((3 : ℝ) ^ r) :=
    Real.sqrt_le_sqrt (by exact_mod_cast (show q ≤ 3 ^ r from Nat.div_le_self _ _))
  have hmul : |(jointScore r (perturbedState ov r) t (perturbedPath ov r) : ℝ)| * (K r : ℝ) ^ 2 ≤
      (Real.sqrt (q : ℝ) + (forcedCount ov r : ℝ)) *
        (Real.sqrt (Fintype.card (Tests r) : ℝ) * (16 * K r : ℝ) * (K r : ℝ) ^ 2) := by
    have hcast : ((16 * K r : ℚ) : ℝ) = (16 * K r : ℝ) := by push_cast; rfl
    rw [hcast] at hsc
    calc
      |(jointScore r (perturbedState ov r) t (perturbedPath ov r) : ℝ)| * (K r : ℝ) ^ 2
          ≤ ((Real.sqrt (q : ℝ) + (forcedCount ov r : ℝ)) *
              (Real.sqrt (Fintype.card (Tests r) : ℝ) * (16 * K r : ℝ))) * (K r : ℝ) ^ 2 :=
        mul_le_mul_of_nonneg_right hsc (by positivity)
      _ = _ := by ring
  calc
    |(jointScore r (perturbedState ov r) t (perturbedPath ov r) : ℝ)| * (K r : ℝ) ^ 2
        ≤ (Real.sqrt (q : ℝ) + (forcedCount ov r : ℝ)) * Real.sqrt ((3 : ℝ) ^ r) :=
      hmul.trans (mul_le_mul_of_nonneg_left hD (by positivity))
    _ ≤ (Real.sqrt ((3 : ℝ) ^ r) + (forcedCount ov r : ℝ)) * Real.sqrt ((3 : ℝ) ^ r) :=
      mul_le_mul_of_nonneg_right (add_le_add hq le_rfl) (Real.sqrt_nonneg _)
    _ = (3 : ℝ) ^ r + (forcedCount ov r : ℝ) * Real.sqrt ((3 : ℝ) ^ r) := by
      rw [add_mul, Real.mul_self_sqrt (by positivity)]

theorem perturbed_grid_total (ov : Override) {D r b j i : ℕ} (h : 20 ≤ K r) (hb : 2 ≤ b)
    (hb' : b ≤ K r) (hj : j ≤ 6 * K r) (hi : i < K r) {c : Fin D → ℤ}
    (hw : D ≤ width r) (hc : ∀ l, |c l| ≤ (K r : ℤ)) :
    |(jointTotal r b (j * stride r) c (perturbedState ov r) i (perturbedPath ov r) : ℝ)| *
      (K r : ℝ) ^ 2 ≤ (3 : ℝ) ^ r + (forcedCount ov r : ℝ) * Real.sqrt ((3 : ℝ) ^ r) := by
  let p : Fin (width r) → ℤ := fun l => if h : l.val < D then c ⟨l.val, h⟩ else 0
  have hp (l) : |p l| ≤ (K r : ℤ) := by
    unfold p
    split
    · apply hc
    · simp
  let u : Row r := fun l => ⟨(p l + K r).toNat, by have := abs_le.mp (hp l); omega⟩
  have hu : Phase89Joint.decode u = p := by
    funext l
    dsimp only [Phase89Joint.decode, u]
    have := abs_le.mp (hp l)
    omega
  have pad (v : ℚ) : polyQ c v = polyQ p v := by
    apply Fintype.sum_of_injective (Fin.castLE hw) (Fin.castLE_injective hw)
    · intro l hl
      have h : ¬ l.val < D := fun e => hl ⟨⟨l.val, e⟩, rfl⟩
      simp [p, h]
    · intro l
      simp [p, l.isLt]
  let t : Tests r := (⟨b - 2, by omega⟩, u, ⟨j, by omega⟩, ⟨i, hi⟩)
  have ht := perturbed_selected_score ov h t
  simp only [jointScore, t, Nat.sub_add_cancel hb, hu] at ht
  have hobs (n : ℕ) : jointObsBin r b n c (perturbedState ov r) i =
      jointObsBin r b n p (perturbedState ov r) i := by
    funext x
    simp only [jointObsBin, jointTurn, pad]
    rfl
  simpa only [jointTotal, jointDelta, hobs] using ht

theorem perturbed_synthesis (ov : Override) {D r b j : ℕ} (hr : 20 ≤ K r) (hb : 2 ≤ b)
    (hb' : b ≤ K r) (hj : j ≤ 6 * K r) {c : Fin D → ℤ}
    (hw : D ≤ width r) (hc : ∀ l, |c l| ≤ (K r : ℤ)) :
    ‖∑ n ∈ starts r b (j * stride r),
      jointReconstructed r b n c (perturbedState ov r) (perturbedPath ov r)‖ ≤
      (1 / (K r : ℝ) +
        (forcedCount ov r : ℝ) / ((K r : ℝ) * Real.sqrt ((3 : ℝ) ^ r))) * (3 : ℝ) ^ r := by
  have hk := kpos r
  have hkR : (0 : ℝ) < K r := by exact_mod_cast hk
  have h3R : (0 : ℝ) < (3 : ℝ) ^ r := by positivity
  have hs3 : Real.sqrt ((3 : ℝ) ^ r) * Real.sqrt ((3 : ℝ) ^ r) = (3 : ℝ) ^ r :=
    Real.mul_self_sqrt h3R.le
  unfold jointReconstructed
  rw [sum_comm]
  refine (norm_sum_le _ _).trans ((sum_le_card_nsmul _ _
    (((3 : ℝ) ^ r + (forcedCount ov r : ℝ) * Real.sqrt ((3 : ℝ) ^ r)) / (K r : ℝ) ^ 2) ?_).trans_eq ?_)
  · intro i hi
    rw [← mul_sum, norm_mul, weight, norm_phase, one_mul, ← Rat.cast_sum, Complex.norm_ratCast,
      le_div_iff₀ (by positivity)]
    exact perturbed_grid_total ov hr hb hb' hj (mem_range.mp hi) hw hc
  · rw [card_range, nsmul_eq_mul]
    have hsne : Real.sqrt ((3 : ℝ) ^ r) ≠ 0 := (Real.sqrt_pos.mpr h3R).ne'
    field_simp
    linear_combination (forcedCount ov r : ℝ) * hs3

/-! ### Residual, derivative descent, and all-degree normality on `perturbedLabels ov` -/

open scoped Classical

private theorem perturbed_history (ov : Override) {r u : ℕ} (hu : u < 3 ^ (r + 1)) :
    through (view r (perturbedState ov r) (perturbedPath ov r)) (singleLabel 0) u =
    through (perturbedLabels ov) (singleLabel 0) u := by
  unfold through
  refine sum_congr rfl fun m hm => ?_
  have hlt := lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) hu
  rw [oddTerm, oddTerm, perturbedStable ov hlt, perturbedState]
  rfl

private theorem perturbed_replaced_tail (ov : Override) {r b n M : ℕ} (hn : n ∈ starts r b M)
    (a : P r) :
    let l := view r (perturbedState ov r) (update (perturbedPath ov r) (pivot r (clock b n)) a)
    |through l (singleLabel 0) (cut r b n) - perturbedX ov| ≤ 3 / 3 ^ (lower r b n) := by
  intro l
  obtain ⟨_, hlu, hu, hp⟩ := cuts hn
  have he : through l (singleLabel 0) (lower r b n) =
      through (perturbedLabels ov) (singleLabel 0) (lower r b n) := by
    rw [← perturbed_history ov (hlu.trans_lt hu)]
    unfold through
    refine sum_congr rfl fun m hm => ?_
    unfold oddTerm l
    rw [view_update _ _ _ _ _ ((Nat.le_of_lt_succ (mem_range.mp hm)).trans_lt hp)]
  have ha := abs_le.mp (tail_coarse l hlu)
  have hb := abs_le.mp (tail_coarse l (le_refl (lower r b n)))
  rw [he] at hb
  have hc := abs_le.mp (tail_coarse (perturbedLabels ov) (le_refl (lower r b n)))
  unfold perturbedX
  rw [abs_le, div_eq_mul_one_div (3 : ℝ)]
  constructor <;> linarith

private theorem perturbed_scaled_square (ov : Override) (B : Mesh) (hb : 2 ≤ B.b) {r n M : ℕ}
    (hr : 12 ≤ r) (hn : n ∈ starts r B.b M) (a : P r) :
    let l := view r (perturbedState ov r) (update (perturbedPath ov r) (pivot r (clock B.b n)) a)
    (B.b : ℝ) ^ n * (through l (singleLabel 0) (cut r B.b n) - perturbedX ov) ^ 2 ≤ 9 / 3 ^ K r := by
  intro l
  let L := lower r B.b n
  have hL : 3 ^ r ≤ L := (cuts hn).1
  have hr3 : 2 * r + 1 ≤ 3 ^ r := by
    clear * - r
    induction r with
    | zero => decide
    | succ r ih => rw [pow_succ]; omega
  have he : B.tick n + 1 + K r ≤ L + L := by
    have := four_K_le hr
    have h : L = Bc r (B.tick n) - 2 * K r := by rw [← clock_eq B hb]; rfl
    unfold Bc at h
    omega
  have hp : (B.b : ℝ) ^ n * 3 ^ K r ≤ (3 ^ L : ℝ) ^ 2 := by
    calc
      _ ≤ (3 ^ B.tick n * 3) * 3 ^ K r :=
        mul_le_mul_of_nonneg_right (B.power_le n) (by positivity)
      _ = (3 : ℝ) ^ (B.tick n + 1 + K r) := by rw [pow_add, pow_succ]
      _ ≤ 3 ^ (L + L) := pow_le_pow_right₀ (by norm_num) he
      _ = _ := by rw [pow_add, sq]
  refine (mul_le_mul_of_nonneg_left (sq_le_sq.mpr ((perturbed_replaced_tail ov hn a).trans
    (le_abs_self _))) (by positivity : 0 ≤ (B.b : ℝ) ^ n)).trans ?_
  change (B.b : ℝ) ^ n * (3 / 3 ^ L) ^ 2 ≤ _
  rw [div_pow, ← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith only [hp]

private theorem perturbed_scaled_tail (ov : Override) (B : Mesh) (hb : 2 ≤ B.b) {r n M : ℕ}
    (hn : n ∈ starts r B.b M) :
    (B.b : ℝ) ^ n *
      |perturbedX ov - through (view r (perturbedState ov r) (perturbedPath ov r))
        (singleLabel 0) (cut r B.b n)| ≤ 9 / 3 ^ K r := by
  rw [perturbed_history ov (cuts hn).2.2.1, cut, clock_eq B hb]
  have hret := ((starts_iff B hb r M n).mp hn).2.2
  let u := upper B r n
  have hu : 3 ^ r ≤ u := by
    unfold u upper
    exact le_trans (le_trans (Nat.le_add_right _ _) hret.1) (Nat.le_add_right _ _)
  have he : B.tick n + K r ≤ u + (r + 1) := by unfold u upper Bc; omega
  have hp : (B.b : ℝ) ^ n * 3 ^ K r ≤ 9 * (((u : ℝ) + 1) * 3 ^ u) := by
    have hu' : (3 : ℝ) ^ r ≤ (u : ℝ) + 1 := by exact_mod_cast hu.trans (Nat.le_succ u)
    calc
      (B.b : ℝ) ^ n * 3 ^ K r ≤ (3 ^ B.tick n * 3) * 3 ^ K r :=
        mul_le_mul_of_nonneg_right (B.power_le n) (by positivity)
      _ = 3 ^ (B.tick n + K r) * 3 := by rw [pow_add]; ring
      _ ≤ 3 ^ (u + (r + 1)) * 3 := by gcongr; norm_num
      _ = 9 * (3 ^ r * 3 ^ u) := by ring
      _ ≤ 9 * (((u : ℝ) + 1) * 3 ^ u) := by gcongr
  refine (mul_le_mul_of_nonneg_left (value_tail (perturbedLabels ov) zero_bounded u)
    (by positivity : 0 ≤ (B.b : ℝ) ^ n)).trans ?_
  rw [Nat.cast_one, ← mul_div_assoc, mul_one, div_le_div_iff₀ (by positivity) (by positivity)]
  exact hp

noncomputable def perturbedSlope (ov : Override) {D : ℕ} (c : Fin D → ℤ) : ℝ :=
  ∑ i, (c i : ℝ) * (i.val + 1 : ℝ) * (perturbedX ov) ^ i.val

private noncomputable def perturbedIntercept (ov : Override) {D : ℕ} (b n : ℕ) (c : Fin D → ℤ) :=
  (b : ℝ) ^ n * (poly c (perturbedX ov) - perturbedSlope ov c * perturbedX ov)

noncomputable def perturbedFull (ov : Override) {D : ℕ} (b : ℕ) (c : Fin D → ℤ) (n : ℕ) :=
  phase ((b : ℝ) ^ n * poly c (perturbedX ov))

private noncomputable def perturbedPowerCost (ov : Override) : ℕ → ℝ
  | 0 => 0
  | j + 1 => (3 + |perturbedX ov|) * perturbedPowerCost ov j +
      |((j : ℝ) + 1) * (perturbedX ov) ^ j|

private theorem perturbed_power_error (ov : Override) (j : ℕ) {u : ℝ}
    (hu : |u - perturbedX ov| ≤ 3) :
    |u ^ (j + 1) - (perturbedX ov) ^ (j + 1) -
      ((j : ℝ) + 1) * (perturbedX ov) ^ j * (u - perturbedX ov)| ≤
      perturbedPowerCost ov j * (u - perturbedX ov) ^ 2 := by
  induction j with
  | zero => simp [perturbedPowerCost]
  | succ j ih =>
    have hub : |u| ≤ 3 + |perturbedX ov| := by
      simpa only [sub_add_cancel] using
        (abs_add_le (u - perturbedX ov) (perturbedX ov)).trans (add_le_add_left hu _)
    rw [perturbedPowerCost, Nat.cast_succ, show
      u ^ (j + 1 + 1) - (perturbedX ov) ^ (j + 1 + 1) -
        ((j : ℝ) + 1 + 1) * (perturbedX ov) ^ (j + 1) * (u - perturbedX ov) =
      u * (u ^ (j + 1) - (perturbedX ov) ^ (j + 1) -
        ((j : ℝ) + 1) * (perturbedX ov) ^ j * (u - perturbedX ov)) +
      (((j : ℝ) + 1) * (perturbedX ov) ^ j) * (u - perturbedX ov) ^ 2 by ring]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul, abs_of_nonneg (sq_nonneg (u - perturbedX ov)),
      add_mul _ _ ((u - perturbedX ov) ^ 2), mul_assoc _ (perturbedPowerCost ov j)]
    exact add_le_add (mul_le_mul hub ih (abs_nonneg _) (by positivity)) le_rfl

private noncomputable def perturbedCurvature (ov : Override) {D : ℕ} (c : Fin D → ℤ) :=
  ∑ i, |(c i : ℝ)| * perturbedPowerCost ov i.val

private theorem perturbed_poly_error (ov : Override) {D : ℕ} (c : Fin D → ℤ) {u : ℝ}
    (hu : |u - perturbedX ov| ≤ 3) :
    |poly c u - poly c (perturbedX ov) - perturbedSlope ov c * (u - perturbedX ov)| ≤
      |perturbedCurvature ov c| * (u - perturbedX ov) ^ 2 := by
  apply le_trans _ (mul_le_mul_of_nonneg_right (le_abs_self _) (sq_nonneg _))
  unfold poly perturbedSlope perturbedCurvature
  rw [sum_mul, sum_mul, ← sum_sub_distrib, ← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  rw [show (c i : ℝ) * u ^ (i.val + 1) - (c i : ℝ) * (perturbedX ov) ^ (i.val + 1) -
      (c i : ℝ) * (i.val + 1 : ℝ) * (perturbedX ov) ^ i.val * (u - perturbedX ov) =
      (c i : ℝ) * (u ^ (i.val + 1) - (perturbedX ov) ^ (i.val + 1) -
        (i.val + 1 : ℝ) * (perturbedX ov) ^ i.val * (u - perturbedX ov)) by ring,
    abs_mul, mul_assoc _ (perturbedPowerCost ov i.val)]
  exact mul_le_mul_of_nonneg_left (perturbed_power_error ov _ hu) (abs_nonneg _)

private noncomputable def perturbedLoss (ov : Override) {D : ℕ} (c : Fin D → ℤ) (r : ℕ) :=
  cost (perturbedSlope ov c) r + 2 * (cost (perturbedCurvature ov c) r + 2 * Real.pi / K r)

private theorem perturbed_loss_small (ov : Override) {D : ℕ} (c : Fin D → ℤ) :
    Tendsto (perturbedLoss ov c) atTop (𝓝 0) := by
  have ht : Tendsto (fun r : ℕ => 2 * Real.pi / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  unfold perturbedLoss
  simpa only [mul_zero, add_zero] using (cost_small (perturbedSlope ov c)).add
    (((cost_small (perturbedCurvature ov c)).add ht).const_mul 2)

private theorem ctriangle (a b c : ℂ) : ‖a - c‖ ≤ ‖a - b‖ + ‖b - c‖ := by
  simpa only [dist_eq_norm] using dist_triangle a b c

private theorem perturbed_residual_bound (ov : Override) (B : Mesh) (hb : 2 ≤ B.b)
    {D r n M : ℕ} (hr : 12 ≤ r) (hn : n ∈ starts r B.b M) (c : Fin D → ℤ) :
    ‖perturbedFull ov B.b c n -
      jointReconstructed r B.b n c (perturbedState ov r) (perturbedPath ov r)‖ ≤
      real_mass B (perturbedSlope ov c) r n + perturbedLoss ov c r := by
  let j := pivot r (clock B.b n)
  let y := fun a => update (perturbedPath ov r) j a
  let f := tangent r B.b n (perturbedSlope ov c) (perturbedIntercept ov B.b n c) (perturbedState ov r)
  let g := jointApprox r B.b n c (perturbedState ov r)
  let E := cost (perturbedCurvature ov c) r + 2 * Real.pi / K r
  have hres (a : P r) : ‖f (y a) - g (y a)‖ ≤ E := by
    refine (ctriangle _ (jointActual r B.b n c (perturbedState ov r) (y a)) _).trans
      (add_le_add ?_ (jointApprox_error _ _ _ _ _ _))
    rw [norm_sub_rev, jointActual_eq]
    dsimp only [f, tangent]
    let u := through (view r (perturbedState ov r) (y a)) (singleLabel 0) (cut r B.b n)
    have he : (B.b : ℝ) ^ n * poly c u -
        (perturbedIntercept ov B.b n c + perturbedSlope ov c * ((B.b : ℝ) ^ n * u)) =
        (B.b : ℝ) ^ n * (poly c u - poly c (perturbedX ov) -
          perturbedSlope ov c * (u - perturbedX ov)) := by
      unfold perturbedIntercept; ring
    refine (phase_sub_le _ _).trans ?_
    rw [he, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ) ^ n)]
    have hu : |u - perturbedX ov| ≤ 3 := (perturbed_replaced_tail ov hn a).trans
      (div_le_self (by norm_num) (one_le_pow₀ (by norm_num)))
    have h := mul_le_mul_of_nonneg_left (perturbed_poly_error ov c hu)
      (by positivity : 0 ≤ (B.b : ℝ) ^ n)
    rw [mul_left_comm] at h
    have h' := mul_le_mul_of_nonneg_left (perturbed_scaled_square ov B hb hr hn a)
      (abs_nonneg (perturbedCurvature ov c))
    exact (mul_le_mul_of_nonneg_left (h.trans h') (by positivity : 0 ≤ 2 * Real.pi)).trans_eq
      (by unfold cost; ring)
  have h1 : ‖cavg (fun a => f (y a)) - cavg (fun a => g (y a))‖ ≤ E := by
    rw [cavg, cavg, ← sub_div, ← sum_sub_distrib]
    exact cavg_bound fun a => hres a
  have h2 : ‖cavg (fun a => f (y a))‖ ≤ real_mass B (perturbedSlope ov c) r n :=
    tangent_mean B hb _ _ _ _ _ _
  have h3 := norm_sub_le (cavg fun a => f (y a))
    (cavg (fun a => f (y a)) - cavg (fun a => g (y a)))
  rw [sub_sub_cancel] at h3
  have h4 : ‖f (perturbedPath ov r) - g (perturbedPath ov r)‖ ≤ E := by
    have he : y (perturbedPath ov r j) = perturbedPath ov r := by
      funext i
      by_cases hi : i = j
      · subst i; exact update_self _ _ _
      · exact update_of_ne hi _ _
    rw [← he]
    exact hres _
  have h5 : ‖perturbedFull ov B.b c n - f (perturbedPath ov r)‖ ≤ cost (perturbedSlope ov c) r := by
    dsimp only [perturbedFull, f, tangent]
    let u := through (view r (perturbedState ov r) (perturbedPath ov r)) (singleLabel 0) (cut r B.b n)
    have he : (B.b : ℝ) ^ n * poly c (perturbedX ov) -
        (perturbedIntercept ov B.b n c + perturbedSlope ov c * ((B.b : ℝ) ^ n * u)) =
        perturbedSlope ov c * ((B.b : ℝ) ^ n * (perturbedX ov - u)) := by
      unfold perturbedIntercept; ring
    refine (phase_sub_le _ _).trans ?_
    rw [he, abs_mul, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ) ^ n)]
    exact (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (perturbed_scaled_tail ov B hb hn)
      (abs_nonneg (perturbedSlope ov c))) (by positivity : 0 ≤ 2 * Real.pi)).trans_eq
      (by unfold cost; ring)
  rw [jointReconstruct_eq, sub_sub_eq_add_sub, add_sub_right_comm]
  refine (norm_add_le _ _).trans ?_
  change ‖perturbedFull ov B.b c n - g (perturbedPath ov r)‖ + ‖cavg (fun a => g (y a))‖ ≤
    real_mass B (perturbedSlope ov c) r n + (cost (perturbedSlope ov c) r + 2 * E)
  linarith [ctriangle (perturbedFull ov B.b c n) (f (perturbedPath ov r)) (g (perturbedPath ov r))]

private theorem perturbed_all_retained (ov : Override) (B : Mesh) (hb : 2 ≤ B.b)
    {D r M : ℕ} (hr : 20 ≤ K r) (hr' : 12 ≤ r) (hb' : B.b ≤ K r) {c : Fin D → ℤ}
    (hw : D ≤ width r) (hc : ∀ i, |c i| ≤ (K r : ℤ)) (hM : M ≤ 6 * 3 ^ r) :
    ‖∑ n ∈ starts r B.b M, perturbedFull ov B.b c n‖ ≤
      (∑ n ∈ B.starts r, real_mass B (perturbedSlope ov c) r n) +
        (5 * perturbedLoss ov c r + 3 / (K r : ℝ) +
          (forcedCount ov r : ℝ) / ((K r : ℝ) * Real.sqrt ((3 : ℝ) ^ r))) * (3 : ℝ) ^ r := by
  let j := M / stride r
  let S := starts r B.b (j * stride r)
  let f := perturbedFull ov B.b c
  let g := fun n => jointReconstructed r B.b n c (perturbedState ov r) (perturbedPath ov r)
  have hsub : S ⊆ B.starts r := fun n hn => ((starts_iff B hb _ _ n).mp hn).2.1
  have hmajor : ∑ n ∈ S, real_mass B (perturbedSlope ov c) r n ≤
      ∑ n ∈ B.starts r, real_mass B (perturbedSlope ov c) r n := by
    apply sum_le_sum_of_subset_of_nonneg hsub
    intro n _ _
    unfold real_mass blockMean
    split <;> positivity
  have hN : (1 : ℝ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
  have hcard : (S.card : ℝ) ≤ 5 * (3 : ℝ) ^ r :=
    (Nat.cast_le.mpr (card_le_card hsub)).trans ((card_shellStarts_le B.ha hN).trans (by linarith))
  have hdiff : ‖∑ n ∈ S, (f n - g n)‖ ≤
      (∑ n ∈ B.starts r, real_mass B (perturbedSlope ov c) r n) +
        (5 * 3 ^ r) * perturbedLoss ov c r := by
    refine (norm_sum_le _ _).trans ((sum_le_sum fun n hn =>
      perturbed_residual_bound ov B hb hr' hn c).trans ?_)
    rw [sum_add_distrib, sum_const, nsmul_eq_mul]
    exact add_le_add hmajor (mul_le_mul_of_nonneg_right hcard
      (by unfold perturbedLoss cost; positivity))
  have hsyn := perturbed_synthesis ov hr hb hb' (grid_index hM) hw hc
  have ht := norm_add_le (∑ n ∈ S, (f n - g n)) (∑ n ∈ S, g n)
  rw [sum_sub_distrib, sub_add_cancel] at ht
  rw [sum_sub_distrib] at hdiff
  exact (grid_tail r B.b M f (fun _ => (norm_phase _).le)).trans
    ((add_le_add (ht.trans (add_le_add hdiff hsyn)) (small_stride hr)).trans_eq (by ring))

private theorem perturbed_every_prefix (ov : Override) (hB : BudgetSmall ov)
    (B : Mesh) (hb : 2 ≤ B.b) {D : ℕ} (c : Fin D → ℤ) (hs : 1 ≤ |perturbedSlope ov c|)
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∀ M ∈ Icc (B.start r) (B.start (r + 1)),
      ‖∑ n ∈ Ico (B.start r) M, perturbedFull ov B.b c n‖ ≤ ε * (3 : ℝ) ^ r := by
  have h3 : 0 < ε / 3 := by positivity
  have hk : Tendsto (fun r : ℕ => (3 : ℝ) / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  have ht : Tendsto (fun r => 5 * perturbedLoss ov c r + 3 / (K r : ℝ) +
      (forcedCount ov r : ℝ) / ((K r : ℝ) * Real.sqrt ((3 : ℝ) ^ r))) atTop (𝓝 0) := by
    simpa only [mul_zero, add_zero] using (((perturbed_loss_small ov c).const_mul 5).add hk).add hB
  have hcoeff : ∀ᶠ r in atTop, ∀ i, |c i| ≤ (K r : ℤ) := by
    apply eventually_all.mpr
    intro i
    filter_upwards [K_tendsto.eventually_ge_atTop (c i).natAbs] with r hr
    rw [← Int.natCast_natAbs]
    exact_mod_cast hr
  filter_upwards [K_tendsto.eventually_ge_atTop 20, K_tendsto.eventually_ge_atTop B.b,
    K_tendsto.eventually_ge_atTop (3 * D), hcoeff, eventually_ge_atTop 12,
    real_mesh_small B (perturbedSlope ov c) hs h3, discarded_small B h3,
    ht.eventually (gt_mem_nhds h3)] with r hr hb' hw hc hr' ha hD hd M hm
  have hM := (mem_Icc.mp hm).2
  have hM' : M ≤ 6 * 3 ^ r := by
    apply hM.trans
    rw [B.start_le, Mesh.tick, Nat.le_floor_iff (by have := B.pos; positivity)]
    push_cast
    rw [pow_succ]
    nlinarith [mul_le_mul_of_nonneg_right B.ha (by positivity : (0 : ℝ) ≤ 3 ^ r)]
  have he : (Ico (B.start r) M).filter (retained B r) = starts r B.b M := by
    ext n
    rw [starts_iff B hb, mem_filter, mem_Ico, Mesh.starts, shellStarts_eq, mem_Ico]
    change (B.start r ≤ n ∧ n < M) ∧ _ ↔ n < M ∧ (B.start r ≤ n ∧ n < B.start (r + 1)) ∧ _
    grind
  let S := Ico (B.start r) M
  have hS : S ⊆ B.starts r := by
    rw [Mesh.starts, shellStarts_eq]
    exact Ico_subset_Ico le_rfl (mem_Icc.mp hm).2
  have ht1 : ‖∑ n ∈ S with retained B r n, perturbedFull ov B.b c n‖ ≤
      ε / 3 * (3 : ℝ) ^ r + ε / 3 * (3 : ℝ) ^ r := by
    unfold S
    rw [he]
    refine (perturbed_all_retained ov B hb hr hr' hb' (by unfold width; omega) hc hM').trans ?_
    exact add_le_add ha (mul_le_mul_of_nonneg_right hd.le (by positivity))
  have ht2 : ‖∑ n ∈ S with ¬ retained B r n, perturbedFull ov B.b c n‖ ≤ ε / 3 * (3 : ℝ) ^ r := by
    refine (norm_sum_le _ _).trans ?_
    simpa [perturbedFull, norm_phase] using hD S hS
  rw [← sum_filter_add_sum_filter_not S (retained B r)]
  exact (norm_add_le _ _).trans ((add_le_add ht1 ht2).trans_eq (by ring))

private theorem perturbed_separated_fourier (ov : Override) (hB : BudgetSmall ov)
    (B : Mesh) (hb : 2 ≤ B.b) {D : ℕ} (c : Fin D → ℤ) (hs : 1 ≤ |perturbedSlope ov c|) :
    Tendsto (mean (perturbedFull ov B.b c)) atTop (𝓝 0) := by
  unfold mean
  simp only [div_eq_inv_mul]
  apply tendsto_prefix_avg_of_shell_prefix_small B.pos
  intro ε hε
  obtain ⟨r₀, hr₀⟩ := eventually_atTop.1 (perturbed_every_prefix ov hB B hb c hs hε)
  refine ⟨r₀, fun r hr t ht => ?_⟩
  have hmono : B.start r ≤ B.start (r + 1) :=
    B.start_le.mpr ((Nat.pow_le_pow_right (by decide : 0 < 3) (Nat.le_succ r)).trans
      (B.start_le.mp le_rfl))
  change t ≤ B.start (r + 1) - B.start r at ht
  let M := B.start r + t
  have hM : M ∈ Icc (B.start r) (B.start (r + 1)) := mem_Icc.mpr (by unfold M; omega)
  have hP := hr₀ r hr M hM
  unfold M at hP
  rw [sum_Ico_eq_sum_range, Nat.add_sub_cancel_left] at hP
  exact hP

private lemma shifted_mean_err (f : ℕ → ℂ) (hb : ∀ n, ‖f n‖ = 1) (l : ℕ) :
    Tendsto (fun N => mean (fun n => f (n + l)) N - mean f N) atTop (𝓝 0) := by
  have he (N : ℕ) : (∑ n ∈ range N, f (n + l)) - ∑ n ∈ range N, f n =
      (∑ i ∈ range l, f (N + i)) - ∑ i ∈ range l, f i := by
    have H := congrArg (fun t : ℕ => ∑ i ∈ range t, f i) (Nat.add_comm N l)
    simp only [sum_range_add] at H
    simpa only [add_comm _ l] using (show (∑ n ∈ range N, f (l + n)) - ∑ n ∈ range N, f n =
      (∑ i ∈ range l, f (N + i)) - ∑ i ∈ range l, f i by linear_combination -H)
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  apply squeeze_zero (fun _ => norm_nonneg _) _ (tendsto_const_div_atTop_nhds_zero_nat (2 * (l : ℝ)))
  intro N; rw [mean, mean, ← sub_div, he, norm_div, Complex.norm_natCast]
  apply div_le_div_of_nonneg_right _ (by positivity)
  apply (norm_sub_le _ _).trans
  have h₁ := norm_sum_le (range l) (fun i => f (N + i))
  have h₂ := norm_sum_le (range l) f
  simp only [hb, sum_const, card_range, nsmul_eq_mul, mul_one] at h₁ h₂
  linarith

private theorem perturbed_slope_mul (ov : Override) {D : ℕ} (a : ℤ) (c : Fin D → ℤ) :
    perturbedSlope ov (fun i => a * c i) = (a : ℝ) * perturbedSlope ov c := by
  simp only [perturbedSlope, Int.cast_mul, mul_sum, mul_assoc]

theorem perturbed_fourier_of_slope_ne (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (c : Fin D → ℤ) (h : perturbedSlope ov c ≠ 0) :
    Tendsto (mean (perturbedFull ov b c)) atTop (𝓝 0) := by
  have hb' : 1 < (b : ℝ) := by exact_mod_cast (show 1 < b by omega)
  obtain ⟨k, hk⟩ := ((tendsto_pow_atTop_atTop_of_one_lt hb').eventually_ge_atTop
    (1 / |perturbedSlope ov c|)).exists
  let t := fun i => (b : ℤ) ^ k * c i
  have hs : 1 ≤ |perturbedSlope ov t| := by
    unfold t
    rw [perturbed_slope_mul, Int.cast_pow, Int.cast_natCast, abs_mul,
      abs_of_nonneg (by positivity : 0 ≤ (b : ℝ) ^ k)]
    exact (div_le_iff₀ (abs_pos.mpr h)).mp hk
  have ht := perturbed_separated_fourier ov hB (radix b hb) hb t hs
  have he : (fun n => perturbedFull ov b c (n + k)) = perturbedFull ov b t := by
    funext n
    unfold perturbedFull t
    rw [pow_add, poly_mul, Int.cast_pow, Int.cast_natCast, mul_assoc]
  have hd := shifted_mean_err (perturbedFull ov b c) (fun _ => norm_phase _) k
  rw [he] at hd
  change Tendsto (mean (perturbedFull ov b t)) atTop (𝓝 0) at ht
  simpa only [sub_zero, sub_sub_cancel] using ht.sub hd

theorem perturbed_normal_of_slope_ne (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (c : Fin D → ℤ) (h : perturbedSlope ov c ≠ 0) :
    NormalIn b (poly c (perturbedX ov)) := by
  apply normal_of_fourier hb
  intro a ha
  have hs : perturbedSlope ov (fun i => a * c i) ≠ 0 := by
    rw [perturbed_slope_mul]
    exact mul_ne_zero (by exact_mod_cast ha) h
  have ht := perturbed_fourier_of_slope_ne ov hB b hb _ hs
  unfold perturbedFull at ht
  simpa only [poly_mul, mul_left_comm (a : ℝ)] using ht

/-- Lower-degree derivative descent survives unchanged on any budget-small
perturbed history. -/
theorem perturbed_slope_ne (ov : Override) (hB : BudgetSmall ov) {D : ℕ}
    (c : Fin D → ℤ) (hc : c ≠ 0) : perturbedSlope ov c ≠ 0 := by
  induction D with
  | zero => exact (hc (funext fun i => Fin.elim0 i)).elim
  | succ d ih =>
    have hsplit : perturbedSlope ov c = (c 0 : ℝ) + poly (lowerRow c) (perturbedX ov) := by
      simp [perturbedSlope, Fin.sum_univ_succ, poly, lowerRow]
    rw [hsplit]
    by_cases hl : lowerRow c = 0
    · have h0 : c 0 ≠ 0 := by
        intro h
        apply hc
        funext i
        refine Fin.cases h (fun j => ?_) i
        have hj : c j.succ * ((j.val : ℤ) + 1 + 1) = 0 := congrFun hl j
        exact (mul_eq_zero.mp hj).resolve_right (by omega)
      simp [hl, poly, h0]
    · intro hz
      have hn := perturbed_normal_of_slope_ne ov hB 2 (by decide) _ (ih _ hl)
      have he : ((↑(-(c 0 : ℚ))) : ℝ) = poly (lowerRow c) (perturbedX ov) := by
        push_cast
        linarith
      apply Phase76Adversary.not_normalIn_rat 2 (-(c 0 : ℚ))
      rw [he]
      exact hn

theorem perturbed_powers_fourier (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (c : Fin D → ℤ) (hc : c ≠ 0) :
    Tendsto (mean (fun n => phase ((b : ℝ) ^ n * ∑ i, (c i : ℝ) * (perturbedX ov) ^ (i.val + 1))))
      atTop (𝓝 0) :=
  perturbed_fourier_of_slope_ne ov hB b hb c (perturbed_slope_ne ov hB c hc)

theorem perturbed_powers_normal (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (c : Fin D → ℤ) (hc : c ≠ 0) :
    NormalIn b (∑ i, (c i : ℝ) * (perturbedX ov) ^ (i.val + 1)) :=
  perturbed_normal_of_slope_ne ov hB b hb c (perturbed_slope_ne ov hB c hc)

theorem perturbed_powers_uniform (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) (D : ℕ) :
    JointUniform b (fun i : Fin D => (perturbedX ov) ^ (i.val + 1)) := by
  refine jointUniform_of_weyl _ fun t ht => ?_
  simpa only [mul_sum, mul_left_comm (t _ : ℝ)] using perturbed_powers_fourier ov hB b hb t ht

theorem perturbed_powers_box (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (a z : Fin D → ℝ)
    (ha : ∀ i, 0 ≤ a i) (haz : ∀ i, a i ≤ z i) (hz : ∀ i, z i ≤ 1) :
    Tendsto (fun N : ℕ => (((range N).filter (fun n => ∀ i,
        a i ≤ Int.fract ((b : ℝ) ^ n * (perturbedX ov) ^ (i.val + 1)) ∧
        Int.fract ((b : ℝ) ^ n * (perturbedX ov) ^ (i.val + 1)) < z i)).card : ℝ) / N)
      atTop (𝓝 (∏ i, (z i - a i))) := by
  refine (perturbed_powers_uniform ov hB b hb D a z ha haz hz).congr fun N => ?_
  simp only [rectangleFrequency, shift]
  rfl

theorem perturbed_powers_words (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (k v : Fin D → ℕ) (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => ∀ i, wordAt b (k i) ((perturbedX ov) ^ (i.val + 1)) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i)) :=
  Phase88Joint.words_of_jointUniform hb (perturbed_powers_uniform ov hB b hb D) k v hv

theorem perturbed_powers_inside (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (k v : Fin D → ℕ) (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range (N - (univ.sup k - 1))).filter
        (fun n => ∀ i, wordAt b (k i) ((perturbedX ov) ^ (i.val + 1)) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i)) := by
  let l := univ.sup k - 1
  have h : Tendsto (fun N : ℕ => N - l) atTop atTop := by
    refine tendsto_atTop.2 fun a => ?_
    filter_upwards [eventually_ge_atTop (a + l)] with N hN
    omega
  have ht := (perturbed_powers_words ov hB b hb k v hv).comp h
  have hr : Tendsto (fun N : ℕ => ((N - l : ℕ) : ℝ) / N) atTop (𝓝 1) := by
    have hlim := (tendsto_const_nhds (x := (1 : ℝ)) (f := (atTop : Filter ℕ))).sub
      (tendsto_const_div_atTop_nhds_zero_nat (l : ℝ))
    rw [sub_zero] at hlim
    refine hlim.congr' ?_
    filter_upwards [eventually_gt_atTop l] with N hN
    have : 0 < N := by omega
    simp only [Nat.cast_sub hN.le, sub_div, div_self (by positivity : (N : ℝ) ≠ 0)]
  have hlim := ht.mul hr
  rw [mul_one] at hlim
  refine hlim.congr' ?_
  filter_upwards [eventually_gt_atTop l] with N hN
  have hn : ((N - l : ℕ) : ℝ) ≠ 0 := by exact_mod_cast (Nat.sub_pos_of_lt hN).ne'
  simp only [Function.comp_apply, ← mul_div_assoc, div_mul_cancel₀ _ hn]
  rfl

theorem perturbed_rational_row (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (c : Fin D → ℚ) (hc : c ≠ 0) :
    NormalIn b (∑ i, (c i : ℝ) * (perturbedX ov) ^ (i.val + 1)) := by
  let L := ∏ i, (c i).den
  have hL : 0 < L := prod_pos (fun i _ => (c i).pos)
  have hd (i) : (c i).den ∣ L := dvd_prod_of_mem _ (mem_univ i)
  choose m hm using hd
  let a := fun i => (m i : ℤ) * (c i).num
  have ha (i) : (L : ℝ) * (c i : ℝ) = (a i : ℝ) := by
    rw [hm i, Rat.cast_def]
    unfold a
    push_cast
    have : 0 < ((c i).den : ℝ) := by exact_mod_cast (c i).pos
    field_simp
  have hn : a ≠ 0 := by
    intro h
    apply hc
    funext i
    have hi := ha i
    rw [h] at hi
    simpa [hL.ne'] using hi
  rw [← normal_mul_nat_iff hb hL, mul_sum]
  simp_rw [← mul_assoc, ha]
  exact perturbed_powers_normal ov hB b hb a hn

theorem perturbed_polynomial_normal (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) (P : Polynomial ℚ) (hP : 0 < P.natDegree) :
    NormalIn b (Polynomial.aeval (perturbedX ov) P) := by
  let c : Fin P.natDegree → ℚ := fun i => P.coeff (i.val + 1)
  have hc : c ≠ 0 := by
    intro h
    have hn : P ≠ 0 := by rintro rfl; simp at hP
    apply Polynomial.leadingCoeff_ne_zero.mpr hn
    have hi : P.coeff (P.natDegree - 1 + 1) = 0 := congrFun h ⟨P.natDegree - 1, by omega⟩
    rw [Nat.sub_add_cancel hP] at hi
    exact hi
  rw [Polynomial.aeval_eq_sum_range, sum_range_succ', ← Fin.sum_univ_eq_sum_range]
  simpa [Algebra.smul_def, c] using
    (normal_add_rat_iff hb _ (P.coeff 0)).mpr (perturbed_rational_row ov hB b hb c hc)

theorem perturbed_polynomial_normal_iff (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) (P : Polynomial ℚ) :
    NormalIn b (Polynomial.aeval (perturbedX ov) P) ↔ 0 < P.natDegree := by
  refine ⟨fun hn => ?_, perturbed_polynomial_normal ov hB b hb P⟩
  by_contra hp
  have hc := Polynomial.eq_C_of_natDegree_eq_zero (Nat.eq_zero_of_not_pos hp)
  rw [hc, Polynomial.aeval_C] at hn
  exact Phase76Adversary.not_normalIn_rat b (P.coeff 0) hn

theorem perturbed_X_transcendental (ov : Override) (hB : BudgetSmall ov) :
    Transcendental ℚ (perturbedX ov) := by
  rintro ⟨P, hn, he⟩
  by_cases hp : 0 < P.natDegree
  · have h := perturbed_polynomial_normal ov hB 2 le_rfl P hp
    rw [he] at h
    exact Phase76Adversary.not_normalIn_rat 2 0 (by simpa using h)
  · have hc := Polynomial.eq_C_of_natDegree_eq_zero (Nat.eq_zero_of_not_pos hp)
    rw [hc, Polynomial.aeval_C] at he
    apply hn
    rw [hc]
    simpa using he

theorem perturbed_polynomial_uniform (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) {d : ℕ} (P : Fin d → Polynomial ℚ)
    (hP : ∀ t : Fin d → ℤ, t ≠ 0 →
      0 < (∑ i, Polynomial.C (t i : ℚ) * P i).natDegree) :
    JointUniform b (fun i => Polynomial.aeval (perturbedX ov) (P i)) := by
  apply JointWeyl.rectangle_of_scalar_normal
  intro t ht
  simpa using perturbed_polynomial_normal ov hB b hb _ (hP t ht)

theorem perturbed_polynomial_words (ov : Override) (hB : BudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) {d : ℕ} (P : Fin d → Polynomial ℚ)
    (hP : ∀ t : Fin d → ℤ, t ≠ 0 →
      0 < (∑ i, Polynomial.C (t i : ℚ) * P i).natDegree)
    (k v : Fin d → ℕ) (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => ∀ i, wordAt b (k i)
          (Polynomial.aeval (perturbedX ov) (P i)) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i)) :=
  Phase88Joint.words_of_jointUniform hb (perturbed_polynomial_uniform ov hB b hb P hP) k v hv

end PerturbedNormality

end NormalityChecker.Phase90Guard
