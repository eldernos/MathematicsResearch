# A degree-64 minorant for one literal residue class of π

Phase 63 Wave I, Lane D. Scope BC-08, GF-540, BA-278 and BA-290.

**Paper proof.** A degree-64 trigonometric polynomial with integer coefficients in a centered Fourier basis detects the guarded BBP residue for ordinary hexadecimal digit 1. Degree 64 is minimal. A signed Machin enclosure on the same rows transfers the Fourier test with bounded total error and rejects every nonzero BA-290 translate in its residue class. Rounding at an even row can change its parity. A crossing at its predecessor contributes a signed correction of magnitude 16 and leaves the parity unchanged.

**Open.** The finite-frequency estimate and the positive common parity share on cofinal literal prefixes remain open. The six guarded even-row hits below are finite measurements.

## 1. The literal head and the digit index

**External input.** Use the BBP identity \(\pi=\sum_{j\ge0}16^{-j}c_j\) and Machin's identity \(\pi=16\arctan(1/5)-4\arctan(1/239)\). Use irrationality of π for termination of absolute interval refinement at rational boundaries. [Bailey, Borwein and Plouffe, p. 1](https://www.pi314.net/ref/BaileyBorweinPlouffe.pdf#page=1) · [Machin identity, equation 4.21](https://tile.loc.gov/storage-services/master/gdc/gdcebookspublic/20/20/71/76/42/2020717642/2020717642.pdf#page=82)

**Paper proof.** Write \(B=16,\ X_n=B^n\pi,\ H_n=\sum_{j=0}^n B^{n-j}c_j\) and \(\tau_n=X_n-H_n\). The coefficients combine as
\[
 c_j=\frac4{8j+1}-\frac2{8j+4}-\frac1{8j+5}-\frac1{8j+6}
 =\frac{120j^2+151j+47}{(2j+1)(4j+3)(8j+1)(8j+5)}.
\]
Let \(E_n\) be the lcm of the reduced denominators of \(c_j\) for \(j\le n\), so \(E_n\) is odd and \(A_n=E_nH_n\) is integral. For \(j\ge1\), the denominator displayed on the right is at most \(2457j^4\). Fifteen times that denominator minus \(64j^2(120j^2+151j+47)\) is \(5696j^3+7672j^2+2910j+225\). Consequently \(120/(2457j^2)<c_j<15/(64j^2)\). The first omitted BBP term and a geometric upper bound give
\[
 \frac{1}{512(n+1)^2}<\tau_n<\beta_n,\qquad
 \beta_n=\frac{1}{64(n+1)^2}.
\tag{1}
\]
One can also use the two-term lower bound \(c_{n+1}/B+c_{n+2}/B^2\) with additive error less than \(\beta_{n+2}/B^2\).

