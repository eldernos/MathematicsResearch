# Marked arithmetic arrivals and the real precision of reciprocal Stoneham lifts

Phase 37, Wave I, Tracks J and L. Baseline `2a17ac2`. Infinite arguments below are **Paper proof**, with published analytic inputs identified where used. Exact finite checks are **Finite certificate**. Cross-model review is not independent human peer review.

## J1. From local factorial moments to completed digits

Fix an integer radix $b\ge2$. Let

$$
X_k=\sum_{n\ge1}a_k(n)b^{-kn},\qquad
q_k(n)=kn-\lfloor\log_b|a_k(n)|\rfloor\quad(a_k(n)\ne0).
$$

The coefficients are integers with $|a_k(n)|\le C_k(n+1)^{C_k}$. Expand each $|a_k(n)|$ in base $b$, put its digits in the corresponding physical columns ending at or before $kn$, and give them the source sign. A *packet* is this finite sequence from its first to its last nonzero column, including internal zero digits. Its start is $q_k(n)$. A finite label can record sign and any prescribed class of local profiles. Use canonical digits of the fractional part, with the terminating convention. Sample a cut $j$ uniformly in a prefix $[0,N)$ or in the windows $[N,N+H)$ with $N^\alpha\le H\le N$ for a fixed $\alpha>0$. Whenever we say a quantity tends to a limit, take $N\to\infty$ first, uniformly over the specified windows at fixed $k$, and then $k\to\infty$. This means vanishing iterated upper error. Write $M$ for the number of cuts.

**Theorem 1 (Paper proof).** Suppose the following inputs hold.

1. The mean number of labeled starts with $(q_k(n)-j)/k$ in any bounded interval $J$ tends to $|J|\delta_\ell$ for label $\ell$. Here $\delta=\sum_\ell\delta_\ell>0$. A sufficient one-point arithmetic hypothesis is that the label has source density tending to $\delta_\ell$ on the corresponding source windows, including bounded translates and endpoint errors $o(M/k)$. The polynomial growth bound makes the edge uncertainty $O_k(\log(N+2))$ sources. Counting eligible cuts per source then gives the first moment.
2. For any finite disjoint labeled bins, any order bound $r$, and any accuracy $\eta>0$, there is a comparison vector $Y$ of counts. Its probability of differing from the true vector is at most $\eta$ in iterated upper limit, and for every $1\le\sum_i s_i\le r$, the iterated upper error of
   $$
   \mathbb E\prod_i (Y_i)_{s_i}
   \quad\hbox{from}\quad
   \prod_i(|J_i|\delta_{\ell_i})^{s_i}
   $$
   is at most $\eta$. Here $(v)_s=v(v-1)\cdots(v-s+1)$. Comparison counts can depend on the error and order. This permits discarding rare sites before a local moment estimate.
3. Let $A_i$ be the sum of the absolute raw digits in column $i$, and $U_j=\sum_{i\ge1}b^{-i}A_{j+i}$. The iterated upper means of $kU_{j+h}$ are bounded uniformly for each slab $|h|\le Rk$, with a bound allowed to depend on $R$. The same bounds hold on the observation windows with their endpoints shifted by $O_R(k)$. Assume the iterated upper mean of $kA_i$ on those windows restricted to packets of span greater than $B$ is at most $w_B\to0$. For the unsigned carry conclusion below require $b^Bw_B\to0$ and the same wide-packet bound for the geometric tail. These estimates follow, for example, by summing the corresponding source mass bounds when the raw column means are uniformly bounded after shifts up to $N$ and the pointwise remainder is polynomially bounded. Boundary columns contribute $o(1)$ for fixed $k$.

Then the labeled starts converge in law, on every bounded spatial window, to a Poisson process with intensities $\delta_\ell$. If labels distinguish sign, every fixed length $L$ has the completed word law

$$
f_w(X_k)\ \longrightarrow\
\frac{\delta_+}{\delta}\mathbf1_{w=0^L}
+\frac{\delta_-}{\delta}\mathbf1_{w=(b-1)^L}.
\tag{1}
$$

The sign transfer also applies when only the **unsigned** process satisfies the Poisson hypothesis. In that case the completed word counts differ by a quantity tending to zero from the fraction of cuts whose first strictly later start has the corresponding sign. Break ties by source index. All other fixed words have frequency tending to zero.

For nonnegative coefficients, under the stronger wide-packet condition in input 3, the mean absolute difference of raw and completed digit columns is $o(1/k)$ in the iterated sense. If each packet is a single unit, the completed nonzero digit density times $k$ tends to $\delta$. For $0<u<v$, the number of consecutive nonzero digits at distance $g$ with $uk\le g<vk$, with both endpoints in the observation window, multiplied by $k/M$, tends to

$$
\delta(e^{-\delta u}-e^{-\delta v}).
\tag{2}
$$

