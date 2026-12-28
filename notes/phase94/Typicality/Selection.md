# Selecting a point with both range bounds

**Phase 94 B3–B4 · Paper proof.** Base commit
954b0438fb6298dbc4b98f697540549ffdd8061d.
The [main theorem and examples](README.md) hold for a **single computable transcendental point** in any prescribed nonempty rational open interval, given a non-affine rational function over the rationals, or a nonempty finite list of them. The algorithm is uniform in the interval and the functions. One may instead supply the specific safe branch and rational segment of the single-map theorem. The selector computes an onset for each eligible rational image, and even for each fixed eligible tuple, given rational tolerance and positive rational rate error. It does not ask for a typical draw.

Sections 1–5 give a direct effective proof of the polynomial part of [A1 and A2](../../../docs/phase94-dispatch.md), in a form allowing localization. They do not require an unverified estimate from a parallel package. Sections 6–7 select the single-map witness. Section 8 treats several maps with one limit law.

## 1. A local Fourier estimate sufficient for boxes

Write $e(t)=\exp(2\pi i t)$. Let $z$ be a point of the $D$-torus, $D\ge1$. Sample $b^i z$ modulo one, $0\le i<N$. Test the absolute difference of empirical mass and volume on every half-open axis-parallel box in $[0,1)^D$, or just boxes anchored at zero for star. Denote the suprema by $D_N,D_N^\star$ with the arguments understood. Equality with the tolerance passes. For either test the instantaneous range is the largest initial segment of bases starting at 2 that passes, recorded by its last base (1 for the empty segment, infinity allowed). The persistent range is the infimum over lengths $M\ge N$ with the tolerance fixed. Use $B,B_{\rm star},P,P_{\rm star}$ respectively as in the [main note](README.md).

Let $\nu$ be a positive measure of mass at most one on this torus. It can be the image of a weighted source law. For a positive integer $K$ put

~~~math
 \mathcal H_K=\{h\in\mathbb Z^D:0<\|h\|_\infty\le K\}.
~~~

We use the bound

~~~math
 |\widehat\nu(\xi)|\le A t^{-\sigma}
 \quad\text{if }\xi=t(h+v)\in\mathbb Z^D,\quad
 h\in\mathcal H_K,\quad t\ge1,\quad \|v\|_\infty\le\kappa .
 \tag{1}
~~~

Here $A\ge1$, $\sigma>0$ and $0<\kappa\le1/2$ may be rational. Fourier coefficients integrate $e(-\xi\cdot z)$. For scalar polynomial decay with prefactor $C$, take $\kappa=1/2$, $A\ge\max(1,2^\sigma C)$, since $|\xi|\ge t/2$. For boxes we only need (1) for **one finite** $K$ determined by dimension, tolerance and rate error **before** localization. The neighborhood matters because products can involve many distinct directions.

Fix rational $0<\epsilon<1$, $\eta>0$. Let $I$ be the Bernoulli rate in the [statement](README.md). Choose rationals $r,R>1$ with

~~~math
 I(\epsilon)-\eta/2<\log r<I(\epsilon)<\log R<I(\epsilon)+\eta/2 .
~~~

All strict searches below dovetail candidate data and precision, accepting only certified strict inequalities. For definiteness use finite descriptions in order of length, then lexicographic order, testing the first $n$ to accuracy $2^{-n}$ at round $n$. Freeze the first success. Logarithms of positive arguments, exponentials and $I$ are computable by [GF-664, Rational searches](../../phase93/Effective/Selection.md). More explicitly, for $0<d<1$ the strictly convex $F(p)=D_{\rm KL}(p+d\Vert p)$ has its minimum in $(0,1-d)$ by [GF-663, §2](../../phase93/Frontier/README.md). Bracket by rational $l,u$ with $F'(l)<0<F'(u)$ and use $F(l)+(u-l)F'(l)\le I(d)\le F(l)$. Arbitrarily tight certificates exist. Use exact rational powers with integer exponents for floors and ceilings of growing base cutoffs. Bounds involving rational powers of positive rationals can also be compared by clearing exponents.

We will construct nonnegative continuous tests that are at least one on the indicated bad events. Coefficients, supremum bounds and moduli of continuity of each finite test are computable. We integrate the tests themselves, so no comparison at a discrepancy discontinuity is needed.

## 2. A finite grid and the lower range at large bases

Choose rational $0<d<\epsilon$, $\rho>0$ and $0<\delta<1$ and an integer $g\ge2$ with

~~~math
 \log r<(1-\delta)\rho,\qquad
 \rho<I(d),\qquad d+\delta+2D/g<\epsilon .
~~~

