# What does a formula for π/e determine?

**Phase 80 E · Paper proof.** For every rational pair *t*, *s*, put

~~~math
a_n=\frac{n!}{(2n+1)!!},\qquad F(z)=\sum_{n\ge0}a_nz^n,
~~~

~~~math
B_t(z)=e^{-z}+t(z-1)(1-e^{-z}),
~~~

~~~math
B(z)=B_t(z)+s(z-1)(z-2),
~~~

~~~math
c_n=[z^n]B(z)F(z),\qquad S_n=\sum_{j=0}^n c_j .
~~~

Here the odd double factorial runs from 1 through 2*n*+1. The coefficients are rational. The three observables satisfy

~~~math
2\lim S_n=\pi/e,
~~~

~~~math
\lim c_n/a_n=B(2)=t+(1-t)e^{-2},
~~~

~~~math
\lim n(c_n/a_n-B(2))=B'(2).
~~~

Here *B*′(2) = *t*+*s*−exp(−2).

At *s* = 0 the two choices *t* = 0 and 1 change the leading ratio from exp(−2) to 1, even with the same constant term 1. At fixed *t*, changing *s* by 1 preserves both evaluations and adds exactly 1 to the limit of the correction (at finite *n* ≥ 2 the increment is (*n*+2)/(*n*−1)). Even the reduced denominators of both *cₙ* and *Sₙ* exceed any fixed exponential outside a sparse exceptional set made precise in E4.

