module

public import NormalityChecker.Phase99StrictHalf
public import NormalityChecker.Phase99MixedTraces

/-!
# Height bounds for horizon-dependent quadratic trace bases

The first bound uses both minimal indices from the D0 generator. The second
uses the first odd power above the unsteered error threshold. No bound on
a quartic steering parameter or on the execution time is asserted here.
-/

@[expose] public section
set_option autoImplicit false
noncomputable section

namespace NormalityChecker.Phase100QuadraticSize
open Finset Phase93Range Phase98Quadratic Phase99StrictHalf

variable {x : ℝ}

section Strict
variable (D : QuadraticUnitData x)

private lemma scale_upper {C ε : ℝ} (hC : 0 ≤ C) (he : 0 < ε) :
    D.u ^ scale D C ε ≤ (D.t₁ : ℝ) * (C / ε + 2) := by
  let B := ⌈C / ε⌉₊ + 1
  have ht : (3 : ℝ) ≤ D.t₁ := by exact_mod_cast D.three_le_t₁
  have hb : (B : ℝ) ≤ C / ε + 2 := by
    unfold B
    push_cast
    linarith [Nat.ceil_lt_add_one (div_nonneg hC he.le)]
  calc
    _ ≤ (traceSeq D.t₁ (scale D C ε) : ℝ) := by
      rw [traceSeq_closed D.one_lt_u D.unit_trace]
      exact le_add_of_nonneg_right (D.inv_pow_pos _).le
    _ ≤ (D.t₁ : ℝ) * B := by
      exact_mod_cast traceSeq_traceIndex_le D.three_le_t₁ (B := B) (by unfold B; omega)
    _ ≤ _ := mul_le_mul_of_nonneg_left hb (by linarith)

private lemma poly_mass (a c : ℤ) (d : ℕ) :
    eval 1 one_ne_zero (poly a c d) = 2 * (a + (d : ℝ) * c) := by
  simp only [poly, pair, map_add, map_sum, eval_single, one_zpow, mul_one]
  simp; ring

