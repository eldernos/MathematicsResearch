# Phase 63 Wave I C2 · Ternary 1 and the initialized squares of √2

**Open.** For $x=\sqrt2$, does every integer $M\ge0$ admit $i\ge M$ with $\{3^ix\}\in[1/3,2/3)$? I do not obtain the required collision under eventual avoidance. No benchmark changes.

**Paper proof** using **External input**. For each fixed $C>1$, distinct cuts $i,j\in[\ell,C\ell]$ immediately after a 2 satisfy the uniform bound

$$
 \max_{i\ne j}\log_3\gcd(2\cdot 9^i-P_i^2,2\cdot 9^j-P_j^2)=o(\ell),
 \qquad P_k=\lfloor3^k x\rfloor .
 \tag{1}
$$

Take an empty maximum as zero. This controls overlap at **moving** primes. Each fixed finite set of primes contributes only $3^{o(\ell)}$ to an individual norm. Sections 2–4 derive the underlying Subspace Theorem argument including the sum and product exclusions, and prove (1) by applying it to a space of polynomials with a common divisor. Section 6 gives a two-checkpoint inequality for exchange on initialized squares.

**Paper proof** with a **Finite certificate**. Section 5 gives one middle-free trial tail after any genuine anchor. It has bounded runs eventually, exponential factor complexity, a positive lower density of simultaneous rounded passes, and no comparable-scale pair collisions in its formal residue bins or aligned words at sufficiently large scales. It even satisfies the small-gcd bound for its formal primitive labels. Its initialized labels eventually fail the floor bracket. This tests the strength of the projected conditions only.