These statements use no independence hypothesis on π and *e*. The [Phase 65 evidence boundary](../../phase65/w1-add-schanuel-joint-opus.md#1-the-two-external-hypotheses) matters here. No inference about the live status of an external formalization, irrationality of the endpoint, normality or benchmark status is needed. The [dispatch](../../../docs/phase80-dispatch.md) and [analytic controls](../../../docs/representation-geometry.md#analytic-representations) already pose the deformation and leading ratio.

## E1 · Wallis integral and exact recurrence

**Paper proof.** For *Iₙ* = ∫₀¹ (1−*u*²)ⁿ d*u*, integration by parts gives *Iₙ* = 2*n*(*Iₙ₋₁*−*Iₙ*) for *n* ≥ 1. Since *I₀* = 1 this gives *Iₙ* = 2ⁿ*aₙ*. The ratio *aₙ*/*aₙ₋₁* = *n*/(2*n*+1) gives radius 2. On every closed disc of radius *r* < 2 the integrated series is dominated by the geometric series of ratio *r*/2. At 1 the summands are also nonnegative, so Tonelli gives

~~~math
F(1)=\int_0^1\frac{2\,du}{1+u^2}=2\arctan(1)=\pi/2.
~~~

In general the integral has denominator 2−*z*+*zu*² in place of 1+*u*². For 0 < *z* < 2 the elementary antiderivative gives

~~~math
F(z)=\frac{2\arcsin\sqrt{z/2}}{\sqrt{z(2-z)}}.
~~~

Indeed the arctangent of √(*z*/(2−*z*)) equals the arcsine of √(*z*/2) there.

Use the continuation from this interval, with removable value 1 at 0. The integral is holomorphic off the slit [2,∞) by compact domination there. With *bₖ* = [*zᵏ*]*B*, the double series at 1 has absolute sum *F*(1) Σ |*bₖ*| < ∞ since *B* is entire. Regrouping diagonally yields Σ *cₙ* = *B*(1)*F*(1) = π/(2*e*). Doubling is essential.

Write *B* = (1+*t*−*tz*)exp(−*z*) + *P*, where the ascending coefficients of *P* are (2*s*−*t*, *t*−3*s*, *s*). Extend coefficient sequences by zero at negative indices and *Pₖ* by zero past 2. With *uₖ* = (−1)ᵏ/*k*! and *hₙ* = [*zⁿ*]exp(−*z*)*F*,

~~~math
b_k=(1+t)u_k-tu_{k-1}+P_k,
~~~

~~~math
c_n=\sum_{k=0}^n b_k a_{n-k}
~~~

~~~math
c_n=(1+t)h_n-th_{n-1}+\sum_{j=0}^2 P_j a_{n-j}.
~~~

The coefficient recurrence for *a* gives *z*(2−*z*)*F*′+(1−*z*)*F* = 1. Substituting *F* = exp(*z*)*h* yields, for *n* ≥ 0,

~~~math
(2n+1)h_n=(n-2)h_{n-1}+h_{n-2}+u_n.
~~~

This finite linear system computes *c* with *a₀* = *u₀* = 1 and *nuₙ* = −*uₙ₋₁* for *n* ≥ 1. It also implies a scalar polynomial recurrence (valid for *n* beyond the poles of the ℚ(*n*) companion matrix) by linear dependence of sufficiently many shifted outputs over ℚ(*n*) in the finite state space.

## E2–E3 · Transfer at the boundary

**Paper proof.** For an arbitrary complex multiplier put *wₖ* = 2ᵏ*bₖ*. The leading limit holds if Σ |*wₖ*|√(*k*+1) < ∞. The derivative limit holds if Σ |*wₖ*|(*k*+1)³ᐟ² < ∞. At a boundary point the derivative means the convergent differentiated series, also the derivative from inside the closed disc by uniform convergence. Radius greater than 2 suffices for both.

For 0 ≤ *k* ≤ *n* let *Rₙₖ* = *aₙ₋ₖ*/(2ᵏ*aₙ*), and set it to 0 for *k* > *n*. Then

~~~math
1\le R_{nk}=\prod_{m=n-k+1}^n(1+1/(2m))\le R_{kk}.
~~~

The last inequality follows by shifting each decreasing factor left. In particular 2ᵏ*Rₙₖ* ≤ 3ᵏ. For *k* ≥ 3 the full exponential coefficient is (1+*t*+*tk*)(−1)ᵏ/*k*!, so even the shifted term is summable against 3ᵏ times any fixed polynomial in *k*. For the sharper bound use log(1+*x*) ≤ *x* and harmonic sum comparison to obtain

~~~math
R_{nk}\le \sqrt{e(n+1)/(n-k+1)}\le\sqrt{e(k+1)}.
~~~

Indeed for *k* ≥ 1 the first harmonic term costs at most 1 and the rest at most log(*n*/(*n*−*k*+1)). The empty product is 1. Conversely (1+1/(2*m*))² ≥ 1+1/*m* gives *Rₖₖ* ≥ √(*k*+1). More precisely *Rₖₖ* = (2*k*+1) binom(2*k*,*k*)/4ᵏ ∼ 2√(*k*/π) by Stirling. Thus the moving endpoint costs order √*k*. For fixed *k*, *Rₙₖ* → 1. Dominated convergence on Σ *wₖRₙₖ* gives *B*(2).

For the monomial *zᵏ* the fixed finite product expands as

~~~math
2^kR_{nk}=2^k\left(1+\frac{k}{2n}+O_k(n^{-2})\right).
~~~

At *k* = 1 the correction is exactly 1, and in general the limit is *k*2ᵏ⁻¹. For *k* ≤ *n*/2, log *Rₙₖ* ≤ *k*/*n*, so *n*(*Rₙₖ*−1) ≤ exp(1/2)*k*. For *n*/2 < *k* ≤ *n* bound this by 2*k*√(*e*(*k*+1)). For *k* > *n* the absolute scaled difference is *n* < *k*. This includes the entire omitted tail. Dominated convergence gives Σ *kwₖ*/2 = *B*′(2). Differentiation of the displayed family gives the stated constants.

### How sharp are the weights?

