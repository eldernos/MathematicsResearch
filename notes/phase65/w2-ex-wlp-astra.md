# Phase 65 · W2-Ex-WLP-Astra · Circle limits, parity and joint windows

**Paper proof.** For each real orbit the two extreme discrepancies are the minimum and maximum discrepancy of its circle limits. For even bases the positive parity frontier of individual orbits equals the invariant-measure frontier, including attainment. Parity itself can jump at the identified endpoint. The jump has a favorable sign for this transfer.

Two further conclusions use ordered digits. A stationary one-step base-4 Markov law with positive parity $p$ and $D=p/4$ satisfies **$63p^2+85p\le32$**, hence $p<307/1000$. In odd bases the elementary centered parity bound is attained exactly on $[2/b-1,1]$. Finally a single sparse pair works simultaneously in bases 4 and 16. Every fixed nonzero integer projection satisfies the radix hypothesis at exponent 1, every sufficiently late proportional window spans with growing multiplicity, and both discrepancies tend to 1.

## Inputs and scope

Base `250deacac3e2a771e6ea40e00ef4a8fb92737f57`, branch `research/phase-65-classical-repetitions`. The Wave I notes are working-tree inputs. Short SHA-256 prefixes below identify the copies consulted.

| Source | Input used |
|---|---|
| [W §§0, 3–5](w1-w-sharp-parity-opus.md) (2061b547b4eb), [audit](r1-w-sharp-parity-review-astra.md) (fa14428529fa), [recheck](r1-w-recheck-astra.md) (83c72aa28a7b) | Invariant lower bound, constructed atomless laws, strictness, asymptotic and existence. The finite upper comparison uses the actual law. |
| [LP §1 and §§2.3, 3.3](w1-lp-ln2-pi-neon.md) (initially f715d5e9f711, rechecked at 688a0dcc8b8a), [audit, especially R1-05](r1-lp-ln2-pi-review-sol.md) (50b7b1107af7) | Signed convention, finite inequalities and the precise projected-data neighborhoods. We derive the limit criterion again. |
| [Add §§1–4](w1-add-schanuel-joint-opus.md) (ecca348cb44d), [recheck](r1-add-schanuel-recheck-sol.md) (6826c74dfa0b) | Column, window, projection and cancellation statements. No use of the B5 output caption or an assumed converse. |
| [Phase 64 W §§1, 5](../phase64/w1-w-parity-opus.md) | Equality problem for one-step Markov digits. Section 4 below derives its own necessary conditions. |

Sections 1–2 establish the transfer. Section 3 applies W and compares LP. Sections 4–6 are separate arguments. None requires the literal constants to satisfy a digit hypothesis. The exchange, including the new deductions, is a self-review. Cross-model review is internal review and is not independent human peer review.

## 1. Discrepancy is continuous on circle probabilities

Write $\mathbb T=\mathbb R/\mathbb Z$, $T(y)=by\bmod 1$ for integer $b\ge2$, $\nu_N=N^{-1}\sum_{i=0}^{N-1}\delta_{T^ix}$ and $\mathcal L_b(x)$ for the set of subsequential weak limits as $N\to\infty$. Represent points in $[0,1)$. Define

$$
D(\nu)=\sup_{0\le s<t\le1}|\nu([s,t))-(t-s)|,\qquad D_N=D(\nu_N).
$$

Let $D^-,D^+$ be its liminf and limsup. A wrapping half-open arc has complementary nonwrapping half-open arc with opposite error. Thus $D$ is also the supremum of **positive** excess over oriented half-open arcs, allowing the empty and full arcs. This includes an atom at zero exactly once.

**Lemma 1 (Paper proof).** If $\nu_j\Rightarrow\nu$ on the circle, then $D(\nu_j)\to D(\nu)$, even for atomic limits. Moreover $D(\nu)=1$ exactly for point masses.

Choose a finite circular partition of mesh at most $\epsilon$ whose endpoints avoid the countably many atoms of $\nu$. The largest positive excess $G$ over unions of consecutive partition cells, including empty and full unions, is continuous at $\nu$ under weak convergence. Indeed there are finitely many such sets and all their boundaries have zero mass. For *every* probability $\rho$, enlarge any arc to the covering grid arc, at a cost in length of at most $2\epsilon$. Then $G(\rho)\le D(\rho)\le G(\rho)+2\epsilon$. Send $\epsilon$ to zero. Uniform convergence of prefix distribution functions at jumps was never used.

If $D=1$, arcs with excess approaching 1 have lengths approaching zero and masses approaching 1. Extract a convergent subsequence of their starting points. Every neighborhood of the limit eventually contains these arcs, so its mass is 1. Shrinking neighborhoods give a unit atom. Conversely arbitrarily short arcs starting at any given atom capture it. This proof works when the arcs straddle $0=1$.

**Theorem 2 (Paper proof).** The limit set is nonempty and compact by weak compactness of probabilities on a compact metric space. Every member is invariant, since integration of $f\circ T-f$ against $\nu_N$ gives $(f(T^Nx)-f(x))/N$ for continuous $f$, and $T$ is continuous on the circle. Lemma 1 and subsequences realizing the two extremes give

$$
D^-=\min_{\mu\in\mathcal L_b(x)}D(\mu),\qquad
D^+=\max_{\mu\in\mathcal L_b(x)}D(\mu).
$$

