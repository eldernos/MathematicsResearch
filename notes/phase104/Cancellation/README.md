# The square-root scale of the fixed-tolerance threshold

**Paper proof.** A Fourier decay coefficient $C\sqrt{\epsilon}$ with absolute $C$ suffices for the sharp exponential rate at every fixed $0<\epsilon\le 10^{-3}$. We give the deliberately coarse choice $C=10^9$. For natural order the infima for the lower rate and for the full limit both have order $\sqrt{\epsilon}$ as $\epsilon\to0^+$. The gain comes from restricting the exponential weight on long blocks. In fact an unrestricted moment comparison can fail even for an absolutely continuous law.

## 1. Statements and conventions

Use natural logarithms. On the circle write $e(y)=\exp(2\pi i y)$ and $\widehat\mu(k)=\int e(-kx)\,d\mu(x)$. The class at $c>0$ consists of Borel probabilities with

~~~math
T_\mu(H)=\sup_{|k|\ge H}|\widehat\mu(k)|
 \le C_\mu\exp(-c\sqrt{\log H})\qquad(H\ge H_\mu)
~~~

at integer frequencies, with finite prefactor and onset. Projection modulo one preserves these coefficients and all the tests below, since all multipliers are integers.

For integer $b\ge2$ use the fractional parts of $b^ix$ for $0\le i<N$, with terminating expansions at radix rationals. Extreme discrepancy is the supremum over half-open intervals in $[0,1)$ of the absolute difference between empirical mass and length. Star discrepancy uses just $[0,v)$. In a predetermined injective list of bases let $J(N)$ be the first trial, starting at one, with discrepancy strictly greater than $\epsilon$, or infinity. The persistent index is $\inf_{m\ge N}J(m)$ at the same tolerance. Thus there are four tests. In natural order trial $j$ uses $j+1$, and the index equals the last consecutive passing base endpoint, including 1 and infinity. All events are Borel by approximating interval endpoints from below by rationals, keeping zero fixed. For a finite sample this eventually preserves membership even at endpoints.

Put

~~~math
D(q\Vert v)=q\log(q/v)+(1-q)\log((1-q)/(1-v)),
\qquad I=\inf_{0<v<1-\epsilon}D(v+\epsilon\Vert v).
~~~

**Sufficiency.** Fix $\epsilon$ in the range above. For every law at $c=10^9\sqrt{\epsilon}$ and every prescribed countable collection of such lists, almost surely, simultaneously for those lists and all four indices,

~~~math
\lim_{N\to\infty}\frac{\log J(N)}N=I.
~~~

The choice of coefficient precedes the measure and every rate slack. Onsets can depend on the fixed tolerance, law and slack. There is no schedule assertion. One may take the smaller of this coefficient and 1600 by [GF-740](../../phase103/Thresholds/README.md).

**Infima.** For each natural-order test $R$, take $c_R^-,c_R^+,c_R^{\rm full}$ to be the separate infima over $c>0$ for which every law in the class has, respectively, almost-sure lower limit at least $I$, upper limit at most $I$, or limit $I$ for the normalized logarithm. Then

~~~math
\sqrt{I/\epsilon}\le c_R^-\le c_R^{\rm full}\le 10^9\sqrt{\epsilon},
\qquad 0\le c_R^+\le c_R^{\rm full}.
~~~

The left endpoint is asymptotic to $\sqrt{2\epsilon}$. Section 9 gives the law witnessing the lower bound. It also applies to a guarantee required for **every** prescribed collection, by including natural order. It gives no floor for an arbitrary individual list or for the upper-only threshold. Neither optimal leading constants nor attainment of the infima are proved.

## 2. The tilt and the local experiment

Twice integrating the second derivative in the first argument gives

~~~math
D(v+\epsilon\Vert v)=
\int_0^\epsilon \frac{\epsilon-s}{(v+s)(1-v-s)}\,ds.
~~~

The reciprocal is strictly convex in $v$ by partial fractions. It is at least four, and at $v=1/2$ at most $4/(1-4\epsilon^2)$. The derivative of the divergence along $q=v+\epsilon$ is the log odds ratio $\log(q(1-v)/(v(1-q)))$ minus $\epsilon/(v(1-v))$ and tends to opposite infinities at the endpoints. Thus

~~~math
2\epsilon^2\le I\le2\epsilon^2/(1-4\epsilon^2)<3\epsilon^2.
~~~

The unique minimizing $p$ belongs to $[1/4,3/4]$, since outside it the denominator in the integral is at most $0.251\cdot0.749$, contradicting the upper bound. Write $q=p+\epsilon$, $Z_v(t)=1+v(\exp t-1)$ and

