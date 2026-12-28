# Phase 94 A3 post-disclosure mathematical and code review

I recommend **revision of Theorem 3.3(2)**. The construction gives the advertised counterexamples. The intermediate subsequence and the exact persistent rates for the subcritical construction survive. There are lengths strictly inside the proposed resonance window at which the entire test interval misses the shell. This refutes the claimed characterization of the window.

I reviewed commit `cd8b7bb8fb2f4026303fb11919348e83e41c5e75`, tree `c93f6cffe6bc4f139f19d2419c799a019f195acd`, as a separate informed reviewer using GPT-6.3 Astra (Codex). I read `AGENTS.md`, the [dispatch](../../docs/phase94-dispatch.md) conventions and §A including A3, all four files in [Boundary](../../notes/phase94/Fourier/Boundary/), the blind Claude Sonnet 5.6 derivation [A0](A0-boundary-blind.md), [Lower](../../notes/phase94/Fourier/Lower/README.md) and [Upper](../../notes/phase94/Fourier/Upper/README.md). I checked the cylinder and variance inputs in the Phase 93 [Frontier](../../notes/phase93/Frontier/README.md) and [Resonance](../../notes/phase93/Resonance/README.md) notes. This is a repository-local review of the disclosed argument. It makes no literature priority claim.

| Scope | Verdict | Blocker | Major | Minor |
| --- | --- | ---: | ---: | ---: |
| §§1–2, existential square-root decay and slower subsequence, including preliminaries | ACCEPT WITH MINOR NOTES | 0 | 0 | 3 |
| §§3.1–3.2, every fixed $0<\alpha<1/2$ | ACCEPT WITH MINOR NOTES | 0 | 0 | 2 |
| §3.3, Theorems 3.2 and 3.3 including the matrix consequences | REVISE | 1 | 2 | 2 |
| Controls and verifier | ACCEPT WITH MINOR NOTES | 0 | 0 | 3 |
| **Unique findings** | | **1** | **2** | **10** |

B1 blocks citation of the numbered window claim as written. M1 and M2 concern additional inferences requiring proof or a narrower conclusion. Findings n1–n10 have local repairs. All locators below refer to the audited commit. Unqualified `README.md`, `verify.py` and `expected.txt` are in `notes/phase94/Fourier/Boundary/`.

## Theorem 3.3(2) and its downstream claims

**B1 · Blocker · The proposed windows do not characterize intersection.** `README.md:27,708–710,716,722,730–735`. Put $r=\lambda_+$, $d=\delta_0$, $q=(1+\kappa)/2$ and $T_j=N_j^q$ on the subcritical measure. Write $L=H^{s-1}$ and $U=2K(2H)^N$. For fixed $t>0$ take $N=\lfloor tT_j\rfloor$. Directly from the floors and ceilings,

~~~math
\frac{(\log L,\log U)}{T_j^2}\longrightarrow (drt^2,rt^2),
\qquad
\frac{(\log(H_j^{s_j}/2),\log(2D_j))}{T_j^2}
\longrightarrow (1/16,1).
~~~

Both $t=3/(16\sqrt r)$ and $t=2/\sqrt{dr}$ lie strictly between the printed $c_1=1/(8\sqrt r)$ and $C_2=3/\sqrt{dr}$. At the first, $9/256<1/16$ puts **all** test frequencies in the envelope below the shell. At the second, $4>1$ puts the envelope entirely above it. These strict margins survive rounding for every sufficiently large $j$.

For the critical measure with $T_j=N_j$ the shell limits are instead $(\lambda/16,\lambda)$ with $\lambda=1/256$. At $N=\lfloor c_1N_j\rfloor$ in the asserted safe interval for the rapidly spaced sequence, $\log U/N_j^2\to1/64>1/4096=\lambda/16$. Thus the same constants even fail the claimed gap inclusion on that measure. The proof at line 716 treats only the subcritical scale.

**Resolution test.** Use $T_j=\sqrt\lambda N_j$ in the critical case and $N_j^q$ in the other. Verify the gap inequalities below for all sufficiently large $j$. Describe the complement as lengths left over by these sufficient inequalities. For actual intersection of the two closed intervals test **both** $U\ge H_j^{s_j}/2$ and $L\le2D_j$. The two interior examples above must fail this test. If referring to lengths beyond $N_j$, also check whether $C_2T_j>N_j$ for the chosen parameters.