Put $\mathcal F_b=\{\delta_{h/(b-1)\bmod 1}:0\le h<b-1,\ h\in\mathbb Z\}$. An invariant unit atom lies there since $(b-1)y=0$ modulo 1. Thus

$$
D^-<1\iff\mathcal L_b(x)\setminus\mathcal F_b\ne\varnothing,\qquad
D^+<1\iff\mathcal L_b(x)\cap\mathcal F_b=\varnothing .
$$

A mixture of distinct fixed atoms passes the first test. It is concentration on **one point** that fails. Working on the half-open line with its ordinary weak topology would lose tightness at the right endpoint.

### Receiving LP's modes on the circle

For $b=2m$ take $H_b=\{1-m,\ldots,m-1\}$, a complete set of residues modulo $b-1$. Use $R_i=\lfloor b^ix+1/2\rfloor$, $\Delta_i=R_{i+1}-bR_i$, $a_h(N)=N^{-1}\#\{i<N:\Delta_i\ne h\}$ and $m(N)=\min_h a_h(N)$. For $h\in H_b$ put

$$
A_h=[(h-1/2)/b,(h+1/2)/b)\pmod1,\qquad
M_b(\mu)=1-\max_{h\in H_b}\mu(A_h).
$$

The centered representative $e_i=b^ix-R_i$ gives $\Delta_i=\lfloor be_i+1/2\rfloor$. Thus $1-a_h(N)=\nu_N(A_h)$. Other tie rules change at most two rows, since a half-integer becomes integral at the next step. Every invariant $\mu$ gives zero mass to $T^{-k}\{0\}\setminus\{0\}$ for each $k\ge1$, by invariance and inclusion of zero. The endpoints of the mode arcs land on $1/2$ and then zero, and none is zero. Therefore along **any** $\nu_{N_j}\Rightarrow\mu$,

$$
a_h(N_j)\to1-\mu(A_h),\qquad m(N_j)\to M_b(\mu).
$$

If $\mu(A_h)=1$, invariance puts almost every forward orbit in this arc for all time. The bounded centered errors then obey $e_{i+1}-h/(b-1)=b(e_i-h/(b-1))$, forcing $e_0=h/(b-1)$. The converse holds since that fixed point lies strictly inside its mode arc.

If every limit is a fixed unit atom, only **one** can occur. Otherwise the averages of a continuous function separating two of the points would have two different limit values and successive differences at most $2\|f\|_\infty/(N+1)$. Crossing any intermediate value outside the finite list of fixed-point values infinitely often gives a further limit by compactness, a contradiction. Consequently $D^-=1$ means convergence to one such atom, whereas $D^+=1$ only needs a subsequence. This derives LP's equivalences

$$
D^-<1\iff\forall h\ \limsup_N a_h(N)>0,\qquad
D^+<1\iff\forall h\ \liminf_N a_h(N)>0 .
$$

There is no formal interchange of a minimum and a limsup here. The literal exclusions are the three modes $-1,0,1$ for $\ln 2$ in base 4 and the fifteen modes $-7,\ldots,7$ for $\pi$ in base 16. Neither exclusion has been established.

## 2. Parity can jump, with a determined sign

For $C_j=[j/b,(j+1)/b)$ use $\Pi(\rho)=\sum_{j=0}^{b-1}(-1)^j\rho(C_j)$ and $\Pi_N=\Pi(\nu_N)$, the contrast of the first $N$ greedy fractional digits. Suppose $\Pi_{N_k}\to p$ and a sub-subsequence of $\nu_{N_k}$ tends to $\mu$. Lift each point to its greedy right-infinite digit sequence. Pass further to a weak limit $\sigma$ of the empirical shift laws on the compact full shift. The shift commutes with greedy coding of the orbit. Telescoping gives stationarity. First-digit cylinders are clopen, so their signed sum under $\sigma$ is $p$. The continuous map $\omega\mapsto \sum_{j\ge1}\omega_j b^{-j}\bmod 1$ pushes $\sigma$ to the same $\mu$.

For either constant sequence $u=0^\infty$ or $u=(b-1)^\infty$, the preimage of $\{u\}$ under any shift power has mass exactly $\sigma\{u\}$ and contains $u$. Thus eventually constant tails of these two kinds have no further mass. In particular no nonzero interior $b$-adic boundary can carry limiting mass from either side. The constant top sequence alone changes its first digit upon greedy recoding, from $b-1$ to 0. For even bases, with $q=\sigma\{(b-1)^\infty\}$,

$$
\Pi(\mu)=p+2q,\qquad 0\le q\le\mu\{0\}.
$$

This holds for every such $\mu$, with $q$ then determined by $p,\mu$. For odd bases the change is zero. At $x=0$ all digits are zero. At $x=j/b$ the first digit is $j$ and every subsequent digit is zero. Neither example incurs a jump. Points $j/b\pm b^{-k}$ have opposite first-digit signs for even $b$, including at the seam. A single such approach at an interior endpoint cannot survive invariance.

**Failed equality transfer.** Concatenate $0^{7j}(b-1)^j$ for $j=1,2,\ldots$. The block in progress has negligible relative length, and for each fixed $K$ only $O(K\sqrt N)$ starts cross a seam within $K$ digits. Hence the symbolic limit puts mass $7/8$ at constant zero and $1/8$ at constant top. We have $p=3/4$, $\mu=\delta_0$, $\Pi(\mu)=1$, $D_N\to1$ and $m(N)\to0$. Equal block lengths give the R1-05 example, with contrast zero and ordinary fractional-part means tending to $1/2$. More generally any prescribed $p\in(-1,1)$ works by using lengths $\lfloor (1+p)j/2\rfloor$ and the remainder of $j$. Thus even a fixed positive excess alone supplies no positive lower bound for the mode deficit.

