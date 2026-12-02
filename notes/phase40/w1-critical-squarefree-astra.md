# Critical squarefree arrivals, discrepancy and carry recovery

Phase 40 Wave I, Tracks A and D, W1-A-Astra. Base commit `9ca1247bc2087d0c22e4133100c07e17d4d059a4`.

## §0. Target and evidence

- **Exact mathematical target.** For the canonical binary expansion of
  $$x=E^*(2)=\sum_{n\ge1}\frac{\mu(n)^2}{2^n-1}=\sum_{m\ge1}2^{\omega(m)-m},\qquad A_j=\#\{m\ge1:m-\omega(m)=j\},$$
  bound the carry mean on both sides, transport adjacent physical columns, recover carries effectively, and bound discrepancy and completed multi-one word frequencies. Here $\omega(1)=0$. Every positive integer $m$ contributes, by $\sum_{d\mid m}\mu(d)^2=2^{\omega(m)}$.
- **Established inputs.** The retained nominal factorial comparison, canonical carry telescope, and arbitrary inverse-power upper frequencies of both constant words are paper results. The short-arc lemma works for wrapping intervals. [Critical stream and comparison](../phase39/w1-critical-squarefree-sol.md) · [Carry identities and prior dual](../phase39/w1-squarefree-closure-sonnet.md) · [Previous bounds and arc proof](../phase39/w3-lambert-exploitation-sol.md) · [Previous replay](../../scripts/phase39_lambert_exploitation_sol.py)
- **Current decisive obstruction.** The distribution of a short weighted raw sum modulo a power of two depends on several omitted-prime marks jointly conditioned on their nominal arrivals. The results below control boundary flux and some joint moments. A uniform sign for the mean residue remains open.
- **Proposed method.** A high moment for the product of hit primes improves the sieve trimming budget. Recentring the motion of the remaining primes gives a clipped-deficit test at only 441 columns. A separate product of nonnegative polynomials bounds the probability that 140 disjoint trials all fail to reset the carry.
- **Independent alternative.** At fixed width, raw intensity one converts a carry-floor test into a bounded residue test. A one-sided linear penalty on terminal carry supplies an upper test too.
- **Weakest sufficient new theorem.** Within scalar finite-window tests, uniform strict separation is equivalent to one of two one-sided bounds on the *mean normalized residue*, with the effective recovery allowance on the upper-carry side (§4). For each named word a positive lower bound on a single interior residue event exceeding its terminal budget is necessary at some choice of parameters and sufficient (§5).
- **Evidence classification.** **Paper proof** covers the arithmetic and dynamical deductions. **Finite certificate** covers all numerical inequalities, by the [standalone verifier](../../scripts/phase40_critical_squarefree_astra.py). **External input** includes the prime reciprocal and logarithmically weighted prime sums in Mertens' theorems. **Conditional** labels explicit hypotheses about the physical residues. **Open** applies to the sign and the three individual words. There is no new **Lean-supported paper proof** or kernel-verified declaration. Cross-model review is not independent human peer review.

**Results.** The upper extreme discrepancy of the doubling orbit is at most **0.998693979**. Width **746,060** gives upper mean carry-recovery error at most **0.005738176**, improving both the error and the width of the previous certificate at 100,611,128. The ratio of previous to new width is exactly $25152782/186515$ (about 134.9). The combined lower frequency of $10^g1$ for $1\le g<20,000$ is at least **0.000003818**. Every carry-mean cluster value lies in **[0.007085288, 0.999946185]**. The residue test gives an exact characterization of its endpoints without determining on which side of $1/2$ they lie.

For half-open circle arcs $I$ of length $|I|$, define $\nu_N(I)=N^{-1}\#\{0\le j<N:2^j x\bmod1\in I\}$. The upper extreme discrepancy is
$$
 D^+(x;2)=\limsup_{N\to\infty}\sup_I(\nu_N(I)-|I|).