**M1 · Major · The set of lengths changes when the rate is squeezed.** `README.md:709,712–722,730–731`. For fixed $r>I=I(1/16)$ the subcritical proof gives a restricted instantaneous limsup at most **$r$** on $\bigcup_j A_j(r)$. As $r\downarrow I$, the allowed cut $d$ can shrink to zero, so $C_2$ grows. Membership in one fixed union does not give membership in all the others. The matrix even reports equality outside the windows. The argument for persistent ranges on the subcritical measure avoids this problem by covering **every** length separately for each $r$.

**Resolution test.** Keep the $r$ bound with its own windows, or fix a common family of intervals before intersecting the probability-one events. For instance, on $jT_{j-1}\le N\le T_j/j$ every fixed rational $r>I$ eventually has the required gap. Thus a countable squeeze works there. For equality of the restricted limsup, insist during the recursion on $M_j\ge jT_{j-1}$ and $T_j\ge jM_j$, so that the exact-rate subsequence belongs to those intervals. This proves no pointwise limit throughout the intervals.

**M2 · Major · A large shell coefficient does not establish an obstruction for the actual second moment.** `README.md:27,708–715,722,735`. The binomial constant $a_N=\alpha_0$ of the cut test has

~~~math
-\frac{\log a_N}{N}\longrightarrow
(1-d)D_{\rm KL}(\tau\Vert\tilde p)>I .
~~~

The limit follows from Chernoff and the modal lower bound in `Upper/README.md:130–142`. For strictness, $(1-d)\tau>p+1/16$, so $z=(1-d)\tau+d\tilde p>\tilde p+1/16$. Convexity in the first argument gives $(1-d)D(\tau\Vert\tilde p)\ge D(z\Vert\tilde p)>I$. Thus $a_N\asymp e^{-IN}$ is false. If $\mu_N$ refers to the original Phase 93 uncut test, its exponent is $D(\tau\Vert\tilde p)>I$ as well.

The coefficient is at least $1/(2H_j)$ at $H_j^{s_j}$ by positivity, the one-digit term and the earlier constant term. In fact equality holds eventually. The next candidate from a different bottom power is at least $H_j^{s_j-1}$ away and higher top positions give modulus at least $7H_j^{s_j}$. Earlier stages cannot bridge this distance. Indeed $\log(\sum_{k<j}D_k)\le\log j+2T_{j-1}^2$ in the rescaled notation of B1, while $(s_j-1)\log H_j\ge T_j^2/32$ eventually. The length ratio exceeds 700 in the critical case and tends to infinity in the subcritical case.

On the subcritical window $N_j^\kappa=o(N)$, so this exceeds $a_N$ by a divergent factor. The same comparison works on the critical measure for $N>N_j$ since $\lambda<I$. It need not hold throughout the printed critical window. For $r=1$ and $p=1/2$, choose $\tau$ and the taper close enough to their limiting choices that $(1-d)D(\tau\Vert\tilde p)<1/100$, possible since $D(9/16\Vert1/2)<1/100$. At $N=N_j/4$ inside that window, $H_j^{-1}/a_N\to0$ since $1/400<1/256$.

The shell is only a support enclosure. Neither interval overlap nor this coefficient supplies a row of $W_b^{(s)}W_c^{(s)}$ with significant weight there. There may also be cancellations in a covariance.

**Resolution test.** State only a limitation of a specified uniform tail estimate. For example, when $L\le H_j^{s_j}$ the tail $T(L)\ge1/(2H_j)$ rules out the sufficient budget $(6K)^{2N}T(L)\le e^{-4rN}$ from `Upper/README.md:185–205` on the subcritical window. This is consistent even with a gap below the shell, where the finite frequency interval improves on the tail estimate. To claim an actual variance obstruction one must identify contributing rows, account for their weights and subtraction of the means, and prove a bound on the resulting sum. Leave the instantaneous full-sequence upper rate open.

## What survives in §3.3

### Theorem 3.2

