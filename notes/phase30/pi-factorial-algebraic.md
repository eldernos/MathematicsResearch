# What the convergence frontier sees in π, e and quadratic irrationals

**Paper proof.** For the factorial series of *e*, the last rational prefix of each constant-stage block and one boundary comparison determine its entire suffix of outstanding corrections. In base $b$, the block at stage $m$ contains $\log_b(m+1)+O(1)$ positions. The negative base-$b$ logarithm of the normalized tail, divided by this block length, has a uniform limiting distribution on $[0,1]$ across positions. For the BBP series of π the corresponding block lengths stay bounded. Nevertheless, even the sharp BBP tail enclosures, monotonicity and all the odd reduced denominators together permit a limit with no decimal 7.

The π and factorial results are proved below. For $\sqrt2$ we give an equivalent form of the GF-82 mean-height criterion in terms of a product of explicit odd square defects. The same product test extends to $\sqrt3$ and $\phi$. Adjustable starts for $\sqrt2$ attain defect one at arbitrarily high excursions, whereas the fixed start excludes every square defect after its first state. Section 5 treats the alternating Markov–Apéry series. [Exact arithmetic script](../../scripts/phase30_classical_frontiers.py) · [Phase 29 classical frontiers](../phase29/classical-targeted-frontiers.md) · [Expansion atlas](../../docs/atlas/expansions.toml)

Throughout, $X_n=\lfloor b^n x\rfloor$ includes the integer part and $d_{n+1}=X_{n+1}-bX_n$. A lower approximation $A_n$ gives $P_n=\lfloor b^n A_n\rfloor,\ r_n=b^n(x-A_n),\ c_n=X_n-P_n$. A **correction** here means this outstanding integer-prefix difference. For a nondecreasing frontier with $0\le r_n\le1/b$, the innovation $a_n=P_{n+1}-bP_n$ satisfies

```math
0\le a_n\le b,\qquad d_{n+1}=a_n+c_{n+1}-bc_n,\qquad c_n\in\{0,1\}.
```

Indeed $c_n=1$ implies $\{b^n x\}<r_n\le1/b$, hence $d_{n+1}=0$ and $a_n=b-c_{n+1}$. When $c_n=0$, $a_n=d_{n+1}-c_{n+1}\le b-1$. Monotonicity gives $a_n\ge0$.

## 1. The BBP frontier and its four denominators

Write $S_M=\sum_{m=0}^{M-1}16^{-m}B_m$, so index $M$ is the **first omitted** term. The BBP identity $\pi=\lim S_M$ is external input EA-04. With $t=8m$,

```math
B_m=\frac4{t+1}-\frac2{t+4}-\frac1{t+5}-\frac1{t+6}
=\frac6{(t+1)(t+4)}+\frac4{(t+1)(t+5)}+\frac5{(t+1)(t+6)} .
```

**BBP tail theorem (Paper proof).** Each summand on the right is positive and strictly decreasing. In particular,

```math
 \frac{15}{(8m+6)^2}<B_m<\frac{15}{(8m+1)^2},
\qquad m^2 B_m\longrightarrow\frac{15}{64}.
```

The entire remainder $R_M=\pi-S_M$, including $M=0$, satisfies

```math
 L_M=\frac{16^{1-M}}{(8M+98/15)^2}
 <R_M<U_M^{\pi}=\frac{16^{1-M}}{(8M+1)^2}.
```

For the lower bound give $j\ge0$ probability $(15/16)16^{-j}$, of mean $1/15$, and apply convexity of $v\mapsto v^{-2}$ to $8M+6+8j$. For the upper bound sum the constant majorant $15/(8M+1)^2$ with weights $16^{-j}$. Both endpoints give $R_M\sim 16^{-M}/(4M^2)$. Thus $-\log_2 R_M=4M+2\log_2 M+2+O(1/M)$. The extra place in the frontier convention matters.

