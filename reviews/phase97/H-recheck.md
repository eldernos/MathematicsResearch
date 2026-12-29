# Phase 97 · Package H independent recheck

**ACCEPT WITH MINOR NOTES · 0 Blocker · 0 Major · 1 Minor**

I verified a clean starting HEAD of `1f1f8744673eb5d0ceab6b8b1daf483fffe13f98`. All three Majors and six Minors in [the original review](H-review.md) are closed. One new wording issue affects the explanation of parity. The geometric bound, the two-kink exclusion, the global singular witness and the scoped variational obstruction stand under their stated hypotheses.

H and V refer to lines of the pinned [Structural note](../../notes/phase97/Structural/README.md) and [verifier](../../notes/phase97/Structural/verify.py). This is a fresh offline review of **Paper proof** deductions using the cited inputs. Cross-model review is not independent human peer review. **Finite certificates cover only tested inputs.** There is no Lean or benchmark-status claim.

## New finding

**n7 · Minor · H138.** The parenthesis says that $L=5+m_+\ge5+N$ and $s_0$ are even. The lower bound establishes no parity for $L$. Write “$2^L$ is even since $L\ge5+N$, and $s_0$ is even.” The first two terms of $\Omega$ are then even and its last term is odd. No inference needs the parity of $L$ itself. This is separate from the correctly repaired parity argument at H193.

## Closure of the nine earlier findings

| ID | Status | Verification at the reviewed commit |
| --- | --- | --- |
| M1 | Closed | H127–152 uses the original active pair for every $D\ge2$. The wrap gap gives $3\Delta\ge Q-P-5$ even at $e=2$, with no error absorption or restriction on $k$ beyond the inherited hypotheses. |
| M2 | Closed | At $e=3$, $H=r^2$ and the endpoint weights alone give $W_0>H^4=r^8$. The old rounding of a relative error to an integer gap is gone. |
| M3 | Closed | H152 compares the span directly with $4\log_2 H=4(e-1)\log_2 r\ge2(e-1)B_r$. This is uniform in $e$. H135 credits the geometric argument and distinguishes the weaker algebraic bound. |
| n1 | Closed | H98–103 treats the logarithmic gap requirement as a lower bound, fixes the barycenter for given data and leaves simultaneous feasibility open. The two proposed routes are explicitly non-exhaustive. |
| n2 | Closed | H185–193 gives a third error below $1$ for $e=2$, $k\ge22\sqrt r B_r$. The even difference has magnitude below $11/8<2$. The $7/16$ estimate is reserved for $e\ge3$ or the stronger $352\sqrt r B_r$ threshold. |
| n3 | Closed | H182 and H197 use the endpoint change $\lambda_z-\nu/P>0$ and retain the downward jump $1/P$ at each visit. |
| n4 | Closed | H301 assumes $N_j\to\infty$, explicitly assumes the count and separates the majorant from its centered probe. The GF-699 count attribution retains positive late-success probability with predetermined selection or conditional tail control. |
| n5 | Closed | H327–333 uses a lower bound on the coefficient via $K_j/H_j$. The floor and ceiling give $i_*\ge\alpha\kappa N_j-\alpha$, hence log-frequency at least $\alpha\kappa\lambda N_j^2-O(N_j)$. This loss vanishes in the limit. |
| n6 | Closed | V317–346, V442–463 and V494–525 require the rank-only control to enter the directional branch. The transcript records one execution. Separate mutations of the branch, gap comparison and trapping interval each failed. No active pair or score tie is claimed. |

## Mathematical checks

**R2.** GF-692 §3 and GF-702 §§1–3 give the proper subgroup conditions, the two-sided agreement and the whole-hull restriction. With $P>b$, taking $i_0\ge b-1$ would give $\Delta Y<1$, impossible with two crossed cells. Multiplication by $10(2^P-1)$ gives the positive $10D$ correction. The offset bound gives $\lvert r_0\rvert<2^{i_0+1}+1$, and oddness excludes the even endpoint. The finite sum of later kink weights is smaller than the first. In the score identity $10B\Delta Y=5Q2^k$ cancels the period factor for either numerator parity. Only the full singleton hull supplies the width and both drift signs. The hierarchy from tie to activity to comparison over cuts remains intact.

**R4.** The GF-702 inputs (BinaryProfile lines 66–68 and 197–237) give consecutive labels, $32(D+1)\le Q$, $D\ge2$ and the score congruence. These meet GF-682 §3 on the original pair. For $3\Delta<Q$, the interval $[-\Delta,\Delta]$ contains a unique representative of the observed differences modulo $Q$. All steps have the same sign and magnitude $t_0=\min(n,Q-n)$. Thus $(D+1)t_0\le3(D-1)t_0\le3\Delta<Q$. After reflection if needed, the last of the four marks is $(D+1)t_0$, giving $Q-3\Delta\le P+5$. The other case $3\Delta\ge Q$ is immediate. Both parities give $Q-P\ge H$. At $H=128$ the comparison is $41>28$ and the difference increases thereafter. Consequently

$$
\Delta\ge (Q-P-5)/3\ge(H-5)/3>4\log_2 H,\qquad W_0\ge2^\Delta+1>H^4.
$$

Dividing the score congruence by $H$ and multiplying by $J2^L$ gives $r\mid\Omega$ since $2^Q\equiv s_0\bmod r$. If $r\mid W_0$, then $\Omega-5W_0=(s_0-1)M_0$ forces $r\mid M_0$, hence $r\mid k$, impossible for $1\le k<r$. Zero $M_0$ would force $r\mid5W_0$ with $r>5$. The even invariant has the positive $E^{-1}$ correction in H124. The separate H154–164 estimate has room since $4(5.006)=20.024<20.025<21$ and $5k(r-1)r^{e-5/2}/E<5r^e/(2^{r^e}-1)$.

