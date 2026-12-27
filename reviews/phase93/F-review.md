# Phase 93 Package F · Independent proof and code review

**REVISE** · **0 Blocker, 2 Major, 8 Minor**

**The fair-input result passes.** For every weak* random-cut limit in §1.1, every sequence of deterministic admitted starts and each of the three fair sampling directions, Theorem 3.4 gives at least $2r-26$ bits of joint slope entropy for $(3,1),(5,1)$ at every $r\ge4$. Its general $2r-O(1)$ version and Corollary 3.5 also pass. This discharges the fair regime of GF-659 at **Paper proof** level. The two major findings concern which constraints the obstruction examples satisfy. Neither enters the proof of Theorem 3.4.

I reviewed commit `34afac8bdacda8e45d3f0e703d6436583d6d5457`, tree `c97628701b08396432bc47ca00adcbd413ed6c34`, in a clean review worktree. All line numbers refer to the pinned [proof](../../notes/phase93/Coupled/README.md) or [verifier](../../notes/phase93/Coupled/verify.py). I also checked the [output](../../notes/phase93/Coupled/expected.txt), [attributes](../../notes/phase93/Coupled/.gitattributes), [instructions](../../AGENTS.md), [dispatch §F](../../docs/phase93-dispatch.md), [GF-659](../../notes/phase92/Partners/README.md), its [controls](../../notes/phase92/Partners/Controls.md) and [editing bridge](../../notes/phase92/Partners/Editing.md), and the [single-partner proof](../../notes/phase91/Transducers/README.md).

| Obligation | Blocker | Major | Minor | Assessment |
| --- | ---: | ---: | ---: | --- |
| §1 cut limits, balance and escape | 0 | 0 | 1 | Pass with Fourier qualification |
| §2 test function and wave | 0 | 1 | 1 | Restrict the sharpness claim |
| §3 opening and Lemma 3.1 | 0 | 0 | 1 | Kernel passes |
| §3 Lemma 3.2, parabolic ABP | 0 | 0 | 1 | Pass up to a null endpoint |
| §3 Lemma 3.3, gambler's ruin | 0 | 0 | 0 | Pass |
| §3 Theorem 3.4, stationary pairing and constants | 0 | 0 | 0 | Pass |
| §3 small precisions | 0 | 0 | 1 | Trivial bounds cover the mismatch |
| §3 general multipliers and Corollary 3.5 | 0 | 0 | 0 | Pass |
| §4 biased examples and open premise | 0 | 1 | 1 | Restrict the three-step model |
| §5 verifier and isolated replay | 0 | 0 | 2 | Hail matches exactly |

## Major findings

### M1 · State the one-step constraints separately (lines 9, 111, 143, 157–164)

The one-step equation **alone** does not force the stated $3r/2-O(1)$ lower bound. For example, take $t=1/12$, $q_0(x,z)=(1-t)\mathbf1_{z=0}/M$ and $q_1(x,z)=t/M^2$. Both sides of line 79 vanish. Both exponent marginals are uniform, $p_1=t$, and $H(X,Z)\le(1+t)\log_2 M+h_2(t)$. The missing constraint is the bound on the $Z$ marginal. Theorem 2.1 correctly uses Lemma 1.1 to obtain it.

Conversely the ramp does not witness sharpness under **statewise** three-step escape. For any stationary realization with the escape used at line 99, conditioning further on the starting point and stopping at the first disagreement gives

~~~math
\frac14 p(x,z)\le \sum_{t=0}^{2}\sum_{j=0}^{t}q_1(x+j,z).
~~~

Indeed, before that disagreement $Z$ stays fixed and $X$ advances by at most one per step. The right side bounds the first-disagreement mass by stationarity. At $M=64,L=16$, the ramp has $p_1=7/64>1/12$ and passes the aggregate bound in line 157. Yet at $x-Lz\equiv61$, in units of $s/M$, the left side is $880/4=220$ and the right side is $2+(2+1)+(2+1+0)=8$.

The safe sharpness statement uses one-step balance with uniform $Z$ and no fixed lower bound on $p_1$. There the logarithmic-scale ramp attains coefficient $3/2$. With the **aggregate** Lemma 1.1 bound and $p_1\ge1/12$, the other ramp still excludes full entropy via coefficient $19/12$. It does not settle sharpness for that stronger class. Neither ramp is offered here as a cut limit.

