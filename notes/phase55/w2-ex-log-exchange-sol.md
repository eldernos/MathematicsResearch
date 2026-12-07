# Phase 55 W2-Ex-Log · Signed remainder and lag tests for ln 2

1. **Desired theorem.** Prove \(D^-(\ln 2;4)<1\), or force a base-4 digit at arbitrarily late matched shifts of the two logarithm heads.
2. **Previous best result.** W1-LogA certifies whole matched windows from absolute rational heads. W1-LogB gives a fourth-label sufficient test and a three-fixed-point equivalence for the Taylor remainder. W1-PiB gives the finite lag inequality for radix orbits.
3. **First missing implication.** Prove positive prefix density of designated signed separations or of the requisite Taylor label events on unbounded prefixes.
4. **New arithmetic input.** Intersect the paired CRT interval with the Taylor interval at \(i=2n\). Consecutive levels cover the prefix and have a summable signed width for the total. The same rows give a mod-9 Taylor switch and an exact test for cancellation of a free cofactor in a relative phase.
5. **Strongest counterexample.** The transcendental \(\mu=(3+\sqrt5)/2\) control can pass every certified row of this finite literal benchmark and still have \(D_N\to1\). Both mod-9-preserving translations pass the finite discrepancy tests while retaining their respective digit avoidance.
6. **Smallest useful success.** A rational signed lag score differs from the true score by less than \(1/(2N)\), uniformly in the lag. Certified three-label mismatches on the same rows also give a necessary and sufficient test for each discrepancy gap. The finite benchmark separates verification of the literal origin from evaluation of the digit and discrepancy predicates.

[W1-LogA](w1-log-numerators-sol.md) · [W1-LogB](w1-log-remainder-astra.md) · [W1-PiB](w1-pi-discrepancy-astra.md)

## 1. Paired and Taylor numerators at the same shift

**Paper proof.** Write \(x=\ln 2\), \(S=\alpha_{2,3}=\sum_{a\ge1}2^{-3^a}/3^a\), and \(R=x-S\). Let \(Tz=\{4z\}\) and \(d(z)=\lfloor4\{z\}\rfloor\). Use extreme interval discrepancy \(D_N(z;4)\) on the shifts \(0\le n<N\). Denote its lower and upper limits by \(D^-,D^+\). We use the base-4 normality of \(S\) as in W1-LogB §1.

At \(q=3^m,\ m\ge1\), use exactly the shifts

\[
B_q=\{(q+1)/2,\ldots,(3q-1)/2\}.
\]

These ranges partition \(n\ge2\). For \(q<p<4q/3\) prime, the Phase 54 two-digit starts are \(n=(p+1)/2,\ldots,p-1\). Their digits occupy the one-digit shifts \(W_{q,p}=[(p+1)/2,p+1)\), all in \(B_q\), with \(|W_{q,p}|=(p+1)/2\).

Use W1-LogA's literal \(L_q\) and Legendre approximants \(S_r=N_r/D_r\), including \(L_1=19/27,\ (D_0,N_0)=(1,0),\ (D_1,N_1)=(3,2)\). The original pair and adjacent-order refinement give

\[
S_{q-1}<S_{q+1}<x,\qquad
x\in P_q=\bigl(S_{q+1},\ \min(L_q,S_{q+1}+h_q/14)\bigr),\qquad
h_q=\frac{2}{(q+1)D_qD_{q+1}} .
\]

W1-LogA's CRT reconstructs the whole remainder in any reduced denominator, with the exact residual block when small-prime blocks leave a cofactor. On a digit span of length \(D\) after shift \(n\), the scaled interval \((a,b)=4^{n+D}P_q\) admits the integers \(\lfloor a\rfloor,\ldots,\lceil b\rceil-1\) for the floor. A two-clock test splits the same real interval at boundaries for \(x\) and \(9x\).

At \(i=2n\), let \(H_i=\sum_{\ell=1}^i2^{i-\ell}/\ell\) and \(G_i=\sum_{3^a\le i,\ a\ge1}2^{i-3^a}/3^a\), as in W1-LogB. Their empty sums are zero. Define \(K_n=4^n P_q\cap (H_i,H_i+1/(i+1))\) at \(n\in B_q\). At \(n=0,1\) use just the Taylor interval. On \(B_q\) the Stoneham sum in \(G_i\) stops at \(q\), giving \(0<4^nS-G_i<\kappa_n=2^{i-3q+1}/(3q)\). At \(n=0,1\) use \(\kappa_n=1/(i+1)\). The signed total and remainder conditions are

