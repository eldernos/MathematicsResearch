module

public import NormalityChecker.Phase87SquareBin

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase87Square
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly

open Function

noncomputable def X := value sqLabels (singleLabel 0)

theorem zero_bounded : bounded 1 (singleLabel 0) := by
  intro j
  unfold singleLabel
  split <;> norm_num

theorem first_term : oddTerm sqLabels (singleLabel 0) 1 = 2/3 := by
  have h : sqLabels 1 = 0 := by decide
  norm_num [oddTerm, singleLabel, h, aval]

theorem X_lower : 2/3 ≤ X := by
  rw [← first_term]
  apply (summable_oddTerm sqLabels zero_bounded).le_tsum 1
  intro m _
  unfold oddTerm singleLabel
  have := aval_nonneg m
  split_ifs <;> simp_all

theorem separated (h : ℤ) (hh : h ≠ 0) : 1 ≤ |2 * (h : ℝ) * X| := by
  have h1 : (1 : ℝ) ≤ |(h : ℝ)| := by exact_mod_cast Int.one_le_abs hh
  rw [abs_mul, abs_mul, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 2),
    abs_of_nonneg (show 0 ≤ X by linarith [X_lower])]
  nlinarith [X_lower]

def path (r : ℕ) := sqChoose r (sqState r)

def lower (r b n : ℕ) := Bc r (clock b n) - 2*K r

theorem history {r u : ℕ} (hu : u < 3^(r+1)) :
    through (view r (sqState r) (path r)) (singleLabel 0) u =
    through sqLabels (singleLabel 0) u := by
  unfold through
  refine sum_congr rfl fun m hm => ?_
  have hlt := lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) hu
  rw [oddTerm, oddTerm, sqStable hlt, sqState]
  rfl

theorem cuts {r b n M : ℕ} (hn : n ∈ starts r b M) :
    3^r ≤ lower r b n ∧ lower r b n ≤ cut r b n ∧ cut r b n < 3^(r+1) ∧
      lower r b n < first r (pivot r (clock b n)) := by
  obtain ⟨_,_,hu,hl,hc⟩ := mem_filter.mp hn
  have := (geometry hl hu).2.1
  unfold remainderStart at hc
  rw [pow3_succ]
  unfold lower cut
  unfold cut at hc
  omega

theorem tail_coarse (l : ℕ → ℕ) {L u : ℕ} (hle : L ≤ u) :
    |value l (singleLabel 0) - through l (singleLabel 0) u| ≤ 1 / 3^L := by
  refine (value_tail l zero_bounded u).trans ?_
  rw [Nat.cast_one]
  apply one_div_le_one_div_of_le (by positivity)
  calc
    (3 : ℝ)^L ≤ 3^u := pow_le_pow_right₀ (by norm_num) hle
    _ ≤ _ := le_mul_of_one_le_left (by positivity) (by simp)

theorem replaced_tail {r b n M : ℕ} (hn : n ∈ starts r b M) (a : P r) :
    let l := view r (sqState r) (update (path r) (pivot r (clock b n)) a)
    |through l (singleLabel 0) (cut r b n) - X| ≤ 3 / 3^(lower r b n) := by
  intro l
  obtain ⟨_,hlu,hu,hp⟩ := cuts hn
  have he : through l (singleLabel 0) (lower r b n) =
      through sqLabels (singleLabel 0) (lower r b n) := by
    rw [← history (hlu.trans_lt hu)]
    unfold through
    refine sum_congr rfl fun m hm => ?_
    unfold oddTerm l
    rw [view_update _ _ _ _ _ ((Nat.le_of_lt_succ (mem_range.mp hm)).trans_lt hp)]
  have ha := abs_le.mp (tail_coarse l hlu)
  have hb := abs_le.mp (tail_coarse l (le_refl (lower r b n)))
  rw [he] at hb
  have hc := abs_le.mp (tail_coarse sqLabels (le_refl (lower r b n)))
  unfold X
  rw [abs_le]
  rw [div_eq_mul_one_div (3 : ℝ)]
  constructor <;> linarith

variable (B : Mesh)

theorem scaled_square (hb : 2 ≤ B.b) {r n M : ℕ} (hr : 12 ≤ r)
    (hn : n ∈ starts r B.b M) (a : P r) :
    let l := view r (sqState r) (update (path r) (pivot r (clock B.b n)) a)
    (B.b : ℝ)^n * (through l (singleLabel 0) (cut r B.b n) - X)^2 ≤ 9 / 3^K r := by
  intro l
  let L := lower r B.b n
  have hL : 3^r ≤ L := (cuts hn).1
  have hr3 : 2*r+1 ≤ 3^r := by
    clear * - r
    induction r with
    | zero => decide
    | succ r ih => rw [pow_succ]; omega
  have he : B.tick n + 1 + K r ≤ L + L := by
    have := four_K_le hr
    have h : L = Bc r (B.tick n) - 2*K r := by rw [← clock_eq B hb]; rfl
    unfold Bc at h
    omega
  have hp : (B.b : ℝ)^n * 3^K r ≤ (3^L : ℝ)^2 := by
    calc
      _ ≤ (3 ^ B.tick n * 3) * 3 ^ K r :=
        mul_le_mul_of_nonneg_right (B.power_le n) (by positivity)
      _ = (3 : ℝ)^(B.tick n + 1 + K r) := by rw [pow_add, pow_succ]
      _ ≤ 3^(L+L) := pow_le_pow_right₀ (by norm_num) he
      _ = _ := by rw [pow_add, sq]
  refine (mul_le_mul_of_nonneg_left (sq_le_sq.mpr ((replaced_tail hn a).trans
    (le_abs_self _))) (by positivity : 0 ≤ (B.b : ℝ)^n)).trans ?_
  change (B.b : ℝ)^n * (3 / 3^L)^2 ≤ _
  rw [div_pow, ← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith only [hp]

theorem scaled_tail (hb : 2 ≤ B.b) {r n M : ℕ} (hn : n ∈ starts r B.b M) :
    (B.b : ℝ)^n * |X - through (view r (sqState r) (path r)) (singleLabel 0) (cut r B.b n)| ≤
      9 / 3^K r := by
  rw [history (cuts hn).2.2.1, cut, clock_eq B hb]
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
  refine (mul_le_mul_of_nonneg_left (value_tail sqLabels zero_bounded u)
    (by positivity : 0 ≤ (B.b : ℝ)^n)).trans ?_
  rw [Nat.cast_one, ← mul_div_assoc, mul_one, div_le_div_iff₀ (by positivity) (by positivity)]
  exact hp

end NormalityChecker.Phase87Square
