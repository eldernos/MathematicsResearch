# Higher-order Wallis–exponential deformations of π/e

**Paper proof.** Fix an integer *r* ≥ 0 and rational parameters *t*₀, …, *t*ᵣ, then let *n* tend to infinity. Define

~~~math
a_n=\frac{n!}{(2n+1)!!},\qquad F(z)=\sum_{n\ge0}a_nz^n.
~~~

The multiplier is

~~~math
B(z)=e^{-z}+\sum_{j=0}^r t_j(z-1)(z-2)^j.
~~~

Let *c*ₙ be the coefficient of *z*ⁿ in *BF*, and let *S*ₙ = Σₖ₌₀ⁿ *c*ₖ. Every choice gives 2 lim *S*ₙ = π/e. Put *n*↓*j* = *n*(*n*−1)⋯(*n*−*j*+1), and let *d*ⱼ = 1·3⋯(2*j*−1), with empty products 1. Then

~~~math
\frac{c_n}{a_n}=\sum_{j=0}^r\frac{d_j B^{(j)}(2)}{j!\, n\!\downarrow\!j}+O_{r,t}(n^{-r-1}).
~~~

The coefficient vector in this falling-factorial basis ranges over precisely the translate of ℚʳ⁺¹ by the vector with entries exp(−2)(−1)ʲ*d*ⱼ/*j*!. For arbitrary complex multipliers with coefficients *b*ₖ the same expansion holds with little-*o*(*n*⁻ʳ) if Σₖ |*b*ₖ|2ᵏ(*k*+1)ʳ⁺¹ᐟ² < ∞. The exponent is optimal as a universal absolute weight at every fixed *r*.

The setting extends [GF-599 and BA-318](../../phase80/Analytic/README.md) and answers the transfer and weight questions in [the Phase 81 dispatch](../../../docs/phase81-dispatch.md#f--higher-order-analytic-deformations). The statements below use no algebraic-independence hypothesis on π and *e*. No benchmark statuses change. Finite checks establish finite instances only. Cross-model review is not independent human peer review.

## The finite identity and the rational range

**Paper proof.** The Wallis integral is 2ⁿ*a*ₙ = ∫₀¹ (1−*u*²)ⁿ d*u*, by integration by parts starting at *n* = 0. In particular *a*ₙ ≤ 2⁻ⁿ and summing under the integral gives *F*(1) = 2∫₀¹ d*u*/(1+*u*²) = π/2. Since *B* is entire and the double series at 1 converges absolutely, Σ *c*ₙ = *B*(1)*F*(1) = π/(2*e*).

Start with the multiplier (*z*−2)ʲ and *n* ≥ *j*. Substituting the integral into its binomial expansion makes the coefficient equal to 2ʲ⁻ⁿ*I*ₙ,ⱼ, where *I*ₙ,ⱼ = ∫₀¹ *u*²ʲ(1−*u*²)ⁿ⁻ʲ d*u*. Integrating the derivative of *u*²ʲ⁻¹(1−*u*²)ⁿ⁻ʲ⁺¹ gives *I*ₙ,ⱼ / *I*ₙ,ⱼ₋₁ = (2*j*−1)/(2(*n*−*j*+1)). Hence

~~~math
\frac{[z^n](z-2)^j F(z)}{a_n}=\frac{d_j}{n\!\downarrow\!j}.
~~~

