# Phase 57 W1-A1 | Ternary quadratic avoidance at every cut

> **Target quantifiers.** For each genuine root separately, and in particular for \(\sqrt5\), prove that for every \(K\) some fractional ternary position \(j>K\) has digit 1. The alternative is a uniform restriction on all sufficiently late cuts of every hypothetical avoider, with a symbolic control for the same restrictions.
>
> **Previous best.** Phase 56 excluded ten-letter blocks at every sufficiently deep genuine anchor and lifted the square residue through the doubling carry. Its sparse control had gaps of order the starting position, and the older bounded-gap control failed a square test.
>
> **First missing implication.** Show that a genuine root must leave the surviving residue language past every prefix. The tests below admit bounded-gap aperiodic controls even when the genuine prefix length is arbitrarily large.
>
> **New input.** Use the whole floor-norm range for an initial 0, a second excluded band for 01, and the companion's same-cut floor norm on 00 and 000. Count translated six-letter suffixes on the circle with the full prefix perturbation. Prove an interval pair-count bound for the ordinary endpoints and transfer it to one balanced support in the large-root case.
>
> **Surviving control.** For each of the four rows and every \(n\ge20\), retain the genuine prefix through \(n\), append four explicitly selected trits, and then produce an aperiodic outer-only tail with bounded balanced gaps and both ordinary endpoint counts linear from below. The control differs from the root at a specified branching step.
>
> **Smallest worthwhile theorem.** For a hypothetical \(\sqrt5\) avoider, every sufficiently late cut satisfies the lifted bans in §2. From every such prefix at most \(2106^k\) words of length \(13k\) occur in the relaxed continuation tree. The corresponding caps are \(1893^k\), \(2130^k\) and \(2658^k\) for \(\varphi,\sqrt2,\sqrt8\).

Base receipt `4b81542ecccd4a93427e3f1e45fbecca6b431c0b`. All positions are fractional and one-based. A cut \(m\) precedes position \(m+1\).

## 1. Floor, centered and doubling data

**Paper proof.** Work in the two pairs \(x=\varphi-1,\ y=\sqrt5,\ K_0=1\) and \(x=\sqrt2,\ y=\sqrt8,\ K_0=0\), with \(y=2x+K_0\). The polynomial of a row \(t\) is \(F_t(X)=X^2+B_tX+C_t\). In the order \(\sqrt5,\varphi-1,\sqrt2,\sqrt8\), the coefficient pairs are \((0,-5),(1,-1),(0,-2),(0,-8)\). Integer translation preserves all fractional trits. Write \(D_t=2t+B_t>0\). At \(h=3^m\), put

\[
 M_t=\lfloor ht\rfloor,\quad v_t=ht-M_t,\quad
 c_t=\lfloor2v_t\rfloor,\quad A_t=M_t+c_t,\quad \tau_t=ht-A_t,\quad
 Q_t(L)=L^2+B_thL+C_th^2.
\]

The incoming carry from \(x\) to \(y\) is \(c=c_x\). Directly from floors and from \(F_y(2X+K_0)=4F_x(X)\),

\[
\begin{aligned}
 M_y&=2M_x+K_0h+c,& Q_y(M_y)&=4Q_x(M_x)+c(4M_x+2B_xh+1),\\
 A_y&=2A_x+K_0h+\delta,& Q_y(A_y)&=4Q_x(A_x)+\delta(4A_x+2B_xh)+\delta^2,
 \quad \delta=\lfloor2\tau_x+1/2\rfloor .
\end{aligned}
\]

Indeed \(v_y=2v_x-c\), and rounding \(2\tau_x\) to the nearest integer gives \(\delta\) and \(\tau_y=2\tau_x-\delta\). Thus \(Q_y(M_y)\equiv c\bmod 2\) and \(Q_y(M_y)\equiv M_y^2\bmod h\). Since \(h\) is odd these determine the modulus \(2h\) lift even when \(c\) varies. For a genuine row,

\[
 Q_t(M_t)/h=-D_tv_t+v_t^2/h,\qquad
 Q_t(A_t)/h=-D_t\tau_t+\tau_t^2/h .
\]

At a pair of cuts \(n,2n\), let \(q=3^n,\ h=q^2,\ P=M_{t,n},\ u=qt-P,\ M=M_{t,2n},\ v=v_{t,2n},\ V=M-qP\). Then \(qu=V+v\), and expanding both squares gives

\[
 2Pu+u^2=-P^2-B_t(M+v)-C_th,\qquad
 M^2\equiv 2qPV+V^2\pmod h .
\]

