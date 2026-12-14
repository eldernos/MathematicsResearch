import Five
import Mathlib.NumberTheory.TsumDivisorsAntidiagonal

/-! Local factors of the actual signed and unsigned Lambert expansions. -/
namespace Five
open Finset ArithmeticFunction
noncomputable section
open scoped Classical

def plus : Case → Bool
  | .plus | .plusStar => true
  | _ => false

def restrictIndex : Case → ℕ → Prop
  | .star | .plusStar => Squarefree
  | .odd => fun n => ¬ 2 ∣ n
  | _ => fun _ => True

def weight (s : Case) : ArithmeticFunction ℤ :=
  ⟨fun n => if n=0 then 0 else if restrictIndex s n then 1 else 0, by simp⟩

def sign (s : Case) : ArithmeticFunction ℤ :=
  ⟨fun n => if n=0 then 0 else if plus s = true ∧ 2 ∣ n then -1 else 1,by simp⟩

theorem hweight (s : Case) : (weight s).IsMultiplicative := by
  constructor
  · cases s <;> norm_num [weight,restrictIndex]
  intro m n hc
  by_cases hm : m=0
  · simp [hm]
  by_cases hn : n=0
  · simp [hn]
  cases s with
  | ordinary | plus => simp [weight,restrictIndex,hm,hn]
  | odd =>
    simp only [weight,ArithmeticFunction.coe_mk,mul_eq_zero,hm,hn,or_self,↓reduceIte,restrictIndex,
      Nat.prime_two.dvd_mul]
    by_cases h : 2 ∣ m <;> by_cases i : 2 ∣ n <;> simp only [h,i] <;> norm_num
  | star | plusStar =>
    by_cases h : Squarefree m <;> by_cases i : Squarefree n <;>
      simp [weight,restrictIndex,hm,hn,Nat.squarefree_mul hc,h,i]

theorem hsign (s : Case) : (sign s).IsMultiplicative := by
  constructor
  · simp [sign]
  intro m n hc
  by_cases hm : m=0
  · simp [hm]
  by_cases hn : n=0
  · simp [hn]
  have he : ¬ (2 ∣ m ∧ 2 ∣ n) := fun h =>
    Nat.prime_two.not_dvd_one (hc.gcd_eq_one ▸ Nat.dvd_gcd h.1 h.2)
  simp only [sign, ArithmeticFunction.coe_mk, mul_eq_zero,hm,hn,or_self,
    ↓reduceIte,Nat.prime_two.dvd_mul]
  split_ifs <;> norm_num <;> tauto

def divCoeff (s : Case) := weight s * sign s

theorem sign_pow (s : Case) {p : ℕ} (hp : p.Prime) (v : ℕ) :
    sign s (p^v) = if plus s = true ∧ p=2 ∧ v≠0 then -1 else 1 := by
  have h : 2 ∣ p^v ↔ p=2 ∧ v≠0 := by
    constructor
    · intro hd
      refine ⟨(hp.dvd_iff_eq (by decide)).mp (Nat.prime_two.dvd_of_dvd_pow hd), ?_⟩
      rintro rfl
      exact Nat.prime_two.not_dvd_one hd
    · rintro ⟨rfl,hv⟩
      exact dvd_pow_self _ hv
  simp only [sign,ArithmeticFunction.coe_mk,pow_ne_zero v hp.ne_zero,↓reduceIte,h]

theorem weight_pow (s : Case) {p : ℕ} (hp : p.Prime) (v : ℕ) :
    weight s (p^v) =
      match s with
      | .odd => if p=2 ∧ v≠0 then 0 else 1
      | .star | .plusStar => if v ≤ 1 then 1 else 0
      | _ => 1 := by
  have h : 2 ∣ p^v ↔ p=2 ∧ v≠0 := by
    constructor
    · intro hd
      refine ⟨(hp.dvd_iff_eq (by decide)).mp (Nat.prime_two.dvd_of_dvd_pow hd), ?_⟩
      rintro rfl
      exact Nat.prime_two.not_dvd_one hd
    · rintro ⟨rfl,hv⟩
      exact dvd_pow_self _ hv
  have hs : Squarefree (p^v) ↔ v ≤ 1 := by
    by_cases hv : v=0
    · simp [hv]
    rw [Nat.squarefree_pow_iff hp.ne_one hv]
    simp only [hp.squarefree, true_and]
    omega
  cases s <;> simp only [weight,ArithmeticFunction.coe_mk,pow_ne_zero v hp.ne_zero,
    ↓reduceIte,restrictIndex,h,hs]
  split_ifs <;> simp_all