\[
4^nx\in K_n,\qquad
4^nR\in J_n=(K_n-G_i-(0,\kappa_n))\ \cap\ (H_i-G_i,H_i-G_i+1/(i+1)).
\tag{1}
\]

The width of \(J_n\) tends to zero. The digit mask \(M_n\) from \(J_n=(a,b)\) consists of the residues modulo 4 of \(\lfloor4a\rfloor,\ldots,\lceil4b\rceil-1\). These are exactly the digits allowed by the real interval, including wrap and a strict upper endpoint on a digit boundary.

Set \(E_i=\operatorname{lcm}(1,\ldots,i)\), \(E_0=1\), \(V_i=[E_i(H_i-G_i)]_{E_i}\) and \(k=i+2\). The four exact labels from W1-LogB §3 are

\[
b_n=[\lfloor3G_k\rfloor]_4,\qquad
a_{j,n}=[\lceil 2^kj/3-G_k\rceil-1]_4,\qquad j=0,1,2.
\]

The raw fourth-label test is \(b_nE_i\le4V_i<(b_n+1)E_i\). The raw mismatch tests exclude the corresponding intervals for \(a_{j,n}\). Formula (1) couples these to the paired heads. The raw phase \(H_i-G_i\) is increased by \(\tau_n-\sigma_n\), where \(\tau_n=4^nx-H_i\in K_n-H_i\), \(\sigma_n=4^nS-G_i\in(0,\kappa_n)\), and \(0<\tau_n-\sigma_n<1/(i+1)\). To certify a true fourth label require \(M_n=\{b_n\}\). To certify a mismatch with \(j/3\) require \(a_{j,n}\notin M_n\).

**Paper proof (the 3-primary switch).** For \(m\ge2\) and \(n\in B_q\), in \(\mathbb Z_{(3)}\),

\[
q(H_i-G_i)\equiv
\sum_{\substack{1\le a\le \lfloor 3i/q\rfloor\\a\notin\{1,3\}}}
\frac{3\,2^{i-aq/3}}{a}\pmod 9.
\tag{2}
\]

An \(\ell\) with \(v_3(\ell)\le m-2\) contributes a multiple of 9 after multiplication by \(q\). The other denominators are multiples \(a q/3\) with \(1\le a\le8\). The removed powers in that range are \(q/3\) and \(q\). Modulo 3 only \(a=6\) can contribute, with residue \(2\) since \(i\) is even. The normalized residue is 0 for \(i<2q\) and 2 for \(i\ge2q\). The same row carries \(4^nS_{q-1}\equiv0\pmod9\) from LogA, while \(q27^qL_q\) is a 3-unit since only \(j=q\) survives reduction of its numerator formula. These three congruences use different normalizations. Formula (1) carries the real phase between them.

## 2. Prefix equivalences

