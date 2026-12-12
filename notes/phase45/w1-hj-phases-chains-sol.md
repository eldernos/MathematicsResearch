# Polynomial-phase orders and digit laws for divisibility chains

Phase 45 · Campaign VII · Tracks H1–H5 and J1–J4

A quadratic phase with irrational leading coefficient has exact binary normality order four precisely when the fractional part of four times its leading coefficient equals $1/\sqrt{12}$ or $1-1/\sqrt{12}$. Every other irrational-leading quadratic phase has exact binary order three. In a different direction, every strict divisibility-chain Lambert constant has a continuous, full-support orbit law and a convergent extreme discrepancy strictly between zero and one. An explicit recurrence gives the exact number of occurrences of a word in any prefix. Three families of dyadic Stoneham polynomial degrees, $3\cdot1103^r$, $3\cdot2089^r$ and $3\cdot178481^r$, retain denominators for every $r\ge0$.

Write $\{x\}=x-\lfloor x\rfloor$, and count words at overlapping start positions unless stated otherwise. Order $k$ means that every length-$k$ word has frequency $b^{-k}$ and the next length fails. Order zero means failure of simple normality. The discrepancy is the extreme interval discrepancy in the [research objectives](../../docs/research-objectives.md). The written arguments carry the label **Paper proof**. Exact finite outputs carry **Finite certificate**. Unproved inputs are marked **Conditional** or **Open**. Cross-provider AI review is not independent human peer review. [Phase 44 registry](../../docs/registry/GF.toml) · [Exact replay](../../scripts/phase45_hj_phases_chains_sol.py)

## 1. Polynomial phases and quasipolynomial constructions

**Theorem 1.1 (exact coefficient criterion, H1). Paper proof.** Let $Q\in\mathbb R[X]$, and define $d_n=\lfloor b\{Q(n)\}\rfloor$. Let $d\ge1$ be the highest degree with irrational coefficient $\alpha$. Write $Q=P+R$, where $R$ contains the terms above degree $d$, and choose an integer $M\ge1$ clearing the denominators in $R$. For $L>d$, use the integer interpolation coefficients
$$
 A_{ji}=\sum_{i\le s<d}(-1)^{s-i}{j\choose s}{s\choose i},\qquad B_j={j\choose d}
 \quad(0\le i<d,\ 0\le j<L).
$$
For $a\in\{0,\ldots,M-1\}$, put
$$
 \rho_{a,j}=R(a+j)-\sum_{i<d}A_{ji}R(a+i),\qquad
 X_{a,j}(u)=A_j\cdot u+B_j\{b\,d!\alpha\}+b\rho_{a,j}.
$$
In the second formula one can instead use $b\{d!\alpha\}$ in place of $\{b\,d!\alpha\}$, and apply the corresponding common permutation of the classes below. For $v\in(\mathbb Z/b\mathbb Z)^{L-d}$, compute
$$
 C_L(v)=\frac1M\sum_{a=0}^{M-1}
  \mathrm{vol}_d\{u\in[0,1)^d:\lfloor X_{a,j}(u)\rfloor\equiv v_{j-d}\pmod b\ \ (d\le j<L)\}.
$$
Then the exact order is $k$ if and only if $C_k$ is constant and $C_{k+1}$ is nonconstant. For $L\le d$ take $C_L$ to be constant on a singleton. The frequency of a length-$L$ word $w$ is $b^{-d} C_L((w_j-A_j\cdot w_{<d})_{j\ge d})$, with the same common class permutation when using the fractional phase convention in the display. When every nonconstant coefficient is rational the digit sequence is periodic with period dividing a common denominator, and the exact order test at every length is the cyclic count test. That test includes an irrational constant term.

*Proof.* On the progression $n\equiv a\bmod M$, the vector of the first $d$ phases of $P$ is Haar-uniform by the first nonzero moment argument and polynomial Weyl. The rational phases $R(n+j)$ are fixed modulo one on the progression. Newton interpolation now gives the remaining phase at $j$ as $A_j$ times the first $d$ phases of $Q$, plus $B_j d!\alpha+\rho_{a,j}$. Write those first phases as $(w_{<d}+u)/b$. Integer linearity gives the claimed congruence. Each box boundary lies in a finite union of affine hyperplanes, so the box limits follow from the Haar limit. The code for a rational polynomial is periodic because $M\mid (n+M)^j-n^j$. If $d\ge1$, the first digit is uniform, which ensures that the coded expansion is greedy. In the periodic case an all-$(b-1)$ sequence is recoded as the greedy expansion of 1 and still has order zero. [GF-341 Weyl and interpolation proof](../phase44/w1-wildcard-sol.md)

This gives a finite symbolic classification for every $b,d,M$ and each rational coefficient class above the last irrational degree. Enumerate the lifts of the strips defining $C_L$. Each potential vertex is affine in $\tau=\{b\,d!\alpha\}$ with rational coefficients. Its slacks change sign only at finitely many rational cuts. On each open cut interval, feasibility and face incidences stay fixed. Triangulate with a fixed vertex order, and sum determinants. Each class mass is then a rational polynomial of degree at most $d$. The equality tests in Theorem 1.1 are simultaneous polynomial zero tests on that interval. At a rational cut take the common continuous value, since each strip boundary is null even at the cut. Only finitely many lengths need to be tested. For each progression at most
$$
 R_L=\sum_{j=0}^{d}\binom{L+b(2^d-1)L^d}{j}
$$
regions of positive volume occur, by the affine hyperplane bound of GF-341. The first doubled length with $b^L>M R_L$ fails. Consequently the symbolic classification also covers transcendental phases, where a nonzero rational polynomial cannot vanish. For a fixed rational coefficient class the phase set of any given order is a finite union of rational-cut intervals and algebraic points with the prescribed endpoints included when their tests pass. The common period and residues of the rational part are the entire input from the higher coefficients.

