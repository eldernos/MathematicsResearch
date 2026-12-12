# Phase 52 W1-Q1 — binary quadratic saturation

1. **Desired conclusion.** For each digit $d$ of each $x\in\{\sqrt2,\varphi\}$, prove $\limsup_N C_d(N;x)/\sqrt N>\sqrt{8/\pi}$, allowing an infinite limsup.
2. **Strongest established input.** Phase 51 gives the strict liminf bound $\sqrt{2(110369/100000)}$ and the limsup bound $c=\sqrt{8/\pi}$. Equality in the latter forces $S(N)\sim c\sqrt N$, $V(N)=2N+o(N)$, $\sum_{k\le N}|r_k-2|=o(N)$, $T_k=2$ on a density-one set, and uniformity of the occupied positions in every fixed residue system. [Phase 51 A1](../phase51/w1-a1-quadratics-extremal-sol.md) · [Phase 51 exchange](../phase51/w2-exchange-quadratics-degree-d-astra.md) · [Manuscript, §§6–7](../../papers/candidate-p-quadratic-binary-digits-v1/paper.tex)
3. **First missing implication.** Exclude the amount of squared overlap that saturation forces on rare columns of the *true* convolution, using information about the specified quadratic and its prefix norm. Density one, carry parity and fixed-modulus uniformity permit the required number of exceptional cuts.
4. **Proposed new arithmetic input.** At a cut $k$, retain the scaled quadratic norm of the dyadic prefix and the true cross-products of the two $k$-bit blocks. The exact identity at $2k$ below includes a norm congruence modulo a power of two that grows on density one under saturation. A bound on the squared overlap of the high columns that satisfy these constraints would close the argument. The identity and congruence are proved here. The needed bound is **Open**.
5. **Smaller result worth keeping.** **Conditional** on saturation, for every fixed threshold $R\ge2$, the limsup of $N^{-1}\sum_{k\le N,\ r_k>R}(r_k-2)^2$ is at least $2$. The carry has an analogous lower bound $2/9$ beyond every fixed threshold on $|T_k-2|$. A synthetic coefficient model realizes the initial carry, every linked recurrence, the diagonal parity and the pair caps, with $O(\sqrt N)$ absolute error and a linear squared error. The full convolution is the constraint that separates the two arguments.
6. **Closest previous attempt and exact countermodel.** Phase 51 A1 §A3 takes $P$ to be the nonnegative integers supported on even binary places (units place numbered zero) and $E=(P\cup2P)\setminus\{0\}$. This gives $r_k=2$ outside $o(N)$ cuts through $N$, and supports the constant local carry on those runs. At $N=4^j-1$ it has $S(N)=2(2^j-1)$ and $V(N)\ge3(2^j-1)^2$, which exhibit the failure of the full saturation hypothesis. The other Phase 51 model, $s_j=\lceil(\pi/8)j^2\rceil$ for large $j$, gives the sharp macroscopic profile and $V(N)=2N+O(\sqrt N)$, with the microscopic $L^1$ condition unproved for it.

The strict limsup question remains **Open** for all four orientations in this lane. No benchmark status changes follow unless proved by a qualifying result. This note starts at revision `8b257de4eaae2111205008410a41394956066071`. The mathematical checks below are self-review. Cross-model review is not independent human peer review.

## 1. Linked cuts with the quadratic norm

**Paper proof.** Write $y=\sum_{i\ge1}a_i2^{-i}$ for the fractional input or its complement, let $P(X)=X^2+BX+C$ be its polynomial, and put $r_n=\sum_{1\le i<n}a_i a_{n-i}$. The first orientations $(B,C)$ are $(2,-1)$ for $\sqrt2-1$ and $(1,-1)$ for $\varphi-1$. Their complements give $(-4,2)$ and $(-3,1)$. In this order the respective initial carries are $1,1,-2,-1$. The carry is

$$
T_k=\sum_{n>k}(r_n+B a_n)2^{k-n},\qquad T_0=-C,\qquad T_k=2T_{k-1}-r_k-Ba_k.
$$

For $k\ge1$, let $b=2^k$, $p=\lfloor by\rfloor$, $u=by-p$, $q_h=\lfloor2^h u\rfloor$ for $0\le h\le k$, and define integers

$$
Q_k=p^2+Bbp+Cb^2,\quad
L_k=p^2-b\sum_{n\le k}r_n2^{k-n},\quad
X_k=\sum_{i=1}^k a_iq_{k-i}.
$$