The starting points are [A1](../phase62/w1-a1-ternary-shallow-sol.md), [A2](../phase62/w1-a2-ternary-complexity-astra.md), [the Wave II exchange](../phase62/w2-ex-ternary-a-astra.md), [GF-537](../../docs/registry/GF.toml#L8223) and [BA-287](../../docs/atlas/barriers.toml#L4615). All cuts below are absolute. The arguments use the sign convention $x^2+bx=c$ with $b=0,c=2$.

## 1. What the initial square fixes

**Paper proof.** Let $Q_i=3^i$, $u_i=Q_i x-P_i$, $F_i=2Q_i^2-P_i^2$, $\lambda=2\sqrt2$ and $d_i=P_i-3P_{i-1}$ for $i\ge1$. At **every** $M\le i$ put $h=3^{i-M}$, $v=P_i-hP_M$. Then

$$
 u_M^2+2P_Mu_M=F_M,\quad u_i=hu_M-v,\quad
 F_i=h^2F_M-2hP_Mv-v^2,\quad 2P_i=2hP_M+2v.
 \tag{2}
$$

The shifted discriminant is $8Q_M^2$. For a proposed last 1 at $M$ keep the actual $(P_M,F_M)$, including $P_0=F_0=1$ for the empty anchor. Under avoidance the later $v$ have only digits 0 and 2. Consequently $P_i\bmod 2$ is constant from $M$ on. Irrationality excludes every triadic boundary. For nonnegative integer prefixes, the following tests are exact.

$$
 \begin{aligned}
 P_i=\lfloor Q_i x\rfloor &\iff 0<F_i<2P_i+1,\\
 d_{i+1}=1\ \text{on the genuine branch}
 &\iff 6P_i+1<9F_i<12P_i+4 .
 \end{aligned}
 \tag{3}
$$

Compare $2Q_i^2$ to the adjacent squares, then $18Q_i^2$ to $(3P_i+1)^2,(3P_i+2)^2$. The single branch at an initialized anchor is selected by the first line.

For clarity about the prior square, set $T_0=1$ and

$$
 T_i=3T_{i-1}-2d_i-\sum_{j=1}^{i-1}d_jd_{i-j},\qquad
 S_i=\sum_{j=1}^i d_j3^{-j}(P_i\bmod 3^j).
$$

Here $P_i\bmod 3^j$ contains the last $j$ digits. Expanding the square, the ordered columns of total index at most $i$ occur in $T_i$, the rest in $S_i$, so $T_i-S_i=F_i/Q_i$. Restarting at $M$ requires $F_M$ and linear coefficient $2P_M$ together. On the genuine branch

$$
 Z_i=F_i/Q_i=\lambda u_i-u_i^2/Q_i,\qquad
 I_i=\lfloor3^\ell Z_i\rfloor,\qquad z_i=3^{-\ell}I_i .
 \tag{4}
$$

For $i\ge\ell$ we have $|z_i-\lambda u_i|<2\cdot3^{-\ell}$. In particular a collision test on $I_i$ uses the whole initialized square.

Immediately after a 2, $i>M$, $v\equiv P_i\equiv2\bmod3$ and $F_i\equiv2\bmod3$. Since $6\Delta=48$, its supported part in $F_i$ is $t_i=1$ for odd $P_i$ and $t_i=2$ for even $P_i$, by reduction modulo 4. Any odd prime $p\ne3$ dividing $F_i$ makes 2 a square modulo $p$, since $Q_i$ is invertible. In particular 5 is excluded. Under avoidance the $t_i$ at all later post-2 cuts agree. This leaves variable primes in the odd part.

For $m<n\le2m$, let $B=3^{n-m}$, $A=3^{2m-n}$, $w=P_n-BP_m$, $r=P_m^2\bmod A$. The same transport gives

$$
 F_n=B^2F_m-w(2P_n-w),\qquad
 F_m/A-\lambda w=\lambda u_n-u_m^2/A,\qquad F_m\equiv-r\bmod A.
 \tag{5}
$$

Indeed $Bu_m=w+u_n$ and $AB=Q_m$. With $a_i=\lfloor81u_i\rfloor/81$ it follows that

$$
 \left\|\lambda(w+a_n)+(r-a_m^2)/A\right\|<1/27
 \tag{6}
$$

where the norm is distance to an integer. The exact argument is an integer and the rounding error lies between $-\lambda/81$ and $2/(81A)$. We use both starts $m,m+1$ at the same endpoint $n$ when $d_{m+1}=2$, allowing the trivial equal-cut second test. In particular $n=2m$ uses $A=1,9$. The integer in (5) stays fixed through any further shift.

**Partner check, Paper proof.** Set $c_i=\lfloor2u_i\rfloor$. The companion floor is $2P_i+c_i$, giving norm $4F_i-4P_ic_i-c_i^2$. Its next trit is $2d_{i+1}+c_{i+1}-3c_i$. On consecutive outer trits $c_i=d_{i+1}/2$ and $c_{i+1}=d_{i+2}/2$. Thus a change gives a 1 in the companion even assuming a last 1 in $x$. This implication ends there. No cut is transferred from $\sqrt8$ to $\sqrt2$.

## 2. An independent polynomial argument over the quadratic field

**External input.** Schlickewei's $p$-adic Subspace Theorem, as stated in [Y. F. Bilu, *The many faces of the Subspace Theorem*, arXiv:0907.2098v1, Theorem 2.3, p. 4](https://arxiv.org/pdf/0907.2098v1#page=4). For a finite place set containing infinity and a fixed basis of $N$ algebraic linear forms in $N$ variables at each place, the integer vectors $v\ne0$ with

$$
 \prod_{p\in S}\prod_{a=1}^N |L_{a,p}(v)|_p\le\|v\|_\infty^{-\epsilon}
$$

lie in finitely many proper rational subspaces for each fixed $\epsilon>0$. We use $N\ge2$, the maximum coordinate norm, $|p|_p=p^{-1}$, and rational forms at all finite places. I checked the statement in Bilu and the primitive formulation in [J.-H. Evertse, May 2011, Theorem 1.1 and the two-variable application on p. 3](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1) on 2026-12-12. These expositions state the external result. This is a check of the applicable formulation, with no proof of the external theorem, effective onset or priority claim.

### A rational kernel that survives taking subsequences

**Paper proof** using the stated **External input**. Work along a sequence $\ell\to\infty$ with cuts $r_j/\ell\to\theta_j>0$ for $1\le j\le t$, where the $\theta_j$ are distinct. Use coordinates

$$
 X_j=P_{r_j},\quad Y_j=3^{r_j},\quad E_j=X_j-xY_j=-u_{r_j}.
$$

Allow a fixed finite list $V$ of auxiliary rationals in $\mathbb Z[1/3]$ with numerators and denominators $3^{o(\ell)}$ in absolute size (upper bounds only). This allows a short word divided by its radix power. Fix a total degree $D\ge1$ before passing to subsequences. In the rational vector space $\mathcal R$ of polynomials of degree at most $D$ in $X,Y,V$, choose an infinite subsequence on which the dimension of the span of the monomial evaluation vectors is as small as possible. Write $K$ for the common evaluation kernel, $H=\mathcal R/K$, $R=\dim H\ge2$ by $1,Y_1$. No nonzero class in $H$ can vanish along any further infinite subsequence. Scalar extension to $K_0=\mathbb Q(\sqrt2)$ gives the common kernel over that field too, by rationality of all evaluations.

On the full space use two monomial bases. At infinity use $E^\alpha Y^\beta V^\gamma$, at 3 use $X^\alpha Y^\beta V^\gamma$. Assign weight $\theta\cdot\beta$ to either. The corresponding absolute values are bounded above by $3^{\ell(\theta\cdot\beta+o(1))}$ and $3^{\ell(-\theta\cdot\beta+o(1))}$ respectively. At 3 this uses only rational evaluation. The formal substitution $X=E+xY$ and its inverse preserve the filtration by **minimum** weight, since a replaced factor adds strictly positive weight.

Choose a monomial basis of $H$ greedily in increasing weight at infinity, and in decreasing weight at 3, retaining a monomial when its class increases the rank. Let their total weights be $W_\infty,W_3$. At a threshold $a$ between two grades let $L,U$ be the low and high subspaces in the $E,Y,V$ grading. The latter is also the high subspace in the $X,Y,V$ grading after scalar extension. The excess in the number of high basis elements at 3 over that at infinity is

$$
 \dim\overline U-(R-\dim\overline L)
 =\dim K-\dim(K\cap U)-\dim(K\cap L)\ge0 ,
$$

where bars denote quotient images and dimensions here are after extension. Summing with the positive gaps between grades shows $W_3\ge W_\infty$. Equality means that $K$ splits by weight, even if distinct monomials have the same weight.

To see why equality is forced, evaluate a fixed rational basis of $H$ represented by monomials including 1. Clear denominators by a common power of 3 of size $3^{o(\ell)}$, which cancels in the product at the two places. The resulting vector is integral of height at most $3^{O(\ell)}$. The two greedy bases supply fixed independent forms on these coordinates. The combined product is at most $3^{(W_\infty-W_3)\ell+o(\ell)}$. Any fixed exponential saving gives the theorem's inequality for some fixed $\epsilon>0$ and forces a new rational relation along an infinite subsequence, contradicting minimality. Thus the kernel is graded. This argument also works in a rational subspace of $H$ using a basis of that subspace as the evaluated coordinates, provided the two form bases and the product saving are established there.

### Conjugation and independence of the floor variables

Express the extended kernel in $E,Y,V$ coordinates. Conjugating its coefficients gives its translate under $E_j\mapsto E_j-2xY_j$ because the original relations in $X,Y,V$ were rational. Both spaces are graded. A homogeneous member of the original kernel is the lowest-weight part of its translate, so belongs to the conjugate kernel. Equal dimensions give equality. Hence all iterates of this translation preserve the kernel. Interpolation in the integer iterate shows that $\sum_jY_j\partial_{E_j}$ preserves it. On a homogeneous member these summands raise weight by distinct $\theta_j$, so each $Y_j\partial_{E_j}$ preserves it individually.

In particular, if $\sum_\alpha c_\alpha(Y,V)E^\alpha$ belongs to the kernel, **each coefficient vanishes at every evaluation point**. Otherwise choose a term of highest total $E$-degree among coefficients not vanishing everywhere. All terms with identically vanishing coefficients can be discarded. Applying the corresponding multi-index of the separate operators gives $\alpha!Y^\alpha c_\alpha$ in the kernel, impossible because the $Y_j$ are nonzero. The same conclusion holds in $X$ coordinates by translation. It is important that this allows arbitrary relations among the $Y,V$ themselves, for instance $Y_2=Y_1^2$.

### Small polynomial values

It follows that for fixed degree and $\eta>0$ no sequence of nonzero polynomials in $u_{r_1},\ldots,u_{r_t}$ with coefficients $a+b\sqrt2$ of subexponential integer size can have values of absolute size $\le3^{-\eta\ell}$. Include the finitely many $a,b$ as coordinates $V$ and use $D$ one larger than the degree. The evaluation is now a fixed polynomial $\sum_\alpha(V_{\alpha,0}+xV_{\alpha,1})(-E)^\alpha$ of weight zero. Its class survives by the coefficient statement. Replacing an appropriate weight-zero member of the archimedean basis by this class gives the forbidden exponential saving. This proves the claim also for moving coefficients. In particular $u_i,1-u_i>3^{-\epsilon i}$ eventually for each $\epsilon>0$. Both constant outer runs have length $o(i)$ when started at cut $i$, and $F_i=3^{i+o(i)}$.

## 3. The collision attack and its multiplicities

**Paper proof** using §2. Suppose a bounded number of distinct cuts $i_j\in[\ell,C\ell]$ violate a proposed separation infinitely often. Extract fixed order and limiting ratios $i_j/\ell$. Group equal limits, choose the least cut $r_g$ of each group, and write

$$
 h_j=i_j-r_g=o(\ell),\qquad w_j=P_{i_j}-3^{h_j}P_{r_g},\qquad
 u_{i_j}=3^{h_j}u_{r_g}-w_j .
$$

For bounded-degree integer polynomials $G_\ell$ of coefficient height $\le3^{o(\ell)}$, a bound $|G_\ell((z_{i_j})_j)|\le3^{-\tau\ell}$ for fixed $\tau>0$ forces the identities

$$
 G_\ell\left(\big(\lambda(3^{h_j}U_{g(j)}-w_j)\big)_j\right)\equiv0
 \tag{7}
$$

eventually along that subsequence. Replacing bins by $\lambda u$ costs $3^{-\ell+o(\ell)}$ by (4). The substituted coefficients are still small in both integral coordinates of $K_0$. Apply §2 with any positive exponent below $\min(1,\tau)$.

* For sum differences with each cut used at most twice on either side, cancel common terms. Some group then has linear coefficient $\lambda\sum c_j3^{h_j}\ne0$ since the lowest surviving digit has $0<|c_j|\le2$. Multiplicity three would allow a carry. For example two occurrences of 22 starting at digit positions $i,j$ give $3u_i+u_{j+1}=3u_j+u_{i+1}$. The genuine positions $7,10$ illustrate the identity. This does not claim cofinal 22 or an exact equality of rounded bins.
* For products on post-2 cuts, the zeros $w_j/3^{h_j}$ in one group are distinct. The first is zero and each later fraction has exact denominator $3^{h_j}$ since $w_j$ ends in 2. Equality in (7) forces every multiplicity to agree by unique factorization. There is no further multiplicity cap within a fixed total degree. A zero step could identify two factors up to scale.
* On post-2 cuts one may first divide $F_i$ by $t_i$ **before** rounding. In the linear coefficient argument clear the bounded denominators, which are units modulo 3. The product zeros are unchanged. In fact the same separation holds on removing the part supported on any fixed finite prime set, by the size estimate in §4 and absence of 3.
* Four distinct starts whose next $L\ge c\ell$ digits have equal pair sums column by column would give phase sums within $2\cdot3^{-L}$ by truncation, contradicting (7) and the linear argument. Equality of the two sums of word integers suffices as well.

Consequently each eligible set of $s$ cuts eventually has ordered additive energy exactly $2s^2-s$, counting both permutations except for the diagonal. The corresponding product formula applies to post-2 cuts. **Conditional.** An excess even once at each of infinitely many scales under eventual avoidance would contradict this conclusion. Merely having linearly many cuts among exponentially many bins supplies no such excess.

## 4. Bounding common divisors of the actual squares

**Paper proof** using §2. First take one cut, degree 2 and no auxiliary variables. At each additional fixed prime $p\ne3$ one can use a rational basis of $H$ containing $2Y^2-X^2$, all represented by integer polynomials. The class is nonzero by positivity. All other finite-place factors there are at most 1, and the selected factor contributes $p^{-v_p(F_i)}$. The two original places cost $3^{o(i)}$ together. A fixed finite set contributing $\ge3^{\epsilon i}$ infinitely often would contradict minimality by the same theorem. At 3 a cut just after a nonzero digit is already primitive. If $k$ zeros trail it, $F$ scales by $3^{2k}$ and $k=o(i)$ by §2. This proves the fixed-set estimate on all cuts.

For (1) suppose instead that some $i<j$ after 2 in the stated interval have $g=\gcd(F_i,F_j)\ge3^{\epsilon\ell}$ along an infinite sequence. In particular $3\nmid g$. Fix the limiting ratios. We first explain a way to exploit divisibility when the primes can vary.

### Cost of imposing divisibility on a space of polynomials

Fix a large degree $D$ and use the minimal subsequence of §2. Let $W\subset H$ be a fixed rational subspace of dimension $s=R-b\ge2$. Suppose a rational basis is represented by integer polynomials whose evaluations after clearing powers of 3 all share a prime-to-3 divisor $g_0\ge3^{\epsilon\ell-o(\ell)}$. Choose a basis of $W$ at infinity adapted to the increasing quotient filtration, and one at 3 adapted to the decreasing filtration. More explicitly, intersect $W$ with each filtration step, extending a basis at each successive step. Each new vector has a representative of the indicated weight bound by definition of the quotient filtration. The number added at any grade is at most its multiplicity in $H$ by injection on successive quotients. Thus the first total weight is at most $W_\infty$ and the second at least $W_3-bDC$, since all weights are in $[0,DC]$. The first basis is algebraic, the second rational.

Evaluate the chosen rational coordinates, clear the common 3-denominator and divide all coordinates by $g_0$. These fixed bases of forms now have product at most

$$
 3^{(bDC-s\epsilon)\ell+o(\ell)}.
 \tag{8}
$$

The power of 3 cancels, whereas division by $g_0$ saves $g_0^s$ at infinity without cost at 3. The integral vector is eventually nonzero by minimality and has height $\le3^{O_D(\ell)}$. Hence $bDC<s\epsilon$ would contradict §2. We exhibit that strict inequality in both cases. Only the evaluation vector is divided by the variable divisor. No form depends on its prime factors.

### Distinct limiting ratios

Use $X_1,X_2,Y_1,Y_2$ for the two cuts with $V$ empty, $D=4L$. Let $W$ be spanned by the images of multiples of either $2Y_a^2-X_a^2$ by monomials of degree at most $D-2$. A basis chosen from these generators has common divisor $g_0=g$. Let $B(k)$ be the dimension spanned on this same subsequence by $Y$ monomials of degree at most $k$. By the coefficient conclusion in §2,

$$
 R\ge(L+1)^2 B(2L),\qquad b\le4B(4L),\qquad B(4L)\le16B(2L).
$$

Indeed take each $X_1^aX_2^c$, $0\le a,c\le L$, times a basis counted by $B(2L)$ (noting that any $Y$-relation in degree $\le 4L - a' - c'$ multiplied by $X_1^{a'} X_2^{c'}$ stays within total degree $\le 4L$). Modulo $W$ reduce both $X$ exponents to 0 or 1 without increasing degree. For the last inequality divide each $Y$ exponent by $L+1$ with remainder. Each of the at most sixteen quotient pairs gives a translate of monomials of degree at most $2L$, with rank at most $B(2L)$. This includes exact doubling of the cut exponents. Since $b/R\le64/(L+1)^2$, choosing $L$ sufficiently large in terms of $C,\epsilon$ gives the contradiction in (8).

### Equal limiting ratios

Here $h=j-i=o(\ell)$, $B=3^h$, $w=P_j-BP_i$ ends in 2, and $0<w<B$. Use one group $X=P_i,Y=Q_i$ and one small coordinate $V=w/B$. By transport, $g\mid w(2BP_i+w)$. Therefore

$$
 g_0=g/\gcd(g,w)\ \mid\ 2BP_i+w,\qquad
 g_0\mid 8Q_j^2-w^2,\qquad g_0\ge 3^{\epsilon\ell-o(\ell)} .
 \tag{9}
$$

The second divisibility follows by squaring the first and using $P_i^2\equiv2Q_i^2\bmod g_0$. Use the multiples through degree $D$ of $2X+V$ and $2Y^2-X^2$ to span $W$. Clearing by $B^D$ preserves divisibility by $g_0$.

Pass first to constant $V$ or to pairwise distinct $V$. Let $B_V(k)$ equal 1 or $k+1$ respectively, the rank of the powers of $V$ through $k$. Since $Y$ is the only variable of positive weight, gradedness separates its powers in relations among $Y,V$, and nonzero $Y$ can be canceled pointwise. The independence of $X$ in §2 then gives, for $D=4L$,

$$
 R\ge(L+1)^2B_V(2L),\qquad b\le2B_V(4L).
$$

For the upper bound reduce $X$ to $-V/2$ and $Y^2$ to $V^2/8$ modulo the two generators using $8Y^2 - V^2 = 4(2Y^2 - X^2) + (2X - V)(2X + V)$ (with $V$-relations restricted to degree $\le 4L - 1$ for the linear-$Y$ term so total degree stays $\le 4L$). These substitutions preserve the degree bound, leaving at most a constant and a linear term in $Y$ over the $V$ polynomials. Again $b/R=O(L^{-2})$, completing the contradiction. The degree can be chosen before the minimal-subsequence argument since these rank bounds are uniform. This proves (1).

**Consequences.** The proof also works immediately after a nonzero trit. For arbitrary distinct comparable cuts with at least one nonzero trit between them (including the later trit), remove each trailing zero run. The resulting cuts are distinct and still comparable since the removed lengths are sublinear. The 3-parts lost are subexponential. If the whole intervening word is zero, the later norm is an exact power-of-9 multiple and the conclusion fails.

**Conditional.** Under eventual avoidance there are unboundedly many post-2 cuts in $[\ell,C\ell]$ as $\ell\to\infty$, by the zero-run bound. For every fixed $k$ pick $k$ of them. Their odd parts outside any fixed finite set have product $\ge3^{k\ell-o(\ell)}$ and pairwise gcds $3^{o(\ell)}$. Their least common multiple is at least the product divided by the product of all pairwise gcds, by prime valuations. Thus the base-3 logarithm of the least common multiple of all these stripped norms divided by $\ell$ tends to infinity. A fixed-prime sieve or even an $O(\ell)$ upper bound on that logarithm would have to use further consequences of avoidance.

## 5. Adversarial test of the projections

**Paper proof**, using the **Finite certificate** in §7 for a graph and a mesh. Here the variable $y$ is deliberately a trial real. Preserve any prescribed genuine prefix through $M$, then take enough zero digits that the whole new closed cylinder lies below $x$. This is possible since $u_M>0$. After this fixed prefix, at positions congruent to 0 and 1 modulo 25 prescribe 0 and 2 respectively. At every remaining site take independent fair choices of 0 or 2. All such tails are greedy and both runs are eventually bounded by 24. The claims below hold simultaneously with probability one and hence on a single path.

Use $P_i(y),u_i(y),F_i(y)$ computed from this entire prefix and the same square formula as in §1. The **formal residue** is

$$
 Z_i(y)=(F_i(y)/Q_i)\bmod 8\in[0,8).
$$

No incoming carry has been replaced. The projection modulo 8 loses an unbounded integer because $F_i(y)/Q_i^2\to2-y^2>0$. The affine polynomial transport in (2) holds, while its root equation and the bracket for $x$ fail. Our conclusions below about bins refer only to these residues.

### Many simultaneous passes

Apply the numerical test (6) to trial floors and trial phases with the **same** $\lambda$ as before. At $n=2m$ prescribe $d_m=d$, $d_{m+1}=2$ and $W=d_{m+2}\ldots d_{m+5}$, all outer. Write $t=[W]_3/81$, $a=(54+\lfloor[W]_3/3\rfloor)/81$. The second rounded argument minus the first is

$$
 c(d,W)-2\lambda3^{m-1},\qquad
 c(d,W)=a^2+\frac{((3d+2)^2\bmod9)-t^2}{9}.
$$

Indeed the common endpoint term cancels and $w_{m+1}=w_m-2\cdot3^{m-1}$. Divide the circle into 81 cells. A cell is good if some $c$ is within $3641/59049$ modulo 1 throughout its closure, using one lift. Checking the midpoint distance plus $1/162$ suffices. For the 32 choices of $d,W$, the counts of bad cells after 0 through 4 rounds of removing cells with no remaining successor are $18,4,2,1,0$, with successors $(3i+j)\bmod81$, $0\le j\le2$. Thus every five successive $m$ contain a good cell for $2\lambda 3^{m-1}$.

For each sufficiently large $k$ choose such an $m$ in $25k+6,\ldots,25k+10$. All sites $m,\ldots,m+5$ and $2m-9,\ldots,2m+4$ are free. The prescribed six local digits have probability $2^{-6}$. On this event the two tests have an open arc of simultaneous acceptance for the first argument of length at least

$$
 2/27-3641/59049=733/59049.
$$

Fix the four digits after $2m$ to zero. The last ten digits through $2m$ shift the first argument from its all-zero choice by $\lambda [U]_3$ for an outer ten-digit word $U$, leaving the difference fixed. At scale $10^{12}$ the largest circular gap for the residues of $\lfloor10^{12}\sqrt8\rfloor[U]_3$ is $5250331336$. Each point moves by less than $3^{10}$ in these units on restoring the radical, so even adding $2\cdot3^{10}$ leaves the gap strictly below the arc length in scaled units. For any previous history one can prescribe a particular final fourteen-digit block which realizes both passes.

For a density check take $T=2^a$ large, $T\le k<3T/2$. The local six-site blocks are pairwise disjoint and all precede the fourteen-site blocks, which are themselves disjoint. Expose the local sites first, then progress through the endpoint blocks in order, revealing intervening digits as needed. At each endpoint prescribe one successful block when its local pattern matched, and an arbitrary block otherwise. Its match indicator has conditional probability $2^{-14}$ given the entire earlier history and the local indicators. Consequently the count matching both prescriptions and the local pattern is binomial with parameters $T/2,2^{-20}$, by successive conditioning. The probability of fewer than half its mean is $O(1/T)$ by the variance bound. Summability over dyadic $T$ gives a positive lower density of passing $m$ almost surely, since consecutive ranges grow by a bounded factor. One can retain arbitrarily sparse infinite subsequences as well. There is no assertion that all visits pass or that a no-wrap schedule passes.

### Factor and word tests

For any length $L$, every possible assignment to free sites at one fixed alignment occurs almost surely, by infinitely many disjoint trials, simultaneously for all $L$. Thus the number of factors is at least $2^{L-2\lceil L/25\rceil}$. Conversely, for four distinct starts the probability of $L$ successive columnwise pair equalities is at most $2^{-L+2\lceil L/25\rceil}$ once they lie beyond the prefix. Reveal in increasing order of the largest start plus the column number. At each free such site the other three digits already determine the required digit. The same reasoning works after cancellations with any surviving nonzero coefficient at the largest start. Sum over $O_C(\ell^4)$ choices for $L=\lceil c\ell\rceil$, $c>0$, and then over $\ell$. There are almost surely only finitely many such panels for each fixed $C,c$. For outer digits, equality of the two word sums is equivalent to column agreement since division of the digit sums by 2 gives trits without carries.

### Small values for formal bins

We give the details because word separation alone says little about the square of a false prefix. Fix $C>1$, $\delta,\eta>0$ and integers $D\ge1,t\ge0$. There exists $\epsilon>0$ such that almost surely for all large $\ell$, at all ordered cuts $\ell\le r_1<\cdots<r_t\le C\ell$ separated by at least $\delta\ell$, each nonzero integer polynomial $G$ of total degree at most $D$ and coefficient height $\le3^{\epsilon\ell}$ satisfies

$$
 |G(y,Z_{r_1}(y),\ldots,Z_{r_t}(y))|>3^{-\eta\ell}.
 \tag{10}
$$

We may reduce $\eta$ to at most $1/2$. For interpolation use the following elementary observation. If $D+1$ points in $[0,8]$ have mutual distances at least $s$ and polynomial values bounded by $b_0$, every coefficient is at most $(D+1)9^D b_0 s^{-D}$ by the Lagrange formula.

For $t=0$ split the tail into cylinders according to its first $n=\lfloor\eta\ell/(4D)\rfloor$ sites beyond the fixed prefix. Distinct cylinders in the outer set have separation at least $3^{-n-O(1)}$ because the first differing digit differs by 2. At most $D$ such cylinders can contain a violation for a fixed polynomial, by interpolation and integrality. Each has probability at most $2^{-n+2\lceil n/25\rceil}$. The polynomial count is $\le(2\lfloor3^{\epsilon\ell}\rfloor+1)^{\binom{D+t+1}{D}}$. Choose $\epsilon$ small so the union bound is summable.

For the induction put $\alpha=\eta/(4(D+1))$. Require the earlier conclusion at exponent $\alpha$ both for $t-1$ cuts and for $t=0$ with degree 1. Call a path good at this scale if these two conclusions hold at their respective positive height exponents $\epsilon_1,\epsilon_0$. Almost surely paths are eventually good. Choose

$$
 0<\gamma<\min(\delta/2,1/8,\epsilon_0/2),\qquad
 n=\lfloor\gamma\ell\rfloor,\qquad
 0<\epsilon<\min(\epsilon_1,1/8),
$$

decreasing $\epsilon$ further for the union bound below. Condition on all digits except the last $n$ sites through $r=r_t$. All earlier residues are fixed. Compare good choices of this block. If there are any violating good choices, fix one with value $y_*$ and replace the first argument $y$ by $y_*$ for all of them. Since $|y-y_*|\le3^{-r+n}$, the error is $O_{D,t}(3^{\epsilon\ell-r+n})=o(3^{-\eta\ell})$. At least one coefficient of the resulting univariate polynomial in the last residue has size $>3^{-\alpha\ell}$ by the earlier-cut conclusion at $y_*$.

For different choices with prefixes $p,p'$ at $r$, the last residue difference is congruent modulo 8 to $-(p-p')(p+p')/Q_r$. This differs from $-2(p-p')y_*$ modulo 8 by $O(3^{-r+2n})$. The degree-one conclusion at $y_*$ applies to $2(p-p')y_*-8k$ for the nearest multiple since $0<|p-p'|<3^n$ and $|k|=O(3^n)$. Thus the last residues are separated by at least $3^{-\alpha\ell}/2$. Interpolating at $D+1$ violating good choices would give a coefficient bound $O_D(3^{(-\eta+D\alpha)\ell})<3^{-\alpha\ell}$, a contradiction. At most $D$ blocks can work. Their conditional probability is bounded just as at $t=0$. Counting the polynomial choices and $O_C(\ell^t)$ cut tuples leaves a summable bound for sufficiently small $\epsilon$. This proves (10) by induction. In all these probability arguments summability suffices because the probability of any failure after a given scale is at most the tail sum.

Take a countable intersection over integer degree, group count and upper scale, and positive rational lower exponents and spacings. Equal-ratio grouping as in §3 now gives, for $i=r+h$ within a group and $w=P_i(y)-3^hP_r(y)$,

$$
 Z_i(y)=3^h Z_r(y)-2y w-8k_i+O(3^{h-r}),\qquad |k_i|=O(3^h).
 \tag{11}
$$

This follows by dividing the transported square by $Q_i$ and replacing $P_r(y)/Q_r$ by $y$. Since $h=o(\ell)$, any persistent collision after rounding would force an identity in independent variables $Y_*,U_g$ upon substituting $3^hU_g-2Y_*w-8k_i$ in the corresponding polynomial. Indeed the coefficients have height $3^{o(\ell)}$, the errors are $3^{-\ell+o(\ell)}$, and the distinct groups satisfy some positive rational spacing. The sum argument of §3 still applies. For a product, regarded over $\mathbb Q(Y_*)$, the root in $U_g$ has slope $2w/3^h$ in $Y_*$. These slopes are distinct for post-2 cuts. Thus the ordered energies again have no excess, almost surely at all sufficiently large scales. Division of these residues by $t_i=1,2$ before rounding preserves the argument. Even projecting $F_i(y)/(Q_i t_i)$ modulo 8 instead adds only a bounded rational intercept to $Z_i(y)/t_i$.

### Moving prime overlap in the trial path

For completeness (1) itself holds for the formal primitive labels almost surely, although they grow like a constant times $9^i$. Fix $\epsilon>0$, two post-2 cuts $i<j$, and seek a common divisor $g\ge3^{\epsilon\ell}$. Integers of size $\le3^{O_C(\ell)}$ have $3^{o(\ell)}$ divisors uniformly. Indeed for any $\xi>0$ one has $a+1\le p^{\xi a}$ for large primes and all $a\ge0$, and a fixed constant multiplier per smaller prime suffices. Take $\xi$ arbitrarily small.

If $j-i\ge\epsilon\ell/2$, leave the last $n=\lfloor\min(1,\epsilon)\ell/4\rfloor$ positions through $j$ free and condition on all others. There are $3^{o(\ell)}$ possible $g$ dividing the fixed $F_i(y)$. Each congruence $P_j(y)^2\equiv 2Q_j^2\bmod g$ has at most $3^{o(\ell)}$ solutions modulo $g$. The odd prime powers each have at most two roots, since the roots are units and two roots must agree up to sign by factoring the difference of squares. The 2-part is at most 2. Each residue gives at most one block as $3^n<g$.

If $j-i<\epsilon\ell/2$, leave the last $n$ positions through $i$ free instead. The intervening $w$ is fixed and nonzero on the post-2 event. Equation (9) for the formal squares gives $g_0\ge3^{\epsilon\ell/2}$ dividing the fixed positive integer $8Q_j^2-w^2$. The linear congruence in (9) permits at most two residues for $P_i(y)$ per $g_0$ since $3\nmid g_0$. Again there are at most $3^{o(\ell)}$ block choices. In either case the probability is bounded by $3^{o(\ell)}2^{-n+2\lceil n/25\rceil}$. Summing over all cut pairs and scales and then taking a countable sequence of $\epsilon$ proves the claim. This argument conditions on digits outside the block and counts only choices meeting the post-2 requirement.

**Scope.** BA-287 gives a sparse model which can insert arbitrarily long balanced panels. This construction shows that one can instead avoid such panels and satisfy the separation tests while retaining many rounded passes. It does not furnish an initialized avoiding branch of (3), even at a sparse unbounded set of cuts. That distinction is necessary since the genuine bracket along any cofinal subsequence forces the underlying real to equal $x$ by convergence of the truncations.

## 6. Wave II exchange on initialized squares

**Paper proof** using (1). For $m\ge2$, $d_{m+1}=2$, put $n=2m$, $B=Q_m$, $w=P_n-BP_m$, $w'=w-2B/3$. Then $P_{m+1}=3P_m+2$, $F_{m+1}=9F_m-12P_m-4$, and define

$$
 J_m=\gcd(F_m,w(2P_n-w))\,
     \gcd(9F_m-12P_m-4,w'(2P_n-w')) .
 \tag{12}
