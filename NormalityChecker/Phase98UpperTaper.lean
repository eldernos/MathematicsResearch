module

public import NormalityChecker.Phase95OrderIndex

/-!
# A real taper and the finite upper test

The inner trapezoid is compressed into [h, 1-h] before approximation. The tail
estimate counts successes outside the arc on a fixed orbit, without probabilistic
assumptions on the orbit. All parameters are chosen before the horizon and base.
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset MeasureTheory intervalIntegral
open scoped Topology
open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier

namespace NormalityChecker.Phase98Upper

-- The span-to-polynomial conversion in Phase94FourierLower is private.
private lemma span_fourier_rep {P : C(AddCircle (1 : ℝ), ℂ)}
    (hP : P ∈ Submodule.span ℂ (Set.range (fourier (T := (1 : ℝ))))) :
    ∃ (K : ℕ) (c : ℤ → ℂ), 1 ≤ K ∧
      ∀ x : ℝ, P ((x : ℝ) : AddCircle (1 : ℝ)) = trigPoly K c x := by
  induction hP using Submodule.span_induction with
  | mem f hf =>
    obtain ⟨h, rfl⟩ := hf
    let K : ℕ := max 1 h.natAbs
    have hK1 : 1 ≤ K := le_max_left 1 h.natAbs
    have hh_mem : h ∈ symFreqs K := by
      rw [mem_symFreqs_iff, Int.abs_eq_natAbs]
      exact_mod_cast le_max_right 1 h.natAbs
    refine ⟨K, fun m => if m = h then 1 else 0, hK1, fun x => ?_⟩
    unfold trigPoly
    rw [Finset.sum_eq_single h]
    · simp only [↓reduceIte, one_mul, fourier_coe_apply, phase]
      congr 1; push_cast; ring
    · intro m _ hne; simp [hne]
    · intro hnot; exact (hnot hh_mem).elim
  | zero =>
    refine ⟨1, fun _ => 0, le_rfl, fun x => ?_⟩
    simp [trigPoly]
  | add f₁ f₂ _ _ ih₁ ih₂ =>
    obtain ⟨K₁, c₁, hK₁, hf₁⟩ := ih₁
    obtain ⟨K₂, c₂, hK₂, hf₂⟩ := ih₂
    let K := max K₁ K₂
    refine ⟨K, fun m => padCoeffs K₁ c₁ m + padCoeffs K₂ c₂ m,
      hK₁.trans (le_max_left K₁ K₂), fun x => ?_⟩
    simp only [ContinuousMap.add_apply, hf₁ x, hf₂ x]
    rw [← trigPoly_padCoeffs_eq (le_max_left K₁ K₂) c₁ x,
        ← trigPoly_padCoeffs_eq (le_max_right K₁ K₂) c₂ x]
    unfold trigPoly
    rw [← sum_add_distrib]
    refine sum_congr rfl fun m _ => by ring
  | smul a f₁ _ ih₁ =>
    obtain ⟨K₁, c₁, hK₁, hf₁⟩ := ih₁
    refine ⟨K₁, fun m => a * c₁ m, hK₁, fun x => ?_⟩
    simp only [ContinuousMap.smul_apply, smul_eq_mul, hf₁ x]
    unfold trigPoly
    rw [mul_sum]
    refine sum_congr rfl fun m _ => by ring

