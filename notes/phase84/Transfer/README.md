# Phase 84 C2 · Block permutations for logarithm and paired Machin subsums

**Theorem (Paper proof).** Let $(a_m)$, indexed by positive odd integers, be one of the following series, and let $S=\sum_m a_m$.

| Series | Weight at odd index $m$ | Sum $S$ | Shell radix $q$ |
| --- | --- | --- | --- |
| Odd geometric logarithm, integer $q\ge2$ | $2/(m q^m)$ | $\log((q+1)/(q-1))$ | $q$ |
| Paired Machin | $(-1)^{(m-1)/2}(16/(m5^m)-4/(m239^m))$ | $\pi$ | $5$ |

Fix a compact set $C$ of upper box dimension zero and a countable real field $F$ containing $S$. The block law below almost surely partitions the indices into infinite classes of density zero. On the same probability-one event, for every bounded nonconstant sequence of integer label coefficients $(c_i)$ and every $y\in C\cup\{0\}$, the number $y+\sum_m c_{\lambda(m)}a_m$ is normal in every integer base $b\ge2$. In particular every nonempty proper union of classes gives an absolutely normal subsum. For Machin the choice at each index takes or leaves the **whole signed pair**.

More generally, after observing the partition choose integer columns $v_i\in[-H,H]^d$ for any fixed finite $d,H$, and set

~~~math
X=\sum_m a_m v_{\lambda(m)},\qquad V=\mathrm{span}_{\mathbb R}\{v_i-v_0:i\ge0\},\qquad A=S v_0+V.
~~~

For every $f=P/Q$ over $F$ whose denominator restricts to a nonzero polynomial on $A$ and whose restriction to $A$ is nonconstant, $Q(X)\ne0$ and $y+f(X)$ is absolutely normal for every $y\in C\cup\{0\}$. This includes polynomials with $Q=1$. Uniformity of character averages is specified below for each fixed test and separated stratum. The law serves all integer observation bases, including $b=2$ for arbitrarily large fixed $q$.

The construction is an analogue of [LS-29](../../phase81/Partitions/README.md) and [LS-31](../../phase82/Nonlinear/README.md). The proof below derives the estimates for these weights. It uses the elementary Weyl criterion, which equates vanishing nonzero integer character averages with uniform distribution on the torus. Trigonometric polynomials approximate continuous periodic functions uniformly, and continuous upper and lower approximations to interval indicators give the interval frequencies. Testing intervals with base-$b$ endpoints gives all digit word frequencies.

## 1. Weights and shell law

Integrating the geometric series for $1/(1-t^2)$ from zero to $1/q$ gives the odd logarithm identity, including $S=\ln 3$ at $q=2$. For Machin, integrating $1/(1+t^2)$ gives the arctangent expansions. If $\vartheta=\arctan(1/5)$, the double angle formula gives $\tan(2\vartheta)=5/12$ and $\tan(4\vartheta)=120/119$. The tangent of $4\vartheta-\arctan(1/239)$ is one, since $120\cdot239-119=119\cdot239+120$. This angle is positive and below $4/5<\pi/2$, so it equals $\pi/4$. Both individual arctangent series converge absolutely by comparison with geometric series. The two terms at each odd $m$ are grouped first, and labels are then assigned to these signed weights. The sign is positive for $m\equiv1\pmod4$ and negative for $m\equiv3\pmod4$.

Use $a_m=c\sigma_m(1-\rho_m)/(m q^m)$, with $(c,\sigma_m,\rho_m)=(2,1,0)$ for the logarithms and $(16,(-1)^{(m-1)/2},(5/239)^m/4)$ for Machin. For odd $m\ge3$ the logarithmic ratio $a_{m-2}/a_m$ is exactly $q^2m/(m-2)\in(q^2,3q^2]$. The signed Machin ratio is

~~~math
\frac{a_{m-2}}{a_m}=-\frac{25m}{m-2}\frac{1-\rho_{m-2}}{1-\rho_m},
\qquad \frac{127}{128}\frac{25m}{m-2}\le\left|\frac{a_{m-2}}{a_m}\right|\le\frac{25m}{m-2}.
~~~

