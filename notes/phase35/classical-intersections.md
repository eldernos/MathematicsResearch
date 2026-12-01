# Arithmetic intersections for ln 2, e, π and ζ(3)

This note starts at `29eb2f6c21a249be0c35cd488836c3590c12cff6`. The results below concern the specified constants and their original arithmetic paths. The proofs have grade **Paper proof**, with external inputs identified where used. The replay has grade **Finite certificate**. Cross-model review is not independent human peer review.

## 1. A growing-denominator approximation bound for ln 2

Let $x=\ln 2$, and let $\|z\|$ denote distance to the nearest integer. For each of the following pairs $(\sigma,K)$, there is a cutoff $n_0$ such that for every $n\ge n_0$ and every integer $1\le D\le 2^{\sigma n}$,

~~~math
\|D2^n x\|>2^{-(K-1)n}.
~~~

The two certified pairs are $(10^{-8},3.376665)$ and $(1/100,3.423)$. Thus the first pair retains the Phase 34 bare exponent on a class of comparison denominators that grows exponentially. The denominator $D$ can depend on $n$.

For the proof, use the GF-72 prime-centered Rukhadze–Hata form with proportions $(3/4,3/4,1/2)$ and center $p$. Put $M_0=p-\lfloor3p/4\rfloor$ and $L_p=\operatorname{lcm}(1,\ldots,p)$. The primitive form has integer coefficient $A_p$, rational coefficient $B_p$ and signed remainder $E_p$, with

~~~math
A_p(2^{M_0}x)-B_p=E_p,\qquad
L_p B_p\in\mathbb Z,\qquad v_p(B_p)=-1.
~~~

Write $g_I,g_A,\Delta$ for the two saddle exponents and the Lucas content bound of GF-138. Uniformly as $p\to\infty$, after shifting the form from $M_0$ to $n\ge M_0$,

~~~math
\begin{aligned}
\log\big(L_p2^{n-M_0}|E_p|\big)&\le n\log 2-p\big(g_I+\Delta-1+\tfrac14\log 2\big)+o(p),\\
\log(L_p|A_p|)&\le p\big(1+g_A-\Delta-\tfrac14\log 2\big)+o(p).
\end{aligned}
~~~

For the two pairs in order, use prime windows $(\lambda_-n,\lambda_+n]$ with endpoints $(0.916371,0.91637101)$ and $(0.926,0.934)$. The rational enclosures in the replay certify

~~~math
\begin{aligned}
\lambda_+-\lambda_-&>\sigma\log 2,\\
\lambda_-\big(g_I+\Delta-1+\tfrac14\log 2\big)&>(1+\sigma)\log 2,\\
1+\lambda_+\left(\frac{1+g_A-\Delta}{\log 2}-\tfrac14\right)&<K.
\end{aligned}
~~~