$$
Taking complements gives the same supremum with absolute excess.

Throughout, probabilities and expectations refer to uniform cuts $0\le j<N$. Bounds are in upper or lower prefix limit as appropriate. All widths, sieve orders and cutoffs expressed as exponents are fixed *before* this limit. Equivalently the bounds hold uniformly over prefix cluster laws. Shifted fixed windows have the same limiting averages. Write $Y_j=\sum_{i\ge1}2^{-i}A_{j+i}$, $c_j=\lfloor Y_j\rfloor$ and $d_i=A_i+c_i-2c_{i-1}\in\{0,1\}$. The means of $A$ and $Y$ tend to one, and $f_1=1-\kappa$ along any subsequence with carry mean tending to $\kappa$. These follow from $\omega(m)=O(\log(m+2))$ and the telescope as in the linked critical-stream proof. Thus $\kappa\le1$.

## 1. Transport of a vector of physical counts

**Paper proof.** Write $z=N^\beta$, $\beta=2^{-q}$, and $T(m)=\omega_{>z}(m)$. The full nominal site $u(m)=m-\omega_{\le z}(m)$ moves to $u(m)-T(m)$. We use two estimates for this motion.

First, as background for nominal conditioning, for distinct source shifts $h_i$ of diameter $o(z)$ and fixed $\beta<\alpha$ with $k\alpha<1$, put $B_i=\omega_{(z,N^\alpha]}(m+h_i)$. Uniformly for shifts of size $O(\log N)$ and multi-indices of total degree $k$,
$$
 \mathbb E_m\prod_i(B_i)_{k_i}\longrightarrow
       \big(\log(\alpha/\beta)\big)^k .
$$
Here $(b)_a$ is a falling factorial. Enumerate the ordered primes of the factorials. Distinct shifts cannot share a prime above $z$, since such a prime would divide their nonzero difference. Every tuple of distinct primes has one CRT class modulo its product. The sum of rounding errors is $O(N^{k\alpha-1})$. Removing repeated primes from the product of reciprocal sums costs $o(1)$ by $\sum_{p>z}p^{-2}=o(1)$. Mertens gives the stated limit. This gives simultaneous mark moments in an intermediate band even for sources contributing to a common test at different offsets, **before** selection by nominal arrival. The remaining count above $N^\alpha$ is bounded by $1/\alpha+o(1)$ per source. Moments of this band do not identify the residual marks conditional on a tuple of specified arrivals. [Mertens estimates and proof](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/)

The first estimate is background. The numerical certificates use the flux bound below and the retained factorial comparison in §1.1.

Second, recenter the nominal sites at $u-t$ for an integer $t$. For every cut $a$ let $F_a$ be the number crossing left past $a$ minus the number crossing right, with crossing defined by change of membership in $(-\infty,a]$. The physical interval mass on $(a,b]$ equals its full recentered nominal mass plus $F_b-F_a$. This holds simultaneously for all adjacent intervals, with exactly the same $F_b$ at a shared edge. Counting cuts per source gives upper means of $F_a^+$ and $F_a^-$ at most the source upper means of $(T-t)_+$ and $(t-T)_+$ respectively. Endpoint source errors vanish since both site offsets are $O(\log N)$. In particular the upper mean *positive gain* on one interval is at most the upper source mean of $|T-t|$. For a finite real weight vector on consecutive columns, extended by zero, summation by parts gives a positive-gain budget at most half its total variation times the same mean. Indeed the positive and negative jumps have equal total size and the signed edge terms use these two one-sided budgets. Thus shared boundaries cancel for weighted adjacent-column tests; the cost depends on weight differences even when the physical counts are strongly dependent.