The quantity $L_k\ge0$ is the contribution of pairs of prefix positions whose sum exceeds $k$, in the integer square $p^2$. The prefix-prefix part at cut $2k$ is all of $p^2$. The two cross parts give $2X_k$ and the pairs with both positions exceeding $k$ have sum greater than $2k$. Unrolling from $T_0=-C$ at each cut gives

$$
L_k=Q_k+bT_k,\qquad T_{2k}=-Q_k-Bq_k-2X_k.
\tag{1}
$$

In particular when $T_k=T_{2k}=2$,

$$
L_k+Bq_k+2X_k=2^{k+1}-2.
\tag{2}
$$

Under saturation the two good cuts occur together on density one, since the exceptional count up to $2N$ is $o(N)$. If $p>0$, let $v=v_2(p)$ and $m=k-v$, the last occupied position at or before $k$. The two terms of $Q_k$ after $p^2$ are divisible by $2^{2v+m}$ and $2^{2v+2m}$ respectively. Thus $v_2(Q_k)=2v$, and for $m\ge3$ we have the exact congruence

$$
Q_k\equiv 2^{2v}\pmod{2^{2v+3}}.
$$

At $T_{2k}=2$ this requires $Bq_k+2X_k+2\equiv-2^{2v}\pmod{2^{2v+3}}$. For any fixed $H$, at most $H S(N)+O(H)$ cuts have an occupied position in their last $H$ places. Hence $v$ tends to infinity in density for every sparse sequence with $S(N)=o(N)$ (in particular under saturation). This calculation uses the actual integer products and applies for either sign of $B$.

Expanding $Q_k=b^2 P(y-u/b)$ also gives

$$
Q_k=-(2y+B)bu+u^2.
\tag{3}
$$

For the first orientations, $2y+B$ equals $\sqrt8$ or $\sqrt5$, so $Q_k<0$. For their complements, the derivative is the negative of this value and $Q_k>0$. For example, if $k\ge3$ is occupied and $s>k$ is the next occupied position, then $Q_k\equiv1\pmod8$ and $u<2^{1+k-s}$. In the first orientations $-Q_k\ge7$, while $s\ge2k$ would give $-Q_k<6$. Thus $s\le2k-1$. In the complementary orientations $Q_k\ge1$, while $s\ge2k+3$ would give $Q_k<3/4+1/4=1$, so $s\le2k+2$. The Phase 51 spacing $s/k\to1$ is stronger asymptotically. The norm test does not give a bound on the high overlaps $r_n$ from (2).

## 2. Dependence of orientations and the scale of parity defects

**Paper proof.** With $a'_i=1-a_i$, $B'=-2-B$, $C'=1+B+C$ and $S(k)=\sum_{i\le k}a_i$, we have

$$
r'_k=k-1-2S(k-1)+r_k,\qquad T'_k-T_k=k-1-2S(k)-B.
\tag{4}
$$

The first identity expands the product. For the second, the proposed difference at $k=0$ is $C-C'=-1-B$. Substituting the first identity into the difference of the two recurrences propagates the identity exactly. This argument works with any integer coefficient stream in place of $r_k$ if the reflected stream is defined by the first identity. The complemented prefix equals $2^k-1-p$, so its scaled norm is the value of $b^2P$ at the *upper* endpoint $(p+1)/b$ of the original prefix bracket. The reflection and conjugate, whose fractional part is also $1-y$ because the trace is an integer, supply no independent recurrence.

The diagonal gives $r_{2j}\equiv a_j\pmod 2$. Consequently $\sum_{k\le N}|r_k-2|\ge S(\lfloor N/2\rfloor)$ for every binary sequence. For a quadratic carry, let $d_k=a_{k/2}$ at even $k$ and $d_k=0$ at odd $k$. Then $T_k\equiv d_k+B a_k\pmod2$. For even $B$ the exact number of odd carries through $N$ is $S(\lfloor N/2\rfloor)$. For odd $B$ it is

$$
S_{\rm odd}(N)+\sum_{j\le N/2}|a_j-a_{2j}|
\ \ge\ S_{\rm odd}(N)+\big|S(\lfloor N/2\rfloor)-S_{\rm even}(N)\big|.
$$

**Conditional.** By the Phase 51 residue assertion, the lower bound on the right is $(c/\sqrt2+o(1))\sqrt N$. The forced defects at these parity-linked cuts have square-root order in both parities. The count of $k$ with $T_k\ne2$ may be larger.

