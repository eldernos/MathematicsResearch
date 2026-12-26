module

/-!
# Phase 91 · Package B1 · Finite Collatz affine cut, reversal equivariance, and observed-window test

Pure Lean 4 finite arithmetic and `List Bool` combinatorics (zero external imports). Proves:
1. Exact affine lifting identity at any cut:
     `T^i(c + m * (X_i + 2^i * z)) = C_i + M_i * z`
   and elementwise agreement between `(encodePrefix c m bs).1` and the shortcut parities
   of `c + m * (X_n + 2^n * z)` for arbitrary integer suffix `z`.
2. Exact slope formula `M_i = m * 3^{J_i}` and preservation of odd slopes (`m % 2 = 1 → M_i % 2 = 1`).
3. Exact two-sided prefix bijection (`decodePrefix_encodePrefix`, `encodePrefix_decodePrefix`)
   between low-first digit words and parity words for every integer offset `c` and odd slope `m`.
4. Exact integer state bounds `0 ≤ C_i < 2 * M_i` and `1 ≤ M_i` (in particular at `(c, m) = (0, 1)`).
5. Exact reversal equivariance of single-row (`wordWindowCount_reverse`) and simultaneous
   aligned two-row (`jointWindowCount_reverse`) overlapping complete-window counts on `List Bool`.
6. Exact equivalence of the finite observed-window discrepancy predicates
   (`observedMarginalOk`, `observedJointOk`, `observedBlockPasses`) with exhaustive
   brute-force word-pair enumeration (`bruteForceMarginalOk`, `bruteForceJointOk`,
   `bruteForceBlockPasses`) and universal quantification over all `List Bool` of length `ℓ`.

Scope: finite integer and list core only. Analytic probability, compactness, and asymptotic
normality deductions live in `notes/phase91/Collatz/Core/` and `notes/phase91/Collatz/Primes/`.
-/

@[expose] public section

set_option autoImplicit false

namespace NormalityChecker.Phase91CollatzCut

/-! ## 1. Affine cut mechanics, lifting, parity agreement, and prefix bijection -/

/-- Shortcut Collatz map on `Int`: `y / 2` if even, `(3 * y + 1) / 2` if odd. -/
def shortcutT (y : Int) : Int :=
  if y % 2 = 0 then y / 2 else (3 * y + 1) / 2

/-- Iterate `shortcutT` `n` times. -/
def shortcutTIter : Nat → Int → Int
  | 0, y => y
  | n + 1, y => shortcutTIter n (shortcutT y)

/-- Low-to-high binary integer value of a bit list. -/
def lowVal : List Bool → Int
  | [] => 0
  | b :: bs => (if b then 1 else 0) + 2 * lowVal bs

/-- One step of the exact cut recurrence `(c, m, b) ↦ (e, c', m')`. -/
def cutStep (c m : Int) (b : Bool) : Bool × Int × Int :=
  let v := if b then c + m else c
  if v % 2 = 0 then
    (false, v / 2, m)
  else
    (true, (3 * v + 1) / 2, 3 * m)

/-- Encode a digit word into its parity word and final exact state `(c_end, m_end)`. -/
def encodePrefix (c m : Int) : List Bool → List Bool × Int × Int
  | [] => ([], c, m)
  | b :: bs =>
    let step := cutStep c m b
    let rest := encodePrefix step.2.1 step.2.2 bs
    (step.1 :: rest.1, rest.2.1, rest.2.2)

/-- Decode a parity word back into its digit word (assuming `m` is odd). -/
def decodePrefix (c m : Int) : List Bool → List Bool
  | [] => []
  | e :: es =>
    let b := (e != decide (c % 2 = 1))
    let step := cutStep c m b
    b :: decodePrefix step.2.1 step.2.2 es

/-- Count of odd steps (`true` entries) in a parity word. -/
def oddCount : List Bool → Nat
  | [] => 0
  | b :: bs => (if b then 1 else 0) + oddCount bs

/-- Encoding preserves prefix length. -/
theorem encodePrefix_length (c m : Int) (bs : List Bool) :
    (encodePrefix c m bs).1.length = bs.length := by
  induction bs generalizing c m with
  | nil => rfl
  | cons b bs ih =>
    simp [encodePrefix, ih]

/-- Decoding preserves prefix length. -/
theorem decodePrefix_length (c m : Int) (es : List Bool) :
    (decodePrefix c m es).length = es.length := by
  induction es generalizing c m with
  | nil => rfl
  | cons e es ih =>
    simp [decodePrefix, ih]

private theorem shortcutT_add_two_mul_aux (v k : Int) :
    shortcutT (v + 2 * k) =
      (if v % 2 = 0 then v / 2 else (3 * v + 1) / 2) +
      (if v % 2 = 0 then k else 3 * k) := by
  unfold shortcutT
  by_cases hv : v % 2 = 0
  · have hmod : (v + 2 * k) % 2 = 0 := by omega
    simp [hv, hmod]
    omega
  · simp [hv]
    omega

private theorem shortcutT_add_two_mul (v m z : Int) :
    shortcutT (v + 2 * m * z) =
      (if v % 2 = 0 then v / 2 else (3 * v + 1) / 2) +
      (if v % 2 = 0 then m else 3 * m) * z := by
  rw [Int.mul_assoc 2 m z, shortcutT_add_two_mul_aux]
  by_cases hv : v % 2 = 0 <;> simp [hv, Int.mul_assoc]

private theorem cons_arg_decomp (c m z : Int) (b : Bool) (bs : List Bool) :
    c + m * (lowVal (b :: bs) + (2 : Int) ^ (bs.length + 1) * z) =
      (if b then c + m else c) + 2 * m * (lowVal bs + (2 : Int) ^ bs.length * z) := by
  have hpow : (2 : Int) ^ (bs.length + 1) = 2 * (2 : Int) ^ bs.length := by
    rw [Int.pow_succ]; omega
  cases b
  · simp only [lowVal, Bool.false_eq_true, ↓reduceIte, Int.zero_add, hpow]
    rw [Int.mul_assoc 2 ((2 : Int) ^ bs.length) z, ← Int.mul_add 2]
    rw [← Int.mul_assoc, Int.mul_comm m 2]
  · simp only [lowVal, ↓reduceIte, hpow]
    rw [Int.mul_assoc 2 ((2 : Int) ^ bs.length) z, Int.add_assoc 1, ← Int.mul_add 2]
    rw [Int.mul_add, Int.mul_one, ← Int.add_assoc, ← Int.mul_assoc m 2, Int.mul_comm m 2]

private theorem shortcutT_cons_eq (c m z : Int) (b : Bool) (bs : List Bool) :
    shortcutT (c + m * (lowVal (b :: bs) + (2 : Int) ^ (bs.length + 1) * z)) =
      (cutStep c m b).2.1 + (cutStep c m b).2.2 * (lowVal bs + (2 : Int) ^ bs.length * z) := by
  rw [cons_arg_decomp, shortcutT_add_two_mul]
  cases b
  · by_cases hv : c % 2 = 0 <;> simp [cutStep, hv]
  · by_cases hv : (c + m) % 2 = 0 <;> simp [cutStep, hv]

