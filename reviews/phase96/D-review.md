# Phase 96 D · Independent adversarial review

**REVISE · 2 Blocker / 8 Major / 5 Minor.** The package is refuted as written. At tolerance $1/2$ the explicit large-$c$ estimates and the global singular $c=1$ witness survive. Two claims about correlated products fail. Neither direction decides finite lower-rate saturation for any of the four ranges.

I reviewed the initially clean commit `9e977dc2d509f3093a0ffa070ee02214002fea9a` (tree `d013f746375180508790b6b59276f62e8e0f9210`). This is a fresh, informed Codex GPT-6.3 Astra challenge of Gemini Carbon, offline and without child reviewers. D and V denote line numbers in the [note](../../notes/phase96/Saturation/README.md) and [verifier](../../notes/phase96/Saturation/verify.py) at that pin. I used the [common contract and §D](../../docs/phase96-dispatch.md), [Critical](../../notes/phase95/Critical/README.md) (GF-689), its [sign-off](../phase95/D-signoff.md), [Lower](../../notes/phase94/Fourier/Lower/README.md) and [Upper](../../notes/phase94/Fourier/Upper/README.md) (GF-674), and [Boundary](../../notes/phase94/Fourier/Boundary/README.md) (GF-675).

| Component | Verdict | Blocker | Major | Minor |
|---|---|---:|---:|---:|
| §§1–2, framework and constants | Pass with a scope clarification | 0 | 0 | 1 |
| Prop. 2.1 ($c=1$) | Pass, including stage one and singularity | 0 | 0 | 1 |
| §3 | Revise the majorization, interpolation and cancellation arguments | 0 | 4 | 1 |
| §4 | Reject the unconditional obstruction. Retain the conditional estimates | 2 | 4 | 0 |
| Expanded BaseRange | Retain prior clearance, zero new defects or holds | 0 | 0 | 0 |
| Verifier | Finite replay passes. Correct attribution and comments | 0 | 0 | 2 |

## Blockers

**B1 · D42, 396–415, 479–481, 503. Adaptive choice of bases.** Theorem 4.2(1) gives a marginal law for each fixed base. Summing over a deterministic list of size $K$ costs $K$ times the tail bound. With a list $S(x)$ chosen from the sample, one must instead bound the sum over all $H$ bases of $\Pr(b\in S(x),\,S_b^{\rm late}\ge nq_{\rm late})$. Knowing $|S(x)|=K$ does not give the asserted factor. Even an early observation of $x$ can determine all later digits.

For a finite stress test take $P_j=1$, $N=5$, $\delta=2/5$, $\lambda=(\log 10)/5$, $H=10$, $p=149/500$, $q_{\rm early}=2/3$. Then $m=2$, $n=2$, $q_{\rm late}=199/200$. Select base 10 if both late visits hit, otherwise 11. This one-element list succeeds on the union of the two late events. Its probability is

~~~math
\frac{13646940111}{73205000000} > 0.186 > 0.17 >
\exp[-2D_{\rm KL}(199/200\Vert199/500)].
~~~

I merged the half-open intervals with endpoints $(bi+k)/b^4$ and $(bi+k+\min(p,bp-k))/b^4$ for $b=10,11$, $0\le i<b^3$, $0\le k<bp$ integral. The last comparison follows by raising to power 100. This tests the selected late tail alone. It does not assert a full discrepancy counterexample.

**Resolution test.** Keep the exponential count as a hypothesis in 4.2(2). For necessity, supply a conditional tail bound valid after selection or specify a predetermined list covering the proposed successes with probability bounded below. Retain the probability prefactor, rounding and $o(N)$ in the exponent. Recheck the example above and remove unconditional per-sample necessity from every summary. Also enforce $\deg P_j<H_j^{m_j+1}$ for the common law. D396's larger cutoff alone allows a cosine at $H_j^{m_j+1}$, which survives the first pushforward.

