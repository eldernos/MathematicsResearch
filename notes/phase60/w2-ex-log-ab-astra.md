# Phase 60 exchange · One logarithm prefix, nine shifted decompositions

**Paper proof using External input.** On every sufficiently late early window of the literal \(X=\ln 2\), a single rational interval settles all nine genuine quarter words and all eighteen half-up rounded remainder words simultaneously. At each of the diverging number of \(4/17\)-separated rows, two shifts from different residue classes modulo 3 match. Some fixed pair has diverging counts of simultaneous matches along one subsequence. The minimum remains two. The sharp common clearance for two shifts increases from \(1/120\) at \(1/5\) to \(7/408\) at \(4/17\). The logarithm input is Krisman's smooth-denominator theorem at Track A's verified Hail pin.

**Paper proof without external input.** The same rational \(\operatorname{atanh}\) prefix always recovers every *raw Taylor* residue on the **entire** packet, with zero ambiguity, by rounding one absolute integer and running the Taylor recurrence backwards. The genuine rounded word has a different carry. At \(q=27,i=28\) the coarse endpoints agree throughout the early window and the genuine and raw residues differ for both multipliers. Thus the exact raw count requires the origin or the carry correction. **Conditional (with Stoneham normality as External input, §4).** Fixed positive raw bias or a fixed entropy deviation at **any one of the nine shifts** suffices for a discrepancy gap of the original total. Whether the literal numerators give either margin on unbounded proportional windows is **Open**.

## 1. Objects exchanged on each row

Take \(q=3^a,\ a\ge2,\ i=2n=q+1+2k,\ 0\le k<q,\ e=3q-1,\ w=2\lfloor5q/8\rfloor\). The packet \(B_q\) contains all \(q\) starts and \(W_q\) ends at \(i=w\). Write \(d(z)=\lfloor4z\rfloor\bmod4,\ [z]=\lfloor z+1/2\rfloor\), using Euclidean floors and least nonnegative residues for either sign. Define
\[
 S=\sum_{h\ge1}\frac{2^{-3^h}}{3^h},\quad s_q=\sum_{3\le3^h\le q}\frac{2^{-3^h}}{3^h},\quad
 G_i=2^i s_q,\quad T_i=\sum_{m=1}^i\frac{2^{i-m}}m,\quad Y_i=T_i-G_i.
\]
Only the pure powers \(3,9,\ldots,q\) are omitted from \(Y_i\). The 5 and 7 rays are retained. Let \(E_i\) be the lcm of the retained indices through \(i\), \(J_i=E_iY_i\in\mathbb Z\). For \(0\le j<9\) put \(S_j=S+j/9,\ R_j=X-S_j,\ Y_{i,j}=Y_i-2^ij/9\). The true tail \(\tau_i=2^iR_j-Y_{i,j}\) is independent of \(j\), positive and less than \(1/(i+1)\). The exchanged observations are

