# All-base discrepancy for finite irrationality exponent and algebraic irrationals

Fix an integer $b\ge2$. Let $u_n=\{b^nx\}$ and let $D_N(x;b)$ be the extreme interval discrepancy of $u_0,\ldots,u_{N-1}$, normalized by $N$. Write $G_N=1-D_N$, $X=\log N$, and $R_N=NG_N/X^2$ for $N\ge2$. All logarithms are natural. Limits inferior take values in the extended reals.

- **Paper proof.** For every irrational $x$ of finite irrationality exponent, $\liminf R_N\ge 1/(\log b\,\log\mu(x))$. This is Phase 55, §1, already in all bases. The coefficient is attained when $\mu=3$.
- **Paper proof + External input** (Ridout, 1957). For every real algebraic irrational $x$, $R_N\to+\infty$. The proof gives coefficient one in front of $1/(\log b\,\log(1+\varepsilon))$ before the last limit.
- **Paper proof + External input** (Bugeaud–Evertse, 2008, Corollary 5.2). In fact $NG_N\gg_{b,x} X^{5/2}/\sqrt{\log X}$ for every sufficiently large $N$. Section 4 gives an explicit leading lower coefficient. Some algebraic numbers satisfying additional congruences have polynomial bounds by Kaneko's digit-change theorem.
- **External input** for the specializations to $e,\log 2,\pi$ in §3. Their coefficients are lower bounds. A fixed positive limit inferior of $G_N$ and normality of these constants remain separate questions.

