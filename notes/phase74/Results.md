# Phase 74 results: Pell parity, ternary grids, balanced-ternary allocation and finite orthogonality for logarithm subsums

This note records the results of Phase 74 that are complete as stated, with their exact hypotheses, proofs and the evidence attached to each. It names no recurring digit for √2, φ, *e*, π or log 2 and changes no benchmark. Every unproved step is marked **Open** where it occurs. None of the proofs below has been refereed.

**Evidence labels.** *Kernel-verified* means a Lean 4 proof in this repository, checked with the project's three standard axioms. *Paper proof* means a written proof without formalization. *Finite certificate* means an exact finite computation that can be rerun. *External input* means a cited theorem used as a hypothesis. *Open* means unproved.

| § | Result | Evidence | Lean file | Certificate |
|---|---|---|---|---|
| 1 | Odd Pell rows and their doubles: exponent update, quadratic update of residues, exact floor parity, return of a ternary 1 | Kernel-verified; densities are a Paper proof | [Phase74Blind.lean](../../NormalityChecker/Phase74Blind.lean) | [pell_odd_rows.py](certificates/pell_odd_rows.py) |
| 2 | Two cuts of a selected Pell row: exact sign test, bounded return, conditional recurrence criteria | Kernel-verified | [Phase74Pair.lean](../../NormalityChecker/Phase74Pair.lean) | none needed |
| 3 | Grid transfer for shifted ternary windows on odd Pell rows | Kernel-verified | [Phase74Grid.lean](../../NormalityChecker/Phase74Grid.lean) | none needed |
| 4 | Allocation of balanced-ternary corrections between *z* and 2*z*; initialized Padé rows for *e* | Kernel-verified; two controls are Paper proofs | [Phase74Allocation.lean](../../NormalityChecker/Phase74Allocation.lean) | none needed |
| 5 | Exact finite orthogonality for a menu of logarithm terms; almost-sure ternary normality under a summable schedule | §5.4 Kernel-verified; §5.5 Paper proof | [Phase74Bessel.lean](../../NormalityChecker/Phase74Bessel.lean) | [menu_orthogonality_arith.py](certificates/menu_orthogonality_arith.py), [menu_orthogonality_gram.py](certificates/menu_orthogonality_gram.py) |
| 6 | A signed Lambert sum with balanced bits: coefficient identity, enclosure of the limiting 00 probability, conditional digit-pair law | §6.1 Paper proof; §6.2 Finite certificate; §6.3 External input | none | [lambert_signed_enclosure.py](certificates/lambert_signed_enclosure.py) |

**Conventions.** For a real *y* and *i* ≥ 0, trit(*y*, *i*) = ⌊3·{3ⁱ*y*}⌋ is the ternary digit in fractional position *i* + 1. The *cut* *i* precedes that position. Put *F*ₓ(*i*) = ⌊3ⁱ·2*x*⌋. Then *F*ₓ(*i* + 1) = 3*F*ₓ(*i*) + trit(2*x*, *i*), because ⌊3ʲ*y*⌋ = 3⌊3ʲ⁻¹*y*⌋ + trit(*y*, *j* − 1). All logarithms *j*(*n*) are integer logarithms to base 3.

---

## 1. Odd Pell rows and their doubles

**Setting.** Let *p*₀ = 1, *q*₀ = 0, *p*ₙ₊₁ = *p*ₙ + 2*q*ₙ, *q*ₙ₊₁ = *p*ₙ + *q*ₙ, so that (1 + √2)ⁿ = *p*ₙ + *q*ₙ√2. Put *P*ₙ = *p*ₙ*q*ₙ, *A*ₙ = *p*ₙ² + 2*q*ₙ², *j*(*n*) = ⌊log₃ *P*ₙ⌋ and *c*ₙ = *j*(*n*) − 3 for *n* ≥ 3. Write *x* = √2 and *F*(*i*) = *F*_√2(*i*) = ⌊3ⁱ·2√2⌋ = ⌊√(8·9ⁱ)⌋.

**Theorem 1.1 (identities).** *Kernel-verified.* For all *n*:

1. *p*ₙ² − 2*q*ₙ² = (−1)ⁿ and *A*ₙ² = 8*P*ₙ² + 1.
2. *p*₂ₙ = *A*ₙ, *q*₂ₙ = 2*P*ₙ, hence *P*₂ₙ = 2*A*ₙ*P*ₙ and *P*₂ₙ² = 32*P*ₙ⁴ + 4*P*ₙ².
3. *p*ₙ is odd and *q*ₙ ≡ *n* (mod 2). For odd *n*, *P*ₙ is odd and prime to 3.
4. gcd(*P*ₙ, *A*ₙ) = 1.

*Proof.* (1) The norm is multiplicative and (1 + √2) has norm −1. Also *A*ₙ² − 8*P*ₙ² = (*p*ₙ² + 2*q*ₙ²)² − 8*p*ₙ²*q*ₙ² = (*p*ₙ² − 2*q*ₙ²)² = 1. (2) Squaring *p*ₙ + *q*ₙ√2 gives *p*₂ₙ = *p*ₙ² + 2*q*ₙ² and *q*₂ₙ = 2*p*ₙ*q*ₙ. Then *P*₂ₙ² = 4*A*ₙ²*P*ₙ² = 4(8*P*ₙ² + 1)*P*ₙ². (3) *p*ₙ₊₁ ≡ *p*ₙ (mod 2) gives *p*ₙ odd, and then *q*ₙ₊₁ ≡ 1 + *q*ₙ. The pair (*p*ₙ, *q*ₙ) mod 3 has period 8, namely (1,0), (1,1), (0,2), (1,2), (2,0), (2,2), (0,1), (2,1). Neither entry vanishes at odd indices. (4) Any common divisor divides *A*ₙ² − 8*P*ₙ² = 1. ∎

**Theorem 1.2 (fixed exponent update).** *Kernel-verified.* Let *n* ≥ 3 and *c* = *c*ₙ, *c*′ = *c*₂ₙ. Then *j*(2*n*) = 2*j*(*n*) + *k* with *k* ∈ {1, 2, 3}, so *c*′ = 2*c* + *k* + 3. Moreover, for every *n*, *c* and *k*,

```math
3^{2c+k+3}A_n \equiv 3^{k+3}A_n\,(3^cA_n \bmod P_n)^2 \pmod{P_n}.
```

*Proof.* Write *j* = *j*(*n*), so 3ʲ ≤ *P*ₙ < 3ʲ⁺¹. By Theorem 1.1(2), *P*₂ₙ² ≥ 32·3⁴ʲ > 3⁴ʲ⁺³ and *P*₂ₙ² < 36·3⁴ʲ⁺⁴ < 3⁴ʲ⁺⁸. If 3ʲ′ ≤ *P*₂ₙ < 3ʲ′⁺¹, then 2*j*′ ≤ 4*j* + 7 and 2*j*′ + 2 > 4*j* + 3, which give 2*j* + 1 ≤ *j*′ ≤ 2*j* + 3. For the congruence, *A*ₙ² ≡ 1 (mod *P*ₙ) by Theorem 1.1(1). Hence (3ᶜ*A*ₙ mod *P*ₙ)² ≡ 3²ᶜ and 3ᵏ⁺³*A*ₙ·3²ᶜ = 3²ᶜ⁺ᵏ⁺³*A*ₙ. ∎

