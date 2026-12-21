# Shared multipliers and the initialized ternary Stoneham test

[Phase 83 F1](../../../docs/phase83-dispatch.md#f--consolidate-the-arithmetic-frontiers) · [Phase 82 proofs](../../phase82/Joint/README.md) · [Prior review](../../../reviews/phase82/D-review.md) · [Checker](check.py) · [Reference output](expected_output.txt)

* **Paper proof.** At fixed base, dimension and resolution the exceptional fraction for joint limit sums is at most a negative power of the multiplier interval length. This improves GF-605. A family of missing words bounds how large a uniform exponent could be.
* **Paper proof.** The three coordinates given by the first three powers of the positive fourth root of 2 have an unconditional finite observation and multiplier horizon.
* **Paper proof and Conditional implication.** A short balanced ternary word determines at most one earlier Stoneham numerator on its prescribed grid. A low-weight run forces repeated recovery of the **same initialized numerator**. The resulting exclusion test remains open asymptotically.
* **Finite certificate.** No antecedent on the tested grids gives a low pair for starts 3 through 6. The true trajectory is checked separately. There is no benchmark change.

## 1. Reconstructing the logarithmic estimate

Give the torus $\mathbb T^d$ the maximum of the circle distances to the nearest integer. Fix integers $b\ge2$, $d\ge1$, and $\varepsilon>0$. Coverage means distance **strictly less** than $\varepsilon$ to every target. Take $I=[m_0,m_0+M)$ in the integers. Define

~~~math
\rho=\min(\varepsilon,1/2),\quad c=8\rho^2,\quad L=\lceil 2d/c\rceil,\quad
H=\{h\in\mathbb Z^d:0<|h|_\infty\le L\}.
~~~

Assume $bK\subseteq K\subseteq\mathbb T^d$ and $h\cdot K$ infinite for every $h\in H$. Let $S_d$ be all sums of $d$ points of $K$, allowing repetition. Write $p_I$ for the fraction of $m\in I$ for which $mS_d$ fails coverage. Set

~~~math
A=c-d/L,\qquad W=cL^d-A,\qquad \tau=A/(2W),\qquad B=d\,d!\,L^d .
~~~

**Paper proof, audit.** The [GF-605 bound](../../phase82/Joint/README.md#d2-a-linear-sample-from-the-limit-set) is valid, with a rounding repair in its derivation. For $M\ge b^{8d}$,

~~~math
p_I\le \tau^{-2}\left(\frac{4d}{\log_b M}+
                      \frac{2(b+1)B^3}{\sqrt M}\right).
~~~

### Exact coefficient mass

Write $e(t)=\exp(2\pi i t)$, $J(t)=|\sum_{j=0}^{L-1}e(jt)|^2/L$ and use

~~~math
P(x)=\left(c-d+\sum_i\cos(2\pi x_i)\right)\prod_i J(x_i).
~~~

The sine chord inequality gives $1-\cos(2\pi t)\ge8\|t\|^2$. Thus $P$ is nonpositive outside the open $\rho$-ball. The coefficients of $J$ are $f(j)=\max(1-|j|/L,0)$. In a coordinate the multiplier $\cos(2\pi t)-1$ replaces $f(j)$ by its half second difference. This is $-1/L$ at zero, $1/(2L)$ at $\pm L$ and zero elsewhere. For interior rows the coefficient of $P$ is therefore $(c-z/L)\prod_i f(h_i)$, where $z$ counts the zero coordinates. Boundary rows have only nonnegative contributions. All coefficients are nonnegative since $c-d/L\ge c/2$. The constant is $A$, so evaluating at zero gives total nonconstant mass $W$ as above. Also $A\le W$ since $P$ takes a nonpositive value.

Normalize these nonconstant weights to $\omega_h$ of sum one. For a probability measure $\mu$ carried by a set missing an open target ball, translate $P$ to its center and integrate. It follows that

~~~math
\sum_{h\in H}\omega_h|\widehat\mu(h)|\ge A/W=2\tau,\qquad
\sum_{h\in H}\omega_h|\widehat\mu(h)|^2\ge 4\tau^2.
~~~

The first inequality can be weak. Even $\tau^2$ suffices for the displayed audit bound. No union over centers or rows is required.

### One segment per rank drop

Fix an integer $U\ge1$. We claim there are at most $d$ points of $K$ such that for each test row $h$, one of the points $x_h$ satisfies **all** the inequalities

~~~math
\|q h\cdot x_h\|\ge\delta,\qquad 1\le q\le U,\qquad
D=B U^d,\qquad r=\frac1{4(b+1)D^2},\qquad \delta=r/B .
~~~

Choose any remaining row $h$. The rationals in the circle of denominator at most $D$ form a forward invariant set with spacing at least $D^{-2}$. If every point of $h\cdot K$ is within $r$ of this set, each center is unique and its successor must be the next center since $(b+1)r<D^{-2}$. Errors multiply by $b$ without wrap since $br<1/2$. They must vanish, contradicting infinitude. Choose $x\in K$ escaping these balls in projection $h$.

Each remaining row $g$ failing some inequality at $x$ has $g\cdot x$ within $\delta$ of a rational $y_g$ of denominator at most $U$, by dividing by the offending integer. If the failures span $h$ over the rationals, select an independent basis of size $s\le d$ among them and take a nonsingular minor in $s$ columns. Cramer's rule yields $q_0 h=\sum a_g g$ with positive integer $q_0$ and $q_0,\sum |a_g|\le B$ since each determinant is bounded by $s!L^s$. A preimage of $\sum a_g y_g$ under multiplication by $q_0$ is then within $B\delta/q_0\le r$ of $h\cdot x$. Its denominator is at most $q_0 U^s\le D$, a contradiction. This includes nonprimitive rows. Keep $x$, retain just the failed rows and repeat. Their rank strictly decreases.

For $n$ observations take each selected point through $x,bx,\ldots,b^{n-1}x$, convolve the uniform laws, pad to $d$ factors with point masses in $K$ and dilate by the **same** $m$. This gives $\mu_m$ carried by $mS_d$. The modulus at row $h$ is at most that of its designated segment alone.

### Off-diagonal terms and the two starts

Use $U=b^{n-1}$, which covers all positive differences $b^i-b^j$ for $0\le j<i<n$. The designated segment has pairwise projection distances at least $\delta$. The geometric average of $e(mt)$ over $I$ has modulus at most $1/(2M\|t\|)$ for nonintegral $t$, since the numerator has modulus at most two and the denominator at least $4\|t\|$. The factor $e(m_0t)$ has modulus one. Squaring the segment mean and summing gives at most $1/n+1/(2M\delta)$ on average. Apply the weighted square test.

Put $u=(\log_b M)/(4d)$. The step $1/\lfloor u\rfloor\le1/u$ implicit in Phase 82 and its review fails for nonintegral $u$. Use **$n=1+\lfloor u\rfloor$** with the preceding $U$ instead. Then $1/n\le1/u$ and $\delta^{-1}=4(b+1)B^3 b^{2d(n-1)}\le4(b+1)B^3\sqrt M$. This proves the stated bound without changing its threshold.

For the limit set of $b^i X$, deleting any finite prefix has no effect. Independence of $1,X_1,\ldots,X_d$ over the rationals suffices for infinite projections. By compactness projection commutes with taking subsequential limits. A finite projected limit set is forward invariant and the orbit tends in distance to it. Apply the same expanding-error argument eventually with its minimum spacing (one for a singleton). Eventual membership forces a rational projection. In contrast, a **finite** window starting at shift $a$ incurs an arithmetic cost in §3. Neither estimate depends on $m_0$.

At resolution $\varepsilon=b^{-\ell}$ for positive integral $\ell$, $L=\lceil d b^{2\ell}/4\rceil$ and $\tau^{-2}=4(c L^d/A-1)^2\le16 L^{2d}$. These are explicit sufficient costs. The logarithmic rate itself is not sharp.

## 2. A power saving for limit sums

**Paper proof.** For $M\ge b^{2d+1}$ put $n=\lfloor(\log_b M)/(2d+1)\rfloor\ge1$. Then

~~~math
p_I\le 4\bigl(1+2(b+1)B^3\bigr)\exp(-n\tau^2/4).
~~~

In particular the exponent of $M^{-1}$ is $\tau^2/(4(2d+1)\log b)$ with a further prefactor $\exp(\tau^2/4)$ to remove the floor. Here and below $\log$ without a base is natural.

Use §1 with **$U=b^n$**. For each row put $t_h=h\cdot x_h$. For a direction $\zeta$ among $1,-1,i,-i$ and $\lambda=\tau/2\le1/4$, form the nonnegative product

~~~math
R_{h,\zeta}(m)=\prod_{j=0}^{n-1}
  \bigl(1+\lambda\,\Re(\zeta e(m b^j t_h))\bigr).
~~~

Its expansion uses signed sums $q=\sum_j u_j b^j$, $u_j\in\{-1,0,1\}$. A nonempty sum cannot vanish because the highest power exceeds the sum of all smaller powers. Also $|q|<b^n$. Uniqueness of nonzero sums is unnecessary. The constant term is one, and total absolute mass before combining equal terms is $(1+\lambda)^n$. Thus the average of each product over $I$ is at most

~~~math
1+\frac{(1+\lambda)^n}{2M\delta}
\le 1+2(b+1)B^3,
~~~

using $(1+\lambda)^n b^{2dn}\le b^{(2d+1)n}\le M$.

For a failing $m$, choose a direction for each $h$ maximizing the real part of the rotated segment mean. This is at least half the modulus, hence the weighted average of these real parts is at least $\tau$. Since $\log(1+v)\ge v-v^2$ for $|v|\le1/2$ (differentiate), the weighted mean of the selected log products is at least $n(\lambda\tau-\lambda^2)=n\tau^2/4$. By convexity of the exponential,

~~~math
\sum_h\omega_h\sum_\zeta R_{h,\zeta}(m)\ge\exp(n\tau^2/4).
~~~

Average over $I$ to conclude. The sum over all four directions permits the selections to depend on $m$. No independence in the multiplier and no multiplication of averaged bounds is used.

### A resolution obstruction

**Paper proof.** Take the [sparse-axis limit set](../../phase81/Joint/README.md#sharpness-and-scope) consisting of zero and $b^{-j}e_i$ for $j\ge1$ on every coordinate axis. Each nonzero row has infinite image. At any resolution at most $1/2$, fewer than $d$ summands miss the all-halves target. To bound the exponent with $d$ summands, take $\ell\ge2$, $\varepsilon=1/(2b^\ell)$ and $R=\lfloor b^\ell/2\rfloor$. Among length-$R$ base-$b$ words ending in zero, at least half avoid $\ell$ consecutive copies of $b-1$, by the union bound $R b^{-\ell}\le1/2$. Concatenation preserves avoidance. For $M=b^{Rt}$, $t\ge1$, the interval $[0,M)$ therefore contains at least $M/(2b)^t$ such multipliers, allowing leading zeros.

Each $\{m/b^j\}$ avoids the last base-$b$ cell of depth $\ell$, including for $j>Rt$ by zero padding. To cover the target with every coordinate at the midpoint of that cell requires exactly one axis term per coordinate, since zero is at distance $\varepsilon$. This is impossible. Consequently

~~~math
p_{[0,M)}\ge M^{-\log_b(2b)/R}.
~~~

One can discard zero and shift to $[1,M]$ at a loss of at most $1/M$. Thus no uniform exponent bounded away from zero as resolution shrinks is possible. The optimal dependence on dimension and resolution remains **Open**.

## 3. An unconditional quartic observation window

**Paper proof.** Let $\alpha=2^{1/4}>0$ and $X=(\alpha,\alpha^2,\alpha^3)$. Use $d=3$ in §1. For $q\ge1$ and any test row $h$,

~~~math
\|qh\cdot X\|\ge ((12L+1)q)^{-3}.
~~~

Take the nearest integer $p$ and $F(T)=-p+q\sum_{j=1}^3 h_jT^j$. The polynomial $T^4-2$ is irreducible by Eisenstein at 2 (in a monic integral factorization both nonconstant factors reduce to powers of $T$ modulo 2, forcing 4 to divide the constant). Thus the product of $F$ at its four roots is nonzero. For coefficients $u,v,w,z$ in increasing order, pairing opposite roots gives the integer

~~~math
(u^2+2w^2-4vz)^2-2(2uw-v^2-2z^2)^2 .
~~~

All three positive powers through degree three of any root have modulus below two. Hence $|p|\le6Lq+1/2$, and each other factor has modulus at most $(12L+1)q$. This proves the claim.

For integral $a\ge0,n\ge2$ take $Q=b^a(b^{n-1}-1)$. The **single observed set** of $mb^iX$ for $a\le i<a+n$ has failure fraction at most

~~~math
\tau^{-2}\left(\frac1n+\frac{((12L+1)Q)^3}{2M}\right).
~~~

Indeed use the square test of §1 directly with $q=b^i-b^j$ over the actual shifts. For $0<\eta<1$, take $n\ge2/(\eta\tau^2)$ and $M\ge ((12L+1)Q)^3/(\eta\tau^2)$, giving failure fraction at most $\eta$. In this bound delaying the window by $a$ multiplies the multiplier threshold by $b^{3a}$. These are sufficient horizons and make no recurrence claim. Rescaling $X$ by $b^{-s}$ preserves independence but through any fixed time $T$ for $|m|\le C$ every coordinate is within $2Cb^{T-s}$ of zero. This retains the [BA-327 obstruction](../../../docs/atlas/barriers.toml) to discarding the arithmetic input.

**Finite certificate.** For $b=2$, $\varepsilon=7/16$ the values are $L=4$, $A=25/32$, $W=3111/32$, $\tau=25/6222$. With $a=5$, $n=524288$ and $M=n(49Q)^3$ the upper bound is $29034963/163840000<1/4$. The checker verifies this 1,572,912-bit threshold and uses separate fourth-root brackets for each power on all 728 rows and 45 shift pairs in the first ten observations. It does not enumerate the full window or multiplier interval.

## 4. Recovering an initialized Stoneham numerator from light blocks

Here $L_i$ denotes a section length. Take the actual number $\alpha_{2,3}=\sum_{i\ge1}1/(3^iQ_i)$ and the [GF-606 cuts and weights](../../phase82/Joint/README.md#d3-outer-pair-defects-in-the-actual-ternary-stoneham-orbit)

~~~math
Q_i=2^{3^i},\quad r_i=\lfloor\log_3(3^iQ_i)\rfloor,\quad L_i=r_{i+1}-r_i,
\qquad A_1=1,\quad A_{i+1}=1+3Q_i^2 A_i .
~~~

The partial sum is $A_i/(3^iQ_i)$. Start the section at the centered representative $y_{i,0}$ of $R_i=3^{r_i-i}A_i\bmod Q_i$. Center $3y_{i,j}$ modulo $Q_i$ to obtain $y_{i,j+1}=3y_{i,j}-c_{i,j}Q_i$. All remainders are odd, so there are no half ties. Put $W_i=\sum_{j<L_i}|c_{i,j}|$ with digits in $\{-1,0,1\}$. In particular the transition is

~~~math
y_{i+1,0}=Q_i^2 y_{i,L_i}+3^{r_{i+1}-i-1}-z_i Q_{i+1},\qquad z_i\in\{0,1\}.
~~~

Indeed $Q_{i+1}=Q_i^3$ and the added term divided by $Q_{i+1}$ lies in $(1/3,1]$. This carry centers a remainder. It need not equal a carry in ordinary ternary digit concatenation.

Let $D_+(N)$ count pairs outside 00 and 22 at starts $0\le j<N$ in the true greedy ternary expansion, with one lookahead digit. By GF-606, $\liminf D_+(N)/N>0$ is equivalent to some $H\ge1,\theta>0$ such that every sufficiently late run of $H$ sections contains $W_i>\theta L_i$. To recall why the initialized cuts matter, the sum of squared normalized remainders on each complete section lies between $W_i/36$ and $W_i/4+1/8$. A nonzero digit costs at least $1/36$, and summing $3|y_j|\le Q_i|c_j|+|y_{j+1}|$ gives the upper bound. The partial-sum phases differ from the true phases in total circle distance by less than one per section, even if clipped, by summing the positive tail bound $2\cdot3^j/(3^{i+1}Q_{i+1})$ over absolute starts. Use the [GF-602 finite cosine comparison](../../phase81/Joint/README.md#a-finite-conversion-with-an-endpoint-term) and the quadratic bounds for cosine loss. The preceding $H$ complete sections each have length comparable to the current prefix for fixed $H$, since $r_{i+1}/r_i\to3$. Conversely arbitrarily long runs with all means arbitrarily small give vanishing normalized energy along their right endpoints. Thus a bounded-gap weight estimate concerns the outer family only.

### An inverse test across several complete sections

**Paper proof.** Fix $k\ge3$, run length $H\ge1$ and integer caps $0\le C_i\le L_i$ for $k\le i<k+H$. Write

~~~math
G=Q_{k-1}/8,\quad s=\lceil\log_3 G\rceil,\quad T=3^s,\qquad
v_*=\frac{(A_{k-1}\bmod Q_{k-1})-1}{8}.
~~~

The prescribed $v_*$ is integral by the initialized updates. The following lists encode a necessary condition on **that** integer. They can be computed without knowing it. For the algebra of decoding only, write a possible antecedent as $1+8v$ modulo $Q_{k-1}$ with $0\le v<G$. Let $A^0$ follow the same updates starting at $A^0_{k-1}=1$. At level $i$ and offset $a$ with $a+s\le L_i$, set

~~~math
N=Q_i,\quad U=N/G,\quad
f=3^{r_i+a-i} A^0_i\bmod N,\qquad
\gamma=3^{r_i+a-k+1}\bmod G .
~~~

The centered block start $y$ satisfies $y\equiv f+U\gamma v\pmod N$. Indeed differences in the numerator telescope under multiplication by $3Q_j^2=3Q_{j+1}/Q_j$. This includes every intervening update. Since $\gamma$ is odd it is invertible modulo $G$.

A balanced word of length $s$ has signed integer code $C=\sum_{j<s} c_{i,a+j}3^{s-1-j}$. Telescoping gives $|Ty-NC|<N/2$. Conversely the nearest integer to $Ty/N$ has exactly this code, since successive reduction modulo three uniquely recovers the digits, including padded zeros. For any proposed word form

~~~math
D=NC-Tf,\qquad h=\left\lfloor\frac{D}{TU}+\frac12\right\rfloor .
~~~

Reject unless $2|D-hTU|<N$. Otherwise the word recovers the unique residue

~~~math
v=h\gamma^{-1}\bmod G .
~~~

In fact $TU>N$ since $G$ is a nontrivial power of two and $T$ the next power of three. Thus at most one $h$ can work. Conversely $y=f+Uh$ is automatically centered since $|C|\le(T-1)/2$ and $|Ty-NC|<N/2$. Its residue gives precisely this antecedent and its orbit produces the proposed word. This is an exact inverse, including words of negative code.

Use disjoint offsets $a=0,s,\ldots,(t_i-1)s$ with

~~~math
t_i=\lfloor L_i/s\rfloor,\qquad
w_i=\lfloor C_i/t_i\rfloor,\qquad
p_i=t_i-\lfloor C_i/(w_i+1)\rfloor .
~~~

Here $t_i\ge1$ since $L_i>2\log_3 Q_i$ and $i\ge k$. At each offset decode all words of weight at most $w_i$. Put $v$ in $\mathcal L_i$ if recovered at at least $p_i\ge1$ distinct offsets. Whenever $W_i\le C_i$, at most $\lfloor C_i/(w_i+1)\rfloor$ blocks can exceed $w_i$, even after ignoring the leftover suffix. Hence

~~~math
\left(\forall i\in[k,k+H),\ W_i\le C_i\right)
\quad\Longrightarrow\quad v_*\in\bigcap_{i=k}^{k+H-1}\mathcal L_i .
~~~

This implication uses one common antecedent. Resetting the grid at each section would lose the required coupling. For an exact decision, intersect, require equality to $v_*$, then recompute all complete weights for that survivor, including ignored suffixes. No probability assumption occurs.

### Size bound and the remaining arithmetic step

**Paper proof.** At caps $C_i=\lfloor L_i/64\rfloor$ one has $w_i\le s/32$ because $L_i<(t_i+1)s$. Counting recoveries gives

~~~math
|\mathcal L_i|\le\frac{t_i}{p_i}\sum_{j\le w_i}{s\choose j}2^j
\le\frac{t_i}{p_i}\,16^{s/32}(9/8)^s
<\frac{t_i}{p_i}\,3^{s/4}.
~~~

Use the generating function at $1/16$ and $16\cdot9^{32}<3^8\cdot8^{32}$. For $i=k$, $s=L_k/6+O(1)$ and $t_k$ stays bounded. Dividing by $G>3^{s-1}$ gives an exceptional fraction $O(3^{-L_k/8})$ on the last-update grid. This strengthens the GF-606 counting bound even for the event $W_k\le L_k/64$, which includes energy at most $L_k/2304$. Decoding a short block reduces the number of sparse words to count. No product of successive exceptional fractions is justified.

**Conditional, first missing lemma.** For the two-level test it would suffice to prove that for all sufficiently large $k$,

~~~math
v_*\notin\mathcal L_k\cap\mathcal L_{k+1}
\qquad (C_i=\lfloor L_i/64\rfloor).
~~~

This would give positive lower outer-defect density with gap two in the weight criterion. A weaker sufficient exclusion allows survivors but forces at least one full weight above its cap for the prescribed survivor. Even that is **Open**. The inverse formulas identify the modular inequalities to exclude with the actual $A_{k-1}$ fixed. A singleton on every grid could contain $v_*$. Neither the size bound nor the clipped free-start controls in BA-327 settle these inequalities. Failure of this particular test would leave other caps and gaps available.

### Finite evidence and controls

**Finite certificate.** The [checker](check.py) constructs $A_i$ from 1, compares with direct rational partial sums and checks the centered carries, full balanced codes and energies. The nine complete weights are 3, 8, 22, 71, 210, 631, 1865, 5543 and 16632. Across these levels the minimum of the largest weight ratio per run is $8/13$ for gap two, $22/35$ for gap three and $631/921$ for gap four.

At starts $k=3,4,5,6$ and gap two the checker inverts the **actual** word at every tested offset, then independently builds both sparse lists. Every individual list is empty at the stated caps. For example, at $k=6$ the grid has $2^{240}$ candidates. Width 152 gives six blocks followed by eighteen in the next section. A low pair would require weight at most two at two and four offsets respectively. The inverse test exhausts just $1+2s+4\binom{s}{2}$ words per offset. At $k=3$ all inverse lists are also compared to direct enumeration. Relaxing the two caps to the observed 22 and 71 keeps the initialized $v_*=24$ and all 64 candidates in the intersection. Only 15 meet both full caps. Thus list membership alone is insufficient.

[BC-49](../../../docs/benchmarks/classical-constants.toml) concerns binary normality. [BF-01](../../../docs/benchmarks/arithmetic-families.toml) concerns the construction radix. [EOP-01](../../../docs/benchmarks/open-problems.toml) remains **Open** in base three. The middle pair estimate, strict discrepancy by the two-family test and ternary normality do not follow. The initialized square-root recurrence remains paused under GF-592 and BA-312.

## Replay and scope

The checker uses integers and exact fractions, with explicit failures retained under optimization. In addition to the arithmetic cases it checks Fourier masses, integer and noninteger logarithmic cutoffs, signed product expansions, shifted quarter-period means, the collision with a larger digit alphabet and a binary missing-cell example. The latter has 108 allowed eight-bit blocks and 11664 two-block failures. These are finite checks of the indicated instances. The general estimates are paper proofs. No Lean or new external theorem is claimed. The read-only arithmetic engine catalogue reported a missing data root and no databases, so catalogue coverage is unknown. Cross-model review is not independent human peer review.

Replay the LF files in a private temporary directory on Hail via SSH with batch mode and exit cleanup.

~~~sh
python3 -I -B check.py >plain
python3 -I -B -O check.py >optimized
cmp plain optimized
cmp plain expected_output.txt
cmp optimized expected_output.txt
~~~
