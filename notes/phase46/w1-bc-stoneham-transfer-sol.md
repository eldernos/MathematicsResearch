# Phase 46 · Stoneham window transfer and cross-radix orbits

Let α₂,₃ be the Stoneham number with kth summand $1/(3^k2^{3^k})$, for $k\ge1$. For any base-20 word *u* and base-40 word *v*, the same starting shifts in α₂,₃ realize the two words with joint lower frequency at least

$$
\frac{3\log_{40}2-1/2}{20^{|u|}40^{|v|}}>0.
$$

This is a joint law on a set of simultaneous shifts with positive lower density. The proof completes a two-generator sum over 3-power moduli and then restricts it to the common cleared windows. For the individual orbits in bases 20, 40 and 6 (the last for α₃,₅), an exact transient residue law accounts for the entire pre-clearing gap at every sufficiently large level. It gives a necessary and sufficient gap test for simple normality and upper bounds for nonconstant words. The ternary results give superlogarithmic growth of both pair-defect counts, using the Subspace Theorem separation of actual shifts.

The arguments below are **Paper proof**. Statements that require a new distribution estimate for a named input are **Conditional**. The companion replay is **Finite certificate**. Cross-provider AI review is not independent human peer review. [GF-364 and GF-365](../phase45/w3-escalation-named-targets-sol.md) · [Phase 45 named problems](../phase45/w1-o1-open-problems-sol.md) · [Exact verifier](../../scripts/phase46_bc_stoneham_transfer_sol.py)

Write $T_B(z)=\{Bz\}$ and $x_n=\{B^nx\}$, and use terminating digits at radix rationals. A length-*L* word of integer value *j* is the cylinder [*j*/Bᴸ, (*j*+1)/Bᴸ). Counts through *N* use starts 0 ≤ *n* < *N* and can read digits after *N*. The symbols *f*⁻ and *f*⁺ denote lower and upper word frequencies. The discrepancy *D*ₙ is the supremum of absolute deviations of relative counts from length over half-open subintervals of [0,1), and *D*⁻ and *D*⁺ are its limit inferior and superior. A circle arc crossing zero can be tested by its complement with the same absolute deviation.

## 1. Transfer on clipped windows (B1)

**Theorem 1 (Paper proof).** Fix a word *w* of length *L* and pairwise disjoint integer digit intervals [*aᵢ*, *zᵢ*) in the nonnegative shifts, with the digit at index *n* read from the orbit at shift *n*. On each interval take a model digit string. The set of usable starts in prefix *N* from interval *i* is

$$
S_i(N)=[a_i,\min(N,z_i-L+1))\cap\mathbb Z .
$$

An interval with right endpoint at or below its left endpoint is empty. Let *Cᵢ* = |*Sᵢ*|, *C* = Σ*Cᵢ*, and *Hᵢ* be the model count of *w* on *Sᵢ*. Let *gᵢ* count starts where a model miss becomes an actual hit, and *lᵢ* count starts where a model hit becomes an actual miss. Then the exact actual count is

$$
A_w(N)=\sum_i(H_i+g_i-l_i)+U_w(N),\qquad 0\le U_w(N)\le N-C .
$$

Here *U*₍w₎ is the actual count on the complement of the usable starts. Equivalently, if *Vᵢ* is the set of indices where the model and actual digits differ, every potentially erroneous interior start belongs to the exact union

$$
S_i(N)\cap\bigcup_{t\in V_i}[t-L+1,t].
$$

The unknown complement consists of uncovered shifts and starts in the selected digit intervals whose words leave their interval. Their two cardinalities are respectively *N* − Σ|[*aᵢ*,*zᵢ*) ∩ [0,*N*)| and Σ|[max(*aᵢ*, *zᵢ*−*L*+1), *zᵢ*) ∩ [0,*N*)|. In particular each interval loses at most *L*−1 starts, with the clipping and short-interval losses given exactly by this expression. For adjacent intervals the boundary-crossing words can be evaluated directly from the suffix and prefix of the stitched models. If all their letters are certified, their exact counts can be added to the certified interior counts. A word that spans several joins is counted once at its starting shift.

Suppose on each clipped window *Hᵢ* ≥ *pᵢCᵢ*−*eᵢ* and *lᵢ* ≤ *mᵢ*, with 0 ≤ *pᵢ* ≤ 1. Then *A*₍w₎(*N*) ≥ Σ max(0, *pᵢCᵢ*−*eᵢ*−*mᵢ*). In particular:

- Unbounded growth of this lower bound gives infinitely many occurrences, even on windows of density zero. Infinitely many disjoint windows with one certified hit suffice. A bound by a function *G*(*N*) tending to infinity gives at least *G*(*N*) hits through *N*.
- The limit superior and limit inferior of this bound divided by *N* bound *f*⁺ and *f*⁻ below, respectively. If *pᵢ* ≥ *p* and the summed loss is *o*(*N*), the two conclusions are *f*⁺ ≥ *p* limsup *C*/*N* and *f*⁻ ≥ *p* liminf *C*/*N*. For uniform models and coverage liminf ρ the lower bound is ρ/Bᴸ. If *C* = *o*(*N*), the relevant loss scale for guaranteed growing counts is *C*. For instance a fixed *p* > 0, *C* → ∞ and loss *o*(*C*) give (*p*−*o*(1))*C*.
- If also |*Hᵢ*−*pᵢCᵢ*| ≤ *eᵢ* and *gᵢ* ≤ *mᵢ*, there is the upper bound Σ min(*Cᵢ*, *pᵢCᵢ*+*eᵢ*+*mᵢ*) + *N*−*C*. The formulas apply to arbitrary sets of disjoint certified starts when the models specify words directly. For overlapping models of the same word one can assign each start to one model, or take the union of certified hit sets. A frequency bound on the original model window needs a corresponding estimate on any clipped or reassigned subset used in the proof. For different words the windows, assignments and lower bounds can be chosen independently. One can use a different approximation for each digit and use Σ*f*ₙ(*j*) = 1 for their joint constraint at a given *N*.

Proof. Partition starts by membership in *Sᵢ* or its complement and subtract the model indicator from the actual indicator. A changed word contains a changed digit, which proves the union formula. Counting selected digits and subtracting interiors gives the boundary formula. Everything else follows by summation or division by *N*. The finite bounds with only the given budgets are sharp as indicator inequalities. A budget alone need not be attainable simultaneously by overlapping words of a single actual sequence.

