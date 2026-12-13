# Euler's greedy chain after a near doubling

Phase 65, Wave I, E3b. The input tree is `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. All logarithms without a subscript are natural. The targets are [OB-15 and OB-16](../../docs/benchmarks/occurrence-benchmarks.toml#L308) for BC-16. This is an independent argument from first hits. No result of the literal-change team is assumed.

**Paper proof.** Fix \(b=2\) or \(3\), \(s=b-1\), \(q_j=sb^j\), \(P_j\) the nearest integer to \(q_je\), \(R_j=q_je-P_j\), \(f_j=|R_j|\), and \(\eta=1/(b+1)\). Write
\[
 t(n)=\min\{j\ge n:f_j\ge\eta\},\qquad
 d=2n-t(n),\qquad H(n)=n^{1/80}(\log n)^{79/80}.
\]
There are constants \(c_b,C_b>0\) such that for every sufficiently large \(n\) and **every** integer \(m\ge0\) with \(\max(d,m)\le c_b H(n)\),
\[
 \boxed{\quad t(t(n)+m)-(t(n)+m)\le C_b(\log n+d+m).\quad} \tag{1}
\]
In particular the window includes \(d\) much larger than \(\log n\). A near doubling prevents a second long wait, even when the restart is displaced. Result (1) is asymptotic: the proof is effective in principle, but \(c_b, C_b\) and the threshold are not computed; with the constants displayed in §3 it applies only for \(z\) above roughly \(10^{389}\), and to the full range \(l \le z^{1/80}\) only above roughly \(10^{2781}\), so the effective content on reachable scales is the \(k \ge 4096\) cubic-range statement below. The key is a simultaneous integer approximation to three products of the forward and backward Euler tails. Its four shifted columns have full rank. A one-term approximation to the signed half-integer in Phase 63 loses this effect.

**Paper proof (depends on the Finite certificate of §4).** Let \(Q_k\) be the full Padé denominators below, \(Q_k\le b^{t(n)/2}<Q_{k+1}\), \(z=4k\). At every \(k\ge4096\), if \(1024 b^{\max(d,m)}\le z^3\), the left side of (1) is at most \(78\log_b z\). This explicit result has a smaller asymptotic range. Both results exclude the shifted \(B=0\) escape of [BA-292](../../docs/atlas/barriers.toml#L4695) on consecutive doublings after reduction. Neither requires knowing a density of Padé labels.

**Open.** The proof does not give a positive lower matching share. Deficits between a small multiple of \(H(n)\) and a positive fraction of \(n\) can still occur on both sides of a greedy edge as far as these estimates show. No prescribed ternary symbol or superlogarithmic binary transition count is established.

## 1. Frozen chain and overlapping carries

**Paper proof.** Use the conventions of [GF-550 §6](../phase64/w1-e2-euler-allbases-astra.md#6-actual-greedy-edges), [Phase 63 signed windows](../phase63/w1-e-euler-carry-astra.md#2-exact-signed-intervals) and the [common-horizon restart test](../phase63/w2-ex-euler-eg-sol.md#3-es-restart-at-a-g-witness). Freeze an integer horizon \(N\), \(X=\log N\),
\[
 u_0=\lceil X^2\rceil,\qquad K=\lfloor\log_b(\eta N/X^3)\rfloor-1,\qquad W=b^K.
\]
Take \(N\) large enough for \(K\ge1\). Set \(t_i=t(u_i)\), \(u_{i+1}=t_i+K\), stopping at the first \(u_J\ge N-1\). There are \(J\) departures including the terminal jump and \(J-1\) edges between departures. At consecutive nonhits the nearest integers scale by \(b\) since the integer error is less than \((b+1)\eta=1\). Nonzero errors ensure a finite hit. For \(u=u_i,t=t_i,v=t+K\), let \(D=b^{v-u}\), \(\epsilon=\operatorname{sgn} R_u\), \(\gamma_j=b\eta b^{-7j/8}\). Then
\[
 \eta b^{u-t}\le f_u<b\eta b^{u-t},\qquad
 Y=D f_u=c+\epsilon R_v,\qquad c=\epsilon(P_v-DP_u).
\]
The propagated magnitude at a delayed hit is in \([\eta,b\eta)\), where the distance to the integers is at least \(\eta\). An immediate hit has \(f_u\le1/2\). Thus intersect the signed enclosures of \(\epsilon(q_v e-DP_u)\) from **both** endpoints with
\[
 [W\eta,Wb\eta),\qquad Y\le W/2\ \text{if }t=u,\qquad
 Y<D\gamma_u,\qquad c-\gamma_v<Y<c+\gamma_v. \tag{2}
\]
The last two clips are necessary for two exceptions, where exceptional means \(f_j<\gamma_j\). For actual remainders they are sufficient. In ternary use \(q_j=2\cdot3^j\) throughout.

**Kernel-verified.** The prior [smooth-23 floor](../../NormalityChecker/ComplementaryRadixBounds.lean#L2089) (`euler_smooth23_floor_five_halves`, instantiated at \((s,u,v)=(1,n,0)\) for \(b=2\) and \((2,0,n)\) for \(b=3\)) gives \(q_n f_n>5/2-\varepsilon\) eventually for each fixed \(\varepsilon>0\) in these two families.

**Paper proof.** As \(q_n f_n<sb\eta b^{2n-t(n)}\), eventually \(d\ge0\). This eventual sign is convenient but the finite test below also allows negative \(d\). The growth bound \(t_i\le2u_i+O(1)\) gives \(J\gg X\) by multiplying ratios. [GF-550](../phase64/w1-e2-euler-allbases-astra.md#6-actual-greedy-edges) counts only \(o(J)\) departures with \(2u_i-t_i\le \log_b V\), \(V=X/(\log X)^2\), also after reducing \(u_i\) inside the deficit. That count is a prior paper input for comparison. The proof of (1) does not need it.

**Paper proof.** Write \(C(i,j)=P_{u_j}-b^{u_j-u_i}P_{u_i}\). For every \(i<j<l\),
\[
 C(i,l)=b^{u_l-u_j}C(i,j)+C(j,l),\qquad
 C(i,j)=\sum_{a=i}^{j-1} b^{u_j-u_{a+1}}\epsilon_a c_a.
\]
These are signed integers. For a delayed hit all starts \(u\le p<t\) share \(P_p=b^{p-u}P_u\), the same orientation and the very same \(Y,c\) at \(v\). Counting these starts as independent constraints would duplicate a test. For \(A_h=hA_{h-1}+1,\ A_0=1,\ B_h=h!\), the literal integers \(L_{a,h}=q_{u_a}A_h-P_{u_a}B_h\) satisfy
\[
 L_{j,h}=b^{u_j-u_i}L_{i,h}-B_h C(i,j),\qquad
 B_h R_{u_a}=L_{a,h}+q_{u_a}(B_he-A_h).
\]
Here \(0<B_he-A_h<1\) for \(h\ge1\) by summing the positive tail geometrically. These simultaneous equations retain every prime-power residue, with one shared tail.

If \(g_i\le u_i\) is maximal with \(b^{g_i}\mid P_{u_i}\), put \(n_i=u_i-g_i\). Then \(P_{n_i}=b^{-g_i}P_{u_i}\), \(R_{n_i}=b^{-g_i}R_{u_i}\) and \(t(n_i)=t_i\), since every intermediate error strictly before \(u_i\) is at most \(1/(2b)<\eta\). Along late starts \(n_i\to\infty\) by irrationality. At the successor \(g_{i+1}<K\), since otherwise \(t_i\) itself would be a nonhit. Thus
\[
 n_{i+1}=t_i+m,\quad m=K-g_{i+1}\in[1,K],\qquad
 P_{n_{i+1}}-b^{n_{i+1}-n_i}P_{n_i}=b^{-g_{i+1}}\epsilon_i c_i. \tag{3}
\]
The next wait from \(u_{i+1}\) is no longer than that from \(n_{i+1}\). We will bound it using the exact correction, including its height after reduction.

## 2. The normalized Euler products

**Paper proof.** Use [Phase 63's integral derivation](../phase63/w1-e-euler-carry-astra.md#2-exact-signed-intervals). The sequences satisfy \(Q_0=Q_1=1\), \(E_0=1\), \(E_1=3\), and \(V_{k+1}=(4k+2)V_k+V_{k-1}\). The signed errors are \(Q_ke-E_k=(-1)^k I_k\), where \(I_k=\int_0^1[x(1-x)]^k e^x\,dx/k!>0\). In particular
\[
 I_{k-1}=(4k+2)I_k+I_{k+1},\quad Q_{k-1}I_k+Q_k I_{k-1}=2,
 \quad I_k<2/Q_{k+1}.
\]
Put \(z=4k,\ A=z+2,\ x=Q_{k-1}/Q_k,\ y=I_{k+1}/I_k,\ w=-A-y=-I_{k-1}/I_k\). Define the column
\[
 F(z)=\left(1,\ \frac1{x-w},\ \frac{x+w}{x-w},\ \frac{xw}{x-w}\right)^{\!T}.
\]
Both \(x,w\) advance by \(r\mapsto1/(A+r)\). Consequently \(F(z+4)=T(z)F(z)\), where
\[
 T(z)(p,a,h,c)^T=(p,-A^2a-Ah-c,-2Aa-h,-a)^T. \tag{4}
\]
Its determinant is 1 and its inverse has polynomial entries of degree at most two with integer coefficients.

Take \(q=q_n,p=P_n,Z=qR_n\) and \(\sigma=(-1)^{k-1}\). Define
\[
 a=\sigma(Q_{k-1}p-E_{k-1}q),\qquad h=\sigma(E_kq-Q_kp).
\]
The determinant \(E_k Q_{k-1}-Q_k E_{k-1}=2\sigma\) gives \(2(q,p)=a(Q_k,E_k)+h(Q_{k-1},E_{k-1})\). Multiplying the denominator and error equations gives the exact identity
\[
 2Z=(-1)^k(0,a^2,ah,h^2)\cdot F(z). \tag{5}
\]
Indeed \(Q_k I_k=2/(x-w)\). The dependence on both tails survives even when one coordinate vanishes.

For \(r=t(n)+m,\ C=P_r-b^{r-n}P_n,\ D_+=(d-m)_+,\ D_-=(m-d)_+\), we have \(|C|\le b\eta b^m+1/2<2b^m\). Define a nonzero integer row
\[
 L=(-2s b^{D_+} C,\ (-1)^k b^{D_-}a^2,\ (-1)^k b^{D_-}ah,\ (-1)^k b^{D_-}h^2).
\]
Then
\[
 L\cdot F(z)=2s b^{D_+}R_r,\qquad
 \|L\|_\infty\le64(z+2)^2 b^{\max(d,m)}. \tag{6}
\]
For the height take \(k\) maximal with \(Q_k\le b^{t(n)/2}\). We have \(Q_{k+1}\le(z+3)Q_k\), \(Q_k f_n<b^{d/2}\), \(q I_{k-1}<2s(z+3)b^{d/2}\), \(q I_k<2s b^{d/2}\). Thus \(\max(|a|,|h|)\le8(z+2)b^{d/2}\). This also explains why using a fixed finite list of coordinates throughout the broad interval would be insufficient. Equation (6) applies in particular to (3) and to any subsequent endpoint via the signed sum in §1.

## 3. A uniform separation lemma

**Paper proof.** For all sufficiently large multiples \(z=4k\), uniformly for sufficiently large multiples of four \(l\le z^{1/80}\),
\[
 0\ne L\in\mathbb Z^4,\qquad \|L\|_\infty\le z^{l/32}
 \quad\Longrightarrow\quad |L\cdot F(z)|>z^{-5l}. \tag{7}
\]
The proof uses polynomials in an indeterminate \(Z_0\), written \(z\) below. Statements about the moving real column are only needed at the positive lattice \(4k\).

### Rank under the shift

**Paper proof.** Over \(\mathbb C(z)\) act by \(U(z)\mapsto T(z)^{-1}U(z+4)\). Its last three coordinates have no proper nonzero invariant rational subspace. To see this, identify \((a,h,c)\) with the symmetric matrix having diagonal \(a,c\) and off-diagonal \(h/2\). Transport forward is \(B\mapsto-SBS^T\) with \(S=\left(\begin{smallmatrix}A&1\\1&0\end{smallmatrix}\right)\). It preserves the nondegenerate quadratic form \(\det B\). An invariant plane therefore supplies an invariant line by orthogonality.

If a line exists, take a primitive polynomial generator \(B\). Then \(B(z+4)=-\lambda S B(z) S^T\) for a **constant** \(\lambda\ne0\), since the shift and unimodular polynomial matrix both preserve primitivity. The determinant is zero or constant, by comparing degrees and leading coefficients in \(\det B(z+4)=\lambda^2\det B(z)\). Thus the corresponding binary quadratic factors over \(\mathbb C(z)\), including the repeated-factor case. Its two projective coefficient vectors are taken to the shifted pair by \(S\) up to permutation. Applying the shift twice gives a primitive polynomial vector \((P,Q)\ne(0,0)\) and a constant \(\mu\ne0\) with
\[
 Q(z+8)=\mu(AP+Q),\qquad
 P(z+8)-\mu P=(A+4)Q(z+8).
\]
Neither component can vanish identically. The second equality forces \(\deg P\ge\deg Q+1\), contradicting the first. This proves the assertion.

For any polynomial vector with nonzero first coordinate and nonzero last triple, its orbit span projects onto the full triple by the preceding argument. If the span had dimension three it would be the graph of a nonzero rational map from the triple to the first coordinate, with invariant kernel of dimension two. Hence it has dimension four. Its first four iterates are independent, since an earlier dependence makes the span up to that point invariant under the invertible semilinear shift.

### Constructing the approximants

**Paper proof.** Form the Laurent expansions at infinity using
\[
 x=\frac1{z-2+\frac1{z-6+\cdots}},\qquad
 y=\frac1{z+6+\frac1{z+10+\cdots}}.
\]
The notation for \(x\) means the formal backward expansion, with the true finite lower boundary retained in error estimates. Put \(a_0=1/(z+2+x+y)\). The last triple of \(F\) is \(a_0,-1+2xa_0,-x+x^2a_0\), so all coefficients are integers by formal inversion. Write \(D=7l/2,\ M=D+l\). Truncating each fraction after \(M\) levels with terminal value zero gives the same coefficients through degree \(M\) in \(1/z\), since each additional inversion delays a difference by two degrees.

Here are uniform bounds to track the cost of varying \(l\). On \(|1/z|\le1/(64l)\) all finite denominators after division by \(z\) have modulus at least \(1/2\) by backward induction, as the offsets are at most \(4M+6\). Each inverse is at most \(2/|z|\) and the triple is bounded by 2. Thus the absolute coefficients through degree \(M\) are bounded by \(2(64l)^j\) at degree \(j\), by the circle coefficient bound. At large positive \(z\ge l^{80}\) the two actual terminal ratios belong to \([0,1]\), and each inversion contracts their differences by at most \(4/z^2\). Replacing both tails therefore changes the triple by \(O((4/z^2)^M)\), by the displayed expressions for the triple. Summing the geometric remainder on the circle bound, the error after degree \(M\) is at most \((128l/z)^{M+1}\) for large \(l\). The same argument works at \(z+4r\ge z/2\) with that argument in place of \(z\), since only \(z\gg l\) and sufficiently many backward levels are needed.

Choose a nonzero integer polynomial \(P\) of degree at most \(D\) and coefficient height at most \(B=(128l)^{28l}\) making the coefficients of \(z^{-1},\ldots,z^{-l}\) in each of the three products vanish. Indeed these are \(3l\) integer equations of entry size at most \((128l)^M\). Map the box \([0,B]^{D+1}\) of integer vectors to their left sides and take a difference. There are more vectors than images since
\[
 (B+1)^{D+1}>(2(D+1)(128l)^M B+1)^{3l}
\]
eventually, by \(28\cdot 7/2>3(28+9/2)\). Let \(U\) be the polynomial part of \(PF\) componentwise, with first coordinate \(P\). Its triple is nonzero since the middle entry of the triple of \(F\) starts at \(-1\). At positive lattice arguments \(a\ge z/2\) within \(O(l)\) of \(z\) we have
\[
 \|U(a)-P(a)F(a)\|_\infty\le (128l)^{(33+o(1))l} a^{-l-1}.
\]
For example multiply the truncation through \(M\) by \(P\). All leftover negative terms start at order \(l+1\), their coefficients are bounded by \(2(D+1)B(64l)^M\), and the true remainder costs at most \((D+1)B(128l)^{M+1}a^{-l-1}\).

### Evaluation without an exceptional set of integer roots

**Paper proof.** Let \(U_r(z)\) be \(U(z+4r)\) transported back to \(z\) by (4), for positive or negative \(r\). The determinant of \(U_0,\ldots,U_3\) is a nonzero polynomial by the rank argument. Its degree is at most
\[
 D-3(l+1)+2(1+2+3)=l/2+9.
\]
Indeed the first coordinate has degree at most \(D\). Subtract the corresponding entries of \(F\) times the first row from the other three rows. The remaining entries in column \(r\) are \(O_l(z^{-l-1+2r})\) along the positive lattice, enough to bound the polynomial degree. Thus among the \(l/2+11\) integers \(-l/4-5\le r\le l/4+5\) some translated determinant at \(z+4r\) is nonzero. Transporting it back gives four independent integer columns with shift magnitudes at most \(l/4+8\). This extra translation is important because the approximants vary with \(l\).

Each transport step costs at most \(O(z^2)\) in maximum row-sum norm. Hence for each of these columns, uniformly as \(l\) grows,
\[
 \|U_j(z)-P(z+4j)F(z)\|_\infty
 \le z^{(-1+1/2+33/80+o(1))l}\le z^{-l/16},
 \qquad |P(z+4j)|\le z^{4l}.
\]
Here \(\log(128l)/\log z\le1/80+o(1)\), and the extra constants per shift cost \(z^{o(l)}\). The exponent before slack is \(-7/80\). If (7) failed then every scalar product with the four columns would have magnitude at most \(z^{-l}+4z^{-l/32}<1\). They would be zero integers, a contradiction. This proves (7).

## 4. Consequences for the signed sequence

**Paper proof.** Since \(\log Q_k=k\log k+O(k)\) by the recurrence and \(n\le t(n)\le 2n\) eventually, \(z\asymp_b n/\log n\). Choose \(l\) the least multiple of four at least the fixed lower cutoff of (7) and at least
\[
 32\log_z\big(64(z+2)^2 b^{\max(d,m)}\big).
\]
For \(\max(d,m)\le c_b H(n)\) with \(c_b>0\) sufficiently small this has \(l\le z^{1/80}\), since \(z^{1/80}\log z\asymp_b H(n)\). Equations (6) and (7) give
\[
 -\log_b f_{t(n)+m}<5l\log_b z+(d-m)_++\log_b(2s)
 \ll_b \log n+d+m .
\]
The first-hit upper bound in §1 now gives (1). This is uniform in the actual integer correction. The point is separation from **every** rational of the bounded height in (6) using the literal Euler products, rather than testing an arbitrary real residual in the lag band.

**Finite certificate.** The [exact verifier](../../scripts/phase65_w1_e3b_euler_greedy_astra.py) constructs a specific \(l=24,D=84\) approximant by forward elimination. Take the first dependent column of the coefficient equations in ascending degree, set its coordinate to one, all later coordinates to zero, solve backwards and clear denominators. For \(U_j,\ j=-2,-1,0,1\), the following checks use only integer polynomials. With 56 continued-fraction levels for \(x,y\), independently put each terminal ratio at 0 or 1. At each of the four corners write \(x=a/c,\ y=d/e_0\) using the unreduced continuants and set
\[
 B=(z+2)c e_0+a e_0+cd,\quad
 V=(c e_0,\ a e_0-c((z+2)e_0+d),\ -a((z+2)e_0+d)).
\]
With \(p_j\) the first coordinate and \(v_j\) the last triple of \(U_j\), the checked polynomials are

* the determinant with its sign fixed at 16384, and \(z^{74}\pm p_j\),
* for each corner, \(B\) and the three coordinates of \(B\mathbf 1\pm z^5(Bv_j-p_j V)\) for each shift.

There are \(1+8+4(1+24)=109\) polynomials. Their constant forward differences at 16384 of orders 0 through 348 are nonnegative, with order zero strictly positive. This includes the nonzero determinant test. The verifier constructs all 349 values per polynomial and takes successive integer differences.

**Paper proof using the Finite certificate.** The degree of each column is at most \(84+2|j|\), so the determinant has degree at most 344. The other degrees are at most \(5+113+88=206\), using 56 levels. The Newton formula (successive application of Pascal's identity) writes each value at \(16384+a\) as the sum of its differences times \(\binom ai\). Thus strict positivity holds for every integer \(a\ge0\). The two actual ratios lie in their intervals by monotonicity at each inversion. The true triple is between the corner values coordinatewise, since each coordinate is a ratio of bilinear forms in \(x,y\) with positive denominator, hence monotone or constant in each argument separately when the other is fixed.

Therefore for every \(k\ge4096\) the four columns are independent, \(|p_j|<z^{74}\) and \(\|U_j-p_jF\|_\infty<z^{-5}\). A nonzero integer row of height at most \(z^5/8\) has \(|L\cdot F|>z^{-75}\) since \(z^{-1}+3/8<1\). The explicit hypothesis on \(b^{\max(d,m)}\) ensures this height by (6), because \(64(z+2)^2z^3/1024<z^5/8\). Consequently \(f_{t(n)+m}>z^{-78}\) since \(2s b^{D_+}\le4z^3/1024\). This proves the stated \(78\log_b z\) bound, and the tested successor is ordinary because \(7t(n)/8>78\log_b z\). For the latter use \(Q_k\ge2^{k-1}\) and \(7(k-1)/4>78\log_2(4k)\) for \(k\ge4096\), first at 4096 and then by monotonicity.

### Inside the previous broad interval

**Paper proof.** On the frozen chain, if \(u_i\ge X^{80}\), then \(K=o(H(u_i))\) uniformly. Thus for all large \(N\) each completed edge with
\[
 15u_i/8<t_i,\qquad \log_b V<2u_i-t_i\le c_b H(u_i)
 \tag{8}
\]
has an ordinary successor. The same conclusion holds without the lower bound on the deficit. It holds also with \(n_i\) in the deficit and in \(H\) after decreasing \(c_b\) if necessary, since \(n_i\ge t_i/2\) eventually and (3) permits \(m=K-g_{i+1}\). Every earlier departure with \(t_i>15u_i/8\) multiplies the start by at least \(15/8\), so at most \(O_b(\log X)\) such departures precede \(X^{80}\). This is \(o(J)\), even with arbitrary intervening ordinary starts. In particular all but \(O_b(\log X)\) completed **double** exceptions must have reduced deficit \(>c_b H(n_i)\). For this last assertion include the possible fringe \(15u_i/8-1<t_i\le15u_i/8\), using the necessary lag \(8(t_i-u_i+1)>7u_i\) from (2) in place of the strict lower endpoint of (8). Distinct edges satisfying the upper deficit test force distinct ordinary successors. No matching loss is needed for that particular charge.

**Paper proof.** The same argument reaches nonadjacent endpoints with a quantitative charge for every restart. Fix \(n=u_i\) or \(n_i\) in the range of (1) and \(t=t_i\). Write \(m_j=u_{i+j}-t\) for \(j\ge1\) up to the stop. Then
\[
 m_1=K,\qquad m_{j+1}\le (1+C_b)m_j+C_b(d+\log n)+K
\]
whenever \(m_j\le c_b H(n)\). With \(C_b\ge1,\ A_0=K+d+\log n\) this yields \(m_j+A_0\le (1+C_b)^{j-1}(K+A_0)\) by induction for as long as the preceding tests hold. In particular every existing departure with
\[
 (1+C_b)^{j-1}(2K+d+\log n)\le c_b H(n)
\]
is ordinary, because its wait is \(O_b(H(n))=o(n)\). If the horizon stops sooner only the existing departures count. This gives a growing ordinary block when \(2K+d+\log n=o(H(n))\) and there is room before the stop. The common endpoint matters. At a bounded-center witness of [Phase 63 E/G §3](../phase63/w2-ex-euler-eg-sol.md#3-es-restart-at-a-g-witness) with \(u=T+\tfrac12\log_2 T+O(1)\) and \(t=2u+O(1)\), the horizon \(2T\) still gives no completed edge there.

## 5. What transfers to transitions and discrepancy

**Paper proof.** Let \(d_j\) now denote the \(j\)-th fractional digit, and \(T_b(N)=\#\{1\le p<N:d_p\ne d_{p+1}\}\). A hit at \(t\) forces a change at \(t+1\), since two equal digits give \(f_t\le s/b^2<\eta\) by comparison with the constant tail. Conversely a change at \(p\) implies \(f_{p-1}\ge1/b^2\). Indeed for any \(a\in\{0,\ldots,b-1\}\) the constant tail \(a/(b-1)\) has distance at least \(1/(sb^2)\) to the closest point of a different two-digit cell **inside** \([0,1]\) when the first two digits are not equal. For the extreme tails use the one-sided distance \(1/b^2\), and for an interior tail use its relative position \(a/s\) in its own cell. If \(u<p<t(u)\), the first-hit bound instead gives \(f_{p-1}<b\eta b^{-2}<1/b^2\). Thus every completed packet \((u_i,u_{i+1}]\) has all its changes in \([t_i,t_i+K]\), including \(t_i+1\). In particular
\[
 J-1\le T_b(N)\le u_0+(K+1)J.
\]
The upper bound includes the truncated terminal packet, which can be empty. The lower bound excludes it. The same location argument with unit restarts in (1) forces at least \(\gg_b \log(H(n)/(d+\log n))-O_b(1)\) distinct changes within \([t(n)+1,t(n)+\lfloor c_b H(n)\rfloor+1]\) if \(d\le c_b H(n)\). Apply the preceding induction with \(K=1\) starting at \(t(n)+1\), counting \(t(n)\) and subsequent hits up to the last start certified inside the interval (the last start is one past the preceding hit).

**Conditional.** If \(T_b(N)\le C X\) along a subsequence, then \(J\le CX+1\) there. For some fixed \(\lambda>0,\alpha>0\) at least \(\alpha J\) completed packets have \(t_i\ge(1+\lambda)u_i\). Indeed the log growth of the chain is at least \(X-2\log X-O(1)\), and if \(a\) packets including the terminal one meet that bound it is at most \(J\log(1+\lambda)+a\log2+O_b(J/X)\). Choose \(C\log(1+\lambda)<1/2\), then discard at most one. For each marked packet take the **first** change \(p_i\) in it. Its predecessor \(r_i\le u_i\) starts a gap \(p_i-r_i\ge\lambda u_i\ge\lambda r_i\). Ignore a missing initial predecessor. In increasing order these are distinct gap starts. For \(k_0\ge2\) fixed, group them into disjoint consecutive groups of \(k_0\) marks, dropping fewer than \(k_0\) marks. Each group's span in transition indices is exactly the difference of the indices of its first and last \(p_i\). The sum of these spans is at most \(T_b(N)\), since the index intervals are disjoint. If there are \(G\) full groups, at least \(G/2\) have span at most \(2CX/G=O_{C,k_0,b}(1)\). This charges all changes inside the intervening restarts without assuming a physical gap bound there. A hypothesis just on the exceptional share does not give the \(CX\) budget.

**Paper proof.** Call an edge **rejected** when its two endpoints are not both exceptional. For any set of rejected edges, let \(M_N\) be its maximum matching and \(O_N\) the number of ordinary departures. Then \(O_N\ge M_N\), and \(R\) rejected edges give \(M_N\ge R/2\) by taking alternate edges on each run. For ordinary starts \(t_i<15u_i/8\). With the terminal step included,
\[
 X-2\log X-O(1)\le O_N\log(15/8)+(J-O_N)\log 2+O_b(J/X).
\]
For the extreme interval discrepancy of the first \(N\) values \(\{b^je\}\), \(0\le j<N\), write \(W_N=N(1-D_N(e;b))\). Complementation gives the infimum of \(N\ell+\#\text{misses}\) over circular arcs of length \(\ell\). For \(\ell<X^3/N\) either at least \((N-1)/2\) indices miss, or two adjacent hits of the arc imply \(f_j\le b\ell\) at all arc hits by the circle triangle inequality. But \(f_j\ge\eta b^{j-t_i}>b\ell\) on \([t_i-K+1,t_i]\), by \(b^K\ell<\eta\) and \(f_{a+1}\le b f_a\). The \(J-1\) completed blocks are disjoint and inside the horizon. Hence \(W_N\ge\min(X^3,(N-1)/2,K(J-1))\), as in [Phase 63 §1](../phase63/w1-e-euler-carry-astra.md#1-which-coefficient-the-edges-would-buy).

**Conditional.** If \(M_N\ge\rho J-o(J)\) for every sufficiently large horizon, put \(A_\rho=\rho\log(15/8)+(1-\rho)\log2\). Then
\[
 \liminf \frac{T_b(N)}{\log N}\ge\frac1{A_\rho},\qquad
 \liminf \frac{W_N}{(\log N)^2}\ge\frac1{\log b\,A_\rho}.
\]
The same substitutions work for any direct ordinary share, including the distinct successors in §4. A share \(\rho\) of **vertices** covered by a matching instead gives \(A_{\rho/2}\). A fixed share gives only fixed coefficients. Equations (1) and (8) give no lower bound on the number of departures in their own range.

## 6. Testing the scope of the obstruction

**Paper proof.** Start with the [BA-285 label construction](../phase61/w1-d1-euler-quad-astra.md#1-what-the-euler-chain-samples) and the [BA-292 shifted version](../phase63/w1-e-euler-carry-astra.md#4-what-the-sparse-replay-separates). Write \(r_0=33/32,\ h_j=\lfloor\log_{r_0}j\rfloor,\ m_j=j-h_j\), and
\[
 a_j=\lfloor c r_0^{h_j}2^{m_j}\rfloor,\qquad c=6/5\ (b=2),\quad c=3/4\ (b=3).
\]
On a doubling \(m_{j+1}=m_j+1\) we have \(a_{j+1}=2a_j+e_j\) with \(e_j\in\{0,1\}\). For the binary \(B=0\) construction put \(n=a_j+\lfloor m_j/2\rfloor,\ n'=a_{j+1}+\lfloor(m_j+1)/2\rfloor\). The actual reduced indices on consecutive doubling departures are \(n,n'\), \(t=n'-1\), so \(m=1\), \(d=m_j/2+O(1)\). Thus \(z\asymp 2^{m_j}\) from the balance and \(a_j\asymp j2^{m_j}\). The explicit cubic threshold holds eventually. Were these the data of literal \(e\), \(f_{n'}>z^{-78}\), excluding the next exceptional departure even after scaling by \(2^{K-1}\). The [BA-290](../../docs/atlas/barriers.toml#L4663) power-carry examples without the shift have bounded \(d\) and are covered as well. The comparison is at the **reduced** restart. Using \(m=K\) instead could miss early steps.

**Paper proof, limited control.** To locate the next obstacle take \(p_j=a_j+\lfloor\sqrt{a_j}\rfloor\), \(j\ge320\), and prescribe either \(L_j=1\) throughout or \(L_j=2\lfloor\sqrt j\rfloor+1\) throughout. Consider the single real for each choice
\[
 x_*=\sum_{j\ge320}\sum_{i=0}^{(L_j-1)/2} b^{-(p_j+2i)} .
\]
It uses only 0 and 1. Each packet just before its first 1 has \((b-1)\{b^{p_j-1}x_*\}\) between \((b-1)/b\) and \(b/(b+1)\) strictly, by comparison with the alternating infinite word. This gives a hit at \(p_j-1\). In the zero gap after the preceding packet, earlier rows are nonhits by scaling down. All bursts have length \(O(\sqrt{\log p_j})\) and the interpacket gap is \(\gg p_j\), since the other steps are resets with ratio tending to \(33/32\). At every sufficiently large horizon, after at most the seed step the restarts visit each successive packet once. Indeed \(K\gg\sqrt{\log N}\) and \(K=o(u_0)\), so a seed inside a burst cannot cause another visit there. The seed and stop cost \(O(1)\) departures.

At \(u=p_j+K-1,\ t=p_{j+1}-1,\ v=t+K\) the signed remainders are positive, the reduced successor is \(p_{j+1}+L_{j+1}-1\) and the exact oriented carry is
\[
 c=(b-1)b^{K-L_{j+1}}\frac{b^{L_{j+1}+1}-1}{b^2-1}.
\]
This follows by removing all earlier digits and summing the next finite packet. The remaining tail in successor units is \(o(1)\). On doublings \(2p_j-p_{j+1}=(2-\sqrt2)\sqrt{a_j}+O(1)\). On resets it is \(\gg a_j\). Consequently the reduced deficits at these starts exceed the scale in (1), even for single spikes. In fact throughout \(p_j\le n<p_{j+1}\) one has
\[
 b^n\|(b-1)b^n x_*\|\gg_b b^{2p_j-p_{j+1}}.
\]
The next packet contributes at least \((b-1)b^{n-p_{j+1}}\) to the fractional value before taking distance, and the alternating-word bound keeps that value at most \(b/(b+1)\). Thus the all-start floor grows at least as \(b^{c'\sqrt n}\) eventually for some \(c'>0\). This entails \(2n-t(n)\gg_b\sqrt n\) for this orbit by the first-hit upper bound. It escapes both the growing strip and the old whole-band test, whose binary cutoff requires \(k\ge512\cdot 2^{2d}\) even before the carry denominator is considered.

There are \(O(\log\log N)\) resets and \(J\sim X/\log2\), since \(h_j=O(\log j)\) and \(\log p_j\sim j\log2\). All doubling departures are exceptional uniformly because \(K=o(p_j)\), and the other departures have zero limiting share. The actual Euler triple labels at the scale \(b^{15u/16}\) also avoid the earlier masks. By the recurrence their indices \(\lambda\) obey
\[
 \frac{\lambda}{2^{m_j}}=\frac{15c\log b}{16\log 2}\frac{r_0^{h_j}}j(1+o(1)).
\]
This stays compactly inside \((1,8/7)\) for both bases, using \(32/33<r_0^{h_j}/j\le1\) and \(19/12<\log_2 3<8/5\). The latter follows by powering integers. Single spikes have \(O(\log N)\) changes. The growing bursts have unbounded numbers of changes **between successive long waits**, since each contains \(L_j-1\) internal changes. In this second control the bounded-span transfer from an exceptional share alone fails. There is no contradiction with §5's transfer under \(T_b(N)\le CX\).

**Paper proof, rigidity of the stronger request.** These controls pass the new strip implication vacuously. They do not supply a substitute satisfying all literal Euler enclosures. If one fixed real \(x\) supplies nearest numerators \(P_n(x)\) and a literal Euler bracket forces \(|q_ne-P_n(x)|\le1/2+o(1)\) along unbounded \(n\), then \(q_n|x-e|\le1+o(1)\), hence \(x=e\). Even retaining just the exact **signed differences** on one infinite connected chain forces \((b-1)(x-e)\in\mathbb Z[1/b]\). Indeed the difference of the two numerators divided by \(b^u\) is constant along the chain and converges to \((b-1)(x-e)\). In that case the distance sequences agree eventually. An isolated finite list of disconnected edges would not justify the latter argument. For the displayed controls \(x_*<1\) already rules out the identical nearest numerators of \(e\). The surviving problem is to control how often the literal Padé and factorial values enter the remaining range. No counterexample satisfying all that information is claimed.

## 7. Exact checks and scope

**Finite certificate.** The [verifier](../../scripts/phase65_w1_e3b_euler_greedy_astra.py) uses standard-library integers and rational fractions. Its AST guard rejects inexact literals and constructors, true division, assertions and unchecked power syntax, with 12 negative fixtures and a live negative-exponent failure. All input ranges are fixed, with no random sampling or external data. The Euler factorial bracket through \(1400!\) supplies common endpoints. The recurrence is checked on 419 full CF triples and the forward and inverse tensor identities on both factorial endpoints for \(1\le k\le418\). To check the degree claim independently of the asymptotic cancellation argument, the checker evaluates each determinant through its naive degree bound \(4D+12\) and differences the values. All six degrees are one for \(l=4,8,12,16,20,24\). This does not assert degree one in general.

At \(k=64,192,384\) the checker tests blocks starting at \(-l/4-5,0,l/4+5\) and the centered block starting at \(-2\). For the latter it reports the best over the three \(k\)'s of a conservative bit bound for the maximum error in the three product coordinates. With common denominator \(2B\) and maximum error numerator \(E\) it reports \({\rm bits}(B)-{\rm bits}(E)-1\). The six results are \(-17,-7,1,5,11,11\). The first two supply no small-error conclusion. The 109 Newton tests of §4 use the entire half-line argument separately.

**Finite certificate, actual near misses.** For all \(1\le u\le160,\ 1\le K\le8\) in each base the checker uses outward units \(b^{-56}\) to decide both true statuses by eighth powers, retaining signs and applying (2). It checks two- and three-edge composition, all common starts up to the hit, both balanced lattice equations, (5) at the two ends of each regular CF bracket and the signed factorial carries at three consecutive orders around the first \(h!\ge b^{t/2}\) (clipping the lower order to 1). For a regular bracket use \(i+4,i+5\) with \(i\) maximal at denominator \(\le b^{15j/16}\) for \(j=u,v\). The coarse factorial order is least \(h\ge1\) with \(h!\ge s b^{\lceil15j/8\rceil}\). The coarse column below counts pairs surviving **separate** absolute-error clips of these factorial boxes, before enforcing a common point, sign or first-hit band. It is an intentionally weaker test.

| Base | Trials | Exceptional left | Exceptional right | Both true | Coarse factorial pairs | Negative left |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1280 | 16 | 5 | 1 | 3 | 656 |
| 3 | 1280 | 8 | 1 | 0 | 1 | 640 |

The only true pair is binary \(u=2,t=4,K=1,v=5,c=1\). The extra factorial pairs are binary \((u,K)=(1,1),(1,4)\) and ternary \((1,1)\). Raising both factorial orders by two removes all extras. The CF endpoints already give the correct pair counts, and the Padé product computed there equals the signed scaled error exactly. None of these small-grid trials is asserted to be a complete frozen horizon.

**Finite certificate, frozen prefix.** For \(N=2^{24}\) the seed is 277. The checker bounds \(\log 2\) by 32 odd terms of twice the inverse hyperbolic tangent at \(1/3\), adding the next term times \(1/(1-1/9)\) for the upper endpoint. Both endpoints give the same seed and \(K\). Include all edges from the seed whose successor is at most 1024. As every departure is ordinary here, select the earliest minimizer of the larger of the two lower distances in millionth units. These are the closest joint misses by that finite unscaled score. The CF, Padé and factorial tests above are run on the same packets. The checker verifies the exact millionth floors on the selected pairs.

| Base | K | Edges | Changes in packets | \(u,t,v\) | \(c\) | \(\lfloor10^6 f_u\rfloor,\lfloor10^6 f_v\rfloor\) | Balanced indices |
|---:|---:|---:|---:|---|---:|---|---|
| 2 | 9 | 71 | 379 | 452, 456, 465 | 263 | 32108, 36396 | 39, 39 |
| 3 | 5 | 129 | 490 | 705, 707, 712 | 160 | 73189, 65435 | 81, 81 |

These are genuine Euler errors. Even the selected pairs miss the exponential clips by large factors. The finite search found no late pair near the moving boundary in relative units. Finite agreement does not prove a limiting share.

**Finite certificate, compressed controls.** At \(N=2^{8192}\) the widths are 8152 and 5142 respectively. Check the 1280 interior packet steps \(320\le j<1600\) in each construction by integer exponents and the finite carry formula. There are 52 resets and 1228 doublings per base (the \(b=3\) run with \(c=3/4\) is a synthetic ternary analogue of the binary BA-292 shifted single-spike construction). For the old shifted single-spike data on every doubling, \(\ell=2^{\lfloor m_j/2\rfloor}\ge4096\) satisfies \((4\ell+3)^{2\ell}\le b^{t}\) by the bit-length test in the script. Hence \(Q_\ell\le b^{t/2}\) and the verified cubic inequality with \(4\ell\) suffices for the actual balanced index. This is an incompatibility check on candidate data, with no Euler digits computed at that horizon.

**Finite certificate, first effective index.** For \(k=4096\) take every \(u\) in the integer cell \(Q_k^2\le b^u<Q_{k+1}^2\) with \(t(u)\) still in that cell. This is a separate grid using the widths from \(2^{24}\), without requiring membership in that frozen chain. Extend the factorial bracket until \(h!>2^{128} Q_{k+3}^2\) and check containment between columns \(k+2,k+3\). On all tested starts invert both lattice coordinates and bound the actual row height in (6). Among delayed hits minimize that height, breaking ties by earliest start. For each minimizer check (6) at both factorial endpoints. The fourth tuple coordinate is the **signed difference** \(C=P_v-b^{v-u}P_u\), before orientation.

| Base | Start cell | Eligible | Delayed | Minimum among delayed \((u,t,v,C)\) | Height bits | Cap bits |
|---:|---|---:|---:|---|---:|---:|
| 2 | [102869, 102897) | 28 | 17 | 102870, 102873, 102882, −334 | 102874 | 68 |
| 3 | [64904, 64921) | 16 | 9 | 64908, 64913, 64918, 161 | 102889 | 68 |

Here the cap is \(z^5/8\). Thus even the closest delayed heights are very far outside the effective hypothesis. This checks the arithmetic and its failure to apply on those literal rows, without treating a synthetic passing example as a near miss on \(e\).

### Reproduction

**Finite certificate.** The only two deliverables are this note and the verifier, uncommitted on `research/phase-65-classical-repetitions`. The initial checkout was clean. Both modes exited 0 on Windows AMD64 CPython 3.13.13 and Hail x86_64 CPython 3.14.4. Hail received the same source through an anonymous memory descriptor. The four runs executed in parallel. Windows took 23.502 and 23.633 seconds and the Hail interpreter runs took 11.575 and 11.787 seconds respectively, with a 180-second Hail subprocess limit. The source digest was checked before and after and on Hail. The four byte streams were compared directly.

~~~sh
python -I -B scripts/phase65_w1_e3b_euler_greedy_astra.py
python -I -B -O scripts/phase65_w1_e3b_euler_greedy_astra.py
~~~

| Item | Bytes | SHA-256 |
|---|---:|---|
| Verifier | 20715 | `25f39cdfd987820bd3d5a5c3238011849fd49d049e47dd5801e7d074730799c3` |
| LF stdout | 774 | `92cd4b003bed3086bac7b635460f761501c535e8c31176865fe464c60da92b58` |
| Empty stderr | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

## 8. Separate decisions

**Open, binary OB-15.** The first unproved line toward a coefficient gain is \(M_N\ge\rho J-o(J)\) for some fixed \(\rho>0\) on the literal chain. The new unconditional separation does not force visits to its strip. Even this matching statement would leave \(T_2(N)/\log N\to\infty\) unproved. Under bounded \(T_2(N)/\log N\) along a subsequence, §5 gives bounded-span clusters for some \(\lambda>0\), which may be much smaller than \(7/8\). Excluding them is a stronger unsolved step.

**Open, ternary OB-16.** The same wait theorem holds with the multiplier 2. The positive matching share remains unproved here too. Even many changes can alternate between just two symbols. No argument forces any prescribed trit infinitely often. (As noted in the introduction, (1) is asymptotic with uncomputed constants and applies under §3's constants only above roughly \(z\approx 10^{389}\) and across the full strip only above roughly \(10^{2781}\); the effective statement is the \(k\ge4096\) cubic-range bound.)

No benchmark change, new Lean declaration or priority claim follows. Cross-model review is internal review and is not independent human peer review. (Minor finding m1 and Nits n2–n5, n7 from the cross-provider audit `r1-e3b-euler-greedy-review-opus.md` have been incorporated into this note without altering the verified script.)