Here $m_0=1$ suffices for $0<\rho_m\le 1/128$ and $\rho_m\le 5^{-2m}/4$, since $5/239<1/32$ and $5/239<1/25$. The magnitude ratio is also strictly greater than 25: $\rho_{m-2}\le 5^{-2(m-2)}/4<2/m$, using $25^{m-2}\ge m$ for $m\ge3$ by induction. Within one sign class the ratio over four index units is the product of two successive magnitude ratios. In both families, for integer $t\ge0$ the absolute tail is bounded by summing over all integers above $t$:

~~~math
\sum_{m>t}|a_m|\le T\frac{q^{-t}}{t+1},\qquad T=\frac{c}{q-1}.
~~~

Write $C_0=C\cup\{0\}$, $N=q^r$ for $r\ge1$, and $H_r$ for the natural logarithm of the size of a minimal internal radius-$q^{-(q+1)N}$ net of $C_0$. Upper box dimension zero implies $H_r=o(N)$ by using external covers at half the radius and choosing a point of $C_0$ in each nonempty ball. Choose any nondecreasing positive integer sequence $K=K_r$ with

~~~math
K_r\longrightarrow\infty,\qquad K_r\le r/4\text{ eventually},\qquad
K_r(H_r+\log N+1)=o(N). \tag{S}
~~~

For instance take the integer part of the tail infimum of $\min(r/4,\sqrt{N/(H_r+\log N+1)})$, raised to at least 1. Both entries in the minimum tend to infinity, and the square-root bound gives the last limit. For $C_0=\{0\}$ one may take $K_r=\max(3,\lfloor r/4\rfloor)$, including for $q=2$ in every observation base.

The first odd index in $[N,qN)$ is $a=N+\mathbf1_{2\mid N}$. The endpoints have the same parity, giving exactly $L=(q-1)N/2$ slots $a+2j$, $0\le j<L$. Put $w=\max(1,\lfloor K/3\rfloor)$, $Q_0=\lfloor L/w\rfloor$, $s=L-Q_0w$, and $E=a+2Q_0w$. In each of the $Q_0$ consecutive full blocks of $w$ slots independently permute labels $0,\dots,w-1$ uniformly. Give the $s$ remainder slots labels $0,\dots,s-1$ in order. Assign the finitely many $m<q$ label zero. Each label eventually occurs once in every full block. For a fixed label and any (possibly partial) shell, the count is at most the number of visited slots divided by $w$, plus two for a partial block and remainder. Given $\epsilon>0$, late shells have $1/w\le\epsilon$ and the number of shells through index $x$ is $O_q(\log x)$. This proves zero density through all real cutoffs and infinitude of each class. For every partial sum ending in shell $r$, all labels used are below $w_r$ by monotonicity.

## 2. Observations, cuts and phase errors

Fix $b\ge2$, $\alpha=\log_q b>0$ and a character $h\in\mathbb Z\setminus\{0\}$. Use $e(t)=\exp(2\pi it)$ and take integers $n\ge0$ with $N\le x=\alpha n<qN$. The factor $b^n=q^x$ puts the order-one slot near $x-r$, since $q^r=N$ compensates for the $1/m$ in the weights. Use the even center and inclusive cuts

~~~math
B_n=2\lfloor(x-r)/2\rfloor,\quad \theta_n=x-r-B_n\in[0,2),\quad
l_n=B_n-2K,\qquad u_n=B_n+K.
~~~

Retain $l_n\ge N$ and $u_n<\min(E,qN)$. Rejected starts satisfy $x<N+r+2K+2$ or $x\ge qN-2s-K$, since $E=qN+\mathbf1_{2\mid N}-2s$. In any prefix at most $(r+3K+2+2s)/\alpha+2$ starts are rejected. This uses lattice spacing $\alpha$ in the $x$ coordinate. The entire shell has at most $(q-1)N/\alpha+1$ observations.

There are exactly $K$ odds in $(l_n,B_n]$, namely $m=B_n-(2i+1)$ for $0\le i<K$. Their first slot coordinate is the integer $(l_n+1-a)/2\ge0$ for both shell parities. The next multiple of $w$ lies at most $w-1$ slots farther on. Since $2w-1\le K$, the block $J_n$ starting there is complete and lies in the window, in particular before $E$. Its exponents $i$ are a reversed interval $I_n$ of length $w$ in $[0,K)$. Let $\mathcal F_t$ reveal each entire permutation whose first slot is at or before $t$. Then $J_n$ is independent of $\mathcal F_{l_n}$ and fully revealed by $\mathcal F_{u_n}$. The deterministic remainder and initial slots require no revelations.

