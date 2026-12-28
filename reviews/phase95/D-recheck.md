# Phase 95 D · Independent recheck of the critical Fourier envelope

**REVISE — 0 Blocker / 3 Major / 3 Minor.** At fixed tolerance $0<\varepsilon<1$, the four lower rates for the class with $T(H)=O(e^{-c\sqrt{\log H}})$ pass the bracket in D635–646, including the small-$c$ limit and the doubly exponential upper bound on the gap for large $c$. The three original blocking errors are gone. I found two problems with the cost claims and one with the spacing example for arbitrary subsets. There is also a local quantifier error in the simultaneous limsup proof and two overstatements of finite verification. Counts below are unique current findings.

**Base** `0701352b41998d8308f00a9fdfa83fc69e32eb63`, tree `6cf7c6b59f93a573ece79cece2ecc48dda4dc5d6`, clean checkout. Fresh, informed Codex GPT-6.3 Astra recheck of the repaired Gemini-family package. The [prior review](D-review.md) was also by Codex. I had the brief and objections, used local sources only and launched no child reviewers. Cross-model review is not independent human peer review.

D, V and E denote lines of the [note](../../notes/phase95/Critical/README.md), [verifier](../../notes/phase95/Critical/verify.py) and [transcript](../../notes/phase95/Critical/expected.txt) at this pin. I used the [dispatch](../../docs/phase95-dispatch.md) common contract, D and I2. The [blind proposal](../phase94/A0-boundary-blind.md) (A0) is under review. The local inputs are [Lower](../../notes/phase94/Fourier/Lower/README.md) (A1), [Upper](../../notes/phase94/Fourier/Upper/README.md) (A2), [Boundary](../../notes/phase94/Fourier/Boundary/README.md) (A3), its [objections](../phase94/A3-review.md) and [recheck](../phase94/A3-recheck.md), and the [registry](../../docs/registry/GF.toml).

## Remaining findings and resolution tests

### Major R1 · M2, D540, two different costs

A1:241–258 gives $A=L(2(T_0+1)\log C+5)$. Here $T_0$ is fixed and $L\asymp_\varepsilon\eta^{-1/2}$. The two choices in the same sentence have different orders.

| Choice in D540 | Order of that formula for A |
| --- | --- |
| $C=2K+1$, $K=\lceil A_0/\eta^2\rceil$ | $\Theta_\varepsilon(\eta^{-1/2}\log(1/\eta))$ |
| $C\asymp_\varepsilon\log(1/\eta)$ | $\Theta_\varepsilon(\eta^{-1/2}\log\log(1/\eta))$ |

For the second choice the ratio to the asserted order tends to zero. Drop the parenthesis or state the two costs separately. A verified upper bound on $C$ can itself be used as the budget. Distinguish that choice from an assertion about the actual norm. Specify $g\asymp_\varepsilon1/\eta$ for an uncapped tuning, or use the capped tilts of D583–587. Arbitrarily fine grids can defeat a prescribed common degree under the original tilts. This affects Proposition 3.5, not Theorem 4.1.

### Major R2 · M2, D531, arcs away from the minimizer

For the original A1:119–148 optimal tilt take the retained arc $p=1/g\to0$, $q=p+d\to\varepsilon$. This stays away from $p_*$ and has fixed positive mean slack, yet on the arc a majorant must reach

~~~math
e^{t(1-q)}=\left(\frac{q(1-p)}{p(1-q)}\right)^{1-q}\longrightarrow\infty.
~~~

Positivity and mean below one bound every Fourier coefficient by one, hence the peak by $2K+1$. Bounded degree is impossible here. Restrict the statement to fixed interior lengths or a compact interior set away from the minimizer, or explicitly change to the capped boundary tilts. Recheck $p=1/g$ as $g$ grows.

