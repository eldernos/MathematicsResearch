# Exact digit laws for polynomial phases

Phase 44, Campaign IX, Track W · W1-W1-Wildcard-Sol

**Paper proof.** Let $b\ge 2$ be an integer and let $P$ be a real polynomial of degree $d\ge 1$ with irrational leading coefficient $\alpha$. Form the real number

$$
X_b(P)=\sum_{n\ge 0} b^{-n-1}\lfloor b\{P(n)\}\rfloor .
$$

Every base-$b$ word frequency of $X_b(P)$ exists and depends only on $b$, $d$ and $\delta=\{d!\alpha\}$. For algebraic $\delta$, the frequency of any word and the exact normality order are computable by finite rational arithmetic and polynomial reduction. The cutoff for the order search depends only on $b,d$.

There is a smaller test for $d+1$ digit positions, even at nonconsecutive offsets and with arbitrary irrational $\alpha$. Compute the primitive integer relation among their evaluations on polynomials of degree less than $d$. Their joint digit law is uniform if and only if one coefficient of that relation is divisible by $b$. For prime $p$ and $d=p^a$, $a\ge1$, consecutive blocks in base $p$ are uniform through at least length $d+\lfloor d/2\rfloor$. For every real cubic $P$ with irrational leading coefficient, $X_3(P)$ has exact normality order $4$.

The asymptotic results here carry the **Paper proof** label. The arithmetic instances checked by the [exact Python verifier](../../scripts/phase44_wildcard_sol.py) carry the **Finite certificate** label. Cross-provider AI review is not independent human peer review.

## 1. Equidistribution and the limiting law

Write $e(t)=\exp(2\pi i t)$ and $\mathbb T=\mathbb R/\mathbb Z$. We use the following elementary form of polynomial equidistribution. If $R$ is a real polynomial with irrational leading coefficient and degree at least one, the average of $e(R(n))$ over $0\le n<N$ tends to zero. For degree one this follows from a geometric sum. For higher degree set $z_n=e(R(n))$ and replace $z_n$ in the average by $H^{-1}\sum_{j=0}^{H-1}z_{n+j}$. The difference in the averages is at most $2H/N$. Cauchy–Schwarz bounds the square of the new average by the average square of the summands. Expanding, the diagonal contributes $1/H$ and the other terms are fixed-shift averages of $e(R(n+j)-R(n+k))$. Each difference polynomial has smaller degree and irrational leading coefficient. Induction bounds the limit superior of the original squared average by $1/H$ for every $H$.

For clarity, the passage from characters to digit boxes uses the kernels

$$
K_M(t)=\frac1M\left|\sum_{k=0}^{M-1}e(kt)\right|^2 .
$$

These nonnegative trigonometric polynomials integrate to one. Off any fixed neighborhood of $0$ their integrals tend to zero by the geometric sum bound. Convolution with their coordinate products approximates a continuous torus function uniformly, by uniform continuity. Thus character limits give continuous test-function limits. An indicator of a digit box is squeezed by continuous functions differing only near its faces. When the limiting coordinate marginals are uniform, those neighborhoods have mass tending to zero, so the box limit follows. We will also convolve each univariate digit indicator with $K_M$. The result lies in $[0,1]$ and converges in Lebesgue $L^1$ by pointwise convergence off the two endpoints and bounded convergence. For any probability with uniform coordinate marginals, the integral of a product of these approximants differs from the integral for the box by at most the sum of the univariate $L^1$ errors, by telescoping.

