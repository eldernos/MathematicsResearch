# Rounded Taylor and BBP heads at the original logarithm and π

**Paper proof (with Marcovecchio's irrationality bound `3.57455391` as `External input`, plus the zero-external-input `CC-05` analogue and `Finite certificate` at $q=243$ separated below).** The restored Taylor head of \(\ln 2\) has at least \(\log N/\log(3.57455391)-O(1)\) nonzero rounded residues through \(N\) base-4 shifts (`External input`: Marcovecchio; `CC-05` gives the zero-external-input analogue with ratio 34). The same lower count holds for adjacent pairs whose signed displacement has magnitude at least \(1/5\). Unqualified logarithms are natural. At the larger threshold \(4/17\) the coefficient is halved. The repository's restricted-denominator estimate improves the three leading coefficients by replacing \(3.57455391\) by \(3.377684\) in the **liminf**. The counts pool all packets. On each individual packet there is a different, linear lower bound involving the unmodified Track B head and the actual quarter-separated lags. (**Finite certificate:** At \(q=243\) the protected control has 20 active tripled remainder heads, zero active restored heads, and zero separated lags on the 29 internal pairs. The literal values are 23, 24 and 16, respectively, at the quarter threshold.)

**Paper proof.** For π, one fixed arctangent interval for the terminal BBP head controls every earlier rounding. At ordinary hexadecimal prefix precision, at most \(O(\log^2(2N))\) of the first \(N\) rows can have ambiguous rounded residues. With adjacent cells on the finer denominator grid, at most one row can change, identified by an exact congruence. The logarithmic lower bound and the double-logarithmic control are already asymptotically distinct. The extra precision locates the literal rows but supplies no stronger asymptotic order.

Phase 59, Wave II. Mathematical baseline <code>530d2a864db055eeb0e6638b9ebf73c4c45c5ab2</code>, working checkout <code>2a5b64e0506d4ee2f386bba8f797b2d068c5f722</code>. Track E's one-third share for Euler's continued-fraction columns uses the growth of Euler's specific denominators and exceptional-jump conditions. The exchanges below use its rounded-head estimates and the two logarithm handoffs. [Track E handoff](w1-e-direct-pie-astra.md#wave-ii-handoff) · [B1's unrestricted transfer and fixed atanh head](w1-b1-log-short-hits-sol.md) · [B2's placed blocks and terminal-floor test](w1-b2-log-placed-hit-astra.md)

## 1. Which Taylor head is being counted?

Put \(X=\ln 2\), \(S=\sum_{a\ge1}2^{-3^a}/3^a\), \(R=X-S\). For \(q=3^a\ge9\), the packet \(B_q\) contains the even shifts \(i=2n\) with \(q<i<3q\). Its initial window \(W_q\) ends at \(w=2\lfloor5q/8\rfloor\). Write \(s_q=\sum_{3\le3^j\le q}2^{-3^j}/3^j\), \(G_i=2^i s_q\), and

\[
 Y_i^0=\sum_{\substack{k\le i,\ k\ge1\\k\notin\{3,9,27,\ldots\}}}\frac{2^{i-k}}k,
 \qquad H_i=Y_i^0+G_i,\qquad t_i=2^i X-H_i\in(0,1/(i+1)).
\]

The 5 and 7 rays are present in \(Y_i^0\). Each packet uses its own exact core partial sum. The full Taylor head \(H_i=\sum_{k=1}^i2^{i-k}/k\) continues across packet boundaries. Define \([x]=\lfloor x+1/2\rfloor\), \(\langle x\rangle=x-[x]\), and \(\|x\|=|\langle x\rangle|\). A rounded integer is active if its residue modulo the radix is nonzero. For \(b=1,3\) put

\[
 P_n^{(b)}=[bY_{2n}^0],\qquad
 U_n^{(b)}=[bH_{2n}]
   =P_n^{(b)}+\left\lfloor bG_{2n}+\langle bY_{2n}^0\rangle+\tfrac12\right\rfloor .
 \tag{1}
\]

All sums here refer to the designated numerators. The signed circular displacement from base-4 start \(n\) to \(n+1\) is \(\delta_n=\langle3\cdot4^nX\rangle\). On an internal pair its unwrapped value before centering is \(Y_{i+2}^0-Y_i^0+3G_i+t_{i+2}-t_i\). Thus (1) and the signed lag have the same total origin. A direct exponent argument on \(P_n^{(b)}\) alone would approximate \(R\). Restoring a fixed \(s_q\) in that argument also incurs the core tail, whose first term is \(2^{-3q}/(3q)\). The packet starts beyond \(q\), while the general exponent used below exceeds 3.

## 2. Prefix counts for the restored heads and genuine signed lags

**Paper proof.** Suppose, for each fixed positive integer \(d\) needed below and all sufficiently large \(n\), that

\[
 \left|X-\frac{u}{d4^n}\right|\ge c_d\,4^{-\nu n}
 \qquad(u\in\mathbb Z),\qquad \nu>1,\ c_d>0.                  \tag{2}
\]

For \(b=1,3\) the difference \(U_{n+1}^{(b)}-4U_n^{(b)}\) has absolute value at most 2 for large \(n\). Indeed the added Taylor terms times \(b\) are \(b(2/(2n+1)+1/(2n+2))<1/2\), and the two rounding errors contribute at most \(5/2\). Hence an inactive next row has zero difference. For consecutive active rows \(n<m\) this yields

\[
 \left| X-\frac{U_n^{(b)}}{b4^n}\right|
 \le 4^{1-m}\left(\frac{1}{2b}+t_{2m-2}\right).
\]

Activity cannot cease, since then \(X\) would be rational. Combining the inequalities gives \(m\le\nu n+O(1)\). An increasing sequence with this gap bound has at least \(\log N/\log\nu-O(1)\) terms through \(N\), by iterating after adding a constant to each index. This proves the count for each of the two restored heads separately.

For the signed lags put \(a_n=|\delta_n|\). If both \(a_n,a_{n+1}<1/5\), the integer \(4\delta_n-\delta_{n+1}\) has absolute value \(<1\). Hence \(a_{n+1}=4a_n\). On a consecutive interval \([s,t]\) below threshold, \(a_s\le4^{s-t}/5\). Taking \(d=3\) in (2) gives \(t\le\nu s+O(1)\). Applying this between successive hits, including a hypothetical final infinite gap, proves the same logarithmic count for \(a_n\ge1/5\).

There is a second threshold. On an interval with \(a_n<4/17\), every internal edge has either \(a_{n+1}=4a_n\) or \(a_{n+1}=1-4a_n\). An edge of the second kind followed by one of the first would give

\[
 1=4a_n+a_{n+2}/4 < (4+1/4)\,4/17=1 .
\]

The interval therefore has an initial run of the first kind and a final run of the second. On the latter, \(a_{j+1}-1/5=-4(a_j-1/5)\). A run from \(u\) to \(t\) gives \(|a_u-1/5|\le 4^{u-t}\), an approximation to \(X\) with denominator \(15\cdot4^u\). Equation (2) bounds the end of each successive run by \(\nu\) times its start plus a constant. Thus \(t\le\nu^2s+O(1)\), even when a run is empty. The count for \(a_n\ge4/17\) is at least \(\log N/(2\log\nu)-O(1)\). These are counts of the union of the two signs. At \(1/4\) the forbidden pair of edge types is possible, for example with \(a_n=31/128\).

**External input.** Marcovecchio's Theorem 1.1 gives the strict inequality \(\mu(\log 2)<3.57455391\). His definition and the strict margin give (2) at \(\nu=3.57455391\), hence also at \(3.5746\). The fixed factors \(1,3,15\) affect only the constant. [Marcovecchio, *The Rhin–Viola method for log 2*, Acta Arithmetica 139 (2009), p. 147](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1)

**Paper proof using a previous paper result.** GF-72, Theorem D3.1(2), applies to \(2^{2n}X-u/d\) for every fixed \(d\) above. Indeed \(d\mid\mathrm{lcm}(1,\ldots,\lfloor 2\alpha n\rfloor)\) eventually for any fixed \(0<\alpha<0.9167\). After dividing by \(4^n\) it gives (2) for every \(\nu>3.377684\). Taking the liminf first and then decreasing \(\nu\) gives \(1/\log(3.377684)\) for the active heads and the \(1/5\) count, and half that for the \(4/17\) count. The \(O(1)\) formulation holds at any fixed larger ratio, for example \(3.377685\). GF-72 uses prime-number estimates as **External input**. [GF-72, Theorem D3.1 and the certified parameter intervals](../phase28/classical-expansion-exploitation.md#31-decoupled-prime-centered-rukhadzehata-theorem)

**Paper proof with zero external inputs.** CC-05 kernel-verifies a ratio-34 window for a binary transition. Its underlying integral gives a direct version of (2) for fixed multipliers. Here are the details, since multiplying a middle-third visit by three would lose that visit. The kernel-verified moment bounds give \((1/6)18^{-m}\le I_m\le4^{-m}\), \(D_m I_m=D_m A_m X+B_m\), \(|A_m|\le10^m\), for integers \(A_m,B_m\) and \(D_m=\mathrm{lcm}(1,\ldots,m)\le3^m\) eventually. Given any large integer \(Q\), choose \(m=\lceil\log_{4/3}(2Q)\rceil\). Then \(0<QD_m I_m\le1/2\). Subtract the integer \(QB_m+D_m A_m u\). Its distance from \(QD_m I_m\) is at least \(QD_m I_m\), whence

\[
 |X-u/Q|\ge \tfrac16\,180^{-m}\gg Q^{-\log(180)/\log(4/3)} .
\]

This supplies (2) even at \(\nu=\log(180)/\log(4/3)<19<34\), for all three denominator factors. The bound by 19 follows from \(180\cdot3^{19}<4^{19}\). These rounded-head and signed-lag deductions are paper results. The cited integral estimates and CC-05 itself are **Kernel-verified**. [LogTwoLinearForms.lean, moment bounds, coefficients and dyadic separation](../../NormalityChecker/LogTwoLinearForms.lean) · [LogTwoTransitions.lean, logTwo_window_hit](../../NormalityChecker/LogTwoTransitions.lean)

## 3. What every packet forces for the unmodified Taylor heads

**Paper proof.** Let \(J\) be a consecutive interval in \(B_q\), measured in base-4 starts. Let \(C_b(J)\) count active \(P_n^{(b)}\) in \(J\), and \(L(J)\) count internal adjacent pairs with \(|\delta_n|\ge1/4\). For \(k\ge1\) fixed and \(b=1,3\),

\[
 L(J)+k C_b(J)\ \ge\
 \left(\tfrac12-\frac{3}{b4^k}\right)|J|
       -O_k\!\left(\sqrt q\log^2(2q)\right).                     \tag{3}
\]

On a full packet the error is \(O_k(1)\). In particular on \(W_q\) or \(B_q\), \(L+C_3\) has lower proportion at least \(1/4-o(1)\), and \(L+2C_1\) at least \(5/16-o(1)\). B1's count of short **label matches** is a different observable from \(C_b\).

To prove (3), take \(n,\ldots,n+k\) in \(J\). If all \(k\) subsequent residues vanish, \(P_{n+k}^{(b)}=4^kP_n^{(b)}\) for large \(q\), by the same integer-defect bound applied to the retained slots. The remainder tail beyond shift \(2(n+k)\) is positive and below \(1/(2(n+k)+1)\). The core tail at \(i=2n\) satisfies \(0<3(2^iS-G_i)<1/q\) on \(B_q\), by summing the powers of two beyond \(3q\) and using \(i\le3q-1\). Thus the circle distance from \(\delta_n\) to \(3G_i\) is less than

\[
 \epsilon_{q,k}=\frac{3}{b4^k}\left(\tfrac12+\frac b{q+2}\right)+\frac1q .
\]

Every clock point with \(\|3G_i\|>1/4+\epsilon_{q,k}\) therefore supplies a quarter-separated lag or an active row among the next \(k\). An active row can receive at most \(k\) charges. The clock phases are uniform up to \(O(\sqrt q\log^2(2q))\) on any interval, by the stride-one proof of Phase 57 C1 applied to the at most three preimage intervals under tripling. On the full packet they visit each of \(q/9\) equally spaced points nine times, so the interval-count error is \(O(1)\). Discard at most \(k\) terminal starts. For either prescribed sign the same argument, restricting the signed clock to the interval between \(1/4+\epsilon_{q,k}\) and \(1/2-\epsilon_{q,k}\) or its negative, gives (3) with main coefficient \(1/4-3/(b4^k)\). [Phase 57 C1, stride-one progression estimate](../phase57/w1-c1-log2-dyadic-astra.md#3-an-incomplete-sum-estimate-for-the-labels-on-the-selected-rows)

**Conditional consequence on the exact real.** If \(C_b(J)=o(|J|)\) along proportional intervals \(|J|\gg q\), the *original* phases \(\{4^nX\}\) become uniform on those intervals. For any fixed \(k\), at most \(k C_b(J)+k\) starts fail the quiet-block test. On the others \(\|b4^nR\|\le4^{-k}(1/2+b/(q+2))\). Let \(q\to\infty\) and then \(k\to\infty\). The perturbed uniform clock \(bG_i\), with the vanishing core tail, proves uniformity of \(\{b4^nX\}\). To remove the factor \(b\), any subsequential limit \(\lambda\) of the original interval measures is invariant under multiplication by 4, since shifting a consecutive sample changes only two endpoints. Multiplication by \(b\) sends \(\lambda\) to Lebesgue measure, so \(\lambda(I)\le b|I|\) on every interval. Its density is integrable and its nonconstant Fourier coefficients satisfy \(\widehat\lambda(h)=\widehat\lambda(4^j h)\to0\). This leaves only Lebesgue measure as a limit. For \(J=B_q\) this would give \(D^-(X;4)\le1/3\), and for \(J=W_q\) it would give \(D^-(X;4)\le4/5\). Indeed the proportion of the full prefix occupied by the uniform block tends to \(2/3\) and \(1/5\), respectively. Here \(D^-\) is the liminf of the extreme interval discrepancy over the starts \(0,\ldots,N-1\). Sparsity of either unmodified rounded head on such a sequence remains unproved.

The prefix counts in §2 do not place a hit in a prescribed \(W_q\). With the Marcovecchio ratio, each two successive **full** packets contain an active restored head and a \(1/5\) hit once \(q\) is sufficiently large, since their outer shift ratio tends to \(9\). Similarly three full packets suffice at \(4/17\), since \(27>(3.57455391)^2\). No quarter-hit count for the literal lags alone on every such packet follows here.

**An unconditional test using all four raw residues.** Let \(M=|J|-1\), \(N=1+\max J\) in base-4 starts, and \(C_{b,a}\) count the \(M\) internal pairs for which \(P_{n+1}^{(b)}\equiv a\bmod4\). Then for \(b=1,3\) and each \(a=0,1,2,3\),

\[
 |C_{b,a}-M/4|\le \max(bM,N)\bigl(1-D_N(X;4)\bigr)
                  +O(\sqrt q\log^2(2q)).                         \tag{4}
\]

Again the error is \(O(1)\) on the full packet. To see this, take a circular arc of length \(\ell\) containing all but a fraction \(v\) of the first \(N\) points, with \(\ell+v\) arbitrarily close to \(1-D_N\). Taking the complement handles a negative discrepancy. The exact row decision is

\[
 P_{n+1}^{(b)}\equiv
 \left[4\left(b4^nX-bG_{2n}-b\,t_{2n+2}/4\right)\right]\pmod4 .
\]

For a point inside the arc, \(b4^nX-b\,t_{2n+2}/4\) lies in an arc of length at most \(u=b\ell+b/(4(q+2))\), interpreted as the full circle when necessary. For any target residue, the permitted clock interval has length \(1/4\) at a fixed value of this phase. Its union over the arc has length at most \(\min(1,1/4+u)\), and the common part has length at least \(\max(0,1/4-u)\). Apply the uniform clock estimate to these intervals for \(bG_{2n}\), allowing up to \(Nv\) exceptions. The resulting error is at most \(bM\ell+Nv+O(\sqrt q\log^2(2q))\), which proves (4).

In particular, **either** \(D^-(X;4)<1\) **or** every one of the four residues of each raw head \(P^{(1)},P^{(3)}\) has frequency \(1/4+o(1)\) on every proportional packet interval. The latter branch gives an active fraction \(3/4+o(1)\) for each raw observable. A fixed bias in even one raw residue on an unbounded sequence of proportional windows would prove the discrepancy target. Equation (4) uses the original \(\ln 2\) at both ends of each pair.

## 4. The fixed logarithm anchor and BA-268

**Paper proof.** On every packet let \(e=3q-1\), \(E^*=\mathrm{lcm}(1,\ldots,e)\), \(t=e+\lfloor\log_2 E^*\rfloor+5\). B1's fixed rational \(f\) truncates \(2\operatorname{atanh}(1/3)\) after \(\lfloor(t+3)/3\rfloor\) terms, with \(0<X-f<2^{-t}\). Write \(T_{i,t}=\sum_{i<j\le t}2^{i-j}/j\) and let \(E'_i\) be the coefficient lcm of \(Y_i^0\). B1's two tail bounds pin the entire original numerator by

\[
 E'_iY_i^0=[E'_i(2^if-G_i-T_{i,t})] .
\]

In B2's two-word test put \(x_-=f-s_q-2^{1-3q}/(3q)\), \(x_+=f-s_q+2^{-t}\), and \(A_\pm=\lfloor2^{e+2}x_\pm\rfloor\). These broad endpoints give adjacent or equal floors. The two candidate digits disagree somewhere on \(W_q\) exactly when \(A_+=A_-+1\) **and** \(2^{e-w}\mid A_+\). This is the increment across a nested binary boundary, including negative floors and a carry through zero. For B2's coprime choice of \(f,t\), the same proof uses its own certified endpoints. On its placed \(h\)-threes/zero block with initial head \(y=Y_\ell^0\), the exact short hit test is a 3 among the \(h\) digits of \(\lfloor4^hy\rfloor\bmod4^h\), or \(\{4^hy+D\}<1/4\) with \(D=Y_{\ell+2h}^0-4^h y\). With \(u=2^j\), \(j\equiv5\pmod{12}\) and \(96/13<q/u<37/5\), the two specified entries in \(W_q\) are \(\ell=q+3\) and \(\ell+2q/9\) on sufficiently large packets. Their phases differ after propagation by the exact Taylor drift. The guard two starts after the terminal zero ensures that a short hit in such a block yields a genuine match within the lookahead. An active residue in (1) does not imply escape from these exceptional digit intervals. **Conditional.** B1's unrestricted inequality \(M\le(h+1)H+3^h(\lfloor q/4^h\rfloor+9)\), \(h=\lfloor\log_4 q\rfloor-1\), still transfers a suitable *match* lower bound on \(W_q\) to genuine matches in \(B_q\). Neither branch of (3) alone supplies \(M\).

**Paper proof, adverse window.** B1 chooses one BA-268 lift per sufficiently large packet. It preserves the local Taylor recurrence, tails, seeds and protected residues while making \(\|2^i(X+\Delta)\|\le 2^{i-i_0}/(2g)\) on the removal window, with \(g\) exponentially larger than \(2^{w-i_0}\). All internal total lags there have magnitude below \(1/5\) eventually. At most one translated short hit survives. A nonzero unwrapped lift adds \(E_i^\prime 2^i\Delta\) to the original numerator and is rejected by the fixed \(f\). Thus preserving the local tests alone cannot select the literal rows. [B1 adverse origin and grid estimate](w1-b1-log-short-hits-sol.md#4-adverse-origin-tested-against-the-proof)

**Finite certificate.** At \(q=243\), take \(i_0=244\), \(g\) the part of \(\mathrm{lcm}(1,\ldots,82)\) coprime to 210, and \(v=9\prod_{244<p<729}p\) over primes. The control uses the single positive lift \(\Delta=z/(2^{244}g)\), \(z=v(-[g2^{244}X]v^{-1}\bmod g)\), across both windows. It changes the total and the remainder together and leaves the core fixed. At each of the 29 internal pairs test every prime \((i+2)/2<p\le i\). The normalized lag numerator at \(E=E'_{i+2}\) is congruent to \(3(E/p)2^{i-p}\bmod p\) on both origins. The 721 checks count prime–pair incidences. All 30 fixed-anchor numerator tests reject the lift, while its dyadic and ternary seeds agree.

The 29 terminal rows have 21, 23 and 24 active residues for \(P^{(1)},P^{(3)},U^{(3)}\) at the literal origin, versus 22, 20 and **zero** for the control. The literal negative/positive splits are \(11/8\) at \(1/5\), \(10/7\) at \(4/17\), and \(9/7\) at \(1/4\). The control has zero in every bin, through the post-insertion span ending at 336 as well. On the 30 window starts the short label matches are six versus zero. Directly eligible threes/zero blocks contain a short hit in one literal block and none of the translated blocks. Both endpoint pairs agree throughout \(W_{243}\). BA-268 chooses its origin per packet. These finite zeros are compatible with global exponent bounds even for a fixed rational translate of the logarithm.

## 5. A terminal congruence for all rounded BBP heads

**External input.** The BBP identity gives \(16^n\pi=H_n^\pi+\tau_n\), where \(H_n^\pi=\sum_{j=0}^n16^{n-j}c_j\) and \(c_j=4/(8j+1)-2/(8j+4)-1/(8j+5)-1/(8j+6)\). Track E proves \(0<\tau_n<\beta_n=1/(64(n+1)^2)\). Each reduced \(c_j\) has odd denominator, since the two even-denominator terms combine to \(-(3j+2)/((2j+1)(4j+3))\). [Bailey, *A Compendium of BBP-Type Formulas*, equation (1)](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf)

**Paper proof.** Choose a terminal row \(N\) and one fixed unadjusted arctangent enclosure \(\pi\in(F_-,F_+)\). At any common lookahead \(T\ge N\) put \(V_{u,v}=\sum_{u<j\le v}16^{v-j}c_j\) and \(D=16^{N-T}V_{N,T}\). The terminal head belongs to the open interval

\[
 (l,r)=\big(16^NF_--D-16^{N-T}\beta_T,\quad16^NF_+-D\big).
\]

For a terminal value \(z\) the only compatible earlier values are \(16^{n-N}(z-V_{n,N})\). For each row their half-integer boundaries in the terminal coordinate are

\[
 z=V_{n,N}+16^{N-n}(k+\tfrac12),\qquad k\in\mathbb Z .
 \tag{5}
\]

No two different rows share a boundary. Propagating a half-integer from row \(n\) to \(m>n\) gives an integer plus \(V_{n,m}\), of odd denominator, and hence cannot give a half-integer. Let \(E=\mathrm{lcm}_{0\le j\le N}\mathrm{den}(c_j)\). All boundaries in (5) lie on the grid \(1/(2E)\). Put \(A=\lfloor2El\rfloor\), \(B=\lceil2Er\rceil-1\). The open upper endpoint matters. If \(2E(r-l)\le1\), then \(B=A\) or \(A+1\). The rounded residue at row \(n\) differs between possible cells exactly when

\[
 B=A+1,\qquad
 B\equiv 2E V_{n,N}+E16^{N-n}\pmod{2E16^{N-n}} .                \tag{6}
\]

Indeed the two cells straddle the single possible interior point \(B/(2E)\), and (6) says precisely that it belongs to (5). The whole vector therefore has at most two possibilities before imposing the known native numerator lattice. They differ by one modulo 16 at **at most one row**, even for a selected subwindow. With the odd grid imposed, \(H_N^\pi\in E^{-1}\mathbb Z\) and an interval of width \(\le1/E\) isolates it uniquely. Refining the common arctangent enclosure and the single lookahead makes either precision attainable.

**Ordinary prefix precision.** Suppose only \(r-l\le1\), as already holds with \(T=N\) and \(F_+-F_-\le16^{-N}/2\). Then each row has at most one interior boundary. If rows \(n<m\) both have one, the terminal distance between their boundaries is at least \(16^{N-m}/(2D_{n,m})\), where \(D_{n,m}\) is the lcm of the reduced coefficient denominators from \(n+1\) to \(m\). At row \(m\) their difference is an integer plus \(V_{n,m}-1/2\), a nonzero rational with denominator dividing \(2D_{n,m}\). Both terminal boundaries are in the same open interval of length at most one. Consequently

\[
 16^{N-m}<2D_{n,m}\le2(8N+6)^{4(m-n)} .
\]

Set \(K=4\log_{16}(8N+6)\) and \(u_n=N-n-\log_{16}2\). For consecutive ambiguous indices \(n<m<N\), the last inequality gives \(0<u_m<Ku_n/(K+1)\). The initial \(u_n\le N\) and the last \(u_m\ge1-\log_{16}2\). Since \(\log(1+1/K)\ge1/(K+1)\), there are \(O(\log^2(2N))\) such rows, counting the terminal row separately. As \(z\) increases each interior boundary changes exactly one residue, so there are also only \(O(\log^2(2N))\) joint candidate vectors, and either endpoint limit reads the count on *every* subwindow with that additive error. Enumerating (5) gives the actual uncertainty for the selected interval. This estimate uses only the precision, common BBP increments, and their odd denominators.

**Paper proof (`External input`: Zeilberger–Zudilin irrationality measure), effect on counts.** Write \(r_n=[H_n^\pi]\). In Track E consecutive active rows \(n<m\) give \(r_{m-1}=16^{m-1-n}r_n\), since an inactive row has zero integer defect. Thus \(|\pi-r_n/16^n|<16^{1-m}\). The Zeilberger–Zudilin bound (`External input`) gives \(m\le7.104 n+O(1)\), hence \(C_\pi(N)\ge\log N/\log(7.104)-O(1)\). Using their more precise value on p. 13 permits \(7.103205334138\) in place of \(7.104\). This small numerical gain is already in the published exponent. Equation (6) controls how accurately one *reads* \(C_\pi(N)\), without improving the exponent or providing a positive density. [Zeilberger and Zudilin, *The irrationality measure of π is at most 7.103205334137…*, final numerical bound](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimPDF/pimeas.pdf#page=13)

**Paper proof and finite certificate, sparse control.** Retain the BA-269 splice with the fixed sum \(y=3+\sum_{j\ge0}16^{-2^{2^j}}\). Its corrected coefficients preserve every prefix lcm and every designated single-slot prime principal part. Their absolute sum is finite, so \(16^ny-H'_n\to0\). Eventually \(\{16^ny\}\le1/15\) and \([H'_n]=\lfloor16^ny\rfloor\). The active count is exactly the spike count up to \(O(1)\), namely \(\log_2\log_2 N+O(1)\). The prefix count already separates this fixed control asymptotically from π. A splice delayed past any finite test can copy its literal heads. For a single fixed control to pass shrinking absolute enclosures on unbounded prefixes would force its sum to equal π. [Track E, sparse construction and counting proof](w1-e-direct-pie-astra.md#5-the-rounded-bbp-numerator-and-the-sparse-π-control) · [Finite-prefix extension and rigidity](../phase58/w2-ex-logpi-sameorigin-astra.md#2-two-unadjusted-signed-comparisons-and-the-sparse-π-control)

The replay uses one independent Machin bracket throughout. Its terminal interval at \(N=T=256\) contains no boundary (5). It pins 239 active rows on \(1,\ldots,256\). For the sparse control, the four actual insertion shifts are \(24,36,54,81\). Every coefficient-lcm comparison through 107 succeeds. On \(24,\ldots,107\) the replay verifies all 943 protected prime incidences and finds 79 literal active heads versus zero sparse ones. Every modified head there fails the original unadjusted positive-tail bracket. This veto concerns the specified splice and rows.

## 6. Verification and open obligations

**Finite certificate.** The [standalone verifier](../../scripts/phase59_w2_ex_log_pie_astra.py) constructs the full and noncore Taylor heads from their own coefficients. It checks the rowwise implication in (3) for \(b=1,3\), \(k=1,2,3\) on the five complete packets \(q=9,27,81,243,729\) and on the designated \(q=243\) control. It compares the endpoint carries, placed-block predicates, signed bins and absolute anchors. At \(q=243\) it tests the clock-interval inclusions in (4) using three width-\(1/16\) arcs at both origins. Separate synthetic checks exercise both open endpoints at each of 17 BBP half-integer boundaries, 31 pairs of ambiguous rows at ordinary precision, negative lifts, equal logarithm floors, and signed carries through zero. The folded-orbit checks include the rational boundary at \(4/17\). Finite cases establish none of the asymptotic counts.

Run from the repository root.

~~~sh
python -I -B scripts/phase59_w2_ex_log_pie_astra.py
python -I -B -O scripts/phase59_w2_ex_log_pie_astra.py
~~~

Windows CPython 3.13.13 and Hail Linux x86-64 CPython 3.14.4 executed identical input bytes in both modes. Hail used an anonymous memory-backed file. Each process exited 0 with empty stderr. All four stdout streams were byte-identical without newline conversion. The embedded AST audit rejects floating and complex literals, names and attributes, true division and removable assertions, with eight rejection fixtures.

- Script, 17,034 bytes, SHA-256 <code>47af4c0e370a90c95e646f19e3ef379ac5279aea7ff00bfd7db75515616717cf</code>.
- Stdout, 660 bytes, SHA-256 <code>502fc36447b9168849da5b49bbd51d8131fc31becb305a99062ea3a79640929c</code>.
- Stderr, zero bytes, SHA-256 <code>e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</code>.

**Open.** A positive proportion of literal active restored heads or separated lags on unbounded prefixes, a sufficient lower count of B1 short matches, and recurrence of escape in B2's designated blocks all remain open here. In particular \(D^-(\pi;2)<1\), \(D^-(\ln2;4)<1\), OB-07 (every base-4 digit recurs for π), and OB-12 (every base-4 digit recurs for \(\ln 2\)) remain **Open**. Review provenance is author self-review. Cross-model review is not independent human peer review.
