module

public import NormalityChecker.Phase104TreeSingle
public import NormalityChecker.Phase104TreePair
public import NormalityChecker.Phase104Event
public import NormalityChecker.Phase104Relative
public import NormalityChecker.Phase104Optimizer

/-! Probability of an actual strict forcing count under the Fourier law. -/
@[expose] public section
noncomputable section
open Finset MeasureTheory Filter Real NormalityChecker.Phase103
open NormalityChecker.Phase94Fourier NormalityChecker.Phase102Partners
open scoped Classical
namespace NormalityChecker.Phase104

def cutoff (n : ℕ) : ℕ := ⌈exp (((n:ℝ)+2)/2)⌉₊

def Decay13 (μ : Measure ℝ) (C H : ℝ) : Prop :=
  0 ≤ C ∧ ∀ k : ℤ, H ≤ |(k : ℝ)| →
    ‖fourierCoeff μ k‖ ≤ C * exp (-13 * Real.sqrt (Real.log |(k : ℝ)|))

private lemma deep {n : ℕ} (hn : 100 ≤ n) : 5 ≤ terminal (n+2) := by
  have h := Nat.le_pow_clog (by decide : 1 < 2) ((n+2)^10)
  by_contra! hh
  have ht : 2 ^ terminal (n+2) ≤ 2 ^ 4 := Nat.pow_le_pow_right (by decide) (by omega)
  have he : n+2 ≤ (n+2)^10 := Nat.le_self_pow (by decide) _
  unfold terminal at ht
  omega

def bracket (n : ℕ) (p θ : ℝ) (r : Label) (b : ℕ) (x : ℝ) : ℝ :=
  tree n 5 (forcing n p) 25 p θ r (boxValue θ b x)

