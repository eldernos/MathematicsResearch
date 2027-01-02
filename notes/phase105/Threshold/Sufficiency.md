# Moving precision under integer Fourier decay

**Paper proof.** Let a probability on the circle satisfy $|\widehat\mu(h)|\le C\exp(-c(\log|h|)^\beta)$ for integer $|h|\ge H_0$, $c>0$, $0<\beta\le1/2$. All logs are natural. Sample $b^ix\bmod1$ for $0\le i<N$, comparing frequencies of half-open intervals with their lengths. Star discrepancy uses initial intervals only. A failure is strict excess of the absolute error above $\epsilon$, with equality passing. J is the first failing trial in a predetermined injective list of integer bases at least two, indexed from one, with infinity allowed. In natural order the trial number is the last consecutive passing base endpoint. Events are Borel by approximation of interval endpoints from below with rationals, including zero.

Write
~~~math
S=N\epsilon^2,\qquad R(N,\epsilon)=S^{1-2\beta}\epsilon^\beta,\qquad
D_\beta=\frac{40\cdot10^6(1+1/\beta)}{1-2^{-\beta}},\qquad
A_\beta=8\cdot5^\beta D_\beta.
~~~
On one full-measure event per predetermined countable collection of lists, for both discrepancies and **all** positive schedules with
~~~math
\epsilon_N\to0,\qquad S_N/\log N\to\infty,\qquad
\limsup_N R(N,\epsilon_N)<c/A_\beta,
~~~
the instantaneous and frozen indices have logarithms asymptotic to $2S_N$. The moving index has logarithm asymptotic to $2\inf_{m\ge N} S_m$. Frozen takes the infimum of $J(m,\epsilon_N)$ for $m\ge N$, moving uses $J(m,\epsilon_m)$ instead. The list must be fixed before selecting the sample.

At $\beta=1/2$, R is $\sqrt\epsilon$, so every positive coefficient works. At $a=1/4$ with $\epsilon_N=N^{-a}$, R is $N^{1/2-5\beta/4}$, giving every positive coefficient above $2/5$ and e.g. $2A_\beta$ at equality. In general the power of N is $1-2a-(2-3a)\beta$. Above $(1-2a)/(2-3a)$ any positive c suffices. At equality the proof requires $c>A_\beta$. Both forms of persistence then use the same scale S. The [opposing construction](Opposition.md) leaves a gap between the necessary and sufficient coefficients at equality.

## Uniform local comparison

Use [the audited brackets](Audit.md) of [GF-745](../../phase104/Cancellation/README.md). The following gives the dependencies needed to reuse them. For a local length $m\le N$ use $P=m\epsilon^2\ge12\log N$, $R(m,\epsilon)\le c/A_\beta$, $\epsilon\le10^{-3}$. Choose integer $q>3/\beta$, $r=\lceil(\log m)^q\rceil$, and retain $i=r+j$ for $1\le j\le n=m-r-1$. Here $(r+4)/(m\epsilon)\le(r+4)/\sqrt m=o(1)$ uniformly as the minimum m tends to infinity. For one row allow actual powers $b^{a+di}$ with $a\ge0$, $d\ge1$, $d\log b\ge P/5$, $b^d\ge m^{20}$. For two rows use $m=N$, $a=0,d=1$, bases at least $H=\lceil e^S\rceil$ and the separation below.

At each retained coordinate add independent noise with density proportional to the $2m$-th power of the modulus of the normalized geometric sum of length $m^{14}$. Its bandwidth is $K=m(m^{14}-1)$, and the probability any noise in up to two rows exceeds $\delta=m^{-12}$ in circle distance is at most $\ell_m=6m^{15}m^{-4m}$ by [GF-745 §2](../../phase104/Cancellation/README.md). Both rows use the same x. For every nonzero frequency pattern of magnitudes at most K with highest actual occupied time i require combined absolute frequency at least $H^{i-1}$ for a separated pair. In one row lower powers cost at most $K/(b^d-1)$ times the leading power, leaving at least $b^{a+di}/2\ge\exp(P(i-1)/5)$ eventually. Hence at last occupied dyadic block $L\le j<2L$ the guaranteed log frequency is at least $P(r+L-1)/5$. Use zeros at omitted times throughout.

Let X on a block be its shifted hit count minus its size times the arc length v. The last block may be short. For every row require $|X|\le1000\epsilon m$ on all blocks with $L>\epsilon m$, defining G independently of tilt. If Y counts all shifted hits across h rows, $h=1,2$, for $0\le t\le8\epsilon$ we claim
~~~math
E[1_G e^{tY}]=Z_v(t)^{hn}(1+O(m^{-8})),\qquad
\Pr(G^c)\le e^{-10P},\qquad Z_v(t)=1+v(e^t-1).
~~~
All constants and onsets here can depend on the law, c, $\beta$ and q. No dependence on a fixed positive lower bound for the tolerance is needed.

