module

public import NormalityChecker.FrontierEscape

/-! # Joint arithmetic frontiers

Exact arithmetic for signed binary carries, logarithm cutoffs, and radix packets.
-/

@[expose] public section

open Finset

namespace NormalityChecker.JointArithmeticFrontiers

open FrontierEscape HankelLogTwo

section SignedDigits

/-- The Boolean index of a unit price is its sign, with true denoting +1. -/
noncomputable def asymmetricUnitCost (price : ℕ → Bool → ℝ) (units : List (ℕ × Bool)) : ℝ :=
  (units.map (fun u => price u.1 u.2)).sum

private theorem repeated_position (units : List (ℕ × Bool))
    (h : ¬ units.Pairwise (fun a b => a.1 ≠ b.1)) :
    ∃ a b tail, units.Perm (a :: b :: tail) ∧ a.1 = b.1 := by
  induction units with
  | nil => simp at h
  | cons a units ih =>
    by_cases ht : units.Pairwise (fun a b => a.1 ≠ b.1)
    · have hfirst : ¬ ∀ b ∈ units, a.1 ≠ b.1 :=
        fun hf => h (List.pairwise_cons.mpr ⟨hf, ht⟩)
      push Not at hfirst
      obtain ⟨b, hb, he⟩ := hfirst
      exact ⟨a, b, units.erase b, (List.perm_cons_erase hb).cons _, he⟩
    · obtain ⟨b, c, tail, hp, he⟩ := ih ht
      exact ⟨b, c, a :: tail,
        (hp.cons _).trans ((List.Perm.swap b a _).trans ((List.Perm.swap c a _).cons _)), he⟩

/-- Carry pairs of equal signs at their own unit price and cancel pairs of opposite signs. -/
theorem asymmetric_signed_normalization (price : ℕ → Bool → ℝ)
    (hnonneg : ∀ n s, 0 ≤ price n s) (hcarry : ∀ n s, price (n + 1) s ≤ 2 * price n s)
    (units : List (ℕ × Bool)) :
    ∃ digits : List (ℕ × Bool), digits.Pairwise (fun a b => a.1 ≠ b.1) ∧
      signedUnitsValue digits = signedUnitsValue units ∧
      asymmetricUnitCost price digits ≤ asymmetricUnitCost price units := by
  classical
  suffices h : ∀ k (units : List (ℕ × Bool)), units.length = k →
      ∃ digits : List (ℕ × Bool), digits.Pairwise (fun a b => a.1 ≠ b.1) ∧
        signedUnitsValue digits = signedUnitsValue units ∧
        asymmetricUnitCost price digits ≤ asymmetricUnitCost price units by
    exact h _ units rfl
  intro k
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    intro units hlen
    by_cases h : units.Pairwise (fun a b => a.1 ≠ b.1)
    · exact ⟨units, h, rfl, le_rfl⟩
    obtain ⟨⟨n, s⟩, ⟨_, t⟩, tail, hp, he⟩ := repeated_position units h
    dsimp at he
    subst he
    have hv := (hp.map signedUnitValue).sum_eq
    have hc := (hp.map fun u : ℕ × Bool => price u.1 u.2).sum_eq
    change signedUnitsValue units = signedUnitsValue ((n, s) :: (n, t) :: tail) at hv
    change asymmetricUnitCost price units = asymmetricUnitCost price ((n, s) :: (n, t) :: tail) at hc
    have hlen' := hp.length_eq
    simp only [List.length_cons, hlen] at hlen'
    by_cases hsign : s = t
    · subst t
      obtain ⟨digits, huniq, hval, hcost⟩ :=
        ih _ (by simp only [List.length_cons]; omega) ((n + 1, s) :: tail) rfl
      refine ⟨digits, huniq, hval.trans ?_, hcost.trans ?_⟩
      · rw [hv]
        cases s <;> simp [signedUnitsValue, signedUnitValue, pow_succ] <;> ring
      · rw [hc]
        simp only [asymmetricUnitCost, List.map_cons, List.sum_cons]
        linarith [hcarry n s]
    · obtain ⟨digits, huniq, hval, hcost⟩ := ih _ (by omega) tail rfl
      refine ⟨digits, huniq, hval.trans ?_, hcost.trans ?_⟩
      · rw [hv]
        cases s <;> cases t <;> simp_all [signedUnitsValue, signedUnitValue]
      · rw [hc]
        simp only [asymmetricUnitCost, List.map_cons, List.sum_cons]
        linarith [hnonneg n s, hnonneg n t]

/-- Cyclic price inequalities for each sign suffice at every binary position. -/
theorem periodic_asymmetric_signed_normalization {L : ℕ} (price : ℕ → Bool → ℝ)
    (hL : 0 < L) (hnonneg : ∀ i < L, ∀ s, 0 ≤ price i s)
    (hcarry : ∀ i < L, ∀ s, price ((i + 1) % L) s ≤ 2 * price i s)
    (units : List (ℕ × Bool)) :
    ∃ digits : List (ℕ × Bool), digits.Pairwise (fun a b => a.1 ≠ b.1) ∧
      signedUnitsValue digits = signedUnitsValue units ∧
      asymmetricUnitCost (fun n => price (n % L)) digits ≤
        asymmetricUnitCost (fun n => price (n % L)) units := by
  apply asymmetric_signed_normalization
  · exact fun n => hnonneg _ (Nat.mod_lt n hL)
  · intro n s
    simpa [Nat.mod_add_mod] using hcarry (n % L) (Nat.mod_lt _ hL) s

/-- The suffix difference determines a Boolean borrow, since the difference
is a multiple of the column scale and lies strictly between -2B and B. -/
theorem signed_suffix_borrow {B D q : ℤ} (hB : 0 < B)
    (hlo : -2 * B < D) (hhi : D < B) (h : D = B * q) :
    q = 0 ∨ q = -1 := by
  have hl : -2 < q := by
    by_contra! hl
    nlinarith [mul_le_mul_of_nonneg_left hl hB.le]
  have hu : q < 1 := by
    by_contra! hu
    nlinarith [mul_le_mul_of_nonneg_left hu hB.le]
  omega

/-- Costs of legal binary carry paths, including a terminal charge given by
the final carry potential. Price pairs are in positive, negative order. -/
def asymmetricCarryPaths (terminal : ℤ) : List (ℤ × ℤ) → ℕ → Bool → List ℤ
  | [], _, s => [if s then terminal else 0]
  | (p, m) :: ws, n, s =>
    let c₀ := asymmetricCarryPaths terminal ws (n / 2) false
    let c₁ := asymmetricCarryPaths terminal ws (n / 2) true
    if n % 2 = 0 then
      if s then c₀.map (p + ·) ++ c₁.map (m + ·) else c₀
    else
      if s then c₁ else c₀.map (p + ·) ++ c₁.map (m + ·)

/-- A path step accepts exactly the signed digits -1, 0, and 1 and
charges their respective prices. -/
theorem asymmetric_carry_paths_cons_iff (p m terminal : ℤ) (ws : List (ℤ × ℤ))
    (n : ℕ) (s : Bool) (c : ℤ) :
    c ∈ asymmetricCarryPaths terminal ((p, m) :: ws) n s ↔
      ∃ t : Bool, ∃ tail ∈ asymmetricCarryPaths terminal ws (n / 2) t,
        let d := signedCarryDigit n s t
        d.natAbs ≤ 1 ∧ c = (if d = 1 then p else if d = -1 then m else 0) + tail := by
  have hn : n % 2 = 0 ∨ n % 2 = 1 := by omega
  rcases hn with hn | hn <;> cases s <;>
    simp [asymmetricCarryPaths, signedCarryDigit, hn, Bool.exists_bool, List.mem_map, eq_comm]

/-- Minimum cost for each incoming carry, including the applicable terminal charge. -/
def asymmetricCarryMinima (terminal : ℤ) : List (ℤ × ℤ) → ℕ → ℤ × ℤ
  | [], _ => (0, terminal)
  | (p, m) :: ws, n =>
    let (c₀, c₁) := asymmetricCarryMinima terminal ws (n / 2)
    let paid := min (p + c₀) (m + c₁)
    if n % 2 = 0 then (c₀, paid) else (paid, c₁)

