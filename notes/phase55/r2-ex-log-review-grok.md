# R2-Ex-Log-Grok · Adversarial review of W2-Ex-Log-Sol

**Verdict: Accept.**

Reviewed [notes/phase55/w2-ex-log-exchange-sol.md](C:/Users/chaos/MathematicsResearch/notes/phase55/w2-ex-log-exchange-sol.md) and [scripts/phase55_w2_ex_log_sol.py](C:/Users/chaos/MathematicsResearch/scripts/phase55_w2_ex_log_sol.py) on `research/phase-55-classical-recurrence-and-discrepancy`. No Critical, Major, or Minor findings. One Nit is recorded below and does not affect the argument or the certificate. This cross-provider AI review is not independent human peer review.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

In (5) the second clause is written `|\Lambda_{N,h}\le1-D_N(x;4)`. The opening bar is unmatched. The inequality that belongs there is \(\Lambda_{N,h}\le1-D_N(x;4)\), and that is what the lag argument and the finite bounds use.

## 1. Signed tubes and the \(1/(2N)\) gap

Write \(x=\ln2\), \(S=\sum_{a\ge1}2^{-3^a}/3^a\), and \(R=x-S\). For \(q=3^m\) the blocks
\[
B_q=\bigl\{(q+1)/2,\ldots,(3q-1)/2\bigr\}
\]
partition \(n\ge2\): the next block starts at \((3q+1)/2\). For a prime \(q<p<4q/3\), the one-digit window \(W_{q,p}=[(p+1)/2,p+1)\) has length \((p+1)/2\) and sits inside \(B_q\), because \(p<4q/3\le(3q-1)/2\) once \(q>3\).

The paired interval is the W1-LogA bracket. With \(h_q=2/((q+1)D_qD_{q+1})\),
\[
|P_q|\le h_q/14=1/(7(q+1)D_qD_{q+1}).
\]
W1-LogA gives \(D_{n+1}\ge3D_n\) and \(D_0=1\), so \(D_r\ge3^r\). On \(B_q\), \(n\le(3q-1)/2\), hence \(4^n\le2^{3q-1}\). Therefore
\[
|K_n|\le4^n|P_q|\le(8/9)^q/(42(q+1)).
\]
Each block has \(q\) shifts, and \(q/(q+1)<1\), so the block sum is strictly less than \((8/9)^q/42\). The Taylor interval at \(n=1\) has length \(1/3\). Summing the geometric majorant,
\[
\sum_{j\ge3}(8/9)^j=(8/9)^3/(1/9)=512/81,
\]
and
\[
1/3+(1/42)\cdot(512/81)=823/1701<1/2.
\]
Thus \(\sum_{n\ge1}|K_n|<1/2\). The \(n=0\) Taylor interval, of length 1, is outside this sum.

The two scaled copies in (4) are the same real \((4^h-1)4^nx\), so that point lies in \(I_{n,h}\). The tube length satisfies \(|I_{n,h}|\le|K_{n+h}|\). Distance to the nearest integer is 1-Lipschitz, and the score minimizes over the closure, so it is zero precisely when the closed tube meets an integer and is otherwise the nearer endpoint distance. Hence
\[
0\le A_{N,h}(x)-\Lambda_{N,h}\le N^{-1}\sum_{n<N-h}|K_{n+h}|<1/(2N),
\]
uniformly in the lag \(1\le h<N\). W1-PiB gives \(A_{N,h}\le1-D_N\), so \(\Lambda_{N,h}\le1-D_N\). The same comparison with the strict approximation gap and the finite maximum over lags gives (6): W1-PiB has
\[
\frac{N}{8(N-1)}(1-D_N)^2\le\max_h A_{N,h},
\]
and each \(A_{N,h}<\Lambda_{N,h}+1/(2N)\). The Taylor-only tubes have widths \(1/(2n+1)\), so the summed width is \(O(\log N)\) and the limit equivalences survive without the \(1/(2N)\) rate. Both discrepancy equivalences follow: \(D^-<1\) if and only if \(\limsup\Lambda_N>0\), and \(D^+<1\) if and only if \(\liminf\Lambda_N>0\).

The Stoneham tail on \(B_q\) starts at \(3q>i=2n\). Its first term is \(2^{i-3q}/(3q)\), and the later terms are smaller than a factor \(2^{-6q}/3\), so the tail is strictly less than \(\kappa_n=2^{i-3q+1}/(3q)\). Interval subtraction of \((G_i,G_i+\kappa_n)\) is \((K_{\mathrm{lo}}-G_i-\kappa_n,\ K_{\mathrm{hi}}-G_i)\), which is the tube implemented by `subtract`. Intersecting with the positive Taylor remainder interval gives (1). At \(n=0,1\) the same formula with \(\kappa_n=1/(i+1)\) collapses to the Taylor remainder interval.