The exponential multiplier has Taylor coefficients at 2 equal to exp(−2)(−1)ʲ/*j*!. Its finite expansion through order *r* follows from the theorem below, which justifies the use of these coefficients despite the convolution endpoint. For the polynomial part use (*z*−1)(*z*−2)ʲ = (*z*−2)ʲ + (*z*−2)ʲ⁺¹. With *t*₋₁ = 0, the Taylor coefficient at 2 of degree *j* ≤ *r* is exp(−2)(−1)ʲ/*j*! + *t*ⱼ + *t*ⱼ₋₁. Given a rational shift in each output, divide by *d*ⱼ and solve for *t*ⱼ in ascending order. Each step uniquely gives a rational parameter.

The falling-factorial map from the ordinary derivatives *B*⁽ʲ⁾(2) is diagonal with entries *d*ⱼ/*j*!. For the power basis set

~~~math
M_{mj}=\frac{d_j}{j!}[x^{m-j}]\prod_{i=0}^{j-1}(1-ix)^{-1},\qquad 0\le j\le m\le r.
~~~

The coefficient of *n*⁻ᵐ is Σⱼ₌₀ᵐ *M*ₘⱼ *B*⁽ʲ⁾(2), with diagonal *d*ₘ/*m*! and entries above the diagonal zero. Its exact range is exp(−2) times the vector with entries Σⱼ₌₀ᵐ (−1)ʲ*M*ₘⱼ, plus ℚʳ⁺¹. The rational change between the two bases is unit triangular. The countable affine sets specify the full attainable ranges.

At order zero the limit is exp(−2)+*t*₀. At order one the limit of *n*(*c*ₙ/*a*ₙ−*B*(2)) is *t*₀+*t*₁−exp(−2) (with *t*₁ = 0 when *r* = 0). For fixed *t*₀, increasing *t*₁ by one changes *n c*ₙ/*a*ₙ by exactly (*n*+2)/(*n*−1) for *n* ≥ 2, by the identities at *j* = 1 and 2. Note that Phase 80's *t*-direction *t*(*z*−1)(1−exp(−*z*)) lies outside the displayed polynomial-perturbation family (only its *s*-direction (*z*−1)(*z*−2) lies inside); applying the general weighted expansion theorem (which holds for every entire multiplier) to the Phase 80 multiplier exp(−*z*)+*t*(*z*−1)(1−exp(−*z*))+*s*(*z*−1)(*z*−2) gives its own values *t*+(1−*t*)exp(−2) and *t*+*s*−exp(−2), recovering both GF-599 limits with the original parametrization.

## The moving endpoint and sharpness

**Paper proof.** Fix *r* before choosing *B*. Put *w*ₖ = 2ᵏ*b*ₖ and *R*ₙₖ = *a*ₙ₋ₖ/(2ᵏ*a*ₙ) for *k* ≤ *n*, extended by zero for *k* > *n*. For *k* ≤ *n* the ratio is the product of (1+1/(2*m*)) over *n*−*k* < *m* ≤ *n*. Comparing harmonic sums after taking logarithms gives *R*ₙₖ ≤ √(*e*(*n*+1)/(*n*−*k*+1)) ≤ √(*e*(*k*+1)). At *k* = *n*, squaring each factor bounds it below by 1+1/*m*, so *R*ₙₙ ≥ √(*n*+1).

For *k* ≤ *n*, expand *z*ᵏ around 2 and apply the centered identity to get

~~~math
R_{nk}=\sum_{j=0}^k\binom{k}{j}\frac{d_j}{2^j(n\!\downarrow\!j)}.
~~~

For all *k* ≥ 0 and *n* > 2*r* let *T*ₙₖ be the sum through min(*k*,*r*) on the right. If *k* ≤ *n*/2, consecutive terms of the exact sum have ratio

~~~math
\frac{k-j}{n-j}\frac{j+1/2}{j+1}\le k/n.
~~~