Choose $M_b(n)=\min\{M:U_M^\pi\le b^{-n-1}\}$ and $A_n=S_{M_b(n)}$. With $K_b(M)=\lfloor-\log_b U_M^\pi\rfloor-1$, stage $M$ serves precisely the nonnegative integers $K_b(M-1)<n\le K_b(M)$ (truncate the initial block at zero). In binary the cutoff is $\lfloor4M+2\log_2 M+2+O(1/M)\rfloor-1$, in hex it is $\lfloor M+2\log_{16}M+\log_{16}4+O(1/M)\rfloor-1$. Binary blocks eventually have length 4 or 5, hexadecimal blocks 1 or 2. This follows by differencing the exact unrounded cutoff, whose increments decrease to 4 and 1 from above. The extra positions through stage $M$ number $O(\log M)$ in either radix. In both radices $\liminf r_n\ge 1/(16b)$, since minimality gives $b^n>1/(bU^\pi_{M-1})$ and $L_M/U^\pi_{M-1}\to1/16$.

### Prime-local contributions and joint innovations

Before the factor $16^{-m}$, the individual reduced denominators are $8m+1,\ 2(2m+1),\ 8m+5,\ 2(4m+3)$. The two half-denominators cancel at 2. Combining all four gives

```math
B_m=\frac{120m^2+151m+47}{(8m+1)(2m+1)(8m+5)(4m+3)} .
```

This fraction may need odd reduction. At every prime $p\ge7$, at most one of the original four linear forms is divisible by $p$, since their nonzero differences have size at most 5. Its full depth survives singly in the sum. At 3 or 5 the exact denominator depth is $\max(0,v_p(D_m)-v_p(N_m))$ for the displayed denominator and numerator. For example $m=1$ gives $318/(9\cdot3\cdot13\cdot7)$ with one factor 3 removed, and $m=3$ gives $1580/(25\cdot7\cdot29\cdot15)$ with one factor 5 removed. At 2 the full summand has denominator depth $\max(0,4m-v_2(N_m))$. Summing over *different* indices introduces further cancellations.

For a joint readout, let $S_M^i$ be the four **signed** partial sums and put $Q_{i,n}=\lfloor b^n S_{M_b(n)}^i\rfloor$, $h_n=\lfloor\sum_i\{b^n S_{M_b(n)}^i\}\rfloor\in\{0,1,2,3\}$. Then

```math
a_n=\sum_i(Q_{i,n+1}-bQ_{i,n})+h_{n+1}-b h_n .
```

This identity uses Euclidean floors even on the negative subseries. An individual absolute tail at $M$ is asymptotic to $16^{-M}(16/15)|w_i|/(8M)$, where $w=(4,-2,-1,-1)$, by geometric domination. Relative to $R_M$ each component is of order $M$. On the half-place frontier each scaled component error is therefore of order $M$ as well. The finite alphabet belongs to their joint innovation. An insertion can change earlier digits by a carry: if a scaled integer prefix goes from $p$ to $p+1$, the final $v_b(p+1)$ digits of $p$ are $b-1$ and become zeros. Here $v_b(k)=\max\{j:b^j\mid k\}$ for $k>0$.

## 2. Signed paths to π and the decimal 7

The following rational intervals use three other representations. Each is aligned **in the target radix** by taking the first stage whose interval width is at most $b^{-n-1}$. For BBP we use $[S_M,S_M+U_M^\pi]$ for this comparison. Interval arithmetic also works without nested endpoints. When a monotone lower path is needed, take the running maximum of lower endpoints and running minimum of upper endpoints. [Bellard and polynomial derivations (GF-60)](../phase27/classical-expansion-discovery.md) · [Arctangent prime bands (GF-72)](../phase28/classical-expansion-exploitation.md)

* **Bellard (EA-05).** Term $j$ is $(-1)^j 1024^{-j}/64$ times the sum of $w/(hj+k)$ over $(w,h,k)=(-32,4,1),(-1,4,3),(256,10,1),(-64,10,3),(-4,10,5),(-4,10,7),(1,10,9)$. The first $M$ terms have a two-sided error of absolute value at most $362\cdot1024^{1-M}/(64\cdot1023(4M+1))$, by summing absolute values. This argument does not require monotonicity of a signed block.
* **Machin.** For $\arctan(1/a)$ bracket the sum by consecutive truncations with $M,M+1$ terms of $\sum_{j\ge0}(-1)^j/((2j+1)a^{2j+1})$. For $16\arctan(1/5)-4\arctan(1/239)$, multiply the second interval by $-4$ with reversed endpoints. The identity follows from $\tan(4\arctan(1/5))=120/119$ and subtraction of $\arctan(1/239)$, giving tangent one on $(0,\pi/2)$.
* **CC-12 with polynomial kernel (EA-44).** Write $P(u)=u(u-1),\ c_a=P(-a^2)=a^2(a^2+1)$. Set