**External input.** Kruer–Kohlmeyer Theorem 1.1 gives more than $\sqrt N/12000$ exceptions for $N\ge2\cdot10^{24}$ in *unordered* representations, including the diagonal. For the Phase 51 split-bit model, all positive cross pairs partition the ordinary columns by disjoint even and odd bits. Same-side sums lie in base-four digits $0,1,2$ or their doubles, so there are $O(N^{\log_4 3})$ such columns. At $N=4^j-1$, the $2(2^j-1)^2$ ordered cross pairs and the $(2^j-1)^2$ same-side pairs from $P$ all lie below $N$. The bound from the preprint is compatible with $o(N)$ exceptional columns. Its triple-sum argument at a clean target requires avoiding all translates of the exceptional set by $E$. With $S(N)=O(\sqrt N)$, the union bound $S(N)\#\{j\le N:r_j\ne2\}$ need not be $o(N)$ under saturation. The same issue persists for unordered exceptions. [Kruer–Kohlmeyer, Theorem 1.1 and §3, Hexagon preprint `hexagon:2611.00761v1`](https://hexagonmath.org/pdf/2611.00761v1)

## 3. A necessary concentration of squared error

**Paper proof.** For any binary sequence with $S(N)\sim c\sqrt N$, let $F(z)=\sum a_jz^j$, $H(z)=F(z)^2-2z/(1-z)=\sum_{j\ge1}(r_j-2)z^j$. Use the probability measure on the circle for the $L^p$ norms. At $0<t<1$, Parseval and $a_j^2=a_j$ give

$$
\left\|F(te^{i\theta})^2\right\|_1=\left\|F(te^{i\theta})\right\|_2^2=F(t^2).
$$

Abel summation gives $F(s)\sim c\,\Gamma(3/2)(1-s)^{-1/2}=\sqrt2(1-s)^{-1/2}$ as $s\uparrow1$. For example use $F(s)=(1-s)\sum_{n\ge0}S(n)s^n$, compare with the Riemann sum for $\int_0^\infty v^{1/2}e^{-v}\,dv$, and bound the finitely many initial terms separately. The $L^1$ norm of $2te^{i\theta}/(1-te^{i\theta})$ is $O(\log(1/(1-t)))$ by integration of $O(((1-t)+|\theta|)^{-1})$ on $[-\pi,\pi]$ for $t\ge1/2$. The reverse triangle inequality and $\|H\|_2\ge\|H\|_1$ imply

$$
\liminf_{s\uparrow1}(1-s)\sum_{j\ge1}(r_j-2)^2s^j\ \ge\ 2.
\tag{5}
$$

If the limsup of the normalized partial sums were smaller than $2$, there would be $\epsilon>0$ with partial sums at most $(2-\epsilon)N$ eventually. Summation by parts would then bound the limsup in (5) by $2-\epsilon$, a contradiction. This gives a limsup of at least $2$ for the normalized squared error, without any arithmetic on $y$.

**Conditional.** If $\sum_{j\le N}|r_j-2|=o(N)$, all terms with $r_j\le R$ contribute $o(N)$ to the square sum for every fixed $R\ge2$. Hence

$$
\forall R\ge2,\qquad
\limsup_{N\to\infty}\frac1N\sum_{j\le N,\ r_j>R}(r_j-2)^2\ge2.
\tag{6}
$$

Saturation therefore requires unbounded genuine representation multiplicities on a set of density zero. In particular, the true overlaps would have to fail uniform integrability of their squares. Bounds that control every fixed multiplicity level leave (6) possible.

For the carry, put $D(z)=\sum_{k\ge0}(T_k-2)z^k$. The recurrence gives $H(z)=(2z-1)D(z)+(T_0-2)-BF(z)$. The last two terms have $L^2$ norm $O((1-t)^{-1/4})$ on $|z|=t$. Since $|2z-1|\le1+2t$, the same proof gives the Abel bound $2/9$ and the partial-sum limsup bound $2/9$ for $(T_k-2)^2$ (using the supremum over the whole circle, so $2/9$ is a valid lower bound rather than an optimal constant). A bounded range of carry deviations contributes $o(N)$ under saturation because $T_k=2$ on density one. Bounding the carry outside a growing threshold in quadratic mean would also suffice for strictness. All these statements are limsup statements in the cut variable, except for the displayed radial liminf.

