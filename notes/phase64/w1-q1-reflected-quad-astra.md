# Phase 64 Q1 · Reflected holes and disjoint post-gap demands

**Open.** Neither reflected zero-count target is proved. The proposed sufficient test is correct. There is also a converse up to a bounded number of starts per gap after shortening the weight by the window width. A disjoint lower bound for old pairs recovers a positive fraction of even the long-then-short weight if the prefix is allowed to advance. The missing step is an independent upper bound on this localized mass. Ordinary pair mass can pay the demand at its baseline rate.

Base `eb07a77d9d351fa429bb405b2683a735d290884e`. The references are [Lean (`carry_walls_root` / `reflected_carry_bound`)](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1347-L1530), [A1 §§1–4](../phase63/w1-a1-quad-transport-sol.md), [A2 §6](../phase63/w1-a2-quad-dyadic-astra.md) and [the exchange §§4,6](../phase63/w2-ex-quad-ternary-ac-astra.md). All new arguments below are paper proofs. No benchmark change or claim of priority. Cross-model review is not independent human peer review.

## 1. Two separate applications

| Reflected root z | H | C | Δ | First occupied e | Digits counted |
|---|---:|---:|---:|---:|---|
| 2 − √2 | 4 | 2 | 8 | 1 | zeros of √2 |
| 2 − φ | 3 | 1 | 5 | 2 | zeros of φ |

Here φ = (1+√5)/2. Each root solves \(F(z)=z^2-Hz+C=0\), with \(H-2z=\sqrt\Delta\). Irrationality makes the binary fractional digits complementary by subtracting floors at successive powers of two. Apply every argument to one row at a time. No simultaneous subsequence is needed.

Write \(a_0=0\), \(a_i\) for bit \(i\ge1\), \(E\) for its support, \(S(n)\) for the count through \(n\) (zero for \(n\le0\)), \(r_s\) for ordered pair counts and \(P(n)=\sum_{s\le n}r_s\). Use
\[
 T_0=-C,\qquad T_i=2T_{i-1}-r_i+Ha_i,\qquad -H<T_i<S(i).
\]
The stronger upper wall follows from A1 §1 by bounding each first summand's old tail by \(1-2^{-i}\) and subtracting the strictly positive prefix norm. Lean's reflected proof uses only \(T_i\le S(i)+2\) on top. Its `carry_walls_root` and `carry_walls_unique` require the strict walls and identify the real. The finite `reflected_carry_bound` gives
\[
 \sum_{s\le N}(r_s-2)_+\le 2(P(N)-2N)+4G(N)+98S(N)+84.
\]
In particular substituting this as an independent upper bound for a charge proportional to \(G\) requires checking the coefficient.

**Kernel-verified input, conditional application.** For any fixed \(K,D\ge0\) assume eventually
\[
 S(n)\le c\sqrt n+K n^{1/10}+D,\qquad c=\sqrt{8/\pi}.
 \tag{1}
\]
By [reflected_long_eventually](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1773), \(G_{\rm long}(N)>N^{3/4}/27\) for **every sufficiently large even** \(N=2X\). The hypothesis uses exponent \(1/10\). Refuting (1) for every such allowance would give arbitrarily large positive overshoots in units of \(n^{1/10}\) for the indicated zeros.

## 2. Exact hole comparison