**Theorem 1.3 (exact floor parity on odd rows).** *Kernel-verified.* Let *m* be odd with *P*ₘ > 1 and let 3ⁱ ≤ *A*ₘ. Then

```math
F(i)=\Big\lfloor \frac{3^iA_m}{P_m}\Big\rfloor,\qquad
F(i)\equiv 1+\big(3^iA_m \bmod P_m\big)\pmod 2 .
```

*Proof.* Put *a* = *A*ₘ, *b* = *P*ₘ, *s* = 3ⁱ, so *a*² = 8*b*² + 1, 1 ≤ *s* ≤ *a*. Since *b* is prime to 3 and to *a*, and *b* > 1, *b* does not divide *sa*. Write *sa* = *bm′* + *r* with 0 < *r* < *b*. We show *m′* ≤ √8·*s* < *m′* + 1, which gives ⌊√8 *s*⌋ = *m′*.

Upper bound: (*m′* + 1)*b* > *sa*, and (*sa*)² = *s*²(8*b*² + 1) > 8*s*²*b*², so (*m′* + 1)*b* > √8 *sb*. Lower bound: (*bm′*)² = (*sa* − *r*)² = 8*s*²*b*² + *s*² − 2*rsa* + *r*². We have *rsa* ≥ *sa* ≥ *s*² (as *r* ≥ 1 and *a* ≥ *s*) and *rsa* ≥ *ra* > *rb* > *r*² (as *a* > *b* > *r*). Hence *s*² + *r*² ≤ 2*rsa*, which gives (*bm′*)² ≤ 8*s*²*b*².

Since *b* is odd, *N* = *bm′* + (*N* mod *b*) with *N* = *sa* forces *m′* ≡ *N* + (*N* mod *b*) (mod 2). Here *N* is odd because *a* = *p*² + 2*q*² is odd. ∎

**Theorem 1.4 (a parity disagreement forces a middle trit).** *Kernel-verified.* For every real *x* and integers *c* ≤ *d* with *F*ₓ(*c*) ≢ *F*ₓ(*d*) (mod 2), there is *i* with *c* ≤ *i* < *d* and trit(2*x*, *i*) = 1.

*Proof.* From *F*ₓ(*i* + 1) = 3*F*ₓ(*i*) + trit(2*x*, *i*) and trit ∈ {0, 1, 2}, the parity changes at step *i* exactly when the trit is 1. If the endpoint parities differ, some step changes parity. ∎

**Theorem 1.5 (odd row and its double).** *Kernel-verified*, as `NormalityChecker.Phase74Blind.main`. Let *n* ≥ 3 be odd, *c* = *c*ₙ, *c*′ = *c*₂ₙ. Then:

1. *c*′ = 2*c* + *k* + 3 with *k* ∈ {1, 2, 3}, and *R*₂ ≡ 3ᵏ⁺³*A*ₙ*R*₁² (mod *P*ₙ), where *R*₁ = 3ᶜ*A*ₙ mod *P*ₙ and *R*₂ = 3ᶜ′*A*ₙ mod *P*ₙ.
2. *F*(*c*) ≡ 1 + *R*₁ (mod 2).
3. *F*(*c*′) ≡ 1 + (3ᶜ′*A*₂ₙ₋₁ mod *P*₂ₙ₋₁) (mod 2).
4. If *F*(*c*) ≢ *F*(*c*′) (mod 2), then trit(2√2, *i*) = 1 for some *c* ≤ *i* < *c*′.

*Proof.* (1) is Theorem 1.2. (2) By Theorem 1.3 with *m* = *n*, once 3ᶜ ≤ *A*ₙ. Indeed 3ᶜ ≤ 3ʲ ≤ *P*ₙ < *A*ₙ, and *P*ₙ ≥ *P*₃ = 35 > 1. (3) The row 2*n* is even, so Theorem 1.3 is applied to the odd row 2*n* − 1, which satisfies *P*₂ₙ₋₁ > 1. It remains to check 3ᶜ′ ≤ *A*₂ₙ₋₁. We have *P*ₘ₊₁ ≤ 9*P*ₘ for *m* ≥ 1, because *q*ₘ ≤ *p*ₘ ≤ 2*q*ₘ gives *p*ₘ₊₁ ≤ 3*p*ₘ and *q*ₘ₊₁ ≤ 3*q*ₘ. Therefore 27·3ᶜ′ = 3ʲ⁽²ⁿ⁾ ≤ *P*₂ₙ ≤ 9*P*₂ₙ₋₁ < 9*A*₂ₙ₋₁. (4) is Theorem 1.4 with *x* = √2. ∎

**Proposition 1.6 (densities of the update classes).** *Paper proof.* Let *S*ₖ be the set of odd *n* ≥ 3 with *j*(2*n*) = 2*j*(*n*) + *k*. Put *c*₀ = (5/2)log₃ 2 = 1.577324… Among odd *n* the natural densities of *S*₁, *S*₂, *S*₃ are 1 − *c*₀/2 = 0.211338…, 1/2 and (*c*₀ − 1)/2 = 0.288662…. Among all positive integers they are half of these.

*Proof.* With α = 1 + √2 and ᾱ = 1 − √2 = −α⁻¹, the exact formula *P*ₙ = (α²ⁿ − α⁻²ⁿ)/(4√2) holds, and 4√2 = 2⁵ᐟ². Put θ = log₃ α. Then log₃ *P*ₙ = 2*n*θ − *c*₀ + *O*(α⁻⁴ⁿ), and likewise log₃ *P*₂ₙ = 4*n*θ − *c*₀ + *O*(α⁻⁴ⁿ) = 2 log₃ *P*ₙ + *c*₀ + *O*(α⁻⁴ⁿ). With *f* = {log₃ *P*ₙ}, *k* = ⌊2*f* + *c*₀ + ε⌋ with ε → 0. So *k* = 1 for *f* < (2 − *c*₀)/2, *k* = 2 for *f* in [(2 − *c*₀)/2, (3 − *c*₀)/2), and *k* = 3 otherwise. The number θ is irrational: α*ᵐ* = 3ʳ would give norms ±1 = 9ʳ, forcing *r* = 0. For *n* = 2*t* + 1 we have *f* = {4*t*θ + (2θ − *c*₀) + *o*(1)}, and Weyl's theorem applies because 4θ is irrational. The interval endpoints form a set of measure zero, so the vanishing perturbations do not change the densities. ∎

**Finite certificate.** [pell_odd_rows.py](certificates/pell_odd_rows.py) checks, in exact integer arithmetic, Theorem 1.1, the floor lemma behind Theorem 1.3 and the parity formulas for all odd *n* up to a given bound, and reports the statistics below. Run with `python3 -I -B -S pell_odd_rows.py 1501`, in both ordinary and `-O` mode, it gives the same output. It reports no failure through *n* ≤ 1501 (750 odd rows). The counts of odd rows in *S*₁, *S*₂, *S*₃ are 159, 373, 218 and the numbers of parity disagreements are 67, 201, 110. The same formula applied to even rows fails 35,323 times in 64,930 tests. These are finite measurements. They prove nothing at infinity.