**Lemma 2 (Paper proof).** A circle error ≤ δ between actual and model phases bounds the mismatch count for an interval by the model visits to the closed δ-neighborhoods of its endpoints, total length at most 4δ. If the model interval-count error is at most *E* on a set of *M* starts, the actual count error is at most 4δ*M*+5*E*. Indeed those neighborhoods split into at most four real intervals, and half-open approximations from outside with arbitrarily small excess handle equality. For a single-cylinder lower bound, count model visits to the cylinder eroded by δ on both ends. A hit estimate there needs neither two-sided discrepancy nor an error bound for other cylinders. For a signed rational error, one can instead test the exact floor interval. In particular, if the model phase after the last shift for a word has reduced denominator *q* > 1, scaled error < 1/*q* preserves its floor, with either sign.

## 2. Completion with variable moduli (B2)

**Theorem 3 (Paper proof).** Let *Q* ≥ 2, let *G*, *r* be units modulo *Q*, and let *H* = ⟨*G*⟩, *P* = |*H*|. For any interval *I* and *M* consecutive times from any start, write μᵣₕ(*I*) for the full-cycle proportion in *I*. There is an absolute constant *K* such that

$$
|\# I-M\mu_{rH}(I)|\le
K\sqrt Q(1+\log Q)^2 S(Q),\qquad
S(Q)=\sum_{d\mid Q}d^{-1/2}.
$$

If *H* contains the kernel of unit reduction modulo *D* | *Q* with the same prime support as *Q*, then |μᵣₕ(*I*)−|*I*|| ≤ *D*/*Q*. Without this kernel information one has the alternative bound

$$
|\mu_{rH}(I)-|I||\le
Q^{-1}+ K\sqrt Q(1+\log Q)S(Q)/P .
$$

