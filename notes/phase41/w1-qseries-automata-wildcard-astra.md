# Finite orders of normality and joint word laws for quadratic theta series

## §8 research header — Phase 41, Wave I, Track Q

- **Exact mathematical target.** Compute the limiting frequency of every overlapping base-$b$ word in a rationally scaled integral quadratic-exponent series, decide each order of normality, and compute simultaneous word laws at the same radix.
- **Established inputs.** GF-04 treats Euler lacunarity, GF-16 the Euler scaling automaton, GF-20 oriented Euler word laws, and GF-238 Euler derivative scalings. The triangular alternating sum already occurs in Phase 20 Theorem E. The new classifications concern all words, including denominator dependence. [Registry](../../docs/registry/GF.toml) · [Phase 20](../phase20/euler-product.md) · [Phase 40 derivative examples](../phase40/w1-euler-modular-astra.md) · [Phase 40 general Euler algorithm, §4](../phase40/w3-cross-track-exploitation-astra.md)
- **Current decisive obstruction.** The grid point zero can generate two different words. For two series, even independent quadratic phases share the clock that rotates both residue grids.
- **Proposed method.** Record the normalized partial sum modulo the denominator and the next nonzero sign. Average over the quadratic index and then over the digit clock. For two series use their joint square-root phases.
- **Independent alternative.** Enclose the complete values by signed rational intervals, recover the common prefix of the two endpoints, and count overlapping words directly.
- **Weakest sufficient new theorem.** Outside a density-zero set, the word starting at shift $t$ is a function of one periodic row, the position within that row type, and $t$ modulo a fixed integer. The joint version needs the limiting overlap of the two row types on each clock class.
- **Evidence classification.** **Paper proof** in §§1–5. **External input** for classical series identifications and the finite-state block-entropy characterization. **Finite certificate** in §6. **Open** scope in §7. No new Lean declaration. Cross-model review is not independent human peer review.

## 1. The residue and the side of approach

**Theorem 1 (Paper proof).** Let $Q(n)=An^2+Bn+C$ be integer-valued on the nonnegative integers, $A>0$. Let $c(n)$ be an **integer-valued quasipolynomial**, i.e. a polynomial on each class of a finite period, with finitely many initial exceptions allowed. This includes integral periodic and polynomial-times-periodic coefficients. Fix integers $b\ge2$, $d\ge1$, $(b,d)=1$. Put

$$
Y=d^{-1}\sum_{n\ge0}c(n)b^{-Q(n)},\qquad x=\{Y\}=Y-\lfloor Y\rfloor .
$$

The following finite procedure gives every word frequency, the limit of extreme interval discrepancy, and every finite normality order. Both finite-state dimension and finite-state strong dimension in base $b$ are zero.

1. Write $o=\mathrm{ord}_d(b)$, using $o=1$ for $d=1$. Start at an index $n_0$ after which $Q$ increases and the signs on each polynomial class have stabilized. Incorporate **all** earlier terms in the initial head. The normalized head after index $n$ is $H_n=\sum_{i\le n}c(i)b^{-Q(i)}\pmod d$, where negative powers use the inverse of $b$. Its increment is periodic from $n_0$ onward. Indeed integer-valued polynomials on a progression have rational coefficients by finite differences. Shifting the progression variable by a multiple of the cleared denominator times the desired modulus preserves the polynomial modulo that modulus. Apply this to $Q\bmod o$ and $c\bmod d$. A common period $P$ also records the next nonzero sign, skipping identically zero classes. If the head drift over $P$ indices is $h$, repeat the period $d/\gcd(h,d)$ times. This gives the exact eventual period $T$ in the sense of a valid period, possibly nonminimal.
2. Use all $T$ rows, including rows where $c(n)=0$. For each row and each $u=0,\ldots,o-1$, give weight $1/(To)$ to the site $v/d$ with $v=b^u H_n\bmod d$. If $v=0$ and the next nonzero sign is negative, put the weight at **1** instead. Denote the resulting probability on the closed interval by $\nu$. Equivalently, for each $u$ compute a conditional law $\nu_u$ with row weights $1/T$, then average the columns. If every class vanishes eventually, use the periodic orbit of the resulting rational and canonical terminating digits at zero.
3. For a word of length $L$ and radix value $m$, add the masses of the sites $s$ with
   $J_L(s)=\min(b^L-1,\lfloor b^L s\rfloor)=m$. This is the limiting overlapping word frequency. The number is $k$-normal (uniform words of length $k$) exactly when every entry of this finite histogram equals $b^{-k}$. Uniformity at $k$ implies it at every shorter length by summing over extensions.