Put $D=H\sqrt d$, $X_t=\sum_{m\le t}a_m v_{\lambda(m)}$, $R=X_{N-1}$, $L_n=X_{l_n}$ and $Y_n=X_{u_n}-L_n$. Absolute convergence gives $X\in A$. For a $C^2$ test $f$ on a neighborhood of the box $[-HT,HT]^d$, take bounds $G,J$ for its gradient and Hessian operator norm there. The box contains every partial sum and endpoint by the tail bound at $t=0$. Factoring $q^{x-l_n}=Nq^{\theta_n+2K}$ and $q^{x-u_n}=Nq^{\theta_n-K}$ gives

~~~math
\|X-R\|,\ \|L_n-R\|+\|Y_n\|\le DTq\,q^{-N}/N,\qquad
b^n\|Y_n\|\le DTq^2 q^{2K},\qquad
b^n|f(X)-f(X_{u_n})|\le GDTq^2 q^{-K}.
~~~

The sum of the two norms uses disjoint parts of the absolute tail from $N$. Taylor's formula with the exact intercept $f(L_n)$ and shell-frozen slope $g=\nabla f(R)$ gives

~~~math
b^n|f(X_{u_n})-f(L_n)-g\cdot Y_n|
\le b^n J(\|L_n-R\|+\|Y_n\|/2)\|Y_n\|
\le JD^2T^2 q^3\,q^{-N}q^{2K}/N.
~~~

For Machin even the *entire* secondary component in $(l_n,u_n]$, summed in absolute value and scaled by $b^n$, costs at most $Tq^2 q^{2K}\rho_N\le (Tq^2/4)q^{-K}$, defining $\rho_N=(5/239)^N/4$ also for even $N$. This follows from $3K\le2N$ on late shells. A column bound contributes a factor $D$, and a frozen slope adds $G$. In the proof the true paired weights remain in the partial sums and intercept. We use this secondary estimate only to bound the error in the oscillation calculation or, equivalently, to allocate it within the $q^{-K}$ phase budget. Passing from a change in turns to a change of phase costs at most $2\pi$ times its modulus.

## 3. Oscillation on a moving block

Put $v_n=x/N$, $t_n=q^{\theta_n}/v_n$ and $M_n(\xi)=w^{-1}\sum_{m\in J_n}e(\xi b^n a_m)$ for real $\xi$. On $J_n$, $q^{x-m}=Nq^{\theta_n+1}q^{2i}$ and $|x-m|\le r+2K+2$. The Machin sign is $(-1)^{B_n/2-1}(-1)^i$, since $(m-1)/2=B_n/2-1-i$. For an integer interval $I\subset[0,K)$ define

~~~math
p_I(t)=\sum_{i\in I}e(cq\tau_i q^{2i}t),
\qquad \tau_i=1\ \text{for the logarithm},\quad \tau_i=(-1)^i\ \text{for Machin}.
~~~

Replace $1/m$ by $1/x$ and drop the Machin secondary component. The overall sign depending on $B_n$ only conjugates the approximating sum. Using $m,x\ge N$, $q^{\theta_n}<q^2$, and the geometric sum gives

~~~math
\left|\,|M_n(\xi)|-w^{-1}|p_{I_n}(\xi t_n)|\,\right|
\le\frac{2\pi|\xi|cq^3(q^{2K}-1)}{w(q^2-1)}
\left(\frac{r+2K+2}{N}+\rho_N\right). \tag{1}
~~~

The two Machin residue classes modulo four in $m$ correspond to the even and odd $i$ sums, in either order. Their frequencies are positive and negative integral progressions, respectively, with no duplicates. Orthogonality on one period, including across these classes, gives $\int_0^1|p_I|^2=|I|\le K$. Also $|p_I|\le K$ and $|p_I'|\le U q^{2K}$ with $U=2\pi cq/(q^2-1)$. For $|\xi|\ge\delta>0$ the integral of $|p_I(\xi t)|^2$ on any subinterval of $[1/q,q^2]$ is at most $D_\delta K$, where $D_\delta=q^2+2/\delta$. Substitute $\xi t$, allowing two incomplete periods, and divide by $|\xi|$.