private lemma approximate_real (G : C(AddCircle (1 : ℝ), ℝ)) {h : ℝ} (hh : 0 < h) :
    ∃ (K : ℕ) (c : ℤ → ℂ), 1 ≤ K ∧ (∀ y, (trigPoly K c y).im = 0) ∧
      ∀ y : ℝ, |(trigPoly K c y).re - G (y : AddCircle (1 : ℝ))| ≤ h := by
  let Gc : C(AddCircle (1 : ℝ), ℂ) :=
    ⟨fun z => ((G z : ℝ) : ℂ), Complex.continuous_ofReal.comp G.continuous⟩
  have hdense : Gc ∈ closure (Submodule.span ℂ (Set.range (fourier (T := (1 : ℝ)))) : Set _) := by
    have htop := span_fourier_closure_eq_top (T := (1 : ℝ))
    have hmem : Gc ∈ (Submodule.span ℂ (Set.range (fourier (T := (1 : ℝ))))).topologicalClosure := by
      rw [htop]; trivial
    rw [← Submodule.topologicalClosure_coe]
    exact hmem
  obtain ⟨P, hP_span, hP_dist⟩ := Metric.mem_closure_iff.mp hdense h hh
  rw [dist_comm, dist_eq_norm] at hP_dist
  obtain ⟨K, c₀, hK1, hP_rep⟩ := span_fourier_rep hP_span
  let c := symmetrizeCoeffs c₀
  have hc_real : ∀ y : ℝ, (trigPoly K c y).im = 0 := by
    intro y
    dsimp [c]
    rw [trigPoly_symmetrizeCoeffs_eq_re, Complex.ofReal_im]
  have hc_err : ∀ y : ℝ, |(trigPoly K c y).re - G ((y : ℝ) : AddCircle (1 : ℝ))| ≤ h := by
    intro y
    dsimp [c]
    rw [trigPoly_symmetrizeCoeffs_eq_re, Complex.ofReal_re, ← hP_rep y]
    have hpt : ‖P ((y : ℝ) : AddCircle (1 : ℝ)) - Gc ((y : ℝ) : AddCircle (1 : ℝ))‖ ≤ ‖P - Gc‖ :=
      (P - Gc).norm_coe_le_norm _
    have hre : |(P ((y : ℝ) : AddCircle (1 : ℝ))).re - G ((y : ℝ) : AddCircle (1 : ℝ))| ≤
        ‖P ((y : ℝ) : AddCircle (1 : ℝ)) - Gc ((y : ℝ) : AddCircle (1 : ℝ))‖ := by
      simpa [Gc] using Complex.abs_re_le_norm
        (P ((y : ℝ) : AddCircle (1 : ℝ)) - Gc ((y : ℝ) : AddCircle (1 : ℝ)))
    exact hre.trans (hpt.trans hP_dist.le)
  exact ⟨K, c, hK1, hc_real, hc_err⟩

private lemma coeff_bound {K : ℕ} {c : ℤ → ℂ}
    (hf : ∀ x, (trigPoly K c x).im = 0 ∧ 0 ≤ (trigPoly K c x).re ∧
      (trigPoly K c x).re ≤ 1) {k : ℤ} (hk : |k| ≤ (K : ℤ)) : ‖c k‖ ≤ 1 := by
  have horth : (∫ x in (0 : ℝ)..1, trigPoly K c x * phase (-(k : ℝ) * x)) = c k := by
    have hterm (j : ℤ) (x : ℝ) :
        c j * phase ((j : ℝ) * x) * phase (-(k : ℝ) * x) =
          c j * phase (((j - k : ℤ) : ℝ) * x) := by
      rw [mul_assoc, ← phase_add, Int.cast_sub, sub_mul, neg_mul, sub_eq_add_neg]
    simp_rw [trigPoly, sum_mul, hterm]
    rw [intervalIntegral.integral_finsetSum (fun j _ => Continuous.intervalIntegrable
      (by unfold phase; fun_prop) _ _)]
    simp_rw [intervalIntegral.integral_const_mul, integral_phase_int, sub_eq_zero]
    rw [sum_eq_single_of_mem k (mem_symFreqs_iff.mpr hk) (fun j _ hj => by simp [hj])]
    simp
  rw [← horth]
  have hnorm (x : ℝ) (_ : x ∈ Set.uIoc (0 : ℝ) 1) :
      ‖trigPoly K c x * phase (-(k : ℝ) * x)‖ ≤ 1 := by
    obtain ⟨him, h0, h1⟩ := hf x
    have heq : trigPoly K c x = ((trigPoly K c x).re : ℂ) :=
      Complex.ext rfl (by simpa using him)
    rw [norm_mul, norm_phase, mul_one, heq, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg h0]
    exact h1
  simpa using intervalIntegral.norm_integral_le_of_norm_le_const hnorm