**Paper proof (three fixed points).** Put \(m_N^{\rm cert}=\min_j N^{-1}\#\{n<N:a_{j,n}\notin M_n\}\) and \(C_N^{\rm cert}=N^{-1}\#\{n<N:M_n=\{b_n\}\}\). Along every sequence of prefixes tending to infinity,

\[
D_N(x;4)\longrightarrow1\quad\Longleftrightarrow\quad m_N^{\rm cert}\longrightarrow0 .
\tag{3}
\]

The forward direction uses \(m_N^{\rm cert}\le m_N\) for the true W1-LogB statistic. For the reverse direction, for each \(j,n\) choose a point of the open \(J_n\) with digit \(a_{j,n}\) when one exists, and any point of \(J_n\) otherwise. The selected digits form a W1-LogB raw test \(d(T^nR+\xi_{j,n})\) with \(|\xi_{j,n}|\le |J_n|\to0\), with a fixed perturbation sequence for each \(j\). If the minimum tends to zero while \(D_N\) stays below \(1-\epsilon\) on a subsequence, pass to a further subsequence with fixed minimizing \(j\) and apply the raw converse of W1-LogB §2.

Thus \(D^-<1\) is equivalent to \(\limsup m_N^{\rm cert}>0\), and \(D^+<1\) to \(\liminf m_N^{\rm cert}>0\). The criterion for \(D^-\) is also equivalent to a positive certified mismatch fraction for each \(j\) along its own unbounded sequence. If the latter holds while \(\limsup m_N^{\rm cert}=0\), (3) would give \(D_N\to1\). Then \(\min_j E_{j,N}\to0\) for the true mismatch fractions. The true match sets are disjoint, so eventually the minimizing true label is fixed by the \(1/(N+1)\) step bound in W1-LogB §2. Its certified mismatch fraction is bounded by its vanishing true fraction, a contradiction. In the other direction a subsequence with positive minimum works for all three labels.

The permutation gives \(C_N^{\rm cert}\le m_N\). A positive upper density \(c\) of certified fourth labels gives \(D^-\le1-3c/16\). A lower density \(c\) gives the same bound for \(D^+\). W1-LogB gives these bounds with the raw Taylor counts as well. A window hit fraction \(\gamma\) on an unbounded sequence of \(W_{q,p}\) gives \(c\ge\gamma/2\) for prefixes ending at \(p+1\).

**Paper proof (signed lag equivalence).** For \(1\le h<N\), define

\[
I_{n,h}=(4^h-1)K_n\ \cap\ (1-4^{-h})K_{n+h},
\qquad
\Lambda_{N,h}=\frac1N\sum_{0\le n<N-h}\min_{v\in\overline I_{n,h}}\|v\|.
\tag{4}
\]

Here \(\|v\|\) is distance to the nearest integer. Both endpoints concern the same \(x\), so \((4^h-1)4^nx\in I_{n,h}\). The minimum is zero if the closed tube meets an integer and is the smaller endpoint distance otherwise. It is the infimum from the two endpoint tubes alone. From \(D_r\ge3^r\) and \(i\le3q-1\),

\[
|K_n|\le\frac{(8/9)^q}{42(q+1)}\quad(n\in B_q),\qquad
\sum_{n\ge1}|K_n|
\le \frac13+\frac1{42}\sum_{j\ge3}(8/9)^j<\frac12 .
\]

Distance to the nearest integer is 1-Lipschitz and \(|I_{n,h}|\le |K_{n+h}|\). With \(A_{N,h}(x)=N^{-1}\sum_{n<N-h}\|(4^h-1)4^nx\|\), W1-PiB's inequality gives

\[
0\le A_{N,h}(x)-\Lambda_{N,h}<\frac1{2N},\qquad
\Lambda_{N,h}\le1-D_N(x;4).
\tag{5}
\]

For \(\Lambda_N=\max_{1\le h<N}\Lambda_{N,h}\), the W1-PiB converse gives

\[
\frac{N}{8(N-1)}(1-D_N(x;4))^2<\Lambda_N+\frac1{2N}.
\tag{6}
\]

In particular \(D^-<1\) is equivalent to \(\limsup\Lambda_N>0\), and \(D^+<1\) to \(\liminf\Lambda_N>0\). If \(C\) starts in a matched window have minimum at least \(\eta\), then \(D_{p+1}(x;4)\le1-C\eta/(p+1)\). The equivalence allows varying lags. The Taylor-only total tube also gives the limiting equivalences, with \(O(\log N)\) summed width in place of the paired bound \(1/2\).

**Paper proof (logarithmically many certificates).** For every fixed \(h\ge1\), the prefix of length \(N\) has at least \(\log N/\log(179/50)-O_h(1)\) starts whose signed minimum in (4) is at least \(31/160\). **External input.** Marcovecchio's published bound \(\mu(\ln2)<3.57455391<179/50\) gives \(|x-u/v|\ge c\,v^{-\beta}\) for all positive denominators, where \(\beta=179/50\) and \(c>0\) absorbs small denominators. [Marcovecchio, *The Rhin–Viola method for log 2*, Theorem 1.1, Acta Arithmetica 139 (2009), p. 147](https://www.impan.pl/shop/en/publication/transaction/download/product/82234#page=1)

Indeed let \(s=4^h-1\), and consider a run \(a,\ldots,b\) of shifts with \(\|4^n s x\|<1/5\). Choose the signed nearest-integer lifts \(v_n\). Since \(4v_n-v_{n+1}\) is integral and has absolute value less than 1, it is zero. Thus \(|v_a|<4^{-(b-a)}/5\). The irrationality bound applied at denominator \(s4^a\) gives \(|v_a|\ge c(s4^a)^{1-\beta}\), so \(b\le\beta a+O_h(1)\). Consecutive starts with distance at least \(1/5\) therefore satisfy \(n_{j+1}\le\beta n_j+O_h(1)\), which gives the count, also after dropping the last \(h\) shifts. Eventually \(|I_{n,h}|<1/160\), so these starts have the claimed rational certificate. At \(h=1\), a repeated first digit \(dd\) puts \(T^nx\) at distance at most \(1/16\) from \(d/3\bmod1\), so its displacement norm is at most \(3/16<31/160\). Each of these lag-one certificates forces a digit change on its two-digit window. The count is over the consecutive ranges \(B_q\), with no guarantee of its distribution among the smaller prime windows.

**Paper proof (loss of phase information).** If only \(V_i\bmod M\) is supplied for \(M\mid E_i\), let \(L=E_i/M\). Its lifts are equally spaced at step \(1/L\), so all four raw digit cells remain possible for \(L\ge4\). Under multiplication by \(4^h-1\) their relative phases form a translate of the \(d\)-point grid for \(d=L/\gcd(L,4^h-1)\). The exact minimum is \(\|dv\|/d\) for any representative \(v\) of that translate, and is at most \(1/(2d)\). The unknown lift disappears exactly when \(L\mid4^h-1\). The same calculation applies to the odd denominator of a free common translation of the paired heads. If there are pole exclusions take the minimum over the permitted images from W1-LogA (5). This is a sharp bound for unrestricted lifts at a single index. Successive Taylor rows retain the constraints of their recurrence.

For a lag in the remainder, its signed displacement and the core's signed displacement add to the total. The reverse triangle inequality gives \(A_{N,h}(x)\ge |A_{N,h}(R)-A_{N,h}(S)|\), with the stronger bound from averaging the absolute difference of their per-row norms. Positive remainder norms alone can coexist with cancellation in the total. Likewise the difference \(L_q-S_{q-1}\) bounds an approximation error. The orbit displacement in (4) involves \(4^h-1\) and can change under common translation.

The W1-LogB alternating runs \(0.1^1 2^1 1^2 2^2\ldots\) explain the need for variable lags in the converse. They have \(D_N\to2/3\), while every fixed lag score tends to zero. For fixed \(L,h\), only \(O((L+h)\sqrt N)\) starts have a run boundary in the next \(L+h\) digits. Elsewhere both phases are within \(4^{-L}\) of the same fixed point. Letting \(L\) grow after \(N\) proves the assertion.

## 3. Controls and finite benchmark

**Paper proof (finite versus unbounded anchoring).** The W1-LogB Fibonacci-digit family supplies a transcendental \(y\) with \(\mu(y)=(3+\sqrt5)/2\), disjunctive digit sequence and \(D_N(y;4)\to1\) after any prescribed finite prefix. It has normal remainders against every base-4 normal core by W1-LogB §1. For each fixed \(h\ge1\), \(A_{N,h}(y-S)\to1/4\) and \(A_{N,h}(S)\to1/4\), using uniform phases and the nonzero integer multiplier \(4^h-1\), while \(\max_h A_{N,h}(y)\to0\). At each fixed positive separation threshold it has \(O((\log N)^2)\) separated pairs uniformly in \(h\). At least one endpoint must start close to a nonzero digit in a bounded length chosen from the threshold, and each endpoint is counted at most once on each side. Its finite irrationality measure also yields the logarithmic lower count by the preceding run argument. Its raw and certified fourth-label fractions tend to zero for valid shrinking tubes, and its certified mismatch fraction for the zero fixed point tends to zero. Any finite system of strict literal enclosures of \(x\) contains a dyadic cylinder, so the control can pass every certified score supplied by that system. The shrinking absolute Legendre brackets over unbounded levels pin the real to \(x\). This is the scope in which the literal origins distinguish \(x\) from every such proxy.

**Finite certificate.** The replay uses \(q=3,9,27,81,243,729\), all \(0\le n<734\), and the least eligible prime at every level \(q\ge9\). It reconstructs the heads and checks their absolute 3-primary congruences, checks (2) at each applicable row, reconstructs scaled CRT residues of the actual heads, and compares strict whole-window word extraction with an independent fixed-point atanh enclosure. That enclosure and a Stoneham tail interval check the soundness of the signed remainder masks and lag counts. Lags are \(1,2,5,11\), with threshold \(1/8\).

- At \(q=243,p=251\), the 126 matched shifts give 29 raw and 29 certified true fourth-label hits, mismatches \((98,90,93)\) and lag counts \((89,91,99,85)\). The prefix of length 252 gives 69 raw and 67 certified fourth-label hits, mismatches \((196,189,183)\) and lag counts \((189,185,188,185)\). These certify \(D_{252}(x;4)\le29/32\). The \(31/160\) lag-one test certifies 75 window switches and 153 prefix switches.
- At \(q=729,p=733\), the 367 matched shifts give 97 raw and 97 certified true fourth-label hits, mismatches \((273,272,286)\) and lag counts \((281,276,265,271)\). The prefix of length 734 gives 194 raw and 192 certified fourth-label hits, mismatches \((557,551,549)\) and lag counts \((553,554,548,548)\). Lag two gives \(D_{734}(x;4)\le1-277/2936\). The \(31/160\) test certifies 231 window switches and 454 prefix switches.
- The adjusted \(j=6\) proxy keeps the \(L_{243},S_{242}\) denominators and \(N_{242}\equiv0\pmod9\). It preserves the tested Taylor denominator lattice and (2) after translating the Taylor origin too. Its two windows are zero-free and have zero protected shifts, versus 29 and 32 for the literal \(x,9x\). Its translated signed interval resolves. It has 46 translated raw and 38 true fourth-label hits, mismatches \((107,110,73)\), lag counts \((103,60,72,77)\) and 79 certified switches. None of the positive lags through 125 kills its translation. It fails 45 of the 46 large-prime \(L_{243}\) anchors (including 73) and the literal Taylor intervals.
- The adjusted `ab002c1f…` proxy keeps the \(S_{18}\) denominator and \(N_{18}\equiv0\pmod9\). The two 28-word sets remain disjoint. It uses only digits \(\{1,2\}\) in shifts \([1,46)\) while its \(9x\) companion uses all four. It has nine translated raw and four true fourth-label hits, mismatches \((45,11,38)\), lag counts \((12,10,11,13)\) and eight certified switches. It fails the common \(L_9\) denominator and the literal Taylor intervals.
- The \(\mu=(3+\sqrt5)/2\) control can use the literal 3,926-bit dyadic cylinder verified to lie inside all 734 tested finite paired, Taylor total and Taylor remainder enclosures. Starting the Fibonacci inserts after base-4 digit 31,408 and zero-filling up to that point gives a concrete continuation of the prefix. At \(N=15704\) the first 1,963 shifts account for \(1/8\) of the sample and every later sampled shift has at least \(N\) initial zero digits. Hence \(1-D_N(y;4)\le1/8+4^{-N}\) there. The asymptotic discrepancy and remainder properties follow from the Wave I proof.

Combining the two nested lag-one threshold counts gives the stronger finite bounds \(D_{252}(x;4)\le3873/4480\) and \(D_{734}(x;4)\le50693/58720\). With \(C_{\rm lo},C_{\rm hi}\) the two prefix counts, (5) gives a gap of at least \((20 C_{\rm lo}+11 C_{\rm hi})/(160N)\).

The translated controls show that finite fourth-label, mismatch and lag counts can all be positive in windows that avoid digits. Even a prescribed finite run of literal signed enclosures is compatible with the sparse transcendental. **Open.** An unconditional discrepancy gap still needs an unbounded positive prefix mass of certified events for the literal numerators. For a specified recurrent digit, the remaining test is whether the actual whole-window intervals exclude the avoiding words on arbitrarily late levels.

## 4. W2-Hail handoff

The proposed `paired-log` extension uses job tag `P55-Paired-Log-Signed-v1` and keeps the six-card Phase 54 replay as an equality control. The standalone tests were run on Hail. The extended bounded batch is a handoff.

- Manifest keys are exactly `job` and `evaluations`, with 1 to 128 evaluations. A literal evaluation has exactly `kind: "signed-log-v1"`, `q`, `p`, `lags` and `threshold`. Accept \(q=3^m,\ 2\le m\le8\), and \(p\) the least prime in \(q<p<4q/3\). Require a nonempty strictly increasing list of integer `lags` in \([1,32]\) with each lag smaller than \((p+1)/2\). Encode `threshold` as a reduced pair `[a,b]` of positive integers with \(0<a/b\le1/2\). Calibrate at \(q=243\) and 729 with `lags: [1,2,5,11]` and `threshold: [1,8]`, and with `lags: [1]` and `threshold: [31,160]`.
- A control evaluation has exactly `kind: "signed-control-v1"` and `id`, with ID one of `j6-mod9`, `ab002c1f-mod9` and `mu-finite-mimic`. Use the fixed shifts, lags, offsets or cylinder prescription in the script. Require all three controls in the first batch and replay the legacy six decisions `PROMOTE, REJECT, REJECT, UNDECIDED, PROMOTE, REJECT` in the existing job.
- Each literal result has `anchor_checks` with Boolean keys `seeds`, `crt`, `three_primary` and `signed_intersection`. Return `window: [start,end]` with exclusive end, `prefix_length`, and `window_counts` and `prefix_counts`. Each count object has exactly `raw_fourth`, `certified_fourth`, `certified_mismatches` (in \(j=0,1,2\) order) and `lag_hits` (in input lag order). Count pairs only when both endpoints are in the corresponding range. Return `lag_gap` as the reduced pair \([u,v]\) equal to \(\eta\max_h(\text{prefix lag hits})/(p+1)\), including \([0,1]\) for zero. Supply `window_word` as a base-4 string with leading zeros for a whole-window singleton or JSON null otherwise. In the latter case supply `digit_masks` as a list of one integer per position with bit \(j\) set for each feasible digit \(j\). Bind each stage to its spec, and the replay to the manifest and scorer hashes. Check the literal and translated calibration counts before extending the levels.

## 5. Verification and review

**Finite certificate.** Run [phase55_w2_ex_log_sol.py](../../scripts/phase55_w2_ex_log_sol.py) as follows. The executable is `python3` on Hail.

~~~sh
python -I -B scripts/phase55_w2_ex_log_sol.py
python -I -B -O scripts/phase55_w2_ex_log_sol.py
~~~

The AST audit rejects float and complex literals and constructors, true division, assertions, and unchecked exponentiation with `**`, including negative powers. Its 13 negative controls are replayed under both modes. All bounded numerical predicates use integers and `Fraction`. The script was a new input at base `9407400e45ae9e3b33778b608d69cd4a0f5775ef`, with the Wave I input notes in the shared worktree.

- Windows AMD64 CPython 3.13.13 and Hail Linux 7.0.0-43-generic x86_64 CPython 3.14.4 each ran both modes. All four processes exited zero with empty stderr and 1,179 identical ASCII stdout bytes with LF line endings. The script's input bytes were unchanged after all runs.
- Script SHA-256 `59085d5de7244baf566badbc0a4b475ddaa1eb2a7dd04adcc012a1f175198ed6` (19,260 bytes).
- Stdout SHA-256 `1676f8e3f74b6189678b831579285db3540f8480e8b9bcaeb38b7481b4dec46e`.
- Input note byte hashes, in the order LogA, LogB, PiB, are `a9e5c6839affc5dd461286b190238061c24e071aca72152e40322cce9cf55a36`, `ac793f797423d3375421092d7e357d97e8949e03f10b3a04949720561605d03e` and `e345f02af03aa9b82b1dcb5b2f4bebe49eaa21cb169fa442780e43a871b2fdef`.

**Paper proof, self-reviewed.** The open-endpoint floor conventions, signed Taylor correction, finite-choice quantifier in (3), and right-endpoint width sum in (5) were checked separately. The normality of the Stoneham core and the properties of the sparse control use the cited Wave I inputs. Cross-model review is not independent human peer review.