$$

By (5) this is exactly $\gcd(F_m,F_n)\gcd(F_{m+1},F_n)$. The first intervening word contains a 2. The second cannot be all zero for sufficiently large $m$ by §2. Removing trailing zeros as in §4 proves $\log_3 J_m=o(m)$ along these checkpoints. The same reasoning works uniformly for $2m-O(1)\le n\le2m$ with $B=3^{n-m}$ and $w'=w-2B/3$. At exact doubling the two simultaneous real constraints are

$$
 F_m-\lambda w=\lambda u_n-u_m^2,\qquad
 F_{m+1}/9-\lambda w'=\lambda u_n-u_{m+1}^2/9 .
$$

Thus the two potential sources of shared factors in (12) are determined by the same prefix and endpoint. The actual integer $F_m$ at each such checkpoint is the expression in (2) from **any** specified genuine $M\le m$.

**Conditional.** One precise sufficient target for Track A is the following implication for a purported last 1 at $M$. Keep the initialized transport (2) and first bracket (3) at every step. Assume $9F_i\le6P_i+1$ or $9F_i\ge12P_i+4$ for every $i\ge M$. Show that for some $\epsilon>0$ there are arbitrarily large $m\ge M$ with $d_{m+1}=2$ and

$$
 J_m\ge 3^{\epsilon m}.
 \tag{13}
