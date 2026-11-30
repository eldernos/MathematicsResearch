# Classical innovation frontiers for π, e and three quadratic irrationals

Two natural lower paths to π have a positive density of shifts at which a disagreement would certify a decimal 7. For the BBP and even Machin truncations defined below, the exact density of shifts with ordered scaled errors in $[0.70,0.80]$ is

$$\frac{\log^2(8/7)}{2\log 16\log 625}.$$

This is an arithmetic law of the actual truncations. Recurrence of the required **disagreement within those shifts** remains open. For $e$, mixed-word counts transfer from the rational factorial blocks with an explicit error even when the number of outstanding carries is unknown. For $\sqrt2,\sqrt3,\phi$, the odd norm defects at sufficiently close distinct shifts have distinct absolute values. Their distinctness and exclusion of unramified inert prime divisors give a lower bound for the product on each such range. A split prime can divide more than one defect. All new infinite statements below are **Paper proof**, with external inputs identified where used. [Phase 30 frontiers, conventions and proofs](../phase30/pi-factorial-algebraic.md) · [Exact companion script](../../scripts/phase31_classical_frontiers.py)

## Two natural truncation clocks for π

Write $A_m$ for the sum of BBP rows $0,\ldots,m-1$ and $B_k$ for the Machin expression $16\arctan(1/5)-4\arctan(1/239)$ with **exactly $2k$ Taylor terms in each arctangent**. Write $R=\pi-S$ for the signed tail of a truncation $S$. The BBP and Machin constants in the following equivalents matter for stage alignment:

$$R^A_m\sim \frac{16^{-m}}{4m^2},\qquad R^B_k\sim\frac{10}{13}\frac{625^{-k}}{k}.$$

The first estimate is the positive-row tail theorem of Phase 30, using the BBP identity (Bailey–Borwein–Plouffe, external input). For $\arctan(1/a)$ the remainder after $2k$ terms is positive and equals $a^{-4k-1}\int_0^1 t^{4k}/(1+t^2/a^2)\,dt$. After division by $a^{-4k-1}/(4k+1)$ the integral factor tends to $a^2/(a^2+1)$ by concentration at 1. At $a=5$ multiplication by 16 gives the stated constant. The $a=239$ term is exponentially smaller. In particular these are genuinely lower approximations eventually. The integral also shows positivity of the combined remainder at every $k\ge1$ by direct domination.

For each path $(q,s,C)=(16,2,1/4)$ or $(625,1,10/13)$ and each $n\ge1$, select the **least** stage $j\ge1$ satisfying $Cq^{-j}j^{-s}\le10^{-n}$. This rational test uses no digits of π. Write $r_A(n)=10^nR^A_{m(n)}$ and $r_B(n)=10^nR^B_{k(n)}$.

**Joint error law.** The limiting empirical law of $(r_A,r_B)$ is the product of $dr/(r\log q)$ on $[1/q,1]$ for the two indicated values of $q$. To see this, let $a=\log 10/\log q$ and

$$z(n)=an-\frac{s\log n}{\log q}+\frac{\log C-s\log a}{\log q}.$$

The positive real solution of $Cq^{-j}j^{-s}=10^{-n}$ is $z(n)+o(1)$, by substitution and the derivative lower bound $\log q$ for $j\log q+s\log j$. Off a vanishing neighborhood of the integers the selected stage is $\lfloor z(n)\rfloor+1$, and the actual scaled tail is $q^{\{z(n)\}-1}(1+o(1))$ there.

For completeness, the slopes of the two clocks are $(1+v)/4,(1+1/v)/4$, with $v=\log 5/\log 2$. Unique factorization makes $v$ irrational, and Gelfond–Schneider (published external input) makes it transcendental since $2^v=5$. An integer relation $h(1+v)/4+k(1+1/v)/4=l$ would give $hv^2+(h+k-4l)v+k=0$, forcing $h=k=l=0$. Each nontrivial Weyl sum for the two clocks has summands of the form $\mathrm{const}\cdot e^{2\pi i\beta n} n^{it}$ with $\beta\notin\mathbb Z$. Summation by parts gives $O_{\beta,t}(1+\log N)$ from bounded geometric partial sums and $|(n+1)^{it}-n^{it}|\le |t|/n$. Weyl's criterion gives joint uniform distribution on the torus. Neighborhoods of either clock boundary have arbitrarily small upper density. The asserted product law follows, including sets with boundary of measure zero.

