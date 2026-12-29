module

public import NormalityChecker.Phase96DescriptionCost

/-! # Phase 97 · Extreme discrepancy, finite oracle search and sparse deadlines -/

@[expose] public section
set_option autoImplicit false

open Finset NormalityChecker.Phase93Range NormalityChecker.Phase95Order
open NormalityChecker.Phase96Cost

namespace NormalityChecker.Phase97Complexity

/-! ## Circular movement and the two strict gaps -/

noncomputable def circleDist (u v : ℝ) : ℝ :=
  min (Int.fract (u - v)) (1 - Int.fract (u - v))

private lemma small_lift {u v δ : ℝ} (h : circleDist u v ≤ δ) :
    ∃ k : ℤ, |u - v - k| ≤ δ := by
  rcases min_le_iff.mp h with h | h
  · exact ⟨⌊u - v⌋, (abs_of_nonneg (Int.fract_nonneg (u - v))).le.trans h⟩
  · refine ⟨⌊u - v⌋ + 1, ?_⟩
    have ht := Int.fract_lt_one (u - v)
    unfold Int.fract at h ht
    push_cast
    exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem circleDist_fract_le {u v : ℝ} : circleDist (Int.fract u) (Int.fract v) ≤ |u - v| := by
  rw [circleDist, Int.fract_fract_sub_fract]
  by_cases h : 1 ≤ |u - v|
  · exact (min_le_left _ _).trans ((Int.fract_lt_one _).le.trans h)
  rcases abs_lt.mp (lt_of_not_ge h) with ⟨hl, hr⟩
  rcases le_or_gt 0 (u - v) with hp | hn
  · rw [Int.fract_eq_self.mpr ⟨hp, hr⟩]
    exact (min_le_left _ _).trans (le_abs_self _)
  · refine (min_le_right _ _).trans ?_
    rw [abs_of_nonpos hn.le, Int.fract]
    have hk : ⌊u - v⌋ < (0 : ℤ) := Int.floor_lt.mpr (by simpa using hn)
    have hk' : (⌊u - v⌋ : ℝ) ≤ -1 := by exact_mod_cast (show ⌊u - v⌋ ≤ -1 by omega)
    linarith

private lemma arc_iff {s l y : ℝ} (hs : s ∈ Set.Ico (0 : ℝ) 1)
    (hy : y ∈ Set.Ico (0 : ℝ) 1) :
    inCircularArc s l y ↔ Int.fract (y - s) < l := by
  obtain ⟨hs0, hs1⟩ := hs
  obtain ⟨hy0, hy1⟩ := hy
  unfold inCircularArc
  by_cases h : s ≤ y
  · rw [Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩]
    split <;> grind
  · rw [← Int.fract_add_intCast (y - s) 1, Int.cast_one,
        Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩]
    split <;> grind

