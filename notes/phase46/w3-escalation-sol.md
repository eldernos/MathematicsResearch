# Synchronous Stoneham windows, recurrence, affine exclusions and order lifts

**Paper proof.** For integers $b,c,q\ge2$ with $\gcd(b,q)=\gcd(bq,c)=1$, put $\alpha_{b,c}=\sum_{k\ge1}(c^k b^{c^k})^{-1}$. Take distinct radices $B_i=qb^{p_i}$ with $1\le p_1<\cdots<p_r$. Their common same-level cleared windows have positive lower density exactly when $B_r<b^{cp_1}$. On those starts the simultaneous radix phases tend to product uniform measure, including along prefixes clipped inside the windows. Different-level intersections also carry the product law. The other results give recurrence inside the pre-clearing gaps, a sharp consequence of ternary shift separation, a classification of rational affine intersections of missing-digit sets, and explicit integer lifts of digit-frequency order. [Exact finite replay](../../scripts/phase46_w3_escalation_sol.py)

## 1. Joint windows and pre-clearing gaps

### 1.1 Coverage and joint law

**Paper proof.** Write $\theta_i=\log_{B_i}b$, $\lambda_i=1/p_i$, $m_k=c^k$, $d_k=c^k b^{m_k}$ and $P_k=A_k/d_k$. The numerator recurrence $A_1=1$, $A_{k+1}=1+c b^{(c-1)m_k}A_k$ makes $A_k$ coprime to $bc$. For radix $i$ set $a_{i,k}=\lceil\lambda_i m_k\rceil$ and $s_{i,k}=\min\{n:B_i^n\ge d_k\}$. Its cleared interval $[a_{i,k},s_{i,k+1})$ is empty when the upper endpoint precedes the lower. Its common same-level intersection with the other radices is $[a_{1,k},s_{r,k+1})$, up to the same convention. Indeed the first left endpoint is maximal and the last right endpoint minimal. Since $s_{i,k}=\theta_i m_k+O(k)$, put $A=\lambda_1$, $C=c\theta_r$. The exact lower and upper densities of the common same-level starts are

```math
\rho_* = \frac{(C-A)_+}{(c-1)A},\qquad
\sigma_* = \frac{(C-A)_+}{(c-1)\theta_r}.
```

If $C<A$ the intersection is eventually empty. Equality gives total count $O((1+\log N)^2)$ through $N$ (and is impossible under the coprimality assumptions since it would imply $q=b^{cp_1-p_r}$). If $C>A$, summing the lengths $(C-A)c^j+O(j)$ gives the minimum at left endpoints and the maximum at right endpoints, as the ratio increases inside a window and decreases outside. This proves the threshold also in the form $p_r<cp_1-\log_b q$.

For all-level intersections take radix 1 at level $k$ and radix $i$ at level $k+\delta_i$, with $\delta_1=0$. Coordinates with $c\theta_i\le\lambda_i$ preclude positive joint density. Otherwise only finitely many integer offset tuples can intersect the first interval at arbitrarily large $k$, by the endpoint asymptotics. The limiting windows are the intervals

```math
[A_\delta,C_\delta),\qquad
A_\delta=\max_i c^{\delta_i}\lambda_i,\qquad
C_\delta=\min_i c^{1+\delta_i}\theta_i,
```

retaining only $C_\delta>A_\delta$. Let $J$ be their union and $V=|J|$. Their interiors are disjoint, since each individual radix has separated successive cleared intervals ($\theta_i<\lambda_i$). Positive lower density of the intersection of all cleared sets is equivalent to $V>0$. Its exact lower and upper densities are the minimum and maximum, respectively, of

```math
\frac{V/(c-1)+|J\cap[\lambda_1,x]|}{x},
\qquad \lambda_1\le x\le c\lambda_1.
```

One need only evaluate at the endpoints of $J$ and the two ends of the range. To see this, put $N=xc^k$ and sum the earlier complete windows and the clipped current window. Errors in finitely many normalized windows cost $O(k)$ per level, and the displayed expression is monotone or constant between endpoints.

For $\alpha_{2,3}$, `(20, 40)` has $A=1/2$, $C=3\log_{40}2$ as in W1-BC. `(20, 40, 80)` has zero common density even allowing offsets. Relative to the level of base 20, the base-80 window at offset 0 ends before $1/2$ since $80>2^6$. At offset 1 it begins at $3/4$, beyond $3\log_{20}2$ since $20>2^4$. Earlier or later offsets are farther apart. `(40, 80, 160)` has $A=1/3$, $C=3\log_{160}2$ and positive same-level density since $160<2^9$. `(20, 160)` has zero same-level density and positive mixed-level density. Its offset $(0,1)$ gives $[3/5,3\log_{20}2)$ because $20<2^5$ and $160<20^3$ give $3/5<3\log_{20}2<9\log_{160}2$. Offsets at most 0 end before $1/2$ and offsets at least 2 start beyond $3\log_{20}2$.

**Joint orbit estimate.** Fix a level-offset tuple and let $K=k+\max_i\delta_i$. Each cleared rational phase on its window has the form $(u_i B_i^n\bmod c^{k+\delta_i})/c^{k+\delta_i}$ with $u_i$ a unit. For a fixed nonzero vector of integer Fourier indices, putting these over $c^K$ gives coefficients $a_i$ whose nonzero valuations at every prime dividing $c$ are bounded and fixed, uniformly in the units. We claim cancellation in complete-period means of