The near-minimizer claim also needs its quantitative argument. D605 proves divergence by Fatou alone. For A1's specific construction the extension and tail inequalities give $v=O(\eta)$ and $K+1\gg1/(v\eta)$ when $w$ stays positive and the margin is $O(\eta)$. To retain the logarithmic lower bound, include the coefficient estimate for the actual arc degree $k$. Up to $k/2$ the Fejér multiplier is at least half. With $\ell=p+2v$ in a compact subinterval of $(0,1)$, the sum of $\sin^2(\pi h\ell)/h$ up to $k/2$ is $\frac12\log k+O(1)$ by the bounded geometric sums for the cosine term. Use $|\sin|\ge\sin^2$. This argument concerns the worst arc. It does not give the same cost for every arc.

### Major R3 · B3 downstream, D425, D607–627, arbitrary subsets need a new degree bound

The conditional coefficient argument passes. The parenthetical sufficient condition for a limiting probability reuses $D_r=(2H_r)^{m_r+1}$ from contiguous positions. Neither the old $m_r=\lceil\kappa N_r\rceil$ nor the cardinality of an arbitrary subset bounds its top index. With the printed definition the asserted spacing can hold while the unnormalized products have unbounded mass.

Take $B=1+\cos(2\pi t)$, all weight on $b=H_j$, $\kappa=1/2$, $\lambda=(\log 2)/128$, $N_1=2048$, $N_{j+1}=N_j(N_j-1)$ and

~~~math
S_j=\{1,\ldots,N_j/2-1\}\cup\{N_j-1\}.
~~~

Then $H_j=2^{N_j/128}$ and $H_{j+1}=H_j^{N_j-1}$. Initially $D_1=2^{17425}$ and $H_2=2^{32752}$. At each step $H_{j+1}/D_j=H_j^{N_j/2-2}/2^{N_j/2+1}>100$, so the printed sum condition follows inductively. The top harmonic of stage $j$ coincides with the first harmonic of the next stage. Each has coefficient at least $1/2$ at both signs. Each disjoint pair contributes constant term at least $1+2(1/2)^2=3/2$. Nonnegative coefficients give mass at least $(3/2)^m$ after $2m$ stages.

Even the matched excess can be imposed. Take $p=1/4$, $\varepsilon=1/16$. At position $i$, earlier factors have degree below $b^i$ and mass one, so drop out against a function of $b^i x$. In that coordinate the later product has period $1/b$ and mean one. The quarter is a union of whole cells. Thus unselected positions have probability $1/4$, and selected ones have probability at least $1/4+1/(2\pi)-2\pi/b$ by the oscillation of $B$ on a cell. Half the positions are selected and $b\ge65536$, giving excess above $1/16$.

Define $D_r$ afresh using $i_{*,r}$ in place of $m_r$, or require a genuine degree enclosure for each subset product. Then the largest active stage dominates earlier modes, mass remains one and the nonnegative convolution preserves the lower bound. Alternatively retain only the explicit preservation hypothesis. The example does not affect the contiguous constructions of §3.

### Minor r1 · n5, D349, D383–404

D401 chooses **both** rationals in $(0,1)$. D404 can then squeeze only to $\min(1,I(\varepsilon))$. For example $I(15/16)>2$ by D205 and V394–398, but $\lambda'=3/2$ is excluded. Take rational $\varepsilon\in(0,1)$ and **all** rational $0<\lambda'<I(\varepsilon)$ as in A0:213. This is a local domain correction. The estimates use only fixed finite $\lambda'$ with strict slack. Until corrected the all-tolerance limsup assertion lacks that last step for both F and Z.

### Minor r2 · n10, D671, V605–713

The 16,384-node cross-check accumulates exactly two quantities, total mass and the matched centered second moment at base 1901. It does not cross-check the variance at 15, the other probe at 1900, or the full list of raw moments. Label those as dictionary results. The values themselves pass independent enumeration below.

### Minor r3 · n10, D675, V832–880

