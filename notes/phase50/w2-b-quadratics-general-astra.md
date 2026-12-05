# Both binary digits of every real quadratic irrational

**Paper proof.** Let $\alpha$ be any real quadratic irrational, and let $A>0$ be the leading coefficient of its primitive integral minimal polynomial. For $e=0,1$, let $C_e(N;\alpha)$ count digit $e$ in the first $N$ places of the binary expansion of $\{\alpha\}=\alpha-\lfloor\alpha\rfloor$. Define
$$
H=1+\frac{1}{4\pi(\pi+1)}.
$$

**G1.** For every real quadratic algebraic integer, and more generally whenever $A$ is a power of two (including 1), **each** of the two digits satisfies
$$
\liminf_{N\to\infty}\frac{C_e(N;\alpha)}{\sqrt N}\ \ge\ \sqrt{2H}\approx 1.42774 > \sqrt2\approx 1.41421,
\qquad
\limsup_{N\to\infty}\frac{C_e(N;\alpha)}{\sqrt N}\ \ge\ \sqrt{8/\pi}\approx 1.59577.
$$
Here $H = 1 + \frac{1}{4\pi(\pi+1)} \approx 1.019205$ (a $+0.96\%$ strict improvement over $\sqrt2$). The factor $H>1$ comes from the distribution of the sums of pairs of positions across all subintervals of $[0, N]$. In particular, the carry argument alone gives the requested $\sqrt2$ lower limit. These statements include all nonsquare integer radicands $d>1$ in $\sqrt d$, and $(a+\sqrt d)/2$ for integral $a$, positive nonsquare integral $d\equiv a^2\bmod4$. The latter satisfies $X^2-aX+(a^2-d)/4=0$. This covers BC-01 through BC-04. No restriction on the trace, the magnitude or sign of the linear coefficient, or the sign of the chosen real embedding enters.

**G2.** For general $A$ write $A=2^r q$ with $q$ odd ($r = v_2(A) \ge 0$). On $\{1,\ldots,q\}$ let doubling act modulo $q$, representing residue zero by $q$. For each cycle $O$ of this permutation form its mean. Put
$$
\kappa(q)=\frac2q\min_O\frac{\sum_{t\in O}t}{|O|}.
$$
For **every** real quadratic irrational and **each** $e$,
$$
\liminf_{N\to\infty}\frac{C_e(N;\alpha)}{\sqrt N}\ge\sqrt{\kappa(q)H},
\qquad
\limsup_{N\to\infty}\frac{C_e(N;\alpha)}{\sqrt N}\ge\sqrt{4\kappa(q)/\pi}.
$$
Here $\kappa(1)=2$, $\kappa(3)=\kappa(9)=1$, and $\kappa(7)=2/3$. Every cycle has mean at least 1, giving $\kappa(q)\ge2/q\ge2/A$ (comparing against the general published non-monic comparator $1/\sqrt{A}$ from Bugeaud 2012, Theorem 8.5 / BBCP). For $q>1$ its minimum mean is strictly greater than 1 because 1 is not fixed. Thus even for odd $A>1$ the elementary $2/A$ pair bound loses information. For both $\sqrt2/3$ and $(1+\sqrt5)/6$ the primitive leading coefficient is 9 and the guaranteed bounds are $\sqrt H \approx 1.00956$ and $2/\sqrt\pi \approx 1.12838$. Note per `r2-b-quadratics-general-review-opus.md` (m1): both examples also satisfy the hypotheses of Kaneko (2010, *J. Aust. Math. Soc.* 89, Theorem 1.1), which uses the multiplicative order of 2 modulo odd primes $p$ (a precedent for the doubling-cycle idea) to prove at least $\sqrt{N/6}$ binary digit *transitions* (yielding $\approx 0.204\sqrt{N}$ per digit); G2 is $\sim 5\times$ sharper per digit, while Kaneko bounds transitions and G2 does not.

**External input.** Ridout's 1957 theorem on denominators supported on fixed primes is the only Diophantine approximation input. Its dyadic specialization is inequality (2.5) in the linked exposition. For a fixed algebraic irrational $y$ and every $\delta>0$, only finitely many reduced $p/2^m$ satisfy $|y-p/2^m|<2^{-(1+\delta)m}$. All constants above are unconditional. The proof gives no effective threshold where a prescribed smaller liminf constant takes effect. [Ridout (1957)](https://doi.org/10.1112/S0025579300001182) · [Dyadic specialization, Theorem 1 and (2.5)](https://www.numdam.org/item/10.5802/acirm.10.pdf#page=4)

