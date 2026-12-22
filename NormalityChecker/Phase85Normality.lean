module

public import NormalityChecker.Phase84ConcreteMean

@[expose] public section

set_option autoImplicit false

open MeasureTheory ProbabilityTheory Filter Topology Finset

namespace NormalityChecker.Phase85Normality
open Phase84ConcreteMean

/-! Keep the physical blocks, both cuts and the filtration. Only the window in
the deterministic cancellation estimate shrinks, to two block widths. -/

def innerK (r : ℕ) := 2 * wc r

theorem innerK_le {r : ℕ} (hr : 12 ≤ r) : innerK r ≤ Kc r := by
  unfold innerK
  have := three_wc_le hr
  omega

/-- The designated full block: the one with least first index inside the window. -/
def inner_jb (r s : ℕ) : ℕ := (kap r s + wc r - innerK r) / wc r

/-- The window-index interval `[a, a + w)` occupied by the designated block. -/
def inner_aF (r s : ℕ) : ℕ := kap r s + 1 - (wc r * inner_jb r s + wc r)

/-- The right end `a + w` of the window-index interval of the designated block. -/
def inner_bF (r s : ℕ) : ℕ := inner_aF r s + wc r

theorem inner_safe_facts {r s : ℕ} (hr : 12 ≤ r) (hs1 : 3 ^ r + r + 2 * innerK r + 1 ≤ s)
    (hs2 : s < 3 ^ (r + 1)) :
    Bc r s = 2 * kap r s + 3 ^ r + 1 ∧ innerK r ≤ kap r s ∧ kap r s + 1 ≤ 3 ^ r ∧
      3 ^ r + 2 * innerK r ≤ Bc r s := by
  have h2 := odd_pow3 r
  have h3 := pow3_succ r
  unfold kap Bc
  omega

theorem inner_jb_facts {r s : ℕ} (hr : 12 ≤ r) (hs1 : 3 ^ r + r + 2 * innerK r + 1 ≤ s)
    (hs2 : s < 3 ^ (r + 1)) :
    kap r s + 1 ≤ wc r * inner_jb r s + innerK r ∧ wc r * inner_jb r s + innerK r ≤ kap r s + wc r ∧
      wc r * inner_jb r s + wc r ≤ kap r s + 1 := by
  obtain ⟨-, hK, -, -⟩ := inner_safe_facts hr hs1 hs2
  have hw := wc_pos r
  have h3 : 2 * wc r ≤ innerK r := le_rfl
  have h1 := Nat.div_add_mod (kap r s + wc r - innerK r) (wc r)
  have h2 := Nat.mod_lt (kap r s + wc r - innerK r) hw
  unfold inner_jb
  omega

theorem inner_aF_facts {r s : ℕ} (hr : 12 ≤ r) (hs1 : 3 ^ r + r + 2 * innerK r + 1 ≤ s)
    (hs2 : s < 3 ^ (r + 1)) :
    inner_aF r s + wc r = kap r s + 1 - wc r * inner_jb r s ∧ inner_bF r s ≤ innerK r ∧
      inner_aF r s + wc r * inner_jb r s + wc r = kap r s + 1 := by
  obtain ⟨h1, h2, h3⟩ := inner_jb_facts hr hs1 hs2
  have hw := wc_pos r
  unfold inner_bF inner_aF
  omega

theorem inner_Jb_mem {r s : ℕ} (hr : 12 ≤ r) (hs1 : 3 ^ r + r + 2 * innerK r + 1 ≤ s)
    (hs2 : s < 3 ^ (r + 1)) : (r, inner_jb r s) ∈ blocksUpTo (uc r s) := by
  obtain ⟨hB, hK, hκ, hBN⟩ := inner_safe_facts hr hs1 hs2
  obtain ⟨h1, h2, h3⟩ := inner_jb_facts hr hs1 hs2
  have hw := wc_pos r
  have hwK := innerK_le hr
  have hrN : r < 3 ^ r := Nat.lt_pow_self (by norm_num)
  have hq : inner_jb r s < qc r := by
    unfold qc
    have : (inner_jb r s + 1) * wc r ≤ 3 ^ r := by
      have e : (inner_jb r s + 1) * wc r = wc r * inner_jb r s + wc r := by ring
      omega
    exact (Nat.le_div_iff_mul_le hw).mpr this
  have hqN : qc r ≤ 3 ^ r := Nat.div_le_self _ _
  simp only [blocksUpTo, Finset.mem_filter, Finset.mem_product, Finset.mem_range]
  unfold uc firstIdx
  simp only
  omega