## 3. The exact single-orbit frontier

Take $b=2m\ge4$, $r=1/b$, $P=(m-1)/(b-1)$ and $c=1-P$. For $p=P+\delta$, $0<\delta\le c$, write $D_{\min}(p)=p/b+\eta(\delta)$ for W's invariant minimum. Its comparison functions are

$$
S(t)=\sum_{n\ge1}\min(b^{-n-1},t),\qquad
\Psi(t)=bmS(t)-bt,\qquad \Phi(t)=b(m-1)t+bmS(t),
$$

$$
\widetilde\Phi(t)=b(m-1)t+(b+m-1)S\left(\frac{bmt}{b+m-1}\right).
$$

Use the increasing branch of $\Psi$ on $[0,r^2]$ only. W §5.2 gives the lower estimate for all invariant measures, atoms included. W §§3–5 supply the upper family, sharp limit and existence of a minimizer at positive parity.

**Theorem 3 (Paper proof).** Whenever $\Pi_{N_k}\to p$, for every corresponding circle limit,

$$
D(\mu)\ \ge\ \frac{p+2q}{b}+\widetilde\Phi^{-1}(\delta+2q)
\ \ge\ \frac p b+\widetilde\Phi^{-1}(\delta).
$$

Indeed the circle representative is an invariant probability for the fractional-part map, $\delta+2q\le c$, and Section 2 allows W's bound at that corrected contrast. Lemma 1 transfers the second lower bound to $\liminf_k D_{N_k}$. In fact $D(\mu)\ge (1+2q/p)D_{\min}(p)$, since diluting $\mu$ by Lebesgue measure with weight $p/(p+2q)$ on $\mu$ rescales all interval errors and gives parity $p$. Equality with the minimum requires $q=0$.

**Realization without ergodicity.** For any invariant probability $\rho$, lift greedily to a stationary digit law $\tau$. At stage $j$ approximate the distribution of words of length $j^2$ by rational weights with total absolute error at most $1/j$. Concatenate words with the integer multiplicities from a common denominator to form $B_j$. For a fixed word of length $k\le j$, its frequency in one copy, with arbitrary continuation, differs from the target by at most $1/j+2(k-1)/j^2$. Indeed every internal offset has the target marginal under the exact weights, and only the last $k-1$ offsets in each long word may cross a join. Predetermine the $B_j$ and repeat each at least once until the cumulative length through stage $j$ exceeds $(j+1)|B_{j+1}|$. In a prefix ending in stage $j$, an incomplete copy contributes at most $1/j$ of the length. The early stages have vanishing weight and all later complete copies have the stated errors. This proves convergence on all cylinders, hence weak convergence on the shift. The result cannot end in all top digits, as that would give the forbidden constant-top law for a greedy lift. Its base-$b$ sum is therefore a greedy real orbit. Coding continuously to the circle and applying Lemma 1 gives simultaneous convergence to $\rho$, $\Pi(\rho)$ and $D(\rho)$.

Apply this construction to a minimizer from W §5.7 (for $b=2m\ge4$ and $p\in(0,1]$; the same dilution + compactness + realization argument also gives $D_{\min}^{\mathrm{orb}}(p)=D_{\min}(p)$ with attainment for $b=2$ and every $p\in(0,1]$, while the threshold $P=(m-1)/(b-1)>0$ and sharp excess law $\eta_{\rm orb}(\delta)=\eta(\delta)$ apply to $b=2m\ge4$, $p=P+\delta$). Thus the infimum of $\liminf_k D_{N_k}$ over all orbits and subsequences with contrast limit $p$ is exactly $D_{\min}(p)$, achieved even with full-sequence convergence. Write $\eta_{\rm orb}$ for this infimum minus $p/b$. Applying the construction also to W's atomless $\mu_t$ gives actual orbits $x_t$, with $\delta=\Psi(t)$, and

$$
\Phi^{-1}(\delta)\le\widetilde\Phi^{-1}(\delta)\le
\eta_{\rm orb}(\delta)=\eta(\delta)
\le D(\mu_t)-p/b<t=\Psi^{-1}(\delta)\quad(0<\delta\le c-r).
$$

The last strict inequality and the saving $p/b+t-D(\mu_t)=\Theta_b(t^2)$ as $t\downarrow0$ are W §3. This realizes both the sharp leading constant and the actual upper family on individual orbits. Exact optimality of that family at finite $\delta$ would be false in general, by W §5.5 examples A and C. The inherited limit is

$$
\lim_{\delta\downarrow0}\frac{\eta_{\rm orb}(\delta)\log_b(1/\delta)}{\delta}
=\frac1{bm}.
$$

For base 4 the threshold, upper construction range for $\delta$ and limit constant are $1/3$, $(0,5/12]$ and $1/8$. For base 16 they are $7/15$, $(0,113/240]$ and $1/128$.

### The quantitative LP comparison

The mode arcs have length $r$. Thus $M_b(\mu)\ge 1-r-D(\mu)$, also valid for the empirical half-up convention. Passing LP (1.2″) for $N\ge2$ and (1.1) for each fixed $K\ge1$ to a limit gives, with $c_b=(2b-3)/(b-1)$,