**Scope and limits.**

* Theorem 1.5 gives a necessary link, not a recurrence. A disagreement of floor parities between the two cuts forces a middle trit of 2√2 inside the window, and by `middle_iff_outer` in [Phase72Parity.lean](../../NormalityChecker/Phase72Parity.lean) a recurring middle trit of 2√2 is equivalent to recurring outer trits 0 and 2 of √2. No lower bound on the number of disagreements is proved. **Open.**
* The converse of Theorem 1.5(4) fails at the level of digit sequences, by an elementary count. For any real *x*, the parity of *F*ₓ(*i*) changes at step *i* exactly when trit(2*x*, *i*) = 1, so the parities at *c* and *c*′ differ exactly when [*c*, *c*′) contains an odd number of 1s among the digits of 2*x*. The same count applies to any ternary sequence *d* in place of the digits of 2*x*. If *d* has no 1s, or if its 1s occur only as adjacent pairs at positions (*m*, *m* + 1) with *m* + 1 never equal to a cut endpoint *c* or *c*′, then every window contains an even number of 1s and no disagreement ever occurs, although the pairs recur infinitely often. A single isolated 1 is seen by every window that contains it, so one digit is counted once for each overlapping row. Counts of disagreements therefore do not count distinct digits, and agreement does not imply that the tail is free of 1s. A proof of recurrence must use arithmetic specific to √2.
* Any averaging over a complete or symmetric residue system is exactly 1/2. If *P* is odd and *y*(*x*) = 3ᵏ⁺³*A x*² mod *P*, then *y*(*P* − *x*) = *y*(*x*), while *x* and *P* − *x* have opposite parities. The question is which of ±*x* the canonical residue 3ᶜ*A*ₙ mod *P*ₙ is. That is one point per modulus.
* A sufficient joint condition, in terms of six Fourier frequencies on the two scales, is: let *u* = {3ᶜ√2}, *v* = {3ᶜ′√2} and let *M*_W(*h*₁, *h*₂) be the average of exp(2π*i*(*h*₁*u* + *h*₂*v*)) over a window *W* of indices in some *S*ₖ. If for arbitrarily late nonempty windows *W*,
  2 Re *M*_W(1, −1) − 2 Re *M*_W(1, 1) + Re *M*_W(2, 0) + Re *M*_W(0, 2) − ½ Re *M*_W(2, 2) − ½ Re *M*_W(2, −2) < 1,
  then the digit 1 recurs in 2√2. A uniform equidistribution model gives left side 0. That joint estimate for √2 is **Open**.
  *Proof.* Put *w* = sin 2π*u* · sin 2π*v* and *G* = *w* − *w*². Agreement of ⌊2*u*⌋ and ⌊2*v*⌋ forces *w* ≥ 0, since *F*(*c*) mod 2 = ⌊2{3ᶜ√2}⌋, so *G* ≥ 0. The product-to-sum expansion gives 4*G* = 2cos 2π(*u* − *v*) − 2cos 2π(*u* + *v*) + cos 4π*u* + cos 4π*v* − ½cos 4π(*u* + *v*) − ½cos 4π(*u* − *v*) − 1. If the stated inequality holds on a window, the window average of *G* is negative, so some row of the window has *G* < 0, hence a strict disagreement, hence a middle trit by Theorem 1.5(4). ∎

---

## 2. Two cuts of a selected Pell row

The file [Phase74Pair.lean](../../NormalityChecker/Phase74Pair.lean) (namespace `NormalityChecker.Phase74Pair`) builds on the Phase 71 initialized Pell rows (`pp`, `qq`, `PP`, `jj`, `tt`) and on `NormalityChecker.Phase72Parity`.

**Definitions.** Let *M* = *P*ₙ, *H* = *A*ₙ, *j* = ⌊log₃ *M*⌋, *s* = 3ʲ. A row *n* is *selected* when *n* mod 12 ∈ {7, 11} and 3⁶*s*⁸ ≤ *M*⁸ < 3⁷*s*⁸. Put *B* = *H*/3 and *R* = *sH* mod *M*. Let *V* be the unique integer in [0, *MB*) with *V* ≡ 9*R*² (mod *M*) and *V* + 9*s*² ≡ 0 (mod *B*). Put *j*′ = *j*(2*n*) and *C*ₙ = (−1)^(*R* + *V*(*V*+1)/2).

**Theorem 2.1.** *Kernel-verified.* For selected *n*:

1. *H* is divisible by 3, *B* > 0, *M* and *B* are coprime to each other and to 6, and *j*′ = 2*j* + 3.
2. *F*(*j*) is odd exactly when *R* is even, and *F*(*j*′) is odd exactly when *V* mod 4 ∈ {0, 3}.
3. *C*ₙ = −1 exactly when *F*(*j*) ≢ *F*(*j*′) (mod 2), exactly when the number of cuts *i* with *j* ≤ *i* < *j*′ and trit(2√2, *i*) = 1 is odd.
4. (*bounded return*) If *C*ₙ = −1, there is *i* with *j* ≤ *i* < *j*′, trit(2√2, *i*) = 1, and trit(√2, *i*) = 2 when *R* is even and trit(√2, *i*) = 0 when *R* is odd.

**Proof outline.** The formal proof is the authority. The steps are: the finite eighth-power test and the norm *H*² = 8*M*² + 1 give 11*M* < 4*H*, *H* ≤ 3*M*, 20*s* < 9*M*, 3*M* < 8*s*, hence 27*s*² < *M*′ < 50*s*² for *M*′ = *P*₂ₙ = 2*MH* and *j*′ = 2*j* + 3 with 3ʲ′ = 27*s*². The moduli *M*, *H* are 3 mod 4 and *H* is 3 or 6 modulo 9. Chinese remaindering on the coprime pair (*M*, *B*) gives *V*. Since *H*′ = *A*₂ₙ = 2*H*² − 1 ≡ 1 (mod *M*), 3*V* ≡ 3ʲ′*H*′ (mod *MH*). The floor identity in the proof of Theorem 1.3 reads both floors exactly. It needs the size bound and nondivisibility, which also hold for the double since its denominator is even and 3ʲ′*H*′ is odd. We obtain *F*(*j*) from the modulus *M*, and *F*(*j*′) = ⌊*q*/2⌋ with *q* = ⌊3ʲ′*H*′/(*MH*)⌋, because *P*₂ₙ = 2*MH*. Reduction modulo 4 gives the parity of ⌊*q*/2⌋ in terms of *V* mod 4. The identity *V*(*V* + 1)/2 even ⇔ *V* mod 4 ∈ {0, 3} yields the sign. The count statement is induction using Theorem 1.4 and the parity-change criterion. Part 4 follows from the first parity change: it occurs at a cut with a trit-1 of 2√2, and the Phase 70 crossing identities identify the outer trit of √2 at the same cut.

**Theorem 2.2 (conditional recurrence).** *Kernel-verified*, with no density or independence assumption. Let `LateRows p` mean that for every *L* there is a selected *n* ≥ *L* with *p*(*n*).

