# Two-trit square residues, the integral carry, and aligned pair counts

Phase 57 Wave II, W2-Ex-QuadAB. Base receipt 4b81542ecccd4a93427e3f1e45fbecca6b431c0b. All positions below are fractional and one-based. A cut at \(m\) precedes digit \(m+1\).

- **Target quantifiers.** For each of \(\sqrt5,\varphi,\sqrt2,\sqrt8\), does every suffix contain a ternary 1? For every larger real root of an irreducible monic integer quadratic and every fixed \(k\ge2\), bound the number of nonzero base-\(2^k\) digits along unbounded prefix lengths.
- **Previous best.** W1-A1 bounded 13-trit continuations by 2106, 1893, 2130 and 2658 in that root order. W1-A2 found the raw \([4/81,1/2]\) gap for \(\sqrt5\), a pair charge \(65/162\), and a mod-three escape coefficient \(1/96\) on sparse scales. W1-B proved a binary \(N^{1/10}\) excess, its aligned transfer, and a base-4 leading coefficient greater than \((\sqrt{8/\pi}+1/12)/\sqrt2\). W1-W identified sufficient words in fixed multipliers. W1-Hail retained depth-16 continuations at each tested anchor. [A1](w1-a1-ternary-language-sol.md) · [A2](w1-a2-ternary-square-astra.md) · [B](w1-b-quad-family-sol.md) · [W](w1-w-wildcard-neon.md) · [Hail](w1-hail-engine-sol.md)
- **First missing implication.** Once the carry fixes the unique continuation from a genuine prefix, one must still prove that this continuation enters a middle-third interval arbitrarily late. Positive pair mass and a lower bound on the number of occupied columns give no such entry.
- **New input.** Intersect the two observed trits with the same square and companion carry before reducing the phase. Consecutive compatible intervals select one polynomial level. Retaining the integral carry modulo eight and the unreduced mass determines the next trit from one cut. In the other direction, a missing aligned block sum forces several consecutive empty digit-pair columns, during which the integral carry grows geometrically.
- **Surviving control.** Two finite 13-trit branches really occur for the synchronized two-trit test in each row, and one survives the modulo-eight test. At all 16 archived grafts the canonical W1-A1 path fails even projected bands. After a bridge, the complete list for the endpoint tests consists of explicitly computable roots of shifted quadratics. An aperiodic infinite outer-only example would yield a quadratic irrational in the middle-third Cantor set. Existence for an arbitrary bridge remains open.
- **Smallest worthwhile theorem.** For \(c=\sqrt{8/\pi}\), the base-4 and base-8 nonzero-digit limsup coefficients are at least \(2\sqrt{8/(7\pi)}\) and \(2\sqrt{12/(13\pi)}\), respectively. An explicit formula improves \(c/\sqrt{k}\) for every fixed \(k\ge2\). Under eventual ternary 1-omission, §4 gives a base-9 interval pair-count coefficient of at least \(27/34\) for each outer color, with an explicit zero-carry loss in the signed case. Removing that loss on all sparse scales in the two exceptional reflected rows uses the external spacing input specified there.

## 1. Which residue sees the next two digits?

**Paper proof.** Use \(t=\varphi-1\) for the fractional digits of \(\varphi\). Write \(F(X)=X^2+BX+C\), \(D=2t+B\), \(h=3^m\), \(P=\lfloor ht\rfloor\), \(v=ht-P\), and \(Q=P^2+BhP+Ch^2\). The four \((B,C)\) are \((0,-5),(1,-1),(0,-2),(0,-8)\). Define

\[
 r^{(p)}=\frac{Q\bmod ph}{ph},\qquad
 G(v)= (2P/h+B)v+v^2/h = Dv-v^2/h.
\]

The second expression for \(G\) uses the genuine tail. Exactly \(Q/h+G(v)=0\). Take \(p_0=2,1,1,2\), respectively, and \(r=r^{(1)}=(P^2\bmod h)/h\). At every \(m\ge4\), the following closed bands in \(r^{(p_0)}\) force a 1 among the next **two** digits, without a condition on the first.

- \(\sqrt5,\varphi\) have band \([26,250]/1000\).
- \(\sqrt2,\sqrt8\) have band \([500,680]/1000\).

Here \([a,b]/s=[a/s,b/s]\). The lifted phase is known from the prefix. If \(y=2x+K\) with \(K=1\) for \((\varphi-1,\sqrt5)\) and \(K=0\) for \((\sqrt2,\sqrt8)\), then

\[
 P_y=2P_x+Kh+c,\quad c=\lfloor2v_x\rfloor,\quad
 v_y=2v_x-c,\quad Q_y=4Q_x+c(4P_x+2B_xh+1).
\]

In particular the large row's norm parity is the incoming carry. For the raw \(\sqrt8\) residue there is a genuine obstruction to a two-trit gap obtained solely from the four outer cylinders. Already the cylinders \(00,02,20\) have images covering the unit circle under \(v\mapsto Dv-v^2/h\bmod1\) for \(h\ge81\). Indeed before subtracting \(v^2/h\) their lifted intervals are \([0,D/9]\), \([2D/9,3D/9]\), and \([6D/9,7D/9]\), with \(5.65<D<5.66\). Their overlaps after projection exceed \(1/81\), including across the integer 4. Irrational tails omit cylinder endpoints, and these overlaps cover the seams. The native carry lift is what permits a two-trit theorem in this row. In the raw phase, \([1,19]/1000\) forces a 1 in three trits at every \(m\ge4\).

**Paper proof with finite certificate.** More raw bands at \(m\ge12\) give quantitative costs at a pair cut. The entries are the number of following trits and a closed raw band in thousandths.