theorem inner_Jb_unrevealed {r s : ℕ} (hr : 12 ≤ r) (hs1 : 3 ^ r + r + 2 * innerK r + 1 ≤ s)
    (hs2 : s < 3 ^ (r + 1)) : ¬ firstIdx (r, inner_jb r s) ≤ lc r s := by
  obtain ⟨hB, hK, hκ, hBN⟩ := inner_safe_facts hr hs1 hs2
  obtain ⟨h1, h2, h3⟩ := inner_jb_facts hr hs1 hs2
  have := innerK_le hr
  unfold firstIdx lc
  simp only
  omega

theorem inner_Jb_slots {r s : ℕ} (hr : 12 ≤ r) (hs1 : 3 ^ r + r + 2 * innerK r + 1 ≤ s)
    (hs2 : s < 3 ^ (r + 1)) {t : ℕ} (ht : t < wc r) : slotIdx (r, inner_jb r s) t ≤ uc r s := by
  obtain ⟨hB, hK, hκ, hBN⟩ := inner_safe_facts hr hs1 hs2
  obtain ⟨h1, h2, h3⟩ := inner_jb_facts hr hs1 hs2
  have := innerK_le hr
  unfold slotIdx uc
  simp only
  omega

theorem inner_slotValue_eq {r s : ℕ} (hr : 12 ≤ r) (hs1 : 3 ^ r + r + 2 * innerK r + 1 ≤ s)
    (hs2 : s < 3 ^ (r + 1)) {t : ℕ} (ht : t < wc r) :
    Phase83ShellAssembly.slotValue r ((1 : ℝ) * s) (inner_aF r s + (wc r - 1 - t)) =
      ((slotIdx (r, inner_jb r s) t : ℕ) : ℝ) := by
  obtain ⟨hB, hK, hκ, hBN⟩ := inner_safe_facts hr hs1 hs2
  obtain ⟨h1, h2, h3⟩ := inner_aF_facts hr hs1 hs2
  have hrs : r ≤ s := by
    have : r < 3 ^ r := Nat.lt_pow_self (by norm_num)
    omega
  have hnat : Bc r s = slotIdx (r, inner_jb r s) t + 2 * (inner_aF r s + (wc r - 1 - t)) + 1 := by
    unfold slotIdx
    simp only
    omega
  unfold Phase83ShellAssembly.slotValue
  rw [windowBase_eq hrs]
  have : (Bc r s : ℝ) = (slotIdx (r, inner_jb r s) t : ℝ) + 2 * ((inner_aF r s + (wc r - 1 - t) : ℕ) : ℝ) + 1 := by
    exact_mod_cast hnat
  push_cast at this ⊢
  linarith

theorem inner_mem_safeStarts {r n : ℕ} :
    n ∈ Phase83ShellAssembly.safeStarts 1 ((3 : ℝ) ^ r) r (innerK r) ↔
      3 ^ r ≤ n ∧ n < 3 ^ (r + 1) ∧ 3 ^ r + r + 2 * innerK r + 1 ≤ n := by
  unfold Phase83ShellAssembly.safeStarts
  rw [Finset.mem_filter, Phase83ShellAssembly.shellStarts_eq, shellCut_one, shellCut_one,
    Finset.mem_Ico]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    refine ⟨h1, h2, ?_⟩
    have : ((3 ^ r + r + 2 * innerK r + 1 : ℕ) : ℝ) ≤ (n : ℝ) := by
      push_cast; linarith
    exact_mod_cast this
  · rintro ⟨h1, h2, h3⟩
    refine ⟨⟨h1, h2⟩, ?_⟩
    have : ((3 ^ r + r + 2 * innerK r + 1 : ℕ) : ℝ) ≤ (n : ℝ) := by exact_mod_cast h3
    push_cast at this
    linarith

/-! Each character may include a deterministic translation chosen before sampling. -/

noncomputable def freq_Zt (D : ℤ) (x : ℝ) (n u : ℕ) (ω : Om) : ℂ := phase ((D : ℝ) * ((3 : ℝ) ^ n * (theta u ω + x)))

/-- The factor of one block. -/
noncomputable def freq_phiB (D : ℤ) (n u : ℕ) (p : ℕ × ℕ) (π : Blk (wc p.1)) : ℂ :=
  phase ((D : ℝ) * ((3 : ℝ) ^ n * blockTerm u p π))

theorem freq_norm_phiB (D : ℤ) (n u : ℕ) (p : ℕ × ℕ) (π : Blk (wc p.1)) : ‖freq_phiB D n u p π‖ = 1 :=
  norm_phase _

theorem freq_measurable_phiB (D : ℤ) (n u : ℕ) (p : ℕ × ℕ) : Measurable (freq_phiB D n u p) :=
  measurable_of_countable _