Indeed the audited signed estimates require only $P\ge1$ and the displayed tilt range for their independent means and Taylor errors. For early blocks take $A_L=1000(\epsilon L+\log m)$, for late blocks $A_L=10^6P(1+\log(L/(\epsilon m)))$. Ordinary normalized upper means differ from one by at most $e^{-4A_L}+3e^{-100P}$, and gap or escape marks have means at most $e^{-4A_L}+e^{-100P}$ with the original denominator. This is summable over the $O(\log m)$ factors with error $O(m^{-30})$ under $P\ge12\log N$. Later zero modes thus cost at most two in product.

At $x_L=L/(\epsilon m)$ the identity $R(m,\epsilon)(PL)^\beta=P x_L^\beta$ dominates the early cost $\epsilon L=P x_L$ for $x_L\le1$, and for $x_L>1$ integrate $1/u\le u^{\beta-1}$ from one to $x_L$ to obtain $1+\log x_L\le(1+1/\beta)x_L^\beta$. Charging all blocks through L in both rows gives, for large m,
~~~math
20\sum A_{L'}\le D_\beta R(m,\epsilon)(PL)^\beta+120000(\log m)^2 .
~~~
The first term takes at most one eighth of the decay payment $c[P(r+L-1)/5]^\beta$. Its minimum tends past the onset, and one quarter pays $120000(\log m)^2+60\log m+\log(2+2C)$ since $q\beta>3$. Thus the remaining layer is at most $m^{-60}$ times the exponential of minus half the payment. For the standalone Q mark of the audit only its own late block can be occupied, where half the payment is at least $4D_\beta P$. This pays the exponential escape estimate even after summing over blocks. Summing layers and then the single-mark products and applying the audited nonnegative telescoping and on-band relative comparison proves both claims. In particular the additive cost per tested arc in the lower argument is exponentially small in P.

## Lower bound, including polynomially small bases

An extreme deficit is a positive excess on the complementary half-open circular arc. In both cases work with this positive excess. Fix rational $0<\rho<1$. At each N test every grid tolerance $\epsilon=\sqrt{j/N}$ with integral $j\ge B_\rho\log N$, $\epsilon\le10^{-3}$ and $R(N,\epsilon)\le c/A_\beta$. Here $B_\rho$ can be taken as $\max(3200e^{60},200/\rho,10^7/\rho^2)$.

For bases through $N^{40}$ repeat [the even-moment proof](../../phase104/Moving/README.md#lower-bound-at-the-single-logarithm) with delay $l=\lceil(\log N)^q\rceil$. In brief, round outward on the circle at mesh $1/N$ after complementing a deficit. Enlarge by $N^{-2}$ on both ends and convolve with the Fejér kernel of order $N^5$. Adding $1/(2N^3)$ pays the kernel mass beyond that radius. This majorizes at endpoints with excess mean at most $3/N^2$. The centered polynomial f has variation at most two, supremum at most one and coefficient sum in absolute value at most $2N^5$. For uniform length the transfer operator averaging over b preimages gives $\|\mathcal L^h f\|_\infty\le2b^{-h}$ by cell oscillations. With $g=\sum_{h\ge1}\mathcal L^h f$, the difference $f+g-g\circ T_b$ is bounded by five and has zero preimage average. The chord bound on its exponential, iterated by conditioning on the next point, gives log moment at most $25Nt^2/2$. Telescoping costs four in the sum. Integrating the resulting Gaussian tail gives the bound $(400kN)^k$ for the uniform moment of order $2k$ of the retained sum of f, $k=\lceil\log N\rceil$.

All surviving nonzero frequencies in this power are multiples of $b^l$. Thus the transfer error is at most $C(2N^6)^{2k}\exp(-c(l\log2)^\beta)$, smaller than every inverse power of N. The rounded excess forces a centered sum above $N\epsilon-2-l-3/N\ge N\epsilon/2$ eventually. Markov costs at most $(1600k/S)^k+O(N^{-60})$ per arc, hence $O(N^{-8})$ in total after the $N^{42}$ union.

For $z=\log b>40\log N$ use step one. If $z>S$ keep the full length. Otherwise put $u=z+6\log N$, $m_0=\lceil2u/\epsilon^2\rceil$. Keep lengths at most $m_0$ intact. For a longer row take blocks of length $m_0$ merging the final remainder into the last full block. Keep the original offset a of each block. Split blocks have $2u\le P\le4u+2\epsilon^2\le5z$, and intact rows satisfy the same upper bound when $z\le S$. All local lengths tend to infinity with $P\ge12\log N$, and $R(m,\epsilon)\le R(N,\epsilon)$.

Some block has the full excess by weighted averaging **before** omissions. Round out on its $1/m$ grid, then enlarge by $\delta$ at each end, allowing saturation. With no excessive noise, for this arc of length v the shifted count is at least $m(v+\epsilon)-r-4$. Use $t=4\epsilon$ and $\log Z_v(t)\le vt+t^2/8$ by the tilted variance bound. The restricted comparison and Markov cost
~~~math
\ell_m+e^{-10P}+(1+O(m^{-8}))\exp(-2P+4\epsilon(r+4))
\ll \exp(-(2-\rho/2)P).
~~~
Thus the split union over **all** such bases costs $O(N^3 N^{-18}\sum b^{-3})$ including blocks and arcs. Among the first $\lfloor e^{(2-\rho)S}\rfloor$ trials intact rows cost $O(N^2 e^{-\rho S/2})$.

## Upper bound by a restricted score

Keep bases at least $H=\lceil e^S\rceil$ in the first $\lceil e^{(2+\rho)S}\rceil$ trials. Their count M is asymptotic to $e^{(2+\rho)S}$ by injectivity. Use independent noise for each base on the same x. For the shifted arc $[\delta,1/2-\delta)$ of length v set
~~~math
t=(4+\rho/8)\epsilon,\qquad h=\rho\epsilon/128,\qquad
p=(\log Z_v)'(t).
~~~
Since $v=1/2-2\delta$, $p=1/2+t/4+O(t^3+\delta)$ and
$tp-\log Z_v(t)\le t^2/8$ by integrating the variance bound. Restrict the grid further to $\epsilon\le\epsilon_\rho$ small enough that $p-h\ge1/2+\epsilon+\rho\epsilon/64$ eventually, using $\delta=o(\epsilon)$. Define the score as $e^{tY}/Z_v(t)^n$ on G, no excessive noise, and $|Y/n-p|\le h$, zero elsewhere. Positive score forces more than $N(1/2+\epsilon)$ original hits since $n\rho\epsilon/64>r+1$ eventually. The score is capped by
$\exp(n(t^2/8+th))\le\exp((2+\rho/2)S)$.

The first moment is $1+O(N^{-8}+\exp(-\rho^2 S/50000))$. Indeed the restricted moment applies also at $t\pm h$ with unchanged G, and exponential Markov loses at most $(1+O(N^{-8}))\exp(-7nh^2/8)$ per side by the second derivative bound. The extra noise deletion costs at most $e^{8\epsilon N}\ell_N$. For a separated pair the joint moment is bounded above by $1+O(N^{-8})$ by dropping the band and noise conditions but retaining both G restrictions.

For clarity the [partner argument](../../phase102/Upper/README.md#the-top-two-terms) counts $O(MN^2K^3)$ exceptional ordered pairs including the diagonal. If $b>b'$ fail separation, both rows are occupied by single-row dominance. For highest times i,j the residual is below $H^{\max(i,j)-1}\le (b^i+(b')^j)/b'$. Lower terms cost at most $K/(b'-1)$ times that sum of powers. The two leading terms therefore have opposite signs and magnitudes X,Y with $|X-Y|\le 2K(X+Y)/(b'-1)$. Thus $|X/Y-1|\le8K/(b'-1)$ eventually. For fixed larger base, times and two magnitudes of the leading integer coefficients, the smaller base is within $16K$ of a specified positive root, by taking the j-th root towards one. This counts the exceptions also when most early coefficients are padded zeros.

Charge an exception one cap times **one first moment**. Subtracting the squared mean from the second moment of the sum and dividing by the squared mean bounds the no-success probability by
~~~math
O\left(N^{-8}+\exp(-\rho^2 S/50000)+N^{47}e^{-\rho S/2}\right).
~~~
No independence across bases is required.

## One event and both future tests

Even after the extra factor N for the grid, all errors are summable by the choice of $B_\rho$. Borel–Cantelli and countable intersection over lists and rational slacks give an event on which eventually at every admissible grid point $\log J$ lies between $(2-\rho)j$ and $(2+\rho)j+\log2$. Extreme fails no later than star. Monotonicity in tolerance interpolates with floor and ceiling of S, eventually available for every admitted schedule by the strict limsup margin. Moving persistence follows by taking the future infimum of these bounds.

For frozen persistence one must avoid applying the grid at inadmissible future scales. Put $\alpha=(1-2\beta)/(2-3\beta)$, so $0\le\alpha<1/2$. At horizon $m\ge N$ use the **smaller** tolerance $\epsilon_N(N/m)^\alpha$. Its R is exactly $R(N,\epsilon_N)$ and its scale is $S_N(m/N)^{1-2\alpha}$. The scale divided by $\log m$ is minimized at N for all large N, by differentiation. The tolerance stays small. Thus the same lower grid bound applies uniformly and yields at least $(2-\rho)\lfloor S_N\rfloor$ for the log of every future frozen index. The instantaneous upper bound suffices. Let $\rho$ tend to zero. For power schedules the simpler squeeze between moving and instantaneous already works.

The proof still pays for every horizon, so does not reach a maximal estimate near the iterated logarithm. Retuning the numerical bracket cost alone does not close the critical coefficient gap. The averaging over the law enters in bounding nonzero Fourier modes. A point mass has modulus one there, even at a normal number.