**Paper proof.** A deep cut \(i\) has \(T_i=a_{i+1}=a_{i+2}=0\). Lean sums \(0\le i\le N\), grouping by \(S(i)\). The initial group contributes zero since \(T_0=-C\) and the recurrence before the first bit doubles a negative carry. For consecutive occupied \(p<R\), \(p\le N\), the group is \([p,\min(N,R-1)]\). Use the actual successor even if \(R>N\). If \(R-p<3\) the weight is zero. Otherwise set \(b=R-3\). The last two positions \(R-2,R-1\) are excluded. On \([p,b]\) a negative carry would violate the lower wall two steps later. Hence a zero persists to \(b\) and each intervening pair column vanishes. Conversely backward doubling across empty columns from a zero at \(b\) forces zeros. This is exactly [deep_iff_pass](../../NormalityChecker/Phase63QuadraticOvershoot.lean#L1584).

Thus the group is unpaid unless \(T_b=0\). On a pass put
\[
 q=\max(\{p\}\cup\{s\le b:r_s>0\}),\qquad
 k=[\min(N,b)-q+1]_+.
\]
The deep interval is \([q,\min(N,b)]\), possibly empty. These intervals are disjoint, one per paid group. Sum \(k\) for \(G\), retaining only \(k>N^{1/10}/100\) for \(G_{\rm long}\). The strict test comes **after** clipping.

For \(0\le L\le N\) let \(Z_t=P(t+L)-P(t)\) on \(0\le t\le N-L\). Count all zeros by \(H_N\), and among them count starts with \(T_t=0,\ S(t+L)=S(t)\) by \(H_N^*\). Write \(B_L=\sum(k-L)_+\) over all passes. In each interval the first \((k-L)_+\) starts have both ends deep in that interval. All \(L\) intervening columns and digits vanish. Consequently
\[
 B_L\le H_N^*\le H_N,\qquad
 G_{\rm long}\le G\le H_N^*+L S(N).
 \tag{2}
\]
This saves the extra group in the brief. Retaining the hole test matters. At \(t=1,L=1\) for the first root, \(T_1=a_2=0\) yet \(r_2=1\). At \(t=5,L=1\) for the second, \(T_5=a_6=0\) yet \(r_6=1\). Dropping the hole test still bounds \(B_L\) from above but changes the statistic.

**Converse.** If \(L\ge e+2\) and \(2^{L-e}\ge\max(4,S(N))\), a hole forbids any bit in \((t,t+L-e]\) by pairing with \(e\). Therefore \(T_{t+L-e}=2^{L-e}T_t\), forcing \(T_t=0\) by the walls. All cuts through \(t+L-e-2\) starting at \(t\) are deep. The same argument for restricted holes gives deep cuts through \(t+L-2\). Counting starts within each clipped group gives
\[
 H_N^*\le\sum(k-L+2)_+,\qquad
 H_N\le\sum(k-L+e+2)_+\le G.
 \tag{3}
\]
Thus the restriction can save at most \((e+2)S(N)\) here. At the brief's scale it has identical leading cost under (1). For logarithmic \(L=e+2+\lceil\log_2(N+1)\rceil\), (2)–(3) even give \(H_N=G+O(S(N)\log N)\).

With \(L=\lfloor N^{1/4}/512\rfloor\), (1) gives \(LS(N)\le(1/320+o(1))N^{3/4}\), since \(\pi>25/8\) implies \(c<8/5\). Because \(1/32+1/320=11/320<1/27\), the brief's proposed sufficient upper bound \(H_N\le N^{3/4}/32\) (or \(H_N^*\le N^{3/4}/32\)) at width \(L=\lfloor N^{1/4}/512\rfloor\) on unboundedly many even cuts contradicts (1). For this width \(L=0\) below \(512^4\). All asymptotic uses take \(L>0\).

## 3. A one-sided carry estimate and the mixed-band obstruction

**Paper proof.** Let \(M=\sum_t(2L-Z_t)_+^4\). Always \(M\ge16L^4H_N\). Thus \(o(NL^3)\) suffices at the proposed width. More precisely under (1) on large even cuts
\[
 \liminf M/(NL^3)\ \ge\ (1/27-1/320)/32.
\]
A converse estimate explains why upper-tail spikes should be excluded. Set \(f(v)=2\lfloor\log_2\max(2,v)\rfloor-2\). Then
\[
 2-r_i\le f(T_i)-f(T_{i-1})+2[ T_{i-1}<2 ]+[r_i\ {\rm odd}].
 \tag{4}
\]
For previous carry below 2 this follows from \(f\ge0\). Otherwise a zero column at least doubles the carry, a singleton does not lower it, and for \(r_i\ge2\) only a drop matters. For \(v=T_{i-1}\ge2,\ w=\max(2,T_i)<v\), \(r_i-2\ge2v-w-2\ge2(v-w)\ge f(v)-f(w)\).

Write \(D_t\) for the number of deep cuts in \([t,t+L)\). Low carries outside deep cuts require a bit at the cut or next two positions, or a diagonal at the cut. Indeed two zero bits exclude negativity and parity excludes 1 otherwise. Cut zero costs one extra. Odd columns are diagonals. Thus the total count of exceptional incidences before windowing is \(O(S(N)+1)\), with true lookahead. By (4),
\[
 (2L-Z_t)_+\le 2D_t+O(\log(N+2))+E_t
\]
where \(0\le E_t\le3L,\ \sum E_t=O(L(S(N)+1))\). Using the fourth-norm triangle inequality and \(\sum D_t^4\le L^4G\) gives
\[
 M^{1/4}\le 2L G^{1/4}+O(N^{1/4}\log(N+2)+L(S(N)+1)^{1/4}).
 \tag{5}
\]
At the proposed width under (1) the error is \(o((NL^3)^{1/4})\). This bound alone would recycle the unknown weight.

**Mixed bands.** Partition first indices into disjoint bands \(I_b\). Their contributions \(Z_{t,b}=\sum_{i\in E\cap I_b,\ i\le t+L}(S(t+L-i)-S(t-i))\) are nonnegative and sum to \(Z_t\). A common hole kills every band. For four bands with positive reference values \(\mu_b\), the sum over starts of \(\prod_b(1-Z_{t,b}/\mu_b)_+\) majorizes the hole count. The following example makes it almost maximal for **all** choices of the references, including local means where positive.

Put \(m_j=\lfloor cj^2\rfloor\) for \(j\ge0\). In \(((j-1)^4,j^4]\) occupy the final \(m_j-m_{j-1}\) positions. They fit (check \(j=1\), then use \(2cj+1\le j^4-(j-1)^4\) for \(j\ge2\)). The count is \(c\sqrt n+O(n^{1/4})\) and is at most \(c\sqrt n+O(1)\) since within a terminal cluster the count rises faster than \(c\sqrt n\). Through \(N\) there are \(O(N^{1/4})\) clusters of width \(O(N^{1/4})\). Their pair sums hit at most \(O(N^{3/4})\) windows of width \(O(N^{1/4})\), by expanding each cluster-pair interval by \(L\). Hence \(H_N=N-O(N^{3/4})\) and \(M\sim16NL^4\) for growing such widths. Despite correct marginal counts, gaps \(o(p)\) and the corresponding leading Abel pair mass, all translations fail together. Every sufficiently late intercluster gap is followed by a unit gap. This example violates the initialized wall system of each root immediately (specifically: for \(2-\sqrt2\), only the lower wall fails, at cut 4; for \(2-\varphi\), only the upper wall fails — the strict wall \(T_i<S(i)\) at cut 1 and Lean's weak wall \(T_i\le S(i)+2\) at cut 4). It refutes inference from the profile and relative spacing alone. It supplies no counterexample to (1) implying a bound via further arithmetic.

## 4. Old squares and following gaps

**Paper proof, no external input.** Put \(A_p=\lfloor2^p z\rfloor,\ D_p=2^{2p}F(A_p/2^p)\), and let \(r^{(p)}\) use only bits through \(p\). Splitting \(A_p^2\) gives
\[
 W_p(q)=\sum_{s>q}r_s^{(p)}2^{2p-s},\qquad
 T_q=2^{q-2p}(W_p(q)-D_p).
\]
For \(p\le q<R\) this works even with zero tail. At a pass \(W_p(q)=D_p>0\). Among occupied old columns there can be at most one equality per \(p\), by strict decrease between them. For large long weights \(q\ge p+e\) because \(p+e\) is represented and \(b<p+e\) would allow only \(e\) cuts. Thus this retains the exchange's (10) filter, without assuming an estimate on its (13) survivors.

Let \(B\) be the successor of \(R\), \(d'=B-R\), \(u=\{2^Rz\}<2^{1-d'}\). Multiplying the matched tail by \(2^{R-2p}\), with no pairs in \((q,R-3]\), gives
\[
 U=4r_{R-2}+2r_{R-1}+r_R+\sum_{j>0}2^{-j}r^{(p)}_{R+j}
 =\sqrt\Delta(1+u)+2^{-R}(1+u)^2 .
 \tag{6}
\]
Indeed \(z-A_p/2^p=2^{-R}(1+u)\). For \(d'\ge6,R\ge6\), \(2<U<3\) in both cases (use \(\sqrt8<17/6\)). Thus the integer part contributed through \(R\) is at most 2 and the strictly later old tail exceeds \(\sqrt\Delta-2\), respectively \(\sqrt8-2\) and \(\sqrt5-2\). This alone pays a bounded amount. Even the limiting target allows the formal column pattern \(r_R=H-2,\ r_{R-1}=r_{R-2}=0,\ r^{(p)}_{R+j}=2-2a_j\), since \(H-2z=\sqrt\Delta\). This is a scalar test only. For φ the singleton at \(R\) would need a diagonal. Neither realization as a square nor exact finite correction is asserted.

### Unweighted old mass in a guaranteed prefix

Let \(Q(v)=\max(\{0\}\cup(E\cap[1,v]))\) and \(h_0=(Q(d'-4)-1)_+\). For every \(0\le j<h_0\), write \(m=Q(d'-4)>j\). The pair \((R,m)\) in the true tail gives
\[
 T_{R+j}\ge 2^{j-m}-H2^ju>0
\]
because \(H\le4,\ m\le d'-4\). This uses just one ordered representation, even on a diagonal. It works for **every** occupied \(R\), regardless of a pass. The integer \(D_R\ge1\) gives \(2^{-2R}\le F(A_R/2^R)<H2^{1-B}\), so \(B\le2R+2\). Therefore \(h_0<R\), and \(Q(v)\ge(v-1)/2\) for \(v\ge0\) by applying the same bound at the predecessor (also valid before \(e\)). Hence \(h_0\ge(d'-7)/2\).

For any \(0\le h\le h_0\), columns \(R+1,\ldots,R+h\) have exactly \(2a_j\) new ordered pairs at offset \(j\). Let \(D(I)\) count occupied diagonals in a column interval \(I\). Summing (4) gives
\[
 \sum_{j=1}^h r^{(p)}_{R+j}
 \ge 2h-2S(h)-f(T_{R+h})-D((R,R+h])
       -2D([R,R+h))-2. \tag{7}
\]
Indeed a previous carry of 1 after \(R\) requires a diagonal, and at \(R\) itself we allow one exception. For \(h=\min(k,h_0)\) the intervals lie strictly before \(B\) and are disjoint. In rows with \(d'\ge k\) this pays at least \(k-O(1)\) before the displayed errors. For short followers only \(\min(k,d')-O(1)\) is secured. Dropping \(\sum(k-d')_+\) without proof would lose potentially all weight. The cluster example realizes this loss for ordinary intercluster lengths. It makes no claim about passes.

### Disjoint accounting even for short followers

Here is a version that allows the old prefix to advance. Take **any** subfamily of positive clipped passes, for example just \(d'<k\), and write \(W=\sum k\). Form the union of integer intervals
\[
 \mathcal U=\bigcup_R(R,R+k],\qquad V=|\mathcal U|,\qquad M_0=3N+3.
\]
Then \(W/2\le V\le W\) and every column is at most \(M_0\) since \(R\le2p+2,\ k\le N\). Indeed each component \((a,b]\) contains its contributing intervals. Their disjoint **backward** intervals \((R-k,R]\subseteq(p,R]\) lie in \((a-(b-a),b]\), so their lengths total at most twice the component length. This argument uses only the clipped lengths, even for \(R>N\).

**Sharper packing for passes.** In a gap of length \(d=R-p\ge3\), the represented column \(p+Q(d-3)\) when \(Q(d-3)>0\), or \(p\) otherwise, forces \(k\le d-2-Q(d-3)\le d/2\). Within a component \((a,b]\), the first interval starts at \(a\) and has weight at most \(b-a\). All subsequent preceding digit gaps in that component are disjoint inside \((a,b]\). Their weights therefore total at most \((b-a)/2\). Summing gives the improved \(V\ge 2W/3\). This constant is sharp for the length constraints alone. Take a first interval of length \(2^m\) preceded by a gap of twice that length, then successive gaps \(2^{m-1},2^{m-2},\ldots,2\) with weights half their lengths. Every post interval stays within the first and the total weight is \(3\cdot2^{m-1}-1\). These lengths impose no square or wall conditions.

Delete occupied columns of the union. Each remaining piece starts immediately after an occupied \(x\) (component starts were occupied), and has length \(l_x\) strictly below the gap to its successor \(y\). Use
\[
 h_x=\min(l_x,(Q(y-x-4)-1)_+),\quad
 J=\sum_x h_x,\quad
 \mathcal A=\sum_x\sum_{j=1}^{h_x}r^{(x-1)}_{x+j}.
\]
For an initial piece after \(R\) this is the original old square. After another bit the prefix advances to just before that bit. With \(s=S(M_0)\) there are at most \(s\) pieces, \(2J\ge V-9s\), and (7) gives the finite estimate
\[
 \mathcal A\ge 2J-2\sum_x S(h_x)
       -s(5+2\log_2(M_0+2)). \tag{8}
\]
Each diagonal is counted at most once in each of the two interval conventions. No ordered pair is charged twice. The positive-carry cuts used here are outside every deep interval. To handle the long and short classes simultaneously take their union **before** splitting, never add estimates on overlapping unions.

Under (1), \(S(h)\le C_1\sqrt h\) for positive integer \(h\) with a fixed \(C_1\). Thus \(\sum S(h_x)\le C_1\sqrt{sJ}\). Equations (7)–(8) yield
\[
 \mathcal A\ge 2W/3-O(\sqrt{sW}+s\log(M_0+2)).
\]
In particular on all sufficiently large even cuts with all long rows, \(\mathcal A\ge(2/3-o(1))G_{\rm long}\) under (1). For any class of weight \(o(N^{3/4})\) one can discard that class instead. This is a demand on genuine old pairs. The proof of (8) with the weaker packing bound also works for arbitrary preceding lengths \(k\le R-p\) with the same horizon bound. It cannot on its own force excess over the baseline of two per column. Even a profile \(r^{(x-1)}_{x+j}=2-2a_j\) meets the lower bound with no positive excess. A sufficient independent upper estimate would be \(\mathcal A\le N^{3/4}/41\) on unbounded even cuts under (1), since \(1/41<2/81\). No such estimate is established. Counting columns by \(V\) alone simply reintroduces the target weight.

## 5. External inputs and limitations

**External input.** Ridout's theorem (D. Ridout, *Rational approximations to algebraic numbers*, *Mathematika* **4** (1957), 125–131; see also [its binary-expansion discussion](https://www.numdam.org/item/10.5802/acirm.10.pdf)) excludes infinitely many dyadic approximations of exponent \(1+\epsilon\) to either algebraic irrational for each fixed \(\epsilon>0\). At occupied \(p\) the numerator is odd. Thus \(R-p=o(p)\) and \(Q(v)=v-o(v)\). This yields \(G=o(N)\) by A2 §6 and improves \(J\) in (8) to \(J\ge V-o(W)\) when \(W\ge N^{3/4}/27\) (Vinogradov \(W\gg N^{3/4}\)) under (1). Indeed for large \(d=y-x\), either \(l_x\le h_0\) or \(l_x\ge(1-o(1))d\), so the loss is \(o(l_x)\). Bounded gaps lose \(O(s)\) for each fixed cutoff. Also \(k=o(d)\) uniformly as \(d\to\infty\) by the sharper packing argument. The nonfirst weights in each component are therefore at most \(\epsilon(b-a)\) plus a bounded cost per small gap. Summing and then letting \(\epsilon\) decrease gives \(V=W-o(W)\). Hence \(\mathcal A\ge(2-o(1))W\) in this regime. The elementary version needs none of this input.

The exchange §6 Subspace Theorem separation for distinct comparable occupied predecessors bounds \(\log_2\gcd(D_p,D_{p'})=o(p)\). Within a run the norms merely multiply by powers of four. The equality \(W_p(q)=D_p\) gives no exhibited common divisor between different runs from simultaneous band avoidance. A two-prefix determinant at consecutive occupied places is \(2^p A_R-2^R A_p=2^p\), independent of the gap after normalization. The elementary norm bound and the relative-spacing improvement both allow gaps of size \(p^{3/4}\). A uniform gap bound \(O(p^{1/2-\eta})\) for some \(0<\eta<1/2\) would suffice via \(k\le d-Q(d-3)+O(1)\) for \(d=R-p\) and concavity over \(O(\sqrt N)\) gaps totaling \(O(N)\) under (1). But such a bound already forces \(S(N)\gg N^{1/2+\eta}\) by counting gaps. No linear-form or Subspace Theorem reduction providing the needed weighted estimate independently was found. This is a limitation of these deductions, not an impossibility theorem about those methods.

## 6. Finite certificate

[Exact script](../../scripts/phase64_w1_q1_reflected_quad_astra.py). Run from the worktree root.

~~~sh
python -I -B scripts/phase64_w1_q1_reflected_quad_astra.py
python -I -B -O scripts/phase64_w1_q1_reflected_quad_astra.py
~~~

The script uses integer square roots, packed convolution, prefix brackets, independent old-tail updates, explicit old squares at early gaps and all passes, and exact rational Machin bounds for the cluster sizes. It checks clipping at 1 through 64 and at 16,384 with 128 guard bits. At 16,384 the prescribed width is zero, so the positive widths below are separate diagnostics. Both actual passes have \(U=4\), clipped weight one at the final horizon, and zero guaranteed post length. The nontrivial post tests apply (7) to all eligible occupied ends with a positive guaranteed length (for \(h=h_0\)) and stress the union with full preceding lengths. Because each actual root has only one pass (weight 1) through 16,384 bits and the right side of (8) is negative on the finite stress union, this finite certificate gives no nontrivial empirical test of (8) or of the \(2/3\) packing constant, both of which rest on the paper proofs of §4 alone. These are finite measurements only.

| z | S | Pass (p,R,q,d′) | H at widths 1,2,4,16 | Post rows / length / old pairs |
|---|---:|---|---|---|
| 2 − √2 | 8155 | (1,4,1,2) | 4,1,0,0 | 61 / 224 / 416172 |
| 2 − φ | 8175 | (3,8,5,1) | 8,4,0,0 | 243 / 383 / 845380 |

All four positive widths have zero restricted holes in each row. At \(32^4\) the clustered support has 1,634 bits, 994,327 holes at width 32 and 30 gaps of length at least 32 totaling 1,046,962, all followed by unit gaps. Its first strict wall exits are cuts 4 and 1 respectively.

Windows Python 3.13 and Hail Python 3.14 over SSH (identical source bytes on stdin) each ran both modes with exit zero, empty stderr and byte-identical stdout. The arithmetic catalogue reported a missing data root. No catalogue evidence was used.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Script | 8669 | c74cf9455d74816491153a59e3bf83dd1ec363b66ea159faaaeb0d0915c3099f |
| Each stdout | 1016 | 0bae576e3e2fa8e7affa8c2c05c6c77e5018d01cb797bc4ec1b8c1696d81857a |