~~~math
\tau=\log\frac{q(1-p)}{p(1-q)}
=\frac{\epsilon}{p(1-p)}\in[4\epsilon,16\epsilon/3].
~~~

The concave function $\log Z_v(\tau)-\tau(v+\epsilon)$ has derivative zero at $p$ and value $-I$ there by substitution. Hence for every $0\le v\le1$,

~~~math
\log Z_v(\tau)-\tau(v+\epsilon)\le-I. \qquad(1)
~~~

Use a local length $m$, $n=m-2$, $P=\epsilon^2m$. Retain times $i=2,\ldots,m-1$ with index $j=i-1$. One row uses $b^{a+di}x$ modulo one for integers $a\ge0,d\ge1$, with

~~~math
d\log b\ge P/5,\qquad b^d\ge m^{20}.
~~~

Two rows use $a=0,d=1$ and bases at least $H=\lceil\exp P\rceil$, on the **same** $x$. Put $K=m(m^{14}-1)$. A pair is good if for every nonzero array of integer frequencies of magnitudes at most $K$, with largest occupied index $j$ in either row, the combined frequency (sum of the entries times their respective powers) has magnitude at least $H^j$. For a single row the corresponding bound is $\exp(Pj/5)$ for large $m$. Indeed the lower powers cost at most $K/(b^d-1)$ times the leading power, leaving at least $b^{a+d(j+1)}/2\ge b^{dj}$.

Add independent circle shifts to all retained sites, independent of $x$, each with density proportional to

~~~math
\left|M^{-1}\sum_{r=0}^{M-1}e(ru)\right|^{2m},
\qquad M=m^{14},\qquad \delta=m^{-12}.
~~~

Its degree is $K$ and its normalized coefficients have modulus at most one. The average inside has real part at least $1/2$ on $|u|\le1/(6M)$ and modulus at most $1/(2M\delta)$ beyond $\delta$ by the geometric sum and the sine chord bound. Here distances are circular. Dividing by the integral, at least $2^{-2m}/(3M)$, gives for either experiment a joint probability of any excessive shift at most

~~~math
\ell_m=6m^{15}m^{-4m}.
~~~

For a half-open circular arc of length $v$, let $S$ be its **shifted** count in a row. Split the indices into blocks $L\le j<2L$ for powers of two $L\le n$, truncating at $n$. In each block of size $h\le L$ write $X=S_h-hv$ for its centered count. Call a block early if $L\le\epsilon m$ and late otherwise. Let $G$ require

~~~math
|X|\le B\epsilon m,\qquad B=1000,
~~~

in every late block in the experiment. In particular $G$ is unchanged by varying the tilt. Expectations below use $\mu$ and the shifts unless marked by a subscript 0, which means independent uniform sites.

**Local comparison.** For one row or a good pair, with $r=1$ or $2$ rows and $0\le t\le8\epsilon$, uniformly over the allowed parameters as $m\to\infty$ at fixed $\epsilon$,

~~~math
\mathbb E\left[1_G\exp\left(t\sum_{\rm rows}S\right)\right]
=Z_v(t)^{rn}\left(1+O_{\epsilon,\mu}(m^{-8})\right),
\qquad
\Pr(G^c)\le e^{-10P}. \qquad(2)
~~~

The restriction is essential to the argument. We prove (2) in Sections 3–6.

## 3. Resolving a monomial

We need a bracket for a product of $s$ distinct hit indicators on the shifted coordinates. Its upper and lower functions lie in $[0,1]$. For any integer budget $R\ge0$ we can achieve

~~~math
\|\widehat U\|_1,\ \|\widehat V\|_1\le32^s2^R,
\qquad \mathbb E_0(U-V)\le 2^s2^{-R/2}. \qquad(3)
~~~

Here the norm sums absolute Fourier coefficients on the product torus. For $s=0$ take both functions one.

Use the triangular hats $\max(1-\mathrm{dist}(y,z)/w,0)$ at centers $z$ of the mesh $w=2^{-l}$, starting at $l=5$. They partition unity and each has integral $w$ and Fourier norm one. Indeed the centered hat is the convolution of a width-$w$ interval indicator with its reflection divided by $w$, with nonnegative summable coefficients adding to its value one at zero. Translation preserves the norm. Each hat equals its half-mesh central child plus half each adjacent child by linear interpolation. Child supports are nested.

Begin with all products of initial hats. Resolve one coordinate at a time in a fixed order by refining its hat until the closed support has constant membership. Stop when all are resolved or after $R$ individual refinements on that branch. Label fully resolved leaves by their product of memberships, unresolved leaves by one above and zero below. Sum the weighted leaf products with these labels. All branches, including repeated products, retain their refinement weights. Every leaf nonzero at a point contains that point in its box, proving the brackets there even at endpoints. The sum of scalar weights starts at $32^s$ and at most doubles per step, proving the norm estimate. No padding by the noise radius is needed because we test the shifted vector itself.

