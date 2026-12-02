# Phase 39 Wave I · Rational packets, signed states and positive partition deadlines

**Paper proof.** There is one positive dyadic partition of the terms $1/(n2^n)$ whose closing indices satisfy $M_N\le 2^{O(N/\log\log N)}$. A separate rational square-packet construction gives full-support coefficients with unbounded off-radix denominators, a remainder of finite-state strong dimension zero, and discrepancy transfer at rate $O((\log N)^{-1/2})$ from a head with polynomial prefix discrepancy. For the two signed constructions, the ray states have an exact affine-cycle law, and the sparse CRT rule changes at most $1+\omega_{\rm odd}(N)$ coordinates per release. The CRT rule exhibits a linear-height obstruction on a fixed band of primes when only one coordinate per prime is allowed in the late window.

The arguments extend [GF-211](../phase38/w1-cyclotomic-pointprocess-sol.md#i2-weighted-transfer-for-a-dense-arithmetic-remainder), [GF-203](../phase38/w1-shell-regrouping-sonnet.md#3-the-class-level-window-and-the-transducer-for-ln-2) and [GF-204](../phase38/w1-partitions-sol.md). New infinite claims are **Paper proof** with **External input** identified in place. The companion [verifier](../../scripts/phase39_partitions_states_sol.py) supplies **Finite certificates** on the ranges reported by the script. Cross-model review is not independent human peer review.

## H1–H3. Rational coefficients with reset packets

Let $b\ge2$, $T(x)=bx\bmod 1$, and let $D_N(x;b)$ denote the supremum of absolute counting error over half-open circle arcs for $T^n x$, $0\le n<N$, with counts divided by $N$. Write $\|\cdot\|$ for distance to the nearest integer. Suppose all retained starts have labels $g$ with actual masses $\pi_g$ out of $N$ and satisfy $\|T^{n+j}z-T^jg\|\le\epsilon$ for $0\le j<M$. Then

$$
D_N(y+z;b)\le 2\epsilon+\pi_{\rm bad}+\frac{M}{N}
 +\sum_g\sqrt{\pi_g}\sqrt{\frac{1+4/(b-1)}{M}+\frac{4b^M D_N(y;b)}{(b-1)M}}.
\tag{1}
$$

For an arc, expand or shrink it by $\epsilon$, using the full or empty circle if needed. Its length changes by at most $2\epsilon$. One can first use a strictly larger tolerance and let it decrease to $\epsilon$ to handle half-open endpoints. Replacing the original count by the mean of the $M$ shifted counts costs at most $M/N$. For each label and test arc $J$ let $F_g(x)$ be the average of $1_J(T^jx+T^jg)-|J|$ over $0\le j<M$. Under Haar measure the covariance of two terms at lag $h$ has magnitude at most $2b^{-h}$. After the earlier shift, integrate the later centered indicator on the earlier translated arc, partitioning into cells of length $b^{-h}$. Complete cells give zero and at most two cells meet an arc endpoint. Thus $\int F_g^2\le(1+4/(b-1))/M$. The variation of $F_g$ is at most $2\sum_{j<M}b^j/M$, and $|F_g|\le1$, so the variation of $F_g^2$ is at most $4(b^M-1)/((b-1)M)$. Summing the jumps against the discrepancy of the orbit of $y$ bounds the difference of the empirical second moment and the Haar second moment by this variation times $D_N(y;b)$. Cauchy–Schwarz on the starts with label $g$ gives their contribution in (1). Each omitted start costs at most one. The same proof works on any shifted window with the corresponding local label masses and head discrepancy.

**Rational packet theorem (Paper proof).** For $l\ge1$ use positions $l^2\le n<(l+1)^2$, with type $(j,k)=(v_2(l),v_3(l))$. For each type choose an integer $q_{jk}\ge1$ coprime to $b$, a period $P_{jk}\ge1$, and a rational periodic function $c_{jk}(n)\in q_{jk}^{-1}\mathbb Z$ with $|c_{jk}(n)|\le C$, uniformly in type. Define $c_n$ by this function inside a packet except at its last position $e=(l+1)^2-1$. At $e$, add $r_l/q_{jk}$, where $r_l$ is the centered residue modulo $q_{jk}$ of

$$
-\sum_{n=l^2}^{e} q_{jk}c_{jk}(n)b^{e-n}.
$$

The centered representative is chosen in $(-q_{jk}/2,q_{jk}/2]$. All coefficients remain bounded by $C+1/2$, and the sum of each completed packet belongs to $b^{-e}\mathbb Z$. Put $z=\sum_{n\ge1}c_n b^{-n}$ and suppose

$$
B=\sum_{j,k\ge0}\sqrt{q_{jk}P_{jk}}\,2^{-j/2}3^{-k/2}<\infty.
\tag{2}
$$

For $M,K\ge1$, the orbit of $z$ has a representative budget $O(B)$ on $[0,N)$, with $\pi_{\rm bad}=O((M+K+1)/\sqrt N)$ and $\epsilon=O_{b,C}(b^{-K})$. Consequently $D_N(y+z;b)=O_{b,C,B,\kappa}((\log N)^{-1/2})$ if $D_N(y;b)=O(N^{-\kappa})$, with the implied constant also depending on the head bound. Moreover $\Dim_{\rm FS}(z;b)=0$.

To prove the budget, retain starts $n$ for which positions $n+1$ through $n+M+K$ are inside the ordinary part of one packet. Every earlier completed packet contributes an integer after scaling by $b^n$. The current packet's past contributes a residue $a/q_{jk}$ modulo one. A representative adds this residue to $\sum_{i\ge1}c_{jk}(n+i)b^{-i}$. The tail difference at shift $h$ is at most $(2C+1/2)b^{h-M-K}/(b-1)$ for $0\le h<M$. This treatment includes the rational contribution of the past. A budget using only the future periodic word can miss that contribution. There are at most $q_{jk}P_{jk}$ labels per type, and a start removed at a boundary is within $M+K+1$ of one of $O(\sqrt N)$ packet endpoints. Put $Q=2^j3^k$. The type occupies at most $O(N/Q)$ starts, by summing $2l+1$ for $Q\mid l\le\sqrt{N+1}$, with zero starts when $Q>\sqrt{N+1}$. Cauchy–Schwarz within each type proves the budget using observed label frequencies. Choose $M=K=\lfloor(\kappa/2)\log_b N\rfloor$ in (1).

For the strong dimension, count aligned length-$M$ blocks by sampling starts $0,M,2M,\ldots$ up to the last complete block of a prefix. An interval of $2l+1$ positions has at most $(2l+1)/M+1$ sampled starts. For $N\ge M^2$ the extra $O(\sqrt N/Q)$ starts per type still give mass $O(1/Q)$, uniformly in type and $M$. For fixed $M,K$, the discarded mass tends to zero as the prefix grows. Pick a fixed $K$ large enough that the error at shift zero is at most $b^{-M}/2$. Each retained representative can then meet at most three length-$M$ base-$b$ cylinders, with the terminating expansion used on cylinder boundaries. The entropy of the conditional retained labels is at most $2\log(\sum_g\sqrt{\pi_g}/\sqrt{1-\pi_{\rm bad}})$ by Jensen's inequality. The empirical block entropy is at most the binary entropy of the discard flag plus $(1-\pi_{\rm bad})(2\log(\sum_g\sqrt{\pi_g}/\sqrt{1-\pi_{\rm bad}})+\log 3)+\pi_{\rm bad} M\log b$. Its upper limit is bounded independently of $M$. Divide by $M\log b$ and let $M\to\infty$. **External input:** the aligned block entropy characterization of finite-state strong dimension (Bourke–Hitchcock–Vinodchandran, Theorem 5.4, stated for binary alphabets and extended to finite radix-$b$ alphabets by standard alphabet recoding / Case–Lutz). [Primary paper](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf#page=12)

**Example and rational combinations (Paper proof).** Take $q_{jk}=b(j+1)+1$, and use $(2+\chi_4(n)+1_{2j+3\mid n})/q_{jk}$ with $P_{jk}=4(2j+3)$, where $\chi_4$ is zero on even integers, $1$ on $1\bmod4$ and $-1$ on $3\bmod4$. At a packet end, use the least nonnegative correction residue instead of the centered residue to keep every coefficient positive. The proof above then uses $C+1$ as the uniform bound on $|c_n|$. At starts of phase $0\bmod P_{jk}$, the unscaled periodic future has the form $A+1/(b^{2j+3}-1)$ with $\operatorname{den}(A)\mid b^4-1$. Its denominator is at least $(b^{2j+3}-1)/(b^4-1)$ by the lcm bound on the denominator of a difference. Multiplying any representative by $q_{jk}$ recovers this periodic future modulo integers, so its denominator has the same lower bound. For a fixed finite set of phases, choose $j$ large enough that every label with this phase and type $(j,0)$ is outside that set. These finitely many representatives have positive distance from the set. The relevant starts have positive lower density, by summing square lengths over $l\equiv 2^j\bmod 2^{j+1}$ with $3\nmid l$, and then counting one start in every $P_{j0}$ in each such packet. For any fixed accuracy the boundary loss is $o(N)$. Thus even an arbitrary fixed finite set of phases cannot approximate the orbit to a shrinking error on density-one starts. The rational denominators of the coefficients are unbounded, for example at ordinary starts with numerator $1$ or $2$ on arbitrarily large types.

Finite rational linear combinations of such packet series also obey the proof when their periods and denominators are bounded by polynomials in $j+k+1$. For common square endpoints, the past from completed packets lies in $Q_0^{-1}\mathbb Z$ after scaling, where $Q_0$ is the common denominator of the rational multipliers. In the current packet the past lies in $(Q_0\prod_i q_{jk,i})^{-1}\mathbb Z$, and the future period divides $\prod_i P_{jk,i}$. This gives (2) with these larger label counts, and (1) still uses their actual joint masses. The periodic functions can include sums of divisor indicators over divisors of the type period with rational weights, provided the boundedness and budget hypotheses hold.

For a packet approximation to a convergent local-factor product one can take

$$
c_{jk}(n)=\prod_{\substack{2\le d\le\lfloor\sqrt{j+1}\rfloor\\(d,b)=1}}
\bigl(1-d^{-2}1_{d^2\mid n}\bigr).
$$

All coefficients before correction are in $(0,1]$. Their period and denominator each divide the product of the selected $d^2$, of size $\exp(O(\sqrt{j+1}\log(j+2)))$. This satisfies (2), and the factors left out of the periodic profile change the infinite product by at most $\sum_{d>\lfloor\sqrt{j+1}\rfloor}d^{-2}$. The bounds apply to the square-packet series with exact end corrections. The completely unpacketized series with the infinite product at every index requires a separate bound for past phases.

## I1. Ray Transducer

Write $a_m=1/(m2^m)$, $m_j=d2^j$ for odd $d\ge3$, and take $u_0=1$ and $u_{j+1}$ the centered residue of $2^{d2^j+1}u_j+1$ modulo $d$. Centering uses $(-d/2,d/2]$. With $t=m_j$ the release at $2t$ is

$$
u_j a_t+(1-u_{j+1})a_{2t}
 =\frac{A_{d,j}}{2^{2t+j+1}},\qquad A_{d,j}=\frac{2^{t+1}u_j+1-u_{j+1}}{d}\in\mathbb Z.
\tag{3}
$$

The coefficients at every index sum to one. The dyadic ray $d=1$ uses singletons. At cutoff $N$ the only possible open index on a ray is its top $m_j\in(N/2,N]$, with coefficient $u_j$. If $u_j=0$ it is already complete at $m_j$. Otherwise it closes at $2m_j$. The release in (3) is zero exactly when $u_j=0$, since then $u_{j+1}=1$, and conversely $u_{j+1}=1$ forces $u_j=0$. For a nonzero release the sign is the sign of $u_j$, because $|1-u_{j+1}|\le(d+1)/2<2^{t+1}$. Its reduced binary denominator exponent is $2t+j+1-v_2(|1-u_{j+1}|)$. Indeed the valuation of the first numerator term in (3) exceeds that of the second. The numerator magnitude differs from $2^{t+1}|u_j|/d$ by at most $(d+1)/(2d)$.

**Exact state law (Paper proof).** Write $\operatorname{ord}_d(2)=2^a q$ with $q$ odd and put $P=\operatorname{ord}_q(2)$, using $P=1$ for $q=1$. Starting at $j=a$, the multipliers have period dividing $P$. At phase $r=0,\ldots,P-1$, compose the next $P$ affine maps into $F_r(u)=Au+B_r$ modulo $d$. The multiplier is $A=2^P\bmod d$, since the sum of the extra exponents is $d2^{a+r}(2^P-1)$, a multiple of $2^a q$. Put $x_r=u_{a+r}$ and $\delta_r=F_r(x_r)-x_r$. The states sampled at this phase are exactly

$$
\operatorname{cent}_d\bigl(x_r+\delta_r(1+A+\cdots+A^{h-1})\bigr),\qquad h\ge0.
\tag{4}
$$

For each $p^e\parallel d$, let $s=e-\min(e,v_p(\delta_r))$, using $v_p(0)=\infty$. The local return length $L_p$ is one for $s=0$. For $s>0$ it is $p^s$ when $A\equiv1\bmod p$, and $\operatorname{ord}_{p^s}(A)$ otherwise. For the latter case, multiply the geometric sum by the unit $A-1$. In the former case, the geometric sum has $p$-valuation $v_p(h)$. When $A=1$ as an integer this is immediate. Otherwise, for $A\equiv1\bmod p$ a factor with exponent prime to $p$ has geometric sum prime to $p$, and the geometric sum for a $p$th power step has valuation one by binomial expansion around $1$ for odd $p$. Factoring $h$ into these steps proves the claim. The local periods combine by lcm to give the exact phase return length $L$. It is the same at each phase, since the one-step maps are bijections and conjugate the monodromies. On phase $r$ each state in the length-$L$ list occurs with mass $1/L$. On the whole ray the exact mass of any set of states, including any sign, height range or the zero state, is its number of hits in (4) across $0\le r<P$, $0\le h<L$, divided by $PL$. The minimal state period divides $PL$ and is obtained by testing divisors of $PL$ on this finite list. The initial $a$ states can affect finite counts. For instance $d=3$ is eventually constantly $-1$, while $d=5$ has one zero in every four levels.

**Height and cross-ray dependence (Paper proof).** The centered upper bound $(d-1)/2$ has the correct order on some rays. Take $d=2^{2^a}-1$, $a\ge2$, so $\operatorname{ord}_d(2)=2^a$. After step $a$, $u+1$ doubles modulo $d$. For steps before $a$ the multiplier is $2^{1-2^j}$ modulo $d$, using $d\equiv-1\bmod 2^a$. Put $E_i=2^i-1-i$. Then $2^{E_a}(u_a+1)\equiv 2^{E_a}+\sum_{i=0}^a 2^{E_i}\bmod d$. This integer lies strictly between zero and $d$, since it is at most $(a+2)2^{E_a}<2^{2^a}-1$. A nonzero periodic doubling orbit cannot have all its centered magnitudes below $d/4$: all such points would double in magnitude without wrapping. Hence some states have $|u_j|\ge d/4-1$. For odd $c\mid d$ with $d\equiv c\bmod\operatorname{ord}_c(2)$, the ray at $d$ projects to the ray at $c$ at every level, since both multipliers and initial states agree modulo $c$. Joint laws for any fixed finite set of rays sampled at a common level can be counted on one lcm of their periods after the largest preperiod. These identities leave open the distribution over the rays whose tops move with the chronological cutoff.

## I2–I3. Sparse CRT states and observation accuracy

Let $P_N=\sum_{m\le N}a_m$. For each odd prime $p\le N$ set $k=k_p(N)=\max\{i:p^i\le N\}$, $q_p=p^k$, $m_p=q_p\lfloor N/q_p\rfloor$ and

$$
\rho_{N,p}=p^k P_N\bmod p^k .
\tag{5}
$$

Reduction here is on rationals with denominator prime to $p$, via inversion of the denominator. At an index $m\le N$ use a centered coefficient $U_N(m)$ modulo the odd part of $m$. Its local residue modulo $p^{v_p(m)}$, for $p\mid m$ odd, is $0$ unless $m=m_p$. At $m=m_p$ it is $(p^k a_m)^{-1}\rho_{N,p}\bmod p^k$. At indices of odd part one set the coefficient to zero. This prescribes all coordinates by CRT. Every nonzero coordinate is among the $m_p$, so the support lies in $(N/2,N]$ and has size at most $\pi(N)-1$ for $N\ge2$. Indeed each $m_p$ is the last multiple of $q_p$, and the next multiple is at most $2m_p$. Formula (5) is an exact joint profile of the $p$-primary residues. In particular, $p^k(P_N-\sum_m U_N(m)a_m)$ reduces to zero modulo $p^k$ at every odd $p\le N$. It follows that $C_N=P_N-\sum_m U_N(m)a_m$ is dyadic.

**Release locality (Paper proof).** Put $U_0=0$ and write $e_n$ for the $n$th unit vector. At step $n$ the signed release vector is $U_{n-1}+e_n-U_n$. For $k'=k_p(n)$ and $k=k_p(n-1)$, including $k=0$ before $p$ first appears, the update is

$$
\rho_{n,p}\equiv p^{k'-k}\rho_{n-1,p}+p^{k'}a_n\pmod{p^{k'}}.
\tag{6}
$$

If $p\nmid n$, its depth, residue and assigned index stay fixed. If $p\mid n$, its formerly assigned index may change, and its new assigned index is either the old one or $n$. To see this when the depth stays fixed, only a new multiple of $q_p$ moves the last multiple. When the depth increases, $n$ is the new prime power. The release support is therefore contained in $\{n\}\cup\{m_p(n-1):p\mid n,\ p\text{ odd},\ p<n\}$, giving size at most $1+\omega_{\rm odd}(n)$. On old indices a release coefficient is bounded by $\operatorname{odd}(m)-1$ in absolute value, by subtracting two centered residues. At $n$ the bound is $(\operatorname{odd}(n)+1)/2$.

Every nonzero release has largest index $n$. Indeed if $U_n(n)=1$, then $n$ has an odd prime factor and each odd prime dividing $n$ must be assigned to $n$, since an unassigned factor would force the coefficient to be zero modulo that prime. For each assigned $p$, (6) and the unit coefficient at $n$ imply $\rho_{n-1,p}=0\bmod p^k$, including the trivial case $k=0$. Their old coordinates thus lose only zero local contributions, and the remaining primes are unchanged. The entire release vanishes in this case. Substitution in the completed sums gives the dyadic value $C_n-C_{n-1}$. It can be evaluated with dyadic denominator $2^{E_n}$, where $E_n=\max_{m\in\operatorname{supp}(U_{n-1}+e_n-U_n)}(m+v_2(m))$ for a nonzero vector. All odd denominator factors cancel under this common binary scale. The index weights telescope to one because support eventually leaves each fixed index at $n\ge2m$. These are sparse-state releases with a fresh CRT assignment at every cutoff.

**Height versus support (Paper proof).** For $p>\sqrt N$, let $h=\lfloor N/p\rfloor<p$. Fermat's congruence gives the scaled chronological residue $\rho_{N,p}\equiv S_h=\sum_{j=1}^h 1/(j2^j)\bmod p$. The canonical assigned index is $hp$, and its coefficient is $h2^h S_h\bmod p$. For $N/5<p\le N/4$ and $p>131$, the only multiples of $p$ in the late window are $3p,4p$ and $S_4=131/192$. With a single coordinate at $3p$ its coefficient $u$ satisfies $8u\equiv131\bmod p$, and at $4p$ a single coefficient $v$ satisfies $3v\equiv131\bmod p$. Neither $8$ nor $3$ divides $131$, so $|u|\ge(p-131)/8$ or $|v|\ge(p-131)/3$, respectively. With two coordinates the projected congruence is solved by $u=16,v=1$, because $8u+3v=131$. This two-coordinate example concerns the $p$-projection. Any full CRT vector using those values must also account for the factor $3$ at $3p$. The canonical vector uses $4p$ and has a linear-height coefficient for every such prime. The bound for single coordinates holds for every late-window state satisfying class conservation, irrespective of how other primes are assigned. By the prime number theorem there are $\sim N/(20\log N)$ primes in this band, and their late coordinates are distinct for large $N$. **External input:** the prime number theorem, used only for this asymptotic count.

**Observation bounds (Paper proof).** The Ray Transducer and sparse CRT rule each satisfy $|U_N(m)|\le\operatorname{odd}(m)/2$ and late-window support. Apply the following bounds separately to either vector. Write $s_N=|\operatorname{supp} U_N|$, $m_*=\min\operatorname{supp} U_N$ when the support is nonempty, and $V_N=\sum_m U_N(m)a_m$. Then

$$
|V_N|\le\frac12\sum_{m\in\operatorname{supp} U_N}2^{-m}
\le \min\left\{\frac{s_N}{2}2^{-m_*},\ 2^{-\lfloor N/2\rfloor-1}\right\}.
\tag{7}
$$

For empty support use $V_N=0$. The chronological cutoff is $P_N$. The completed value $C_N=P_N-V_N$ at that same cutoff has settled all original indices through $\lfloor N/2\rfloor$, with no terminal assumption on larger indices. For the target $x=\log2$, the omitted chronological Taylor tail is positive and $x-P_N<2^{-N}/(N+1)$. Thus the real error of $C_N$ is $V_N+(x-P_N)$ and satisfies, for every $t\ge0$,

$$
\|T^t x-T^t C_N\|\le 2^t\left(|V_N|+\frac{2^{-N}}{N+1}\right),\qquad T(x)=2x\bmod1.
\tag{8}
$$

The exact finite state gives the sharper interval $x\in(C_N+V_N,C_N+V_N+2^{-N}/(N+1))$. In particular an error tolerance $2^{-r}$ holds for $0\le t\le\lfloor N/2\rfloor-r$ even when only the universal bound on $V_N$ is used. With the exact open aggregate included, $0\le t\le N-r$ suffices. For an actual length-$r$ digit block at shift $t$, scale the interval by $2^t$ and check that it stays inside one half-open cylinder of length $2^{-r}$ modulo one. A small absolute residual cannot be used over an unlimited observation window: for any noninteger difference some binary shift has circle distance at least $1/4$. A distance in $(0,1/4)$ doubles until it first reaches $[1/4,1/2)$, and a larger initial distance already suffices. For example $P_N-C_N$ is noninteger at prime cutoffs $N=p\ge3$ by the unique pole at $p$. The real orbit effect and the exact odd-denominator conservation are distinct facts.

Both constructions have the same odd denominator $Q_N$ for $V_N$, since $V_N=P_N-C_N$. Its $p$-depth is $k-\min(k,v_p(\rho_{N,p}))$ by (5). At shifts $t\ge N+\lfloor\log_2 N\rfloor$, the binary denominator of $V_N$ has disappeared and its rational orbit has exact period $\operatorname{ord}_{Q_N}(2)$, taking period one when $Q_N=1$. This follows from the numerator being a unit modulo the reduced denominator. The Ray and CRT open aggregates differ by a dyadic rational whose denominator divides $2^{N+\lfloor\log_2 N\rfloor}$, so their orbit phases agree at and after this shift. At earlier shifts (7) and (8) give the observation bounds. The late rational-orbit equality does not include the omitted chronological tail.

## I4. A simultaneous subexponential deadline

**Paper proof with external additive-combinatorial input.** There is a partition of the chronological indices into positive dyadic groups with

$$
M_N=\max_{G:\min G\le N}\max G\le 2^{O(N/\log\log N)}.
\tag{9}
$$

Work independently on each odd-part ray $n=d2^i$, $d$ odd. After removing the power of 2 from the denominator, the term class modulo dyadic rationals is represented in $\mathbb Z/d$ by $r_i(d)=2^{-d2^i-i}\bmod d$. Each value is a unit. If the first $q-1$ terms of any list of units in $\mathbb Z/q$ are available, their subset sums fill $\mathbb Z/q$. Starting with $\{0\}$, each new unit strictly grows a proper set of sums by translation, since a proper nonempty set cannot be invariant under a generator. We use this also as the fallback for small $d$.

**Triple collision estimate.** Let $q>1$ divide $d$ and $t=\operatorname{ord}_q(2)\ge\log_2(q+1)$. If the same residue modulo $q$ occurs at $i,i+a,i+c$ with $0<a<c<L$, then $t$ divides both $d2^i(2^a-1)+a$ and $d2^i(2^c-1)+c$. Eliminating $d2^i$ shows that $t$ divides $a(2^c-1)-c(2^a-1)$. This difference is positive because $(2^x-1)/x$ is strictly increasing on positive integer $x$, as an average of $1,2,\ldots,2^{x-1}$. It is less than $L2^L$. Therefore each residue has multiplicity at most two in any $L$ consecutive levels when $L2^L<\log_2(q+1)$.

For large $d$ let $L=L(d)$ be the largest integer $L\ge2$ satisfying $2^{4L2^L}\le d$. Then $L\asymp\log\log d$ and the collision estimate applies in every quotient of order $q>\sqrt d$. Put $B=\lceil 512d/L^2\rceil$. Take a candidate list consisting of all available levels in any $B$ disjoint slabs of $L$ consecutive levels, with at least $L/2$ available in each slab. Its length $J$ satisfies $BL/2\le J\le BL$. Its subset sums fill $\mathbb Z/d$.

For the last assertion let $H$ be the stabilizer of the subset sums. If these sums do not fill $\mathbb Z/d$, the quotient by $H$ has order $q>1$, and the projected subset sums have trivial stabilizer and are proper. For $q\le\sqrt d$, the generator argument applies because $J\ge BL/2\ge\sqrt d$. For $q>\sqrt d$, each projected value has multiplicity at most $2B$ by the collision estimate. All projected terms are nonzero units. If $\rho_j$ counts distinct projected residues of multiplicity at least $j$, then $\sum_{j=1}^{2B}\rho_j=J$. Theorem 1.6 of DeVos–Goddyn–Mohar–Šámal bounds the number of subset sums from below in the quotient by

$$
1+\frac{1}{64}\sum_{j=1}^{2B}\rho_j^2
\ge 1+\frac{J^2}{128B}\ge 1+\frac{BL^2}{512}\ge 1+d,
$$

contradicting $q\le d$. **External input:** their subsequence-sum theorem for finite abelian groups, in its trivial-stabilizer case. The quotient keeps the simultaneous modular constraints, including composite $d$. [DeVos–Goddyn–Mohar–Šámal, Theorem 1.6](https://www.impan.pl/shop/en/publication/transaction/download/product/82126#page=3)

To build the partition, after $s$ groups choose the least unused level $i$. Exclude it and the at most $s(BL+1)$ levels consumed so far. In the first $6(s+1)B$ consecutive $L$-slabs, fewer than $4(s+1)B$ slabs can have fewer than $L/2$ available levels. Each such slab uses more than $L/2$ of the excluded levels, whose number is at most $s(BL+1)+1\le2(s+1)BL$. Pick $B$ remaining slabs. Their available subset sums can target $-r_i(d)$, yielding a dyadic group through $i$ with at most $BL+1$ indices and largest level below $6(s+1)BL$. This step is deterministic if ties and subset choices are taken in a fixed order. Since each step removes the least unused level, all levels are eventually covered and $s\le i$. For small odd $d>1$, use the first $d-1$ unused levels after the anchor and the generator argument. After $s$ groups, the maximum level used in the next group is at most $(s+1)d-1$. The ray $d=1$ consists of dyadic singletons.

The group anchored at $n=d2^i$ thus has largest chronological index at most $d\,2^{O((i+1)d/L(d))}$ for $d$ in the large range, and $d\,2^{O((i+1)d)}$ uniformly if the improvement is dropped. If $d\ge\sqrt n$, use $(i+1)d\le n$ and $L(d)\gg\log\log n$. If $d<\sqrt n$, the unimproved exponent is $O(\sqrt n\log n)$. Taking the maximum over all anchors through $N$ proves (9), adjusting the constant for bounded $N$. In the language of deadline-König, the construction provides a simultaneous disjoint cover for every prefix, with a single infinite partition already specified by the greedy choices.

**Open.** The previous $(1-o(1))N\log_2 N$ lower bound applies to this partition. A polynomial upper bound is open. In this proof the triple collision estimate reaches slabs of length on the order of $\log\log d$ using only the order lower bound $\operatorname{ord}_q(2)\ge\log_2(q+1)$. A route to faster ray-only deadlines would need substantially more information about unit subset sums of unused levels, including their projections to large divisors. An approach using other odd parts would need a simultaneous allocation of indices to avoid conflicts between prime cancellations. The finite deadline criterion in GF-204 remains applicable to either approach.

## I5–I6. Simultaneous protected primes and original series alphabets

**Localization theorem (Paper proof).** Let $S$ be a finite set of primes containing all primes of $b$. Let $h>1$ have prime support in $S$ and let $w(n)$ be a rational periodic weight with period $R$ such that $h\equiv1\bmod R$. For any integer $s\ge1$, partition the original indices of $x_n=w(n)b^{-n}/n^s$ into rays $n=dh^j$, $h\nmid d$. Every ray has a finite-block partition with all block sums in $\mathbb Z[1/S]$. Whenever the weight on a ray is nonzero, a group of largest level $J$ has valuation

$$
v_p\left(\sum_{j\in G}x_{dh^j}\right)=v_p(w(d))-s(v_p(d)+Jv_p(h))-dh^J v_p(b)
\tag{10}
$$

at every $p\mid h$. The conclusion in (10) also holds at every radix prime by the same argument. At protected primes outside $bh$ one can prescribe all normalized residues simultaneously at their fixed available denominator depths.

To prove this, the weight is constant on each ray. Use singleton groups on zero rays. The part $D$ of the reduced denominator of $w(d)/d^s$ outside $S$ is the same at every ray level. For any prescribed set of protected primes $p\in S$ outside $bh$, multiply $D$ by the positive powers $p^{e_p}$ to form $D'$, where $e_p=\max(0,sv_p(d)-v_p(w(d)))$. The residue of $D'x_{dh^j}$ modulo $D'$ is a unit at every prime of $D'$, since the whole denominator depth at each such prime is fixed and exact. In particular the residue may be computed by inverting its denominator, which is prime to $D'$. Choose the target by CRT, taking zero modulo the unwanted part $D$ and any specified residues modulo the protected powers. The generator argument in I4 permits the least unused level plus a subset of the first $D'-1$ later unused levels to hit this target. When $D'=1$ use singletons. The construction may also start with arbitrary finitely many deletions, since each stage uses finitely many later points from an infinite ray. With no prior deletions, the group anchored at level $i$ closes by level $(i+1)D'-1$, using the same counting as in I4. For each $p\mid bh$, the displayed valuation of an individual term strictly decreases with its level, so the last term in a group supplies a unique minimum. This proves (10) and permits simultaneous variable depths at any number of protected primes. A unit target at a fixed protected power $p^{e_p}$ gives exact retention of depth $e_p$. Absolute summability follows from bounded periodic weights and gives equality of the regrouped and chronological sums. With nonnegative weights the groups have nonnegative terms. With signed weights the groups retain the original signs and coefficients, with each index used once.

**Weighted logarithms and polylogarithms (Paper proof).** Take $b=2$, $S=\{2,3,7\}$, $h=441$ and $w(n)=(2+\chi_4(n))/5$. This is a positive partition of the original weighted terms for every $s\ge1$, with termwise denominators involving the competing prime $5$ and groups cancelling $5$ and every other unwanted prime. At the largest original index $n$ of a group the retained depths at $3,7$ are $\max(0,sv_3(n)-v_3(2+\chi_4(n)))$ and $sv_7(n)$, respectively. They grow jointly without bound on every ray. At $s=1$ the sum is $(2\log 2+\arctan(1/2))/5$, by summing the ordinary logarithm series and integrating the geometric series for $1/(1+x^2)$ for the character part. The same theorem with $w(n)=\chi_4(n)/5$ gives a signed original-index partition of the pure character series, with no signed multiplicities introduced.

**Multiple protected primes in the original BBP slots (Paper proof).** Let $A$ be any nonempty finite set of odd primes and $H=(\prod_{p\in A}p)^2$. Take the four signed original slots $16^{-k}\gamma/(8k+r)$, $k\ge0$, with $(\gamma,r)=(4,1),(-2,4),(-1,5),(-1,6)$. In each slot the power of 2 in $8k+r$ is fixed. The remaining odd part runs over a fixed residue class modulo a divisor of $8$. Since $H\equiv1\bmod8$, split the odd parts in each slot into entire rays $dH^j$ with $H\nmid d$. The denominator outside $\{2\}\cup A$ stays fixed on each ray. The original slot numerator is a signed power of two and is a unit there. The generator argument cancels this denominator using distinct original slots. Within a ray the valuation at every $p\in A$ decreases strictly with level, so every group retains the largest depth at all those primes. The sign stays fixed in each group, and every slot occurs exactly once. The BBP alphabet here consists of individual slots. Grouping full four-slot rows is a different finite eligibility problem.

**Scope and remaining gaps.** The protected denominators identify exact available rational orbit axes. They give no estimate here for window occupation, phase interactions or the contribution of the rest of the original series, so classical digit distribution remains **Open**. For H, removing the packet resets would require control of the accumulated rational past. For I1, the fixed-ray laws leave open the cutoff-weighted sign and zero laws over growing odd parts. For I2, exact CRT locality and the height obstruction leave open a joint real phase law and the optimal global height for a given excess support. For I5–I6 the polynomial deadline, original harmonic differences and whole BBP rows are unresolved here.

## Reproduction and evidence

Run `python -B scripts/phase39_partitions_states_sol.py`. Its AST audit rejects floating-point and complex constants and conversions, imports outside the exact standard-library list, and the true division operator. All arithmetic uses integers and `Fraction`. The finite checks cover rational packet resets and past phases, sample projected subsequence sums, ray monodromies and exact release numerators, CRT profiles and sparse transitions, observation bounds, and protected-prime constructions. The large-$d$ deadline estimate uses the written argument and its cited additive-combinatorial theorem. The script replays its components on finite parameters. No new claim is kernel-verified or Lean-supported in this note. Cross-model review is not independent human peer review.
