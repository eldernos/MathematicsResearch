# Phase 41 · Wave I · Campaign V · Tracks I & J (`W1-IJ-Sol`)

## §8 structured header

- **Exact mathematical target.** Reconcile the three scalar dimension pairs in §4.4. Determine the arithmetic-cell law for joint cyclotomic orbits, including the binary pair, mixed orders, several primes and sparse infinite supports. Establish natural packet resets and test the transfer to classical remainders.
- **Established inputs.** CR-01/CR-04 and the fixed-prime-support Fourier estimate, GF-177/GF-190/GF-211 for scalar spectra, GF-232 for positive log partitions, GF-233 for resets, GF-234 for the earlier joint bounds and GF-240 for sparse prime supports and the actual log flow. [Registry](../../docs/registry/GF.toml) · [Phase 40 information and packets](../phase40/w1-packets-information-sonnet.md) · [Phase 40 positive partitions](../phase40/w1-packets-partitions-astra.md) · [Phase 40 log flow](../phase40/w1-cyclotomic-classical-sol.md)
- **Current decisive obstruction.** The ordinary log remainder has linearly growing log odd phase denominator. A positive partition controls chronological closing indices, while every such partition leaves unboundedly many live indices at positional cuts. In growing signed cyclotomic supports, signs at constant-coordinate digit seams can require additional tail information.
- **Proposed method.** Expand each $p$-adic prefix into successive pole orders. Use the saturated common kernel to specify the Haar part and compute the residue in its torus quotient. Integrate the cell laws along the actual log flow. Use the pole criterion for exact packets and bound their entropy on the intervening gaps.
- **Independent alternative.** Derive the binary relation directly from integral packets and the normality of one ray on long subcells. For the classical remainder, a direct bound on the number of occupied length-$L$ phase cylinders could bypass reduced denominator height.
- **Weakest sufficient new theorem.** For J5, a fixed bounded phase alphabet on a fixed positive fraction of aligned starts at every sufficiently large block length would give a strict strong-dimension bound. For arbitrary signed sparse supports, a log-phase law for the packet sign labels in §5 would let one read the word spectra directly on the phase subgroup.
- **Evidence classification.** **Lean-supported paper proof** marks a step carried by a named Lean declaration. Here it applies to the qualitative fixed-support Fourier estimate. **Paper proof** identifies a written deduction, including deductions from registry results. **External input** is a named theorem used in that deduction. **Finite certificate** is a bounded exact replay. **Open** marks the remaining questions. Cross-model review is not independent human peer review.

## 1. Complete cellwise joint distribution (I1 and I4)

Use the canonical radix-$b$ orbit $x_n=\{b^n F\}$ in $\mathbb T^r$, with $n\ge0$. Write $F=R+\sum_{p,m,s} A_{p,m,s}T_{p,m,s}$, with $R,A_{p,m,s}\in\mathbb Q^r$, distinct primes $p\nmid b$, finitely many nonzero terms, and

```math
T_{p,m,s}=\sum_{j\ge0}(mp^j)^{-s} b^{-mp^j},\qquad s\in\mathbb Z_{\ge1}.
```

For each prime use an integer $S_p$ at least the largest seed $m$, and write $n\in[u_p p^{k_p},(u_p+1)p^{k_p})$, $S_p\le u_p<pS_p$. Set $j_m(u_p)=\max\{j:mp^j\le u_p\}$ and $c_m=mp^{j_m(u_p)}$. The last included index in this ray is $c_m p^{k_p}$. A joint cell is an intersection of these half-open intervals. Write $Z_n$ for the unshifted rational prefix, including $R$.

**Paper proof (local poles).** For odd $p$ let $\zeta$ be the Teichmüller root lifting $b\bmod p$, $d_p=\operatorname{ord}_p(b)$, and $\ell=\log_p(b/\zeta)$. For $p=2$ take $d_p=1,\ \zeta=1$, take the sign $\varepsilon\in\{1,-1\}$ such that $\varepsilon b\in1+4\mathbb Z_2$, and use $\ell=\log_2(\varepsilon b)$ in the $2$-adic sense. Begin the expansion at $j_0=1$ for $p=2$ and at $j_0=0$ otherwise. For $j\ge j_0$, $b^{-mp^j}=\zeta^{-m}\exp_p(-mp^j\ell)$.

For $1\le a\le s$ define the rational-cyclotomic vector $M_{p;s,a}(u_p)=\sum_m A_{p,m,s}\zeta^{-m}c_m^{-a}$. The $p$-ray contribution to $Z_n$ is

```math
Z_{p,n}=\sum_{a\ge1}p^{-ak_p} B_{p,a}(u_p)+O_p(1),\qquad
B_{p,a}(u_p)=\frac{1}{1-p^a}\sum_{s\ge a}\frac{(-\ell)^{s-a}}{(s-a)!} M_{p;s,a}(u_p).
```

Here $O_p(1)$ means bounded $p$-adic norm, uniformly in late cells and scales. Expand each exponential through degree $s-1$ and divide by $(mp^j)^s$. The omitted term after division is $(-\ell)^s/s!$ plus a term of valuation tending to infinity with $j$. Indeed $v_p(\ell)\ge1$ for odd $p$ and $\ge2$ for $p=2$, so all exponential coefficients are $p$-integral and degrees $s+1$ and higher have residual valuation at least $v_p(mp^j)$ after division. The polar terms are finite geometric sums in $p^{-a}$, with last factor $(c_m p^{k_p})^{-a}$. The initial $j_0$ corrections and the lower ends of the geometric sums are bounded. Moreover the bounded remainder modulo any fixed $p$-adic precision is eventually affine in $k_p$, since the regular summand is a constant at that precision for all sufficiently large $j$.