```math
T_M(a)=\int_0^1\frac{1-(P(t^2)/c_a)^M}{a^2+t^2}\,dt .
```

  The integrand is polynomial with rational coefficients, by divisibility in $u=t^2$. The error from $\arctan(1/a)/a$ has sign $(-1)^M$ (limit minus approximation) and magnitude at most $a^{-2}(4c_a)^{-M}$. Use $24T_M(3)+28T_M(7)$ and add the weighted errors on the indicated side. Indeed $2\arctan(1/3)+\arctan(1/7)=\pi/4$ by tangent addition. This path uses the unrounded GF-60/GF-72 kernels; the quiet-band denominator law alone supplies no joint distribution of the fractional prefixes.

**What intersection can certify (Paper proof).** Let $I_1,\ldots,I_s$ be intervals containing $x$ in their interiors, of widths at most half a target cell. If their intersection certifies $\lfloor b^k x\rfloor$, at least one interval already certifies that prefix. Indeed any failing interval must reach one of the two boundaries of the cell of $x$ (the upper boundary suffices, the lower one must be crossed for a closed interval). Two failures at opposite ends would have widths summing to more than the cell width because both contain $x$ in their interiors. Failures at the same end leave the intersection failing there as well. For two lower endpoints $l_i$ with $b^k(x-l_i)<1$, different floors imply $X_k=\max_i\lfloor b^k l_i\rfloor$. The smaller prefix has a carry and the larger has none. Neither calculation assigns an occurrence rate to disagreements.

**An arithmetic sufficient condition (Conditional).** For $b=10$, use the BBP $P_n$ of §1. If

```math
P_{n+1}-10P_n=7,\qquad P_{n+2}-10P_{n+1}\le8 ,
```

then $d_{n+1}(\pi)=7$. Each innovation less than 9 forces its initial correction to be zero. Thus both $c_n,c_{n+1}$ vanish. Infinitely many such pairs suffice for infinitely many sevens, and a lower density $\delta$ gives lower digit frequency at least $\delta$. Both predicates use finite rational arithmetic on π's **specified** summands. A binary/hex transfer across independent radices is unnecessary for this test. The missing input is recurrence of this pattern at unbounded decimal positions, or of another sufficient pattern.

**The asymptotically sharp BBP error law still allows missing digits (Paper proof).** For *every* real $y$, put $h_M=4M+3\lceil\log_2(8M+6)\rceil$ and

```math
\widetilde S_M=S_M+2^{-h_M}\lfloor 2^{h_M}(y-\pi)\rfloor .
```

The dyadic grids are nested, so $\widetilde S_M$ increases strictly to $y$. Its tail exceeds or equals $R_M$ and differs from it by less than $16^{-M}/(8M+6)^3$. It satisfies **the very same two strict inequalities** $L_M<y-\widetilde S_M<U_M^\pi$. In fact $B_M\le15/((8M+1)(8M+4))$, so just the first term of the upper-bound slack exceeds or equals

```math
 16^{-M}\frac{45}{(8M+1)^2(8M+4)} .
```

The odd part of every reduced denominator is preserved because addition of a dyadic rational preserves principal parts at odd primes. The same holds after shifting by $16^M$, and in GF-80's prime windows where the pole of the scaled Hankel determinant is fixed by its reduction modulo $p$. In GF-50 the last-included index is $m$ and the entries are $16^m S_{m+1}$. On its admissible windows, the scaled matrix $pH$ remains integral at $p$ with the same invertible anti-triangular reduction. This preserves determinant valuation $-r$. For the explicit missing-7 value $28/9$, one may also impose the empty prefix $\widetilde S_0=0$: this value lies inside the zeroth remainder bounds and $\widetilde S_1>0$. The arbitrary-real construction permits an unconstrained initial value. One can place the entire perturbation in a single component, preserving all four odd principal parts. Choose $y=28/9=3.111\ldots$, or one of GF-80's badly approximable decimal missing-7 numbers with integer part 3. This strengthens the coarser error countermodel of GF-80 to the explicit calibrated sandwich and the constant $1/4$. The dyadic additions change the exact term recurrence. No conclusion about how often π itself visits these cells follows from the construction. [GF-80, §2.3](../phase29/classical-targeted-frontiers.md)

## 3. Factorial insertions and correction suffixes for e

