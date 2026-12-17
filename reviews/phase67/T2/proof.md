# T2 · How much of the Padé past fixes a ternary word?

**Open.** For fixed $s=2$ the goal is $\forall N\ \exists i\ge N$ with $\{s3^i e\}\in(1/3,2/3)$. The [Phase 56 equivalence](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/NormalityChecker/Phase56ClassicalRecurrence.lean#L212-L239) would give both outer trits in $e$. No new named digit or benchmark change follows here.

**Sharp fixed-orbit limitation, §7.** For a fixed $y\in(5/2,3)$ different from $e$, the number of indices $k\le K$ admitting the specified finite Padé windows with exact $Q_k$ is $O_y(\log(2K))$. There is a set of positions of lower density at least $1/95$ such that for every assignment of trits there, one irrational $y\ne e$ attains this order and realizes the assignment in $2y$. Here a window includes about $5\%$ of the index backward and $10\%$ forward. The proof uses an external Kloosterman bound for attainment. The upper bound uses only elementary arithmetic and the established Euler errors.

**Baseline.** The [brief](../Claims.md) supplied Candidate B. The project receipt is 5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd. Phase 66 supplied the one-block surrogate without backward quotient constraints in Ternary.md, with manifest 6f5f7e44eb91b855d81acd4de3f65a96874ca6237b2b43f155bb8b2aa7628a5d. Its fixed rectangle survives although the cited variable-translate theorem fails.


## 1. Statements and quantifiers

Use $s=2$ throughout. Set $Q_0=Q_1=E_0=1$, $E_1=3$ and $V_{j+1}=a_j V_j+V_{j-1}$ for $a_j=4j+2$, $j\ge1$, in both rows. Write $q=Q_k$, $r_e=Q_{k-1}$, $T=s3^{i_k}$ where $i_k$ is least nonnegative with $q\le6T$. Eventually $q/6\le T<q/2$. Let $6\mid M$, $(M,q)=1$, $m/k\to\alpha$, $M=q^{\gamma+o(1)}$, $3^L=q^{\beta+o(1)}$ and $3^D=q^{\delta+o(1)}$, with nonnegative exponents. A late block begins at fractional place $i_k+1$. An early block starts at place 1.

A surrogate has $Q'_k=q$, $Q'_{k-1}=r$ and $m$ specified backward steps down through recurrence index $j=k-m\ge2$. Both rows are positive integers from $j-1$ onward, congruent to the true rows modulo $M$ and strictly increasing, with both recurrences from index $j$ onward. They have the true adjacent determinant and strict alternating error bounds from $j-1$ onward for their irrational limit $x'$. Neither $r$ nor $E'_k$ is assumed exact.

* **Paper proof.** The interval of admissible $r$ has width $W=q^{1-2\alpha+o(1)}$. When $2\alpha+\gamma>1$ only $r_e$ remains. When $2\alpha+\gamma<1$ there are $q^{1-2\alpha-\gamma+o(1)}$ admissible unit residues. Section 2 resolves the lattice test exactly and sharpens the transition.
* **Paper proof with External input.** Every prescribed late word is realizable for $2\alpha+\gamma+\beta<1/2$. If it suffices to avoid 1 throughout, replace $\beta$ by $\beta\log_3 2$. The same one-block conclusions hold at any fixed cut $N$. A single block allows the integer part of $x'$ to vary.
* **Paper proof with External input.** For all but $O(\log(2K))$ indices $k\le K$, **every pair** of early and late words is simultaneously realizable with $\lfloor 2x'\rfloor=5$ if
  $$
  2\alpha+2\gamma+\delta+\beta<1/2,\qquad 3\beta+4\gamma+\delta<1.
  $$
  For the first inequality alone one can replace $\delta+\beta$ by the limsup of $\log_q(C_D C_L)$, where the factors in §5 charge a factor 2 instead of 3 for each position at which either outer trit is acceptable. For example, an arbitrary true prefix with $\delta=1/10$ and a late block omitting 1 with $\beta=29/100$ coexist at $\alpha=1/10,\gamma=0$. The first sum without discount equals $59/100$, and with it is less than $1/2$. The construction can retain early initialized error constraints as well. The two blocks can also specify incompatible outcomes for the same proposed local prediction, using different surrogates.
* **Paper proof.** Two different exact denominator anchors with a common limit force $x'=e+n$, $n\in\mathbb Z$. Section 6 gives a finite prefix version. This is where a sequence of separately chosen witnesses ceases to answer the initialized problem.

## 2. The exact interval and its transition

For $F_t(u)=1/(a_t+u)$ compose $F_{k-1}\circ\cdots\circ F_j$. Write its matrix as
$$
\begin{pmatrix}A&B\\ C&H\end{pmatrix}
=\prod_{t=k-1,\ldots,j}\begin{pmatrix}0&1\\1&a_t\end{pmatrix}.
$$
The empty product is the identity. Since $u=Q'_{j-1}/Q'_j\in(0,1)$, the endpoints for $r$ are
$$
qB/H,\qquad q(A+B)/(C+H),\qquad W=q/(H(C+H)).
$$
They are excluded. Their displayed order is increasing for even $m$ and decreasing for odd $m$, by determinant $(-1)^m$. Conversely, applying the integral inverse matrix to $(r,q)$ gives precisely the two positive increasing tail entries for every integral point strictly between the endpoints. Each successive quotient has positive remainder strictly smaller than its divisor. For $m=k-1$ the actual tail equals **one**, so that with the required $Q'_0=Q'_1$ the second endpoint alone applies. In particular the last step is a recurrence quotient with equal remainder and divisor, not the ordinary Euclidean last quotient. If merely permitting equality at that step, include the second endpoint. No fictitious quotient at index zero is used.

With sorted open endpoints $l<h$, the count in residue class $r_e\bmod M$ is
$$
\lceil(h-r_e)/M\rceil-\lfloor(l-r_e)/M\rfloor-1.
$$
Take $M=1$ for the unrestricted count. The true value is inside, so uniqueness holds exactly when $r_e-M\le l$ and $r_e+M\ge h$, in particular for $W\le M$. To count only units, inclusion-exclusion over divisors of $q$ gives $(W/M)\varphi(q)/q+O(\tau(q))$ since $M$ is a unit. Here $\tau(q)=q^{o(1)}$ follows by absorbing $v+1$ into $p^{\epsilon v}$ for all sufficiently large primes and allowing a constant per remaining prime. Also $\varphi(q)/q\ge 1/(1+\log_2 q)$ by ordering the prime factors.

The true row gives $q=H Q_j+C Q_{j-1}$ with $0\le C\le H$, whence $\log W=2\log Q_j-\log q+O(1)$. The factor $Q_{t+1}/Q_t$ is $a_t(1+O(t^{-2}))$ for $t\ge2$. Stirling applied to $\prod_{t=1}^{n-1}(4t+2)=\frac{(2n)!}{2\cdot n!}$ gives $\log Q_n=n\log(4n/e)+O(1)$. Thus the strict exponent tests in §1 follow. More precisely, for $0\le\gamma<1$, $\theta=(1+\gamma)/2$, $\log M=\gamma\log q+o(k)$ and $j=\theta k+c k/\log k+o(k/\log k)$,
$$
\log(W/M)=2k(c+\theta\log\theta)+o(k).
$$
In particular $m=\lfloor k/2\rfloor$ already gives uniqueness without congruences for all sufficiently large $k$. Exponents alone do not settle general equality cases.

## 3. Numerator, signs and the single rectangle

The [determinant and error proof](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/NormalityChecker/ClassicalDigitObstructions.lean#L29-L198) gives $Q_t E_{t+1}-E_t Q_{t+1}=2(-1)^t$ and $|Q_t e-E_t|<2/Q_{t+1}$. Both rows are odd, and $Q_t\bmod3$ repeats $1,1,1,-1,-1,-1$ by the recurrence. Consecutive denominators are coprime by the Euclidean algorithm and $(Q_t,E_t)=1$ by oddness and the determinant. With $d=2(-1)^{k+1}$ the congruence is $r_e E_k\equiv d\bmod q$. Thus $A=s3^i E_k\bmod q$ satisfies $A Q_{k+1}\equiv A r_e\equiv d s3^i\bmod q$. For $6s3^i<Q_{k+1}$ the scaled error is below $1/(3q)$, while $A/q$ is at least this far from both trit boundaries. Hence the middle trit is equivalent to $q<3A<2q$.

For a chosen unit $r$ in §2 choose $p=E'_k$ satisfying $rp\equiv d\bmod q$ and $p\equiv E_k\bmod M$. A CRT lift with $p/q>2$ always exists. Define $E'_{k-1}=(rp-d)/q$. All entries in both directions are now integral, congruent to the true entries modulo $M$ since $q$ is invertible modulo $M$, and have the right determinant at every pair. There is no division by a possibly nonunit earlier denominator in reconstructing the past.

For clarity about positivity, successive fractions from $j-1$ on differ by $2(-1)^t/(Q'_t Q'_{t+1})$. These magnitudes decrease strictly to zero. Consequently their limit satisfies
$$
0<(-1)^t(Q'_t x'-E'_t)<2/Q'_{t+1}\qquad(t\ge j-1).
$$
This rules out rational $x'$ by discreteness after clearing its denominator. We may use $p/q\ge5/2$ throughout, giving $x'>2$ for large $k$. Each numerator differs from $Q'_t x'$ by less than one since $Q'_{t+1}\ge2$. Hence they are all positive and successive differences exceed $x'-2>0$. Backward numerator quotients therefore have the same positive remainder convention as the denominators. Lifting a residue solely by its least representative need not justify positivity.

For a block at $i=i_k$ or at fixed $i=N$, put $T_*=s3^i$. Let $w$ be the integer of its length-$L$ word, including any leading zeros. Seek
$$
rA\equiv d T_*\pmod q,\qquad wq/3^L+1<A<(w+1)q/3^L-1 .
$$
Then $T_*p\bmod q=A$. The two margins suffice since $T_*|x'-p/q|<2T_* /(qQ'_{k+1})<1/q$ eventually, independently of $r$. The progression maps under $r\mapsto M^{-1}r\bmod q$ to a cyclic interval of length $X=W/M+O(1)$. The other interval has length $Y=q/3^L+O(1)$. Product $dT_*M^{-1}$ is a unit. The fixed-rectangle count is
$$
\varphi(q)XY/q^2+O(q^{1/2+o(1)}).
$$
Thus the main term $q^{1-2\alpha-\gamma-\beta+o(1)}$ dominates in the stated strict range. This is a sufficient range, with no converse from failure of domination.

**Source correction.** [Shparlinski, Modular Hyperbolas v4, pp. 13–14, Theorem 13 and (10)](https://arxiv.org/pdf/1103.2879v4#page=13) prints a stronger assertion for arbitrary translates depending on the first coordinate. That assertion is false as printed. At a prime $p$ take first interval $2,\dots,p$, product 1 and length 2 for each second interval. Choose each interval to contain the inverse for every unit, translating by $p$ as needed. The count is $p-2$ against main term bounded by 2. The phase in the inner sum depends on the first coordinate, so separate geometric bounds are invalid there. The fixed-translate equation (10) survives. We give its proof to avoid reliance on that generalization.

Our only analytic number theory input is the complete Kloosterman bound in [Iwaniec–Kowalski, Corollary 11.12, (11.16), p. 280](https://people.math.ethz.ch/~kowalski/ik-ant-exp-sums.pdf#page=14), also equation (1) in the survey. For $e_q(z)=\exp(2\pi i z/q)$,
$$
\left|\sum_{x\bmod q,\ (x,q)=1}e_q(ux+v x^{-1})\right|
\le\tau(q)\sqrt{q\,\gcd(u,v,q)} .
$$
Expand the first interval indicator with normalized finite Fourier coefficients. For $0<|u|\le q/2$ the coefficient is $O(1/|u|)$ by geometric summation. The sum of these bounds weighted by $\sqrt{\gcd(u,q)}$ is $O((1+\log q)\sum_{b\mid q} b^{-1/2})=q^{o(1)}$, by summing multiples of each $b$. The second interval has unweighted coefficient sum $O(1+\log q)$. Use the first weighted bound whenever $u\ne0$, and interchange roles for $u=0,v\ne0$. Multiplying frequencies by a unit preserves the gcd. The zero pair gives exactly the main term. This also treats wrapped intervals.



## 4. Fourier cost of avoiding the middle trit

For a length-$b$ block allow each position either a specified trit or a free choice in $\{0,2\}$. Write $f$ for the number of free positions and $P=3^b$. Average a fixed smooth nonnegative bump of integral one supported inside $(1/4,3/4)$ over the permitted subintervals. More precisely take $W$ uniform on the permitted word integers and $Z$ with this bump density, independently. Let $G$ be the period-one density of $(W+Z)/P$, so only the middle half of each permitted cylinder contributes. Then
$$
|\widehat G(n)|\ll_A (1+|n|/P)^{-A}
\prod_{\text{free }t}|\cos(2\pi n/3^t)|,\qquad
\sum_{n\in\mathbb Z}|\widehat G(n)|\ll 3^{b-f}2^f .
$$
Indeed averaging over one independent free digit gives that cosine in absolute value. Bump decay follows by integration by parts. For the sum, group consecutive frequencies in blocks of $P$ and build residues modulo $3^t$ from those modulo $3^{t-1}$. Each three-way lift preserves all earlier factors and contributes at most 2 for a free digit, since three cosines spaced by $2\pi/3$ sum to zero and the sum of their absolute values is at most 2. For a fixed digit the factor is 3. This proves the bound even for a common real shift of the frequencies. In particular a compressed translated copy, the density of $c+(W+Z)/(BP)$ modulo one for any integer $B\ge1$, has coefficient sum $\ll B\,3^{b-f}2^f$ by grouping frequencies modulo $B$. Decay now has scale $BP$. This elementary finite product estimate needs no theorem about limiting Fourier dimension. For related work on missing-digit measures see [Chow, Varjú and Yu, v2](https://arxiv.org/pdf/2402.18395v2).

Apply this to the single late block, replacing the second interval in §3 by $G(A/q)$. Write $I$ for the first interval and $X$ for its cardinality. In the sum over units $x$ of $1_I(x)G(d T_* M^{-1} x^{-1}/q)$ the terms with nonzero first frequency contribute
$$
O\big(q^{1/2+o(1)}3^{L-f}2^f\big)
$$
by the same weighted gcd bound. The first zero frequency gives $(X/q)\varphi(q)$ plus
$O((X/q)\tau(q)3^L)$, since for the Ramanujan sum $c_q(n)$, inclusion-exclusion gives
$$
|c_q(n)|\le\sum_{a\mid q,\,a\mid n}a,\qquad
\sum_{n\ne0}|\widehat G(n)c_q(n)|
\ll\sum_{a\mid q}a\sum_{h\ge1}(1+ha/3^L)^{-2}\ll\tau(q)3^L .
$$
Here $3^L=o(q^{1-\epsilon})$ for some $\epsilon>0$ even at full discount because $\log_3 2>1/2$. Both errors are smaller than the main term in the stated range. Positive weight leaves scaled distance at least $1/(4\cdot3^L)>1/q$ eventually. Thus the discounted omission statement holds at the specified cut. One can freely mix specified and free positions, subject to the same cost.

## 5. Two separated blocks on a single surrogate

### A Diophantine estimate for the actual denominators

For any $\sigma,\rho\ge0$ with $3\sigma+\rho<1$, the indices admitting
$$
1\le v\le Q_k^\sigma,\qquad |v T_k-u Q_k|\le Q_k^\rho,\qquad
T_k=s3^{i_k},\quad u\in\mathbb Z
$$
number $O_{\sigma,\rho}(\log(2K))$ up to $K$. In fact sufficiently large such indices are separated by a fixed multiplicative factor.

First, for $0<b<q$ and integral $a$,
$$
|b r_e-aq|\ge q/((16k+8)b).
$$
The finite continued fraction $r_e/q=[0;a_{k-1},\ldots,a_2,a_1+1]$ for $k\ge3$ has partial quotients at most $4k$ (the $k=2$ case is $1/7$). If $q\le2b$ use integrality. Otherwise take the first convergent $p'/q'$ of denominator $q'>2b$. Its denominator is at most $8kb$ and $|q'r_e/q-p'|\le 1/q'$ by the determinant-one interval between neighboring convergents, or zero at the last one. Since $aq'-bp'$ is a nonzero integer, the triangle inequality gives $|br_e-aq|\ge q(1-b/q')/q'>q/(16kb)$, where $q'$ denotes the chosen denominator.

Suppose the displayed near-relations hold at both $k$ and $\ell$ with $k<\ell\le(1+c)k$ for a sufficiently small fixed $c>0$. Write $q'=Q_\ell=Aq+B r_e$ with positive integers $A,B$ and $B\le A$ by the recurrence, and $T_\ell=R T_k$ with integral $R$. Uniformly $q'\le q^{1+c+o(1)}$ and $R,B\ll q^{c+o(1)}$. The coefficients $u,u'$ are positive and $O(v),O(v')$ as $T_t/Q_t\in[1/6,1/2)$. Eliminating $T_k$ gives
$$
|u'v q'-Ru v' q|\le v(q')^\rho+R v' q^\rho
\ll q^{\sigma+\rho+c(1+\sigma+\rho)+o(1)} .
$$
But the coefficient of $r_e$ on the left is $b=u'v B\le q^{2\sigma+c(1+\sigma)+o(1)}$, positive and below $q$. The preceding bound makes the left side at least $q^{1-2\sigma-c(1+\sigma)-o(1)}$. Choosing $c$ with $3\sigma+\rho+c(2+2\sigma+\rho)<1$ contradicts this. This argument uses the actual consecutive denominator ratios. It makes no assumption on the distribution of their prime divisors.

### A consequence for the actual denominator words

Fix $0<\lambda<1$ and $0<\xi<\lambda/3$. Apart from $O(\log(2K))$ indices $k\le K$, the ordinary ternary word of the integer $Q_k$, continued with zeros, has no two equal blocks of length $\lceil\lambda\log_3 q\rceil$ at offsets $0\le a<b\le\xi\log_3 q$. Indeed for $n=\lceil\log_3 q\rceil$ these are the fractional digits of $q/3^n$. Equality gives
$$
|(3^b-3^a)q/3^n-w|<q^{-\lambda}
$$
for some integer $w$ with $0<w\le 3^b$ eventually, since $q/3^n>1/3$. Multiplying by $2\cdot3^n$ and using $2\cdot3^n=3^{n-i_k}T_k$ with bounded integral $3^{n-i_k}$ gives the forbidden near-relation with $v=3^{n-i_k}w$, $u=2(3^b-3^a)$, $\sigma=\xi+\epsilon$ and $\rho=1-\lambda+\epsilon$ for sufficiently small $\epsilon>0$. This is a consequence for actual denominator digits, independent of the Kloosterman estimate. Division of $E_k$ by $Q_k$ is a different digit operation.

### Joint construction and imprimitive frequencies

Use the cyclic variable $x=M^{-1}r\bmod q$ from §3 and put $y=M^{-1}p\bmod q$, so $xy\equiv dM^{-2}\bmod q$. Let $a$ represent $M^{-1}E_k\bmod q$. Then $p=E_k+Mt$ where $t\equiv y-a\bmod q$. Use a density $F(y/q)$ of the compressed form in §4, for the early $D$ digits, with
$$
B=sM,\qquad c=a/q+(5-sE_k/q)/(sM).
$$
Indeed a point of positive weight gives a unique lift $t$ with $s p/q=5+(W+Z)/3^D$, where $W$ is allowed and $1/4<Z<3/4$. This pins the integer part and makes $p/q>5/2$. Use $G(TM y/q)$ for the late $L$ digits because $p\equiv My\bmod q$. Both margins survive the error in §3 since $3^D,3^L\le q^{1-\epsilon}$ eventually. For $D=0$ use the same bump with empty word. Define $C_D=3^{D-f_D}2^{f_D}$ and $C_L=3^{L-f_L}2^{f_L}$.

Count with weight $1_I(x) F(y/q)G(TM y/q)$. Nonzero first frequencies contribute at most
$$
q^{1/2+o(1)} M C_D C_L
$$
by §3, uniformly in the words. We show the zero first frequency contributes $(X/q)(\varphi(q)+o(\varphi(q)))$. This requires control of the combined frequencies $h+nTM$ and cannot be inferred by treating the two blocks as independent.

Fix sufficiently small $\eta>0$. Truncate the two Fourier series at
$$
|h|\le H_0=q^\eta sM3^D,\qquad |n|\le N_0=q^\eta 3^L .
$$
The total omitted coefficient mass is $O(q^{-10})$ by the decay in §4 with a sufficiently large fixed power. In the box enlarged by $q^\eta$, no nonzero pair satisfies $h+nTM\equiv0\bmod q$, outside $O(\log(2K))$ indices up to $K$. For $n=0$ this follows from the size of $h$. Otherwise apply the actual denominator estimate with $v=|n|M$, $\sigma=\beta+\gamma+3\eta$ and $\rho=\delta+\gamma+3\eta$. Its strict condition is available by the second inequality in §1.

Here is why large common factors with $q$ cost little even without primality. For each $a_0\mid q$, take the set $S$ of pairs in the original box with $a_0\mid h+nTM$, including $(0,0)$. For $J=\lfloor q^\eta/3\rfloor$, the $J$-fold sumset maps injectively by $(h,n)\mapsto h+nTM\bmod q$ since differences lie in the enlarged box. Its image has at most $q/a_0$ elements. Lexicographic order on $\mathbb Z^2$ gives $|U+V|\ge|U|+|V|-1$ for nonempty finite sets by taking an increasing chain. Thus
$$
J(|S|-1)+1\le q/a_0 .
$$
The total absolute contribution of nonzero pairs to the sum over units is at most $\sum_{a_0\mid q}a_0(|S|-1)\le\tau(q)q/J$ by the Ramanujan bound and $|\widehat F|,|\widehat G|\le1$. This is $o(\varphi(q))$. The zero pair contributes $\varphi(q)$. Finally $X=q^{1-2\alpha-\gamma+o(1)}$ and the first inequality in §1, with the stated optional discounts, makes the nonzero first frequencies negligible. This proves simultaneous realization. All exceptional indices are independent of the requested words.

### What is actually retained

Choose the early word equal to the first $D$ trits of $2e$. Then $|x'-e|<3^{-D}/2$. For $\delta>0$ this preserves the **original initialized** signed strict error bounds at every $0\le t\le\lambda k$ for any fixed $0<2\lambda<\delta$. To see the available slack, write $b_t=2/(Q_t Q_{t+1})$. Then $(-1)^t(e-E_t/Q_t)$ lies between $b_t-b_{t+1}$ and $b_t-b_{t+1}+b_{t+2}$ by alternating differences. Both distances to $0,b_t$ are at least $b_{t+1}/2$ since successive ratios are at most $1/7$. Uniformly on those indices $b_{t+1}\ge q^{-2\lambda-o(1)}$. This allows all early actual cuts from these bounds and all late tests on the same real number, while a middle range of recurrence indices remains uncontrolled. The early actual row and late surrogate row need not connect across that range. With the same fixed $N\le D$ one may instead prescribe the true first $N$ trits and omission up to $D$, together with late omission. That different choice need not satisfy the early initialized errors unless the actual prefix already omits there.



## 6. Fixed cuts, common orbits and what is still missing

**Two-anchor rigidity.** Take any two surrogates as in §1 with distinct anchors $k<\ell$, allowing different backward depths and moduli. Let $t$ be any recurrence index common to both, and fix $N\ge0$. If $t$ is sufficiently large in terms of $U=2\cdot3^N$ and
$$
\|U(x'-x'')\|<1/(8Q_t^2),
$$
where bars denote distance to the nearest integer, then $x',x''$ are integer translates of $e$ and both sets of denominator rows are genuine throughout their specified ranges. In particular a common limit, or a common fractional tail for $2x',2x''$ after $N$, always suffices by taking $t$ large. A common prefix of length $B$ after that cut suffices if $3^B\ge8Q_t^2$ for one such $t$.

For either row one has $Q_t/2<Q'_t<2Q_t$. Before the anchor use the §2 formula starting at $t$ and the two tail ratios in $(0,1)$. After the anchor use the same positive linear combination of $q,r$ and of $q,r_e$ with coefficient of $q$ at least that of $r$. The strict error for each fraction at $t$ is below $8/((4t+2)Q_t^2)$. Thus $U(E'_t/Q'_t-E''_t/Q''_t)$ differs from an integer by less than $1/(4Q_t^2)$ once $16U/(4t+2)<1/8$. The spacing $1/(Q'_t Q''_t)$ forces exact equality to that integer. Both fractions multiplied by $U$ remain reduced since both denominators are prime to 6 and each numerator is coprime to its denominator by the determinant. Thus the denominators coincide, and the numerators differ by an integral multiple of that denominator. At the preceding index the determinant now gives identical denominators modulo the common denominator, hence identical as both are strictly between zero and it. The numerator difference is the same integral multiple of the preceding denominator.

The invertible recurrence identifies both denominator sequences over their union, even if only the earlier sequence is defined at the first anchor. Their difference from the true row vanishes at $k,\ell$ and therefore everywhere, since a nonzero value at $k+1$ would keep a strict sign through $\ell$. The true determinant then makes each numerator difference from the true row a constant multiple of its denominator, integral by adjacent coprimality. The resulting translates are multiples of the respective $M$ by the congruence at each anchor. With the integer part of $2x'$ fixed at 5 the translation is zero.

There is also a direct one-anchor test. For an early true prefix with the integer part fixed, if $3^{-D}/2+4/((4k+2)q^2)<M/q$, then $|p-E_k|<M$ so $p=E_k$ and $r=r_e$ by the determinant. Earlier agreement below this resolution can retain genuine signed errors and still permit the two-block counterexamples of §5.

**Initialized attack and verdict.** Candidate B's strict width and fixed-rectangle conclusions are accepted on paper with the conventions above. The variable-translate extension is refuted. A local forcing principle for the two blocks in §5 is refuted under its listed hypotheses. The global digit question is unresolved. If one common orbit obeys the surrogate conditions at two anchors, any fixed-cut avoidance statement for it is exactly the same one for $2e$. Conversely at any one anchor setting $r=r_e$ already forces $p\equiv E_k\bmod q$ and the same fractional orbit. The true problem is to prove that for each fixed $N$ there exists $k$ with at least one $i\ge N$ satisfying $6s3^i<Q_{k+1}$ and
$$
q<3(d\,s3^i r_e^{-1}\bmod q)<2q .
$$
The first unproved inference would be to deduce such a crossing for the **specific** $r_e$ from distribution over a family of $r$. Neither the logarithmic exceptional set for the actual denominators nor uniqueness does this. A single omitting tail and independent finite omission tests have different quantifiers. In particular the intervening digits in §5 are unconstrained. No exhaustion of all fixed-cut avoiding orbits, or construction of one for $2e$, is claimed.



## 7. One fixed irrational across infinitely many separated windows

**Paper proof with External input.** The two-block construction also has an infinite version. Here we explicitly weaken the infinite forward recurrence to finite windows but require **one common real number** in every error inequality. There is a sequence of anchors $k_\nu$ with $18k_\nu\le k_{\nu+1}\le19k_\nu$ having the following property. At each anchor write
$$
k=k_\nu,\quad m=\lfloor k/20\rfloor,\quad j=k-m,\quad b=k+\lfloor k/10\rfloor,\quad
L=\lfloor(\log_3 Q_k)/5\rfloor .
$$
Prescribe arbitrarily and simultaneously all $L$ trits of $2y$ starting at $i_k+1$ at every anchor. There is an irrational $5/2<y<3$ realizing them, and integer rows on each $[j-1,b+1]$ with the exact $Q'_k=Q_k$, both congruences modulo 6, positivity, strict increase, recurrence at $j,\ldots,b$, determinant on each adjacent pair and
$$
0<(-1)^t(Q'_t y-E'_t)<2/Q'_{t+1}\qquad (j-1\le t\le b).
$$
Any fixed finite initial prefix of $2e$ and fixed finite set of strict initialized error inequalities at $e$ may also be retained by starting sufficiently late. The anchor sequence can be chosen before prescribing the blocks. The rows are specified only on the indicated disjoint windows.

Indeed use §5 with $M=6$, $\alpha=1/20$, $\delta=3/20$, $\beta=1/5$, $D=\lfloor\delta\log_3 q\rfloor$. The two sums are $9/20$ and $3/4$. Choose sufficiently large good indices recursively in the indicated intervals, possible because at most logarithmically many indices up to any bound are exceptional. At each stage the proof of §5 gives a center $x'$ for the chosen early and late blocks. The entire closed neighborhood of radius $q^{-5/2}$ around $x'$ retains the required finite signed errors. In fact the slack on either side in real-number units is at least half of $2/(Q'_{b+1}Q'_{b+2})$ by the alternating differences as in §5, since successive magnitudes have ratio at most $1/6$. This is $q^{-11/5+o(1)}$ by §6 comparability. The late trit margin for $x'$ is at least $1/(4T3^L)-2/(qQ'_{k+1})$ in real-number units, larger than $q^{-5/2}$. The early margin satisfies the analogous bound with $s,D$ in place of $T,L$.

Start with a nonempty open interval about $e$ satisfying the requested finite initial data and $5/2<y<3$. Choose an early cylinder of length $1/(2\cdot3^D)$ in that interval, then use the construction. At each later step an entire early cylinder fits inside the preceding closed neighborhood, since its length is at most $q_{\rm previous}^{-27/10+o(1)}$, uniformly in the allowed ratio. For a grid of interval length $h$, any interval longer than $2h$ contains an entire closed grid cell. The new neighborhood lies inside the chosen cell by the early margin. Nested closed intervals now give a common $y$. It is irrational since the strictly nonzero errors at the anchors tend to zero, impossible for a rational with fixed denominator. Different prescriptions give different $y$.

The prescribed positions have lower density at least $1/95$. They form disjoint blocks whose starts satisfy $i_{k_{\nu+1}}/i_{k_\nu}\le19+o(1)$ and whose lengths are $(1/5+o(1))i_{k_\nu}$. Between consecutive starts the covered proportion first increases and then decreases, so it suffices to examine starts just before adding the new block. The preceding complete block alone gives the stated bound. Prescribing only zeros on these blocks precludes even simple ternary normality of $2y$, since a limiting zero frequency of $1/3$ would give the same frequency on blocks of length asymptotic to one fifth their starting offset by subtraction of prefix counts. This conclusion is solely about a constructed number.

**Overlap check.** Conversely if two such windows with distinct anchors have a common sufficiently large recurrence index $t$, their bounds for the same $y$ at $t$ force identical fractions there by the spacing argument of §6 with $U=1$ and zero distance. The determinant then identifies the preceding pair. Propagation through the union forces true denominators and a common integral translation of the true numerators. In $5/2<y<3$ that translation vanishes for large anchors by the anchor errors. Infinitely many overlapping pairs with both anchors tending to infinity therefore force $y=e$. The gaps in the construction are a substantive loss. Even on the one constructed orbit a positive lower density of prescribed outer trits leaves infinitely many places unconstrained.

It follows that the logarithmic order is sharp. For fixed $y\ne e$ in this interval all sufficiently large admissible anchors have pairwise disjoint recurrence intervals $[k-\lfloor k/20\rfloor,k+\lfloor k/10\rfloor]$. Two such anchors $k<\ell$ must satisfy $\ell/k\ge 22/19-o(1)$, giving the claimed upper bound by geometric growth. Conversely the constructed sequence has $k_{\nu+1}/k_\nu\le19$, hence at least a constant times $\log K$ anchors up to $K$. To guarantee $y\ne e$ for **every** prescription, choose the initial open interval to exclude $e$ while lying in the same finite-data neighborhood that contains it. The unmodified $e$ itself admits every sufficiently large anchor.



## 8. Exact checks and handoff

**Finite certificate.** Run [check.py](check.py) from this directory on Hail with the following commands.

~~~sh
python3 -I -B check.py > normal.log
python3 -I -B -O check.py > optimized.log
cmp normal.log optimized.log
sha256sum check.py normal.log optimized.log
~~~

Python 3.14.4, both executions and comparison exited 0. Source SHA-256 was `ba24f3d8e2802461594450371c6d8c188ca1d6a5474998689867af590cf19ba8` and both outputs had SHA-256 `ccf963f21fbf354af65daae241e3c82807087b7d174eb2f4488cbb2d0d554971`. All numerical inputs are inside the script. The explicit failure function stays active under optimization.

* For $2\le k\le100$ it checked the exact interval, parity and equal-tail convention, with 19,800 lattice cases and direct backward enumeration through $k=6$. First uniqueness depths at $k=80$ were 35 for each of $M=1,6,36$.
* The factorial series for $e$ through $n=200$ has tail strictly between 0 and $1/(n\cdot n!)$ by comparison with a geometric series. It certified all 2,756 initialized admissible cuts, with multiplicity over $2\le k\le40$. The trit counts were 681, 951 and 1,124. These overlapping cuts carry no frequency interpretation. Factorial Padé polynomials were compared to the recurrences for $0\le k\le40$ only.
* The joint search uses the middle-half margins in §5 and the whole CRT lift interval for integer part 5. At $(k,m,M,D,L)=(7,1,6,1,2)$ only 24 of 27 pairs passed that particular margin test. At $(8,1,6,1,2)$ all 27 passed, and at $(10,2,6,2,2)$ all 81 passed. For the last tuple the true early word is 10 in base three. The $(r,p)$ witnesses $(10622818205,1082998058577)$ and $(10622797655,1093747065933)$ give late 00 and 10 respectively. Consecutive fractions independently enclose each limit.
* A separate finite analogue of §7 places two windows with one backward step at anchors 8 and 30 on the same open interval excluding $e$. The later bracketing fractions lie strictly between the earlier ones. Interior points obey each pair's signed inequalities through the penultimate bracketing index by nesting of consecutive convergents. The illustrative sizes differ from the asymptotic schedule.
* The script tested the sumset bound in 3,119 divisor cases and explicitly rejected 1,965 resonant boxes. The small true-denominator test for $\sigma=\rho=1/5$ found no short resonances from $k=2$ to 15. Negative controls include the wrong determinant sign, a nonunit, the missing equal-tail endpoint, variable translates and a zero numerator predecessor if the lift and mod-6 condition are dropped. No asymptotic claim rests on these finite checks.

**Provenance and scope.** The T2 research worker developed these paper proofs and performed a self-check. Cross-model review is internal AI review, separate from human peer review. The T2 paper argument has no end-to-end Lean replay. See also [the dimension extension](Dimension.md). The pinned Phase 66 ZIP hash was 970cdccb57b0037640f78ed8df5292dc5a457160e556ac0908d4660017ce8244. In the supplied Phase 66 package, verify SHA256SUMS against the manifest hash above, then read Ternary.md and T2.md under Phase66/ alongside Checks-and-corrections.md. The loose files matched that manifest here. The arithmetic catalogue reported no data root. No external priority claim is made.

**Next test.** An actual arithmetic estimate must discriminate the one inverse $r_e^{-1}$ inside the cylinder of §2. The two-block and separated-window tests exclude replacing this task by arbitrary congruent inverses at logarithmically many separated anchors. More than logarithmically many finite windows on a common orbit identify $e$ already, so the remaining obligation is a trit crossing for that orbit. The controlled true prefix, a fixed omitted tail, and a prescribed positive lower density of positions are three distinct hypotheses.

The worker hashes refer to the pre-assembly copy. The packaged source drops a blank line at EOF. Use the final replay for its SHA-256.
