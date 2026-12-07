# R2-Ex-Q-Grok · Adversarial review of W2-Ex-Q-Astra

**Verdict: Accept.**

Reviewed [notes/phase55/w2-ex-q-conv-exchange-astra.md](C:/Users/chaos/MathematicsResearch/notes/phase55/w2-ex-q-conv-exchange-astra.md), [scripts/phase55_w2_ex_q_astra.py](C:/Users/chaos/MathematicsResearch/scripts/phase55_w2_ex_q_astra.py), and [notes/phase55/manifests/w2-q-lean-target.json](C:/Users/chaos/MathematicsResearch/notes/phase55/manifests/w2-q-lean-target.json) on `research/phase-55-classical-recurrence-and-discrepancy`. No Critical, Major, Minor, or Nit findings. This cross-provider AI review is not independent human peer review.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

None.

## 1. The 411-leaf quadratic bound

Write \(B=1+d\) for the squared mass being excluded, and write \(\beta_2\) for the infimum of that squared mass over finite positive measures on \([0,1]\) whose autoconvolution dominates Lebesgue measure \(\sigma\). At \(d=17107/100000\),
\[
B=\frac{117107}{100000}.
\]
The repaired cover has 411 rows. The packet contributes 410 rows. Row 345 of that packet is the survivor whose first angular arc is \((14,2)\), in cells of width \(\pi/32\). That arc occupies the four cells \(12,13,14,15\). The two children \((13,1)\) and \((15,1)\) occupy \(\{12,13\}\) and \(\{14,15\}\), and they keep the other six arcs. Replacing the survivor by the children therefore preserves a product partition of the \(64^7\) elementary cells.

Both the inherited bitmask counter and the independent rectangular volume test return depth 7 and volume \(2^{42}\). Interiors are pairwise disjoint, and closed arcs are used only to assign boundary rays and a zero Fourier coefficient. At mesh \(3072\) and \(H=32\), every row bound is a negative rational. The ceiling in millionths is \(-12\) at row 43, and the children contribute \(-4579\) and \(-497\). Phase 54's attainment argument then lifts a negative closed-mass test to the strict inequality \(\beta_2>117107/100000\).

The same replay reproduces the documented positive diagnostics, which are controls rather than exclusions. The stage-2 packet stores upper ceiling \(+608\) millionths for row 346 at mesh \(1536\) and \(H=24\), and the checker requires the exact stored rational to equal the recomputed row bound. On mesh \(3072\) that row gives \(+487\), \(+493\), and \(+481\) at \(H=24\), \(32\), and \(3072\). At \(H=32\) the residual peaks in shell 6 at \(t=624/3072\), the nested difference envelope peaks at \(u=672/3072\), and the millionth ceilings of \((J,\bar A,db)\) are \((-558452,320750,238195)\). The dominant Jensen mode is the stored index 6, which is frequency \(6/4\) in the quarter-frequency convention, contributing \(98455\) millionths. The tangent-only ceiling is \(+20778\).

At \(d=7/40\) the three leading failures are rows 305, 298, and 105. Their \((H=24,H=32)\) ceilings are \((9164,9162)\), \((8611,8618)\), and \((7761,7759)\), with shells and mesh indices \((5,520,268)\), \((5,498,0)\), and \((7,680,768)\). The component ceilings, tangent ceilings, \(H=3072\) ceilings, and the three \(6/4\) contributions \(129103\), \(52843\), and \(479417\) match the note. The stage file contains 168 exact failures at \(7/40\) and the checker requires 253 at \(9/50\). The reweighted trials of those three boxes remain positive at \(+108\), \(+482\), and \(+413\). Those are finite failed tests. They supply no upper bound on \(\beta_2\). The Abel density \(t^{-1/2}/\sqrt{\pi}\) on \((0,1]\) has mass \(2/\sqrt{\pi}\), so its square still gives the separate upper bound \(\beta_2\le 4/\pi\).

## 2. Higher-order transfer and the uniform exponent step