$$
\min(1/(2b^2),M_b(\mu))\le1-D(\mu)
\le\inf_{K\ge1}\{K M_b(\mu)+c_b b^{-K}\}.
$$

The upper estimate also follows by a union bound on $K$ adjacent mismatches and the diameter of the resulting fixed-mode run. Along the parity subsequence the first minimum is at most $1-p/b-\widetilde\Phi^{-1}(\delta)$ in every limit. This inequality alone is weak because of the cutoff. On $x_t$, writing $d=p/b+t\le r$, the stronger comparison is

$$
m(N)\to M_b(\mu_t)>1-r-d\ge1-2r,\qquad
1-D_N\to1-D(\mu_t)>1-d\ge1-r>1/(2b^2).
$$

So the LP minimum equals its cutoff eventually. The two bounds address different extremes of discrepancy. Section 2 shows why extrapolating this large mode deficit to every orbit at the same parity fails.

## 4. What the lag identity loses, and a base-4 Markov bound

**Failed branch.** The identity $2\sum_{r=1}^{N-1}\mathrm{dis}_r=N^2-\sum_c n_c^2$ counts unordered pairs of unequal labels twice. It forgets their order. Words 0011 and 0101 give different lag vectors with equal sums. In base 4, the stationary half-half mixture of the constant 0 and 1 sequences and the stationary alternating 01 sequence are both one-step Markov. The centered increments equal the digits because every tail is at most $1/3$. They have the same increment distribution and parity, yet their point pairs $\{0,1/3\}$ and $\{1/15,4/15\}$ give discrepancies $2/3$ and $4/5$. Generic realizations from Section 3 therefore agree in limiting normalized lag sum. Even knowing the limiting histogram does not recover discrepancy. For odd bases constant digits 0 and 1 already have opposite parity and zero lag sum with consistent shifted rounding. The projected-data substitutes of LP likewise impose no one-step transition identity on a candidate law. We instead retain the ordering of the two extreme digit runs.

**Theorem 4 (Paper proof).** Suppose the greedy digits of an invariant base-4 probability form a stationary one-step Markov chain, with parity $p>0$ and $D=p/4$. Then

$$
63p^2+85p-32\le0,\qquad
p\le \frac{\sqrt{15289}-85}{126}<\frac{307}{1000}<\frac13 .
$$

This proves a strict gap from the unrestricted ceiling and the upper side of the numerical interval suggested in Phase 64. The lower side $p\ge 3/10$ for some equality example and the actual supremum remain open.

**Proof.** Write $a=1+p$, $c=1-p$ locally. Each of the two even cells must have mass $a/4$, and each odd cell $c/4$, since their errors sum to $p/2$ and $-p/2$ respectively and have magnitude at most $p/4$. To see $p\le1/3$ directly, each even cell has final segment of length $s/4$ with mass at least $s/4$, by subtracting its prefix. Invariance of the last $s$ units of the interval gives $M(s)\ge s/2+M(s/4)$, where $M(s)=\mu([1-s,1))$. Iteration at $s=1/4$ gives $c/4\ge1/6$. In particular all four stationary masses are positive.

Let $T_{ij}$ be the transition matrix, $F_i(t)$ the conditional probability that the tail following digit $i$ represents a number in $[0,t)$, and $U_i(t)=1-F_i(1-t)$. The forward error $\mu([0,x))-x$ attains both 0 and $p/4$ at grid points. Its oscillation equals $D$, so it stays between them. Inside each cell this gives

$$
t\le aF_i(t)\le t+p\quad(i=0,2),\qquad
t-p\le cF_i(t)\le t\quad(i=1,3).
$$

In particular $aU_i(t)\ge t$ on the even rows and $cU_i(t)\le t$ on the odd rows. The Markov property gives $F_i(t/4)=T_{i0}F_0(t)$ and $U_i(t/4)=T_{i3}U_3(t)$, exactly with these half-open conventions.

1. **Repeated tops.** From $c T_{33}^k\le4^{-k}$ ($k\ge1$) and $a T_{03} T_{33}^{k-1}\ge4^{-k}$ ($k\ge2$), taking $k$-th and $(k-1)$-th roots gives $T_{33}=1/4$. Put $u=aT_{03}$, $v=aT_{23}$ and $z=\min(u,v)\ge1/4$. Stationarity in column 3 gives $u+v\le3c/4$, hence $z\le3c/8$.
2. **Repeated zeros.** From $a T_{00}^k\ge4^{-k}$ we have $T_{00}\ge1/4$. Both $T_{00},T_{20}$ are at most $(1/4+p)/a$, so their sum is strictly less than 1 since $p\le1/3$. Column 0 then needs some odd $i$ with $T_{i0}>0$. Now $cT_{i0}T_{00}^{k-1}\le4^{-k}$ gives $T_{00}=1/4$. Column balance implies
   $$
   c(T_{10}+T_{30})=a(3/4-T_{20})\ge (2-p)/4=:L.
   $$
3. **The common prefix.** Both even rows give $zU_3(t)\ge t/4$ by looking at their final subintervals of length $t/16$. Thus $cF_3(s)\le c-c(1-s)/(4z)$. Also $cF_1(s)\le s$. At $s=3/16$ the Markov recursion on both odd rows gives the same factor $F_0(3/4)=1-u/a$. Adding the two estimates yields
   $$
   L(1-u/a)\le c(T_{10}+T_{30})(1-u/a)
   \le c+3/16-13c/(64z).
   $$
