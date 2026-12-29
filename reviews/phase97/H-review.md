# Phase 97 · Independent adversarial review of Package H

**REVISE · 0 Blocker · 3 Major · 6 Minor**

Reviewed commit `1d704de2d9880e9402282d444562361aa2ea6213` against the repository instructions and §H of `docs/phase97-dispatch.md:195–199`. References H and V below give line numbers in the README and verifier under `notes/phase97/Structural/` at that commit. The execution base recorded at H3 is earlier than the review pin.

The main two-kink exclusion and the global Fourier witness survive. Three steps in the proof of Theorem 2.1 do not. A single application of the inherited Gap Theorem to all consecutive kink times repairs all three, as detailed below. The source still needs revision.

| Component | Verdict | Blocker | Major | Minor | Findings |
| --- | --- | ---: | ---: | ---: | --- |
| H1.1 | ACCEPT WITH MINOR NOTES | 0 | 0 | 1 | n1 |
| H1.2 | REVISE | 0 | 3 | 2 | M1–M3, n2–n3 |
| H2-Prop3.1 | ACCEPT | 0 | 0 | 0 | — |
| H2-Thm3.2 | ACCEPT WITH MINOR NOTES | 0 | 0 | 2 | n4–n5 |
| Clearances | ACCEPT | 0 | 0 | 0 | — |
| Verifier | ACCEPT WITH MINOR NOTES | 0 | 0 | 1 | n6 |

**Evidence.** The deductions and proposed repairs are **Paper proof** conditional on the cited mathematical inputs. A **Finite certificate** covers only tested inputs. No Lean verification or benchmark change is claimed. Cross-model review is not independent human peer review. General R2/R4 exclusion, rational minimization and finite critical saturation remain **Open**.

## H1.2 · Findings and repair

Write $B_r=\mathrm{bits}(r)$, $H=r^{e-1}$ and $\Delta=m_+-m_-$. The following are failures of inference in H127–161. They do not exhibit active counterexamples.

**M1 · Major · H130, H158–161.** For $e=2$ put $X=(s_0-1)\sqrt r\,B_r/k$. The claimed absorption requires $5+15r/E<0.975X$. The bound $k<r$ gives no such result. Even H140's sharper estimate allows $k$ of order $r2^{-N}/J$ with $N$ fixed and $r$ arbitrarily large relative to $2^{2N}$, where $X$ tends to zero. The estimate works at $k=1$. In general the displayed argument gives a denominator containing the additive 5.

**M2 · Major · H131, H158–161.** For $e=3$ the error is relative. To infer $(r-1)(1+\epsilon)<r$ one needs $\epsilon<1/(r-1)$. Neither $2^{-30000000}$ nor the available order $B_r/\sqrt r$ at $k=1$ suffices. Even imposing odd $W_0$, the last odd integer below $r/5$ can leave a gap of at most 10. The inference to $W_0>r/5$ needs another argument. The separate $k\sqrt r/(11B_r)$ estimate survives.

**M3 · Major · H132–135, H161.** The $e\ge4$ weight estimate is valid, but converting it to the stated span replaces $\log_2 r$ by the larger $B_r$. Directly one gets
$$
\Delta>(e-5/2)(B_r-1)+\log_2 k-\log_2(11B_r)-1.
$$
The loss can grow with $e$. A fixed rounding allowance does not cover it uniformly.

### One repair for M1–M3 · Paper proof

Use GF-682, Binary §3 lines 176–182, on the **original active pair**. GF-702, BinaryProfile lines 66–68 and 231–237, supplies $32(D+1)\le Q$, $D\ge2$, and consecutive boundary labels. In boundary order the times $y_i=(-ni\bmod Q)$ all belong to an interval of length $\Delta$.

If $3\Delta\ge Q$ the desired bound is immediate. Otherwise each ordinary successive difference belongs to $[-\Delta,\Delta]$ and equals $-n$ modulo $Q$. There is only one such representative, so these differences are constant with magnitude $t_0=\min(n,Q-n)$. Thus $(D-1)t_0\le\Delta$. Up to reflection the four marked points are
$$
0,\ t_0,\ Dt_0,\ (D+1)t_0,\qquad (D+1)t_0\le3\Delta<Q.
$$
Their wrap gap is at least $Q-3\Delta$ and at most $P+5$. Therefore for **every** $D\ge2$,
$$
\Delta\ge (Q-P-5)/3\ge(H-5)/3,\qquad W_0\ge2^\Delta+1.
$$
This uses no tie for a subpair. For instance $H\ge r$ and $\log_2 H=(e-1)\log_2 r$ give $(H-5)/3>4\log_2 H\ge 2(e-1)B_r$ at the inherited size. Hence $W_0>H^4$, which dominates all three proposed floors since $k<r$, and the span beats H135 directly. This also changes the novelty assessment at H137. The stronger floors follow from geometry alone.

