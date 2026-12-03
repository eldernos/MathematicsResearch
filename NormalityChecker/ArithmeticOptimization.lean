module

public import NormalityChecker.ArithmeticSynthesis
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Arctan
public import Mathlib.NumberTheory.LegendreSymbol.JacobiSymbol

/-! # Arithmetic optimization

Exact logarithm certificates, masking and exclusion, dyadic groups, finite
state recurrences, and carry calculations for Phase 42.
-/

@[expose] public section

open Finset

namespace NormalityChecker.ArithmeticOptimization

section Logarithms

/-- A Taylor argument, its cutoff multiplier, and its integer weight after
clearing the common coefficient denominator. -/
structure LogRow where
  argument : ℚ
  cutoff : ℕ
  weight : ℤ

def logRows24 : Fin 24 → LogRow :=
  ![⟨-15/2048, 2, -2798⟩, ⟨-7/1024, 2, -2927⟩, ⟨-11/2048, 2, 765⟩,
    ⟨-1/256, 2, 693⟩, ⟨-1/2048, 2, -1335⟩, ⟨1/1024, 2, -2100⟩,
    ⟨1/512, 2, 2798⟩, ⟨7/2048, 2, -1335⟩, ⟨9/2048, 2, 724⟩,
    ⟨5/1024, 2, -2093⟩, ⟨11/2048, 2, -2927⟩, ⟨1/128, 2, -1335⟩,
    ⟨-3/65536, 1, 1448⟩, ⟨-59/2097152, 1, -683⟩, ⟨-37/4194304, 1, -1448⟩,
    ⟨-3/524288, 1, -765⟩, ⟨1/262144, 1, -1448⟩, ⟨21/4194304, 1, -1417⟩,
    ⟨11/524288, 1, 1335⟩, ⟨3/131072, 1, 3481⟩, ⟨5/131072, 1, 2100⟩,
    ⟨41/1048576, 1, 1448⟩, ⟨117/2097152, 1, 1448⟩, ⟨1/16384, 1, 2927⟩]

def logRows342 : Fin 10 → LogRow :=
  ![⟨-1/32, 2, -174⟩, ⟨-3/128, 2, -190⟩, ⟨-1/256, 2, 174⟩,
    ⟨-9/32768, 1, -174⟩, ⟨23/65536, 1, -9⟩, ⟨29/65536, 1, 174⟩,
    ⟨31/32768, 1, 171⟩, ⟨1/1024, 1, 192⟩, ⟨1/64, 2, -162⟩, ⟨5/256, 2, -342⟩]

def logRows264 : Fin 13 → LogRow :=
  ![⟨-1/32, 2, -183⟩, ⟨-3/128, 2, -262⟩, ⟨-1/64, 2, -90⟩,
    ⟨-3/256, 2, 252⟩, ⟨-1/256, 2, 174⟩, ⟨-9/32768, 1, -264⟩,
    ⟨7/32768, 1, -90⟩, ⟨29/65536, 1, 264⟩, ⟨33/65536, 1, 90⟩,
    ⟨15/16384, 1, -81⟩, ⟨1/1024, 1, 264⟩, ⟨5/256, 2, -90⟩, ⟨1/32, 2, -252⟩]

/-- The crossing representation, with all weights multiplied by 16. -/
def logRowsCrossing : Fin 13 → LogRow :=
  ![⟨-7/256, 24, -8512⟩, ⟨-3/128, 24, -112⟩, ⟨-1/64, 24, 22489⟩,
    ⟨-3/256, 24, 5600⟩, ⟨-1/4096, 10, -33945⟩, ⟨-29/131072, 10, -64⟩,
    ⟨-95/524288, 10, -5728⟩, ⟨-3/65536, 10, 2864⟩, ⟨3/131072, 10, 5728⟩,
    ⟨53/262144, 10, 8512⟩, ⟨7/32768, 10, 128⟩, ⟨1/64, 24, 22569⟩,
    ⟨1/32, 24, -5472⟩]

def logProduct {n : ℕ} (rows : Fin n → LogRow) : ℚ :=
  ∏ i, (1 + (rows i).argument) ^ (rows i).weight

def logMoment {n : ℕ} (rows : Fin n → LogRow) (h j : ℕ) : ℚ :=
  ∑ i, if (rows i).cutoff = h then (rows i).weight * (rows i).argument ^ j else 0

set_option maxRecDepth 8192 in
/-- The 24-row weighted product gives the exact logarithm identity for ln 2. -/
theorem log_twenty_four_product : logProduct logRows24 = 2 := by
  decide +kernel

/-- The ten-row representation with coefficient height 342 has product two. -/
theorem log_height_342_product : logProduct logRows342 = 2 := by
  decide +kernel

/-- The thirteen-row representation with coefficient height 264 has product two. -/
theorem log_height_264_product : logProduct logRows264 = 2 := by
  decide +kernel

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1000000 in
/-- The product for the crossing point after clearing the weight denominator. -/
theorem log_crossing_product : logProduct logRowsCrossing = 2 ^ (16 : ℕ) := by
  decide +kernel

/-- The first moment cancels in the upper Taylor band of the 24-row identity. -/
theorem log_twenty_four_top_moment : logMoment logRows24 2 1 = 0 := by
  decide +kernel

/-- The first moment cancels in the upper Taylor band of the height-342 identity. -/
theorem log_height_342_top_moment : logMoment logRows342 2 1 = 0 := by
  decide +kernel

/-- The first moment cancels in the upper Taylor band of the height-264 identity. -/
theorem log_height_264_top_moment : logMoment logRows264 2 1 = 0 := by
  decide +kernel

/-- Both moments needed to cancel the crossing point's two upper bands vanish. -/
theorem log_crossing_top_moments :
    logMoment logRowsCrossing 24 1 = 0 ∧ logMoment logRowsCrossing 24 2 = 0 := by
  decide +kernel

/-- The crossing rows have power-of-two denominators and maximal clearing cost 192.
The termwise precision bound is attained at the row with argument −1/4096 and cutoff 10. -/
theorem log_crossing_schedule_certificate :
    (∀ i, (2 : ℚ) ^ (120 : ℕ) * |(logRowsCrossing i).argument| ^ (logRowsCrossing i).cutoff ≤ 1) ∧
      univ.sup (fun i => (logRowsCrossing i).cutoff * Nat.log 2 (logRowsCrossing i).argument.den) = 192 ∧
      (∀ i, 2 ^ Nat.log 2 (logRowsCrossing i).argument.den = (logRowsCrossing i).argument.den) ∧
      (∃ i, (2 : ℚ) ^ (120 : ℕ) * |(logRowsCrossing i).argument| ^ (logRowsCrossing i).cutoff = 1) := by
  decide +kernel

/-- The Gaussian integer product underlying the arctangent addition identity. -/
theorem gaussian_arctan_product :
    (3 + Complex.I) * (7 + Complex.I) = 10 * (2 + Complex.I) := by
  apply Complex.ext <;> norm_num [Complex.mul_re, Complex.mul_im]

/-- The arctangent of one half splits into terms of smaller Taylor argument. -/
theorem arctan_half_addition :
    Real.arctan (1/2) = Real.arctan (1/3) + Real.arctan (1/7) := by
  rw [Real.arctan_add (by norm_num : (1/3 : ℝ) * (1/7) < 1)]
  congr 1
  norm_num

/-- A rational upper bound for the logarithm appearing in the combined rate. -/
theorem log_two_rational_upper : Real.log 2 < 693148 / 1000000 := by
  linarith [Real.log_two_lt_d9]

/-- Numerical comparisons used in the rate deduction for `logRows24`. The paper proof
gives precision slope 14, odd-denominator mass 1, and unshifted reduced binary depth
limsup 22, so the shifted coordinates are 1/14 and (22 − 14)/14 = 4/7. The odd-mass
deduction uses the prime number theorem. -/
theorem log_twenty_four_rate :
    (1/14 : ℝ) + (4/7) * Real.log 2 < 1/2 ∧
      (1/14 : ℚ) < 1/10 ∧ (4/7 : ℚ) < 3/5 := by
  exact ⟨by linarith [log_two_rational_upper], by norm_num, by norm_num⟩

/-- Numerical bound used in the rate deduction for `logRowsCrossing`. The paper proof
uses precision slope 120, odd-denominator mass 10, and termwise clearing slope 192,
yielding shifted coordinates 10/120 and (192 − 120)/120. It uses the prime number
theorem for the odd mass. -/
theorem log_crossing_rate : (1/12 : ℝ) + (3/5) * Real.log 2 < 1/2 := by
  linarith [log_two_rational_upper]

end Logarithms

section BandExclusion

/-- Cutoff, dyadic depth, and signed numerator. -/
abbrev BandNode := ℕ × ℕ × ℤ

def band191List : List BandNode :=
  [24, 10].flatMap fun h =>
    (List.range (191 / h + 1)).flatMap fun k =>
      if 120 / h ≤ k then
        ((List.range (2 ^ (k - 120 / h) + 1)).filter fun (j : ℕ) => j % 2 == 1).flatMap
          fun (j : ℕ) => [(h, k, -(j : ℤ)), (h, k, (j : ℤ))]
      else []

/-- The unpruned dyadic alphabet at precision 120 and clearing budget 191. -/
def band191Alphabet : Finset BandNode := band191List.toFinset

/-- The full dyadic alphabet has 264 columns before any restriction on the weights. -/
theorem band191_alphabet_card : band191Alphabet.card = 264 := by decide +kernel

/-- Membership after taking the h-th root of the termwise precision bound. -/
theorem band191_alphabet_mem (h k : ℕ) (j : ℤ) :
    (h, k, j) ∈ band191Alphabet ↔
      (h = 24 ∨ h = 10) ∧ k * h ≤ 191 ∧ 120 / h ≤ k ∧
        j.natAbs % 2 = 1 ∧ j.natAbs ≤ 2 ^ (k - 120 / h) := by
  simp only [band191Alphabet, List.mem_toFinset, band191List, List.mem_flatMap,
    List.mem_cons, List.not_mem_nil, or_false, List.mem_range]
  constructor
  · rintro ⟨h', hh', k', hk', hm⟩
    split at hm
    next hk =>
      simp only [List.mem_flatMap, List.mem_filter, List.mem_range, beq_iff_eq,
        List.mem_cons, List.not_mem_nil, or_false, Prod.mk.injEq] at hm
      obtain ⟨a, ⟨ha, hao⟩, hj | hj⟩ := hm
      all_goals
        obtain ⟨rfl, rfl, rfl⟩ := hj
        refine ⟨hh', ?_, hk, by simpa using hao, by simpa using Nat.le_of_lt_succ ha⟩
        rcases hh' with rfl | rfl <;> omega
    next => simp at hm
  · rintro ⟨hh, hk, hmin, hj, hmax⟩
    refine ⟨h, hh, k, ?_, ?_⟩
    · rcases hh with rfl | rfl <;> omega
    · simp only [ite_eq_left hmin, List.mem_flatMap, List.mem_filter, List.mem_range, beq_iff_eq,
        List.mem_cons, List.not_mem_nil, or_false, Prod.mk.injEq, true_and]
      refine ⟨j.natAbs, ⟨Nat.lt_succ_of_le hmax, hj⟩, ?_⟩
      rcases Int.natAbs_eq j with hj' | hj'
      · exact Or.inr hj'
      · exact Or.inl hj'