Continuity of $I$ allows these choices. Form the family of all boxes with corners on the $1/g$ grid, and their complements. Call the sets $G$ and their volumes $p$. A box with excess $>\epsilon$ can be enlarged to a grid box at volume cost at most $2D/g$. For a deficit, shrink the box and take its complement, with the same cost. This follows by bounding the removed or added slabs at each face, even if shrinking empties the box. Thus a failure gives a positive grid excess $>\epsilon-2D/g$ including when there are samples on the faces. In dimension one this is the circular-arc argument. Removing $s=\lfloor\delta N\rfloor$ initial samples lowers empirical mass by at most $s/N$ (write it as a convex combination). On the remaining $m=N-s$ samples there is excess $>d$ for some $G$ with $0<p<1-d$. Empty, full and $p+d\ge1$ cases cannot witness this strict excess. Keep just these admissible sets and write $J$ for their number.

For such $G$ put $u=p+d$, $T=u(1-p)/(p(1-u))>1$. Then

~~~math
 T^{-u}(1+(T-1)p)=\exp(-D_{\rm KL}(u\Vert p))\le e^{-I(d)} .
~~~

Choose rational $0<\gamma<d/2$ so the left side with $p$ replaced **only inside the last parenthesis** by $p+\gamma$ is $<e^{-\rho}$ for the finite list. Take a rational $z_0$ with $e^{-\rho}<z_0<1$ and $r z_0^{1-\delta}<1$.

For each $G$ compute a real trigonometric polynomial $U_G$ of coordinate degree at most $K$ with

~~~math
 0\le 1_G\le U_G\le2,\qquad \int U_G\,dz\le p+\gamma ,
~~~

where $dz$ denotes Haar probability. Here and below the order-$M$ Fejér kernel is $M^{-1}|\sum_{j=0}^{M-1}e(jt)|^2$. It has integral one, degree $M-1$ and is at most $1/(4M a^2)$ at circle distance at least $0<a<1/2$ from zero, by the geometric sum and $\sin(\pi a)\ge2a$. Take the closed $a$-neighborhood of $G$ in the torus sup metric, for rational $a$ with $4Da<\gamma/2$. The additional volume lies within the face strips of total volume at most $4Da$. Convolve its indicator with the product of $D$ such kernels, then add $\gamma/2$. For $D/(4Ma^2)<\gamma/2$ the missing kernel mass at any point of $G$ is at most $\gamma/2$. This proves all assertions. The neighborhood is a finite union of rational boxes up to boundaries, since $G$ is a union of grid cells. Integrate exponentials on the cut boxes for the coefficients. Choose $K\ge\max(1,M-1)$ common to all sets.

Define the polynomials and the test

~~~math
 Q_G=T^{-u}(1+(T-1)U_G),\qquad
 L_N(z)=\sum_{b=b_0}^{\lfloor r^N\rfloor}
          \sum_G\prod_{i=s}^{N-1} Q_G(b^i z).
~~~

Every factor is positive and at least $T^{1_G-u}$. Consequently $L_N\ge1$ if any tested base fails extreme discrepancy. The constant coefficient of $Q_G$ is at most $z_0$. Choose a common rational $C\ge1$ exceeding its Fourier coefficient absolute sum, for example by bounding each coefficient by the supremum and counting $(2K+1)^D$ terms.

Now apply (1). Choose $b_0>K+1$ so large that

~~~math
 K/(b_0-1)\le\kappa,\qquad rC b_0^{-\sigma\delta/2}<1 .
~~~

For a row of frequency vectors $h_i$ with $\|h_i\|_\infty\le K$, the lowest nonzero digit prevents $\sum h_i b^i=0$ by reduction modulo $b$ after division by the corresponding power. Moreover if the highest nonzero index is $j$, the sum is $b^j(h_j+v)$ with $\|v\|_\infty\le K/(b-1)$. It is also divisible coordinatewise by $b^s$. Thus (1) bounds each nonzero integral by $A b^{-\sigma s}$. For $N\ge2/\delta$ we have $s\ge\delta N/2$. Choose rational $\alpha<1$ above both $r z_0^{1-\delta}$ and $r C b_0^{-\sigma\delta/2}$. This gives

~~~math
 \int L_N\,d\nu\le J r^N(z_0^m+A C^m b_0^{-\sigma s})
                  \le J(1+A)\alpha^N .                    \tag{2}
~~~

This uses a fixed large threshold even at subexponential bases. A product of majorants is integrated by a finite Fourier expansion, with no independence hypothesis on orbit samples.

## 3. Small bases at square lengths

For $2\le b<b_0$, $h\in\mathcal H_K$, put $S_n(b,h)=n^{-1}\sum_{i<n}e(b^i h\cdot z)$. In the square expansion the off-diagonal with larger index $l$ uses $t=b^l-b^i\ge2^{l-1}$ and $v=0$ in (1). For rational $2^{-\sigma}<\omega<1$,

~~~math
 \int |S_n(b,h)|^2\,d\nu\le B_0/n,\qquad
 B_0=1+2A/(1-\omega)^2 ,
~~~

by summing $\sum_{l\ge1}l\omega^{l-1}$. Put $M_0=2(2K+1)^D$, $\theta=d/(4M_0)$ and use