For the observation mesh put $J_0=\lfloor\sqrt N\rfloor$. Among the $J_0+1$ fractional parts of $j\alpha/2$, $0\le j\le J_0$, two lie in the same one of $J_0$ equal bins. This gives integers $1\le k\le J_0$ and $a'\in\mathbb Z$ with $|k\alpha-2a'|\le2/J_0$. On $n=z+kj$ the spacing in $v$ is $\Delta=\alpha k/N$. Set $A'=(\alpha-2a'/k)N/\alpha$ and $c_z=2a'z/k-r$. Then $c_z+A'v_n=x-r-2a'j$, and
$\Delta(1+|A'|)\le(\alpha+4)/\sqrt N$ since $J_0\ge\sqrt N/2$.

On $[1,q]$ reduce $c_z+A'v$ modulo two to $\theta(v)\in[0,2)$ and set $T_z(v)=q^{\theta(v)}/v$. This agrees with $t_n$ at the samples. There are at most $(q-1)|A'|/2+1$ interior resets of $\theta$ on $[1,q]$ if $A'\ne0$ (giving at most $(q-1)|A'|/2+2$ smooth pieces), and none if $A'=0$. Between resets, $1/q\le T_z\le q^2$, $T_z'=T_z g_0$ where $g_0=A'\log q-1/v$, and $g_0'=1/v^2\ge1/q^2$.

- If $|A'|\ge4$, then $|g_0|\ge|A'|/4$ since $\log q\ge\log 2>1/2$. There are at most $q|A'|$ smooth pieces, each with integral of $|p_I(\xi T_z)|^2$ at most $4qD_\delta K/|A'|$ by substitution.
- If $|A'|<4$, the region $|g_0|<K^{-1/2}$ has length at most $2q^2 K^{-1/2}$, charged at height $K^2$. Outside it, at most $4q+4$ monotone pieces remain and $|T_z'|\ge K^{-1/2}/q$. Each contributes at most $qD_\delta K^{3/2}$ by substitution.

Thus $G_z(v)=|p_I(\xi T_z(v))|^2$ has integral at most $C_1K^{3/2}$ for $C_1=4q^2D_\delta+2q^2+(4q+4)qD_\delta$. On smooth pieces its derivative is bounded by $2KU|\xi|q^{2K}q^2(1+\log q)(1+|A'|)$. Allow two jumps of size $K^2$ per reset to cover exact sample hits. The error between $\Delta\sum G_z(v_n)$ and the integral is bounded by $\Delta$ times total variation plus $3\Delta K^2$. Integrate the oscillation on each full mesh cell between samples, and charge the two boundary gaps and last sample separately. An empty mesh has interval length at most $\Delta$. Since $K\le q^{2K}$ the error is bounded by $\Delta(1+|A'|)C_2|\xi|Kq^{2K}$ for $C_2=2U(q-1)q^2(1+\log q)+(q+7)/\delta$. Sum over the $k$ residues using $k/\Delta=N/\alpha$ to get

~~~math
\sum_{N\le\alpha n<qN}|p_I(\xi t_n)|^2
\le\frac{N}{\alpha}\left(C_1K^{3/2}+C_2(\alpha+4)|\xi|Kq^{2K}/\sqrt N\right). \tag{2}
~~~

Round both ends of the moving $I_n$ down to the grid $\lfloor jK/J_1\rfloor$, $0\le j\le J_1$, with $J_1=\lceil K^{1/8}\rceil$. The change costs at most $2\lceil K/J_1\rceil$ summands. Bound the squared rounded sum by the sum of squares over at most $(J_1+1)^2$ fixed intervals. Apply Cauchy–Schwarz with at most $M_{\mathrm{ret}}\le (q-1)N/\alpha+1$ starts, then (2) and $w\ge K/5$ for $K\ge3$. The bound for $N^{-1}\sum_{\rm retained}|M_n(\xi)|$ is $((q-1)/\alpha+1/N)$ times the right side of (1) plus

