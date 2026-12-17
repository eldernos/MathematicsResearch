module

public import NormalityChecker.Phase70Cosine

@[expose] public section

open NormalityChecker

/-!
# Signed products at neighboring ternary cuts

The set of starts is arbitrary. The bounded-gap input is a covering property of
the *second* cuts. No distribution of the selected phases is assumed or proved.
The fourth-root application takes the GF-578 lower estimate as a hypothesis.
-/

open Finset Filter Real NormalityChecker.Phase70Cosine
open scoped Classical
noncomputable section
set_option autoImplicit false

namespace NormalityChecker.Phase75Product

def s (x : ℝ) (i : ℕ) := sin (2 * π * (3 ^ i * x))
def F (x : ℝ) (N : ℕ) := ∑ i ∈ range N, s x i ^ 2
def H (G : ℕ) : ℝ := ∑ r ∈ range G, (9 : ℝ) ^ r
def sample (A : Set ℕ) (N : ℕ) := (range N).filter (fun t => t ∈ A ∧ t + 1 < N)
def P (x : ℝ) (S : Finset ℕ) := ∑ t ∈ S, 2 * s x t * s x (t+1)
def Q (x : ℝ) (S : Finset ℕ) := ∑ t ∈ S, s x (t+1) ^ 2
def Q₄ (x : ℝ) (S : Finset ℕ) := ∑ t ∈ S, s x (t+1) ^ 4
def B (x : ℝ) (S : Finset ℕ) := (S.filter (fun t => s x t * s x (t+1) < 0)).card
def outer (x : ℝ) (N : ℕ) : ℝ := ↑(min (C x 0 N) (C x 2 N))

lemma step (x : ℝ) (i : ℕ) : s x (i+1) = 3 * s x i - 4 * s x i ^ 3 := by
  unfold s
  rw [show 2 * π * ((3:ℝ) ^ (i+1) * x) = 3 * (2 * π * (3 ^ i * x)) by ring,
    sin_three_mul]

lemma unit (x : ℝ) (i : ℕ) : |s x i| ≤ 1 := abs_sin_le_one _

lemma nonzero {x : ℝ} (hx : Irrational x) (i : ℕ) : s x i ≠ 0 := by
  intro h
  obtain ⟨m, hm⟩ := sin_eq_zero_iff.mp h
  apply (hx.natCast_mul (m := 2 * 3 ^ i) (by positivity)).ne_int m
  push_cast
  apply mul_right_cancel₀ pi_pos.ne'
  rw [hm]
  ring

lemma growth {v w : ℝ} (hv : |v| ≤ 1) (hw : w = 3 * v - 4 * v ^ 3) :
    |w| ≤ 3 * |v| := by
  rw [hw, show 3 * v - 4 * v ^ 3 = (3 - 4 * v ^ 2) * v by ring, abs_mul]
  apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
  rw [abs_le]
  constructor <;> nlinarith [sq_abs v, abs_nonneg v]

/-- Both charges include the endpoints of the unit interval and zero. -/
theorem polynomial {v w : ℝ} (hv : |v| ≤ 1) (hw : |w| ≤ 1)
    (h : w = 3 * v - 4 * v ^ 3) :
    2/3 * w^2 + 8/81 * w^4 ≤ 2*v*w + 224/81 * (if v*w < 0 then 1 else 0) ∧
    2/3 * w^2 ≤ 2*v*w + 8/3 * (if v*w < 0 then 1 else 0) := by
  split_ifs with hn
  · have h₁ : |v*w| ≤ 1 := by rw [abs_mul]; exact (mul_le_of_le_one_right (abs_nonneg _) hw).trans hv
    have h₂ : w^2 ≤ 1 := by nlinarith [sq_abs w, abs_nonneg w]
    have h₄ : w^4 ≤ 1 := by nlinarith [sq_nonneg w]
    constructor <;> linarith [(abs_le.mp h₁).1]
  · have hh := growth hv h
    have hc : w^2 ≤ 9 * v^2 := by
      nlinarith [sq_abs v, sq_abs w, abs_nonneg w, abs_nonneg v]
    have ha : w^2 ≤ 3 * (v*w) := by
      have z := mul_le_mul_of_nonneg_right hh (abs_nonneg w)
      rw [mul_assoc, ← abs_mul v w, abs_of_nonneg (le_of_not_gt hn), ← sq, sq_abs] at z
      exact z
    have hb := mul_le_mul_of_nonneg_right hc (sq_nonneg w)
    have hd := mul_le_mul_of_nonneg_left ha (sq_nonneg v)
    have he : 2*v*w - 2/3*w^2 = 8/3 * v^2 * (v*w) := by rw [h]; ring
    constructor <;> linarith

theorem charges (x : ℝ) (S : Finset ℕ) :
    2/3 * Q x S + 8/81 * Q₄ x S ≤ P x S + 224/81 * B x S ∧
    Q x S ≤ 2 * (P x S - Q x S / 6) + 16/3 * B x S := by
  have hb : (B x S : ℝ) = ∑ t ∈ S, if s x t * s x (t+1) < 0 then (1:ℝ) else 0 := by
    simp [B]
  rw [hb]
  unfold Q Q₄ P
  constructor
  · simp only [mul_sum, ← sum_add_distrib]
    exact sum_le_sum fun t _ => (polynomial (unit x t) (unit x (t+1)) (step x t)).1
  · have h := sum_le_sum (s := S) fun t _ =>
      (polynomial (unit x t) (unit x (t+1)) (step x t)).2
    rw [sum_add_distrib, ← mul_sum, ← mul_sum] at h
    linarith