Let $t_0<\cdots<t_{m-1}$ be nonnegative integer offsets. For $h\in\mathbb Z^m$, define its moments $M_k=\sum_i h_i t_i^k$. If the first nonzero moment is $M_k$ with $k<d$, expansion in powers of $n$ shows that $\sum_i h_i P(n+t_i)$ has leading term $\alpha\binom d k M_k n^{d-k}$. Its character average vanishes. If $M_k=0$ for all $0\le k<d$, the polynomial is constant, equal to $\alpha M_d$. In particular, any $m\le d$ distinct offsets have joint phase limit uniform on $\mathbb T^m$, since the first $m$ moments determine $h$ by the invertible Vandermonde matrix. Their digit vectors are therefore uniform. Each digit occurs infinitely often, so the displayed series gives the canonical expansion, with no eventual run of $b-1$.

For consecutive starts, let $x_i$ for $0\le i<d$ be the first $d$ phases in a block. For $j\ge0$, define the integer row $A_j$ and integer $B_j$ by

$$
A_{ji}=\sum_{k=i}^{d-1}(-1)^{k-i}\binom jk\binom ki,\qquad B_j=\binom jd .
$$

Use the convention $\binom jk=0$ for $k>j$. Newton interpolation gives the $j$th phase as $\{A_j\cdot x+B_j\delta\}$. Indeed, the polynomial in $j$ equals $\sum_{k=0}^d\binom jk\Delta^kP(n)$, since the binomial polynomials form a basis and $\Delta\binom jk=\binom j{k-1}$. The first $d$ differences are alternating sums of the first $d$ evaluations and $\Delta^dP(n)=d!\alpha$. Reduction modulo one commutes with all these integer linear combinations. The rows for $j<d$ are the coordinate rows. Every $A_j$ has coordinate sum $1$, by applying the same formula to a constant polynomial.

For a word $w=(w_0,\ldots,w_{L-1})$, its limiting frequency $F_L(w)$ is the Lebesgue volume in $[0,1]^d$ defined by

$$
\{A_j\cdot x+B_j\delta\}\in [w_j/b,(w_j+1)/b) \quad (0\le j<L).
\tag{1}
$$

The first $d$ phases are equidistributed as proved above. In their cube each condition has boundary in finitely many affine hyperplanes with nonzero normal. The cube faces also have measure zero. Approximation from inside and outside by continuous functions therefore gives (1) along all prefix lengths. This proves independence from the lower coefficients of $P$.

## 2. The one-relation divisibility test

**Paper proof.** For $m=d+1$, choose the primitive relation $c\in\mathbb Z^{d+1}$ with $c_d>0$ and $\sum_i c_i t_i^k=0$ for $0\le k<d$. To construct it, clear the denominators of $1/\prod_{j\ne i}(t_i-t_j)$ and divide by the common gcd. The Lagrange interpolation formula gives these weights by taking the degree-$d$ coefficient of a polynomial interpolated on the offsets. In particular no weight vanishes, and $\sum_i c_it_i^d\ne0$. All integer solutions are multiples of $c$ because the moment matrix has rank $d$ and $c$ is primitive.

The phase limit is uniform on the torus slice $c\cdot y=s$, where

$$
s=\alpha\sum_i c_i t_i^d \pmod 1 .
$$

To see this, integer elementary operations from the Euclidean algorithm take the primitive row $c$ to a unit row. In the resulting torus coordinates, uniform measure on the slice fixes the first coordinate at $s$ and takes the others independent uniform. Its character integrals vanish off integer multiples of $c$ and equal $e(ks)$ at $kc$. This matches the character limits in §1. Every coordinate marginal is uniform because some other coefficient of $c$ is nonzero, so the kernel of $c$ projects onto each individual circle. These slice facts also apply to primitive rows with some zero entries, provided their support has at least two coordinates.

### Exact slice formula

Let $a_i=|c_i|$ over the nonzero entries, let $C_-=\sum_{c_i<0}c_i$ and let $f_a$ be the density of the sum of independent uniforms on the intervals $[0,a_i]$. The slice mass for a prescribed digit vector $w$ of length $m$ is

$$
b^{1-m}\sum_{\ell\in\mathbb Z} f_a(bs-c\cdot w-C_-+b\ell).
\tag{2}
$$

