module

public import NormalityChecker.Phase86DetGrid

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase86Det
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns

open Phase83ShellAssembly
open scoped Classical

variable (B : Mesh)

noncomputable def safeSet (r : ℕ) := safeStarts B.α ((3 : ℝ)^r) r (K r)
noncomputable def lo (r n : ℕ) := left r (B.tick n)
noncomputable def hi (r n : ℕ) := lo B r n + width r
noncomputable def mass (D : ℤ) (r n : ℕ) : ℝ :=
  if n ∈ safeSet B r then blockMean r B.α D (width r) (lo B r) (hi B r) n else 1

theorem safe_geom {r n : ℕ} (hn : n ∈ safeSet B r) :
    3^r + 2*K r ≤ Bc r (B.tick n) ∧ B.tick n < 3^(r+1) := by
  obtain ⟨hs,ha⟩ := mem_filter.mp hn
  refine ⟨?_, (B.mem_starts.mp hs).2⟩
  have ht : 3^r + r + 2*K r + 1 ≤ B.tick n := by
    have := B.pos
    rw [Mesh.tick, Nat.le_floor_iff (by positivity)]
    push_cast
    exact ha
  unfold Bc
  omega

theorem freq_cube (D : ℤ) : ∀ᶠ r : ℕ in atTop,
    |(D : ℝ)| * 9 ^ K r ≤ Real.sqrt ((3 : ℝ) ^ r) := by
  have ht : Tendsto (fun r : ℕ => (3 : ℝ) ^ K r) atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1 : ℝ) < 3)).comp K_tendsto
  filter_upwards [K_tendsto.eventually_ge_atTop 20, ht.eventually_ge_atTop |(D : ℝ)|] with r hr hd
  have h6 : 6 * K r ≤ r := by
    apply le_trans _ (large hr)
    nlinarith [Nat.mul_le_mul_right (K r ^ 2) hr]
  apply Real.le_sqrt_of_sq_le
  calc
    _ ≤ ((3 : ℝ) ^ K r * 9 ^ K r) ^ 2 := by gcongr
    _ = (3 : ℝ) ^ (6 * K r) := by
      rw [show (9 : ℝ) = 3 ^ 2 by norm_num, ← pow_mul, ← pow_add, ← pow_mul]
      congr 1
      ring
    _ ≤ (3 : ℝ) ^ r := pow_le_pow_right₀ (by norm_num) h6

theorem mesh_small (D : ℤ) (hD : D ≠ 0) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∑ n ∈ B.starts r, mass B D r n ≤ ε * (3 : ℝ) ^ r := by
  refine shell_total_eventually_small B.ha (K := K) (w := width) K_tendsto
    (eventually_atTop.mpr ⟨12, fun _ hr => four_K_le hr⟩)
    (Eventually.of_forall wpos) (Eventually.of_forall fun r => by
      have := wpos r
      unfold width at *
      omega)
    hD (freq_cube D) (lo B) (hi B) ?_ (mass B D) ?_ ?_ hε
  · refine Eventually.of_forall fun r n hn => ?_
    obtain ⟨hl,hu⟩ := safe_geom B hn
    exact ⟨rfl, (geometry hl hu).2.2.1⟩
  · exact Eventually.of_forall fun r n hn => by simp [mass,safeSet,hn]
  · exact Eventually.of_forall fun r n _ hn => by simp [mass,safeSet,hn]

theorem slot_match (D : ℤ) {r n : ℕ} (hn : n ∈ safeSet B r)
    {t : ℕ} (ht : t < width r) :
    let m := slotValue r (B.α * n) (lo B r n + (width r - 1 - t))
    phase (2 * (D : ℝ) * (3 : ℝ) ^ (B.α * n - m) / m) =
      phase ((D : ℝ) * ((B.b : ℝ) ^ n * aval (place r (pivot r (B.tick n)) t))) := by
  obtain ⟨hl,hu⟩ := safe_geom B hn
  have he : slotValue r (B.α * n) (lo B r n + (width r - 1 - t)) =
      (place r (pivot r (B.tick n)) t : ℝ) := by
    have hrs : r ≤ B.tick n := by
      have : r < 3^r := Nat.lt_pow_self (by decide)
      unfold Bc at hl
      omega
    have hnat := (geometry hl hu).2.2.2 t ht
    have h : (Bc r (B.tick n) : ℝ) = (place r (pivot r (B.tick n)) t : ℝ) +
        2*((lo B r n + (width r-1-t) : ℕ) : ℝ) + 1 := by unfold lo; exact_mod_cast hnat
    unfold slotValue
    rw [B.window hrs, windowBase_eq hrs]
    push_cast at h ⊢
    linarith
  dsimp only
  rw [he, Real.rpow_sub (by norm_num : (0 : ℝ) < 3), B.power, Real.rpow_natCast]
  congr 1
  unfold aval
  ring

