# Phase 62 Wave II · The lag-six test and the native carry for ln 2

**Paper proof.** The [B1 group and lag-six arguments](w1-b1-ln2-pairs-sol.md) and the [B2 rounded-difference equivalence and carry test](w1-b2-ln2-adversarial-astra.md#7-a-minimal-arithmetic-target-and-the-wave-ii-exchange) are **proved as written**, with the stated external hypothesis where used. The stronger inference from the clock and the denominator bound to native recurrence or a discrepancy gap is **refuted**. A single fixed total can miss natively everywhere, have discrepancy tending to one and approach equality in the group inequality even with its native term zero. Its lag-six matching can grow arbitrarily slowly subject to divergence.

**Paper proof using External input.** On every sufficiently late proportional window for literal ln 2 there are arbitrarily many disjoint lag-six pairs at circular lift distance at least **seven**, each also distinguishing two rounded differences at offset zero or one. A separate alternative forces native matches or a restricted set of jumps. Only returns to a modal lift and jumps of size at least **ten** need be charged. The native term can be restricted to three-match rows with matched digit 0, and separately to those with matched digit 3. The finite state calculations used below are supplied as **Finite certificate** with their full recursions.

**Open.** Neither \(D^-(\ln 2;4)<1\) nor unbounded genuine column-0 hits follows. There is no new Kernel-verified or Lean-supported paper proof claim or benchmark change. Cross-model review is not independent human peer review.

## 1. Hypotheses and audit

Let \(S=\sum_{a\ge1}2^{-3^a}/3^a\), let \(X\) denote the total, and set \(R=X-S\). At start \(n\ge0\) use \(i=2n\), \(g=\{4^nS\}\), \(r=\{4^nR\}\), \(u=\{4^nX\}\) and
\[
 G=\lfloor36g\rfloor,\qquad B=\lfloor36r\rfloor,\qquad V=(G+B+1)\bmod36.
\]
Put \(k=V\bmod12\), \(t=G\bmod3\), \(a=\lfloor4\{36g\}\rfloor\), \(b=\lfloor4\{36r\}\rfloor\). A modal row has \(k=0\). A triple row has \(3\le k\le9\) and exactly three matching shifts. Write \(|x|_{36}\) for distance to \(36\mathbb Z\). The update and phase error are
\[
 G'=4G+a,\quad B'=4B+b,\quad V'=4V+a+b-3\pmod{36},
 \qquad |36u-V|_{36}<1.
\]
These follow by differencing floors and adding the two fractional residuals. The strict error uses the irrational clock, also implied by its uniform distribution.

**External input.** For a fixed total, (K) means that for every finite set \(D\) of primes and every \(\epsilon>0\), for every sufficiently large \(Q\) and all integers \(P\),
\[
 |X-P/Q|>s_D(Q) Q^{-2-\epsilon},\qquad
 s_D(Q)=\prod_{\ell\in D}\ell^{v_\ell(Q)}.
\]
[Krisman, Theorem 1.1, v1, p. 2](https://hexagonmath.org/pdf/2612.00577v1#page=2) has exactly these quantifiers including unreduced fractions for \(X=\ln2\) and each fixed rational translate. The threshold depends on the total. We use the preprint as an external theorem.

**Paper proof.** A packet \(B_q\), \(q=3^A\ge27\), comprises \(n=(q+1)/2+j\), \(0\le j<q\). Its first \(\lfloor q/8\rfloor\) rows form \(W_q\). Put \(p=q/9\). We use the [B2 clock estimate](w1-b2-ln2-adversarial-astra.md#2-exact-periods-and-incomplete-sums). The finite phase is \((-4^j\bmod q)/q\), with positive omitted tail below \(1/q\) and exact rank \(G\). Indeed the scaled tail in rank units is \(<7/q\) against grid clearance \(\ge9/q\). The phase count in any interval on any contiguous part of the packet is length times interval measure with error \(O(\sqrt q\log^2 q)\), uniform in the interval. Thus every fixed clock cylinder occurs with its length frequency on proportional windows (length bounded below by a positive fraction of the terminal index). The estimate also applies to the slowly shrinking intervals in §4.

| Obligation | Verdict and dependency |
|---|---|
| Physical comparison and same-label groups | Passed by the integer identities below for every total |
| Lag six, three-match divergence and rounded exceptions | Passed under (K) by expansion, the clock estimate and the absolute floor clearance |
| Absolute head and carry | Passed using the unadjusted prefix on the same starts in §2 |
| Uniformity in moving origins | Failed by the freeze in §4 |
| Positive minimum fraction or unbounded native hits for the literal origin | Open after the fixed-origin and absolute tests |
| [Hail comparison](w1-hail-engine-sol.md#literal-ln-2-and-five-control-origins) | Finite certificate on the stated packets only |

For \(j_*=0,3,6\) the label is \(G\div3\bmod4\), with \(\div\) denoting floor division. The compared digit is \((B-4j_*)\div9\bmod4\). They match just when
\[
 t+1\le k\le t+9,\qquad j_*=3((V\div12-G\div3)\bmod3).
\]
Indeed the native rank spans the nine consecutive values starting at \(9(G\div3\bmod4)\), and shifting by \(j_*/9\) changes the ranks by \(+4j_*,-4j_*\) modulo 36. Write \(H(j_*)\) for the respective counts, \(H=H(0)\), \(E=\sum H(j_*)\), and \(T\) for triple rows.

At the three indices \(j+(3l+s)p\), \(s=0,1,2\), for each \(0\le j<p,\ 0\le l<3\), the ranks rotate by 24 modulo 36 by \(4^p\equiv1+q/3\bmod q\). Equal lifts give either zero eligible rows or three with exactly one native hit. Let \(H_{=}\) count native hits in equal groups and \(J\) count unequal groups. Partitioning gives
\[
 T\le E\le 3(H_{=}+J)\le3(H+J).
\]
In particular \(H+J\ge\lceil T/3\rceil\) on full packets. No full group fits in \(W_q\). An unequal group supplies a disjoint pair at lag \(p\) or \(2p\), without a claim about lag six. For divergence of \(T\), a nonmodal row avoiding triples has \(k\in\{1,2,10,11\}\), cannot enter a mode, and at clock digit 1 its only quiet successor is 2. The next clock digit 0 then forces a triple. Consecutive modal lifts coincide by the update. Their centered phase errors of size below \(1/36\) multiply by four without wrapping. A run of length \(m\) thus gives \(\|3\cdot4^nX\|<4^{1-m}/12\). Under (K) with \(D=\{2,3\}\) this excludes proportional runs at late starts. Subdivide into any fixed number of proportional pieces and use a nonmodal row followed by clock word 10 within each. This also proves the inherited divergence of \(H+J\).

## 2. One absolute representation and a common set of starts

**Paper proof using External input.** Take \(X=\ln2\). Use \(s=q+1,\ e=3q-1\), \(L_e=\mathrm{lcm}(1,\ldots,e)\) and
\[
 M=\max(4q+4\,\mathrm{bitlength}(q)+96,\ e+\mathrm{bitlength}(L_e)+4),
 \quad l=\lfloor(M+3)/3\rfloor,\quad
 f=2\sum_{j=0}^{l-1}\frac{1}{(2j+1)3^{2j+1}} .
\]
Write \(s_m\) for the Stoneham prefix through slot \(m\), \(C_M=\sum_{j\le M,\,j\ge1}2^{-j}/j,\ U_M=2^{-M}/(M+1)\). As in [B2 §6](w1-b2-ln2-adversarial-astra.md#6-what-the-unadjusted-atanh-prefix-determines), the positive atanh tail is below \(3/(4(2l+1)9^l)<2^{-M-1}/(M+1)\), so \(0<f-C_M<U_M\). For the Taylor head \(Y_i\) through \(i\) scaled by \(2^i\) and excluding the core powers, with retained lcm \(E_i\), the signed absolute residual is
\[
 E_i\left(2^i(f-s_q)-\sum_{m=i+1}^M2^{i-m}/m-Y_i\right)
 =E_i2^i(f-C_M)\in(0,1/(16(M+1))).
\]
Replacing \(Y_i\) by \(Y_i+2^i\Delta\) subtracts \(E_i2^i\Delta\). A distinct fixed origin fails this test eventually. One lattice head passing at \(e\) is uniquely determined, since two candidates differ by integral residual units.

On these same rows the distance of \(2^i(X-cS)\) from the \(1/36\) grid, \(c=0,1\), is eventually \(>2^{-q/4}\). For \(i\le(3-1/12)q\) clear the grid and \(s_q\) with \(36q2^i\), and later use \(s_{3q}\) and \(108q2^{3q}\). With \(D=\{2,3\}\), \(\epsilon=1/120\), (K) gives scaled bounds \(\gg q^{-1-\epsilon}2^{-3\epsilon q}\) and \(\gg q^{-1-\epsilon}2^{-(1/12+3\epsilon)q}\). The scaled core tails are respectively \(O(2^{-q/12}/q)\) and \(O(2^{-6q}/q)\). Thus \(f,s_{3q}\) give the exact ranks and half-up decisions, including at the terminal row. With \(D_x=\lfloor4^{n+1}f\rfloor,\ D_s=\lfloor4^{n+1}s_{3q}\rfloor\), the native test is precisely
\[
 D_x-D_s-{\bf1}_{\{4^{n+1}f\}<\{4^{n+1}s_{3q}\}}
 \equiv G\div3\pmod4.
\]
The left side before reduction is the floor of the difference. It retains the borrow regardless of the separate last digits.

On packet interiors put \(P_n=\lfloor4^nf+1/2\rfloor,\ z_n=P_{n+1}-4P_n\). Use each packet's own \(f\). Write \(x_n=4^nX-P_n\). Then \(x_{n+1}=4x_n-z_n\) and \(x_n\in[-1/2,1/2)\). For other fixed totals use their own exact half-up decisions.

### Simultaneous separated pairs

**Paper proof using External input.** For each fixed \(h\ge1\) and any total satisfying (K), every late proportional window contains a number tending to infinity of disjoint configurations
\[
 \|4^n(4^h-1)X\|\ge2/9,\qquad |V_{n+h}-V_n|_{36}\ge7,\qquad
 (z_n,z_{n+1})\ne(z_{n+h},z_{n+h+1}).
\]
Use supports \(\{n,n+1,n+2,n+h,n+h+1,n+h+2\}\) wholly inside the window. The conclusion holds for \(h=o(|I|)\) varying once per window as well. For \(h=6\) the supports may all avoid activation cuts and return at the same activated residue modulo 105.

Indeed, let \(y_n=\|4^n(4^h-1)X\|\). Suppose \(y<2/9\) throughout a proportional block. Except at its last row, either \(y<1/18\) or \(7/36<y<2/9\) by \(y'=\|4y\|\). From the second interval \(y'=1-4y>1/9\), so the second regime persists up to the last step. There is a proportional subblock either expanding from zero by four, or expanding from \(1/5\) by minus four. At its first row \(n\) this gives \(\|c4^n(4^h-1)X\|\le5\cdot4^{1-m}\) for its length \(m\) and \(c=1\) or 5. By (K) with \(D=\{2,5\}\) the same norm is \(\gg_\epsilon 4^{-h-\epsilon(n+h)}\). Fix sufficiently small \(\epsilon\) for the subdivision. This is impossible even for \(h=o(|I|)\).

At separation \(2/9\), the lift distance exceeds \(36(2/9)-2=6\). Equal rounded words of length two would give \(|x_n-x_{n+h}|\le1/16\) by two steps of expansion, also impossible. Subdivide into arbitrarily many fixed proportional blocks, reserving \(h+2\) rows at each right end. For odd parts \(1,3,5,7\), a slot \(m=d2^v\) activates at \(m+v\), apart from excluded powers of three. Each ray has at most two internal activations for large \(q\), since eligible \(m\) range from \(q+1-O(\log q)\) to \(3q-1\). Work inside a longest uncut segment. The active numerator over 105 multiplies by four per row and \(4^6\equiv1\bmod105\).

Every configuration gives an exception to **each** constant word \(d=0,1,-1\) on its own support. The three individual counts and their minimum thus diverge even on \(W_q\). Summing disjoint contributions over complete packets gives growth divided by \(\log N\) tending to infinity for the prefix minimum. The proof excludes both a near-zero and a near-period-two obstruction. It gives no positive fraction.

### Direct discrepancy transfer

**Paper proof.** Write \(I_q=B_q\cup B_{3q}\), \(N=(9q+1)/2\). Count only the \(4q-2\) internal edges, omitting the seam. Let \(C_q\) be the least of the three counts of \(z_n\ne d\). With \(D_N\) the extreme interval discrepancy of the first \(N\) total phases,
\[
 1-D_N\ \ge\ \min\left(\frac15,\frac{C_q-1}{2N}\right).
\]
In particular \(\delta=\limsup C_q/(4q)\) implies \(D^-\le1-\min(1/5,4\delta/9)\). This direct transfer needs no modal histogram. The ceiling \(1/5\) is attained for the orbit of \(2/5\), alternating with \(3/5\) and having only \(z=\pm2\).

By complementing intervals, \(1-D_N\) is the infimum of \(\ell+v\) over circular arcs of length \(\ell\) missing \(Nv\) points. Consider cost \(<1/5\). Choose representatives of good phases in the arc centered at \(\alpha\in[-1/2,1/2]\). Every good consecutive pair \(y,y'\) has \(4y-y'=d\) for the same integer \(d\) within \(5\ell/2\) of \(3\alpha\), necessarily \(0,\pm1\). There is such a pair since \(v<1/5\). We have \(|y-d/3|\le\ell/3\) and \(|y'-d/3|\le4\ell/3\). For \(\ell<1/8\) both are the centered representatives, so \(C_q\le2Nv\). Otherwise a good triple suffices, since its first two members are each first in a good pair. Hence \(C_q\le3Nv+1\le2N(\ell+v)+1\) as \(v<1/5-\ell\) and \(\ell\ge1/8\).

Conversely, if \(C_q=o(q)\), the minimizing constants agree eventually by the common \(3q-1\) edges of successive tests. Geometric summation, including partial last packets and the omitted seams, gives \(o(N)\) prefix exceptions to one constant. Outside these and their preceding \(L-1\) neighbors, \(L\) successive equal differences give \(|x_n-d/3|\le(5/6)4^{-L}\). Take \(N\) to infinity before \(L\). The cost tends to zero. This reproves the two-packet equivalence. A **positive limsup** of the minimum fraction suffices.

## 3. Which jumps can substitute for a native hit?

Let \(J_d\) count internal adjacent jumps of circular size at least \(d\), distinct from the group count \(J\). Let \(R_9\) count jumps of size exactly nine **into** a mode. Let \(N_c\) count genuine column-0 hits with \(k=3\) or 9 and matched digit \(G\div3\bmod4=c\). The matched digit need not be the total's digit. Put
\[
 F=J_{10}+R_9+\min(N_0,N_3).
\]

**Paper proof using External input and the finite checks below.** Under (K), \(F\to\infty\) on every proportional window and \(F([0,N))/\log N\to\infty\). In particular \(F\le J_9+H\). The alternative discards every nine-jump ending outside the modes and most native hits. If native hits are bounded and modal returns are also bounded, disjoint jumps of at least ten grow superlogarithmically by choosing a parity.

Any first entry from outside the modes has \(k=3,6,9\) and \(a+b=3\), since \(4k+a+b-3=0\bmod12\). Its jump has size 9 or 18. Thus avoiding \(J_{10}+R_9\) preserves a nonmodal start. In each of arbitrarily many fixed subdivisions of the window, find a nonmodal row in the first half by (K). In the second half use the two length-14 clock tests below. Each test has positive clock measure, since \(G\) and \(m\) specified successive digits of \(\{36g\}\) define an interval of length \(1/(36\cdot4^m)\). Absent the charged jumps, both \(N_0\) and \(N_3\) occur within that subdivision. Summing over dyadic intervals gives the prefix result since the minimum is superadditive.

In fact \(F/|I|\to0\) iff the nonmodal fraction tends to zero along proportional windows. One direction follows by charging each event to a nonmodal endpoint. For the other, on a subsequence fix the minimizing digit \(c\). Embed a base-four cylinder of some fixed depth \(d\) inside its clock test. For a nonmodal start inspect \(K\) successive disjoint \(d\)-blocks of \(g\). Either one event occurs in the horizon of \(Kd\) steps or all blocks miss the cylinder. The limiting missed fraction is \((1-4^{-d})^K\) by clock uniformity for the fixed union of cylinders. Each event costs at most \(Kd\) starts and at most \(Kd\) terminal starts are lost. Send the window length to infinity and then \(K\) to infinity.

**Finite certificate.** For each row of this table start with all 33 nonmodal lifts. At each specified clock digit \(a\), discard the indicated native left endpoints. For all \(b=0,1,2,3\) retain \(V'=4V+a+b-3\bmod36\) if nonmodal and within the cap. Update \(G\) by \(4G+a\bmod36\). The terminal empty set proves the test. A return is already impossible at cap eight.

| Initial G | Clock word | Cap | Native endpoints discarded | Successive set sizes |
|---:|---|---:|---|---|
| 0 | 030300 | 8 | all | 29 22 18 11 7 0 |
| 0 | 030310 | 9 | all | 30 23 24 16 12 0 |
| 0 | 22202303102310 | 9 | only those counted by N₀ | 30 26 23 27 23 16 17 21 19 12 12 5 4 0 |
| 11 | 11131030231023 | 9 | only those counted by N₃ | 30 26 23 27 23 16 17 21 19 12 12 5 4 0 |

For unrestricted native deletion it suffices to start at \(G=0,1,2\). Adding \(3j\) to \(G\) and \(12j\) to \(V\) preserves native status and jumps, and after each step replaces \(j\) by \(4j\). Of \(3\cdot4^6\) rank and word tests exactly 240 kill all survivors at cap eight, and 84 at cap nine with no modal return. No shorter test kills all survivors under either rule. The [verifier](../../scripts/phase62_w2_ex_ln2_b_astra.py) enumerates this tree without pruning.

### Ten is best possible with the return term

**Finite certificate.** There is no killing word at cap ten even after deleting **all** native hits and modes. Normalize \(w=(V-12(G\div3))\bmod36,\ t=G\bmod3\). Begin at each \(t\) with all \(w\) outside \(\{0,12,24\}\cup[t+1,t+9]\). From a reachable set and clock digit \(a\), write \(4t+a=3j+t'\). Take the union over its members and \(0\le b<4\) of
\[
 w'=(4w+a+b-3-12j)\bmod36,\qquad |3w+a+b-3|_{36}\le10
\]
with the same exclusions at \(t'\). The queue of distinct pairs (residue, set) closes at 79 pairs, minimum size 16, after all four successors per pair. For \(G=0\) and seven successive zero clock digits, count paths starting at each legal lift using this recurrence with multiplicities. There are 133 feasible ordered endpoint pairs, each with at least two paths.

**Paper proof using this finite certificate.** For the actual clock, nonempty reachable sets at every depth give an infinite path by finite branching. Take disjoint occurrences of \(G=0\) followed by seven zero clock digits greedily. Their number in every proportional interval is linear by clock uniformity and the bounded overlap. At each such occurrence independently choose with equal probabilities between two legal paths with its original endpoints. Their \(b\)-words differ since the update is deterministic. Set \(B_0=(V_0-G_0-1)\bmod36\) and
\[
 X=S+\left(B_0+\sum_{n\ge0} b_n4^{-n-1}\right)/36.
\]
Almost surely the digits are not eventually 3, so the recurrence realizes the actual ranks. The cylinder argument in §4 gives (K) almost surely as well. This fixed control has no native hit, no modal row, and no jump above ten. Thus even retaining every native hit and every return cannot raise ten to eleven under the shared hypotheses. Conversely the sparse column-6 control of [B2 §5](w1-b2-ln2-adversarial-astra.md#5-sparse-fixed-origins-with-the-full-denominator-bound) has no native hit and jumps only of sizes \(0,2,7,9\). The return term cannot be dropped.

## 4. Fixed and varying origins

**Paper proof.** For a prescribed positive function \(f_0(N)\to\infty\) one can have a **single** total satisfying (K) for all finite supports, with \(H=0\) on every packet and indeed at every start, such that
\[
 D_N\to1,\qquad T_q\to\infty,\qquad
 \frac{H_q+J_q}{T_q}\to\frac13,\qquad
 K_6(B_q)=o(T_q),\qquad K_6(B_q),C_q=o(f_0(q)).
\]
Here \(K_6\) is the maximum disjoint unequal lag-six matching respecting the activation cuts. It and \(C_q\) still diverge. On prefixes the fixed-lag and unrestricted disjoint unequal counts and the minimum rounded exception count grow faster than \(\log N\) but are \(o(f_0(N)\log N)\). The fixed lag in these prefix counts is six. The origin can depend on \(f_0\). No one divergent sequence can beat every divergent comparison function.

### Three aligned blocks

Choose nondecreasing integers \(m=m_A\to\infty\) no larger eventually than the fourth roots of \(A\) and \(\inf_{N\ge q/9} f_0(N)\). Use even length \(L=2m^2\), starting only once \(L\ge6\) and all placements below exist. Start from total digits zero, indexing the first digit by zero. Place three blocks with their main parts starting at packet indices \(j,j+p,j+2p\), for \(p/4\le j\le p/2\). Choose the finite phase five starts before the first main part within \(4^{-L-14}\) of \(4/5\). The main term in the interval estimate is \(\gg q4^{-L-14}\), dominating its error since \(L=O(\sqrt A)\). The rank rotation comes from an exact finite phase translation by \(-1/3\) at each lag \(p\). Through the end of each block the actual phases therefore differ by \(<4^{-9}\) from the period-two reference clocks below, by expansion and the extra \(1/q\) tail. Keep at least ten zeros after every block.

The two clock numerators are over 15 from the first main row. The prefix digits immediately precede the main part, which repeats the displayed pair \(L/2\) times. The first lift list includes one zero digit before the prefix. The center lift pair repeats through the first \(L-2\) main digits.

| Clock numerators | Prefix | Repeated digits | Initial lifts | Center lifts | Last lifts |
|---|---|---|---|---|---|
| 3, 12 | 01 | 12 | 0, 3, 12 | 15, 21 | 14, 18 |
| 13, 7 | empty | 01 | 0 | 3, 9 | 3, 9 |
| 8, 2 | 0010 | 23 | 0, 1, 2, 11, 6 | 27, 33 | 25, 27 |

Here is a floor check valid for every such \(L\). The infinite repeated total pairs have numerators \((6,9),(1,4),(11,14)\) over 15. Their remainder ranks before reduction have fractional parts \(1/5,4/5\) after scaling by 36. With \(h\) main digits remaining, subtract \(36u_0/4^h\) from the scaled remainder, where \(u_0\) is the first infinite total phase. For even \(h\ge4\) the subtraction is at most \(36(11/15)/256<1/5\), and for odd \(h\ge3\) at most \(36(11/15)/64<4/5\). At \(h=2,1\) direct substitution gives the last column. For the prefix and leading zero use \(u\leftarrow(d+u)/4\) backwards from \(u_0(1-4^{-L})\) for each digit \(d\). With the infinite phase, the fractional parts of the scaled remainder in forward order are
\[
 (79/80,19/20,4/5),\qquad (4/5),\qquad
 (469/1280,149/320,69/80,9/20,4/5).
\]
The prefix truncation costs at most \(36/4^{L+1}\). All these floors survive the extra error \(36(4^{-9}+4^{-10})\) from clock and continuation. Substitution in the native test gives zero native hits. At each leading zero \(36u<\{36g\}\), which propagates backwards through zeros since \(\{36g_{n-1}\}\ge\{36g_n\}/4\). Thus the blocks alone give \(3L\) triple rows and \(L+4\) unequal groups. All lag-six edges wholly inside their alternating centers have equal lifts.

### Independent positions and the denominator bound

In each of \(W_q\) and its complement divide the rows into \(m\) consecutive nearly equal bins. Choose one digit 1 uniformly and independently per bin using the [B2 column-6 rule](w1-b2-ln2-adversarial-astra.md#5-sparse-fixed-origins-with-the-full-denominator-bound). Require \(576g_{n-2}=t'+\alpha\), \(t'\bmod144\in\{13,14,121,122\}\), \(1/4\le\alpha<3/4\). Omit positions within 16 rows of bin boundaries, activation cuts or any of the three blocks including prefixes. There are \(\gg q/m\) choices per bin eventually by the clock estimate. The ten following zeros give \(1/4\le u_n\le1/4+4^{-11}\). Substitution at \(n-2,n-1,n\) gives \(V=0,2,9\) with only column 6 among the three at the latter two, and again backward propagation through zeros. The separation makes these checks independent of the later choices.

Each such position adds one triple row and at most two unequal groups. It gives two disjoint lag-six pairs by pairing its two altered rows six starts backwards. All other unequal lag-six pairs must touch a bounded number of boundary rows of the three periodic blocks. Consequently \(T_q=3L+2m\), \(L\le J_q\le L+4+4m\), \(K_6(B_q)=4m+O(1)\) and \(K_6(W_q)=2m+O(1)\). For the rounded test, if \(d_n\) is the total digit at zero-based position \(n\), then
\[
 z_n=d_n+{\bf1}_{d_{n+1}\ge2}-4{\bf1}_{d_n\ge2}.
\]
The three interiors contribute \(L,L/2,L/2\) nonzero differences up to bounded endpoint error. Thus the zero exceptions count \(2L+2m+O(1)\) per packet, while each other constant has \(q-O(L+m)\) exceptions. There are \(O(L+m)\) rows with \(V\ne0\), also bounding every unrestricted disjoint unequal matching. Summing over at most \(O(\log N)\) packets and using the choice of \(m\) proves the upper rates, including on two successive packets. The lower rates follow from §2. Zero density of nonzero differences gives \(D_N\to1\).

**Paper proof of (K) for both constructions.** For fixed \(D\) and \(0<\epsilon\le1\) group \(Q=sr\) by exact \(s=s_D(Q)\), \(R'\le r<2R'\) with \(R'\) dyadic, and \(4^k\le sR'<4^{k+1}\). Only \(O_D((k+1)^{|D|+1})\) groups occur per shell by exponent counting. Distinct centers \(P/(sr)\) in a group have separation at least \(d=1/(4sR'^2)\). Failure radii are at most \(4d4^{-\epsilon k}\). Choose depth \(l\) minimal with \(c4^{-l}\le d\), where \(c=1\) for the sparse digits and \(1/36\) for the translated capped cylinders, conditioning also on the initial rank. Then \(l\) is between \(k-O(1)\) and \(2k+O(1)\). At most four centers matter per cylinder eventually. Each failure interval meets at most two depth-\(l+\lfloor\epsilon k/2\rfloor\) cylinders by the strict scale separation.

Conditional on any positive-probability initial word, the probability of each specified extension is \(o(k^{-B})\) for every fixed \(B\), uniformly. For the sparse digits its proportional length contains divergently many whole bins of length \(o(k)\) in packets \(q\asymp k\), each with at least \(\sqrt k\) choices. The added aligned blocks are deterministic. For the capped path there are linearly many whole independent replacements, each with two distinct words. These whole choices are independent of the initial digits. Sum the resulting bounds over shells and apply the first Borel–Cantelli lemma, then intersect over finite \(D\) and \(\epsilon=1/j\). This proves the asserted existence without attributing (K) to any particular deterministic sample.

### What survives an origin change

**Paper proof.** On any finite chain of packets from entry \(n_0\) to last row \(n_1\) choose a center \((k+c)4^{-n_0}\), \(c=0,1/3,2/3\). Any sufficiently close rational translate of ln 2 freezes \(V=36c\) throughout by the strict clock clearance, and freezes the internal rounded differences at \(0,1,-1\), respectively. Then \(T=H=J=K_6=C_q=0\) wherever defined inside the chain. Each translate has (K) separately by the external theorem. The fixed-origin results forbid one common late threshold supporting arbitrarily large frozen chains.

Both a translated freeze and the fixed sparse example preserve all noncore coefficients, the odd-part periods, activated residues, pending terms, and the positive absolute Taylor tails under addition of \(2^i\Delta\) to the inherited head. On fixed (K) origins the clearance argument applies to the new total too. This refutes using those data with a free additive constant to force a positive exception fraction or a native hit. Neither control passes the unadjusted absolute head test on all late packets. Uniqueness of the passing head does not estimate its distribution.

## 5. Finite certificate and receipt

**Finite certificate.** The [standalone integer replay](../../scripts/phase62_w2_ex_ln2_b_astra.py) covers 9,801 distinct full starts for each of twelve profiles, with the early windows taken as subsets. It uses the [Hail fixtures](w1-hail-engine-sol.md#literal-ln-2-and-five-control-origins) and the B2 controls. The fair seed is the ASCII string `Phase 61 fair Cantor v1` under SHAKE-256. BA-268 changes per packet, so its two-packet results concatenate two controls. Sparse samples take the first permitted position per nonempty B2 bin with \(m_A=\lfloor\sqrt A\rfloor\) from \(q=27\), then fix a distant positive tail digit after the scan for strict total clearance. The cap-eight prefix retains the earlier constraint at start 3353. Both capped prefixes end at 9921 and recover the whole reachable set by 9924 and 9927 respectively. The freeze is one dyadic translation to within rounding error of the \(1/3\) center from the first tested entry. No deterministic cylinder sample is used to infer an infinite denominator bound.

The integer unit is \(2^{M_{\max}+64}\). Each Taylor or atanh summand loses less than one unit when floored. The replay checks the signed residual budget using \(L_e\) and the actual \(M,l\) per packet. It encloses both the direct total and \(f+\Delta\), and both the direct core and \(s_{3q}\). It compares both endpoints strictly for absolute ranks, the separate quarter floors and the fractional borrow. For the peel subtract the core and four selected rays through \(M\) from \(f-U_M\), add the activated terms over 105 and first pending term per ray. For least second pending slot \(m'\) capped at \(M+1\), the unscaled upper error is
\[
 2U_M+2^{1-m'}/m'
\]
plus outward rounding of removed terms and any translation interval width. This follows by bounding the omitted positive slots by the full geometric tail. The code checks strict containment after scaling by \(36\cdot2^i\) against the same signed integer floor at every row. No fallback or dropped row is used. It compares actual lag-six phase distances to \(2/9\) on configurations with both two-step continuations inside the packet. For the disjoint count it greedily takes separated configurations in one activation segment in increasing order, reserving all six vertices. The maximum ordinary lag-six matching is independently checked by dynamic programming on the six paths.

| Literal q | H(0) | H(3) | H(6) | T | J | Lag six | Separated configurations | J₁₀ | All modal returns from outside | N₀ | N₃ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 81 | 24 | 17 | 20 | 46 | 27 | 26 | 5 | 36 | 5 | 0 | 1 |
| 243 | 56 | 65 | 62 | 140 | 81 | 108 | 32 | 101 | 16 | 1 | 2 |
| 729 | 192 | 181 | 180 | 446 | 243 | 344 | 97 | 371 | 43 | 3 | 9 |
| 2187 | 558 | 553 | 566 | 1295 | 728 | 1072 | 303 | 1048 | 128 | 33 | 34 |
| 6561 | 1602 | 1683 | 1609 | 3816 | 2186 | 3228 | 900 | 3044 | 409 | 82 | 105 |

The returns column includes size 18, so it must not be added to \(J_{10}\) without removing overlap. At 6561 the pooled literal matching has 3,280 pairs. The five inherited controls in Hail order have \(H(0)=0,0,0,1288,36\). The larger comparison set breaks the strict ordering. The cap-eight sample has **1,604** native hits, two more than the literal total. The cap-ten sample has zero, no modal rows, 1,216 jumps of size ten and 871 disjoint separated configurations. The one-third example has 965 such configurations and all 6,561 rows match column 3.

| First q | Edges on two packets | Literal exceptions to 0 | To 1 | To −1 | Minimum |
|---:|---:|---:|---:|---:|---:|
| 81 | 322 | 245 | 242 | 231 | 231 |
| 243 | 970 | 747 | 701 | 732 | 701 |
| 729 | 2914 | 2230 | 2106 | 2197 | 2106 |
| 2187 | 8746 | 6567 | 6574 | 6537 | 6537 |

On the last pair the minima for one-third, fair, B2, BA-268, the alternating blocks \(X_*\), sparse 6, sparse 3, sparse 0, cap eight, cap ten and freeze are respectively 6559, 6535, 6232, 5046, 4357, 8, 8, 7, 3240, 5232 and 0. No asymptotic estimate is drawn from this ordering.

**One genuine six-step certificate.** The individual 030300 test at \(G=0\) had no literal trigger in these packets. The exhaustive cap-eight family gave 110 nonmodal entries at 6561 and one passing window. It starts at \(n=6397\) with \(G=33\), clock digits 202223 and successive lifts
\[
 (34,27,33,25,27,35,33).
\]
At 6398 the checked \((G,B,V)=(26,0,27)\), \((D_x,D_s)\bmod4=(2,2)\) and borrow zero give matched digit 0 in **column 0**. The cap-nine family had 42 nonmodal entries and zero passing windows there. No earlier scanned packet gave a passing literal window in either family.

**Separate block check.** The verifier also locates the aligned example at \(q=3^{32}=1853020188851841\) by lifting the modular logarithm one factor of three at a time. The index five rows before one main block is 431576985811331. With \(L=12\) it checks the three local clock and remainder profiles with ten guard zeros, giving \(T=36,J=16,H=0\) for the blocks alone by backward propagation. Only those local control rows were computed at this scale.

### Reproduction

~~~sh
python -I -B scripts/phase62_w2_ex_ln2_b_astra.py
python -I -B -O scripts/phase62_w2_ex_ln2_b_astra.py
~~~

**Finite certificate.** Windows AMD64 CPython 3.13.13 ran these commands in 38.43 and 38.46 seconds. Hail Linux x86_64 CPython 3.14.4 used the same bytes from an anonymous memory descriptor in 36.11 and 36.57 seconds including SSH. The four concurrent replays exited 0 with empty stderr and byte-identical stdout. The source was unchanged across runs. The embedded AST audit rejects assertions, true division, floating and complex literals, named dynamic execution calls and nonmodular powers. The checks raise explicit exceptions under optimization too. The source and this note have LF endings and zero CR bytes.

| Object | SHA-256 |
|---|---|
| Script, 26,211 bytes | `462a94ae6a7ac530a479bb9e1537c9b416adf9233f0666a74dfccd9cad95f69e` |
| Stdout, 11,853 bytes per run | `14d26bae70feafb66653f1136c46d2056001deb383c787f916f05d17c8d2d7da` |
| Stderr, 0 bytes per run | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Ordered row and activation payload | `3b68414f5df9a9458e0969f68078f916348977f8cd958476c6358f46393c332e` |
| This note with its digest replaced by 64 zeros | `6d5a999ec5b09baef5355e3902d6c2e4192e54cafc1073da4cd140bee448b45a` |

Self-review on base `6663f54f8de77da456fd3286c0196fef18a9fc7b` with uncommitted phase inputs. SHA-256 hashes of the files read are `f99b4ecd217674e420d986c263fd877600b6f6429f05e403ff85277e47361027` (B1), `68841922fde39fda1ec6bd2354a2fbfbc6a123f1fcff8d7be8599001cc3ffaff` (B2) and `da9ea30535bdf3b82d828bd1338cc8d5eae1def0a9d1ba656cfa10443db84397` (Hail note). The local arithmetic catalogue reported its data root missing. All finite results above were recomputed from the definitions.

## 6. First surviving implications

**Conditional.** For discrepancy, the exact remaining target is a single \(\eta>0\) and infinitely many common \(q\) with **each** of the three unadjusted exception counts at least \(4\eta q\). A linear count of the disjoint configurations in §2 suffices. For native recurrence the exact target is a passing literal borrow congruence on unbounded packets. A sufficient local target is one nonmodal entry into a listed killing word with no charged jump through its last step. For example, for either length-14 word at its specified initial rank, let \(A_q\) be its nonmodal entries fitting with the last successor inside \(B_q\). A hit follows if \(A_q\) has an element outside \(\bigcup_e[e-13,e]\), with \(e\) ranging over the left endpoints of \(J_{10}\) and \(R_9\) jumps. In particular \(|A_q|>14(J_{10}+R_9)\) suffices. The 6397 example verifies that mechanism once. The absolute residual pins the origin and the clock supplies the words. Neither gives that avoidance of the charged jumps or the linear rounded count. Both literal conclusions remain **Open**.