## Choosing the digit and its equation

Start with the primitive polynomial $P$ of $\alpha$ and put $z=\lfloor\alpha\rfloor$. Then $P(z+X)$ has the same leading coefficient and is primitive since the substitution has an inverse over $\mathbb Z$. Its root $x=\{\alpha\}$ is irrational and lies strictly between 0 and 1. For digit 1 use $y=x$. For digit 0 use $y=1-x$, whose bits are the coordinatewise complements because $\sum_{i\ge1}2^{-i}=1$ and $x$ is irrational. The substitution $X\mapsto1-X$ again preserves primitivity and the leading coefficient. If $x$ has coefficients $(A,B,C)$, those of $1-x$ are $(A,-2A-B,A+B+C)$. Thus it suffices to count ones of $y$ under the hypotheses
$$
0<y<1,\qquad y\notin\mathbb Q,\qquad Ay^2+By+C=0,\quad A>0.
$$
Both signs of $C$ are allowed. The case $C=0$ would force a rational root. With $B=0$ a root here requires $C<0$ and $A>1$. An integral translate or complement of a monic root is monic in both directions.

## Integral tails and positivity inside gaps

Let $a_i$ be the bits of $y$, $E=\{i\ge1:a_i=1\}$, $S(N)=|E\cap[1,N]|$, $r_j=\sum_{i=1}^{j-1}a_i a_{j-i}$, and $V(N)=\sum_{j\le N}r_j$ with indices $j\ge1$. Thus $r_j$ counts ordered pairs with sum $j$, including the diagonal. Absolute convergence ($r_j\le j$) gives
$$
w_j=Ar_j+Ba_j,\qquad T_k=\sum_{j>k}w_j2^{k-j},
\qquad T_0=-C,\qquad T_k=2T_{k-1}-w_k .
$$
Every $T_k$ is integral. For $k\ge1$, $T_k\equiv Ar_k+Ba_k\bmod2$. The off-diagonal pairs cancel modulo 2, leaving the indicator of $k\in2E=\{2i:i\in E\}$. For even $A$ even this diagonal contribution vanishes. The odd columns lie in $E\cup2E$, at most $2S(N)$ through $N$.

If $B\ge0$, each tail is strictly positive because $E$ is infinite. For either sign put $B_-=\max(-B,0)$ and take the least integer $m\ge0$ with $A2^m>2B_-$. Suppose $a\in E$, $b>a$, and $E\cap(a,b)=\varnothing$. If $i\in E$ satisfies $i\le b-a-m$, then for $a\le k<a+i$ the pair $(a,i)$ is still in the tail. The linear term can contribute at worst $-2B_-2^{k-b}$. Consequently
$$
T_k\ge(A2^{b-a-i}-2B_-)2^{k-b}>0 .
$$
This includes $i=a$ and the artificial endpoint $b=N+1$. The margin is fixed once the polynomial is fixed, even if $B$ is arbitrarily negative.

Enumerate $E$ as $s_1<s_2<\cdots$. The truncation after $s_j$ has odd numerator and error below $2^{1-s_{j+1}}$. Ridout therefore implies $s_{j+1}/s_j\to1$ (use exponent $1+\delta$ against any fixed relative jump $1+2\delta$). Consequently the largest $s_j\le d-m$ is $(1-o(1))d$ as $d\to\infty$, by sandwiching $d-m$ between consecutive positions. For fixed $y$ and $\epsilon>0$ choose $D$ so this witness covers at least $(1-\epsilon)d$ of every gap of length $d\ge D$. Before $N+1$ at most $S(N)$ gaps start, including the final, possibly incomplete gap. The number of cuts $0\le k\le N$ where positivity has not been obtained is at most
$$
s_1+D S(N)+\epsilon(N+1).
$$
Hence on *every sequence* with $S(N)=o(N)$, the number of nonpositive cuts is $o(N)$, by taking the upper limit for fixed $\epsilon$ and then sending $\epsilon$ to zero.

## From columns to local pair counts

