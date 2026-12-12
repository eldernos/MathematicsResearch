# Two-sided approximation and the literal Machin–BBP comparison for π

Phase 61, W1-C. Base revision `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43`. Scope `BC-08`, `BF-24`, `BA-278`, and `OB-07`.

**Paper proof using External input.** Yu’s two-sided estimate bounds rounded BBP repetitions of variable lag and makes the fixed-prime part of every fixed-lag rounded difference subexponential. The raw BBP rational has an odd cofactor of size at least \(\exp((3+o(1))n)\) even after reduction. The BBP error is larger than the two-sided threshold even if the entire reduced numerator is counted as its prime part.

**Paper proof.** The absolute Machin phases give a weighted escape inequality with an exact correction at both ends of a crossing pair. The relative same-row gap is summable before rounding and contributes only \(o(N)\) against any bounded weights after rounding. A member of the original BA-278 sparse family satisfies all two-sided inequalities and retains the signed crossing pattern and maximal binary and hexadecimal discrepancy. It can also retain the raw gap congruence modulo 16 with the *unadjusted* Machin rational. Its failure against that rational is in absolute tail clearance. Positive density and prescribed ordinary-digit recurrence for literal π remain **Open**.

## 1. Conventions and inputs

Use \(B=16\) and \([x]=\lfloor x+1/2\rfloor\). Let

\[
 c_n=\frac4{8n+1}-\frac2{8n+4}-\frac1{8n+5}-\frac1{8n+6},\qquad
 H_n=\sum_{j=0}^nB^{n-j}c_j,\qquad \tau_n=B^n\pi-H_n .
\]