Replace “all four properties” with the finite tests of domination, floor and the two monotonicities on 33 points. The exact path also tests the cap. The proxy path does not explicitly test the cap. Neither path checks the limit in Lemma 2.3(iv). The simulated initial value 1000 tests the cutoff precondition, while the actual pole and vanishing at infinity are paper arguments.

## Original objections, checked individually

### Blockers

- **B1 closed, D235, D320–367.** For fixed F, summing tuple weights gives $\|P_k\|_1\le L_\varphi^{m_k}$ and spreading gives $\|P_k\|_\infty\le Q_k/M_k$. Parseval and $\|E_k\|_2\le r_k$ bound the increment in $L^2$ by $e^{N_k^{1/6}}(\sqrt{Q_kL_\varphi^{m_k}/M_k}+r_k)$. Its leading exponent is $-(\lambda-\kappa\log L_\varphi)N_k/2+o(N_k)$. Separation makes the increments summable. The limit is nonnegative with mass at least $47/48$, and agrees with the weak limit. At $p=\varepsilon_0=1/8$, $\kappa=1/2$, $\lambda=10$, the norm bound is below 250 and the gap exceeds 7. Closed support constraints survive by Portmanteau on open complements for every $\lambda$. The star excess is at least $\kappa-p>\varepsilon_0$. The separation from GF-663 uses $\lambda<I(\varepsilon_0)$ as a sufficient condition. No classification of the intervening parameters follows. Lebesgue supplies the other side of the minimum.
- **B2 closed, D369–398.** The pole at $e$ no longer enters the supremum. Choosing $e^{s_0^2}\ge e+1$ works for that example. In general the tail is bounded by one. Taking $u=s$ gives domination, nesting gives monotonicity of the weighted supremum, and splitting at $s_1$ bounds the two portions by $(s_1/s_2)\widetilde g(s_1)$ and $h(s_1)$. Splitting at fixed $U$ gives limsup at most $h(U)\to0$, including late spikes. The choices $M_3/4\ge H_0$ and $\widetilde\psi(M_k/4)\le c_k/2$ are feasible stage by stage. For $|\xi|\ge H$ the decreasing majorant first fits the band exponent, then its increasing weighted product transfers to $H$. Normalization costs less than seven. One closed support set gives excess $1-3/(2k)$ and rate at most $1/k+(\log4)/N_k$ for every fixed tolerance eventually, simultaneously.
- **B3 original necessity closed, D607–627.** Unit mass follows by lowest-digit divisibility. Above $i_*$ the first possible nonzero harmonic exceeds the product degree. Bounding every earlier position, including zero and holes, by one gives exactly $(i_*+1)(1-p)/N_j>\varepsilon$ under the stated strict matched expectation. At $S=\{1,2\}$, $b=9$, $p=1/4$, the even cross terms integrate to zero and the surplus at zero is $5/(81\pi)$. At $N=32$ the total excess is at most $9/128<1/8$. No subset-size or maximum-event necessity follows. For smaller bases the extremal ratio is at most $(b-1)^3/(b^2(b-2))<1$. Injectivity leaves the nonzero top coefficient on the diagonal. Invertibility excludes simultaneous cancellation. The quantitative bound needs a fixed nonnegative spectrum, a weight at least $1/H_j$, the top-index asymptotic and a uniform envelope or actual preservation. Comparing logarithms gives $c\le\sqrt{\lambda/\varepsilon}$, strictly below $\sqrt{I/\varepsilon}$ when $\lambda<I$. See R3 for the separate sufficient spacing claim.

### Majors