theorem freq_Zt_eq (D : ℤ) (x : ℝ) (n u : ℕ) (ω : Om) :
    freq_Zt D x n u ω = phase ((D : ℝ) * ((3 : ℝ) ^ n * (detTerm u + x))) * ∏ p ∈ blocksUpTo u, freq_phiB D n u p (ω p) := by
  have h : (D : ℝ) * ((3 : ℝ) ^ n * (theta u ω + x)) = (D : ℝ) * ((3 : ℝ) ^ n * (detTerm u + x)) +
      ∑ p ∈ blocksUpTo u, (D : ℝ) * ((3 : ℝ) ^ n * blockTerm u p (ω p)) := by
    unfold theta
    rw [← Finset.mul_sum, ← Finset.mul_sum]
    ring
  unfold freq_Zt freq_phiB
  rw [h, phase_add, phase_sum]

theorem freq_norm_Zt (D : ℤ) (x : ℝ) (n u : ℕ) (ω : Om) : ‖freq_Zt D x n u ω‖ = 1 := norm_phase _

/-- **Measurability.** The truncated observation at the upper cut `u` is `𝒢_u`-measurable. -/
theorem freq_stronglyMeasurable_Zt (D : ℤ) (x : ℝ) (n u : ℕ) : StronglyMeasurable[Gs (blockSet u)] (freq_Zt D x n u) := by
  have : freq_Zt D x n u = fun ω => phase ((D : ℝ) * ((3 : ℝ) ^ n * (detTerm u + x))) *
      ∏ p ∈ blocksUpTo u, freq_phiB D n u p (ω p) := funext (freq_Zt_eq D x n u)
  rw [this]
  refine Measurable.stronglyMeasurable ?_
  exact measurable_const.mul (Finset.measurable_prod _ fun p hp =>
    measurable_coord_comp (X := fun p : ℕ × ℕ => Blk (wc p.1)) (S := blockSet u)
      (firstIdx_le_of_mem hp) (freq_measurable_phiB D n u p))

theorem freq_norm_integral_phiB_le (D : ℤ) (n u : ℕ) (p : ℕ × ℕ) :
    ‖∫ π, freq_phiB D n u p π ∂(unif (wc p.1))‖ ≤ 1 := by
  refine (norm_integral_le_of_norm_le_const (C := 1)
    (Filter.Eventually.of_forall fun π => (freq_norm_phiB D n u p π).le)).trans ?_
  simp

/-- **The exact conditional expectation.** Almost surely, the conditional expectation of the
truncated observation given the history `𝒢_l` is the product of the revealed block factors
(of modulus one) and the block averages of the blocks not yet revealed. -/
theorem freq_condExp_Zt (D : ℤ) (x : ℝ) (n u l : ℕ) :
    law[freq_Zt D x n u | Gs (blockSet l)] =ᵐ[law] fun ω =>
      (phase ((D : ℝ) * ((3 : ℝ) ^ n * (detTerm u + x))) *
        ∏ p ∈ (blocksUpTo u).filter (fun p => firstIdx p ≤ l), freq_phiB D n u p (ω p)) *
      ∏ p ∈ (blocksUpTo u).filter (fun p => ¬ firstIdx p ≤ l),
        ∫ π, freq_phiB D n u p π ∂(unif (wc p.1)) := by
  classical
  have hZ : freq_Zt D x n u = fun ω => (phase ((D : ℝ) * ((3 : ℝ) ^ n * (detTerm u + x))) *
        ∏ p ∈ (blocksUpTo u).filter (fun p => firstIdx p ≤ l), freq_phiB D n u p (ω p)) *
      ∏ p ∈ (blocksUpTo u).filter (fun p => ¬ firstIdx p ≤ l), freq_phiB D n u p (ω p) := by
    funext ω
    rw [freq_Zt_eq, mul_assoc, Finset.prod_filter_mul_prod_filter_not]
  rw [hZ]
  have hX0 : StronglyMeasurable[Gs (blockSet l)] fun ω : Om =>
      phase ((D : ℝ) * ((3 : ℝ) ^ n * (detTerm u + x))) *
        ∏ p ∈ (blocksUpTo u).filter (fun p => firstIdx p ≤ l), freq_phiB D n u p (ω p) := by
    refine Measurable.stronglyMeasurable ?_
    exact measurable_const.mul (Finset.measurable_prod _ fun p hp =>
      measurable_coord_comp (X := fun p : ℕ × ℕ => Blk (wc p.1)) (S := blockSet l)
        (Finset.mem_filter.mp hp).2 (freq_measurable_phiB D n u p))
  have hX0b : ∀ ω : Om, ‖phase ((D : ℝ) * ((3 : ℝ) ^ n * (detTerm u + x))) *
        ∏ p ∈ (blocksUpTo u).filter (fun p => firstIdx p ≤ l), freq_phiB D n u p (ω p)‖ ≤ 1 := by
    intro ω
    rw [norm_mul, norm_phase, one_mul, norm_prod]
    exact Finset.prod_le_one₀ (fun _ _ => norm_nonneg _) (fun p _ => (freq_norm_phiB D n u p _).le)
  exact condExp_coord_prod (X := fun p : ℕ × ℕ => Blk (wc p.1)) (fun p => unif (wc p.1))
    (blockSet l) ((blocksUpTo u).filter (fun p => ¬ firstIdx p ≤ l))
    (fun p hp => by simpa [blockSet] using (Finset.mem_filter.mp hp).2) hX0 hX0b
    (φ := fun p => freq_phiB D n u p) (freq_measurable_phiB D n u) (fun p π => (freq_norm_phiB D n u p π).le)