/-- Real Fourier taper with bounded coefficients for both possible Bernoulli factors.
The mean is the constant coefficient by `integral_trigPoly_unit`. -/
theorem exists_real_trig_taper {p η δ_m : ℝ}
    (hp : 0 < p) (hp1 : p < 1) (hη : 0 < η) (hd : 0 < δ_m)
    (hlo : 0 < p - δ_m) (hhi : p + δ_m < 1) :
    ∃ (K : ℕ) (c : ℤ → ℂ), 1 ≤ K ∧
      (∀ x, (trigPoly K c x).im = 0 ∧ 0 ≤ (trigPoly K c x).re ∧ (trigPoly K c x).re ≤ 1) ∧
      (∀ x, p ≤ Int.fract x → (trigPoly K c x).re ≤ η) ∧
      ((c 0).im = 0 ∧ p - δ_m ≤ (c 0).re ∧ (c 0).re ≤ p + δ_m) ∧
      ∀ k : ℤ, |k| ≤ (K : ℤ) → ‖c k‖ ≤ 1 ∧ ‖(if k = 0 then (1 : ℂ) else 0) - c k‖ ≤ 1 := by
  let h := min (δ_m / 4) (η / 2)
  have hh : 0 < h := by unfold h; positivity
  have hd' : 4 * h ≤ δ_m := by linarith [show h ≤ δ_m / 4 from min_le_left _ _]
  have hη' : 2 * h ≤ η := by linarith [show h ≤ η / 2 from min_le_right _ _]
  have hsmall : 0 ≤ 1 - 2 * h := by linarith
  let T := Weyl.trapLo 0 p h
  let G : C(AddCircle (1 : ℝ), ℝ) := ⟨fun z => h + (1 - 2 * h) * T z, by fun_prop⟩
  obtain ⟨K, c, hK, him, herr⟩ := approximate_real G hh
  let t (x : ℝ) := T (x : AddCircle (1 : ℝ))
  have hpt (x : ℝ) : 0 ≤ (trigPoly K c x).re ∧ (trigPoly K c x).re ≤ 1 ∧
      |(trigPoly K c x).re - t x| ≤ 2 * h := by
    have h0 : 0 ≤ t x := Weyl.trapLo_nonneg _ _ _ _
    have h1 : t x ≤ 1 := Weyl.trapLo_le_one _ _ _ _
    have he : |(trigPoly K c x).re - (h + (1 - 2 * h) * t x)| ≤ h := herr x
    rw [abs_le] at he
    rw [abs_le]
    refine ⟨?_, ?_, ?_, ?_⟩
    · linarith [mul_nonneg hsmall h0]
    · linarith [mul_le_of_le_one_right hsmall h1]
    · linarith [mul_le_of_le_one_right hh.le h1]
    · linarith [mul_nonneg hh.le h0]
  have hreal (x : ℝ) := And.intro (him x) (And.intro (hpt x).1 (hpt x).2.1)
  have hint : IntervalIntegrable t volume 0 1 := Weyl.intIntegrableR T _ _
  have hmean : |(c 0).re - ∫ x in (0 : ℝ)..1, t x| ≤ 2 * h := by
    have hc : Continuous (fun x => (trigPoly K c x).re) :=
      Complex.continuous_re.comp (continuous_trigPoly K c)
    rw [const_re_eq_integral_re him, ← intervalIntegral.integral_sub
      (hc.intervalIntegrable _ _) hint]
    have hb := intervalIntegral.norm_integral_le_of_norm_le_const (a := 0) (b := 1)
      (f := fun x => (trigPoly K c x).re - t x) (C := 2 * h)
      (fun x _ => by rw [Real.norm_eq_abs]; exact (hpt x).2.2)
    simpa [Real.norm_eq_abs] using hb
  have htlo : p - 0 - 2 * h ≤ ∫ x in (0 : ℝ)..1, t x :=
    Weyl.le_integral_trapLo 0 p h le_rfl hp.le hp1.le hh
  have hthi : (∫ x in (0 : ℝ)..1, t x) ≤ p - 0 + 2 * h := by
    refine le_trans (intervalIntegral.integral_mono_on zero_le_one hint
      (Weyl.intIntegrableR (Weyl.trapUp 0 p h) _ _) ?_)
      (Weyl.integral_trapUp_le 0 p h le_rfl hp.le hp1.le hh)
    intro x _
    simp only [t, T, Weyl.trapLo, Weyl.trapUp, ContinuousMap.coe_mk]
    gcongr
    linarith
  rw [abs_le] at hmean
  have hc0 : (c 0).im = 0 := const_im_eq_zero_of_trigPoly_im_zero him
  have hc1 : (c 0).re ≤ p + δ_m := by linarith
  have hc2 : p - δ_m ≤ (c 0).re := by linarith
  refine ⟨K, c, hK, hreal, ?_, ⟨hc0, hc2, hc1⟩, ?_⟩
  · intro x hx
    rw [← trigPoly_fract_eq]
    have ht : t (Int.fract x) = 0 :=
      Weyl.trapLo_eq_zero_outside 0 p h _ le_rfl hp.le hp1.le
        (Int.fract_nonneg _) (Int.fract_lt_one _) (fun h' => hx.not_gt h'.2) hh
    linarith [(abs_le.mp (hpt (Int.fract x)).2.2).2]
  · intro k hk
    have hn := coeff_bound hreal hk
    refine ⟨hn, ?_⟩
    by_cases hk0 : k = 0
    · subst k
      have heq : c 0 = ((c 0).re : ℂ) := Complex.ext rfl (by simpa using hc0)
      rw [ite_eq_left rfl, heq, ← Complex.ofReal_one, ← Complex.ofReal_sub,
        Complex.norm_real, Real.norm_eq_abs, abs_le]
      constructor <;> linarith
    · simpa [hk0] using hn

