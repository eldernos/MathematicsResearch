module

public import NormalityChecker.FourierTest
public import NormalityChecker.ExpansionArchitecture
public import Mathlib.Analysis.SpecificLimits.Normed

@[expose] public section

open NormalityChecker

/-!
# Limits of universal quantifiers for sparse partitions

Counterexamples or conditional obstructions to
stronger quantifiers, `O(L(X))` positive-union cost, and bounded-gap all-thin
partitions under adversarial bounded nonconstant integer label selections.
-/

open Filter Finset NormalityChecker
open scoped Topology Classical

noncomputable section

namespace NormalityChecker.Phase76Adversary

/-- Positive odd series indices. -/
def oddTerms : Set ℕ := {m | 0 < m ∧ Odd m}

/-- Single series summand `a_m = 2 / (m 3^m)`. -/
def term (m : ℕ) : ℝ := 2 / ((m : ℝ) * 3 ^ m)

/-- Subseries sum `U(D) = ∑_{m ∈ D} a_m`. -/
def subsum (D : Set ℕ) : ℝ := ∑' m : D, term m.val

/-- Base-two tower `T_0 = 1, T_{j+1} = 2^{T_j}`. -/
def tower : ℕ → ℕ
  | 0 => 1
  | s + 1 => 2 ^ tower s

theorem tower_strict : StrictMono tower :=
  strictMono_nat_of_lt_succ fun _ => Nat.lt_two_pow_self

theorem tower_covers (x : ℝ) : ∃ s, x ≤ (tower s : ℝ) := by
  obtain ⟨s, hs⟩ := exists_nat_gt x
  exact ⟨s, hs.le.trans (by exact_mod_cast (show s ≤ tower s from tower_strict.id_le s))⟩

/-- Iterated logarithm `L(X) = min {j : X ≤ T_j}`. -/
def logStar (x : ℝ) : ℕ := Nat.find (tower_covers x)

/-- Counting function `d_D(X) = #(D ∩ [1, X])`. -/
def count (D : Set ℕ) (x : ℝ) : ℕ :=
  ((Icc 1 ⌊x⌋₊).filter (· ∈ D)).card

/-- Bounded integer label sequence `‖c‖_∞ ≤ M`. -/
def BoundedLabel (c : ℕ → ℤ) (M : ℕ) : Prop :=
  ∀ i : ℕ, |c i| ≤ (M : ℤ)

/-- Nonconstant integer label sequence. -/
def NonconstantLabel (c : ℕ → ℤ) : Prop :=
  ∃ i j : ℕ, c i ≠ c j

/-! ## Section 1. Rational nonnormality and sign invariance -/

theorem not_normalIn_zero (b : ℕ) : ¬ NormalIn b 0 := by
  intro hn
  have hf := fourier_of_normal hn 1 one_ne_zero
  have h1 : Tendsto (fun N : ℕ => mean (fun _ => phase 0) N) atTop (𝓝 (1 : ℂ)) := by
    have hev : (fun N : ℕ => mean (fun _ => phase 0) N) =ᶠ[atTop] fun _ => (1 : ℂ) := by
      filter_upwards [eventually_ge_atTop 1] with N hN
      have hN0 : (N : ℂ) ≠ 0 := by exact_mod_cast (show N ≠ 0 by omega)
      simp [mean, phase, hN0]
    exact tendsto_const_nhds.congr' hev.symm
  have h0 : Tendsto (fun N : ℕ => mean (fun _ => phase 0) N) atTop (𝓝 (0 : ℂ)) := by
    simpa using hf
  exact one_ne_zero (tendsto_nhds_unique h1 h0)

theorem not_normalIn_rat (b : ℕ) (q : ℚ) : ¬ NormalIn b (q : ℝ) := by
  by_cases hb : 2 ≤ b
  · intro hn
    have h0 : NormalIn b (0 + (q : ℝ)) := by simpa using hn
    exact not_normalIn_zero b ((normal_add_rat_iff hb 0 q).mp h0)
  · intro hn
    exact hb hn.1

