# One computable point for all primitive-recursive orders

**Phase 95 B3 · Paper proof.** Given a nonempty rational open interval and one program computing a total array of candidate bases on positive inputs $(e,j)$, we can compute a transcendental $x$ in the interval. For **every injective row of valid bases**, every fixed real $0<\epsilon<1$ and each of the four first-failure indices below,

~~~math
\lim_{N\to\infty}\frac{\log J_{\mathcal L_e,x}(N,\epsilon)}N=I(\epsilon).
\tag{1}
~~~

The construction also supplies an onset for any specified repaired row, rational tolerance and positive rational rate error. We can include **all primitive-recursive orders**, all clocked polynomial-time orders and natural order in that same array. On this very point one unrestricted computable permutation gives limit zero for all four indices at every fixed tolerance. No point satisfying (1) for all primitive-recursive permutations can even have a primitive-recursive approximation of precision $2^{-n}$ as a function of $n$.

The array precedes the choice of point. The algorithm needs a promise of joint totality. It does not decide it. The simultaneous assertion extends to the **eligible joint tuples** of [C1](../../Hidden/README.md), preserving the prescribed base-three failures on the others. Sections 2–5 give the construction, §6 the diagonal argument and §7 the cost comparisons.

## 1. Indices, programs and repairs

Take a list of distinct integers $b_j\ge2$, starting at $j=1$. A permutation covers every such integer. At $b$ sample the coordinatewise fractional parts of $b^i z$, $0\le i<N$, using terminating expansions at endpoints. For dimension $D\ge1$ let $D_N$ be the supremum of the absolute difference of empirical mass and volume on half-open axis-parallel boxes in $[0,1)^D$. For $D_N^\star$ require the lower corner zero. Empty and full boxes have zero error. Equality passes, even for a limiting supremum. Take the least index satisfying each condition, with empty minimum and its logarithm infinite.

| Index | Failure at the trial base |
|---|---|
| Instantaneous extreme $J_{\rm E}$ | $D_N>\epsilon$ |
| Instantaneous star $J_{\rm S}$ | $D_N^\star>\epsilon$ |
| Persistent extreme $J_{\rm PE}$ | $D_M>\epsilon$ at some $M\ge N$ |
| Persistent star $J_{\rm PS}$ | $D_M^\star>\epsilon$ at some $M\ge N$ |

Both middle cases in the ordering by inclusion, $J_{\rm E},J_{\rm PS}$, lie between $J_{\rm PE}$ and $J_{\rm S}$. The passing prefix has length $J-1$, zero at first-trial failure. When $J$ is finite the winner $b_J$ can differ from the largest base tried. With natural logarithms put

~~~math
D(q\Vert p)=q\log(q/p)+(1-q)\log((1-q)/(1-p)),\qquad
I(d)=\inf_{0<p<1-d}D(p+d\Vert p).
~~~

The second derivative in $q$ is at least four and the minimum zero occurs at $p$, giving $I(d)\ge2d^2$. The cost is jointly convex by the second differential $(da-(a/b)db)^2/a$ of each term $a\log(a/b)$. Interpolation gives convexity and hence continuity of the finite infimum as a function of displacement. For rational $d$ the derivative along $q=p+d$ is
$\log((p+d)(1-p)/(p(1-p-d)))-d/(p(1-p))$.
It tends to negative infinity on the left and positive infinity on the right. Convexity is strict along this line by the same differential. For the cost $F$ bracket the minimum by rational $l<u$ with opposite strict derivative signs. The bounds $F(l)+(u-l)F'(l)$ and $F(l)$ converge together on tight brackets. This computes $I$ as in [GF-664](../../../phase93/Effective/Selection.md). Throughout, enumerate finite codes by length then lexicographically, testing the first $h$ candidates with outward enclosures to increasing precision at round $h$. Freeze a choice only on certified strict margins. Use convergent series with remainder bounds for elementary functions (for $\log v$ use twice the odd series at $(v-1)/(v+1)$ with geometric tail). Exact rational powers with integer exponents determine all rounded trial counts.

**Repair.** Decode malformed outputs as zero. Keep a candidate if at least two and absent from the **repaired** prefix. Otherwise emit the least unused integer at least two. At position $j$ this replacement is at most $j+1$ by counting. Induction proves totality, injectivity and agreement on every valid injective prefix. We prove (1) on all repaired rows. Repeating a single base forever without repair would give infinite indices eventually at an absolutely normal point. We promise neither surjectivity after repair nor an onset for the unrepaired defective sequence.

Interleave the supplied array with the following two arrays and the identity list $j+1$, retaining computable row numbers.

* Enumerate well-typed unary primitive-recursive syntax built from zero, successor and projections by composition and primitive recursion. Evaluation terminates by syntax induction and finite iteration. Each repaired row is primitive recursive by finite sequence coding, recursion on the prefix and bounded search. The joint interpreter is total computable. A primitive-recursive universal evaluator for raw syntax would contradict diagonal addition of one.
* Enumerate bit machines with clocks $c(1+n)^k$ for positive integers $c,k$, $n$ the binary input length. On timeout emit zero. All polynomial-time injections occur unchanged. Prefix simulation to $j$ costs polynomial time in **value** $j$ for each fixed clock, including comparisons and storage of all outputs. A running least-unused pointer advances at most $j$ times in total. This implementation reads $j$ outputs even on easy rows. It gives no polynomial bound in $n$ for random access to an arbitrary repaired row. The theorem needs only joint computability.

Any further uniformly computable family of total clocks works. No decision about arbitrary programs or infinite permutations occurs. In particular hard-wiring a target program into a machine does not exempt a resulting primitive-recursive function from the quantifier.

## 2. What the continuous tests require