Call a cut $k\ge1$ good if $T_k>0$ and $k\notin E\cup2E$. All but $o(N)$ cuts are good along the preceding sparse sequences. At every good cut $k$,
$$
T_k\equiv2T_{k-1}\pmod{2A}.
$$
Indeed $a_k=0$ and $r_k$ is even. On a consecutive run of good cuts, after $r+1$ steps the residue is divisible by $2^{r+1}$. Dividing by $2^{r+1}$ gives doubling modulo $q$, a permutation. At each subsequent step positivity gives $T_k\ge2^{r+1}t_k$, where $t_k\in\{1,\ldots,q\}$ is the positive representative. In a full cycle of length $\ell$, the sum of these lower bounds is at least $A\kappa(q)\ell$. In any subinterval of cuts, discard the first $r+1$ and fewer than $q$ final positions of each good run (or discard the whole run if shorter). At most one more run than the number of bad cuts is involved. For fixed $A$, the discarded cuts plus the bad cuts total $o(N)$, uniformly over subintervals of $[1,N]$. This proves the same lower bound on the sum of positive tails as an average, with an additive $o(N)$ error. For $q=1$ the individual good tails after the initial steps are at least $2A$.

For integers $0\le u<v\le N$ put $B_+=\max(B,0)$ and $h=\lceil\log_2(A(N+2)+B_+)\rceil$. Summing for $u\le k<v-h$ gives
$$
\sum_{u\le k<v-h}\max(T_k,0)
\le A(V(v)-V(u))+B_+ S(N)+1 .
$$
To see this, drop negative coefficients. A term at $j\le u$ is absent, and at $u<j\le v$ it has total weight at most 1. The entire contribution beyond $v$ is at most $2^{-h}\sum_{j>v}(Aj+B_+)2^{v-j}=2^{-h}(A(v+2)+B_+)\le1$. Since $h=O(\log N)$, the good runs give on every sparse sequence
$$
V(v)-V(u)\ \ge\ \kappa(q)(v-u)-o(N)
\qquad(0\le u<v\le N). \tag{1}
$$
The error is uniform in both endpoints, including intervals shorter than $h$. All asymptotics fix the chosen equation.

For the global bound, if $V(N)/N$ stays bounded by $K$ on a sequence, then for fixed $F<N$,
$$
V(N)\ge S(F)S(N-F)\ge S(F)(S(N)-F).
$$
Thus $\limsup S(N)/N\le K/S(F)$ there for every $F$ with $S(F)>0$, proving sparsity as $F\to\infty$. Applying (1) on every such sequence gives $\liminf V(N)/N\ge\kappa(q)$. In particular $V(N)\le S(N)^2$ gives the preliminary liminf bound $\sqrt{\kappa(q)}$.

## The limsup by an elementary convolution bound

Write $\Lambda=\limsup S(N)/\sqrt N$, with the infinite case immediate. Take $\lambda>\Lambda$ and choose $t_0$ with $S(t)\le\lambda\sqrt t$ for $t\ge t_0$ (extend by the floor). In $V(N)=\sum_{s_j\le N}S(N-s_j)$, the boundedly many small $s_j<t_0$ contribute $O(\sqrt N)$, and terms with $N-s_j<t_0$ total $O(1)$. For all other terms $s_j\ge j^2/\lambda^2$ and $S(N-s_j)\le\lambda\sqrt{N-j^2/\lambda^2}$. A decreasing function bounds its right-endpoint sum by its integral, giving
$$
V(N)\le O(\sqrt N)+\int_0^{\lambda\sqrt N}\lambda\sqrt{N-u^2/\lambda^2}\,du
=O(\sqrt N)+\frac{\pi}{4}\lambda^2N.
$$
The integral is the area of a rescaled quarter disk. Let $\lambda\downarrow\Lambda$ and use the global lower limit for $V(N)/N$ to obtain G2's limsup.

## A strict improvement to the liminf

