# Typical rates for every power can hide a missing digit

**Phase 94 B · Paper proof.** There is a computable transcendental number *x* for which every nonzero integer power, including every reciprocal power, passes the typical exponential range of bases at every fixed tolerance. Yet *x*² − *x* omits ternary digit 1, and the base-three orbit of (*x*, *x*²) misses an entire box of area 1/36 at every length.

This note gives the exact list of exceptional rational functions, the [selection algorithm](Selection.md) and a separate quantitative theorem for boxes. Base commit 954b0438fb6298dbc4b98f697540549ffdd8061d. New proofs are on paper. The [finite certificate](verify.py) covers only the specified controls. Cross-model review is not independent human peer review.

## The range law

For a real *z*, integer base *b* ≥ 2 and length *N* ≥ 1, sample the fractional parts of *b*ⁱ*z* at 0 ≤ *i* < *N*. Use terminating expansions at radix endpoints. Extreme discrepancy is the supremum of the absolute difference between empirical mass and length over all half-open intervals in [0,1). Equivalently take the supremum of positive excess over circular arcs, by complementation. Star discrepancy tests just initial intervals. A base passes if the discrepancy is ≤ ε and fails if it is > ε.

Write *B* and *B*<sub>star</sub> for the largest *B* such that all bases 2 through *B* pass at length *N*, for extreme and star respectively. Use 1 when base 2 fails and allow infinity if all pass. For example the first extreme failure is *F* = *B* + 1. The persistent ranges *P* and *P*<sub>star</sub> require passage at every length *M* ≥ *N* with the same tolerance. They are the infima of the instantaneous ranges over those lengths. Phase 93 marked persistence by a superscript star on the **range** ($B^*,S^*$ in [Frontier](../../phase93/Frontier/README.md)). Here the subscript “star” specifies the discrepancy only. The smallest range is *P* and the largest is *B*<sub>star</sub>.

Say *z* has the **exact rate** if, for all four ranges and every fixed real 0 < ε < 1, with natural logarithms,

~~~math
 \lim_{N\to\infty}\frac{\log\mathcal R_z(N,\epsilon)}{N}=I(\epsilon),
 \qquad I(\epsilon)=\inf_{0<p<1-\epsilon} D_{\rm KL}(p+\epsilon\Vert p).
~~~

Here the Bernoulli relative entropy is

~~~math
 D_{\rm KL}(u\Vert p)=u\log\frac{u}{p}+(1-u)\log\frac{1-u}{1-p}.
~~~

Since $I(\epsilon)>0$, this implies absolute normality. Indeed every fixed base eventually passes every positive rational tolerance, giving uniform distribution, hence all overlapping word frequencies by testing radix intervals. Conversely nonnormality in one base rules out this law, without necessarily forcing zero rate at every tolerance.

## B1. Prescribing the failures

Let $f\in\mathbb Q(t)$ be non-affine, and reduce rational expressions before evaluation. The failure space includes the constants,

~~~math
 E_f=\mathbb Q+\mathbb Q f=\{d+cf:d,c\in\mathbb Q\}.
~~~

Take an inverse branch *g* on the image of a pole-free interval where $f'\ne0$, and a rational segment $a+q[0,1]$ strictly inside that image, $q\ne0$. Such a branch can be chosen in any nonempty open interval, even with $f''\ne0$, by avoiding finitely many points. Let

~~~math
 Y=\sum_{j\ge1}2B_j3^{-j},\qquad X=g(a+qY),
~~~

where the $B_j$ are independent fair bits. The law of *X* is atomless and singular, since the Cantor hulls have masses $2^{-n}$ and total length $(2/3)^n$ at level *n*, and the branch map is injective and Lipschitz on the segment.

**Theorem.** For each such choice, on one event of probability one, *X* is transcendental and simultaneously for all $R\in\mathbb Q(t)$,

