module

public import NormalityChecker.AlternateBaseCoverage
public import NormalityChecker.DiscoveryIntegration
public import NormalityChecker.MaskedDiscrepancy
import all NormalityChecker.SimpleNormalityKernel
import all NormalityChecker.OrbitSum
import Mathlib.Analysis.Fourier.ZMod

/-! Uniform components of the greedy radix orbit of a Stoneham series. -/
@[expose] public section

open Filter Finset
open scoped Topology ComplexConjugate

namespace NormalityChecker.CrossRadixStoneham

open DiscoveryIntegration

private noncomputable def twistedSum {Q : ℕ} [NeZero Q] (B : ℕ) (z : ℂ) (x : ZMod Q) : ℂ :=
  ∑ i ∈ range (orderOf (B:ZMod Q)), z^i * ZMod.stdAddChar ((B:ZMod Q)^i*x)

private theorem twisted_energy {Q : ℕ} [NeZero Q] (B : ℕ) {z : ℂ} (hz : ‖z‖=1) :
    ∑ x : ZMod Q, ‖twistedSum B z x‖^2 = (Q:ℝ)*orderOf (B:ZMod Q) := by
  classical
  let P := orderOf (B:ZMod Q)
  have orth (x : ZMod Q) : ∑ y : ZMod Q, ZMod.stdAddChar (x*y) = if x=0 then (Q:ℂ) else 0 := by
    split_ifs with h
    · simp [h,ZMod.card]
    · exact AddChar.sum_eq_zero_of_ne_one (ZMod.isPrimitive_stdAddChar Q h)
  have conjχ (x : ZMod Q) : conj (ZMod.stdAddChar x) = ZMod.stdAddChar (-x) := by
    rw [ZMod.stdAddChar_apply, ← Circle.coe_inv_eq_conj, ← AddChar.map_neg_eq_inv]; rfl
  have expand (x : ZMod Q) : twistedSum B z x * conj (twistedSum B z x) =
      ∑ i ∈ range P, ∑ j ∈ range P,
        (z^i*conj (z^j))*ZMod.stdAddChar (((B:ZMod Q)^i-(B:ZMod Q)^j)*x) := by
    unfold twistedSum
    rw [map_sum,sum_mul]
    apply sum_congr rfl
    intro i _
    rw [mul_sum]
    apply sum_congr rfl
    intro j _
    rw [map_mul (starRingEnd ℂ),conjχ,sub_mul,sub_eq_add_neg,AddChar.map_add_eq_mul]
    ring
  have row (i : ℕ) (hi : i∈range P) :
      ∑ j ∈ range P, (z^i*conj (z^j)) * (∑ x : ZMod Q,
        ZMod.stdAddChar (((B:ZMod Q)^i-(B:ZMod Q)^j)*x)) = Q := by
    have eqn (j : ℕ) (hj : j∈range P) : (B:ZMod Q)^i = (B:ZMod Q)^j ↔ j=i :=
      ⟨fun e => (pow_injOn_Iio_orderOf (mem_range.mp hi) (mem_range.mp hj) e).symm, fun e => by rw [e]⟩
    simp_rw [orth,sub_eq_zero,mul_ite,mul_zero]
    rw [sum_congr rfl (fun j hj => if_congr (eqn j hj) rfl rfl)]
    have diag : z^i*conj (z^i) = 1 := by
      rw [Complex.mul_conj,Complex.normSq_eq_norm_sq,norm_pow,hz]
      simp
    simp only [sum_ite_eq',hi,ite_true,diag,one_mul]
  have energy : ∑ x : ZMod Q, twistedSum B z x * conj (twistedSum B z x) = (P:ℂ)*Q := by
    simp_rw [expand]
    rw [sum_comm]
    simp_rw [sum_comm (s:=univ),←mul_sum]
    rw [sum_congr rfl row]
    simp [nsmul_eq_mul]
  simpa [P,Complex.mul_conj,Complex.normSq_eq_norm_sq,← Complex.ofReal_pow,← Complex.ofReal_sum,mul_comm]
    using congrArg Complex.re energy

private theorem twisted_shift_norm {Q : ℕ} [NeZero Q] (B j : ℕ) (x : ZMod Q) {z : ℂ}
    (hz : ‖z‖=1) (hroot : z^(orderOf (B:ZMod Q))=1) :
    ‖twistedSum B z ((B:ZMod Q)^j*x)‖ = ‖twistedSum B z x‖ := by
  let P := orderOf (B:ZMod Q)
  let f (i : ℕ) := z^i * ZMod.stdAddChar ((B:ZMod Q)^i*x)
  have period (i : ℕ) : f (P+i)=f i := by
    simp [f, pow_add, show z^P=1 from hroot, show (B:ZMod Q)^P=1 from pow_orderOf_eq_one _]
  have split := congrArg (fun T : ℕ => ∑ i ∈ range T, f i) (Nat.add_comm P j)
  rw [sum_range_add,sum_range_add] at split
  simp_rw [period] at split
  have hf : ∑ i ∈ range P, f (j+i) = ∑ i ∈ range P, f i := by linear_combination -split
  have eqn : z^j*twistedSum B z ((B:ZMod Q)^j*x) = twistedSum B z x := by
    change z^j*(∑ i ∈ range P, _) = ∑ i ∈ range P, f i
    rw [mul_sum,← hf]
    apply sum_congr rfl
    intro i _
    simp only [f, pow_add]
    rw [mul_left_comm ((B:ZMod Q)^i) ((B:ZMod Q)^j) x,
      mul_assoc ((B:ZMod Q)^j) ((B:ZMod Q)^i) x, mul_assoc (z^j) (z^i)]
  simpa [norm_mul,norm_pow,hz] using congrArg norm eqn

/-- The squared magnitude of a time-twisted full-cycle sum is bounded by
its additive Fourier energy divided by the size of the frequency orbit. -/
theorem twisted_cycle_energy_bound {Q H : ℕ} [NeZero Q] (B : ℕ) (x : ZMod Q) {z : ℂ}
    (hz : ‖z‖=1) (hroot : z^(orderOf (B:ZMod Q))=1)
    (distinct : Set.InjOn (fun j : ℕ => (B:ZMod Q)^j*x) (range H)) :
    (H:ℝ)*‖∑ i ∈ range (orderOf (B:ZMod Q)), z^i * ZMod.stdAddChar ((B:ZMod Q)^i*x)‖^2 ≤
      (Q:ℝ)*orderOf (B:ZMod Q) := by
  classical
  have sub : ∑ j ∈ range H, ‖twistedSum B z ((B:ZMod Q)^j*x)‖^2 ≤
      ∑ y : ZMod Q, ‖twistedSum B z y‖^2 :=
    sum_le_sum_of_injOn _ distinct (by simp) (fun _ _ => le_rfl) (fun _ _ _ => sq_nonneg _)
  simp_rw [twisted_shift_norm B _ x hz hroot] at sub
  rw [twisted_energy B hz] at sub
  simpa [twistedSum,sum_const,nsmul_eq_mul] using sub

/-- The square-root bound for a time-twisted cycle at a unit additive frequency. -/
theorem twisted_cycle_unit_bound {Q : ℕ} [NeZero Q] (B : ℕ) (x : ZMod Q) (hx : IsUnit x)
    (hp : 0<orderOf (B:ZMod Q)) {z : ℂ} (hz : ‖z‖=1) (hroot : z^(orderOf (B:ZMod Q))=1) :
    ‖∑ i ∈ range (orderOf (B:ZMod Q)), z^i * ZMod.stdAddChar ((B:ZMod Q)^i*x)‖ ≤ Real.sqrt Q := by
  have distinct : Set.InjOn (fun j : ℕ => (B:ZMod Q)^j*x) (range (orderOf (B:ZMod Q))) := by
    intro i hi j hj eqn
    exact pow_injOn_Iio_orderOf (mem_range.mp hi) (mem_range.mp hj) (hx.mul_right_cancel eqn)
  have bound := twisted_cycle_energy_bound B x hz hroot distinct
  apply (Real.le_sqrt (norm_nonneg _) (by positivity)).mpr
  rw [mul_comm (Q:ℝ)] at bound
  exact le_of_mul_le_mul_left bound (by exact_mod_cast hp : (0:ℝ)<orderOf (B:ZMod Q))


private theorem order_reduction_le {q d : ℕ} [NeZero q] [NeZero (q*d)] (B : ℕ) :
    orderOf (B:ZMod (q*d)) ≤ d*orderOf (B:ZMod q) := by
  let P := orderOf (B:ZMod (q*d))
  let H := orderOf (B:ZMod q)
  by_contra! large
  have hp : H≠0 := by
    intro h
    -- The zero order is ruled out by the finite order upstairs.
    have unit : IsUnit (B:ZMod q) := by
      have unit' : IsUnit (B:ZMod (q*d)) := ⟨
        Units.mkOfMulEqOne (B:ZMod (q*d)) ((B:ZMod (q*d))^(P-1))
          (by rw [← pow_succ', Nat.sub_add_cancel (by omega : 1≤P)]
              exact pow_orderOf_eq_one _),rfl⟩
      exact (ZMod.isUnit_iff_coprime B q).mpr
        (((ZMod.isUnit_iff_coprime B (q*d)).mp unit').of_dvd_right (dvd_mul_right ..))
    have finite : IsOfFinOrder (B:ZMod q) := by
      refine isOfFinOrder_iff_pow_eq_one.mpr ⟨q.totient, Nat.totient_pos.mpr (NeZero.pos q), ?_⟩
      exact_mod_cast (ZMod.natCast_eq_natCast_iff _ _ q).mpr
        (Nat.ModEq.pow_totient ((ZMod.isUnit_iff_coprime B q).mp unit))
    exact (orderOf_pos_iff.mpr finite).ne' h
  let f (j : ℕ) := (B^(H*j)%(q*d))/q
  have maps : Set.MapsTo f (range (d+1)) (range d) := by
    intro j _
    exact mem_range.mpr ((Nat.div_lt_iff_lt_mul (NeZero.pos q)).mpr (by
      simpa only [mul_comm d q] using Nat.mod_lt (B^(H*j)) (NeZero.pos (q*d))))
  have residue (j : ℕ) : (B^(H*j)%(q*d))%q = 1%q := by
    rw [Nat.mod_mod_of_dvd _ (dvd_mul_right q d)]
    apply (ZMod.natCast_eq_natCast_iff _ _ q).mp
    push_cast
    rw [pow_mul, show (B:ZMod q)^H=1 from pow_orderOf_eq_one _, one_pow]
  have inj : Set.InjOn f (range (d+1)) := by
    intro i hi j hj eqn
    have ei : H*i<P := (Nat.mul_le_mul_left H (Nat.lt_succ_iff.mp (mem_range.mp hi))).trans_lt (by simpa [mul_comm] using large)
    have ej : H*j<P := (Nat.mul_le_mul_left H (Nat.lt_succ_iff.mp (mem_range.mp hj))).trans_lt (by simpa [mul_comm] using large)
    have val : B^(H*i)%(q*d)=B^(H*j)%(q*d) := by
      have di := Nat.mod_add_div (B^(H*i)%(q*d)) q
      have dj := Nat.mod_add_div (B^(H*j)%(q*d)) q
      change (B^(H*i)%(q*d))/q = (B^(H*j)%(q*d))/q at eqn
      rw [residue,eqn] at di
      rw [residue] at dj
      exact di.symm.trans dj
    have eqCast := (ZMod.natCast_eq_natCast_iff _ _ (q*d)).mpr val
    push_cast at eqCast
    exact Nat.eq_of_mul_eq_mul_left (Nat.pos_of_ne_zero hp) (pow_injOn_Iio_orderOf ei ej eqCast)
  simpa using (Finset.card_le_card_of_injOn f maps inj)

/-- The paper's full-cycle character-sum bound at an additive frequency whose
reduced modulus is `q`: the original modulus is `q*d` and the frequency
is `d*A`, with `A` a unit modulo `q`. -/
theorem twisted_cycle_reduced_bound {q d : ℕ} [NeZero q] [NeZero (q*d)] (B A : ℕ)
    (cop : A.Coprime q) (hp : 0<orderOf (B:ZMod q)) {z : ℂ}
    (hz : ‖z‖=1) (hroot : z^(orderOf (B:ZMod (q*d)))=1) :
    ‖∑ i ∈ range (orderOf (B:ZMod (q*d))), z^i *
      ZMod.stdAddChar ((B:ZMod (q*d))^i*((d*A:ℕ):ZMod (q*d)))‖ ≤ Real.sqrt ((q*d:ℕ)*d) := by
  let Q := q*d
  let H := orderOf (B:ZMod q)
  let P := orderOf (B:ZMod Q)
  have dp := Nat.pos_of_ne_zero (show d≠0 from fun e => NeZero.ne Q (by simp [Q,e]))
  have distinct : Set.InjOn (fun j : ℕ => (B:ZMod Q)^j*((d*A:ℕ):ZMod Q)) (range H) := by
    intro i hi j hj eqn
    have cast : ((d*(B^i*A):ℕ):ZMod Q) = ((d*(B^j*A):ℕ):ZMod Q) := by
      simp only [Nat.cast_mul,Nat.cast_pow] at eqn ⊢
      linear_combination eqn
    have mod := (ZMod.natCast_eq_natCast_iff ..).mp cast
    change (d*(B^i*A))%(q*d) = (d*(B^j*A))%(q*d) at mod
    rw [mul_comm q d] at mod
    rw [Nat.mul_mod_mul_left,Nat.mul_mod_mul_left] at mod
    have mod' := (ZMod.natCast_eq_natCast_iff (B^i*A) (B^j*A) q).mpr
      (Nat.eq_of_mul_eq_mul_left dp mod)
    push_cast at mod'
    have unit : IsUnit (A:ZMod q) := (ZMod.isUnit_iff_coprime A q).mpr cop
    exact pow_injOn_Iio_orderOf (mem_range.mp hi) (mem_range.mp hj) (unit.mul_right_cancel mod')
  have bound := twisted_cycle_energy_bound (Q:=Q) (H:=H) B ((d*A:ℕ):ZMod Q) hz hroot distinct
  have ord : (P:ℝ)≤d*H := by exact_mod_cast order_reduction_le (q:=q) (d:=d) B
  apply (Real.le_sqrt (norm_nonneg _) (by positivity)).mpr
  have Hpos : (0:ℝ)<H := by exact_mod_cast hp
  apply le_of_mul_le_mul_left _ Hpos
  have fin := mul_le_mul_of_nonneg_left ord (Nat.cast_nonneg (α:=ℝ) Q)
  exact bound.trans (fin.trans_eq (by ring))



private theorem sum_zmod_range {P : ℕ} [NeZero P] (f : ZMod P → ℂ) :
    ∑ x : ZMod P, f x = ∑ i ∈ range P, f i := by
  classical
  symm
  apply Finset.sum_bij' (fun (i : ℕ) (_ : i∈range P) => (i:ZMod P)) (fun (x : ZMod P) (_ : x∈univ) => x.val)
  · simp
  · exact fun x _ => mem_range.mpr x.val_lt
  · exact fun i hi => ZMod.val_natCast_of_lt (mem_range.mp hi)
  · exact fun x _ => ZMod.natCast_zmod_val x
  · exact fun _ _ => rfl

private theorem time_geometric_budget {P : ℕ} [NeZero P] (T : ℕ) (hT : T≤P) :
    ∑ h : ZMod P, ‖∑ j ∈ range T, ZMod.stdAddChar (h*(j:ZMod P))‖ ≤
      (P:ℝ)*(2+Real.log P) := by
  classical
  let I := (univ : Finset (ZMod P)).erase 0
  have inject : Set.InjOn (fun h : ZMod P => h.val) I := fun _ _ _ _ e => ZMod.val_injective P e
  have positive (h : ZMod P) (hh : h∈I) : 0<h.val := by
    exact Nat.pos_of_ne_zero fun e => (mem_erase.mp hh).1 (ZMod.val_injective P (by simpa using e))
  have bound1 : ∑ h ∈ I, (h.val:ℝ)⁻¹ ≤ 1+Real.log P := by
    apply le_trans _ (by simpa [harmonic_eq_sum_Icc] using harmonic_le_one_add_log P)
    apply sum_le_sum_of_injOn (g:=fun j : ℕ => (j:ℝ)⁻¹) (fun h : ZMod P => h.val) inject _ (fun _ _ => le_rfl)
      (fun _ _ _ => by positivity)
    rintro j hj
    obtain ⟨h,hh,rfl⟩ := mem_image.mp hj
    exact mem_Icc.mpr ⟨positive h hh,h.val_lt.le⟩
  have bound2 : ∑ h ∈ I, ((P:ℝ)-h.val)⁻¹ ≤ 1+Real.log P := by
    have inj : Set.InjOn (fun h : ZMod P => P-h.val) I := by
      intro i hi j hj eqn
      have := i.val_lt
      have := j.val_lt
      change P-i.val=P-j.val at eqn
      apply inject hi hj
      change i.val=j.val
      omega
    calc
      _ = ∑ h ∈ I, ((P-h.val:ℕ):ℝ)⁻¹ := sum_congr rfl fun h _ => by rw [Nat.cast_sub h.val_lt.le]
      _ ≤ ∑ j ∈ Icc 1 P, (j:ℝ)⁻¹ := by
        apply sum_le_sum_of_injOn (g:=fun j : ℕ => (j:ℝ)⁻¹) (fun h : ZMod P => P-h.val) inj _ (fun _ _ => le_rfl)
          (fun _ _ _ => by positivity)
        rintro j hj
        obtain ⟨h,_,rfl⟩ := mem_image.mp hj
        exact mem_Icc.mpr ⟨Nat.succ_le_of_lt (Nat.sub_pos_of_lt h.val_lt),Nat.sub_le ..⟩
      _ ≤ _ := by simpa [harmonic_eq_sum_Icc] using harmonic_le_one_add_log P
  have zero : ‖∑ j ∈ range T, ZMod.stdAddChar ((0:ZMod P)*(j:ZMod P))‖ = T := by
    simp
  have all : ∑ h ∈ I, ‖∑ j ∈ range T, ZMod.stdAddChar (h*(j:ZMod P))‖ ≤
      (P:ℝ)*(1+Real.log P) := by
    calc
      _ ≤ ∑ h ∈ I, (P:ℝ)/2*((h.val:ℝ)⁻¹+((P:ℝ)-h.val)⁻¹) := by
        apply sum_le_sum
        intro h hh
        have row (j : ℕ) : h*(j:ZMod P)=j • h := by rw [nsmul_eq_mul,mul_comm]
        simp_rw [row,AddChar.map_nsmul_eq_pow]
        exact NormalityChecker.geometric_bound h (positive h hh) T
      _ = (P:ℝ)/2*((∑ h ∈ I, (h.val:ℝ)⁻¹)+(∑ h ∈ I, ((P:ℝ)-h.val)⁻¹)) := by
        rw [← sum_add_distrib, mul_sum]
      _ ≤ _ := by
        have half : 0≤(P:ℝ)/2 := by positivity
        linarith only [mul_le_mul_of_nonneg_left (add_le_add bound1 bound2) half]
  rw [← Finset.sum_erase_add _ _ (mem_univ (0:ZMod P)), zero]
  have tr : (T:ℝ)≤P := by exact_mod_cast hT
  change (∑ h ∈ I, _) + _ ≤ _
  linarith only [tr,all]

/-- Time Fourier completion for any segment up to a full cycle. The logarithmic
factor is the normalized Fourier mass of a cyclic interval. -/
theorem incomplete_exponential_sum_bound {q d : ℕ} [NeZero q] [NeZero (q*d)] (B A a T : ℕ)
    (cop : A.Coprime q) (bUnit : B.Coprime q) (hp : 0<orderOf (B:ZMod q))
    (hP : 0<orderOf (B:ZMod (q*d))) (hT : T≤orderOf (B:ZMod (q*d))) :
    ‖∑ i ∈ range T, ZMod.stdAddChar ((B:ZMod (q*d))^(a+i)*((d*A:ℕ):ZMod (q*d)))‖ ≤
      Real.sqrt ((q*d:ℕ)*d)*(2+Real.log (orderOf (B:ZMod (q*d)))) := by
  let Q := q*d
  let P := orderOf (B:ZMod Q)
  let : NeZero P := ⟨hP.ne'⟩
  let f (i : ZMod P) : ℂ := ZMod.stdAddChar ((B:ZMod Q)^i.val*((d*(B^a*A):ℕ):ZMod Q))
  have zroot (h : ZMod P) : (ZMod.stdAddChar (-h))^P = 1 := by
    rw [← AddChar.map_nsmul_eq_pow,nsmul_eq_mul,ZMod.natCast_self,zero_mul,AddChar.map_zero_eq_one]
  have zNorm (h : ZMod P) : ‖ZMod.stdAddChar (-h)‖=1 := Circle.norm_coe _
  have dftBound (h : ZMod P) : ‖ZMod.dft f h‖ ≤ Real.sqrt ((Q:ℝ)*d) := by
    rw [ZMod.dft_apply, sum_zmod_range]
    have row (i : ℕ) (hi : i∈range P) : ZMod.stdAddChar (-((i:ZMod P)*h)) • f i =
        (ZMod.stdAddChar (-h))^i * ZMod.stdAddChar ((B:ZMod Q)^i*((d*(B^a*A):ℕ):ZMod Q)) := by
      simp only [f,ZMod.val_natCast_of_lt (mem_range.mp hi),smul_eq_mul, ← AddChar.map_nsmul_eq_pow,
        nsmul_eq_mul, mul_neg]
    rw [sum_congr rfl row]
    exact twisted_cycle_reduced_bound B (B^a*A) ((bUnit.pow_left _).mul_left cop) hp (zNorm h) (zroot h)
  have prep : ∑ i ∈ range T, ZMod.stdAddChar ((B:ZMod Q)^(a+i)*((d*A:ℕ):ZMod Q)) =
      ∑ i ∈ range T, f i := by
    apply sum_congr rfl
    intro i hi
    simp only [f,ZMod.val_natCast_of_lt ((mem_range.mp hi).trans_le hT),pow_add,Nat.cast_mul,Nat.cast_pow]
    congr 1
    ring
  have inv (i : ℕ) : f (i:ZMod P) =
      (P:ℂ)⁻¹ * ∑ h : ZMod P, ZMod.stdAddChar (h*(i:ZMod P))*ZMod.dft f h := by
    simpa only [ZMod.invDFT_apply,smul_eq_mul] using
      (congrFun (ZMod.dft.symm_apply_apply f) (i:ZMod P)).symm
  rw [prep]
  simp_rw [inv]
  rw [← mul_sum, sum_comm]
  simp_rw [← sum_mul, norm_mul, norm_inv, Complex.norm_natCast]
  apply (mul_le_mul_of_nonneg_left (norm_sum_le ..) (by positivity)).trans
  simp_rw [norm_mul]
  have nonneg : 0≤Real.sqrt ((Q:ℝ)*d) := Real.sqrt_nonneg _
  calc
    _ ≤ (P:ℝ)⁻¹ * ∑ h : ZMod P,
        ‖∑ j ∈ range T, ZMod.stdAddChar (h*(j:ZMod P))‖ * Real.sqrt ((Q:ℝ)*d) := by
          gcongr
          exact dftBound _
    _ = (P:ℝ)⁻¹ * (∑ h : ZMod P, ‖∑ j ∈ range T, ZMod.stdAddChar (h*(j:ZMod P))‖) *
        Real.sqrt ((Q:ℝ)*d) := by rw [← sum_mul, mul_assoc]
    _ ≤ (P:ℝ)⁻¹ * ((P:ℝ)*(2+Real.log P)) * Real.sqrt ((Q:ℝ)*d) := by
          gcongr
          exact time_geometric_budget T hT
    _ = _ := by
      change _ = Real.sqrt ((Q:ℝ)*d)*(2+Real.log P)
      have pp : (P:ℝ)≠0 := by exact_mod_cast hP.ne'
      field_simp

/-- The Stoneham series with clock `g` and insertion exponent multiplier `s`. -/
noncomputable def series (b c s g : ℕ) : ℝ :=
  ∑' j : ℕ, 1 / (stonehamDen b c s g (j+1) : ℝ)

/-- The first `k` terms of the series as a rational. -/
def rationalPrefix (b c s g k : ℕ) : ℚ :=
  ∑ j ∈ range k, 1 / (stonehamDen b c s g (j+1) : ℚ)

theorem series_classical (b c : ℕ) : series b c 1 c = StonehamStatements.stoneham b c := by
  simp [series, StonehamStatements.stoneham, stonehamDen]

private theorem den_pos {b c : ℕ} (hb : 1<b) (hc : 1<c) (s g k : ℕ) :
    0 < stonehamDen b c s g k := by unfold stonehamDen; positivity

/-- Every nonempty prefix has the full last-term denominator. -/
theorem reduced_prefix {b c s g k : ℕ} (hb : 1<b) (hc : 1<c) (hs : 0<s)
    (hg : 1<g) (hk : 0<k) :
    ∃ A : ℕ, A.Coprime (stonehamDen b c s g k) ∧
      rationalPrefix b c s g k = (A:ℚ) / stonehamDen b c s g k := by
  obtain ⟨t, rfl⟩ : ∃ t : ℕ, g = t+1 := ⟨g-1, by omega⟩
  induction k, hk using Nat.le_induction with
  | base => exact ⟨1, Nat.coprime_one_left _, by simp [rationalPrefix]⟩
  | succ k hk ih =>
    obtain ⟨A, _, hA⟩ := ih
    let E := s*t*(t+1)^k
    let R := c*b^E
    let D := stonehamDen b c s (t+1) k
    have next : stonehamDen b c s (t+1) (k+1) = R*D := stoneham_den_step b c s t k
    have tp : 0<t := by omega
    have ep : 1 ≤ E := Nat.succ_le_of_lt (by dsimp [E]; positivity)
    have bcR : b*c ∣ R := by
      dsimp [R]; rw [mul_comm b c]; exact Nat.mul_dvd_mul_left c (by
        simpa using pow_dvd_pow b ep)
    have cop : (1+R*A).Coprime (b*c) := by
      obtain ⟨z,hz⟩ := bcR
      rw [hz, mul_assoc, Nat.coprime_comm, Nat.coprime_add_mul_left_right]
      exact Nat.coprime_one_right _
    refine ⟨1+R*A, ?_, ?_⟩
    · unfold stonehamDen
      exact ((Nat.coprime_mul_iff_right.mp cop).2.pow_right _).mul_right
        ((Nat.coprime_mul_iff_right.mp cop).1.pow_right _)
    · rw [rationalPrefix, sum_range_succ, show (∑ j ∈ range k, 1 / (stonehamDen b c s (t+1) (j+1) : ℚ)) = _ from hA, next]
      push_cast
      change (A:ℚ)/D + 1/((R:ℚ)*D) = (1+(R:ℚ)*A)/((R:ℚ)*D)
      have hp : (D:ℚ) ≠ 0 := by exact_mod_cast (den_pos hb hc s (t+1) k).ne'
      have hr : (R:ℚ) ≠ 0 := by dsimp [R]; positivity
      field_simp
      ring

private theorem term_ratio {b c s g : ℕ} (hb : 1<b) (hc : 1<c) (hg : 1<g) (k : ℕ) :
    1/(stonehamDen b c s g (k+1):ℝ) ≤ (1/2) * (1/(stonehamDen b c s g k:ℝ)) := by
  obtain ⟨t, rfl⟩ : ∃ t : ℕ, g = t+1 := ⟨g-1, by omega⟩
  rw [stoneham_den_step, Nat.cast_mul]
  have hd : (0:ℝ) < stonehamDen b c s (t+1) k := by exact_mod_cast den_pos hb hc s (t+1) k
  have hR : (2:ℝ) ≤ (c*b^(s*t*(t+1)^k):ℕ) := by
    exact_mod_cast (show 2≤c*b^(s*t*(t+1)^k) from
      (show 2≤c by omega).trans (Nat.le_mul_of_pos_right _ (by positivity)))
  calc _ ≤ 1/(2*(stonehamDen b c s (t+1) k:ℝ)) :=
          one_div_le_one_div_of_le (by positivity) (mul_le_mul_of_nonneg_right hR hd.le)
       _ = _ := by ring

/-- The remaining series is nonnegative and at most twice its first term. -/
theorem tail_bound {b c s g : ℕ} (hb : 1<b) (hc : 1<c) (hg : 1<g) (k : ℕ) :
    0 ≤ series b c s g - rationalPrefix b c s g k ∧
      series b c s g - rationalPrefix b c s g k ≤ 2/(stonehamDen b c s g (k+1):ℝ) := by
  let f (j : ℕ) := 1/(stonehamDen b c s g (j+1):ℝ)
  have nn (j : ℕ) : 0 ≤ f j := by dsimp [f]; positivity
  have ratio (j : ℕ) : f (j+1) ≤ (1/2)*f j := term_ratio hb hc hg (j+1)
  have bound (j : ℕ) : f j ≤ f 0*(1/2)^j := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [pow_succ, ← mul_assoc, mul_comm (f 0 * _)]
      exact (ratio j).trans (mul_le_mul_of_nonneg_left ih (by norm_num))
  have summable := Summable.of_nonneg_of_le nn bound
    ((summable_geometric_of_lt_one (by norm_num : (0:ℝ)≤1/2) (by norm_num : (1:ℝ)/2<1)).mul_left (f 0))
  have split : series b c s g - (rationalPrefix b c s g k:ℝ) = ∑' j, f (j+k) := by
    have eqn := summable.sum_add_tsum_nat_add k
    simp only [rationalPrefix, Rat.cast_sum, Rat.cast_div, Rat.cast_one, Rat.cast_natCast]
    change (∑' j, f j) - (∑ j ∈ range k, f j) = _
    rw [← eqn, add_sub_cancel_left]
  rw [split]
  have h := geometric_tail_window (fun j => f (j+k)) (1/2) 1 (by norm_num) zero_le_one
    (fun j => nn _) (fun j => by simpa only [Nat.add_right_comm j 1 k] using ratio (j+k))
  simp only [one_mul, zero_add] at h
  refine ⟨(nn k).trans h.1, h.2.trans_eq ?_⟩
  dsimp [f]; ring

/-- When the radix power clears the supported factor, the shifted rational
prefix has denominator exactly the residual modulus. -/
theorem shifted_prefix_den {b c s g B u v k n : ℕ} (hb : 1<b) (hc : 1<c)
    (hs : 0<s) (hg : 1<g) (hk : 0<k) (hB : 1<B) (split : c=u*v)
    (cop : B.Coprime u) (clear : v^k*b^(s*g^k) ∣ B^n) :
    ((B:ℚ)^n * rationalPrefix b c s g k).den = u^k := by
  obtain ⟨A,hA,hpre⟩ := reduced_prefix hb hc hs hg hk
  let D := v^k*b^(s*g^k)
  let Q := u^k
  have den : stonehamDen b c s g k = Q*D := by simp [stonehamDen,split,Q,D,mul_pow,mul_assoc]
  have dp : 0<D := Nat.pos_of_dvd_of_pos clear (by positivity)
  obtain ⟨m,hm⟩ := clear
  change B^n = D*m at hm
  have eqn : (B:ℚ)^n * rationalPrefix b c s g k = (m*A:ℕ)/(Q:ℚ) := by
    rw [hpre, den, ← Nat.cast_pow, hm]
    push_cast; field_simp
  have am : A.Coprime Q := Nat.Coprime.of_dvd_right (den ▸ dvd_mul_right Q D) hA
  have mm : m.Coprime Q := Nat.Coprime.of_dvd_left (hm ▸ dvd_mul_left m D)
    ((cop.pow_right k).pow_left n)
  have cn := mm.mul_left am
  have qp : 0<Q := (Nat.pos_of_dvd_of_pos (den ▸ dvd_mul_right Q D) (den_pos hb hc s g k))
  rw [eqn, ← Int.cast_natCast (m*A) (R:=ℚ), ← Int.cast_natCast Q (R:=ℚ), ← Rat.divInt_eq_div,
    Rat.divInt_ofNat, Rat.den_mkRat, ite_eq_right qp.ne', Int.natAbs_natCast, cn.symm.gcd_eq_one, Nat.div_one]

/-- Uniform error on every contiguous piece of a valuation window. Errors are
measured relative to the scale `g^k`, inclusive of arbitrarily short pieces. -/
theorem window_interval_estimate {b c s g B u v : ℕ} (hb : 1<b) (hc : 1<c)
    (hs : 0<s) (hg : 1<g) (hB : 1<B) (hu : 1<u) (split : c=u*v) (cop : B.Coprime u)
    {l h : ℝ} (lpos : 0<l) (hpos : 0<h) (upper : h*Real.log B ≤ (g:ℝ)*s*Real.log b)
    (clear : ∀ᶠ k : ℕ in atTop, ∀ n : ℕ, l*(g:ℝ)^k ≤ n → v^k*b^(s*g^k) ∣ B^n) :
    ∀ ε : ℝ, 0<ε → ∀ᶠ k : ℕ in atTop, ∀ n T : ℕ,
      l*(g:ℝ)^k ≤ n → (∀ i<T, (n+i:ℕ) < h*(g:ℝ)^k) →
      ∀ a e : ℝ, 0≤a → a≤e → e≤1 →
      ‖∑ i ∈ range T, Localized.centered (shift B (series b c s g)) a e (n+i)‖ ≤ ε*(g:ℝ)^k := by
  intro ε ep
  let η := ε/h
  have ηp : 0<η := div_pos ep hpos
  obtain ⟨M,δ,δp,est⟩ := PolynomialMasks.interval_block (d:=2*u)
    (fixed_support_orbit_estimate hB hu cop) ηp
  have gp : (1:ℝ)<g := by exact_mod_cast hg
  have cp : (1:ℝ)<c := by exact_mod_cast hc
  have grow : Tendsto (fun k : ℕ => (g:ℝ)^k) atTop atTop := tendsto_pow_atTop_atTop_of_one_lt gp
  have cgrow : Tendsto (fun k : ℕ => (c:ℝ)^k) atTop atTop := tendsto_pow_atTop_atTop_of_one_lt cp
  have ugrow : Tendsto (fun k : ℕ => u^k) atTop atTop := tendsto_pow_atTop_atTop_of_one_lt hu
  filter_upwards [eventually_gt_atTop 0, clear, grow.eventually_ge_atTop (1/ε^2),
    cgrow.eventually_gt_atTop (2/δ), ugrow.eventually_ge_atTop M] with k kp cl large small qlarge
  intro n T lo inside a e ha hae he
  let x := series b c s g
  let y := (B:ℚ)^n * rationalPrefix b c s g k
  by_cases short : (T:ℝ) ≤ ε*(g:ℝ)^k
  · exact ((norm_sum_le ..).trans (sum_le_sum (fun i _ => Localized.centered_norm _ ha hae he _))).trans
      (by simpa using short)
  have Tpos : 0<T := by
    by_contra! ht
    apply short
    simpa [show T=0 by omega] using (show 0≤ε*(g:ℝ)^k by positivity)
  have tr : (0:ℝ)<T := by exact_mod_cast Tpos
  have Tsq : (g:ℝ)^k ≤ (T:ℝ)^2 := by
    rw [div_le_iff₀ (sq_pos_of_pos ep)] at large
    have hT := (sq_le_sq₀ (by positivity : 0≤ε*(g:ℝ)^k) tr.le).mpr (le_of_not_ge short)
    calc (g:ℝ)^k ≤ (ε*(g:ℝ)^k)^2 := by
          nlinarith only [mul_le_mul_of_nonneg_right large (pow_nonneg (zero_le_one.trans gp.le) k)]
         _ ≤ _ := hT
  have den : y.den = u^k := shifted_prefix_den hb hc hs hg kp hB split cop (cl n lo)
  have top : y.den ≤ T^(2*u) := by
    have ucap : u≤g^u := (Nat.lt_two_pow_self).le.trans (Nat.pow_le_pow_left (by omega) u)
    rw [den, pow_mul]
    calc u^k ≤ (g^u)^k := Nat.pow_le_pow_left ucap _
         _ = (g^k)^u := pow_right_comm ..
         _ ≤ (T^2)^u := Nat.pow_le_pow_left (by exact_mod_cast Tsq) _
  have approx (i : ℕ) (hi : i<T) : |(B:ℝ)^(n+i)*x-(B:ℝ)^i*(y:ℝ)| < δ := by
    have Bp : (0:ℝ)<B := by positivity
    have bp : (0:ℝ)<b := by positivity
    have logB := Real.log_pos (show (1:ℝ)<B by exact_mod_cast hB)
    have cap : (B:ℝ)^(n+i) ≤ (b:ℝ)^(s*g^(k+1)) := by
      apply (Real.log_le_log_iff (pow_pos Bp _) (pow_pos bp _)).mp
      rw [Real.log_pow,Real.log_pow,Nat.cast_mul,Nat.cast_pow,pow_succ]
      calc ((n+i:ℕ):ℝ)*Real.log B ≤ (h*(g:ℝ)^k)*Real.log B :=
            mul_le_mul_of_nonneg_right (inside i hi).le logB.le
           _ = (h*Real.log B)*(g:ℝ)^k := by ring
           _ ≤ ((g:ℝ)*s*Real.log b)*(g:ℝ)^k := mul_le_mul_of_nonneg_right upper (by positivity)
           _ = _ := by ring
    have eqn : (B:ℝ)^(n+i)*x-(B:ℝ)^i*(y:ℝ) = (B:ℝ)^(n+i)*(x-rationalPrefix b c s g k) := by
      simp [y, pow_add]; ring
    rw [eqn,abs_of_nonneg (mul_nonneg (by positivity) (tail_bound hb hc hg k).1)]
    calc _ ≤ (b:ℝ)^(s*g^(k+1)) * (2/(stonehamDen b c s g (k+1):ℝ)) :=
              mul_le_mul cap (tail_bound hb hc hg k).2 (tail_bound hb hc hg k).1 (by positivity)
         _ = 2/(c:ℝ)^(k+1) := by simp only [stonehamDen,Nat.cast_mul,Nat.cast_pow]; field_simp
         _ ≤ 2/(c:ℝ)^k := by
           apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
           exact pow_le_pow_right₀ cp.le (by omega)
         _ < δ := by rwa [div_lt_iff₀ (pow_pos (by positivity) _),mul_comm,← div_lt_iff₀ δp]
  have bound := est x y T n (den ▸ qlarge) ⟨k,den ▸ dvd_rfl⟩ top approx a e ha hae he
  have hn : 0<n := by
    have : (0:ℝ)<n := (mul_pos lpos (by positivity)).trans_le lo
    exact_mod_cast this
  have lim := inside (T-1) (by omega)
  rw [Nat.cast_add, Nat.cast_sub (by omega : 1≤T),Nat.cast_one] at lim
  have n1 : (1:ℝ)≤n := by exact_mod_cast hn
  calc _ ≤ η*T := bound
       _ ≤ η*(h*(g:ℝ)^k) := by gcongr; linarith
       _ = _ := by dsimp [η]; field_simp

open scoped Classical in
private theorem window_prefix_sum {g : ℕ} (hg : 1<g) {l h : ℝ} (lp : 0<l) (lh : l<h)
    (sep : h≤(g:ℝ)*l) (K : ℕ) (f : ℕ → ℂ) {δ : ℝ} (dp : 0≤δ)
    (localBound : ∀ k≥K, ∀ T : ℕ, T ≤ ⌈h*(g:ℝ)^k⌉₊ - ⌈l*(g:ℝ)^k⌉₊ →
      ‖∑ i ∈ range T, f (⌈l*(g:ℝ)^k⌉₊+i)‖ ≤ δ*(g:ℝ)^k) :
    let selected (n : ℕ) := ∃ k≥K, l*(g:ℝ)^k ≤ n ∧ (n:ℝ) < h*(g:ℝ)^k
    ∀ N ≥ ⌈l*(g:ℝ)^K⌉₊,
      ‖∑ i ∈ range N, (if selected i then f i else 0)‖ ≤ (2*δ/l)*N := by
  classical
  let L (k : ℕ) := ⌈l*(g:ℝ)^k⌉₊
  let H (k : ℕ) := ⌈h*(g:ℝ)^k⌉₊
  let P (n : ℕ) := ∃ k≥K, l*(g:ℝ)^k ≤ n ∧ (n:ℝ) < h*(g:ℝ)^k
  let F (n : ℕ) := if P n then f n else 0
  have gp : (1:ℝ)<g := by exact_mod_cast hg
  have order (k : ℕ) : L k≤H k := Nat.ceil_mono (by gcongr)
  have mono : Monotone L := fun _ _ hk =>
    Nat.ceil_mono (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ gp.le hk) lp.le)
  have disj (k : ℕ) : H k≤L (k+1) := by
    apply Nat.ceil_mono; rw [pow_succ]
    simpa [mul_left_comm,mul_comm,mul_assoc] using mul_le_mul_of_nonneg_right sep (pow_nonneg (zero_le_one.trans gp.le) k)
  have shell {k T : ℕ} (hk : K≤k) (ht : L k+T≤L (k+1)) :
      ‖∑ i ∈ range T, F (L k+i)‖ ≤ δ*(g:ℝ)^k := by
    have selected_iff (i : ℕ) (hi : i<T) : P (L k+i) ↔ L k+i < H k := by
      constructor
      · rintro ⟨j, hj, lo, up⟩
        have lo' := Nat.ceil_le.mpr lo
        have up' := Nat.lt_ceil.mpr up
        have equal : j=k := by
          by_contra neq
          rcases lt_or_gt_of_ne neq with lt|gt
          · exact (up'.trans_le ((disj j).trans (mono (by omega : j+1≤k)))).not_ge (by omega)
          · have le := mono (show k+1≤j by omega)
            change L j≤L k+i at lo'
            omega
        simpa [equal] using up'
      · intro hi'
        exact ⟨k,hk,Nat.ceil_le.mp (by omega : L k≤L k+i),Nat.lt_ceil.mp hi'⟩
    let S := min T (H k-L k)
    have le : S≤T := min_le_left ..
    have sum_eq : ∑ i ∈ range T, F (L k+i) = ∑ i ∈ range S, f (L k+i) := by
      conv_lhs => rw [← Nat.add_sub_of_le le, sum_range_add]
      have first : ∑ i ∈ range S, F (L k+i) = ∑ i ∈ range S, f (L k+i) := by
        apply sum_congr rfl
        intro i hi
        have hs := mem_range.mp hi
        have iT := hs.trans_le le
        have iH : L k+i < H k := by have := min_le_right T (H k-L k); omega
        simp [F,(selected_iff i iT).mpr iH]
      have last : ∑ i ∈ range (T-S), F (L k+(S+i)) = 0 := by
        apply sum_eq_zero
        intro i hi
        have hi' := mem_range.mp hi
        have iT : S+i<T := by omega
        have iH : ¬ L k+(S+i) < H k := by dsimp [S] at iT ⊢; omega
        simp [F,(selected_iff (S+i) iT).not.mpr iH]
      rw [first,last,add_zero]
    rw [sum_eq]
    exact localBound k hk S (min_le_right ..)
  have initial : ∀ i<L K, F i = 0 := by
    intro i il
    apply ite_eq_right
    rintro ⟨k,hk,lo,_⟩
    exact il.not_ge ((mono hk).trans (Nat.ceil_le.mpr lo))
  have base {k : ℕ} (hk : K≤k) : ‖∑ i ∈ range (L k), F i‖ ≤ δ*(g:ℝ)^k := by
    induction k, hk using Nat.le_induction with
    | base => rw [sum_eq_zero (fun i hi => initial i (mem_range.mp hi)),norm_zero]; positivity
    | succ k hk ih =>
      have le := (order k).trans (disj k)
      rw [← Nat.add_sub_of_le le, sum_range_add]
      have next := shell hk (T:=L (k+1)-L k) (by omega)
      apply (norm_add_le ..).trans ((add_le_add ih next).trans ?_)
      have two : (2:ℝ)≤g := by exact_mod_cast (show 2≤g by omega)
      rw [pow_succ]; nlinarith only [mul_nonneg (sub_nonneg.mpr two)
        (mul_nonneg dp (pow_nonneg (zero_le_one.trans gp.le) k))]
  change ∀ N ≥ L K, ‖∑ i ∈ range N, F i‖ ≤ (2*δ/l)*N
  intro N hN
  let m := ⌊(N:ℝ)/l⌋₊
  let k := Nat.log g m
  have mk : g^K≤m := Nat.le_floor ((le_div_iff₀ lp).mpr (by
    simpa [mul_comm] using (Nat.ceil_le.mp hN : l*(g:ℝ)^K≤N)))
  have hk : K≤k := Nat.le_log_of_pow_le hg mk
  have mp : 0<m := (pow_pos (by omega) _).trans_le mk
  have lo : l*(g:ℝ)^k≤N := by
    rw [mul_comm,←le_div_iff₀ lp]
    exact (show (g:ℝ)^k≤m by exact_mod_cast Nat.pow_log_le_self g mp.ne').trans (Nat.floor_le (by positivity))
  have upper : (N:ℝ)<l*(g:ℝ)^(k+1) := by
    rw [mul_comm,←div_lt_iff₀ lp]
    exact (Nat.lt_floor_add_one _).trans_le (by exact_mod_cast Nat.lt_pow_succ_log_self hg m)
  have lo' : L k≤N := Nat.ceil_le.mpr lo
  have up' : N≤L (k+1) := (Nat.lt_ceil.mpr upper).le
  change ‖∑ i ∈ range N, F i‖ ≤ _
  conv_lhs => rw [← Nat.add_sub_of_le lo',sum_range_add]
  apply (norm_add_le ..).trans ((add_le_add (base hk) (shell hk (T:=N-L k) (by omega))).trans ?_)
  have bnd := mul_le_mul_of_nonneg_left lo (show 0≤2*δ/l by positivity)
  convert bnd using 1
  field_simp
  ring

private theorem selected_count {B : ℕ} {x a e : ℝ} (P : ℕ → Prop) [DecidablePred P] (N : ℕ)
    (ε : ℝ) (err : ‖∑ i ∈ range N, (if P i then Localized.centered (shift B x) a e i else 0)‖ ≤ ε*N)
    (ha : 0≤a) (hae : a≤e) (he : e≤1) (hn : 0<N) :
    let q := (((range N).filter P).card:ℝ)/N
    q*(e-a)-ε ≤ frequency (shift B x) a e N ∧
      |frequency (shift B x) a e N-(e-a)| ≤ 1-q+ε := by
  classical
  let s := (range N).filter P
  let hit (i : ℕ) := a≤shift B x i ∧ shift B x i<e
  let t := (range N).filter hit
  let m : ℝ := (s.filter hit).card
  have norm : |m-(s.card:ℝ)*(e-a)| ≤ ε*N := by
    rw [← sum_filter] at err
    simpa only [s,Localized.centered,← Complex.ofReal_sum,Complex.norm_real,Real.norm_eq_abs,
      sum_sub_distrib, sum_const, nsmul_eq_mul, ← sum_filter, mul_one, mul_sub, hit, m] using err
  have tot : (s.card:ℝ) ≤ N := by exact_mod_cast (card_filter_le (range N) P).trans_eq (card_range _)
  have mlo : m ≤ t.card := by
    apply Nat.cast_le.mpr; apply card_le_card; exact filter_subset_filter _ (filter_subset _ _)
  have mhi : (t.card:ℝ) ≤ m + N-s.card := by
    have eqn := card_filter_add_card_filter_not (s:=t) P
    have eqn' := card_filter_add_card_filter_not (s:=range N) P
    have comm : t.filter P = s.filter hit := by simp [s,t,filter_filter,and_comm]
    have le : (t.filter fun i => ¬P i).card ≤ ((range N).filter fun i => ¬P i).card :=
      card_le_card (filter_subset_filter _ (filter_subset _ _))
    rw [comm] at eqn; rw [card_range] at eqn'
    have H : (t.card:ℕ) + s.card ≤ (s.filter hit).card + N := by
      change s.card + ((range N).filter fun i => ¬P i).card = N at eqn'
      omega
    dsimp [m]; have H' := Nat.cast_le (α:=ℝ).mpr H
    push_cast at H'; linarith
  have np : (0:ℝ)<N := by exact_mod_cast hn
  have w0 : 0≤e-a := by linarith
  have w1 : e-a≤1 := by linarith
  have wl := mul_nonneg (sub_nonneg.mpr tot) w0
  have wh := mul_le_mul_of_nonneg_left w1 (sub_nonneg.mpr tot)
  change (s.card:ℝ)/N*(e-a)-ε ≤ (t.card:ℝ)/N ∧ |(t.card:ℝ)/N-(e-a)| ≤ 1-(s.card:ℝ)/N+ε
  have low := (abs_le.mp norm).1
  have high := (abs_le.mp norm).2
  constructor
  · apply (le_div_iff₀ np).mpr
    field_simp
    nlinarith only [low,mlo]
  · apply abs_le.mpr
    constructor
    · apply (le_of_mul_le_mul_right · np)
      field_simp
      nlinarith only [low,mlo,wh]
    · apply (le_of_mul_le_mul_right · np)
      field_simp
      nlinarith only [high,mhi,wl]

/-- Uniformly distributed windows give a lower contribution to every interval
and an upper bound on discrepancy through every sufficiently large prefix. -/
theorem geometric_uniform_component {B g : ℕ} (hg : 1<g) {x l h : ℝ} (lp : 0<l)
    (lh : l<h) (sep : h≤(g:ℝ)*l)
    (localBound : ∀ ε : ℝ, 0<ε → ∀ᶠ k : ℕ in atTop, ∀ n T : ℕ,
      l*(g:ℝ)^k ≤ n → (∀ i<T, (n+i:ℕ) < h*(g:ℝ)^k) → ∀ a e : ℝ, 0≤a → a≤e → e≤1 →
        ‖∑ i ∈ range T, Localized.centered (shift B x) a e (n+i)‖ ≤ ε*(g:ℝ)^k) :
    let ρ := (h-l)/(((g:ℝ)-1)*l)
    let σ := (g:ℝ)*(h-l)/(((g:ℝ)-1)*h)
    (limsup (radixDiscrepancy B x) atTop ≤ 1-ρ) ∧
    ∀ a e : ℝ, 0≤a → a≤e → e≤1 →
      ρ*(e-a) ≤ liminf (frequency (shift B x) a e) atTop ∧
      σ*(e-a) ≤ limsup (frequency (shift B x) a e) atTop := by
  classical
  let ρ := (h-l)/(((g:ℝ)-1)*l)
  let σ := (g:ℝ)*(h-l)/(((g:ℝ)-1)*h)
  have transfer (ε : ℝ) (ep : 0<ε) :
      (∀ᶠ N : ℕ in atTop, radixDiscrepancy B x N ≤ 1-ρ+ε ∧
        ∀ a e : ℝ, 0≤a → a≤e → e≤1 → ρ*(e-a)-ε ≤ frequency (shift B x) a e N) ∧
      (∃ᶠ N : ℕ in atTop, ∀ a e : ℝ, 0≤a → a≤e → e≤1 →
        σ*(e-a)-ε ≤ frequency (shift B x) a e N) := by
    let δ := ε*l/4
    have dp : 0<δ := by positivity
    obtain ⟨K,bound⟩ := eventually_atTop.mp (localBound δ dp)
    let P (n : ℕ) := ∃ k≥K, l*(g:ℝ)^k≤n ∧ (n:ℝ)<h*(g:ℝ)^k
    let q (N : ℕ) := (((range N).filter P).card:ℝ)/N
    have all (N : ℕ) (hn : 0<N) (large : ⌈l*(g:ℝ)^K⌉₊≤N) {a e : ℝ}
        (ha : 0≤a) (hae : a≤e) (he : e≤1) :
        q N*(e-a)-ε/2 ≤ frequency (shift B x) a e N ∧
          |frequency (shift B x) a e N-(e-a)| ≤ 1-q N+ε/2 := by
      apply selected_count P N (ε/2) _ ha hae he hn
      have err := window_prefix_sum hg lp lh sep K (Localized.centered (shift B x) a e) dp.le
        (fun k hk T hT => bound k hk _ T (Nat.le_ceil _) (fun i hi => Nat.lt_ceil.mp (by
          have order : ⌈l*(g:ℝ)^k⌉₊ ≤ ⌈h*(g:ℝ)^k⌉₊ := Nat.ceil_mono (by gcongr)
          omega)) a e ha hae he) N large
      have id : 2*δ/l=ε/2 := by dsimp [δ]; field_simp; norm_num
      simpa only [id] using err
    have shares := AlternateBase.geometric_window_shares hg lp lh sep P
      (eventually_atTop.mpr ⟨K, fun k hk n lo up => ⟨k,hk,lo,up⟩⟩)
    have mass (N : ℕ) (r : ℝ) (hq : r-ε/2≤q N) {a e : ℝ} (ha : 0≤a) (hae : a≤e)
        (he : e≤1) (low : q N*(e-a)-ε/2≤frequency (shift B x) a e N) :
        r*(e-a)-ε ≤ frequency (shift B x) a e N := by
      have prod := mul_le_mul_of_nonneg_right hq (sub_nonneg.mpr hae)
      have le := mul_le_mul_of_nonneg_left (show e-a≤1 by linarith) (show 0≤ε/2 by positivity)
      nlinarith only [prod,le,low]
    have lg := (eventually_ge_atTop (⌈l*(g:ℝ)^K⌉₊:ℕ)).and (eventually_gt_atTop 0)
    constructor
    · filter_upwards [shares.1 (ε/2) (half_pos ep),lg] with N hq ⟨large,hn⟩
      refine ⟨?_,fun a e ha hae he => mass N ρ hq ha hae he (all N hn large ha hae he).1⟩
      unfold radixDiscrepancy
      refine csSup_le ⟨_,0,1,le_rfl,zero_lt_one,le_rfl,rfl⟩ ?_
      rintro _ ⟨a,e,ha,hae,he,rfl⟩
      have up := (all N hn large ha hae.le he).2
      change ρ-ε/2 ≤ q N at hq
      linarith only [up,hq]
    · exact ((shares.2 (ε/2) (half_pos ep)).and_eventually lg).mono fun N ⟨hq,large,hn⟩ a e ha hae he =>
        mass N σ hq ha hae he (all N hn large ha hae he).1
  change _ ∧ _
  constructor
  · apply le_of_forall_pos_le_add
    intro ε ep
    apply limsup_le_of_le (isCoboundedUnder_le_of_le _ (fun N => (radix_discrepancy_bounds B x N).1))
    exact (transfer ε ep).1.mono (fun _ hN => hN.1)
  · intro a e ha hae he
    have bounds := frequency_bounds (shift B x) a e
    constructor
    · apply le_of_forall_pos_le_add
      intro ε ep
      have lower := le_liminf_of_le (isCoboundedUnder_ge_of_le _ (fun N => (bounds N).2))
        ((transfer ε ep).1.mono (fun _ hN => hN.2 a e ha hae he))
      linarith only [lower]
    · apply le_of_forall_pos_le_add
      intro ε ep
      have lower := le_limsup_of_frequently_le
        ((transfer ε ep).2.mono (fun _ hN => hN a e ha hae he))
        (isBoundedUnder_of_eventually_le (.of_forall (fun N => (bounds N).2)))
      linarith only [lower]

/-- Qualitative discrepancy and both frequency bounds under an eventual
clearance threshold, with no restriction on the ratio of clock and modulus. -/
theorem discrepancy_and_interval_frequencies {b c s g B u v : ℕ} (hb : 1<b) (hc : 1<c)
    (hs : 0<s) (hg : 1<g) (hB : 1<B) (hu : 1<u) (split : c=u*v) (cop : B.Coprime u)
    {l h : ℝ} (lp : 0<l) (lh : l<h) (sep : h≤(g:ℝ)*l)
    (upper : h*Real.log B ≤ (g:ℝ)*s*Real.log b)
    (clear : ∀ᶠ k : ℕ in atTop, ∀ n : ℕ, l*(g:ℝ)^k ≤ n → v^k*b^(s*g^k) ∣ B^n) :
    let ρ := (h-l)/(((g:ℝ)-1)*l)
    let σ := (g:ℝ)*(h-l)/(((g:ℝ)-1)*h)
    let x := series b c s g
    (limsup (radixDiscrepancy B x) atTop ≤ 1-ρ) ∧
    ∀ a e : ℝ, 0≤a → a≤e → e≤1 →
      ρ*(e-a) ≤ liminf (frequency (shift B x) a e) atTop ∧
      σ*(e-a) ≤ limsup (frequency (shift B x) a e) atTop :=
  geometric_uniform_component hg lp lh sep
    (window_interval_estimate hb hc hs hg hB hu split cop lp (lp.trans lh) upper clear)

private theorem clearance_of_power_factor {B b c g s p u v t : ℕ} (hg : 1<g) (hs : 0<s) (hp : 0<p)
    (hbc : b.Coprime c) (split : c=u*v) (dv : v∣B^t) (db : b^p∣B) :
    ∀ᶠ k : ℕ in atTop, ∀ n : ℕ, (s:ℝ)/p*(g:ℝ)^k≤n → v^k*b^(s*g^k) ∣ B^n := by
  have gp : (1:ℝ)<g := by exact_mod_cast hg
  have lp : 0<(s:ℝ)/p := by positivity
  have late := (tendsto_pow_const_div_const_pow_of_one_lt 1 gp).const_mul (t:ℝ)
  simp only [pow_one,mul_zero] at late
  filter_upwards [late.eventually_le_const lp] with k enough n lo
  have kn : t*k≤n := by
    rw [← mul_div_assoc,div_le_iff₀ (pow_pos (zero_lt_one.trans gp) _)] at enough
    exact_mod_cast enough.trans lo
  have pn : s*g^k≤p*n := by
    rw [div_mul_eq_mul_div,div_le_iff₀ (show (0:ℝ)<p by positivity)] at lo
    exact_mod_cast (by simpa [mul_comm] using lo : (s:ℝ)*g^k≤p*n)
  have vc : v.Coprime b := (hbc.of_dvd_right (split ▸ dvd_mul_left v u)).symm
  apply ((vc.pow_left k).pow_right (s*g^k)).mul_dvd_of_dvd_of_dvd
  · exact (by simpa [← pow_mul] using pow_dvd_pow_of_dvd dv k : v^k∣B^(t*k)).trans
      (pow_dvd_pow _ kn)
  · exact (pow_dvd_pow _ pn).trans (by simpa [← pow_mul] using pow_dvd_pow_of_dvd db n)

/-- The classical discrepancy deficit in observation radix `B = b^p*r`. -/
noncomputable def classicalDefect (c r B : ℕ) : ℝ :=
  (c:ℝ)/((c:ℝ)-1)*(Real.log r/Real.log B)

private theorem wordFreq_eq_frequency {B : ℕ} (hB : 0<B) (L w : ℕ) (x : ℝ) :
    SimpleNormalityKernel.wordFreq B L x w =
      frequency (shift B x) (w/(B:ℝ)^L) ((w+1)/(B:ℝ)^L) := by
  have p : (0:ℝ)<(B:ℝ)^L := by positivity
  have same (i : ℕ) : ⌊(B:ℝ)^L * shift B x i⌋₊ = w ↔
      w/(B:ℝ)^L ≤ shift B x i ∧ shift B x i < (w+1)/(B:ℝ)^L := by
    have nn : 0 ≤ shift B x i := Int.fract_nonneg _
    rw [Nat.floor_eq_iff (mul_nonneg p.le nn), div_le_iff₀ p, lt_div_iff₀ p, mul_comm (shift B x i)]
  classical
  unfold SimpleNormalityKernel.wordFreq SimpleNormalityKernel.wordCount frequency
  funext N
  have eqn : ((range N).filter fun i => ⌊(B:ℝ)^L*shift B x i⌋₊=w) =
      (range N).filter fun i => w/(B:ℝ)^L≤shift B x i ∧ shift B x i<(w+1)/(B:ℝ)^L := by
    ext i
    simp only [mem_filter, same]
  rw [eqn]

/-- Exact all-prefix limsup discrepancy and positive lower greedy word
frequencies for the classical series in `B = b^p*r`. The split allows
the radix-supported part `v` of `c` to be cleared by some fixed power of `B`. -/
theorem classical {b c p r u v t : ℕ} (hb : 1<b) (hc : 1<c) (hp : 0<p) (hr : 0<r)
    (hbc : b.Coprime c) (hu : 1<u) (split : c=u*v) (cop : (b^p*r).Coprime u)
    (dv : v∣(b^p*r)^t) (width : r<b^(p*(c-1))) :
    let B := b^p*r
    let x := StonehamStatements.stoneham b c
    let D := classicalDefect c r B
    (limsup (radixDiscrepancy B x) atTop ≤ D) ∧ D<1 ∧
    ∀ L w : ℕ, w<B^L →
      0<(1-D)/(B:ℝ)^L ∧ (1-D)/(B:ℝ)^L ≤ liminf (SimpleNormalityKernel.wordFreq B L x w) atTop := by
  let B := b^p*r
  let l : ℝ := 1/p
  let h : ℝ := (c:ℝ)*Real.log b/Real.log B
  have bpow : 1<b^p := one_lt_pow₀ hb hp.ne'
  have hB : 1<B := bpow.trans_le (Nat.le_mul_of_pos_right _ hr)
  have bp : (0:ℝ)<b := by positivity
  have logB := Real.log_pos (show (1:ℝ)<B by exact_mod_cast hB)
  have logb := Real.log_pos (show (1:ℝ)<b by exact_mod_cast hb)
  have logr := Real.log_nonneg (show (1:ℝ)≤r by exact_mod_cast hr)
  have lp : 0<l := by dsimp [l]; positivity
  have cr : (1:ℝ)<c := by exact_mod_cast hc
  have pr : (0:ℝ)<p := by positivity
  have logmul : Real.log B = p*Real.log b+Real.log r := by
    simp only [B,Nat.cast_mul,Nat.cast_pow,Real.log_mul (pow_pos bp _).ne' (show (r:ℝ)≠0 by positivity),Real.log_pow]
  have logwidth := Real.log_lt_log (show (0:ℝ)<r by positivity) (show (r:ℝ)<(b:ℝ)^(p*(c-1)) by exact_mod_cast width)
  rw [Real.log_pow,Nat.cast_mul,Nat.cast_sub hc.le,Nat.cast_one] at logwidth
  have lh : l<h := by
    dsimp [l,h]
    rw [lt_div_iff₀ logB,div_mul_eq_mul_div,div_lt_iff₀ pr]
    nlinarith only [logwidth,logmul]
  have sep : h≤(c:ℝ)*l := by
    dsimp [h,l]; rw [mul_one_div,div_le_div_iff₀ logB pr]
    have le : (p:ℝ)*Real.log b≤Real.log B := by linarith only [logmul,logr]
    nlinarith only [mul_le_mul_of_nonneg_left le (Nat.cast_nonneg (α:=ℝ) c)]
  have upper : h*Real.log B≤(c:ℝ)*(1:ℕ)*Real.log b := by dsimp [h]; push_cast; field_simp; norm_num
  have hd : b^p∣B := dvd_mul_right ..
  have clear := clearance_of_power_factor (s:=1) hc (by decide : 0<1) hp hbc split dv hd
  have comp := discrepancy_and_interval_frequencies hb hc (by decide : 0<1) hc hB hu split cop lp lh sep upper
    (by simpa only [one_mul,Nat.cast_one] using clear)
  let ρ := (h-l)/(((c:ℝ)-1)*l)
  have cp : (c:ℝ)-1≠0 := (sub_pos.mpr cr).ne'
  have rho : ρ = 1-classicalDefect c r B := by
    dsimp [ρ,h,l,classicalDefect]
    field_simp
    rw [logmul]
    ring
  have positive : 0<ρ := div_pos (sub_pos.mpr lh) (mul_pos (sub_pos.mpr cr) lp)
  have strict : classicalDefect c r B<1 := by rw [rho] at positive; linarith
  simp only [series_classical] at comp
  refine ⟨?_,strict,?_⟩
  · have eqn : 1-ρ=classicalDefect c r B := by rw [rho]; ring
    exact comp.1.trans_eq eqn
  · intro L w hw
    change w<B^L at hw
    have powp : (0:ℝ)<(B:ℝ)^L := by positivity
    have ends : ((w:ℝ)+1)/(B:ℝ)^L≤1 := (div_le_one powp).mpr (by exact_mod_cast (show w+1≤B^L by omega))
    have freq := (comp.2 _ _ (by positivity : 0≤(w:ℝ)/(B:ℝ)^L)
      (div_le_div_of_nonneg_right (by linarith : (w:ℝ)≤w+1) powp.le) ends).1
    change ρ*((w+1)/(B:ℝ)^L-w/(B:ℝ)^L) ≤ _ at freq
    rw [← rho,wordFreq_eq_frequency (by omega : 0<B)]
    refine ⟨div_pos positive powp,?_⟩
    simpa only [show ρ*((w+1)/(B:ℝ)^L-w/(B:ℝ)^L)=ρ/(B:ℝ)^L by ring] using freq


/-- A coprime divisor of the denominator parameter is contained in its
full component away from the observation radix. -/
theorem residual_factor {B c u : ℕ} (hB : 0<B) (hc : 0<c) (du : u∣c) (cop : B.Coprime u) :
    ∃ U v : ℕ, c=U*v ∧ B.Coprime U ∧ v∣B^c ∧ u∣U := by
  let v := c.gcd (B^c)
  let U := c/v
  have dc : v∣c := Nat.gcd_dvd_left ..
  have dv : v∣B^c := Nat.gcd_dvd_right ..
  have eqn : U*v=c := Nat.div_mul_cancel dc
  have up : U≠0 := by
    intro h
    rw [h,zero_mul] at eqn
    exact hc.ne' eqn.symm
  have clean : B.Coprime U := by
    rw [Nat.coprime_iff_gcd_eq_one]
    by_contra h
    obtain ⟨a,prime,ad⟩ := Nat.exists_prime_and_dvd h
    have ab := prime.factorization_pos_of_dvd hB.ne' (ad.trans (Nat.gcd_dvd_left B U))
    have au := prime.factorization_pos_of_dvd up (ad.trans (Nat.gcd_dvd_right B U))
    have ca := (Nat.factorization_lt a hc.ne').le
    have va : v.factorization a = c.factorization a := by
      dsimp [v]
      rw [Nat.factorization_gcd hc.ne' (pow_ne_zero _ hB.ne'),Finsupp.inf_apply,Nat.factorization_pow,
        Finsupp.smul_apply,smul_eq_mul,min_eq_left]
      exact ca.trans (Nat.le_mul_of_pos_right _ ab)
    change 0 < (c/v).factorization a at au
    rw [Nat.factorization_div dc,Finsupp.tsub_apply,va,Nat.sub_self] at au
    exact au.false
  refine ⟨U,v,eqn.symm,clean,dv,(Nat.dvd_div_iff_mul_dvd dc).mpr ?_⟩
  obtain ⟨w,hw⟩ := du
  have vw : v∣w := by
    change c.gcd (B^c) ∣ w
    rw [congrArg (fun z : ℕ => z.gcd (B^c)) hw,((cop.pow_left c).symm).gcd_mul_left_cancel w]
    exact Nat.gcd_dvd_left ..
  rw [mul_comm,hw]
  exact Nat.mul_dvd_mul_left _ vw

/-- The classical bound requires only one nontrivial divisor of `c`
coprime to the observation radix. -/
theorem classical_of_coprime_divisor {b c p r u : ℕ} (hb : 1<b) (hc : 1<c)
    (hp : 0<p) (hr : 0<r) (hbc : b.Coprime c) (hu : 1<u) (du : u∣c)
    (cop : (b^p*r).Coprime u) (width : r<b^(p*(c-1))) :
    let B := b^p*r
    let x := StonehamStatements.stoneham b c
    let D := classicalDefect c r B
    (limsup (radixDiscrepancy B x) atTop ≤ D) ∧ D<1 ∧
    ∀ L w : ℕ, w<B^L →
      0<(1-D)/(B:ℝ)^L ∧ (1-D)/(B:ℝ)^L ≤ liminf (SimpleNormalityKernel.wordFreq B L x w) atTop := by
  have bp : 0<b^p*r := by positivity
  obtain ⟨U,v,split,clean,dv,du'⟩ := residual_factor bp (by omega : 0<c) du cop
  have Upos : 0<U := by
    by_contra! h
    rw [show U=0 by omega,zero_mul] at split
    omega
  exact classical hb hc hp hr hbc (hu.trans_le (Nat.le_of_dvd Upos du')) split clean dv width


/-- The binary Stoneham number in every observation radix `5*2^p` with `p≥2`. -/
theorem stoneham_23 {p : ℕ} (hp : 2≤p) :
    let B := 5*2^p
    let x := StonehamStatements.stoneham 2 3
    let D := classicalDefect 3 5 B
    (limsup (radixDiscrepancy B x) atTop ≤ D) ∧ D<1 ∧
    ∀ L w : ℕ, w<B^L →
      0<(1-D)/(B:ℝ)^L ∧ (1-D)/(B:ℝ)^L ≤ liminf (SimpleNormalityKernel.wordFreq B L x w) atTop := by
  have cop : (2^p*5).Coprime 3 := ((show Nat.Coprime 2 3 by decide).pow_left p).mul_left (by decide)
  have width : 5 < 2^(p*(3-1)) :=
    (show 5<2^4 by decide).trans_le (Nat.pow_le_pow_right (by decide) (by omega))
  simpa only [mul_comm (2^p) 5] using classical (b:=2) (c:=3) (r:=5) (u:=3) (v:=1) (t:=0)
    (by decide) (by decide) (by omega : 0<p) (by decide) (by decide) (by decide) (by decide) cop (one_dvd _) width

/-- The ternary Stoneham number with parameter five in radix six. -/
theorem stoneham_35_radix6 :
    let x := StonehamStatements.stoneham 3 5
    let D := classicalDefect 5 2 6
    (limsup (radixDiscrepancy 6 x) atTop ≤ D) ∧ D<1/2 ∧
    ∀ L w : ℕ, w<6^L →
      0<(1-D)/(6:ℝ)^L ∧ (1-D)/(6:ℝ)^L ≤ liminf (SimpleNormalityKernel.wordFreq 6 L x w) atTop := by
  have bounds := classical (b:=3) (c:=5) (r:=2) (p:=1) (u:=5) (v:=1) (t:=0)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide)
  refine ⟨bounds.1,?_,bounds.2.2⟩
  have num : (2:ℝ)^5 < (6:ℝ)^2 := by norm_num
  have logineq := Real.log_lt_log (by positivity) num
  rw [Real.log_pow, Real.log_pow] at logineq
  norm_num at logineq
  have logpos : 0<Real.log 6 := Real.log_pos (by norm_num)
  change classicalDefect 5 2 6<1/2
  unfold classicalDefect
  norm_num
  rw [← mul_div_assoc,div_lt_iff₀ logpos]
  linarith

end NormalityChecker.CrossRadixStoneham
