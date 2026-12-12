# Positive ternary returns, reflected binary carries and Euler arrivals

**Paper proof.** Two positive branch-1 exits in the ternary expansion of \(\varphi\) impose an irrational rotation condition on the word between them. At cuts \(m,2m\), its integer value \(w\) must satisfy \(19/24<\{\sqrt5\,w\}<253/300\). This excludes a probability-one set of avoiding paths that pass all four proportional gcd tests and every fixed polynomial surface test. The remaining paths still pose a fixed-root recurrence problem. For reflected binary quadratics, an integer computed from old pair columns recovers the signed carry on isolated gaps. For Euler's number, the share of rejected **signed** double-exception tests on the actual greedy path is the arithmetic quantity that can improve the discrepancy coefficient.

**Finite certificate.** Of the 189 genuine odd-wide exits missing the original target on all four probes, 16 already force all three trits by the Wave I marked-exit test. A disjoint group of 13 does so in ten trits by the new positive-exit test. On the 4,655-start ternary Euler prefix, all 4,654 eligible signed edge tests reject a double exception, including edges outside the annuli. [Exact verifier](../../scripts/phase61_w2_ex_phiquad_bdh_astra.py)

**Paper proof (unified barrier, candidate BA-282/BA-283 material).** The following three statements specify the data retained by each method and the conclusion those data allow.

1. For either chosen ternary coordinate there is an irrational paired-floor model, extending any finite genuine prefix, in which that coordinate eventually omits 1. All four gcd bounds and both surface exclusions hold simultaneously on every compact proportional range. For omission in the first coordinate one can also prescribe the repeating modular data at the block boundaries described below and have positive branch-1 exits of density \(1/5\) in the phase model. The genuine-root inequality (2) distinguishes these models on separated returns.
2. An abstract binary support can have every fixed-modulus balance limit and uniform relative balance at \(M_i=\lfloor N_i^{1/4}/4\rfloor\) while its unweighted pair-gap bound is \(\Theta(N_i^{3/4})\) for every fixed gap parameter. This rules out the proposed \(o(N_i^{3/5})\) bound for that majorant. For the actual reflected roots the exact remaining test is the weighted sum \(G(N)\) in §3.
3. For each fixed radix and departure parameter in §4, a single real orbit can use the true Euler denominator labels and satisfy the Phase 60 spacing and waiting conditions while its exceptional share tends to 1. The \(17/224\) lower label density therefore gives no positive lower ordinary share. The remaining test on literal \(e\) requires a positive lower share of rejected signed edges.

**Open.** Cofinal ternary forcing in the genuine orbit, the opposite-orientation carry estimate at the Candidate P cuts, and a positive lower ordinary share for literal \(e\) over complete horizons remain open. The proposed barrier identifiers await phase integration.

## 1. What the 189 missed exits contain

Write \(Q_i=3^i,\ P_i=\lfloor Q_i\varphi\rfloor,\ S_i=\lfloor Q_i\sqrt5\rfloor,\ u_i=Q_i\varphi-P_i,\ c_i=\lfloor2u_i\rfloor\). The norm integers are \(F_i=Q_i^2+Q_iP_i-P_i^2,\ E_i=5Q_i^2-S_i^2\). Write \(R_i=P_i^2\bmod Q_i,\ T_i=S_i^2\bmod Q_i\) for least residues. The original target consists of \(R_i/Q_i\) in the open intervals with endpoints \((345,419),(669,709),(172,212)\) divided by 1,000, or \(T_i/Q_i\le1/20000\), or \(T_i/Q_i\in W=[4/81,1/2]\) with \(T_i\) even. An odd-wide source has \(T_i/Q_i\in W\) and \(T_i\) odd. Its branch is \(j=(E_i+T_i)/Q_i\). The successor letters L, H, E designate below \(W\), above \(W\), and even-wide. The sign records which side of the source cycle centre contains \(u_i\), with \(+\) below the centre. [Wave I exit classification and six surviving cylinders](w1-b-phi-ternary-astra.md)