/-- **Comparison with one fresh block.** If the block `J` is seen by the truncation but is not
yet revealed by the history, then almost surely
`‖E[Z | 𝒢_l]‖ ≤ ‖∫ φ_J‖`. -/
theorem freq_norm_condExp_Zt_le_block (D : ℤ) (x : ℝ) (n u l : ℕ) {J : ℕ × ℕ} (hJ : J ∈ blocksUpTo u)
    (hJl : ¬ firstIdx J ≤ l) :
    ∀ᵐ ω ∂law, ‖(law[freq_Zt D x n u | Gs (blockSet l)]) ω‖ ≤
      ‖∫ π, freq_phiB D n u J π ∂(unif (wc J.1))‖ := by
  classical
  filter_upwards [freq_condExp_Zt D x n u l] with ω h
  rw [h, norm_mul, norm_mul, norm_phase, one_mul, norm_prod]
  have h1 : ∏ p ∈ (blocksUpTo u).filter (fun p => firstIdx p ≤ l), ‖freq_phiB D n u p (ω p)‖ = 1 :=
    Finset.prod_eq_one fun p _ => freq_norm_phiB D n u p _
  rw [h1, one_mul, norm_prod]
  have hJT : J ∈ (blocksUpTo u).filter (fun p => ¬ firstIdx p ≤ l) :=
    Finset.mem_filter.mpr ⟨hJ, hJl⟩
  rw [← Finset.mul_prod_erase _ _ hJT]
  exact mul_le_of_le_one_right (norm_nonneg _)
    (Finset.prod_le_one₀ (fun _ _ => norm_nonneg _) (fun p _ => freq_norm_integral_phiB_le D n u p))

theorem freq_integral_phiB_eq (D : ℤ) {n u : ℕ} {J : ℕ × ℕ} (hJ : ∀ t < wc J.1, slotIdx J t ≤ u) :
    ∫ π, freq_phiB D n u J π ∂(unif (wc J.1)) = ((wc J.1 : ℕ) : ℂ)⁻¹ *
      ∑ t ∈ Finset.range (wc J.1), phase ((D : ℝ) * ((3 : ℝ) ^ n * aval (slotIdx J t))) := by
  have h := integral_slotOf (wc_pos J.1)
    (fun t => phase ((D : ℝ) * ((3 : ℝ) ^ n * (if slotIdx J t ≤ u then aval (slotIdx J t) else 0))))
  have e : (fun π : Blk (wc J.1) => freq_phiB D n u J π) = fun π =>
      phase ((D : ℝ) * ((3 : ℝ) ^ n * (if slotIdx J (slotOf π) ≤ u then aval (slotIdx J (slotOf π))
        else 0))) := rfl
  rw [e, h]
  congr 1
  refine Finset.sum_congr rfl fun t ht => ?_
  simp [hJ t (Finset.mem_range.mp ht)]

theorem freq_phase_term_eq (D : ℤ) {n m : ℕ} (hm : 0 < m) :
    phase (2 * (D : ℝ) * (3 : ℝ) ^ ((1 : ℝ) * n - (m : ℝ)) / (m : ℝ)) =
      phase ((D : ℝ) * ((3 : ℝ) ^ n * aval m)) := by
  congr 1
  unfold aval
  have hm' : (m : ℝ) ≠ 0 := by exact_mod_cast hm.ne'
  rw [one_mul, Real.rpow_sub (by norm_num : (0 : ℝ) < 3), Real.rpow_natCast, Real.rpow_natCast]
  field_simp