In fact, on the full torus conditioned on the digit box, write $y_i=(w_i+U_i)/b$ with independent uniform $U_i\in[0,1]$. Reflect $U_i$ when $c_i<0$. The sum $c\cdot y$ modulo one then has the density in (2) without the factor $b^{-m}$. In the integer coordinates above, full torus measure is the integral of slice measures over $s$. This gives (2) almost everywhere, and then everywhere. Moving $s$ translates the slice by a multiple of an integer vector $v$ with $c\cdot v=1$, and a digit box has slice-null boundary at every $s$. The slice mass is consequently continuous by bounded convergence. The density on the right is continuous because at least two uniforms are convolved. For $r$ widths, this density can be computed as

$$
f_a(x)=\frac{1}{(r-1)!\prod_i a_i}
       \sum_{E\subseteq\{1,\ldots,r\}}(-1)^{|E|}
                    \left(x-\sum_{i\in E}a_i\right)_+^{r-1}.
\tag{3}
$$

Integrate the box up to coordinate sum $x$ using inclusion-exclusion from the positive orthant. The unbounded orthant cut at sum $x$ has volume $x_+^r/r!$ by repeated integration. Dividing by the box volume and differentiating gives (3). Only lifts with argument in $[0,\sum a_i]$ contribute to (2).

### When all the masses are equal

The values of $c\cdot w$ run through every residue modulo $b$ by primitivity. Write $bs-C_-=q+u$ with integer $q$ and $0<u<1$. Here $u$ is irrational because $s$ is irrational. A uniform random point on $[0,a_i]$ can be written as an independent discrete uniform on $0,\ldots,a_i-1$ plus a uniform on $[0,1]$. It follows that the list of densities sampled in (2) is, up to cyclic translation, the circular convolution on $\mathbb Z/b\mathbb Z$ of the discrete sum law with the list

$$
r\longmapsto \sum_{\ell\in\mathbb Z} f_{\mathbf 1}(r+u+b\ell),
$$

where $\mathbf 1$ has as many entries as $a$. If $b\mid a_i$ for some $i$, that discrete uniform is already uniform modulo $b$. All slice masses are equal and sum to one.

Conversely, if no $a_i$ is divisible by $b$, the discrete factor at $\zeta=e(1/b)$ is nonzero. Each factor is a geometric sum $\sum_{k=0}^{a_i-1}\zeta^k/a_i$. We show the continuous factor $\sum_{k=0}^{m-1} f_{\mathbf1}(k+u)\zeta^k$ is also nonzero. Set $n=m-1$ and let $E_n(z,u)$ be this polynomial in $z$, multiplied by $n!$. By (3), as a power series,

$$
E_n(z,u)=(1-z)^{n+1}\sum_{k\ge0}(k+u)^n z^k .
$$

In particular $E_0=1$, and differentiating the series gives

$$
E_{n+1}=[u+(n+1-u)z]E_n+z(1-z)\partial_z E_n .
$$

For $0<u<1$ the constant and leading coefficients are positive by induction. At each root of $E_n$, the value of $E_{n+1}$ is $z(1-z)$ times the derivative of $E_n$. For $n\ge1$, if the $n$ roots are distinct and negative, these signs alternate. At the largest root the sign is negative, opposite to the sign at $0$. At the smallest root the sign is $(-1)^n$, opposite to the sign at negative infinity. There is one root in each intervening interval and one at each end, accounting for degree $n+1$. The base $E_1=u+(1-u)z$ has one negative root. Therefore for $b\ge3$ the nonreal number $\zeta$ cannot be a root.