* If LateRows (*R* even, or *V* mod 4 ∈ {0, 3}), then the digit 2 occurs in √2 at arbitrarily late positions.
* If LateRows (*R* odd, or *V* mod 4 ∈ {1, 2}), then the digit 0 occurs in √2 at arbitrarily late positions.
* If LateRows (*C*ₙ = −1), then the digits 1 of 2√2, and 0 and 2 of √2, all occur at arbitrarily late positions.
* The last hypothesis follows if, for every *L*, there is a finite set *S* of selected indices ≥ *L* with Σ_{*n*∈*S*} *C*ₙ < |*S*|.

**Open.** No arbitrarily late success is proved in any of these cases. The row selection (density 1/48 among all rows by an eighth-power log test) is used only as a finite condition. Its density, which rests on equidistribution, is not formalized and not needed for Theorem 2.2.

**Controls** (in the Lean file). A second lift *V* + 2*MB* passes both congruences and reverses the second parity prediction (`false_lift`). Row 47 (cuts 73 and 149) has sign +1, yet a trit 1 of 2√2 at cut 74, so a return can occur without a mismatch. Row 95 (cuts 150 and 303) has sign −1 and shows the bounded return. These two are finite statements about single rows.

---

## 3. Grid transfer for shifted ternary windows

The file [Phase74Grid.lean](../../NormalityChecker/Phase74Grid.lean) contains purely arithmetic transfer lemmas, valid for every real *z*, and their specialization to odd Pell rows. In this section *d*ᵢ(*y*) = ⌊3ⁱ*y*⌋ mod 3 is the *i*-th ternary digit after the point, *Q* = 3ᵐ, and *w* = ⌊*Q*{*z*}⌋ is the integer formed by the first *m* digits of *z*. For a set of digits, *B*_d is the set of integers in [0, *Q*) whose *m* ternary digits all differ from *d*. Let δ be real, *k* an integer and *Y* = *Q*{*z*} + δ + *Qk* a real with 0 ≤ *Y* < *Q*. Put *U* = ⌊*Y*⌋ and *V*₋ = ⌊*Y* − ½⌋ mod *Q*.

**Theorem 3.1.** *Kernel-verified.*

1. If 0 ≤ δ ≤ 40/81 and *d*ᵢ(*z*) ≠ 2 for 1 ≤ *i* ≤ *m* + 4, then *U* = *w* and *w* ∈ *B*₂.
2. If 1/162 ≤ δ ≤ 1/2 and *d*ᵢ(*z*) ≠ 0 for 1 ≤ *i* ≤ *m* + 4, then *V*₋ = *w* ∈ *B*₀. The reduction mod *Q* absorbs the wrap. No range condition on *Y* is needed here.
3. If 0 ≤ δ < 1, then *U* ∈ {*w*, (*w* + 1) mod *Q*}. Consequently, for every *d* ∈ {0, 1, 2}: if *U* lies outside *B*_d ∪ ((*B*_d + 1) mod *Q*), then *d* occurs among *d*₁(*z*), …, *d*ₘ(*z*).
4. |*B*_d| ≤ 2ᵐ for *d* ∈ {0, 1, 2}, and |*B*_d ∪ ((*B*_d + 1) mod *Q*)| ≤ 2ᵐ⁺¹ − 1 for *m* ≥ 1. The wrap pairs (3ᵐ − 2, 3ᵐ − 1) for *d* = 0, (3ᵐ − 1, 0) for *d* = 1 and (0, 1) for *d* = 2 show that the union genuinely wraps.
5. (*collision bound*) Let *R* be a finite nonempty collection of *N* rows with integer values in [0, *Q*), let *c*_b be the number of rows with value *b*, and let *A* be a set of at most *K* values. By Cauchy–Schwarz at most √(*K* Σ_b *c*_b²) rows have a value in *A*. Hence if *K* Σ_b *c*_b² < *N*², or if more than *K* distinct values occur, some row has its value outside *A*.
6. (*Pell rows*) Let *p*² − 2*q*² = −1 with *q* > 0, *M* = *pq*, *s* = 3ʲ, 3⁶*s*⁸ ≤ *M*⁸ < 3⁷*s*⁸ and 1 ≤ *m* ≤ *j*. Put *r* = (2*Qsp*² + (*Q* + 2)*s*) mod 2*QM*, *U*_grid = ⌊*r*/(2*M*)⌋ and *V*_grid = ⌊(*r* − *M*)/(2*M*)⌋ mod *Q*. Then *Y* = *r*/(2*M*) has the form *Q*{*s*√2} + δ + *Qk* with 0 ≤ *Y* < *Q*, ⌊*Y*⌋ = *U*_grid, and the displacement δ = *s*/*M* + *Q*(*s*/*M*)/(2(*p* + √2*q*)²) satisfies 1/3 < δ < 0.484. Consequently: if *U*_grid ∉ *B*₂ then √2 has a digit 2 at some position *j* + *i* with 1 ≤ *i* ≤ *m* + 4; if *V*_grid ∉ *B*₀ then √2 has a digit 0 at some position *j* + *i* with 1 ≤ *i* ≤ *m* + 4; and a *U*_grid outside the wrapped set for *d* gives the digit *d* at some position *j* + *i* with 1 ≤ *i* ≤ *m*. (*Collection form for the digit 2.*) For a finite collection of such rows, with the same *m* and *U*_grid-values having counts *c*_b, if |*B*₂|·Σ_b *c*_b² < *N*² (in particular if more than 2ᵐ distinct values occur), then some row has a digit 2 of √2 at a position *j* + *t* with 1 ≤ *t* ≤ *m* + 4. This is item 5 combined with the first consequence. Analogous collection forms for the digit 0 follow in the same way from item 5, but only the digit 2 form is stated as a separate theorem in the file.

*Proof of items 1 to 3.* Since *Q*{*z*} = *w* + {3ᵐ*z*}, we have *Y* = *w* + {3ᵐ*z*} + δ + *Qk*. (1) The digits *d*ₘ₊₁(*z*), …, *d*ₘ₊₄(*z*) are the first four digits of {3ᵐ*z*}. If none is 2, then {3ᵐ*z*} < 0.1111₃ + 3⁻⁴ = 40/81 + 1/81 = 41/81, so {3ᵐ*z*} + δ < 1 for δ ≤ 40/81, hence ⌊*Y*⌋ = *w* + *Qk*. Since ⌊*Y*⌋ and *w* both lie in [0, *Q*), *k* = 0 and *U* = *w*. The digits of *w* are *d*₁(*z*), …, *d*ₘ(*z*), none of which is 2. (2) If none of those four digits is 0, then {3ᵐ*z*} ≥ 0.1111₃ = 40/81, so {3ᵐ*z*} + δ − ½ ≥ 40/81 + 1/162 − 1/2 = 0 and < 1, hence ⌊*Y* − ½⌋ = *w* + *Qk* and its residue modulo *Q* is *w*. (3) {3ᵐ*z*} + δ lies in [0, 2), so ⌊*Y*⌋ ≡ *w* or *w* + 1 (mod *Q*), and ⌊*Y*⌋ ∈ [0, *Q*). If the digits *d*₁(*z*), …, *d*ₘ(*z*) all differ from *d*, then *w* ∈ *B*_d and so *U* ∈ *B*_d ∪ ((*B*_d + 1) mod *Q*). (4) is counting: a word with a forbidden digit has two choices for each of its *m* places. The union with its translate has at most 2ᵐ⁺¹ − 1 elements because *B*_d and its translate share an element, namely 3ᵐ − 1, 0 and 1 for *d* = 0, 1 and 2 respectively. (5) is Cauchy–Schwarz: Σ_{b∈A} *c*_b ≤ √(|*A*| Σ *c*_b²). ∎