In particular the second congruence retains the prefix cross term. At a general suffix starting from \(M_0\) with denominator \(h_0\), the extension \(M=3^jM_0+z,\ h=3^jh_0\) satisfies

\[
 Q_t(M)/h=3^jQ_t(M_0)/h_0+(2M_0/h_0+B_t)z+z^2/h . \tag{1}
\]

The same formula holds on the symbolic controls, which use the specified row polynomials evaluated on their actual integer floors. Equation (1) is polynomial algebra. The first two-cut identity and both displayed normalized norm identities above use the root equation. On a symbolic word \(z_*\), the difference between the two sides of the mixed-term identity is \(q^2F_t(z_*)\). Even equating the floors of those sides on an unbounded set of cuts would make \(F_t(z_*)=0\). The centered formula has the additional term \(h F_t(z_*)\) and derivative \(2z_*+B_t\). Bounded \(|Q_t(A_t)|/h\) on an unbounded set of cuts would also imply \(F_t(z_*)=0\), by dividing by \(h\) and letting \(A_t/h\to z_*\). The language uses the residue consequences below and the centered congruence, with the exact same-cut transport on both.

Write ordinary trits \(a_i(t)=M_{t,i}-3M_{t,i-1}\) and balanced trits \(b_i(t)=A_{t,i}-3A_{t,i-1}\). The latter belong to \(\{-1,0,1\}\) since \(b_i\) is the nearest integer to \(3\tau_{i-1}\). If only finitely many are nonzero, \(A_{t,i}/3^i\) is eventually constant and its limit \(t\) is rational. At consecutive nonzeros \(i<j\) with gap \(g=j-i\), telescoping gives

\[
 A_{t,j}\equiv b_j+3^g b_i\bmod 3^{g+1},\qquad
 (Q_t(A_{t,j})-1)\bmod 3^{g+1}
   = (2 b_i b_j\bmod3)\,3^g . \tag{2}
\]

Here the terms involving \(B_t,C_t\) vanish since \(j\ge g+1\), and the square term \(3^{2g}\) also vanishes. Thus the centered residue is \(3^g\) for opposite signs and \(2\cdot3^g\) for equal signs. Also \(\tau_i=3^{-g}(b_j+\tau_j)\), so its sign is \(b_j\) and \(3^{-g}/2<|\tau_i|<3\cdot3^{-g}/2\). The sign of \(\tau_{i-1}\) is \(b_i\). Using \(a_i=b_i+3c_{i-1}-c_i\) shows that \(a_i=1\) exactly at a nonzero \(b_i\) with the same sign as its next nonzero. A balanced zero gives an outer ordinary trit because \(a_i=3c_{i-1}-c_i\) must be one of 0, 1, 2, leaving just 0 and 2.

**External input.** Ridout gives \(\|3^m t\|>c(t,\epsilon)3^{-\epsilon m}\) for every \(\epsilon>0\) and \(m\ge1\). Comparing this with the upper bound on \(|\tau_i|\) proves \(j-i=o(i)\). The preceding Phase 56 high-flag equivalence uses the full genuine norm identity and Ridout. In its notation \(R_i=3^{j-i}|Q_t(A_{t,i})|/(3^iD_t)\) differs from \(1+b_j\tau_j\) by less than \(1/(2\cdot3^i)\). Hence a high flag \(R_i\ge1+1/(2\cdot3^i)\) charges a 1 at \(j\). A missed 1 has \(|\tau_j|<3^{-i}\), so the next gap \(k-j\ge i\), which is eventually impossible by Ridout and \(j/i\to1\). The surviving controls concern (2) and the stated modular exclusions. The unbounded real sizes of the controls' raw centered norms are outside that high-flag equivalence. [Ridout corollary, Bennett–Bugeaud (1.2), p. 259](https://personal.math.ubc.ca/~bennett/BeBu-Acta-2012.pdf#page=1) · [Phase 56 flags](../phase56/w1-ternary-quadratics-astra.md)

## 2. Residue exclusions on both parities of the cut

**Conditional.** Suppose the chosen genuine root has only 0 and 2 after cut \(n_0\). Define the scaled residue

\[
 s_t(m)=\bigl(\kappa_t Q_t(M_t)\bmod2h\bigr)/h,\qquad
 \kappa_x=2,\quad \kappa_y=1,\quad \mu_t=\kappa_t D_t .
\]

Thus for \(x\) this is twice the ordinary square residue on the unit circle, and for \(y\) this is the carry-lifted residue on the circle of circumference 2. In each pair the two \(\mu_t\) are equal. The following closed bands are given in thousandths of \(s_t\).