* if $R\notin E_f$, then $R(X)$ has the exact rate,
* if $R\in E_f$, then $R(X)$ fails normality in base three.

There is also a single oracle-free computable transcendental choice of *X* with these conclusions. For every eligible *R* and rational $0<\epsilon<1$, $\eta>0$, the algorithm computes $N_0$ after which all four normalized logarithms differ from $I(\epsilon)$ by strictly less than $\eta$. All conclusions hold for the tuples specified below as well. The probability-one assertion and the algorithm have separate proofs.

**The polynomial interface from A.** For a circle probability $\mu$ with $|\widehat\mu(h)|\le C|h|^{-\sigma}$ at every nonzero integer *h*, where $C<\infty$ and $\sigma>0$, the exact rate holds $\mu$-almost everywhere, simultaneously over the four ranges and all real tolerances. This is exactly the polynomial specialization of [Phase 94 A1–A2](../../../docs/phase94-dispatch.md). [Selection §§1–5](Selection.md) proves the needed version directly, including the small-base lower bound and effective upper budget. [GF-663 §5.2](../../phase93/Resonance/README.md) supplied the polynomial upper bound but left a gap at subexponential bases in the lower argument. No weaker decay hypothesis or boundary conjecture is used here.

**Proof of the metric statement.** For $t=g(a+qy)$ and $H_R(y)=R(t)$, the chain rule gives

