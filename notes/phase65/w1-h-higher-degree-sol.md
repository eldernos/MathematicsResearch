# Phase 65 H · Positive higher-degree binary carries

**Verdict.** Accept the carry argument in §5.4 after making the run truncation, parity loss and boundary term explicit. The weak-limit transfer gives a non-strict inequality at the true variational constant β_d. Strictness at each stated rational threshold comes from the sector exclusion. The 435-leaf Phase 55 quadratic certificate strengthens the quartic candidate in the brief.

| Benchmark | Quantity | Strict Ridout-free lower bound |
|---|---|---:|
| BC-05, ∛2 | liminf of the binary one-count divided by $N^{1/3}$ | $(867/250)^{1/3}>1.513653$ |
| BC-06, plastic constant ρ | liminf of the binary one-count divided by $N^{1/3}$ | $(867/250)^{1/3}>1.513653$ |
| BC-07, √2 + √3 | liminf of the binary one-count divided by $N^{1/4}$ | $(1756683/125000)^{1/4}>1.936180$ |

**Paper proof** for the all-interval inequality, the weak-limit argument and their composition. **Finite certificate** for the Phase 55 sector exclusions and for the integer comparisons in the table. **External input** Ridout applies to the historical signed carry route for both digits. The displayed positive-orientation bounds use zero external arithmetic inputs. **Open** here are a higher leading carry coefficient on the true digit supports, a higher-degree digit-count overshoot at the Abel limsup coefficient and the exact β_d. These are count bounds at scale $N^{1/d}$; no permanent benchmark status in `BC-01`–`BC-50`, `BF-01`–`BF-27`, or `OB-*` changes. Cross-model review is not independent human peer review.

## 1. Referee audit of the short proof

**Paper proof.** The two positive cubic roots lie in (1, 2) by strict monotonicity of $X^3-2$ and $X^3-X-1$ there and opposite endpoint signs. The rational root test establishes irrationality. For the quartic, $\sqrt2>7/5$ and $\sqrt3>8/5$, while each is less than 2, so the integer part is 3. Writing $x=\sqrt2+\sqrt3$ gives $(x^2-5)^2=24$. Also $1/x=\sqrt3-\sqrt2$, so $\mathbb Q(x)=\mathbb Q(\sqrt2,\sqrt3)$ has degree 4. Expansion gives the following equations for the fractional parts.

| Benchmark | Substitution | Positive polynomial equation |
|---|---|---|
| BC-05 | $(y+1)^3=2$ | $y^3+3y^2+3y=1$ |
| BC-06 | $(y+1)^3=y+2$ | $y^3+3y^2+2y=1$ |
| BC-07 | $(y+3)^4-10(y+3)^2+1=0$ | $y^4+12y^3+44y^2+48y=8$ |

Write $f(X)=\sum_{h=1}^d b_h X^h$ with $b_d=1$ and $b_h\ge0$, and $f(y)=C\in\mathbb Z_{>0}$. Let $a_i$ be the greedy fractional bits for $i\ge1$, $E=\{i:a_i=1\}$ and $S(V)=|E\cap[1,V]|$. Let $c^{(h)}_j$ count ordered $h$-tuples in $E$ of sum $j$, allowing repetitions. Set $r_j=c^{(d)}_j$, $L_j=\sum_{h<d} b_h c^{(h)}_j$ and $R_j=r_j+L_j$.

1. **Carry identity, strict positivity and size.** The nonnegative series for $f(y)$ gives
   $$
   T_j=2^j\left(C-\sum_{n=1}^j 2^{-n}R_n\right)=\sum_{k\ge1} 2^{-k}R_{j+k}.
   $$
   Thus $T_0=C$ and $T_j=2T_{j-1}-R_j$, proving integrality. Irrationality gives arbitrarily late ones. Repeating one such index in a $d$-tuple gives a positive tail column for every $j$. To bound the tail, fix the first $h-1$ entries of a tuple. The last is determined, so $c^{(h)}_{j+k}\le S(j+k)^{h-1}$, using $S^0=1$ for $h=1$. Since $S(j+k)\le S(j)+k$, every such bound is at most $(1+S(j)^{d-1})(1+k)^{d-1}$. Write $A_f=(\sum_h b_h)M_{d-1}$ with $M_q=\sum_{k\ge1}2^{-k}(1+k)^q$. Then $1\le T_j\le A_f(1+S(j)^{d-1})$. The geometric series gives $M_2=11$ and $M_3=51$. This proves the size estimate independently of Phase 64 Lemma 1.1.