For $b=2$, write $H_m(u)=\sum_{k=0}^{m-1}(-1)^k f_{\mathbf1}(k+u)$ with $m$ widths. Reflection about $m/2$ gives $H_m(1-u)=(-1)^{m-1}H_m(u)$. For $m\ge2$, continuity and the zero endpoint values of the density give $H_m(1)=-H_m(0)$ by reindexing. Differentiating a convolution with the uniform density gives $H'_m=2H_{m-1}$ in $(0,1)$. Starting with $H_1=1$ there, induction gives strict monotonicity and a unique zero at $1/2$ for even $m$. For odd $m\ge3$, the endpoints are zero and the derivative has strict opposite signs on the two halves, so the function has one strict sign throughout $(0,1)$. Thus $H_m(u)\ne0$ for irrational $u$. In every radix the sampled density has a nonzero nonconstant Fourier coefficient if none of the relation coefficients is divisible by $b$, ruling out uniformity.

For consecutive length $d+1$ the test is simply whether $b$ divides any $\binom di$. As another consequence, every binary quadratic in the family has uniform triples at *all* distinct offsets. The three primitive coefficients sum to zero, so at least one is even.

## 3. More than one relation

**Paper proof.** For consecutive length $L$, all characters with nonvanishing limiting mean have frequencies $h$ whose polynomial $H(Z)=\sum_{j<L}h_j Z^j$ is divisible by $(Z-1)^d$. Indeed its first $d$ derivatives at $1$ are the moments in the falling-factorial basis, equivalent to the condition in §1. Call a nonzero $h$ invisible to digit boxes when at least one nonzero $h_j$ is divisible by $b$. At such a frequency the Fourier coefficient of every digit box vanishes, because the integral of $e(h_j t)$ over a digit interval vanishes. The product approximations from §1 have the same coefficient zeros and use only finitely many frequencies. Consequently if every nonzero relation is invisible, the full length-$L$ digit law is uniform. More generally two probabilities with uniform coordinate marginals and matching character integrals on frequencies that are not invisible induce the same digit law. This follows by integrating the product approximations and taking their $L^1$ limit.

Let $b=p$ be prime, $d=p^a$ with $a\ge1$, and $L=d+1+r$ where $r\ge0$ and $2(r+1)\le d$. Every relation has $H=(Z-1)^d Q$ with integral $Q$ and $\deg Q\le r$, by monic division. Modulo $p$ the factor $(Z-1)^d$ becomes $Z^d-1$, by iterating the binomial theorem in characteristic $p$. Thus a relation without a nonzero multiple of $p$ among its coefficients must have support in the two bands $0,\ldots,r$ and $d,\ldots,d+r$. This has at most $2(r+1)\le d$ entries. A nonzero polynomial with at most $d$ monomials cannot vanish to order $d$ at $1$. Its coefficient vector would solve the Vandermonde system of its first moments on its support, and hence be zero. This proves $L$-normality for $L=d+\lfloor d/2\rfloor$ by taking $r=\lfloor d/2\rfloor-1$. For example, degrees $4$ in base $2$ and $9$ in base $3$ give orders at least $6$ and $13$, respectively.

The lower bound is attained by the binary quadratic example in §5 and by every ternary cubic below. It can be strict. For $p=2,d=4,L=7$, write $H=(Z-1)^4(A+BZ+CZ^2)$. A relation visible to digit boxes can have only zero or odd coefficients. The coefficient of $Z^3$ is even, so it must vanish, giving $3B=2(A+C)$ and making $B$ even. The coefficients of $Z$ and $Z^5$ are then even as well. Their vanishing gives $B=4A=4C$, which together with $3B=2(A+C)$ forces $A=B=C=0$. Every nonzero relation is therefore invisible, giving order at least $7$.

### Exact ternary order for real cubics

Let $P$ be any real cubic with irrational leading coefficient. For $X_3(P)$, order at least $4$ follows above. At length $5$, every relation has the form $(Z-1)^3(a+b_1Z)$. Its middle coefficient is $3(b_1-a)$. Relations with $a\ne b_1$ are invisible. Those with $a=b_1$ are multiples of

$$
c=(-1,2,0,-2,1).
$$