| Root | For a diagonal at offset four | For a distinct pair at offset four |
|---|---|---|
| \(\sqrt5\) | \(2,\ [25,503]\) | \(2,\ [25,503]\) |
| \(\varphi\) | \(2,\ [13,254]\) | \(2,\ [13,254]\) |
| \(\sqrt2\) | \(4,\ [45,57]\) | \(5,\ [93,102]\) |
| \(\sqrt8\) | \(5,\ [43,65]\) | \(4,\ [90,114]\) |

For the proof let \(s=3^\ell\), and let \(z\) run through the integers represented by \(\ell\) outer trits, including leading zeros. With \(d=\lfloor 10^{12}\sqrt{B^2-4C}\rfloor\), the lifted image of that cylinder for \(h\ge h_0\), before reducing modulo one, lies in

\[
 \left[
 -\frac{(d+1)(z+1)}{10^{12}sp},
 -\frac{dz}{10^{12}sp}+\frac{(z+1)^2}{s^2ph_0}
 \right].
 \tag{1}
\]

This follows directly from \(r^{(p)}=\{-G(v)/p\}\). For every row the verifier tests disjointness with every integer translate of its claimed closed band, including possible wraps, for all \(2^\ell\) choices. It also replays the W1-A2 raw \([4/81,1/2]\) band at \(h_0=81\).

Write \(a_i\) for the fractional trits and \(W_k(m)=\sum_{i+j=k,\ 1\le i,j\le m}a_i a_j\). The unreduced \(S_m=\sum_{k>m}W_k(m)3^{m-k}\) has fractional part \(r\), by squaring the prefix. For \(a_i=a_j=2,\ i,j\ge4,\ m=i+j-4\), both endpoints are in the prefix. Their contribution \(b\) is \(4/81\) for the diagonal or \(8/81\) for the two orders of a distinct pair. In the indicated column of the table, \(b\) lies in the band. If its next \(\ell\) trits are outer, \(S_m\ge b\) and \(S_m>\mathrm{upper}/1000\). Indeed every \(S_m\) between \(b\) and the indicated upper endpoint would reduce inside the band. Removing the pair leaves more than \(\mathrm{upper}/1000-b\). For a distinct \(\sqrt5\) pair this improves \(65/162\) by \(3/1000\). The same argument handles an arbitrary early prefix; no column with an early endpoint has been removed. Pairs with the same sum charge the **same** cut.

## 2. Synchronizing the carry and the observed branch

**Paper proof.** For an arbitrary trial value \(\xi\) in the prefix cylinder let \(v'=h\xi-P\). Unlike the root identity, the following holds for every trial point:

\[
 hF(\xi)=Q/h+(2P/h+B)v'+(v')^2/h. \tag{2}
\]

For a length-\(\ell\) word of value \(z\) at this cut, restrict \(v'\) to \([z/3^\ell,(z+1)/3^\ell)\). Use the greedy left-closed, right-open convention even in the auxiliary tests. The branch passes a period-\(p\) endpoint test when (2) attains an element of \(p\mathbb Z\) on that interval. This is a test on an integer prefix and an observed word. In each small row use \(p=1\). In each large row the same-cut joint test uses \(p=4\): if \(\xi\) is the large value, the small value is \(\eta=(\xi-K)/2\), with prefix \((P-Kh-c)/2\) and tail \((v'+c)/2\), where \(c=(P-Kh)\bmod2\). The small-row period-one condition is \(hF_x(\eta)\in\mathbb Z\), equivalently \(hF_y(\xi)\in4\mathbb Z\). It implies the large-row period-two condition. In the other direction a period-one value for the small row already gives the required even level in the large row. Both tests use the same candidate point under doubling. Taking two separate existential tests and discarding their witnesses gives a weaker projection.

**Two-trit theorem · Paper proof.** Fix a genuine depth-\(n\ge20\) anchor. All descendants stay in its cylinder. Start the tests at any cut \(a\) therein and impose the two-trit test at every cut for which both trits are available. For every length \(s\ge2\) the passing outer words are exactly the outer length-\(s\) prefixes of the real numbers

\[
 F(\xi)=p j/3^a,\quad j\in\mathbb Z,\qquad
 P_a/3^a\le \xi<(P_a+1)/3^a.
 \tag{3}
\]

There are **at most two**, independently of \(s\), including \(s=13k\). To prove this, \(F\) is increasing throughout the anchor cylinder and its derivative is at most \(D+2/3^{20}<3p\) and strictly positive. At adjacent cuts \(m,m+1\), their two witness points share the first \(m+2\) digits. Their \(F\)-values, multiplied by \(3^{m+1}\), differ by less than \(p\); both are multiples of \(p\). They are equal, hence the two points coincide. Induction gives (3), and conversely one such point witnesses all the tests. Within either first outer digit the variation of \(3^aF\) is less than \(p\). This gives at most one candidate per initial digit. Equivalently, all labels at the first cut can be enumerated by two integer ceiling divisions at the endpoints of the observed cylinder. This also handles a candidate exactly at its left endpoint.

**A one-trit theorem using the integral carry · Paper proof.** The known integer part of \(S_m\) supplies a further lift. For any digit prefix, even a symbolic one, the integral polynomial head

\[
 T_m=S_m-Q/h
\]

