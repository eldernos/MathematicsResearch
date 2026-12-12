# Phase 62 Wave II · Multibase change clustering and divergence rates

Write $u_{d,j}=\{d^j x\}$ and let $D_N(x;d)$ be the supremum of the absolute interval discrepancy of $u_{d,0},\ldots,u_{d,N-1}$ over half-open intervals in $[0,1)$. For $N\ge2$ put
$$
G_d(N)=N(1-D_N(x;d)),\qquad R_d(N)=G_d(N)/(\log N)^2,\qquad
M_B(N)=\max_{d\in B}R_d(N),\qquad W_B(N)=\sum_{d\in B}(\log d)R_d(N).
$$
The logarithm is natural. A change at $k\ge1$ means $a_k\ne a_{k+1}$ for the greedy digits of $\{x\}$. Use a nonempty finite family $B$ of integer bases at least 2. Repetitions can be removed when taking a maximum. All universal assertions about the orbit below range over irrational $x$.

## 1. Verdict and exact quantifiers

| Arithmetic condition | Equivalent universal assertions | Existence when the condition fails |
|---|---|---|
| $\gcd(B)=1$ | Every irrational has $\liminf M_B>0$. Equivalently every irrational has $M_B\to+\infty$. | An explicit irrational has $M_B\to0$ along a cofinal subsequence. |
| Some pair in $B$ is multiplicatively independent | Every irrational has $\limsup M_B>0$. Equivalently every irrational has $\limsup M_B=+\infty$. | An explicit irrational has $M_B\to0$ along the full sequence. |

Together these characterize the existence of an irrational with $M_B\to0$ by the condition that all bases are positive powers of one integer $a\ge2$. A singleton falls under this last condition. The universal quantifiers are essential in the first two rows.