**B2 · D385–392, 481, 503. A positive first coefficient does not imply mass inflation.** Take the same one-position product as D392, now over the full shell $8\le b<16$, with $\theta=1/2$ and

~~~math
B(t)=1+\tfrac14\cos(2\pi t)-\tfrac14\cos(4\pi t).
~~~

Here $B\ge1/2$, $\widehat B(0)=1$ and $\widehat B(1)=1/8>0$. I get $\widehat\Pi(0)=2146304045/2147483648<1$. Reproduce by starting with $u_0=1$ and all other entries zero, then simultaneously replacing each $u_k$ by $u_k+(u_{k-b}+u_{k+b}-u_{k-2b}-u_{k+2b})/16$ for each successive base. The relation $b+(b+2)=2(b+1)$ already carries negative weight. A tuple contributing to mode 1 likewise need not determine the total coefficient in a signed expansion.

**Resolution test.** Require nonnegative Fourier coefficients for the no-cancellation deductions, or prove them with explicit additional hypotheses. Retain the four-factor subproduct on 8 through 11 as a separate example. Its two signed zero tuples give $1+2/256=129/128$ and its three adjacent differences give $3/16$ at 1. Test both signs of the second harmonic.

## Majors and resolution tests

**M1 · D269, 360–365. Necessary versus sufficient conditions.** Almost-sure eventual passage does not imply summability of the sum of individual failure probabilities. Nor does a lower-rate inequality give uniform summability over measures. If the same summable $\beta_N$ is meant for every slack at a common onset, even Lebesgue measure defeats it. Set $\eta=1/N$. For every base in that shell take the initial interval of length $p_b=\lfloor bp_*\rfloor/b$. Its count is binomial under Lebesgue measure. The single count $\lfloor N(p_b+1/2)\rfloor+1$ has probability $\gg N^{-1/2}e^{-NI}$ by Stirling, uniformly since $p_b=p_*+O(1/b)$. Summing over the shell gives $\gg N^{-1/2}$. **Test** the quantifier order with this choice. State a sufficient strategy with fixed $c_0$, estimates allowed to depend on each fixed slack, and coverage down to the small-base cutoff. The open step is a lower-rate estimate at a common finite $c_0$ for arbitrarily small fixed slack.

**M2 · D273–282, 363, 365, 501. The auxiliary test is not a pointwise majorant.** For $f=F_1/3$ as in V710, even with all coordinates in $J$ there is positive probability of no successes. Thus $W<1$ there. Upper §§2–3 bounds false positives on passing orbits and later uses covariance estimates. Positivity alone gives no small lower-tail probability. Proposition 3.1 computes coefficients correctly but assumes neither domination nor a small enough mean. **Test** any proposed rescaling or threshold change on all-hit and exactly-$k_0$ tuples and rederive its zero mode and top layer. Require coordinate degree $\le K$ in D273. Restrict the logarithmic cost to a specified near-optimal smoothing family. A binomial expectation bound for $P$ also needs justification before use on a smoothed average.

**M3 · D312–316, 331. Interpolation loses a factor of two per degree.** The stated $h\ge\delta_1/(2D)$ and the factorial bound yield $(4e/\delta_1)^D$. For $D=20,M=760,\delta_1=1/20$ the prescribed step is 1 and $760^{20}/(10!)^2>(40e)^{20}$. These parameters are feasible with $p_+=1/2,q=99/100,\rho=3/250$ and $P(u)=(u/q)^{20}$ (the exact binomial expectation is below $10^{-4}$). **Test** with the ceiling step $\lceil\delta_1M/D\rceil$ starting at $\lceil M(p_+-\delta_1)\rceil$. The span is at most $\delta_1 M+D\le2\delta_1 M-1$. Alternatively change the constant throughout. The linear degree floor survives, including the complementary case $D+1>\delta_1 M$.