/-- Exact lifting identity at a cut of length `bs.length` for arbitrary integer suffix `z`. -/
theorem shortcutTIter_lift (c m z : Int) (bs : List Bool) :
    shortcutTIter bs.length (c + m * (lowVal bs + (2 ^ bs.length : Int) * z)) =
      (encodePrefix c m bs).2.1 + (encodePrefix c m bs).2.2 * z := by
  induction bs generalizing c m with
  | nil =>
    simp [shortcutTIter, lowVal, encodePrefix]
  | cons b bs ih =>
    simp only [List.length_cons, shortcutTIter]
    rw [shortcutT_cons_eq]
    simpa [encodePrefix] using ih (cutStep c m b).2.1 (cutStep c m b).2.2

private theorem add_two_mul_emod_two (v m x : Int) :
    (v + 2 * m * x) % 2 = v % 2 := by
  rw [Int.mul_assoc 2 m x]
  omega

/-- Elementwise parity agreement: the `i`-th emitted bit of `encodePrefix c m bs` equals
    the shortcut parity `T^i(c + m * (X_n + 2^n * z)) mod 2`, independently of future suffix `z`. -/
theorem encodePrefix_getElem_eq_parity (c m z : Int) (bs : List Bool)
    (i : Nat) (hi : i < bs.length) :
    (encodePrefix c m bs).1[i]'(by rw [encodePrefix_length]; exact hi) =
      decide (shortcutTIter i (c + m * (lowVal bs + (2 ^ bs.length : Int) * z)) % 2 = 1) := by
  induction bs generalizing c m i with
  | nil =>
    cases hi
  | cons b bs ih =>
    cases i with
    | zero =>
      have hlhs : (encodePrefix c m (b :: bs)).1[0]'(by rw [encodePrefix_length]; exact hi) =
          (cutStep c m b).1 := rfl
      have harg : shortcutTIter 0 (c + m * (lowVal (b :: bs) + (2 ^ (b :: bs).length : Int) * z)) =
          (if b then c + m else c) + 2 * m * (lowVal bs + (2 : Int) ^ bs.length * z) :=
        cons_arg_decomp c m z b bs
      have hrhs :
          decide (shortcutTIter 0 (c + m * (lowVal (b :: bs) + (2 ^ (b :: bs).length : Int) * z)) % 2 = 1) =
          decide (((if b then c + m else c) + 2 * m * (lowVal bs + (2 : Int) ^ bs.length * z)) % 2 = 1) :=
        congrArg (fun t => decide (t % 2 = 1)) harg
      rw [hlhs, hrhs, add_two_mul_emod_two]
      cases b
      · by_cases hv : c % 2 = 0
        · simp [cutStep, hv]
        · have hv1 : c % 2 = 1 := by omega
          simp [cutStep, hv1]
      · by_cases hv : (c + m) % 2 = 0
        · simp [cutStep, hv]
        · have hv1 : (c + m) % 2 = 1 := by omega
          simp [cutStep, hv1]
    | succ i =>
      have hi' : i < bs.length := Nat.lt_of_succ_lt_succ hi
      have hlhs : (encodePrefix c m (b :: bs)).1[i + 1]'(by rw [encodePrefix_length]; exact hi) =
          (encodePrefix (cutStep c m b).2.1 (cutStep c m b).2.2 bs).1[i]'(by
            rw [encodePrefix_length]; exact hi') := rfl
      have hstep :
          shortcutTIter (i + 1) (c + m * (lowVal (b :: bs) + (2 ^ (b :: bs).length : Int) * z)) =
          shortcutTIter i ((cutStep c m b).2.1 +
            (cutStep c m b).2.2 * (lowVal bs + (2 ^ bs.length : Int) * z)) :=
        congrArg (shortcutTIter i) (shortcutT_cons_eq c m z b bs)
      have hrhs :
          decide (shortcutTIter (i + 1) (c + m * (lowVal (b :: bs) + (2 ^ (b :: bs).length : Int) * z)) % 2 = 1) =
          decide (shortcutTIter i ((cutStep c m b).2.1 +
            (cutStep c m b).2.2 * (lowVal bs + (2 ^ bs.length : Int) * z)) % 2 = 1) :=
        congrArg (fun t => decide (t % 2 = 1)) hstep
      rw [hlhs, hrhs]
      exact ih (cutStep c m b).2.1 (cutStep c m b).2.2 i hi'

/-- Specialization of `encodePrefix_getElem_eq_parity` to finite integer `c + m * X_n` (`z = 0`). -/
theorem encodePrefix_getElem_eq_parity_zero (c m : Int) (bs : List Bool)
    (i : Nat) (hi : i < bs.length) :
    (encodePrefix c m bs).1[i]'(by rw [encodePrefix_length]; exact hi) =
      decide (shortcutTIter i (c + m * lowVal bs) % 2 = 1) := by
  simpa using encodePrefix_getElem_eq_parity c m 0 bs i hi

/-- Exact slope formula `M_i = m * 3^{J_i}`. -/
theorem encodePrefix_slope (c m : Int) (bs : List Bool) :
    (encodePrefix c m bs).2.2 = m * (3 : Int) ^ (oddCount (encodePrefix c m bs).1) := by
  induction bs generalizing c m with
  | nil => simp [encodePrefix, oddCount]
  | cons b bs ih =>
    cases b <;> simp only [encodePrefix, cutStep, Bool.false_eq_true, ↓reduceIte]
    · by_cases hv : c % 2 = 0
      · simp [hv, oddCount]; exact ih (c / 2) m
      · simp only [hv, ↓reduceIte, oddCount]
        have h := ih ((3 * c + 1) / 2) (3 * m)
        rw [h]
        have h1 : 1 + oddCount (encodePrefix ((3 * c + 1) / 2) (3 * m) bs).1 =
            oddCount (encodePrefix ((3 * c + 1) / 2) (3 * m) bs).1 + 1 := by omega
        rw [h1, Int.pow_succ, Int.mul_comm (3 : Int) m, Int.mul_assoc, Int.mul_comm (3 : Int)]
    · by_cases hv : (c + m) % 2 = 0
      · simp [hv, oddCount]; exact ih ((c + m) / 2) m
      · simp only [hv, ↓reduceIte, oddCount]
        have h := ih ((3 * (c + m) + 1) / 2) (3 * m)
        rw [h]
        have h1 : 1 + oddCount (encodePrefix ((3 * (c + m) + 1) / 2) (3 * m) bs).1 =
            oddCount (encodePrefix ((3 * (c + m) + 1) / 2) (3 * m) bs).1 + 1 := by omega
        rw [h1, Int.pow_succ, Int.mul_comm (3 : Int) m, Int.mul_assoc, Int.mul_comm (3 : Int)]