There is a true-convolution consequence in finite additive combinatorics. For $A_N=E\cap[1,N]$, the number of excess unordered pairs with the same sum is at most $\frac12\sum_{n\le 2N}(r_n-2)_++\frac12 S(N)=o(N)$. Each diagonal adds at most half a unit to this upper bound. Hence $A_N$ would be quasi-Sidon in the sense that $|A_N+A_N|=(1+o(1))\binom{|A_N|}{2}$. **External input.** Pikhurko's Theorem 3 bounds its asymptotic size by $(1/4+1/(\pi+2)^2)^{-1/2}\sqrt N$, with an $o(\sqrt N)$ error. That coefficient exceeds $c$. This theorem permits the size from saturation. [Pikhurko, *Dense edge-magic graphs and thin additive bases*, Theorem 3](https://pikhurko.github.io/E/Pikhurko06dm.pdf)

## 4. A sharp boundary for tests on linked recurrence states

**Paper proof with finite bridge checks.** Here is one global relaxation for each specified orientation. It satisfies the exact initial state, every carry recurrence, pair caps, diagonal parity, the complementary relation, $S(N)=c\sqrt N+O(1)$ and fixed-modulus uniformity. Its true $V(N)$ also equals $2N+O(\sqrt N)$. Its claims of microscopic $L^1$ saturation and density-one carry $2$ use a synthetic column sequence $\widetilde r$, defined below.

For $(B,C)=(2,-1),(-4,2),(1,-1),(-3,1)$ copy the first $L=13,36,12,26$ genuine digits respectively. Give the stream no further ones until the positions described next. For $j\ge64$ take $m_j$ to be the largest factorial whose square is at most $j$, and let $s_j$ be the first integer at or above $\lfloor(\pi/8)j^2\rfloor$ congruent to $j$ modulo $m_j$. Since $m_j\le\sqrt j$, we have $s_j=(\pi/8)j^2+O(\sqrt j)$ and the consecutive gaps are eventually at least two, in fact already so for $j\ge64$ by comparing successive quadratics. Counting indices gives $S(N)=c\sqrt N+O(1)$. For every fixed $m$ we eventually have $m\mid m_j$, so the occupied positions in each residue class have the required asymptotic count. A lattice quarter-disk comparison gives $V(N)=2N+O(\sqrt N)$ for the genuine convolution of this sequence. For this comparison the perturbation of each squared position is $O(N^{1/4})$ for contributing pairs, and the corresponding lattice annulus contains $O(\sqrt N)$ pairs by enclosing unit squares. The insertion of the fixed prefix changes the count by $O(\sqrt N)$. The gap after the copied prefix includes a genuine occupied place in each orientation, as checked in the first 512 places, so the new word differs from the quadratic expansion.

Copy the true $\widetilde T_k=T_k$ through $L$, including $\widetilde T_0=-C$. For $k>L$ write $e_k=(d_k+Ba_k)\bmod2$ in $\{0,1\}$. Set $\widetilde T_k=2+e_k$ except at $k=L+1$ and at a new occupied place with $B=2$, where we use $2-e_k$. Define

$$
\widetilde r_k=2\widetilde T_{k-1}-\widetilde T_k-Ba_k.
$$

These columns satisfy $\widetilde r_k\equiv d_k\pmod2$. For $B\le1$, after the bridge ($k\ge L+3$) the ordinary states lie in $\{2,3\}$, and $2\widetilde T_{k-1}-\widetilde T_k-Ba_k\ge0$. For $B=2$, a drop to $1$ outside the bridge can only occur at an even occupied place. The next place is odd and unoccupied, so its carry is $2$ and its column is zero. At an occupied place with even parity, subtracting $2a_k$ still leaves a nonnegative column when the prior carry is at least $2$. At an occupied place with odd parity, taking $\widetilde T_k=1$ gives a nonnegative column as well. Elsewhere after the bridge nonnegativity follows from $2\cdot2>3$. Nonnegativity at the bridge cuts $k=L+1$ and $k=L+2$ is a finite fact for the stated values of $L$ (not a consequence of the $\{2,3\}$ argument alone), and both bridge cuts and all caps through $8192$ are checked explicitly by the verifier. For $k>8192$, $S(k-1)\ge8$ and $2S(k-1)\le k-1$ by the schedule and the fixed prefix. Outside the finite bridge and later pulses, $\widetilde r_k\le8$. Thus $0\le\widetilde r_k\le S(k-1)$ and $0\le\widetilde r'_k\le k-1-S(k-1)$, where $\widetilde r'_k$ is defined by (4). The same caps hold on the pulses below.