**External input.** Mahler's $p$-adic Hermite–Lindemann theorem says the convergent $p$-adic exponential of a nonzero algebraic input in its open convergence disk is transcendental. Here $\ell\ne0$, since its exponential is $b/\zeta$ or $\varepsilon b$, algebraic and different from 1. Thus $\ell$ is transcendental, and powers of it are linearly independent over $\mathbb Q(\zeta)$. [Mahler, *Ein Beweis der Transzendenz der P-adischen Exponentialfunktion*, J. Reine Angew. Math. 169 (1933), 61–66](https://doi.org/10.1515/crll.1933.169.61)

**Paper proof (lattice and maximal rank).** For a joint cell $u=(u_p)_p$, define

```math
L_u=\bigcap_p L_{p,u_p},\quad
L_{p,u_p}=\{h\in\mathbb Z^r:h\cdot M_{p;s,a}(u_p)=0\text{ for all }1\le a\le s\}.
```

Equivalently, all $h\cdot B_{p,a}$ vanish. If $a_*$ is the largest index with $h\cdot B_{p,a_*}\ne0$, then $v_p(h\cdot Z_n)=-a_*k_p+v_p(h\cdot B_{p,a_*})$ for sufficiently large $k_p$. Other primes' rays and $R$ have bounded $p$-denominators and cannot cancel this term. Consequently $L_u$ is exactly the lattice annihilating the growing poles. It is saturated because it is the integer kernel of a rational matrix after using a power basis in each cyclotomic field. Its annihilator $H_u\subseteq\mathbb T^r$ is a **connected** subtorus of dimension $\rho(u)=r-\operatorname{rk}_{\mathbb Z}L_u$. For a coordinate set $I$, use $\rho_I(u)=|I|-\operatorname{rk}(L_u\cap\mathbb Z^I)$.

For allowed order sets $J_p$, the maximal jointly normal tuple size is exactly

```math
\sum_p \varphi(d_p)\sum_{s\in J_p} s.
```

The upper bound is the number of rational moment rows. For equality take one coordinate per ray, using for each $(p,s)$ exactly $s$ distinct $p$-free seeds in each residue $0,\ldots,\varphi(d_p)-1$ modulo $d_p$. Such seeds exist because $p\nmid d_p$. Within each residue the $c_m$ are distinct in every cell, by their distinct $p$-free parts. The matrix with rows $c_m^{-a}$, $1\le a\le s$, is Vandermonde after factoring $c_m^{-1}$ from each column. The cyclotomic powers in those residues are a basis. The primes give separate row blocks. For order one this recovers GF-234. The lower pole matters even in a single order-two block, where the maximum is $2\varphi(d_p)$. For a specified tuple the joint-normality criterion is full rank on every cell of positive asymptotic mass, as made precise in §3.

**Paper proof (law on a joint cell).** Fix a basis $h_1,\ldots,h_\lambda$ of $L_u$ and use it to identify $\mathbb T^r/H_u$ with $\mathbb T^\lambda$. Let $v(u,k)$ be the off-radix part of $(h_i\cdot Z_n)_i\bmod1$, where $Z_n$ is constant on the cell. The quotient of the shifted prefix is exactly $b^n v(u,k)$ once the radix-primary transient has passed. There is a common denominator $Q$ coprime to $b$ for these representatives, uniformly over late cells and scales. At an off-radix pole prime the expansion bounds the denominator of a lattice projection. At every other off-radix prime use the individual denominators of $A_{p,m,s}/m^s$ and $R$. At a radix prime the transient has uniformly bounded length after the latest event since every coefficient has fixed denominator valuation there.

The value $v(u,k)$ is eventually periodic in each $k_p$, with periods that can be taken common over the finitely many cells. Here is an exact residue procedure. At $q^e\parallel Q$ compute $q^e h_i\cdot Z_n\bmod q^e$ locally and divide by $q^e$ to obtain the primary component. For a $q$-ray use the eventually affine bounded remainder above, reducing at sufficient precision to allow for coefficient denominators. For any other $p$-ray clear its fixed $q$-denominator and compute the prefix using $p^j$ modulo a fixed power of $q$ and modulo the order of $b$ at that power. These residues are eventually periodic under multiplication by $p$. The partial sums are periodic after multiplying the summand period by the modulus. Include $R$ in the local residues. Equivalently, compute a rational prefix using any sufficiently late depth vector with the specified period classes and take its off-radix primary components. This procedure allows denominators of rational weights divisible by a pole prime.

On $n\equiv j\bmod B$, where $B=\operatorname{ord}_Q(b)$ (use $B=1$ for $Q=1$), the cell law is Haar on the coset with quotient phase $b^jv(u,k)$. A mode $h\in L_u$ has this exact prefix phase. For $h\notin L_u$, its rational prefix orbit restricted to the progression has denominator tending to infinity and bounded by a fixed power of the cutoff. Its support is fixed and coprime to $b$ after the transient.