/-- Oddness of slope `m` is preserved along any prefix. -/
theorem odd_slope_preserved (c m : Int) (bs : List Bool) (hm : m % 2 = 1) :
    (encodePrefix c m bs).2.2 % 2 = 1 := by
  induction bs generalizing c m with
  | nil => simpa [encodePrefix] using hm
  | cons b bs ih =>
    cases b <;> simp only [encodePrefix, cutStep, Bool.false_eq_true, ↓reduceIte]
    · by_cases hv : c % 2 = 0
      · simp [hv]; exact ih (c / 2) m hm
      · simp [hv]; exact ih ((3 * c + 1) / 2) (3 * m) (by omega)
    · by_cases hv : (c + m) % 2 = 0
      · simp [hv]; exact ih ((c + m) / 2) m hm
      · simp [hv]; exact ih ((3 * (c + m) + 1) / 2) (3 * m) (by omega)

/-- Left inverse: decoding the parity word recovers the exact digit word when `m` is odd. -/
theorem decodePrefix_encodePrefix (c m : Int) (bs : List Bool) (hm : m % 2 = 1) :
    decodePrefix c m (encodePrefix c m bs).1 = bs := by
  induction bs generalizing c m with
  | nil => simp [encodePrefix, decodePrefix]
  | cons b bs ih =>
    cases b <;> simp only [encodePrefix, cutStep, decodePrefix, Bool.false_eq_true, ↓reduceIte]
    · by_cases hc : c % 2 = 0
      · simp [hc]; exact ih (c / 2) m hm
      · have hc1 : c % 2 = 1 := by omega
        simp [hc1]; exact ih ((3 * c + 1) / 2) (3 * m) (by omega)
    · by_cases hc : c % 2 = 0
      · have hne : ¬ (c % 2 = 1) := by omega
        have hcm : ¬ ((c + m) % 2 = 0) := by omega
        simp [hne, hcm]; exact ih ((3 * (c + m) + 1) / 2) (3 * m) (by omega)
      · have hc1 : c % 2 = 1 := by omega
        have hcm : (c + m) % 2 = 0 := by omega
        simp [hc1, hcm]; exact ih ((c + m) / 2) m hm

/-- Right inverse: encoding a decoded parity word recovers the exact parity word when `m` is odd. -/
theorem encodePrefix_decodePrefix (c m : Int) (es : List Bool) (hm : m % 2 = 1) :
    (encodePrefix c m (decodePrefix c m es)).1 = es := by
  induction es generalizing c m with
  | nil => simp [encodePrefix, decodePrefix]
  | cons e es ih =>
    cases e <;> simp only [decodePrefix, encodePrefix, cutStep]
    · by_cases hc : c % 2 = 0
      · simp [hc]; exact ih (c / 2) m hm
      · have hc1 : c % 2 = 1 := by omega
        have hcm : (c + m) % 2 = 0 := by omega
        simp [hc1, hcm]; exact ih ((c + m) / 2) m hm
    · by_cases hc : c % 2 = 0
      · have hne : ¬ (c % 2 = 1) := by omega
        have hcm : ¬ ((c + m) % 2 = 0) := by omega
        simp [hne, hcm]; exact ih ((3 * (c + m) + 1) / 2) (3 * m) (by omega)
      · have hc1 : c % 2 = 1 := by omega
        simp [hc1]; exact ih ((3 * c + 1) / 2) (3 * m) (by omega)

/-- Exact state size invariant: `0 ≤ c < 2 * m` and `1 ≤ m` are preserved by every step. -/
theorem cutState_bounds (c m : Int) (bs : List Bool) (hc0 : 0 ≤ c) (hcm : c < 2 * m) (hm1 : 1 ≤ m) :
    0 ≤ (encodePrefix c m bs).2.1 ∧
    (encodePrefix c m bs).2.1 < 2 * (encodePrefix c m bs).2.2 ∧
    1 ≤ (encodePrefix c m bs).2.2 := by
  induction bs generalizing c m with
  | nil => exact ⟨hc0, hcm, hm1⟩
  | cons b bs ih =>
    cases b <;> simp only [encodePrefix, cutStep, Bool.false_eq_true, ↓reduceIte]
    · by_cases hv : c % 2 = 0
      · simp [hv]; exact ih (c / 2) m (by omega) (by omega) (by omega)
      · simp [hv]; exact ih ((3 * c + 1) / 2) (3 * m) (by omega) (by omega) (by omega)
    · by_cases hv : (c + m) % 2 = 0
      · simp [hv]; exact ih ((c + m) / 2) m (by omega) (by omega) (by omega)
      · simp [hv]; exact ih ((3 * (c + m) + 1) / 2) (3 * m) (by omega) (by omega) (by omega)

/-- State size specialization at `(c, m) = (0, 1)`: `0 ≤ C_i < 2 * M_i`. -/
theorem cutState_bounds_zero_one (bs : List Bool) :
    0 ≤ (encodePrefix 0 1 bs).2.1 ∧
    (encodePrefix 0 1 bs).2.1 < 2 * (encodePrefix 0 1 bs).2.2 :=
  let h := cutState_bounds 0 1 bs (by omega) (by omega) (by omega)
  ⟨h.1, h.2.1⟩

/-! ## 2. Exact reversal equivariance of simultaneous overlapping word counts on `List Bool` -/

/-- Complete overlapping window start indices `0, ..., n - ℓ` when `ℓ ≤ n` (empty if `n < ℓ`). -/
def windowStarts (n ℓ : Nat) : List Nat :=
  if ℓ ≤ n then List.range (n - ℓ + 1) else []

/-- Contiguous subword `xs[i : i + ℓ]` extracted as `(xs.drop i).take ℓ`. -/
def slice {α : Type} (xs : List α) (i ℓ : Nat) : List α :=
  (xs.drop i).take ℓ

/-- Overlapping complete-window count of word `u` in row `r`. -/
def wordWindowCount (r u : List Bool) : Nat :=
  (windowStarts r.length u.length).countP (fun i => slice r i u.length == u)

/-- Simultaneous aligned overlapping complete-window count of `(u, v)` in rows `(r, w)`. -/
def jointWindowCount (r w u v : List Bool) : Nat :=
  let ℓ := max u.length v.length
  let n := min r.length w.length
  (windowStarts n ℓ).countP (fun i =>
    slice r i u.length == u && slice w i v.length == v)

theorem slice_length {α : Type} (xs : List α) (i ℓ : Nat) (h : i + ℓ ≤ xs.length) :
    (slice xs i ℓ).length = ℓ := by
  simp [slice]
  omega