*Point-process proof.* Thin each comparison count in bin $i$ independently with probability $1-z_i$, for arbitrary $z_i\in[0,1]$. The factorial moments through order $r$ of the total retained count are the multinomial sums of the assumed joint moments. Even and odd Bonferroni truncations for its void approximate $\exp(-\sum_i(1-z_i)|J_i|\delta_{\ell_i})$, with arbitrarily small gap by choosing $r$ large, then $\eta$ small. This void is the joint probability generating function at $z$. The true count vectors are tight by input 1. Every subsequential count law thus has the generating function of the independent Poisson vector. On bounded windows this identifies the point process as well: conditional on bounding the total count via input 1, rounding positions to a mesh perturbs integrals of continuous tests by their modulus of continuity times the count. The grid-cell laws converge, and the limit assigns zero mass to cell boundaries. This gives point-process convergence without asserting convergence of the untrimmed higher moments.

*Signed digit proof.* Fix a horizon $R$, a span cap $B$, and a small $\epsilon>0$; write $a=\lfloor\epsilon k\rfloor$. Discard cuts with no start by $(R-\epsilon)k$, a start within the first $a$ columns, or two starts at distance at most $a$ in the slab of length $Rk$. Their iterated upper probabilities are $e^{-\delta(R-\epsilon)}$, $O(\epsilon)$, and $O_R(\epsilon)$, respectively. For the last bound cover the slab by $O_R(1/\epsilon)$ overlapping cells of size $2\epsilon+O(1/k)$ so that a close pair lies in some cell, and use the Poisson probability of a multiple point. Discard a start in the preceding $B$ columns, using smaller fixed scaled bins and then input 1, and any wide-packet bit in the future slab, at cost at most $O_R(w_B)$. Inputs 1 and 3 remain valid for these slightly shifted windows. On the remaining cuts the first packet at $q=j+h$ is entirely on the right, and other raw digits cannot intervene before $q+a$. By Markov and the mean-tail bound, the event $U_{q+a-1}\ge b^{a/2}$ costs at most $O_R(b^{-a/2})$ after summing over the $O(Rk)$ possible values of $h$. Other packets then contribute at most $b^{-h-a+1}b^{a/2}$ to the tail at $j$. The first packet contributes a signed amount of absolute value at least $b^{-h}$ and less than $b^{1-h}$. The tail has its sign and lies strictly within $b^{-L}$ of zero for fixed $L$ and large $k$. Raw head terms are integers. Its completed word is therefore $0^L$ at positive sign and $(b-1)^L$ at negative sign. Take $R$ large, $B$ large at fixed $R$, and $\epsilon$ small. For labeled Poisson arrivals the first label has probabilities $\delta_\ell/\delta$, independently of its time, proving (1). When sign has no Poisson law, the same estimates used only on unsigned counts prove the stated transfer to the actual first sign.

*Unsigned carry proof.* For a slab of length $\epsilon k$, the mean excess count $\mathbb E(Z-1)_+=\mathbb EZ-1+\mathbb P(Z=0)$ tends to $\delta\epsilon-1+e^{-\delta\epsilon}=O(\epsilon^2)$. Each start with a neighbor within $\epsilon k/2$ is charged by $\lfloor\epsilon k/2\rfloor-O(1)$ cuts whose slab contains both, and each slab charges at most $2(Z-1)_+$ such starts. Edge sources cost $o(M/k)$ at fixed $k$. The number of crowded starts per $M/k$ thus has iterated upper bound $O(\epsilon)$. Remove them and the packets of span greater than $B$. The remaining spans are disjoint with at least one zero between them. The kept raw tail is at most $1-b^{-(B+1)}$ at any cut. If $U'_j$ is the complementary tail, the nonnegative incoming carry $c_j=\lfloor U_j\rfloor$ is at most $(1+b^{B+1})U'_j$. Narrow crowded packets cost $O_b(B\epsilon)$ raw mass per $M/k$; their tails have the same bound up to the geometric-sum factor. For example, sum first over shifts bounded by a fixed constant and dominate remaining shifts by the full raw geometric tail estimate on translated windows, with the extra geometric factor. The wide-packet tail costs $w_B$. Take $\epsilon\downarrow0$ first at fixed $B$, then $B\to\infty$. This proves the normalized carry claim. The digit relation $A_i-d_i=bc_{i-1}-c_i$ now bounds the mean absolute column difference.

For single units, a changed column affects at most $m$ tests for a zero word of length $m$, so the completed void frequency $V(\lfloor uk\rfloor)$ tends to $e^{-\delta u}$. The backward difference $V(m-1)-V(m)$ counts nonzero endpoints preceded by at least $m-1$ zeros when the tests are aligned to the endpoint, with an edge error $O(m/M)$. For aligned tests this difference is nonincreasing in $m$. Squeeze the difference at $m=\lceil uk\rceil$, multiplied by $k$, between the two secant slopes of the voids over $\lfloor\epsilon k\rfloor$ steps. Let $\epsilon\downarrow0$ to get $\delta e^{-\delta u}$. Subtract at the two endpoints and remove boundary tests to give (2).

### Arithmetic inputs and the two Phase 36 laws