**M4 · D41, 341–348, 364, 502. Overlap bounds do not bound cancellation from below.** Multiplicity at most $2K^2$ controls an upper estimate. Even two contributions can cancel exactly. Global divergence of $\sum|\widehat\mu|^2$ gives no lower bound on the selected rows. **Test** by giving a lower bound for the grouped sum with the actual phases or limit the conclusion to the loss in the displayed pointwise Cauchy–Schwarz estimate. The exact square-root count for $l=r-s_1+1$ is $\sqrt{2K(2K+1)^{l-1}}$. D364 uses the larger full-box count as an equality.

**M5 · D386–392, 481, 503. Subset threshold and supported digits.** For $r=\lfloor\delta N\rfloor+C$ with any fixed integer $C$, $\log\binom Hr\le r\log(eH/r)=\delta\lambda N^2-\delta N\log N+O(N)$. This falls below the claimed log range. At $r=H$ there is only one subset. The forward difference identity is exact but already at $s=2$ needs digits of magnitude 3. Equal subset sums give a zero relation after removing common terms, without ensuring any particular nonzero small frequency. **Test** a logarithmic additive allowance with coefficient greater than $\delta/\lambda$ and $r\le H/2$, then use monotonicity of the binomial coefficient. Check digit support and the size of the symmetric difference separately. Withdraw unsupported leakage assertions.

**M6 · D411–431. Unbiasedness does not control the expected negative part.** Take $P_j=1$, $\psi_0(t)=\cos(2\pi t)$, $K_j=1$, $\gamma_0=1/2$. Every average has mean zero and is positive near zero, hence has strictly positive expected negative part. All bases simultaneously exceed the threshold on a neighborhood of zero. Choose $\theta_0>0$ small enough that the event hypothesis holds and the negative-part bound fails. The same small-$\theta_0$ test works for a strictly positive density with nonnegative spectrum. **Test** by deleting the automatic implication and retaining the quantitative assumption on the sum over **all** bases. Under that assumption positive-minus-negative integration does give the stated coefficient. With the extra count hypothesis and fixed $p,\lambda,q_{\max}$ the KL bound gives the stated $O(\sqrt\delta)$ cap. At fixed $\lambda<I$, the count can itself exceed $H$ for small $\delta$.

**M7 · D453–475, 504. Column proof fails at exponent two.** $(b-1)^2(1+2/(b-2))=b^2+b/(b-2)>b^2$. Also $2(b_2-b_1)<5$ permits gap 2. The hypotheses allow $H=9$ at exponent 2 and $H=17$ at exponent 3. The cubic expansion omits $-2/b^4$. **Test** exponent 2 directly with $(b')^2+2b'\le b^2-1$ for $b'<b$ and $b_2^2-b_1^2\le4b'$ for two hits, forcing gap $<2$. For higher powers retain the full expansion and use $4b'/(b'-1)<5$. Each extra digit contributes **at most** $2(1-\eta_0)/3$. The resulting matrix is lower triangular with nonzero diagonal. Only its off-diagonal part is strictly lower triangular. The column margin is at least $2a/3-4a^2/9$ with $a=1-\eta_0$, improving to $2a/3-2a^2/9$ for exponent at least 5. Summing the reverse triangle inequality gives the claimed lower bound after division by $H$. Retest $35^2=2\cdot25^2-25$.

**M8 · D42, 449, 453, 479–481, 504. Stage and limit scope.** The $20/(81H)$ constant is the specialization $\eta_0=1/3$. With fixed $H$ and uniform weights every probe tends to zero as $\eta_0\uparrow1$. The pair value $16/81$ likewise uses $|\widehat B(1)|=4/9$. The shifted matrix result assumes $H>2\cdot2^{i_*}$, which $i_*\ge(1/2-o(1))N$ alone does not imply. A lower bound at a stage need not survive convolution with previous phased stages. **Test** the summaries with $\eta_0$ near 1 and $i_*=N-1$. State the degree, shift, spacing and weight hypotheses, require a stage-uniform envelope or prove preservation in the limit as in Critical §4.2, and restrict the pair result to a single base unless aggregation is justified. The missing negative implication remains construction of a normalized singular limiting law with global decay and a positive-mass liminf deficit.

