import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! A finite obstruction for base-four stationary one-step Markov laws.
The paper derives the weighted column and short-word hypotheses from discrepancy.
No measure construction or cylinder-to-interval implication is assumed here. -/
namespace Phase66D

noncomputable def obstruction (p : ℝ) : ℝ :=
  23265*p^4 + 59734*p^3 + 41985*p^2 - 2496*p - 5096

/-- Increase the top transition to the largest possible value, then compare
with the balanced columns. The estimate explicitly absorbs the loss e/2. -/
private theorem comparison {c L x X y b d D e : ℝ}
    (hc : 2/3 ≤ c) (hc' : c ≤ 3/4)
    (hL : 5/12 ≤ L) (hL' : L ≤ 1/2)
    (hx : 0 ≤ x) (hxX : x ≤ X) (hy : 0 ≤ y) (hyX : y ≤ X)
    (hX : X ≤ 1/4) (he : X - y ≤ e)
    (hb : 0 ≤ b) (hd : 0 ≤ d) (hdc : d ≤ c)
    (hcol : L ≤ b+d) (h03 : b*(1-x) ≤ 3/16)
    (hD : (L-D)*(1-y) = 3/16) :
    D*(1-y)*(c+y*D) ≤ d*(1-x)*(c+x*d) + e/2 := by
  have hB : 0 ≤ L-D := nonneg_of_mul_nonneg_left (show 0 ≤ (L-D)*(1-y) by rw [hD]; norm_num) (by linarith)
  have hB' : L-D ≤ 1/4 := by
    linarith only [hD, mul_nonneg hB (show 0 ≤ 1-y-3/4 by linarith)]
  have hD0 : 0 ≤ D := by linarith
  have hD1 : D ≤ 1/2 := by linarith
  have hDX : 0 ≤ D-L*X := by
    nlinarith only [hB', hL, mul_nonneg (sub_nonneg.mpr hL') (show 0 ≤ X by linarith), hX]
  have hcommon : L*(1-X)-3/16 ≤ d*(1-X) := by
    linarith only [h03, mul_nonneg hb (sub_nonneg.mpr hxX),
      mul_nonneg (sub_nonneg.mpr hcol) (show 0 ≤ 1-X by linarith)]
  have hprod : y*D ≤ X*d := by
    apply le_of_mul_le_mul_right _ (show 0 < 1-X by linarith)
    linarith only [mul_nonneg (show 0 ≤ X by linarith) (sub_nonneg.mpr hcommon),
      mul_nonneg (sub_nonneg.mpr hyX) hDX, congrArg (fun t : ℝ => t * X) hD]
  have hfactor : c+y*D ≤ 1 := by
    nlinarith only [hc', hD1, hy, hyX, hX, mul_nonneg hy (sub_nonneg.mpr hD1)]
  have hdiff : D*(1-y) ≤ d*(1-X)+e/2 := by
    linarith only [hcommon, hD, he, mul_nonneg (sub_nonneg.mpr hL') (sub_nonneg.mpr hyX)]
  have hfix : d*(1-X)*(c+X*d) ≤ d*(1-x)*(c+x*d) := by
    have hpos : 0 ≤ c-d+(x+X)*d := by
      linarith only [hdc, mul_nonneg (show 0 ≤ x+X by linarith) hd]
    linarith only [mul_nonneg (mul_nonneg hd (sub_nonneg.mpr hxX)) hpos]
  have hfac0 : 0 ≤ c+y*D := by linarith only [hc, mul_nonneg hy hD0]
  linarith only [hfix, mul_le_mul_of_nonneg_right hdiff hfac0,
    mul_nonneg (show 0 ≤ e by linarith) (sub_nonneg.mpr hfactor),
    mul_nonneg (mul_nonneg hd (show 0 ≤ 1-X by linarith)) (sub_nonneg.mpr hprod)]

/-- The polynomial inequality after balancing, including its exact denominator. -/
private theorem balanced {p : ℝ} (hp : 1/4 ≤ p)
    (h : let c := 1-p
         let y := (3*c/8)/(1+p)
         let D := (2-p)/4 - (3/16)/(1-y)
         D*(1-y)*(c+y*D)+205*c/384 ≤ c*c) (hp' : p ≤ 1/3) :
    obstruction p ≤ 0 := by
  let c := 1-p
  let y := (3*c/8)/(1+p)
  let D := (2-p)/4 - (3/16)/(1-y)
  have ha : 0 < 1+p := by linarith
  have ht : 0 < 11*p+5 := by linarith
  have hc : 0 < c := by unfold c; linarith
  have hy : 0 < 1-y := by
    unfold y c
    rw [sub_pos, div_lt_iff₀ ha]
    linarith
  have idn : (D*(1-y)*(c+y*D)+205*c/384-c*c) *
      (3072*(1+p)^2*(11*p+5)) = c * obstruction p := by
    unfold D
    field_simp
    unfold y c obstruction
    field_simp
    ring
  apply nonpos_of_mul_nonpos_right _ hc
  rw [← idn]
  exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h)
    (mul_nonneg (mul_nonneg (by norm_num) (sq_nonneg _)) ht.le)

/-- The upper obstruction. x = T03, z = min(a*T03,a*T23), b = c*T10 and
d = c*T30. The last two hypotheses come from .03 and .0303 in base four.
The range p ≥ 1/4 suffices for bounding the largest feasible contrast. -/
theorem quartic_of_short_words {p x z b d : ℝ}
    (hp : 1/4 ≤ p) (hx : 0 ≤ x) (hz : 1/4 ≤ z)
    (hmin : z ≤ (1+p)*x) (h3 : (1+p)*x + z ≤ 3*(1-p)/4)
    (hb : 0 ≤ b) (hd : 0 ≤ d) (hdc : d ≤ 1-p)
    (h0 : (2-p)/4 ≤ b+d)
    (h03 : b*(1-x) ≤ 3/16)
    (h0303 : 205*(1-p)^2 ≤ 1024*z*((1-p)^2 - d*(1-x)*(1-p+x*d))) :
    obstruction p ≤ 0 := by
  have hp' : p ≤ 1/3 := by linarith
  let c := 1-p
  let a := 1+p
  let s := 3*c/8
  let e := s-z
  let X := (s+e)/a
  let y := s/a
  let L := (2-p)/4
  let D := L-(3/16)/(1-y)
  have hc : 2/3 ≤ c := by unfold c; linarith
  have hc' : c ≤ 3/4 := by unfold c; linarith
  have ha : 0 < a := by unfold a; linarith
  have he : 0 ≤ e := by unfold e s c; linarith
  have hz' : 0 < z := by linarith
  have hxX : x ≤ X := by
    unfold X
    rw [le_div_iff₀ ha]
    unfold a e s c
    linarith
  have hy : 0 ≤ y := div_nonneg (by unfold s; linarith) ha.le
  have hyX : y ≤ X := (div_le_div_iff_of_pos_right ha).mpr (by linarith)
  have hX : X ≤ 1/4 := by
    unfold X
    rw [div_le_iff₀ ha]
    unfold a e s c
    linarith
  have hXY : X-y ≤ e := by
    unfold X y
    rw [← sub_div, div_le_iff₀ ha]
    unfold a
    linarith only [mul_nonneg he (show 0 ≤ p by linarith)]
  have hD : (L-D)*(1-y) = 3/16 := by
    unfold D
    rw [sub_sub_cancel, div_mul_cancel₀ _ (show 1-y ≠ 0 by linarith)]
  have hq := comparison hc hc' (show 5/12 ≤ L by unfold L; linarith)
    (show L ≤ 1/2 by unfold L; linarith) hx hxX hy hyX hX hXY hb hd hdc h0 h03 hD
  have hr : d*(1-x)*(c+x*d)+205*c/384+e/2 ≤ c*c := by
    apply le_of_mul_le_mul_left _ (show 0 < 1024*z by linarith)
    have hw := mul_nonneg he (show 0 ≤ 205*c/384-z/2 by unfold e s at he; linarith)
    unfold e s c at hw ⊢
    linarith only [hw, h0303]
  apply balanced hp _ hp'
  change D*(1-y)*(c+y*D)+205*c/384 ≤ c*c
  linarith only [hq, hr]

#print axioms quartic_of_short_words

/-- Two-sided linear bounds on a self-similar branch force its scale. -/
theorem scale {F : ℝ → ℝ} {r A B : ℝ} (h1 : F 1 = 1)
    (hA : 0 < A) (hB : 0 < B)
    (rec : ∀ t : ℝ, 0 ≤ t → t ≤ 1 → F (t/4) = r*F t)
    (bounds : ∀ t : ℝ, 0 ≤ t → t ≤ 1 → t ≤ A*F t ∧ B*F t ≤ t) :
    r = 1/4 := by
  have hr : 0 < r := by
    have q := (bounds (1/4) (by norm_num) (by norm_num)).1
    rw [rec 1 (by norm_num) le_rfl, h1, mul_one] at q
    exact pos_of_mul_pos_right (by linarith : 0 < A*r) hA.le
  have aux : ∀ n : ℕ, 0 < (1/4:ℝ)^n ∧ (1/4:ℝ)^n ≤ 1 ∧ F ((1/4:ℝ)^n) = r^n := by
    intro n
    induction n with
    | zero => simp [h1]
    | succ n ih =>
      obtain ⟨h,j,k⟩ := ih
      rw [pow_succ, pow_succ, show (1/4:ℝ)^n*(1/4) = (1/4:ℝ)^n/4 by ring]
      exact ⟨by linarith, by linarith, by rw [rec _ h.le j, k, mul_comm]⟩
  rcases lt_trichotomy r (1/4) with h|h|h
  · obtain ⟨n,hn⟩ := pow_unbounded_of_one_lt A (show 1 < (1/4:ℝ)/r by
      rw [lt_div_iff₀ hr]; linarith)
    obtain ⟨q,j,k⟩ := aux n
    rw [div_pow, lt_div_iff₀ (pow_pos hr n)] at hn
    have w := (bounds _ q.le j).1
    rw [k] at w
    exact (not_lt.mpr w hn).elim
  · exact h
  · obtain ⟨n,hn⟩ := pow_unbounded_of_one_lt (1/B) (show 1 < r/(1/4:ℝ) by
      rw [lt_div_iff₀ (by norm_num : (0:ℝ)<1/4)]; linarith)
    obtain ⟨q,j,k⟩ := aux n
    rw [div_pow, div_lt_div_iff₀ hB q] at hn
    have w := (bounds _ q.le j).2
    rw [k] at w
    linarith

/-- A conditional distribution version. F is the prefix distribution after 0,
U the suffix distribution after 3. Only the outer branches and column data
are used. r and s are T00 and T33, t20 is T20, x is T03, and v is a*T23. -/
theorem quartic_of_outer_branches {p r s t20 x v b d : ℝ} {F U : ℝ → ℝ}
    (hp : 1/4 ≤ p) (hp' : p ≤ 1/3)
    (hb : 0 ≤ b) (hd : 0 ≤ d) (hdc : d ≤ 1-p)
    (hcol0 : (1+p)*(r+t20)+b+d = 1+p)
    (hcol3 : (1+p)*x+v+(1-p)*s ≤ 1-p)
    (hr : (1+p)*r ≤ 1/4+p) (ht : (1+p)*t20 ≤ 1/4+p)
    (hf : F 1 = 1) (hu : U 1 = 1)
    (hfr : ∀ t : ℝ, 0 ≤ t → t ≤ 1 → F (t/4) = r*F t)
    (hus : ∀ t : ℝ, 0 ≤ t → t ≤ 1 → U (t/4) = s*U t)
    (hfx : ∀ t : ℝ, 0 ≤ t → t ≤ 1 → F (1-t/4) = 1-x*U t)
    (hud : ∀ t : ℝ, 0 ≤ t → t ≤ 1 → (1-p)*(1-U (1-t/4)) = d*F t)
    (hF : ∀ t : ℝ, 0 ≤ t → t ≤ 1 →
       t ≤ (1+p)*F t ∧ b*F t ≤ t/4 ∧ d*F t ≤ t/4)
    (hU : ∀ t : ℝ, 0 ≤ t → t ≤ 1 →
       t ≤ 4*min ((1+p)*x) v*U t ∧ (1-p)*U t ≤ t) :
    r = 1/4 ∧ s = 1/4 ∧ obstruction p ≤ 0 := by
  let z := min ((1+p)*x) v
  have hz : 1/4 ≤ z := by
    have w := (hU 1 (by norm_num) le_rfl).1
    rw [hu] at w
    unfold z
    linarith
  have h00 : r = 1/4 := by
    apply scale hf (show 0 < 1+p by linarith) (show 0 < 2*(b+d) by linarith) hfr
    intro t h j
    obtain ⟨w,q,k⟩ := hF t h j
    exact ⟨w,by linarith⟩
  have h33 := scale hu (show 0 < 4*z by linarith) (show 0 < 1-p by linarith) hus hU
  refine ⟨h00,h33,?_⟩
  have hu0 : z ≤ (1+p)*x := min_le_left _ _
  have hv0 : z ≤ v := min_le_right _ _
  have hx : 0 ≤ x := nonneg_of_mul_nonneg_right (by linarith : 0 ≤ (1+p)*x) (by linarith)
  rw [h00] at hcol0
  rw [h33] at hcol3
  apply quartic_of_short_words hp hx hz hu0 (by linarith) hb hd hdc (by linarith)
  · have w := (hF (1-1/4) (by norm_num) (by norm_num)).2.1
    rw [hfx 1 (by norm_num) le_rfl, hu] at w
    linarith
  · let A : ℝ := 1-1/4
    let C : ℝ := 1-A/4
    let J : ℝ := 1-C/4
    let H : ℝ := 1-J/4
    have w : (1-p)*(1-U C) = d*(1-x) := by
      unfold C A
      rw [hud _ (by norm_num) (by norm_num), hfx 1 (by norm_num) le_rfl, hu, mul_one]
    have q : (1-p)*(1-U H) = d*(1-x*U C) := by
      unfold H
      rw [hud J (by unfold J C A; norm_num) (by unfold J C A; norm_num),
        hfx C (by unfold C A; norm_num) (by unfold C A; norm_num)]
    have j : H ≤ 4*z*U H := (hU H (by unfold H J C A; norm_num)
      (by unfold H J C A; norm_num)).1
    have heq : (1-p)^2-d*(1-x)*(1-p+x*d) = (1-p)^2*U H := by
      linarith only [congrArg (fun t : ℝ => t*(1-p)) q, congrArg (fun t : ℝ => t*d*x) w]
    rw [heq]
    have eh : H = 205/256 := by unfold H J C A; norm_num
    rw [eh] at j ⊢
    linarith only [mul_le_mul_of_nonneg_left j (sq_nonneg (1-p))]

#print axioms scale
#print axioms quartic_of_outer_branches

/-- Exact comparison with the Phase 65 quadratic. The quartic premise
is only needed in the range where the outer branch theorem applies. -/
theorem strict_ceiling {p : ℝ} (hp : 0 < p)
    (hQ : 1/4 ≤ p → obstruction p ≤ 0) :
    p < 306303494012353/1000000000000000 ∧ 63*p^2+85*p < 32 := by
  let R : ℝ := 306303494012353/1000000000000000
  have hr : 0 < R := by unfold R; norm_num
  have hpr : p < R := by
    by_contra! h
    have h1 := hQ (le_trans (by unfold R; norm_num : (1:ℝ)/4 ≤ R) h)
    have h2 : 0 < obstruction R := by unfold obstruction R; norm_num
    have h3 := pow_le_pow_left₀ hr.le h 3
    have h4 := pow_le_pow_left₀ hr.le h 4
    have h5 : 0 ≤ (p-R)*(41985*(p+R)-2496) := by
      apply mul_nonneg (sub_nonneg.mpr h)
      unfold R at h ⊢
      linarith
    unfold obstruction at h1 h2
    linarith only [h1,h2,h3,h4,h5]
  refine ⟨hpr,?_⟩
  have h2 := pow_le_pow_left₀ hp.le hpr.le 2
  have h3 : 63*R^2+85*R < 32 := by unfold R; norm_num
  linarith only [hpr,h2,h3]

#print axioms strict_ceiling

end Phase66D