Let $S_m=\sum_{j=0}^m1/j!=U_m/m!$. Multiplying the last insertion through gives $U_0=1,\ U_{m+1}=(m+1)U_m+1$. With $T_m=e-S_m$,

```math
 l_m=\frac1{(m+1)!}<T_m<u_m=\frac{m+2}{(m+1)(m+1)!}.
```

The first omitted term gives the lower bound. Each subsequent ratio is at most $1/(m+2)$ and is eventually strictly smaller. This proves both the upper bound and the asymptotic constant one.

**Arithmetic at a stage (Paper proof).** The reduced denominator is $q_m=m!/\gcd(U_m,m!)$. Its prime depth at $p$ is $\max(0,\sum_{k\ge1}\lfloor m/p^k\rfloor-v_p(U_m))$. For every integer $q\ge2$,

```math
 U_m\equiv U_{m\bmod q}\pmod q .
```

At a multiple $tq>0$ the recurrence resets to $U_{tq}\equiv1\equiv U_0\pmod q$. The next multipliers reduce successively to $1,2,\ldots$, proving the formula. In particular $p\mid m$ implies $v_p(q_m)=v_p(m!)$. For $m=hp+r,\ 0\le r<p,\ 0\le h<p$, GF-47 gives $p^h S_m\equiv(-1)^h S_r/h!\pmod p$ in the localization at $p$. To see it directly, terms before $hp$ vanish after multiplication by $p^h$ and reduction for $h>0$. Wilson's theorem gives $(hp+i)!/p^h\equiv(-1)^h h!i!\pmod p$ for $0\le i\le r$. The top prime-power denominator layer therefore survives precisely when $U_r\not\equiv0\pmod p$. These congruences specify denominators and stage numerators exactly, but ordinary radix carries involve a real comparison at the digit boundary. [GF-47 factorial band proof](../phase25/classical-constants-frontier.md)

**Factorial block theorem (Paper proof).** For any fixed integer radix $b\ge2$, take $m(n)=\min\{m:u_m\le b^{-n-1}\}$ and $K_m=\lfloor-\log_b u_m\rfloor-1$. With $m$ sufficiently large, the full block at stage $m$ has endpoints $K_{m-1}+1,K_m$ and length

```math
 G_m=K_m-K_{m-1}=\log_b(m+1)+O(1).
```

Indeed $u_{m-1}/u_m=(m+1)^3/[m(m+2)]$. At a block endpoint, $1/b^2<b^{K_m}u_m\le1/b$ and $T_m/u_m\to1$. Moving $j$ places left divides $b^n T_m$ by $b^j$. Consequently:

1. The number of insertions through position $N$ is $(1+o(1))N/\log_b N$, by $\log_b(m!)=m\log_b m+O(m)$ and asymptotic inversion. The rational value stays fixed at the other positions, though its exposed digits continue to change.
2. For each fixed $\epsilon>0$, the number of $n\le N$ with $r_n=b^nT_{m(n)}\ge\epsilon$ is $O_{b,\epsilon}(N/\log N)$. Each block has at most $O_{b,\epsilon}(1)$ such positions at its right end.
3. There is an exact limiting law for the *analytic* margin. Put $Z_n=-\log_b(b r_n)/\log_b(m(n)+1)$, ignoring any initial zero denominator. For $0\le t\le1$,

```math
\lim_{N\to\infty}\frac{\#\{0\le n<N:Z_n\le t\}}{N}=t .
```

Indeed $Z_{K_m-j}=(j+O_b(1))/\log_b(m+1)$ uniformly for $0\le j<G_m$. The number of qualifying entries per full block is $tG_m+O_b(1)$. The final partial block has $O_b(\log N)$ entries, and the number of blocks is $o(N)$. The limiting law holds equally with the fully rational bound $u_m$ in place of $T_m$. It describes the scale of the unfinished tail and is independent of any normality assumption.

For comparison, if a geometric tail satisfies $T_m\sim u_m$ and $u_m/u_{m-1}\to q\in(0,1)$ for monotone bounds $u_m$, the same first-certified schedule has $\liminf r_n\ge q/b$ and bounded block lengths. This applies to §1 with $q=1/16$, and to the positive series $\ln2=\sum_{j\ge1}2^{-j}/j$ with $u_m=2^{-m}/(m+1)$ after $m$ terms: dividing the tail by $u_m$ gives a geometrically dominated sum tending to one. For the factorial series the margin tends to zero in natural density. A transfer requiring a positive lower margin on a positive density of positions thus loses its input for this particular factorial schedule.