## Minors and resolution tests

**n1 · D24, 81–95.** “Strictly distinct” can suggest numerical inequality of thresholds. Their maximum necessarily equals at least one of them. Dilution destroys singularity and reduces the bad-set mass from 1 to $\theta$. **Test** the wording with both thresholds infinite. Define $\lambda_+$ by the class supremum of essential suprema and distinguish the questions without claiming different values.

**n2 · D252–256, V687–696.** The printed upper bound uses $1101006616/1000$ whereas $2\cdot1022^2\cdot527/1000=1100886136/1000$ is what V checks. The larger number is safe. **Test** by using the exact coefficient throughout or explicitly bounding the larger product at 16,000 by $e^{24}$, which still leaves $8503.488-24>8479$.

**n3 · D350–358, V827–851.** The final bound ignores Fourier phases. The finite grid sum of squares in the proof need not be invariant under arbitrary translations. For example choose $1/2-\kappa'=12/\sqrt{650}$ so $g=26,K_0=650$. Translate an all-zero sample by $t$. The harmonic $2K_0$ in the sum of squared centered polynomials is a sum of squares of their top coefficients. These are real and nonzero since the grid lengths and starts are multiples of $1/26$, $26\mid650$ and $650/\sqrt{650}$ is nonintegral in the trapezoid of Critical §2.1. **Test** this translation or attribute phase independence only to the bound. The verifier shifts a different statistic, the modulus squared of a single character average.

**n4 · V9–10, 26, 274–276, 335, 763–776, 830, 912–918.** Correct the inactive explanations. The large Pierpont prime uses exponent 137. The docstring gives 77. The constant component in the cyclotomic basis need not equal the real value. For instance $|1+z|^2=2+z+z^{-1}$. Extreme discrepancy uses absolute excess or positive circular excess with a supremum. The Fejér coefficient norm is $K+1$, and discrete arc coefficients need not lie in the Gaussian rationals. The adjacent sixteenth-shift example has square $(2+\sqrt{2+\sqrt2})/4$. Also $19^{10}-18^{10}-17^{10}-16^{10}=-554906497048$. **Test** against the implemented two-term comparison and enumeration of all 20 triples. Remove abandoned calculations and regenerate the line-count field if needed.

**n5 · D247, 511–514, V623–685, 780–807, 981–1057.** The grid checks shifted zeros and moments, without ordering all 2,048 field values against an indicator as V634 suggests. The second variance computation uses the first mean, which it separately reproduces. The half-arc test is a smoothed indicator and the support factor uses the full two-coordinate box. The Gaussian-rational test uses four weight vectors. **Test** the scope text against the loops. Keep the pointwise inequality, all-weight conclusion and arbitrary-majorant bound under paper proof. Identify the small-$c$ trial values as ratios to $\epsilon c^2$.

## Surviving arguments and dependency checks

**Framework and constants (D52–213).** For each scan, eventual exponential lower bounds pass to the infimum over later lengths, and $P\le B$ gives the converse liminf inequality, also at infinity. Extreme passage implies star passage. Taking essential infima and then class infima preserves this order. Since Lebesgue gives the ceiling $I$, the star saturation threshold is at most the extreme one. The 16 points have signed extrema $83/256$ (right limit) and $-83/256$. They separate finite tests only. Critical Proposition 1.1 separates global from eventual by a high-order $F_M(2x)$ and eventual from implicit by summable cosine amplitudes $2e^{-c\sqrt{\log M_k}}$ at $M_k=2^{k^4}$. Mixing with Lebesgue preserves positive bad mass and gives the same class infima.

