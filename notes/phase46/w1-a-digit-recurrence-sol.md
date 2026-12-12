# Sparse digit recurrence and quantitative word counts

**Paper proof.** Let $E_b=\prod_{n\ge1}(1-b^{-n})$ for an integer $b\ge2$. Fix a base-$b$ word $w$ of length $L$ other than the two constant extreme words $0^L$ and $(b-1)^L$. Among starts $0\le j<N$ in any fixed residue class modulo $r$, its count in $E_b^3$ is

$$
\frac{\sqrt{2N}\log_b\sqrt{2N}}{r b^L}+O_{b,L,r}(\sqrt N).
$$

The largest gap before position $N$ has order $\sqrt N$. In particular this gives a sharp growing lower count for every mixed binary word of BC-30 and for its aligned power-radix words, including the quaternary digits 1 and 2. GF-04 previously established recurrence and the limiting law for constant extreme words. For BC-28, the digits 1, 2, 3, 5, 6 and 7 of $E_3$ in base 9 each occur $\sqrt{N/3}/2+O(1)$ times in the first $N$ digits. [Theorems 11 and 12](#a6-quantitative-occurrence) · [Phase 20 proofs](../phase20/euler-product.md) · [Exact verifier](../../scripts/phase46_a_digit_recurrence_sol.py)

For $\pi$, $e$, and $\ln 2$, the same paper gives exact occurrence predicates and conditional transfer theorems. The individual priority claims identified below remain **Open** in this investigation. The owner-configured arithmetic catalogue returned no available database on this worktree, so the comparison uses checked-in evidence and the cited primary literature. Cross-provider AI review is not independent human peer review.

## A1. Occurrence benchmarks

Use the greedy expansion of $\{x\}=x-\lfloor x\rfloor$. Digits are indexed starting at 1. For a word $w$ of length $L\ge1$ with base-$b$ integer code $v$ (including leading zeroes), put $M=b^L$ and

$$
C_w(N;x,b)=\sum_{0\le j<N}1\{\lfloor b^{j+L}x\rfloor\bmod M=v\}.
$$

A start $j$ reads digits $j+1,\dots,j+L$. The first $N$ digits alone cover $\max(0,N-L+1)$ such starts. This convention changes a fixed-width prefix count by at most $L-1$. For stride $r$ and phase $0\le a<r$, use $C_w^{r,a}(N)$ for the same count restricted to $j\equiv a\pmod r$. Normalize by $\#\{0\le j<N:j\equiv a\pmod r\}$ when reporting a frequency on that phase. Thus an aligned base-$b^r$ word unpacks into a base-$b$ word of length a multiple of $r$, at stride $r$ and phase zero.

**Lemma 1 (Paper proof).** Recurrence means $C_w(N)\to\infty$, equivalently arbitrarily late hits, since $C_w$ is nondecreasing. A quantitative count is a separate bound valid for all sufficiently large $N$. Positive upper frequency is $\limsup C_w(N)/N>0$ and gives a linear count on a subsequence. Positive lower frequency is $\liminf C_w(N)/N>0$ and gives an eventual all-prefix linear lower bound. Exact limiting frequency includes the case of limit zero. A syndetic occurrence set has a hit in every sufficiently late interval of some fixed integer length and implies positive lower frequency. These implications apply with the same normalization on a fixed phase. A linear lower count alone permits arbitrarily long gaps, as seen by inserting zero-only blocks of length $k$ between one-only blocks of length $k^2$ in a binary sequence and counting the ones.

For the three named constants the weakest individual unresolved property in the targeted scopes is as follows. The benchmark statuses are read against the exact scope in this list.

- **BC-08 $\pi$, BC-09 $\ln 2$, BC-16 $e$, base 2.** The priority individual words are overlapping `00` and `11`. Binary digits and `01`, `10` are already recurrent by irrationality. The quantitative phase-zero occurrences of the staying pairs are separate targets. Taking either `00` or `11` at each success gives a disjunction, covered by Proposition 10A below.
- **The same three constants, base 3.** Each of the three specified digits has the separate recurrence target. Irrationality gives at least two recurrent digits. A proof that an unnamed pair recurs leaves potentially different missing digits at distinct constants.
- **Base 4.** Each of `0`, `1`, `2`, `3` gives a separate target, corresponding to binary `00`, `01`, `10`, `11` at even starts. In particular the known binary transitions may occur on odd starts. Phase-zero recurrence of `0` or `3` would imply its overlapping binary counterpart.
- **Base 10.** The target is recurrence of a specified digit $d\in\{0,\ldots,9\}$. The same formulation applies to arbitrary $b\ge3$. For hexadecimal $\pi$ and binary $\ln 2$ there are direct modular extraction formulas. These bases simplify the certificate generation, while a recurrence proof still needs a uniform return argument. [Benchmarks](../../docs/benchmarks/classical-constants.toml) · [Primary source on the complexity of $e$ and related constants](https://arxiv.org/abs/1205.0961) · [BBP primary paper](https://plouffe.fr/articles/ON%20THE%20RAPID%20COMPUTATION%20OF%20VARIOUS%20POLYLOGARITHMS%20CONSTANTS%201997.pdf)

For the wider roster, distinguish the algebraic BC-01 through BC-07 from the transcendental approximant families. The existing binary digit lower counts of order $N^{1/D}$ for degree $D$ apply to both binary digits by reflection. The algebraic digit-change estimates also give lower counts for the union of changes in every radix, with individual words requiring additional information. The power-radix scope of BC-30 below is separate from the Lambert bounds of BC-37 through BC-41, the lacunary exclusions of BC-33, BC-45, BC-46 and the normality and discrepancy statements for BC-47 through BC-50. For the intrinsic unresolved binary pairs of BC-01 through BC-26 when the constant is known irrational, the starting comparison is the same overlapping versus fixed-phase distinction. For BC-19, BC-20 and the other named examples one should use an irrationality or approximation input only if established for that value. [Binary digit counts](https://www.numdam.org/articles/10.5802/jtnb.457/) · [Bugeaud–Evertse digit changes](https://arxiv.org/abs/0709.1560) · [Permanent roster](../../docs/benchmarks/classical-constants.toml)

## A2. Exact sparse hitting and reproduction

**Theorem 2 (Paper proof).** Let a nonempty rational interval $I$ enclose $x$, with endpoints $l,u$ and explicit upper endpoint convention. Put $s=b^{j+L}$, $A=\lfloor sl\rfloor$, and $B=\lfloor su\rfloor$ for a closed upper endpoint or $B=\lceil su\rceil-1$ for an open one. The lower endpoint can be open on a nondegenerate interval without changing $A$. For $h=A+((v-A)\bmod M)$ the complete classification using only $I$ is

- `missed` if $h>B$.
- `hit` if $h\le B$ and $A=B$.
- `unresolved_boundary` otherwise.

The possible integer floors are exactly $A,A+1,\ldots,B$. Consecutive integers belong to different classes modulo $M\ge2$, so a nontrivial range permits disagreement whenever it permits $v$. This also works for negative centers and boxes crossing integers. A union of words replaces the congruence by a residue-set test on the same range. Requiring specified hits at several positions in one enclosure amounts to taking the floor at the greatest inspected depth and projecting its consecutive candidate integers onto each condition. This permits shared unknown carries to be treated jointly.

**Corollary 3 (Paper proof).** Fix an irrational $x$ with rational enclosures of arbitrarily small diameter available on demand. Then $C_w(N)\to\infty$ if and only if for every $K$ some certified `hit` has $j\ge K$. Indeed, a true hit lies in the interior of its depth-$(j+L)$ cell by irrationality. Any sufficiently narrow enclosure certifies the hit. This quantifier also works on each phase separately. A fixed prescribed schedule of centers and boxes has the same completeness only when it supplies enough qualifying windows. To obtain a lower count at $N$ sum certified distinct starts, using a union rather than adding duplicated receipts. If certifiable prefix horizons $N_i$ increase to infinity with $N_{i+1}/N_i\le H$, then bounds $C_w(N_i)\ge cN_i^\delta$ imply $C_w(N)\ge cH^{-\delta}N^\delta$ eventually. For $c\log N_i$ the interpolation loses at most $c\log H$, and the same argument handles $C_w(N_i)/\log N_i\to\infty$. With no ratio bound the exact interpolated guarantee on $[N_i,N_{i+1})$ is the count at $N_i$.

**Lemma 4 (Paper proof).** For $R=A_0/Q$ in lowest terms write $Q=qQ_0$, where $Q_0$ is supported on the prime divisors of $b$ and $\gcd(q,b)=1$. Put $a_0=\min\{a:Q_0\mid b^a\}$ and $r_j=(A_0(b^{a_0}/Q_0)b^{j-a_0})\bmod q$ for $j\ge a_0$. Compute $k=\lfloor Mr_j/q\rfloor$ and the distances $d_-=r_j/q-k/M$ and $d_+=(k+1)/M-r_j/q$. For $x-R\in[e_-,e_+]$ a sufficient guard for code $k$ is

$$
d_-+b^j e_-\ge0,\qquad b^j e_+<d_+.
$$

The second inequality may be weak if the upper error bound is strict. The inequalities say that the scaled real interval remains in the rational phase's cylinder. The floor-range test also detects movement into a different single cylinder. If $q>1$ then neither cell distance is less than $1/(Mq)$, since the residue is a unit and $q$ is prime to $M$. A one-sided bound spends only the corresponding distance. The recurrence is $r_{j+1}=br_j\bmod q$. Given $t>0$ with $b^t\equiv1\pmod q$, one protected residue hit reproduces at offsets $it$ as far as the guard lasts, or at steps $\operatorname{lcm}(t,r)$ to remain in a given phase. A shorter direct hit uses an explicit modular exponent or a searched short segment with first-hit offset. This is a sufficient residue test on the actual numerator, even when the full order is far larger than the valid window. [Phase 45 guarded approximants](../phase45/w1-de-order-classical-sol.md)

**Lemma 5 (Paper proof).** For $1\le v\le M-2$ one rational interval of width $<b^{-(N+L-1)}$ can leave at most two ambiguous indicators for starts $0\le j<N$. The two boundary types have numerators $v$ and $v+1$ modulo $M$. For $t\in\{v,v+1\}$ the inverse boundary has exact base-$b$ denominator depth $j+L-\nu_b(t)$, where $\nu_b(t)=\max\{h:b^h\mid t\}$. Adding multiples of $M$ preserves this valuation, including composite $b$. The interval meets at most one point of the common grid. Each boundary type determines at most one shift at that point. If $\nu_b(v)=\nu_b(v+1)$ the bound is one, since the two types at the same shift are disjoint. For extreme words one boundary type is zero modulo $M$ and may be shared by all shifts. In binary an interval about zero with radius $<2^{-(N+1)}$ leaves all `00` starts ambiguous. Splitting at the common boundary or proving a one-sided margin addresses that particular ambiguity. [Phase 45 transition count](../phase45/w1-de-order-classical-sol.md)

**Conditional.** For each of $\pi,e,\ln 2$ an explicit sufficient next estimate for a specified digit or pair is a proof of the following form. Given $K$, choose a section index and a return $j\ge K$ in its guarded interval such that the exact residue and the directional error satisfy Lemma 4 for the desired code. Use Machin and BBP boxes for $\pi$, factorial and alternating Padé boxes for $e$, and atanh and positive Legendre-error boxes for $\ln 2$. The Legendre column at $\ln 2$ has $U_0=1,U_1=3,V_0=0,V_1=2$ and recurrence $(n+1)W_{n+1}=3(2n+1)W_n-nW_{n-1}$. The ratio $V_n/U_n$ has nonnegative error bounded by $1/(5^nU_n)$ using $t(1-t)/(1+t)\le1/5$ in its integral. The diagonal Padé row at $1$ has previous values $(D_0,E_0)=(1,1)$ and $(D_1,E_1)=(1,3)$, determinant $2(-1)^{n-1}$ and error between the signed beta-integral bounds with factors 1 and 3. One may intersect boxes for a stronger finite guard. The same choice of sections need not control arbitrary $K$ and arbitrary $v$ at once. At small order the Machin–BBP intersection recovers the 23-place example in Phase 45. The finite-window result below checks much later positions. [Derivations of the approximants](../phase45/w1-de-order-classical-sol.md)

## A3. Restricted digits and arithmetic obstructions

**Theorem 6 (Paper proof).** Write $D=\{0,\ldots,b-1\}\setminus\{d\}$ and $K_D=\{\sum_{i\ge1}a_i b^{-i}:a_i\in D\}$. For irrational $x$, eventual avoidance of $d$ is equivalent to $\{b^Jx\}\in K_D$ for some $J\ge0$. For a finite length-$m$ test let $v$ range over the integer codes of $D^m$. The closed hull with prefix $v$ is

$$
b^{-m}\left[v+\frac{\min D}{b-1},\ v+\frac{\max D}{b-1}\right].
$$

The hulls at each depth form a nested sequence of finite unions whose intersection is $K_D$. The first claim uses uniqueness of irrational expansions. For the second claim, each hull has diameter at most $b^{-m}$ and contains a point of $K_D$. A point in all unions therefore has distance zero to the compact set $K_D$. In particular, a compact box disjoint from $K_D$ fails a finite hull test. The equivalent finite word-feasibility test at a fixed range of positions uses the candidate floors of Theorem 2 and tests their residues for membership in $D^m$. If there is no such residue, one occurrence somewhere in the range is certified even if no individual start is certified. For a compact box after shift $J$, project modulo one, retaining the closed hull endpoint $1$ or treating the two images separately at a wrap. A guard excluding rational endpoints also permits the greedy half-open cylinders directly.

**Barrier 7 (Paper proof).** For any $b\ge3$, any excluded $d$ and any admissible finite prefix in base $b$, there are transcendental extensions that eventually omit $d$ and transcendental extensions that contain every word infinitely often. For avoidance use any two permitted digits and all their infinite choices, omitting the countable algebraic reals. For recurrence prescribe every finite word infinitely often in successive reserved blocks while leaving infinitely many free binary choices. The same obstruction holds for either individual missing binary pair `00` or `11`: the concatenation of `01` and `11` avoids `00`, and the reflected construction avoids `11`. For any specified base-4 digit two of the other three digits give an analogous aligned counterexample. In particular a finite collection of nondegenerate local intervals around an irrational target, including exact finite digit tests and simultaneous two-sided enclosures, leaves possible completions of both types if it contains a cylinder about the target.

**External input.** The avoiding examples can even be chosen with unrestricted irrationality exponent $2$. Use the two-map self-similar set on the chosen radix digits (radix 4 for the aligned or overlapping binary-pair construction), with uniform self-similar measure. The maps are distinct, have distinct fixed points, and satisfy the open set condition on $(0,1)$. In dimension one the Kleinbock–Lindenstrauss–Weiss theorems on self-similar measures and extremality give exponent at most $2$ almost everywhere. Dirichlet gives the reverse inequality and the measure is nonatomic, so transcendental choices have full measure. Rational prefix scaling and translation preserve the exponent. This obstruction concerns the exponent input alone. [Kleinbock–Lindenstrauss–Weiss, Theorems 1.1 and 2.2](https://www.math.stonybrook.edu/~mlyubich/Archive/Stock/Weiss.pdf)

**Barrier 8 and sufficient orbit test (Paper proof).** Demand a unit numerator in a fixed class modulo $p$ and denominators $p^h$ for a prime $p\nmid b$. In any nonempty open interval rationals with this protection exist for every sufficiently large $h$, since their spacing is $p^{1-h}$. Thus finite pole location or a fixed unit congruence does not constrain a fixed late cylinder by itself. Likewise $|A_1/Q_1-A_2/Q_2|\ge1/(Q_1Q_2)$ from a nonzero determinant compares spacing and widths. An exclusion via the determinant needs an additional bound on the feasible prefix or the actual location of the interval. Positive coefficients give one-sided errors, and signed carry conservation gives equations of the kind in Theorem 9, while either alone still admits avoiding examples.

For a positive use of protection, suppose a guarded window gives $H$ consecutive distinct residues modulo $q$ and the length-$m$ word at each start transfers. Each grid cell holds at most $\lceil q/b^m\rceil$ residues. If all these words avoid $d$, then

$$
H\le (b-1)^m\lceil q/b^m\rceil .
$$

The same argument works on a phase using the order of $b^r$. For $m\asymp\log_b q$ near $b^m=q$ this counting route needs a window of size at least order $q^{\log_b(b-1)}$ to force a hit. Post-clearing windows of length $O(\log q)$ with only this information do not reach it. At bounded $m$, repetitions inside cells make the bound even larger for growing $q$. The lower-cost alternative is to exploit an explicit residue inequality at an unbounded sequence of starts, or a uniform intersection that rejects all permitted prefixes. This identifies the additional arithmetic estimate for the proposed models. [Phase 45 local-window obstruction](../phase45/w1-de-order-classical-sol.md)

## A4. Stationary polytopes and rational dual proofs

**Theorem 9 (Paper proof).** Let $f_N$ be an empirical vector of fixed-width word masses or finite-state transition masses along the actual arithmetic orbit. Suppose every large-$N$ cluster point lies in the nonempty rational polytope

$$
P=\{f\ge0:Af=u,\ Bf\ge v\},\qquad \mathbf 1\cdot f=1.
$$

Include normalization in $A$. For each word edge of the shift graph, the two projected endpoint marginals agree in the limit, since the two finite counts differ by endpoint terms of magnitude at most one per state. A fixed phase requires a shift by the sampling stride, or a state that includes the phase and the full periodic cycle. If $g$ is a nonnegative rational vector measuring the target mass, then exclusion of $P\cap\{g\cdot f=0\}$ is equivalent to a dual certificate with rational free $\alpha$ and rational $\beta\ge0$ such that

$$
A^T\alpha+B^T\beta\le g,\qquad c=u\cdot\alpha+v\cdot\beta>0.
$$

Indeed compactness gives a positive attained minimum for the primal, and finite-dimensional rational linear programming duality gives rational multipliers with that optimum. Conversely the coordinatewise inequality gives $g\cdot f\ge c$, and passing to the cluster point of a subsequence realizing the liminf proves the lower-frequency bound. One may avoid formalizing LP duality in Lean by checking the explicit linear combination. A mass on an abstract shift graph or a stationary carry distribution is a feasibility witness for the relaxation. To draw a conclusion about $x$, one must prove the particular rows for every actual cluster point.

Three exact duals follow. In each case the stated primal vector or edge masses attain the lower bound over the abstract constraint system.

- **Binary pair endpoints.** Use order $00,01,10,11$, equality rows $U=(1,1,1,1)$ with rhs 1, $F=(0,1,-1,0)$ and $S=(1,0,0,-1)$ with rhs 0. Use inequality row $B=(0,-1,-1,0)$ with rhs $-3/4$. For $00$ and $11$ use $\alpha=(1/2,0,\pm1/2)$ and $\beta=(1/2)$, giving $1/8$ in both cases. The primal witness is $(1/8,3/8,3/8,1/8)$. The row $S$ needs an actual marginal balance or a proved complement symmetry. Flow alone only gives $F$.
- **Ternary digit endpoints.** Let $s=f_0+f_2$ and $t=f_2-f_0$. Use the normalization equality and inequality rows $s,-s,t,-t$ with rhs $(1/3,-2/3,-1/6,-1/6)$. With free normalization multipliers $(0,1,0)$ for the three separate objectives, use the respective inequality multipliers $(1/2,0,0,1/2)$, $(0,1,0,0)$, $(1/2,0,1/2,0)$. The respective bounds are $1/12,1/3,1/12$ and the primal witnesses are $(1/12,2/3,1/4)$, $(1/3,1/3,1/3)$ and $(1/4,2/3,1/12)$. Here $s$ is the second moment about 1 and $1+t$ is the mean, so the input is two bands for moments.
- **Binary addition with carries.** If $x+y=z$, write $a_j,d_j,z_j$ for their digits at position $j+1$, and $c_j=\lfloor\{2^j x\}+\{2^j y\}\rfloor$. The exact digit equation is $a_j+d_j+c_{j+1}=z_j+2c_j$. Use the state edge $(a,d,z,c,c')$ satisfying this equation, with equalities total mass 1 and $E(c'-c)=0$. Use inequality rows $E a\ge2/5,E d\ge2/5,-E c\ge-3/5$. The objective $E z$ has dual $\alpha=(0,1)$ and $\beta=(1,1,1)$ giving $1/5$. Put masses $(2/5,1/5,1/5,1/5)$ on $(0,0,0,0,0),(0,1,0,1,1),(1,0,0,1,1),(1,1,1,1,1)$, respectively. These are closed-loop states of the coarse carry projection. The example is a lower-frequency theorem only when the three marginal inequalities are established for the actual triple.

The same duals work with finite residual bounds. If $\lvert (Af_N-u)_i\rvert\le\epsilon_i$ and $(Bf_N-v)_j\ge-\eta_j$, then $g\cdot f_N\ge c-\sum_i|\alpha_i|\epsilon_i-\sum_j\beta_j\eta_j$. To record a Farkas separation of the zero-mass face, append $g\cdot f\le0$ and subtract this new inequality from the certified positive bound using multiplier 1. A feasible zero-mass vector deletes the proposed separation obligation only at that relaxation level.

## A5. Information thresholds and phases

Write $H$ for Shannon entropy using natural logarithms and $h_2(t)=-t\log t-(1-t)\log(1-t)$. **External input.** The aligned fixed-block-entropy characterization of lower finite-state dimension gives $\dim_{\rm FS}(x;b)=\inf_m\liminf_k H(p_{m,k})/(m\log b)$, with $p_{m,k}$ the empirical distribution of the first $k$ aligned length-$m$ blocks. The overlapping characterization gives the same dimension and implies invariance under a fixed digit shift. [Bourke–Hitchcock–Vinodchandran](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf) · [Kozachinskiy–Shen](https://kozmath.github.io/papers/1701.09060.pdf)

**Theorem 10 (Paper proof).** Put $\delta=\liminf_N C_w(N)/N$. Let $a_m$ be the number of length-$m$ strings avoiding $w$ internally, with $m\ge L$. Along a subsequence attaining $\delta$, the fraction of bad aligned $m$-blocks is at most $m\delta+o(1)$, since each bad block uses at least one distinct start. For $0<a_m<b^m$ this yields the finite-block upper bound

$$
\dim_{\rm FS}(x;b)\le\frac{1}{m\log b}
\max_{0\le p\le\min(1,m\delta)}
\big[h_2(p)+(1-p)\log a_m+p\log(b^m-a_m)\big].
$$

The proof conditions the empirical entropy on the bad-block flag and bounds the two conditional entropies by the logarithms of their support sizes. A missing condition with no bad blocks at width $m$ just gives $\log a_m/(m\log b)$. If $\delta=0$, letting $m$ increase gives $\dim_{\rm FS}\le h_{\rm avoid}/\log b$, where $h_{\rm avoid}=\inf_m (\log a_m)/m$ by submultiplicativity. The contrapositive forces positive **lower** frequency for each word whose threshold is strictly below the dimension. The count $a_m$ is the number of length-$m$ paths in the prefix automaton for $w$ that never complete a match. Its entropy is the log of the maximal reachable spectral radius, by the finite path-count growth law. The threshold is attained when the maximal entropy is positive: a maximal component in the shift graph admits the Perron Markov law with entropy equal to the log spectral radius, and the ergodic theorem on that component gives a generic point with these overlapping frequencies. Its finite-state dimension equals the entropy rate by the overlapping characterization. This shows sharpness of the strict threshold.

For a single digit the threshold is $\log_b(b-1)$ and the exact bound at width 1 is $\dim_{\rm FS}\log b\le h_2(\delta)+(1-\delta)\log(b-1)$ by taking the subsequence of minimal digit frequency. A uniform source on the $b-1$ surviving digits attains the threshold for $b\ge3$. For either binary `00` or `11`, the avoiding counts are Fibonacci numbers $F_{m+2}$, so the overlapping threshold is $\log_2((1+\sqrt5)/2)$. To see this recurrence, for `11` split by the initial bit: a leading zero allows any avoiding suffix and a leading one requires a following zero. Reflect for `00`. For one missing *aligned* quaternary digit the threshold in base-2 units is $\log_4 3$, strictly larger. Strictness follows from $((1+\sqrt5)/2)^2<3$.

For $B=b^r$, grouping preserves lower finite-state dimension. Aligned $m$-blocks in base $B$ are precisely aligned $rm$-blocks in base $b$, with the same normalization. Restricting the base-$b$ infimum to multiples of $r$ does not change it: any block length $m$ can be replaced by $rm$, whose normalized aligned liminf is at most that at $m$. To verify this use entropy subadditivity over the $r$ slots of an $rm$-block and concavity under the average of their marginals. Exact multiples suffice for the liminf, since rounding off at most $r-1$ lower-width blocks changes empirical frequencies by $o(1)$. A word in the grouped system therefore has its entropy threshold on the chosen aligned phase. The binary sequence obtained by concatenating independent uniform blocks `01` and `10` has, almost surely, positive overlapping lower frequency of `00` and `11`, yet both are absent on phase zero. This follows from the block law of large numbers applied to successive block pairs, or to the two independent subsequences of disjoint pairs. Thus a transfer in the opposite direction needs phase-specific information.

## A6. Quantitative occurrence

**Proposition 10A (Paper proof, regular avoidance with simple cycles).** Fix a finite family $\mathcal F$ of words of a common width $L$. In the de Bruijn graph on $(L-1)$-words retain edges avoiding $\mathcal F$. Suppose every strongly connected component that contains a directed cycle consists of one simple cycle as an internal edge graph. If $x$ is irrational with finite irrationality exponent, then $R(N)=\sum_{w\in\mathcal F} C_w(N)$ is $\gg\log N$. In particular for the principal three constants the binary union `00` or `11` has this lower count: on avoiding both words the digits alternate. For $\pi$ the published Zeilberger–Zudilin bound suffices, for $\ln 2$ a finite measure of Zudilin already suffices, and for $e$ one can use $\mu(e)=2$. If $x$ is irrational algebraic then $R(N)\gg (\log N)^{3/2}/\sqrt{\log\log N}$, by applying Bugeaud–Evertse to a single integer multiple of $x$. These are counts of the union. [Zeilberger–Zudilin](https://arxiv.org/abs/1912.06345) · [Zudilin](https://www.math.ru.nl/~zudilin/PS/pi.pdf) · [Adamczewski](https://arxiv.org/abs/1205.0961) · [Bugeaud–Evertse, Theorem 3.1](https://arxiv.org/abs/0709.1560)

*Proof.* For any $\mu'>\mu(x)$ there is a constant $c>0$ with $|x-p/q|\ge c q^{-\mu'}$ for all rationals $p/q$. A periodic segment with preperiod $u$ and period at most $V$ copied through digit $v$ gives a rational with denominator at most $b^u(b^V-1)$ and error at most $b^{-v}$. Thus $v\le\mu' u+O_{b,V,x}(1)$. An avoiding path crosses at most $V$ components, where $V$ is the number of graph vertices. Each component traversal is a periodic segment or a bounded bridge, since the directed graph of components is acyclic. Iterating the endpoint bound at most $V$ times shows that an avoiding stretch beginning at $u$ ends by $K(u+1)$ for a fixed $K>1$. Thus successive occurrences of the union have at most geometric spacing, giving the logarithmic count. Components with branching cycles need extra information: for one forbidden binary pair the avoiding graph contains two return choices and the exponent-2 examples in Barrier 7 apply.

For the stronger bound put $m=b^{\operatorname{lcm}(1,\ldots,V)}-1$. Each periodic segment occupying digits $u+1$ through $v$ gives $\|b^u m x\|\le m b^{-(v-u)}$, since $m$ clears the period denominator. Choose a fixed integer $s$ with $b^s>m$. The first $\max(0,v-u-s)$ digits of $\{b^u mx\}$ are all zero or all $b-1$, according to the side of the nearest integer, by the stated distance bound. The initial $N$ emitted digits (from the edges at starts $0,\ldots,N-1$, skipping the first $L-1$ digits) split into at most $V(R(N)+1)$ periodic sections and $O_V(R(N)+1)$ exceptional digits, by cutting at forbidden edges and component changes. Each periodic section contributes only $O_{b,V}(1)$ changes to the expansion of $mx$, including its seam and its last $s$ digits. Thus the total digit changes through $N$ in $mx$ are $O_{b,L,V}(R(N)+1)$. Since $mx$ is irrational algebraic, the published lower bound transfers to $R(N)$. For the binary alternation example the single multiplier is $m=3$.

**Theorem 11 (Paper proof, sharp word count for Euler's cube).** Let $b,r,L,w$ be as above, $0\le a<r$, and $w$ neither $0^L$ nor $(b-1)^L$. Then

$$
C_w^{r,a}(N;E_b^3,b)=\frac{\sqrt{2N}\log_b\sqrt{2N}}{r b^L}+O_{b,L,r}(\sqrt N).
$$

On that phase there is a hit in $[u,u+O_{b,L,r}(\sqrt u)]$ at every sufficiently large $u$. There are also start intervals of length $\gg\sqrt u$ beginning at arbitrarily large $u$ with no hit, so the gap order is sharp. In base $B=b^r$ the formula for an aligned length-$k$ word uses $N\mapsto rN$, $L=rk$ and $a=0$. The two excluded words already have positive limiting frequency from the two signs of long runs. **External input.** Jacobi's identity gives the series $E_b^3=\sum_{n\ge0}(-1)^n(2n+1)b^{-T_n}$, with $T_n=n(n+1)/2$. [Jacobi identity via the triple product](https://dlmf.nist.gov/20.5) · [GF-04](../phase20/euler-product.md)

*Proof.* Scale by $b^{T_n}$. The tail after the $n$-th term has sign $(-1)^{n+1}$ and magnitude less than one for $n\ge4$, by the alternating series estimate and $(2n+3)b^{-(n+1)}<1$. The effective signed coefficient for integer flooring is therefore

$$
A_n=(-1)^n(2n+1)-1_{n\ {\rm even}}
=\begin{cases}2n & n\ \text{even},\\-(2n+1)& n\ \text{odd}.\end{cases}
$$

If a word ends at position $J=T_n-h$ with $J-L\ge T_{n-1}$ and $h\ge0$, all earlier terms in the floor of $b^J E_b^3$ are divisible by $b^L$. Since $\lfloor \lfloor y\rfloor/m\rfloor=\lfloor y/m\rfloor$ for positive integral $m$, including negative $y$, the code is exactly

$$
\left\lfloor A_n/b^h\right\rfloor\bmod b^L.
$$

The $L-1$ seam positions just after each $T_{n-1}$ cost $O_L(1)$ per gap. Let $M$ now denote the largest $n$ with $T_n\le N$. Count word ends through $N$ first, which differs from counting starts below $N$ by $O_L(1)$. Choose $H=\lceil\log_b(2M+4)\rceil$. For $n\le M+1,h\ge H$, the code away from the seams is either zero or $b^L-1$. Thus a word under consideration has no interior hits at those offsets. In the last partially included gap, at most $H+L$ ends can count. In the completed gaps replace the true offset range by the rectangle $1\le n\le M,0\le h<H$. The seams cost $O_L(M)$ and all invalid offsets near the initial small gaps cost $O_{b,L}(H^2+1)$, since $n<h+L$ implies $n<H+L$. Both error costs are $O_{b,L}(M)$.

Fix a class $n\equiv c\pmod{2r}$. The end phase imposes $h\equiv T_c-a-L\pmod r$ since $J-L$ is the start. On the class, $A_n$ is an arithmetic progression of step $4r$ or $-4r$. For fixed $h$ its reduction modulo $b^{h+L}$ runs through one residue class modulo $g=\gcd(4r,b^{h+L})$ with period $b^{h+L}/g$. For all sufficiently large $h$, depending on $b,r$, we have $g\mid b^h$. Every consecutive cylinder interval of $b^h$ residues then contains exactly $b^h/g$ of these points. A full progression period produces code $w$ in fraction $b^{-L}$. The discrepancy from this fraction over the available $n$ in the class is at most one period and hence $O(b^{h+L})$. Summing these errors over $h<H$ and the fixed $2r$ classes costs $O_{b,L,r}(M)$ by geometric summation. For each class there are $H/r+O_{b,r}(1)$ permitted $h$, and the class contains $M/(2r)+O(1)$ indices. The omitted small offsets cost $O_{b,r}(M)$. The main term is $MH/(r b^L)$. Substituting $M=\sqrt{2N}+O(1)$ and $H=\log_b M+O_b(1)$ proves the formula.

For the upper gap bound take a single $c$ and a single sufficiently large fixed $h$ of the required congruence. At least one class residue in each finite period gives $w$ and for large $n$ its word avoids the seams. The successful $n$ therefore have bounded gaps, so the gaps in the triangular positions are $O(\sqrt u)$. Conversely, in gap $(T_{n-1},T_n]$ every interior end with $h\ge\lceil\log_b(2n+2)\rceil$ gives a constant extreme word. This provides unhit intervals of length $n-O_{b,L}(\log n)$, including after restriction to any fixed phase. This proves both gap claims. The argument also gives an explicit uniform return construction via the fixed-$h$ progression, with no recurrence inference from the finite experiment.

**Theorem 12 (Paper proof, BC-28 in bases 3 and 9).** For $E_3$ in base 9 the digits $d\in\{1,2,3,5,6,7\}$ each have count $\tfrac12\sqrt{N/3}+O(1)$ in the first $N$ places and successive gaps of order $\sqrt N$ at position $N$. Digit 4 is absent. The counts for 0 and 8 are $N/2+O(\sqrt N)$ each. In base 3 itself the count of digit 1 is $2\sqrt{N/6}+O(1)$, strengthening the listed upper bound to an asymptotic. [GF-03 digit blocks](../phase20/euler-product.md#1-the-pentagonal-expansion-and-the-exact-digits) · [BC-28](../../docs/benchmarks/classical-constants.toml)

*Proof.* The GF-03 formula starts with ternary `1200` and then has blocks $1\,0^{2j}\,2^{4j}\,1\,2^{2j+1}\,0^{4j+2}$ at one-based positions $a_j=j(6j-1)$ for $j\ge1$. Each block has two isolated markers equal to 1. Grouping into base 9 pairs uses odd one-based starting positions. The first marker lies at $a_j\equiv j\pmod2$ and the second at $a_j+6j+1\equiv j+1\pmod2$. For odd $j$ the first marker contributes `10` and the second `21`. The `02` and `20` run boundaries start at $a_j+2j$ and $a_j+8j+2$ and both qualify. For even $j$ the first and second markers contribute `01` and `12`, with the first pair crossing into the block from the preceding zero. Both run boundaries are then unaligned. The first four digits contribute only an initial correction. All other pairs are `00` or `22` and no `11` exists. Each rare digit appears once in every two blocks, with at most one occurrence left undetermined by the last partial block. There are $\sqrt{N/3}+O(1)$ blocks up to ternary position $2N$, by the formula for $a_j$, and their lengths are linear in $j$. This proves the counts and gap estimates. The ternary digit 1 contributes two per block up to depth $N$. Finally, apart from the $O(\sqrt N)$ rare pairs, each 0 or 2 lies in an identical pair, so the ternary counts from GF-03 give the base-9 extreme counts.

## T2. Adapter predicates and witness format

All endpoints and coefficients below are reduced fraction strings or integers. A `box` stores a closed lower endpoint and a flagged upper endpoint. Source rows must establish a valid enclosure, and empty intersections are invalid inputs. Window certificates state explicitly whether they certify a start or only the presence of some start. The prefix feasibility search can enumerate for small $m$, or use a lexicographic digit automaton to find the smallest accepted code in each piece of the projected cyclic integer interval. A cyclic range splits into at most two linear ranges unless it already covers every residue. A finite miss is a statement about the inspected start or window. The final status requires a separately justified universal quantifier.

```json
{
  "version": 1,
  "common": {"base_min": 2, "start_min": 0, "word_length_min": 1,
    "phase_fields": ["stride", "phase"], "phase_check": "start mod stride = phase"},
  "box": {"fields": ["lo", "hi", "upper_closed", "source", "source_index"],
    "intersection": "max(lo), min(hi), conjunction of upper_closed at minimal hi"},
  "start": {"fields": ["start", "word_code", "word_length", "box"],
    "scale": "base^(start+word_length)", "modulus": "base^word_length",
    "A": "floor(scale*lo)", "B": "upper_closed ? floor(scale*hi) : ceil(scale*hi)-1",
    "H": "A + ((word_code-A) mod modulus)",
    "hit": "H <= B and A = B", "missed": "H > B",
    "unresolved_boundary": "H <= B and A < B"},
  "avoidance": {"fields": ["start", "window_length", "forbidden_digit", "box"],
    "excluded": "no permitted length-window_length digit code in floor range modulo base^window_length"},
  "orbit": {"fields": ["approx_num", "approx_den", "error_lo", "error_hi", "clearing",
      "unit_den", "return_start", "residue", "word_code", "word_length"],
    "check": "Lemma 4 directional inequalities and residue recurrence"},
  "uniform_arithmetic_occurrence_construction": {
    "fields": ["quantified_input", "index_map", "start_map", "guard_proof", "return_proof"],
    "statement": "for every lower start bound K, maps produce a valid witness at start >= K",
    "evidence": "Paper proof or Conditional with hypotheses, plus optional finite replay"},
  "stationary_dual": {"fields": ["A", "u", "B", "v", "g", "alpha", "beta", "margin"],
    "check": "beta >= 0; transpose(A)*alpha+transpose(B)*beta <= g; margin = u*alpha+v*beta > 0"}
}
```

**Finite certificate.** The exact Python replay checks the box predicates and directional guards, endpoint multiplicity bound, finite avoidance search, all dual coordinates and their sharp primal witnesses, the signed cube floor identity, the phase-cell residue counts, finite alternation transfer and the ternary pentagonal block grouping. It certifies the first 800 ternary digits of $E_3$ from the pentagonal series and compares them with the GF-03 blocks. Each of the twelve classical windows for $\pi,e,\ln 2$ at starts 256 through 319 certifies all binary pairs or all base-3, base-4 or base-10 digits as appropriate. For example, the certified binary pair histograms in code order are $(22,15,14,13)$, $(13,16,15,20)$ and $(16,14,15,19)$, respectively. These are finite counts for actual enclosures, with no model frequencies inferred from them. [Verifier](../../scripts/phase46_a_digit_recurrence_sol.py)

## L4. Lean targets and conclusion scope

1. Prove the feasible floor-range lemma and the trichotomy on integers first. Transfer from real half-open intervals using the existing floor and fractional-part definitions. Clear all denominators in the directional guard using `protected_grid_word_step` and `taylor_transition_cylinder` as local precedents. [ArithmeticBalance.lean](../../NormalityChecker/ArithmeticBalance.lean)
2. Formalize the window count lower bound using finite unions of starts and the phase sampling map. Formalize the avoidance residue test by a bounded decidable predicate on $D^m$, then prove the hull criterion on reals separately.
3. For L4, prove the finite endpoint telescoping and projected carry identity, then a scalar dual inequality over rational vectors with nonnegative coordinates. Include finite residuals so each of the concrete examples can use `norm_num` on row combinations. Real cluster-point compactness is a separate extension and LP completeness can follow later.
4. Formalize signed triangular flooring in the series model in `EulerPentagonal.lean`, using integer floor division for the negative coefficients. The finite CRT step just needs the gcd period and equal cell sizes. Keep Jacobi's product identification as the named external input until it is supplied in Lean. [EulerPentagonal.lean](../../NormalityChecker/EulerPentagonal.lean)
5. For entropy, first prove the finite flag-decomposition inequality and the aligned multiples argument. Transfer to lower finite-state dimension with an explicit entropy characterization and use a finite integer recurrence before the Fibonacci or spectral-radius threshold.

The quantitative results are the BC-30 word count and gap law, the BC-28 counts, and the regular-avoidance growth bound under the stated Diophantine inputs. Other outcomes include an exact sparse certificate criterion, structural exclusions for several proposed inputs, and rational frequency bounds conditional on stationary arithmetic constraints. No individual unresolved digit recurrence claim for $\pi$, $e$, or $\ln 2$ is changed by the finite certificates. The proofs and replay have no new kernel-verified declarations.