/-- Sum over all choices of the two complementary factors. -/
theorem bernoulli_mass_one {R : Type*} [CommRing R] {r : ℕ} (u : Fin r → R) :
    (∑ S ∈ (univ : Finset (Fin r)).powerset,
      ∏ i : Fin r, if i ∈ S then u i else 1 - u i) = 1 := by
  have h := Finset.prod_add u (fun i => 1 - u i) univ
  simp only [add_sub_cancel, prod_const_one] at h
  refine Eq.trans ?_ h.symm
  refine sum_congr rfl fun S _ => ?_
  rw [prod_ite, filter_mem_eq_inter, univ_inter, filter_notMem_eq_sdiff]

/-- Bernoulli success tail on the retained coordinates of one fixed orbit. -/
noncomputable def bernoulliTailEval (f : ℝ → ℂ) (s r k b : ℕ) (x : ℝ) : ℂ :=
  ∑ S ∈ (univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card),
    ∏ i : Fin r, if i ∈ S then f ((b : ℝ) ^ (s + i.val) * x)
      else 1 - f ((b : ℝ) ^ (s + i.val) * x)

private lemma tail_real_sum {f : ℝ → ℂ} (s r k b : ℕ) (x : ℝ)
    (hf : ∀ y, (f y).im = 0 ∧ 0 ≤ (f y).re ∧ (f y).re ≤ 1) :
    bernoulliTailEval f s r k b x =
      ↑(∑ S ∈ (univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card),
        ∏ i : Fin r, if i ∈ S then (f ((b : ℝ) ^ (s + i.val) * x)).re
          else 1 - (f ((b : ℝ) ^ (s + i.val) * x)).re) := by
  have he (y : ℝ) : ((f y).re : ℂ) = f y := Complex.ext rfl (by simp [(hf y).1])
  simp only [bernoulliTailEval, Complex.ofReal_sum, Complex.ofReal_prod, apply_ite Complex.ofReal,
    Complex.ofReal_sub, Complex.ofReal_one, he]

/-- Range of the tail, including the empty product and empty tail cases. -/
theorem bernoulliTail_real_bounds {f : ℝ → ℂ}
    (hf : ∀ y, (f y).im = 0 ∧ 0 ≤ (f y).re ∧ (f y).re ≤ 1) (s r k b : ℕ) (x : ℝ) :
    (bernoulliTailEval f s r k b x).im = 0 ∧
      0 ≤ (bernoulliTailEval f s r k b x).re ∧ (bernoulliTailEval f s r k b x).re ≤ 1 := by
  let u (i : Fin r) := (f ((b : ℝ) ^ (s + i.val) * x)).re
  have hn (S : Finset (Fin r)) : 0 ≤ ∏ i : Fin r, if i ∈ S then u i else 1 - u i := by
    apply prod_nonneg
    intro i _
    split
    · exact (hf _).2.1
    · exact sub_nonneg.mpr (hf _).2.2
  rw [tail_real_sum s r k b x hf, Complex.ofReal_im, Complex.ofReal_re]
  refine ⟨rfl, sum_nonneg (fun S _ => hn S), ?_⟩
  exact (sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun S _ _ => hn S)).trans_eq
    (bernoulli_mass_one u)