The derivative is the log odds ratio minus $1/(2p(1-p))$. Both curvature terms are positive and slopes change sign between $1/4$ and $1/3$. Substitution gives both stationary identities. An independent 50-digit Newton calculation gave $p_*=0.3246197622028190009\ldots$, $I=0.5322979088919999506\ldots$, tilt $2.2805872941321721\ldots$ and $\sqrt{2I}=1.03179252652071477\ldots$. I checked V81–199 and V363–426 for directed log remainders, tangent orientation, endpoint signs and squared brackets. Critical Theorem 2.1 with fixed $\kappa'<1/2$ and trial $\lambda=(1-a)c^2\kappa'$ for fixed $0<a<1$ gives the lower equivalent as $\ell\to\infty$. Theorem 3.4 allows $\kappa\downarrow1/2$, $\lambda\downarrow c^2\kappa<I$, giving the opposite bound and the strict sub-floor examples.

At $\kappa'=1/4$, $K=2304$, $\lambda_0=10^{-7}$ give $\ell\approx3.07944$ and $1+\beta\approx8.39623<500\sqrt{10}$. Both boundary estimates leave more than $1/128$ mean slack. The right boundary uses monotonicity in the mixing weight after bounding both exponentials. The supporting plane leaves $\eta/4$ entropy loss and $a_0\ge3\eta/8$. The two smoothing costs are at most $\eta/32$ each, the second strictly smaller. The norm multiplier is below $5{,}069{,}000<C_0=6{,}000{,}000$. Critical Theorem 4.1 then sums $O_{\eta,\mu}(N^2 e^{-a_0N})$ for each fixed slack. $4473^2>2/\lambda_0$ and $140000/4473-I-\log C_0-14>1.15$. The margin increases, so $b_1=1/10000$ and $c_1=140000$ work. No finite $c$ makes this slack zero.

**Jackson witness (D219–263).** Off the half-open arc, including its excluded endpoint, the circular distance is at least $1/256$. The Machin lower bound with the cubic sine correction gives $\csc^4(\pi/256)<44096486$. On the arc the geometric sum has modulus at most 128. Thus $\psi_J$ is a minorant everywhere and $B_J\ge1/512$. I independently squared the two integer triangular arrays by direct convolution, shifted the constant entries, and integrated the products at frequency zero. This gives

~~~math
\mu_*=\frac{77442867631060319}{80294198096097280}>\frac{241}{250},
\qquad
\sigma_*^2=\frac{38022911674114876623392884070079}{6447158247895312064397567223398400}<\frac1{50}.
~~~

The common shift cancels. $L_B=68585433771/89478656$ and $\kappa\log L_B\approx3.50025>0.532$. This avoids the previous sufficient condition for an $L^2$ density. Singularity follows independently below.

Critical Lemma 3.1 applies with total digit bound $2(254)+1022=1530$ and $H_1>3062$. The highest active stage leaves modulus above $0.9H_j$ after earlier shifts, so zero modes preserve unit mass and fixed coefficients stabilize. Trigonometric approximation gives the unique probability limit. Frequencies outside the shells vanish, including $\pm1$. Inside each shell the previous norm costs at most $e^{\lambda N_j/1000}$. At 16,000 the log margin exceeds 8479 by n2, and $8479^2=71893441>71790130$. After division by $N$ the margin increases and the required square root decreases. This proves the global envelope from stage one. Fourier decay excludes atoms and Boundary Theorem 1.5 gives almost-sure absolute normality.

Replacing the active factor by its matched centered square times that factor preserves the support enclosure. Its constant term is $\sigma_*^2/m_j$. Averaging bounds the continuous penalty integral and passes to the weak limit. Separation makes $\sum_j1/m_j$ finite. Almost surely the star excess eventually exceeds $1000431/2000000>1/2$ along the stages. All four ranges are then below $2H_j$, giving liminf at most $133/250=0.532$. The gap to $I$ exceeds $0.0002979$, so this full-mass set is Lebesgue null by GF-663. This proves mutual singularity.