~~~math
O_{q,\alpha,\delta}\left(J_1^{-1}+K^{-1}+(J_1+1)
\left(K^{-1/4}+\sqrt{\frac{|\xi|q^{2K}}{K\sqrt N}}\right)\right).
~~~

Since $q^{2K}\le\sqrt N$, this is $O_{q,b,\delta,D_*}(K^{-1/8})$ on any fixed range $\delta\le|\xi|\le D_*$. Each bound holds for one frequency fixed across the shell sum. The finite lists in §4 may be frozen separately in each shell. A supremum chosen afresh at each observation would require another estimate.

## 4. Permutation sampling and exposure

Fix $d,H,f,b,h$, a deterministic restriction of columns to $[0,w)$ and a deterministic net point $y'$. For each retained $n$ set $Z_n=e(hb^n(y'+f(X_{u_n})))$ and $A_n=\mathbb E[Z_n\mid\mathcal F_{l_n}]$, using finite averaging of fresh permutations as the version at every past. All needed columns are in the restriction. By §2, replacing $f(X_{u_n})$ with $f(L_n)+g\cdot Y_n$ in this mean costs at most $2\pi|h|JD^2T^2q^3q^{-N}q^{2K}/N$. The modified phase factors into a known unit and independent block phases, since $g=\nabla f(R)$ is known at every retained lower cut. A partially included fresh block has mean of modulus at most one. The complete fresh $J_n$ gives the factor with turns $hb^na_m\,g\cdot v_{\lambda(m)}$.

Fix witness labels $u,v$ and $\eta>0$ and consider paths with $|\nabla f(X)\cdot(v_u-v_v)|\ge\eta$. Eventually $w>\max(u,v)$ and the frozen pair gap is at least $\eta/2$, since the change is bounded by $2DJ\|X-R\|$. Choose a modal column $v_*$ among the $w$ columns, breaking ties lexicographically. Its multiplicity $f_*$ is at least $w/(2H+1)^d$. At least one $i\in\{u,v\}$ satisfies $|g\cdot(v_i-v_*)|\ge\eta/4$. Choose the first such label before exposing any part of the fresh permutation. For the scalar linear case $f(x)=x$ one can instead take the first label different from the mode, whose difference has integer modulus at least one.

Expose positions of all labels except the $f_*$ copies of $v_*$ and the exceptional label. The remaining set $S_*$ of $s_*=f_*+1$ positions is uniform, because each subset has $(w-s_*)!$ exposed assignments with $s_*!$ completions. The exceptional label is uniform on $S_*$. Placing the modal column as a baseline throughout $S_*$ makes the conditional mean a unit times $s_*^{-1}\sum_{m\in S_*}z_m$, with $z_m=e(\xi b^na_m)$ and $\xi=h g\cdot(v_i-v_*)$. For $\mu=M_n(\xi)$, expanding the square with inclusion probabilities $s_*/w$ and $s_*(s_*-1)/(w(w-1))$ gives

~~~math
\mathbb E\left|s_*^{-1}\sum_{m\in S_*}z_m\right|^2
=|\mu|^2+\frac{w-s_*}{s_*(w-1)}(1-|\mu|^2)\le|\mu|^2+1/s_*.
~~~

Average over the exposures before applying Cauchy–Schwarz. The fresh-block factor is then bounded by $|M_n(\xi)|+(2H+1)^{d/2}/\sqrt w$. A single exposed subset can have mean of modulus one. For a given shell and restriction the frequencies lie in the list $h g\cdot a$ for integer $a\in[-2H,2H]^d$ with $|g\cdot a|\ge\eta/4$. There are at most $(4H+1)^d$ entries, with modulus between $|h|\eta/4$ and $2|h|DG$. Sum the bounds in §3 over that list to obtain $\sum_{\rm retained}|A_n|=o(N)$ uniformly on the separated stratum. For a scalar linear pattern, each fixed disagreement witness passes with threshold one. The estimate on the stratum is a consequence on each path. The probability argument uses the original unconditional sample space.

## 5. Concentration for every prefix and every fixed test

