# Referee report on the ordinary Lambert value E(4)

**Verdict.** The binary transition and mixed-word theorems in F4 of `a5f1469` hold. For the ordinary value, the argument below gives the following explicit bounds, with overlapping occurrences counted inside the first $N$ fractional binary digits.

~~~math
\underline f_{01}(E(4);2),\ \underline f_{10}(E(4);2)\ \ge 2^{-17},
\qquad
\liminf_{N\to\infty}\frac{\mathrm{tr}_N(E(4))}{N}\ge 2^{-16},
\qquad
D^+(E(4);2)\le 1-2^{-17}.
~~~

Both digits therefore have positive lower frequency and $E(4)\notin K_2$. For each fixed integer $r\ge1$ and each integer $k\ge r+1$, both $0^r1$ and $10^r$ have positive lower binary frequency in $E(2^k)$. Binary simple normality of $E(4)$ remains open. These are **Paper proof** conclusions. The inherited route uses **External input** from a published sieve theorem. Below I give a second proof of that sieve step and a **Finite certificate** for weaker coefficient bounds that already suffice. Cross-model review is not independent human peer review. [F4 under review](../lambert-reciprocal.md) · [GF-42, B1.2–B1.3](../../phase25/generalized-lambert-and-eplus.md)

## The value, the columns and the entire tail

Write $Q=2^k$. Expanding the geometric series gives $x=E(Q)=\sum_{m\ge1}(Q^m-1)^{-1}=\sum_{n\ge1}\tau(n)2^{-kn}$. Each set bit $i$, numbered from 0 at the least significant end of $\tau(n)$, contributes one unit in binary column $kn-i$. Let $R_j$ count these units **with multiplicity**. The anchor $q(n)=kn-V(n)$, where $V(n)=v_2(\tau(n))$, is the column of one actual bit. For instance, $n=4$ has ordinary coefficient 3, anchor coefficient $2^{V(4)}=1$, and squarefree-index coefficient $2^{\omega(4)}=2$. The signed series $E_+(Q)$ already has coefficient 0 at $n=2$. Only the support of the auxiliary arrivals transfers to $x$.

The auxiliary coefficients $2^{V(n)}$ are positive everywhere, bounded by $\tau(n)\ll_\epsilon n^\epsilon$, and have odd part 1. The displacement is additive on coprime arguments with $V(p)=1,\ V(p^e)=v_2(e+1)\le\log_2(e+1)$. Since $\tau(n)\le n$, all columns have $kn-i\ge1$. Thus $k>1=C_U$ meets GF-42's stated stretch condition on the auxiliary series. For the ordinary coefficients its odd-part mean is greater than 2, so a direct application at $k=2$ would fail.

Let $M=\lfloor N/k\rfloor$. A bit in column $j$ requires $j/k\le n\le j/k+O_k(\log(j+2))$, by $i\le\log_2 n$. Each such $n$ supplies at most one bit to $j$. Thus $R_j=O_k(\log(j+2))$. In counting all units through column $N$, at most $O_k(\log N)$ extra source coefficients beyond $M$ enter, each with $O(\log N)$ bits. Consequently
$\sum_{j\le N}R_j=(C/k)N+o(N)$, where $C$ is the natural mean of $s_2(\tau(n))$ and $C\le1.339116$. [Coefficient mean and finite upper bound, §§3–4](../../phase24/dense-digit-mass-and-lambert.md)

Define $A_j=\sum_{t=1}^j2^{j-t}R_t$ and $c_j=\lfloor\sum_{t\ge1}2^{-t}R_{j+t}\rfloor$, including $j=0$. Then $\lfloor2^jx\rfloor=A_j+c_j$, and $c_N=O_k(\log(N+2))$ by summing the logarithmic column bound against the **entire** geometric tail. The canonical digit $d_j=\lfloor2^jx\rfloor-2\lfloor2^{j-1}x\rfloor$ satisfies

~~~math
R_j+c_j=d_j+2c_{j-1},
\qquad
\sum_{j=1}^N(d_j+c_{j-1})=\sum_{j=1}^NR_j+c_N-c_0.
~~~

Call $j$ dead when $R_j=c_j=0$, equivalently $d_j=c_{j-1}=0$. Every nondead position costs at least one on the left of the sum. Hence its upper fraction is at most $C/k$, even in prefixes with a carry from beyond $N$. This bound does not assume any individual incoming carry vanishes.

## The sieve assertion with its quantifiers