/-- Reversing a list reverses every complete internal window at the reflected index `n - ℓ - j`. -/
theorem slice_reverse {α : Type} (xs : List α) (j ℓ : Nat) (h : j + ℓ ≤ xs.length) :
    slice xs.reverse j ℓ = (slice xs (xs.length - ℓ - j) ℓ).reverse := by
  have hlen1 : (slice xs.reverse j ℓ).length = ℓ := by
    apply slice_length
    simp
    omega
  have hlen2 : (slice xs (xs.length - ℓ - j) ℓ).length = ℓ := by
    apply slice_length
    omega
  apply List.ext_getElem (by rw [List.length_reverse, hlen1, hlen2])
  intro k hk1 hk2
  have hk : k < ℓ := hlen1 ▸ hk1
  simp only [slice, List.getElem_take, List.getElem_drop, List.getElem_reverse,
    List.length_take, List.length_drop]
  congr 1
  omega

private theorem map_reflect_range (n : Nat) :
    (List.range n).map (fun j => n - 1 - j) = (List.range n).reverse := by
  apply List.ext_getElem
  · simp
  · intro k hk1 hk2
    simp

private theorem countP_range_congr_reflect (n : Nat) (p q : Nat → Bool)
    (h : ∀ j < n, p j = q (n - 1 - j)) :
    (List.range n).countP p = (List.range n).countP q := by
  have hrev : (List.range n).countP q = (List.range n).reverse.countP q := by
    rw [List.countP_reverse]
  rw [hrev, ← map_reflect_range n, List.countP_map]
  apply List.countP_congr
  intro j hj
  have hjlt : j < n := List.mem_range.mp hj
  simp [Function.comp, h j hjlt]

private theorem beq_reverse_iff (a u : List Bool) :
    (a.reverse == u) = (a == u.reverse) := by
  by_cases h : a = u.reverse
  · subst h
    simp
  · have h2 : a.reverse ≠ u := by
      intro heq
      apply h
      rw [← heq, List.reverse_reverse]
    simp [beq_eq_false_iff_ne.mpr h, beq_eq_false_iff_ne.mpr h2]

/-- Single-row reversal equivariance: overlapping counts of `u` in `r.reverse` equal
    overlapping counts of `u.reverse` in `r`. -/
theorem wordWindowCount_reverse (r u : List Bool) :
    wordWindowCount r.reverse u = wordWindowCount r u.reverse := by
  unfold wordWindowCount windowStarts
  simp only [List.length_reverse]
  by_cases hle : u.length ≤ r.length
  · simp only [hle, ↓reduceIte]
    apply countP_range_congr_reflect
    intro j hj
    have hbound : j + u.length ≤ r.length := by omega
    have idx_eq : r.length - u.length + 1 - 1 - j = r.length - u.length - j := by omega
    rw [idx_eq, slice_reverse r j u.length hbound, beq_reverse_iff]
  · simp [hle]

/-- Simultaneous two-row reversal equivariance: for equal-length rows `r, w` and equal-length
    words `u, v`, simultaneous overlapping counts in `(r.reverse, w.reverse)` equal simultaneous
    overlapping counts of `(u.reverse, v.reverse)` in `(r, w)`. -/
theorem jointWindowCount_reverse (r w u v : List Bool)
    (hrw : r.length = w.length) (huv : u.length = v.length) :
    jointWindowCount r.reverse w.reverse u v =
      jointWindowCount r w u.reverse v.reverse := by
  unfold jointWindowCount windowStarts
  simp only [List.length_reverse, ← hrw, ← huv, Nat.min_self, Nat.max_self]
  by_cases hle : u.length ≤ r.length
  · simp only [hle, ↓reduceIte]
    apply countP_range_congr_reflect
    intro j hj
    have hbound_r : j + u.length ≤ r.length := by omega
    have hbound_w : j + u.length ≤ w.length := by omega
    have idx_r : r.length - u.length + 1 - 1 - j = r.length - u.length - j := by omega
    have idx_w : w.length - u.length - j = r.length - u.length - j := by omega
    rw [idx_r, slice_reverse r j u.length hbound_r, slice_reverse w j u.length hbound_w, idx_w]
    rw [beq_reverse_iff, beq_reverse_iff]
  · simp [hle]

/-! ## 3. Equivalence of finite observed-window predicates with exhaustive brute-force counting -/

/-- All `2^ℓ` binary words of exact length `ℓ`. -/
def allWords : Nat → List (List Bool)
  | 0 => [[]]
  | k + 1 => (allWords k).map (false :: ·) ++ (allWords k).map (true :: ·)

theorem allWords_length (ℓ : Nat) : (allWords ℓ).length = 2 ^ ℓ := by
  induction ℓ with
  | zero => rfl
  | succ k ih =>
    simp [allWords, ih, Nat.pow_succ]
    omega

theorem mem_allWords_iff (ℓ : Nat) (v : List Bool) :
    v ∈ allWords ℓ ↔ v.length = ℓ := by
  induction ℓ generalizing v with
  | zero =>
    simp only [allWords, List.mem_singleton]
    cases v <;> simp
  | succ k ih =>
    cases v with
    | nil =>
      simp [allWords]
    | cons b bs =>
      cases b <;> simp [allWords, ih]

theorem pairwise_ne_allWords (ℓ : Nat) : List.Pairwise (· ≠ ·) (allWords ℓ) := by
  induction ℓ with
  | zero =>
    simp [allWords]
  | succ k ih =>
    simp only [allWords, List.pairwise_append]
    refine ⟨?_, ?_, ?_⟩
    · rw [List.pairwise_map]
      exact ih.imp (by intro a b hab h; exact hab (List.cons.inj h).2)
    · rw [List.pairwise_map]
      exact ih.imp (by intro a b hab h; exact hab (List.cons.inj h).2)
    · intro x hx y hy hxy
      rw [List.mem_map] at hx hy
      rcases hx with ⟨a, _, rfl⟩
      rcases hy with ⟨b, _, rfl⟩
      cases hxy

/-- Total deduplication on lists with decidable equality. -/
def dedupList {α : Type} [DecidableEq α] : List α → List α
  | [] => []
  | x :: xs =>
    let rest := dedupList xs
    if x ∈ rest then rest else x :: rest

