module

public import NormalityChecker.Phase85Mesh

@[expose] public section

set_option autoImplicit false
open MeasureTheory ProbabilityTheory Filter Topology Finset

namespace NormalityChecker.Phase85Patterns
open Phase84ConcreteMean Phase85Normality

abbrev Slot := Σ p : ℕ × ℕ, Fin (wc p.1)
def idx (a : Slot) : ℕ := slotIdx a.1 a.2.val
def valid (a : Slot) : Prop := a.1.2 < qc a.1.1
def full (m : ℕ) : Prop := ∃ a : Slot, valid a ∧ idx a = m

theorem uniqueSlot {a b : Slot} (ha : valid a) (hb : valid b) (h : idx a = idx b) :
    a = b := by
  obtain ⟨p, i⟩ := a
  obtain ⟨q, j⟩ := b
  obtain ⟨rfl, hij⟩ := slotIdx_inj (p := p) (q := q) ha hb i.isLt j.isLt h
  rw [Fin.ext hij]

def owner (ω : Om) (a : Slot) : ℕ :=
  ((show Equiv.Perm (Fin (wc a.1.1)) from ω a.1).symm a.2).val

open Classical in
/-- Full blocks use inverse placements. On the remaining odd slots the offset
from the start of the remainder gives the label. -/
noncomputable def label (ω : Om) (m : ℕ) : ℕ :=
  if h : full m then owner ω h.choose else (m - remIdx (Nat.log 3 m)) / 2

theorem label_full (ω : Om) {a : Slot} (ha : valid a) :
    label ω (idx a) = owner ω a := by
  have h : full (idx a) := ⟨a, ha, rfl⟩
  rw [label, dite_eq_left h, uniqueSlot h.choose_spec.1 ha h.choose_spec.2]

