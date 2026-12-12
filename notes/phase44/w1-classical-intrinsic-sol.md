# Phase 44 Track D · Classical intrinsic approximation

**Paper proof.** Put $k=\lfloor\log_2 j\rfloor$ and $m=j-k$ for a binary shift $j\ge2$. There is an exact recursion with an odd denominator for $\{2^j\sum_{r=1}^m 1/(r2^r)\}$. Adding an explicit rational tail enclosure of width $O_h(j^{-h})$ gives an interval test that certifies all but $O(N/\log N)$ of the actual transitions below $N$, for every fixed expansion order $h\ge1$. The certified shifts are infinite. They have bounded multiplicative gaps using the finite irrationality exponent of $\ln 2$ as **External input**. Strict upper discrepancy of $\ln 2$ is equivalent to positive lower density in a single moving-interval test on this recursion.

Campaign IV, `W1-D-ClassicalIntrinsic-Sol`, based at `d4879e9`. Cross-provider AI review is not independent human peer review. **Paper proof** marks infinite deductions, **External input** identifies inherited results and published ingredients, **Finite certificate** refers to the bounded replay, and **Open** marks unproved claims. **Conditional** is used for transfer under the stated arithmetic hypothesis. No new result is **Kernel-verified** or **Lean-supported paper proof**. The permanent benchmark classifications stay open in the scopes considered here.

## D1 · Protected primes and complementary Legendre states (Q23)

**Paper proof.** Let $S=A/(2^a q)$ be reduced, with $q>1$ odd. The post-clearing phase at shift $j\ge a$ has numerator $2^{j-a}A\bmod q$. Two such phases sum to an integer exactly when $2^{|j-i|}\equiv-1\pmod q$. If a prime $p\equiv7\pmod8$ divides $q$, this is impossible, since $2$ is a square modulo $p$ and $(p-1)/2$ is odd. The rational phases then have reflected circle distance at least $1/q$. Put $\epsilon=|x-S|$. On shifts $a\le j\le v$ with $4q\epsilon 2^v\le1$, the true phases have reflected distance at least $1/(2q)$, by the triangle inequality. If $2^L\ge2q$, two length-$L$ binary words that are bitwise complements have phases with sum strictly between $1-2^{-L}$ and $1+2^{-L}$. Thus the true words on these shifts contain no complementary pair, including pairs at distinct shifts. If also $2^{v-a}\le q$, the words are distinct by the same argument applied to differences, using $q\nmid 2^{j-i}-1$ for $0<j-i\le v-a$.

For a balanced-digit mechanism using exact reflection, the obstruction applies on the whole rational orbit. Without a protected prime, the shortest positive complement lag must still be at least $\log_2(q-1)$. If it exists, it is half the order, since the cyclic subgroup of $\langle 2\rangle$ has a unique element of order two. In any interval of $W<2d$ shifts, where $d$ is that lag, there are exactly $\max(0,W-d)$ pairs at lag $d$ and none at any other complement lag. Also, writing $y_j=\{2^j S\}$ and $d_{j+1}=\lfloor2y_j\rfloor$, one has

$$
\sum_{j=u}^{v-1}d_{j+1}=\sum_{j=u}^{v-1}y_j+y_u-y_v .
$$

This follows by summing $d_{j+1}=2y_j-y_{j+1}$. At odd denominator, reflection exchanges the two digits exactly. These statements locate the missing estimate in the unpaired states. The window-to-denominator ratio and absence of reflection alone give no uniform balance. For odd $r>1$, $1/(2^r-1)$ has period $0^{r-1}1$, odd order $r$, and only $O_C(1)$ ones on the first $Cr$ shifts for fixed $C$. Put $m=\lceil Cr\rceil$. Each rational phase $2^t/(2^r-1)$ is at distance at least $2^{-m}/(2^r-1)$ from every multiple of $2^{-m}$, since $2^{t+m}\not\equiv 0\pmod{2^r-1}$ for $t\ge0$. At $t=0$ this shows that an irrational positive perturbation smaller than $2^{-m}/(4(2^r-1))$ preserves the first $m$ digits. Its precision can exceed any prescribed fixed multiple of $\log_2(2^r-1)$.

### Prime-index Legendre residues

Use $R_n(s)=P_n(2s-1)$ and the representation $R_n(s)=\sum_i\binom ni^2s^i(s-1)^{n-i}$. This representation follows by applying Leibniz's rule to the $n$th derivative of $s^n(s-1)^n/n!$. For an odd prime $p$, reducing the coefficients of $(1+X)^{p+r}$ via $(1+X)^p\equiv1+X^p$ gives, for $0\le r<p$,

$$
R_{p+r}(s)\equiv(2s^p-1)R_r(s)\pmod p.
$$

For the linear logarithm approximant with coprime integers $w>u\ge1$, put $d=w-u$, $z=-u/d$, and divide $d^nR_n(s)=A_n+(s-z)B_n(s)$. The approximant is $S_n=-\int_0^1B_n(s)\,ds/A_n$. For $p\nmid d(u+w)$ and $n=p$, the remainder is $A_p\equiv-(u+w)\pmod p$. The integral has just one term with a denominator divisible by $p$, from $s^{p-1}$, whose coefficient is $d^p\binom{2p}{p}\equiv2d\pmod p$. Therefore

