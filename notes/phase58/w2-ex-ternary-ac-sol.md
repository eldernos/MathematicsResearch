# Phase 58 Wave II · Ternary pair columns and exact Pell windows

Base `cfe6a7ed4c0e967e710e0cd3be28db5c11006695`. Digits are greedy fractional trits, indexed from 1. Write \(R_m=\sum_{i+j=m}a_i a_j\) for the **unreduced, ordered** convolution coefficient of Track C, and \(\rho_m(x)=(\lfloor3^m x\rfloor^2\bmod 3^m)/3^m\) for the **raw residue** of Tracks A1 and A2. Both were denoted by \(r_m\) in their respective notes. Write \(P_E(t)=\#\{(i,j)\in E^2:i+j\le t\}\) for the ordered support count and \(A_E(t)=\#(E\cap[1,t])\). The final equality in a sum over \((u,v]\) always uses cuts \(u+1,\ldots,v\).

- **Conditional.** Under eventual omission of 1, the exact phase-dependent coefficient for the positive-carry calculation is \(1,2,3\) or \(4\), with the closest possible carry representatives attaining each value. The uniform coefficient furnished by this calculation is \(1\). An even norm class for the tail improves it to \(2\), and additional modulo-eight information gives the stated phase premiums. Omission of 2 gives coefficient \(2\) for the support of 1. Omission of 0 gives coefficient \(1\) for the support of 2, while the original nonzero support is cofinite.
- **Paper proof.** The wide and narrow \(\sqrt5\) square-residue tests have empty intersection at one cut, including their sharpened versions. An exact one-sided rational budget certifies either test individually, the two at distinct cuts, or simultaneous tests in different fields. The exact Pell threshold needs one integer comparison after ternary denominator cancellation.
- **Open.** `OB-02` concerns **every** trit of \(\sqrt2\). A cofinal early visit by the specified \(\sqrt2\) Pell seed to a full-alphabet window suffices. The complete-period obstruction and the finite convergent hits leave this visit statement open.

[Track A1](w1-a1-ternary-union-sol.md) · [Track A2](w1-a2-pell-convergents-astra.md) · [Track C](w1-c-allradix-quad-sol.md) · [Hail finite census](w1-hail-engine-sol.md#pell-window-ternary-criterion)

## 1. Original cut, exact transport and the floor condition

**Paper proof.** Put \(y=\{x\}\), where \(x\) is one of \(\sqrt5,\sqrt2,\sqrt8,\varphi\). Use \(y^2+B_0 y=C_0\) with \((B_0,C_0)\) equal to \((4,1),(2,1),(4,4),(1,1)\), respectively. Let \(h=3^m\), \(p=\lfloor hy\rfloor\), \(u_m=hy-p\), and \(D_m=C_0h^2-B_0ph-p^2\). For \(x=\sqrt d\), this is exactly \(d h^2-\lfloor h\sqrt d\rfloor^2\). Let \(S_m\) be the real mass past column \(m\) of the square of the first \(m\) trits, scaled by \(h\). In particular

\[
hS_m=\sum_{k=m+1}^{2m}3^{2m-k}\!\sum_{\substack{i+j=k\\1\le i,j\le m}}a_ia_j .
\]

Direct expansion of \(p^2\) and Track C's recurrence give

\[
T_m=3T_{m-1}-R_m-B_0a_m,
\qquad hT_m=D_m+hS_m,
\qquad \rho_m(x)=\{S_m\}=\{-D_m/h\} .
\tag{1}
\]

The identities hold on a formal prefix with \(T_0=C_0\). For the genuine prefix, \(0<D_m<B_0h+2p+1\), and \(D_m/h=(B_0+2y)u_m-u_m^2/h\). The strict floor bound follows by evaluating the increasing polynomial at the two adjacent prefixes. Also \(1\le T_m\le 2A_{\{a_i\ne0\}}(m)+3+B_0\) by Track C's tail sum.

**Conditional.** Suppose \(a_j\in\{0,2\}\) after \(M\). For every \(m>2M\), an off-diagonal pair with both entries late contributes 0 or 8 after doubling. An early–late off-diagonal pair contributes \(2a_i a_j\in4\mathbb Z\), even if the early trit is 1. A diagonal is late and contributes 0 or 4. Hence \(4\mid R_m\) with zero exceptions for \(m>2M\), and \(4\mid hS_m\) for \(m\ge 2M\) by the identical argument in each retained future column. The original-cut phase satisfies \(hT_m\equiv D_m\pmod4\) there. In particular

\[
T_m\equiv T_{m-1}\pmod2,\qquad
T_m\equiv3T_{m-1}-2B_0(a_m/2)\pmod4\qquad(m>2M).
\]

For even \(B_0\), even carries stay even and are at least 2. Odd carries alternate between classes 1 and 3, so the lower representatives 1 and 3 have mean 2 and consecutive carries cannot both be 1. The class 3 occupies \(\lfloor L/2\rfloor\) or \(\lceil L/2\rceil\) cuts of every length-\(L\) interval. For \(\varphi\), trit 0 has the same transport and trit 2 adds 2 modulo 4. On an odd trajectory a 2 repeats the previous class, and on an even trajectory it swaps 0 and 2. The odd carry therefore need not alternate across a 2. On an empty column **with \(a_m=0\)**, \(T_m=3T_{m-1}\). When the preceding carry is in class 3 this is at least 9. With a nonzero \(a_m\) the linear subtraction remains.

## 2. Exact coefficients for all three single-trit omissions

**Conditional.** Delete exactly \(M\) trits. Write \(v=\{3^M y\}\) and \(p_M=\lfloor3^M y\rfloor\). Its polynomial is \(v^2+B_M v=C_M\) with \(B_M=B_0 3^M+2p_M>0\) and \(C_M=D_M\). This shift removes early–late corrections exactly. On translating a late pair interval back to the original indices, add \(2M\) to both endpoints. For intervals meeting the initial \(2M\) columns, the clipping cost in the length is at most \(2M\). Any original pairs incident to early positions number at most \(2M(A_E(N)+1)\), and the target trit counts differ by at most \(M\).

Set \(v=2z\) under omission of 1, \(v=z\) under omission of 2, and \(v=1/2+z\) under omission of 0. In all three cases the trits \(b_j\) of \(z\) are bits. Their ones correspond to trit 2, 1, and 2 of \(v\), respectively. In the last case subtracting 1 from each trit of \(v\) subtracts a series of sum \(1/2\). Irrationality ensures the resulting series are the greedy expansions. Write \(w z^2+Lz=J\). The respective triples \((w,L,J)\) are

\[
(4,2B_M,C_M),\qquad (1,B_M,C_M),\qquad
(4,4(B_M+1),4C_M-2B_M-1).
\]

All coefficients are integral and \(L>0\). Let \(E=\{j:b_j=1\}\) and \(p_j=P_E(j)-P_E(j-1)\). The carry \(U_0=J\), \(U_j=3U_{j-1}-wp_j-Lb_j\) is positive from its tail representation. The same tail gives the upper bound \(U_j\le w(A_E(j)/2+3/4)+L/2\), using \(p_{j+k}\le A_E(j)+k\). Define \(g_j=3^jU_j\bmod2w\) with least nonnegative representatives. On an edge with \(b_j=0\) and no diagonal, \(p_j\) is even and \(g_j=g_{j-1}\). Through \(N\) there are at most \(2A_E(N)\) exceptional edges. For \(g\) modulo \(2w\) let \(\ell(g)\) be its least **positive** representative and put

\[
\kappa_w(g)=\frac{\ell(g)+\ell(3g)}w .
\]

On any run of fixed phase \(g\), the representatives of \(U_j\) are alternately \(\ell(g)\) and \(\ell(3g)\) because \(3^2\equiv1\pmod{2w}\). On a run of odd length the one-cut deficit in \(2\sum U_j/w\) relative to the mean is bounded by 2. Summing over the at most \(1+2A_E(N)\) runs inside an interval, and using the endpoint identity

\[
w(P_E(v)-P_E(u))=2\sum_{u<j\le v}U_j+3(U_u-U_v)-L\sum_{u<j\le v}b_j,
\]

gives, with \(u,v\) here integer endpoints in the shifted index,

\[
P_E(v)-P_E(u)\ \ge\ \sum_{u<j\le v}\kappa_w(g_j)-(6+2L/w)(A_E(N)+1).
\tag{2}
\]

Indeed the run losses cost at most \(2+4A_E(N)\), and the endpoint and linear terms cost at most \(3A_E(N)/2+9/4+(L/w)(3/2+A_E(N))\). This leaves an error uniform over all intervals, including singletons and empty intervals.

- **Omission of 1.** For \(g=0,1,2,3,4,5,6,7\), the exact coefficients are \(4,1,2,1,2,3,2,3\). If \(B_0\) is even then \(B_M\) is even and \(g_j\equiv C_M\pmod4\) at every shifted cut. Thus \(C_M\) even gives a uniform coefficient \(2\), and coefficient \(4\) on phase 0. In terms of the original full prefix \(\lfloor3^M x\rfloor\), the even-norm condition is an **odd** prefix for \(\sqrt5\), an **even** prefix for \(\sqrt2\), and an **even** prefix for \(\sqrt8\). Even \(C_M\) suffices for coefficient \(2\) also for \(\varphi\) because parity survives every edge. Odd \(C_M\) gives the coefficient \(1\) plus a premium of 2 per cut with phase 5 or 7. An interval-uniform positive lower bound for the share of those cuts, up to \(O(A_E(N)+1)\), would improve the odd-class coefficient.
- **Omission of 2.** Each late pair product is exactly the indicator of two 1s. For \(w=1\), even and odd phases give coefficients 4 and 2. The uniform coefficient is \(2\) for trit 1. Multiplying the unconditional coefficient by four would miss the changes in occupancy and the carry optimization caused by reducing the possible column weights. Each even carry adds 2 to the right side of (2) in this case.
- **Omission of 0.** The original nonzero support is cofinite, with column counts at least \(\max(0,m-1-2M)\). For the informative count of trit 2, the shifted bit polynomial above has odd \(J\), and its phase stays odd. Equation (2) gives a uniform coefficient \(1\), with the same odd-class premium as for omission of 1. Both late trits occur infinitely often in each of these cases because an eventually constant expansion is rational.

The premium can be evaluated directly from the shifted trits. For all three transforms,

\[
g_j-g_{j-1}\equiv-3^j\bigl(Lb_j+w\mathbf 1_{2\mid j}b_{j/2}\bigr)\pmod{2w},
\]

where the diagonal term is defined to be zero at odd \(j\). For omission of 1 with even \(B_M\), this toggles the modulo-eight phase by 4 at a diagonal and also at a 2 when \(B_M\equiv2\pmod4\). The two toggles cancel when both occur on the same cut. This gives an exact test for the premium intervals from the 2 positions and their doubles. The modular transport alone imposes no minimum fraction of cuts spent in either member of the resulting pair of phases.

For any uniform coefficient \(K\) in (2), the corresponding single-trit count \(C_e(N)\) satisfies \(\liminf C_e(N)/\sqrt N\ge\sqrt K\) and \(\limsup C_e(N)/\sqrt N\ge2\sqrt{K/\pi}\). The Track C all-interval transfer strengthens the liminf to \(\sqrt{\beta_2K}>\sqrt{585561K/500000}\) using its cited 435-leaf certificate. In particular under omission of 1 the count is \(C_2\), with \(K=1\) in general and \(K=2\) in the even-norm branch. These are lower bounds on the square-root scale, compatible with \(C_2(N)\le N\). [Track C count transfers](w1-c-allradix-quad-sol.md#3-prefix-limits-explicit-examples-and-the-two-orientations)

### Optimality of the carry calculation and its scope

**Paper proof.** The minima on any recurring regular phase are \(a=\ell(g)\), \(b=\ell(3g)\). The abstract trajectory \(a,b,a,b,\ldots\) has legal nonnegative even columns \((3a-b)/w,(3b-a)/w\). Divisibility follows from the residues, and nonnegativity follows because \(b\) is the smallest positive representative of \(3a\), and conversely. Its mean ordered column count is exactly \(\kappa_w(g)\). In particular the \(w=4\) low trajectory \(1,3,1,3,\ldots\) has ordered column counts \(0,2,0,2,\ldots\). Both the parity mean and the empty-column charge are attained. A choice of a larger constant for the odd class needs more than this local calculation.

There is even an exact-floor realization of arbitrarily long low runs in **varying** monic quadratics. For an integer \(k\ge2\), place trit 2 on \(\{2,4,\ldots,2k\}\cup\{6k\}\), use zeros elsewhere through \(8k\), and take the cut \(m=6k\). Write \(h=3^{6k}\), \(p\) for this prefix numerator and \(H\) for the integer head of the scaled prefix square before adding \(S_m\). At this cut

\[
S_m=8\sum_{j=1}^k3^{-2j}+4/h=1-3^{-2k}+4/h<1.
\]

Since \(p\equiv2\pmod3\), choose a positive integer \(B\) with \(Bp+H\equiv-1\pmod h\). Set \(C=(1+Bp+H)/h\). Evaluating \(X^2+BX-C\) at \(p/h\) gives \(-(1-S_m)/h\). Its positive root lies strictly between \(p/h\) and \((p+3^{-2k})/h\), by monotonicity and \(0<1-S_m<3^{-2k}\le B3^{-2k}\). It lies in \((0,1)\) and is irrational by the rational root test. Its trits are therefore the prescribed prefix followed by the \(2k\) specified zeros, with exact floor brackets at all those cuts. The only pairs in \((6k,8k]\) join \(6k\) to \(2,4,\ldots,2k\). The genuine carry starts at 1 and alternates 3 and 1 on that interval. The polynomial and the number of earlier nonzeros depend on \(k\). This establishes local sharpness with exact floors and leaves open a stronger interval coefficient with a fixed-root error term under eventual omission.

### Coupling the high-residue cuts to the carry

**Conditional.** For \(\sqrt5\), A1 implies \(1/2<\rho_m<521/750\) at every sufficiently late cut with \(a_{m+3}=2\) under omission of 1. The implication uses the next two outer trits and therefore depends on avoidance. Combining with (1), if \(\rho_m>0\) then \(D_m/h=j-\rho_m\) and \(S_m=T_m-j+\rho_m\) with \(1\le j\le T_m\). Thus \(T_m=1\) is compatible with the high band when \(j=1\). For example the genuine cut \(m=6\) has \(T_6=1\), \(\rho_6=424/729\), the next word `002`, and the strict floor bracket. This is an individual cut. The charging argument from \(a_{m+3}=2\) marks at most \(C_2(N+3)\) cuts through \(N\). Any bounded carry bonus specifically at those marked cuts enters the same error term as the nonzero trits. The high-band visits guaranteed by A1 count distinct cuts at least at the conditional \(C_2\) scale, while cofinal visits to either *forcing* band remain open. [A1 high-band implication and norm separation](w1-a1-ternary-union-sol.md#1-forcing-endpoints-and-exact-nonvanishing)

## 3. A1 + A2 · Exact rational budgets at a common cut

**Paper proof.** For \(\sqrt5\), the wide forcing band \([4/81,1/2]\) and narrow band \([0,1/20000]\) are disjoint. The sharp joint-alphabet radius \(\Delta_5=1-\sqrt{20}(356482/3^{13})\) is also less than \(4/81\) by squaring. For \(m\ge12\) the two sharper A1 cylinder bands have separating endpoints \(e_h(8/9)\) and \(1-163\sqrt{20}/729+(163/729)^2/h\), with \(e_h(u)=(9/2-\sqrt{20})u+u^2/h\). The first exceeds \(1/50\) and the second is less than \(1/1000\), using \(4472/1000<\sqrt{20}<4473/1000\). The interval \((1/2,521/750)\) is disjoint from both narrow tests as well. Thus the set of approximation errors that certifies both raw bands for one \(\sqrt5\) at one cut is empty. The wide band forces trit 1 in the next two places of \(\sqrt5\). The narrow band forces the full alphabet within 6 places in \(\sqrt5\) and 13 in \(\varphi\). For \(\sqrt2\) the narrow band forces the full alphabet within 6 places in \(\sqrt2\) and 3 in \(\sqrt8\). The Hail record includes a \(\sqrt2\) wide-band cut at 6 whose next trits are `22`. [A1 endpoints](w1-a1-ternary-union-sol.md#1-forcing-endpoints-and-exact-nonvanishing) · [A2 exact joint-alphabet thresholds](w1-a2-pell-convergents-astra.md#a-single-small-residue-forces-the-full-alphabet-in-two-numbers) · [Hail census and false positive](w1-hail-engine-sol.md#pell-window-ternary-criterion)

Fix \(d=2\) or 5. Use \((\lfloor\sqrt d\rfloor+\sqrt d)^s=p_s+Q_s\sqrt d\) for \(s\ge1\), and set \(q=p_s/Q_s\), \(\sigma=(-1)^{s+1}\), \(h=3^m\). Then \(\sqrt d=q+\sigma e_s\), with \(e_s=1/[Q_s(p_s+\sqrt d\,Q_s)]>0\). Let \(P=\lfloor hq\rfloor\), \(k=h p_s-Q_s P\), and set \(b=Q_s-k\) for \(\sigma=+1\), \(b=k\) for \(\sigma=-1\). The exact directional tolerance for locking the single prefix \(P\) is

\[
e_s<\frac b{Q_s h}
\quad\Longleftrightarrow\quad
h^2<2h p_s b+\sigma b^2 .
\tag{3}
\]

The tolerance is the exact rational distance to the first cut boundary in the known direction. The inequality comes from squaring the endpoint \((h p_s+\sigma b)/(Q_s h)\) and using \(p_s^2-dQ_s^2=-\sigma\). The endpoint is nonnegative and rational, so equality with \(\sqrt d\) is impossible. In the negative direction with \(k=0\), the zero budget correctly says that the floor drops. The exact floor test \(0<d h^2-P^2<2P+1\) is equivalent to (3), since the opposite boundary already lies on the required side of \(q\).

For cancellation, let \(v_s=v_3(Q_s)\), \(g=\min(m,v_s)\), \(Q'=Q_s/3^g\), \(H=3^{m-g}\), and \(k'=H p_s\bmod Q'\). Put \(b'=Q'-k'\) or \(k'\) according to the sign. The exact integer threshold is \(H^2<2Hp_s b'+\sigma b'^2\). At and after saturation \(Q'=R_s=Q_s/3^{v_s}\) and \(k'=3^{m-v_s}p_s\bmod R_s\). Before saturation the same formula has \(H=1\). Track A2 computes \(v_s=0\) if \(4\nmid s\), and \(v_s=v_3(s)+2\) for \(d=5\) or \(v_3(s)+1\) for \(d=2\) otherwise. In the conventional window with rational \(\epsilon=j/k_0\in(0,2)\), the exact admissibility inequality is \(3^{k_0 m}\le Q_s^{2k_0-j}\). It is optional for the exact test (3). For any fixed rational interior margin \(\delta\) in the phase \(\{hq\}\), the conventional window guarantees \(h e_s<\delta\) as soon as \(Q_s^j(2\lfloor\sqrt d\rfloor\delta)^{k_0}\ge1\). This follows from \(p_s/Q_s\ge\lfloor\sqrt d\rfloor\) and the exact signed error. [A2 norm and valuation](w1-a2-pell-convergents-astra.md#1-the-exact-rational-phase)

The rational prefix test may be made maximal for any specified digit or residue predicate at the cut. On the grid with denominator \(h\), accept the integer cell \(P\) exactly when \((P^2\bmod h)/h\) belongs to the target. For the sharp A2 target use \(t_5=356482/3^{13}\), \(t_2=257/729\), and the equivalent rational test \((1-\rho)^2\ge4d t_d^2\), since \(0\le\rho<1\). To combine with direct word tests, refine to a grid of denominator \(G=3^{m+13}\) for \((\sqrt5,\varphi)\), or \(G=2\cdot3^{m+6}\) for \((\sqrt2,\sqrt8)\). All relevant boundaries belong to these grids because \(2\varphi=\sqrt5+1\) and \(\sqrt8=2\sqrt2\). The residue is still tested on the original coarser floor. Use the union for alternative predicates and the intersection for joint predicates. Consecutive accepted cells form an interval. For any specified interval \([L/G,U/G]\) with rational endpoints, the exact set of admissible positive errors is

\[
\begin{cases}
(L/G-q,\ U/G-q)\cap(0,\infty),&\sigma=+1,\\
(q-U/G,\ q-L/G)\cap(0,\infty),&\sigma=-1 .
\end{cases}
\tag{4}
\]

The actual irrational value avoids both endpoints. When the one-sided germ of \(q\) is accepted, the maximal rational budget is its distance to the first rejected cell in that direction. At an outgoing endpoint \(t/G\) the exact comparison is \(G^2<2Gp_s b_G+\sigma b_G^2\), where \(b_G=|Q_s t-Gp_s|\). If \(q\) is outside an accepted component, check both endpoints of (4), comparing squares with \(d\) for the entry as well as the exit. This also gives exact certificates for a narrow and a wide hit at two different cuts of one convergent: the signed error \(e_s\) must belong to both intervals (4), so in the budget case take the smaller exit distance. For a common cut with a narrow test in field 2 and a wide test in field 5, use the two exact errors and two respective intervals. These rational tests retain the floor, including the parity lift in the golden-ratio case, without replacing it by a bound on circular distance.

**Finite certificate.** The \(\sqrt5\) convergent at \(s=16500\) meets the narrow band at cut \(32415\) and the wide band at both neighboring cuts \(32414,32416\), with the same signed approximation and all three prefix locks. For the common cuts \(m=128,1286\), using \(s=m\) in each field, the \(\sqrt2\) narrow and \(\sqrt5\) wide predicates both hold with their respective prefix locks. These witnesses are post-saturation and satisfy \(3^{2m}\le Q_s^3\) in each use.

## 4. Exact early visits sufficient for `OB-02`

**Open.** A sufficient visit theorem is as follows. For any fixed rational \(0<\epsilon<2\), find pairs \((s,m)\) with unbounded \(m\), \(m\ge\max(12,v_3(Q_s))\), and \(3^m\le Q_s^{2-\epsilon}\) in field 2. Use the actual Pell numerator. Require that its error pass (4) for some component of the sharp narrow predicate or the direct full-alphabet predicate in the next six trits of \(\sqrt2\). The single-prefix version requires (3) and \((1-\rho)^2\ge8(257/729)^2\) with \(\rho=(\lfloor 3^m p_s/Q_s\rfloor^2\bmod3^m)/3^m\). Its consequence is simultaneous full-alphabet hits in \(\sqrt2\) and \(\sqrt8\). The exact union test also accepts direct full-alphabet words beyond the residue targets. Alternatively, cofinal visits for each of the three separate trit predicates suffice, using different cuts as needed. A middle trit in \(\sqrt2\) alone would only close the corresponding part of the benchmark. Cofinal middle trits in both \(\sqrt2\) and \(\sqrt8\) suffice by the existing doubling theorem. [Benchmark `OB-02`](../../docs/benchmarks/occurrence-benchmarks.toml#L35) · [Doubling theorem](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L213)

One explicit seed test uses two rational intervals. For \(m\ge12\), take \(\delta=1/100000\) in the actual tail phase and the two complete seven-trit cylinders with integer values \(772,1545\) on the grid \(3^7=2187\). Their \(\delta\)-enlargements lie in the first and second branches of \([0,1/350]\) for \(\sqrt2\), respectively. For a cylinder \([l_0,t_0]\), check \(8(l_0-\delta)^2>(j-1/350+(l_0-\delta)^2/3^{12})^2\) and \(8(t_0+\delta)^2<j^2\) on branch \(j=1,2\). Thus it suffices to prove cofinal visits by \(k'/R_s\) into these cylinders with \(h e_s\le\delta\). The conventional window with the exact rational size cutoff above is one way to meet the error threshold. On a block with \(H_0\) consecutive post-saturation cuts starting at \(v_s+i\), the number of unit seeds missing both cylinders is at most

\[
2R_s(2185/2187)^b,\qquad b=\min(\lfloor H_0/7\rfloor,\lfloor\log_{2187} R_s\rfloor).
\]

Use nonoverlapping seven-trit blocks. The first \(b\) blocks have at most \(2185^b\) permitted strings, each containing at most \(2R_s/2187^b\) grid points. Multiplication by \(3^i\) permutes the unit seeds. The required new implication is to put the **specified** seed outside this cover on admissible windows whose starting cuts tend to infinity. At \(s=2k\), the seed before saturation is the signed CRT intersection \(p_{2k}\equiv-(-1)^k\pmod{2p_k}\), \(p_{2k}\equiv(-1)^k\pmod{2Q_k}\). In the test use its reduction modulo \(R_s\). Counting failures among other units gives a cover and leaves its membership for the particular seed open. In fact unit seed 1 at even \(s\) preserves the Pell square congruence and period, while its phases at exponents \(j\le(1-\rho)\log_3 R_s\) tend to zero for fixed \(0<\rho<1\) and miss both cylinders. [A2 seed controls and CRT](w1-a2-pell-convergents-astra.md#4-the-surviving-incomplete-orbit-problem)

**External input.** Corvaja–Zannier Proposition 2, (2.8), bounds the common divisor contribution of multiplicatively independent \(S\)-units. The accepted specialization \(U=(\lfloor\sqrt d\rfloor+\sqrt d)^{4s}\), \(V=3^t\) yields \(\max_{1\le t\le C s}\log\gcd(Q_s,3^t-1)=o(s)\) and \(\operatorname{ord}_{R_s}(3)/\log Q_s\to\infty\). Hence a complete period cannot fit in the early window. The order estimate controls repetition of the orbit, while the cylinder test is an inequality on its early least residues. [Corvaja–Zannier, Proposition 2](https://arxiv.org/pdf/math/0311030v2#page=7) · [A2 specialization](w1-a2-pell-convergents-astra.md#2-how-much-of-a-pell-modulus-can-have-a-short-period)

## 5. Avoiding controls and exact replay

**Paper proof.** `BA-258` places 2s at \(28\cdot 2^j\), so its support has only \(O(\log N)\) elements through \(N\) and \(P_E(N)=O((\log N)^2)\). It violates every positive linear pair bound with an \(O(A_E(N)+1)\) error. Its late pair divisibility is exact. When tested as a prefix for the four named roots, the finite control fails the Archimedean normalization and the carry upper bound from Track C. Its ability to hit the narrow raw band with an outer suffix illustrates the need to certify the genuine floor. [BA-258 construction](../phase56/w2-ex-ternary-norm-carry-sol.md#4-control-and-first-missing-implication)

**Paper proof.** `BA-262` has bounded gaps between successive 2s after its graft. For any interval \((u,v]\), take pairs entirely within \((u/2,v/2]\), allowing the diagonal. For some constants \(c>0\) and \(d\) depending on the gap and the initial graft, the interval lower bound is \((\max(0,c(v-u)-d))^2\). Thus it passes any fixed positive linear pair coefficient with a bounded loss. Its modular avoidance and dense pair counts can hold together after arbitrary genuine prefixes. [BA-262 construction](../phase57/w1-a1-ternary-language-sol.md#5-infinite-controls-after-arbitrarily-deep-genuine-prefixes)

**Finite certificate.** The standalone verifier uses integers and `Fraction`. It rejects nine AST mutations including inexact literals and constructors, true division and optimization-sensitive assertions. It verifies 6,912 early–late transports, all abstract two-cycles, four exact-floor low-cycle constructions, 12 finite prefixes in the three omission alphabets, and 360,552 aggregate interval checks on those two constructed families. It replays `BA-258` through 1,792 and the first 160 trits of the actual depth-20 `BA-262` graft in each of the four rows, using the Wave I Hail generator's 32-round setup. All four `BA-262` fixtures retain their old zero-start exclusions and fail the genuine norm bracket after the graft. The \(\sqrt5\) graft nevertheless has 46 wide-band outer continuations. The replay checks the rational narrow inverse branches, the two joint seven-trit cells, 19,746 floor-lock comparisons with independent radical floors on both sides of the conventional window, and 450 refined-grid comparisons. It reproduces five narrow witnesses and five selected wide witnesses. Hail separately recorded 4,346 certified wide-band pairs in its finite census. [Standalone verifier](../../scripts/phase58_w2_ex_ternary_ac_sol.py) · [Hail sealed census](manifests/p58-ternary-pell-results.json)

Windows AMD64, CPython 3.13.13. Both commands exited 0 with empty stderr and byte-identical 696-byte stdout with LF line endings. The source bytes matched before and after the replay.

```sh
python -I -B scripts/phase58_w2_ex_ternary_ac_sol.py
python -I -B -O scripts/phase58_w2_ex_ternary_ac_sol.py
```

- Script SHA-256 `7c3abc66f29ee5a63fa5ceadac88edddf449e898304410acc0a6cfa0cc506b59`
- Stdout SHA-256 `519b9cfaadf856f7ef59f855d7b54590aff11a695c1afad53265ca6e7750e784`

Self-review against the stated base and the accepted Wave I notes. The fixed-root strict improvement in the odd-norm branch and the cofinal specified-seed visit are **Open**. Nothing in the finite evidence establishes ternary recurrence of a prescribed trit for \(\sqrt2\). Cross-model review is not independent human peer review.