**n2 · Minor · H174, H186–190.** At the optional $e=2$ threshold $k\ge22\sqrt r\,B_r$, the stated estimate yields only a third term $<1$. The claimed $<5/8$ needs a stronger estimate. The $7/16$ total applies to $e\ge3$ or the stronger 352 threshold. The weaker hypothesis still works because the difference in H184 is even and has magnitude $<5/16+1/16+1<2$.

**n3 · Minor · H179, H194.** Negative $\nu-P\lambda_z$ gives a strict net increase of drift **between endpoints**. The drift function drops by $1/P$ at each visit and cannot be strictly increasing throughout the interval.

### Invariant and two-kink conclusion

H109–126, H140–154 agree with GF-692, Binary lines 129–132, and GF-702 §4. Here $r>2^{N-1}>5$, $1\le k<r$, $L=5+m_+\ge5+N$, $s_0=2$ or $4$, and the unique latest time makes $W_0$ odd. Dividing the score congruence by $H$ and multiplying by $J2^L$ gives $r\mid\Omega$ since $2^Q\equiv s_0\bmod r$. Only the last term in $\Omega$ is odd. Subtraction gives $\Omega-5W_0=(s_0-1)M_0$. The $E^{-1}$ correction in H124 has positive sign. Both summands defining $M_0$ are even. Zero forces $r\mid W_0$ and then $r\mid k$, impossible. In fact $r\mid W_0$ alone forces $r\mid M_0$ and the same contradiction, so the stated $2r$ implication is vacuous. H148–156 uses $4(5.006)<5(4.005)<21$, with the remaining tail negligible since $E\ge2^{r^e}-1$ and $k<r$. This proves the superlinear weight bound even at $k=1$.

For $D=2$ the marks really are $0,n,2n,3n$ modulo $Q$, and $\Delta$ is $t_0$ or $Q-t_0$. The gap argument applies for either numerator parity. Here the span is the **first** gap. For $e\ge3$, H182–190 bounds the tail by $S<1/(16r)$ and the three absolute errors by $5/16,1/16,1/16$. This forces $Jk2^{5+m_1}=5(r-1)$ without a sign assumption. Forward agreement of the intermediate words gives $m_1\ge N$. Hence $2^{N+5}\mid r-1$, so $r\equiv1\bmod8$. The supplementary law for 2 gives order dividing $(r-1)/2$ modulo $r$, and lifting multiplies this upper multiple by at most the kernel order $H$. Thus $2\mid J$, whence $J=2$, $a$ odd and $5\mid k$. This proves all three exclusions. With $W_0=2^\Delta+1$ the surviving identities are $M_0=-5(r-1)$ and $\Omega=5(2^\Delta+2-r)$, yielding $2^{\Delta-1}\equiv-1\bmod r$. No existence follows.

## H1.1 · One-visit coupling

H21–61 correctly inherits the rational global minimum, odd denominator, localization, two-sided word agreement and score normalization from GF-702 §§1–3. For proper R2, GF-692 §3 gives squarefreeness and coprimality, and $Q=d$, $J=2,3$. In fact $\Delta L=2^{-i_0}/(1-2^{-P})\le2^{-39}$ gives $i_0\ge40$, stronger than claimed. Two or more cells force $\Delta Y>1$, excluding $i_0\ge b-1$ since $P>b$. The backward agreement bound gives $m_+>d-P+i_0-6b-5$. Multiplying $\Delta Y$ by $10B$ gives the stated positive $10D$ correction. Division gives $|r_0|<2^{i_0+1}+1$, and oddness excludes equality to the even power. This proves the floor/ceiling choice. The finite geometric sum in H61 retains a factor at most $(1-2^{-(Q-4-m_-)})/(1-2^{-Q})<1$. Combining with the whole-hull bound and $P<2^b/J$ gives the factor 157, the claimed upper bound on $m_-$ and $b>N+\log_2 N-9$.