- **M1 closed, D63–124, D161–217.** Terminating orbits, half-open ties and strict failure agree with A1. Rational endpoints from below preserve finite memberships. Persistence preserves the lower rate of each corresponding instantaneous range by passing eventual exponential bounds to later lengths. For the three strict inclusions at D210–213 use the sparse densities at $2c$, at $c$, and with factor $k$ at $c$, respectively. Each strict exponent gap absorbs the polynomial factor. Tolerance monotonicity is weak. Lebesgue fixes one side of both extrema, so the full-limit threshold is the maximum of the two ray infima even for empty rays. A3:641 matches the persistent lower threshold. A1:284–296 and A2:199–205 handle strict slack. Neither continuity nor endpoint attainment is inferred.
- **M2 partial, D530–542.** R1 and R2 remain. The lower obstruction passes since $(1-\delta)\rho>I-\eta$ implies $\delta<\eta/I$ and the shell count alone costs $c^2\ge\lambda/\delta$. A1:296 charges a factor five in $c$. For A2:57–71, convexity gives $\tau-p-\varepsilon\le\varepsilon\eta/I$, hence $\sigma,\delta=O_\varepsilon(\eta)$. Since $v<\sigma$, the complementary KL term is negative, giving $2I<(1-\delta)D(\sigma\Vert v)<\sigma\log(1/v)$. Thus $\log K=\Omega_\varepsilon(1/\eta)$ and A2:205 costs at least order $\eta^{-3/2}$. These are method costs only.
- **M3 closed, D554–597, D635–646.** A1:50 and A3:125 give the supporting plane with gradient $(0,M')$. It applies even to lengths feasible only at $d$, so infimizing gives $I(d)\ge I-\eta/4$. The stated cut leaves $a_0\ge3\eta/8$. The left tilt pays at least $I+1$ against a factor at most $e^{1/2}$. The right tilt uses $1-\varepsilon<e^{-I}$ and keeps half the strict margin by continuity. Bounded interior tilts and the mean gap permit $v=a\eta$, $K=\lceil A/\eta^2\rceil$ and $C\le C_0\log(e^2/\eta)$. Even at $b=2K+1$ the finite lower digits leave more than $b^r/2$. The absolute row weight is $C^{r-s_1}(C-\widehat Q(0))\widehat Q(0)^{N-1-r}$. Fixing $\lambda_0$ at $c=1$ first, the penalty $c\sqrt{\lambda_0rN/2}$ pays the growth in $r-s_1\le\sqrt{rN}$. The remaining harmonic base sum and top positions cost $O(N^2e^{-a_0N})$. Persistence and $\log\log(e^2/\eta(c))=b_1c$ give the claimed bound, with zero lower surrogate below onset. A positive error bound leaves exact saturation open.
- **M4 closed within D, D11–20, D658–660.** Zero required changes to registered Phase 94 mathematical conclusions and zero D-driven release holds. GF-674 requires every positive constant for the exact law. GF-675 still distinguishes eventual and global constants, the persistent subcritical conclusion and the restricted gap result. The [generator](../../scripts/figures/fig_fourier_decay_threshold.py) at 56–57 and both SVG descriptions at line 3 still say “large A” at this pin. D correctly assigns source correction and regeneration to Package I. I matched all 54 [CSV](../../assets/figures/data/fourier-decay-phase-diagram.csv) rows to [GF-678](../../notes/phase94/FirstFailure/expected.txt), with 27 hits, 27 censored, 3258 comparisons and 17 hits among 27 at length eight. D uses $A_*(1/16)$ and the weak unit-frequency comparison. Retain A3 recheck R1–R7. The [publication record](../phase94/Publication.md) places the manuscripts outside Git.
- **M5 closed, D666–689, V379–398, V727–792, V882–896, E6.** Both six-point comparisons use current lower versus previous upper endpoints. At $2^{-3000}$ the same $\kappa'=3/50$ gives the admissible increase $114/125<2853/3125$. For $c=1/4$, $K\ge36865$, $\nu<1/32$ and $1-\kappa'<1$ justify the uniform cap separately from the $10^{-18}$ trial. The six slack values test $(I_{\rm lo}-\eta)I_{\rm lo}/\eta$, a lower bound on the squared budget. The field is `single_cut_lb_grid=6`. Neither divergence nor finite saturation is decided by that grid.

### Minors

| ID | Status and independent check |
| --- | --- |
| n1 | Closed, D149. The finite spectrum violates the global bound at 2. The summable sparse series gives a continuous positive density with next-mode tail factor two. The unbounded frequency times coefficient excludes $C^1$. |
| n2 | Closed, D151–159. Strict $C>1$ gives two positive mixture weights. Null sets are common null sets, yielding the minimum and maximum with $I$ and bad mass exactly $1/C$ under strict failure. |
| n3 | Closed, D253–314. The plateau costs $2\eta$ in mean, smoothing at most $\eta$, and rounding less than $2/g$. The prefix ceiling is paid by $N\kappa'(\varepsilon-\kappa')\ge1$. Positive frequencies, zero amplitudes, the finite geometric sum and both parities give the moment bound. Expansion before dilation keeps all collisions in the constant term. The two sixth-budgets pay the ceiling and the remaining base exponent exceeds one. The order ratio tends first to $3/\ell$. A0's taper and the extended one have separate displacements. |
| n4 | Closed, D320–357. Sinc decay and the integral tail at $N_k^6$ beat the tuple loss. The root comparison on both sides and digit injectivity give at most $5m_kH_{0,k}^2$ bases. Previous smooth tails, the Leibniz upper bound and the added scale conditions are feasible for F and Z. Positivity pays $2r_k$ and the total mass drift is at most $1/48$. Future low-frequency errors sum to at most $4/M_{k+1}^2$. Above twice the band end use the previous tail then two integrations by parts. The retained coefficient $2^{-47/46}$ suffices since $11/23>0.47$, giving A3:370–425 normality and atomlessness. |
| n5 | Partial, D400–404, see r1. The zero cut, fresh A0 trapezoid, small bases and both constructions are explicit. The log degree is $O(N_*^{9/4})=o(N_{k+1}^{23/24})$. The short-window geometric sum pays the strict entropy slack. In the long window $0.47-0.8(0.53)=0.046>0$, giving the summable $O(N_*^{-5/2})$ tail under separation. |
| n6 | Closed, D438–459. Digits through $2d_0+d$ suffice for the square. The half bound fixes the sign even at $d=4,d_0=1,H=14$. The base diameter is below $2d$ per top digit and index. The support is enclosed, with logarithmic scales linear and quadratic. The least occupied harmonic at the smallest base and the highest tuple at the largest base cannot cancel. Absolute convolution handles phases. Separation also works with the replaced squared factor. |
| n7 | Closed, D465–491. The excluded endpoint $1/8$ satisfies the sine bound. Dividing by length makes the two sides respectively increasing and decreasing. At 32768 the margin is $2259009>2174146$. Off-shell vanishing excludes zero. Open the stage average and use the penalty bound for each matched base as in A3:545–551. The bad event uses maximum at most $3/5$, giving eventual excess above $13/160$. |
| n8 | Closed, D495–526. The factor $64/5$ gives equality at $1/(2\sqrt2)$, followed by strict improvement from $I(1/16)>1/128$. The order of choices is $\kappa,\lambda,\theta$, then every length including the first. Leakage at most $\eta_0$ and mean above $(1-\eta_0)^3$ leave $3\Delta/16$ slack. The two log budgets give global decay. |
| n9 | Closed, D601–605. The refining arcs from zero converge to an interior optimizer. The boundary caps cannot apply near the optimizer because their uniform strict margins contradict the limiting minimum. The limiting tilt is positive. Mean domination gives convergence in integral norm to the fixed jump, so coefficientwise convergence and Fatou force divergence of the maximum norm. This gives no signed covariance obstruction. |
| n10 | Numerical repairs pass, D670–688, V435–524, V573–713, V794–880. The norm uses coefficient summation, the node loop has 16 points, the two product stages each use four bases, and the full dyadic shell is separate. The exact squares and upper floor proxy now test the floor. Mass and normalized variance have separate rejection paths. See r2 and r3 for the remaining scope language. |

