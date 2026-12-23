module

public import NormalityChecker.Phase86DetNormal
public import Mathlib.Analysis.Calculus.MeanValue

/-! Pathwise nonlinear estimates for the cube-root schedule. No law on labels is used. -/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase87Nonlinear
open Phase83ShellAssembly Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase85Deterministic Phase86Det

noncomputable section
open scoped Classical

abbrev BoxVec (d : ℕ) := Fin d → ℝ
variable {d H : ℕ} {c : Fin d → ℕ → ℤ}

def partialVec (l : ℕ → ℕ) (a : Fin d → ℕ → ℤ) (u : ℕ) : BoxVec d :=
  fun i => through l (a i) u

def fullVec (l : ℕ → ℕ) (a : Fin d → ℕ → ℤ) : BoxVec d :=
  fun i => value l (a i)

def lower (B : Mesh) (r n : ℕ) := Bc r (B.tick n) - 2 * K r

variable (l : ℕ → ℕ)

theorem tail (hc : ∀ i, bounded H (c i)) (u : ℕ) :
    ‖fullVec l c - partialVec l c u‖ ≤ (H : ℝ) / ((u + 1 : ℝ) * 3 ^ u) := by
  apply (pi_norm_le_iff_of_nonneg (by positivity)).mpr
  intro i
  rw [Real.norm_eq_abs]
  exact value_tail l (hc i) u

theorem in_box (hc : ∀ i, bounded H (c i)) (u : ℕ) :
    ‖fullVec l c‖ ≤ (H : ℝ) ∧ ‖partialVec l c u‖ ≤ (H : ℝ) := by
  constructor
  · have he : partialVec l c 0 = 0 := by ext; simp [partialVec, through, oddTerm]
    simpa [he] using tail l hc 0
  apply (pi_norm_le_iff_of_nonneg (by positivity)).mpr
  intro i
  let a : ℕ → ℤ := fun _ => H
  have ha : bounded H a := fun _ => by simp [a]
  have hp (m : ℕ) : 0 ≤ oddTerm l a m := by
    have := aval_nonneg m
    unfold oddTerm a
    split <;> positivity
  have hv : |value l a| ≤ (H : ℝ) := by simpa [through, oddTerm] using value_tail l ha 0
  refine (norm_sum_le (range (u+1)) (oddTerm l (c i))).trans ?_
  refine le_trans (b := ∑ m ∈ range (u+1), oddTerm l a m) (sum_le_sum fun m _ => ?_) ?_
  · by_cases hm : m % 2 = 1
    · simpa [oddTerm, hm, a] using oddTerm_le l (hc i) m
    · simp [oddTerm, hm]
  exact ((summable_oddTerm l ha).sum_le_tsum _ (fun m _ => hp m)).trans
    ((le_abs_self _).trans hv)

private theorem near_past (hc : ∀ i, bounded H (c i)) {r u : ℕ} (hu : 3^r ≤ u) :
    ‖partialVec l c u - partialVec l c (3^r - 1)‖ ≤
      2 * H / (3 : ℝ) ^ (3^r - 1 : ℕ) := by
  have h (v : ℕ) (hv : 3^r - 1 ≤ v) :
      ‖fullVec l c - partialVec l c v‖ ≤ (H : ℝ) / 3 ^ (3^r - 1 : ℕ) := by
    refine (tail l hc v).trans (div_le_div_of_nonneg_left (by positivity) (by positivity) ?_)
    exact (pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 3) hv).trans
      (le_mul_of_one_le_left (by positivity) (by simp))
  rw [← sub_sub_sub_cancel_left (partialVec l c (3^r-1)) (partialVec l c u)
    (fullVec l c)]
  exact (norm_sub_le _ _).trans ((add_le_add (h _ le_rfl) (h u (by omega))).trans_eq (by ring))

variable (B : Mesh)