2. **Deleted columns and deleted mass.** Among columns $1\le j\le V$, a lower term can hit at most $S(V)^h$ columns for each $h<d$. The total coefficient mass of the lower terms is at most $\sum_{h<d} b_h S(V)^h$. Repeated-coordinate sums all lie in $\{2a+i_3+\cdots+i_d:a,i_3,\ldots,i_d\in E\cap[1,V]\}$, since any equal pair can be moved to the first two slots. This set has at most $S(V)^{d-1}$ elements. The deleted set has size at most $dS(V)^{d-1}$, including when $S(V)=0$. Repeated-coordinate mass stays in $r_j$ throughout the summation.
3. **Good columns and run starts.** On a good column each unordered $d$-element subset contributes precisely $d!$ ordered tuples, so $R_j=r_j=d!w_j=3g w_j$ with $w_j\ge0$ integral and $g=2$ or 8. For an arbitrary interval $(U,V]$, let $B$ be its number of deleted columns and $J$ the number of maximal good runs inside that interval. Then $J\le B+1$. For a run $(a,b]$, induction gives $T_{a+t}\equiv 2^t T_a\bmod g$ for $1\le t\le b-a$. With $e=\log_2g=1$ or 3, discard its first $\min(e,b-a)$ columns. The first retained step is $j=a+e+1$, so both $T_{j-1}$ and $T_j$ are divisible by $g$. At $j=a+e$ only the right endpoint is guaranteed divisible. An odd $T_a$ and $R_j=0$ during warm-up exhibit the off-by-one.
4. **Pair the correct carries.** On a settled step $v_j=T_j/g$ satisfies $v_j=2v_{j-1}-3w_j$ in positive integers. If $v_{j-1}=1$, nonnegativity of $w_j$ and positivity of $v_j$ force $w_j=0$ and $v_j=2$. Otherwise $v_{j-1}\ge2$, so in either case $v_{j-1}+v_j\ge3$. On a retained run $(p,q]$ of length $m=q-p$, pair the preceding carries $T_p,T_{p+1}$, then $T_{p+2},T_{p+3}$, and so on, leaving $T_{q-1}$ unpaired if $m$ is odd. Every pair uses one settled recurrence. Their sum is at least $3g\lfloor m/2\rfloor=K_d(m-(m\bmod 2))$, where $K_d=3g/2$. Consequently the warm-up and parity together cost at most $(e+1)J$ columns in addition to $B$.
5. **Telescope once on the whole interval.** Positivity lets us drop uncounted preceding carries in the lower bound. The exact signs are
   $$
   \sum_{U<j\le V} r_j
   =\sum_{U<j\le V}T_{j-1}+T_U-T_V-\sum_{U<j\le V}L_j
   \ge K_d\{V-U-B-(e+1)J\}-T_V-\sum_{U<j\le V}L_j .
   $$
   Only the right boundary can hurt. Since $B+(e+1)J\le(e+2)dS(V)^{d-1}+e+1$, a permissible explicit error coefficient is
   $$
   C_f=K_d((e+2)d+e+1)+A_f+\sum_{h<d}b_h .
   $$
   This yields $\sum_{U<j\le V}r_j\ge K_d(V-U)-C_f(1+S(V)^{d-1})$ for every integer $0\le U\le V$, with $K_3=3$, $K_4=12$ and $C_f=116,104,5747$ in benchmark order. The empty interval is immediate. The possible abundance of bad columns in dense prefixes affects the size of the error and leaves the inequality valid.

**Paper proof.** At $U=0$ the ordered tuple mass through $N$ is at most $S(N)^d$. Hence $K_dN\le S(N)^d+C_f(1+S(N)^{d-1})\le(S(N)+C_f)^d$ by the binomial expansion and $C_f\ge1$. This gives the effective all-$N$ bound $S(N)\ge(K_dN)^{1/d}-C_f$. It sharpens the error term of the elementary coefficient recorded in Phase 64.