*Proof of item 6, outline.* The formal proof is the authority. The identity *p*² − 2*q*² = −1 turns *Q*·*s*√2 into the exact rational (2*Qsp*² + (*Q* + 2)*s*)/(2*M*) up to the displacement δ. Reduction modulo *Q* gives *r*/(2*M*) with *r* the residue modulo 2*QM*. The displacement bounds use *s*/*M* ≤ 3^(−3/4) < 0.44, *Q* ≤ *s* ≤ *M* and (*p* + √2*q*)² ≥ 5*M*. Items 1 to 3 then apply with the stated ranges of δ, since 1/3 < δ < 0.484 < 40/81 and δ > 1/162.

**Non-vacuity** (*Finite certificates*). For *n* = 47, *j* = 73: *U*_grid at *m* = 3 equals (102)₃, which has a 2 and exhibits a 2 in √2 among positions 74 to 80, and *V*_grid at *m* = 2 equals (10)₃, which has a 0 and exhibits a 0 among positions 74 to 79.

**Open.** For families of rows whose minimum index tends to infinity, no collision estimate of the form in item 5 with *K* = 2ᵐ is proved for the numerators of item 6. The transfer lemmas apply equally to any surrogate tape, so no inference from them alone separates √2 from a fabricated tape. A proof must use the numerator of item 6. One successful row in each collection, with arbitrarily late collections, would already give recurrence of the corresponding digit.

---

## 4. Allocation of balanced-ternary corrections

The file [Phase74Allocation.lean](../../NormalityChecker/Phase74Allocation.lean) (namespace `Phase74Allocation`) works with a real *z*, the nearest integers *Aᵢ* = ⌊3ⁱ*z* + ½⌋, remainders *rᵢ* = 3ⁱ*z* − *Aᵢ* and corrections *cᵢ* = *Aᵢ*₊₁ − 3*Aᵢ*.

**Theorem 4.1 (allocation).** *Kernel-verified.* Let *z* be irrational and let *i* < *j* be consecutive occupied cuts, meaning *cᵢ* ≠ 0, *cⱼ* ≠ 0 and *cₖ* = 0 for *i* < *k* < *j*. Then

```math
\mathrm{trit}(z,i)=1 \iff c_i=c_j,\qquad \mathrm{trit}(2z,i)=1 \iff c_i\ne c_j .
```

In particular exactly one of the two digits is 1. (Equivalently: a hit of 1 in *z* or 2*z* is read from the successive occupied signs.) If *cᵢ* ≠ 0 then a consecutive occupied cut *j* exists.

*Proof.* Irrationality gives −½ < *rᵢ* < ½ and *rᵢ* ≠ 0, so *σᵢ* = sign *rᵢ* ∈ {±1} is defined. From 3*rᵢ* = *cᵢ* + *rᵢ*₊₁ with |*rᵢ*₊₁| < ½ and |3*rᵢ*| < 3/2 we get *cᵢ* ∈ {−1, 0, 1}. If *cᵢ* ≠ 0 then *cᵢ* = *σᵢ*, since *cᵢ* has the sign of 3*rᵢ* = *cᵢ* + *rᵢ*₊₁. If *cᵢ* = 0 then *rᵢ*₊₁ = 3*rᵢ*, so *σᵢ*₊₁ = *σᵢ*. Hence along an unoccupied stretch the sign persists, and at consecutive occupied cuts *σᵢ*₊₁ = *σⱼ* = *cⱼ*. If *cᵢ* ≠ 0 and no later cut were occupied, then *r*ₖ = 3ᵏ⁻ⁱ⁻¹*r*ᵢ₊₁ for all *k* > *i* would violate |*rₖ*| < ½.

Since 3ⁱ*z* = *Aᵢ* + *rᵢ* and 2*rᵢ* ∈ (−1, 1), ⌊3ⁱ*z*⌋ = *Aᵢ* + (*σᵢ* − 1)/2 and ⌊2·3ⁱ*z*⌋ = 2*Aᵢ* + (*σᵢ* − 1)/2. With *eᵢ* = (*σᵢ*₊₁ − 3*σᵢ* + 2)/2,

```math
\mathrm{trit}(z,i)=c_i+e_i,\qquad \mathrm{trit}(2z,i)=2c_i+e_i .
```

If *cᵢ* = 0 then *σᵢ*₊₁ = *σᵢ*, *eᵢ* = 1 − *σᵢ* ∈ {0, 2}, and neither digit is 1. If *cᵢ* = *σᵢ* = +1, then *eᵢ* = (*σᵢ*₊₁ − 1)/2, and trit(*z*, *i*) = 1 exactly when *σᵢ*₊₁ = +1, trit(2*z*, *i*) = 1 exactly when *σᵢ*₊₁ = −1. If *cᵢ* = *σᵢ* = −1, then *eᵢ* = (*σᵢ*₊₁ + 5)/2, and trit(*z*, *i*) = 1 exactly when *σᵢ*₊₁ = −1, trit(2*z*, *i*) = 1 exactly when *σᵢ*₊₁ = +1. So in both cases trit(*z*, *i*) = 1 iff *σᵢ*₊₁ = *cᵢ* and trit(2*z*, *i*) = 1 iff *σᵢ*₊₁ = −*cᵢ*. At consecutive occupied cuts *σᵢ*₊₁ = *cⱼ*. ∎

**Theorem 4.2 (window form).** *Kernel-verified* (`pair_sum`, `threshold`, `after_cut_iff`, `exact_count`, `avoidance`). Call the *plain* window sum *S* = Σ *cᵢ* over *a* ≤ *i* < *a* + *w* (target *z*), and the *twisted* window sum Σ (−1)^(*Aᵢ*₊₁) *cᵢ* over the same range (target 2*z*). For the chosen target *y* (*z* or 2*z*): the number of cuts *i* in the window with trit(*y*, *i*) = 1 equals the number of consecutive occupied pairs (*i*, *j*) with both ends in the window and a hit at *i*, plus one if the last occupied cut of the window is itself a hit. A window whose chosen sum has absolute value at least 2 contains a hit. A hit at *i* together with the next occupied cut *j* spans the window [*i*, *j*] whose chosen sum has absolute value exactly 2. Hence the digit 1 of *z* recurs if and only if for every *m* there is a plain window starting after *m* with |*S*| ≥ 2, and the digit 1 of 2*z* recurs if and only if the same holds for twisted windows. The failure of recurrence for *z* means that all sufficiently late consecutive occupied signs alternate. The failure for 2*z* means that they are eventually constant.

**Theorem 4.3 (initialized rows for *e*).** *Kernel-verified.* Let (*P*₀, *P*₁) = (1, 3), (*Q*₀, *Q*₁) = (1, 1) and *Z*ₖ₊₂ = (4*k* + 6)*Z*ₖ₊₁ + *Z*ₖ for *Z* = *P*, *Q*. Then *e* is irrational, the consecutive errors *Q*ₖ*e* − *P*ₖ have opposite signs, |*Q*ₖ*e* − *P*ₖ|*Q*ₖ₊₁ ≤ 2, and for every positive integer *d*, every *k* ≥ 2 and every *i* with 3ⁱ ≤ *Q*ₖ,

```math
\lfloor 3^i e/d + \tfrac12\rfloor=\Big\lfloor \frac{2\cdot3^iP_k+dQ_k}{2dQ_k}\Big\rfloor .
```

Consequently, with plain and twisted windows read from these exact quotients (`euler_row_tests`):

* the digit 1 recurs in *e* if and only if there are arbitrarily late successful plain windows for *d* = 1 on the initialized rows;
* the same holds for *e* with twisted windows and *d* = 2;
* the digit 1 recurs in 2*e* if and only if there are arbitrarily late successful twisted windows for *d* = 1.

Here a window on row *k* with cut *a* and width *w* is admissible when 3ᵃ⁺ʷ ≤ *Q*ₖ. No approximation, coprimality or sign hypothesis is supplied beyond the initialized rows. A row-5 example reaches cut 8 and has plain sum 2 for (*d*, *a*, *w*) = (1, 2, 2), twisted sum −2 for (1, 0, 3) and twisted sum −5 for (2, 2, 6). These are finite statements.

**Open.** For every cut *m*, exhibit *k* ≥ 2, *a* ≥ *m* and *w* with 3ᵃ⁺ʷ ≤ *Q*ₖ and a row sum of absolute value at least 2. Neither equivalence supplies this inequality.

**Control** (*Paper proof*). Choose digits ε_*j* ∈ {1, −1} at positions *j*² with all ε_*j* = 1, or alternating, and put *z* = Σ_*j* ε_*j* 3^(−*j*²). Then the balanced remainders have modulus below ½ and tend to zero at the square cuts, *z* is irrational, and the occupied signs are constant, respectively alternating. By Theorem 4.1, constant signs give a *z* with no digit 1 in 2*z* beyond some point, and alternating signs give a *z* with no digit 1 in *z* beyond some point. The control uses no Padé data. The allocation theorem alone therefore cannot force recurrence of either coordinate, and any proof for *e* must use the initialized Padé data.

---

## 5. Finite orthogonality for a menu of logarithm terms

**Setting.** log 2 = Σ_{*m* odd} 2/(*m*3ᵐ). For a level *t* ≥ 1 and *a* ∈ {0, 1, 2, 3} put *m* = 3ᵃ5ᵗ and

```math
q_{t,a}=\frac{2}{m\,3^{m}}=\frac{2\cdot3^{-n_{t,a}}}{5^t},\qquad n_{t,a}=3^a5^t+a .
```

All positions *n*_{*t*,*a*} lie in [5ᵗ, 27·5ᵗ + 3]. A *menu* at level *t* is a nonempty subset *E*ₜ of {0, *q*_{*t*,0}, …, *q*_{*t*,3}}, of size *m*ₜ ∈ {1, …, 5}. Let ε_*t* be uniform on *E*ₜ, independent over *t*. For a real *x* put *Y* = *x* − Σₜ ε_*t*. Write e(*z*) = exp(2π*iz*) and *L*ₛ = 4·5ˢ⁻¹.

**Lemma 5.1 (arithmetic).** *Finite certificate for s ≤ 9; Paper proof in general.*
(i) 3 has order *L*ₛ modulo 5ˢ. (ii) For *j* ≥ *n*_{*s*,*a*}: 3ʲ*q*_{*s*,*a*} ≡ (2·3^(*j*−*n*) mod 5ˢ)/5ˢ (mod 1). (iii) *n*_{*s*,0}, …, *n*_{*s*,3} are congruent to 1, 0, 3, 2 modulo 4. (iv) For distinct *e*, *e*′ in the full menu at level *s* there is an integer κ prime to 5 with 3ʲ(*e* − *e*′) ≡ 3ʲκ/5ˢ (mod 1) for all *j* ≥ 27·5ˢ + 3.

*Proof.* (i) 3⁴ = 81 ≢ 1 (mod 25), so 3 is a primitive root modulo 25, hence modulo every 5ˢ. (ii) 3ʲ*q* = 2·3^(*j*−*n*)/5ˢ with *j* − *n* ≥ 0. (iii) 5ˢ ≡ 1 (mod 4), so *n* ≡ 3ᵃ + *a* ≡ 1, 0, 3, 2. (iv) Take κ = 2(3^(−*n*_*a*) − 3^(−*n*_*a*′)) with inverses modulo 5ˢ, or κ = 2·3^(−*n*_*a*) if *e*′ = 0. Modulo 5, κ ≡ 2·3^(−*n*_*a*)(1 − 3^(*n*_*a* − *n*_*a*′)), and 3ᵈ ≡ 1 (mod 5) iff 4 | *d*; by (iii) 4 ∤ *n*_*a* − *n*_*a*′. ∎

**Lemma 5.2 (Gram entries).** Let *s*₁ < … < *s*ᵢ be levels and let *W* = [*P*, *P* + *M*) be a window with *P* > 27·5^(*s*ᵢ) + 3 and *L*_{*s*ᵢ} dividing *M*. For tuples *c* ≠ *c*′ of choices put *r*_*c* = Σ_*l* *c*_*l*, and let *t* be the largest level at which *c* and *c*′ differ. Then for every integer *h*

```math
G_{cc'}:=\frac1M\sum_{j\in W}\mathrm e\big(h3^j(r_c-r_{c'})\big)=\frac{c_{5^t}(h)}{\varphi(5^t)}\in\{0,\,-\tfrac14,\,1\},
```

where *c*_{5ᵗ}(*h*) is the Ramanujan sum. The value is 0 if 5ᵗ⁻¹ ∤ *h*, −1/4 if 5ᵗ⁻¹ ∥ *h*, and 1 if 5ᵗ | *h*.

*Proof.* By Lemma 5.1(iv) at each differing level, 3ʲ(*r*_*c* − *r*_*c*′) ≡ 3ʲκ/5ᵗ (mod 1) with κ = Σ_*l* κ_*l* 5^(*t*−*l*), which is a unit modulo 5 because only the top term is. Over *L*ₜ consecutive *j*, 3ʲκ runs once through the unit group modulo 5ᵗ (Lemma 5.1(i)), and *L*ₜ divides *M*. The average is therefore the normalized Ramanujan sum. ∎

**Lemma 5.3 (Bessel bound, uniform in the input).** In the setting of Lemma 5.2, for every real *x*′ and every integer *h* ≥ 1, with *D*_*c* = (1/*M*) Σ_{*j*∈*W*} e(*h*3ʲ(*x*′ − *r*_*c*)),

```math
\sum_c |D_c|^2 \le C_h:=\prod_{l:\ s_l\le v_5(h)+1} m_{s_l}\le 5^{v_5(h)+1}.
```

Hence if *c* is uniform on Π *E*_{*s*_*l*}, then E|*D*_*c*|² ≤ *C*ₕ ∏_{*l*≤*i*}(1/*m*_{*s*_*l*}) and P(|*D*_*c*| ≥ δ) ≤ E|*D*_*c*|²/δ².

*Proof.* Let *b*_*c*(*j*) = e(*h*3ʲ*r*_*c*) and *a*(*j*) = e(*h*3ʲ*x*′) on *W*. Then *MD*_*c* = ⟨*a*, *b*_*c*⟩ and ‖*a*‖² = *M*. The map *a* ↦ (⟨*a*, *b*_*c*⟩)_*c* has squared norm equal to that of the Gram matrix *M*·(*G*_{*cc*′}). By Schur's test it is at most *M* max_*c* Σ_{*c*′}|*G*_{*cc*′}|. By Lemma 5.2, |*G*| ≤ 1 and *G*_{*cc*′} = 0 unless *c*′ differs from *c* only at levels ≤ *v*₅(*h*) + 1, which leaves at most *C*ₕ tuples. So Σ_*c* *M*²|*D*_*c*|² ≤ *M*²*C*ₕ. ∎

**Theorem 5.4 (exact shell estimate).** *Kernel-verified*, as `Phase74Bessel.B2`. Let *k* ∈ ℕ, *M* = 5ᵏ, *L* = 4*M* and *h* ≠ 0 an integer with 5-adic valuation ν. Fix any real *x*, any schedule *I* of positive levels and an injective menu from *b* symbols into {0, four terms}. Let *d* be the number of offered levels *t* with ν + 2 ≤ *t* and *t* + 3 ≤ *k*, and let *U* be the sum of the offered subtractions. For every subset *J* of {0, …, *L* − 1},

```math
\mathbb E\left|\frac1L\sum_{j\in J}\mathrm e\big(h\,3^{M+j}(x-U)\big)\right|^2\le\frac{|J|}{L\,b^{d}} .
```

The expectation is over independent uniform choices at the offered levels. No independence of digits is used. The formal statement also proves the bound for every frozen choice of the other levels (`conditional_B`), and the count `window_count`: *d* ≥ (number of offers through *k*) − ν − 4.

*Scope.* The estimate averages over masks. For any prescribed mask choose *x* equal to its subtraction; then the phase is constant and the squared loss is one (`matched_loss`), so no individual-mask version holds when *d* > 0 and *b* > 1. Nothing here concerns the undeleted logarithm.

**Theorem 5.5 (almost-sure ternary normality under a summable schedule).** *Paper proof.* Let the menus *E*ₜ be as above. Let *s*₁ < *s*₂ < … be the levels with *m*ₜ ≥ 2 (offered levels), *ρ*_K = ∏_{l≤K} 1/*m*_{*s*_l}, *K*(*u*) = #{*l* : *s*_l ≤ *u*} and

```math
T(E)=\sum_{u\ge0} \rho_{K(u)} .
```

If *T*(*E*) < ∞, then for every real *x* the number *Y* = *x* − Σₜ ε_*t* is normal in base 3 with probability one.

*Proof.* Levels with *m*ₜ = 1 are deterministic and are absorbed into *x*. Fix *h* ≥ 1 and an integer *q* ≥ 40. For *P* ≥ 2*q* let ι(*P*) be the largest *l* ≥ 0 with *l* = 0, or 27·5^(*s*_l) + 3 < *P* and *L*_{*s*_l} ≤ *P*/(2*q*). Put *L*′ = *L*_{*s*_{ι(*P*)}} (and *L*′ = 1 if ι = 0) and *M*(*P*) = *L*′⌊*P*/(*qL*′)⌋ ∈ [*P*/(2*q*), *P*/*q*]. Let *P*₀ = 2*q*, *P*ₖ₊₁ = *P*ₖ + *M*(*P*ₖ) and *W*ₖ = [*P*ₖ, *P*ₖ₊₁), a tiling of [2*q*, ∞).

*Probability per window.* Condition on all choices except those at *s*₁, …, *s*_{ι(*P*ₖ)}. On *W*ₖ, *Y* = *x*′ − *r*_*c* with *x*′ fixed and *c* uniform. By Lemma 5.3 and Chebyshev, with *B*ₖ = (1/*M*) Σ_{*j*∈*W*ₖ} e(*h*3ʲ*Y*),

```math
\Pr(|B_k|\ge 1/q)\le q^2C_h\,\rho_{\iota(P_k)}.
```

*Summability.* For *q* ≥ 40, *L*_{*s*_l} ≤ *P*/(2*q*) is equivalent to 5^(*s*_l) ≤ 5*P*/(8*q*), and this implies 27·5^(*s*_l) + 3 < *P*. So ι(*P*) = *K*(⌊log₅(5*P*/(8*q*))⌋). At most 8*q* + 1 windows start in [5ᵘ, 5ᵘ⁺¹), and for them ι ≥ *K*(*u* − *c*_q) with *c*_q = ⌈log₅(8*q*)⌉. Since *K*(*u*) − *K*(*u* − *c*) ≤ *c* and each *m* ≤ 5, *ρ*_{*K*(*u*−*c*)} ≤ 5ᶜ *ρ*_{*K*(*u*)}. Therefore Σₖ *ρ*_{ι(*P*ₖ)} ≤ (8*q* + 1)(*O*_q(1) + 5^(*c*_q) *T*(*E*)) < ∞.

*Conclusion.* By Borel–Cantelli, almost surely only finitely many *k* have |*B*ₖ| ≥ 1/*q*. For *N* in *W*_{*k*\*}, |Σ_{*j*≤*N*} e(*h*3ʲ*Y*)| ≤ *P*₀ + Σ_{bad *k*} *M*ₖ + *N*/*q* + *M*_{*k*\*} = *O*_ω(1) + 2*N*/*q*. So limsup |(1/*N*) Σ_{*j*≤*N*} e(*h*3ʲ*Y*)| ≤ 2/*q*. Intersecting over *h* ≥ 1 and *q* ≥ 40 (and using conjugation for *h* < 0), the Weyl sums tend to 0 for all *h* ≠ 0, which is normality in base 3 by Wall's theorem. ∎

*Remarks.* (a) For the full five-option menu offered exactly on the set {*s*₁ < *s*₂ < …}, *T*(*E*) < ∞ if and only if Σ_K *s*_K 5^(−K) < ∞ (Abel summation). (b) For every fixed real *x*, P(*Y* normal) ∈ {0, 1}, since a change in finitely many choices adds a rational. (c) This note proves only the convergent side. The statement that divergence of *T*(*E*) allows one real *x* defeating every choice path, the discrepancy rates, and the existence of a computable choice sequence are not reproduced here. (d) Nothing is asserted for log 2 itself: the choice "no deletion at any level" is a single path, and it has probability zero as soon as infinitely many levels are offered.

**Finite certificate.** [menu_orthogonality_arith.py](certificates/menu_orthogonality_arith.py) checks Lemma 5.1 for *s* ≤ 9 (100 checks) with exact integers. **Finite measurement.** The floating-point program [menu_orthogonality_gram.py](certificates/menu_orthogonality_gram.py) checks every Gram entry of Lemma 5.2 against the Ramanujan prediction to 10⁻⁹, and the bound of Lemma 5.3, in four menu configurations (60 instances of choice of *x* and *h* ∈ {1, 2, 5, 7, 25}). Both scripts give identical output in ordinary and `-O` mode.

---

## 6. A signed Lambert sum with balanced bits

For a positive integer *k* put *B* = 2ᵏ and

```math
X_k=\sum_{d\ \mathrm{odd,\ squarefree}}\frac1{B^d+1}.
```

**6.1 Coefficient identity.** *Paper proof.* The series is absolutely convergent (its absolute value is at most Σ_{*d*≥1}(*B*ᵈ − 1)⁻¹), and

```math
X_k=\sum_{n\ge1}g(n)B^{-n},\qquad g(n)=(-1)^{[2\mid n]}\,2^{\omega(q)},\quad n=2^vq,\ q\ \text{odd},
```

where ω(*q*) is the number of distinct prime divisors of *q* and [2 | *n*] is 1 for even *n*, 0 otherwise.

*Proof.* Expand 1/(*z* + 1) = Σ_{*r*≥1} (−1)^(*r*−1) *z*^(−*r*) with *z* = *B*ᵈ. An odd squarefree *d* contributes (−1)^(*n*/*d*−1) at exponent *n* when *d* | *n*. For *n* = 2ᵛ*q*, the odd squarefree divisors of *n* are the squarefree divisors of *q*, and *n*/*d* is even exactly when *v* ≥ 1. So *g*(*n*) = (−1)^[2|*n*] times the number of squarefree divisors of *q*, which is 2^(ω(*q*)). ∎ The identity 1/(*z* + 1) = 1/(*z* − 1) − 2/(*z*² − 1) shows equivalently that the Lambert weight of the minus-denominator form is +1 on odd squarefree divisors, −2 on even squarefree divisors and 0 elsewhere. The sum is positive although its coefficients have both signs. At *n* = 2 the coefficient is −1.

**6.2 Limiting model and enclosure.** *Finite certificate.* Let λ = 1/*k* and let *T* = Σ_{*i*≥1} 2^(−*i*)*S*ᵢ with *S*ᵢ = *P*ᵢ⁺ − *P*ᵢ⁻ and all *P*ᵢ^± independent Poisson variables of mean λ/2. Put *p*ₖ = Pr({*T*} < 1/4). Exact rational arithmetic, with Taylor remainders for e^(−1/*k*) in alternating-series form and a collapsed-interval computation of the integer carry, encloses

| *k* | enclosure of *p*ₖ |
|---|---|
| 1 | [0.260287550, 0.260287552] |
| 2 | [0.302763426, 0.302763428] |
| 3 | [0.339621257, 0.339621259] |
| 4 | [0.366350758, 0.366350759] |

The script [lambert_signed_enclosure.py](certificates/lambert_signed_enclosure.py) also verifies the coefficient identity of 6.1 for *n* ≤ 2048, and exits with an error if it detects that the weight −1 is used where the weight −2 belongs at *n* = 2, if the exponent filter is wrong at 9, if the Taylor direction is wrong, or if the two independent enclosure routes (direct and via a parity identity) are not mutually consistent. The enclosure routes use only exact rational arithmetic.

**Bounds for every *k*.** *Paper proof.* Let *F*(*x*) = sgn cos 2π*x*. It equals +1 exactly on {*x*} in [0, 1/4) or (3/4, 1), outside a null set, so by the symmetry of the law of *T* under *x* ↦ −*x* we have E *F*(*T*) = 4*p*ₖ − 1. Write *T* = *S*₁/2 + (*S*₂ + *V*)/4 with *V* an independent copy of *T*. A column has characteristic function E e^(i*uS*) = exp(λ(cos *u* − 1)). The first column contributes E(−1)^(*S*₁) = e^(−2λ). In the second column, odd values of *S*₂ cancel in pairs ±*s* in the expectation of sgn cos(π(*s* + *v*)/2), and for even *s* this sign is cos(π*s*/2) sgn cos(π*v*/2). Since E cos(π*S*₂/2) = e^(−λ),