4. **Elimination.** Substitute $u\le 3c/4-z$ on the left. The necessary condition becomes
   $$
   B(z):=L(1-(3c/4-z)/a)+13c/(64z)-c-3/16\le0 .
   $$
   This is decreasing on $0<z\le3c/8$, since $L/a\le1/2$ and $13c/(64z^2)\ge13/(9c)>1/2$. Thus $96aB(3c/8)=63p^2+85p-32\le0$. The polynomial is increasing for $p>0$ and positive at $307/1000$. This proves the claim.

For comparison, testing the row-3 bound only at $s=1/4$ and retaining $cT_{10}(1-u/a)\le3/16$ would give $3p/4\le3a/[4(2+7p)]$ using $u\le3c/4-1/4$, hence the weaker $7p^2+p\le1$. The shared $3/16$ argument replaces that bound. Neither test is a sufficiency criterion.

## 5. Odd bases have a different linear range

**Theorem 5 (Paper proof).** Let $b=2m+1\ge3$. For every invariant law of parity $p$,

$$
D\ge\frac{|p-1/b|}{b-1}.
$$

Equality is possible exactly for $2/b-1\le p\le1$. These are also the equality parameters for a single orbit with convergent parity and limiting discrepancy. The full optimum for $-1\le p<2/b-1$ is left open here.

**Necessity.** The $m$ odd cell errors sum to $(1/b-p)/2$, proving the bound. For $p<1/b$ at equality every odd cell has mass $1/b+D$. Subtracting either end leaves at least $t/b$ in the opposite segment of length $t/b$. For $H(t)=\mu([0,t))$ and $M(t)=\mu([1-t,1))$, invariance and the separate even extreme cells give

$$
H(t)\ge mt/b+H(t/b),\qquad M(t)\ge mt/b+M(t/b).
$$

Each is at least $t/2$ by iteration. The two extreme cells together have mass at least $1/b$, and all even cells together have mass $(1+p)/2$. This proves the restriction. In fact the wrapping pair alone gives $D\ge2/b-(1+p)/2$, sometimes stronger. At $b=3$ this latter bound can coincide with the original bound, so the iteration is important.

**Two endpoint constructions.** Work with continuous nondecreasing functions $F$ on $[0,1]$ with endpoints 0 and 1. On a branch $x=(j+t)/b$ put

$$
(\mathcal T F)(x)=\frac{\sum_{i<j} w_i+B_j(F(t))}{b}.
$$

Here $B_j(0)=0$, $B_j(1)=w_j$, each branch function is nondecreasing with Lipschitz constant at most 2, and $\sum_jB_j(z)=bz$. The branches glue, the weights sum to $b$, and the sup-norm contraction factor is $2/b<1$. Iteration from the identity converges uniformly to a continuous distribution function. The mass of each branch prefix of length $t/b$ is $B_j(F(t))/b$ at the fixed point. Their sum is $F(t)$, giving invariance on all prefixes and hence on Borel sets. Its digit masses are $w_j/b$.

* **Positive endpoint $p=1$.** Use weights $3/2$ at the two extremes, 2 at the other even digits and 0 at odd digits, with $B_j(z)=w_j z$. Preserve $2t/3\le z=F(t)\le1-2(1-t)/3$. For the lower inequality at the output, the scaled value on branch 0 is $3z/2\ge t$. On an odd branch it is $j+1/2\ge2(j+t)/3$. On an even branch $j\ge2$ it is $j-1/2+w_jz\ge2(j+t)/3$. Reflection gives the upper inequality. On branch 0 the scaled error $3z/2-t$ lies in $[0,1/2]$, and the last branch is its reflection in the bounds. On odd branches the error is $1/2-t$, and on interior even branches it is $-1/2+2z-t$. Both lie in $[-1/2,1/2]$.
* **Negative endpoint $p=2/b-1$.** Use $B_0(z)=\min(z,1/2)$, $B_{b-1}(z)=\max(0,z-1/2)$, $B_j(z)=2z$ for odd $j$, and zero on the remaining even digits. The sum is $bz$. Preserve $t/2\le z\le(1+t)/2$. The scaled errors are $\min(z,1/2)-t$ on branch 0, its reflected bound on the last branch, $-1/2+2z-t$ on odd branches, and $1/2-t$ on interior even branches. They all lie in $[-1/2,1/2]$. The lower cone bound follows on branch 0 from $\min(z,1/2)\ge t/2$, and elsewhere from $x-1/(2b)\ge x/2$. Reflection gives the upper bound.

In both constructions the stated cone is closed and contains the identity, and $|F(x)-x|\le1/(2b)$ gives $D\le1/b$, exactly the elementary bound at these endpoints. Mix each law separately with Lebesgue measure to cover its side of $1/b$, scaling all errors by the mixing weight. Realize each law as in Section 3. Conversely Section 2 gives no parity jump in odd bases, so equality for an orbit forces equality for a limit measure. The even-base threshold function cannot simply be reused with shifted rounding.

## 6. Full affine span and all fixed radix projections still permit collapse

**Theorem 6 (Paper proof).** Fix an even $b\ge4$ and integer $s\ge1$. Let