~~~math
 Z_j=\theta^{-2}\sum_{2\le b<b_0}\sum_{h\in\mathcal H_K}
              |S_{j^2}(b,h)|^2,\qquad
 \int Z_j\,d\nu\le C_0/j^2,\quad
 C_0=\theta^{-2}b_0|\mathcal H_K|B_0 .                    \tag{3}
~~~

If $Z_j<1$, all those averages have modulus $<\theta$. Each $U_G$ has coefficient sum at most $M_0$, hence at length $j^2$ the empirical mass of $G$ is at most $p+\gamma+d/4$. For $j^2\le N<(j+1)^2$ the mass changes by at most $2(2j+1)/j^2$. Choose $j_0$ making this $<d/4$ thereafter. All the relevant grid excesses are then $<d$, ruling out extreme failure for every small base throughout that interval. Using squares for **all** lengths in the large-base test would lose the moving cutoff. Here only finitely many bases need interpolation.

## 4. A continuous upper test on one coordinate

Only the first coordinate $x=z_1$ is needed. Its star discrepancy is at most the box star discrepancy, since the other sides can be full. We adapt [GF-663, §§2–5](../../phase93/Resonance/README.md) with a positive fraction cut and use a squared deviation directly.

**Parameters and passing weight.** Choose rationals $p,\tau,u,a$ satisfying

~~~math
 0<p<p+\epsilon<\tau<1,\quad 0<2u<p,\quad v=p-2u,\quad
 1<a<R,\qquad D_{\rm KL}(\tau\Vert v)<\log a .
~~~

Start at a rational $p$ with $D_{\rm KL}(p+\epsilon\Vert p)<\log R$, then use continuity. Choose rational $\delta_+,k$ with $0<\delta_+<1$, $k>0$ and $(p+\epsilon)/(1-\delta_+)<\tau-k$. Choose rational $0<\zeta<1$ with $2\zeta^k<1/(2a)$. Convolve $1_{[u,p-u]}$ with the order-$(K_++1)$ Fejér kernel for integer $K_+\ge1$ such that $1/(4(K_++1)u^2)<\zeta$. The resulting function $\psi$ lies in $[0,1]$, has mean $v$, and is at most $\zeta$ outside $[0,p)$, including at $p$. Only the first axis is needed in (1) regardless of $K_+$.

In this section set $s=\lfloor\delta_+N\rfloor$, $m=N-s$, $H=\lceil R^N\rceil$. For each $H\le b<2H$ define $W_b$ as the probability of at least $\lceil\tau m\rceil$ successes in $m$ **auxiliary** independent trials with respective probabilities $\psi(b^i x)$, $s\le i<N$. In other words, sum the products of $\psi$ on success positions and $1-\psi$ on the rest over the qualifying subsets. This is a continuous trigonometric polynomial between zero and one. If the length-$N$ star test on $x$ passes then at most $(p+\epsilon)N<(\tau-k)m$ retained positions lie in $[0,p)$. Success of the trial event needs at least $km$ successes outside, so a union bound gives $W_b\le 2^m\zeta^{km}<(2a)^{-m}$.

Before substituting $b^i x$, the polynomial on $m$ independent circle variables has coordinate degree $\le K_+$, coefficient absolute sum $\le C_+^m$ for $C_+=2K_++1$ (each coefficient has modulus at most one), and constant coefficient

~~~math
 \mu=\Pr\{\mathrm{Bin}(m,v)\ge\lceil\tau m\rceil\}.
~~~

Here $\mu$ is a positive **rational number**, independent of $b$. To see $\mu\ge a^{-m}$ effectively, choose rational $\tau<\tau'<1$ with $D_{\rm KL}(\tau'\Vert v)<\log a$, and rational $1<a'<a$ with $D_{\rm KL}(\tau'\Vert v)<\log a'$. Require $1/m<\tau'-\tau$. For $y=\lceil\tau m\rceil/m$, the mass at $my$ under parameter $y$ is maximal by adjacent ratios, hence at least $1/(m+1)$. Changing to $v$ multiplies it by $\exp(-mD_{\rm KL}(y\Vert v))\ge (a')^{-m}$ by monotonicity above $v$. Require $(m+1)(a'/a)^m\le1$, starting past where its successive ratio is $<1$. This gives the claimed bound, in particular $W_b\le\mu/2$ on passage. All requirements persist as $m$ increases.

**Counting near pairs.** Require $s\ge2$, $s-1\ge\delta_+N/2$ and $H\ge 2(2K_++1)$. Center each polynomial at $\mu$. The zero row is removed, and no other row can sum to zero after substitution by the lowest-digit argument. Call $(b,c)$ near if some two nonzero rows have combined frequency of absolute value $<H^{s-1}$. With one row zero and the other nonzero this is impossible by divisibility. The all-zero pair has already been removed.