**Paper proof.** The powers 1/2 and 3/2 are optimal among universal sufficient hypotheses of the form Σ |*wₖ*|(*k*+1)ᵅ < ∞. For the first take *wₖ* = *k*⁻¹ᐟ² on positive powers of 2 and zero elsewhere. At *n* in the support the diagonal alone contributes at least 1, earlier terms contribute at least their unweighted sum, and the missing tail tends to zero; hence liminf of *cₙ*/*aₙ* along the support is at least *B*(2)+1 and the leading limit fails. For the second use *k*⁻³ᐟ² on the same support. The derivative series converges. The scaled diagonal contributes at least 1−*o*(1), the omitted scaled tail is O(*n*⁻¹ᐟ²), and all earlier scaled differences are nonnegative. Keeping any fixed initial segment and then enlarging it gives liminf along the support at least *B*′(2)+1.

Neither weight is necessary for individual series. For *wₖ* = (*k*+1)⁻ᵖ use *p* = 3/2 for the first and 5/2 for the second. The indicated weighted sums diverge. On *k* ≤ *n*/2 use the small-index bounds above. On *n*/2 < *k* ≤ *n*, summing the sharper square-root estimate gives O(*n*¹⁻ᵖ) before scaling, as does the omitted tail. These errors vanish even after the required scaling in each example.

### Which restrictions give invariance?

**Paper proof.** Among representations *BF* with this fixed *F* and multipliers *B* satisfying Σ |*wₖ*|(*k*+1)³ᐟ² < ∞, the two limits agree exactly when the corresponding multiplier data at 2 agree. Vanishing to order two of the difference there fixes both. A common endpoint, rational coefficients and even membership of all multipliers in the strict E-class below leave them free to vary. The multipliers in the question solve the same homogeneous equation with operator D³(D+1)², where D denotes differentiation. For a fixed equation at an ordinary point, prescribing a full set of initial derivatives does fix the germ. Fixing the hypergeometric ratio and *a₀* above likewise fixes *F*. A normalized Padé problem fixes a rational approximant when it has a unique solution for the specified input series and degrees. The endpoint alone does not supply that input.

Even prescribing the **minimal order** of the product fails. Take *B* = exp(−*z*)*Q* with *Q* = 1+*q*(*z*−1) or 1+*q*(*z*−1)(*z*−2), *q* rational. These retain the endpoint, respectively varying the ratio or varying only the correction among the two limits. Differentiating the inhomogeneous equation gives order two for *F*. An order-one homogeneous equation would make *F*′/*F* rational and hence *F* rational by that same inhomogeneous equation, impossible by its square-root singularity. Multiplication by a nonzero function with rational logarithmic derivative preserves minimal order by conjugating the operator in both directions. Thus these products all have minimal order two.

## E4 · Reduced denominators and error

**Paper proof.** Let *Lₘ* = lcm(1,…,*m*) and let *d* clear *t*, *s*. For any prime *p*, in the factorial expression *aⱼ* = 2ʲ(*j*!)²/(2*j*+1)!, each prime-power floor difference

~~~math
\lfloor(2j+1)/p^i\rfloor-2\lfloor j/p^i\rfloor
~~~

is 0 or 1. Thus den(*aⱼ*) divides *L₂ⱼ₊₁*. This lcm grows at most exponentially. Indeed *L₂ₘ* / *Lₘ* divides binom(2*m*,*m*) since every prime power in (*m*,2*m*] contributes a floor difference of 1, and iteration up to the next power of two suffices. By convolution both den(*cₙ*) and den(*Sₙ*) divide *d n*! *L₂ₙ₊₁*. This upper bound by itself says nothing against cancellations.

For an explicit uniform tail bound set

~~~math
M=27(1+4|t|)+\sum_{j=0}^2 3^j|P_j|.
~~~

Indeed Σ 3ᵏ|*bₖ*| ≤ (1+4|*t*|)exp(3)+Σ 3ʲ|*Pⱼ*| ≤ *M* by *e* < 3. Hence |*cₙ*| ≤ *M aₙ* and |π/(2*e*)−*Sₙ*| ≤ *M*2⁻ⁿ. More precisely,

~~~math
\frac{\pi/(2e)-S_n}{a_n}\longrightarrow B(2).
~~~

For each fixed *j* ≥ 1 the summand *cₙ₊ⱼ*/*aₙ* tends to *B*(2)2⁻ʲ and is bounded by *M*2⁻ʲ. The limit is nonzero for rational *t*. For completeness, if *e*² were rational, integrate exp(*x*) times *f*(*x*) = *xⁿ*(2−*x*)ⁿ/*n*! from 0 to 2. All derivatives of *f* at 0 and 2 are integers by expansion there. Repeated integration by parts would put each integral in the same fixed denominator lattice, impossible since it is positive and at most 2*e*²/*n*!. This also avoids a transcendence input.

### A lower bound after reduction

**Paper proof.** Fix rational *t*, *s* and any real *A* > 1. In every interval of integers [*X*,2*X*] with *X* ≥ 1, at most a bounded (effectively computable in principle, though non-explicit here) number of indices, depending only on *t*, *s*, *A*, satisfy

~~~math
\min\{\mathrm{den}(c_n),\mathrm{den}(S_n)\}\le A^n.
~~~

We prove the bound by finite polynomial interpolation. For either sequence *yₙ* write its generating function as exp(−*z*)*D* + *U*. The choices are

| Sequence | D | U |
| --- | --- | --- |
| Coefficients | (1+*t*−*tz*)*F* | *PF* |
| Partial sums | *F*/(1−*z*) + *tF* | −(*t*+*s*(*z*−2))*F* |