### M2 · The biased three-step example drops the slope support condition (lines 10, 59, 192–195, 356–365)

At $r\ge4$ the exponent coordinates force the following congruence for every state carrying positive conditional weight at $(x,z)$, with fixed limiting initial slopes $m_{\infty,j}$.

~~~math
(M_1,M_2)\equiv(m_{\infty,1}3^x,\ m_{\infty,2}5^{x-z})\pmod8 .
~~~

In particular the standard start allows only $\{1,3\}\times\{1,5\}$. Neither witness belongs to that set. More generally each positive-mass row of $p(x,z)=\pi_3(z)/M$ contains both parities of $x$. A single assigned residue pair on that row contradicts the congruence for **every** choice of limiting slopes. At zero and the antipode the proposed mixture even assigns two different slope pairs at one point.

Changing representatives while keeping the same increment law need not help. At $\alpha=1/3$ I enumerated all 64 intercept pairs for each of the 16 odd slope pairs. Only $(5,5)$ attains $27\,\mathbb E[\Delta Z]=-26$ and only $(7,3)$ attains $+25$. These are global extrema, so convex mixing over compatible intercepts cannot reproduce them at other slope pairs.

What passes is an obstruction for a relaxed torus equation allowing **any** convex combination of the global $\Omega_3$ laws at any site. The laws are genuine separately. The assignment fails the support restriction already before asking for consistent carry dynamics. State this relaxation explicitly or supply compatible weights. The one-step and three-step stationary distributions are separate examples. At $\alpha=1/3,M=16$ they differ. No simultaneous obstruction for a shared state law follows.

## Proof audit

### §1 and Lemma 3.1 · From complete cuts to stationary jumps

For a fixed complete cut $i$, the sampled past determines both carries and slopes. In an output direction invert one bit at a time by $B_t=R_t\oplus(C_{t,j}\bmod2)$ and update **both** rows on that bit. Thus every prescribed next $k$-word of $B$ has exactly one sampled preimage per past. Its conditional probability is $2^{-k}$, constant across pasts and $i$. The error in factorization against any state cylinder after mixing cuts is at most $(k-1)/N$. Padding can affect only these terminal cuts. Clopen cylinders pass to the limit and generate the joint sigma field. The shift error telescopes to at most $2\|F\|_\infty/N$ on continuous tests. This proves independence and invariance in all directions without assuming that a general invariant joining is a fair cut limit.

At fixed $S$ and any $t$, conditioning on the first $t$ input bits fixes $C_{t,j}$. XOR with the fresh fair bit makes each output conditionally fair. Thus $\mathbb E[J_{k,j}\mid S]=k/2$ for both rows and every $k$. The two counts can be dependent. Each row separately is a permutation of words, so $\Delta X=J_{k,1}\in[0,k]$ has exactly one zero word. The integer difference $\Delta Z$ lies in $[-k,k]$ with mean zero. For $k=k_*$ noncollinearity excludes an identically zero difference, giving both signs mass at least $2^{-k}$ each.

The hidden-state weights in Lemma 3.1 sum to one even at zero-mass sites by the specified reference law. All inequalities and equalities above survive the mixture and $p\lambda_{\bar\omega}=q_{\bar\omega}$ holds everywhere. The joint increment distribution depends only on the low $k$ state bits by successive loss of at most one bit per division. Fact 1.1 and invariance under the $k$th iterate therefore give torus stationarity. Lifting **integer** jumps preserves every contribution even when distinct jumps coincide modulo $M$. Reindexing the finite incoming sum for each target gives stationarity of the periodic measure on finitely supported tests. This argument uses one transition of the projection. The subsequent stopped chain is constructed from $P$.

The four one-step outcomes give exactly lines 68, 73, 78 and 82. Summing in $x$ makes $\pi_1$ harmonic on the cycle, hence constant. At least one of the $2^{k-1}$ prefixes produces disagreement by time $k-1$ because the last bit cancels in the XOR. Holding $Z$ fixed to first disagreement and summing over possible hitting times gives $\Pr(Z=z)\le k2^{k-1}p_1/M$.