private lemma perturb_le {u v : ℕ → ℝ} {N : ℕ} {δ : ℝ} (hN : 1 ≤ N) (hδ : 0 ≤ δ)
    (hu : ∀ i < N, u i ∈ Set.Ico (0 : ℝ) 1) (hv : ∀ i < N, v i ∈ Set.Ico (0 : ℝ) 1)
    (hd : ∀ i < N, ∃ k : ℤ, |u i - v i - k| ≤ δ) :
    seqDiscrepancy u N ≤ seqDiscrepancy v N + 2 * δ := by
  rw [seqDiscrepancy_eq_sSup_arcExcess hN hu]
  refine csSup_le ⟨_, 0, 0, le_rfl, zero_lt_one, le_rfl, zero_le_one, rfl⟩ ?_
  rintro _ ⟨s, l, hs, hs', hl, _, rfl⟩
  by_cases h : l + 2 * δ ≤ 1
  · have hsub : (range N).filter (fun i => inCircularArc s l (u i)) ⊆
        (range N).filter (fun i => inCircularArc (Int.fract (s - δ)) (l + 2 * δ) (v i)) := by
      intro i hi
      obtain ⟨hir, hiu⟩ := mem_filter.mp hi
      have hiN := mem_range.mp hir
      obtain ⟨k, hk⟩ := hd i hiN
      obtain ⟨h1, h2⟩ := abs_le.mp hk
      have ha := (arc_iff ⟨hs, hs'⟩ (hu i hiN)).mp hiu
      refine mem_filter.mpr ⟨hir, (arc_iff ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩
        (hv i hiN)).mpr ?_⟩
      have e := Int.fract_eq_self.mpr (hv i hiN)
      have he : Int.fract (v i - Int.fract (s - δ)) = Int.fract (v i - (s - δ)) := by
        simpa only [e] using Int.fract_fract_sub_fract (v i) (s - δ)
      rw [he, ← Int.fract_sub_intCast _ (⌊u i - s⌋ - k)]
      have hn := Int.fract_nonneg (u i - s)
      unfold Int.fract at hn ha
      push_cast
      rw [Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩]
      linarith
    have hm : arcFrequency u s l N ≤
        arcFrequency v (Int.fract (s - δ)) (l + 2 * δ) N :=
      div_le_div_of_nonneg_right (Nat.cast_le.mpr (card_le_card hsub)) (by positivity)
    have hb := arcExcess_le_seqDiscrepancy hN hv (Int.fract_nonneg (s - δ))
      (Int.fract_lt_one _) (by linarith) h
    unfold arcExcess at *
    linarith
  · have hc : arcFrequency u s l N ≤ 1 := by
      unfold arcFrequency
      rw [div_le_iff₀ (by exact_mod_cast (show 0 < N by omega) : (0 : ℝ) < N), one_mul]
      exact Nat.cast_le.mpr ((card_filter_le _ _).trans (card_range N).le)
    unfold arcExcess
    linarith [(seqDiscrepancy_bounds v N).1]

theorem abs_seqDiscrepancy_sub_le_two_mul_of_circleDist
    {u v : ℕ → ℝ} {N : ℕ} {δ : ℝ} (hδ : 0 ≤ δ)
    (hu : ∀ i < N, u i ∈ Set.Ico (0 : ℝ) 1)
    (hv : ∀ i < N, v i ∈ Set.Ico (0 : ℝ) 1)
    (hd : ∀ i < N, circleDist (u i) (v i) ≤ δ) :
    |seqDiscrepancy u N - seqDiscrepancy v N| ≤ 2 * δ := by
  by_cases hN : N = 0
  · simp [hN, seqDiscrepancy, frequency, hδ]
  have h₁ := perturb_le (by omega : 1 ≤ N) hδ hu hv (fun i hi => small_lift (hd i hi))
  have h₂ := perturb_le (by omega : 1 ≤ N) hδ hv hu (by
    intro i hi
    obtain ⟨k, hk⟩ := small_lift (hd i hi)
    refine ⟨-k, ?_⟩
    rw [Int.cast_neg, show v i - u i - -↑k = -(u i - v i - k) by ring, abs_neg]
    exact hk)
  exact abs_le.mpr ⟨by linarith, by linarith⟩

def twoGapPrecision (N : ℕ) : ℕ := N * (N - 1) + 5

theorem twoGap_sample_error_and_circleDist_le {N b i : ℕ} {x xHat : ℝ}
    (hi : i < N) (hb : b ≤ 2 ^ N) (hx : |x - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N) :
    |(b : ℝ) ^ i * x - (b : ℝ) ^ i * xHat| ≤ 1 / 32 ∧
    circleDist (shift b x i) (shift b xHat i) ≤ 1 / 32 := by
  suffices h : |(b : ℝ) ^ i * x - (b : ℝ) ^ i * xHat| ≤ 1 / 32 from
    ⟨h, circleDist_fract_le.trans h⟩
  rw [← mul_sub, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (b : ℝ) ^ i)]
  have hp : (b : ℝ) ^ i ≤ (2 : ℝ) ^ (N * (N - 1)) := by
    rw [pow_mul]
    exact (pow_le_pow_left₀ (by positivity) (by exact_mod_cast hb : (b : ℝ) ≤ 2 ^ N) i).trans
      (pow_le_pow_right₀ (one_le_pow₀ (by norm_num)) (by omega))
  refine (mul_le_mul hp hx (abs_nonneg _) (by positivity)).trans ?_
  rw [twoGapPrecision, div_pow, one_pow, pow_add]
  field_simp
  norm_num

def AcceptsTwoGap (N b : ℕ) (xHat : ℝ) : Prop :=
  2 ≤ b ∧ b ≤ 2 ^ N ∧ (3 / 8 : ℝ) < radixDiscrepancy b xHat N

