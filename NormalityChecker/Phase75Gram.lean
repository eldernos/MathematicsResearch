module

public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.Tactic

@[expose] public section

/-! Pairwise quasi-orthogonality, shell tests and finite one-step lookahead.
All shell coordinates are offsets from the first cut. -/

open Finset
open scoped InnerProductSpace ComplexConjugate
namespace NormalityChecker.Phase75Gram

section Gram
variable {α E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  (s : Finset α) (v : α → E) {M D : ℝ}

/-- Synthesis with a uniform diagonal bound M and off-diagonal bound D. -/
theorem synthesis (hdiag : ∀ i ∈ s, ‖v i‖ ^ 2 ≤ M)
    (hoff : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ‖⟪v i, v j⟫_ℂ‖ ≤ D)
    (hD : 0 ≤ D) (c : α → ℂ) :
    ‖∑ i ∈ s, c i • v i‖ ^ 2 ≤ (M + (s.card - 1 : ℝ) * D) * ∑ i ∈ s, ‖c i‖ ^ 2 := by
  classical
  let a (i : α) := ‖c i‖ ^ 2
  have pair (i : α) (hi : i ∈ s) (j : α) (hj : j ∈ s) :
      ‖⟪c i • v i, c j • v j⟫_ℂ‖ ≤
      (if i = j then (M-D) * a i else 0) + D / 2 * (a i + a j) := by
    rw [inner_smul_left, inner_smul_right, norm_mul, Complex.norm_conj, norm_mul]
    by_cases h : i = j
    · subst j
      rw [ite_eq_left rfl, inner_self_eq_norm_sq_to_K, norm_pow, RCLike.norm_ofReal,
        abs_norm]
      dsimp [a]
      nlinarith [mul_le_mul_of_nonneg_left (hdiag i hi) (sq_nonneg ‖c i‖)]
    · rw [ite_eq_right h, zero_add]
      calc
        _ ≤ ‖c i‖ * (‖c j‖ * D) := by gcongr; exact hoff i hi j hj h
        _ ≤ _ := by dsimp [a]; nlinarith [mul_nonneg hD (sq_nonneg (‖c i‖ - ‖c j‖))]
  let w := ∑ i ∈ s, c i • v i
  calc
    _ = ‖⟪w,w⟫_ℂ‖ := by
      rw [inner_self_eq_norm_sq_to_K, norm_pow, RCLike.norm_ofReal, abs_norm]
    _ ≤ ∑ i ∈ s, ∑ j ∈ s, ‖⟪c i • v i, c j • v j⟫_ℂ‖ := by
      dsimp [w]
      rw [sum_inner]
      refine (norm_sum_le _ _).trans (sum_le_sum fun i _ => ?_)
      rw [inner_sum]
      exact norm_sum_le _ _
    _ ≤ ∑ i ∈ s, ∑ j ∈ s, ((if i = j then (M-D) * a i else 0) +
        D / 2 * (a i + a j)) := sum_le_sum fun i hi => sum_le_sum (pair i hi)
    _ = _ := by
      simp only [sum_add_distrib, sum_ite_eq, ← mul_sum, sum_const, nsmul_eq_mul]
      rw [sum_congr (s₁ := s) (s₂ := s) rfl (g := fun i => (M-D) * a i)
        (fun i hi => ite_eq_left hi), ← mul_sum]
      unfold a
      ring

/-- Duality, with no division by a possibly zero correlation sum. -/
theorem gram (hdiag : ∀ i ∈ s, ‖v i‖ ^ 2 ≤ M)
    (hoff : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ‖⟪v i, v j⟫_ℂ‖ ≤ D)
    (hD : 0 ≤ D) (hs : s.Nonempty) (f : E) :
    ∑ i ∈ s, ‖⟪v i,f⟫_ℂ‖ ^ 2 ≤ (M + (s.card - 1 : ℝ) * D) * ‖f‖ ^ 2 := by
  let c (i : α) := ⟪v i,f⟫_ℂ
  let S := ∑ i ∈ s, ‖c i‖ ^ 2
  let w := ∑ i ∈ s, c i • v i
  have hS : 0 ≤ S := sum_nonneg fun i _ => sq_nonneg _
  have hid : ⟪w,f⟫_ℂ = (S : ℂ) := by
    dsimp [w, S, c]
    rw [sum_inner]
    simp only [inner_smul_left, Complex.conj_mul', Complex.ofReal_sum, Complex.ofReal_pow]
  have hcs := norm_inner_le_norm (𝕜 := ℂ) w f
  rw [hid, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg hS] at hcs
  have hsyn := synthesis s v hdiag hoff hD c
  have hM : 0 ≤ M := by
    obtain ⟨i, hi⟩ := hs
    exact (sq_nonneg _).trans (hdiag i hi)
  have hc : (1 : ℝ) ≤ s.card := by exact_mod_cast hs.card_pos
  have hK : 0 ≤ M + (s.card - 1 : ℝ) * D :=
    add_nonneg hM (mul_nonneg (sub_nonneg.mpr hc) hD)
  rcases hS.eq_or_lt with h|h
  · exact h.symm.le.trans (mul_nonneg hK (sq_nonneg _))
  apply le_of_mul_le_mul_left _ h
  calc
    S * S ≤ (‖w‖ * ‖f‖) ^ 2 := by rw [← sq]; gcongr
    _ = ‖w‖ ^ 2 * ‖f‖ ^ 2 := mul_pow _ _ _
    _ ≤ ((M + (s.card - 1 : ℝ) * D) * S) * ‖f‖ ^ 2 :=
      mul_le_mul_of_nonneg_right hsyn (sq_nonneg _)
    _ = S * ((M + (s.card - 1 : ℝ) * D) * ‖f‖ ^ 2) := by ring
end Gram

section Shell
variable {α : Type*}

/-- Dropping complete periods costs strictly less than one period. -/
theorem remainder (g : ℕ → ℂ) (M P : ℕ) (hp : 0 < P) (hper : Function.Periodic g P)
    (hz : ∑ n ∈ range P, g n = 0) (hg : ∀ n, ‖g n‖ ≤ 1) :
    ‖∑ n ∈ range M, g n‖ < (P : ℝ) := by
  have full (q : ℕ) : ∑ n ∈ range (q * P), g n = 0 := by
    induction q with
    | zero => simp
    | succ q ih =>
      rw [Nat.succ_mul, sum_range_add, ih, zero_add]
      refine Eq.trans (sum_congr rfl fun n _ => ?_) hz
      rw [add_comm]
      exact hper.nsmul q n
  have he : M / P * P + M % P = M := Nat.div_add_mod' M P
  conv_lhs => rw [← he, sum_range_add, full, zero_add]
  refine lt_of_le_of_lt (norm_sum_le _ _) ?_
  calc
    _ ≤ ∑ _ ∈ range (M % P), (1 : ℝ) := sum_le_sum fun _ _ => hg _
    _ = (M % P : ℕ) := by simp
    _ < (P : ℝ) := by exact_mod_cast Nat.mod_lt M hp

noncomputable def shell (M : ℕ) (g : ℕ → ℂ) : EuclideanSpace ℂ (Fin M) :=
  WithLp.toLp 2 fun i => g i.val

theorem shell_inner (M : ℕ) (g f : ℕ → ℂ) :
    ⟪shell M g, shell M f⟫_ℂ = ∑ n ∈ range M, f n * conj (g n) := by
  rw [PiLp.inner_apply]
  exact Fin.sum_univ_eq_sum_range (fun n => f n * conj (g n)) M

theorem shell_norm (M : ℕ) (g : ℕ → ℂ) (hg : ∀ n, ‖g n‖ ≤ 1) :
    ‖shell M g‖ ^ 2 ≤ (M : ℝ) := by
  rw [EuclideanSpace.norm_sq_eq]
  refine le_trans (sum_le_sum (g := fun _ => (1 : ℝ)) fun i _ => ?_) (by simp)
  change ‖g i.val‖ ^ 2 ≤ (1 : ℝ)
  simpa using pow_le_pow_left₀ (norm_nonneg _) (hg i.val) 2

/-- The outer amplitude is bounded by one. The segment can have any length through M. -/
noncomputable def score (M L : ℕ) (v f : ℕ → ℂ) : ℝ :=
  ‖∑ n ∈ range L, f n * conj (v n)‖ / M

theorem partial_shell (s : Finset α) (hs : s.Nonempty) (M L : ℕ) (hM : 0 < M)
    (hL : L ≤ M) (v : α → ℕ → ℂ) (f : ℕ → ℂ)
    (hv : ∀ i ∈ s, ∀ n, ‖v i n‖ ≤ 1) (hf : ∀ n, ‖f n‖ ≤ 1)
    (δ : ℝ) (hd : 0 ≤ δ)
    (hoff : ∀ i ∈ s, ∀ j ∈ s, i ≠ j →
      ‖∑ n ∈ range M, v j n * conj (v i n)‖ ≤ M * δ) :
    (∑ i ∈ s, score M L (v i) f ^ 2) / s.card ≤ 1 / (s.card : ℝ) + δ := by
  let F (n : ℕ) := if n < L then f n else 0
  have hF : ‖shell M F‖ ^ 2 ≤ (M : ℝ) := by
    apply shell_norm
    intro n
    dsimp [F]
    split
    · exact hf n
    · simp
  have cut (i : α) : ⟪shell M (v i), shell M F⟫_ℂ =
      ∑ n ∈ range L, f n * conj (v i n) := by
    rw [shell_inner]
    simp only [F, ite_mul, zero_mul, ← sum_filter]
    have eq : (range M).filter (· < L) = range L := by
      ext n
      simp only [mem_filter, mem_range]
      omega
    rw [eq]
  have h := gram s (fun i => shell M (v i)) (M := M) (D := M * δ)
    (fun i hi => shell_norm _ _ (hv i hi))
    (fun i hi j hj hij => by rw [shell_inner]; exact hoff i hi j hj hij)
    (by positivity) hs (shell M F)
  simp only [cut] at h
  have hc : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  have hm : (0 : ℝ) < M := by exact_mod_cast hM
  simp only [score, div_pow, ← sum_div]
  rw [div_le_iff₀ hc, div_le_iff₀ (by positivity : (0 : ℝ) < (M : ℝ) ^ 2)]
  refine h.trans ?_
  calc
    _ ≤ ((M : ℝ) + (s.card : ℝ) * (M * δ)) * (M : ℝ) := by
      have hc1 : (1 : ℝ) ≤ s.card := by exact_mod_cast hs.card_pos
      have hnn := sub_nonneg.mpr hc1
      gcongr
      linarith
    _ = _ := by field_simp
end Shell

/-- A different period is allowed for every ordered pair. -/
theorem period_shell {α : Type*} (s : Finset α) (hs : s.Nonempty)
    (M L : ℕ) (hM : 0 < M) (hL : L ≤ M) (v : α → ℕ → ℂ) (f : ℕ → ℂ)
    (hv : ∀ i ∈ s, ∀ n, ‖v i n‖ ≤ 1) (hf : ∀ n, ‖f n‖ ≤ 1)
    (δ : ℝ) (hd : 0 ≤ δ)
    (hper : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ∃ P : ℕ, 0 < P ∧ (P : ℝ) ≤ M * δ ∧
      Function.Periodic (fun n => v j n * conj (v i n)) P ∧
      ∑ n ∈ range P, v j n * conj (v i n) = 0) :
    (∑ i ∈ s, score M L (v i) f ^ 2) / s.card ≤ 1 / (s.card : ℝ) + δ := by
  apply partial_shell s hs M L hM hL v f hv hf δ hd
  intro i hi j hj hij
  obtain ⟨P, hp, hb, h, hz⟩ := hper i hi j hj hij
  refine le_trans (remainder _ M P hp h hz ?_).le hb
  intro n
  rw [norm_mul, Complex.norm_conj]
  exact (mul_le_of_le_one_right (norm_nonneg _) (hv i hi n)).trans (hv j hj n)

section Constants

theorem mean_bound {B R : ℕ} {p : ℝ} (hp : 5 ≤ p) (hR : 1 ≤ R)
    (hB : p ^ (2 * R - 2) ≤ 6 * (B : ℝ)) :
    1 / (B : ℝ) + 1 / p ^ (4 * R) ≤ 175 / 25 ^ R := by
  have hp1 : 1 ≤ p := by linarith
  have hp0 : 0 < p := by linarith
  have hb : (0 : ℝ) < B := by
    have := pow_pos hp0 (2 * R - 2)
    linarith
  have hy : (25 : ℝ) ^ R ≤ 25 * p ^ (2 * R - 2) := by
    have h : (25 : ℝ) ^ (R - 1) ≤ (p ^ 2) ^ (R - 1) := by gcongr; nlinarith
    rw [← pow_mul, show 2 * (R - 1) = 2 * R - 2 by omega] at h
    calc
      _ = 25 * (25 : ℝ) ^ (R - 1) := by rw [← pow_succ', Nat.sub_add_cancel hR]
      _ ≤ _ := by gcongr
  have h1 : 1 / (B : ℝ) ≤ 150 / 25 ^ R := by
    rw [div_le_div_iff₀ hb (by positivity)]
    linarith
  have h2 : 1 / p ^ (4 * R) ≤ 25 / 25 ^ R := by
    rw [div_le_div_iff₀ (by positivity) (by positivity), one_mul]
    exact hy.trans (by gcongr; omega)
  exact (add_le_add h1 h2).trans (by rw [← add_div]; norm_num)

/-- The test budget times the Markov bound decreases from R = 32. -/
theorem budget (R : ℕ) (hR : 32 ≤ R) :
    2800 * (R : ℝ) ^ 6 * (4 / 25 : ℝ) ^ R < 1 / 16 := by
  induction R, hR using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    have h : (32 : ℝ) ≤ n := by exact_mod_cast hn
    have ha : ((n : ℝ) + 1) ^ 6 ≤ ((33 / 32 : ℝ) * n) ^ 6 := by gcongr; linarith
    rw [mul_pow] at ha
    have hb : ((n : ℝ) + 1) ^ 6 * (4 / 25) ≤ (n : ℝ) ^ 6 := by
      linarith [show (0 : ℝ) ≤ (n : ℝ) ^ 6 by positivity]
    rw [Nat.cast_succ, pow_succ]
    refine lt_of_le_of_lt ?_ ih
    calc
      _ = 2800 * (((n : ℝ) + 1) ^ 6 * (4 / 25)) * (4 / 25 : ℝ) ^ n := by ring
      _ ≤ _ := by gcongr

end Constants

section Events
variable {α τ : Type*}

/-- Rational approximation is compared strictly, so equality is accepted. -/
def bad (R : ℕ) (q : ℚ) : Prop := 2 / (R : ℚ) < q

instance (R : ℕ) (q : ℚ) : Decidable (bad R q) := by unfold bad; infer_instance

theorem threshold {R : ℕ} (hR : 0 < R) {q : ℚ} {x : ℝ}
    (he : |(q : ℝ) - x| ≤ 1 / (4 * (R : ℝ))) :
    (bad R q → 1 / (R : ℝ) < x) ∧ (¬ bad R q → x ≤ 2 / (R : ℝ) + 1 / (4 * R)) := by
  have hr : (0 : ℝ) < R := by exact_mod_cast hR
  obtain ⟨h₁,h₂⟩ := abs_le.mp he
  unfold bad
  constructor
  · intro h
    have hq : 2 / (R : ℝ) < (q : ℝ) := by simpa using (Rat.cast_lt (K := ℝ)).mpr h
    have : 1 / (R : ℝ) + 1 / (4 * R) ≤ 2 / (R : ℝ) := by field_simp; norm_num
    linarith
  · intro h
    have hq : (q : ℝ) ≤ 2 / (R : ℝ) := by simpa using (Rat.cast_le (K := ℝ)).mpr (le_of_not_gt h)
    linarith

theorem markov (s : Finset α) (hs : s.Nonempty) (R : ℕ) (hR : 0 < R)
    (x : α → ℝ) (q : α → ℚ) (C : ℝ)
    (he : ∀ i ∈ s, |(q i : ℝ) - x i| ≤ 1 / (4 * (R : ℝ)))
    (hm : (∑ i ∈ s, x i ^ 2) / s.card ≤ C) :
    ((s.filter fun i => bad R (q i)).card : ℝ) ≤ (R : ℝ) ^ 2 * (C * s.card) := by
  have hc : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  have hr : (0 : ℝ) < R := by exact_mod_cast hR
  rw [← sum_boole]
  refine le_trans ?_ (mul_le_mul_of_nonneg_left ((div_le_iff₀ hc).mp hm) (sq_nonneg _))
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  split
  · next h =>
    have hh := (div_lt_iff₀ hr).mp ((threshold hR (he i hi)).1 h)
    rw [← mul_pow, mul_comm (R : ℝ)]
    nlinarith
  · positivity

variable [DecidableEq α]

def failures (s : Finset α) (t : Finset τ) (R : ℕ) (q : τ → α → ℚ) : Finset α :=
  t.biUnion fun a => s.filter fun i => bad R (q a i)

theorem simultaneous (s : Finset α) (hs : s.Nonempty) (t : Finset τ)
    (R : ℕ) (hR : 32 ≤ R) (ht : t.card ≤ 16 * 4 ^ R * R ^ 4)
    (x : τ → α → ℝ) (q : τ → α → ℚ)
    (he : ∀ a ∈ t, ∀ i ∈ s, |(q a i : ℝ) - x a i| ≤ 1 / (4 * (R : ℝ)))
    (hm : ∀ a ∈ t, (∑ i ∈ s, x a i ^ 2) / s.card ≤ 175 / 25 ^ R) :
    16 * (failures s t R q).card < s.card := by
  have hc : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  have ht' : (t.card : ℝ) ≤ 16 * 4 ^ R * (R : ℝ) ^ 4 := by exact_mod_cast ht
  have result : ((failures s t R q).card : ℝ) < s.card / 16 := by
    calc
      _ ≤ ∑ a ∈ t, ((s.filter fun i => bad R (q a i)).card : ℝ) := by
        unfold failures
        exact_mod_cast card_biUnion_le
      _ ≤ ∑ _ ∈ t, (R : ℝ) ^ 2 * ((175 / 25 ^ R) * s.card) :=
        sum_le_sum fun a ha => markov s hs R (by omega) (x a) (q a) _ (he a ha) (hm a ha)
      _ ≤ (16 * 4 ^ R * (R : ℝ) ^ 4) * ((R : ℝ) ^ 2 * ((175 / 25 ^ R) * s.card)) := by
        rw [sum_const, nsmul_eq_mul]
        gcongr
      _ = (2800 * (R : ℝ) ^ 6 * (4 / 25 : ℝ) ^ R) * s.card := by rw [div_pow]; ring
      _ < (1 / 16 : ℝ) * s.card := mul_lt_mul_of_pos_right (budget R hR) hc
      _ = _ := by ring
  have h : (16 : ℝ) * (failures s t R q).card < s.card := by linarith
  exact_mod_cast h
end Events

section Selection

/-- A column b y contains the current choices bad with fixed next choice y. -/
def row (t : Finset ℕ) (b : ℕ → Finset ℕ) (x : ℕ) : Finset ℕ :=
  t.filter fun y => x ∈ b y

def heavy (s t : Finset ℕ) (b : ℕ → Finset ℕ) : Finset ℕ :=
  s.filter fun x => t.card < 4 * (row t b x).card

/-- Double counting uses only column bounds, with no union over the next menu. -/
theorem heavy_small (s t : Finset ℕ) (ht : t.Nonempty) (b : ℕ → Finset ℕ)
    (hb : ∀ y ∈ t, 16 * (b y).card < s.card) :
    4 * (heavy s t b).card < s.card := by
  have rows : (∑ x ∈ s, (row t b x).card) ≤ ∑ y ∈ t, (b y).card := by
    simp only [row, card_filter]
    rw [sum_comm]
    apply sum_le_sum
    intro y _
    rw [sum_boole, Nat.cast_id]
    exact card_le_card fun x hx => (mem_filter.mp hx).2
  apply Nat.lt_of_mul_lt_mul_right (a := t.card)
  calc
    _ = 4 * ∑ _ ∈ heavy s t b, t.card := by simp [mul_assoc]
    _ ≤ 4 * ∑ x ∈ heavy s t b, 4 * (row t b x).card := by
      exact Nat.mul_le_mul_left _ (sum_le_sum fun x hx => (mem_filter.mp hx).2.le)
    _ = 16 * ∑ x ∈ heavy s t b, (row t b x).card := by rw [← mul_sum]; ring
    _ ≤ 16 * ∑ x ∈ s, (row t b x).card := by
      exact Nat.mul_le_mul_left _ (sum_le_sum_of_subset (filter_subset _ _))
    _ ≤ 16 * ∑ y ∈ t, (b y).card := Nat.mul_le_mul_left _ rows
    _ < ∑ _ ∈ t, s.card := by
      rw [mul_sum]
      exact sum_lt_sum_of_nonempty ht hb
    _ = _ := by simp [mul_comm]

def options (s t incoming : Finset ℕ) (b : ℕ → Finset ℕ) : Finset ℕ :=
  s \ (incoming ∪ heavy s t b)

/-- Total even on invalid data. The zero fallback is unreachable under the bounds. -/
def pick (s t incoming : Finset ℕ) (b : ℕ → Finset ℕ) : ℕ :=
  let a := options s t incoming b
  if h : a.Nonempty then a.min' h else 0

theorem pick_spec (s t incoming : Finset ℕ) (ht : t.Nonempty) (b : ℕ → Finset ℕ)
    (hin : 4 * incoming.card ≤ s.card) (hb : ∀ y ∈ t, 16 * (b y).card < s.card) :
    let x := pick s t incoming b
    x ∈ s ∧ x ∉ incoming ∧ 4 * (row t b x).card ≤ t.card ∧
    ∀ z ∈ options s t incoming b, x ≤ z := by
  have h := heavy_small s t ht b hb
  have hs : (incoming ∪ heavy s t b).card < s.card :=
    (card_union_le _ _).trans_lt (by omega)
  obtain ⟨w,hw,hn⟩ := exists_mem_notMem_of_card_lt_card hs
  have ha : (options s t incoming b).Nonempty := ⟨w,mem_sdiff.mpr ⟨hw, hn⟩⟩
  let x := pick s t incoming b
  have hx : x = (options s t incoming b).min' ha := by simp [x, pick, ha]
  have hm : x ∈ options s t incoming b := hx.symm ▸ min'_mem _ ha
  obtain ⟨hx₁, hx₂⟩ := mem_sdiff.mp hm
  refine ⟨hx₁, fun he => hx₂ (mem_union_left _ he), le_of_not_gt ?_, ?_⟩
  · exact fun he => hx₂ (mem_union_right _ (mem_filter.mpr ⟨hx₁, he⟩))
  · intro z hz
    change x ≤ z
    rw [hx]
    exact min'_le _ _ hz

/-- History is stored most recent first. -/
structure State where
  past : List ℕ
  blocked : Finset ℕ

abbrev Columns := ℕ → List ℕ → ℕ → Finset ℕ
variable (menu : ℕ → Finset ℕ) (b : Columns)

def chooseAt (j : ℕ) (a : State) : ℕ :=
  pick (menu j) (menu (j+1)) a.blocked (b j a.past)

def run : ℕ → State
  | 0 => ⟨[], ∅⟩
  | j + 1 =>
    let a := run j
    let x := chooseAt menu b j a
    ⟨x :: a.past, row (menu (j+1)) (b j a.past) x⟩

def selected (j : ℕ) : ℕ := chooseAt menu b j (run menu b j)

theorem history_step (j : ℕ) :
    (run menu b (j+1)).past = selected menu b j :: (run menu b j).past := rfl

/-- Column hypotheses are needed only for legal finite histories. -/
inductive Legal (menu : ℕ → Finset ℕ) : ℕ → List ℕ → Prop
  | start : Legal menu 0 []
  | step {j : ℕ} {l : List ℕ} {x : ℕ} :
      Legal menu j l → x ∈ menu j → Legal menu (j+1) (x :: l)

theorem selection (hm : ∀ j, (menu j).Nonempty)
    (hb : ∀ j l, Legal menu j l → ∀ y ∈ menu (j+1), 16 * (b j l y).card < (menu j).card)
    (j : ℕ) :
    Legal menu j (run menu b j).past ∧ selected menu b j ∈ menu j ∧
    selected menu b j ∉ b j (run menu b j).past (selected menu b (j+1)) := by
  have inv (k : ℕ) : Legal menu k (run menu b k).past ∧
      4 * (run menu b k).blocked.card ≤ (menu k).card := by
    induction k with
    | zero => exact ⟨.start, by simp [run]⟩
    | succ k ih =>
      have h := pick_spec _ _ _ (hm (k+1)) _ ih.2 (hb k _ ih.1)
      exact ⟨.step ih.1 h.1, h.2.2.1⟩
  have now := pick_spec _ _ _ (hm (j+1)) _ (inv j).2 (hb j _ (inv j).1)
  have next := pick_spec _ _ _ (hm (j+2)) _ (inv (j+1)).2 (hb (j+1) _ (inv (j+1)).1)
  exact ⟨(inv j).1, now.1, fun h => next.2.1 (mem_filter.mpr ⟨next.1, h⟩)⟩

end Selection

section Application

/-- One test after fixing the history and next choice. The common phase cannot
depend on the current choice. The length can be a grid point or any prefix. -/
structure Test where
  M : ℕ
  L : ℕ
  v : ℕ → ℕ → ℂ
  f : ℕ → ℂ

noncomputable def Test.value (a : Test) (i : ℕ) := score a.M a.L (a.v i) a.f

structure Test.Valid (a : Test) (s : Finset ℕ) (R p : ℕ) : Prop where
  size : p ^ (16 * R) ≤ a.M
  cut : a.L ≤ a.M
  active : ∀ i ∈ s, ∀ n, ‖a.v i n‖ ≤ 1
  common : ∀ n, ‖a.f n‖ ≤ 1
  periods : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ∃ P : ℕ, 0 < P ∧ P ≤ p ^ (12 * R) ∧
    Function.Periodic (fun n => a.v j n * conj (a.v i n)) P ∧
    ∑ n ∈ range P, a.v j n * conj (a.v i n) = 0

theorem Test.moment (a : Test) (s : Finset ℕ) (hs : s.Nonempty) (R p : ℕ)
    (hp : 5 ≤ p) (hR : 1 ≤ R) (hB : p ^ (2 * R - 2) ≤ 6 * s.card)
    (ha : a.Valid s R p) :
    (∑ i ∈ s, a.value i ^ 2) / s.card ≤ 175 / 25 ^ R := by
  have hp0 : 0 < p := by omega
  have hm : 0 < a.M := lt_of_lt_of_le (by positivity) ha.size
  refine le_trans ?_ (mean_bound (p := p) (by exact_mod_cast hp) hR (by exact_mod_cast hB))
  apply period_shell s hs _ _ hm ha.cut _ _ ha.active ha.common _ (by positivity)
  intro i hi j hj hij
  obtain ⟨P, hP, hb, hper, hz⟩ := ha.periods i hi j hj hij
  refine ⟨P, hP, ?_, hper, hz⟩
  rw [← mul_div_assoc, mul_one, le_div_iff₀ (by positivity)]
  have : P * p ^ (4 * R) ≤ a.M := by
    refine le_trans (Nat.mul_le_mul_right _ hb) ?_
    rw [← pow_add, show 12 * R + 4 * R = 16 * R by omega]
    exact ha.size
  exact_mod_cast this

/-- Tests may vary in number between stages. Only menus, labels, and rational
readings enter the algorithm. The analytic data are used solely in the proof. -/
def columns (menu labels : ℕ → Finset ℕ) (R : ℕ → ℕ)
    (q : ℕ → List ℕ → ℕ → ℕ → ℕ → ℚ) : Columns :=
  fun j l y => failures (menu j) (labels j) (R j) (q j l y)

theorem simultaneous_selection (menu labels : ℕ → Finset ℕ) (R p : ℕ → ℕ)
    (q : ℕ → List ℕ → ℕ → ℕ → ℕ → ℚ) (data : ℕ → List ℕ → ℕ → ℕ → Test)
    (hm : ∀ j, (menu j).Nonempty)
    (hr : ∀ j, 32 ≤ R j) (hp : ∀ j, 5 ≤ p j)
    (hB : ∀ j, p j ^ (2 * R j - 2) ≤ 6 * (menu j).card)
    (ht : ∀ j, (labels j).card ≤ 16 * 4 ^ R j * R j ^ 4)
    (hv : ∀ j l, Legal menu j l → ∀ y ∈ menu (j+1), ∀ a ∈ labels j,
      (data j l y a).Valid (menu j) (R j) (p j))
    (he : ∀ j l, Legal menu j l → ∀ y ∈ menu (j+1), ∀ a ∈ labels j, ∀ i ∈ menu j,
      |(q j l y a i : ℝ) - (data j l y a).value i| ≤ 1 / (4 * (R j : ℝ)))
    (j : ℕ) :
    let b := columns menu labels R q
    let l := (run menu b j).past
    let i := selected menu b j
    let y := selected menu b (j+1)
    Legal menu j l ∧ i ∈ menu j ∧ ∀ a ∈ labels j,
      q j l y a i ≤ 2 / (R j : ℚ) ∧
      (data j l y a).value i ≤ 2 / (R j : ℝ) + 1 / (4 * (R j : ℝ)) := by
  let b := columns menu labels R q
  have hr' (k : ℕ) : 1 ≤ R k := le_trans (by decide : 1 ≤ 32) (hr k)
  have hb (k : ℕ) (l : List ℕ) (hl : Legal menu k l) (y : ℕ) (hy : y ∈ menu (k+1)) :
      16 * (b k l y).card < (menu k).card := by
    apply simultaneous _ (hm k) _ _ (hr k) (ht k) (fun a => (data k l y a).value)
      _ (he k l hl y hy)
    intro a ha
    exact Test.moment _ _ (hm k) _ _ (hp k) (hr' k) (hB k) (hv k l hl y hy a ha)
  obtain ⟨hl, hi, hg⟩ := selection menu b hm hb j
  have hy := (selection menu b hm hb (j+1)).2.1
  refine ⟨hl, hi, ?_⟩
  intro a ha
  have hn : ¬ bad (R j) (q j (run menu b j).past (selected menu b (j+1)) a
      (selected menu b j)) := fun h => hg (mem_biUnion.mpr ⟨a, ha, mem_filter.mpr ⟨hi,h⟩⟩)
  exact ⟨le_of_not_gt hn, (threshold (hr' j) (he j _ hl _ hy a ha _ hi)).2 hn⟩

end Application

section Extension

/-- Character convention and sign of the active summand. -/
noncomputable def e (x : ℝ) : ℂ := Complex.exp (((2 * Real.pi * x : ℝ) : ℂ) * Complex.I)

theorem norm_e (x : ℝ) : ‖e x‖ = 1 := Complex.norm_exp_ofReal_mul_I _

theorem sub_e (x y : ℝ) : e x * conj (e y) = e (x - y) := by
  unfold e
  rw [← Complex.exp_conj, ← Complex.exp_add, map_mul, Complex.conj_I, Complex.conj_ofReal]
  push_cast
  congr 1
  ring

theorem grid_floor (M R N : ℕ) (hm : 0 < M) (hr : 0 < R) (hn : N ≤ M) :
    ∃ r ≤ R, r * M / R ≤ N ∧ (N - r * M / R) * R ≤ M + R := by
  let r := N * R / M
  have h : r * M ≤ N * R := Nat.div_mul_le_self _ _
  have hk : r * M / R ≤ N := by
    exact (Nat.div_le_iff_le_mul hr).mpr (by omega)
  refine ⟨r, Nat.le_of_mul_le_mul_right (h.trans ?_) hm, hk, ?_⟩
  · rw [mul_comm R M]
    exact Nat.mul_le_mul_right _ hn
  · have h₁ : N * R < r * M + M := Nat.lt_div_mul_add hm
    have h₂ : r * M < r * M / R * R + R := Nat.lt_div_mul_add hr
    rw [Nat.sub_mul]
    omega

/-- All short sums have the same denominator M. The omitted tail is allowed
to change each character by η on this shell. The empty grid point is free. -/
theorem grid_to_shell (M R : ℕ) (hm : 0 < M) (hr : 0 < R)
    (g G : ℕ → ℂ) (C η : ℝ) (hc : 0 ≤ C) (he : 0 ≤ η)
    (hg : ∀ n < M, ‖g n‖ ≤ 1)
    (ht : ∀ n < M, ‖G n - g n‖ ≤ η)
    (hgrid : ∀ r : ℕ, 1 ≤ r → r ≤ R → ‖∑ n ∈ range (r*M/R), g n‖ / M ≤ C)
    (N : ℕ) (hn : N ≤ M) :
    ‖∑ n ∈ range N, G n‖ ≤ (C + 1 / (R : ℝ) + 1 / (M : ℝ) + η) * M := by
  obtain ⟨r, hR, hk, hd⟩ := grid_floor M R N hm hr hn
  let K := r * M / R
  have hm' : (0 : ℝ) < M := by exact_mod_cast hm
  have hr' : (0 : ℝ) < R := by exact_mod_cast hr
  have hK : ‖∑ n ∈ range K, g n‖ ≤ C * M := by
    by_cases hz : r = 0
    · simp [K, hz, mul_nonneg hc hm'.le]
    · exact (div_le_iff₀ hm').mp (hgrid r (by omega) hR)
  have gap : ((N - K : ℕ) : ℝ) ≤ M / (R : ℝ) + 1 := by
    have h : ((N - K : ℕ) : ℝ) * R ≤ (M : ℝ) + R := by exact_mod_cast hd
    rw [← sub_le_iff_le_add, le_div_iff₀ hr']
    linarith
  have short : ‖∑ n ∈ range N, g n‖ ≤ C * M + ((M : ℝ) / R + 1) := by
    rw [← sum_range_add_sum_Ico (f := g) (show K ≤ N from hk)]
    refine (norm_add_le _ _).trans (add_le_add hK ?_)
    refine (norm_sum_le_of_le _ (n := fun _ => 1) (fun n h => hg n
      (lt_of_lt_of_le (mem_Ico.mp h).2 hn))).trans ?_
    simpa using gap
  refine (sub_le_iff_le_add'.mp ((norm_sub_norm_le _ (∑ n ∈ range N, g n)).trans
    (show ‖(∑ n ∈ range N, G n) - ∑ n ∈ range N, g n‖ ≤ (M : ℝ) * η from ?_))).trans ?_
  · rw [← sum_sub_distrib]
    refine (norm_sum_le_of_le _ (n := fun _ => η)
      (fun n h => ht n (lt_of_lt_of_le (mem_range.mp h) hn))).trans ?_
    rw [sum_const, card_range, nsmul_eq_mul]
    gcongr
  · have h : (C + 1 / (R : ℝ) + 1 / (M : ℝ) + η) * M =
        C * M + ((M : ℝ) / R + 1) + M * η := by field_simp; ring
    linarith
end Extension

section Dyadic
open Filter Topology

/-- Uniform smallness on initial segments of late dyadic shells suffices
for convergence of the full complex averages at every cutoff. -/
theorem dyadic_limit (G : ℕ → ℂ)
    (h : ∀ ε : ℝ, 0 < ε → ∃ K : ℕ, ∀ k ≥ K, ∀ N ≤ 2 ^ k,
      ‖∑ n ∈ range N, G (2 ^ k + n)‖ ≤ ε * (2 : ℝ) ^ k) :
    Tendsto (fun N : ℕ => (∑ n ∈ range N, G n) / (N : ℂ)) atTop (𝓝 0) := by
  rw [Metric.tendsto_nhds]
  intro ε he
  obtain ⟨K, hK⟩ := h (ε / 4) (by positivity)
  let A := ‖∑ n ∈ range (2 ^ K), G n‖
  have full (k : ℕ) (hk : K ≤ k) :
      ‖∑ n ∈ range (2 ^ k), G n‖ ≤ A + ε / 4 * (2 : ℝ) ^ k := by
    induction k, hk using Nat.le_induction with
    | base => exact le_add_of_nonneg_right (by positivity)
    | succ k hk ih =>
      rw [pow_succ, mul_two, sum_range_add]
      exact (norm_add_le _ _).trans ((add_le_add ih (hK k hk _ le_rfl)).trans (by
        rw [pow_succ]; linarith))
  have ha : Tendsto (fun N : ℕ => A / (N : ℝ)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop (2 ^ K), ha.eventually (gt_mem_nhds
    (show (0 : ℝ) < ε / 2 by positivity))] with N hN hA
  have hn : 0 < N := lt_of_lt_of_le (by positivity) hN
  have hn' : (0 : ℝ) < N := by exact_mod_cast hn
  let k := Nat.log 2 N
  have hk : K ≤ k := Nat.le_log_of_pow_le (by decide) hN
  have h₁ : 2 ^ k ≤ N := Nat.pow_log_le_self _ hn.ne'
  have h₂ : N - 2 ^ k ≤ 2 ^ k := by
    have h₃ : N < 2 ^ (k+1) := Nat.lt_pow_succ_log_self (by decide) N
    rw [pow_succ] at h₃
    omega
  have h₄ : (2 : ℝ) ^ k ≤ N := by exact_mod_cast h₁
  change A / (N : ℝ) < ε / 2 at hA
  rw [dist_zero_right, norm_div, Complex.norm_natCast, div_lt_iff₀ hn']
  conv_lhs => rw [← Nat.add_sub_of_le h₁, sum_range_add]
  refine (norm_add_le _ _).trans_lt ((add_le_add (full k hk) (hK k hk _ h₂)).trans_lt ?_)
  nlinarith [(div_lt_iff₀ hn').mp hA, mul_le_mul_of_nonneg_left h₄ he.le]
end Dyadic

end NormalityChecker.Phase75Gram