**Minor 1** (line 75). Exclude the axes from the generic Fourier statement. If $\omega_1=1\ne\omega_2$ or vice versa the coefficients coincide and force $\widehat p=0$. The nonzero anti-diagonal kills $\widehat q_1$ as claimed.

### §2 · Test function and ramp

The cyclic sawtooth difference is $\mathbf1_{x=0}-1/M$. The tent has mass $K$ and negative Laplacian $(2\delta_0-\delta_K-\delta_{-K})/K$. In the second weak-balance term the shift multiplies $w(z+1)$, and at the origin the surplus over $1-w(1)/M$ is $(M-2)/(KM)$. Thus the combined bound is $p_1(12K/M^2+2/(KM))$. Rounding $\sqrt{M/6}$ up costs at most $12/M^2$ for $M\ge8$, giving $4\sqrt6+3\sqrt2<15$ after scaling. The $M=4$ case is trivial. Conversion to bits costs the factor $8$ from $M=2^{r-2}$.

Writing $y=x-Lz$, I obtain $V(y)-V(y-1)=U(y+L-1)+U(y-L)-2U(y)$ and, with $v_+=\max(v,0)$,

~~~math
P(y)=U(y)+V(y)=s\big[M-L+M((L-1-y)_++(y+L-M)_+)\big].
~~~

This gives $V\ge0$ on all three intervals, including $L=M/2$, and $\sum P=1$. Varying $x$ gives uniform $Z$. Summing physical balance over either coordinate gives the other uniform marginal without assuming $L$ invertible. The mass outside $I_L$ is exactly $(M-2L+2)s(M-L)$. There $P$ is constant. Inside, the normalized maximum is $O(1/L)$ at either proposed scale, so the conditional entropy is $\log_2 L+O(1)$. Adding the independent uniform $Z$ gives the stated entropy coefficients with the qualifications in M1.

**Minor 2** (lines 9, 163–164). For $L=\lfloor\sqrt{5M}\rfloor$ the probability tends to $1/12$ from above. Equality requires $(L-1)^2=5(M-1)$, impossible for powers of two $M\ge8$ modulo eight. At $L=\lfloor\sqrt{M\log_2 M}\rfloor$ it tends to zero. Define $Y=X-LZ$ and $P=U+V$ explicitly.

**Minor 3** (line 180). The ramp has $q_1=0$ only at $y=M-1$. Also, at $(0,1,0,1)$ the word $0^k$ keeps both intercepts zero throughout. Noncollinearity gives a positive escape probability, never a deterministic deadline. Neither incorrect explanation is used in Lemma 3.1.

### §3 · Supporting lines and optional stopping

Write $k=k_*$, $d=1-2^{-k}$ and $T=M^*$. In each block of $M$ steps there is probability at least $d^M$ of advancing every step and hence exiting. The potential is finite, satisfies $(I-P_{\rm int})u=g$ inside and extends by zero. If $T>0$, the height shear has determinant one. The endpoints $a,b$ of $D$ are separated by $3L-1$ and strictly bracket $z_*$. The cone area is $T^2(b-a)/(2(z_*-a)(b-z_*))\ge2T^2/(3L-1)$.

**Minor 4** (line 230). The cone also contains $(\beta,h)=(0,0)$. Include this point or state the equivalence up to area zero.

For each line in the cone, take the **last** column with a strict violation and maximize the tilted height there. Outside points have zero value below the line. Except for finitely many tie slopes this gives a unique interior contact. Two different columns contradict future domination and two contacts in the same column contradict strict maximality. Only almost-everywhere coverage of the cone is needed.

For every supported jump $(i,j)$ put $G=u(x,z)+\beta j-u(x+i,z+j)$. The pad includes every target height. Same-column maximality gives $G\ge0$ when $i=0$, including equality for a self-loop. For $i>0$ future domination gives the stronger bound $G\ge$ the whole intercept slice length. Since $\mathbb E G=g$, that length is at most $g/d$. The two adjacent height comparisons bound the slope projection. Continuity preserves nonnegativity at both extrema. For $j\ge1$ the increase in $G$ across the projection is at least its width, so averaging at the upper extreme bounds the width by $2^k g$. No independence of these events is used. Summing areas gives