/-- Counting the inside successes by injection into all N observations avoids a
prefix correction. Equality at the cut counts as outside. -/
theorem passing_outside_card {s r b N : ℕ} {x p ε τ σ : ℝ}
    (hp : 0 ≤ p) (hp1 : p ≤ 1) (hsr : s + r = N) (hr : 1 ≤ r)
    (hpass : starDiscrepancy b x N ≤ ε)
    (hgap : (N : ℝ) * (p + ε) ≤ (r : ℝ) * (τ - σ))
    (S : Finset (Fin r)) (hS : ⌈τ * (r : ℝ)⌉₊ ≤ S.card) :
    ⌈σ * (r : ℝ)⌉₊ ≤ (S.filter fun i => p ≤ Int.fract ((b : ℝ) ^ (s + i.val) * x)).card := by
  let P (i : Fin r) := p ≤ Int.fract ((b : ℝ) ^ (s + i.val) * x)
  let A := (range N).filter (fun j => 0 ≤ shift b x j ∧ shift b x j < p)
  have hN : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hf : (A.card : ℝ) / N - p ≤ ε :=
    (le_abs_self _).trans ((anchored_le_starDiscrepancy b x N hp hp1).trans hpass)
  have ha : (A.card : ℝ) ≤ (p + ε) * N := (div_le_iff₀ hN).mp (by linarith)
  have hj : (S.filter (fun i => ¬P i)).card ≤ A.card := by
    apply card_le_card_of_injOn (fun i : Fin r => s + i.val)
    · intro i hi
      exact mem_filter.mpr ⟨mem_range.mpr (by change s + i.val < N; omega), Int.fract_nonneg _,
        lt_of_not_ge (mem_filter.mp hi).2⟩
    · intro i _ j _ hij
      exact Fin.ext (Nat.add_left_cancel hij)
  have hsplit := card_filter_add_card_filter_not (s := S) P
  have hspl := congrArg (Nat.cast : ℕ → ℝ) hsplit
  rw [Nat.cast_add] at hspl
  change ⌈σ * (r : ℝ)⌉₊ ≤ (S.filter P).card
  rw [Nat.ceil_le] at hS ⊢
  linarith [(Nat.cast_le (α := ℝ)).mpr hj]

/-- Bound a passing orbit by charging each successful pattern for all its
outside successes. This works for any base and any real gap satisfying the
displayed inequality. -/
theorem bernoulliTail_real_bounds_and_passing_leakage
    {f : ℝ → ℂ} {s r b N : ℕ} {x p ε η τ σ : ℝ}
    (hf : ∀ y, (f y).im = 0 ∧ 0 ≤ (f y).re ∧ (f y).re ≤ 1)
    (hleak : ∀ y, p ≤ Int.fract y → (f y).re ≤ η)
    (hp : 0 ≤ p) (hp1 : p ≤ 1) (hη : 0 ≤ η) (hη1 : η ≤ 1)
    (hsr : s + r = N) (hr : 1 ≤ r) (hpass : starDiscrepancy b x N ≤ ε)
    (hgap : (N : ℝ) * (p + ε) ≤ (r : ℝ) * (τ - σ)) :
    let z := bernoulliTailEval f s r ⌈τ * (r : ℝ)⌉₊ b x
    z.im = 0 ∧ 0 ≤ z.re ∧ z.re ≤ 1 ∧ z.re ≤ (2 : ℝ) ^ r * η ^ ⌈σ * (r : ℝ)⌉₊ := by
  let k := ⌈τ * (r : ℝ)⌉₊
  let m := ⌈σ * (r : ℝ)⌉₊
  let y (i : Fin r) := (b : ℝ) ^ (s + i.val) * x
  let A := (univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card)
  let w (S : Finset (Fin r)) (i : Fin r) :=
    if i ∈ S then (f (y i)).re else 1 - (f (y i)).re
  obtain ⟨hi, h0, h1⟩ := bernoulliTail_real_bounds hf s r k b x
  refine ⟨hi, h0, h1, ?_⟩
  rw [tail_real_sum _ _ _ _ _ hf, Complex.ofReal_re]
  have hcard : (A.card : ℝ) ≤ (2 : ℝ) ^ r := by
    have h := card_filter_le (univ : Finset (Fin r)).powerset (fun S => k ≤ S.card)
    rw [card_powerset, card_univ, Fintype.card_fin] at h
    exact_mod_cast h
  refine le_trans (b := (A.card : ℝ) * η ^ m) ?_
    (mul_le_mul_of_nonneg_right hcard (pow_nonneg hη _))
  rw [← nsmul_eq_mul, ← sum_const]
  refine sum_le_sum fun S hS => ?_
  let B := S.filter (fun i => p ≤ Int.fract (y i))
  have hB : m ≤ B.card := passing_outside_card hp hp1 hsr hr hpass hgap S (mem_filter.mp hS).2
  calc
    ∏ i : Fin r, w S i ≤ ∏ i : Fin r, if i ∈ B then η else 1 := by
      apply prod_le_prod₀
      · intro i _
        dsimp [w]
        split
        · exact (hf _).2.1
        · exact sub_nonneg.mpr (hf _).2.2
      · intro i _
        split
        · next hiB =>
            obtain ⟨hiS, hout⟩ := mem_filter.mp hiB
            simpa [w, hiS] using hleak (y i) hout
        · dsimp [w]
          split
          · exact (hf _).2.2
          · exact sub_le_self _ (hf _).2.1
    _ = η ^ B.card := by rw [prod_ite_mem, univ_inter, prod_const]
    _ ≤ η ^ m := pow_le_pow_of_le_one hη hη1 hB