H65–96 works for both endpoint periods because $10B\Delta Y=5Q2^k$ cancels the $Q$ in the kink coefficient. The finite sum of later weights is strictly less than the first. The score sign is that of $\theta-\bar\theta$. Scaled drifts are $\rho-PA_l$ and $\rho-d+PA_s$. Only the full singleton hull supplies the span and both signs, giving $g_l>\rho/P$, $g_s>(d-\rho)/P$ and the stated strict trapping interval after division by $Pdw$. For prime index two the coset indicator below $x$ is $(1+\sigma\chi(m))/2$, giving the sign and constant in H91. A tied score still requires comparison with every other piece for activity and comparison across cuts for global minimization.

**n1 · Minor · H98–103.** Keep the bounded stop, but qualify its motivation. A logarithmic lower requirement for a gap gives no upper bound on its actual size. Abundance of gaps, small character sums at unspecified primes and free variation of the first boundary do not establish simultaneous feasibility at the localized visit. For fixed data the barycenter takes a determined value. State that the estimates leave the joint conditions unresolved. The two proposed routes are suggestions, without an exhaustiveness argument.

## H2-Prop3.1 · Global singular witness

H204–221 agrees with GF-699 §§1–2 and BA-373. I reproduced the enclosures for $p_*,I,t_*,\sqrt{2I}$ and the unit witness mean $77442867631060319/80294198096097280$. The global, eventual and constant-prefactor classes differ. Dilution preserves the class infimum but loses singularity and full bad-set mass. The large-$c$ estimate is an upper bound on the deficit and leaves finite attainment open.

For H227–256 I independently squared the triangular coefficient arrays for orders 128 and 1024 by integer convolution. The common translation cancels in the integrals. I obtain
$$
\mu_*=\frac{3481860473101517}{3514925668270080},\quad
\sigma_*^2=\frac{4121660653177254857019955041719}{3570509009051057988668048906649600},\quad
L_B=\frac{2197950212779}{1431656448}.
$$
The variance lies strictly between zero and $1/500$. The peak and $\sin(\pi/256)^{-4}<44096486$ bound the minorant inside and outside the half-open interval respectively, including its excluded endpoint. Positivity of the unshifted coefficients gives the norm. With $\kappa=0.514$ and $\lambda=0.5322$, $\kappa\log L_B\approx3.77093>7/2$. This avoids the sufficient density criterion. Singularity has its own proof.

* GF-689, Critical lines 416–459, applies from stage one since $H_1\ge e^{5322}>5110=4d_0+2d+2$. Starting at power one and using signed digits of size at most $2d_0+d=2554$ gives exact unit mass and matched variance $\sigma_*^2/m_j$. At a nonzero frequency, fixing the top power and signed top digit leaves at most $2d$ bases, giving $2d^2m_j/H_j$.
* In any nonconstant product term the largest occupied stage $j$ contributes modulus in $[H_j,D_j)$ and all earlier stages together contribute less than $H_j/10$. Thus zero receives no cross term, both signs lie in the asserted absolute-frequency shells and every fixed coefficient stabilizes. This gives the unique weak limit and zero off the shells, including $|h|=1$. On a shell the convolution costs at most $L_B^{\sum_{k<j}m_k}$, covered by the prescribed budget. At $N=10000$ the two sides of H252 are approximately $5292.193$ and $5283.521$ respectively. V751–763 compares them with outward rounding. The opposite monotonicities after division by $N$ extend the result to all later stages.
* For the continuous penalty $(\mu_*-\max_b A_{j,b})_+^2$, multiply by each matching base density before averaging. Its expectation is at most $\sigma_*^2/m_j$ by the same support separation. The gap above $0.99$ is positive and $\sum_j1/m_j<\infty$ by the spacing conditions. Thus the successful base may depend on the sample. No fixed-base tail estimate is applied after selection, avoiding Phase 96 D's B1. The first $m_j$ positive powers lie inside the tested horizon and give star excess at least $200419/400000>1/2$. Extreme discrepancy dominates star and persistence can only reduce a passing range. All four ranges are consequently below $2H_j$ along these stages.
* GF-663 separates this full-measure event from the Lebesgue law, proving singularity. Decay implies atomlessness and gives the summable off-diagonal correlations of GF-675 Theorem 1.5 for each fixed base and harmonic, hence almost-sure absolute normality. The certified comparison is $1<1.01<1.031792526520714<\sqrt{2I(1/2)}$.

## H2-Thm3.2 · Variational inequality and scoped consequence