~~~math
 H_R'=q\frac{R'}{f'},\qquad
 H_R''=q^2\frac{R'' f'-R'f''}{(f')^3}.
~~~

The numerator in the second expression vanishes identically exactly for $R\in E_f$. Indeed it is $(f')^2$ times the derivative of $R'/f'$. Constancy on any regular open interval gives a rational constant *c* by evaluating at a rational point, then $R-cf$ is likewise a rational constant. Clearing denominators extends the identity globally. The converse follows by substitution.

Otherwise the poles and zeros of the first and second derivatives lie over finitely many algebraic values of *t*, by polynomial root finiteness and injectivity. Omit those values and all algebraic *X*, a null set. For each remaining code and each fixed eligible *R*, a small enough Cantor cylinder has its **closed interval** disjoint from the defects. Conditional on its first *n* bits the code is $u+3^{-n}Y'$ for the partial sum *u* and an independent fair Cantor variable $Y'$. The composite now has second derivative bounded above in absolute value and separated from zero, with both bounds scaled by $3^{-2n}$. [GF-665, Decay](../../phase93/Images/Decay.md) gives polynomial Fourier decay of exponent $1/36$ on this conditional law. Taking fractional parts preserves integer Fourier coefficients. Apply the polynomial interface, take the countable union of exceptional null sets on these cylinders and then intersect over the countably many *R*. No sum of the cylinder-dependent Fourier constants is needed.

Away from the countable ternary endpoints, *Y* omits 1, so its orbit misses $[1/3,2/3)$. Endpoints are rational and nonnormal even when the terminating expansion changes the digits. In the failure space $R(X)=d+ca+cqY$ is rational if $c=0$ and a nonzero rational affine image of *Y* otherwise. Both fail base three by [rational affine invariance in both directions](../../phase93/Images/README.md). Briefly, multiplication by a nonzero integer preserves uniformity by characters. In reverse, any empirical limit before multiplication is base-invariant and projects to Lebesgue measure, so its mass on an arc is at most the absolute multiplier times arc length. Its bounded density gives vanishing Fourier coefficients at infinity, and invariance then annihilates every nonzero coefficient. Clearing denominators handles translations and rational factors. This argument transfers ordinary normality. It does not transfer the rate or the omitted digit. For example $Y/2$ has ternary digits $B_j$ and may contain 1.

## B2. Two examples and a joint test

Both examples use the bracket $[3/4,2]$ and $q=1$. Each holds almost surely and for a computable choice obtained from [Selection §§6–7](Selection.md). Different choices of input law do not require the same selected code.

1. For $f=t^2$, $a=1$, take $X=\sqrt{1+Y}$. Every rational image outside $\mathbb Q+\mathbb Q t^2$, in particular *X*, has the exact rate. The fractional digits of $X^2=1+Y$ omit ternary 1 for these transcendental codes. Its extreme discrepancy in base three is at least $1/3$ at **every** length. Thus the implication from exact scalar rate to normality of all powers, left open in [GF-666](../../phase93/Geometry/README.md), is false.
2. For $f=t^2-t$, $a=0$, take $X=(1+\sqrt{1+4Y})/2$. Every $X^m$ for $m\in\mathbb Z\setminus\{0\}$ has the exact rate. A positive monomial takes different values at 0 and 1, whereas every member of $E_f$ agrees there. A negative monomial has a pole at 0, whereas $E_f$ consists of polynomials. Yet $X^2-X=Y$ omits ternary 1.

For the second pair let $u=\{3^iX\}$, $v=\{3^i X^2\}$. Then $\{v-u\}=\{3^i Y\}$. The rectangle

~~~math
 [0,1/6)\times[1/2,2/3)
~~~

forces $1/3<v-u<2/3$, so is empty of samples at every length. Its volume gives extreme box discrepancy at least $1/36$. As a difference of two anchored boxes it gives star discrepancy at least $1/72$. At tolerance below $1/72$ all four **box** ranges are at most 2 at every length. This is a direct quantitative obstruction to joint normality.

### What the character statement says

Fix any finite tuple $\mathbf R=(R_1,\ldots,R_D)$ over $\mathbb Q(t)$, $D\ge1$. Every rational linear form $h\cdot\mathbf R$ outside $E_f$ attains the scalar exact rate at *X*, simultaneously for all such tuples and weights. This follows from B1, since each form is itself a rational function. Actual torus characters have **integer** weights. Rational forms are evaluated before taking fractional parts. Adding a rational constant is allowed because B1 directly tests the resulting expression.

Call the tuple eligible when every nonzero integer combination avoids $E_f$. Equivalently $1,f,R_1,\ldots,R_D$ are rationally independent as functions, decidable by clearing denominators and testing coefficient rank. Repeated monomials fail. For the second example, distinct nonzero integral powers form an eligible tuple precisely when the list does not contain both 1 and 2 as exponents, by uniqueness of Laurent coefficients. The character criterion of [GF-666 §2](../../phase93/Geometry/README.md) gives joint absolute normality exactly for eligible tuples. Indeed joint uniformity forces every integer projection to be uniform, by testing all nonzero multiples of its character. Conversely vanishing of every nontrivial character average gives joint uniformity by trigonometric approximation. A bad combination already rules it out in base three.

**Two losses in a direct rate transfer.**

* There is no onset uniform over unbounded character weights, even for an eligible tuple. For any *N* take a positive integer *k* with $\|kR_1(X)\|_{\mathbb R/\mathbb Z}<2^{-N-4}$ by the pigeonhole principle. The first *N* base-two samples of this projection stay within $1/16$ of zero on the circle, so extreme discrepancy is at least $7/8$. Each fixed *k* still has the exact rate. The same obstruction applies to a uniform onset over all eligible tuples by rescaling a coordinate.
* Even a common scalar tolerance does not translate unchanged to boxes. Under uniform probability on $[0,1/2)^2$, every nonzero integer projection modulo one has density at most two. Indeed a nonzero integer multiple of one coordinate has density bounded by $2\lceil |k|/2\rceil/|k|\le2$, and convolution preserves the bound. Its discrepancy is at most $1/2$ since positive excess on an arc of length *p* is at most $\min(p,1-p)$. Yet the anchored half-square has excess $3/4$. This is a distributional control, not an orbit with a contrary limiting law. For any **finite** family of weights the gap persists on sufficiently fine empirical grids of that half-square, by uniform distribution on the square with its normalized area, zero mass of projected endpoints and finite interval gridding. One can even realize a close approximation at a single length by encoding the successive grid points in one large base, independently by coordinate, using the floors of the scaled points as digits and zero tail. Each orbit coordinate differs by at most one base cell. For fixed weights the projection errors therefore tend uniformly to zero as the base grows.

### A separate box theorem

For a vector, sample all coordinates at the same base and time and use the supremum of the absolute empirical error over products of half-open intervals, or over products of initial intervals for star. Define the four ranges by those tests. For the laws and new selections here, **every fixed eligible tuple has the exact rate for all four box ranges**, on the same event and at the same selected point. An ineligible tuple cannot have that law for all tolerances, since it fails joint normality. The theorem is simultaneous, with constants and onsets depending on the tuple. It does not cover growing dimension or moving tolerances.

The extra estimate is [Selection (1)](Selection.md). Once dimension, tolerance and rate error are fixed, it suffices to bound Fourier integrals near a finite list of integer directions. The highest nonzero vector in a product expansion dictates the direction up to an error of at most $K/(b-1)$ for coordinate degree *K*. Each of these finitely many projections has nonvanishing curvature off finitely many defects. On a common safe cylinder the lower bound persists under all sufficiently small **real** perturbations of those directions. [Selection §§2–3 and 6](Selection.md) use the resulting decay to bound box failure, controlling both signs by grid boxes and their complements. A first-coordinate star failure suffices for the opposite bound in [§4](Selection.md). This supplies the sharp rate without interchanging a limit and a supremum over characters.

**First unsupported implication.** We have no deduction of a sharp box range at tolerance ε for an arbitrary tuple solely from exact rates on every nonzero integer projection. Fixed-tolerance box control with a loss is easier. In the grid proof of [Selection §§2–3](Selection.md), each character average is bounded by $2\pi$ times the star discrepancy of its scalar projection, by integration by parts against the empirical distribution function. At rational ε take the finite grid there and $\epsilon'=\theta/8$ with $\theta$ from §3. Passage at $\epsilon'$ for all those projections gives the required bound $<\theta$ at the actual length, without interpolation. Taking a minimum of finitely many persistent scalar ranges gives a lower limit at least $I(\epsilon')$ for every normalized log box range. The first coordinate gives an upper limit at most $I(\epsilon)$. Closing the gap here uses the additional Fourier estimate.

## B3 and B4. Selection, several maps and the original fields

[Selection §§5–7](Selection.md) group the continuous tests under computable summable bounds and choose a nested sequence of positive-mass intervals. Algebraic avoidance and the terminating search for a matching local certificate are part of that proof. In particular, it requires no random draw. Onsets are obtained per tuple and rational pair. Intersecting over rational pairs and squeezing by monotonicity gives every fixed real tolerance.

For a nonempty finite list of non-affine rational functions $f_1,\ldots,f_s$, replace the failure space by the **union**

~~~math
 E=\bigcup_{i=1}^s(\mathbb Q+\mathbb Q f_i).
~~~

The same scalar and box conclusions hold almost surely for a constructed law and for one computable transcendental choice in any given interval. Test the tuple rank separately against each space. For example one may force both $x^2$ and $x^3$ to fail base three while $x^2+x^3$ has the exact rate. [Selection §8](Selection.md) proves convergence of the changing densities and controls Fourier constants on the **limit** law by choosing each scale after bounding the previous density. The selected point obeys infinitely many closed constraints forcing ternary zero blocks for each map. Such blocks prove failure of simple normality for the maps themselves. No common omitted digit for their affine images, or extension to arbitrary countable lists, is asserted.

**Unchanged LS-82.** The [Phase 90 paper proof](../../phase90/Field/README.md) for its particular partition of the odd logarithm series gives algebraic independence even over $\mathbb Q(\ln 2)$, absolute normality and exponent two for nonconstant rational expressions over $\mathbb Q$ in finitely many distinct generators, and joint normality exactly modulo constants in that rational scope. Here is a computable fixed-base discrepancy onset for that same partition.

Fix a nonconstant expression $S=P/Q$ with integer polynomials in $d$ distinct generators $W$. Give their labels the unit columns and all others zero, so the column height is one. Choose a formally nonzero partial $\partial_j S$. By independence both $Q(W)$ and $\partial_j S(W)$ are nonzero. Refine enclosures until they certify a cutoff $a=2^{-k}<|Q(W)|$ with integer $k\ge0$ and a rational gap $0<\eta<|\partial_j S(W)|$. The regularized template $P g_a(Q)$ of [LS-82 §2](../../phase90/Field/README.md#2-energy-and-restoration-on-every-allowed-history) agrees locally with $S$. Use its one-based template index $m$, the label $u$ of generator $j$ and a spare label $v$ with zero column.

For base $b\ge2$, nonzero integer frequency $h$ and rational Fourier target $0<\gamma\le1$, use the zero-translation search of [LS-44 §§5–6](../../phase85/Efficient/README.md#6-full-prefixes-translations-and-moduli). Start at

~~~math
 r\ge\max\{216,b,|h|,m,d^3,[3(1+\max(u,v))]^3\}.
~~~

This ensures permanent activity of both labels. With shell scale $n=3^r$ and template Hessian bound $T$, require $6Td^2 3^{-n}/n\le\eta/2$ to retain half the slope gap (LS-44 §5). Also require the §6 shell majorant to be below $\gamma/(3b)$. Use the substitutions $2/r$, $10r/n$ and $1$ there for $e_r$, $O_r/n$ and $9^K/n$ respectively. LS-82 §2 supplies these bounds on its own history. Increase $r$ until both tests pass. These majorants decrease to zero, so the search terminates and the bounds persist. Write $r_0$ for the successful stage. At every length at least

~~~math
 M_S(b,h,\gamma)=\left\lceil 4\cdot3^{r_0}/\gamma\right\rceil
~~~

the Fourier average has modulus at most $\gamma$. Indeed at most $2\cdot3^{r_0}$ earlier starts cost at most $\gamma/2$ in the average, and the later shell scales sum to at most $3/2$ times the length times $\log_3 b<b$, costing at most another $\gamma/2$.

For rational $0<\epsilon<1$ put $\tau=\epsilon/8$, $L=\lceil(4/(\epsilon\tau))^2\rceil$ and $\gamma=\epsilon/(8L)$. The ramp estimate of LS-44 §6 bounds extreme discrepancy by $2\tau+1/(2\tau\sqrt L)+2L\gamma<\epsilon$ at every length from

~~~math
 N_0(b,\epsilon)=\max_{1\le |h|<L} M_S(b,h,\gamma).
~~~

For a fixed tuple $\mathbf S$ independent modulo constants, use instead the grid and $K,\theta$ of [Selection §§2–3](Selection.md) at tolerance $\epsilon$ (one may fix the rate error to 1). Take $N_0(b,\epsilon)$ to be the maximum of $M_{h\cdot\mathbf S}(b,1,\theta)$ over $h\in\mathcal H_K$. Each form is nonconstant. At every such length the grid excess is at most the smoothing loss plus $M_0\theta$, strictly below the grid threshold, so no interpolation is needed.

In either case set $A_1=0$ and $A_B=\max_{2\le b\le B}N_0(b,\epsilon)$ for $B\ge2$. At length $N$ return the largest $1\le B\le N$ with $A_B\le N$. All these bases pass at every later length, giving a lower bound for all four ranges. It diverges because each fixed $B$ qualifies from $\max(B,A_B)$ onward.

**Unchanged LS-85.** The [Phase 92 Lean theorem](../../phase92/FieldLean/README.md) is kernel-verified for its own selector over $\mathbb Q$. It gives algebraic independence, the same rational-scope qualitative image and joint criteria, and exponent two. Its denominator onsets pertain to rational approximation. They are not discrepancy onsets. For both selectors, absolute normality implies divergence of all four scalar ranges for each eligible expression at every fixed tolerance by finite maxima. Joint normality similarly gives divergence for boxes using finite grids. Neither the exponential law nor a logarithmic-in-base discrepancy onset follows here for the original values. Their individual point masses have Fourier coefficients of modulus one. Their selection rules have not been shown to satisfy the tests of [Selection](Selection.md). A new selection cannot identify either stream or decide the normality of their infinite sum $\ln 2$.

## Dependencies, overlap and scope

| Source | What carries over and where the new work starts |
| --- | --- |
| [GF-663 lower](../../phase93/Frontier/README.md) and [upper](../../phase93/Resonance/README.md), Paper proof | Bernoulli rate, grid, auxiliary trials and shell method. [Selection §§1–5](Selection.md) proves the polynomial A interface with effective integral tails, including a separate box estimate. |
| [GF-664](../../phase93/Effective/Selection.md), Paper proof | Both exact scalar bounds for a computable selection with **all** nonconstant rational images typical. Its Lebesgue pullback estimate alone does not address singular branches or prescribed failures. |
| [GF-665](../../phase93/Images/README.md), Paper proof | The qualitative span, finite unions, curved Cantor estimate and selection lemma are prior results. The grouped tests, effective rate onsets and control of perturbed directions are needed here. |
| [GF-666](../../phase93/Geometry/README.md), Lean-supported paper proof | Already separates all nonzero powers from joint normality using $t^2-t$ on another segment. Its [kernel-verified transfer lemmas](../../../NormalityChecker/Phase93RangeTransfer.lean) concern characters and algebra. The present rate theorem is a paper proof. |
| [LS-82](../../phase90/Field/README.md) and [LS-85](../../phase92/FieldLean/README.md) | The separate field conclusions above concern different constructions. No approximation exponent for the B witnesses is claimed. |

The following are external comparisons, not proof premises. The [Phase 93 source audit](../../phase93/Sources/README.md) gives further historical context.

| Primary text | Comparison |
| --- | --- |
| Manai, [On Normality Preserving Operations, v1, Theorems 1.1–1.4 and §4.1](https://arxiv.org/pdf/2609.24665v1) | The local twice continuously differentiable preserver classification and the curved inverse with rational placement and a bad Bernoulli output are already there, including an absolutely normal input. The classification allows deterministic translations and normal constants. The present question fixes the entire list of failed rational expressions and counts consecutive bases quantitatively. |
| Manai, [Transcendence Meets Normality, v4, Theorems 1.1–1.2](https://arxiv.org/pdf/2508.09319v4) | Full measure and computable choices for simultaneous integer polynomial images, including an iterated-logarithm discrepancy bound. The family of maps and fixed-base asymptotic differ from the prescribed exceptions and consecutive-base limit. |
| Temur, [Computable Construction of Absolutely Normal Numbers with Non-Normal Reciprocals, Theorem 1 and §§2–4](https://doi.org/10.5281/zenodo.23031283) | The linked Zenodo preprint (manuscript dated 23 September 2026) gives a computable absolutely normal number whose reciprocal fails simple normality in a prescribed base. Restricted digits, Fourier decay and a summable potential overlap the qualitative reciprocal example and the selection method. Journal publication status and priority are unverified. |
| Hochman–Shmerkin, [Equidistribution from fractal measures, Theorem 1.7 and Corollary 1.8](https://math.huji.ac.il/~mhochman/preprints/normality.pdf) | Pointwise normality for nonlinear analytic diffeomorphic images in their regular self-similar setting, including ternary normality of the square of a typical Cantor point. |
| Mosquera–Shmerkin, [Theorem 3.1 and Corollary 3.3](https://www.acadsci.fi/mathematica/Vol43/vol43pp0823-0834.pdf), Baker–Banaji, [Corollary 1.5](https://arxiv.org/pdf/2401.01241v2) ([journal](https://doi.org/10.1007/s00208-025-03091-z)) | Polynomial decay for curved images under their hypotheses. For the former's global positive-curvature condition reflect a concave output and extend by the endpoint Taylor quadratics. The latter gives uniform dependence on derivative bounds for the relevant similarity systems. We use the explicit internal estimate for selection. |
| Banaji–Yu, [quantitative, v3, Theorem 1.1 and Example 1.3](https://arxiv.org/pdf/2503.07508v3) ([journal](https://doi.org/10.1007/s42543-026-00134-5)), [qualitative, v2, Theorem 1.3](https://arxiv.org/pdf/2606.09743v2) | Stronger decay exponents are available for curved scalar Cantor images. The qualitative paper also treats vector analytic images under a nondegeneracy condition excluding affine combinations in the relevant case. We need effective estimates only near finitely many directions at a time, including for a changing density construction. |
| Technau–Zafeiropoulos, [Theorem 1](https://arxiv.org/pdf/1812.06293v2) ([journal](https://doi.org/10.1093/qmathj/haz058)), Aistleitner–Becher–Scheerer–Slaman, [Theorem 1](https://www.impan.pl/shop/en/publication/transaction/download/product/106128) | Metric iterated-logarithm bounds for a fixed lacunary sequence under power Fourier decay, and a computable selection with discrepancy at most $3433b/\sqrt N$ after a base-dependent onset, respectively. Neither estimate as stated supplies the two-sided exponential range here. |

The numbered clauses refer to the linked texts. Two Springer full texts were inaccessible in this check, so the Baker–Banaji and Banaji–Yu comparisons use the indicated arXiv versions. No exhaustive priority or publication claim is made. **Editorial verdict.** A separate mathematical treatment is warranted for the finite-union theorem **with** the exact box law and computable onsets. The scalar inverse application alone would fit as a consequence in BaseRange. Keep Field separate because it concerns particular series and approximation exponents. Hold any separate release pending independent proof review and source comparison, especially with Temur and Banaji–Yu.

## Finite controls and replay

[verify.py](verify.py) uses only integer and rational arithmetic. It checks both inverse derivatives by repeated rational differentiation against closed formulas for powers −5 through 5 excluding zero, three reciprocal families and two localized functions per branch, and eight members of the two failure spaces. The square itself supplies an additional zero-curvature control. A zero of curvature and a pole at the cylinder endpoint $1/3$ reject a common unsafe hull. The right hull rescales the curvature of $(y-1/3)^3$ to $[2/9,4/9]$. The tuple $(t,t^3)$ on the second branch has certified margins for 24 directions on the cylinder 22.

The digit check uses 128 prefixes and $Y=1/4$ with exact radical floors for 96 iterates of the second pair. This periodic code is a finite control only. The shell check includes $8^2-8^4+8^5-13^2-13^4=6$, so discarding only exact coincidences would miss a near pair.

For synthetic inputs $A=3$, $Q=49$, $a=2$, $R=4$, $J=C_0=1$ and $\alpha=1/2$, the verifier reconstructs (4) from the ordered-pair counts and checks all five terms of (5) at $N=L=3$. Here $QN^2>H$. Deleting the near-pair remainder from either budget is tested separately and must fail. All 16 column checks use the full tail. Other controls cover Bernoulli weights, interpolation, a strict child comparison and deliberate corruptions. They certify no infinite limit, actual asymptotic onset or computed prefix of the selected transcendental number.

From this directory, copy the two replay files to a fresh empty subdirectory and run there. Both positive commands must exit zero with empty stderr and stdout identical in bytes to [expected.txt](expected.txt). The final command must exit one.

~~~sh
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
python -I -B verify.py --check verify.py
~~~