/-! ## Strict parameter choices -/

/-- A closed rectangle inside the strict KL sublevel, allowing both a perturbed
mean and upward rounding of the success threshold. -/
private lemma kl_window {ε L : ℝ} (he : 0 < ε) (he1 : ε < 1)
    (hI : bernoulliRateI ε < L) :
    ∃ p d : ℝ, 0 < p ∧ p < 1 - ε ∧ 0 < d ∧ 0 < p - d ∧
      p + ε + d + d < 1 ∧
      ∀ q ∈ Set.Icc (p + ε) (p + ε + d + d), ∀ p₀ ∈ Set.Icc (p - d) (p + d),
        bernoulliKL q p₀ < L := by
  unfold bernoulliRateI at hI
  obtain ⟨_, ⟨p, hp, hp1, rfl⟩, hkl⟩ := exists_lt_of_csInf_lt
    (s := {v : ℝ | ∃ p : ℝ, 0 < p ∧ p < 1 - ε ∧ v = bernoulliKL (p + ε) p}) (hb := hI)
    ⟨_, (1 - ε) / 2, by linarith, by linarith, rfl⟩
  let z := (p + ε, p)
  let F (w : ℝ × ℝ) := bernoulliKL w.1 w.2
  have hc : ContinuousAt F z := by
    have hq : p + ε ≠ 0 := by positivity
    have hp' : 1 - p ≠ 0 := by linarith
    have hq' : 1 - (p + ε) ≠ 0 := by linarith
    unfold F bernoulliKL z
    fun_prop (disch := simp only; first | positivity | exact div_ne_zero hq' hp' | assumption)
  obtain ⟨a, ha, hclose⟩ := Metric.continuousAt_iff.mp hc (L - F z) (sub_pos.mpr hkl)
  let d := min (p / 2) (min ((1 - (p + ε)) / 4) (a / 4))
  have hd : 0 < d := by
    have : 0 < 1 - (p + ε) := by linarith
    unfold d
    positivity
  have hdp : d ≤ p / 2 := min_le_left _ _
  have hdq : d ≤ (1 - (p + ε)) / 4 := le_trans (min_le_right _ _) (min_le_left _ _)
  have hda : d ≤ a / 4 := le_trans (min_le_right _ _) (min_le_right _ _)
  refine ⟨p, d, hp, hp1, hd, by linarith, by linarith, ?_⟩
  rintro q ⟨hq0, hq1⟩ p₀ ⟨hp₀, hp₁⟩
  have hw : dist (q, p₀) z < a := by
    simp only [Prod.dist_eq, z, Real.dist_eq, max_lt_iff, abs_lt]
    constructor <;> constructor <;> linarith
  have hm := hclose hw
  rw [Real.dist_eq, abs_lt] at hm
  change F (q, p₀) < L
  linarith

private lemma eventually_unit_mul {a : ℝ} (ha : 0 < a) :
    ∀ᶠ N : ℕ in atTop, 1 ≤ a * (N : ℝ) := by
  obtain ⟨M, hM⟩ := exists_nat_gt (1 / a)
  filter_upwards [eventually_ge_atTop M] with N hN
  rw [mul_comm, ← div_le_iff₀ ha]
  exact hM.le.trans (Nat.cast_le.mpr hN)