**Proof.** At a shift $Q(n)\le t<Q(n+1)$ all completed terms after multiplication by $b^t/d$ have fractional part $(b^tH_n\bmod d)/d$, for all sufficiently large $n$. The next nonzero term dominates the rest in absolute value: its nonzero integer coefficient has magnitude at least one, the following gaps grow at least linearly and all coefficients are polynomially bounded. More explicitly, the terms $l$ indices after that term have exponent difference at least $c_0nl$ for some $c_0>0$, so their relative absolute sum is bounded by a polynomial in $n$ times a geometrically decaying factor. Away from the last $K\log(n+2)$ shifts of each row, the scaled omitted tail is smaller than $1/(2db^L)$ for $K$ sufficiently large. Nonzero grid sites have distance at least $1/(db^L)$ from every cylinder boundary, by coprimality. At zero the sign rule selects the correct endpoint. The same argument with an arbitrarily small tolerance shows density-one approximation of the actual orbit by the assigned sites.

The gap in row $n$ is $2An+A+B$. Summing this affine function over a fixed row class gives asymptotic share $1/T$. Within each gap the clock classes have counts differing by at most one. Through shift $N$ the incomplete last gap costs $O(\sqrt N)$ shifts and all edge exclusions cost $O(\sqrt N\log(2N))$. This proves convergence for *every* prefix length and gives word-frequency error $O_{F,b,d,L}(\log(2N)/\sqrt N)$. If the support is infinite, $Y$ is irrational: at $t=Q(n)$ the scaled tail is nonzero and tends to zero, while a rational $Y$ would force that difference from the rational head onto a single fixed denominator grid. Thus the sign of a nonzero infinite series can also be decided by successively shrinking rational tail bounds. The same rule gives the digits of $x=\{Y\}$ for either sign, since $\{b^t x\}=\{b^tY\}$. To obtain the digits of the absolute value when $Y<0$ is irrational, complement each digit and reflect its site law by $s\mapsto1-s$.

There are at most $d+1$ positive-frequency words of **any** fixed length. Sampling disjoint length-$L$ blocks still puts total frequency $o(1)$ on the other words, since their starts have density zero even after restriction to multiples of $L$. The limiting upper block entropy is at most $\log(d+1)$. Divide by $L\log b$ and let $L$ tend to infinity to obtain both dimension assertions. Bourke, Hitchcock and Vinodchandran give the aligned block-entropy characterization for binary strings in Theorems 5.4 and 5.10. Its standard extension to a $b$-letter alphabet uses the same Huffman coding and Ziv–Lempel arguments, with normalization by $\log b$ per input symbol. [Bourke, Hitchcock and Vinodchandran](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf)

**Coefficient scope.** Rational quasipolynomials of bounded denominator reduce to the integral case by clearing denominators, factoring off the primes dividing $b$ from the resulting denominator and absorbing them with a radix shift and integer multiplier. A finite shift preserves all the marginal conclusions. Arbitrary **real** periodic coefficients invalidate the proposed universal theorem. For example choose a base-$b$ normal $z\in(0,1)$ and set every $c(n)=z/\sum_{i\ge0}b^{-i^2}$. Then $F(1/b)=z$. A bound on absolute coefficient growth alone supplies no residue automaton.

**Extreme discrepancy.** Merge the two endpoint masses at residue zero to obtain weights $w_i$ on $\mathbb Z/d$. For $D_N$ the supremum of the absolute difference between empirical mass and length over half-open intervals for shifts $0\le t<N$,

$$
\lim_{N\to\infty}D_N=
\max_{0\le i<d,\ 1\le h\le d}
\left(\sum_{j=0}^{h-1}w_{i+j\bmod d}-(h-1)/d\right).
$$