For \(L_n=A_n\bmod16E_n\), take the least nonnegative representative. Then \(H_n\bmod16=L_n/E_n\). The condition \(9E_n\le8L_n\le11E_n\) is equivalent to \(H_n\bmod16\in[9/8,11/8]\) and to \(\theta_n=\{H_n/16\}\in I=[9/128,11/128]\). Adding \(\tau_n\) leaves the residue in \((1,3/2)\). For \(n\ge1\), the ordinary hexadecimal digit at one-based fractional position \(n\) is \(u_n=\lfloor X_n\rfloor\bmod16\). At zero-based offset \(n-1\) it is the same digit. The first hexadecimal digit is obtained at \(n=1\), and the residue controls position \(n\). The ordered base-four digits at one-based positions \(2n-1,2n\) are \((\lfloor u_n/4\rfloor,u_n\bmod4)=(0,1)\). This follows from \(4^{2n}=16^n\) and \(\lfloor 4^{2n-1}\pi\rfloor=\lfloor\lfloor X_n\rfloor/4\rfloor\). The next hexadecimal digit uses \(\lfloor16X_n\rfloor\bmod16\). [Phase 61 digit convention](../phase61/w1-c-pi-machin-sol.md#4-weighted-escape-and-digit-clearance) · [Phase 62 (P1)–(P4)](../phase62/w1-d1-pi-euler-sol.md#π--disjoint-numerator-classes)

## 2. Minimal-degree minorant and the exact sum test

**Paper proof.** Let \(e(t)=\exp(2\pi i t)\), \(c=5/64\), \(x=2\pi(\theta-c)\), and \(p_j=j(65-j)\) for \(1\le j\le64\). Define
\[
 m(\theta)=(2500\cos x-2497)
   \left|\sum_{j=1}^{64}p_j e((j-1)(\theta-c))\right|^2 .
\tag{2}
\]
For circular distance at least \(1/128\) from \(c\), the cosine is at most \(\cos(\pi/64)\). Two Machin terms for 5 and one for 239 give \(157/50<\pi<4\) by alternating-series bounds. The decreasing Taylor upper bound \(1-t^2/2+t^4/24\) for \(0\le t\le1\), evaluated at \(157/3200\), is strictly less than \(2497/2500\) by rational multiplication. Thus \(m\le0\) off \(I\) and at its endpoints. At circular distance at most \(1/256\), \(|x|\le\pi/128<1/32\), so \(2500\cos x\ge2500(1-x^2/2)>2497\), and every \(\cos((j-1)x)>0\). Hence \(m>0\) on that smaller closed arc.

For \(0\le k\le65\) set \(R_k=\sum_{j=1}^{64-k}p_jp_{j+k}\), with the empty sums zero. Writing \(t=65-k\), the summand equals \(j^2(t-j)^2+65k\,j(t-j)\), so
\[
 30 R_k=t^5-t+325 k(t^3-t).
\]
Define \(b_k=1250(R_{|k-1|}+R_{k+1})-2497R_k\) for \(0\le k\le64\). Expansion of the square in (2) gives
\[
 m(\theta)=b_0+2\sum_{k=1}^{64}b_k\Re e(k(\theta-c)).
\]
The exact frequency set is \(\{-64,-63,\ldots,63,64\}\). In particular \(R_0=38\,676\,352,\ R_1=38\,630\,592\), and direct integer substitution gives
\[
 \mu=b_0=1\,629\,056,\qquad
 b_k>0\ (1\le k\le64),\qquad
 W=\sum_{k=1}^{64}b_k=3\,140\,151\,872,\qquad
 W_1=\sum_{k=1}^{64}k b_k=100\,811\,302\,592.
\]
Thus \(\int_0^1m=\mu\) and \(\max m=\mu+2W=6\,281\,932\,800\), attained at \(c\). Division by \(\max m\) gives a pointwise minorant of \(1_I\). For minimality, take the 64-point grid starting at \(9/128\) with spacing \(1/64\). It misses the interior of \(I\). A continuous polynomial nonpositive outside \(I\) is nonpositive at its endpoints as well. Its mean over the grid equals its integral in degree at most 63 because every nonconstant frequency in that range averages to zero by the geometric sum. A positive integral therefore requires degree at least 64.

**Conditional.** For \(N\ge2\) let \(M=\lfloor N/2\rfloor\) and let \(S_k^H(N)=M^{-1}\sum_{1\le j\le M}e(kH_{2j}/16)\). The exact one-sided Fourier error for (2) is
\[
 \mathcal E_H(N)=-2\sum_{k=1}^{64}b_k\Re\!\big(e(-kc)S_k^H(N)\big),
 \qquad
 \sum_{j=1}^M m(\theta_{2j})=M\big(\mu-\mathcal E_H(N)\big).
\tag{3}
\]
Consequently \(M(\mu-\mathcal E_H(N))\to+\infty\) along cofinal cuts suffices for unbounded guarded even rows. A fixed uniform deficit \(\mathcal E_H(N)\le\mu-\varepsilon\) on those cuts yields at least \(M\varepsilon/(\mu+2W)\) hits. A cofinal inequality \(\mathcal E_H(N)<\mu\) with a vanishing margin works if the unnormalized excess is unbounded. A bounded excess could be supplied by a fixed finite set of hits. Equivalently, for every fixed cutoff \(N_0\) it suffices to beat the exact contribution in (3) through \(N_0\) at some later cut. A stronger sufficient bound is \(2\sum_{k=1}^{64} b_k |S_k^H(N)|\le\mu-\varepsilon\). The common entrywise threshold from this triangle bound is \(\mu/(2W)=89/343111\), with a uniform strict margin. The directed sum in (3) permits signs and individual frequencies to compensate each other.

## 3. Absolute Machin coupling and its translation test

**Paper proof.** At each row \(n\), take \(K_a\) minimal of parity even for \(a=5\) and odd for \(a=239\) with \(a^{2K_a+1}\ge2^{14}B^n(n+1)^3\). Let \(T_n=t_n/V_n\) be the corresponding reduced, unadjusted Machin lower sum. The alternating remainders, after multiplying by 16 and \(-4\), are both positive. In particular
\[
 0<X_n-B^nT_n<\sigma_n,\qquad
 \sigma_n=\frac{1}{512(n+1)^3},\qquad
 0< G_n=B^nT_n-H_n<\beta_n .
\tag{4}
\]
The last assertion follows from (1). Put \(\eta_n=\{B^nT_n/16\}\). It uses the same row as \(\theta_n\), with circular distance at most \(G_n/16\). Since \((2j+1)^2>4j(j+1)\) for \(j\ge1\), we have \(\sum_{j\ge1}\beta_{2j}/16<1/4096\). Define \(\mathcal E_T\) as in (3) with \(T_{2j}\) phases \(\eta_{2j}\). Using \(|e(ku)-e(kv)|\le2\pi k\,|u-v|\) on unwrapped representatives gives
\[
 M|\mathcal E_T(N)-\mathcal E_H(N)|
 < \frac{\pi W_1}{1024}<\frac{W_1}{256}.
\tag{5}
\]
The same argument applies to the phases \(\{B^{n-1}\pi\}\), using \(\tau_n\). A rational finite-prefix allowance for the Machin version is \(W_1\sum_{j=1}^M G_{2j}\), by \(\pi<4\). A cofinal bound \(M(\mu-\mathcal E_T(N))\to+\infty\) therefore suffices, as does the fixed normalized margin of §2 for \(\mathcal E_T\). In a finite positivity test the signed excess must exceed the comparison allowance. The Machin gap is summable, so a bound on that gap by itself supplies no growing positive contribution in (3). [Phase 61 identical-start enclosure](../phase61/w1-c-pi-machin-sol.md#3-raw-rationals-and-the-unadjusted-origin)

**Paper proof.** To test translation invariance, write \(P=3^{v_3(E_n)}\) at an even seed \(n\). The combined denominator formula yields \(P\le 8n+5\). If \(3^{2r}\le8n+1\) with \(r\ge1\), the first slot at \(j=(3^{2r}-1)/8\) has 3-adic denominator valuation \(2r\). The other slots have valuation at most one, so reduction preserves \(3^{2r}\) in that coefficient's denominator. Taking the largest such \(r\) gives \(P>(8n+1)/9\). Fix the raw numerator modulo 16 and modulo \(E_n/P\). The compatible heads are \(H_n+\Delta\) with \(\Delta=16a/P\), \(a\in\mathbb Z\). Literal forward coefficients give translated heads \(H_{n+j}+B^j\Delta\) with the same tails and raw numerator data modulo 16 and the prime-to-3 parts of the respective \(E_{n+j}\).

If \(B^{2k}<P\), prescribe \(k\) even-row digits by the hexadecimal cylinder with the prescribed digits alternating with filler 4 starting at the integer digit. The cylinder length is \(B^{1-2k}>16/P\), so the translated phase at the seed can occupy its interior. Each selected phase belongs to its prescribed digit plus \([1/4,5/16]\) modulo 16. Subtracting the common positive tail places the translated head inside that digit's guard and gives its parity. Assigning all zeros versus all ones changes every selected parity and changes the sign test in (2) from nonpositive to positive at every selected row. Alternating zeros and ones makes both parities occur on the window. Thus recurrence, a parity balance estimate, and the bound for (3) cannot be deduced from the window data that are invariant under these translations. If the Machin companion is translated at the same time, the relative gap in (4) is unchanged. [BA-290 window proof](../phase62/w2-ex-quad-pie-sol.md#3-π--the-congruence-ambiguity-survives-a-window-of-recursion)

Keep \(T_{n+j}\) unadjusted and evaluated on the identical row. A nonzero translate changes \(G_{n+j}\) by \(-B^j\Delta\). The magnitude of that change is at least \(B^j16/P\ge16/(8n+5)>\beta_n\ge\beta_{n+j}\). Since the interval \((0,\beta_{n+j})\) has smaller width, (4) rejects every nonzero translate at the seed and at every forward row. This is a uniqueness test on each residue class. It imposes no lower count on any guarded digit by itself.

The strengthened BA-278 orbit separately obstructs arguments from two-sided finite-prime bounds, large proportional-window escape counts, sparse crossings and the preserved BBP denominator data. Its guarded 1 count and odd count are \(O((\log N)^3)\) (tending to infinity along sparse spikes while still \(o(N)\)), and both limiting discrepancies are maximal (\(D_N \to 1\)). Its BBP splice can preserve the raw mod-16 Machin–BBP congruence, but fails the unadjusted clearance through the term \(16^n(\pi-y_8)\). This global model and the local BA-290 translates test different hypotheses. [BA-278 and its unadjusted clearance](../phase61/w1-c-pi-machin-sol.md#5-the-same-ba-278-family-satisfies-all-two-sided-bounds) · [GF-540 and the barrier entries](../../docs/registry/GF.toml#L8265) · [BA-278](../../docs/atlas/barriers.toml#L4471) · [BA-290](../../docs/atlas/barriers.toml#L4663)

## 4. The fallback parity criterion and the crossing loss

**Paper proof.** Use \([z]=\lfloor z+1/2\rfloor\), \(r_n=[H_n],\ m_n=[X_n],\ \chi_n=m_n-r_n\in\{0,1\}\) and \(e_n=X_n-m_n\). Put \(d_n=r_n-16r_{n-1}\), \(g_n=m_n-16m_{n-1}\). Both lie in \([-8,8]\). For \(d_n\), use \(d_n=[16(H_{n-1}-r_{n-1})+c_n]\) with \(0<c_n<1/2\) for \(n\ge1\). The same argument with no \(c_n\) applies to \(g_n\). Set \(z_j=e_j-h/15,\ w_j=\operatorname{sgn}z_j\) for \(-7\le h\le7\). Refine the same-row Machin interval in (4) until it certifies absolute floors, nearest integers and the comparison to \(m_j+h/15\) at \(j=n-1,n\). Irrationality ensures refinement terminates at each fixed \(j,h\). The identities \(16z_{n-1}=g_n-h+z_n\) and \(|z_n|\le29/30\) yield the exact corrected score
\[
 w_{n-1}(d_n-h)+w_{n-1}\chi_n-16w_{n-1}\chi_{n-1}
   = |g_n-h|.
\tag{6}
\]
With \(\kappa_j=1_{e_j<0}\), the ordinary digit is \(u_n=d_n+\chi_n-16\chi_{n-1}-\kappa_n+16\kappa_{n-1}\).

A crossing at row \(j\) has \(X_j\) fractional part \(1/2+v\), with \(0<v<\beta_j\). For \(l\ge1\) with \(16^l\beta_j\le1/2\), the fractional part at \(j+l\) is \(16^l v<1/2\), excluding a crossing. The crossing count through \(N\) is \(O(N/\log N)\): discard the first \(\lceil\sqrt N\rceil\) rows and apply the separation to the rest with a gap of order \(\log N\). At the immediate successor, both heads round to the intervening integer \(16\lfloor X_j\rfloor+8\), since \(16v<1/4\) and the BBP tail is less than \(1/64\). Therefore \((d_{j+1},g_{j+1})=(8,-8)\). At a guarded digit-1 row, \(\chi_n=0\), \(r_n\bmod16=1\), and \(d_n=1\) by its range. Hence there is also no crossing at \(n-1\), and \(g_n=1\). [Phase 61 crossing analysis](../phase61/w1-c-pi-machin-sol.md#4-weighted-escape-and-digit-clearance)

Let \(a_n=A_n\bmod2E_n\). Then \(d_n\equiv r_n\pmod2\), and \(r_n\) is odd exactly when \(E_n\le2a_n<3E_n\). Indeed, after removing an even integral part of \(H_n\), its representative \(a_n/E_n\) rounds to 1 exactly in \([1/2,3/2)\). Let \(O(N)\) count this class for even \(2\le n\le N\) and put \(V(N)=M-O(N)\). For each \(h\), sum (6) over the even rows of parity opposite to \(h\). Write \(X_+(N)=\sum_{2\mid n,\,2\le n\le N}\chi_n\), \(X_-(N)=\sum_{2\mid n,\,2\le n\le N}\chi_{n-1}\). These charge disjoint endpoints and \(X_++X_-=O(N/\log N)\). For any selected subset the total additive correction in (6) has absolute value at most \(X_++16X_-\). In the count lower bound there is a sharper loss. Because \(g_n\equiv d_n+\chi_n\pmod2\), a previous crossing never loses a parity mismatch and in fact has \(g_n=-8\), escaping all fifteen modes. Thus the lower bound for the sum of (6) is at least \(O(N)-X_+\) for even \(h\) and \(V(N)-X_+\) for odd \(h\). For the BBP increment counts themselves, \(A_0(0,N)\ge O(N)\) and \(\min_{|h|\le7} A_h(0,N)\ge\min(O(N),V(N))\), with \(A_h(0,N)=\#\{1\le n\le N:d_n\ne h\}\).

**Conditional.** The proposed \(8\min(O(N),V(N))\ge N\) on cofinal cuts gives a common share of at least \(1/8\) relative to all rows on those cuts. Any strictly positive common share suffices for \(D^-(\pi;16)<1\) and \(D^-(\pi;2)<1\) by the radix equivalences. A positive odd share alone suffices for the binary target. Balanced parity supplies no prescribed hexadecimal digit. Equivalently, the same open common-share question is whether an absolute Machin rounding bound
\[
 \left|\sum_{\substack{2\le n\le N\\2\mid n}}(-1)^{m_n}\right|
 \le (1-\delta)M
\tag{7}
\]
holds for some \(\delta>0\) on cofinal cuts. Indeed the corresponding \(r_n\) sum is \(V(N)-O(N)\). The exact change on replacing it by the \(m_n\) sum is \(-2\sum_{n\ {\rm even}}(-1)^{r_n}\chi_n\), of magnitude at most \(2 X_+(N)\). [Phase 60 radix equivalences](../phase60/w1-e-direct-pie-astra.md#2-which-radix-does-the-statistic-detect)

## 5. Wave II exchange with Track B

**Paper proof.** Use \(F_n=\operatorname{lcm}(E_n,V_n)\), \(J_n=F_n(B^nT_n-H_n)\) and \(C_n=(F_n B^nT_n)\bmod16F_n\). The exact guarded test in absolute Machin coordinates is
\[
 9F_n\le8(C_n-J_n)\le11F_n,\qquad 0<J_n<F_n\beta_n.
\tag{8}
\]
Here \(C_n-J_n\) differs from the nonnegative head residue on this denominator only if it is negative, in which case wrapping puts it near \(16F_n\) and outside the guard. An inequality involving only the Machin residue that suffices is
\[
 \frac98+\beta_n\le\frac{C_n}{F_n}\le\frac{11}{8}.
\tag{9}
\]
In particular a result proving (9) on unbounded even rows would close the prescribed-digit route. For the parity alternative, test the absolute rounded residue in (7).

The general lattice statement for exchange is as follows. Suppose \(A_n\equiv\alpha\pmod{16Q}\) with \(Q=E_n/P\). The signed clearance determines the complete numerator by
\[
 A_n=\alpha+16Q\left\lfloor\frac{E_nB^nT_n-\alpha}{16Q}\right\rfloor ,
\tag{10}
\]
because \(0<E_nG_n<16Q\). For testing a proposed rounded quotient \(r_n\), the absolute half-integer comparison on denominator \(V_n\) uses \(Y_n=2B^n t_n-(2r_n+1)V_n\). It certifies \(\chi_n=1\) when \(Y_n\ge0\), and \(\chi_n=0\) when \(Y_n+2V_n\sigma_n\le0\). Refine the same-row truncation in the remaining case. A statement about fractional relative gaps invariant under joint translation cannot replace (8)–(10). The translated cylinder with all zeros and the one with all ones have identical joint gaps and opposite parity and guarded-digit tests. The missing input for exchange is an estimate of the absolute residue in (9), or the analogous rounded residue count in (7), as the row varies.

## 6. Exact verification

**Finite certificate.** The [standalone verifier](../../scripts/phase63_w1_d_pi_residue_sol.py) uses standard-library integers and rational arithmetic throughout. It checks the Taylor sign bounds, exact Fourier weights and the degree-63 grid obstruction. On rows \(0,\ldots,512\) it compares two BBP coefficient formulas and independently constructs a BBP tail interval and a signed absolute Machin interval. It checks the mixed-numerator gate, ordinary digit decoding and both endpoint terms for each of the fifteen orientations on the 256 even pairs. There are 124 odd and 132 even rounded quotients, and no literal crossings in this range. The two synthetic crossings at rows 20 and 21 exercise both endpoint terms. The checks actively reject omission of the nonzero term for all fifteen modes on each of the two edges of each fixture.

The six guarded even-row pairs of one-based positions \((n,2n)\) are \((146,292),(202,404),(250,500),(412,824),(490,980),(498,996)\) (odd guarded digit-1 rows `17, 77, 299, 335, 403, 461` also occur through 512). Their next hexadecimal digits are \(3,2,5,4,4,5\), respectively. At literal seed 128, all sixteen translates preserve the raw data through row 132 and are rejected by unadjusted clearance on all five rows, for 80 rejections. A synthetic seed at 66,430 uses the next literal BBP coefficients and checks all 256 two-even-row patterns. The rational tail bracket in that fixture anchors a synthetic phase. The AST self-audit has 13 negative fixtures and uses explicit failure paths under optimization.

Both commands ran on Windows AMD64 with Python 3.13.13 at repository head `03e83e6d96c58511c3ecadd76b2fac546b3adad3` with the lane files in the working tree. Each exited 0, stderr was empty, and stdout was byte-identical. The source and this note use pure LF.

~~~sh
python -I -B scripts/phase63_w1_d_pi_residue_sol.py
python -I -B -O scripts/phase63_w1_d_pi_residue_sol.py
~~~

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Verifier source | 18,600 | `82ea13bcd295cd4c0e1d3b614d53b3c0f630040f5ca0e944eea53179dadb7509` |
| Stdout, each run | 678 | `b74e35220023a1ab6578af627b4f8f17c7f5aa21087358537868963cc0b3a9bf` |
| Stderr, each run | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Cross-model review is not independent human peer review.