For any fixed $k\ge2$ and $\varepsilon>0$, there exists a fixed $G$ such that the upper natural density of starts $a$ with $[a,a+G)\cap q(\mathbb N)=\varnothing$ is less than $\varepsilon$. All sufficiently large $G$ then work by inclusion. Here $N$ goes to infinity through **all integers**. No claim about every translated short interval is required.

To reconstruct this, fix an error parameter $\xi>0$. Choose a prime cutoff $P_0\ge5$ large, a small-prime contribution cutoff $K$ large in terms of $P_0,\xi$, and a fixed $\eta>0$ small in terms of $\xi$. Set $B=K+\lfloor1/\eta\rfloor$. The window length $G$ is chosen **after** $B$, so $B/G$ and $k/G$ can both be made small. The sieve cutoff $z=M^\eta$ grows with $N$ while $G$ stays fixed. Write $L=\log\log M$.

Keep $m\le M$ with no prime square $p^2\mid m$ for $p>P_0$, with $V_{\le P_0}(m)\le K$, and with $\prod_{P_0<p\le z,\ p\mid m}p\le M^{1/8}$. The excluded fractions are at most $1/P_0,\ K^{-1}\sum_{p\le P_0}1/(p-1)$, and $8\eta+o(1)$, respectively. Use the union bound over squares, $v_2(e+1)\le e$, and Markov's inequality with $\sum_{p\le z}\log(p)/p=\log z+O(1)$. Denote the retained set by $\mathcal G$ and a lower bound on its limiting lower fraction by $a_0$. On it,
$V(m)=\omega_{(P_0,z]}(m)+b(m)$ with $0\le b(m)\le B$. There are at most $\lfloor1/\eta\rfloor$ prime factors above $z$, each simple. We only use good sources in a lower bound on coverage.

Let $Z_a$ count good source indices whose anchors land in $[a,a+G)$. Average over $1\le a\le N$. Every anchor in $[G,N]$ contributes $G$ starts. For fixed $G,k$, $q(m)<G$ implies $km-\log_2m<G$, leaving only finitely many $m$. The last $G-1$ possible starts may be omitted at a cost $o(1)$ in the occupied fraction. In particular $\liminf \mathbb E_a Z_a\ge a_0G/k$. For $T_U(t)=(U-|t|)_+$, the second moment satisfies

~~~math
N\mathbb E_a Z_a^2
 \le G|\mathcal G|+
 2\sum_{d\ge1}\ \sum_{m,m+d\in\mathcal G}
 T_G(kd-V(m+d)+V(m)).
~~~

The triangular weight counts the starts covered by **both** anchors, including coincident anchors. Set $d_0=\lceil(10L+G+B)/k\rceil$. A contributing $d>d_0$ forces $\omega(m+d)>10L$. For a fixed $n=m+d$ at most $(V(n)+G)/k$ such shifts contribute, with weight at most $G$. Since $V(n)\le\omega(n)+B$ on good sources, $4^{\omega(n)}\le\tau_4(n)$ and $\sum_{n\le M}\tau_4(n)\ll M(\log M)^3$, the tail is $O_{G,B,k}(M(\log M)^{3-10\log 2})=o(M)$. The bound for $\tau_4$ also follows by summing over the first three coordinates of ordered factorizations.

### Arithmetic pair bound and the published source

Fix $1\le d\le d_0$, and let $\mathcal P_d$ consist of $P_0<p\le z$ with $p\nmid d$. Primes dividing $d$ cancel in the difference of the two middle-prime counts. The exact products $u_1,u_2$ of primes in $\mathcal P_d$ dividing $m,m+d$ are coprime, squarefree, and have $u_1u_2\le M^{1/4}$ on good pairs. Enlarging $G$ to $U=G+B$ bounds the pair weight by $T_U(kd-\omega(u_2)+\omega(u_1))$. This enlargement absorbs every possible bounded displacement once.