Complementation converts a deficit on an interval to excess on the complementary circle arc, so absolute interval discrepancy equals maximum arc excess. Expanding an arc by $\epsilon$ on each side captures all its assigned grid points except $o(N)$ orbit errors. Conversely a thickening of a shortest arc through consecutive sites captures their full asymptotic mass. Let $\epsilon\downarrow0$. The same proof covers $d=1$.

## 2. Which false theta, and which sign?

**External input.** Use the two-variable false theta convention $\Psi(a,z)$ obtained from Ramanujan's bilateral $f(a,z)$ by subtracting its negative-index branch. Its nonnegative branch has monomial $a^{n(n+1)/2}z^{n(n-1)/2}$, and the branch subtracted for $n\ge1$ exchanges $a,z$. The same reference gives $\psi(q)=f(q,q^3)$ and $\phi(q)=f(q,q)$. [McLaughlin and Sills, Definition 2.1 and §5](https://www.wcupa.edu/sciences-mathematics/mathematics/jMcLaughlin/documents/RamSlatJuly25.pdf) · [Berndt–Bhargava–Garvan on $\psi$](https://qseries.org/fgarvan/papers/alternativebases.pdf)

**Paper proof.** Set $T_n=n(n+1)/2$ and $P_n^\pm=n(3n\pm1)/2$. Substituting in those monomials gives the following identities. In the pentagonal formulas the plus branch starts at zero and the minus branch at one.

- $\Psi(q^3,q)=\sum_{n\ge0}(-1)^n q^{T_n}$. The two exponents are $T_{2n}$ and $T_{2n-1}$.
- $U=\Psi(q^2,q)=\sum q^{P_n^+}-\sum q^{P_n^-}$. With $m=6n+1$ or $6n-1$ the exponent is $(m^2-1)/24$. The signs at $m=1,5,7,11\bmod12$ are $(+,-,+,-)$.
- $V=\Psi(-q^2,-q)=\sum(-1)^n q^{P_n^+}-\sum(-1)^n q^{P_n^-}$. Its signs on the same classes are $(+,+,-,-)$ since the monomial sign before the branch subtraction is $(-1)^{n^2}$. This is the series with the sign list in the question.
- Euler's $E=f(-q^2,-q)$ **adds** the two alternating branches. Its signs are $(+,-,-,+)$, the Kronecker symbol $(12/m)$. Calling the sum with this symbol a false theta would classify Euler twice.

**Rogers–Fine form (Paper proof).** Since $P_n^++2n+1=P_{n+1}^-$, the two pentagonal branches give the left side of

$$
\sum_{n\ge0}q^{P_n^+}(1-q^{2n+1})
=\sum_{n\ge0}\frac{(-1)^nq^{T_n}}{(-q;q)_n}.
$$

For $|q|<1$, write $(\beta;q)_m=\prod_{i=0}^{m-1}(1-\beta q^i)$ and define

$$
F(x,\beta)=\sum_{m\ge0}\frac{(-1)^m x^m q^{m(m-1)/2}}{(\beta;q)_m},
\qquad |\beta|<1.
$$

Removing the constant term gives $F(x,\beta)=1-xF(xq,\beta q)/(1-\beta)$. Multiplying the coefficient of $y^m$ in $F(y,\beta q)$ by $1-\beta q^m$ cancels the contribution from $yF(yq,\beta q)$ for $m\ge1$. The constant is $1-\beta$, so $F(y,\beta q)+(y-\beta)F(yq,\beta q)=1-\beta$. Substituting $y=xq$ into the latter equality and using the former gives

$$
F(x,\beta)=1-x+\frac{x(xq-\beta)}{1-\beta}F(xq^2,\beta q).
$$

At $x=q^{2n+1}$ and $\beta=-q^{n+1}$ the multiplier simplifies to $q^{3n+2}$. Iterating from $(x,\beta)=(q,-q)$ gives the displayed identity: the first $n$ multipliers have product $q^{P_n^+}$, and the remaining $F$ tends to $1$, so the remainder vanishes.

For the historical attribution, George E. Andrews and Bruce C. Berndt, *Ramanujan's Lost Notebook, Part I*, Springer, 2005, §6.2, equation (6.2.48), p. 158, give the equivalent difference of pentagonal series. Section 9.4 records the signed pentagonal form at Entry 9.4.7, equation (9.4.14), from page 36 of the lost notebook. [Springer edition](https://link.springer.com/book/10.1007/0-387-28124-X)