~~~math
\frac{2T^2}{3L}\le\frac{2^k}{d}\sum g^2,
\qquad T\le\sqrt{\frac{3\cdot 2^{k-1}L}{d}}\,\|g\|_2 .
~~~

From below, an entering step lands at $z_1\le z_{\min}+k-1<z_0$. Stop on the central strip or exit, whichever comes first. The stopped height is bounded in $[z_{\min}-k,z_{\max}+k]$, including a simultaneous right exit. Its expectation is $z_1$. A successful hit has height at least $z_0$, a failure at least $z_{\min}-k=z_0-L$. The hit probability is at most $(2k-1)/L$. From above use $z_{\max}+k=z_0+2L-1$ and the upper hit level $z_0+L-1$. This uses the reflected inequality without requiring a symmetric kernel. No reward precedes a hit, so the strong Markov property and first-step averaging give the claimed bound on $Pu$.

### §3 · Periodic pairing, constants and scope

Pairing the zero extension with $p$ gives $\sum_{Q_0}pf=\sum_{\rm outside}pPu$. The left rectangle includes both corners and the horizontal faces use the interior $x$ interval. There is no right influx. A full period in $x$ counts each residue once. Averaging $x_0$ counts each left-face column $k$ times across the shifts. Count padded rows with multiplicity even if they wrap. With $A=k2^{k-1}$, the two mass bounds are $3LkA/M^2$ on average and $2kA/M$ for the horizontal faces. Use the uniform ABP bound **before** averaging, and multiply only the horizontal contribution by $(2k-1)/L$.

Cauchy–Schwarz on $M/L$ disjoint central strips turns $\sqrt L$ into $\sqrt M$. Thus $f=p$ and division by $\|p\|_2>0$ give

~~~math
M\|p\|_2\le\sqrt{3\cdot2^{k-1}/d}\left(3kA\frac L{\sqrt M}+2k(2k-1)A\frac{\sqrt M}L\right).
~~~

For $k=3$, the coefficients are $108,360$. The chosen dyadic divisor has $L/\sqrt M\in\{\sqrt2,2\}$. The right side is at most $\sqrt{96/7}(216+180\sqrt2)<471(15/4)<2048$. Counting measure gives $H_2(p)=-2\log_2\|p\|_2\ge 2(r-2)-22$. Shannon entropy dominates collision entropy.

**Minor 5** (lines 216, 283, 319). $M\ge16k^2=144$ starts at $r=10$, and $M=64$ at $r=8$ even misses Lemma 3.2's stated $72$. Simply use $\|p\|_2\le1\le2048/M$ and $H_2(p)\ge0\ge2r-26$ for $4\le r\le9$ (indeed through 13). In particular $M=4,8,16$ require no boxes. The size bound on $M$ is unused in the local ABP proof.

For odd $|a_j|\ge3$, squaring after the first square raises the valuation by one each time, giving $o_{r,j}=2^{r-h_j+1}$ for $r\ge h+1$. The common **minimum** divides both orders. Reducing each exponent and shearing is a deterministic image of the slope pair, so the entropy inequality points the right way even for unequal orders. The general dyadic width divides $M$ and lies between $\sqrt{M/2}$ and $\sqrt M$. It meets $L\ge2k$ for $M\ge16k^2$.

I checked GF-659 Lemma 3.1 against Controls, Propositions 1.1–1.2. Prefix midpoints preserve a collinear direction, and last-bit differences force global equality or complementation. Evaluating the inverse on zero, one initial one and two initial ones forces equality of multipliers and scaled states in the first case. Comparing a one at positions zero and one in the complement case forces $2=2/a_j$ in each direction. Compactness excludes infinite descent on the stated sets. For equal multipliers the subgroup has finite index by the order formula. Taking a maximum over finitely many disjoint-coset cylinders gives uniform constants without dependence on the starting slopes. Same-coset pairs remain outside this claim.

