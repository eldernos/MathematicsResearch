module

public import NormalityChecker.Phase60AllRadixDiscrepancy
public import Mathlib.Probability.ProductMeasure
public import Mathlib.Probability.Distributions.Uniform
public import Mathlib.Algebra.AlgebraicCard

/-! # Sparse origins and the normalized radix discrepancy gap -/

@[expose] public section

open Filter Finset
open scoped Topology

namespace NormalityChecker.Phase61DiscrepancySharpness

open Phase18Synthetic Phase60AllRadixDiscrepancy
open MeasureTheory
open scoped ENNReal NNReal

/-- The eventual Diophantine lower bounds for ordinary irrationality exponent two. -/
def ordinaryIrrationalityExponentTwo (y : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε →
    ∀ᶠ q : ℕ in atTop, ∀ p : ℤ,
      (q : ℝ) ^ (-(2 + ε)) < |y - (p : ℝ) / (q : ℝ)|

private noncomputable def insertionCount (m : ℕ → ℕ) (N : ℕ) : ℝ :=
  ((range N).filter (fun j => m j < N)).card

private theorem window_le_log (N : ℕ) (hN : 2 ≤ N) :
    ((Nat.log 2 N + 1 : ℕ) : ℝ) ≤ (2 / Real.log 2) * Real.log (N : ℝ) := by
  have htwo : 0 < Real.log (2 : ℝ) := Real.log_pos (by norm_num)
  have hp : (2 : ℝ) ^ Nat.log 2 N ≤ (N : ℝ) := by
    exact_mod_cast Nat.pow_log_le_self 2 (by omega : N ≠ 0)
  have hl := Real.log_le_log (by positivity) hp
  rw [Real.log_pow] at hl
  have hn : Real.log (2 : ℝ) ≤ Real.log (N : ℝ) :=
    Real.log_le_log (by norm_num) (by exact_mod_cast hN)
  rw [Nat.cast_add, Nat.cast_one, div_mul_eq_mul_div, le_div_iff₀ htwo]
  linarith

private theorem log_window_le_self (N : ℕ) (hN : 0 < N) :
    Nat.log 2 N + 1 ≤ N := by
  have hpow (k : ℕ) : k + 1 ≤ 2 ^ k := by
    induction k with
    | zero => simp
    | succ k ih => rw [pow_succ]; omega
  exact (hpow _).trans (Nat.pow_log_le_self 2 hN.ne')

private theorem insertionCount_mono {m : ℕ → ℕ} : Monotone (insertionCount m) := by
  classical
  intro a c hac
  apply Nat.cast_le.mpr
  apply card_le_card
  intro j hj
  obtain ⟨hj, hm⟩ := mem_filter.mp hj
  exact mem_filter.mpr ⟨mem_range.mpr ((mem_range.mp hj).trans_le hac), hm.trans_le hac⟩

private theorem upper_budget {b : ℕ} (hb : 2 ≤ b) {m : ℕ → ℕ} (hm : StrictMono m)
    {N : ℕ} (hN : 2 ≤ N) :
    (N : ℝ) * (1 - radixDiscrepancy b (sparseValue b m (fun _ => 1)) N) ≤
      4 + (2 / Real.log 2) * Real.log (N : ℝ) * insertionCount m (2 * N) := by
  let w := Nat.log 2 N + 1
  let r : ℝ := (b : ℝ)⁻¹
  have hNr : 0 < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hbR : (2 : ℝ) ≤ (b : ℝ) := by exact_mod_cast hb
  have hbN : (N : ℝ) ≤ (b : ℝ) ^ w := by
    have h := Nat.lt_pow_succ_log_self (by decide : 1 < 2) N
    exact (show (N : ℝ) ≤ (2 : ℝ) ^ w by exact_mod_cast h.le).trans
      (pow_le_pow_left₀ (by norm_num) hbR _)
  have hrN : r ^ w * (N : ℝ) ≤ 1 := by
    rw [show r ^ w = ((b : ℝ) ^ w)⁻¹ by simp [r, inv_pow], inv_mul_eq_div]
    exact (div_le_one (by positivity)).mpr hbN
  have h := sparse_discrepancy_transfer hb hm (A := fun _ => 1) (B := 1)
    (ε := 2 * r ^ w) (fun _ => by simp) (by dsimp [r]; positivity)
    (w := w) (by simp [r]) 0 (show 0 < N by omega)
  rw [zero_add, SharpTranslation.radixDiscrepancy_zero,
    abs_of_nonpos (sub_nonpos.mpr (radixDiscrepancy_mem b _ N).2), neg_sub,
    Nat.cast_mul] at h
  have hc : insertionCount m (N + w) ≤ insertionCount m (2 * N) :=
    insertionCount_mono (by have := log_window_le_self N (by omega); dsimp [w]; omega)
  have hw : (w : ℝ) ≤ (2 / Real.log 2) * Real.log (N : ℝ) := window_le_log N hN
  have hprod := mul_le_mul hw hc (by dsimp [insertionCount]; positivity)
    (le_trans (Nat.cast_nonneg w) hw)
  change _ ≤ 2 * (2 * r ^ w) + (w : ℝ) * insertionCount m (N + w) / (N : ℝ) at h
  have hh := mul_le_mul_of_nonneg_right h hNr.le
  rw [add_mul, div_mul_cancel₀ _ hNr.ne'] at hh
  nlinarith only [hh, hprod, hrN]

private theorem sparseValue_binary_eq (m : ℕ → ℕ) :
    sparseValue 2 (fun j => 4 * m j) (fun _ => 1) = sparseValue 16 m (fun _ => 1) := by
  simp only [sparseValue, pow_mul]
  norm_num

private theorem upper_budget_two_radices {m : ℕ → ℕ} (hm : StrictMono m)
    {N b : ℕ} (hN : 2 ≤ N) (hb : b ∈ ({2, 16} : Finset ℕ)) :
    (N : ℝ) * (1 - radixDiscrepancy b (sparseValue 16 m (fun _ => 1)) N) ≤
      4 + (2 / Real.log 2) * Real.log (N : ℝ) * insertionCount m (2 * N) := by
  simp only [mem_insert, mem_singleton] at hb
  rcases hb with rfl | rfl
  · have hm' : StrictMono (fun j => 4 * m j) := fun j k hjk =>
      Nat.mul_lt_mul_of_pos_left (hm hjk) (by decide)
    have h := upper_budget (b := 2) (by decide) hm' hN
    rw [sparseValue_binary_eq] at h
    have hc : insertionCount (fun j => 4 * m j) (2 * N) ≤ insertionCount m (2 * N) := by
      classical
      apply Nat.cast_le.mpr
      apply card_le_card
      intro j hj
      obtain ⟨hj, hm⟩ := mem_filter.mp hj
      change 4 * m j < 2 * N at hm
      exact mem_filter.mpr ⟨hj, by omega⟩
    have hlog : 0 ≤ (2 / Real.log 2) * Real.log (N : ℝ) := by
      have := Real.log_pos (show (1 : ℝ) < N by exact_mod_cast (show 1 < N by omega))
      have := Real.log_pos (show (1 : ℝ) < 2 by norm_num)
      positivity
    exact h.trans (add_le_add_right (mul_le_mul_of_nonneg_left hc hlog) _)
  · exact upper_budget (by decide) hm hN

private theorem log_sq_div_rpow_half :
    Tendsto (fun n : ℕ => Real.log (n : ℝ) ^ 2 / (n : ℝ) ^ (1 / 2 : ℝ)) atTop (𝓝 0) := by
  have h := isLittleO_log_rpow_rpow_atTop (2 : ℝ) (show (0 : ℝ) < 1 / 2 by norm_num)
  have hh := h.tendsto_div_nhds_zero.comp (tendsto_natCast_atTop_atTop (R := ℝ))
  change Tendsto (fun n : ℕ => Real.log (n : ℝ) ^ (2 : ℝ) /
    (n : ℝ) ^ (1 / 2 : ℝ)) atTop (𝓝 0) at hh
  simpa only [show (2 : ℝ) = ((2 : ℕ) : ℝ) by norm_num, Real.rpow_natCast] using hh

private theorem gap_le_of_insertion_envelope {m : ℕ → ℕ} (hm : StrictMono m)
    {b : ℕ} (hb : b ∈ ({2, 16} : Finset ℕ)) {N : ℕ} (hN : 2 ≤ N)
    {C H : ℝ} (hcount : insertionCount m (2 * N) ≤ C * Real.log (N : ℝ) * H) :
    (N : ℝ) * (1 - radixDiscrepancy b (sparseValue 16 m (fun _ => 1)) N) ≤
      4 + ((2 / Real.log 2) * C) * (Real.log (N : ℝ)) ^ 2 * H := by
  have hw := window_le_log N hN
  have hl : 0 ≤ (2 / Real.log 2) * Real.log (N : ℝ) :=
    (Nat.cast_nonneg _).trans hw
  refine (upper_budget_two_radices hm hN hb).trans ?_
  have h := mul_le_mul_of_nonneg_left hcount hl
  linarith only [h]

private theorem upper_rates {m : ℕ → ℕ} (hm : StrictMono m)
    {G H : ℕ → ℝ} (hH : Tendsto H atTop atTop) {C : ℝ} (hC : 0 ≤ C)
    (hcount : ∀ᶠ N : ℕ in atTop,
      insertionCount m (2 * N) ≤ C * Real.log (N : ℝ) * H N)
    (hsize : ∀ᶠ N : ℕ in atTop, H N ≤ (N : ℝ) ^ (1 / 2 : ℝ) ∧ (H N) ^ 2 ≤ G N)
    {b : ℕ} (hb : b ∈ ({2, 16} : Finset ℕ)) :
    Tendsto (fun N : ℕ => radixDiscrepancy b (sparseValue 16 m (fun _ => 1)) N) atTop (𝓝 1) ∧
    Tendsto (fun N : ℕ => ((N : ℝ) *
      (1 - radixDiscrepancy b (sparseValue 16 m (fun _ => 1)) N) /
      (Real.log (N : ℝ)) ^ 2) / G N) atTop (𝓝 0) := by
  let D := radixDiscrepancy b (sparseValue 16 m (fun _ => 1))
  let A := (2 / Real.log 2) * C
  have hA : 0 ≤ A := mul_nonneg (div_nonneg (by norm_num)
    (Real.log_nonneg (by norm_num))) hC
  have hbound : ∀ᶠ N : ℕ in atTop,
      (N : ℝ) * (1 - D N) ≤ 4 + A * Real.log (N : ℝ) ^ 2 * H N := by
    filter_upwards [hcount, eventually_ge_atTop 2] with N hc hN
    exact gap_le_of_insertion_envelope hm hb hN hc
  have hD (N : ℕ) : 0 ≤ 1 - D N := sub_nonneg.mpr (radixDiscrepancy_mem b _ N).2
  have hnat := tendsto_natCast_atTop_atTop (R := ℝ)
  have hlog := Real.tendsto_log_atTop.comp hnat
  have hsmall : Tendsto (fun N : ℕ => 4 / (N : ℝ) +
      A * (Real.log (N : ℝ) ^ 2 / (N : ℝ) ^ (1 / 2 : ℝ))) atTop (𝓝 0) := by
    simpa [div_eq_mul_inv] using ((hnat.inv_tendsto_atTop.const_mul (4 : ℝ)).add
      (log_sq_div_rpow_half.const_mul A))
  constructor
  · have hzero : Tendsto (fun N => 1 - D N) atTop (𝓝 0) := by
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hsmall
        (Eventually.of_forall hD) ?_
      filter_upwards [hbound, hsize, eventually_ge_atTop 2] with N hh hs hN
      have hpos : 0 < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
      have hm := mul_le_mul_of_nonneg_left hs.1
        (mul_nonneg hA (sq_nonneg (Real.log (N : ℝ))))
      have h : 1 - D N ≤
          (4 + A * Real.log (N : ℝ) ^ 2 * (N : ℝ) ^ (1 / 2 : ℝ)) / N :=
        (le_div_iff₀ hpos).mpr (by linarith only [hh, hm])
      have hr : (N : ℝ) ^ (1 / 2 : ℝ) * (N : ℝ) ^ (1 / 2 : ℝ) = N := by
        rw [← Real.rpow_add hpos, show (1 / 2 : ℝ) + 1 / 2 = 1 by norm_num,
          Real.rpow_one]
      calc
        _ ≤ (4 + A * Real.log (N : ℝ) ^ 2 * (N : ℝ) ^ (1 / 2 : ℝ)) / N := h
        _ = _ := by
          generalize (N : ℝ) ^ (1 / 2 : ℝ) = r at hr ⊢
          have hz : r ≠ 0 := by
            intro h
            simp [h] at hr
            exact hpos.ne' hr.symm
          field_simp
          rw [← hr]
          ring
    simpa [D] using (tendsto_const_nhds (x := (1 : ℝ))).sub hzero
  · have hu : Tendsto (fun N => 4 / (H N) ^ 2 + A / H N) atTop (𝓝 0) := by
      have hinv := hH.inv_tendsto_atTop
      simpa [div_eq_mul_inv, inv_pow] using
        (((hinv.pow 2).const_mul (4 : ℝ)).add (hinv.const_mul A))
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hu ?_ ?_
    · filter_upwards [hH.eventually_ge_atTop 1, hsize] with N hHN hs
      have hG : 0 ≤ G N := (sq_nonneg _).trans hs.2
      exact div_nonneg (div_nonneg (mul_nonneg (Nat.cast_nonneg _) (hD N))
        (sq_nonneg _)) hG
    · filter_upwards [hbound, hsize, hH.eventually_ge_atTop 1,
        hlog.eventually_ge_atTop 1] with N hh hs hHN hl
      change 1 ≤ Real.log (N : ℝ) at hl
      have hP : 0 < H N := by linarith
      have hP2 : 0 < (H N) ^ 2 := by positivity
      have hG : 0 < G N := hP2.trans_le hs.2
      have hLpos : 0 < Real.log (N : ℝ) ^ 2 := by
        have : 0 < Real.log (N : ℝ) := by linarith
        positivity
      have hL : 1 ≤ Real.log (N : ℝ) ^ 2 := by nlinarith only [hl, sq_nonneg (Real.log (N : ℝ) - 1)]
      change ((N : ℝ) * (1 - D N) / Real.log (N : ℝ) ^ 2) / G N ≤ _
      have h1 : (N : ℝ) * (1 - D N) / Real.log (N : ℝ) ^ 2 ≤ 4 + A * H N := by
        apply (div_le_iff₀ hLpos).mpr
        have := mul_le_mul_of_nonneg_left hL (show (0 : ℝ) ≤ 4 by norm_num)
        linarith only [hh, this]
      calc
        _ ≤ (4 + A * H N) / G N := div_le_div_of_nonneg_right h1 hG.le
        _ ≤ (4 + A * H N) / (H N) ^ 2 :=
          div_le_div_of_nonneg_left (by positivity) hP2 hs.2
        _ = _ := by field_simp

/-- A sparse hexadecimal origin with smooth bounds and the stated insertion envelope
has the sharp discrepancy limits in both radices. -/
theorem sparseValue_discrepancy_sharpness {m : ℕ → ℕ} (hm : StrictMono m)
    {G H : ℕ → ℝ} (hH : Tendsto H atTop atTop) {C : ℝ} (hC : 0 ≤ C)
    (hcount : ∀ᶠ N : ℕ in atTop,
      (((range (2 * N)).filter (fun j => m j < 2 * N)).card : ℝ) ≤ C * Real.log (N : ℝ) * H N)
    (hsize : ∀ᶠ N : ℕ in atTop, H N ≤ (N : ℝ) ^ (1 / 2 : ℝ) ∧ (H N) ^ 2 ≤ G N)
    (hsmooth : SmoothBound (sparseValue 16 m (fun _ => 1))) :
    let y := sparseValue 16 m (fun _ => 1)
    ∀ b ∈ ({2, 16} : Finset ℕ),
      Tendsto (fun N : ℕ => radixDiscrepancy b y N) atTop (𝓝 1) ∧
      Tendsto (fun N : ℕ => (N : ℝ) * (1 - radixDiscrepancy b y N) / Real.log (N : ℝ) ^ 2)
        atTop atTop ∧
      Tendsto (fun N : ℕ => ((N : ℝ) * (1 - radixDiscrepancy b y N) / Real.log (N : ℝ) ^ 2)
        / G N) atTop (𝓝 0) := by
  classical
  intro y b hb
  have hbase : 2 ≤ b := by simp only [mem_insert, mem_singleton] at hb; omega
  obtain ⟨hdisc, hratio⟩ := upper_rates hm hH hC hcount hsize hb
  exact ⟨hdisc, tendsto_radix_gap_of_smoothBound hbase hsmooth, hratio⟩

/-! ## Dyadic cells for the sparse hexadecimal expansion -/

private noncomputable def depth (G : ℕ → ℝ) (j : ℕ) : ℕ :=
  min ((j - 1) / 2) (Nat.log 4 ⌊G (2 ^ (j / 2))⌋₊)

private theorem depth_le (G : ℕ → ℝ) (j : ℕ) : depth G j ≤ j :=
  (min_le_left _ _).trans (by omega)

private theorem depth_mono {G : ℕ → ℝ} (hG : Monotone G) : Monotone (depth G) := by
  intro i j hij
  apply min_le_min (by omega)
  exact Nat.log_mono_right (Nat.floor_mono (hG (Nat.pow_le_pow_right (by decide) (by omega))))

private theorem depth_tendsto {G : ℕ → ℝ} (hG : Tendsto G atTop atTop) :
    Tendsto (depth G) atTop atTop := by
  refine tendsto_atTop.mpr fun K => ?_
  have hj : Tendsto (fun j : ℕ => 2 ^ (j / 2) : ℕ → ℕ) atTop atTop := by
    refine tendsto_atTop.mpr fun L => ?_
    filter_upwards [eventually_ge_atTop (2 * L)] with j h
    exact (show L ≤ 2 ^ L from by
      induction L with
      | zero => simp
      | succ n ih =>
        rw [pow_succ]
        have hp : 0 < (2 : ℕ) ^ n := by positivity
        omega).trans (Nat.pow_le_pow_right (by decide) (by omega))
  filter_upwards [eventually_ge_atTop (2 * K + 1),
    (hG.comp hj).eventually_ge_atTop ((4 ^ K : ℕ) : ℝ)] with j h₁ h₂
  have h₂' : 4 ^ K ≤ ⌊G (2 ^ (j / 2))⌋₊ := Nat.le_floor h₂
  have hpos : 0 < ⌊G (2 ^ (j / 2))⌋₊ :=
    (show 0 < (4 : ℕ) ^ K by positivity).trans_le h₂'
  exact le_min (by omega) ((Nat.le_log_iff_pow_le (by decide)
    hpos.ne').mpr h₂')

private def Cell (k : ℕ → ℕ) := Σ j : ℕ, Fin (2 ^ k j)

private instance (k : ℕ → ℕ) : DecidableEq (Cell k) := by
  unfold Cell
  infer_instance

private instance (k : ℕ → ℕ) : Countable (Cell k) := by
  unfold Cell
  infer_instance

private def cellWidth {k : ℕ → ℕ} (c : Cell k) : ℕ := 2 ^ (c.1 - k c.1)

private def cellStart {k : ℕ → ℕ} (c : Cell k) : ℕ := 2 ^ c.1 + c.2.val * cellWidth c

private abbrev Choices (k : ℕ → ℕ) := (c : Cell k) → Fin (cellWidth c)

private theorem cellWidth_pos {k : ℕ → ℕ} (c : Cell k) : 0 < cellWidth c := by
  unfold cellWidth
  positivity

private def spike {k : ℕ → ℕ} (ω : Choices k) (c : Cell k) : ℕ :=
  cellStart c + (ω c).val

private theorem spike_mem_shell {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j)
    (ω : Choices k) (c : Cell k) :
    2 ^ c.1 ≤ spike ω c ∧ spike ω c < 2 ^ (c.1 + 1) := by
  have hpow : 2 ^ k c.1 * cellWidth c = 2 ^ c.1 := by
    rw [cellWidth, ← pow_add, Nat.add_sub_of_le (hk c.1)]
  have hm := Nat.mul_le_mul_right (cellWidth c) (Nat.succ_le_of_lt c.2.isLt)
  rw [Nat.succ_mul, hpow] at hm
  have hs := (ω c).isLt
  dsimp [spike, cellStart]
  rw [pow_succ]
  omega

private theorem spike_inj_cells {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j)
    {ω ξ : Choices k} {c d : Cell k} (h : spike ω c = spike ξ d) : c = d := by
  obtain ⟨hl, hu⟩ := spike_mem_shell hk ω c
  obtain ⟨hl', hu'⟩ := spike_mem_shell hk ξ d
  have hj := (Nat.log_eq_of_pow_le_of_lt_pow hl hu).symm.trans
    ((congrArg (Nat.log 2) h).trans (Nat.log_eq_of_pow_le_of_lt_pow hl' hu'))
  rcases c with ⟨j, i⟩
  rcases d with ⟨l, t⟩
  change j = l at hj
  subst l
  let w := (2 : ℕ) ^ (j - k j)
  have hw : 0 < w := by dsimp [w]; positivity
  have hω := (ω ⟨j, i⟩).isLt
  have hξ := (ξ ⟨j, t⟩).isLt
  change (ω ⟨j, i⟩).val < w at hω
  change (ξ ⟨j, t⟩).val < w at hξ
  change 2 ^ j + i.val * w + (ω ⟨j, i⟩).val =
    2 ^ j + t.val * w + (ξ ⟨j, t⟩).val at h
  suffices i.val = t.val by rw [Fin.ext this]
  rcases lt_trichotomy i.val t.val with hlt | heq | hgt
  · have hm := Nat.mul_le_mul_right w (Nat.succ_le_of_lt hlt)
    rw [Nat.succ_mul] at hm
    omega
  · exact heq
  · have hm := Nat.mul_le_mul_right w (Nat.succ_le_of_lt hgt)
    rw [Nat.succ_mul] at hm
    omega

private theorem spike_injective {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j) (ω : Choices k) :
    Function.Injective (spike ω) := fun _ _ h => spike_inj_cells hk h

open Classical in
private noncomputable def digit {k : ℕ → ℕ} (ω : Choices k) (p : ℕ) : ℝ :=
  if p ∈ Set.range (spike ω) then 1 else 0

private theorem digit_eq_one_iff {k : ℕ → ℕ}
    (ω : Choices k) (p : ℕ) : digit ω p = 1 ↔ p ∈ Set.range (spike ω) := by
  by_cases h : p ∈ Set.range (spike ω) <;> simp [digit, h]

private noncomputable def point {k : ℕ → ℕ} (ω : Choices k) : ℝ :=
  ∑' p : ℕ, digit ω p * (16⁻¹ : ℝ) ^ p

private theorem digit_bounds {k : ℕ → ℕ}
    (ω : Choices k) (p : ℕ) : 0 ≤ digit ω p ∧ digit ω p ≤ 1 := by
  unfold digit
  split <;> norm_num

private theorem summable_point {k : ℕ → ℕ} (ω : Choices k) :
    Summable (fun p : ℕ => digit ω p * (16⁻¹ : ℝ) ^ p) :=
  Summable.of_nonneg_of_le (fun p => mul_nonneg (digit_bounds ω p).1 (by positivity))
    (fun p => mul_le_of_le_one_left (by positivity) (digit_bounds ω p).2)
    (summable_geometric_of_lt_one (by norm_num) (by norm_num))

private def firstCell (k : ℕ → ℕ) (j : ℕ) : Cell k :=
  ⟨j, ⟨0, by positivity⟩⟩

private theorem infinite_spikes {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j) (ω : Choices k) :
    (Set.range (spike ω)).Infinite := by
  have hinj : Function.Injective (firstCell k) :=
    fun _ _ h => congrArg Sigma.fst h
  exact (Set.infinite_range_of_injective ((spike_injective hk ω).comp hinj)).mono
    (Set.range_comp_subset_range _ _)

private noncomputable def positions {k : ℕ → ℕ} (ω : Choices k) : ℕ → ℕ :=
  Nat.nth (· ∈ Set.range (spike ω))

private theorem positions_mono {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j) (ω : Choices k) :
    StrictMono (positions ω) := Nat.nth_strictMono (infinite_spikes hk ω)

private theorem point_eq_sparseValue {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j)
    (ω : Choices k) : point ω = sparseValue 16 (positions ω) (fun _ => 1) := by
  classical
  let S := Set.range (spike ω)
  have : Infinite S := (infinite_spikes hk ω).to_subtype
  let e := Nat.Subtype.orderIsoOfNat S
  unfold point
  have hi : (fun p : ℕ => digit ω p * (16⁻¹ : ℝ) ^ p) =
      S.indicator (fun p : ℕ => (16⁻¹ : ℝ) ^ p) := by
    funext p
    by_cases hp : p ∈ S <;> simp [S, digit, hp, Set.indicator_of_mem, Set.indicator_of_notMem] at *
  rw [hi, ← _root_.tsum_subtype, ← e.toEquiv.tsum_eq]
  congr with j
  have he : (e j : ℕ) = positions ω j :=
    (Nat.nth_apply_eq_orderIsoOfNat (infinite_spikes hk ω) j).symm
  simp [he, inv_pow]

private theorem count_through_shell {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j) (hkm : Monotone k)
    (ω : Choices k) {M : ℕ} (hM : 0 < M) :
    insertionCount (positions ω) M ≤ ((Nat.log 2 M + 1 : ℕ) : ℝ) *
      ((2 ^ k (Nat.log 2 M) : ℕ) : ℝ) := by
  classical
  let J := Nat.log 2 M
  have hmem (n : ℕ) : ∃ c, positions ω n = spike ω c := by
    obtain ⟨c, hc⟩ := Nat.nth_mem_of_infinite (infinite_spikes hk ω) n
    exact ⟨c, hc.symm⟩
  let c (n : ℕ) := (hmem n).choose
  have hc (n : ℕ) : positions ω n = spike ω (c n) := (hmem n).choose_spec
  have hcount : ((range M).filter (fun j => positions ω j < M)).card ≤
      (range (J + 1) ×ˢ range (2 ^ k J)).card := by
    refine card_le_card_of_injOn (fun n => ((c n).1, (c n).2.val)) ?_ ?_
    · intro n hn
      have hn' := (mem_filter.mp (mem_coe.mp hn)).2
      rw [hc] at hn'
      obtain ⟨hl, _⟩ := spike_mem_shell hk ω (c n)
      have hj : (c n).1 ≤ J :=
        (Nat.le_log_iff_pow_le (by decide) hM.ne').mpr (hl.trans hn'.le)
      exact mem_product.mpr ⟨mem_range.mpr (Nat.lt_succ_of_le hj),
        mem_range.mpr ((c n).2.isLt.trans_le (Nat.pow_le_pow_right (by decide) (hkm hj)))⟩
    · intro n _ t _ he
      apply (positions_mono hk ω).injective
      rw [hc, hc]
      congr 1
      change ((c n).1, (c n).2.val) = ((c t).1, (c t).2.val) at he
      generalize c n = a at he ⊢
      generalize c t = d at he ⊢
      rcases a with ⟨j, i⟩
      rcases d with ⟨l, u⟩
      have hj : j = l := congrArg Prod.fst he
      subst l
      exact congrArg (Sigma.mk j) (Fin.ext (congrArg Prod.snd he))
  simpa only [insertionCount, card_product, card_range, Nat.cast_mul] using
    (Nat.cast_le.mpr hcount : (((range M).filter (fun j => positions ω j < M)).card : ℝ) ≤
      ((range (J + 1) ×ˢ range (2 ^ k J)).card : ℝ))

private theorem depth_envelope {G : ℕ → ℝ} (hG : Monotone G)
    (hGT : Tendsto G atTop atTop) (ω : Choices (depth G)) :
    let H : ℕ → ℝ := fun N => ((2 ^ depth G (Nat.log 2 (2 * N)) : ℕ) : ℝ)
    Tendsto H atTop atTop ∧
    (∀ᶠ N : ℕ in atTop, insertionCount (positions ω) (2 * N) ≤
      (4 / Real.log 2) * Real.log (N : ℝ) * H N) ∧
    ∀ᶠ N : ℕ in atTop, H N ≤ (N : ℝ) ^ (1 / 2 : ℝ) ∧ (H N) ^ 2 ≤ G N := by
  intro H
  have ht : Tendsto (fun N : ℕ => Nat.log 2 (2 * N)) atTop atTop := by
    refine tendsto_atTop.mpr fun K => ?_
    filter_upwards [eventually_ge_atTop (2 ^ K : ℕ)] with N hN
    have hpos : 0 < (2 : ℕ) ^ K := by positivity
    exact (Nat.le_log_iff_pow_le (by decide) (by omega : 2 * N ≠ 0)).mpr (by omega)
  constructor
  · refine tendsto_atTop.mpr fun r => ?_
    obtain ⟨n, hn⟩ := exists_nat_ge r
    filter_upwards [(depth_tendsto hGT |>.comp ht).eventually_ge_atTop n] with N hN
    apply hn.trans
    apply Nat.cast_le.mpr
    have hpow (i : ℕ) : i ≤ (2 : ℕ) ^ i := by
      induction i with
      | zero => simp
      | succ i hi =>
        rw [pow_succ]
        have : 0 < (2 : ℕ) ^ i := by positivity
        omega
    exact (hpow n).trans (Nat.pow_le_pow_right (by decide) hN)
  constructor
  · filter_upwards [eventually_ge_atTop (2 : ℕ)] with N hN
    have h := count_through_shell (depth_le G) (depth_mono hG) ω
      (show 0 < 2 * N by omega)
    have hl := window_le_log (2 * N) (by omega)
    have hn := Real.log_le_log (by norm_num : (0 : ℝ) < 2)
      (show (2 : ℝ) ≤ N by exact_mod_cast hN)
    rw [Nat.cast_mul, Nat.cast_ofNat, Real.log_mul (by norm_num) (by positivity)] at hl
    refine h.trans (mul_le_mul_of_nonneg_right ?_ (by positivity))
    refine hl.trans ?_
    have hd : 0 ≤ 2 / Real.log 2 := by positivity
    calc
      _ ≤ (2 / Real.log 2) * (Real.log (N : ℝ) + Real.log (N : ℝ)) :=
        mul_le_mul_of_nonneg_left (add_le_add_left hn _) hd
      _ = _ := by ring
  · filter_upwards [eventually_ge_atTop (2 : ℕ),
      (depth_tendsto hGT |>.comp ht).eventually_ge_atTop 1] with N hN hGJ
    let J := Nat.log 2 (2 * N)
    have hj : 1 ≤ J := (Nat.le_log_iff_pow_le (by decide) (by omega)).mpr (by omega)
    have hk : 2 * depth G J ≤ J - 1 := by
      have h := min_le_left ((J - 1) / 2) (Nat.log 4 ⌊G (2 ^ (J / 2))⌋₊)
      change depth G J ≤ (J - 1) / 2 at h
      omega
    have hJ : 2 ^ (J - 1) ≤ N := by
      have h := Nat.pow_log_le_self 2 (by omega : 2 * N ≠ 0)
      change 2 ^ J ≤ 2 * N at h
      rw [show J = (J - 1) + 1 by omega, pow_succ] at h
      omega
    have hsq : (H N) ^ 2 ≤ N := by
      dsimp [H]
      rw [← Nat.cast_pow]
      apply Nat.cast_le.mpr
      rw [← pow_mul, Nat.mul_comm]
      exact (Nat.pow_le_pow_right (by decide) hk).trans hJ
    refine ⟨?_, ?_⟩
    · rw [← Real.sqrt_eq_rpow]
      exact Real.le_sqrt_of_sq_le hsq
    · have hin : (2 : ℕ) ^ (J / 2) ≤ N :=
        (Nat.pow_le_pow_right (by decide) (by omega : J / 2 ≤ J - 1)).trans hJ
      have hfloor : ⌊G ((2 : ℕ) ^ (J / 2))⌋₊ ≠ 0 := by
        intro hz
        change 1 ≤ min ((J - 1) / 2) (Nat.log 4 ⌊G (2 ^ (J / 2))⌋₊) at hGJ
        simp [hz] at hGJ
      have harg : 0 ≤ G ((2 : ℕ) ^ (J / 2)) := by
        by_contra! hn
        exact hfloor (Nat.floor_of_nonpos hn.le)
      dsimp [H]
      rw [← Nat.cast_pow, ← pow_mul, Nat.mul_comm, pow_mul]
      norm_num only [show (2 : ℕ) ^ 2 = 4 by decide]
      exact (show ((4 ^ depth G J : ℕ) : ℝ) ≤ G ((2 : ℕ) ^ (J / 2)) from
        (Nat.cast_le.mpr (Nat.pow_le_pow_right (by decide) (min_le_right _ _))).trans
          ((Nat.cast_le.mpr (Nat.pow_log_le_self 4 hfloor)).trans
            (Nat.floor_le harg))).trans (hG hin)

/-! ## Product probabilities and separation on a finite window -/

private noncomputable def coordinateLaw {k : ℕ → ℕ} (c : Cell k) :
    Measure (Fin (cellWidth c)) := Measure.uniformOfFinset univ

private instance {k : ℕ → ℕ} (c : Cell k) : IsProbabilityMeasure (coordinateLaw c) := by
  constructor
  rw [coordinateLaw, Measure.uniformOfFinset_apply]
  have hn : cellWidth c ≠ 0 := (cellWidth_pos c).ne'
  simp [hn, ENNReal.div_self]

private noncomputable def choiceLaw (k : ℕ → ℕ) : Measure (Choices k) :=
  Measure.infinitePi coordinateLaw

private instance (k : ℕ → ℕ) : IsProbabilityMeasure (choiceLaw k) := by
  unfold choiceLaw
  infer_instance

private theorem measurable_point (k : ℕ → ℕ) : Measurable (point (k := k)) := by
  classical
  have hd (p : ℕ) : Measurable (fun ω : Choices k => digit ω p) := by
    unfold digit
    apply Measurable.ite _ measurable_const measurable_const
    have he : {ω : Choices k | p ∈ Set.range (spike ω)} =
        ⋃ c : Cell k, {ω : Choices k | spike ω c = p} := by
      ext ω
      simp [Set.mem_range]
    rw [he]
    refine MeasurableSet.iUnion fun c => ?_
    exact measurableSet_eq.preimage ((Measurable.of_discrete :
      Measurable (fun f : Fin (cellWidth c) => cellStart c + f.val)).comp
      (measurable_pi_apply c))
  refine measurable_of_tendsto_metrizable
    (f := fun n ω => ∑ p ∈ range n, digit ω p * (16⁻¹ : ℝ) ^ p) ?_ ?_
  · intro n
    exact Finset.measurable_sum _ (fun p _ => (hd p).mul_const _)
  · exact tendsto_pi_nhds.mpr fun ω => (summable_point ω).hasSum.tendsto_sum_nat

private theorem point_difference_tail {k : ℕ → ℕ} (ω ξ : Choices k) (L : ℕ)
    (h : ∀ p < L, digit ω p = digit ξ p) :
    |point ω - point ξ| ≤ (16⁻¹ : ℝ) ^ L * (16 / 15) := by
  let r : ℝ := 16⁻¹
  let f (p : ℕ) := digit ω p * r ^ p - digit ξ p * r ^ p
  have hf : Summable f := (summable_point ω).sub (summable_point ξ)
  have hprefix : ∑ p ∈ range L, f p = 0 := by
    apply sum_eq_zero
    intro p hp
    simp [f, h p (mem_range.mp hp)]
  have he : point ω - point ξ = ∑' p, f (p + L) := by
    unfold point
    rw [← (summable_point ω).tsum_sub (summable_point ξ), ← hf.sum_add_tsum_nat_add L, hprefix,
      zero_add]
  rw [he, ← Real.norm_eq_abs]
  have hg : Summable (fun p : ℕ => r ^ L * r ^ p) :=
    (summable_geometric_of_lt_one (by norm_num [r]) (by norm_num [r])).mul_left _
  have hb (p : ℕ) : ‖f (p + L)‖ ≤ r ^ L * r ^ p := by
    rw [Real.norm_eq_abs, show f (p + L) =
      (digit ω (p + L) - digit ξ (p + L)) * r ^ (p + L) by dsimp [f]; ring,
      abs_mul, abs_of_nonneg (show 0 ≤ r ^ (p + L) by dsimp [r]; positivity),
      pow_add, mul_comm (r ^ L)]
    apply mul_le_of_le_one_left (by dsimp [r]; positivity)
    have ⟨hw₀, hw₁⟩ := digit_bounds ω (p + L)
    have ⟨hx₀, hx₁⟩ := digit_bounds ξ (p + L)
    exact abs_le.mpr ⟨by linarith, by linarith⟩
  have hn : Summable (fun p => ‖f (p + L)‖) :=
    Summable.of_nonneg_of_le (fun _ => norm_nonneg _) hb hg
  calc
    _ ≤ ∑' p, ‖f (p + L)‖ := norm_tsum_le_tsum_norm hn
    _ ≤ ∑' p : ℕ, r ^ L * r ^ p := hn.tsum_le_tsum hb hg
    _ = _ := by rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num [r])
          (by norm_num [r])]; norm_num [r]

private theorem point_difference_head {k : ℕ → ℕ} (ω ξ : Choices k) (L : ℕ)
    (h : ∀ p < L, digit ω p = digit ξ p) (hd : digit ω L ≠ digit ξ L) :
    (16⁻¹ : ℝ) ^ L / 2 ≤ |point ω - point ξ| := by
  let r : ℝ := 16⁻¹
  let f (p : ℕ) := digit ω p * r ^ p - digit ξ p * r ^ p
  have hf : Summable f := (summable_point ω).sub (summable_point ξ)
  have hprefix : ∑ p ∈ range L, f p = 0 := by
    apply sum_eq_zero
    intro p hp
    simp [f, h p (mem_range.mp hp)]
  have he : point ω - point ξ = f L + ∑' p, f (p + (L + 1)) := by
    unfold point
    rw [← (summable_point ω).tsum_sub (summable_point ξ), ← hf.sum_add_tsum_nat_add (L + 1),
      sum_range_succ, hprefix, zero_add]
  have habs : |f L| = r ^ L := by
    rw [show f L = (digit ω L - digit ξ L) * r ^ L by dsimp [f]; ring, abs_mul,
      abs_of_nonneg (show 0 ≤ r ^ L by dsimp [r]; positivity)]
    unfold digit at hd ⊢
    split_ifs at hd ⊢ <;> simp_all
  have htail : |∑' p, f (p + (L + 1))| ≤ r ^ L / 15 := by
    have hh (p : ℕ) : ‖f (p + (L + 1))‖ ≤ r ^ L * r * r ^ p := by
      rw [Real.norm_eq_abs, show f (p + (L + 1)) =
        (digit ω (p + (L + 1)) - digit ξ (p + (L + 1))) * r ^ (p + (L + 1))
          by dsimp [f]; ring, abs_mul,
        abs_of_nonneg (show 0 ≤ r ^ (p + (L + 1)) by dsimp [r]; positivity),
        pow_add, pow_succ, mul_comm (r ^ p)]
      apply mul_le_of_le_one_left (by dsimp [r]; positivity)
      have ⟨hw₀, hw₁⟩ := digit_bounds ω (p + (L + 1))
      have ⟨hx₀, hx₁⟩ := digit_bounds ξ (p + (L + 1))
      exact abs_le.mpr ⟨by linarith, by linarith⟩
    have hs : Summable (fun p : ℕ => r ^ L * r * r ^ p) :=
      (summable_geometric_of_lt_one (by norm_num [r]) (by norm_num [r])).mul_left _
    have hn : Summable (fun p => ‖f (p + (L + 1))‖) :=
      Summable.of_nonneg_of_le (fun _ => norm_nonneg _) hh hs
    rw [← Real.norm_eq_abs]
    calc
      _ ≤ ∑' p, ‖f (p + (L + 1))‖ := norm_tsum_le_tsum_norm hn
      _ ≤ ∑' p : ℕ, r ^ L * r * r ^ p := hn.tsum_le_tsum hh hs
      _ = _ := by rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num [r])
            (by norm_num [r])]; norm_num [r]; ring
  have ht := abs_sub_abs_le_abs_sub (f L) (-(∑' p, f (p + (L + 1))))
  rw [abs_neg, sub_neg_eq_add, habs, ← he] at ht
  change r ^ L / 2 ≤ _
  have hnonneg : 0 ≤ r ^ L := by dsimp [r]; positivity
  calc
    _ ≤ r ^ L - r ^ L / 15 := by
      generalize r ^ L = x at hnonneg ⊢
      linarith only [hnonneg]
    _ ≤ _ := sub_le_sub_left htail _
    _ ≤ _ := ht

private theorem digits_eq_of_exterior {k : ℕ → ℕ} {ω ξ : Choices k}
    {s : Finset (Cell k)} (hout : ∀ c ∉ s, ω c = ξ c) {p : ℕ}
    (hp : ∀ c ∈ s, spike ω c ≠ p ∧ spike ξ c ≠ p) :
    digit ω p = digit ξ p := by
  have he : p ∈ Set.range (spike ω) ↔ p ∈ Set.range (spike ξ) := by
    constructor
    · rintro ⟨c, hc⟩
      have hm : c ∉ s := fun hm => (hp c hm).1 hc
      exact ⟨c, by simpa [spike, hout c hm] using hc⟩
    · rintro ⟨c, hc⟩
      have hm : c ∉ s := fun hm => (hp c hm).2 hc
      exact ⟨c, by simpa [spike, hout c hm] using hc⟩
  by_cases hh : p ∈ Set.range (spike ξ)
  · simp [digit, hh, he.mpr hh]
  · simp [digit, hh, mt he.mp hh]

private theorem different_digit {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j)
    {ω ξ : Choices k} {c : Cell k} (hc : ω c ≠ ξ c) :
    digit ω (spike ω c) ≠ digit ξ (spike ω c) := by
  have h₁ : spike ω c ∈ Set.range (spike ω) := ⟨c, rfl⟩
  have h₂ : spike ω c ∉ Set.range (spike ξ) := by
    rintro ⟨d, hd⟩
    have hdc := spike_inj_cells hk hd
    subst d
    apply hc
    apply Fin.ext
    change cellStart c + (ξ c).val = cellStart c + (ω c).val at hd
    omega
  simp [digit, h₁, h₂]

private theorem point_injective {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j) :
    Function.Injective (point (k := k)) := by
  classical
  intro ω ξ he
  by_contra hn
  obtain ⟨c, hc⟩ : ∃ c, ω c ≠ ξ c := by simpa [funext_iff] using hn
  let P (p : ℕ) := digit ω p ≠ digit ξ p
  have hx : ∃ p, P p := ⟨spike ω c, different_digit hk hc⟩
  have h := point_difference_head ω ξ (Nat.find hx)
    (fun p hp => not_not.mp (Nat.find_min hx hp)) (Nat.find_spec hx)
  rw [he, sub_self, abs_zero] at h
  exact (not_le_of_gt (by positivity : 0 < (16⁻¹ : ℝ) ^ Nat.find hx / 2)) h

private theorem separated_window {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j) {ω ξ : Choices k}
    {s : Finset (Cell k)} {L U : ℕ}
    (hout : ∀ c ∉ s, ω c = ξ c)
    (hwin : ∀ c ∈ s, L ≤ cellStart c ∧ cellStart c + cellWidth c ≤ U + 1) :
    |point ω - point ξ| ≤ (16⁻¹ : ℝ) ^ L * (16 / 15) ∧
    (ω ≠ ξ → (16⁻¹ : ℝ) ^ U / 2 ≤ |point ω - point ξ|) := by
  classical
  refine ⟨point_difference_tail ω ξ L (fun p hp => ?_), ?_⟩
  · apply digits_eq_of_exterior hout
    intro c hc
    have hlo := (hwin c hc).1
    change cellStart c + (ω c).val ≠ p ∧ cellStart c + (ξ c).val ≠ p
    omega
  · intro hn
    obtain ⟨c, hc⟩ : ∃ c, ω c ≠ ξ c := by simpa [funext_iff] using hn
    have hcs : c ∈ s := by by_contra h; exact hc (hout c h)
    let P (p : ℕ) := digit ω p ≠ digit ξ p
    have hx : ∃ p, P p := ⟨spike ω c, different_digit hk hc⟩
    have hu := (hwin c hcs).2
    have hs := (ω c).isLt
    have hle : Nat.find hx ≤ U :=
      (Nat.find_min' hx (different_digit hk hc)).trans (by change cellStart c + _ ≤ U; omega)
    have hpow := pow_le_pow_of_le_one (show (0 : ℝ) ≤ 16⁻¹ by norm_num)
      (show (16⁻¹ : ℝ) ≤ 1 by norm_num) hle
    exact (div_le_div_of_nonneg_right hpow (by norm_num)).trans
      (point_difference_head ω ξ _ (fun p hp => not_not.mp (Nat.find_min hx hp))
        (Nat.find_spec hx))

private theorem map_prod_sumPi {ι κ : Type*} {X : ι ⊕ κ → Type*}
    [∀ i, MeasurableSpace (X i)] (μ : ∀ i, Measure (X i))
    [∀ i, IsProbabilityMeasure (μ i)] :
    ((Measure.infinitePi (fun i : ι => μ (.inl i))).prod
      (Measure.infinitePi (fun i : κ => μ (.inr i)))).map
      (MeasurableEquiv.sumPiEquivProdPi X).symm = Measure.infinitePi μ := by
  classical
  apply Measure.eq_infinitePi
  intro s t ht
  have he : (MeasurableEquiv.sumPiEquivProdPi X).symm ⁻¹' ((s : Set (ι ⊕ κ)).pi t) =
      ((s.toLeft : Set ι).pi (fun i => t (.inl i))) ×ˢ
        ((s.toRight : Set κ).pi (fun i => t (.inr i))) := by
    ext x
    simp only [Set.mem_preimage, Set.mem_pi, Set.mem_prod, Finset.mem_coe,
      Finset.mem_toLeft, Finset.mem_toRight]
    exact ⟨fun h => ⟨fun i hi => h (.inl i) hi, fun i hi => h (.inr i) hi⟩,
      fun ⟨hl, hr⟩ i hi => Sum.rec (fun j hj => hl j hj) (fun j hj => hr j hj) i hi⟩
  rw [Measure.map_apply (MeasurableEquiv.sumPiEquivProdPi X).symm.measurable
    (.pi s.countable_toSet fun i _ => ht i), he, Measure.prod_prod,
    Measure.infinitePi_pi _ (fun i _ => ht (.inl i)),
    Measure.infinitePi_pi _ (fun i _ => ht (.inr i)),
    prod_sum_eq_prod_toLeft_mul_prod_toRight]

private theorem measure_le_of_unique_section {k : ℕ → ℕ} (s : Finset (Cell k))
    {B : Set (Choices k)} (hm : MeasurableSet B)
    (hB : ∀ ω ∈ B, ∀ ξ ∈ B, (∀ c ∉ s, ω c = ξ c) → ω = ξ)
    (u : ℝ≥0∞) (hw : ∀ c ∈ s, (cellWidth c : ℝ≥0∞)⁻¹ ≤ u) :
    choiceLaw k B ≤ u ^ s.card := by
  classical
  let I := {c : Cell k // c ∉ s}
  let e : I ⊕ (↥s) ≃ Cell k :=
    (Equiv.sumComm I (↥s)).trans (Equiv.sumCompl (fun c : Cell k => c ∈ s))
  let X (i : I ⊕ (↥s)) := Fin (cellWidth (e i))
  let E := (MeasurableEquiv.sumPiEquivProdPi X).symm.trans
    (MeasurableEquiv.piCongrLeft (fun c : Cell k => Fin (cellWidth c)) e)
  let μ (i : I ⊕ (↥s)) : Measure (X i) := coordinateLaw (e i)
  have : ∀ i, IsProbabilityMeasure (μ i) := fun _ => inferInstanceAs (IsProbabilityMeasure (coordinateLaw _))
  let μ₁ := Measure.infinitePi (fun i : I => μ (.inl i))
  let μ₂ := Measure.infinitePi (fun i : ↥s => μ (.inr i))
  have hmap : (μ₁.prod μ₂).map E = choiceLaw k := by
    unfold E
    rw [MeasurableEquiv.coe_trans, ← Measure.map_map (by fun_prop) (by fun_prop)]
    change (((Measure.infinitePi (fun i : I => μ (.inl i))).prod
      (Measure.infinitePi (fun i : ↥s => μ (.inr i)))).map
      (MeasurableEquiv.sumPiEquivProdPi X).symm).map _ = _
    rw [map_prod_sumPi]
    exact Measure.infinitePi_map_piCongrLeft coordinateLaw e
  rw [← hmap, Measure.map_apply E.measurable hm, Measure.prod_apply (hm.preimage E.measurable)]
  calc
    _ ≤ ∫⁻ _x, u ^ s.card ∂μ₁ := by
      apply lintegral_mono
      intro a
      let T := Prod.mk a ⁻¹' (E ⁻¹' B)
      change μ₂ T ≤ _
      by_cases hT : T.Nonempty
      · obtain ⟨x, hx⟩ := hT
        have hsub : T ⊆ {x} := by
          intro y hy
          have hyx : E (a, y) = E (a, x) := by
            apply hB _ hy _ hx
            intro c hc
            have he : e (.inl (⟨c, hc⟩ : I)) = c := by
              exact Equiv.sumCompl_apply_inr ⟨c, hc⟩
            rw [← he]
            simp only [E, MeasurableEquiv.coe_trans, Function.comp_apply,
              MeasurableEquiv.coe_piCongrLeft, Equiv.piCongrLeft_apply_apply]
            rfl
          exact E.injective hyx |> congrArg Prod.snd
        refine (measure_mono hsub).trans ?_
        unfold μ₂
        rw [Measure.infinitePi_eq_pi, Measure.pi_singleton]
        change ∏ i : ↥s, μ (.inr i) {x i} ≤ u ^ s.card
        rw [← Fintype.card_coe, ← card_univ, ← prod_const]
        apply prod_le_prod fun i _ => ?_
        have he : e (.inr i) = i := Equiv.sumCompl_apply_inl i
        have hi : e (.inr i) ∈ s := by rw [he]; exact i.property
        simpa [μ, coordinateLaw] using hw (e (.inr i)) hi
      · simp [Set.not_nonempty_iff_eq_empty.mp hT]
    _ = _ := by simp [μ₁]

private theorem ae_transcendental_point {k : ℕ → ℕ}
    (hk : ∀ j, k j ≤ j / 2) :
    ∀ᵐ ω ∂choiceLaw k, Transcendental ℤ (point ω) := by
  classical
  have hle (j : ℕ) : k j ≤ j := (hk j).trans (Nat.div_le_self _ _)
  have hsingle (y : ℝ) : choiceLaw k (point ⁻¹' {y}) = 0 := by
    have hm : MeasurableSet (point (k := k) ⁻¹' {y}) :=
      (measurableSet_singleton y).preimage (measurable_point k)
    have hbound (n : ℕ) : choiceLaw k (point ⁻¹' {y}) ≤ ((n : ℝ≥0∞)⁻¹) := by
      let c := firstCell k (2 * n)
      have hw : n ≤ cellWidth c := by
        have hd : k (2 * n) ≤ n := by simpa using hk (2 * n)
        change n ≤ (2 : ℕ) ^ (2 * n - k (2 * n))
        have aux (i : ℕ) : i ≤ (2 : ℕ) ^ i := by
          induction i with
          | zero => simp
          | succ i hi =>
            rw [pow_succ]
            have : 0 < (2 : ℕ) ^ i := by positivity
            omega
        exact (aux n).trans (Nat.pow_le_pow_right (by decide) (by omega))
      have hw' : (n : ℝ≥0∞) ≤ (cellWidth c : ℝ≥0∞) := by exact_mod_cast hw
      simpa using measure_le_of_unique_section {c} hm
        (fun ω hω ξ hξ _ => point_injective hle (hω.trans hξ.symm)) (↑n)⁻¹
        (by simpa using ENNReal.inv_le_inv.mpr hw')
    apply bot_unique
    exact ge_of_tendsto' ENNReal.tendsto_inv_nat_nhds_zero hbound
  rw [ae_iff]
  change choiceLaw k {ω | ¬¬ IsAlgebraic ℤ (point ω)} = 0
  simp only [not_not]
  have hcount := Algebraic.countable ℤ ℝ
  let _ : Countable {y : ℝ // IsAlgebraic ℤ y} := hcount
  have he : {ω : Choices k | IsAlgebraic ℤ (point ω)} =
      ⋃ y : {y : ℝ // IsAlgebraic ℤ y}, point ⁻¹' {(y : ℝ)} := by
    ext ω
    simp only [Set.mem_ofPred_eq, Set.mem_iUnion, Set.mem_preimage, Set.mem_singleton_iff]
    exact ⟨fun h => ⟨⟨point ω, h⟩, rfl⟩, fun ⟨y, hy⟩ => hy.symm ▸ y.property⟩
  rw [he, measure_iUnion_null_iff]
  exact fun y => hsingle y

/-! ## Complete cells in approximation windows -/

private theorem cells_in_shell_interval {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j)
    {j a B M : ℕ} (ha : 2 ^ j ≤ a) (hB : B ≤ 2 ^ (j + 1))
    (hlen : a + (M + 1) * 2 ^ (j - k j) ≤ B) :
    ∃ s : Finset (Cell k), s.card = M ∧ ∀ c ∈ s,
      c.1 = j ∧ a ≤ cellStart c ∧ cellStart c + cellWidth c ≤ B := by
  let w := (2 : ℕ) ^ (j - k j)
  let i := (a - 2 ^ j) / w + 1
  have hw : 0 < w := by dsimp [w]; positivity
  have hp : 2 ^ k j * w = 2 ^ j := by
    dsimp [w]
    rw [← pow_add, Nat.add_sub_of_le (hk j)]
  have hle : 2 ^ j + i * w ≤ a + w := by
    have hh := Nat.div_mul_le_self (a - (2 : ℕ) ^ j) w
    dsimp [i]
    rw [Nat.succ_mul]
    omega
  have hge : a ≤ 2 ^ j + i * w := by
    have hh := (Nat.div_lt_iff_lt_mul hw).mp (show (a - 2 ^ j) / w < i by omega)
    omega
  have hend : 2 ^ j + (i + M) * w ≤ B := by
    change a + (M + 1) * w ≤ B at hlen
    rw [Nat.succ_mul] at hlen
    rw [Nat.add_mul]
    omega
  have hi : i + M ≤ 2 ^ k j := by
    have hh := hend.trans hB
    rw [pow_succ] at hh
    exact Nat.le_of_mul_le_mul_right (by omega : (i + M) * w ≤ 2 ^ k j * w) hw
  let f : Fin M ↪ Cell k :=
    ⟨fun l => ⟨j, ⟨i + l.val, lt_of_lt_of_le (Nat.add_lt_add_left l.isLt i) hi⟩⟩,
      fun l t he => by
        apply Fin.ext
        have hh := congrArg (fun c : Cell k => c.2.val) he
        change i + l.val = i + t.val at hh
        omega⟩
  refine ⟨univ.map f, by simp, ?_⟩
  intro c hc
  obtain ⟨l, _, rfl⟩ := mem_map.mp hc
  refine ⟨rfl, ?_, ?_⟩
  · change a ≤ 2 ^ j + (i + l.val) * w
    exact hge.trans (Nat.add_le_add_left (Nat.mul_le_mul_right _ (Nat.le_add_right _ _)) _)
  · change 2 ^ j + (i + l.val) * w + w ≤ B
    have hl : i + l.val + 1 ≤ i + M := by have := l.isLt; omega
    have hm := Nat.mul_le_mul_right w hl
    rw [Nat.succ_mul] at hm
    omega

private def windowStart (r n : ℕ) : ℕ := r * (n + 1) + 2

private def windowEnd (r m n : ℕ) : ℕ := windowStart r n + 2 * (n / (2 * m))

private theorem eventual_window_cells {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j / 2)
    (ht : Tendsto k atTop atTop) {r m : ℕ} (hr : r = 1 ∨ r = 2) (hm : 0 < m)
    (M : ℕ) : ∀ᶠ n : ℕ in atTop, ∃ (s : Finset (Cell k)) (W : ℕ),
      s.card = M ∧ n + 1 ≤ W ^ 3 ∧
      ∀ c ∈ s, windowStart r n ≤ cellStart c ∧
        cellStart c + cellWidth c ≤ windowEnd r m n + 1 ∧ cellWidth c = W := by
  let K := (M + 1) * (32 * m)
  have hk' (j : ℕ) : k j ≤ j := (hk j).trans (Nat.div_le_self _ _)
  obtain ⟨J, hJ⟩ := eventually_atTop.mp (ht.eventually_ge_atTop K)
  filter_upwards [eventually_ge_atTop (max (2 ^ J) (max 32 (4 * m)))] with n hn
  let L := windowStart r n
  let D := n / (2 * m)
  let j := Nat.log 2 L
  have hN : 32 ≤ n := by omega
  have hnL : n + 1 ≤ L := by rcases hr with rfl | rfl <;> dsimp [L, windowStart] <;> omega
  have hL : L ≤ 3 * n := by rcases hr with rfl | rfl <;> dsimp [L, windowStart] <;> omega
  have hjlo : 2 ^ j ≤ L := Nat.pow_log_le_self 2 (by omega)
  have hjhi : L < 2 ^ (j + 1) := Nat.lt_pow_succ_log_self (by decide) L
  have hjJ : J ≤ j := (Nat.le_log_iff_pow_le (by decide) (by omega)).mpr (by omega)
  have hD : 2 * D ≤ L := by
    have hh : 2 * D ≤ (2 * m) * D :=
      Nat.mul_le_mul_right D (by omega)
    have hd : (2 * m) * D ≤ n := by
      rw [Nat.mul_comm]
      exact Nat.div_mul_le_self n (2 * m)
    omega
  have hnD : n ≤ (4 * m) * D := by
    have hm' : 0 < 2 * m := by omega
    have hpos : 0 < D := Nat.div_pos (by omega) hm'
    have hlt := (Nat.div_lt_iff_lt_mul hm').mp (show n / (2 * m) < D + 1 by omega)
    have hstep : (D + 1) * (2 * m) ≤ (2 * D) * (2 * m) :=
      Nat.mul_le_mul_right _ (by omega)
    calc n ≤ _ := hlt.le.trans hstep
         _ = _ := by ring
  have hlen (l : ℕ) (hl : j ≤ l) (hl' : l ≤ j + 1) :
      (M + 1) * 2 ^ (l - k l) ≤ D := by
    have hK : K ≤ k l := hJ _ (hjJ.trans hl)
    have hw : 2 ^ (l - k l) * 2 ^ k l = 2 ^ l := by
      rw [← pow_add, Nat.sub_add_cancel (hk' l)]
    have hp : 2 ^ l ≤ 2 * L := by
      calc
        _ ≤ 2 ^ (j + 1) := Nat.pow_le_pow_right (by decide) hl'
        _ ≤ _ := by rw [pow_succ, Nat.mul_comm]; exact Nat.mul_le_mul_left 2 hjlo
    have h2 : K ≤ (2 : ℕ) ^ k l := hK.trans (show k l ≤ (2 : ℕ) ^ k l from by
      generalize k l = i
      induction i with
      | zero => simp
      | succ i hi =>
        rw [pow_succ]
        have : 0 < (2 : ℕ) ^ i := by positivity
        omega)
    apply Nat.le_of_mul_le_mul_right (c := 2 ^ k l) _ (by positivity)
    rw [Nat.mul_assoc, hw]
    calc
      _ ≤ (M + 1) * (2 * L) := Nat.mul_le_mul_left _ hp
      _ ≤ (M + 1) * (32 * m * D) := Nat.mul_le_mul_left _ (by
        have hmul := Nat.mul_le_mul_left 8 hnD
        have he : 8 * (4 * m * D) = 32 * m * D := by ring
        omega)
      _ = D * K := by dsimp [K]; ring
      _ ≤ _ := Nat.mul_le_mul_left _ h2
  have hwidth (l : ℕ) (hl : j ≤ l) :
      n + 1 ≤ ((2 : ℕ) ^ (l - k l)) ^ 3 := by
    let w := (2 : ℕ) ^ (l - k l)
    have hjhi' : L ≤ 2 * (2 : ℕ) ^ j := by rw [pow_succ, Nat.mul_comm] at hjhi; omega
    have hbig : n + 1 ≤ 2 * (2 : ℕ) ^ l :=
      (hnL.trans hjhi').trans (Nat.mul_le_mul_left 2 (Nat.pow_le_pow_right (by decide) hl))
    have hsq : 2 ^ l ≤ w ^ 2 := by
      dsimp [w]
      rw [← pow_mul]
      apply Nat.pow_le_pow_right (by decide)
      have := hk l
      omega
    have hw : 2 ≤ w := by
      by_contra! hh
      have h : w ^ 2 ≤ 1 := (Nat.pow_le_pow_left (show w ≤ 1 by omega) 2).trans_eq (by decide)
      omega
    exact (hbig.trans (Nat.mul_le_mul_left 2 hsq)).trans
      (show 2 * w ^ 2 ≤ w ^ 3 by
        rw [show w ^ 3 = w * w ^ 2 by ring]
        exact Nat.mul_le_mul_right _ hw)
  by_cases ha : L + D ≤ 2 ^ (j + 1)
  · obtain ⟨s, hs, hp⟩ := cells_in_shell_interval hk' hjlo ha
      (Nat.add_le_add_left (hlen j le_rfl (by omega)) L)
    refine ⟨s, 2 ^ (j - k j), hs, hwidth j le_rfl, fun c hc => ?_⟩
    obtain ⟨hjc, hstart, hend⟩ := hp c hc
    refine ⟨hstart, ?_, ?_⟩
    · change _ ≤ L + 2 * D + 1
      omega
    · simp [cellWidth, hjc]
  · have hb : L + 2 * D ≤ 2 ^ (j + 1 + 1) := by
      rw [pow_succ]
      omega
    obtain ⟨s, hs, hp⟩ := cells_in_shell_interval hk' (by omega : 2 ^ (j + 1) ≤ L + D) hb
      (show L + D + (M + 1) * 2 ^ (j + 1 - k (j + 1)) ≤ L + 2 * D by
        have := hlen (j + 1) (by omega) le_rfl
        omega)
    refine ⟨s, 2 ^ (j + 1 - k (j + 1)), hs, hwidth (j + 1) (by omega), fun c hc => ?_⟩
    obtain ⟨hjc, hstart, hend⟩ := hp c hc
    refine ⟨by omega, ?_, ?_⟩
    · change _ ≤ L + 2 * D + 1
      omega
    · simp [cellWidth, hjc]

private def denominatorShell (n q : ℕ) : Prop :=
  16 ^ n ≤ q ∧ q < 16 ^ (n + 1)

private noncomputable def rationalValue (p : ℤ) (q : ℕ) : ℝ := (p : ℝ) / (q : ℝ)

private noncomputable def windowRadius (r m n : ℕ) : ℝ :=
  (16⁻¹ : ℝ) ^ (windowEnd r m n + 1)

private theorem fraction_gap {a : ℤ} {d R : ℕ} (ha : a ≠ 0) (hd : 0 < d)
    (hdR : d ≤ 16 ^ R) : (16⁻¹ : ℝ) ^ R ≤ |(a : ℝ) / (d : ℝ)| := by
  have hi : (1 : ℤ) ≤ |a| := by have := abs_pos.mpr ha; omega
  have hA : (1 : ℝ) ≤ |(a : ℝ)| := by exact_mod_cast hi
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  have hR : (d : ℝ) ≤ (16 : ℝ) ^ R := by exact_mod_cast hdR
  rw [abs_div, abs_of_pos hd', inv_pow]
  calc
    _ ≤ (d : ℝ)⁻¹ := inv_anti₀ hd' hR
    _ = 1 / (d : ℝ) := by rw [one_div]
    _ ≤ _ := div_le_div_of_nonneg_right hA hd'.le

private theorem rational_shell_separation {r n q q' : ℕ} {p p' : ℤ}
    (hq : denominatorShell n q) (hq' : denominatorShell n q')
    (hr : (r = 1 ∧ q = q') ∨ r = 2) (h : rationalValue p q ≠ rationalValue p' q') :
    (16⁻¹ : ℝ) ^ (r * (n + 1)) ≤ |rationalValue p q - rationalValue p' q'| := by
  have hq₀ : 0 < q := (Nat.pow_pos (by decide : 0 < 16)).trans_le hq.1
  have hq₀' : 0 < q' := (Nat.pow_pos (by decide : 0 < 16)).trans_le hq'.1
  rcases hr with ⟨rfl, rfl⟩ | rfl
  · have ha : p - p' ≠ 0 := by
      intro ha
      apply h
      rw [sub_eq_zero.mp ha]
    simp only [rationalValue, one_mul, ← sub_div, ← Int.cast_sub]
    exact fraction_gap ha hq₀ hq.2.le
  · let a : ℤ := p * q' - p' * q
    have hrepr : rationalValue p q - rationalValue p' q' = (a : ℝ) / ((q * q' : ℕ) : ℝ) := by
      have hne : (q : ℝ) ≠ 0 := by positivity
      have hne' : (q' : ℝ) ≠ 0 := by positivity
      dsimp [rationalValue, a]
      push_cast
      field_simp
    rw [hrepr]
    have ha : a ≠ 0 := by
      intro ha
      apply h
      apply sub_eq_zero.mp
      simp [hrepr, ha]
    apply fraction_gap ha (Nat.mul_pos hq₀ hq₀')
    rw [Nat.mul_comm 2, pow_mul, pow_two]
    exact Nat.mul_le_mul hq.2.le hq'.2.le

private def badShell {k : ℕ → ℕ} (r m n : ℕ) (A : ℕ → Prop) : Set (Choices k) :=
  {ω | ∃ q : ℕ, denominatorShell n q ∧ A q ∧
    ∃ p : ℤ, |point ω - rationalValue p q| ≤ windowRadius r m n}

private theorem measurable_badShell {k : ℕ → ℕ} (r m n : ℕ) (A : ℕ → Prop) :
    MeasurableSet (badShell (k := k) r m n A) := by
  have he : badShell (k := k) r m n A =
      ⋃ (q : ℕ) (_ : denominatorShell n q ∧ A q) (p : ℤ),
        {ω : Choices k | |point ω - rationalValue p q| ≤ windowRadius r m n} := by
    ext ω
    simp [badShell, and_assoc]
  rw [he]
  refine MeasurableSet.iUnion fun q => MeasurableSet.iUnion fun _ =>
    MeasurableSet.iUnion fun p => ?_
  exact measurableSet_le (continuous_abs.measurable.comp
    ((measurable_point k).sub_const _)) measurable_const

private theorem badShell_unique_section {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j)
    {r m n : ℕ} {A : ℕ → Prop} {s : Finset (Cell k)}
    (hr : ∀ q q', A q → A q' → (r = 1 ∧ q = q') ∨ r = 2)
    (hw : ∀ c ∈ s, windowStart r n ≤ cellStart c ∧
      cellStart c + cellWidth c ≤ windowEnd r m n + 1)
    (ω : Choices k) (hω : ω ∈ badShell r m n A)
    (ξ : Choices k) (hξ : ξ ∈ badShell r m n A)
    (hout : ∀ c ∉ s, ω c = ξ c) : ω = ξ := by
  obtain ⟨q, hq, hqa, p, hp⟩ := hω
  obtain ⟨q', hq', hqa', p', hp'⟩ := hξ
  obtain ⟨hdiam, hsep⟩ := separated_window hk hout hw
  let v := rationalValue p q
  let v' := rationalValue p' q'
  let ρ := windowRadius r m n
  let R := r * (n + 1)
  let U := windowEnd r m n
  have hL : windowStart r n = R + 2 := rfl
  have hU : windowStart r n ≤ U := by simp [U, windowEnd]
  have hρ : ρ = (16⁻¹ : ℝ) ^ U / 16 := by simp [ρ, windowRadius, U, pow_succ, div_eq_mul_inv]
  have hpos (a : ℕ) : 0 < (16⁻¹ : ℝ) ^ a := by positivity
  have hmono : Antitone (fun a : ℕ => (16⁻¹ : ℝ) ^ a) :=
    fun _ _ h => pow_le_pow_of_le_one (by norm_num) (by norm_num) h
  have hρ' : ρ ≤ (16⁻¹ : ℝ) ^ (R + 2) / 16 :=
    hρ.le.trans (div_le_div_of_nonneg_right (hmono (hL ▸ hU)) (by norm_num))
  rw [hL] at hdiam
  have he : v = v' := by
    by_contra hne
    have hgap := rational_shell_separation hq hq' (hr _ _ hqa hqa') hne
    have ht : |v - v'| ≤ |point ω - v| + |point ω - point ξ| + |point ξ - v'| := by
      have h₁ := abs_sub_le v (point ξ) v'
      have h₂ := abs_sub_le v (point ω) (point ξ)
      rw [abs_sub_comm v (point ω)] at h₂
      linarith only [h₁, h₂]
    change |point ω - v| ≤ ρ at hp
    change |point ξ - v'| ≤ ρ at hp'
    change (16⁻¹ : ℝ) ^ R ≤ |v - v'| at hgap
    rw [pow_add] at hdiam hρ'
    norm_num only [inv_pow, Nat.reducePow, one_div] at hdiam hρ'
    linarith only [hdiam, hρ', hp, hp', hgap, ht, hpos R]
  by_contra hne
  have hl := hsep hne
  have hh := abs_sub_le (point ω) v (point ξ)
  rw [abs_sub_comm v (point ξ), he] at hh
  change |point ω - v| ≤ ρ at hp
  rw [he] at hp
  change |point ξ - v'| ≤ ρ at hp'
  change (16⁻¹ : ℝ) ^ U / 2 ≤ _ at hl
  linarith only [hρ, hh, hp, hp', hl, hpos U]

private theorem eventual_badShell_bound {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j / 2)
    (ht : Tendsto k atTop atTop) {r m : ℕ} (hr : r = 1 ∨ r = 2) (hm : 0 < m)
    (B : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ A : ℕ → Prop,
      (∀ q q', A q → A q' → (r = 1 ∧ q = q') ∨ r = 2) →
      choiceLaw k (badShell r m n A) ≤ (((n + 1 : ℕ) : ℝ≥0∞) ^ B)⁻¹ := by
  filter_upwards [eventual_window_cells hk ht hr hm (3 * B)] with n h nA hA
  obtain ⟨s, W, hs, hW, hwin⟩ := h
  refine (measure_le_of_unique_section s (measurable_badShell r m n nA)
    (badShell_unique_section (fun j => (hk j).trans (Nat.div_le_self _ _)) hA
      (fun c hc => ⟨(hwin c hc).1, (hwin c hc).2.1⟩)) (W : ℝ≥0∞)⁻¹
    (fun c hc => by rw [(hwin c hc).2.2])).trans ?_
  rw [hs, pow_mul, ← ENNReal.inv_pow, ← ENNReal.inv_pow]
  have hW' : ((n + 1 : ℕ) : ℝ≥0∞) ≤ (W : ℝ≥0∞) ^ 3 := by exact_mod_cast hW
  exact ENNReal.inv_le_inv.mpr (pow_le_pow_left' hW' B)

private noncomputable def smoothShell (S : Finset ℕ) (n : ℕ) : Finset ℕ :=
  (Ico (16 ^ n) (16 ^ (n + 1))).filter (fun q => q.primeFactors ⊆ S)

private theorem mem_smoothShell {S : Finset ℕ} {n q : ℕ} :
    q ∈ smoothShell S n ↔ denominatorShell n q ∧ q.primeFactors ⊆ S := by
  simp [smoothShell, denominatorShell]

private theorem smoothShell_card (S : Finset ℕ) (n : ℕ) :
    (smoothShell S n).card ≤ (4 * (n + 1)) ^ S.card := by
  classical
  have hpos (q : ↥(smoothShell S n)) : q.val ≠ 0 :=
    ((Nat.pow_pos (by decide : 0 < 16)).trans_le (mem_smoothShell.mp q.property).1.1).ne'
  let f (q : ↥(smoothShell S n)) (p : ↥S) : Fin (4 * (n + 1)) :=
    ⟨q.val.factorization p.val, by
      by_cases hp : Nat.Prime p.val
      · have h₁ : 2 ^ q.val.factorization p.val ≤ q.val :=
          (Nat.pow_le_pow_left hp.two_le _).trans (Nat.le_of_dvd (Nat.pos_of_ne_zero (hpos q))
            ((hp.pow_dvd_iff_le_factorization (hpos q)).mpr le_rfl))
        have h₂ := (mem_smoothShell.mp q.property).1.2
        have he : (16 : ℕ) ^ (n + 1) = 2 ^ (4 * (n + 1)) := by rw [pow_mul]; rfl
        rw [he] at h₂
        exact (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp (h₁.trans_lt h₂)
      · rw [Nat.factorization_eq_zero_of_not_prime _ hp]
        omega⟩
  have hinj : Function.Injective f := by
    intro a b hab
    apply Subtype.ext
    have hf : a.val.factorization = b.val.factorization := by
      ext p
      by_cases hp : p ∈ S
      · exact congrArg Fin.val (congrFun hab ⟨p, hp⟩)
      · have ha := (mem_smoothShell.mp a.property).2
        have hb := (mem_smoothShell.mp b.property).2
        exact (Finsupp.notMem_support_iff.mp (fun h => hp (ha h))).trans
          (Finsupp.notMem_support_iff.mp (fun h => hp (hb h))).symm
    rw [← Nat.prod_factorization_pow_eq_self (hpos a), hf,
      Nat.prod_factorization_pow_eq_self (hpos b)]
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective f hinj

private theorem smooth_badShell_bound {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j / 2)
    (ht : Tendsto k atTop atTop) {m : ℕ} (hm : 0 < m) (S : Finset ℕ) :
    ∀ᶠ n : ℕ in atTop, choiceLaw k (badShell 1 m n (fun q => q.primeFactors ⊆ S))
      ≤ (4 : ℝ≥0∞) ^ S.card * (((n + 1 : ℕ) : ℝ≥0∞) ^ 2)⁻¹ := by
  filter_upwards [eventual_badShell_bound hk ht (r := 1) (Or.inl rfl) hm (S.card + 2)]
    with n hn
  let F := smoothShell S n
  have he : badShell (k := k) 1 m n (fun q => q.primeFactors ⊆ S) =
      ⋃ q ∈ F, badShell 1 m n (· = q) := by
    ext ω
    constructor
    · rintro ⟨q, hq, hS, p, hp⟩
      exact Set.mem_iUnion₂.mpr ⟨q, mem_smoothShell.mpr ⟨hq, hS⟩, q, hq, rfl, p, hp⟩
    · intro h
      obtain ⟨q, hq, m', hm', rfl, p, hp⟩ := Set.mem_iUnion₂.mp h
      exact ⟨m', hm', (mem_smoothShell.mp hq).2, p, hp⟩
  let x : ℝ≥0∞ := ((n + 1 : ℕ) : ℝ≥0∞)
  have hx : x ≠ 0 := by simp [x]
  have hxt : x ≠ ⊤ := by simp [x]
  rw [he]
  calc
    _ ≤ ∑ q ∈ F, choiceLaw k (badShell 1 m n (· = q)) := measure_biUnion_finset_le _ _
    _ ≤ ∑ _q ∈ F, (x ^ (S.card + 2))⁻¹ :=
      sum_le_sum fun q _ => hn (· = q) fun _ _ h h' => Or.inl ⟨rfl, h.trans h'.symm⟩
    _ = (F.card : ℝ≥0∞) * (x ^ (S.card + 2))⁻¹ := by rw [sum_const, nsmul_eq_mul]
    _ ≤ (4 * x) ^ S.card * (x ^ (S.card + 2))⁻¹ := by
      gcongr
      have h : (F.card : ℝ≥0∞) ≤ ↑((4 * (n + 1)) ^ S.card : ℕ) :=
        Nat.cast_le.mpr (smoothShell_card S n)
      simpa [x, Nat.cast_pow, Nat.cast_mul] using h
    _ = _ := by
      rw [mul_pow, pow_add, ENNReal.mul_inv (Or.inl (pow_ne_zero _ hx)) (Or.inr (pow_ne_zero _ hx)),
        mul_assoc, ← mul_assoc (x ^ S.card),
        ENNReal.mul_inv_cancel (pow_ne_zero _ hx) (by finiteness), one_mul]

private theorem tsum_ne_top_of_square_bound {f : ℕ → ℝ≥0∞} (hf : ∀ n, f n ≠ ⊤) {C : ℝ≥0}
    (h : ∀ᶠ n : ℕ in atTop, f n ≤ (C : ℝ≥0∞) * (((n + 1 : ℕ) : ℝ≥0∞) ^ 2)⁻¹) :
    (∑' n, f n) ≠ ⊤ := by
  let F (n : ℕ) : ℝ≥0 := C * (((n + 1 : ℕ) : ℝ≥0) ^ 2)⁻¹
  have hF : Summable (fun n => (F n : ℝ)) := by
    have hs : Summable (fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 2) :=
      Real.summable_one_div_nat_pow.mpr (by decide)
    have hs' : Summable (fun n : ℕ => (1 : ℝ) / ((n + 1 : ℕ) : ℝ) ^ 2) :=
      (summable_nat_add_iff 1).mpr hs
    simpa [F, one_div] using hs'.mul_left (C : ℝ)
  obtain ⟨N, hN⟩ := eventually_atTop.mp h
  have hcast (n : ℕ) : (↑(f n).toNNReal : ℝ≥0∞) = f n := ENNReal.coe_toNNReal (hf n)
  have hbound (n : ℕ) (hn : N ≤ n) : ((f n).toNNReal : ℝ) ≤ (F n : ℝ) := by
    apply NNReal.coe_le_coe.mpr
    apply ENNReal.coe_le_coe.mp
    have hx : (((n + 1 : ℕ) : ℝ≥0) ^ 2) ≠ 0 := by simp
    rw [hcast, show (F n : ℝ≥0∞) = (C : ℝ≥0∞) * (((n + 1 : ℕ) : ℝ≥0∞) ^ 2)⁻¹ by
      simp only [F, ENNReal.coe_mul, ENNReal.coe_inv hx, ENNReal.coe_pow, ENNReal.coe_natCast]]
    exact hN n hn
  have ht : Summable (fun n : ℕ => ((f (n + N)).toNNReal : ℝ)) :=
    Summable.of_nonneg_of_le (fun _ => NNReal.coe_nonneg _) (fun n => hbound _ (by omega))
      ((summable_nat_add_iff N).mpr hF)
  have hs : Summable (fun n => ((f n).toNNReal : ℝ)) := (summable_nat_add_iff N).mp ht
  simpa only [hcast] using ENNReal.tsum_coe_ne_top_iff_summable_coe.mpr hs

private theorem ae_eventual_avoids {k : ℕ → ℕ} {B : ℕ → Set (Choices k)} {C : ℝ≥0}
    (h : ∀ᶠ n : ℕ in atTop, choiceLaw k (B n) ≤
      (C : ℝ≥0∞) * (((n + 1 : ℕ) : ℝ≥0∞) ^ 2)⁻¹) :
    ∀ᵐ ω ∂choiceLaw k, ∀ᶠ n : ℕ in atTop, ω ∉ B n :=
  ae_eventually_notMem (tsum_ne_top_of_square_bound (fun n => measure_ne_top _ (B n)) h)

private theorem ae_avoid_ordinary {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j / 2)
    (ht : Tendsto k atTop atTop) (m : ℕ) (hm : 0 < m) :
    ∀ᵐ ω ∂choiceLaw k, ∀ᶠ n : ℕ in atTop, ω ∉ badShell 2 m n (fun _ => True) := by
  apply ae_eventual_avoids (C := 1)
  filter_upwards [eventual_badShell_bound hk ht (Or.inr rfl) hm 2]
    with n hn
  simpa using hn (fun _ => True) (fun _ _ _ _ => Or.inr rfl)

private theorem ae_avoid_smooth {k : ℕ → ℕ} (hk : ∀ j, k j ≤ j / 2)
    (ht : Tendsto k atTop atTop) (m : ℕ) (hm : 0 < m) (S : Finset ℕ) :
    ∀ᵐ ω ∂choiceLaw k, ∀ᶠ n : ℕ in atTop, ω ∉ badShell 1 m n (fun q => q.primeFactors ⊆ S) := by
  apply ae_eventual_avoids (C := (4 : ℝ≥0) ^ S.card)
  simpa using smooth_badShell_bound hk ht hm S

private theorem radius_dominates {r m : ℕ} {ε : ℝ} (hε : 0 < ε) (hm : 0 < m)
    (hmε : 2 / ε ≤ (m : ℝ)) :
    ∀ᶠ n : ℕ in atTop, ∀ q, denominatorShell n q →
      (q : ℝ) ^ (-((r : ℝ) + ε)) ≤ windowRadius r m n := by
  have hm' : 0 < (m : ℝ) := by exact_mod_cast hm
  have hsmall : 1 / (m : ℝ) ≤ ε / 2 := by
    have h := (div_le_iff₀ hε).mp hmε
    apply (div_le_iff₀ hm').mpr
    linarith only [h]
  filter_upwards [(tendsto_natCast_atTop_atTop (R := ℝ)).eventually_ge_atTop
    (((r : ℝ) + 3) / (ε / 2))] with n hn q hq
  have h₁ : (r : ℝ) + 3 ≤ (n : ℝ) * (ε / 2) :=
    (div_le_iff₀ (half_pos hε)).mp hn
  have h₂ : 2 * ((n / (2 * m) : ℕ) : ℝ) ≤ (n : ℝ) / m := by
    apply (le_div_iff₀ hm').mpr
    have hh : ((n / (2 * m) : ℕ) : ℝ) * (2 * (m : ℝ)) ≤ n := by
      exact_mod_cast Nat.div_mul_le_self n (2 * m)
    linarith only [hh]
  have hexp : ((windowEnd r m n + 1 : ℕ) : ℝ) ≤ ((r : ℝ) + ε) * n := by
    unfold windowEnd windowStart
    push_cast
    have hh := mul_le_mul_of_nonneg_left hsmall (Nat.cast_nonneg n : 0 ≤ (n : ℝ))
    rw [mul_one_div] at hh
    linarith only [h₁, h₂, hh]
  have hq' : (16 : ℝ) ^ n ≤ q := by exact_mod_cast hq.1
  have hr : 0 ≤ (r : ℝ) + ε := by positivity
  calc
    _ ≤ ((16 : ℝ) ^ n) ^ (-((r : ℝ) + ε)) :=
      Real.rpow_le_rpow_of_nonpos (by positivity) hq' (neg_nonpos.mpr hr)
    _ = (16 : ℝ) ^ (-((r : ℝ) + ε) * n) := by rw [← Real.rpow_natCast_mul (by norm_num)]; congr 1; ring
    _ ≤ (16 : ℝ) ^ (-((windowEnd r m n + 1 : ℕ) : ℝ)) :=
      Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
    _ = _ := by rw [Real.rpow_neg (by norm_num), Real.rpow_natCast, windowRadius, inv_pow]

private theorem approximation_of_avoids {k : ℕ → ℕ} {ω : Choices k} (r : ℕ)
    (A : ℕ → Prop)
    (h : ∀ m : ℕ, 0 < m → ∀ᶠ n : ℕ in atTop, ω ∉ badShell r m n A)
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, A q → ∀ p : ℤ,
      (q : ℝ) ^ (-((r : ℝ) + ε)) < |point ω - rationalValue p q| := by
  obtain ⟨m, hm⟩ := exists_nat_gt (2 / ε)
  have hmpos : 0 < m := Nat.cast_pos.mp ((div_pos (by norm_num) hε).trans hm)
  have hlog : Tendsto (Nat.log 16) atTop atTop := by
    refine tendsto_atTop.mpr fun N => ?_
    filter_upwards [eventually_ge_atTop (16 ^ N : ℕ)] with q hq
    have hpos : 0 < (16 : ℕ) ^ N := by positivity
    exact (Nat.le_log_iff_pow_le (by decide) (hpos.trans_le hq).ne').mpr hq
  filter_upwards [hlog.eventually (h m hmpos),
    hlog.eventually (radius_dominates (r := r) hε hmpos hm.le),
    eventually_ge_atTop (1 : ℕ)] with q hbad hrad hq hA p
  have hs : denominatorShell (Nat.log 16 q) q :=
    ⟨Nat.pow_log_le_self 16 (by omega), Nat.lt_pow_succ_log_self (by decide) q⟩
  refine (hrad q hs).trans_lt (lt_of_not_ge fun hclose => ?_)
  exact hbad ⟨q, hs, hA, p, hclose⟩

/-- For any divergent nondecreasing positive rate, one transcendental sparse origin
has the smooth-denominator bounds, ordinary exponent two, and the three discrepancy
limits simultaneously in bases two and sixteen. -/
theorem exists_discrepancy_sharpness {G : ℕ → ℝ} (_hGpos : ∀ N, 0 < G N)
    (hGmono : Monotone G) (hG : Tendsto G atTop atTop) :
    ∃ y : ℝ, Transcendental ℤ y ∧ SmoothBound y ∧ ordinaryIrrationalityExponentTwo y ∧
      (∀ b ∈ ({2, 16} : Finset ℕ),
        Tendsto (fun N : ℕ => radixDiscrepancy b y N) atTop (𝓝 1) ∧
        Tendsto (fun N : ℕ => (N : ℝ) * (1 - radixDiscrepancy b y N) /
          Real.log (N : ℝ) ^ 2) atTop atTop ∧
        Tendsto (fun N : ℕ => ((N : ℝ) * (1 - radixDiscrepancy b y N) /
          Real.log (N : ℝ) ^ 2) / G N) atTop (𝓝 0)) := by
  let k := depth G
  have hk (j : ℕ) : k j ≤ j / 2 := (min_le_left _ _).trans (by omega)
  have ht : Tendsto k atTop atTop := depth_tendsto hG
  have ha : ∀ᵐ ω ∂choiceLaw k, ∀ m : ℕ, 0 < m →
      ∀ᶠ n : ℕ in atTop, ω ∉ badShell 2 m n (fun _ => True) := by
    apply ae_all_iff.mpr
    intro m
    by_cases hm : 0 < m
    · exact (ae_avoid_ordinary hk ht m hm).mono fun _ h _ => h
    · exact Eventually.of_forall fun _ h => (hm h).elim
  have hsm : ∀ᵐ ω ∂choiceLaw k, ∀ (S : Finset ℕ) (m : ℕ), 0 < m →
      ∀ᶠ n : ℕ in atTop, ω ∉ badShell 1 m n (fun q => q.primeFactors ⊆ S) := by
    apply ae_all_iff.mpr
    intro S
    apply ae_all_iff.mpr
    intro m
    by_cases hm : 0 < m
    · exact (ae_avoid_smooth hk ht m hm S).mono fun _ h _ => h
    · exact Eventually.of_forall fun _ h => (hm h).elim
  have hgood : ∀ᵐ ω ∂choiceLaw k,
      Transcendental ℤ (point ω) ∧ SmoothBound (point ω) ∧
        ordinaryIrrationalityExponentTwo (point ω) := by
    filter_upwards [ae_transcendental_point hk, ha, hsm] with ω htr ho hs
    refine ⟨htr, ?_, ?_⟩
    · intro S _ ε hε
      simpa [rationalValue] using approximation_of_avoids 1 _ (hs S) hε
    · intro ε hε
      simpa [rationalValue] using
        (approximation_of_avoids 2 _ ho hε).mono fun q h p => h trivial p
  obtain ⟨ω, htr, hs, ho⟩ := hgood.exists
  refine ⟨point ω, htr, hs, ho, ?_⟩
  obtain ⟨hH, hcount, hsize⟩ := depth_envelope hGmono hG ω
  rw [point_eq_sparseValue (depth_le G) ω] at hs ⊢
  exact sparseValue_discrepancy_sharpness (positions_mono (depth_le G) ω)
    hH (by positivity) hcount hsize hs

end NormalityChecker.Phase61DiscrepancySharpness
