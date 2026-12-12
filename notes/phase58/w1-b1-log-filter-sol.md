# Removing odd-part rays from the literal logarithm

**Phase 58, Wave I, B1.** Base commit \(\mathtt{cfe6a7ed4c0e967e710e0cd3be28db5c11006695}\).

- **Exact conclusion.** On infinitely many \(q=3^a\), all even shifts \(q<i\le 5q/4\) admit removal of the complete odd-part rays 5 and 7 at an exact integer cost plus a positive error \(<(24/35)2^{-15q/148}\). There are larger examples with different last indices for different rays. The literal and filtered Taylor heads give identical residues on the original circle grid. **Paper proof.**
- **Best prior bound.** Phase 57 gives the eligible-row density \(\delta>239/2040\) among integer binary shifts with \(O(\log q)\) packet counting error and asymptotic relative frequency \(1/4\) for each target label on those rows. The full literal \(B_{2187}\) has 558 corrected hits, 139 of them on the 513 eligible rows. The phase transfer gives \(D^-(\ln 2;4)\le 1-\gamma/8\) conditional on at least \(\gamma q\) literal hits on infinitely many packets. [Phase 57 C1, Theorems 1–3 and §6](../phase57/w1-c1-log2-dyadic-astra.md) · [Phase 57 exchange, §1](../phase57/w2-ex-log-pi-astra.md)
- **First missing implication.** A lower bound for joint incidence of the literal remaining circle phase and its target quarter on unbounded packets remains **Open**. The row counts and label marginals do not supply it.
- **Proposed new input.** Prove the periodic-predictor error bound in §4 for the combined surviving odd-prime residues on the literal rows. The label estimate and signed window would convert that bound to a joint count.
- **Falsifying control.** Phase 57's BA-260 translate has a proportional zero-hit interval despite passing the fresh prime anchors and dyadic checks. The filtered head and original head have the same circle residue, so a test using only those data on the old grid takes exactly the same values after filtering. Phase 57's earlier absolute anchors can distinguish the translate. [Phase 57 C1, §§3–6](../phase57/w1-c1-log2-dyadic-astra.md) · [Phase 57 exchange, §1](../phase57/w2-ex-log-pi-astra.md)
- **Smallest useful success.** One certified interior literal hit on each of an unbounded sequence of these packets would give infinitely many genuine hits. A lower bound \(\gamma q\) on such a sequence would feed the conditional discrepancy transfer. The replay at \(q=243\) is a **Finite certificate**.

Write \(X=\ln 2=\sum_{m\ge1}2^{-m}/m\), \(S=\sum_{a\ge1}2^{-3^a}/3^a\), and \(R=X-S\). The packet \(B_q\) for \(q=3^a\ge9\) consists of the \(q\) integer starts \((q+1)/2\le n<(3q+1)/2\), with binary shift \(i=2n\). Define \(b_n=\lfloor12\cdot2^i S\rfloor\bmod4\) and \(d_4(x)=\lfloor4x\rfloor\bmod4\), taking least residues. A genuine match is \(d_4(2^iR)=b_n\).

## 1. The two-ray certificate

**Paper proof.** For positive odd \(d\), let \(s_{d,j}=d2^j+j\) and \(F_d=\sum_{j\ge0}2^{-s_{d,j}}/d\). These are the original Taylor terms at \(m=d2^j\), with distinct odd parts defining disjoint subsums. Both \(F_5\) and \(F_7\) are wholly contained in \(R\), since none of their indices is a power of 3. Set \(Z=R-F_5-F_7\).