theorem freq_norm_integral_eq_blockMean (D : ℤ) {r s : ℕ} (hr : 12 ≤ r)
    (hs1 : 3 ^ r + r + 2 * innerK r + 1 ≤ s) (hs2 : s < 3 ^ (r + 1)) :
    ‖∫ π, freq_phiB D s (uc r s) (r, inner_jb r s) π ∂(unif (wc (r, inner_jb r s).1))‖ =
      Phase83ShellAssembly.blockMean r 1 (D : ℝ) (wc r) (inner_aF r) (inner_bF r) s := by
  have hJ : ∀ t < wc (r, inner_jb r s).1, slotIdx (r, inner_jb r s) t ≤ uc r s :=
    fun t ht => inner_Jb_slots hr hs1 hs2 ht
  have hE := freq_integral_phiB_eq D (n := s) hJ
  rw [hE]
  unfold Phase83ShellAssembly.blockMean
  simp only
  rw [norm_mul, norm_inv, Complex.norm_natCast]
  congr 1
  have hba : inner_bF r s - inner_aF r s = wc r := by unfold inner_bF; omega
  have hsum : ∑ i ∈ Finset.Ico (inner_aF r s) (inner_bF r s),
      phase (2 * (D : ℝ) * (3 : ℝ) ^ ((1 : ℝ) * s -
          Phase83ShellAssembly.slotValue r ((1 : ℝ) * s) i) /
        Phase83ShellAssembly.slotValue r ((1 : ℝ) * s) i) =
      ∑ t ∈ Finset.range (wc r), phase ((D : ℝ) * ((3 : ℝ) ^ s * aval (slotIdx (r, inner_jb r s) t))) := by
    rw [Finset.sum_Ico_eq_sum_range, hba]
    rw [← Finset.sum_range_reflect (fun k => phase (2 * (D : ℝ) * (3 : ℝ) ^ ((1 : ℝ) * s -
          Phase83ShellAssembly.slotValue r ((1 : ℝ) * s) (inner_aF r s + k)) /
        Phase83ShellAssembly.slotValue r ((1 : ℝ) * s) (inner_aF r s + k))) (wc r)]
    refine Finset.sum_congr rfl fun t ht => ?_
    have ht' := Finset.mem_range.mp ht
    rw [inner_slotValue_eq hr hs1 hs2 ht']
    refine freq_phase_term_eq D ?_
    unfold slotIdx
    have : 0 < 3 ^ r := by positivity
    simp only
    omega
  rw [hsum]

noncomputable def freq_Zs (D : ℤ) (x : ℝ) (r s : ℕ) : Om → ℂ := freq_Zt D x s (uc r s)

theorem freq_ae_condExp_bounds (D : ℤ) (x : ℝ) : ∀ᵐ ω ∂law, ∀ r s : ℕ,
    ‖(law[freq_Zs D x r s | Gfil (lc r s)]) ω‖ ≤ 1 ∧
    (12 ≤ r → 3 ^ r + r + 2 * innerK r + 1 ≤ s → s < 3 ^ (r + 1) →
      ‖(law[freq_Zs D x r s | Gfil (lc r s)]) ω‖ ≤
        Phase83ShellAssembly.blockMean r 1 (D : ℝ) (wc r) (inner_aF r) (inner_bF r) s) := by
  rw [ae_all_iff]; intro r
  rw [ae_all_iff]; intro s
  have h1 : ∀ᵐ ω ∂law, ‖(law[freq_Zs D x r s | Gfil (lc r s)]) ω‖ ≤ 1 :=
    ae_bdd_norm_condExp_of_ae_bdd_norm (Filter.Eventually.of_forall fun ω => (freq_norm_Zt D x _ _ ω).le)
  by_cases h : 12 ≤ r ∧ 3 ^ r + r + 2 * innerK r + 1 ≤ s ∧ s < 3 ^ (r + 1)
  · obtain ⟨hr, hs1, hs2⟩ := h
    have h2 := freq_norm_condExp_Zt_le_block D x s (uc r s) (lc r s) (inner_Jb_mem hr hs1 hs2)
      (inner_Jb_unrevealed hr hs1 hs2)
    filter_upwards [h1, h2] with ω a1 a2
    refine ⟨a1, fun _ _ _ => ?_⟩
    exact a2.trans_eq (freq_norm_integral_eq_blockMean D hr hs1 hs2)
  · filter_upwards [h1] with ω a1
    refine ⟨a1, fun hr hs1 hs2 => absurd ⟨hr, hs1, hs2⟩ h⟩

noncomputable def freq_Mfun (D : ℤ) (r n : ℕ) : ℝ :=
  if n ∈ Phase83ShellAssembly.safeStarts 1 ((3 : ℝ) ^ r) r (innerK r) then
    Phase83ShellAssembly.blockMean r 1 (D : ℝ) (wc r) (inner_aF r) (inner_bF r) n
  else 1

theorem innerK_tendsto : Tendsto innerK atTop atTop := by
  refine Filter.tendsto_atTop_atTop.mpr fun b => ⟨12 * b, fun r hr => ?_⟩
  unfold innerK wc Kc
  omega

/-- Four widths of exponent slack absorb the square of any fixed frequency. -/
theorem freq_eventually_hDK (D : ℤ) : ∀ᶠ r : ℕ in atTop,
    |(D : ℝ)| * 9 ^ innerK r ≤ √((3 : ℝ) ^ r) := by
  have ht : Tendsto (fun r : ℕ => (3 : ℝ) ^ innerK r) atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1 : ℝ) < 3)).comp innerK_tendsto
  filter_upwards [Filter.eventually_ge_atTop 12, ht.eventually_ge_atTop |(D : ℝ)|] with r hr hd
  have h6 : 6 * innerK r ≤ r := by
    have := three_wc_le hr
    have := four_Kc_le (show 4 ≤ r by omega)
    unfold innerK
    omega
  apply Real.le_sqrt_of_sq_le
  calc
    _ ≤ ((3 : ℝ) ^ innerK r * 9 ^ innerK r) ^ 2 := by gcongr
    _ = (3 : ℝ) ^ (6 * innerK r) := by
      rw [show (9 : ℝ) = 3 ^ 2 by norm_num, ← pow_mul, ← pow_add, ← pow_mul]
      congr 1
      ring
    _ ≤ (3 : ℝ) ^ r := pow_le_pow_right₀ (by norm_num) h6

