# Phase 60 B1 · The early logarithm word and nine rational shifts

**Conditional on the smooth-denominator input.** For all sufficiently large powers \(q=3^a\), both Phase 59 endpoint words give the genuine word on the whole early window \(W_q\). On each such window the largest genuine count among the nine fixed decompositions tends to infinity as \(a\to\infty\). At least one fixed decomposition has genuine counts tending to infinity along a subsequence. Which decomposition supplies this conclusion remains undetermined.

**Paper proof (using Stoneham normality of \(S\) as External input for the normality assertions of controls (b)–(c)).** Each separated row contributes to **at least two** of the nine counts. The sharp minimum is two. A base-4 normal total with the identical Stoneham core can miss at the native shift on every row, while another fixed shift hits on every row. A second control simultaneously admits the smooth-denominator bounds for every finite prime support and misses every native row. The actual Taylor origin matters even after the candidate word has been settled.

## 1. Settling both endpoint floors

Set \(X=\log 2=\sum_{k\ge1}2^{-k}/k\), \(S=\sum_{b\ge1}2^{-3^b}/3^b\), \(R=X-S\), and \(s_q=\sum_{3\le3^b\le q}2^{-3^b}/3^b\). Use \(q=3^a,\ a\ge2\), binary shifts \(i=2n=q+1+2k,\ 0\le k<q\) on \(B_q\), and \(i\le w=2\lfloor5q/8\rfloor\) on \(W_q\). Put \(e=3q-1\) and \(d(y)=[\lfloor4y\rfloor]_4\), with least nonnegative residues and left-closed, right-open digit cells. A label is always \(b_n=d(3\cdot 2^i S)\) at the same start as the remainder digit. The original short head \(Y_i=\sum_{k\le i,\ k\notin\{3,9,\ldots\}}2^{i-k}/k\) retains the odd-part 5 and 7 rays. Write \(M_q\) for its window match count and \(H_q\) for the genuine whole-packet count. [Phase 59 B1, §§1–3](../phase59/w1-b1-log-short-hits-sol.md) · [Phase 59 exchange, §§2–4, equations (3)–(8)](../phase59/w2-ex-log-b1b2-astra.md)

**Paper proof.** Fix \(E^*=\operatorname{lcm}(1,\ldots,e)\), \(t=e+\lfloor\log_2 E^*\rfloor+5\), \(m=\lfloor(t+3)/3\rfloor\), and use the same rational \(f\) at every row:

\[
 f=2\sum_{r=0}^{m-1}\frac1{(2r+1)3^{2r+1}},\qquad
 0<X-f<\frac{9}{4(2m+1)3^{2m+1}}<2^{-t}.
\]

Integration of the geometric series gives \(X=2\operatorname{atanh}(1/3)\). The first omitted denominator bounds all the subsequent ones and the geometric ratio is \(1/9\). For the last inequality use \(3m\ge t+1\) and \(9^m>8^m\). Also \(0<S-s_q<v=2^{1-3q}/(3q)\), by comparison with all dyadic slots from \(3q\) onward with denominator \(3q\). Hence

\[
 x_-=f-s_q-v<R<x_+=f+2^{-t}-s_q,\qquad
 A_\pm=\lfloor 2^{e+2}x_\pm\rfloor .
\]

The scaled width is \(2^{e+2-t}+4/(3q)<1\), including \(q=9\). Each row digit is read from a single terminal integer by \([\lfloor A/2^{e-i}\rfloor]_4\). This uses floor division for either sign. The true terminal floor lies between \(A_-\) and \(A_+\), so the entire packet is represented by one common endpoint choice. The floors can coincide or be consecutive. In the consecutive case the digit at \(i\) changes exactly when \(2^{e-i}\mid A_+\), including a digit \(3\to0\). These divisibilities are nested and \(w\) is itself an included shift. Thus disagreement anywhere on \(W_q\) is equivalent to a boundary

\[
 x_-<\frac{h_0}{2^{w+2}}\le x_+,\qquad h_0=A_+/2^{e-w}\in\mathbb Z .
\]

The right endpoint can attain the boundary. Attainment at the left endpoint reads the new floor at both ends. Writing \(c=s_q+h_0/2^{w+2}\), we have \(f-v<c\le f+2^{-t}\) and \(f<X<f+2^{-t}\). In particular

\[
 -2^{-t}<X-c<v+2^{-t},\qquad Qc\in\mathbb Z,\quad Q=q\,2^{w+2}.
\]

Indeed each term of \(s_q\) has denominator dividing \(q2^q\), and \(w+2\ge q\). No assertion about reduction of \(c\) is needed.