/-- The integer form of the original termwise precision test. -/
theorem band191_precision_iff {h k j : ℕ} (hh : h = 24 ∨ h = 10) (hj : 0 < j) :
    2 ^ (120 : ℕ) * j ^ h ≤ (2 ^ k) ^ h ↔ 120 / h ≤ k ∧ j ≤ 2 ^ (k - 120 / h) := by
  have hh₀ : h ≠ 0 := by omega
  have he : 120 = 120 / h * h := by rcases hh with rfl | rfl <;> decide
  nth_rw 1 [he]
  rw [pow_mul, ← mul_pow, pow_le_pow_iff_left₀ (Nat.zero_le _) (Nat.zero_le _) hh₀]
  have hp : (0 : ℕ) < 2 ^ (120 / h) := by positivity
  constructor
  · intro hle
    have hk : 120 / h ≤ k := (pow_le_pow_iff_right₀ (by decide : 1 < (2 : ℕ))).mp
      ((Nat.le_mul_of_pos_right _ hj).trans hle)
    have he' : (2 : ℕ) ^ k = 2 ^ (120 / h) * 2 ^ (k - 120 / h) := by
      rw [← pow_add, Nat.add_sub_of_le hk]
    exact ⟨hk, Nat.le_of_mul_le_mul_left (he' ▸ hle) hp⟩
  · rintro ⟨hk, hj'⟩
    rw [show (2 : ℕ) ^ k = 2 ^ (120 / h) * 2 ^ (k - 120 / h) by
      rw [← pow_add, Nat.add_sub_of_le hk]]
    exact Nat.mul_le_mul_left _ hj'

/-- The budget-191 alphabet consists exactly of the reduced dyadic nodes at cutoffs
24 and 10 satisfying the original termwise clearing and precision tests. -/
theorem band191_alphabet_mem_iff_precision (h k : ℕ) (j : ℤ) :
    (h, k, j) ∈ band191Alphabet ↔
      (h = 24 ∨ h = 10) ∧ k * h ≤ 191 ∧ j.natAbs % 2 = 1 ∧
        2 ^ (120 : ℕ) * j.natAbs ^ h ≤ (2 ^ k) ^ h := by
  rw [band191_alphabet_mem]
  constructor
  · rintro ⟨hh, hk, hmin, hj, hmax⟩
    exact ⟨hh, hk, hj, (band191_precision_iff hh (by omega)).mpr ⟨hmin, hmax⟩⟩
  · rintro ⟨hh, hk, hj, hp⟩
    obtain ⟨hmin, hmax⟩ := (band191_precision_iff hh (by omega)).mp hp
    exact ⟨hh, hk, hmin, hj, hmax⟩

def band191Numerator (node : BandNode) : ℕ :=
  ((2 : ℤ) ^ node.2.1 + node.2.2).toNat

/-- The prime valuation of 1 + j/2^k in a column of the band system. -/
def band191Valuation (p : ℕ) (node : BandNode) : ℚ :=
  (band191Numerator node).factorization p - if p = 2 then (node.2.1 : ℚ) else 0

/-- The Taylor-prefix row on (12, 24], where only the first long term is present. -/
def band191Top (node : BandNode) : ℚ :=
  if node.1 = 24 then (node.2.2 : ℚ) / 2 ^ node.2.1 else 0

-- Sparse prime weights from the dual certificate, scaled by 882. The top
-- row has scaled coefficient -1280, and absent prime rows have weight zero.
def band191Dual : List (ℕ × ℤ) :=
    [(2, 882), (3, 1398), (5, 2048), (7, 2476), (11, 3052),
    (13, 3264), (17, 3604), (19, 3746), (23, 3990), (29, 4284),
    (31, 4370), (37, 4594), (41, 4726), (43, 4786), (47, 4898),
    (53, 5052), (59, 16758), (61, 15876), (67, 5350), (71, 5424),
    (73, 5460), (79, 5560), (83, 5622), (89, 5712), (97, 5822),
    (101, -5698), (103, 15360), (107, 5946), (109, 5970), (113, 6016),
    (127, 6164), (131, 6204), (137, 6260), (139, 6278), (149, 6368),
    (151, 6384), (157, 6434), (163, 6482), (167, 6512), (173, 18128),
    (179, 18172), (181, 6615), (191, -3962), (193, 6696), (197, 6720),
    (199, 6736), (211, 6810), (223, 16758), (227, 6902), (229, 6914),
    (233, 6936), (239, 15876), (241, 6980), (251, 16758), (257, 7062),
    (269, 16758), (271, 7128), (277, 15360), (281, 14478), (283, 7184),
    (293, 16758), (307, -3358), (313, 7312), (317, 15876), (331, 7382),
    (337, 14994), (347, 16758), (349, 15876), (353, 7464), (383, 7570),
    (409, 15876), (419, 7684), (433, -3846), (439, 7742), (457, 7794),
    (491, 7884), (509, -1532), (541, 8010), (571, 8078), (587, 8114),
    (593, 8126), (619, 8178), (653, 8246), (661, -2382), (673, 8286),
    (701, 8338), (727, -1078), (761, 8442), (809, 8520), (823, 8542),
    (839, 8566), (881, 8630), (887, 8640), (907, 8668), (971, 8752),
    (991, 8778), (1181, 9002), (1231, 9054), (1279, 9102), (1301, 9124),
    (1327, 9150), (1481, -2280), (1579, 9372), (1613, 9398), (1759, 9508),
    (1777, -2048), (1783, 9526), (1879, 9592), (1913, 9616), (2081, 9722),
    (2131, 9752), (2203, 9796), (2341, 9872), (2383, 9894), (2473, 9942),
    (2521, 9966), (2557, 9984), (2609, 10010), (2621, 10016), (2689, 10048),
    (2731, 10068), (2789, 10096), (2803, 10102), (2819, 10108), (2897, 10143),
    (3121, 10238), (3217, 10276), (3257, 10292), (3319, 10316), (3361, 10332),
    (3449, 10366), (3719, 10462), (4003, 10554), (4129, 10594), (4229, 10624),
    (4481, 10698), (4519, 10710), (4639, 10742), (4723, 10766), (4993, 10836),
    (5297, 10910), (5351, 10924), (5519, 10964), (6317, 11136), (6473, 11166),
    (6553, 11182), (6637, 11198), (6899, 11248), (6991, 11264), (7283, 11316),
    (7489, 11352), (8191, 11466), (8737, 11548), (9041, 11592), (9199, 11614),
    (9533, 11658), (10487, 11780), (11399, 11886), (13109, 12064), (13441, 12096),
    (13799, 12130), (14173, 12164), (14561, 12198), (14563, 12198), (14983, 12234),
    (15887, 12308), (15889, 12308), (16381, 12348), (17477, 12430), (18077, 12474),
    (19417, 12564), (19421, 12564), (20161, 12612), (21841, 12714), (23827, 12824),
    (23831, 12824), (23833, 12824), (24967, 12884), (24971, 12884), (26209, 12946),
    (29123, 13080), (29129, 13080), (29131, 13080), (30839, 13154), (30841, 13154),
    (32771, 13230), (34949, 13312), (34961, 13312), (37441, 13400), (37447, 13400),
    (43691, 13596), (47653, 13706), (47657, 13706), (47659, 13706), (52433, 13828),
    (58243, 13962), (65521, 14112), (65537, 14112), (65539, 14112), (65543, 14112),
    (65551, 14112), (74887, 14282), (74891, 14282), (74897, 14282), (74903, 14282),
    (87383, 14478), (104849, 14710), (104851, 14710), (104869, 14710), (104879, 14710),
    (131041, 14994), (131059, 14994), (131063, 14994), (131071, 14994), (131101, 14994),
    (174721, 15360), (174737, 15360), (174749, 15360), (174761, 15360), (174763, 15360),
    (174767, 15360), (174773, 15360), (174799, 15360), (262103, 15876), (262109, 15876),
    (262111, 15876), (262121, 15876), (262127, 15876), (262133, 15876), (262139, 15876),
    (262147, 15876), (262151, 15876), (262153, 15876), (262187, 15876), (262193, 15876),
    (524171, 16758), (524189, 16758), (524197, 16758), (524201, 16758), (524203, 16758),
    (524219, 16758), (524221, 16758), (524231, 16758), (524243, 16758), (524257, 16758),
    (524261, 16758), (524269, 16758), (524287, 16758), (524309, 16758), (524341, 16758),
    (524347, 16758), (524351, 16758), (524353, 16758), (524369, 16758), (524387, 16758),
    (524389, 16758), (524411, 16758), (524413, 16758)]

def band191DualWeight (p : ℕ) : ℚ := ((band191Dual.lookup p).getD 0 : ℤ)

def band191DualSupport : Finset ℕ := (band191Dual.map Prod.fst).toFinset

private theorem band191_weight_eq_zero {p : ℕ} (hp : p ∉ band191DualSupport) :
    band191DualWeight p = 0 := by
  have hn : band191Dual.lookup p = none := by
    rw [List.lookup_eq_none_iff]
    intro pair hm
    have hne : p ≠ pair.1 := fun he =>
      hp (List.mem_toFinset.mpr (List.mem_map.mpr ⟨pair, hm, he.symm⟩))
    simpa using hne
  simp [band191DualWeight, hn]

private theorem band191_factor_dot (n : ℕ) :
    ∑ p ∈ band191DualSupport, band191DualWeight p * (n.factorization p : ℚ) =
      (n.primeFactorsList.map band191DualWeight).sum := by
  rw [sum_list_map_count]
  simp only [nsmul_eq_mul, Nat.primeFactorsList_count_eq, mul_comm (band191DualWeight _)]
  let s := band191DualSupport ∪ n.primeFactorsList.toFinset
  calc
    _ = ∑ p ∈ s, (n.factorization p : ℚ) * band191DualWeight p := by
      apply sum_subset subset_union_left
      intro p _ hp
      rw [band191_weight_eq_zero hp, mul_zero]
    _ = _ := by
      symm
      apply sum_subset subset_union_right
      intro p _ hp
      rw [← Nat.primeFactorsList_count_eq, List.count_eq_zero_of_not_mem
        (fun hm => hp (List.mem_toFinset.mpr hm)), Nat.cast_zero, zero_mul]

set_option maxRecDepth 65536 in
set_option maxHeartbeats 2000000 in
private theorem band191_replay :
    band191List.all (fun node => decide
      (((band191Numerator node).primeFactorsList.map band191DualWeight).sum =
        882 * (node.2.1 : ℚ) + 1280 * band191Top node)) = true := by
  decide +kernel

/-- The scaled dual vector annihilates each column of the full alphabet. -/
theorem band191_dual_annihilates {node : BandNode} (hn : node ∈ band191Alphabet) :
    (∑ p ∈ band191DualSupport, band191DualWeight p * band191Valuation p node) -
      1280 * band191Top node = 0 := by
  have h := of_decide_eq_true (List.all_eq_true.mp band191_replay node (List.mem_toFinset.mp hn))
  have h₂ : 2 ∈ band191DualSupport := by decide +kernel
  have hw : band191DualWeight 2 = 882 := by decide +kernel
  simp only [band191Valuation, mul_sub, sum_sub_distrib, mul_ite, mul_zero]
  rw [sum_ite_eq', ite_eq_left h₂, hw, band191_factor_dot, h]
  ring

/-- The scaled dual vector pairs to 882 with the target valuation of 2.
Dividing by 882 gives the normalization yᵀb = 1. -/
private theorem band191_dual_target :
    (∑ p ∈ band191DualSupport, band191DualWeight p * (if p = 2 then 1 else 0)) = 882 := by
  decide +kernel

/-- In unscaled units the target pairing is one, with top coefficient
−640/441. The prime weights and top weight use the same normalization. -/
theorem band191_dual_normalized (node : BandNode) (hn : node ∈ band191Alphabet) :
    (∑ p ∈ band191DualSupport, (band191DualWeight p / 882) * band191Valuation p node) -
        (640/441) * band191Top node = 0 ∧
      (∑ p ∈ band191DualSupport, (band191DualWeight p / 882) * (if p = 2 then 1 else 0)) = 1 := by
  have hs (f : ℕ → ℚ) :
      (∑ p ∈ band191DualSupport, (band191DualWeight p / 882) * f p) =
        (∑ p ∈ band191DualSupport, band191DualWeight p * f p) / 882 := by
    rw [sum_div]
    apply sum_congr rfl
    intro p _
    ring
  constructor
  · rw [hs]
    linarith [band191_dual_annihilates hn]
  · rw [hs, band191_dual_target]
    norm_num

/-- At precision 120 and budget 191, no rational weights on the dyadic alphabet with
cutoffs 24 and 10 can satisfy the valuation equations for ln 2 and cancel the first
moment on (12, 24]. The (10, 12] row has dual weight zero. The valuation equations
are indexed by all naturals because both sides vanish off the primes. Exclusion at
smaller budgets follows by alphabet inclusion in the paper proof. The crossing
table supplies the separate finite certificate at budget 192. -/
theorem band191_infeasible (a : BandNode → ℚ)
    (hv : ∀ p : ℕ, ∑ node ∈ band191Alphabet, a node * band191Valuation p node =
      if p = 2 then 1 else 0)
    (ht : ∑ node ∈ band191Alphabet, a node * band191Top node = 0) : False := by
  have h : ∑ node ∈ band191Alphabet,
      a node * ((∑ p ∈ band191DualSupport, band191DualWeight p * band191Valuation p node) -
        1280 * band191Top node) = 0 := by
    exact sum_eq_zero (fun _ hn => by rw [band191_dual_annihilates hn, mul_zero])
  simp only [mul_sub, sum_sub_distrib, mul_sum] at h
  rw [sum_comm] at h
  have hs : ∀ p ∈ band191DualSupport,
      (∑ node ∈ band191Alphabet, a node * (band191DualWeight p * band191Valuation p node)) =
        band191DualWeight p * (if p = 2 then 1 else 0) := by
    intro p _
    simp_rw [mul_left_comm (a _) (band191DualWeight p), ← mul_sum, hv]
  have he :
      (∑ node ∈ band191Alphabet, a node * (1280 * band191Top node)) = 0 := by
    simp_rw [mul_left_comm (a _) (1280 : ℚ), ← mul_sum, ht, mul_zero]
  rw [sum_congr rfl hs, band191_dual_target, he, sub_zero] at h
  norm_num at h

end BandExclusion

section Masking

/-- The integer part of a scaled fractional part is a Euclidean remainder.
This holds at the endpoints and for negative representatives. -/
private theorem floor_mul_fract {m : ℤ} (hm : 0 < m) (x : ℝ) :
    ⌊(m : ℝ) * Int.fract x⌋ = ⌊(m : ℝ) * x⌋ % m := by
  have h := Int.fract_lt_one x
  have h' := Int.fract_nonneg x
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  have hlow : 0 ≤ ⌊(m : ℝ) * Int.fract x⌋ := Int.floor_nonneg.mpr (by positivity)
  have hhigh : ⌊(m : ℝ) * Int.fract x⌋ < m := by
    rw [Int.floor_lt]
    nlinarith
  have heq : (m : ℝ) * x = (m : ℝ) * Int.fract x + (↑(m * ⌊x⌋) : ℝ) := by
    push_cast
    rw [Int.fract]
    ring
  rw [heq, Int.floor_add_intCast, Int.add_emod, Int.mul_emod, Int.emod_self, zero_mul,
    Int.zero_emod, add_zero, Int.emod_emod, Int.emod_eq_of_lt hlow hhigh]

/-- The high numerator block translates the observed prefix modulo the radix power. -/
theorem adelic_masking {m : ℤ} (hm : 0 < m) (u : ℤ) (α : ℝ) :
    ⌊(m : ℝ) * Int.fract ((u : ℝ) / m + α)⌋ =
      (u + ⌊(m : ℝ) * α⌋) % m := by
  rw [floor_mul_fract hm]
  have hm' : (m : ℝ) ≠ 0 := by exact_mod_cast hm.ne'
  rw [show (m : ℝ) * ((u : ℝ) / m + α) = (m : ℝ) * α + u by field_simp; ring,
    Int.floor_add_intCast, add_comm]

/-- Every prescribed prefix has a unique high numerator block. -/
theorem adelic_masking_unique {m w : ℤ} (hm : 0 < m) (hw₀ : 0 ≤ w) (hw : w < m)
    (α : ℝ) :
    ∃! u : ℤ, (0 ≤ u ∧ u < m) ∧
      ⌊(m : ℝ) * Int.fract ((u : ℝ) / m + α)⌋ = w := by
  let k := ⌊(m : ℝ) * α⌋
  refine ⟨(w - k) % m, ⟨⟨Int.emod_nonneg _ hm.ne', Int.emod_lt_of_pos _ hm⟩, ?_⟩, ?_⟩
  · rw [adelic_masking hm]
    change (((w - k) % m) + k) % m = w
    rw [Int.emod_add_emod, sub_add_cancel, Int.emod_eq_of_lt hw₀ hw]
  · rintro u ⟨⟨hu₀, hu⟩, he⟩
    rw [adelic_masking hm] at he
    change (u + k) % m = w at he
    rw [← he, Int.emod_sub_emod, add_sub_cancel_right, Int.emod_eq_of_lt hu₀ hu]

/-- After the masked prefix, every further radix shift has the same fractional part. -/
theorem adelic_masking_tail {b : ℕ} (hb : b ≠ 0) (P t : ℕ) (u : ℤ) (α : ℝ) :
    Int.fract ((b : ℝ) ^ (P + t) * ((u : ℝ) / (b : ℝ) ^ P + α)) =
      Int.fract ((b : ℝ) ^ (P + t) * α) := by
  have hb' : (b : ℝ) ≠ 0 := by exact_mod_cast hb
  rw [show (b : ℝ) ^ (P + t) * ((u : ℝ) / (b : ℝ) ^ P + α) =
      (b : ℝ) ^ (P + t) * α + (↑((b : ℤ) ^ t * u) : ℝ) by
    push_cast
    rw [pow_add]
    field_simp
    ring]
  exact Int.fract_add_intCast _ _

private theorem floor_sub_unit (x R : ℝ) (h₀ : 0 ≤ R) (h₁ : R ≤ 1) :
    ⌊x - R⌋ = ⌊x⌋ - if Int.fract x < R then 1 else 0 := by
  have hy₀ := Int.fract_nonneg x
  have hy₁ := Int.fract_lt_one x
  rw [show x - R = Int.fract x - R + (⌊x⌋ : ℝ) by unfold Int.fract; ring,
    Int.floor_add_intCast]
  split_ifs with h
  · have he : ⌊Int.fract x - R⌋ = -1 := Int.floor_eq_iff.mpr (by push_cast; constructor <;> linarith)
    omega
  · have he : ⌊Int.fract x - R⌋ = 0 := Int.floor_eq_iff.mpr (by push_cast; constructor <;> linarith)
    omega

private theorem floor_add_unit (x R : ℝ) (h₀ : 0 ≤ R) (h₁ : R ≤ 1) :
    ⌊x + R⌋ = ⌊x⌋ + if 1 - R ≤ Int.fract x then 1 else 0 := by
  have hy₀ := Int.fract_nonneg x
  have hy₁ := Int.fract_lt_one x
  rw [show x + R = Int.fract x + R + (⌊x⌋ : ℝ) by unfold Int.fract; ring,
    Int.floor_add_intCast]
  split_ifs with h
  · have he : ⌊Int.fract x + R⌋ = 1 := Int.floor_eq_iff.mpr (by push_cast; constructor <;> linarith)
    omega
  · have he : ⌊Int.fract x + R⌋ = 0 := Int.floor_eq_iff.mpr (by push_cast; constructor <;> linarith)
    omega

/-- Same-side floor disagreement is the difference of two strict indicators. -/
theorem same_side_floor_disagreement (x R₁ R₂ : ℝ)
    (h₀ : 0 ≤ R₂) (h₂ : R₂ ≤ R₁) (h₁ : R₁ ≤ 1) :
    ⌊x - R₂⌋ - ⌊x - R₁⌋ =
      (if Int.fract x < R₁ then 1 else 0) - (if Int.fract x < R₂ then 1 else 0) := by
  rw [floor_sub_unit x R₂ h₀ (h₂.trans h₁), floor_sub_unit x R₁ (h₀.trans h₂) h₁]
  ring

/-- The same-side floors differ precisely on the half-open interval between the shifts. -/
theorem same_side_floor_disagreement_iff (x R₁ R₂ : ℝ)
    (h₀ : 0 ≤ R₂) (h₂ : R₂ ≤ R₁) (h₁ : R₁ ≤ 1) :
    ⌊x - R₂⌋ - ⌊x - R₁⌋ = 1 ↔ R₂ ≤ Int.fract x ∧ Int.fract x < R₁ := by
  rw [same_side_floor_disagreement x R₁ R₂ h₀ h₂ h₁]
  split_ifs <;> simp_all

/-- The endpoint conventions in the straddling case are strict on the left
and inclusive on the right. -/
theorem straddling_floor_disagreement (x lower upper : ℝ)
    (hl : 0 ≤ lower) (hu : 0 ≤ upper) (h : lower + upper ≤ 1) :
    ⌊x + upper⌋ - ⌊x - lower⌋ =
      (if Int.fract x < lower then 1 else 0) + (if 1 - upper ≤ Int.fract x then 1 else 0) := by
  rw [floor_add_unit x upper hu (by linarith), floor_sub_unit x lower hl (by linarith)]
  ring

/-- The straddling floors agree precisely between the two boundary strips. -/
theorem straddling_floor_agreement_iff (x lower upper : ℝ)
    (hl : 0 ≤ lower) (hu : 0 ≤ upper) (h : lower + upper ≤ 1) :
    ⌊x + upper⌋ = ⌊x - lower⌋ ↔ lower ≤ Int.fract x ∧ Int.fract x < 1 - upper := by
  rw [← sub_eq_zero, straddling_floor_disagreement x lower upper hl hu h]
  split_ifs <;> simp_all
  linarith

/-- Bézout splitting with both local numerators in their canonical ranges. -/
theorem adelic_split {m q : ℤ} (hm : 0 < m) (hq : 0 < q) (hc : IsCoprime m q) (A : ℤ) :
    ∃ I U V : ℤ, 0 ≤ U ∧ U < m ∧ 0 ≤ V ∧ V < q ∧
      A = m * q * I + q * U + m * V := by
  obtain ⟨s, t, hst⟩ := hc
  refine ⟨(A * t) / m + (A * s) / q, (A * t) % m, (A * s) % q,
    Int.emod_nonneg _ hm.ne', Int.emod_lt_of_pos _ hm,
    Int.emod_nonneg _ hq.ne', Int.emod_lt_of_pos _ hq, ?_⟩
  calc
    A = A * (s * m + t * q) := by rw [hst, mul_one]
    _ = _ := by
      conv_lhs =>
        rw [show A * (s * m + t * q) = q * (A * t) + m * (A * s) by ring,
          ← Int.emod_add_ediv_mul (A * t) m, ← Int.emod_add_ediv_mul (A * s) q]
      ring

/-- The carry into the radial integer part is accounted for exactly by the
off-radix component of a Bézout split. -/
theorem adelic_split_floor {m q I U V A : ℤ} (hq : q ≠ 0)
    (h : A = m * q * I + q * U + m * V) :
    ⌊(A : ℝ) / q⌋ = m * I + U + ⌊(m : ℝ) * V / q⌋ := by
  have hq' : (q : ℝ) ≠ 0 := by exact_mod_cast hq
  rw [show (A : ℝ) / q = (m : ℝ) * V / q + (↑(m * I + U) : ℝ) by
    rw [h]
    push_cast
    field_simp
    ring, Int.floor_add_intCast, add_comm]

private theorem integer_grid_gap {L : ℕ} (hL : 0 < L) {x y : ℝ}
    (hx : ∃ k : ℤ, (L : ℝ) * x = k) (hy : ∃ k : ℤ, (L : ℝ) * y = k)
    (hne : x ≠ y) : 1 / (L : ℝ) ≤ |x - y| := by
  obtain ⟨a, ha⟩ := hx
  obtain ⟨b, hb⟩ := hy
  have hLp : (0 : ℝ) < L := by exact_mod_cast hL
  have hab : a - b ≠ 0 := by
    intro h
    have he : (a : ℝ) = b := by exact_mod_cast (sub_eq_zero.mp h)
    exact hne (mul_left_cancel₀ hLp.ne' (ha.trans (he.trans hb.symm)))
  have hi : (1 : ℤ) ≤ |a - b| := by
    rcases lt_or_gt_of_ne hab with h | h
    · rw [abs_of_neg h]; omega
    · rw [abs_of_pos h]; omega
  apply (div_le_iff₀ hLp).mpr
  rw [← abs_of_pos hLp, ← abs_mul, sub_mul, mul_comm x, mul_comm y, ha, hb]
  exact_mod_cast hi

/-- Two distinct rationals have spacing at least the inverse lcm of their denominators. -/
theorem rational_lcm_gap {Q D : ℕ} (hQ : 0 < Q) (hD : 0 < D) (a c : ℤ)
    (hne : (a : ℝ) / Q ≠ (c : ℝ) / D) :
    1 / (Q.lcm D : ℝ) ≤ |(a : ℝ) / Q - (c : ℝ) / D| := by
  apply integer_grid_gap (Nat.pos_of_ne_zero (Nat.lcm_ne_zero hQ.ne' hD.ne')) _ _ hne
  · obtain ⟨k, hk⟩ := Nat.dvd_lcm_left Q D
    refine ⟨(k : ℤ) * a, ?_⟩
    have hQ' : (Q : ℝ) ≠ 0 := by exact_mod_cast hQ.ne'
    rw [hk]; push_cast; field_simp
  · obtain ⟨k, hk⟩ := Nat.dvd_lcm_right Q D
    refine ⟨(k : ℤ) * c, ?_⟩
    have hD' : (D : ℝ) ≠ 0 := by exact_mod_cast hD.ne'
    rw [hk]; push_cast; field_simp

/-- At least one approximant differs from the test rational and supplies its
lcm spacing, less the approximation error. -/
theorem two_approximant_lcm_bound {Q₁ Q₂ D : ℕ} (h₁ : 0 < Q₁) (h₂ : 0 < Q₂)
    (hD : 0 < D) (a₁ a₂ c : ℤ) (x ε₁ ε₂ : ℝ)
    (hne : (a₁ : ℝ) / Q₁ ≠ (a₂ : ℝ) / Q₂)
    (he₁ : |x - (a₁ : ℝ) / Q₁| ≤ ε₁) (he₂ : |x - (a₂ : ℝ) / Q₂| ≤ ε₂) :
    min (1 / (Q₁.lcm D : ℝ) - ε₁) (1 / (Q₂.lcm D : ℝ) - ε₂) ≤ |x - (c : ℝ) / D| := by
  by_cases h : (a₁ : ℝ) / Q₁ = (c : ℝ) / D
  · refine (min_le_right _ _).trans ?_
    have hg := rational_lcm_gap h₂ hD a₂ c (fun he => hne (h.trans he.symm))
    have ht := abs_sub_le ((a₂ : ℝ) / Q₂) x ((c : ℝ) / D)
    rw [abs_sub_comm ((a₂ : ℝ) / Q₂) x] at ht
    linarith
  · refine (min_le_left _ _).trans ?_
    have hg := rational_lcm_gap h₁ hD a₁ c h
    have ht := abs_sub_le ((a₁ : ℝ) / Q₁) x ((c : ℝ) / D)
    rw [abs_sub_comm ((a₁ : ℝ) / Q₁) x] at ht
    linarith

/-- The two-approximant exclusion radius is positive exactly when both lcm tests pass. -/
theorem lcm_exclusion_threshold {Q₁ Q₂ D : ℕ} (h₁ : 0 < Q₁) (h₂ : 0 < Q₂)
    (hD : 0 < D) (ε₁ ε₂ : ℝ) :
    0 < min (1 / (Q₁.lcm D : ℝ) - ε₁) (1 / (Q₂.lcm D : ℝ) - ε₂) ↔
      (Q₁.lcm D : ℝ) * ε₁ < 1 ∧ (Q₂.lcm D : ℝ) * ε₂ < 1 := by
  have hL₁ : (0 : ℝ) < Q₁.lcm D := by
    exact_mod_cast Nat.pos_of_ne_zero (Nat.lcm_ne_zero h₁.ne' hD.ne')
  have hL₂ : (0 : ℝ) < Q₂.lcm D := by
    exact_mod_cast Nat.pos_of_ne_zero (Nat.lcm_ne_zero h₂.ne' hD.ne')
  rw [lt_min_iff, sub_pos, sub_pos, lt_div_iff₀ hL₁, lt_div_iff₀ hL₂,
    mul_comm ε₁, mul_comm ε₂]

end Masking

section HeadResidues

local instance : Fact (Nat.Prime 5) := ⟨by decide⟩

/-- After reducing the binary full-head numerator modulo 3, the surviving
contributions are the index 1 term and possibly the index 2 term. -/
private theorem binary_full_head_residue_unit (D : ZMod 3) (hD : D ≠ 0)
    (r : ℕ) (hr₀ : 1 ≤ r) (hr₁ : r < 3) :
    ∑ m ∈ Icc 1 r, (-1 : ZMod 3) ^ m * D / m ≠ 0 := by
  interval_cases r
  · simpa using neg_ne_zero.mpr hD
  · rw [show Icc 1 2 = {1, 2} by decide]
    revert D
    decide +kernel

/-- In the ternary calculation, dividing by the common Teichmüller unit
leaves the index 1 term and possibly the index 3 term modulo 5. -/
private theorem ternary_full_head_residue_unit (D : ZMod 5) (hD : D ≠ 0)
    (r : ℕ) (hr₀ : 1 ≤ r) (hr₁ : r < 5) :
    ∑ m ∈ (Icc 1 r).filter (fun m => m % 2 = 1),
      2 * (-1 : ZMod 5) ^ ((m - 1) / 2) * D / (m : ZMod 5) ≠ 0 := by
  interval_cases r
  all_goals
    have h : (Icc 1 1).filter (fun m : ℕ => m % 2 = 1) = {1} := by decide
    have h₂ : (Icc 1 2).filter (fun m : ℕ => m % 2 = 1) = {1} := by decide
    have h₃ : (Icc 1 3).filter (fun m : ℕ => m % 2 = 1) = {1, 3} := by decide
    have h₄ : (Icc 1 4).filter (fun m : ℕ => m % 2 = 1) = {1, 3} := by decide
    simp only [h, h₂, h₃, h₄]
    revert D
    decide +kernel

/-- The normalized integer head, with powers measured from the depth of
the index 1 term. The ternary sign is after removing the common unit. -/
def normalizedHead (p w D : ℕ) (S : Finset ℕ) (sign : ℕ → ℤ) : ℤ :=
  ∑ m ∈ S, sign m * (↑(D / m) : ℤ) * (p : ℤ) ^ (Nat.log p w - Nat.log p (w / m))

private theorem normalized_head_cast {p w D : ℕ} [Fact p.Prime]
    (S : Finset ℕ) (sign : ℕ → ℤ) (hD : ¬ p ∣ D) (hdiv : ∀ m ∈ S, m ∣ D)
    (hm₀ : ∀ m ∈ S, 0 < m) (hmw : ∀ m ∈ S, m ≤ w) :
    (normalizedHead p w D S sign : ZMod p) =
      ∑ m ∈ S.filter (fun m => m ≤ w / p ^ Nat.log p w),
        (sign m : ZMod p) * D / (m : ZMod p) := by
  have hp := (Fact.out (p := p.Prime)).one_lt
  rw [normalizedHead, Int.cast_sum, sum_filter]
  apply sum_congr rfl
  intro m hm
  have hd : (m : ZMod p) ≠ 0 := (ZMod.natCast_eq_zero_iff m p).not.mpr
    (fun h => hD (h.trans (hdiv m hm)))
  have hq : ((D / m : ℕ) : ZMod p) = (D : ZMod p) / m := by
    apply (eq_div_iff hd).mpr
    rw [← Nat.cast_mul, Nat.div_mul_cancel (hdiv m hm)]
  have hwm := Nat.div_pos (hmw m hm) (hm₀ m hm)
  have hlog : Nat.log p (w / m) ≤ Nat.log p w := Nat.log_mono_right (Nat.div_le_self ..)
  have hcut : Nat.log p w ≤ Nat.log p (w / m) ↔ m ≤ w / p ^ Nat.log p w := by
    rw [Nat.le_log_iff_pow_le hp hwm.ne', Nat.le_div_iff_mul_le (hm₀ m hm),
      Nat.le_div_iff_mul_le (pow_pos (Fact.out (p := p.Prime)).pos _), mul_comm]
  simp only [Int.cast_mul, Int.cast_pow, Int.cast_natCast]
  rw [hq, ZMod.natCast_self]
  by_cases h : m ≤ w / p ^ Nat.log p w
  · rw [ite_eq_left h, Nat.sub_eq_zero_of_le (hcut.mpr h), pow_zero, mul_one, mul_div_assoc]
  · have hn := hcut.not.mpr h
    rw [ite_eq_right h, zero_pow (by omega : Nat.log p w - Nat.log p (w / m) ≠ 0), mul_zero]

private theorem leading_digit_bounds {p w : ℕ} (hp : 1 < p) (hw : w ≠ 0) :
    1 ≤ w / p ^ Nat.log p w ∧ w / p ^ Nat.log p w < p := by
  have hpos : 0 < p ^ Nat.log p w := by positivity
  refine ⟨?_, ?_⟩
  · rw [Nat.le_div_iff_mul_le hpos, one_mul]
    exact Nat.pow_le_of_le_log hw le_rfl
  · rw [Nat.div_lt_iff_lt_mul hpos, ← pow_succ']
    exact Nat.lt_pow_succ_log_self hp w

private theorem head_unit_valuation {p : ℕ} {head : ℤ} (h : ¬ (p : ℤ) ∣ head) :
    ¬ (p : ℤ) ∣ head ∧ head ≠ 0 ∧ head.natAbs.factorization p = 0 :=
  ⟨h, fun he => h (he ▸ dvd_zero _),
    Nat.factorization_eq_zero_of_not_dvd (by simpa only [← Int.natCast_dvd] using h)⟩

/-- The normalized binary full head (K = 0, 1 ≤ S ≤ w) is a nonzero 3-adic unit
for any common multiple D of the retained indices coprime to 3. -/
theorem binary_full_head_zero_valuation {S w D : ℕ} (hS : 1 ≤ S) (hw : S ≤ w)
    (hD : ¬ 3 ∣ D) (hdiv : ∀ m ∈ (Icc 1 S).filter (fun m => ¬ 3 ∣ m), m ∣ D) :
    let head := normalizedHead 3 w D ((Icc 1 S).filter (fun m => ¬ 3 ∣ m)) (fun m => (-1) ^ m)
    ¬ (3 : ℤ) ∣ head ∧ head ≠ 0 ∧ head.natAbs.factorization 3 = 0 := by
  apply head_unit_valuation
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
  have hw₀ : w ≠ 0 := by omega
  rw [normalized_head_cast _ _ hD hdiv
    (fun m hm => (mem_Icc.mp (mem_filter.mp hm).1).1)
    (fun m hm => ((mem_Icc.mp (mem_filter.mp hm).1).2).trans hw)]
  obtain ⟨hr₀, hr₁⟩ := leading_digit_bounds (by decide : 1 < 3) hw₀
  let r := min S (w / 3 ^ Nat.log 3 w)
  have hset : ((Icc 1 S).filter (fun m => ¬ 3 ∣ m)).filter (fun m => m ≤ w / 3 ^ Nat.log 3 w) =
      Icc 1 r := by
    ext m
    simp only [mem_filter, mem_Icc, r, le_min_iff]
    omega
  rw [hset]
  push_cast
  exact binary_full_head_residue_unit _ ((ZMod.natCast_eq_zero_iff D 3).not.mpr hD)
    (r := r) (le_min hS hr₀) ((min_le_right _ _).trans_lt hr₁)

/-- The normalized ternary full head (K = 0, 1 ≤ S ≤ w) is a nonzero 5-adic unit
for any common multiple D of the retained indices coprime to 5. -/
theorem ternary_full_head_zero_valuation {S w D : ℕ} (hS : 1 ≤ S) (hw : S ≤ w)
    (hD : ¬ 5 ∣ D)
    (hdiv : ∀ m ∈ (Icc 1 S).filter (fun m => m % 2 = 1 ∧ ¬ 5 ∣ m), m ∣ D) :
    let head := normalizedHead 5 w D ((Icc 1 S).filter (fun m => m % 2 = 1 ∧ ¬ 5 ∣ m))
      (fun m => 2 * (-1) ^ ((m - 1) / 2))
    ¬ (5 : ℤ) ∣ head ∧ head ≠ 0 ∧ head.natAbs.factorization 5 = 0 := by
  apply head_unit_valuation
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
  have hw₀ : w ≠ 0 := by omega
  rw [normalized_head_cast _ _ hD hdiv
    (fun m hm => (mem_Icc.mp (mem_filter.mp hm).1).1)
    (fun m hm => ((mem_Icc.mp (mem_filter.mp hm).1).2).trans hw)]
  obtain ⟨hr₀, hr₁⟩ := leading_digit_bounds (by decide : 1 < 5) hw₀
  let r := min S (w / 5 ^ Nat.log 5 w)
  have hset : ((Icc 1 S).filter (fun m => m % 2 = 1 ∧ ¬ 5 ∣ m)).filter
        (fun m => m ≤ w / 5 ^ Nat.log 5 w) = (Icc 1 r).filter (fun m => m % 2 = 1) := by
    ext m
    simp only [mem_filter, mem_Icc, r, le_min_iff]
    omega
  rw [hset]
  push_cast
  exact ternary_full_head_residue_unit _ ((ZMod.natCast_eq_zero_iff D 5).not.mpr hD)
    (r := r) (le_min hS hr₀) ((min_le_right _ _).trans_lt hr₁)

/-- A complete geometric sum with a nontrivial p-th root of unity vanishes.
In the paper's kernel argument the primitive additive frequency supplies the
nontrivial ratio ζ. -/
theorem kernel_coset_sum_zero {K : Type*} [Field K] (p : ℕ) (a ζ : K)
    (hζ : ζ ^ p = 1) (hne : ζ ≠ 1) :
    ∑ w ∈ range p, a * ζ ^ w = 0 := by
  rw [← mul_sum]
  have h := geom_sum_mul ζ p
  rw [hζ, sub_self, mul_eq_zero] at h
  rw [h.resolve_right (sub_ne_zero.mpr hne), mul_zero]

end HeadResidues

section DyadicGroups

open JointArithmeticFrontiers

/-- The nine logarithm indices of the group with maximum index 91. -/
def group91 : Finset ℕ := {3, 6, 7, 9, 10, 52, 78, 90, 91}

/-- The logarithm indices of the group with maximum index 171. -/
def group171 : Finset ℕ := {3, 6, 9, 15, 17, 18, 38, 51, 114, 170, 171}

/-- The logarithm indices of the group with maximum index 715. -/
def group715 : Finset ℕ := {7, 11, 14, 17, 22, 26, 33, 39, 55, 71, 213, 284, 355, 426, 710, 714, 715}

/-- The sum over `group91` clears at bit 88, three bits below its maximal native depth.
The paper separately treats embedding this group in a positive dyadic partition. -/
theorem group91_denominator_drop :
    let total := ∑ n ∈ group91, dyadicLogTerm n
    let depth := group91.sup (fun n => n + n.factorization 2)
    total = (0xbb31931931931e1de1def : ℚ) / 2 ^ (88 : ℕ) ∧
      total.den = 2 ^ 88 ∧ group91.sup id = 91 ∧ depth = 91 ∧
      depth - Nat.log 2 total.den = 3 := by
  decide +kernel

/-- The sum over `group171` clears at bit 163, eight bits below its maximal native depth. -/
theorem group171_denominator_drop :
    let total := ∑ n ∈ group171, dyadicLogTerm n
    let depth := group171.sup (fun n => n + n.factorization 2)
    total = (0x5b1ddb8631b31f6bc598af23e986bc9d2ce508f7 : ℚ) / 2 ^ (163 : ℕ) ∧
      total.den = 2 ^ 163 ∧ group171.sup id = 171 ∧ depth = 171 ∧
      depth - Nat.log 2 total.den = 8 := by
  decide +kernel

/-- The sum over `group715` clears at bit 702, thirteen bits below its maximal native depth. -/
theorem group715_denominator_drop :
    let total := ∑ n ∈ group715, dyadicLogTerm n
    let depth := group715.sup (fun n => n + n.factorization 2)
    total =
      (0x13178a65ce51655c49e16d538cdbca35570978893026430ac8300a3c552df6d7a34fac0e7f336aeea5d08ba821b47fa9148a264b47a59577e7240e074385ab7be6b1b63f32341dc315a1dbff03ddf67e217c8e8522168d : ℚ) /
        2 ^ (702 : ℕ) ∧ total.den = 2 ^ 702 ∧ group715.sup id = 715 ∧ depth = 715 ∧
      depth - Nat.log 2 total.den = 13 := by
  decide +kernel

/-- A rational lies on some binary grid exactly when it is dyadic. -/
def IsDyadic (x : ℚ) : Prop := ∃ k : ℕ, ∃ a : ℤ, x = (a : ℚ) / 2 ^ k

private theorem dyadic_fraction_iff {d : ℕ} (hd : d ≠ 0) (hc : d.Coprime 2) (N k : ℕ) :
    IsDyadic ((N : ℚ) / ((d : ℚ) * 2 ^ k)) ↔ d ∣ N := by
  have hd' : (d : ℚ) ≠ 0 := by exact_mod_cast hd
  constructor
  · rintro ⟨e, a, he⟩
    have hi : (N : ℤ) * 2 ^ e = a * ((d : ℤ) * 2 ^ k) := by
      exact_mod_cast (div_eq_div_iff (by positivity : (d : ℚ) * 2 ^ k ≠ 0)
        (by positivity : (2 : ℚ) ^ e ≠ 0)).mp he
    have hn := congrArg Int.natAbs hi
    simp only [Int.natAbs_mul, Int.natAbs_pow, Int.natAbs_natCast,
      show (2 : ℤ).natAbs = 2 by rfl] at hn
    apply (hc.pow_right e).dvd_of_dvd_mul_right
    exact ⟨a.natAbs * 2 ^ k, by rw [hn]; ring⟩
  · rintro ⟨a, rfl⟩
    refine ⟨k, a, ?_⟩
    push_cast
    field_simp

private theorem two_grid_terms_criterion {d₁ d₂ k₁ k₂ : ℕ} (hd₁ : d₁ ≠ 0) (hd₂ : d₂ ≠ 0)
    (hc₁ : d₁.Coprime 2) (hc₂ : d₂.Coprime 2) (hk : k₁ ≤ k₂) :
    IsDyadic (1 / ((d₁ : ℚ) * 2 ^ k₁) + 1 / ((d₂ : ℚ) * 2 ^ k₂)) ↔
      d₁ = d₂ ∧ d₁ ∣ 2 ^ (k₂ - k₁) + 1 := by
  have h₁ : (d₁ : ℚ) ≠ 0 := by exact_mod_cast hd₁
  have h₂ : (d₂ : ℚ) ≠ 0 := by exact_mod_cast hd₂
  have hp : (2 : ℚ) ^ k₂ = 2 ^ k₁ * 2 ^ (k₂ - k₁) := by
    rw [← pow_add, Nat.add_sub_of_le hk]
  have hsum : 1 / ((d₁ : ℚ) * 2 ^ k₁) + 1 / ((d₂ : ℚ) * 2 ^ k₂) =
      (↑(d₂ * 2 ^ (k₂ - k₁) + d₁) : ℚ) / (↑(d₁ * d₂) * 2 ^ k₂) := by
    push_cast
    rw [hp]
    field_simp
  have hsame (he : d₁ = d₂) :
      1 / ((d₁ : ℚ) * 2 ^ k₁) + 1 / ((d₂ : ℚ) * 2 ^ k₂) =
        (↑(2 ^ (k₂ - k₁) + 1 : ℕ) : ℚ) / ((d₁ : ℚ) * 2 ^ k₂) := by
    rw [← he, hp]
    push_cast
    field_simp
  constructor
  · intro hs
    rw [hsum, dyadic_fraction_iff (mul_ne_zero hd₁ hd₂) (hc₁.mul_left hc₂)] at hs
    have hl := (dvd_mul_right d₁ d₂).trans hs
    have hr := (dvd_mul_left d₂ d₁).trans hs
    have hd : d₁ ∣ d₂ := (hc₁.pow_right _).dvd_of_dvd_mul_right
      ((Nat.dvd_add_iff_left (dvd_refl d₁)).mpr hl)
    have he : d₂ ∣ d₁ := (Nat.dvd_add_iff_right (dvd_mul_right d₂ _)).mpr hr
    have hde := Nat.dvd_antisymm hd he
    refine ⟨hde, ?_⟩
    rw [← dyadic_fraction_iff hd₁ hc₁ _ k₂, ← hsame hde, hsum]
    exact (dyadic_fraction_iff (mul_ne_zero hd₁ hd₂) (hc₁.mul_left hc₂) _ _).mpr hs
  · rintro ⟨he, hd⟩
    rw [hsame he]
    exact (dyadic_fraction_iff hd₁ hc₁ _ _).mpr hd

/-- Two dyadic atoms can cancel their odd denominators only if their odd
parts agree and divide one plus the power of two of their depth gap. -/
theorem two_term_dyadic_criterion {a b : ℕ} (ha : a ≠ 0) (hb : b ≠ 0) :
    IsDyadic (dyadicLogTerm a + dyadicLogTerm b) ↔
      ordCompl[2] a = ordCompl[2] b ∧
      ordCompl[2] a ∣ 2 ^ (max (a + a.factorization 2) (b + b.factorization 2) -
        min (a + a.factorization 2) (b + b.factorization 2)) + 1 := by
  have hn (n : ℕ) : dyadicLogTerm n =
      1 / ((ordCompl[2] n : ℕ) * (2 : ℚ) ^ (n + n.factorization 2)) := by
    have he : n = 2 ^ n.factorization 2 * ordCompl[2] n :=
      (Nat.ordProj_mul_ordCompl_eq_self n 2).symm
    unfold dyadicLogTerm
    rw [inv_eq_one_div, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat, pow_add]
    congr 1
    nth_rw 1 [he]
    push_cast
    ring
  rw [hn a, hn b]
  have hda := (Nat.ordCompl_pos 2 ha).ne'
  have hdb := (Nat.ordCompl_pos 2 hb).ne'
  have hca := (Nat.coprime_ordCompl Nat.prime_two ha).symm
  have hcb := (Nat.coprime_ordCompl Nat.prime_two hb).symm
  rcases le_total (a + a.factorization 2) (b + b.factorization 2) with h | h
  · rw [max_eq_right h, min_eq_left h]
    exact two_grid_terms_criterion hda hdb hca hcb h
  · rw [max_eq_left h, min_eq_right h, add_comm]
    refine (two_grid_terms_criterion hdb hda hcb hca h).trans ?_
    constructor <;> rintro ⟨he, hd⟩ <;> exact ⟨he.symm, by simpa [he] using hd⟩

/-- Odd part 15 fails the divisibility test for a two-term dyadic group. -/
theorem fifteen_not_dvd_two_pow_add_one (E : ℕ) : ¬ 15 ∣ 2 ^ E + 1 := by
  intro h
  have hval : (2 : ZMod 15) ^ E + 1 = 0 := by
    simpa only [Nat.cast_add, Nat.cast_pow, Nat.cast_ofNat, Nat.cast_one] using
      (ZMod.natCast_eq_zero_iff (2 ^ E + 1) 15).mpr h
  rw [← Nat.mod_add_div E 4, pow_add, pow_mul, show (2 : ZMod 15) ^ 4 = 1 by decide,
    one_pow, mul_one] at hval
  have ht : ∀ i : Fin 4, (2 : ZMod 15) ^ i.val + 1 ≠ 0 := by decide +kernel
  exact ht ⟨E % 4, Nat.mod_lt _ (by decide)⟩ hval

/-- A prime congruent to seven modulo eight obstructs the two-term dyadic criterion. -/
theorem seven_mod_eight_prime_not_dvd_two_pow_add_one {p : ℕ} [Fact p.Prime]
    (hp : p % 8 = 7) (E : ℕ) : ¬ p ∣ 2 ^ E + 1 := by
  have hp₂ : p ≠ 2 := by omega
  have h₂ : (2 : ZMod p) ≠ 0 := by
    simpa only [Nat.cast_ofNat] using (ZMod.natCast_eq_zero_iff 2 p).not.mpr
      (fun hd => hp₂ (((Nat.dvd_prime Nat.prime_two).mp hd).resolve_left
        (Fact.out (p := p.Prime)).ne_one))
  have hcast : ((2 : ℤ) : ZMod p) = 2 := by norm_cast
  have hsq := (ZMod.exists_sq_eq_two_iff hp₂).mpr (Or.inr hp)
  have hleg : legendreSym p 2 = 1 := (legendreSym.eq_one_iff p (a := 2) (by rwa [hcast])).mpr
    (by rwa [hcast])
  have hpow := legendreSym.eq_pow (p := p) 2
  rw [hleg] at hpow
  push_cast at hpow
  intro hd
  have he : (2 : ZMod p) ^ E = -1 := by
    apply eq_neg_of_add_eq_zero_left
    simpa using (ZMod.natCast_eq_zero_iff (2 ^ E + 1) p).mpr hd
  have ho : Odd (p / 2) := Nat.odd_iff.mpr (by omega)
  have hh : (-1 : ZMod p) ^ (p / 2) = 1 := by
    rw [← he, ← pow_mul, mul_comm E, pow_mul, ← hpow, one_pow]
  exact h₂ (by simpa [one_add_one_eq_two] using
    eq_neg_iff_add_eq_zero.mp (hh.symm.trans ho.neg_one_pow))

/-- The numerator power in a polylog atom with order at most two absorbs
every p-factor of the index denominator at a prime dividing the base numerator. -/
theorem twice_factorization_le {n p : ℕ} (hn : n ≠ 0) (hp : p.Prime) :
    2 * n.factorization p ≤ n := by
  have hpow (k : ℕ) : 2 * k ≤ 2 ^ k := by
    induction k with
    | zero => decide
    | succ k ih =>
      cases k with
      | zero => decide
      | succ k =>
        rw [pow_succ]
        omega
  exact (hpow _).trans ((Nat.pow_le_pow_left hp.two_le _).trans
    (Nat.le_of_dvd (Nat.pos_of_ne_zero hn) (Nat.ordProj_dvd n p)))

/-- For polylogarithm order at most two, a prime dividing the numerator cannot
contribute a pole through the index denominator. -/
theorem low_order_polylog_no_pole {n p s u : ℕ} (hn : n ≠ 0) (hp : p.Prime)
    (hs : s ≤ 2) (hu : p ∣ u) :
    p ^ (s * n.factorization p) ∣ u ^ n := by
  exact (pow_dvd_pow _ ((Nat.mul_le_mul_right _ hs).trans (twice_factorization_le hn hp))).trans
    (pow_dvd_pow_of_dvd hu n)

/-- If an order lifts through a step of prime size, a nontrivial power at
the old order forces the new order to be exactly p times the old one. -/
theorem unit_order_prime_lift {G H : Type*} [Group G] [Group H] [Finite G] [Finite H]
    (f : G →* H) (g : G) {p : ℕ} (hp : p.Prime)
    (hkill : (g ^ orderOf (f g)) ^ p = 1) (hne : g ^ orderOf (f g) ≠ 1) :
    orderOf g = p * orderOf (f g) := by
  let t := orderOf (f g)
  have ht : 0 < t := orderOf_pos _
  have hdiv : t ∣ orderOf g := orderOf_dvd_of_pow_eq_one (by
    rw [← map_pow, pow_orderOf_eq_one, map_one])
  have he : orderOf (g ^ t) = p :=
    ((Nat.dvd_prime hp).mp (orderOf_dvd_of_pow_eq_one hkill)).resolve_left
      (fun h => hne (orderOf_eq_one_iff.mp h))
  rw [orderOf_pow, Nat.gcd_eq_right hdiv] at he
  obtain ⟨s, hs⟩ := hdiv
  rw [hs, Nat.mul_div_cancel_left _ ht] at he
  rw [hs, he, mul_comm]

/-- A base of full unit order generates every unit at the given nonzero modulus.
The paper's prime-power construction combines this step with `unit_order_prime_lift`
to establish the full-order hypothesis at each modulus. -/
theorem unit_bank_generation {q : ℕ} [NeZero q] (g : (ZMod q)ˣ)
    (h : orderOf g = Nat.card ((ZMod q)ˣ)) :
    ∀ u : (ZMod q)ˣ, ∃ i : ℤ, g ^ i = u := by
  have htop : Subgroup.zpowers g = ⊤ := by
    exact (Subgroup.zpowers g).eq_top_of_card_eq ((Nat.card_zpowers g).trans h)
  intro u
  have hm : u ∈ Subgroup.zpowers g := by simp [htop]
  exact hm

end DyadicGroups

section Stern

/-- The pair of consecutive Stern values at the given binary index. -/
def sternPair (n : ℕ) : ℕ × ℕ :=
  if _hn : n = 0 then (0, 1)
  else
    let (a, b) := sternPair (n / 2)
    if n % 2 = 0 then (a, a + b) else (a + b, b)
termination_by n
decreasing_by omega

/-- Stern's diatomic sequence, evaluated by the two binary shears. -/
def stern (n : ℕ) : ℕ := (sternPair n).1

/-- The sum of the Stern terms with indices strictly below n. -/
def sternSum (n : ℕ) : ℕ := ∑ j ∈ range n, stern j

private theorem stern_zero : stern 0 = 0 := by
  rw [stern, sternPair.eq_def]
  rfl

private theorem stern_one : stern 1 = 1 := by
  rw [stern, sternPair.eq_def]
  change (sternPair 0).1 + (sternPair 0).2 = 1
  rw [sternPair.eq_def]
  rfl

private theorem sternPair_even (n : ℕ) :
    sternPair (2 * n) = ((sternPair n).1, (sternPair n).1 + (sternPair n).2) := by
  by_cases hn : n = 0
  · subst n
    simp [sternPair.eq_def]
  · rw [sternPair.eq_def]
    simp [show 2 * n ≠ 0 by omega, show (2 * n) / 2 = n by omega]

private theorem sternPair_odd (n : ℕ) :
    sternPair (2 * n + 1) = ((sternPair n).1 + (sternPair n).2, (sternPair n).2) := by
  rw [sternPair.eq_def]
  simp [show (2 * n + 1) / 2 = n by omega]

private theorem sternPair_snd (n : ℕ) : (sternPair n).2 = stern (n + 1) := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases he : n % 2 = 0
    · obtain ⟨k, rfl⟩ : ∃ k, n = 2 * k := ⟨n / 2, by omega⟩
      simp [stern, sternPair_even, sternPair_odd]
    · obtain ⟨k, rfl⟩ : ∃ k, n = 2 * k + 1 := ⟨n / 2, by omega⟩
      have h := ih k (by omega)
      rw [sternPair_odd, show 2 * k + 1 + 1 = 2 * (k + 1) by omega]
      simpa [stern, sternPair_even] using h

/-- The even-index recurrence for Stern's diatomic sequence. -/
theorem stern_even (n : ℕ) : stern (2 * n) = stern n := by
  simp [stern, sternPair_even]

/-- The odd-index recurrence adds the two neighboring Stern terms. -/
theorem stern_odd (n : ℕ) : stern (2 * n + 1) = stern n + stern (n + 1) := by
  change (sternPair (2 * n + 1)).1 = _
  rw [sternPair_odd, sternPair_snd]
  rfl

/-- The even-index prefix sum satisfies the Stern height recurrence. -/
theorem stern_sum_even (n : ℕ) : sternSum (2 * n) = 3 * sternSum n + stern n := by
  induction n with
  | zero => simp [sternSum, stern_zero]
  | succ n ih =>
    simp only [sternSum] at ih ⊢
    rw [show 2 * (n + 1) = (2 * n + 1) + 1 by omega, sum_range_succ,
      sum_range_succ (n := 2 * n), sum_range_succ (n := n), ih, stern_even, stern_odd]
    omega

/-- The odd-index prefix sum adds one more Stern term to the even-index sum. -/
theorem stern_sum_odd (n : ℕ) : sternSum (2 * n + 1) = 3 * sternSum n + 2 * stern n := by
  rw [sternSum, sum_range_succ, ← sternSum, stern_sum_even, stern_even]
  omega

private def sternHeight4 (a b : ZMod 4) : ZMod 4 :=
  (![![0, 0, 0, 2], ![1, 0, 1, 0], ![0, 2, 0, 0], ![1, 2, 1, 2]] :
    Fin 4 → Fin 4 → ZMod 4) a b

private def sternState4 (a b h : ZMod 4) : Prop :=
  (a = 1 ∨ a = 3 ∨ b = 1 ∨ b = 3) ∧ h = sternHeight4 a b

private instance (a b h : ZMod 4) : Decidable (sternState4 a b h) :=
  inferInstanceAs (Decidable ((_ ∨ _ ∨ _ ∨ _) ∧ _))

private theorem stern_state_four (n : ℕ) :
    sternState4 (stern n) (stern (n + 1)) (sternSum n) := by
  have left : ∀ a b h : ZMod 4, sternState4 a b h →
      sternState4 a (a + b) (3 * h + a) := by decide +kernel
  have right : ∀ a b h : ZMod 4, sternState4 a b h →
      sternState4 (a + b) b (3 * h + 2 * a) := by decide +kernel
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases hn : n = 0
    · subst n
      simpa [sternSum, stern_zero, stern_one] using (show sternState4 0 1 0 by decide)
    have hk : n / 2 < n := by omega
    have hi := ih (n / 2) hk
    generalize hk' : n / 2 = k at hi
    by_cases he : n % 2 = 0
    · have hnk : n = 2 * k := by omega
      rw [hnk, stern_even, stern_odd, stern_sum_even]
      push_cast
      exact left _ _ _ hi
    · have hnk : n = 2 * k + 1 := by omega
      rw [hnk, stern_odd, show 2 * k + 1 + 1 = 2 * (k + 1) by omega, stern_even, stern_sum_odd]
      push_cast
      exact right _ _ _ hi

/-- The fourth residue is never attained by the Stern partial sums. -/
theorem stern_sum_mod_four_ne_three (n : ℕ) : sternSum n % 4 ≠ 3 := by
  have h : ∀ a b h : ZMod 4, sternState4 a b h → h ≠ 3 := by decide +kernel
  have hn := h _ _ _ (stern_state_four n)
  intro he
  apply hn
  rw [← ZMod.natCast_mod, he]
  rfl

/-- The next Stern term determines the parity of the current prefix sum. -/
theorem stern_sum_mod_two (n : ℕ) : sternSum n % 2 = (stern (n + 1) + 1) % 2 := by
  have h : ∀ a b h : ZMod 4, sternState4 a b h → h.val % 2 = (b.val + 1) % 2 := by
    decide +kernel
  have he := h _ _ _ (stern_state_four n)
  simp only [ZMod.val_natCast] at he
  omega

/-- Reducing the two prefix-sum recurrences modulo three leaves only the current Stern term. -/
theorem stern_sum_mod_three (n : ℕ) :
    sternSum (2 * n) % 3 = stern n % 3 ∧
      sternSum (2 * n + 1) % 3 = (2 * stern n) % 3 := by
  rw [stern_sum_even, stern_sum_odd]
  omega

end Stern

section Reciprocity

/-- A prime-modulus primitive root is a quadratic nonresidue. -/
private theorem primitive_root_jacobi_ne_one {b d : ℕ} [Fact d.Prime] (hd : d ≠ 2)
    (hgen : orderOf (b : ZMod d) = d - 1) : jacobiSym b d ≠ 1 := by
  intro hj
  have hp := (Fact.out (p := d.Prime)).two_le
  have h := legendreSym.eq_pow (p := d) (b : ℤ)
  rw [jacobiSym.legendreSym.to_jacobiSym, hj] at h
  push_cast at h
  have hh := orderOf_dvd_of_pow_eq_one h.symm
  rw [hgen] at hh
  have hle := Nat.le_of_dvd (show 0 < d / 2 by omega) hh
  omega

private theorem jacobi_of_dvd_sub_one {m d : ℕ} (hd : 1 ≤ d) (h : m ∣ d - 1) :
    jacobiSym d m = 1 := by
  obtain ⟨t, ht⟩ := h
  have he : (d : ℤ) = 1 + (m : ℤ) * t := by
    exact_mod_cast (show d = 1 + m * t by omega)
  exact (jacobiSym.mod_left' (by rw [he]; simp)).trans (jacobiSym.one_left m)

private theorem jacobi_two_of_one_mod_eight {d : ℕ} [Fact d.Prime]
    (hd : d % 8 = 1) : jacobiSym 2 d = 1 := by
  have h₂ : (2 : ZMod d) ≠ 0 := by
    have hn : ¬ d ∣ 2 := by
      intro h
      rcases (Nat.dvd_prime Nat.prime_two).mp h with h | h
      · exact (Fact.out (p := d.Prime)).ne_one h
      · omega
    simpa only [Nat.cast_ofNat] using (ZMod.natCast_eq_zero_iff 2 d).not.mpr hn
  have hcast : ((2 : ℤ) : ZMod d) = 2 := by norm_cast
  rw [← jacobiSym.legendreSym.to_jacobiSym]
  exact (legendreSym.eq_one_iff d (a := 2) (by rwa [hcast])).mpr
    (hcast ▸ (ZMod.exists_sq_eq_two_iff (by omega)).mpr (Or.inl hd))

private theorem jacobi_odd_part_of_dvd_sub_one {m d : ℕ} [Fact d.Prime] (hm : Odd m)
    (hd : d % 4 = 1) (h : m ∣ d - 1) : jacobiSym m d = 1 := by
  rw [jacobiSym.quadratic_reciprocity_one_mod_four' hm hd]
  exact jacobi_of_dvd_sub_one (Fact.out (p := d.Prime)).one_lt.le h

/-- In an odd base the required prime denominator and the base are both
three modulo four. -/
theorem primitive_root_odd_base_mod_four {b d k : ℕ} [Fact d.Prime] (hd : d ≠ 2)
    (hb : Odd b) (hk : 0 < k) (hgen : orderOf (b : ZMod d) = d - 1)
    (hdiv : b ^ k ∣ d - 1) : b % 4 = 3 ∧ d % 4 = 3 := by
  have dp := Fact.out (p := d.Prime)
  have hdo := dp.eq_two_or_odd'.resolve_left hd
  have hr := jacobiSym.quadratic_reciprocity_if (Nat.odd_iff.mp hb) (Nat.odd_iff.mp hdo)
  rw [jacobi_of_dvd_sub_one dp.one_lt.le ((dvd_pow_self b hk.ne').trans hdiv)] at hr
  by_contra hn
  rw [ite_eq_right hn] at hr
  exact primitive_root_jacobi_ne_one hd hgen hr.symm

/-- A base divisible by four is excluded at every positive order. -/
theorem primitive_root_four_not_dvd_base {b d k : ℕ} [Fact d.Prime] (hd : d ≠ 2)
    (hb : 2 ≤ b) (hk : 0 < k) (hgen : orderOf (b : ZMod d) = d - 1)
    (hdiv : b ^ k ∣ d - 1) : ¬ 4 ∣ b := by
  intro hfour
  let a := b.factorization 2
  let m := ordCompl[2] b
  have hdvd := (dvd_pow_self b hk.ne').trans hdiv
  have he : 2 ^ a * m = b := Nat.ordProj_mul_ordCompl_eq_self _ _
  have ha : 2 ≤ a := (Nat.prime_two.pow_dvd_iff_le_factorization (by omega)).mp hfour
  have hmod : d % 4 = 1 := by
    have := Nat.dvd_iff_mod_eq_zero.mp (hfour.trans hdvd)
    have := (Fact.out (p := d.Prime)).two_le
    omega
  have hm : Odd m := Nat.odd_iff.mpr (by
    have := Nat.not_dvd_ordCompl Nat.prime_two (show b ≠ 0 by omega)
    change ¬ 2 ∣ m at this
    omega)
  have hj := jacobi_odd_part_of_dvd_sub_one hm hmod ((he ▸ dvd_mul_left m (2 ^ a)).trans hdvd)
  apply primitive_root_jacobi_ne_one hd hgen
  rw [← he]
  push_cast
  rw [jacobiSym.mul_left, jacobiSym.pow_left, hj, mul_one]
  by_cases hae : Even a
  · obtain ⟨t, ht⟩ := hae
    rw [show a = 2 * t by omega, pow_mul]
    have h₂ : ((2 : ℤ) : ZMod d) ≠ 0 := by
      have hn : ¬ d ∣ 2 := fun h =>
        hd (((Nat.dvd_prime Nat.prime_two).mp h).resolve_left (Fact.out (p := d.Prime)).ne_one)
      simpa only [Int.cast_ofNat, Nat.cast_ofNat] using (ZMod.natCast_eq_zero_iff 2 d).not.mpr hn
    rw [← jacobiSym.legendreSym.to_jacobiSym, legendreSym.sq_one d h₂, one_pow]
  · have ha₃ : 3 ≤ a := by
      rw [Nat.even_iff] at hae
      omega
    have h8 : 8 ∣ b := he ▸ ((pow_dvd_pow 2 ha₃).trans (dvd_mul_right (2 ^ a) m))
    have hmod8 : d % 8 = 1 := by
      have := Nat.dvd_iff_mod_eq_zero.mp (h8.trans hdvd)
      have := (Fact.out (p := d.Prime)).two_le
      omega
    rw [jacobi_two_of_one_mod_eight hmod8, one_pow]

/-- An even base has order at most two in the prime primitive-root setting. -/
theorem primitive_root_even_base_order_le_two {b d k : ℕ} [Fact d.Prime] (hd : d ≠ 2)
    (hb : 2 ≤ b) (hbe : Even b) (hgen : orderOf (b : ZMod d) = d - 1)
    (hdiv : b ^ k ∣ d - 1) : k ≤ 2 := by
  by_contra hk
  have hₖ : 3 ≤ k := by omega
  have h₈ : 8 ∣ d - 1 := ((pow_dvd_pow_of_dvd (even_iff_two_dvd.mp hbe) 3).trans
    (pow_dvd_pow _ hₖ)).trans hdiv
  have hmod₈ : d % 8 = 1 := by
    have := Nat.dvd_iff_mod_eq_zero.mp h₈
    have := (Fact.out (p := d.Prime)).two_le
    omega
  let a := b.factorization 2
  let m := ordCompl[2] b
  have he : 2 ^ a * m = b := Nat.ordProj_mul_ordCompl_eq_self _ _
  have hm : Odd m := Nat.odd_iff.mpr (by
    have := Nat.not_dvd_ordCompl Nat.prime_two (show b ≠ 0 by omega)
    change ¬ 2 ∣ m at this
    omega)
  have hdvd := (dvd_pow_self b (show k ≠ 0 by omega)).trans hdiv
  have hj := jacobi_odd_part_of_dvd_sub_one hm (by omega)
    ((he ▸ dvd_mul_left m (2 ^ a)).trans hdvd)
  apply primitive_root_jacobi_ne_one hd hgen
  rw [← he]
  push_cast
  rw [jacobiSym.mul_left, jacobiSym.pow_left, jacobi_two_of_one_mod_eight hmod₈, hj,
    one_pow, one_mul]

end Reciprocity

section Automata

/-- Two-bit uniformity of a finite clock table requires a multiple of four
sites in the table, independent of the endpoint convention used to label it. -/
private theorem uniform_four_bins_dvd {α : Type*} [Fintype α] (word : α → Fin 4)
    (h : ∃ c : ℕ, ∀ i, (univ.filter fun j => word j = i).card = c) :
    4 ∣ Fintype.card α := by
  classical
  obtain ⟨c, hc⟩ := h
  have hsum : ∑ i : Fin 4, (univ.filter fun j => word j = i).card = Fintype.card α := by
    simpa using (Finset.sum_card_fiberwise_eq_card_filter (univ : Finset α) univ word)
  exact ⟨c, by simpa [hc] using hsum.symm⟩

/-- Signed Jacobi square increments at denominator seven, including the
numerator multiplier and arbitrary dilation. -/
def thetaSevenIncrement (a : ZMod 7) (h n : ℕ) : ZMod 7 :=
  a * 2 * (-1) ^ n * ((2 : ZMod 7) ^ (h * n ^ 2))⁻¹

/-- The signed square increments repeat every six rows at denominator seven. -/
theorem theta_seven_forcing_period (a : ZMod 7) (h : ℕ) :
    Function.Periodic (thetaSevenIncrement a h) 6 := by
  intro n
  have he : h * (n + 6) ^ 2 = h * n ^ 2 + 3 * (h * (4 * n + 12)) := by ring
  rw [thetaSevenIncrement, thetaSevenIncrement, he, pow_add, pow_add, pow_mul _ 3,
    show (2 : ZMod 7) ^ 3 = 1 by decide, one_pow, mul_one,
    show (-1 : ZMod 7) ^ 6 = 1 by decide, mul_one]

/-- Seven copies of a forcing block close the head clock for every numerator
and every dilation. -/
theorem theta_seven_head_cycle (a : ZMod 7) (h n : ℕ) :
    ∑ j ∈ range (n + 42), thetaSevenIncrement a h j =
      ∑ j ∈ range n, thetaSevenIncrement a h j := by
  rw [sum_range_add]
  have hs (k : ℕ) : ∑ j ∈ range (k * 6), thetaSevenIncrement a h (n + j) =
      (k : ZMod 7) * ∑ j ∈ range 6, thetaSevenIncrement a h (n + j) := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Nat.succ_mul, sum_range_add, ih, Nat.cast_succ, add_mul, one_mul]
      congr 1
      apply sum_congr rfl
      intro j _
      rw [show n + (k * 6 + j) = n + j + k * 6 by omega]
      exact (theta_seven_forcing_period a h).nat_mul k (n + j)
  have he := hs 7
  simp only [show (↑(7 : ℕ) : ZMod 7) = 0 by decide, zero_mul] at he
  rw [he, add_zero]

/-- The denominator-seven Jacobi head starts at −a before row zero. It closes
after 42 rows and three doubling phases. Its 126 sites cannot have equal counts
for the four pair labels, even when the label uses the sign of the next term
to distinguish the two sides of zero. The paper supplies the transfer from
this equally weighted clock table to limiting digit frequencies. -/
theorem theta_seven_order_two_exclusion (a : ZMod 7) (h : ℕ)
    (label : ZMod 7 → Bool → Fin 4) :
    let site := fun (n t : ℕ) => (2 : ZMod 7) ^ t *
      (-a + ∑ j ∈ range (n + 1), thetaSevenIncrement a h j)
    (∀ n t, site (n + 42) (t + 3) = site n t) ∧
      ¬ ∃ c : ℕ, ∀ i, (univ.filter fun j : Fin 42 × Fin 3 =>
        label (site j.1 j.2) (j.1.val % 2 == 0) = i).card = c := by
  dsimp only
  constructor
  · intro n t
    rw [show n + 42 + 1 = n + 1 + 42 by omega, theta_seven_head_cycle, pow_add,
      show (2 : ZMod 7) ^ 3 = 1 by decide, mul_one]
  · intro hcounts
    have hfour := uniform_four_bins_dvd _ hcounts
    norm_num at hfour

end Automata

section Carry

/-- Clipped dyadic load of a mark of size one, as a function of its distance
to the right of the cut. -/
def markOneLoad (h : ℤ) : ℚ :=
  if h > 0 then (2 : ℚ) ^ (-h) else 0

/-- Two displaced mark-one loads retain the inverse power at the larger
distance when both marks are to the right of the cut. -/
theorem mark_one_clamp_exact (q q' j : ℤ) :
    min (markOneLoad (q - j)) (markOneLoad (q' - j)) =
      if j < min q q' then (2 : ℚ) ^ (j - max q q') else 0 := by
  rcases le_total q q' with h | h
  · rw [min_eq_left h, max_eq_right h]
    unfold markOneLoad
    split_ifs <;> try omega
    · rw [min_eq_right (zpow_le_zpow_right₀ (by norm_num) (by omega)),
        show -(q' - j) = j - q' by omega]
    · rw [min_eq_left (by positivity)]
    · simp
  · rw [min_eq_right h, max_eq_left h]
    unfold markOneLoad
    split_ifs <;> try omega
    · rw [min_eq_left (zpow_le_zpow_right₀ (by norm_num) (by omega)),
        show -(q - j) = j - q by omega]
    · rw [min_eq_right (by positivity)]
    · simp

/-- Clamping keeps the mark-one load in the dyadic-coin alphabet. -/
theorem mark_one_clamp_dyadic (q q' j : ℤ) :
    min (markOneLoad (q - j)) (markOneLoad (q' - j)) = 0 ∨
      ∃ r : ℕ, 1 ≤ r ∧ min (markOneLoad (q - j)) (markOneLoad (q' - j)) = (2 : ℚ) ^ (-(r : ℤ)) := by
  rw [mark_one_clamp_exact]
  split_ifs with h
  · right
    refine ⟨(max q q' - j).toNat, by omega, ?_⟩
    congr 1
    omega
  · exact Or.inl rfl

/-- In octal recoding the positive bit price is 2^i and the negative bit price
is its complement modulo 7. -/
def octalPrice (negative : Bool) : Fin 3 → ℕ :=
  fun i => if negative then 7 - 2 ^ i.val else 2 ^ i.val

/-- In quaternary recoding the positive bit price is 2^i and the negative bit price
is its complement modulo 3. -/
def quaternaryPrice (negative : Bool) : Fin 2 → ℕ :=
  fun i => if negative then 3 - 2 ^ i.val else 2 ^ i.val

/-- Replacing two equal-sign octal bit units by the next cyclic phase costs no more. -/
theorem octal_cyclic_carry :
    ∀ (negative : Bool) (i : Fin 3), octalPrice negative (i + 1) ≤ 2 * octalPrice negative i := by
  decide +kernel

/-- Replacing two equal-sign quaternary bit units by the next cyclic phase costs no more. -/
theorem quaternary_cyclic_carry :
    ∀ (negative : Bool) (i : Fin 2),
      quaternaryPrice negative (i + 1) ≤ 2 * quaternaryPrice negative i := by
  decide +kernel

/-- A strict saving at fixed signed residue requires a radix of at least two
and saves at least one modulus. -/
theorem carry_saving_ge_modulus {B old new : ℕ}
    (h : old ≡ new [MOD B - 1]) (hlt : new < old) : 2 ≤ B ∧ B - 1 ≤ old - new := by
  have hd : B - 1 ∣ old - new := Nat.modEq_iff_dvd' hlt.le |>.mp h.symm
  refine ⟨?_, Nat.le_of_dvd (Nat.sub_pos_of_lt hlt) hd⟩
  by_contra! hB
  rw [show B - 1 = 0 by omega, zero_dvd_iff] at hd
  omega

/-- Each source contributes the change of its two endpoint indicators to
the difference between actual and nominal block counts. -/
theorem block_count_boundary_flux {ι : Type*} (S : Finset ι) (u v : ι → ℤ) (a b : ℤ)
    (hab : a ≤ b) :
    (∑ i ∈ S, if a < v i ∧ v i ≤ b then (1 : ℤ) else 0) -
      (∑ i ∈ S, if a < u i ∧ u i ≤ b then (1 : ℤ) else 0) =
      (∑ i ∈ S, ((if v i ≤ b then (1 : ℤ) else 0) - if u i ≤ b then 1 else 0)) -
      (∑ i ∈ S, ((if v i ≤ a then (1 : ℤ) else 0) - if u i ≤ a then 1 else 0)) := by
  simp only [← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  split_ifs <;> omega

/-- The p-th moment of a difference is bounded by the individual moments with
factor 2^(p − 1). -/
theorem block_flux_power_bound {ι : Type*} (S : Finset ι) (F G : ι → ℝ) (p : ℕ) :
    ∑ i ∈ S, |F i - G i| ^ p ≤
      2 ^ (p - 1) * (∑ i ∈ S, (|F i| ^ p + |G i| ^ p)) := by
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  have h : |F i - G i| ≤ |F i| + |G i| := by
    simpa using abs_sub_le (F i) 0 (G i)
  calc
    _ ≤ (|F i| + |G i|) ^ p := pow_le_pow_left₀ (abs_nonneg _) h _
    _ ≤ _ := add_pow_le (abs_nonneg _) (abs_nonneg _) p

/-- The p-th moment of actual minus nominal counts over any finite collection of
blocks is bounded by the moments of their two boundary fluxes. -/
theorem block_count_flux_power_bound {ι κ : Type*} (S : Finset ι) (blocks : Finset κ)
    (u v : ι → ℤ) (a b : κ → ℤ) (hab : ∀ j ∈ blocks, a j ≤ b j) (p : ℕ) :
    let count := fun (f : ι → ℤ) (j : κ) =>
      ∑ i ∈ S, if a j < f i ∧ f i ≤ b j then (1 : ℤ) else 0
    let flux := fun t : ℤ =>
      ∑ i ∈ S, ((if v i ≤ t then (1 : ℤ) else 0) - if u i ≤ t then 1 else 0)
    ∑ j ∈ blocks, |((count v j - count u j : ℤ) : ℝ)| ^ p ≤
      2 ^ (p - 1) * (∑ j ∈ blocks, (|(flux (b j) : ℝ)| ^ p + |(flux (a j) : ℝ)| ^ p)) := by
  intro count flux
  calc
    _ = ∑ j ∈ blocks, |(flux (b j) : ℝ) - (flux (a j) : ℝ)| ^ p := by
      apply sum_congr rfl
      intro j hj
      rw [show count v j - count u j = flux (b j) - flux (a j) from
        block_count_boundary_flux S u v _ _ (hab j hj), Int.cast_sub]
    _ ≤ _ := block_flux_power_bound blocks _ _ p

end Carry

end NormalityChecker.ArithmeticOptimization