For nonzero rows write $i,j\in[s,N-1]$ for the highest indices and $U=u_1 b^i,V=u_2 c^j$ for the positive magnitudes of the leading terms, $1\le u_1,u_2\le K_+$. The two lower tails together have absolute value at most $K_+(b^i+c^j)/(H-1)$. Adding the residual $H^{s-1}$ costs at most another $(U+V)/H$. With $\lambda=(2K_++1)/H\le1/2$, equal leading signs are therefore impossible, and opposite signs require

~~~math
 |U-V|\le\lambda(U+V),\qquad
 |\log(U/V)|\le\log((1+\lambda)/(1-\lambda)).
~~~

Indeed both $U/V$ and $V/U$ are at most $(1+\lambda)/(1-\lambda)$. Integrating the derivative gives

~~~math
 \log\frac{1+\lambda}{1-\lambda}
 =\int_0^\lambda\frac{2\,dx}{1-x^2}
 \le\frac{2\lambda}{1-\lambda^2}\le\frac{8\lambda}{3}\le4\lambda .
~~~

For fixed $b,i,j,u_1,u_2$ this confines $\log c$ to width at most $8\lambda/j$, hence $c$ in the shell to width at most $16H\lambda$ since the derivative of the exponential there is at most $2H$. Thus there are at most $Q N^2$ near partners per $b$, counting the diagonal, with

~~~math
 Q=K_+^2(1+16(2K_++1)).
~~~

**Integral budget.** Set $E=A C_+^{2m} H^{-\sigma(s-1)}$. By (1) along the first axis, every far pair satisfies

~~~math
 \left|\int (W_b-\mu)(W_c-\mu)\,d\nu\right|\le E .
~~~

Indeed the coefficient sums multiply and all frequencies have magnitude at least $H^{s-1}$. Likewise $\int W_b\,d\nu\le\mu+E$ by the row bound for one base. For a near pair use $|W_c-\mu|\le1$ and $|W_b-\mu|\le W_b+\mu$, giving $2\mu+E$. This factor of $\mu$ is essential. The continuous nonnegative test

~~~math
 U_N(z)=\frac{4}{H^2\mu^2}
          \left(\sum_{H\le b<2H}(W_b-\mu)\right)^2
~~~

is at least one if **all** shell bases pass star. There are at most $HQN^2$ ordered near pairs and at most $H^2$ ordered far pairs. Charging $2\mu+E$ for each near pair and $E$ for each far pair gives

~~~math
 \int U_N\,d\nu\le\frac{4}{H^2\mu^2}
       \left(HQN^2(2\mu+E)+H^2E\right)
 =\frac{8QN^2}{H\mu}+\frac{4QN^2 E}{H\mu^2}+\frac{4E}{\mu^2}.
~~~

Require $C_+^2 H^{-\sigma\delta_+/2}\le1/(2a^2)$, which holds eventually with a computable threshold since $H$ grows. Then $E\le A(2a^2)^{-N}$ and $\mu\ge a^{-N}$. Thus $E/\mu^2\le A\,2^{-N}$ and $H\ge R^N$ gives

~~~math
 \int U_N\,d\nu\le 8Q N^2(a/R)^N+4AQ N^2(2R)^{-N}+4A\,2^{-N}. \tag{4}
~~~

For $s-1\ge\delta_+N/2$ it suffices to take $N\ge 4/\delta_+$, and $m=\lceil(1-\delta_+)N\rceil$ is nondecreasing. The entire estimate works for mass below one, with no need to compute or divide by the mass of a local restriction.

## 5. Tails, persistence and metric conclusion

For integer $L\ge2$ beyond all thresholds in (2)–(4), including $j_0$, put $t=a/R$, $\beta=1/(2R)$ and require $(1+1/L)^2t<1$. For $x=t$ or $\beta$ the successive ratios of $N^2x^N$ from $N=L$ on are bounded by $(1+1/L)^2x<1$, since $0<\beta<t$. Hence

~~~math
 \sum_{N\ge L}N^2x^N\le S_L(x),\qquad
 S_L(x)=\frac{L^2 x^L}{1-(1+1/L)^2x}.
~~~

The integral of

~~~math
 \sum_{N\ge L}(L_N+U_N)+\sum_{j\ge L}Z_j
~~~

is at most the computable rational

~~~math
 T(L)=\frac{J(1+A)\alpha^L}{1-\alpha}
 +8Q S_L(t)+4AQ S_L(\beta)
 +8A\,2^{-L}+\frac{C_0}{L-1}.                             \tag{5}
~~~

The two $S_L$ terms cover both near-pair contributions in (4). The last term uses integral comparison in (3). Each term tends effectively to zero. Require also $L>4/\eta$. Except on a null set, at most finitely many individual tests are at least one by integrability. If they are all below one from $L$ on, then for $N\ge L^2$ **every** range $\mathcal R$ obeys

~~~math
 \lfloor r^N\rfloor\le P\le\mathcal R\le B_{\rm star}<2\lceil R^N\rceil .
~~~