For a uniform source $m$, $\mathbb E T\to\mu=q\log2$ by Mertens and $\pi(N)=o(N)$. Expanding $T(T-1)$ and using $\lfloor N/(pp')\rfloor/N\le1/(pp')$ gives upper variance $\le\mu$. Consequently the transport cost per interval is at most $\sqrt{\mu+(\mu-t)^2}$. At $(q,t)=(11,8)$ it is at most $281/100$. Upper limits for the positive and negative motions can be combined here: at finite $N$ their sum is exactly the source mean absolute motion (up to vanishing endpoint errors). This observation also justifies the joint weight estimate without interchanging separate limsups.

### 1.1. Higher-moment trimming

**Paper proof.** Use the Phase 39 comparison with order $r$, $\gamma=1/(8r)$ and first even log-band degree $a=64r+128$. Require $r\gamma+(2a+5)\beta<1$. Retain the central strip and impose hit product $\le N^\gamma$ above the fixed small-prime cutoff $P$. For a single source put
$$
 U=\sum_{P<p\le z}1_{p\mid m}\frac{\log p}{\log z},\quad
 L=\gamma/\beta,\quad k=\lfloor L\rfloor,\quad e=8k!L^{-k}.
$$
The instances have $k\ge1$. In the independent *prime-residue comparison model*, the moment generating function at one of $U$ is bounded by
$$
 \prod_{P<p\le z}\left(1+\frac{\exp(\log p/\log z)-1}{p}\right)
 \le \exp\!\left((\exp(1)-1)\sum_{p\le z}\frac{\log p}{p\log z}\right)<8
$$
for sufficiently large $N$. Convexity on $[0,1]$ and Mertens give the bound. It also upper-bounds the unconditioned arithmetic expectation up to a vanishing endpoint adjustment, by expanding the positive divisor sum and using $\lfloor N/d\rfloor/N\le1/d$. In either case the $k$th moment is at most $8k!$.