**External input.** The BBP identity and the exact coefficient formula
\(c_j=(120j^2+151j+47)/[(2j+1)(4j+3)(8j+1)(8j+5)]\) give \(0<\tau_n<\beta_n=1/[64(n+1)^2]\) and \(\tau_n>1/[512(n+1)^2]\). For \(j\ge1\) the coefficient lies between \(120/(2457j^2)\) and \(15/(64j^2)\). The lower bound on \(\tau_n\) follows from its first term and the upper bound from summing the geometric weights. [BBP identity](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf) · [Phase 59 tail bound](../phase59/w1-e-direct-pie-astra.md#5-the-rounded-bbp-numerator-and-the-sparse-π-control)

Set \(r_n=[H_n]\), \(m_n=[B^n\pi]\), \(\chi_n=m_n-r_n\), and \(e_n=B^n\pi-m_n\). On edges \(n\ge1\), put \(d_n=r_n-Br_{n-1}\) and \(g_n=m_n-Bm_{n-1}\). These are signed integers in \([-8,8]\). The head residue is \(r_n\bmod16=d_n\bmod16\), which detects activity \(d_n\ne0\). The residue 8 has two signed lifts. The ordinary fractional digit at position \(n\) is \(u_n=\lfloor B^n\pi\rfloor\bmod16\). Section 4 gives the carry needed to recover it from a signed increment. The Phase 60 targets are positive upper density for \(A_0(0,N)\), or for \(\min_{-7\le h\le7}A_h(0,N)\), where \(A_h(s,t)=\#\{s<n\le t:d_n\ne h\}\). They are equivalent to \(D^-(\pi;2)<1\) and \(D^-(\pi;16)<1\), respectively. [Phase 60 radix equivalences and same-row bounds](../phase60/w1-e-direct-pie-astra.md#2-which-radix-does-the-statistic-detect)

**External input.** For fixed finite prime sets \(P,D\) and fixed \(\varepsilon>0\), Yu’s December preprint, Theorem 1.1, gives
\[
  |\pi-p/q|>s_P(|p|)s_D(q)q^{-2-\varepsilon}
\]
for all sufficiently large \(q\) and every nonzero integer \(p\). Here \(s_S(v)=\prod_{\ell\in S}\ell^{v_\ell(v)}\) for positive integers \(v\). The threshold is ineffective. The theorem expressly allows unreduced presentations and overlapping sets. The older smooth-denominator theorem gives \(q^{-1-\varepsilon}\) with fixed support for the entire denominator. Yu’s follow-up already uses partial smoothness for equal ordinary factors in §5.2. The calculations below concern the signed rounded words and their numerator as well. [Yu, §5.2](https://arxiv.org/html/2612.11441v1#S5.SS2) · [Yu, Theorem 1.1](https://arxiv.org/pdf/2612.11441#page=3) · [Yu v3, Theorems 1.1–1.2](https://hexagonmath.org/pdf/2612.00356v3#page=2)

## 2. Signed repetitions and approximation budgets

**Paper proof using External input.** Take \(i\ge0\), \(h\ge1\), \(L\ge0\), \(t=i+h+L\), and suppose \(d_{i+j}=d_{i+h+j}\) for \(1\le j\le L\). The first length-\(h\) word therefore repeats through \(t\), including a partial final word. Start with \(r_i/B^i\) and append the infinite periodic signed word. Its value is \(p/Q\) with
\[
  M=B^h-1,\qquad Q=B^i M,\qquad p=M r_i+(r_{i+h}-B^h r_i)=r_{i+h}-r_i.
\]
Let \(T_t\) be the integer value of one signed word rotated so its first slot follows row \(t\), with weights \(B^{h-1},\ldots,1\). With \(a_t=B^t\pi-r_t\), the entire residual is
\[
  Q\pi-p=B^{i-t}(M a_t-T_t),\qquad |a_t|\le1/2+\beta_t,\qquad |T_t|/M\le8/15 . \tag{1}
\]
Indeed both expansions reach \(r_t/B^t\) after the same finite signed word. In particular \(|\pi-p/Q|<2B^{-t}\). The same calculation works for \(g_n\) and \(m_n\), with \(\beta_t\) omitted, and for ordinary digit words and floor numerators with ordinary tails. For BBP residues a match in the class 8 alone leaves the sign unresolved. To apply (1) to a signed word one must recover each sign or exclude those slots. Phase 60’s constant candidates \(-7,\ldots,7\) avoid that ambiguity.

Choose \(D=\{2\}\cup D_o\) with \(D_o\) fixed and odd. The two factors in Yu’s bound are exactly \(s_P(|r_{i+h}-r_i|)\) and \(B^i s_{D_o}(M)\). Write their contribution beyond \(B^i\) as \(U=s_P(|p|)s_{D_o}(M)\). The residual satisfies
\[
  |M a_t-T_t|>U Q^{-\varepsilon} B^L/M\cdot B^h
             = U Q^{-\varepsilon} B^{h+L}/M,\qquad
  L<\varepsilon i+(1+\varepsilon)h-\log_B U+\log_B 2 . \tag{2}
\]
For the first inequality use \(|Q\pi-p|>B^i U/Q^{1+\varepsilon}\) and (1). For the second use \(|\pi-p/Q|<2B^{-t}\) and \(M<B^h\). In all these applications \(p>0\) for large \(Q\) by (1) and \(\pi>3\). If \(G=\gcd(p,Q)\), applying the estimate to the reduced pair when its denominator is large improves the lower bound by \(G^{2+\varepsilon}/[s_P(G)s_D(G)]\) relative to the displayed pair. This formula accounts for cancellation even at a shared prime. Bounded reduced denominators cannot persist as \(t\to\infty\), since their approximants to the bounded real π would lie in a finite set.

- **Fixed lag.** The old bound gives \(L<\varepsilon i+O_{h,\varepsilon}(1)\). The new numerator information is genuine even with no repeat. Set \(L=0\) in (2) to get \(\log s_P(|r_{i+h}-r_i|)=o(i)\) for each fixed \(h,P\), also uniformly along \(h=o(i)\). The same argument with the direct rounding approximation \(r_i/B^i\) gives \(\log s_P(r_i)=o(i)\). In particular a fixed-prime numerator saving of order \(i\) is excluded for these fixed-lag or constant-run templates. A constant signed symbol \(a\) uses \(h=1\) and \(p=15r_i+a\), since the seed increment is \(a\). At 3 and 5, \(\ell\nmid a\) implies \(\ell\nmid p\). For a divisibility test by a high power of 2 use \(v_2(p)=v_2(r_{i+h}-r_i)\). Divisibility by \(16^k\) requires equality of the last \(k\) rounded radix digits of the two integer heads, a backward congruence.
- **Growing lag.** Equation (2) holds with \(D=\{2\}\) even when the prime factors of \(B^h-1\) are unrestricted. It gives \(L\le h+o(i+h)\) in the sense that \((L-h)_+/(i+h)\to0\) along all such matches. The older smooth-denominator application only covered lags with the entire denominator on a fixed support. For any fixed odd prime \(\ell\), if its multiplicative order \(a\) for \(B\) divides \(h\), then \(v_\ell(B^h-1)=v_\ell(B^a-1)+v_\ell(h/a)\) by lifting the exponent. Otherwise the valuation is zero. Thus the fixed odd denominator factor in (2) contributes \(O_D(\log(2h))\) to the exponent. An additional linear improvement for \(h\asymp i\) would require new control of the fixed-prime part of \(p\), large odd reduction \(G=\gcd(p,B^h-1)\) outside \(P\cup D\), the actual residual in (1), or a combination thereof. This repeat obstruction gives no bound of order \(N\) on the number of exceptions to a mode. Section 5 gives a control satisfying it with a sparse exception set.

## 3. Raw rationals and the unadjusted origin

Write \(E_n=\operatorname{lcm}_{j\le n}\operatorname{den}(c_j)\), \(A_n=E_nH_n\) and \(e'_n=\operatorname{den}(H_n)\), where each denominator is reduced. The LCM is odd and divides the LCM of the odd integers at most \(8n+5\). The two half-terms at \(2j+1\) and \(4j+3\) have a sum with odd denominator dividing their LCM. The other two terms already have odd denominator. Thus \(s_{D\setminus\{2\}}(e'_n)\le (8n+5)^{|D|}\).

For all sufficiently large \(n\), each prime in \((3n,4n]\) occurs in exactly one original BBP summand across rows \(0,\ldots,n\). For \(p\equiv1\pmod4\) it is the odd denominator \(p\). For \(p\equiv3\pmod4\) it is \(2p=8j+6\). The other available multiples lie outside the range or have the wrong form, including \(4p\) in the denominator \(8j+4\) and all odd multiples \(\ge3p\). Every prime \(p\equiv1\pmod4\) in \((4n+3,8n]\) also occurs exactly once, as the odd denominator \(p\). In both bands its numerator and its coefficient \(B^{n-j}\) are units at \(p\). Hence every such prime divides \(e'_n\). By the prime number theorem and its form in the progression \(1\pmod4\), the logarithms of the two prime products are \((1+o(1))n\) and \((2+o(1))n\), respectively. [Prime number theorem in Chebyshev form and in progressions](https://math.mit.edu/~drew/PrimeGapsOberwolfach1.pdf#page=3)

**Paper proof using External input.** The raw approximant \(H_n/B^n\) has displayed \((p,q)=(A_n,B^nE_n)\) and error \(B^{-n}\tau_n\asymp B^{-n}(n+1)^{-2}\). On this presentation with \(2\in D\), the inequality would require
\[
  s_P(|A_n|)s_{D\setminus\{2\}}(E_n)<\tau_n B^{\varepsilon n}E_n^{2+\varepsilon}.
\]
The reduced denominator is \(q=2^v e'_n\) with \(0\le v\le4n\). On that presentation \(s_D(q)\le 2^v(8n+5)^{|D|}\) and \(s_P(|p|)\le |p|<4q\). The resulting threshold is at most \(4(8n+5)^{|D|}(e'_n)^{-1-\varepsilon}\), which is exponentially smaller than the known error because \(3>\log16\). This comparison also covers \(2\notin D\). The entire numerator as a hypothetical prime part cannot close the gap. The same reasoning works for the displayed presentation with \(E_n\ge e'_n\).

**Paper proof using External input.** Let \(K_a(n)\) be the least nonnegative integer of parity even for \(a=5\) and odd for \(a=239\) such that \(a^{2K_a(n)+1}\ge 2^{14}B^n(n+1)^3\). Let \(T_n\) be 16 times the \(K_5(n)\)-term arctangent sum minus 4 times the \(K_{239}(n)\)-term sum, each starting at power 1. Machin’s identity follows from the tangent addition rule. By the alternating-series bounds the two errors in \(\pi-T_n\) have the same positive sign after applying the coefficients. In particular
\[
  0<B^n(\pi-T_n)<\sigma_n=1/[512(n+1)^3],\qquad
  \pi-T_n\asymp B^{-n}(n+1)^{-4} .
\]
For the order estimate, the first omitted power is within a fixed factor \(a^4\) of the threshold for large \(n\), the factor \(2K_a(n)+1\) has order \(n\), and the second omitted term is at most \(a^{-2}\) times the first. Write \(T_n=b_n/V_n\) in lowest terms. Then \(V_n\) is odd and \(v_2(b_n)=2\), since an odd number of odd-denominator terms in the 239 sum has odd numerator. Every prime of \(V_n\) other than 5 and 239 divides an odd index of size at most \(J_n=\max(2K_5(n)-1,2K_{239}(n)-1)\). Its denominator valuation is at most \(\lfloor\log_\ell J_n\rfloor\). For 5 and 239 add the respective last retained exponents \(2K_5(n)-1\) and \(2K_{239}(n)-1\) to that upper bound. These are upper bounds because cancellation on reduction can lower the valuations. The numerator factor is exactly \(s_P(|b_n|)\), with a fixed contribution of 4 when \(2\in P\). Yu gives the joint necessary budget
\[
  s_P(|b_n|)s_D(V_n)\ll V_n^{2+\varepsilon} B^{-n}(n+1)^{-4}
\]
as \(V_n\to\infty\), without any digit condition. The error tends to zero and irrationality forces the reduced denominators to infinity. This bound on the Taylor rational’s prime parts alone supplies no condition on the rounded quotient at row \(n\).

At identical starts define \(F_n=\operatorname{lcm}(V_n,E_n)\) and \(J_n^*=F_n(B^nT_n-H_n)\). For \(n\ge1\),
\[
  J_n^*\equiv-(F_n/E_n)A_n\pmod{16},\qquad
  0<J_n^*/F_n=\tau_n-B^n(\pi-T_n)<\beta_n. \tag{3}
\]
At even \(n\ge2\) this numerator is odd, since the combined coefficient’s numerator is odd and all earlier slots carry a factor of 16. For large \(n\), all primes from the two bands above survive also in the reduced denominator of \(J_n^*/F_n\), because \(J_n<3n\) and neither 5 nor 239 is in those bands then. The mixed difference itself is an approximation to zero after rescaling, with exact numerator \(J_n^*\) and displayed denominator \(B^nF_n\). Its prime factors for a fixed pair of supports are \(s_P(|J_n^*|)\) and \(B^n s_{D\setminus\{2\}}(F_n)\) when \(2\in D\). Yu’s theorem concerns approximation to π. Adding this difference to the unrounded BBP rational produces exactly \(T_n\), so the preceding Taylor budget is the applicable one. Adding it to a periodic rounded rational perturbs the latter by \(B^{-n}(\tau_n-B^n(\pi-T_n))\), of order \(B^{-n}(n+1)^{-2}\). For a periodic error already much smaller than this, the perturbation makes it larger. For comparable errors an improvement needs a separate cancellation estimate at the new reduced height.

For BA-278 use \(H'_n\) for the spliced head. At any sufficiently large row the unadjusted difference is
\[
 B^nT_n-H'_n=B^n(\pi-y_8)+\tau_n-B^n(\pi-T_n)+O(\exp(-cn)),\quad c>0. \tag{4}
\]
The sparse model starts with hexadecimal digit 0, and π starts with 2, so the first term has fixed positive sign and exponential size. The distinction persists even if the splice preserves the congruence in (3). At an entry \(a\), round the ideal lift on the grid \((16/G_a)\mathbb Z\) in place of \((1/G_a)\mathbb Z\), where \(G_a\) is the odd Phase 60 packet grid. The incurred error is at most 16 times the earlier bound and is still exponentially small after propagation. Each entry correction has denominator dividing the previous LCM, so adding or subtracting it gives the same enlarged LCM. At row \(n\) all corrections through \(n\) are integral at primes greater than \(3n\), so the protected slotwise residues remain exact. Every lift has numerator divisible by 16 on the odd common denominator. The same \(F_n\) therefore gives exactly the literal raw residue modulo 16 at every row, while (4) rules out its absolute clearance at all sufficiently large rows. [BA-269 grids and preservation](../phase58/w1-d-euler-pi-astra.md#4-a-common-origin-counterexample-with-the-exact-bbp-lcm-at-every-row) · [BA-278 sparse specialization](../phase60/w2-ex-pi-ae-astra.md#4-one-sparse-origin-satisfying-all-the-hypotheses)

## 4. Weighted escape and digit clearance

**Paper proof.** On \(s<n\le t\), \(h\in[-7,7]\cap\mathbb Z\), put \(z_j=e_j-h/15\) and \(w_j=\operatorname{sgn}(z_j)\), with \(\operatorname{sgn}(0)=0\). From \(g_n-h=Bz_{n-1}-z_n\),
\[
 \sum_{n=s+1}^t w_{n-1}(g_n-h)
 =15\sum_{j=s}^{t-1}|z_j|+|z_s|-|z_t|
   +\sum_{n=s+1}^t (|z_n|-w_{n-1}z_n). \tag{5}
\]
The last sum is nonnegative. On a sign reversal its summand is \(2|z_n|\), and a zero preceding phase contributes \(|z_n|\). For any weights \(|w_j|\le1\), the exact change on replacing \(g_n\) by \(d_n\) is
\[
 C_w=B w_s\chi_s-w_{t-1}\chi_t
     +\sum_{j=s+1}^{t-1}(B w_j-w_{j-1})\chi_j. \tag{6}
\]
This groups the edge entering and the edge leaving each interior crossing. The two boundary terms charge the retained half-pairs. In particular \(|C_w|\le17\sum_{j=s+1}^{t-1}\chi_j+16\chi_s+\chi_t\), including the single-edge case. A crossing at \(j\) has \(B^j\pi=k+1/2+u\) with \(0<u<\beta_j\). It excludes all crossings at the next \(l\ge1\) rows individually whenever \(B^l\beta_j\le1/2\) and forces \((d_{j+1},g_{j+1})=(8,-8)\). Thus crossings are \(O(N/\log N)\) on \([N,2N]\) and \(o(N)\) on prefixes. [Phase 60 crossing analysis](../phase60/w1-e-direct-pie-astra.md#1-same-row-signed-comparison)

The signed BBP sum is bounded above by \((8+|h|)A_h(s,t)\), giving
\[
  (8+|h|)A_h(s,t)\ \ge\ 15\sum_{j=s}^{t-1}|e_j-h/15|+|z_s|-|z_t|+C_w. \tag{7}
\]
There is a reverse order bound from the forward tail of the recurrence. Iterating \(z_j=B^{-1}(g_{j+1}-h+z_{j+1})\) and summing geometric weights gives \(15\sum_{j=s}^{t-1}|z_j|\le\sum_{n=s+1}^t|g_n-h|+|z_t|\). The true sum is at most \((8+|h|)(A_h(s,t)+\sum_{n=s+1}^t(\chi_n+\chi_{n-1}))\). Hence a positive upper limit of the unsigned phase mean for \(h=0\) is equivalent to the binary target. For hexadecimal use the minimum of the fifteen means on the same prefixes. Equations (5)–(7) also give sufficient conditions along proportional windows \((s,t]\) with \(t-s\gg t\). An unweighted centered signed sum admits cancellation. The relative bounded-weight statistic (6) is \(o(N)\) on prefixes for *all* choices of weights. Before rounding, (3) gives \(\sum_n|B^nT_n-H_n|<\infty\), so bounded weighted sums of raw differences or their lag-one defects are bounded as well. The extensive estimate requires the absolute Machin phase in (5), or another origin-dependent observable with a linear-size estimate.

For exact ordinary decoding put \(k_n=1_{e_n<0}\). Then
\[
 u_n=g_n-k_n+16k_{n-1}=d_n-(k_n-\chi_n)+16(k_{n-1}-\chi_{n-1}). \tag{8}
\]
This identity uses the unwrapped signed increments. On the successor of a crossing, \(k_j=1,k_{j+1}=0\) so \(u_{j+1}=8\). Infinitely many literal crossings would force hexadecimal 8 and aligned base-four digits 2 and 0 to recur. Neither (3) nor (6) forces infinitely many crossings. In general the base-four digits at the one-based positions \(2n-1,2n\) are \(\lfloor u_n/4\rfloor,u_n\bmod4\).

An alternative certificate uses exact modular windows with clearance. Set \(v_n=(A_n\bmod16E_n)/E_n\) and \(w'_n=(B^nT_n)\bmod16\), with both representatives in \([0,16)\). For a fixed ordinary hexadecimal digit \(u\), the simultaneous conditions
\[
  u\le v_n,\quad v_n+\beta_n\le u+1,\qquad
  u\le w'_n,\quad w'_n+\sigma_n\le u+1 \tag{9}
\]
force \(u_n=u\). Either cleared interval alone suffices. The tails are strictly less than their upper bounds, so equality at the right bound is allowed. For a prescribed base-four digit \(a\), one can require (9) on an unbounded set for any \(u\) with \(\lfloor u/4\rfloor=a\) or \(u\equiv a\pmod4\). Equation (3) compares the rational heads across an error of order \(n^{-2}\) and does not place either one in a selected cell. This is the missing congruence-and-clearance input for this route.

## 5. The same BA-278 family satisfies all two-sided bounds

**Paper proof.** The claim holds almost surely for the original independent choices in BA-278, subject to the same shell rule with any of its admissible functions \(G(N)\to\infty\). Here is a direct proof on \(y_8\), avoiding any transfer across an affine translation of the numerator. The argument also works in a fixed integer base \(b\ge3\) with any two distinct digits \(a,d\). Use default digit \(a\), and place exactly one \(d\) in the middle half of each cell. Take integer part 3. Shell \([2^j,2^{j+1})\) is divided into \(k_j\) nearly equal cells, with \(k_j\to\infty\) and \(k_j\le j\) as in BA-278. The choice in each cell is uniform and independent. Take \(b=16,a=0,d=8\) to get exactly \(y_8\). [Phase 60 shell rule and splice](../phase60/w2-ex-pi-ae-astra.md#4-one-sparse-origin-satisfying-all-the-hypotheses)

Fix \(P,D\), \(0<\varepsilon<1\) and \(b^n\le q<b^{n+1}\). A bad approximation has \(|x-p/q|\le s_P(|p|)s_D(q)q^{-2-\varepsilon}\le |p/q|q^{-\varepsilon}\). Thus eventually \(|p|\le8q\), since \(3\le x\le4\). Group pairs by \((p_*,q_*)=(s_P(|p|),s_D(q))\). There are \(O_{P,D}((n+1)^{|P|+|D|})\) groups in the shell, with the factors in a group held fixed. For \(H=p_*q_*\), two distinct rational values in the group have separation at least \(r=H b^{-2n-2}\), by divisibility of the cross determinant by \(H\). This argument also covers unreduced pairs and overlapping sets. Each bad interval has radius at most \(\delta=Hb^{-(2+\varepsilon)n}=r b^{2-\varepsilon n}\). This grouping is the one used in Yu’s proof of Theorem 1.6. [Yu, §6.4](https://arxiv.org/html/2612.11441v1#S6.SS4)

For the group let \(m\) be the larger of \(\lfloor\varepsilon n/8\rfloor\) and the least nonnegative integer \(j\) with \(b^{-j}\le r/4\). Set \(M=m+\lfloor\varepsilon n/4\rfloor\). Since \(1\le H\le8 b^{2n+2}\), one has \(-\log_b r\in[-\log_b8,2n+2]\). Consequently \(M\le-\log_b r+3\varepsilon n/8+O_b(1)\) uniformly in the group. In particular \(2\delta<b^{-M}\) for all large \(n\). The window \((m,M]\) has length \(\gg_\varepsilon n\) and sits in positions comparable to \(n\). It meets only boundedly many dyadic shells, of which some intersection has length \(\gg_{b,\varepsilon}n\). The largest cell there has length \(o(n)\) since \(k_j\to\infty\), and each choice set has size at least \(\sqrt n\) eventually since \(k_j\le j\). The number \(k(n,H)\) of complete free cells in the window tends to infinity uniformly in the group.

Condition on all cells outside this selection. The possible values occupy an interval of length at most \(|d-a|b^{-m}/(b-1)\le r/4\). Distinct choice vectors have separation at least \(b^{-M}\), by uniqueness of finite radix words and their grid. After enlargement by \(\delta\) at both ends the coarse interval has length \(<r\), so at most one distinct rational center can visit it. Its fine interval of diameter \(2\delta\) allows at most one choice vector. Thus each group’s bad probability is bounded by \(n^{-k(n,H)/2}\), uniformly in the conditional values. Summing over the polynomially many groups and then over \(n\) is finite. Borel–Cantelli and the countable intersection over supports and rational positive exponents establish the strict inequalities simultaneously, for unreduced presentations too. The measure has no atoms since the number of independent choices of size at least two is infinite. Transcendental choices remain, and the same full-measure conclusion holds in each positive-probability finite cylinder of the shell construction.

For this one \(y_8\), empty supports give \(\mu(y_8)=2\) by Dirichlet, and taking the denominator support to include the fixed smooth primes gives the entire v3 smooth family. The Phase 60 all-radix and proportional-window deductions therefore apply to the same real. The BA-278 splice, including the grid variant in §3, gives eventual pairs \((0,0),(0,1),(8,-8)\), with all nonzero pairs confined to spike positions and their predecessors. Its discrepancy tends to 1 in bases 2 and 16. For the general two-digit model the frequency of the default digit tends to 1, and all other shifts except \(O((\log N)^3)\) through \(N\) have their next \(\lceil\log_b N\rceil\) digits equal to that digit. The phases of those shifts occupy one interval of length at most \(1/N\), giving \(1-D_N=O((\log N)^3/N)\). Given any *prescribed* digit in any fixed base \(b>2\), choose the other two digits for the construction, which then omits the prescribed one entirely. This general variant is a barrier to an implication from two-sided inequalities alone. The specific \(y_8\) additionally meets the BA-278 crossing and splice constraints. Neither variant is a counterexample to an argument requiring literal absolute Machin tail clearance.

## 6. Finite certificate and Wave II handoff

**Finite certificate.** The [standalone verifier](../../scripts/phase61_w1_c_pi_sol.py) uses integers and `Fraction` throughout, and audits its own AST for inexact literals and constructors, true division including the augmented form, and `assert`. Ten rejection fixtures exercise that audit. It independently constructs unadjusted Machin partial sums and BBP rational heads. A higher precision Machin interval certifies the signs used by the weighted formula. The weighted identities themselves are checked at a rational point of that interval with the same signs, and hold symbolically throughout the certified cells. It tests literal rows 1–192 and the window endpoints of crossing pairs on the BA-278 cylinder with fixed spikes at 26, 48, 96, 192, 384, and 768. It replays the packet construction both with the original grid and with the factor-16 grid, using the entire cylinder for the rounding and veto checks. The final-carry identities, prime-part bookkeeping on repeated signed words of lag at most eight, and grouped rational spacings are exact finite measurements.

All 192 literal rows pass (9) for their computed digit. There are 8,486 prime incidences in the two raw BBP bands and 8,184 checked in the Machin–BBP gap, restricting the gap check to rows 32–192 and primes other than 5 and 239. The original grid has the stated signed support on edges 25–192. The factor-16 grid has three transient departures from that support, on edges 79–81. All 169 raw congruences and all 169 absolute Machin vetoes pass on rows 24–192 for the factor-16 grid. The verifier checks 150 literal and 135 control window-symbol pairs in (5)–(7), 85 literal and 9,574 control periodic residuals, and 21,396 adjacent rational spacings within the chosen prime-part groups.

Run from the repository root.

~~~sh
python -I -B scripts/phase61_w1_c_pi_sol.py
python -I -B -O scripts/phase61_w1_c_pi_sol.py
~~~

Hail Linux CPython 3.14.4 ran both modes with identical source bytes via an anonymous memory file. Both exited 0 and emitted byte-identical stdout and empty stderr.

- Source, 13,170 bytes, SHA-256 `beff2678b828c3370eb6b7e701b8ab243c554f0ec318f0e5a1fd961034d526e4`.
- Stdout, 379 bytes, SHA-256 `abbab5dd0a1973713830dd2c3efbaffa17c6d0cf886fef160ef4115c2a1cead3`.
- Stderr, zero bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

**Wave II handoff for W1-H.** For an unbounded family of proportional windows, certify a lower bound \(\sum_{j=s}^{t-1}|e_j-h/15|\ge\eta(t-s)\) with fixed \(\eta>0\), for \(h=0\) or simultaneously for all fifteen candidates. Equation (7) then gives the corresponding positive-density target and already accounts for the endpoints and crossing correction. For the digit route, certify (9) for a fixed decoded symbol on an unbounded row family, or force infinitely many oriented crossings for the specific digit conclusion after (8). For a proposed repeated-block proof, report \((i,h,L,p,Q,G)\), both prime parts before and after reduction, and the residual \(M a_t-T_t\) from (1). A bound that only excludes long exact repeats also holds for the strengthened BA-278 control. A finite search can test the proposed inputs, including the two independent modular windows, the orientation of crossing pairs, and the exact valuation savings. It cannot certify an unbounded family by replaying larger prefixes.

**Open.** No linear-size lower bound, unbounded literal clearance family for a prescribed digit, or literal infinite crossing argument is established. The deductions in this note received author self-review. Yu’s theorem is used as unrefereed External input. Cross-model review is not independent human peer review.