For Corollary 3.5 the dependencies go forward. In GF-659 Proposition 2.4(3) the conditional entropy increments at each fixed precision decrease to the row entropy rate by stationarity and invertible slope updates. Their lower bound holds for every precision before setting it equal to the word length. Hence the joint slope information in the three rows is $o(r)$. Flipping the first sampled bit at fixed state preserves the fair law and yields an odd common input difference, allowing recovery of both slopes. Lemma 2.5 then yields conditional entropy $2r-o(r)$ for the other rows. Subadditivity forces exact equality at each width. Compactness gives uniform expected discrepancies. Past-conditioning preserves fairness and the admitted states, so Lemma 2.6's seam bound and range-one conditional Hoeffding estimate apply. Integrating over independent starts, summing fixed-lag completions and using summability gives the stated concentration and almost-sure conclusions. These quantifiers allow no post-word state choice. The editor's biased flip laws in Editing, Theorem 1.1(2), remain **Conditional**.

### §4 · What survives the biased test

The one-step weights satisfy $\pi(z)p_+(z)=\pi(z+1)p_-(z+1)$, including the two half-probability endpoints, where $p_\pm$ denote the two sign probabilities. Summation gives the printed normalizer. Translation of an independent uniform $X$ by a jump whose law depends only on $Z$ preserves product form. Both $X$ and $X-Z$ are independent of $Z$ individually, and reflection gives single-row conditional fairness. The geometric tails bound entropy uniformly.

In increasing low-first integer order $0,\ldots,7$ my two difference lists were $(-3,-1,-1,2,-1,1,1,2)$ and $(3,1,0,-1,1,-1,0,-3)$. Grouping by Hamming weight gives $(-3,-3,4,2)$ and $(3,2,-2,-3)$. Weighting by $(1-t)^j(1+t)^{3-j}$ gives exactly the two polynomials in line 358 for eight times the drift. At $\alpha=1/3$ the drifts are $-26/27,25/27$, the negative-state mixing weight is $25/51$, and the signed exponential moments are $2497/2916,4985/5832$.

In the relaxed model of M2 a finite stationary height law exists and uniform independent $X$ lifts it. Strictly negative inward moment derivatives give a common contraction for small positive $\theta$. Away from zero, wrapping past the antipode can only lower the distance. At the antipode each nonzero jump lowers it by at least one for even $M\ge4$, with probability bounded below independently of $M$. For distances $s=1,2$, let $J$ be the jump signed toward increasing distance. The inequality $e^{\theta|s+J|}\le e^{\theta(s+J)}+e^{3\theta}$ follows from $|J|\le3$, justifying the local error even for sign changes. At zero use $e^{3\theta}$ directly. Integration gives the uniform exponential moment. Comparing to normalized $e^{-\theta\|z\|_M}$ bounds entropy since its normalizer is at most $1+2/(e^\theta-1)$.

**Minor 6** (lines 10, 369–370). The proposed decorrelation is a research direction. For fixed independent bias the one-step drift sees only $(1-2\alpha)$ times the conditional difference of parity masses $10$ and $01$. Moving mass between $00$ and $11$ by sign is invisible to it. For nonidentical or correlated inputs the conditional bit weights also enter. No equivalence or sufficiency for full entropy is proved. Even in the one-step model a restoring drift tending to zero like $1/\log M$ can localize on scale $\log M$ by mixing the two parity choices to replace $\alpha$ in the birth and death probabilities by $(1-1/\log M)/2$. The entropy of the height is then only $O(\log\log M)$. The actual biased dynamics remain **Open**.

## §5 · Isolated replay and independent finite checks

I read the raw blobs with `git show` at the pin. On Hail (Linux x86-64, CPython 3.14.4, temporary `python` link to the system interpreter) I copied only `verify.py` into each of two new temporary directories and captured binary pipes with a 30-second limit. The 30,810-byte input had SHA-256 `1196778ed3d39b48adcbb4b13735c0f324404658fbc6f9718e3c2b952c5b068f` before and after. No other files appeared in either directory.

| Command | Exit | stderr bytes | stdout bytes | Comparison with committed LF blob |
| --- | ---: | ---: | ---: | --- |
| `python -I -B verify.py` | 0 | 0 | 1,470 | Identical |
| `python -I -B -O verify.py` | 0 | 0 | 1,470 | Identical |

Both stdout hashes and the expected SHA-256 were `cd4ac4eebdc143abb89541e9effb9ac57d753ae655679cae570f6046d6c3d6dd`. AST counts were zero for `assert`, float or complex literals and float or complex casts. There were 16 true-division sites including augmented division. A separate in-memory instrumentation saw 22,019 `Fraction` results at those sites, with identical output. The isolated runs used the unmodified blob.