The recursion at `README.md:651–699` is well ordered. Start the subcritical sequence past the uniform onset in line 651, taking $N^\kappa/4-\log N$ increasing from there. For either measure the second-moment constant is independent of all future choices. The grid has $g=64$, $\Delta_0=1/64$, $\delta=1/192$, $K_0^*=49152$ and $\theta_0=1/6291456$. The two ramps and extended plateau add $3\delta/2=\Delta_0/2$ to the integral. The Fejér tail beyond $\delta/2$ is at most $1/((K_0^*+1)\delta)<\Delta_0/4$. Outward rounding costs strictly less than $2\Delta_0$, leaving more than $\Delta_0$ above the mean. A large harmonic therefore exists, with no factor for the number of grid arcs in the ensuing union.

For $m=\lfloor\sqrt M\rfloor$ the omitted part has at most $2m$ terms. A failure at any $M\ge m_0^2$ forces a square-length average above $\theta_0/2$ once $m_0\ge4/\theta_0$. Summing over $2K_0^*$ harmonics and at most $B_0$ bases with $\sum_{m\ge m_0}m^{-2}\le2/m_0$ gives exactly the factor 16 in line 658. Thus after fixing $M_j$ one may truncate persistence for the **fixed** cutoff $\lfloor e^{\lambda_{-,j}M_j}\rfloor$ without knowing $N_j$ or any later stage.

The finite window is covered by finitely many digit cylinders from `notes/phase93/Frontier/README.md:121–144`. The larger cutoff at each later length includes the required bases. The finite sum in (2) is exponentially small, including its floor terms. The earlier density lies in $[0,\Lambda_{j-1}]$ since every factor lies in $[0,2^{L_k}]$. For the upper event, `notes/phase93/Resonance/README.md:438–467` gives a pointwise majorant by the squared deviation about the **Lebesgue** mean divided by a quarter of its square. Every row has degree at most $K_j^+\sum_{i<M_j}(2H_{+,M_j})^i<K_j^+(2H_{+,M_j})^{M_j}$. Squaring costs the factor two even for mixed bases. The lower polynomial has degree at most $K_j^-$. The tail Chebyshev argument is already under the final measure and needs no spectral transfer. Only the two finite polynomials require transfer, and line 672 covers their entire spectra including negatives and zero. The integral against $Q_{j-1}$ then costs at most $\Lambda_{j-1}$ times the Lebesgue integral. Summability and the two rational brackets squeeze all four ranges on one full set.

**n1 · Minor · Smoothing budget and endpoint buffer.** `README.md:668–682`. The displayed upper budgets give $(4/3)(1/8+1/8)=1/3$, exceeding the asserted $1/4$ in units of $2^{-j}$. Also specify the plateau used to apply the Fejér tail at cylinder endpoints. **Resolution test.** Take a plateau extending $\delta_j$ on each side of the closed cylinder on the circle, then ramps of width $\delta_j$. Use $4R_j\delta_j\le 2^{-j}/(32\Lambda_{j-1})$ and the stated kernel degree. The multiplier is at most $4/3$, and $(4/3)(1/8+1/32)=5/24<1/4$. This suffices for line 682. An empty union can use the zero polynomial.

### Theorem 3.3(1)