Open endpoint floors were rechecked. For \(y\in(L,R)\), the attained floors are \(\lfloor L\rfloor,\ldots,\lceil R\rceil-1\), including the case where \(L\) is an integer and excluding a strict integer upper endpoint. The digit mask is those floors modulo 4. A run of four or more consecutive integers contributes every residue. The script's endpoint tests \((-1/4,0)\mapsto\{3\}\) and \((-1/8,1/8)\mapsto\{0,3\}\) match that rule, including the wrap.

## 2. The three fixed-point test

The four labels are the W1-LogB permutation of \(\{0,1,2,3\}\), read at cutoff \(k=i+2\). The raw fourth-label test \(b_nE_i\le4V_i<(b_n+1)E_i\) is \(\lfloor4V_i/E_i\rfloor=b_n\). Because \(4^nR\in J_n\), the true digit lies in \(M_n\). A certified mismatch \(a_{j,n}\notin M_n\) is therefore a true mismatch, and a certified fourth label \(M_n=\{b_n\}\) is a true fourth label. The permutation makes every certified fourth label a certified mismatch for all three \(j\), so \(C_N^{\rm cert}\le m_N^{\rm cert}\le m_N\).

Along any prefix sequence, \(m_N^{\rm cert}\to0\) produces a raw W1-LogB test: on each rational interval \(J_n\), choose a point of digit \(a_{j,n}\) when \(M_n\) allows it and any point otherwise. The error is at most \(|J_n|\to0\), and the raw mismatch fraction equals the certified fraction for that \(j\). W1-LogB's raw converse then forces \(D_N\to1\). The opposite direction is the inclusion \(m_N^{\rm cert}\le m_N\). This is (3), including on subsequences. Consequently \(D^-<1\) if and only if \(\limsup m_N^{\rm cert}>0\), and \(D^+<1\) if and only if \(\liminf m_N^{\rm cert}>0\).

The three-sequence form has the same quantifiers as W1-LogB (2). A subsequence on which the minimum certified fraction is bounded away from zero serves all three labels. Conversely, if every label has a positive limsup while \(m_N^{\rm cert}\to0\), then (3) gives \(D_N\to1\), so the true minimum tends to zero. The true match sets are disjoint. Once the true minimum is below \(1/2\), the \(1/(N+1)\) step bound of W1-LogB §2 freezes the minimizing label, and its certified fraction is at most its vanishing true fraction. W1-LogB's factor \(3/16\) passes to certified fourth labels because \(C_N^{\rm cert}\le m_N\) and \(D_N(S)\to0\). A hit fraction \(\gamma\) on \(W_{q,p}\) contributes density at least \(\gamma/2\) to the prefix of length \(p+1\), since \(|W_{q,p}|=(p+1)/2\).

Formula (2) was re-derived in \(\mathbb Z_{(3)}\). For \(m\ge2\) and \(n\in B_q\), a denominator \(\ell\) with \(v_3(\ell)\le m-2\) contributes a multiple of 9 after multiplication by \(q\). Every remaining denominator is \(\ell=aq/3\) with \(1\le a\le8\). The Stoneham terms in that range are exactly \(a=1\) and \(a=3\), and they are the terms removed from the sum. The resulting term is \(3\cdot2^{i-aq/3}/a\). Modulo 3, only \(a=6\) survives. It lies in range precisely when \(i\ge2q\), and because \(i\) is even its residue is \(2^{i-2q-1}\equiv2\pmod3\), including the unit \(1/2\) at \(i=2q\). Thus the normalized residue is \(0\) for \(i<2q\) and \(2\) for \(i\ge2q\). The displayed congruence itself is modulo 9, and the script checks that stronger statement on every tested row with \(q\ge9\).

The phase-loss calculation matches W1-PiB's cofactor grid. Lifts of \(V_i\bmod M\) are spaced by \(1/L\), \(L=E_i/M\). For \(L\ge4\), W1-LogB already puts every raw digit cell in the set of lifts. Multiplication by \(4^h-1\) leaves the \(d\)-point grid \(d=L/\gcd(L,4^h-1)\). For any representative \(v\), the minimum distance from that grid to the integers is \(\|dv\|/d\le1/(2d)\), and the lift cancels exactly when \(d=1\), that is \(L\mid4^h-1\). On each row the reverse triangle inequality on the circle gives \(\|(u_n+v_n)\|\ge\bigl|\|u_n\|-\|v_n\|\bigr|\), so averaging yields the stronger per-row form of \(A_{N,h}(x)\ge|A_{N,h}(R)-A_{N,h}(S)|\).