```math
e\!\left(\frac{\sum_i a_i B_i^n}{c^K}\right),\qquad e(t)=\exp(2\pi i t).
```

Take $D$ even and divisible by $\ell-1$ for each prime $\ell\mid c$, $j=\lceil K/2\rceil$, $H=Dc^j$ and $T=c^{K-j}$. The length $HT$ is a common period. The binomial formula, or the prime-power lifting identity, gives $B_i^H-1=c^j v_i$. At any fixed $\ell\mid c$ the valuations of $v_i$ are constant for large $j$. In fact $v_\ell(B_i^{D c^j}-1)=v_\ell(B_i^D-1)+jv_\ell(c)$, using $B_i^D\equiv1\pmod4$ at $\ell=2$. This identity follows by binomial expansion for a single prime multiplication, followed by iteration and prime-to-$\ell$ multiplications. Splitting a period into $n=u+tH$ and summing in $t$ leaves only those $0\le u<H$ satisfying $\sum_i a_i B_i^u v_i\equiv0\pmod T$. Thus at a fixed $\ell\mid c$, $(b^u)$ must be a root modulo $\ell^{(K-j)v_\ell(c)}$ of $F(X)=\sum_i a_i v_i X^{p_i}$, because $q^u$ is a unit.

The polynomial has degree at most $p_r$ and at least one coefficient of bounded valuation. Fix $t_0\ge1$. If the roots occupy $p_r+1$ distinct classes modulo $\ell^{t_0}$, evaluate $F$ at representatives of those classes. The Vandermonde determinant has valuation at most $\binom{p_r+1}{2}(t_0-1)$. Multiplication by the adjugate forces every coefficient to have valuation at least $(K-j)v_\ell(c)-\binom{p_r+1}{2}(t_0-1)$, a contradiction for large $K$. The order of $b$ modulo $\ell^{t_0}$ divides $H$ for large $K$ by the same lifting identity, and tends to infinity with $t_0$ since $b>1$. At most $p_r$ out of those order-many classes survive. Taking first $K\to\infty$ then $t_0\to\infty$ proves cancellation. This uses one separating prime for the root bound and the full modulus for the simultaneous binomial step. It allows unequal lifting valuations and arbitrarily many fixed coordinates.

For a consecutive segment of length $M\ge\varepsilon c^K$, replace the Fourier mode by the average of $J_0$ successive translates with error $O(J_0)$ in its sum. Over a complete period this average has mean square $1/J_0+o(1)$ for fixed $J_0$, since the off-diagonal terms have coefficients $a_i(B_i^h-1)$ for a fixed positive lag $h$, with the same bounded-valuation property. By nonnegativity the total mean square on the segment is bounded by $(M+Dc^K)(1/J_0+o(1))/M$. Cauchy–Schwarz and then $J_0\to\infty$ give cancellation on every such segment. The Fourier criterion, with a finite mesh for rectangle boundaries, gives product uniformity uniformly over segments and rectangular cells.