We give a common proof for scalar and joint samples. Fix a rational-function tuple $\mathbf R$ over $\mathbb Q$ and put $z=\mathbf R(x)$ modulo one, evaluating before reduction. In the basic construction allow every tuple for which $1,R_1,\ldots,R_D$ are linearly independent over $\mathbb Q$. In the version with finitely many prescribed non-affine functions $f$, require independence of $1,f,R_1,\ldots,R_D$ **separately for each** $f$. These are finite coefficient rank tests after clearing denominators. The identity is eligible in both versions.

Use a computable atomless probability $\lambda$ on a closed rational interval inside the requested one. For each tuple and finite degree $K$ we will have countably many certified rational piecewise linear cutoffs $0\le\chi\le1$ supported away from poles. Their plateaus cover the transcendental points of the interior. For the image $\nu$ of $\chi\lambda$ under $\mathbf R$ we need rational $A\ge1,\sigma>0,0<\kappa\le1/2$ such that

~~~math
|\widehat\nu(t(h+v))|\le A t^{-\sigma},\quad
t\ge1,\quad h\in\mathcal H_K=\{h\in\mathbb Z^D:0<\|h\|_\infty\le K\},
\quad \|v\|_\infty\le\kappa . \tag{2}
~~~

Use only integral frequencies here, with characters $\exp(-2\pi i\,\xi\cdot z)$. Section 4 constructs the measures. No renormalization of $\chi\lambda$ is needed. For $z=x$ one can simply start with uniform measure on a rational interval and use integration of exponentials. The scalar metric theorem of [A](../../Index/README.md) also treats every circle probability with $T(H)=\sup_{|m|\ge H}|\widehat\mu(m)|\le\exp(-a\sqrt{\log H})$ eventually **for each** $a>0$. An unspecified decay onset and a noncomputable measure would not give an algorithm. We use (2) for the effective result.

Fix rational tolerance $\epsilon$ and rational error $\eta>0$. Find rational $r,R>1$ with

~~~math
 I(\epsilon)-\eta/2<\log r<I(\epsilon)<\log R<I(\epsilon)+\eta/2.
~~~

### Lower bound, including small bases

Choose positive rational $d,\delta,\rho$ and integer $g\ge2$ with
$d+\delta+2D/g<\epsilon$ and $\log r<(1-\delta)\rho<I(d)(1-\delta)$.
Extreme failure implies positive excess above $d+\delta$ on a grid box or its complement. Enlarge a positive witness outwards, or shrink a deficit witness before taking the complement, moving volume by at most $2D/g$ by face strips. These containments respect all ties. Discarding $s=\lfloor\delta N\rfloor$ initial points changes the average by at most $s/N$. The retained excess is above $d$ for some such set $G$ of volume $0<p<1-d$. Denote the number of admissible sets by $B$.

Put $q=p+d$, $T=q(1-p)/(p(1-q))$. Then $T^{-q}(1+(T-1)p)=e^{-D(q\Vert p)}<e^{-\rho}$. Choose rational $\gamma\in(0,d/2)$ so the inequality persists with $p+\gamma$ inside the parentheses only, for every set. Choose rational $z_0>e^{-\rho}$ with $r z_0^{1-\delta}<1$.

Construct a trigonometric majorant $1_G\le U_G\le2$ of mean at most $p+\gamma$. Enlarge by sup distance $a$ on the torus with $4Da<\gamma/2$, convolve with a product of Fejér kernels $M^{-1}|\sum_{l<M}e^{2\pi i l t}|^2$, and add $\gamma/2$. The added volume lies in face strips of measure at most $4Da$. The one-dimensional kernel has integral one and is at most $1/(4Ma^2)$ outside distance $a$ by the geometric sum. Take $D/(4Ma^2)<\gamma/2$. This covers even closed faces. All coefficients are computable by integrating over finite unions of rational rectangles. Fix common coordinate degree bound $K\ge1$ and rational coefficient absolute sum bound $C\ge1$ for

~~~math
 Q_G=T^{-q}(1+(T-1)U_G).
~~~

Each mean is below $z_0$. Each factor dominates $T^{1_G-q}$, so a retained witness makes the product exceed one. Now obtain (2) at this $K$. Choose $b_0>K+1$ with $K/(b_0-1)\le\kappa$ and $rC b_0^{-\sigma\delta/2}<1$. In list $e$ form

~~~math
 L_{e,N}=\sum_{\substack{j\le\lfloor r^N\rfloor\\b_j\ge b_0}}
 \sum_G\prod_{i=s}^{N-1} Q_G(b_j^i z).
~~~

A nonzero row with top vector $h_l$ has frequency $b^l(h_l+v)$ with $\|v\|_\infty\le K/(b-1)$ by summing lower powers. This controls mixed directions even for very large bases. Thus for $N\ge2/\delta$, choosing rational $\alpha<1$ above both $rz_0^{1-\delta}$ and $rC b_0^{-\sigma\delta/2}$,

~~~math
 \int L_{e,N}\,d\nu\le B r^N(z_0^{N-s}+A C^{N-s} b_0^{-\sigma s})
 \le B(1+A)\alpha^N . \tag{3}
~~~

Pay **once** per localized tuple and rational pair for all $2\le b<b_0$. Write $S_n(b,h)=n^{-1}\sum_{i<n}\exp(2\pi i b^i h\cdot z)$. For rational $2^{-\sigma}<\omega<1$, square expansion and $b^l-b^i\ge2^{l-1}$ for $i<l$ give $\int |S_n|^2\,d\nu\le(1+2A/(1-\omega)^2)/n$ by summing $l\omega^{l-1}$. Put $M_0=2(2K+1)^D$, $\theta=d/(4M_0)$ and

~~~math
 Z_k=\theta^{-2}\sum_{2\le b<b_0}\sum_{h\in\mathcal H_K}|S_{k^2}(b,h)|^2,\qquad
 \int Z_k\,d\nu\le C_0/k^2,\quad
 C_0=\theta^{-2}b_0|\mathcal H_K|(1+2A/(1-\omega)^2). \tag{4}
~~~