$$
x=\sum_{k\ge1,\ k\ {\rm odd}} b^{-sk^2},\qquad
y=\sum_{k\ge1,\ k\ {\rm even}} b^{-sk^2}.
$$

The pair for $(b,s)=(16,1)$ is exactly the pair for $(4,2)$. Thus even the two different bases in the literal questions can be represented simultaneously. Use $(6,1)$ as another example.

1. **Digits and columns.** These are greedy expansions, with column $e_1$ at odd-indexed squares scaled by $s$, $e_2$ at even-indexed ones, and zero elsewhere. Each coordinate is irrational by unbounded gaps and infinitely many ones. In $W(n,L)=\{n+1,\ldots,n+L\}$ the number of marked places is
   $$
   \left\lfloor\sqrt{(n+L)/s}\right\rfloor-\left\lfloor\sqrt{n/s}\right\rfloor .
   $$
   For fixed $\lambda>0$ and $L=\lfloor\lambda n\rfloor$ this is $(\sqrt{1+\lambda}-1)\sqrt{n/s}+O(1)$. The two marks alternate, so the less frequent one occurs at least half this count minus one. Zeros occur $L-O_\lambda(\sqrt n)$ times. All three multiplicities therefore tend to infinity, also for every $L\ge\lambda n$ by containment. Their affine determinant is 1. For any fixed offsets the gaps eventually exceed the offset differences, so no two shifted marks coincide late, and the count estimates change by bounded terms. This gives the minimal recurrent spanning set at every offset. The multiplicities here are unbounded counts, not positive proportions for the two marks.
