module

public import NormalityChecker.OrbitDifferencing

@[expose] public section
open Finset
open scoped ComplexConjugate

namespace NormalityChecker.Phase101

noncomputable def wave (x : ℝ) : ℂ := Complex.exp (2 * Real.pi * x * Complex.I)

private theorem wave_norm (x : ℝ) : ‖wave x‖ = 1 := by
  simp [wave, Complex.norm_exp]

private theorem wave_sub (x y : ℝ) : wave (x - y) = wave x * conj (wave y) := by
  unfold wave
  rw [← Complex.exp_conj, ← Complex.exp_add]
  congr 1
  simp [map_ofNat]
  ring

private theorem wave_add (x y : ℝ) : wave (x + y) = wave x * wave y := by
  unfold wave
  rw [← Complex.exp_add]
  push_cast
  congr 1
  ring

private def diff (f : ℕ → ℝ) (a t n : ℕ) := f (n+t) - f (n+a)

private theorem step (f : ℕ → ℝ) {q M L : ℕ} (hq : 0 < q)
    (hm : (3*q)^2 ≤ M) (hl : 2*M*M ≤ L)
    (hc : ∀ a t : ℕ, a < t → t < M →
      ‖∑ n ∈ range L, wave (diff f a t n)‖ ≤ (L:ℝ) / ↑((3*q)^2 : ℕ)) :
    ‖∑ n ∈ range L, wave (f n)‖ ≤ (L:ℝ) / q := by
  have hp : 0 < (q:ℝ) := by positivity
  have mp : 0 < M := lt_of_lt_of_le (by positivity) hm
  have sz : 1 ≤ (M:ℝ) * (1 / (3*(q:ℝ)))^2 := by
    rw [div_pow, one_pow, ← mul_div_assoc, mul_one, le_div_iff₀ (by positivity), one_mul]
    exact_mod_cast hm
  have ed : 2*(M:ℝ)*1 ≤ 1 / (3*(q:ℝ)) * L := by
    rw [mul_one, div_mul_eq_mul_div, one_mul, le_div_iff₀ (by positivity)]
    have h : 3*q ≤ M := le_trans (Nat.le_self_pow (by decide : 2 ≠ 0) _) hm
    exact_mod_cast (Nat.mul_le_mul_left (2*M) h).trans hl
  have est := stride_cancellation (fun n => wave (f n)) (fun _ => wave_norm _)
    (v := 1) (T := L) mp (by positivity : 0 < 1 / (3*(q:ℝ))) sz (by simpa using ed)
  refine (est ?_).trans_eq ?_
  · intro a t ha ht
    simp only [Nat.mul_one, ← wave_sub]
    apply (hc a t ha ht).trans_eq
    push_cast
    ring
  · field_simp

set_option maxHeartbeats 2000000 in
private theorem third (α : ℝ) (h a b c d e g n : ℕ)
    (ab : a < b) (cd : c < d) (eg : e < g) :
    let f := fun k : ℕ => α * ((k:ℝ)+1)^4 * h
    let F := diff (diff (diff f a b) c d) e g
    F n = F 0 + α * ↑(24*h*(b-a)*(d-c)*(g-e) : ℕ) * n := by
  simp only [diff]
  push_cast [Nat.cast_sub ab.le, Nat.cast_sub cd.le, Nat.cast_sub eg.le]
  ring

private theorem grow (q : ℕ) : q ≤ (3*q)^2 :=
  le_trans (by omega : q ≤ 3*q) (Nat.le_self_pow (by decide : 2 ≠ 0) _)

/-- Three applications of finite differencing give a common polynomial length
for all the requested quartic frequencies. -/
theorem quartic_sums {α : ℝ} {C : ℕ}
    (hlin : ∀ m L : ℕ, 1 ≤ m →
      ‖∑ n ∈ Finset.range L, wave (α * m * n)‖ ≤ (C:ℝ) * m) :
    ∃ A d : ℕ, ∀ H : ℕ, 1 ≤ H → ∃ L : ℕ, 1 ≤ L ∧ L ≤ A * H ^ d ∧
      ∀ h : ℕ, 1 ≤ h → h < H →
        ‖∑ n ∈ Finset.range L, wave (α * ((n:ℝ)+1)^4 * h)‖ ≤ (L:ℝ)/(2*H) := by
  let scale (x : ℕ) := (3 * (3 * (3 * (2*x))^2)^2)^2
  refine ⟨(C+1)*24*(scale 1)^4, 33, ?_⟩
  intro H hH
  let q := (3*(2*H))^2
  let r := (3*q)^2
  let M := (3*r)^2
  let L := (C+1)*24*H*M*M*M*M
  have hp : 0 < H := hH
  have qp : 0 < q := by unfold q; positivity
  have rp : 0 < r := by unfold r; positivity
  have mp : 0 < M := by unfold M; positivity
  have rm : r ≤ M := grow r
  have qm : q ≤ M := (grow q).trans rm
  have edge : 2*M*M ≤ L := by
    have lo : 2 ≤ (C+1)*24*H*M*M := by
      calc
        2 ≤ (C+1)*24 := by omega
        _ ≤ (C+1)*24*H := Nat.le_mul_of_pos_right _ hp
        _ ≤ (C+1)*24*H*M := Nat.le_mul_of_pos_right _ mp
        _ ≤ (C+1)*24*H*M*M := Nat.le_mul_of_pos_right _ mp
    exact Nat.mul_le_mul_right M (Nat.mul_le_mul_right M lo)
  refine ⟨L, by change 0 < L; unfold L; positivity, ?_, ?_⟩
  · apply le_of_eq
    unfold L M r q scale
    ring
  intro h hh hlt
  rw [show (2:ℝ)*H = ↑(2*H : ℕ) by push_cast; rfl]
  let f := fun n : ℕ => α * ((n:ℝ)+1)^4 * h
  apply step f (by positivity) qm edge
  intro a b ab bm
  apply step _ qp rm edge
  intro c d cd dm
  apply step _ rp (le_refl M) edge
  intro e g eg gm
  let m := 24*h*(b-a)*(d-c)*(g-e)
  have mpos : 0 < m := by
    have : 0 < b-a := by omega
    have : 0 < d-c := by omega
    have : 0 < g-e := by omega
    unfold m
    positivity
  let F := diff (diff (diff f a b) c d) e g
  have eqn (n : ℕ) : wave (F n) = wave (F 0) * wave (α * m * n) := by
    rw [← wave_add]
    exact congrArg wave (third α h a b c d e g n ab cd eg)
  change ‖∑ n ∈ range L, wave (F n)‖ ≤ (L:ℝ) / M
  rw [sum_congr rfl (fun n _ => eqn n)]
  rw [← mul_sum, norm_mul, wave_norm, one_mul]
  apply (hlin m L mpos).trans
  rw [le_div_iff₀ (by positivity)]
  have bound : C*m*M ≤ L := by
    unfold m L
    simp only [← mul_assoc]
    gcongr <;> omega
  exact_mod_cast bound

end NormalityChecker.Phase101