| Row | Band \(G_t\) | Band \(J_t\) |
|---|---|---|
| \(\sqrt5\) | \([0,509]\) | \([1007,1503]\) |
| \(\varphi-1\) | \([0,508]\) | \([1008,1502]\) |
| \(\sqrt2\) | \([0,114]\) | \([744,1370]\) |
| \(\sqrt8\) | \([0,114]\) | \([744,1371]\) |

At every \(m\ge\max(20,n_0)\), an initial 0 requires \(s_t(m)\notin G_t\cup J_t\). For an avoiding \(x\), an initial 00 also requires \((2s_x(m)\bmod2)>L_y\), with \(L_{\sqrt5}=1006/1000\), \(L_{\sqrt8}=742/1000\). An initial 000 requires \(2s_x(m)\bmod2\notin G_y\cup J_y\).

**Paper proof.** With initial 0 we have \(0<v_t<1/3\). Then \(w=\mu_tv_t-\kappa_t v_t^2/h\) is strictly between 0 and 2 and \(s_t=2-w\). The expression for \(w\) is strictly increasing on \([0,1/3]\). Consequently \(s_t>2-\mu_t/3\), yielding \(G_t\), and

\[
 2-2\mu_t/9+\kappa_t/(9h)<s_t<2-\mu_t/9
 \quad\Longrightarrow\quad 1/9<v_t<2/9.
\]

Indeed the lower bound exceeds \(2-w(2/9)\), and the upper bound is below \(2-w(1/9)\). This forces the second digit to be 1. The table uses the rational lower brackets \(4472135954999/10^{12}\) and \(5656854249492/10^{12}\) for \(\mu\), each with upper bracket one unit higher in the numerator. These follow by squaring against 20 and 32, respectively. Substituting the two endpoints and \(h\ge3^{20}\) proves every strict margin. For \(x\) starting 00, \(0<v_x<1/9\), so \(c_x=0,\ v_y=2v_x\) and the same-cut formula gives \(s_y=2s_x\bmod2\). Then \(s_y>2-2\mu_y/9>L_y\). Starting 000 gives \(v_y<2/27<1/9\), so \(y\) starts 00 and its two bands apply. The older primary and lifted arcs for a 0-start are subsumed: their forbidden intervals, expressed in the present scaling and in both lifts for \(y\), are inside the displayed bands. For an avoiding \(x\), the old companion rule on 000 follows in the same way. For an avoiding \(y\), late \(c_x\) is constant as shown in §4, but the lifted exclusions hold for either value.

### Uniform block count

**Paper proof with finite certificate.** Every depth \(n\ge20\) can serve as the anchor. Fix an arbitrary genuine prefix of that depth and any subsequent outer core. Treat its value \(M_0/h_0\) as the prefix at the start of a fresh block of 13 trits. Split the block into a seven-letter dictionary word and a six-letter tail. If \(z_j\) is a suffix value at any tested cut, both floor endpoints \(M_0/h_0\) and \((3^jM_0+z_j)/(3^jh_0)\) lie in the anchor interval of width \(3^{-n}\). With the rational bracket \(\lambda_t\) for \(\mu_t\) from above, (1) gives

\[
 \left|\kappa_t(2M_0/h_0+B_t)z_j+
       \kappa_t z_j^2/(3^jh_0)-\lambda_t z_j\right|
 \le 2\kappa_t z_j/3^n+z_j/10^{12}<1/1000 .
\]

For the first inequality write the exact coefficient of \(\kappa_t z_j\) as the sum of the two floor endpoints plus \(B_t\). The second uses \(z_j\le 3^{12}-1\). Work on the circle of circumference 2 and set \(\epsilon=1/1000\). If \(s\) is the starting state of the block, put \(r=3^7s\bmod2\). After dictionary value \(Z\), the nominal state is \(r+\lambda_t Z\bmod2\). For a six-letter tail \(u\), after its first \(j\) trits of value \(z(u,j)\), the nominal state is \(3^j(r+\lambda_t Z)+\lambda_t z(u,j)\bmod2\). This uses the full cumulative suffix in the error bound, even at the last test.

For each \(u\) mark the nominal six-letter input phases that hit a forbidden band at some applicable cut. Trim own bands by \(\epsilon\) at both ends. Pull the relevant companion bands back under doubling and trim the preimages by \(\epsilon\) at both ends. Mark \(G_t,J_t\) at each 0 in \(u\), mark the preimages of \([0,L_y]\) at each 00 in \(u\), and those of \(G_y,J_y\) at each 000 in \(u\) for an avoiding \(x\). Use half-open intervals for the trimmed sets. The error bound proves that every marked word is excluded. The use of the own 0 rule at the last letter of a block assumes avoidance through one more position and is valid for the infinite continuation question.