## 2. Normalization and reconciliation

**Paper proof.** Let $\sigma$ be Lebesgue probability measure restricted to $[0,1]$, extended by zero on $[0,d]$. Over finite positive Borel measures $\nu$ supported on $[0,1]$, define $\beta_d=\inf \{\nu([0,1])^d:\nu^{*d}\ge\sigma\}$ and let $\lambda_*(d)$ be the supremum of the $\lambda$ for which some Borel probability measure $p$ on $[0,1]$ has $p^{*d}((u,v])\ge\lambda(v-u)$ for every $0\le u<v\le1$. The interval condition is equivalent to $p^{*d}\ge\lambda\sigma$ as measures. Indeed, sums of the interval inequalities against nonnegative lower step approximations show domination against every nonnegative continuous function on $[0,1]$. The point 0 omitted by the partition carries nonnegative mass and zero Lebesgue mass. The right endpoint 1 is included. On $(1,d]$ the target is zero. Alternatively this argument can be made on a grid on $[0,d]$, including 1 as a partition point.

- If $\nu$ is feasible with mass $M$, then $p=\nu/M$ has $p^{*d}\ge M^{-d}\sigma$, hence $M^d\ge1/\lambda_*$. Total mass implies $M^d\ge1$.
- If $p$ works at $\lambda>0$, then $\nu=\lambda^{-1/d}p$ has $\nu^{*d}\ge\sigma$ and mass power $\lambda^{-1}$. Taking $\lambda\uparrow\lambda_*$ gives the opposite inequality. Thus $\beta_d=1/\lambda_*(d)$. Positivity of $\lambda_*$ follows from the feasible Abel measure of density $t^{1/d-1}/\Gamma(1/d)$ on $(0,1]$. The infimum is attained by weak compactness of bounded positive measures, weak continuity of convolution on a compact support and closedness of domination against nonnegative continuous tests. This is the attainment needed to turn a closed-mass exclusion at $B$ into $\beta_d>B$.

**Paper proof.** Let $\ell=\liminf S(N)/N^{1/d}$. When $\ell$ is finite, take a sequence $N\to\infty$ realizing it. On this sequence the carry error is $O(1+N^{(d-1)/d})=o(N)$ uniformly for $V\le N$. The finite measures
$$
\nu_N=N^{-1/d}\sum_{i\le N}a_i\,\delta_{i/N}
$$
have a weakly convergent subsequence on $[0,1]$ with limit of mass $\ell$. Their convolution powers converge weakly on $[0,d]$, since products of continuous functions are uniformly dense on the product and addition is continuous. For $0\le u<v\le1$ the exact lattice identity is
$$
\nu_N^{*d}((u,v])=\frac1N\sum_{\lfloor uN\rfloor<j\le\lfloor vN\rfloor}r_j .
$$
Tuple entries beyond $N$ cannot contribute when the sum is at most $N$. The floor difference is $N(v-u)+O(1)$. The closed-set portmanteau inequality on $[u,v]$ gives $\nu^{*d}([u,v])\ge K_d(v-u)$, since the closed mass dominates the half-open empirical mass. Apply this to $[u_m,v]$ with $u_m\downarrow u$, $u_m>u$. Their increasing union is $(u,v]$. This works at $u=0$ and $v=1$ and permits atoms at either endpoint. Thus $\nu^{*d}\ge K_d\sigma$, and $\nu/K_d^{1/d}$ is feasible for $\beta_d$. In particular $\ell>0$ and $\ell^d\ge K_d\beta_d$. For $\ell=+\infty$ the bound is immediate.