**Finite certificate.** The checker reconstructs the two true floors by integer square roots and truncation. The 583 runs with source cuts 4 through 4,096 have maximum length eight. Their first target hits at offsets 1 through 4 number 212, 72, 62 and 48. All 12 signed exits occur. In the following census each pair gives total exits and four-probe misses at that source.

- Branch 1 gives 2E+ \(64/0\), 2L+ \(8/8\), 3H+ \(79/18\).
- Branch 2 gives 1H+ \(87/38\), 1L− \(6/6\), 2H− \(47/13\).
- Branch 3 gives 4H+ \(75/40\), 4L− \(7/2\), 5H− \(52/32\).
- Branch 4 gives 2L− \(5/0\), 3H− \(82/32\), 3E− \(71/0\).

Requiring the incoming odd-wide predecessor for 5H− leaves 16 marked sources among the 189. At cuts 738 and 741 two consecutive runs end in 1→3H+, with only outer trits between the two source cuts and every intervening cut outside the runs lying outside \(W\). This is the unique such adjacent pair in this census. Cut 738 misses all four probes. Cut 741 reaches the target at 744. Wave I separately realized every exit after a full incoming rotation, including those rarer than this 4,096-cut sample. [Genuine run packet](manifests/p61-phi-exits-results.json) · [Wave I long incoming witnesses](w1-b-phi-ternary-astra.md)

**Paper proof.** At any genuine \(i\ge4\), the positive exit 1→3H+ is equivalent to the single norm inequality

\[
                 \frac16 < \frac{F_i}{Q_i} < \frac5{24}.                    \tag{1}
\]

On branch 1 the outgoing trits and both carries are zero. Thus \(E_i=4F_i\) and \(E_{i+1}/Q_{i+1}=12F_i/Q_i\). Successor 3H means this last ratio lies strictly between 2 and \(5/2\). Conversely \(F_i/Q_i=\sqrt5\,u_i-u_i^2/Q_i\) is increasing in \(u_i\), and at \(u_i=1/10\) exceeds \(5/24\) for \(Q_i\ge81\). Hence (1) gives \(u_i<1/10\), the two zero trits in the two floor transports, and \(T_i/Q_i=1-4F_i/Q_i\in(1/6,1/3)\) with odd numerator. The successor is 3H and the source sign is positive.

**Finite certificate.** For \(i\ge12\) the verifier found 247 depth-ten ternary cylinders with disjoint interiors. Each starts with 1→3H+, misses the original target at all five offsets \(0,\ldots,4\), and contains every trit in its ten-digit word. The first cylinder is \([4402,4403]/59049\), with word 0020001001. The first genuine hit among the 13 is cut 453. To reproduce the certificate, enumerate integers \(0\le w\le\lfloor3^{10}/10\rfloor\) whose padded ternary word contains all trits. At offset \(i\le4\), transport the cylinder by tripling modulo one. Enclose \(t\sqrt5\,z-z^2/Q\) on its phase interval \([l,h]\) by
\([t\lambda_-l-h^2/3^{12+i},\,t\lambda_+h]\), where \(\lambda_-=\lfloor10^9\sqrt5\rfloor/10^9\) and \(\lambda_+=\lambda_-+10^{-9}\). Use \((t,z)=(1,u),(2,2u-c)\), retaining a single carry and a single ceiling on each interval. Subtraction from that ceiling encloses the raw residue. The parity of \(T\) is the parity of \(j-c\). The interval predicates in the verifier certify the full interiors, uniformly in the starting cut. Irrational genuine tails avoid the endpoints.

**Conditional.** Adjoin these cylinders to Wave I's three-cut target. They miss its old one-cut tests at offsets \(0,1,2\), and their offset 1 is high, so it cannot be the marked odd-wide source used by the additional Wave I test. The refined target therefore has phase length at least
\[
 \frac{579024}{10^6}+\frac4{6561}+\frac{247}{59049}
 =\frac{2154611761}{3690562500}>\frac{583816}{10^6}.
\]
The Wave I lower bound exceeded \(57.9633\%\). The refinement uses ten trits and exceeds \(58.3816\%\). **Cofinal genuine visits to this target suffice** for full ternary recurrence of \(\varphi\), equivalently for middle-trit recurrence in both \(\varphi\) and \(\sqrt5\). The lengths measure phase intervals. Cofinality for the named orbit remains the arithmetic hypothesis. [Three-cut estimate](w1-b-phi-ternary-astra.md) · [Exact ternary equivalence](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L247)

