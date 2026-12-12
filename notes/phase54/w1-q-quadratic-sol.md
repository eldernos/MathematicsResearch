# Phase 54 W1-Q — Quadratic digits and convolution bounds

1. **Quantified goal.** Raise the mass-squared infimum $\beta_2$ for positive convolution squares dominating Lebesgue measure on $[0,1]$. Under binary saturation, constrain the columns between a fixed multiplicity and the square-root scale. On the balanced-ternary orbits of √2 and φ, seek infinitely many successive nonzero digits of equal sign.
2. **Strongest prior result.** Phase 52 certified $\beta_2>2297/2000$ and supplied a seven-row Lean certificate at $111/100$. Phase 53 forced $\Lambda(N)\gg N^{3/5-\epsilon}$ infinitely often under saturation and proved upper bounds for binary and ternary repetition-based countermodels.
3. **First missing implication.** The old residual estimate fails in specific octants near $d=149/1000$. The binary prefix norm has to constrain genuine overlapping pairs locally. A ternary congruence has to force repeated occurrence of the equal-sign class along a specified orbit.
4. **Proposed new input.** Use a pointwise convexity bound on the residual measure, together with the joint range of the sum and the absolute difference of a pair. Apply the endpoint packing estimate at moving binary thresholds and read the distance and sign of successive nonzero ternary digits from the normalized quadratic norm.
5. **Closest counterexample.** The truncated Abel density has squared mass $4/\pi$. True split bits have density-one ordinary columns and linear defect. The BA-237 synthetic pulses have square-root absolute defect and fail genuine reflection tests. BA-245 supplies aperiodic alternating-sign tails.
6. **Smallest worthwhile success.** Reproduce all four pinned Phase 52 margins and prove strictness at $5743/5000$. Clear $23/20$ with an exhaustive rational certificate and give a compact Lean handoff above $57/50$. Establish a new conditional binary constraint or a sharp ternary norm barrier.

Base revision `7e0812e972c416fdc47b9e98d7b6292c8d66d113`. The requested Phase 53 file `w1-q-binary-conv-sol.md` is absent. The corresponding lane is [Phase 53 W1-Q](../phase53/w1-q-sqrt2-phi-sol.md), read with the [Phase 53 convolution and ternary exchange](../phase53/w2-ex-q-conv-ternary-sonnet.md) and the [Phase 52 sector proof](../phase52/w2-ex-q-sectors-degree-d-sol.md). This is self-review. Cross-model and self-review are not independent human peer review.

## 1. Strict sector bounds

**Paper proof with Finite certificate.** Let $\sigma$ be Lebesgue measure restricted to $[0,1]$, and let $\beta_2$ be the infimum of $\mu([0,1])^2$ over positive finite Borel measures on $[0,1]$ satisfying $\mu*\mu\ge\sigma$. The verifier below certifies

$$
\beta_2>\frac{1163}{1000}
$$

and independently certifies the stronger threshold $\beta_2>5743/5000$ from the unchanged Phase 52 85-row family. The separate compact certificate gives $\beta_2>2283/2000$.

### The Phase 52 calibration

For $\nu=\mu*\mu=\sigma+\rho$ put $\delta=\rho([0,2])$. The row tests assume the closed condition $\delta\le d$. If $A=a(1+d)$ is the contribution of the difference envelope, $J$ the constant from the mode bounds, and $R=d\max(0,\sup V)$ the residual contribution, each row bounds a nonnegative expression above by $A+J+R$. The [Phase 54 verifier](../../scripts/phase54_w1_q_sol.py) reads just the literal row data from the hash-pinned [Phase 52 verifier](../../scripts/phase52_w2_ex_q_sol.py). It reconstructs the quadratic bounds for all 85 rows, including upper secants and half-plane projections for even modes, centered lower projections for other modes, and positive quadratic tangents for non-even modes.