Audited against math commit `6feb54b15bc84bd15a0b4faca36d0ae255abe6eb`, receipt `12f22054afed354b832fb07b5944111a8ea523c9`. The verdict on the Phase 55 general theorem is **proved as written**. The finite displacement theorems there are **Kernel-verified**. The packing and asymptotic deductions in this note are paper arguments. [Phase 55 disjoint blocks and sharpness](../phase55/w2-ex-pi-bbp-exchange-astra.md#1-a-squared-logarithmic-discrepancy-gap) · [Phase 55 restricted denominators, §4](../phase55/w1-q-allbase-priority-astra.md#4-smaller-multiplier-families-and-quantitative-gaps) · [Lean displacement theorems](../../NormalityChecker/Phase55ClassicalRecurrence.lean)

## 1. A finite packing lemma on the original orbit

For a half-open circular arc $I$ let $\ell=|I|$ and let $M(I)$ count indices $0\le j<N$ with $u_j\notin I$, including multiplicities. Replacing an interval of negative excess by its complementary arc gives the exact identity
\[
 NG_N=\inf_I\{N\ell+M(I)\}.
\]
Conversely the complement of a wrapping arc is an ordinary interval, so optimizing over these arcs gives precisely the repository discrepancy. Empty and full arcs have cost $N$. [Lean interval and arc conventions](../../NormalityChecker/SharpTranslation.lean)

Write $\|v\|=\min_{m\in\mathbb Z}|v-m|$, $a=b-1$, $z=ax$, $s=1/(b+1)$. A hit is an $n\ge0$ with $d_n=\|b^nz\|\ge s$. Since integer shifts preserve the norm,
\[
 d_n=\|a u_n\|=\|u_{n+1}-u_n\|.
\]
The $u_n$ are always the shifts of $x$. This identity applies to negative $x$ and to pairs straddling zero. The finite mean-displacement lemma directly gives $NG_N(x;b)\ge\sum_{n=0}^{N-2}d_n$. Packing uses more information than the sum, namely the actual positions of selected hits.

**Multiplier audit.** If a lower bound $\delta$ is first proved for the *mean displacement of the orbit of* $c x$, `radixDiscrepancy_le_one_sub_natMul_displacement` yields $G_N(x;b)\ge\delta/c$. At $c=b-1$ that other orbit has lag-one displacements $\|b^n(b-1)^2x\|$. Also $G_N(c x;b)\le cG_N(x;b)$ by `discDist_natMul_le`. Either transfer would cost the factor $c$, which would still preserve divergence for each fixed $b$. The identity above already measures the desired orbit, giving $C_b=1$ in the requested normalization. [Finite displacement and transfer](../../NormalityChecker/Phase55ClassicalRecurrence.lean) · [Discrepancy pseudometric](../../NormalityChecker/DiscrepancyGeometry.lean)

**Short arcs.** If there is no $m<N-1$ with both $u_m,u_{m+1}\in I$, each of the $N-1$ adjacent pairs meets an outside index and each outside index belongs to at most two pairs. Thus $2M(I)\ge N-1$. Otherwise choose such an $m$. Two points of $I$ have circle distance at most $\ell$, also when $I$ wraps. For any $u_j\in I$,
\[
 d_j\le \|a u_m\|+a\|u_j-u_m\|\le(1+a)\ell=b\ell.
\]
At a hit $n$, the inequality $d_n\le b^k d_{n-k}$ implies $d_{n-k}\ge s b^{-k}$ for $0\le k\le n$. Fix $K\ge1$ and set $L_K=s b^{-(K+1)}$. If $\ell\le L_K$ and $n\ge K-1$ is a hit, each of $n-K+1,\ldots,n$ is outside $I$, since $s b^{-(K-1)}>bL_K$. All comparisons are valid for a half-open arc at either endpoint.

**Packing against an explicit hypothesis.** Suppose $\eta>1$, $C\ge0$ and every start $p\ge0$ admits a hit $p\le t\le\eta p+C$. Let $t(p)$ be the first such hit. Set $t_1=t(K)$ and $t_{j+1}=t(t_j+K)$. The predecessor blocks are pairwise disjoint, and induction gives
\[
 t_j\le(\eta K+C)\frac{\eta^j-1}{\eta-1}.
\]
In particular with $B_K=(\eta K+C)/(\eta-1)$, any $J\ge1$ with $B_K\eta^J<N-1$ gives $J$ blocks wholly in the prefix. In the anchored short-arc case they give $M(I)\ge KJ$. The three arc cases and the infimum give
\[
 NG_N\ge\min\{N L_K,(N-1)/2,KJ\}. \tag{1}
\]
An arbitrary schedule of hits satisfying the waiting hypothesis suffices in (1). Minimality of $t(p)$ will be used in §4.

For large $N$ take $L=X^3/N$, $K=\lfloor\log(s/(bL))/\log b\rfloor$. Then $K\ge1$, $L_K\ge L$, and $K/X\to1/\log b$. For fixed $\eta,C$, $B_K\asymp K$. Taking $J=\lceil\log((N-1)/B_K)/\log\eta\rceil-1$ gives the strict endpoint in (1), $J\ge1$ eventually and $J/X\to1/\log\eta$. Both $NL_K/X^2$ and $(N-1)/(2X^2)$ tend to infinity. Hence
\[
 \liminf_{N\to\infty}R_N\ge\frac{1}{\log b\,\log\eta}. \tag{2}
\]
All constants and cutoff indices in this step may depend on $b,x,\eta,C$.

## 2. From a run to a rational, then to a first hit

If $p,\ldots,q$ are nonhits, each $b^jz$ has a unique nearest integer $m_j$ with error strictly smaller than $s<1/2$. For $p\le j<q$ the integer $m_{j+1}-b m_j$ has absolute value less than $(b+1)s=1$, hence vanishes. It follows that
\[
 \left|z-\frac{m_p}{b^p}\right|
   =b^{-q}|b^qz-m_q| < s b^{-q}. \tag{3}
\]
This includes $q=p$ and $p=0$. The signed error permits both lifts around zero. Equality at $s$ counts as a hit. For example $s$ and $bs=1-s$ have different nearest integers and both attain the threshold. An infinite nonhit tail in (3) would imply $z=m_p/b^p$. Thus every irrational $z$ has a first hit $t(p)$ at every start.

Suppose $|z-m/b^p|\ge c b^{-\eta p}$ for all $p\ge0,m\in\mathbb Z$, with fixed $c>0$ and $\eta>1$. For $t(p)>p$ apply (3) with $q=t(p)-1$ to get $t(p)<\eta p+1+\log(s/c)/\log b$. The case $t(p)=p$ also satisfies $t(p)\le\eta p+C$ with $C=\max\{0,1+\log(s/c)/\log b\}$. This lower bound from **every** start allows the restart at $t_j+K$ in (1).

**Finite irrationality exponent.** For each $\eta>\mu(x)$ there are only finitely many reduced rationals violating $|x-u/v|\ge v^{-\eta}$. Taking the minimum of $1$ and their positive scaled errors gives a uniform $c_x>0$. Reducing $m/(a b^p)$ decreases its denominator, so
\[
 |z-m/b^p|=a\,|x-m/(a b^p)|\ge c_x a^{1-\eta}b^{-\eta p}.
\]
Apply (2) at fixed $\eta$ and let $\eta\downarrow\mu(x)$. Every irrational has $\mu(x)\ge2$, so this passage includes $\mu=2$ without requiring a uniform exponent-two estimate. This proves the coefficient in the first statement. More generally at a fixed integer lag $h\ge1$, use $a=b^h-1$, $N-h$ pairs, $d_n=\|u_{n+h}-u_n\|$ and $b^h\ell$ in the short-arc test. Replacing $b$ in $s/(bL)$ by $b^h$ changes $K$ by a bounded amount. The coefficient is identical.

**Algebraic irrational.** The nonzero integer multiple $z=(b-1)x$ is algebraic irrational. Let $S$ be the finite set of prime divisors of $b$. Ridout implies that for every $\varepsilon>0$ there are only finitely many reduced $u/v$, $v>0$ supported on $S$ in the denominator, with $|z-u/v|<v^{-1-\varepsilon}$. In the two-set formulation use an empty numerator prime set and $\prod_{\ell\in S}|v|_\ell=v^{-1}$. In the common-set formulation the numerator factors are at most one. Handle $0/1$ separately if zero numerators are excluded. This is an **External input**. The denominator-only estimate also appears explicitly as (1.2) of Bennett–Bugeaud. [Ridout, Mathematika 4 (1957), 125–131](https://doi.org/10.1112/S0025579300001182) · [Rivoal, Theorem 1](https://www.numdam.org/item/10.5802/acirm.10.pdf#page=4) · [Bugeaud, Theorem E.8](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=266) · [Bennett–Bugeaud, (1.2)](https://personal.math.ubc.ca/~bennett/BeBu-Acta-2012.pdf#page=1)

Define $c_\varepsilon$ as the minimum of $1$, $|z|$, and the finitely many positive $v^{1+\varepsilon}|z-u/v|$ at the exceptions. For any $m,p$ use $g=\gcd(|m|,b^p)$ and $v=b^p/g$. Its prime support lies in $S$ and $v\le b^p$. Consequently
\[
 |z-m/b^p|\ge c_\varepsilon v^{-1-\varepsilon}\ge c_\varepsilon b^{-(1+\varepsilon)p}.
\]
This one choice handles small $p$ and arbitrary repetitions of an exceptional reduced fraction at later unreduced denominators. For each fixed $\varepsilon>0$ the waiting estimate and (2) now give $\liminf R_N\ge1/(\log b\,\log(1+\varepsilon))$. For any target $A$ first choose $\varepsilon$ so this lower bound exceeds $A$, then take $N$ sufficiently large for that fixed $\varepsilon$. Thus $R_N\to+\infty$. Ridout alone supplies no effective $N(A)$ here.

## 3. Named constants and exact sharpness example

For every fixed integer $b\ge2$ the following specialize the Phase 55 paper theorem. The literature supplies each exponent.

- **External input, Euler's number.** $\liminf R_N(e;b)\ge1/(\log b\,\log2)$. Euler's continued fraction has partial quotients $1,2k,1$ in successive triples following $a_0=2$. Its denominators grow at least as fast as Fibonacci numbers while $a_{n+1}=O(n)$. The continued-fraction formula $\mu=2+\limsup_n\log a_{n+1}/\log q_n$ gives exactly $2$. [Cohn's proof of Euler's expansion, v3](https://arxiv.org/pdf/math/0601660v3)
- **External input, natural logarithm of two.** Put $M=357455391/10^8$. Marcovecchio's Theorem 1.1 proves $\mu(\log2)<M<358/100$. Hence $\liminf R_N(\log2;b)>1/(\log b\,\log M)>1/(\log b\,\log(358/100))$. The strict comparison uses the generic coefficient at $\mu(\log2)$. [Marcovecchio, Acta Arithmetica 139 (2009), Theorem 1.1](https://www.impan.pl/shop/en/publication/transaction/download/product/82234#page=1)
- **External input, circle constant.** Let $M_\pi$ denote the exact ratio plus one in the last display of Zeilberger–Zudilin, Part II. They prove $\mu(\pi)\le M_\pi=7.10320533413700172750577342281\ldots$. Thus $\liminf R_N(\pi;b)\ge1/(\log b\,\log M_\pi)>1/(\log b\,\log(711/100))$. A valid outward decimal bound is $7.103205334138$. The requested truncated $7.103205334137$ is strictly **below** the source's upper bound. Whether $\mu(\pi)$ itself lies below that truncation is undecided by this citation. [Zeilberger–Zudilin, 2020, v2, final display](https://arxiv.org/pdf/1912.06345v2#page=13)

**Paper proof of equality at exponent three.** Fix $b$ and take $x_b=\sum_{k\ge1} b^{-3^k}$. Its digit sequence has unbounded gaps between successive ones and is not eventually periodic. A truncation with last denominator $Q=b^{3^k}$ is reduced since its numerator is $1\bmod b$. Its error lies between $Q^{-3}$ and $2Q^{-3}$, giving $\mu(x_b)\ge3$. For a large denominator $v$, choose the first $Q\ge\sqrt{4v}$, so $Q\le(4v)^{3/2}$. If $u/v$ is this truncation then $v\ge Q$ and its error is at least $v^{-3}$. Otherwise its error is at least $1/(vQ)-2/Q^3\ge1/(2vQ)\gg v^{-5/2}$. Hence $\mu(x_b)=3$.

Let $k=\lceil\log N/\log b\rceil$. A row with no spike in its next $k$ digit places has fractional part at most $b^{-k}/(b-1)$ and lies in $[0,2b^{-k})$. Its complementary count is at most $k$ times the number of spikes through $N+k$, hence at most $k(\log(N+k)/\log3+O(1))$. The arc length costs $O(1)$ after multiplying by $N$. With (2) this proves $R_N(x_b;b)\to1/(\log b\,\log3)$. The example attains the universal bound at this exponent in its defining base. Optimality for each named constant is **Open**. [Phase 55 construction](../phase55/w2-ex-pi-bbp-exchange-astra.md#1-a-squared-logarithmic-discrepancy-gap)

## 4. A quantitative algebraic bound from distinct approximants

**Paper proof + External input.** Let $d=[\mathbb Q(x):\mathbb Q]\ge2$ and $C_d=2^{35}\log(6d)$. For every fixed integer base $b\ge2$,
\[
 \liminf_{N\to\infty}\frac{NG_N(x;b)\sqrt{\log\log N}}{(\log N)^{5/2}}
 \ \ge\ \frac{1}{16\sqrt{C_d}\log b}. \tag{4}
\]
The coefficient is a convenient explicit choice. The exponent $5/2$ comes from counting disjoint blocks using the quantitative restricted-approximation theorem itself.

**External input.** Bugeaud–Evertse, Corollary 5.2, bounds the number of rational lines occupied by integer pairs $(m,y)$ satisfying a system of local inequalities when $y>\max(2H(z),2^{4/u})$. Here $H$ is absolute multiplicative height. For $y=b^p$, take $S_1=\varnothing$, $S_2=\{\ell:\ell\mid b\}$ (primes), $f_\infty=1+u$, and $f_\ell=-\log|b|_\ell/\log b$. The $f_\ell$ sum to one and $|y|_\ell=y^{-f_\ell}$ identically. Thus $|z-m/y|\le y^{-1-u}$ puts the pair on one of at most
\[
 F_d(u)=2^{32}(1+u^{-1})^3\log(6d)\log((1+u^{-1})\log(6d))
\]
lines. The statement allows unreduced pairs, and $z$ has degree $d$. This distinction matters when $b$ is composite or the same fraction has several presentations. [Bugeaud–Evertse, Acta Arithmetica 133 (2008), (5.10)–(5.13), Corollary 5.2](https://www.impan.pl/shop/en/publication/transaction/download/product/83574#page=9)

**The greedy gaps give distinct lines.** Keep $K$ and $L$ from §1. Start at $p_0=\lceil\sqrt N\rceil$. Given $p_i<N-1$, take $t_i=t(p_i)$ and $p_{i+1}=t_i+K$. Stop at the first $J$ with $p_J\ge N-1$. This terminates since the starts increase by at least $K$. Discard the last hit if necessary. The first $J-1$ hits are $<N-1$, separated by at least $K$, and their predecessor blocks lie in the prefix since $p_0\ge K$ eventually.

Write $\rho_i=(t_i-p_i)/p_i$ for $0\le i<J$. If $\rho_i>0$, (3) at $q=t_i-1$ gives $r_i=m_{p_i}/b^{p_i}$ and
\[
 |z-r_i|< b s\, b^{-t_i}<b^{-t_i}.
\]
At the intervening hit, $|b^{t_i}(z-r_i)|\ge d_{t_i}\ge s$ since $b^{t_i}r_i$ is an integer. At any later start $p_j\ge t_i+K$ that absolute error is at least $s b^{p_j-t_i}$ in units of $b^{-p_j}$. A later positive gap starts with a nearest integer error strictly less than $s$. It follows that $r_j\ne r_i$. This proves injectivity into rational lines even if some $m_{p_i}$ are divisible by $b$.

**Bound the jumps.** There is a fixed $B$ with $\rho_i\le B$ for all the starts under consideration. For an effective choice take the irreducible integer polynomial $P$ of $z$ and $M=\max(1,\max_{|w-z|\le1}|P'(w)|)$. For $r=m/y$ within one of $z$, $|P(r)|\ge y^{-d}$ and $|P(r)|\le M|r-z|$. Hence for positive gaps $t_i< d p_i+\log_b M$. Thus $B=d$ works for all large $N$.

Put $v=2\sqrt{C_d}\sqrt{\log X/X}$. Eventually $0<v<1$, $K/\sqrt N\le v$, and $b^{p_0}>\max(2H(z),2^{4/v})$. These inequalities use $p_0\ge\sqrt N$ and $v^{-1}=O(\sqrt X)$. For every real $v\le u\le1$ we may apply Corollary 5.2 at threshold $u$ to all selected $\rho_i\ge u$ simultaneously for that $u$. Indeed $b^{-t_i}\le(b^{p_i})^{-1-u}$, the height cutoff holds, and the lines are distinct. Hence $\#\{i:\rho_i\ge u\}\le F_d(u)$, including $u=1$. For all larger $u$ the same count is at most $F_d(1)$.

Integrating the finite tail count gives $\sum_i\rho_i\le Jv+E$, where
\[
 E\le d F_d(1)+\int_v^1 F_d(u)\,du
 \le d F_d(1)+\frac{C_d}{2v^2}\log\!\left(\frac{2\log(6d)}{v}\right).
\]
Here $(1+u^{-1})^3\le8u^{-3}$ and the logarithm in the integrand is bounded by its value at $v$. The displayed upper bound divided by $X$ tends to $1/16$ because $v^2=4C_d\log X/X$. In particular $E\le X/8$ eventually.

Finally $\log(p_J/p_0)\ge X/2-o(1)$, while
\[
 \log(p_J/p_0)=\sum_{i<J}\log(1+\rho_i+K/p_i)\le 2Jv+E.
\]
Hence $J\ge X/(8v)$ for all sufficiently large $N$. In an anchored short arc $M(I)\ge K(J-1)$, giving (4) since $K/X\to1/\log b$. Long arcs cost at least $X^3$ and unanchored arcs cost at least $(N-1)/2$, each dominating the scale in (4). This proof uses a uniform bound on the **number** of large jumps. It requires no uniform pointwise waiting inequality with $\varepsilon$ depending on $N$.

### What digit counts alone give

For $H$ distinct hits $t_1<\cdots<t_H$, each at least $K-1$, the exact size of the union of their length-$K$ predecessor blocks is
\[
 K+\sum_{j=2}^{H}\min\{K,t_j-t_{j-1}\}.
\]
A cluster of $H$ consecutive times costs just $K+H-1$. The spacing issue occurs on genuine radix orbits. In base two, $x=1/5$ has displacements $1/5,2/5,1/5,2/5,\ldots$. Its hits have spacing two, yielding exactly $K+2(H-1)$ rows for $K\ge2$. The strict margins preserve any given finite prefix of this hit pattern on an open neighborhood of $x$, which contains algebraic irrationals. In contrast, $x=1/(2^K-1)$, $K\ge3$, has precisely one hit per period at residue $K-1$, hence exactly $KH$ rows for $H$ full blocks. These are finite-pattern controls. They refute the multiplication of a raw count by $K$ without spacing information. The distinct-line estimate supplies that missing information in (4).

A lower bound on actual *digit changes* does transfer once without a spacing factor. If the next two digits at $u_j$ differ, then $d_j\ge b^{-2}$. Indeed if $\|a u_j\|<b^{-2}$ then $u_j$ is within $1/(a b^2)$ of a fixed point $k/a$. For $1\le k<a$, its two-digit cylinder $kk$ has endpoints $k(b+1)/b^2$ and $(k(b+1)+1)/b^2$, at respective distances $k/(ab^2)$ and $(a-k)/(ab^2)$ from $k/a$. Near either side of $0\bmod1$ both digits are $0$ or both are $b-1$. Thus for the number $DC$ of changes between the first $N$ fractional digits, $NG_N\ge DC/b^2$ by the finite lag-one sum. This also shows why a polynomial count of just the digit one is insufficient. A long run of ones can have only two end transitions and can lie near $0$ from the left in the circle.

Kaneko's 2010 binary Theorem 1.1 gives a polynomial bound when an odd prime divides all nonconstant coefficients of the minimal polynomial but does not divide its constant coefficient. For instance for $x=1/\sqrt3$ in base two the preceding inequality gives $\liminf NG_N/\sqrt N\ge1/(4\sqrt2)$, since changing the digit-index convention here alters the count by $O(1)$. Kaneko's 2012 Theorem 2.1 gives $NG_N\gg_{b,x}N^{1/d}$ for positive algebraic irrationals with primitive minimal polynomial $\sum_{j=0}^d A_jT^j$ admitting $u\ge1$ coprime to $b$, dividing each $A_j(b-1)^{d-j}$ for $j\ge1$, and failing to divide $A_0(b-1)^d$. Monic polynomials cannot meet this condition. No universal $N^\alpha$ bound is deduced here. [Kaneko, J. Austral. Math. Soc. 89 (2010), Theorem 1.1](https://doi.org/10.1017/S1446788710001503) · [Kaneko, Uniform Distribution Theory 7 (2012), Theorem 2.1](https://pcwww.liv.ac.uk/~karpenk/JournalUDT/vol07/no2/07Kaneko35-11.pdf)

## 5. Literature overlap and scope

Source check of 7 December 2026. The search used arXiv, publisher and author texts, the Bugeaud monograph and citations from the named papers. A second search by the same reader used “extreme discrepancy”, “near one”, “fractional parts of geometric progressions”, “number of digit changes”, “quantitative Ridout”, and shrinking-interval variants. The closest checked results have the following precise relationships.

- **Known after translation of notation.** The restricted approximation in §2 and sublinear lengths of constant runs are classical Ridout consequences. Bennett–Bugeaud display the arbitrary-base norm inequality. Bugeaud §8.4 gives the superlogarithmic count of ordinary digit changes and its quantitative refinement. Bugeaud–Evertse Theorem 3.1 gives $DC(N)\gg_d X^{3/2}/\sqrt{\log X}$. Their §8 controls large ratios of successive digit-change positions using their Corollary 5.2. Section 4 applies this same source to gaps *after each $K$-step restart*, proving distinctness of the associated fractions before counting lines. [Bennett–Bugeaud, (1.2)](https://personal.math.ubc.ca/~bennett/BeBu-Acta-2012.pdf) · [Bugeaud, §8.4 and Appendix E](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf) · [Bugeaud–Evertse, Theorem 3.1 and §8](https://arxiv.org/pdf/0709.1560v1)
- **Partial or adjacent result only.** Adamczewski–Bugeaud's Theorem 1 gives $p(k)/k\to\infty$ for the number of distinct words of length $k$ anywhere in the expansion. A word's first occurrence can lie beyond a given prefix. Bailey–Crandall's normality deductions for particular series use Hypothesis A. Bailey–Borwein–Crandall–Pomerance Theorem 7.1 counts binary ones, and Kaneko's *Integers* paper counts one-sided fractional-part excursions. These statistics do not supply disjoint shrinking-arc exclusions. Normal-number discrepancy estimates for particular constructions concern the small-$D_N$ regime. [Adamczewski–Bugeaud, 2005 preprint, Annals 165 (2007)](https://annals.math.princeton.edu/2007/165-2/p04) · [Bailey–Crandall, Theorem 1.1](https://www.davidhbailey.com/dhbpapers/baicran.pdf) · [Bailey et al., Theorem 7.1](https://www.davidhbailey.com/dhbpapers/algebraic-bits.pdf) · [Kaneko, Integers 10 (2010), A5](https://math.colgate.edu/~integers/k5/k5.pdf) · [Hofer–Larcher, constructed normal numbers](https://doi.org/10.1016/j.jco.2023.101767)
- **Formal corollary not stated** in the checked external papers. The three finite-exponent specializations follow from Phase 55 and the named exponents. The Ridout divergence follows on combining the classical restricted estimate with the Phase 55 packing proof. The additional argument in (4) is the passage from the quantitative line count to the number of *separated* hits. The external texts checked do not state the exact prefix discrepancy conclusions (2) or (4). Priority beyond this search is **Open**. No exhaustive MathSciNet/zbMATH forward citation review or independent human specialist review was performed. Cross-model review is not independent human peer review.

## 6. Lean 4 specification for Wave III

The following are proposed signatures. Use `NormalityChecker.radixDiscrepancy` and `NormalityChecker.SimpleNormalityKernel.distInt` with the Phase 55 imports. The waiting hypothesis on the original radix orbit quantifies over every start. Its finite and eventual forms express (1) and (2). The third signature gives divergence.

~~~lean
open Filter
open NormalityChecker NormalityChecker.SimpleNormalityKernel

def RadixHitWait (b : ℕ) (x η C : ℝ) : Prop :=
  ∀ p : ℕ, ∃ t : ℕ, p ≤ t ∧ (t : ℝ) ≤ η * (p : ℝ) + C ∧
    1 / ((b : ℝ) + 1) ≤ distInt ((b : ℝ) ^ t * (((b : ℝ) - 1) * x))

theorem radix_gap_mass_of_wait {b N K J : ℕ} {x η C : ℝ}
    (hb : 2 ≤ b) (hN : 2 ≤ N) (hK : 1 ≤ K) (hJ : 1 ≤ J)
    (hη : 1 < η) (hC : 0 ≤ C) (hw : RadixHitWait b x η C)
    (hfit : ((η * (K : ℝ) + C) / (η - 1)) * η ^ J < (N : ℝ) - 1) :
    min ((N : ℝ) / (((b : ℝ) + 1) * (b : ℝ) ^ (K + 1)))
      (min (((N : ℝ) - 1) / 2) ((K : ℝ) * (J : ℝ))) ≤
      (N : ℝ) * (1 - radixDiscrepancy b x N)

theorem eventually_radix_gap_of_wait {b : ℕ} {x η C : ℝ}
    (hb : 2 ≤ b) (hη : 1 < η) (hC : 0 ≤ C)
    (hw : RadixHitWait b x η C) {A : ℝ}
    (hA : A < 1 / (Real.log (b : ℝ) * Real.log η)) :
    ∀ᶠ N : ℕ in atTop,
      A ≤ (N : ℝ) * (1 - radixDiscrepancy b x N) / (Real.log (N : ℝ)) ^ 2

theorem tendsto_radix_gap_of_all_waits {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (hw : ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 ≤ C ∧ RadixHitWait b x (1 + ε) C) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b x N) / (Real.log (N : ℝ)) ^ 2)
      atTop atTop
~~~

For the finite proof choose a selection function from `hw` once. Recur with starts $K,t_1+K,\ldots$. Each map $(i,k)\mapsto t_i-k$, $1\le i\le J$, $0\le k<K$, is well-defined in the prefix and the combined map is injective by the separation. Use `SharpTranslation.interval_eq_arc_excess` and `sampleDisc_le_of` to pass the uniform arc bound to discrepancy. The two-point circle-distance lemma local to the Phase 55 file is private. A local proof from `near_iff_distInt_le`, subtracting the two integer lifts of the arc coordinates, suffices.

For divergence use a strictly larger target in the eventual lower bound. For finite exponent assume the analogous wait for every $\eta>\mu$ with $2\le\mu$, then use continuity from above. The eventual formulation covers an infinite liminf. Equation (3) gives a separate elementary lemma taking an explicit approximation inequality to `RadixHitWait`. Ridout, the named exponent inputs, and the quantitative line count belong to the paper application.

**Signature check.** Hail elaborated the definition and all three proposition types against the built `NormalityChecker.Phase55ClassicalRecurrence` import. An in-memory `lean --stdin` invocation used bodyless declarations and `#check` for the three signatures and exited 0. The proof bodies are Wave III work. The asymptotic statements retain their **Paper proof** labels.

## 7. Exact replay

**Finite certificate.** Run the [standalone verifier](../../scripts/phase56_w1_disc_astra.py) with either command. Arithmetic uses integers and fractions. The source audit rejects assertions, true division (including augmented division), float or complex literals and constructors, and exponentiation syntax. A checked helper accepts nonnegative integer exponents. Ten negative controls exercise the audit.

~~~sh
python -I -B scripts/phase56_w1_disc_astra.py
python -I -B -O scripts/phase56_w1_disc_astra.py
~~~

- For $b=2,3,4,6,10$, enumerate reduced $x$ in $[-1,1]$ of denominators 2 through 25, with 13 displacement rows. Check all 38,170 subintervals of nonhits, both signed lifts, reductions, 16,732 digit changes, and a threshold equality failure control for the non-strict variant.
- For $z=(b-1)\sqrt2$ in bases $2,3,6,10,16$, integer squaring and integer square root classify hits. Test 2,400 waiting bounds on $0\le p<160$ at $\varepsilon=1/2,1/4,1/8$ using directly checked rational lower radii. Of these waits 771 are positive. Three greedy spacings give 283 distinct positive-gap approximants summed over the separate schedules.
- The exact arc supremum is computed from cyclic sublist spans on 41-point rational orbits. Tests cover 144 exclusions of length at least three, 72 of them on wrapping arcs, 273 no-pair arcs, and 120 finite multiplier transfers. Eighteen coefficients are compared by rational upper and lower logarithm series. Additional checks cover 552 affine waiting recurrences, 18 abstract block unions, six actual sized cluster/separation controls, nine finite tail integrals, and 60 large-jump approximation inequalities.

**Replay receipt.** Windows AMD64, CPython 3.13.13, and Hail Linux x86_64, CPython 3.14.4. All four isolated-mode runs exited 0. Hail received the same script bytes into an anonymous memory file. Both modes and both hosts produced identical raw output.

- Script, 13,872 bytes, SHA-256 `eb788bda7ce787493a3570a242b57f6916a11854860057337dff01fe331322e2`.
- Standard output, 436 LF-only ASCII bytes, SHA-256 `4642a3f67a48199e91d84e46858f83013b8519ff0de6ef7e80313422f618536b`.
- Standard error, zero bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

These are finite checks of the specified inputs. The limiting assertions follow from the proofs in §§1–4. The proof and source comparisons received author self-review. No benchmark status change follows from this replay.