For the **conditional model moment** expand $U^k$ into positive terms, each prescribing at most $k$ distinct primes at *one* of the sites in the factorial tuple. Uniformly on the fixed central strip, fixing residues at any such primes changes the joint target-atom probability by a factor $1+o(1)$. To see this in the Phase 37 local inversion, remove their at most $k$ characteristic factors and translate the target by their bounded vector contribution. The coordinate means and covariance entries change by $O_r(k)$, the normalized target shift is $O_r(k/\sqrt{\log\log N})$, and deleting these factors removes at most $O_r(k)$ from the exponent of the Fourier majorant obtained by pairing hits with the empty outcome. Thus the same dominated Gaussian inversion is uniform in the deleted primes and their compatible residues. The central-strip Gaussian density is bounded below on that fixed normalized box. Sum over residue refinements if only divisibility at one site is specified. The uniform relative error multiplies the whole positive moment sum, irrespective of the number of tuples. Markov now bounds the *relative* loss at each model site by $e+o(1)$. This refinement uses a fixed, possibly large $k$ and makes no joint-mark assumption on the integers. [Underlying local inversion and log-band CRT](../phase37/w1-ordinary-squarefree-sol.md#finite-order-comparison-for-the-truncated-stream)

It follows that the Phase 39 relative factorial error and arithmetic discarded density can be taken as
$$
 \delta=2(re+2^{-(4a-2r-2)}),\qquad \eta=2e .
$$
To itemize the losses, put $B=2^{-(4a-2r-2)}$ and $s=e/4$. Choose a fixed strip of $H$ Gaussian standard deviations with $2\exp(-H^2/2)<s/2$. The limiting integrated model loss per site and limiting source loss outside the strip are each at most $s$ by the Gaussian limit. The union-bound loss in an order-$d$ comparison ($d\le r$) is at most $ds$ from the strip and $de$ from the hit-product cutoff. In the source count these losses are at most $s$ and $e$. The two-sided log-band error is relative at most $B$ and the CRT endpoint error is $o(1)$. Thus $(1+B)(re+rs)+B<\delta$ and $e+s<\eta$, as checked in the replay. The moduli and the CRT exponent are unchanged because the high-moment expansion was used only in the comparison model and in the unconditioned one-source bound. For each nominal bin of length $v$ the discarded arrivals cost at most $v\eta$ in upper mean. Fixed translations and collections of bins are allowed by the same factorial expansion. [Explicit log-band errors](../phase38/w3-lambert-exploitation-sol.md#21-quantitative-factorial-comparison-for-the-unit-proxy)

For a polynomial $p(n-\lambda)$ write $M(p)$ for its expectation at a Poisson reference count of intensity $\lambda$ and $C(p)$ for the sum of absolute contributions in its binomial-basis expansion, including the constant. The contributions are $\Delta^i[p(\cdot-\lambda)](0)\lambda^i/i!$. On disjoint retained bins, the expectation of a product of polynomials of total degree $\le r$ differs from the product of their reference means by at most $\delta\prod C(p_i)$. Only the *reference* expectations factor.

The Poisson comparison takes $N\to\infty$ at fixed bin width. Its Gaussian displacement spread is of order $\sqrt{\log\log N}$, which must eventually be large relative to the 441- and 5329-column bins used below. Feasible prefixes do not probe this regime, so sample counts and digits give no finite-$N$ validation of $C_*$, $\delta_H$ or $\varepsilon_W$.

## 2. A 521-bit mixed word and discrepancy

**Paper proof.** Let $v=441$, let $S$ be the physical raw count of the first $v$ columns, and let $Z$ count retained nominal arrivals in the recentered bin of the same width. From §1,
$$
 \overline{\mathbb E}(S-Z)_+\le 281/100+v\eta .
$$
Use the clipped function $h(z)=\min(1,(-z)_+/38)$ and the quartic $p$ interpolating $h$ at $-43,-31,0,36,37$. The certificate proves $p(z)\le h(z)$ at every integer $z\ge-v$. With $(r,q)=(4,11)$ this gives the following lower credit for the expected clipped **physical** deficit:
$$
 C_* =38\{M(p)-\delta C(p)\}-281/100-v\eta
 \ \le\ \underline{\mathbb E}\min(38,(v-S)_+).
$$
The Lipschitz cost uses only positive gains in the count. This avoids charging an entire failed trial for a single transported arrival.

Append a raw guard of length $G=80$. On an all-one completed word the telescope gives $S+c_{j+v}\ge v$. The same inequality holds on an all-zero completed word with nonempty guard: if a starting carry in the trial were zero, the zero digits would propagate zero carries and zero raw entries through the guard. With all $v$ starting carries positive, the telescope gives the inequality. Thus on either constant case with a nonempty guard, the clipped deficit is at most the terminal carry. Its mean is at most one.

For the guard use the unshifted nominal inner interval of width $\lambda=80-26$. A retained source there can miss the physical guard only by crossing left, costing at most $\overline{\mathbb E}(T-26)_+\le2^{12-26-1}$ cuts per source at $q=12$. Here $(T-b)_+\le2^{T-b-1}$ and $\overline{\mathbb E}2^T\le2^q$ by the positive divisor sum. On the remaining raw-void event the retained inner bin is empty. Use $p_G(z)=z^6/\lambda^6$, centered at $\lambda$, as its indicator majorant, with $(r,q)=(6,12)$. The resulting guard-void upper bound $u_G$ is at most 0.000128720. Thus, with the *unrounded* constants,
$$
 \delta_H=(C_*-1)/38-u_G,\quad H=521,\qquad
 \underline{\mathbb P}(\text{mixed }H\text{-word})\ge\delta_H\ge0.055968580 .
$$
A separate use of the deficit gives $\kappa\ge C_* /(v+1)\ge0.007085288$. Indeed $(v-S)_+\le\#\{\text{zero digits in the trial}\}+c_{j+v}$ by the telescope, and the limiting zero frequency along this subsequence equals $\kappa$.

**Paper proof and finite certificate for the constants.** Each transition direction has lower frequency at least $\delta_H/[2(H-1)]\ge0.000053815$: a transition covers at most $H-1$ mixed starts, and the two direction counts differ by at most one. For length $s$ the mixed lower bound is $B_s=\min(s-1,H-1)\delta_H/(H-1)$, since a run of length $u$ contributes $\min(u,s-1)$ mixed starts up to prefix endpoints. Put $\xi=1-2^{-31}$. A circle arc of length $\ell<1/4$ containing 32 consecutive doubling phases lies within circle distance $\ell/\xi$ of zero. Indeed for lifts into the same real interval the integers $2u_i-u_{i+1}$ all agree, since their range has length $3\ell<1$. If their common value is $a$, then $|u_0-a|\le\ell/(2^{31}-1)$, giving the assertion throughout the interval. With no such chain at least $1/32-o(1)$ of the phases are outside. Thus on $\xi2^{-s-1}\le\ell<\xi2^{-s}$ the positive discrepancy gap is at least $\min(1/32,B_s+\xi2^{-s-1})$: every hit in the chain case starts a constant $s$-word. At larger lengths use the arc length bound, at all smaller lengths stop with $B_H$, and take circle complements for negative excess. Taking the minimum over finitely many bands, uniformly in the arc, gives
$$
 1-D^+(x;2)\ge0.001306021 .
$$

## 3. Recovery by ruling out a busy carry window

**Paper proof.** Let $M=2^W$, $V_W=\sum_{i=1}^W 2^{W-i}A_{j+i}$, $D_W$ the integer represented by the completed $W$ bits, and $X=c_{j+W}$. Then $V_W+X=Mc_j+D_W$. With $c^{[W]}_j=\lfloor V_W/M\rfloor$, the correction is $\lceil(X-D_W)_+/M\rceil$. A zero among $c_j,\ldots,c_{j+W-1}$ resets the backward recurrence, so a positive correction requires **all** these carries positive. Its upper mean is bounded by the busy probability plus $2^{-W}$, since the correction is at most its positivity indicator plus $X/M$.

Take $m=140$ trials at spacing $\lambda=5329$, with $v=5272$, $J=17$, $b=40$, and $\lambda=v+J+b$. In a busy window each trial requires $S_v+c_{\rm end}\ge v$ by the telescope. Its terminal carry is bounded by the next $J$ raw entries in total plus $2^{-J}Y_{\rm end+J}$. Outside an event of upper probability $2^{-J}$, the last term is less than one, hence the integer raw mass of the extended $v+J$ trial must reach $v$. Compare to its retained, unshifted nominal outer bin of length $\lambda$. Exceptions have upper probability at most $\lambda\eta+2^{q-b-1}$ by the one-sided crossing count. These bins are disjoint. This step absorbs the terminal carry through subsequent columns without imposing a pointwise cap on the carry.

Use the degree-six polynomial $p$ interpolating $1_{z\ge-57}$ at $-173,-172,-57,51,52,168,169$. The verifier proves $p(z)\ge1_{z\ge-57}$ for every integer $z\ge-\lambda$. Thus $\prod_i p(Z_i-\lambda)$ majorizes the event that every retained bin reaches $v$. Its nonnegativity on the entire count domain is essential. The order $r=840$ comparison at $q=25$ gives
$$
 \varepsilon_W=\overline{\mathbb E}(c_j-c^{[W]}_j)
 \le M(p)^m+\delta C(p)^m+
 m(\lambda\eta+2^{q-b-1}+2^{-J})+2^{-W},\qquad W=m\lambda .
$$
Here $M(p)$ uses intensity 5329. **Finite certificate.** The joint comparison error $\delta C(p)^m$ is below $2^{-30}$. The full right side is at most **0.005738176** at **$W=746060$**. The recovery budget consists of the reference all-busy term $M(p)^{140}$, the joint comparison error, the discard term $140\cdot5329\,\eta$ (including the strip charge $140\cdot5329\,s$), crossing and terminal-tail terms $140\cdot2^{-16}$ and $140\cdot2^{-17}$, and the final truncation term $2^{-746060}$. The replay also checks that the strip charge alone is smaller than the slack to the displayed endpoint even after counting it once in $\eta$. Both polynomial inequalities in §§2–3 are verified on all nonnegative counts: direct integer-domain evaluation up to a fixed cutoff, followed by nonnegative forward differences of the signed error there. The target is constant throughout that tail, so the finite Newton expansion proves the bound to infinity.

## 4. What would decide the carry-mean sign?

**Paper proof.** At any width $w$, set $M=2^w$, $R=V_w\bmod M$, and $\rho_{w,N}=\mathbb E_N R/M$. The potentially unbounded one-sided floor observable has an exact bounded replacement after averaging:
$$
 \mathbb E_N\lfloor V_w/M\rfloor=1-M^{-1}-\rho_{w,N}+o_w(1).
$$
This uses only raw mean one at each fixed shift. A strict upper bound $\limsup_N\rho_{w,N}<1/2-1/M$ therefore proves $\liminf_N\mathbb E_N c_j>1/2$ directly. There is no recovery charge on this side.

For an independent upper-carry test, take $1/M\le u<1$. Pointwise,
$$
 \left\lfloor(R+X)/M\right\rfloor\le uX+(1-u(M-R))_+ .
$$
The first jump costs $M-R$ units of $X$ and each later jump costs $M$ units. Consequently a lower prefix bound strictly above $(1+u)/2-1/M$ for the single observable $R/M-(1-u(M-R))_+$ implies $\limsup_N\mathbb E_N c_j<1/2$. This absorbs the mean of $X$ into the left side as $(1-u)\kappa$, allowing arbitrary dependence on $R$. At $w=8,u=1/16$ the required threshold is $135/256$.

More precisely, put $l_w=1-2^{-w}-\limsup_N\rho_{w,N}$ and $h_w=1-2^{-w}-\liminf_N\rho_{w,N}$. The exact carry-mean cluster set is
$$
 [\sup_w l_w,\ \sup_w h_w].
$$
Indeed these are the monotone limits of the lower and upper prefix means of the truncated floors. Each endpoint differs from its corresponding width-$w$ floor bound by at most $\varepsilon_w$, which tends to zero uniformly by the Phase 39 constant-word/recovery theorem. All intermediate values occur since successive prefix means differ by $O(\log(N+2)/N)$. Thus $l_w>1/2$ for some $w$ is **necessary and sufficient** for uniform strict separation above. Given any certified recovery majorants $e_w\to0$, $h_w+e_w<1/2$ for some $w$ is necessary and sufficient for uniform strict separation below. Section 3 gives a new usable $e_w$ at a specific width. These are scalar criteria; they do not require convergence of the entire column law. Unconditionally §2 and the lower one-frequency bound put this interval inside $[0.007085288,0.999946185]$.

**Conditional.** At width eight it suffices that the upper prefix total variation distance of the *single residue* $R$ from its iid Poisson(1) reference be at most **0.013082383** (strictly below the exact tolerance checked in the replay). The oscillation of $R/256$ is $255/256$. The verifier propagates lower Poisson masses by $r\mapsto(2r+a)\bmod256$, bounding missing final mass by its largest possible residue. It divides the resulting mean slack below $1/2-1/256$ by $255/256$. This improves the prior width-eight full-window TV tolerance 0.0049 and requires only a pushforward law. An upper bound on the *signed change of the scalar mean* by less than that mean slack already suffices. **Open.** Neither sign test is verified for the physical residue distribution. No reference-model frequencies have been used as physical ones.

## 5. Bounded gaps and prescribed words

**Paper proof.** Except at prefix ends, each $10$ starts a positive-length complete zero run. Starts with run length at least $L$ consume disjoint strings of at least $L+1$ sites, counting the initial one. Hence at $L=20000$,
$$
 \liminf_N \sum_{1\le g<L} f_N(10^g1)
 \ \ge\ \frac{\delta_H}{2(H-1)}-\frac1{20001}\ \ge\ 0.000003818 .
$$
This is a combined lower frequency. It does not select an individual gap.

**Conditional, with converse for the test family.** For a word of length $s$ representing the integer $a$, choose $w\ge s$, $B=2^{w-s}$ and an integer $0\le K<B$. Take the integer core
$$
 I_{a,w,K}=[aB,(a+1)B-K).
$$
If $\liminf_N\mathbb P_N(R\in I_{a,w,K})>1/(K+1)$, the word has positive lower frequency, at least the excess. Indeed $X\le K$ leaves the top bits unchanged throughout this core; Markov charges at most $1/(K+1)$ in upper limit. The three tests use $(s,a)=(2,3),(3,5),(4,9)$ respectively for **11**, **101**, **1001**. For each word the family of strict tests over $(w,K)$ is also necessary for positive lower frequency here. Given a lower frequency $p>0$, first make $1/(K+1)<p/4$. In a successful completed window whose integer $D_w$ is at least $K$ sites from both bin edges, $X\le K$ implies $R$ lies in the core. The omitted edge positions have arbitrarily small upper frequency as $w$ grows at fixed $K$: after the prescribed $s$ bits they begin an arbitrarily long constant bit string near either edge. Apply the Phase 39 upper frequencies of both constant words. Removing both this edge cost and the terminal exception still leaves more than $1/(K+1)$ for a sufficiently large $w$. This gives an exact obstruction in terms of raw cylinder data for each word, without prescribing an isolated pile.

**Paper proof of a limitation.** Mixed windows, fast carry recovery, the bounded gap family, and even positive frequency of every isolated raw singleton window with terminal zero can coexist with absence of all three words. Here is a stationary countermodel for *these consequences*, with exact raw mean one on every component. For each $h\ge3$ use a cyclic period $6h$, one-indexed digits equal to one only at $h,3h$, and carries one at $3h,6h-1$, two at $3h+1,\ldots,6h-2$, zero elsewhere. Set $A_i=d_i+2c_{i-1}-c_i$. The only increase from zero starts at a digit one, and the increase to two is paid by the previous one-carry, so all $A_i\ge0$. The carries sum to $6h-2$ and the digits sum to two. The telescope gives raw mean one and canonical carries since the periodic fractional bit tail lies strictly below one. Throughout $1,\ldots,3h-1$ the raw digits equal the completed digits and the terminal carry is zero. Arbitrarily large $h$ therefore realize all finite singleton placements and empty windows.

Give each such cycle a positive share of total probability $1/1000$ (for example proportional to $2^{-h}$). Give the remainder to uniform rotations of the four-cycle with digits $1000$ and carries $1110$. Use uniform rotations on all components. Ones are separated by at least three zeros everywhere. The four-cycle alone supplies mixed mass $999/1000$ at width 521 and gap-three frequency $(999/1000)/4$. Its width-746060 correction vanishes by reset, and the other components contribute at most $2/1000$ in mean since their carries are at most two. The model satisfies the numerical mixed, gap and recovery requirements while omitting the three named words. This is a limitation of those aggregate inputs. It leaves the actual arithmetic core probabilities **Open**.

## Replay

Run `python -B scripts/phase40_critical_squarefree_astra.py`. The verifier uses only Python's standard library and exact integers and fractions. Its AST audit checks imports and calls, rejects floating or complex literals, true division and unchecked exponentiation, and audits the verifier before running the certificates. The run recomputes every numerical bound from its parameters. It also tests the ceiling and upper-carry penalty on finite grids and the countermodel on sample periods. The limiting deductions are paper proofs.
