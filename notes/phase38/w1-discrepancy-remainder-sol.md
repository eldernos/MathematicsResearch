# Phase 38 Wave I · Discrepancy and countable remainders

Fix an integer radix $b\ge2$. Write $Tt=bt\pmod 1$ on the circle, $\mu_N(t)=N^{-1}\sum_{n<N}\delta_{T^nt}$ for $N\ge1$, and $D_N(t)=\sup_I|\mu_N(t)(I)-|I||$ over half-open intervals of $[0,1)$. Allowing circular arcs gives the same supremum by complementation. Normality means $D_N(t)\to0$, equivalently uniform limiting frequencies of all digit words.

**Evidence.** The named SY-04, OP-05, CR-07 and Lambert declarations below are **Kernel-verified**. The new finite discrepancy and cyclotomic deductions from those declarations are **Lean-supported paper proof**. The remaining new theorems are **Paper proof**. The entropy characterization, rational-affine invariance, Rauzy's theorem, the deterministic-product example and the prime number theorem are **External input**. The Python replay is a **Finite certificate** for the specified rational instances. Transfer to binary normality of $\log 2$ by a moving CR-07 cutoff is **Conditional**. Binary normality of $\log 2$ and the exact entropy of any specified fixed complementary tail remain **Open**. Cross-model review is not independent human peer review.

## 1. E4 · Exact finite and moving discrepancy budgets

Define $\tau_N(z)=1-D_N(z)$. In **SY-04**, `sharp_translation` and `sharp_translation_isGreatest` give

$$
\max_x |D_N(x+z)-D_N(x)|=\tau_N(z),
$$

with $x=0$ attaining equality for every $N>0$. One useful evaluation of the cost is

$$
\tau_N(z)=\inf_I\bigl(|I|+\mu_N(z)(I^c)\bigr).
$$