The alternating run \(0.1^1 2^1 1^2 2^2\ldots\) is the W1-LogB example with \(D_N\to2/3\). A constant block of length \(L\) lies within \(4^{-L}\) of \(d/3\). Boundaries up to \(N\) number \(O(\sqrt N)\), so only \(O((L+h)\sqrt N)\) starts see a boundary in the next \(L+h\) digits. Sending \(L\to\infty\) after \(N\to\infty\) forces every fixed-lag score to zero. Variable lags are necessary for the converse.

## 3. Irrationality input and the sparse control

Marcovecchio, Theorem 1.1, Acta Arithmetica 139 (2009), p. 147, states \(\mu(\ln2)<3.57455391\). Under that paper's definition the least such exponent is strictly smaller than \(179/50=3.58\), so \(179/50\) itself is an irrationality measure: for a positive \(\varepsilon\) small enough that \(3.57455391+\varepsilon<179/50\), one has \(|x-u/v|>v^{-179/50}\) for every large denominator. The finitely many remaining denominators contribute a positive constant \(c\) because \(x\) is irrational. The label **External input** on that citation is the right one. The counting argument that follows is **Paper proof**.

A run of shifts with \(\|(4^h-1)4^nx\|<1/5\) has signed errors \(v_n\) satisfying \(4v_n-v_{n+1}=0\), because that integer has absolute value strictly less than 1. Hence \(|v_a|<4^{-(b-a)}/5\). The measure bound at denominator \((4^h-1)4^a\) gives \(|v_a|\ge c\bigl((4^h-1)4^a\bigr)^{1-\beta}\) and therefore \(b\le\beta a+O_h(1)\). Starts separated by at least \(1/5\) obey the same recurrence, including after the last \(h\) shifts of a prefix are dropped. The count is at least \(\log N/\log(179/50)-O_h(1)\). Eventually \(|I_{n,h}|<1/160\), so those starts have tube minimum greater than \(1/5-1/160=31/160\).

At lag one, a repeated digit \(dd\) puts \(T^nx\) at distance at most \(1/16\) from \(d/3\). The distances inside the two-digit cylinder are at most \(1/16\), \(1/24\), \(1/24\), and \(1/16\) for \(d=0,1,2,3\). Thus \(\|3T^nx\|\le3/16=30/160<31/160\). A tube minimum of at least \(31/160\) forbids a repeated digit.

The W1-LogB control \(y\) with \(\mu(y)=(3+\sqrt5)/2\) has \(D_N(y;4)\to1\), so \(\max_h A_{N,h}(y)\to0\). Normality of \(y-S\) and of \(S\), for any fixed \(h\ge1\), pushes both multiplied orbits to the mean value \(\int\|t\|\,dt=1/4\). A pair separated by a fixed positive threshold needs a nonzero digit within a bounded initial block of one endpoint, uniformly in \(h\), and W1-LogB has \(O((\log N)^2)\) nonzero digits. Concentration at \(0\) kills certified fourth labels and the certified mismatch against the zero fixed point, for any valid shrinking tube. Any finite family of strict open enclosures of \(x\) contains a dyadic cylinder, so the control can meet every finite literal score. The shrinking Legendre brackets are what pin the literal origin.

## 4. Finite certificate and the three controls

The replay section is labeled **Finite certificate**. The bound \(D_{734}(\ln2;4)\le50693/58720\) is a finite-\(N\) consequence of those counts, not an asymptotic gap. The unconditional gap is labeled **Open** in the following paragraph.

Both modes printed the same counts. For \(q=243\), \(p=251\), the window \(n\in[126,252)\) has raw and certified fourth-label counts \(29,29\), mismatches \((98,90,93)\), lag hits \((89,91,99,85)\), and \(75\) strong switches. The prefix of length \(252\) has \(69,67\), \((196,189,183)\), \((189,185,188,185)\), and \(153\) strong switches. For \(q=729\), \(p=733\), the window of \(367\) shifts has \(97,97\), \((273,272,286)\), \((281,276,265,271)\), and \(231\) switches. The prefix of length \(734\) has \(194,192\), \((557,551,549)\), \((553,554,548,548)\), and \(454\) switches. The least prime in \((729,972)\) is \(733\).

Lag-one hits at threshold \(1/8\) give
\[
1-D_{252}\ge189/(8\cdot252)=3/32,\qquad D_{252}\le29/32,
\]
and lag two at \(N=734\) gives
\[
554/(8\cdot734)=277/2936.
\]
The thresholds nest: \(31/160>1/8\). With \(C_{\rm lo}\) the \(1/8\) count and \(C_{\rm hi}\) the \(31/160\) count,
\[
\Lambda\ge(20C_{\rm lo}+11C_{\rm hi})/(160N).
\]
The two prefix pairs \((189,153)\) and \((553,454)\) reduce to gaps \(607/4480\) and \(8027/58720\), hence
\[
D_{252}\le3873/4480,\qquad D_{734}\le50693/58720.
\]
Both are strictly stronger than the single-threshold bounds.

