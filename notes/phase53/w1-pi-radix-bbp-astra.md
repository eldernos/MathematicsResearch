# Native BBP rows, moving origins and radix grouping

**(a) Quantified target.** For each two-element \(S\subset\{0,1,2,3\}\), force infinitely many base-4 digits of \(\pi\) outside \(S\). The stronger prescribed-digit target asks this for the complement of each singleton. Determine what the signed hexadecimal BBP rows, the square series, and radix discrepancy actually imply.

**(b) Closest existing theorem.** Phase 50 gives a two-sided tail window and an exact free-start BBP chain criterion. Phase 52 excludes nonzero moving rational origins for the joint \(\pi,\pi^2\) enclosures through height \(2^{s/13}\) at depth \(s\). The Lean radix-descent theorem bounds extreme interval discrepancy by the geometric-sum factor. [BBP windows, §§2–4](../phase50/w1-c-pi-numerators-sonnet.md) · [Moving origins, §3](../phase52/w1-de-e-pi-stoneham-astra.md) · [Lean statement](../../NormalityChecker/DigitMassTransfer.lean#L2417)

**(c) First missing implication.** For each \(S\), the true signed numerator at infinitely many distinct rows must lie in the target after adding the true tail. Each individual row is decidable. Control of how often these locations occur remains **Open**. A sufficient discrepancy hypothesis, with optimal uniform threshold, is \(D^-(\pi;16)<1/3\).

**(d) Proposed arithmetic input.** The first \(s\) central-binomial summands are the first \(s\) moments of a positive measure on \([0,1/4]\). A Chebyshev polynomial converts them into a rational interval for \(\pi^2\) of width \(O((7+4\sqrt3)^{-s})\). The published irrationality measure for \(\pi\) then excludes separate moving denominators through \(2^{8s/45}\), or a shared denominator through \(2^{4s/15}\), for these enclosures. Both bounds hold for all sufficiently large \(s\).

**(e) Strongest counterexample.** Fix only a divisor \(M\) of the initial numerator lattice \(E_n\). If \(16^L\le E_n/M\), *every* length-\(L\) hex word is realized by an exact translated chain preserving those congruences and all true subsequent BBP tails. A sufficiently fine moving square origin admits the very same real. At fixed true origins any finite collection of strict joint enclosures also contains a real eventually using only a prescribed pair of digits. These statements have different quantifiers (§3).

**(f) Smallest useful success.** **Paper proof.** The stronger moving-origin exclusion applies to \(\pi\) itself. For every power of four the exact minimum limiting discrepancy among two-quaternary-digit tails is \(2/3,1/3,1/2\) according as the two digits differ by \(1,2,3\). The general linear Lean descent constant is optimal even along actual radix orbits at arbitrarily small discrepancy. Grouping also gives an aligned base-36 local word law for the Stoneham constant \(\alpha_{3,5}\). The proofs and the finite observations have separate evidence below.

The source revision examined was fb72071421ae0f843a0f461b8b4a63b7a3ffc7c8. All digits below are fractional digits, with the terminating convention for rationals. \(T_b x=\{bx\}\) on the circle. Intervals used for digit counts are half-open. The only number-theoretic **External input** for the height exponent is the bound of Zeilberger and Zudilin. The native identity for \(\pi\) is the classical BBP formula. [Zeilberger–Zudilin, revised paper](https://arxiv.org/pdf/1912.06345) · [Bailey, formula (1)](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf)

## 1. A sharp target test for a signed row

Write \(a_j=4/(8j+1)-2/(8j+4)-1/(8j+5)-1/(8j+6)\),
\(H_n=\sum_{j=0}^n16^{n-j}a_j\), and \(T_n=16^n\pi-H_n\) for \(n\ge0\). The letter \(h=\lfloor16\{H_n+T_n\}\rfloor\) encodes the base-4 digits at positions \(2n+1,2n+2\), in that order. In the head one may replace each \(16^{n-j}\) separately by its residue modulo \(8j+r\) before applying its signed weight. This changes the sum by an integer. Taking absolute values of the four contributions would lose this identity.

For a prescribed \(d\), let \(A_d=\{4d+j,4j+d:0\le j<4\}\). Its two four-element parts intersect at \(5d\). For a pair \(S=\{s,t\}\), write \(B_S=\{4i+j:i,j\in S\}\). Let \(U\) be \(A_d\) or \(\{0,\ldots,15\}\setminus B_S\). Its circle length is respectively \(7/16\) or \(12/16\), counting each letter once. Infinitely many aligned hits are equivalent to infinitely many occurrences of \(d\), or respectively to infinitely many occurrences outside \(S\). At least three recurrent digits means the latter assertion for **all six** pairs.

**Paper proof.** Set \(\ell_j=225/(120j+218)^2,\ u_j=(8j+9)^{-2}\). The strict Phase 50 window gives, at any lookahead \(m\ge0\),

\[
 P_{n,m}+16^{-m}\ell_{n+m}<T_n<P_{n,m}+16^{-m}u_{n+m},\qquad
 P_{n,m}=\sum_{j=1}^{m}16^{-j}a_{n+j}.
\]

Denote these ends by \(l,u\). This includes the entire omitted tail. Its width is exactly \(16^{-m}(u_{n+m}-\ell_{n+m})\); the Phase 50 margin recurrence makes the windows nested. Use maximal **cyclic** runs of \(U\), lifting each run to \([\alpha,\beta)\) with \(\beta>\alpha\), allowing \(\beta>1\). The exact set of head phases guaranteeing a hit for **every** tail in \((l,u)\) is the union, modulo one, of the closed intervals

\[
 [\,\alpha-l,\ \beta-u\,]\quad\text{for runs with }\alpha-l\le\beta-u.
\]

Indeed the connected open lifted row interval must fit in one translated run, and both endpoint equalities are allowed. Any head outside the union admits a tail in the stated window that misses the target. This is sharp for the window information. For an explicit seam split put \(v=\{\alpha-l\}\) and \(w=v+\beta-u-(\alpha-l)\). Use \([v,w]\) if \(w<1\), and \([v,1)\cup[0,w-1]\) otherwise. In particular \(w=1\) includes phase zero. Equivalently, with \(p=\{H_n\}\), enumerate the integers from \(\lfloor16(p+l)\rfloor\) through \(\lceil16(p+u)\rceil-1\) and reduce them modulo 16. This also handles \(15\to0\) and exact grid endpoints in tests. As \(m\) grows the width tends to zero. Irrationality of \(\pi\) puts the true value off the grid at every fixed row, so the individual digit test terminates. The same formula at radix \(16^L\) certifies \(L\) consecutive rows with one common tail.

## 2. A square enclosure from the same number of terms

**Paper proof.** Put \(m_j=18/((j+1)^2\binom{2j+2}{j+1})\), \(j\ge0\). Then \(\pi^2=\sum_{j\ge0}m_j\), by the arcsine identity proved in the Phase 51 note. More precisely \(m_j=\int z^j\,d\nu(z)\), where \(\nu\) is the image of \(18(1-t)\,dt\,dx\) on the unit square under \(z=xt(1-t)\). Integrating first in \(x\) gives \(1/(j+1)\), and the beta integral of \(t^j(1-t)^{j+1}\) gives \(j!(j+1)!/(2j+2)!\). Thus \(\nu\) has mass 9, support in \([0,1/4]\), and \(\pi^2=\int(1-z)^{-1}\,d\nu\). [Square identity and independent term-ratio bound, §4](../phase51/w1-de-classical-labs-astra.md)

Let \(T_s^{\rm Ch}(\cos\theta)=\cos(s\theta)\), \(t_s=T_s^{\rm Ch}(7)\), and

\[
 Q_s(z)=\frac{t_s-T_s^{\rm Ch}(8z-1)}{1-z},\qquad
 M_s=\int Q_s(z)\,d\nu(z).
\]

The numerator vanishes at \(z=1\). Hence \(Q_s\) is an integer polynomial of degree \(s-1\) for \(s\ge1\), and \(M_s\) uses exactly \(m_0,\ldots,m_{s-1}\). The verifier uses \(Q_0=0,\ Q_1=8,\ Q_{s+1}=2(8z-1)Q_s-Q_{s-1}+16t_s\). Integration of \((t_s\pm1)/(1-z)\) as upper and lower bounds gives

\[
 L_s=\frac{M_s}{t_s+1}<\pi^2<\frac{M_s}{t_s-1}=U_s,\qquad
 t_s=\frac{\rho^s+\rho^{-s}}2,\quad \rho=7+4\sqrt3.
\]

Strictness follows from positive mass away from the finitely many extrema of the Chebyshev polynomial. The width \(2M_s/(t_s^2-1)\) is \(O(\rho^{-s})\), since \(M_s\le(t_s+1)\pi^2\). The normalized residual has least possible sup norm \(1/t_s\) among polynomials of degree at most \(s\) with value 1 at \(z=1\). A strictly smaller norm would force its difference from \(T_s^{\rm Ch}(8z-1)/t_s\) to change sign between every two adjacent extrema and to vanish also at 1, exceeding the degree. This optimality concerns uniform residuals on the entire support interval.

At the same native shift \(n\) as §1, compute \(p=\lfloor\sqrt{\lfloor16^{2(n+1)}L_s\rfloor}\rfloor\). If \(16^{2(n+1)}U_s\le(p+1)^2\), the square certifies \(p\bmod16\). The exponent \(n+1\) reads precisely the hex digit after shift \(n\). Equivalently a BBP lifted interval \((H_n+l,H_n+u)\) and the positive square-root interval \(16^n(\sqrt{L_s},\sqrt{U_s})\) constrain one common real; intersect before reducing modulo one.

### Moving rational origins

**Paper proof, using External input.** Write \(A_s=\sum_{j<s}16^{-j}a_j\), \(E_s=5\cdot16^{-s}\). Both \(\pi\) and \(y-u\) lie in \([A_s,A_s+E_s]\); the first inclusion follows from \(0<a_j<4\) and the geometric sum. Require also \(y^2-v\in[L_s,U_s]\). The origins \(u=a/b,\ v=c/d\) are reduced, \(b,d>0,\ |u|\le1\), and may be reselected at each depth. Let \(\eta=711/100\). For every \(u\ne0\) and all sufficiently large \(s\),

\[
 C b^{-2\eta}d^{-\eta}
 \le |2u\pi+u^2-v|
 \le 10E_s+U_s-L_s=O(\rho^{-s}).
\]

The upper bound follows by subtraction and \(|y+\pi+u|<10\). For the lower bound the rational \(r=(b^2c-a^2d)/(2abd)\) has reduced denominator at most \(2|a|bd\). Since \(\mu(\pi)<\eta\), there is \(c_0>0\) with \(|\pi-P/Q|\ge c_0Q^{-\eta}\) for every reduced rational. Multiply by \(2|a|/b\) and use \(1\le |a|\le b\). If \(u=0,\ v\ne0\), use \(1/d\). For a shared denominator \(Q\), write \(u=A/Q,\ v=C'/Q\). The denominator of \((C'Q-A^2)/(2AQ)\) is at most \(2|A|Q\); this gives the stronger lower bound \(\gg Q^{-2\eta}\).

Consequently all sufficiently late joint realizations have \(u=v=0\) for separate \(b,d\le2^{8s/45}\), or shared \(Q\le2^{4s/15}\). In both cases the growth exponent in the product of heights is \(474/125\), and \(2^{474}<(139/10)^{125}<\rho^{125}\). More precisely, these exact exponents \(8/45\) and \(4/15\) require \(\mu(\pi)<45\log_2(7+4\sqrt3)/24\approx7.1249\), so only the Zeilberger–Zudilin bound \(\mu(\pi)\le7.103205334137\dots\) currently meets this threshold (with a margin of roughly \(0.02\); earlier bounds such as Salikhov's \(7.6063\) or \(\eta=8\) yield smaller exponents). The theorem is unconditional in its conclusion; the proof imports the published irrationality measure. No effective last exceptional \(s\) is asserted. Even with the *original* Phase 52 intervals, whose square width is \(12\cdot4^{-s}\), the same proof with \(\eta=7.11\) permits separate \(2^{3s/32}\) and shared \(2^{9s/64}\), since the corresponding product exponent is \(6399/3200<2\). This specifies which improvement uses a changed square enclosure. The true origins survive every depth and determine no recurrent digit by this argument. [Published irrationality-measure bound](https://arxiv.org/abs/1912.06345)

## 3. What partial congruences and shifted rows permit

**Paper proof.** Let \(E_n^\ast=\mathop{\rm lcm}_{0\le j\le n}\operatorname{den}(a_j)\), write \(P=E_n^\ast H_n\in\mathbb Z\), and prescribe the true residue of \(P\bmod M\) for any \(M\mid E_n^\ast\). This includes a collection of compatible prime-power data via its least common multiple. Put \(q=E_n^\ast/M\). The completions modulo \(E_n^\ast\) give exactly the phases

\[
 \{16^n\pi+j/q\},\qquad 0\le j<q .
\]

For any one completion take \(y=\pi+j/(16^n q)\), adding \(j/q\) to the first head and \(16^i j/q\) to the head \(i\) rows later. Every signed BBP increment and every *exact* future tail is preserved. At row \(n+i\) the change in its integer numerator is a multiple of \(M\), because \(E_n^\ast\mid E_{n+i}^\ast\). This models the congruences of the **combined numerator**. Individual true summands at all denominators, or the entire true numerator, specify more information.

A word of length \(L\) is one interval of width \(16^{-L}\). Its exact number of completions is \(\lfloor q/16^L\rfloor\) or \(\lceil q/16^L\rceil\), by counting a shifted \(q\)-grid. Thus all words occur among the completions iff \(q\ge16^L\); the converse is pigeonhole. Gaps of unobserved intermediate rows do not defeat the construction: prescribe a full word through the last tested row. In particular all \(9^L\) words avoiding \(A_d\), or all \(4^L\) words staying in \(B_S\), are possible in that regime. The exact scale here is the number of *unfixed* residues.

**Sharp single-row obstruction (Paper proof with Finite certificate for small integers).** Even one missing nontrivial factor, \(q>1\), prevents these congruences and the exact tail from forcing a hit in **any specified** \(A_d\). For each odd \(q\ge5\) every such grid contains both hits and misses for each \(A_d\); for every odd \(q\ge7\) this holds for each pair-exit mask as well. Both mixing thresholds are sharp uniformly over the grid offset. The oddness follows by combining the signed terms into \(a_j=(120j^2+151j+47)/((8j+1)(2j+1)(8j+5)(4j+3))\). For \(q\ge16\), each hex cell contains a completion. In the remaining odd cases the possible hit counts, including boundary cases, are exactly

\[
 C_i(U,q)=\sum_{j=0}^{q-1}{\bf1}_U\!\left(\left\lfloor(i+16j)/q\right\rfloor\bmod16\right),\qquad 0\le i<16.
\]

Indeed translating the grid by \(1/q\) permutes it; on this period each floor is constant in the half-open bins of width \(1/(16q)\). At \(q=3\) the range for every \(A_d\) is \(0,\ldots,2\) in the sense of minimum and maximum. At \(q=5\) its extrema are 2 and 3 for end digits, 1 and 4 for inner digits. For each of \(q=7,9,11,13,15\), all ten masks have minimum at least 1 and maximum at most \(q-1\), by the displayed finite sum. For \(q=3,5\) each pair-exit mask has a translate with all completions inside it. For example with \(S=\{0,1\}\) and \(q=5,\ i=14\), the letters are \(2,6,9,12,15\). This sharpness example concerns the possible grid offset. The impossibility for \(q\ge7\) holds at the actual offset of every BBP row satisfying the hypothesis.

For the same real \(y\) at all those shifts, take any integer \(D\ge\lceil1/(U_s-L_s)\rceil\). The closed interval \([y^2-U_s,y^2-L_s]\) contains a \(c/D\); take it as \(v\). The one square origin works after scaling at **every** tested row of this word for that depth \(s\). This allows large denominators, in contrast to the hypothesis of §2. The construction does not supply a single translate avoiding forever for true fixed origins.

There is a different finite-depth obstruction even at origins zero. The strict true BBP and square intervals at finitely many shifts and depths pull back to a common open neighborhood of \(\pi\), by continuity and positivity. This neighborhood contains an entire sufficiently deep hexadecimal cylinder, including a real with any prescribed infinite two-symbol quaternary continuation (choose a nonterminating, non-eventually-3 continuation to avoid endpoint ambiguity). The constraints fix the actual numerators at their observed shifts. The avoidance may start *after* them. Intersecting all depths can leave only \(\pi\); exchanging the finite and infinite quantifiers here would assume the desired digit theorem.

## 4. Audit of extreme interval discrepancy

**Verdict: proved as written.** For \(b\ge2,\ k\ge1,\ N\ge0,\ x\in\mathbb R\), let \(D_N(x;b)\) be the supremum of absolute frequency errors over all half-open intervals in \([0,1]\), at shifts \(0,\ldots,N-1\). For \(N>0\) write \(\mu\) for the empirical measure of \(T_{b^k}^j x,\ j<N\). The empirical measure of the first \(kN\) shifts in base \(b\) is

\[
 \frac1k\sum_{r=0}^{k-1}(T_b^r)_*\mu .
\]

The preimage of \([a,c)\) in summand \(r\) consists of the \(b^r\) intervals \([(i+a)/b^r,(i+c)/b^r)\). Their discrepancy errors add exactly and their lengths sum to \(c-a\). Thus, with \(D=D_N(x;b^k)\),

\[
 D_{kN}(x;b)\le \frac1k\sum_{r=0}^{k-1}\min(1,b^rD)
 \le C_{b,k}D,\qquad C_{b,k}=\frac{b^k-1}{k(b-1)}.
\]

The first bound clips each probability error separately. The final inequality is the Lean theorem. At \(N=0\) Lean's frequency convention gives discrepancy 1 in each base and \(C_{b,k}\ge1\). The bounded number of leftover shifts changes a positive-length prefix frequency by at most \(k/(kN)\); thus the same continuous increasing bounds apply to \(D^+\) and \(D^-\), the limsup and liminf. This uses all starts in the smaller radix, including words crossing a coarse-digit boundary. A coarse first-digit histogram alone cannot control arbitrary intervals. For example the repeated base-4 word 0123 has uniform coarse single letters while its overlapping orbit measure has finite support. [Discrepancy definition](../../NormalityChecker/BinaryDiscrepancy.lean#L11) · [Frequency convention](../../NormalityChecker/Basic.lean#L18) · [Lean counting proof](../../NormalityChecker/DigitMassTransfer.lean#L2417)

**Conditional.** The linear bound gives \(D^+(x;b)<1\) if \(D^+(x;b^k)<1/C_{b,k}\), and \(D^+(x;b)<1/b\) if \(D^+(x;b^k)<1/(bC_{b,k})\). For \(b=k=2\) these thresholds are \(2/3\) and \(1/3\). The clipped expression then equals \((D+\min(1,2D))/2\); every \(D^+(x;4)<1\) already gives \(D^+(x;2)<1\). The coarser bound \(1-(1-D)/k\) is also proved in the repository. These are sufficient conditions. [Complementary Lean inequality](../../NormalityChecker/ClassicalBarriers.lean#L141)

### Sharpness on actual radix orbits (Paper proof)

For every \(b,k\) and \(\delta>0\) there are reals for which both discrepancies converge, the limiting coarse discrepancy is positive and arbitrarily small, and the limiting fine/coarse ratio is at least \(C_{b,k}-\delta\). This addresses the possible restriction from orbit consistency in the linear inequality. The case \(k=1\) is immediate, for instance by a small bias in independent base-\(b\) digits. Take \(k\ge2\), \(B=b^k\), \(T=T_B\).

Fix a large \(J\). Choose \(0<a<c<1\) whose forward \(T_b\)-orbits are disjoint and aperiodic, avoiding the seam (the excluded coincidences form a countable union of lines in the square). For every \(y=(i+a)/b^r,\ 0\le r<k,\ 0\le i<b^r\), prescribe \(g(T^j y)=-1\) for \(0\le j<J\). Use \(+1\) at the analogous points for \(c\). There exists a continuous piecewise linear \(g\) on the circle, with \(B\)-adic breakpoints, \(g(0)=0,\ |g|\le1\), meeting those prescriptions and satisfying

\[
 \sum_{h=0}^{B-1}g((z+h)/B)=0\quad(0\le z<1).
\]

To construct it, group the prescribed points by their image \(z\) under \(T\). At \(j=0\) a fiber contains \(b^r\) required points of one sign. At \(j\ge1\) the \(i\)-choices have collapsed to one point. The fiber centers are \(T_b^{k(j+1)-r}a\) or \(T_b^{k(j+1)-r}c\); the exponents identify the pair \((j,r)\). Thus every fiber prescribes \(m\le b^{k-1}\le B/2\) copies of a single sign \(\sigma\). Around each of the finitely many centers take disjoint intervals away from the seam and use a piecewise linear bump with \(B\)-adic breakpoints, height 1 on a neighborhood of the center. Pull it back on the \(B\) branches with weights \(\sigma\) on those \(m\) lifts and \(-m\sigma/(B-m)\) on the rest. The sums vanish identically. Its derivative \(f=g'\) is constant on sufficiently fine \(B\)-adic cells, has integral zero, and its \(B\) branch values sum to zero almost everywhere.

Choose a block length \(p>J\) arbitrarily large after constructing \(g\), so \(f=f_h\) on each radix-\(B\) cell numbered \(h<B^p\) of length \(B^{-p}\). Independently concatenate length-\(p\) blocks of digits with probabilities \(B^{-p}(1+\epsilon f_h)\), where \(0<\epsilon\|f\|_\infty<1\). These define a probability law \(\mu_0\) with no atoms. Upon deleting the first digit of a block, the remaining suffix is exactly uniform: the marginal is the sum over its \(B\) possible first digits, whose \(f\)-values sum to zero. It is independent of the following blocks. The phase-averaged law \(\mu=p^{-1}\sum_{i=0}^{p-1}(T^i)_*\mu_0\) is invariant under \(T\). Almost every generated real has its \(T\)-orbit distributed according to \(\mu\). Indeed for each fixed cylinder and block phase the indicators depend on a bounded number of independent blocks; splitting them into finitely many separated subsequences gives the ordinary strong law. Intersect over the countable cylinders. Continuity of the limiting distribution function gives uniform convergence of empirical distribution functions by a finite mesh, hence convergence of extreme discrepancy. The fine-radix limiting law is the average of the \(k\) pushforwards from §4 and is also atomless.

For a law \(\nu\) write \(V_\nu(x)=\nu([0,x))-x\), and set \(V=V_{\mu_0}\). For \(x\) in cell \(h\), summing the completed block probabilities and taking the conditional fraction inside the last cell gives

\[
 V(x)=\epsilon g(x)+B^{-p}(1+\epsilon f_h)V(T^p x).
\]

Hence \(\|V/\epsilon-g\|_\infty\le e_p=2B^{-p}/(1-2B^{-p})\). A shift by \(i=1,\ldots,p-1\) presents \(p-i\) uniform digits followed by \(\mu_0\). Its distribution-function error is \(B^{-(p-i)}V(T^{p-i}x)\). Consequently

\[
 pV_\mu(x)=\sum_{j=0}^{p-1} B^{-j}V(T^j x).
\]

Put \(K=(1-B^{-1})^{-1}\). Everywhere \(|pV_\mu/\epsilon|\le K(1+e_p)\). At every prescribed **starting** endpoint \(y\) with sign \(\sigma\), the first \(J\) values of \(g\) have that sign and magnitude 1, so
\(\sigma pV_\mu(y)/\epsilon\ge K(1-2B^{-J}-B^{-p}-e_p)\). The discrepancy of the coarse law is the oscillation of \(V_\mu\), at most \(2\epsilon K(1+e_p)/p\). The error for the single interval \([a,c)\) of the fine law adds one positive difference of endpoint values for each of the \(\sum_rb^r\) inverse intervals, divided by \(k\). Its ratio to coarse discrepancy is therefore at least

\[
 C_{b,k}\,\frac{1-2B^{-J}-B^{-p}-e_p}{1+e_p}.
\]

Choose \(J\), then \(p\), then arbitrarily small \(\epsilon>0\). This proves sharpness at zero. It makes no assertion that the clipped bound is optimal at every positive discrepancy. As a separate finite example, the base-4 period of \(43/257\) has length 8 and the fine/coarse discrepancy ratio over complete periods is \(943/696>1\).

## 5. Digit statistics that survive grouping

**Paper proof.** If \(p_h\) is the frequency of hex letter \(h\) in the first \(N>0\) aligned pairs, the frequency of quaternary \(d\) in the first \(2N\) places is exactly

\[
 f_d=\tfrac12\bigl(p(A_d)+p_{5d}\bigr).
\]

The diagonal correction counts pairs contributing twice. For a digit test in an arbitrary smaller radix \(b\), set \(w_h=\#\{\text{copies of }d\text{ in the padded }k\text{-digit word }h\}\). The exact statistic is \(k^{-1}\sum w_hp_h\), with uniform mean \(1/b\). Partition the integer superlevel sets of \(w\) into cyclic runs. The number of runs counted over levels above the minimum is \(V_+(w)=\sum_h(w_h-w_{h-1})_+\), with cyclic indices. A wrapping run has the same absolute frequency error as its nonwrapping complement. Each run therefore costs at most one \(D_N(x;b^k)\), giving

\[
 |f_d-1/b|\le V_+(w)D_N(x;b^k)/k .
\]

For two places \(V_+=b+1\) for interior digits and \(b\) for the two end digits (one start and one end of the row/column runs cancel at an end digit). In binary, for all \(k\), the ones weight is popcount. Its only positive cyclic jumps occur by one at odd \(h\); the zero weight has the same positive variation. The factor is thus \(2^{k-1}/k\), in particular **1** at \(k=2\). This improvement for digit frequencies coexists with the sharp \(3/2\) for all intervals.

### Exact discrepancy obstruction for a two-letter tail

**Paper proof.** Fix \(S=\{s,t\},\ 0\le s<t\le3,\ \Delta=t-s\). For each \(h\ge1\), eventual use of \(S\) implies

\[
 D^-(x;4^h)\ \ge\ G_\Delta=\max(1-\Delta/3,\ \Delta/6).
\]

Equality is possible simultaneously for **all** \(h\), with actual limits. Indeed the compact set of permitted suffixes is
\(K_S=\{s/3+\Delta\sum_{i\ge1}\xi_i4^{-i}:\xi_i\in\{0,1\}\}\).
Its complement on the circle has the outer gap of length \(1-\Delta/3\), and the gap between its two first-level pieces has length \(\Delta/6\). Subsequent internal gaps are scaled by powers of \(1/4\). The orbit eventually stays in \(K_S\), identifying 1 with 0 at the seam. Taking interior subarcs and using complements for wrapping arcs proves the lower bound.

For sharpness choose independent fair \(\xi_i\) (or explicitly take \((\xi_i)\) to be any binary-normal sequence, such as the binary Champernowne sequence; binary normality implies aligned base-\(2^h\) normality for every \(h\ge1\), so the \(T_{4^h}\)-orbit of \(x=s/3+\Delta\sum_{i\ge1}\xi_i 4^{-i}\) equidistributes for the Cantor law for every \(h\ge1\) simultaneously, giving explicit two-digit witnesses over \(\{0,2\}\) or \(\{1,3\}\) at \(\Delta=2\) with \(D(x;4^h)\to 1/3\)). Almost surely for fair \(\xi_i\), and deterministically for any binary-normal \((\xi_i)\), the orbit measure in every radix \(4^h\) converges to this non-atomic law. At a support point with code \((\xi_i)\), its distribution function equals \(\sum_i\xi_i2^{-i}\) by lexicographic order. The centered distribution function has oscillation

\[
 \sum_{i\ge1}|2^{-i}-\Delta\,4^{-i}|.
\]

Extrema can be taken on the support: in the interior gaps the centered function interpolates linearly, and its values 0 at the two outer endpoints of the unit interval lie between its values at \(s/3,t/3\). For \(\Delta=1,2\) all summands before taking absolute values are nonnegative. For \(\Delta=3\) only the first is negative. The three answers are precisely \(2/3,\ 1/3,\ 1/2\). Thus \(D^-(\pi;16)<1/3\) would force a third recurrent quaternary digit. The strict threshold cannot be increased for arbitrary reals, even if every power of four is observed. Avoiding one prescribed digit also leaves its entire length-\(1/4\) first-digit gap; omitting an end digit leaves an outer circle gap of length \(1/3\).

**Conditional quantitative version.** For the true first \(N\) hex letters let \(e_N\) be the fraction outside \(B_S\). For every \(L\ge1\),

\[
 \liminf_{N\to\infty}e_N\ \ge\
 \frac{\bigl(G_\Delta-(1-\Delta/3)16^{-L}-D^+(x;16)\bigr)_+}{L}.
\]

To see this, allow an arbitrary tail after \(2L\) good quaternary places. The left and right ends of each depth-\(2L\) Cantor piece expand by \((s/3)16^{-L}\) and \((1-t/3)16^{-L}\) respectively to fill the cylinder. Across the chosen largest outer or first-level gap this leaves an empty subarc of the indicated length before subtracting discrepancy. Thus every orbit hit in that subarc forces a bad hex letter among the following \(L\). One bad letter can account for at most \(L\) starts, and the last \(L-1\) extra positions cost \(O(L/N)\) at fixed \(L\). Endpoint subarcs give the same bound by taking limits. At least half the resulting hex escape fraction is a lower bound on the quaternary escape fraction. No hypothesis \(D^+(\pi;16)<G_\Delta\) is established here.

### An aligned local word law for a second constant

**Paper proof.** Let \(\alpha_{3,5}=\sum_{i\ge1}(5^i3^{5^i})^{-1}\), \(q_k=5^k\), \(J=\lfloor\log_3 k\rfloor\), and \(M_k=\lfloor J\lfloor\log_2 J\rfloor/4\rfloor\) for sufficiently large \(k\). The Phase 52 arithmetic theorem gives, for each fixed base-six word, its uniform overlapping frequency in the last \(M_k\) digits at shifts before \(q_k\), in natural density over levels \(k\). Fix \(h\ge1\) and take **only** starts in a specified phase modulo \(h\) in that suffix. Group into \(h\)-digit packets. Every fixed word of \(\ell\) packets then has frequency \((6^h)^{-\ell}\) in natural density, normalized by the number of packets wholly inside the suffix. This holds simultaneously for all \(h\) phases at each fixed \(h\). In particular each of the 36 genuinely aligned base-36 digits occurs more than \(M_k/100\) times there on a density-one set of levels; the standard alignment uses even base-six shifts. [Arithmetic input and precise suffix, §1](../phase52/w1-de-e-pi-stoneham-astra.md)

Here the passage from all starts to one residue class uses arbitrarily long word statistics. For a fixed packet word take a sliding window of \(W\) ordinary digits, \(W\to\infty\) after taking level limits. In independent uniform digits the count in each residue class, divided by \(W/h\), tends in probability to \(6^{-h\ell}\). Its expectation differs by \(O_{h,\ell}(1/W)\) after normalization, and its variance is \(O_{h,\ell}(1/W)\), since disjoint word tests are independent. The fraction \(p_W\) of width-\(W\) strings bad in *any* phase tends to zero at each fixed tolerance. For fixed \(W\) the arithmetic theorem applied to the finite list of width-\(W\) strings gives actual bad-window fraction tending in density to \(p_W\). Average the good-window estimates over **all** sliding starts while selecting the same global residue class inside each window. Each interior occurrence is counted \(W-h\ell+1\) times, with \(O(W^2)\) total endpoint error. First let \(k\) grow and then \(W\) grow; the bad-window fraction and normalization errors vanish. This proves the aligned law at the stated growing suffix length. The result concerns selected parts of arithmetic gaps. Global base-36 normality does not follow.

## 6. Finite certificate and review

The [standalone verifier](../../scripts/phase53_pi_radix_bbp_astra.py) uses Python integers and fractions. Local replay on CPython 3.13.13 used these commands.

~~~sh
python -I -B scripts/phase53_pi_radix_bbp_astra.py
python -I -B -O scripts/phase53_pi_radix_bbp_astra.py
~~~

Both exited 0, with empty stderr and byte-identical 517-byte ASCII stdout, LF terminated. SHA-256 of the raw script was **1e8e6cf1373ffcbd6b2fdc0ad890ae990b3711035436d23e5fee845b2c67471b** before and after replay. SHA-256 of complete stdout was **e06bb4f9c8247c74d6c7d802a9b45a0617946424eb4896e4f9ead56e87e1aee9**. The embedded AST audit and an external parse found zero true divisions, assertions and float/complex literals. The script uses no float constructors or float-valued mathematical functions.

- **Finite certificate.** The true signed modular heads, the lifted BBP sums and the independent square enclosures agree at shifts \(0,\ldots,95\). Three lookahead terms refine the strictly positive remainder. The 112-moment square is checked against 256 unaccelerated terms, as are seven smaller moment enclosures. At lags 1, 3, 9 all 275 full intervening words agree. For \(d=0,1,2,3\) the 96 native rows hit \(A_d\) respectively 56, 36, 45, 35 times. Pair exits in lexicographic order are 72, 64, 68, 75, 82, 79. All ten eroded masks are also compared against direct cell enumeration at 256 head phases and three windows, including seam and equality cases.
- **Finite certificate.** At \(n=16,\ M=255255\), direct projection of all signed raw denominators recovers the combined numerator modulo each of \(3,5,7,11,13,17\). The \(627235970571758494628488717460220825\) unfixed completions allow every two-letter word. For each of the 256 words the script constructs a BBP translation and a rational square translation whose rigorous interval inequalities hold for the same real. This is a test of free origins. All 1,120 small-grid counts for odd \(3\le q\le15\), 16 offset bins and ten masks are checked against the threshold claims.
- **Finite certificate.** Exactly 5,184 rational-orbit prefixes exercise the clipped inequality at \((b,k)=(2,2),(2,3),(3,2),(4,2)\), including ties and terminating orbits. The period-8 example gives \(943/696\). In the sharpness construction \(a=1/103,\ c=1/101,\ J=5,\ p=13\) give 20 compatible fibers and a rigorous ratio floor above \(149/100\). This last test verifies parameters of the proof bound. It does not sample a random infinite real.
- **Finite certificate.** All six pairs satisfy the oscillation formula at depths 1, 4 and 8 including the exact remaining tail. Positive variation is checked for binary weights through \(k=9\) and two-place weights at bases 2, 3, 4. The Stoneham check independently bounds the positive series tail at levels 3 and 4 and checks the 58 wholly contained pairs across the two alignments of their last 30 base-six places.

**Review provenance.** Self-review checked signed residues, open-tail endpoint equalities, the common-real quantifier, moment indices, the reduced-denominator loss, phase consistency of the sharpness construction, and the order of the two limits in the Stoneham transfer. Self-review and cross-model review are not independent human peer review. The new universal statements have evidence label **Paper proof**. The digit-recurrence and normality questions for \(\pi\) remain **Open**; no benchmark status was changed.