For the integrated gap, independently pre-sample for each site an initial uniform center and then the central or either adjacent child with probabilities $1/2,1/4,1/4$. These are exactly the ratios of weighted child integrals to parent integral. Every deterministic level is uniform on its grid by summing incoming probabilities. Revealing only requested steps gives each leaf its integrated weight. If $T$ is one site's required number of refinements, then

~~~math
\Pr(T>u)\le6\cdot2^{-5-u}\qquad(u=0,1,\ldots),
~~~

since each of two endpoints has at most three centers within one mesh, including aligned endpoints. This covers wraparound, and empty and whole arcs resolve immediately. Summing the tail gives

~~~math
\mathbb E 2^{T/2}\le
1+\frac{6}{32}\frac{\sqrt2-1}{1-1/\sqrt2}<2.
~~~

An unresolved leaf requires the sum of the independent resolution times to exceed $R$, giving (3) by Markov. This uses no independence of the actual orbit.

For a real multilinear polynomial $W=\sum_U a_U\prod_{i\in U}1_J(y_i)$ assume $\sum_U |a_U|32^{|U|}\le e^A$ with $A\ge1$. Use (3) with $R=\lceil16A\rceil$ on every monomial, interchanging the two labels for negative coefficients before multiplication by that coefficient. This gives $V_W\le W\le U_W$. Write $\Delta_W=U_W-V_W$. Then

~~~math
\mathbb E_0\Delta_W\le e^{-4A},\qquad
\|\widehat U_W\|_1,\ \|\widehat\Delta_W\|_1\le e^{20A}. \qquad(4)
~~~

Indeed the gap costs at most $e^A2^{-8A}$ and the two norms at most $2e^A2^{16A+1}$. When $W\ge0$ on binary inputs, $U_W$ and $\Delta_W$ are nonnegative. The lower bracket can be negative.

## 4. Block weights and their independent means

For each block set $z=Z_v(t)^h e^{-thv}=\mathbb E_0 e^{tX}\ge1$ by Jensen. We compare with this ordinary centered mean even for error terms. On an early block keep $W=e^{tX}$ exactly. With $\alpha=e^t-1\le10\epsilon$, expanding the product gives

~~~math
\sum_U |a_U|32^{|U|}
=e^{-thv}(1+32\alpha)^h\le e^{320\epsilon L}.
~~~

Use (4) with $A=1000(\epsilon L+\log m)$. In particular there is no fixed cost per unselected coordinate, even at $L=1$.

On a late block put $x_L=L/(\epsilon m)>1$ and choose

~~~math
D=2\lceil50000P\rceil,\qquad k=2\lceil50P\rceil,
\qquad A=10^6P(1+\log x_L).
~~~

Use the ordinary weight $W=F$ and two additional weights $Q,FQ$, where

~~~math
F=\sum_{j=0}^D\frac{(tX)^j}{j!},
\qquad Q=\left(\frac{X}{B\epsilon m}\right)^k.
~~~

All three are nonnegative. For negative arguments Taylor's remainder gives $F\ge e^{tX}$, and for positive ones all terms are nonnegative. Always $F\le e^{|tX|}$. For $|X|\le B\epsilon m$ and $P\ge1$ the relative Taylor error is at most

~~~math
e^{16000P}\left(\frac{e\,8000P}{D+1}\right)^{D+1}
\le e^{-100P}, \qquad(5)
~~~

by the exponential remainder and $j!\ge(j/e)^j$ (here $e=\exp(1)$). Indeed $0.08e<1/4$.

Under independent length the log moment of $X$ at real $u$ is at most $hu^2/8$, by integrating twice from zero its second derivative, the sum of tilted Bernoulli variances, each at most $1/4$. Optimizing exponential Markov on both sides gives $\Pr_0(|X|\ge y)\le2e^{-2y^2/h}$ for $y\ge0$. Integrating this tail against $2k y^{2k-1}$ gives $\mathbb E_0|X|^{2k}\le2k!(h/2)^k$. Thus

~~~math
\mathbb E_0 Q^2\le 2\left(\frac{k}{2B^2 P}\right)^k,
\qquad
\mathbb E_0 e^{2|tX|}\le2e^{32P}.
~~~

Since $100P\le k\le102P$, the first base in parentheses is below $10^{-4}$. Cauchy–Schwarz bounds each of $\mathbb E_0 Q,\mathbb E_0 FQ,\mathbb E_0 e^{tX}Q$ by $e^{-100P}$. Outside the band $Q\ge1$, so (5) and $z\ge1$ give