theorem normalIn_neg_iff {b : ℕ} (hb : 2 ≤ b) (x : ℝ) :
    NormalIn b (-x) ↔ NormalIn b x := by
  have h := ExpansionArchitecture.normal_mul_rat_iff (b := b) hb (c := (-1 : ℚ)) (by norm_num) x
  simpa using h

/-! ## Section 2. Refutation 1a: Universal background quantifier is false -/

theorem universal_background_refuted (D : ℕ → Set ℕ) :
    ∃ (β : ℝ) (c : ℕ → ℤ),
      BoundedLabel c 1 ∧ NonconstantLabel c ∧
      Summable (fun i : ℕ => (c i : ℝ) * subsum (D i)) ∧
      ∀ b : ℕ, ¬ NormalIn b (β + ∑' i : ℕ, (c i : ℝ) * subsum (D i)) := by
  let c : ℕ → ℤ := fun i => if i = 1 then 1 else 0
  refine ⟨-subsum (D 1), c, ?_, ?_, ?_, ?_⟩
  · intro i
    dsimp [c]
    split_ifs <;> norm_num
  · refine ⟨0, 1, ?_⟩
    dsimp [c]
    norm_num
  · refine summable_of_ne_finset_zero (s := {1}) ?_
    intro i hi
    have h1 : i ≠ 1 := by simpa using hi
    simp [c, h1]
  · intro b
    have hsum : (∑' i : ℕ, (c i : ℝ) * subsum (D i)) = subsum (D 1) := by
      rw [tsum_eq_single 1]
      · simp [c]
      · intro i hi
        simp [c, hi]
    rw [hsum, neg_add_cancel]
    exact not_normalIn_zero b

/-! ## Section 3. Refutation 2: Super-`L(X)` cost of positive-index union `D_+` -/

lemma finset_disjoint_count_le (D : ℕ → Set ℕ) (K : ℕ)
    (hdisj : Pairwise fun i j => Disjoint (D i) (D j))
    (DPlus : Set ℕ) (hsub : ∀ i : ℕ, 1 ≤ i → i ≤ K → D i ⊆ DPlus) (x : ℝ) :
    (∑ i ∈ Icc 1 K, count (D i) x) ≤ count DPlus x := by
  unfold count
  rw [← card_biUnion]
  · apply card_le_card
    intro m hm
    obtain ⟨i, hi, hmi⟩ := mem_biUnion.mp hm
    obtain ⟨h1, hK⟩ := mem_Icc.mp hi
    obtain ⟨hmI, hmD⟩ := mem_filter.mp hmi
    exact mem_filter.mpr ⟨hmI, hsub i h1 hK hmD⟩
  · intro i hi j hj hij
    refine Finset.disjoint_left.mpr ?_
    intro m hmi hmj
    exact Set.disjoint_left.mp (hdisj hij) (mem_filter.mp hmi).2 (mem_filter.mp hmj).2

theorem super_logStar_cost_of_basis_labels
    (D : ℕ → Set ℕ)
    (hdisj : Pairwise fun i j => Disjoint (D i) (D j))
    (hodd : ∀ i : ℕ, 1 ≤ i → D i ⊆ oddTerms)
    (x_star : ℝ)
    (hlower : ∀ E : Set ℕ, E ⊆ oddTerms → NormalIn 3 (x_star - subsum E) →
      ∃ C : ℕ, ∀ᶠ x : ℝ in atTop, logStar x ≤ count E x + C)
    (hgoalA : ∀ c : ℕ → ℤ, BoundedLabel c 1 → NonconstantLabel c →
      Summable (fun i : ℕ => (c i : ℝ) * subsum (D i)) →
      NormalIn 3 (-x_star + ∑' i : ℕ, (c i : ℝ) * subsum (D i)))
    (K : ℕ) :
    ∃ C_sum : ℕ, ∀ᶠ x : ℝ in atTop,
      K * logStar x ≤ count (⋃ i ∈ Set.Ici (1 : ℕ), D i) x + C_sum := by
  have piece_bound : ∀ i : ℕ, 1 ≤ i →
      ∃ C : ℕ, ∀ᶠ x : ℝ in atTop, logStar x ≤ count (D i) x + C := by
    intro i hi
    let c : ℕ → ℤ := fun r => if r = i then 1 else 0
    have hB : BoundedLabel c 1 := by
      intro r; dsimp [c]; split_ifs <;> norm_num
    have hNC : NonconstantLabel c := by
      refine ⟨0, i, ?_⟩
      have h0 : (0 : ℕ) ≠ i := by omega
      simp [c, h0]
    have hS : Summable (fun r : ℕ => (c r : ℝ) * subsum (D r)) := by
      refine summable_of_ne_finset_zero (s := {i}) ?_
      intro r hr
      have hri : r ≠ i := by simpa using hr
      simp [c, hri]
    have hN := hgoalA c hB hNC hS
    have hsum : (∑' r : ℕ, (c r : ℝ) * subsum (D r)) = subsum (D i) := by
      rw [tsum_eq_single i]
      · simp [c]
      · intro r hr; simp [c, hr]
    rw [hsum] at hN
    have hN' : NormalIn 3 (x_star - subsum (D i)) := by
      have heq : -(x_star - subsum (D i)) = -x_star + subsum (D i) := by ring
      exact (normalIn_neg_iff (by decide) (x_star - subsum (D i))).mp (heq ▸ hN)
    exact hlower (D i) (hodd i hi) hN'
  choose C hC using fun i : Icc 1 K => piece_bound i.val (mem_Icc.mp i.property).1
  refine ⟨∑ i : Icc 1 K, C i, ?_⟩
  have hall : ∀ᶠ x : ℝ in atTop, ∀ i : Icc 1 K, logStar x ≤ count (D i.val) x + C i :=
    eventually_all.mpr hC
  filter_upwards [hall] with x hx
  have hsum_le : (∑ i : Icc 1 K, logStar x) ≤ ∑ i : Icc 1 K, (count (D i.val) x + C i) :=
    Finset.sum_le_sum fun i _ => hx i
  have hcard : (univ : Finset (Icc 1 K)).card = K := by
    simp [Nat.card_Icc]
  rw [Finset.sum_const, hcard, smul_eq_mul, Finset.sum_add_distrib] at hsum_le
  have hattach : (∑ i : Icc 1 K, count (D i.val) x) = ∑ i ∈ Icc 1 K, count (D i) x := by
    simpa using (Finset.sum_attach (Icc 1 K) (fun i => count (D i) x))
  rw [hattach] at hsum_le
  have hcnt := finset_disjoint_count_le D K hdisj (⋃ i ∈ Set.Ici (1 : ℕ), D i)
    (fun i hi _ => Set.subset_biUnion_of_mem (show i ∈ Set.Ici (1 : ℕ) from hi)) x
  omega

/-! ## Section 4. Refutation 3: Kakeya Greedy Interval Theorem & Bounded-Gap All-Thin Refutation -/

/-- Greedy step digit `min M ⌊rem / v_k⌋₊`. -/
def greedyDigit (M : ℕ) (vk rem : ℝ) : ℕ :=
  min M ⌊rem / vk⌋₊

/-- Greedy remainder state `(rem_k, c_k)`. -/
def greedyRem (M : ℕ) (v : ℕ → ℝ) (t : ℝ) : ℕ → ℝ
  | 0 => t
  | k + 1 =>
    let r := greedyRem M v t k
    r - (greedyDigit M (v k) r : ℝ) * v k

lemma greedy_step_bounds {M : ℕ} {vk rk1 rem : ℝ}
    (hvk : 0 < vk) (hgap : vk ≤ (M : ℝ) * rk1)
    (hlo : 0 ≤ rem) (hhi : rem ≤ (M : ℝ) * (vk + rk1)) :
    0 ≤ rem - (greedyDigit M vk rem : ℝ) * vk ∧
    rem - (greedyDigit M vk rem : ℝ) * vk ≤ (M : ℝ) * rk1 := by
  unfold greedyDigit
  have hdiv : 0 ≤ rem / vk := div_nonneg hlo hvk.le
  by_cases hle : ⌊rem / vk⌋₊ ≤ M
  · rw [min_eq_right hle]
    have hfl_le : (⌊rem / vk⌋₊ : ℝ) * vk ≤ rem :=
      (le_div_iff₀ hvk).mp (Nat.floor_le hdiv)
    have hfl_lt : rem < ((⌊rem / vk⌋₊ : ℝ) + 1) * vk :=
      (div_lt_iff₀ hvk).mp (Nat.lt_floor_add_one (rem / vk))
    constructor <;> linarith
  · have hlt : M < ⌊rem / vk⌋₊ := lt_of_not_ge hle
    rw [min_eq_left hlt.le]
    have hM_le_fl : (M : ℝ) ≤ (⌊rem / vk⌋₊ : ℝ) := by exact_mod_cast hlt.le
    have hfl_le : (⌊rem / vk⌋₊ : ℝ) ≤ rem / vk := Nat.floor_le hdiv
    have hM_le : (M : ℝ) * vk ≤ rem := (le_div_iff₀ hvk).mp (hM_le_fl.trans hfl_le)
    constructor <;> linarith

theorem kakeya_greedy_interval
    {M : ℕ} {v : ℕ → ℝ} (hv_pos : ∀ k : ℕ, 0 < v k) (hv_sum : Summable v)
    (hgap : ∀ k : ℕ, v k ≤ (M : ℝ) * ∑' s : ℕ, v (k + 1 + s))
    {t : ℝ} (ht_lo : 0 ≤ t) (ht_hi : t ≤ (M : ℝ) * ∑' k : ℕ, v k) :
    ∃ c : ℕ → ℕ, (∀ k : ℕ, c k ≤ M) ∧ HasSum (fun k : ℕ => (c k : ℝ) * v k) t := by
  let R : ℕ → ℝ := fun k => ∑' s : ℕ, v (k + s)
  have hR_split : ∀ k : ℕ, R k = v k + R (k + 1) := by
    intro k
    dsimp [R]
    have hs : Summable (fun s : ℕ => v (k + s)) :=
      hv_sum.comp_injective (add_right_injective k)
    rw [hs.tsum_eq_zero_add]
    simp [add_assoc, add_comm 1]
  have hR0 : R 0 = ∑' k : ℕ, v k := by simp [R]
  let c : ℕ → ℕ := fun k => greedyDigit M (v k) (greedyRem M v t k)
  have hrem_bounds : ∀ k : ℕ, 0 ≤ greedyRem M v t k ∧ greedyRem M v t k ≤ (M : ℝ) * R k := by
    intro k
    induction k with
    | zero =>
      simp only [greedyRem, hR0]
      exact ⟨ht_lo, ht_hi⟩
    | succ k ih =>
      simp only [greedyRem]
      have hg : v k ≤ (M : ℝ) * R (k + 1) := by
        simpa [R, add_assoc, add_comm 1] using hgap k
      rw [hR_split k] at ih
      exact greedy_step_bounds (hv_pos k) hg ih.1 ih.2
  have hsum_rem : ∀ N : ℕ, (∑ k ∈ range N, (c k : ℝ) * v k) = t - greedyRem M v t N := by
    intro N
    induction N with
    | zero => simp [greedyRem]
    | succ N ih =>
      rw [sum_range_succ, ih]
      dsimp [c, greedyRem]
      ring
  have hR_tendsto : Tendsto R atTop (𝓝 0) := by
    have htail : Tendsto (fun k : ℕ => ∑' s : ℕ, v (s + k)) atTop (𝓝 0) :=
      tendsto_sum_nat_add v
    simpa [R, add_comm] using htail
  have hrem_tendsto : Tendsto (greedyRem M v t) atTop (𝓝 0) := by
    refine squeeze_zero (fun k => (hrem_bounds k).1) (fun k => (hrem_bounds k).2) ?_
    simpa using (hR_tendsto.const_mul (M : ℝ))
  refine ⟨c, fun k => min_le_left M _, ?_⟩
  rw [hasSum_iff_tendsto_nat_of_nonneg (fun k => mul_nonneg (Nat.cast_nonneg _) (hv_pos k).le)]
  have hlim : Tendsto (fun N : ℕ => t - greedyRem M v t N) atTop (𝓝 (t - 0)) :=
    tendsto_const_nhds.sub hrem_tendsto
  rw [sub_zero] at hlim
  exact hlim.congr fun N => (hsum_rem N).symm

/-- Exact two-sided geometric bounds on `U(D)` from `m₀ = min(D)`. -/
theorem subsum_min_bounds {D : Set ℕ} (hD : D ⊆ oddTerms)
    {m₀ : ℕ} (hm₀ : m₀ ∈ D) (hmin : ∀ m ∈ D, m₀ ≤ m) :
    0 < term m₀ ∧ term m₀ ≤ subsum D ∧ subsum D ≤ (9 / 8 : ℝ) * term m₀ := by
  obtain ⟨hm₀_pos, hm₀_odd⟩ := hD hm₀
  have hterm_pos : 0 < term m₀ := by
    unfold term
    positivity
  have hterm_nonneg : ∀ m : ℕ, 0 ≤ term m := by
    intro m; unfold term; positivity
  let g : ℕ → ℝ := fun t => term m₀ * ((1 / 9 : ℝ) ^ t)
  have hg_sum : HasSum g ((9 / 8 : ℝ) * term m₀) := by
    have hgeom : HasSum (fun t : ℕ => (1 / 9 : ℝ) ^ t) ((1 - (1 / 9 : ℝ))⁻¹) :=
      hasSum_geometric_of_lt_one (by norm_num) (by norm_num)
    have hm_left : HasSum g (term m₀ * (1 - (1 / 9 : ℝ))⁻¹) := hgeom.mul_left (term m₀)
    have hval : term m₀ * (1 - (1 / 9 : ℝ))⁻¹ = (9 / 8 : ℝ) * term m₀ := by ring
    rwa [hval] at hm_left
  let φ : D → ℕ := fun m => (m.val - m₀) / 2
  have hφ_spec : ∀ m : D, m.val = m₀ + 2 * φ m := by
    intro m
    obtain ⟨_, hodd_m⟩ := hD m.property
    have hle := hmin m.val m.property
    obtain ⟨a, ha⟩ := hm₀_odd
    obtain ⟨b, hb⟩ := hodd_m
    dsimp [φ]
    omega
  have hφ_inj : Function.Injective φ := by
    intro x y hxy
    apply Subtype.ext
    rw [hφ_spec x, hφ_spec y, hxy]
  have hle_g : ∀ m : D, term m.val ≤ g (φ m) := by
    intro m
    dsimp [g, term]
    rw [hφ_spec m]
    have hpow : (3 : ℝ) ^ (m₀ + 2 * φ m) = (3 : ℝ) ^ m₀ * (9 : ℝ) ^ (φ m) := by
      rw [pow_add, pow_mul]
      norm_num
    have h9 : ((1 / 9 : ℝ) ^ φ m) = 1 / ((9 : ℝ) ^ φ m) := one_div_pow (9 : ℝ) (φ m)
    rw [hpow, h9]
    have hm_cast : (m₀ : ℝ) ≤ ((m₀ + 2 * φ m : ℕ) : ℝ) := by
      exact_mod_cast (Nat.le_add_right m₀ (2 * φ m))
    have h1 : (2 : ℝ) / (((m₀ + 2 * φ m : ℕ) : ℝ) * ((3 : ℝ) ^ m₀ * (9 : ℝ) ^ φ m)) ≤
        (2 : ℝ) / ((m₀ : ℝ) * ((3 : ℝ) ^ m₀ * (9 : ℝ) ^ φ m)) := by
      apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
      exact mul_le_mul_of_nonneg_right hm_cast (by positivity)
    refine h1.trans_eq ?_
    ring
  have hg_comp_sum : Summable (fun m : D => g (φ m)) :=
    hg_sum.summable.comp_injective hφ_inj
  have hD_sum : Summable (fun m : D => term m.val) :=
    Summable.of_nonneg_of_le (fun m => hterm_nonneg m.val) hle_g hg_comp_sum
  refine ⟨hterm_pos, ?_, ?_⟩
  · unfold subsum
    exact hD_sum.le_tsum ⟨m₀, hm₀⟩ (fun m _ => hterm_nonneg m.val)
  · unfold subsum
    have hfin_le : ∀ F : Finset D, (∑ m ∈ F, g (φ m)) ≤ (9 / 8 : ℝ) * term m₀ := by
      intro F
      rw [← Finset.sum_image (fun x _ y _ h => hφ_inj h)]
      rw [← hg_sum.tsum_eq]
      exact hg_sum.summable.sum_le_tsum (F.image φ) (fun t _ => by dsimp [g]; positivity)
    calc
      (∑' m : D, term m.val) ≤ ∑' m : D, g (φ m) :=
        hD_sum.tsum_le_tsum hle_g hg_comp_sum
      _ ≤ (9 / 8 : ℝ) * term m₀ :=
        hg_comp_sum.tsum_le_of_sum_le hfin_le

/-- Main Unconditional Refutation 3: Any partition (including any all-thin partition)
with a sequence of non-zero-index pieces whose minimums have bounded consecutive gaps `≤ Δ`
is defeated for Goal A against EVERY real background `β` by an explicit bounded nonconstant
integer label sequence producing a rational sum. -/
theorem bounded_gap_refutes_goalA
    (D : ℕ → Set ℕ)
    (hD_odd : ∀ i : ℕ, D i ⊆ oddTerms)
    (π : ℕ → ℕ) (hπ_inj : Function.Injective π) (hπ_pos : ∀ k : ℕ, π k ≠ 0)
    (m : ℕ → ℕ) (hm_mem : ∀ k : ℕ, m k ∈ D (π k))
    (hm_min : ∀ k : ℕ, ∀ x ∈ D (π k), m k ≤ x)
    (hm_mono : StrictMono m)
    (Δ : ℕ) (hgap : ∀ k : ℕ, m (k + 1) ≤ m k + Δ)
    (β : ℝ) :
    let M : ℕ := 2 * (1 + Δ) * 3 ^ Δ
    ∃ c : ℕ → ℤ,
      BoundedLabel c M ∧ NonconstantLabel c ∧
      Summable (fun i : ℕ => (c i : ℝ) * subsum (D i)) ∧
      ∀ b : ℕ, ¬ NormalIn b (β + ∑' i : ℕ, (c i : ℝ) * subsum (D i)) := by
  intro M
  have hM_pos : 1 ≤ M := by
    dsimp [M]
    have : 1 ≤ 3 ^ Δ := Nat.one_le_pow Δ 3 (by decide)
    nlinarith
  have hM_pos_real : (0 : ℝ) < (M : ℝ) := by
    exact_mod_cast (show 0 < M by omega)
  let v : ℕ → ℝ := fun k => subsum (D (π k))
  have hv_bounds : ∀ k : ℕ, 0 < term (m k) ∧ term (m k) ≤ v k ∧ v k ≤ (9 / 8 : ℝ) * term (m k) :=
    fun k => subsum_min_bounds (hD_odd (π k)) (hm_mem k) (hm_min k)
  have hv_pos : ∀ k : ℕ, 0 < v k := fun k => (hv_bounds k).1.trans_le (hv_bounds k).2.1
  have hv_sum : Summable v := by
    have hterm_sum : Summable (fun n : ℕ => (9 / 8 : ℝ) * (2 * ((1 / 3 : ℝ) ^ n))) :=
      ((summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left 2).mul_left (9 / 8 : ℝ)
    refine Summable.of_nonneg_of_le (fun k => (hv_pos k).le) ?_ (hterm_sum.comp_injective hm_mono.injective)
    intro k
    refine (hv_bounds k).2.2.trans ?_
    apply mul_le_mul_of_nonneg_left _ (by norm_num)
    dsimp [term]
    have hmk_pos : (1 : ℝ) ≤ (m k : ℝ) := by
      exact_mod_cast (hD_odd (π k) (hm_mem k)).1
    rw [one_div_pow]
    have h1 : (2 : ℝ) / ((m k : ℝ) * (3 : ℝ) ^ m k) ≤ (2 : ℝ) / (1 * (3 : ℝ) ^ m k) := by
      apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
      exact mul_le_mul_of_nonneg_right hmk_pos (by positivity)
    refine h1.trans_eq ?_
    ring
  have hv_ratio : ∀ k : ℕ, v k ≤ (M : ℝ) * v (k + 1) := by
    intro k
    have hmk1_pos : 1 ≤ m k := (hD_odd (π k) (hm_mem k)).1
    have hm_le_nat : m (k + 1) ≤ (1 + Δ) * m k := by
      have hg := hgap k
      nlinarith
    have hm_le : (m (k + 1) : ℝ) ≤ ((1 + Δ : ℕ) : ℝ) * (m k : ℝ) := by exact_mod_cast hm_le_nat
    have hpow_le : (3 : ℝ) ^ m (k + 1) ≤ (3 : ℝ) ^ Δ * (3 : ℝ) ^ m k := by
      calc
        (3 : ℝ) ^ m (k + 1) ≤ (3 : ℝ) ^ (m k + Δ) :=
          pow_le_pow_right₀ (by norm_num) (hgap k)
        _ = (3 : ℝ) ^ Δ * (3 : ℝ) ^ m k := by rw [pow_add, mul_comm]
    have hterm_ratio : term (m k) ≤ ((1 + Δ : ℕ) : ℝ) * (3 : ℝ) ^ Δ * term (m (k + 1)) := by
      unfold term
      have hmk_r : (0 : ℝ) < (m k : ℝ) := by exact_mod_cast hmk1_pos
      have hmk2_r : (0 : ℝ) < (m (k + 1) : ℝ) := by
        exact_mod_cast (hD_odd (π (k + 1)) (hm_mem (k + 1))).1
      have hden1 : (0 : ℝ) < (m k : ℝ) * (3 : ℝ) ^ m k := by positivity
      have hden2 : (0 : ℝ) < (m (k + 1) : ℝ) * (3 : ℝ) ^ m (k + 1) := by positivity
      rw [mul_div_assoc', div_le_div_iff₀ hden1 hden2]
      calc
        2 * ((m (k + 1) : ℝ) * (3 : ℝ) ^ m (k + 1))
            ≤ 2 * ((((1 + Δ : ℕ) : ℝ) * (m k : ℝ)) * ((3 : ℝ) ^ Δ * (3 : ℝ) ^ m k)) := by
              gcongr
        _ = ((1 + Δ : ℕ) : ℝ) * (3 : ℝ) ^ Δ * 2 * ((m k : ℝ) * (3 : ℝ) ^ m k) := by ring
    calc
      v k ≤ (9 / 8 : ℝ) * term (m k) := (hv_bounds k).2.2
      _ ≤ (9 / 8 : ℝ) * (((1 + Δ : ℕ) : ℝ) * (3 : ℝ) ^ Δ * term (m (k + 1))) :=
        mul_le_mul_of_nonneg_left hterm_ratio (by norm_num)
      _ ≤ (2 : ℝ) * ((1 + Δ : ℕ) : ℝ) * (3 : ℝ) ^ Δ * term (m (k + 1)) := by
        have ht_nn : 0 ≤ ((1 + Δ : ℕ) : ℝ) * (3 : ℝ) ^ Δ * term (m (k + 1)) := by
          have := (hv_bounds (k + 1)).1.le; positivity
        linarith
      _ ≤ (M : ℝ) * v (k + 1) := by
        have hM_cast : (M : ℝ) = (2 : ℝ) * ((1 + Δ : ℕ) : ℝ) * (3 : ℝ) ^ Δ := by
          dsimp [M]; push_cast; ring
        rw [hM_cast]
        exact mul_le_mul_of_nonneg_left (hv_bounds (k + 1)).2.1 (by positivity)
  have hv_gap : ∀ k : ℕ, v k ≤ (M : ℝ) * ∑' s : ℕ, v (k + 1 + s) := by
    intro k
    refine (hv_ratio k).trans (mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg M))
    have hs : Summable (fun s : ℕ => v (k + 1 + s)) :=
      hv_sum.comp_injective (add_right_injective (k + 1))
    have h0 : v (k + 1) = (fun s : ℕ => v (k + 1 + s)) 0 := by simp
    rw [h0]
    exact hs.le_tsum 0 (fun s _ => (hv_pos _).le)
  have htot_pos : 0 < (M : ℝ) * ∑' k : ℕ, v k := by
    apply mul_pos hM_pos_real
    exact (hv_pos 0).trans_le (hv_sum.le_tsum 0 (fun s _ => (hv_pos s).le))
  obtain ⟨q, hq_lo, hq_hi⟩ := exists_rat_btwn (lt_add_of_pos_right β htot_pos)
  have ht_pos : 0 < (q : ℝ) - β := sub_pos.mpr hq_lo
  have ht_hi : (q : ℝ) - β ≤ (M : ℝ) * ∑' k : ℕ, v k := by linarith
  obtain ⟨c_sub, hc_le, hc_sum⟩ := kakeya_greedy_interval hv_pos hv_sum hv_gap ht_pos.le ht_hi
  let c : ℕ → ℤ := fun i =>
    if h : ∃ k : ℕ, π k = i then (c_sub (Classical.choose h) : ℤ) else 0
  have hc_pi : ∀ k : ℕ, c (π k) = (c_sub k : ℤ) := by
    intro k
    dsimp only [c]
    split_ifs with h
    · rw [hπ_inj (Classical.choose_spec h)]
    · exact (h ⟨k, rfl⟩).elim
  have hc0 : c 0 = 0 := by
    dsimp only [c]
    split_ifs with h
    · obtain ⟨k, hk⟩ := h
      exact (hπ_pos k hk).elim
    · rfl
  have hhas_full : HasSum (fun i : ℕ => (c i : ℝ) * subsum (D i)) ((q : ℝ) - β) := by
    have hcomp : (fun k : ℕ => (c (π k) : ℝ) * subsum (D (π k))) =
        (fun k : ℕ => (c_sub k : ℝ) * v k) := by
      funext k; simp [hc_pi, v]
    have hsupp : ∀ i ∉ Set.range π, (c i : ℝ) * subsum (D i) = 0 := by
      intro i hi
      have hci : c i = 0 := by
        dsimp only [c]
        split_ifs with h
        · exact (hi h).elim
        · rfl
      simp [hci]
    refine (Function.Injective.hasSum_iff hπ_inj hsupp).mp ?_
    change HasSum (fun k : ℕ => (c (π k) : ℝ) * subsum (D (π k))) ((q : ℝ) - β)
    rw [hcomp]
    exact hc_sum
  refine ⟨c, ?_, ?_, hhas_full.summable, ?_⟩
  · intro i
    dsimp [c]
    split_ifs with h
    · rw [abs_of_nonneg (Nat.cast_nonneg _)]
      exact_mod_cast hc_le (Classical.choose h)
    · simp
  · have hex_nz : ∃ k : ℕ, c_sub k ≠ 0 := by
      by_contra hno_nz
      have hall0 : ∀ k : ℕ, c_sub k = 0 := fun k =>
        Classical.not_not.mp fun h => hno_nz ⟨k, h⟩
      have h0sum : HasSum (fun k : ℕ => (c_sub k : ℝ) * v k) 0 := by
        simp [hall0]
      linarith [hc_sum.unique h0sum]
    obtain ⟨k, hk⟩ := hex_nz
    refine ⟨0, π k, ?_⟩
    rw [hc0, hc_pi]
    exact_mod_cast hk.symm
  · intro b
    rw [hhas_full.tsum_eq, add_sub_cancel]
    exact not_normalIn_rat b q

end NormalityChecker.Phase76Adversary