- \(C_{n,j}=d(2^iR_j),\ L_{n,j}=d(3\cdot2^i S_j)\). The genuine count \(H_I(j)\) and \(H_I(C_j\mid L_j)\) use **all** starts in \(I\). The letter \(H\) without a shift argument denotes Shannon entropy in bits when its argument is a random variable.
- \(P_{n,j}^{(b)}=[bY_{i,j}]\bmod4\), \(Q_{n,j}^{(b)}=[b2^iR_j]\), \(U_n^{(b)}=[bT_i]\bmod4\), \(b=1,3\). For a raw-bias comparison on \(I\), use \(P_{n+1,j}^{(b)}\) at the **second** start of each internal pair. The clock \(b2^{2n}(s_q+j/9)\) and total phase are at its **first** start. Adding \(2^i(s_q+j/9)\) inside the unrounded head restores the same \(T_i\) at every shift.
- \(Z_I(s)=\#\{n\in I:\|3\cdot4^nX\|\ge s\}\), with equality counted and \(\|\cdot\|\) the distance to the nearest integer. \(D^-(X;4)=\liminf_N D_N\), where \(D_N\) is extreme interval discrepancy of the first \(N\) phases, starting at \(n=0\).

Hail's field named \(\mathtt{rounded}\) is \(U\) on each recorded row. B2's raw residue is \(P\). Finite count vectors also depend on including the entry or restricting to internal terminals. [A, §§3–4](w1-a-allradix-logpi-sol.md) · [B1, §§1–3](w1-b1-log-clock-astra.md) · [B2, §§1–3](w1-b2-log-bias-sol.md) · [Hail row definitions](../../scripts/phase60_hail_log.py)

## 2. The common grid and the unwrapped integer

Put \(E^*=\mathrm{lcm}(1,\ldots,e),\ t=e+\lfloor\log_2 E^*\rfloor+5,\ m=\lfloor(t+3)/3\rfloor\). This fixes the B1 cutoff, including at both handoff entries. B2's optional ceiling convention has one extra bit which the following bounds do not require. Use
\[
 f=2\sum_{r=0}^{m-1}\frac{1}{(2r+1)3^{2r+1}},\qquad
 v=\frac{2^{1-3q}}{3q},\qquad
 x_-=f-s_q-v,\quad x_+=f+2^{-t}-s_q .
\]
The positive geometric tail gives \(0<X-f<2^{-t}\) and \(0<S-s_q<v\), so \(R_0\in(x_-,x_+)\).

**Paper proof using External input, common grid theorem.** Let \(D=q2^{w+2}\). Eventually \(\lfloor Dx_-\rfloor=\lfloor Dx_+\rfloor\). Indeed a difference gives \(x_-<h/D\le x_+\). The rational \(c=s_q+h/D\) has \(Dc\in\mathbb Z\), since \(q2^q\mid D\). Then \(|X-c|\le v+2^{-t}=O(2^{-3q})<D^{-3/2}\) eventually, as \(\log_2D=(5/4+o(1))q\). This contradicts the smooth bound for \(X\) at \(\epsilon=1/2,\ P=\{2,3\}\). Attainment of an upper endpoint is included in this exclusion. The same proof works at each fixed cutoff \(i\le(3-\xi)q,\ 0<\xi<2\), with \((1+\epsilon)(3-\xi)<3\).

For \(i\le w\) the boundaries for \(d(2^i(R_0-j/9))\) are \(j/9+h/2^{i+2}\). For half-up rounding of \(b2^i(R_0-j/9)\) they are \(j/9+(2h+1)/(b2^{i+1})\). All are on \(D^{-1}\mathbb Z\), since \(9,b\mid q\). Thus a single grid cell determines every genuine \(C,Q\) above. The same proof even covers offsets with denominator dividing \(q\) and odd positive multipliers dividing \(q\) in the rounding test. The old B1 dyadic digit alone would leave a tripled half-boundary such as \(1/6\) inside its cell. The enlarged grid is essential to this inference for \(b=3\).

Equivalently at terminal scale \(b2^{e+1}\), for \(R_j\) take the floor of the lower open endpoint and the ceiling of the upper minus one. Their difference is at most one since \(b2^{e+1}(v+2^{-t})<1\) for \(q\ge9\). For either candidate \(A\) the rounded row is
\[
 \left\lfloor\frac{A+2^{e-i}}{2^{e+1-i}}\right\rfloor .
\]
For consecutive candidates \(A,A+1\), a change requires \(A+1\equiv2^{e-i}\pmod{2^{e+1-i}}\). At most one packet row qualifies, since the nonzero integer \(A+1\) then has valuation \(e-i\). Zero never qualifies. The common-grid theorem removes that ambiguity everywhere on \(W_q\) eventually. It also settles both B1 terminal digit candidates there, even when the full terminal floors differ.

**Paper proof, exact raw readout on every \(B_q\), without Krisman.** Write \(C_t=\sum_{k\le t}2^{-k}/k,\ V_{i,t}=\sum_{i<k\le t}2^{i-k}/k\). At \(i=e\), or separately at any packet row,
\[
 \widehat J_i=\left[E_i\left(2^i(f-s_q)-V_{i,t}\right)\right]=J_i .
\]
The signed error before rounding is \(E_i2^i(f-C_t)\), strictly between \(-1/16\) and \(1/(16(t+1))\), by the two positive logarithm tails and \(E_i2^{i-t}<1/16\). This is an **absolute** integer recovery. Starting only with \(J_e/E_e\), run \(Y_{k-1}=(Y_k-1/k)/2\) backwards for \(q+1<k\le e\), including the intervening odd indices. No core coefficient occurs there. Half-up rounding the reconstructed \(b(Y_i-2^ij/9)\) now decides every raw cell and every tie, on \(B_q\) itself. One can equivalently apply the numerator formula at every entry. This is a single rational logarithm prefix and known rational Taylor coefficients.

A genuine word by itself still has a replacement cost. The difference \(Q_{n,j}^{(b)}-[bY_{i,j}]\) is zero or one. A change forces the genuine fraction into \([1/2,1/2+b/(q+2))\). Its next \(h\) iterates are below \(1/4\) if \(4^{h+1}b\le q+2\). Thus at most \(\lceil M/(h+1)\rceil\) of \(M\) consecutive decisions change, taking \(h=0\) if necessary. The eventual single-terminal **genuine** test drops the extra one-candidate error from B2's bias threshold. It still needs this replacement budget when used in place of the exact raw readout. At \(q=27,i=28\) the native raw and genuine residues are \(2,3\) for \(b=1\) and \(3,0\) for \(b=3\), even with full common-grid agreement. This is the entry row. At \(q=243,i=266,j=2\) both multipliers change on an **internal terminal**, again with grid agreement. These finite witnesses refute the rowwise identity. Eventual absence of replacements on literal native windows is unproved.

## 3. Separated rows, clearance and the quantifiers for the logarithm

**Paper proof, sharp covering lemma.** Fix one row, \(u=\{4^n X\},\ g_j=\{4^n S+4^nj/9\}\). The projections of the \(g_j\) modulo \(1/4\) form a grid of spacing \(d_0=1/36\). Each lift \(g_*=(u+k)/4\) has a common compared phase \(3g_*\equiv u-g_*\). Its distances to the left and right ends of its quarter are \(b_0=\{3u\}/4,\ c_0=1/4-b_0\). For displacement \(z=g_j-g_*\) the two phases move by \(3z,-z\). At common clearance \(\lambda>0\) the permitted closed interval is
\[
 \max\bigl(-(b_0-\lambda)/3,-(c_0-\lambda)\bigr)
 \ \le z\le\
 \min\bigl((c_0-\lambda)/3,b_0-\lambda\bigr).
\]
For \(0<\lambda\le\min(b_0,c_0)\) its length is the minimum of \(4(b_0-\lambda)/3,\ 4(c_0-\lambda)/3,\ (1/4-2\lambda)/3\). Conversely, if both phases have this clearance in one quarter, their lifts have weighted average (one part label, three parts remainder) equal to the ideal common phase. This also handles the circle cut.

For \(s=1/5\) or \(4/17\), separation gives \(\min(b_0,c_0)\ge s/4\). For \(k=1,2\), set \(\lambda_k=s/4-k/48\). The length is at least \(k/36\) since \(1/4-2\lambda_k\ge3k/36\). Hence \(k\) consecutive projected grid points have common clearance at least \(\lambda_k\). These constants are sharp. At \(u=s/3\) put a grid point at the lower end of this interval of exact length \(k/36\). Only \(k-1\) points are strictly interior. For multiplicity alone take \(n\equiv0\bmod3,\ v_0=-1/1000\bmod1,\ g_j=v_0+j/9\bmod1,\ u=s/3\). Direct Euclidean floors give precisely \(j=5,7\) at each threshold. These are examples for the row geometry with arbitrary origins.

Thus the nearest-grid displacement \(1/72\) and its worst label movement \(3/72\) are unchanged. The sharp guaranteed **remaining** clearance for one match is \(7/240\) or \(31/816\), and for two it is \(1/120\) or \(7/408\), respectively. Projected neighbors differ in index by a unit modulo 9, since their difference multiplied by \(4^{n+1}\) is \(\pm1\bmod9\). Define \(P_I(j,h;s)\) to count simultaneous matches on the separated rows. For any row set,
\[
 \sum_j H_I(j)\ge2Z_I(s),\qquad
 \max_j H_I(j)\ge\lceil2Z_I(s)/9\rceil,\qquad
 \max_{\substack{j<h\\3\nmid h-j}}P_I(j,h;s)\ge\lceil Z_I(s)/27\rceil .
\]
Assign a consecutive matching pair to each separated row. Exactly 27 unordered pairs have distinct residue classes modulo three. This improves the 36-pair denominator and preserves simultaneity. It leaves the native index undetermined.

**Paper proof using External input, named-constant conclusion.** For every integer \(K\ge1\) there is \(a_0(K)\) such that for **every** \(a\ge a_0(K)\) all endpoint agreements of §2 hold on \(W_{3^a}\), both restored nonzero counts exceed \(K\), \(Z(1/5),Z(4/17)>K\), and both displayed maxima exceed \(K\). Counts may be restricted to internal starts by discarding an endpoint. There exist a fixed unit-difference pair \(j<h\) and \(a_m\uparrow\infty\) with \(P_{W_{3^{a_m}}}(j,h;4/17)\to\infty\). Both matches occur on the same rows, with the two-point clearance just proved if the pair is selected among the guaranteed neighbors. The maximizing pair need not be constant on all late windows. The containing packets satisfy the same lower bounds. On prefixes the two maxima divided by \(\log N\) diverge, by A3's superlogarithmic count.

Here A3 excludes long \(1/5\)-quiet runs by approximants with denominator \(3\cdot4^p\). Each restored quiet run similarly approximates \(X\) at \(b4^p\). At \(4/17\), a quiet run consists of multiplications followed by folds about \(1/5\). At the junction \(u'\) the second approximant has denominator \(15\cdot4^{u'}\). Use support \(\{2,3,5\}\) for this last application to \(X\), or apply the affine theorem to \(5X\) on \(\{2,3\}\). An assertion solely about \(X\) on support \(\{2,3\}\) does not supply the denominator 15 in that proof. At every arbitrarily small fixed excess slope the waiting estimate yields arbitrarily many hits by partitioning a proportional window into a fixed number of smaller proportional intervals. The thresholds are ineffective. [Track A, proof and Hail replay](w1-a-allradix-logpi-sol.md) · [Krisman, pinned StatementB](https://github.com/telaviv/log-base-b-irrationality-exponent/blob/7c531763a45e8d40ad13b902afd3579614e035c6/MuBLog/Statements.lean#L43)

**Paper proof without Krisman.** All rowwise covering and exact Taylor readout statements hold. The CC-05 integral argument gives an all-denominator bound of fixed exponent \(\nu_0=\log(180)/\log(4/3)<19\), hence also the advertised ratio 34. The Phase 59 waiting argument gives prefix counts at least \(\log N/\log\nu-O(1)\) for either restored activity and for \(Z(1/5)\), and \(\log N/(2\log\nu)-O(1)\) for \(Z(4/17)\), with \(\nu=\nu_0\) or 34. The two covering maxima inherit the factors \(2/9\) and \(1/27\) for the respective separation count. In particular a fixed pair occurs infinitely often on prefixes. This requires no external input. At \(\nu=\nu_0\), groups of three successive full packets suffice for a late \(1/5\) hit, six for \(4/17\), because their end/start ratios exceed \(\nu,\nu^2\). With Marcovecchio's Theorem 1.1 as **External input**, \(\nu=3.57455391\) gives two and three full packets, respectively. None of these fixed-ratio waits supplies divergence inside each \(W_q\), or agreement of the prescribed coarse bracket there. [Phase 59, §2, including CC-05 proof and restricted-denominator refinement](../phase59/w2-ex-log-pie-astra.md) · [Marcovecchio, Theorem 1.1](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1)

## 4. What a shifted bias or entropy deviation would prove

**Conditional, for the same total \(X\).** Fix a sequence of consecutive \(I\subset B_q\) on unbounded packets, \(N=1+\max I,\ M=|I|-1,\ M/N\to\rho>0\). Each label clock \(4^n S_j\) is locally uniform on these intervals. Indeed \(S\) is base-4 normal by Stoneham, and on each \(n\bmod3\) progression the rational ninth is a constant translation and the original phases are uniform by base-\(4^3\) normality. Differencing prefixes on a proportional interval preserves the limit, uniformly over arcs. Replacing \(S\) by \(s_q\) costs \(o(1)\) in phase uniformly on \(B_q\). The same observations hold after multiplication by fixed \(b\). These applications use Stoneham normality as **External input**. The local native clock also has B2's direct incomplete-sum estimate. [Stoneham normality of \(\alpha_{2,3}\), Bailey–Borwein](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf)

1. Let \(F_{a,j,b}\) count internal terminal residues \(P_{n+1,j}^{(b)}=a\). If \(\limsup|F_{a,j,b}/M-1/4|\ge\delta>0\), then \(D^-(X;4)\le1-\min(1/b,\rho)\delta\). In particular the gap is \(\delta/5\) on \(W_q\), for both multipliers. To see this, take an arc of length \(\ell\) containing all but \(Nv\) prefix phases. On its good first starts, the allowed shifted clock interval for a fixed residue has reference length \(1/4\), broadened or narrowed by at most \(b\ell+b/(4(q+2))\) by the total and Taylor tail. Consequently \(|F-M/4|\le bM\ell+Nv+o(M)\). Take the infimum cost \(\ell+v=1-D_N\) in the limit. The nine choices change only the clock and absolute head. A maximum over the finite choices \(a,j,b\) suffices by subselection.
2. Let \(p_j=H_I(j)/|I|\). The match flag and the conditional three-way miss give
   \[
   H_I(C_j\mid L_j)\le f(p_j)=h_2(p_j)+(1-p_j)\log_2 3 .
   \]
   A surplus \(\eta>0\) over \(\log_2 3\) gives \(p_j\ge p_*(\eta)\), the inverse of \(f\) on \([0,1/4]\) at \(\log_2 3+\eta\), for feasible \(\eta\le\log_2(4/3)\). The sharpness law chooses the matching cell with probability \(p_j\) in every label column and splits the rest equally. A deficit need not give a single match.
3. Let \(U_{\rm off}\) put mass \(1/12\) in each off-diagonal cell. If the shifted table stays at total variation distance at least \(\sigma>0\) from this law on a subsequence, then
   \[
      D^-(X;4)\le 1-\frac{\sigma}{\max(16/3,1/\rho)} .
   \]
   For clarity, when the prefix cost is small, two consecutive good starts lie in the extremizing arc. Their lifts \(x,y\) give a radix-fixed \(c=(4x-y)/3\bmod1\). The hull of \(c\) and the lifted arc has length at most \(4\ell/3\). Compare \(C_{n,j}\) with \(d(c-4^n S_j)\) while keeping the label. The comparison table tends to \(U_{\rm off}\) by the shifted clock and the twelve equal subdivisions. On good starts the four swept boundaries cost at most \(16\ell/3+o(1)\) in fraction, and exceptional starts cost \(Nv/|I|\). Prefix costs at least \(1/4\) already imply the displayed bound. A diagonal proportion \(p_j\) gives \(\sigma\ge p_j\). For a fixed entropy deviation of **either sign** of size \(\eta\) (in the feasible ranges \(\eta \le \log_2(4/3)\) for surplus above \(\log_2 3\) and \(\eta \le \log_2 3 < 2 = g(3/4)\) for deficit below \(\log_2 3\)), the same coupling yields a gap at least \(g^{-1}(\eta)/\max(16/3,1/\rho)\), where \(g(r)=h_2(r)+r\log_2 3\) on \([0,3/4]\). Indeed the replacement flag bounds the change of either conditional entropy by \(g(r)\) at replacement rate \(r\). For a surplus on \(W_q\) the diagonal also gives the gap \(3p_*(\eta)/16\). [B2, inequalities (1), (6) and (8)](w1-b2-log-bias-sol.md)

These are additional tests available at nonzero shifts. Their antecedents are density or fixed-margin estimates. For example, \(Z_I(s)/|I|\ge\beta>0\) on a subsequence already gives a gap. For \(\ell<s\) each separated internal pair has an exceptional endpoint, so \(2Nv\ge Z_I(s)-1\). Thus the gap is at least \(\min(s,\rho\beta/2)\). Divergence of counts at an unspecified rate supplies no such \(\beta\).

## 5. Same-core diagnostic matrix

Quantities below are limits on \(W_q\) as \(a\to\infty\), with raw and restored residues on internal terminal rows. For the three fixed control laws the same limits hold on \(B_q\). A smooth bound means that for each fixed finite prime set and every \(\epsilon>0\), *all* large supported \(Q\) and all integer numerators obey the exponent \(1+\epsilon\) inequality. The limit of a shifted hit count is expressed as its fraction of rows. In the sixth row, “units” means \(j=1,2,4,5,7,8\). The fair Cantor and digit-coupled Cantor columns use different \(Y\)'s.

| Diagnostic | BA-268, translate chosen per packet | \(4S+1/3\) | \(4S+Y\), fair Cantor, almost surely | \(4S+Y\), B2 digit-coupled | Literal \(\ln 2\) |
|---|---|---|---|---|---|
| Smooth approximation | Each fixed rational translate inherits Krisman. Uniform thresholds fail across the chosen packets. | Fails already on \(\{2,3\}\). | Holds for every finite support on the same full-measure set. | Undetermined here. | Holds by Krisman, External input. |
| Base-4 normality | Varying total. For an individual rational translate, equivalent to normality of \(\ln2\). | Yes. | Yes on that full-measure set. | **No**, by the restored law below. | Open. |
| Raw \(b=1,3\) | Both uniform. | Both uniform. | Both uniform. | \((1,4,7,4)/16,\ (13,12,11,12)/48\). | Persistent bias open for either multiplier or any shift. |
| Restored nonzero fractions or counts, \(b=1,3\) | Zero on internal terminals eventually. The entry may be active. | Fractions \(3/4,3/4\). | Fractions \(3/4,3/4\). | Fractions \(57/80,51/80\). | Both counts diverge on every \(W_q\) with Krisman. Densities open. |
| Native \(H_I(0)\) | Eventually zero on \(W_q\). | Identically zero. | Identically zero. | Identically zero. | Positive on finite packets. Recurrence on unbounded packets open. |
| Other eight \(H_I(j)/\lvert I\rvert\) | All zero eventually on \(W_q\). | Units \(2/9\), \(j=3:1,\ j=6:0\). Exact on \(B_q\) for \(q\ge243\). | Units \(205/864\), \(j=3,6:5/12\). | Units \(3/14\), \(j=3,6:1/3\). | Max count diverges, and one fixed pair diverges simultaneously on a subsequence. Positive fraction open. |
| Native \(H(C\mid L)\) | Tends to \(\log_2 3\). | \(\log_2 3-2/3\). | \(3/2<\log_2 3\). | \(1<\log_2 3\). | Either sign of a fixed asymptotic margin open. |
| Unadjusted \(f\) and \(J_\ell\) | Rejects the nonzero CRT lift despite the protected seed. | Different origin. | Different origin. | Different origin. | Recovers the full integer with the stated signed error. |

**Paper proof (with Stoneham normality as External input for \(4S+1/3\)), origins and smoothness.** BA-268 retains \(S,\tau_i\), the in-packet Taylor increments and the protected lattice tests. At \(i_0=q+1\) its CRT grid \(G\ge 2^r/((r+1)r^4),\ r=\lceil i_0/3\rceil\), makes \(\|2^{i_0}X'\|=O(1/G)\). The phase remains exponentially close to zero on \(W_q\). One dyadic denominator \(2^{i_0}\) per chosen total already defeats a uniform \(\epsilon=1/4\) threshold. All shifted quarter comparisons miss by the rational finite-core clearance. The locally uniform shifted clock yields \(U_{\rm off}\) and uniform raw limits for every \(j\). Thus even testing all nine shifted entropies and both shifted raw vectors together cannot force a margin just from this clock and the increments. For \(4S+1/3\), approximants \(4s_q+1/3\) have denominator dividing \(q2^q\) and error \(<4v<(q2^q)^{-2}\) eventually. Its normality still follows from the normal core and the fixed orbit of \(1/3\). The shifted displacement there is \((3-4^{n+1}j)/9\bmod1\), giving the exact B1 law. Every Cantor point with digits 1 and 2 has native remainder-label displacement in \([1/3,2/3]\) at every start. A verified literal native match therefore also distinguishes every one of those totals from \(X\). [B1, §4, including the exact packet counts and the fair-Cantor smooth bound](w1-b1-log-clock-astra.md) · [B2, §4, translated raw and table laws](w1-b2-log-bias-sol.md)

### Fair Cantor and digit-coupled Cantor calculations

**Paper proof using External input for the normal core.** Put \(t_n=\{3\cdot4^nS\}\), \(y_n=\{4^nY\}\). For fair independent Cantor digits the pair \((t_n,y_n)\) has product limiting law (uniform, fair Cantor), also on each \(n\bmod3\) class, almost surely. For a fixed cylinder in the next \(m\) digits of \(Y\), multiply its centered indicator by a bounded deterministic indicator for \(t_n\) in a rational interval. Disjoint blocks are independent, giving variance \(O(m/N)\) for the weighted mean. Chebyshev and Borel–Cantelli on square prefix lengths, then bounded interpolation, prove convergence to zero. Take the countable intersection over cylinders, rational clock intervals and classes, and use the normality of \(S\) in base \(4^3\). The same proof with \(\{4^nS\}\) gives normality of the total. Proportional-window limits follow by differencing prefixes. Intersect with B1's full-measure smooth family. Conditional on \(L\), the unused within-quarter coordinate is uniform independent of \(y_n\). Thus the increment \(C-L\bmod4\) has probabilities \(1/4,1/2,1/4\) at \(1,2,3\). The first has probability \(\mathbb E(2-4Y)_+=1/4\) by conditioning on the first Cantor digit, and symmetry gives the last. Both raw marginals are uniform since \(t_n+y_n\) modulo one is uniform.

Here are reproducible rational reductions for **all nine** hit densities. Write \(r=\{4^nj/9\}\). In the fair case the conditional probability is \(\mathbb E(1-4\|Y-4r\|)_+\). With \(A(x)=\mathbb E(x-Y)_+\), use
\[
 A(x)=(A(4x-1)+A(4x-2))/8,\qquad
 A(x)=0\ (x\le1/3),\quad A(x)=x-1/2\ (x\ge2/3).
\]
For each lift \(z\) of \(4r\) relevant to the support, add \(4(A(z+1/4)-2A(z)+A(z-1/4))\). For \(r=0,1/9,\ldots,8/9\) the values are
\[
 (0,\ 1/2,\ 5/288,\ 5/12,\ 7/36,\ 7/36,\ 5/12,\ 5/288,\ 1/2).
\]
Averaging over the three start classes gives the matrix.

For B2's specific control define \(F(t)\) by replacing each digit \(d\) of \(t\) with \(f_d=1,1,2,2\) for \(d=0,1,2,3\). Use \(Y=F(\{3S\})\), so \(y_n=F(t_n)\). With \(t\) uniform, let \(V=t+F(t)\), \(Z=4t+3F(t)\). For each variable, peeling off the first digit gives \((a+V')/4\) or \((a+Z')/4\) respectively, with uniform increments
\[
  a_V=(1,2,4,5),\qquad a_Z=(3,7,14,18).
\]
Supports are contained in \([1/3,5/3]\) and \([1,6]\). At most two first-level interiors or closed supports meet at any point, so a supremum atom mass is at most half itself. Both laws are atomless. The digit map is continuous off the countable radix endpoints, enough for these limiting laws on proportional windows. Symmetry gives \(\Pr(V<1)=1/2\). Conditional on \(L=d\), \(C=d+f_d+\lfloor V'\rfloor\bmod4\) gives precisely one bit. The raw vector is the law of \(d(bV+1/8)\). For the restored vector write \(\{4^n S\}=(k+t)/3\) in the limiting law, with \(k=0,1,2\) uniform independent of \(t\). Then \(4\{4^nS\}+F(t)=(4k+Z)/3\). The inherited Taylor error tends to zero and none of the limiting round boundaries has mass. The laws of \(d(b(4k+Z)/3+1/8)\) are
\[
 (23,20,17,20)/80,\qquad(29,20,11,20)/80 .
\]
In particular the first vector refutes base-4 normality for this explicit control, since a uniform total phase would give \(1/4\) for each interval. It cannot be substituted for a member of B1's smooth-**normal** full-measure set.

For details of the exact evaluations, a marginal CDF \(D\) satisfies \(4D(z)=\sum_aD(4z-a)\), with outside values 0 and 1. Solve on the ninth grid for \(V\), on integers for \(Z\), then apply the same recurrence to dyadic refinements. These systems are unique by the at-most-two-interior-children bound. Sum CDF differences across the half-up cells to get the raw and restored vectors. For the shifted match use \(G(x,z)=\Pr(t<x,V<z)\). For \(0<x<1,\ 1/3<z<5/3,\ d=\lfloor4x\rfloor\),
\[
 4G(x,z)=\sum_{h<d,\ h\ge0}D_V(4z-a_{V,h})+G(4x-d,4z-a_{V,d}).
\]
At \(x\le0\) or \(z\le1/3\) use zero, at \(x\ge1\) use \(D_V(z)\), and at \(z\ge5/3\) use the clipped \(x\). Sum the rectangle masses with label \(d(t+3r)\) equal to \(d(V-r)\). Each recurrence has one unresolved child on a finite rational grid, and any cycle sums geometrically. In order of \(r=0,1/9,\ldots,8/9\), the probabilities are
\[
 (0,\ 1/2,\ 0,\ 1/3,\ 1/7,\ 1/7,\ 1/3,\ 0,\ 1/2).
\]
Averaging the three \(r\)'s gives the coupled column. The fair and coupled fractions come from these limiting-law equations. The verifier solves the finite systems over rationals. Hail's popcount-based Cantor input and B1's periodic \(2/5\) fixture are two further native-avoiding examples. Neither fixture represents the almost-sure product law or the digit-coupled law.

## 6. Finite certificate and exchange receipt

**Finite certificate.** The verifier reads the sealed Hail packet, recomputes masks from both digit vectors on all 3,276 rows and checks a unit-difference matching pair at all 1,989 \(1/5\)-separated and 1,765 \(4/17\)-separated rows. There are zero misses at either threshold. Shift **5168 is the sole false short hit in \(B_{2187}\)**, with following labels \(2,1,2,2\). Across all six packets there are two, at \((q,i)=(243,422),(2187,5168)\). For \(q=243,729\) the verifier independently rebuilds the literal rows, including both separation flags, all nine label and remainder digits, all short native digits and both Hail restored residues. The absolute, raw, restored, shifted and entropy readouts run on those same rows. [Sealed packet](manifests/p60-ln2-same-rows-results.json) · [Wave I Hail report](w1-hail-engine-sol.md) · [Exchange verifier](../../scripts/phase60_w2_ex_log_ab_astra.py)

| Literal early-window observation | \(q=243\) | \(q=729\) |
|---|---|---|
| Binary shifts, window / internal terminal rows | \(244,246,\ldots,302\), 30 / 29 | \(730,732,\ldots,910\), 91 / 90 |
| \(e,t,m\) | \(728,1779,594\) | \(2186,5334,1779\) |
| \(Z(1/5), Z(4/17)\) | \(20,18\) | \(56,52\) |
| Nine genuine window counts | \(6,7,6,12,9,10,6,8,10\) | \(26,18,21,21,22,25,23,24,24\) |
| Raw internal vectors, \(b=1\), then 3 | \((8,6,5,10),(6,7,8,8)\) | \((30,22,18,20),(20,23,24,23)\) |
| Restored internal vectors, same order | \((8,2,10,9),(5,8,10,6)\) | \((17,24,24,25),(24,20,30,16)\) |
| Raw entry / restored entry, each for \(b=1,3\) | \((3,0)/(0,3)\) | \((1,2)/(0,3)\) |
| Native \(2^{21}(H(C\mid L)-\log_2 3)\), outward bounds | \([627282,627286]\) | \([633726,633730]\) |
| Native conditional collision probability | \(13/45\) | \(497366/1726725\) |
| Early ambiguous rounded rows, all \(j,b\) | 0 | 0 |

The native whole-packet counts are 56 and 192. At native \(b=1,3\) the true-to-raw changes on the **full packets** occur at \((420),(420,556)\) and \((1122),(1122)\), respectively. Neither native early sample changes. Shifted internal changes include \(i=266,j=2\) on \(W_{243}\) and \(i=848,j=1\) on \(W_{729}\), for both multipliers. Stdout includes both samples' nine-count vectors, native joint tables, outward entropy and Fano brackets, and each early shifted entropy bracket and raw vector for the literal, original BA-268, one-third and B2 digit-coupled origins. On the two early windows the BA-268 nine-vectors vanish. Its native whole-packet counts are 52 and 134.

At \(q=243\), the label \(330\) starting at \(i=246\) compares with \(203\), three misses despite six window matches. At \(q=729\) choose \(p=q/9=81,\ h=3,\ s=2\), offsets \(k=4,85\) from \(730\), hence \(n=369,450,\ \ell=738,900\). Both label blocks with guard are \(330210\). The last guard at 910 is included. The short and genuine words both read \(030\) at the first entry and \(001\) at the second, giving matches at \(740,742\) in the first block and none in the second. The absolute recurrence is
\[
  Y_{900}=4^{81}Y_{738}+\sum_{k=1}^{162}2^{162-k}/(738+k).
\]
The repeated finite core shifts by \(-1/3\bmod1\). With \(A=2^{900}-2^{738}\), the genuine remainder displacement is \(AX+1/3-A(S-s_q)\bmod1\). The short displacement is \(AX+1/3+\Omega_{738}-\Omega_{900}\bmod1\), where \(\Omega_i=2^iX-T_i\) and \(\Omega_{738}>\Omega_{900}\) term by term. The two occurrences are distinct evaluations of the same Taylor origin.

Here \(E_\ell=\mathrm{lcm}(1,\ldots,\ell)/3\) at these two entries. Dividing \(J_\ell\) by \(124416\) gives remainders \(57280,69440\) and quotients \(20,28\bmod64\). The raw entry pairs \((b=1,3)\) are \((2,3),(0,0)\). The restored pairs are \((2,2),(2,3)\). Direct rounding with the same unadjusted \(f,t\) and independent backward reconstruction both reproduce the unreduced integer. The two hashes use the unsigned ASCII decimal integer without a newline.

- \(i=738\) — \(\mathtt{5f88ba5666355fb8567ef6486d796ca37e51dc9fc7ee9db059f04f29b62dddff}\).
- \(i=900\) — \(\mathtt{3feef299042650db1d3c6f71b05de8363171c131ea45ea52e7f47d51dc2c960d}\).

**Reproduction.** Run from the repository root. The program audits its source with the AST, exercises rejection fixtures for inexact literals and constructors, true and augmented division, and removable assertions. Arithmetic uses standard-library integers and fractions, including outward rational brackets for the reported logarithms. The one data input is pinned by SHA-256. The optional first argument identifies that same packet in an alternate location.

~~~sh
python -I -B scripts/phase60_w2_ex_log_ab_astra.py
python -I -B -O scripts/phase60_w2_ex_log_ab_astra.py
~~~

Windows AMD64 CPython 3.13.13 and Hail Linux x86-64 CPython 3.14.4 each ran both modes, with exit 0, empty stderr and byte-identical ASCII/LF stdout. Observed ordinary/optimized times were 8.69/8.68 s on Windows and 7.03/7.11 s on Hail. Hail received both files through anonymous memory descriptors. Baseline mathematical revision was `3d2f23779f8f7aca95a7f16a57007949ee0d33fb`, with checkout `28da3c13618aadf70d8c002d9a2c02e8aaaef29e` on `research/phase-60-classical-digit-distribution`. The Wave I inputs and this exchange are uncommitted in the shared checkout.

| Bytes | Artifact | SHA-256 |
|---:|---|---|
| 26,827 | Exchange verifier | `6e2689f13c24f76f3b3899be485308c3e7599c14450943954bb1fd9c2b4c05df` |
| 1,243,611 | Sealed Hail data input | `0630a959f74fb9d3bfb6fa3ad6277faaae5bb6244a00bc792475e6c3b8fa84b0` |
| 11,980 | Stdout, each of four runs | `0a22bb087886c4096f88be02a11e8f75d65fa8f0482e13b944e1b9fc1b76ba88` |
| 0 | Stderr, each of four runs | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

**Open, first arithmetic implication.** The absolute \(J_\ell\) distinguishes the literal origin from all these controls. For native recurrence the next step is to prove that its ensuing *signed* quarter decisions give \(H_{B_q}(0)\ge1\) on unbounded packets, for example by proving escape on unbounded guarded placements. For a discrepancy gap, use the recovered \(J_i\)'s to prove a fixed shifted raw bias on proportional intervals, or prove a fixed positive distance of a genuine shifted table from \(U_{\rm off}\) there. A fixed entropy deviation or a linear shifted hit count suffices. The density conclusion needs a quantitative estimate beyond native recurrence. The smooth theorem locates the windows and settles the words, and the verifier locates the absolute numerators. Neither bounds the required proportions for the literal total.

**Evidence and review.** The new grid, count, reduction and control arguments are **Paper proof**, with author self-review. The smooth logarithm leaf (Krisman), Stoneham normality of \(S\) (§§4–5), and Marcovecchio's Theorem 1.1 (§3) are **External input**. Track A replayed `MuBLog.theoremB` at pin `7c531763a45e8d40ad13b902afd3579614e035c6` using Lean 4.34.1 on Hail, including a targeted leanchecker run. The named-constant applications here are paper deductions. The fixed-margin discrepancy conclusions are **Conditional**. Packet vectors, arithmetic identities tested on specified rows and replay hashes are **Finite certificate**. Literal positive density, a fixed discrepancy gap, `OB-12`, and normality remain **Open**. Cross-provider review is not independent human peer review.