**Classification for all $b,d,j$ (Paper proof).** Write $D=q\,d/dq$ and take $j\ge0$ **before** evaluation. For the three triangular or square series the rows are $(T_n,(-1)^n)$ for the triangular false theta, $(T_n,1)$ for $\psi$, and $(n^2,2(-1)^n)$ for $\phi(-q)$ with coefficient 1 at zero. Multiply every coefficient by its exponent to the power $j$, using $0^0=1$. For the Euler cube use $(T_n,(-1)^n(2n+1))$ by Jacobi's identity. Theorem 1 on these rows gives the entire classification.

For $U,V,E$, row $n$ has first $P_n^+$ and then $P_{n+1}^-$. Deposit with weights $2/3,1/3$ after the two respective updates, using the **following** sign each time. Indeed the two gaps are $2n+1,n+1$; the linear main terms give these weights in each periodic row class. The normalized increments, period translation, and boundary estimates are unchanged. A common starting period for all examples here is $\mathrm{lcm}(2d,2o)$ before the drift repetition. The square series' exceptional constant may equivalently be incorporated by starting with head $-1$ for $j=0$ and using $2(-1)^n$ even at zero. These formulas decide normality for arbitrary input integers without a search over digits.

For $d=1$, all the derivatives retain the following laws. Only $0^L$ and $(b-1)^L$ have possible positive mass. The latter mass is $1/2$ for the triangular false theta, $\phi(-q)$, $V$, $E$ and $E^3$, zero for $\psi$, and $2/3$ for $U$. This follows by parity of the next index, and for $U$ by the length of the gap before the negative branch. Each discrepancy limit is 1. In binary the balanced examples are simply normal and fail order two. For $b>2$ every example already fails order one.

For $b=2,d=3,j=0$ the masses at $(0,1/3,2/3,1)$ in units of $1/24$ are respectively $(6,9,9,0)$ for the triangular false theta, $(12,6,6,0)$ for $\psi$, $(4,8,8,4)$ for $\phi(-q)$ and $V$, and $(2,7,7,8)$ for $U$. The corresponding discrepancies are $5/12,1/2,1/3,1/3,5/12$ in that listing. In particular both $\phi(-1/2)/3$ and $V(1/2)/3$ have exact binary normality order one. To reproduce the sums, take $u=0,1$, increment the head by $(-1)^e c$ modulo 3 at each exponent $e$, and use the row weights above. For example the triangular false theta has successive heads $1,2,1,0$ over four indices, with positive next sign at zero. Multiplication by $2^u$ exchanges the two nonzero sites in every second column. The four masses are also the two-bit frequencies in lexical order.

For **every positive derivative order** at $b=2,d=3$, it suffices to compute $j=1,2$, since the multiplier $e^j\bmod3$ depends only on the parity of positive $j$, and differentiation preserves the sign at each positive exponent. In units of $1/72$, in the same site order, the law for either parity is $(6,27,27,12)$ for the triangular false theta, $(36,18,18,0)$ for $\psi$, and $(12,24,24,12)$ for $\phi(-q)$. For odd $j$ it is $(6,25,25,16)$ for $U$ and $(14,23,23,12)$ for $V$. For even positive $j$ both pentagonal functions give $(10,27,27,8)$. These numerators result by summing the two clock columns after stepping the stated coefficient rows with initial period 12 and applying the drift rule. In particular **all** $D^j\phi(-q)|_{q=1/2}/3$ have exact order one and discrepancy $1/3$, while the simply normal $V(1/2)/3$ loses simple normality at every positive derivative order.

## 3. No universal finite normality order

**Theorem 2 (Paper proof).** A fixed integral series divided by a denominator $d$ coprime to $b$ in Theorem 1 can have order $k$ only if $b^k\le d+1$. For a noncoprime denominator, apply the bound to its coprime part after the radix shift of Theorem 1. The smallest possible coprime denominator at order $k$ in this class is exactly $d=b^k-1$. Even among rational scalings of dilations of one classical Jacobi theta function, every positive integer occurs as the exact order of normality.

