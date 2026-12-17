# Phase 62 Wave II · Which ternary checkpoints can be omitted?

**Open.** Individual recurrence of ternary 1 remains open for $\varphi,\sqrt5,\sqrt2,\sqrt8$. The first part of this exchange separates two ways of losing information. A single missed checkpoint can permit a different continuation of a genuine prefix even though the candidate must still be a triadic translate. Sufficiently sparse checks can admit an entirely different real.

**Paper proof (with External input).** For any one of the four roots, fix $C>1$. For all sufficiently large $\ell$, among cuts $\ell\le i\le C\ell$ the genuine old-square bins at resolution $3^{-\ell}$ have distinct unordered pair sums, including diagonal pairs. Restrict to cuts just after 2 and they also have distinct unordered pair products. The separation holds even at any fixed positive fraction of that precision. In particular four long, aligned outer words with equal column sums in pairs are excluded, even when all four are different. Both separations on post-2 cuts persist after stripping all primes of $6\Delta$ from each norm. This is an unconditional, ineffective restriction on one coordinate. Section 4 proves a bounded-degree generalization with moving coefficients, using a classical theorem as **External input**.

**Paper proof** with a **Finite certificate** for a small graph. After any genuine prefix one can instead keep only outer trits, bound both run lengths eventually, pass both rounded tests at infinitely many selected checkpoints, fill *every* old-square residue bin and still insert those forbidden four-word patterns at arbitrarily large scales. For $\varphi$ one may simultaneously pass all eligible late Phase 61 positive-exit rotations, testing every deficit infinitely often. The construction keeps the formal discriminant and loses the genuine floor bracket.