Indeed later lengths cover the same lower cutoff since $r>1$. One failing first-coordinate base in the shell already bounds instantaneous star. The rounding costs in normalized logarithms are at most $\log 2/N$ below and $\log 4/N$ above. Thus all errors from $I(\epsilon)$ are strictly below $\eta$. For the metric conclusion one may increase $L$ depending on the point. Intersect over rational $(\epsilon,\eta)$, and squeeze each real tolerance by rationals on both sides, using monotonicity and continuity of $I$.

This proves the scalar polynomial Fourier interface of A with no computability assumption on the law (choose rational relaxations of the constants, decreasing the exponent if needed). For a varying localization, first fix the rational data, hence $K$, then use the argument on each of countably many weighted measures satisfying (1). If their weights are positive on a cover up to a null set, the conclusion holds for the original law there. A weighted null set intersected with the positive-weight region is null by taking the union over weights $\ge 1/n$. No uniform constant over this cover is required.

## 6. Safe cylinders for one inverse branch

Use the fair Cantor law $\lambda$ on the code $y=\sum_{j\ge1}2B_j3^{-j}$ and $X=g(a+qy)$ as in [B1](README.md). Here $a,q$ are the branch data, unrelated to the shell parameter of §4. To find them, search rational closed subintervals strictly inside the requested open interval. Certify by rational interval arithmetic that $f$ has no pole and $|f'|,|f''|$ have positive lower bounds. Only finitely many points are forbidden since $f$ is non-affine. On small enough intervals around a regular point polynomial interval evaluation converges to its value, proving termination. Choose a nondegenerate rational segment strictly inside the interval of endpoint values. Decreasing branches cause only an order reversal. Invert rational targets by monotone bisection with exact rational equality checks. For computable arguments approximate by rational targets in the segment and use the known bound $1/\inf|f'|$ on the Lipschitz constant of $g$.

For every tuple $\mathbf R=(R_1,\ldots,R_D)$ passing the [symbolic test](README.md), and rational $\epsilon,\eta$ as above, compute the data of §2 through the degree $K$. Put

~~~math
 z(y)=\mathbf R(g(a+qy)),\qquad H_h(y)=h\cdot z(y).
~~~

Do not take fractional parts in derivative computations. Dovetail certificates for finite words $w$ of length $n$ and cylinder hulls $J_w=[u_w,u_w+3^{-n}]$ (left endpoint given by the partial ternary sum). On the **whole closed hull** demand that every component be pole-free, and for every $h\in\mathcal H_K$ certify positive lower bounds on $|H_h'|,|H_h''|$. Obtain rational upper bounds on the first two derivatives of all components too. For instance enclose the inverse of each endpoint by bisection and use rational interval evaluation of the derivative formulas in B1 on the resulting bracket, subdividing if necessary. All certificates are finite, with rational endpoints, precision, subdivisions and strict margins included. Reject failed finite checks and enumerate successes, allowing repetitions. Never wait for a specific hull to become safe. Outside a finite set of preimages of algebraic points, sufficiently small hulls work by continuity, the algebraic criterion and convergence of interval evaluation. Thus this search covers every transcendental code. It need not find one hull working for infinitely many expressions.

Taking rational $0<\kappa\le1/2$ small enough, the same first and second derivative lower bounds halved hold for all $H_{h+v}$ with $\|v\|_\infty\le\kappa$. Indeed a derivative changes by at most $\kappa$ times the sum of the respective component bounds. Let $c_0,D_0$ be a common positive lower and finite upper bound on the absolute second derivatives after this enlargement. On $J_w$ the conditional code has law $u_w+3^{-n}Y$ with $Y$ again fair. Use [GF-665, Decay](../../phase93/Images/Decay.md) for the real functions of $Y$ just obtained. With $c=3^{-2n}c_0$, $D'=3^{-2n}D_0$, it gives (1) with