## 2. A restriction on the word between positive exits

**Paper proof.** Suppose \(4\le m<n\le2m\) are both 1→3H+ sources. Put \(B=3^{n-m},\ A=3^{2m-n},\ w=P_n-BP_m\), and let \(r\) be the least residue of \(P_m^2\) modulo \(A\). Then
\[
 \boxed{\quad \frac{19}{24}
 < \left\{\sqrt5\,w+\frac{r}{A}\right\}
 < \frac56+\frac{1}{100A} .\quad}                                           \tag{2}
\]
At \(n=2m\) one also has the exact rounding \(F_m=\lfloor\sqrt5\,w\rfloor+1\). Near doubling with \(2m-n=d\), the rational shift in (2) only needs the last \(d\) trits of \(P_m\).

Indeed \(B u_m=w+u_n,\ Q_m=AB,\ Q_n=AB^2\). Thus
\[
 t=\frac{F_m}{A}-\sqrt5\,w
 =\sqrt5\,u_n-\frac{u_m^2}{A}
 =\frac{F_n}{Q_n}+\frac{u_n^2}{Q_n}-\frac{u_m^2}{A}.
\]
The last difference is nonpositive because \(w\ge0\). By (1) and \(u_m<1/10\) this gives \(1/6-1/(100A)<t<5/24\). Finally \(F_m+r\equiv0\bmod A\), so the fractional part in (2) is \(1-t\). This is the ternary counterpart of retaining the reflected quadratic's discriminant in its old-pair identity. The two calculations use their own root and radix.

**Finite certificate.** Among the 79 positive sources in the run census, both endpoints occur at \(n=2m-d\), \(0\le d\le6\), just once, with \(d=6\). Separately, at \(m=5850,10452,12611\) the verifier checks (1) at \(m,2m\) and the exact integer rounding at each pair. A control at cuts 40 and 80 starts a 00202 block at each endpoint. The intervening word consists of 00202 and seven independently selectable five-trit blocks. Exactly 7 of its 128 words pass (2) and 121 fail. Both endpoint exits occur throughout this family in the phase model.

### Which constraints survive an avoiding tail?

**External input.** Phase 60 applies Schlickewei's \(p\)-adic Subspace Theorem at the real and 3-adic places to the genuine floors. For each \(0<\varepsilon<1/2\), uniformly on \(\varepsilon n\le n-m\le(1-\varepsilon)n\), all four earlier/later norm gcds are \(3^{o(n)}\). For \(X=P\) or \(S\), each nonzero rational polynomial in three variables vanishes at only finitely many \((X_n,3^n,X_n-3^{n-m}X_m)\) in that range. The prime-power approximation consequence also bounds uninterrupted genuine odd-wide runs by \(o(m)\) at start \(m\). [Phase 60 deductions with their hypotheses](../phase60/w2-ex-ternary-cd-sol.md) · [Evertse, Theorem 1.1 and prime-power example](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