*Proof of the sharp denominator.* The $b^k$ equal masses must each be positive. Theorem 1 supplies at most $d+1$ sites. Conversely set $d=b^k-1$, $o=\mathrm{ord}_d(b)$ with the usual convention at 1, and use $Q(n)=on^2$. In each period of $d+1$ coefficients take $-d$ followed by $d$ copies of $+1$. All exponents vanish modulo $o$. The successive normalized heads in each period are $0,1,\ldots,d-1,0$. The two zero heads face opposite signs. Each clock permutes the interior residues and fixes the two oriented endpoints, so every site has mass $1/(d+1)$. As $\lfloor (d+1)i/d\rfloor=i$ for $0\le i<d$, every length-$k$ word has exactly this mass. The support bound rules out order $k+1$.

*Classical construction.* Choose a cyclic base-$b$ de Bruijn word of order $k$, length $M=b^k$, encoded as the $M$-digit integer $a$ including leading zeros. Such a cycle is obtained by following an Euler tour of the directed length-$(k-1)$ overlap graph: its edges are the length-$k$ words, each vertex has equal in- and out-degree, and successive appended digits connect any two vertices. Put $d=b^M-1$. Consider

$$
Y_k=\frac{a}{d}\,\phi(-b^{-M})
    =\frac{a}{d}\left(1+2\sum_{n\ge1}(-1)^n b^{-Mn^2}\right).
$$

At every square jump the normalized head is $a(-1)^n\bmod d$ since $b^M=1\bmod d$. Away from its edges each gap follows the periodic expansion of $a/d$ or its digitwise complement. Each orbit separately gives every length-$k$ word once per period. Neither periodic string contains $0^{k+1}$: a run of that length would repeat $0^k$ at consecutive positions, and the same argument applies to the complementary digit. Thus $Y_k$ has exact order $k$ and zero finite-state dimension. The gap lengths $M(2n+1)$ give each sign half of the limiting time. Cancelling a common factor in $a/d$ leaves the value unchanged. This construction varies the rational scalar and the dilation with the desired order.

In particular $\phi(-2^{-4})/5$ uses the repeating word $0011$ ($3/15=1/5$). All four two-bit words have frequency $1/4$. The three-bit words $000,010,101,111$ have frequency zero and each other three-bit word has frequency $1/4$. The discrepancy is $2/5$ by the four equally weighted sites $\{1,2,3,4\}/5$. An order-three example is $23\phi(-2^{-8})/255$ from $00010111$. These are series at the same binary radix via $q\mapsto q^M$.

## 4. Simultaneous shifts of two series

**Theorem 3 (Paper proof).** For each coordinate $i=1,2$ suppose one large row consists of finitely many ordered jumps $e_{i,h}(n)=A_i n^2+B_{i,h}n+C_{i,h}$, of the types above, with fixed order for all large $n$ and cyclically positive linear gap slopes. Use its full head period $T_i$ and $o_i=\mathrm{ord}_{d_i}(b)$. At a fixed clock $u\bmod O$, $O=\mathrm{lcm}(o_1,o_2)$, form two step functions on phase circles. The $h$th jump in row $n$ has leading boundary

$$
\sqrt{t/A_i}=n+B_{i,h}/(2A_i)+O(1/n).
$$

On the interval from that boundary offset to the next in the variable $\sqrt{t/A_i}\bmod T_i$, assign the oriented head after the jump using $b^uH_{i,h}(n)\bmod d_i$. Offsets are read cyclically, including the row increment at its end. If $\sqrt{A_1/A_2}$ is irrational, the joint site law is exactly

$$
\nu_{12}=O^{-1}\sum_{u=0}^{O-1}\nu_{1,u\bmod o_1}\otimes\nu_{2,u\bmod o_2}.
$$