Taking the triangular set $0.70\le r_B<r_A\le0.80$ and integrating in log coordinates proves the opening density. At such a shift put $y=\{10^n\pi\}$. The floors of the two scaled lower approximants disagree precisely when $r_B\le y<r_A$, since the prefix correction is $\mathbf1_{y<r}$. Disagreement therefore certifies digit $n+1$ is 7. Equidistribution of the **two** clocks proves no joint law with the third variable $y$.

There is also unconditional positive lower density of **prefix agreement** on the full schedule. Take the shifts where both residuals belong to $[0.75,0.79]$. At all sufficiently late such shifts each stage advances once at the next shift. Indeed the current proxy tail multiplied by $10^{n+1}$ exceeds 1, and the next proxy is smaller by a factor tending to $q$. At the next level both actual residuals are below $1/2$, since $10(0.79)/16<1/2$. If the prefixes disagree now, $0.75\le y<0.79$ gives $\{10y\}\ge1/2$, hence agreement at the next level. Each indicated shift and its successor comprise a disjoint pair because the successor misses the defining square. The lower density of agreements is at least $\log^2(79/75)/(\log16\log625)$. The proof uses only natural partial sums.

### How much denominator data survives a change of limit?

**Full reduced denominator obstruction.** For every real target $y$, all sufficiently late BBP stages admit rational lower approximants to $y$ with the **entire unshifted reduced denominator of the corresponding BBP prefix**, the same strict two-sided remainder bounds $L_m<y-\widetilde A_m<U_m$ of Phase 30, and strict monotonicity. At every odd prime the shifted denominators consequently also match. Since reduction after multiplication by any integer depends only on the reduced denominator, the shifted denominators in fact match at every prime. The admissible isolated odd-prime Hankel determinant valuations $-r$ survive.

Here is the grid estimate. In any real interval of length $H$, inclusion–exclusion counts integers coprime to $Q$ with error at most $2^{\omega(Q)}$ from $H\varphi(Q)/Q$ (use half-open intervals). Since $\varphi(Q)/Q\ge2^{-\omega(Q)}$, a grid of reduced fractions of exact denominator $Q$ has a point in any open interval of length greater than $2\cdot4^{\omega(Q)}/Q$. The factor 2 allows either endpoint convention. Distinct prime factors have product at least $\omega(Q)!$, so $4^{\omega(Q)}=Q^{o(1)}$ as $Q\to\infty$.

For BBP the odd part of $Q_m$ has logarithm $(6+o(1))m$ by SY-21 (last-included index $m-1$). Thus the largest required mesh is at most $\exp((-6+o(1))m)$, whereas

$$U_m-L_m=16^{1-m}\big[(8m+1)^{-2}-(8m+98/15)^{-2}\big]\asymp16^{-m}m^{-3}.$$