$$
v_p(\operatorname{den} S_p)=1,\qquad pS_p\equiv\frac{2d}{u+w}\pmod p.
$$

All modular rational expressions here have denominator prime to $p$ after the indicated scaling. More generally, for $n=p+r<2p$ and $R_r(z)\ne0\pmod p$, the pole survives with the same residue. Indeed, divide the factor $2s^p-1$ at $z$. Its quotient is $2\sum_{i=0}^{p-1}s^i z^{p-1-i}$. In its product with $R_r(s)$ the coefficient at $s^{p-1}$ is $2R_r(z)$, whereas the other divided term has degree at most $r-1$. Remainder and integral then share the nonzero factor $d^nR_r(z)$.

There is also an absolute two-column recurrence. Normalize $a_n=(-d)^nR_n(z)$ and $b_n=a_nS_n$. The Legendre recurrence gives, for either column,

$$
(n+1)U_{n+1}=(2n+1)(u+w)U_n-nd^2U_{n-1}.
$$

For the second column, the scaled error $a_n(\ln(w/u)-S_n)$ is $(-d)^n\int_0^1 R_n(s)/(s-z)\,ds$. Its recurrence follows by writing $(2s-1)/(s-z)=(2z-1)+2/(s-z)$ and using $\int_0^1 R_n(s)\,ds=0$ for $n\ge1$ by Rodrigues' formula. The initials are $(a_0,a_1)=(1,u+w)$ and $(b_0,b_1)=(0,2d)$. Taking the determinant gives $b_na_{n-1}-b_{n-1}a_n=2d^{2n-1}/n$. For any odd prime $p>n$ with $p\nmid d$, both $b$ values are integral locally at $p$ by the synthetic-division lcm bound. The determinant is a unit there. Thus if $p\mid a_n$ then $b_n$ is a unit and the full $p$-power of $a_n$ is protected in the reduced denominator. This supplies a second modular route to the complement criterion when such a prime has odd order.

For BC-24 write $R_{2n}(s)=A_n+(s^2-s+1)B_n(s)$, using symmetry at $s\mapsto1-s$ to make the remainder constant, and $S_n=-\int_0^1 B_n(s)\,ds/(2A_n)$. Take $2n=p+1$, $p>3$. In the quotient ring by $s^2-s+1$ one has $s^6=1$ and $s^{-1}=1-s$. Thus $(2s^p-1)(2s-1)$ is $-3$ for $p\equiv1\pmod6$ and $3$ for $p\equiv5\pmod6$. This is $A_n\bmod p$. The leading coefficient of the degree-$(p-1)$ quotient is $4\bmod p$ by the polynomial congruence with $r=1$. Consequently $pS_n\equiv-2/A_n\pmod p$ and the reduced denominator has valuation exactly one.

For infinitude of the protected primes, choose any large odd $x$ divisible by a specified finite set of primes $7\bmod8$. The odd prime factors of $x^2-2$ are $1$ or $7\bmod8$ by the quadratic reciprocity supplement for $2$. Their product with multiplicity is $7\bmod8$, so at least one is $7\bmod8$ and it cannot divide $x$. This gives an elementary way to generate a new protected prime from any finite list.