At $kc$, the phase relation has constant $2k\delta$ modulo one, since $c$ adds two adjacent third differences. The slice law for $c\cdot y=2\delta$ thus has matching character integrals on every frequency that is not invisible. It induces the whole length-$5$ digit law. Equivalently the digit at offset $2$ is independent uniform and the remaining four digits have law (2) from the primitive relation $(-1,2,-2,1)$. Its coefficients are all units modulo three. The nonuniformity argument for (2) applies to this four-coordinate slice, with irrational parameter $2\delta$, so length $5$ is never uniform.

As an explicit witness, take $\delta=1/\sqrt{2}$ and $P(n)=\delta n^3/6$. For the word $00000$ put $v=6\delta-3\in(1,2)$. The widths in (2) are $1,2,2,1$. The two lifts are $v,v+3$, and $f_a(v+3)=f_a(3-v)$ by reflection on $[0,6]$. Formula (3) on $(1,2)$ is $f_a(t)=(t^3-2(t-1)^3)/24$. Hence

$$
F_5(00000)=\frac{13-9v+3v^2}{1944}
          =\frac{121-162\delta}{1944}
          <\frac1{243}.
\tag{4}
$$

The last inequality follows from $\delta>113/162$, which holds by squaring the positive quantities.

## 4. Exact finite algorithm and a cutoff

**Paper proof.** Input consists of $b\ge2$, $d\ge1$ and the irreducible rational minimal polynomial of $\delta$ with a rational isolating interval in $[0,1]$. The polynomial must have degree at least two and the root must be unique in the interval. This representation can be provided directly, irrespective of the lower coefficients of $P$. The procedure outputs each requested word frequency as a rational polynomial in $\delta$ reduced modulo the minimal polynomial. An order query returns the largest uniform length and a word of the next length with nonuniform frequency.

1. For $L\le d$, use $b^{-L}$. Otherwise begin with the half-open intervals in (1) and ignore faces for the volume calculation. In the cube use one closed strip
   $k_j+w_j/b\le A_j\cdot x+B_j t\le k_j+(w_j+1)/b$ for each $j$, with real parameter $t$. Enumerate the integer lifts. One universal range is $\sum_i\min(0,A_{ji})\le k_j< B_j+\sum_i\max(0,A_{ji})$ for $0<t<1$, with $k_j=0$ for $j<d$. The stricter range used by the verifier compares the extrema of the linear form over the first $d$ digit box, using rational comparisons at $\delta$. Distinct lifted polytopes overlap only on null faces.
2. For each lift, enumerate all choices of $d$ linearly independent bounding hyperplanes. Solve each system over $\mathbb Q$ twice, for its constant and linear right sides. This gives a list of affine candidate vertices $v(t)$. A candidate is feasible at $\delta$ exactly when every affine slack there is nonnegative. Every vertex is found because the tight normals at an extreme point span $\mathbb R^d$. Otherwise the point could move in both directions orthogonal to those normals. Conversely, any feasible solution of $d$ independent tight equations is extreme. A nonempty bounded polytope is the convex hull of these points. To see this directly, move a feasible point in both directions along a vector orthogonal to its tight normals until each endpoint acquires a new independent tight equation. Express the point as a convex combination and repeat at higher ranks until reaching vertices.
3. Evaluate slack signs by comparing the isolated root with the rational zero of each nonconstant slack. A bisection keeping the sign change terminates for each such comparison because the root is irrational and simple. A rational open interval around $\delta$ remains on which the feasible vertices and their tight sets are unchanged. In the verifier a failed test for each rejected candidate suffices, and the final bisection interval is such a common interval. The polytope has zero volume if the vertex list is empty or some defining hyperplane contains every vertex. Otherwise the vertex barycenter satisfies all inequalities strictly and the polytope has full dimension.
4. In the full-dimensional case, faces are given by tight constraints. Within a face the maximal proper nonempty intersections of its vertex set with defining hyperplanes are precisely its facets. Indeed these inequalities describe the face in its affine span, and at the relative interior of a facet at least one must become tight without being tight everywhere on the face. Choose a vertex of the polytope, triangulate each facet omitting it by the same rule, and cone these simplices to the chosen vertex. Rays from the vertex meet the facets omitting it, except for lower-dimensional boundary cases, so the interiors of the cones are disjoint and they cover up to null sets. Use a fixed ordering of vertices throughout. The same decomposition works over the whole bisection interval because the tight incidences stay fixed. Each oriented simplex determinant is a rational polynomial in $t$ of degree at most $d$. It is nonzero throughout the interval by the cone construction, so its sign is constant there. The volume is therefore a rational polynomial of degree at most $d$, and $d+1$ rational volume evaluations in the interval recover it by interpolation. A rational volume evaluation sums absolute determinants divided by $d!$.
5. Sum the lift polynomials and reduce the result modulo the minimal polynomial. Equality to $b^{-L}$ is precisely equality of remainders, by irreducibility. For order, test successive lengths beginning at $d+1$ and stop at the first unequal word. Marginalizing a uniform longer law over its final coordinates gives a uniform shorter one, so the first failed length determines the exact order.