private theorem scaled_tail (hc : ∀ i, bounded H (c i)) {r n u j k : ℕ}
    (hu : 3^r ≤ u) (he : B.tick n + k ≤ u + (r + 1) + j) :
    (B.b : ℝ)^n * ‖fullVec l c - partialVec l c u‖ ≤ 9 * H * 3 ^ j / 3 ^ k := by
  have hp : (B.b : ℝ)^n * 3 ^ k ≤ 9 * (((u : ℝ) + 1) * 3 ^ u) * 3 ^ j := by
    have hu' : (3 : ℝ)^r ≤ (u : ℝ) + 1 := by exact_mod_cast hu.trans (Nat.le_succ u)
    calc
      _ ≤ (3 ^ B.tick n * 3) * 3 ^ k :=
        mul_le_mul_of_nonneg_right (B.power_le n) (by positivity)
      _ = 3 ^ (B.tick n + k) * 3 := by rw [pow_add]; ring
      _ ≤ 3 ^ (u + (r + 1) + j) * 3 := by gcongr; norm_num
      _ = 9 * (3 ^ r * 3 ^ u) * 3 ^ j := by ring
      _ ≤ _ := by gcongr
  refine (mul_le_mul_of_nonneg_left (tail l hc u) (by positivity : 0 ≤ (B.b : ℝ)^n)).trans ?_
  rw [← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith only [mul_le_mul_of_nonneg_right hp (Nat.cast_nonneg (α := ℝ) H)]

theorem cut_bounds (hc : ∀ i, bounded H (c i)) {r n : ℕ} (hn : retained B r n) :
    (B.b : ℝ)^n * ‖fullVec l c - partialVec l c (upper B r n)‖ ≤ 9 * H / 3 ^ K r ∧
    (B.b : ℝ)^n * ‖partialVec l c (upper B r n) - partialVec l c (lower B r n)‖ ≤
      18 * H * 3 ^ (2 * K r) := by
  have hl := hn.1
  unfold Bc at hl
  have hu : 3^r ≤ upper B r n := by unfold upper Bc; omega
  constructor
  · simpa using scaled_tail l B hc (n := n) (j := 0) (k := K r) hu (by unfold upper Bc; omega)
  have h (u : ℕ) (h₁ : 3^r ≤ u) (h₂ : lower B r n ≤ u) :
      (B.b : ℝ)^n * ‖fullVec l c - partialVec l c u‖ ≤ 9 * H * 3 ^ (2 * K r) := by
    unfold lower Bc at h₂
    simpa using scaled_tail l B hc (n := n) (j := 2 * K r) (k := 0) h₁ (by omega)
  rw [← sub_sub_sub_cancel_left (partialVec l c (lower B r n)) (partialVec l c (upper B r n))
    (fullVec l c)]
  refine (mul_le_mul_of_nonneg_left (norm_sub_le _ _)
    (by positivity : 0 ≤ (B.b : ℝ)^n)).trans ?_
  rw [mul_add]
  exact (add_le_add (h _ (by unfold lower Bc; omega) le_rfl)
    (h _ hu (by unfold lower upper; omega))).trans_eq (by ring)

/-- Derivative bounds on the closed sup-norm box, with a Lipschitz gradient. -/
structure Bounds (H : ℕ) (f : BoxVec d → ℝ) (g : BoxVec d → BoxVec d →L[ℝ] ℝ)
    (G T : ℝ) : Prop where
  Gnn : 0 ≤ G
  Tnn : 0 ≤ T
  deriv : ∀ x, ‖x‖ ≤ (H : ℝ) → HasFDerivAt f (g x) x
  size : ∀ x, ‖x‖ ≤ (H : ℝ) → ‖g x‖ ≤ G
  lip : ∀ x y, ‖x‖ ≤ (H : ℝ) → ‖y‖ ≤ (H : ℝ) → ‖g x - g y‖ ≤ T * ‖x - y‖

variable {f : BoxVec d → ℝ} {g : BoxVec d → BoxVec d →L[ℝ] ℝ} {G T : ℝ}

theorem of_second_derivative (hG : 0 ≤ G) (hT : 0 ≤ T)
    (hf : ∀ x, ‖x‖ ≤ (H : ℝ) → HasFDerivAt f (g x) x)
    (hg : ∀ x, ‖x‖ ≤ (H : ℝ) → ‖g x‖ ≤ G)
    (h₂ : ∀ x, ‖x‖ ≤ (H : ℝ) → DifferentiableAt ℝ g x ∧ ‖fderiv ℝ g x‖ ≤ T) :
    Bounds H f g G T := by
  refine ⟨hG, hT, hf, hg, fun x y hx hy => ?_⟩
  have mem (z : BoxVec d) : z ∈ Metric.closedBall 0 (H : ℝ) ↔ ‖z‖ ≤ (H : ℝ) := by
    simp [Metric.mem_closedBall]
  exact (convex_closedBall (0 : BoxVec d) (H : ℝ)).norm_image_sub_le_of_norm_fderiv_le
    (fun z hz => (h₂ z ((mem z).mp hz)).1) (fun z hz => (h₂ z ((mem z).mp hz)).2)
    ((mem y).mpr hy) ((mem x).mpr hx)

def frozen (a : Fin d → ℕ → ℤ) (F : BoxVec d → ℝ) (D : BoxVec d → BoxVec d →L[ℝ] ℝ)
    (r n : ℕ) : ℝ :=
  F (partialVec l a (lower B r n)) +
    D (partialVec l a (3^r-1)) (partialVec l a (upper B r n) - partialVec l a (lower B r n))

/-- Error in turns, before using the Lipschitz constant of the character. -/
theorem scaled_remainder (hc : ∀ i, bounded H (c i)) (hf : Bounds H f g G T)
    (h : ℤ) {r n : ℕ} (hn : retained B r n) :
    |(h : ℝ) * (B.b : ℝ)^n * (f (partialVec l c (upper B r n)) - frozen l B c f g r n)| ≤
      |(h : ℝ)| * 36 * T * H ^ 2 * 3 ^ (2 * K r) / 3 ^ (3^r - 1 : ℕ) := by
  let R := partialVec l c (3^r - 1)
  let L := partialVec l c (lower B r n)
  let U := partialVec l c (upper B r n)
  let δ := 2 * (H : ℝ) / (3 : ℝ) ^ (3^r - 1 : ℕ)
  let S := Metric.closedBall (0 : BoxVec d) (H : ℝ) ∩ Metric.closedBall R δ
  have hm (x : BoxVec d) : x ∈ S ↔ ‖x‖ ≤ (H : ℝ) ∧ ‖x - R‖ ≤ δ := by
    simp [S, Metric.mem_closedBall, dist_eq_norm]
  have hT := hf.Tnn
  have hL : L ∈ S := (hm _).mpr ⟨(in_box l hc _).2,
    near_past l hc (by have := hn.1; unfold lower; omega)⟩
  have hU : U ∈ S := (hm _).mpr ⟨(in_box l hc _).2,
    near_past l hc (by have := hn.1; unfold upper; omega)⟩
  have hs : Convex ℝ S := (convex_closedBall _ _).inter (convex_closedBall _ _)
  have he : ‖f U - f L - g R (U - L)‖ ≤ T * δ * ‖U - L‖ :=
    hs.norm_image_sub_le_of_norm_hasFDerivWithin_le'
      (fun x hx => (hf.deriv x ((hm x).mp hx).1).hasFDerivWithinAt)
      (fun x hx => (hf.lip x R ((hm x).mp hx).1 (in_box l hc _).2).trans
        (mul_le_mul_of_nonneg_left ((hm x).mp hx).2 hT)) hL hU
  rw [Real.norm_eq_abs, ← sub_add_eq_sub_sub] at he
  rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ)^n)]
  refine (mul_le_mul_of_nonneg_left he (by positivity : 0 ≤ |(h : ℝ)| * (B.b : ℝ)^n)).trans ?_
  calc
    _ = |(h : ℝ)| * (T * δ) * ((B.b : ℝ)^n * ‖U - L‖) := by ring
    _ ≤ |(h : ℝ)| * (T * δ) * (18 * H * 3 ^ (2 * K r)) :=
      mul_le_mul_of_nonneg_left (cut_bounds l B hc hn).2 (by unfold δ; positivity)
    _ = _ := by unfold δ; ring


