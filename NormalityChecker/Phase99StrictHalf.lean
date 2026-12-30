module

public import NormalityChecker.Phase98QuadraticTrace
public import Mathlib.Algebra.MonoidAlgebra.Lift

/-!
# A strict half at every horizon from three onwards

The odd frequencies force the odd central coefficients to vanish. The square instead
has a prescribed positive central coefficient, itself a Pell trace. The conditional
steering variant uses the same estimate for the noncentral terms.
-/

@[expose] public section
set_option autoImplicit false
noncomputable section

open Finset AddMonoidAlgebra NormalityChecker.Phase93Range NormalityChecker.Phase98Quadratic

namespace NormalityChecker.Phase99StrictHalf

abbrev Laurent := AddMonoidAlgebra ℤ ℤ

def eval (z : ℝ) (hz : z ≠ 0) : Laurent →+* ℝ :=
  liftNCRingHom (Int.castRingHom ℝ)
    { toFun := fun n : Multiplicative ℤ => z ^ n.toAdd
      map_one' := zpow_zero z
      map_mul' := fun _ _ => zpow_add₀ hz _ _ }
    (fun _ _ => Commute.all _ _)

theorem eval_single {z : ℝ} (hz : z ≠ 0) (j r : ℤ) :
    eval z hz (single j r) = r * z ^ j := by
  simpa [eval] using liftNCRingHom_single (Int.castRingHom ℝ)
    (show Multiplicative ℤ →* ℝ from
      { toFun := fun n => z ^ n.toAdd
        map_one' := zpow_zero z
        map_mul' := fun _ _ => zpow_add₀ hz _ _ })
    (fun _ _ => Commute.all _ _) j r

theorem expansion {z : ℝ} (hz : z ≠ 0) (p : Laurent) :
    eval z hz p = ∑ j ∈ p.coeff.support, (p.coeff j : ℝ) * z ^ j := by
  conv_lhs => rw [← sum_coeff_single p, Finsupp.sum, map_sum]
  simp_rw [eval_single]

def central (p : Laurent) : ℤ := p.coeff 0

def Symmetric (p : Laurent) : Prop := ∀ j, p.coeff (-j) = p.coeff j

def l1Norm (p : Laurent) : ℝ := ∑ j ∈ p.coeff.support, |(p.coeff j : ℝ)|

theorem sum_abs_le (p : Laurent) (s : Finset ℤ) :
    ∑ j ∈ s, |(p.coeff j : ℝ)| ≤ l1Norm p := by
  calc
    _ = ∑ j ∈ s ∩ p.coeff.support, |(p.coeff j : ℝ)| := by
      symm
      refine sum_subset inter_subset_left (fun j hj hn => ?_)
      have : j ∉ p.coeff.support := fun h => hn (mem_inter.mpr ⟨hj, h⟩)
      simp [Finsupp.notMem_support_iff.mp this]
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg inter_subset_right fun _ _ _ => abs_nonneg _

theorem l1Norm_mul_le (p q : Laurent) : l1Norm (p * q) ≤ l1Norm p * l1Norm q := by
  let s := (p * q).coeff.support
  calc
    _ ≤ ∑ j ∈ s, ∑ h ∈ p.coeff.support,
        |(p.coeff h : ℝ)| * |(q.coeff (-h + j) : ℝ)| := by
      refine sum_le_sum fun j _ => ?_
      rw [coeff_mul_apply_left, Finsupp.sum, Int.cast_sum]
      simpa only [Int.cast_mul, abs_mul] using
        (abs_sum_le_sum_abs (fun h => ((p.coeff h * q.coeff (-h + j) : ℤ) : ℝ))
          p.coeff.support)
    _ ≤ _ := by
      rw [sum_comm, l1Norm, sum_mul]
      refine sum_le_sum fun h _ => ?_
      rw [← mul_sum]
      apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
      simpa only [sum_image (show Set.InjOn (fun j => -h + j) s from
        fun _ _ _ _ H => add_left_cancel H)] using sum_abs_le q (s.image fun j => -h + j)

theorem Symmetric.mem_neg {p : Laurent} (hp : Symmetric p) {j : ℤ}
    (h : j ∈ p.coeff.support) : -j ∈ p.coeff.support := by
  rwa [Finsupp.mem_support_iff, hp j, ← Finsupp.mem_support_iff]

theorem Symmetric.mul {p q : Laurent} (hp : Symmetric p) (hq : Symmetric q) :
    Symmetric (p * q) := by
  intro j
  simp only [coeff_mul_apply_left, Finsupp.sum]
  refine sum_bij' (fun h _ => -h) (fun h _ => -h) (fun _ h => hp.mem_neg h)
    (fun _ h => hp.mem_neg h) (fun _ _ => neg_neg _) (fun _ _ => neg_neg _) ?_
  intro h _
  rw [hp h, show -h + -j = -(- -h + j) by omega, hq]

theorem Symmetric.pow {p : Laurent} (hp : Symmetric p) (i : ℕ) : Symmetric (p ^ i) := by
  induction i with
  | zero => intro j; simp only [pow_zero, one_def, coeff_single, Finsupp.single_apply]; split_ifs <;> omega
  | succ i ih => rw [pow_succ]; exact ih.mul hp

def positiveSupport (p : Laurent) := p.coeff.support.filter (0 < ·)

theorem paired_expansion {p : Laurent} (hp : Symmetric p) {z : ℝ} (hz : z ≠ 0) :
    eval z hz p = central p + ∑ j ∈ positiveSupport p,
      (p.coeff j : ℝ) * (z ^ j.toNat + z⁻¹ ^ j.toNat) := by
  let F := fun j : ℤ => (p.coeff j : ℝ) * z ^ j
  let s := p.coeff.support
  have hzero : (∑ j ∈ s with j = 0, F j) = (central p : ℝ) := by
    simp only [sum_filter, sum_ite_eq', F, s, central, zpow_zero, mul_one]
    split
    · rfl
    · rename_i h; simp [Finsupp.notMem_support_iff.mp h]
  have hsplit : (s.filter (fun j => ¬ j = 0)).filter (0 < ·) = positiveSupport p := by
    ext j; simp only [positiveSupport, s, mem_filter]; grind
  have hneg : (∑ j ∈ (s.filter (fun j => ¬ j = 0)) with ¬ 0 < j, F j) =
      ∑ j ∈ positiveSupport p, F (-j) := by
    refine sum_bij' (fun j _ => -j) (fun j _ => -j) ?_ ?_
      (fun _ _ => neg_neg _) (fun _ _ => neg_neg _) (fun _ _ => by simp)
    · intro j hj
      simp only [mem_filter] at hj
      exact mem_filter.mpr ⟨hp.mem_neg hj.1.1, by omega⟩
    · intro j hj
      obtain ⟨hs, hj⟩ := mem_filter.mp hj
      exact mem_filter.mpr ⟨mem_filter.mpr ⟨hp.mem_neg hs, by omega⟩, by omega⟩
  rw [expansion, ← sum_filter_add_sum_filter_not s (· = 0) F, hzero,
    ← sum_filter_add_sum_filter_not _ (0 < ·) F, hsplit, hneg, ← sum_add_distrib]
  congr 1
  refine sum_congr rfl fun j hj => ?_
  have hj' := (mem_filter.mp hj).2
  dsimp only [F]
  rw [hp, zpow_neg, inv_pow, ← zpow_natCast, Int.toNat_of_nonneg (by omega), mul_add]

/-- A positive first coefficient witnesses strictness at every positive power. -/
structure OddShape (p : Laurent) : Prop where
  symm : Symmetric p
  nn : ∀ j, 0 ≤ p.coeff j
  first : 0 < p.coeff 1
  odd : ∀ j ∈ p.coeff.support, j % 2 = 1

theorem OddShape.power {p : Laurent} (h : OddShape p) (i : ℕ) :
    (∀ j, 0 ≤ (p ^ i).coeff j) ∧ 0 < (p ^ i).coeff i ∧
    ∀ j ∈ (p ^ i).coeff.support, j % 2 = (i : ℤ) % 2 := by
  induction i with
  | zero =>
    simp only [pow_zero, one_def, coeff_single, Nat.cast_zero, Finsupp.single_apply,
      Finsupp.mem_support_iff]
    grind
  | succ i ih =>
    rw [pow_succ']
    have hn (j t : ℤ) : 0 ≤ p.coeff t * (p ^ i).coeff (-t + j) :=
      mul_nonneg (h.nn _) (ih.1 _)
    refine ⟨fun j => ?_, ?_, fun j hj => ?_⟩
    · rw [coeff_mul_apply_left, Finsupp.sum]
      exact sum_nonneg fun t _ => hn j t
    · rw [coeff_mul_apply_left, Finsupp.sum]
      refine sum_pos' (fun t _ => hn _ t) ⟨1, Finsupp.mem_support_iff.mpr h.first.ne', ?_⟩
      simpa using mul_pos h.first ih.2.1
    · rw [Finsupp.mem_support_iff, coeff_mul_apply_left, Finsupp.sum] at hj
      by_contra he
      apply hj
      refine sum_eq_zero fun t ht => ?_
      have ht' := h.odd _ ht
      have hzero : -t + j ∉ (p ^ i).coeff.support := fun hm => by
        have := ih.2.2 _ hm
        omega
      rw [Finsupp.notMem_support_iff.mp hzero, mul_zero]

theorem OddShape.l1Norm_pow {p : Laurent} (h : OddShape p) (i : ℕ) :
    l1Norm (p ^ i) = eval 1 one_ne_zero p ^ i := by
  rw [← map_pow, expansion]
  refine sum_congr rfl fun j _ => ?_
  rw [one_zpow, mul_one, abs_of_nonneg]
  exact_mod_cast (h.power i).1 j

theorem OddShape.odd_central {p : Laurent} (h : OddShape p) (m : ℕ) :
    central (p ^ (2 * m + 1)) = 0 := by
  apply Finsupp.notMem_support_iff.mp
  intro he
  have := (h.power (2 * m + 1)).2.2 0 he
  omega

def pair (j w : ℤ) : Laurent := single j w + single (-j) w

/-- The parameter d counts the extra pairs of odd frequencies. -/
def poly (a c : ℤ) (d : ℕ) : Laurent :=
  pair 1 a + ∑ h ∈ Icc 1 d, pair (2 * (h : ℤ) + 1) c

theorem poly_succ (a c : ℤ) (d : ℕ) :
    poly a c (d + 1) = poly a c d + pair (2 * ((d : ℤ) + 1) + 1) c := by
  simp only [poly, sum_Icc_succ_top (show 1 ≤ d + 1 by omega), Nat.cast_add, Nat.cast_one,
    add_assoc]

theorem poly_shape {a c : ℤ} (ha : 0 < a) (hc : 0 ≤ c) (d : ℕ) :
    OddShape (poly a c d) ∧ (∀ j : ℤ, 2 * d + 1 < j → (poly a c d).coeff j = 0) := by
  induction d with
  | zero =>
    simp only [poly, show Icc 1 (0 : ℕ) = ∅ by decide, sum_empty, add_zero]
    refine ⟨⟨fun j => ?_, fun j => ?_, ?_, fun j hj => ?_⟩, fun j hj => ?_⟩ <;>
      simp only [pair, coeff_add, Finsupp.add_apply, coeff_single, Finsupp.single_apply,
        Finsupp.mem_support_iff, Nat.cast_zero] at * <;> grind
  | succ d ih =>
    rw [poly_succ]
    obtain ⟨⟨hs, hn, hf, ho⟩, hb⟩ := ih
    refine ⟨⟨fun j => ?_, fun j => ?_, ?_, fun j hj => ?_⟩, fun j hj => ?_⟩
    · simp only [pair, coeff_add, Finsupp.add_apply, coeff_single, Finsupp.single_apply, hs j]
      split_ifs <;> omega
    · have := hn j
      simp only [pair, coeff_add, Finsupp.add_apply, coeff_single, Finsupp.single_apply]
      split_ifs <;> omega
    · simp only [pair, coeff_add, Finsupp.add_apply, coeff_single, Finsupp.single_apply]
      split_ifs <;> omega
    · by_cases h : j ∈ (poly a c d).coeff.support
      · exact ho _ h
      simp only [Finsupp.mem_support_iff, pair, coeff_add, Finsupp.add_apply, coeff_single,
        Finsupp.single_apply, Finsupp.notMem_support_iff.mp h] at hj
      split_ifs at hj <;> omega
    · simp only [pair, coeff_add, Finsupp.add_apply, coeff_single, Finsupp.single_apply,
        hb j (by omega)]
      split_ifs <;> omega

theorem square_step {p : Laurent} (hp : Symmetric p) {j : ℤ} (hj : 0 < j)
    (h : p.coeff j = 0) (w : ℤ) :
    central ((p + pair j w) ^ 2) = central (p ^ 2) + 2 * w ^ 2 := by
  simp only [central, pair, sq, add_mul, mul_add, coeff_add, Finsupp.add_apply,
    coeff_mul_single_apply, coeff_single_mul_apply, zero_add, add_zero, neg_neg, hp j, h,
    coeff_single, Finsupp.single_apply]
  split_ifs <;> omega

theorem poly_square {a c : ℤ} (ha : 0 < a) (hc : 0 ≤ c) (d : ℕ) :
    central (poly a c d ^ 2) = 2 * (a ^ 2 + (d : ℤ) * c ^ 2) := by
  induction d with
  | zero =>
    simpa [poly, central, show Icc 1 (0 : ℕ) = ∅ by decide] using
      square_step (p := 0) (fun _ => by simp) (j := 1) (by decide) (by simp) a
  | succ d ih =>
    obtain ⟨hs, hb⟩ := poly_shape ha hc d
    rw [poly_succ, square_step hs.symm (by omega) (hb _ (by omega)), ih]
    push_cast
    ring

theorem central_zero_control (p : Laurent) : central (p ^ 0) = 1 := by
  simp only [central, pow_zero, one_def, coeff_single, Finsupp.single_eq_same]

/-! ## Integer traces and the common error bound -/

variable {x : ℝ} (D : QuadraticUnitData x)

theorem unit_pos : 0 < D.u := zero_lt_one.trans D.one_lt_u

theorem paired_trace (n : ℕ) :
    D.A * (D.u ^ n + D.u⁻¹ ^ n) * x =
      (D.trAx n : ℝ) + D.A * (x - D.xbar) * D.u⁻¹ ^ n := by
  rw [D.trAx_eq]
  ring

def tailWeight (p : Laurent) (k : ℕ) : ℝ :=
  ∑ j ∈ positiveSupport p, (p.coeff j : ℝ) * D.u⁻¹ ^ (k * j.toNat)

theorem trace_expansion {p : Laurent} (hp : Symmetric p) (k : ℕ) :
    ∃ M : ℤ, D.A * eval (D.u ^ k) (pow_ne_zero _ (unit_pos D).ne') p * x =
      M + D.A * central p * x + D.A * (x - D.xbar) * tailWeight D p k := by
  refine ⟨∑ j ∈ positiveSupport p, p.coeff j * D.trAx (k * j.toNat), ?_⟩
  rw [paired_expansion hp, mul_add, add_mul, add_comm _ (D.A * (central p : ℝ) * x),
    add_assoc, add_comm ((∑ j ∈ positiveSupport p, p.coeff j * D.trAx (k * j.toNat) : ℤ) : ℝ)]
  congr 1
  unfold tailWeight
  simp only [Int.cast_sum, Int.cast_mul, mul_sum, sum_mul, ← sum_add_distrib]
  refine sum_congr rfl fun j _ => ?_
  rw [← inv_pow, ← pow_mul, ← pow_mul]
  linear_combination (p.coeff j : ℝ) * paired_trace D (k * j.toNat)

theorem tail_bounds {p : Laurent} (hp : OddShape p) (k i : ℕ) (hi : 1 ≤ i) :
    0 < tailWeight D (p ^ i) k ∧
    tailWeight D (p ^ i) k ≤ eval 1 one_ne_zero p ^ i / D.u ^ k := by
  obtain ⟨hn, hf, _⟩ := hp.power i
  have hn' (j : ℤ) : 0 ≤ ((p ^ i).coeff j : ℝ) := by exact_mod_cast hn j
  constructor
  · refine sum_pos' (fun j _ => mul_nonneg (hn' _) (D.inv_pow_pos _).le)
      ⟨i, mem_filter.mpr ⟨Finsupp.mem_support_iff.mpr hf.ne', by omega⟩,
        mul_pos (by exact_mod_cast hf) (D.inv_pow_pos _)⟩
  · rw [← map_pow, expansion]
    simp only [one_zpow, mul_one, div_eq_mul_inv, ← inv_pow, sum_mul]
    refine le_trans (b := ∑ j ∈ positiveSupport (p ^ i),
      ((p ^ i).coeff j : ℝ) * D.u⁻¹ ^ k) (sum_le_sum fun j hj => ?_)
      (sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun j _ _ =>
        mul_nonneg (hn' _) (D.inv_pow_pos _).le)
    have hj' := (mem_filter.mp hj).2
    apply mul_le_mul_of_nonneg_left _ (hn' _)
    exact pow_le_pow_of_le_one (inv_nonneg.mpr (unit_pos D).le)
      (inv_le_one_of_one_le₀ D.one_lt_u.le) (Nat.le_mul_of_pos_right k (by omega))

theorem eval_one_ge {p : Laurent} (hp : OddShape p) : 1 ≤ eval 1 one_ne_zero p := by
  rw [expansion]
  simp only [one_zpow, mul_one]
  have hf := hp.first
  exact le_trans (show (1 : ℝ) ≤ p.coeff 1 by exact_mod_cast hf)
    (single_le_sum (f := fun j => (p.coeff j : ℝ))
      (fun j _ => by exact_mod_cast hp.nn j) (Finsupp.mem_support_iff.mpr hf.ne'))

def side : ℝ := if D.xbar < x then 1 else -1

theorem side_gap : x - D.xbar = side D * |x - D.xbar| := by
  unfold side
  split
  · rw [one_mul, abs_of_pos (by linarith)]
  · rw [abs_of_nonpos (by linarith)]; ring

/-- One choice of k pays for every power, including the final observation. -/
theorem observation {p : Laurent} (hp : OddShape p) (hne : D.xbar ≠ x)
    {k b N i : ℕ} (hb : (b : ℝ) = D.A * eval (D.u ^ k) (pow_ne_zero _ (unit_pos D).ne') p)
    (hi : 1 ≤ i) (hiN : i < N) :
    ∃ (M : ℤ) (r : ℝ), 0 < r ∧
      r ≤ |x - D.xbar| * (D.A * eval 1 one_ne_zero p) ^ (N - 1) / D.u ^ k ∧
      (b : ℝ) ^ i * x = M + (D.A : ℝ) ^ i * central (p ^ i) * x + side D * r := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show i ≠ 0 by omega)
  obtain ⟨M, hM⟩ := trace_expansion D (hp.symm.pow (n + 1)) k
  obtain ⟨hr, hle⟩ := tail_bounds D hp k (n + 1) hi
  have hA : (1 : ℝ) ≤ D.A := by exact_mod_cast D.one_le_A
  have hA' : (0 : ℝ) < D.A := by linarith
  have hd : 0 < |x - D.xbar| := abs_pos.mpr (sub_ne_zero.mpr hne.symm)
  refine ⟨(D.A : ℤ) ^ n * M, |x - D.xbar| * D.A ^ (n + 1) * tailWeight D (p ^ (n + 1)) k,
    by positivity, ?_, ?_⟩
  · refine (mul_le_mul_of_nonneg_left hle (by positivity :
      0 ≤ |x - D.xbar| * (D.A : ℝ) ^ (n + 1))).trans ?_
    rw [← mul_div_assoc, mul_assoc, ← mul_pow]
    have hu := unit_pos D
    gcongr
    · exact one_le_mul_of_one_le_of_one_le hA (eval_one_ge hp)
    · omega
  · rw [hb, mul_pow, Nat.succ_eq_add_one]
    rw [map_pow] at hM
    push_cast
    rw [side_gap D] at hM
    linear_combination (D.A : ℝ) ^ n * hM

/-! ## From the square and the odd powers to a strict discrepancy bound -/

def hits (N : ℕ) := insert 2 (oddIndices (N / 2))

theorem hits_card (N : ℕ) : (hits N).card = N / 2 + 1 := by
  have h : 2 ∉ oddIndices (N / 2) := by simp [mem_oddIndices_half]
  rw [hits, card_insert_of_notMem h, card_oddIndices]

theorem hits_spec {N i : ℕ} (hN : 3 ≤ N) (hi : i ∈ hits N) :
    1 ≤ i ∧ i < N ∧ (i = 2 ∨ ∃ m : ℕ, i = 2 * m + 1) := by
  rw [hits, mem_insert, mem_oddIndices_half] at hi
  exact ⟨by omega, by omega, by by_cases h : i = 2; exact Or.inl h; exact Or.inr ⟨i / 2, by omega⟩⟩

theorem initial_control (b N : ℕ) (x : ℝ) :
    shift b x 0 = Int.fract x ∧ 0 ∉ hits N := by
  simp [shift, hits, mem_oddIndices_half]

theorem strict_count {N b : ℕ} (hN : 3 ≤ N) {δ : ℝ} (hδ : δ ≤ 1)
    (h : ∀ i ∈ hits N, ∃ (M : ℤ) (r : ℝ), 0 < r ∧ r < δ ∧
      (b : ℝ) ^ i * x = M + side D * r) :
    ((N / 2 + 1 : ℕ) : ℝ) / N - δ < starDiscrepancy b x N := by
  choose! M r hr hlt he using h
  obtain ⟨j, hj, hmax⟩ := exists_max_image (hits N) r ⟨2, mem_insert_self _ _⟩
  obtain ⟨t, ht, ht'⟩ := exists_between (hlt j hj)
  have ht₀ := (hr j hj).trans ht
  have ht₁ := ht'.le.trans hδ
  have hsub : hits N ⊆ range N := fun _ hi => mem_range.mpr (hits_spec hN hi).2.1
  rw [← hits_card N]
  refine lt_of_lt_of_le (sub_lt_sub_left ht' _) ?_
  by_cases hs : D.xbar < x
  · apply starDiscrepancy_ge_of_right hsub ht₀.le ht₁
    intro i hi
    have hi' := (hmax i hi).trans_lt ht
    have e := he i hi
    rw [side, ite_eq_left hs, one_mul] at e
    rw [shift_eq_of_nonneg e (hr i hi).le (hi'.trans_le ht₁)]
    exact hi'
  · apply starDiscrepancy_ge_of_left hsub (by omega) ht₀.le ht₁
    intro i hi
    have hi' := (hmax i hi).trans_lt ht
    have e := he i hi
    rw [side, ite_eq_right hs, neg_one_mul] at e
    rw [shift_eq_of_neg e (neg_neg_of_pos (hr i hi)) (by linarith)]
    linarith

theorem cluster {p : Laurent} (hp : OddShape p) (hne : D.xbar ≠ x)
    {k b N : ℕ} (hN : 3 ≤ N) {ε : ℝ} (hε' : ε + ε ≤ 1)
    (hb : (b : ℝ) = D.A * eval (D.u ^ k) (pow_ne_zero _ (unit_pos D).ne') p)
    (hk : |x - D.xbar| * (D.A * eval 1 one_ne_zero p) ^ (N - 1) / D.u ^ k < ε)
    (hsq : ∃ (L : ℤ) (t : ℝ), 0 < t ∧ t < ε ∧
      (D.A : ℝ) ^ 2 * central (p ^ 2) * x = L + side D * t) :
    ((N / 2 + 1 : ℕ) : ℝ) / N - (ε + ε) < starDiscrepancy b x N := by
  apply strict_count D hN hε'
  intro i hi
  obtain ⟨hi₀, hiN, hcases⟩ := hits_spec hN hi
  obtain ⟨M, r, hr, hle, he⟩ := observation D hp hne hb hi₀ hiN
  have hr' := hle.trans_lt hk
  rcases hcases with rfl | ⟨m, rfl⟩
  · obtain ⟨L, t, ht, ht', hs⟩ := hsq
    refine ⟨M + L, t + r, add_pos ht hr, add_lt_add ht' hr', ?_⟩
    rw [he, hs, Int.cast_add]
    ring
  · refine ⟨M, r, hr, by linarith, ?_⟩
    rw [he, hp.odd_central]
    simp

/-- First positive trace index above the rounded error threshold. -/
def scale (C ε : ℝ) : ℕ :=
  traceIndex D.t₁ D.three_le_t₁ (⌈C / ε⌉₊ + 1)

theorem scale_spec (C : ℝ) {ε : ℝ} (hε : 0 < ε) :
    1 ≤ scale D C ε ∧ C / D.u ^ scale D C ε < ε := by
  obtain ⟨hk, hT⟩ := traceIndex_spec D.three_le_t₁ (⌈C / ε⌉₊ + 1)
  refine ⟨hk, ?_⟩
  have h : (⌈C / ε⌉₊ : ℝ) + 1 ≤ traceSeq D.t₁ (scale D C ε) := by exact_mod_cast hT
  have hh : C / ε < D.u ^ scale D C ε :=
    lt_of_le_of_lt (by linarith [Nat.le_ceil (C / ε)]) (D.trace_sub_one_lt hk)
  rw [div_lt_iff₀ (pow_pos (unit_pos D) _), mul_comm]
  exact (div_lt_iff₀ hε).mp hh

/-- The first even exponent reaching the trace threshold. -/
def halfScale (C ε : ℝ) := (scale D C ε + 1) / 2

theorem halfScale_spec {C ε : ℝ} (hC : 0 ≤ C) (hε : 0 < ε) :
    1 ≤ halfScale D C ε ∧ C / D.u ^ (2 * halfScale D C ε) < ε := by
  obtain ⟨hk, h⟩ := scale_spec D C hε
  unfold halfScale
  refine ⟨by omega, lt_of_le_of_lt ?_ h⟩
  have hu := unit_pos D
  gcongr
  · exact D.one_lt_u.le
  · omega

theorem half_lt_margin {N : ℕ} (hN : 3 ≤ N) :
    (1 : ℝ) / 2 < ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) := by
  have hn : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have h : (N : ℝ) ≤ 2 * ((N / 2 : ℕ) : ℝ) + 1 := by
    exact_mod_cast (show N ≤ 2 * (N / 2) + 1 by omega)
  push_cast
  field_simp
  linarith

/-! ## D0. Retain the Pell witnesses in the Phase 98 construction -/

/-- The integral Pell coordinates are needed again when forming the square. -/
structure PellData (d : ℤ) (t v : ℤ) : Prop where
  pos : 0 < d
  nonsquare : ¬ IsSquare d
  ht : 1 ≤ t
  hv : 1 ≤ v
  norm : t ^ 2 - d * v ^ 2 = 1
  unit : D.u = t + v * Real.sqrt d
  inv : D.u⁻¹ = t - v * Real.sqrt d

/-- Strengthening of Phase 98's existence proof, exposing its local Pell witnesses. -/
theorem exists_pell_data {A : ℕ} {B C : ℤ} (hA : 1 ≤ A) (hx : Irrational x)
    (h : (A : ℝ) * x ^ 2 + B * x + C = 0) :
    ∃ D : QuadraticUnitData x, D.A = A ∧ D.xbar = -B / A - x ∧ D.xbar ≠ x ∧
      ∃ t v : ℤ, PellData D (B ^ 2 - 4 * A * C) t v := by
  have hA' : (0 : ℝ) < A := by exact_mod_cast hA
  let d : ℤ := B ^ 2 - 4 * A * C
  have hd : (d : ℝ) = (2 * A * x + B) ^ 2 := by
    simp only [d]; push_cast
    linear_combination (-4 * (A : ℝ)) * h
  have hw : ∀ z : ℤ, 2 * (A : ℝ) * x + B ≠ z := by
    intro z hz
    refine hx ⟨((z - B : ℤ) : ℚ) / ((2 * A : ℕ) : ℚ), ?_⟩
    push_cast
    rw [div_eq_iff (by positivity)]
    linarith
  have hd₀ : 0 < d := by
    have : (0 : ℝ) < d := by
      rw [hd]
      exact lt_of_le_of_ne (sq_nonneg _) (pow_ne_zero 2 (by simpa using hw 0)).symm
    exact_mod_cast this
  have hsq : ¬ IsSquare d := by
    rintro ⟨z, hz⟩
    have hz' : (2 * (A : ℝ) * x + B) ^ 2 = (z : ℝ) ^ 2 := by
      rw [← hd, hz]; push_cast; ring
    rcases sq_eq_sq_iff_eq_or_eq_neg.mp hz' with h' | h'
    · exact hw z h'
    · exact hw (-z) (by push_cast; exact h')
  obtain ⟨a, b, hab, hb⟩ := Pell.exists_of_not_isSquare hd₀ hsq
  have hr : (Real.sqrt d) ^ 2 = d := Real.sq_sqrt (by exact_mod_cast hd₀.le)
  have hr₀ : 0 < Real.sqrt d := Real.sqrt_pos.mpr (by exact_mod_cast hd₀)
  have hab' : (|a| : ℤ) ^ 2 - d * |b| ^ 2 = 1 := by rw [sq_abs, sq_abs]; exact hab
  have hb₁ : 1 ≤ |b| := Int.one_le_abs hb
  have ha₁ : 2 ≤ |a| := by
    by_contra hc
    have : |a| ≤ 1 := by omega
    nlinarith [abs_nonneg a]
  have habR : ((|a| : ℤ) : ℝ) ^ 2 - d * ((|b| : ℤ) : ℝ) ^ 2 = 1 := by exact_mod_cast hab'
  have ha₂ : (2 : ℝ) ≤ ((|a| : ℤ) : ℝ) := by exact_mod_cast ha₁
  have hb₂ : (1 : ℝ) ≤ ((|b| : ℤ) : ℝ) := by exact_mod_cast hb₁
  let u : ℝ := ((|a| : ℤ) : ℝ) + ((|b| : ℤ) : ℝ) * Real.sqrt d
  have hu : 1 < u := by
    have : 0 < ((|b| : ℤ) : ℝ) * Real.sqrt d := by positivity
    simp only [u]; linarith
  have hui : u⁻¹ = ((|a| : ℤ) : ℝ) - ((|b| : ℤ) : ℝ) * Real.sqrt d := by
    refine inv_eq_of_mul_eq_one_right ?_
    simp only [u]
    linear_combination habR - ((|b| : ℤ) : ℝ) ^ 2 * hr
  have hbar : (A : ℝ) * (x + (-B / A - x)) = -B := by field_simp; ring
  have hdiff : (A : ℝ) * (x - (-B / A - x)) = 2 * A * x + B := by field_simp; ring
  have hne : -(B : ℝ) / A - x ≠ x := by
    intro he
    rw [he, sub_self, mul_zero] at hdiff
    exact hw 0 (by simpa using hdiff.symm)
  have build : ∀ s₁ : ℤ, (s₁ : ℝ) = (A : ℝ) * (x * u + (-B / A - x) * u⁻¹) →
      ∃ D : QuadraticUnitData x, D.A = A ∧ D.xbar = -B / A - x ∧ D.xbar ≠ x ∧
        ∃ t v : ℤ, PellData D d t v := fun s₁ hs₁ =>
    ⟨QuadraticUnitData.ofInitial A hA (-B / A - x) u hu (2 * |a|) (by omega)
      (by rw [hui]; push_cast; simp only [u]; push_cast; ring) (-B) s₁
      (by rw [hbar]; push_cast; ring) hs₁, rfl, rfl, hne, |a|, |b|,
      hd₀, hsq, by omega, hb₁, hab', rfl, hui⟩
  have hexp : (A : ℝ) * (x * u + (-B / A - x) * u⁻¹) =
      -B * ((|a| : ℤ) : ℝ) + ((|b| : ℤ) : ℝ) * ((2 * A * x + B) * Real.sqrt d) := by
    rw [hui]
    simp only [u]
    linear_combination ((|a| : ℤ) : ℝ) * hbar + ((|b| : ℤ) : ℝ) * Real.sqrt d * hdiff
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp (hd.symm.trans hr.symm) with h' | h'
  · refine build (-B * |a| + |b| * d) ?_
    rw [hexp, h']
    simp only [Int.cast_add, Int.cast_mul, Int.cast_neg]
    linear_combination (-((|b| : ℤ) : ℝ)) * hr
  · refine build (-B * |a| - |b| * d) ?_
    rw [hexp, h']
    simp only [Int.cast_sub, Int.cast_mul, Int.cast_neg]
    linear_combination ((|b| : ℤ) : ℝ) * hr

theorem pell_power {d t v : ℤ} (P : PellData D d t v) {m : ℕ} (hm : 1 ≤ m) :
    ∃ a c : ℤ, 1 ≤ a ∧ 1 ≤ c ∧ D.u ^ m = a + c * Real.sqrt d ∧
      D.u⁻¹ ^ m = a - c * Real.sqrt d := by
  have hr : Real.sqrt d ^ 2 = d := Real.sq_sqrt (by exact_mod_cast P.pos.le)
  induction m, hm using Nat.le_induction with
  | base => exact ⟨t, v, P.ht, P.hv, by rw [pow_one, P.unit], by rw [pow_one, P.inv]⟩
  | succ m _ ih =>
    obtain ⟨a, c, ha, hc, hu, hi⟩ := ih
    have ht := P.ht
    have hv := P.hv
    have hd := P.pos
    refine ⟨a * t + d * c * v, a * v + c * t, ?_, ?_, ?_, ?_⟩
    · exact le_add_of_le_of_nonneg (one_le_mul_of_one_le_of_one_le ha ht) (by positivity)
    · exact le_add_of_le_of_nonneg (one_le_mul_of_one_le_of_one_le ha hv) (by positivity)
    · rw [pow_succ, hu, P.unit]
      push_cast
      linear_combination (c : ℝ) * v * hr
    · rw [pow_succ, hi, P.inv]
      push_cast
      linear_combination (c : ℝ) * v * hr

theorem square_trace {d a c : ℤ} (hd : 0 < d) (ha : 1 ≤ a) (hc : 1 ≤ c)
    {m : ℕ} (hu : D.u ^ m = a + c * Real.sqrt d) (hi : D.u⁻¹ ^ m = a - c * Real.sqrt d) :
    central (poly a c d.toNat ^ 2) = traceSeq D.t₁ (2 * m) := by
  rw [poly_square (by omega) (by omega), Int.toNat_of_nonneg hd.le]
  apply Int.cast_injective (α := ℝ)
  rw [traceSeq_closed D.one_lt_u D.unit_trace, mul_comm 2 m, pow_mul, pow_mul, hu, hi]
  push_cast
  have hr : Real.sqrt d ^ 2 = d := Real.sq_sqrt (by exact_mod_cast hd.le)
  linear_combination -2 * (c : ℝ) ^ 2 * hr

def polyBase (a c : ℤ) (d k : ℕ) : ℕ :=
  D.A * (traceBase a.toNat D.t₁ k +
    ∑ h ∈ Icc 1 d, traceBase c.toNat D.t₁ (k * (2 * h + 1)))

theorem polyBase_ge {a : ℤ} (ha : 1 ≤ a) (c : ℤ) (d : ℕ) {k : ℕ} (hk : 1 ≤ k) :
    2 ≤ polyBase D a c d k := by
  have h : 2 ≤ traceBase a.toNat D.t₁ k :=
    two_le_traceBase (by omega) D.three_le_t₁ hk
  exact le_trans (le_add_right h) (Nat.le_mul_of_pos_left _ D.one_le_A)

theorem eval_pair (k n : ℕ) (w : ℤ) :
    eval (D.u ^ k) (pow_ne_zero _ (unit_pos D).ne') (pair n w) =
      w * (traceSeq D.t₁ (k * n) : ℝ) := by
  rw [pair, map_add, eval_single, eval_single, zpow_neg, zpow_natCast,
    traceSeq_closed D.one_lt_u D.unit_trace, pow_mul, inv_pow, pow_mul, mul_add]

theorem polyBase_cast {a c : ℤ} (ha : 1 ≤ a) (hc : 1 ≤ c) (d k : ℕ) :
    (polyBase D a c d k : ℝ) =
      D.A * eval (D.u ^ k) (pow_ne_zero _ (unit_pos D).ne') (poly a c d) := by
  simp only [polyBase, poly, Nat.cast_mul, Nat.cast_add, Nat.cast_sum,
    traceBase_cast _ D.three_le_t₁, map_add, map_sum]
  have hw {w : ℤ} (h : 1 ≤ w) : (w.toNat : ℝ) = w := by
    exact_mod_cast Int.toNat_of_nonneg (show 0 ≤ w by omega)
  rw [hw ha, show (1 : ℤ) = ((1 : ℕ) : ℤ) by rfl, eval_pair, mul_one]
  congr 2
  refine sum_congr rfl fun h _ => ?_
  rw [hw hc, show (2 : ℤ) * h + ↑(1 : ℕ) = ((2 * h + 1 : ℕ) : ℤ) by push_cast; rfl,
    eval_pair]

theorem middle_residual (hne : D.xbar ≠ x) {ε : ℝ} {m : ℕ}
    (hm : (D.A : ℝ) ^ 2 * |x - D.xbar| / D.u ^ (2 * m) < ε) :
    ∃ (L : ℤ) (t : ℝ), 0 < t ∧ t < ε ∧
      (D.A : ℝ) ^ 2 * traceSeq D.t₁ (2 * m) * x = L + side D * t := by
  have hA : 0 < (D.A : ℝ) := by exact_mod_cast D.one_le_A
  have hd : 0 < |x - D.xbar| := abs_pos.mpr (sub_ne_zero.mpr hne.symm)
  have hu := unit_pos D
  refine ⟨(D.A : ℤ) * D.trAx (2 * m), (D.A : ℝ) ^ 2 * |x - D.xbar| / D.u ^ (2 * m),
    by positivity, hm, ?_⟩
  · rw [traceSeq_closed D.one_lt_u D.unit_trace, div_eq_mul_inv, ← inv_pow]
    push_cast
    have he := paired_trace D (2 * m)
    rw [side_gap D] at he
    linear_combination (D.A : ℝ) * he

/-- The D0 generator. Both scales are selected by the integer trace recurrence. -/
theorem d0_generator {d t v : ℤ} (P : PellData D d t v) (hne : D.xbar ≠ x)
    {N : ℕ} (hN : 3 ≤ N) :
    let ε : ℝ := 1 / (8 * N)
    let m := halfScale D ((D.A : ℝ) ^ 2 * |x - D.xbar|) ε
    ∃ a c : ℤ, 1 ≤ a ∧ 1 ≤ c ∧ D.u ^ m = a + c * Real.sqrt d ∧
      let H := D.A * eval 1 one_ne_zero (poly a c d.toNat)
      let k := scale D (|x - D.xbar| * H ^ (N - 1)) ε
      let b := polyBase D a c d.toNat k
      2 ≤ b ∧ ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b x N := by
  intro ε m
  have hn : (3 : ℝ) ≤ N := by exact_mod_cast hN
  have hn' : (0 : ℝ) < N := by linarith
  have he : 0 < ε := by unfold ε; positivity
  have hm := halfScale_spec D (C := (D.A : ℝ) ^ 2 * |x - D.xbar|) (by positivity) he
  obtain ⟨a, c, ha, hc, hu, hi⟩ := pell_power D P hm.1
  refine ⟨a, c, ha, hc, hu, ?_⟩
  intro H k b
  have hk := scale_spec D (|x - D.xbar| * H ^ (N - 1)) he
  refine ⟨polyBase_ge D ha c d.toNat hk.1, ?_⟩
  have heq : 1 / (4 * (N : ℝ)) = ε + ε := by unfold ε; ring
  rw [heq]
  refine cluster D (poly_shape (a := a) (c := c) (by omega) (by omega) d.toNat).1
    hne hN ?_ (polyBase_cast D ha hc _ k) hk.2 ?_
  · rw [← heq, div_le_iff₀ (by positivity)]
    linarith
  · rw [square_trace D P.pos ha hc hu hi]
    exact middle_residual D hne hm.2

/-- Unconditional changing-base theorem for either root, including nonmonic inputs. -/
theorem quadratic_irrational_strict_half {A : ℕ} {B C : ℤ} (hA : 1 ≤ A)
    (hx : Irrational x) (h : (A : ℝ) * x ^ 2 + B * x + C = 0) :
    ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ 1 / 2 < starDiscrepancy b x N ∧
      1 / 2 < radixDiscrepancy b x N ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b x N := by
  obtain ⟨D, _, _, hne, t, v, P⟩ := exists_pell_data hA hx h
  intro N hN
  obtain ⟨a, c, _, _, _, hb, hs⟩ := d0_generator D P hne hN
  have hh := (half_lt_margin hN).trans hs
  exact ⟨_, hb, hh, hh.trans_le (starDiscrepancy_le_radixDiscrepancy _ _ _), hs⟩

/-! ## Specializations and controls -/

theorem sqrt_two_strict_half :
    ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ 1 / 2 < starDiscrepancy b (Real.sqrt 2) N ∧
      1 / 2 < radixDiscrepancy b (Real.sqrt 2) N ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b (Real.sqrt 2) N := by
  apply quadratic_irrational_strict_half (A := 1) (B := 0) (C := -2) le_rfl irrational_sqrt_two
  norm_num [Real.sq_sqrt]

theorem phi_strict_half :
    ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ 1 / 2 < starDiscrepancy b phi N ∧
      1 / 2 < radixDiscrepancy b phi N ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b phi N := by
  have hirr : Irrational (Real.sqrt 5) := irrational_sqrt_ofNat_iff.mpr (by
    rintro ⟨n, hn⟩
    by_cases h : n ≤ 2 <;> nlinarith)
  apply quadratic_irrational_strict_half (A := 1) (B := -1) (C := -1) le_rfl
  · simpa [phi] using (hirr.natCast_add 1).div_natCast (m := 2) (by decide)
  · rw [phi_sq_eq_unit, phi]
    push_cast
    ring

theorem neg_sqrt_two_control {N : ℕ} (hN : 3 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ 1 / 2 < starDiscrepancy b (-Real.sqrt 2) N ∧
      1 / 2 < radixDiscrepancy b (-Real.sqrt 2) N := by
  obtain ⟨b, hb, hs, hr, _⟩ := quadratic_irrational_strict_half (A := 1) (B := 0) (C := -2)
    le_rfl irrational_sqrt_two.neg (by norm_num [Real.sq_sqrt]) N hN
  exact ⟨b, hb, hs, hr⟩

theorem negative_side_control : side negSqrtTwoData = -1 := by
  have h : ¬ negSqrtTwoData.xbar < -Real.sqrt 2 := by
    change ¬ Real.sqrt 2 < -Real.sqrt 2
    linarith [Real.sqrt_nonneg 2]
  rw [side, ite_eq_right h]

theorem nonmonic_control {N : ℕ} (hN : 3 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ 1 / 2 < starDiscrepancy b (Real.sqrt 2 / 2) N ∧
      1 / 2 < radixDiscrepancy b (Real.sqrt 2 / 2) N := by
  have hx : Irrational (Real.sqrt 2 / 2) := by
    simpa using irrational_sqrt_two.div_natCast (m := 2) (by decide)
  obtain ⟨b, hb, hs, hr, _⟩ := quadratic_irrational_strict_half (A := 2) (B := 0) (C := -1)
    (by decide) hx (by norm_num [div_pow, Real.sq_sqrt]) N hN
  exact ⟨b, hb, hs, hr⟩

theorem short_horizon_control :
    hits 3 = {1, 2} ∧ ∃ b : ℕ, 2 ≤ b ∧ 7 / 12 < starDiscrepancy b (Real.sqrt 2) 3 := by
  obtain ⟨b, hb, _, _, hs⟩ := sqrt_two_strict_half 3 le_rfl
  refine ⟨?_, b, hb, ?_⟩
  · ext i
    rw [hits, mem_insert, mem_oddIndices_half, mem_insert, mem_singleton]
    omega
  · norm_num at hs ⊢
    linarith

/-! ## D2. Conditional steering bridge, independent of D0 -/

theorem steering_ne {q : ℕ}
    (h : 0 < Int.fract (2 * side D * (D.A : ℝ) ^ 2 * x * (q : ℝ) ^ 2)) :
    D.xbar ≠ x := by
  intro he
  have h₀ := D.trAx_eq 0
  rw [he, pow_zero, pow_zero] at h₀
  have hz : 2 * side D * (D.A : ℝ) ^ 2 * x * (q : ℝ) ^ 2 =
      ((-D.trAx 0 * D.A * (q : ℤ) ^ 2 : ℤ) : ℝ) := by
    rw [side, ite_eq_right (by rw [he]; exact lt_irrefl _)]
    push_cast
    rw [h₀]
    ring
  rw [hz, Int.fract_intCast] at h
  exact lt_irrefl _ h

/-- Given a steering multiplier, the two-term trace recovers the sharper D2 margin. -/
theorem conditional_steering {N q : ℕ} (hN : 3 ≤ N) (hq : 1 ≤ q)
    (h : 0 < Int.fract (2 * side D * (D.A : ℝ) ^ 2 * x * (q : ℝ) ^ 2) ∧
      Int.fract (2 * side D * (D.A : ℝ) ^ 2 * x * (q : ℝ) ^ 2) < 1 / (16 * (N : ℝ))) :
    ∃ k : ℕ, 1 ≤ k ∧ 2 ≤ D.A * q * (traceSeq D.t₁ k).toNat ∧
      ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (8 * N) <
        starDiscrepancy (D.A * q * (traceSeq D.t₁ k).toNat) x N := by
  let ε : ℝ := 1 / (16 * N)
  have hn : (3 : ℝ) ≤ N := by exact_mod_cast hN
  have hn' : (0 : ℝ) < N := by linarith
  have he : 0 < ε := by unfold ε; positivity
  let p := poly q 0 0
  have hp : OddShape p := (poly_shape (by omega) le_rfl _).1
  let C := |x - D.xbar| * (D.A * eval 1 one_ne_zero p) ^ (N - 1)
  let k := scale D C ε
  obtain ⟨hk, hbound⟩ := scale_spec D C he
  refine ⟨k, hk, two_le_traceBase (Nat.mul_pos D.one_le_A hq) D.three_le_t₁ hk, ?_⟩
  have heq : 1 / (8 * (N : ℝ)) = ε + ε := by unfold ε; ring
  rw [heq]
  refine cluster D hp (steering_ne D h.1) hN ?_ ?_ hbound ?_
  · rw [← heq, div_le_iff₀ (by positivity)]
    linarith
  · change (traceBase (D.A * q) D.t₁ k : ℝ) = _
    rw [traceBase_cast _ D.three_le_t₁]
    simp only [p, poly, show Icc 1 (0 : ℕ) = ∅ by decide, sum_empty, add_zero]
    rw [show (1 : ℤ) = ((1 : ℕ) : ℤ) by rfl, eval_pair, mul_one]
    push_cast
    ring
  · let y := 2 * side D * (D.A : ℝ) ^ 2 * x * (q : ℝ) ^ 2
    have hmid : (D.A : ℝ) ^ 2 * central (p ^ 2) * x = side D * y := by
      unfold p y
      rw [poly_square (by omega) (by decide)]
      push_cast
      unfold side
      split <;> ring
    rw [hmid]
    refine ⟨if D.xbar < x then ⌊y⌋ else -⌊y⌋, Int.fract y, h.1, h.2, ?_⟩
    unfold side
    split <;> push_cast <;> linarith [Int.floor_add_fract y]

end NormalityChecker.Phase99StrictHalf
