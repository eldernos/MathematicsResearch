# Phase 86 E · What the common labels say about π² and ζ(3)

**Builder output, not yet reviewed.** Base
`17e083832c2c20e5dfa7fa2a28b810eeb9a65f41` ([dispatch §E](../../../docs/phase86-dispatch.md)).
[Interface](Interface.md) · [Finite checker](checker.py) ·
[Output](expected_output.txt) · [Quick output](expected_output_quick.txt) ·
[Hail replay](HailReplay.md). No Lean claim. Cross-model review is not
independent human peer review. Finite checks establish only finite facts.

## Verdict

**Original-digit progress: zero** for unchanged ln 2, π² and ζ(3). Every
statement below concerns constructions, or is an implication or a barrier.

The strongest supported statements are as follows.

1. **Two rational series (paper proof).** π² = 12∑*H*ₙ/(*n*2ⁿ) and
   ζ(3) = (8/7)∑*H*ₙ²/(*n*2ⁿ), with *H*ₙ = 1 + ½ + … + 1/*n*. They come from the
   generating-function identities Li₂ + ℓ²/2 = ∑*H*ₙ*x*ⁿ/*n* and
   Li₃ + ℓLi₂ + ℓ³/3 = ∑*H*ₙ²*x*ⁿ/*n*, where ℓ = −log(1−*x*). On the D1 packets they
   give an additive split of (ln 2, π², ζ(3)) into rational-weight term selections.
2. **Polynomial versus additive (paper proof, unconditional).** For any finite
   family of proper label unions we determine every integer character that is
   constant on the attainable space. Each such character equals an integer
   combination *c*₁ln 2 + *c*₂π² + *c*₃ζ(3) identically. Additive splits expose all
   three constants from **one** complementary pair. The triangular polynomial
   construction exposes only ln 2 from any number of complementary pairs. It needs
   at least *d*+1 atoms before the degree-*d* constant can appear. Among families
   with at most four atoms, the six proper unions of three atoms are the smallest
   that expose π², and the fourteen proper unions of four atoms the smallest that
   expose ζ(3). Both thresholds are attained by inclusion–exclusion.
3. **Conditional normality (D86-Int).** The triple for each nonempty proper *S* is
   jointly absolutely normal under (T) and (A). For any family, every limit orbit
   measure is an explicit pushforward of a limit orbit measure of
   γ = (ln 2, π², ζ(3)). So the pair (*S*, *S*ᶜ) under (A) is jointly normal in base
   *b* exactly when γ is. This is a reformulation and forces no statistic of γ.
4. **Boundary (paper proof, unconditional).** Take *S* containing label 0, with
   first missing index *m*_S. Its sums share a base-*b* prefix of length
   cp ∈ [*J* − *z* − 1, *J*] with the endpoint. Here *J* = (*m*_S + log₂*m*_S)/log₂*b* + *O*(1),
   and *z* is the run of zero digits of the endpoint ending at position *J*. Every
   onset bound that also holds for the head-free model (the class sum minus its
   endpoint) is **head-oblivious**. Such a bound transfers only the trivial
   estimate to the endpoint, at every *n*. Cofinite unions *S*_I = ℕ∖{*I*} converge
   to the endpoints with common prefixes of length about 3^((3(*I*+1))³). A uniform
   onset along them would imply an unproved Weyl-sum bound for γ itself.

The first missing implication for the original constants is a head-dependent
estimate, of the form sup over *n* ≥ *n*₀ of
|(1/*n*)∑_{k<n} e(*b*ᵏη·γ)| ≤ β < 1 for one nonzero η ∈ ℤ³. Nothing here supplies it.
For the construction theorems the first missing implication is D's equal-rate
theorem D86-Int. For (R) it is the stronger D86-H (§4.3).

## 1. Definitions and quantifiers

**Law.** We use the D1 packets and law exactly, as pinned in D's interface
`notes/phase86/Mixed/Interface.md` at `93991bc1`. That file is on
`t3/phase86-equal-rate-mixed` and is not an ancestor of the base. It uses the
[LS-47 §1](../../phase85/Mixed/README.md) cube-root schedule. The index *m* = 1
has label 0. For *r* ≥ 1 put *N* = 3ʳ, *K* = max(3, ⌊*r*^(1/3)⌋) and *w* = ⌊*K*/3⌋. On
*N*, *N*+2, …, 3*N*−2 each complete block of *w* slots receives an independent
uniform permutation of 0,…,*w*−1. The final *t* = *N* mod *w* slots receive
0,…,*t*−1 in order. One label λ(*m*) owns both *m* and *m*+1. Label *i* ≥ 1 first
appears in shell *r*ᵢ = (3(*i*+1))³, at a uniformly placed slot of its first block.
The checker verifies *r*ᵢ exactly for *i* ≤ 6, and *r*₁ = 216.

**Sums.** For a set *S* of labels, let *S*′ be the integers *n* ≥ 1 lying in a
packet {*m*, *m*+1} with λ(*m*) ∈ *S*. Put