def cost (H : ℕ) (G T : ℝ) (h : ℤ) (r : ℕ) :=
  2 * Real.pi * |(h : ℝ)| * (9 * G * H + 36 * T * H ^ 2) / 3 ^ K r

/-- Both the finite observation and the infinite series admit the same approximation.
    The observation can be chosen separately at every start. -/
theorem phase_error (hc : ∀ i, bounded H (c i)) (hf : Bounds H f g G T)
    (h : ℤ) {r n : ℕ} (hr : 12 ≤ r) (hn : retained B r n)
    {x : BoxVec d} (hx : x = fullVec l c ∨ x = partialVec l c (upper B r n)) :
    ‖phase ((h : ℝ) * (B.b : ℝ)^n * f x) -
      phase ((h : ℝ) * (B.b : ℝ)^n * frozen l B c f g r n)‖ ≤ cost H G T h r := by
  let U := partialVec l c (upper B r n)
  have hG := hf.Gnn
  have hT := hf.Tnn
  have htr : |(h : ℝ) * (B.b : ℝ)^n * (f x - f U)| ≤ |(h : ℝ)| * 9 * G * H / 3 ^ K r := by
    rcases hx with rfl | rfl
    · have hm (z : BoxVec d) : z ∈ Metric.closedBall 0 (H : ℝ) ↔ ‖z‖ ≤ (H : ℝ) := by
        simp [Metric.mem_closedBall]
      have hd : ‖f (fullVec l c) - f U‖ ≤ G * ‖fullVec l c - U‖ :=
        (convex_closedBall (0 : BoxVec d) (H : ℝ)).norm_image_sub_le_of_norm_hasFDerivWithin_le
          (fun z hz => (hf.deriv z ((hm z).mp hz)).hasFDerivWithinAt)
          (fun z hz => hf.size z ((hm z).mp hz)) ((hm U).mpr (in_box l hc _).2)
          ((hm _).mpr (in_box l hc 0).1)
      rw [Real.norm_eq_abs] at hd
      rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ)^n)]
      calc
        _ ≤ |(h : ℝ)| * (B.b : ℝ)^n * (G * ‖fullVec l c - U‖) := by gcongr
        _ = |(h : ℝ)| * G * ((B.b : ℝ)^n * ‖fullVec l c - U‖) := by ring
        _ ≤ |(h : ℝ)| * G * (9 * H / 3 ^ K r) :=
          mul_le_mul_of_nonneg_left (cut_bounds l B hc hn).1 (by positivity)
        _ = _ := by ring
    · rw [show partialVec l c (upper B r n) = U from rfl, sub_self, mul_zero, abs_zero]
      positivity
  have hp : (3 : ℝ) ^ (2 * K r) * 3 ^ K r ≤ 3 ^ (3^r - 1 : ℕ) := by
    rw [← pow_add]
    have hN : r < 3 ^ r := Nat.lt_pow_self (by decide)
    have := four_K_le hr
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  have hrem := scaled_remainder l B hc hf h hn
  have hrem' : |(h : ℝ) * (B.b : ℝ)^n * (f U - frozen l B c f g r n)| ≤
      |(h : ℝ)| * 36 * T * H ^ 2 / 3 ^ K r := by
    refine hrem.trans ?_
    rw [div_le_div_iff₀ (by positivity) (by positivity), mul_assoc]
    exact mul_le_mul_of_nonneg_left hp (by positivity)
  refine (phase_sub_le _ _).trans ?_
  rw [← mul_sub, ← sub_add_sub_cancel (f x) (f U) (frozen l B c f g r n), mul_add]
  exact (mul_le_mul_of_nonneg_left ((abs_add_le _ _).trans (add_le_add htr hrem'))
    (by positivity : 0 ≤ 2 * Real.pi)).trans_eq (by unfold cost; ring)

theorem cost_tendsto (H : ℕ) (G T : ℝ) (h : ℤ) : Tendsto (cost H G T h) atTop (𝓝 0) := by
  have hp : Tendsto (fun k : ℕ => (3 : ℝ) ^ k) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  exact tendsto_const_nhds.div_atTop (hp.comp K_tendsto)

/-- Sum of absolute errors, uniform even in the completions and subsets of retained starts. -/
theorem prefix_bound (hc : ∀ i, bounded H (c i)) (hf : Bounds H f g G T)
    (h : ℤ) {r : ℕ} (hr : 12 ≤ r) {S : Finset ℕ} (hS : S ⊆ B.starts r)
    (p : ℕ → ℕ → ℕ) (x : ℕ → BoxVec d)
    (hx : ∀ n ∈ S, retained B r n →
      x n = fullVec (p n) c ∨ x n = partialVec (p n) c (upper B r n)) :
    (∑ n ∈ S with retained B r n, ‖phase ((h : ℝ) * (B.b : ℝ)^n * f (x n)) -
      phase ((h : ℝ) * (B.b : ℝ)^n * frozen (p n) B c f g r n)‖) ≤
      5 * cost H G T h r * 3 ^ r := by
  have hN : (1 : ℝ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
  have hk : ((S.filter (retained B r)).card : ℝ) ≤ 5 * 3 ^ r :=
    (Nat.cast_le.mpr ((card_filter_le _ _).trans (card_le_card hS))).trans
      ((card_shellStarts_le B.ha hN).trans (by linarith))
  have := hf.Gnn
  have ht := hf.Tnn
  refine (sum_le_card_nsmul _ _ _ fun n hn => phase_error (p n) B hc hf h hr
    (mem_filter.mp hn).2 (hx n (mem_filter.mp hn).1 (mem_filter.mp hn).2)).trans ?_
  rw [nsmul_eq_mul]
  exact (mul_le_mul_of_nonneg_right hk
    (by unfold cost; positivity : 0 ≤ cost H G T h r)).trans_eq (by ring)


theorem prefix_vanish (hc : ∀ i, bounded H (c i)) (hf : Bounds H f g G T)
    (h : ℤ) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∀ S ⊆ B.starts r, ∀ (p : ℕ → ℕ → ℕ) (x : ℕ → BoxVec d),
    (∀ n ∈ S, retained B r n →
      x n = fullVec (p n) c ∨ x n = partialVec (p n) c (upper B r n)) →
    (∑ n ∈ S with retained B r n, ‖phase ((h : ℝ) * (B.b : ℝ)^n * f (x n)) -
      phase ((h : ℝ) * (B.b : ℝ)^n * frozen (p n) B c f g r n)‖) ≤ ε * 3 ^ r := by
  filter_upwards [eventually_ge_atTop 12, (cost_tendsto H G T h).eventually
    (gt_mem_nhds (show 0 < ε / 5 by positivity))] with r hr he S hS p x hx
  exact (prefix_bound B hc hf h hr hS p x hx).trans
    (mul_le_mul_of_nonneg_right (by linarith [show cost H G T h r < ε / 5 from he]) (by positivity))

/-- Only cancellation of the uncentered frozen characters is assumed. -/
theorem normal_of_frozen (hb : 2 ≤ B.b) (hc : ∀ i, bounded H (c i)) (hf : Bounds H f g G T)
    (hp : ∀ h : ℤ, h ≠ 0 → ∀ ε : ℝ, 0 < ε → ∀ᶠ r : ℕ in atTop,
      ∀ M ∈ Icc (B.start r) (B.start (r + 1)),
      ‖∑ n ∈ Ico (B.start r) M with retained B r n,
        phase ((h : ℝ) * (B.b : ℝ)^n * frozen l B c f g r n)‖ ≤ ε * 3 ^ r) :
    NormalIn B.b (f (fullVec l c)) := by
  apply normal_of_fourier hb
  intro h hh
  unfold mean
  simp only [div_eq_inv_mul]
  apply tendsto_prefix_avg_of_shell_prefix_small B.pos
  intro ε hε
  have h3 : 0 < ε / 3 := by positivity
  obtain ⟨r₀, hr₀⟩ := eventually_atTop.1
    (((hp h hh _ h3).and (discarded_small B h3)).and (prefix_vanish B hc hf h h3))
  refine ⟨r₀, fun r hr t ht => ?_⟩
  obtain ⟨⟨hP, hD⟩, hE⟩ := hr₀ r hr
  have hmono : B.start r ≤ B.start (r+1) :=
    B.start_le.mpr ((Nat.pow_le_pow_right (by decide : 0 < 3) (Nat.le_succ r)).trans
      (B.start_le.mp le_rfl))
  change t ≤ B.start (r+1) - B.start r at ht
  let M := B.start r + t
  have hM : M ∈ Icc (B.start r) (B.start (r+1)) := mem_Icc.mpr (by unfold M; omega)
  let S := Ico (B.start r) M
  have hS : S ⊆ B.starts r := by
    rw [Mesh.starts, shellStarts_eq]
    exact Ico_subset_Ico le_rfl (mem_Icc.mp hM).2
  let F := fun n : ℕ => phase ((h : ℝ) * (B.b : ℝ)^n * f (fullVec l c))
  let A := fun n : ℕ => phase ((h : ℝ) * (B.b : ℝ)^n * frozen l B c f g r n)
  let V := S.filter (retained B r)
  let W := S.filter fun n => ¬retained B r n
  have he : ‖∑ n ∈ V, (F n - A n)‖ ≤ ε / 3 * 3 ^ r :=
    (norm_sum_le _ _).trans (hE S hS (fun _ => l) (fun _ => fullVec l c) (fun _ _ _ => Or.inl rfl))
  have hw : ‖∑ n ∈ W, F n‖ ≤ ε / 3 * 3 ^ r := by
    refine (norm_sum_le _ _).trans (le_trans ?_ (hD S hS))
    simp [W, F, norm_phase]
  have hsum : ‖∑ n ∈ S, F n‖ ≤ ε * 3 ^ r := by
    have eq : ∑ n ∈ S, F n = ((∑ n ∈ V, (F n - A n)) + ∑ n ∈ V, A n) + ∑ n ∈ W, F n := by
      rw [sum_sub_distrib, sub_add_cancel]
      exact (sum_filter_add_sum_filter_not S (retained B r) F).symm
    rw [eq]
    exact (norm_add_le _ _).trans ((add_le_add
      ((norm_add_le _ _).trans (add_le_add he (hP M hM))) hw).trans_eq (by ring))
  unfold S M at hsum
  rw [sum_Ico_eq_sum_range, Nat.add_sub_cancel_left] at hsum
  simpa only [F, Mesh.start, mul_assoc] using hsum

end
end NormalityChecker.Phase87Nonlinear