$$

That would contradict (12). Alternatively, force a single excess in an energy of §3 at arbitrarily large scales for one fixed $C$. Neither sufficient condition is proved. In particular, positivity at genuine cuts, the congruence in (5), the fixed parity after $M$, and the support of $6\Delta$ do not by themselves give a lower bound of the form (13) here. Section 5 pinpoints the loss in a residue-only attempt. A proof must use additional consequences of the genuine size and location of the square.

**Self-audit.** The external theorem supplies the finite-subspace conclusion only. The grouping, kernel argument, divisibility estimate and implications from a collision are paper deductions. The finite graph and mesh support only the trial construction. The outstanding implication from avoidance to a contradiction on the unique initialized branch is **Open**. No new **Kernel-verified** or **Lean-supported paper proof** claim is made. Cross-model review is not independent human peer review.

## 7. Exact replay

**Finite certificate.** Base revision `03e83e6d96c58511c3ecadd76b2fac546b3adad3`. The [standalone verifier](../../scripts/phase63_w1_c2_sqrt2_ternary_astra.py) uses integer square roots, integer comparisons of radical expressions, and exact fractions. Explicit exceptions stay active under optimization. The AST screen rejects all twelve negative fixtures, including inexact literals and constructors, true division, assertions and dynamic evaluation. Two explicit failure paths are exercised. No seed, data file, catalogue or floating arithmetic is required.