The CRT fixes one progression mod $u_1u_2$. Every remaining prime $p$ excludes the two distinct residue classes $0,-d$ mod $p$. For a squarefree divisor $v$ of their product, the count of $m$ in the progression satisfying $v\mid m(m+d)$ is $Xg(v)+r_v$, where $X=M/(u_1u_2)$, $g(p)=2/p$, and $|r_v|\le2^{\omega(v)}$. Extending the progression to $m\le M$ only increases the upper bound. The dimension-two product condition is uniform: removal of primes can only decrease its left side. For the product over $p>P_0$, compare $(1-2/p)^{-1}$ with $(1-1/p)^{-2}(1+O(p^{-2}))$ and apply Mertens' product theorem. This gives $(1+A/\log w)(\log z'/\log w)^2$ for the interval $(w,z']$, with an absolute $A$, enlarged for bounded $w$.

**Two source corrections.** GF-42's displayed majorant over *all* $w\le p<z'$ is undefined at $w=2,z'=4$, because $1-2/2=0$. Restrict that majorant to $p>P_0$ as above. The cited p. 60 of Tenenbaum's **third edition** is also incorrect. Its sieve chapter begins on p. 67 and its Brun sieve section on p. 68. Iwaniec–Kowalski §6.4 does contain Fundamental Lemma 6.3 on p. 159. The application only needs relative error tending to zero as $s=\log D/\log z$ increases. There is no need to attribute the specific rate $\exp(-s\log s+O(s))$ to every cited formulation. Koukoulopoulos independently cites Halberstam–Richert, Theorem 2.5, p. 82. I did not inspect that book's original pages 82–85. [Koukoulopoulos, citation preceding Lemma 2.9](https://dms.umontreal.ca/~koukoulo/documents/publications/hxyzps.pdf) · [Tenenbaum, publisher's contents](https://www.ams.org/books/gsm/163/gsm163-endmatter.pdf) · [Iwaniec–Kowalski, §6.4](https://doi.org/10.1090/coll/053)

A directly readable published version is Koukoulopoulos, *The Distribution of Prime Numbers*, Theorem 19.1(a)–(c), with Axiom 2 in Chapter 18. Its upper weights have absolute value at most 1, support on divisors up to $D$, and main term $(1+O_{\kappa,A}(s^{-s/2}))\prod_p(1-g(p))$ for $D=z^s$, $s\ge u_\kappa$, $D$ sufficiently large in terms of $\kappa,A$. Here $\kappa=2$, $2<p$, and $A$ is uniform as just proved. Set $D=M^{3/8}$, so $s=3/(8\eta)$. A fixed sufficiently small $\eta$ gives factor $1+\xi$ for all large $M$, uniformly in the shift and the CRT progression. Summing the absolute remainders costs at most $O_{G,B,k}(M^{5/8}(\log M)^3)=o(M)$ because there are $O(L)$ shifts, $O(M^{1/4}\log M)$ ordered coprime pairs, and $\sum_{v\le D}2^{\omega(v)}\ll D\log D$. [Author's text, Theorem 19.1](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf) · [Published edition](https://doi.org/10.1090/gsm/203)

### Independent square-weight proof with a numerical constant

For an explicit relative factor, take $Y=M^{3/16}$. In this paragraph all divisors are squarefree products of the remaining sieve primes. Put $h(p)=g(p)/(1-g(p))$, extend multiplicatively, and let $H_Y=\sum_{v\le Y}h(v)$. An upper weight for the coprimality indicator of an integer $t$ is $(\sum_{v\mid t,\ v\le Y}\lambda_v)^2$ whenever $\lambda_1=1$. For $t=m(m+d)$ the main quadratic form after summation is
$\sum_{v,w}\lambda_v\lambda_w g([v,w])=\sum_\ell z_\ell^2/h(\ell)$,
where $z_\ell=\sum_{\ell\mid v}\lambda_v g(v)$. Indeed $1/g((v,w))=\sum_{\ell\mid(v,w)}1/h(\ell)$. Choose $z_\ell=\mu(\ell)h(\ell)/H_Y$ for $\ell\le Y$, zero otherwise. Möbius inversion gives $\lambda_1=1$, main form $1/H_Y$, and

~~~math
|\lambda_v|
=\frac{h(v)}{g(v)H_Y}
  \sum_{\substack{m\le Y/v\\(m,v)=1}}h(m)
\le1\quad(v\le Y).
~~~

For the inequality include all products $em$ with $e\mid v$ from this sum in $H_Y$, using $\sum_{e\mid v}h(e)=h(v)/g(v)$. Thus the absolute CRT error per progression is at most $(\sum_{v\le Y}2^{\omega(v)})^2\ll Y^2(\log M)^2$. Its sum over the shifts and pairs is still $o(M)$.

Now $H_\infty=\prod_p(1-g(p))^{-1}$, and $H_Y/H_\infty=\Pr(T\le Y)$ for $T$ the product of independently retained primes with inclusion probabilities $g(p)$. Thus $\mathbb E\log T\le2\eta\log M+O(1)$, uniformly. Markov gives
$H_Y/H_\infty\ge1-32\eta/3-o(1)$. For $32\eta<3$ we may take the limiting upper sieve factor $S=(1-32\eta/3)^{-1}$. This proves the precise comparison needed here using only elementary sieve weights and Mertens' estimate.

### The factor of two in the second moment

For $p\in\mathcal P_d$ take independent $\xi_p$ with probabilities $1/p,1-2/p,1/p$ for $-1,0,+1$. The probability of the **specific** two prime sets $u_1,u_2$ is exactly $(u_1u_2)^{-1}\prod_{p\nmid u_1u_2}(1-2/p)$, with the product restricted to $\mathcal P_d$. Thus after the sieve one can extend the nonnegative sum to all prime-set choices. With $S_d=\sum\xi_p$, the model pair sum divided by $M$ becomes $\sum_{|t|<U}T_U(t)\Pr(S_d=kd-t)$, multiplied by the upper sieve factor. This is an upper comparison on joint counts. No lower bound on arithmetic collisions enters.

Here is an independent check of the leading constant in that sum. Set $E_d=\sum_{p\in\mathcal P_d}1/p$. Uniformly for $d\le d_0=O(L)$, $E_d/L\to1$, since the fixed lower cutoff and $z=M^\eta$ change the full harmonic prime sum by $O_{P_0,\eta}(1)$, and the primes of $d$ cost at most $\sum_{p\le d_0}1/p=o(L)$. For each fixed integer $t$,

~~~math
\sum_{1\le d\le d_0}\Pr(S_d=kd-t)\ \longrightarrow\ \frac1{2k}.
~~~

Indeed the characteristic function is $\phi_d(v)=\prod_p(1-2(1-\cos v)/p)$. Its factors are positive and $|\phi_d(v)|\le\exp[-2E_d(1-\cos v)]$. On writing $v=y/\sqrt L$, the logarithm tends uniformly in $d$ to $-y^2$ on bounded $y$, by Taylor expansion. On $|v|\le\pi$ the rescaled majorant is $e^{-c y^2}$. Fourier inversion against the Gaussian therefore gives
$\Pr(S_d=h)=(4\pi L)^{-1/2}\exp(-h^2/(4L))+o(L^{-1/2})$, uniformly in $d,h$. Sum this over $d\le A\sqrt L$ for fixed $A$. To control the rest, tilt by $\lambda=L^{-1/2}$. The moment generating function is at most $\exp(2E_d(\cosh\lambda-1))=O(1)$. For each tilted prime the zero probability is bounded below, and its combined sign probability is $\gg1/p$. Squaring the modulus of its characteristic function gives an upper bound $1-c(1-\cos v)/p$ from the two zero-to-sign pairs. The whole tilted inversion integral is consequently $O(L^{-1/2})$. Untilt to obtain $\Pr(S_d=h)\ll L^{-1/2}e^{-h/\sqrt L}$ for $h\ge0$. The discarded sum is $O_k(e^{-kA})$ for fixed $t$. Let $A\to\infty$. The one-sided Gaussian integral with step $k$ gives $1/(2k)$.

Since $U$ is a fixed integer, $\sum_tT_U(t)=U^2$. Doubling the unordered pair term, dividing by $N=kM+O(1)$, and including the diagonal now gives

~~~math
\limsup_N \mathbb E_a Z_a^2\le \frac Gk+S\frac{(G+B)^2}{k^2},
\qquad
\liminf_N\Pr_a(Z_a>0)\ge
\frac{a_0^2}{k/G+S(1+B/G)^2}.
~~~

The last inequality is Cauchy–Schwarz. For arbitrary desired coverage, choose $P_0,K,\eta$ so $a_0$ approaches 1 and $S$ approaches 1, then take $G$ large compared with $B,k$, then let $N\to\infty$. This proves the claimed empty-window bound. For a counterexample to using the mean arrival count alone, the binary sequence $0^11^10^21^20^31^3\cdots$ has mean $1/2$ but the fraction of length-$G$ all-zero windows tends to $1/2$ for each fixed $G$.

## Turning coverage into binary word starts

At a dead $j$, if $d_{j+1},\ldots,d_{j+G}$ were all zero, the recurrence and $c_j=0$ would force $R_i=c_i=0$ successively throughout those $G$ columns. Hence an anchor in the window starting at $a=j+1$ forces a one within the next $G$ digits. This is a statement about that **same** window. Each resulting zero run is charged at most $G$ times, at its last $G$ zero positions. Shifting starts by one and demanding complete windows in the prefix costs $O(G)$ boundary positions.

For ordinary $E(4)$, take $P_0=128,\ K=256,\ \eta=1/512,\ B=768,\ G=8192$. The small-prime mean is at most $\sum_{j=1}^{127}1/j<6$. The retained lower fraction is at least $1-1/128-6/256-8/512=61/64$. The explicit sieve factor is $48/47$. The preceding coverage bound is

~~~math
\frac{(61/64)^2}{2/8192+(48/47)(35/32)^2}
=\frac{174887}{235247}.
~~~

Subtract the upper nondead fraction $C/2\le0.669558$. The difference exceeds $1/16$. Each completed run of zeros contributes a distinct `01` starting at its last zero and a distinct `10` starting at its preceding one. Discarding the initial or terminal run loses at most $2G$ charges. Division by $G$ yields $2^{-17}$ for each orientation.

For extreme interval discrepancy, each `01` at digits $j,j+1$ gives two orbit entries $\{2^{j-1}x\},\{2^j x\}$ at circular distance at least $1/4$ because the first lies in $[1/4,1/2)$ and the second equals twice the first. These pairs are disjoint in orbit **indices**. Any interval of length less than $1/4$ misses at least one entry per pair, as does a complementary arc of length less than $1/4$. For intermediate lengths the trivial discrepancy bound is $3/4$. This gives $1-D_N\ge\min(1/4,\#_{01}(N)/N)$ and the stated upper bound. The tested orbit has radix 2. A general implication to radix 4 would fail already for $x=1/3=.0101\ldots{}_2$, whose radix-4 orbit is fixed. [Binary transition criterion](../../../NormalityChecker/BinaryDiscrepancy.lean)

For $r\ge2$, let $p$ be the fraction of ones and $b$ the fraction of length-$r$ starts meeting a one, with denominator $N$. Each zero in a completed run of length $<r$ starts such a window and can be assigned to its following one, with at most $r-1$ assignments per one. Thus the short-run zero fraction is at most $\min(b-p,(r-1)p)+O_r(1/N)\le(r-1)b/r+O_r(1/N)$. This last inequality follows by taking the convex combination with coefficients $(r-1)/r,1/r$.

To recover F2's upper bound on $b$, let $A_r(v)$ count all windows meeting a set bit of the zero-padded integer $v$. Summing the numbers of nonzero base-$2^r$ digits in $2^h v$ over $0\le h<r$ partitions starts by alignment. A single base-$2^r$ digit addition creates at most one more occupied position, even if a carry propagates, so $A_r$ is subadditive. It is shift invariant. On an odd $u$, $A_r(u)\le r+\lfloor\log_2u\rfloor$ by the span of its bits. The scaled true prefix $\lfloor2^Nx\rfloor$ adds the shifted first $M$ coefficients and one nonnegative integer tail $O_k(N+1)$, using $\tau(n)\le n$. That integer costs $O_{r,k}(\log(N+2))$ windows. At most $r-1$ starts cross the boundary. This gives $\limsup b\le(r+\beta)/k$, where $\beta$ is the natural mean of $\lfloor\log_2\operatorname{odd}(\tau(n))\rfloor$. The odd-part distribution follows from CRT at finite primes and the square-divisibility tail. Its convergent first moment gives uniform integrability by subtracting the convergent bounded truncations. F2's rational certificate gives $\beta\le0.436088$. [F2 and its expectation argument](../lambert-reciprocal.md) · [Exact certificate](../../../scripts/phase31_lambert_reciprocal.py)

The lower fraction of dead positions in long zero runs is therefore at least
$\delta=1-[1.339116+(r-1)(r+0.436088)/r]/k$. At the least allowed stretch $k=r+1$, $k\delta=0.224796+0.436088/r>0$. Larger $k$ increase the margin. For $r=1$ use $\delta=1-C/k>0$ for every $k\ge2$. Choose one fixed $G=G(r,k)$ with empty-window upper fraction below $\delta/2$. A positive fraction of at least $\delta/2$ survives in the last $G$ places of long runs. Each completed run $[u,v]$ with length at least $r$ supplies $0^r1$ starting at $v-r+1$ and $10^r$ starting at $u-1$. Distinct runs give distinct starts for each orientation. Boundary runs cost $O(G+r)$ charges or starts. Thus each liminf is at least $\delta/(2G)$ over arbitrary prefixes. There is no uniformity requirement as $r$ or $k$ varies.

## Independent coefficient check and prior results

There is room in the all-$r$ inequality. In fact $C+\beta<2$ suffices at every $k\ge r+1$. Here is a small rational check independent of the 2000-prime certificate. Write $U(n)=\operatorname{odd}(\tau(n))$. One has $s_2(\tau(n))\le\prod_{p^e\parallel n}s_2(e+1)$ by submultiplicativity of popcount, and $\lfloor\log_2 U\rfloor\le (U-1)/2$ for odd $U$. The multiplicative majorants have natural means equal to products of $L_p(f)=\sum_{e\ge0}(p-1)f(e+1)/p^{e+1}$, for $f=s_2,\operatorname{odd}$. Indeed their convolution with Möbius vanishes at primes and has absolutely summable reciprocal-weighted prime-power terms of order $O(p^{-2})$, since $f(e+1)\le e+1$. Summing the convolution against $\lfloor M/d\rfloor/M$ gives the means by dominated convergence.

For $p\ge3$, $L_p(\operatorname{odd})-1\le(1-1/p)(2/p^2+\sum_{e\ge4}e/p^e)<2/p^2$, by summing the geometric derivative. Also $s_2(m)-1\le(\operatorname{odd}(m)-1)/2$, so the popcount factor is at most $1+1/p^2$. For $p\le100$ sum through $e=20$ and add $p^{-21}(22+1/(p-1))$ to each factor, bounding the remaining $e+1$ tail. Multiply these factors and divide by $1-h/100$ for $h=1,2$, respectively, using $\sum_{p>100}p^{-2}\le1/100$ and $e^t\le1/(1-t)$. Exact upward rounding to millionths gives $C\le1.415223,\ \mathbb E U\le2.111057$. Hence $C+\beta\le1.9707515<2$. Even these looser bounds give each transition orientation a lower frequency of $2^{-18}$ with the same $G=8192$.

**Finite verification.** On Hail, `check_lambert()` and `check_dead_columns()` at the reviewed commit passed, and I separately evaluated the two small Euler-product bounds in rational arithmetic. I checked the square-weight normalization and quadratic form at 24 prime-set/cutoff choices, and the run-count inequalities on every binary string through length 12. I also enclosed the first 4093 bits directly from the original reciprocal denominators. For precision $J=4093+32$ take $m\le\lfloor J/k\rfloor+2$, sum the floors of $2^J/(2^{km}-1)$, and allow one unit of error per floor plus two for the geometric tail. Both endpoints gave the same 4093-bit prefix for $k=2,3,4,5,6$. Computing the incoming carries from those floors independently verified the raw-bit recurrence. At $k=2$ the prefix had 1369 dead positions, 1120 internal `01` starts and 1119 internal `10` starts. These are finite measurements.

The Hail portal check flagged the generated proof-dependency map as stale. The same check on the base tree without this report produced the identical finding.

**Priority and overlap.** GF-42 states the ordinary result for $k\ge3$. At parameter 4 it treats $E_{\rm odd}(4)$ and $E^*(4)$. Phase 27 proves disjunctivity of ordinary $E(4)$, with a count whose guaranteed proportion tends to zero, and gives positive mixed-word density for $r\ge2$ under $k>C_U+(r-1)C_{\rm pop}$. The general large-stretch word theorem has a word-dependent threshold. Phase 29 still explicitly asks for the strict upper discrepancy alternative at ordinary $E(4)$. [GF-42, §1.3](../../phase25/generalized-lambert-and-eplus.md) · [Phase 27, E2.1–E2.3](../../phase27/lambert-frontier-continuation.md) · [Phase 29, problem 1C](../../phase29/challenge-packets/01-estar4-collisions.md)

Erdős's original theorem covers irrationality at integer $Q>1$. Campbell's 2026 preprint gives infinitely many `11` in $E(2)$. Mira Cult's public positive-word-density theorem also explicitly sets $Q=2$. The primary results I located by searching for generalized Erdős–Borwein/Lambert digit densities, transitions and $E(4)$ did not contain the positive lower transition conclusion at ordinary $Q=4$. Historical priority remains unverified. [Erdős, 1948](https://users.renyi.hu/~p_erdos/1948-04.pdf) · [Campbell, arXiv:2605.24160](https://arxiv.org/abs/2605.24160) · [Mira Cult, pinned theorem](https://github.com/Mira-Cult/math/blob/149831943806a656c9efaa14cacbd9c915b2a2ba/notes/number-theory/normal-numbers/erdos-borwein-positive-word-density/README.md)