theorem mesh_block (D : ℤ) {r n : ℕ} (hn : n ∈ safeSet B r) :
    ‖(width r : ℂ)⁻¹ * ∑ t ∈ range (width r), phase ((D : ℝ) * ((B.b : ℝ) ^ n *
      aval (place r (pivot r (B.tick n)) t)))‖ = mass B D r n := by
  rw [mass, ite_eq_left hn, blockMean, norm_mul, norm_inv, Complex.norm_natCast]
  congr 1
  have hba : hi B r n - lo B r n = width r := by unfold hi; omega
  rw [sum_Ico_eq_sum_range, hba]
  symm
  congr 1
  rw [← sum_range_reflect (fun k => phase (2 * (D : ℝ) * (3 : ℝ) ^ (B.α * n -
    slotValue r (B.α * n) (lo B r n + k)) / slotValue r (B.α * n) (lo B r n + k))) (width r)]
  exact sum_congr rfl fun _ ht => slot_match B D hn (mem_range.mp ht)

noncomputable def penalty (H r : ℕ) := Real.sqrt ((2 * H + 1 : ℝ) / width r)
noncomputable def majorant (H r n : ℕ) :=
  (∑ D ∈ insert 1 (freqs H), mass B D r n) + penalty H r

theorem single_mass {D : ℤ} {H : ℕ} (hD : D ∈ insert 1 (freqs H)) (r n : ℕ) :
    mass B D r n + penalty H r ≤ majorant B H r n := by
  apply add_le_add_left
  apply single_le_sum _ hD
  intro i _
  unfold mass blockMean
  split <;> positivity

theorem finite_mass (S : Finset ℤ) (hs : 0 ∉ S) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∑ n ∈ B.starts r, ∑ D ∈ S, mass B D r n ≤
      ε * (3 : ℝ) ^ r := by
  induction S using Finset.induction_on generalizing ε with
  | empty => exact Eventually.of_forall fun r => by simp; positivity
  | @insert a S ha ih =>
    simp only [mem_insert, not_or] at hs
    filter_upwards [ih hs.2 (half_pos hε),
      mesh_small B a (Ne.symm hs.1) (half_pos hε)] with r h1 h2
    simp only [sum_insert ha, sum_add_distrib]
    linarith

theorem majorant_small (H : ℕ) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∑ n ∈ B.starts r, majorant B H r n ≤ ε * (3 : ℝ) ^ r := by
  have ht : Tendsto (penalty H) atTop (𝓝 0) := by
    have h : Tendsto (fun r : ℕ => (2 * H + 1 : ℝ) / width r) atTop (𝓝 0) :=
      tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp wlim)
    unfold penalty
    simpa only [Real.sqrt_zero] using h.sqrt
  filter_upwards [finite_mass B (insert 1 (freqs H)) (by simp [freqs]) (half_pos hε),
    ht.eventually (gt_mem_nhds (show 0 < ε / 10 by positivity))] with r h1 h2
  unfold majorant
  rw [sum_add_distrib, sum_const, nsmul_eq_mul]
  have hp : (1 : ℝ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
  have h3 : ((B.starts r).card : ℝ) ≤ 5 * (3 : ℝ) ^ r :=
    (Phase83ShellAssembly.card_shellStarts_le B.ha hp).trans (by linarith)
  have h4 := mul_le_mul h3 h2.le (Real.sqrt_nonneg _) (by positivity)
  linarith


end NormalityChecker.Phase86Det