If $Z_k<1$, the empirical mass of $G$ at length $k^2$ is bounded by the empirical mean of $U_G$, at most $p+\gamma+M_0\theta$ by the coefficient bound. Up to the next square, the mass of $G$ changes by at most $2(2k+1)/k^2$ from its value at $k^2$. Require this below $d/4$ thereafter. Hence no full grid excess above $d$ is possible. This interpolation concerns only the fixed small bases.

## 3. Upper bound without a shell endpoint

Take $M=\lceil R^N\rceil$, $H=\lfloor M/2\rfloor$ and retain the $m$ bases at least $H$ in the first $M$ trials. At most $H-2$ are discarded for $H\ge2$, so $m\ge M/2$. We test the first coordinate only. Its star failure gives box star failure by using full sides elsewhere.

Choose positive rational $p,u,\tau,a$ with $0<2u<p$, $p+\epsilon<\tau<1$, $v=p-2u$, $1<a<R$ and $D(\tau\Vert v)<\log a$. These exist by continuity starting with a strict witness for the infimum below $\log R$. Choose rational $0<\delta_+<1$, $k>0$ with $(p+\epsilon)/(1-\delta_+)<\tau-k$ and rational $0<\zeta<1$ with $2\zeta^k<1/(2a)$. Convolve the indicator of $[u,p-u]$ with the Fejér kernel of order $K_++1$ where $1/(4(K_++1)u^2)<\zeta$. The result $\psi$ lies in $[0,1]$, has mean $v$, and is at most $\zeta$ outside $[0,p)$, including at $p$.

Here $s=\lfloor\delta_+N\rfloor$, $n=N-s$. Let $W_b$ be the probability of at least $\lceil\tau n\rceil$ successes in independent auxiliary trials of probabilities $\psi(b^i z_1)$ for $s\le i<N$. This is a finite sum over success patterns. Independence is used only for the auxiliary trials. On passage at most $(p+\epsilon)N<(\tau-k)n$ retained observations lie in $[0,p)$, so by a union bound $W_b\le 2^n\zeta^{kn}<(2a)^{-n}$. Time zero counts in the full discrepancy and is absent from this polynomial for large $N$.