For each fixed prime *p*, write *v* for its valuation with *v*(0) = +∞. Both coefficient sequences *dⱼ* of *D* and *uⱼ* of *U* have valuation at least −*v*(*d*)−⌊logₚ(2*j*+1)⌋ by the lcm bound. Here *uⱼ* is local notation for this proof. The exponential part *gₙ* = [*zⁿ*]exp(−*z*)*D* is eventually nonzero. In the first row the ratio limit for that part is (1−*t*)exp(−2), and when *t* = 1 the derivative limit is −exp(−2). In the second row *gₙ* tends to π/(2*e*) since *uₙ* tends to zero.

Fix one residue 0 ≤ *r* < *p*. For nonnegative *m* put *n* = *r*+*pm*. Define polynomials

~~~math
H_J(x)=\sum_{j=0}^J(-1)^j d_j\prod_{i=0}^{j-1}(r+px-i).
~~~

For *J* ≥ *n*, the value of this polynomial at *m* equals (−1)ⁿ*n*! *gₙ* by the falling factorial identity. Every coefficient of summand *j* has valuation at least

~~~math
\lfloor j/p\rfloor-v(d)-\lfloor\log_p(2j+1)\rfloor,
~~~

since at least ⌊*j*/*p*⌋ factors are coefficientwise multiples of *p*. This bound tends to infinity.

Choose a fixed *m₀* giving nonzero *gₙ₀* in this residue and put *V* = *v*(*n₀*! *gₙ₀*). Choose *J₀* ≥ *n₀* so every later summand has all valuations > *V*. Among the coefficients of the truncation at *J₀* the minimum valuation *h* is at most *V* by evaluation at *m₀*. Let *l* be the largest exponent attaining *h*. Both *h* and *l* persist for every *J* ≥ *J₀*.

For *l*+1 distinct nonnegative integer arguments *mᵢ* ≤ 2*X*, the divided difference

~~~math
\sum_{i=0}^{l}\frac{H_J(m_i)}{\prod_{k\ne i}(m_i-m_k)}
~~~

has valuation exactly *h*. Indeed it is the degree-*l* coefficient of the remainder modulo the monic product ∏(*x*−*mᵢ*) by Lagrange interpolation. Lower powers contribute zero, the power *l* contributes its coefficient, and higher powers have coefficients of larger valuation and reduce integrally. Each displayed denominator has valuation at most *l* logₚ(2*X*). Consequently at most *l* arguments in that range can give valuations greater than *h*+*l* logₚ(2*X*). This includes *l* = 0.

Take *J* ≥ max(*J₀*,2*X*) and restrict to *X* ≤ *n* ≤ 2*X*. Outside those exceptions *v*(*n*! *gₙ*) is bounded above by O(log(2*X*)). Meanwhile *v*(*n*! *uₙ*) ≥ *n*/(*p*−1)−O(log(2*X*)) by summing the factorial floors. For sufficiently large *X* the two valuations differ, so the lower one persists in the sum. Over all residues we obtain, outside O(1) exceptions,

