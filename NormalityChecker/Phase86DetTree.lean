module

public import NormalityChecker.Phase85Deterministic

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase86Det
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns

section Tree
variable {A T : Type} [Fintype A] [Inhabited A]

abbrev Path (A : Type) := ℕ → A

def avg (f : A → ℚ) := (∑ a, f a) / Fintype.card A

theorem avg_const (v : ℚ) : avg (fun _ : A => v) = v := by
  have hp := Fintype.card_pos (α := A)
  simp [avg, mul_div_cancel_left₀, hp.ne']

omit [Inhabited A] in
theorem avg_sub (f g : A → ℚ) : avg (fun a => f a - g a) = avg f - avg g := by
  simp [avg, sum_sub_distrib, sub_div]

omit [Inhabited A] in
theorem avg_sum {I : Type} (s : Finset I) (f : A → I → ℚ) :
    avg (fun a => ∑ i ∈ s, f a i) = ∑ i ∈ s, avg (fun a => f a i) := by
  unfold avg
  rw [sum_comm, sum_div]

theorem avg_mono {f g : A → ℚ} (h : ∀ a, f a ≤ g a) : avg f ≤ avg g :=
  div_le_div_of_nonneg_right (sum_le_sum fun a _ => h a) (by positivity)

theorem avg_abs {f : A → ℚ} {L : ℚ} (h : ∀ a, |f a| ≤ L) : |avg f| ≤ L := by
  rw [abs_le]
  exact ⟨(avg_const (A := A) _).symm.le.trans (avg_mono fun a => (abs_le.mp (h a)).1),
    (avg_mono (g := fun _ => L) fun a => (abs_le.mp (h a)).2).trans_eq (avg_const _)⟩

open Function

/-- k blocks remain hidden. At the root k = q. -/
def forecast (q : ℕ) (f : Path A → ℚ) : ℕ → Path A → ℚ
  | 0, x => f x
  | k+1, x => avg fun a => forecast q f k (update x (q-1-k) a)

theorem forecast_abs (q : ℕ) {f : Path A → ℚ} {L : ℚ}
    (h : ∀ x, |f x| ≤ L) (k : ℕ) (x : Path A) : |forecast q f k x| ≤ L := by
  induction k generalizing x with
  | zero => exact h x
  | succ k ih => exact avg_abs fun _ => ih _

omit [Inhabited A] in
theorem forecast_sum {I : Type} (q : ℕ) (s : Finset I) (f : I → Path A → ℚ)
    (k : ℕ) (x : Path A) :
    forecast q (fun y => ∑ i ∈ s, f i y) k x = ∑ i ∈ s, forecast q (f i) k x := by
  induction k generalizing x with
  | zero => rfl
  | succ k ih => simp only [forecast, ih, avg_sum]

omit [Inhabited A] in
theorem forecast_fixed (q : ℕ) {f : Path A → ℚ} {j : ℕ}
    (h : ∀ x a, f (update x j a) = f x) (k : ℕ) (x : Path A) (a : A) :
    forecast q f k (update x j a) = forecast q f k x := by
  induction k generalizing x with
  | zero => exact h x a
  | succ k ih =>
    simp only [forecast]
    by_cases e : j = q-1-k
    · simp [e]
    · simp only [update_comm e, ih]

def centered (j : ℕ) (f : Path A → ℚ) (x : Path A) :=
  f x - avg fun a => f (update x j a)

theorem centered_const (j : ℕ) (c : ℚ) (x : Path A) :
    centered j (fun _ => c) x = 0 := by simp [centered, avg_const]

theorem centered_abs (j : ℕ) {f : Path A → ℚ} (hf : ∀ x, f x ∈ Set.Icc (0 : ℚ) 1)
    (x : Path A) : |centered j f x| ≤ 1 := by
  have h₀ := avg_mono (f := fun _ : A => 0) fun a => (hf (update x j a)).1
  have h₁ := avg_mono (g := fun _ : A => 1) fun a => (hf (update x j a)).2
  rw [avg_const] at h₀ h₁
  unfold centered
  rw [abs_le]
  constructor <;> linarith [(hf x).1, (hf x).2]

omit [Inhabited A] in
theorem centered_fixed {j i : ℕ} (e : j ≠ i) {f : Path A → ℚ}
    (h : ∀ x a, f (update x j a) = f x) (x : Path A) (a : A) :
    centered i f (update x j a) = centered i f x := by
  simp only [centered, update_comm e, h]

theorem forecast_cancel (q i : ℕ) (f : Path A → ℚ) {k : ℕ}
    (hk : k ≤ q) (hi : q-k ≤ i) (hi' : i < q) (x : Path A) :
    forecast q (centered i f) k x = 0 := by
  have hz (t : ℕ) (ht : t + i < q) (y : Path A) :
      avg (fun a => forecast q (centered i f) t (update y i a)) = 0 := by
    induction t generalizing y with
    | zero => simp [forecast, centered, avg_sub, avg_const]
    | succ t ih =>
      have e : i ≠ q-1-t := by omega
      simp only [forecast, update_comm e]
      unfold avg
      simp_rw [← sum_div]
      rw [sum_comm]
      have h (a : A) := ih (by omega) (update y (q-1-t) a)
      unfold avg at h
      simp only [sum_div, h, sum_const_zero, zero_div]
  induction k generalizing x with
  | zero => omega
  | succ k ih =>
    rw [forecast]
    rcases eq_or_ne i (q-1-k) with e|e
    · rw [← e]
      exact hz k (by omega) x
    · simp only [ih (by omega) (by omega), avg_const]

variable [LinearOrder A]

/-- First minimum in the specified order, with a total fallback on the empty list. -/
def pick (f : A → ℚ) : A := ((univ.sort (· ≤ ·)).argmin f).getD default

theorem pick_spec (f : A → ℚ) (b : A) :
    f (pick f) ≤ f b ∧ (f b ≤ f (pick f) →
      (univ.sort (· ≤ ·)).idxOf (pick f) ≤ (univ.sort (· ≤ ·)).idxOf b) := by
  let l := (univ : Finset A).sort (· ≤ ·)
  have hb : b ∈ l := by simp [l]
  unfold pick
  change f ((l.argmin f).getD default) ≤ _ ∧ _
  cases e : l.argmin f with
  | none => simp [List.argmin_eq_none.mp e] at hb
  | some a =>
    have h := List.argmin_eq_some_iff.mp e
    change f a ≤ _ ∧ (f b ≤ f a → l.idxOf a ≤ l.idxOf b)
    exact ⟨h.2.1 b hb, h.2.2 b hb⟩

variable (q : ℕ) (s : Finset T) (f : T → Path A → ℚ)

def energy (k : ℕ) (x : Path A) := ∑ t ∈ s, forecast q (f t) k x ^ 2

def descend : ℕ → Path A → Path A
  | 0, x => x
  | k+1, x => descend k (update x (q-1-k)
      (pick fun a => energy q s f k (update x (q-1-k) a)))

theorem descend_le {L : ℚ} (inc : ∀ k < q, ∀ x a, ∀ t ∈ s,
    |forecast q (f t) k (update x (q-1-k) a) - forecast q (f t) (k+1) x| ≤ L)
    {k : ℕ} (hk : k ≤ q) (x : Path A) :
    energy q s f 0 (descend q s f k x) ≤ energy q s f k x + k * (s.card * L^2) := by
  induction k generalizing x with
  | zero => simp [descend]
  | succ k ih =>
    let y := fun a : A => update x (q-1-k) a
    let g := fun a => energy q s f k (y a)
    have hm : g (pick g) ≤ avg g :=
      (avg_const (A := A) _).symm.le.trans (avg_mono fun b => (pick_spec g b).1)
    have hb : avg g ≤ energy q s f (k+1) x + s.card * L^2 := by
      unfold g energy
      rw [avg_sum, ← nsmul_eq_mul, ← sum_const, ← sum_add_distrib]
      refine sum_le_sum fun t ht => ?_
      let z := fun a => forecast q (f t) k (y a)
      let m := avg z
      change avg (fun a => z a ^ 2) ≤ m ^ 2 + L ^ 2
      have h : avg (fun a => z a ^ 2) ≤ avg (fun a => 2*m*z a - (m^2-L^2)) := by
        apply avg_mono
        intro a
        have h' : |z a - m| ≤ L := inc k hk x a t ht
        nlinarith [(abs_le.mp h').1, (abs_le.mp h').2]
      rw [avg_sub, avg_const, show avg (fun a => 2*m*z a) = 2*m*m by
        unfold m avg; rw [← mul_sum, mul_div_assoc]] at h
      linarith
    refine (ih (by omega) (y (pick g))).trans ((add_le_add_left (hm.trans hb) _).trans_eq ?_)
    push_cast
    ring

end Tree

end NormalityChecker.Phase86Det