- At $d=297/2000$ the worst bound is $-1302\cdot10^{-6}$.
- At $d=743/5000$ the worst bound is $-880\cdot10^{-6}$.
- At $d=149/1000$ the $(2,3,2)$ bound is $+436\cdot10^{-6}$ and the $(2,2,3,3)$ bound is $+808\cdot10^{-6}$.
- At $d=3/20$ the $(2,2,2,3)$ bound is $+323\cdot10^{-6}$, the $(2,3,2)$ bound is $+4658\cdot10^{-6}$, and the $(2,2,3,3)$ bound is $+5027\cdot10^{-6}$.

The positive bounds identify failed certificate rows. From $743/5000$ to $149/1000$, the $(2,2,3,3)$ upper bound rises by about 1688 millionths. The individual ceiling-rounded contributions change by $401$ millionths in $A$, $147$ in $J$, and $1140$ in $R$. On $(2,3,2)$ the corresponding ceiling-rounded increases are $401$, $207$, and $1082$ (total $+1689$ millionths). The common residual envelope consumes most of the slack while the large terms nearly cancel. Refining the angular sectors reduces the even-mode secant loss. The pointwise estimate below also reduces the positive non-even mode envelopes before they are added.

### The stronger row inequality

Write $\widehat\lambda(f)=\int e^{i\pi ft}\,d\lambda(t)$ and let $\widetilde\mu$ be the reflection of $\mu$. For each mode, $\int \cos(\pi fu)\,d(\mu*\widetilde\mu)(u)=|\widehat\nu(f)|$. A row has a cosine polynomial $w$ on the difference side, with positive terms for upper estimates, negative terms for lower estimates, and zero coefficient for a half-plane multiplier. Its upper expression has the form

$$
\int w(u)\,d(\mu*\widetilde\mu)(u)\le J+\int V(t)\,d\rho(t).
$$

For positive non-even modes put $z=\widehat\sigma(f)$ and $s=|z|$. The new upper estimate is

$$
|\widehat\nu(f)|
\le s+\int\frac{|z+d e^{i\pi ft}|-s}{d}\,d\rho(t).
\tag{1}
$$

Indeed $z+\widehat\rho(f)$ is the average of $z$ with weight $1-\delta/d$ and the values $z+d e^{i\pi ft}$ against $\rho/d$. The triangle inequality gives (1). At a point in the residual, the older tangent bounds the norm by $s+d\cos(\pi ft-\arg z)+d^2/(2s)$. This is the tangent to the square root at $s^2$, so (1) gives a pointwise improvement before integration. The new rows also use lower projections with angles in multiples of $\pi/16$ around $\arg z$ and locally narrower even-mode sectors.

For $x,y\in[0,1]$ and $t=x+y$ we have $|x-y|\le\min(t,2-t)$. Choose any integer shell count $H$. Let $a_j$ bound $-w$ above on $[0,j/H]$ for $1\le j\le H$, and let $a(t)=a_j$ when $\min(t,2-t)$ belongs to the $j$th shell. Then $w(x-y)+a(x+y)\ge0$. Either adjacent shell bound may be used at a common endpoint, and the verifier includes both in the upper estimate. Integration yields the row inequality

$$
0\le \int w\,d(\mu*\widetilde\mu)+\int a\,d\nu
\le J+\frac1H\sum_{j=1}^H a_j
    +d\max\bigl(0,\sup_{0\le t\le 2}[V(t)+a(t)]\bigr).
\tag{2}
$$

Here $a_j$ may be signed. The term $\max(0,\cdot)$ covers every $\delta\in[0,d]$. The compact rows use $H=1$ and purely trigonometric envelopes. The stronger rows use $H=8$. Each legacy row retained in the hybrid uses its original envelope with $a\ge0$. At $d=163/1000$ the hybrid has 139 rows through four modes, with 44 retained and 95 new. Its worst upper enclosure is $-151$ millionths. In that critical sector, substituting quadratic tangents for the Jensen terms with all weights and sectors fixed raises the upper enclosure to $+64588$ millionths.

### Uniform rational verification and compactness