### Finite termination and an intrinsic limitation

For any real $t$, at length $L$ the underlying cube is cut by the hyperplanes $A_j\cdot x+B_jt=k/b$. There are at most $b\sum_i |A_{ji}|+1$ such hyperplanes per offset meeting the cube. Since $j<L$,

$$
\sum_i|A_{ji}|\le \sum_{k<d}2^k\binom jk
                \le (2^d-1)L^{d-1}.
$$

Thus there are at most $M=L+b(2^d-1)L^d$ hyperplanes. At most $\sum_{k=0}^d \binom Mk$ open regions result. Adding one hyperplane splits at most the number of regions induced on that hyperplane by the previous ones, so the bound follows by Pascal's recursion with initial bounds $1$ in dimension zero or with no hyperplanes. Each region gives at most one word and every positive-frequency word has a region, by (1).

For a bound on the number of words that occur at all, cube faces or cut hyperplanes can affect only starts with some $P(n+j)\in b^{-1}\mathbb Z$ for $0\le j<L$, including the first $d$ cube coordinates when $L\ge d$. There are at most $d$ indices $n$ with $P(n)\in\mathbb Q$. Otherwise interpolation at $d+1$ distinct integers would make every coefficient rational. Hence at most $dL$ starts can add words from the boundaries. For a uniform cutoff valid also at lengths $L<d$, the conclusion at those lengths follows directly from $b^L\le \sum_{k=0}^d\binom Mk$, since $M\ge bL$ and $\binom ML\ge b^L$ by choosing one element from each of $L$ blocks of size $b$.

Use the first power of two $L$ with

$$
b^L>\sum_{k=0}^d\binom Mk+dL
\tag{5}
$$

as the cutoff. Doubling terminates since for fixed $b,d$ the right side grows polynomially in $L$. There is an absent word by (5), so every member of this family is non-disjunctive and fails full normality, even though the normality orders are unbounded as $d$ grows. This is a limitation of coding a fixed-degree phase along consecutive integers. The finite procedure uses region volumes and exact equality, without taking empirical digit prefixes. The reference implementation enumerates lifts and words exhaustively, which can be expensive when $b$ or $d$ is large.

### Discrepancy

**Paper proof.** For a fixed level $L$, compute the maximal absolute interval discrepancy $G_L$ over pairs of boundaries of the $b^{-L}$ grid, using the limiting cylinder masses (1). This is the range of the cumulative grid mass minus the grid position, including $0$ and $1$. For the first $N$ orbit points the corresponding grid discrepancies converge to $G_L$ by the finitely many cylinder limits. The unrestricted discrepancy is bounded below by the grid discrepancy and above by that discrepancy plus $2b^{-L}$. For the upper bound, round interval endpoints outward to bound positive deviations and inward to bound negative ones. If the inward interval is empty, the interval length is at most $2b^{-L}$. The limsup and liminf of unrestricted discrepancy therefore differ by at most $2b^{-L}$ for each $L$. Their common value satisfies