Indeed complementation turns a deficit into an excess of the same magnitude. The infimum includes arcs missing some of the sample, with a penalty of $1/N$ per point missed with multiplicity. For example, at $b=2$, $N=6$, $z=1/64$, the minimum full covering length is $31/64$, while leaving out the last point gives cost at most $15/64+1/6<31/64$. In **OP-05**, `discDist` is $\tau_N(x-y)$ and `asymDist` is its upper limit. Their symmetry and triangle inequalities are kernel-verified. They also follow by writing $\tau_N(x-y)=\max_u|D_N(u+x)-D_N(u+y)|$ and using the triangle inequality before maximizing. The finite zero set for $N\ge2$ is $(b-1)(x-y)\in\mathbb Z$. The declaration `AdditionSpectrum.finite_necessity'` packages the same inequalities for $(\alpha,\beta,\gamma)=(D_N(x),D_N(y),D_N(x+y))$ as $\max(0,\alpha+\beta-1)\le\gamma\le1-|\alpha-\beta|$. Its separate realization theorem is asymptotic. [SY-04](../../NormalityChecker/SharpTranslation.lean#L343) · [OP-05](../../NormalityChecker/DiscrepancyGeometry.lean#L78) · [AdditionSpectrum](../../NormalityChecker/AdditionSpectrum.lean#L248) · [Registry SY](../../docs/registry/SY.toml#L36) · [Registry OP](../../docs/registry/OP.toml#L46)

**Discrepancy approximation.** Suppose the ordered series $\sum_{j\ge1} z_j$ converges, and write $P_J=\sum_{j\le J}z_j$, $R_J=\sum_{j>J}z_j$, $x=y+P_J+R_J$. For every $N\ge1$ and $J\ge0$,

$$
|D_N(x)-D_N(y)|\le\tau_N(P_J+R_J)
\le\tau_N(P_J)+\tau_N(R_J)
\le\sum_{j\le J}\tau_N(z_j)+\tau_N(R_J).
$$

The first inequality is SY-04 and the others are OP-05. For a finite list take the remainder to be zero. For any integer schedule $J(N)$ the same statement holds at each $N$ with that cutoff. One may instead start the bound at $D_N(y+P_{J(N)})$ and pay only $\tau_N(R_{J(N)})$. For a single displacement $z$, the one-sided upper bound also attains equality at $y=-z$, since $D_N(0)-D_N(-z)=\tau_N(z)$. The right side for $D_N(x)$ may always be capped at one.

**Orbit estimates.** Let $\|u\|$ denote circle distance to zero. If all but $B$ of the first $N$ shifts of $r$ are within distance $\varepsilon$ of a common center, then $\tau_N(r)\le B/N+2\varepsilon$. Use a radius-$\varepsilon$ arc with an arbitrarily small enlargement at its endpoints. In particular with $A_N(r)=N^{-1}\sum_{n<N}\|b^n r\|$ one has

$$
\tau_N(r)\le \inf_{\varepsilon>0}\left(2\varepsilon+A_N(r)/\varepsilon\right)
=2\sqrt{2A_N(r)}.
$$

The formula includes $A_N=0$ by an infimum. The same argument applies to two paired samples with differences close to a common center, by rotating one sample and enlarging or shrinking each test arc by $\varepsilon$ at both ends. This gives an absolute discrepancy difference bound even for non-orbit samples.

**Real tail bound.** For $1\le m\le N$ the first $m$ shifts of $r$ lie in the projection of a real segment of length $(b^{m-1}-1)|r|$. Thus

$$
\tau_N(r)\le \min\left(1,\frac{N-m}{N}+(b^{m-1}-1)|r|\right).
$$

For $R_{J(N)}$ with $|R_{J(N)}|\le Cb^{-cN}$ and $0<c\le1$, choose $m=\lfloor cN\rfloor-\lceil\log_b N\rceil$ for sufficiently large $N$. This gives $\tau_N(R_{J(N)})\le1-c+O_{b,C}(\log N/N)$. More generally, if $|R_{J(N)}|\le Cb^{-N+s_N}$ with $s_N\ge0$, $s_N=o(N)$, take $m=N-\lceil s_N\rceil-\lceil\log_b N\rceil$ to obtain $O_{b,C}((1+s_N+\log N)/N)$. For $|R_{J(N)}|\le Cb^{-N-L_N}$ with $L_N\ge0$, taking $m=N$ gives $Cb^{-L_N-1}$. These bounds apply to an absolute tail majorant whenever the series is absolutely convergent.

**Arithmetic rate with a termwise budget.** Let $z_j=a_jb^{-e_j}$ with increasing positive integer $e_j$, $a_j\in\mathbb Z$, $|a_j|\le A$, and $\#\{j:e_j\le X\}=O(X^\sigma)$ for $0\le\sigma<1$. Take $L=\lceil2\log_b N\rceil$ for $N\ge2$ and include the exponents $e_j\le N+L$. For any one term, $n\ge e_j$ gives an integer and $n\le e_j-L$ gives displacement at most $Ab^{-L}$. At most $L$ starts remain, so $\tau_N(z_j)\le L/N+2Ab^{-L}$. The absolute tail is at most $Ab^{-N-L}/(b-1)$. Consequently the sum of the termwise costs plus the unprocessed tail cost is $O_{b,A}(N^{\sigma-1}(1+\log N))$, with the support-count constant understood. If $D_N(y)=O(N^{-\kappa})$, the same power bound for $y$ plus this explicit error bounds $D_N(x)$.

For an explicit $y$ with $\kappa=1/2$ in any radix, concatenate a cyclic de Bruijn word of order $r$, repeated $b^r$ times, for $r=1,2,\ldots$. Such a cycle is obtained by an Euler circuit on $(r-1)$-words with an edge for every $r$-word. In a complete cycle every $r$-digit cylinder occurs once. An arc cuts at most two cylinders, so the complete cycles at stage $r$ contribute count error at most $2b^{-r}$ times their length, plus at most $r-1$ starts at the end of the stage whose $r$ digits cross into the next stage. An unfinished cycle costs at most $b^r$ counts. Through stage $r$ these errors sum to $O_b(b^r+r^2)$ and a prefix reaching stage $r$ for $r\ge2$ has length at least $b^{2(r-1)}$. This gives the claimed $O_b(N^{-1/2})$ discrepancy.

For comparison, the ordered CR-07 head $F_K$ has $0\le\log 2-F_K\le 2^{-K}/(K+1)$ by discarding the support restriction on the chronological tail after $K$. At $K=N$, the real tail bound gives $|D_N(\log 2)-D_N(F_N)|\le1/(2(N+1))$. Binary normality by this route is **Conditional** on $D_N(F_N)\to0$ or a different cutoff with both errors vanishing. Each fixed $F_K$ is binary normal by CR-07. [Ordered-tail bounds](../ordered-tail.md) · [CR-07](../../NormalityChecker/FiniteClassification.lean#L147)

## 2. E3 · Countable criteria and the cutoff obstruction

**Uniform remainder criterion.** If $D_N(y+P_J)\to0$ for every fixed $J$ and $\lim_{J\to\infty}\limsup_{N\to\infty}\tau_N(R_J)=0$, then $x$ is normal. For each fixed $J$, take the upper limit in $N$ in the bound starting at $y+P_J$, then take $J\to\infty$. For a moving cutoff $J(N)\to\infty$, the hypotheses are instead $D_N(y+P_{J(N)})\to0$ and $\tau_N(R_{J(N)})\to0$, both in the same limit $N\to\infty$. This works with upper bounds $B_{N,J}$ on $\tau_N(R_J)$ in the respective order. The first criterion also applies when one only has a sequence of fixed heads tending to the sum in the asymptotic pseudometric.

**Summable deficits and absolute orbit displacement.** Assume $\tau_N(z_j)\to0$ for each fixed $j$ and $\sup_{N\ge1}\tau_N(z_j)\le a_j$ with $\sum_j a_j<\infty$. For fixed $N$, $D_N$ is Euclidean continuous by SY-04 and the real tail bound. Apply the finite triangle inequality to the partial tails and let their upper cutoff tend to infinity at that fixed $N$. This gives $\tau_N(R_J)\le\sum_{j>J}a_j$ uniformly in $N$. The same fixed-$N$ argument gives $\tau_N(\sum_jz_j)\le\sum_j\tau_N(z_j)$. First choose a fixed split with small majorant tail and then take $N\to\infty$ on the finite head. This proves the full discrepancy difference is $o(1)$ uniformly in $y$. Alternatively, $\|b^n\sum_jz_j\|\le\sum_j\|b^nz_j\|$, by the circle triangle inequality and continuity. Thus $\sum_j A_N(z_j)\to0$ suffices, for example by a summable majorant for $A_N(z_j)$ and pointwise convergence to zero. A direct tail version is $A_N(R_{J(N)})=o(1)$, or, for each fixed $\varepsilon>0$, a proportion $o(1)$ of tail starts outside a radius-$\varepsilon$ arc. In the latter criterion take $N\to\infty$ before $\varepsilon\downarrow0$, with the center allowed to depend on $N$.

**Sparse collective support.** Group an absolutely convergent array of signed integer-coefficient radix series by exponent. Suppose the resulting series has coefficients $a_e\in\mathbb Z$, $|a_e|\le C e^s$ for $s\ge0$, and $\omega(X)$ nonzero coefficients through $X$. For $0\le n<N$, exclude starts with an active exponent in $(n,n+W]$. There are at most $W\omega(N+W)$ such starts. The terms through exponent $n$ give an integer, and on the remaining starts the tail has size at most

$$
C\sum_{k>W}(N+k)^s b^{-k}\le C_{b,C,s}(N+W+1)^s b^{-W}.
$$

The inequality follows by writing $k=W+1+i$ and summing $(1+i)^s b^{-i}$. Therefore the translation cost is at most the excluded proportion plus twice this tolerance. For $W=\lceil(s+2)\log_b N\rceil$ and $\omega(X)=O(X^\sigma)$, $\sigma<1$, the cost is $O(N^{\sigma-1}\log N+N^{-2})$. The same choice works for $\omega(X)=o(X/\log X)$ and gives $o(1)$. If $s=0$, density zero alone suffices by taking $N\to\infty$ for fixed $W$, then $W\to\infty$. The bounds concern the support of the combined coefficients, so they also apply after exact cancellation of dense component supports. For empirical windows starting at $u$ the exceptional term uses the local count inside $(u,u+N+W]$ and the tail bound uses $u+N+W+1$.

**Weighted typical-language transfer (GF-192).** This criterion measures a different feature of the grouped correction $z$, which can itself be $R_{J(N)}$. For $M,K\ge1$, set $W=M+K$, $\varepsilon=b^{-K}$, and let $\pi$ be the law of the length-$W$ words of $z$ at starts $0\le n<N$. For a dictionary $G$ put $A=\sum_{g\in G}\sqrt{\pi(g)}$, $q=\pi(G^c)$. Then

$$
D_N(y+z)\le 2b^{-K}+q+\frac MN+
A\sqrt{\frac{C_b+4b^M D_N(y)/(b-1)}{M}},\qquad C_b=\frac14+\frac4{b-1}.
$$

Use the terminating representative $g$ of each observed word. For $0\le j<M$, $T^{n+j}z$ and $T^jg$ differ by less than $\varepsilon$ as real representatives. Compare the moving $M$-sample average for $y+z$ with that for $T^ny+g$ on the $\varepsilon$-enlarged and shrunken test arcs $L$. A prefix average changes by at most $M/N$ under this moving averaging. For a fixed $g,L$ write $F_{g,L}(v)=M^{-1}\sum_{j<M}(1_L(T^j(v+g))-|L|)$. The Lebesgue mean of its square is at most $C_b/M$ since the lag-$h$ covariance has absolute value at most $2b^{-h}$. Subdivide into the $b^h$ full inverse branches, on each of which the later centered indicator integrates to zero. Only branches intersecting an endpoint of the earlier arc can contribute. The square has variation at most $4\sum_{j<M}b^j/M$ by the bound $|F_{g,L}|\le1$ and the two jumps per inverse branch for an indicator. Integration of a step function against $\mu_N(y)-\lambda$ costs at most variation times $D_N(y)$ by summing its jumps times the corresponding interval errors. Cauchy–Schwarz restricted to each word class now bounds its contribution by $\sqrt{\pi(g)}$ times the square root of the full empirical second moment. Count the bad starts once with cost $q$. The same argument applies to any common start interval, with the two empirical laws taken there. [GF-192](../phase37/w1-cyclotomic-transfer-sonnet.md#5-track-k-weighted-deterministic-transfer-floors-and-carry-hierarchies)

For the iterated limit take $M=\lfloor W/2\rfloor$, $K=W-M$, first $N\to\infty$ for each $W\ge2$. One may choose $z=z_{N,W}=R_{J(N,W)}$ with $J(N,W)\to\infty$ for that fixed $W$ and use $y_{N,W}=y+P_{J(N,W)}$ as the reference. Assume $D_N(y_{N,W})\to0$ for each fixed $W$. If $\lim_{W\to\infty}\limsup_{N\to\infty}q=0$ and $\lim_{W\to\infty}M^{-1/2}\limsup_{N\to\infty}A=0$, the upper limit for the fixed sum is zero. For a single effective schedule with $D_N(y_{N,W})\le C N^{-\kappa}$, take $M=K=\lfloor (\kappa/2)\log_b N\rfloor$ for sufficiently large $N$. Along this schedule the cost is $O_b(A/\sqrt{\log N}+N^{-\kappa/2}+\log N/N)+q$ with constants depending also on $C,\kappa$. A bounded dictionary or a dictionary of small occurrence weight can thus certify a tail even if its own discrepancy stays below one. For example at fixed $z=1/(b+1)$ the dictionary has at most two words at every width. If $\pi_{\max}\le C/M$, then $A\ge(1-q)\sqrt{M/C}$, so this upper-bound method gives no vanishing error from such a dictionary.

**Effective block compression.** Define the integer word $B_W(t,n)=\lfloor b^W T^nt\rfloor$. At a fixed $N,W$, suppose on all but $qN$ starts the remainder $r$ is approximated modulo one to within $b^{-W}$ by an exact rational phase $p_n$ with $B_W(p_n,0)$ in a dictionary $L$. Then $B_W(r,n)$ belongs, on those starts, to $L+\{-1,0,1\}$ modulo $b^W$. This follows by flooring lifts with distance at most one after scaling. The word entropy in nats is at most

$$
h_2(q)+(1-q)\log(3|L|)+qW\log b,
$$

where $h_2$ is binary Shannon entropy. Use the entropy chain rule with the exceptional-start indicator. Rational certificates for the approximation can use a finite sum with an exact tail enclosure, or a signed remainder after subtracting an integer multiple of $b^{-n}$. When a head is known through a dictionary $H$ at width $W$, the two-term carry rule in §3 gives at most $6|H||L|$ words for head plus tail at common good starts. The exceptional proportions add. Thus for the whole fixed series choose any $J(N,W)\to\infty$ with certified head and tail dictionaries and joint exceptional fraction. First take $N\to\infty$ at fixed $W$. A subsequent limit $W\to\infty$ with vanishing upper exceptional fraction and $\limsup_N\log(|H||L|)=o(W)$ proves strong dimension zero. For the weighted discrepancy test use the expanded dictionary and its actual frequencies, or bound its occurrence weight by the square root of its cardinality. Subexponential dictionary size suffices for the entropy conclusion. The weighted discrepancy test requires the stronger occurrence-weight bound above.

**Sharp moving-cutoff counterexample.** Let $y\in(0,1)$ be the explicit normal base-$b$ number above with digits $d_j$. Take $z_j=-d_j b^{-j}$, so $x=0$, every summand is radix-primary rational, and each fixed $y+P_J$ is normal. The latter holds because after $J$ shifts its orbit agrees with that of $y$. For any $J=J(N)\le N$ with $J(N)/N\to c\in[0,1]$, the absolute remaining sum is at most $b^{-J}$, yet

$$
D_N(y+P_{J(N)})\longrightarrow c,\qquad \tau_N(R_{J(N)})\longrightarrow 1-c.
$$

To see the first limit, compare the first $J$ starts of $y+P_J$ to an atom of mass $J/N$ at zero. All starts $n\le J-W$ are within $b^{-W}$ of zero, leaving at most $W$ exceptions. The starts $J\le n<N$ have exactly the orbit points of $y$ there. Their mass on any arc differs from $(1-J/N)|I|$ by at most $D_N(y)+(J/N)D_J(y)$, interpreting the second term as zero at $J=0$. Enlarge or shrink the test arc for the first group with the same endpoints as in §1. The resulting absolute difference between $D_N(y+P_J)$ and the discrepancy $J/N$ of the mixture $(J/N)\delta_0+(1-J/N)\lambda$ is bounded by $W/N+2b^{-W}+D_N(y)+(J/N)D_J(y)$. Take $N\to\infty$ for fixed $W$, then $W\to\infty$. The second limit follows from $R_J=-(y+P_J)$ and symmetry. Thus for any $0<c<1$, a cutoff $J(N)=\lfloor cN\rfloor$ attains the loss $1-c$ for the real tail bound, and the signed translation comparison to $x=0$ is an equality at every $N$. With $J(N)=\lfloor\sqrt N\rfloor$, the loss tends to one. With $J(N)=N$, the tail cost vanishes while the head discrepancy tends to one.

The count of nonzero first digits in $(J+1,J+W]$ differs from $(1-1/b)W$ by $O_b(\sqrt{J+W}+\sqrt J)$ by the explicit prefix bound for $y$. Taking $W=O_b(\sqrt{J+1})$ large enough guarantees such a digit and gives $|R_J|\ge b^{-J-W}$. Thus $b^N|R_J|\to\infty$ for $c<1$. It also diverges on the near-full cutoff $J=N-\lceil N^{3/4}\rceil$, where $\tau_N(R_J)\to0$ since $J/N\to1$. At fixed $J$, $R_J$ is normal, so $\limsup_N\tau_N(R_J)=1$. Taking $J\to\infty$ first at fixed $N$ gives zero. Reversing the signs of these rational terms gives a sum of deterministic terms with normal sum $y$ and both finite-state dimensions one. More generally every real has an integer part plus an absolutely convergent rational digit series. Countable rationalization by itself imposes no digit restriction.

## 3. E6 · Information and discrepancy geometry

Write $L(t)=\dim_{\rm FS}(t)$ and $U(t)=\operatorname{Dim}_{\rm FS}(t)$ in base $b$. In the sliding block entropy characterization, for each fixed $W$ take the lower or upper limit as $N\to\infty$ of the Shannon entropy of $B_W(t,n)$ for uniform $0\le n<N$, divided by $W\log b$. Then let $W\to\infty$. The starts extending beyond digit $N$ make a vanishing difference at fixed $W$. The equivalent aligned characterization can also be used by taking complete aligned blocks. For every nonzero rational $q$, both dimensions are preserved by $t\mapsto qt$ and $t\mapsto t+q$. Lower dimension one characterizes normality. [Sliding block characterization](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2023.65) · [Rational-affine invariance, Doty–Lutz–Nandakumar, Theorem 4.3](https://web.cs.ucdavis.edu/~doty/papers/fsdra.pdf)

**Carry and dimension inequalities.** With $n$ uniform over the common starts, put $C_n=\lfloor\{b^{n+W}u\}+\{b^{n+W}v\}\rfloor\in\{0,1\}$. Then

$$
B_W(u+v,n)\equiv B_W(u,n)+B_W(v,n)+C_n\pmod{b^W}.
$$

This follows by separating each scaled real into integer and fractional parts and taking the floor residues modulo $b^W$. The output block entropy is at most the sum of input block entropies plus $\log 2$, by joint entropy and the size of the carry alphabet. Taking the upper limit in $N$ and then $W\to\infty$ gives $U(u+v)\le U(u)+U(v)$. With the lower limit along a subsequence for one input it gives

$$
L(u+v)\le\min\{L(u)+U(v),U(u)+L(v)\}.
$$

For subtraction use rational sign invariance. In particular $|L(u+v)-L(u)|\le U(v)$ and $|U(u+v)-U(u)|\le U(v)$. Thus $d_b(x,y)=U(x-y)$ is a translation-invariant pseudometric on $\mathbb R$. Its kernel is $\mathcal D_b=\{U=0\}$. This agrees with Rauzy determinism. Indeed, the symbolic empirical cluster measures are stationary and form a compact set, and the supremum of the normalized $W$-entropy on this set is the inner upper limit above. At dyadic widths the normalized entropies decrease by stationarity and subadditivity. If each cluster measure has zero entropy rate, their continuous normalized entropies decrease uniformly to zero by compactness. The converse is immediate. Rauzy's theorem identifies this class with the translations preserving normality of every normal input. [Rauzy's theorem and the symbolic definition of determinism](https://arxiv.org/html/2506.12929v1#S3.Thm12)

**Inclusions and a uniform modulus.** Put $\rho_b(x,y)=\limsup_N\tau_N(x-y)$ and $K_b=\{\rho_b(t,0)=0\}$. If $\rho_b(x,y)<t<b^{-3}$, then

$$
d_b(x,y)\le\frac{h_2(t)+t\log(b-1)}{\log b}.
$$

For all sufficiently large $N$, the sample of $x-y$ has at least $(1-t)N$ points in a circular arc of length at most $t$ and center $a$. Since $N-1-2tN>0$, two consecutive shifts belong to the arc. Using $\|bu\|\le b\|u\|$ shows $\|Ta-a\|\le(b+1)t/2$. Hence $a$ is within $(b+1)t/(2(b-1))$ of some fixed point, and all good shifts are within $bt/(b-1)$ of that point. For an interior fixed point $d/(b-1)$, $1\le d\le b-2$, the distances to the endpoints of the two-digit cylinder $dd$ are at least $1/((b-1)b^2)$, by evaluating those endpoints. At the circle point zero, all shifts within circle distance $b^{-2}$ have their first two digits equal as well, either $00$ or $(b-1)(b-1)$. Thus the proportion of starts with unequal first and second digits is at most $t$. For an offset $j$ in a $W$-word the proportion is at most $t+j/N$. Given a preceding digit, the conditional entropy of the next digit is bounded by $h_2(p)+p\log(b-1)$ for change probability $p$, by recording the change indicator and then one of at most $b-1$ new digits. Sum this bound over adjacent positions and use $\log b$ for the first digit. First take $N\to\infty$ at fixed $W$, using continuity and monotonicity of the entropy bound on $[0,(b-1)/b]$, then take $W\to\infty$. This proves the modulus, the inclusion $K_b\subseteq\mathcal D_b$, and uniform continuity from $\rho_b$ to $d_b$.

For precision the criterion for $K_b$ is concentration at a single fixed point of $T$. If $\tau_N(z)\to0$, the small-arc formula implies every weak circle cluster measure is a Dirac mass, by taking a convergent subsequence of the arc centers. Telescoping the empirical averages makes each cluster invariant, hence its center belongs to the finite set $(b-1)^{-1}\mathbb Z/\mathbb Z$. A sequence in a compact metric space whose successive distances tend to zero and whose cluster set is finite converges: otherwise transitions between disjoint small neighborhoods of cluster points force a new cluster point outside them. Here successive empirical measures differ by $O(1/N)$ on bounded test functions, so this applies. Conversely, weak convergence to such a Dirac mass gives concentration inside any fixed open arc around it and forces $\tau_N\to0$. Equivalently, $z\in K_b$ iff $A_N(z-c)\to0$ for a fixed point $c$. This also gives the exact rational test: a rational belongs to $K_b$ iff its reduced denominator divides $b^j(b-1)$ for some $j\ge0$, since its orbit is eventually periodic and must end at one fixed point. [OP-05 kernel classification](../phase19/geometry.md#asymptotic-kernel-and-arithmetic-operations)

In particular $\mathbb Q\subsetneq\mathcal D_b$ and $K_b\subsetneq\mathcal D_b$, with $K_b$ and $\mathbb Q$ incomparable. For the strict inclusion of $K_b$, take $r=1/(b+1)$, which has a two-point orbit of equal limiting masses. If the points have circle separation $g=\min(2/(b+1),1-2/(b+1))$, then $\rho_b(r,0)=\min(g,1/2)>0$: an arc can contain both points with length approaching $g$, or just one with length approaching zero. Yet $d_b(r,0)=0$. The sparse irrational $s=\sum_{k\ge1}b^{-2^k}$ lies in $K_b$ by the sparse-support theorem and is irrational because its digits have infinitely many nonzero positions with unbounded gaps. The irrational $r+s$ remains in $\mathcal D_b\setminus K_b$ by both pseudometric triangle inequalities. The identity from $d_b$ to $\rho_b$ fails continuity at every point by a null-distance shift by $r$. Each pseudometric topology and the Euclidean topology are also incomparable: $b^{-j}y\to0$ in the Euclidean topology for any normal $y$, yet its distance from zero is one in both pseudometrics. In the reverse direction every integer shift has distance zero in both. All these continuity failures are invariant under translation.

**Arithmetic maps.** Addition and subtraction are jointly Lipschitz in both pseudometrics for the sum pseudometric on pairs, and every translation is an isometry. For $d_b$, multiplication by any nonzero rational is an isometry. For $\rho_b$, multiplication by a reduced rational $a/d$ is continuous exactly when $d$ divides a power of $b$. Multiplying by $b^h$ or $b^{-h}$ removes or adds finitely many orbit points and is an isometry for $\rho_b$. Hence if $a/d=m/b^h$, the Lipschitz bound is $|m|$. If a prime $p\mid d$ does not divide $b$, the null input $1/(b-1)$ has an image with denominator valuation $v_p(b-1)+v_p(d)$, violating the rational test. A null input displacement yielding a non-null output displacement proves discontinuity at every point. This includes the constant map separately by taking reduced denominator one. Also $\liminf_N D_N$ and $\limsup_N D_N$ are each 1-Lipschitz for $\rho_b$ by SY-04. They fail continuity for $d_b$ at zero, by the rational two-cycle example.

Joint real multiplication is nowhere continuous for $\rho_b$ in any radix and for $d_2$ in radix two. In either pseudometric continuity at one point $(x,y)$ would imply closure of its kernel under multiplication. Shift the inputs by $(s,0)$, $(0,t)$ and $(s,t)$ for kernel elements $s,t$. All three output differences would lie in the kernel, and subtracting the first two from the third gives $st$ in the kernel. For $b>2$, the square of $1/(b-1)\in K_b$ fails the rational kernel test. In binary, Bergelson–Downarowicz construct factors $xy$ and $1/y$ with normal product $x$. The binary sequence of $xy$ has zero switch frequency and $1/y$ has zero nonzero-digit frequency. Both belong to $K_2$. Indeed zero switch frequency makes almost every length-$W$ word constant at fixed $W$. Either constant binary word places the phase within $2^{-W}$ of circle zero, so first take $N\to\infty$, then $W\to\infty$. Their product is outside $\mathcal D_2$ and $K_2$. [Bergelson–Downarowicz, §§8.4–8.5](https://arxiv.org/html/2506.12929v1#S8.SS4)

## 4. E7 · Nested decompositions and packing

**Two-remainder obstruction.** Let $x=y_i+z_i$ be any family of decompositions, and suppose $L(y_i-y_j)\ge\gamma>0$ whenever $i\ne j$. Since $z_j-z_i=y_i-y_j$, the remainders are $\gamma$-separated for $d_b$ and

$$
\gamma\le\min\{L(z_i)+U(z_j),U(z_i)+L(z_j)\}
\le U(z_i)+U(z_j).
$$

At most one $z_i$ can have $U(z_i)<\gamma/2$. More precisely, once $U(z_i)=r$, every other remainder has $L(z_j)\ge\max(0,\gamma-r)$. If all differences $y_i-y_j$ are normal, the same strict half-radius rule holds for $\rho_b$, because the pair distances in that pseudometric are one.

**Packing bounds.** In any pseudometric a set with pairwise distances at least $\varepsilon>0$ has at most one point in an open ball of radius $\varepsilon/2$, even with a center outside the family. If the remainders lie in the union of $k$ sets of diameter less than $\varepsilon$, their number is at most $k$. In particular a finite net with covering radii strictly below $\varepsilon/2$ gives this upper bound. If a finite separated subfamily has $m\ge2$ members with distances $r_i$ to a common center, summing $r_i+r_j\ge\varepsilon$ over unordered pairs gives $m\varepsilon/2\le\sum_i r_i$. Thus a family with a total budget at most $B$ around a center has at most $\max(1,\lfloor2B/\varepsilon\rfloor)$ members. For multiple budget families with possibly different centers and separation scales, apply each group's bound and add over the cover. All bounds apply for $d_b$ with $\varepsilon\le\gamma$ and also for $\rho_b$ at any verified separation scale.

The strict threshold can be attained by two decompositions with normal heads. Choose a base-$b$ normal number $u$ with uniform aligned even-length words and decompose it into $u=u_o+u_e$ by retaining its odd and even digits separately. In aligned words of every even width the corresponding projections have entropy exactly half the normalized rate in the limit. Both dimensions of each projection are $1/2$. Take $z_1=u_o$, $z_2=-u_e$, so that $z_1-z_2=u$ is normal. For almost every $x$ both $x-z_1$ and $x-z_2$ are normal, by translation invariance of Lebesgue measure and full measure of the normal numbers. The example realizes equality at both radii $1/2$.

**CR-07 nested family.** For $j\ge0$ take $y_j=F_{2^j}$ and $z_j=\log 2-F_{2^j}$. Every $y_j$ is binary normal. For $j>i$, the index set in $y_j-y_i$ contains $2^j$ and has no other element with $2$-adic valuation $j$ or greater. For each cell in the finite normality criterion, multiply its rational phase coefficient by an appropriate power of 3 to get a sum of odd numerators over these indices. Multiplying further by $2^j$ makes the term at index $2^j$ odd in the localization at 2, with every other term even. Hence every phase coefficient is nonzero and the difference is normal. This is the unique-maximal-valuation argument used in CR-07 with a different finite index set. In particular the family is infinitely 1-separated in both pseudometrics. There can be no finite cardinality bound based on separation alone, even for these ordered normal heads. All but at most one of the indicated fixed tails have strong dimension at least $1/2$, and all but at most one have $\rho_2(z_j,0)\ge1/2$ (the possible exceptions are governed by distinct criteria). This both limits simultaneous zero-entropy claims and yields $\liminf_{j\to\infty}U(z_j)\ge1/2$, with the limit in $j$ taken after evaluating each fixed-tail dimension. [Finite nonresonance criterion](../../NormalityChecker/FiniteClassification.lean#L76) · [Ordered-head proof](../../NormalityChecker/FiniteClassification.lean#L147)

## 5. E8 · Dense arithmetic expansions of zero-entropy values

Let $d_n=1_{n=2^k,\ k\ge1}$ and $s=\sum_{n\ge1}d_n b^{-n}$. For any gauge $g_n$ with $g_{n+1}b^{-n}\to0$ define $a_n=d_n+bg_n-g_{n+1}$. The finite identity is

$$
\sum_{n=1}^L a_n b^{-n}=g_1+\sum_{n=1}^L d_n b^{-n}-g_{L+1}b^{-L}.
$$

Three explicit choices are $g_n=1$, $n+1$, and $1/n$. In each case $a_n>0$ at every index and the sum converges absolutely. They give, respectively, bounded integer coefficients with value $1+s$, unbounded integer coefficients with value $2+s$, and positive rational coefficients tending to zero with value $1+s$. The values are irrational, in $K_b$, and have $U=0$ by §2 and §3. Directly, for every fixed word width $W$, all but $O(W\log(N+W))$ starts of the canonical expansion of $s$ have the all-zero word. Take $N\to\infty$ before $W\to\infty$ to get zero entropy rate. The integer examples also have the unit circle as natural boundary for the coefficient generating function. Its added gauge term is rational and analytic on the circle except possibly at one. At every nontrivial dyadic root of unity the radial limit of the lacunary part diverges, since all sufficiently late terms have positive real phase and arbitrarily many of them tend to one. Such roots are dense.

**Fixed CR-07 barrier.** For fixed $M\ge1$ the chronological complementary tail has coefficient $a_n=1/n$ if $n/3^{v_3(n)}>M$, and zero otherwise. It has density-one support, with at most $O_M(\log X)$ deletions through $X$. For every prime $p>\max(3,M)$ its coefficient is exactly $1/p$. Thus no representation $a_n=e_n+2g_n-g_{n+1}$ in these same chronological slots is possible with both $(e_n)$ and $(g_n)$ in a fixed rational denominator lattice, including the case of integer sparse digits and integer gauges. In fact the reduced odd denominator of the scaled chronological prefix $Q_{M,N}=\sum_{n\le N}a_n2^{N-n}$ has logarithm $N+o(N)$.

For the last claim, fix an integer $H\ge2$ and consider primes $N/H<p\le N$. Eventually $p>\max(3,M,H)$ and $p^2>N$. Each multiple $ps\le N$ survives the support mask. Multiply the prefix by $p$ and reduce modulo $p$ to obtain

$$
pQ_{M,N}\equiv 2^N\sum_{s=1}^{\lfloor N/p\rfloor}\frac{2^{-s}}{s}\pmod p.
$$

Here $2^{ps}\equiv2^s\pmod p$. The finitely many rational sums for lengths at most $H$ are positive and have only finitely many numerator primes, so all those $p$ survive in the reduced denominator for sufficiently large $N$ at fixed $H$. The denominator divides $\mathrm{lcm}(1,\ldots,N)$. The prime number theorem gives a lower log bound $(1-1/H)N+o_H(N)$ and an upper bound $N+o(N)$ from the log least common multiple. Take $N\to\infty$ first and then $H\to\infty$. Telescoping with a fixed-denominator digit target and a gauge with subexponential denominator at index $N+1$ would force a subexponential denominator for $Q_{M,N}$ and is also excluded. An unrestricted rational gauge with a proved sparse target could avoid the lattice obstruction. Raw support, radius of convergence, and chronological denominators alone give no estimate of the word entropy of a specified special value. [CR-07](../../docs/registry/CR.toml#L210) · [Prior chronological denominator and natural-boundary result](../phase36/w1-log2-analytic-sol.md#exact-denominator-and-analytic-continuation-obstructions)

## 6. E9 · Arithmetic collective cancellation

**Three normal components with a jointly deterministic sum.** For $|q|<1$ let

$$
P_m(q)=\sum_{k\ge0}\frac{q^{m3^k}}{m3^k}.
$$

The exponent shift gives $P_m(q)-P_m(q^3)/3=q^m/m$. Equivalently the indicator of the $3$-power ray is the Dirichlet convolution inverse of the function supported at $1,3$ with respective values $1,-1$. Set $q=1/2$, and put $A=P_1(q)$, $B=P_2(q)$, $C=-[P_1(q^3)+P_2(q^3)]/3$. Then

$$
A+B+C=q+q^2/2=5/8.
$$

CR-07 and `component_binary_normal` give normality of $A$, $B$, and $A+B$. The shift identity and rational-affine invariance give normality of $C$ and each of the other two proper subsums, since each is $5/8$ minus the omitted single component. Thus every nonempty proper subsum has both dimensions one, while the full sum is dyadic and has both dimensions zero and translation cost tending to zero. One may add the dense arithmetic series $1+s$ of §5 to $C$ to obtain an irrational full sum in $K_2$. Every proper sum stays normal under this change by SY-04 and $1+s\in K_2$. This uses a functional identity between explicit arithmetic generating functions and needs no entropy hypothesis on a Lambert value. [Component and ordered-head normality](../../NormalityChecker/FiniteClassification.lean#L141)

The construction gives arbitrarily many components. For a finite nonempty set $M$ of powers of two, take the components $P_m(1/2)$ for $m\in M$ and the one signed component $-\sum_{m\in M}P_m(1/8)/3$. Their sum is the dyadic number $\sum_{m\in M}2^{-m}/m$. Every nonempty subset of $M$ has a unique index of maximal 2-adic valuation, so §4's nonresonance argument proves all nonempty sums without the signed component are normal. A proper sum containing the signed component is the dyadic total minus a nonempty sum of the first kind, so it is also normal. Adding $1+s$ to the signed component again gives an irrational full sum in $K_2$.

**Lambert identities.** For $Q>1$ write $E(Q)=\sum_{n\ge1}(Q^n-1)^{-1}$, $E_+(Q)=\sum_{n\ge1}(Q^n+1)^{-1}$. At each index $n$, writing $t=Q^n$ gives $(t+1)^{-1}=(t-1)^{-1}-2(t^2-1)^{-1}$. All three series converge absolutely, so the same identity gives $E_+(Q)=E(Q)-2E(Q^2)$. If $E_{\rm odd}$ restricts the first sum to odd indices, then $E_{\rm odd}(Q)-E_+(Q)=E(Q^2)$. More generally for integer $p\ge2$, replacing $2$ by $p$ in the difference gives the diagonal identity

$$
E(Q)-pE(Q^p)=\sum_{n\ge1}\frac{1+Q^n+\cdots+Q^{(p-1)n}-p}{Q^{pn}-1}.
$$

A separate divisor filter uses any prime $p$ and a primitive $p$th root $\xi$. For $|q|<1$ let $F(q)=\sum_{n\ge1}\tau(n)q^n$, with $\tau(n)$ the divisor count. Then

$$
\frac1p\sum_{j=0}^{p-1}F(\xi^j q)=2F(q^p)-F(q^{p^2}).
$$

Indeed averaging the characters retains precisely the powers divisible by $p$. The coefficient on $q^{pm}$ is $\tau(pm)=2\tau(m)-1_{p\mid m}\tau(m/p)$, by writing $m=p^a u$ with $p\nmid u$. Absolute convergence justifies the rearrangements. These are exact cancellation identities for the named Lambert components. Inferring positive finite-state dimension for a particular Lambert component requires a separate entropy result. [Kernel-verified Lambert identity](../../NormalityChecker/Phase22Cores.lean#L1345) · [Existing Lambert affine identities](../phase35/affine-transfer.md)

## 7. Wave II Lean candidates and verification

1. **E4, first priority.** Prove the finite grouped and termwise budget by a `Finset` induction from `discDist_triangle` and `sharp_translation`. Express the moving theorem as an application to any sequence of exact head–tail decompositions, with the analytic tail bound in a separate lemma. The finite arc-plus-missed-count lemma is reusable and requires no entropy infrastructure.
2. **E3, first priority.** Prove the first-$m$ segment bound and the integer monomial exceptional-count bound, then the sparse signed-coefficient estimate via a caller-provided tail envelope. The fixed-$N$ passage for summable deficits can use the segment bound for continuity. The inner limsup and outer cutoff lemma should keep these limits separate in its hypotheses.
3. **E7, first priority.** Prove the abstract pair and finite packing inequalities for a pseudometric, and the mixed lower-/upper-cost version with the dimension inequality as a hypothesis. Separately generalize `ordered_phase_ne_zero` to a nonempty finset with a unique index of maximal 2-adic valuation. Apply `normal_of_nonresonance` to the dyadic-cutoff differences and get a concrete discrepancy packing theorem without formalizing finite-state dimension.
4. **E6, second priority.** Formalize the two-word floor/carry congruence at arbitrary real inputs and its image-cardinality bound before building empirical Shannon entropy. The pseudometric and topology consequences should use a standalone entropy lemma. Rational scaling for $\rho_b$ has a shorter route through the periodic rational kernel test and `asymDist_intMul_le`.

The [exact verification script](../../scripts/phase38_discrepancy_remainder_sol.py) checks the finite sharp identity with endpoint-sensitive samples, the finite pseudometric and addition constraints, moving-cutoff examples, arithmetic tail budgets, dictionary carry containment, gauge and chronological denominator identities, and collective cancellation and divisor filters. It evaluates extreme discrepancy on sorted rational orbit points and uses exact comparisons throughout. Its word counts and discrepancy values concern finite samples. The limiting results above follow from the proofs.