**External input.** Krisman's Theorem 1.2, specialized to \(u=1,s=2,v=0\), states that for each finite prime set \(P\) and each \(\epsilon>0\) there is \(Q_0(P,\epsilon)\) such that \(|X-z/Q|>Q^{-1-\epsilon}\) for all integers \(z\) and all \(P\)-smooth \(Q\ge Q_0\), including unreduced numerators. The primary statement was checked on 2026-12-11. The formal replay belongs to Track A. [Krisman, *The base-b irrationality exponent of log r is one*, Hexagon 2612.00426v1, Theorem 1.2](https://hexagonmath.org/pdf/2612.00426v1#page=2)

**Conditional.** Take \(P=\{2,3\}\) and \(\epsilon=1/2\). Since \(w=5q/4+O(1)\), \(Q^{-3/2}=2^{-(15/8+o(1))q}\), whereas \(v+2^{-t}=O(2^{-3q})\). These inequalities contradict disagreement for all sufficiently large \(a\). This proves agreement simultaneously at every early row. The same argument with any fixed cutoff \(i\le(3-\delta)q\), \(0<\delta<2\), uses a fixed \(\epsilon>0\) with \((1+\epsilon)(3-\delta)<3\). Any endpoint ambiguity is confined to a terminal suffix of \(o(q)\) rows. The threshold from the external input is ineffective.

## 2. Counting matches in the actual word

**Paper proof.** On a window with agreement put \(\tau_i=2^iR-Y_i\), \(z_i=[d(Y_i)-b_n]_4\), \(L=|W_q|\), and \(F_k=\sum_{i\in W_q}\mathrm{i}^{kz_i}\), where the summation ranges over binary shifts. The next retained slot gives \(\tau_i\ge1/(2(i+1))\), and summing all later slots gives \(\tau_i<1/(i+1)\). The change from short to genuine digit is one modulo four exactly when \(\{4Y_i\}+4\tau_i\ge1\). At equality the higher cell is entered. Equivalently the genuine phase has \(\{4\cdot2^iR\}<4\tau_i\), with a strict upper endpoint. Either rational endpoint gives the same bit

\[
 c_i=\left\lfloor\{4Y_i\}+4(2^i x_\pm-Y_i)\right\rfloor\in\{0,1\}.
\]

Indeed \(2^i(v+2^{-t})<1/(4(i+1))\) on \(W_q\): use \(i\le5q/4,\ t\ge3q+4,\ q\ge9\). The endpoint offsets are positive and less than \(5/(4(i+1))<1/4\). Agreement of endpoint digits therefore implies agreement of bits. The native genuine count on this window is exactly the Phase 59 equation (6):

\[
 H_{W_q}(0)=M_q+\sum_{i\in W_q}c_i
  \bigl({\bf1}_{z_i=3}-{\bf1}_{z_i=0}\bigr),\qquad
 M_q=(L+2\Re F_1+F_2)/4 .
\]

Agreement identifies the remainder digit. Comparison with the separate Stoneham label still requires this signed count.

### Two entries with the same label clock

**Paper proof.** Let \(a\ge3\) (so \(h=\lfloor\log_4 q\rfloor-1\ge1\)) and \(p=q/9\). The finite core at row \(k\) satisfies \(2^{q+1+2k}s_q\equiv-4^k/q\bmod1\); its label repeats with period \(p\). This follows from \(2^{q-3^b}\equiv1\bmod3^b\), summing \(q/3^b\), and \(4^p\equiv1+q/3\bmod q\), the latter by inductively cubing \(4=1+3\). On \(B_q\) the omitted core contributes less than \(3/q\) to \(12\cdot 2^i S\). Its first omitted term contributes at most \(2/q\), and summing all slots \(k\ge3q+2\) bounds the rest by \(3/(3q+2)<1/q\). The next integer above the scaled finite core has clearance at least \(3/q\). Thus \(b_n=d(-3\cdot4^k/q)\) exactly. Phase 59 locates two copies of \(3^h0\) at offsets \(1,1+p\) on the qualifying large packets \(q>12\cdot4^h\), and gives the additional forward-zero guard on a specified infinite subfamily. Here \(3^s0\) denotes a *digit word*. Alternatively it locates \(3^{h-3}00\) on every packet with \(a\ge7\). [Placement classification and guard](../phase59/w2-ex-log-b1b2-astra.md#1-classifying-the-placements) · [Two copies with the guard on an open strip](../phase59/w1-b2-log-placed-hit-astra.md#1-where-to-put-the-hit)

At an entry \(\ell\), write \(y=Y_\ell,\ T=4^s,\ 1\le s\le h\). With both test entries and their blocks in \(B_q\), no further core term is inserted between them. Put

\[
 D_r(\ell)=\sum_{k=1}^{2r}\frac{2^{2r-k}}{\ell+k},
 \quad Y_{\ell+2r}=4^r y+D_r(\ell),\qquad
 D=D_s(\ell),\quad \eta=\tau_{\ell+2s}.
\]

Then \(T\tau_\ell=D+\eta<1/4\). For \(\mathcal C_s\) the length-\(s\) base-4 integers with digits \(0,1,2\), including leading zeros, the short word misses \(3^s0\) precisely on \(E_s(D)\), the genuine word on \(E_s(D+\eta)\), where

\[
 E_s(d)=\bigcup_{c\in\mathcal C_s}
 \left[\frac{c+1/4-d}{T},\frac{c+1-d}{T}\right).
\]

These conditions apply to \(\{y\}\). A changed prefix digit crosses a quarter boundary upwards and the terminal short phase then lies less than \(D\) above an integer, forcing a terminal zero. Otherwise the frozen prefix is exact. For the genuine word one freezes \(y+\tau_\ell\) instead. The common failure set has components \([(c+1/4-D)/T,(c+1-D-\eta)/T)\). Outside it there is a genuine hit in the block or its guard: a false short hit forces the next \(h\) genuine digits to be zero since \(4^{h+1}\tau_i<1\). A zero label among them finishes the charge.

**Signed displacement at the repeated clock.** Put \(\ell'=\ell+2p,\ A=2^{\ell'}-2^\ell\) and \(\Omega_i=\sum_{r\ge1}2^{-r}/(i+r)\). Then \(\tau_i=\Omega_i-2^i(S-s_q)\). The true core displacement is \(-1/3+A(S-s_q)\bmod1\), because \(A s_q\equiv-4^k/3\equiv-1/3\bmod1\). Consequently the genuine and short displacements, in that order, are