For \(h=3\), \(k=1\) and \(q=2/3\). The 64 cubic rows are an angular partition, and at \(d=39/250\) every shell bound on mesh \(1024\) and \(H=32\) is negative. The worst ceiling is \(-5\) millionths at row 38. Thus squared mass \(289/250\) is excluded. Attainment gives
\[
\beta_3>\frac{289}{250}.
\]

If \(h=r\ell\) and \(\eta\) is the restriction of \(\mu^{*r}\) to \([0,1]\), a sum of \(\ell\) nonnegative terms lands in \([0,1]\) only when every summand does. Restriction therefore preserves the convolution on \([0,1]\). Hence \(\beta_h\ge\beta_\ell\). In particular \(\beta_4\ge\beta_2\), and every even degree inherits the quadratic bound:
\[
\beta_4>\frac{117107}{100000}.
\]
Every multiple of 3 inherits \(\beta_3>289/250\). Both constants are strictly stronger than \(227/200\).

For the remaining degrees the checker uses \(d=27/200\), so the comparison constant is \(B=227/200\). The direct rows at \(H=16\) and mesh \(512\) give worst ceilings
\[
-59429,\ -69307,\ -21572,\ -21991,\ -10550,\ -6519,\ -467
\]
at \(h=5,7,11,13,17,19,23\). The last three reuse the degree-13 angular weights, with the exponent \(q=2/h\) and the residual sampled on the full interval \([0,h]\). Degree 25 is \(5\cdot 5\), so \(\beta_{25}\ge\beta_5\).

The uniform step covers \(h=29\) and every \(h\ge 30\). At \(h=29\) one takes \(k=1\), hence \(q=2/29\). For \(h\ge 30\) one takes \(k=\lfloor h/30\rfloor\). Then \(30k\le h\le 30k+29\). For \(k\ge 1\) the right end satisfies \(30k+29\le 60k\), and
\[
\frac1{30}\le\frac{2k}{30k+29}\le\frac{2k}{h}\le\frac1{15}\le\frac2{29}.
\]
The lower comparison is strict for every finite \(k\), since \(30k\ge 30>29\). Thus every such \(q\) lies in the closed interval \([1/30,2/29]\), and \(h=29\) sits at the right endpoint.

On a cell \([q,q_{\mathrm{hi}}]\) inside \((0,1]\), with base \(d\in(0,1)\) and \(B=1+d>1\), the enclosure runs in the monotone directions:

- \(d^{q}\) decreases in the exponent, so the cap uses an upper bound of \(d^{q}\) at the left endpoint.
- For \(r\in(0,1]\), \(r^{q_{\mathrm{hi}}}\le r^{q'}\). The chord of a concave power lies below its graph, and the chord through lower bounds of the endpoint values stays below that chord. Both chord ends therefore use the right endpoint. The checker admits this split only when the chord interval lies in \([0,1]\).
- \(B^{q-1}\) increases in the exponent. The shell factor \(\lambda\) is replaced by its lower endpoint when the shell sum is negative and by its upper endpoint when the sum is positive.

The uniform dictionary is one six-term row of integer frequencies, kinds 0 and 2 only, so the fixed-exponent Jensen branch is not used. Period two makes \(\sup(-w)\) on the last shell a global bound, which is the residual estimate needed for block length \(k>1\). The 292 cells \([j/8192,(j+1)/8192]\) for \(273\le j<565\) run from \(273/8192<1/30\) to \(565/8192>2/29\). The last cell contains \(2/29\), because \(564/8192<2/29<565/8192\). Every cell bound is negative. The worst ceiling is \(-11\) millionths at \(j=564\).

Every individual \(h\ge 5\) is therefore strictly above \(227/200\), while the infimum of those values is claimed only non-strictly:
\[
\inf_{h\ge 5}\beta_h\ge\frac{227}{200}.
\]
The midpoint transfer \(\limsup n_h(k)/k^h\le 1/(h!\beta_h)\) then gives the strict majorants \(50000/117107\), \(125/867\), and \(12500/351321\) for \(h=2,3,4\). For \(h\ge 5\) the common multiplier \(200/227\) is a valid upper factor of \(1/h!\). The quadratic interval transfer likewise yields
\[
\liminf_{N\to\infty}\frac{C_e(N;x)}{\sqrt N}>\sqrt{\frac{117107}{50000}}
\]
for either binary digit of \(\sqrt 2\) or \(\varphi\). The Ridout input to that transfer is correctly labeled **External input**.

## 3. Empty reflected fibers

Let \(y\) be the fractional part of \(\sqrt 2\) or \(\varphi\), or the complement \(1-y\), with coefficient pairs \((B,C)=(2,-1)\), \((1,-1)\), \((-4,2)\), and \((-3,1)\). The Wave I identity at a cut of length \(m\) is \(T_{2m}-2W_m=z_m^2+D_m z_{2m}\), where \(D_m=B+2\lfloor 2^my\rfloor/2^m\) and \(W_m\) is the reflected-fiber mass. Specializing to an integer carry \(T_{2m}=2\) gives
\[
2(1-W_m)=z_m^2+D_m z_{2m}.
\]
The root equation rewrites the same carry as the tail \(\sum_{h\ge 1}2^{-h}(r_{2m+h}+Ba_{2m+h})\). The integer recurrence \(T_n=2T_{n-1}-r_n-Ba_n\), started at \(T_0=-C\), matches that definition.

Since \(0\le 2\lfloor 2^my\rfloor/2^m<2\), the original orientations satisfy \(D_m\ge 2\) and \(D_m\ge 1\) respectively. The complementary orientations satisfy \(D_m<-2\) and \(D_m<-1\). If the first later one-bit after position \(n\) is \(g_n\) steps away, then \(2^{-g_n}\le\{2^ny\}<2^{1-g_n}\).

In an original orientation, the right side is at least \(\max(2^{-2g_m},2^{-g_{2m}})\). If the first \(L=\min(2g_m+2,g_{2m}+2)\) fibers were all occupied and \(L\le m\), then \(W_m\ge 1-2^{-L}\) and the left side would be at most \(2^{1-L}\). That quantity is at most half the corresponding gap lower bound, a contradiction. Some fiber \(h\in\{1,\ldots,L\}\) is therefore empty. The identity also forces \(W_m<1\), so the shortfall has a fixed sign.

In a complementary orientation the hypothesis \(g_{2m}\le 2g_m-3\) gives \(z_m^2<2^{2-2g_m}\le 2^{-g_{2m}-1}\). Combined with \(D_m<-1\),
\[
W_m-1>2^{-g_{2m}-2}.
\]
Let \(s=\max(1,S(m))\) and \(L=g_{2m}+2+\lceil\log_2 s\rceil\), truncated at \(m\). The identity \(\lceil\log_2 s\rceil=\) bit length of \(s-1\), for \(s\ge 1\), is the window used by the checker. If every fiber through \(L\) had at most one old endpoint, the head would contribute at most \(1-2^{-L}\) and the tail at most \(S(m)2^{-L}\). The resulting surplus over 1 is at most \((s-1)2^{-L}<2^{-g_{2m}-2}\), again a contradiction. Some fiber in the window therefore has two or more old endpoints. This implication keeps the stated gap hypothesis. It is not asserted at density one.

For the count, \(T_{2m}-2=\sum_{h\ge 1}2^{-h}(r_{2m+h}-2+Ba_{2m+h})\). A column \(j\le 2N\) receives total weight strictly less than \(2/3\), and a column \(j=2N+s\) receives weight strictly less than \(4\cdot 2^{-s}/3\). Each such tail column has at most \(S(2N)+s\) ordered representations. Since \(T_{2m}\) is an integer,
\[
\#\{m\le N:T_{2m}\ne 2\}\le\sum_{m\le N}|T_{2m}-2|
\le\tfrac23\Lambda(2N)+O_B(S(2N)+1).
\]
Under \(\Lambda(N)=o(N)\), the Phase 54 profile \(S(N)\sim\sqrt{8N/\pi}\) forces \(g_n=o(n)\): for each fixed \(\eta>0\) the increment of \(S\) across \((n,(1+\eta)n]\) tends to infinity. Thus \(L\le m\) for every large clean cut, and the original-orientation hole holds for a set of cuts of density one. Summing the signed identity also gives \(\sum_{m\le N}|W_m-1|=O_B(\Lambda(2N)+S(2N)+1)\). On all but \(o(N)\) cuts the half-integer nearest \(W_m\) is therefore 1. On clean original-orientation cuts whose two following gaps are large, the positive right side tends to zero, so \(W_m\) approaches 1 from below. The section is correctly marked **Conditional · Paper proof**. The missing column-exponent improvement, and the absence of any strict increase in the saturated macroscopic constant, are correctly marked **Open**.

The finite scan through \(m=90\) is only an exercise of the window. It reports clean, hole, and repeat counts \((3,2,0)\) for \(B=2\), \((0,0,0)\) for \(B=1\), \((0,0,0)\) for \(B=-4\), and \((5,0,4)\) for \(B=-3\): two original-orientation holes for \(\sqrt 2\), and four complementary repeated fibers for \(\varphi\).

## 4. Balanced-ternary norm bands

For \(x=\sqrt 2\) or \(\varphi\), with \(A_i=\lfloor 3^ix+1/2\rfloor\) and \(\tau_i=3^ix-A_i\in[-1/2,1/2)\), the completed square of \(Q_i=A_i^2+B3^iA_i+C3^{2i}\) is
\[
Q_i=-\tau_i(3^i\sqrt\Delta-\tau_i),
\]
where \(\Delta=B^2-4C\) equals 8 or 5. If \(j\) is the next nonzero balanced place and \(U=3^{j-i}|\tau_i|\), the balanced recurrence gives \(U=|t_j+\tau_j|\in(1/2,3/2]\) in general and \(U\in(1/2,3/2)\) for these two roots, because \(\tau=-1/2\) would force a square incongruence modulo 4 or modulo 5. The displayed ratio then satisfies \(|R_i-U|=U|\tau_i|/(3^i\sqrt\Delta)<1/(2\cdot 3^i)\). The numerical room is strict even at the formal endpoint \(|\tau|=1/2\), \(U=3/2\), since \(9<4\Delta\).

Thus \(R_i\ge 1+e_i\) forces \(U>1\), hence \(t_j=t_k\). The Wave I formula \(d_i=t_i+3\rho_{i-1}-\rho_i\) returns the ordinary digit 1 at the first place of an equal-sign pair, and returns 0 or 2 for the opposite pairs \((+,-)\) and \((-,+)\). Likewise \(R_i\le 2/3-e_i\) forces \(U<2/3\), so \(t_j=-t_k\), \(|\tau_j|>1/3\), and the next nonzero place is exactly \(j+1\). The sign of that tail is the sign of \(t_k\), so \(t_k=t_l\), and the ordinary digit at \(k\) is 1. A charged ordinary place is the second member of at most one successive quadruple and the third member of at most one, so each ordinary one absorbs at most two flags. The flagged windows therefore witness at least half as many distinct ordinary ones.

The first 512 fractional places produce 338 completed windows for \(\sqrt 2\), with 160 high flags, 61 low flags, and 160 distinct charged ones, and 353 windows for \(\varphi\), with 189 high flags, 55 low flags, and 189 distinct charged ones. The ordinary digits are recomputed from quadratic floors, independently of the norm band. The note assigns these counts to a **Finite certificate** and states that they carry no asymptotic frequency. The alternating-tail obstruction, and the unproved claim that the genuine orbit leaves the band infinitely often, are marked **Open**. No infinite recurrence of ordinary ternary ones is asserted.

## 5. Compact tables and the kernel boundary

The inherited 18-row family at mesh \(1/512\) reproduces the ceilings \(-599\) and \(-596\) millionths under exact and approximate domination at \(B=229/200\). The exported baseline has 18 rows, 281 positive integer weights, at most 23 terms in a row, and maximum weight 8191. Its meshes are two, six, five, two, and three rows at \(G=32,64,128,256,512\), totaling 9444 wave evaluations. The selector multiplicity is \((1,1)\) on \(64^3=262144\) cells, so this table partitions the angular cells. Its worst raw upper bound is the negative rational \(-373416447/16384000000\).

The \(B=23/20\) table has 24 rows, 428 positive integer weights, at most 26 terms in a row, and maximum weight 65535. Its meshes are one, one, three, six, and thirteen rows at those same five resolutions, totaling 26064 evaluations. Every frequency is an integer \(F\le 272\). The selector accepts every one of the \(64^4=16777216\) cells, with between one and four available rows. Overlap is permitted: any row whose closed arcs contain the phases supplies the test, and a zero coefficient may be assigned arbitrarily. Every exported row slack is a negative rational. The worst raw upper bound is \(-198276553/3276800000\). Raw sample fields occupy 43 and 44 bits on the two tables, and the three rounded scalar bounds occupy at most 28 and 29 bits. The final comparison uses only the sign, because the rows are normalized separately.

The atomic implication assumes the stated A16 budget, \(\epsilon=10^{-6}\), and \(d'=B-1+\epsilon\). The tangent inequality
\[
|z+r|\le\frac{s^2+(d')^2+u^2}{2u}+\frac s u\Re(e^{-i\theta}r)
\]
follows from \(|z+r|^2\le s^2+(d')^2+2s\Re(e^{-i\theta}r)\) and \((|z+r|-u)^2\ge 0\). Coefficient intervals are rounded outward, interpolation and cosine-table errors are charged to the residual supremum, and the clamped domination test contributes one further \(\epsilon\). A negative value of \(J+A+d'b+\epsilon\) is a contradiction. The compact mesh loops use integer cosine samples and rational arithmetic. Square roots remain outside those loops, in the separate digit check.

**Kernel-verified** is claimed for the generated finite integer declarations and for the existing A16 theorem. The note places the real-valued cosine-table enclosure, the new Fourier carrier, the angular selection proof, and the assembled stronger atomic theorem in a future Lean port, and it marks the \(23/20\) implication as **Paper proof** under the atomic hypothesis together with a **Finite certificate**. This review rechecked the Python field equalities and the negative rational slacks. It did not repeat the Hail `leanchecker` timings. Those timings are receipts for the integer declarations, and the note does not promote them to a kernel proof of the real-valued theorem.

## 6. Replay and the syntax audit

On Windows AMD64 CPython 3.13.13, both
\[
\texttt{python -I -B scripts/phase55\_w2\_ex\_q\_astra.py}
\]
and the same command with `-O` exited 0, wrote no stderr, and produced the same 1386 ASCII bytes with 27 LF line endings and no CR. The stdout SHA-256 is `c0d188166f3670778ab7404874fe8a0999c292b01d8024853bb359c6c3740fe4`. The verifier SHA-256 is `004c624b85cd8cdcea3537c02fd8a24bca6a987a93ae1c1af7b9c828589ecb7f`, and the Lean-target SHA-256 is `122f14195233ceb9ce214cdea1ab109592274dc0be8066b9b8703af07d219b71`. All three match the note. The empty-stderr digest is the SHA-256 of the empty string. This local replay did not repeat the Hail timing; the published stdout hash is the hash obtained here.

An independent walk of the verifier syntax tree found no `ast.Div`, no `ast.Assert`, no float or complex constant, and no negative `ast.Pow`. The eight power nodes are the nonnegative literals \(10^6\) (twice), \(10^9\) (three times), and three squares in the norm-band comparison. The nine rejected source mutations include a negative power, an augmented negative power, `pow`, a float, a complex literal, true division, and an assertion. The successful run shows that each of those mutations is rejected.

## 7. Labels

The angular exclusions and the divisor and uniform transfers are **Paper proof** supported by a **Finite certificate**. Ridout's measure, as used in the inherited interval theorem, is **External input**. The reflected-fiber argument is **Conditional · Paper proof** on saturation, and its exponent gap is **Open**. The norm-band implication is **Paper proof**; its 512-place counts are a **Finite certificate**; infinitely many ordinary ternary ones remain **Open**. The compact inequalities are a **Finite certificate**, with the real atomic assembly left explicitly outside **Kernel-verified**. No benchmark status is changed. The note's own sentence that cross-model review is not independent human peer review is accurate, and it does not describe this review as human verification.