In probability coordinates, the empirical measure is instead $p_N=\nu_N/(S(N)/N^{1/d})$ and the lattice window mass is divided by $S(N)^d$. At the finite limit $p=\nu/\ell$ the domination level is $K_d/\ell^d$. Conversely, if a weak limit $p$ on such a sequence has level $\lambda>0$, then $\nu=\ell p$ has level $\ell^d\lambda$. The open-set portmanteau inequality on $(u,v)$ gives the lower estimate for the empirical $(u,v]$ with error $o(1)$ for fixed $u,v$. The lower error is uniform over moving endpoints as well. Choose open intervals with endpoints on a finite mesh lying inside each $(u,v]$, losing at most two mesh spacings in length, then let the mesh go to zero. This is the reverse implication for a convergent empirical sequence and its measure domination. A lower bound on total mass alone imposes no interval domination. In particular the transfer proves $\ell\ge(K_d\beta_d)^{1/d}$, and a strict rational sector bound $\beta_d>B_d$ gives $\ell>(K_dB_d)^{1/d}$.

**Paper proof.** The divisor comparison uses exactly this normalization. For $d=hq$ and feasible $\nu$ let $\eta=\nu^{*h}|_{[0,1]}$. All summands are nonnegative, so $\eta^{*q}|_{[0,1]}=\nu^{*d}|_{[0,1]}$, including hits exactly at 0 or 1. Thus $\beta_q\le\eta([0,1])^q\le\nu([0,1])^d$. For $d=4$ and $q=2$ this gives $\beta_4\ge\beta_2$ without a factorial or a squaring of β₂.

For comparison with the registered additive-basis bounds, $d!$ appears through the separate conversion from unordered basis representations to ordered tuples. A strict sector threshold $B_d$ gives a basis ceiling $1/(d!B_d)$. Here $K_d=d!/2$, so the ceiling is $1/(2K_dB_d)$, namely $125/867$ for the cubic threshold and $12500/351321$ or $62500/1756683$ for the two quartic thresholds. The digit-count radicals use $K_dB_d$.

| Source | Cubic β₃ threshold | Quartic β₄ threshold | Claim scope |
|---|---:|---:|---|
| Phase 52, GF-474 | 57/50 | 229/200 | Both digits via the signed interval theorem with Ridout. Exact count radicals $(171/50)^{1/3}$ and $(687/50)^{1/4}$ |
| Phase 54, GF-488 | 231/200 | 117/100 | Quartic inherits the quadratic threshold |
| Phase 55, GF-496, exchange | 289/250 | 117107/100000 | 64 cubic rows, 411 quadratic rows and divisor comparison |
| Phase 65 composition (GF-496 435-leaf Hail cover + β₄ ≥ β₂) | 289/250 | 585561/500000 | Composes GF-496's 435-leaf β₂ > 585561/500000 cover with the divisor comparison β₄ ≥ β₂ (GF-496 itself registers 117107/100000 for β₄) |
| Phase 64, GF-554, as written | 51/50 | 33/32 | Self-similarity certificate used with a Ridout-free carry theorem for ones |

Each β threshold in the table is strict and is **Paper proof** with a **Finite certificate**. The Phase 52 digit application separately has **External input** Ridout. The registry's **Lean-supported paper proof** labels on GF-474, GF-488 and GF-496 cover packages with different Lean subresults. The compact quadratic declarations in those packages have their registered **Kernel-verified** scopes. The displayed higher-degree thresholds and count applications are paper deductions. [GF registry](../../docs/registry/GF.toml) · [Phase 52 §4](../phase52/w2-ex-q-sectors-degree-d-sol.md#L92) · [Phase 54 §3](../phase54/w2-ex-q-conv-astra.md#L70) · [Phase 55 exchange §2](../phase55/w2-ex-q-conv-exchange-astra.md#L38) · [Phase 55 435-leaf review](../phase55/r2-hail-review-grok.md#L15) · [Phase 64 (2.6)](../phase64/w1-wc-wildcard-neon.md#L198)

**Finite certificate.** All three integer gaps below are $a\cdot 10^{6d}-b\cdot m^d$ for radicand $a/b$ and claimed decimal $m/10^6$. The verifier also checks that raising the decimal by $10^{-6}$ puts its $d$th power above the radicand.

| Degree | Exact radicand | Decimal lower bound | Positive integer gap |
|---|---:|---:|---:|
| 3 | $3(289/250)=867/250$ | 1.513653 | 221295025980750 |
| 4 | $12(117107/100000)=351321/25000$ | 1.936159 | 19765169127767375975000 |
| 4 | $12(585561/500000)=1756683/125000$ | 1.936180 | 1887516581692780000000000 |