```math
4p_k-1=e^{-3\lambda}\,(1-2q_\lambda),\qquad q_\lambda=\Pr\{\cos(\pi T/2)<0\}.
```

Now cos(π*T*/2) < 0 forces |*T*| > 1, and E *T*² = λ/3, so 0 ≤ *q*_λ ≤ λ/3 by Chebyshev. Hence

```math
\frac{1+e^{-3\lambda}(1-2\lambda/3)}{4}\le p_k\le\frac{1+e^{-3\lambda}}{4},\qquad p_k>\frac14 .
```

The finite enclosure above refines this at *k* ≤ 4. These statements concern the limiting model only, not the digits of *X*ₖ.

**6.3 Digit law of *X*ₖ.** *External input, Paper proof.* Assume Ringer's joint transfer theorem (Theorem 3.6 with Definition 3.1, Lemma 3.2, Proposition 3.4 and Lemma 3.7 of *The Erdős–Borwein constant and the digits of Lambert series*, [Hexagon preprint 2612.01141v1](https://hexagonmath.org/pdf/2612.01141v1), unrefereed) holds for the weight *g* of 6.1 with *c* = 2, *r* = *k*, *t* = 1 and *S*₀ = {2}, where it identifies the empirical law of {*B*ᵐ*X*ₖ} with the law of {*T*}. Then every binary word has a positive limiting frequency, each bit has frequency 1/2, the four frequencies of 00, 01, 10, 11 are (*p*ₖ, 1/2 − *p*ₖ, 1/2 − *p*ₖ, *p*ₖ) with *p*ₖ > 1/4, so *X*ₖ is simply normal in base 2, not normal in base 2, and not simply normal in any base 2^ℓ with ℓ ≥ 2. The same limits hold along every fixed arithmetic progression of starting positions. The deduction from the transfer theorem uses: the law of {*T*} is invariant under doubling (2*T* = *S*₁ + *T*′ with *T*′ an independent copy), atomless, symmetric under reflection and ergodic for every power of doubling.

*Scope.* Nothing here is a theorem about *X*ₖ without Ringer's transfer. No effective rate or onset of convergence is claimed. The transfer theorem is not replayed formally here.

To pass from the *B* orbit to binary starts, write a start as *km* + *r*, 0 ≤ *r* < *k*. Each residue has the pushforward of the stated law under multiplication by 2ʳ, hence the same law by doubling invariance. For any stride *d*, simultaneous subsequential limits on its residue classes average to that law. Each is invariant under multiplication by 2ᵈ, so ergodicity forces them all to agree. Dyadic endpoints have mass zero. Cross-model review is not independent human peer review.

---

## 7. What these results do not establish

* No named digit recurs infinitely often in √2, φ, *e*, π or log 2 as a consequence of this note. Every route that would give it is stated as an **Open** inequality at the place where it occurs (§1, §2, §3, §4).
* The finite counts of §1 are finite measurements.
* Theorem 5.5 concerns choices of deletions from the logarithm series, not log 2 itself.
* No benchmark status follows from the unresolved arithmetic tests.