H264–322 is sound. For $0<u<1/2$, $c_0>0$ and differentiation gives $h'(x)=-D_{\rm KL}(p\Vert q)<0$. Continuity covers $q_{\rm late}=1$. The largest allowed $x=1-u$ includes equality when $q_{\rm early}=1$. Minimizing the dual expression over $p\ge0$ gives the stationary point $(1-u)/t-1/(e^t-1)$ clipped at zero. The two derivatives agree at $w=1$. Subtracting the strictly convex comparison function makes each difference strictly concave. At zero the optimal tilt has stationary point $p_*$ and value $I$. My quarter-point differences are approximately $0.10908605$ and $0.10345855$, and $w(1/2,5/4)\approx0.99613718<1$. The two chords give the strict $2/5$ margin throughout the asserted open interval. For $u\ge1/2$ either the cost is positive or $u\ge1/(2(1-p))>1/2$. Monotonicity in $\lambda$ and complementing both probabilities prove the remaining claims, including deficits for $p>1/2$.

**n4 · Minor · H298, H324.** Specify $N_j\to\infty$ and say that $\psi_\alpha$ majorizes the indicator and $\psi_0$ is its centered version. A zero-mean majorant of the indicator itself cannot exist. The count is an explicit assumption. In the parenthetical attribution to GF-699 lines 421–436, retain the positive-probability late success hypothesis as well as the predetermined list or conditional tail requirement. A predetermined list alone forces no count, and a lower bound on early hits supplies no upper cap on them.

**n5 · Minor · H324.** The count lower bound gives $\mathrm{const}\cdot K_j/H_j\ge\exp(-(\lambda-E_{\rm late})N_j-o(N_j))$, without equality in general. Also $\lceil\alpha\lfloor\kappa N_j\rfloor\rceil$ can be smaller than $\alpha\kappa N_j$. Use $\log|h_* b_*^{i_*}|\ge\alpha\kappa\lambda N_j^2-O(N_j)$. Both corrections preserve the limit. Smoothness gives finite absolute Fourier norm for each fixed probe. Subtracting the all-base negative parts leaves at least $\theta_0\gamma K_j/4$ in the summed expectations, so coefficient extraction and then $\alpha\uparrow\alpha_{\max}$ are justified. This is a stage-uniform obstruction under the stated count and cancellation assumptions. It decides neither direction of finite saturation.

## Clearances

H196 and H326–329 agree with the offline impact record in `reviews/phase96/Publication.md:19–21`. No automatic Profile v2 change and zero new expanded BaseRange holds. The proof repairs concern the new package. The extra $(\log u)^2$ in the Package E hypothesis (dispatch lines 158–164) dominates every fixed decay constant eventually. Its scope leaves the fixed-constant critical question open.

## Verifier and hygiene · Finite certificate

All four package files matched their pinned blobs byte for byte, with zero CR bytes and no private, machine-local or host paths found. The independent AST scan found no floating or complex constants or type references, true division including augmented division, or assertions. V100–278 uses outward bounds and controlled series tails. V629–748 checks the full order of 7 via the two prime factors of the modulus minus one. Degree $508+2046=2554<4096$ prevents aliasing. The modular mass and moment checks supplement the rational computation. The synthetic exponent 3 in V597–611 is algebraic only and cannot model $5+m_1$ at an active pair.

In a fresh scratch directory, Python 3.13.13 ran the copied verifier with `-I -B` and `-I -B -O`, each with and without `--check` against the copied expected file. All four exited 0 with empty stderr and identical 996-byte LF stdout, SHA-256 `47f6245c3f3bde1630090dc74f79f964c4c91ea43e8c7f09f536803b8b6d538d`. I counted 21 internal rejections. Separate optimized scratch mutations of the expected bytes, line ending, assertion, offset coefficient, invariant sign, onset and modular second moment each failed with the relevant ValueError and empty stdout.

**n6 · Minor · H348, V390–400, V442–447, expected lines 4–6.** The directional-gap branch is unexercised. The two placed examples have signs $(+,+)$ and $(+,-)$ respectively, and the third is unplaced. Forcing V400 to fail unconditionally still produced the exact expected output. Add a branch-coverage requirement or narrow the claim. A separate rank-only test can use $d=17$, $a=1$, $P=8$, $x=8$, neighbors $4,9$, $R_x=3$, $z_l=83/272$, $z_s=35/68$. This gives negative then positive drift and both strict gap inequalities, without claiming an active pair.

I also checked the proposed general gap implication on 77,226 finite triples with $6\le Q<160$, unit $n$ and $2\le D<\min(Q,12)$ using the minimum span over translations. This check covers only those inputs. The proof above supplies the general argument.