**Wave IV record correction.** The Phase 64 liminf coefficients 1.4518 and 1.8755 summarize its own weaker β certificates. GF-474 already gives 1.506637 and 1.925292 with Ridout for both binary digits. Candidate P v7 already lists β₂ > 585561/500000 and β₄ ≥ β₂ (lines 65 and 400); with its line-299 arithmetic slip corrected, its signed theorem already implies 1.936180 for both binary digits of √2 + √3 and ∜2 using Ridout (`External input`). Specifically, Candidate P v7 line 299 prints the false equality $12(585561/500000)=351321/25000$: the right side is the 411-leaf radicand and the left side is the 435-leaf radicand, larger by $39/62500$. The same understated quartic β₄ > 117107/100000 also appears in GF-496, Candidate Q v3 (`paper.tex` lines 49, 90, 140; `README` line 10), and Candidate Q v4 (`paper.tex` lines 89, 139; `README` line 11), where the quartic additive-basis ceiling tightens to $< 62500/1756683$ via $\beta_4 \ge \beta_2 > 585561/500000$ (archived papers untouched; Wave IV registers both consequences cleanly). The genuinely new Phase 65 contribution here is removing the Ridout dependency for the positive orientation (binary ones of BC-05, BC-06, and BC-07) at these full Phase 55 constants, not discovering the quartic constant 1.936180 under Ridout. The GF-554 registry phrase “1.45–2.05× binary … over Adamczewski–Faverjon” uses the numerals of the Rivoal comparison in the Phase 64 table; Wave IV should name the comparator and distinguish liminf from limsup if retaining the ratios. Keep the effective elementary carry estimate separate from the compactness-based strict liminf and compare like digit observables. In particular the Phase 64 review already separates digit sum from nonzero count. [Candidate P v7 proof](../../papers/candidate-p-quadratic-binary-digits-v7/paper.tex#L299) · [Phase 64 table](../phase64/w1-wc-wildcard-neon.md#L24) · [Phase 64 referee M1 and M3](../phase64/r1-wc-wildcard-review-opus.md#L59)

The pinned registry, Phase 51–64 notes, candidate manuscripts and certificate records exposed the 435-leaf quartic upgrade and no stronger certified rational threshold in the same normalization for degree 3 or 4. The later higher quadratic targets in BA-256 are failed finite searches. The configured arithmetic-engine catalogue reported a missing data root, so this comparison is scoped to the checked-in evidence. The existing exact sector replays supply the sector evidence. The new verifier independently checks their rational consequences. [BA-256](../../docs/atlas/barriers.toml#L4119) · [Phase 55 verification](../phase55/verification.md)

## 3. Overshoot probe

**Paper proof.** The Phase 64 half-excess estimate can be strengthened to three quarters for $d=3,4$ in the present normalization. Define $D(1)=4$, $D(4)=-2$ and $D(v)=0$ otherwise. Put $P(T)=gD(T/g)$ when $g\mid T$ and zero otherwise. Define the integral charge
$$
Q_j=6T_{j-1}-2T_j+P(T_{j-1})-P(T_j)
   =3R_j+T_j+P(T_{j-1})-P(T_j).
$$
On a settled step with scaled endpoints $x,y$ and $y=2x-3w$, the target is $Q_j/g\ge6+9(w-1)_+$. When $w=0$ the expression is $2x+D(x)-D(2x)$. For $x=1,2,3,4$ it is exactly 6, and for $x\ge5$ it is at least 10. When $w\ge1$ the difference from the target is $y+3+D(x)-D(y)$. For $y=1$, congruence forces $x\equiv2\bmod3$ and $D(x)=0$, giving equality. For $y\ge2$ use $D(x)\ge-2$ and $D(y)\le0$.

For an unsettled step, $Q_j\ge3r_j+1-6g$ by positivity, $R_j\ge r_j$ and the range of $P$. The target $6g+3(r_j-3g)_+$ is at most $3r_j+6g$. Thus the loss on each unsettled step is at most $12g$, even for a large spike at a bad column. The sum of the charges satisfies
$$
4\sum_{U<j\le V} R_j
=\sum_{U<j\le V}Q_j+2(T_U-T_V)-P(T_U)+P(T_V).
$$
There are at most $B+eJ$ unsettled steps. Bounding $T_V$, the potential endpoints and the lower-degree mass as before gives
$$
\sum_{U<j\le V} r_j\ge K_d(V-U)
  +\tfrac34\sum_{U<j\le V}(r_j-d!)_+-O_f(1+S(V)^{d-1}).
$$
No within-run parity loss is needed for this charge proof. The two-cycle $1\to2\to1$ has ordered mass $3g$ per two steps and zero excess, so clean carry trajectories alone permit the old $K_d$. The four-cycle $1\to2\to4\to8\to1$ has weights $0,0,0,5$, mass $15g$ and excess $12g$ in four steps. It attains the coefficient $3/4$ with this leading term. These are witnesses in the abstract positive carry system.

**Paper proof.** Even a genuine convolution can concentrate order-$N$ quadratic collision energy and have excess below the carry error scale. Take an integer $m\to\infty$, $N=m^{2d-1}$ and the support block $A=\{1,\ldots,m\}$. Its ordered convolution $r_A$ has mass $m^d$, at most $dm$ nonzero columns, and maximum at most $m^{d-1}$. Cauchy–Schwarz and the maximum give $m^{2d-1}/d\le\sum_j r_A(j)^2\le m^{2d-1}$. The columns at most $d!$ contribute at most $dm(d!)^2$ to this energy. Yet $\sum_j(r_A(j)-d!)_+\le m^d=N^{d/(2d-1)}=o(N^{(d-1)/d})$ for $d=3,4$. The block is a test of the energy-to-excess inference and does not satisfy the all-interval carry floor. If a contribution of order $N$ to $\sum (r_j-d!)_+^2$ survives on columns where $(r_j-d!)_+\le H$, it yields order $N/H$ in $L^1$ there. Constant-order $H$ gives a linear excess, and $H=o(N^{1/d})$ gives an excess above the carry error on sparse cuts.

**Conditional · Paper proof.** If for every sequence realizing a finite liminf and every fixed $0\le u<v\le1$, the excess sum over $(\lfloor uN\rfloor,\lfloor vN\rfloor]$ is at least $\theta(v-u)N-o(N)$ for a common $\theta>0$, then apply §2 with $K_d+3\theta/4$. An excess only on initial intervals does not give this domination hypothesis. **Open.** The true digit supports still need an $L^1$ excess or a spike bound strong enough for the intended asymptotic. The potential alone yields no increased $K_d$ and no overshoot at the Abel limsup threshold.

## 4. Wave III Lean 4 blueprint

The public entry point can be a finite-interval theorem over $0\le y<1$, with a degree-three or degree-four monic equation $f(y)=C$, nonnegative integer coefficients and irrational $y$. Keep the convolution measure, β bounds and sector certificates out of its hypotheses.

1. Reuse `ClassicalDigitBounds.binaryCoefficient`, `binaryCoefficient_hasSum`, and the public `Phase57QuadraticFamily.binaryOnes_eq_one_count` (plus `Phase64MonicQuadraticAndWindows.wordCount_fract` for the named constants). [Binary coefficient infrastructure](../../NormalityChecker/ClassicalDigitBounds.lean#L550) · [Fractional count lemma](../../NormalityChecker/Phase64MonicQuadraticAndWindows.lean#L55)
2. Define ordered column counts as the cardinality of the filtered functions `Fin h → E_V` with specified index sum and prove independence of the cutoff $V\ge j$. Derive the coefficient series by induction on $h$ via nonnegative sums and the Cauchy product (note `convolution_hasSum` is private in `ClassicalDigitBounds.lean` and must be restated locally). Use the integer recurrence in `ℤ` and prove the real tail identity, positivity and a uniform polynomial cap. A lemma bounding each column by $S(n)^{h-1}$ follows from the injection forgetting the last coordinate. A finite support would give a dyadic rational, so irrationality supplies a late one to populate a tail. [Quadratic carry and tail model](../../NormalityChecker/ClassicalDigitBounds.lean#L608)
3. Bound the bad set by images of lower-length tuples and the single map $(i_1,\ldots,i_{d-1})\mapsto 2i_1+i_2+\cdots+i_{d-1}$. Partition distinct tuples in a good column into sorted representatives and permutations, or prove the corresponding product finset bijection, giving $d!\mid r_j$. Define “settled” by requiring the current column and the previous $e$ columns to be good and in the interval. A non-settled index is either within the first $e$ indices or at distance $0,\ldots,e$ after a bad column. This gives the bound $(e+1)B+e$ without formalizing maximal run lists. Iterate the carry recurrence modulo $g=2^e$ to show divisibility of both endpoints.
4. For the final finite summation use the integer charge of §3. Prove the settled-step inequality by cases $w=0$ and $w\ge1$, with an explicit $x=1,2,3,4$ split in the first case and the modular implication for $y=1$ in the second. Sum over `Finset.Ioc U V`. Use signed arithmetic to avoid truncated subtraction and state the public consequence in the form
   ```lean
   ∃ Cf : ℕ, ∀ U V : ℕ, U ≤ V →
     K * (V - U) ≤
       (∑ j ∈ Finset.Ioc U V, orderedColumn y d j) +
         Cf * (1 + (wordCount 2 1 y 1 V) ^ (d - 1))
   ```
   Here `orderedColumn` is the proposed natural-valued count and `K` is 3 or 12. Keep the stronger scaled integer inequality with $3\sum(r_j-d!)_+$ as a separate lemma. Instantiate the root equations with algebraic identities and one-time proofs of the fractional floors and irrationality. Existing signed quadratic interval lemmas give a structural reference. [Interval infrastructure](../../NormalityChecker/GlobalArithmeticBounds.lean#L2239)
5. A later measure theorem can accept the uniform interval hypothesis and a supplied lower bound for β_d. It needs compactness, weak continuity of convolution and domination at endpoints. Attaching the Phase 55 certificates is a further dependency. This section is an uncompiled design blueprint (not a proved theorem); the existing **Kernel-verified** binary and quadratic lemmas cited here provide reusable components.

## 5. Verifier and receipt

**Finite certificate.** [Standalone verifier](../../scripts/phase65_w1_h_higher_degree_sol.py). The script uses greedy dyadic bisection with rational sign tests on the translated polynomial and strict cell brackets on the original polynomial. It brackets to 416 positions, counts tuples through 384 and compares the convolution against direct product enumeration through 32. It tests 73,920 nonempty intervals per root, including recurrence, tail positivity, congruences, the baseline and the stronger charge. The actual prefixes had 378, 381 and 379 bad columns respectively. None had a settled step in the tested range, so the script exercises settled endpoints and odd-run bookkeeping separately on 315 synthetic intervals and tests 11,094 positive clean edges. The atomic tests check 702 half-open windows with on-grid and off-grid endpoints, both mass rescalings and divisor restriction at 0 and 1. Negative AST fixtures exercise the source guard. This run is deterministic and the finite prefix measurements carry no asymptotic inference.

At base `250deacac3e2a771e6ea40e00ef4a8fb92737f57` on `research/phase-65-classical-repetitions`, remote `main` was `0d3d79ae960faf15d0d405b69c10f8a70c760d14` and an ancestor of the base. Ran both commands on Windows Python 3.13.13 and replayed the same source in memory on Hail Linux Python 3.14.4.

```text
python -I -B scripts/phase65_w1_h_higher_degree_sol.py
python -I -B -O scripts/phase65_w1_h_higher_degree_sol.py
```

Both modes on both hosts returned exit 0, empty stderr and byte-identical stdout. Stdout is 688 bytes (LF). Stdout SHA-256 is `becc75dea11abdcdd9bb2f587b887877eaadfab2032ab6be33aff88515bfceb0`. Source SHA-256 is `e8d931487ceed18978a9c10ba65ec376fe2350b1d3c8d1d086cc3a785b5489bd`. The scoped audit was authored as two LF-only files.