theorem freq_Mfun_shell_small (D : ℤ) (hD : D ≠ 0) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop,
      ∑ n ∈ Phase83ShellAssembly.shellStarts 1 ((3 : ℝ) ^ r), freq_Mfun D r n ≤ ε * (3 : ℝ) ^ r := by
  refine Phase83ShellAssembly.shell_total_eventually_small (α := 1) (by norm_num)
    (K := innerK) (w := wc) innerK_tendsto
    (Filter.eventually_atTop.mpr ⟨12, fun r hr => by
      have := innerK_le hr
      have := four_Kc_le (show 4 ≤ r by omega)
      omega⟩)
    (Filter.Eventually.of_forall wc_pos) (Filter.Eventually.of_forall fun r => by unfold innerK; omega)
    hD (freq_eventually_hDK D) inner_aF inner_bF ?_ (freq_Mfun D) ?_ ?_ hε
  · filter_upwards [Filter.eventually_ge_atTop 12] with r hr n hn
    obtain ⟨-, hs2, hs1⟩ := inner_mem_safeStarts.mp hn
    exact ⟨rfl, (inner_aF_facts hr hs1 hs2).2.1⟩
  · exact Filter.Eventually.of_forall fun r n hn => by simp [freq_Mfun, hn]
  · exact Filter.Eventually.of_forall fun r n _ hn => by simp [freq_Mfun, hn]

theorem freq_hmean_concrete (D : ℤ) (x : ℝ) (hD : D ≠ 0) : ∀ᵐ ω ∂law, ∀ _i : Unit, ∀ ε : ℝ, 0 < ε → ∀ᶠ r : ℕ in atTop,
    ∑ n ∈ Finset.range (Phase83ShellAssembly.shellCut 1 (r + 1) - Phase83ShellAssembly.shellCut 1 r),
      ‖(law[freq_Zs D x r (3 ^ r + n) | Gfil (lc r (3 ^ r + n))]) ω‖ ≤ ε * (3 : ℝ) ^ r := by
  filter_upwards [freq_ae_condExp_bounds D x] with ω hω _i ε hε
  filter_upwards [freq_Mfun_shell_small D hD hε, Filter.eventually_ge_atTop 12] with r hr hr12
  rw [shellCut_one, shellCut_one, ← Finset.sum_Ico_eq_sum_range
    (fun s => ‖(law[freq_Zs D x r s | Gfil (lc r s)]) ω‖) (3 ^ r) (3 ^ (r + 1))]
  refine le_trans (Finset.sum_le_sum fun s hs => ?_) (by
    rw [Phase83ShellAssembly.shellStarts_eq, shellCut_one, shellCut_one] at hr
    exact hr)
  obtain ⟨h1, h2⟩ := Finset.mem_Ico.mp hs
  by_cases hsafe : 3 ^ r + r + 2 * innerK r + 1 ≤ s
  · have hmem : s ∈ Phase83ShellAssembly.safeStarts 1 ((3 : ℝ) ^ r) r (innerK r) :=
      inner_mem_safeStarts.mpr ⟨h1, h2, hsafe⟩
    simp only [freq_Mfun, hmem, ite_true]
    exact (hω r s).2 hr12 hsafe h2
  · have hmem : s ∉ Phase83ShellAssembly.safeStarts 1 ((3 : ℝ) ^ r) r (innerK r) := fun hm =>
      hsafe (inner_mem_safeStarts.mp hm).2.2
    simp only [freq_Mfun, hmem, ite_false]
    exact (hω r s).1

noncomputable def freq_Wtr (D : ℤ) (x : ℝ) (n : ℕ) : Om → ℂ := freq_Zs D x (Nat.log 3 n) n