theorem mem_dedupList {α : Type} [DecidableEq α] (xs : List α) (y : α) :
    y ∈ dedupList xs ↔ y ∈ xs := by
  induction xs generalizing y with
  | nil => simp [dedupList]
  | cons x xs ih =>
    simp only [dedupList, List.mem_cons]
    by_cases hx : x ∈ dedupList xs
    · simp only [hx, ↓reduceIte, ih y]
      have hx' : x ∈ xs := (ih x).mp hx
      exact ⟨fun h => Or.inr h, fun h => h.elim (fun hyx => hyx ▸ hx') id⟩
    · simp [hx, ih y]

theorem pairwise_ne_dedupList {α : Type} [DecidableEq α] (xs : List α) :
    List.Pairwise (· ≠ ·) (dedupList xs) := by
  induction xs with
  | nil => simp [dedupList]
  | cons x xs ih =>
    simp only [dedupList]
    by_cases hx : x ∈ dedupList xs
    · simp [hx, ih]
    · simp only [hx, ↓reduceIte, List.pairwise_cons]
      refine ⟨?_, ih⟩
      intro y hy hxy
      subst hxy
      exact hx hy

private def eraseFirst {α : Type} [DecidableEq α] (a : α) : List α → List α
  | [] => []
  | y :: ys => if y = a then ys else y :: eraseFirst a ys

private theorem eraseFirst_length_of_mem {α : Type} [DecidableEq α] {a : α} {A : List α}
    (h : a ∈ A) : (eraseFirst a A).length + 1 = A.length := by
  induction A with
  | nil => cases h
  | cons y ys ih =>
    simp only [eraseFirst]
    by_cases hya : y = a
    · simp [hya]
    · simp only [hya, ↓reduceIte, List.length_cons]
      rw [List.mem_cons] at h
      rcases h with rfl | hmem
      · exact False.elim (hya rfl)
      · have hlen := ih hmem
        omega

private theorem mem_eraseFirst_of_ne {α : Type} [DecidableEq α] {a z : α} {A : List α}
    (hne : z ≠ a) : z ∈ eraseFirst a A ↔ z ∈ A := by
  induction A with
  | nil => simp [eraseFirst]
  | cons y ys ih =>
    simp only [eraseFirst]
    by_cases hya : y = a
    · subst hya
      simp [hne]
    · simp [hya, ih]

private theorem mem_of_mem_eraseFirst {α : Type} [DecidableEq α] {a z : α} {A : List α}
    (h : z ∈ eraseFirst a A) : z ∈ A := by
  induction A with
  | nil => cases h
  | cons y ys ih =>
    simp only [eraseFirst] at h
    by_cases hya : y = a
    · subst hya
      simp only [↓reduceIte] at h
      exact List.mem_cons_of_mem y h
    · simp only [hya, ↓reduceIte, List.mem_cons] at h
      rcases h with rfl | hrest
      · exact List.mem_cons_self
      · exact List.mem_cons_of_mem y (ih hrest)

private theorem pairwise_ne_eraseFirst {α : Type} [DecidableEq α] (a : α) {A : List α}
    (hA : List.Pairwise (· ≠ ·) A) : List.Pairwise (· ≠ ·) (eraseFirst a A) := by
  induction A with
  | nil => simp [eraseFirst]
  | cons y ys ih =>
    rw [List.pairwise_cons] at hA
    simp only [eraseFirst]
    by_cases hya : y = a
    · subst hya
      simp [hA.2]
    · simp only [hya, ↓reduceIte, List.pairwise_cons]
      exact ⟨fun z hz => hA.1 z (mem_of_mem_eraseFirst hz), ih hA.2⟩

private theorem not_mem_eraseFirst {α : Type} [DecidableEq α] {a : α} {A : List α}
    (hA : List.Pairwise (· ≠ ·) A) : a ∉ eraseFirst a A := by
  induction A with
  | nil => simp [eraseFirst]
  | cons y ys ih =>
    rw [List.pairwise_cons] at hA
    simp only [eraseFirst]
    by_cases hya : y = a
    · subst hya
      simp only [↓reduceIte]
      intro hmem
      exact hA.1 y hmem rfl
    · simp only [hya, ↓reduceIte, List.mem_cons, not_or]
      exact ⟨fun h => hya h.symm, ih hA.2⟩

/-- Finite pigeonhole equivalence for duplicate-free subsets of a duplicate-free universe `A`. -/
theorem nodup_subset_missing_iff_length_lt {α : Type} [DecidableEq α]
    (L A : List α) (hL : List.Pairwise (· ≠ ·) L) (hA : List.Pairwise (· ≠ ·) A)
    (hsub : ∀ x ∈ L, x ∈ A) :
    L.length ≤ A.length ∧ ((∃ y ∈ A, y ∉ L) ↔ L.length < A.length) := by
  induction L generalizing A with
  | nil =>
    simp only [List.length_nil, Nat.zero_le, List.not_mem_nil, not_false_eq_true, and_true,
      true_and]
    cases A <;> simp
  | cons x xs ih =>
    rw [List.pairwise_cons] at hL
    have hxA : x ∈ A := hsub x List.mem_cons_self
    have hlenA : (eraseFirst x A).length + 1 = A.length := eraseFirst_length_of_mem hxA
    have hA' : List.Pairwise (· ≠ ·) (eraseFirst x A) := pairwise_ne_eraseFirst x hA
    have hsub' : ∀ z ∈ xs, z ∈ eraseFirst x A := by
      intro z hz
      have hzx : z ≠ x := fun h => hL.1 z hz h.symm
      exact (mem_eraseFirst_of_ne hzx).mpr (hsub z (List.mem_cons_of_mem x hz))
    obtain ⟨hle', hiff'⟩ := ih (eraseFirst x A) hL.2 hA' hsub'
    refine ⟨by simp; omega, ?_⟩
    have hex : (∃ y ∈ A, y ∉ x :: xs) ↔ (∃ y ∈ eraseFirst x A, y ∉ xs) := by
      constructor
      · rintro ⟨y, hyA, hyL⟩
        rw [List.mem_cons, not_or] at hyL
        exact ⟨y, (mem_eraseFirst_of_ne hyL.1).mpr hyA, hyL.2⟩
      · rintro ⟨y, hyE, hyxs⟩
        have hyx : y ≠ x := fun h => not_mem_eraseFirst hA (h ▸ hyE)
        refine ⟨y, mem_of_mem_eraseFirst hyE, ?_⟩
        rw [List.mem_cons, not_or]
        exact ⟨hyx, hyxs⟩
    rw [hex, hiff']
    simp
    omega

/-- Distinct length-`ℓ` words observed in `r`. -/
def observedWords (r : List Bool) (ℓ : Nat) : List (List Bool) :=
  dedupList ((windowStarts r.length ℓ).map (fun i => slice r i ℓ))

/-- Distinct aligned length-`ℓ` word pairs `(u, v)` observed in `(w, e)`. -/
def observedPairs (w e : List Bool) (ℓ : Nat) : List (List Bool × List Bool) :=
  dedupList ((windowStarts (min w.length e.length) ℓ).map (fun i =>
    (slice w i ℓ, slice e i ℓ)))

/-- Distinct length-`ℓ` words `v` observed in `e` paired simultaneously with `u` in `w`. -/
def observedPartners (w e : List Bool) (ℓ : Nat) (u : List Bool) : List (List Bool) :=
  dedupList (((windowStarts (min w.length e.length) ℓ).filter (fun i =>
    slice w i ℓ == u)).map (fun i => slice e i ℓ))

/-- Cleared-denominator marginal discrepancy inequality at word `v`, width `ℓ`, level `j`:
    `|2^ℓ * j * c_E(v) - j * n_win| ≤ 2^ℓ * n_win`. -/
def marginalInequality (e v : List Bool) (ℓ j : Nat) : Bool :=
  let nWin := e.length - ℓ + 1
  let lhs := Int.natAbs
    (((2 ^ ℓ * j * wordWindowCount e v : Nat) : Int) - ((j * nWin : Nat) : Int))
  decide (lhs ≤ 2 ^ ℓ * nWin)

/-- Cleared-denominator joint discrepancy inequality at `(u, v)`, width `ℓ`, level `j`:
    `|2^ℓ * j * c_{W,E}(u, v) - j * c_W(u)| ≤ 2^ℓ * n_win`. -/
def jointInequality (w e u v : List Bool) (ℓ j : Nat) : Bool :=
  let nWin := min w.length e.length - ℓ + 1
  let lhs := Int.natAbs
    (((2 ^ ℓ * j * jointWindowCount w e u v : Nat) : Int) -
      ((j * wordWindowCount w u : Nat) : Int))
  decide (lhs ≤ 2 ^ ℓ * nWin)

/-- Exhaustive brute-force marginal test over all `2^ℓ` words of length `ℓ`. -/
def bruteForceMarginalOk (e : List Bool) (ℓ j : Nat) : Bool :=
  (allWords ℓ).all (fun v => marginalInequality e v ℓ j)

/-- Exhaustive brute-force joint test over all `4^ℓ` pairs `(u, v)` of length `ℓ`. -/
def bruteForceJointOk (w e : List Bool) (ℓ j : Nat) : Bool :=
  (allWords ℓ).all (fun u => (allWords ℓ).all (fun v => jointInequality w e u v ℓ j))

/-- Fast observed-window marginal test (`c2_reference.passes_complete_block_tests` marginal leg). -/
def observedMarginalOk (e : List Bool) (ℓ j : Nat) : Bool :=
  let obsE := observedWords e ℓ
  obsE.all (fun v => marginalInequality e v ℓ j) &&
    (decide (¬ (obsE.length < 2 ^ ℓ)) || decide (j ≤ 2 ^ ℓ))

/-- Fast observed-window joint test (`c2_reference.passes_complete_block_tests` joint leg). -/
def observedJointOk (w e : List Bool) (ℓ j : Nat) : Bool :=
  let nWin := min w.length e.length - ℓ + 1
  let obsW := observedWords w ℓ
  let obsWE := observedPairs w e ℓ
  obsWE.all (fun p => jointInequality w e p.1 p.2 ℓ j) &&
    obsW.all (fun u =>
      decide (¬ ((observedPartners w e ℓ u).length < 2 ^ ℓ)) ||
        decide (j * wordWindowCount w u ≤ 2 ^ ℓ * nWin))

/-- Complete-block brute-force test across all widths `1 ≤ ℓ ≤ j` (`2 ≤ j ≤ M`),
    matching `c2_oracle.brute_force_passes_tests`. -/
def bruteForceBlockPasses (w e : List Bool) (j : Nat) : Bool :=
  let mLen := min w.length e.length
  decide (2 ≤ j ∧ j ≤ mLen) &&
    ((List.range j).map (· + 1)).all (fun ℓ =>
      bruteForceMarginalOk e ℓ j && bruteForceJointOk w e ℓ j)

/-- Complete-block observed-window test across all widths `1 ≤ ℓ ≤ j` (`2 ≤ j ≤ M`),
    matching `c2_reference.passes_complete_block_tests`. -/
def observedBlockPasses (w e : List Bool) (j : Nat) : Bool :=
  let mLen := min w.length e.length
  decide (2 ≤ j ∧ j ≤ mLen) &&
    ((List.range j).map (· + 1)).all (fun ℓ =>
      observedMarginalOk e ℓ j && observedJointOk w e ℓ j)

private theorem mem_windowStarts_bound {n ℓ i : Nat} (hi : i ∈ windowStarts n ℓ) :
    ℓ ≤ n ∧ i + ℓ ≤ n := by
  unfold windowStarts at hi
  by_cases hle : ℓ ≤ n
  · simp only [hle, ↓reduceIte, List.mem_range] at hi
    exact ⟨hle, by omega⟩
  · simp [hle] at hi

private theorem mem_observedWords_iff (r : List Bool) (ℓ : Nat) (v : List Bool) :
    v ∈ observedWords r ℓ ↔ v.length = ℓ ∧ 0 < wordWindowCount r v := by
  unfold observedWords wordWindowCount
  rw [mem_dedupList, List.mem_map]
  constructor
  · rintro ⟨i, hi, rfl⟩
    obtain ⟨_, hib⟩ := mem_windowStarts_bound hi
    have hlen : (slice r i ℓ).length = ℓ := slice_length r i ℓ hib
    refine ⟨hlen, ?_⟩
    rw [hlen, List.countP_pos_iff]
    exact ⟨i, hi, by simp⟩
  · rintro ⟨hlen, hpos⟩
    rw [List.countP_pos_iff] at hpos
    rcases hpos with ⟨i, hi, hbeq⟩
    rw [hlen] at hi hbeq
    have heq : slice r i ℓ = v := beq_iff_eq.mp hbeq
    exact ⟨i, hi, heq⟩

private theorem mem_observedPairs_iff (w e : List Bool) (ℓ : Nat)
    (hwe : w.length = e.length) (u v : List Bool) :
    (u, v) ∈ observedPairs w e ℓ ↔
      u.length = ℓ ∧ v.length = ℓ ∧ 0 < jointWindowCount w e u v := by
  unfold observedPairs jointWindowCount
  rw [mem_dedupList, List.mem_map]
  constructor
  · rintro ⟨i, hi, hpair⟩
    have h1 : slice w i ℓ = u := congrArg Prod.fst hpair
    have h2 : slice e i ℓ = v := congrArg Prod.snd hpair
    obtain ⟨_, hib⟩ := mem_windowStarts_bound hi
    have hu : u.length = ℓ := by rw [← h1]; exact slice_length w i ℓ (by omega)
    have hv : v.length = ℓ := by rw [← h2]; exact slice_length e i ℓ (by omega)
    refine ⟨hu, hv, ?_⟩
    rw [hu, hv, Nat.max_self, List.countP_pos_iff]
    exact ⟨i, hi, by simp [h1, h2]⟩
  · rintro ⟨hu, hv, hpos⟩
    rw [hu, hv, Nat.max_self, List.countP_pos_iff] at hpos
    rcases hpos with ⟨i, hi, hboth⟩
    rw [Bool.and_eq_true] at hboth
    exact ⟨i, hi, Prod.ext (beq_iff_eq.mp hboth.1) (beq_iff_eq.mp hboth.2)⟩

private theorem mem_observedPartners_iff (w e : List Bool) (ℓ : Nat)
    (hwe : w.length = e.length) (u v : List Bool) (hu : u.length = ℓ) :
    v ∈ observedPartners w e ℓ u ↔ v.length = ℓ ∧ 0 < jointWindowCount w e u v := by
  unfold observedPartners jointWindowCount
  rw [mem_dedupList, List.mem_map]
  constructor
  · rintro ⟨i, hif, rfl⟩
    rw [List.mem_filter] at hif
    obtain ⟨_, hib⟩ := mem_windowStarts_bound hif.1
    have hv : (slice e i ℓ).length = ℓ := slice_length e i ℓ (by omega)
    refine ⟨hv, ?_⟩
    rw [hu, hv, Nat.max_self, List.countP_pos_iff]
    exact ⟨i, hif.1, by simp [hif.2]⟩
  · rintro ⟨hv, hpos⟩
    rw [hu, hv, Nat.max_self, List.countP_pos_iff] at hpos
    rcases hpos with ⟨i, hi, hboth⟩
    rw [Bool.and_eq_true] at hboth
    refine ⟨i, List.mem_filter.mpr ⟨hi, hboth.1⟩, beq_iff_eq.mp hboth.2⟩

private theorem jointWindowCount_eq_zero_of_wordWindowCount_eq_zero
    (w e u v : List Bool) (hwe : w.length = e.length) (huv : u.length = v.length)
    (hz : wordWindowCount w u = 0) :
    jointWindowCount w e u v = 0 := by
  apply Nat.eq_zero_of_not_pos
  intro hpos
  unfold jointWindowCount at hpos
  rw [← huv, ← hwe, Nat.max_self, Nat.min_self, List.countP_pos_iff] at hpos
  rcases hpos with ⟨i, hi, hboth⟩
  rw [Bool.and_eq_true] at hboth
  have hpos_w : 0 < wordWindowCount w u := by
    unfold wordWindowCount
    rw [List.countP_pos_iff]
    exact ⟨i, hi, hboth.1⟩
  omega

private theorem natAbs_zero_sub_natCast (k : Nat) :
    Int.natAbs (((0 : Nat) : Int) - ((k : Nat) : Int)) = k := by
  omega

/-- Per-width marginal equivalence: the `O(M)`-word observed-window marginal test agrees
    identically with the `2^ℓ`-word brute-force marginal test for every width `ℓ`. -/
theorem observedMarginalOk_eq_bruteForceMarginalOk (e : List Bool) (ℓ j : Nat) :
    observedMarginalOk e ℓ j = bruteForceMarginalOk e ℓ j := by
  apply Bool.eq_iff_iff.mpr
  unfold observedMarginalOk bruteForceMarginalOk
  simp only [Bool.and_eq_true, Bool.or_eq_true, List.all_eq_true, decide_eq_true_eq]
  have hsub : ∀ v ∈ observedWords e ℓ, v ∈ allWords ℓ := by
    intro v hv
    exact (mem_allWords_iff ℓ v).mpr ((mem_observedWords_iff e ℓ v).mp hv).1
  obtain ⟨_, hmiss⟩ := nodup_subset_missing_iff_length_lt
    (observedWords e ℓ) (allWords ℓ) (pairwise_ne_dedupList _) (pairwise_ne_allWords ℓ) hsub
  rw [allWords_length] at hmiss
  have hnWin_pos : 0 < e.length - ℓ + 1 := by omega
  constructor
  · rintro ⟨hobs, habs⟩ v hvAll
    by_cases hv : v ∈ observedWords e ℓ
    · exact hobs v hv
    · have hex : ∃ y ∈ allWords ℓ, y ∉ observedWords e ℓ := ⟨v, hvAll, hv⟩
      have hlt : (observedWords e ℓ).length < 2 ^ ℓ := hmiss.mp hex
      have hjle : j ≤ 2 ^ ℓ := habs.resolve_left (fun hnot => hnot hlt)
      have hvlen : v.length = ℓ := (mem_allWords_iff ℓ v).mp hvAll
      have hcnt0 : wordWindowCount e v = 0 := by
        apply Nat.eq_zero_of_not_pos
        intro hpos
        exact hv ((mem_observedWords_iff e ℓ v).mpr ⟨hvlen, hpos⟩)
      unfold marginalInequality
      simp only [hcnt0, Nat.mul_zero, natAbs_zero_sub_natCast, decide_eq_true_eq]
      exact Nat.mul_le_mul_right (e.length - ℓ + 1) hjle
  · intro hall
    refine ⟨fun v hv => hall v (hsub v hv), ?_⟩
    by_cases hlt : (observedWords e ℓ).length < 2 ^ ℓ
    · right
      rcases hmiss.mpr hlt with ⟨v, hvAll, hvNot⟩
      have hvlen : v.length = ℓ := (mem_allWords_iff ℓ v).mp hvAll
      have hcnt0 : wordWindowCount e v = 0 := by
        apply Nat.eq_zero_of_not_pos
        intro hpos
        exact hvNot ((mem_observedWords_iff e ℓ v).mpr ⟨hvlen, hpos⟩)
      have hvOk := hall v hvAll
      unfold marginalInequality at hvOk
      simp only [hcnt0, Nat.mul_zero, natAbs_zero_sub_natCast, decide_eq_true_eq] at hvOk
      exact Nat.le_of_mul_le_mul_right hvOk hnWin_pos
    · left; exact hlt

/-- Per-width joint equivalence: the `O(M)`-pair observed-window joint test agrees identically
    with the `4^ℓ`-pair brute-force joint test whenever `w.length = e.length`. -/
theorem observedJointOk_eq_bruteForceJointOk (w e : List Bool) (ℓ j : Nat)
    (hwe : w.length = e.length) :
    observedJointOk w e ℓ j = bruteForceJointOk w e ℓ j := by
  apply Bool.eq_iff_iff.mpr
  unfold observedJointOk bruteForceJointOk
  simp only [Bool.and_eq_true, Bool.or_eq_true, List.all_eq_true, decide_eq_true_eq]
  constructor
  · rintro ⟨hpairs, hpart⟩ u huAll v hvAll
    have hulen : u.length = ℓ := (mem_allWords_iff ℓ u).mp huAll
    have hvlen : v.length = ℓ := (mem_allWords_iff ℓ v).mp hvAll
    by_cases huObs : u ∈ observedWords w ℓ
    · by_cases hpObs : (u, v) ∈ observedPairs w e ℓ
      · exact hpairs (u, v) hpObs
      · have hcnt0 : jointWindowCount w e u v = 0 := by
          apply Nat.eq_zero_of_not_pos
          intro hpos
          exact hpObs ((mem_observedPairs_iff w e ℓ hwe u v).mpr ⟨hulen, hvlen, hpos⟩)
        have hvNotPart : v ∉ observedPartners w e ℓ u := by
          intro hvP
          have hpos := ((mem_observedPartners_iff w e ℓ hwe u v hulen).mp hvP).2
          omega
        have hsubP : ∀ y ∈ observedPartners w e ℓ u, y ∈ allWords ℓ := by
          intro y hy
          exact (mem_allWords_iff ℓ y).mpr
            ((mem_observedPartners_iff w e ℓ hwe u y hulen).mp hy).1
        obtain ⟨_, hmissP⟩ := nodup_subset_missing_iff_length_lt
          (observedPartners w e ℓ u) (allWords ℓ) (pairwise_ne_dedupList _)
          (pairwise_ne_allWords ℓ) hsubP
        rw [allWords_length] at hmissP
        have hltP : (observedPartners w e ℓ u).length < 2 ^ ℓ :=
          hmissP.mp ⟨v, hvAll, hvNotPart⟩
        have hbound := (hpart u huObs).resolve_left (fun hnot => hnot hltP)
        unfold jointInequality
        simp only [hcnt0, Nat.mul_zero, natAbs_zero_sub_natCast, decide_eq_true_eq]
        exact hbound
    · have hwu0 : wordWindowCount w u = 0 := by
        apply Nat.eq_zero_of_not_pos
        intro hpos
        exact huObs ((mem_observedWords_iff w ℓ u).mpr ⟨hulen, hpos⟩)
      have hj0 : jointWindowCount w e u v = 0 :=
        jointWindowCount_eq_zero_of_wordWindowCount_eq_zero w e u v hwe
          (by rw [hulen, hvlen]) hwu0
      unfold jointInequality
      simp [hwu0, hj0]
  · intro hall
    refine ⟨?_, ?_⟩
    · intro p hp
      obtain ⟨hu, hv, _⟩ := (mem_observedPairs_iff w e ℓ hwe p.1 p.2).mp hp
      exact hall p.1 ((mem_allWords_iff ℓ p.1).mpr hu) p.2 ((mem_allWords_iff ℓ p.2).mpr hv)
    · intro u huObs
      have hulen : u.length = ℓ := ((mem_observedWords_iff w ℓ u).mp huObs).1
      have huAll : u ∈ allWords ℓ := (mem_allWords_iff ℓ u).mpr hulen
      by_cases hltP : (observedPartners w e ℓ u).length < 2 ^ ℓ
      · right
        have hsubP : ∀ y ∈ observedPartners w e ℓ u, y ∈ allWords ℓ := by
          intro y hy
          exact (mem_allWords_iff ℓ y).mpr
            ((mem_observedPartners_iff w e ℓ hwe u y hulen).mp hy).1
        obtain ⟨_, hmissP⟩ := nodup_subset_missing_iff_length_lt
          (observedPartners w e ℓ u) (allWords ℓ) (pairwise_ne_dedupList _)
          (pairwise_ne_allWords ℓ) hsubP
        rw [allWords_length] at hmissP
        rcases hmissP.mpr hltP with ⟨v, hvAll, hvNotP⟩
        have hvlen : v.length = ℓ := (mem_allWords_iff ℓ v).mp hvAll
        have hj0 : jointWindowCount w e u v = 0 := by
          apply Nat.eq_zero_of_not_pos
          intro hpos
          exact hvNotP ((mem_observedPartners_iff w e ℓ hwe u v hulen).mpr ⟨hvlen, hpos⟩)
        have hvOk := hall u huAll v hvAll
        unfold jointInequality at hvOk
        simp only [hj0, Nat.mul_zero, natAbs_zero_sub_natCast, decide_eq_true_eq] at hvOk
        exact hvOk
      · left; exact hltP

/-- Universal `Prop` characterization of `observedMarginalOk`: passes iff every length-`ℓ`
    word `v : List Bool` satisfies the cleared-denominator marginal tolerance inequality. -/
theorem observedMarginalOk_iff_forall (e : List Bool) (ℓ j : Nat) :
    observedMarginalOk e ℓ j = true ↔
      ∀ v : List Bool, v.length = ℓ → marginalInequality e v ℓ j = true := by
  rw [observedMarginalOk_eq_bruteForceMarginalOk e ℓ j]
  unfold bruteForceMarginalOk
  rw [List.all_eq_true]
  constructor
  · intro h v hv; exact h v ((mem_allWords_iff ℓ v).mpr hv)
  · intro h v hv; exact h v ((mem_allWords_iff ℓ v).mp hv)

/-- Universal `Prop` characterization of `observedJointOk`: passes iff every pair of length-`ℓ`
    words `u, v : List Bool` satisfies the cleared-denominator joint tolerance inequality. -/
theorem observedJointOk_iff_forall (w e : List Bool) (ℓ j : Nat)
    (hwe : w.length = e.length) :
    observedJointOk w e ℓ j = true ↔
      ∀ u v : List Bool, u.length = ℓ → v.length = ℓ → jointInequality w e u v ℓ j = true := by
  rw [observedJointOk_eq_bruteForceJointOk w e ℓ j hwe]
  unfold bruteForceJointOk
  simp only [List.all_eq_true, mem_allWords_iff]
  exact ⟨fun h u v hu hv => h u hu v hv, fun h u hu v hv => h u v hu hv⟩

/-- Full multi-width equivalence: across all widths `1 ≤ ℓ ≤ j` on equal-length candidate rows
    `(w, e)`, the fast observed-window block check (`c2_reference.passes_complete_block_tests`)
    is Boolean-identical to the exhaustive brute-force check (`c2_oracle.brute_force_passes_tests`). -/
theorem observedBlockPasses_eq_bruteForceBlockPasses (w e : List Bool) (j : Nat)
    (hwe : w.length = e.length) :
    observedBlockPasses w e j = bruteForceBlockPasses w e j := by
  unfold observedBlockPasses bruteForceBlockPasses
  simp only [← hwe, Nat.min_self]
  by_cases hj : 2 ≤ j ∧ j ≤ w.length
  · rw [decide_eq_true hj]
    simp only [Bool.true_and]
    apply Bool.eq_iff_iff.mpr
    simp only [List.all_eq_true, List.mem_map, List.mem_range]
    constructor
    · intro h ℓ hmem
      rcases hmem with ⟨k, hk, rfl⟩
      rw [← observedMarginalOk_eq_bruteForceMarginalOk e (k + 1) j,
          ← observedJointOk_eq_bruteForceJointOk w e (k + 1) j hwe]
      exact h (k + 1) ⟨k, hk, rfl⟩
    · intro h ℓ hmem
      rcases hmem with ⟨k, hk, rfl⟩
      rw [observedMarginalOk_eq_bruteForceMarginalOk e (k + 1) j,
          observedJointOk_eq_bruteForceJointOk w e (k + 1) j hwe]
      exact h (k + 1) ⟨k, hk, rfl⟩
  · rw [decide_eq_false hj]
    simp only [Bool.false_and]

end NormalityChecker.Phase91CollatzCut