- **Kernel-verified.** W1-C2 proves the collective-gcd equivalence for positive liminf, with the golden-ratio lower bound and the shared-prime existence direction. The Hail target build, standalone checker and public axiom audit are in the [W1-C2 receipt](w1-c2-lean-multibase-sol.md#hail-verification-receipt).
- **Paper proof.** W1-C1's elementary positive limsup stands with the stated constant. Section 4 checks the exact orientation, packing and dependent converse. Section 2 gives explicit common-prime troughs and a simultaneous burst construction with superlogarithmic bare counts at those troughs. Section 3 proves a universal, ineffective rate obstruction using the same external input as W1-C1.
- **External input.** Schlickewei's $p$-adic Subspace Theorem, in [Bilu, Theorem 2.3](https://arxiv.org/pdf/0907.2098#page=4), supplies the improvements to infinity and the rate obstruction. These are unconditional paper deductions.
- **Finite certificate.** Section 7 gives exact bounded checks of orientation, reversal, displacement, packing and the constructions.
- **Open.** This exchange leaves explicit optimal all-horizon rates for $(2,3)$ and optimal peak rates for $(6,12)$ undetermined. The existence of a divergent universal lower rate resolves the proposed arbitrary-slow quantifier.
- **Lean-supported paper proof / Conditional.** Neither label is claimed for the new deductions. The Wave III plan is a proof blueprint. Cross-model review is not independent human peer review.

## 2. Adversarial constructions without external input

### 2.1 An explicit shared-prime series and the exact trough gauge

**Paper proof.** Suppose $p$ is any common prime divisor and take an integer $C\ge1$ with $d\le p^C$ for each $d\in B$. Set $h_1=4$, $h_{j+1}=2^{h_j}$, $x=\sum_{j\ge1}p^{-h_j}$. These digits have infinitely many ones and unbounded zero gaps. A rational greedy expansion is eventually periodic by the finite remainder algorithm. Thus $x$ is irrational. The partial sum $q_j$ has denominator dividing $p^{h_j}$, so $d^n q_j$ is integral for $n\ge h_j$. The remaining positive tail is strictly below $2p^{-h_{j+1}}$ by a geometric comparison. At $N_j=\lfloor h_{j+1}/(2C)\rfloor$, every $h_j\le n<N_j$ has
$$
0<u_{d,n}<2p^{-h_{j+1}/2}.
$$
Using this interval at zero gives $G_d(N_j)\le h_j+2N_jp^{-h_{j+1}/2}$. Since $\log N_j=h_j\log 2+O(1)$, $M_B(N_j)=O(1/\log N_j)$ and the liminf is zero. For $(6,12)$ use $p=2,C=4$. For this same irrational $x$, the limsup is $+\infty$ by W1-C1 with the Subspace Theorem and is at least $1/(\log72\,\log2)$ by the elementary argument alone. This gives the exact obstruction to switching the two limits.

More generally let $\eta(N)>0$ be any gauge. There is an irrational with $\liminf M_B(N)/\eta(N)=0$ **if and only if**
$$
\limsup_{N\to\infty} \eta(N)(\log N)^2=+\infty .
$$
The statement with $M_B(N)\le\eta(N)$ at infinitely many $N$ has the same criterion. For sufficiency keep the series above but choose the exponents recursively. After $h_j$, choose the least $N_j>\max(h_j,N_{j-1},2)$ with $\eta(N_j)(\log N_j)^2\ge j(h_j+1)$. Then choose the least $h_{j+1}>h_j+j$ with $2N_jp^{C N_j-h_{j+1}}<1$. The same tail estimate gives $G_d(N_j)\le h_j+1$ and $M_B(N_j)/\eta(N_j)\le1/j$. Necessity holds even in a single base. Every irrational has arbitrarily late changes. For any fixed integer $K\ge1$, take one change at $k\ge K$. The packing estimate (1) below gives $G_d(N)\ge K$ for all sufficiently large $N\ge k$. Thus $G_d(N)\to+\infty$ and a bounded $\eta(N)(\log N)^2$ cannot admit even infinitely many such cuts. In particular the fixed series already supplies $\liminf M_B/\psi=0$ for every diverging positive $\psi$.

### 2.2 Simultaneous bursts with many bare changes

**Paper proof.** For every common-prime family $B$, there is a single explicitly specified irrational with cofinal horizons $N_j$ for which all changes through $N_j$ in every base lie in an initial segment of length $O((\log N_j)^{3/2})$. Every base has $\gg_B(\log N_j)^{3/2}$ bare changes there and nevertheless $M_B(N_j)=O((\log N_j)^{-1/2})$.

To build it, start inside $I_0=[1/4,3/4]$. At each stage choose $h=m^3$ for a positive integer $m$, $N=2^{m^2}$ and $L=\lfloor h/(2C)\rfloor$. Use the least $m$ strictly larger than the last one for which $3\le L\le h<N$ and there is a grid point $q=u/p^h$ in the interior of the previous interval with at least $(L-1)/4$ changes in its first $L$ digits in every base. Take the least such $u$. Replace the interval by $[q,q+\epsilon]$ using the positive rational
$$
\epsilon=\min\bigl((\sup I_{j-1}-q)/2,\ (2\,d_*^{\,N+h})^{-1}\bigr),
\qquad d_*=\max B .
$$
This rule uses only finite integer and rational tests at each candidate stage.

Existence of a candidate follows by counting. In base $d$, the fraction of length-$L$ words with at most $(L-1)/4$ changes is at most
$$
2^{(L-1)/4}\left(\frac{d+1}{2d}\right)^{L-1}\le
\left(2^{1/4}\frac34\right)^{L-1}.
$$
Indeed, the number with exactly $k$ changes is $d\binom{L-1}{k}(d-1)^k$. For the wanted sum multiply each summand by $2^{(L-1)/4-k}\ge1$ and extend the resulting sum to all $k$. Each bad word cylinder contains at most $p^h d^{-L}+1$ grid points. The fraction of bad grid points in $[0,1)$ is therefore bounded by the displayed exponentially decaying fraction plus $d^L/p^h\le p^{-h/2}$. Summing over the finite family and taking $m$ large leaves a good grid point inside the fixed positive-length previous interval.

The interval preserves the entire first $N+h$ digits of $q$ in every base. Indeed $d^{N+h}q$ is an integer and $d^{N+h}\epsilon\le1/2$. These digits are zero after place $h$. For all $h\le n<N$ the orbit begins with $h$ zeros and lies in $[0,d^{-h})$, giving $G_d(N)\le h+Nd^{-h}\le h+1$. The nested closed intervals shrink to one $x$. The growing first-$L$ change counts and the unbounded zero runs imply irrationality. Concretely, an eventually periodic expansion with arbitrary late unbounded zero runs would have a zero period, contradicting the unbounded number of changes. Nesting fixes all changes through each protected prefix, so later changes can only enter at or beyond the last protected digit. At the stated horizons the total count divided by $\log N_j$ diverges in *each* base, while the normalized gap tends to zero in *each*. The small upper bound comes from covering most orbit points by an interval at zero. The proof applies to $(6,12)$, and section 3 forces cofinal peaks for this same $x$.

## 3. A universal rate obstruction from separated packing

**Paper proof using the external input above.** For every setwise coprime $B$ there is a nondecreasing function $\omega_B\colon\mathbb N\to[1,\infty)$, depending only on $B$, with $\omega_B(N)\to\infty$ such that every irrational satisfies
$$
\lim_{N\to\infty} \frac{M_B(N)}{\omega_B(N)}=+\infty .
$$
For every $B$ containing an independent pair there is such an $\omega_B$ with
$$
\limsup_{N\to\infty}\frac{M_B(N)}{\omega_B(N)}=+\infty
$$
for every irrational. One may require $\omega_B(N)\le \max(1,\sqrt{\log N})$ for $N\ge2$. These gauges are defined by uniform thresholds and are ineffective here.

In $(2,3)$ the first gauge rules out a simultaneous $O(\omega_B)$ bound even on any infinite sequence of horizons. In $(6,12)$ the second gauge rules out any eventual joint $O(\omega_B)$ bound despite the explicit cofinal troughs. The proposed converse quantified over *every* diverging $\psi$ therefore has an exact arithmetic split. At cofinal cuts it holds precisely for common-prime families. For eventual all-horizon bounds it holds precisely for common-power families. In that last case, every strictly positive diverging $\psi$ can even be met for all $N\ge2$. To see this, shift the starting exponent of the sparse common-base witness in §4.4 by a common finite number of base-$a$ zero digits. The count of underlying ones through $s(N+K)$ only decreases when shifting, so the large-$N$ envelope there is uniform in the shift. For the remaining finite horizons all orbit points in all bases tend to zero as the shift increases, giving the requisite bounds by intervals at zero.

### 3.1 Why the Subspace Theorem thresholds are uniform

Use the approximants $P_d(S)$ of §4.2. Fix a packing quota $J$. The two sequential statements below allow the orbit or the digit prefix to vary at **every** term.

1. **Forward.** For fixed $B$, let $T\to\infty$, $s\to\infty$, $s/T\to0$. At every cut $U\in[T,2T]$, require that some independent pair has distinct $P_b(U),P_c(U)$ for the current orbit. Eventually there are at least $J$ changes in $[T,5T]$ on the $k\log d$ scale with same-base spacing at least $s$.
2. **Reverse.** Fix $d,p,e,\sigma$ with $p\mid d$, $e=v_p(d)$, $\sigma>0$, $\rho=\log d/(e\log p)$, $D=4\rho$. Allow an arbitrary true length-$n$ prefix and next digit satisfying $r\not\equiv0\bmod d$ and $v_p(r)\ge e\sigma n$. For $T\to\infty$, $s\to\infty$, $s/T\to0$ and $DT\le n\min(1,\sigma)/2$, eventually there are at least $J$ changes in the reversed indices $[T,DT]$ with spacing at least $s$.

For either statement, a bad sequence admits a maximal selection of fewer than $J$ changes per window in total, using only within-base constraints. Its $s$-neighborhoods cover all marks in the relevant bases. Pass to a subsequence where the number of centers in each base is fixed and their positions divided by $T$ converge. Coalesce same-base centers with equal limits. This leaves finitely many $o(T)$-width groups. The distinct same-base limits have positive separation. Pick a single $\alpha\in(1,2)$ avoiding all limits and set $U=\alpha T$ on the sequence. Groups entirely above $U$ are at distance $\gg T$ from it.

In the forward case take a fixed independent pair on a further subsequence at these cuts. With $L_0=\operatorname{lcm}(b-1,c-1)$, set $z_0=L_0(P_b(U)-P_c(U))\ne0$. A group above $U$ contributes $z_g=A_gd^{-k_g}$ using the last exponent $k_g$. The leading residue at that exponent is a nonzero digit difference modulo $d$, before multiplication by the fixed $L_0/(d-1)$. Hence $1\le |A_g|\le e^{o(T)}$. Telescoping makes $\left|z_0+\sum z_g\right|<2L_0e^{-5T}$. Without groups this contradicts $|z_0|\ge e^{-2U}$. Use coordinate forms at infinity and the primes dividing $bc$, replacing the first coordinate at infinity by the sum. The product is at most $2L_0e^{-5T+2U+o(T)}$, since group powers cancel in the product over places. Clearing denominators by the product of the $b,c$ powers through $5T$ preserves the product of forms and gives an integer vector of norm at most $e^{10T+O(1)}$. The forms, dimensions and primes are fixed on the subsequence. Schlickewei gives a fixed nonzero rational linear relation along a further subsequence. For a group with nonzero coefficient of greatest limiting marked scale, choose a prime where its base's normalized valuation weight exceeds that of the other base. This term then has a unique greatest $p$-adic magnitude. Within its base the group's exponent exceeds every other supported limiting exponent, and ties across bases are broken by the prime weight. The denominator of $z_0$ divides the lcm of the two powers at $U$, so its log magnitude at that prime is at most $U\max(w_b(p),w_c(p))$, strictly smaller at linear scale. Fixed relation coefficients contribute $O(1)$. A relation supported just on $z_0$ is impossible as well.

In reverse, writing $d_j=a_{n-j}$ for the reversed digits and $a=a_{n+1}$, use
$$
r=(a-d_0)+\sum_{j=1}^{n-1}(d_{j-1}-d_j)d^j+d_{n-1}d^n .
$$
Include the partial sum through $\lfloor U\rfloor$ in $z_0$, nonzero modulo $d$. Use $z_g=A_gd^{j_g}$ at the **first** exponent of each subsequent group through $H=\lfloor DT\rfloor$. The first difference ensures $1\le|A_g|\le e^{o(T)}$. The full sum of coordinates is divisible by $p^{e(H+1)}$ because $H+1\le \sigma n$ eventually. One coordinate alone is impossible by $|z_0|\le d^{U+O(1)}<p^{e(H+1)}$. Use all primes of $d$ and infinity, replacing the first form only at $p$. The product is bounded by $d^{U+O(1)}p^{-e(H+1)}\prod |A_g|\le \exp(-2T\log d+o(T))$. The vectors are integral with norm at most $d^{DT+O(1)}$. A fixed rational relation now contradicts ordinary absolute-value dominance of the group of greatest limiting first exponent among those with nonzero coefficient. A relation supported only on $z_0$ also fails. The original mark is $k=n-j$ in this representation.

In each application the product is $\le e^{-\xi T}$ and the integer norm is $\le e^{C_0T}$ for fixed $\xi,C_0>0$ eventually. An exponent $\xi/(2C_0)$ in Schlickewei therefore suffices. A zero sum of coordinates meets the same upper bound. None of the proof uses convergence of the varying $x$'s or a fixed digit prefix. Only the cutwise distinctness and the true numerator conditions constrain the varying inputs. This is the uniformity needed to construct a universal gauge.

### 3.2 Diagonalization at a common horizon

For the forward test at $N$, take windows $[T,5T]$ with $T=6^j(\log N)^2$, $j\ge0$, $5T\le N\min_{d\in B}\log d$, and $s=2\log N$. The sequential lemma makes the packing quota $J$ valid in every window satisfying its distinctness premise for every $N$ beyond a threshold depending only on $B,J$. Otherwise use bad windows at unbounded $N$. Across windows the gaps are at least $(\log N)^2$ on the same marked scale. The sections below give $W_B(N)\ge (1-o(1)) J/\log 6$ for exactly $J$ hits in each window, uniformly in the orbit. Thus for each integer level $l$ one may choose a threshold $F_l$ depending only on $B,l$ beyond which the forward hypothesis in all these windows guarantees $M_B(N)\ge l^2$.

For collective gcd 1, $\operatorname{lcm}_{d\in B}(d-1)=L_1$ clears all denominators of any shared approximant since some $d$ omits each prime. The common value would lie in the grid $L_1^{-1}\mathbb Z$. Its distance from $x$ is positive and eventually $e^{-U}$ is smaller, which forces at least two approximants to differ at every sufficiently large cut. The graph of independent pairs is complete multipartite on the proportional prime exponent classes. It is connected, since having a single class would give a common power base dividing every $d$. Thus some independent pair has distinct approximants at each cut. Every window satisfies the needed premise for all sufficiently large $N$ with an orbit-dependent starting threshold independent of the quota.

For an independent pair with eventual distinctness the same forward implication applies. Otherwise use arbitrarily late coincidences and select the orientation in §4.3. On a fixed-orientation subsequence the true lengths $N=n$ tend to infinity. For the reverse case choose $T=(D+1)^j(\log N)^2$, $D T\le N\min(1,\sigma)/2$ and $s=2\log N/\log d$ in reversed digit indices. Reflection preserves spacing and lands the marks in $[N/2,N]$. There are $\log N/\log(D+1)-O(\log\log N)$ windows, so §4.1 gives $W_B(N)\ge(1-o(1))J/\log(D+1)$. This gives an orbit-independent reverse threshold $H_l$ for $M_B(N)\ge l^2$ at these true-length horizons. The pair has only two orientations. Take the maximum for the admissible ones. All coincidences sufficiently far along the fixed subsequence satisfy the required valuation margin.

Choose increasing integer thresholds $Q_l\ge\max(F_l,H_l,\lceil e^{l^2}\rceil,2)$, omitting $H_l$ if using only the gcd-one case, and define
$$
\omega_B(N)=\max\left(1,\max\{l\ge1:Q_l\le N\}\right)
$$
with inner maximum zero for an empty set. The lower bound $l^2$ yields a ratio at least $l$ eventually in the gcd-one or eventual-distinctness case, and at cofinally many true lengths in the remaining independent case. For larger $B$ the peak bound from any one independent pair transfers by the maximum. The argument places no uniform starting horizon across all irrationals. For any fixed $N$, taking a sufficiently small positive irrational makes all $N$ orbit points as close to zero as desired. Uniformity is in the thresholds for the two packing implications after their premises hold.

## 4. Elementary proof audit and constants

**Paper proof. Primary verdict for W1-C1 §§3–5, proved as written.** The elementary result has no external mathematical input. Bugeaud's theorem is historical provenance for the digit-change argument. Its printed equal-support valuation inference needs the orientation repair.

### 4.1 Change clearance and mass

If $a_k\ne a_{k+1}$, then $\|(d-1)u_{d,k-1}\|\ge d^{-2}$, where $\|\cdot\|$ is distance to the nearest integer. The $aa$ cylinder's endpoints are at distances $a/((d-1)d^2)$ and $(d-1-a)/((d-1)d^2)$ on the two sides of $a/(d-1)$. The zero distance at $a=0,d-1$ is on the edge a different second digit cannot cross. Every other fixed point is at least $1/(d(d-1))$ away from the whole first-digit cylinder. This controls all radices and both half-open endpoints.

For $K\ge1$, $J$ selected changes with $K\le k\le N$ and spacing at least $K$ yield
$$
G_d(N)\ge \min\{N d^{-K-2},\lfloor N/2\rfloor,JK\}. \tag{1}
$$
The complement of any half-open interval is a half-open circular arc. Choosing the interval or its complement turns absolute discrepancy into positive excess. The mass cost is then the number outside the arc plus $N$ times the arc length $\ell$. If $\ell\ge d^{-K-2}$, take the first bound. If the arc contains no consecutive orbit points, pair the starts $0,1$, $2,3$, and so on. Otherwise a consecutive pair in the arc gives $\|(d-1)u_{d,j}\|\le d\ell$ at any inside start $j$, by the circle triangle inequality. For $k-K\le j\le k-1$, propagating by $d^{k-1-j}$ would give $\|(d-1)u_{d,k-1}\|\le d^K\ell<d^{-2}$. Hence the disjoint predecessor blocks are all outside. The last mark $k=N$ is allowed even though it reads digit $N+1$, as its orbit start is $N-1$. No attainment is needed.

Take $K_d=\lfloor\log_d(N/(\log N)^3)\rfloor-2$ eventually. Then $K_d\log d=\log N-3\log\log N+O_d(1)$ and $N d^{-K_d-2}\ge(\log N)^3$. For altogether $O(\log N)$ same-base-separated marks, (1) gives
$$
W_B(N)\ge (1-o(1))\,\frac{\sum_d J_d}{\log N}. \tag{2}
$$
Both cutoff terms dominate $J_d K_d=O((\log N)^2)$ for fixed packing quota or geometric scale ratio. The preceding burst construction shows why a bare count cannot replace $J_d$. The Hail result that all 24 tested Fibonacci variants lose their cylinder intersection by the third imposed change is a **Finite certificate** on those variants. The uniform packing obstruction in §3 concerns all real orbits. [W1-H multibase results](w1-hail-engine-sol.md#multibase-digit-changes-and-discrepancy-envelopes)

### 4.2 True lengths and the distinct case

Work with $\{x\}$, which preserves every orbit. For $m=\lfloor S/\log d\rfloor$, $P_d(S)$ agrees for $m$ digits and repeats $a_{m+1}$. Telescoping gives
$$
(d-1)P_d(S)=a_1+\sum_{k=1}^m(a_{k+1}-a_k)d^{-k},\qquad
|x-P_d(S)|\le d^{-m-1}<e^{-S}. \tag{3}
$$
The closed cylinder of length $m+1$ contains the approximant also when the repeated digit is $d-1$ and the approximant is the upper endpoint. The true last change $n\le m$ tends to infinity for irrational $x$. For integer prefix $R$ of length $n$, padded on the left as needed, and $a=a_{n+1}$,
$$
P_d(S)=r/((d-1)d^n),\quad r=(d-1)R+a,\quad
r\equiv a-a_n\not\equiv0\bmod d. \tag{4}
$$
Before the first change the approximant has power depth 0. The displayed representation also bounds the denominator by $(d-1)e^S$.

If $P_b(S)\ne P_c(S)$, their distance is at least $e^{-2S}/((b-1)(c-1))$. If neither changes on the marked range $(S,2S+L_*]$, with $L_*=\log(2(b-1)(c-1))$, both persist to its upper cut. The sum of the errors at that cut is strictly less than the separation. Starting at $S_1=(\log N)^2$ and iterating $S_{j+1}=2S_j+L_*+(\log N)^2$ yields $\log N/\log2-O(\log\log N)$ windows through $N\min(\log b,\log c)$. The first mark and the same-base spacings exceed $K_d$ eventually. If distinctness holds eventually, (2) gives $\liminf W_{(b,c)}\ge1/\log2$.

### 4.3 Coincidence, the published orientation and reflection

For an independent ordered pair $(d,f)$, put $w_d(p)=v_p(d)\log p/\log d$. Each vector sums to one, and equality would give equal positive powers by comparing the logarithms at any common prime of positive weight. Thus both orientations have an advantaged prime $p=p_d$ with $w_d(p)>w_f(p)$. Use one maximizing $w_d(p)$ on that finite set and put $\rho_d=1/w_d(p)$.

In the equal-support paragraph of [Bugeaud 2012, §5, equation (5.3) and p. 944](https://ems.press/content/serial-article-files/38399#page=14) the inference of a large valuation in the *first* numerator fails with the written orientation. Take the independent pair $(6,12)$ and $x=\sum_{i\ge1}6^{-32\cdot10^{i-1}}$. Let $n=32\cdot10^{i-1}$, $N=2n$, $P=6^n\sum_{j\le i}6^{-32\cdot10^{j-1}}$. Then $P\equiv1\bmod6$, the paper's $C=5$, and $h=\lfloor\log_{12}(6^{3n+4})\rfloor-1\ge n$. The tail is $<2\cdot6^{-10n}$, preserving both prefixes through $N+1$ and $h+1$ respectively. With $r=5P$ and $r'=11P12^h/6^n$, (5.3) holds and $v_2(r)=v_3(r)=0$. The true base-12 length is $n$, since its numerator before the factor 11 is $2^nP$ and is indivisible by 3. The latter true numerator has $2$-valuation $n$. Padding to $h$ would destroy the nonzero last-change residue needed in the reversal.

For coincident approximants orient so $n\log d\ge m\log f$ using the **true** lengths. In (4), $v_p(d-1)=0$. Cross-multiplying gives
$$
v_p(r_d)\ge en-mv_p(f)-v_p(f-1)
  \ge en(1-w_f(p)/w_d(p))-v_p(f-1),\qquad e=v_p(d).
$$
Thus $v_p(r_d)\ge e\sigma n$ eventually, where $\sigma=(1-w_f(p)/w_d(p))/2>0$. The case $\rho_d=1$ cannot occur for this orientation at sufficiently large $n$, because $d=p^e$ would divide $r_d$.

Let $d_j=a_{n-j}$. Fix $t>\rho_d$, $J\ge1$, $H=\lfloor t(J+2)\rfloor<n$ and $(J+2)\log d<e\sigma n\log p$. If $d_J=\cdots=d_H$, then $r_d$ is congruent modulo $d^{H+1}$ to
$$
X=a+(d-1)\sum_{i<J}d_i d^i-d_J d^J .
$$
Now $X\equiv r_d\bmod d$ and $|X|\le(d-1)d^J$, while $p^{\min(v_p(r_d),e(H+1))}\mid X$ and this divisor exceeds $d^{J+2}$. This is impossible. When $d_j\ne d_{j+1}$ for $J\le j<H$, the original mark is $k=n-j-1\in[n-H,n-J-1]$. In §3 the mark was indexed by the exponent of $d_{j-1}-d_j$, accounting for the one-position difference.

Use $N=n$ for both bases, even if the other true length exceeds $n$. Iterate $J_1=\lceil(\log n)^2\rceil$, $J_{i+1}=\lfloor t(J_i+2)\rfloor+\lceil(\log n)^2\rceil$ up to $J_i+2\le n\min(1/(2t),\sigma/(2\rho_d))$. This gives $H\le n/2$, a strict valuation margin and same-base spacing exceeding $K_d$. There are at least $\log n/\log t-O(\log\log n)$ such windows. At arbitrarily late coincidences, fix an orientation by the finite pigeonhole principle, and apply (2). Taking $t\downarrow\rho_d$ gives $\limsup W_{(b,c)}\ge1/\log\rho_d$ in that branch. Combining with the distinct case and $W_{(b,c)}\le(\log b+\log c)M_{(b,c)}$ yields
$$
\limsup M_{(b,c)}\ge\frac{1}{(\log b+\log c)\log A},
\qquad A=\max(2,\rho_b,\rho_c).
$$
For $(6,12)$ the advantaged prime in base 6 is 3 and in base 12 is 2. Their weights exceed $1/2$ by $3^2>6$ and $4^2>12$. Thus $A=2$ and $\log b+\log c=\log72$.

### 4.4 Common powers and the dependent witness

With no independent pair, choose one base and divide its prime exponent vector by the gcd of its entries. Every other vector is a positive rational multiple of the resulting primitive vector. A reduced denominator of such a multiplier divides every entry, hence equals one. The common integer defined by the primitive vector gives $d=a^s$ with $s\ge1$ for each $d$. Equal positive powers are immediate in this case.

Use $x=\sum_{j\ge1}a^{-2^{2^j}}$, with initial support $4,16,256,65536$. Increasing unbounded gaps and infinitely many ones preclude eventual periodicity. Group the greedy base-$a$ digits in consecutive blocks of $s$ from the radix point. Each block gives the corresponding digit in base $d$, even when several ones are present. The group series is canonical by its infinitely many all-zero groups. For $K=\lceil\log_d N\rceil$, at most $V=O_s(\log\log N)$ groups through $N+K-1$ are nonzero, since their source positions are at most $s(N+K)$. Each spoils at most $K$ starts $n\in[j-K,j-1]\cap[0,N-1]$ for a nonzero grouped position $j$. All other starts lie in $[0,d^{-K})$ and irrationality excludes equality at the right endpoint. Therefore $G_d(N)\le KV+Nd^{-K}\le KV+1$ and $R_d(N)\to0$ through all horizons. This proves the family converse with a single $x$.

## 5. Wave III Lean proof blueprint

Proposed file `NormalityChecker/Phase62MultiBaseLimsup.lean`. The following declarations describe the interfaces and proof order. The current task adds the blueprint only. The existing positivity theorem imports from [Phase62MultiBaseDiscrepancy.lean](../../NormalityChecker/Phase62MultiBaseDiscrepancy.lean), which fixes `normalizedGap` and `maxGap`.

1. **Types and greedy digits.** Define `MulIndependentNat b c` by absence of `b ^ m = c ^ n` for positive naturals. Use `shift` and `Irrational`. Reduce to $\{x\}\in(0,1)$ without changing shifts or irrationality. Define $F_m=\lfloor d^m x\rfloor_+$ and a zero-indexed digit $A_m=F_{m+1}-dF_m$ on that interval. Prove the two floor bounds before using natural subtraction. Define `DigitChange d x k` with $1\le k$ and $A_{k-1}\ne A_k$. Prove the first-two-digit interval for `shift d x (k-1)` and its displacement clearance. Use the adjacent fixed points or multiply the $aa$-cylinder endpoints by $d-1$.
2. **Parameterized packed mass.** Prove `radix_gap_mass_of_packed_displacements` with $0<\tau$, $1\le K$, $2\le N$, $i\in H\Rightarrow K\le i<N$ and $\tau\le\mathrm{distInt}(d^i((d-1)x))$, and $i+K\le j$ for increasing hits. The lower bound is $\min(N\tau/d^K,(N-1)/2,K|H|)$. Reuse the arc proof at `radix_gap_mass_of_packed_hits`, `SharpTranslation.interval_eq_arc_excess` and `sampleDisc_le_of`. The Phase 56 arc displacement and no-adjacent counting lemmas are private and the existing W1-C2 import uses `import all` for the proof utilities. Use the same access pattern or factor a public generic helper with a wrapper preserving the W1-C2 API. The multiplier at distance $r<K$ satisfies $d^r d\le d^K$, giving the displayed length. Move changes $k$ to $i=k-1$ and use $\tau=d^{-2}$. Require $k\ge K+1$ for this Lean packing version, satisfied by all selections below. Nonnegativity of `normalizedGap` follows from `radixDiscrepancy_mem`.
3. **Approximation data.** First define the rational approximant at an integer digit cut $m$ by $((d-1)F_m+A_m)/((d-1)d^m)$. Use its common closed $(m+1)$-digit cylinder to prove the error. Prove one-step equality on no change using $F_{m+1}=dF_m+A_m$, then induction on persistence. Define the true length with `Finset.max'` after the first change, or zero on the empty set. Prove a true-prefix numerator certificate containing $1\le n$, $r>0$, $r\bmod d\ne0$, and the exact quotient. The residue comes from $F_n\bmod d=A_{n-1}$. Arbitrarily late changes follow by taking the limit in the error estimate if the approximant persists indefinitely. For $S\ge0$, apply the integer-cut results at $\lfloor S/\log d\rfloor_+$, with exclusive left and inclusive right marked-window endpoints.
4. **Arithmetic of prime weights and valuation margin.** Use `Nat.factorization`, `Nat.factorization_mul`, `Nat.factorization_pow` and prime power divisibility bounds. Sum over the union of supports to show $\sum w_d(p)=1$ via logs of the factorization product. If both vectors agree, a common positive coordinate gives $\log d\cdot v_p(f)=\log f\cdot v_p(d)$, so exponentiation contradicts `MulIndependentNat`. A strict coordinate in each orientation follows by the equal sums. To obtain exactly Astra's constant take the maximum positive advantage-set weight before inversion, maximizing $w_d$, with a witness prime for each orientation. Orient each equality by the true marked lengths. Cross-multiply the positive denominators in naturals, apply `Nat.factorization` to both sides and subtract the fixed $v_p(f-1)$ over $\mathbb R$. Extract the eventual bound $e\sigma n$. If $w_d(p)=1$, all other prime exponents vanish and the large valuation contradicts $d\nmid r_d$.
5. **One window in each branch.** For distinct approximants, a fraction separation lemma can follow the private `fraction_separation` proof in W1-C2 by the nonzero integral cross-product. Use (3) at both cuts for the doubling alternative. For coincident approximants, use the last digit $A_{n-1}$, then the reversed finite array $d_j=A_{n-1-j}$ for $j<n$. Compute the short signed residue $X=a+(d-1)(F_n\bmod d^J)-d_Jd^J$ in $\mathbb Z$. Prove `Int.ModEq` modulo $d^{H+1}$ by the finite geometric identity under a constant reversed run. Reduce modulo $d$ for nonzero and modulo $p^{\min(v_p(r),e(H+1))}$ for divisibility. Prove $|X|\le(d-1)d^J$ and compare with the divisor using the strict floor bound $t(J+2)<H+1$. Reflect using `omega` on $J\le j<H<n$. Keep `k=n-j-1` here.
6. **Geometric selection and sharp asymptotics.** A usable formal route avoids log-log asymptotic error tracking. Fix $0<\beta<1$, $0<\epsilon<1$ and use $K_d=\lfloor\beta\log N/\log d\rfloor_+$. By `Real.rpow`, $Nd^{-K_d-2}\ge N^{1-\beta}/d^2$ and $K_d\log d/\log N\to\beta$. Start windows at $N^\epsilon q^i$ with fixed $q>2$ in the forward branch. The gap to the next lower endpoint is at least $(q-2)N^\epsilon-L_*$, which eventually exceeds any fixed multiple of $\log N$. In reverse take $J_i=\lceil N^\epsilon q^i\rceil$ with $q>t>\rho_d$. The gap to the next $J_i$ is at least $(q-t)N^\epsilon-3t$. In each branch choose a fixed small $\gamma>0$ such that $N^\epsilon q^i\le\gamma N$ guarantees the entire window stays within the allowed common horizon, with rounding absorbed for large $N$. Use indices below $L_N=\lfloor\log(\gamma N^{1-\epsilon})/\log q\rfloor_+$. Then $L_N/\log N\to(1-\epsilon)/\log q$. Choose one witness per index, split by radix tag before forming hit `Finset`s, and obtain the exact sum $L_N$ by injectivity within each radix. For $N$ large, both cutoff terms dominate $K_dL_N$. The weighted gap bound approaches $\beta(1-\epsilon)/\log q$. Send $\beta\uparrow1,\epsilon\downarrow0$ and $q\downarrow2$ in forward, or $q\downarrow\rho_d$ by choosing $t\in(\rho_d,q)$ in reverse. `Real.tendsto_log_atTop`, positive powers dominating logarithms, and the floor squeeze suffice for this route.
7. **Cofinality and family theorem.** Split by eventual distinctness at real cuts, or arbitrarily large equality scales. In reverse extract one cofinal orientation and use $N=n\to\infty$, without needing strictly increasing chosen lengths. State the weighted pair conclusion first through `∀ c < bound, ∃ᶠ N in atTop, c ≤ W N`. Provide a local bridge to `Filter.limsup (fun N => (W N : EReal)) atTop`, using the same extended-real convention as the checked liminf theorem. Transfer through $W\le(\log b+\log c)M$, and use `Finset.le_sup'` for tuples containing the pair. This proves the desired positive direction, including for unbounded sequences.
8. **Common-power converse and assembly.** From universal pairwise dependence, reduce the factorization vector of one member by the gcd on its nonempty prime support. For another member the equality of positive powers identifies its vector as proportional, and the reduced denominator divides every primitive coordinate. Build the common radix by a finite prime-power product. For the sparse real define the absolutely convergent series with one at support $2^{2^{j+1}}$ for $j\in\mathbb N$. A Lean-friendly irrationality proof uses rational separation. A putative denominator $q$ would give $|x-q_j|\ge 1/(q a^{h_j})$ for each distinct partial sum, contradicted by $0<x-q_j<2a^{-h_{j+1}}$ and $h_{j+1}-h_j\to\infty$. For base $a^s$, prove that no support in $[sn+1,s(n+K)]$ implies the shifted fractional part is $< (a^s)^{-K}$ by splitting the series at both endpoints. An $a=2$ geometric bound gives a weak inequality at first, and irrationality or an omitted tail digit gives strictness. This avoids developing an independent radix expansion API. Associate each occupied support group with at most $K$ bad starts, use the fixed interval in the discrepancy definition, and squeeze as in §4.4. Assemble `exists_irrational_tendsto_maxGap_zero_iff_common_powers` and `some_mulIndependent_iff_all_irrational_limsup_maxGap_pos`, with the weighted and explicit pair bounds as public declarations. The existing collective-gcd iff supplies the other elementary tier. On Hail run the target build, `leanchecker`, and a public declaration axiom audit before plugging the new statements into the theorem index.

## 6. Public metadata and distinction

**External input for provenance.** On 2026-12-12, DataCite identified both records as preprints by Irina Yaroshevskaya. *Digit Changes in Several Coprime Bases: Above and at the Critical Ratio* has DOI `10.13140/rg.2.2.14607.21924` and OpenAlex dates it 2026-12-03, with no PDF or abstract listed, and `referenced_works: []`. *Digit Changes at the Critical Ratio* has DOI `10.13140/rg.2.2.35110.15686`, registered 2026-12-11 UTC. Its DOI lookup in OpenAlex returned 404. The ResearchGate landing pages returned 403 through the DOI redirects, and DataCite supplied no descriptions. [DataCite first record](https://api.datacite.org/dois/10.13140/rg.2.2.14607.21924) · [OpenAlex first record](https://openalex.org/W7242512896) · [DataCite second record](https://api.datacite.org/dois/10.13140/rg.2.2.35110.15686)

The exact theorem comparison therefore remains bounded by [Neon's report on the public abstracts](r1-c1-multibase-limsup-review-neon.md#3-primary-text-priority-audit-bugeaud-2012-and-related-literature). It reports pairwise-coprime bare-change bounds on every sufficiently late $(Y,RY]$ with $R>s/(s-1)$ for $s$ bases in the first preprint, and critical-ratio and some non-pairwise-coprime extensions in the second. Those claims warrant priority credit for the apparent bare-count overlap. A large bare count alone cannot imply extreme discrepancy divergence, by §2.2.

The Phase 62 suite concerns the exact normalized extreme interval discrepancy. The **Kernel-verified** positive liminf equivalence uses collective gcd one. The **Paper proof** of the positive limsup equivalence gives the explicit pair constant, reflected orientation repair and dependent all-horizon converse. The **Paper proof** of uniform cluster-to-discrepancy divergence and its universal rate obstruction uses the stated **External input**. The merely setwise condition includes $(6,10,15)$. The non-coprime peak theorem and simultaneous collapse include $(6,12)$. The shared-prime trough gauge is an elementary **Paper proof**. Public metadata confirms the preprint identities. Full-text comparison and global priority remain open.

## 7. Finite certificate and receipt

[Exact checker](../../scripts/phase62_w2_ex_multibase_c_sol.py). Five terminating or certified tail-interval fixtures check both true-scale orientations and 186 reflected windows at $t=2$. The checker also covers 625 ordered samples of four fifth-grid points, all 1,360 unequal digit cylinders in bases 2 through 16, and 72 orbit-width packing checks for fixed rational inputs. Eighteen base/interval fixtures test simultaneous bursts and stable digit prefixes for $(6,12),(6,15),(10,15)$. Thirty-six dependent fixtures check grouped supports and the spoiled-start bound. These are bounded arithmetic checks for the specified assertions. The Subspace Theorem, uniform thresholds and infinite constructions are established by the paper arguments.

Executed at HEAD `6663f54f8de77da456fd3286c0196fef18a9fc7b` on Windows AMD64 with CPython 3.13.13. The embedded AST scan rejects floating and complex literals, inexact division, dynamic evaluation and `assert`. Checks raise explicit exceptions in both optimization modes. Both commands exited 0 with empty stderr and exactly the same 202 stdout bytes, ending in `PASS 7886 checks`.

~~~powershell
python -I -B scripts/phase62_w2_ex_multibase_c_sol.py
python -I -B -O scripts/phase62_w2_ex_multibase_c_sol.py
~~~

| Item | SHA-256 |
|---|---|
| Script, 10,953 bytes | `e42da6947e781f03fc644929dd7a1e153c089ccdb46fb12c1203da091fcd669d` |
| Stdout, both modes | `8f3287a680b8e22126b52bb2089c085e496e877dbcdc43a9802495e5d18e503d` |
| Stderr, both modes | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Note with this one digest replaced by 64 ASCII zeros | `2a0afa5c6376b4eaa83196fcb4738ece3b97949c5a4840cb456c3473433c102d` |

Both scoped files use UTF-8, have a final LF, and contain zero CR bytes and no BOM. The final reply gives the raw note digest.