theorem twoGap_perturbation_and_separation {N b : ℕ} {x xHat : ℝ}
    (hb : b ≤ 2 ^ N) (hx : |x - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N) :
    |radixDiscrepancy b x N - radixDiscrepancy b xHat N| ≤ 1 / 16 ∧
    (2 ≤ b → 1 / 2 < radixDiscrepancy b x N →
      7 / 16 < radixDiscrepancy b xHat N ∧ AcceptsTwoGap N b xHat) ∧
    (AcceptsTwoGap N b xHat → 5 / 16 < radixDiscrepancy b x N ∧ 1 / 4 < radixDiscrepancy b x N) ∧
    (radixDiscrepancy b x N ≤ 1 / 4 →
      radixDiscrepancy b xHat N ≤ 5 / 16 ∧ ¬ AcceptsTwoGap N b xHat) := by
  have hd : |radixDiscrepancy b x N - radixDiscrepancy b xHat N| ≤ 1 / 16 := by
    rw [show (1 / 16 : ℝ) = 2 * (1 / 32) by norm_num]
    exact abs_seqDiscrepancy_sub_le_two_mul_of_circleDist (by norm_num)
      (fun _ _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩)
      (fun _ _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩)
      (fun _ hi => (twoGap_sample_error_and_circleDist_le hi hb hx).2)
  obtain ⟨h₁, h₂⟩ := abs_le.mp hd
  exact ⟨hd, fun h h' => ⟨by linarith, h, hb, by linarith⟩,
    fun ⟨_, _, ha⟩ => ⟨by linarith, by linarith⟩,
    fun h => ⟨by linarith, fun ⟨_, _, ha⟩ => by linarith⟩⟩

/-! ## A paired wrap across the cut of the anchored intervals -/

noncomputable def seqStar (u : ℕ → ℝ) (N : ℕ) : ℝ :=
  sSup {d | ∃ c : ℝ, 0 ≤ c ∧ c ≤ 1 ∧ d = |frequency u 0 c N - c|}

theorem seqStar_shift (b : ℕ) (x : ℝ) (N : ℕ) :
    seqStar (shift b x) N = starDiscrepancy b x N := rfl

noncomputable def triple (a : ℝ) (i : ℕ) : ℝ := if i < 2 then 1 / 3 else a