Write $\kappa=\kappa(q)$. Note why the full subinterval estimate (1) is essential here: using only the cumulative bound $V(t) \ge \kappa t$, the constant $\sqrt{\kappa}$ cannot be beaten at a single scale (for instance $E = [1, \lceil\sqrt{2N}\rceil]$ satisfies $V(t) \ge 2t$ on $[1, N]$ while $S(N)/\sqrt{N} \to \sqrt{2}$, yet puts zero mass on $(2\sqrt{2N}, N]$). Formula (1) forces pair-sum density $\ge \kappa$ across **every** subinterval of $[0, N]$, which rules out such concentration. Take a sequence realizing a finite $M=\liminf S(N)/\sqrt N$ (an infinite limit needs no argument). It is sparse. Put mass $1/\sqrt N$ at each $i/N$ for $i\in E\cap[1,N]$ to form $\mu_N$ on $[0,1]$. Its mass $M_N$ tends to $M$. The pair measure $\nu_N=\mu_N*\mu_N$ on $[0,2]$ has mass $M_N^2$. For $0\le a<b\le1$, its mass on $(a,b]$ is exactly $(V(\lfloor bN\rfloor)-V(\lfloor aN\rfloor))/N$: every contributing pair has both indices at most $N$. Formula (1) therefore gives $\nu_N((a,b])\ge\kappa(b-a)-\eta_N$ for a **single** $\eta_N\downarrow0$ along the sequence, uniformly in $a,b$ (including the endpoint rounding errors).

Choose integers $J=J_N\to\infty$ sufficiently slowly that $J\eta_N\to0$, and partition $(0,1]$ into $J$ equal half-open intervals. In each interval retain exactly $\kappa/J-\eta_N$ of its mass, positive for large $N$, scaling the point masses in that interval by the same factor in $[0,1]$. Denote the retained measure by $\sigma_N$. Its residual $\rho_N=\nu_N-\sigma_N$ is positive and has total mass
$$
\delta_N=M_N^2-\kappa+J\eta_N\ \longrightarrow\ \delta=M^2-\kappa.
$$
For every continuous $f$ on $[0,1]$, $\int f\,d\sigma_N\to\kappa\int_0^1 f(x)\,dx$. Indeed replacing $f$ by its value at each right endpoint incurs at most $\kappa$ times its maximum oscillation on an interval of length $1/J$. The endpoint sum is $\kappa$ times the ordinary Riemann sum up to an error at most $J\eta_N\max|f|$.

Center the digit-position sum at $1/2$, writing $F_N(t)=\int e^{it(x-1/2)}\,d\mu_N(x)$. The product identity for finite sums gives $F_N(t)^2=U_N(t)+R_N(t)$, where $U_N$ and $R_N$ integrate $e^{it(x-1)}$ against $\sigma_N$ and $\rho_N$ respectively. Put $U(t)=\kappa\int_{-1}^0e^{itu}\,du$. At $t=2\pi$, the preceding Riemann-sum argument applied to the exponential and to its derivative gives $U_N\to U=0$ and $U_N'\to U'$ with $|U'|=\kappa/(2\pi)$ by integration by parts. Since $|x-1|\le1$ on the residual support and $|x-1/2|\le1/2$ on the original support,
$$
|R_N|\le\delta_N,\quad |R_N'|\le\delta_N,\quad
|F_N'|\le M_N/2,\quad |F_N|^2\le |U_N|+\delta_N.
$$
Differentiate the finite product identity at $2\pi$ and take upper limits to obtain
$$
\frac{\kappa}{2\pi}\le M\sqrt{\delta}+\delta.
$$
Put $s=\kappa/(2\pi)$. If $\delta<s$, square $s-\delta\le\sqrt{(\kappa+\delta)\delta}$ to obtain $\delta\ge s^2/(\kappa+2s)$. The same bound is immediate if $\delta\ge s$. Consequently
$$
M^2=\kappa+\delta\ge\kappa\left(1+\frac{1}{4\pi(\pi+1)}\right).
$$
This establishes the strict improvement for both digits of $\sqrt2$, $\varphi$, and the rest of G1 and G2.

## What the carry bound can distinguish

For $A=1$, positivity and parity have exact pointwise minimum 2. Even the local recurrence allows arbitrarily many consecutive ordinary columns with $T_k=2$, $r_k=2$, $a_k=0$ and no diagonal. For a block of length $h$, choose positive integers $u>h$, $w>3u+2h$, and support $\{u\}\cup[w,w+h-1]$. On $[w+u,w+u+h-1]$ only the two orders of a cross pair occur. Giving the incoming recurrence the value 2 realizes the constant solution throughout the block for any $B$. This is a local model for these constraints. Its initial carry is prescribed, and its finite set does not represent the given quadratic irrational. It establishes the ceiling of parity and the local recurrence alone. Whether actual positive gap cuts for a particular quadratic exceed 2 on a positive proportion in a hypothetically sparse sequence needs more information. The strict liminf improvement above avoids any such assertion.