~~~math
X_s(S)=\sum_{n\in S'}\frac{1}{2^n n^s}
=\sum_{m\ \mathrm{odd},\ \lambda(m)\in S}2^{-m}\left(m^{-s}+\frac{1}{2(m+1)^s}\right),
\qquad s=1,2,3,
~~~

with *L*(*S*), *D*(*S*), *T*(*S*) for *s* = 1, 2, 3 and *L*, *D*, *T* for the totals
(the positive-index polylogarithms at ½). Write γ = (ln 2, π², ζ(3)).

**Families and the attainable space.** Fix nonempty proper label sets *S*₁,…,*S*ₖ.
The column of label *i* is *c*ᵢ = (1[*i* ∈ *S*ⱼ])ⱼ ∈ {0,1}ᵏ. The distinct columns that
occur are the **patterns**, with set 𝒫. The labels sharing a pattern form an
**atom**. The attainable space is

~~~math
A=\prod_{s=1}^{3}\left(X_s c_0+V\right),\qquad V=\mathrm{span}_{\mathbb R}\{c_i-c_0\}.
~~~

The actual vector (*X*ₛ(*S*ⱼ))ₛ,ⱼ always lies in *A*, because
*X*ₛ(*S*ⱼ) = ∑ᵢ *c*ᵢⱼ*W*ₛ,ᵢ with ∑ᵢ *W*ₛ,ᵢ = *X*ₛ. In atom coordinates
(λ_p, δ_p, τ_p) for *p* ∈ 𝒫, *A* is the image of the product of the three
hyperplanes ∑λ = *L*, ∑δ = *D*, ∑τ = *T*. A **character** is an *h* = (*h*ⱼ) ∈ (ℤ³)ᵏ
applied to a construction (*Y*(*S*ⱼ))ⱼ. It is **exceptional** if *h*·*Y* is constant
on *A*.

**Hypotheses.** These are D86-Int and D86-H, stated in the [interface](Interface.md),
with *F* = ℚ(*L*, *D*, *T*) fixed before the draw. Joint absolute normality means
uniform distribution of *b*ⁿ*y* mod 1 in every integer base *b* ≥ 2. By Weyl's
criterion it follows from the vanishing of every nonzero character average.

## 2. The identities (E0)

**Proposition E0.** (i) *L* = ln 2. (ii) *D* = π²/12 − (ln²2)/2. (iii)
*T* = (7/8)ζ(3) − (π²/12)ln 2 + (ln³2)/6. Hence

~~~math
\pi^2=12D+6L^2,\qquad \zeta(3)=\frac87\left(T+LD+\frac{L^3}{3}\right).
~~~

(iv) For |*x*| < 1, with ℓ = −log(1−*x*):

~~~math
\mathrm{Li}_2(x)+\frac{\ell^2}{2}=\sum_{n\ge1}\frac{H_n}{n}x^n,\qquad
\mathrm{Li}_3(x)+\ell\,\mathrm{Li}_2(x)+\frac{\ell^3}{3}=\sum_{n\ge1}\frac{H_n^2}{n}x^n .
~~~

At *x* = ½ this gives π² = 12∑*H*ₙ/(*n*2ⁿ) and ζ(3) = (8/7)∑*H*ₙ²/(*n*2ⁿ).

*Proof.* (i) is the series of −log(1−*x*) at ½. For (ii), on 0 < *x* < 1 the
derivative of Li₂(*x*) + Li₂(1−*x*) + log *x* log(1−*x*) is

−log(1−*x*)/*x* + log *x*/(1−*x*) + log(1−*x*)/*x* − log *x*/(1−*x*) = 0.

Letting *x* → 1 gives the value ζ(2) = π²/6, using continuity of Li₂ on [0,1] by
Abel's theorem and log *x* log(1−*x*) → 0. At *x* = ½ we get
2Li₂(½) + ln²2 = π²/6. This is the reflection formula
[DLMF 25.12.6](https://dlmf.nist.gov/25.12#E6). ζ(2) = π²/6 (Euler) is the
only external input.

(iii) First, Li₂(*w*) + Li₂(*w*/(*w*−1)) = −½log²(1−*w*) for 0 ≤ *w* ≤ ½ (Landen).
Both sides vanish at 0. The derivative of the second term is
log(1−*w*)/(*w*(1−*w*)), so the left side has derivative log(1−*w*)/(1−*w*), which
is the derivative of the right side. With *w* = 1−*x* this reads
Li₂(1−*x*) + Li₂(1−1/*x*) = −½log²*x* for ½ ≤ *x* < 1. Now for ½ < *x* < 1 put

~~~math
g(x)=\mathrm{Li}_3(x)+\mathrm{Li}_3(1-x)+\mathrm{Li}_3(1-1/x)-\frac{\log^3x}{6}-\zeta(2)\log x+\frac{\log^2x\,\log(1-x)}{2}.
~~~

All arguments lie in [−1, 1), and Li₃′ = Li₂/*w* termwise there. The three
trilogarithm derivatives are Li₂(*x*)/*x*, then −Li₂(1−*x*)/(1−*x*), then
−Li₂(1−1/*x*)/(*x*(1−*x*)) = (Li₂(1−*x*) + ½log²*x*)(1/*x* + 1/(1−*x*)). Their sum is
(Li₂(*x*) + Li₂(1−*x*))/*x* + ½log²*x*(1/*x* + 1/(1−*x*)). By (ii) this equals
ζ(2)/*x* − log *x* log(1−*x*)/*x* + ½log²*x*/*x* + ½log²*x*/(1−*x*). The three
elementary terms contribute −½log²*x*/*x*, −ζ(2)/*x* and
log *x* log(1−*x*)/*x* − ½log²*x*/(1−*x*). The total is 0. As *x* → 1⁻ we get
*g* → ζ(3), because log²*x* log(1−*x*) → 0 and Li₃ is continuous on [−1, 1]. Hence
*g* ≡ ζ(3). Let *x* → ½⁺ and use Li₃(−1) = −(3/4)ζ(3), which holds since the even
terms of ∑(−1)ⁿ/*n*³ sum to ζ(3)/8. This gives
2Li₃(½) − (3/4)ζ(3) = ζ(3) − (ln³2)/6 − ζ(2)ln 2 + (ln³2)/2, which is (iii).
Substituting π²/12 = *D* + *L*²/2 gives the displayed forms. This is Landen's
evaluation (1780). For a secondary account see L. Lewin, *Polylogarithms and
Associated Functions* (North-Holland, 1981), chapter 6. We did not check an
equation number against the printed edition.

(iv) The power series converge absolutely for |*x*| < 1, so Cauchy products are
legitimate. The coefficient of *x*ⁿ in ℓ² is ∑_{a+b=n} 1/(*ab*) = 2*H*ₙ₋₁/*n*. In ℓLi₂ it
is ∑_{a+b=n} 1/(*ab*²) = 2*H*ₙ₋₁/*n*² + *H*⁽²⁾ₙ₋₁/*n*, by
1/(*b*²(*n*−*b*)) = 1/(*n*²*b*) + 1/(*nb*²) + 1/(*n*²(*n*−*b*)). In ℓ³/3 it is
(1/*n*)∑_{a+b+c=n} 1/(*ab*). That uses 1/(*abc*) = (1/*n*)(1/(*bc*) + 1/(*ac*) + 1/(*ab*))
and symmetry, and the result is (*H*ₙ₋₁² − *H*⁽²⁾ₙ₋₁)/*n*. Adding 1/*n*² or 1/*n*³
gives *H*ₙ/*n* and (*H*ₙ₋₁ + 1/*n*)²/*n* = *H*ₙ²/*n*. At *x* = ½ we have ℓ = ln 2,
Li₂(½) = *D* and Li₃(½) = *T*. Apply (ii)–(iii). ∎

*Checked.* The checker builds certified rational enclosures of all five identities
and both rational series at 2⁻⁴⁰⁰. It uses independent constants: π by Machin,
ζ(3) by the Apéry series, which is an external classical identity used only in the
check, and ln 2 by 2 atanh(1/3). Every certified difference bound is at most 2^−402.9. It also
checks the Cauchy-product coefficients of (iv) exactly for *n* ≤ 80. We do not claim
priority for (iv). Both are Euler-sum evaluations of the classical type.

## 3. Three constructions on the same labels

For every label set *S*:

~~~math
\begin{aligned}
Y^{\mathrm t}(S)&=\Big(L(S),\ 12D(S)+6L(S)^2,\ \tfrac87\big(T(S)+L(S)D(S)+\tfrac13L(S)^3\big)\Big),\\
Y^{\mathrm a}(S)&=\Big(L(S),\ 12D(S)+6L\,L(S),\ \tfrac87\big(T(S)+L\,D(S)+\tfrac{L^2}{3}L(S)\big)\Big),\\
Y^{\mathrm r}(S)&=\sum_{n\in S'}2^{-n}\Big(\frac1n,\ \frac{12H_n}{n},\ \frac{8H_n^2}{7n}\Big).
\end{aligned}
~~~

At *S* = all labels each equals γ, by E0.

**The double-sum picture.** Write *L*² = ∑_{a,b≥1} 2^−(a+b)/(*ab*), and similarly
*LD* = ∑2^−(a+b)/(*ab*²) and *L*³ = ∑2^−(a+b+c)/(*abc*). The three constructions
allocate these multiple sums differently. (T) keeps the pairs with **both**
indices in *S*′. (A) keeps the pairs whose **first** index is in *S*′. (R) keeps
the pairs whose **sum** *a*+*b* is in *S*′. This follows from the coefficient
formulas in E0(iv), for example 12*H*ₙ/*n* = 12/*n*² + 6∑_{a+b=n}1/(*ab*). Only (A)
and (R) are countably additive in *S*.

**Proposition E1.0 (paper proof, exact checks).**

1. Φ(ℓ,*d*,*t*) = (ℓ, 12*d*+6ℓ², (8/7)(*t*+ℓ*d*+ℓ³/3)) is a polynomial automorphism
   of ℝ³ over ℚ. Its inverse is ℓ = *y*₁, *d* = (*y*₂−6*y*₁²)/12,
   *t* = (7/8)*y*₃ − ℓ*d* − ℓ³/3. Its Jacobian is identically 96/7.
2. For disjoint *S*, *R*:
   *P*ᵗ(*S*∪*R*) − *P*ᵗ(*S*) − *P*ᵗ(*R*) = 12*L*(*S*)*L*(*R*), and
   *Z*ᵗ(*S*∪*R*) − *Z*ᵗ(*S*) − *Z*ᵗ(*R*) = (8/7)(*L*(*S*)*D*(*R*) + *L*(*R*)*D*(*S*) + *L*(*S*)*L*(*R*)(*L*(*S*)+*L*(*R*))).
   Both (A) and (R) are exactly additive.
3. (A) is *Y*ᵃ = *M**X*(*S*) with *M* lower triangular, diagonal (1, 12, 8/7) and
   det *M* = 96/7. Its entries lie in ℚ(ln 2). Each term weight of the second and
   third coordinates lies in ℚ(ln 2)∖ℚ, because ln 2 is irrational. So *P*ᵃ and
   *Z*ᵃ are **not** term selections from any rational series, and in particular
   not from ∑1/*n*³. The arithmetic cost is one extra real constant *L* in the
   coefficient field. Integer label patterns no longer suffice, and one needs the
   field form of D86-Int with *L* ∈ *F*. Evaluating to *n* bits needs *L* to
   *n* + *O*(1) bits, which takes *O*(*n*) terms of 2 atanh(1/3).
4. (R) has positive rational weights. *P*ʳ(*S*) and *Z*ʳ(*S*) are term selections
   from the rational series of E0(iv). Its first coordinate is *L*(*S*).

**A pair of sets showing the difference.** Under the law take *S* = {0} and
*R* = {1}. These are disjoint, and the first index of label 1 is
*m*₁ ∈ {3²¹⁶, 3²¹⁶+2}. Then *P*ᵗ({0,1}) − *P*ᵗ({0}) − *P*ᵗ({1}) = 12*L*({0})*L*({1}).
This is positive, between 12*L*({0})·2^−m₁/*m*₁ and 12*L*·2^(1−m₁)/*m*₁, while
*P*ᵃ is exactly additive on the same pair. At toy scale the checker splits the
packets by *m* mod 4 (index sets, not label sets of the law). It finds
*P*ᵗ(*S*) = 9.18375837073…, *P*ᵗ(*R*) = 0.23711901006… and defect
12*L*(*S*)*L*(*R*) = 0.44872702029…, whose sum is π². Meanwhile *P*ᵃ(*S*) + *P*ᵃ(*R*) = π².

## 4. Joint normality of a single selection (E1)

**Theorem E1-T (conditional on D86-Int(1)).** On Ω_D, for every nonempty proper
*S*, the triple *Y*ᵗ(*S*) is jointly absolutely normal.

*Proof.* Let *h* ∈ ℤ³∖{0}. Then *h*·Φ is a polynomial over ℚ. If it were constant on
ℝ³, *h*·*y* would be constant on Φ(ℝ³) = ℝ³, which is impossible. By D86-Int(1)
with *A* = ℝ³, the averages of e(*b*ⁿ*h*·Φ(*X*(*S*))) vanish. Weyl's criterion
finishes the proof. ∎

**Theorem E1-A (conditional on D86-Int(1)).** The same holds for *Y*ᵃ(*S*).

*Proof.* *h*·*M**X* = (*M*ᵀ*h*)·*X* is a linear form over ℚ(*L*) ⊂ *F*. It is
nonconstant because *M* is invertible. ∎

The coefficients (*M*ᵀ*h*) = (*h*₁ + 6*Lh*₂ + (8/21)*L*²*h*₃, 12*h*₂ + (8/7)*Lh*₃, (8/7)*h*₃)
are real and irrational. An integer-pattern theorem of LS-47 type does not cover
them, so the field version of D's statement is needed.

### 4.3 Rational weights (E1-R)

**Theorem E1-R (conditional on D86-H).** The same holds for *Y*ʳ(*S*).

*Proof.* Same as E1-A, with the three sources 2⁻ⁿ*H*ₙᵏ/*n* in place of 2⁻ⁿ*n*⁻ˢ.
The coefficient matrix is diagonal with entries 1, 12, 8/7. ∎

**Why this is not covered by D.** D86-Int concerns weights 2⁻ⁿ times rational
functions of *n*. Its mechanism, per D2, uses the smallest surviving inverse power
*n*⁻ˢ and the clock shift log₂(*N*ˢ). The weights *H*ₙᵏ/*n* differ from each other
only by slowly varying factors (log *n*)ᵏ. A character sees the window weight
∑ₖ*h*ₖ*c*ₖ*H*ₙᵏ/*n*, whose leading term is the **largest** surviving log power, and the
next term is smaller by a factor of only *O*(1/log *n*). **First missing
implication for (R):** D's single-window estimate for packet weights
2⁻ᵐ*g*(*m*) with *g* a ℚ-combination of *H*ₘᵏ/*m*. That would need an echelon basis
at infinity in log-polynomials, not in rational functions. E2-A below applies to
(R) unchanged, because it is pure linear algebra.

## 5. Exceptional rows: polynomial versus additive (E2)

**Theorem E2-A (paper proof, unconditional).** For (A) or (R), a character *h* of the
family (*S*₁,…,*S*ₖ) is exceptional if and only if

~~~math
\eta(i)=\sum_{j:\ i\in S_j}h_j\in\mathbb Z^3\quad\text{is the same vector }\eta\text{ for every label } i .
~~~

Then *h*·*Y* = η·γ for **every** realization.

*Proof.* *h*·*M**X* = ∑ₛ*g*ₛ·*X*ₛ(·), where *g*ₛ ∈ ℝᵏ has entries (*M*ᵀ*h*ⱼ)ₛ. This
is constant on *A* exactly when each *g*ₛ ⊥ *V*, that is when *g*ₛ·*c*ᵢ does not
depend on *i*. Now (*g*ₛ·*c*ᵢ)ₛ = *M*ᵀη(*i*), and *M* is invertible. The value is
∑ₛ*X*ₛ(*M*ᵀη)ₛ = η·*M**X* = η·γ. For (R) replace *M* by diag(1, 12, 8/7). ∎

**Theorem E2-T (paper proof, unconditional).** For (T), put
η₁(*p*) = ∑ⱼ*h*ⱼ₁*p*ⱼ for *p* ∈ 𝒫. Put
*Q*ₛ(*p*,*q*) = ∑ⱼ*h*ⱼₛ*p*ⱼ*q*ⱼ for *s* = 2, 3, and
*K*(*p*,*q*,*r*) = ∑ⱼ*h*ⱼ₃*p*ⱼ*q*ⱼ*r*ⱼ. Then *h* is exceptional if and only if

1. η₁ is constant (= *c*₁) on 𝒫;
2. *Q*₂ is constant (= *c*₂) on 𝒫 × 𝒫;
3. *K* is constant (= *c*₃) on 𝒫 × 𝒫 × 𝒫.

Then *h*·*Y*ᵗ = *c*₁ln 2 + *c*₂π² + *c*₃ζ(3) identically. The only arithmetic input is
the irrationality of ln 2 (Lambert; or Hermite–Lindemann 1882, as recorded at
BC-09). No independence of ln 2, π², ζ(3) is assumed.

*Proof.* In atom coordinates,

~~~math
h\cdot Y^{\mathrm t}=\eta_1\cdot\lambda+12\,\eta_2\cdot\delta+6\,\lambda^{\!\top}Q_2\lambda
+\tfrac87\Big(\eta_3\cdot\tau+\lambda^{\!\top}Q_3\delta+\tfrac13K(\lambda,\lambda,\lambda)\Big),
~~~

with η_s(*p*) = *Q*ₛ(*p*,*p*) and *K*(*p*,*p*,*q*) = *Q*₃(*p*,*q*), because the entries
are 0 or 1. Fix *e* = *e*_{q₀} and write λ = *Le* + *u*, δ = *De* + *v*, τ = *Te* + *w*
with *u*, *v*, *w* in *W* = {∑ = 0}.

- (τ) Constancy forces η₃ ⊥ *W*.
- (δ) The δ-dependence is 12η₂·*v* + (8/7)(*Le*+*u*)ᵀ*Q*₃*v*. So *Q*₃ vanishes on
  *W* × *W*, and (12η₂ + (8/7)*L**Q*₃*e*)·*v* = 0 on *W*. The vectors η₂ and *Q*₃*e* are
  rational and *L* is irrational, so both are constant vectors. A symmetric form
  that vanishes on *W* × *W* and has *Q*₃*e* ∈ ℝ1 equals *Q*₃(*e*,*e*)11ᵀ. So
  *Q*₃ ≡ *c*₃, and λᵀ*Q*₃δ = *c*₃*LD* on the hyperplanes.
- (λ) The remaining part *R*(λ) = η₁·λ + 6λᵀ*Q*₂λ + (8/21)*K*(λ,λ,λ) must be constant
  on ∑λ = *L*. Its expansion in *u* has cubic part (8/21)*K*(*u*,*u*,*u*) and
  quadratic part 6*Q*₂(*u*,*u*) + (8/7)*L**K*(*e*,*u*,*u*). Its linear part is
  η₁·*u* + 12*L**Q*₂(*e*,*u*) + (8/7)*L*²*K*(*e*,*e*,*u*), where
  *K*(*e*,*e*,*u*) = *Q*₃(*e*,*u*) = 0. Restricting to rational *u* and using that *L* is
  irrational, each rational piece vanishes on *W*. Hence *K* = *c*₃1⊗1⊗1 and
  *Q*₂ = *c*₂11ᵀ, by polarization and the same argument as above, and η₁ is constant.

Conversely, under 1–3, on all of ℝ^(3𝒫):

*h*·*Y*ᵗ = *c*₁∑λ + *c*₂(12∑δ + 6(∑λ)²) + *c*₃(8/7)(∑τ + ∑λ∑δ + (∑λ)³/3).

On the hyperplanes this is *c*₁*L* + *c*₂π² + *c*₃ζ(3), by E0. ∎

**Corollary E2-T′ (visibility thresholds).** If *c*₂ ≠ 0 the family has at least 3
atoms. If *c*₃ ≠ 0 it has at least 4.

*Proof.* With two atoms *p* ≠ *q*, a set containing both atoms would be the full
label set, so *Q*₂(*p*,*q*) = 0. With at most three atoms, likewise
*K*(*p*,*q*,*r*) = 0 on three distinct atoms, or on (*p*,*q*,*q*) when there are only
two atoms. ∎

Inclusion–exclusion attains both thresholds. If *f* is a polynomial of degree
*d* < *A* with *f*(0) = 0, then *f*(all) is the sum over nonempty proper
*I* ⊂ {1,…,*A*} of (−1)^(A−|I|+1)*f*(α_I). For example, with atoms α₁, α₂, α₃ we get
π² = ∑_{pairs}*P*ᵗ(αᵢ∪αⱼ) − ∑ᵢ*P*ᵗ(αᵢ), and the analogous 14-term alternating sum
of *Z*ᵗ over four atoms gives ζ(3). The defects one atom short are exactly
12ℓ₁ℓ₂ (π² from two atoms) and (16/7)ℓ₁ℓ₂ℓ₃ (ζ(3) from three atoms). The checker
verifies these polynomial identities exactly, and verifies the two alternating sums
numerically on a toy residue-class partition to within 2⁻⁴⁰¹.

**Finite certificate (checker §3).** Treat *L*, *D*, *T* as independent symbols.
For each family, compute exactly the kernel of the linear map
*h* ↦ (nonconstant part of *h*·*Y* on *A*). The checker also checks that the kernel
equals the kernel predicted by E2-A or E2-T. This holds on all 63 nonempty
subfamilies of the 6 unions of three atoms, on 40 sampled subfamilies of the 14
unions of four atoms, and on both full families. That is 208 cases with both
constructions. For each exceptional basis vector it checks that the constant
lies in the ℚ-span of the three endpoint polynomials. Results:

| Family | (T) kernel dim / visible | (A) kernel dim / visible |
| --- | --- | --- |
| complementary pair (2 atoms) | 1 / ln 2 | 3 / ln 2, π², ζ(3) |
| two complementary pairs *S*₁, *S*₁ᶜ, *S*₂, *S*₂ᶜ (4 atoms) | 2 / ln 2 | 6 / all three |
| all 6 unions, 3 atoms | 5 / ln 2, π² | 12 / all three |
| all 14 unions, 4 atoms | 17 / all three | 33 / all three |
| duplicate (*S*, *S*, *S*ᶜ) | 4, value rank 1 | — |

An exhaustive search over families with at most four atoms (the full mode
enumerates all 2¹⁴ − 1 subfamilies for ζ(3)) shows the following. The six unions of
three atoms form the smallest family exposing π² in (T), and the fourteen unions of
four atoms the smallest exposing ζ(3). This is a finite statement about at most
four atoms. Larger atom counts are not searched.

**Theorem E2-M (conditional on D86-Int).** On Ω_D, fix a family, a construction and
*b* ≥ 2. Let 𝔈 be the lattice of exceptional characters and *c*(*h*) ∈ ℤ³ the
coefficient vector of the value of *h*. Every limit point ρ of the base-*b* orbit
measures of the tuple has the Fourier coefficients

~~~math
\hat\rho(h)=\hat\nu\big(c(h)\big)\ (h\in\mathfrak E),\qquad \hat\rho(h)=0\ (h\notin\mathfrak E),
~~~

for a limit point ν of the orbit measures of γ along the same subsequence, and
every such ν occurs.

*Proof.* For *h* ∉ 𝔈, D86-Int gives vanishing averages, because the coefficients
lie in ℚ(*L*) ⊂ *F*. For *h* ∈ 𝔈, the identity *h*·*Y* = *c*(*h*)·γ makes the averages
equal those of γ exactly. Use compactness, pass to a further subsequence, and
apply Fourier uniqueness on the torus. ∎

Examples. For (A) on (*S*, *S*ᶜ), ρ = Ψ₊(λ³ ⊗ ν) with Ψ(*u*, τ) = (*u*, τ − *u*) on
𝕋³ × 𝕋³. This is the three-endpoint form of LS-38(2). So (*Y*ᵃ(*S*), *Y*ᵃ(*S*ᶜ)) is
jointly normal in base *b* if and only if γ is. For (T) on (*S*, *S*ᶜ), ρ is the
pushforward of λ⁵ ⊗ ν₁ (ν₁ the ln 2 marginal) under
(*u*₁, *u*₂, *u*₃, *u*₂′, *u*₃′, τ) ↦ (*u*₁, *u*₂, *u*₃, τ − *u*₁, *u*₂′, *u*₃′). This
pair is jointly normal in base *b* if and only if ln 2 is normal there. It carries
no information on π² or ζ(3).

**The diagonal and multiple pairs.** On (*S*, *S*ᶜ) the diagonal characters
(*h*, *h*) are the rows where all randomness cancels. Under (A) they are
*h*·γ for every *h*. Under (T) they are exceptional only when *h* = (*k*, 0, 0).
Two independent complementary pairs add nothing. Their exceptional values are
(α+β)·γ for (A) and *k* ln 2 for (T), as computed above.

**No forced statistic.** On exceptional rows, every conclusion is the identity
*h*·*Y* = *c*(*h*)·γ. On the rest, the conclusion holds whatever γ is. So the set of
possible joint orbit measures is the image of the set of possible orbit measures
of γ. Nothing is forced on γ.

**Constant control.** If the triple were rational, say (1, 1/3, 0), the exceptional
averages along 2ⁿ would be 1, −1/2 and −1/2 for η = (1,0,0), (0,1,0) and (1,1,0)
(checker). An argument proving vanishing on an exceptional row must therefore use
arithmetic specific to γ.

## 6. A boundary test with carries (B1–B4)

Fix a construction and an endpoint coordinate *e*. Let *S* be proper with 0 ∈ *S*,
and let *m*_S be the least odd *m* with λ(*m*) ∉ *S*. Put δ = γₑ − *Y*ₑ(*S*). Then
δ > 0, because all three constructions have positive defects. For *e* = ln 2 the
bounds are 2^−mₛ/*m*_S ≤ δ ≤ 2^(1−mₛ)/*m*_S. The upper bound sums
(3/(2*m*_S))2⁻ᵐ over odd *m* ≥ *m*_S. The other coordinates satisfy
δ ≍ 2^−mₛ/*m*_S with explicit constants. Put *J* = ⌊log_b(1/δ)⌋ and
cp = max{*k* : ⌊*b*ᵏ*Y*ₑ(*S*)⌋ = ⌊*b*ᵏγₑ⌋}.

**Theorem B1 (paper proof).**

- (i) cp = max{*k* : {*b*ᵏγₑ} ≥ *b*ᵏδ}, the agreeing set is an initial segment,
  and cp ≤ *J*.
- (ii) **Carries.** Let *z* be the length of the run of zero base-*b* digits of γₑ
  ending at position *J*. Then *J* − *z* − 1 ≤ cp ≤ *J*.
- (iii) If μ is an upper bound for the irrationality exponent of γₑ, then for every
  ε > 0 there is *J*₀ = *J*₀(γₑ, *b*, ε) such that cp ≥ ⌊*J*/(μ+ε)⌋ whenever
  *J* ≥ *J*₀. External inputs: μ(ln 2) ≤ 3.57455391 (Marcovecchio, Acta Arith. 139
  (2009) 147–184); μ(π²) = μ(ζ(2)) ≤ 5.09541178 (Zudilin, Ann. Math. Québec 38
  (2014) 101–117); μ(ζ(3)) ≤ 5.513891 (Rhin–Viola, Acta Arith. 97 (2001)
  269–293). These give cp/*J* ≥ 0.2797, 0.1962 and 0.1813 asymptotically. *J*₀ is
  not made effective here, so for one fixed *S* such as {0} only (i)–(ii) are
  quantitative.

*Proof.* (i) ⌊*b*ᵏ(γ−δ)⌋ = ⌊*b*ᵏγ⌋ exactly when {*b*ᵏγ} ≥ *b*ᵏδ. Agreement at
level *k* implies agreement below *k*, because ⌊*b*^(k′)*y*⌋ = ⌊⌊*b*ᵏ*y*⌋/*b*^(k−k′)⌋.
At *k* = *J*+1 we have *b*ᵏδ > 1. (ii) At *k* = *J*−*z*−1 the next digit of γ is
nonzero, so {*b*ᵏγ} ≥ 1/*b* ≥ *b*^(k−J) ≥ *b*ᵏδ. (iii) For *q* = *b*ᵏ ≥ *q*₀(ε) we have
{*q*γ} ≥ ‖*q*γ‖ ≥ *q*^(1−μ−ε), which is at least *b*^(k−J) ≥ *b*ᵏδ once
*k*(μ+ε) ≤ *J*. ∎

Under the law, *S* = {0} has *m*_S ∈ {3²¹⁶, 3²¹⁶+2}. Since 3²¹⁶ has 343 bits,
*J*₂ ∈ [*m*_S+341, *m*_S+342] for ln 2. At toy scale (complement = packets *m* ≥ *m*₀,
*m* ≡ *m*₀ mod 4, which is not the law), the checker measures
*J* − cp ∈ {0, 1, 2, 5} for *m*₀ ∈ {61, 125, 251}, all four endpoint coordinates
and *b* ∈ {2, 10}. These are finite measurements.

**Theorem B2 (Weyl comparison, no carries).** For *h* ≠ 0 and *k* ≤ *J*,
|e(*hb*ᵏ*Y*ₑ(*S*)) − e(*hb*ᵏγₑ)| ≤ 2π|*h*|*b*^(k−J). Put
*J*′ = *J* − ⌈log_b(2π|*h*|/ε)⌉. Then for *n* ≤ *J*′ the averages
*A*ₙ(·) = (1/*n*)∑_{k<n} e(*hb*ᵏ·) satisfy |*A*ₙ(*Y*ₑ(*S*)) − *A*ₙ(γₑ)| ≤ ε.

So the prefix statistics of every such class sum are those of the endpoint. A
bound |*A*ₙ(*Y*ₑ(*S*))| ≤ β at one *n* ≥ *J*′ transfers to

~~~math
|A_{J'}(\gamma_e)|\le\frac{n\beta+(n-J')+\varepsilon J'}{J'},
~~~

which is nontrivial exactly when *n*(1+β) < *J*′(2−ε).

**Definition.** A bound *B*(*n*), which may depend on the labels, on *S*, *b*, *h* and *n*,
is **head-oblivious** if it bounds both |*A*ₙ(*Y*ₑ(*S*))| and |*A*ₙ(*Y*ₑ(*S*) − γₑ)|.
For (A) and (R), *Y*ₑ(*S*) − γₑ = −*Y*ₑ(*S*ᶜ). So a head-oblivious bound cannot
distinguish a class sum from its negated complement. A bound obtained by removing
the deterministic translation of the phase in absolute value and estimating only
the fresh-block randomness has this property, as in the intercept handling of
[LS-47 §2](../../phase85/Mixed/README.md). This is our reading of the method, not
a theorem about D's unwritten proof.

**Theorem B3 (head-oblivious transfer is trivial; paper proof).** For every
head-oblivious bound *B* and every *n*, the transferred bound is at least 1, for
*n* < *J*′ and for *n* ≥ *J*′ alike. Consequently a head-oblivious onset
for level β, that is a point after which *B* ≤ β, is at least *J*′(2−ε)/(1+β). This
is exactly the threshold above which transfer gives nothing. The two inequalities
never overlap.

*Proof.* For *k* < *J*′, the model −δ has |e(−*hb*ᵏδ) − 1| ≤ ε. Hence
|*nA*ₙ(−δ)| ≥ min(*n*, *J*′)(1−ε) − (*n*−*J*′)₊. So *nB*(*n*) is at least that, and
substituting into the display gives the claim. ∎

**Theorem B4 (limits through larger unions; implication).** Let *S*_I be proper,
contain 0, and have *m*_{S_I} → ∞. For example, the cofinite
*S*_I = ℕ∖{*I*} has *m*_{S_I} ∈ {3^(r_I), …, 3^(r_I) + 2*I*} with *r*_I = (3(*I*+1))³. Then:

- (i) *Y*ₑ(*S*_I) → γₑ, and cp(*S*_I) → ∞, at least *J*_I/(μ+ε) eventually.
- (ii) Let *n*_*(*S*, β) be the least *n*₀ with |*A*ₙ(*Y*ₑ(*S*))| ≤ β for all *n* ≥ *n*₀.
  It is finite on Ω_D under D86-Int. If sup_I *n*_*(*S*_I, β) < ∞, then
  |*A*ₙ(γₑ)| ≤ β for all large *n*.
- (iii) Every head-oblivious onset along *S*_I tends to infinity, at least
  *J*′_I(2−ε)/(1+β).

*Proof.* (i) is B1. For (ii), at fixed *n* we have *A*ₙ(*Y*ₑ(*S*_I)) → *A*ₙ(γₑ), by B2.
(iii) is B3. ∎

For γₑ = ln 2, *b* = 2, *h* = 1, the conclusion of (ii) with β < 1 says that no limit
orbit measure of ln 2 has |ν̂(1)| > β. In particular none is δ₀. No such bound is
known (BC-09 records simple normality, digit frequencies and discrepancy as open).
So per-set normality of the *S*_I, however strong, supplies no uniformity. The
transfer needs either a head-dependent estimate or exactly the open statement.

## 7. Comparison with earlier results

- **LS-38(2)** proves the pushforward Φ₊(λ ⊗ μ) for one additive pair
  (*z*, *a* − *z*). E2-M is its three-endpoint form on one shared partition, and
  is conditional on D. It adds no information about γ.
- **LS-41** gives carry identities for complementary ln 2 pairs. Its part (1) holds
  for any real split. With marginal uniformity, which is conditional on D86-Int, it
  applies verbatim to (*P*ᵃ(*S*), *P*ᵃ(*S*ᶜ)) and (*Z*ᵃ(*S*), *Z*ᵃ(*S*ᶜ)), giving
  equivalences only. B1(ii) is a carry statement of a different kind: it concerns
  the prefix of a single class sum, not complementary pairs.
- **BA-334(1)** says off-diagonal characters vanish and the diagonal tests *a*
  directly. E2-A is the same structure for three endpoints. E2-T shows that a
  nonlinear split moves the diagonal to inclusion–exclusion families, but does not
  remove it.
- **GF-545 / BA-337** are literal attacks on ln 2 and π through Taylor or BBP heads.
  They are unaffected. B3 is an information limitation of the same kind as BA-337,
  stated for selected subsums instead of heads.
- **LS-47 / LS-50** use distinct radices or one source per radix. Equal rates are
  D's task. E uses only D's named conclusion.

## 8. Failed routes and adversarial controls

1. *The triangular map hides π² and ζ(3).* This holds against complementary pairs
   and any number of them. It fails against three- and four-atom inclusion–exclusion
   (E2-T′). No construction-specific protection exists.
2. *Rational weights through D86-Int.* This fails, because the sources are not D1
   sources (§4.3). The route is recorded as conditional on D86-H.
3. *Transfer through cofinite limits.* Blocked by B3–B4.
4. *Effective common prefix for S = {0}.* Only cp ∈ [*J*−*z*−1, *J*] is quantitative.
   The irrationality-exponent bound has an ineffective *J*₀ as used.
5. *Use of algebraic independence.* Not used. E2-T needs only the irrationality of
   ln 2. A criterion that also used independence of ln 2 and π² would be
   unjustified, and the proof avoids it: the possible *D*-dependence cancels once
   *Q*₃ is shown constant.

Controls in the checker:

- the constant row, *S* = all labels, where every character is constant and the
  value is γ;
- duplicate sets, where the extra kernel has value 0;
- the rational constant triple;
- the head-free model −δ, with |*nA*ₙ| ≥ *J*′(1−ε) − (*n*−*J*′)₊ for all *n* < 3*J* at
  *m*₀ = 125;
- the defect polynomials one atom short;
- monotonicity of agreement in every prefix computation.

## 9. Evidence

| Claim | Label |
| --- | --- |
| E0 identities, rational series | Paper proof; ζ(2) = π²/6 External input; certified enclosures (Finite certificate) |
| E1.0 algebra, double-sum allocation | Paper proof; exact polynomial checks |
| E1-T, E1-A normality | Conditional (D86-Int(1)) |
| E1-R normality | Conditional (D86-H, outside D's interface) |
| E2-A, E2-T, E2-T′ classification | Paper proof; irrationality of ln 2 External input (classical) |
| Criterion = generic kernel (208 cases); minimal families ≤ 4 atoms | Finite certificate |
| E2-M orbit measures | Conditional (D86-Int) |
| B1(i)(ii), B2, B3, B4 | Paper proof |
| B1(iii) | Paper proof with External input (three irrationality-exponent bounds) |
| ln 2, π², ζ(3) digits | Open, unchanged |

No benchmark status changes. Every item is a construction, an implication or a
barrier, and BC-08/09 and the ζ(3) and π² rows stay as they are. Suggested
registration for the coordinator: one LS result (E0(iv) + E2-A/T + E2-T′,
unconditional), one conditional LS result (E1 + E2-M), and one barrier (B3–B4,
information limitation, BC-09). Identifiers are for the coordinator to assign.

## 10. Replay

~~~sh
cd notes/phase86/Endpoints
python3 checker.py         | diff - expected_output.txt          # about 2 min
python3 checker.py --quick | diff - expected_output_quick.txt    # a few s
python3 -O checker.py      | diff - expected_output.txt          # same checks without assert
~~~

Hail replay in an isolated temporary directory, in both modes and under both
interpreter flags: see [HailReplay.md](HailReplay.md).