~~~math
|\mathbb E_0 F-z|\le3e^{-100P}z. \qquad(6)
~~~

For the coefficient estimate reduce powers of every binary variable to the first power. The weighted sum in (4) is submultiplicative by the union bound on support sizes $|U\cup V|\le |U|+|V|$. The cost of $X$ is at most $33L$. Thus $Q$ costs at most $(33x_L/B)^k\le x_L^k$. For $F$ the cost is bounded by

~~~math
\sum_{j=0}^D\frac{(264\epsilon L)^j}{j!}
\le e^D\max(1,264\epsilon L/D)^D\le e^D x_L^D,
~~~

by comparing with the series at $D$. Here $D\le100002P$, so even the product $FQ$ costs at most $e^A$. Its degree after reduction is at most $D+k$. These estimates also cover a short final block. The factor $\log x_L$ in $A$ accounts for the growth away from the band.

## 5. Last occupied block and zero coefficients

Apply (4) to the ordinary weight of each block. In products use either all ordinary upper brackets or replace just one by its gap or by the upper bracket of $FQ$ on a late block. Divide each factor by its own ordinary $z$, **including the replacement**. Also consider a standalone $U_Q$ on one late block with no division and no other factors. Denote any resulting product by $V$.

Under independent length, each ordinary normalized upper mean differs from one by at most $e^{-4A}$ on early blocks and $3e^{-100P}+e^{-4A}$ on late blocks. A normalized gap has mean at most $e^{-4A}$, a normalized $FQ$ upper or standalone $Q$ upper at most $e^{-100P}+e^{-4A}$. In particular the product of any subset of these means is at most two eventually, since there are $O(\log m)$ blocks and $\epsilon$ is fixed. We never divide by a marked mean, which might vanish.