theorem local_factor (s : Case) {p : ℕ} (hp : p.Prime) (v : ℕ) :
    divCoeff s (p^v) = localValue s p v := by
  have h : divCoeff s (p^v) =
      ∑ i ∈ range (v+1), weight s (p^i) * sign s (p^(v-i)) := by
    rw [divCoeff,ArithmeticFunction.mul_apply,
      Nat.sum_divisorsAntidiagonal (fun i j => weight s i * sign s j),
      Nat.sum_divisors_prime_pow hp]
    apply sum_congr rfl
    intro i hi
    rw [Nat.pow_div (by simpa using hi : i ≤ v) hp.pos]
  rw [h]
  simp only [weight_pow _ hp, sign_pow _ hp]
  by_cases h2 : p=2
  · subst p
    cases s with
    | ordinary => simp [plus,localValue,H]
    | odd =>
      rw [sum_range_succ']
      simp [plus,localValue,H]
    | plus =>
      rw [sum_range_succ]
      simp only [plus, localValue, H, mem_singleton, true_and, ↓reduceIte, one_mul,
        Nat.sub_self, ne_eq, not_true_eq_false]
      have ht : (∑ i ∈ range v, if ¬v-i=0 then (-1:ℤ) else 1) = ∑ _i ∈ range v, (-1:ℤ) := by
        apply sum_congr rfl
        intro i hi
        have hlt := mem_range.mp hi
        simp [show v-i≠0 by omega]
      rw [ht]
      simp
      ring
    | star | plusStar =>
      cases v with
      | zero => rw [sum_range_one]; simp [plus,localValue,H]
      | succ v =>
        rw [sum_range_succ',sum_range_succ']
        cases v <;> norm_num [plus,localValue,H]
  · cases s with
    | ordinary | odd | plus => simp [plus,localValue,G,h2]
    | star | plusStar =>
      cases v with
      | zero => rw [sum_range_one]; simp [plus,localValue,G,h2]
      | succ v =>
        rw [sum_range_succ',sum_range_succ']
        norm_num [plus,localValue,G,h2]

theorem coefficient_identity (s : Case) {n : ℕ} (hn : n ≠ 0) :
    divCoeff s n = (raw s).coeff n := by
  have hm : (divCoeff s).IsMultiplicative := (hweight s).mul (hsign s)
  rw [ArithmeticFunction.IsMultiplicative.multiplicative_factorization _ hm hn, Finsupp.prod,
    coefficients,Finset.sdiff_singleton_eq_erase]
  have hp (p : ℕ) (h : p ∈ n.factorization.support) : p.Prime :=
    Nat.prime_of_mem_primeFactors (by rwa [← Nat.support_factorization])
  have rest : (∏ p ∈ n.factorization.support.erase 2, divCoeff s (p^n.factorization p)) =
      ∏ p ∈ n.factorization.support.erase 2, G s (n.factorization p) := by
    apply prod_congr rfl
    intro p h
    obtain ⟨h2,hh⟩ := mem_erase.mp h
    rw [local_factor s (hp p hh)]
    simp [localValue,h2]
  by_cases h2 : 2 ∈ n.factorization.support
  · rw [← mul_prod_erase _ _ h2,rest,local_factor s Nat.prime_two]
    simp [localValue]
  · have hv : n.factorization 2 = 0 := by simpa only [Finsupp.mem_support_iff,not_not] using h2
    rw [hv,H0,one_mul,← rest,erase_eq_of_notMem h2]

#print axioms coefficient_identity
end
end Five