~~~math
 \sigma=1/36,\qquad
 A=2\big(130(2+\lceil1/c\rceil)(2+\lceil27D'\rceil)+108D'\big).
~~~

The factor $2^{-n}$ for the unnormalized restriction can be discarded. This estimate controls the actual mixed frequencies of §2. Merely knowing a limiting rate separately on each integer ray would leave the perturbations $v$ uncontrolled.

For $L_N,U_N,Z_j$ use their compositions with $z$ on $J_w$, zero on the rest of the Cantor support. Extend continuously on the ambient interval by linear ramps from the endpoint values down to zero in the adjacent gaps, of widths $3^{-n}/2$, omitting exterior ramps at 0 or 1. Distinct generation-$n$ intervals have gaps at least $3^{-n}$. In particular, there is no evaluation of $z$ at a pole elsewhere. These extensions have the same integrals as the restricted tests. Bounds on derivative, frequency, coefficient sum, number of terms, ramp slope and products give computable moduli by the sum, product and composition rules. Sines and cosines of computable arguments can be evaluated by range reduction with a rational bound on the argument and convergent series with remainder bounds. Integrate continuous functions against $\lambda$ by averaging on the level-$n$ left endpoints with error given by the modulus at $3^{-n}$.

## 7. A selection with computable onsets

Here is the common step for this law and the finite-list law below. Use a computable atomless probability $\lambda$ on a compact rational interval, with computable continuous integrals. Enumerate localized rows $i\ge1$ fairly, including the tuple, rational pair and each successful local certificate. Use length then lexicographic order of verifiable descriptions, with the deterministic auxiliary parameter searches above. The finite-list case also has support rows. Write $L_N^{(i)},U_N^{(i)},Z_j^{(i)}$ for the extended tests of the row. In §8 they include the cutoff weight.

For each ordinary row compute strictly increasing integers $L(i,l)$, $l\ge1$, satisfying all §5 requirements and

~~~math
 T_i(L(i,l))\le 2^{-i-5}/l^2 .
~~~

For scalar and box rows alike, search above the previous integer using all five terms of (5) with the row's constants, including $4AQ S_L(1/(2R))$. Use the restricted law of §6 or the weighted limit law of §8 as appropriate. In column $l$ take the continuous nonnegative function

~~~math
 F_{il}=2^{i+5}\sum_{k=L(i,l)}^{L(i,l+1)-1}
       (L_k^{(i)}+U_k^{(i)}+Z_k^{(i)}) .
~~~

By nonnegativity $\int F_{il}\,d\lambda\le 2^{i+5}T_i(L(i,l))\le1/l^2$. This grouping uses square **indices** for $Z_k$ and actual lengths for the other two terms. It places every required index into a finite group. In particular it supplies an effective onset, whereas convergence of a sum of unscaled tests at the point alone would not locate its last large term.

For clarity we give the [GF-665 selection](../../phase93/Images/Selection.md) in this normalization. Enumerate the real algebraic numbers $\alpha_i$ with repetitions by isolating the real roots of the nonzero nonconstant integer polynomials. One can first remove repeated factors by gcd, recursively isolate derivative roots within a rational root bound, certify the signs at those distinct critical points by refinement, and bisect on the monotonic pieces, handling rational hits exactly. Use continuous tents $V_i$ centered at $\alpha_i$, of height four, searching dyadic radii and precision in parallel until $\int V_i\,d\lambda<2^{-i-2}$. Atomlessness gives termination even at the boundary. Put

~~~math
 \Phi=\sum_{i\ge1}V_i+\sum_{i\ge1}2^{-i-2}\sum_{l\ge1}F_{il}.
~~~

Its integral is at most $3/4$. The integral tail outside $i\le I_0,l\le J_0$ is at most $3\cdot2^{-I_0-2}+1/(4J_0)$ by integral comparison. The same bound works on every subinterval. Finite continuous terms times an interval indicator have computable integrals by sandwiching with rational linear ramps at the ends and refining until the gap is below the requested tolerance. Endpoints have zero mass. This also computes interval mass.

Starting on the whole interval, at step $n\ge1$ choose a child $D_n$ of the last retained interval satisfying

~~~math
 \int_{D_n}\Phi\,d\lambda<
 \left(1+\sum_{k=1}^n2^{-k}\right)\lambda(D_n).
~~~

Use the two closed ternary children for a Cantor cylinder, the two closed halves otherwise. They partition the mass up to null sets. Dovetail strict enclosure comparisons on both children, taking the left on simultaneous success. The previous strict inequality and additivity imply at least one success and positive mass there. This computes the nested point effectively. Every finite partial sum at that point is at most two, since a larger value would contradict the averages on all sufficiently small selected intervals by continuity. Thus $\Phi\le2$ there, excluding every $\alpha_i$ and giving $F_{il}\le2^{i+3}$ for every row and column.

In the Cantor case the selected code is transcendental and so is $X$, since otherwise $a+qY=f(X)$ would be algebraic. For a queried tuple and rational pair enumerate rows and match their words against the computed ternary choices. A match exists by §6. In §8 use a certified cutoff value $>1/2$ instead. At such a match every unweighted test in a group is strictly less than one, since a single value at least one would contribute at least $2^{i+4}$ to $F_{il}$. Return

~~~math
 N_0=L(i,1)^2 .
~~~

Section 5 proves the desired strict error bound for every $N\ge N_0$. All indices and onsets here are computable from finite input, without deciding membership in any infinite intersection. The continuous integrals are approximated anew at finite precision, never by evaluating the full potential at a trial point. For digits, refine enclosures of the nonconstant rational images until they avoid the relevant radix boundaries. Such images of a transcendental input are transcendental by clearing an algebraic equation. This is an algorithm without a useful time bound. Already $\log b$ of order $N$ makes $b^{N-1}$ have order $N^2$ bits in the shell. Orbit lengths count samples, not bits of input.

## 8. Several prescribed failures

Fix a nonempty finite list $f_1,\ldots,f_s$ of non-affine rational functions over $\mathbb Q$. Use [GF-665, Several](../../phase93/Images/Several.md). Its scalar localized decay already suffices for §§1–5 in dimension one on the original **limit** law. For the separate box conclusion we specify the scale choices to control whole neighborhoods of the finitely many leading directions. This can enlarge scales. No equality of the selected points or of the resulting laws with a previous implementation is assumed.

Choose one compact rational interval $J$ inside the requested interval with positive length, no poles and $|f_i'|,|f_i''|$ bounded away from zero simultaneously. The search of §6 works because the list is finite. Enumerate the following requirements independently of the densities.

* First include the scalar identity with weight one on $J$, using the phase $x$ itself.
* For each tuple with every nonzero integer combination outside **each** $E_{f_i}$ and every rational pair, use §2 to obtain $K$. Enumerate rational compact subintervals $J'\subset\mathrm{int}(J)$ of positive length with a rational piecewise linear cutoff $\chi$ between zero and one, vanishing at the ends, one on the middle third and linear on both sides, zero off $J'$. Certify absence of all component poles and strictly positive lower bounds for the absolute values of
  $S'= (h\cdot\mathbf R)'$ and $S'' f_i'-S'f_i''$ on $J'$ for $S=h\cdot\mathbf R$, every $h\in\mathcal H_K$ and every $i$. Use the same subdivision and finite certificate enumeration as in §6. By the derivative criterion only finitely many points per tuple and pair, all algebraic, need be omitted including the endpoints of $J$. Every other point is in the interior of some plateau by density of rational endpoints. As in §6 choose $\kappa>0$ rational, at most $1/2$, so that half the certified lower bounds still hold for every $S=(h+v)\cdot\mathbf R$, $\|v\|_\infty\le\kappa$. Use component bounds and linearity of both expressions in $S$. Retain common rational upper bounds for $|S'|,|S''|$ as well.

Start with $w_0=1/|J|$ on $J$. Cycle through the maps, writing $f$ for the current one. At stage $j$ take $L=3^{d_j}$ with $d_j$ strictly increasing and positive. Use the period-one function $p_L$ obtained from $L\psi(Lu)$ by periodization, for a nonnegative $C^2$ bump $\psi$ of integral one on $[1/4,3/4]$ supported there (take the normalized product of the cubed distances to the endpoints). Put

~~~math
 w_j=w_{j-1}p_L(L^8 f).
~~~

The density changes with $j$. Its derivative bounds need not stay bounded. For each of the first $j$ requirements choose the scale so that for **every** phase $S$ specified there, uniformly in real $t$,

~~~math
 \left|\int_{J'}\chi e(-tS)(w_j-w_{j-1})\,dx\right|
 \le 2^{-j-2}\max(1,|t|)^{-1/16}.                          \tag{6}
~~~

For the first requirement use $J'=J$. Here are the details ensuring that the scale search is effective even for the continuum of perturbed phases.

The mean of $p_L$ is one. Its coefficient sum off zero is at most $C L^2$ by twice integrating by parts, using $\|p_L''\|_1=L^2\|\psi''\|_1$ on one period and $\sum_{k\ne0}k^{-2}\le4$. Its supremum and derivative supremum are bounded by $CL$ and $CL^2$ respectively. The absolutely convergent Fourier series equals the function, for instance by Fejér approximation. Rational bounds for $C$ follow by polynomial arithmetic.

For the harmonic $k\ne0$ of $p_L-1$ set $u=f(x)$, $H=S\circ f^{-1}$ and $V=(\chi w_{j-1}/|f'|)\circ f^{-1}$, reordering limits if necessary. Then $|H'|\le M$, $M\ge1$, and $|H''|\ge c>0$ by the uniform bounds above, using $H''=(S''f'-S'f'')/(f')^3$. Let $A_0=\sup |V|+\int |V'|$. For phase $\phi=kL^8u-tH(u)$ put $T=|k|L^8$. On an interval with monotone $\phi'$ and $|\phi'|\ge h>0$, integration by parts bounds the integral by $4A_0/h$ using the variation of $1/\phi'$. For $|t|\le T/(2M)$ use $h=T/2$. Otherwise $|\phi''|\ge cT/(2M)$ with fixed sign. The interval $|\phi'|<\sqrt T$ has length at most $4M/(c\sqrt T)$. Bound there by the supremum and use $h=\sqrt T$ on at most two other pieces. Either way the bound is $(8+4M/c)A_0/\sqrt T$. Summing the series gives $C_j L^{-2}$.

For $|t|\ge1$ integrate instead against $e(-tS)$ in $x$. With $U=\chi(w_j-w_{j-1})$ the bound is

~~~math
 \frac{2\sup|U/S'|+|J'|\sup|(U/S')'|}{|t|}
 \le C_j L^{10}/|t| .
~~~

The derivative is taken piecewise. Interior boundary terms cancel by continuity. The exponent 10 pays for the derivative of the bump and the factor $L^8$. A single rational $C_j$ for both estimates and all first $j$ requirements is computable from the previous density and derivative bounds, the bump bounds and the recorded interval bounds. In particular the derivative bound for $V$ uses one extra division by $\inf |f'|$. Bound integrals by length times supremum. No optimization over directions, $L$ or frequencies is required. Although $C_j$ can grow, it is fixed before choosing $d_j$. Below $|t|=L^{16}$ the first bound multiplied by $\max(1,|t|)^{1/16}$ costs at most $C_j/L$, and above it the second costs at most $C_j/L^5$. Choose $d_j$ so $C_j/L\le2^{-j-2}$. This proves (6) on the entire frequency axis.

The first requirement keeps masses between $3/4$ and $5/4$, and makes every real-frequency Fourier integral Cauchy with a computable geometric tail. Compactness gives a weak limit $\lambda_0$, unique because a continuous function on $J$ extends periodically across a gap of length one by linear interpolation and can then be uniformly approximated by Fejér polynomials on that period. This also computes its integral. Use the modulus on a small neighborhood and the kernel bound of §2 on its complement after rescaling the period. The polynomial coefficients and integrals against any fixed finite density are computable by quadrature with moduli. The first requirement gives power decay by adding (6) to the elementary $O(1/|t|)$ bound for $w_0$. Thus there are no atoms, since the average of $\widehat\lambda_0(t)e(tx)$ on $[-T,T]$ tends both to zero by decay and to the point mass at $x$ by bounded convergence. Normalize to the computable probability $\lambda=\lambda_0/\lambda_0(J)$.

For requirement $i$, the initial term with $\chi w_{i-1}$ has bound $B_i/|t|$ for $|t|\ge1$ by the same integration by parts, with a computable common $B_i$ across its phases. The integrand extends continuously by zero off $J'$ where needed. Summing (6) from $i$ and dividing by the mass gives (1) for the image of $\chi\lambda$ under $\mathbf R$, with $\sigma=1/16$ and $A=2(B_i+1)$. Thus §§1–5 apply to **one fixed law** on every length, regardless of the stage at which a requirement entered. For selection extend each test times $\chi$ by zero. The tests are bounded for each finite index and have computable moduli by the recorded derivative bounds and cutoff slopes. The positive plateaus give both a countable metric cover and a terminating search for a weight $>1/2$ at the selected point, using parallel strict comparisons.

Finally each stage forces a closed support condition

~~~math
 L^8 f(x)\in\mathbb Z+[1/(4L),3/(4L)] .
~~~

Every later density obeys it, hence so does the limit almost everywhere. Include a row for each stage in §7 with every column equal to the continuous distance of $L^8 f(x)$ to this periodic set. The integral is zero, so these rows meet the budget. Repetition and finiteness of $\Phi$ force distance zero at the selected point for every stage. In particular ternary places $8d_j+1$ through $9d_j$ of $f(x)$ are all zero. Along the infinitely many stages for each map, simple normality would give $d_j/3+o(d_j)$ zeros there by subtracting prefix counts. This contradiction proves base-three failure, and rational affine invariance gives the entire union. The countably many closed conditions also hold simultaneously almost surely. This completes both constructions.

## Evidence and checks

The [main note](README.md) gives the complete prior-art comparison, including primary texts. Here are the dependencies specific to the algorithm. The [finite verifier](verify.py) checks selected algebra, localization, near-pair counts and budget arithmetic. It does not execute the infinite selection or certify the Fourier estimates. The first unjustified shortcut would be to choose a computable point from a full-measure set without the effective tails and conditional integrals. Even deleting every computable point leaves full mass for an atomless law. No oracle, complexity bound, formal verification or independent human peer review is implicit here.

| Earlier work | Role in this proof |
| --- | --- |
| [GF-663](../../phase93/Resonance/README.md) and [GF-664](../../phase93/Effective/Selection.md) | Auxiliary trials and rational searches. Equations (2)–(5) give the continuous integrable tests needed on singular laws. |
| [GF-665](../../phase93/Images/Selection.md) and [its several-map construction](../../phase93/Images/Several.md) | The conditional integral selector and changing densities. The new grouping gives rate onsets, and (6) includes the perturbed directions. |
| [Manai §4.1](https://arxiv.org/pdf/2609.24665v1) and [Temur, Theorem 1 and §§2–4](https://doi.org/10.5281/zenodo.23031283) | Prior inverse-branch and computable reciprocal separations, respectively. Neither is an input to the estimates. |

For a decisive control, on the second branch $S=t^3$ has curvature numerator $6(t^2-t)=6y$ and hence no positive lower bound on the full hull. On cylinder 22 the verifier checks a neighborhood of every nonzero integer direction of sup norm at most two for $(t,t^3)$. This illustrates the order of quantifiers in §6.

In a fresh empty directory containing copies of [verify.py](verify.py) and [expected.txt](expected.txt), replay with

~~~sh
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

Require identical bytes to the expected transcript, zero exit and empty stderr. Replacing the expected path with the verifier itself must produce exit one.