**Finite certificate.** The 57 maximal middle-free segments of length at least eight supply 3,585 endpoint pairs with \(1/4\le(n-m)/n\le3/4\), and zero proportional pairs internal to any one segment. The four maximum gcds in the order \(FF,EE,FE,EF\) are 59,049, 14,580, 190,269 and 59,049. Before first joint floor disagreement, among 400 seeds per family the Fibonacci counts with an \(A\)-band or an even-wide visit, counted separately, are 387 and 395. For Pell they are 396 and 399. Reuse of a hit by distinct seeds is possible. The gcd counts are reproduced here. The seed counts come from the sealed Wave I packet. [Ternary packet and seal](search-runs.md#p61-phi-exits)

**Paper proof.** The two-cut polynomial transports themselves hold on all joint floors of \(x,2x-1\). With \(v=S_n-BS_m\),
\[
 v=2w+c_n-Bc_m,\qquad
 F_n=B^2F_m+B(Q_m-2P_m)w-w^2,\qquad
 E_n=B^2E_m-2BS_mv-v^2 .
\]
In particular \(F_n\equiv-w^2,\ E_n\equiv-v^2\bmod B\) cost an avoiding path nothing. In the BA-280 phase model let each block be \(a=02002\) or \(b=00202\), of base-three values 56 and 20. Each contains exactly one 002 token, starting at offset 2 or 0. By the Wave I interval calculation it supplies one positive branch-1 exit, with gaps \(3,5,7\) between successive exits, and an intervening visit outside \(W\). Hence the density of these model exits is exactly \(1/5\). The original phase target is missed at every sufficiently late cut. The interpretation of the bands here uses the phase functions with coefficient \(\sqrt5\). Off-root raw square residues and the size of the norms can differ. [Four phase intervals and two-cut controls](w1-b-phi-ternary-astra.md)

Even fixing a modulus \(M\ge1\) and a radius \(h\) of local observations leaves an irrational family. Write \(M=3^e M'\) with \(3\nmid M'\), put \(t=243\), and choose \(k\ge1\) with \(t^k\equiv1\bmod M'\). Use the two equal-length words in five-trit blocks
\[
       b\,a\,a^{k-1}b\,a^e,\qquad b\,b\,a^{k-1}a\,a^e .
\]
Their integer difference is \(36(t^k-1)t^e\), a nonzero multiple of \(M\). Append enough common blocks for an \(h\)-trit suffix and prepend enough common blocks beginning in \(b\) for an \(h\)-trit prefix. At every boundary the next block starts 002. Relative to repeating the first word from the same initial prefix, every sequence of these words has the same floor residues modulo \(M\) throughout the prescribed boundary windows. The appended common suffix starts **after** the two possible prefixes have agreed modulo \(M\). The common digits determine both carries, allowing one extra common trit for the last phase. Consequently both norm residues and the two-cut transports reduced modulo \(M\) agree there. This fixes a modular itinerary at specified positive returns. It allows arbitrary fixed \(M,h\) chosen before the construction.

Independently choose the two distinct words of common trit length \(L\) with equal probabilities. Wave I's divisibility proof still gives both proportional upper conclusions on almost every path. Here are the points needed when the block length changes. The 2-, 3- and 5-parts of each norm are bounded by \(4,3^4,5\), respectively, beyond the initial prefix. The bounded zero runs and the carry rule give the 3-bound. For \(d\) coprime to 30 the terminal polynomial has at most \(2^{\omega(d)}\) roots per carry modulo \(d\), by reducing to a square root of \(5Q_n^2\). An earlier norm of size \(O(9^m)\) has \(\exp(o(n))\) divisors, uniformly, and their \(2^{\omega(d)}\) also have this bound. A gcd \(\ge3^{\delta n}\) supplies such a divisor \(d\ge3^{\delta n}/1620\). Fix the boundary blocks and free the last \(s\) whole blocks available with \(3^{Ls}\le d\). At proportional separation \(s\ge\min(\varepsilon,\delta)n/L-O(1)\). Their \(2^s\) values are distinct modulo \(d\), also after the fixed suffix multiplies differences by a power of three. The resulting error probability, summed over \(m\), is exponentially small. For a fixed polynomial \(H\), \(H(Z+W,3^n,W)\) is a nonzero polynomial for all sufficiently large \(n\). Only boundedly many \(Z=3^{n-m}X_m\) can annihilate all its coefficients in \(W\). The independent choices on either side of \(m\) give exponentially many distinct equiprobable prefixes and suffixes for either lift after fixing the boundary carries. This proves summable failure probabilities here too. Countable intersection handles all rational thresholds and surfaces. Atomlessness gives irrational paths. A finite genuine joint prefix, including finitely many reflected binary digit or carry observations, can be preserved by putting the construction inside a ternary cylinder contained in the common open floor cells.

There is a separate model omitting 1 in the *companion*. Place the same independent blocks in the expansion of \(y\) near \(\sqrt5\), then put \(x=(y+1)/2\). Now \(S_i=\lfloor Q_i y\rfloor\), \(c_i=(S_i+Q_i)\bmod2\), and \(P_i=(S_i+Q_i-c_i)/2\). The carry is constant past the graft because the trits there are even. At late cuts \(v_3(S_i)\le2\). For \(c_i=0\) the valuation of \(P_i\) agrees with that of \(S_i\), and for \(c_i=1\), \(S_i\bmod3\in\{0,2\}\) gives \(3\nmid P_i\). The same root counts, injectivity modulo \(d\) (2 is a unit) and surface estimates apply. This proves insufficiency of the two upper conclusions for *each individual* middle trit. The positive-exit itinerary above is for omission in the first coordinate. Simultaneous eventual omission is already excluded for irrational \(x\) by the doubling theorem. [Joint omission classification](../phase46/w1-a-alternative-sonnet.md)

**Paper proof.** Restriction (2) excludes almost every path in the first-coordinate modular construction. Let \(s\) be the initial cut of the long blocks and \(d=s\bmod L\). Choose disjoint, increasingly long intervals between block boundaries \(m\) and \(n=2m-d\), with \(m\to\infty\). Both are positive sources in the phase model. Conditional on the prefix through \(m\), \(r/3^d\) is fixed and \(w\) consists of \(l=(n-m)/L\) independent blocks. With \(T=3^L\) and block value difference \(D\ne0\), the modulus of the conditional first Fourier coefficient of the phase in (2) is
\[
                  \prod_{j=0}^{l-1}|\cos(\pi D\sqrt5\,T^j)|.
\]
It tends to zero. Otherwise the distances \(\|D\sqrt5\,T^j\|\) would tend to zero. Eventually successive signed nearest-integer remainders would then multiply exactly by \(T\), which forces an eventual zero and contradicts irrationality. On the entire allowed arc, contained in \([3/4,11/12]\), the function \(-\sin(2\pi x)\) is at least \(1/2\). It is everywhere at least \(-1\). Its conditional mean tends uniformly to zero, so the conditional probability of passing is at most \(2/3+o(1)\). Multiplying the bounds on any tail of the disjoint intervals shows that almost every path fails infinitely many tests. The gcd and surface conclusions still hold on this probability-one set. This separates the new genuine-floor information from the local phase and modular data.

**Open.** Measure zero leaves individual paths possible. Arbitrary BA-280 concatenations can also have unbounded gaps between 002 tokens. The return-pair argument assumes that its two cuts are positive exits. Proving that genuine sustained avoidance forces a violation of (2), or otherwise proving cofinal visits to the refined target, remains open.

## 3. Reflected binary pairs and the weight that counts zero carries

For \(z=2-\sqrt2\) take \((H,C,\Delta)=(4,2,8)\). For \(z=2-\varphi\) take \((3,1,5)\). Let \(d_j\) be its binary digits, \(S(t)=\sum_{j\le t}d_j\) over positive indices, \(r_s=\sum_{j+k=s}d_jd_k\) over ordered positive pairs, \(T_0=-C,\ T_m=2T_{m-1}-r_m+Hd_m\), and \(J_0(N)=\#\{0\le m\le N:T_m=0\}\). Write \(p<R<V\) for successive occupied positions, and \(a_s\) for the ordered pair count using only positions through \(p\). Set \(\sigma(t)=\max(\{s\le t:r_s>0\}\cup\{0\})\). For \(R-p\ge3\), put \(h=\lceil\log_2 S(p)\rceil\) and
\[
 U_R(k)=r_R+2r_{R-1}+4r_{R-2}+\sum_{j=1}^k a_{R+j}2^{-j},\qquad
 B_R(N)=[\min(N,R-3)-\max(p,\sigma(R-3))+1]_+ .
\]

**Paper proof.** Wave I, equation (8), puts \(J_0(N)\) between \(G(N)\) and \(G(N)+p_{\rm first}+2S(N)\), where
\[
 G(N)=\sum_{\substack{p\le N,\ R-p\ge3\\p,R\ {\rm consecutive}}}
              {\bf1}_{1<U_R(h)<7}\,B_R(N).
\]
The sum includes the successor of the terminal clipped gap. There is a shorter integer congruence on gaps with \(V-R\ge6\):
\[
           \boxed{\ \lfloor U_R(h+3)\rfloor=8T_{R-3}+2.\ }                    \tag{3}
\]
Indeed the infinite score equals \(8T_{R-3}+D_R\) by Wave I, equation (9), where \(D_R=\sqrt\Delta(1+u_R)+2^{-R}(1+u_R)^2\) and \(u_R=\{2^Rz\}\). Here \(R\ge4,\ u_R<1/32\). Thus \(D_R<33\sqrt8/32+(33/32)^2/16<3\). The truncation costs at most \(S(p)2^{-(h+3)}\le1/8\), and \(D_R-1/8>\sqrt5-1/8>2\) (with the first strict inequality also for the smaller discriminant). This proves (3). The residue 2 modulo 8 alone leaves all carry levels possible. A zero gate requires the **integer value 2** and hence \(r_{R-2}=0,\ r_R+2r_{R-1}\le2\). [Old-prefix square and exact weighted reconstruction](w1-d1-euler-quad-astra.md)

**Paper proof.** At unbounded cuts \(N_i=(4M_i)^4\), the Wave I abstract support has \(|S(t)-\sqrt{8/\pi}\sqrt t|\le2\), gaps of order \(\sqrt p\), equidistribution at each fixed modulus, and relative error tending uniformly to zero in every bin modulo \(M_i\) at \(N_i\). Its unweighted full pair-gap bound \(\Phi_g(N_i)\) is \(\Theta_g(N_i^{3/4})\) for each fixed \(g\ge1\). In the upper half, moving terms to residues \(M_i+(j\bmod M_i)\bmod 4M_i\) balances the \(M_i\) bins while leaving an empty interval of length at least \(M_i\) behind each of order \(\sqrt{N_i}\) successors. On most of these gaps the truncated old-pair score is zero, violating the genuine quadratic identity. The construction also fails the genuine all-scale saturation condition. It defeats the inference from balance to the power saving **through the unweighted majorant**. [Constructed support, lower constant and matching upper bound](w1-d1-euler-quad-astra.md#4-a-revised-obstruction-with-balanced-counts-at-the-prescribed-modulus)

There is a direct reason to confine the obstruction to that inference. For any binary support with represented real \(x\) and the same initialized recurrence,
\[
 2^{-m}T_m=-C+H\sum_{j\le m}d_j2^{-j}
               -\sum_{s\le m}r_s2^{-s}\ \longrightarrow\ -C+Hx-x^2 .
\]
The pair series sums to \(x^2\) by absolute convergence. For an off-root support the limit is nonzero and its formal signed carry has only finitely many zeros. Thus a large abstract \(\Phi_g\) cannot serve as a counterexample for \(J_0\) on a root. A direct assertion that balance permits large *genuine* \(J_0\) has no such witness.

**Conditional.** Under the Candidate P contrary envelope \(S(t)\le\sqrt{8/\pi}\sqrt t+K_0t^{1/10}+O(1)\), the additive allowance is \(O(\sqrt N)\). At the designated \(N=2X\) endpoint cuts, **\(G(N)=o(N^{3/5})\) is necessary and sufficient for \(J_0(N)=o(N^{3/5})\)**. This demands control of the preceding empty columns together with the actual passing weight. Wave I's all-scale saturation input alone gives \(o(N)\). [Candidate P endpoint and Ridout input](../phase59/w1-d-quad-nonmonic-sol.md)

**Finite certificate.** The computation compares the old-pair gate with direct signed recursion at every eligible gap, using ordered convolution and true successors at both cutoffs. At \(N=16384,32768\) the square-root supports contain 8,155 and 16,422 ones. Their \(\Phi_4\) values are 15,344 and 30,823. The corresponding golden-ratio counts are 8,175 and 16,350, and \(\Phi_4=15,386,30,769\). Every bin modulo \(2,\ldots,32\) occurs. At 16,384 the modulus-11 total variations are \(202/12815,29/3597\). Across the 32,768 positive carry indices per root (65,536 combined across the two roots), the two zero sets are \(\{1,4,6,9,10\}\) and \(\{5,12,21\}\). At the larger cutoff the unweighted sums of \(B_R\) are 4,084 and 4,147. Each becomes exactly **one** after its gate. Equation (3) holds at all 118 and 128 eligible isolated gaps there. The W1-H BA-279 charges 1,665 and 4,825 (imported from the sealed Hail packet rather than recomputed by the Wave II script) use the unweighted convention. [Hail reflected-support and control packet](manifests/p61-quad-mod-charge-results.json)

## 4. Euler labels and literal signed edges

Fix a radix \(b\ge2,\ 0<\delta\le1/8,\ \alpha=1-\delta/2,\ s=1/(b+1)\). On the Phase 60 greedy chain start at \(\lceil(\log N)^2\rceil\), take the first \(t\ge u\) with \(\|(b-1)b^t x\|\ge s\), then restart at \(v=t+K\), with \(K=\lfloor\log_b(sN/(\log N)^3)\rfloor-1\). Stop at the first restart at least \(N-1\). Count all \(J\) departures. The exception threshold at \(u\) is \(\gamma(u)=bs\,b^{-(1-\delta)u}\), with strict inequality. The two Euler denominators bracketing \(b^{\alpha u}\) determine the allowed labels.

**External input.** Euler's continued fraction \(e=[2;1,2,1,1,4,1,\ldots]\) gives the true denominator sequence used both in the sampling control and on the literal chain. [Davis, *Rational approximations to e*](https://doi.org/10.1017/S1446788700021480)

**Paper proof.** The annuli \([(8/7)8^k,(7/4)8^k]\) have lower natural density \(17/224\) among integer labels. Phase 60's two spacing constraints bound the covered share incident to an exceptional edge by \(1/2+o(1)\). Wave I supplies a single real \(x\) for each fixed \(b,\delta\) with the actual Euler denominator labels, the same greedy rule and the every-start waiting envelope. For all sufficiently large horizons **every interior arrival** misses both the annuli and the allowed dyadic tubes (width \(\kappa2^k/\log(2^k)\), \(0\le\kappa<(\log2)/2\)), while \(J\asymp\log N\) and only \(O(\log\log N)\) departures are ordinary. On its sparse series the long gaps double the last spike location, with infrequent shorter resets. Its balancing labels divided by the corresponding power of two eventually lie in a compact subinterval of \((1,8/7)\). Thus the sharp upper exceptional share allowed by these sampling hypotheses is 1. [Wave I construction and inversion of the Euler label scale](w1-d1-euler-quad-astra.md#1-what-the-euler-chain-samples) · [Phase 60 density and endpoint spacings](../phase60/w2-ex-pi-ae-astra.md#5-eulers-either-endpoint-share)

**Conditional.** On literal \(e\), write \(\epsilon_u=(b-1)b^u e-m_u\) with \(m_u\) the nearest integer. For neighboring departures \(u,v\), \(C=m_v-b^{v-u}m_u\) gives \(\epsilon_v=b^{v-u}\epsilon_u-C\). Intersect a certified interval for \(\epsilon_u\) with \((-\gamma(u),\gamma(u))\) and the inverse transport of the corresponding restricted interval at \(v\). Let \(R_J\) count empty intersections among the \(J-1\) edges with both endpoints departures. An ordinary departure covers at most two rejected edges. A maximum matching of them certifies one distinct ordinary departure per edge of the matching. This matching is the sharp lower count from the rejected-edge incidences alone, since the minimum vertex cover of each path of \(l\) edges has \(\lceil l/2\rceil\) vertices.

For exact endpoint decisions, if \(O_J\) counts ordinary departures then \(O_J-1\le R_J\le2O_J\). Each ordinary vertex except the last rejects its outgoing edge. Thus **a positive lower rejected-edge share is equivalent to a positive lower ordinary share** with exact decisions. With certified enclosures, \(\liminf R_J/J\ge\eta>0\) suffices for upper exceptional share \(\theta\le1-\eta/2\). Apply this over complete horizons tending to infinity. The existing packing theorem then gives a lower coefficient \(1/(\log b\,[(1-\theta)\log(2-\delta)+\theta\log2])\) for \(N(1-D_N(e;b))/(\log N)^2\), where \(D_N\) is the extreme interval discrepancy. Even a strict coefficient gain here would leave \(D^-(e;2)<1\) a separate question. [Signed intersection and coefficient](w1-d1-euler-quad-astra.md)

**Finite certificate.** Starting at the Hail ternary seed 1,932 with \(K=27,\delta=1/8\), a factorial enclosure certifies the first 131,072 trits of \(2e\). Twenty-four-trit signed boxes resolve the nearest integer, hit and ordinary status at each sampled departure. The smallest certified lower distance from an integer is \(45891713/3^{24}\), already larger than the exception threshold throughout this prefix. The 128th jump ends at 5,466. All 4,655 starts through 131,023 are ordinary, including the last start whose first hit is 131,024. All 4,654 fully sampled neighbor edges reject and the maximum disjoint matching has size 2,327. Annuli 1–4 account for \(0,0,88,876\) starts. The other 3,691 starts remain in the denominator, including the first 60 with zero annular coverage (recorded in the sealed Hail packet alongside the maximum balancing label 13,625). The checker obtains the annulus membership independently from the cut thresholds \(q_{3a-8}\le 3^{15u/16}<q_{3b'+2}\) for an inclusive label interval \([a,b']\) in this range. This follows from the eligible labels running from \(\lfloor(k+1)/3\rfloor\) to \(\lfloor(k+2)/3\rfloor+2\) at lower balancing index \(k\). The Hail maximum label is 13,625. Annuli 5–60 have exact integer-label endpoints, with actual coverage beyond this prefix unevaluated. Wave I separately certified all 10,863 departures ordinary on the complete **binary** horizon \(N=32768\). Neither finite experiment supplies the lower share over growing complete horizons. [Hail Euler scan](w1-hail-engine-sol.md#reflected-supports-and-euler-arrivals) · [Complete binary check](w1-d1-euler-quad-astra.md#finite-certificate-and-verification)

## Verification receipt

**Finite certificate.** Base revision <code>ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43</code>. The Wave I files were uncommitted inputs. The SHA-256 hashes of the ternary and reflected/Euler packets are <code>dfda45b8b118b338a8fe6fb047cfa92ad71472467556fd2d4648d3c12215e1d5</code> and <code>372f3d90f2e9efa278eead59eee5d7df20f99b06774c2520d7d042d90870afdf</code>. The two Wave I checker hashes are <code>618edd416b4fa4d42495f9e580817cc75ef64793c0098d2095575369e38034f6</code> and <code>7cf07859eefb4ff3b1aabbb4c71ccffa82450bd24137484f50b6dd4e4fc467a7</code>. The new checker is self-contained. [Wave I search ledger and replay receipts](search-runs.md)

~~~sh
python -I -B scripts/phase61_w2_ex_phiquad_bdh_astra.py
python -I -B -O scripts/phase61_w2_ex_phiquad_bdh_astra.py
~~~

Windows AMD64 CPython 3.13.13 ran both commands. Hail Linux x86-64 CPython 3.14.4 ran the identical source bytes in both modes from an anonymous memory file, closed after execution. All four processes exited 0. Their stdout streams were compared byte for byte and each stderr stream was empty. The embedded AST check rejected all ten negative fixtures.

- Checker, 18,354 LF bytes, SHA-256 <code>a23941bc725281c25006a11f100367d9e6f84ed432c7c583355c38e3c74769bb</code>.
- Stdout in each run, 1,126 LF bytes, SHA-256 <code>fb87820e3f3ee0ea0193c09e80681410da14f8ec766cb4e2c57a7000ab44a72e</code>.
- Stderr in each run, zero bytes, SHA-256 <code>e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</code>.

The proofs received author self-review. Cross-model review is not independent human peer review. OB-01, OB-02 and the stated discrepancy questions remain open.