private lemma poly_height {a c : ℤ} (ha : 1 ≤ a) (hc : 1 ≤ c) (d k : ℕ) :
    (polyBase D a c d k : ℝ) ≤
      D.A * eval 1 one_ne_zero (poly a c d) * (D.u ^ k) ^ (2 * d + 1) := by
  let Z := (D.u ^ k) ^ (2 * d + 1)
  have hw {w : ℤ} (h : 1 ≤ w) {j : ℕ} (hj : j ≤ 2 * d + 1) :
      (traceBase w.toNat D.t₁ (k * j) : ℝ) ≤ 2 * (w : ℝ) * Z := by
    rw [traceBase_cast _ D.three_le_t₁, traceSeq_closed D.one_lt_u D.unit_trace]
    have hw' : (w.toNat : ℝ) = w := by exact_mod_cast Int.toNat_of_nonneg (by omega : 0 ≤ w)
    rw [hw']
    have hz : 1 ≤ Z := one_le_pow₀ (one_le_pow₀ D.one_lt_u.le)
    have hpow : D.u ^ (k * j) ≤ Z := by
      rw [pow_mul]
      exact pow_le_pow_right₀ (one_le_pow₀ D.one_lt_u.le) hj
    have hw₀ : (1 : ℝ) ≤ w := by exact_mod_cast h
    nlinarith [mul_le_mul_of_nonneg_left (add_le_add hpow
      ((D.inv_pow_le_one (k * j)).trans hz)) (show (0 : ℝ) ≤ w by linarith)]
  rw [poly_mass, mul_assoc]
  simp only [polyBase, Nat.cast_mul, Nat.cast_add, Nat.cast_sum]
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
  calc
    _ ≤ 2 * (a : ℝ) * Z + ∑ _h ∈ Icc 1 d, 2 * (c : ℝ) * Z := by
      exact add_le_add (by simpa using hw ha (j := 1) (by omega))
        (sum_le_sum fun h hh => hw hc (by have := (mem_Icc.mp hh).2; omega))
    _ = _ := by simp [Z]; ring

private def factor (d : ℕ) : ℝ :=
  2 * D.A * (d + 1 : ℝ) * (D.t₁ * (8 * (D.A : ℝ) ^ 2 * |x - D.xbar| + 2))

/-- Height of the very witness returned by D0, including its two rounded scales. -/
theorem d0_height {d t v : ℤ} (P : PellData D d t v) {N : ℕ} (hN : 3 ≤ N)
    {R : ℝ} (hR : 2 * D.A * (d.toNat + 1 : ℝ) *
      (D.t₁ * (8 * (D.A : ℝ) ^ 2 * |x - D.xbar| + 2)) * N ≤ R)
    {a c : ℤ} (ha : 1 ≤ a) (hc : 1 ≤ c)
    (hu : D.u ^ halfScale D ((D.A : ℝ) ^ 2 * |x - D.xbar|) (1 / (8 * N)) =
      a + c * Real.sqrt d) :
    let H := D.A * eval 1 one_ne_zero (poly a c d.toNat)
    let k := scale D (|x - D.xbar| * H ^ (N - 1)) (1 / (8 * N))
    (polyBase D a c d.toNat k : ℝ) ≤ R ^ ((2 * d.toNat + 2) * N) := by
  intro H k
  let ε : ℝ := 1 / (8 * N)
  let G := |x - D.xbar|
  let M : ℝ := D.t₁ * (8 * (D.A : ℝ) ^ 2 * G + 2)
  have hn : (1 : ℝ) ≤ N := by exact_mod_cast (show 1 ≤ N by omega)
  have hA : (1 : ℝ) ≤ D.A := by exact_mod_cast D.one_le_A
  have ht : (3 : ℝ) ≤ D.t₁ := by exact_mod_cast D.three_le_t₁
  have he : 0 < ε := by unfold ε; positivity
  have hM : 0 ≤ M := by unfold M G; positivity
  have hg : 0 ≤ G := abs_nonneg _
  have hMR : M * N ≤ R := by
    change 2 * D.A * (d.toNat + 1 : ℝ) * M * N ≤ R at hR
    refine le_trans ?_ hR
    rw [mul_assoc _ M]
    exact le_mul_of_one_le_left (by positivity)
      (one_le_mul_of_one_le_of_one_le (by linarith) (by simp))
  have hm : D.u ^ halfScale D ((D.A : ℝ) ^ 2 * G) ε ≤ M * N := by
    refine (pow_le_pow_right₀ D.one_lt_u.le (show halfScale D ((D.A : ℝ) ^ 2 * G) ε ≤ scale D ((D.A : ℝ) ^ 2 * G) ε from
      by unfold halfScale; omega)).trans ?_
    refine (scale_upper D (C := (D.A : ℝ) ^ 2 * G) (by positivity) he).trans ?_
    unfold M ε
    rw [mul_assoc (D.t₁ : ℝ)]
    apply mul_le_mul_of_nonneg_left _ (by linarith)
    rw [one_div, div_inv_eq_mul]; nlinarith
  have ha' : (1 : ℝ) ≤ a := by exact_mod_cast ha
  have hc' : (1 : ℝ) ≤ c := by exact_mod_cast hc
  have hd : (1 : ℝ) ≤ Real.sqrt d :=
    Real.one_le_sqrt.mpr (by exact_mod_cast (show 1 ≤ d by have := P.pos; omega))
  rw [hu] at hm
  have haM : (a : ℝ) ≤ M * N := by nlinarith
  have hcM : (c : ℝ) ≤ M * N := by nlinarith
  have hH : 1 ≤ H := one_le_mul_of_one_le_of_one_le hA
    (eval_one_ge (poly_shape (a := a) (c := c) (by omega) (by omega) _).1)
  have hHR : H ≤ R := by
    unfold H
    rw [poly_mass]
    calc
      _ ≤ D.A * (2 * (M * N + (d.toNat : ℝ) * (M * N))) := by gcongr
      _ = 2 * D.A * (d.toNat + 1 : ℝ) * M * N := by ring
      _ ≤ _ := hR
  have hr := hH.trans hHR
  have hz : D.u ^ k ≤ R ^ N := by
    have hp : 1 ≤ H ^ (N - 1) := one_le_pow₀ hH
    have hG : G ≤ (D.A : ℝ) ^ 2 * G :=
      le_mul_of_one_le_left hg (one_le_pow₀ hA)
    refine (scale_upper D (C := G * H ^ (N - 1)) (by positivity) he).trans ?_
    calc
      _ ≤ M * N * H ^ (N - 1) := by
        unfold M ε
        rw [mul_assoc (D.t₁ : ℝ), mul_assoc (D.t₁ : ℝ)]
        apply mul_le_mul_of_nonneg_left _ (by linarith)
        rw [one_div, div_inv_eq_mul]
        nlinarith [mul_le_mul_of_nonneg_right hG
          (show 0 ≤ (N : ℝ) * H ^ (N - 1) by positivity),
          one_le_mul_of_one_le_of_one_le hn hp]
      _ ≤ R * R ^ (N - 1) := by gcongr
      _ = R ^ N := by rw [← pow_succ', Nat.sub_add_cancel (by omega : 1 ≤ N)]
  calc
    _ ≤ H * (D.u ^ k) ^ (2 * d.toNat + 1) := poly_height D ha hc _ _
    _ ≤ R * (R ^ N) ^ (2 * d.toNat + 1) := by have := unit_pos D; gcongr
    _ = R ^ (1 + N * (2 * d.toNat + 1)) := by rw [pow_add R 1, pow_one, pow_mul]
    _ ≤ _ := pow_le_pow_right₀ hr (by nlinarith)

/-- A fixed dyadic budget for the two rounded trace thresholds suffices for every N. -/
theorem QuadraticUnitData.strict_half_of_budget {d t v : ℤ} (P : PellData D d t v)
    (hne : D.xbar ≠ x) {s : ℕ} (hs : 1 ≤ s)
    (hbudget : 4 * (2 * D.A * (d.toNat + 1 : ℝ) *
      (D.t₁ * (8 * (D.A : ℝ) ^ 2 * |x - D.xbar| + 2))) ≤ (2 : ℝ) ^ (3 * s)) :
    ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
      b ≤ 2 ^ ((2 * d.toNat + 2) * s * N * (Nat.clog 2 (N + 1) + 1)) ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b x N ∧
      1 / 2 < starDiscrepancy b x N := by
  intro N hN
  let L := Nat.clog 2 (N + 1)
  have hn : N + 1 ≤ 2 ^ L := Nat.le_pow_clog (by decide) _
  have hl : 2 ≤ L := by
    by_contra! h
    have := Nat.pow_le_pow_right (by decide : 0 < 2) (show L ≤ 1 by omega)
    omega
  have ht : (3 : ℝ) ≤ D.t₁ := by exact_mod_cast D.three_le_t₁
  have hR : factor D d.toNat * N ≤ (2 : ℝ) ^ (s * (L + 1)) := by
    apply le_of_mul_le_mul_left _ (by norm_num : (0 : ℝ) < 4)
    rw [← mul_assoc]
    calc
      _ ≤ (2 : ℝ) ^ (3 * s) * 2 ^ L :=
        mul_le_mul hbudget (by exact_mod_cast (show N ≤ 2 ^ L by omega))
          (by positivity) (by positivity)
      _ ≤ _ := by
        rw [← pow_add, show (4 : ℝ) = 2 ^ 2 by norm_num, ← pow_add]
        exact pow_le_pow_right₀ (by norm_num) (by nlinarith)
  obtain ⟨a, c, ha, hc, hu, hb, hd⟩ := d0_generator D P hne hN
  refine ⟨_, hb, ?_, hd, (half_lt_margin hN).trans hd⟩
  have hh := d0_height D P hN hR ha hc hu
  dsimp only at hh
  rw [← pow_mul, show s * (L + 1) * ((2 * d.toNat + 2) * N) =
    (2 * d.toNat + 2) * s * N * (Nat.clog 2 (N + 1) + 1) by unfold L; ring] at hh
  exact_mod_cast hh

theorem QuadraticUnitData.strict_half_bounded {d t v : ℤ} (P : PellData D d t v)
    (hne : D.xbar ≠ x) :
    ∃ K : ℕ, ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
      b ≤ 2 ^ (K * N * (Nat.clog 2 (N + 1) + 1)) ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b x N ∧
      1 / 2 < starDiscrepancy b x N := by
  obtain ⟨r, hr⟩ := pow_unbounded_of_one_lt (4 * factor D d.toNat) (by norm_num : (1 : ℝ) < 2)
  exact ⟨_, QuadraticUnitData.strict_half_of_budget D P hne (s := r + 1) (by omega)
    (hr.le.trans (pow_le_pow_right₀ (by norm_num) (by omega)))⟩

/-- Both roots and arbitrary positive leading coefficients are allowed. -/
theorem quadratic_irrational_strict_half_bounded {A : ℕ} {B C : ℤ} (hA : 1 ≤ A)
    (hx : Irrational x) (h : (A : ℝ) * x ^ 2 + B * x + C = 0) :
    ∃ K : ℕ, ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
      b ≤ 2 ^ (K * N * (Nat.clog 2 (N + 1) + 1)) ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b x N ∧
      1 / 2 < starDiscrepancy b x N := by
  obtain ⟨D, _, _, hne, t, v, P⟩ := exists_pell_data hA hx h
  exact QuadraticUnitData.strict_half_bounded D P hne

private lemma root_bounds : 1 < Real.sqrt 2 ∧ Real.sqrt 2 < 3 / 2 ∧
    2 < Real.sqrt 5 ∧ Real.sqrt 5 < 3 :=
  ⟨Real.lt_sqrt_of_sq_lt (by norm_num), (Real.sqrt_lt' (by norm_num)).mpr (by norm_num),
    Real.lt_sqrt_of_sq_lt (by norm_num), (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)⟩

theorem sqrt_two_strict_half_bounded :
    ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
      b ≤ 2 ^ (24 * N * (Nat.clog 2 (N + 1) + 1)) ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b (Real.sqrt 2) N ∧
      1 / 2 < starDiscrepancy b (Real.sqrt 2) N := by
  have P : PellData sqrtTwoData 2 3 2 := by
    refine ⟨by decide, ?_, by decide, by decide, by decide, ?_, ?_⟩
    · rintro ⟨n, hn⟩
      by_cases h : n ≤ -2 <;> by_cases h' : n ≥ 2 <;> nlinarith
    · norm_num [sqrtTwoData, Phase98Quadratic.QuadraticUnitData.ofInitial]
    · simpa [sqrtTwoData, Phase98Quadratic.QuadraticUnitData.ofInitial] using silver_unit_inv
  obtain ⟨h₁, h₂, _, _⟩ := root_bounds
  apply QuadraticUnitData.strict_half_of_budget sqrtTwoData P _ (s := 4) (by decide)
  all_goals
    norm_num [sqrtTwoData, Phase98Quadratic.QuadraticUnitData.ofInitial]
    first | linarith | rw [abs_of_pos (by linarith)]; linarith

private def goldenPell : QuadraticUnitData phi := by
  have hs : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hi : (9 + 4 * Real.sqrt 5)⁻¹ = 9 - 4 * Real.sqrt 5 :=
    inv_eq_of_mul_eq_one_right (by linear_combination (-16) * hs)
  exact .ofInitial 1 le_rfl ((1 - Real.sqrt 5) / 2) (9 + 4 * Real.sqrt 5)
    (by linarith [root_bounds.2.2.1]) 18 (by decide) (by rw [hi]; push_cast; ring) 1 29
    (by unfold phi; push_cast; ring)
    (by rw [hi]; unfold phi; push_cast; linear_combination (-4) * hs)

theorem phi_strict_half_bounded :
    ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
      b ≤ 2 ^ (60 * N * (Nat.clog 2 (N + 1) + 1)) ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b phi N ∧
      1 / 2 < starDiscrepancy b phi N := by
  have P : PellData goldenPell 5 9 4 := by
    refine ⟨by decide, ?_, by decide, by decide, by decide, ?_, ?_⟩
    · rintro ⟨n, hn⟩
      by_cases h : n ≤ -3 <;> by_cases h' : n ≥ 3 <;> nlinarith
    · norm_num [goldenPell, Phase98Quadratic.QuadraticUnitData.ofInitial]
    · norm_num [goldenPell, Phase98Quadratic.QuadraticUnitData.ofInitial]
      exact inv_eq_of_mul_eq_one_right (by
        linear_combination (-16) * (Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)))
  obtain ⟨_, _, h₁, h₂⟩ := root_bounds
  apply QuadraticUnitData.strict_half_of_budget goldenPell P _ (s := 5) (by decide)
  all_goals
    norm_num [goldenPell, Phase98Quadratic.QuadraticUnitData.ofInitial, phi]
    first | linarith | rw [abs_of_pos (by linarith)]; linarith

end Strict

section Mixed
open Phase99Mixed
variable (D : NormNegOneUnitData x)

/-- Rounding up to an odd index costs at most a factor of u² above max(1,T). -/
private lemma odd_above {u : ℝ} (hu : 1 < u) (T : ℝ) :
    ∃ k : ℕ, Odd k ∧ T < u ^ k ∧ u ^ k ≤ u ^ 2 * max 1 T := by
  classical
  have hex : ∃ n : ℕ, T < u ^ (2 * n + 1) := by
    obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt T hu
    exact ⟨n, hn.trans_le (pow_le_pow_right₀ hu.le (by omega))⟩
  refine ⟨_, ⟨Nat.find hex, rfl⟩, Nat.find_spec hex, ?_⟩
  cases h : Nat.find hex with
  | zero =>
    simpa using (show u ^ 1 ≤ u ^ 2 * max 1 T from
      (pow_le_pow_right₀ hu.le (by decide : 1 ≤ 2)).trans
        (le_mul_of_one_le_right (by positivity) (le_max_left _ _)))
  | succ n =>
    have hn : u ^ (2 * n + 1) ≤ T :=
      le_of_not_gt (Nat.find_min hex (show n < Nat.find hex by omega))
    rw [show 2 * (n + 1) + 1 = 2 + (2 * n + 1) by omega, pow_add]
    exact mul_le_mul_of_nonneg_left (hn.trans (le_max_right _ _)) (by positivity)

/-- An odd index with both the Phase 99 hit condition and an explicit power cap. -/
theorem NormNegOneUnitData.bounded_index {N r j : ℕ} (hN : 2 ≤ N)
    (hr : D.u ^ 2 * (32 * |x - D.xbar| + 1) ≤ 2 ^ (2 * r))
    (hj : 4 * (D.A : ℝ) ≤ 2 ^ j) :
    ∃ k : ℕ, Odd k ∧
      |x - D.xbar| * (4 * (D.A : ℝ)) ^ N / D.u ^ k < 1 / (32 * N) ∧
      D.u ^ k ≤ 2 ^ ((r + j + 1) * N) := by
  let G := |x - D.xbar|
  let W := (4 * (D.A : ℝ)) ^ N
  have hn : (2 : ℝ) ≤ N := by exact_mod_cast hN
  have ha : (1 : ℝ) ≤ D.A := by exact_mod_cast D.one_le_A
  have hw : 1 ≤ W := one_le_pow₀ (by linarith)
  have hu := D.u_pos
  have hg : 0 ≤ G := abs_nonneg _
  obtain ⟨k, hk, ht, hz⟩ := odd_above D.one_lt_u (32 * N * G * W)
  refine ⟨k, hk, ?_, hz.trans ?_⟩
  · rw [div_lt_div_iff₀ (by positivity) (by positivity)]
    change G * W * (32 * N) < 1 * D.u ^ k
    linarith
  have hn' : (N : ℝ) ≤ 2 ^ N := by exact_mod_cast (Nat.lt_two_pow_self (n := N)).le
  calc
    _ ≤ D.u ^ 2 * ((32 * G + 1) * W * N) := by
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      exact max_le (one_le_mul_of_one_le_of_one_le
        (one_le_mul_of_one_le_of_one_le (by linarith) hw) (by linarith)) (by nlinarith)
    _ = D.u ^ 2 * (32 * G + 1) * W * N := by ring
    _ ≤ (2 : ℝ) ^ (r * N) * (2 ^ j) ^ N * 2 ^ N := by
      have hr' : D.u ^ 2 * (32 * G + 1) ≤ 2 ^ (r * N) :=
        hr.trans (pow_le_pow_right₀ (by norm_num) (by nlinarith))
      unfold W
      gcongr
    _ = _ := by rw [← pow_mul, ← pow_add, ← pow_add]; ring_nf

theorem NormNegOneUnitData.unsteered_of_budget {r j K : ℕ}
    (hr : D.u ^ 2 * (32 * |x - D.xbar| + 1) ≤ 2 ^ (2 * r))
    (hj : 4 * (D.A : ℝ) ≤ 2 ^ j) (hK : j + 3 * (r + j + 1) ≤ 2 * K) :
    ∀ N : ℕ, 2 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ b ≤ 2 ^ (K * N ^ 2) ∧
      3 / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b x N := by
  intro N hN
  obtain ⟨k, hk, he, hz⟩ := NormNegOneUnitData.bounded_index D hN hr hj
  let m := Phase99Mixed.scale N
  have hm : N ≤ m := scale_ge N
  have hm' : 2 * m ≤ 3 * N := by unfold m Phase99Mixed.scale; omega
  obtain ⟨hb, hb'⟩ := D.base_spec (q := 1) le_rfl hk (scale_even N)
  refine ⟨_, hb, ?_, ?_⟩
  · let z := D.u ^ k
    have hz₁ : 1 ≤ z := one_le_pow₀ D.one_lt_u.le
    have hz₂ : z ≤ z ^ m := by
      simpa using (pow_le_pow_right₀ hz₁ (show 1 ≤ m by omega))
    have hp : 1 ≤ z ^ m := one_le_pow₀ hz₁
    have hc : j + (r + j + 1) * N * m ≤ K * N ^ 2 := by
      have h₁ := Nat.mul_le_mul_left ((r + j + 1) * N) hm'
      have h₂ := Nat.mul_le_mul_right (N ^ 2) hK
      have h₃ := Nat.mul_le_mul_left j (show 2 ≤ N ^ 2 by nlinarith)
      nlinarith
    have hh : (D.base 1 k m : ℝ) ≤ 2 ^ (K * N ^ 2) := by
      rw [hb', Nat.cast_one, mul_one]
      calc
        _ ≤ 4 * (D.A : ℝ) * z ^ m := by
          rw [mul_comm 4, mul_assoc]
          apply mul_le_mul_of_nonneg_left _ (by positivity)
          change z - z⁻¹ + z ^ m + (z ^ m)⁻¹ ≤ 4 * z ^ m
          linarith [inv_le_one_of_one_le₀ hp, show 0 ≤ z⁻¹ by positivity]
        _ ≤ (2 : ℝ) ^ j * (2 ^ ((r + j + 1) * N)) ^ m := by
          exact mul_le_mul hj (pow_le_pow_left₀ (by positivity) hz m)
            (by positivity) (by positivity)
        _ ≤ _ := by rw [← pow_mul, ← pow_add]; exact pow_le_pow_right₀ (by norm_num) hc
    exact_mod_cast hh
  · have hn : (2 : ℝ) ≤ N := by exact_mod_cast hN
    have hp : (0 : ℝ) < N := by linarith
    have hw : (0 : ℝ) < 1 / (32 * (N : ℝ)) := by positivity
    have hw' : 2 * (1 / (32 * (N : ℝ))) ≤ 1 := by field_simp; linarith
    have hd := discrepancy_of_hits (by omega : 1 ≤ N) hw hw' (filter_subset _ _)
      (D.ordinary_hits (q := 1) le_rfl hk (by simpa using he))
    have hc : 3 * (N : ℝ) ≤ 4 * (Phase99Mixed.hits N).card + 3 := by
      exact_mod_cast (show 3 * N ≤ 4 * (Phase99Mixed.hits N).card + 3 by
        rw [Phase99Mixed.hits_card]; omega)
    unfold Phase99Mixed.hits at hc
    refine lt_of_le_of_lt ?_ hd
    field_simp
    linarith

include D in
theorem NormNegOneUnitData.unsteered_bounded :
    ∃ K : ℕ, ∀ N : ℕ, 2 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ b ≤ 2 ^ (K * N ^ 2) ∧
      3 / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b x N := by
  obtain ⟨r, hr⟩ := pow_unbounded_of_one_lt (D.u ^ 2 * (32 * |x - D.xbar| + 1))
    (by norm_num : (1 : ℝ) < 2)
  obtain ⟨j, hj⟩ := pow_unbounded_of_one_lt (4 * (D.A : ℝ)) (by norm_num : (1 : ℝ) < 2)
  refine ⟨j + 3 * (r + j + 1), NormNegOneUnitData.unsteered_of_budget D (r := r)
    ?_ hj.le (by omega)⟩
  exact hr.le.trans (pow_le_pow_right₀ (by norm_num) (by omega))

theorem sqrt_two_unsteered_three_quarters_bounded :
    ∀ N : ℕ, 2 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ b ≤ 2 ^ (13 * N ^ 2) ∧
      3 / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 2) N := by
  apply NormNegOneUnitData.unsteered_of_budget sqrtTwoUnit (r := 5) (j := 2)
    _ (by norm_num [sqrtTwoUnit, Phase99Mixed.NormNegOneUnitData.ofInitial]) (by decide)
  obtain ⟨h₁, h₂, _, _⟩ := root_bounds
  change (1 + Real.sqrt 2) ^ 2 * (32 * |Real.sqrt 2 - -Real.sqrt 2| + 1) ≤ _
  rw [abs_of_pos (by linarith : 0 < Real.sqrt 2 - -Real.sqrt 2)]
  calc
    _ ≤ (1 + 3 / 2 : ℝ) ^ 2 * (32 * 3 + 1) := by gcongr <;> linarith
    _ ≤ _ := by norm_num

theorem phi_unsteered_three_quarters_bounded :
    ∀ N : ℕ, 2 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ b ≤ 2 ^ (12 * N ^ 2) ∧
      3 / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b phi N := by
  apply NormNegOneUnitData.unsteered_of_budget phiUnit (r := 4) (j := 2)
    _ (by norm_num [phiUnit, Phase99Mixed.NormNegOneUnitData.ofInitial]) (by decide)
  obtain ⟨_, _, h₁, h₂⟩ := root_bounds
  change phi ^ 2 * (32 * |phi - (1 - Real.sqrt 5) / 2| + 1) ≤ _
  rw [phi_sq_eq_unit, abs_of_pos (by unfold phi; linarith :
    0 < phi - (1 - Real.sqrt 5) / 2)]
  have h₃ : Real.sqrt 5 < 5 / 2 := (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)
  calc
    _ ≤ (3 : ℝ) * (32 * (5 / 2) + 1) := by
      unfold phi
      apply mul_le_mul _ _ _ (by norm_num) <;> linarith
    _ ≤ _ := by norm_num

end Mixed
end NormalityChecker.Phase100QuadraticSize
end
