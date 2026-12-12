# Phase 61 · Which exits from the ternary 0022 cycle can omit 1?

**Open.** Full ternary alphabet recurrence for $\varphi=(1+\sqrt5)/2$ remains open. The results below leave `OB-02` and the previously unresolved individual trit recurrence questions for $\varphi$ and $\sqrt5$ open.

**Paper proof (with Finite certificate for the genuine-orbit witnesses, and External input for the final sentence).** All twelve exits of the odd-wide cycle occur in the genuine orbit after a complete rotation (certified explicitly on finite witnesses below). Six force a middle trit when the source has an odd-wide predecessor. Four of these exits give pairwise disjoint trit windows containing the full alphabet, so their count bounds every trit count from below. The six surviving exits each admit indefinitely many outer-only continuations in the phase model. Independently, a family of irrational outer-only words satisfies all four proportional two-cut subpower gcd bounds and escapes every fixed polynomial surface in either floor lift. For the actual Fibonacci numerators, the third route (using Corvaja–Zannier's `External input` below) rules out early returns at a fixed rational phase with displacement supported on a fixed finite set of primes.

## Baseline

Phase 46 `GF-410` **already proves that joint eventual omission is impossible in $(x,2x)$ for every ternary digit and every irrational $x$**. Phase 51 gives the quantitative inequality $T_3(N;x)\le 2C_1(N;x)+C_1(N;2x)$, where $T_3$ counts adjacent trit changes and $C_1$ counts ones in the prefix. For $x=\varphi$, $2x=1+\sqrt5$. Phase 56 makes full recurrence in $\varphi$ equivalent to recurrence of `1` in both named expansions. [Phase 46 classification](../phase46/w1-a-alternative-sonnet.md) · [Phase 51 counting bound, F2.2](../phase51/w1-f-synthesis-obligations-neon.md) · [Phase 56 equivalence](../../NormalityChecker/Phase56ClassicalRecurrence.lean)

At cut $n$, put $Q=3^n,\ P=\lfloor Q\varphi\rfloor,\ S=\lfloor Q\sqrt5\rfloor,\ u=Q\varphi-P,\ v=Q\sqrt5-S$. Write $c=\lfloor2u\rfloor,\ R=P^2\bmod Q,\ T=S^2\bmod Q$, using least nonnegative residues. The two norms are $F=Q^2+PQ-P^2$ and $E=5Q^2-S^2$. The wide band is $W=[4/81,1/2]$ for $T/Q$. The narrow band is $N=[0,1/20000]$ in the same coordinate. The set $A$ for $R/Q$ is the union of $(345,419)/1000,\ (669,709)/1000,\ (172,212)/1000$, where division scales both endpoints.

**Kernel-verified.** At $n\ge4$ in $W$, `goldenRatio_wide_band_parity` says precisely that the next two trits of $\varphi$ contain `1` iff $T$ is even. **Paper proof with External input.** Consecutive odd-wide cuts follow branches $1,3,4,2$ cyclically, reading rotations of `0022`. Their run length is $o(n)$ by prime-power approximation. At proportional cuts the four paired-norm gcds are $3^{o(n)}$ and each fixed nonzero polynomial has only finitely many zeros on either three-variable floor lift, by the classical $p$-adic Subspace Theorem, independently of $abc$. `BA-280` supplies irrational paths avoiding the phase model of $A\cup N\cup W_{\rm even}$. [Lean parity statement](../../NormalityChecker/Phase60Bridges.lean#L247) · [Phase 60 parity, floors and rational approximants](../phase60/w1-c-phi-ternary-astra.md) · [Phase 60 two-cut theorem and symbolic control](../phase60/w2-ex-ternary-cd-sol.md) · [Evertse, May 2011, Theorem 1.1 and prime-power example](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

## 1. Signed exits under the two genuine floor brackets

**Paper proof.** On $P\ge Q$ the strict bracket $0<F<2P-Q+1$ selects the unique genuine $P$. On $S\ge0$ the corresponding bracket is $0<E<2S+1$. At that cut
$$
 S=2P-Q+c,\qquad v=2u-c,\qquad E=4F-c(4P-2Q+c).
$$
Write primes for the successor cut, $a=P'-3P$ and $b=S'-3S$. Then $b=2a+c'-3c$,
$$
 F'=9F+3a(Q-2P)-a^2,\qquad E'=9E-6bS-b^2 .
$$
At an odd-wide source put $j=(E+T)/Q$, $r=T/Q$. In increasing $j$ the triples $(a,b,c')$ are $(0,0,0),(2,1,0),(0,1,1),(2,2,1)$, by the Phase 60 branch intervals. Thus $y=u'=3u-a$, and $v'=2y-c'$. Let $t_j=1,7,3,9$, respectively. Define the signed integer
$$
 X=10P+t_j,\qquad K=X^2-10QX-100Q^2
   =(t_j-10u)(10\sqrt5\,Q+t_j-10u).
$$
Positive $K$ places the genuine cut below the cycle centre $t_j/10$, and negative $K$ places it above. During a continuation $X'=3X,\ K'=9K$. Also $K\equiv3\bmod4,\ K\equiv t_j^2\bmod5$, and $K$ is a square modulo 81 for $n\ge4$. Hence the smallest *locally allowed* positive $K$ and negative magnitude $-K$ are $31,29$ for $j=1,4$, and $19,41$ for $j=2,3$, respectively. In particular all smaller signed approaches to the centres violating these bounds are excluded for the fixed root. These are lower bounds, without a claim of global attainment.

Use `L` for $T'/Q'<4/81$, `H` for $T'/Q'>1/2$, `E` for even-wide and `O` for odd-wide. For example `2L+` means successor branch 2 below the wide band and $K>0$ at the source. In each row the entries are ordered by increasing $u$. The bracketed integers give genuine **source** cuts with four preceding odd-wide cuts. Every cell occurs even after a complete incoming rotation.

- $j=1$ gives `2E+` [1975], `2L+` [25539], `3H+` [2940], `3O+` [1381], `3O−` [7442].
- $j=2$ gives `1H+` [15740], `1O+` [1380], `1O−` [7441], `1L−` [94025], `2H−` [10508].
- $j=3$ gives `4H+` [49883], `4O+` [1972], `4O−` [1571], `4L−` [7443], `5H−` [4657].
- $j=4$ gives `2O+` [1973], `2O−` [18190], `2L−` [58668], `3H−` [2814], `3E−` [1572].

For exhaustiveness write $d=E'/Q'$. The successor norm equation gives an exact test on the original floor integers that includes both endpoints, namely
$$
 d=3(j-r)-2b\sqrt5+(2bv-b^2/3)/Q,\qquad
 j'=\lceil d\rceil,\qquad T'/Q'=j'-d .
$$
The correction belongs to $[0,(b^2+2b)/(3Q)]$ since $b\le3v<b+1$. Intersect this enclosure with $4/81\le r\le1/2,\ Q\ge81$. For $j=1$ this gives $3/2\le d\le3-4/27$ exactly. For $j=2,3,4$ the lower and upper bounds are $3(j-1/2)-2b\sqrt5$ and $3(j-4/81)-2b\sqrt5+(b^2+2b)/243$. Splitting at integers and the two band edges gives the rows above before their sign split. Parity is $T'\equiv j'-c'\pmod2$. On each row $d=2\sqrt5\,v'-(v')^2/Q'$ increases strictly with $u$. At $u=t_j/10$ it is strictly inside the successor `O` cell for every $Q\ge81$. This proves the indicated sign ordering. The finite witnesses establish attainability using both strict floor brackets. The four `O` destinations are continuations. Each row has exactly three exits.

### Which exits allow a continued omission?

**Paper proof.** In addition to the two `E` exits, three non-wide exits force a middle trit. For the $j=2$ exit `2H−`, $1<d<3/2,\ c'=0$, hence $1/9<y<2/9$ and $y$ starts with `01`. For the $j=3$ exit `4L−`, $4-4/81<d\le4,\ c'=1$ gives $25/27<y<26/27$, so $y$ starts with `221`. For the $j=4$ exit `2L−` the analogous bounds $2-4/81<d\le2,\ c'=1$ put $19/27<y<20/27$, giving `201`. Each bound follows from $2\sqrt5(2y-c')-1/243\le d\le2\sqrt5(2y-c')$.

**The incoming edge eliminates one more exit.** Suppose $j=3$ was preceded by another odd-wide cut, necessarily branch 1 at $n-1\ge4$. Write $z=u_{n-1}$. The two zero trits give $y=9z$. Phase 60 gives $2z<2/9$. The wide lower threshold at the predecessor implies
$$
 y\le \frac{9}{4\sqrt5}\left(1-\frac4{81}+\frac4{81^2}\right)<\frac{26}{27}.
$$
On exit `5H−` we have $d>4,\ c'=1$, so $y>(1+2/\sqrt5)/2>25/27$. Thus $y$ again starts with `221`. At the isolated source $n=358$ the same signed exit instead starts with `2220`. A history-free exit rule would miss this distinction.

For a single source, the seven remaining cells have the following strict successor cylinders. Every tail in the indicated cylinder gives the designated phase test for every $Q\ge81$. The cuts shown realize those particular cylinders in $\varphi$.

- Source 1 gives `2L+` via `020000` at 469, and `3H+` via `0202` at 88.
- Source 2 gives `1H+` via `0002` at 319, and `1L−` via `00222` at 414.
- Source 3 gives `4H+` via `220000` at 228, and `5H−` via `2220` at 358.
- Source 4 gives `3H−` via `202` at 8.

Here is a finite rational proof of extendibility of the six remaining after an incoming run. Write $[l,h]$ for the closure of a listed cylinder of $y$ and set $u=(a+y)/3$. Bound $2\sqrt5 v-v^2/Q$ on an interval $[v_-,v_+]$ by $2\lambda_-v_- -v_+^2/Q_{\min}$ and $2\lambda_+v_+$, where $\lambda_-=\lfloor10^9\sqrt5\rfloor/10^9,\ \lambda_+=\lambda_-+10^{-9}$. This puts $u,y$ in the indicated strict cells. After $r$ inverse rotations the tail is its corresponding cycle centre plus $3^{-r}(u-t_j/10)$. For the six cylinders the same interval test puts the first four predecessors in their strict odd-wide cells with $Q_{\min}=3^8$. For $r\ge5$, the absolute displacement is less than $1/243$, and all four intervals of that radius about the centres are strictly odd-wide already with $Q_{\min}=81$. These checks allow any finite number of incoming rotations beginning at a sufficiently late cut and any infinite outer-only continuation of the given cylinder in the *phase model*. Irrational continuations are available. The preceding $o(n)$ restriction still applies to the genuine $\varphi$ orbit.

**A count in the named expansion.** Mark the four non-wide exits just proved to force a `1`, requiring an odd-wide predecessor for the `5H−` exit. Including the source trit $a$, the words they force in $\varphi$ are respectively `201`, `0221`, `2201` and `0221`. Their intervals of trit positions are pairwise disjoint. Two marked sources cannot be adjacent because their successors are non-wide. At separation at least two, every nonempty overlapping suffix of one word would be `1`, `21` or `01`. None is a prefix of a listed word. If $M(J)$ counts marked sources in $4\le n\le J$, each of the three trits therefore occurs at least $M(J)$ times in the first $J+4$ trits of $\varphi$. In particular cofinal marked exits alone imply full recurrence.

**Conditional target with a strict increase in phase length.** At an initial cut $s\ge12$, take the old union of $A,N,W_{\rm even}$ at offsets $0,1,2$, and also accept a marked exit from $s+1$ to $s+2$, using $s$ for the required predecessor. Its phase length is greater than $579633/10^6$. Two disjoint intervals in $u_s$ already add $4/6561$ beyond the entire old three-cut union. In the initial phase coordinate they are
$$
 [229,230]/2187,\qquad [691,692]/6561 .
$$
The branch sequences on their closures are respectively $1,3,4$ and $1,3,5$. Both start with two odd-wide phases. In the first interval the terminal $T/Q$ lies strictly between $6364/10^6$ and $43173/10^6$. In the second it lies strictly between $981825/10^6$ and $994096/10^6$. Both give the word `0221`. On all three cuts the narrow band and all three $A$ bands are missed. These comparisons follow from the interval enclosure above with $Q_{\min}=3^{12+i}$ at offset $i$ and the affine transport $u\mapsto3u-a$. The source cuts $s+1=7443,4657$ realize the respective cylinders. Adding their lengths to the Phase 60 lower bound $579024/10^6$ gives the stated bound. Cofinal membership for the actual orbit is open. [Phase 60 union bounds](../phase60/w1-c-phi-ternary-astra.md)

**Test against `BA-280`.** Put $I=[9/13,3/4]$. In every concatenation of `02` and `002` the four phase intervals are $I/3,I/9,(2+I/3)/3,(2+I/9)/3$. Only the second and fourth are wide for $Q\ge3^{12}$, and both are odd and lie below their centres. The double-zero return reads branch 2, branch 1, then the exit `3H+` into $I/3$. Truncating the start can omit the first branch 2. No string in this family requires any of the prohibited exits; all miss the phase versions of $A,N,W_{\rm even}$. The verifier encloses all four interval images. The signed norm lower bounds do not remove their subintervals, which stay a fixed distance below the corresponding centres. [Phase 60 construction, section 4](../phase60/w2-ex-ternary-cd-sol.md)

## 2. A fixed surface on one avoiding class, and counterexamples to forcing either obstruction from the language

**Paper proof with the Phase 60 External input.** Fix an initial cut $b$, its scale $q_0=3^b$, and its prefix $P_b$. Suppose the two successive length-$s$ words after $b$ have integer values $w-e,w$. Let $m=b+s,\ n=b+2s,\ B=3^s,\ X=P_n,\ Y=3^n,\ W=w$. Then
$$
 \big(q_0(X-W)-P_bY\big)^2=q_0Y(W-e)^2.
$$
Indeed $P_n=B^2P_b+B(w-e)+w,\ Y=q_0B^2$. For any fixed finite set of signed defects $e$, this is a finite list of nonzero polynomials at proportional cuts. Phase 60 therefore excludes unbounded such $s$ for $\varphi$. Inside `BA-280` there are irrational words with these echoes already at $e=0$. For example start with a finite token word containing both tokens, double it at stage $i$, then append $i$ copies of `02` and one `002`. The nested prefixes have arbitrarily long squares and unbounded runs of short gaps between double-zero gaps, with infinitely many such gaps. The tail is aperiodic and every odd-wide run has length at most two. The fixed root rules out this entire family. The exact-square case is also covered by the prior repetition theorem. [Phase 60 surface exclusion, section 2](../phase60/w2-ex-ternary-cd-sol.md) · [Phase 59 variable-period bound](../phase59/w2-ex-ternary-a1c2-astra.md)

**Paper proof.** In the other direction there is a probability-one family of irrational outer-only paths satisfying *simultaneously* the following two assertions for every $0<\varepsilon<1/2$ and $\varepsilon n\le n-m\le(1-\varepsilon)n$.

1. For all four choices $U,V$ from the two norm polynomials, $\gcd(|U_m|,|V_n|)=3^{o(n)}$ uniformly.
2. For either floor sequence $X_i=P_i$ or $S_i$, each nonzero $H\in\mathbb Q[X,Y,W]$ vanishes at only finitely many $(X_n,3^n,X_n-3^{n-m}X_m)$ in this range.

Let $x$ have integer part 1 and fractional trits obtained by independently choosing the five-trit words `02002` and `00202` with equal probabilities. Each is a concatenation of the two allowed tokens. Set $P_i=\lfloor3^i x\rfloor,\ S_i=\lfloor3^i(2x-1)\rfloor$ and evaluate the *same* $F_i,E_i$ polynomials on these exact integer floors. The carry and all polynomial transport identities hold. Point masses are zero since the choices are independent and uniquely readable in five-trit groups. Almost every $x$ is irrational.

For all sufficiently large $i$, $v_3(P_i)\le2$, since zero runs have length at most two. If $c_i=0$, $S_i=2P_i-3^i$ has the same 3-adic valuation. If $c_i=1$, the next trit is 2 and the preceding trit is 0, so $S_i\equiv1\bmod3$. Thus the 3-parts of both norm polynomials divide $3^4$. The 2-parts divide 4 since $F_i$ is odd and $E_i$ is odd or $4\bmod8$. The 5-parts divide 5 from $4F_i=5Q^2-(2P_i-Q)^2,\ E_i=5Q^2-S_i^2$. If $d$ is coprime to 30, either terminal polynomial, on either prescribed carry, has at most $2^{\omega(d)}$ roots in $P_n\bmod d$. Indeed the change to $2P_n-Q$ or $S_n$ is invertible, and a square root of the unit $5Q^2$ has at most two lifts modulo each odd prime power. Here $\omega(d)$ counts distinct prime factors.

Fix $\delta>0$. A gcd at least $3^{\delta n}$ supplies a divisor $d$ of $|U_m|$, prime to 30 and at least $3^{\delta n}/1620$. Condition on the blocks through cut $m$, including the block containing the next trit to fix $c_m$. Both initial norms are nonzero integers of size $O(9^m)$. The number of their divisors and the maximum of $2^{\omega(d)}$ have size $\exp(o(n))$ uniformly. For the divisor count use the product $\prod_{p^a\parallel N}(a+1)$. The primes below a fixed $K$ contribute at most $(1+\log_2 |N|)^K$, the larger primes contribute at most $|N|^{\log_K2}$, and $K$ may increase after taking the upper limit.

Take the last $r$ whole independent blocks before $n$, avoiding the conditioned blocks and with $3^{5r}\le d$. We can take $r\ge \min(\varepsilon,\delta)n/5-O(1)$. Condition also on all other blocks, including any block determining $c_n$. If $n$ ends a block, the next trit is the fixed leading zero of the next block. The variable portion gives $2^r$ distinct integers in $[0,3^{5r})$. The fixed suffix multiplies differences by a power of 3, a unit modulo $d$. Hence all $2^r$ options are distinct modulo $d$. For each candidate divisor the probability of divisibility is at most $2^{\omega(d)-r}$. Summing the bounds over divisors, the four norm pairs and at most $n$ choices of $m$ gives a summable exponential bound in $n$. The union bound on the tail of this series proves the first assertion. Intersect over rational positive $\varepsilon,\delta$ to obtain all the stated parameters. The argument uses the initial norm at $m$ and the terminal norm at $n$. Carry zero at a single cut gives the automatic identity $E_m=4F_m$.

For the second assertion fix $H$ of degree $d_0$. Except for finitely many $n$, $G(Z,W)=H(Z+W,3^n,W)$ is a nonzero bivariate polynomial. At most $d_0$ values of $Z$ can make it identically zero in $W$, by a nonzero coefficient polynomial. Set $Z=3^{n-m}X_m$. Leaving whole blocks before $m$ free and conditioning on the boundary blocks gives at least $2^{m/5-O(1)}$ equally likely distinct $X_m$. The companion map is injective on these options since its carry is fixed. Outside the exceptional $Z$, $G(Z,W)$ has at most $d_0$ roots. With the prefix fixed, at least $2^{(n-m)/5-O(1)}$ distinct block values $W$ are equally likely by the same argument. For the companion one may fix both boundary carries, since $W_S=2W_P+c_n-3^{n-m}c_m$. Summing the two exponentially small probabilities over proportional pairs works as before. Rational polynomials are countable, so a single path satisfies all exclusions simultaneously.

**Scope of the obstruction.** These paths have the actual floors of $x,2x-1$, the same ternary transport, the `BA-280` phase exclusions, and the two displayed arithmetic upper conclusions. The fixed-root real bracket distinguishes them. Both norms are positive here since $1<x<4/3$. In fact $F_i/3^{2i}\to1+x-x^2\ne0$ for $x\ne\varphi$, whereas the true bracket requires $F_i=O(3^i)$. Likewise the off-root raw square residues need not equal the phase functions with coefficient $\sqrt5$. The construction therefore disproves a language-only implication to a large gcd or a fixed surface. A contradiction using both sustained avoidance and the *genuine* size/sign of the two norms remains open. The construction can also start after any specified finite genuine joint prefix. Its two floor cells have an open intersection around $\varphi$, so take a smaller ternary cylinder wholly inside their intersection and strictly below $\varphi$, then append the random blocks. The fixed prefix changes the number of free blocks by only a constant. Both lower norm signs persist and eventually the upper floor bracket fails.

## 3. Signed Fibonacci placements and the reduced grid

**Paper proof.** Let $B=F_k^{\rm Fib},\ A_k=F_{k+1}^{\rm Fib},\ H_k=2A_k-B=L_k$, with $F_0^{\rm Fib}=0,\ F_1^{\rm Fib}=1$. The companion convergent is $H_k/B$. Put $z=\{QA_k/B\}$ and $e=Q(\varphi-A_k/B)$. Cassini and conjugation give
$$
 e=\frac{2(-1)^{k+1}Q}{B(H_k+B\sqrt5)},\qquad
 |e|<\frac{2Q}{B(H_k+2B)} .
$$
The companion error is $2e$. For $k\ge3,\ H_k\ge2B$. On $Q\le B^2/100$ the one-sided budget is at most $1/200$. The following are two explicit sufficient early placements for $n\ge4$.

- If $23/40\le z\le7/12$, then $57/100\le u\le7/12+1/200$, $c=1$ and $v=2u-1$. The companion is on branch 1, $T$ is even and $T/Q$ is more than $1/10$ from both endpoints of $W$.
- If $27/100\le z\le28/100$, then $53/200\le u\le57/200$, and $R/Q=1-\sqrt5\,u+u^2/Q$ is more than $1/200$ from both endpoints of $(345,419)/1000$.

In both cases $z$ and $\{2z\}$, shifted in the prescribed sign by at most $1/200,1/100$, stay more than $1/10$ from a floor boundary. Thus both rational floors agree with the genuine ones. The raw margins follow by substitution with $Q\ge81$. In the first case $v$ satisfies $7/50\le v\le53/300$, so $1-2\sqrt5\,v+v^2/Q$ lies strictly between $4/81+1/10$ and $1/2-1/10$. For the Phase 60 full-alphabet consequence at an $A$-hit use $n\ge10$. This gives a test before floor agreement can expire even if a particular convergent has a longer accuracy window.

**Finite certificate.** For each $k\le480$ we tested the last six cuts up to $3^n\le B^2/100$, clipping to $n\ge4$. Odd $k$ give 41 $A$ and 3 even-wide index/cut pairs. Even $k$ not divisible by 6 give 26 and 3. Pell indices $k=6s$ give 11 and 2. For example $k=464,n=400$ certifies even-wide at the last permitted cut, and $k=456=6\cdot76,n=388$ certifies even-wide five cuts before it. At $k=444=6\cdot74,n=382$ the $A$-window has positive signed margins one cut before the cutoff. The counts allow different indices to certify the same cut. At Pell indices the representation $(2+\sqrt5)^{2s}=p+q\sqrt5$ gives $B=2q,\ H_k=2p,\ A_k=p+q$, so the two tests use the specified Pell numerator.

### A fixed smooth grid displacement cannot place infinitely many returns

**Paper proof with External input.** Put $v_3(B)=v,\ D_0=B/3^v$, and fix $C>0$ and a rational target $a/b\in[0,1]$ with $b>0$. For $v\le n\le Ck$, put $j=n-v$. In either rational coordinate take the actual numerator
$$
 h=[t\,3^j A_k]_{D_0},\qquad
 t=1\ \text{for }\varphi,\quad t=2\ \text{for }\sqrt5,\qquad
 D=bh-aD_0 .
$$
The brackets mean least nonnegative residue. The representation with $t=2$ keeps a possible common factor 2 in the grid. For **every fixed finite prime set** $\mathcal P$, for all sufficiently large $k$ and every such $n$, $D\ne0$ has a prime factor outside $\mathcal P$. In particular $D_0\,|h/D_0-a/b|\to\infty$ uniformly. This rules out copying either edge, a rational centre, or any fixed rational interior point with bounded signed error measured in grid spacings. It also rules out a displacement supported on any prescribed finite set of primes, regardless of its size. The allowed interval for a forcing hit has positive width.

Here are the details of the exceptional signs. Cassini gives $A_k^2\equiv(-1)^k\bmod B$. The Fibonacci recurrence modulo 3 has period 8 and $3\mid B$ exactly for $4\mid k$. For $k=4l$, with Fibonacci matrix $M=\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$, $M^4=2I+3M$. In its $l$th power the off-diagonal term $3l2^{l-1}$ has valuation $1+v_3(l)$. For $i\ge2$, the $i$th binomial term has valuation at least $i+v_3(l)-v_3(i)>1+v_3(l)$. Thus $3^v\le3k$, and $\log D_0=k\log\varphi+O(\log k)$.

Put $b_0=bt,\ g=\gcd(b_0,D_0)$. Since $3A_k$ is a unit modulo $D_0$, $\gcd(D,D_0)=g$. In particular $D=0$ would give $D_0\le b_0$. For the other cases
$$
 D/g\equiv (b_0/g)3^j A_k \pmod{D_0/g},\qquad
 V=(-1)^k b_0^2\,3^{2j}/D^2\equiv1\pmod{D_0/g}.
$$
Both numerator and denominator of $V$ after dividing their displayed squares by $g^2$ are units at every prime dividing $D_0/g$. Take $U=\varphi^{4k}$. The identity $\varphi^{2k}-(-1)^k=\sqrt5 B\varphi^k$ gives $U\equiv1\bmod B$ in the quadratic integer ring. If $D$ had only primes in $\mathcal P$, then $U,V$ would be units outside the fixed places above $3b_0$, $\mathcal P$, and infinity. Both heights are $O_C(k)$ since $|D|=O_b(D_0)$. When $V\ne\pm1$ it is a rational number of nonunit absolute value, while $U>1$ has norm 1. They are multiplicatively independent. The finite-place contribution from primes over $D_0/g$ to the logarithmic common divisor of $U-1,V-1$ is at least $\log(D_0/g)$, using normalized absolute values. Corvaja–Zannier, Proposition 2, (2.8), bounds this by $\eta\max(h(U),h(V))$ for all but finitely many independent pairs, for each $\eta>0$. Distinct $k$ give distinct $U$. Taking $\eta$ sufficiently small contradicts $\log(D_0/g)\sim k\log\varphi$. This is the same external theorem used for the earlier Pell full-period obstruction, here applied to a rational grid displacement. [Corvaja–Zannier, arXiv:math/0311030v2, Proposition 2, p. 7](https://arxiv.org/pdf/math/0311030v2#page=7) · [Earlier Pell order deduction](../phase58/w1-a2-pell-convergents-astra.md)

If $V=-1$ its congruence forces $D_0/g\mid2$. If $V=1$ then $k=2l$ and $D=\sigma b_0 3^j,\ \sigma=\pm1$. Hence $A_{2l}\equiv\sigma\bmod D_0/g$. The factorization $B=F_l^{\rm Fib}L_l$ and the identities
$$
 A_{2l}\equiv(-1)^l\bmod F_l^{\rm Fib},\qquad
 2A_{2l}\equiv-2(-1)^l\bmod L_l
$$
exclude this case. The first follows from $F_{2l+1}^{\rm Fib}=(F_{l+1}^{\rm Fib})^2+(F_l^{\rm Fib})^2$. The second uses $2A_{2l}=L_{2l}+F_{2l}^{\rm Fib}$ and $L_{2l}=L_l^2-2(-1)^l$. Since $B\mid g3^v(A_{2l}-\sigma)$, the sign opposite to $(-1)^l$ would give $F_l^{\rm Fib}\mid2g3^v$. The other sign would give $L_l\mid4g3^v$. Both left sides grow exponentially in $l$, whereas $g3^v=O_b(k)$. This disposes of every exceptional subgroup case used here.

**Open.** At $n\ge v$ the placement problem is the inequality on the least residue $[3^{n-v}A_k]_{D_0}/D_0$ in the two stated intervals. The period is ${\rm ord}_{D_0}(3)$ for the first coordinate and ${\rm ord}_{D_0/\gcd(2,D_0)}(3)$ for the second. The same common-divisor theorem with $V=3^d$ rules out $d=O(k)$ for either full period as $k\to\infty$, because the modulus has logarithm asymptotic to $k\log\varphi$. A whole period cannot fit before the $O(k)$ cutoff. The smooth-displacement theorem explains why a repeatable exact lift to a fixed rational target also fails on *every* subsequence. The required placement in an interval of positive width for the specified numerator is still open. On a `BA-280` avoiding phase, the first proposed arc and its error enlargement lie within the one-trit cylinder `1`, and the second within the cylinder `021`. Signed transfer would therefore exclude such a cut, but `BA-280` supplies no actual Fibonacci numerator or reason it must reach either arc.

## Wave II handoff for W1-H and cross-track exchange

- **W1-H, signed exits.** At an odd-wide source store $(n,j,a,b,c',K,T',j')$ and the predecessor's wide flag. Test `5H−` at 358 against `5H−` at 4657. Only the latter is preceded by a full turn, and its successor starts with `221`. Compare the six surviving labels after an incoming turn with their true-floor witnesses above. One remaining question is whether the genuine orbit can keep returning through the positive branch-1 exit realized by `BA-280`, interspersed with cuts outside $W$.
- **Two-cut exchange.** Use the explicit surface with signed defect $e$ for bounded word differences after a fixed prefix. For a proposed general lower bound, apply the five-trit construction before counting prime factors. Its surviving sample paths have both upper conclusions on *all* proportional pairs. A step capable of distinguishing $\varphi$ must recover information such as $0<F<2P-Q+1$ after the cut separation, beyond the carry and the alphabet.
- **Fibonacci/Pell exchange.** Store $k,n,v,D_0,[3^{n-v}A_k]_{D_0}$, the sign of $e$, both raw margins and the signed grid defect. For $k=456,n=388$ the convergent lies above $\varphi$. The positive-width placement requires an inequality for the actual early residues. Neither copying a bounded displacement nor fitting a full period can establish it.

## Exact verification receipt

**Finite certificate.** [Standalone verifier](../../scripts/phase61_w1_b_phi_astra.py) · Phase 60 receipt and Phase 61 base `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43`. The parity note, two-cut note and Lean bridge at this checkout have SHA-256 hashes `5373264bff6ca67c1bcbe99b3a5f5ec1c6c2073b1ee821109b08fb21e442010e`, `0a8ed6660f1d1d4a19ec808acfbc8bbf1aaff9055d679bdc2da111f6651081f7` and `f0d93363df77e1ca927232f76be407439841b0c5be0cf5f708c99198244cd571`, respectively.

The exact scan checks both floor brackets, both norm transports and every signed label for $4\le n\le1600$, including 312 odd-wide sources. Twenty separately specified true-floor witnesses check the complete incoming rotation, with maximum source 94025. Exact cylinder bounds and direct extraction from a 10,000-trit prefix check the seven single-source surviving cases. The symbolic controls cover 1,664 small-prime valuation cuts in six-block words, 160 prime-power/CRT root bounds, 60 injectivity checks and 1,131 signed echo evaluations. The Fibonacci run verifies 5,598 grid congruences and both true floors on every reported core hit. The asymptotic results use the proofs above.

    python -I -B scripts/phase61_w1_b_phi_astra.py
    python -I -B -O scripts/phase61_w1_b_phi_astra.py

The same 20,077 script bytes ran on Windows CPython 3.13.13 and Hail Linux x86-64 CPython 3.14.4, using an in-memory file on Hail. All four runs exited zero, had empty stderr, and emitted identical 884-byte LF stdout. Script SHA-256 `618edd416b4fa4d42495f9e580817cc75ef64793c0098d2095575369e38034f6`. Stdout SHA-256 `f9d2635d9c0ab55af681702d974ac950ed31a05b81ffda0fcaa63e6636d008d3`. The embedded AST audit checks for floating/complex literals, constructors, true division and assertions, with eight negative fixtures. The external source statements and their use here were checked against the linked texts. The new arguments received a self-review. Cross-model review is not independent human peer review.