If $\rho=\sqrt{A_1/A_2}$ is rational, average the two step functions along the **same line** on their phase circles. Put $v=\sqrt{t/A_1}$. Choose $H$ a positive multiple of $T_1$ with $\rho H$ a multiple of $T_2$. Cut $[0,H]$ at the phase boundaries of the first function of $v$ and the second function of $\rho v$. For each subinterval deposit its length divided by $HO$ at its pair of sites, for every $u$. Both cases give an exact finite law. Pushing it through $(J_L,J_{L'})$ gives simultaneous word frequencies, including unequal lengths.

*Proof.* On each progression $t=u\bmod O$, the normalized two-dimensional phase has characters $\exp(2\pi i\lambda\sqrt t)$ with $\lambda=m_1/(T_1\sqrt{A_1})+m_2/(T_2\sqrt{A_2})$. For $\lambda\ne0$ the sum through $N$ is $O_{\lambda,O}(\sqrt N)$: replacing the progression sum by its integral costs $O(1+\int_1^N t^{-1/2}\,dt)$ by the mean value estimate, and the integral after the substitution $t=s^2$ is $O(\sqrt N)$ by integration by parts. For irrational ratio only the constant character survives. Approximation by trigonometric polynomials gives uniform torus measure and hence independence of the row phases **conditional on $u$**. In the rational case the one-dimensional argument makes $v\bmod H$ uniform on the common interval. Step boundaries have measure zero on the relevant circle or torus, so the $O(1/n)$ boundary displacements and the two density-zero edge sets leave the joint limit unchanged. This argument never requires separation of jumps belonging to different series.

For any joint digit probabilities $p_{ij}$, the mutual information in bits is exactly $\sum_{p_{ij}>0}p_{ij}\log_2(p_{ij}/(p_{i*}p_{*j}))$. This concerns aligned digits or fixed words, as specified. For the orbit use **extreme rectangle discrepancy** with both endpoints free in each coordinate. Take boxes $B=[a,z]\times[c,e]$ with faces at oriented grid coordinates or 0 or 1, permitting coincident faces. Its limit is

$$
\max_B\max\big\{\nu_{12}(B)-|B|,\quad |B|-\nu_{12}(B^\circ)\big\},
$$

where the interior uses *strict inequalities on both axes*, even at 0 and 1. For the upper bound, pass to limits of the faces of extremizing empirical boxes. Density-one proximity puts their limiting upper mass at most at the closed-box mass, and lower mass at least at the open-box mass. For the reverse bounds expand or shrink by $\epsilon$, clipped to the unit square, and use density-one proximity, then send $\epsilon$ to zero. Closed-box excess can only improve by moving faces inward until they meet an included coordinate; open-box deficit can only improve by expanding faces until they meet an excluded coordinate or the domain boundary. Empty boxes cause no positive excess. This proves the finite formula.

## 5. Binary joint laws (Paper proof)

Each listed four-vector is in the order $00,01,10,11$, where the two digits come from **different** coordinates at the same shift. All values are evaluated at $q=1/2$ before taking the fractional part.

- $(E,\Psi(q^3,q))$ and $(E,E^3)$ both give $(1,1,1,1)/4$, zero mutual information and rectangle discrepancy 1. The leading coefficients are $3/2$ and $1/2$ and the next signs are balanced. For $(E,\theta_3)$ the vector is $(1,0,1,0)/2$, with the same discrepancy and zero mutual information. Here $\theta_3=1+2\sum_{n\ge1}q^{n^2}$ always approaches zero from the positive side. In each example a box approaching the open unit square has limiting deficit 1.
- $(\Psi(q^3,q),E^3)$ has the same triangular schedule and the same successive signs. Its vector is $(1,0,0,1)/2$, its mutual information is 1 bit and its discrepancy is 1.
- $(\Psi(q^3,q)/3,U/3)$ has vector $(2,3,1,2)/8$ and discrepancy $9/16$. At even and odd shifts the triangular conditional probabilities of a one are $1/4,1/2$, and the pentagonal ones are $1/2,3/4$. The phase ratio is irrational, but averaging the conditional products gives $p_{11}=1/4$ against $p_{1*}p_{*1}=15/64$. The exact mutual information is $\tfrac12\log_2(16/15)+\tfrac38\log_2(24/25)+\tfrac18\log_2(8/9)>0$ by strict relative entropy.
- $(DE/7,D(E^3)/7)$ has vector $(1,1,1,1)/4$, zero one-digit mutual information and discrepancy $55/147$. The finite sums for this example use $T$ obtained from the initial period 42, clock $u=0,1,2$, and first-power gap weights $2:1$ versus one cube gap. The reported discrepancies in the last two examples use the full oriented **site** distribution. They can be reproduced by enumerating all pairs of closed and open coordinate intervals in §4. The verifier gives the finite sums for both of them.

For a short arithmetic check on the two fractional discrepancies, the clock-zero oriented site vectors of $(DE/7,D(E^3)/7)$, indexed from 0 through 7, are $(17,8,14,24,24,14,8,17)/126$ and $(3,2,10,6,6,10,2,3)/42$. Those of $(\Psi(q^3,q)/3,U/3)$ are $(1,2,1,0)/4$ and $(1,5,2,4)/12$. Obtain later columns by doubling the interior residue indices modulo the denominator, keeping the endpoints fixed. Average the outer products of matching columns. For instance the open unit square has mass $(92/126)(36/42)=92/147$ in the first example and $(3/4)(7/12)=7/16$ in the second. These boxes realize the two limiting deficits. For verification of maximality, take all $0\le a\le z\le d$, $0\le c\le e\le d$, sum the matrix entries on the inclusive and strict index ranges, and compare both excesses from §4 using area $(z-a)(e-c)/d^2$. This uses respectively 1296 and 100 boxes.

## 6. Finite certificate and replay

Run **python -B scripts/phase41_qseries_automata_wildcard_astra.py** with assertions enabled. The self-contained verifier computes clocks and drifts, enumerates oriented sites and extremizing boxes, and checks the stated examples. Its AST audit reports zero floating-point or complex literals, true divisions and inexact calls. It allows only listed imports and call targets, including the integer-returning functions from math and three-argument modular powers. The mutual information formulas use symbolic logarithms. [Verifier](../../scripts/phase41_qseries_automata_wildcard_astra.py)

**Independent prefix check.** For each of eight series the verifier encloses 65,536 binary digits for $(j,d)=(0,1),(1,1),(0,3),(1,7)$ and 8,192 ternary digits for $(j,d)=(2,5)$. It also encloses 65,536 bits for each of the order-two and order-three dilated theta values. Direct summation uses the defining exponents or the mod-12 character, independently of the residue updates. With $K$ twice the requested digit count, coefficients after multiplication by $a>0$ are bounded by $4a(e+1)^{j+1}$ at exponent $e$. The geometric majorant from $e=K+1$ has successive ratios at most $3/4$. Adding and subtracting $16a(K+2)^{j+1}b^{-K}/d$ from the rational partial sum gives endpoints with identical requested prefixes. The verifier compares words through length three for the ordinary cases and at lengths $k$ and $k+1$ for the dilated examples of exact order $k.

The five $d=3$ derivative classifications each have two additional 65,536-bit enclosures, one for each parity. At the sharp-denominator bound the replay checks 32,768 digits for each of $(b,k)=(2,3),(3,2)$ using the periodic coefficients directly, with rescaled absolute tail at most $d/(b-1)$. Across the 50 ordinary and two dilated theta prefixes, it also compares the predicted word at **each of 2,384,413 individual interior positions** against the independently rounded digits. This checks the side of approach and the indexing within a gap. The maximum absolute histogram errors for the ordinary, dilated and sharp-denominator cases are $319/4095$, $64/32767$ and $311/43688$, respectively.

**Paired prefix measurements.** For each of the six pairs, the replay checks lengths one and two at the first 524,288 shifts, with nine extra certified digits per coordinate. For the two fractional rectangle discrepancies it rounds the ten-digit truncation of each shifted value to the nearest point of the grid $\{0,1/d,\ldots,1\}$, keeping both endpoints, and compares the resulting site-pair histogram to the exact law. Across the paired runs the maximum word-frequency error is $4861/524288$. The maximum site-pair error in the two rounded histograms is $219323/115605504$. The rounded open-square deficits are $193725/524288$ for $(DE/7,D(E^3)/7)$ and $295453/524288$ for $(\Psi(q^3,q)/3,U/3)$, and each equals its rounded rectangle discrepancy. These are finite measurements. The limiting frequencies and discrepancies follow from the proofs.

## 7. Open scope

**Open.** The varying-dilation construction settles the universal ceiling question. Whether denominator-only scalings of one fixed *undilated* triangular false theta at $1/2$ realize unbounded exact orders is a separate problem. The algorithm decides each specified denominator but gives no uniform answer to that question. The results here do not change a classical-constant benchmark status.