For the actual variables $Z_n$, the differences $Z_n-A_n$ have modulus at most 2, are measurable at $\mathcal F_{u_n}$ and centered at $\mathcal F_{l_n}$. Use progressions of integer stride

~~~math
p=\left\lceil\frac{3K+2}{\alpha}\right\rceil,\qquad
B_{n+p}-B_n\ge\alpha p-2\ge3K,\qquad u_n\le l_{n+p}.
~~~

On each progression the tower property gives martingale differences at the successive upper fields, starting at the first lower field. A progression has at most $(q-1)N/(\alpha p)+1\le(q+2)N/(3K)$ starts for $K\le N$. Also $p\le(5+\alpha)K/\alpha$ for $K\ge1$. If a shell prefix of the centered sum exceeds $\varepsilon N$ in modulus, some progression prefix has a signed real or imaginary component exceeding $\varepsilon N/(\sqrt2 p)$.

For a real centered increment $U$ bounded by 2, convexity bounds the conditional exponential moment at real $t$ by $\cosh(2t)\le\exp(2t^2)$, the latter by the power series. Iterating and optimizing the exponential Markov bound yields $\exp(-s^2/(8j))$ for a one-sided threshold $s$ on a prefix of length $j\ge1$. Union over progression endpoints (at most the shell count), four signed components, net points and deterministic restrictions gives failure probability at most

~~~math
4\big((q-1)N/\alpha+1\big)
\exp\left(H_r+dw\log(2H+1)-c_{q,\alpha}\varepsilon^2N/K\right),\qquad
c_{q,\alpha}=\frac{3\alpha^2}{16(q+2)(5+\alpha)^2}. \tag{3}
~~~

For each fixed $q$, (3) has a positive lower bound on its exponent coefficient at $\alpha=\log_q2$, since $\alpha/(5+\alpha)$ increases. The safe-start count and mesh normalization both carry $1/\alpha$, and the stride is of order $K/\alpha$ at small $\alpha$. For $q=2$, $\alpha\ge1$, so the rejected count is bounded by $r+3K+2+2s+2$, the shell count by $N+1$, the stride by $6K$, and the coefficient $c_{q,\alpha}$ is at least $1/768$. General large $q$ at $b=2$ uses the actual $\log_q2$ and the same cut separation. A fixed stride $8K$ cannot ensure the needed separation when $8\alpha<3$ for late shells.

By (S), $Kw=O(r^2)$ and the log of the prefactor and the entropy terms are $o(N/K)$. For each fixed test and rational $\varepsilon>0$, eventually the failure probability is at most $\exp(-c_{q,\alpha}\varepsilon^2N/(2K))$, summable in $r$. The tail union bound gives the centered estimates for all sufficiently late shells and every prefix. Intersect over the countably many fixed tests and thresholds. On this event choose any column pattern and substitute its restriction into the simultaneous estimate. The probability bound was proved separately for each deterministic restriction before taking the union.

For $y\in C_0$ use a net point $y'$ at distance at most $q^{-(q+1)N}$. The full phase differs from $Z_n$ by at most $2\pi|h|(q^{-N}+GDTq^2q^{-K})$ on retained starts. The excluded starts cost at most the safe-start bound of §2. Together with the conditional mean estimate this gives $o(N)$ for every shell prefix uniformly over $y$ and patterns with fixed $d,H,u,v,\eta$ passing the regularity test for the fixed $f,b,h$. If $q^j\le\alpha M<q^{j+1}$, then $\sum_{r\le j}q^r\le q\alpha M/(q-1)$. Earlier finite shells contribute $O(1)$ and late shell prefixes contribute $o(M)$ to the sum through $n<M$. The same event covers every integer base and character. This estimate has fixed frequencies and witness labels.

## 6. Polynomial descent and rational tests

Take the countable polynomial tests over $F$ on the event in §5. If $k=\dim V>0$, choose a matrix $U_0$ of $k$ independent column differences $v_i-v_0$. It admits a rational left inverse $L_0$ by a nonsingular minor. Write $X=Sv_0+U_0 t$. If a nonzero polynomial $P_0$ over $F$ vanishes at $t$, choose such a relation of least total degree. Some partial derivative is a nonzero polynomial of lower degree and thus is nonzero at $t$. The lift $P_0(L_0(x-Sv_0))$ is over $F$ and has a nonzero derivative at $X$ along the corresponding column difference. The regular-point result with $y=0,b=2,h=1$ would give a vanishing character average, while the relation makes every phase one. Thus $t$ is algebraically independent over $F$. Every nonconstant polynomial on $A$ has a nonzero polynomial partial in the coordinates on $A$, which stays nonzero at $t$. If $k=0$ the affine space is a point.