The baseline model has $O(\sqrt N)$ nonordinary columns, supported outside a fixed prefix on $E\cup2E$ and their translates by $1$. It is possible to add high columns while preserving the same order of absolute error. In each sufficiently large annulus $[4^j,2\cdot4^j]$, choose $1024$ disjoint blocks with $j-3$ consecutive zero columns followed by one peak column, all with $a_k=d_k=0$ and with an initial carry $2$. This is possible by avoiding the ordinary support exceptions and their translates: there are $O(2^j)$ of them in the annulus, so at most $O(j2^j)$ starts are excluded. During the zero columns double the carry at each step, then return it to $2$ using a peak $2^{j-1}-2$. The peak is even and below $S(k-1)$ for all sufficiently large $j$. The reflected cap follows from (4) and $2S(k-1)\le k-1$. Summation over the annuli costs $O(\sqrt N)$ in $\sum_{k\le N}|\widetilde r_k-2|$ and $O((\log N)^2)$ extra exceptional cuts. For $4^j\le N<4^{j+1}$, the previous annulus alone contributes $1024(2^{j-2}-4)^2$ to the coefficient square sum and $1024(2^{j-3}-2)^2$ to the carry square sum. Dividing by $N$ shows liminf lower bounds $16$ and $4$ respectively. The same bounds hold after any fixed truncation of small deviations. This models the size of the concentration demanded by (6) with only square-root absolute error.

The synthetic states grow at most polynomially. Unrolling from any cut and dividing by the corresponding power of two shows that they are the genuine analytic tails of the synthetic coefficients $\widetilde r_j+B a_j$. This checks all linked scales at once, including $k\mapsto2k$ and arbitrarily many consecutive returns. The identity (4) also applies exactly. The countermodel satisfies $\widetilde r_k=2$ on density one, while the preceding true split-bit model supplies a separate example of genuine $r_k=2$ on density one with the wrong total mass. Neither establishes a genuine nonquadratic set satisfying all of the microscopic and macroscopic conditions together.

The boundary is exact. For any binary word of value $y$ and its **true** convolution, let $T^*_k$ be the forward recurrence starting at $-C$. Let $W_k$ be the actual analytic tail, whose initial value is $y^2+By$. Then

$$
T^*_k-W_k=-2^k P(y),\qquad |W_k|=O(k+1).
$$

Thus $T^*_{2k}=2$ on even one unbounded sequence of $k$ forces $P(y)=0$. This also holds with $T^*_{2k}=o(2^{2k})$ along such a sequence. The synthetic model cannot pass the *true-product* tests (1) at an unbounded sequence where its $\widetilde T_{2k}=2$. All affine linked recurrence tests pass because they use $\widetilde r$ in place of those products. To resume the arithmetic route, one sufficient target is

$$
\lim_{R\to\infty}\limsup_{N\to\infty}
\frac1N\sum_{k\le N,\ r_k>R}(r_k-2)^2=0
$$

for an actual quadratic orientation under the saturation hypothesis. The norm constraint (1) pins down what the synthetic construction loses, but the translation from that constraint to a bound on the true high-column overlap is **Open**.

## 5. Exact replay

**Finite certificate.** The [standalone verifier](../../scripts/phase52_q1_quadratic_rigidity_sol.py) uses integer and `fractions.Fraction` arithmetic. Its embedded AST audit rejects assertion statements, true division, float or complex literals, direct calls to inexact numeric constructors and imports outside the listed standard-library modules. Two independent digit calculations, the greedy polynomial bracket and integer square root, agree through 512 digits in the first orientations. Complements are exact. Two independent finite column calculations, a direct convolution and a packed integer square, agree through 512 columns in all four orientations. The verifier checks (1) and the valuation/congruence wherever applicable at $1\le k\le256$ for each orientation. Alternating rational bounds in Machin's identity determine the scheduled floors for $64\le j\le160$. The verifier checks the relaxed streams and their reflections through 8192 columns with eight sample pulses per stream in one annulus, all $16384$ checked linked recurrences in total, and the pulse shape for run lengths 1 through 32. The infinite pulse construction and the Fourier bounds are paper arguments. The finite runs concern identities and caps in their indicated ranges and give no asymptotic digit estimate.

```text
python -I -B scripts/phase52_q1_quadratic_rigidity_sol.py
python -I -B -O scripts/phase52_q1_quadratic_rigidity_sol.py
```

Windows CPython 3.13.13. Both processes exited 0 with empty stderr and byte-identical 215-byte stdout. The script bytes were stable across the runs.

- Script SHA-256 `880279b32fbe51e694cf05ecf059407517f75c4c1381ce1259ab9c77b61f532f`
- Stdout SHA-256 `42de57ed1e69322b7b9ef5a08be2bd3a087d463cefa4586e5aa3c90a4390024c`