theorem freq_concrete_prefix_average (D : ℤ) (x : ℝ) (hD : D ≠ 0) :
    ∀ᵐ ω ∂law, ∀ _i : Unit,
      Tendsto (fun M : ℕ => (M : ℂ)⁻¹ * ∑ n ∈ Finset.range M, freq_Wtr D x n ω) atTop (𝓝 0) := by
  refine Phase83ShellAssembly.ae_tendsto_prefix_avg_of_azuma (μ := law) Gfil Lam
    (fun _ r _ n => freq_Zs D x r (3 ^ r + n)) (fun _ r n => lc r (3 ^ r + n))
    (fun _ r n => uc r (3 ^ r + n)) (fun _ => schedC) (fun _ => 1)
    (fun _ r => 3 ^ r / Kc r) (fun _ _ => 1) (fun _ r => lc_mono r)
    (fun _ r n => uc_le_lc r n) (fun _ r _ n => freq_stronglyMeasurable_Zt D x _ _)
    (fun _ r _ n ω => (freq_norm_Zt D x _ _ ω).le) ?_ ?_ ?_ ?_ (fun _ => 1) (fun _ => by norm_num)
    (fun _ _ => ()) (fun _ => freq_Wtr D x) ?_ ?_
  · intro _ r
    show 4 * 3 ^ r + 1 ≤ 8 * Kc r * (3 ^ r / Kc r)
    have h1 := Nat.div_add_mod (3 ^ r) (Kc r)
    have h2 := Nat.mod_lt (3 ^ r) (Kc_pos r)
    have h3 := eight_Kc_le r
    rw [Nat.mul_assoc]
    omega
  · intro _ r
    show ((3 ^ r / Kc r : ℕ) : ℝ) * (Kc r : ℝ) ≤ ((3 ^ r : ℕ) : ℝ)
    exact_mod_cast Nat.div_mul_le_self (3 ^ r) (Kc r)
  · intro _ r
    show Fintype.card Unit ≤ 1 * (2 * 1 + 1) ^ wc r
    simpa using Nat.one_le_pow _ _ (by norm_num : 0 < 3)
  · intro _ r
    show ((1 : ℕ) : ℝ) ≤ Real.exp 0
    simp
  · intro _ r n ω hn
    simp only [shellCut_one] at hn ⊢
    show freq_Zs D x r (3 ^ r + n) ω = freq_Wtr D x (3 ^ r + n) ω
    unfold freq_Wtr
    rw [log_three_shell hn]
  · exact freq_hmean_concrete D x hD

/-- Uniform in the outcome. The factor u+1 in the denominator comes from
the retained 1/m in the tail of the real series. -/
theorem freq_tail (D : ℤ) (x : ℝ) {r s : ℕ} (hr : 4 ≤ r) (hs1 : 3 ^ r ≤ s) (ω : Om) :
    ‖phase ((D : ℝ) * ((3 : ℝ) ^ s * (Ureal ω + x))) - freq_Zs D x r s ω‖ ≤
      |(D : ℝ)| * 12 * Real.pi / (3 : ℝ) ^ Kc r := by
  obtain ⟨h1, h2, -⟩ := uc_facts hr hs1
  unfold freq_Zs freq_Zt
  refine (phase_sub_le _ _).trans ?_
  obtain ⟨h0, ht⟩ := Ureal_sub_theta_le (uc r s) ω
  rw [← mul_sub, ← mul_sub, add_sub_add_right_eq_sub, abs_mul, abs_mul,
    abs_of_nonneg (pow_nonneg (by norm_num : (0 : ℝ) ≤ 3) s), abs_of_nonneg h0]
  set u := uc r s with hu
  have hu0 : (0 : ℝ) < (u : ℝ) + 1 := by positivity
  have h3u : (0 : ℝ) < 3 ^ u := by positivity
  have h3K : (0 : ℝ) < 3 ^ Kc r := by positivity
  have hA : (3 : ℝ) ^ s * 3 ^ Kc r ≤ 3 ^ u * (3 * 3 ^ r) := by
    calc (3 : ℝ) ^ s * 3 ^ Kc r = 3 ^ (s + Kc r) := (pow_add _ _ _).symm
      _ ≤ 3 ^ (u + (r + 1)) := pow_le_pow_right₀ (by norm_num) h2
      _ = 3 ^ u * (3 * 3 ^ r) := by ring
  have hB : (3 : ℝ) ^ r ≤ 2 * ((u : ℝ) + 1) := by exact_mod_cast h1
  have key : (3 : ℝ) ^ s * (1 / (((u : ℝ) + 1) * 3 ^ u)) ≤ 6 / 3 ^ Kc r := by
    rw [mul_one_div, div_le_div_iff₀ (by positivity) h3K]
    calc (3 : ℝ) ^ s * 3 ^ Kc r ≤ 3 ^ u * (3 * 3 ^ r) := hA
      _ ≤ 3 ^ u * (3 * (2 * ((u : ℝ) + 1))) := by gcongr
      _ = 6 * (((u : ℝ) + 1) * 3 ^ u) := by ring

  calc
    _ ≤ 2 * Real.pi * (|(D : ℝ)| * (3 ^ s * (1 / (((u : ℝ) + 1) * 3 ^ u)))) := by gcongr
    _ ≤ 2 * Real.pi * (|(D : ℝ)| * (6 / 3 ^ Kc r)) := by gcongr
    _ = _ := by ring