/-- The quadratic term of the exponential absorbs the entire prefactor for
large horizons, uniformly for every retained length at most N. -/
private lemma eventually_pay_prefactor {L lam' : ℝ} (hL : 0 < L) (hgap : L < lam') :
    ∀ᶠ N : ℕ in atTop, ∀ r : ℕ, r ≤ N → ∀ D : ℝ, D ≤ L →
      Real.exp (-lam' * N) ≤ (1 / ((r : ℝ) + 1)) * Real.exp (-(r : ℝ) * D) := by
  let a := lam' - L
  have ha : 0 < a := sub_pos.mpr hgap
  filter_upwards [eventually_unit_mul (show 0 < a ^ 2 / 2 by positivity)] with N hn
  intro r hr D hD
  have hrN : (r : ℝ) ≤ N := Nat.cast_le.mpr hr
  have haN : 0 ≤ a * N := by positivity
  have hpoly : (r : ℝ) + 1 ≤ Real.exp (a * N) := by
    apply le_trans _ (Real.quadratic_le_exp_of_nonneg haN)
    linarith [mul_le_mul_of_nonneg_right hn (Nat.cast_nonneg (α := ℝ) N)]
  rw [one_div, inv_mul_eq_div, le_div_iff₀ (by positivity), mul_comm]
  refine (mul_le_mul_of_nonneg_right hpoly (Real.exp_pos _).le).trans ?_
  rw [← Real.exp_add, Real.exp_le_exp]
  dsimp [a]
  linarith [mul_le_mul_of_nonneg_left hD (Nat.cast_nonneg (α := ℝ) r),
    mul_le_mul_of_nonneg_right hrN hL.le]

/-- Fix leakage before the horizon, using the uniform lower bound r ≥ N/2. -/
private lemma choose_leakage {lam σ : ℝ} (hl : 0 < lam) (hs : 0 < σ) :
    ∃ η : ℝ, 0 < η ∧ η ≤ 1 ∧ ∀ N r : ℕ, (N : ℝ) ≤ 2 * r →
      (2 : ℝ) ^ r * η ^ ⌈σ * (r : ℝ)⌉₊ ≤ Real.exp (-2 * lam * N) := by
  let a := (4 * lam + Real.log 2) / σ
  have ha : 0 < a := by
    have : 0 < Real.log 2 := Real.log_pos (by norm_num)
    unfold a
    positivity
  refine ⟨Real.exp (-a), Real.exp_pos _, Real.exp_le_one_iff.mpr (by linarith), ?_⟩
  intro N r hr
  have h2 : (2 : ℝ) ^ r = Real.exp (r * Real.log 2) := by
    rw [Real.exp_nat_mul, Real.exp_log (by norm_num)]
  rw [h2, ← Real.exp_nat_mul, ← Real.exp_add, Real.exp_le_exp]
  have heq : σ * a = 4 * lam + Real.log 2 := mul_div_cancel₀ _ hs.ne'
  linarith [mul_le_mul_of_nonneg_right (Nat.le_ceil (σ * (r : ℝ))) ha.le,
    congrArg (fun v : ℝ => (r : ℝ) * v) heq, mul_le_mul_of_nonneg_left hr hl.le]

/-- Strict parameters for the upper test. Both exponents are supplied by the
caller. The same mean interval and leakage work at all subsequent horizons. -/
theorem exists_upper_taper_params {ε lam lam' : ℝ} (he : 0 < ε) (he1 : ε < 1)
    (hI : bernoulliRateI ε < lam') (hl : lam' < lam) :
    ∃ (p τ σ δ p_lo p_hi η : ℝ) (N₀ : ℕ),
      0 < p ∧ p < 1 - ε ∧ p + ε < τ ∧ τ < 1 ∧
      0 < σ ∧ σ < τ - (p + ε) ∧ 0 < δ ∧ δ < 1 ∧
      0 < p_lo ∧ p_lo < p ∧ p < p_hi ∧ p_hi < τ ∧ 0 < η ∧ η ≤ 1 ∧
      ∀ N ≥ N₀,
        let s := ⌊δ * (N : ℝ)⌋₊
        let r := N - s
        1 ≤ s ∧ 1 ≤ r ∧ s + r = N ∧ 1 ≤ ⌈τ * (r : ℝ)⌉₊ ∧ ⌈τ * (r : ℝ)⌉₊ < r ∧
        (N : ℝ) * (p + ε) ≤ (r : ℝ) * (τ - σ) ∧
        (2 : ℝ) ^ r * η ^ ⌈σ * (r : ℝ)⌉₊ ≤ Real.exp (-2 * lam * N) ∧
        ∀ p₀ ∈ Set.Icc p_lo p_hi,
          Real.exp (-lam' * N) ≤ (1 / ((r : ℝ) + 1)) *
            Real.exp (-(r : ℝ) * bernoulliKL ((⌈τ * (r : ℝ)⌉₊ : ℝ) / r) p₀) := by
  obtain ⟨L, hIL, hL⟩ := exists_between hI
  have hL0 := (bernoulliRateI_pos he he1).trans hIL
  obtain ⟨p, d, hp, hp1, hd, hlo, htop, hwindow⟩ := kl_window he he1 hIL
  let τ := p + ε + d
  let σ := d / 2
  let δ := d / 4
  have hσ : 0 < σ := half_pos hd
  have hδ : 0 < δ := by unfold δ; positivity
  have hδ2 : δ < 1 / 2 := by unfold δ; linarith
  have hτ : 0 < τ := by unfold τ; positivity
  have ht : τ + d < 1 := htop
  obtain ⟨η, hη, hη1, hleak⟩ := choose_leakage ((hL0.trans hL).trans hl) hσ
  obtain ⟨N₀, hN₀⟩ := ((eventually_unit_mul hδ).and
    (eventually_pay_prefactor hL0 hL)).exists_forall_of_atTop
  refine ⟨p, τ, σ, δ, p - d, p + d, η, N₀, hp, hp1, by unfold τ; linarith,
    by linarith, hσ, by unfold σ τ; linarith, hδ, by linarith,
    hlo, by linarith, by linarith, by unfold τ; linarith, hη, hη1, ?_⟩
  intro N hN
  obtain ⟨hon, hpay⟩ := hN₀ N hN
  let s := ⌊δ * (N : ℝ)⌋₊
  let r := N - s
  have hs : 1 ≤ s := (Nat.one_le_floor_iff _).mpr hon
  have hsle : (s : ℝ) ≤ δ * N := Nat.floor_le (by positivity)
  have hhalf : 2 * (s : ℝ) ≤ N := by
    linarith only [hsle, mul_le_mul_of_nonneg_right hδ2.le (Nat.cast_nonneg (α := ℝ) N)]
  have hsn : 2 * s ≤ N := by exact_mod_cast hhalf
  have hr : 1 ≤ r := by unfold r; omega
  have hsr : s + r = N := by unfold r; omega
  have hr0 : (0 : ℝ) < r := by exact_mod_cast hr
  have hrN : (N : ℝ) ≤ 2 * r := by exact_mod_cast (show N ≤ 2 * r by omega)
  have hsum : (s : ℝ) + r = N := by exact_mod_cast hsr
  have hdr : 1 ≤ d * r := by
    unfold δ at hon
    linarith only [hon, mul_le_mul_of_nonneg_left hrN hd.le]
  let k := ⌈τ * (r : ℝ)⌉₊
  have hk : 1 ≤ k := Nat.one_le_ceil_iff.mpr (mul_pos hτ hr0)
  have hku : (k : ℝ) ≤ (τ + d) * r := by
    have hround : (k : ℝ) < τ * r + 1 := Nat.ceil_lt_add_one (mul_pos hτ hr0).le
    linarith only [hround, hdr]
  have hkr : k < r := by
    have hlt : (k : ℝ) < r := hku.trans_lt (mul_lt_of_lt_one_left hr0 ht)
    exact_mod_cast hlt
  refine ⟨hs, hr, hsr, hk, hkr, ?_, hleak N r hrN, ?_⟩
  · have hscharge : (s : ℝ) * (p + ε) ≤ s :=
      mul_le_of_le_one_right (Nat.cast_nonneg _) (by linarith)
    have heq : (s : ℝ) * (p + ε) + r * (p + ε) = N * (p + ε) := by
      rw [← add_mul, hsum]
    unfold δ at hsle
    change (N : ℝ) * (p + ε) ≤ (r : ℝ) * (τ - σ)
    unfold τ σ
    linarith only [hscharge, hsle, heq, mul_le_mul_of_nonneg_left hrN hd.le]
  · intro p₀ hp₀
    refine hpay r (by omega) _ (hwindow ((k : ℝ) / r) ⟨?_, ?_⟩ p₀ hp₀).le
    · rw [le_div_iff₀ hr0]
      exact (mul_le_mul_of_nonneg_right (show p + ε ≤ τ by unfold τ; linarith) hr0.le).trans
        (Nat.le_ceil _)
    · exact (div_le_iff₀ hr0).mpr hku

end NormalityChecker.Phase98Upper