The verifier encloses $\pi$ by Machin's identity and alternating arctangent bounds. After folding to $[0,\pi/2]$ it computes the degree-22 Taylor polynomial for cosine with fixed-point scale $10^{12}$. The initial argument error is at most $2\cdot10^{-12}$, the Taylor remainder is below $10^{-12}$, and after the first recurrence step the multiplication factor is bounded by $(8/5)^2/12<1/4$. The total error is bounded by $100\cdot10^{-12}$, including the floors in the recurrence. Grouping in sine and cosine coordinates includes phase, interval-width and coefficient-rounding errors. For a mode of frequency $f=F/4$ and unit amplitude, the chord error on a grid interval of length $1/1024$ is at most $10F^2/(128\cdot1024^2)$ by the second derivative bound.

For a Jensen term, write $z=s e^{i\theta}$. Use a lower endpoint $s_-$ and a rational upper endpoint for $|s_-+d e^{i(\pi ft-\theta)}|$, obtained from the upper cosine and integer square root. Add $s_+-s_-$ to bound the true norm, and use $s_-$ in the subtracted term. To pass between mesh points, interpolate the complex exponential first. Its departure from its chord is bounded by $(\pi f)^2/(8\cdot1024^2)$ by integrating the norm of its second derivative against the linear interpolation error kernel. Convexity bounds the norm along the complex chord by the linear interpolation of its endpoint norms. This gives the same interpolation enclosure for the normalized Jensen term and remains valid at a zero of the norm.

Every angular endpoint is an integer multiple of $\pi/32$. To prove coverage, the checker partitions each phase circle into 64 elementary arcs and exhausts the prefix tree of the membership patterns of these arcs. Each open product cell has exactly one row. Each boundary ray is contained in an adjacent closed sector, and a zero Fourier coefficient belongs to any of its sectors. Thus every row is valid uniformly over its closed sector, every admissible $\rho$ with $\delta\le d$ triggers a row, and no angular gap or point-sampling assumption remains.

The Abel density $dt/\sqrt{\pi t}$ on $(0,1]$ is feasible by the beta integral and has squared mass $4/\pi$. A minimizing sequence is bounded, so positive measures on the compact interval have a weakly convergent subsequence. To pass the convolution squares to a weak limit on $[0,2]$, approximate each test $h(x+y)$ uniformly by finite sums of products of continuous functions on $[0,1]$. Positivity of $\mu*\mu-\sigma$ is closed under nonnegative continuous tests, and the constant function $1$ detects total mass. Hence there is a minimizer, and excluding the *closed* hypothesis $\mu([0,1])^2\le1+d$ proves $\beta_2>1+d$.

### Consequences