The prime number theorem gives log product $(\lambda_+-\lambda_-+o(1))n$ for the primes in the window. Since $\log D\le\sigma n\log 2$, some such prime does not divide $D$. The analytic margins hold uniformly for that choice, and $M_0<n$. For any integer $a$, the expression $L_p(A_p a-D2^{n-M_0}B_p)$ is an integer with $p$-valuation zero. Its absolute value is at least one, whereas $DL_p2^{n-M_0}|E_p|<1/2$ for all sufficiently large $n$, uniformly in $D$. Subtracting the two expressions gives $|D2^nx-a|\ge1/(2L_p|A_p|)$. The strict third inequality absorbs the factor 2 and the asymptotic error. The prime number theorem is the same **External input** as in GF-138. [Primitive form and prime nonvanishing](../phase28/classical-expansion-exploitation.md#31-decoupled-prime-centered-rukhadzehata-theorem) · [Phase 34 outward enclosures](../phase34/log-two.md#approach-1-prime-centered-approximation-on-the-actual-phase)

**Digit consequence.** Suppose the $L$ binary digits immediately after shift $n\ge n_0$ have period $d$ where $1\le d\le \sigma n$ and $L\ge d$. Repeat the first $d$ bits forever to obtain a rational phase of denominator dividing $D=2^d-1$. Its error is at most $2^{-L}$, so

~~~math
L<(K-1)n+\log_2(2^d-1).
~~~

In particular, write $A_d(N)$ for the number of places $1\le j\le N-d$ where binary digits $j$ and $j+d$ differ. Set $s_d=\max(n_0,100d)$ and use $K=3.423$. Uniformly for $N-d\ge s_d$,

~~~math
A_d(N)\ge \frac{\log((N-d)/s_d)}{\log K}-O(1),
~~~

with an absolute $O(1)$. Indeed $t$ consecutive agreements after shift $n\ge s_d$ make a period-$d$ block of length $t+d$, hence $t<(K-1)n$ by the digit bound. The next mismatch occurs by $Kn+1$. Starting at $s_d$, iterate this bound on successive mismatch indices, including the next index past $N-d$. Each step multiplies the shifted index $n+1/(K-1)$ by at most $K$. This also gives a uniform logarithmic lower count for every $1\le d\le N^\delta$ with fixed $0<\delta<1$. At $d=1$ the first parameter pair retains the Phase 34 coefficient for ordinary transitions. On the actual offset-two Taylor trajectory the same approximation inequality is $\|D(\theta_n+R_n)\|>2^{-(K-1)n}$, using the exact phase identity even at held steps.

This argument excludes sufficiently long periodic agreement for many lags on one common actual orbit. The exponential distance bound still permits a sparse set of resets. In particular the series $\kappa/8$ from Phase 34 has sparse transitions and can match any finite prescribed prefix after a dyadic translation. Its long constant runs alone give no contradiction to the exponent here. The argument does not locate the prescribed Taylor numerator within the grid counted in Phase 34, and gives no positive lower density in the GF-81 run-coverage test, the GF-112 adjacent innovation test or the GF-120 low-prefix-bit test. The $0.8265$ mean target and strict upper discrepancy below one remain **Open**. No irrationality-exponent-two claim is used. [Actual Taylor forcing and mean](../phase34/log-two.md) · [Global run-coverage test](../phase29/classical-targeted-frontiers.md#33-the-global-product-criterion-on-a-fixed-orbit) · [Phase 34 assessment of the external preprint](../phase34/external-inputs.md)

**The refined Taylor–CC-01 pair.** Let $H(N)$ count integer-prefix disagreements through shift $N$ in GF-89's Taylor series with growing subdivisions, compared at the same shifts with the specified CC-01 two-stride series. Combining GF-89's calibration with the bare case of the approximation bound gives

~~~math
\liminf_{N\to\infty}\frac{H(N)}{(\log_2N)^2}\ge\frac1{2\log_2(3.376665)}>0.28480.
~~~

Every sufficiently late interval $[s,K' s)$ contains a transition for any fixed $K'>3.376665$, by the period-one cap, with the shift convention absorbed in the strict inequality at $K'$. The phase at the transition is at distance at least $1/4$ from the nearest integer. For the preceding $\lfloor\log_2(s/64)\rfloor$ shifts, doubling gives distance at least $16/s$, exceeding $6/n$ there. GF-89 shows that every phase in $[6/n,1-6/n)$ is a disagreement for this pair. Use $s=\lceil\lambda^j\rceil$ for any $\lambda>K'$. For large $j$ the preceding windows stay disjoint since the separation between consecutive shells grows linearly in $s$. Summing their lengths up to $N$ gives $1/(2\log_2\lambda)$ as a lower coefficient, and then let $\lambda$ and $K'$ decrease to $3.376665$. The certified coefficient in GF-89 was $1/(2\log_2 34)$. Its variant with a fixed four-way subdivision also improves to at least $\log_{3.376665}N-O(1)$ disagreements, since every late transition is detected there. These are results for the refined Taylor–CC-01 comparison. [GF-89 calibration and comparison clocks](../phase30/coupled-frontiers.md)

## 2. The full Taylor–atanh comparison restricts successive packets

Use the **original** Taylor–atanh clocks of GF-100 and GF-156. At a fixed $1<u<8/7$ their thresholds are $a=1/u>7/8$ and $H(z)=9^{z-1}$, with $z$ uniform modulo 1 and update $z\mapsto z+\rho\bmod 1$, where $\rho=1/\log_2 9$. The binary phase doubles and the digits shift. For each invariant joining of these dynamics, let $p$ be the probability of violating any of the local rules below and $h$ the entropy rate of the binary marginal in nats. Then

~~~math
h\le \rho\log 2-\frac{\log(17/16)}{\log 9}\log(4/3)+H_2(p)+5p\log 2,
~~~

where $H_2(p)=-p\log p-(1-p)\log(1-p)$ with its usual endpoint values. Each violation forces threshold disagreement away from the finitely many mark boundaries.

Begin with GF-156's three mark intervals $A=[0,1-2\rho)$, $B=[1-2\rho,1-\rho)$ and $C=[1-\rho,1)$. At an $A$ edge a mixed pair forces disagreement, and at a $B$ edge the pair 10 does. Cutting the digit sequence at $C$ edges gives packets of three or four digits, with surviving types $00,01,11$ naming the repeated initial bit and the final bit. Two more rules follow from the full thresholds.

- At a $B$ edge the triple 110 is forbidden, since its phase lies in $[3/4,7/8]$ and $H(z)\le1/2<a$. In particular a packet of type 11 cannot be followed by either other type.
- Define $J=[1-\rho,1+\log_9(17/32))\subset C$. At a $J$ edge, let $q\in\{3,4\}$ be the distance to the next $C$ edge. The first two digits 10 together with a 1 at offset $q$ from the first digit force a phase in $[17/32,3/4]$. Here $H(z)<17/32$ off the endpoints. Thus at a $J$ edge two consecutive packets cannot both have type 01. The selected packet-pair edges are disjoint. Indeed, consecutive $C$ marks differ on the circle by a step of $3\rho$ or $4\rho$, and both circle distances exceed $|J|=\log_9(17/16)$. The closed phase intervals also cover the binary endpoint codings of a symbolic limit.

To count surviving words, reveal the mark itinerary and the violation flags of the complete length-$L$ digit window. The mark itinerary, including the $J$ selection and distances up to four, has $O(L)$ possibilities from the translated cut points. The flags cost at most $LH_2(p)+O(1)$ in entropy. A packet is bad if a violation starts at one of its digits. Discard the two incomplete packets and the bounded number of positions near the right endpoint where a test lacks lookahead.

A good stretch of $m$ packets with $r$ selected edges permits at most $3\cdot2^m(3/4)^r$ words. Its final $t$ packets of type 11, for $0\le t\le m$, leave a binary choice of type on the first $m-t$ packets. At most $t$ selected edges disappear, since these edges are disjoint. Every remaining selected edge permits three binary pairs out of four. Summing the bounds $2^{m-t}(3/4)^{r-t}$ over the possible $t$ gives the claimed factor 3. With $M$ complete packets, $R$ selected edges between complete packets and $Q$ bad packets, at least $R-Q$ selected edges survive in the at most $Q+1$ good stretches. Each bad packet costs at most $4\log 2$. Thus the conditional word count has logarithm at most $M\log 2-R\log(4/3)+5Q\log 2+O(1)$. In expectation $M=\rho L+O(1)$, $R=|J|L+O(1)$ and $Q\le pL+O(1)$, giving the entropy bound.

For the actual clocks, take any empirical limit along dyadic blocks on a compact interval $I\subset(1,8/7)$ of positive length, normalized on that interval. GF-100 and GF-156 give the marked invariant update and uniform mark marginal in almost every slice. The strict cylinder tests above have a margin on compact subsets of the mark intervals and of $I$. Removing vanishing mark neighborhoods of their endpoints identifies their limiting average violation probability $\bar p$ as at most the corresponding limit of the actual prefix disagreement fraction. Concavity of $H_2$ allows the same bound on the average slice entropy at $\bar p$. In particular, on any zero-disagreement subsequence this entropy is at most $\rho\log 2-|J|\log(4/3)$, strictly below the GF-156 retained-rule ceiling $\rho\log 3$. The positive-entropy joining of GF-123 already obeys the full comparisons, so it also obeys these stronger rules. The new ceiling supplies a weaker sufficient entropy hypothesis for forcing disagreement. An actual entropy lower bound at that level remains **Open**. [GF-156 retained rules and actual marks](../phase34/information-transfer.md#crossing-at-entropy-above-the-clock-threshold) · [GF-123 full-agreement control](../phase33/marked-survivor.md)

## 3. The Euler denominators and factorial blocks of e

### A uniform bound on rational approximants in fixed radices

Let $b\ge2$ have all prime divisors in $\{2,3,5\}$. For all sufficiently large $n$, all integers $1\le m\le b^n$ and all integers $a$,

~~~math
\left|e-\frac{a}{m b^n}\right|>\frac1{3m^2 b^{2n}}.
~~~

For comparison, the all-denominator Euler bound used in GF-139 has an additional logarithm in the denominator. To remove it on this class, use Euler's expansion $[2;1,2,1,1,4,1,1,6,\ldots]$. If $P_j/Q_j$ is the $j$th convergent with $j=0$ at the integer part, the only indices followed by a partial quotient greater than 1 are $j=3k-2$. Define $D_k=Q_{3k-2}$ for $k\ge1$ and $D_0=1$. The three Euler steps give $Q_{3k-1}=2kD_k+Q_{3k-3}$, $Q_{3k}=Q_{3k-1}+D_k$ and $D_{k+1}=Q_{3k}+Q_{3k-1}$. Also $2Q_{3k-3}=D_k+D_{k-1}$ for $k\ge2$. Thus

~~~math
D_0=D_1=1,\qquad D_{k+1}=(4k+2)D_k+D_{k-1}\quad(k\ge1).
~~~

All $D_k$ are odd. Modulo 3 the list at $k=1,\ldots,6$ is $1,1,2,2,2,1$, and modulo 5 at $k=1,\ldots,10$ it is $1,2,1,1,4,4,3,4,4,1$. In each case the repeated state $(1,1)$ at the same coefficient phase proves periodicity. In particular $\gcd(D_k,30)=1$ for every $k$.

Reduce $a/(m b^n)$ to denominator $q$. If it is a convergent followed by a large quotient, then $q$ is prime to $b$ so divides $m$. The bound $c/(q^2\log(2q))$ from GF-139 then implies the claimed bound uniformly, because $\log(2m)\le\log 2+n\log b$ while $b^{2n}$ grows exponentially. For any other convergent the next quotient is 1, giving error strictly greater than $1/(3q^2)$ by the standard continued-fraction estimate. Legendre's criterion gives at least $1/(2q^2)$ for every nonconvergent. The Euler continued fraction is **External input**. [Cohn, *A short proof of the simple continued fraction expansion of e*](https://arxiv.org/abs/math/0601660) · [GF-139 Euler error bound](../phase34/factorial-coupling.md#counting-marked-stages)

In every such radix a period-$d$ digit block after position $n$ for $1\le d\le n$ has length

~~~math
L<n+2\log_b(b^d-1)+\log_b 3.
~~~

Use $m=b^d-1$ and the all-periodic continuation of the first $d$ digits, whose error from $e$ is at most $b^{-n-L}$. In particular a constant run ends by position $2n+O_b(1)$ and the nearest radix-$b$ phase satisfies $\|b^n e\|>1/(3b^n)$ for all sufficiently large $n$. This includes binary and decimal. When applied to the intervals of unmarked factorial stages in GF-139, it removes the continued-fraction logarithm in the true-run bound. The trimming cost of the original schedules is still $O_{b,r}(\log n)$.

### Consequences of a zero tail in all its power radices

**Conditional.** Suppose the original factorial source in radix $b$ is eventually zero. For each fixed $r\ge2$, every sufficiently late original radix-$b^r$ block then has exactly one nonzero digit. If $N$ counts places in radix $b^r$, then for each $h=0,\ldots,r-1$ the strictly internal directed word $(b^h,0)$ occurs through place $N$ asymptotically $N/(r\log_{b^r}N)$ times. For each $h=2,\ldots,r-1$ the word $(0,b^h)$ has the same asymptotic count. The other two backward words $(0,1)$ and $(0,b)$ occur only finitely often strictly internally. These counts are on the original coarse source.

Let $K_i$ be the radix-$b$ factorial endpoint, $J_i=rK_i^{(b^r)}$ the coarse endpoint in fine coordinates, and $s_i=(K_i+1)\bmod r$. The fine condition gives a single true digit 1 at each sufficiently late $K_i$ by GF-121. As in GF-139, that at $K_{i-1}$ is exactly the nonzero position in $(J_{i-1},J_i]$. Its distance from the left endpoint is $r-1+s_{i-1}$. The true phase at $J_i$ is at least $b^{J_i-K_i}>b^{J_i}T_i$, so the coarse $S_i$ reading gives this block exactly. For $s_{i-1}=0,1$ the nonzero digit lies in the first coarse group and equals $b,1$, respectively. For $s_{i-1}=2,\ldots,r-1$ it lies in the second group and equals $b^{r+1-s_{i-1}}$. Large blocks leave a successor zero in every case and a predecessor zero only in the second group.

Diaconis's factorial leading-digit theorem gives uniform distribution modulo one of $\log_{b^r}((i+1)!)$. Replacing it by $(-\log_b u_i)/r$ changes it by $O_{b,r}(1/i)$, where $u_i$ is the GF-139 factorial tail bound. The clock identity $K_i+1=\lfloor-\log_b u_i\rfloor$ partitions these phases into $r$ intervals of equal length. Thus the $r$ cases each have stage density $1/r$. The endpoint relation $K_i^{(b^r)}\sim i\log_{b^r}i$ converts this to the claimed prefix counts. The floor boundary convention affects only the usual vanishing error on shrinking neighborhoods of the clock partition. [GF-121 zero-tail equivalence](../phase33/factorial.md#the-string-on-the-original-schedule) · [GF-139 coarse alignment and $r=2$ case](../phase34/factorial-coupling.md#what-an-eventual-zero-tail-would-force) · [Diaconis, Theorem 2](https://web.williams.edu/Mathematics/sjmiller/public_html/BrownClasses/197/benford/Diaconis_DistrLeadingDigitsAndUnifDistrMod1.pdf)

Unconditionally, the pair bound in GF-139 also gives a simultaneous assertion on any finite chain of radices $b^{r_1},\ldots,b^{r_k}$ with $r_i\mid r_{i+1}$ and distinct exponents. At every sufficiently large common physical cutoff $N$, all but at most one of the chain members have at least $\tfrac12\log_2 N-O(1)$ strictly internal mixed pairs at their respective cutoffs $\lfloor N/r_i\rfloor$. Indeed any two members obey the pair bound and $\lfloor\lfloor N/r_i\rfloor/(r_j/r_i)\rfloor=\lfloor N/r_j\rfloor$. The possible exception can depend on $N$.

### The signed factorial test still needs a real residue estimate

In the notation of GF-153, $F_{i,j}=i!P_j-U_iQ_j$ with $U_i\equiv1\pmod i$. If $p\mid i$ and $v_p(Q_j)<v_p(i!)$, then the two terms have unequal valuation and $v_p(F_{i,j})=v_p(Q_j)$. In particular $F_{i,3k-2}$ is a unit at every $p\in\{2,3,5\}$ dividing $i$. This is an exact compatibility rule for the actual factorial and Euler numerators. The guarded least-residue intervals at the right end of a putative zero packet still have length $\gg_b\sqrt{i!}/i^2$, and this rule by itself leaves representatives inside them. At the left end the interval can be narrower than one, and its unique candidate must be compared to the actual signed representative. The packet enclosures are nested. Treating their tests as independent would count repeated comparisons with the same $e$. With two zero guards, the approximation by the unshifted packet anchor $A_i/b^{K_i}$ still has error of order $1/(i b^{K_i})$, larger than the precision where the new restricted-denominator lower bound can decide the test. Infinitely many exclusions for a prescribed radix and a fixed-width collision gap remain **Open**. The paired counts and modular restrictions give no lower finite-state dimension or improvement to GF-149's intrinsic complexity bound. [Guarded intervals and their widths](../phase34/factorial-residue-followup.md) · [Factorial information transfer](../phase34/factorial-coupling.md#growing-widths-and-the-prefix-limit) · [Published-input complexity deduction](../phase34/external-inputs.md)

## 4. Exact binary valuations of the BBP prefixes of π

Let $A_m=\sum_{k=0}^{m-1}16^{-k}B_k$ denote the lower BBP truncation as in GF-148. For every integer $m\ge1$,

~~~math
v_2(16^{m-1}A_m)=v_2(m).
~~~

In particular the reduced denominator of the unscaled prefix $A_m$ has exactly $4(m-1)-v_2(m)$ factors of 2. The scaled value $16^{m-1}A_m$ has odd reduced denominator. At any native hexadecimal shift $n\ge m=m(n)$ the rational number $16^n A_m$ has odd denominator and exact numerator valuation $4(n-m+1)+v_2(m)$. On the explicit GF-148 hold at $n=2^{2u-3}+u-3$, the latter valuation is $6u-11$. [GF-90 row polynomial](../phase30/pi-factorial-algebraic.md#prime-local-contributions-and-joint-innovations) · [GF-148 hold law](../phase34/classical.md#calibration-and-the-actual-crossing-observable)

Use the row polynomial at arbitrary $k\in\mathbb Z_2$,

~~~math
B_k=\frac{120k^2+151k+47}{(8k+1)(2k+1)(8k+5)(4k+3)}.
~~~

Each denominator is a unit. For any distinct $k,l\in\mathbb Z_2$, the divided difference $(B_k-B_l)/(k-l)$ is a unit. In fact the numerator polynomial has odd divided difference $120(k+l)+151$, and the denominator polynomial has even divided difference. Define $F(x)=\sum_{j\ge0}16^j B_{x-1-j}$ on $\mathbb Z_2$. Its divided differences are units by the $j=0$ term. The finite sum $16^{m-1}A_m$ agrees with $F(m)$ modulo $2^{4m}$. It suffices to show $F(0)=0$.

Write $s=\sqrt2$ and work in $\mathbb Q_2(i,s)$ with $i^2=-1$. The logarithm is the convergent series on $1+z$ with $v_2(z)>0$. Its product law follows by the power series identity on that disk and gives $\log(-1)=0$. Let $h_r=\sum_{j\ge0}s^{8j+r}/(8j+r)$ for $r=2,3,4,7$. The reversed BBP row has weights $1,1,2,-4$ on these four residue classes, so

~~~math
F(0)=\frac{h_2+h_4}{2}+\frac{h_3-h_7}{2s}.
~~~

Put $L=\log(1-2i)$ and $\bar L=\log(1+2i)$. The odd-power identity $\sum_{n\ {\rm odd}}z^n/n=\tfrac12\log((1+z)/(1-z))$ at $z=2,2i,4$ gives

~~~math
\frac{h_2+h_4}{2}=\frac{\log(-3)+\log(-5/3)+(\bar L-L)/i}{16}.
~~~

For example $h_2=\frac12\sum_{n\equiv1\ (4)}2^n/n$ and the projection onto $1\bmod4$ averages the odd series at $2$ and the odd series at $2i$ divided by $i$. For the odd residue classes put $W=\sum_{n\ {\rm odd}}(1+i)^n/n=\tfrac12\log(-1+2i)=L/2$. The difference between the imaginary and real coefficients of $(1+i)^n$ for odd $n$ is $s^{n+1}$ at $n\equiv3\pmod8$, $-s^{n+1}$ at $n\equiv7\pmod8$, and zero at the other two residues. Here real and imaginary coefficients are the coefficients of $1$ and $i$ in $\mathbb Q_2(i)$. Therefore

~~~math
\frac{h_3-h_7}{2s}=\frac{(L-\bar L)/i-(L+\bar L)}{16}.
~~~

Now $\log(-3)+\log(-5/3)=\log 5=L+\bar L$. The contributions cancel exactly. Thus $v_2(F(m))=v_2(m)<4m$, proving the formula for every prefix. The BBP identity for π is **External input**. [Bailey–Borwein–Plouffe, *On the rapid computation of various polylogarithmic constants*](https://doi.org/10.1090/S0025-5718-97-00856-9)

The valuation is compatible with the Phase 34 common translations. For a finite row packet $m\le j\le m+J+1$ starting at $m\ge2$, each $A_j$ has negative valuation. Every translation $i/H_m$ in that model is integral at 2 because $H_m$ is odd. All the new valuations are therefore preserved throughout the translated packet. The unshifted crossing test still requires the real least positive residue of the actual prefix modulo its odd denominator. A native crossing certifies a completed zero digit under GF-148, but the finite crossings and the new numerator valuation give no infinite recurrence for a specified nontrivial word. [GF-148 translated packet and numerator test](../phase34/classical.md#crossing-placement-with-prescribed-rows-and-most-prime-local-data)

## 5. Two exact refinements for quadratic and Apéry numerators

For the actual ground returns of $\sqrt2,\sqrt3$ and $\phi$, use the GF-147 notation. Let $n_i<n_j$, $L=n_j-n_i\ge2$ and let $A$ be the full signed block so that $v_{n_j}=2^L v_{n_i}+A$. Then

~~~math
v_2(D_{n_j}-A^2)=L+1.
~~~

Indeed $D_{n_j}-A^2=2^{L+1}A v_{n_i}+2^{2L}D_{n_i}$. Both $A$ and $v_{n_i}$ are odd. After division by $2^{L+1}$ the first term is odd and the second is even. Thus the signed correction is an **odd** multiple of $2^{L+1}$, and the nonzero difference follows directly, including at any early square defect with an eligible span. For example, when $A^2\le2^L$ this recovers the Phase 34 outgoing bound $G_j\le n_i+6$ without the square exclusions. The refinement narrows a pointwise shell but gives no uniform integrability for the logarithmic defects sampled per return. The weighted elapsed-time product still does not control the mean per actual ground return. [GF-147 signed blocks](../phase34/classical.md#an-earlier-index-constraint-on-the-outgoing-gap) · [GF-129 all-shift product](../phase33/pi-quadratics.md#an-all-shift-geometric-mean-on-the-quadratic-orbits)

For the Markov–Apéry truncations $S_M=\sum_{j\le M}u_j$ with $u_j=5(-1)^{j-1}/(2j^3\binom{2j}{j})$, every pair $0\le M<M'$ has a unique index $j_0\in(M,M']$ maximizing $v_2(j)$. Put $r=v_2(j_0)$ and $s_2(j)=\operatorname{popcount}(j)$. Then

~~~math
\begin{aligned}
v_2(S_{M'}-S_M)&=-(1+3r+s_2(j_0)),\\
2^{1+3r+s_2(j_0)}(S_{M'}-S_M)&\equiv 2^{1+3r+s_2(j_0)}u_{j_0}\pmod4.
\end{aligned}
~~~

Between two distinct odd multiples of $2^r$ there is a multiple of $2^{r+1}$. Thus the maximal index is unique and every other index in the interval is at distance strictly less than $2^r$ from it. Write $j_0=a2^r$ with $a$ odd. On its right the binary high part of $j$ is $a$ and on its left it is $a-1$, for which $s_2(a-1)=s_2(a)-1$. The low $r$ bits can contain at most $r-v_2(j)$ ones. Therefore $s_2(j)\le s_2(j_0)+r-v_2(j)$. By Legendre's factorial formula $v_2\binom{2j}{j}=s_2(j)$. The denominator depth of any $j\ne j_0$ is at least $2(r-v_2(j))\ge2$ less than the depth of $j_0$. The sum consequently has the asserted unique dominant term.

For $2^k\le M<2^{k+1}$, the exact denominator depth is $3k+2$. There is also an explicit normalized numerator in $\mathbb Z_2/16\mathbb Z_2$, for every $k\ge2$,

~~~math
2^{3k+2}S_M\equiv
\begin{cases}
1 & M<3\cdot2^{k-1},\\
13 & M\ge3\cdot2^{k-1}.
\end{cases}
~~~

To see this, only $2^k,2^{k-1},3\cdot2^{k-1}$ can contribute modulo 16 by the depth computation. Write $C(j)$ for the odd part of $\binom{2j}{j}$. The quotient $C(2j)/C(j)$ equals $\prod_{h=1}^j(2j+2h-1)/(2h-1)$, because the binomial valuations are the same and the even factors cancel. It is $1\bmod 2^{1+v_2(j)}$. Starting from $C(4)=35,C(8)=6435$ gives $C(2^k)\equiv3\pmod{16}$ for $k\ge2$. Starting from $C(6)=231$ gives $C(3\cdot2^{k-1})\equiv3\pmod4$ for $k\ge2$. The terms contribute $9,8,12$ modulo 16, respectively, with the third present only in the upper half of the shell.

This gives local numerator information for every stage and every difference, including the even lower stages of the actual binary convergence frontier for $\zeta(3)$. It complements the Phase 34 odd-prime layers and density-one denominator rate. A numerator residue in $\mathbb Z_2$ after multiplication by the exact denominator power does not locate the real fractional part after multiplying by $2^N$. A real crossing estimate for the calibrated frontier remains **Open**. [GF-146 prime layers and rate](../phase34/classical.md#3-reduced-denominators-of-the-markovapéry-frontier)

## Verification and scope

The exact replay runs with `python3 -B scripts/phase35_classical_intersections.py`. On Hail it checked 19,980 enclosed periodic multipliers for $\ln 2$, 53 marked packet cases, 256 Euler denominator states and 264 mixed units, 1,024 BBP valuations, 9,580 quadratic signed-block valuations, and 1,024 Markov–Apéry normalized numerators with 8,256 paired residues. It also checked the conditional factorial clock geometry on translated finite packets. All computations use integers or rational arithmetic. The written arguments supply the asymptotic statements. The benchmark normality, nonnormality and positive lower dimension targets remain **Open**. [Exact replay](../../scripts/phase35_classical_intersections.py)
