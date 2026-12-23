# Phase 86 E · What the common labels say about π² and ζ(3)

**Paper proof from reviewed D.** Almost surely under the cube-root law, and
separately on the deterministic EqualRate86 history, for **every** nonempty
proper label set *S* the following five numbers are jointly absolutely normal.
The sets in the five positions may even be chosen separately after the draw.

~~~math
(L(S), P^{\rm t}(S), Z^{\rm t}(S), P^{\rm a}(S), Z^{\rm a}(S)).
~~~

Here *L*(*S*) selects dyadic logarithm packets. The next two entries substitute
the selected logarithm, dilogarithm and trilogarithm into the formulas for
π² and ζ(3). The last two allocate those same totals additively using the true
ln 2. See [definitions](#3-three-constructions-on-the-same-labels) and
[proof](#4-joint-normality-of-a-single-selection-e1).

**Unchanged digits remain open.** All three constructions equal
γ = (ln 2, π², ζ(3)) on the full set. No statistic of those digits follows.
BC-09, BC-12 and BC-22 are unchanged.

- **Rational weights.** E0 gives π² = 12∑*H*ₙ/(*n*2ⁿ) and
  ζ(3) = (8/7)∑*H*ₙ²/(*n*2ⁿ), where *H*ₙ = ∑_{i=1}ⁿ 1/*i*. These give a
  different additive allocation (R). [A separate extension](Harmonic.md)
  treats both additional coordinates on the random law and on a **different
  selector**. The [harmonic recheck](../../../reviews/phase86/E-harmonic-recheck.md) covers both histories. For EqualRate86 the
  two harmonic coordinates remain conditional.
- **Exceptional characters.** For each construction §5 classifies formal
  constant rows. One additive complementary pair recovers γ. One triangular
  pair recovers only ln 2. The sharp minimum counts of distinct proper unions
  for triangular exposure are 2, 6 and 14 respectively, attained with one,
  three and seven complementary pairs. The orbit laws combine the endpoint
  measure with independent Haar coordinates.
- **Carries and transfer.** For first omitted slot *m* after label 0,
  *J* = ⌊log_b(1/defect)⌋ equals
  (*m* + log₂*m* − *j* log₂*H*ₘ)/log₂*b* + *O*(1), with *j* = 0 except
  for the two harmonic coordinates (*j* = 1, 2). The common prefix lies
  between *J* − *z* − 1 and *J* for terminal zero run *z*. For *S* = ℕ∖{*I*} as *I* → ∞, its order for fixed base is
  3^((3(*I*+1))³). The lower bound uses the external exponent estimates
  of B1(iii) with no effective onset. No ratio-one limit is claimed.
  The magnitude transfer of §6 gives only a trivial
  bound if it also bounds the negative defect.

[Interface and chronology](Interface.md) · [Dispatch E](../../../docs/phase86-dispatch.md) ·
[E review](../../../reviews/phase86/E-review.md) · [Checker](checker.py) ·
[Output](expected_output.txt) · [Quick output](expected_output_quick.txt) ·
[Hail replay](HailReplay.md). No Lean normality claim. Cross-model review is
not independent human peer review. Finite checks establish only finite facts.

## 1. Definitions and quantifiers

**Law.** Use [D's packet conventions](../Mixed/Interface.md) at
`e18137d96adcf67073b5b7d64738c7bdf820b76a`, the
[LS-47 §1](../../phase85/Mixed/README.md) cube-root schedule. The index *m* = 1
has label 0. For *r* ≥ 1 put *N* = 3ʳ, *K* = max(3, ⌊*r*^(1/3)⌋) and *w* = ⌊*K*/3⌋. On
*N*, *N*+2, …, 3*N*−2 each complete block of *w* slots receives an independent
uniform permutation of 0,…,*w*−1. The final *t* = *N* mod *w* slots receive
0,…,*t*−1 in order. One label λ(*m*) owns both *m* and *m*+1. Label *i* ≥ 1 first
appears in shell *r*ᵢ = (3(*i*+1))³, in its first block (uniform position under the random law only).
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
Labels are the nonnegative integers. The column of label *i* is *c*ᵢ = (1[*i* ∈ *S*ⱼ])ⱼ ∈ {0,1}ᵏ. The distinct columns that
occur are the **patterns**, with set 𝒫. The labels sharing a pattern form an
**atom**. The attainable space is

~~~math
A=\prod_{s=1}^{3}\left(X_s c_0+V\right),\qquad V=\mathrm{span}_{\mathbb R}\{c_i-c_0\}.
~~~

The actual vector (*X*ₛ(*S*ⱼ))ₛ,ⱼ always lies in *A*, because
*X*ₛ(*S*ⱼ) = ∑ᵢ *c*ᵢⱼ*W*ₛ,ᵢ with ∑ᵢ *W*ₛ,ᵢ = *X*ₛ. Here *W*ₛ,ᵢ denotes the sum for label *i* alone. In atom coordinates
(λ_p, δ_p, τ_p) for *p* ∈ 𝒫, *A* is the image of the product of the three
hyperplanes ∑λ = *L*, ∑δ = *D*, ∑τ = *T*. A **character** is an *h* = (*h*ⱼ) ∈ (ℤ³)ᵏ
applied to a construction (*Y*(*S*ⱼ))ⱼ. It is **exceptional** if *h*·*Y* is constant
on *A* for T/A, or on the harmonic domain of §4.3 for R.

**Matching D.** Apply [Mixed §§2, 5–6](../Mixed/README.md) at radix two,
period one and zero background. Each paired prefactor is strictly proper,
regular on positive odd slots and starts with (3/2)*m*⁻ˢ. Distinct orders
give an echelon basis without mixing. Embed each membership column into
its own order's coordinates. D's sum of direction spaces is then precisely
the above product of copies of *V*. Equivalently, move arbitrary real mass
from the atom containing label 0 to each other atom, separately at each
order. This proves surjectivity from the three hyperplanes even with
dependent columns. *A* is a domain for identities. No assertion that every
point occurs is needed. For one proper nonempty set it is ℝ³. For all
labels it is a point. On complements ℓ₁+ℓ₂−*L* vanishes on restriction,
so it cannot serve as denominator.

For the random law fix D's countable field containing all allowed totals
before sampling. For [EqualRate86](../Mixed/Selector.md) use the field
generated over ℚ by all its rational-function and positive rational-order
packet totals, including radices, periods and residues. Both contain
*F* = ℚ(*L*,*D*,*T*). D proves cancellation for every polynomial over *F*
nonconstant on *A*, simultaneously for every family and integer base.
On one probability-one event the estimates cover all finite restrictions
before inserting the pattern chosen after sampling. Independently, the
selector scores all the required tests and prefixes on one stream, with
earlier labels fixed and the same ordered tail. Its code accepts these
integer orders, all indicator assignments and the endpoint coefficients
after clearing denominators. Neither an almost-sure conclusion nor a common
schedule identifies two streams. Mixed lists of (T) and (A) use a **single**
restriction on *A*. The separate criteria in §5 concern homogeneous lists.

Joint absolute normality means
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
[DLMF 25.12.6](https://dlmf.nist.gov/25.12#E6). For the Basel value see [Euler E41 §11](https://arxiv.org/pdf/math/0506415#page=5).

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
Substituting π²/12 = *D* + *L*²/2 gives the displayed forms. This derivation requires no historical attribution.

(iv) The power series converge absolutely for |*x*| < 1, so Cauchy products are
legitimate. The coefficient of *x*ⁿ in ℓ² is ∑_{a+b=n} 1/(*ab*) = 2*H*ₙ₋₁/*n*. Write *H*⁽²⁾ₖ = ∑_{i=1}ᵏ 1/*i*². In ℓLi₂ it
is ∑_{a+b=n} 1/(*ab*²) = 2*H*ₙ₋₁/*n*² + *H*⁽²⁾ₙ₋₁/*n*, by
1/(*b*²(*n*−*b*)) = 1/(*n*²*b*) + 1/(*nb*²) + 1/(*n*²(*n*−*b*)). In ℓ³/3 it is
(1/*n*)∑_{a+b+c=n} 1/(*ab*). That uses 1/(*abc*) = (1/*n*)(1/(*bc*) + 1/(*ac*) + 1/(*ab*))
and symmetry. Indeed ∑_{a+b+c=n}1/(*ab*) = ∑_{k=2}^{n−1}2*H*ₖ₋₁/*k* by grouping *k* = *a*+*b*. Thus the result is (*H*ₙ₋₁² − *H*⁽²⁾ₙ₋₁)/*n*. Adding 1/*n*² to the ℓ²/2 coefficient *H*ₙ₋₁/*n* gives *H*ₙ/*n*.
Adding 1/*n*³ and the ℓLi₂ coefficient to the ℓ³/3 coefficient gives
(*H*ₙ₋₁ + 1/*n*)²/*n* = *H*ₙ²/*n*. At *x* = ½ we have ℓ = ln 2,
Li₂(½) = *D* and Li₃(½) = *T*. Apply (ii)–(iii). ∎

*Checked.* For the five equalities and two harmonic series the full
checker requires both overlap and center distance **plus** both radii
below 2⁻⁴⁰⁰ (quick 2⁻¹⁶⁰). Overlap alone proves no identity.
It uses 2 atanh(1/3) with geometric remainder, Machin with alternating
remainders (tan(4 arctan(1/5)) = 120/119, subtract arctan(1/239)
to get tangent one in the first quadrant), and the alternating
[Markov–Apéry series, Kondratieva–Sadov (1)](https://arxiv.org/pdf/math/0405592#page=2)
as an external input for ζ(3). It also checks the Cauchy-product coefficients of (iv) exactly for *n* ≤ 80. We do not claim
priority for (iv). Both are Euler-sum evaluations of the classical type.

## 3. Three constructions on the same labels

Write *P* and *Z* with the corresponding superscript for coordinates two
and three. For every label set *S* the three vectors are

~~~math
\begin{aligned}
Y^{\mathrm t}(S)&=\Big(L(S),\ 12D(S)+6L(S)^2,\ \tfrac87\big(T(S)+L(S)D(S)+\tfrac13L(S)^3\big)\Big),\\
Y^{\mathrm a}(S)&=\Big(L(S),\ 12D(S)+6L\,L(S),\ \tfrac87\big(T(S)+L\,D(S)+\tfrac{L^2}{3}L(S)\big)\Big),\\
Y^{\mathrm r}(S)&=\sum_{n\in S'}2^{-n}\Big(\frac1n,\ \frac{12H_n}{n},\ \frac{8H_n^2}{7n}\Big).
\end{aligned}
~~~

At *S* = all labels each equals γ, by E0. At the empty set each gives zero.

**The double-sum picture.** Write *L*² = ∑_{a,b≥1} 2^−(a+b)/(*ab*), and similarly
*LD* = ∑2^−(a+b)/(*ab*²) and *L*³ = ∑2^−(a+b+c)/(*abc*). The three constructions
allocate these multiple sums differently. (T) requires **every** index in
*S*′. (A) tests one designated index, either one in *L*², **b** in
*LD* (testing *a* gives *L*(*S*)*D* instead), and any one fixed index in
*L*³. (R) tests the **sum** of the indices. This follows from the coefficient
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
   third coordinates lies in ℚ(ln 2)∖ℚ, by [Hermite–Lindemann, transcendental-Ln,
   p. 23](https://isa-afp.org/browser_info/current/AFP/Hermite_Lindemann/outline.pdf#page=23)
   at 2. These weights and positive finite packet sums are nonconstant
   rational polynomials in *L*. Irrationality alone would not settle a
   quadratic. Expanding *L* gives rational multiple series as above.
   Absolute convergence permits regrouping, and each term goes to one
   label in (A) and (R), proving countable additivity.
4. (R) has positive rational weights. *P*ʳ(*S*) and *Z*ʳ(*S*) are term selections
   from the rational series of E0(iv). Its first coordinate is *L*(*S*).
   Neither allocation selects terms of the ordinary reciprocal-cube series.

**Cost.** For absolute error 2⁻ⁿ the bounded inputs and derivatives in
(T) and (A) allow *n* + *O*(1) bits per input, including the true *L* in
(A), from *O*(*n*) terms of 2 atanh(1/3). Dyadic tails through *M* are
bounded by 2⁻ᴹ for the original powers. For (R), *H*ₖ ≤ *k* bounds the
unscaled tail by ∑_{k>M} *k*2⁻ᵏ = (*M*+2)2⁻ᴹ, so take
*M* = *n* + *O*(log *n*) with enough guard bits for the multipliers.
Use common denominators dividing fixed powers of *M*! times powers of
two for dyadic and harmonic sums, and similarly factorials and powers
of three for atanh. These have *O*(*n* log *n*) bits, giving polynomial
bit arithmetic given labels and membership. Arbitrary *S* can be
noncomputable. EqualRate86 costs polynomial bit time and space in the
**numerical** query index. Its *N*^(2+o(1)) phase visits per shell
exclude the polynomial cost per visit. No practical digit onset follows.

**A pair of sets showing the difference.** Under the law take *S* = {0} and
*R* = {1}. These are disjoint, and the first index of label 1 is
*m*₁ ∈ {3²¹⁶, 3²¹⁶+2}. Then *P*ᵗ({0,1}) − *P*ᵗ({0}) − *P*ᵗ({1}) = 12*L*({0})*L*({1}).
This is positive, between 12*L*({0})·2^−m₁/*m*₁ and 12*L*·2^(1−m₁)/*m*₁, while
*P*ᵃ is exactly additive on the same pair. At toy scale the checker splits the
packets by *m* mod 4 (index sets, not label sets of the law). It finds
*P*ᵗ(*S*) = 9.18375837073…, *P*ᵗ(*R*) = 0.23711901006… and defect
12*L*(*S*)*L*(*R*) = 0.44872702029…, whose sum is π². Meanwhile *P*ᵃ(*S*) + *P*ᵃ(*R*) = π².

## 4. Joint normality of a single selection (E1)

**Theorem E1-TA (paper proof).** With the two separate quantifiers of §1,
the five coordinates in the verdict are jointly absolutely normal.

*Proof.* On ℝ³ let the inputs be ℓ, *d*, *t*. A character constant there
has zero coefficient on *Z*ᵗ by the ℓ³ coefficient, then zero on *P*ᵗ by
the ℓ² coefficient. The remaining rows are those of *M*, with determinant
96/7. Thus only the zero character is constant. All coefficients lie in *F*.
Apply D and Weyl. Repeating the first coordinate in a sixth slot would
give a zero difference character. Joint uniformity of this five-tuple
does not imply algebraic independence of five functions of three variables. ∎

**Different sets in each coordinate.** More generally, use respective
nonempty proper sets *S*₁,…,*S*₅ in the displayed order, allowing repetitions.
Each membership coordinate varies in *V* because some labels lie on each
side. Along a line varying only the order-one factor with nonzero third
membership component, the leading cubic coefficient forces the third
character entry to vanish. Vary that factor with nonzero second component
to eliminate the quadratic in the second entry. Next vary only the
order-three factor at the fifth membership component, then only order
two at the fourth, then order one at the first. The respective surviving
slopes 8/7, 12 and 1 times the corresponding changes force each entry
to vanish. The lines can move other membership components at the same
order. This is why the argument needs no independence between sets. ∎

**Separate conclusions E1-T and E1-A.** Each triple is a projection. Directly,
Φ is onto, so no nonzero linear functional is constant on its image.
For (A) the pullback of *h* is

~~~math
M^\top h=(h_1+6Lh_2+8L^2h_3/21,\ 12h_2+8Lh_3/7,\ 8h_3/7).
~~~

This cannot vanish for nonzero *h*. The last entry is rational and the
first standard row stays rational. Other entries can be irrational, so an
integer-pattern theorem alone would miss tests. D permits these coefficients.

### 4.3 Rational weights (E1-R)

Write *U*ⱼ(*S*) = ∑_{n∈S′} 2⁻ⁿ*H*ₙʲ/*n* for *j* = 0, 1, 2. For (R) use
the product of *U*ⱼ*c*₀ + *V*, with **totals** (*L*, π²/12, 7ζ(3)/8),
before applying diag(1,12,8/7). Here *U*₀(*S*) = *L*(*S*).
The paired prefactors for *j* = 1, 2 are asymptotic to
3(log *m*)ʲ/(2*m*), from integral comparison. Despite their rational
values at integers they cannot be rational functions or finite combinations
of D's power sources at this radix. On any common residue a nonzero reduced
combination in D has a pure leading power.

**E1-R and its exact premise.** On any history with vanishing base-*b*
averages for every integer character of (R) nonconstant on this product
(for all finite families and bases), every single proper triple is jointly
absolutely normal. Indeed its product is ℝ³ and the diagonal matrix is
invertible. This linear premise also suffices for E2-M and B4(ii) for (R).
The original D86-H in the [interface](Interface.md) asks for more.
D alone gives the first coordinate. Dividing by a leading log and discarding
lower powers would leave an error bound of order 2^O(K)/log *N*,
insufficient even on this schedule. [Harmonic.md](Harmonic.md) handles
the linear premise and mixed rows separately. No part of E1-TA uses it.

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
∑ₛ*X*ₛ(*M*ᵀη)ₛ = η·*M**X* = η·γ. For (R) use the harmonic domain in §4.3 and replace *M* by diag(1, 12, 8/7). ∎

**Theorem E2-T (paper proof, unconditional).** For (T), put
η₁(*p*) = ∑ⱼ*h*ⱼ₁*p*ⱼ for *p* ∈ 𝒫. Put
*Q*ₛ(*p*,*q*) = ∑ⱼ*h*ⱼₛ*p*ⱼ*q*ⱼ for *s* = 2, 3, and
*K*(*p*,*q*,*r*) = ∑ⱼ*h*ⱼ₃*p*ⱼ*q*ⱼ*r*ⱼ. Then *h* is exceptional if and only if

1. η₁ is constant (= *c*₁) on 𝒫;
2. *Q*₂ is constant (= *c*₂) on 𝒫 × 𝒫;
3. *K* is constant (= *c*₃) on 𝒫 × 𝒫 × 𝒫.

Then *h*·*Y*ᵗ = *c*₁ln 2 + *c*₂π² + *c*₃ζ(3) identically. The only arithmetic input here is
the irrationality of ln 2, a consequence of the theorem cited in E1.0. No independence of ln 2, π², ζ(3) is assumed.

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

**Sharp counts for any number of atoms (paper proof from the E review).**
For *d* = 1, 2, 3, exposure means *c*ᵈ ≠ 0 (here the superscript
denotes the *d*th entry of the formal vector *c*). It requires at least
2^(*d*+1) − 2 distinct nonempty proper sets, even with duplicates and
arbitrary signs. Encode each set by its bit vector on atoms and add its
*d*th character coefficient to the mass there. Subtract *c*ᵈ at the
all-ones vertex and balance the total at zero. The resulting signed
weight is nonzero at all-ones. Its moments against all squarefree
monomials of degrees 1 through *d* vanish by E2-T, repeating factors
to reach degree *d*. Its constant moment vanishes by construction.

Any nonzero weight annihilating degrees through *d* needs at least
2^(*d*+1) support points. For degree zero this follows from total mass.
Otherwise split on a bit distinguishing two support points. Both slices
are nonzero and annihilate degrees through *d*−1, by multiplying a test
by that bit or its complement. Induction proves the bound. At most two
points were added. This also forces at least *d*+1 atoms.

Inclusion–exclusion attains the bounds on atoms and sets. Every monomial evaluated at
a sum of atom vectors uses at most its degree in atoms, so in the full
alternating sum toggling an unused atom cancels it. If *f* is a polynomial of degree
*d* < *A* with *f*(0) = 0, then *f*(all) is the sum over nonempty proper
*I* ⊂ {1,…,*A*} of (−1)^(A−|I|+1)*f*(α_I). For example, with atoms α₁, α₂, α₃ we get
π² = ∑_{pairs}*P*ᵗ(αᵢ∪αⱼ) − ∑ᵢ*P*ᵗ(αᵢ), and the analogous 14-term alternating sum
of *Z*ᵗ over four atoms (singles minus doubles plus triples) gives ζ(3).
These six and fourteen sets are **three and seven complementary pairs**.
They refute a blanket claim that any number of pairs exposes only ln 2. The defects one atom short are exactly
12ℓ₁ℓ₂ (π² from two atoms) and (16/7)ℓ₁ℓ₂ℓ₃ (ζ(3) from three atoms). The checker
verifies these polynomial identities exactly, and verifies the two alternating sums
numerically on a toy residue-class partition to within 2⁻⁴⁰¹.

**Finite certificate (checker §3).** Treat *L*, *D*, *T* as independent symbols.
For each family, compute exactly the kernel of the linear map
*h* ↦ (nonconstant part of *h*·*Y* on *A*). The checker also checks that the kernel
equals the kernel predicted by E2-A or E2-T. This holds on all 63 nonempty
subfamilies of the 6 unions of three atoms, on 41 sampled subfamilies of the 14
unions of four atoms (stride 409), giving 2(63+41) = 208 cases.
Full-family controls are also run separately. Quick uses 2·63 cases.
These ranks concern formal polynomials and imply no arithmetic independence. For each exceptional basis vector it checks that the constant
lies in the ℚ-span of the three endpoint polynomials. Results:

| Family | (T) kernel dim / visible | (A) kernel dim / visible |
| --- | --- | --- |
| complementary pair (2 atoms) | 1 / ln 2 | 3 / ln 2, π², ζ(3) |
| two complementary pairs *S*₁, *S*₁ᶜ, *S*₂, *S*₂ᶜ (4 atoms) | 2 / ln 2 | 6 / all three |
| all 6 unions, 3 atoms | 5 / ln 2, π² | 12 / all three |
| all 14 unions, 4 atoms | 17 / all three | 33 / all three |
| duplicate (*S*, *S*, *S*ᶜ) | 4, value rank 1 | — |

The full minimality search checks all smaller sizes for π² on three
and four atoms and for ζ(3) on four atoms. Quick skips ζ(3) minimality.
Larger counts are covered by the proof above.

**Theorem E2-M (paper proof for T/A, with the separate premise of §4.3
for R).** On either history specified in §1 for T/A, fix a finite family,
one construction and *b* ≥ 2. For R use a history satisfying its linear
premise. Let 𝔈 be the lattice of exceptional characters and *c*(*h*) ∈ ℤ³
the formal coefficient vector of the value of *h*. The orbit measures of
*y* are the empirical laws of *b*ⁿ*y* modulo one for 0 ≤ *n* < *N*, with
Fourier tests exp(2πi*h*·*x*). Every limit point ρ of the base-*b* orbit
measures of the tuple has the Fourier coefficients

~~~math
\hat\rho(h)=\hat\nu\big(c(h)\big)\ (h\in\mathfrak E),\qquad \hat\rho(h)=0\ (h\notin\mathfrak E),
~~~

for some limit ν of the orbit measures of γ after possible further
extraction. Conversely every such ν determines a tuple limit.

*Proof.* For *h* ∉ 𝔈 use D for T/A and the linear premise for R.
For *h* ∈ 𝔈 the averages coincide with those at *c*(*h*) on γ at every
length. Along any subsequence with endpoint limit ν this determines a
unique tuple limit by compactness and Fourier uniqueness. Conversely
refine any convergent tuple subsequence to obtain ν.

More explicitly, 𝔈 is saturated, since constancy survives division by
a nonzero integer. Thus a basis extends to an integer basis of the
character lattice (the quotient is finitely generated and torsion-free).
In those coordinates push ν forward by the matrix of *c* rows on the
exceptional basis and take the product with independent Haar measure on
the remaining coordinates. Undo the integer basis change. The product
has exactly the asserted Fourier coefficients, since *c* is additive
by its formulas. Any nonzero exceptional row with *c* = 0, for instance
a duplicate difference, precludes joint uniformity. ∎

Here λ denotes normalized Haar on the circle. For (A) on (*S*, *S*ᶜ), ρ = Ψ_\*(λ³ ⊗ ν) with Ψ(*u*, τ) = (*u*, τ − *u*) on
𝕋³ × 𝕋³. This is the three-endpoint form of LS-38(2). So (*Y*ᵃ(*S*), *Y*ᵃ(*S*ᶜ)) is
jointly normal in base *b* if and only if γ is. Indeed addition recovers γ,
and Haar for γ gives Haar on the pair by the invertible integer map Ψ.
The same proof applies to (R) under §4.3's premise. For (T) on (*S*, *S*ᶜ), ρ is the
pushforward of λ⁵ ⊗ ν₁ (ν₁ the ln 2 marginal) under
(*u*₁, *u*₂, *u*₃, *u*₂′, *u*₃′, τ) ↦ (*u*₁, *u*₂, *u*₃, τ − *u*₁, *u*₂′, *u*₃′). This
pair is jointly normal in base *b* if and only if ln 2 is normal there. It carries
no information on π² or ζ(3).

**The diagonal and multiple pairs.** For (A) each diagonal (*h*, *h*) on a pair
equals *h*·γ. For (T) this holds as an exceptional row only for
*h* = (*k*,0,0). More generally suppose **every binary pattern** of
the chosen splits occurs. For (T) compare *Q*₂(*p*,*p*) with
*Q*₂(*p*,*q*) where *q* flips exactly one split. Only the coefficient
of its side containing *p* drops out. It must be zero. Starting on
either side kills both coefficients. The same test works on *Q*₃,
which is constant by repeated indices in *K*. For the surviving first
coordinate equality on neighbors forces equal coefficients within each
pair. For (A) the neighbor test applies in all coordinates. This covers
two pairs realizing all four patterns. Without the premise use E2-T.

**No forced statistic.** On exceptional rows the reduction is the identity
*h*·*Y* = *c*(*h*)·γ. On the rest, cancellation supplies zero Fourier coefficients for the tuple. So the set of
possible joint orbit measures is the image of the set of possible orbit measures
of γ. Nothing is forced on γ.

**Constant control.** If the triple were rational, say (1, 1/3, 0), the exceptional
averages along 2ⁿ would be 1, −1/2 and −1/2 for η = (1,0,0), (0,1,0) and (1,1,0)
(checker). An argument proving vanishing on an exceptional row must therefore use
arithmetic specific to γ.

## 6. A boundary test with carries (B1–B4)

Fix a construction and an endpoint coordinate *e*. Let *S* be proper with 0 ∈ *S*,
and let *m*_S be the least odd *m* with λ(*m*) ∉ *S*. Put δ = γₑ − *Y*ₑ(*S*).
Write *m* = *m*_S, *u* = 2⁻ᵐ/*m*, ℓ = *L*(*S*), *d* = *D*(*S*).
By retaining the first omitted term and bounding the entire tail,
the missing mass at order *s* lies between *u*/*m*^(*s*−1) and twice
that. Thus the *L* defect lies in [*u*,2*u*]. In (T) and (A) both *P*
defects lie between 6*Lu* and (24+24*L*)*u*, using
*L*²−ℓ² = (*L*+ℓ)(*L*−ℓ). Both *Z* defects lie between (8/21)*L*²*u*
and (16/7)(1+*L*+*D*+*L*²)*u*. Indeed
*LD*−ℓ*d* = (*L*−ℓ)*D* + ℓ(*D*−*d*), and
(*L*³−ℓ³)/3 lies between *L*²(*L*−ℓ)/3 and *L*²(*L*−ℓ).

For (R) divide out the fixed multiplier at index *j* = 0,1,2. The
defect is between *uH*ₘʲ and *uH*ₘʲ∑_{k≥0}(1+*k*)ʲ2⁻ᵏ since
*H*ₘ₊ₖ ≤ (1+*k*)*H*ₘ. Consequently for fixed *b* and
*J* = ⌊log_b(1/δ)⌋,

~~~math
J=\frac{m+\log_2 m-j\log_2 H_m}{\log_2 b}+O(1)
~~~

using *j* = 0 throughout (T) and (A). The correction is unbounded
for positive *j*. In every case *m* ≥ 3²¹⁶, so 0 < δ < 0.01 by these
bounds (even *H*ₘ ≤ *m* suffices). Each total is farther than 0.01
above its floor by the enclosures in §2. Integer parts therefore agree.
Use ordinary floor digits, integers *k* ≥ 0 and
cp = max{*k* : ⌊*b*ᵏ*Y*ₑ(*S*)⌋ = ⌊*b*ᵏγₑ⌋}.

**Theorem B1 (paper proof).**

- (i) cp = max{*k* : {*b*ᵏγₑ} ≥ *b*ᵏδ}, the agreeing set is an initial segment,
  and cp ≤ *J*.
- (ii) **Carries.** Let *z* be the length of the run of zero base-*b* digits of γₑ
  ending at position *J*. Then *J* − *z* − 1 ≤ cp ≤ *J*.
- (iii) If μ is an upper bound for the irrationality exponent of γₑ, then for every
  ε > 0 there is *J*₀ = *J*₀(γₑ, *b*, ε) such that cp ≥ ⌊*J*/(μ+ε)⌋ whenever
  *J* ≥ *J*₀. External inputs are
  μ(ln 2) ≤ 3.57455391 [Marcovecchio, Thm 1.1 (1), p. 147](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1),
  μ(π²) = μ(ζ(2)) ≤ 5.095412 [Zudilin, published abstract](https://link.springer.com/article/10.1007/s40316-014-0016-0)
  (round up the expansion in [v3, Thm 1](https://arxiv.org/pdf/1310.1526v3)),
  and μ(ζ(3)) ≤ 5.513891 [Rhin–Viola (1.4), p. 270](https://www.impan.pl/shop/en/publication/transaction/download/product/82430#page=2).
  Scaling by 6 preserves the exponent by clearing denominators in both
  directions and absorbing fixed factors in an arbitrarily small exponent loss.
  These give cp/*J* ≥ 0.2797, 0.1962 and 0.1813 asymptotically. *J*₀ is
  not made effective here, so for one fixed *S* such as {0} only (i)–(ii) are
  quantitative.

*Proof.* (i) ⌊*b*ᵏ(γ−δ)⌋ = ⌊*b*ᵏγ⌋ exactly when {*b*ᵏγ} ≥ *b*ᵏδ. Agreement at
level *k* implies agreement below *k*, because ⌊*b*^(k′)*y*⌋ = ⌊⌊*b*ᵏ*y*⌋/*b*^(k−k′)⌋.
At *k* = *J*+1 we have *b*ᵏδ > 1. (ii) If *z* = *J* (including zero) the lower bound is vacuous. Otherwise at *k* = *J*−*z*−1 the next digit of γ is
nonzero, so {*b*ᵏγ} ≥ 1/*b* ≥ *b*^(k−J) ≥ *b*ᵏδ. (iii) For *q* = *b*ᵏ ≥ *q*₀(ε) we have
{*q*γ} ≥ ‖*q*γ‖ ≥ *q*^(1−μ−ε), which is at least *b*^(k−J) ≥ *b*ᵏδ once
*k*(μ+ε) ≤ *J*. Use the indicated floor, or first use ε/2 to absorb the floor eventually. ∎

Under the law, *S* = {0} has *m*_S ∈ {3²¹⁶, 3²¹⁶+2}. Since 3²¹⁶ has 343 bits,
*J*₂ ∈ [*m*_S+341, *m*_S+342] for ln 2. At toy scale (complement = packets *m* ≥ *m*₀,
*m* ≡ *m*₀ mod 4, which is not the law), the checker tests both bounds for all seven coordinates
at *m*₀ ∈ {61,125,251} in bases 2 and 10. For example at 125 the binary
triangular π² row has *J* = 128, *z* = 4 and cp = 123. The harmonic row
has *J* = 125, *z* = 1 and cp = 123. These are finite measurements.

For B2–B4 fix an integer *h* ≠ 0, 0 < β < 1 and 0 < ε < 1−β.
Write e(*x*) = exp(2πi*x*) and use positive lengths *n*.

**Theorem B2 (Weyl comparison).** For 0 ≤ *k* ≤ *J*,
|e(*hb*ᵏ*Y*ₑ(*S*)) − e(*hb*ᵏγₑ)| ≤ 2π|*h*|*b*^(k−J). Put
*J*′ = *J* − ⌈log_b(2π|*h*|/ε)⌉. Require *J*′ ≥ 1 for transfer. Then for *n* ≤ *J*′ the averages
*A*ₙ(·) = (1/*n*)∑_{k<n} e(*hb*ᵏ·) satisfy |*A*ₙ(*Y*ₑ(*S*)) − *A*ₙ(γₑ)| ≤ ε.

This follows by the 2π Lipschitz bound and averaging. Exact digit agreement
is asserted only through cp. Removing the final *n*−*J*′ unit terms from a
sum with bound |*A*ₙ(*Y*ₑ(*S*))| ≤ β at one *n* ≥ *J*′ transfers to

~~~math
|A_{J'}(\gamma_e)|\le\frac{n\beta+(n-J')+\varepsilon J'}{J'},
~~~

which is nontrivial exactly when *n*(1+β) < *J*′(2−ε).

**Definition.** A bound *B*(*n*), which may depend on the labels, on *S*, *b*, *h* and *n*,
is **head-oblivious** if it bounds both |*A*ₙ(*Y*ₑ(*S*))| and |*A*ₙ(*Y*ₑ(*S*) − γₑ)|.
For (A) and (R), *Y*ₑ(*S*) − γₑ = −*Y*ₑ(*S*ᶜ). So a head-oblivious bound cannot
distinguish a class sum from its negated complement. D retains the true head
in centering. Taking absolute values on a conditional mean alone does
not establish both prefix bounds. B3 concerns only the specified
magnitude estimate and this transfer.

**Theorem B3 (trivial transfer for head-oblivious estimates, paper proof).** For every
head-oblivious bound *B* and every *n*, the transferred bound is at least 1, for
*n* < *J*′ and for *n* ≥ *J*′ alike. Consequently a head-oblivious onset
for level β, that is a point after which *B* ≤ β, is at least *J*′(2−ε)/(1+β). This
is exactly the threshold above which transfer gives nothing. The two inequalities
never overlap.

*Proof.* For *k* < *J*′, the model −δ has |e(−*hb*ᵏδ) − 1| ≤ ε. Hence
|*nA*ₙ(−δ)| ≥ min(*n*, *J*′)(1−ε) − (*n*−*J*′)₊. So *nB*(*n*) is at least that, and
for *n* < *J*′ the direct transfer gives *B*(*n*)+ε ≥ 1 and
*B*(*n*) ≥ 1−ε > β. For *n* ≥ *J*′ substitute *B*(*n*) for β in the
display to obtain at least 1. Hence even one success at level β needs
*n*(1+β) ≥ *J*′(2−ε). ∎

**Theorem B4 (limits through larger unions; implication).** Let *S*_I be proper,
contain 0, and have *m*_{S_I} → ∞. For example, the cofinite
*S*_I = ℕ∖{*I*} has *m*_{S_I} ∈ {3^(r_I), …, 3^(r_I) + 2*I*} with *r*_I = (3(*I*+1))³. Then:

- (i) *Y*ₑ(*S*_I) → γₑ, and cp(*S*_I) → ∞, at least *J*_I/(μ+ε) eventually.
- (ii) Let *n*_*(*S*, β) be the least *n*₀ with |*A*ₙ(*Y*ₑ(*S*))| ≤ β for all *n* ≥ *n*₀.
  Set it to infinity if absent. Finiteness follows for T/A by E1-TA
  on either history and for R under §4.3's linear premise. If sup_I *n*_*(*S*_I, β) < ∞, then
  |*A*ₙ(γₑ)| ≤ β for all large *n*.
- (iii) Every head-oblivious onset along *S*_I tends to infinity, at least
  *J*′_I(2−ε)/(1+β).

*Proof.* (i) is B1. For (ii), at fixed *n* we have *A*ₙ(*Y*ₑ(*S*_I)) → *A*ₙ(γₑ), by continuity.
A common bound therefore passes to the limit at each such length, even
without assuming per-set normality. (iii) is B3. ∎

For γₑ = ln 2, *b* = 2, *h* = 1, the conclusion of (ii) with β < 1 says that no limit
orbit measure of ln 2 has |ν̂(1)| > β. In particular none is δ₀. The first missing estimate is an eventual modulus bound β < 1
at even one nonzero frequency for the actual endpoint. A bound for a
mixed row would concern only that combination. Full normality needs
vanishing at every nonzero frequency. B3 leaves open other transfers,
including estimates that distinguish the initialized head.

## 7. Comparison with earlier results

- [LS-38(2)](../../phase83/Factors/README.md) gives the scalar additive pair
  law. E2-M treats entire families on a shared partition.
- [LS-41](../../phase84/Logarithm/README.md) gives the binary carry identity
  for real splits. Its agreement argument uses the pair law. E2-M supplies
  that law for each additive coordinate under its stated hypotheses, hence
  equivalences only. B1 instead compares one selected prefix to the total.
- [BA-334 and BA-337](../../../docs/barriers.md) concern respectively the
  surviving diagonal and synchronized ln 2 replacements. [GF-545](../../../docs/registry/GF.toml)
  tests literal ln 2 and π heads. We add no initialized head estimate.
- [LS-47](../../phase85/Mixed/README.md) uses inverse first powers and
  [LS-50](../../phase85/Common/README.md) gives marginals. The equal-rate
  joint step here comes from D on its cube-root schedule.

## 8. Failed routes and adversarial controls

1. Three complementary pairs already refute protection of π² under (T).
   Seven refute protection of ζ(3). The checker tests closure under taking
   complements, both triangular ranks, duplicate rows and the all-label
   row in both modes. The rational endpoint control counts cube roots exactly.
2. Generic ranks supply no independence of the totals. E2-T uses only
   irrationality of *L*. Transcendence is used separately in E1.0.
3. Rational values on slots do not put (R) in D. See §4.3.
4. The prefix checker encloses floors and tests the terminal run bound.
   It gives no effective exponent threshold for {0}. At *m*₀ = 125,
   *b* = 2, *h* = 1, ε = 1/4, β = 1/2 it certifies *J* = 131 and
   *J*′ = 126, bounds the first 126 phase differences by Lipschitz and
   evaluates the transfer identity, which holds by algebra alone and tests no digits, with min(*n*,*J*′)(1−ε) − (*n*−*J*′)₊
   through *n* = 393. No floating Weyl samples are needed.

## 9. Evidence

| Claim | Evidence and limits |
| --- | --- |
| E0 and E1.0 | Paper proof with External input for Basel and transcendence, Finite certificate for enclosures and algebra |
| E1-TA and E2-M for T/A | Paper proof from reviewed D for both histories |
| E2-A/T and E2-T′ | Paper proof for formal rows, finite checks on small families |
| E1-R, E2-M for R and per-set finiteness | Separate [paper proof](Harmonic.md) for random and modified selector, Conditional for EqualRate86 beyond *L* |
| B1–B4 | Paper proof with External input for B1(iii), per-set premise as above |
| Digit laws for unchanged totals | Open |

## 10. Replay

See [HailReplay.md](HailReplay.md) for exact commands, hashes and both
interpreter modes. The transcripts certify only the finite checks described above.