For general $q$ the minimum cycle average is exact for the positive-residue recurrence alone: pick a minimizing cycle and take $T_k=2^{r+1}t_k$. Then $(2T_{k-1}-T_k)/A$ is 0 or 2, since the positive representatives obey $2t_{k-1}-t_k\in\{0,q\}$. These formal coefficients satisfy the ordinary-column rules. Global representation counts can impose further constraints. We claim no optimal asymptotic constants for any individual number. In particular we obtain no strict improvement to the monic limsup. The continuous density $\sqrt{\kappa/\pi}\,x^{-1/2}$ on $x>0$ explains a limitation of (1) at large scales: its convolution density equals $\kappa$ at every $x>0$ by substituting $u=x\sin^2\theta$ in the convolution integral, and its mass up to $N$ is exactly $\sqrt{4\kappa N/\pi}$. Thus continuous interval-mass and convolution bounds alone permit equality in the limsup calculation.

## Evidence and finite verification

The gap argument follows the BBCP/Bugeaud method. Vandehey uses the parity of square coefficients for ones of $\sqrt2$, Kaneko (2010) uses the doubling order modulo odd primes for transitions of non-monic quadratics, and Dubickas's Theorem 3 treats ones of $\sqrt d$. The signed argument, the doubling-cycle orbit estimate $\kappa(q)$, and the local-to-global Fourier liminf improvement $\sqrt{\kappa(q) H}$ above are paper deductions. Priority beyond the audited sources is undetermined (note that Dubickas 2019 could not be fetched directly by either cross-provider reviewer). W1 was reviewed by Sonnet (`r-b-quadratics-review-sonnet.md`) and W2 was cross-provider reviewed and accepted with minor fixes by Opus (`r2-b-quadratics-general-review-opus.md`, 0 Critical, 0 Major; m1–m6 applied). **Cross-provider AI review is not independent human peer review.** [BBCP, Theorem 7.1](https://www.numdam.org/item/JTNB_2004__16_3_487_0.pdf) · [Kaneko (2010)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F8E0A1D687B54F0FB1F306249CD9F268/S1446788710001503a.pdf/on-the-binary-digits-of-algebraic-numbers.pdf) · [Vandehey, published paper](https://math.colgate.edu/~integers/s30/s30.pdf) · [Dubickas, Theorem 3](https://doiserbia.nb.rs/img/doi/1452-8630/2019/1452-86301900014D.pdf#page=3) · [W1 proof](w1-b-quadratics-astra.md) · [W1 review](r-b-quadratics-review-sonnet.md) · [W2 review](r2-b-quadratics-general-review-opus.md)

**Finite certificate.** The integer and rational checker covers 15 numbers in both orientations, including all ten requested examples and primitive leading coefficients $1,2,4,6,7,9$. For each of the 30 equations it checks the surd identity by its rational and radical coefficients, the primitive translation and complement, each of the first 1024 dyadic brackets, ordered convolution by independent enumeration and packed squaring, tail integrality against the directly summed series using 512 additional bits, every eligible witness triple through the cutoff including the final gap, the ordinary-column congruence, cycle mass estimates, and the upper bound on every eligible subinterval. It checks the stated cycle minima and the constant-carry block construction at lengths 1, 4, 32 and 128. It also checks finite convolution and first-moment product identities at a fourth root of unity. These calculations verify finite identities. The passage to limits and the Fourier inequality follow from the proof. [Verification script](../../scripts/phase50_b2_quadratics_general_astra.py)

On Windows (Python 3.13.13) and Hail (Python 3.14.4, source streamed to standard input), both modes `-B` and `-B -O` exited 0 with empty stderr. The four stdout streams are byte-identical, 1065 bytes, SHA-256 `94e011debf4ffc2836e11c34298abc3a0715649add024783cc5895a6c17fbbbe`. Script SHA-256 `bc0dc471da5162c549fef774a68cfe655454efa162d865b4fce4d73aa83057a7`. Syntax-tree inspection found zero assertions, floating or complex literals, and true divisions.