## Isolated replay and independent finite checks

Windows AMD64, CPython 3.13.13. I compared D, V and E bytewise with their base blobs. All were LF with zero CR bytes. Each process ran in a new empty temporary directory populated only with V and E. I captured byte streams and verified the files and directory contents unchanged after each run. No random inputs. Timings are elapsed seconds under concurrent execution.

| Command | Alone | With `--check expected.txt` |
| --- | ---: | ---: |
| `python -I -B verify.py` | 14.27 | 14.21 |
| `python -I -B -O verify.py` | 24.01 | 24.38 |

All four exited 0, empty stderr, exactly 689 bytes of stdout identical to E including the final LF.

| Input or output | Bytes | SHA-256 |
| --- | ---: | --- |
| D | 133070 | `db3a5518ca7ba81ce75b4393f16f2c22746ff144e6ac31bca8d80c60a1e7bb29` |
| V | 49603 | `b80b62a8c2d202bed3f56034018dc017a7987526c5e18f3a7b4b307df6506e5a` |
| E and each stdout | 689 | `bf30fb17ac20371b2f771f5d6b374e20981825c578fa657e931d96791a8df6f1` |

An independent AST walk visited 9635 nodes and found zero float or complex constants, constructor names or attributes, assertions or true divisions including augmented division. V checks the exact exception labels for seven AST injections, ten mathematical controls and one CLI control. Separately, in **each** interpreter mode I changed `1209` to `1208`, removed the terminal LF, converted LF to CRLF, and appended `!` in four distinct scratch references. All eight explicit checks exited 1 with empty stdout and `ValueError: transcript mismatch`.