private lemma triple_freq {a c : ℝ} (ha : 0 ≤ a) :
    frequency (triple a) 0 c 3 =
      ((if 1 / 3 < c then 2 else 0) + (if a < c then 1 else 0)) / 3 := by
  unfold frequency
  rw [show range 3 = {2, 1, 0} by decide]
  simp only [filter_insert, filter_singleton]
  by_cases h : 1 / 3 < c <;> by_cases h' : a < c <;>
    norm_num [triple, ha, h, h']

private lemma triple_upper {a D : ℝ} (ha : 0 ≤ a) (hd : 1 / 3 ≤ D)
    (hlo : 1 - D ≤ max a (1 / 3)) (hhi : a ≤ 2 / 3 + D) :
    seqStar (triple a) 3 ≤ D := by
  refine csSup_le ⟨_, 0, le_rfl, zero_le_one, rfl⟩ ?_
  rintro _ ⟨c, hc, hc', rfl⟩
  rw [triple_freq ha]
  rcases le_max_iff.mp hlo with h | h <;>
    split_ifs <;> apply abs_le.mpr <;> constructor <;> linarith

private lemma triple_lower {a c : ℝ} (hc : 0 ≤ c) (hc' : c ≤ 1) :
    |frequency (triple a) 0 c 3 - c| ≤ seqStar (triple a) 3 := by
  refine le_csSup ?_ ⟨c, hc, hc', rfl⟩
  refine ⟨1, ?_⟩
  rintro _ ⟨t, ht, ht', rfl⟩
  obtain ⟨h, h'⟩ := frequency_bounds (triple a) 0 t 3
  exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem wrap_control :
    (∀ i < 3, circleDist (triple (63 / 64) i) (triple (1 / 64) i) ≤ 1 / 32) ∧
    seqStar (triple (63 / 64)) 3 = 1 / 3 ∧ seqStar (triple (1 / 64)) 3 = 2 / 3 ∧
    |seqStar (triple (63 / 64)) 3 - seqStar (triple (1 / 64)) 3| = 1 / 3 ∧
    |seqDiscrepancy (triple (63 / 64)) 3 - seqDiscrepancy (triple (1 / 64)) 3| ≤ 1 / 16 := by
  have hd : ∀ i < 3, circleDist (triple (63 / 64) i) (triple (1 / 64) i) ≤ 1 / 32 := by
    intro i _
    unfold triple circleDist
    split
    · norm_num
    · rw [Int.fract_eq_self.mpr ⟨by norm_num, by norm_num⟩]
      norm_num
  have hb : seqStar (triple (63 / 64)) 3 = 1 / 3 := by
    refine le_antisymm (triple_upper (by norm_num) le_rfl (by norm_num) (by norm_num)) ?_
    have h := triple_lower (a := 63 / 64) (c := 1 / 3) (by norm_num) (by norm_num)
    rw [triple_freq (by norm_num)] at h
    norm_num at h
    exact h
  have ha : seqStar (triple (1 / 64)) 3 = 2 / 3 := by
    refine le_antisymm (triple_upper (by norm_num) (by norm_num) (by norm_num) (by norm_num)) ?_
    by_contra! h
    obtain ⟨c, hc, hc'⟩ := exists_between
      (show (1 / 3 : ℝ) < min 1 (1 - seqStar (triple (1 / 64)) 3) from
        lt_min (by norm_num) (by linarith))
    have hh := triple_lower (a := 1 / 64) (c := c) (by linarith) (lt_min_iff.mp hc').1.le
    rw [triple_freq (by norm_num), ite_eq_left hc, ite_eq_left (by linarith : 1 / 64 < c)] at hh
    linarith [(abs_le.mp hh).2, (lt_min_iff.mp hc').2]
  refine ⟨hd, hb, ha, by rw [hb, ha]; norm_num, ?_⟩
  rw [show (1 / 16 : ℝ) = 2 * (1 / 32) by norm_num]
  apply abs_seqDiscrepancy_sub_le_two_mul_of_circleDist (by norm_num) _ _ hd <;>
    intro i _ <;> unfold triple <;> split <;> norm_num [Set.mem_Ico]

/-! ## Fixed-width binary search. A trace counts oracle calls, including the root. -/

def padBits (width b : ℕ) : Program :=
  List.replicate (width - bitLen b) false ++ natToBits b

def decodePaddedBase (N : ℕ) (w : Program) : Option ℕ :=
  if w.length = N + 1 ∧ 2 ≤ bitsToNat w ∧ bitsToNat w ≤ 2 ^ N then some (bitsToNat w)
  else none

theorem decode_reject_iff (N : ℕ) (w : Program) :
    decodePaddedBase N w = none ↔ w.length ≠ N + 1 ∨ bitsToNat w < 2 ∨ 2 ^ N < bitsToNat w := by
  unfold decodePaddedBase
  split <;> simp_all <;> omega

theorem padBits_spec {N b : ℕ} (hb : 2 ≤ b) (hc : b ≤ 2 ^ N) :
    (padBits (N + 1) b).length = N + 1 ∧ bitsToNat (padBits (N + 1) b) = b ∧
    decodePaddedBase N (padBits (N + 1) b) = some b := by
  have ht := (bitLen_spec_and_log2 (by omega : 0 < b)).2.1.trans hc
  have hl := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp ht
  have he : (padBits (N + 1) b).length = N + 1 := by
    rw [padBits, List.length_append, List.length_replicate]
    change N + 1 - bitLen b + bitLen b = N + 1
    omega
  have hz : ∀ n, bitsToNat (List.replicate n false) = 0 := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih => simp [List.replicate_succ, bitsToNat_cons, ih]
  have hv : bitsToNat (padBits (N + 1) b) = b := by
    simp [padBits, bitsToNat_append, hz, bitsToNat_natToBits]
  exact ⟨he, hv, by simp [decodePaddedBase, he, hv, hb, hc]⟩

private lemma bits_unique (s t : Program) (hl : s.length = t.length)
    (he : bitsToNat s = bitsToNat t) : s = t := by
  induction s generalizing t with
  | nil => exact (List.eq_nil_of_length_eq_zero hl.symm).symm
  | cons b s ih =>
    cases t with
    | nil => simp at hl
    | cons c t =>
      have h := Nat.succ.inj hl
      have hs := bitsToNat_lt_two_pow s
      have ht := bitsToNat_lt_two_pow t
      rw [h] at hs
      rw [bitsToNat_cons, bitsToNat_cons, h] at he
      cases b <;> cases c <;> simp at he
      · rw [ih t h he]
      · omega
      · omega
      · rw [ih t h he]

theorem decodePaddedBase_iff {N b : ℕ} {w : Program} :
    decodePaddedBase N w = some b ↔ 2 ≤ b ∧ b ≤ 2 ^ N ∧ w = padBits (N + 1) b := by
  constructor
  · unfold decodePaddedBase
    split
    · rename_i h
      intro he
      cases Option.some.inj he
      obtain ⟨hl, hv, _⟩ := padBits_spec h.2.1 h.2.2
      exact ⟨h.2.1, h.2.2, bits_unique _ _ (h.1.trans hl.symm) hv.symm⟩
    · simp
  · rintro ⟨hb, hc, rfl⟩
    exact (padBits_spec hb hc).2.2

def prefixCompletionDecider (N : ℕ) (pred : ℕ → Bool) (z : Program) : Bool :=
  decide (z.length ≤ N + 1 ∧ 0 < ((programsOfLen (N + 1 - z.length)).filter fun s =>
    2 ≤ bitsToNat (z ++ s) ∧ bitsToNat (z ++ s) ≤ 2 ^ N ∧ pred (bitsToNat (z ++ s)) = true).card)

def Winner (N : ℕ) (pred : ℕ → Bool) (b : ℕ) : Prop :=
  2 ≤ b ∧ b ≤ 2 ^ N ∧ pred b = true

theorem prefixCompletionDecider_iff (N : ℕ) (pred : ℕ → Bool) (z : Program) :
    prefixCompletionDecider N pred z = true ↔
      ∃ s : Program, z.length + s.length = N + 1 ∧ Winner N pred (bitsToNat (z ++ s)) := by
  simp only [prefixCompletionDecider, decide_eq_true_eq, card_pos, Finset.Nonempty, mem_filter, mem_programsOfLen_iff, Winner]
  constructor
  · rintro ⟨h, s, hs, hw⟩
    exact ⟨s, by omega, hw⟩
  · rintro ⟨s, hs, hw⟩
    exact ⟨by omega, s, by omega, hw⟩

/-- Each queried child ends in zero. If that query fails, follow its sibling. -/
def extendPrefixWithLog (oracle : Program → Bool) : ℕ → Program → Program × List Program
  | 0, z => (z, [])
  | n + 1, z =>
    let child := z ++ [false]
    let next := if oracle child then child else z ++ [true]
    let result := extendPrefixWithLog oracle n next
    (result.1, child :: result.2)

def prefixSearchFromOracle (N : ℕ) (oracle : Program → Bool) : Option ℕ × List Program :=
  if oracle [] then
    let result := extendPrefixWithLog oracle (N + 1) []
    (decodePaddedBase N result.1, [] :: result.2)
  else (none, [[]])

private theorem trace_spec (oracle : Program → Bool) (n : ℕ) (z : Program) :
    (extendPrefixWithLog oracle n z).2.length = n ∧
      ∀ w ∈ (extendPrefixWithLog oracle n z).2, w.length ≤ z.length + n := by
  induction n generalizing z with
  | zero => simp [extendPrefixWithLog]
  | succ n ih =>
    let y := if oracle (z ++ [false]) then z ++ [false] else z ++ [true]
    have hy : y.length = z.length + 1 := by unfold y; split <;> simp
    obtain ⟨hl, hw⟩ := ih y
    change ((z ++ [false]) :: (extendPrefixWithLog oracle n y).2).length = n + 1 ∧ _
    refine ⟨by rw [List.length_cons, hl], ?_⟩
    intro w hm
    rcases List.mem_cons.mp hm with rfl | h
    · simp
    · have := hw w h
      omega

theorem prefixSearchFromOracle_query_bounds (N : ℕ) (oracle : Program → Bool) :
    let log := (prefixSearchFromOracle N oracle).2
    log.length = (if oracle [] then N + 2 else 1) ∧ log.length ≤ N + 2 ∧
      ∀ w ∈ log, w.length ≤ N + 1 := by
  obtain ⟨hl, hw⟩ := trace_spec oracle (N + 1) []
  cases h : oracle [] <;> simp [prefixSearchFromOracle, h, hl] at hw ⊢
  exact hw

private lemma zero_before_one (z a b : Program) (he : a.length = b.length) :
    bitsToNat (z ++ false :: a) < bitsToNat (z ++ true :: b) := by
  have ha := bitsToNat_lt_two_pow a
  rw [he] at ha
  simp only [bitsToNat_append, List.length_cons, bitsToNat_cons, he]
  simp
  omega

private theorem extend_least {N : ℕ} {pred : ℕ → Bool} {oracle : Program → Bool}
    (ho : ∀ z : Program, z.length ≤ N + 1 → oracle z = prefixCompletionDecider N pred z)
    (n : ℕ) (z : Program) (hl : z.length + n = N + 1)
    (hw : ∃ s : Program, s.length = n ∧ Winner N pred (bitsToNat (z ++ s))) :
    ∃ s : Program, s.length = n ∧ Winner N pred (bitsToNat (z ++ s)) ∧
      (extendPrefixWithLog oracle n z).1 = z ++ s ∧
      ∀ t : Program, t.length = n → Winner N pred (bitsToNat (z ++ t)) →
        bitsToNat (z ++ s) ≤ bitsToNat (z ++ t) := by
  induction n generalizing z with
  | zero =>
    obtain ⟨s, hs, h⟩ := hw
    have he := List.eq_nil_of_length_eq_zero hs
    subst s
    exact ⟨[], rfl, h, by simp [extendPrefixWithLog], fun t ht _ => by
      rw [List.eq_nil_of_length_eq_zero ht]⟩
  | succ n ih =>
    have hz : ∀ b : Bool, (z ++ [b]).length + n = N + 1 := by
      intro b; simp; omega
    have iff0 : oracle (z ++ [false]) = true ↔
        ∃ s : Program, s.length = n ∧ Winner N pred (bitsToNat (z ++ false :: s)) := by
      rw [ho _ (by have := hz false; omega), prefixCompletionDecider_iff]
      apply exists_congr
      intro s
      rw [← hz false, Nat.add_left_cancel_iff, List.append_assoc, List.singleton_append]
    by_cases h : oracle (z ++ [false]) = true
    · have hf := iff0.mp h
      obtain ⟨s, hs, win, he, least⟩ := ih (z ++ [false]) (hz false)
        (by simpa only [List.append_assoc, List.singleton_append] using hf)
      simp only [List.append_assoc, List.singleton_append] at win he least
      refine ⟨false :: s, by simp [hs], win, by simp [extendPrefixWithLog, h, he], ?_⟩
      rintro (_ | ⟨b,t⟩) ht hw'
      · simp at ht
      have ht' := Nat.succ.inj ht
      cases b
      · exact least t ht' hw'
      · exact (zero_before_one z s t (hs.trans ht'.symm)).le
    · have hf := mt iff0.mpr h
      have ht : ∃ s : Program, s.length = n ∧ Winner N pred (bitsToNat ((z ++ [true]) ++ s)) := by
        obtain ⟨_ | ⟨b,t⟩, ht, hw'⟩ := hw
        · simp at ht
        cases b
        · exact (hf ⟨t, Nat.succ.inj ht, hw'⟩).elim
        · exact ⟨t, Nat.succ.inj ht, by simpa using hw'⟩
      obtain ⟨s, hs, win, he, least⟩ := ih (z ++ [true]) (hz true) ht
      simp only [List.append_assoc, List.singleton_append] at win he least
      refine ⟨true :: s, by simp [hs], win, by simp [extendPrefixWithLog, h, he], ?_⟩
      rintro (_ | ⟨b,t⟩) ht' hw'
      · simp at ht'
      cases b
      · exact (hf ⟨t, Nat.succ.inj ht', hw'⟩).elim
      · exact least t (Nat.succ.inj ht') hw'

theorem prefixSearchFromOracle_spec_and_least_winner {N : ℕ} {pred : ℕ → Bool}
    {oracle : Program → Bool}
    (ho : ∀ z : Program, z.length ≤ N + 1 → oracle z = prefixCompletionDecider N pred z) :
    ((prefixSearchFromOracle N oracle).1 = none ↔ ¬ ∃ b, Winner N pred b) ∧
    (∀ b, (prefixSearchFromOracle N oracle).1 = some b ↔
      Winner N pred b ∧ ∀ a, Winner N pred a → b ≤ a) ∧
    (prefixSearchFromOracle N oracle).2.length =
      (if (prefixSearchFromOracle N oracle).1 = none then 1 else N + 2) := by
  have hroot : oracle [] = true ↔ ∃ b, Winner N pred b := by
    rw [ho _ (by simp), prefixCompletionDecider_iff]
    constructor
    · rintro ⟨s, _, hw⟩
      exact ⟨_, hw⟩
    · rintro ⟨b, hw⟩
      obtain ⟨hl, he, _⟩ := padBits_spec hw.1 hw.2.1
      exact ⟨padBits (N + 1) b, by simp [hl], by rw [List.nil_append, he]; exact hw⟩
  rw [(prefixSearchFromOracle_query_bounds N oracle).1]
  by_cases h : oracle [] = true
  · have ht := h
    rw [ho _ (by simp), prefixCompletionDecider_iff] at ht
    obtain ⟨s, hl, hw, he, hm⟩ := extend_least ho (N + 1) [] (by simp) (by simpa using ht)
    simp only [List.nil_append] at hw he hm
    have hres : (prefixSearchFromOracle N oracle).1 = some (bitsToNat s) := by
      simp [prefixSearchFromOracle, h, he, decodePaddedBase, hl, hw.1, hw.2.1]
    have hmin : ∀ b, Winner N pred b → bitsToNat s ≤ b := by
      intro b hb
      obtain ⟨hl', he', _⟩ := padBits_spec hb.1 hb.2.1
      exact (hm _ hl' (by rw [he']; exact hb)).trans_eq he'
    rw [hres]
    refine ⟨by simp [hroot.mp h], ?_, by simp [h]⟩
    intro b
    constructor
    · intro e
      cases Option.some.inj e
      exact ⟨hw, hmin⟩
    · rintro ⟨hb, hleast⟩
      exact congrArg some (le_antisymm (hmin b hb) (hleast _ hw))
  · have hn := mt hroot.mpr h
    have hno : ∀ b, ¬ Winner N pred b := not_exists.mp hn
    simp [prefixSearchFromOracle, h, hno]

/-- With exact oracle and predicate semantics, a large true discrepancy anywhere
in the allowed range forces the search to return a genuine failure. -/
theorem search_two_gap {N : ℕ} {x xHat : ℝ} {pred : ℕ → Bool} {oracle : Program → Bool}
    (ho : ∀ z : Program, z.length ≤ N + 1 → oracle z = prefixCompletionDecider N pred z)
    (hp : ∀ b, 2 ≤ b → b ≤ 2 ^ N → (pred b = true ↔ 3 / 8 < radixDiscrepancy b xHat N))
    (hx : |x - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N)
    (hw : ∃ b : ℕ, 2 ≤ b ∧ b ≤ 2 ^ N ∧ 1 / 2 < radixDiscrepancy b x N) :
    ∃ b : ℕ, (prefixSearchFromOracle N oracle).1 = some b ∧
      AcceptsTwoGap N b xHat ∧ 5 / 16 < radixDiscrepancy b x N ∧
      (prefixSearchFromOracle N oracle).2.length = N + 2 := by
  obtain ⟨a, ha, hc, hd⟩ := hw
  have hacc := ((twoGap_perturbation_and_separation hc hx).2.1 ha hd).2
  have hwin : Winner N pred a := ⟨ha, hc, (hp a ha hc).mpr hacc.2.2⟩
  obtain ⟨hn, hs, hl⟩ := prefixSearchFromOracle_spec_and_least_winner ho
  cases he : (prefixSearchFromOracle N oracle).1 with
  | none => exact (hn.mp he ⟨a, hwin⟩).elim
  | some b =>
    obtain ⟨hb, hb', ht⟩ := ((hs b).mp he).1
    have h : AcceptsTwoGap N b xHat := ⟨hb, hb', (hp b hb hb').mp ht⟩
    exact ⟨b, rfl, h, ((twoGap_perturbation_and_separation hb' hx).2.2.1 h).1,
      by simpa [he] using hl⟩

/-- Reject an absent delimiter, a zero horizon, or a prefix longer than the field. -/
def decideTuple (pred : ℕ → ℕ → Bool) (u : Program) : Bool :=
  match stripUnaryOnes u with
  | none => false
  | some (N, z) => if N = 0 ∨ N + 1 < z.length then false else prefixCompletionDecider N (pred N) z

theorem decideTuple_reject (pred : ℕ → ℕ → Bool) (u : Program)
    (h : ∀ N z, stripUnaryOnes u = some (N, z) → N = 0 ∨ N + 1 < z.length) :
    decideTuple pred u = false := by
  unfold decideTuple
  cases he : stripUnaryOnes u with
  | none => rfl
  | some p => exact ite_eq_left (h _ _ he)

/-! ## Extending a finite list of (slot, base) pairs by inactive requests -/

def entry (xs : List (ℕ × ℕ)) (u : ℕ) : ℕ × ℕ :=
  (xs[u - 1]?).getD (0, 0)

structure ValidList (xs : List (ℕ × ℕ)) : Prop where
  valid : ∀ u, 1 ≤ u → u ≤ xs.length →
    (entry xs u).1 % 2 = 0 ∧ 4 * u ≤ (entry xs u).1 ∧ 2 ≤ (entry xs u).2
  increasing : ∀ u v, 1 ≤ u → u < v → v ≤ xs.length → (entry xs u).1 < (entry xs v).1

def paddedRequests (xs : List (ℕ × ℕ)) (u : ℕ) : ℕ × ℕ :=
  if u ≤ xs.length then ((entry xs u).1, (entry xs u).2 - 1)
  else ((entry xs xs.length).1 + 4 * (u - xs.length), 1)

theorem paddedRequests_sparse {xs : List (ℕ × ℕ)} (h : ValidList xs) :
    IsSparseRequestStream (paddedRequests xs) := by
  have last : (entry xs xs.length).1 % 2 = 0 ∧ 4 * xs.length ≤ (entry xs xs.length).1 := by
    by_cases he : xs = []
    · subst xs; decide
    obtain ⟨heven, hsize, _⟩ := h.valid xs.length (List.length_pos_iff.mpr he) le_rfl
    exact ⟨heven, hsize⟩
  constructor
  · intro u hu
    unfold paddedRequests
    split
    · exact (h.valid u hu ‹_›).1
    · dsimp; omega
  · intro u hu
    unfold paddedRequests
    split
    · exact (h.valid u hu ‹_›).2.1
    · dsimp; omega
  · intro u v hu huv
    unfold paddedRequests
    split <;> split
    · exact h.increasing _ _ hu huv ‹_›
    · have hle : (entry xs u).1 ≤ (entry xs xs.length).1 := by
        rcases (show u ≤ xs.length by assumption).eq_or_lt with rfl | hlt
        · exact le_rfl
        · exact (h.increasing _ _ hu hlt le_rfl).le
      dsimp; omega
    · omega
    · dsimp; omega
  · intro u hu
    unfold paddedRequests
    split
    · have := (h.valid u hu ‹_›).2.2
      dsimp; omega
    · exact le_rfl

theorem padding_inactive {xs : List (ℕ × ℕ)} (h : ValidList xs) {u : ℕ} (hu : xs.length < u) :
    ¬ IsGloballyActivePair (paddedRequests xs) (paddedRequests xs u) := by
  rintro ⟨_, _, _, ha, _⟩
  have hs := (paddedRequests_sparse h).slots_sparse u (by omega)
  have ht : (paddedRequests xs u).2 = 1 := by simp [paddedRequests, hu.not_ge]
  omega

theorem extremeTrialIndex_streamLocalPerm_le_of_acceptsTwoGap
    {reqs : ℕ → ℕ × ℕ} (hreqs : IsSparseRequestStream reqs)
    {N u : ℕ} {x xHat : ℝ} (hu : 1 ≤ u)
    (hx : |x - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N)
    (ha : AcceptsTwoGap N ((reqs u).2 + 1) xHat) :
    extremeTrialIndex (streamLocalPerm reqs hreqs) x N (1 / 4) ≤ ((reqs u).1 : ℕ∞) := by
  obtain ⟨hj, hs, he⟩ := (streamLocalPerm_master hreqs).2.2.2.2.2.2 u hu
  refine (trialIndex_le_natCast_iff _ _ _ _ _).mpr ⟨_, hj, hs, ?_⟩
  rw [he]
  exact ((twoGap_perturbation_and_separation ha.2.1 hx).2.2.1 ha).2

theorem search_list_rank {xs : List (ℕ × ℕ)} (h : ValidList xs)
    {N u : ℕ} {x xHat : ℝ} {pred : ℕ → Bool} {oracle : Program → Bool}
    (hu : 1 ≤ u) (hur : u ≤ xs.length)
    (ho : ∀ z : Program, z.length ≤ N + 1 → oracle z = prefixCompletionDecider N pred z)
    (hs : (prefixSearchFromOracle N oracle).1 = some (entry xs u).2)
    (hp : ∀ b, Winner N pred b → 3 / 8 < radixDiscrepancy b xHat N)
    (hx : |x - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N) :
    extremeTrialIndex (streamLocalPerm (paddedRequests xs) (paddedRequests_sparse h))
      x N (1 / 4) ≤ ((entry xs u).1 : ℕ∞) := by
  have hw := (((prefixSearchFromOracle_spec_and_least_winner ho).2.1 _).mp hs).1
  have he : paddedRequests xs u = ((entry xs u).1, (entry xs u).2 - 1) := by
    simp [paddedRequests, hur]
  have ha : AcceptsTwoGap N ((paddedRequests xs u).2 + 1) xHat := by
    rw [he, Prod.snd, Nat.sub_add_cancel (by have := hw.1; omega)]
    exact ⟨hw.1, hw.2.1, hp _ hw⟩
  simpa only [he] using
    extremeTrialIndex_streamLocalPerm_le_of_acceptsTwoGap (paddedRequests_sparse h) hu hx ha

end NormalityChecker.Phase97Complexity