theorem forcing_events :
    ∃ p : ℝ, 5/16 ≤ p ∧ p ≤ 1/3 ∧ bernoulliKL (p+1/2) p = bernoulliRateI (1/2) ∧
    ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ), Decay13 μ C H →
    ∀ᶠ n : ℕ in atTop,
      let N := (n:ℝ)+2
      let a := binMass n (forcing n p) p
      0 < a ∧ exp (-(N * bernoulliRateI (1/2))-10) ≤ N^6 * a ∧
      (∀ b : ℕ, cutoff n ≤ b → a * (1 - 1/N^8) ≤ μ.real (event n p b) ∧
        μ.real (event n p b) ≤ a * (1 + 1/N^8)) ∧
      (∀ b c : ℕ, PairSep n b c →
        μ.real (event n p b ∩ event n p c) ≤ a^2 * (1 + 1/N^8)) := by
  obtain ⟨p,hp,hp',hpI,ho⟩ := optimizer_with_tail
  refine ⟨p,hp,hp',hpI,?_⟩
  intro μ _ C H hd
  obtain ⟨hc,decay⟩ := hd
  have hsize : Tendsto (fun n : ℕ => (n:ℝ)+2) atTop atTop :=
    tendsto_atTop_mono (fun _ => le_add_of_nonneg_right (by norm_num)) tendsto_natCast_atTop_atTop
  have hlim : Tendsto (fun n : ℕ => exp (((n:ℝ)+2)/2)) atTop atTop :=
    Real.tendsto_exp_atTop.comp (hsize.atTop_div_const
      (by norm_num : (0:ℝ) < 2))
  filter_upwards [eventually_ge_atTop 25600, eventually_bandwidth, eventually_terminal,
    eventually_exp_error C hc, hlim.eventually (eventually_ge_atTop H)] with n hn hk hover hr on
  dsimp only
  obtain ⟨ha,θ,hθ,hw⟩ := ho n (by omega)
  let r := 2*C*exp (-Real.sqrt ((n:ℝ)+2)/40)
  have hr' : r ≤ 1 / ((n:ℝ)+2)^10 := by unfold r; convert hr using 3; ring
  obtain ⟨ha0,lo,up,pp⟩ := forcing_relative_bounds (r := r) (by omega) hp hp' hθ hw
    (by unfold r; positivity) hr'
  have hs (b : ℕ) (x : ℝ) :
      bracket n p θ .lower b x - leak (n+2) ≤ (event n p b).indicator (fun _ => (1:ℝ)) x ∧
      (event n p b).indicator (fun _ => (1:ℝ)) x ≤ bracket n p θ .upper b x + leak (n+2) := by
    have hy := tree_filtered_sandwich n 5 (forcing n p) 25
      (z := fun i => (b:ℝ)^(i.val+2)*x) (by omega) (by decide) (deep (by omega)) (by linarith) hθ
    by_cases hx : x ∈ event n p b
    · rw [Set.indicator_of_mem hx]
      rw [ite_eq_left (show forcing n p ≤ countHits p (fun i : Fin n => (b:ℝ)^(i.val+2)*x) from hx)] at hy
      exact hy
    · rw [Set.indicator_of_notMem hx]
      rw [ite_eq_right (show ¬ forcing n p ≤ countHits p (fun i : Fin n => (b:ℝ)^(i.val+2)*x) from hx)] at hy
      exact hy
  refine ⟨ha0,ha,?_,?_⟩
  · intro b hb
    have hb' : exp (((n:ℝ)+2)/2) ≤ b := (Nat.le_ceil _).trans (Nat.cast_le.mpr hb)
    have hk' : 4 * bandwidth (n+2) + 2 ≤ b := by exact_mod_cast hk.trans hb'
    have hi (l : Label) : Integrable (bracket n p θ l b) μ :=
      (tree_integral 5 (forcing n p) 25 p θ l (boxValue θ b) (integrable_box μ θ b)).1
    have hz (l : Label) :
        |(∫ x, bracket n p θ l b x ∂μ) - tree n 5 (forcing n p) 25 p θ l (mass θ)| ≤
          r * tree n 5 (forcing n p) 25 p θ l (mass θ) :=
      abs_integral_tree_sub_le μ θ p b _ l C H hc decay on (by omega) hb' hk' hover
    have hiE := (integrable_const (μ := μ) (1:ℝ)).indicator (measurableSet_event n p b)
    have he := integral_indicator_one (μ := μ) (measurableSet_event n p b)
    have h₁ := integral_mono ((hi .lower).sub (integrable_const (leak (n+2)))) hiE
      (fun x => (hs b x).1)
    have h₂ := integral_mono hiE ((hi .upper).add (integrable_const (leak (n+2))))
      (fun x => (hs b x).2)
    simp only [Pi.sub_apply, Pi.add_apply] at h₁ h₂
    change (∫ x, (event n p b).indicator (fun _ => (1:ℝ)) x ∂μ) = _ at he
    rw [integral_sub (hi .lower) (integrable_const _),integral_const, probReal_univ, one_smul,he] at h₁
    rw [integral_add (hi .upper) (integrable_const _),integral_const, probReal_univ, one_smul,he] at h₂
    constructor
    · exact lo.trans (le_trans (by linarith only [(abs_le.mp (hz .lower)).1]) h₁)
    · exact h₂.trans (le_trans (by linarith only [(abs_le.mp (hz .upper)).2]) up)
  · intro b c sep
    obtain ⟨hi,he⟩ := tree_pair_integral μ n (forcing n p) p θ b c C H hc decay on (by omega) sep hover
    have hb (d : ℕ) (x : ℝ) : 0 ≤ bracket n p θ .upper d x ∧ bracket n p θ .upper d x ≤ 1 :=
      tree_filtered_bounds n 5 (forcing n p) 25 p θ .upper
        (fun i => (d:ℝ)^(i.val+2)*x) (by omega) (by decide) (by linarith)
        (le_trans (by positivity) hθ.1.le)
    have hm := (measurableSet_event n p b).inter (measurableSet_event n p c)
    have pt : (event n p b ∩ event n p c).indicator (fun _ => (1:ℝ)) ≤
        (fun x => bracket n p θ .upper b x * bracket n p θ .upper c x) +
          (fun _ => 2*leak (n+2)) := by
      intro x
      rw [Pi.add_apply]
      by_cases hx : x ∈ event n p b ∩ event n p c
      · have h₁ := (hs b x).2
        have h₂ := (hs c x).2
        rw [Set.indicator_of_mem hx.1] at h₁
        rw [Set.indicator_of_mem hx.2] at h₂
        rw [Set.indicator_of_mem hx]
        nlinarith only [h₁,h₂,mul_nonneg (sub_nonneg.mpr (hb b x).2) (sub_nonneg.mpr (hb c x).2)]
      · rw [Set.indicator_of_notMem hx]
        exact add_nonneg (mul_nonneg (hb b x).1 (hb c x).1) (by unfold leak; positivity)
    have he' := integral_mono ((integrable_const (1:ℝ)).indicator hm)
      (hi.add (integrable_const (2*leak (n+2)))) pt
    simp only [Pi.add_apply] at he'
    rw [show (∫ x, (event n p b ∩ event n p c).indicator (fun _ => (1:ℝ)) x ∂μ) = μ.real _ from integral_indicator_one hm, integral_add hi (integrable_const _), integral_const,
      probReal_univ, one_smul] at he'
    refine he'.trans (le_trans ?_ pp)
    unfold r
    linarith only [(abs_le.mp he).2]

end NormalityChecker.Phase104
end