is an integer. Expanding the square gives \(T_0=-F(a_0)\) and
\(T_n=3T_{n-1}-c_n\), where \(c_n=(2a_0+B)a_n+\sum_{i+j=n,\ i,j\ge1}a_i a_j\). Suppose a prefix has outer digits beyond \(L\), and \(m\ge2L\). Write \(Z(u)=\#\{L<i\le u:a_i=2\}\). Its true prefix residue \(\lambda_m=T_m\bmod8\) is given by

\[
\begin{split}
 \lambda_m\equiv{}&-3^{m-2L}Q_L
 -4Z(\lfloor m/2\rfloor)
 -4\sum_{j=0}^{L} a_j Z(m-j)\\
 &-2B\sum_{\substack{L<i\le m\\a_i=2}}3^{m-i}\pmod8 .
\end{split} \tag{4}
\]

The early square, linear and constant terms give \(Q_L\). A distinct late pair contributes zero modulo eight. Each late diagonal and each ordered-twice early–late product have coefficient divisible by four, so their odd ternary powers may be replaced by 1. The last sum retains its powers, which extends the radical formula to odd \(B\) for \(\varphi\) and its reflection. Before \(2L\), or before any assumed threshold, the polynomial-head recurrence always computes the same residue directly.

At a genuine cut \(T_m=S_m+G(v)\), so the carry test asks whether \(S_m+G(v')\) attains \(\lambda_m+8\mathbb Z\) on the observed trit. By (2) this is precisely the period-eight test. The derivative on the anchor is less than 8. The proof of (3) now uses just **one** shared trit after cut \(m\) when comparing witnesses at \(m,m+1\): multiplication by \(3^{m+1}\) bounds their difference by \(\sup F'<8\). Across the entire starting prefix the level varies by less than 8. Hence there is at most one candidate for any length, including after a bridge. From a **genuine starting prefix** the unique candidate in the full cylinder is \(t\), since level zero is already present. For every \(s\) the exact number of outer strings passing all the single-trit carry tests is the indicator that the next \(s\) genuine trits are outer.

Another way to calculate the next digit is to use \((\lambda_m-\lfloor S_m\rfloor)\bmod8\). For the positive root, \(0<G(v)<6\), so this residue uniquely determines \(\lceil G(v)\rceil\in\{1,\ldots,6\}\). Subtract \(r\) to recover \(G(v)\), including when \(r=0\). Comparing the monotone quadratic with its values at \(1/3\) and \(2/3\) gives the next trit. All inputs are exact prefix data. The unwrapped carry retains more information than the scalar lower bound \(S_m-b>65/162\) and the sparse-scale \(1/96\) corollary. Uniqueness requires that extra information.

**Finite certificate.** In root order, the depth-13 bounds of two and one are attained at genuine starting depths **45364, 1476, 21278 and 9132**. In (3) the two integer labels are \((-1,0),(0,2),(0,2),(-1,0)\). The verifier computes each candidate by integer square root and, independently, builds the entire local tree by polynomial endpoint comparisons. In each of the eight words it also checks the W1-A1 zero-start and companion bans, the new arcs and both signed W1-A2 eight-trit bans wherever their stated digit horizons fit, and the small-residue ban. At the two \(\sqrt5\) witnesses every available two-trit window passes the original \([4/81,1/2]\) test. The one-trit period-eight tree contains just the label-zero word at each witness. This is sharpness for finite windows; attainment for arbitrarily large \(k\) is a different question.

**Conditional.** For just the projected bands, uniform 13-trit upper counts are **665, 882, 915, 1464**, compared with **2106, 1893, 2130, 2658**. These may be iterated as powers for a hypothetical infinite avoider. Here is a separate finite certificate for this weaker input. Divide the normalized phase \(u=r^{(p_0)}\) into 4000 equal half-open cells. For an appended \(d\) the phase is

\[
 3u+\big((2P/h+B)d+d^2/(3h)\big)/p_0 \pmod1 .
\]

Zero has no shift. For digit 2 use \(2D/p_0\) bracketed by integer square root with total error \(10^{-8}\), since both the prefix and root are in the depth-20 anchor. Enclose the successor interval by all intersected cells. Delete both moves when the whole source cell is inside a lifted band of §1 or one of its raw pair bands, using \(r=p_0u\bmod1\). This is legitimate at the last letters of a block for an infinite avoider. Forbid zero if the whole cell is in a W1-A1 own ban in \(2u\). In a small row attach two Boolean flags for whether a zero or a double zero is forbidden by a prior start. A zero at a source wholly inside the companion \(00\) ban sets the first flag. A zero at a source wholly inside the companion \(000\) ban sets the second. A pre-existing second flag becomes a first flag on a zero, and digit 2 clears both. The companion phase is \(4u\bmod2\). Start every continuation count at 1 for length zero. For each allowed digit take the maximum shorter count over its image cells with the new flags, and sum these digit counts. Induction bounds every exact state in each cell. Thirteen iterations and a maximum at empty flags give the four quoted integers. This cell relaxation can overcount. The sharp two- and one-candidate theorems above use the observed branch and progressively stronger data.

**Finite certificate · comparison with controls.** At W1-A1's original depths \(20,21,28,56\), measure offsets from the end of the specified four-trit bridge. The first failures of the combined §1 projected lifted or raw pair bands on the archived canonical policy have offsets

- \(\sqrt5\): \(0,0,0,1\).
- \(\varphi\): \(16,0,8,15\).
- \(\sqrt2\): \(5,1,14,10\).
- \(\sqrt8\): \(1,8,6,6\).

The first joint two-trit failures at the same grafts are respectively \((0,0,0,0),(1,0,0,2),(1,0,0,2),(0,0,4,0)\). The 55-trit fixtures come from seven subsequent diagonalization rounds in W1-A1's verifier, with its original first branching choice. At Hail's different genuine anchors \(14,18,32,128\), **all 16** length-16 outer trees are empty under the branch-resolved test. The earlier depth-16 run-cap and residue-only survivors obeyed fewer tests. The elementary derivative inequalities apply already at depth 14 in these rows, and the finite replay also checks each literal tree.

Over the same 8180 genuine cuts \(4\le m\le2048\), the verifier recovers W1-Hail's zero-start hit counts \(173,169,200,31\). The new lifted two-trit hits, grouped by next digit \(0,1,2\), are \((0,184,217),(0,207,199),(130,120,125),(108,128,146)\). The 2-start column gives genuine finite witnesses in all four roots. W1-Hail's 24 and 133 extra companion lifts and zero isolated-diagonal hits on 2743 zero-start cuts were different tests on this same population. The counts are not additive.

**Open.** If the test starts immediately on a genuine prefix, every differing W1-A1 path fails the full carry test somewhere. If the tests begin only **after** an unrestricted bridge, (3) allows a shifted quadratic, and there can be at most one period-eight candidate per bridge. A non-eventually-periodic outer tail after the bridge would put the quadratic irrational \(3^a\xi-P_a\) in the middle-third Cantor set. A rational candidate would be triadic, since \(F(\xi)\in\mathbb Z[1/3]\) and \(F\) is monic, and so cannot have linearly many digits of both colors. This identifies the obstruction to a new infinite bounded-gap control for the synchronized tests. It gives neither universal rejection of the specified canonical policy after every possible graft nor an infinite survivor of the projected bands. The general algebraic membership question was posed by Mahler. [Levesley, Salp and Velani, introduction](https://eprints.whiterose.ac.uk/id/eprint/7001/) · [Status of the proposed quadratic separation argument, version 3](https://arxiv.org/abs/2601.11799v3)

## 3. Aligned binary blocks: a strict leading improvement for every width

**Paper proof · Zero external inputs.** Let \(\alpha>\alpha'\) be the real roots of \(X^2-sX+p\), irreducible over \(\mathbb Q\), with \(s,p\in\mathbb Z\). Let \(A_k(N)\) count the nonzero greedy fractional base-\(2^k\) digits of \(\alpha\) through \(N\). For all fixed integers \(k\ge2\) and \(L\ge1\),

\[
\limsup_{N\to\infty}\frac{A_k(N)}{\sqrt N}\ \ge\
2\sqrt{\frac{K_{k,L}}{\pi}},\qquad
K_{k,L}=\frac{k\,2^{L+1}}{k^2+\sum_{j=1}^L2^{j-1}(2k+j-2)}
       =\frac{2k}{2k+L-3+(k^2-2k+3)2^{-L}}.
\tag{5}
\]

The same bound holds for the number of digits of \(\alpha'\) other than \(2^k-1\). All statements are about each fixed root and width; no uniform onset in the root, \(k\), or \(L\) is asserted.

Put \(a=\lfloor\alpha\rfloor\), \(y=\alpha-a\), \(B=2a-s\), and \(C=-a^2+sa-p\). Then \(y^2+By=C\). The positive nonsquare discriminant is \(0\) or \(1\bmod4\), hence at least 5, so \(B=\sqrt{s^2-4p}-2y>0\). Thus \(C>0\). With bits \(a_n\in\{0,1\}\) for \(n\ge1\), write \(S(m)=\sum_{n\le m}a_n\), and \(r_n=\sum_{i+j=n,\ i,j\ge1}a_i a_j\) with both orders included. The absolutely convergent Cauchy product gives

\[
T_m=\sum_{h\ge1}2^{-h}(r_{m+h}+Ba_{m+h}),\quad
T_0=C,\quad T_m=2T_{m-1}-r_m-Ba_m .
\tag{6}
\]

This is a positive integer: the recurrence gives integrality and the irrational expansion has ones arbitrarily far out. Counting possible first endpoints gives \(r_{m+h}\le S(m)+h\), so \(T_m\le S(m)+B+2\). If \(m\ge1\) and \(T_m=1\), then either \(a_m=1\) or \(m=2i\) with \(a_i=1\), since off-diagonal ordered products cancel modulo two. Hence there are at most \(1+2S(M)\) such cuts in \([0,M]\), including the possible cut at zero.

Take \(M=kN\) and group bits into blocks \(b\) at positions \(k(b-1)+1,\ldots,kb\). Let \(P_N\) and \(U_N\) count, respectively, ordered and unordered pairs of occupied blocks \(b,d\) with \(b+d\le N+1\); both counts include the diagonal. Thus \(2U_N\le P_N+A_k(N)\). Every occupied bit-pair column through \(M\) comes from such a block pair: its least possible column is \(k(b+d-2)+2\). One block pair can cover at most \(2k+j-2\) cuts \(n\le M\) at which some column in \([n-j+1,n]\) is occupied, since all its bit sums lie in \([k(b+d-2)+2,k(b+d)]\). Off-diagonal block multiplicity cannot increase this cover. The same geometry gives \(\sum_{n=1}^{M}r_n\le k^2 P_N\). These inequalities include truncated windows at either endpoint and diagonal block pairs.

Except at \(O_L(S(M)+1)\) cuts \(n\), one has \(n\ge L\), no one-bit in \([n-L+1,n]\), and \(T_{n-i}\ge2\) for every \(0\le i\le L\). Indeed, each exceptional bit or carry spoils at most \(L+1\) cuts. At a retained cut with its last \(j\) columns empty, both \(r_m\) and \(Ba_m\) are **zero** over those \(j\) steps, so \(T_n=2^j T_{n-j}\ge2^{j+1}\). The empty-window indicators are nested: starting from \(2\), add \(2^j\) for each empty window of length \(j\le L\). This yields the lower bound \(2^{q+1}\) when \(q\) is the largest such \(j\), with \(q=0\) allowed. Summing and charging the nonempty windows gives

\[
\sum_{n=1}^M T_n \ge 2^{L+1}M
   -\sum_{j=1}^L2^j(2k+j-2)U_N-O_L(S(M)+1).
\]

Summing (6) exactly gives \(\sum_{n=1}^M r_n=\sum_{n=1}^M T_n+2(T_0-T_M)-BS(M)\). The last two terms are bounded in magnitude by \(O_B(S(M)+1)\). With \(S(M)\le kA_k(N)\) and the upper pair bound, this gives

\[
P_N\ge K_{k,L}N-O_{B,k,L}(A_k(N)+1).
\tag{7}
\]

If the limsup in (5) is finite, take any \(H>0\) strictly above it. For all real \(x\ge0\), \(A_k(\lfloor x\rfloor)\le H\sqrt x+D_0\) for a fixed \(D_0\ge0\) absorbing only finitely many indices. With \(x=N+1\), the pair count is at most \(\sum_{b\ {\rm occupied},\,b\le N}(H\sqrt{x-b}+D_0)\). The sum of the square roots is at most \(\int_0^{\sqrt x}A_k(\lfloor x-t^2\rfloor)\,dt\), where including block \(N+1\) changes no square-root weight. This integral is at most \(H\pi x/4+D_0\sqrt x\). Therefore \(P_N\le H^2\pi N/4+O_{H,D_0}(\sqrt N+1)\). Comparing with (7) and decreasing \(H\) proves (5); an infinite limsup already satisfies it. A negative root causes no change: \(\alpha+\alpha'=s\) and neither fractional part terminates, so \(\{\alpha'\}=1-y\) and \(\lfloor b^n(1-y)\rfloor=b^n-1-\lfloor b^n y\rfloor\) for all integers \(b\ge2,\ n\ge0\). Successive floor differences complement each digit.

For \(L=2\) the denominator in the last expression for \(K_{k,L}\) is \(2k-1+(k^2-2k+3)/4<k^2\), since \(3(k^2-2k+3)>8\) for \(k\ge2\). Equivalently \(K_{k,2}=8k/(k^2+6k-1)>2/k\), strictly improving \(c/\sqrt{k}\) for every width. For \(k=2,L=1\) the constant is \(8/7\); for \(k=3,L=2\) it is \(12/13>2/3\). These give \(2\sqrt{8/(7\pi)}\) and \(2\sqrt{12/(13\pi)}\). For the stronger base-4 comparison, \(c<8/5\) follows from \(\pi>25/8\): the tangent addition identity \(\pi/4=\arctan(1/2)+\arctan(1/3)\) and the alternating series give the lower bound \(1/2-1/24+1/160-1/896+1/3-1/81>25/32\) for \(\pi/4\). Also

\[
2(8/7-1)>2(1/12)(8/5)+1/144 .
\]

Since the unit quarter-circle lies strictly inside the unit square, \(\pi<4\) and \(c^2>2\). The left side of the rational inequality therefore increases when \(2\) is replaced by \(c^2\), and the right side decreases when \(8/5\) is replaced by \(c\). Thus \(c^2(8/7-1)>2c/12+1/144\), or \(c\sqrt{8/7}>c+1/12\). Dividing by \(\sqrt2\) gives the strict comparison with the [W1-B base-4 threshold](w1-b-quad-family-sol.md#4-higher-radices-and-a-strict-base-4-alignment-bound).

## 4. Aligned base-9 counts and the mod-three cost of concentration

**Conditional · Paper proof.** In each of the four rows let \(x\) be the forward root (using \(\varphi-1\) for \(\varphi\)). Assume the trits of that particular root omit 1 after some fixed fractional position \(H\ge0\). To count color 2 take \(t=x\); to count color 0 take \(t=\lceil x\rceil-x\). The floor identity of §3 in base 3 ensures exact trit complementation, so in either orientation the chosen late color is \(E=\{i>H:b_i=2\}\), where \(b_i\) are the trits of \(t\), and \(b_0=\lfloor t\rfloor\). Write \(Z(X)=|E\cap[1,X]|\). There is no assumption on the digits through \(H\), no joint sparsity assumption on both colors, and no assertion that an avoiding tail exists.

Use the monic polynomial \(F(X)=X^2+BX+C\) of \(t\), \(A=2b_0+B\), and its signed derivative \(D_t=2t+B\), with \(|D_t|<6\). Let \(v_m=\{3^mt\}\), and use \(S_m,Q_m,T_m\) of §§1–2 with this orientation. The exact identities, including the early digits in every product, are

\[
T_m=S_m+D_t v_m-v_m^2/3^m,\qquad
T_n=3T_{n-1}-R_n-Ab_n,\qquad
R_n=\sum_{\substack{i+j=n\\i,j\ge1}}b_i b_j .
\tag{8}
\]

Here \(T_m\) is an integer; it is positive in the forward orientation, since \(S_m\ge0\) and \(D_t>2\). In either sign \(T_m\ge-7v_m\). If \(T_m<0\), then \(v_m\ge1/7\), so at least one of the next two trits is nonzero (\(00\) gives \(v_m<1/9\)). Counting these trits and the final two cuts, the number of negative carries through \(X\) is \(O_H(Z(X)+1)\). Moreover \(|T_m|=O_H(Z(X)+1)\) for \(m\le X\): any column of \(S_m\) has at most \(H+Z(X)\) possible nonzero first endpoints, each product is at most 4, and the geometric weights sum to at most \(1/2\). We will also use

\[
2\sum_{m=0}^{X-1}v_m=\sum_{i=1}^{X} b_i+v_X-v_0=O_H(Z(X)+1),
\tag{9}
\]

which follows by summing \(3v_m=b_{m+1}+v_{m+1}\). None of these estimates bounds the number of **zero** carries in the reflected orientation.

For \(m\ge2H\), (4) holds in both orientations by its polynomial-head proof. For a radical \(\sqrt d\), put \(P=\lfloor3^Hx\rfloor\) and \(U=P\) forward, \(U=P+1\) reflected. Then \(Q_H=U^2-d3^{2H}\) in that orientation, since the reflected prefix is \(\lceil x\rceil3^H-P-1\). Its linear coefficient \(B\) is even. Thus \(T_m\bmod4\) is \(3^{m-2H}(d-U^2)\bmod4\). For \(\varphi-1\) the forward and reflected polynomials are \(X^2+X-1\) and \(X^2-3X+1\); both have odd \(Q_m\). Since \(3^m S_m\) is divisible by four at \(m\ge2H\) (every term after the cut has a late endpoint), \(T_m\) is odd. The resulting late residue types are:

| Row | Type when \(U\) is even | Type when \(U\) is odd |
|---|---|---|
| \(\sqrt5\) | odd | \(0\bmod4\) |
| \(\varphi-1\) (both orientations) | odd | odd |
| \(\sqrt2\) | \(2\bmod4\) | odd |
| \(\sqrt8\) | \(0\bmod4\) | odd |

### Aligned pair intervals

For integers \(0\le u<v\le N\) use the base-9 blocks \(a=\lceil i/2\rceil\), and let \(P(u,v)\) count **ordered** pairs of blocks meeting \(E\) with \(u<a+b-1\le v\). The diagonal is included. Put \(M=Z(2N)\) and let \(J_0(u,v)\) count cuts \(2u<n\le2v\) with \(T_n=0\). The following bound, with zero external inputs and with errors uniform over these intervals, is valid for each fixed \(L\ge1\):

\[
P(u,v)\ge K'_{p,L}\bigl(v-u-J_0(u,v)/2\bigr)-O_{t,H,L}(M+1),
\qquad
K'_{p,L}=\frac{4p\,3^L}{16+2p\sum_{j=1}^L3^{j-1}(2+j)} .
\tag{10}
\]

Here \(p=1\) always works, and \(p=4\) works for the \(0\bmod4\) type. At each late positive carry these are lower bounds on \(T_n\).

To prove (10), a block pair with \(s=a+b-1\) has raw pair columns in \([2s,2s+2]\). It covers at most \(j+2\) cuts \(n\) for which a column in \([n-j+1,n]\) contains its pair. The unordered pair count for \(u<s\le v\) is at most \((P(u,v)+M)/2\). A fixed boundary sum has at most \(M\) ordered block pairs, because one block determines the other; the finitely many sums \(s\le u\) that can affect a length-\(j\) window cost \(O_j(M)\). No sum \(s>v\) can enter. Every ordinary block pair contributes at most \(16\) to \(\sum_{2u<n\le2v}R_n\) (four ordered endpoint choices, each product 4). Pairs with an early endpoint contribute \(O_H(M+1)\) in total, so this sum is at most \(16P(u,v)+O_H(M+1)\).

Outside \(O_{H,L}(M+1)\) exceptional cuts, the last \(L\) columns contain neither a nonzero digit nor any product involving an early endpoint, and \(n-L\ge2H\). Thus an empty last \(j\) late-pair window gives \(T_n=3^jT_{n-j}\); if \(T_n>0\), the start is positive as well. At a positive retained cut, charge \(p\) and then \(2p3^{j-1}\) for every empty window of length \(j\le L\). The charge is at most \(T_n\) by nesting, just as in (7). Replacing a zero carry by this charge would cost at most \(p3^L\) per zero; negative and exceptional cuts cost only \(O_{t,H,L}(M+1)\) in total, using \(T_n\ge-7\). Hence

\[
\sum_{2u<n\le2v} T_n\ge
2p3^L(v-u)-p3^LJ_0(u,v)
-pP(u,v)\sum_{j=1}^L3^{j-1}(2+j)-O_{t,H,L}(M+1).
\]

The exact summed recurrence is \(\sum_{2u<n\le2v}R_n=2\sum_{2u<n\le2v}T_n+3(T_{2u}-T_{2v})-A\sum_{2u<n\le2v}b_n\); the last two terms are \(O_{t,H}(M+1)\). Combining the upper and lower bounds proves (10). The weighted sum in its denominator is \(((2L+3)3^L-3)/4\); in particular \(K'_{1,3}=108/(16+120)=27/34\) and \(K'_{4,1}=48/(16+24)=6/5\). Along any sequence \(N\to\infty\) with \(M=O(\sqrt N)\), the error in (10) is \(o(N)\). No sparseness condition is needed for the finite inequality.

**Adaptive parity.** Modulo eight the recurrence advances by \(\times3\) except on \(O_H(M+1)\) cuts through \(2N\): the nonzero digits, diagonal columns, and early products. Every remaining off-diagonal late pair contributes 8. Represent a residue \(z\bmod8\) by \(\lambda(z)\in\{1,\ldots,8\}\). The orbit has period dividing two, and

\[
\max\{\lambda(z),\lambda(3z)\}\ge
\begin{cases}
3,&z\text{ odd},\\
6,&z\equiv2\bmod4,\\
4,&z\equiv0\bmod4.
\end{cases}
\tag{11}
\]

The pairs are \(\{1,3\},\{5,7\},\{2,6\},\{4\},\{8\}\). Within each run without an exception in \([2u,2v)\), choose the parity attaining the bound \(\ell\) in (11), and trim at most one selected cut per run boundary to maintain spacing at least two across boundaries. Deleting the initial cuts before \(2H\) costs \(O_H(1)\). At least \(v-u-O_H(M+1)\) cuts are selected. After omitting nonpositive ones, \(S_m\ge\ell-6v_m\) on the remainder by (8); the total tail loss is \(O_H(M+1)\) by (9). In particular \(\sum S_m\) over the selected cuts is at least \(\ell(v-u)-\ell J_0(u,v)-O_{t,H}(M+1)\), since using \([2u,2v)\) instead of \((2u,2v]\) changes the zero count by at most one.

For any cut set with spacing at least two, a column \(k\) contributes weight \(8\sum_{m<k}3^{m-k}\le3\) when \(k-1\) is selected and at most 1 otherwise. Two neighboring columns cannot both get the former weight. For two full blocks the three column multiplicities are \(1,2,1\), so their weighted sum is at most 8, whether the middle column gets weight 3 or at most 1. Deleting endpoints preserves the upper bound. This proves the parity budget even where the selected parity changes; for a single parity it is exactly the \(3,1\) test in the verifier. Summing \(S_m\), a late ordered block pair thus contributes at most \(4\cdot8/8=4\). Early pairs cost \(O_H(M+1)\) by geometric summation. The column tail \(k>2v\) costs \(O_H(M+1)\) too: the per-column product mass through \(2N\) is \(O_H(M+1)\), and \(\sum_{k>2v}\sum_{m<2v}3^{m-k}\le1/4\). Columns at most \(2u\) contribute nothing, and the borderline block sum \(s=u\) costs \(O(M+1)\). Therefore

\[
P(u,v)\ge \frac{\ell}{4}(v-u-J_0(u,v))-O_{t,H}(M+1).
\tag{12}
\]

For the \(2\bmod4\) type no late carry is zero, so (12) proves the coefficient \(3/2\), in either orientation, with zero external inputs. In the forward orientation and in every reflected type other than \(0\bmod4\), \(J_0(u,v)=O_H(1)\), uniformly; (10) then gives \(27/34\) or \(6/5\) as applicable with zero external inputs. The **only** remaining cases for the loss-free statements on arbitrary sparse scales are reflected \(\sqrt5\) with \(U\) odd and reflected \(\sqrt8\) with \(U\) even. In those cases the exact elementary assertion is (10), or its loss-free form on sequences with \(o(N)\) zero carries through \(2N\). The representative \(8\) in (11) is a lower bound for a *positive* carry in class zero, not for a signed carry that may vanish.

### Mod-three anti-concentration

Continue the same eventual-omission hypothesis, and now measure the scales in trits. Take \(X\to\infty\) on any sequence with \(M_X=Z(X)\le(2+o(1))\sqrt X\). Set \(\nu=1\) in the odd residue type and \(\nu=2\) in an even residue type. For integers \(0\le u<v\le X\), fix \(r\bmod3\) and let \(d_r(k)\in\{1,2,3\}\) represent \(k-r\bmod3\). Let \(J_0^r(u,v)\) count zero carry cuts \(u\le m<v\) with \(m\equiv r\bmod3\). The elementary inequality is

\[
\sum_{\substack{i,j\in E\\u<i+j\le v}}3^{3-d_r(i+j)}
\ \ge\ \frac{13\nu}{3}(v-u)-52J_0^r(u,v)-O_{t,H}(M_X+1).
\tag{13}
\]

Indeed along a clean run the step-three progression multiplies the residue by \(3^3\equiv3\bmod8\). The means of the positive representatives in the orbits of (11) are \(2,6,4,4,8\), giving mean at least \(2\nu\) on each progression, with \(O(1)\) endpoint loss per run. The same exceptional-column count through \(X\) gives \(O_H(M_X+1)\) runs. Restrict to \(m\ge2H\) and discard nonpositive carries; a zero discards at most 8 and there are only \(O_H(M_X+1)\) negative cuts. Equation (9) pays the total real-tail correction. Thus the sum of \(S_m\) over the kept progression is at least \(2\nu(v-u)/3-8J_0^r(u,v)-O_{t,H}(M_X+1)\). A pair at column \(k>m\) contributes geometric weight at most \(3^{3-d_r(k)}/26\) over the whole one-sided progression; restricting \(m\) and requiring both endpoints in its prefix only decreases the sum. Early products and the upper column tail \(k>v\) cost \(O_H(M_X+1)\) by the same per-pair and per-column bounds as for (12). The remaining products are 4, giving (13) after multiplication by \(26/4\). In particular a pair within the proposed class \(a\bmod3\) has weight 1 at \(r=2a\).

Suppose the zero-loss hypothesis holds on the chosen scales, i.e. the number of zero carries through \(X\) is \(o(X)\), automatic in the forward and nonzero-mod-four cases above. Then for **every** \(a\bmod3\),

\[
\#\{i\in E:i\le X,\ i\not\equiv a\bmod3\}
\ \ge\ (\delta_\nu-o(1))\sqrt X,\qquad
\delta_\nu=\frac{32-\sqrt{1024-56(13\nu/3-4)}}{28}.
\tag{14}
\]

To see this, let \(x_0,y_0,z_0\) be the counts in \(a,a+1,a+2\bmod3\) through \(X\), divided by \(\sqrt X\), and \(b=y_0+z_0\). Drop \(i+j\le X\) for an upper bound on the weighted sum in (13) with \(u=0,v=X\). Its upper bound divided by \(X\) is

\[
x_0^2+18x_0 y_0+6x_0 z_0+3y_0^2+2y_0z_0+9z_0^2 .
\]

If (14) fails on a subsequence, take a further subsequence where these three bounded counts converge and \(b<\delta_\nu\) in the limit. The limit has total at most 2. Increase \(x_0\) to \(2-b\) in the limit; this only increases the polynomial. At fixed \(b\) the polynomial is convex in \(z_0\in[0,b]\); its value at \(z_0=b\) minus its value at \(z_0=0\) is \(6b(b-2x_0)\). Since \(\delta_\nu<1/5\) for both \(\nu\) (evaluate the increasing polynomial \(4+32b-14b^2\) at \(0\) and \(1/5\)), the maximum is at \(z_0=0\). Thus the weighted sum divided by \(X\) has upper bound \(4+32b-14b^2<13\nu/3\) there, contradicting (13). At the old coefficients \(b=1/96\) for \(\nu=1\) and \(b=7/48\) for \(\nu=2\), \(4+32b=13\nu/3\) and subtracting \(14b^2>0\) gives the strict comparison. This proves \(\delta_1>1/96\) and \(\delta_2>7/48\), without discarding any early-prefix products from the exact carry. Finite changes of the cutoff do not change these count coefficients.

### Where the reflected zero loss can be removed

**Conditional · External input.** For the two exceptional reflected types, one can recover the same loss-free versions of (10) and (14) on every stated sparse sequence using Ridout's spacing estimate for the fixed quadratic irrational \(t\) and denominators \(3^p\) (as in [W1-A2, §4](w1-a2-ternary-square-astra.md#4-the-exact-carry-modulo-eight-for-either-outer-digit)). Here is the full use of that input. If \(p<R\) are consecutive nonzero trit positions, \(\|3^p t\|\le3^{1+p-R}\), whereas Ridout gives \(\|3^p t\|>c_\epsilon 3^{-\epsilon p}\) for each \(\epsilon>0\); thus \(R/p\to1\). Choose an integer \(g\ge1\) with \(3^g>3|A|\). In the gap \(p\le m<R\), the magnitude of the negative linear part of the full carry tail is at most \(3|A|3^{m-R}\), by the geometric trit bound. For a sufficiently large gap, let \(q\) be the last nonzero position at most \(R-p-g\). The spacing conclusion gives \(q\ge(1-\epsilon)(R-p-g)\) once \(R-p-g\) is sufficiently large, by bracketing that argument by consecutive nonzero positions. For \(p\le m<p+q\), the single square term at \(p+q\) is at least \(3^{m-(p+q)}\ge3^g3^{m-R}\) and strictly dominates the negative linear part. The full-series tail identity here follows by expanding the same polynomial as in (8) and using absolute convergence; in particular this argument does not assume the pair is already in the cut prefix. At most \(\epsilon(R-p)+O_{t,\epsilon,g}(1)\) cuts remain per complete gap, including short gaps after enlarging the constant. Through \(X\) there are \(O_H(M_X+1)\) complete gaps, and the incomplete last gap has length \(o(X)\) by \(R/p\to1\). The initial gap has fixed finite length. Sum, divide by \(X\), and send \(\epsilon\) to zero. This proves \(o(X)\) nonpositive carries whenever \(M_X=O(\sqrt X)\), and applies with \(X=2N\) as well. In particular every row and color has the stated loss-free \(27/34\) interval coefficient under eventual omission, with this external input needed by the proof only for the two exceptional reflected types. This does not prove that the zero loss is negligible there by elementary means.

## 5. Exact replay and evidence receipt

**Finite certificate.** The [standalone verifier](../../scripts/phase57_w2_ex_quad_ab_astra.py) uses integers, exact rational fractions, and integer square roots. Its AST check rejects floating-point and complex literals, `/`, designated inexact constructors, and `assert`; the six rejected mutations and the optimized-mode replay check that this protection is active. The replay covers the root/cylinder and branch fixtures in §§1–2, 11,520 carry-class checks, 18,720 finite binary covers, 32 ternary two-block occupancy/parity patterns, eight carry orbit starts, and the stated rational coefficients and strict comparisons. The printed \(3/2\) uses the orbit and parity-budget checks; the infinite interval deduction is in (12). The table checks positive representatives, and is not a positivity certificate for the reflected carry. No verifier formula needed changing.

~~~sh
python -I -B scripts/phase57_w2_ex_quad_ab_astra.py
python -I -B -O scripts/phase57_w2_ex_quad_ab_astra.py
~~~

Windows CPython 3.13.13 ran both commands. Hail Linux CPython 3.14.4 ran both modes over SSH on the identical script bytes via an anonymous memory-backed file. All four exits were 0, all stderr streams were empty, and stdout in each case was the same 654 bytes with LF line endings and no CR bytes.

- Script SHA-256: `dc97d4133bafce8dd99ef0d5e4cd8b6147fbaf7c53b5e8f890ff143f510207e5`
- Stdout SHA-256: `8d88f2dcef1e4de1bb9463842ec2cfd58405889ed84250721f7a4059ace95783`

**Paper proof** designates the binary theorem and the mathematical deductions above, not a Lean verification. The ternary count consequences are **Conditional** on eventual omission and the stated scales; the two reflected zero-class loss-free statements use the marked **External input** or the explicit zero-loss hypothesis. The replay is a **Finite certificate**, and cross-model review is not independent human peer review. Infinitely many prescribed ternary 1s in any of the four roots are not proved here. [`OB-02`](../../docs/benchmarks/occurrence-benchmarks.toml) remains **Open**; no benchmark or registry status changes.
