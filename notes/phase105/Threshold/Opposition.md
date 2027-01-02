# One measure with early failures

**Paper proof.** Work in natural order, trial j using base j+1. The [first failing index](Sufficiency.md) uses N samples beginning at time zero, strict discrepancy above the tolerance and infinity if all pass. Star uses initial half-open intervals, extreme all half-open intervals. Frozen takes the infimum over later or equal sample sizes with the original tolerance, moving uses the tolerance at each new size. Fix $0<a<1/2$, $\epsilon=N^{-a}$, $S=N^{1-2a}$, $0<\beta\le1/2$ and $c>0$. All logarithms are natural. At the boundary $\beta_*=(1-2a)/(2-3a)$ write $c_*=2^{1-\beta_*}$. We prove:

* If $\beta<\beta_*$ the lower limit of $\log J/S$ can be zero almost surely.
* If $\beta=\beta_*$ and $c<c_*$ it can be at most $c^{1/(1-\beta)}<2$ almost surely.

Here one law for the specified parameters works simultaneously for both discrepancies and the instantaneous, frozen and moving indices. The moduli of its integer Fourier coefficients satisfy the global bound $\exp(-c(\log |h|)^\beta)$ for $h\ne0$. The conclusion concerns the lower limit. It does not disprove any upper-only guarantee.

## The forcing stage

Adapt the separated products of [GF-689](../../phase95/Critical/README.md) and [GF-745 §9](../../phase104/Cancellation/README.md). A continuous **penalty** lets us use Fejér densities without a polynomial lower approximation to the shrinking interval.

Fix $K>1$, set $k=\lceil K\epsilon N\rceil<N$, $w=(K-1)\epsilon/4<1/2$, $\eta=(K-1)/(4K)$ and $d=\lceil N^4\rceil$. Use integer $H=\lceil e^W\rceil$ as specified below, always larger than $10d$. For $H\le b<2H$ take
~~~math
F(y)=\frac1d\left|\sum_{s=0}^{d-1}e^{2\pi i s(y-w/2)}\right|^2,\qquad
f(y)=\frac{1-\cos(2\pi(y-w/2))}{2w^2},
\qquad
P_b(x)=\prod_{i=1}^k F(b^i x).
~~~
Outside $[0,w)$ the circle distance to $w/2$ is at least $w/2$, so $f\ge1$ by the sine chord. Also $f\ge0$, $\int F=1$ and $\int fF=1/(2dw^2)$ by the first Fourier coefficient. With $A_b=k^{-1}\sum_{i=1}^k f(b^i x)$ define
~~~math
Q=H^{-1}\sum_b P_b,\quad R=H^{-1}\sum_b A_bP_b,\quad B=\min_b A_b .
~~~
All are nonnegative and $BQ\le R$. If $B<\eta$, some b has more than $(1-\eta)k$ hits among times 1 through k. Including every other sample, its star discrepancy at w exceeds
$(1-\eta)K\epsilon-w=(K+1)\epsilon/2>\epsilon$.
There is no boundary or equality concession.

## Spectral estimates

Both Q and R use frequencies $\sum_{i=1}^k u_i b^i$ with $|u_i|\le d$. The largest occupied power dominates the sum of smaller powers. Thus zero requires all digits zero and their integrals are respectively 1 and $1/(2dw^2)$. Their nonzero frequencies have magnitude between H (by divisibility) and $D=(2H)^{k+1}$ (by geometric summation). For fixed b and frequency the digit vector is unique by the same dominance for differences with bound $2d$. Each coefficient of $P_b$ has modulus at most one by positivity and integral one, regardless of phases.

For a nonzero frequency h, highest time i and leading magnitude $1\le u\le d$,
~~~math
\big||h|-ub^i\big|\le 2d b^{i-1},\qquad
\left|(|h|/u)^{1/i}-b\right|\le2d/u.
~~~
For the second inequality divide by $ub^i$ and take the positive root towards one. The sign is forced. Thus there are at most $kd(4d+1)$ possible bases and $|\widehat Q(h)|\le kd(4d+1)/H$. No exponential-in-degree constant enters.

## Choosing the lengths

Below the boundary choose
$\beta(1-a)/(1-\beta)<u<1-2a$ and $W=N^u$. Then $(\log(2D))^\beta=O_K(N^{\beta(1-a+u)})=o(W)$. At equality choose $\lambda$ between $c^{1/(1-\beta)}$ and 2 and K sufficiently close to one that $\lambda>c(K\lambda)^\beta$. Put $W=\lambda S$. Then $(\log(2D))^\beta\sim (K\lambda)^\beta S$. For $a=1/4$ this gives the transition at $2/5$, the subcritical interval $3\beta/(4(1-\beta))<u<1/2$ and critical counterexamples for $c<2^{3/5}$.

Choose successive lengths $N_j$ strictly increasing. Below the boundary K can stay fixed. At equality first specify $\lambda_j\downarrow c^{1/(1-\beta)}$ strictly inside the interval and choose $K_j>1$ as above for that stage. For the preceding product $L=\prod_{h<j}Q_h$, require
~~~math
H_j>10(1+\sum_{h<j}D_h),\quad
\|\widehat L\|_1\frac{k_j d_j(4d_j+1)}{H_j}
\le e^{-c(\log(2D_j))^\beta},\quad
(2d_j w_j^2\eta_j)^{-1}\le 2^{-j}.
~~~
These and all stage inequalities hold by increasing $N_j$ (so $d_j w_j^2\eta_j$ grows as a positive stage-dependent constant times $N_j^{4-2a}$) **after** the earlier product and the current parameters are fixed. Its Fourier norm is finite, the polynomial cost has logarithm $O_K(\log N)$ and the exponent margin tends to infinity at each stage. This absorbs every preceding factor even when the margin as a fraction of W shrinks.

Each partial product is a nonnegative probability density. In a zero sum of stage frequencies the latest nonzero stage would dominate all earlier ones. This argument also applies with any one R replacement. A new shell lies between $H_j/2$ and $2D_j$ in absolute value and is disjoint from every preceding shell. Its coefficients are bounded by the displayed convolution estimate. Take any weak limit on the compact circle. Each fixed frequency stabilizes, and the gaps have coefficient zero. Hence the claimed bound holds at **all** nonzero integer frequencies, and therefore at every tail cutoff at least one.

For a fixed j the continuous penalty $B_j$ has integral at most $1/(2d_jw_j^2)$ against every product through stage $s\ge j$ by replacing $Q_j$ by $R_j$. This inequality passes to the limit at fixed j. Markov and Borel–Cantelli give $B_j<\eta_j$ eventually almost surely. Thus the instantaneous star index is at most $2H_j$ on these horizons. Extreme discrepancy dominates star and either future infimum includes the starting horizon. Taking logarithms proves both assertions, since the indices start at one. This argument needs neither independent stage events nor a sign hypothesis on a perturbation. It supplies no conclusion for a fixed named input.