theorem freq_tail_tendsto (D : ℤ) (x : ℝ) (ω : Om) :
    Tendsto (fun n : ℕ => ‖phase ((D : ℝ) * ((3 : ℝ) ^ n * (Ureal ω + x))) - freq_Wtr D x n ω‖) atTop (𝓝 0) := by
  have hlog : Tendsto (fun n : ℕ => Nat.log 3 n) atTop atTop := by
    refine Filter.tendsto_atTop_atTop.mpr fun b => ⟨3 ^ b, fun n hn => ?_⟩
    exact Nat.le_log_of_pow_le (by norm_num) hn
  have hK : Tendsto (fun n : ℕ => Kc (Nat.log 3 n)) atTop atTop := tendsto_Kc.comp hlog
  have hpow : Tendsto (fun k : ℕ => (3 : ℝ) ^ k) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have hg : Tendsto (fun n : ℕ => |(D : ℝ)| * 12 * Real.pi / (3 : ℝ) ^ Kc (Nat.log 3 n)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (hpow.comp hK)
  refine squeeze_zero' (Filter.Eventually.of_forall fun n => norm_nonneg _) ?_ hg
  filter_upwards [Filter.eventually_ge_atTop 81] with n hn
  have hn0 : n ≠ 0 := by omega
  have hr4 : 4 ≤ Nat.log 3 n := Nat.le_log_of_pow_le (by norm_num) (by omega)
  have hs1 : 3 ^ Nat.log 3 n ≤ n := Nat.pow_log_le_self 3 hn0
  exact freq_tail D x hr4 hs1 ω

/-- Deterministic transfer for any selected outcome satisfying the truncated limit. -/
theorem mean_of_truncated (D : ℤ) (x : ℝ) (ω : Om)
    (h1 : Tendsto (fun M : ℕ => (M : ℂ)⁻¹ * ∑ n ∈ Finset.range M, freq_Wtr D x n ω) atTop (𝓝 0)) :
    Tendsto (mean (fun n => phase ((D : ℝ) * ((3 : ℝ) ^ n * (Ureal ω + x))))) atTop (𝓝 0) := by
  have hc := (freq_tail_tendsto D x ω).cesaro
  have h2 : Tendsto (fun M : ℕ => (M : ℂ)⁻¹ *
      ∑ n ∈ Finset.range M, (phase ((D : ℝ) * ((3 : ℝ) ^ n * (Ureal ω + x))) - freq_Wtr D x n ω)) atTop (𝓝 0) := by
    refine squeeze_zero_norm (fun M => ?_) hc
    have hM : ‖(M : ℂ)⁻¹‖ = (M : ℝ)⁻¹ := by simp
    rw [norm_mul, hM]
    gcongr
    exact norm_sum_le _ _
  have h3 := h2.add h1
  rw [add_zero] at h3
  refine h3.congr fun M => ?_
  simp only [mean, div_eq_inv_mul, Finset.sum_sub_distrib, mul_sub]
  ring

/-- One event for all integer frequencies. The translation is fixed first. -/
theorem ae_all_frequencies (x : ℝ) :
    ∀ᵐ ω ∂law, ∀ D : ℤ, D ≠ 0 →
      Tendsto (mean (fun n => phase ((D : ℝ) * ((3 : ℝ) ^ n * (Ureal ω + x))))) atTop (𝓝 0) := by
  rw [ae_all_iff]
  intro D
  by_cases hD : D ≠ 0
  · filter_upwards [freq_concrete_prefix_average D x hD] with ω hω _
    exact mean_of_truncated D x ω (hω ())
  · exact Filter.Eventually.of_forall fun _ h => (hD h).elim

theorem ae_normal_add (x : ℝ) : ∀ᵐ ω ∂law, NormalIn 3 (Ureal ω + x) := by
  filter_upwards [ae_all_frequencies x] with ω hω
  exact normal_of_fourier (by decide) _ hω

/-- Full overlapping ternary word frequencies for the Phase 84 infinite series. -/
theorem ae_normal_Ureal : ∀ᵐ ω ∂law, NormalIn 3 (Ureal ω) := by
  simpa using ae_normal_add 0

end NormalityChecker.Phase85Normality