I checked the odd logarithm series remainder, reversal for negative shifts, exponential tail, alternating Machin bounds, derivative bracketing and convex tangent. The order checks cover all prime divisors of the two displayed factorizations of $p-1$. Order $p-1$ forces primality. The dyadic roots have half-power $-1$. The integrated degrees 189 and 12018 are below 256 and 16384. The shifted phases cancel at frequency zero. The stated rational denominators clear the constant terms using unit mass and separation, and the balanced lift bounds fit the moduli.

I independently computed the first three Fejér moments by inclusion-exclusion for the coefficient at $63r$ in $(1+x+\cdots+x^{63})^{2r}$ divided by $64^r$. They are $1,2731/64,9228493/4096$, giving mean $2667/4096$ and variance $361724203/3170893824$. Direct tuple enumeration with weights $(2,4,9,4,2)/9$ gave hits at 420 from bases 14, 15, 20, 21, maximum frequency 1512 and supremum $20/567$ on the dyadic shell. Summing opposite-frequency weights for the four-base products gave 1209 keys including DC at 1900 and the following normalized results.

| Second start | Probe | Total mass | Matched mass | Mean | Raw second | Variance |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 28 | 15 | 83/81 | 85/81 | 911/2295 | 2231/7344 | 12321989/84272400 |
| 1900 | 15 | 1 | 1 | 10/27 | 821/2916 | 421/2916 |
| 1900 | 1900 and 1901 | 1 | 1 | 10/27 | 23/54 | 421/1458 |

I also enumerated all 625 rows at bases 5 and 6, including the equality case $b=2K+1$. Both give first top weight $2187/5000$ and total $81/16$ with $C=3/2$. V's auxiliary A0 loops cover 27 moment triples and 384 nonzero digit placements.

**Evidence boundary.** The analytical claims are paper proofs subject to the findings above. The finite certificate covers only the stated inputs. It establishes no infinite limit, almost-sure law or result about any individual classical constant. Finite saturation, endpoint attainment and exact intermediate rates remain open. This review does not certify unseen TeX, final PDFs, external priority or Phase 95 integration. Cross-model review is not independent human peer review.