On the shifted experiment integrate the Fourier series of $V$. For a product frequency vector $(u_i)$ with original multipliers $(a_i')$, the character integral is

~~~math
\widehat\mu\left(-\sum_i u_i a_i'\right)
\prod_i\widehat\nu(-u_i),
~~~

where $\nu$ is the shift law and the indices here include both rows. This follows by conditioning on $x$ and independence of shifts. Absolute summability justifies interchange and the noise makes all surviving $|u_i|\le K$. The all-zero term is $\mathbb E_0 V$. If the last occupied dyadic block starts at $L$ in either row, **all later factors contribute exactly their means**, with joint product at most two. For the current and earlier factors use (4) and $z\ge1$. Thus the absolute contribution for this $L$ is at most

~~~math
2C_\mu\exp\left(20\sum_{L'\le L} A_{L'}
-\frac{10^9}{\sqrt5}\,B_L\right),
\qquad B_L=\epsilon^{3/2}\sqrt{mL}. \qquad(7)
~~~

The sum counts both rows when present. Indeed separation is at least $\exp(PL/5)$ in both experiments, eventually beyond the Fourier onset even at $L=1$. This is the point where the decay coefficient $10^9\sqrt{\epsilon}$ is used.

For early $L$ we have $\epsilon L\le B_L$, and for late $L$ we have $P\sqrt{x_L}=B_L$ and $1+\log x_L\le 2\sqrt{x_L}$. Consequently every $A_L$ is bounded by $2\cdot10^6 B_L+1000\log m$. The dyadic sum of $B_{L'}$ through $L$ is less than $4B_L$ per row. The positive term in (7) is at most

~~~math
320\cdot10^6 B_L+O(\log^2 m).
~~~

The absolute constant in this remainder is independent of $\epsilon$. At fixed $\epsilon$ the remainder is $o(B_1)$, so the exponent in (7) is at most $-50B_L$ eventually. Summing yields

~~~math
|\mathbb E V-\mathbb E_0 V|=O_{\epsilon,\mu}(m^{-30}).
\qquad(8)
~~~

For standalone $U_Q$ only its own late block can be occupied, so the error is at most $2C_\mu e^{-50P}$ since $B_L>P$. The stronger error here will pay for a union over bases. A polynomial error alone would be insufficient.

## 6. Returning to the restricted weight

Index the blocks in all rows by $i$, with ordinary weights $W_i$ and means $z_i$ as above, and write $U_i,\Delta_i$ for their brackets and gaps. Pointwise,

~~~math
0\le\prod_i U_i-\prod_i W_i
\le\sum_i\Delta_i\prod_{j\ne i} U_j.
~~~

This follows by telescoping, since $0\le W_i\le U_i$ and $U_i-W_i\le\Delta_i$. Multiplying signed lower brackets would not give this inequality. Divide by $\prod_i z_i$ and use the independent means and (8) term by term. The product of the ordinary upper means is $1+O_{\epsilon}(m^{-20})$ and the sum of the normalized gap products has independent mean $O_{\epsilon}(m^{-20})$. Therefore the normalized ordinary product has expectation $1+O_{\epsilon,\mu}(m^{-19})$.

On $G^c$ that product before normalization is bounded above by

~~~math
\sum_{i\ {\rm late}} U_{F_i Q_i}\prod_{j\ne i}U_j.
~~~

Each violated block has $Q_i\ge1$. After the same division, the expectation of this sum is $O_{\epsilon,\mu}(m^{-19})$ by (8) and the marked means. On $G$, (5) compares the ordinary product to the centered exponential with relative error $O(e^{-100P}\log m)$. Removing the centering on both sides gives the first assertion of (2). Finally $1_{G^c}\le\sum_{i\ {\rm late}}U_{Q_i}$. The standalone estimate and independent means give the second assertion of (2). In particular no atypical exponential moment of the original orbit has been assumed.

## 7. Lower rate, including the smallest bases

Use the [GF-740 progression split](../../phase103/Thresholds/README.md#lower-transfer-including-all-base-sizes). At global length $N$ put $z_b=\log b$. If $z_b>\epsilon^2 N$, use the whole row. Otherwise set

~~~math
u=z_b+6\log N,\quad
d=\lceil40\log N/z_b\rceil,\quad
m_0=\lceil2u/\epsilon^2\rceil.
~~~

Partition the original indices by residue modulo $d$. Leave a progression of length at most $m_0$ intact. In a longer one make blocks of length $m_0$, absorbing any remainder into the last full block. Call all blocks of a longer progression split, even if there is only one. Each uses its actual initial index $a$ on the original $x$.

If $d>1$, then $z_b<40\log N$, $d=O(\log N)$ since $b\ge2$, and $m_0=O_\epsilon(\log N)$. Every progression has length at least $\lfloor N/d\rfloor>m_0$ eventually, uniformly. Thus every intact case has length $N$. In the partition regime $dz_b\ge\max(z_b,40\log N)$ and $u\le1.15dz_b$. For both split and intact blocks,

~~~math
\epsilon^2m\le4u+2\epsilon^2\le5dz_b,\qquad b^d\ge N^{40}
~~~

eventually. In the whole-row regime $b>\exp(\epsilon^2N)\ge N^{20}$ eventually. The minimum local length tends to infinity. All hypotheses of (2) thus hold, including for $b=2$.

Extreme failure gives a positive excess greater than $\epsilon$ on a half-open circular arc, by complementing a deficit. Some block has this excess on the same arc by a weighted average **before** any omissions. Round the lifted endpoints outwards to mesh $1/m$, then enlarge by $\delta$ at both ends for the shifted count, clipping at the whole circle. There are at most $m^2+1$ choices including saturation. If the resulting length is $v$, its increase is at most $2/m+2\delta$. With no excessive shift every retained hit remains a hit. Hence after omitting the first two local times,

~~~math
S\ge m(v+\epsilon)-5
~~~

for large $m$, allowing an infeasible threshold to describe the empty event. For each fixed rounded choice the shifted probability is bounded by

~~~math
e^{-10P}+e^{5\tau-m\tau(v+\epsilon)}
 Z_v(\tau)^{m-2}(1+O_{\epsilon,\mu}(m^{-8}))
=O_{\epsilon,\mu}(e^{-m I}),
~~~

by (2), (1), $Z_v\ge1$ and $I<3\epsilon^2$. The original event is covered by these shifted events and the joint leakage event, of probability $\ell_m=o(e^{-m I})$. This argument also covers wrapping arcs without any regularity assumption on $\mu$.

For a split block $m I\ge4u$. With at most $N$ blocks per base, summing even over all split bases costs at most a constant times $N^3N^{-24}\sum_{b\ge2}b^{-4}$. For the remaining cases among the first $\lfloor\exp(\lambda N)\rfloor$ trials, $0<\lambda<I$, the cost is $O_{\epsilon,\mu}(N^2\exp(-N(I-\lambda)))$. Both are summable. Borel–Cantelli gives eventual passage of the whole prefix for instantaneous extreme discrepancy. The prefix size increases with $N$, so this also gives persistent passage.

## 8. Upper rate by a bounded score

Fix $\lambda>I$. Use $m=N$ and retain the bases at least $H=\lceil\exp P\rceil$ in the first $\lceil\exp(\lambda N)\rceil$ trials. Their number $M_*$ is asymptotic to $\exp(\lambda N)$ since the list is injective and $I\ge2\epsilon^2$. We recall the [GF-730 partner argument](../../phase102/Upper/README.md#the-top-two-terms) at this cutoff. Eventually $H-1\ge6K$. In a bad distinct pair $b>c'$ both rows must be occupied. Let $i,j$ be their respective highest **times** and $R=\max(b^i,(c')^j)$. The residual is less than $H^{\max(i,j)-1}\le R/c'$, and all lower powers cost at most $2KR/(c'-1)$. The two leaders therefore have opposite signs and magnitudes $X'=u b^i,Y'=w(c')^j$ with $1\le u,w\le K$ and

~~~math
|X'-Y'|\le 3KR/(c'-1)\le \frac{1}{2}\max(X',Y').
~~~

Consequently $|X'/Y'-1|\le6K/(c'-1)$. Taking a $j$-th root only decreases distance to one, so

~~~math
|(u b^i/w)^{1/j}-c'|\le12K.
~~~

For each $b,i,j,u,w$ there are at most $24K+1$ smaller partners. Including reversed pairs and diagonals gives $O(M_*N^2K^3)$ exceptions. This count allows exact common powers.

Write $q_v(t)=ve^t/Z_v(t)$. As $q_p(\tau)=p+\epsilon$, $q_p$ is strictly increasing and $\tau q_p(\tau)-\log Z_p(\tau)=I$, choose $\tau<t<8\epsilon$ close enough and $a>0$ small enough that

~~~math
q_p(t)-a>p+\epsilon,\qquad
t(q_p(t)+a)-\log Z_p(t)<\lambda.
~~~

Use the eroded star arc $[\delta,p-\delta)$ of length $v=p-2\delta$. By continuity, for some fixed $\gamma>0$ and $\lambda'<\lambda$, eventually

~~~math
q_v(t)-a\ge p+\epsilon+\gamma,\qquad
t(q_v(t)+a)-\log Z_v(t)\le\lambda'.
~~~

Let $E$ denote the event that all shifts in a row have magnitude at most $\delta$. For each kept base define $Y_b(x)$ by averaging over its shifts at fixed $x$ the score

~~~math
\frac{e^{tS}}{Z_v(t)^n}\,
1_G\,1_{\{|S/n-q_v(t)|\le a\}}\,
1_E .
~~~

Thus $0\le Y_b\le e^{n\lambda'}$. If $Y_b>0$, every counted hit for a contributing shift gives an original hit in $[0,p)$, including the half-open boundary convention. For large $N$, $n(p+\epsilon+\gamma)>N(p+\epsilon)$, forcing strict star failure at the original length.

By (2) the mean before the last two restrictions is $1+O_{\epsilon,\mu}(N^{-8})$. For the upper tail of the band insert $\exp(d(S-n(q_v(t)+a)))$, at least one there. For the lower tail insert $\exp(-d(S-n(q_v(t)-a)))$. Choose a fixed $0<d<\min(t,8\epsilon-t,4a)$. The same $G$ allows (2) at both adjacent tilts. In either case the log cost per site apart from the comparison error is

~~~math
\log Z_v(t\pm d)-\log Z_v(t)\mp d q_v(t)-da
\le d^2/8-da<-da/2
~~~

by the variance bound. Discarding excessive shifts costs at most $e^{8\epsilon N}\ell_N$ once per score. Hence $\mathbb E_\mu Y_b=1+O_{\epsilon,\mu,\lambda}(N^{-8})$ uniformly. For a good pair take independent shifts conditional on **one** $x$, so the mean of the product of the two conditional averages is the two-row integral. Dropping the band and shift bounds in both rows but keeping $G$ gives an upper bound $1+O_{\epsilon,\mu}(N^{-8})$ by (2). For every exception use just one cap and one first moment.

For $W_*=\sum_bY_b$ the mean is $M_*(1+O(N^{-8}))$, and the second moment is bounded above by

~~~math
M_*^2(1+O(N^{-8}))+O(M_*N^2K^3e^{n\lambda'}).
~~~

Subtracting the actual squared mean and applying Chebyshev gives

~~~math
\Pr(W_*=0)\ll_{\epsilon,\mu,\lambda}
N^{-8}+N^{47}e^{-N(\lambda-\lambda')}.
~~~

This is summable. Almost surely strict star failure eventually occurs by the ceiling prefix at every length. Intersect both arguments over rational slacks approaching $I$ and over the prescribed lists. Persistent extreme is the smallest index and instantaneous star the largest. They squeeze all four limits, with the upper argument ensuring eventual finiteness.

## 9. A genuine lower obstruction

Here is a self-contained version of [GF-689, Lemma 3.1 and Theorem 3.4](../../phase95/Critical/README.md), using cosine powers. Fix $0<c<\sqrt{I/\epsilon}$. Choose

~~~math
\epsilon<\kappa<\min(1,I/c^2),\qquad c^2\kappa<\lambda<I.
~~~

Put $\eta=(\kappa-\epsilon)/16$ and choose $0<w<(\kappa-\epsilon)/4$. We need real trigonometric polynomials $\psi\le1_{[0,w)}$ and $B_0\ge0$ with $\int B_0=1$ and $\beta=\int\psi B_0>1-2\eta$. Indeed take $f(y)=\cos^2(\pi(y-w/2))$ and $\psi=f^l-\eta$ for large $l$, since the maximum of $f$ off the arc is strictly less than one. Take $B_0=f^r/\int f^r$ for large $r$. This density concentrates at $w/2$ since outside any neighborhood the maximum of $f$ is smaller than its minimum on some smaller interval around $w/2$. Thus $\int\psi B_0\to1-\eta$. Fix the polynomials and put $\sigma^2=\int(\psi-\beta)^2B_0$.

For a large integer $N$ use $l_N=\lceil\kappa N\rceil\le N-1$, $H=\lceil e^{\lambda N}\rceil$ and $D_N=(2H)^{l_N+1}$. At each integer $H\le b<2H$ form

~~~math
P_b=\prod_{i=1}^{l_N} B_0(b^i x),\quad
A_b=\frac1{l_N}\sum_{i=1}^{l_N}\psi(b^i x),\quad
P_N^*=\frac1H\sum_b P_b .
~~~

Let $d=\deg B_0+2\deg\psi$. For $H>4d+2$, frequencies $\sum_{i=1}^{l_N}h_i b^i$ with $|h_i|\le d$ are distinct for different digit vectors by lowest-digit divisibility applied to a difference. Nonzero ones are multiples of $b$ of magnitude below $D_N$ by the geometric sum. Consequently $P_b$ and $(A_b-\beta)^2P_b$ have only the zero mode below $H$ in magnitude, and their integrals are exactly $1$ and $\sigma^2/l_N$ by independent integration in the site variables.

At any fixed nonzero frequency $\xi$ the average $P_N^*$ has coefficient bounded by $O_d(l_N/H)$. Indeed if the highest occupied time is $i$ and leading digit $a$, then

~~~math
|\xi-a b^i|\le d b^i/(b-1).
~~~

The sign agrees with $a$, and taking the $i$-th root of $\xi/(ab^i)$ gives $|(\xi/a)^{1/i}-b|\le2d$. Thus there are $O_d(1)$ bases per $i,a$, each contributing at most one in modulus before averaging.

Choose a sequence $N_j\ge2^j$ recursively, writing $H_j,D_j$ for these stage parameters, with

~~~math
H_j>10\left(1+\sum_{i<j}D_i\right),
\qquad \sum_{i<j} l_{N_i}\le\sqrt{N_j}.
~~~

All stages may be taken sufficiently large for the preceding conditions. For $Q_s^*=\prod_{j\le s}P_{N_j}^*$, a term with last nonconstant stage $j$ has frequency in the disjoint shell $H_j/2\le|\xi|\le2D_j$. Thus the products are probability densities, every fixed coefficient stabilizes and they converge weakly to a probability $\mu$ by compactness on the circle and density of trigonometric polynomials. In shell $j$ the coefficient is bounded by

~~~math
\|\widehat B_0\|_1^{\sqrt{N_j}}\,O_d(l_{N_j}/H_j)
=\exp(-\lambda N_j+o(N_j))
~~~

as an upper bound, by convolution with the previous product. Since $\log(2D_j)=(\kappa\lambda+o(1))N_j^2$ and $\lambda>c\sqrt{\kappa\lambda}$, this gives the required tail, with zero coefficients in the gaps. Even the global unit prefactor holds by starting sufficiently far out, since the displayed bounds are uniform under the two recursive inequalities.

To preserve the events, fix $j$ and use the continuous penalty $(\beta-\max_b A_b)_+^2$ at that stage, where the subscript means positive part. For every $s\ge j$, after multiplying by $Q_s^*$, this penalty is bounded by the product with stage $j$ replaced by

~~~math
\frac1{H_j}\sum_b(A_b-\beta)^2P_b .
~~~

The replacement has the same support enclosure, so the product integral is exactly $\sigma^2/l_{N_j}$. Pass to the weak limit **at fixed stage**. The probability of $\max_b A_b\le\beta-\eta$ is at most $\sigma^2/(\eta^2 l_{N_j})$, summable in $j$. Almost surely at every sufficiently late stage some base has $A_b>1-3\eta$. Its original star discrepancy exceeds $\kappa(1-3\eta)-w>\epsilon$, using only times 1 through $l_{N_j}$. Every natural-order index is then at most $2H_j$, so all four lower limits are at most $\lambda<I$. This proves the claimed floor with one positive normalized law for each such $c$.

## 10. What fails for unrestricted weights

**Absolute sums.** The [GF-740 last-block estimate](../../phase103/Thresholds/README.md#paying-for-fourier-coefficients) charges up to $68(e^t-1)L+O(\log^3 m)$ per row. At $\log b\asymp\epsilon^2m$ and $L\asymp m$ the available exponent at coefficient $C\sqrt\epsilon$ is of order $C\epsilon^{3/2}m$. There is an intrinsic cost in majorizing the *full* normalized tilt on the product torus. If a continuous function with absolutely summable Fourier coefficients and bounded mean majorizes $e^{\tau S}/Z_p(\tau)^n$ pointwise, integrate out all but a final $h$ sites under product length and put those sites inside the arc. The surviving nonconstant absolute sum is at least

~~~math
\exp((\tau-\log Z_p(\tau))h)-O(1).
~~~

Here $\tau-\log Z_p(\tau)\ge(1-p)\tau-\tau^2/8\ge0.99\epsilon$ by Section 2. For $h$ proportional to $m$ this rules out the desired uniform saving by that absolute-sum estimate.

**Positive semidefinite test.** Try pairing frequencies $\xi_u$ in a row before taking absolute values. For coefficients $a_u$ the integrated square is $a^*Ga$ with

~~~math
G_{uv}=\widehat\mu(\xi_u-\xi_v),\qquad G_{uu}=1.
~~~

This is a positive semidefinite Gram matrix of characters. If there are $r$ frequencies and at most $s$ other entries per row with difference of magnitude below $R$, a row-sum bound gives

~~~math
\lambda_{\max}(G)\le 1+s+(r-1-s)T_\mu(R).
~~~

Indeed apply the eigenvector equation at its largest coordinate. Coincidences and small differences cost up to one each. Even with $s=0$, positive semidefiniteness permits large eigenvalues, as the following example shows for the actual tail class.

Fix any constant $C>0$, then fix $\epsilon$ small enough that $c=C\sqrt\epsilon<0.99$. For every $m\ge3$ set $b_m=\lceil e^{\epsilon^2m}\rceil$, $R_m=b_m^m$, and

~~~math
w_m=m^{-2}e^{-c\sqrt{\log R_m}},\qquad
F_R(y)=R^{-1}\left|\sum_{j=0}^{R-1}e(jy)\right|^2.
~~~

Take the single density $1-\sum_m w_m+\sum_m w_m F_{R_m}$, nonnegative with integral one. For $k\ne0$ the coefficients are sums of $w_m(1-|k|/R_m)_+$, hence obey the global unit bound since $\sum_{m\ge3}m^{-2}<1$. Use all binary digit vectors on times $\lceil m/2\rceil,\ldots,m-1$ with $\xi_u=\sum_i u_i b_m^i$. Nonzero differences have magnitude at least $b_m^{\lceil m/2\rceil}$ by divisibility and uniqueness and at most $R_m/(b_m-1)\le R_m/2$ eventually. Thus there is no small-difference loss at that lower cutoff, yet every off-diagonal entry is at least $w_m/2$. Testing the constant vector gives

~~~math
\lambda_{\max}(G)\ge1+(2^{\lfloor m/2\rfloor}-1)w_m/2.
~~~

More directly, on $[0,1/(6R_m)]$ the density component $F_{R_m}$ is at least $R_m/4$ and every retained **unshifted** point hits $[0,p)$. The unrestricted normalized moment there contributes at least

~~~math
\frac{w_m}{24}\exp((\tau-\log Z_p(\tau))(m-2)).
~~~

This grows exponentially since $\sqrt{\log R_m}/m\to\epsilon$. A uniform full-moment comparison at this scale is therefore false. The law is absolutely continuous and inherits the almost-sure discrepancy law from length measure, which itself satisfies the sufficient bound. These are limitations of a method. The threshold obstruction in Section 9 instead uses actual strict failures along infinitely many lengths.

For related distinctions see [GF-699, Proposition 3.3 and §4](../../phase96/Saturation/README.md) on support loss and correlated stages, [GF-711, Theorem 3.2](../../phase97/Structural/README.md) on the half-tolerance variational restriction and [GF-733](../../phase102/Sharpness/README.md#the-negative-part-assumption-has-a-cost) on the incompatible early-success and small-negative-part premises under uniform critical decay. No such negative-part premise, random-phase hypothesis or square summability of the measure coefficients is used here.