theorem label_rem (ω : Om) (r i : ℕ) (hi : wc r * qc r + i < 3 ^ r) :
    label ω (remIdx r + 2 * i) = i := by
  have he := pow3_succ r
  have hl : 3 ^ r ≤ remIdx r + 2 * i := by unfold remIdx; omega
  have hu : remIdx r + 2 * i < 3 ^ (r+1) := by unfold remIdx; omega
  have hn : ¬full (remIdx r + 2 * i) := by
    rintro ⟨⟨p,t⟩, hp, h⟩
    change slotIdx p t.val = _ at h
    obtain ⟨h1,h2⟩ := slotIdx_shell (p := p) hp t.isLt
    have h3 := (slotIdx_bounds (p := p) hp t.isLt).2
    rw [h] at h1 h2 h3
    rw [shell_unique h1 h2 hl hu] at h3
    unfold remIdx at h3
    omega
  have hlog : Nat.log 3 (remIdx r + 2 * i) = r :=
    (Nat.log_eq_iff (Or.inr ⟨by norm_num, (lt_of_lt_of_le (by positivity) hl).ne'⟩)).mpr ⟨hl,hu⟩
  rw [label, dite_eq_right hn, hlog]
  omega

theorem label_lt (ω : Om) {r m : ℕ} (hm : m < 3 ^ (r + 1)) : label ω m < wc r := by
  have mono : Monotone wc := by intro a b h; unfold wc Kc; omega
  unfold label
  split
  next h =>
    let a := h.choose
    have ha : 3 ^ a.1.1 ≤ m := h.choose_spec.2 ▸ (slotIdx_shell h.choose_spec.1 a.2.isLt).1
    have hr : a.1.1 ≤ r := by
      by_contra! hn
      exact (Nat.pow_le_pow_right (by norm_num : 0 < 3) hn).not_gt (ha.trans_lt hm)
    exact lt_of_lt_of_le (Fin.isLt _) (mono hr)
  next =>
    let k := Nat.log 3 m
    have hk : k ≤ r := by
      by_cases h : m = 0
      · simp [k,h]
      by_contra! hn
      exact (Nat.pow_le_pow_right (by norm_num : 0 < 3) hn).not_gt
        ((Nat.pow_log_le_self 3 h).trans_lt hm)
    apply lt_of_lt_of_le _ (mono hk)
    have h := Nat.lt_pow_succ_log_self (by norm_num : 1 < 3) m
    rw [pow3_succ] at h
    have he := Nat.div_add_mod (3 ^ k) (wc k)
    have hp := Nat.mod_lt (3 ^ k) (wc_pos k)
    unfold remIdx qc
    unfold k at *
    omega

noncomputable def term (c : ℕ → ℤ) (ω : Om) (m : ℕ) : ℝ :=
  if m % 2 = 1 then (c (label ω m) : ℝ) * aval m else 0

noncomputable def series (c : ℕ → ℤ) (ω : Om) : ℝ := ∑' m, term c ω m

noncomputable def partialSum (c : ℕ → ℤ) (u : ℕ) (ω : Om) : ℝ :=
  ∑ m ∈ range (u + 1), term c ω m

open Classical in
noncomputable def remainder (c : ℕ → ℤ) (u : ℕ) : ℝ :=
  ∑ m ∈ range (u + 1), if full m then 0 else term c (fun _ => Equiv.refl _) m

noncomputable def block (c : ℕ → ℤ) (u : ℕ) (p : ℕ × ℕ) (π : Blk (wc p.1)) : ℝ :=
  ∑ t : Fin (wc p.1), if slotIdx p t.val ≤ u then
    (c (((show Equiv.Perm (Fin (wc p.1)) from π).symm t).val) : ℝ) * aval (slotIdx p t.val) else 0

theorem decompose (c : ℕ → ℤ) (u : ℕ) (ω : Om) :
    partialSum c u ω = remainder c u + ∑ p ∈ blocksUpTo u, block c u p (ω p) := by
  classical
  let S : Finset Slot := (blocksUpTo u).sigma (fun p => univ : ∀ p : ℕ × ℕ, Finset (Fin (wc p.1)))
  have hv : ∀ a ∈ S, valid a := fun _ ha =>
    (mem_filter.mp (mem_sigma.mp ha).1).2.1
  have he : (range (u+1)).filter full = (S.filter (fun a => idx a ≤ u)).image idx := by
    ext m
    simp only [mem_filter, mem_image, mem_range]
    constructor
    · rintro ⟨hm, a, ha, rfl⟩
      exact ⟨a, ⟨mem_sigma.mpr ⟨mem_blocksUpTo_of (t := a.2.val) ha (by exact Nat.le_of_lt_succ hm),
        mem_univ _⟩, Nat.le_of_lt_succ hm⟩, rfl⟩
    · rintro ⟨a, ⟨ha,hu⟩,rfl⟩
      exact ⟨Nat.lt_succ_of_le hu, a, hv a ha, rfl⟩
  have hinj : Set.InjOn idx ↑(S.filter (fun a => idx a ≤ u)) :=
    fun a ha b hb => uniqueSlot (hv a (mem_filter.mp ha).1) (hv b (mem_filter.mp hb).1)
  unfold partialSum
  rw [← sum_filter_add_sum_filter_not (range (u+1)) full, add_comm, he, sum_image hinj, sum_filter,
    sum_filter]
  congr 1
  · unfold remainder
    apply sum_congr rfl
    intro m _
    by_cases h : full m
    · simp [h]
    · simp [term,label,h]
  · unfold S
    rw [sum_sigma]
    apply sum_congr rfl
    intro p hp
    apply sum_congr rfl
    intro t _
    have ha : valid ⟨p,t⟩ := (mem_filter.mp hp).2.1
    have ho : idx ⟨p,t⟩ % 2 = 1 := by
      simp only [idx, slotIdx]
      have := odd_pow3 p.1
      omega
    rw [term, ite_eq_left ho, label_full ω ha]
    rfl

open Phase85Mesh

variable (B : Mesh)

noncomputable def pat_Zt (c : ℕ → ℤ) (n u : ℕ) (ω : Om) : ℂ := phase (((B.b : ℝ) ^ n * partialSum c u ω))

/-- The factor of one block. -/
noncomputable def pat_phiB (c : ℕ → ℤ) (n u : ℕ) (p : ℕ × ℕ) (π : Blk (wc p.1)) : ℂ :=
  phase (((B.b : ℝ) ^ n * block c u p π))

theorem pat_norm_phiB (c : ℕ → ℤ) (n u : ℕ) (p : ℕ × ℕ) (π : Blk (wc p.1)) : ‖pat_phiB B c n u p π‖ = 1 :=
  norm_phase _

theorem pat_measurable_phiB (c : ℕ → ℤ) (n u : ℕ) (p : ℕ × ℕ) : Measurable (pat_phiB B c n u p) :=
  measurable_of_countable _

theorem pat_Zt_eq (c : ℕ → ℤ) (n u : ℕ) (ω : Om) :
    pat_Zt B c n u ω = phase (((B.b : ℝ) ^ n * remainder c u)) * ∏ p ∈ blocksUpTo u, pat_phiB B c n u p (ω p) := by
  have h : ((B.b : ℝ) ^ n * partialSum c u ω) = ((B.b : ℝ) ^ n * remainder c u) +
      ∑ p ∈ blocksUpTo u, ((B.b : ℝ) ^ n * block c u p (ω p)) := by
    rw [decompose, mul_add, Finset.mul_sum]
  unfold pat_Zt pat_phiB
  rw [h, phase_add, phase_sum]

theorem pat_norm_Zt (c : ℕ → ℤ) (n u : ℕ) (ω : Om) : ‖pat_Zt B c n u ω‖ = 1 := norm_phase _

/-- **Measurability.** The truncated observation at the upper cut `u` is `𝒢_u`-measurable. -/
theorem pat_stronglyMeasurable_Zt (c : ℕ → ℤ) (n u : ℕ) : StronglyMeasurable[Gs (blockSet u)] (pat_Zt B c n u) := by
  have : pat_Zt B c n u = fun ω => phase (((B.b : ℝ) ^ n * remainder c u)) *
      ∏ p ∈ blocksUpTo u, pat_phiB B c n u p (ω p) := funext (pat_Zt_eq B c n u)
  rw [this]
  refine Measurable.stronglyMeasurable ?_
  exact measurable_const.mul (Finset.measurable_prod _ fun p hp =>
    measurable_coord_comp (X := fun p : ℕ × ℕ => Blk (wc p.1)) (S := blockSet u)
      (firstIdx_le_of_mem hp) (pat_measurable_phiB B c n u p))

theorem pat_norm_integral_phiB_le (c : ℕ → ℤ) (n u : ℕ) (p : ℕ × ℕ) :
    ‖∫ π, pat_phiB B c n u p π ∂(unif (wc p.1))‖ ≤ 1 := by
  refine (norm_integral_le_of_norm_le_const (C := 1)
    (Filter.Eventually.of_forall fun π => (pat_norm_phiB B c n u p π).le)).trans ?_
  simp

/-- **The exact conditional expectation.** Almost surely, the conditional expectation of the
truncated observation given the history `𝒢_l` is the product of the revealed block factors
(of modulus one) and the block averages of the blocks not yet revealed. -/
theorem pat_condExp_Zt (c : ℕ → ℤ) (n u l : ℕ) :
    law[pat_Zt B c n u | Gs (blockSet l)] =ᵐ[law] fun ω =>
      (phase (((B.b : ℝ) ^ n * remainder c u)) *
        ∏ p ∈ (blocksUpTo u).filter (fun p => firstIdx p ≤ l), pat_phiB B c n u p (ω p)) *
      ∏ p ∈ (blocksUpTo u).filter (fun p => ¬ firstIdx p ≤ l),
        ∫ π, pat_phiB B c n u p π ∂(unif (wc p.1)) := by
  classical
  have hZ : pat_Zt B c n u = fun ω => (phase (((B.b : ℝ) ^ n * remainder c u)) *
        ∏ p ∈ (blocksUpTo u).filter (fun p => firstIdx p ≤ l), pat_phiB B c n u p (ω p)) *
      ∏ p ∈ (blocksUpTo u).filter (fun p => ¬ firstIdx p ≤ l), pat_phiB B c n u p (ω p) := by
    funext ω
    rw [pat_Zt_eq, mul_assoc, Finset.prod_filter_mul_prod_filter_not]
  rw [hZ]
  have hX0 : StronglyMeasurable[Gs (blockSet l)] fun ω : Om =>
      phase (((B.b : ℝ) ^ n * remainder c u)) *
        ∏ p ∈ (blocksUpTo u).filter (fun p => firstIdx p ≤ l), pat_phiB B c n u p (ω p) := by
    refine Measurable.stronglyMeasurable ?_
    exact measurable_const.mul (Finset.measurable_prod _ fun p hp =>
      measurable_coord_comp (X := fun p : ℕ × ℕ => Blk (wc p.1)) (S := blockSet l)
        (Finset.mem_filter.mp hp).2 (pat_measurable_phiB B c n u p))
  have hX0b : ∀ ω : Om, ‖phase (((B.b : ℝ) ^ n * remainder c u)) *
        ∏ p ∈ (blocksUpTo u).filter (fun p => firstIdx p ≤ l), pat_phiB B c n u p (ω p)‖ ≤ 1 := by
    intro ω
    rw [norm_mul, norm_phase, one_mul, norm_prod]
    exact Finset.prod_le_one₀ (fun _ _ => norm_nonneg _) (fun p _ => (pat_norm_phiB B c n u p _).le)
  exact condExp_coord_prod (X := fun p : ℕ × ℕ => Blk (wc p.1)) (fun p => unif (wc p.1))
    (blockSet l) ((blocksUpTo u).filter (fun p => ¬ firstIdx p ≤ l))
    (fun p hp => by simpa [blockSet] using (Finset.mem_filter.mp hp).2) hX0 hX0b
    (φ := fun p => pat_phiB B c n u p) (pat_measurable_phiB B c n u) (fun p π => (pat_norm_phiB B c n u p π).le)

/-- **Comparison with one fresh block.** If the block `J` is seen by the truncation but is not
yet revealed by the history, then almost surely
`‖E[Z | 𝒢_l]‖ ≤ ‖∫ φ_J‖`. -/
theorem pat_norm_condExp_Zt_le_block (c : ℕ → ℤ) (n u l : ℕ) {J : ℕ × ℕ} (hJ : J ∈ blocksUpTo u)
    (hJl : ¬ firstIdx J ≤ l) :
    ∀ᵐ ω ∂law, ‖(law[pat_Zt B c n u | Gs (blockSet l)]) ω‖ ≤
      ‖∫ π, pat_phiB B c n u J π ∂(unif (wc J.1))‖ := by
  classical
  filter_upwards [pat_condExp_Zt B c n u l] with ω h
  rw [h, norm_mul, norm_mul, norm_phase, one_mul, norm_prod]
  have h1 : ∏ p ∈ (blocksUpTo u).filter (fun p => firstIdx p ≤ l), ‖pat_phiB B c n u p (ω p)‖ = 1 :=
    Finset.prod_eq_one fun p _ => pat_norm_phiB B c n u p _
  rw [h1, one_mul, norm_prod]
  have hJT : J ∈ (blocksUpTo u).filter (fun p => ¬ firstIdx p ≤ l) :=
    Finset.mem_filter.mpr ⟨hJ, hJl⟩
  rw [← Finset.mul_prod_erase _ _ hJT]
  exact mul_le_of_le_one_right (norm_nonneg _)
    (Finset.prod_le_one₀ (fun _ _ => norm_nonneg _) (fun p _ => pat_norm_integral_phiB_le B c n u p))

def bounded (H : ℕ) (c : ℕ → ℤ) : Prop := ∀ i, |c i| ≤ H

def varied (r : ℕ) (c : ℕ → ℤ) : Prop := ∃ i j : Fin (wc r), c i.val ≠ c j.val

noncomputable def angles (n : ℕ) (p : ℕ × ℕ) (t : Fin (wc p.1)) : ℝ :=
  2 * Real.pi * ((B.b : ℝ) ^ n * aval (slotIdx p t.val))

theorem angles_phase (c : ℕ → ℤ) {n u : ℕ} {p : ℕ × ℕ}
    (hp : ∀ t < wc p.1, slotIdx p t ≤ u) (π : Equiv.Perm (Fin (wc p.1))) :
    pat_phiB B c n u p π =
      Phase82ExposureMartingale.phase (fun i => c i.val) (angles B n p) π := by
  unfold pat_phiB block phase Phase82ExposureMartingale.phase
  simp only [hp _ (Fin.isLt _), ite_true]
  rw [← Equiv.sum_comp π (fun t => (c (π.symm t).val : ℝ) * aval (slotIdx p t.val))]
  simp only [Equiv.symm_apply_apply]
  have he : ∑ i, (c i.val : ℝ) * angles B n p (π i) =
      2 * Real.pi * ((B.b : ℝ) ^ n * ∑ i, (c i.val : ℝ) * aval (slotIdx p (π i).val)) := by
    rw [mul_sum, mul_sum]
    apply sum_congr rfl
    intro i _
    unfold angles
    ring
  rw [he]
  congr 1
  push_cast
  ring

noncomputable def slotAvg (D : ℤ) (n : ℕ) (p : ℕ × ℕ) : ℂ :=
  (wc p.1 : ℂ)⁻¹ * ∑ t ∈ range (wc p.1), phase ((D : ℝ) * ((B.b : ℝ) ^ n * aval (slotIdx p t)))

theorem angles_slot (D : ℤ) (n : ℕ) (p : ℕ × ℕ) :
    ((wc p.1 : ℂ)⁻¹ * ∑ j, Phase82ExposureMartingale.slotPhase D (angles B n p) j) =
      slotAvg B D n p := by
  rw [slotAvg, ← Fin.sum_univ_eq_sum_range
    (fun t => phase ((D : ℝ) * ((B.b : ℝ) ^ n * aval (slotIdx p t))))]
  congr 1
  refine sum_congr rfl fun i _ => ?_
  unfold Phase82ExposureMartingale.slotPhase angles phase
  congr 1
  push_cast
  ring

def freqs (H : ℕ) : Finset ℤ := (Icc (-(2 * (H : ℤ))) (2 * H)).erase 0

noncomputable def loss (H r : ℕ) := Real.sqrt ((2 * H + 1 : ℝ) / wc r)

theorem sampling {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c) {n u : ℕ} {p : ℕ × ℕ}
    (hw : 2 ≤ wc p.1) (hv : varied p.1 c) (hp : ∀ t < wc p.1, slotIdx p t ≤ u) :
    ∃ D ∈ freqs H, ‖∫ π, pat_phiB B c n u p π ∂unif (wc p.1)‖ ≤
      ‖slotAvg B D n p‖ + loss H p.1 := by
  obtain ⟨D,hD,hb,hm⟩ := Phase82ExposureMartingale.norm_avg_phase_le hw
    (fun i => c i.val) (fun i => hc i.val) hv (angles B n p)
  refine ⟨D, mem_erase.mpr ⟨hD,mem_Icc.mpr (abs_le.mp hb)⟩, ?_⟩
  rw [angles_slot B D n p] at hm
  rw [integral_unif, show Fintype.card (Blk (wc p.1)) = (wc p.1).factorial by
    change Fintype.card (Equiv.Perm (Fin (wc p.1))) = _
    rw [Fintype.card_perm, Fintype.card_fin]]
  rw [div_eq_inv_mul] at hm
  have he : ∑ π : Blk (wc p.1), pat_phiB B c n u p π =
      ∑ π : Equiv.Perm (Fin (wc p.1)),
        Phase82ExposureMartingale.phase (fun i => c i.val) (angles B n p) π :=
    sum_congr rfl fun π _ => angles_phase B c hp π
  rw [he]
  exact hm

/-- Include 1 so that excluded starts are covered even for an empty frequency set. -/
noncomputable def bound (H r n : ℕ) : ℝ :=
  (∑ D ∈ insert 1 (freqs H), B.M D r n) + loss H r

theorem single_le_bound {D : ℤ} {H : ℕ} (hD : D ∈ insert 1 (freqs H)) (r n : ℕ) :
    B.M D r n + loss H r ≤ bound B H r n := by
  apply add_le_add_left
  apply single_le_sum _ hD
  intro i _
  unfold Mesh.M Phase83ShellAssembly.blockMean
  split <;> positivity

noncomputable def obs (c : ℕ → ℤ) (r n : ℕ) := pat_Zt B c n (uc r (B.tick n))

theorem ae_mean_bound {c : ℕ → ℤ} {H r n : ℕ} (hc : bounded H c)
    (hr : 24 ≤ r) (hv : varied r c) :
    ∀ᵐ ω ∂law, ‖(law[obs B c r n | Gfil (lc r (B.tick n))]) ω‖ ≤ bound B H r n := by
  have h12 : 12 ≤ r := by omega
  by_cases h : n ∈ B.safe r
  · obtain ⟨hl,hu⟩ := B.mem_safe h
    have hw : 2 ≤ wc r := by unfold wc Kc; omega
    obtain ⟨D,hD,hm⟩ := sampling B (p := (r,inner_jb r (B.tick n))) (n := n) hc hw hv
      (fun _ ht => inner_Jb_slots h12 hl hu ht)
    filter_upwards [pat_norm_condExp_Zt_le_block B c n (uc r (B.tick n)) (lc r (B.tick n))
      (inner_Jb_mem h12 hl hu) (inner_Jb_unrevealed h12 hl hu)] with ω hω
    refine (hω.trans hm).trans ?_
    unfold slotAvg
    rw [B.block_eq D h12 h]
    exact single_le_bound B (mem_insert_of_mem hD) r n
  · have hb : ∀ᵐ ω ∂law, ‖(law[obs B c r n | Gfil (lc r (B.tick n))]) ω‖ ≤ 1 :=
      ae_bdd_norm_condExp_of_ae_bdd_norm
        (Filter.Eventually.of_forall fun ω => (pat_norm_Zt B c _ _ ω).le)
    filter_upwards [hb] with ω hω
    have ht := single_le_bound B (H := H) (mem_insert_self 1 _) r n
    simp only [Mesh.M, h, ite_false] at ht
    exact hω.trans ((le_add_of_nonneg_right (Real.sqrt_nonneg _)).trans ht)

theorem finite_small (S : Finset ℤ) (hs : 0 ∉ S) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∑ n ∈ B.starts r, ∑ D ∈ S, B.M D r n ≤
      ε * (3 : ℝ) ^ r := by
  induction S using Finset.induction_on generalizing ε with
  | empty => exact Eventually.of_forall fun r => by simp; positivity
  | @insert a S ha ih =>
    simp only [mem_insert, not_or] at hs
    filter_upwards [ih hs.2 (half_pos hε),
      B.M_small a (Ne.symm hs.1) (half_pos hε)] with r h1 h2
    simp only [sum_insert ha, sum_add_distrib]
    linarith

theorem wc_tendsto : Tendsto wc atTop atTop := by
  refine Filter.tendsto_atTop_atTop.mpr fun b => ⟨12 * b, fun r hr => ?_⟩
  unfold wc Kc
  omega

theorem bound_small (H : ℕ) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∑ n ∈ B.starts r, bound B H r n ≤ ε * (3 : ℝ) ^ r := by
  have ht : Tendsto (loss H) atTop (𝓝 0) := by
    have h : Tendsto (fun r : ℕ => (2 * H + 1 : ℝ) / wc r) atTop (𝓝 0) :=
      tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp wc_tendsto)
    unfold loss
    simpa only [Real.sqrt_zero] using h.sqrt
  filter_upwards [finite_small B (insert 1 (freqs H)) (by simp [freqs]) (half_pos hε),
    ht.eventually (gt_mem_nhds (show 0 < ε / 10 by positivity))] with r h1 h2
  unfold bound
  rw [sum_add_distrib, sum_const, nsmul_eq_mul]
  have hp : (1 : ℝ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
  have h3 : ((B.starts r).card : ℝ) ≤ 5 * (3 : ℝ) ^ r :=
    (Phase83ShellAssembly.card_shellStarts_le B.ha hp).trans (by linarith)
  have h4 := mul_le_mul h3 h2.le (Real.sqrt_nonneg _) (by positivity)
  linarith

/-! The finite alphabet is exposed uniformly before the infinite pattern is chosen. -/

abbrev Net (H r : ℕ) := Fin (wc r) → Fin (2 * H + 1)

def decode {H r : ℕ} (j : Net H r) (i : ℕ) : ℤ :=
  if h : i < wc r then ((j ⟨i,h⟩).val : ℤ) - H else 0

theorem decoded_bounded {H r : ℕ} (j : Net H r) : bounded H (decode j) := by
  intro i
  unfold decode
  split
  next h =>
    apply abs_le.mpr
    have := (j ⟨i,h⟩).isLt
    omega
  next => simp

def encode {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c) (r : ℕ) : Net H r :=
  fun i => ⟨(c i.val + H).toNat, by have := abs_le.mp (hc i.val); omega⟩

theorem recover {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c) {r i : ℕ} (hi : i < wc r) :
    decode (encode hc r) i = c i := by
  rw [decode,dite_eq_left hi]
  simp only [encode]
  have := abs_le.mp (hc i)
  omega

theorem agree {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c) {r n : ℕ}
    (hr : 4 ≤ r) (hl : 3 ^ r ≤ B.tick n) (hu : B.tick n < 3 ^ (r+1)) (ω : Om) :
    obs B (decode (encode hc r)) r n ω = obs B c r n ω := by
  unfold obs pat_Zt partialSum
  congr 2
  refine sum_congr rfl fun m hm => ?_
  have hm' := mem_range.mp hm
  have := (uc_facts hr hl).2.2
  rw [term, term, recover hc (label_lt ω (show m < 3 ^ (r+1) by omega))]

open Phase82ExposureMartingale (centered)

noncomputable def netZ (H r : ℕ) (j : Net H r) (n : ℕ) :=
  obs B (decode j) r (B.start r + n)

noncomputable def lower (r n : ℕ) := lc r (B.tick (B.start r + n))

theorem centered_small (H : ℕ) :
    ∀ᵐ ω ∂law, ∀ ε : ℝ, 0 < ε → ∀ᶠ r : ℕ in atTop, ∀ j : Net H r, ∀ t ≤ 4 * 3 ^ r + 1,
      ‖∑ n ∈ range t, centered law Gfil (lower B r) (netZ B H r j) n ω‖ < ε * (3 : ℝ) ^ r := by
  have hh := Phase83ShellAssembly.ae_eventually_shell_centered_small (μ := law) Gfil
    (fun _ : Unit => Net H) (fun _ => netZ B H) (fun _ => lower B)
    (fun _ r n => uc r (B.tick (B.start r + n))) (fun _ => schedC) (fun _ => H)
    (fun _ r => 3 ^ r / Kc r) (fun _ _ => 1) (fun _ r => B.mono r)
    (fun _ r n => B.nest r n) (fun _ r j n => pat_stronglyMeasurable_Zt B (decode j) _ _)
    (fun _ r j n ω => (pat_norm_Zt B (decode j) _ _ ω).le)
    (fun _ r => show 4 * 3 ^ r + 1 ≤ 8 * Kc r * (3 ^ r / Kc r) by
      have h1 := Nat.div_add_mod (3 ^ r) (Kc r)
      have h2 := Nat.mod_lt (3 ^ r) (Kc_pos r)
      have h3 := eight_Kc_le r
      rw [Nat.mul_assoc]
      omega)
    (fun _ r => show ((3 ^ r / Kc r : ℕ) : ℝ) * (Kc r : ℝ) ≤ ((3 ^ r : ℕ) : ℝ) by
      exact_mod_cast Nat.div_mul_le_self (3 ^ r) (Kc r))
    (fun _ r => show Fintype.card (Net H r) ≤ 1 * (2 * H + 1) ^ wc r by
      simp [Net])
    (fun _ r => show ((1 : ℕ) : ℝ) ≤ Real.exp 0 by simp)
  filter_upwards [hh] with ω hω
  exact hω ()

theorem net_bound (H : ℕ) :
    ∀ᵐ ω ∂law, ∀ r : ℕ, ∀ j : Net H r, ∀ n : ℕ, 24 ≤ r → varied r (decode j) →
      ‖(law[netZ B H r j n | Gfil (lower B r n)]) ω‖ ≤ bound B H r (B.start r + n) := by
  rw [ae_all_iff]; intro r
  rw [ae_all_iff]; intro j
  rw [ae_all_iff]; intro n
  by_cases h : 24 ≤ r ∧ varied r (decode j)
  · filter_upwards [ae_mean_bound B (n := B.start r + n) (decoded_bounded j) h.1 h.2] with ω hω _ _
    exact hω
  · exact Eventually.of_forall fun _ hr hv => (h ⟨hr,hv⟩).elim

noncomputable def stitched (c : ℕ → ℤ) (n : ℕ) := obs B c (Nat.log 3 (B.tick n)) n

/-- The countable event for the finite nets suffices even for uncountably many sequences. -/
theorem ae_truncated (H : ℕ) :
    ∀ᵐ ω ∂law, ∀ c : ℕ → ℤ, bounded H c → (∃ i j, c i ≠ c j) →
      Tendsto (fun M : ℕ => (M : ℂ)⁻¹ * ∑ n ∈ range M, stitched B c n ω) atTop (𝓝 0) := by
  filter_upwards [centered_small B H, net_bound B H] with ω hz hb c hc hv
  obtain ⟨i,j,hij⟩ := hv
  refine Phase83ShellAssembly.tendsto_prefix_avg_of_shell_prefix_small
    (α := B.α) B.pos (fun n => stitched B c n ω) fun ε hε => ?_
  apply eventually_atTop.mp
  filter_upwards [hz _ (half_pos hε), bound_small B H (half_pos hε), eventually_ge_atTop 24,
    wc_tendsto.eventually_ge_atTop (i+j+1)] with r h1 h2 hr hw
  intro t ht
  change t ≤ B.start (r+1) - B.start r at ht
  let k := encode hc r
  have hv : varied r (decode k) := by
    refine ⟨⟨i,by omega⟩,⟨j,by omega⟩,?_⟩
    change decode (encode hc r) i ≠ decode (encode hc r) j
    rw [recover hc (by omega),recover hc (by omega)]
    exact hij
  have ht' : t ≤ 4 * 3 ^ r + 1 := ht.trans (Phase83ShellAssembly.shellCut_succ_sub_le B.ha r)
  have hsplit : ∑ n ∈ range t, stitched B c (B.start r + n) ω =
      ∑ n ∈ range t, centered law Gfil (lower B r) (netZ B H r k) n ω +
        ∑ n ∈ range t, (law[netZ B H r k n | Gfil (lower B r n)]) ω := by
    rw [← sum_add_distrib]
    refine sum_congr rfl fun n hn => ?_
    have hn' := lt_of_lt_of_le (mem_range.mp hn) ht
    have hl := B.start_le.mp (Nat.le_add_right (B.start r) n)
    have hu : B.tick (B.start r + n) < 3 ^ (r+1) := by
      rw [← not_le, ← B.start_le]
      omega
    have he : Nat.log 3 (B.tick (B.start r + n)) = r :=
      (Nat.log_eq_iff (Or.inr ⟨by norm_num, (lt_of_lt_of_le (by positivity) hl).ne'⟩)).mpr ⟨hl,hu⟩
    unfold stitched centered netZ
    rw [sub_add_cancel, he, agree B hc (by omega) hl hu]
  have hmean : ‖∑ n ∈ range t, (law[netZ B H r k n | Gfil (lower B r n)]) ω‖ ≤
      ε / 2 * (3 : ℝ) ^ r := by
    unfold Mesh.starts at h2
    rw [Phase83ShellAssembly.shellStarts_eq, sum_Ico_eq_sum_range] at h2
    refine (norm_sum_le _ _).trans ((sum_le_sum_of_subset_of_nonneg
      (range_mono ht) (fun _ _ _ => norm_nonneg _)).trans ?_)
    exact (sum_le_sum fun n _ => hb r k n hr hv).trans h2
  unfold Mesh.start at hsplit
  rw [hsplit]
  refine (norm_add_le _ _).trans ((add_le_add (h1 k t ht').le hmean).trans ?_)
  linarith

theorem term_le {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c) (ω : Om) (m : ℕ) :
    ‖term c ω m‖ ≤ (H : ℝ) * aval m := by
  have h := aval_nonneg m
  unfold term
  split
  · rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg h]
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast hc (label ω m)) h
  · rw [norm_zero]
    positivity

theorem summable_term {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c) (ω : Om) :
    Summable (term c ω) := by
  refine Summable.of_norm_bounded (g := fun m : ℕ => (H : ℝ) * (2 * (1 / 3 : ℝ) ^ m))
    (((summable_geometric_of_lt_one (by norm_num : (0 : ℝ) ≤ 1 / 3)
      (by norm_num)).mul_left 2).mul_left (H : ℝ)) fun m => ?_
  refine (term_le hc ω m).trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · simp [aval]
  · simpa using aval_le_geom (u := 0) (m := m) (by omega)

theorem tail {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c) (u : ℕ) (ω : Om) :
    |series c ω - partialSum c u ω| ≤ (H : ℝ) * (1 / (((u : ℝ) + 1) * 3 ^ u)) := by
  have hs := summable_term hc ω
  have h1 := hs.sum_add_tsum_nat_add (u + 1)
  have h2 : series c ω - partialSum c u ω = ∑' k, term c ω (k + (u + 1)) := by
    unfold series partialSum
    linarith
  rw [h2, ← Real.norm_eq_abs]
  have hg : Summable fun k : ℕ => 2 / ((u : ℝ) + 1) * (1 / 3 : ℝ) ^ (k + (u + 1)) := by
    have := (summable_geometric_of_lt_one (by norm_num : (0 : ℝ) ≤ 1 / 3) (by norm_num)).mul_left
      (2 / ((u : ℝ) + 1) * (1 / 3 : ℝ) ^ (u + 1))
    refine this.congr fun k => ?_
    rw [pow_add]; ring

  have ht := hs.comp_injective (add_left_injective (u + 1))
  refine (norm_tsum_le_tsum_norm ht.norm).trans ((ht.norm.tsum_le_tsum
    (fun k => (term_le hc ω _).trans (mul_le_mul_of_nonneg_left
      (aval_le_geom (u := u) (m := k + (u + 1)) (by omega)) (Nat.cast_nonneg H)))
    (hg.mul_left (H : ℝ))).trans ?_)
  rw [tsum_mul_left]
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg H)
  apply le_of_eq
  have : ∀ k : ℕ, 2 / ((u : ℝ) + 1) * (1 / 3 : ℝ) ^ (k + (u + 1)) =
      (2 / ((u : ℝ) + 1) * (1 / 3 : ℝ) ^ (u + 1)) * (1 / 3 : ℝ) ^ k := by
    intro k; rw [pow_add]; ring
  simp_rw [this]
  rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
  have h3 : (0 : ℝ) < 3 ^ u := by positivity
  have hu0 : (0 : ℝ) < (u : ℝ) + 1 := by positivity
  rw [pow_succ, one_div, inv_pow]
  field_simp
  ring

/-- The observation clock costs at most one extra factor of three. -/
theorem pat_tail {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c) {r s : ℕ} (hr : 4 ≤ r) (hs1 : 3 ^ r ≤ B.tick s) (ω : Om) :
    ‖phase ((B.b : ℝ) ^ s * series c ω) - obs B c r s ω‖ ≤
      (H : ℝ) * 36 * Real.pi / (3 : ℝ) ^ Kc r := by
  obtain ⟨h1, h2, -⟩ := uc_facts hr hs1
  unfold obs pat_Zt
  refine (phase_sub_le _ _).trans ?_
  have ht := tail hc (uc r (B.tick s)) ω
  rw [← mul_sub, abs_mul, abs_of_nonneg (pow_nonneg (by positivity : (0 : ℝ) ≤ B.b) s)]
  set u := uc r (B.tick s) with hu
  have hu0 : (0 : ℝ) < (u : ℝ) + 1 := by positivity
  have h3u : (0 : ℝ) < 3 ^ u := by positivity
  have h3K : (0 : ℝ) < 3 ^ Kc r := by positivity
  have hA : (3 : ℝ) ^ B.tick s * 3 ^ Kc r ≤ 3 ^ u * (3 * 3 ^ r) := by
    calc (3 : ℝ) ^ B.tick s * 3 ^ Kc r = 3 ^ (B.tick s + Kc r) := (pow_add _ _ _).symm
      _ ≤ 3 ^ (u + (r + 1)) := pow_le_pow_right₀ (by norm_num) h2
      _ = 3 ^ u * (3 * 3 ^ r) := by ring
  have hB : (3 : ℝ) ^ r ≤ 2 * ((u : ℝ) + 1) := by exact_mod_cast h1
  have key : (3 : ℝ) ^ B.tick s * (1 / (((u : ℝ) + 1) * 3 ^ u)) ≤ 6 / 3 ^ Kc r := by
    rw [mul_one_div, div_le_div_iff₀ (by positivity) h3K]
    calc (3 : ℝ) ^ B.tick s * 3 ^ Kc r ≤ 3 ^ u * (3 * 3 ^ r) := hA
      _ ≤ 3 ^ u * (3 * (2 * ((u : ℝ) + 1))) := by gcongr
      _ = 6 * (((u : ℝ) + 1) * 3 ^ u) := by ring

  calc
    _ ≤ 2 * Real.pi * ((3 ^ B.tick s * 3) * ((H : ℝ) * (1 / (((u : ℝ) + 1) * 3 ^ u)))) := by
      gcongr
      exact B.power_le s
    _ = 2 * Real.pi * (3 * (H : ℝ) * (3 ^ B.tick s * (1 / (((u : ℝ) + 1) * 3 ^ u)))) := by ring
    _ ≤ 2 * Real.pi * (3 * (H : ℝ) * (6 / 3 ^ Kc r)) := by gcongr
    _ = _ := by ring

theorem pat_tail_tendsto {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c) (ω : Om) :
    Tendsto (fun n : ℕ => ‖phase ((B.b : ℝ) ^ n * series c ω) - stitched B c n ω‖) atTop (𝓝 0) := by
  have hlog : Tendsto (fun n : ℕ => Nat.log 3 (B.tick n)) atTop atTop := by
    refine Filter.tendsto_atTop_atTop.mpr fun b => ⟨B.start b, fun n hn => ?_⟩
    exact Nat.le_log_of_pow_le (by norm_num) (B.start_le.mp hn)
  have hK : Tendsto (fun n : ℕ => Kc (Nat.log 3 (B.tick n))) atTop atTop := tendsto_Kc.comp hlog
  have hpow : Tendsto (fun k : ℕ => (3 : ℝ) ^ k) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have hg : Tendsto (fun n : ℕ => (H : ℝ) * 36 * Real.pi / (3 : ℝ) ^ Kc (Nat.log 3 (B.tick n))) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (hpow.comp hK)
  refine squeeze_zero' (Filter.Eventually.of_forall fun n => norm_nonneg _) ?_ hg
  filter_upwards [Filter.eventually_ge_atTop (B.start 4)] with n hn
  have h4 := B.start_le.mp hn
  have hn0 : B.tick n ≠ 0 := by omega
  have hr4 : 4 ≤ Nat.log 3 (B.tick n) := Nat.le_log_of_pow_le (by norm_num) h4
  exact pat_tail B hc hr4 (Nat.pow_log_le_self 3 hn0) ω

/-- Deterministic transfer for any selected outcome satisfying the truncated limit. -/
theorem transfer {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c) (ω : Om)
    (h1 : Tendsto (fun M : ℕ => (M : ℂ)⁻¹ * ∑ n ∈ Finset.range M, stitched B c n ω) atTop (𝓝 0)) :
    Tendsto (mean (fun n => phase ((B.b : ℝ) ^ n * series c ω))) atTop (𝓝 0) := by
  have hc := (pat_tail_tendsto B hc ω).cesaro
  have h2 : Tendsto (fun M : ℕ => (M : ℂ)⁻¹ *
      ∑ n ∈ Finset.range M, (phase ((B.b : ℝ) ^ n * series c ω) - stitched B c n ω)) atTop (𝓝 0) := by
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

theorem series_mul (D : ℤ) (c : ℕ → ℤ) (ω : Om) :
    series (fun i => D * c i) ω = D * series c ω := by
  unfold series
  rw [← tsum_mul_left]
  exact tsum_congr fun m => by simp [term,mul_assoc]

theorem bounded_mul {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c) (D : ℤ) :
    bounded (D.natAbs * H) (fun i => D * c i) := by
  intro i
  rw [abs_mul, Nat.cast_mul, Int.natCast_natAbs]
  exact mul_le_mul_of_nonneg_left (hc i) (abs_nonneg _)

/-- The pathwise input required of a deterministic selector. Only the scaled
patterns of interest need to satisfy the all-prefix limit. -/
theorem normal_of_truncated (hb : 2 ≤ B.b) {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c)
    (ω : Om) (h : ∀ D : ℤ, D ≠ 0 → Tendsto (fun M : ℕ => (M : ℂ)⁻¹ *
      ∑ n ∈ range M, stitched B (fun i => D * c i) n ω) atTop (𝓝 0)) :
    NormalIn B.b (series c ω) := by
  apply normal_of_fourier hb
  intro D hD
  have ht := transfer B (bounded_mul hc D) ω (h D hD)
  simp only [series_mul] at ht
  simpa only [mul_left_comm (D : ℝ)] using ht

/-- One event for every bound, every pattern chosen after sampling and all characters. -/
theorem ae_mesh (hb : 2 ≤ B.b) :
    ∀ᵐ ω ∂law, ∀ H : ℕ, ∀ c : ℕ → ℤ, bounded H c → (∃ i j, c i ≠ c j) →
      NormalIn B.b (series c ω) := by
  filter_upwards [ae_all_iff.mpr (ae_truncated B)] with ω hω H c hc hv
  refine normal_of_truncated B hb hc ω fun D hD => ?_
  obtain ⟨i,j,hij⟩ := hv
  exact hω _ _ (bounded_mul hc D) ⟨i,j,fun he => hij (mul_left_cancel₀ hD he)⟩

/-- Absolute normality simultaneously for all bounded nonconstant integer patterns. -/
theorem ae_patterns :
    ∀ᵐ ω ∂law, ∀ b : ℕ, 2 ≤ b → ∀ H : ℕ, ∀ c : ℕ → ℤ, bounded H c →
      (∃ i j, c i ≠ c j) → NormalIn b (series c ω) := by
  rw [ae_all_iff]
  intro b
  by_cases hb : 2 ≤ b
  · filter_upwards [ae_mesh (radix b hb) hb] with ω hω _
    exact hω
  · exact Eventually.of_forall fun _ h => (hb h).elim

/-- All nonempty proper unions, including unions chosen after sampling. -/
theorem ae_proper_unions :
    ∀ᵐ ω ∂law, ∀ b : ℕ, 2 ≤ b → ∀ S : Set ℕ, S.Nonempty → Sᶜ.Nonempty →
      NormalIn b (series (S.indicator (fun _ => (1 : ℤ))) ω) := by
  filter_upwards [ae_patterns] with ω hω b hb S hS hSc
  obtain ⟨i,hi⟩ := hS
  obtain ⟨j,hj⟩ := hSc
  change j ∉ S at hj
  refine hω b hb 1 _ (fun k => ?_) ⟨i,j,?_⟩
  · by_cases hk : k ∈ S <;> simp [hk]
  · simp [hi,hj]

def singleLabel (i j : ℕ) : ℤ := if j = i then 1 else 0

theorem ae_all_labels :
    ∀ᵐ ω ∂law, ∀ b : ℕ, 2 ≤ b → ∀ i : ℕ, NormalIn b (series (singleLabel i) ω) := by
  filter_upwards [ae_patterns] with ω hω b hb i
  exact hω b hb 1 _ (fun j => by simp [singleLabel]; split <;> simp)
    ⟨i,i+1,by simp [singleLabel]⟩

/-- Every odd index outside a full block is in the deterministic remainder. -/
theorem rem_of_not_full {m : ℕ} (ho : m % 2 = 1) (hn : ¬full m) :
    remIdx (Nat.log 3 m) ≤ m := by
  let r := Nat.log 3 m
  have hl : 3 ^ r ≤ m := Nat.pow_log_le_self 3 (by omega)
  have hod := odd_pow3 r
  by_contra! h
  change m < remIdx r at h
  unfold remIdx at h
  let k := (m - 3 ^ r) / 2
  have hk : k < wc r * qc r := by unfold k; omega
  have hp : k / wc r < qc r := by
    rw [Nat.div_lt_iff_lt_mul (wc_pos r),mul_comm]
    exact hk
  apply hn
  refine ⟨⟨(r,k / wc r), ⟨k % wc r,Nat.mod_lt _ (wc_pos r)⟩⟩,hp,?_⟩
  simp only [idx,slotIdx,Nat.div_add_mod]
  unfold k
  omega

theorem label_zero_iff (ω : Om) (m : ℕ) :
    m ∈ D0 ω ↔ m % 2 = 1 ∧ label ω m = 0 := by
  constructor
  · rintro (⟨p,hp,rfl⟩|⟨r,hr,rfl⟩)
    · let π : Equiv.Perm (Fin (wc p.1)) := ω p
      let z : Fin (wc p.1) := ⟨0,wc_pos p.1⟩
      have e : slotOf (ω p) = (π z).val := by rw [slotOf,dite_eq_left (wc_pos _)]
      rw [e]
      refine ⟨by unfold slotIdx; have := odd_pow3 p.1; omega, ?_⟩
      have h := label_full ω (a := ⟨p,π z⟩) hp
      change label ω (slotIdx p (π z).val) = (π.symm (π z)).val at h
      rw [h,Equiv.symm_apply_apply]
    · refine ⟨by unfold remIdx; have := odd_pow3 r; omega, ?_⟩
      simpa using label_rem ω r 0 (by rw [mul_comm]; simpa using hr)
  · rintro ⟨ho,hz⟩
    by_cases hf : full m
    · obtain ⟨⟨p,t⟩,hp,rfl⟩ := hf
      rw [label_full ω hp] at hz
      let π : Equiv.Perm (Fin (wc p.1)) := ω p
      have he : π.symm t = ⟨0,wc_pos p.1⟩ := Fin.ext hz
      left
      refine ⟨p,hp,?_⟩
      rw [slotOf,dite_eq_left (wc_pos p.1),← he]
      change slotIdx p (π (π.symm t)).val = _
      rw [Equiv.apply_symm_apply]
      rfl
    · have h := rem_of_not_full ho hf
      rw [label,dite_eq_right hf] at hz
      let r := Nat.log 3 m
      have hu : m < 3 ^ (r+1) := Nat.lt_pow_succ_log_self (by norm_num) _
      have hodd : remIdx r % 2 = 1 := by unfold remIdx; have := odd_pow3 r; omega
      change remIdx r ≤ m at h
      change (m - remIdx r) / 2 = 0 at hz
      have he : remIdx r = m := by omega
      right
      refine ⟨r,?_,he⟩
      rw [mul_comm]
      rw [pow3_succ] at hu
      unfold remIdx at he
      omega

theorem series_zero (ω : Om) : series (singleLabel 0) ω = Ureal ω := by
  apply tsum_congr
  intro m
  simp only [term, singleLabel, tauC, label_zero_iff]
  split_ifs <;> simp_all

theorem ae_absolute_Ureal : ∀ᵐ ω ∂law, ∀ b : ℕ, 2 ≤ b → NormalIn b (Ureal ω) := by
  filter_upwards [ae_all_labels] with ω hω b hb
  rw [← series_zero]
  exact hω b hb 0

end NormalityChecker.Phase85Patterns