**Minor 7** (lines 376–383). On Windows 11, CPython 3.13.13, both commands also exited zero with empty stderr but produced 1,482 bytes. I verified exact equality to the expected blob with all 12 LF endings expanded to CRLF. Git attributes control checkout. Python chooses the pipe line endings. Specify Linux for bytewise replay or explicitly configure LF output.

**Minor 8** (lines 383–388 and verifier lines 17, 213, 258, 300–325, 627–628). The test uses a floored, clamped $K$ instead of the proof's ceiling. The $M=256$ wave checks the reduced recurrence, with direct grid and marginal checks only through 64. The comment claiming collision factors above 4 and 8 conflicts with $719/324$ and $5691/1444$. The implemented strict increase above 2 passes. Check 4 has no deliberate rejection despite the docstring. The constant comment refers to Theorem 2.4 instead of 3.4. The ABP digest covers only three maxima. The example $M=8,L=6$ lies outside the stated size hypothesis, though the proof works there.

### Independent checks on Hail

I used direct iteration of $T_{a,c}$ on $C+m w$ for low-first integers $w$, independently of the verifier's running affine updates. All additional calculations below used integers and rational arithmetic.

- For the main 1,024 states I recovered 30 laws, minimum sign counts one each, positive-count histogram $(96,288,416,224)$, maximum absolute count covariance $5/8$ and minimum determinant $11/64$. Exhaustive triples gave minimum nonzero absolute determinants 1 and 2 in 896 and 128 states. The five additional tables matched, including the 4,096-state reflected restriction. Comparative counts used all inputs per state.
- BA-358 phase histograms in order $1,i,-1,-i$ were $(3,1,1,3)$, $(18,14,18,14)$ and $(128,136,124,124)$ at lengths 3, 6 and 9. They give the reported rebound. The two small tilts gave $9/32,71/259$ with minimum conditional probability $1/4$. The $m=256$ check is the integer inequality only. Averaging the jump counts over all states gave $128\binom3i\binom3j$ occurrences of $(i,j)$ among 8,192 inputs, so the largest nontrivial squared Fourier modulus is $\cos^6(\pi/M)$. This reproduces all three spectral entries. I also reproduced the three length-10 collision ratios.
- I tested the ceiling choice at every point for $M=8,16,32,64,128,256$, and the ramp identities and marginals for all $2\le L\le M/2$ at $M=16,64,256$. I solved both biased models separately at $\alpha=1/8,1/3,49/100$ and $M=4,6,8,16,32,64$. The $1/3,16$ stationary signature matched `f5054ae43e773a35`.
- For $k=3$ I solved backwards in $x$, ordering heights by the direction of the unique zero-advance jump and dividing out self-loops. I checked every residual, nonnegativity, the squared ABP bound and both incoming faces. The original box reproduced `6de90c54900d624c`. At $(M,L)=(4,6),(8,6),(16,8),(128,16)$ I also used $g=1+((7x+z)\bmod3)$ on the central strip and zero elsewhere, with three kernels. The first selected the lexicographic mod-8 state of zero-based index $(47(x\bmod M)+83(z\bmod M))\bmod1024$. The second used eight equally weighted jumps $(0,3),(3,-3)$ and six copies of $(1,0)$, reversing height signs on even columns. The third used $(0,0),(1,3),(3,-3)$ and five copies of $(1,0)$. All 13 systems passed. On the four $(8,6)$ systems I integrated the intercept slices at all future-line intersections, checked height and width bounds and recovered total area at least the cone area.
- With the first kernel I solved the periodic stationary system by integer elimination at $(8,8),(16,8)$. The weights were strictly positive and nonuniform. Taking $f=p$, I checked the exact incoming sum against the central strip, both face inequalities and the left-mass average over all shifts, 40 shifted boxes in total. The selected kernels test the inequalities independently of realizability as cut laws.

**Evidence boundary.** Finite checks certify only the finite inputs actually tested. The infinite conclusions rely on the paper arguments. This is an independent agent review. Cross-model review is not independent human peer review. No Lean verification, conclusion about individual Collatz orbits or promotion of biased-input editing is claimed.