**Paper proof, with External input Ridout for binary digits.** The Phase 51 monic quadratic interval theorem gives $\kappa=2$ for the support of either binary digit of √2 or φ, with an $o(N)$ interval error uniform through scale $N$. Scale the support by $i\mapsto i/N$ with an atom of weight $1/\sqrt{2N}$ at each occupied place. Along a sequence realizing a finite liminf, take a weak limit. The interval inequality, the closed-interval weak-limit bound, and approximation within open sets give convolution domination by $\sigma$. Thus $\liminf C_d(N;x)/\sqrt N\ge\sqrt{2\beta_2}$ for every stated $x,d$. The calibration gives $\sqrt{5743/2500}$ as a strict lower threshold, and the stronger result gives $\sqrt{1163/500}>1.52512$. Here the precise use of Ridout is finiteness of $|x-p/q|<q^{-1-\epsilon}$ for dyadic denominators and fixed $\epsilon>0$. The factor $|q|_2=q^{-1}$ in its local-factor formulation gives this form, which rules out multiplicatively large support gaps. [Phase 51 interval theorem](../phase51/w1-a2-quadratics-words-deg-astra.md) · [Phase 51 transfer, §3](../phase51/w2-exchange-quadratics-degree-d-astra.md#3-from-interval-domination-to-quadratic-departures-and-binary-digits) · [Ridout (1957)](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/S0025579300001182) · [Kaneko, §2, (2.2)](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1874-08.pdf#page=2)

**Paper proof with Finite certificate, unrestricted nonnegative additive 2-bases.** For a $k$-element basis covering $[0,n]$, set $N=n+1$, discard elements above $n$, and put an atom of weight $1/\sqrt{2N}$ at $(a+1/4)/N$ for each retained element $a$. Each midpoint $(j+1/2)/N$ gets at least $1/N$ in the convolution unless only a diagonal represents $j$. At most $k$ midpoints are exceptional. On a subsequence with $n/k^2\to\tau>0$, add at most $k/(2N)=o(1)$ nonnegative mass $\eta_N$ on the convolution side ($\nu_N=\mu_N*\mu_N+\eta_N$) at those diagonal midpoints, and pass to a weak limit. Its squared mass is at most $1/(2\tau)$, and its convolution dominates $\sigma$. Consequently

$$
\limsup_{k\to\infty}\frac{n_2(k)}{k^2}
\le\frac1{2\beta_2}<\frac{500}{1163}<\frac{43}{100}.
$$

There are at most $k(k+1)/2$ distinct sums, so $\tau$ is finite. The case $\tau=0$ is immediate. At the calibration threshold alone the strict upper bound is $2500/5743$. [Phase 52 finite-basis transfer, §3](../phase52/w2-ex-q-sectors-degree-d-sol.md#3-transfer-to-finite-additive-bases)

## 2. Binary saturation at the endpoint exponent

**Conditional, Paper proof.** Let $E\subset\mathbb N_{\ge1}$ be a genuine support, $S(N)=|E\cap[1,N]|$, $r_j=\#\{(i,k)\in E^2:i+k=j\}$, and $\Lambda(N)=\sum_{j\le N}|r_j-2|$. Assume $\Lambda(N)=o(N)$. Put $D_N=\max_{h\ge1}\#\{i:i,i+h\in E\cap[1,N]\}$ and $m_N=16\sqrt{D_N\sqrt N}$. For every fixed $K\ge2$ there are infinitely many $N$ with

$$
\sum_{\substack{j\le N\\K<r_j<m_N}}(r_j-2)^2\ge\frac25N,
\qquad
\#\{j\le N:K<r_j<m_N\}\ge\frac{\sqrt N}{640D_N}.
\tag{3}
$$

In particular $m_N=o(\sqrt N)$ and, on these cuts,

$$
\Lambda(2N)\ge (40\sqrt3)^{-4/5} N^{3/5}.
\tag{4}
$$

The preceding Phase 53 proof used $m_N=\sqrt N(D_N/\sqrt N)^a$ with $a<1/2$ to make its packing error vanish. At $a=1/2$ a fixed large multiplier makes that error smaller than the energy gap.

For completeness, saturation gives the Abel profile without an extra hypothesis. For $F(t)=\sum_{i\in E}t^i$, summation by parts gives $F(t)^2\sim2/(1-t)$ since $\sum_{j\le N}|r_j-2|=o(N)$. For integers $k\ge0$ the measures $N^{-1/2}\sum_{i\in E} e^{-i/N}\delta_{e^{-i/N}}$ on $[0,1]$ therefore have $k$th moment tending to $\sqrt{2/(k+1)}$. These are the moments of the pushforward under $t\mapsto e^{-t}$ of $\sqrt{2/\pi}\,e^{-t}t^{-1/2}dt$ on $(0,\infty)$. Polynomial approximation and bounded mass give weak convergence. Testing with $x^{-1}\mathbf1_{[e^{-1},1]}(x)$, whose only internal jump is at a limit measure null point, gives $S(N)\sim c\sqrt N$ with $c=\sqrt{8/\pi}$.

The squared-tail input follows from Parseval. On $|z|=t$, the normalized $L^1$ norm of $F(z)^2$ is $F(t^2)$, while that of $2z/(1-z)$ is $O(\log(1/(1-t)))$. The reverse triangle inequality followed by $\|\cdot\|_2\ge\|\cdot\|_1$ gives $\liminf_{s\uparrow1}(1-s)\sum_{j\ge1}(r_j-2)^2s^j\ge2$. Summation by parts gives a partial-sum limsup of at least $2$. Terms with $r_j\le K$ contribute $o(N)$ to the square sum because their squares are bounded by $\max(2,K-2)|r_j-2|$. Thus there are infinitely many cuts with squared tail above $K$ at least $19N/10$.

For a fixed shift $h$, distinct members $i,j$ of $\{i:i,i+h\in E\cap[1,N]\}$ give different representations $\{i,j+h\}$ and $\{j,i+h\}$ of the same integer. There is at most one diagonal. The ordered pair $(i,j+h)$ records the choice injectively at that shift, so $D_N(D_N-1)\le3\Lambda(2N)$ and $D_N\le3\sqrt{\Lambda(2N)}$ once the defect is at least one. The fibers $F_s=\{i\in E:s-i\in E\}$ for $s\le N$ have $|F_s\cap F_t|\le D_N$ when $s\ne t$, by reflection across $s$. For any $M$ centers with $r_s\ge m$, Bonferroni gives $Mm\le S(N)+\binom M2D_N$. Taking $M=\lceil3S(N)/m\rceil$ shows there are fewer than $3S(N)/m$ such centers when $4m^2>9S(N)D_N$. Apply this at $m=m_N$. For large $N$ the sum of these multiplicities divided by $\sqrt N$ is at most

$$
c+o(1)+\frac{9(c+o(1))^2}{512}<\frac{17}{10}.
$$

The individual bound $r_s\le1+2(S(s-1)-S(\lfloor s/2\rfloor))$ gives a uniform maximum divided by $\sqrt N$ at most $(2-\sqrt2)c+o(1)<1$. For nonnegative entries with total at most $17/10$ and maximum at most $1$, convexity gives a squared sum of at most $1+(7/10)^2<3/2$. Subtracting the high-column energy from $19N/10$ proves the first inequality in (3). Each intermediate square is at most $m_N^2$, giving the count. Their absolute defect is at least $(2/5)N/m_N$. The bound on $D_N$ then gives (4).

### The norm at pairs of cuts

**Paper proof.** Let $a_i=\mathbf1_E(i)$ give the binary expansion of $y\in[0,1)$, using the terminating expansion at dyadics, and let $P(X)=X^2+BX+C$. For $m<n\le2m$ set $p=\lfloor2^my\rfloor$, $q=\lfloor2^ny\rfloor-2^{n-m}p$, and $Q_m=p^2+B2^mp+C2^{2m}$. Define $F_j^{(u)}=\{i\in E\cap[1,u]:j-i\in E\cap[1,u]\}$ and

$$
L_{m,n}=\sum_{j=n+1}^{2m}2^{2m-j}|F_j^{(m)}|,
\qquad
X_{m,n}=\sum_{j=m+1}^{n}2^{n-j}
                 |(F_j^{(n)}\setminus F_j^{(m)})\cap[1,m]|.
$$

Every new representation up to $n$ uses exactly one index above $m$. The increase in the size of each fiber is twice its number of old endpoints paired with a new endpoint. Unrolling $T_0^*=-C$, $T_j^*=2T_{j-1}^*-r_j-Ba_j$ and splitting the true product at $m$ gives

$$
2^{2m-n}\bigl(T_n^*+Bq+2X_{m,n}\bigr)=-Q_m+L_{m,n}.
\tag{5}
$$

The old-old weighted sum through $n$ is $(p^2-L_{m,n})/2^{2m-n}$. At $n=2m$ this gives the Phase 53 norm identity. More generally, the integer low part $L_{m,n}$ and the exact increase of the *same* reflection fibers are needed at the two cuts. The analytic tail $U_n=\sum_{h\ge1}(r_{n+h}+Ba_{n+h})2^{-h}$ satisfies $T_n^*-U_n=-2^n P(y)$. For a root, this gives the clean-cut constraint $r_{n+h}\le(2+\max(0,-B))2^h$ whenever $T_n^*=2$. Indeed all other convolution terms are nonnegative and the entire linear tail is at least $-\max(0,-B)$.

**Conditional, arithmetic consequence of (3).** For $K\ge24$ in any of the four quadratic orientations of √2 and φ, each intermediate center in (3) has an even preceding cut $2k$ at distance one or two where $T_{2k}^*>2$. To see this, the single term $r_j2^{-(j-2k)}$ exceeds $6$, and $|B|\le4$. At most two centers use a given even cut. Thus on the same good $N$ at least $\sqrt N/(1280D_N)$ distinct even cuts obey the genuine norm inequality

$$
Q_k+Bq_k+2X_{k,2k}<-2,
$$

where $q_k=\lfloor2^{2k}y\rfloor-2^k\lfloor2^ky\rfloor$. This locates norm deviations within one or two positions of intermediate columns. A uniform arithmetic upper bound on the number or weight of these deviations that would contradict (3) is **Open**. Equations (3)–(5) leave both a defect exponent above $3/5$ and strictness of the binary limsup $\sqrt{8/\pi}$ open.

**Controls.** True split bits satisfy (5) as an algebraic identity (so the 36 verifier checks of (5) test implementation consistency rather than discriminating models, while the carry-magnitude, synthetic-carry, and fiber-size assertions discriminate; the even-cut localization above is a paper argument not separately exercised on finite data). At $N=4^j-1$, the cross pairs and the even-position side alone contribute at least $3(2^j-1)^2$ to the ordered mass through $N$, so their $\Lambda(N)$ has linear-size surplus on those cuts. Their binary value is at least $3/4$, outside the four polynomial roots. BA-237 passes the affine recurrence with its synthetic columns; its synthetic pulse multiplicity of $126$ in the test annulus is inherited from the Phase 53 verifier, whereas the same reflection fiber of its genuine scheduled support has size $4$ in all four orientations (checked here). The scheduled supports fail the synthetic clean carry at $128$ when (5) is evaluated with genuine products. The verifier checks (5) at $m=64$ and $n=65,96,128$ for each of the four root, split-bit and BA-237 cases. [Phase 53 norm and controls](../phase53/w1-q-sqrt2-phi-sol.md#4-discriminating-tests-and-the-binary-polynomial)

## 3. Balanced ternary and sharp modulus precision

**Paper proof.** Let $A_n$ be the nearest integer to $3^n x$, $t_n=A_n-3A_{n-1}$, and $Q_n=A_n^2+B3^n A_n+C3^{2n}$ for the actual quadratic. If $i<j\le n$ are the last two nonzero fractional digits through $n$, put $v=n-j$, $g=j-i$, and $U=Q_n/3^{2v}$. Writing $A_n=3^v a$ gives

$$
a\equiv t_j+3^g t_i\pmod{3^{g+1}},
\qquad
U\equiv a^2\equiv1+2t_it_j3^g\pmod{3^{g+1}}.
\tag{6}
$$

The linear norm contribution is divisible by $3^{n-v}=3^{j}$, and $j\ge g+1$ since $i\ge1$. The constant contribution has at least twice that valuation bound. Thus $v_3(Q_n)=2v$ and $v_3(U-1)=g$. The residue of $(U-1)/3^g$ modulo 3 is $2$ for equal signs and $1$ for opposite signs. The proof works for any integer polynomial coefficients $B,C$ in the same monic norm expression.

The precision is sharp. For a gap $g$ the two possible sign relations both give $U\equiv1\pmod{3^g}$. The prefixes whose scaled units are $a=3^g+1$ and $a=3^g-1$ realize the two extensions, so no function of the unit modulo $3^g$ can distinguish these relations in general. In particular modulo 9 detects neighboring equal signs and is blind to a gap of two or more. For $\varphi$, $Q_n$ is odd for every integer $A_n$ since $3^n$ is odd. For √2 its parity is the parity of $A_n$. These parity relations and the polynomial norm recurrences hold for every digit prefix, including arbitrary continuations of a true prefix by an alternating BA-245-type tail. The BA-245 test satisfies (6) with the opposite-sign class throughout its alternating continuation. An input selecting the infinitely recurring leading sign class for the actual nearest-integer orbit is still needed.

**Finite certificate.** For √2 the first successive equal-sign nonzero digits are positions $(1,2)$, both $+1$. For φ they are $(1,3)$, both $-1$. The verifier checks 512 true fractional digits in each orbit by integer-square-root bracketing. It tests (6) on 340 true pairs for √2 and 355 for φ. It also checks 249 pairs per polynomial after continuing the verified prefix by an alternating BA-245-type word and checks the precision witnesses for gaps 1 through 12. Infinite recurrence of the equal-sign class, equivalently infinitely many ordinary ternary digit $1$ occurrences by the Gray rule, is **Open**. [Phase 53 Gray rule and BA-245 model](../phase53/w2-ex-q-conv-ternary-sonnet.md#27-where-aperiodic-alternating-models-survive)

## 4. Evidence and replay

The bounds in §1 are **Paper proof** with **Finite certificate** and **External input** in the binary digit transfer only. The 18-row compact certificate is a **compact certificate for a future Lean extension** (not drop-in compatible with the existing 7-row quadrant theorem `atomic_approx_dominating_111`). The 18 rows cover octants and paired neighboring octants through three modes, with weights in multiples of $1/1000$, a single difference envelope, and purely trigonometric residuals. Its worst upper enclosure is $-321$ millionths.

The compact data also exclude squared mass $\le2283/2000$ under the approximate-domination hypothesis `hDom` of `atomic_approx_dominating_111`, as a **Paper proof with Finite certificate**. Set $\epsilon=10^{-6}$ and use $d'=283/2000+\epsilon$ in the rows. For the signed difference $\rho=\mu*\mu-\sigma$, the nonnegative test $1-\Re(\bar u e^{i\pi ft})$ for $|u|=1$ gives $|\widehat\rho(f)|\le\delta+\epsilon\le d'$. This bounds both the cap and the positive non-even tangent. The angular inequalities continue to apply directly to the relevant complex coefficients. Take $a=\sup_{[0,1]}(-w)$ and $M=\max(0,\sup_{[0,2]}(V+a))$. Test $M-a-V$ on $[0,2]$, extended outside by clamping. This gives $\int (V+a)\,d\rho\le\delta M+\epsilon\le d'M+\epsilon$. The amplitude and Lipschitz caps of $10^9$ hold because each compact row has at most 40 terms with quarter-frequency numerators at most 48 and residual weights at most 2. The verifier uses upper enclosures for $a$ and $M$ and adds the single $\epsilon$ to (2) at $d'$, giving $-318$ millionths. Porting these 18 rows to Lean requires five explicit extensions over [the existing Lean carrier theorem `atomic_approx_dominating_111`](../../NormalityChecker/ClassicalDigitObstructions.lean): (1) adding soundness lemmas for quadratic-tangent (14 terms) and half-plane (11 terms) row entries; (2) finer phase resolution $\pi/32$ (94 lower-projection angles are odd multiples of $\pi/16$); (3) three-mode non-quadrant octant/quarter sector selection replacing the hard-coded 2-mode quadrant index; (4) parameterizing the row count and threshold beyond `Fin 7` and `111/100`; and (5) upgrading the sampling mesh from `1/256` to `1/1024` (or tightening the interpolation bound, since the `1/256` and `1/512` error budgets turn the margin positive). There is no new **Kernel-verified** or **Lean-supported paper proof** claim in this lane. Sections 2–3 distinguish the asymptotic conditional arguments from the finite controls.

```text
python -I -B scripts/phase54_w1_q_sol.py
python -I -B -O scripts/phase54_w1_q_sol.py
```

The two commands ran on Windows AMD64 with CPython 3.13.13 and exited 0 with empty stderr. The script bytes stayed fixed. Both processes emitted the same 777 bytes of LF-only stdout. The embedded AST audit passes and checks the standard-library import allowlist, assertions, true division, inexact literals and numeric constructors. The Phase 52 file is read as AST data after checking its LF-normalized hash. In-memory SciPy HiGHS searches proposed the rational weights by sampling at 120 intervals per unit for the stronger rows and 64 for the compact search. All published margins use the verifier's exact $1/1024$ mesh and the continuous interval enclosures, including the compact rows compressed by merging neighboring angular cells.

- Verifier SHA-256 `8426bb69a2fb483481a89ba6c534ce6fb09b73c01744a5a074265e279a274c9c`.
- Raw stdout SHA-256 in both modes `d5ffa695da884127c3e970ef35c24ffa91d488bcd7b89a5a65498c36ddb1de65`.
- Phase 52 input SHA-256, LF-normalized, `678a3909a421fbeaf5421481ff74744437e0e241d7cfff1dffa43eb74002a45b`.