**Obstructions (D282–475).** In 3.1 each missing hit on a nonzero frequency supplies a minus sign. Differencing the tail once gives the mass at $k_0-1-j$, leaving $s-1$ differences. At $s=M$ only $j=k_0-1$ survives. In 3.2 the translated sine sum has coefficient supremum 1, spatial supremum at most $2M_0$ and integral on the arc $\sum_{m\le M_0}(1-\cos(2\pi mp))/(\pi m)$. Partial summation on interior lengths gives the claimed $w/\pi$ coefficient. The Parseval and Fejér–Riesz estimates in 3.3 hold. In 3.4 the second moment includes every zero collision even at small bases. Both nonzero indices in the expansion have bounded digits and the surviving frequency is divisible by $b^{s_1}$. Critical Theorem 2.1 at moment one gives the displayed $\eta$-free estimate, too weak for this exponential union.

In 4.2(1) the strict degree cutoff kills all nonzero multiples of $b^{m+1}$. The transfer operator counts at most $bp+1$ successful branches. Positive iteration gives the claimed binomial moment bound, including the limit $t\to\infty$ at $q_{\rm late}=1$. The strict failure with a capped early count is then empty at equality too. The weighted KL inequality has the stated direction and strictness. For 4.2(3) use the normalized fixed bump starting at power one and Critical §3.2 separation. The previous product costs $L_B^{\sum_{k<j}m_k}=e^{o(N_j)}$ in supremum norm, so the exponentially small stage errors give summable product increments in $L^2$ when $\delta\log L_B<\lambda$. In 4.3 integration enforces zero digit sum. Injectivity at $b\ge2d_B+1$ leaves the unique pair $(-1,0,\ldots,1)$ and no singletons.

**BaseRange.** I found zero new mathematical defects and zero D-driven release holds. The registered Fourier notes are unchanged from the Phase 95 sign-off base. Both generated Figure 14 descriptions and the generator at lines 56–57 now give the universal quantifier. Retain [R1–R7](../phase94/A3-recheck.md). Clearance covers the recorded dependencies. The separate expanded TeX and PDF were unavailable for inspection.

## Finite certificate and provenance

Python 3.13.13, AMD64, fresh temporary directories containing only the two inputs, no bytecode or extra output files. Independent AST inspection found only standard-library imports and zero float or complex literals or constructor names, true divisions, augmented true divisions or asserts. Both inputs had zero CR bytes and remained unchanged. The [verifier](../../notes/phase96/Saturation/verify.py) was 55,381 bytes with SHA-256 `bbb0e275433781f18fbce561ceca7e5bd2dee27caa85669bba2310e14feeec3e`. The [reference](../../notes/phase96/Saturation/expected.txt) and every successful stdout were 733 bytes with SHA-256 `659f4fd69541cf20af2f1efbdd049d14a575e68326ca2aee9555b22c5001caa7`.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

All four exited 0 with empty stderr in 16.53–17.12 seconds per concurrent run. All reported 18 internal rejections. In both modes each of four independent mutations exited 1 with empty stdout and the expected ValueError diagnostic on stderr. I changed 162 to 163 in the reference, appended an assert to the source, changed the expected mass numerator from 129 to 127, and replaced the good onset 16,000 with 8,000.

The order checks cover all prime factors of each modulus minus one. The Jackson degree 1530 is below 2048 and the shifted subset degree at most 39 is below 64. The denominator and balanced-lift bounds suffice. The finite checks cover 162 threshold tuples, four Fejér orders, amplification 25,089, 16 shifts, nine positive sparse modes, 52 radix identities, 20 triples, three KL splits and all 324 matrix entries with one off-diagonal hit. They do not validate the disputed generalizations.

**Scope.** Cross-model review is not independent human peer review. Analytical arguments are paper proofs. Finite certificates cover only their tested inputs. No new kernel verification, benchmark status, external priority or individual unmodified classical constant is claimed. Finite saturation, endpoint attainment and exact intermediate rates remain open.