$$
G_L\le D_\infty\le G_L+2b^{-L}.
$$

For algebraic $\delta$ this gives certified enclosures of arbitrary prescribed width. Exact signs of nonzero field elements used when taking grid minima and maxima follow by rational interval evaluation on a shrinking isolator, after testing for zero by polynomial reduction. In the explicit ternary cubic (4), the length-$5$ witness and length-$4$ uniformity give $(162\delta-113)/1944\le D_\infty\le 2/81$, with strictly positive lower bound.

## 5. Finite certificates and engine interface

**Finite certificate.** With $\delta=1/\sqrt{2}$ and $P(n)=\delta n^d/d!$, the verifier checks the following exact instances with the polytope algorithm. For each row the indicated all-zero word is the first witness in lexicographic order at the failed length. The cutoff is the value returned by (5).

- Base $2$, degree $1$. Order $1$, $F_2(00)=\delta-1/2$, cutoff $8$.
- Base $3$, degree $2$. Order $2$, $F_3(000)=\delta/2-23/72$, cutoff $16$.
- Base $2$, degree $2$. Order $3$, $F_4(0000)=13/6-3\delta$, cutoff $32$.
- Base $3$, degree $3$. Order $4$, with (4) as witness and cutoff $64$.

The verifier also cross-checks the rank-one slice formula against the geometric computation, tests all binary triples at offsets $(0,2,5)$ with relation $(3,-5,2)$ and checks two prime-power lower-bound instances of §3. For the binary quartic with the same $\delta$, it checks $F_5(00000)=1/32$ by both four-dimensional polytope volume and the independent slice formula. It verifies $G_2=3/2-2\delta$ in the binary linear example and $G_3=0$ in the binary quadratic example. It computes with integers and rational numbers only. The finite certificates concern exact algebraic values and divisibility. The transfer from those values to asymptotic laws follows from the paper proof.

The reference entry points are *Phase(minimal, lo, hi)* with ascending polynomial coefficients and an isolator, *word_frequency(radix, degree, word, phase)*, and *normality_order(radix, degree, phase)*. The search key can be serialized as the radix, degree, primitive integer minimal polynomial with positive leading coefficient, and rational root isolator. Different intervals identifying the same root describe the same law. The exact payload can store the order, first failing word, frequency remainder and cutoff. A geometry certificate can additionally retain feasible vertex formulas, an interval witnessing their slack tests, and simplex index lists for rational volume replay. The rank-one test is a separate inexpensive shortcut for the first candidate length. Exhaustive geometry remains available when that test returns uniformity.

## 6. Historical priority