Write \(P_d(J)=\sum_{j=0}^{J}2^{-s_{d,j}}\bmod d\), with \(P_d(-1)=0\). The order of 2 modulo 5 is 4. At \(j=0,1\) the exponents are \(1,3\bmod4\), giving residues 3 and 2. For \(j\ge2\) the exponent is \(j\bmod4\), giving the repeating sequence \(4,2,1,3\). Its sum is 10, and the successive partial sums in a cycle starting at \(j=2\) are \(4,1,2,0\bmod5\). Thus \(P_5(J)=0\) exactly at \(J\equiv1\bmod4\) for \(J\ge0\). Modulo 7, the order of 2 is 3 and \(s_{7,j}\equiv(-1)^j+j\bmod3\). Evaluating the six classes gives \(4,1,1,2,2,4\). Their sum is 14 and the successive partial sums are \(4,5,6,1,3,0\bmod7\), so \(P_7(J)=0\) exactly at \(J\equiv5\bmod6\). The common zero class is exactly \(J\equiv5\bmod12\).

If \(i\ge s_{d,J}\), the integer \(d\) divides the numerator of the shifted head \(\sum_{j\le J}2^{i-s_{d,j}}/d\) exactly when \(P_d(J)=0\), since that numerator is \(2^iP_d(J)\bmod d\) and 2 is invertible modulo \(d\).

**Open endpoints.** Put \(\theta=\log_{2^{12}}3\). A positive rational value \(h/k\) would give \(3^k=2^{12h}\), contrary to unique prime factorization. Apply the density of the forward irrational rotation to \(\{a\theta-5/12\}\). The arc

\[
\left(\frac{\log_2(36/5)}{12},\frac{\log_2(37/5)}{12}\right)
\]