**External input.** The GF-284 window inequalities and $a_n=O(\log n)$ use the Legendre integral estimates and the prime number theorem, as in the [Phase 43 proof](../phase43/w1-intrinsic-transfer-sol.md#4-local-digit-theorem-from-a-graded-rational-approximation) and the [BC-24 construction](../phase42/w1-intrinsic-transfer-gemini.md#5-track-b5--unconditional-intrinsic-base-b-digit-laws-for-benchmark-bc-24). For $\ln 2$ the precision slope is $2\log_2 H$ and the upper denominator slope is $\log_2 H+\log_2 e$, where $H=3+2\sqrt2$. For BC-24 the corresponding slopes at index $2n$ are $4\log_2 R$ and $2\log_2 R+2\log_2 e$ per unit $n$, where $R=2+\sqrt3$.

**Paper proof.** Since $a_n=O(\log n)$, dividing each precision slope by its upper denominator slope and subtracting one gives lower bounds for the liminf of $(P_n-a_n-\log_2 q_n)/\log_2 q_n$. These bounds are $2\ln H/(\ln H+1)-1>0.27$ and $2\ln R/(\ln R+1)-1>0.136$, respectively. Taking $v-a_n=\lfloor\min(\log_2 q_n,P_n-a_n-\log_2 q_n-2)\rfloor$ with $P_n=-\log_2\epsilon_n$ therefore gives moving blocks along the protected subsequences with at least $0.27\log_2 q_n-O(1)$ distinct words for $\ln 2$ and $0.136\log_2 q_n-O(1)$ for BC-24, with no complementary pair. The conclusions concern words of length $\lceil\log_2(2q_n)\rceil$, while even one-digit balance still requires a separate estimate.

## D2 · An infinite Taylor schedule and transition test (Q24)

**Paper proof.** Write $T_m=\sum_{r\le m}1/(r2^r)$, $k=\lfloor\log_2 j\rfloor$, $m=j-k$, $d_r=r/2^{v_2(r)}$, and $L_m=\operatorname{lcm}_{r\le m}d_r$. For $j\ge2$ and $r\le m$, $r+v_2(r)\le m+k=j$. Define

$$
C_j=\sum_{r\le m}2^{j-r-v_2(r)}\frac{L_m}{d_r}\pmod{L_m},\qquad 0\le C_j<L_m.
$$

Then $\{2^j T_m\}=C_j/L_m$. At consecutive shifts let $m'=j+1-\lfloor\log_2(j+1)\rfloor$. If $m'=m$, double $C_j$ modulo $L_m$. Otherwise $m'=m+1$, and

$$
C_{j+1}\equiv
2\frac{L_{m'}}{L_m}C_j
+2^{j+1-m'-v_2(m')}\frac{L_{m'}}{d_{m'}}
\pmod{L_{m'}}.
$$

The initial state is $C_2=0$, $L_1=1$. The update follows by scaling old terms and adding the entering term. In particular there is no exceptional dyadic seam in this schedule, including at the dyadic shell boundaries.

For fixed $h\ge1$, let $M_s=\sum_{t\ge0}t^s/2^{t+1}$, with $t^0=1$. These integers are $M_s=\sum_{i=0}^s {s\brace i}i!$, using the Stirling numbers of the second kind and $\sum_{t\ge0}\binom ti/2^{t+1}=1$ from the geometric series. Let

$$
E_h(j)=2^k\sum_{s=0}^{h-1}\frac{(-1)^s M_s}{(m+1)^{s+1}},
\qquad
W_h(j)=\frac{2^kM_h}{(m+1)^{h+1}}.
$$

The exact scaled error is $2^k\sum_{t\ge0}2^{-t-1}/(m+1+t)$. The finite geometric identity for $(m+1+t)^{-1}$ puts it in the closed interval with endpoints $E_h(j)$ and $E_h(j)+(-1)^hW_h(j)$. The width is $O_h(j^{-h})$ since $2^k\le j$ and $m+1\ge j/2$. Adding $C_j/L_m$ and reducing on the circle gives an enclosure for $\{2^j\ln2\}$. Certify a transition when the entire arc lies in $[1/4,3/4)$. This test is one recursively generated representation with a fixed-order tail rule, independent of the seven-menu calibration.

If an actual transition is missed, its phase has distance at most $W_h(j)$ from $B=\{1/4,3/4\}$. For $\sqrt N\le j<N$ this is $O_h(N^{-h/2})$. The images of $B$ under doubling are $\{1/2\}$ after one step and $\{0\}$ thereafter. Each is at circle distance $1/4$ from $B$. For $1\le t\le\lfloor(\log_2N)/4\rfloor$, an $O_h(N^{-h/2})$ neighborhood of $B$ maps within distance $O_h(2^tN^{-h/2})$ of those images. For large $N$ this is disjoint from the original neighborhood. Hence misses in this part of the prefix are separated by more than $\lfloor(\log_2 N)/4\rfloor$ shifts. The $O(\sqrt N)$ initial shifts give the total bound $O_h(N/\log N)$.

In fact every sufficiently late transition supplies a certificate at its own shift or the next one. If its phase belongs to $[5/16,11/16]$, it passes once $W_h<1/16$. Otherwise its next phase belongs to $[3/8,5/8]$, which also passes. Each certificate receives at most two such charges. Since $\ln2$ is irrational, its binary expansion cannot have only finitely many transitions. The certificates therefore have count at least half the actual transition count up to an endpoint shift and an additive constant. The same charging rule proves bounded multiplicative gaps using any finite irrationality exponent $\mu$ of $\ln2$. In detail, fix $\nu>\mu$. A constant binary run of length $l$ starting at shift $u$ gives a rational of denominator dividing $2^u$ and error at most $2^{-u-l}$ by extending the run forever, so $l\le(\nu-1)u+O(1)$ from $|x-r/q|\gg q^{-\nu}$. The same bound for the clipped last run holds in any interval. Iterating the run endpoint inequality shows that there are $\Omega(\log n)$ transitions in each of the GF-284 windows $[a_n,v]$ from D1, since $a_n=O(\log n)$ and $v=\Theta(n)$ (or without protection on any comparable guarded window). For the lower bound on $v$, use rational spacing of successive sections, $Q_nQ_{n+1}(\epsilon_n+\epsilon_{n+1})\ge1$, the precision slope, and the upper denominator slope strictly smaller than the precision slope. The same argument applies to BC-24.

**External input.** Theorem 1.1 of Marcovecchio gives $\mu(\ln 2)<3.57455391$. For BC-24 the finite irrationality exponent comes from the Legendre estimates linked in D1. [Marcovecchio, *The Rhin–Viola method for log 2*](https://doi.org/10.4064/aa139-2-5)

**Open.** This extends the transition result with a new schedule. Positive lower density of either the new certificates or the original seven-menu certificates remains open. The accuracy result compares certificates with true transitions and cannot lower-bound the frequency of those transitions.

## D3 · Absolute constraints on the pre-clearing residue (Q25)

**Paper proof.** For a GF-283 log approximant $S=Z/(2^ML)$ with $L$ odd, let $U=ZL^{-1}\bmod 2^M$ and $V=Z(2^M)^{-1}\bmod L$. For $j<M$, put $B=2^{M-j}$. The CRT phase is $(U\bmod B)/B+2^jV/L$ on the circle. Suppose $|\ln2-S|\le\epsilon$. Then the absolute residue $U\bmod B$ belongs to the integer points of the following arc scaled by $B$: take the D2 interval based at $C_j/L_m$, translate by $-2^jV/L$, and enlarge each end by $2^j\epsilon$. There are at most $B(W_h(j)+2^{j+1}\epsilon)+2$ candidate integer residues, including the possible split at zero. This follows directly from the signed real enclosure and the CRT identity, and it determines the corresponding cyclic block of high states without a carry assumption. For the 24-node schedule, the GF-283 tail estimate $\epsilon_n=O(2^{-14n}/n)$ gives an $O_h(j^{-h})$ relative arc width whenever $j=\lfloor\lambda n\rfloor$ for fixed $0<\lambda<14$ and sufficiently large $n$. This constrains approximately $h\log_2 j-O_h(1)$ bits' worth of the possible residue range (up to the integer lattice error). It is an absolute constraint on early real floors, using an independently computed odd-denominator anchor.

The source of the absolute information is $C_j/L_m$ and its signed tail, which are tied to the coefficients of the actual Taylor expansion. Under the BA-127 and BA-136 translations the admissible early residues and their real floors move, and the independent Taylor enclosure would have to move as well. Difference data, unit tests and low reverse bits themselves supply no such constraint. The new recurrence is an alternative reduction to a specific odd-modulus orbit state. Its distribution and that of the corresponding pre-clearing high bits remain **Open**.

## D4 · Quadratic forms, log combinations and protected moduli (Q26)

**Paper proof.** The even Legendre construction for $X(c,m)=m\int_0^1dt/(c-t^2)$ divides $4^nP_{2n}(t)=A_n+(t^2-c)B_n(t^2)$; it gives $S_n=m\int_0^1 B_n(t^2)\,dt/A_n$. At $2n=p+1$ for an odd prime $p\nmid cm$, the shifted congruence in D1 gives $P_{p+1}(t)\equiv t^{p+1}$ after substituting $s=(t+1)/2$. Therefore $A_n\equiv4 c^{(p+1)/2}\pmod p$. The highest monomial in the quotient is $t^{p-1}$ with coefficient $4\bmod p$, and only this integral contributes a pole. Thus

$$
pS_n\equiv m c^{-(p+1)/2}\pmod p,\qquad v_p(\operatorname{den} S_n)=1.
$$

The pairs $(2,1),(3,2),(-4,-2)$ give BC-25, BC-26 and $\arctan(1/2)$. The additional pair $(-9,-3)$ gives $\arctan(1/3)$. Their last two values sum to $\pi/4$ by tangent addition. For $p\equiv7\pmod8$, their sum scaled by $4p$ has residue $-10/3$ because $-4,-9$ are nonsquares modulo $p$. Hence no prime of that class can cancel in the same-index $\pi$ combination. The linear forms for $\ln3=\ln2+\ln(3/2)$ and $\ln10=3\ln2+\ln(5/4)$ have combined residues $16/15$ and $20/9$ at the same prime index. These too are nonzero for $p\equiv7\pmod8$. For BC-26 in radix three, choosing $n=3^i$ also gives a separate low-clearing schedule. At $c=3$ the remainder mod $3$ equals the constant coefficient $(-1)^n\binom{2n}{n}$, which is a unit by the coefficient of $X^{3^i}$ in $(1+X^{3^i})^2$. Only the odd-index lcm contributes a factor of $3$ to clearing on this schedule, so $a_n\le\lfloor\log_3(2n-1)\rfloor$.

**External input.** The quadratic and linear error slopes and shared-lcm bounds are from the [Phase 43 constructions](../phase43/w1-intrinsic-transfer-sol.md#5-other-classical-approximants). They give positive linear post-clearing windows for these pairs and combinations in binary, and the full precision slope in ternary on the BC-26 schedule. They do not give $Q_n\epsilon_n\to0$ for all these families. An individual Gaussian logarithm leg does attain this grade for $\arctan(1/3)$. For $R=3+\sqrt{10}>6$, the precision slope is $4\ln R$ and the cost bound is $\ln(4R^2)+2$, strictly smaller because $R^2>4e^2$ using $e<3$. For even $c$ the binary denominator is odd by the Phase 43 parity formula. For $c=-9$ the binary depth can instead be bounded by $\log_2|A_n|$, since the integration lcm is odd. In particular $P_n-\log_2 Q_n$ grows linearly, which gives a linear guarded window after clearing. On the protected prime subsequence this gives the D1 word exclusion. Distinct successive approximants follow from the elementary Rodrigues integral for $P_{2n}$ evaluated at its imaginary pole, or the following magnitude argument for all sufficiently large $n$: the two Laplace integrals in Phase 43 have adjacent absolute ratios tending to $R^2$ and $R^{-2}$ respectively (weight concentrates at the unique maximum of the absolute base), so the positive error magnitudes are eventually strictly decreasing. Rational spacing then gives $\log_2Q_n\gg n$ and linearly many distinct words. The separate leg does not control the combined $\arctan(1/2)$ or $\pi$ orbit. Distributional claims from higher BBP or polylogarithm representations remain **Open**.

## D5 · First-order growing heads (Q27)

**External input.** The construction uses the active-prefix, differencing and sieved packing results of GF-285 B1, Erdős–Turán, the prime number theorem and the Selberg sieve. The retention density also uses Dickman–de Bruijn. [GF-285 B1](../phase43/w1-rays-remainders-gemini.md#1-track-b1--bypassing-the-ba-128-global-modulus-completion-wall)

**Paper proof.** A hybrid growing head can contain every native seed through the larger GF-285 cutoff and also a positive fraction of the seeds out to $(\log N)^A$ for any fixed $A>1$. The conclusion is uniform for arbitrary subsets of the added seeds, with discrepancy $O((\log N)^{-\delta})$, $0<\delta<1/4$.

Use $(b,p,c)=(2,3,1)$ with $p\nmid m$ or $(3,5,2)$ with $m$ odd and $p\nmid m$, as in GF-285. The series for a seed set $M$ is $F_M=\sum_{m\in M,i\ge0}c/(mp^ib^{mp^i})$. Put $S_0=\lfloor c_0(\log N)(\log\log N)^2/\log\log\log N\rfloor$, $S_1=\lfloor(\log N)^A\rfloor$ and $y=\lfloor c_1\log N\rfloor$. Take $M$ to consist of the full native head through any cutoff $1\le S\le S_0$ plus an arbitrary subset of the $y$-smooth native seeds through $S_1$. The constants $c_0,c_1>0$ can be chosen independently sufficiently small, with $c_1<1/(8A)$. Taking all eligible added seeds gives at least $\rho(A)+o(1)$ times the number of native seeds through $S_1$, by Dickman–de Bruijn and the same fixed-modulus inclusion-exclusion as GF-285 B1.3. In particular the claimed fractional retention applies beyond $S_0$, since $S_0=o(S_1)$.

Here are the modulus, cell and loss details. Let $C_0$ be the off-$bp$ part of $\operatorname{lcm}(1,\ldots,S)$ and $C_1=\prod_{q\le y,\ q\nmid bp} q^{\lfloor\log_q S_1\rfloor}$ over primes $q$. The off-$bp$ denominator of every completed prefix divides $C_0C_1$. The auxiliary period $\operatorname{ord}_{C_1}(b)$ is at most $C_1\le\exp(\pi(y)\log S_1)=N^{c_1 A+o(1)}$, by PNT. On each $p$-shell there is at most one event $mp^i$ for each of the $O(S_1)$ seeds, so there are $O(S_1\log N)$ cells through $N$. Set $\varepsilon_0=(\log N)^{-2\delta}$ and discard shifts below $\varepsilon_0N$. Discard cells shorter than $\varepsilon_0N$ divided by the total cell count, then strip $\lfloor\log_b S_1\rfloor$ shifts on the left and $\lceil2\log_b N\rceil$ on the right of each remaining cell. The total loss is $O(\varepsilon_0N)+O(S_1(\log N)^2)$ and the retained lengths are $X\ge N^{1-o(1)}$. The left guard clears radix powers. The right guard bounds the scaled real tail by $4N^{-2}$ using the distinct exponent indices. The GF-285 active-prefix lemma applies since $1\in M$. For each harmonic $1\le h\le(\log N)^\delta$ the protected $p$-depth in a retained cell is $(1-o(1))\log_p N$.

Use the GF-285 cluster packing for $C_0$ with $Z=(\log N)/8$ and stride capacity $N^{1/2}$ for its factors. It requires at most $2+O(S\log(2+S/\log N)/((\log N)(\log\log N)))$ factors by its displayed PNT and Selberg estimates. Add $C_1$ as one more factor, even if it shares primes with $C_0$. The GF-285 differencing lemma permits repeated prime factors when the product covers the denominator. All stride $p$-valuations are $O(\log S_1)$ because an order modulo $q^a$, $q\ne p$, divides $q^{a-1}(q-1)$ with $q\le S_1$. For $c_0$ sufficiently small the number of steps is at most $m_* = \lfloor\log_2(\log N/(4\log(4/\varepsilon_0)))\rfloor$. At this budget the bottom error parameter $4(\varepsilon_0/4)^{2^{m_*}}$ is at least $N^{-1/4}$, the non-collapse loss in protected depth is at most $\frac12\log_p N+o(\log N)$, and the Gauss closure is $N^{-1/2+o(1)}$. The stride budget $\varepsilon_m^{3/2}X/4\ge N^{5/8-o(1)}$ exceeds the $N^{1/2}$ stride cap, including the auxiliary stride bounded by $C_1$. The protected depth $(1-o(1))\log_p N$ minus the non-collapse loss leaves at least two levels. The normalized Gauss bound $N^{-1/2+o(1)}$ is below the bottom error parameter $\varepsilon_m\ge N^{-1/4}$. Erdős–Turán with harmonic cutoff $\lfloor(\log N)^\delta\rfloor$, after the arc perturbation and guard losses, yields the stated discrepancy.

**Paper proof.** A binary half-interval estimate uniform in its translated endpoint already entails all fixed harmonics for the empirical measures of these heads, even for varying $S$ with $N$. In fact if each translated half has mass $1/2+o(1)$, integration against $e(-rt)$ over the endpoint $t$ gives every odd Fourier coefficient $o(1)$. This uses the half-interval indicator coefficient $(1-(-1)^r)/(2\pi i r)$ and dominated convergence, so pointwise convergence in every endpoint suffices. Exactly $\widehat\mu_N(2r)-\widehat\mu_N(r)=O(1/N)$ by shifting the sample along doubling, so every nonzero even coefficient tends to zero as well. The same translation test for fractional-part mean has nonzero sawtooth coefficient at every nonzero harmonic. A single fixed binary digit mean, by contrast, can equal $1/2$ on the two-cycle $1/3,2/3$.

**Open.** The hybrid theorem extends the seed range, while a larger complete consecutive head and an improvement for a single fixed interval on such a head remain unresolved. The cost of complete elimination does not depend on the final observable. BA-137 applies wherever the same differencing scheme requires every off-$p$ factor to be cleared. If partial elimination leaves a nuisance phase and the estimate for one half-interval is obtained by taking a supremum over all its translated endpoints, the preceding Fourier argument limits the advantage of that particular uniform first-order formulation.

## D6 · Other targets and weakest sufficient theorem (Q28)

### Exponential Padé and Apéry

**Paper proof.** Define $D_n(t)=\sum_{k=0}^n (2n-k)!(-t)^k/((n-k)!k!)$ and $E_n(t)=D_n(-t)$. Each coefficient is integral, being $(n!)\binom{2n-k}{n}/k!$ in absolute value. Both obey $U_n=(4n-2)U_{n-1}+t^2U_{n-2}$ for $n\ge2$. Comparing coefficients reduces to

$$
(2n-k)(2n-k-1)=(4n-2)(n-k)+k(k-1),
$$

including the top coefficient from the $t^2$ term. The initials are $D_0=E_0=1$, $D_1=2-t$, $E_1=2+t$. Taking determinants gives $E_nD_{n-1}-E_{n-1}D_n=2(-1)^{n-1}t^{2n-1}$. At $t=1$ both columns are odd by recurrence and therefore relatively prime at each $n$. Thus $E_n/D_n$ and $D_n/E_n$ are reduced with odd denominator. The [Padé integral identity](../phase43/w1-intrinsic-transfer-sol.md#52-apéry-sequences-exponential-padé-and-cahen) gives

$$
D_n(t)e^t-E_n(t)=\frac{(-1)^n t^{2n+1}}{n!}
\int_0^1 e^{(1-u)t}u^n(1-u)^n\,du .
$$

It follows by integrating $u^n(1-u)^n$ by parts $2n+1$ times against the exponential, using the derivatives at zero of orders $n+j$ equal to $(-1)^j\binom nj(n+j)!$ and the reflection relation at one. For $t=\pm1$, the integral is comparable to $(n!)^2/(2n+1)!$ by bounding the exponential. The normalized polynomials $D_n(t)/D_n(0)$ converge to $e^{-t/2}$ by coefficientwise convergence and the bound $1/k!$ on absolute coefficients for $|t|=1$. Hence $P_n=2n\log_2 n+O(n)$ and $\log_2 Q_n=n\log_2 n+O(n)$ with no binary clearing. With the GF-284 convention $W_{\rm post}=P_n-a_n$, both $e$ and $1/e$ have $W_{\rm post}/\log_2 q_n\to2$ for these exact reduced sections. The state $(n\bmod p,U_{n-1}\bmod p,U_n\bmod p)$ advances by an invertible map on a finite set for either column at $t=1$ (the coefficient of $U_{n-1}$ is one). The zeros $D_2(1)\equiv0\pmod7$ and $E_{32}(1)\equiv0\pmod{71}$, the latter checked by the finite recurrence, therefore recur on infinite arithmetic progressions and give the D1 exclusion there.

**External input.** For the Apéry approximants to $\pi^2$ and $\zeta(3)$, respectively, Phase 43 gives $A_n\in\mathbb Z$, $2L_n^rB_n\in\mathbb Z$, and determinant $B_n A_{n-1}-A_n B_{n-1}=c_r\sigma_r^{n-1}/n^r$, with $(r,c_r,\sigma_r)=(2,5,-1),(3,6,1)$. The recurrence and PNT bounds give $P_n=2n\log_2R_r+o(n)$ and $\log_2Q_n\le n(\ln R_r+r)/\ln2+o(n)$, where $R_2=(11+5\sqrt5)/2$ and $R_3=17+12\sqrt2$. [Phase 43 Apéry estimates](../phase43/w1-intrinsic-transfer-sol.md#52-apéry-sequences-exponential-padé-and-cahen)

**Paper proof.** At $n=p\ge7$ prime, multiply the determinant by $p^r$. The term involving $B_{p-1}$ vanishes modulo $p$, so $p^rB_p$ and $A_{p-1}$ are both units locally at $p$. The reduced denominator of $B_p/A_p$ has $p$-valuation at least $r$. This also holds for $6B_p/A_p$ at $r=2$. Both growth constants satisfy $\ln R_r>r$, so the precision slope exceeds the upper denominator slope. Along $p\equiv7\pmod8$, D1 gives the word exclusion on the resulting graded windows.

### Cahen, reciprocal Fibonacci, algebraic targets and Euler's constant

**Paper proof.** Let $d_0=1$, $d_{n+1}=d_n(d_n+1)$ for Cahen, $f_i=d_i+1$, and let $S_n=A_n/d_n$ be the alternating partial sum with $A_0=1$. The numerator advances by $A_n=f_{n-1}A_{n-1}+(-1)^n$. The $f_i$ are pairwise coprime because $d_n=\prod_{i<n}f_i$, and modulo $d_{n-1}$ one has $A_n\equiv f_{n-2}A_{n-2}$ by substituting the recurrence twice. Also $A_n$ is a unit modulo $f_{n-1}$. This proves $\gcd(A_n,d_n)=f_{n-2}\gcd(A_{n-2},d_{n-2})$ for $n\ge2$, and therefore $Q_n=f_{n-1}f_{n-3}\cdots$. For odd $n\ge3$ the factor $f_2=7$ protects against reflection. Each prime has bounded valuation in the $d_n$, and the alternating error is asymptotic to $1/d_{n+1}$. Since $\ln d_{n+1}/\ln d_n\to2$, the geometric sum of alternate log contributions gives $\ln Q_n/\ln d_n\to2/3$. The terms after any fixed number are uniformly geometrically bounded because $\ln d_{i+1}\ge2\ln d_i$. The D1 construction thus gives a moving block of $\log_2 q_n-O(1)$ distinct length-$\lceil\log_2(2q_n)\rceil$ words with no complementary pair on the odd schedule. The certificates grow on lacunary scales.

For $D=2,5$ use $(a_n+b_n\sqrt D)=(t+\sqrt D)^n$ with $t=1,2$, respectively. Since $t^2-D=-1$, $a_n^2-Db_n^2=(-1)^n$, giving coprimality and $|a_n/b_n-\sqrt D|=1/[b_n^2(a_n/b_n+\sqrt D)]$. Modulo two, the initial update fixes $a_n$ odd and alternates $b_n$ for $D=2$, and swaps the coordinates for $D=5$, so $b_n$ is odd for odd $n$ in both cases. This gives zero binary clearing and precision $2\log_2 b_n+O(1)$ with consecutive selected precisions of ratio tending to one. For $D=2$, $b_6=70$ and $7\mid b_{6r}$ for every $r$ by raising the sixth power modulo $7$. Also $b_{2r}=2a_rb_r$, with $a_r$ odd, so $v_2(b_n)=v_2(n)$ and the protected schedule still gives a linear-size guarded word block in $\log_2 b_n$. These are moving-word statements, independent of the stronger known global digit-complexity results for algebraic irrationals. [Bugeaud–Evertse](https://arxiv.org/abs/0709.1560)

For BC-42, the Arndt-corrected Gosper family has $P_n=n^2\log_2\varphi+O(n)$ and binary $a_n=O(n)$, with $\varphi=(1+\sqrt5)/2$, by the [Phase 43 derivation](../phase43/w1-intrinsic-transfer-sol.md#53-reciprocal-fibonacci-algebraic-irrationals-and-eulers-constant). The quadratic precision and low clearing suffice for the continuous test below without an irrationality-grade denominator inequality. The grade $Q_n|x-S_n|\to0$ and the orbit balance remain **Open**. [Arndt's original corrected series](https://arxiv.org/abs/1202.6525)

For Euler's constant one elementary rational enclosure uses $H_{2^k}-k\ln2$. Indeed $H_n-\ln n$ decreases to $\gamma$ and its decrease after $n$ is the sum of $\int_r^{r+1}(1/t-1/(r+1))\,dt$ for $r\ge n$, strictly between $0$ and $1/n$ by telescoping the upper comparison $1/r-1/(r+1)$. Replacing $\ln2$ by the Taylor enclosure gives a rational interval of width $2^{-k}+o(2^{-k})$ by taking $2k$ Taylor terms. This method only ensures $k+O(1)$ binary precision at index $2^k$. It supplies no post-clearing grade. Whether $\gamma$ is irrational, which would give the usual continued-fraction approximation windows, remains **Open**.

### A single explicit arithmetic theorem suffices for strict discrepancy

**Paper proof.** Let $D^+(x;2)=\limsup_N D_N(x;2)$ for discrepancy over half-open intervals, and let $t_N$ be the fraction of shifts below $N$ with phase in $[1/4,3/4)$. Then $D^+(x;2)<1$ if and only if $\liminf_N t_N>0$. A short arc of length less than $1/4$ omits at least one member of each transition pair $y,2y\bmod1$, since they have distance $\|y\|\ge1/4$. Each sampled phase belongs to at most two pairs, allowing for the last shift. Any complementary arc has the opposite discrepancy, so $D^+\le1-\min(1/4,\liminf_N t_N/2)$. Conversely if $t_N\to0$ on a subsequence, then for any fixed integer $g\ge2$ all but $gNt_N+g$ phases lie in the arc of radius $2^{-g}$ about zero. Indeed outside those exceptions the first $g$ binary digits are constant. Thus the discrepancy on the subsequence is at least $1-2^{1-g}-o(1)$ for every $g$, implying $D^+=1$. The same proof shows equivalence to $\liminf_N N^{-1}\sum_{j<N}\|2^j x\|>0$ since every transition contributes at least $1/4$ and a vanishing-transition subsequence has these means tending to zero.

This last condition transfers equivalently to any approximants $S_n$ with binary precisions $P_n\to\infty$ eventually increasing, $P_{n+1}/P_n=O(1)$ and $a_n=o(P_n)$. Choose $g_n\to\infty$ with $g_n=o(P_n)$, so $B_n=\lfloor P_n-g_n\rfloor\sim P_n$ and successive cutoffs have bounded ratios. The normalized sum of $\|2^j S_n\|$ from $a_n$ to $B_n-1$, divided by $B_n$, differs from the true prefix average by at most $a_n/B_n+2^{-g_n}$. The observable is 1-Lipschitz on the circle, and its nonnegative sums are monotone in the number of shifts. For each $N$ use the approximant just before the first $B_n>N$, whose $B_{n-1}$ is $\gg N$ for large $N$. Thus a positive lower bound on these rational window averages suffices, and is also necessary. This criterion applies to $\ln2$, BC-24, $e$, $1/e$, Cahen, the two odd Pell schedules, and the binary BC-42 family. It applies whenever the stated precision and clearing hypotheses hold, independently of the size of the odd denominator.

**Conditional.** For the most accessible candidate, binary $\ln2$, fix $h=1$ and the single explicit residue sequence $C_j$ in D2. Write $E=2^k/(m+1)$, $W=2^k/(m+1)^2$. The following arithmetic theorem would establish $D^+(\ln2;2)<1$: for some $\eta>0$, every sufficiently large prefix of length $N$ contains at least $\eta N$ indices $j\ge2$ such that for some integer $z$,

$$
z+\frac14+W\ \le\ \frac{C_j}{L_m}+E\ <\ z+\frac34.
$$

This is precisely the $h=1$ enclosure test, so D2 and the transition equivalence make positive lower density necessary as well as sufficient for strict discrepancy. A finite or merely infinite success set cannot replace the density assertion. The arithmetic condition concerns a single moving interval for exact odd-denominator states and requires neither arbitrary-harmonic cancellation nor a complete orbit. Its truth is **Open**.

## Q23–Q28 answers and verification

- **Q23.** Prime-index Legendre sections give actual moving words with pairwise distinctness and complement exclusion for both principal targets. The first-order mean identity identifies the missing balance estimate.
- **Q24.** The odd-denominator Taylor recursion yields a new infinite schedule, with bounded multiplicative gaps and quantitative approximation to the true transition count. Positive lower density remains open.
- **Q25.** Independent absolute Taylor enclosures constrain the GF-283 high residues before clearing. BA-127 and BA-136 still apply when this absolute anchor is omitted.
- **Q26.** Quadratic and combined logarithmic forms admit explicit protected residues. The Gaussian $\arctan(1/3)$ leg has an irrationality-grade window, and the BC-26 schedule in radix three has logarithmic clearing.
- **Q27.** Hybrid full and smooth heads attain discrepancy tending to zero beyond the older cutoff in seed range. The full consecutive-head cutoff and a larger range for a single fixed interval remain open.
- **Q28.** The single exact moving-interval count above is equivalent to strict binary upper discrepancy for $\ln2$. The continuous window test also gives a density-scale criterion for BC-24, exponential Padé, Cahen, reciprocal Fibonacci and the stated Pell sections.

**Finite certificate.** The [exact verifier](../../scripts/phase44_classical_intrinsic_sol.py) checks finite instances of the polynomial congruences, protected residues, word transfer, recursive Taylor enclosure, pre-clearing arc (Taylor, CC-01 and the 24-node family), local-modulus hybrid construction, Padé and Apéry recurrences, Cahen and Pell schedules, and classical enclosures. At shifts 2–2049 the order-one rule certifies 1,044 of 1,049 transitions enclosed by a longer Taylor prefix. For primes through 71 the largest guarded word counts checked for $\ln2$, BC-24 and $\arctan(1/3)$ are 90, 58 and 70. These are finite measurements using only integers and rational arithmetic.