private theorem least_append_cost {a b : ℤ} {l l' : List ℤ}
    (ha : IsLeast {c | c ∈ l} a) (hb : IsLeast {c | c ∈ l'} b) :
    IsLeast {c | c ∈ l ++ l'} (min a b) := by
  refine ⟨?_, ?_⟩
  · change min a b ∈ l ++ l'
    rcases le_total a b with h | h
    · rw [min_eq_left h]
      exact List.mem_append.mpr (Or.inl ha.1)
    · rw [min_eq_right h]
      exact List.mem_append.mpr (Or.inr hb.1)
  · intro c hc
    rcases List.mem_append.mp hc with h | h
    · exact (min_le_left _ _).trans (ha.2 h)
    · exact (min_le_right _ _).trans (hb.2 h)

private theorem least_add_cost {a : ℤ} {l : List ℤ} (w : ℤ)
    (h : IsLeast {c | c ∈ l} a) :
    IsLeast {c | c ∈ l.map (w + ·)} (w + a) := by
  refine ⟨List.mem_map.mpr ⟨a, h.1, rfl⟩, ?_⟩
  intro c hc
  obtain ⟨v, hv, rfl⟩ := List.mem_map.mp hc
  exact add_le_add_right (h.2 hv) w

/-- The two-state dynamic program attains the least legal cost in each state. -/
theorem asymmetric_carry_minima_exact (terminal : ℤ) (ws : List (ℤ × ℤ)) (n : ℕ) :
    IsLeast {c | c ∈ asymmetricCarryPaths terminal ws n false}
        (asymmetricCarryMinima terminal ws n).1 ∧
      IsLeast {c | c ∈ asymmetricCarryPaths terminal ws n true}
        (asymmetricCarryMinima terminal ws n).2 := by
  induction ws generalizing n with
  | nil => simp [asymmetricCarryPaths, asymmetricCarryMinima, IsLeast, lowerBounds]
  | cons w ws ih =>
    obtain ⟨p, m⟩ := w
    obtain ⟨h₀, h₁⟩ := ih (n / 2)
    have hp := least_append_cost (least_add_cost p h₀) (least_add_cost m h₁)
    by_cases h : n % 2 = 0
    · simpa [asymmetricCarryPaths, asymmetricCarryMinima, h] using And.intro h₀ hp
    · simpa [asymmetricCarryPaths, asymmetricCarryMinima, h] using And.intro hp h₁

/-- A free initial state with the opposite initial potential gives the minimum
of the cost plus the difference in endpoint potentials. -/
theorem asymmetric_free_end_minimum (h : ℤ) (ws : List (ℤ × ℤ)) (n : ℕ) :
    IsLeast {c | c ∈ asymmetricCarryPaths h ws n false ++
        (asymmetricCarryPaths h ws n true).map (-h + ·)}
      (min (asymmetricCarryMinima h ws n).1 (-h + (asymmetricCarryMinima h ws n).2)) :=
  least_append_cost (asymmetric_carry_minima_exact h ws n).1
    (least_add_cost (-h) (asymmetric_carry_minima_exact h ws n).2)

/-- Consecutive blocks pay the carry potential only at the two outer endpoints. -/
theorem carry_potential_telescopes (h : ℤ) (carry : ℕ → ℤ) (N : ℕ) :
    ∑ i ∈ range N, h * (carry (i + 1) - carry i) = h * (carry N - carry 0) := by
  induction N with
  | zero => simp
  | succ N ih => rw [sum_range_succ, ih]; ring

/-- Both hexadecimal price vectors satisfy the wraparound carry inequality. -/
theorem hexadecimal_cyclic_prices :
    ∀ i : Fin 4,
      ([2, 1, 2, 1] : List ℤ)[(i.val + 1) % 4]! ≤ 2 * ([2, 1, 2, 1] : List ℤ)[i.val]! ∧
      ([1, 2, 4, 2] : List ℤ)[(i.val + 1) % 4]! ≤ 2 * ([1, 2, 4, 2] : List ℤ)[i.val]! := by
  decide +kernel

/-- The free-end two-state dynamic program for the signed Lambert hexadecimal
prices and endpoint potential. -/
def hexadecimalBlockCost (n : ℕ) : ℤ :=
  let (c₀, c₁) := asymmetricCarryMinima (-1) [(2, 1), (1, 2), (2, 4), (1, 2)] n
  min c₀ (1 + c₁)

/-- The hexadecimal free-end minimum in digit order. -/
theorem hexadecimal_block_costs :
    (List.range 16).map hexadecimalBlockCost = [0, 2, 1, 3, 2, 4, 3, 2, 1, 3, 2, 4, 3, 2, 1, 0] := by
  decide +kernel

/-- The exact uniform mean of the sixteen hexadecimal path minima is 33/16.
The transfer to arbitrary signed representations of the full real number is
proved in the accompanying paper argument. -/
theorem hexadecimal_uniform_block_floor :
    (((List.range 16).map hexadecimalBlockCost).sum : ℚ) / 16 = 33 / 16 := by
  rw [hexadecimal_block_costs]
  norm_num

end SignedDigits

section Logarithms

/-- The truncated Taylor series for log(1+x) at a single rational node. -/
def logPrefix (x : ℚ) (M : ℕ) : ℚ := momentPrefix (x ^ ·) M

private theorem cast_sum_integral {ι : Type*} {p : ℕ} [Fact p.Prime]
    (S : Finset ι) (f : ι → ℚ) (hf : ∀ i ∈ S, f i ∈ pIntegral p) :
    ((∑ i ∈ S, f i : ℚ) : ZMod p) = ∑ i ∈ S, (f i : ZMod p) := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert i T hi ih =>
    rw [sum_insert hi, sum_insert hi, cast_add_mem (hf i (mem_insert_self _ _))
      (sum_mem fun j hj => hf j (mem_insert_of_mem hj)), ih fun j hj => hf j (mem_insert_of_mem hj)]

/-- Each node can use its own truncation index in the good-prime congruence.
Both rational sides of the congruence are integral at p. -/
theorem fermat_prime_band_multicutoff {ι : Type*} [Fintype ι] {p : ℕ} [Fact p.Prime]
    (ho : Odd p) (M : ι → ℕ) (hM : ∀ i, M i < p ^ 2) (a x : ι → ℚ)
    (ha : ∀ i, a i ∈ pIntegral p) (hx : ∀ i, x i ∈ pIntegral p) :
    let S := ∑ i, a i * logPrefix (x i) (M i)
    let R := ∑ i, a i * logPrefix (x i) (M i / p)
    (p : ℚ) * S ∈ pIntegral p ∧ R ∈ pIntegral p ∧
      ((p * S : ℚ) : ZMod p) = (R : ZMod p) := by
  have h i := fermat_prime_band (ι := Unit) ho (hM i) (fun _ => 1) (fun _ => x i)
    (fun _ => one_mem _) (fun _ => hx i)
  simp only [Fintype.sum_unique, one_mul] at h
  change ∀ i, (p : ℚ) * logPrefix (x i) (M i) ∈ pIntegral p ∧
    logPrefix (x i) (M i / p) ∈ pIntegral p ∧
    (((p : ℚ) * logPrefix (x i) (M i) : ℚ) : ZMod p) =
      (logPrefix (x i) (M i / p) : ZMod p) at h
  have hscaled i : (p : ℚ) * (a i * logPrefix (x i) (M i)) ∈ pIntegral p := by
    rw [mul_left_comm]
    exact mul_mem (ha i) (h i).1
  have hsmall i := mul_mem (ha i) (h i).2.1
  dsimp only
  rw [mul_sum]
  refine ⟨sum_mem fun i _ => hscaled i, sum_mem fun i _ => hsmall i, ?_⟩
  rw [cast_sum_integral _ _ (fun i _ => hscaled i), cast_sum_integral _ _ (fun i _ => hsmall i)]
  apply sum_congr rfl
  intro i _
  rw [mul_left_comm, cast_mul_mem (ha i) (h i).1, cast_mul_mem (ha i) (h i).2.1, (h i).2.2]

/-- The product underlying the four-node logarithm identity. -/
theorem four_node_dyadic_product :
    (1 - 23 / 2048 : ℚ) ^ (-41 : ℤ) * (1 + 29 / 4096) ^ (24 : ℤ) *
      (1 - 49 / 16384) ^ (-12 : ℤ) * (1 + 37 / 32768) ^ (22 : ℤ) = 2 := by
  norm_num

/-- The real logarithm identity obtained from the four-node rational product. -/
theorem four_node_log_identity :
    -41 * Real.log (1 - 23 / 2048) + 24 * Real.log (1 + 29 / 4096) +
      (-12) * Real.log (1 - 49 / 16384) + 22 * Real.log (1 + 37 / 32768) = Real.log 2 := by
  have h := congrArg (fun q : ℚ => Real.log (q : ℝ)) four_node_dyadic_product
  push_cast at h
  rw [Real.log_mul, Real.log_mul, Real.log_mul] at h
  · simp only [Real.log_zpow] at h
    norm_num at h ⊢
    exact h
  all_goals norm_num

/-- The first weighted moments enter the large-prime bands with positive sign. -/
theorem four_node_first_moments :
    (-41 : ℚ) * (-23 / 2048) = 943 / 2048 ∧
      (24 : ℚ) * (29 / 4096) = 87 / 512 ∧
      (-12 : ℚ) * (-49 / 16384) = 147 / 4096 ∧
      (22 : ℚ) * (37 / 32768) = 407 / 16384 := by
  norm_num

/-- The absolute node powers at the four cutoffs are largest at the first
node, whose power is below 2⁻⁹⁶. -/
theorem four_node_schedule_power_bounds :
    (23 / 2048 : ℚ) ^ 15 < 1 / 2 ^ 96 ∧
      (29 / 4096 : ℚ) ^ 14 < (23 / 2048 : ℚ) ^ 15 ∧
      (49 / 16384 : ℚ) ^ 12 < (23 / 2048 : ℚ) ^ 15 ∧
      (37 / 32768 : ℚ) ^ 10 < (23 / 2048 : ℚ) ^ 15 := by
  norm_num

end Logarithms

section CarriesAndPackets

/-- Pointwise recovery sandwich. Dhead and Dtail are the high and low
parts of the ordinary word, splitting off m low bits. -/
theorem zero_run_carry_recovery {W m : ℕ} (hm : m ≤ W)
    {V X D c Dhead Dtail Vtail cmid : ℤ}
    (hX : 0 ≤ X) (hD : 0 ≤ D) (hDW : D < (2 : ℤ) ^ W)
    (hhead : 0 ≤ Dhead) (htail : 0 ≤ Dtail)
    (hVtail : 0 ≤ Vtail)
    (hsplit : D = (2 : ℤ) ^ m * Dhead + Dtail)
    (h : V + X = D + (2 : ℤ) ^ W * c)
    (hmid : Vtail + X = Dtail + (2 : ℤ) ^ m * cmid) :
    let err := c - V / (2 : ℤ) ^ W
    (if D = 0 ∧ 1 ≤ X then 1 else 0) ≤ err ∧
      (err : ℚ) ≤ (if Dhead = 0 ∧ 1 ≤ cmid then 1 else 0) +
        (if (2 : ℤ) ^ m < X then 1 else 0) + (X : ℚ) / 2 ^ W := by
  dsimp only
  have hB : 0 < (2 : ℤ) ^ W := by positivity
  have hBm : 0 < (2 : ℤ) ^ m := by positivity
  have hle : (2 : ℤ) ^ m ≤ 2 ^ W := pow_le_pow_right₀ (by norm_num) hm
  rw [carry_recovery hB hX hD hDW h]
  have hfrac : 0 ≤ (X : ℚ) / 2 ^ W := by positivity
  constructor
  · split_ifs with ha hb hb
    · exact (Int.le_ediv_iff_mul_le hB).mpr (by omega)
    · omega
    · exact Int.ediv_nonneg (by omega) hB.le
    · rfl
  · by_cases hl : (2 : ℤ) ^ m < X
    · have hI : (0 : ℚ) ≤ if Dhead = 0 ∧ 1 ≤ cmid then 1 else 0 := by split <;> norm_num
      rw [ite_eq_left hl]
      have hu : ((if D < X then (X - D + 2 ^ W - 1) / (2 : ℤ) ^ W else 0 : ℤ) : ℚ)
          ≤ 1 + (X : ℚ) / 2 ^ W := by
        split_ifs with hd
        · have hb := Int.ediv_mul_le (X - D + 2 ^ W - 1) hB.ne'
          have hj : (((X - D + 2 ^ W - 1) / (2 : ℤ) ^ W : ℤ) : ℚ) * 2 ^ W ≤
              (X : ℚ) - D + 2 ^ W - 1 := by exact_mod_cast hb
          have hB' : 0 < (2 : ℚ) ^ W := by positivity
          have hD' : (0 : ℚ) ≤ D := by exact_mod_cast hD
          apply ((le_div_iff₀ hB').mpr hj).trans
          apply (div_le_iff₀ hB').mpr
          rw [add_mul, one_mul, div_mul_cancel₀ _ hB'.ne']
          linarith
        · simpa using add_nonneg (by norm_num : (0 : ℚ) ≤ 1) hfrac
      linarith
    · rw [ite_eq_right hl, add_zero]
      by_cases hd : D < X
      · have hre : (X - D + (2 : ℤ) ^ W - 1) / 2 ^ W = 1 := by
          apply le_antisymm
          · have hlt := (Int.ediv_lt_iff_lt_mul hB).mpr
              (show X - D + 2 ^ W - 1 < 2 * (2 : ℤ) ^ W by omega)
            omega
          · exact (Int.le_ediv_iff_mul_le hB).mpr (by omega)
        have hzero : Dhead = 0 := by
          by_contra! hn
          have hprod := mul_le_mul_of_nonneg_left (show 1 ≤ Dhead by omega) hBm.le
          rw [mul_one] at hprod
          omega
        have hpos : 1 ≤ cmid := by
          by_contra! hn
          have hprod := mul_nonpos_of_nonneg_of_nonpos hBm.le (show cmid ≤ 0 by omega)
          have hprod' := mul_nonneg hBm.le hhead
          omega
        rw [ite_eq_left hd, hre, ite_eq_left ⟨hzero, hpos⟩]
        simpa using hfrac
      · have hI : (0 : ℚ) ≤ if Dhead = 0 ∧ 1 ≤ cmid then 1 else 0 := by split <;> norm_num
        simp only [ite_eq_right hd, Int.cast_zero]
        linarith

/-- Finite weighted carry recovery averages to the difference between the
full carry mean and the mean of the floored raw prefixes. -/
theorem finite_carry_recovery_mean {ι : Type*} (S : Finset ι) (w : ι → ℚ)
    (c V : ι → ℤ) (B : ℤ) (hB : 0 < B) :
    (∑ i ∈ S, w i * ((c i - V i / B : ℤ) : ℚ)) =
      (∑ i ∈ S, w i * (c i : ℚ)) - ∑ i ∈ S, w i * (⌊(V i : ℚ) / B⌋ : ℤ) := by
  rw [← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  have hB' : (0 : ℚ) < B := by exact_mod_cast hB
  have hdiv : ⌊(V i : ℚ) / B⌋ = V i / B := by
    refine Int.floor_eq_iff.mpr ⟨(le_div_iff₀ hB').mpr ?_, (div_lt_iff₀ hB').mpr ?_⟩
    · exact_mod_cast Int.ediv_mul_le (V i) hB.ne'
    · exact_mod_cast (Int.ediv_lt_iff_lt_mul hB).mp (show V i / B < V i / B + 1 by omega)
  rw [Int.cast_sub, mul_sub, hdiv]

/-- The algebraic mean in the dither argument. Once the fair input and
residual means are each one half, the carry mean is one half. -/
theorem dither_carry_mean {raw fair residual phase carry : ℚ}
    (hraw : raw = fair + residual) (hphase : phase = 1 / 2)
    (hfair : fair = 1 / 2) (hresidual : residual = 1 / 2) (hcarry : raw = carry + phase) :
    carry = 1 / 2 := by linarith

/-- Translation of a uniform finite word residue is a permutation. -/
theorem dither_word_translation (W : ℕ) (d : ZMod (2 ^ W)) :
    Function.Bijective (fun x : ZMod (2 ^ W) => x + d) :=
  ⟨fun _ _ h => add_right_cancel h, fun y => ⟨y - d, sub_add_cancel y d⟩⟩

/-- At a packet boundary, only the previous phase and the current defect
enter the new phase. -/
theorem defect_phase_recursion (b L : ℕ) (past packet : ℚ) :
    Int.fract ((b : ℚ) ^ L * past + packet) =
      Int.fract ((b : ℚ) ^ L * Int.fract past + Int.fract packet) := by
  have h : (b : ℚ) ^ L * past + packet =
      (b : ℚ) ^ L * Int.fract past + Int.fract packet +
        (((b : ℤ) ^ L * ⌊past⌋ + ⌊packet⌋ : ℤ) : ℚ) := by
    simp only [Int.fract, Int.cast_add, Int.cast_mul, Int.cast_pow, Int.cast_natCast]
    ring
  rw [h, Int.fract_add_intCast]

/-- A radix-power denominator clears after sufficiently many shifts. -/
theorem radix_defect_forgetting {b L m : ℕ} (hb : 0 < b) (hm : m ≤ L) (u : ℤ) :
    Int.fract ((b : ℚ) ^ L * ((u : ℚ) / (b : ℚ) ^ m)) = 0 := by
  have hb' : (b : ℚ) ≠ 0 := by exact_mod_cast hb.ne'
  have h : (b : ℚ) ^ L * ((u : ℚ) / (b : ℚ) ^ m) =
      (((b : ℤ) ^ (L - m) * u : ℤ) : ℚ) := by
    conv_lhs => rw [← Nat.sub_add_cancel hm, pow_add]
    push_cast
    field_simp
  rw [h, Int.fract_intCast]

/-- On residues of a denominator coprime to the radix, the affine phase
update is a permutation for every shift length and every additive defect. -/
theorem coprime_defect_permutation {b W : ℕ} (h : b.Coprime W) (L : ℕ)
    (δ : ZMod W) : Function.Bijective (fun x : ZMod W => (b : ZMod W) ^ L * x + δ) := by
  let u := (ZMod.unitOfCoprime b h) ^ L
  change Function.Bijective (fun x : ZMod W => (u : ZMod W) * x + δ)
  exact ⟨fun x y he => by
    have hc := congrArg (fun z : ZMod W => (↑u⁻¹ : ZMod W) * z) (add_right_cancel he)
    simpa [← mul_assoc] using hc,
    fun y => ⟨(↑u⁻¹ : ZMod W) * (y - δ), by simp [← mul_assoc]⟩⟩

end CarriesAndPackets

section RaysAndResets

/-- The exponentially weighted b = 16, p = 3 ray. Its 3-power denominator
has already been canceled in this definition. -/
def weightedRay16 (j : ℕ) : ℚ := (3 : ℚ) ^ (3 ^ j - j) / (16 : ℚ) ^ (3 ^ j)

private theorem index_le_three_pow (j : ℕ) : j ≤ 3 ^ j := by
  induction j with
  | zero => norm_num
  | succ j ih =>
    have h : 0 < (3 : ℕ) ^ j := by positivity
    rw [pow_succ]
    omega

private theorem valuation_natCast {p : ℕ} (hp : p.Prime) (n : ℕ) :
    padicValRat p (n : ℚ) = n.factorization p := by
  rw [Nat.factorization_def n hp]
  simp [padicValRat_def]

/-- Exponential weighting removes the protected 3-adic pole and produces
the displayed exact valuation at the radix prime. -/
theorem weighted_ray_valuation (j : ℕ) :
    padicValRat 3 (weightedRay16 j) = (3 ^ j - j : ℕ) ∧
      padicValRat 2 (weightedRay16 j) = -4 * (3 ^ j : ℕ) := by
  unfold weightedRay16
  have h3 : (3 : ℚ) ≠ 0 := by norm_num
  have h16 : (16 : ℚ) ≠ 0 := by norm_num
  rw [padicValRat.div (pow_ne_zero _ h3) (pow_ne_zero _ h16),
    padicValRat.div (pow_ne_zero _ h3) (pow_ne_zero _ h16)]
  simp only [padicValRat.pow]
  have h33 : padicValRat 3 (3 : ℚ) = 1 := by
    change padicValRat 3 ((3 : ℕ) : ℚ) = 1
    rw [valuation_natCast Nat.prime_three, Nat.prime_three.factorization_self]
    rfl
  have h316 : padicValRat 3 (16 : ℚ) = 0 := by
    change padicValRat 3 ((16 : ℕ) : ℚ) = 0
    rw [valuation_natCast Nat.prime_three]
    exact_mod_cast Nat.factorization_eq_zero_of_not_dvd (by decide : ¬ 3 ∣ (16 : ℕ))
  have h23 : padicValRat 2 (3 : ℚ) = 0 := by
    change padicValRat 2 ((3 : ℕ) : ℚ) = 0
    rw [valuation_natCast Nat.prime_two]
    exact_mod_cast Nat.factorization_eq_zero_of_not_dvd (by decide : ¬ 2 ∣ (3 : ℕ))
  have h216 : padicValRat 2 (16 : ℚ) = 4 := by
    change padicValRat 2 ((16 : ℕ) : ℚ) = 4
    rw [valuation_natCast Nat.prime_two]
    exact_mod_cast Nat.factorization_pow_self (n := 4) Nat.prime_two
  rw [h33, h316, h23, h216]
  constructor <;> ring

/-- The canceled form is exactly the original exponential summand. -/
theorem weighted_ray_term_identity (j : ℕ) :
    weightedRay16 j = (3 / 16 : ℚ) ^ (3 ^ j) / (3 : ℚ) ^ j := by
  unfold weightedRay16
  rw [div_pow, div_div]
  have h : (3 : ℚ) ^ (3 ^ j) = (3 : ℚ) ^ (3 ^ j - j) * 3 ^ j := by
    rw [← pow_add, Nat.sub_add_cancel (index_le_three_pow j)]
  rw [h]
  field_simp

/-- The last level fixes the exact radix-prime pole of a weighted prefix. -/
theorem weighted_ray_prefix_pole (J : ℕ) :
    padicValRat 2 (∑ j ∈ range (J + 1), weightedRay16 j) = -4 * (3 ^ J : ℕ) := by
  let : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have h := protected_prime_unique_minimum (q := 2) (range (J + 1)) weightedRay16
    (t := J) (by simp) (by intro i _; unfold weightedRay16; positivity) (by
      intro i hi hne
      have hij : i < J := by have := mem_range.mp hi; omega
      have hp : (3 : ℕ) ^ i < 3 ^ J := pow_lt_pow_right₀ (by norm_num) hij
      have hp' : ((3 ^ i : ℕ) : ℤ) < (3 ^ J : ℕ) := by exact_mod_cast hp
      rw [(weighted_ray_valuation J).2, (weighted_ray_valuation i).2]
      linarith)
  simpa only [(weighted_ray_valuation J).2] using h.2.1

/-- A scaled weighted prefix is integral exactly from the last index onward. -/
theorem weighted_ray_prefix_clears (J n : ℕ) :
    (∃ z : ℤ, (16 : ℚ) ^ n * ∑ j ∈ range (J + 1), weightedRay16 j = z) ↔ 3 ^ J ≤ n := by
  constructor
  · rintro ⟨z, hz⟩
    let : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
    have hp : padicValRat 2 (16 : ℚ) = 4 := by
      change padicValRat 2 ((16 : ℕ) : ℚ) = 4
      rw [valuation_natCast Nat.prime_two]
      exact_mod_cast Nat.factorization_pow_self (n := 4) Nat.prime_two
    have hsum : (∑ j ∈ range (J + 1), weightedRay16 j) ≠ 0 := by
      intro he
      have hv := weighted_ray_prefix_pole J
      rw [he, padicValRat.zero] at hv
      have hpos : (0 : ℤ) < (3 ^ J : ℕ) := by positivity
      omega
    have h := congrArg (padicValRat 2) hz
    rw [padicValRat.mul (by positivity) hsum, padicValRat.pow, hp, weighted_ray_prefix_pole,
      padicValRat.of_int] at h
    have hnonneg : 0 ≤ padicValInt 2 z := by simp [padicValInt]
    omega
  · intro hn
    refine ⟨∑ j ∈ range (J + 1), (16 : ℤ) ^ (n - 3 ^ j) * 3 ^ (3 ^ j - j), ?_⟩
    push_cast
    rw [mul_sum]
    apply sum_congr rfl
    intro j hj
    have hjJ : j ≤ J := by simpa using mem_range.mp hj
    have hle : 3 ^ j ≤ n := (pow_le_pow_right₀ (by norm_num : 1 ≤ (3 : ℕ)) hjJ).trans hn
    have hsplit : (16 : ℚ) ^ n = 16 ^ (n - 3 ^ j) * 16 ^ (3 ^ j) := by
      rw [← pow_add, Nat.sub_add_cancel hle]
    rw [weightedRay16, hsplit]
    field_simp

/-- The upper endpoint of the paper tail window has a strictly greater
linear slope than the prefix clearing shift, since 3³ < 16². -/
theorem weighted_ray_tail_window_slope :
    1 < 3 * (Real.log (16 / 3) / Real.log 16) := by
  have h := Real.log_lt_log (by positivity : 0 < (3 : ℝ) ^ 3)
    (by norm_num : (3 : ℝ) ^ 3 < 16 ^ 2)
  rw [Real.log_pow, Real.log_pow] at h
  have h16 : 0 < Real.log (16 : ℝ) := Real.log_pos (by norm_num)
  rw [← mul_div_assoc, lt_div_iff₀ h16, Real.log_div (by norm_num) (by norm_num)]
  norm_num at h
  linarith

/-- The weighted prefix is a multiple of 3 at the protected prime.
The first summand gives the exact valuation. -/
theorem weighted_ray_prefix_at_three (J : ℕ) :
    padicValRat 3 (∑ j ∈ range (J + 1), weightedRay16 j) = 1 := by
  let : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have hmono : StrictMono (fun j : ℕ => (3 : ℕ) ^ j - j) := by
    apply strictMono_nat_of_lt_succ
    intro j
    have hj := index_le_three_pow j
    have hp : 0 < (3 : ℕ) ^ j := by positivity
    simp only [pow_succ]
    omega
  have h := protected_prime_unique_minimum (q := 3) (range (J + 1)) weightedRay16
    (t := 0) (by simp) (by intro i _; unfold weightedRay16; positivity) (by
      intro i _ hi
      have hm := hmono (Nat.pos_of_ne_zero hi)
      rw [(weighted_ray_valuation 0).1, (weighted_ray_valuation i).1]
      exact_mod_cast hm)
  simpa only [(weighted_ray_valuation 0).1, pow_zero, Nat.sub_zero, Nat.cast_one] using h.2.1

/-- After clearing fixed rational coefficient denominators, evaluation of a
cyclotomic factor preserves its divisibility by a prime power. -/
theorem cyclotomic_packet_reset {p k d : ℕ} {x : ℤ} {P : Polynomial ℤ}
    (hP : Polynomial.cyclotomic d ℤ ∣ P)
    (hx : (p : ℤ) ^ k ∣ (Polynomial.cyclotomic d ℤ).eval x) :
    (p : ℤ) ^ k ∣ P.eval x :=
  hx.trans (Polynomial.eval_dvd (x := x) hP)

/-- A cyclotomic lift to depth k+1 pays for the packet divisor p^k and
recovers one factor of p from the scale used to clear the coefficients. -/
theorem cyclotomic_packet_scaled_integrality {p k d loss Q : ℕ} (hp : 0 < p)
    {x : ℤ} {P : Polynomial ℤ} {packet : ℚ} (hP : Polynomial.cyclotomic d ℤ ∣ P)
    (hx : (p : ℤ) ^ (k + 1) ∣ (Polynomial.cyclotomic d ℤ).eval x)
    (hpacket : (p : ℚ) ^ loss * ((Q : ℚ) * packet) = ((P.eval x : ℤ) : ℚ) / (p : ℚ) ^ k) :
    ∃ z : ℤ, (p : ℚ) ^ (loss - 1) * ((Q : ℚ) * packet) = z := by
  obtain ⟨z, hz⟩ := cyclotomic_packet_reset hP hx
  have hpq : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne'
  have he : (p : ℚ) ^ loss * ((Q : ℚ) * packet) = p * (z : ℚ) := by
    rw [hpacket, hz]
    push_cast
    rw [pow_succ]
    field_simp
  cases loss with
  | zero =>
    refine ⟨(p : ℤ) * z, ?_⟩
    push_cast
    simpa using he
  | succ n =>
    refine ⟨z, mul_left_cancel₀ hpq ?_⟩
    rw [← he, Nat.add_sub_cancel, pow_succ]
    ring

/-- The order-two cyclotomic lift governing the natural ternary packets. -/
theorem ternary_packet_divisibility (k : ℕ) :
    (3 : ℤ) ^ (k + 1) ∣ 2 ^ (3 ^ k) + 1 := by
  induction k with
  | zero => norm_num
  | succ k ih =>
    let a : ℤ := 2 ^ ((3 : ℕ) ^ k)
    change (3 : ℤ) ^ (k + 1 + 1) ∣ 2 ^ ((3 : ℕ) ^ (k + 1)) + 1
    rw [pow_succ (3 : ℕ), pow_mul]
    change (3 : ℤ) ^ (k + 1 + 1) ∣ a ^ 3 + 1
    have h3 : (3 : ℤ) ∣ a + 1 :=
      (dvd_pow_self 3 (Nat.succ_ne_zero k)).trans ih
    obtain ⟨z, hz⟩ := h3
    have hfactor : (3 : ℤ) ∣ a ^ 2 - a + 1 := by
      refine ⟨3 * z ^ 2 - 3 * z + 1, ?_⟩
      have ha : a = 3 * z - 1 := by omega
      rw [ha]
      ring
    rw [show a ^ 3 + 1 = (a + 1) * (a ^ 2 - a + 1) by ring, pow_succ]
    exact mul_dvd_mul ih hfactor

/-- Both natural two-node resets have integral scaled packet values. -/
theorem ternary_packet_integrality (k : ℕ) :
    (∃ z : ℤ, ((2 : ℚ) ^ (3 ^ k) + 1) / (3 : ℚ) ^ (k + 1) = z) ∧
      (∃ z : ℤ, ((2 : ℚ) ^ (3 ^ k) + 1) / (3 : ℚ) ^ k = z) := by
  obtain ⟨z, hz⟩ := ternary_packet_divisibility k
  have hq : (2 : ℚ) ^ (3 ^ k) + 1 = (3 : ℚ) ^ (k + 1) * z := by exact_mod_cast hz
  refine ⟨⟨z, (div_eq_iff (by positivity)).mpr (hq.trans (mul_comm _ _))⟩, ⟨3 * z, ?_⟩⟩
  apply (div_eq_iff (by positivity)).mpr
  push_cast
  rw [hq, pow_succ]
  ring

end RaysAndResets

section TwoAdicWindows

private theorem next_double_divides {T n : ℕ} (h : T ∣ n) (hn : ¬ 2 * T ∣ n) :
    2 * T ∣ n + T ∧ 2 * T ∣ n - T := by
  obtain ⟨a, rfl⟩ := h
  have ha : ¬ 2 ∣ a := fun ⟨j, hj⟩ => hn ⟨j, by rw [hj]; ring⟩
  have hoa : Odd a := by
    have hm : a % 2 ≠ 0 := fun hm => ha (Nat.dvd_of_mod_eq_zero hm)
    exact ⟨a / 2, by omega⟩
  obtain ⟨j, rfl⟩ := hoa
  constructor
  · exact ⟨j + 1, by ring⟩
  · rw [mul_add, mul_one, Nat.add_sub_cancel]
    exact ⟨j, by ring⟩

/-- The entire interval lies strictly between the neighboring multiples
of the maximal power of two about its center. -/
theorem two_adic_window_center {K U : ℕ} (hKU : K < U) :
    ∃ c ∈ Ioc K U, let t := (2 : ℕ) ^ c.factorization 2
      c - K - 1 < t ∧ U - c < t := by
  obtain ⟨c, hc, hmax⟩ := exists_max_image (Ioc K U) (fun n => n.factorization 2)
    ⟨U, mem_Ioc.mpr ⟨hKU, le_rfl⟩⟩
  refine ⟨c, hc, ?_⟩
  obtain ⟨hcK, hcU⟩ := mem_Ioc.mp hc
  let t := (2 : ℕ) ^ c.factorization 2
  have hcp : 0 < c := by omega
  have htd : t ∣ c := (Nat.prime_two.pow_dvd_iff_le_factorization hcp.ne').mpr le_rfl
  have htd' : ¬ 2 * t ∣ c := by
    rw [mul_comm, ← pow_succ]
    exact fun h => (Nat.not_succ_le_self _) ((Nat.prime_two.pow_dvd_iff_le_factorization hcp.ne').mp h)
  obtain ⟨hadd, hsub⟩ := next_double_divides htd htd'
  have hno (n : ℕ) (hn : n ∈ Ioc K U) : ¬ 2 * t ∣ n := by
    have hnn : n ≠ 0 := by have := (mem_Ioc.mp hn).1; omega
    rw [mul_comm, ← pow_succ]
    exact fun hd => (Nat.not_succ_le_self _)
      (((Nat.prime_two.pow_dvd_iff_le_factorization hnn).mp hd).trans (hmax n hn))
  change c - K - 1 < t ∧ U - c < t
  constructor
  · by_contra! h
    have hc' : K < c - t := by dsimp [t]; omega
    exact hno (c - t) (mem_Ioc.mpr ⟨hc', (Nat.sub_le c t).trans hcU⟩) hsub
  · by_contra! h
    have hc' : c + t ≤ U := by dsimp [t]; omega
    exact hno (c + t) (mem_Ioc.mpr ⟨hcK.trans_le (Nat.le_add_right c t), hc'⟩) hadd

private theorem dvd_sub_center {n c t : ℕ} (hc : t ∣ c) :
    t ∣ n ↔ (if n ≤ c then t ∣ c - n else t ∣ n - c) := by
  by_cases h : n ≤ c
  · rw [ite_eq_left h]
    exact ⟨fun hn => Nat.dvd_sub hc hn, fun hd => by
      simpa [Nat.sub_sub_self h] using Nat.dvd_sub hc hd⟩
  · rw [ite_eq_right h]
    exact ⟨fun hn => Nat.dvd_sub hn hc, fun hd => by
      simpa [Nat.sub_add_cancel (le_of_not_ge h)] using Nat.dvd_add hd hc⟩

/-- After deleting multiples of an odd prime, assume an interval retains at
least one index. Then 2 witnesses a unique maximum when the center survives or,
if the center is deleted, when exactly one side reaches the largest power of
two at most the larger side's length. -/
theorem two_adic_window_witness {p K U c : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hc : c ∈ Ioc K U) (hl : c - K - 1 < 2 ^ c.factorization 2)
    (hr : U - c < 2 ^ c.factorization 2)
    (hne : ∃ n ∈ Ioc K U, ¬ p ∣ n) :
    let l := c - K - 1
    let r := U - c
    (∃ n ∈ Ioc K U, ¬ p ∣ n ∧
      ∀ j ∈ Ioc K U, ¬ p ∣ j → j ≠ n → j.factorization 2 < n.factorization 2) ↔
      ¬ p ∣ c ∨ min l r < 2 ^ Nat.log 2 (max l r) := by
  classical
  dsimp only
  let l := c - K - 1
  let r := U - c
  change _ ↔ ¬ p ∣ c ∨ min l r < 2 ^ Nat.log 2 (max l r)
  have hc' := mem_Ioc.mp hc
  have hcp : c ≠ 0 := by omega
  have hnj (n : ℕ) (hn : n ∈ Ioc K U) : n ≠ 0 := by
    have := (mem_Ioc.mp hn).1
    omega
  by_cases hpc : p ∣ c
  · have hmax : 0 < max l r := by
      obtain ⟨n, hn, hpn⟩ := hne
      have hnc : n ≠ c := fun e => hpn (e.symm ▸ hpc)
      have hn' := mem_Ioc.mp hn
      have hl' := le_max_left l r
      have hr' := le_max_right l r
      dsimp [l, r] at hl' hr'
      omega
    let s := Nat.log 2 (max l r)
    let t := (2 : ℕ) ^ s
    have ht : 0 < t := by dsimp [t]; positivity
    have hsmall : t ≤ max l r := Nat.pow_log_le_self 2 hmax.ne'
    have hlarge : max l r < 2 * t := by
      rw [mul_comm, ← pow_succ]
      exact Nat.lt_pow_succ_log_self (by decide) _
    have hlt : s < c.factorization 2 := by
      apply Nat.log_lt_of_lt_pow hmax.ne'
      exact max_lt hl hr
    have htd : t ∣ c := (Nat.prime_two.pow_dvd_iff_le_factorization hcp).mpr hlt.le
    have hno : ¬ p ∣ t := fun h => hp2 ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp
      (hp.dvd_of_dvd_pow h))
    have hnminus : c - t ∈ Ioc K U ↔ t ≤ l := by
      rw [mem_Ioc]
      dsimp [l]
      omega
    have hnplus : c + t ∈ Ioc K U ↔ t ≤ r := by
      rw [mem_Ioc]
      dsimp [r]
      omega
    have hsurvive_minus (hm : t ≤ l) : ¬ p ∣ c - t := by
      intro hd
      apply hno
      have htc : t ≤ c := by dsimp [l] at hm; omega
      simpa [Nat.sub_sub_self htc] using Nat.dvd_sub hpc hd
    have hsurvive_plus : ¬ p ∣ c + t := by
      intro hd
      exact hno (by simpa using Nat.dvd_sub hd hpc)
    have hshape (n : ℕ) (hn : n ∈ Ioc K U) (hnc : n ≠ c) :
        t ∣ n ↔ n = c - t ∨ n = c + t := by
      have hn' := mem_Ioc.mp hn
      have hlo := le_max_left l r
      have hhi := le_max_right l r
      dsimp [l, r] at hlo hhi
      rw [dvd_sub_center htd]
      by_cases hnc' : n ≤ c
      · rw [ite_eq_left hnc']
        have he : 0 < c - n := by omega
        have hb : c - n < 2 * t := by omega
        constructor
        · rintro ⟨a, ha⟩
          have h₁ : t ≤ c - n := Nat.le_of_dvd he ⟨a, ha⟩
          have h₂ : a < 2 := (Nat.mul_lt_mul_left ht).mp (by omega)
          have ha' : a = 1 := by
            have han : a ≠ 0 := by intro hz; simp [hz] at ha; omega
            omega
          rw [ha', mul_one] at ha
          exact Or.inl (by omega)
        · rintro (rfl | rfl)
          · have htc : t ≤ c := Nat.le_of_dvd (by omega) htd
            simp [Nat.sub_sub_self htc]
          · omega
      · rw [ite_eq_right hnc']
        have he : 0 < n - c := by omega
        have hb : n - c < 2 * t := by omega
        constructor
        · rintro ⟨a, ha⟩
          have h₂ : a < 2 := (Nat.mul_lt_mul_left ht).mp (by omega)
          have ha' : a = 1 := by
            have han : a ≠ 0 := by intro hz; simp [hz] at ha; omega
            omega
          rw [ha', mul_one] at ha
          exact Or.inr (by omega)
        · rintro (rfl | rfl)
          · omega
          · simp
    have hexact (n : ℕ) (hn : n ∈ Ioc K U) (hnc : n ≠ c) (hd : t ∣ n) :
        n.factorization 2 = s := by
      apply le_antisymm ?_ ((Nat.prime_two.pow_dvd_iff_le_factorization (hnj _ hn)).mp hd)
      by_contra! hh
      have hbig : 2 * t ∣ n := by
        rw [mul_comm, ← pow_succ]
        exact (Nat.prime_two.pow_dvd_iff_le_factorization (hnj _ hn)).mpr hh
      have hcenter : 2 * t ∣ c := by
        rw [mul_comm, ← pow_succ]
        exact (Nat.prime_two.pow_dvd_iff_le_factorization hcp).mpr hlt
      have hdist := (dvd_sub_center hcenter).mp hbig
      split_ifs at hdist with hnc'
      · have hpos : 0 < c - n := by omega
        have hb := Nat.le_of_dvd hpos hdist
        have hlo := le_max_left l r
        have := (mem_Ioc.mp hn).1
        dsimp [l] at hlo
        omega
      · have hpos : 0 < n - c := by omega
        have hb := Nat.le_of_dvd hpos hdist
        have hhi := le_max_right l r
        have := (mem_Ioc.mp hn).2
        dsimp [r] at hhi
        omega
    have hval (n : ℕ) (hn : n ∈ Ioc K U) (hpn : ¬ p ∣ n) :
        n.factorization 2 ≤ s := by
      by_contra! hh
      have hd := (Nat.prime_two.pow_dvd_iff_le_factorization (hnj _ hn)).mpr hh.le
      exact (Nat.ne_of_gt hh) (hexact n hn (fun e => hpn (e.symm ▸ hpc)) hd)
    simp only [hpc, not_true_eq_false, false_or]
    constructor
    · rintro ⟨n, hn, hpn, huniq⟩
      by_contra! hboth
      change t ≤ min l r at hboth
      have hL := hboth.trans (min_le_left _ _)
      have hR := hboth.trans (min_le_right _ _)
      have hm := hnminus.mpr hL
      have hp' := hnplus.mpr hR
      have hmc : c - t ≠ c := by omega
      have hpc' : c + t ≠ c := by omega
      have hmv := hexact _ hm hmc ((hshape _ hm hmc).mpr (Or.inl rfl))
      have hpv := hexact _ hp' hpc' ((hshape _ hp' hpc').mpr (Or.inr rfl))
      have hnv := hval n hn hpn
      by_cases he : c - t = n
      · have hne : c + t ≠ n := by omega
        have hlt' := huniq _ hp' hsurvive_plus hne
        omega
      · have hlt' := huniq _ hm (hsurvive_minus hL) he
        omega
    · intro hmin
      have hone (n : ℕ) (hn : n ∈ Ioc K U) (hpn : ¬ p ∣ n) (hd : s ≤ n.factorization 2) :
          n = c - t ∨ n = c + t :=
        (hshape _ hn (fun e => hpn (e.symm ▸ hpc))).mp
          ((Nat.prime_two.pow_dvd_iff_le_factorization (hnj _ hn)).mpr hd)
      rcases le_total l r with hlr | hrl
      · rw [max_eq_right hlr] at hsmall
        rw [min_eq_left hlr] at hmin
        have hn := hnplus.mpr hsmall
        have hnc : c + t ≠ c := by omega
        refine ⟨c + t, hn, hsurvive_plus, fun j hj hpj hne => ?_⟩
        rw [hexact _ hn hnc ((hshape _ hn hnc).mpr (Or.inr rfl))]
        by_contra! hjv
        rcases hone j hj hpj hjv with hjl | hjr
        · exact (not_le_of_gt hmin) (hnminus.mp (hjl ▸ hj))
        · exact hne hjr
      · rw [max_eq_left hrl] at hsmall
        rw [min_eq_right hrl] at hmin
        have hn := hnminus.mpr hsmall
        have hnc : c - t ≠ c := by omega
        refine ⟨c - t, hn, hsurvive_minus hsmall, fun j hj hpj hne => ?_⟩
        rw [hexact _ hn hnc ((hshape _ hn hnc).mpr (Or.inl rfl))]
        by_contra! hjv
        rcases hone j hj hpj hjv with hjl | hjr
        · exact hne hjl
        · exact (not_le_of_gt hmin) (hnplus.mp (hjr ▸ hj))
  · refine ⟨fun _ => Or.inl hpc, fun _ => ⟨c, hc, hpc, fun n hn _ hnc => ?_⟩⟩
    by_contra! hpval
    let t := (2 : ℕ) ^ c.factorization 2
    have htd : t ∣ c := (Nat.prime_two.pow_dvd_iff_le_factorization hcp).mpr le_rfl
    have hnd : t ∣ n := (Nat.prime_two.pow_dvd_iff_le_factorization (hnj _ hn)).mpr hpval
    have hn' := mem_Ioc.mp hn
    have hdiff := (dvd_sub_center htd).mp hnd
    split_ifs at hdiff with hnc'
    · exact (not_le_of_gt (show c - n < t by omega)) (Nat.le_of_dvd (by omega) hdiff)
    · exact (not_le_of_gt (show n - c < t by omega)) (Nat.le_of_dvd (by omega) hdiff)

end TwoAdicWindows

section PositiveDyadicCompletion

/-- The positive terms of the Taylor series for log 2 at one half. -/
def dyadicLogTerm (n : ℕ) : ℚ := ((n * 2 ^ n : ℕ) : ℚ)⁻¹

private theorem shifted_sumset_growth {p : ℕ} [Fact p.Prime] (R : Finset (ZMod p))
    (hzero : 0 ∈ R) (u : ZMod p) (hu : u ≠ 0) :
    min p (R.card + 1) ≤ (R ∪ R.image (· + u)).card := by
  classical
  have hsub : R ⊆ R ∪ R.image (· + u) := subset_union_left
  by_cases he : R ∪ R.image (· + u) = R
  · have hclosed (x : ZMod p) (hx : x ∈ R) : x + u ∈ R := by
      rw [← he]
      exact mem_union_right _ (mem_image_of_mem _ hx)
    have hmul (n : ℕ) : (n : ZMod p) * u ∈ R := by
      induction n with
      | zero => simpa using hzero
      | succ n ih =>
        rw [Nat.cast_succ, add_mul, one_mul]
        exact hclosed _ ih
    have huniv : R = univ := by
      apply eq_univ_of_forall
      intro y
      have h := hmul (y / u).val
      rwa [ZMod.natCast_zmod_val, div_mul_cancel₀ _ hu] at h
    rw [he, huniv, card_univ, ZMod.card]
    exact min_le_left _ _
  · have hcard := card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨hsub, Ne.symm he⟩)
    exact (min_le_right _ _).trans hcard

/-- The subset sums of at least p−1 nonzero residues fill the prime field.
At every step a proper nonempty sumset grows under addition of one unit. -/
theorem subset_sums_cover_prime {ι : Type*} {p : ℕ} [Fact p.Prime]
    (S : Finset ι) (f : ι → ZMod p) (hu : ∀ i ∈ S, f i ≠ 0)
    (hcard : p - 1 ≤ S.card) (z : ZMod p) :
    ∃ T ⊆ S, ∑ i ∈ T, f i = z := by
  classical
  let sums (S : Finset ι) := S.powerset.image (fun T => ∑ i ∈ T, f i)
  have mem_sums (S : Finset ι) (z : ZMod p) :
      z ∈ sums S ↔ ∃ T ⊆ S, ∑ i ∈ T, f i = z := by simp [sums]
  have bound (S : Finset ι) (hu : ∀ i ∈ S, f i ≠ 0) :
      min p (S.card + 1) ≤ (sums S).card := by
    induction S using Finset.induction_on with
    | empty => simp [sums]
    | @insert i S hi ih =>
      have hzero : 0 ∈ sums S := (mem_sums _ _).mpr ⟨∅, empty_subset _, sum_empty⟩
      have h := shifted_sumset_growth (sums S) hzero (f i) (hu i (mem_insert_self _ _))
      have hs : sums S ∪ (sums S).image (· + f i) ⊆ sums (insert i S) := by
        intro a ha
        rcases mem_union.mp ha with ha | ha
        · obtain ⟨T, hT, rfl⟩ := (mem_sums _ _).mp ha
          exact (mem_sums _ _).mpr ⟨T, hT.trans (subset_insert _ _), rfl⟩
        · obtain ⟨b, hb, rfl⟩ := mem_image.mp ha
          obtain ⟨T, hT, rfl⟩ := (mem_sums _ _).mp hb
          refine (mem_sums _ _).mpr ⟨insert i T, insert_subset_insert _ hT, ?_⟩
          rw [sum_insert (fun h => hi (hT h)), add_comm]
      have hprev := ih (fun j hj => hu j (mem_insert_of_mem hj))
      rw [card_insert_of_notMem hi]
      calc
        _ ≤ min p ((sums S).card + 1) := by omega
        _ ≤ _ := h.trans (card_le_card hs)
  have hle := bound S hu
  rw [min_eq_left (by omega)] at hle
  have hall : sums S = univ := by
    apply eq_of_subset_of_card_le (subset_univ _)
    rwa [card_univ, ZMod.card]
  exact (mem_sums _ _).mp (hall ▸ mem_univ z)

/-- Every positive ray starting at or below Y has a first lift in (Y, 2Y].
Its double is the second lift in (Y, 4Y]. -/
theorem two_lifts_in_window {a Y : ℕ} (ha : 0 < a) (hY : a ≤ Y) :
    ∃ j : ℕ, Y < a * 2 ^ j ∧ a * 2 ^ j ≤ 2 * Y := by
  have hex : ∃ j : ℕ, Y < a * 2 ^ j := ⟨Y, (Nat.lt_two_pow_self).trans_le
    (Nat.le_mul_of_pos_left _ ha)⟩
  let j := Nat.find hex
  have hj := Nat.find_spec hex
  refine ⟨j, hj, ?_⟩
  cases he : j with
  | zero => simp [j, he] at *; omega
  | succ k =>
    have hk : a * 2 ^ k ≤ Y := by
      by_contra! hb
      have hfind := Nat.find_min' hex hb
      change j ≤ k at hfind
      omega
    rw [pow_succ, ← mul_assoc, mul_comm _ 2]
    exact Nat.mul_le_mul_left _ hk

/-- Exactly two lifts of a positive odd part occur in the helper interval. -/
theorem two_lifts_in_window_exact {a Y : ℕ} (ha : 0 < a) (hY : a ≤ Y) :
    ∃ j : ℕ, ∀ i : ℕ, (Y < a * 2 ^ i ∧ a * 2 ^ i ≤ 4 * Y) ↔ i = j ∨ i = j + 1 := by
  obtain ⟨j, hj, hj'⟩ := two_lifts_in_window ha hY
  have hnext (i : ℕ) : a * 2 ^ (i + 1) = 2 * (a * 2 ^ i) := by rw [pow_succ]; ring
  have hmono : Monotone (fun i : ℕ => a * 2 ^ i) :=
    fun _ _ h => Nat.mul_le_mul_left _ (pow_le_pow_right₀ (by decide : 1 ≤ (2 : ℕ)) h)
  refine ⟨j, fun i => ⟨?_, ?_⟩⟩
  · intro hi
    have hji : j ≤ i := by
      by_contra! h
      have hp := hmono (Nat.succ_le_of_lt h)
      change a * 2 ^ (i + 1) ≤ a * 2 ^ j at hp
      rw [hnext] at hp
      omega
    have hij : i ≤ j + 1 := by
      by_contra! h
      have hp := hmono (Nat.succ_le_of_lt h)
      change a * 2 ^ (j + 1 + 1) ≤ a * 2 ^ i at hp
      rw [hnext, hnext] at hp
      omega
    omega
  · rintro (rfl | rfl)
    · omega
    · rw [hnext]
      omega

private theorem odd_core_unique {a b i j : ℕ} (ha : Odd a) (hb : Odd b)
    (h : a * 2 ^ i = b * 2 ^ j) : a = b := by
  have h₁ : a ∣ b * 2 ^ j := h ▸ dvd_mul_right a (2 ^ i)
  have h₂ : b ∣ a * 2 ^ i := h.symm ▸ dvd_mul_right b (2 ^ j)
  have ha' := (Nat.coprime_two_right.mpr ha).pow_right j
  have hb' := (Nat.coprime_two_right.mpr hb).pow_right i
  exact Nat.dvd_antisymm (ha'.dvd_of_dvd_mul_right h₁) (hb'.dvd_of_dvd_mul_right h₂)

private theorem odd_factorization_lift {r a : ℕ} (hr2 : r ≠ 2)
    (ha : a ≠ 0) (j : ℕ) :
    (a * 2 ^ j).factorization r = a.factorization r := by
  rw [Nat.factorization_mul ha (by positivity), Nat.factorization_pow,
    Nat.prime_two.factorization]
  simp [hr2]

/-- The p−1 helper indices are distinct. All have p-depth e, and every
prime power in their odd parts at a different prime lies below p. -/
theorem prime_power_helper_bank {p e X : ℕ} (hp : p.Prime) (hodd : Odd p) (he : 0 < e)
    (hq : p ^ e ≤ X) :
    ∃ H : Finset ℕ, H.card = p - 1 ∧ H ⊆ Ioc (X ^ 2) (4 * X ^ 2) ∧
      ∀ n ∈ H, n.factorization p = e ∧
        ∀ r, r.Prime → r ≠ 2 → r ≠ p → r ^ n.factorization r < p := by
  classical
  have hp2 : p ≠ 2 := by rintro rfl; norm_num at hodd
  let k (i : Fin (p / 2)) := 2 * i.val + 1
  have hkpos (i : Fin (p / 2)) : 0 < k i := by simp [k]
  have hklt (i : Fin (p / 2)) : k i < p := by
    have := i.isLt
    dsimp [k]
    omega
  have hkod (i : Fin (p / 2)) : Odd (k i) := ⟨i.val, by simp [k, two_mul]⟩
  let a (i : Fin (p / 2)) := p ^ e * k i
  have hapos (i : Fin (p / 2)) : 0 < a i := Nat.mul_pos (pow_pos hp.pos _) (hkpos i)
  have hpX : p ≤ X := by
    calc
      p = p ^ 1 := (pow_one _).symm
      _ ≤ p ^ e := pow_le_pow_right₀ hp.one_lt.le he
      _ ≤ X := hq
  have haX (i : Fin (p / 2)) : a i ≤ X ^ 2 := by
    rw [pow_two]
    exact Nat.mul_le_mul hq ((hklt i).le.trans hpX)
  let j (i : Fin (p / 2)) := Classical.choose (two_lifts_in_window (hapos i) (haX i))
  have hwindow (i : Fin (p / 2)) :
      X ^ 2 < a i * 2 ^ j i ∧ a i * 2 ^ j i ≤ 2 * X ^ 2 :=
    Classical.choose_spec (two_lifts_in_window (hapos i) (haX i))
  let lift (v : Fin (p / 2) × Bool) := a v.1 * 2 ^ (j v.1 + v.2.toNat)
  have hinj : Function.Injective lift := by
    rintro ⟨i, u⟩ ⟨i', v⟩ hv
    have ha (i : Fin (p / 2)) : Odd (a i) := hodd.pow.mul (hkod i)
    have hc : a i = a i' := odd_core_unique (ha i) (ha i') hv
    have hi : i = i' := by
      apply Fin.ext
      have hkk := Nat.eq_of_mul_eq_mul_left (pow_pos hp.pos e) hc
      dsimp [k] at hkk
      omega
    subst i'
    change a i * 2 ^ (j i + u.toNat) = a i * 2 ^ (j i + v.toNat) at hv
    have heq := Nat.pow_right_injective (a := 2) (by decide)
      (Nat.eq_of_mul_eq_mul_left (hapos i) hv)
    have huv : u.toNat = v.toNat := by omega
    cases u <;> cases v <;> simp_all
  refine ⟨univ.map ⟨lift, hinj⟩, ?_, ?_, ?_⟩
  · rw [card_map, card_univ, Fintype.card_prod, Fintype.card_fin, Fintype.card_bool]
    obtain ⟨v, hv⟩ := hodd
    omega
  · intro n hn
    obtain ⟨⟨i, u⟩, _, rfl⟩ := mem_map.mp hn
    obtain ⟨hlo, hhi⟩ := hwindow i
    apply mem_Ioc.mpr
    cases u
    · change X ^ 2 < a i * 2 ^ (j i + 0) ∧ a i * 2 ^ (j i + 0) ≤ 4 * X ^ 2
      simp only [add_zero]
      omega
    · change X ^ 2 < a i * 2 ^ (j i + 1) ∧ a i * 2 ^ (j i + 1) ≤ 4 * X ^ 2
      have heq : a i * 2 ^ (j i + 1) = 2 * (a i * 2 ^ j i) := by rw [pow_succ]; ring
      rw [heq]
      omega
  · intro n hn
    obtain ⟨⟨i, u⟩, _, rfl⟩ := mem_map.mp hn
    have hkne := (hkpos i).ne'
    have hkfact : (k i).factorization p = 0 :=
      Nat.factorization_eq_zero_of_not_dvd (fun h => (not_le_of_gt (hklt i)) (Nat.le_of_dvd (hkpos i) h))
    have hbase (r : ℕ) :
        (a i).factorization r = e * (p.factorization r) + (k i).factorization r := by
      dsimp [a]
      rw [Nat.factorization_mul (pow_ne_zero _ hp.ne_zero) hkne, Nat.factorization_pow]
      rfl
    change (a i * 2 ^ (j i + u.toNat)).factorization p = e ∧ _
    refine ⟨?_, fun r hr hr2 hrp => ?_⟩
    · rw [odd_factorization_lift hp2 (hapos i).ne', hbase, hkfact, hp.factorization]
      simp
    · change r ^ (a i * 2 ^ (j i + u.toNat)).factorization r < p
      rw [odd_factorization_lift hr2 (hapos i).ne', hbase, hp.factorization]
      simp only [Finsupp.single_apply, ite_eq_right (Ne.symm hrp), mul_zero, zero_add]
      exact (Nat.le_of_dvd (hkpos i)
        ((hr.pow_dvd_iff_le_factorization hkne).mpr le_rfl)).trans_lt (hklt i)

private theorem separate_prime_power {p n : ℕ} (hp : p.Prime) (hn : n ≠ 0) :
    ∃ u : ℕ, ¬ p ∣ u ∧ n = p ^ n.factorization p * u := by
  obtain ⟨u, hu⟩ := (hp.pow_dvd_iff_le_factorization hn).mpr (le_refl (n.factorization p))
  have hu0 : u ≠ 0 := by rintro rfl; simp at hu; exact hn hu
  have hf := congrArg (fun a : ℕ => a.factorization p) hu
  simp only [Nat.factorization_mul (pow_ne_zero _ hp.ne_zero) hu0,
    Finsupp.add_apply, Nat.factorization_pow_self hp] at hf
  refine ⟨u, ?_, hu⟩
  intro hd
  have hle := (hp.pow_dvd_iff_le_factorization hu0).mp (show p ^ 1 ∣ u by simpa using hd)
  omega

/-- Scaling by p^e clears a rational denominator at p exactly when the
original denominator has p-depth at most e. -/
theorem scaled_integral_iff_depth {p e : ℕ} [Fact p.Prime] (x : ℚ) :
    (p : ℚ) ^ e * x ∈ pIntegral p ↔ x.den.factorization p ≤ e := by
  have hp := Fact.out (p := p.Prime)
  have hpq : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne_zero
  constructor
  · intro hx
    let y := (p : ℚ) ^ e * x
    have hy : ¬ p ∣ y.den := hx
    have heq : x = y * (((p ^ e : ℕ) : ℚ)⁻¹) := by
      dsimp [y]
      push_cast
      field_simp
    have hd : x.den ∣ y.den * p ^ e := by
      have hh := Rat.mul_den_dvd y (((p ^ e : ℕ) : ℚ)⁻¹)
      rw [Rat.inv_natCast_den, ite_eq_right (pow_ne_zero _ hp.ne_zero)] at hh
      simpa only [← heq] using hh
    have hf := (Nat.factorization_le_iff_dvd x.den_nz
      (mul_ne_zero y.den_nz (pow_ne_zero _ hp.ne_zero))).mpr hd p
    simpa [Nat.factorization_mul y.den_nz (pow_ne_zero _ hp.ne_zero),
      Nat.factorization_eq_zero_of_not_dvd hy, Nat.factorization_pow_self hp,
      hp.factorization_self] using hf
  · intro he
    obtain ⟨u, hpu, hd⟩ := separate_prime_power hp x.den_nz
    have hu0 : u ≠ 0 := by rintro rfl; simp at hd
    have huq : (u : ℚ) ≠ 0 := by exact_mod_cast hu0
    have hh : (p : ℚ) ^ e * x =
        (p : ℚ) ^ (e - x.den.factorization p) * x.num * (u : ℚ)⁻¹ := by
      have hx : (p : ℚ) ^ e = (p : ℚ) ^ (e - x.den.factorization p) *
          (p : ℚ) ^ x.den.factorization p := by rw [← pow_add, Nat.sub_add_cancel he]
      conv_lhs =>
        rw [hx]
        congr
        · skip
        · rw [← x.num_div_den, hd]
      push_cast
      field_simp
    rw [hh]
    exact mul_mem (mul_mem (pow_mem (HankelLogTwo.natCast_mem p) _) (HankelLogTwo.intCast_mem _))
      (inv_natCast_mem hpu)

private theorem divide_prime_of_zero_residue {p : ℕ} [Fact p.Prime]
    {x : ℚ} (hx : x ∈ pIntegral p) (hz : (x : ZMod p) = 0) :
    x / p ∈ pIntegral p := by
  have hp := Fact.out (p := p.Prime)
  have hpq : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne_zero
  have hnum : (p : ℤ) ∣ x.num := by
    rw [Rat.cast_def, div_eq_zero_iff] at hz
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp (hz.resolve_right (den_cast_ne_zero hx))
  obtain ⟨u, hu⟩ := hnum
  have heq : x / p = (u : ℚ) * (x.den : ℚ)⁻¹ := by
    conv_lhs => rw [← x.num_div_den, hu]
    push_cast
    field_simp
  rw [heq]
  exact mul_mem (HankelLogTwo.intCast_mem _) (inv_natCast_mem hx)

private theorem dyadicLogTerm_den {n : ℕ} (hn : 0 < n) :
    (dyadicLogTerm n).den = n * 2 ^ n := by
  rw [dyadicLogTerm, Rat.inv_natCast_den, ite_eq_right (mul_ne_zero hn.ne' (by positivity))]

private theorem dyadicLogTerm_depth {p n : ℕ} (hp2 : p ≠ 2) (hn : 0 < n) :
    (dyadicLogTerm n).den.factorization p = n.factorization p := by
  rw [dyadicLogTerm_den hn, odd_factorization_lift hp2 hn.ne']

private theorem scaled_helper_is_unit {p e n : ℕ} [Fact p.Prime] (hp2 : p ≠ 2)
    (hn : 0 < n) (he : n.factorization p = e) :
    (p : ℚ) ^ e * dyadicLogTerm n ∈ pIntegral p ∧
      (((p : ℚ) ^ e * dyadicLogTerm n : ℚ) : ZMod p) ≠ 0 := by
  have hp := Fact.out (p := p.Prime)
  have hpos : 0 < n * 2 ^ n := by positivity
  obtain ⟨u, hpu, hu⟩ := separate_prime_power hp hpos.ne'
  rw [odd_factorization_lift hp2 hn.ne', he] at hu
  have hcast : (p : ℚ) ^ e * dyadicLogTerm n = (u : ℚ)⁻¹ := by
    unfold dyadicLogTerm
    rw [hu]
    push_cast
    have hpq : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne_zero
    field_simp
  rw [hcast]
  have hi := inv_natCast_mem hpu
  refine ⟨hi, fun hz => ?_⟩
  have huq : (u : ℚ) ≠ 0 := by exact_mod_cast (show u ≠ 0 from fun h => hpu (h ▸ dvd_zero p))
  have hm := cast_mul_mem hi (HankelLogTwo.natCast_mem (p := p) u)
  rw [inv_mul_cancel₀ huq, Rat.cast_one, hz, zero_mul] at hm
  exact one_ne_zero hm

/-- One bank of distinct helpers removes one denominator level at p.
Zero sums are included through the reduced-denominator formulation. -/
theorem eliminate_prime_power_level {p e : ℕ} [Fact p.Prime] (hp2 : p ≠ 2)
    (he : 0 < e) (x : ℚ) (hx : x.den.factorization p ≤ e)
    (H : Finset ℕ) (hc : p - 1 ≤ H.card)
    (hH : ∀ n ∈ H, 0 < n ∧ n.factorization p = e) :
    ∃ B ⊆ H, (x + ∑ n ∈ B, dyadicLogTerm n).den.factorization p ≤ e - 1 := by
  let f (n : ℕ) := (p : ℚ) ^ e * dyadicLogTerm n
  have hu (n : ℕ) (hn : n ∈ H) := scaled_helper_is_unit hp2 (hH n hn).1 (hH n hn).2
  have hi := (scaled_integral_iff_depth x).mpr hx
  obtain ⟨B, hB, hsum⟩ := subset_sums_cover_prime H (fun n => (f n : ZMod p))
    (fun n hn => (hu n hn).2) hc (-((((p : ℚ) ^ e * x : ℚ) : ZMod p)))
  let y := x + ∑ n ∈ B, dyadicLogTerm n
  have hy : (p : ℚ) ^ e * y = (p : ℚ) ^ e * x + ∑ n ∈ B, f n := by
    simp only [y, f, mul_add, mul_sum]
  have hfi (n : ℕ) (hn : n ∈ B) : f n ∈ pIntegral p := (hu n (hB hn)).1
  have hyi : (p : ℚ) ^ e * y ∈ pIntegral p := by
    rw [hy]
    exact add_mem hi (sum_mem hfi)
  have hyz : (((p : ℚ) ^ e * y : ℚ) : ZMod p) = 0 := by
    rw [hy, cast_add_mem hi (sum_mem hfi), cast_sum_integral _ _ hfi, hsum, add_neg_cancel]
  have hdiv := divide_prime_of_zero_residue hyi hyz
  have hpq : (p : ℚ) ≠ 0 := by exact_mod_cast (Fact.out (p := p.Prime)).ne_zero
  have hh : (p : ℚ) ^ e * y / p = (p : ℚ) ^ (e - 1) * y := by
    have he' : e = (e - 1) + 1 := by omega
    conv_lhs => rw [he', pow_succ]
    field_simp
  rw [hh] at hdiv
  exact ⟨B, hB, (scaled_integral_iff_depth y).mp hdiv⟩

private def oddDepthBound (T : ℕ) (x : ℚ) : Prop :=
  ∀ p : ℕ, p.Prime → p ≠ 2 → p ^ x.den.factorization p ≤ T

private theorem denominator_add_depth (x y : ℚ) (p : ℕ) :
    (x + y).den.factorization p ≤ max (x.den.factorization p) (y.den.factorization p) := by
  have hf := (Nat.factorization_le_iff_dvd (x + y).den_nz
    (Nat.lcm_ne_zero x.den_nz y.den_nz)).mpr (Rat.add_den_dvd_lcm x y) p
  simpa only [Nat.factorization_lcm x.den_nz y.den_nz, Finsupp.sup_apply] using hf

private theorem primeDepthBound_sum {ι : Type*} {T p : ℕ} (hT : 1 ≤ T)
    (hp : p.Prime) (S : Finset ι) (f : ι → ℚ)
    (hf : ∀ n ∈ S, p ^ (f n).den.factorization p ≤ T) :
    p ^ (∑ n ∈ S, f n).den.factorization p ≤ T := by
  classical
  induction S using Finset.induction_on with
  | empty => simpa
  | @insert i S hi ih =>
    rw [sum_insert hi]
    have hg := hf i (mem_insert_self _ _)
    have htail := ih (fun n hn => hf n (mem_insert_of_mem hn))
    apply (pow_le_pow_right₀ hp.one_lt.le (denominator_add_depth _ _ p)).trans
    rcases le_total ((f i).den.factorization p) ((∑ n ∈ S, f n).den.factorization p) with h | h
    · simpa only [max_eq_right h] using htail
    · simpa only [max_eq_left h] using hg

private theorem oddDepthBound_sum {ι : Type*} {T : ℕ} (hT : 1 ≤ T) (S : Finset ι)
    (f : ι → ℚ) (hf : ∀ n ∈ S, oddDepthBound T (f n)) :
    oddDepthBound T (∑ n ∈ S, f n) :=
  fun p hp hp2 => primeDepthBound_sum hT hp S f (fun n hn => hf n hn p hp hp2)

private theorem oddDepthBound_one {x : ℚ} (hx : oddDepthBound 1 x) :
    ∃ d : ℕ, x.den = 2 ^ d := by
  refine ⟨x.den.factorization 2, Nat.eq_pow_of_factorization_eq_single x.den_nz ?_⟩
  ext p
  by_cases hp2 : p = 2
  · simp [hp2]
  · rw [Finsupp.single_eq_of_ne hp2]
    by_cases hp : p.Prime
    · by_contra! hn
      have hle := hx p hp hp2
      have hp' : p ≤ p ^ x.den.factorization p := by
        simpa only [pow_one] using
          (pow_le_pow_right₀ hp.one_lt.le (Nat.one_le_iff_ne_zero.mpr hn) :
            p ^ 1 ≤ p ^ x.den.factorization p)
      exact (not_le_of_gt hp.one_lt) (hp'.trans hle)
    · exact Nat.factorization_eq_zero_of_not_prime x.den hp

/-- Every subset of [1,X] can be completed by distinct unused positive
terms in (X²,4X²], with a power-of-two reduced denominator for its sum. -/
theorem dyadic_subset_completion {X : ℕ} (hX : 0 < X) (A : Finset ℕ)
    (hA : A ⊆ Icc 1 X) :
    ∃ B ⊆ Ioc (X ^ 2) (4 * X ^ 2),
      ∃ d : ℕ, (∑ n ∈ A ∪ B, dyadicLogTerm n).den = 2 ^ d := by
  classical
  let window := Ioc (X ^ 2) (4 * X ^ 2)
  let value (B : Finset ℕ) := (∑ n ∈ A, dyadicLogTerm n) + ∑ n ∈ B, dyadicLogTerm n
  let used (t : ℕ) (B : Finset ℕ) := ∀ n ∈ B, ∃ p : ℕ,
    p.Prime ∧ p ≠ 2 ∧ t < p ^ n.factorization p
  have finish (t : ℕ) (htX : t ≤ X) (ht : 0 < t) (B : Finset ℕ) (hB : B ⊆ window)
      (hused : used t B) (hb : oddDepthBound t (value B)) :
      ∃ C ⊆ window, oddDepthBound 1 (value C) := by
    induction t using Nat.strong_induction_on generalizing B with
    | ind t ih =>
      by_cases ht1 : t = 1
      · exact ⟨B, hB, ht1 ▸ hb⟩
      have hlt : t - 1 < t := by omega
      have htp : 0 < t - 1 := by omega
      by_cases htop : ∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ (value B).den.factorization p = t
      · obtain ⟨p, hp, hp2, hpow⟩ := htop
        let e := (value B).den.factorization p
        have he : 0 < e := by
          by_contra! hn
          have hz : e = 0 := by omega
          change p ^ e = t at hpow
          rw [hz, pow_zero] at hpow
          omega
        have hodd : Odd p := hp.odd_of_ne_two hp2
        obtain ⟨H, hcard, hH, hf⟩ := prime_power_helper_bank hp hodd he (hpow ▸ htX)
        have hp_le_t : p ≤ t := by
          rw [← hpow]
          simpa only [pow_one] using (pow_le_pow_right₀ hp.one_lt.le he : p ^ 1 ≤ p ^ e)
        have hnpos (n : ℕ) (hn : n ∈ H) : 0 < n := (mem_Ioc.mp (hH hn)).1.pos
        have hdisj : Disjoint B H := by
          apply disjoint_left.mpr
          intro n hnB hnH
          obtain ⟨r, hr, hr2, hlarge⟩ := hused n hnB
          by_cases hrp : r = p
          · subst r
            rw [(hf n hnH).1, hpow] at hlarge
            exact (lt_irrefl t) hlarge
          · exact (not_lt_of_ge (((hf n hnH).2 r hr hr2 hrp).le.trans hp_le_t)) hlarge
        let : Fact p.Prime := ⟨hp⟩
        obtain ⟨C, hC, helim⟩ := eliminate_prime_power_level hp2 he (value B) le_rfl H hcard.ge
          (fun n hn => ⟨hnpos n hn, (hf n hn).1⟩)
        have hvalue : value (B ∪ C) = value B + ∑ n ∈ C, dyadicLogTerm n := by
          simp only [value, sum_union (hdisj.mono_right hC), add_assoc]
        have hrest (r : ℕ) (hr : r.Prime) (hr2 : r ≠ 2) (hrp : r ≠ p) :
            r ^ (value B).den.factorization r ≤ t - 1 := by
          have hb' := hb r hr hr2
          by_contra! hR
          have heq : r ^ (value B).den.factorization r = t := by omega
          have hd : p ∣ r ^ (value B).den.factorization r := by
            rw [heq, ← hpow]
            exact dvd_pow_self _ he.ne'
          exact hrp (Nat.prime_eq_prime_of_dvd_pow hp hr hd).symm
        have hbound : oddDepthBound (t - 1) (value (B ∪ C)) := by
          intro r hr hr2
          rw [hvalue]
          by_cases hrp : r = p
          · subst r
            have hl := pow_le_pow_right₀ hp.one_lt.le helim
            have hs : p ^ (e - 1) < p ^ e := pow_lt_pow_right₀ hp.one_lt (by omega)
            change p ^ e = t at hpow
            omega
          · have hnew : r ^ (∑ n ∈ C, dyadicLogTerm n).den.factorization r ≤ t - 1 :=
              primeDepthBound_sum htp hr C dyadicLogTerm (fun n hn => by
                rw [dyadicLogTerm_depth hr2 (hnpos n (hC hn))]
                have hsmall := (hf n (hC hn)).2 r hr hr2 hrp
                omega)
            apply (pow_le_pow_right₀ hr.one_lt.le (denominator_add_depth _ _ r)).trans
            rcases le_total ((value B).den.factorization r)
                ((∑ n ∈ C, dyadicLogTerm n).den.factorization r) with h | h
            · simpa only [max_eq_right h] using hnew
            · simpa only [max_eq_left h] using hrest r hr hr2 hrp
        apply ih (t - 1) hlt (by omega) htp (B ∪ C) (union_subset hB (hC.trans hH)) ?_ hbound
        intro n hn
        rcases mem_union.mp hn with hn | hn
        · obtain ⟨r, hr, hr2, hr'⟩ := hused n hn
          exact ⟨r, hr, hr2, by omega⟩
        · exact ⟨p, hp, hp2, by rw [(hf n (hC hn)).1, hpow]; omega⟩
      · apply ih (t - 1) hlt (by omega) htp B hB ?_ ?_
        · intro n hn
          obtain ⟨p, hp, hp2, hp'⟩ := hused n hn
          exact ⟨p, hp, hp2, by omega⟩
        · intro p hp hp2
          have hle := hb p hp hp2
          have hne : p ^ (value B).den.factorization p ≠ t := fun h => htop ⟨p, hp, hp2, h⟩
          omega
  have hstart : oddDepthBound X (value ∅) := by
    simp only [value, sum_empty, add_zero]
    apply oddDepthBound_sum hX A dyadicLogTerm
    intro n hn p hp hp2
    obtain ⟨hn0, hnX⟩ := mem_Icc.mp (hA hn)
    rw [dyadicLogTerm_depth hp2 hn0]
    exact (Nat.le_of_dvd hn0 ((hp.pow_dvd_iff_le_factorization (by omega)).mpr le_rfl)).trans hnX
  obtain ⟨B, hB, hdyadic⟩ := finish X le_rfl hX ∅ (empty_subset _) (by simp [used]) hstart
  have hdisj : Disjoint A B := by
    apply disjoint_left.mpr
    intro n hnA hnB
    have h1 := (mem_Icc.mp (hA hnA)).2
    have h2 := (mem_Ioc.mp (hB hnB)).1
    have h3 : X ≤ X ^ 2 := by
      simpa only [pow_one] using (pow_le_pow_right₀ hX (by decide) : X ^ 1 ≤ X ^ 2)
    omega
  exact ⟨B, hB, by rw [sum_union hdisj]; exact oddDepthBound_one hdyadic⟩

/-- There is one partition of the positive indices into finite dyadic-sum
blocks. Every index in a block that meets [1,N] is at most 16N².
Empty stages can be discarded. -/
theorem quadratic_dyadic_partition :
    ∃ G : ℕ → Finset ℕ,
      (∀ j n, n ∈ G j → 0 < n) ∧
      (∀ n : ℕ, 0 < n → ∃! j, n ∈ G j) ∧
      (∀ j, ∃ d : ℕ, (∑ n ∈ G j, dyadicLogTerm n).den = 2 ^ d) ∧
      (∀ N j n : ℕ, ((G j) ∩ Icc 1 N).Nonempty → n ∈ G j → n ≤ 16 * N ^ 2) := by
  classical
  let A (j : ℕ) (U : Finset ℕ) := Icc 1 (2 ^ j) \ U
  have hA (j : ℕ) (U : Finset ℕ) : A j U ⊆ Icc 1 (2 ^ j) := sdiff_subset
  let B (j : ℕ) (U : Finset ℕ) :=
    Classical.choose (dyadic_subset_completion (by positivity) (A j U) (hA j U))
  have hB (j : ℕ) (U : Finset ℕ) :=
    Classical.choose_spec (dyadic_subset_completion (by positivity) (A j U) (hA j U))
  let stage (j : ℕ) (U : Finset ℕ) := A j U ∪ B j U
  let used : ℕ → Finset ℕ := Nat.rec ∅ (fun j U => U ∪ stage j U)
  let G (j : ℕ) := stage j (used j)
  have hstep (j : ℕ) : used (j + 1) = used j ∪ G j := rfl
  have hmono : Monotone used := monotone_nat_of_le_succ fun j => hstep j ▸ subset_union_left
  have hgeom (j : ℕ) : 4 * ((2 : ℕ) ^ j) ^ 2 = ((2 : ℕ) ^ (j + 1)) ^ 2 := by
    rw [pow_succ]
    ring
  have hs (j : ℕ) (U : Finset ℕ) : stage j U ⊆ Icc 1 (4 * ((2 : ℕ) ^ j) ^ 2) := by
    intro n hn
    rcases mem_union.mp hn with hn | hn
    · obtain ⟨hn1, hnj⟩ := mem_Icc.mp (hA j U hn)
      have hq : 0 < (2 : ℕ) ^ j := by positivity
      have hbound : (2 : ℕ) ^ j ≤ 4 * ((2 : ℕ) ^ j) ^ 2 := by nlinarith
      exact mem_Icc.mpr ⟨hn1, hnj.trans hbound⟩
    · obtain ⟨hn1, hn2⟩ := mem_Ioc.mp ((hB j U).1 hn)
      exact mem_Icc.mpr ⟨by omega, hn2⟩
  have hused (j : ℕ) : used j ⊆ Icc 1 (((2 : ℕ) ^ j) ^ 2) := by
    induction j with
    | zero => exact empty_subset _
    | succ j ih =>
      rw [hstep, ← hgeom]
      apply union_subset ?_ (hs j (used j))
      intro n hn
      obtain ⟨h1, h2⟩ := mem_Icc.mp (ih hn)
      exact mem_Icc.mpr ⟨h1, by omega⟩
  have hdisj (j : ℕ) : Disjoint (used j) (G j) := by
    apply disjoint_left.mpr
    intro n hU hG
    rcases mem_union.mp hG with hG | hG
    · exact (mem_sdiff.mp hG).2 hU
    · have hlarge := (mem_Ioc.mp ((hB j (used j)).1 hG)).1
      have hsmall := (mem_Icc.mp (hused j hU)).2
      omega
  have hthrough (j : ℕ) : Icc 1 (2 ^ j) ⊆ used (j + 1) := by
    intro n hn
    rw [hstep]
    rcases Classical.em (n ∈ used j) with hnu | hnu
    · exact mem_union_left (G j) hnu
    · have ha : n ∈ A j (used j) := mem_sdiff.mpr ⟨hn, hnu⟩
      exact mem_union_right (used j) (mem_union_left (B j (used j)) ha)
  have hstage (j : ℕ) (n : ℕ) (hn : n ∈ used j) : ∃ i < j, n ∈ G i := by
    induction j with
    | zero => exact False.elim (notMem_empty _ hn)
    | succ j ih =>
      rw [hstep] at hn
      rcases mem_union.mp hn with hn | hn
      · obtain ⟨i, hij, hi⟩ := ih hn
        exact ⟨i, by omega, hi⟩
      · exact ⟨j, by omega, hn⟩
  have hlate (i j n : ℕ) (hij : i < j) (hn : n ∈ G i) : n ∉ G j := by
    have hi : n ∈ used (i + 1) := by
      rw [hstep]
      exact mem_union_right (used i) hn
    exact fun hnj => disjoint_left.mp (hdisj j) (hmono (Nat.succ_le_of_lt hij) hi) hnj
  refine ⟨G, fun j n hn => (mem_Icc.mp (hs j (used j) hn)).1, ?_, ?_, ?_⟩
  · intro n hn
    obtain ⟨j, _, hj⟩ := hstage (n + 1) n (hthrough n (mem_Icc.mpr ⟨hn, n.lt_two_pow_self.le⟩))
    refine ⟨j, hj, fun i hi => ?_⟩
    rcases lt_trichotomy i j with h | h | h
    · exact False.elim (hlate i j n h hi hj)
    · exact h
    · exact False.elim (hlate j i n h hj hi)
  · intro j
    exact (hB j (used j)).2
  · rintro N j n ⟨a, ha⟩ hn
    obtain ⟨haG, haN⟩ := mem_inter.mp ha
    obtain ⟨ha1, ha2⟩ := mem_Icc.mp haN
    have hpow : ∃ i : ℕ, N ≤ 2 ^ i := ⟨N, N.lt_two_pow_self.le⟩
    let i := Nat.find hpow
    have hni : N ≤ 2 ^ i := Nat.find_spec hpow
    have h2 : 2 ^ i ≤ 2 * N := by
      cases hi : i with
      | zero => rw [pow_zero]; omega
      | succ k =>
        have hk : 2 ^ k < N := by
          by_contra! h
          have hm : i ≤ k := Nat.find_min' hpow h
          omega
        rw [pow_succ]
        omega
    have hji : j ≤ i := by
      by_contra! h
      exact disjoint_left.mp (hdisj j)
        (hmono h (hthrough i (mem_Icc.mpr ⟨ha1, ha2.trans hni⟩))) haG
    have hjN : (2 : ℕ) ^ j ≤ 2 * N :=
      (pow_le_pow_right₀ (by decide : 1 ≤ (2 : ℕ)) hji).trans h2
    calc
      n ≤ 4 * ((2 : ℕ) ^ j) ^ 2 := (mem_Icc.mp (hs j (used j) hn)).2
      _ ≤ 4 * (2 * N) ^ 2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hjN _)
      _ = 16 * N ^ 2 := by ring

end PositiveDyadicCompletion

end NormalityChecker.JointArithmeticFrontiers