**Finite certificate.** For each six-letter \(u\), pull a marked band \([a,b)\) at offset \(j\) back to the input phases by taking the \(3^j\) translates of \([(a-\lambda_t z(u,j))/3^j,(b-\lambda_t z(u,j))/3^j)\) spaced by \(2/3^j\). Union them within the word so no word is counted twice. For each of the \(2^7\) dictionary values translate this union by \(-\lambda_t Z\). Take the minimum coverage by these \(2^{13}\) unions over the entire circle. Add \(+1\) at each interval start and \(-1\) at each end, after splitting wraps at zero. Tally tied endpoints together. The finite sweep is exhaustive because coverage is constant on each half-open interval between consecutive endpoints, whose common denominator divides \(3^5\cdot10^{12}\). The verifier independently tests all nominal words at one minimum-coverage phase by direct modular iteration.

| Row | Minimum excluded out of 8192 | Maximum survivors used per block |
|---|---:|---:|
| \(\sqrt5\) | 6086 | 2106 |
| \(\varphi-1\) | 6299 | 1893 |
| \(\sqrt2\) | 6062 | 2130 |
| \(\sqrt8\) | 5534 | 2658 |

**Conditional.** At every starting cut in an all-outer continuation after a depth-\(n\) anchor, at most the stated \(C_t\) words of length 13 can pass the block tests. Iterating gives at most \(C_t^k\) of length \(13k\) and an upper exponential rate \((\log C_t)/13\) per trit. The bound uses every possibly translated input state and every genuine anchor. It bounds the stated sieve and does not assert an optimal entropy for its infinite paths.

## 3. Ordinary support has square-root counts and uniform pair mass

**Conditional, using Ridout as external input.** Under eventual omission, for either \(e=0,2\) let \(E_e\) be the support of ordinary trit \(e\) in the all-outer suffix, reindexed from 1. Define the ordered pair count with repeats

\[
 V_{ee}(I)=\#\{(i,j)\in E_e^2:i+j\in I\}.
\]

Uniformly over integer intervals \(I=(u,v]\subset[0,N]\),

\[
 V_{ee}(I)\ \ge\ v-u-o(N). \tag{3}
\]

For \(C_e(N)\) the ordinary full-prefix count, this yields

\[
 \liminf_N\frac{C_e(N)}{\sqrt N}\ge
 \sqrt{1+\frac{1}{4\pi(\pi+1)}},\qquad
 \limsup_N\frac{C_e(N)}{\sqrt N}\ge 2/\sqrt\pi .
\]