\[
 2^{\ell'}R-2^\ell R\equiv AX+\tfrac13-A(S-s_q),\qquad
 Y_{\ell'}-Y_\ell\equiv AX+\tfrac13+\Omega_\ell-\Omega_{\ell'}\pmod1.
\]

The genuine correction to \(AX+1/3\) is negative. The short correction is positive and quantitatively bounded:

\[
 \frac{p}{(\ell+1)(\ell'+1)}
 <\Omega_\ell-\Omega_{\ell'}=
 2p\sum_{r\ge1}\frac{2^{-r}}{(\ell+r)(\ell'+r)}
 <\frac{2p}{(\ell+1)(\ell'+1)} .
\]

The first term proves the strict lower bound and the full geometric sum gives the strict upper bound. The two terminal drifts also have a fixed order:
\(D_s(\ell)-D_s(\ell')=2p\sum_{r=1}^{2s}2^{2s-r}/((\ell+r)(\ell'+r))>0\).
Both entries use a single unadjusted numerator with the *unwrapped* relation \(Y_{\ell'}=4^pY_\ell+D_p(\ell)\).

**What this displacement can decide.** A signed displacement known even exactly cannot alone exclude simultaneous failure at two freely positioned entries. For each common failure set the widths are \((3/4-\eta)/T>1/(2T)\). Allowing two entries with a given additive lag, the set of possible lags is their difference on the circle. Its component centers are spaced by \(1/T\), up to a fixed translation, over all residues: \(\mathcal C_s-\mathcal C_s\) contains every integer between \(-2(T-1)/3\) and \(2(T-1)/3\). This follows inductively by adjoining a digit from \(-2,-1,0,1,2\): the intervals of successive translates overlap or touch as integer sets. That range represents every residue modulo \(T\). The differences of open component interiors have length greater than \(1/T\), so they cover the entire circle, including all former endpoints. This argument permits a varying entry at a prescribed *additive* lag. The dynamical constraint is stronger. Even with the exact affine map \(y\mapsto4^py+D_p(\ell)\), short-test failure at both entries has Lebesgue measure exactly \((3/4)^{2(s+1)}\) on a varying first origin for \(p\ge s+1\): each first component has scaled length \(3\cdot4^{p-s-1}\), a positive integer number of turns. For common short-and-genuine failure that scaled length is \(4^{p-s}(3/4-\eta)\), which exceeds one for \(p\ge s+1\); the first open component can reach any interior point of the second. Neither calculation fixes \(Y_\ell\). Also \(A=2^\ell(4^p-1)\) contains an uncontrolled odd factor. A smooth-denominator bound on \(X\) alone supplies no estimate placing these two prescribed heads outside the components.

**Open.** One escape on infinitely many guarded literal placements suffices for \(H_q\ge1\) on unbounded packets. The separated-row argument below supplies no native escape. For \(M_q\gg q^{4/5}\) one needs a lower bound of that order for the signed numerator sum above. Phase 59 (7)–(8) then gives \(H_q\ge (M_q-4\rho^h)/1001\), where \(\rho=256^{1/1000}(3+1/256)<4^{4/5}\). For \(H_q\ge\gamma q\) infinitely often one needs a linear genuine count, for example a positive proportion of disjoint charged successes or a linear short count transferred with a fixed lookahead. A bounded number of tests per packet gives no such estimate.

## 3. Nine fixed decompositions

For \(0\le j<9\) set \(S_j=S+j/9,\ R_j=X-S_j\). At a row put \(u=\{4^nX\},\ v_0=\{4^nS\},\ g_j=\{v_0+4^n j/9\}\). A shifted match means \(d(3g_j)=d(u-g_j)\). Let \(H_I(j)\) count these matches on rows \(I\) and \(Z_I=\#\{n\in I:\|3u\|\ge1/5\}\), with \(\|\cdot\|\) distance to the nearest integer.

**Paper proof, including the circle endpoints.** Multiplication by \(4^n\) permutes residues modulo nine. On the full circle the \(g_j\) form a rotated grid of spacing \(1/9\). On the quotient modulo \(1/4\) their spacing is \(1/36\), since \(4\) also permutes those residues. The four ideals \(g_*=(u+k)/4,\ k=0,1,2,3\), have the same projection. For each ideal the two compared phases coincide modulo one at \(a_*=3g_*\equiv u-g_*\). Its distance from the quarter lattice is \(\|3u\|/4\). This clearance is a property of **the compared phase**. For example \(u=1/15,\ g_*=1/60\) has smaller clearance itself. Choose a grid point nearest the projected ideal, then choose the corresponding lift of the ideal modulo one. The signed displacement \(\delta\) satisfies \(|\delta|\le1/72\), including either point of a tie. On any separated row \(a_*\) has clearance at least \(1/20\), hence lies in the interior of a lifted quarter. The two new lifts \(a_*+3\delta,a_*-\delta\) lie strictly inside the same quarter because \(3/72<1/20\). This includes exact separation equality. Using all quarter boundaries in \(\mathbb R\) also handles crossing the \(0=1\) cut. An ideal common phase on a boundary would have \(\|3u\|=0\) and cannot occur here.

In fact let \(b=\{4a_*\}/4\), its offset in that lifted quarter, and \(c=1/4-b\). The offsets \(b,c\) are independent of the chosen ideal. Every
\[
 \max(-b/3,-c)<\delta<\min(c/3,b)
\]
gives two strictly interior digit phases. This open interval has length \(\min(4b/3,4c/3,1/12)\), at least \(1/15>2/36\) on the separated set. It contains at least two distinct projected grid points, including for grids meeting an endpoint. This proves, for every set of rows,

\[
 \sum_{j=0}^8 H_I(j)\ \ge\ 2Z_I,\qquad
 \max_j H_I(j)\ \ge\ \lceil 2Z_I/9\rceil .
\]

For sharpness take \(u=1/15,\ v_0=1/80,\ n\equiv0\bmod3\). Direct evaluation of the nine greedy digit pairs gives exactly the matches \(j=0,7\). These are continuum row variables.

**Conditional, with the Track A3 input spelled out.** The proportional-window conclusion needed here is \(\forall K\ \exists a_0\ \forall a\ge a_0:\ Z_{W_{3^a}}\ge K\). It follows directly from the smooth bound as well. In a run of \(m\) consecutive nonseparated rows, write \(r_n\in(-1/5,1/5)\) for the centered lift of \(3\cdot4^n X\). Two successive lifts satisfy \(|4r_n-r_{n+1}|<1\), hence this integer is zero. At the first index \(n\), \(\|3\cdot4^nX\|<4^{1-m}/5\). The denominator \(3\cdot4^n\) is smooth. For every \(\epsilon>0\), the external bound gives \(m\le\epsilon n+O(1)\) for all sufficiently large first indices. Thus the longest such run on \(W_q\) is \(o(q)\). If at most \(K\) rows were separated, some run would have length at least \((|W_q|-K)/(K+1)\), and \(|W_q|=q/8+O(1)\). This proves the quantified input.

Consequently \(\forall K\ \exists a_0\ \forall a\ge a_0:\max_j H_{W_{3^a}}(j)\ge K\). Also \(\exists j_*,\ \exists a_m\uparrow\infty:\ H_{W_{3^{a_m}}}(j_*)\to\infty\), by selecting a maximizing index and taking an infinite constant subsequence. Both conclusions extend to the containing packets. They bound counts and give no positive fraction for \(X\).

There is even one **fixed pair** of distinct shifts with diverging counts of *simultaneous* separated-row matches on a common subsequence. Assign to each separated row its lexicographically first matching pair. Some pair receives at least \(\lceil Z_I/36\rceil\) rows. The maximizing pair may depend on \(I\), but one pair recurs on infinitely many \(W_{3^a}\). In particular at least one fixed nonzero shift occurs in this conclusion.

**Returning to the native shift.** For \(a\ge3\), the shift \(4^n j/9\bmod1\) is unchanged after \(p\) starts. On these repeated label rows the native core moves by \(-1/3+A(S-s_q)\bmod1\). Its three finite-core positions modulo one can represent the shifts in thirds; the other six ninths are outside this three-point orbit. Even for thirds, moving to the later native row also moves the total by \(AX\bmod1\). The signed genuine and short errors in §2 give the exact additional terms. A successful shifted comparison at the first row cannot on this clock information alone be transferred to the later native one. The control in §4 realizes this failure for the fixed shift \(j=3\).

**Paper proof (with Stoneham normality of \(S\) as External input), discrepancy implication for any fixed shift.** Write \(D_N(z)\) for extreme interval discrepancy of \(\{4^nz\},\ 0\le n<N\), and \(D^\pm\) for its upper and lower limits (respectively \(D^+=\limsup,\ D^-=\liminf\)). Each \(S_j\) is base-4 normal: \(S\) is a Stoneham number normal in base 2 and normality passes to powers and rational translates. Alternatively condition on \(n\bmod3\), on which the ninth shift is constant, and use base-\(4^3\) normality. Since \(S_j\) is irrational, \(12g_j\notin\mathbb Z\) and the unused label among \(d(k/3-g_j),\ k=0,1,2\), is \(d(3g_j)\) at every row. The Phase 55 finite inequality for an arbitrary normal core gives

\[
 \frac{H_{[0,N)}(j)}{N}
 \le \frac{16}{3}(1-D_N(X))+4D_N(S_j),\quad N\ge2 .
\]

Thus upper prefix hit density \(c>0\) for *any fixed* \(j\) gives \(D^-(X)\le1-3c/16\), and lower prefix density \(c\) gives \(D^+(X)\le1-3c/16\). In particular \(H_{B_q}(j)\ge\gamma q\) on unbounded packets gives \(D^-(X)\le1-\gamma/8\), using prefix length \((3q+1)/2\). Finite maximization over the nine works as well by subselection for the liminf claim (or by taking the maximum of the nine vanishing core discrepancies). If \(Z_{B_q}\ge\beta q\) infinitely often, the sum bound gives \(D^-(X)\le1-\beta/36\). This last condition is stronger than divergence of \(Z_{W_q}\). The \(j=0\) specialization is the native theorem. Each other \(j\) gives a discrepancy implication about the *same total* through its own pair. [Fourth-label estimate, §2](../phase55/w1-log-remainder-astra.md#2-three-fixed-points-and-a-fourth-digit) · [Stoneham normality, Bailey–Borwein, §2](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf)

## 4. Three controls retaining the Stoneham core

### (a) The translated Taylor origin BA-268

**Paper proof.** Start at \(i_0=q+1\). Take \(r=\lceil i_0/3\rceil\) and let \(G\) be the factor of \(\operatorname{lcm}(1,\ldots,r)\) coprime to 210 after removing all powers of \(2,3,5,7\). Choose \(z\equiv-\lfloor G2^{i_0}X+1/2\rfloor\bmod G\), with \(9\prod_{i_0<p<3q}p\mid z\) (primes \(p\)), by CRT. An adjacent class can be used to avoid a zero residue. Put \(\Delta=z/(2^{i_0}G)\) and translate \(X,R,Y_i\) by \(\Delta,\Delta,2^i\Delta\), respectively. The core, the tails from entry, the intervening Taylor coefficients and both signed short recurrences stay literal. The seed and fresh-prime congruences survive because the translated increment has denominator dividing \(G\), whose prime powers occur before entry and are coprime to the protected seed. On the window \(G\) divides the cofactor of the seed in the coefficient lcm. The unwrapped numerator changes. [BA-268 construction and seed audit](../phase59/w1-b1-log-short-hits-sol.md#4-adverse-origin-tested-against-the-proof)

One has \(G\ge2^r/((r+1)r^4)\): each binomial coefficient of order \(r\) divides the lcm (each power of a prime contributes at most one to its valuation), the largest is at least \(2^r/(r+1)\), and the discarded four prime powers cost at most \(r^4\). Hence \(\|2^i(X+\Delta)\|=O(2^{i-i_0}/G)\) is exponentially small on \(W_q\) and its next \(h\) rows. There \(2^i(S-s_q)\) is exponentially small too. The translated genuine phase has the same digit as \(-2^is_q\). For a nonquarter \(g\), \(d(3g)\ne d(-g)\): equality would require the distance of \(4g\) to an integer to be strictly less than \(1/4\). Write \(g=k/4+d_0\) with \(0<|d_0|<1/16\). The two lifts differ from the same quarter boundary by \(3d_0\) and \(-d_0\), which have opposite signs and magnitude less than \(1/4\).

In fact **all nine shifted genuine window counts vanish on this packet-dependent control** eventually. For \(q\ge27\) the finite shifted phase \(2^i(s_q+j/9)\bmod1\) has denominator \(q\) in lowest terms because its numerator is \(-4^k\bmod3\). Both \(-g\) and \(3g\) for this finite phase have clearance at least \(1/(4q)\) from the quarter lattice. The genuine and label perturbations above are exponentially smaller, uniformly for all nine \(j\). In the native case the lower-boundary clearance of \(-2^is_q\) equals \([4^{k+1}]_q/(4q)\). Its numerator is \(1\bmod3\) and can equal one only at \(k\equiv q/3-1\bmod(q/3)\), beyond the window and guard for all large \(q\). Thus this clearance is at least \(1/q\), and subtracting \(\tau_i<1/(q+2)\) still gives the same off-diagonal digit after the exponentially small error. This proves \(M_q^\Delta=0\) there. The unchanged fixed \(f\) recovers the literal numerator and rejects \(\Delta\ne0\). The broad enclosure for \(R+\Delta\) instead uses \(f+\Delta\). Each packet chooses its own translate and smooth-denominator thresholds need not be uniform over those translates.

### (b) A fixed normal total

**Paper proof with Stoneham normality as External input.** Set \(X'=4S+1/3,\ R'=3S+1/3\). Since \(S\) is base-4 normal, \(4S\) is normal by deletion of one initial digit. Since \(4^n/3\equiv1/3\bmod1\), the orbit of \(X'\) is its fixed translate and is uniform. At the native shift \(g=\{4^nS\},\ r=\{4^nR'\}\) satisfy \(r-3g\equiv+1/3\), or \(3g-r\equiv-1/3\). Their circular distance exceeds \(1/4\). Two points of one half-open quarter have distance strictly less than \(1/4\). Thus \(H_I(0)=0\) for every set of rows.

For the other shifts the signed difference of remainder and label phases is
\[
 \Delta_{j,n}=(3-4^{n+1}j)/9\pmod1 .
\]
Shift \(j=3\) hits on every row and \(j=6\) misses every row. Each unit \(j=1,2,4,5,7,8\) gives distances \(1/9,2/9,4/9\), once each as \(n\) runs modulo three. On such a progression \(3g_j\) is uniform by normality in base \(4^3\), a fixed integer multiplier and a constant translation. For signed separation \(d_0\in[-1/2,1/2]\), the measure of label phases retaining their digit is \(\max(0,1-4|d_0|)\). Thus each unit has limiting frequency \((5/9+1/9+0)/3=2/9\), also on these proportional windows by differencing prefixes.

There is an exact whole-packet refinement for \(q\ge243\). For \(|d_0|<1/4\) the label phase \(z=3g_j\) gives a match iff \(\{4z\}\in[0,1-4d_0)\) for \(d_0\ge0\), or \(\{4z\}\in[-4d_0,1)\) for \(d_0<0\). The endpoints are ninths. On any \(n\bmod3\) progression the finite-core values of \(\{4z\}\) comprise a translated grid of \(q/27\) points visited equally often. Indeed the native term is \(-4\cdot4^k/(q/3)\bmod1\), the shift term is constant on this progression, and \(4^3\) traverses all units in its residue class modulo 9, of size \(q/27\) in this coset modulo \(q/3\). The \(q/3\) rows on the progression contain nine complete turns. Every ninth endpoint belongs to the ambient \(1/(q/3)\) lattice, as does every finite value. The omitted positive core correction is strictly less than \(3/q\) by §2. It preserves membership even when the finite value equals a left or right endpoint. Since \(9\mid q/27\), each relevant half-open interval contains exactly its length times \(q/27\) grid points. Consequently, in shift order \(0,\ldots,8\),

\[
 (H_{B_q}(j))=(0,\ 2q/9,\ 2q/9,\ q,\ 2q/9,\ 2q/9,\ 0,\ 2q/9,\ 2q/9).
\]

### (c) A Cantor family satisfying all the smooth bounds

**Paper proof (with Stoneham normality of \(S\) as External input for the almost-sure normality clause below).** For any \(Y=\sum_{k\ge1}a_k4^{-k}\) with every \(a_k\in\{1,2\}\), take \(X'=4S+Y,\ R'=3S+Y\). The displacement of the native remainder from the label at row \(n\) is \(4^nY\bmod1\). Its representative lies in the **closed** interval \([1/3,2/3]\), including constant digit tails. Its circle distance from zero is at least \(1/3>1/4\). Hence \(H_I(0)=0\) identically. The finite verifier takes the explicit period-two point \(Y=(0.\overline{12})_4=2/5\), with orbit \(2/5,3/5\).

Give the digits independent fair weights and translate the resulting measure by \(4S\), obtaining a law \(\mu\) for \(X'\) on the real line. At depth \(k\) its support has \(2^k\) cylinders of length \(4^{-k}\) and mass \(2^{-k}\), contained in one translated mesh of that width. Endpoints are atomless since nested cylinder masses tend to zero. For an interval \(J\) of length \(0<l\le1\) use depth \(\lfloor\log_4(1/l)\rfloor\). Its mesh size lies between \(l\) and \(4l\). The interval meets at most two mesh interiors, hence \(\mu(J)\le\min(1,4\sqrt l)\), with the same bound for closed intervals.

Fix a finite prime support \(P\) and \(\epsilon>0\), and consider \(P\)-smooth integers \(Q\ge2\). At depth \(\lceil\log_4 Q\rceil\), at most \(2\sqrt Q\) occupied cylinders of length at most \(1/Q\) cover the support. For a ball of radius \(Q^{-1-\epsilon}\) around \(z/Q\) to hit one of them, its center must be in that cylinder enlarged at both ends. The enlarged interval has length at most \(3/Q\), so contains at most four such rationals, even counting endpoints. Each ball has mass \(O(Q^{-(1+\epsilon)/2})\) by the interval bound. Thus the measure of the event \(\exists z\in\mathbb Z:\ |X'-z/Q|\le Q^{-1-\epsilon}\) is \(O(Q^{-\epsilon/2})\). The full sum over \(P\)-smooth \(Q\ge2\) is bounded by a constant times

\[
 \prod_{p\in P}(1-p^{-\epsilon/2})^{-1}<\infty.
\]

The first Borel–Cantelli lemma gives only finitely many events almost surely; it requires no independence between denominators. Take the countable intersection over all finite \(P\) and \(\epsilon=1/k,\ k\ge1\). For arbitrary \(\epsilon>0\) use \(1/k\le\epsilon\). This gives the exact eventual strict inequality for *all* numerators and all sufficiently large smooth denominators, with thresholds depending on \(X',P,\epsilon\). Fixed rational affine images with nonzero slope inherit the same family: clear the fixed rational coefficients, enlarge \(P\) by their finitely many prime divisors, and use exponent \(\epsilon/2\) to absorb the fixed constants. The proof supplies a full-measure family. No metric conclusion is attached to the particular verifier point \(Y=2/5\).

In fact almost every member of the same family is also base-4 normal. Note that \(Y\mapsto 4S+Y\) is injective on \(\{1,2\}_4^{\mathbb N}\) (since no point in \(\{1,2\}_4^{\mathbb N}\) has a terminating or all-3 tail). For a nonzero integer character \(l\ne0\) and integer \(m\ge1\), truncate the random tail \(\{4^nY\}\) to its first \(m\) digits. The character of this truncated tail has an expectation independent of \(n\) and variables at indices separated by at least \(m\) are independent. Weight by the deterministic unit numbers \(\exp(2\pi\mathrm{i}l4^{n+1}S)\). Normality of \(S\) (External input) makes the weighted mean of the expectations tend to zero. The centered sample mean has second moment \(O(m/N)\) by expansion and disjoint-digit independence. Chebyshev (at rational tolerance \(\delta=1/r,\ r\ge1\)) and Borel–Cantelli on square \(N\), followed by interpolation using bounded summands, give almost sure convergence to zero. Intersect over integral \(m\ge1, l\ne0, r\ge1\). The truncation error for the original character is at most \(2\pi |l|4^{-m}\); letting \(m\to\infty\) gives uniform distribution by Weyl's criterion. Intersecting with the preceding full-measure set gives **one and the same total** with normality, all fully smooth bounds, and complete native avoidance. In particular even adding normality of the total to these arithmetic inequalities cannot force a native hit for an arbitrary total sharing \(S\). The logarithm's actual coefficients \(1/k\), including its selected initial numerator, supply arithmetic information omitted by these hypotheses.

## 5. Exact finite certificate and Wave II handoff

**Finite certificate.** The [standalone verifier](../../scripts/phase60_w1_b1_log_astra.py) enumerates every pair \((u,v_0)\) on the \(720\times720\) mesh satisfying the separation inequality. Among its 313,200 pairs, 4,320 have exact separation equality and 3,996 have a nearest-grid tie. It tests every ninth shift and perturbations at both thresholds. There are 39,972 signed nested-floor tests, including 7,122 crossings with the stated one-sided endpoints. The analytic bound is tested by the exact inequality \(Q^3(v+2^{-t})^2<1\) on each of the five specified packets. An independent ordinary Taylor enclosure brackets the fixed atanh head error. Two-sided interval arithmetic pins every label and every remainder terminal floor, including all rational translations. Positive partial sums for \(S\) include the \(3q\) term in this independent reading. No finite approximation to \(X\) is used as an equality.

For \(q=9,27,81,243,729\) in order, the literal short counts \(M_q\) and genuine window counts \(H_{W_q}(0)\) both read \(0,0,3,6,26\) in this sample. The native whole-packet counts are \(2,12,24,56,192\). The separated window counts are \(1,2,6,20,56\). Stdout records the complete nine-component window and packet vectors for the logarithm and controls (b),(c) at every \(q\). At \(q=243\) the published 94-bit-grid BA-268 lift gives zero short hits and nine zero genuine window counts. Its native count remains zero through all 47 rows ending at binary shift 336, and equals 52 on the full packet.

**Wave II handoff for B2.**

1. Use \(q=729,\ B_q:i=730,732,\ldots,2186,\ W_q:i=730,732,\ldots,910\). Take \(p=81,\ h=3,\ s=2,\ T=16\), first row offsets \(k=4,85\) from \(i_0=730\). The two starts are \(n=369,450\), binary entries \(\ell=738,900\), each with labels \(3,3,0,2,1,0\). The zero three rows after the terminal zero guards that terminal test. Both guards fit.
2. The exact unwrapped numerator is the following integer at each indicated \(\ell\):
   \[
    E_\ell=\operatorname{lcm}(1,\ldots,\ell)/3,\qquad
    J_\ell=\sum_{\substack{1\le m\le\ell\\m\notin\{3,9,27,81,243,729\}}}
                 (E_\ell/m)\,2^{\ell-m}.
   \]
   Each quotient in the sum is an integer. Use \(L_\ell=124416,\ J_\ell=L_\ell k_\ell+w_\ell,\ 0\le w_\ell<L_\ell\). The seeds are \(57280,69440\), and \([k_\ell]_{64}=20,28\). The SHA-256 digests of the full unwrapped integers encoded as unsigned ASCII decimal with no trailing newline are respectively \(\mathtt{5f88ba5666355fb8567ef6486d796ca37e51dc9fc7ee9db059f04f29b62dddff}\) and \(\mathtt{3feef299042650db1d3c6f71b05de8363171c131ea45ea52e7f47d51dc2c960d}\).
3. Independently round \(E_\ell(2^\ell(f-s_q)-\sum_{r=\ell+1}^t2^{\ell-r}/r)\) by \(\lfloor\cdot+1/2\rfloor\), with \(e=2186,t=5334,m=1779\). If \(C_t=\sum_{r=1}^t2^{-r}/r\), the signed error from \(J_\ell\) before rounding is \(E_\ell 2^\ell(f-C_t)\). Here \(f-X<0,\ X-C_t>0,\ E_\ell2^{\ell-t}<1/16\); the resulting error lies strictly between \(-1/16\) and \(1/(16(t+1))\). All digits use Euclidean floors, including signed representatives and an exact upper-cell entry. In the first block the short and genuine words are both \(030\), giving matches at binary shifts 740 and 742. In the second both are \(001\), missing all three tested rows. Use the signed displacement of §2 with \(A=2^{900}-2^{738}\). This pair tests the fixed origin, exact drift, rounding and both possible outcomes.

**Wave II handoff for A.** Supply the \(\{2,3\}\)-smooth bound at \(\epsilon=1/2\) for the common denominator \(q2^{w+2}\) to eliminate early ambiguity. Supply the same bound for arbitrarily small fixed \(\epsilon>0\) at \(3\cdot4^n\) to deduce \(Z_{W_q}\to\infty\). Both reductions work with every numerator. The quantitative return from A3 is \(\sum_j H_{W_q}(j)\ge2Z_{W_q}\) and a fixed pair on a subsequence. A positive proportional bound for \(Z\) would additionally give the discrepancy implication in §3. The Cantor control meets the entire fully smooth premise.

**Verification receipt.** Mathematical baseline \(\mathtt{3d2f23779f8f7aca95a7f16a57007949ee0d33fb}\), Phase 59 receipt and tested checkout \(\mathtt{28da3c13618aadf70d8c002d9a2c02e8aaaef29e}\), branch *research/phase-60-classical-digit-distribution*. The two B1 files are uncommitted. The verifier uses only the Python standard library. Its AST audit rejects floating and complex literals and constructors, true division (including augmented division), and removable assertions, and exercises eight rejection probes. Run from the root:

~~~sh
python -I -B scripts/phase60_w1_b1_log_astra.py
python -I -B -O scripts/phase60_w1_b1_log_astra.py
~~~

Windows AMD64 CPython 3.13.13 ran these commands in 3.42 and 3.43 seconds. Hail Linux x86-64 CPython 3.14.4 ran the identical source bytes in 6.30 and 6.48 seconds from an anonymous memory-backed file with the same flags. All four processes exited 0, stderr was empty, and ASCII/LF stdout was byte-identical across modes and hosts.

- Source, 14,225 bytes, SHA-256 **de7331fcf5bf951cccabd6597c5c70fc68b5f86fe57cf2b0ded6de2fa4355be6**.
- Stdout, 1,872 bytes, SHA-256 **c1fe71f2191628ce891f1502b60b8e06d7398059966823801b946057488b1d70**.
- Stderr, zero bytes, SHA-256 **e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855**.

**Evidence boundary.** The row geometry, signed displacement, counting implications and controls are paper arguments (using Stoneham normality of \(S\) as External input for the normality clauses in §3 and §4(b)–(c)). The actual five-packet vectors and paired-entry outcomes are finite certificates. Logarithm asymptotics using Krisman remain conditional on the Track A replay. Native recurrence on unbounded literal packets, the stated short surplus and a native positive proportion remain open. This track received author self-review. Cross-provider review is not independent human peer review.