**Exact correction suffix (Paper proof).** On any contiguous portion $I$ of a fixed-stage block with right endpoint $K$ and length $G$, put $P=\lfloor b^K U_m/m!\rfloor$. The correction states are zeros followed by exactly

```math
 C(I)=c_K\,\min\{G,1+v_b(P+1)\}
```

ones. To prove it, for $0\le j<G$ use integer division to write $P_{K-j}=\lfloor P/b^j\rfloor,\ X_{K-j}=\lfloor (P+c_K)/b^j\rfloor$. Their difference is one exactly when $c_K=1$ and $b^j\mid P+1$. At the endpoint, write $S_m=v/q$ in lowest terms and $h=(b^K v)\bmod q$. Then $c_K=1$ iff $q b^K T_m\ge q-h$, including $h=0$. Use $l_m,u_m$ to certify the comparison, refining by further exact factorial terms if the bounds overlap. Because $e$ is irrational, refinement eventually separates the boundary. At an insertion the new rational state is $S_{m+1}=S_m+1/(m+1)!$; its prefix is obtained by taking a fresh Euclidean quotient. Thus there is no assumption that the previous suffix continues through an insertion.

This gives a concrete joint statistic: over complete or truncated blocks the total number of corrected positions is exactly $\sum_I C(I)$. A global bound on that sum requires joint control of the endpoint comparison and the factors $b^j\mid P+1$. Counting stages or reading off the prime depths of $q_m$ does not supply it. In particular a small $r_n$ can still trigger a carry when $\{b^n e\}$ is even smaller.

## 4. Square-root defects, Pell starts and the orbit of 1

For $D=2,3$, $M=b^n$, set $u=\lfloor M\sqrt D\rfloor,\ R=DM^2-u^2>0$. Then $R<(2u+1)$, and the next digit is the largest $0\le d<b$ for which $d(2bu+d)\le b^2R$. The new residual is $b^2R-d(2bu+d)$. For $\phi=(1+\sqrt5)/2$ use $u=\lfloor M\phi\rfloor,\ R=M^2+Mu-u^2$; replace $2bu$ by $b(2u-M)$ in both formulas. Both recurrences follow by testing the defining polynomial at $bu+d$, with actual initial $M=1$, $u=\lfloor x\rfloor$. The integer square root computes the same $u$; for $\phi$ use $\lfloor(M+\lfloor\sqrt{5M^2}\rfloor)/2\rfloor$.

**Three rational frontiers (Paper proof).**

* The continued fractions are $[1;\overline2]$, $[1;\overline{1,2}]$ and $[1;\overline1]$, respectively, by the quadratic equations. Consecutive convergents bracket the target and have width $1/(q_j q_{j+1})$ by the continuant determinant. For the two square roots, the error at $p/q$ is $|p^2-Dq^2|/[q(p+q\sqrt D)]$; the norms alternate $-1,+1$ for $\sqrt2$, and $-2,+1$ for $\sqrt3$, starting at $j=0$. For $\phi$ it is $|p^2-pq-q^2|/[q(p-q(1-\phi))]$ with norms $-1,+1$. These norm lists follow from the stated periods, or the conjugate unit recurrences. The Pell and Fibonacci denominators give their usual Ostrowski place values. A least occupied place in the Pell system for $\sqrt2$ has the specific orbit interpretation below.
* For $D=2,3,5$ start at $v=\lceil\sqrt D\rceil$, take the rational bracket $[D/v,v]$, then replace $v$ by $v'=(v+D/v)/2$. Its exact improvement satisfies $v'-\sqrt D=(v-\sqrt D)^2/(2v)$. In particular the bracket width $v-D/v$, and the actual correction $(v-D/v)/2$, depend on the state. Use the affine image $z\mapsto(1+z)/2$ for $\phi$.
* With $a=\lceil\sqrt D\rceil,\ z=1-D/a^2$, the positive binomial expansion is $\sqrt D=(D/a)\sum_{j\ge0}\binom{2j}{j}(z/4)^j$. For the first $m$ terms $B$, let $t_m$ be the first omitted term including its prefactor. Then $B+t_m<\sqrt D<B+t_m/(1-z)$, since the term ratio is $z(2j+1)/(2j+2)<z$. The looser lower endpoint $B$ is also valid. Transform the bracket for $\sqrt5$ to obtain the one for $\phi$. Each path can certify the same residual or digit by interval containment. Stage alignment uses these true error bounds.