The adjusted \(j=6\) line keeps the \(L_{243}\) and \(S_{242}\) denominators, restores \(N_{242}\equiv0\pmod9\) after subtracting \(35/32\), and fails \(45\) of the \(46\) large-prime anchors, including \(73\). Its windows are the zero-free counts \((0,46,58,22)\) and \((0,54,49,23)\). Protected shifts use the Phase 54 rule \((u+v)\bmod16\in\{0,1,2,3\}\) on \(n=126,\ldots,250\), which is \(125\) slots inside the \(126\)-digit window. The literal clocks have \(29\) and \(32\) protected shifts; the translate has none. The printed payload is raw/true fourth \((46,38)\), mismatches \((107,110,73)\), lags \((103,60,72,77)\), and \(79\) switches. No lag \(1\le h\le125\) kills the odd part of the offset. The translated bracket at bit offset \(252\) resolves, and the literal Taylor intervals reject the translate.

The adjusted `ab002c1f…` line keeps the \(S_{18}\) denominator and \(N_{18}\equiv0\pmod9\), changes the \(L_9\) denominator, and separates two \(28\)-word families of width \(61\). On shifts \([1,46)\) the digits are \((0,37,8,0)\), hence the alphabet \(\{1,2\}\), while the \(9x\) companion \((29,5,6,5)\) uses all four digits. The payload is raw/true fourth \((9,4)\), mismatches \((45,11,38)\), lags \((12,10,11,13)\), and \(8\) switches. Both translates therefore post positive finite fourth-label, mismatch, and lag scores on windows that still avoid digits.

The \(\mu\) control checks a \(3926\)-bit cylinder, \(5\cdot734+256\), inside all \(734\) tested paired, Taylor, and remainder enclosures. That is \(1963\) base-4 digits. Zero-filling through digit \(31408=2\cdot15704\) leaves, at \(N=15704\), the first \(1963=N/8\) shifts outside the forced zero region. Every later shift \(n\) starts at least \(31408-n\ge15705\ge N\) zero digits, so those points lie in \([0,4^{-N})\). The gap formula gives \(1-D_N(y;4)\le1/8+4^{-N}\) for this explicit continuation. The script checks the cylinder and the index relation; the discrepancy inequality is the exact count above. The asymptotic \(D_N\to1\) statement is referred to the W1-LogB proof and is not presented as a new finite measurement.

The `paired-log` manifest is a handoff, not an output of this script. Its calibration lags \([1,2,5,11]\) and \([1]\), thresholds \([1,8]\) and \([31,160]\), and the three control identifiers match the run. The single-threshold gap \(\eta\max_h(\text{hits})/(p+1)\) is a valid lower bound; the sharper nested bound in §3 is the one used for \(50693/58720\). The legacy six decisions are required of the existing job, not recomputed here.

## 5. Replay and the syntax audit

On Windows AMD64 CPython 3.13.13, both
\[
\texttt{python -I -B scripts/phase55\_w2\_ex\_log\_sol.py}
\]
and the same command with `-O` exited \(0\), wrote no stderr, and produced the same \(1179\) ASCII bytes with LF line endings. The stdout SHA-256 is `1676f8e3f74b6189678b831579285db3540f8480e8b9bcaeb38b7481b4dec46e`. The script is \(19260\) bytes with SHA-256 `59085d5de7244baf566badbc0a4b475ddaa1eb2a7dd04adcc012a1f175198ed6`. The input-note hashes for LogA, LogB, and PiB match the note. This local replay did not repeat the Hail process; the published stdout hash is the hash obtained here.

An independent walk of the script syntax tree found no `ast.Div`, no `ast.Assert`, no float or complex constant, and no use of the names `float` or `complex`. The only power node is the nonnegative literal `4**126` on the \(j=6\) denominator. There is no negative `ast.Pow` and no augmented power. The thirteen negative controls listed in the script are rejected by that walk, and the replay prints `AST negative controls 13`.

## 6. Labels

Sections 1 and 2, the run-length count aside from its cited measure bound, and the loss-of-phase discussion are **Paper proof**. Marcovecchio's measure is **External input**. The executed counts, the three control payloads, the cylinder containment, and \(D_{734}(\ln2;4)\le50693/58720\) are **Finite certificate**. The missing unbounded positive mass is **Open**. No benchmark status is changed. The note's own sentence that cross-model review is not independent human peer review is accurate, and it does not describe this review as human verification.