theorem harmonics (x c : ℝ) (S : Finset ℕ) :
    P x S - c * Q x S =
      ∑ t ∈ S, (cs (2*x) t - cs (4*x) t + c/2 * cs (2*x) (t+1) - c/2) := by
  unfold P Q
  rw [mul_sum, ← sum_sub_distrib]
  refine sum_congr rfl fun t _ => ?_
  have hc (i : ℕ) : cs (2*x) i = 1 - 2 * s x i ^ 2 := by
    unfold cs s
    rw [show 2 * π * ((3:ℝ)^i * (2*x)) = 2 * (2 * π * (3^i*x)) by ring,
      cos_two_mul']
    linarith [sin_sq_add_cos_sq (2 * π * (3^i*x))]
  have hd : cs (4*x) t = 2 * cs (2*x) t ^ 2 - 1 := by
    unfold cs
    rw [show 2 * π * ((3:ℝ)^t * (4*x)) = 2 * (2 * π * (3^t*(2*x))) by ring,
      cos_two_mul]
  rw [hd, hc, hc, step]
  ring

lemma sign_rule {x : ℝ} (hx : Irrational x) (i : ℕ) :
    s x i < 0 ↔ sig x i := by
  have he : s x i = sin (2 * π * frac x i) := by
    unfold s frac
    conv_lhs => rw [← Int.floor_add_fract ((3:ℝ)^i*x)]
    rw [show 2 * π * ((⌊(3:ℝ)^i*x⌋ : ℝ) + Int.fract ((3:ℝ)^i*x)) =
      2 * π * Int.fract ((3:ℝ)^i*x) + ↑⌊(3:ℝ)^i*x⌋ * (2*π) by ring,
      sin_add_int_mul_two_pi]
  unfold sig
  constructor
  · intro h
    by_contra! hlt
    rw [he] at h
    exact h.not_ge (sin_nonneg_of_nonneg_of_le_pi
      (mul_nonneg (by positivity) (frac_nonneg x i)) (by nlinarith [pi_pos]))
  · intro h
    refine lt_of_le_of_ne ?_ (nonzero hx i)
    rw [he, ← sin_sub_two_pi]
    exact sin_nonpos_of_nonpos_of_neg_pi_le (by nlinarith [frac_lt_one x i, pi_pos])
      (by nlinarith [pi_pos])

theorem flip_iff {x : ℝ} (hx : Irrational x) (i : ℕ) :
    s x i * s x (i+1) < 0 ↔ trit (2*x) i = 1 := by
  rw [trit_double_eq_one_iff, ← sign_rule hx, ← sign_rule hx, mul_neg_iff]
  rcases (nonzero hx i).lt_or_gt with hi | hi <;>
    rcases (nonzero hx (i+1)).lt_or_gt with hj | hj <;> grind

theorem flip_charge {x : ℝ} (hx : Irrational x) (A : Set ℕ) (N : ℕ) :
    (B x (sample A N) : ℝ) ≤ 2 * outer x N + 1 := by
  have hb : B x (sample A N) ≤ C (2*x) 1 N := by
    apply card_le_card
    intro i hi
    obtain ⟨hi, hf⟩ := mem_filter.mp hi
    exact mem_filter.mpr ⟨(mem_filter.mp hi).1, (flip_iff hx i).mp hf⟩
  unfold outer
  exact_mod_cast hb.trans (trit_one_double_count x N)

lemma abs_step (x : ℝ) (i : ℕ) :
    3 * |s x i| ≤ |s x (i+1)| + 4 * |s x i| ^ 3 := by
  have h := abs_add_le (s x (i+1)) (4 * s x i ^ 3)
  rw [show s x (i+1) + 4 * s x i ^ 3 = 3 * s x i by rw [step]; ring,
    abs_mul, abs_mul, abs_pow, abs_of_pos (by norm_num : (0:ℝ) < 3),
    abs_of_pos (by norm_num : (0:ℝ) < 4)] at h
  exact h

theorem l1_strong (x : ℝ) (N : ℕ) : ∑ i ∈ range N, |s x i| ≤ 1/2 + 2 * F x N := by
  have h : ∑ i ∈ range N, 2 * |s x i| ≤
      ∑ i ∈ range N, (|s x (i+1)| - |s x i| + 4 * s x i ^ 2) := by
    refine sum_le_sum fun i _ => ?_
    have h₁ := mul_le_mul_of_nonneg_left (unit x i) (sq_nonneg |s x i|)
    nlinarith [abs_step x i, sq_abs (s x i), abs_nonneg (s x i)]
  rw [← mul_sum, sum_add_distrib, sum_range_sub (fun i => |s x i|), ← mul_sum] at h
  unfold F
  linarith [unit x N, abs_nonneg (s x 0)]

theorem l1 (x : ℝ) (N : ℕ) : ∑ i ∈ range N, |s x i| ≤ 1 + 4 * F x N := by
  have hf : 0 ≤ F x N := by unfold F; positivity
  linarith [l1_strong x N]

theorem energy_diverges {x : ℝ} (hx : Irrational x) : Tendsto (F x) atTop atTop := by
  have hm : Monotone (F x) := by
    apply monotone_nat_of_le_succ
    intro n
    unfold F
    rw [sum_range_succ]
    exact le_add_of_nonneg_right (sq_nonneg _)
  apply hm.tendsto_atTop_atTop
  intro b
  by_contra! h
  have hs := summable_of_sum_range_le (f := fun i => s x i ^ 2)
    (fun _ => sq_nonneg _) (c := b) fun i => (h i).le
  have ht := hs.tendsto_atTop_zero
  obtain ⟨n, hn⟩ := eventually_atTop.1 (ht.eventually (gt_mem_nhds
    (by norm_num : (0:ℝ) < 1/4)))
  have hmono (i : ℕ) (hi : n ≤ i) : |s x n| ≤ |s x i| := by
    induction i, hi using Nat.le_induction with
    | base => exact le_rfl
    | succ i hi ih =>
      have hsmall : s x i ^ 2 < 1/4 := hn i hi
      have hz := mul_le_mul_of_nonneg_right hsmall.le (abs_nonneg (s x i))
      rw [← sq_abs (s x i)] at hz
      exact ih.trans (by nlinarith [abs_step x i, abs_nonneg (s x i)])
  obtain ⟨i, hi, hlt⟩ := ((eventually_ge_atTop n).and
    (ht.eventually (gt_mem_nhds (sq_pos_of_ne_zero (nonzero hx n))))).exists
  change s x i ^ 2 < s x n ^ 2 at hlt
  nlinarith [hmono i hi, sq_abs (s x n), sq_abs (s x i), abs_nonneg (s x n)]

/-- From J onward every index lies in a length-G interval starting at a second cut. -/
def Cover (A : Set ℕ) (G J : ℕ) : Prop :=
  ∀ i ≥ J, ∃ t r : ℕ, t ∈ A ∧ r < G ∧ i = t + 1 + r

variable {x : ℝ} {A : Set ℕ} {G J : ℕ}

lemma Cover.pos (hc : Cover A G J) : 0 < H G := by
  obtain ⟨_, r, _, hr, _⟩ := hc J le_rfl
  exact sum_pos (fun _ _ => by positivity) ⟨r, mem_range.mpr hr⟩

lemma sq_growth (x : ℝ) (i r : ℕ) : s x (i+r) ^ 2 ≤ 9 ^ r * s x i ^ 2 := by
  induction r with
  | zero => simp
  | succ r ih =>
    have h := growth (unit x (i+r)) (step x (i+r))
    rw [pow_succ (9:ℝ) r, ← add_assoc]
    nlinarith [sq_abs (s x (i+r)), sq_abs (s x (i+r+1)), abs_nonneg (s x (i+r+1))]

theorem cover_energy (hc : Cover A G J) (x : ℝ) (N : ℕ) :
    F x N ≤ F x J + H G * Q x (sample A N) := by
  choose! t r hm hr he using hc
  let U := (range N).filter fun i => J ≤ i
  have hu (i : ℕ) (hi : i ∈ U) : J ≤ i := (mem_filter.mp hi).2
  have tail : ∑ i ∈ U, s x i ^ 2 ≤
      ∑ p ∈ sample A N ×ˢ range G, (9:ℝ) ^ p.2 * s x (p.1+1) ^ 2 := by
    apply sum_le_sum_of_injOn (fun i => (t i, r i))
    · intro i hi j hj hij
      have h := Prod.mk.inj hij
      exact (he i (hu i hi)).trans (by rw [h.1, h.2]; exact (he j (hu j hj)).symm)
    · intro p hp
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hp
      have h := hu i hi
      have hn := mem_range.mp (mem_filter.mp hi).1
      have hh := he i h
      exact mem_product.mpr ⟨mem_filter.mpr ⟨mem_range.mpr (by omega), hm i h,
        by omega⟩, mem_range.mpr (hr i h)⟩
    · intro i hi
      exact (congrArg (fun k => s x k ^ 2) (he i (hu i hi))).le.trans
        (sq_growth x (t i+1) (r i))
    · exact fun _ _ _ => by positivity
  rw [sum_product] at tail
  simp only [← sum_mul, ← mul_sum] at tail
  have head : ∑ i ∈ (range N).filter (fun i => ¬ J ≤ i), s x i ^ 2 ≤ F x J := by
    exact sum_le_sum_of_subset_of_nonneg
      (fun i hi => mem_range.mpr (lt_of_not_ge (mem_filter.mp hi).2)) (by intros; positivity)
  unfold F
  rw [← sum_filter_add_sum_filter_not (range N) (fun i => J ≤ i), add_comm]
  exact add_le_add head tail

theorem sampled_diverges (hc : Cover A G J) (hx : Irrational x) :
    Tendsto (fun N => Q x (sample A N)) atTop atTop := by
  apply tendsto_atTop.2
  intro b
  filter_upwards [(energy_diverges hx).eventually_ge_atTop (F x J + H G * b)] with N hn
  exact le_of_mul_le_mul_left (le_of_add_le_add_left (hn.trans (cover_energy hc x N))) hc.pos

theorem sample_l1 (hc : Cover A G J) (x : ℝ) (N : ℕ) :
    ∑ t ∈ sample A N, |s x (t+1)| ≤ 1 + 2 * F x J + 2 * H G * Q x (sample A N) := by
  have h : ∑ t ∈ sample A N, |s x (t+1)| ≤ ∑ i ∈ range N, |s x i| := by
    apply sum_le_sum_of_injOn (fun t => t+1)
    · exact fun _ _ _ _ h => Nat.succ.inj h
    · intro i hi
      obtain ⟨t, ht, rfl⟩ := mem_image.mp hi
      exact mem_range.mpr (mem_filter.mp ht).2.2
    · exact fun _ _ => le_rfl
    · exact fun _ _ _ => abs_nonneg _
  linarith [l1_strong x N, cover_energy hc x N]

/-- Tangent inequality for interpolation between moments 1, 2 and 4. -/
theorem tangent (x : ℝ) (S : Finset ℕ) {r : ℝ} (hr : 0 ≤ r) :
    3 * r^2 * Q x S ≤ Q₄ x S + 2*r^3 * ∑ t ∈ S, |s x (t+1)| := by
  unfold Q Q₄
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  refine sum_le_sum fun t _ => ?_
  generalize s x (t+1) = y
  rw [← sq_abs y, ← show |y| ^ 4 = y ^ 4 by rw [show 4 = 2*2 by decide, pow_mul, sq_abs, pow_mul]]
  linarith [show 0 ≤ |y| * (|y| + 2*r) * (|y|-r)^2 by positivity]

theorem holder (x : ℝ) (S : Finset ℕ) :
    Q x S ^ 3 ≤ (∑ t ∈ S, |s x (t+1)|) ^ 2 * Q₄ x S := by
  let L := ∑ t ∈ S, |s x (t+1)|
  have hL : Q x S ≤ L := by
    refine sum_le_sum fun t _ => ?_
    nlinarith [unit x (t+1), sq_abs (s x (t+1)), abs_nonneg (s x (t+1))]
  have hq : 0 ≤ Q x S := by unfold Q; positivity
  change _ ≤ L ^ 2 * _
  by_cases h : 0 < L
  · have ht := tangent x S (r := Q x S / L) (by positivity)
    change _ ≤ _ + _ * L at ht
    field_simp at ht
    linarith
  · rw [show Q x S = 0 by linarith]
    unfold Q₄
    simp only [zero_pow (by decide : 3 ≠ 0)]
    positivity

/-- An additive error independent of N, retaining the exact leading coefficient. -/
theorem fourth_credit (hc : Cover A G J) (x : ℝ) (N : ℕ) :
    1/(4 * H G ^ 2) * Q x (sample A N) ≤
      Q₄ x (sample A N) + 2 * (1/(2 * H G)) ^ 3 * (1 + 2 * F x J) := by
  have hp := hc.pos
  have ht := tangent x (sample A N) (r := 1/(2 * H G)) (by positivity)
  have hl := mul_le_mul_of_nonneg_left (sample_l1 hc x N)
    (show 0 ≤ 2 * (1/(2 * H G)) ^ 3 by positivity)
  have he : 1/(4 * H G ^ 2) =
      3 * (1/(2 * H G)) ^ 2 - 2 * (1/(2 * H G)) ^ 3 * (2 * H G) := by
    field_simp
    ring
  rw [he]
  linarith

lemma absorb {q : ℕ → ℝ} (hq : Tendsto q atTop atTop) {d : ℝ} (hd : 0 < d) (e : ℝ) :
    ∀ᶠ n in atTop, e ≤ d * q n := by
  filter_upwards [hq.eventually_ge_atTop (e / d)] with n hn
  rwa [← div_le_iff₀' hd]

theorem fourth_liminf (hc : Cover A G J) (hx : Irrational x) :
    1/(4 * H G ^ 2) ≤ liminf (fun N => Q₄ x (sample A N) / Q x (sample A N)) atTop := by
  have hq := sampled_diverges hc hx
  have hp := hq.eventually_gt_atTop 0
  have hb : ∀ᶠ N in atTop, Q₄ x (sample A N) / Q x (sample A N) ≤ 1 := by
    filter_upwards [hp] with N hn
    rw [div_le_iff₀ hn, one_mul]
    refine sum_le_sum fun i _ => ?_
    have h : s x (i+1) ^ 2 ≤ 1 := by
      nlinarith [unit x (i+1), sq_abs (s x (i+1)), abs_nonneg (s x (i+1))]
    nlinarith [sq_nonneg (s x (i+1))]
  apply le_of_forall_lt_imp_le_of_dense
  intro b hb'
  apply le_liminf_of_le (isCoboundedUnder_ge_of_eventually_le _ hb)
  filter_upwards [hp, absorb hq (sub_pos.mpr hb')
    (2 * (1/(2 * H G)) ^ 3 * (1 + 2 * F x J))] with N hn he
  rw [le_div_iff₀ hn]
  linarith [fourth_credit hc x N]

def threshold (G : ℕ) : ℝ := 2/3 + 2/(81 * H G ^ 2)

theorem relative_bound (hc : Cover A G J) (x : ℝ) (N : ℕ) :
    threshold G * Q x (sample A N) ≤ P x (sample A N) + 224/81 * B x (sample A N) +
      8/81 * (2 * (1/(2 * H G)) ^ 3 * (1 + 2 * F x J)) := by
  have hp := hc.pos
  have he : threshold G = 2/3 + 8/81 * (1/(4 * H G ^ 2)) := by
    unfold threshold
    field_simp
    ring
  rw [he]
  linarith [(charges x (sample A N)).1, fourth_credit hc x N]

lemma ratio_upper (hc : Cover A G J) (hx : Irrational x) :
    ∀ᶠ N in atTop, |P x (sample A N) / Q x (sample A N)| ≤ 2 + 4 * H G := by
  have hq := sampled_diverges hc hx
  filter_upwards [hq.eventually_gt_atTop 0, hq.eventually_ge_atTop (1 + 2*F x J)] with N hp hn
  rw [abs_div, abs_of_pos hp, div_le_iff₀ hp]
  have h : |P x (sample A N)| ≤ 2 * ∑ t ∈ sample A N, |s x (t+1)| := by
    rw [mul_sum]
    apply (abs_sum_le_sum_abs _ _).trans
    refine sum_le_sum fun i _ => ?_
    rw [mul_assoc, abs_mul, abs_of_pos (by norm_num : (0:ℝ) < 2)]
    apply mul_le_mul_of_nonneg_left _ (by norm_num)
    rw [abs_mul]
    exact mul_le_of_le_one_left (abs_nonneg _) (unit x i)
  change 1 + 2*F x J ≤ Q x (sample A N) at hn
  linarith [sample_l1 hc x N]

/-- A strict relative undershoot gives flips and *both* digit counts on common prefixes. -/
theorem ratio_test (hc : Cover A G J) (hx : Irrational x)
    (hu : liminf (fun N => P x (sample A N) / Q x (sample A N)) atTop < threshold G) :
    ∃ d : ℝ, 0 < d ∧ ∃ᶠ N in atTop,
      d * Q x (sample A N) ≤ B x (sample A N) ∧
      d * Q x (sample A N) ≤ outer x N := by
  obtain ⟨b, hb, hlt⟩ := exists_between hu
  have hf := frequently_lt_of_liminf_lt
    (isCoboundedUnder_ge_of_eventually_le _ ((ratio_upper hc hx).mono fun _ h => (abs_le.mp h).2)) hb
  have hq := sampled_diverges hc hx
  let d := (threshold G - b) / 12
  have hd : 0 < d := by unfold d; linarith
  refine ⟨d, hd, ?_⟩
  have he := absorb hq hd (8/81 * (2 * (1/(2 * H G)) ^ 3 * (1 + 2 * F x J)) + 3)
  apply (hf.and_eventually ((hq.eventually_gt_atTop 0).and he)).mono
  rintro N ⟨hn, hp, herr⟩
  have h := (div_lt_iff₀ hp).mp hn
  have h₀ := relative_bound hc x N
  have h₁ := flip_charge hx A N
  have h₂ : 0 ≤ d * Q x (sample A N) := mul_nonneg hd.le hp.le
  dsimp [d] at *
  constructor <;> linarith

theorem ratio_test_original (hc : Cover A G J) (hx : Irrational x)
    (hu : liminf (fun N => P x (sample A N) / Q x (sample A N)) atTop < 2/3 + 1/(162 * H G ^ 2)) :
    ∃ d : ℝ, 0 < d ∧ ∃ᶠ N in atTop,
      d * Q x (sample A N) ≤ B x (sample A N) ∧
      d * Q x (sample A N) ≤ outer x N := by
  apply ratio_test hc hx
  refine hu.trans_le (add_le_add_right ?_ _)
  have hp := hc.pos
  field_simp
  norm_num

theorem recurrence (hc : Cover A G J) (hx : Irrational x)
    (hu : liminf (fun N => P x (sample A N) / Q x (sample A N)) atTop < threshold G) :
    ∀ m : ℕ, ∃ N, m ≤ C x 0 N ∧ m ≤ C x 2 N := by
  obtain ⟨d, hd, hf⟩ := ratio_test hc hx hu
  intro m
  obtain ⟨N, ⟨_, h⟩, hm⟩ := (hf.and_eventually
    (absorb (sampled_diverges hc hx) hd m)).exists
  refine ⟨N, le_min_iff.mp ?_⟩
  have h' : (m : ℝ) ≤ outer x N := hm.trans h
  unfold outer at h'
  exact_mod_cast h'

/-! ## Fourth-root transfer

Use extended-real liminfs so that a sequence tending to positive infinity cannot
trigger a spurious strict undershoot from the real convention for unbounded suprema.
-/

def K : ℝ := 4 - √2
def aMinus : ℝ := √2 / 150
def root (N : ℕ) := (N : ℝ) ^ (1/4 : ℝ)
def score (x : ℝ) (A : Set ℕ) (N : ℕ) := P x (sample A N) - Q x (sample A N) / 6
def weight (k : ℝ) (G : ℕ) := 9 + 32 * k * H G / 3
def defect (x σ : ℝ) (d : ℤ) (N : ℕ) :=
  σ * (∑ i ∈ range N, s x i) - √2 * F x N + 9 * C x d N

lemma K_range : 0 < K ∧ K < 3 := by
  unfold K
  constructor <;> nlinarith [sq_sqrt (by norm_num : (0:ℝ) ≤ 2), sqrt_nonneg 2]

lemma root_diverges : Tendsto root atTop atTop :=
  (tendsto_rpow_atTop (by norm_num : (0:ℝ) < 1/4)).comp tendsto_natCast_atTop_atTop

lemma coeff_pos {k : ℝ} (hk : 2 - √2 ≤ k) : 0 < k := by
  nlinarith [sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]

theorem defect_bound {k : ℝ} (hk : 2 - √2 ≤ k) (hc : Cover A G J) (hx : Irrational x) {σ : ℝ} (hs : |σ| ≤ 1)
    {d : ℤ} (hd : d = 0 ∨ d = 2) (N : ℕ) :
    defect x σ d N ≤ 2 * k * H G * score x A N + weight k G * C x d N +
      (1 + k * F x J + 16/3 * k * H G) := by
  have hkpos := coeff_pos hk
  have hl : σ * (∑ i ∈ range N, s x i) ≤ 1/2 + 2 * F x N := by
    rw [mul_sum]
    apply le_trans _ (l1_strong x N)
    refine sum_le_sum fun i _ => (le_abs_self _).trans ?_
    rw [abs_mul]
    exact mul_le_of_le_one_left (abs_nonneg _) hs
  have ho : outer x N ≤ C x d N := by
    unfold outer
    rcases hd with rfl | rfl <;> exact_mod_cast (by omega : min (C x 0 N) (C x 2 N) ≤ _)
  have hb : (B x (sample A N) : ℝ) ≤ 2 * C x d N + 1 := by
    linarith [flip_charge hx A N]
  have hq : Q x (sample A N) ≤ 2 * score x A N + 16/3 * (2 * C x d N + 1) := by
    unfold score
    linarith [(charges x (sample A N)).2]
  have hf := (cover_energy hc x N).trans
    (add_le_add_right (mul_le_mul_of_nonneg_left hq hc.pos.le) _)
  have hm := mul_le_mul_of_nonneg_left hf hkpos.le
  have h₀ : defect x σ d N ≤ 1 + k * F x N + 9 * C x d N := by
    unfold defect
    have hf₀ : 0 ≤ F x N := by unfold F; positivity
    linarith [mul_le_mul_of_nonneg_right hk hf₀]
  unfold weight
  linarith

/-- The precise lower estimate required from GF-578 for one sign, weakened
to the common constant. This is an external input to the fourth-root theorems. -/
def DefectInput (x σ : ℝ) (d : ℤ) : Prop :=
  (aMinus : EReal) ≤ liminf (fun N => ((defect x σ d N / root N : ℝ) : EReal)) atTop

theorem fourth_transfer {k : ℝ} (hk : 2 - √2 ≤ k) (hc : Cover A G J) (hx : Irrational x) {σ : ℝ} (hs : |σ| ≤ 1)
    {d : ℤ} (hd : d = 0 ∨ d = 2) (hg : DefectInput x σ d) :
    (aMinus : EReal) ≤ liminf (fun N =>
      (((2 * k * H G * score x A N + weight k G * C x d N) / root N : ℝ) : EReal)) atTop := by
  by_contra! h
  obtain ⟨b, hb, hba⟩ := EReal.exists_between_coe_real h
  obtain ⟨c, hbc, hca⟩ := exists_between (EReal.coe_lt_coe_iff.mp hba)
  have hf := frequently_lt_of_liminf_lt (h := hb)
  have he := eventually_lt_of_lt_liminf ((EReal.coe_lt_coe hca).trans_le hg)
  have ha := absorb root_diverges (sub_pos.mpr hbc) (1 + k * F x J + 16/3 * k * H G)
  obtain ⟨N, hn, hcN, hp, haN⟩ :=
    (hf.and_eventually (he.and ((root_diverges.eventually_gt_atTop 0).and ha))).exists
  have hu := (div_lt_iff₀ hp).mp (EReal.coe_lt_coe_iff.mp hn)
  have hl := (lt_div_iff₀ hp).mp (EReal.coe_lt_coe_iff.mp hcN)
  linarith [defect_bound hk hc hx hs hd N]

theorem fourth_test {k : ℝ} (hk : 2 - √2 ≤ k) (hc : Cover A G J) (hx : Irrational x)
    (hg₀ : DefectInput x (-1) 0) (hg₂ : DefectInput x 1 2)
    (hu : liminf (fun N => ((score x A N / root N : ℝ) : EReal)) atTop <
      ↑(aMinus / (2 * k * H G))) :
    ∃ δ : ℝ, 0 < δ ∧ ∃ᶠ N in atTop, δ * root N ≤ outer x N := by
  obtain ⟨b, hb, hba⟩ := EReal.exists_between_coe_real hu
  have hkpos := coeff_pos hk
  have hh := hc.pos
  have hpos : 0 < 2 * k * H G := by positivity
  have hw : 0 < weight k G := by unfold weight; positivity
  obtain ⟨c, hbc, hca⟩ := exists_between
    ((lt_div_iff₀' hpos).mp (EReal.coe_lt_coe_iff.mp hba))
  have h₀ := fourth_transfer hk hc hx (by norm_num : |(-1:ℝ)| ≤ 1) (Or.inl rfl) hg₀
  have h₂ := fourth_transfer hk hc hx (by norm_num : |(1:ℝ)| ≤ 1) (Or.inr rfl) hg₂
  have hf := frequently_lt_of_liminf_lt (h := hb)
  have he₀ := eventually_lt_of_lt_liminf ((EReal.coe_lt_coe hca).trans_le h₀)
  have he₂ := eventually_lt_of_lt_liminf ((EReal.coe_lt_coe hca).trans_le h₂)
  refine ⟨(c - 2 * k * H G * b) / weight k G, div_pos (sub_pos.mpr hbc) hw, ?_⟩
  apply (hf.and_eventually (he₀.and (he₂.and (root_diverges.eventually_gt_atTop 0)))).mono
  rintro N ⟨hn, hc₀, hc₂, hp⟩
  have h := mul_lt_mul_of_pos_left ((div_lt_iff₀ hp).mp (EReal.coe_lt_coe_iff.mp hn)) hpos
  have hl := (lt_div_iff₀ hp).mp (EReal.coe_lt_coe_iff.mp hc₀)
  have hr := (lt_div_iff₀ hp).mp (EReal.coe_lt_coe_iff.mp hc₂)
  unfold outer
  rw [Nat.cast_min, le_min_iff, div_mul_eq_mul_div]
  constructor <;> rw [div_le_iff₀ hw] <;> linarith

theorem fourth_transfer_original (hc : Cover A G J) (hx : Irrational x) {σ : ℝ} (hs : |σ| ≤ 1)
    {d : ℤ} (hd : d = 0 ∨ d = 2) (hg : DefectInput x σ d) :
    (aMinus : EReal) ≤ liminf (fun N =>
      (((2 * K * H G * score x A N + weight K G * C x d N) / root N : ℝ) : EReal)) atTop := by
  exact fourth_transfer (by unfold K; linarith) hc hx hs hd hg

/-! ## Transfer from the unaltered Pell numerators -/

/-- h is the numerator, m the product, i the true cut. The strict lower
inequality on m excludes the initial row m = 1 in the exact floor argument. -/
def Row (h m i : ℕ) : Prop := h^2 = 1 + 8 * m^2 ∧ 3^i < m

theorem row_of_pell {p q i : ℕ}
    (hn : p^2 = 2*q^2+1 ∨ 2*q^2 = p^2+1) (hm : 3^i < p*q) :
    Row (p^2 + 2*q^2) (p*q) i := by
  refine ⟨?_, hm⟩
  rcases hn with hn | hn
  · rw [hn, mul_pow, hn]
    ring
  · nlinarith [congrArg (fun z : ℕ => z^2) hn, congrArg (fun z : ℕ => z*p^2) hn]

def reader (h m i : ℕ) : ℝ := 3^i * (h:ℝ) / m

lemma row_error {h m i : ℕ} (hr : Row h m i) :
    0 < reader h m i - 2 * (3^i * √2) ∧
    (reader h m i - 2 * (3^i * √2)) * m < 1 := by
  have hm : (3:ℝ)^i < m := by exact_mod_cast hr.2
  have hp : 0 < (m:ℝ) := lt_trans (by positivity) hm
  have hn : (h:ℝ)^2 = 1 + 8 * (m:ℝ)^2 := by exact_mod_cast hr.1
  have he : ((h:ℝ) - 2*m*√2) * (h + 2*m*√2) = 1 := by
    nlinarith [congrArg (fun z : ℝ => (m:ℝ)^2 * z) (sq_sqrt (by norm_num : (0:ℝ) ≤ 2))]
  have hd : 0 < (h:ℝ) - 2*m*√2 :=
    pos_of_mul_pos_left (by rw [he]; norm_num) (by positivity)
  have hs : (3:ℝ)^i < (h:ℝ) + 2*m*√2 := by
    have hx : 1 < √2 := by nlinarith [sq_sqrt (by norm_num : (0:ℝ) ≤ 2), sqrt_nonneg 2]
    nlinarith [Nat.cast_nonneg (α := ℝ) h]
  unfold reader
  constructor
  · rw [sub_pos, lt_div_iff₀ hp]
    linarith [mul_pos (show 0 < (3:ℝ)^i by positivity) hd]
  · rw [sub_mul, div_mul_cancel₀ _ hp.ne']
    linarith [mul_lt_mul_of_pos_left hs hd]

theorem exact_floor {h m i : ℕ} (hr : Row h m i) :
    ⌊reader h m i⌋ = ⌊2 * (3^i * √2)⌋ := by
  let k := ⌊reader h m i⌋
  have hm : (3:ℝ)^i < m := by exact_mod_cast hr.2
  have hp : 0 < (m:ℝ) := lt_trans (by positivity) hm
  have hu : (k:ℝ) * m ≤ 3^i * (h:ℝ) := (le_div_iff₀ hp).mp (Int.floor_le (reader h m i))
  have hi : k * (m:ℤ) ≤ 3^i * (h:ℤ) := by exact_mod_cast hu
  have hne : k * (m:ℤ) ≠ 3^i * (h:ℤ) := by
    intro he
    have hn : (h:ℤ)^2 = 1 + 8 * (m:ℤ)^2 := by exact_mod_cast hr.1
    have hd : (m:ℤ) ∣ (↑(3^i : ℕ) : ℤ) := by
      refine ⟨k * h - 8 * 3^i * m, ?_⟩
      push_cast
      linarith [congrArg (fun z : ℤ => z * h) he,
        congrArg (fun z : ℤ => 3^i * z) hn]
    exact (not_le.mpr hr.2) (Nat.le_of_dvd (by positivity) (Int.natCast_dvd_natCast.mp hd))
  have hgap : (k:ℝ) * m + 1 ≤ 3^i * (h:ℝ) := by
    exact_mod_cast (show k * (m:ℤ) + 1 ≤ 3^i * (h:ℤ) by omega)
  obtain ⟨hl, he⟩ := row_error hr
  apply Eq.symm
  apply Int.floor_eq_iff.mpr
  constructor
  · change (k:ℝ) ≤ _
    rw [sub_mul, reader, div_mul_cancel₀ _ hp.ne'] at he
    apply le_of_mul_le_mul_right _ hp
    linarith
  · linarith [Int.lt_floor_add_one (reader h m i)]

theorem sign_parity {x : ℝ} (hx : Irrational x) (i : ℕ) :
    s x i < 0 ↔ ⌊2 * (3^i * x)⌋ % 2 = 1 := by
  rw [sign_rule hx]
  let k := ⌊(3:ℝ)^i*x⌋
  have he : (k : ℝ) + frac x i = 3^i*x := Int.floor_add_fract _
  unfold sig
  by_cases h : 1/2 ≤ frac x i
  · have hf : ⌊2 * (3^i*x)⌋ = 2*k + 1 := by
      apply Int.floor_eq_iff.mpr
      push_cast
      constructor <;> linarith [frac_lt_one x i]
    rw [hf]
    exact iff_of_true h (by omega)
  · have hf : ⌊2 * (3^i*x)⌋ = 2*k := by
      apply Int.floor_eq_iff.mpr
      push_cast
      constructor <;> linarith [frac_nonneg x i]
    rw [hf]
    exact iff_of_false h (by omega)

theorem row_sign {h m i : ℕ} (hr : Row h m i) :
    s (√2) i < 0 ↔ ⌊reader h m i⌋ % 2 = 1 := by
  rw [exact_floor hr, sign_parity irrational_sqrt_two]

def wave (h m : ℕ → ℕ) (i : ℕ) := sin (π * reader (h i) (m i) i)

lemma wave_error {h m : ℕ → ℕ} {i : ℕ} (hr : Row (h i) (m i) i) :
    |wave h m i - s (√2) i| ≤ π * (1/3 : ℝ)^i := by
  obtain ⟨hl, hu⟩ := row_error hr
  have hm : (3:ℝ)^i < m i := by exact_mod_cast hr.2
  unfold wave s
  apply (abs_sin_sub_sin_le _ _).trans
  rw [show π * reader (h i) (m i) i - 2 * π * (3^i*√2) =
    π * (reader (h i) (m i) i - 2*(3^i*√2)) by ring, abs_of_pos (mul_pos pi_pos hl)]
  apply mul_le_mul_of_nonneg_left _ pi_pos.le
  rw [div_pow, one_pow, le_div_iff₀ (by positivity : 0 < (3:ℝ)^i)]
  exact (mul_lt_mul_of_pos_left hm hl).le.trans hu.le

/-- Supply the actual H and M indexed by cut on each pair, with arbitrary
values elsewhere. No freedom to choose the power at either endpoint. -/
def Rows (A : Set ℕ) (h m : ℕ → ℕ) : Prop :=
  ∀ i ∈ A, Row (h i) (m i) i ∧ Row (h (i+1)) (m (i+1)) (i+1)

def rowP (A : Set ℕ) (h m : ℕ → ℕ) (N : ℕ) :=
  ∑ i ∈ sample A N, 2 * wave h m i * wave h m (i+1)
def rowQ (A : Set ℕ) (h m : ℕ → ℕ) (N : ℕ) :=
  ∑ i ∈ sample A N, wave h m (i+1) ^ 2

lemma pair_error {u v y w e : ℝ} (c : ℝ) (hv : |v| ≤ 1) (hy : |y| ≤ 1)
    (hw : |w| ≤ 1) (huv : |u-v| ≤ e) (hyw : |y-w| ≤ e) :
    |(2*v*w - c*w^2) - (2*u*y - c*y^2)| ≤ (4 + 2*|c|) * e := by
  have h₁ : |(u-v)*y| ≤ e := by
    rw [abs_mul]
    exact (mul_le_of_le_one_right (abs_nonneg _) hy).trans huv
  have h₂ : |(y-w)*v| ≤ e := by
    rw [abs_mul]
    exact (mul_le_of_le_one_right (abs_nonneg _) hv).trans hyw
  have h₃ : |c * ((y-w)*(y+w))| ≤ |c| * (e*2) := by
    rw [abs_mul, abs_mul]
    exact mul_le_mul_of_nonneg_left (mul_le_mul hyw (by linarith [abs_add_le y w])
      (abs_nonneg _) ((abs_nonneg _).trans hyw)) (abs_nonneg _)
  rw [abs_le] at *
  constructor <;> linarith

variable {h m : ℕ → ℕ}

theorem row_transfer (hr : Rows A h m) (c : ℝ) (N : ℕ) :
    |(P (√2) (sample A N) - c * Q (√2) (sample A N)) -
      (rowP A h m N - c * rowQ A h m N)| ≤ (4 + 2*|c|) * π * (3/2) := by
  unfold P Q rowP rowQ
  rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_sub_distrib, ← sum_sub_distrib]
  apply (abs_sum_le_sum_abs _ _).trans
  calc
    _ ≤ ∑ i ∈ sample A N, (4 + 2*|c|) * (π * (1/3 : ℝ)^i) := by
      refine sum_le_sum fun i hi => ?_
      obtain ⟨h₁, h₂⟩ := hr i (mem_filter.mp hi).2.1
      apply pair_error c (unit _ _) (abs_sin_le_one _) (unit _ _) (wave_error h₁)
      apply (wave_error h₂).trans
      rw [pow_succ]
      linarith [show 0 < π * (1/3:ℝ)^i by positivity]
    _ ≤ ∑ i ∈ range N, (4 + 2*|c|) * (π * (1/3 : ℝ)^i) :=
      sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (by intros; positivity)
    _ ≤ _ := by
      simp only [← mul_sum]
      rw [mul_assoc, geom_sum_eq (by norm_num : (1/3:ℝ) ≠ 1)]
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      apply mul_le_mul_of_nonneg_left _ pi_pos.le
      norm_num
      linarith [show 0 < (1/3:ℝ)^N by positivity]

theorem row_ratio_test (hc : Cover A G J) (hr : Rows A h m)
    (hu : liminf (fun N => ((rowP A h m N / rowQ A h m N : ℝ) : EReal)) atTop <
      ↑(threshold G)) :
    ∀ k : ℕ, ∃ N, k ≤ C (√2) 0 N ∧ k ≤ C (√2) 2 N := by
  apply recurrence hc irrational_sqrt_two
  obtain ⟨b, hb, hbt⟩ := EReal.exists_between_coe_real hu
  obtain ⟨c, hbc, hct⟩ := exists_between (EReal.coe_lt_coe_iff.mp hbt)
  have hf := frequently_lt_of_liminf_lt (h := hb)
  have hq := sampled_diverges hc irrational_sqrt_two
  have he := absorb hq (sub_pos.mpr hbc) ((4 + 2*|b|) * π * (3/2))
  have hs : ∃ᶠ N in atTop, P (√2) (sample A N) / Q (√2) (sample A N) ≤ c := by
    apply (hf.and_eventually ((hq.eventually_gt_atTop 0).and he)).mono
    rintro N ⟨hn, hp, herr⟩
    have h₀ : rowP A h m N ≤ b * rowQ A h m N := by
      have hnn : 0 ≤ rowQ A h m N := by unfold rowQ; positivity
      rcases hnn.eq_or_lt with hz | hz
      · have z : ∀ i ∈ sample A N, wave h m (i+1) = 0 := by
          intro i hi
          have hl : wave h m (i+1)^2 ≤ rowQ A h m N :=
            single_le_sum (f := fun j => wave h m (j+1)^2) (by intros; positivity) hi
          nlinarith
        rw [← hz, mul_zero]
        exact le_of_eq (sum_eq_zero fun i hi => by rw [z i hi, mul_zero])
      · exact ((div_lt_iff₀ hz).mp (EReal.coe_lt_coe_iff.mp hn)).le
    rw [div_le_iff₀ hp]
    linarith [(abs_le.mp (row_transfer hr b N)).2]
  refine lt_of_le_of_lt (liminf_le_of_frequently_le hs ?_) hct
  refine ⟨-(2 + 4 * H G), ?_⟩
  exact (ratio_upper hc irrational_sqrt_two).mono fun _ h => (abs_le.mp h).1

theorem row_fourth_test {k : ℝ} (hk : 2 - √2 ≤ k) (hc : Cover A G J) (hr : Rows A h m)
    (hg₀ : DefectInput (√2) (-1) 0) (hg₂ : DefectInput (√2) 1 2)
    (hu : liminf (fun N => (((rowP A h m N - rowQ A h m N / 6) / root N : ℝ) : EReal))
      atTop < ↑(aMinus / (2 * k * H G))) :
    ∃ δ : ℝ, 0 < δ ∧ ∃ᶠ N in atTop, δ * root N ≤ outer (√2) N := by
  apply fourth_test hk hc irrational_sqrt_two hg₀ hg₂
  obtain ⟨b, hb, hbt⟩ := EReal.exists_between_coe_real hu
  obtain ⟨c, hbc, hct⟩ := exists_between (EReal.coe_lt_coe_iff.mp hbt)
  have hf := frequently_lt_of_liminf_lt (h := hb)
  have he := absorb root_diverges (sub_pos.mpr hbc) ((4 + 2*|(1/6:ℝ)|) * π * (3/2))
  refine lt_of_le_of_lt (liminf_le_of_frequently_le ?_) (EReal.coe_lt_coe hct)
  apply (hf.and_eventually ((root_diverges.eventually_gt_atTop 0).and he)).mono
  rintro N ⟨hn, hp, herr⟩
  have h₀ := (div_lt_iff₀ hp).mp (EReal.coe_lt_coe_iff.mp hn)
  rw [EReal.coe_le_coe_iff, div_le_iff₀ hp]
  unfold score
  linarith [(abs_le.mp (row_transfer hr (1/6) N)).2]

/-! ## The actual initialized rows indexed by exponent -/

def pell : ℕ → ℕ × ℕ
  | 0 => (1, 0)
  | n+1 => ((pell n).1 + 2*(pell n).2, (pell n).1 + (pell n).2)

def M (n : ℕ) := (pell n).1 * (pell n).2
def numerator (n : ℕ) := (pell n).1 ^ 2 + 2 * (pell n).2 ^ 2
def cut (n : ℕ) := Nat.log 3 (M n)

theorem pell_pow (n : ℕ) :
    ((pell n).1 : ℝ) + (pell n).2 * √2 = (1 + √2)^n := by
  induction n with
  | zero => simp [pell]
  | succ n ih =>
    rw [pow_succ, ← ih, pell]
    push_cast
    nlinarith [congrArg (fun z : ℝ => (pell n).2 * z)
      (sq_sqrt (by norm_num : (0:ℝ) ≤ 2))]

lemma pell_norm (n : ℕ) :
    (pell n).1^2 = 2*(pell n).2^2 + 1 ∨ 2*(pell n).2^2 = (pell n).1^2 + 1 := by
  induction n with
  | zero => simp [pell]
  | succ n ih =>
    simp only [pell]
    rcases ih with h | h
    · right; nlinarith
    · left; nlinarith

lemma pell_size (n : ℕ) : 1 ≤ (pell n).1 ∧ n ≤ (pell n).2 := by
  induction n with
  | zero => simp [pell]
  | succ n ih => simp only [pell]; omega

lemma three_dvd_of_power {a i : ℕ} (ha : 1 < a) (h : a ∣ 3^i) : 3 ∣ a := by
  obtain ⟨p, hp, hd⟩ := Nat.exists_prime_and_dvd ha.ne'
  have he := (Nat.prime_dvd_prime_iff_eq hp Nat.prime_three).mp
    (hp.dvd_of_dvd_pow (hd.trans h))
  rwa [← he]

theorem actual_row (n : ℕ) (hn : 2 ≤ n) : Row (numerator n) (M n) (cut n) := by
  have hp : 1 < (pell n).1 := by
    cases n with
    | zero => omega
    | succ n => simp only [pell]; have := pell_size n; omega
  have hq := hn.trans (pell_size n).2
  apply row_of_pell (pell_norm n)
  apply lt_of_le_of_ne (Nat.pow_log_le_self 3 (show M n ≠ 0 by unfold M; positivity))
  intro he
  have h₁ := three_dvd_of_power hp (he ▸ Nat.dvd_mul_right (pell n).1 (pell n).2 :
    (pell n).1 ∣ 3^(cut n))
  have h₂ := three_dvd_of_power hq (he ▸ Nat.dvd_mul_left (pell n).2 (pell n).1 :
    (pell n).2 ∣ 3^(cut n))
  have h₃ : 3 ∣ (pell n).1 ^ 2 := by rw [sq]; exact dvd_mul_of_dvd_left h₁ _
  have h₄ : 3 ∣ 2 * (pell n).2 ^ 2 := by
    rw [sq]
    exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_left h₂ _) _
  rcases pell_norm n with h | h <;> omega

/-- r maps the two cuts of each selected pair to 2n and 2n+1.
Only the clock identities are required here. -/
def Clock (A : Set ℕ) (r : ℕ → ℕ) : Prop :=
  ∀ t ∈ A, ∃ n ≥ 1, r t = 2*n ∧ r (t+1) = 2*n+1 ∧
    cut (2*n) = t ∧ cut (2*n+1) = t+1

theorem Clock.rows {r : ℕ → ℕ} (hc : Clock A r) :
    Rows A (numerator ∘ r) (M ∘ r) := by
  intro t ht
  obtain ⟨n, hn, ha, hb, h₁, h₂⟩ := hc t ht
  simp only [Function.comp_apply, ha, hb]
  have left := actual_row (2*n) (by omega)
  have right := actual_row (2*n+1) (by omega)
  rw [h₁] at left
  rw [h₂] at right
  exact ⟨left, right⟩

theorem pell_ratio_test {r : ℕ → ℕ} (hc : Cover A G J) (hr : Clock A r)
    (hu : liminf (fun N => ((rowP A (numerator ∘ r) (M ∘ r) N /
      rowQ A (numerator ∘ r) (M ∘ r) N : ℝ) : EReal)) atTop < ↑(threshold G)) :
    ∀ k : ℕ, ∃ N, k ≤ C (√2) 0 N ∧ k ≤ C (√2) 2 N :=
  row_ratio_test hc hr.rows hu

theorem pell_fourth_test {r : ℕ → ℕ} (hc : Cover A G J) (hr : Clock A r)
    (hg₀ : DefectInput (√2) (-1) 0) (hg₂ : DefectInput (√2) 1 2)
    (hu : liminf (fun N => (((rowP A (numerator ∘ r) (M ∘ r) N -
      rowQ A (numerator ∘ r) (M ∘ r) N / 6) / root N : ℝ) : EReal)) atTop <
      ↑(aMinus / (2 * (2 - √2) * H G))) :
    ∃ δ : ℝ, 0 < δ ∧ ∃ᶠ N in atTop, δ * root N ≤ outer (√2) N :=
  row_fourth_test le_rfl hc hr.rows hg₀ hg₂ hu

/-- A start in every late length-G window yields the required cover. -/
theorem cover_of_gaps
    (h : ∀ i ≥ J, ∃ t ∈ A, i ≤ t ∧ t < i + G) : Cover A G (J+G) := by
  intro i hi
  obtain ⟨t, ht, hlo, hhi⟩ := h (i-G) (by omega)
  exact ⟨t, i-(t+1), ht, by omega, by omega⟩

/-- Disjointness lets us assign a single exponent to each endpoint. -/
theorem clock_of_pairs (hdis : ∀ t ∈ A, t+1 ∉ A)
    (hp : ∀ t ∈ A, ∃ n ≥ 1, cut (2*n) = t ∧ cut (2*n+1) = t+1) :
    ∃ r, Clock A r := by
  choose! n hn h₁ h₂ using hp
  refine ⟨fun i => if i ∈ A then 2*n i else 2*n (i-1)+1, ?_⟩
  intro t ht
  exact ⟨n t, hn t ht, by simp [ht], by simp [hdis t ht], h₁ t ht, h₂ t ht⟩

theorem pell_flip_iff {r : ℕ → ℕ} (hr : Clock A r) {t : ℕ} (ht : t ∈ A) :
    s (√2) t * s (√2) (t+1) < 0 ↔
      ⌊reader (numerator (r t)) (M (r t)) t⌋ % 2 ≠
        ⌊reader (numerator (r (t+1))) (M (r (t+1))) (t+1)⌋ % 2 := by
  obtain ⟨ha, hb⟩ := hr.rows t ht
  have h₁ := row_sign ha
  have h₂ := row_sign hb
  simp only [Function.comp_apply] at h₁ h₂
  rw [flip_iff irrational_sqrt_two, trit_double_eq_one_iff, ← sign_rule irrational_sqrt_two,
    ← sign_rule irrational_sqrt_two, h₁, h₂]
  omega

end NormalityChecker.Phase75Product