lies strictly in \((0,1)\). Each visit gives \(J=5+12\lfloor a\theta-5/12\rfloor\) and \(36/5<q/2^J<37/5\) for \(q=3^a\). Every forward tail is dense, so there are infinitely many visits with \(a,J\) unbounded. Indeed, among any \(N+1\) successive rotation points two fall in the same one of \(N\) equal arcs. Their positive index difference gives a nonzero signed step of magnitude \(<1/N\) on the circle. Forward multiples of that step, stopping at the first full turn, come within \(1/N\) of every point. The argument applies starting at any orbit position. Neither endpoint can equal \(3^a/2^J\), since \(5\cdot 3^a\) cannot equal \(36\cdot2^J\) or \(37\cdot2^J\) for \(J\ge0\). [Milnor, *Dynamics Notes*, Lemma 14.14](https://www.math.stonybrook.edu/~jack/DYNOTES/dn14.pdf#page=11)

For \(J\ge5\) in this class, \(q-s_{7,J}>2^J/5-J>0\), the latter inequality holding at \(J=5\) and increasing thereafter. The last original indices of the removed heads are \(5\cdot 2^J\) and \(7\cdot2^J\). For the smallest next original index we have

\[
5\cdot2^{J+1}-i > \left(\frac{50}{37}-\frac54\right)q=\frac{15}{148}q
\qquad(q<i\le 5q/4).                                                   \tag{1}
\]

The next effective exponents \(s_{d,J+1}\) exceed the corresponding original indices by \(J+1\). In particular the same constant \(c=15/148\) works for each effective exponent, and the removed original indices \(m\le i\) are exactly \(m=d2^j\) for \(d=5,7\) and \(0\le j\le J\). Every such even \(i\) belongs to \(B_q\), since the last packet shift is \(3q-1\).

Each successive effective exponent increases by at least 1, so the positive tail of ray \(d\), scaled by \(2^i\), is at least \(2^{i-s_{d,J+1}}/d\) and strictly below \((2/d)2^{i-s_{d,J+1}}\). Thus with \(K_i=\sum_{d=5,7}\sum_{j\le J}2^{i-s_{d,j}}/d\in\mathbb Z\),

\[
2^iR=2^iZ+K_i+\varepsilon_i,\qquad
0<\varepsilon_i<\frac25\,2^{i-s_{5,J+1}}+\frac27\,2^{i-s_{7,J+1}}
<\frac{24}{35}\,2^{-15q/148}.                                          \tag{2}
\]

The exponent bound applies uniformly to \(\lfloor5q/8\rfloor-(q-1)/2\) starts in each such packet.

## 2. Which contiguous ray heads can vanish?

**Paper proof.** Phase 18, Theorem F1.1, gives the summand preperiod and period. Its positive grouping theorem allows nonconsecutive subsets. For the contiguous partial sums, a full eventual summand period always sums to zero modulo \(d\), even when the contiguous prefixes themselves never vanish. [Phase 18, F1.1–F1.3](../phase18/classical.md#f1-grouping-taylor-terms-of-ln-2-into-dyadic-rationals)

Let \(d>1\) be odd, \(t=\operatorname{ord}_d(2)\), \(v=v_2(t)\), \(u=(t/2^v)/\gcd(t/2^v,d)\), and \(\ell=\operatorname{ord}_{u}(2)\), with \(\operatorname{ord}_1(2)=1\). Define \(L_d=\operatorname{lcm}(t,\ell)\). The sequence \(r_d(j)=2^{-s_{d,j}}\bmod d\) has exact preperiod \(v\) and least eventual period \(L_d\). Indeed, a period \(h>0\) beginning at \(j_0\) requires

\[
d2^j(2^h-1)+h\equiv0\bmod t\qquad(j\ge j_0).
\]

Subtract consecutive congruences to obtain \(t\mid d2^j(2^h-1)\). This forces \(j_0\ge v\) and \(u\mid2^h-1\), and substitution gives \(t\mid h\). Conversely \(j\ge v\), \(t\mid h\) and \(\ell\mid h\) imply the congruence.

To prove the period sum vanishes, fix a prime power \(p^e\) exactly dividing \(d\). Write \(t_p=\operatorname{ord}_p(2)\) and \(T_p=\operatorname{ord}_{p^e}(2)\). Reduction modulo \(p\) gives \(t_p\mid T_p\), while \(T_p\mid t_p p^{e-1}\) follows by raising \(2^{t_p}\equiv1\bmod p\) to successive \(p\)-th powers. Hence \(T_p/\gcd(T_p,d)\mid t_p\). Let \(u_p\) be the odd part of \(T_p/\gcd(T_p,d)\) and \(\ell_p=\operatorname{ord}_{u_p}(2)\). Since \(t_p>1\), we have \(\ell_p<t_p\). If \(u_p=1\) this follows from \(\ell_p=1\). Otherwise \(\ell_p\le\varphi(u_p)<u_p\le t_p\). Thus \(1-2^{-\ell_p}\) is a unit modulo \(p^e\). For \(j\ge v\), \(v_2(T_p)\le v\) and \(u_p\mid2^{\ell_p}-1\), so

\[
r_d(j+\ell_p)\equiv 2^{-\ell_p}r_d(j)\pmod{p^e}.
\]

The sum of \(L_d\) consecutive terms in the periodic part is unchanged by shifting the starting index by \(\ell_p\). Modulo \(p^e\) that same shift multiplies the sum by \(2^{-\ell_p}\), so the sum is zero modulo \(p^e\). Apply this to every prime power dividing \(d\).

It follows that \(P_d(J)\) is periodic for \(J\ge v-1\), with least eventual period \(L_d\) and earliest starting index \(v-1\) on the domain \(J\ge-1\). A shorter period or an earlier start would yield one for \(r_d\) by taking differences. The exact decision rule for any odd \(d>1\) is

\[
\mathcal C_d=\{J\bmod L_d:v-1\le J\le v+L_d-2,\ P_d(J)=0\}.           \tag{3}
\]

There are infinitely many contiguous zero heads if and only if \(\mathcal C_d\) is nonempty. These are precisely the classes giving every zero on \(J\ge v-1\), subject to \(J\ge0\) for a nonempty head. The only indices left to check for isolated zeros are \(0\le J<v-1\). Formula (3) gives a finite test for every odd \(d\) since \(L_d\le\varphi(d)^2\). For \(d=1\), all head indices qualify, with \(L_1=1\) and \(\mathcal C_1=\{0\}\).

In particular, every \(d>1\) with odd \(t\) has a periodic zero class \(-1\bmod L_d\), since \(v=0\) and the periodic part includes \(P_d(-1)=0\). Failure occurs already at \(d=3\), with \(P_3(J)=2,1,2,1,\ldots\). The first failure among rays wholly in \(R\) is \(d=15\). Its \(J=0\) prefix is 2, and \(J=1,2,3,4\) give \(4,8,10,11\bmod15\), followed by repetition of these last four residues. The smaller eligible odd parts are \(1,5,7,11,13\). For \(11,13\), direct modular addition gives zeros at \(J=5,3\) respectively. A prime example wholly in \(R\) is \(d=17\). The first three prefixes are \(9,7,11\), and for \(J\ge2\) the geometric tail gives \(P_{17}(J)\equiv7-2^{-J}\bmod17\). The powers of 2 modulo 17 are \(1,2,4,8,16,15,13,9\), so 7 cannot occur.

## 3. Exact criterion for simultaneous windows

**Paper proof.** Let a finite set \(D\supseteq\{5,7\}\) consist of positive odd integers, excluding \(3^b\) for \(b\ge1\) so that all \(F_d\) lie wholly in \(R\). Fix \(\alpha>1\). Seek infinitely many packets with a head length \(J_d+1\) for each \(d\) such that every even \(q<i\le\alpha q\) lies strictly after \(s_{d,J_d}\) and at least \(cq\) before \(s_{d,J_d+1}\), for a uniform \(c>0\), and \(P_d(J_d)=0\) for each \(d\). The condition below guarantees \(\alpha<3\), so all its shifts belong to \(B_q\).

Take \(J=J_5\), and put \(k_5=0\), \(A=\max_{d\in D}d2^{k_d}\), \(B=\min_{d\in D}d2^{k_d}\). There is a simultaneous window of the stated kind if and only if there are integer offsets \(k_d\) and a simultaneous congruence satisfying

\[
k_7=0,\qquad \alpha A<2B,\qquad J+k_d\bmod L_d\ \in\ \mathcal C_d
\quad\text{for every }d\in D.                                         \tag{4}
\]

For each offset tuple the congruence is solved by choosing one class from each \(\mathcal C_d\), shifting by \(-k_d\), and applying the generalized Chinese remainder theorem. Concretely the shifted classes must agree modulo every pairwise gcd. An admissible solution recurs with period \(L=\operatorname{lcm}_{d\in D}L_d\). There are only finitely many offsets to test, since \(7\alpha/2<d2^{k_d}<10/\alpha\) follows from the geometric inequality in (4).

For necessity, the first even shift is \(q+1\), so \(d2^{J_d}+J_d\le q\). The last shift is within 2 of \(\alpha q\), so \(2d2^{J_d}+J_d+1\ge(\alpha+c)q-2\). On unbounded packets \(J_d=O(\log q)\), and these inequalities make each \(d2^{J_d}\) comparable to \(q\) from above and below. Thus all offsets \(J_d-J\) lie in finite sets. On an infinite subsequence the offsets are fixed, and \(q/2^J\) is bounded and at least \(A\). The future inequality for the ray attaining \(B\) then gives \((\alpha+c)A\le2B\) by taking a limit along a convergent subsequence. In particular the ratio of the larger to the smaller of 5 and \(7\cdot2^{k_7}\) is \(<2\), giving \(k_7=-1\) or 0. In the first case the mod-7 zero would require \(J\equiv0\bmod6\), while the mod-5 zero requires \(J\equiv1\bmod4\). This excludes \(k_7=-1\). Finally all \(J_d\) are unbounded, so their zero classes must be among (3).

For sufficiency, take a fixed open subinterval with endpoints \(a_0,a_1\) satisfying \(A<a_0<a_1<2B/\alpha\) for \(q/2^J\). Use one recurring congruence class \(J_0\bmod L\) in (4) and the irrational rotation with step \(\log_{2^L}3\). As in §1, the log arc can be reduced modulo 1 after narrowing it to lie between successive integers. This gives arbitrarily large \(J\equiv J_0\bmod L\) and \(a_0<q/2^J<a_1\). For all large such pairs with \(J_d=J+k_d\), the uniform positive margin \(q-A2^J>(a_0-A)2^J\) absorbs every \(J+k_d\). The gap even to the next original index is \(>(2B/a_1-\alpha)q\). This last coefficient is an admissible \(c>0\). Formula (2) extends by summing the individual ray bounds over \(D\). To insist on the original ratio strip as well, intersect \((A,2B/\alpha)\) with \((36/5,37/5)\) before choosing \((a_0,a_1)\).

Consequences of (4) with exact congruence computations as **Finite certificate**.

- If a common unshifted last index is required, there is no proper extension of \(\{5,7\}\). With all \(k_d=0\), a new odd \(d\ge11\) forces \(A\ge11>2B\), while \(d=1\) makes \(2B=2\), and \(3,9\) are excluded by the core.
- The rays 11 and 13 do have their own periodic zeros. Each has only offset \(-1\) compatible with \(\alpha>1\). Their classes are \(5,7,14\bmod20\) and \(3\bmod12\) respectively, whereas \(J-1\) is \(4\bmod12\). Neither can be added. The ray 17 fails the individual test.
- For \(D=\{5,7,23\}\), take \(k_{23}=-2\) and \(J\equiv221\bmod660\). The 23-head index is \(109\bmod110\) and its coefficient is \(23/4\). For \(D=\{5,7,343,355\}\), take \(k_{343}=k_{355}=-6\) and \(J\equiv5\bmod2940\). The head indices are \(-1\bmod294\) and \(-1\bmod420\) respectively, both verified zero classes, and the coefficients are \(343/64\) and \(355/64\). These give examples with an odd multiple of 7 and an odd multiple of 5 in the same set. In both examples \(A=7\) and \(B=5\), so the original strip, \(\alpha=5/4\), and \(c=15/148\) still work. The analytic window follows from (4) applied to the finite congruences.

## 4. Data for B2 and the old-grid control

**Paper proof.** For the original two rays use \(J\equiv5\bmod12\), \(36/5<q/2^J<37/5\), and even \(q<i\le5q/4\). Delete all \(m=5\cdot 2^j\) and \(m=7\cdot2^j\) from the Taylor remainder, with exactly the indices \(0\le j\le J\) in each head. The filtered remainder is the single positive subsum

\[
Z=\sum_{\substack{m\ge1,\ m\notin\{3^a:a\ge1\}\\
                   \operatorname{oddpart}(m)\notin\{5,7\}}}\frac{2^{-m}}{m}.      \tag{5}
\]

For each removed ray \(p\in\{5,7\}\), the multiples \(m=pk\) with \(k\) a power of 2 are deleted. All \(pk\) with \(k\) having an odd factor \(>1\) remain, including \(25,35,49\) and every index divisible by \(5^2\) or \(7^2\). Up to shift \(i\) there are exactly \(\lfloor i/p\rfloor-(J+1)\) remaining multiples of \(p\). The count of remaining multiples of 5 or 7 is

\[
\left\lfloor i/5\right\rfloor+\left\lfloor i/7\right\rfloor
-\left\lfloor i/35\right\rfloor-2(J+1).                               \tag{6}
\]

This deletes \(2(J+1)=O(\log q)\) terms from these two collections through \(i\). In particular both surviving collections still have size proportional to \(q\).

Let \(Y_i\) and \(Y_i^Z\) denote the \(2^i\)-scaled Taylor heads of \(R\) and \(Z\), using original indices \(m\le i\). On the window \(Y_i-Y_i^Z=K_i\). With \(E_i=\operatorname{lcm}(1,\ldots,i)\),

\[
[E_iY_i]_{E_i}=[E_iY_i^Z]_{E_i}.                                     \tag{7}
\]

The reduced denominators of the two scaled heads are also identical, since they differ by an integer. The dyadic coordinate, every odd-prime-power coordinate on this grid, and their circle lift are therefore identical. In particular for \(P=p^{v_p(E_i)}\), \(p=5,7\), the local contributions \([P Y_i]_P\) and \([P Y_i^Z]_P\) agree, interpreting the fractions by modular inversion of denominators prime to \(p\). The terms still bearing \(p\) in (6) can contribute to these coordinates. Testing the old-grid residues alone after extraction supplies exactly the same observations for the literal head and for the same translated controls. The absolute anchors act on the unscaled head \(2^{-i}Y_i\). A comparison to those anchors uses the restored head \(2^{-i}(Y_i^Z+K_i)\). [Phase 57 C1, §5](../phase57/w1-c1-log2-dyadic-astra.md) · [Phase 57 exchange, §1](../phase57/w2-ex-log-pi-astra.md)

For \(i\) in the window let \(\tau_i^Z=2^iZ-Y_i^Z\). It is a positive Taylor tail \(<1/(i+1)\). In the unwrapped coordinate, (2) gives \(2^iR=Y_i^Z+\tau_i^Z+K_i+\varepsilon_i\). If an enclosure \(L_i<2^iZ<U_i\) is available, a valid unwrapped enclosure for \(2^iR\) is

\[
(L_i+K_i,\ U_i+K_i+\varepsilon_i^{\mathrm{up}}),\qquad
\varepsilon_i^{\mathrm{up}}=\frac25\,2^{i-s_{5,J+1}}+\frac27\,2^{i-s_{7,J+1}}.     \tag{8}
\]

Use \(d_4\) only after adding the positive error. If the upper boundary of the filtered quarter is farther away than \(\varepsilon_i^{\mathrm{up}}\), restoration preserves the digit, including at wraparound. The target can be computed independently from \(G_i=\sum_{3^a\le q}2^{i-3^a}/3^a\). The denominator of \(12G_i\) divides \(q/3\). Even at the last shift \(i=3q-1\), the first omitted core term contributes at most \(2/q\) to \(12(2^iS-G_i)\), and the remaining terms contribute strictly less than \(1/q\) by bounding them by the Taylor subsum on all \(m\ge3q+2\). Thus the positive correction is \(<3/q\) throughout \(B_q\), while the distance from \(12G_i\) to its next integer is at least \(3/q\). It follows that \(b_n=\lfloor12G_i\rfloor\bmod4\) on the whole packet.

For a fixed \(0<\eta<1/8\), one sufficient new bound would be a positive lower bound proportional to \(q\) for

\[
\#\left\{i\in2\mathbb Z:q<i\le5q/4,\
\frac{b_{i/2}}4+\eta\le\{Y_i^Z+\tau_i^Z\}
\le\frac{b_{i/2}+1}4-\eta\right\}                                    \tag{9}
\]

on infinitely many of the selected packets. The one-sided transfer then applies for large \(q\). If working on the Phase 57 single-term rows, use the same inequality restricted to those rows. Equations (6) and (7) identify the surviving odd-prime problem for that estimate.

More explicitly, let \(N\) count the single-term rows in the window and take a digit predictor \(f_q(n\bmod H)\) of dyadic period \(H=o(\sqrt q/\log^3(2q))\). For fixed \(0<\eta<1/16\) and \(\rho>0\), a sufficient new input would bound by \(N/4-\rho q\) the number of those rows where the *head phase* \(\{Y_i^Z\}\) falls outside the predicted quarter inset by \(2\eta\) at both ends. Phase 57's label estimate gives at least \(N/4-O(H\sqrt q\log^3(2q))\) rows at which the predictor equals \(b_n\). Subtracting the exceptional head phases leaves \((\rho-o(1))q\) rows in (9), since \(\tau_i^Z<1/(i+1)<\eta\) for large \(q\). On single-term rows the head phase is \(\{1/2+\sum_{p\mid E_i,\ p\ \mathrm{odd}}[P Y_i^Z]_P/P\}\), with \(P=p^{v_p(E_i)}\) in each summand. Thus the bound can be posed directly for the combined lifted residues. A zero-hit control on this window cannot pass that predictor test for large \(q\). The required predictor bound remains **Open**. [Phase 57 C1, (6)–(8)](../phase57/w1-c1-log2-dyadic-astra.md)

## 5. Exact replay at \(q=243\)

**Finite certificate.** The requested 23 rows are \(i=244,246,\ldots,288\), or \(n=122,\ldots,144\), with \(J=5\). The ratio \(243/32\) exceeds \(37/5\). The fixture satisfies the gaps directly, with last effective head exponents \(165,229\) and first tail exponents \(326,454\). The last original head indices are \(160,224\), and the next are \(320,448\). The integer restoration head is exact at every row, and \(0<\varepsilon_i<2^{-38}\). The full even window through \(5q/4\) would end at \(i=302\). The replay uses the prescribed endpoint 288.

Truncate at original index \(m=450\). For each positive subsum the omitted tail is strictly below \(\sum_{m>450}2^{-m}/451=2^{-450}/451\). The retained core indices are \(3,9,27,81,243\). The ray terms \(m=320,448\) are included in the truncated ray subsums because the cutoff uses \(m\). In particular the \(m=448\) term has effective exponent 454. The verifier sums \(S,R,Z\) directly with exact fractions, then checks interval floors of \(12\cdot2^iS\), \(4\cdot2^iR\), and \(4\cdot2^iZ\) before reduction. It independently recomputes the two shifted ray heads, checks restoration against the removed first tail terms plus the rational truncation error, and compares original-grid residues row by row. The target is also checked from \(qG_i\bmod q\). A separate enclosure for \(X=2\operatorname{atanh}(1/3)\) sums \(2/(m3^m)\) at odd \(1\le m\le319\), with omitted tail strictly below \(9/(4\cdot321\cdot3^{321})\) by a geometric bound. Subtracting the core enclosure agrees with the restored quarter on every row.

The \(R\) and \(Z\) digits agree at all 23 rows. The five match shifts are \(252,262,266,272,278\) with respective target labels \(3,2,1,0,2\). In that order, the common certified lower bounds on both distances to the nearer quarter boundary are \(194,155,440,490,321\) in units of \(1/4096\). Every bound exceeds \(1/64\). Over all 23 rows the smallest bound is \(18/4096\), at \(i=282\). The dyadic eligibility test is \(i\equiv2\bmod4\) and exactly one term of \(E_iY_i\bmod 2^{\lfloor\log_2 i\rfloor}\) survives, namely \(m=i\). The verifier uses the condition \(i-m<v_2(m)\) for term survival and checks the resulting half-modulus on the five eligible rows \(246,254,270,278,286\). Their only match is \(i=278\), or \(n=139\). [Phase 57 C1, §1](../phase57/w1-c1-log2-dyadic-astra.md#1-which-shifts-have-a-single-dyadic-term)

Run from the project root.

~~~sh
python -I -B scripts/phase58_w1_b1_log_sol.py
python -I -B -O scripts/phase58_w1_b1_log_sol.py
~~~

Both local runs on Windows AMD64 CPython 3.13.13 exited 0 with empty stderr and byte-identical ASCII/LF stdout. The source bytes were unchanged across the runs. The embedded AST audit exercises eight negative controls covering inexact constructors and literals, true division, and removable assertions. The verifier checks 18 exact residue cycles and the chosen simultaneous classes for both larger admissible sets. [Standalone verifier](../../scripts/phase58_w1_b1_log_sol.py)

- Script SHA-256 (10,888 bytes) is `3286b7fe5043bb1b70aa9a174d9c7780a62896479102996335f21573f07b83d9`.
- Stdout SHA-256 (676 bytes) is `a7e87440429623a49a6daa57d76469aa8312409bb6bf9bee45172b983c752c41`.
- Stderr SHA-256 (0 bytes) is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

Review provenance is author self-review of the paper arguments and exact replay of the stated finite assertions on the working tree at the base above. Cross-model review is not independent human peer review. The Phase 57 discrepancy transfer is **Conditional** on a proportional genuine-hit lower bound and uses base-4 normality of \(S\) as **External input**. Such a lower bound and even an unbounded literal hit count remain **Open** here.