On independent circle variables the polynomial has degree at most $K_+$ per variable, coefficient absolute sum at most $C_+^n$ with $C_+=2K_++1$ since it is bounded by one, and rational constant coefficient $\mu=\Pr(\mathrm{Bin}(n,v)\ge\lceil\tau n\rceil)$. Effectively $\mu\ge a^{-n}$ eventually. Choose $\tau<\tau'<1$, $1<a'<a$ with $D(\tau'\Vert v)<\log a'$. Require $1/n<\tau'-\tau$. At parameter $y=\lceil\tau n\rceil/n$ the mass at $ny$ is maximal by consecutive ratios, hence at least $1/(n+1)$. Changing parameter to $v$ multiplies by $e^{-nD(y\Vert v)}\ge(a')^{-n}$. Require $(n+1)(a'/a)^n\le1$ past the point where its successive ratio is below one. Then passage gives $W_b\le\mu/2$. Consequently the continuous nonnegative test

~~~math
 U_{e,N}=\frac{4}{m^2\mu^2}\left(\sum_{b\ {\rm retained}}(W_b-\mu)\right)^2
~~~

is at least one if every retained base passes star.

**Partner count.** Require $H\ge4K_++2$, $s-1\ge\delta_+N/2$ (take $N\ge4/\delta_+$). After substitution any nonzero scalar row has modulus at least $H^s$ by dividing by the lowest occupied power and reducing modulo the base. Centering removes exactly the zero row. Call two bases near when some two nonzero rows have sum of modulus below $H^{s-1}$. Orient them numerically $b\ge c$. For top exponents $i,j$ and leading magnitudes $l,w$ put $X=l b^i,Y=w c^j$. Lower powers cost at most $K_+(b^i+c^j)/(c-1)$ and the residual at most $(b^i+c^j)/(2c)$. The leading signs must oppose since $\xi=2K_+/(c-1)<1/2$. Thus $|X-Y|\le\xi(X+Y)$ and $\max(X,Y)/\min(X,Y)-1\le4\xi$. For $z'=(X/w)^{1/j}$, Bernoulli's inequality gives

~~~math
 j|z'-c|\le c\,4\xi\le16K_+ .
~~~

At fixed $b,i,j,l,w$ there are at most $1+32K_+$ integer partners. Hence at most $2Q mN^2$ ordered near pairs, diagonals included, for $Q=(1+32K_+)K_+^2$. This is [A §4](../../Index/README.md) with the actual smaller base in the tail denominator. There is no bound here on larger partners of a fixed small base.

On the first axis (2) applies with unit direction, regardless of $K_+$. The centered far integral has modulus at most $E=A C_+^{2n}H^{-\sigma(s-1)}$. The single mean is at most $\mu+E$, using mass at most one. Near products after centering cost at most $2\mu+E$ since $|W_c-\mu|\le1$. Charge $E$ on all pairs and $2\mu$ additionally on near pairs. Require $C_+^2H^{-\sigma\delta_+/2}\le1/(2a^2)$, so $E/\mu^2\le A2^{-N}$. This proves

~~~math
 \int U_{e,N}\,d\nu\le\frac{16Q N^2}{m\mu}+\frac{4E}{\mu^2}
 \le32Q N^2(a/R)^N+4A2^{-N}. \tag{5}
~~~

Every analytic threshold in (3)–(5) depends on the local data and rational margins alone. All eventual comparisons are monotone past the indicated bounds, using $n=\lceil(1-\delta_+)N\rceil$ and the sufficient bound on $N$ for $s-1$. In particular the prefix may contain arbitrarily large jumps.

## 4. Measures, poles and prescribed failures

Here are details of the localization and support construction from [GF-676 §§6–8](../../../phase94/Typicality/Selection.md) to specify the uniform inputs to (2). Choose a nondegenerate rational compact interval $J_0$ inside the requested interval, avoiding zero and all poles and zeros of $f',f''$ and poles of $f$ for the finite prescribed list. Rational interval subdivision succeeds since these exceptional sets are finite. Start with uniform density $w_0=1/|J_0|$ there.

For each eligible tuple and rational pair compute $K$ first. Enumerate closed rational subintervals strictly interior to $J_0$ with a linear cutoff on each outer third, one on the middle third and zero outside. Certify on the whole subinterval that the components have no poles and, for $S=h\cdot\mathbf R$, $h\in\mathcal H_K$,

~~~math
 |S'|>0,\qquad |S'' f'-S'f''|>0\quad\text{for every prescribed }f.
~~~

If the second expression vanished identically, $S'/f'$ would be constant, hence rational by evaluation at a regular rational argument. Integrating gives $S\in\mathbb Q+\mathbb Q f$, contrary to eligibility. Similarly $S$ is nonconstant. All exceptional points are algebraic. Enumerate finite interval certificates with rational subdivisions, positive lower margins and upper derivative bounds. Every transcendental interior point lies in some plateau. Linearity and component bounds supply a rational $\kappa$ keeping at least half the margins for $S=(h+v)\cdot\mathbf R$ in (2). Real derivatives are taken before reduction modulo one.

With no prescribed functions take $\lambda=w_0\,dx$. Integration by parts against $e^{-2\pi i t S}$ bounds the integral by
$(2\sup|U/S'|+|J_0|\sup|(U/S')'|)/t$
on the certified interval with $U=\chi w_0$, using piecewise derivatives. This gives computable (2) with $\sigma=1$. The rest of this section gives the optional simultaneous C1 construction.

**Changing densities.** For a nonempty finite list put the identity phase on all $J_0$ with weight one first, followed by the above requirements, independent of the lists of bases. At stage $j\ge1$ cycle through the prescribed functions, taking the current $f$. Let $\psi_0$ be the normalized product of cubed distances to the ends of $[1/4,3/4]$ there, zero elsewhere. For $L=3^{d_j}$ with strictly increasing positive $d_j$, periodize $L\psi_0(Lu)$ with period one to get $p_L$. Set

~~~math
 w_j=w_{j-1}p_L(L^8 f).
~~~

Choose the scale to give, for every phase of the first $j$ requirements and every real $t$,

~~~math
 \left|\int \chi e^{-2\pi i tS}(w_j-w_{j-1})\,dx\right|
 \le2^{-j-2}\max(1,|t|)^{-1/16}. \tag{6}
~~~

Indeed $p_L$ has mean one, supremum and derivative bounded by $CL,CL^2$, and off-zero Fourier absolute sum $\le CL^2$ by two integrations by parts and $\|p_L''\|_1=L^2\|\psi_0''\|_1$. Its absolutely convergent series represents it by Fejér approximation. At harmonic $k\ne0$ substitute $u=f(x)$, $H=S\circ f^{-1}$, $V=(\chi w_{j-1}/|f'|)\circ f^{-1}$. The derivative bounds give $|H'|\le M$, $M\ge1$, $|H''|\ge c>0$ by the numerator above divided by $(f')^3$, including the identity requirement. Write $T=|k|L^8$, $B=\sup|V|+\int |V'|$. For phase $kL^8u-tH$ with monotone derivative of modulus at least $h$, integration by parts costs at most $4B/h$ by variation of its reciprocal. If $|t|\le T/(2M)$ use $h=T/2$. Otherwise the second derivative has modulus at least $cT/(2M)$, so the region of derivative modulus below $\sqrt T$ has length at most $4M/(c\sqrt T)$. Bound directly there and integrate by parts on the two remaining pieces. The total is at most $(8+4M/c)B/\sqrt T$. Summing harmonics costs $C_j L^{-2}$.

A second bound for $|t|\ge1$ is $C_j L^{10}/|t|$ by the earlier integration by parts in $x$ with $U=\chi(w_j-w_{j-1})$. The factor $L^8$ from differentiation multiplies the derivative bound for $p_L$. A common rational $C_j$ is computed before choosing $L$, using the finite derivative bounds, the previous density and derivative bounds and interval lengths times suprema for variations. Piecewise integration cancels interior boundary terms. Splitting at $|t|=L^{16}$ gives (6) as soon as $C_j/L\le2^{-j-2}$.

Mass stays in $[3/4,5/4]$ by (6) at the identity. The same requirement gives a computable weak limit after normalization by the limiting mass. Indeed Fourier integrals at every real frequency have a geometric tail for the unnormalized measures. Extend a continuous test periodically over an extra gap of length one by linear interpolation and approximate uniformly by Fejér sums. The kernel tail bound of §2 and a modulus give an effective degree. Finite density integrals are computable by quadrature with derivative bounds. Compactness gives existence of a subsequential limit and this approximation proves uniqueness and computes all continuous integrals with supplied moduli. Decay at the identity follows from the uniform initial density and (6). Thus the limit $\lambda$ has no atoms, since averaging its Fourier transform times $e^{2\pi i tx}$ over $[-T,T]$ tends to the point mass at $x$ by bounded convergence and to zero by decay. At requirement $i$ the initial integral with $\chi w_{i-1}$ costs $B_i/|t|$ for $|t|\ge1$ as above. Summing (6) from $i$ and normalizing gives (2) with $\sigma=1/16$, $A=2(B_i+1)$ on this **one** law. The cutoff removes any need to evaluate at an exterior pole.

At each stage all subsequent measures, hence the limit, are supported on the closed condition

~~~math
 L^8 f(x)\in\mathbb Z+[1/(4L),3/(4L)]. \tag{7}
~~~

This forces ternary places $8d_j+1$ through $9d_j$ to be zero. Each function recurs infinitely often. Simple normality would give $d_j/3+o(d_j)$ zeros in those blocks by subtracting prefix counts, a contradiction.

## 5. Computing the point and onsets

Enumerate rows $i\ge1$ consisting of tuple, rational tolerance, rational slack and a successful cutoff certificate. Use a fair enumeration of finite certificates, allowing repetitions. All prior strict parameter searches terminate. For the common threshold $L\ge2$ require the conditions in §§2–3, $L>4/\eta$, and $(1+1/L)^2t<1$ for $t=a/R$. For that row the integral tails starting at $L$ are bounded by

~~~math
 T_{\rm small}(L)=\frac{C_0}{L-1},\qquad
 T_{\rm list}(L)=\frac{B(1+A)\alpha^L}{1-\alpha}
 +32Q\frac{L^2t^L}{1-(1+1/L)^2t}+8A\,2^{-L}.
~~~

Use integral comparison for (4) and successive ratios for (5). Choose $q_i=2^{-i-3}$. Find the first qualifying $L_i$ with $T_{\rm small}(L_i)\le q_i/2$, and for each list $e\ge1$ the first qualifying $L_{ie}$ with $T_{\rm list}(L_{ie})\le q_i2^{-e-1}$. These are rational searches. At each index from these starts include the following **unscaled** nonnegative continuous tests in a sum $P$.

* Include $\chi Z_k$ for $k\ge L_i$ just once, using length $k^2$.
* Include $\chi(L_{e,N}+U_{e,N})$ for $N\ge L_{ie}$. The functions use the row's tuple at $x$ and are extended by zero outside the certified subinterval.

The tests have computable upper bounds and moduli by the product rule, finite coefficients, bounds on the derivatives of the tuple, and cutoff slopes. Vanishing at the ends gives continuity across the extension. A fair traversal increases bounds on $i,e$ and offsets from the starts together. The integral of $P$ is at most $1/8$. Beyond row $h$ the omitted budget is $2^{-h-3}$, and beyond list $h$ within retained rows at most $2^{-h-1}\sum_{i\le h}q_i$. For finitely many retained rows and lists use the same $T$ formulas starting at the next unprocessed indices. This gives arbitrarily small rational errors even on restrictions to subintervals. Finite prefixes below the starts carry no asymptotic demand.

Enumerate all real algebraic numbers with repetitions by nonconstant integer polynomials, removing repeated factors by gcd, recursively isolating derivative roots and bisecting on monotone pieces inside a root bound. Signs at roots of the derivative of a square-free polynomial separate by refinement. Handle rational hits exactly. Center a continuous linear tent $V_i$ of height four at the $i$th number and search dyadic radii and precision until $\int V_i\,d\lambda<2^{-i-3}$. Atomlessness ensures termination. Put $\Phi=4P+\sum_i V_i$, so $\int\Phi\,d\lambda\le5/8$. Each finite continuous integral restricted to a rational interval is computable by bracketing its indicator with linear ramps, since endpoints have zero mass. Thus the displayed tails compute the restricted integral of $\Phi$ too.

Starting with $J_0$, bisect and retain a closed half $D'$ satisfying

~~~math
 \int_{D'}\Phi\,d\lambda<\lambda(D').
~~~

Dovetail both strict comparisons, taking the left on simultaneous success. Additivity up to null endpoints guarantees a successful half of positive mass. The nested intervals give a computable name by diameter. At the limit $x$, every finite partial sum is at most one, since otherwise continuity contradicts the inequality on sufficiently small halves. Thus $\Phi(x)\le1$, excluding every algebraic number. Also $x$ belongs to the support of $\lambda$ by positive mass in each retained interval, so every closed condition (7) holds there without a further exceptional-set search. Any nonconstant rational image is transcendental by clearing an algebraic equation. To compute any fixed finite radix prefix refine enclosures until the scaled value lies strictly between consecutive integers.

For a query, search matching certificates in parallel until $\chi(x)>1/2$ is certified. Transcendence excludes the rational endpoints of $J_0$, so $x\in\operatorname{int}(J_0)$ and the plateau cover guarantees termination. At that row every constituent unweighted test is below one because $4P(x)\le1$. Return

~~~math
 N_0=\max(L_i^2,L_{ie}).
~~~

For $N\ge N_0$ the small bases pass by (4) and every larger one in the first $\lfloor r^N\rfloor$ passes by (3). Every later length covers that same prefix because the row does not change. The upper test forces strict star failure now. Therefore

~~~math
 \lfloor r^N\rfloor<J_{\rm PE}\le J\le J_{\rm S}\le\lceil R^N\rceil .
~~~

This proves the strict error $<\eta$ since the upper rounding costs at most $(\log 2)/N$. For every real tolerance squeeze between rational neighbors using monotonicity and continuity of $I$. No onset uniform over rows or varying tolerances is claimed. Natural order implies joint uniformity at every fixed base by eventual passage at every positive rational tolerance. In particular $x$ is absolutely normal.

**C1.** For a finite downward closed family containing the empty set and every singleton of distinct nonzero integer exponents, prescribe $f_T=\sum_{k\in T}t^k$ for the minimal excluded sets $T$. Each contains at least two exponents and gives a non-affine function. If there are none, use the basic construction. Laurent coefficient uniqueness after multiplying by a power of $t$ shows that a nonzero combination of powers from $S$ lies in $\mathbb Q+\mathbb Q f_T$ exactly when $T\subseteq S$. Thus every allowed nonempty tuple obeys (1) on every repaired row. For an excluded tuple the sum projection modulo one would take joint uniformity in base three to uniformity of $f_T(x)$, by integrating a continuous periodic test in one summand. This contradicts (7). Hence the full law fails on every permutation, and on lists containing three. No such converse follows for a list omitting three. The dimension and tolerance are fixed within each test. This is a new selection with the prescribed pattern, with no identity claim about previously selected points.

## 6. Two different diagonal arguments

**All four rates zero.** For completeness, [B1](../README.md) works on any computable irrational. For fixed $L$ the vectors $(b^i x)_{1\le i<L}$ modulo one are equidistributed as the integer $b$ varies. Every nontrivial character gives a polynomial with irrational leading coefficient. Its exponential average vanishes by induction on degree, starting with the linear geometric sum. Averaging over $H$ consecutive translates changes the length-$B$ average by at most $2H/B$. Cauchy–Schwarz and expansion give limiting squared modulus at most $1/H$, since off-diagonal differences have lower degree and irrational leading coefficient. Let $H$ grow. Fejér approximation then gives convergence on continuous tests, in particular infinitely many hits of any open box by testing a positive bump.

At stage $k\ge2$ find a fresh $b$ with $0<\{b^ix\}<1/k$ for $1\le i<2^k$. At round $p$ try all unused $b\le p+2$ by multiplying an enclosure of width $2^{-p}$ and requiring strict containment in translates of the open interval. Some hit has positive finite margin, so this terminates. Emit the hit and then the least unused base. The latter steps cover every base $b$ by position $2(b-1)$. At $k=\lceil\log_2 N\rceil$ the star discrepancy is at least $1-1/N-1/k$, counting time zero as unrestricted. Thus eventually every index is at most $2k-3$ for every fixed tolerance. Both lower and upper rates are zero. On the selected point this permutation cannot be primitive recursive, because $I(\epsilon)>0$. This also rules out a uniformly total computable enumeration covering all computable permutations.

**The point itself cannot be primitive recursive.** This needs a separate bounded algorithm. Suppose $x$ has rational approximants with primitive-recursive numerator and positive denominator codes on input $p$, error at most $2^{-p}$. This includes primitive-recursive digits in any fixed radix by summation and truncation. We construct a primitive-recursive permutation with primitive-recursive inverse giving **both extreme rates zero** at all fixed tolerances. No convergence modulus for $x$'s discrepancy is assumed.

Here is the uniform cap of [GF-667](../../../phase93/Applications/README.md) in the needed form. Given $N\ge2$ and rational $0<\beta<1$, set

~~~math
 d=N-1,\quad r=(1-\beta)/4,\quad K=\lceil 8d/r^{d+1}\rceil,\quad
 t_0=r^d/4,\quad t_{j+1}=t_j^2/4,\quad T=t_{d-1},
~~~
~~~math
 L=\lceil1/T\rceil,\quad Q=d!\,K L^{d-1},\quad
 S=\sum_{j=0}^{d-1}(Q+1)^j,\quad
 B=1+\max(Q,\lceil S/(2rT)\rceil).
~~~

For every real $x$ some $2\le b\le B$ has all samples within circular distance $r$ of the zeroth sample, giving $D_N>\beta$. Indeed if $\|qx\|<r/S$ for some $1\le q\le Q$ (distance to integers), use $b=q+1$ and factor $b^i-1$. Otherwise put $\Delta=r/S$ and average over $M=B-1$ consecutive bases starting at two. For each nonzero row $h$ of height at most $K$ on indices $1,\ldots,d$ the exponential of $x\sum h_i b^i$ has average of modulus at most $t_0$. To see this, difference a degree-$k$ phase $k-1$ times with shifts in $[1,L-1]$. On any subinterval normalize sums by $M$. For modulus $A$ and shifted correlation moduli $A_s$ on overlaps, Cauchy–Schwarz on $L$ translates of the zero extension gives
$A^2\le (M+L-1)(1/L+2\sum_{s=1}^{L-1}(L-s)A_s/L^2)/M\le2/L+2\max A_s$
since $M\ge L$. The final linear slope is $qx$ with $1\le |q|=k!|h_k|\prod s_i\le Q$. The geometric sum costs at most $1/(2M\Delta)\le T$. Descend using $2/L+2t_{j+1}\le t_j^2$. The periodic tent $\max(0,1-\|u\|/r)$ is an interval self-convolution divided by $r$, with mean $r$, nonnegative Fourier coefficients summing to one and coefficients at $h\ne0$ bounded by $1/(rh^2)$. The product at $u_i=(b^i-1)x$ has average at least $r^d-2d/(rK)-t_0>0$ by truncation and the row bound. This proves the cap using only primitive-recursive rational operations.

Extreme discrepancy is the supremum of positive excess on circular arcs by complementation. Moving every sample by circular distance at most $\xi$ changes it by at most $2\xi$ by enlarging arcs on both sides (use the whole circle if needed) and reversing roles. For sorted rational samples $y_1\le\cdots\le y_N$ compute it exactly as
$\max_i(i/N-y_i)+\max_i(y_i-(i-1)/N)$,
the oscillation of initial-interval excess across jumps, using last and first ranks respectively at ties. This works also at zero. Star uses the maximum of those two maxima and need not have the same circular stability.

At stage $N\ge2$ take $\beta=1-1/(4N)$ and compute $B$ above. Use precision
$p=(N-1)\lceil\log_2 B\rceil+\lceil\log_2(16N)\rceil$
(integer binary lengths suffice). Each point error is at most $1/(16N)$ on the circle. Search through $B$ for the first **approximate** extreme discrepancy above $1-1/(2N)$. The cap guarantees success and the true discrepancy exceeds $1-1/N$. Emit this base if fresh, otherwise the least unused, then another least unused. Reuse is harmless since the requested base has appeared by $2(N-1)$. The searches, prefix recursion and inverse search through $2(b-1)$ are primitive recursive. This contradicts (1) even just for instantaneous extreme at $1/4$. As $N$ grows, both extreme indices are therefore eventually at most $2(N-1)$ at every fixed tolerance. The argument avoids both exact comparison near equality and a search for a positive Diophantine minimum. It provides no primitive-recursive bound for the open-box search in B1.

## 7. What is charged

Use deterministic bit machines, arbitrary random-access **queries** to an order with no saved state between calls, positive $j$ in canonical binary of length $n$, ordinary binary output $b_j$ and at least one step per written bit. Count all internal search, rejected candidates, target approximations, preprocessing and work tapes. No oracle, length-dependent advice, free tables or compressed output instructions. A fixed finite program, including a fixed target subroutine when specified, is allowed. For real approximation the precision parameter $p$ requests absolute error $2^{-p}$ and polynomial time here means polynomial in $p$ including output. Work space excludes read-only input and write-only output. A time bound also bounds work space. A magnitude bound need not bound either computation time or work space of a given implementation. We impose no inverse time condition unless stated.

**Finite test costs.** For a prefix of $M$ candidates with bit lengths $l_j$, writing them alone costs at least $\sum_{j\le M}l_j$ steps. Evaluating a row calls its program and pays this cost, plus repair. For fixed local parameters the lower product has at most $(2K+1)^{DN}$ Fourier rows per grid set and base, and the univariate upper polynomial at most $(2K_++1)^N$ before centering. One may compute the auxiliary tail by multiplying $n'$ linear probability generating factors and summing coefficients in $O((n')^2)$ real arithmetic operations for $n'$ retained samples. The squared sum needs no pair enumeration to evaluate. A frequency coordinate has magnitude at most $NK b_j^{N-1}$ for the lower test and similarly with $K_+$ for the upper. Thus its bit length costs $O(Nl_j+\log(N(K+K_+)))$. A phase of error at most $2^{-p}$ after multiplication by $b_j^i$ is obtained from coordinate precision $p+i l_j$. For finite integrals, bound derivatives by multiplying absolute coefficient sums by $2\pi$ times maximum frequency (sum over coordinates), then use the tuple derivative and cutoff slope bounds and the product rule. Rational upper bounds give a mesh for any requested error. This is distinct from counting arithmetic operations or bounding the **integrals** by (3)–(5). Neither the bit costs nor the strict selection searches have a list-independent clock. Exact comparison for a computable irrational at a rational threshold in the scalar star test can refine until each sorted candidate separates by irrationality, as in [B2](../README.md). No uniform precision follows from that termination proof.

**Polynomial in the value.** The [blind derivation §6](../../../../reviews/phase95/B0-order-blind.md) searches at sparse positions. Here is a version avoiding irrational rounding of special lengths and all freshness estimates. Suppose $x$ has polynomial-time approximations and satisfies the natural extreme law at $1/2$ (otherwise natural order already misses the full law). At stage $h\ge1$ take $N=16\,\mathrm{bitlength}(h)$ and search $2\le b\le4^N$ for approximate extreme discrepancy above $3/8$, using $p=2N(N-1)+5$ bits of $x$. For every $2\le b\le4^N=2^{2N}$ and $0\le i\le N-1$, the circular sample error is at most

~~~math
b^i|\hat x-x|\le 2^{2N(N-1)}\cdot 2^{-(2N(N-1)+5)}=2^{-5}=1/32.
~~~

By circular stability the discrepancy error is at most $1/16$. Therefore every true failure above $1/2$ qualifies, and every acceptance gives discrepancy above $1/4$. Eventually a qualifying base exists because $I(1/2)\le D(3/4\Vert1/4)=(\log3)/2<\log4$. Use the two-slot rule of §6 with a filler on unsuccessful searches. At each large multiple $N=16m$ take $h=2^{m-1}$. The upper bound $J_{\rm E}(N,1/4)\le 2^m$ on this subsequence gives lower rate at most $(\log2)/16<1/8\le I(1/4)$.

Through position $j$ the searches run over polynomially many bases in $j$ since $4^N\le(2h)^{32}$. Since $h\le j$, we have $N=O(\log(2j))$ and $p=O((\log(2j))^2)$. Each power $b^i$ has at most $2N(N-1)+1$ bits. For a polynomial-time name, computing the approximation, forming the $N$ rational samples and sorting them therefore cost $\mathrm{poly}(\log(2j))$ per candidate. Prefix simulation takes $\mathrm{poly}(j)$ time and space, with polynomial magnitude and inverse time polynomial in the **value** of the base by the filler bound. This covers unary input and a sequential stream with polynomial cumulative work in the number of outputs. For a stream keeping the used set, each new stage also has polynomial cost in the current index. It does not give polynomial delay in the bit length. Conversely a stream with polynomial cumulative work in the number of outputs can be simulated to $j$ on unary input. A binary random-access polynomial-time order can be streamed with polynomial delay in $\log(2j)$ by successive calls. The search bound above is exponential in that parameter. Whether a polynomial-time real can satisfy (1) for all binary polynomial-time permutations remains open here.

**Magnitude and inverses.** For a fixed target with natural rates let $F$ be the numerically least failing base for the test in question. For any permutation with inverse $\pi$, $F\le b_J$ and $J\le\pi(F)$ eventually. Thus under $b_j\le Cj^d$, integer $d\ge1$, $C\ge2$, every lower rate is at least $I/d$. For a computable target with those rates this is attained as a limit by a single computable permutation at all real tolerances. Here is the [B2 scheduler](../README.md) in brief. For rational tolerance number $k\ge1$ and length $N$, compute the least instantaneous star failure $f_{k,N}$ by sorting and refinement if $N>1/(1-\epsilon_k)$, using dummy 2 otherwise. Existence then follows from the B1 box argument, and the sorted comparisons terminate since each candidate is irrational. Reserve slots $2^k(2h-1)$ for this stream. For successive $N$ request the base at the first reserved slot strictly after the last deadline and at least $2\lceil f_{k,N}^{1/d}\rceil$. At each even position compute only its own stream until reaching or exceeding it. Fill all blanks and collisions by least unused. Odd fillers guarantee $\pi(b)\le2(b-1)$. Outputs obey $b_j\le2j^d$. The deadline is at most
$N2^{k+1}+2\max_{i\le N}\lceil f_{k,i}^{1/d}\rceil$
by induction, giving upper rate at most $I/d$ by absorbing the finite prefix in each exponential upper estimate. Squeeze real tolerances by rationals. At a finite first failure, writing $b_J$ costs at least $(I-o(1))N/\log 2$ bits by $b_J\ge F$. A linearly bounded inverse alone permits B1. An efficient inverse is an additional algorithmic condition.

Binary polynomial time permits superpolynomial magnitude even with efficient inverse. Swap indices $2^m$ and $2^{2m^2}$ for each odd $m\ge3$, fix all others and add one. Recognition, inversion after subtracting one, and writing use polynomial time in input length. In reverse, even adjacent swaps can encode slow decisions. At the pair $2e-1,2e$ choose the order of bases $2e,2e+1$ to disagree at the first position with clocked machine $e$ in the enumeration of §1. This is a computable permutation of linear magnitude outside binary polynomial time. Describing a tower by a short instruction changes the output model.

**Finite state.** Consider deterministic transducers reading canonical binary $j$ least significant bit first, emitting exactly one bit per input bit and at most a fixed $c$ final bits, with canonical least-significant-first output. Require a valid injection. These machines have finite state, linear bit time and $j/2<b_j<2^{c+1}j$. On permutations the inverse has linear magnitude too, so both comparisons force (1) on **every** target with the natural law. The inverse can be found in polynomial bit time by dynamic programming over states and positions for each possible input length within $c$ of the output length. Match the prescribed output bits and final suffix, require the last input bit one and backtrack an accepting path. Injectivity gives uniqueness. For injections the direct upper comparison may fail because $F$ is skipped. Our array still covers them. For example $b_j=qj+a$ for fixed integers $q\ge1,a\ge0,q+a\ge2$ uses carry initially $a$, emits the low bit of carry plus $q$ times the input bit and retains the quotient by two, bounded by $\max(q,a)$. Its trial rate is $I$ on the selected point and so is its numerical winner rate since $b_j=qj+O(1)$. The metric conclusion for this fixed order is also (1). There is no general inference of a subsequence upper bound merely from natural order for a particular point.

### Decision table

Each rate below concerns one order across lengths. Target-independent cost here counts emitted trials, and the output-constrained minimum charges the same trials with the target program available. Neither grants free computational search when reporting running time.

| Setting and quantifiers | Verdict and reason |
|---|---|
| Metric, each fixed countable family of injections | All four rates equal $I$ almost surely for Lebesgue and separately each law of [A §§1–5](../../Index/README.md). This includes the countable family of computable orders without an effective enumeration. The intersection for all computable permutations contains no computable point by B1 for irrationals. For rationals a fixed base divisible by the denominator sends all positive times to zero. |
| Oracle-free, each uniformly total array first | One computable transcendental point per interval, all four rates $I$ on every repaired row with individual computable onsets (§§1–5). Thus for every fixed computable injection some computable target has exactly that cost. |
| Target program built in, each computable irrational first | One computable permutation gives lower and upper rates zero for every fixed tolerance (§6). This attains the lower bound from $J\ge1$. No computable order works as a defeat for every such target. |
| Time-bounded orders | One point works simultaneously for every primitive-recursive order, hence every clocked binary polynomial-time order, including those with efficient inverses (§1). The witness has no primitive-recursive approximation (§6). |
| Cheaper targets | Primitive-recursive names admit primitive-recursive extreme defeat. Polynomial-time names admit failure of the full law in unary polynomial time (§§6–7). The exhaustive scan does not establish binary polynomial-time defeat. |
| Output-bounded, each computable target with natural rates | Under $Cj^d$ the sharp minimum lower rate is $I/d$, attained as a limit even with linear inverse magnitude (§7). Both linear bounds force $I$. No runtime bound follows from the cap. |
| Minimize anew at each horizon | Invalid as asymptotic evidence. At any length with a finite winner, a finite transposition puts it first, even in a binary polynomial-time permutation with the answer hard-coded. Its description, constants and preprocessing may vary with the horizon. On the selected point every one of those fixed transpositions still has limit $I$ by (1). |

Compared with [B0 §§3–6](../../../../reviews/phase95/B0-order-blind.md), B1 upgrades a subsequence defeat to all lengths, the tests here give effective tails including the joint extension, and the uniform cap removes any natural-law hypothesis for the primitive-recursive extreme defeat. The additional density assertions W2–W4 of that report are not inputs. The selection does not identify any named constant. **No ordinary normality benchmark changes.** This is a paper argument with finite controls, without kernel verification. Cross-model review is not independent human peer review.

## 8. Finite certificate

[verify.py](verify.py) checks all $8^5$ prefixes on $0,1,2,3,4,5,6,2^{90}$ against direct least-missing search. It counts replacements, pointer membership probes and value bit lengths (zero contributes zero bits in this counter). These counters measure work independently of wall time. It tests 20 geometric row allocations, 20 list shares with a single small-base charge, and first admissible starts for six budgets in the model tail $2^{1-L}+L^2 2^{-L}/(1-(1+1/L)^2/2)+1/(L-1)$. It checks natural order, the permutation flipping the low bit of $j+1$, and $3j+2$ through trial 4096. At $N=16$, $b=2^{32}$, the input error $1/(2b^{15})$ allowed at 37 bits gives a half turn at $i=15$, while 485 bits bound every sample error by $1/32$. Negative controls reject duplicating a trial, repeating a constant budget, recharging the shared half at every list, and transferring a finite hard-coded success. At $x=1/7,N=3,\epsilon=9/10$ the natural first extreme failure is base 8. Swapping it into trial one succeeds there but gives only $21/39$ at $1/13$.

In fresh scratch directories copy just the verifier and run each mode. Compare raw stdout with [expected.txt](expected.txt). For the internal comparison also copy the transcript.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

On Windows CPython 3.13.13 all four exited zero with empty stderr and identical 502-byte LF output, SHA-256 `f280f65fbc13efc6fd9d7cc3af7003024caddb608320a0776c9c259cf05d2a5a`. Changing the final byte made both check modes exit one with empty stdout and a transcript mismatch. These finite checks do not execute the infinite selection or certify asymptotic claims.