**Lean-supported paper proof (fixed-support Fourier step).** Apply the qualitative estimate with base $b^B$. On $[N^\delta,N]$ this gives cancellation uniformly on cell subintervals of length at least $N^\eta$ for any fixed positive $\delta,\eta$. [Lean declaration: fixed_support_orbit_estimate](../../NormalityChecker/SmoothOrbit.lean#L207)

**Paper proof (passage to the real orbit).** The shifted tails are $O(1/n)$, since the combined coefficients at each index are $O(1/n)$ and the radix factors decay geometrically. They change each fixed Fourier mode by $o(1)$. The limiting Fourier transform is that of the stated coset Haar measure.

Without a stride restriction, average equally over $j\bmod B$. The quotient points form one finite multiplication-by-$b$ orbit, uniform on its distinct points. This finite set need not be a translate of a subgroup. For example the quotient orbit of $1/7$ under $b=2$ is $\{1,2,4\}/7$. The quotient can thus have finite torsion phases even though $H_u$ itself is connected. Using unsaturated generators as defining relations could introduce spurious components. On any fixed stride use the subcycle it visits.

## 2. Rectangles, words, information and discrepancy (I2)

**Paper proof.** For a coset of $H_u$ of dimension $q$, take an integer parametrization $x=\xi+Cz\bmod1$, $z\in[0,1)^q$, from a basis of its integral tangent lattice. For a rectangle $E=\prod_i I_i$ of circular arcs, use the volume of

```math
\{z\in[0,1)^q:\{\xi_i+(Cz)_i\}\in I_i\text{ for every }i\}.
```

A nonconstant coordinate has a uniform marginal on the coset, so its boundaries have mass zero. A constant coordinate approaching an endpoint is tested from the side of its real shifted tail. If the tail is zero, use the original half-open convention. The sign is fixed on each event-free interval because $F-Z_n$ is fixed. For length-$L$ words use intervals $[a/b^L,(a+1)/b^L)$. The same prescription gives conditional probabilities by division at positive-mass conditioning bins. For finite tuples the signs can eventually be determined by the first nonzero future coefficient, as detailed in §3. Subdivide the cube at the finitely many integer lifts of the arc endpoints to evaluate the volume. Rational endpoints and offsets give rational polytopes. Aligned starts use the stride law, so their finite word probabilities can differ from the overlapping ones.

**External input.** Aligned block entropy gives finite-state dimension and strong dimension (Bourke–Hitchcock–Vinodchandran, Theorems 5.4 and 5.10). We normalize by $L\log b$, even for $r$ coordinates, so joint dimension is on $[0,r]$. This is $r$ times the normalization of vector digits as symbols of an alphabet of size $b^r$. [Entropy Rates and Finite-State Dimension](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf)

**Paper proof.** A coset of projected dimension $\rho_I$ has normalized $I$-block entropy $\rho_I+O(1/L)$. Choose $\rho_I$ independent coordinate projections, whose image is the full $\rho_I$-torus with uniform cylinder law. For the upper bound subdivide a Lipschitz fundamental parametrization into $O(b^{L\rho_I})$ cubes of side $b^{-L}$, each meeting $O(1)$ output grid cells. Assigning constant coordinates to one-sided endpoint bins preserves these bounds. A finite mixture of such laws differs from the weighted entropies by at most the entropy of its label, bounded independently of $L$.

Thus the rates are prefix averages of $\rho_I$, of $\rho_{I\cup J}-\rho_I$ for conditional information of $J$ given $I$, and of $\rho_I+\rho_J-\rho_{I\cup J}$ for mutual information. Here $N$ tends to infinity at fixed $L$ before $L$ tends to infinity. These rates agree for overlapping and aligned blocks because the ranks are independent of the residue phase and the macroscopic cell lengths give the same weights. The lower and strong dimensions are the minimum and maximum of the prefix average rank over the cutoff phase space in §3. In particular the length-weighted rank determines joint dimension.

Use circular box discrepancy $D(\mu)=\sup_E|\mu(E)-|E||$, over half-open circular arcs including full arcs. The discrepancy spectrum is obtained by applying $D$ to the weak prefix law. To see continuity for weak convergence, pass to a subsequence of convergent endpoints and lengths for near-extremizing boxes. Bound their mass between open interior and closed exterior limiting boxes. For lengths tending to zero use the empty interior and the limiting point as exterior. For lengths tending to one use the circle with the seam removed as a valid interior and the full circle as exterior. Approximating inner and outer arcs have the same limiting volume, and their discrepancies are bounded by $D$ of the limit. Conversely approximate any box from the interior and exterior by continuity endpoints for every marginal. This proves continuity. In particular an empirical measure and a moving Haar-coset approximation that are $o(1)$ apart weakly have discrepancy difference $o(1)$, by compactness. The volume rule gives an exact optimization in the box endpoints. For rational subtori and rational cosets it is finite semialgebraic optimization: solve for vertices from the fixed face normals and triangulate on the finitely many chambers of constant incidence. Each volume is piecewise polynomial and limiting boxes use the one-sided hulls.


## 3. Several primes and the actual prefix spectrum (I5)

**Paper proof.** Extend the GF-240 log-phase flow using the common depth periods $M_p$ for the residuals in §1. Put

```math
\omega_p=(\log p)^{-1},\qquad v_p(x)=\log_p(x/S_p)\pmod{M_p},\qquad
X=v(1)+\overline{\mathbb R\omega}\ \subseteq\prod_p\mathbb R/M_p\mathbb Z.
```

Use the integer part of $v_p$ for $k_p\bmod M_p$ and $u_p=\lfloor S_p p^{\{v_p\}}\rfloor$ for the cell. Write $\mu(v)$ for its Haar-coset average and $\rho_I(v)$ for its projected rank. The weak prefix limit laws and projected entropy rates are the ranges on $X$ of

```math
\mathcal M(v)=\int_0^\infty e^{-t}\mu(v-t\omega)\,dt,\qquad
\mathcal R_I(v)=\int_0^\infty e^{-t}\rho_I(v-t\omega)\,dt.
```

The conditional and mutual-information rate curves use the same linear combinations of $\mathcal R_I$ as in §2. The discrepancy range is the image of $\mathcal M(X)$ under $D$. Each real-valued continuous range is a closed interval. The flow closure is connected and its character annihilator consists of integer vectors $a$ with $\sum_p a_p/(M_p\log p)=0$. No reciprocal logarithm independence is needed.

For the prefix approximation, discard $n<\sqrt N$, bounded radix-primary seams, and joint cells of length $<N^{1/3}$. There are $O(\log N)$ cells. Apply §1 on each remaining block with its length as weight. Replacing discrete lengths by real lengths changes the proportions by $o(1)$. Substitute $x=Ne^{-t}$ to get the displayed integrals. This also gives the formula on any fixed stride with its own coset subcycle. The functions are continuous on $X$: for each coordinate step test, exponential integration over its successive periods bounds a translate difference by a constant times its circle $L^1$ difference. A joint step test differs only where some coordinate test differs. The real orbit has every tail dense in $X$, and integer cutoff log spacing tends to zero. Joint normality holds exactly when the rank is full in every relatively open joint cell meeting $X$, equivalently when the deficit vanishes almost everywhere on $X$. A relatively open deficiency is visited over a time interval and gives a deficient prefix limit.

**External input.** For finitely many seeds, distinct-prime events $mp^j,m'q^{j'}$ near scale $V$ are eventually separated by at least a constant times $V/(\log V)^C$. Equality at large $V$ is impossible by unique factorization. Apply Matveev's bound to the nonzero difference of their logarithms. Expand the fixed factors $m/m',p,q$ in a fixed list of primes so that the logarithms used are rationally independent and the integer coefficients have size $O(\log V)$. [Matveev, homogeneous logarithmic forms](https://doi.org/10.1070/IM2000v064n06ABEH000314)

**Paper proof (signed fixed rectangles and words).** Combine seeds in each common prime chain by a finite change of the rational part. Among the remaining rays for a coordinate, the first nonzero future coefficient at a large site takes the sign of its lowest nonzero inverse-power order. Same-prime distinct sites near $V$ are separated by a constant times $V$, and Matveev separates different-prime sites. Hence the real shifted tail has the earliest sign throughout the cell: later terms are exponentially smaller than the first nonzero coefficient, whose absolute value is at least a fixed inverse power of $V$. A coordinate with no future terms has zero tail. The comparisons of normalized next sites across primes are finite affine comparisons in the fractional log coordinates after taking logarithms. Use these signs in §2 to obtain a step function $g_E(v)$ for each rectangle or word. The frequency is

```math
\int_0^\infty e^{-t}g_E(v(N)-t\omega)\,dt+o(1).
```

The accumulation values are the closed essential range on $X$ of this averaged function with Haar measure on $X$. This also applies to a finite list of word or rectangle frequencies. Truncate the past at $T$ with error at most $e^{-T}$ per probability. Coordinate walls have Haar measure zero. A different-prime comparison wall cannot contain a relatively open subset of $X$ within a log cell, since arbitrarily late visits would give equal events. It too has Haar measure zero as a proper affine section. The truncated integral is continuous at almost every phase by Fubini and dominated convergence. It is also continuous at each actual sufficiently late cutoff phase, since the last $T$ units of log time contain no event ties, and ordinary coordinate walls are crossed at finitely many times. The neighborhood of a continuity point has positive Haar measure and is visited arbitrarily late. Thus the truncated spectrum is its closed essential range. Pass to the full integral by the uniform tail bound. This gives the spectrum including one-sided limits from accessible comparison chambers.

## 4. Scalar reconciliation and the binary pair (I3)

### 4.4. The three scalar dimension pairs

**Paper proof.** Use $T_m=T_{3,m,1}$ in base 2. For $F=\sum_m a_m T_m$ choose $C$ clearing the reduced denominators of $a_m/m$. The integer normalization of GF-177/GF-190 is

```math
2CF=(3-1)\sum_m (Ca_m/m)\sum_{j\ge0}3^{-j}2^{-m3^j}.
```

With $C=1,1,140$ the coefficient vectors are respectively $(1,1),(3,1),(7,5,4)$. Each family has distinct 3-free seeds. These are finite integer-weight families of the precise kind in GF-177. The field is $\mathbb Q$ with evaluation at $-1$, and scaling leaves the zero cells unchanged. The rational-affine transfer preserves the dimensions. For the triple the scaling back has denominator $280$, coprime to $3$. In GF-177's example $U=2(3A_1+A_2)$, $A_1=T_1$ and $A_2=2T_2$, so its dimension claim for $U/13$ already gives the second pair by rational scaling. GF-190 supplies compatible rational-affine laws even if $p$ divides the affine denominator, and GF-211 extends the sparse scalar laws. The finite fixed-cell formula from GF-177 suffices for all three values here.

With $S=\max m$, let $R_0$ consist of cells where $\sum_m a_m(-1)^m/c_m(u)=0$. For $S\le t\le3S$, the resonant prefix mass at $N=\lfloor t3^k\rfloor$ is asymptotic to

```math
z(t)=\frac{|R_0|/2+|[S,t)\cap\bigcup_{u\in R_0}[u,u+1)|}{t}.
```

The first term sums the completed geometric shells. Inside a resonant run $z$ increases and on its complement $z$ decreases. The pair is $(1-\max z,1-\min z)$, the formula in the proof of GF-177, also following from §§1–3.

- For $T_1+2T_2$, $S=2$ and the resonant interval is $[2,3)$. The pole test is $-1+2/2=0$ there and $-1/3+2/2\ne0$ on $[3,6)$. The extrema of $z$ are $1/4$ at $2$ and $1/2$ at $3$. The pair is **$(1/2,3/4)$**.
- For $3T_1+2T_2$, $S=2$ and the resonant interval is $[3,6)$, since $-3/3+2/2=0$. The extrema of $z$ are $1/2$ at $3$ and $3/4$ at $2$ or $6$. The pair is **$(1/4,1/2)$**. The same pair holds for $T_1+(2/3)T_2$ by scaling.
- For $T_{20}+T_{28}+T_{35}$, $S=35$. The pole values on $[35,60),[60,84),[84,105)$ are $2/35,1/42,0$, by evaluating $1/c_{20}+1/c_{28}-1/35$. The run has length 21, and the minimum and maximum past masses are $21/(2\cdot84)=1/8$ at 84 and $21/(2\cdot35)=3/10$ at the shell seam. The pair is **$(7/10,7/8)$**.

All three scalar pairs attain their respective GF-233 upper bounds for both dimension and strong dimension. The first calculation supersedes GF-234's open remark on the scalar dimensions of $T_1+2T_2$. Registry and ledger updates for these results are pending. Any GF or benchmark status updates follow registration.

The general admissible region alone does not identify a particular example. For these positive scalar sums the resonant atoms approach from the positive side, including any at 0. [GF-177 fixed-cell formula](../phase36/w1-spectra-transfer-sonnet.md#h2-spectrum-rigidity-and-the-sharp-inequality)

### 4.5. The exact binary joint law

**Paper proof.** The GF-233 packet resets give the relations for the pair studied in GF-234. On $[2\cdot3^k,3\cdot3^k)$ the primitive relation is $(1,2)$, and on $[3\cdot3^k,6\cdot3^k)$ it is $(3,2)$. Their completed scalar prefixes are integers after the radix shift. At the first endpoint the initial unshifted prefix is $3/4$, at the second it is $15/8$, and subsequent packets in both cases have scaled value $(2^{3^k}+1)/3^k$, $k\ge1$. This is integral by $v_3(2^{3^k}+1)=k+1$. No new terms enter on either cell. The two local measures are

```math
\mu_a=\operatorname{Law}((-2Z,aZ)\bmod1),\quad Z\sim{\rm Haar}(\mathbb T),\qquad a=1,3.
```

The vector $(-2,a)$ is primitive and each marginal is uniform on both cells. The whole family of weak prefix limit laws, also on any fixed stride, is

```math
w\mu_1+(1-w)\mu_3,\qquad \tfrac14\le w\le\tfrac12 .
```

Here $w=z(t)$ for the first resonant interval. In particular **$(\dim_J,\operatorname{Dim}_J)=(1,1)$**, sharpening GF-234's bound $\dim_J\in[1,5/4]$. With alphabet-of-four normalization the pair is $(1/2,1/2)$. The mutual-information rate spectrum is the singleton **$\{1\}$** bit per binary position, and the two conditional rate spectra are **$\{0\}$**.

Given the real orbit coordinate of $T_1$ on one cell, $T_2$ has two equally likely branches from the two preimages of $X=-2Z\bmod1$. In the prefix mixture it has four branches of masses $w/2,w/2,(1-w)/2,(1-w)/2$ for almost every $X$. Branch collisions between different slopes occur only at the four intersections of their lines. The discrete branch entropy is $1+H_2(w)$ bits. Conditioning on length-$L$ words for $T_1$ instead gives an unnormalized conditional entropy tending to $1+H_2(w)+(1-w)H_2(1/3)$. Indeed each $X$ bin maps in each branch to one interval of length $a/(2\cdot 2^L)$ with dyadic half-bin endpoints. For $a=1$ it lies in one output bin. For $a=3$ it splits $1:2$ across two output bins. Within each line the two branches' output bins are disjoint for large $L$. Across the two lines shared grid cells lie within $O(2^{-L})$ of their intersections, so their total mass is $O(2^{-L})$.

For exact length-$L$ dependence set $M=2^L$ and, for each of the $6M$ points $z=(2j+1)/(12M)$, $0\le j<6M$, put equal mass on

```math
\big(\lfloor M\{-2z\}\rfloor,\ \lfloor M\{az\}\rfloor\big).
```

These are the exact probability tables $P_a$, since all breakpoints are on the mesh of denominator $6M$. Put $P=wP_1+(1-w)P_3$. The exact joint, conditional and mutual-information entropies are $H_2(P)$, $H_2(P)-L$ and $2L-H_2(P)$, with the entropy of a table defined by $-\sum P(i,j)\log_2 P(i,j)$. One-bit digits are independent on both cells. The pair $(00,00)$ has probability zero on the $a=1$ cell and $1/24$ on the $a=3$ cell, giving the interval $[1/48,1/32]$ of cutoff limits versus $1/16$ for independent two-bit words.

For fixed rectangles use the exact intersection length in $Z$ of $\{-2Z\}\in I$ and $\{aZ\}\in J$. For circular box discrepancy there is a closed form:

```math
D(w\mu_1+(1-w)\mu_3)=\frac{1+2w}{24},\qquad
[D^-,D^+]=[1/16,1/12].
```

To prove the formula, complement either coordinate arc if necessary, using the uniform marginals to reverse the sign without changing the absolute discrepancy. Take $I=A$ of length $x\le1/2$ and $|J|\le1/2$. The image $B=-2J\bmod1$ is an arc of length $l=2|J|$. The masses on the two lines are $|A\cap B|/2$ and $|A\cap 3^{-1}B|/2$. Under tripling the unnormalized uniform measure on $A$ has density $(\lfloor 3x\rfloor+\mathbf1_C)/3$, where $C$ is an arc of length $r=\{3x\}$ starting at three times the start of $A$. Twice the signed discrepancy is therefore

```math
w(|A\cap B|-xl)+\frac{1-w}{3}(|C\cap B|-rl).
```

Complementing $B$ reverses this sign, and the complement is also attainable as $-2J'$ with $|J'|\le1/2$. To maximize the positive sign for fixed $x,l$, both overlaps attain their upper bounds $\min(x,l),\min(r,l)$ at $A=[0,x)$ and $B=[0,l)$. The resulting expression is piecewise linear in $l$, so consider $l=x,r$ or the trivial endpoints. For $x<1/3$ the two nontrivial values are $x((1+2w)/3-x)$ and $x(1-3x)$. Their maxima are at most $(1+2w)^2/36$ and $1/12$, both at most $(1+2w)/12$. For $1/3\le x\le1/2$ the values are $(1-x)(x-(1-w)/3)$ and $(3x-1)((2+w)/3-x)$. Both increase up to $x=1/2$, where they agree at $(1+2w)/12$. This proves the formula with its attaining rectangle of side lengths $1/2,1/4$.


## 5. Slowly growing ray families (I6)

**Paper proof.** Extend the finite-support pole law of §1 and the GF-240 log flow of §3 to bounded integer vector weights on a fixed finite set of orders and primes, with $N^{o(1)}$ active $p$-free seeds through $N$ per prime.

```math
F=R+\sum_{p,m,s} A_{p,m,s}\sum_{j\ge0}p^{-sj}b^{-mp^j},
\qquad R\in\mathbb Q^r,\quad A_{p,m,s}\in\mathbb Z^r .
```

The factor $m^s$ has been absorbed into the coefficient of the $T_{p,m,s}$ convention. This prevents new denominator primes from appearing as the support grows. The weak orbit laws, discrepancy, weighted projected-rank formulas and joint-normality test extend to these infinite families. The same log-phase space gives the fixed-word spectra if each coordinate of $R$ is off the radix-adic grid $\mathbb Z[1/b]$, or if the relevant tails have prescribed constant signs. For arbitrary signs there is an exact fixed-word law with additional arithmetic labels.

Here are the pole and approximation details. Use $k=\lfloor\log_p n\rfloor$, $t=n/p^k$, $s_m=\lfloor\log_p m\rfloor$, $t_m=m/p^{s_m}$, and $e_m=\mathbf1_{t<t_m}$. The last depth is $k-s_m-e_m$ if it is nonnegative. In the expansion from §1 the new moments are

```math
M_{p;s,a}(t)=
\sum_m A_{p,m,s}\,\zeta^{-m}m^{s-a}\,p^{a(s_m+e_m)}.
```

The sums converge uniformly in $\mathbb Q_p$. Define $B_{p,a}(t)$ from them by the same linear expression as in §1. The rational cyclotomic moment test in §1 is for finite ray supports. Here use the $B$'s themselves to define $L_{p,t}$. The kernel is still saturated. Modulo $\mathbb Z_p$, the exact polar sum is $\sum_a p^{-ak}B_{p,a}(t)$. Indeed the regular Taylor terms and lower ends of the geometric sums are integral in this normalization, and any rays with no term yet contribute integrally to the formal pole sum. The $j=0$ exception at $p=2$ and any formal last depth zero are integral as well. The other primes' ray contributions are $p$-integral. Thus on the intersection lattice the only quotient offset is the projection of $b^nR$ after its radix transient.

For a fixed character $h$ and local order $a$, let $B=h\cdot B_{p,a}$. For fixed $K$ ignore the cuts whose $p$-mantissa satisfies $K\le v_p(B)<ak$. The fraction ignored is bounded by a per-prime constant times the circle measure of $\{K\le v_p(B)<\infty\}$, plus $o(1)$. To see this, the finite reduction defining the ignored sets uses only the seeds with $s_m<k$, since every other summand in the moment is divisible by $p^{ak}$. Through $N$ this costs $N^{o(1)}$ rounded endpoints over the shells. Real lengths are bounded by the stated circle measure times the sum of the shell lengths. On the remaining cuts each pole term is either integral or has valuation $-ak+O_h(K)$. The largest nonintegral order dominates all lower orders once $k$ is large. If all are integral, the Fourier phase is exactly that of $b^n h\cdot R$. The difference between this finite classification and the actual zero tests in the integrated law is contained, in measure, in the same sets $\{K\le v_p(B)<\infty\}$.

Discard $n<\sqrt N$, split at ray events and all the valuation-test endpoints just used, and discard subintervals of length $<N^{1/3}$, still $o(N)$. In an event-free interval the completed rational orbit runs by multiplication by $b$, its off-radix denominator is at most a fixed power of $N$, and a nonintegral dominant pole on a retained subinterval grows uniformly. Apply the fixed-support estimate there. The real tails tend uniformly to zero after ignoring $O(\log N)$ predecessors of each event through $2N$. In fact for these bounded weights and distinct $p$-free seeds there are at most a fixed number of terms at each site and the tails are bounded by a constant times $b^{-\text{distance to next event}}$. Let $N\to\infty$ and then $K\to\infty$, since the exceptional circle measures tend to zero. This proves the prefix Haar-coset law character by character with the actual lattice $L=\bigcap_p L_{p,t}$, on the log flow of §3 with $S_p=M_p=1$. It holds on fixed strides by splitting into the appropriate fixed residue classes of the rational offset.

For clarity about averaging infinitely many subtorus types, for each $p$ the saturated integer lattices are countable and measurable, their membership being tested by countably many continuous $p$-adic equalities on the step limits. Retain finitely many types per prime covering circle measure $1-\epsilon$. The weighted time spent outside them is $O(\epsilon)$, uniformly in initial phase, by integration over successive coordinate periods. For the finitely many retained types, approximate their one-coordinate indicator functions in circle $L^1$ by finite step tests. This proves continuity of the exponentially averaged weak laws and rank functions just as in §3, as well as the approximation by finite mixtures with uniform error in total variation at the model-law level. The entropy of such a mixture is between the weighted entropies and that sum plus a bounded label cost. The excluded components have conditional entropy at most $rL\log b$, which costs $O(\epsilon)$ in normalized rates. Hence the joint dimensions and information rates are again the extrema and ranges of the weighted ranks. One can use a translated length-$L$ grid in this argument to avoid every atom in every coordinate: the only constant-coordinate atom values belong to the finite orbit of $R_i$. Canonical and translated equal-width grids determine each other up to at most two bins per coordinate, so their entropies differ by at most $r\log2$. This proves the dimension and information assertions even when the signs at digit seams are unknown. For fixed rectangles the side rule is valid wherever the endpoint signs are prescribed; for fixed words a non-$b$-adic $R_i$ avoids every constant-coordinate seam. Weak convergence gives the discrepancy statement by §2.

**Paper proof (arithmetic side labels for arbitrary signs).** At an integer cut, group the future event sites until the first gap longer than $C\lceil\log_b(2E)\rceil+C_0$ after a site $E$, with fixed constants chosen below. Repeat at the following sites. Each cluster is finite: a string of gaps this short covering a fixed fraction of $[V,2V]$ would require $\gg V/\log V$ events there, contradicting sparsity. Multiply the first cluster's signed sum by $b^E$. Its denominator is at most $E^{\sum_p s_{\max,p}}$, since every denominator is a power of an allowed prime with depth bounded by the site's logarithm. A nonzero scaled sum thus has absolute value at least the inverse of this bound. The scaled tail beyond the gap is at most a constant times $b^{-\mathrm{gap}}$, by the bounded weights and the uniform bound on terms per site. Choose $C>\sum_p s_{\max,p}$ and then $C_0$ large enough so the first nonzero cluster sum gives the sign. If every cluster is zero, the tail is zero by absolute convergence.

In an active coordinate the search for a nonzero cluster terminates. At any prime with nonzero weights, look at the highest active order $s$. The depth-$s$ coefficient $B_{p,s}$ has a nonzero jump in a suitable finite reduction at the mantissa of any active seed $m>1$. Distinct $p$-free seeds have distinct mantissae, and only finitely many affect that reduction. If only $m=1$ occurs in that order the coefficient is constant and nonzero. Consequently a pole persists on an open interval and the scalar weak prefix law has positive Haar mass along a subsequence. A rational coordinate has a finite orbit after its radix transient, so it cannot have such a law. An inactive coordinate has tail zero. Thus computing the label uses finite rational sums for every active coordinate, provided the coefficients can be enumerated through any given index.

Let $\sigma(x)$ be these side labels at cut $\lfloor x\rfloor$ and use the law in §2 with those labels, writing its mass on a fixed rectangle $E$ as $g_E(v,\sigma)$. Then its empirical frequency through $N$ is

```math
\frac{1}{N}\int_1^N g_E(v(x),\sigma(x))\,dx+o(1).
```

The labels are constant between events. In the Fourier proof above split into those finitely many sign classes and also by whether all the formal terms $p^{-ak}B_{p,a}$ are integral in each coordinate. The latter are finite reduction tests for the coordinate characters. Apart from the same vanishing-measure valuation exceptions, integrality in a coordinate agrees with the zero-pole condition in the model. On integral cuts its rational prefix coordinate equals its offset exactly, so its sign decides any boundary bin. In nonintegral coordinates the coset law has a uniform marginal and the boundary strips have vanishing mass. All cuts used in either split still number $N^{o(1)}$. Apply the Fourier argument to each class and let the width of the boundary strips tend to zero. This proves the rectangle formula, also with a fixed stride using its own residue subcycle. It yields the word probabilities by taking radix cylinders.

**Open.** A description of the additional signed label spectrum purely in terms of the log-phase subgroup is open for arbitrary infinite weights in this class. Growing prime support, growing order and unbounded denominator support are outside the theorem.

## 6. Natural resets, sparse Lambert series and partition fusion (J1–J6)

**Paper proof (J1–J3, mixed-order packets).** For one prime take packets $(u p^{k-1},u p^k]$ in the finite family of §1, with scaled mass
$\Pi_k=\sum_{m,s} A_{p,m,s}(c_mp^k)^{-s}b^{(u-c_m)p^k}$ in a scalar coordinate. These are precisely the original terms in the indicated chronological interval. The denominators of $\Pi_k$ are uniformly bounded if and only if every $M_{p;s,a}(u)$ vanishes after summing its specified coefficients. In fact $b^{-up^k}\Pi_k$ has the same expansion as in §1 except without the geometric factors $1/(1-p^a)$, since each ray contributes exactly one term. This proves necessity as well as sufficiency by the largest surviving pole. Multiplying back is a unit at $p$, and off-$p$ denominator valuations in the scaled packets are bounded by the lcm of the individual denominators of $A_{p,m,s}/m^s$ with $p$-parts removed. The argument permits either sign.

For several primes the projected completed prefixes at cuts $E$ with $h\in L_{u(E)}$ have uniformly bounded denominators after scaling by $b^E$, by §1. Thus, for any two such cuts $E<E'$, the original packet between them has bounded denominator after scaling by $b^{E'}$: it is the difference of the two scaled prefixes, the first multiplied by $b^{E'-E}$. This statement includes mixed orders at each prime. For an explicit signed two-prime example in base 2 take $p=3,5$ and order-one normalized weights $(p-1)(1,-1)$ on the seed pairs $(10,14),(28,32)$, respectively. Each prime is off-resonance only between $m_1/p^2$ and $m_2/p^2$ in its normalized mantissa. The joint resonant set contains a neighborhood of the log identity when mantissae are taken modulo their shells, and the actual flow visits it at arbitrarily late times. On resets the full scaled prefix is integral in this normalization. The maximum past off-resonance proportion per prime is $3/7$ and $5/32$ respectively, by the single-run formula. Hence the full scalar sum has strong dimension at most $3/7+5/32=131/224$. This bound uses the union bound for the off-resonant cells and requires no phase independence. [The two seed pairs and their holes](../phase40/w1-cyclotomic-classical-sol.md#spectrum-on-the-actual-log-phase-subgroup)

For a genuinely mixed signed reset in base 2 use $p=3,u=8$, seeds $2,4,8$ with $c_m=6,4,8$ and coefficients $(3,-2,0)$ at order one and $(72,-16,-64)$ at order two in the $T_{p,m,s}$ notation. All three seeds are even. The order-one moment is $3/6-2/4=0$. The order-two moments vanish because $(72,-16,-64)=(2\cdot6^2,-4^2,-8^2)$ and $2-1-1=2\cdot6-4-8=0$.

A bounded-denominator packet reset controls the entropy on the gaps preceding its first active term. If the scaled prefixes at $E_k$ have a fixed denominator $Q$, all starts before the next active index give rational approximants of denominator dividing $Q$ and tails tending uniformly to zero for the finite ray family. Each such start contributes to at most $2Q$ length-$L$ bins for all sufficiently late positions at fixed $L$. The $Q$ rational phases each admit at most two neighboring bins, allowing either tail sign. On the remaining positions use the full word alphabet. Entropy of the two-label mixture is at most the weighted entropies plus $\log2$. For geometric packets with contiguous active windows $[c_{\min}p^k,up^k]$, the lower and upper mask densities are $(u-c_{\min})/((p-1)c_{\min})$ and $p(u-c_{\min})/((p-1)u)$ by summing a geometric series at the window starts and ends. Counting on a fixed stride has the same proportions up to $o(1)$. This proves the signed extension of the GF-233 upper bounds and gives $\dim_{\rm FS}\le1/2,\ \operatorname{Dim}_{\rm FS}\le3/4$ for the signed mixed example. The multiple-prime prefix result above also applies when different geometric packet schedules have no common exact endpoint but intersect in open reset intervals.

**Paper proof (J4, sparse Lambert rows).** Let $D\subseteq\mathbb Z_{>0}$, $k_d\ge1$, and $c_d$ be signed integer weights of at most polynomial growth. If

```math
\sum_{d\in D,\ c_d\ne0}\frac{\log(2+|c_d|)}{d}<\infty,
```

then $\sum_{d\in D} c_d b^{-dk_d}/(1-b^{-d})$ has $\operatorname{Dim}_{\rm FS}=0$ in base $b$. The same holds with a fixed rational scaling of the weights. Delete the rows $d\le J$, a fixed rational subtraction, and analyze positive and negative weights separately. For either sign, through column $N$ use digit-sum subadditivity for nonnegative integers on the scaled terms $|c_d|b^{N-kd}$, $k_d\le k\le N/d$. Their total digit sum is at most $O_b(N\eta_J)$ with $\eta_J=\sum_{d>J}\log(2+|c_d|)/d$ over nonzero rows. The carry in from future columns is polynomially bounded in $N$: a column of index $m$ sums at most $m$ weights of size $O(m^C)$, and its tail is geometric after scaling. That carry adds $O_b(\log N)$ to the digit sum. Thus each sign has upper nonzero-digit density $O_b(\eta_J)$. For fixed length $L$, subadditivity and concavity bound the normalized upper block entropy by the one-digit entropy bound from this density, tending to zero as $J\to\infty$.

Taking a difference costs only a bounded carry label per block. Adding a rational costs at most its denominator's number of phases and a bounded carry, again $O(1)$ entropy per block. Multiplication by a fixed integer $Q\ne0$ changes block entropy by $O_Q(1)$ in both directions, since the map on radix cells has bounded image and bounded preimage multiplicities. This proves the rational-scaled result. The argument uses all overlapping carries, including those from the infinite tail.

In particular all bounded weights on eventual positive polynomial values of degree at least two are allowed, including $k$-th powers for $k\ge2$, prime-indexed values $P(p)$ of such polynomials, prime powers of exponent at least two, and any prime subset with a convergent reciprocal sum. This covers both the full square-row Lambert series and its correction by changing $k_d=1$ to $k_d=2$. There is also a different prime-supported construction on **columns**: for any zero-density set $A$ of positive integers, take $c_d=\sum_{j\mid d}\mu(d/j)\mathbf1_A(j)$ and $k_d=1$. These polynomially bounded weights give exactly $\sum_{m\in A}b^{-m}$ by absolute convergence and Möbius inversion. This applies to all prime columns by the prime number theorem. The Lambert series with unit weights on all prime **rows** falls outside the summable-row criterion.

**Paper proof (J6, a positional obstruction for GF-232).** Consider any positive partition of the original terms $1/(n2^n)$ into finite dyadic groups, including either deadline from GF-232. At a cutoff $N$, let $U_N$ be the indices $n\le N$ whose group contains some index $>N$. The completed groups contribute only a dyadic number. Therefore the odd denominator of
$\sum_{n\in U_N} 2^{N-n}/n$ equals the odd denominator of $\sum_{n\le N}2^{N-n}/n$. The latter has natural log $(1+o(1))N$ by GF-233's phase-denominator proof, since the full dyadic contribution to the denominator divides $2^{\lfloor\log_2 N\rfloor}$ after scaling. Odd denominators of the unfinished sum divide $\operatorname{lcm}\{n:n\in U_N\}$, hence have logarithm at most $|U_N|\log N$. Consequently **$|U_N|\ge(1-o(1))N/\log N$** at every large cutoff. Among fully completed groups, the exponent of a dyadic denominator is bounded by $\max(n+v_2(n))$ over its indices. Combining this fact with $M_N\le384N^{3/2}$ bounds that exponent for groups meeting $[1,N]$, but neither bound controls the positional entropy of the unfinished terms. This explains why the positive regrouping alone gives no $ \operatorname{Dim}_{\rm FS}<1 $ proof. [GF-232](../../docs/registry/GF.toml) · [GF-233 phase-denominator law](../phase40/w1-packets-information-sonnet.md#4-barriers-for-classical-tails-g3)

**External input.** The prime number theorem gives prime-column sparsity and is used in GF-233's phase-denominator asymptotic. The subquadratic GF-232 bound also uses the Dias da Silva–Hamidoune restricted-sum theorem. The unfinished-index lower bound applies to the kernel-verified quadratic partition as well. [GF-232 and GF-233 evidence](../../docs/registry/GF.toml)

**Open (J5 and J6).** Removing any fixed finite family of $3$-rays from the Taylor series for $\log 2$ leaves the unbounded phase-denominator obstruction: the removed shifted prefixes have fixed prime support and denominator at most polynomial in $N$, so the log odd denominator of the difference still grows as $(1+o(1))N$. The same deduction applies to any removable finite cyclotomic family. This excludes a fixed rational phase grid for their natural completed prefixes. It does not bound digit entropy from below or rule out different approximate reset constructions. A strict strong-dimension bound for such a full classical remainder and a digit-entropy transfer from the positive partitions remain open. The sparse Lambert results and the finite sub-sum in §4.4 make no change to the classical benchmark roster.

## 7. Exact replay

**Finite certificate.** Run `python -B scripts/phase41_joint_cell_packets_sol.py`. It audits its own source AST and checks the finite ranges printed by the replay. All arithmetic uses integers and `Fraction`. The audit is local to the script, and the analytic statements use the written proofs and the stated external inputs.

The replay passed 10,878 exact checks. It covers 78 scalar cells, both binary quotient relations and word tables through length eight, the binary discrepancy witness and sampled envelope bounds, 73 mixed-order rank cells, signed mixed packets, affine CRT phases, two-prime cuts through 1,400, 140 sparse pole congruences, 170 signed side labels, Lambert carry bounds, and 16 positional cuts of a positive dyadic partition.

[Verifier](../../scripts/phase41_joint_cell_packets_sol.py)