Thus a subgroup of index *J* = φ(*Q*)/*P* is usable with the second bound whenever its right side tends to zero. Both estimates hold for observations at times *a*+*jℓ*, ℓ ≥ 1, by using *G* = Bℓ and replacing *r* with *r*Bᵃ. Here Bℓ denotes B to the power ℓ. The order for the progression is the original order divided by its gcd with ℓ.

Proof. Put *e*(*x*) = exp(2πi*x*) and let χ range over the characters of *H*. For *h* ≠ 0 modulo *Q*, put *g* = gcd(*h*,*Q*) and consider

$$
F_\chi(h)=\sum_{v\in H}\chi(v)e(hrv/Q).
$$

Additive orthogonality gives Σₕ |*F*χ(*h*)|² = *QP*. The magnitude is constant on *hH*, which has at least *P*φ(*Q*/*g*)/φ(*Q*) points by surjectivity of unit reduction. Since φ(*Q*)/φ(*Q*/*g*) ≤ *g*, the magnitude is at most √(*Qg*). The discrete Fourier coefficients of the interval grid indicator, normalized by *Q*, are bounded at nonzero *h* by *K*/min(*h*,*Q*−*h*) by the geometric sum. Summing √gcd(*h*,*Q*)/*h* over 1 ≤ *h* ≤ *Q*/2 gives at most (1+log *Q*)*S*(*Q*), by grouping divisors of *Q* that divide *h* and using √gcd(*h*,*Q*) ≤ Σ₍d|gcd₎√*d*. The zero additive frequency contributes zero for nontrivial χ. The time-interval indicator reduced modulo *P*, after removing complete cycles, has normalized Fourier ℓ¹ norm *O*(1+log *P*) by the same geometric estimate. The time character zero contributes exactly the cycle mean, proving the first bound. With χ trivial, the additive zero-mode contribution differs from |*I*| by at most 1/*Q*. This gives the second mean bound. For the kernel mean, its cosets consist of grids of spacing *D*/*Q*. Each has *Q*/*D* points and interval count error at most one. Averaging over the grids gives *D*/*Q*.

**Corollary 4 (Paper proof).** For *Q* = ∏₍p∈S₎ *p*ᵉᵖ with fixed finite support *S* coprime to a fixed B ≥ 2, the estimate is *O*(M/Q + √Q(1+log Q)²), with constants depending on B and *S*, uniformly in the exponents. Choose *t* so Bᵗ ≡ 1 modulo every odd prime in *S* and modulo 4 if 2 ∈ *S*. Put *D* = ∏ₚ *p*ᵐⁱⁿ⁽ᵉᵖ˒ᵛᵖ⁽ᴮᵗ⁻¹⁾⁾. At each prime, the binomial expansion gives *v*ₚ((Bᵗ)ⁱ−1) = *v*ₚ(Bᵗ−1)+*v*ₚ(*i*), with the valuation condition at 2 ensured by the choice of *t*. Thus Bᵗ generates the local kernel and generates their product since the local orders are powers of distinct primes. This also works for B raised to a fixed stride. It includes GF-365 even when the prime-power exponents increase at different rates.

For growing support one has *S*(*Q*) ≤ ∏ₚ₍∣Q₎ (1−*p*⁻¹ᐟ²)⁻¹ = Qᵒ⁽¹⁾. For the last equality as a bound, split at a fixed prime threshold *Y*. Above *Y*, log(1−*p*⁻¹ᐟ²)⁻¹/log *p* is uniformly as small as desired by increasing *Y*. The product below *Y* is fixed. An explicit sufficient condition is *D*/*Q* → 0 and *M*/[√*Q*(1+log *Q*)²*S*(*Q*)] → ∞. Here *D* is computed with the actual common *t* for each modulus. Growing support alone does not ensure *D*/*Q* → 0. The alternative index bound from Theorem 3 is independent of that construction.

**Lemma 5 (Paper proof).** For *Q* = *SE*, (*S*,*E*) = 1, with *S* structured and *E* an exceptional factor, split the time interval by residues modulo *T* = ordₑ(B) (take *T* = 1 at *E* = 1). On each resulting progression the phase has the exact CRT form

$$
\left\{\frac{rB^{a+jT}E^{-1}\bmod S}{S}+
\frac{rB^a S^{-1}\bmod E}{E}\right\}.
$$

The second term is constant on that progression. The first has generator Bᵀ modulo *S*. For a kernel divisor *D* of that generator as above, the total interval error from *M*|*I*| is

$$
O\!\left(MD/S+\min(T,M)\sqrt S(1+\log S)^2 S(S)\right).
$$

In this formula S(S) means the divisor sum of Theorem 3 evaluated on the structured factor. To prove it, translate the target interval by the fixed term (a wrapped interval uses a complement), apply completion on every nonempty progression and add. The same proof permits separate erosion tests or lower local means on the progressions. The criterion is useful when the exceptional factor's order is small enough and the resulting stride still leaves a large kernel.

**Barrier 6 (Paper proof).** A single cylinder *I* realizes at least *m*⌊*M*/*P*⌋ hits if *m* is its complete-cycle count. More generally the minimum *M*-window count in the cyclic list of hits is a sufficient prescribed-window lower bound. For one hit the maximum distance between consecutive hits gives the smallest uniform hitting length. These statements follow by reading the cyclic hit list, without an estimate for other targets. The list for *r*Bᵗ is the time translate of that for *r*. Replacing *r* with −*r* reflects all phases and sends a non-boundary word *w* to its digitwise complement. It only yields a pairing inside the same orbit when −1 is a power of the generator modulo *Q*. A complete-cycle grid and its symmetries alone give no lower bound on shorter partial windows. If the ordering is unspecified and the complement contains at least *M* residues, the first *M* visits can all be misses. The square-root completion bound also becomes vacuous at *M* = *O*(log *Q*) as *Q* → ∞. This is a barrier for that bound and for unordered orbit data. Ordered estimates for a prescribed start can be stronger.

## 3. Classical sections and addition (B3–B4)

**Lemma 7 (Paper proof).** For a reduced approximation *A*/*d* with error ε > 0, put $H=\log_B(1/\epsilon)$. Let *a* be the first shift at which every radix-supported factor of *d* divides Bᵃ, and put *q* = *d*/gcd(*d*,Bᵃ). The post-clearing observational span, before a safety margin, is (*H*−*a*)₊. For *q* > 1 and fixed *L*, the exact grid guard in Lemma 2 works if $a\le n$ and $n+L<H-\log_B q$. With a usable model discrepancy estimate one may instead keep *n*+*L* < *H*−*g*, for *g* → ∞, paying the boundary loss from Lemma 2.

An upper bound on *q* is enough for the exact grid guard. A growing lower bound is what makes a completion estimate too large for the window. The comparison is with the reduced off-radix modulus. For example, if *H* = *O*(log *q*) the square-root term supplies no asymptotic bound on normalized counts. The reduction to Theorem 1 still works when an ordered estimate or a one-cylinder lower bound is available. If *a* = *o*(*H*) and usable cutoffs have consecutive ratios tending to 1, one can choose models of asymptotically full prefix coverage, provided their loss is *o*(*H*). Bounded ratios suffice for positive lower frequency from a positive endpoint count proportional to its cutoff, by monotonicity. This applies even if the initial windows from different approximations overlap. Choose the last certified endpoint before *N* and count its hits once.

**Proposition 8 (Paper proof, with the cited External input).** The following comparisons refer to specified approximation families. The clearing, precision and coverage tests concern actual shifts. They give the indicated structural conclusions even where the orbit count itself is open.

1. **Legendre sections for ln 2 and quadratic values.** The logarithm sections have binary *H* = 2*n* log₂(3+2√2)+*o*(*n*), log₂*d* ≤ *n* log₂(3+2√2)+*n*/ln 2+*o*(*n*), and *a* = *O*(log *n*) on the low-clearing schedule. The quadratic Legendre sections for the normalized *L*(1,χ₋₃) value in BC-24 have the corresponding two slopes from the even Legendre construction with *R* = 2+√3, namely 4 log₂*R* and 2 log₂*R*+2/ln 2 per unit *n*. They also have a low-clearing schedule. On the protected prime-index schedules there is an exact unit residue at the protected prime. This preserves the local growing word window and the complement exclusion from Phase 44. For the two principal sections the cited finite irrationality exponent gives log *d* ≫ *n*, and low clearing gives log *q* ≫ *n*. Indeed reduced denominators tend to infinity, and ε ≥ *d*⁻ν eventually for any ν above the exponent. Thus the covered horizons here are logarithmic in *q*. The related positive quadratic sections that do not have this denominator grade retain exactly the guard implied by their own slopes and clearing. No fixed-cylinder estimate follows from the protected prime. [Phase 44 Legendre schedules and residues](../phase44/w1-classical-intrinsic-sol.md#d1--protected-primes-and-complementary-legendre-states-q23) · [Quadratic combinations](../phase44/w1-classical-intrinsic-sol.md#d4--quadratic-forms-log-combinations-and-protected-moduli-q26)
   In the even Legendre models for $L(1,\chi_8)$ and $L(1,\chi_{12})$, take $R_2=\sqrt2+1$ and $R_3=\sqrt3+\sqrt2$, respectively. The natural log-precision is $4n\log R_i+O(\log n)$ and the full log-denominator budget is $n(\log(4R_i^2)+2)+o(n)$. The former has odd reduced denominator. For the latter the odd integration lcm leaves binary clearing at most $n\log_2(4R_3^2)+O(\log n)$, giving a positive linear post-clearance span. In ternary the latter has logarithmic clearing on the geometric schedule $n=3^j$. Its raw precision endpoints have bounded ratios there and ratio tending to one on the unrestricted orders. The logarithmic-horizon obstruction for ln 2 and BC-24 uses their denominator lower bounds. For these two other quadratic sections the displayed budgets are only upper bounds on reduced-denominator size. [Quadratic precision and clearing](../phase43/w1-intrinsic-transfer-sol.md#51-even-legendre-sections-for-bc-25-bc-26-arctangent-and-pi)
2. **Diagonal Padé sections for *e*.** The numerator and denominator are odd and coprime at *t* = 1. The binary precision is *H* = 2*n* log₂*n*+*O*(*n*), *a* = 0, and log₂*q* = *n* log₂*n*+*O*(*n*). Exact signed-grid windows grow and their guarded endpoints have ratio tending to 1. The recurrence protects a fixed prime along a progression, and the complete odd denominator still grows as stated. The same comparison holds for the reciprocal Padé sections aimed at 1/*e*. [Padé determinant, integral, and residues](../phase44/w1-classical-intrinsic-sol.md#exponential-padé-and-apéry)
3. **BBP sections for π.** In base 16 the precision of the first *n* rows is *n*+*O*(log *n*). The parenthesis in row *j* is Θ((1+*j*)⁻²) because it is the sum of two copies of 1/(8*j*+1)−1/(8*j*+4) and the corresponding differences for offsets 5 and 6. It is 2-integral and odd for even *j*. Indeed the terms with offsets 4 and 6 combine to −(3*j*+2)/[(2*j*+1)(4*j*+3)], leaving one other odd term. For odd *n* the last row has a unique largest denominator 2-valuation, so *a* = *n*−1 exactly and only *O*(log *n*) time survives clearance. The denominators divide 16ⁿ lcm(1,…,8*n*) up to an absolute factor. For primes 4*n* < *p* < 8*n* with *p* ≡ 1 mod 4, precisely one denominator across the first *n* rows is divisible by *p*. Its row coefficient is a unit and all other terms are *p*-integral. Hence every such prime survives reduction. The prime number theorem in the two classes modulo 4 gives log *q* = Θ(*n*). This precludes completion throughout these horizons even when evaluated before clearance. [Original BBP formula](https://escholarship.org/content/qt0672c6zx/qt0672c6zx.pdf)
4. **Machin sections for π.** Take the first *n* terms of both arctangent series in 16 arctan(1/5)−4 arctan(1/239). These sums have odd denominator, with log *d* = *O*(*n*) by the odd lcm and the two prime powers. The alternating-series error has natural log-precision 2*n* ln 5+*O*(log *n*), since the slow leg's first neglected term dominates and its next term is smaller by a factor < 1/25. For every prime *n* < *p* < 2*n* excluding the prime divisors of 5·239·3804, only the term with index 2*j*+1 = *p* contributes a pole. After multiplication by *p*, its nonzero residue is ±(16/5−4/239) by Fermat's theorem. The prime number theorem gives log *q* = Θ(*n*) in binary or any fixed radix, with the same statement for the reduced odd denominator in binary. The binary horizon has no clearing loss and still lies in the logarithmic regime. The shared-lcm Legendre/Machin alternative likewise supplies signed local guards and protected primes, without a fixed-cylinder law from those identities. [Legendre arctangent comparison](../phase43/w1-intrinsic-transfer-sol.md#5-other-classical-approximants)
5. **Apéry sections for ζ(3).** Put *R* = 17+12√2. The log-precision in natural units is 2*n* ln *R*+*o*(*n*) and log *d* ≤ (*ln R*+3)*n*+*o*(*n*). Thus in prime-power radices *H*−*a*−logᵦ*q* ≫ *n*. The determinant protects the prime-index pole and gives the local prime-index word exclusion. A finite irrationality exponent also follows from these inherited estimates. For any reduced *u*/*v* choose the first large *n* with 2*v*dₙεₙ < 1 using the exponential upper envelope *dₙεₙ ≤ exp(−κn)* for some κ > 0. One may choose *n* and *n*+1 of size *O*(log *v*), with both satisfying that inequality. Their approximants are distinct by the determinant, so compare with one unequal to *u*/*v* and use rational spacing. This gives |ζ(3)−*u*/*v*| ≥ 1/(2*v*dₙ) for the selected index, a power-law lower bound. In particular log *d* ≫ *n* for the Apéry sections. If clearing uses only *o*(*n*) log-denominator units, the remaining modulus is exponential in *n* and completion is vacuous. The cited prime-index pole and the upper denominator slope do not determine the clearing costs for every observation radix. [Apéry integrality, determinant and precision](../phase43/w1-intrinsic-transfer-sol.md#52-apéry-sequences-exponential-padé-and-cahen)
6. **Reciprocal Fibonacci.** The Arndt-corrected Gosper sections give binary *H* = *n*² log₂φ+*O*(*n*), *a* = *O*(*n*), and log₂*d* ≤ 3*n*² log₂φ+*O*(*n*), with φ = (1+√5)/2. The denominator before reduction is bounded by an lcm of Fibonacci pairs times a product of odd-index Lucas factors. It does not give a small fixed-support residual modulus, or a lower bound of order *n*² on log *q* after reduction. The horizons of consecutive sections have ratio tending to 1, so a guarded orbit estimate would translate to a dense prefix statement. Irrationality gives alternative continued-fraction windows in prime-power radices, with different index coverage. [Corrected accelerated series](https://arxiv.org/abs/1202.6525) · [Denominator and precision proof](../phase43/w1-intrinsic-transfer-sol.md#53-reciprocal-fibonacci-algebraic-irrationals-and-eulers-constant)
7. **Cahen.** The alternating Sylvester-product sections have reduced denominator equal to the product of alternate factors *d*ᵢ+1, where *d*ᵢ₊₁ = *d*ᵢ(*d*ᵢ+1). These factors are pairwise coprime. For any fixed radix *a* = *O*(1) and *H* ∼ 3 logᵦ*q*, with consecutive horizons of ratio tending to 2. Exact local guards survive, including on the odd subsequence whose factor 7 precludes reflection in binary. These windows are again on the logarithmic scale of the residual modulus. The lacunarity would cost a fixed factor in a lower density estimate based on all endpoints (a factor of 2 between successive horizons), provided there were a uniform positive proportion of certified hits. [Cahen recurrence and reduced denominator](../phase44/w1-classical-intrinsic-sol.md#cahen-reciprocal-fibonacci-algebraic-targets-and-eulers-constant)

For a quantitative occurrence example, the argument with rational spacing in item 5 also gives a finite irrationality exponent for *e* from item 2. Use *n* of minimal size with *n* ln *n* ≥ 3 ln *v*, compare with one of the two consecutive Padé sections, and use log *d* = *O*(log *v*) and *d*ε ≤ exp(−*n* ln *n*+*O*(*n*)). A binary constant run of length *s* starting after shift *u* gives a rational of denominator dividing 2ᵘ at distance ≤ 2⁻ᵘ⁻ˢ by extending the run forever. Thus *s* ≤ (*ν*−1)*u*+*O*(1) for any fixed *ν* above the exponent. The endpoints of successive runs grow by at most a fixed ratio after adding a fixed constant. There are therefore Ω(log *N*) binary changes through *N*, and the counts of 01 and 10 each grow at least as fast up to a constant factor, since those changes alternate. On the entire guarded Padé prefix through (*1*−*o*(1))*n* log₂*n*, the two-letter words are exact by Lemma 7. This proves growing certified transition counts for these models. The lower-density conclusion would require control on a linear scale.

**Theorem 9 (Paper proof).** For *x* = *A*+*R*, let *eₙ* be the circle distance from {Bⁿ*R*} to a chosen shift correction *tₙ*. On a window model {Bⁿ*A*} by *yₙ*. Then {Bⁿ*x*} is within *eₙ* plus the phase error for *A* of { *yₙ*+*tₙ* }. Lemma 2 and Theorem 1 transfer uniformity or a nonuniform eroded cylinder count for the corrected models. If *tₙ* is constant on each of a bounded number of classes, a uniform estimate on each class suffices. Examples include a fixed rational added term, provided the original model is uniform on the resulting time progressions. If both truncations are rational one can also combine them first, use the common denominator lcm and reduce, and use the sum of their errors for the horizon. Two marginal interval laws alone give no law of a sum, as *R* = −*A* shows.

Suppose *R* = Σ₍j≥1₎ εⱼB⁻ʲ with bounded integer εⱼ, possibly signed, and the number of nonzero εⱼ through *N* is *o*(*N*). For each fixed *h*, the shifts *n* for which any of εₙ₊₁,…,εₙ₊ₕ is nonzero number *o*(*N*). On the other shifts the integer past drops out and the scaled tail has absolute value ≤ (sup |εⱼ|)B⁻ʰ/(B−1). Taking first *N* → ∞ and then *h* → ∞ shows that every uniform window component for *A* transfers to *x* with the same lower and upper coverages, whenever its discrepancy error through *N* is *o*(*N*). For an interval test, count all phase visits near the endpoints before discarding the bad shifts, using the uniform model error and the displayed tail bound. The result applies to the GF-365 Stoneham components and also to normal *A* with full coverage. For selected density-zero windows, the same proof works if the exceptional support neighborhoods have size *o* of the selected coverage and the component errors are small on that scale. For a nonuniform component with mass at a cylinder endpoint, use erosion or exact floor certification since small phase errors can move that mass across the cut.

## 4. Exact pre-clearing laws (C1)

Use $\alpha=\alpha_{b,c}=\sum_{k\ge1}1/(c^k b^{c^k})$ and a fixed radix B = *b*ᵖ*r*, where (*b*,*r*) = (*c*,B) = (*b*,*c*) = 1. In this section *b*,*c*,*r* are integers ≥ 2 and *p* ≥ 1. Put *m* = *c*ᵏ, *q* = *c*ᵏ, *d*ₖ = *q b*ᵐ, and *P*ₖ = *A*ₖ/*d*ₖ for the partial sum at level *k*. Let $\theta=\log_B b$, and suppose *λ* = 1/*p* < *cθ*. Define the exact endpoints

$$
s_k=\min\{n:B^n\ge d_k\},\qquad a_k=\lceil c^k/p\rceil .
$$

The pre-clearing gap is [*s*ₖ,*a*ₖ), the cleared interval [*a*ₖ,*s*ₖ₊₁). The endpoints eventually have this order since *θ* < *λ* < *cθ*. At level *k*, *s*ₖ = *θc*ᵏ+*k* logᵦ*c*+*O*(1) and *a*ₖ = *λc*ᵏ+*O*(1). These statements follow by taking logarithms or by the defining integer inequalities.

**Theorem 10 (Paper proof).** At any shift *n* ≥ 0 define $e=\max(m-pn,0)$ and $U=A_k r^n b^{\max(pn-m,0)}$. Then

$$
A_{k+1}=1+c b^{(c-1)c^k}A_k,\qquad A_1=1,\qquad
\{B^nP_k\}=\frac{U\bmod(b^e q)}{b^e q}
=\left\{\frac{z}{q}+\frac{t}{b^e}\right\},
$$

where *z* = *U*(*b*ᵉ)⁻¹ mod *q* and *t* = *Uq*⁻¹ mod *b*ᵉ (take *t* = 0 for *e* = 0). The denominator *b*ᵉ*q* is reduced. For any fixed *L*, at all sufficiently large levels every actual length-*L* word starting in the gap equals the word computed from this phase. Its integer value is

$$
\left\lfloor \frac{B^L(U\bmod (b^e q))}{b^e q}\right\rfloor .
$$

Proof. The recurrence comes from putting successive truncations over the next denominator. It gives *A*ₖ ≡ 1 modulo each prime dividing *bc*, so the only cancellation comes from Bⁿ. CRT then gives the formula. The tail is positive and < 2/*d*ₖ₊₁ by the increasing denominator ratios. For *j* = *n*+*L*, the product $B^j b^{\max(m-pj,0)}$ is increasing in *j*, because its ratio before clearance is *r*, after clearance is B, and at the crossing is at least *r*. Hence for *n* < *a*ₖ the ratio of the scaled tail to one grid step is at most

$$
\frac{2q B^{a_k+L}}{d_{k+1}}
=O_{b,c,B,L}\!\left(B^{(\lambda-c\theta)c^k}\right)\longrightarrow0 .
$$

The exact floor guard applies, and taking the result modulo Bᴸ gives the displayed word. In particular the sufficient guard is an integer comparison, so it can be used before the asymptotic cutoff whenever the inequality holds.

For *s*ₖ ≤ *n* < *a*ₖ the two factors of the CRT have simple recurrences. The *q*-component *z* is multiplied by B at each shift, including the step to clearance. Within the pre-clearing interval the radix-supported component satisfies *t*ₙ₊₁ ≡ *r t*ₙ mod *b*ᵉ⁻ᵖ when *e* ≥ *p*, with the modulus dropping by *b*ᵖ. Equivalently, the phase is

$$
\left\{\frac{cR_n}{q}+\frac{B^n}{q b^m}\right\},\qquad
R_n\equiv A_{k-1}\, B^n (b^{c^{k-1}})^{-1}
\pmod {c^{k-1}} .
$$

In this formula the inverse cancels the previous radix-supported denominator in the residual ring. The formula is valid once *n* is beyond the previous clearance *a*ₖ₋₁, which holds throughout the gap for large *k* since *θ* > *λ/c*. The circle addition must account for the wrap. The residue with denominator *q* is periodic and the other summand is the new single layer.

Every two distinct gap phases at the same level have different reduced denominators, since *e* decreases strictly. They cannot be exact complements. A reflected numerator −*U* does give the complement word of *U*, since the phase has residual factor *q* coprime to B and never lies on a word boundary. Therefore averaging the two reflected models gives a digitwise symmetric law, but that second model is not supplied by distinct shifts in this actual gap. Within the cleared orbit exact reflection is equivalent to Bʰ ≡ −1 mod *q*. The digit mass in any gap segment [*u*,*v*) satisfies the exact identity

$$
\sum_{n=u}^{v-1}\lfloor B y_n\rfloor
=(B-1)\sum_{n=u}^{v-1}y_n+y_u-y_v,\qquad y_n=\{B^nP_k\}.
$$

Indeed *y*ₙ₊₁ = B*y*ₙ−⌊B*y*ₙ⌋. By the word guard the left side is the actual digit mass for large *k*. Each word indicator and each mass identity also applies to a gap clipped at any prefix.

For the three specified cases the endpoint and transient data specialize as follows.

- **α₂,₃ in base 20.** *a*ₖ = (3ᵏ+1)/2, *s*ₖ = ⌈3ᵏ log₂₀2 + *k* log₂₀3⌉, *e* = 3ᵏ−2*n* in the gap, and *U* = *A*ₖ5ⁿ. The residual period is 2·3ᵏ⁻¹ and its orbit contains both unit classes mod 3. The cleared reflection lag is 3ᵏ⁻¹. This follows from *v*₃(20²−1) = 1 and 20 ≡ −1 mod 3.
- **α₂,₃ in base 40.** *a*ₖ = 3ᵏ⁻¹, *s*ₖ = ⌈3ᵏ log₄₀2 + *k* log₄₀3⌉, *e* = 3ᵏ−3*n* and *U* = *A*ₖ5ⁿ. The residual period is 3ᵏ⁻¹, all orbit points are in one unit class mod 3, and there is no cleared reflection lag. Use *v*₃(40−1) = 1.
- **α₃,₅ in base 6.** *a*ₖ = 5ᵏ, *s*ₖ = ⌈5ᵏ log₆3 + *k* log₆5⌉, *e* = 5ᵏ−*n* and *U* = *A*ₖ2ⁿ. The residual period is 5ᵏ⁻¹, with a single unit class mod 5 and no cleared reflection lag. Use *v*₅(6−1) = 1.

The strict inequalities defining the windows are 20 < 2⁶, 40 < 2⁹ and 6 < 3⁵. In each gap the radix-supported denominator is exponential in *c*ᵏ at every shift satisfying *n* ≤ *a*ₖ−δ*c*ᵏ for fixed δ > 0. Only *O*(log(*c*ᵏ)) shifts have *b*ᵉ at most any fixed power of *c*ᵏ. The transient CRT recurrence on a macroscopic gap therefore involves a long run of changing moduli, including exponential ones. The periodic residual class and the cleared reflection cases do not quantify its digit mass.

**Corollary 11 (Paper proof).** Let *U*(*N*) be the number of cleared starts below *N*. Set *G*(*N*) to be the count of gap starts, and *G*₍w₎(*N*) to be their exact rational-model word count from Theorem 10. Up to a fixed initial segment the sets partition the starts. Put

$$
\rho=\frac{c\theta-\lambda}{(c-1)\lambda},\qquad
\sigma=\frac{c\theta-\lambda}{(c-1)\theta}.
$$

For fixed *L* every prefix satisfies

$$
A_w(N)=B^{-L}U(N)+G_w(N)
+O_{b,c,B,L}\!\left(\sqrt N(1+\log N)^2\right).
$$

The liminf and limsup of *U*(*N*)/*N* are ρ and σ. More explicitly the lower-coverage deficit 1−ρ is (3/2) log₂₀5, (3/2) log₄₀5, or (5/4) log₆2, respectively. If *G*(*N*) > 0 and νₙ is the empirical measure on the rational gap phases from Theorem 10, one has the discrepancy identity

$$
D_N=\frac{G(N)}{N}D(\nu_N)
+O_{b,c,B}\!\left(N^{-1/2}(1+\log N)^2\right).
$$

Here *D*(ν) is the interval discrepancy of ν. This gives *D*⁻ ≤ 1−σ as well as the GF-365 upper bound *D*⁺ ≤ 1−ρ.

Proof. Apply GF-365 with its power-saving clipped-window estimate. Its right endpoints differ from *s*ₖ₊₁ by *O*(*k*) so restoration costs *O*((1+log *N*)²). The errors are uniform in intervals and every prefix. The weight at *N* = *a*ₖ is obtained by summing earlier lengths (*cθ*−*λ*)*c*ʲ+*O*(*j*), and the weight at *N* = *s*ₖ₊₁ adds the current length. Between endpoints the coverage ratio is monotone on each part. Substitution gives the stated ρ, σ and deficits. Taking the interval supremum after subtracting length first gives the discrepancy formula with the actual gap phase measure. Dropping gap starts on levels $c^k<C\log N$ changes the weighted discrepancies by $O(\log N/N)$. On the remaining gaps the uniform phase error is less than $1/N$ for a sufficiently large constant *C*, by the exponential guard estimate. Enlarging or eroding the testing circle arcs shows that the two discrepancies on these remaining starts differ by at most $2/N$. This comparison uses the two bounding arcs and their lengths, and holds even for atomic measures. In the digit mass analogue the uniform term is (B−1)*U*(*N*)/2 and the gap term is the sum of the exact mass identities.

If *w* has least positive period *d(w)* at most *L* (with *L* always admitted), the following four frequency bounds hold:

$$
\begin{aligned}
\rho B^{-L} &\le f_w^- \le \sigma B^{-L}+(1-\sigma)/d(w),\\
\sigma B^{-L} &\le f_w^+ \le \rho B^{-L}+(1-\rho)/d(w).
\end{aligned}
$$

Two occurrences in a gap closer than *d(w)* would force a smaller period. The upper count in a gap is at most its length divided by *d(w)* plus one. Sum this bound over *O*(log *N*) gaps in the prefix formula and use B⁻ᴸ ≤ 1/*d(w)*. This improves the upper bound from assigning every remaining start to one word whenever *d(w)* > 1.

**Corollary 12 (Paper proof).** In each specified base, simple normality is equivalent to the following one-digit test for every digit *d*. For gap prefixes of length *j* write *H*ₖ,ᵈ(*j*) for the exact Theorem 10 count. The required estimate is

$$
\max_{0\le j\le a_k-s_k}|H_{k,d}(j)-j/B|=o(c^k).
$$

Normality is equivalent to the parallel test for every fixed word, with mean *j*/Bᴸ. If the test holds, summation on geometric scales gives the prefix frequency. If the corresponding whole-prefix frequency holds, subtract its count at *s*ₖ from the count at *s*ₖ+*j*. This gives the estimate uniformly in *j* since the endpoints are comparable to *c*ᵏ. Consequently any nonvanishing normalized deviation at prescribed gap prefixes gives a failure of the corresponding normality assertion. **Open.** Establishing the asymptotic gap estimates remains open for all three cases.

## 5. Ternary pair recurrence (C2)

Let *x* = α₂,₃. The GF-364 stitch uses the digits of *P*ₖ at positions *r*ₖ+1 through *r*ₖ₊₁, with *r*ₖ = ⌊log₃*d*ₖ⌋. Directly *A*ₖ ≡ 1 mod 8, and the ternary model phase at shift *n* ≥ *k* has denominator $2^{3^k}$ and numerator $A_k3^{n-k}\bmod 2^{3^k}$. Its full period is $2^{3^k-2}$ and consists of the two unit grids with residues 1 and 3 mod 8. The stitched block length is asymptotic to $2\cdot3^k\log_3 2$. [Dyadic orbit and exact carry](../phase45/w1-o1-open-problems-sol.md#1-o4--the-ternary-orbit-of-the-binary-stoneham-constant)

**Theorem 13 (Paper proof, with External input).** In both the actual and the stitched sequences, each of the two pair-defect counts from GF-364, namely occurrences outside {00,22} and occurrences outside {11}, divided by log *N*, tends to infinity. The same conclusion holds for the count of digit changes. For every fixed δ > 0 and every fixed positive integer *K*, each of those three counts on [*n*,(1+δ)*n*) exceeds *K* for all sufficiently large *n*. In particular one ordered changing pair recurs infinitely often in the actual expansion, and at least two distinct ternary digits recur infinitely often.

Proof. The pure-power separation of ST-10 gives ‖*h*3ⁿ*x*‖ > 3⁻εⁿ eventually for *h* ∈ {1,2} and each ε > 0. An actual constant run of length *t* starting at shift *n* puts the phase within 3⁻ᵗ of one of 0, 1/2, 1 on the circle. Hence *t* = *o*(*n*). A defect-free run of consecutive pair starts for {00,22}, for {11}, or for the set of all equal pairs forces a corresponding constant digit run.

To obtain the bound for the stitch itself, suppose that a stitched constant run has length ≥ δ*n* infinitely often. Its first ⌊δ*n*⌋ digits meet a bounded number of stitch blocks, since their endpoints grow geometrically. One block contains a constant segment of length ≫δ *n*. The first half of this segment both has length ≫δ *n* and starts at a shift *u* buffered from the block end *r*ₖ₊₁ by ≫δ *n*. At that shift the model and true phases differ on the circle by at most $2\cdot3^u/d_{k+1}\le2\cdot3^{u-r_{k+1}}$. The model's constant run thus puts the true phase exponentially close to 0 or 1/2 on the scale *u* ≍ *n*. This contradicts separation as in the actual case. The Hamming-density conclusion of GF-364 alone would be too coarse for a logarithmic count.

For any of the three defects, the successive defect starts *n*ᵢ thus have (*n*ᵢ₊₁−*n*ᵢ)/*n*ᵢ → 0. The sequence of starts is infinite since an eventual infinite defect-free run would violate the same proof. Taking logs gives log *n*ᵢ = *o*(*i*) by Cesàro averaging and yields the superlogarithmic count at all prefixes. If there were at most *K* hits on [*n*,(1+δ)*n*) infinitely often, one of at most *K*+1 gaps would have length ≫δ,*K* *n*, again impossible. Pigeonhole among the six changing pairs gives the final assertion. [ST-10 separation via the Subspace Theorem](../ternary-stoneham-complexity.md#separation-of-shifts)

In particular $N(1-D_N(x;3))/\log N\to\infty$. Indeed, for $N\ge3$ the finite-version GF-364 argument gives $1-D_N\ge\min(1/30,e_N^0,e_N^1)$, with *e* the actual fractions of pair defects. For discrepancy greater than $1-\epsilon$ with $\epsilon<1/30$, a circle arc of length less than ε contains more than $(1-\epsilon)N$ phases. Two consecutive shifts are in the arc, so the arc lies within $3\epsilon/2$ of a fixed point of tripling. All first phases in the arc yield one of the corresponding allowed pairs. Thus one defect proportion is at most ε. Apply the superlogarithmic count bound in the resulting inequality. [GF-364, two-pair criterion](../phase45/w3-escalation-named-targets-sol.md#2-ternary-digits-of-the-binary-stoneham-number)

**Barrier 14 (Conditional).** The GF-364 strict discrepancy criterion still requires both defect densities to have positive lower limits. Sublinear gaps and superlogarithmic counts permit density zero (e.g. the successive square starts) as counting conditions. ST-10 also yields superlinear word complexity, which by itself permits an alphabet of only two recurring symbols. Theorems 10 and 13 do not establish individual recurrence of all three ternary digits, positive lower frequencies of prescribed digits or pairs, either positive lower defect density, or *D*⁺(*x*;3) < 1. These are ordered count questions at logarithmic orbit lengths in the dyadic modulus. A lower bound of ε times the length for each defect count in all sufficiently large complete stitched blocks would suffice for both positive lower defect densities. At an incomplete block use the preceding complete block and bounded endpoint ratios, then apply GF-364. A lower bound for each individual specified digit or pair would transfer by the same argument.

## 6. Synchronous base 20 and base 40 (C3)

**Lemma 15 (Paper proof).** Put *Q* = 3ᵏ, *P* = 2·3ᵏ⁻¹. For arbitrary units *r*,*s* modulo *Q* the sequence

$$
\left(\frac{r20^i\bmod Q}{Q},\frac{s40^i\bmod Q}{Q}\right)
$$

is asymptotically uniform on rectangles on every consecutive segment of length *M* ≥ ε*Q*, uniformly in the start, *r*, *s* and the rectangle, for each fixed ε > 0.

Proof. We first bound complete-period exponential means for coefficient pairs (*a*,*b*) in which each nonzero coefficient has fixed 3-valuation, and at least one is nonzero. These coefficients may depend on *k* through unit factors. Set *j* = ⌈*k*/2⌉, *H* = 2·3ʲ, *T* = 3ᵏ⁻ʲ⁻¹, so *P* = *HT* for large *k*. Write *v*₂₀ = (20ᴴ−1)/3ʲ⁺¹ and *v*₄₀ similarly. Both are units modulo 3 by the valuations computed above. Decompose each time into *i*+ℓ*H* with 0 ≤ *i* < *H* and 0 ≤ ℓ < *T*. Binomial expansion modulo *Q* is linear in ℓ. Summing the exponentials over ℓ gives zero unless

$$
a\,20^i v_{20}+b\,40^i v_{40}\equiv0\pmod T .
$$

If one coefficient vanishes or their valuations differ, there are no solutions once *T* exceeds the fixed smaller prime power. If their valuations are both *v*, this reduces to 2ⁱ equal to one specified unit modulo 3ᵏ⁻ʲ⁻¹⁻ᵛ, after division by 20ⁱ and the common 3-power. The order of 2 there is 2·3ᵏ⁻ʲ⁻²⁻ᵛ by *v*₃(2²−1) = 1. It divides *H*, so the surviving proportion of *i* is at most the reciprocal of that order. This tends to zero uniformly over coefficient units. It proves that the complete-period mean tends to zero.

For a fixed nonzero integer vector (*h*₁,*h*₂) put *f*ᵢ = *e*((h₁*r*20ⁱ+h₂*s*40ⁱ)/*Q*). Replace *f*ᵢ by the average of *J* successive translates with total summation error *O*(*J*). The mean square of the average over one period is 1/*J*+*o*ₖ(1) for fixed *J*. Each off-diagonal correlation is a complete-period mean of the preceding type, with nonzero coefficients having the valuations of *h*₁(20ᵈ−1) or *h*₂(40ᵈ−1) for fixed nonzero lag *d*. By nonnegativity and periodicity, the sum of squares on the length-*M* segment is at most (*M*+*P*)(1/*J*+*o*ₖ(1)). Cauchy–Schwarz and *M* ≥ ε*Q* prove that the harmonic mean is arbitrarily small by taking first *k* and then *J* large. The Fourier criterion for uniform distribution on the torus gives convergence on each fixed rectangle. Uniformity in all rectangles follows by enclosing their sides in a finite rectangular mesh, then refining it. All bounds are uniform in unit starts and time.

**Theorem 16 (Paper proof).** With *x* = α₂,₃ set *θ*₄₀ = log₄₀2, and define the synchronous frequency *f*±(*u*,*v*) using starts *n* common to the two radices. For words *u* in base 20 and *v* in base 40,

$$
f^-(u,v)\ \ge\ \frac{\rho_*}{20^{|u|}40^{|v|}},
\qquad
f^+(u,v)\ \ge\ \frac{\sigma_*}{20^{|u|}40^{|v|}},
\qquad
\rho_*=3\theta_{40}-1/2,\quad
\sigma_*=\frac{3\theta_{40}-1/2}{2\theta_{40}} .
$$

The inequalities concern the same actual shifts, despite 40ⁿ = 2ⁿ20ⁿ. To prove them, intersect the two GF-365 windows at each level. The common interval begins at *a*ₖ in base 20, equal to (3ᵏ+1)/2. The earlier right endpoint is that in base 40, equal to 3*θ*₄₀·3ᵏ+*O*(*k*). Its difference from the start is positive of order 3ᵏ, since 40 < 2⁶. On this intersection each rational model has unit numerator with denominator 3ᵏ and evolves by its generator. The tail is *O*(3⁻ᵏ) in each coordinate by the respective GF-365 windows. For every clipped interval of length ≥ ε·3ᵏ the two-dimensional rectangle error is *o* of its length by Lemma 15 and the endpoint strip argument in each coordinate. Shorter clipped intervals cost at most ε·3ᵏ. In a prefix there is at most one clipped interval. Sum the complete-interval errors by geometric growth, then let ε tend to zero. The intersection contributes its coverage times the rectangle area with *o*(*N*) total error. The geometric sum at the left and right endpoints gives ρ* and σ*, respectively, using clock 3 and left slope 1/2. The same proof applies to fixed unions of rectangles. For example every weak subsequential limit of the synchronized empirical measures dominates ρ* times the product of the two uniform measures, by testing nonnegative continuous functions using the mesh estimates.

**Proposition 17 (Paper proof).** For arbitrary bases B, C, every weak circle-torus limit of the same-shift pairs ({Bⁿ*x*},{Cⁿ*x*}) is invariant under (*y*,*z*) ↦ ({B*y*},{C*z*}), by telescoping continuous test functions. On any common selected windows, a joint certified count is between max(0,*h*₁+*h*₂−*M*) and min(*h*₁,*h*₂), where *h*₁,*h*₂ are the marginal hit counts on the same *M* starts. This follows by counting intersections of subsets. A stronger product law needs a joint estimate, such as Lemma 15. If Bᵃ = Cᵇ, the subsequences at times (*an,bn*) are exactly the same orbit and constraints on their cylinders follow by reading the two powers' digits from that orbit. For bases 20 and 40, the identity at equal removed 2-exponents is T₄₀²ᵗ(*x*) = {T₂₀³ᵗ(*x*)/5ᵗ + *h* /5ᵗ}, with *h* = ⌊20³ᵗ*x*⌋ mod 5ᵗ. Here the integer state is needed since 20³ᵗ = 5ᵗ40²ᵗ. This map and T₄₀ⁿ(*x*) = {2ⁿT₂₀ⁿ(*x*)} do not relate fixed cylinders by a fixed map as *n* or *t* grows.

The density theorem for the multiplicative semigroup generated by two independent integers concerns the orbit under all mixed products. For example, a binary normal point whose ternary expansion omits a word would have a dense ×2 orbit, which already implies dense mixed orbit with ×3. There is no implication for the ×3 orbit from that density argument. Confinement to a single-radix invariant subset need not be invariant under the second multiplier. [Furstenberg's semigroup density theorem](https://mathweb.ucsd.edu/~asalehig/F_Disjointness.pdf)

## 7. Formalization interfaces and bounded replay

**Paper proof interfaces.** For Theorem 1, formalize the usable starts as clipped Finsets, represent the two errors by the two disjoint truth-table cases, and express the seam count as the difference of two interval cardinalities. Specialization to a constant model mean and an absolute error budget should reuse the existing finite frequency inequality. For Theorems 9–10, formalize the modular cancellation and CRT identities over naturals and rationals, and prove the guard as a floor lemma with a positive gap equal to a reciprocal integer. The tail estimate can use the existing geometric tail bound. For the digit-mass and least-period bounds, prove finite telescoping and a sorted-start gap inequality before taking limits. The hypotheses of Corollary 12 are a normalized uniform bound over finite sets of endpoints, so the geometric-sum step needs no digit-limit library beyond the existing frequency definitions. [Finite frequency inequality](../../NormalityChecker/ArithmeticBalance.lean#L553) · [Geometric tail lemma](../../NormalityChecker/DiscoveryIntegration.lean#L798)

For Theorem 3 use the finite character sums on a cyclic group, the orbit–stabilizer estimate for *hH*, and a separate interval Fourier-coefficient bound. For Lemma 15 the finite proof interface takes two 3-adic valuation identities, a prime-power order lemma and a binomial linearization. Its result is a bound on the number of stationary congruence solutions. Transfer to rectangles can be proved after the finite estimate using nonnegative complete-period mean squares and finite mesh approximation. Theorem 13 takes ST-10 separation at multipliers 1 and 2 as an external hypothesis and needs no formalized Subspace Theorem for its combinatorial deduction. The new limit results carry the **Paper proof** label.

**Finite certificate.** The standalone verifier checks clipped starts, seam counts, exact arithmetic word extraction, transient denominator and CRT formulas, the digit mass, the floor guard against a longer truncation, the cleared periods, an exceptional-factor progression, the 3-adic linearization, the stitched carry, and selected Padé, BBP, Machin and sparse-addition identities. It uses only integer and rational arithmetic. For length two it checks every gap start on levels 3–8 for bases 20 and 40, and 3–5 for base 6. The last verified gaps respectively are [1522,3281), [1236,2187) and [1921,3125). The zero counts there are 86, 25 and 200. The verifier compares the exact joint digit histogram from the two cleared residue orbits with direct digit extraction on shifts [3281,3537) at level 8. The ternary carry replay spans levels 2–7, with at most two altered digits within a block on this range. These measurements have finite scope.

**Open.** The paper proves a joint positive lower word law in two fixed cross-radices, an exact pre-clearing frequency reduction for three fixed radices, and a ternary pair-count growth result. EOP-02 still requires classification of the individual fixed radices and EOP-01 still requires positive lower pair-defect densities for the strict discrepancy criterion. Neither classification uses a limit in the observation radix. The local arithmetic engine source was unavailable in this workspace, so the finite certificate comes from the bundled standalone replay. [Open problems](../../docs/benchmarks/open-problems.toml)