**An integer product criterion on the actual orbit (Lean-supported paper proof via GF-68 and GF-82).** From here $D=b=2$. Write $s=\sqrt2-1,\ \delta=1/s$. The GF-68 ground test $k_{\rm Pell}(M)=1\iff s^2<\{M\sqrt2\}<1-s$ for $M\ge1$ is equivalent to **two integer inequalities**

```math
 2(M+2)^2>(u+3)^2,\qquad 2(M+1)^2<(u+2)^2.
```

Indeed the lower endpoint is $3-2\sqrt2$ and the upper endpoint is $2-\sqrt2$, so one can move all terms to positive sides and square. Let $M_r=2^{n_r}$ run through ground visits from the start 1, $u_r=\lfloor M_r\sqrt2\rfloor$, and define the positive integer

```math
 J_r=\big|8M_r^2-(2u_r+1)^2\big|.
```

Then $D^+(\sqrt2;2)<1$ **if and only if**

```math
 \liminf_{R\to\infty}
 \left(\prod_{r=0}^{R-1}\frac{J_r}{M_r}\right)^{1/R}>0 .
```

To prove the comparison, at a ground visit write $y=\{M\sqrt2\}$. The post-return fractional part is $\{2y\}$ and the distance to the odd numerator is $d=|2y-1|$. If $d<1/4$, it equals $\|2M\sqrt2\|$. For a nonground post-return height $H$, GF-68 bounds that latter distance strictly between $s^{H+1}$ and $s^{H-1}$. Ground post-return heights have distance at least $s^2$. If $d\ge1/4$, then $2s^2<2y<2(1-s)$, a fixed subinterval of $(0,2)$; its distance from the nearest integer is bounded below by $\min(2s^2,1/4,2s)>0$. Thus in all cases

```math
 H=-\log_\delta d+O(1),\qquad
 d=\frac{J}{2M\sqrt2+2u+1}.
```

The denominator is comparable to $M$ with absolute constants. Averaging gives $\frac1R\sum H_r=-\frac1R\sum\log_\delta(J_r/M_r)+O(1)$. GF-82 identifies bounded limsup mean post-return height with positive lower ground density, and GF-68 identifies that density condition with strict upper discrepancy below one. The new product is finite rational data for each $R$. An eventual lower bound for it on the prescribed orbit is **Open**. For instance, independent binomial or Newton intervals that certify both ground inequalities on a positive lower density of shifts would suffice. The ability to tighten them at any individual shift gives no such density. [GF-68 Lean statements](../../NormalityChecker/PellOstrowskiOrbit.lean) · [GF-82 mean-height theorem](../phase29/classical-targeted-frontiers.md) · [Challenge packet on the fixed start](../phase29/challenge-packets/03-sqrt2-pell-returns.md)

**Extension of the product test to $\sqrt3$ and $\phi$ (Paper proof).** For $\alpha=\sqrt3,\phi$ use their respective Ostrowski ground intervals $I=(2-\sqrt3,6-3\sqrt3)$, $I=(2-\phi,4-2\phi)$ from GF-73. The first means least index 1 in the period-two system, the second least Fibonacci index 2 in Zeckendorf numeration. GF-73 proves that $D^+(\alpha;2)<1$ is equivalent to positive lower visitation density of $I$ on the actual doubling orbit. At visits put $M=2^n,\ u=\lfloor M\alpha\rfloor,\ t=2u+1$. The product criterion above holds with the following respective integer defects:

```math
 J^{(3)}=|t^2-12M^2|,\qquad
 J^{(\phi)}=|t^2-2Mt-4M^2|.
```

For an integer-only ground test for $\sqrt3$ require $3(M+1)^2>(u+2)^2$ and $3(M+3)^2<(u+6)^2$. For $\phi$ put $F_L(v)=v^2-Lv-L^2$ and require $F_{M+1}(u+2)<0<F_{M+2}(u+4)$. These tests follow by moving the algebraic interval endpoints across the inequalities as above.

To prove the product criterion without assuming a Pell height law for these two constants, start at $y=\{M\alpha\}\in I$ and set $z=\{2y\}$, $w=\|z\|>0$. The proof also applies to the $\sqrt2$ interval. **For all three constants**, if $G$ is the ground-to-ground gap, then