2. **The actual projection hypothesis.** Fix $(A,C)\in\mathbb Z^2\setminus\{0\}$ and $u=Ax+Cy$. Call a marked position active if its coefficient is nonzero and let $B=\max(|A|,|C|)$. Consecutive active gaps diverge and the next two active positions after $n$ are within $O_s(\sqrt n)$ of $n$ since at most every second square is skipped. Choose a fixed $J$ with $(b-1)B b^{-J}+B b^{-J}<1/2$. If the first active position is at least $J$ places ahead, put $n'=n$, otherwise put $n'$ at that first position. The next active position $r$ after $n'$ is then at least $J$ places ahead for all large $n$. In $(b-1)b^{n'}u$ the prefix through $n'$ is integral. The first remaining term is $(b-1)d b^{n'-r}$ with $1\le |d|\le B$. Because the gap following $r$ diverges, the absolute sum of later terms is at most $(b-1)b^{n'-r}/2$ eventually, by geometric summation. The full remaining tail is also at most $b B b^{-J}<1/2$ in absolute value. Writing $\|\cdot\|$ for distance to the integers and using $\|hv\|\le h\|v\|$ for positive integers $h$ gives
   $$
   \|(b-1)b^n u\|\ge b^{n-n'}\|(b-1)b^{n'}u\|
   \ge \frac{b-1}{2}b^{n-r}\ge b^{-\epsilon n}
   $$
   eventually for every $\epsilon>0$. This proves `MuStarLE b (Ax+Cy) 1` separately for **every** fixed nonzero integer pair. If a projection were rational, clearing its denominator would contradict the same assertion for a multiple. Hence $1,x,y$ are rationally independent. This proof needs neither S nor C.
3. **Modes, lags and discrepancy.** Every fractional tail is at most $1/(b-1)<1/2$, so $\Delta_i$ is exactly digit $i+1$. For either coordinate $a_0(N)\le\lfloor\sqrt{N/s}\rfloor/N\to0$. Each lag disagreement count is at most twice the number of ones. Away from at most $K\lfloor\sqrt{N/s}\rfloor+K-1$ starts, the next $K$ digits vanish. The arc $[0,b^{-K})$ contains every such point, so
   $$
   0\le 1-D_N\le K a_0(N)+(K-1)/N+b^{-K}.
   $$
   First take $N\to\infty$, then $K\to\infty$. Both coordinates have $D^-=D^+=1$ and circle limit $\delta_0$. Their parity tends to 1. This is consistent with Section 3, which gives a **lower** discrepancy bound. The sum $x+y$ has no carries and shares this collapse.
4. **Exact cancellation test.** For the pair as written the disagreements of $x+y$ against $x$ are precisely the even-indexed marks, numbering $\lfloor\sqrt{N/s}/2\rfloor$. More strongly, if $r$ is the first such position after $n$, then $b^{n-r}\le\|b^ny\|< b^{n-r+1}$ since the tail is below $1/2$ and the digits are at most 1. The strict cutoff in Add 4.1–4.2 gives $A_b(n;y)=r-n-1$ and our $x$ realizes it at every $n$. Indeed a longer agreement would force two fractional parts differing by $b^ny$ modulo 1 into a cell of length $b^{n-r}$. Thus even uniform superlogarithmic disagreement from Add 4.4 is compatible with a sublinear count for this particular $x$.

**Quantifier and rate checks.** A geometric support with just $O(\log N)$ edits cannot work for *all* ratios. For each fixed $K$ divide a sufficiently late dyadic interval into $K$ nearly equal parts. Each is a proportional window of ratio at least $1/(4K)$, so spanning forces an edit in each part for either coordinate. Summing over dyadic intervals forces edits divided by $\log N$ to diverge. The square construction supplies this growth at zero density. It also obstructs any claim from the adjusted-step chain conclusion alone because **every** late window of each fixed ratio already spans. In any fixed dimension cycle the coordinate of the mark through the unit vectors. The same count and projection proofs use at most that dimension many consecutive square indices per active gap. This covers the three-coordinate shape of Add 3.6–3.7.

Even algebraic independence can be added existentially. Allow each coordinate separately to move each of its marks by 0 or 1 position. Gaps still diverge, all arguments about projections, counts and individual collapse persist, and each coordinate has uncountably many choices independently. Choose successive real numbers outside the countable algebraic closure of the field generated by the previous ones over the rationals. To preserve the common base-4 and base-16 interpretation make these moves in base 16 first. No algebraic independence is asserted for the unperturbed explicit square pair.

**Projected-data version.** Keep only the terms $k\ge11$ in the common base-16 pair and add respectively

$$
\frac{\lfloor16^{80}\pi\rfloor-1}{16^{80}},\qquad
\frac{\lfloor4^{200}\ln 2\rfloor-1}{4^{200}} .
$$

The first edit is after the respective prefixes in both native bases. Both modified numbers lie strictly below their targets by less than $2\cdot16^{-80}$ and $2\cdot4^{-200}$ respectively. These fit the two BA-294 neighborhoods in LP §§3.3 and 2.3 because $2\cdot1024\cdot64^3<16^{17}$ and $2\cdot28\cdot201^2\,3^{200}<4^{200}$. Thus the **modified-series** substitutes retaining the stated reduced denominators, projected congruences and tail bounds can coexist with all the joint conclusions above on windows, linear projections and individual collapse. Finite base-power rational changes in either coordinate affect neither eventual projection distances nor late digits in either base. This does not retain the unmodified Taylor, atanh, BBP or Machin formulas. No such claim is made for other bases.

**Dependency boundary.** The Add 2.1 hypothesis with 1 gives affine span on every tail. Add 3.3 assumes a finite list of radix hypotheses and yields all late proportional windows. For the literal pair the supplied route to the latter via C stays **Conditional**. S and the Baker inputs are **External input** in their respective routes, and no field-membership assertion for $e$ enters. The example refutes an implication from the digit conclusions or even the fixed-base linear projection hypotheses. It does not model all arithmetic properties of the constants, all rational functions in their field or every base at once. Neither conditional statement is used to discharge another.

### Positive proportions in ordinary columns

**Corollary 7 (Paper proof).** Even a positive proportion of each of three affinely independent *ordinary* columns in every late proportional window is compatible with the same collapse. In cycle $j=1,2,\ldots$ write the three columns $(0,0),(b-1,0),(0,b-1)$ in this order, each $sj$ times. Through $N$ positions each column has count $N/3+O_s(\sqrt N)$, since completed cycles balance and the last cycle has length $O_s(\sqrt N)$. Subtract prefixes at $n+L$ and $n$ and divide by $L\ge\lambda n$. All three shares tend uniformly to $1/3$. Fixed offsets change only $O_s(\sqrt N)$ positions for each fixed offset vector, up to a constant depending on the offsets.

If the coordinate digit at position $i$ is $(b-1)v_i$ with $v_i\in\{0,1\}$, the nearest head rounds up precisely when the next bit is 1. Thus $\Delta_i=v_{i+2}-v_{i+1}$ for $i\ge0$. Only $O_s(\sqrt N)$ switches occur, so $a_0\to0$ and $D_N\to1$ for both coordinates. Replacing just the first run length by $6sj$ changes the three limiting proportions to $3/4,1/8,1/8$ and both contrasts to $3/4>P$, with the same discrepancy collapse.

Both versions also pass every fixed nonzero integer projection test. For such a projection let $v_i$ be the projected column divided by $b-1$, cycling through $0,A,C$. Then the projected number is
$$
(b-1)\sum_{i\ge1}v_i b^{-i}=v_1+\sum_{i\ge1}(v_{i+1}-v_i)b^{-i}.
$$
Nonzero changes are bounded integers with gaps tending to infinity and the next two within $O_s(\sqrt n)$ after $n$, since every cycle has at least two changes. The first-active-term proof in Theorem 6 applies verbatim with the maximum absolute change as $B$. Again base-16 top digits expand to pairs of base-4 top digits.

For **signed** columns the corresponding positive-proportion assumption would suffice. In a length-$n$ window after $n$, suppose columns each occurring at least $\theta n$ times span affinely for a fixed $\theta>0$ and all large $n$. For each coordinate and mode $h$ some such column is off the hyperplane where that coordinate equals $h$. Thus in a prefix of length $N$, taking $n=\lfloor N/2\rfloor$ gives at least $\theta n$ mismatches. LP (1.2″) yields $1-D^+\ge\min(1/(2b^2),\theta/2)$. Add's fixed multiplicities do not supply this density.

## 7. Finite certificate and receipt

[Standalone verifier](../../scripts/phase65_w2_ex_wlp_astra.py). The following are finite checks. All limiting arguments above are paper proofs.

* For bases 4, 6, 16 respectively, the periodic sweep uses all $j/(b^k-1)$ with $0\le j<b^k-1$ through $k=4,3,3$. This gives 336, 255, 4365 presentations including repeats, of which 12, 15, 45 are fixed. It compares the two sides of every prefix jump with enumeration of closed arcs through point pairs, and checks signed labels, LP and lag counts. Side probes at every $j/b$ use offsets $\pm b^{-k}$ for $2\le k\le9$. Terminating orbits and the periodic zero/top splits $1:1$ and $7:1$ with top lengths 2, 4, 8, 16, 32 are separate tests.
* At $t=b^{-2},b^{-3}$ W's lower piece of $A$ is zero up to $z_0=r-d$. Hence $A(z)=\min(1-p,(z-z_0)_+)$, $O(z)=\min(1-p,(z-p+d)_+)$ and $E(z)=(bz-A(z)-(m-1)O(z))/m$. W §3's fixed-point recursion evaluates $M$ on exact grids. The script checks cell masses, the stationary marginal and mode masses using the two-digit grid, where all mode endpoints lie. Since $M\le{\rm id}$, $D=\sup_v(v-M(v))$. On each leaf $[l,u]$, $l-M(l)$ is a sample and $u-M(l)$ is an upper bound by monotonicity. Adaptive refinement covers the full interval with total length 1 and upper bound strictly below $d$. The exact piecewise inverse is checked by substitution. The following enclosures concern **actual** $\mu_t$, with $m_\infty=M_b(\mu_t)$.

| Base | $t$ | $p$ | W lower bound | Enclosure of $D$ | $d$ | $m_\infty$ | LP (1.2″) |
|---|---|---|---|---|---|---|---|
| 4 | 1/16 | 3/4 | 41/192 | [239,255]/1024 | 1/4 | 23/32 | 1/32 |
| 4 | 1/64 | 9/16 | 29/192 | [635,639]/4096 | 5/32 | 89/128 | 1/32 |
| 6 | 1/36 | 5/6 | 11/72 | [1883,1937]/11664 | 1/6 | 7/9 | 1/72 |
| 6 | 1/216 | 5/9 | 13/135 | [6794,6803]/69984 | 7/72 | 779/972 | 1/72 |
| 16 | 1/256 | 15/16 | 111/1792 | [261023,262047]/4194304 | 1/16 | 1913/2048 | 1/512 |
| 16 | 1/4096 | 135/256 | 2039/61440 | [2228159,2228223]/67108864 | 17/512 | 29895/32768 | 1/512 |

* Markov elimination checks the polynomial identity for $p=n/999$, $0\le n\le333$, and 24 smaller positive $z$ values per $p$, plus the root bracket. Odd branch tests probe 4,800 branch-probe evaluations (including repeats) in bases 3, 5, 7, 9. These checks sample the algebra, with no enumeration of all transition matrices. (Minor finding `R2-01` and prose Nit `R2-03` from `r2-ex-wlp-review-neon.md` have been incorporated into this note without altering the verified script.)
* Per base, prefix counts through 16,384 are checked against the actual column generator. At every start $4096\le n\le8192$, test distinct floor and ceiling lengths for ratios $1/4,1/2,1$. All 17,411 windows per base contain each basis column at least twice. Test all 48 nonzero coefficient pairs in $[-3,3]^2$ at $64\le n\le256$ (9,264 cases per base). After the retained active offset $g$, clearing four further positions bounds the omitted scaled tail by $3/b^4$ in units of $b^{-g}$. For each coordinate at $N=64,256,1024,4096,16384$, the output `Dtr` is exact for 16-digit truncated phases. The true $D_N$ lies within $2b^{-16}$ by expanding arcs in either comparison. The increment checks bound both ends of each truncation interval within the same rounding cell. The values $a_0$ are exact.
* For the equal-length version of Corollary 7 the same starts and three floor lengths give 12,291 windows per base. Every ordinary basis column has at least a quarter of each tested window. The script checks signed switches through 16,384 positions in each coordinate by bounding the tail after two digits. The unequal-length version is a paper argument only.
* Source guard fixtures include real and imaginary literals, constructors, true division, augmented division, a removable assertion, negative power, disallowed imports, CR and BOM. Further negative controls reject a nonrepresentative endpoint, an unsupported W knot, a deficient window and an incorrect parity identification. Failure paths are explicit under optimization.

From the repository root on Windows, Python 3.13.13,

```powershell
python -I -B scripts/phase65_w2_ex_wlp_astra.py
python -I -B -O scripts/phase65_w2_ex_wlp_astra.py
```

Both processes exited 0 with empty stderr. Raw captured stdout was byte-identical. The independent AST scan counted 5,810 nodes and zero floating or complex literals, such constructor names or attributes, true divisions or assertions.

| Bytes | Length | LF | CR | BOM | SHA-256 |
|---|---:|---:|---:|---|---|
| Script | 17,668 | 461 | 0 | absent | `d27f55681b57d5a0a330d93a247df7da2d98915b78622c41edbe6f4d7fd1417d` |
| stdout, each run | 2,260 | 49 | 0 | absent | `c93001df18e9c11990380294499b108eefd4ba55d239b6dd32b856b4a5576e9d` |

**Evidence ledger.** **Kernel-verified** applies only to existing results at their original scope, such as the [Phase 64 finite parity inequality](../../NormalityChecker/Phase64ParityThreshold.lean). No new result is labelled **Kernel-verified** or **Lean-supported paper proof**. Sections 1–6 are **Paper proof** subject to the stated internal W and LP inputs. This section is a **Finite certificate**. The literal dependency distinctions **Conditional** and **External input** are given in Section 6. **Open** includes both literal $D^-<1$ targets, the exact Markov ceiling, the rest of the odd-base frontier and W's finite-excess optimum formula. No benchmark status changes. No independent human peer review is claimed.