[W1-A1, §§1–3](w1-a1-ternary-shallow-sol.md) · [W1-A2, §§1–4](w1-a2-ternary-complexity-astra.md) · [W1-H, ternary packet](w1-hail-engine-sol.md#ternary-shallow-runs-and-near-doubling) · [Standalone checker](../../scripts/phase62_w2_ex_ternary_a_astra.py)

## 1. Normalization and the audit of the lock

Use A2's sign $x^2+bx=c$, $\Delta=b^2+4c$ and $\lambda=\sqrt\Delta=2x+b$. The last column is the precision used in the sparse construction. The $\sqrt2$ row uses the one-sided improvement proved below.

| Root | $b$ | $c$ | $\Delta$ | primes of $6\Delta$ | $L$ | $K$ |
|---|---:|---:|---:|---|---:|---:|
| $\varphi$ | −1 | 1 | 5 | 2, 3, 5 | $9/4$ | 4 |
| $\sqrt5$ | 0 | 5 | 20 | 2, 3, 5 | $9/2$ | 5 |
| $\sqrt2$ | 0 | 2 | 8 | 2, 3 | 3 | 4 |
| $\sqrt8$ | 0 | 8 | 32 | 2, 3 | 6 | 5 |

**Paper proof.** For a trial $y$ in the integer cell of $x$, write $Q_i=3^i$, $P_i=\lfloor Q_i y\rfloor$, $u_i=Q_i y-P_i$, $d_i=P_i-3P_{i-1}$ for $i\ge1$, and
$$
 B_i=2P_i+bQ_i,\qquad F_i=cQ_i^2-bP_iQ_i-P_i^2,\qquad B_i^2+4F_i=\Delta Q_i^2.
$$
At any anchor $M$, $h=3^{i-M}$, $v=P_i-hP_M$,
$$
 F_i=h^2 F_M-hB_M v-v^2,\qquad 2v+hB_M=B_i.
$$
For $i>M$ just after 2, $v\equiv P_i\equiv2\bmod3$. This is the primitive label even if the last zero run is truncated. For $y=x$ the shifted polynomial is $t^2+B_Mt-F_M$, and $0<F_i<B_i+1$ characterizes the true floor in the row's integer cell. In particular
$$
 Z_i=\big((T_i\bmod8)-S_i\big)\bmod8=(F_i/Q_i)\bmod8,\qquad
 Z_i(x)=\lambda u_i(x)-u_i(x)^2/Q_i.
 \tag{1}
$$
Here the remainders lie in $[0,8)$, $T_i$ is A2's initialized carry and $S_i$ is its old square. Indeed $T_0=F_0$, $T_i=3T_{i-1}-B_0d_i-\sum_{j=1}^{i-1}d_jd_{i-j}$ and $S_i=\sum_{1\le j,k\le i,\ j+k>i}d_jd_k\,3^{i-j-k}$. Splitting the square gives $T_i-S_i=F_i/Q_i$. Thus the first equality with the norm residue applies to every path, while the rightmost formula for $x$ has **no wrap** since $0<F_i/Q_i<6$.

For $m\ge1$ put $n=2m$, $i=m,m+1$, $A=3^{2i-n}$, $w=P_n-3^{n-i}P_i$, $r=P_i^2\bmod A$, $a_i=\lfloor 3^K u_i\rfloor/3^K$. A1's two tests at a checkpoint $d_{m+1}=2$ are
$$
 \left\|\lambda(w+a_n)+(r-a_i^2)/A\right\|<L3^{-K}. \tag{2}
$$
The norm here is distance to $\mathbb Z$. With exact phases in place of the $a$'s, the argument modulo 1 is
$$
 R_i\equiv Q_n(be-e^2)+2e\,3^{n-i}P_i,\qquad e=y-x.
$$
Expand using $w+u_n=3^{n-i}u_i$. Each rounding correction is in $(-\lambda3^{-K},2\cdot3^{-K}/A)$, and the terminal correction cancels in the difference. Thus $R_{m+1}-R_m\equiv4\cdot3^{m-1}e$, giving A1's bound on the signed nearest remainder.

**Audit verdict for A1's rigidity implication — proved as written.** Let $m_j$ be the *retained* increasing checkpoints, $g_j=m_{j+1}-m_j$, $s_j$ the signed remainder of $4\cdot3^{m_j-1}e$ and $\epsilon_j=(2L+2)3^{-K_j}$. Use the row precisions or larger. Then
$$
 |s_j|<\epsilon_j,\qquad J_j=3^{g_j}s_j-s_{j+1}\in\mathbb Z,\qquad
 |J_j|<3^{g_j}\epsilon_j+\epsilon_{j+1}. \tag{3}
$$
Whenever that last upper bound is at most 1 the jump vanishes. If all jumps from $j_0$ on vanish, boundedness forces $s_{j_0}=0$. Thus $e=a/(4\cdot3^{m_{j_0}-1})$. For large retained $m$ the exact $R_m$ has denominator dividing 16. If $4\nmid a$ its quadratic term has a strictly larger reduced power of 2 in the denominator than either linear term, so $R_m$ is nonintegral. This contradicts $2L3^{-K}<1/16$ whenever $32L<3^K$.

For $\sqrt2$ at $K=4$ and $a$ twice an odd number the residual distance is $1/4$. For odd $a$, $16R_m\equiv-1\bmod8$ since $b=0$, $3^{2t}\equiv1\bmod8$ and the other term contributes a multiple of 8. The only close possibility is $-1/16\bmod1$. The rounding can move that value upward by less than $2/81$, and $(L+2)/81<1/16$. This also contradicts (2). Thus $4\mid a$ throughout. Conversely, a triadic translate has zero jumps and passes (2) eventually by the exact formula. All four displayed precisions suffice for gaps at most two since $10(2L+2)<3^K$.

Consequently for an infinite retained set passing (2), **nontriadic error is equivalent to infinitely many nonzero jumps**. Each requires $3^{g_j}\epsilon_j+\epsilon_{j+1}>1$. This gives the following precise cases.

* Deleting any finite set from a schedule with eventual no-wrap preserves triadic rigidity. The resulting translate agrees with $x$ after cut $m_{j_0}-1$. Agreement of floors through *that* cut already gives $e=0$. A genuine anchor only before an exceptional jump may lose uniqueness. Starting later resets the guaranteed depth. If the shifted problem uses the original root, keep both $B_M,F_M$ and the absolute exponents in (1)–(2).
* With original gaps bounded by $H$, one interior omission can merge two gaps into one of length up to $2H$. Using the precision for $2H$ across the bridge suffices. With arbitrary gaps, even infinitely many omissions, $K_j=\max(5,g_j+3)$ at each retained checkpoint suffices, since $14/27+14/243<1$. This needs only the next retained gap. At fixed precision the jump criterion is necessary for escape, and an oversized gap by itself proves no escape. We do not settle fixed precision with **every** 2 tested and unbounded actual zero runs.
* On any finite no-wrap component $m_a,\ldots,m_b$ one gets $|e-t/(4\cdot3^{m_a-1})|<\epsilon_b/(4\cdot3^{m_b-1})$ for some integer $t$. This is the local form of A1's count. Its $2\cdot2^{N-j_*}$ estimate uses the component from the fixed cylinder to at least $j_*=\lfloor(N-K)/2\rfloor-H+1$. Across an uncontrolled gap one cannot silently propagate the old center.

### Two concrete failures of stronger conclusions

**Finite certificate.** For $\varphi$ take $m=14483$, $K=4$, and $y=x+3^{-(m+3)}$. Positions $m+1$ through $m+5$ change from `20102` to `20202`. The tests at $m,m+2,m+4$ return respectively both true, both false, both true. At every $m'\ge m+4$ the error is cleared in the exact formula, so all subsequent tests pass. Here $s_0=4/81$ and the next retained remainder is zero, giving $J_0=4$. The candidate agrees with $x$ through the first checkpoint trit, yet omitting **one** interior checkpoint loses equality. Subsequent genuine trits include 1. This example concerns the anchor, with no assumption of infinite avoidance.

**Finite certificate.** For $\sqrt8$ anchor $P_7=6185$ and use $K=5$. Enumerate all 16-trit outer suffixes with no `00` in the first four trits. This is the bounded-gap condition only through trit 11, including the truncated run. Of $8\cdot 2^{12}=32768$ suffixes, first failures at checkpoints $6,7,8,9$ number $32320,416,0,30$. The two survivors at horizon 23 are `2022002022020220` and `2022022200000200`. Both keep the genuine prefix through 11, replace a 1 at 12 and can continue without 1 forever, for instance by repeating `02`. All eight two-trit outer extensions fail at checkpoint 10, which reads through 25. The later run cap is unnecessary for this rejection.

## 2. One infinite path with sparse double passes

**Paper proof** using the **Finite certificate** below. Fix a row and any genuine prefix through $M$. The following stages produce one greedy $y<x$ with that prefix. Start with enough zeros that even the upper endpoint of the new cylinder lies below $x$, and then write 22. Use only outer digits henceforth.

A safe string avoids the three A2 markers 00202, 002002 and 0020002. For $\varphi$ these are exactly the late positive sources in the phase model $1/6<\lambda u_i-u_i^2/Q_i<5/24$ on an outer tail [by A2, §3](w1-a2-ternary-complexity-astra.md#3-positive-exits-and-a-single-path-with-exponential-complexity). A string ending in 22 has no unfinished marker. Appending 000022 to a safe string preserves safety since a pending 002 requires another 2 after one to three zeros. Use freely chosen blocks 02022 and 02222, whose integers differ by 18. Arbitrarily long pads can consist of these blocks followed by at most four extra twos. This keeps both run lengths bounded after the initial prefix when the bounded pieces below are separated by long pads.

**Targeting a phase.** For irrational $\alpha$ the finite sums $\alpha\sum_{k<R}e_k243^k$ with $e_k\in\{0,1\}$ give arbitrarily fine nets modulo 1 as $R$ increases, uniformly under translation. Here is the one-dimensional A2 proof. Averaging over the bits, the absolute Fourier coefficient at any fixed nonzero integer $h$ is $\prod_{k<R}|\cos(\pi h\alpha243^k)|$. A nonzero limiting product forces $\|h\alpha243^k\|\to0$, so eventually the signed remainders multiply exactly by 243, impossible for an irrational. For a prescribed small radius, translate $((1+\cos(2\pi t))/2)^J$ to the target. Its mean $\binom{2J}J/4^J\ge1/(2J+1)$ exceeds its maximum outside that radius for fixed large $J$. The finitely many Fourier coefficients give convergence of the averages to this mean uniformly in the translate. This proves the net claim.

**Choosing a checkpoint.** At $m$ prescribe $d_m=d\in\{0,2\}$, $d_{m+1}=2$ and the next $K$ trits $W$, keeping the string $d\,2\,W$ safe. Put $q=3^K$, $t=[W]_3/q$ and $a=[2\,W_1\ldots W_{K-1}]_3/q$. The difference of the two *rounded* arguments in (2) is exactly
$$
 c(d,W)-2\lambda3^{m-1},\qquad
 c(d,W)=a^2+\big(((3d+2)^2\bmod9)-t^2\big)/9.
 \tag{4}
$$
The term $2\lambda3^{m-1}$ is independent of the bridge and the endpoint. Cover a closed cell $[i,i+1]/81$ if it lies strictly within distance $2L/q$ of one $c(d,W)$ modulo 1, using a common integer lift on the entire cell.

**Finite certificate.** The checker scans all $d,W$ and all 81 cells by exact fractions. The directed edges from $i$ go to $(3i+j)\bmod81$ for $j=0,1,2$. On the uncovered vertices remove vertices having no incoming or no outgoing edge until stable.

| Row | Safe choices | Covered cells | Remaining vertices |
|---|---:|---:|---|
| $\varphi$ | 32 | 60 | 10, 30, 37, 39, 40 |
| $\sqrt5$ | 62 | 54 | 10, 30, 37, 39, 40 |
| $\sqrt2$ | 32 | 69 | none |
| $\sqrt8$ | 62 | 60 | 10, 30, 37, 39, 40 |

In the nonempty cases the remaining edges are $40\to40$, $40\to39\to37\to30$ and $30\leftrightarrow10$. For a direct check, the uncovered indices for $\sqrt5$ are the integer intervals $[5,11],[29,41],[59,65]$. They contain the uncovered indices of every row.

**Paper proof.** An infinite walk avoiding the cover would eventually be in this remaining graph. Removal of sources can affect only an initial segment of an infinite walk, and removal of sinks cannot end its infinite tail. Every remaining walk is eventually periodic. The visited cell index determines the leading trit. Thus the orbit of the irrational $2\lambda$ under multiplication by 3 modulo 1 visits covered cells at arbitrarily late $m$. These are visits of an auxiliary phase, with no claim of a positive frequency.

Pick such an $m$ well beyond the finished prefix. Place the local string of (4) and follow it by 000022. The sets of admissible values for the first rounded argument and for that argument plus (4) overlap in an open arc. A uniform positive lower bound for the length of the overlap follows from strict containment of finitely many closed cells, taking one covering choice per cell. Put $R$ free blocks immediately before cut $2m$ and fix the following $K$ trits, for instance from 02022. Changing the blocks translates **both** arguments by
$$
 18\lambda\sum_{k<R}e_k243^k.
$$
The net claim first fixes a sufficient $R$, independently of $m$. Take $m$ large enough to fit it. The two tests now pass, permanently. All choices are finite searches with exact comparisons, and the chosen checkpoints can be arbitrarily far apart.

**Positive stages for $\varphi$.** Interleave stages with two sources $m,n=2m-d$ for successive $d$ in the finite lists $(0,\ldots,j)$ for $j=0,1,\ldots$. Choose $m$ more than twice the previous source and large compared with $d$. At both cuts insert 0020222 after a pad ending in 22. Exactly the intended markers are created. There are no other eligible late pairs. With $A=3^d$, $w=P_n-3^{n-m}P_m$, $r=P_m^2\bmod A$, require
$$
 19/24<\{\lambda w+r/A\}<5/6+1/(100A).
$$
Choose $R$ free blocks immediately before $n$ to target, for example, the open subinterval $(4/5,13/16)$, by the same net. At $d=0$ one may also impose $\lfloor\lambda w\rfloor+1\equiv F_m\bmod R_0$ for any prescribed integer $R_0\ge1$ at that stage. Target $F_m-1+(4/5,13/16)$ modulo $R_0$, using $18\lambda/R_0$ for the net. Choose the net length before the stage positions. This proves the rotation and optional congruence assertions. An **integer equality** at infinitely many exact doublings would be impossible here because $w<3^m$ while $F_m/3^{2m}\to c-by-y^2>0$.

**Old-square stages.** At a separate cut $i$ target any open interval modulo 8 for $F_i/Q_i$. The same change of final blocks changes $P_i$ by $s=18\sum e_k243^k$, and changes the normalized norm exactly by
$$
 -(2P_i/Q_i+b)s-s^2/Q_i.
$$
Extend the current prefix provisionally by an irrational $y_0$ made of safe blocks, for example using the second block only at square indices. Its block sequence is not eventually periodic, hence neither is its digit sequence. Take the net for $-18(2y_0+b)/8$ with mesh well inside one sixth of the target length after dividing by 8. Its maximum displacement $S=\max s$ is finite. Retain enough provisional blocks that $2S|P_i/Q_i-y_0|$ is smaller than one sixth of the unscaled length for the baseline prefix. Choose $i$ sufficiently large for $S^2/Q_i$ to satisfy the same bound. The translated net reaches the interval, using its midpoint as target. No subsequent decision changes $F_i$. Enumerating all ternary bin interiors with arbitrarily late repetitions gives
$$
 H_\ell(y)=\#\{\lfloor3^\ell Z_i(y)\rfloor:i\ge\max(M,\ell)\}=8\cdot3^\ell
$$
for every $\ell\ge1$. This uses A2's *formal* residue definition including all earlier columns. It says nothing about the frequencies of the visits.

**Word stages.** Insert the list of all binary block strings of length $k$ as $k$ grows, giving at least $2^{\lfloor\ell/5\rfloor}$ distinct $\ell$-factors by right extension. Also take arbitrarily large $\ell=5k$ beyond the completed prefix, pad to cut $\ell$, then place four consecutive $\ell$-trit words starting after cuts $\ell,2\ell,3\ell,4\ell$. In each of the $k$ block columns choose any four bits with the first two summing to the last two. The resulting digit columns have that same pair-sum equality since the two blocks differ in a single trit. There are $6^k$ choices. Four distinct lanes are possible, for example with bit columns $(1,0,1,0)$ and $(1,0,0,1)$ among them. The preceding trit at each cut is 2. These patterns will contradict §3 on any genuine orbit. All stages can be interleaved on one path. To ensure infinitely many failures even at the very same row precisions, insert additional stages with the first argument of (2) targeted near $1/2$ instead of the intersection. This uses exactly the same net. The resulting $y$ is outside the triadic coset by §1. All the **retained** gaps can tend to infinity while the actual zero gaps stay bounded.

## 3. A restriction on genuine shallow itineraries

**Paper proof (with External input).** Fix a row, $C>1$ and $0<\tau\le1$. For $\ell\le i\le C\ell$ let
$$
 I_i=\lfloor3^\ell Z_i(x)\rfloor,\qquad z_i=3^{-\ell}I_i,\qquad
 |z_i-\lambda u_i(x)|< 2\cdot3^{-\ell}.
 \tag{5}
$$
The conclusions concern *all* sufficiently large $\ell$. No digit omission is assumed.

1. Any two different subsets of at most $h$ of the cuts, $h$ fixed, give sums of $z_i$ differing by more than $3^{-\tau\ell}$. The same holds permitting multiplicity at most two per cut. In particular the bin integers $I_i$ have distinct unordered pair sums, including repeated indices.
2. On cuts $i$ with $d_i=2$, different multisets of at most $h$ cuts give products of $z_i$ differing by more than $3^{-\tau\ell}$, with **no** multiplicity restriction other than $h$. This includes products of two bin integers after rescaling. Cuts just after a zero need care since $u_i=3u_{i-1}$ there.
3. There cannot be four distinct starts in this range at which the next $\ell$-trit words $W_j$ satisfy $[W_1]_3+[W_2]_3=[W_3]_3+[W_4]_3$. The equality would put the two sums of phases within $2\cdot3^{-\ell}$, violating part 1 with $\tau=1/2$ by (5). This includes the column-balanced words of §2, even with no repeated word, no positive source inside the words and no long constant run.

Here and in part 2, the separation for products concerns normalized values. The empty product is 1. The same conclusions hold with $Z_i(x)$ or $\lambda u_i(x)$ in place of $z_i$, by reducing the exponent in the invoked estimate, for example from $\tau$ to $\tau/2$.

**General form.** Suppose along some sequence $\ell\to\infty$ a fixed number of distinct cuts $i_j\in[\ell,C\ell]$ is given. Pass to a subsequence with all $i_j/\ell$ convergent and the ordering fixed. Group indices with equal limiting ratio and call the least cut in each group $r_g$. Within a group write
$$
 h_j=i_j-r_g=o(\ell),\qquad w_j=P_{i_j}-3^{h_j}P_{r_g},\qquad
 u_{i_j}=3^{h_j}u_{r_g}-w_j.
$$
For any polynomials $G_\ell$ of bounded degree in the listed variables with integer coefficients of magnitude at most $3^{o(\ell)}$, a bound
$$
 |G_\ell(z_{i_1},\ldots,z_{i_s})|\le3^{-\tau\ell}
 \tag{6}
$$
forces, eventually on this subsequence, the **polynomial identity in independent indeterminates $U_g$**
$$
 G_\ell\left(\left(\lambda(3^{h_j}U_{g(j)}-w_j)\right)_{j=1}^s\right)\equiv0.
 \tag{7}
$$
For separated limiting ratios (7) means $G_\ell$ itself vanishes identically. At nearby cuts (7) retains precisely the intervening digit words. For example $u_{i+1}=3u_i$ after a zero is a genuine degeneracy. The hypothesis of bounded degree also keeps the number of coefficients fixed.

To prove the assertions from this form, take any putative infinite sequence of violations, fix the multiplicity patterns and extract the indicated subsequence. For sums the coefficient of $U_g$ in the difference is $\lambda\sum_{j\in g}c_j3^{h_j}$, with $|c_j|\le2$. Its first nonzero term after dividing out the smallest power of 3 cannot cancel modulo 3. For products the factors involving $U_g$ have zeros $w_j/3^{h_j}$. They are distinct within a group of post-2 cuts. At its least cut the zero is 0, and at each later cut the strictly positive numerator ends in 2 and the reduced denominator is exactly $3^{h_j}$. Equality of products as polynomials forces the same multiplicity of every factor, by fixing all other variables away from their finitely many zeros. This proves parts 1 and 2. It also explains the use of **primitive** shifted labels. Consecutive zeros would repeat a factor up to scale.

**Removing the discriminant primes.** At post-2 cuts let $t_i$ be the largest divisor of $F_i$ supported on primes of $6\Delta$. Both conclusions 1 and 2 still hold there with
$$
 z_i^*=3^{-\ell}\left\lfloor3^\ell F_i/(Q_i t_i)\right\rfloor.
$$
Indeed the respective possibilities for $t_i$ are contained in $\{1,5\}$, $\{1,4,5,20\}$, $\{1,2\}$ and $\{1,4,8\}$ in table order. The factor 3 is absent since $F_i\equiv2\bmod3$. For $\varphi$ the norm is odd, and for the three square roots reduce $cQ_i^2-P_i^2$ modulo 8 or 16. The factor 5 is handled in §5. In particular $z_i^*$ differs from $\lambda u_i/t_i$ by less than $2\cdot3^{-\ell}$. Pass to fixed $t_i$ values for the finitely many slots. Clear the bounded denominators in a putative collision and use (6)–(7) on $z_i$, reducing the exponent to $\tau/2$ to absorb the errors. For sums the lowest nonzero term of $\sum c_j3^{h_j}/t_{i_j}$ is still a unit modulo 3 after removing its power of 3 and clearing denominators. For products the affine factors have exactly the same zeros. Thus the smaller support on the Pell pair offers no exception to either restriction.

**Proof of (6) ⇒ (7).** By (5) and bounded degree, replacing the $z_i$ by $\lambda u_i$ costs $3^{-\ell+o(\ell)}$. After substitution in (7) every coefficient has the form $a+\lambda b$ with $a,b\in\mathbb Z$ of magnitude at most $3^{o(\ell)}$. This follows from $0\le w_j<3^{h_j}$, fixed degree and $\lambda^2=\Delta$. If (7) fails infinitely often, these nonzero polynomials would be exponentially small at the genuine phases of the group minima, which have distinct positive limiting ratios. Section 4 rules this out, for instance with exponent $\tau/2$.

## 4. Why an exponentially small polynomial forces an identity

**External input.** Schlickewei's $p$-adic Subspace Theorem in [J.-H. Evertse, *The p-adic Subspace Theorem*, May 2011, Theorem 1.1, (1.1)](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1), equal numbers of forms and variables. At each of $\infty,3$ use a basis of linear forms in $N\ge2$ variables, algebraic at infinity and rational at 3, with $|3|_3=1/3$. Primitive integer vectors of height $H$ (maximum absolute coordinate) with the product of absolute values at most $H^{-\delta}$, $\delta>0$ fixed, lie in finitely many proper rational subspaces. The notes state this result and illustrate the equal-number case with prime powers. No effective last exception is available here.

**Paper proof (with External input).** The following argument adapts the [Phase 60 three-variable weight and conjugation argument, §2](../phase60/w2-ex-ternary-cd-sol.md#2-nonvanishing-on-the-three-variable-lifts). The extra issues are several independent phases, multiplicative relations among their powers of 3, and varying small coefficients. No independence of the powers of 3 or of the small coefficients is assumed.

Let $r_1,\ldots,r_t$ be cuts with $r_j/\ell\to\theta_j$, the $\theta_j$ positive and distinct. Fix a degree bound $d$. We claim that a nonzero polynomial of degree at most $d$ in the $t$ phases, with coefficients $a+\lambda b$ as above, cannot have absolute value $\le3^{-\delta\ell}$ along an infinite sequence for fixed $\delta>0$. Assume a contrary sequence. Introduce variables $X_j,Y_j$ evaluated at $P_{r_j},3^{r_j}$ and a fixed finite list $V$ evaluated at the integers $a,b$ for every monomial of degree at most $d$, including any zeros. Set $E_j=X_j-xY_j$ so its value is $-u_{r_j}$. The offending evaluation is now a **fixed** polynomial
$$
 D(E,V)=\sum_{|\nu|\le d}(V_{\nu,0}+\lambda V_{\nu,1})(-E)^\nu
$$
with small values. Use the full rational vector space $\mathcal R$ of polynomials of total degree at most $d+1$ in $X,Y,V$. On an infinite subsequence minimize the dimension of the rational span of the evaluation vectors in the monomial basis. Let $\mathcal K$ be the common kernel, the rational polynomials in $\mathcal R$ vanishing at all those points. No further infinite subsequence acquires a new independent rational relation. In particular the quotient has dimension at least two, since $1,Y_1$ are independent there. Scalar extension of the kernel is the common kernel over $\mathbb Q(\lambda)$ as well, by rationality of the evaluation matrix.

Give $E,V$ weight zero and $Y_j$ weight $\theta_j$. At infinity the monomials $E^\alpha Y^\beta V^\gamma$ have magnitude at most $3^{\ell(\theta\cdot\beta+o(1))}$. At 3 the rational monomials $X^\alpha Y^\beta V^\gamma$ have absolute value at most $3^{-\ell(\theta\cdot\beta+o(1))}$. The two whole-space weight sums are identical. At 3 the filtration by **minimum** weight is unchanged under $X_j=E_j+xY_j$, since the extra term always raises weight. This last comparison is formal over $\mathbb Q(\lambda)$, with no need to evaluate $x$ at 3.

Eliminate $\mathcal K$ using highest-weight pivots at infinity and lowest-weight pivots at 3. Denote by $D_*$ the first sum of deleted weights minus the second. It is nonnegative. Indeed at each threshold $a$ between successive grades the difference of the numbers of deleted weights above $a$ equals
$$
 \dim\mathcal K-\dim(\mathcal K\cap\mathcal R_{\le a})
                   -\dim(\mathcal K\cap\mathcal R_{>a})\ge0,
$$
where these spaces are taken in the common $E,Y,V$ grading over $\mathbb Q(\lambda)$. The first pivot count above $a$ is the projection rank onto the upper grades, the second is the dimension supported entirely there. Summing with the positive gaps between grades proves the inequality. Equality means exactly that $\mathcal K$ splits into its weight grades. This handles all coincidences among sums of the $\theta_j$.

In the quotient evaluate a fixed rational basis represented by integer polynomials including 1. This gives a primitive vector of height at most $3^{O(\ell)}$. The complementary monomials at the two places form bases of linear forms on it, with the required coefficients. Their combined product is at most $3^{-\ell D_*+o(\ell)}$. If $D_*>0$, the external theorem gives a new rational relation on an infinite subsequence, contradicting minimality. Hence $\mathcal K$ is graded.

Write $\sigma$ for conjugation in $\mathbb Q(\lambda)$, $\gamma=\sigma(x)-x\ne0$. In $E,Y,V$ coordinates, conjugating the coefficients of the extended kernel translates it by $E_j\mapsto E_j+\gamma Y_j$, since the kernel was rational in $X,Y,V$. The conjugated space is graded too. Every homogeneous member of the original space is the lowest-grade component of its translate, so lies in the conjugated space. Equality follows by dimension. Thus the translation preserves the kernel. Iterate it and interpolate in the integer iteration count to obtain invariance under $\sum_j Y_j\partial_{E_j}$. On a homogeneous member the individual terms raise weights by the distinct $\theta_j$. Gradedness separates them, so each $Y_j\partial_{E_j}$ preserves the kernel.

Now $D(E,V)$ cannot be in the extended kernel. If it were, take a coefficient of maximal $E$-degree that is nonzero at some point of the subsequence, discarding the terms whose coefficients vanish everywhere on it. Such discarded terms are themselves in the extended kernel. Apply $\prod_j(Y_j\partial_{E_j})^{\nu_j}$ for the chosen multi-index. This yields its coefficient times $(-1)^{|\nu|}\nu!Y^\nu$ in the kernel, impossible since no $Y_j$ vanishes. Finally $D$ has weight zero. Its nonzero quotient class can replace a weight-zero member of the archimedean complementary basis, because the graded quotient has a homogeneous monomial basis there. This saves $3^{-\delta\ell+o(\ell)}$ in the product even though $D_*=0$. The external theorem again contradicts minimality. This proves the claim and completes §3.

This proof uses fixed linear forms on a fixed-dimensional space. Moving coefficient values are *coordinates* with subexponential height. Their algebraic dependencies, as well as identities such as $Y_2=Y_1^2$ at exact doubling, may remain in the kernel. The argument only needs that a polynomial in the phases with a genuinely nonzero coefficient survives in the quotient.

## 5. What selects the coordinate, and what remains

**Kernel-verified** (prior only). [Phase 56's paired equivalences](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L247) connect full ternary recurrence of the first coordinate to middle-trit recurrence in both members of its pair. **Paper proof** (prior). [GF-535](../phase61/w1-w-wildcard-neon.md) bounds $2C_1(N;x)+C_1(N-1;2x)$ from below by changes, with $C_1$ counting ones. If $x$ has only outer trits eventually, the companion has a 1 at each late change. The carry tracks that change even if $x$ itself contributes no more ones.

**Paper proof.** In the first pair $2\varphi=1+\sqrt5$, in the second $2\sqrt2=\sqrt8$. To select an individual coordinate, (2) uses its $\lambda$ against its *own* old floors, and (1) needs the bracket for that same row at the absolute cut. Neither the prime set nor a count of switches labels a particular occurrence. For example, if $x$ is the first coordinate and $c_i'=\lfloor2u_i(x)\rfloor$, then the second phase is $2u_i(x)-c_i'$ and its $\lambda$ doubles. Its genuine normalized norm is
$$
 4Z_i(x)-2\lambda c_i'+(4c_i'u_i(x)-(c_i')^2)/Q_i.
$$
Thus even the exact relation switches branch at the half point. The cut set for the product theorem uses the **tested row's** preceding 2, and the word test uses that row's following trits. The comparison never assumes a simultaneous exceptional itinerary for both members.

The Pell pair has no factor 5 in $6\Delta$ and at primitive labels 5 cannot divide either norm, because neither 2 nor 8 is a square modulo 5. Both rows still admit varying odd split primes. In the golden pair 5 may divide a primitive label once, by the completed square and $v_5(\Delta)=1$. The valuation advantage restricts labels, but supplies no upper bound on the number of normalized bins at different cuts. A1's bounded-norm finiteness does not govern short excursions. In fact §4 applied to one phase with the polynomial $U$ gives $u_i>3^{-\epsilon i}$ eventually for every $\epsilon>0$. Equation (1) gives $F_i=3^{i+o(i)}$ on all genuine cuts, in agreement with the earlier prime-power bound. The proof in §4 uses just $\infty,3$ and the nontrivial conjugate for all four rows.

For the A2 positive-exit model and for §2, $F_i/Q_i^2\to c-by-y^2>0$. This also rules out $T_i=O(i)$ on a cofinal subsequence since $0\le S_i\le2i$. The full bracket at unbounded cuts would already identify $y=x$ by convergence of the floors. A bounded lift changing $F_i$ by $Q_i K_i$ changes the discriminant by $4Q_i K_i$ with the corresponding sign, so exact normalization at the same $B_i$ forces $K_i=0$. A2's other diagnostic uses
$$
 \eta_i=(F_i+u_i^2)/Q_i-\lambda u_i,\qquad
 \eta_{i+1}=3\eta_i-2(y-x)d_{i+1}.
$$
If both errors tend to zero modulo 8 along infinitely many common 2-edges, then $4(y-x)\in8\mathbb Z$, hence $y=x$ in the same integer cell. This is different from (2), which uses amplified errors modulo 1 at fixed accuracy. A2's exponential path contains arbitrarily long zero runs from its safe-word enumeration. A1 excludes it with **gap-adjusted** precision. One cannot simply apply the bounded-gap version to that path. Section 2 shows how the sparse quantifier still evades identification with bounded runs.

**External input.** [B. Adamczewski and Y. Bugeaud, *On the complexity of algebraic numbers I*, Annals 165 (2007), Theorem 1, p. 549 and proof in §5](https://annals.math.princeton.edu/wp-content/uploads/annals-v165-n2-p04.pdf#page=3) gives $p_M(\ell)/\ell\to\infty$ for the algebraic irrational $3^M x-P_M$ in base three. The two external theorem statements were checked on 2026-12-12. No literature priority claim is made.

**Conditional.** Under eventual avoidance A2's $p_M(\ell)-\ell\le H_\ell\le8p_M(\ell)$ turns $H_\ell=O(\ell)$ on an unbounded subsequence into a contradiction. Section 3 already implies $H_\ell/\ell\to\infty$ on each genuine row by distinctness on $[\ell,C\ell]$ for arbitrary fixed $C$. More locally, for any subset $S$ of $s$ cut indices in that interval, additive energy (ordered quadruples with equal bin sums) is eventually exactly $2s^2-s$. Only the two permutations of each ordered pair occur, counted once on the diagonal. The same formula holds for product energy on post-2 cuts. Thus even **one** excess quadruple infinitely often under avoidance would suffice. The four-word test requires no old-square evaluation. Even a uniformly bounded number of mismatching columns in four proportional-length words is impossible infinitely often, since a longest matching interval still has proportional length and the translated starts still lie at comparable scale (shorten that interval if necessary).

**Open.** The exact remaining implication for recurrence is that for every genuine cut $M$, the initialized branch after $M$ must leave the outer thirds at some finite later position. For the new route it suffices to deduce from eventual avoidance a single nontrivial pair-sum collision at arbitrarily large scales in some fixed $[\ell,C\ell]$, or a pair-product collision there on primitive cuts. This is a sufficient target, with no claim that combinatorics alone forces it. There are only linearly many starts in each such interval and exponentially many possible words. A1 bounds the number of continuations from one start, whereas A2 counts the factors from **all** starts. Neither the smaller discriminant support nor the new exclusions give the missing implication. No individual benchmark changes.

## 6. Replay and scope

**Finite certificate.** The earlier [Hail results](w1-hail-engine-sol.md#ternary-shallow-runs-and-near-doubling) report 72 passes in 72 genuine positive pairs, 121 failures in 128 exact-doubling controls, and 34,376 certified phase cells out of 59,049. These are prior measurements. Section 4 is independent of the scan. The 81 cells of §2 concern a different phase and a different predicate.

The new deterministic checker uses integer square roots and exact rational arithmetic. It verifies the shifted transports at starts $0,\lfloor i/2\rfloor,i-1$ at post-2 cuts through 256, computes the old square and initialized carry independently, checks every genuine checkpoint $1\le m\le256$ and reproduces §§1–2. Its AST screen and explicit failures remain active under optimization. The finite bin sample uses $\ell=40$ and post-2 cuts from 40 through 160. Pair counts below use distinct indices and apply separately to sums and products, both before and after stripping the primes of $6\Delta$. They do not establish an onset for §3.

| Row | Genuine paired passes | Post-2 bins | Distinct sums and distinct products | Partial cut | Block mask |
|---|---:|---:|---:|---:|---:|
| $\varphi$ | 79 | 37 | 666 | 84 | 22 |
| $\sqrt5$ | 79 | 39 | 741 | 87 | 7 |
| $\sqrt2$ | 98 | 45 | 990 | 85 | 22 |
| $\sqrt8$ | 81 | 34 | 561 | 84 | 14 |

The partial witnesses use a genuine eight-trit prefix, the first covering choice in the checker and twelve adjustable blocks ending at $2m$. Read each mask as twelve binary digits, most significant first, choosing 02022 for 0 and 02222 for 1. The independently constructed positive fixture on a single $\varphi$ path has sources $100,200,420,837$ and its two eligible pairs pass with masks 69 and 63. The exact-doubling integer test also passes modulo 8. Of 7,776 balanced five-column block panels, 5,760 have four different words.

~~~sh
python -I -B scripts/phase62_w2_ex_ternary_a_astra.py
python -I -B -O scripts/phase62_w2_ex_ternary_a_astra.py
~~~

Base revision `6663f54f8de77da456fd3286c0196fef18a9fc7b`, with Wave I inputs in the working tree. Windows AMD64 CPython 3.13.13 returned exit 0 in both modes, with empty stderr and byte-identical stdout. The checker, note and captured stdout all have LF endings and zero CR bytes. Both output digests are over raw bytes.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Checker | 11,646 | `4588df1fb5932938571863630661b3bccf26e50285ac55a60380afb4a5ee10a8` |
| Each stdout | 384 | `cd1abb194726f6d6bd8c29b85355661f8e2c0c7a37d16baf0072e7167c8b2b01` |
| Each stderr | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The self-review used the working-tree copies of A1, A2 and Hail with respective SHA-256 prefixes `87772c1d5482769e`, `fbedbae1c730b036` and `da9ea30535bdf3b8`. No separate ledger was created. Cross-model review is not independent human peer review. No new **Kernel-verified** or **Lean-supported paper proof** claim is made.

Note SHA-256 through the LF ending the preceding paragraph, excluding this receipt and its separating blank line, is `dc221815e6e0006444ce877ed77a6a7f3a26d443c5893a5474bc347be566a861`.