For later use, the proof of [Phase 36, Proposition 4.1](../phase36/w1-squarefree-signed-sol.md#4-poisson-counts-at-the-scale-of-the-stretch) supplies input 2 when the start is $kn-\omega_{\mathcal P}(n)$ up to a bounded displacement off an arbitrarily small exceptional source set, $\mathcal P$ is all primes or the primes in fixed reduced progression classes of positive total prime density, and support and labels are approximated by finite residue classes in the same sense. Here $\omega_{\mathcal P}$ counts distinct factors in $\mathcal P$. The prime input for the progression version is the Mertens sum $\sum_{p\le x,\ p\in\mathcal P}p^{-1}=\gamma\log\log x+O(1)$, with $\gamma>0$, from the prime number theorem in fixed progressions. To see the extension, sum over primes of $\mathcal P$ alone in the Fourier comparison. The variance becomes $\gamma\log\log x+O(1)$, and primes above the polylogarithmic diameter of the distinct sites still supply $\gamma\log\log x+o(\log\log x)$ to the Fourier domination. The sieve band upper bounds only decrease. In the central strip the per-coordinate lattice Gaussian sum in a class modulo $D$ is $G_A/(kD)+o(1)$ for a strip of $A$ standard deviations, independently of the variance coefficient. Restrict each coordinate to its assigned bin before summing the product; this gives mixed factorial moments with the same error as the union-bin calculation. Cutting off the prime products and the exterior of the strip gives comparison counts. For fixed truncation $z=x^\beta$ there are at most $1/\beta+O(1)$ further factors in the source interval $n\asymp x$. A displacement $B_0$ changes membership at $O(B_0)$ cuts per source and an exceptional source at $O_R(k)$ cuts. These are the input-2 coupling errors. The proof uses $\alpha>1/2$ when large square factors must be removed in moving windows. All applications here have prefix versions by peeling dyadic windows, with the early cuts and rounding errors vanishing at each fixed $k$.

- **GF-176.** Geometric expansion of $E_+(2^k)$ gives $a(2^e m)=(1-e)\tau(m)$ for odd $m$, with source intensities $1/2$ positive and $1/4$ negative. The capped good sources and the mean estimates for the factor left after removing the singly occurring odd primes are exactly the budgets in [Phase 36, §§4–5](../phase36/w1-squarefree-signed-sol.md#transport-and-true-moment-budgets). Those bounds give input 3 with $w_B\ll_s 2^{-(s-1)B}$ for every fixed $s$. Applying (1) gives $ (2/3)\delta_{0^\infty}+(1/3)\delta_{1^\infty}$ in the iterated limit. This recovers the qualitative word law and yields binary simple nonnormality for all sufficiently large $k$. The effective thresholds in GF-176 use its additional finite-parameter estimates.
- **GF-186.** The Lambert weight $\mu^2(n)$ has divisor sum $2^{\omega(n)}$, hence exactly one unit packet at $kn-\omega(n)$ and $\delta=1$. The unsigned specialization gives (2) with $e^{-u}-e^{-v}$, on prefixes and on the moving windows of the Phase 36 proposition. This recovers its large-stretch gap law. The fixed-$k=1$ carry seam and marked-diagonal results in GF-186 concern other estimates.

## J2. Real proportions, interior digits, and a positive-entropy family

**Theorem 2 (Paper proof).** For every $\theta\in[0,1]$ and every $b\ge2$, there are integer Lambert weights independent of $k$ with large-stretch symbolic limit $(1-\theta)\delta_{0^\infty}+\theta\delta_{(b-1)^\infty}$. Let $u(n)=\sum_{j\ge0}\epsilon_j(n)2^{-j-1}$, where $\epsilon_j(n)$ is the $j$-th binary digit of $n$ starting at the least significant end. Put the negative sign on $u(n)<\theta$. Its first $m$ bits are periodic modulo $2^m$ and run over the grid of mesh $2^{-m}$. The cut by $\theta$ differs from a periodic mark on at most one class modulo $2^m$. For $\sigma(n)\in\{1,-1\}$ the resulting sign, take

$$
a(n)=\sigma(n)b^{\omega(n)},\qquad f=\mu*a.
$$

Then $\sum_n f(n)/(b^{kn}-1)=\sum_n a(n)b^{-kn}$ by divisor inversion and absolute convergence. In fact $b^{\omega(n)}\le n^{\log_2 b}$ and $|f(n)|\le\tau(n)n^{\log_2 b}$. The starts are $kn-\omega(n)$ and the profiles are single units, so Theorem 1 applies by the periodic approximations. Every rational and every irrational $\theta$ is permitted. For a computable irrational $\theta$, the comparisons are decidable by approximating it away from the dyadic rational $u(n)$; rational $\theta$ can use exact comparisons. The laws also imply binary simple nonnormality for all sufficiently large $k$ if $b=2$ and $\theta\ne1/2$.

**Theorem 3 (Paper proof).** For $b\ge3$, let $d=b-1$, and take integer coefficients $a(n)=c(n)b^{\omega(n)}$ with $c(n)=1$ at the positive marks and $c(n)=-(b-2)$ at the negative marks of Theorem 2. Divide the resulting Lambert value by $d$. Its limiting word law is supported on the constant words, with masses

$$
\Pr(0^\infty)=\frac{1-\theta}{b-1},\qquad
\Pr(i^\infty)=\frac{1}{b-1}\quad(1\le i\le b-2),\qquad
\Pr((b-1)^\infty)=\frac{\theta}{b-1}.
\tag{3}
$$

The profile is still a single column, with magnitude at most $b-2$. For an integer cut $j$, the raw integer head is congruent modulo $d$ to the number of arrivals through $j$ since $b\equiv c(n)\equiv1\bmod d$. Denote this state by $S(j)$ in $\{0,\dots,d-1\}$. Away from the bad cuts in Theorem 1, the tail has its first packet's sign and absolute value less than $b^{-L}$ for a tested word length $L$. If $1\le S(j)\le d-1$, the first $L$ digits are $S(j)^L$ for either sign. Indeed the two distances from $S(j)/d$ to its cylinder endpoints are $S(j)b^{-L}/d$ and $(d-S(j))b^{-L}/d$. At state zero, the two signs yield $0^L$ and $(b-1)^L$.

To average the state, translate one sampled cut by $\lfloor iDk\rfloor$, $1\le i\le m$, for fixed $D,m$. Averaging any test of the state and next sign over those translated cuts changes its total empirical mean by $O(mDk/M)$. To estimate that average, retain the next sign only on a look-ahead interval of length $D/2$ at every translated cut. On the limiting marked Poisson process the failure has probability $e^{-D/2}$. For each hypothetical initial state $s$, the states at the translated cuts are $s$ plus counts of arrivals since the initial cut, modulo $d$. This gives a function of finite bin counts, with the next mark read by refining the mesh. Ties and points at a bin endpoint have vanishing probability in this refinement by the diffuse Poisson law. The true initial state can depend on the entire configuration. Bound the error in its sample average by the maximum over the $d$ hypothetical initial states.

In the Poisson model, after a time $u$ the state from any initial state has total variation distance at most $\tfrac12(d-1)e^{-c_du}$ from uniform, where $c_d=1-\max_{1\le h<d}\cos(2\pi h/d)>0$. This follows by expanding the Poisson count modulo $d$ in its finite characters. Future increments are independent of the state once it is sampled, so the conditional law of the next mark uses probabilities $1-\theta,\theta$ up to the look-ahead failure. For two time tests at $iD,jD$, $j>i$, condition on the arrivals through $iD+D/2$. The intervening Poisson count over $(j-i-1/2)D$ makes the conditional expectation of the second test differ from its uniform-state mean by $O_d(e^{-c_d(j-i-1/2)D})$, uniformly in the history. Consequently the variance of each $m$-term test average is $O_{d,D}(1/m)$; its mean differs from the stationary test mean by $O_{d,D}(1/m)$. The expected maximum deviation over the $d$ possible initial states tends to zero. Transfer this bounded finite-window test using the point-process law, then let $m\to\infty$ and $D\to\infty$. This proves uniform state weights with independent next mark at a sampled cut and hence (3). For example $\theta=1/2$ in base three gives the three constant words of each length with masses $1/4,1/2,1/4$.

There is also a positive-entropy large-stretch family in every fixed radix $b$. For $r\ge2$ take $B=b^r$, $\theta=0$, and in construction radix $B$ take

$$
Y_{r,k}=\frac{1}{B-1}\sum_{n\ge1}\frac{\mu^2(n)(B-1)^{\omega(n)}}{B^{kn}-1}.
\tag{4}
$$

The base-$B$ limit at fixed $r$ is uniform on the $B-1$ constant sequences with digit $0,\dots,B-2$, by (3). In base $b$ each $B$-digit is a bundle of $r$ consecutive digits, and all offsets $0,\dots,r-1$ occur equally often in a prefix. Thus the limiting base-$b$ measure at this fixed $r$ is the uniform mixture of phase shifts of repetitions of $r$-digit bundles other than $(b-1)^r$. To verify this for an arbitrary base-$b$ word length, use the base-$B$ cylinder law for sufficiently many adjacent bundles at each offset. Restoring the omitted bundle changes any word probability by at most $b^{-r}$. Allowing all bundles gives exactly $b^{-L}$ for every $L\le r$, since the $L$ positions in a cyclic block of length $r$ are distinct. Choose $k_r\ge r$ so large that the prefix upper errors to this law are at most $1/r$ on all base-$b$ words of length at most $r$. For each fixed $r$, the large-$k$ symbolic limit of $Y_{r,k}$ is a finite mixture of periodic sequences (hence of zero entropy); taking the weak-$*$ limit across the diagonal family $Y_{r,k_r}$ as $r\to\infty$ recovers the uniform Bernoulli measure in base $b$ (whose entropy is $\log b$, though no single fixed-$r$ member is proved here to have positive entropy). For each $r$ the arithmetic coefficients and rational prefactor are fixed while taking the large-$k$ limit used to choose $k_r$. Across $r$ both the prefactor and the bundle length vary. Equations (1) and (3) give zero-entropy limits. The diagonal construction is an assertion about the weak-$*$ limit of the family of prefix envelopes as $r\to\infty$.

## J3. The cubic phase parity and the signed isolation estimate

Let $\chi$ be a cubic character, with $\omega=e^{2\pi i/3}$, and write $1*\chi=A(n)e^{i\pi t(n)/3}$ on its nonzero support, with $A(n)>0$ and $t(n)$ modulo six. Use the integral projections $a_+=2x-y$ and $a_-=y$ on $x+y\omega$, as in GF-31. At an unramified nonsplit prime the exponents $e\equiv2\bmod3$ kill the coefficient, while $e\equiv1\bmod3$ contribute a sixth root of unity of odd phase. At split primes the local factor is $e+1$ and the phase is zero. Put $n^\circ=n/\prod_{p\mid \operatorname{cond}(\chi)}p^{v_p(n)}$ for a primitive character and

$$
\eta(n)=\prod_{\chi(p)\in\{\omega,\omega^2\}}
(-1)^{\mathbf1_{v_p(n)\equiv1\bmod3}}.
$$

On the common support, $e^{2\pi i t(n)/3}=\chi(n^\circ)$ and $(-1)^{t(n)}=\eta(n)$. Let $\sigma_{0,\pm}(n)$ be the projected sign of the even phase in that residue modulo three, with value zero if the projection vanishes. Then the true sign is $\eta(n)\sigma_{0,\pm}(n)$. The real support imposes only the nonsplit exponent restrictions. The other projection imposes also $\chi(n^\circ)\ne1$. Both absolute profiles are determined by the split magnitude and the phase modulo three. These facts follow directly from the six projected values in [GF-31, §§1–2](../phase23/dense-characters-and-nonfundamental-forms.md#2-cubic-zero-patterns-and-signed-carries).

**Proposition 4 (Paper proof, with Mertens in progressions and Selberg–Delange as External input).** The unsigned starts of each projection have the Poisson law of Theorem 1, with rates

$$
\delta_+=\prod_{\chi(p)\in\{\omega,\omega^2\}}
\left(1-\frac1{p^2+p+1}\right),
\qquad
\delta_-=\frac23\,\delta_+.
$$

In this section the subscripts on $\delta_\pm$ indicate the projection. Each actual sign has source density $\delta_\pm/2$ on prefixes. All supported sources have starts $kn-\omega_{\rm split}(n)+O(1)$ outside the small-prime cap and large-square exceptions, with a constant depending on the caps. On the good sources support is periodic, using the capped conductor prime exponents to evaluate $\chi(n^\circ)$. Their complement has small density by the elementary square and valuation bounds. The residue-model proof of Theorem 1 then applies. For raw mass and overflow use $V(n)=\prod_{v_p(n)\ge2}(v_p(n)+1)$. After stripping the factor of two at singly occurring split primes, the absolute magnitude is at most $2V(n)$. The divisor expansion of $V^s$ with nonnegative coefficients and no contribution at first prime powers gives all fixed moments on windows of exponent $\alpha>1/2$, as for the Phase 36 envelope. Thus the sign-to-digit conclusion applies even without the signed Poisson law. For the sign marginals, the six phase values of either sign profile have opposite signs under $t\mapsto t+3$, and their discrete Fourier transforms have only odd indices. The $j$-th phase character on the common supported set has principal Selberg–Delange exponent $(1+2\cos(\pi j/3))/3$, by its three prime values and the summable higher prime powers. Its odd-index exponents are $2/3,-1/3,2/3$, hence the signed sum is $o(N)$ using the same argument as in GF-31 with zero absolute-moment exponent. This proves the one-point balance.

**Proposition 5 (Paper proof).** The CRT calculation can center the truncated parity, with negligible iterated error as the prime cutoff exponent tends to zero. The exact missing cubic input is its residual product with the parity of the omitted primes in a signed isolation sum.

For the arithmetic comparison on late cuts $j\asymp N$, set $X=N/k$ and $z=X^\beta$. Use a fixed residue modulus for the capped small prime profiles. For a distinguished site $n$ in the central strip use the auxiliary sign $\xi_z(n)=\eta_{\le z}(n)\sigma_{0,\pm}(n)$, where $\eta_{\le z}$ restricts the product to primes at most $z$. At a nonsplit prime between the cap and $z$, the squarefree proxy multiplies the anchor sign by $-1$ in a single residue out of $p$. At every such prime the one-anchor parity factor has model mean $1-2/p$ and is independent of the split-prime counts. Competitor support is the capped class condition. The product over these nonsplit primes tends to zero by Mertens in progressions.

More explicitly, retain a common proxy in which each site's full middle prime product, including nonsplit primes, is capped at $X^{d/r_*}$, where $r_*$ bounds all tuple orders under consideration. This changes the observation by $O_{r_*}(\beta)$ in first-moment upper limit by the mean log-product argument. For a factorial sum with a distinguished anchor and $s$ competing sites, include these nonsplit hits in the CRT hit specification. In the product-residue model the signed atom, before the product cap, is the split Gaussian atom times the capped sign and $\prod(1-2/p)$. The hit-log mass conditional on the split atom remains $O_s(\log z)$. For the nonsplit hits this follows by independence of the disjoint prime sets, and for the split hits by the one-residue local limit from Phase 36. With joint product cutoff $X^d$, the relative loss in the *unsigned* atoms is $O_{r_*}(\beta)$. On every specified retained hit pattern, the alternating band sieve bounds the actual nonnegative count with the same per-band relative errors and power-saving CRT remainder as in Phase 36. The number of forbidden residues per prime is bounded in terms of $s$. Summing with the sign of each hit specification bounds the absolute error by the sum of the unsigned errors. After summation over the Gaussian sites, the proxy signed factorial sums therefore have arbitrarily small errors by choosing the strip and band degrees first and $\beta$ small after them. The caps, squarefree-above-the-cap exceptions and transfer to true starts are used for bounded first-arrival tests, where they cost at most their expected count error. For prefix averages remove an arbitrarily small initial fraction before this calculation. The cutoff $z$ is the same on the remaining fixed-ratio windows, since the source scale is comparable to $X$. Take the upper limit in $N$, then in $k$, and finally let $\beta\downarrow0$.

Here is a reduced estimate involving the actual coefficients. Use a cut sample as in Theorem 1 and consider the arrivals in $(j,j+\lfloor Rk\rfloor]$, ordered by column and then source index. For an arrival $n$, let $Z_{j,n}$ count earlier arrivals in the slab. Define the signed isolation average

$$
T_{k,N}(R;\xi)=\frac1M\sum_j
\sum_{q_k(n)\in(j,j+\lfloor Rk\rfloor]}\xi(n)\mathbf1_{Z_{j,n}=0}.
\tag{5}
$$

For any weights of modulus at most one, replacing the isolation indicator by $\sum_{s=0}^{r}(-1)^s\binom{Z_{j,n}}s$ has error at most $\mathbb E\binom{Z_{\rm total}}{r+2}$ on the retained proxy. Indeed the pointwise Bonferroni error is at most $\binom{Z_{j,n}}{r+1}$, and the sum over ordered anchors is $\binom{Z_{\rm total}}{r+2}$. The unsigned comparison moment bounds send this error to zero as $r\to\infty$ for fixed $R$. The factorial test can be implemented on disjoint mesh bins, testing earlier bins relative to the anchor. For any fixed order the configurations with two sampled sites in the same bin have upper bound $O_{R,r}(\epsilon)$ from the mixed proxy moments after choosing a mesh of width at most $\epsilon$. Thus the truncated-sign proof shows

$$
\lim_{\beta\downarrow0}\limsup_{k\to\infty}\limsup_{N\to\infty}
|T_{k,N}(R;\xi_z)|=0
\quad(R<\infty).
\tag{6}
$$

The true sign minus the auxiliary sign is exactly
$\xi_z(n)(\eta_{>z}(n)-1)$. The difference between the completed positive-minus-negative constant-word frequencies and (5) for the true sign has iterated upper error at most $e^{-\delta_\pm R}$: apply the unsigned sign transfer at arbitrarily large horizons and then charge cuts void through $Rk$. Therefore the symmetric cubic seam law is **equivalent** to

$$
\lim_{R\to\infty}\lim_{\beta\downarrow0}\limsup_{k\to\infty}
\limsup_{N\to\infty}
\big|T_{k,N}(R;\xi_z(\eta_{>z}-1))\big|=0,
\tag{7}
$$

where the outer two limits may be read as upper limits. For every fixed $R$, decay of the residual signed factorial sums at each required finite order on the retained comparison would suffice by the Bonferroni estimate. Formula (7) requires only the combined isolation average. For a cut in an unclipped gap it weights the endpoint by its preceding gap length, which explains why even exact unweighted sign cancellation does not settle it. Taking the positive mark on Poisson arrivals whose preceding gap exceeds $(\log 2)/\delta_\pm$ gives an explicit obstruction at the level of these marginal data. The endpoint signs are balanced and the unsigned law is still Poisson. The fraction of cuts with a positive next mark is $\mathbb E[Y\mathbf1_{Y>\log2}]=(1+\log2)/2$ for $Y$ exponential of mean one, by the gap-length weighting.

For the actual cubic signs, a fixed residue enlargement cannot recover the omitted parity. Given any fixed $D$ divisible by the conductor, pick a unit class $a\bmod D$ with $\chi(a)=\omega$, and choose two distinct primes in class $a$ and one in class $a^2$, all above the chosen fixed cap. The product of the first two primes and the third prime are equal modulo $D$, but have phases $2$ and $5\bmod6$, with opposite signs for both projections. This uses Dirichlet's theorem (**External input**). The omitted prime count is bounded by $1/\beta+O(1)$ in the source interval, which is sufficient for transporting the displacement and gives no bound tending to zero for the signed residual. Equation (7) remains **Open** for moduli seven, nine and thirteen. A symmetric large-stretch seam would give limiting binary one-frequency $1/2$ in this order of limits. The asymptotic law alone would leave binary simple normality at a fixed $k$ unresolved.

## L1. Logarithmic discrepancy barriers on the selected cap-two field

**Theorem 6 (Paper proof using GF-179).** For every transcendental scalar $y$ in the selected GF-179 field and every $b\ge2$, there is a constant $C_{y,b}'$ such that every sufficiently large $T$ has occurrences of *every* word of length

$$
\ell_T=\left\lfloor\frac12\log_b T
-\frac12\log_b(1+\log\log(4T))-C_{y,b}'\right\rfloor
\tag{8}
$$

at cuts in $[\lfloor T/2\rfloor,\lfloor 3T/4\rfloor)$. In particular for each $0<c<1/2$ and all large $T$, a window of $\lfloor c\log_b T\rfloor$ shifts within the first $T$ has extreme discrepancy tending to one. This applies to the field points themselves.

In the scalar case $L_0(y)=0$, so the GF-179 estimate centers at interval length. Take an observation window from $\lfloor T/2\rfloor$ to $\lfloor 3T/4\rfloor$. Its count in *any* $b$-adic cylinder of depth $\ell$ equals its length times $b^{-\ell}$, with error at most $C\sqrt{T(1+\log\log(4T))}$ for a fixed $C$. The window length is at least $T/8$ for large $T$. Taking $b^{C_{y,b}'}\ge 16(C+1)$ proves positivity simultaneously for the cylinders in (8). At an occurrence of $0^{\ell_T}$, take $M=\lfloor c\log_b T\rfloor$ consecutive shifts starting at its cut. Every shifted fractional part lies in $[0,b^{-(\ell_T-M+1)})$. Its discrepancy is at least $1-b^{-(\ell_T-M+1)}$, which tends to one. The entire window lies within the horizon for large $T$. This gives the logarithmic order of the lower window-length barrier for vanishing worst-window discrepancy on the selected field. The best leading coefficient in the longest such runs, a matching selected-field bound at the full square-root scale, and a numerical value of $Q_{\mathrm{Li}}$ remain **Open** here. [GF-179 window estimate](../phase36/w1-cap2-reciprocal-sol.md#j-moving-windows-of-every-length)

## L2. Real localization of the actual reciprocal Stoneham lift

Let $\alpha=\sum_{m\ge1}3^{-m}2^{-3^m}$, $x=1/\alpha$, $t=3^k$, and $a=U/(t2^t)$ be its $k$-th truncation. Set $\varepsilon=2^{-3t}/(3t)$, $V=3\cdot 2^{2t}U$, $q=V+1$, and

$$
Q=U^3,\quad D=U^2,\qquad A=\frac t9(V^2-V+1)\quad(k\ge2).
$$

Thus $U$ is odd and prime to three, $U=\Theta(t2^t)$, and $a+\varepsilon$ is the next truncation. The degree-two reciprocal is $z_2=A/(2^{3t}Q)$. Its exact inverse identity and its synchronized comparison are

$$
(a+\varepsilon)z_2-1=(\varepsilon/a)^3,\qquad
\frac{A}{Q}-\frac{3t\,2^{6t}}q=\frac{t}{9qQ}.
\tag{9}
$$

The identities follow from $(1+V)(V^2-V+1)=V^3+1$. In particular the true real start $2^{3t}x$ is within $O(2^{-6t}/t)$ of the actual prescribed lift $A/Q$, because $0<\alpha-(a+\varepsilon)<2\cdot2^{-9t}/(9t)$ and $a>1/24$ for $k\ge2$. After amplifying over at most $6t$ successive shifts, the sum of these errors is $O(1/t)$. This uses the exact inverse recurrence at two consecutive levels. [GF-154 and GF-187 shadows](../phase36/w1-cap2-reciprocal-sol.md#k1-distinct-residues-in-the-actual-stoneham-packet)

**Theorem 7 (Paper proof).** Within *any* real localization interval $I$ of length $0<W\le1$, a prescribed unit class modulo $D$ has a lift in that interval with a coherent subblock of length

$$
L=\lfloor\log_2 U\rfloor-\lceil\log_2(4/W)\rceil
\tag{10}
$$

if $L\ge1$. Here the lifted real phases are $(a_0+Dv)/Q$ for $v\in\mathbb Z$, with $a_0\equiv A\bmod D$. For each fixed integer frequency $h\ne0$, this lift has maximal prefix sum at least $(L-2\pi|h|)/2$ in the $6t$-packet for large $t$. Conversely, a localization interval of width less than $1/U$ allows at most one lift.

To prove the lower bound, choose a full dyadic interval of length $2^{-d}$ strictly inside $I$, where $d=\lceil\log_2(4/W)\rceil$, and denote its left endpoint by $v2^{-d}$. Its leftmost subinterval of length $2^{-d-L}$ contains a lift in its interior, since the spacing is $1/U$ and $U$ is odd and greater than one. Every lift in the lattice is a unit modulo $Q$. For the chosen lift $y$ the phases of $2^{d+j}y$ are between zero and $2^{j-L}$ modulo one for $0\le j<L$. The sum of the differences of their characters from $1$ is at most $2\pi|h|\sum_{j<L}2^{j-L}<2\pi|h|$. Subtract the two prefix sums at $d$ and $d+L$, both in the packet since $d+L\le\log_2 U$. The upper claim follows from the spacing.

On the inverse side, when $\alpha'$ stays in a fixed compact positive interval around $\alpha$, the map $\alpha'\mapsto 2^{3t}/\alpha'$ changes interval widths by factors comparable to $2^{3t}$, by the exact inverse difference. The transition scale for resolving the lift by interval width is thus $2^{-3t}/U\asymp 2^{-4t}/t$. For example, if a localization of the lifted phase has $\log_2(UW)\ge\epsilon t$, (10) supplies coherent lifts even inside that interval. Each candidate can be assigned its own $\alpha'$ by the exact equation $x'\alpha'=1$ and the width transforms accordingly. The actual next truncation in (9) has much better real accuracy and resolves the actual lift. Locating it still gives a single predetermined binary orbit.

**An exact remaining Archimedean criterion (Paper proof).** The input that would finish the fixed-frequency argument can be given as an upper bound on binary word collisions of the synchronized integer quotients. Fix rational $0<\theta\le1$ and integer $l\ge1$. Put $m=\lfloor6\theta t\rfloor$ and for $0\le j<m$ compute

$$
R_j=(3t\,2^{6t+j})\bmod q,\qquad c_j^{(l)}=\left\lfloor\frac{2^l R_j}{q}\right\rfloor .
$$

Then cancellation $o(t)$ for every fixed frequency uniformly over the packet prefixes is equivalent to the upper bound

$$
\#\{(i,j):0\le i,j<m,\ c_i^{(l)}=c_j^{(l)}\}
\ \le\ \frac{m^2}{2^l}+o(t^2)
\quad\text{at each fixed }(\theta,l).
\tag{11}
$$

Indeed if $C_u$ counts the labels, the excess on the left is exactly $\sum_u(C_u-m/2^l)^2$. It is nonnegative. The integer test compares the most significant $l$ bits of a residue *after real normalization by $q$*. For $2^l>|h|$, replacing each character by its value at the left endpoint of the label interval costs at most $2\pi |h|\,m\,2^{-l}$. The remaining character sum is bounded by $2^{l/2}(\sum_u(C_u-m/2^l)^2)^{1/2}$ since the uniform label part sums to zero. Use (11) for each $l$ and then let $l$ grow. A fixed rational mesh in $\theta$, with the bound of one per term, gives uniformity over prefixes. Conversely, if the fixed-frequency bounds hold, the normalized point empirical measures at every such prefix converge to Lebesgue measure by the Weyl criterion, so the dyadic labels have the required counts. The replacement by the actual reciprocal follows from (9) in either direction. By the geometric packet partition the same condition at all fixed $(\theta,l)$ is equivalent to binary normality of $x$.

Inequality (11) isolates the remaining dispersion estimate after the real localization. Residue distinctness tests equality of whole residues instead of equality of real intervals of width $q/2^l$. The coherent subblocks of (10) show that localization with an exponentially unresolved quotient cannot force (11) simultaneously for all fixed $(\theta,l)$ uniformly over its remaining lifts. The estimate for the actual class remains **Open**.

## L3. A larger rational exclusion for the actual weighted cubic value

**Finite certificate.** Write $Y=C_1(3)^3=\sum_m c_m4^{-m}$, with

$$
c_m=\sum_{x^3+y^3+z^3=m}3^{-v_3(xyz)}
$$

over ordered positive triples. There are consecutive supported degrees $M=752805$ and $M+100=752905$. The reduced denominator of $R_M=\sum_{m\le M}c_m4^{M-m}$ is $3^9=19683$. An exact upper tail bound $T_{\max}$ gives

$$
\left\lfloor\frac1{19683T_{\max}}\right\rfloor
=13600586798161131821594042829095259751157187732967879822 .
\tag{12}
$$

For every positive integer $v$ at most (12), $vY\notin\mathbb Z$. If it were integral, $v4^MY-vR_M$ multiplied by $19683$ would be an integer. This quantity is strictly positive and strictly smaller than $v\,19683\,T_{\max}\le1$.

For the certificate enumerate unordered triples through degree $10^6$ with multiplicities $1,3,6$, scaling each weight by a common power of three. Accumulate the prefix modulo that common denominator using $R_{m+g}=4^gR_m+c_{m+g}$ between supported indices. The replay independently enumerates the ordered first two coordinates around the gap by a cube lookup and checks the prefix numerator by a direct modular sum. To bound the tail, sum the exact coefficients through $M+164$. Since $c_n\le n$ (the first two coordinates determine the third), the remaining normalized tail from $M+165$ is at most $(12(M+165)+4)4^{-165}/9$. The bound is strict for the full infinite tail, for example because $c_n\le n^{2/3}<n$ at every $n>1$. All comparisons use integers or fractions. This improves the finite GF-63 exclusion through $9.715\times10^{36}$. An unbounded sequence of gaps with $3^{e_M}(4^MY-R_M)\to0$ would extend the product argument to irrationality, which remains **Open**. The certificate supplies one such small product at a specified cutoff. [GF-63 previous certificate](../phase27/constructive-modular-boundaries.md)

## Reproduction

Run `python3 -B scripts/phase37_pointprocess_reciprocal_sol.py`. The exact replay checks the alternating isolation identity, canonical constant words from the residue state and the cyclic bundle counts, cubic phase parity, localized coherent Stoneham lifts and the word-collision identity, and the weighted-cube denominator exclusion. The finite checks and infinite proofs have separate evidence. [Exact verification script](../../scripts/phase37_pointprocess_reciprocal_sol.py)