```math
 \frac14\ \le\ 2^G J/M\ \le\ 64 .
```

The two-step return cover here concerns positive integer multiples of the specified quadratic irrational. For arbitrary real starts, the upper endpoint $2-\sqrt2$ doubles to the lower endpoint modulo one for $\sqrt2$, and the lower endpoint $2-\phi$ doubles to the upper endpoint for $\phi$. Equalities at these boundary points would force the integer coefficient of the irrational part to be negative or zero in the positive-integer orbit. Every ground interval lies in $[1/8,7/8]$. Until $2^j w\ge1/4$, the norm at step $j$ is exactly $2^j w$. At the first such step $j=h$ (immediately for $w\ge1/4$) the fractional part is in $[1/4,3/4]$ and $2^h w\le1/2$. GF-73's transition cover puts this point or its next doubling in $I$, hence $G\le h+2$ and $2^G w\le2$. Conversely, at the return the norm is at least $1/8$ and at most $2^{G-1}w$, giving $2^G w\ge1/4$. Since $w=\min(2y,|2y-1|,2-2y)$ and $1/8\le y\le7/8$, one has $w\le |2y-1|\le4w$. Factoring the defining quadratic gives $J=|t-2M\alpha|\,|t-2M\alpha'|$, where $\alpha'$ is the conjugate. The first factor equals $|2y-1|$. The second is between $M$ and $8M$, since $|t-2M\alpha|<1$ and $2(\alpha-\alpha')$ is one of $4\sqrt2,4\sqrt3,2\sqrt5$. Multiplication proves the bounds. Thus $G=-\log_2(J/M)+O(1)$ with absolute constants, including immediate returns. Cumulative gaps give the return times. As in GF-82, their bounded limsup mean is equivalent to positive lower return density (the minimum proportion between consecutive returns occurs at the right endpoint when counting visits in $[0,N)$). This proves the stated test. A positive uniform lower bound on the fixed-orbit geometric means remains open. [GF-73, Theorem E3.2](../phase28/algebraic-pell-dynamics.md)

**Adjustable-start obstruction (Paper proof).** For $j\ge1$ write $\delta^{2j}=p+q\sqrt2$, so $p$ is odd, $q$ even (multiply by $3+2\sqrt2$), and $p-q\sqrt2=s^{2j}$. Start at the integer $M=q/2$. Then $\{M\sqrt2\}=(1-s^{2j})/2\in(s^2,1-s)$, $2u+1=p$, and $8M^2-(2u+1)^2=-1$. At $2M$ the distance from 1 is exactly $s^{2j}$, strictly inside GF-68's even band $(s^{2j+1},s^{2j-1})$. The post-return height is exactly $2j$. This gives the signed square defect for GF-73's even-jump family. The starts are genuine integers with valid Pell and binomial values and exact Newton and residual comparisons. They exclude any bounded-height claim uniform over integer starts, while giving just one prescribed jump per chosen start. They provide no estimate on the frequency of small $J_r/M_r$ for $M_r=2^{n_r}$.

**Square defects are excluded on the fixed start (Paper proof).** In fact, for *every* $M=2^n,\ n\ge1$, with $u=\lfloor M\sqrt2\rfloor$ and $t=2u+1$, the positive integer

```math
 |8M^2-t^2|=|4(R-u)-1|
```

is never a square. Here $R=2M^2-u^2$ is precisely the current square-root residual. First, $8M^2-t^2\equiv7\pmod 8$, which excludes a positive square. If $t^2-8M^2=k^2$, then $k$ is positive odd and

```math
 \frac{t-k}{2}\cdot\frac{t+k}{2}=2M^2 .
```

The two positive factors are powers of two with odd difference $k$, so the smaller is 1 and the larger $2M^2$. Their sum would give $t=1+2M^2$, contradicting $u<M\sqrt2<M^2$ for $M\ge2$. The initial state $M=1$ has defect one. Thus the preceding unit-defect examples violate an explicit restriction of the fixed orbit beyond its first state. Nonsquare defects can still be small compared with $M$; the square exclusion does not bound their geometric mean.

## 5. A paired positive frontier for the Markov–Apéry series