~~~math
v(\mathrm{den}(y_n))\ge n/(p-1)-O(\log(2X)).
~~~

Finally choose finitely many primes with Σ log *p*/(*p*−1) > log *A*. Such sums are unbounded since the finite products ∏ over *p* ≤ *m* of (1−1/*p*)⁻¹ dominate the harmonic sum through *m* and −log(1−1/*p*) ≤ 1/(*p*−1). Combine the bounds for these primes and both rows, absorbing bounded *X* into the exception count. This proves the assertion.

**Consequence and first gap.** Taking *A* > 2 and using *aₙ* ≥ 2⁻ⁿ/√(*e*(*n*+1)), the reduced denominator of *Sₙ* times the absolute error tends to infinity off a set of O(log *N*) indices through *N*. Doubling the sums loses at most a factor two in the denominator. Thus the direct small nonzero integer argument for irrationality fails along the full sequence. **Open here** is whether an exceptional subsequence makes that product tend to zero. A next test is to locate simultaneous high valuations of the two prime cases *p* = 2 and 3 for the partial sums by refining residue classes in the polynomial argument. The bound gives no distribution law for digit blocks.

## Arithmetic classes and source audit

**Paper proof using the strict definitions.** A G-function is D-finite over the algebraic numbers, with algebraic ordinary coefficients whose conjugate sizes and common denominators through degree *n* grow at most exponentially. For an E-function use the same arithmetic bounds on *n*! times the coefficient. Here *F* is G by E1 and the lcm estimate, and fails to be E because its radius is 2. Each *B* is E by its equation and the explicit factorial formula. In particular the shifted exponential has only linear growth after factorial normalization. The products are D-finite (the derivative spans of the two factors are finite-dimensional over ℚ(*z*) and Leibniz gives a finite spanning family of products). Each has radius 2, since *B*(2) ≠ 0, and fails the G denominator test by the lower bound even on individual coefficients. Thus none is E or G.

**External input · checked 2026-12-20.** The following checks concern scope and priority. No external arithmetic theorem enters the preceding proofs.

* S. Fischler and T. Rivoal, [Arithmetic theory of E-operators](https://jep.centre-mersenne.org/item/10.5802/jep.28.pdf), J. Éc. polytech. Math. 3 (2016), 31–65, [arXiv:1406.5995v1](https://arxiv.org/abs/1406.5995v1). Checked the journal PDF against the preprint. Definition 1 gives the strict conventions above. Theorem 1 (p. 32, deduced by Fischler–Rivoal in §3.1 from Beukers' refinement of the Siegel–Shidlovskii theorem) gives the alternative transcendental or in *K*(α) for the value of an E-function with coefficients in a number field *K* at algebraic α. It applies to *B* at 1 and 2, including the rational value 1 for *t* = 1 at 2. It supplies no such alternative for *BF*. Proposition 1 (preprint Theorem 2) concerns a local E-operator solution at zero with algebraic coefficients in expansion (1.1), continued to a nonzero algebraic α in a basis with algebraic Taylor coefficients. Its connection constants lie in the E-value ring enlarged by log α, in the E-value ring itself for E-functions. Theorem 2(i–ii) (preprint Theorem 3) places Stokes constants and the coefficients at infinity of an E-function in non-anti-Stokes directions in the G-value module generated by Gamma derivatives at rational arguments as in Definition 3. A finite branch point at 2 excludes the E-operator setting, whose only possible singularities are zero and infinity.
* Definition 4 and Theorem 3, pp. 36–37 (preprint Definition 4 and Theorem 4), concern limits *Pₙ*/*Qₙ* of algebraic sequences each with generating series of the form *A*(*z*)*E*(*C*(*z*)), with *E* an E-function, *A*, *C* algebraic power series over the algebraic numbers and *C*(0) = 0. The lower inclusion (1.6) includes the fraction field of G-values and quotients of elements of the union of E-values and Gamma values at rational nonpoles. The upper inclusion (1.7) permits in particular products of a rational-argument Gamma value, an exponential of an algebraic number and a quotient of G-values. Membership in that upper set, as for π/(2*e*) using Γ(1), is insufficient for existence. The specific pairs (*cₙ*, *aₙ*) and (*Sₙ*, 1) fail the generating-series requirement, as proved below.
* S. Fischler and T. Rivoal, [Relations between values of arithmetic Gevrey series, and applications to values of the Gamma function](https://doi.org/10.1016/j.jnt.2024.02.016), J. Number Theory 261 (2024), 36–54. Checked [published Theorem 1](https://www.sciencedirect.com/science/article/abs/pii/S0022314X2400057X) and [arXiv:2301.13518v1](https://arxiv.org/pdf/2301.13518), pp. 1–2, 5–7, against the [author manuscript](https://rivoal.perso.math.cnrs.fr/articles/ssmixte.pdf). Let 𝓖 and 𝓔 denote values at algebraic points of analytically continued G-functions and E-functions respectively. Let 𝓓 consist of the sectorial 1-sums at 1 of order +1 arithmetic Gevrey series (Э-functions, obtained by multiplying G-coefficients by factorials), in direction zero or just above if exceptional. Theorem 1 places 𝓖 in the polynomial ring generated over the algebraic numbers by 𝓔 and 𝓓 and identifies 𝓖 with finite directional limits at infinity of E-functions. Here π/2 belongs to 𝓖 by an ordinary interior evaluation, and exp(−1) belongs to 𝓔. Hence π/(2*e*) belongs to that generated ring. This conclusion concerns values only.
* In the latter preprint §2 Definition 1, a mixed function is a formal Laurent sum of an E-function in *z* and an Э-function in 1/*z*. The nonnegative part of *BF* already fails the definition. **Conditional.** Theorem 4 there assumes Conjecture 3 (division by *z*−1 within that class at a sectorial zero at 1 with admissible direction of absolute angle < π/2). For a vector of mixed functions satisfying a first-order system over the algebraic rational functions, at a nonzero algebraic point ξ away from matrix poles, in a common non-anti-Stokes direction within π/2 of arg ξ, it lifts algebraic linear relations of the summed values to polynomial relations linear in the functions with the prescribed specialization. Neither this premise nor a suitable mixed vector is supplied here. Full journal §2 numbering and wording remain unverified beyond the public preview. No assertion about the present resolution of that conjecture is used.

### Why the displayed pairs fail Definition 4

**Paper proof.** An algebraic prefactor and algebraic argument of an entire function allow only finitely many branches at a generic base point, by continuation away from their finite exceptional sets. Write *H* = 1/√(*z*(2−*z*)) on (0,2). A loop around 0 fixes *F* and negates *H*. A loop around 2 sends *F* to *F*−2π*H* and negates *H*, since *F*−π*H* is analytic at 2 by the complementary arcsine identity. Use paths from the interval, detouring around any other exceptional points. Composing the loops translates *F* by 2π*H* and fixes *H*. Iteration yields infinitely many branches, still distinct after multiplication by *B* or *B*/(1−*z*) at an ordinary base point avoiding zeros and poles. Since shifting the sequences (*Pₙ*, *Qₙ*) by an index *k* alters the generating series only by a polynomial and a power of *z*, Fischler–Rivoal's shifted-index variant of Definition 4 (p. 36) is excluded by the same infinite-monodromy argument. This rules out precisely these series. It leaves other approximating pairs for the same limits undecided.

### Priority and scope

**External input.** The analytic-radius cases are formal corollaries of classical singularity analysis. See P. Flajolet, [Singular Combinatorics](https://arxiv.org/pdf/math/0304465), v1, Theorems 1–2, p. 3. In *x* = *z*/2 the slit integral gives the required indented disc. With *w* = 1−*x*, the singular part of *F*(2*x*) is (π/2)*w*⁻¹ᐟ²(1−*w*)⁻¹ᐟ². Subtract the constant and linear Taylor terms of the regular part when transferring through order *w*¹ᐟ². For (*B*(2*x*)−*B*(2))*F*(2*x*) the first singular term is −π*B*′(2)*w*¹ᐟ² and the residual is O(*w*³ᐟ²) after that subtraction. The basic coefficient constants 1/Γ(1/2) and 1/Γ(−1/2) give exactly the ratio correction above. This comparison requires analytic continuation absent from the general boundary hypotheses.

The search covered the two Fischler–Rivoal papers, author versions, web and arXiv searches on π/e double-factorial convolution, analytic multipliers and singularity transfer, factorial valuations and divided differences. It establishes prior machinery and the repository's own earlier question. No priority claim is made for the weights, deformation or denominator refinement. Cross-model review is not independent human peer review.

## Finite certificate and replay

**Finite certificate.** [check.py](check.py) embeds every input. For the six integer pairs in {0,1} × {0,1,−1} plus the non-integer rational control (*t*, *s*) = (1/3, −5/7) (exercising the common denominator factor *d* = 21 in den | *d n*! *L₂ₙ₊₁*), every degree 0 through 256 is checked by exact rational convolution and the independent recurrence for *h*, with the binomial formula for *a* as a cross-check. Both reduced denominators are checked against the common multiple. For an independent enclosure of the target the alternating sums through 121 and 120 bracket exp(−1). Multiply this interval by the Wallis sum through 512 with tail in [0,2⁻⁵¹²]. Squaring those exponential bounds encloses exp(−2). Every partial-sum interval contains the reference enclosure.

At 16, 64 and 256 the [output](expected_output.txt) gives exact reduced denominators and outward decimal intervals for the ratios, corrections, positive tails and scaled residuals. Both absolute deviations decrease at those three samples and at 256 are below 1/100 and 1/20 respectively. The doubled derivative is excluded there (and *B*′(2)/2 is also excluded implicitly since |*B*′(2)|/2 > 1/20 across all seven cases). Each sampled reduced partial-sum denominator times its error exceeds 1. Inequality endpoints use ROUND_FLOOR and ROUND_CEILING at ten significant digits. Decimal places for π/e count equal scaled floors at **both** endpoints of 2(*Sₙ* ± *M*2⁻ⁿ), with boundary-crossing controls. At 256 this certifies 74 places for *t* = 0, 73 for *t* = 1, and 73 for (1/3, −5/7). These are finite measurements.

The [Hail record](replay.json) includes the exact remote command and hashes. From this directory in a shell supporting binary pipes, stream only the two inputs over SSH.

~~~sh
tar -cf - check.py expected_output.txt | ssh -o BatchMode=yes hail '
set -eu
work=$(mktemp -d /tmp/phase80-E.XXXXXXXX)
trap "rm -f -- $work/check.py $work/expected_output.txt $work/plain $work/opt && rmdir $work" EXIT
cd "$work"
tar -xf - check.py expected_output.txt
python3 -I -B check.py > plain
python3 -I -B -O check.py > opt
cmp expected_output.txt plain
cmp expected_output.txt opt
cmp plain opt
sha256sum check.py expected_output.txt plain opt'
~~~

Both modes passed on Hail with Python 3.14.4 and byte-identical LF output. Wave 3 candidates are the finite falling ratio product, its fixed-shift first correction, and summable domination with the omitted-tail case explicit. The divided-difference valuation bound is separable as a polynomial lemma.