For the actual phases discard the last $O(k)$ starts of each constituent cleared window so that the positive scaled tail $B_i^n(\alpha-P_{k+\delta_i})$ is $O(c^{-K})$. This follows from the bound $2B_i^n/d_{k+\delta_i+1}$. The discarded starts cost $O((1+\log N)^2)$ through $N$. The tail thereafter can affect rectangular membership only in shrinking boundary strips, whose mass tends to zero by the mesh estimate. Complete windows with positive limiting length and clipped windows of length at least $\varepsilon c^K$ therefore have error $o(c^K)$ in word counts. Shorter clips cost $O(\varepsilon c^K)$, and summation on the geometric scale followed by $\varepsilon\downarrow0$ proves that the selected starts contribute their count times $\prod_i B_i^{-|w_i|}$, with total error $o(N)$. In particular the full-prefix lower and upper frequencies of a tuple are bounded below by the respective coverage densities times that product. The result concerns product uniformity on the selected windows. [W1-BC, Theorem 16 and GF-365](w1-bc-stoneham-transfer-sol.md#6-synchronous-base-20-and-base-40-c3)

### 1.2 Recurrence and the missing estimate in the gap

**Paper proof.** Consider any of $(b,c,B)=(2,3,20),(2,3,40),(3,5,6)$, with $B=qb^p$. In every subinterval of $[s_k,a_k)$ of length at least $\delta c^k$, for fixed $\delta>0$, the count of changing adjacent pairs tends to infinity uniformly as $k\to\infty$. More generally, the same holds for hits of a pair family whose avoiding graph has only simple cycles as cyclic strongly connected components. All pairs can be required to lie within the interval. The proof rules out a periodic digit segment with any bounded period on that scale.

Write $m=c^k$ and $e=m-pn$. Across the gap $n$ is beyond the preceding clearance for large $k$, since $\theta>1/(cp)$. Hence $m B^nP_{k-1}$ is integral, and the only potentially nonintegral term of $mB^nP_k$ is $S=q^n/b^e$. Suppose a periodic word of period $d\le d_0$ occurs for length $L\ge\delta' m$ starting at shift $n$ in the gap. Since $n+L\le a_k$, one has $e\ge pL-O(1)$. With $h=B^d-1$, comparing to the infinite periodic word gives $\|h B^n\alpha\|\le h B^{-L}$. Also $m B^n(\alpha-P_k)\le2m B^{a_k}/d_{k+1}$ decays exponentially in $m$, by $1/p<c\theta$. Therefore there is an integer $u$ with $|u-hS|\le\exp(-\eta m)$ for some fixed $\eta>0$ and all large $k$. From $n\ge s_k$ we have $S\ge m$, so $u>0$ eventually.

Apply the rational Subspace Theorem (**External input**) at infinity and the primes dividing $bq$. At infinity take forms $X-Y,Y$ on $(u,hS)$ and at finite places take the coordinate forms. The product is $\le h|u-hS|$ since $S$ is a unit at every place outside the chosen set and $u$ is integral. Scaling both coordinates by $b^e$ clears the denominator and preserves the product of local forms by the product formula. The resulting integral height is $\exp(O(m))$, and the product is at most a fixed negative power of this height for large $m$. Along an infinite exceptional subsequence $h$ may be fixed, and one rational line would contain infinitely many such vectors. Its slope must be one because $u/(hS)\to1$. Equality is impossible because $b^e\nmid h$ for large $k$ and $\gcd(q,b)=1$. This proves the claimed exclusion of long periodic segments. If a macroscopic interval had boundedly many hits, it would contain a macroscopic avoiding block. The path in the avoiding graph visits at most $B$ strongly connected components, and one contains a macroscopic periodic subsegment when all cyclic components are simple. This yields the uniform divergence. The same statements apply to the rational model by the exact word guard. [Subspace Theorem input, Bilu §2](https://www.numdam.org/item/AST_2008__317__1_0/) · [W1-BC, Theorem 10](w1-bc-stoneham-transfer-sol.md#4-exact-pre-clearing-laws-c1)

**Paper proof.** The gap word guard is already carry-free for adding the future tail throughout the gap, for each fixed word length and sufficiently large level. The preceding argument adds changing-pair hits within every macroscopic subinterval. For the split into the cleared preceding head and the new layer, the exact gap phase is

```math
y_n=\left\{\frac{R_n}{c^{k-1}}+\frac{q^n}{c^k b^{m-pn}}\right\},\qquad
R_n\equiv A_{k-1}B^n (b^{c^{k-1}})^{-1}\pmod{c^{k-1}}.
```

The new layer can wrap. Equivalently the CRT coordinates are $z_n/c^k$ and $t_n/b^e$, where $z_{n+1}=Bz_n\bmod c^k$ and $t_{n+1}=q t_n\bmod b^{e-p}$ until the last step before clearance. The second coordinate disappears at clearance. It cannot be reconstructed even from the entire subsequent cleared orbit. Indeed fix $z_n$ and let $t_n$ range over units modulo $b^e$. Consecutive allowed values on the circle have spacing at most $\operatorname{rad}(b)/b^e$, since at least one integer in every block of $\operatorname{rad}(b)$ consecutive integers is coprime to $b$. These choices can all be realized by unit numerators with the same residue modulo $c^k$, by CRT. They have exactly the same cleared orbit. At shift $n$ every word of width $L$ is possible whenever $B^{-L}>\operatorname{rad}(b)/b^e$. On $n\le a_k-\delta c^k$ this includes words consisting of a single repeated digit for a length proportional to $c^k$. These alternate numerators need not satisfy the Stoneham truncation recurrence. For the actual numerator $t_n$ is the unique unit determined by $q^n (c^k)^{-1}\bmod b^e$, because $A_k\equiv1\pmod{b^e}$ there when the preceding level is cleared.

**Open.** Gap uniformity requires cancellation of the nonzero circle harmonics of $y_n$ on clipped intervals at scale $c^k$. The displayed formulas exhibit the exact missing estimate, with an exponentially long modulus $b^{m-pn}$ across the interior. Cleared-orbit equidistribution alone cannot give this estimate or even the macroscopic recurrence just proved, as the alternative numerators demonstrate. The separation argument uses the actual single-layer quotient of powers, and supplies no asymptotic harmonic mean or recurrence for a specified digit or pair in every gap. [W1-BC, Corollaries 11 and 12](w1-bc-stoneham-transfer-sol.md#4-exact-pre-clearing-laws-c1)

## 2. Ternary digit and pair recurrence

### 2.1 Exact consequence of shift separation

**Paper proof.** Let $F$ be any set of ternary pairs, and form the graph on digits $0,1,2$ with an edge $i\to j$ when $ij\notin F$. If every cyclic strongly connected component is a simple cycle, then in both $\alpha_{2,3}$ and its GF-364 stitch, the count of $F$ through $N$, divided by $\log N$, tends to infinity. In fact for each $\delta>0$ the count on $[n,(1+\delta)n)$ tends to infinity with $n$. This graph condition is necessary for the conclusion to follow from shift separation alone, even with the full exponentially growing multiplier and two-shift bounds of ST-10, which uses the Subspace Theorem as **External input**.

For the sufficient direction a word of period $d$ and length $L$ at shift $n$ implies $\|(3^d-1)3^n\alpha_{2,3}\|\le (3^d-1)3^{-L}$. By ST-10 every periodic segment of bounded period has relative length tending to zero. If a macroscopic segment in the stitch is periodic, one of the boundedly many intersecting stitch blocks contains a macroscopic periodic segment. Use its first half so both the length and the distance to the block end are macroscopic. The model and true phases differ by at most $2\cdot3^{u-r_{k+1}}$ at that half's start $u$. Multiplying by $3^d-1$ gives the same contradiction. A long avoidance path crosses at most three strongly connected components and spends all but at most two edges in those components. If they are simple cycles or isolated vertices, one of them contains a periodic segment of bounded period and a fixed proportion of the path length. Thus the gaps between hits are $o$ of their start positions. For successive hit starts $n_j$ we have $\log(n_{j+1}/n_j)\to0$, so $\log n_j=o(j)$ and the prefix count claim follows. Boundedly many hits in a fixed relative interval would leave a macroscopic avoiding segment there. [ST-10](../ternary-stoneham-complexity.md#separation-of-shifts) · [W1-BC, Theorem 13](w1-bc-stoneham-transfer-sol.md#5-ternary-pair-recurrence-c2)

In particular, each sum of the counts of two different digits is superlogarithmic. Take $F$ to consist of pairs starting in either of the two digits. Its only possible avoidance cycle is the loop at the remaining digit. The sum of any five of the six ordered changing-pair counts is also superlogarithmic, since allowing just one changing edge creates no new cycle; more sharply, the full graph criterion already forces 6 of the 20 three-pair sets of changing pairs (the complements of transitive orderings of $\{0,1,2\}$) and 12 of the 15 four-pair sets. Consequently even the second largest of the six counts is superlogarithmic at each prefix, and at least two different ordered changing pairs recur infinitely often. A cut between a digit set and its complement gives the transition identity from W1-A-Alt. The two cross-cut counts differ by the difference of endpoint membership indicators, so any superlogarithmic bound on their sum applies to both directions. For each singleton cut here, the other two digits can still form a branching component, so separation yields no bound on that cut's crossing count. The pair graph criterion applies to every union and forces no prescribed single pair or single digit. [W1-A-Alt, flow identities](w1-a-alternative-sonnet.md#31-flow-identities)

For necessity, take a branching strongly connected component of the avoiding graph and equip paths in it with a Perron Markov measure. If its spectral radius is $\lambda>1$, a specified digit extension of length $L$, conditional on a prefix, has probability at most $C\lambda^{-L}$, by telescoping the eigenvector ratios for its transitions. No prefix has more than one edge path for a given extension after its last digit in this graph. Hence the conditional law of the tail $U=\{3^N x\}$ assigns any interval of length $\eta$ at most $C'\eta^s$ with $s=\log_3\lambda>0$, by covering it with at most three ternary cells of comparable length. Given $\lfloor3^Nx\rfloor$, either $hq x$ with $q=3^N$ or with $q=3^N-3^m$, $0\le m<N$, is an affine function of $U$ of slope between $2h/3$ and $h$. The event $\|h q x\|\le 3^{-\epsilon N}$ therefore has conditional probability $O(h^{1-s}3^{-s\epsilon N})$, by a union of $O(h)$ intervals of length $O(3^{-\epsilon N}/h)$. Summing over $m$ and $1\le h\le3^{\delta N}$ is summable in $N$ for $0<\delta<s\epsilon/(2-s)$. Borel–Cantelli and a countable sequence of $\epsilon\downarrow0$ give the full ST-10 separation for almost every path. Such sequences avoid $F$ and have both W1 pair-defect counts superlogarithmic by the sufficient direction. In particular one can use independent fair digits on any two-element ternary alphabet to miss the third digit completely. The periodic example `0202…` fails separation already at $h=4$, since its value is $1/4$.

### 2.2 Which losses the exact dyadic stitch permits

**Paper proof.** Let $C_w(N)$ and $\widetilde C_w(N)$ count word starts in the actual and stitched expansions. For every fixed ternary word $w$ of length $L$ other than $0^L,2^L$,

```math
C_w(N)=\widetilde C_w(N)+O_L(1+\log N).
```

Indeed, at block end $r_{k+1}$ the next Stoneham layer increments the model prefix integer by zero or one, by the exact GF-364 carry formula. If it increments, the trailing twos turn to zeros and at most one pivot digit changes. Starts strictly inside the substituted constant run contribute neither copy of $w$ and starts strictly outside the changes cancel. Only starts within $L$ of the interval ends, the pivot or the stitch boundary can contribute to the difference. This also holds on a clipped block. There are $O(1+\log N)$ block boundaries. For the constant extreme words, let $Z(N)$ count switched positions of the $2$-to-$0$ suffix through digit position $N$, clipped to the individual stitch blocks and to the prefix. Their exact comparison to logarithmic precision is

```math
C_{0^L}(N)=\widetilde C_{0^L}(N)+Z(N)+O_L(1+\log N),
\qquad
C_{2^L}(N)=\widetilde C_{2^L}(N)-Z(N)+O_L(1+\log N).
```

Counting starts wholly inside the switched interval differs from its length by at most $L-1$ per block, and the boundary and pivot errors obey the same estimate as before. Consequently superlogarithmic counts of digit `1` and of seven specified pairs are individually equivalent to the corresponding short dyadic-orbit counts. For `0`, `2`, `00`, `22` the signed correction is needed at this scale. The formula sharpens the density-level comparison of GF-364. Its $O(\log N)$ loss can still affect a bare infinitude argument. [GF-364 carry proof](../phase45/w3-escalation-named-targets-sol.md#2-ternary-digits-of-the-binary-stoneham-number)

**Open.** The generic separation counterexamples address ST-10 and the pair-defect inequalities. For the actual constant, the ordered orbit has numerator $A_k3^{n-k}\bmod 2^{3^k}$, with $r_k\le n<r_{k+1}$. Its full uniform grids in classes 1 and 3 modulo 8 say nothing quantitative about these specified segments of length $\asymp3^k$ within periods of length $2^{3^k-2}$. Individual digit or pair recurrence for all specified symbols would require additional information on these short segments or their actual carries. The formulas above identify the superlogarithmic count to establish in each case. Ternary normality and prescribed digit recurrence are distinct questions. [GF-364](../phase45/w3-escalation-named-targets-sol.md#2-ternary-digits-of-the-binary-stoneham-number) · [Bailey–Borwein, Example 1](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf)

## 3. Simultaneous missing digits under affine maps

### 3.1 Exact criterion for arbitrary rational affine maps

**Paper proof.** Fix $b\ge3$, a forbidden digit $d$, and write $D=\{0,\ldots,b-1\}\setminus\{d\}$. Let $K(D)$ be the compact set of real values of expansions on $D$, including their endpoints. For a positive integer $m$ and rational $r$, the strict intersection consists of $x\in K(D)$ for which $mx+r\in K(D)$. Put $u=\min D/(b-1)$, $v=\max D/(b-1)$ and $I=[u-mv,v-mu]$. Begin at $t=r$ if $r\in I$. For each pair $(a,e)\in D^2$ use the directed edge

```math
t\longrightarrow bt-e+ma
```

if the target lies in $I$. Keep edges with their multiplicity and retain states reachable from $r$. States lie in a bounded interval on the grid of denominator dividing the denominator of $r$, so the graph is finite. Telescoping the edges gives $r=\sum_{j\ge1}(e_j-ma_j)b^{-j}$. Conversely any two such expansions give residuals in $I$ and follow the graph. Thus there is an irrational intersection point exactly when a reachable cyclic strongly connected component has an internal branch. Its dimension is $\log_b\lambda$ for $\lambda$ the largest reachable cyclic adjacency spectral radius, with dimension zero in the absence of branching. If there is no reachable cycle the intersection is empty, including rational points. If cycles exist and none branches, every path is eventually periodic. The set is finite if no reachable cyclic component can reach another cyclic component, and countably infinite otherwise. In the latter case one can loop arbitrarily many times before taking a path to a second cycle, giving infinitely many distinct digit strings, up to the finite multiplicity of expansions of any given $(x,mx+r)$.

For the dimension assertion, a branching component has $\lambda>1$: two distinct closed walks from one state can be chosen to begin with different edges and repeated to a common length, giving exponential path growth. Conversely a simple cycle has spectral radius one. Prefix counts give the upper bound, using an arbitrarily small increase of $\lambda$ to absorb polynomial growth across components. For a component of maximal radius, start there after a fixed reaching prefix and assign edges the Markov probabilities $v_j/(\lambda v_i)$ from a positive right eigenvector $v$. A specified $n$-edge path has probability $O(\lambda^{-n})$. A fixed $x$ prefix restricts $mx+r$ to an interval of length $mb^{-n}$, hence at most $m+2$ output prefixes. Together the prefixes determine the edges. This gives the Frostman bound on the projected measure and the matching dimension. For fractional-part intersections use the finite union of strict graphs with shifts $r-j$ for possible integer parts $j$.

For eventual simultaneous avoidance, use all reachable phases $\rho=\{b^n r\}$ of the rational shift and start at any such phase, allowing fractional parts in the preceding criterion. Indeed if avoidance begins after $N$ digits, the relevant relation is $\{b^N(mx+r)\}=\{m\{b^N x\}+\rho\}$. Conversely each witness at a forward phase can be implanted after any prefix of the appropriate length. This gives the same dimension criterion using the largest spectral radius over this finite union, since prefix insertion preserves dimension. The classification includes every pure integer scaling, in particular $2\le m<b$. [W1-A-Alt, full forward-orbit carry graph](w1-a-alternative-sonnet.md#23-the-carry-transducer)

### 3.2 Doubling in all bases

**Paper proof.** For $m=2,r=0$ the exact carry matrix is the two-by-two matrix $M$ with indexed carries $i,j\in\{0,1\}$ and entries

```math
M_{ij}=\#\{a\in D: 0\le 2a+j-bi<b,\quad 2a+j-bi\in D\}.
```

It follows from the digit relation $2a+j=bi+e$. The two possible initial carries correspond to the strict shifts 0 and $-1$. Telescoping determines $2x-i=y$ when the start carry is $i$, and the endpoints can be retained for dimension. In every base the Perron rate is

```math
\lambda=\frac{M_{00}+M_{11}+\sqrt{(M_{00}-M_{11})^2+4M_{01}M_{10}}}{2}.
```

Irrational simultaneous avoidance is impossible exactly for all three digits in base 3 and for the two interior digits in base 4. The matrix has only simple cyclic components in these cases. In particular there can be rational paths, including the formal repeating endpoint digits in the base-3 middle-digit example. The other cases have dimension $\log_b\lambda>0$. All entries before exclusions are at least $\lfloor b/2\rfloor$, and excluding $a=d$ and $e=d$ removes at most two from each entry. Thus for $b\ge6$ every entry is positive. For $b=3$ every diagonal entry is 1 and at least one off-diagonal entry vanishes. For $b=4$ the interior-digit cases have both diagonals 1 and a zero off-diagonal entry, while the endpoint cases have trace 3 and determinant 1. For $b=5$ the rates in digit order are $2+\sqrt2,3,3,3,2+\sqrt2$ by substitution into $M$. The conclusions apply both to fractional-part strict avoidance and to eventual avoidance. [W1-A-Alt, earlier bounded census](w1-a-alternative-sonnet.md#24-the-census-and-its-consequences)

### 3.3 Translation and real Cantor intersections

**Paper proof.** For translation put $s=v-u$ and $w_z=\#\{(a,e)\in D^2:e-a=z\}$. The strict criterion for every rational $r$ is the reachable graph on $[-s,s]$ with arrows $t\to bt-z$ of weight $w_z$. An internal branch in a reachable cyclic component is exactly the criterion for positive dimension. The graph also decides empty, finite or countably infinite rational intersections by §3.1. For $r=a/(b-1)$, by reflection assume $0<a<b-1$ (the endpoint cases $|r|\ge1$ are immediate and $r=0$ has full dimension). The only possible states are $r$ and $r-1$ in $[-s,s]$. With these in that order the matrix is

```math
\begin{pmatrix}w_a&w_{a+1}\\ w_{a-b}&w_{a-b+1}\end{pmatrix}.
```

Delete states outside the interval or unreachable from $r$, then use the Perron and branching tests. Thus this class needs at most a quadratic spectral computation. For $r=a/b^k$, the residual after $k$ steps is integral. If 0 is reachable after $k$ steps the strict dimension is $\log_b(b-1)$, because all diagonal digit pairs are then possible. Otherwise only the endpoints $\pm1$ can remain, and only if $s=1$. Each forces an extreme difference and a single path, giving at most finitely many rationals. For eventual avoidance, every such translation has full dimension because its phase is eventually zero.

For the ternary middle-third Cantor set $C$, write $r/2$ in balanced ternary on $[-1/2,1/2]$ using digits $-1,0,1$. A nonzero digit fixes the pair $(a,e)$ and a zero digit gives two choices. The maps $t\mapsto 3t-z$ on $[-1/2,1/2]$ have disjoint inverse interiors, with boundary ties giving the two expansions terminating in opposite constant extremes. In particular each rational shift in $[-1,1]$ has at most two such expansions, each eventually periodic by the finite residual grid and determinism away from ties. The exact strict dimension is $\log_3 2$ times the largest fraction of zero digits in any of their periods. The product of choices at the zero positions gives the lower dimension by uniform cylinder mass and gives the upper by counting cylinders. If every period has no zero, the intersection is finite because only finitely many positions then offer a choice. For $r=1/2$ the digits of $r/2$ alternate between 1 and $-1$. For $r=a/3^k$ in $[-1,1]$, the strict intersection has full Cantor dimension for even $a$ and is finite for odd $a$. Indeed an integral odd difference after multiplication by $3^k$ must leave residual $1$ or $-1$, whereas for even $a$ one can expand $a/2$ in $k$ balanced integer ternary digits, giving residual 0. These formulas concern real translations without reducing modulo 1.

**Finite certificate.** For $1\le m\le8$, use the shifts in order $-1/2,-1/3,-1/4,0,1/4,1/3,1/2$. In the following rows `R` means a nonempty rational-only intersection and `P` means positive dimension for $x\in C$ with $mx+r\in C$. The exact test applies to all positive integer $m$ and rational $r$.

```text
m=1  RRPPPRR
m=2  PRRRPRP
m=3  RRPPPRR
m=4  RPRPPPR
m=5  PRPRPRP
m=6  PRRRPRP
m=7  PRPPPRP
m=8  PRRRRRP
```

For conclusions about infinitely many ternary `1` digits in $mx+r$, one needs the eventual graph of §3.1. In particular $m=2,r=0$ and $m=1,r=1/2$ exclude eventual simultaneous avoidance, so they force infinitely many such digits in the image of every irrational $x\in C$. A strict exclusion alone gives only escape from $C$. For example $r=1/3$ with $m=1$ (and likewise $m\in\{3,7\}$) gives a rational-only strict intersection yet permits irrational points in the eventual intersection via the forward phase $0$, whereas $m\in\{2,5,6,8\}$ remain rational-only even eventually. The additive identities $C+C=[0,2]$ and $C-C=[-1,1]$ certify ordinary sums and differences and allow rational-only fibers. **Open.** These affine statements do not settle Mahler's question about irrational algebraic points of $C$. [W1-A-Alt, additive structure](w1-a-alternative-sonnet.md#25-barrier-b2-additive-structure) · [EOP-13 and Mahler's question](w1-o-external-problems-sol.md#4-mahler-and-weak-digit-occurrence)

## 4. Integer order lifts and Euler product counts

### 4.1 Integer binary lifts

**Finite certificate.** Each line gives template length, source order, target order, multiplier, source code and target code. Codes are read as binary words padded to the given length, with cyclic frequencies. The multiplication is modulo $2^L-1$ at length $L$.

```text
L   k  K  m  source      target
 8  1  3  7         149        23
16  1  4  7       19087      2539
32  1  5  7  3691939935  73775775
32  2  5  7  1851240836  73783967
32  3  5  7  1851398084  74884703
```

**Paper proof.** Every such cyclic congruence gives an exact lift of limiting word-frequency order for an irrational $X$. Let $U$ and $V$ be the codes, $Q=2^L-1$, $mU\equiv V\pmod Q$ and $H=\sum_{j\ge1}2^{-2^j}$. Then take $X=U/Q+H$ and observe that $mX$ differs from $V/Q+mH$ by an integer. The rational phases from either template have distance at least $2^{-W}/Q$ from every word boundary of fixed width $W$, since the nontrivial template denominator is coprime to 2. For either perturbation, discard shifts for which a supporting power of $H$ lies in the next $D_0$ positions, with $D_0$ a constant chosen so that $m2^{-D_0}<2^{-W}/Q$. There are $O_{m,W,Q}(1+\log N)$ such shifts through $N$. Earlier terms scale to integers and the remaining tail at other shifts is at most $m2^{-D_0}$. Therefore the word is unchanged at every other shift, which gives a carry-free comparison there for both templates. The sparse binary expansion of $H$ is irrational because it has infinitely many ones and unbounded zero runs, and so are $X$ and $mX$. [W1-DE, Theorem 9](w1-de-log-order-sol.md#5-arithmetic-order-ladders-e)

**Paper proof.** There is an explicit lift $1\to K$ for every $K\ge2$. Take $L=3\cdot 2^K$, $Q=2^L-1$ and $U=Q/3+1$. The source is the alternating word `(01)` repeated to length $L$ with its last `01` changed to `10`. Its one-digit counts are equal, and each of `00` and `11` occurs just once cyclically, so it fails order two. Since $6\mid L$, $9\mid Q$ and $U\equiv1\pmod3$. The identity $Q=3(U-1)$ gives $\gcd(U,Q)=1$. For $V$ take any binary de Bruijn cycle of order $K$ repeated three times. It can be obtained by an Euler circuit of the binary graph on $(K-1)$-words, taking unused exits in digit order. Its exact order is $K$, since its underlying period has length $2^K$ and supplies at most that many $(K+1)$-words. The least positive residue $m=VU^{-1}\bmod Q$ now supplies the integer lift. It exceeds one since the source and target have different exact orders. The sparse perturbation proves the lift for irrational inputs. These templates are constructed for the lift, with no claim about the exact normality order of an unresolved benchmark.

### 4.2 BC-28 in all power radices

**Paper proof.** Write $E_b=\prod_{n\ge1}(1-b^{-n})$. For BC-28 fix $r\ge1$ and put $B=3^r$, $T=B-1$. The exact ternary digit formula for $E_3$ starts `1200`, followed at one-based positions $a_j=j(6j-1)$, $j\ge1$, by blocks $1\,0^{2j}\,2^{4j}\,1\,2^{2j+1}\,0^{4j+2}$. Each base-$B$ digit has starting position $1$ modulo $r$ in ternary. For all sufficiently large $j$ the following are the only nonextreme codes produced by block $j$:

- For the marker at $z=a_j$, put $h=(z-1)\bmod r$. The grouped code is $3^{r-1-h}$ at zero-based index $\lfloor(z-1)/r\rfloor$.
- For the marker at $z=a_j+6j+1$, use the same position rule and the code $T-3^{r-1-h}$.
- For the cut after position $z=a_j+2j$, put $t=z\bmod r$. If $t>0$, the code at index $\lfloor z/r\rfloor$ is $3^{r-t}-1$. For the cut after $z=a_j+8j+2$ use the same position rule and the complementary code $T-(3^{r-t}-1)$.

The markers sit between equal extreme runs, and the cuts are where the extreme digit changes without a marker. The four neighborhoods are disjoint once $j$ is large enough for the given $r$. A block can contribute a marker via a group beginning in the preceding block, which is accounted for by the index formula. All other grouped codes are extreme. The event codes depend only on $j\bmod r$. For each $d\notin\{0,T\}$ let $M_d$ be its multiplicity among the events on any complete set of $r$ block residues. The exact leading count in the first $N$ base-$B$ digits is

```math
C_d(N)=\frac{M_d}{r}\sqrt{\frac{rN}{6}}+O_r(1).
```

This follows because the number of blocks at ternary depth $rN$ is $\sqrt{rN/6}+O_r(1)$, and at most a bounded number of events are undecided by the final incomplete block. Positive $M_d$ gives recurrence with gaps $O_r(\sqrt N)$, and gaps of that order occur arbitrarily late since only a bounded number of events occur per block. A zero $M_d$ means only a possible finite initial correction, which is found from the explicit initial digits and the small blocks. The extreme digits each occur $N/2+O_r(\sqrt N)$, by the two extreme ternary digit counts after discarding the $O_r(\sqrt N)$ groups meeting an event. [Exact ternary blocks and extreme counts, GF-03](../phase20/euler-product.md#1-the-pentagonal-expansion-and-the-exact-digits)

At $r=3$ the positive multiplicities are all one, for `1, 2, 3, 8, 9, 17, 18, 23, 24, 25`. Each has count $\sqrt{N/2}/3+O(1)$. The initial triple `120` supplies code 15 once. The rules hold already for $j=1$ in this grouping, as the first block's markers and its unaligned cut fall in distinct groups, and every later block has larger separations. Thus every remaining nonextreme code is absent throughout. Each recurring rare code occurs at exactly one event type in one residue of $j$ modulo 3. Its successive positions are of the form $n_j=(6j^2+O(j))/3$ with a fixed linear and constant correction on that residue class, giving $(n_{j+3}-n_j)/\sqrt{n_j}\to6\sqrt2$.

### 4.3 BC-30 and extreme words of the Euler cube

**Paper proof.** For any $b\ge2$, put $B=b^r$ and fix a base-$B$ word of width $w\ge1$. Set $M=\sqrt{2rN}$ and $F(N)=M\log_b M/r$. For the two constant extreme words, their counts through the first $N$ starts in $E_b^3$ satisfy

```math
C_{0^w}(N)= C_{(B-1)^w}(N)+O_{b,r,w}(\sqrt N)
=\frac{N}{2}-\left(\frac12-B^{-w}\right)F(N)+O_{b,r,w}(\sqrt N).
```

For comparison W1-A gives $B^{-w}F(N)+O_{b,r,w}(\sqrt N)$ for each other word. For each extreme word the limsup of the gap to its next occurrence, divided by the square root of its current start, is exactly $\sqrt{2/r}$. This includes the base-4 extreme digits of BC-30. [W1-A, Theorem 11](w1-a-digit-recurrence-sol.md#a6-quantitative-occurrence) · [External input, Jacobi identity](https://dlmf.nist.gov/20.5)

To prove the refinement, use Jacobi's signed triangular expansion and its effective coefficient $A_n=2n$ for even $n$ and $A_n=-(2n+1)$ for odd $n$. With $T_n=n(n+1)/2$, the code of a length-$rw$ word ending at $J=T_n-h$ is $\lfloor A_n/b^h\rfloor\bmod B^w$ if the word starts at or beyond shift $T_{n-1}$. All seams together cost $O_{b,r,w}(M)$ starts. Fix $H=\lceil\log_b(2M+4)\rceil$. Offsets $h\ge H$ away from the seams give the extreme prescribed by the parity of $n$. As a baseline on every triangular gap, count the parity extreme throughout. Its two totals are $N/2+O_{b,r,w}(M)$, by summing the alternating gap lengths $n$ and allowing bounded rounding error per gap. In offsets $0\le h<H$ the baseline assigns $MH/(2r)+O_{b,r,w}(M)$ words to each extreme. Here each parity class has half the complete gaps and $H/r+O(1)$ eligible offsets per gap. The actual count on those offsets is $B^{-w}MH/r+O_{b,r,w}(M)$ for each code including the extremes: for each $h$ and class of $n$ modulo $2r$, the effective coefficients form an arithmetic progression of step $4r$ in absolute value. For $h$ above a fixed cutoff, $\gcd(4r,b^{h+rw})$ divides $b^h$, so the code occupies fraction $B^{-w}$ of a full progression period. Truncated-period errors are $O(b^{h+rw})$ each and sum to $O_{b,r,w}(M)$ geometrically. Small offsets, early inadmissible ends and the final incomplete triangular gap likewise cost $O_{b,r,w}(M)$. The baseline replacement proves the expansion.

For the gap constant, each triangular gap has a core of $n/r-O_{b,r,w}(\log n)$ aligned starts on which it is completely filled by its parity extreme. This follows by taking $h\ge\lceil\log_b(2n+2)\rceil$ and excluding seams. Cores of the two parities alternate, so any gap between successive occurrences of one extreme crosses at most one opposite-parity core and has length at most $n/r+O_{b,r,w}(\log n)$ near that core. Opposite-parity cores also supply empty intervals of the matching lower size, and at their endpoints the aligned starts are $n^2/(2r)+O_{b,r,w}(n)$. These bounds give the stated limsup. The sparse mixed words retain the sharp gap order of W1-A.

## Exact replay and evidence scope

**Finite certificate.** The verifier uses integers and `Fraction` with explicit failures in both interpreter modes. It replays same-level and mixed-level windows, linearization for simultaneous radices with both prime and composite residual clocks, certified gap words and alternative CRT branches. It checks all 512 ternary pair languages and the dyadic stitch carry identities, then independently compares doubling with the strict affine graph and the ternary translation graph with balanced ternary. It checks the stated lift congruences and cyclic counts, and compares Euler digit rules with direct alternating-series floors. The asymptotic assertions rely on the paper proofs and the named external inputs. The file adds no kernel-verified or Lean-supported paper proof claims. Cross-model review is not independent human peer review.