The alternating identity $\zeta(3)=\sum_{j\ge1}(-1)^{j-1}t_j$, with $t_j=5/(2j^3\binom{2j}{j})$, is external input EA-07. Let $A_m$ contain exactly $2m$ terms and put $j=2m+1$. **Paper proof.** Successive even truncations increase and

```math
 t_j-t_{j+1}<\zeta(3)-A_m<t_j,\qquad
 \frac{t_{j+1}}{t_j}=\frac{j^3}{2(j+1)^2(2j+1)}<\frac14 .
```

The ratio tends to $1/4$, so for every fixed $k$, $t_{j+k}/t_j\to4^{-k}$ and the ratios are bounded by $4^{-k}$. Summing the alternating series by dominated convergence gives $(\zeta(3)-A_m)/t_j\to4/5$. Stirling's formula yields $-\log_2 t_j=2j+\tfrac52\log_2 j+O(1)$. On the first stage with $t_{2m+1}\le b^{-n-1}$, the lower frontier therefore has bounded block lengths and $\liminf b^n(\zeta(3)-A_m)\ge 1/(20b)$, using $t_{2m+1}/t_{2m-1}\to1/16$. Pairing the signed series produces the one-sided alphabet with a positive margin, even though its rational terms have central-binomial denominators. This comparison classifies the analytic schedule. The distribution of its rational innovations, needed for digit conclusions, is open. [EA-07 and references](../../docs/atlas/expansions.toml)

## 6. Exact finite certificates and evidence

Run [the companion script](../../scripts/phase30_classical_frontiers.py) with:

~~~sh
python3 -B scripts/phase30_classical_frontiers.py
~~~

**Finite certificate.** The script ran on Hail using integers and rational endpoints. Digit positions below count from 1 after the radix point. Calls to integer square root round down by definition.

* All 81 BBP remainder boxes for $0\le M\le80$ contain a separate 140-term Machin enclosure. The dyadic model with limit $28/9$ satisfies the same boxes and has the same odd denominators throughout that range. The first 192 binary innovations have counts $98,72,22$ for symbols $0,1,2$. Among the first 96 hexadecimal innovations, symbol 16 occurs three times.
* The adjacent decimal innovation criterion identifies positions **39, 47, 56 and 66** among positions 1 through 95. Four independently constructed rational intervals jointly certify every prefix through 96 decimal places. A single interval also certifies the prefix in each case. The lower prefixes disagree exactly at **31, 76 and 96** among these 96 levels. This comparison uses the unshifted BBP lower endpoint $S_M$.
* At positions $0\le n\le600$ of *e*, the binary calculation visits 110 stages, with longest observed block 7 and 61 corrected positions. Decimal visits 291 stages, with longest observed block 3 and 15 corrections. The exact tests $Z_n\le1/2$ succeed at 297 binary and 301 decimal positions. The number of outstanding corrections on each block agrees with the valuation formula including the truncated end blocks. The script checks modular resets through $m=400$ at nine moduli, including composite and prime-power moduli.
* For each of $\sqrt2,\sqrt3,\phi$, a binomial enclosure, Newton enclosure and consecutive continued fractions recover the same $128$-bit prefix as integer square root. The residual digit test agrees through shifts $0,\ldots,80$ in bases 2 and 10. For $\sqrt2$ the integer and Ostrowski ground tests agree on $0\le n\le320$ from start 1. For $\sqrt2,\sqrt3,\phi$ the inequalities comparing return gaps and defects hold on all 136, 182 and 116 complete gaps, respectively. The $\sqrt2$ orbit has 137 ground visits with maximum post-return height 6. The absolute defect is a square only at $n=0$. The first 32 adjustable starts give exact signed defect $-1$ and post-return heights $2,4,\ldots,64$.
* For $\zeta(3)$, 62 paired alternating tail boxes contain a tighter consecutive-truncation enclosure. That enclosure lies inside the independent interval $\sum_{j=1}^{500} j^{-3}+[1/(2\cdot501^2),1/(2\cdot500^2)]$ by exact endpoint comparisons.

**Scope.** The new statements have written proofs. The square-root criteria use the previously kernel-verified GF-68 ground equivalence, the GF-73 interval covers and GF-82's written mean-height proof. The finite runs measure specified windows. Infinite decimal-7 recurrence for π, a stronger intrinsic π run bound, a digit-frequency law for *e*, and positive lower ground density for the actual $\sqrt2$ orbit remain open. These results do not change a classical benchmark status. Cross-model review is not independent human peer review.