For a rational test $P/Q$ as in the theorem, affine independence gives $Q(X)\ne0$. A nonconstant rational function in these coordinates has a nonzero partial in characteristic zero. Indeed, with the other coordinates in the coefficient field, a reduced fraction $a/b$ with zero derivative satisfies $a'b=ab'$. Coprimality and degree force both polynomials to be constant in that coordinate. Apply this to all coordinates. The numerator of the nonzero partial stays nonzero at $t$ by affine independence.

Include the countable family $f_\rho=P\,g_\rho(Q)$ in §5 for rational $\rho>0$. Here $g_\rho(s)=1/s$ outside $(-\rho/2,\rho/2)$ and inside it is a polynomial of degree at most five matching the first two derivatives and values at both ends. The six linear conditions are invertible since the homogeneous polynomial would have two triple roots. This provides a $C^2$ test on the entire box for all finite completions. For $|Q(X)|\ge\rho$ it agrees with the quotient near $X$. Apply §5 with a witness and positive rational derivative threshold. Uniformity for a rational test fixes these thresholds in advance.

For a fixed tuple of observables, apply the result to every nonzero integer character whose combination is nonconstant on $A$. Joint uniformity follows if every nonzero integer combination is nonconstant. For an exhaustive pair $(z,S-z)$ of nonempty complementary unions, all unequal-coefficient rows pass and the equal-coefficient nonzero rows are exactly the scalar characters of $S$. On the common event joint uniformity of the pair in a fixed base is therefore equivalent to normality of $S$ in that base.

## 7. Factorial obstruction and evidence boundary

For $e=\sum_{k\ge0}a_k$ with $a_k=1/k!$, consecutive magnitude ratios are $a_k/a_{k+1}=k+1$. Suppose a window contains $t\ge1$ distinct terms with all indices at least $k\ge1$ and largest-to-smallest magnitude ratio at most $L\ge1$. From the extreme indices the ratio is at least $(k+1)^{t-1}$, so

~~~math
t\le1+\left\lfloor\frac{\log L}{\log(k+1)}\right\rfloor.
~~~

For fixed $L$, every sufficiently late window has at most one such term. Even with dynamic range $L=R^{c_0K}$, for fixed radix $R>1$ and $c_0>0$, the bound is $1+c_0K\log R/\log(k+1)=o(K)$ as $k,K\to\infty$. Common scaling leaves the ratio unchanged. In the geometric families the $w\asymp K$ permutable slots in a window have dynamic range at most $(3q^2)^K$. Thus a fixed-radix window of that order cannot supply factorial slots at the density needed by this proof. Existence of normal factorial subsums is outside this obstruction.

| Claim | Evidence |
| --- | --- |
| All-base linear and nonlinear transfers for every fixed integer $q\ge2$, including $\ln3$ subsums | Paper proof, §§1–6 |
| All-base linear and nonlinear transfers for whole signed Machin pairs | Paper proof, §§1–6 |
| Factorial window obstruction | Paper proof, §7 |
| Exact rational and interval examples and adversarial controls | Finite certificate, [checker](checker.py) and [expected output](expected_output.txt) |
| Normality of the unchanged $\ln3$, $\pi$ or $e$ | Open |

The all-ones coefficient pattern returns the classical endpoint for either transfer, and an exhaustive tuple has a constant endpoint row on its affine space. The strongest objection to the nonlinear transfer is that a future-dependent slope chosen separately at each observation would defeat (2). The proof uses one slope known from the shell head before the retained lower cuts, a finite frequency list with fixed separation, and a sum estimate uniform for each fixed frequency in the range. The intercept uses the exact cut head. Substituting the shell head as intercept would leave a scaled phase error from already accumulated terms. Cross-model review is not independent human peer review.