* Every $0\le M\le i\le384$ is checked, giving 74,305 transports. The ordered prior square is computed from suffixes independently of the carry recurrence. The exit test finds 124 ones at positions 1 through 385. There are 80 outer switches at positions $i+1,i+2$ for $0\le i\le384$, each checked against the companion. At $\ell=32,64,96$ all cuts through $4\ell$ from $\ell$ give minimal ordered sum energy for the bins and word integers. The corresponding 39, 73 and 103 post-2 cuts give minimal product energy and minimal stripped sum and product energies, with diagonal pairs included.
* All 18,528 pairs $1\le m\le192$, $m<n\le2m$ pass (6), and 7,243 have $d_{m+1}=2$ and pass both tests. Among those with $m\ge5$ and $2m-3\le n\le2m$ the largest measured two-gcd product is 3,772 at $(27,53)$, and for $n=2m$ it is 833 at $m=9$. For all 5,253 distinct unordered post-2 pairs in $[96,384]$ the verifier checks both divisibilities of (9). The largest gcd is 1,282 at $(168,233)$. None of these bounds are extrapolated.
* The graph checks 32 prescriptions against 81 closed cells, and the mesh uses all 1,024 outer ten-digit words. One deterministic trial keeps the genuine first eight trits, then leaves the bracket by cut 16. Both tests pass at $m=156,181,207,231,256$, while the true bracket fails at all three corresponding cuts per checkpoint. Its formal sample at $\ell=64$ has 88 post-2 cuts, with the same minimal energy checks. A later list on that path realizes all 256 outer eight-digit words. These are finite fixtures for separate assertions. The probability-one conclusions use the proof in §5.

~~~sh
python -I -B scripts/phase63_w1_c2_sqrt2_ternary_astra.py
python -I -B -O scripts/phase63_w1_c2_sqrt2_ternary_astra.py
~~~

Windows AMD64 CPython 3.13.13, both processes exited 0 with empty stderr and byte-identical stdout. Commands ran directly with in-memory stream capture and a 60-second timeout each, with no output truncation. The input script was unchanged before and after replay. The receipt is inline to respect the two-file scope. Both files and stdout use LF with zero CR bytes.

| Artifact | Bytes | SHA-256 of raw bytes |
|---|---:|---|
| Script | 12,038 | `f376fb5d3561e74ac3817d19d3b7fc9ce9d9c22c59c2727c597d61f3e294d5c0` |
| Each stdout | 407 | `076a16fa8a681c1f99fab06f164274b2f46a0a66d8b428dd9d97e6f5b5fcb60a` |
| Each stderr | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