At `README.md:712–722` the fixed cut leaves fewer than $(\tau-\sigma_0)N'$ visits in the target arc for any passing base. Reaching the threshold requires at least $\sigma_0N'$ successful auxiliary trials outside it. The stated $\eta$ gives $(1-d)D(\sigma_0\Vert\eta)\ge2r+1-(1-d)/e>2r$. The modal lower bound gives $a_N\ge e^{-\lambda' N'}\ge e^{-\lambda' N}$ eventually. Independence is used only for the auxiliary trials conditional on the orbit.

For $N\in A_j(r)$ on the subcritical scale and all sufficiently large $j$,

~~~math
\log L\ge drN^2/2\ge (9/2)T_{j-1}^2> \log(2D_{j-1}),
\qquad
\log U < 2rN^2\le T_j^2/32<\log(H_j^{s_j}/2).
~~~

The strict upper comparison uses $\log U=rN^2+O_K(N)$ and $\log(H_j^{s_j}/2)\ge T_j^2/16-\log 2$. With the rescaled critical $T_j$ in B1 the same inequalities hold eventually. Once $H\ge4K+2$ and $s\ge1$, any nonzero single row has modulus at least $H^s$ by the lowest digit. A pair with precisely one zero row obeys the same bound. For far pairs every term except the two zero rows has modulus in $[L,U]$, including equality at $L$. Hence the mean is exactly $a_N$ and the far covariance zero.

The residual and lower powers of a near witness cost at most $2K(b^i+c^\ell)/(H-1)$. This forces opposite leading signs. For fixed indices and magnitudes the log interval for $c$ has width $O(K/(\ell H))$, and consecutive shell integers have log spacing at least $1/(2H)$. This gives $O_K(N^2)$ ordered partners per base including all diagonals, as in `Upper/README.md:146–179`. Each costs at most $a_N$ by $0\le W_bW_c\le W_b$. The all-pass event costs $O_K(N^2/(Ha_N))=O_K(N^2e^{-(r-\lambda')N})$. This is summable over all positive integers, so there is no extra charge for the number or sizes of the intervals.

The subcritical growth condition forces $T_{j+1}/T_j\to\infty$. The closed integer intervals $A_j$ and intervening open $B_j$ cover every sufficiently large integer, including rounded endpoints. On the full set of eventual stage failures and throughout $B_j$, $c_1T_j<N<C_2T_j<N_j$ eventually. Thus

~~~math
0\le\frac{\log P_{\rm star}(N,1/16)}N
\le\frac{N_j^\kappa+\log4}{c_1N_j^{(1+\kappa)/2}}\longrightarrow0
~~~

uniformly. This step requires no spectral overlap. For each rational $r>I$ the whole persistent limsup is at most $r$. Intersect countably, use Theorem 3.2 for the reverse inequality and Theorem 3.1 for liminf zero. Both persistent ranges follow.

**n2 · Minor · Prefix endpoint.** `README.md:708,712–713`. The proof chooses the excluded upper endpoint for $d$. **Resolution test.** Allow equality there or halve the chosen cut and recompute $\eta,K,C_2$. Even at equality $(p+1/16)/(1-d)<p+1/16+\sigma_0$. Fix the revised $K$ after $\eta$ and before taking $N$ large.

## Construction and slow lengths

**§§1–2.** At `README.md:101–125,163–229` the KL second derivative in the displacement exceeds four except possibly at one point. Compactness after excluding the two endpoints gives strictness of the infimum, since the right endpoint has excess $\int_0^\epsilon(1-2u)^2/(1-u)\,du>0$ and the left diverges. The rational exponential bounds at 496 and 512 bracket the first admissible multiple of 16. Then $1024(\log2)512>360448$ forces the later onset. In the explicit progression the earlier lengths sum to less than $N_j/2047$, and the earlier degrees plus one sum to at most twice the last degree by geometric growth. The separation inequalities have ample slack.

Lowest-digit divisibility excludes zero relations of magnitude $M<b$. Taking differences proves injectivity for $b>2K$, and the adjacent digits differing by $(b,-1)$ show sharpness for two or more places. Nonzero modes of each nonnegative single-base factor are multiples of $b^{s_j}$ and bounded above in modulus by the top geometric sum, strictly below $D_j/14$ even at $H_j=8$. Nonnegative Fourier coefficients give the exact norm $P_j(0)=2^{L_j}$.

At `README.md:233–276` the lower powers have modulus less than $b^i/7$ for either leading sign, so taking $|h|$ preserves the tail bound. At $i=s_j$ the tail vanishes. Otherwise $i\ge2$ and dividing the two endpoint terms of the difference of powers into the two tail bounds gives $b_2-b_1<8/7$. Two different bases must be consecutive. For $i\ge3$ the extra term $b_1 b_2^{i-2}\ge(8/9)b_2^{i-1}$ exceeds $(b_2^{i-1}+b_1^{i-1})/7$, excluding even that pair. At $(s,i)=(1,2)$ the frequencies $\pm72$ attain the two-base bound. Each nonzero contribution costs at most $1/2$, so $2L_j/(2H_j)=L_j/H_j$ is valid. The actual critical stages have $s_j\ge32$.

At `README.md:283–413` the earlier support radius is less than $H_j^{s_j}/10$. Thus the constant stays one and all frequencies through the closed half-threshold stabilize, also under every future stage. Uniform polynomial approximation and positivity give one probability limit. A nonconstant highest stage places the modulus strictly between $0.9H_j^{s_j}$ and $1.1D_j$ in a unique shell. The convolution pays the entire norm $2^{\sum_{k<j}L_k}\le2^{\sum_{k<j}N_k}$. For $N\ge9600$, $\log N\le N/1024$ by monotonicity and $\log9600<9.17$. With $\log(2D_j)<2\lambda N_j^2$ this yields $1/(32\sqrt2)$. For the possible shorter first stage, $\sqrt{\log|h|}<849$ and $849/1250<\log2$ give the global constant $1/1250$. The normalized Fejér translate excludes atoms. The one exceptional pair at $k=1$ costs at most one before doubling. The remaining off-diagonal sum is bounded by a constant times $\sum_{k\ge2} k e^{-c(\log2)^\alpha(k-1)^\alpha}<\infty$ for every $\alpha>0$. Tonelli on squares, interpolation by $2m$ terms, a countable intersection and interval squeezing prove almost-sure absolute normality. The half-open digit cylinders respect the terminating convention.

At `README.md:427–570` the two centered products with $1+c$ are $c^2+c/2-1/2$ and $c^3-3c/4+1/4=(1+\cos(6\pi t))/4$ for $c=\cos(2\pi t)$. The mean and mixed coordinates have no constant contribution after centering. Each diagonal contributes $1/4$ before division by $L_j^2$. Full magnitude-three injectivity holds at $b\ge7$ and zero isolation at $b\ge4$. Nonzero modes lie between $H_j^{s_j}$ and $3D_j$ in modulus. For mass, centered mean and centered square alike, the accumulated earlier radius at stage $r>j$ is at most $3\sum_{k<r}D_k<H_r^{s_r}$. This proves the matched tilted mean $1/2$ and variance $1/(4L_j)$ with all other stages present.

The continuous penalty $(1/2-\max_b C_{j,b})_+^2$ vanishes above the target and is bounded by each matched square below it. Open the average first, use positivity, then pass the continuous penalty at fixed $j$ through the weak limit. There is no event-boundary exchange. Markov gives $100/(4L_j)=25/L_j$, summable by $N_j\ge2^j$. The first Borel–Cantelli lemma gives a late average strictly above $2/5$, hence a full average above $-1/16+(15/16)(2/5)=5/16$. The half-open integral identity handles ties and zero. Cosine has variation $2+2=4$, giving $D^\star>5/64>1/16$. All four ranges lie between 1 and $B_{\rm star}<2H_j$. Taking logarithms gives liminf at most $1/256<I$, and the disjoint Lebesgue-full lower-law set proves singularity.

**n3 · Minor · Chained inequality fails at onset.** `README.md:294–300,325–335`. At $N_1=512$, $H_1=8$, the penultimate expression $N_1/H_1=64$ cannot be bounded by $1/2$. **Resolution test.** End the convolution chain at $N_j e^{-3\lambda N_j/4}$ and bound the coefficient separately by $1/2$ at stage one and by the exponential estimate for later stages. Take the minimum only for the coefficient. Check both 512 and 9600.

**n4 · Minor · Prior-work comparisons.** `README.md:133–134`. As functions, $h^{-1/36}=o(e^{-A\sqrt{\log h}})$ for fixed $A>0$, reversing the printed $\gg$. The stated single-base limsup also needs a dissociation condition. **Resolution test.** Compare logarithms and specify distinct positive powers with $b\ge3$. For $b=2$ and consecutive powers starting at zero the products are normalized Fejér kernels and the limiting coefficients are one.

**n5 · Minor · Input precision.** `README.md:88`. The scale $N\log_2 b$ describes the size of radix cylinders. It gives no uniform number of binary bits deciding exact membership near an endpoint. **Resolution test.** Qualify the precision statement as in `Upper/README.md:265`. At an odd radix a non-dyadic cylinder endpoint has points on both sides with arbitrarily long shared binary prefixes.

### Subcritical decay and the constant question

For `README.md:578–627`, set $u=N_j^\kappa$. The convolution estimate becomes $N_j e^{-3u/4}$, eventually at most $e^{-u/2}$. Since $\log(2D_j)<2N_j^{1+\kappa}$, the resulting power is $\kappa/(1+\kappa)>\alpha$ with coefficient $2^{-(1+2\kappa)/(1+\kappa)}$. This pays every fixed $A$ eventually. The same normality and matched-tilt proofs apply. The stage rate is bounded by $N_j^{\kappa-1}+(\log4)/N_j\to0$ and is nonnegative. This also yields singularity.

**n6 · Minor · Hypotheses of the variant.** `README.md:578–602`. The example initialization yields $u\ge3$, but the hypotheses allow $\alpha=1/8,\ \kappa=1/5,\ N_1=32$, with $u=2$, $H_1=8$, $s_1=2$. Nor does the last $\lambda N_j$ estimate of Theorem 1.4(3) transfer verbatim. **Resolution test.** Use $u>\log7$ from $H_j\ge8$, which suffices for both degree inequalities at $N_j\ge32$. Transfer only through the convolution bound and substitute the new budget. Test this initialization and an arbitrarily large continuation.

**n7 · Minor · Infimum versus minimum.** `README.md:626–627,734`. Failure at one constant alone gives a weak inequality for the infimum. A1 supplies sufficient constants for each slack $\lambda<I$, with no single finite constant proved sufficient at the exact rate (`Lower/README.md:282–298`). **Resolution test.** Define the infimum with empty-set value infinity. Use $\log N\le\lambda N/8$ eventually in line 332 to get decay with $5/(128\sqrt2)>1/(32\sqrt2)$. Failure at that stronger constant proves the desired strict comparison. The last-place mode $H_j^{N_j-1}$ has coefficient at least $1/(2H_j)$ by positivity, giving $c\le\sqrt\lambda$ for the fixed exponential family.

### Comparison with the blind derivation

[A0](A0-boundary-blind.md) lines 123–207 use compactly supported smooth bumps on positions starting at one. They trade small Fourier tails and renormalization for a bad base on the support. Case F targets each $c<\sqrt{I(\epsilon)/\epsilon}$. Case Z takes $\lambda_k=1/k$ and $\kappa_k=1-1/k$, adapting the spacing to a prescribed $\psi(H)\to0$. It gives the stronger target $T(H)=O(e^{-\psi(H)\sqrt{\log H}})$ with zero lower rates simultaneously for all fixed tolerances. A3's fixed power construction alone gives no such arbitrary-gauge conclusion. A0 lines 209–233 give limsup at least $I$ and leave equality open for those measures. A3 gains exact polynomial gaps and an exact persistent limsup for its own subcritical measure. A1 Corollary 2.1 also forces the critical example's lower rates to be positive, consistent with A3's upper bound on the liminf. A0 is a comparison, never a premise of the A3 proof.

## Controls and replay

I compared both inputs byte-for-byte with the audited Git blobs. Using Python 3.13.13 on Windows, I ran each mode in its own initially empty temporary directory inside the checkout. I used absolute paths to the pinned script and reference, captured raw stdout and stderr, and removed the temporary fixtures. The script and reference each had zero CR bytes.

| Input or output | Bytes | SHA-256 |
| --- | ---: | --- |
| [verify.py](../../notes/phase94/Fourier/Boundary/verify.py) | 43,561 | `e528b5b0e7e27a7592fcfae741fdcc855701a4fa69ee1f48ca21f56f5aed84d6` |
| [expected.txt](../../notes/phase94/Fourier/Boundary/expected.txt) and each successful stdout | 849 | `3fbef5e65fce043cb90e1b8c7c6128e67afd78306f2b36f62597a64835dbea63` |

| Run | Plain and `--check expected.txt` | `--check` with the first byte XOR 1 |
| --- | --- | --- |
| `python -I -B verify.py` | Both exit 0, exact LF bytes, empty stderr | Exit 1, empty stdout, `ValueError: transcript mismatch` |
| `python -I -B -O verify.py` | Both exit 0, exact LF bytes, empty stderr | Exit 1, empty stdout, `ValueError: transcript mismatch` |

A further optimized in-memory trace of `reject` recorded 12 completed rejections and the same transcript hash. Three exercise the source scan, eight the mathematics (false entropy inequality, aliased grid, unaveraged base, underseparation, bases 3 and 6, fixed observable under the average, independence), and one the CLI. This checks the literal count in the transcript. An independent AST scan found zero `assert` nodes and zero float or complex literals or constructor names. I inspected all 20 true divisions and one augmented division. Each has a `Fraction` operand on the executed paths.

**Exact arithmetic.** At `verify.py:73–200` the odd logarithm series uses the first omitted power divided by its index and $1-u^2$ as a geometric tail bound. The exponential remainder ratio is at most $x/n$. Joint convexity of KL, or strict convexity of its restriction at positive displacement, makes the signed derivative bracket and left tangent valid lower bounds for the minimum. The rational comparison gives $78192<10^7 I<78193$. The eight rational-cosine nodes give 494 multisets of sizes one through four. The first and last rank per tie suffice for star discrepancy.

At `verify.py:207–530` the dictionary multiplies by adding integer frequencies. The grid evaluates each factor pointwise and sums against $\omega^{-kh}/M$. The tested prime divisors of $p-1$ are exactly $\{2,7,17\}$ and $\{2,3\}$ respectively. The order checks force order $p-1$, proving primality since a composite has fewer than $p-1$ units. The half-power test gives exact dyadic order. All denominators are units. Since $\deg F+|h|<M$, congruence to $h$ picks out only that frequency. The supplied $Q$ clears denominators from factors $2^L$, averaging by $H$ and cosine means with denominator $2L$. The bound $2Q\|\widehat F\|_1+1<p$ ensures a unique balanced numerator. The large-power case uses $Q=32^{13}\cdot56$ and norm bound $4^{14}$. The trace saw 227 successful lifts including repeated controls. No fast transform algorithm is required for these direct DFT sums.

In the quotient check $z^{32}=-1$ gives $z^{64}=1$. Products of the degree-below-32 representatives need only one signed wrap. The actual degree is $9+2\cdot8=25$, so $25+31<64$ covers all requested modes and the omitted Nyquist mode vanishes. The 33 nonzero modes agree three ways. The coupled moments for eight bases at each of two stages, 1,495 two-stage modes, 274,625 three-stage modes and collision at 72 replayed. The three-stage example uses the prescribed $D_k$ separation. The smaller separated examples use the actual polynomial degrees. For control 5, twelve copies of mode 15 and one of 16 already reach 196, matching the second stage with positive weight and explaining the positive covariance.

**n8 · Minor · Fixed-center mean squares labeled as variance.** `README.md:756–759`, `verify.py:731–762,780–803,819–821`, `expected.txt:6–7`. Recomputing mass and both raw moments by dictionaries and grid gave at $b=2$ mean $5/8$ and mean square about $1/2$ of $3/16$. The variance is $3/16-(1/8)^2=11/64$. For the mismatched second stage with the $b=9$ tilt the mass is $83/72$, distinct from the averaged mass $55/48$. The normalized mean is $45/83$ and the normalized mean square about $1/2$ is $81/664$, giving variance $6625/55112$. **Resolution test.** Label the outputs as MSE about $1/2$ or compute the true variances. Verify these two cases and retain $5/32$ for the centered $b=3$ case. Regenerate the transcript and hashes after changing the script.

**n9 · Minor · Coverage of the two methods.** `README.md:744–753,762–763`, `verify.py:547–620,647–687,701–716,744–758,855–884,900–918`. For the two-stage example the grid checks all coupled means and centered squares but only nine two-stage coefficient probes. The full stabilization scan and coefficient norms are dictionary checks. Control 1 probes witnesses for the suprema, control 2 computes the normalizing mass only in dictionaries, and control 4 checks the opened sum there. In control 5 the grid compares the two higher moments, while the product mass is checked separately by dictionary. The three-stage tilted checks sample three bases per stage. The spreading loop visits 648 vectors and skips eight zero vectors. **Resolution test.** List per-method coverage explicitly or add the missing independent checks. Each of the five controls has a substantive second calculation, so the dispatch requirement for a second finite method is met.

**n10 · Minor · Source guard and stale comments.** `README.md:744`, `verify.py:46–66,503,563–564,611–613,879–884,940–953`. The AST guard accepts `x = 1 / 2` in a test string. It enforces the literal, name and assertion restrictions, while exact division here relies on operand types. The comments call 27 the degree (it is an upper bound), quote a maximum of 154516 (the formula gives $16+15^3+3\cdot15^4=155266$), list two penalty points where only $1/2$ is tested, and count 11 rejections where 12 run. **Resolution test.** Narrow the guard description or add a division check, reconcile those comments with the executed checks and repeat both isolated modes. The actual maximum fits the selected grid of size 262144.

The accepted analytical arguments have evidence level **Paper proof**. The computations are **Finite certificate** checks and certify only the finite inputs tested. They establish no infinite limit, almost-sure assertion or conclusion for any individual classical constant. Cross-model review is not independent human peer review.