Thus 0 ≤ *R*ₙₖ−*T*ₙₖ ≤ 2(*k*/*n*)ʳ⁺¹, including the empty remainder at *k* ≤ *r*. If *n*/2 < *k* ≤ *n*, then 0 ≤ *R*ₙₖ−*T*ₙₖ ≤ *R*ₙₖ and *n*ʳ ≤ (2*k*)ʳ. If *k* > *n*, each term of *T*ₙₖ is bounded by (2*k*/*n*)ʲ, because *d*ⱼ/(2ʲ*j*!) ≤ 1 and *n*↓*j* ≥ (*n*/2)ʲ. It follows in that case that *n*ʳ*T*ₙₖ ≤ (*r*+1)(2*k*)ʳ (and for sufficiently large *n* ≥ *n*₀(*r*) where 2(*n*↓*r*) ≥ *n*ʳ, the sharper bound *n*ʳ*T*ₙₖ ≤ 2(*r*+1)*k*ʳ used in `check.py` holds since *n*ʲ/(*n*↓*j*) ≤ *n*ʳ/(*n*↓*r*) ≤ 2). Together the three bounds give a constant depending only on *r* times (*k*+1)ʳ⁺¹ᐟ² for the scaled absolute remainder. For each fixed *k* the scaled remainder tends to zero by the first bound. Dominated convergence on the entire sum now gives

~~~math
\sum_{k\ge0}w_k(R_{nk}-T_{nk})=o(n^{-r}).
~~~

Each differentiated series through order *r* converges absolutely and uniformly on the disc of radius 2, including the boundary, so Σ *w*ₖ*T*ₙₖ has exactly the asserted derivative coefficients. The estimates give domination independent of *B* after multiplication by its weighted sequence, and the little-*o* applies to each fixed multiplier. At order *r*+1 the exponential and the polynomial satisfy the same weighted condition, yielding the stated big-*O* at order *r*.

**Sparse adverse control.** For each *r*, take *w*ₖ = *k*⁻ʳ⁻¹ᐟ² on positive powers of 4 with *k* ≥ 4 and zero elsewhere. These coefficients and *b*ₖ = 2⁻ᵏ*w*ₖ are rational. Every weaker weight exponent works on this sequence and the differentiated series converge through order *r*. For *n* in the support the scaled diagonal term is (*R*ₙₙ−*T*ₙₙ)/√*n* ≥ 1−Oᵣ(*n*⁻¹ᐟ²), since *T*ₙₙ ≤ *r*+1. All included remainders are nonnegative. The omitted scaled contribution is bounded by a constant times the sum of *k*⁻¹ᐟ² over support indices *k* > *n*, hence Oᵣ(*n*⁻¹ᐟ²). Consequently the liminf of the scaled residual along the support is at least 1. This rules out the order-*r* little-*o*, while the weights for every smaller integer order give their expansions.

The counterexample can also have rational coefficients and the exact endpoint. If *G* is the sparse multiplier just constructed, use exp(−*z*)+(*z*−1)*G*(*z*). Its weighted coefficients from *G* are paired as −*w*ₖ at *k* and 2*w*ₖ at *k*+1. Write *E*ₙₖ = *R*ₙₖ−*T*ₙₖ. For *k*+1 ≤ *n* the exact binomial sum above shows that *E*ₙ,ₖ₊₁ ≥ *E*ₙₖ ≥ 0, so included pairs contribute nonnegatively. At *n* = *N*+1 for a support index *N*, the last pair has *R*ₙ,ₙ₋₁ = 2*R*ₙₙ/3. Its scaled residual has liminf at least 4/3 because *T*ₙₙ and *T*ₙ,ₙ₋₁ are bounded in *n*. Entirely omitted pairs have the same Oᵣ(*n*⁻¹ᐟ²) bound as before. The exponential residual tends to zero after scaling. This supplies sharpness within the universal absolute-weight class even with rational coefficients and the common value at 1 (note that these sparse controls have radius of convergence exactly 2 and are not entire, so they lie outside the entire exp(−*z*) + polynomial family; sharpness is a property of the universal absolute weight, not of that entire subfamily, and the exact-endpoint pair control is audited analytically above rather than in `check.py`).

**Dense control.** Take *w*ₖ = (*k*+1)⁻ʳ⁻³ᐟ². The claimed sufficient weighted sum is harmonic and diverges. For *k* ≤ *n*/2 the scaled total remainder is bounded by Oᵣ(*n*⁻¹ Σₖ≤ₙ (*k*+1)⁻¹ᐟ²). In the interval *n*/2 < *k* ≤ *n*, the sharper square-root bound yields Oᵣ(*n*⁻¹ Σ₁≤ₗ≤ₙ *l*⁻¹ᐟ²) for the scaled total. For *k* > *n* the scaled bound is a constant times the sum of (*k*+1)⁻³ᐟ² over *k* > *n*. All three bounds tend to zero. Combined with the sparse controls above, the weight exponent *r* + 1/2 is sufficient and universally sharp, while this dense control shows the absolute sum condition is not necessary for an individual multiplier.

## Differential equations and recurrences

**Paper proof.** Write *P* = *B*−exp(−*z*), *X* = exp(−*z*), *H* = 1/√(*z*(2−*z*)) on (0,2), and *h*ₙ = [*z*ⁿ]*XF*. The identity *z*(2−*z*)*F*′+(1−*z*)*F* = 1 follows from the first-order recurrence (2*n*+1)*a*ₙ = *n a*ₙ₋₁ for *n* ≥ 1. Differentiating gives a homogeneous equation of order two for *F*. If *F* had a homogeneous equation of order one over ℂ(*z*), its logarithmic derivative would be rational, forcing *F* rational by substitution into the inhomogeneous equation. The Wallis integral gives the square-root singularity at 2, which rules out rationality. Multiplication by *X* preserves minimal differential order by conjugation, so *XF* also has minimal order two.

For *P* ≠ 0 the product (*X*+*P*)*F* has minimal homogeneous order four over ℂ(*z*). The span of *F*, *XF*, 1, *X* over that field is closed under differentiation and gives the upper bound. For the lower bound, the antiderivative in [Phase 80 E1](../../phase80/Analytic/README.md#e1--wallis-integral-and-exact-recurrence) gives *F* = 2*H* arcsin√(*z*/2). A loop around 0 fixes *F* and negates *H*. At 2, *F*−π*H* is analytic by the complementary arcsine identity. A loop around 2 sends *F* to *F*−2π*H* and negates *H*. One composition translates *F* by 2π*H* and fixes *H*. Thus a rational function relation α*F* + β*XF* + γ + δ*X* = 0 gives 2π*H*(α + β*X*) = 0 upon translation, forcing α = β = 0 since *X* is transcendental over ℂ(*z*), and then γ = δ = 0 by independence of 1 and *X* over ℂ(*z*). An operator annihilating (*X*+*P*)*F* therefore kills both *PF* and *XF*, since its two outputs lie in the two independent spans. By the translation it kills *PH* and *XH* as well. These four solutions are independent over ℂ by translating any constant relation and then using independence of *P* and *X* over ℂ. Hence a regular base point requires order at least four. The same translation shows the products, and their quotient by 1−*z*, have infinitely many branches at generic base points, so an algebraic prefactor times an entire function of an algebraic argument cannot represent these same generating series.

For sequences, put *u*ₙ = (−1)ⁿ/*n*! and use zero negative indices. The exact recurrence is

~~~math
(2n+1)h_n=(n-2)h_{n-1}+h_{n-2}+u_n.
~~~

It gives a homogeneous scalar recurrence for *h* with lag at most three after eliminating *u* via *nu*ₙ = −*u*ₙ₋₁. The four entries *h*ₙ, *h*ₙ₋₁, *u*ₙ, *a*ₙ give a state over ℚ(*n*) for *c*ₙ beyond the polynomial degree, because each finite shift of *a* is a rational-function multiple of *a*ₙ. Linear dependence of five successive output rows gives a scalar recurrence of lag at most four over ℚ(*n*), with denominators clearable. These are recurrence upper bounds. The Wallis sequence itself has lag one although its generating function requires homogeneous differential order two.

## Reduced denominators

**Paper proof.** Use the positive reduced denominator *den* and valuations *v*ₚ normalized by *v*ₚ(*p*) = 1, with *v*ₚ(0) = +∞. Write either sequence *y*ₙ (*c*ₙ or *S*ₙ) as an exponential part *g*ₙ plus a correction *u*ₙ^pol. Their generating functions are exp(−*z*)*D* and *U*, respectively.

| Sequence | *D* | *U* |
| --- | --- | --- |
| *c*ₙ | *F* | *PF* |
| *S*ₙ | *F*/(1−*z*) | −*F* times Σⱼ *t*ⱼ(*z*−2)ʲ |

Let *d* clear the denominators of the *t*ⱼ (use *d* = 1 for the zero polynomial). From *a*ⱼ = 2ʲ(*j*!)²/(2*j*+1)!, each factorial-floor difference 2⌊*j*/*p*ᵏ⌋−⌊(2*j*+1)/*p*ᵏ⌋ is 0 or −1. Therefore *v*ₚ(*a*ⱼ) ≥ −⌊logₚ(2*j*+1)⌋, and the same bound holds for the coefficient *D*ⱼ of *D* by the valuation inequality for sums. The correction satisfies *v*ₚ(*n*!*u*ₙ^pol) ≥ *v*ₚ(*n*!)−*v*ₚ(*d*)−⌊logₚ(2*n*+1)⌋. For *p* = 2 one also has *v*₂(*a*ⱼ) = *v*₂(*j*!), by the odd double factorial, giving the stronger correction bound *v*₂(*n*!)−*v*₂(*d*).

For 0 ≤ ρ < *p*, let *n* = ρ+*pm*. In the next formula write *D*ⱼ for the ordinary coefficient of *D*. Define the restricted series

~~~math
G_{p,\rho}(x)=\sum_{j\ge0}(-1)^jD_j\prod_{i=0}^{j-1}(\rho+px-i).
~~~

Each summand has coefficient valuations at least ⌊*j*/*p*⌋−⌊logₚ(2*j*+1)⌋ because at least ⌊*j*/*p*⌋ factors are coefficientwise multiples of *p*. This lower bound tends to infinity. At nonnegative integer *m* all terms with *j* > *n* vanish, and *G*ₚ,ρ(*m*) = (−1)ⁿ*n*!*g*ₙ by exact convolution.

### Explicit exceptional residue classes at 2 and 3

**Paper proof with a finite arithmetic table.** In each table row *ε* is the valuation of the content of *G*ₚ,ρ (the least valuation among its coefficients). The polynomial shown is *p*⁻ᵋ*G*ₚ,ρ reduced over the field with *p* elements. The table follows by summing *j* = 0 through 17. For *j* ≥ 18 write *q* = ⌊*j*/*p*⌋. Then *p*ᑫ⁻¹ > 2*p*(*q*+1)−1 ≥ 2*j*+1, from the cases *q* = 9 at 2 and *q* = 6 at 3 and induction on *q*. Thus omitted terms have coefficient valuation ≥ 2, enough for every normalization in the table. To reproduce the finite arithmetic, start with the constant polynomial 1, then multiply by ρ−*j*+*px* after adding the *j*th term. Use *a*₀ = 1 and (2*j*+3)*a*ⱼ₊₁ = (*j*+1)*a*ⱼ, accumulating Σᵢ≤ⱼ *a*ᵢ for the sums column. The checker performs this computation with exact rationals.

| Prime | ρ | Coefficient part ε and reduction | Roots mod *p* | Partial-sum part ε and reduction | Roots mod *p* |
| --- | --- | --- | --- | --- | --- |
| 2 | 0 | 0, 1 | ∅ | 0, 1 | ∅ |
| 2 | 1 | 1, 1+*x* | 1 | 0, 1 | ∅ |
| 3 | 0 | 0, 1+*x*² | ∅ | 0, 1+2*x*² | 1, 2 |
| 3 | 1 | −1, 2+2*x* | 2 | −1, 2+2*x* | 2 |
| 3 | 2 | 0, *x*+2*x*² | 0, 1 | −1, 2+2*x* | 2 |

Each root in the table is simple. Lifting digit by digit gives one *p*-adic root ξ in each listed class. Indeed at precision *p*ᵏ, changing *m* by *u p*ᵏ changes the normalized series modulo *p*ᵏ⁺¹ by *u p*ᵏ times its derivative, so exactly one digit lifts. The argument applies to the restricted series by coefficientwise convergence. On the corresponding residue class the normalized series has valuation *v*ₚ(*m*−ξ), since the divided difference with ξ reduces to the unit derivative. Away from these classes its valuation is 0. Adding *ε* gives the exact valuation of *n*!*g*ₙ, allowing +∞ at a root. These formulas specify where the exponential part can lose denominator factors. For the deformed sequences they give the valuation of the full normalized sum whenever it is strictly below the valuation of the polynomial correction. When the valuations coincide, cancellation must be checked for the actual deformation.

In particular, for each fixed rational deformation the reduced denominator of *S*ₙ has **exactly** *v*₂(*n*!) factors of 2 whenever *v*₂(*n*!) > *v*₂(*d*). There are no late exceptions at 2 for this partial-sum factor, and doubling subtracts one factor of 2 when the exponent is positive. The coefficient sequence has one potentially exceptional 2-adic class among odd indices. At 3 the sum has four simple root classes in *m*, translated to *n* ≡ 3, 6, 7, 8 modulo 9. Every sufficiently deep exception to the bound at 3 must lie on the lifted classes, whose exact valuations grow with depth. The finite checker reports residues of these roots through 28 digits in the relevant prime and verifies each interpolation against the exact sequences through *n* = 96.

### Every fixed exponential and the remaining approximation gap

**Paper proof.** For each fixed rational deformation and real *A* > 1, in every interval [*Y*,2*Y*] with *Y* ≥ 1 there are Oₜ,ₐ(1) indices at which the smaller of the two reduced denominators is ≤ *A*ⁿ. To see this, fix *p*, ρ and a row *D*. The exponential part is eventually nonzero in both rows, by the positive leading limit exp(−2) for *h*ₙ/*a*ₙ and the nonzero limit π/(2*e*) for the undeformed partial sums. So some nonnegative integer evaluation of *G*ₚ,ρ is nonzero. Choose a truncation far enough that the coefficient of least valuation *b*, with largest index *L* among those attaining *b*, has stabilized at every longer truncation. This is possible since the coefficient valuations of the summands tend to +∞ and the chosen evaluation supplies an upper bound for *b*.

Take a truncation long enough to evaluate the entire interval exactly at its integer arguments *m*. At any *L*+1 distinct such arguments the order-*L* divided difference has valuation *b*. It is the degree-*L* coefficient of the remainder modulo the monic product of the *L*+1 linear factors, so lower powers contribute zero and higher powers contribute terms of valuation > *b*. The explicit Lagrange sum then shows that at least one of the *L*+1 evaluations has valuation ≤ *b*+*L* logₚ(2*Y*). This leaves at most *L* exceptions in the residue. Off those exceptions the correction has higher valuation for large *Y*, and the resulting reduced denominator has valuation ≥ *n*/(*p*−1)−Oₚ,ₜ(log(2*Y*)). Taking finitely many primes with Σₚ log *p*/(*p*−1) > log *A* yields the assertion, including small intervals after enlarging the exception count. Such finite prime sums are unbounded, since the Euler products over *p* ≤ *m* dominate Σₖ≤ₘ 1/*k*, and −log(1−1/*p*) ≤ 1/(*p*−1). Thus the exceptions through *N* number Oₜ,ₐ(log(2*N*)). For sums and 1 < *A* < 2 the exact factor at 2 gives the bound eventually at every index.

To check the real error, let *J* be the first derivative index with *B*⁽ᴶ⁾(2) ≠ 0. It exists with *J* ≤ *r*+2 because the derivative of order *r*+2 comes solely from exp(−*z*). Put *C* = (2*J*−1)!! *B*⁽ᴶ⁾(2)/*J*!, with the empty double factorial equal to 1. The expansion gives *c*ₙ ∼ *C a*ₙ*n*⁻ᴶ. For each fixed ℓ ≥ 1, *a*ₙ₊ℓ/*a*ₙ tends to 2⁻ℓ and is bounded by 2⁻ℓ. The scaled coefficient term therefore converges to *C*2⁻ℓ and is summably dominated by a constant times 2⁻ℓ. Summing the tail gives π/e−2*S*ₙ ∼ 2*C a*ₙ*n*⁻ᴶ, in particular an eventual nonzero error of size 2⁻ⁿ*n*⁻ᴶ⁻¹ᐟ² up to fixed positive factors by Stirling. The reduced denominator times the absolute error diverges off the O(log *N*) exceptional set for any fixed *A* > 2.

**Open.** For a subsequence of doubled partial sums with bounded reduced denominator times absolute error, the exact 2-factor already consumes 2ⁿ up to a polynomial in *n*, since *v*₂(*n*!) = *n* minus the binary digit sum. Hence the reduced 3-factor must have exponent O(log *n*). The correction at 3 has valuation at least *n*/2−O(log *n*) after multiplication by *n*!, so the table forces *v*₃(*m*−ξ) ≥ *n*/2−O(log *n*) in one of the four partial-sum branches. Sufficiency would require the other prime factors and the actual error as well. The strongest objection to an all-index exclusion is that a simple root provides integer representatives to every depth, and a lifting table alone gives no lower bound on the size of those representatives in terms of depth. The first remaining gap is an upper bound on approximation of the four fixed 3-adic roots by the integer arguments *m* that excludes this linear-in-*n* depth. The next test is to study the least nonnegative representatives modulo 3ᵏ and seek a provable lower growth bound relative to *k*. Two qualifying indices in the same branch would be separated by a multiple of 3 to the smaller qualifying depth, but this alone allows an infinite sparse subsequence.

## Padé at the same endpoint

**Finite certificate.** Test diagonal [*m*/*m*] approximants of *BF* for *m* ∈ {1,2,4,8,12}, using the undeformed case and three rational deformations. Each exact solve has full rank, matches the Taylor series through degree 2*m* and gives a denominator polynomial with nonzero value at 1. Evaluate and double the rational value, then reduce it to a fraction with denominator *q*. The reference interval for π/e is independent of the Padé equations. It is twice the product of the interval between alternating exponential sums through 121 and 120 with the Wallis sum through 512 plus a positive tail at most 2⁻⁵¹². The same reference certifies the signed errors for the doubled Taylor sums of degree 2*m*. Each reported Padé *q* times absolute error is > 1 and exceeds the paired Taylor quantity. For example, the undeformed degree-12 Padé error is about 1.47·10⁻¹⁶ with *q* times absolute error about 3.54·10¹⁶⁷. The finite results give neither a Padé convergence theorem nor a denominator bound for general *m*. The infinite-branch obstruction above applies to the displayed generating series. Other representations with finitely many branches and the same endpoint remain undecided.

## Verification and Wave 3

[Candidates.lean](Candidates.lean) gives exact candidate types `centeredCoeff_fall` and `triangularCoeff_fall` over ℚ. The second statement uses polynomial Taylor coefficients at 2 and a guard *K* ≤ *n*. The statements are supplied as propositions for Wave 3, with proofs to be formalized. The finite checker [check.py](check.py) embeds its inputs, uses exact `Fraction` arithmetic and applies decimal floor or ceiling only to display interval bounds. [Expected output](expected_output.txt) records the sparse controls, finite identities, valuation checks, and reduced errors. The [replay receipt](Replay.md) records the Hail commands and digests.