For two kinks the span is the first gap. The tail is below $1/(16r)$, so for $e\ge3$ the rigidity identity follows by n2. Forward agreement gives $m_1\ge N$, hence $2^{N+5}\mid r-1$. The supplementary law for 2 gives order dividing $(r-1)/2$ modulo $r$. Lifting through a kernel of size $H$ forces even $J$, hence $J=2$, odd $a$ and $5\mid k$. This confirms all three exclusions. Substitution yields $M_0=-5(r-1)$ and $2^{\Delta-1}\equiv-1\bmod r$ without asserting existence.

**H2-Prop3.1.** H226–261 is unchanged from the earlier review pin. I independently squared the triangular coefficient arrays and took constant terms after removing the common translation. This reproduced the GF-699 unit mean and gave

$$
\mu_*=\frac{3481860473101517}{3514925668270080},\quad
\sigma_*^2=\frac{4121660653177254857019955041719}{3570509009051057988668048906649600},\quad
L_B=\frac{2197950212779}{1431656448}.
$$

The positive bump and sine cap give the required moment and minorant bounds, including the excluded endpoint. GF-689 Lemma 3.1 applies from stage one since $H_1\ge e^{5322}>5110$. The largest occupied stage dominates the sum of earlier frequencies by the imposed spacing, preserving mass, matched variance and stabilization. Shell membership uses $\lvert h\rvert$ for both signs. The earlier Fourier norm costs at most $\exp(0.001\lambda N_j)$. At $N=10000$ the onset sides are approximately $5292.193>5283.521$, and division by $N$ preserves the margin by opposite monotonicities.

The squared positive part of $\mu_*-\max_b A_{j,b}$ is bounded by the matched squared error for each base before averaging. Its expectation is at most $\sigma_*^2/m_j$, summable by spacing. This allows a sample-dependent successful base. The resulting excess $200419/400000>1/2$ bounds all four ranges along the stages. GF-663 separates this full-measure event from the Lebesgue law, proving singularity. Decay gives atomlessness and GF-675 Theorem 1.5 gives almost-sure absolute normality. The global witness has $c=1.01<\sqrt{2I(1/2)}$ and $\lambda=0.5322<I(1/2)$.

**H2-Thm3.2.** The derivative $-D_{\rm KL}(p\Vert q)$ gives the required monotonicity up to $q=1$ by continuity. The clipped minimizer of the dual expression is $\max(0,(1-u)/t-1/(e^t-1))$. The derivatives match at $w=1$. Subtracting the strictly convex comparison gives strict concavity. The quarter-point differences are approximately $0.109086$ and $0.103459$, both above $1/10$. The two chords therefore give the stated $2/5$ margin. At $u\ge1/2$ either the cost is positive or $u>1/2$. Complementation preserves the KL cost. For each fixed probe, subtracting all negative parts leaves at least $\theta_0\gamma K_j/4$. Absolute Fourier summability permits extraction before taking $j\to\infty$ and then $\alpha\uparrow\alpha_{\max}$. The conclusion requires the stated count and cancellation bounds.

**Editorial scope.** H199 and H335–338 agree with [the Phase 96 impact record](../phase96/Publication.md) and [dispatch §H](../../docs/phase97-dispatch.md). No automatic *Profile v2* change is required. Expanded *BaseRange* retains zero release holds. Package E assumes an extra $(\log u)^2$ factor in the decay exponent. Finite critical saturation, general R2/R4 exclusion and rational minimization remain **Open**.

## Finite certificate and hygiene

All four package files, including the attributes file, matched the pinned Git blobs byte for byte. Each copy had zero CR bytes. I found no private, host or machine-local paths. An independent AST walk of V found zero floating-point or complex constants or type references, zero true divisions including augmented division, and zero assertions.

I ran Python 3.13.13 on AMD64 in four fresh scratch directories, copying only the verifier and, when requested, [the expected bytes](../../notes/phase97/Structural/expected.txt). The verifier SHA-256 was `023d94c3196f6bbad965b8cf365d5eeaaea84d2c126f87e745f3468669373ed7`. The commands were

~~~sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

All four completed in 0.44–0.46 seconds each with unchanged inputs, exit 0, empty stderr and identical 1,141-byte LF stdout matching the expected file, SHA-256 `c84965c7a1523ee5abcd40958f41d359e50d5827ec38d0172d5a6a6e5091985e`. I counted 23 internal rejections. The series tails and rounding directions in V102–280 enclose the comparisons. The modular check uses the full order of 7 and degree $508+2046=2554<4096$. The synthetic exponent 3 at V700–710 tests algebra only.

For $a/d=1/17$ the sorted neighbors are $4,8,9$ at ranks $2,3,4$. I get $\rho=13$, scaled drifts $-19/34,2/17$, gap comparisons $32>13$ and $8>4$, and $26/57<15/19<49/57$ for the trapped fraction. Independently enumerating **every translation** for the four $(Q,P)$ pairs in V672, unit $n$ and $2\le D\le11$ gave 2,720 candidates. Of these, 2,484 passed the four-gap premise, including 248 with $D=2$. All 266,972 admitted translations satisfied the bound. The short-span case occurred for 420 triples, including 262 with $D\ge3$.

All 15 separate optimized scratch mutations exited 1 with the intended ValueError and empty stdout. They changed an expected byte, expected line endings, a source line ending, an assertion, the directional gap sign, branch entry, trapping inequality, general span bound, step bound, wrap bound, offset sign, invariant correction sign, parity threshold, witness onset and modular variance. The three geometric mutations targeted $D\ge3$ specifically. Source mutations ran without transcript comparison so the mathematical and coverage checks themselves had to reject them.