The first constant is the Phase 51 Fourier bound specialized to outer-only tails. Phase 51 Wave II gives the stronger lower-limit constant \(\sqrt{\beta_2}>\sqrt{110369/100000}\) under the more general hypothesis \(C_1(N)=o(\sqrt N)\). Eventual omission satisfies that hypothesis. [Phase 51 endpoint counts and the Fourier argument](../phase51/w1-a2-quadratics-words-deg-astra.md) · [Wave II refinement](../phase51/w2-exchange-quadratics-degree-d-astra.md#3-from-interval-domination-to-quadratic-departures-and-binary-digits)

**Paper proof given Ridout.** If \(e=2\), take the real value of the reindexed suffix. For \(e=0\), subtract that value from 1. In either case the value is a real quadratic algebraic integer, since the suffix value is obtained by multiplying the genuine root by a power of 3 and subtracting an integer. Its ternary coefficients \(w_j\) are 2 on \(E=E_e\) and 0 off \(E\). With its monic polynomial \(X^2+B X+C\) put \(d_j=4\,\#\{(i,l)\in E^2:i+l=j\}+B w_j\) for \(j\ge1\). Absolute convergence and the polynomial equation give integral carries

\[
 U_m=\sum_{j>m}d_j3^{m-j}=-C3^m-\sum_{1\le j\le m}d_j3^{m-j},\qquad U_m=3U_{m-1}-d_m.
\]

Beyond consecutive support positions \(i<j\), the ordinary tail at \(i\) is at most \(3\cdot3^{i-j}\). Thus Ridout gives \(j-i=o(i)\) for this ordinary support. In particular every fixed subinterval of positive normalized length in \([0,N]\) contains increasingly many support points, by subdividing it into arbitrarily many fixed subintervals.

Suppose (3) fails along intervals \(I=(u,v]\) with deficit at least \(\eta_0 N\). Then \(v-u\ge\eta_0 N\) and \(V_{ee}(I)=O(N)\). Fix \(0<\eta<\eta_0/8\) and shrink \(I\) by \(\eta N\) at each end to \(I_1\), then by another \(\eta N\) to \(I_2\). There are \(o(N)\) support positions in \(I_1\): each can be paired in the second slot with all support positions at most \(\eta N\), yielding distinct ordered pairs in \(I\) and increasingly many per position. There are also \(o(N)\) diagonals \(i+i\) in \(I_1\). To see this, partition \([0,N]\) into a fixed number of equal normalized cells of width at most \(\eta N\), and replace the second \(i\) by each support point in the same cell. The result lies in \(I\), recovers its diagonal from its first slot, and has increasingly many choices per diagonal, uniformly over the finitely many cells. Hence \(d_m\) is divisible by 8 except at \(o(N)\) cuts of \(I_1\).

For positivity take consecutive \(a<R\) in \(E\cap I_2\). The magnitude of all negative linear terms in \(U_m\), for \(a\le m<R\), is bounded by \(3|B|3^{m-R}\). Choose a fixed integer \(g\ge0\) with \(4\cdot3^g>3|B|\). If \(l\) is the last support point no greater than \(R-a-g\), the pair \((a,l)\) alone contributes at least \(4\cdot3^{m-R+g}\) wherever \(a\le m<a+l\). Other quadratic terms are nonnegative. For each fixed \(\theta>0\) the ordinary gap bound gives \(l\ge(1-\theta)(R-a-g)\) once the argument is large. In one gap at most \(\theta(R-a)+O_\theta(1+g)\) cuts remain, including when no such \(l\) exists. There are \(o(N)\) gaps in \(I_2\), and its end portions outside the first and last support points have length \(o(N)\). Sum and let \(\theta\) tend to zero. This proves positivity on all but \(o(N)\) cuts in \(I_2\).

On the positive cuts with \(8\mid d_m\), residues follow tripling modulo 8 on each consecutive segment. The least positive representatives in its cycles have mean at least 2, by the cycles \((0),(4),(1,3),(2,6),(5,7)\) with representative 8 for 0. The incomplete cycles cost \(O(1)\) per segment. Hence \(\sum_{m\in I_2}\max(U_m,0)\ge 2(v-u-4\eta N)-o(N)\). For the upper bound replace the coefficients by their nonnegative quadratic contributions plus absolute linear contributions. Each column in \(I_1\) receives total weight at most \(1/2\) across the cuts. The total absolute linear contribution there is \(o(N)\). Columns beyond \(I_1\) above the cuts have a buffer of \(\eta N\) and coefficients \(O(j+1)\), so their contribution is \(o(1)\); columns below the cuts cannot enter. Therefore the same sum is at most \(2V_{ee}(I)+o(N)\). Since \(\eta\) can be arbitrarily small, this contradicts the fixed deficit.

For the lower count constant, let \(K\) be a finite subsequential limit of \(C_e(N)/\sqrt N\). Give mass \(N^{-1/2}\) to each support position rescaled by \(N\) in \([0,1]\) and pass to a weakly convergent subsequence with limit \(\nu\), of mass \(K\). The product measures converge on continuous functions by polynomial approximation on the compact square. Thus the convolutions also converge weakly. Applying (3) to interior intervals and approximating open subsets of \((0,1)\) from within by finite unions of closed intervals shows that \(\nu*\nu\) dominates uniform measure on \([0,1]\). The excess \(\rho\) has mass \(d=K^2-1\). Center the transform of \(\nu\) at \(1/2\) and those of the two convolution measures at 1. Write them as \(T,U\) (uniform), \(R\) (excess), so \(T^2=U+R\). At \(2\pi\), \(U=0\), \(|U'|=1/(2\pi)\) by integration, \(|T|\le\sqrt d\), \(|T'|\le K/2\), and \(|R'|\le d\) by support in \([-1,1]\) after centering. Therefore \(1/(2\pi)\le K\sqrt d+d\). Solving this increasing inequality gives \(d\ge1/(4\pi(\pi+1))\). For the upper limit, if \(C_e(N)\le\lambda\sqrt N\) eventually, the \(k\)-th position is at least \((k/\lambda)^2\) for large \(k\). Each admissible ordered pair of indices is then in the positive quadrant of the disk of radius \(\lambda\sqrt N\), apart from \(O(\sqrt N)\) exceptional pairs. The unit squares below those integer points fit in the disk and have disjoint interiors. Thus \(V_{ee}((0,N])\le\pi\lambda^2 N/4+O(\sqrt N)\). Compare (3) and decrease \(\lambda\) to the upper limit. Finite prefixes affect \(C_e\) by \(O(1)\).

## 4. Ordinary transitions, balanced support and exchange variables

**Paper proof.** For clarity write \(a_i=a_i(x)\), \(e_i=a_i(y)\), and \(c_i=c_{x,i}\). Subtract floor recurrences to get \(e_i=2a_i+c_i-3c_{i-1}\). For \(a_i=0,1,2\), respectively, the permitted \((c_{i-1},e_i)\) when \(c_i=0\) are \((0,0),(0,2),(1,1)\); for \(c_i=1\) they are \((0,1),(1,0),(1,2)\). Thus an ordinary 1 of \(y\) is a carry flip, and an ordinary 1 of \(x\) has unchanged carry. The balanced support of \(x\) is exactly the disjoint union of the two ordinary 1 supports at every index, as follows by evaluating \(b_i(x)=a_i+c_i-3c_{i-1}\) in the six cases. A 1 of \(y\) selects a 0 of \(x\) on an upward flip and a 2 on a downward flip. These flips alternate. Their two oriented counts on \(i\in[L,R]\) differ by exactly \(c_R-c_{L-1}\).

**Conditional.** When \(x\) avoids 1, \(c_i\) is the indicator that \(a_{i+1}=2\) at every late cut. Then \(b_i(x)\ne0\) at just the ordinary adjacent transitions \(a_i a_{i+1}\in\{02,20\}\), with \(+1\) at 02 and \(-1\) at 20. Their gaps are \(o(i)\) by Ridout. Inequality (3) concerns *sums of ordinary symbol positions* and gives no square-root count for these transitions. When \(y\) avoids 1, \(c_i=c\) is constant beyond a cut. Then \(x\) has alphabet \(\{c,c+1\}\) and \(b_i(x)\) has one sign \(1-2c\) on its late support. That support equals the ordinary \(y\)-support for \(e=2(1-c)\), so it inherits (3) and both square-root bounds. For the avoiding \(y\) itself the balanced support is again its ordinary adjacent transition set with alternating signs.

**Kernel-verified.** Phase 56 proves that 0 and 2 both recur in \(x\) exactly when 1 recurs in \(y\). All three digits recur in \(\varphi\) exactly when both \(\varphi\) and \(\sqrt5\) have recurring 1, and analogously for \(\sqrt2,\sqrt8\) and the full alphabet in \(\sqrt2\). In particular forcing 1 in \(\sqrt5\) alone would force 0 and 2 in \(\varphi\). [Phase 56 Lean recurrence](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L213)

**Paper proof.** Irrationality and the carry table rule out joint omission of 1 by the two members. If \(y\) omits 1 the carry stabilizes, and if \(x\) also omits 1 the stabilized table leaves just one eventual \(x\)-digit, which would make \(x\) rational.

For Wave II use cut \(m\) directly, with the two-cut view \(m=2n\) only when required. Exchange \((h,M_x,M_y,A_x,A_y,c,\delta,s_x,s_y)\) and the two start bands with the next three ordinary trits. For prefix or interval counts record the ordinary ordered pair functions \(V_{ee}, V_{ef}\) with repeats and the ordinary adjacent counts \(T_{02},T_{20}\) separately. For balanced supports record the ordered pair functions \(W_{\sigma\sigma'}(I)=\#\{(i,j): b_i=\sigma,b_j=\sigma',i+j\in I\}\) for \(\sigma,\sigma'\in\{+1,-1\}\), and the separate list of consecutive nonzero pairs \((i,j,j-i,b_i,b_j)\) for (2). Use one common reindexing for support sums after deleting a prefix, or add twice the deleted length when passing back to absolute sums. The one-sign transfer in the \(y\)-avoidance case identifies a \(W_{\sigma\sigma}\) with the corresponding \(V_{ee}\); the transition identity in the \(x\)-avoidance case identifies single balanced positions and their signs.

## 5. Infinite controls after arbitrarily deep genuine prefixes

**Paper proof with finite certificate.** Fix a row and \(n\ge20\). We construct a symbolically avoiding continuation of its exact genuine prefix through \(n\). The arithmetic recurrence used to generate its state is (1) with \(j=1\), using the control's own \(M,h\). For digit 0 the state map is \(s\mapsto 3s\bmod2\). For digit 2 it is tripling plus an additive shift. The latter shift lies strictly inside \(\alpha\pm 50/10^6\) modulo 2, where \(\alpha=944270/10^6\) in the golden pair and \(1313700/10^6\) in the Pell pair. Indeed, \(\alpha\) approximates \(2\mu_t\bmod2\), and the total uncertainty due to the anchor and the \(z^2/h\) term is at most \(4\kappa_t3^{-n}\), by the two-endpoint estimate. Only the true initial prefix is used in this approximation.

Divide the circumference into 4000 half-open cells \([i/2000,(i+1)/2000)\). Record all cells touched by the enclosing interval for each move. For digit 0 the image spans the three cells beginning with \(3i\bmod4000\); omit this move if the source cell intersects a closed own band. For digit 2 take the floor of the lower image endpoint in cell units and the ceiling of the upper endpoint, reducing the resulting consecutive cells modulo 4000. This encloses every successor of the exact arithmetic update. In a small row keep a tag for no preceding zero, one safe zero, two preceding zeros, or one unsafe zero. Mark a first zero unsafe if some part of its source cell doubles into \([0,L_y]\) modulo 2. Forbid another zero after an unsafe zero or two zeros. Reset the tag on digit 2. This enforces the same-cut 00 rule and prevents every 000 in the controlled suffix. In a large row choose the graft to have \(c_x=1\). Then the paired \(x\) has only digits 1 and 2 at the controlled cuts, so a companion 0-start test there has no eligible cut.

For a set \(I\) of states, the exact predecessor operator for fixed sets \(I_0,I_2\) retains a state if at least one nonempty move has **all** image cells in the corresponding set. This universal requirement handles the entire cell and shift interval. Construct the eight-step mixed-word predecessor of \(I\) by dynamic programming. For each length \(\ell\) and required-letter mask \(D\subset\{0,2\}\), start with \(I\) for \(\ell=0,D=\emptyset\) and the empty set for the other masks. At \(\ell+1,D\) apply the operator to the sets for \((\ell,D\setminus\{0\})\) and \((\ell,D\setminus\{2\})\). Intersect the length-eight, both-letters set with \(I\), calling the result \(J\). Assign rank zero to the states of \(J\) for which **both** moves have all image cells in \(J\). Within \(J\), assign successive ranks by taking predecessors of the reached set, up to rank 32. Replace \(I\) by the states of finite rank. Starting from all states, repeat until stable. This iteration is descending and terminates after at most one strict deletion per state. At stability \(J=I\), so every state has an eight-step policy back to \(I\) using both letters and a policy to a branching state from which either move stays in \(I\).

**Finite certificate.** The following sets and ranks result from the exact interval and predecessor rules. The listed interval of cell indices has tag zero throughout and is contained in the stable set.

| Row | Stable states | Maximum rank | Consecutive graft cells |
|---|---:|---:|---|
| \(\sqrt5\) | 3515 of 4000 | 10 | \([3005,3401)\) |
| \(\varphi-1\) | 13486 of 16000 | 10 | \([1005,1401)\) |
| \(\sqrt2\) | 15732 of 16000 | 10 | \([20,1336)\) |
| \(\sqrt8\) | 3962 of 4000 | 8 | \([20,1336)\) |

**Paper proof with finite certificate.** For any genuine depth-\(n\) prefix append four trits of value \(Z\in[0,80]\), allowing all three trits in this finite bridge. In a large row prescribe \(M_y-K_0h\equiv1\bmod2\) at the bridge end to set \(c_x=1\), which specifies one parity of \(Z\). The other rows need no parity selection. The nominal end phase ranges over a translate of \(\{\lambda_t Z\bmod2\}\) for those values. The verifier checks the maximum cyclic gap in each parity dictionary, including the wrap gap. Each gap is strictly less than the listed interval width after trimming \(1/10000\) from both ends. By (1) the four-trit error is less than \(1/10000\) for every \(n\ge20\). Every translate therefore hits the trimmed interval, and the exact state hits the stable set at tag zero. Use the least qualifying \(Z\).

Now alternate a mixed eight-step policy and the descending-rank policy, choosing 0 first when both qualify within a policy, and make one branching move at the end of each round. On the first round choose a trit different from the genuine root's trit at that branch. On later rounds enumerate all eventually periodic binary words on \(\{0,2\}\) by increasing length of a preperiod-plus-period description, increasing preperiod, then lexicographic order of the description. At the round's branch choose the trit opposite to the enumerated word at that position, with positions indexed from the bridge end. This explicitly selects a path by exact integer arithmetic. Every round stays in the certified sets in the requisite order, so induction gives an infinite word. Diagonalization excludes rationality because an eventually periodic ternary tail is rational and every rational ternary expansion is eventually periodic by the finite remainder algorithm.

Each round has length between 9 and 41 and contains both outer letters. Both ordinary counts are therefore bounded below by the number of complete rounds, and gaps between ordinary occurrences of each letter are bounded. Ordinary transitions have bounded gaps as every round contains an internal transition. By §4 the avoiding word has bounded balanced gaps and alternating balanced signs. Its companion also has bounded balanced gaps. For a small avoider its companion has 1 at every transition, and for a large avoider the small companion's balanced support is the ordinary 0 support in the avoiding large row. The exact carries, same-cut lifts, centered norm transport and (2) therefore hold simultaneously with Ridout's gap condition on both words. Bounded ordinary support gaps also give (3) for the controls. Indeed, for any fixed \(\epsilon>0\) and interval \((u,v]\) of length \(L\ge\epsilon N\), the support in \([u/2+L/8,u/2+3L/8]\) contains \(\gg L\) positions, so the pair count is \(\gg L^2\). The other intervals already contribute at most \(\epsilon N\) to any deficit. Letting \(\epsilon\) decrease proves the uniform estimate.

The four-trit bridge can contain a 1. The statement allows independently prescribed genuine prefix lengths and begins the tests at \(n+4\). Direct grafting without a bridge works whenever the cut is already in the stable set at tag zero, with parity \(c_x=1\) in the large rows. The argument gives no analogous guarantee at every cut with immediate onset, or with the opposite large-row parity. The first branching choice guarantees that the control differs from the quadratic. At each later step the recursion uses the row polynomial only through the stated norm and residue tests.

## 6. Prior controls and open step

**Paper proof.** For the Phase 56 sparse control with its 2s at \(m_k=28\cdot 2^k\), the ordinary 2 count through \(N\) is \(O(\log N)\), and two successive balanced nonzeros across blocks occur at \(m_k,m_{k+1}-1\), with gap \(m_k-1\). Thus it fails both the ordinary square-root scale and the required balanced gap condition. At its 20 cuts the exact residue bound is small because the previous prefix has denominator dividing \(3^{m_{k-1}}\) and \(m_k\ge2m_{k-1}\); this accounts for survival of the older arcs there.

**Finite certificate (Phase 56).** The older bounded-gap Thue–Morse control, with alternating balanced signs and gaps \(1+(\operatorname{popcount}(k)\bmod2)\), passes (2). At cut 36 its ordinary digits at positions \(36,37,38\) are 202, and its normalized square residue is \(24484479667245778/150094635296999121\), in the old \(\sqrt5\) primary arc \([5,45]/100\). Phase 56 gives corresponding witnesses for each other row. These are residue rejections at specified cuts. [Phase 56 two-cut controls and replay](../phase56/w2-ex-ternary-norm-carry-sol.md#4-control-and-first-missing-implication) · [Phase 52 bounded-gap obstruction](../phase52/w1-t-ternary-phi-opus.md)

**Open.** The full normalized quadratic identities still constrain the genuine orbit. The interval bans, coupled carries, signed centered congruence, ordered ordinary pair count lower bound, and sublinear balanced gaps cannot alone give the required contradiction, because the constructed controls satisfy all of those tests after arbitrarily deep anchors. To exploit the stronger arithmetic of the actual orbit, a next question is whether its same-cut norm residues must violate one of the bands on an eligible late prefix, or whether further information about the sizes and cross-cut correlations of those norms yields a different obstruction. Prescribed ternary 1 recurrence remains open for all four named roots here. No benchmark status changes, including `OB-02`. Cross-model review is not independent human peer review.

## 7. Exact replay

**Finite certificate.** The verifier uses integers only (including integer square roots). Its self-AST audit forbids true division, assertions, inexact literals and the `float` and `complex` constructors, with six failing syntax mutations. The suffix census exhausts the translation cells and the control verification exhausts the enclosing graph cells at each fixed-point step. The displayed finite path replay uses original prefix depths 20, 21, 28 and 56, and 97 rounds per path, with independent exact-floor, centered-congruence, carry and cross-term checks. The infinite claims use the reductions in §2 and §5. [Verifier](../../scripts/phase57_w1_a1_ternary_sol.py)

```sh
python -I -B scripts/phase57_w1_a1_ternary_sol.py
python -I -B -O scripts/phase57_w1_a1_ternary_sol.py
```

Both modes exited 0 on Windows (CPython 3.13.13) and Hail (Linux, CPython 3.14.4) with byte-identical 547-byte stdout and empty stderr. Hail received the exact source bytes in memory and executed them through a memory-backed file descriptor.

- Source SHA-256 `941f5d6688a639c22b462f2d7ffc51f02e40b0a39f5defc7ff51f27bac9d2873`.
- Stdout SHA-256 `ad2f9ba60c37e18b4b539735bef55683d2600b1266206f4723ec0fe319319ab8`.
- Empty stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