- Polynomial equidistribution is due to Weyl (1916). The degree and irrationality argument in §1 is a self-contained proof of the required special case. [Weyl, *Über die Gleichverteilung von Zahlen mod. Eins*](https://zenodo.org/records/2425535)
- The digit family itself has explicit precedent. Adamczewski and Konieczny study the same monomial coding in base ten in Proposition 12.3, and their Theorem A bounds the subword complexity of the wider class of bracket words by a polynomial. Their §9 discusses effective semialgebraic representations, crediting Leibman. Non-disjunctivity already follows from the general complexity theorem. The cutoff here specializes that obstruction to an explicit bound used as an algorithmic stopping rule. Their undecidability results concern occurrence and related questions for general generalized-polynomial maps. This work treats a smaller class and limiting mass. [Adamczewski and Konieczny, *Bracket words*](https://doi.org/10.1090/tran/8906)
- The spline formula and real-rooted Euler–Frobenius polynomials are classical. Janson's Appendix A gives the recurrence and attributes the root property to Frobenius. The proof here uses that classical structure to resolve the nonvanishing at roots of unity required by the slice test. [Janson, *Euler–Frobenius numbers and rounding*](https://arxiv.org/abs/1305.3512)
- In degree one, rotation coding gives each word frequency as the length of a union of intervals. The Sturmian and Beatty-word literature provides classical comparisons for these block laws. The binary coding here has a fixed half-circle cut, so comparison with Sturmian rotation codings needs to account for the partition. [Morse and Hedlund, *Symbolic Dynamics II. Sturmian Trajectories*](https://doi.org/10.2307/2371441)
- Hofer and Ramaré study discrepancy of $\beta\lfloor n\alpha\rfloor$ modulo one. Mukhopadhyay, Ramaré and Viswanadham treat $\beta\lfloor\alpha p(n)\rfloor$ for polynomials $p$, with Diophantine hypotheses on the parameters. These results are leads to check for overlap. Here the digit is the residue of $\lfloor bP(n)\rfloor$ modulo $b$, and the criterion concerns joint laws at fixed offsets. [Hofer–Ramaré, 2016](https://doi.org/10.4064/aa8164-12-2015) · [Mukhopadhyay–Ramaré–Viswanadham, 2018](https://doi.org/10.1007/s00605-017-1119-x)
- Madritsch and Tichy use generalized-polynomial binary codings to bound the well-distribution measure along arithmetic progressions. Their floor constructions are a lead to check for overlap with the binary laws and discrepancy estimates here. [Madritsch–Tichy, arXiv:2509.19810](https://arxiv.org/abs/2509.19810)
- Davenport and Erdős use equidistribution in their normality proof for concatenated integer polynomial values. Concatenation produces blocks of increasing length, while the coding here takes one digit per input. [Davenport–Erdős, 1952](https://doi.org/10.4153/CJM-1952-005-3)

The targeted searches and the cited work identify the underlying family and tools as prior art. The specific contributions for priority review are the if-and-only-if divisibility criterion, its prime-power extension and ternary cubic classification, and the explicit finite algorithm for exact normality order with an algebraic phase. Priority for those statements is provisional. The general order algorithm assumes an algebraic phase. The divisibility criterion, prime-power bound and cubic classification hold for arbitrary irrational phases.

## 7. Lean-formalizable core lemmas

1. For distinct integer offsets, moment conditions up to order $d-1$ give the stated leading coefficient of the evaluation combination, and the primitive relation at $d+1$ offsets is given by Lagrange weights.
2. Newton's finite-difference expansion has integer rows $A_j$ of sum one, with coefficient $B_j$ on $\Delta^dP$.
3. Geometric-sum decay and the elementary shift-average bound imply character decay by induction on degree. Fejér approximation and the null-boundary argument transfer character limits to digit-box masses.
4. A primitive integer torus row can be completed to a unimodular matrix. Its uniform slice has character integrals supported on the relation line and uniform coordinate marginals when the relation has at least two nonzero entries.
5. The slice mass is the periodized box-sum density (2), computed by positive-part inclusion-exclusion (3). Extract the discrete and continuous factors of its finite Fourier transform.
6. The Euler–Frobenius recurrence gives strictly negative real roots by interlacing, with the separate parity and derivative induction excluding a zero at $-1$ for irrational offset.
7. A $b$-divisible nonzero coordinate kills a digit-box Fourier coefficient. In prime radix the Frobenius identity limits the support of a surviving relation, and the Vandermonde bound contradicts multiplicity $d$ when that support has size at most $d$.
8. Candidate vertex formulas and tight incidences are stable on rational chambers. Rational interpolation of simplex volumes, polynomial reduction and the region bound yield a terminating exact order decision. The finite arithmetic instances can be proved by reflecting the rational computations.
9. Grid cylinder convergence bounds interval discrepancy uniformly by one grid discrepancy plus two mesh lengths.