Apply the grid estimate in $(y-U_m,y-L_m)$. The boxes are ordered since $U_{m+1}<L_m$. For a GF-50 isolated window, clearing its entries by the odd prime $p$ gives zeros before the anti-diagonal, a unit on the anti-diagonal, and integral entries everywhere. These three valuation properties follow from the individual denominators and give $v_p(\det H)=-r$ by reversing the columns. The actual unit residue and the row recurrence are additional information. [Denominator rates SY-21](../phase18/reviews/classical-sources.md#the-bbp-and-bellard-denominators-f5) · [GF-50 isolated windows](../phase26/arithmetic-hankel-determinants.md#71-pi-base-16-bbp-formula-cc-08)

The construction also accommodates Bellard's exact full unshifted denominators **at the same target**. Their odd parts have logarithm $(10+o(1))m$ by SY-21. In each sufficiently late stage put the new prefix within $\exp(-8m)$ of $y-(\pi-S_m^{\rm Bellard})$ on the prescribed grid. For Bellard's signed row the sum of the leading numerator weights divided by their slopes is $41/4$. Including $1/64$ and summing the alternating geometric tail gives $R_m^{\rm Bellard}\sim(-1)^m(4/25)1024^{-m}/m$ in the sense of ratio one. This follows by dominated convergence of the scaled row tail; the absolute majorant from Phase 30 is strictly larger in leading constant. The perturbation preserves the signed equivalent and the strict absolute bound. For the natural Machin clock translate the even partial sum itself: take $\widetilde B_k=B_k+t_k$ with dyadic $t_k$ approximating $y-\pi$ to error $o(R^B_k)$. One may choose that tolerance also smaller than both endpoint margins. Then $y-\widetilde B_k=R^B_k+(y-\pi-t_k)\sim R^B_k$, with the same positive sign eventually. For Machin and for the CC-12 polynomial-kernel boxes one may translate both endpoints of each rational enclosure by a dyadic rational within arbitrarily prescribed positive tolerance of $y-\pi$. Choose the tolerance smaller than both distances of π to the endpoints and $o(1)$ times those distances. This preserves interval widths, interior containment, odd principal parts and relative tail asymptotics. The full-denominator assertion above concerns BBP and Bellard.

For $y=28/9$, every decimal phase is $1/9$, so at every sufficiently late ordered-band event the two model prefixes agree. The two-clock law persists because the residual equivalents persist. To require **all initial BBP and Bellard prefixes** as well as eventual omission of 7, fix a common index after which their grid estimates apply (independent of $y$), keep the finitely many earlier literal prefixes, and choose $y$ arbitrarily close to π with an eventually all-ones decimal expansion. Every earlier strict bound and sign persists by continuity where the original sign is nonzero. All modeled paths concern admissible rational data. The actual π series have prescribed numerators and recurrences.

## Factorial suffixes and the rational digits of e

Let $S_m=U_m/m!=\sum_{j=0}^m1/j!$, with $U_0=1$, $U_{m+1}=(m+1)U_m+1$. Use the least stage $m(n)$ for which $u_m=(m+2)/((m+1)(m+1)!)\le b^{-n-1}$ for integer $b\ge2$. Write $T_m=e-S_m$. A portion of a constant-stage block ends at $K$, has length $G$, and has $P_n=\lfloor b^n S_m\rfloor$ and $X_n=\lfloor b^n e\rfloor$. For the following digit counts use $1\le n\le N$, truncating both end blocks. The probes also count prefix corrections at $n=0$. Set $w_n=P_n\bmod b$ (the rational digit actually shown by this stage) and $d_n=X_n\bmod b$. GF-90 gives a terminal suffix of $C$ corrected positions per block, with

$$C=(X_K-P_K)\min\{G,1+v_b(P_K+1)\},\qquad v_b(a)=\max\{j:b^j\mid a\}.$$

This includes composite radices. Let $B_N$ be the number of block portions and $C_N$ the sum of their suffix lengths. Write $\#_w(v)$ and $\#_d(v)$ for overlapping occurrences of a length-$L$ word $v$ fully inside the first $N$ digits of each string.

**Finite word-count transfer.** For every $1\le L\le N$,

$$
\left|\#_d(v)-\#_w(v)-C_N\big(\mathbf1_{v=0^L}-\mathbf1_{v=(b-1)^L}\big)\right|\le 3L B_N,\qquad
C_N\le L B_N+\min\{\#_d(0^L),\#_w((b-1)^L)\}.
$$

Before the corrected suffix the digits agree. After its first position, every remaining position has rational digit $b-1$ and true digit 0. Indeed $X_n=P_n+1$ and their Euclidean quotients by $b$ still differ by 1 at the preceding position of the same stage. The number of full length-$L$ windows inside this latter run is $(C-L)_+$, differing from $C$ by at most $L$. Any other window entirely within one block either has identical readings or contains the first corrected position. This costs at most $L$ starts per block. At most $(L-1)(B_N-1)$ windows cross boundaries. Adding these errors proves the first inequality. The run windows directly give the second inequality. For one interior digit $0<i<b-1$ only the first corrected position in a block can affect its count, giving the sharper error $B_N$.

In particular every word other than $0^L,(b-1)^L$ has true frequency equal to its rational-block frequency up to $O_b(L/\log N)$, by the GF-90 stage count. The only possible limiting mass transfer for each fixed $L$ moves mass $C_N/N$ from the maximal constant word to the zero word. If either $\lim_{L\to\infty}\limsup_N\#_w((b-1)^L)/N=0$ or the corresponding condition for $\#_d(0^L)$ holds, then $C_N=o(N)$. Either string being normal implies the other is normal, by this bound and all the fixed-word transfers. The rational word counts use only the $U_m$ recurrence, with no reference digits of $e$.

**Endpoint residue test with a composite radix.** Let $d$ be the full factor of $m!$ supported on primes dividing $b$, and $Q=m!/d$. Suppose $d\mid b^{K-G+1}$. This holds in every sufficiently late block: each $v_p(m!)=O_p(m)$ while its left endpoint is asymptotic to $m\log_b m$. Compute the least **positive** residue

$$h\equiv -(b^K/d)U_m\bmod Q,\qquad 1\le h\le Q.$$

Then $(b^K/d)U_m+h=Q(P_K+1)$, including when $Q=1$. Thus $c_K=\mathbf1_{h\le Q b^K T_m}$, and for every $0\le j<G$ the condition $b^j\mid P_K+1$ is equivalent to $b^j\mid h$, since $Q$ is coprime to $b$ and $b^j\mid b^K/d$. In particular

$$C=\mathbf1_{h\le Q b^K T_m}\min(G,1+v_b(h)).$$

There is a prime-band exclusion test before the full quotient is computed. A suffix of length $j+1$ forces $h/b^j$ to be a positive integer at most $Q b^{K-j}T_m$. For each band prime $p\nmid b$ with $m=ap+r$, $1\le a<p$, its residue mod $p$ is $-(b^{K-j}/d)U_r$ by the exact reset at multiples of $p$. Use any product of these primes and take the least positive simultaneous residue. If this exceeds the rational upper bound $Qb^{K-j}u_m$, that suffix is excluded. The test also works when some of the prescribed residues vanish. Its strength depends on the actual modulus and residues.

**A prime-layer test and its precision.** Fix a prime $p\nmid b$, a stage $p\mid m$, and $a=v_p(m!)$. The recurrence gives $U_m\equiv1\bmod p$, hence $p^a$ divides the reduced denominator $q$ of $S_m$ exactly. Let $H=p^{a-1}$. Consider the $H$ rational numbers $V_i=S_m+i/H$, $0\le i<H$, with limits $V_i+T_m$ **for this single stage**. They all have exactly denominator $q$. At $p$ the highest nonintegral layer is unchanged since $p^a i/H\equiv0\bmod p$. At other primes the added rational is integral. Thus every nontrivial GF-47 top prime-band reduction $p'^{\,h}S_m\bmod p'$ ($m=hp'+r$, $1\le h<p'$) also survives. In that band the actual residue is $(-1)^h S_r/h!$, from the factorial recurrence and Wilson's theorem. This family keeps those constraints even when a top layer vanishes.

At position $n$ the $H$ phases $\{b^n V_i\}$ form a translated complete $1/H$ grid since $p\nmid b$. A correction occurs exactly in the half-open arc $[1-b^nT_m,1)$, so its count over the lifts is either $\lfloor H b^nT_m\rfloor$ or $\lceil H b^nT_m\rceil$. At the position $K-j$ this is the count of suffix lengths at least $j+1$ ($0\le j<G$). In particular their mean satisfies

$$\left|\frac1H\sum_i C_i-b^K T_m\,\frac{1-b^{-G}}{1-1/b}\right|\le G/H.$$

The mean is at most $1/(b-1)+G/H$. Yet for every sufficiently late **full** such block both zero and full-length suffixes occur among these lifts. At the left endpoint $b^{K-G+1}T_m\gg_b1/m$ by the endpoint scale and $G=\log_b(m+1)+O_b(1)$; $H\ge p^{\lfloor m/p\rfloor-1}$ suffices. At the right endpoint $b^KT_m\le1/b$ leaves an arc of length at least $1-1/b$ with no carry. Thus even exact reduced denominators and all top prime bands admit both extremal outcomes at these stages. The lift average cannot be substituted for the unknown mean for $i=0$ along the single fixed factorial trajectory.

## A product path for e with incompatible denominator support

At binary shift $n\ge1$ put $z=2^n$, $k=3z/2$, $V=(1+1/k)^k$. Its reduced denominator before scaling is exactly $k^k$ since $(k+1,k)=1$. Only 2 and 3 can divide it throughout the schedule. At the factorial stages divisible by any $p>3$ a full $p$-power survives there. The binomial formula gives a rational comparison independent of the factorial frontier. Unlike the factorial residual, the product residual approaches a nonzero **constant**.

Indeed $\delta=1-k\log(1+1/k)$ lies between $1/(2k)-1/(3k^2)$ and $1/(2k)$ by the log series. Using $\delta-\delta^2/2\le1-e^{-\delta}\le\delta$ gives

$$\frac e3\left(1-\frac{11}{12k}\right)\le z(e-V)<e/3<1.$$

For $n\ge4$ the lower bound exceeds $3/4$. Every true binary word $10$ at positions $n+1,n+2$ then gives **different rational prefixes**: the phase belongs to $[1/2,3/4)$, the factorial residual is at most $1/2$ and the product residual exceeds $3/4$. Hence the actual paired paths disagree infinitely often, since an irrational binary expansion has infinitely many $10$ transitions. This direction is a lower bound on disagreement from intrinsic transitions. It yields neither their limiting density nor a new digit frequency. The converse fails as a local test because the interval between the two residuals is larger than the cylinder for $10$.

## Fixed-orbit norm products and height tails

For $\alpha=\sqrt2,\sqrt3,\phi$ let $M=2^n$, $u=\lfloor M\alpha\rfloor$, $t=2u+1$. At a ground visit the interval for $\{M\alpha\}$ is respectively $(3-2\sqrt2,2-\sqrt2)$, $(2-\sqrt3,6-3\sqrt3)$ or $(2-\phi,4-2\phi)$. As in GF-91, let $n_r$ enumerate the visits in increasing order starting with $n_0=0$. Write $M_r=2^{n_r}$. The three positive integer defects are

$$J_n=|t^2-8M^2|,\quad |t^2-12M^2|,\quad |(t-M)^2-5M^2|,$$

respectively. The earlier criterion says $D^+(\alpha;2)<1$ iff the lower limit of $(\prod_{r<R}J_{n_r}/M_r)^{1/R}$ is positive. In fact $1/4\le 2^{n_{r+1}-n_r}J_{n_r}/M_r\le64$. The signed base-2 deficit $\log_2(M_r/J_{n_r})$ may therefore be negative. These statements use GF-68's ground criterion for $\sqrt2$ and the GF-73/GF-91 covers and written proofs. [GF-91 integer tests and gap comparison](../phase30/pi-factorial-algebraic.md#4-square-root-defects-pell-starts-and-the-orbit-of-1)

**Distinct defects in a dyadic range of indices.** For *all shifts* $4\le n<m\le2n-4$, $J_n\ne J_m$ for each of the three fixed orbits. Write $J_n=|v_n^2-c4^n|$ with $(v_n,c)=(t,8),(t,12),(t-M,5)$ respectively. Each $v_n$ is odd and $|v_n-\sqrt c\,2^n|<1$. The positive $v_n$ strictly increase here. All signed defects $v_n^2-c4^n$ are 1 modulo 8, so equality of magnitudes forces equality of signs. Subtract the two signed identities to obtain

$$2^{2n}\mid(v_m-v_n)(v_m+v_n).$$

The two positive even factors have minimum 2-adic valuation 1, since their difference is twice an odd integer. One would have to be at least $2^{2n-1}$. But $v_m+v_n<4(2^m+2^n)+2\le6\cdot2^m+2<2^{2n-1}$ for $m\le2n-4$ in the nonempty range. This proves the claim. It depends on the prescribed powers of two. In particular $J$ cannot repeat inside the shell $[K,2K-4]$ for $K\ge4$, even if the ground predicate is discarded.

**Aggregate primitive-norm restriction.** Fix one field and any $R\ge1$ ground shifts in such a shell (or any subset of the shifts). With an absolute positive constant for these three fields,

$$
\left(\prod_{r=1}^R \frac{J_{n_r}}{2^{n_r}}\right)^{1/R}
\ \gg\ \frac{R\sqrt{\log(2R)}}{2^{(\sum_r n_r)/R}} .
$$

Here the $n_r$ denote the selected shifts in this inequality. One can use a fully explicit finite sieve first. Every odd prime $\ell\nmid c$ dividing $J_n$ satisfies $(c/\ell)=1$, by reducing $v_n^2\equiv c4^n\bmod\ell$ and inverting $2^n$. For a squarefree product $W$ of inert odd primes, order the distinct magnitudes $j_1<\dots<j_R$. Counting integers prime to $W$ by complete periods gives

$$j_i\ge\max\{i,\,W(i/\varphi(W)-1)\}.$$

Their product bounds the numerator of the product test from below without ineffective constants. For example in the $\sqrt2$ case one may take $W=3\cdot5\cdot11\cdot13$. Distinctness alone would give only $R!$.

Here are details for the stronger asymptotic bound. Let $f$ be the indicator of positive integers having no inert prime factor, for the real quadratic field with squarefree radicand $2,3$ or $5$. The finitely many ramified primes can be allowed. The function is completely multiplicative. Mertens' theorem in fixed reduced residue classes (published external input, K. S. Williams, *Mertens' theorem for arithmetic progressions*, 1974) gives $\sum_{\ell\le x,\, f(\ell)=1}1/\ell=\tfrac12\log\log x+O(1)$. Quadratic reciprocity gives the nontrivial quadratic characters of conductors $8,12,5$, respectively, so half the reduced classes have character $+1$. The finite Euler product then bounds $\sum_{a\le x} f(a)/a\ll\sqrt{\log(2x)}$. With Chebyshev's bound $\sum_{\ell^j\le u}\log\ell\ll u$,

$$
\sum_{h\le x}f(h)\log h
=\sum_{a\le x}f(a)\sum_{\ell^j\le x/a} f(\ell)^j\log\ell
\ll x\sum_{a\le x} f(a)/a.
$$

Split at $\sqrt x$ to obtain $\#\{h\le x:f(h)=1\}\ll x/\sqrt{\log(2x)}$. Consequently $j_i\gg i\sqrt{\log(2i)}$. Taking products proves the displayed restriction: $(R!)^{1/R}\gg R$, and the geometric mean of $\log(2i)$ for $1\le i\le R$ is $\gg\log(2R)$ by splitting at $\sqrt R$. The denominator $2^{(\sum n_r)/R}$ can still dominate this lower bound exponentially. Ridout's theorem already excludes exponentially deep *relative* deficits of fixed positive slope at all sufficiently large shifts (with an ineffective threshold). The extra information here concerns multiplicities and spacing.

**Uniform translated-interval bound.** In a shell as above, at most $O(H/\sqrt{\log(2H)})$ selected defects belong to *any* interval of $H\ge1$ consecutive integers. In particular, for every real center $T$, even one chosen after observing the whole shell,

$$\left(\prod_{r=1}^R (1+|J_{n_r}-T|)\right)^{1/R}\gg R\sqrt{\log(2R)}.$$

This rules out clustering at a large common defect value as well as at zero. Here are the sieve details. Let $S$ be the set of magnitudes in the interval. Since they are distinct, $|S|$ counts visits with their multiplicities. For each squarefree product $d$ of inert primes all elements of $S$ are coprime to $d$. Their Ramanujan sums equal $\mu(d)$ by inclusion–exclusion. Cauchy–Schwarz applied to the sum over reduced $a\bmod d$ gives

$$\sum_{a\bmod d}^{*}\left|\sum_{j\in S}e^{2\pi i a j/d}\right|^2\ge |S|^2/\varphi(d).$$

Sum over such $d\le Q$, including 1. The reduced fractions are $Q^{-2}$-separated on the circle, so the classical additive large sieve (published external input, H. L. Montgomery and R. C. Vaughan, *The large sieve*, 1973) bounds the left side by $(H+Q^2)|S|$, independently of the start of the interval. To lower bound the sum of $1/\varphi(d)$, first allow all squarefree products of inert primes $\ell\le Q^\eta$ with no restriction on $d$. Their total weight $\prod(1+1/(\ell-1))$ is $\gg_\eta\sqrt{\log Q}$ by the same Mertens theorem. Under the normalized weights each $\ell$ occurs with probability $1/\ell$. Thus the expected $\log d$ is at most $\sum_{\ell\le Q^\eta}(\log\ell)/\ell\ll \eta\log Q+1$ by Chebyshev and partial summation. Choose a fixed small $\eta>0$ so the expectation is at most $\frac12\log Q$ eventually. At least half the mass then has $d\le Q$. Taking $Q=\lfloor\sqrt H\rfloor$ proves the interval estimate, enlarging the constant for bounded $H$. Apply the estimate to intervals centered at $T$: the $i$-th smallest $1+|J_{n_r}-T|$ is $\gg i\sqrt{\log(2i)}$, and the preceding product argument applies. Relative clustering on the changing scale $M_r$ remains possible.

**A joint restriction within any of these fields.** For $\beta=(A\alpha+C)/q$, $A,C,q$ integers, $A\ne0$, $q>0$, write $z_\gamma=2M\gamma-(2\lfloor M\gamma\rfloor+1)$. Then $qz_\beta-Az_\alpha=A(2\lfloor M\alpha\rfloor+1)+2MC-q(2\lfloor M\beta\rfloor+1)$. If $A$ and $q$ have opposite parity, this is an odd integer. In particular

$$q|z_\beta|+|A|\,|z_\alpha|\ge1.$$

For example at each common shift of $\alpha$ and $2\alpha/3$, at least one odd-center distance is $\ge1/5$. Thus the **smaller** of the two logarithmic deficits $\log_2(1/|z_\gamma|)$ is at most $\log_2 5$ at every shift, and in every prefix average. This excludes simultaneous deep returns at the same shift. Which representative supplies the bound may change from shift to shift. GF-58 transfers full base-$b$ normality between irrational rational-affine representatives. A transfer of strict upper discrepancy or of an individual transition frequency would require additional information. [GF-58 Lean statement](../../NormalityChecker/ExpansionArchitecture.lean) · [Piecewise switching obstruction](../phase28/algebraic-pell-dynamics.md)

**Tail quantifiers on the prescribed orbit.** For $\sqrt2$ let $H_r=k_{\rm Pell}(2^{n_r+1})$. Then $H_r=-\log_{1+\sqrt2}(J_{n_r}/M_r)+O(1)$, by GF-91. For $F_R(h)=R^{-1}\#\{r<R:H_r\ge h\}$ the finite identity $\sum_h F_R(h)=R^{-1}\sum_{r<R}H_r$ gives the exact required bounded mean. A summable majorant uniform over all long prefixes suffices; so does uniform integrability. Fixed-height limiting bounds allow, for example, $H_{j^2}=1+j^2$ and all other heights 1, with limiting tails zero above 1 but unbounded means. Pointwise Newton, binomial and Pell enclosures can certify a chosen norm or height. The same enclosures are available at the adjustable integer starts with unit defect and unbounded height in GF-91. Their accuracy alone supplies no uniform prefix tail estimate. The shell sieve exploits the powers-of-two start, but gives no such estimate either. [Corrected Phase 29 challenge](../phase29/challenge-packets/03-sqrt2-pell-returns.md#3-exact-missing-mathematical-input)

## Exact finite measurements

Run **python3 -B scripts/phase31_classical_frontiers.py**. The following Hail measurements use integer arithmetic or rational enclosures. All cutoffs are inclusive. Infinite statements above rest on their proofs.

* For the BBP/even-Machin clocks the counts (agreement, disagreement, ordered band, ordered-band disagreement) through decimal shifts 512, 2048 and 8192 are respectively $(358,154,0,0)$, $(1426,622,0,0)$ and $(5692,2500,5,0)$. The reference is the intersection of two separately rounded rational partial-sum boxes including the final tails. Every floor and inequality is separated by its enclosure. The four original **finer** Phase 30 paths (BBP, Bellard, Machin and CC-12 kernel, width at most $10^{-n-1}$) have 0, 1 and 3 lower-prefix disagreements through 24, 48 and 96. At all 89 stages $8\le m\le96$ the exact denominator grids meet the BBP remainder interval and the Bellard signed-tail tolerance $2^{-12m}$ for $28/9$.
* For factorial suffixes the following histograms count blocks by suffix length $0,1,2,\ldots$ in that order. An end block is cut at the specified position. In base 2 through $256,1024,4096$ they are $(33,14,2,6,1)$, $(118,31,7,12,1)$, $(372,88,33,24,9,4,3,1,0,1)$, totaling **40, 85, 316** corrected positions. In base 6 the histograms are $(111,6,1)$, $(343,23,4)$, $(1112,71,16,2)$, totaling **8, 31, 109**. In base 10 they are $(137,6,1)$, $(438,15,3)$, $(1441,39,9,2)$, totaling **8, 21, 63**. Each is checked against every individual correction. The script checks the composite-radix residue formula wherever its divisibility hypothesis holds and the word-count bounds for lengths 1 through 5, including starts that cross insertions. The prime-preserving lift counts are exhausted at three positions for each of $(b,p,m)=(10,3,12),(6,5,15),(2,3,12)$.
* For the factorial/product pair through binary shifts $24,48,96$ there are **14, 31, 64** disagreements. The certified subcounts from the word $10$ with $n\ge4$ are **5, 13, 27**. Binomial summation uses an upper bound for the uncomputed positive terms.
* At final shifts $256,1024,4096$ include only ground visits having a **completed** next gap. For $\sqrt2$ the sample sizes are **108, 439, 1690** and the respective mean signed deficits $\log_2(M/J)$ lie in $[-195,-194]/1000$, $[-100,-99]/1000$, $[-10,-9]/1000$. For $\sqrt3$ the sizes are **148, 575, 2225** with intervals $[-595,-594]/1000$, $[-542,-541]/1000$, $[-490,-489]/1000$. For $\phi$ the sizes are **91, 382, 1581** with intervals $[753,754]/1000$, $[654,655]/1000$, $[540,541]/1000$. The integer product includes each actual $J$ once per completed gap. Its leading bits bound the product between rational multiples of a power of two. Raising the two mantissa bounds to power 4096 and taking integer bit lengths gives outward logarithmic bounds before division by the sample size. The code also checks GF-91's gap bounds on every completed gap and defect separation at every shift, including nonground shifts.

**Open arithmetic inputs.** Infinite decimal-7 recurrence for π needs joint information with its phase. For $e$, distribution of the rational factorial words and the true mean suffix length remain open. For the three quadratic irrationals the missing bound is a positive lower geometric mean for the normalized defects on the full sequence of returns. The finite data and the conditional transfers supply no benchmark change. Cross-model review is not independent human peer review.