For example, in binary take $Q(n)=\alpha n+n^2/4$ with irrational $\alpha$. Its two progression classes have first differences $\alpha+1/4$ and $\alpha+3/4$ modulo one. The overlap of the zero interval and its translate by $t$ has length $1/2-\min(\{t\},\{-t\})$. The two overlaps sum to $1/2$, since the translations differ by $1/2$. Their average is $1/4$, and the uniform marginals give pair uniformity. At offsets 0 and 2 the rational quadratic phases agree modulo one, so the overlap is the single value at $2\alpha$. It is $1/4$ only when $2\alpha\equiv\pm1/4\pmod1$, which is impossible. The exact order is two.

**Lemma 1.2 (arithmetic tests for the table). Paper proof.** For an irrational-leading degree-$d$ phase a nonconstant Fourier frequency $h$ survives Weyl only if $\sum_j h_j j^s=0$ for $0\le s<d$. Call it visible if every nonzero entry is nonzero modulo $b$. Absence of a visible frequency implies uniformity, since a nonzero multiple of $b$ has zero Fourier integral on every digit interval. Product Fejér approximation passes the conclusion to boxes. On $d+1$ positions the primitive relation is the vector obtained by clearing denominators of $1/\prod_{u\ne t}(t-u)$. A visible such vector proves failure by the one-relation theorem of GF-341 applied to that marginal. The corresponding phase offset is irrational since its $d$-th moment is nonzero. In particular the exact order is $d$ whenever no interior binomial coefficient $\binom di$ is divisible by $b$. This resolves every radix above the largest binomial coefficient at that degree. [GF-341 slice criterion and box approximation](../phase44/w1-wildcard-sol.md#2-the-one-relation-divisibility-test)

For a larger support $S$, take the full integer kernel of the moment equations. Impose a row of moment constraints by Bézout column operations on a lattice basis, taking the row to $(g,0,\ldots,0)$ and dropping the pivot. The changes have determinant ±1, so the resulting lattice is saturated. A visible relation of exact support $S$ exists precisely when some combination of the new basis with coefficients in $\{0,\ldots,b-1\}$ has every coordinate nonzero modulo $b$. This works at composite radices without modular division. A translated support has the same moments condition and the same $d$-th moment. Searching supports containing offset zero therefore suffices.

**Finite certificate.** These are the explicit constant-order cells and lower bounds returned by Lemma 1.2 and Theorem 1.3. Each entry labelled $k+$ guarantees order at least $k$. The full coefficient criterion of Theorem 1.1 applies beyond that lower bound. The test for cubic phases at every radix gives order four at $b=3$ and order three elsewhere. The separate geometric computation at $b=d=2$ gives the split in Theorem 1.3.

| Degree | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 3 or 4 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 3 | 3 | 4 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| 4 | 7+ | 5+ | 5 | 4 | 5 | 4 | 4 | 4 | 4 | 4 | 4 |
| 5 | 7+ | 5 | 5 | 7 | 5 | 5 | 5 | 5 | 6 | 5 | 5 |
| 6 | 7+ | 8+ | 7+ | 8+ | 7 | 6 | 6 | 6 | 7 | 6 | 6 |
| 7 | 7 | 8+ | 7 | 8 | 7 | 10 | 7 | 7 | 7 | 7 | 7 |

**Theorem 1.3 (binary quadratic phase classification). Paper proof.** Put $\tau=\{4\alpha\}$. Every triple at distinct offsets is fair, by the three-entry primitive relation whose sum is zero. Flip the digit at offset $j$ when $\binom j2\lfloor4\alpha\rfloor$ is odd, so the strip calculation uses $\binom j2\tau$ as its phase offset. Write $P(0000)$ for the limiting mass of the all-zero word after these flips. The length-four law is determined by this mass, or equivalently by its single four-coordinate Walsh coefficient. The rescaled excess $4\bigl(P(0000)-1/16\bigr)$ equals
$$
 \begin{cases}
 1/12-\tau^2 & 0\le\tau\le 1/3,\\
 2\tau^2-2\tau+5/12 & 1/3\le\tau\le2/3,\\
 -\tau^2+2\tau-11/12 & 2/3\le\tau\le1.
 \end{cases}
$$
The two exceptional values in the headline are the only roots in these intervals. For the marginal at offsets $0,1,3,4$ and $\tau\in[1/6,1/2]$, the corresponding rescaled excess is $3\tau^2-2\tau+1/4$. At the first exceptional value it equals $1/2-2\tau\ne0$. Negating the phase and permuting digits replaces $\tau$ by $1-\tau$ and preserves uniformity, proving failure at length five also at the other root.

For a rational replay of the areas, condition on the first two digits being zero and scale the rising phases to $(x,y)\in[0,1]^2$. For each further offset $j$, clip the square by $2m\le jy+(1-j)x+\binom j2\tau\le2m+1$ for every integral lift $m$. Sum the shoelace areas. Breakpoints occur when three boundary lines are concurrent, including the square sides. The moving strip boundaries with a common normal have constant separation. Between consecutive rational breakpoints the shoelace result has degree at most two, so values at the endpoints and midpoint identify it exactly by continuity and interpolation. The verifier checks the coefficient lists and the nonzero algebraic witness. [Exact area replay](../../scripts/phase45_hj_phases_chains_sol.py)

**Theorem 1.4 (interleaved rotations, H2). Paper proof.** Fix $b\ge2$, $k\ge1$, and choose $\alpha_0,\ldots,\alpha_{k-1}\in(0,1/(2b))$ with $1,\alpha_0,\ldots,\alpha_{k-1}$ rationally independent. At step $n$ emit the $k$-word with digits $\lfloor b\{n\alpha_i+\beta_i\}\rfloor$ for $i=0,\ldots,k-1$ and then repeat that word once. Equivalently the phase at index $2kn+r$ is $n\alpha_{r\bmod k}+\beta_{r\bmod k}$. This gives an aperiodic exact-order-$k$ radix expansion for arbitrary real $\beta_i$. Such slopes exist, for example by using distinct prime square roots scaled by one sufficiently small positive rational.

In a fixed start class modulo $2k$, every window of length at most $k$ uses distinct rotation coordinates, with a fixed shift of each coordinate. Torus Weyl thus gives independent uniform digits in the limit. In a length-$(k+1)$ window the endpoints are the same digit for the first $k$ start classes. For start classes in the second copy they have a common coordinate advanced by $\alpha_i$, so their equality probability is $1-b\alpha_i$, by counting the disjoint boundary strips of width $\alpha_i$. Averaging gives $1-b\sum_i\alpha_i/(2k)>3/4$, exceeding $1/b$. Each individual rotation coordinate, read on its progression, takes both digits adjoining any cut with positive density. For any proposed period of the full sequence, take a common multiple of that period and $2k$; the irrational rotation moves by a nonzero phase, and some digit interval has symmetric difference of positive length with its translate. This contradicts periodicity even after a finite transient.

## 2. Mixed clocks, theta and Euler operators

**Theorem 2.1 (rational discrepancy of algebraic frequency fields, H3). Paper proof.** Use the mixed-clock hypotheses of GF-289 and GF-332. Let $\mu_v$ be the rational head mass at $v/d$, $0\le v<d$, with $d$ coprime to the radix, and let $z\in[0,\mu_0]$ be the positively oriented mass at zero. In the real interval the law has mass $z$ at 0 and $\mu_0-z$ at 1, and mass $\mu_v$ at $v/d$ for $v>0$. For $1\le v<d$ set $s_v=\sum_{1\le j<v}\mu_j-v/d$, and define
$$
 \mathcal S=\{0,-\mu_0\}\cup\{s_v,\ s_v+\mu_v:1\le v<d\}.
$$
Then $D^-=D^+=\max\mathcal S-\min\mathcal S\in\mathbb Q$. In particular this number is independent of the arithmetic field of $z$. It is at least $\max_v\mu_v$, with equality $1/d$ whenever all head masses equal $1/d$, regardless of orientation. The minimum is sharp among laws on this grid. Every extreme word at every fixed length generates $\mathbb Q(z)$; the interior words have rational frequencies. Thus an irrational $z$ forces order zero even at the minimum discrepancy $1/d$.

*Proof.* The cylinder law of GF-332 applies, and the orbit measure on $[0,1]$ converges with the indicated orientation by squeezing each interior interval and separating the neighborhoods of 0 and 1. On an open gap between consecutive atoms $F(x)-x$ has slope $-1$. Its extremal one-sided values over the jumps are exactly $z+\mathcal S$, with the endpoints of the empirical CDF contributing zero. Here $z-\mu_0\le0\le z$, so adding zero changes neither extremum. The empirical CDF on any sufficiently small neighborhood of an atom is squeezed between its limiting left and right masses with an error at most the neighborhood width plus $o(1)$ in the deviation. Cuts off the atoms approximate both one-sided extremal values, including the sides at 0 and 1 from inside. This proves the discrepancy formula through all prefix lengths. The range includes the length of each jump and the total split mass. The field claim follows by adding a rational interior mass to $z$ or to $\mu_0-z$. As an example the cubic GF-332 frequency $(4+2^{-1/3})/9$ has degree three while the underlying denominator-three law has extreme discrepancy $1/3$. [Mixed-clock law and cubic realization](../phase44/w1-general-discovery-sol.md#1-mixed-degrees-algebraic-realization-and-joint-laws)

**Theorem 2.2 (a complete theta exclusion for a divisor family, H4). Paper proof with Finite certificate.** For the fixed function $\phi(-1/2)= -1+\sum_{n\ge0}2(-1)^n2^{-n^2}$, consider odd denominators whose GF-333 stable core is that of $5m$ for some $m\mid 2^{35}-1$. Every member has exact binary order one. This includes all $5m$ themselves and every denominator that reduces to one of their cores. The result also holds after adjoining arbitrary powers of two to the denominator.

The finite replay computes the 14 non-peeling core tables. The extension to every denominator with one of these stable cores uses the inherited GF-333 tiling theorem.

To prove the assertion, factor $2^{35}-1=31\cdot71\cdot127\cdot122921$. All these primes have odd radix order, so only the factor 5 can peel. It peels exactly when $5\nmid\mathrm{ord}_m(2)$; then the odd-order exclusion in GF-333 applies, including the residue-zero core. In the other 14 cases the least forcing period is $P=o/2$, with $o=\mathrm{ord}_{5m}(2)$. Use $H_{-1}=-1$ and $H_n=H_{n-1}+2(-1)^n2^{-n^2}\bmod 5m$. Across $P$ rows the head drift is zero by GF-333. Sum the weights on each orbit under doubling and multiply each rotation bin by $o$ divided by its orbit length. The zero sites choose the side of the next coefficient. The resulting excess count of $01$ above $Po/4$ ranges from $-262$ to $-10$, always negative. The largest tested core is $171798691835$ with just $P=70$ forcing rows. Reflection gives exact first-order balance. The GF-333 tiling preserves these order decisions under reduction. Deleting initial binary shifts accounts for adjoining powers of two. [Inherited core reduction and row transfer](../phase44/w1-general-discovery-sol.md#21-exact-local-theta-drift-and-a-closed-core-formula)

For another structural test let $v_2(o)=w\ge2$ and use the first $P/2$ rows of a stable core table. If every orbit contributing to the half-count of $001$ or $110$ repeats a multiple of $2^s$ times, then that count is divisible by $2^s$. The target for order three is $o^2/16$, of valuation $2w-4$. Thus $s>2w-4$ excludes order three. Each repeat factor here is precisely $o$ divided by the orbit length, so this test depends only on contributing orbit lengths. The known core $164365$ has $001$ count $1333665$ against target $1334025$. A second order-two core and an order-three core outside the excluded families remain **Open**.

**Theorem 2.3 (Euler cube operators at denominator three, H5). Paper proof with Finite certificate.** Let $E(q)=\prod_{m\ge1}(1-q^m)$, $\mathcal D=q\,d/dq$, and $P\in\mathbb Z[X]$ nonzero with positive leading coefficient. For $P(\mathcal D)E(q)^3|_{q=1/2}/3$, the binary two-word vector in lexicographic order is
$$
 \begin{cases}
 (1/2,0,0,1/2) & P(0)\equiv0\pmod3,\\
 (1/6,5/12,5/12,0) & P(0)\not\equiv0\pmod3 .
 \end{cases}
$$
The exact orders are one and zero respectively. Negative leading coefficient reflects the table. Jacobi gives the coefficients $(-1)^n(2n+1)P(T_n)$ at $T_n=n(n+1)/2$. The increment in the head modulo three has period 12 and three repetitions close any drift. The residue $T_n$ is 0 or 1 modulo three. When it is 1, $2n+1\equiv0$, so only $P(0)\bmod3$ matters. Rotation interchanges the two nonzero sites, and an oriented zero row has the sign $(-1)^{n+1}$ eventually. The preceding triangular gap has length $n+1$, so periodic row means survive weighting, with $O_P(\sqrt N\log(2+N))$ error from end guards, incomplete rotations and the last gap. The guard length is $O_P(\log(n+2))$, since the coefficients grow polynomially and beyond the next nonzero coefficient the tail is exponentially smaller. The replay counts 72 row-rotations. [Euler row transfer](../phase43/w1-automata-discrepancy-gemini.md)

For coefficient residues there is an all-power identity. For each prime $p$, $a\ge0$ and $j\ge1$, reduction of $E(q)^{jp^a}$ in $\mathbb F_p[[q]]$ equals $E(q^{p^a})^j$, by applying Frobenius to truncations. The least-residue digits of the coefficient-reduced series consequently have frequency one at $0^L$ for every $L$ when $j=1,2,3$. Their support is contained in dilated pentagonal, CM-square, or triangular supports respectively, each of density zero.

**Corollary 2.4 (a discrepancy rate for the actual Euler square). Paper proof.** In binary set $A_N=(\log N)^{3/4}$. The CM support bound $S_N\ll N/A_N$, the absolute coefficient sum $O(N)$, and the completed-tail estimate of GF-29 give at most
$$
 O\bigl(S_N(L+\log(2+N/S_N))+\sqrt N\bigr)
$$
starts through $N$ outside the two constant length-$L$ cylinders, with an absolute implied constant. Trim at most $L+O(1)+\log_2(2+|T_m|)$ shifts in the gap preceding each support position $m$, where $T_m$ is its completed tail at scale $2^m$. Summing $|T_m|$ up to $N$ costs $O(N)$ by the geometric kernel. Apply Jensen and charge the final clipped gap by its $O(\sqrt N)$ length. With $L=\lfloor\log_2 A_N\rfloor$, the middle interval has length $1-2^{1-L}$ and its mass is at most the exceptional fraction. Hence
$$
 1-D_N(E(1/2)^2;2)=O\!\left(\frac{\log\log N}{(\log N)^{3/4}}\right).
$$
First-order balance is **Open**. **Conditional.** Signed preceding-gap survival convergence at almost every fixed normalized threshold in GF-334 would imply $f_{0^L}=f_{1^L}=1/2$ for every $L$. [Euler-square signed gap law](../phase23/euler-square-and-higher-order-tower.md) · [GF-334 integrated balance criterion](../phase44/w1-general-discovery-sol.md#23-eulers-square-and-a-completed-tail-criterion)

## 3. Divisibility-chain orbit laws and exact counts

**Theorem 3.1 (arbitrary strict chains, J1). Paper proof.** Let $a_1\ge2$ and $a_j\mid a_{j+1}$, with $a_{j+1}\ge2a_j$. Put $\nu(n)=\#\{j:a_j\mid n\}$ for $n\ge1$. For any nonconstant $P\in\mathbb Z[X]$, set $x=\sum_{n\ge1}P(\nu(n))b^{-n}$. Let $G=\varprojlim\mathbb Z/a_j\mathbb Z$ with Haar probability. For $z\in G$ let $r_j(z)$ be the representative of $-z\bmod a_j$ in $\{1,\ldots,a_j\}$, and let $c_j=P(j)-P(j-1)$. The orbit law of $x$ is the law on the circle of
$$
 Y(z)=\left\{\frac{P(0)}{b-1}
       +\sum_{j\ge1}c_j\,\frac{b^{-r_j(z)}}{1-b^{-a_j}}\right\}.
 \tag{3.1}
$$
It is atomless and gives positive mass to every open interval. All word frequencies equal the probabilities that $Y$ is in the corresponding radix cylinders. Both discrepancies converge to the range of $F(t)-t$, where $F$ is the continuous CDF of $Y$ on $[0,1]$, and the common limit belongs to $(0,1)$. Formula (3.1) has a product representation. Choose $r_1$ uniformly on $\{1,\ldots,a_1\}$, and independently choose $u_j$ uniformly on $\{0,\ldots,a_{j+1}/a_j-1\}$. Put $r_{j+1}=r_j+a_j u_j$.

*Proof.* The layer expansion gives $x=P(0)/(b-1)+\sum_j c_j/(b^{a_j}-1)$. On the inverse limit the mean absolute cost after layer $K$ is at most $\epsilon_K=(b-1)^{-1}\sum_{j>K}|c_j|/a_j$, since averaging a geometric layer gives $1/(a_j(b-1))$. The same bound holds for the limit superior of deterministic orbit averages of the tail distance. At fixed $h$ the fraction of $n<N$ with $a_j\mid n+h$ is at most $(1+h)/a_j$, and tends to $1/a_j$. Summing against $b^{-h}$ gives dominated convergence. Finite layers are periodic, so Lipschitz tests converge to (3.1). The lift of each residue to the next level is uniform, giving the independent choices above. The integrable series is defined almost surely and intertwines translation by 1 and multiplication by $b$, by shifting the uncarried coefficients. Finite cyclic projection averages prove that translation by 1 on $G$ is ergodic: its invariant functions have constant conditional expectation in every finite projection, and these projections generate the measurable sets.

To show full support first produce a visit to any given open interval. At $a_k$, the exact integer $J_k=(b^{a_k}-1)(P(0)/(b-1)+\sum_{j\le k}c_j/(b^{a_j}-1))$ satisfies
$$
 b^{a_k}x=J_k+x+e_k,\qquad
 J_k\equiv P(k)+\sum_{h=1}^{L-1}P(\nu(h))b^h\pmod {b^L}
 \quad (L\le a_k),
$$
where $e_k\to0$ by geometric growth of the lengths. The congruence follows by expanding each quotient geometrically and telescoping $c_j$ at each coefficient, including the constant coefficient. The scaled residues $P(k)\bmod b^L$ have maximal circular gap $O_P(b^{-L/\deg P})$. For positive leading coefficient follow the eventually increasing values up to $b^L$ and bound the maximum increment by $O_P(b^{L(1-1/\deg P)})$, including the initial gap and the overshoot. Reflection handles a negative leader. Translating this mesh by the finite remainder and $x/b^L$, then taking $k$ arbitrarily large in the appropriate residue class modulo $b^L$, gives a visit strictly inside the open interval.

If a visit occurs at $n_0$, fix a long coefficient prefix of length $J$ at that position by conditioning $z\equiv n_0\bmod a_K$ with $a_K>n_0+J$. The first $J$ coefficients $P(\nu(z+h))$ then equal those of the visit. Uniformly in $h$, the conditional mean of their absolute sizes is $O_P((K+1)^{\deg P})$, because higher divisibility layers have conditional probabilities either 0 or $a_K/a_j$. Take the least such $K$, so $K=O(\log(J+1))$ for fixed $n_0$. The remaining weighted tail tends to zero in conditional mean, as does the tail of the given visit. Markov's inequality gives positive conditional probability inside the interval. Thus the ergodic law has full support. An atom would have a finite forward orbit, as its mass is nondecreasing along the orbit. The periodic cycle would then have full mass by ergodicity, contrary to full support. Therefore the circle law is continuous also when cut at zero. The CDFs converge uniformly by monotone bracketing on a finite grid.

For $\mathrm{Leb}$ the integral of the circle distance between $Y$ and $b^{a_K}Y$ is $1/4$. In (3.1) the first $K$ layers are $a_K$-periodic under translation in $G$, so this distance has mean at most $2\epsilon_K$, which tends to zero. This excludes Lebesgue measure and shows positive discrepancy. Compactness and atomlessness exclude a range of one for the CDF deviation: it would require an interval of length zero with mass one, or an interval of length one with mass zero. The proof extends the polynomial valuation argument of Sude for $a_j=c^j$. [Sude’s released manuscript and source](https://github.com/CaptainSude/reciprocal-Fermat-constant-Nonnormal/releases/tag/v1.0.0)

To evaluate (3.1), let $Y_K$ be its first $K$ layers, computed on $a_K$ rational residues. For a circular interval $I$, expand or shrink both ends by $\lambda$, using the whole circle or the empty set if required. The upper interval bound is $\Pr(Y_K\in I^{+\lambda})+\epsilon_K/\lambda$, and the lower bound is $\Pr(Y_K\in I^{-\lambda})-\epsilon_K/\lambda$, by Markov's inequality. Rational radii with $\lambda\downarrow0$ and $\epsilon_K/\lambda\to0$ give exact interval probabilities by continuity. Comparing excesses and deficits of the two coupled laws gives
$$
 |D_\infty-D(Y_K)|\le 2\lambda+\epsilon_K/\lambda,
$$
where $D(Y_K)$ is the finite atomic discrepancy. The length shifts cost at most $2\lambda$, and swapping the two variables proves the reverse inequality. Circular wrapping intervals give the same extreme discrepancy as ordinary intervals by complementation. This supplies rational enclosures for both discrepancy limits on the entire weighted family.

**Theorem 3.2 (closed word and count formulas for $P(X)=X$). Paper proof.** Write $W_j$ for the length-$a_j$ greedy prefix of $R=\sum_j (b^{a_j}-1)^{-1}$, $w_j$ for its integer value, and $t_j$ for its trailing run of digit $b-1$. By the GF-342 reflection and carry law,
$$
 w_j=j+\sum_{1\le h<a_j}\nu(h)b^h,\qquad
 W_{j+1}=W_j^{\,a_{j+1}/a_j-1}\,(W_j+1),\qquad t_j\le j .
$$
Fix width $L$ and a seed $s$ with $a_s\ge s+L+1$. Let $C_j$ be the cyclic word histogram and $C_j(q)$ the histogram of its first $q$ cyclic starts. Write $\Delta_j(v)$ for the signed histogram change from replacing the suffix of $W_j$ by its increment, using its unchanged first $L-1$ digits beyond the right end. It uses the last $t_j+L$ digits and the first $L-1$ digits. Compute the suffix by reducing the displayed formula for $w_j$ modulo $b^{t_j+L}$. Then the exact frequency is
$$
 p(v)=\frac{C_s(v)}{a_s}+\sum_{j\ge s}\frac{\Delta_j(v)}{a_{j+1}} .
 \tag{3.2}
$$
For any prefix count of starts $N$ choose $K$ with $N+L-1\le a_K$. For $q\le a_{j+1}$, let $q=m a_j+r$ with $0\le r<a_j$. Use
$$
 C_{j+1}(q)=m C_j+C_j(r)+\Delta_j^{<q}.
$$
Here a changed window enters $\Delta_j^{<q}$ only when its start $a_{j+1}-t_j-L+i$ is below $q$, for $0\le i<t_j+L$, using zero-based starts. Recurse to $s$, where the count is direct. Return $C_K(N)$. Since at most $t_j+L$ positions change their width-$L$ word, the omitted tail for the probability of **any** collection of words is bounded by
$$
 \eta_{K,L}=\sum_{j\ge K}\frac{t_j+L}{a_{j+1}}\le\frac{K+L+1}{2^K}.
$$
Indeed each level compares identical words at all but those positions under the uniform cyclic coupling. The proof of atomlessness in Theorem 3.1 applies to the cyclic limit as well, by the summable digit edits on the same odometer and agreement with the deterministic prefix laws of GF-342. For the grid $i/b^L$ take the range $A_{K,L}$ of prefix cumulative masses of $C_K/a_K$ minus the cut. Exact discrepancy satisfies
$$
 A_{K,L}-\eta_{K,L}\le D_\infty\le
 A_{K,L}+\eta_{K,L}+2b^{-L}.
 \tag{3.3}
$$
Use one interval collection for both endpoints in an interval difference, so a single tail penalty suffices. Between grid points monotonicity bounds the extra range by $2b^{-L}$. Choosing $K=L+10$, for instance, gives a convergent exact formula with explicit error. This strengthens the arbitrary-chain discrepancy conclusion of GF-343. [GF-342 reflection, trailing-run bound and word edits](../phase44/w1-wildcard-sonnet.md)

## 4. Reciprocal Fermat arithmetic and priority

**Corollary 4.1 (reciprocal Fermat digits and discrepancy, J2). Paper proof.** Let $F=\sum_{j\ge0}1/(2^{2^j}+1)$, so $F=1-R$ with $b=2,a_j=2^j$. Complement every word in (3.2) to obtain its Fermat frequency and complement the histogram in the prefix recursion to obtain the exact number of occurrences. An alternative expression for the one-frequency uses positive least residues of a single 2-adic constant. Put $U=\sum_{h\ge1}\nu_2(h)2^h\in\mathbb Z_2$, and let $m_r\in\{1,\ldots,2^r\}$ represent $-U\bmod 2^r$. Then
$$
 f_1(F)=\frac12\sum_{r\ge1}\frac{2^{2^r-m_r}}{2^{2^r}-1}.
 \tag{4.1}
$$
The $j$-th increment has one-count change $1-t_j$ and $t_j=\nu_2(j+1+U)$ by the reflected suffix and run bound. Seed $W_1=01$. The one-frequency of its complement is $\tfrac12\sum_{k\ge1}2^{-k}\nu_2(k+U)$, since $\nu_2(1+U)=0$. Summing the nonnegative divisibility indicators by $r$ gives the geometric progression in (4.1). From $\nu_2(k+U)\le k$ the tail after $r=H$ in (4.1) is at most $2^{-H-1}$. This evaluates the one-frequency by positive lacunary rational terms, with no exponential-length prefixes.

**Finite certificate.** The replay gives $0.462989253565433725275763<f_1(F)<0.462989253565433725275764$ and
$$
 0.211806683357029269532497753
 < D^-(F;2)=D^+(F;2)
 < 0.211806683357029269532497755 .
$$
Equation (3.3) gives the exact common value as a convergent rational computation. At $L=120,\ K=109$ the separate extrema of the Fermat CDF deviation are enclosed in $(-0.077727606073857491,-0.077727606073857489)$ and $(0.134079077283171778,0.134079077283171780)$. Reflection sends the two extrema for $R$ to the negatives of the opposite extrema for $F$. The locations of the exact extremizers and rationality of the one-frequency remain **Open**.

### 4.2 Priority against the primary sources

- Golomb (1963) gives the Fermat-to-Lambert transform at a general integer radix, the ruler coefficients from the divisor-sum identity, and borrowing-free subtraction in the dyadic segments. His constructive irrationality proof predicts endpoints of arbitrarily long zero words. Thus the Lambert transform, using geometric quotients and a terminal coefficient varying with the segment, and the resulting irrationality were already classical. His zero-run proof gives neither positive frequency for each word nor a limiting discrepancy. [Golomb, pp. 475–478](https://doi.org/10.4153/CJM-1963-051-0)
- Captain Sude’s release v1.0.0 of 8 September 2026, pinned at commit `334679abee4f13d0b9e3761e221fc0df60b3fd62`, explicitly proves that the length-$L$ block of $F$ ending at $2^k$ is $(-1-k-\sum_{h<L}\nu_2(h)2^h)\bmod2^L$, for $k\ge2,\,2^k\ge L$. This is precisely the specialization of the reflected-suffix congruence here. It also proves disjunctivity, positive **lower** frequency for every word, and nonnormality for polynomial weights $P(\nu_c(n))$ for every integer $c\ge2$. In the distributed source, the exact congruence is in *Fermat/Exact.lean* under *J_mod*, *floor_lambert* and *exact_word*. *Fermat/Full.lean* contains *polynomial_theorem* and *fermat_theorem*. *Fermat/Rigidity.lean* gives the explicit lag-16 obstruction. This comparison used the PDF and attached Lean source archive at the pinned release. It did not rerun the external Lean package. [Pinned Sude source and PDF](https://github.com/CaptainSude/reciprocal-Fermat-constant-Nonnormal/tree/334679abee4f13d0b9e3761e221fc0df60b3fd62)
- Kempner’s sparse power series and Mahler’s functional-equation work concern transcendence and include the lacunary model $\sum_j z^{2^j}$. The reflected Lambert head instead counts all positive multiples of each chain length and requires radix carrying. The classical Mahler-method and subsequent reciprocal-Fermat transcendence and irrationality-exponent results concern arithmetic approximation of the value. They do not supply its cylinder counts. [Kempner (1916)](https://www.jstor.org/stable/1988833) · [Mahler (1929)](https://doi.org/10.1007/BF01454845) · [Coons and historical attributions](https://arxiv.org/abs/1112.5072)
- The repository’s Candidate L and GF-342 already give convergent word frequencies and local edits, and GF-343 gives the narrow numerical discrepancy enclosure. The material here extends the law to polynomially weighted arbitrary strict chains, proves atomlessness and discrepancy convergence in that scope, and gives the explicit arbitrary-prefix count and grouped-residue frequency formula. The Sude materials inspected have the overlapping geometric suffix, positive lower frequency and qualitative nonnormality, without these limiting count and discrepancy descriptions. This is a comparison to identified sources, with no general priority claim. [Candidate L](../../papers/candidate-l-reciprocal-fermat-v1/README.md) · [GF-342 and GF-343](../../docs/registry/GF.toml)

## 5. Other clocks and dyadic Stoneham retention

**Theorem 5.1 (collapsed positive Stern and Gould clocks, J3). Paper proof.** Use modulus 5, base 4, exponent $n^k$ with $k\ge2$, and coefficients $2a(n)$ at even indices and $a(n)$ at odd indices, where $a(n)$ is the Stern sequence or Gould’s $2^{s_2(n)}$. Divide the resulting series by 5. The limiting site masses at $0,1/5,\ldots,4/5$ are $(8,10,10,10,10)/48$ for Stern and $(4,1,1,1,1)/8$ for Gould. The limiting discrepancies are $7/30$ and $1/2$ respectively.

Indeed the effective residue weights are $(2,4)$ since $4^{-n^k}$ depends only on parity modulo 5. The multiplier of the parent height is $2+2\cdot4=0\bmod5$ for both clocks. In the Stern weighted block identity the two suffix linear forms on primitive pairs are $4s(n)$ and $6s(n)$. A nonzero linear form on the $5^2-1$ nonzero pairs has 4 zero values and 5 preimages of each nonzero value. For Gould the first suffix is zero and the second is $2g(n)$, uniform on units since 2 generates the units modulo 5. These inputs use GF-277 and GF-293. Passing from the head to the orbit involves averaging multiplication by 4, which leaves both symmetric site laws unchanged, then weighting the rows by the length of each polynomial gap. Abel summation passes the residue limits to those weights. A logarithmic end guard per gap suffices by polynomial coefficient growth, and the last gap is $o(N)$. All actual tails are positive at zero. For a grid with mass $m$ at zero and the other $p-1$ masses equal, the discrepancy from the two sides of the jumps is $m$ if $m\ge1/p$ and $2/p-m$ if $m\le1/p$. This gives the claimed values and every word frequency by collecting the indicated sites in its radix interval. [GF-277/GF-293 weights and residue transfer](../phase44/w1-general-discovery-sol.md#42-periodic-weights-of-arbitrary-dyadic-period)

**Theorem 5.2 (geometric Kempner clocks in every aligned power radix, J3). Paper proof.** Let $X=K_{b,c}/d=\sum_{n\ge0}b^{-c^n}/d$, $(b,d)=1$, and sample in radix $B=b^u$ with $u\ge1$. The finite state on a gap after $c^n$ is $(c^n\bmod o,H_n)$, where $o=\mathrm{ord}_d(b)$ and $H_n=\sum_{j\le n}b^{-c^j}\bmod d$. Let $\pi_n$ be the uniform orbit of $H_n/d$ under multiplication by $B$ modulo one, with positive orientation. All limiting measures are the line segments between consecutive periodic vectors $M_n$ on the eventual state cycle, where
$$
 M_n=\frac{c-1}{c}\pi_n+\frac1c M_{n-1}
      =(c-1)\sum_{h\ge0}\frac{\pi_{n-h}}{c^{h+1}} .
$$
If the cycle length is $s$, group this series modulo $s$ to get a finite rational expression. For each fixed word width, uniformity is equivalent to uniformity of every gap table on the cycle. The largest endpoint discrepancy is $D^+$. For $D^-$, minimize on each segment the oscillation of the one-sided CDF deviations at the finitely many sites. It is the maximum of finitely many affine functions of the segment parameter, so endpoints and pairwise intersections give an exact rational minimum.

For the gap law, positions $uN$ in a gap rotate through the full subgroup generated by $B$, regardless of how the gap starts modulo $u$. Outside a fixed guard at its end the orbit approaches the sites with vanishing error and from the positive side. Using increasing guards of $o(c^n)$ if needed yields the weak subsequential statement and the associated discrepancy limits by monotone CDF bracketing. Partial gaps interpolate between consecutive completed mixtures because their lengths are asymptotic to $(c-1)c^n/u$. Uniformity at all prefix lengths implies every gap table uniform by subtracting consecutive completed counts, since each new gap contributes a fixed positive fraction. The converse follows by summing the guard and rotation errors. In particular $K_{3,8}/974$ has exact order zero in radix 9. Its eventual gap state tables each use 243 sites, and a first-digit count of 23 occurs where 27 is required. Phase 44 gives order five in radix 3 for this constant. [GF-336 primitive-root case](../phase44/w1-general-discovery-sol.md#41-single-clock-kempner-with-composite-denominator)

**Theorem 5.3 (structural cubic seed and infinite dyadic Stoneham retention, J4). Paper proof with Finite certificate.** For an odd prime $p$, set $G_p=\langle 2\rangle\subset\mathbb F_p^\times$, and $G_p^0=G_p\cup\{0\}$. Suppose
$$
 -8+48(1-C)\ne0 \quad(C\in G_p^0),\qquad
 32-24B+48 B^2(1-C)\ne0 \quad(B\in G_p,\ C\in G_p^0)
 \tag{5.1}
$$
in $\mathbb F_p$. Then for every odd $b\ge3$, every $r\ge0$, and every rational polynomial of degree $3p^r$, its value at $\alpha_{b,2}=\sum_{n\ge1}2^{-n}b^{-2^n}$ is normal in base $b$. In particular $p=1103,2089,178481$ satisfy (5.1), with subgroup orders $29,29,23$.

For the proof, write $M_e(t)$ for the integer mass obtained by summing $2^{\sum v_i}$ over $\sum_i2^{-v_i}\le t$ 2-adically. For $x>0$ below 1, shifting all deficits gives $M_e(x)=2^eM_e(2x)$. For $x\ge e$, $M_e(x)=(-1)^e$. On $1\le y<2$, $M_2(y)=4(1-C)$ with $C=0$ at 1, $C=1$ on $[3/2,2)$, and $C=2^j$ when $1<y<3/2$ and $2^j\,2(y-1)\in[1,2)$, by splitting on the number of zero deficits. Likewise $M_3(1)=32$. For $3/2\le t<2$, zero-deficit splitting gives $M_3(t)=-8+12M_2(2(t-1))$. For $1<t<3/2$, put $y=B\,2(t-1)\in[1,2)$ with $B=2^j$. Expanding the zero-deficit recurrence twice gives
$$
 M_3(t)=32+48M_1(4(t-1))+12M_2(2(t-1))
       =32-24B+12B^2M_2(y).
$$
The two subgroup tests in (5.1) are also necessary for nonvanishing of the cubic mass modulo $p$ throughout the octave. The values $C=0,1,2,4,\ldots$ are all attained on the normalized interval $1\le y<2$. In the lower half of the octave, each $B=2^j,\ j\ge1$, permits the full normalized interval, independently of $C$. Reduction modulo $p$ therefore gives precisely the tested pairs. This criterion uses the multiplicative subgroup independently of a dyadic cell bound.

For arbitrary $r$, rotate three blocks of $p^r$ coordinates simultaneously. In the cutoff series with weight $z^{\sum v_i}$, all nontrivial cyclic orbits have size divisible by $p$; the fixed tuples are constant on each block. Their generating function is the cubic function at cut $t/p^r$ and argument $z^{p^r}$. The upper-set series on either side is rational with denominator a power of $1-z$, or of $1-z^{p^r}$ on substitution, by finite minimal orthants and inclusion-exclusion. These denominators are units modulo $p$ at $z=2$, so coefficientwise congruence gives a congruence on evaluation. Since $2^{p^r}\equiv2\bmod p$, if $2^j t/p^r\in[1,2)$ then
$$
 M_{3p^r}(t)\equiv 2^{3j}M_3(2^j t/p^r)\not\equiv0\pmod p .
$$
This also covers $r=0$.

**Uniform-loss lemma.** Fix $d\ge1$. If $M_d(t)\ne0$ at every $t\in[1,2)$, then there is an integer $L\ge1$ such that
$$
 M_d(t)\not\equiv0\pmod{2^L}\qquad(1\le t<2).
$$
Use the binary expansion with trailing zeros at dyadic cuts. Truncate $t$ immediately after the $d$-th one, counting the leading one, and leave it unchanged if there are fewer than $d$ ones. Call the resulting cut $u$. Each Kraft sum $\sum_{i=1}^d2^{-v_i}$ has at most $d$ ones in its terminating binary expansion because binary carries can only decrease the number of ones. Any dyadic number in $(u,t]$ must agree with $u$ through its $d$-th one and have a further one. Thus no Kraft sum lies in $(u,t]$, and $M_d(u)=M_d(t)$.

For each $L\ge1$, only tuples with $\sum_i v_i<L$ contribute modulo $2^L$. There are finitely many such tuples, and each of their Kraft sums is an integer multiple of $2^{-(L-1)}$. Whether such a sum is at most the cut is therefore determined by the leading one and the first $L-1$ fractional digits of the cut. In particular, two cuts agreeing in those digits have congruent masses modulo $2^L$.

If the stated bound failed, for every $n\ge1$ choose a truncated cut $u_n$ with $2^n\mid M_d(u_n)$. Infinitely many of the cuts agree in the first fractional digit. Among those cuts, infinitely many agree in the second, and continuing yields nested infinite sets of indices on which successively longer prefixes are fixed. Choose increasing indices, one from each successive set. Their digits stabilize position by position. The limiting string has at most $d$ ones, since $d+1$ ones would occur in a finite prefix and hence in all sufficiently late selected cuts. It starts with 1 and so represents a dyadic cut $u_*\in[1,2)$. For any fixed $L$, the selected cuts eventually agree with $u_*$ in the first $L-1$ fractional digits and have indices at least $L$. Consequently $2^L\mid M_d(u_*)$ for every $L$. This forces the integer $M_d(u_*)$ to be zero, contradicting the hypothesis and proving the lemma.

Apply the lemma with $d=3p^r$, using the subgroup congruence for nonvanishing. Phase 16 supplies the retained denominator uniformly on the octave with this bound on the loss, and the existing rational-polynomial transfer gives normality. The all-degree nonvanishing of the dyadic mass is **Open**. [Phase 16 prefix and cyclic descent](../phase16/dyadic-stoneham.md#b3-cyclic-descent-modulo-odd-primes-and-infinite-families) · [Existing Lean transfer](../../NormalityChecker/StonehamPolynomialRetention.lean#L161)

## 6. Lean 4 targets and replay

1. **Priority 8, phase order.** Start with the integer Newton row and reduction under $x=(w+u)/b$. Specify the probability of each residual class as a finite sum of lifted-box volumes, then prove that equal class probabilities are equivalent to uniform digit weights. A separate lattice lemma verifies Bézout elimination of a row and completeness of the residue-vector support test. The quadratic exception can be reduced to verifying rational polygon areas on each parameter interval and the two polynomial inequalities at $\tau^2=1/12$. The Weyl-to-cylinder transfer is a distinct analytic obligation.
2. **Priority 9, chain reflection and discrepancy.** Extend the existing prefix statements with the exact correction histogram, the conditional correction for $N$ starts and the geometric tail for an arbitrary set of cylinders. Formalize the inverse-limit layer law and the conditional expectation bound using finite residue averages first. Establish non-atomicity through full support and ergodicity before identifying half-open cylinder masses and uniform CDF convergence. Reuse the existing chain-floor lemma and the finite Fermat identity.
3. **Priority 10, structural retention.** Prove the two explicit $M_3$ formulas by the zero-deficit recurrence, connect evaluation of rational upper-set generating functions to the dyadic mass, and use cyclic orbit counting modulo $p$. The finite subgroup check is an integer predicate and suffices for unbounded $r$ after the cyclic lemma. Separately, the theta and Euler tables admit proofs by a complete modular period and an oriented zero-site count.

Run `python scripts/phase45_hj_phases_chains_sol.py`. The standard-library implementation uses integers and rational arithmetic, with an AST guard on inexact numeric literals and division. The finite replay checks the polynomial support table and quadratic splines, oriented theta and Euler rows, nonprimitive Kempner cosets, reflected-chain prefixes and histograms, the Fermat cylinder bounds and the Stoneham identities. For each of $p=1103,2089,178481$, it compares direct modular mass evaluation with the cubic reduction at nine cuts for each of $r=1,2,3$. The all-$r$ conclusion uses the paper proof. The orbit-transfer and coefficient inputs GF-29, GF-277, GF-293, GF-332, GF-333, GF-334 and GF-336 are inherited. The finite row and coefficient checks use these inputs in the indicated instances. [Inherited result statements](../../docs/registry/GF.toml)
