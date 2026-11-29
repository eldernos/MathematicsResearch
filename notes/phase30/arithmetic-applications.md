# Arithmetic applications of finite convergence tests

**Paper proof with published external input.** There is a Turing-computable transcendental real *x* with every continued-fraction digit in {1, 2} such that every real algebraic over ℚ(*x*) and transcendental over ℚ is absolutely normal. The construction uses the polynomial Fourier decay theorem of Baker and Banaji. Section F5 gives the selection algorithm, including how it chooses digits without numerical decay constants for the countably many algebraic functions. The conclusion concerns a field of transcendence degree one. [Published analytic input, Theorem 1.2](https://doi.org/10.1007/s00208-025-03091-z)

**Lean-supported paper proof.** For the ordinary Erdős–Borwein family *E*(2ᵏ), GF-77 and a signed representation of divisor counts give a lower frequency of 0000 strictly greater than 0.110381 at *k* = 6. Section F3 gives the bound for every *k* ≥ 6. The analogous one-frequency input for the signed Lambert value *E*₊(64) remains open.

Throughout, a lower frequency means the liminf over **all** prefix lengths. Finite measurements below use exact arithmetic. The new deductions here are paper proofs. Cross-model review is not independent human peer review.

## F1. Where the fixed deficit for E*(4) comes from

**Primary-source check, 2026-11-29.** The arXiv version history lists v1 on 1 December 2025 and v2 on 25 April 2026, with the comment “61 pages; minor edits.” The current arXiv record gives the arXiv DOI. Teräväinen's publications list, item 41, links the arXiv paper and slides. Neither record supplies a journal reference or an acceptance announcement for this paper. The supported label remains **External input (preprint, journal publication unconfirmed)**. [Version record](https://arxiv.org/abs/2512.01739) · [Author's publications](https://sites.google.com/view/joniteravainen/publications) · [Versioned text, Theorem 3.1(ii)](https://arxiv.org/html/2512.01739v2#S3)

Write $\omega(n)$ for the number of distinct prime divisors and $q(n)=2n-\omega(n)$. Divisor summation gives $E^*(4)=\sum_{m\ge1}\mu(m)^2/(4^m-1)=\sum_{n\ge1}2^{-q(n)}$. For $x=2^j,\ I=(x/2,x]\cap\mathbb N,\ L=\log\log x,\ H=\lfloor\sqrt L\rfloor$, let $Y(n)$ count shifts $1\le d\le H$ with $q(n+d)=q(n)$. The event is exactly $\omega(n+d)-\omega(n)=2d$. The external slot of GF-79 asks that the ordinary interval mean of $Y$ tend to a positive $c_*$ on a natural-density-one set of **exponents** $j$. The actual Lean theorem also takes the triple sieve, prefix identity and excess-to-carry hypotheses. [Exact Lean statement and hypotheses](../../NormalityChecker/ConstraintSynthesis.lean) · [Phase 29 audit](../phase29/reviews/audit-e-star-4.md)

Here is the reconstruction. For $C_d(\theta)=|I|^{-1}\sum_{n\in I}\exp(i\theta(\omega(n+d)-\omega(n)))$, Fourier inversion gives

```math
 \mathbb E_I Y=\frac1{2\pi}\int_{-\pi}^{\pi}
       \sum_{d=1}^{H}e^{-2id\theta}C_d(\theta)\,d\theta.
```

On the low arc $|\theta|\le L_0^{-1/3}$, where $L_0=\log\log X$ and $x/2\in[\sqrt X,X]$, retain primes up to $z=X^{1/L_0^2}$. Omitting larger primes costs $O(|\theta|\log L_0)$ in each characteristic function by Mertens' estimate and counting multiples. For $p\mid d$ the two divisibility indicators cancel. Otherwise the two exceptional classes $0,-d\bmod p$ give the CRT factor $1-2(1-\cos\theta)/p$. To justify simultaneous CRT averaging, truncate the ordered product expansion before degree $r=\lceil10L_0\rceil$. The tail in absolute mean is bounded by the mean of the degree-$r$ elementary symmetric sum of the absolute local perturbations (unexpanded factors have modulus one). Its main term is at most $(2|\theta|\sum_{p\le z}1/p)^r/r!$. Counting classes in products through degree $r$ costs $X^{-1/2+o(1)}$, since $(O(z))^r=X^{o(1)}$. The independent product has logarithm $-L_0\theta^2+O(\theta^2\log L_0+L_0\theta^4)$, uniformly over these shifts. Thus the arc contributes $e^{-d^2/L}/(2\sqrt{\pi L})+O(L^{-2/3}\log L)$ for each $d$, using $L=L_0+O(1)$. Summing the errors costs $o(1)$. The Riemann sum tends to

```math
 c_*=\frac1{2\sqrt\pi}\int_0^1 e^{-s^2}\,ds > 1/6 .
```


On the remaining arc apply Theorem 3.1(ii) to $e^{i\theta\omega},e^{-i\theta\omega}$, shifts $d,0$, modulus one, mean zero. Take $\mathcal L=L_0^A$, $Ac>30$ for the theorem's absolute exponent $c$. To check (3.3), the nonprincipal-character or large-$|t|$ prime-sum estimate in §4.1 gives distance squared $\gg L_0$ on the top prime range. For a principal character with $(\log X)^{-1/2}\le|t|<2L_0$, integration of $u^{it}/(u\log u)$ from $\exp(\sqrt{\log X})$ gives the same bound. For smaller $|t|$, restrict to $(\log X)^{1/125}<p\le\exp((\log X)^{1/4})$. The displacement $|t|\log p=o(L_0^{-1/3})$ leaves distance from $2\pi\mathbb Z$ at least $|\theta|/2$, and the reciprocal prime mass is $\gg L_0$. Thus $M\gg L_0^{1/3}$ uniformly and $\exp(M)\gg L_0^A$. The theorem handles all the required shifts at once. A mesh of spacing $L_0^{-10}$ costs $O(L_0^{10})$ exceptional sets and $O(L_0^{-9})$ interpolation error by the mean $\omega$ bound. Moving an interval start by log-distance $L_0^{-5}$ changes each bounded correlation by $O(L_0^{-5})$. Disjoint caps of this width around dyadic starts leave at most $O(\log X\,L_0^{15-Ac})$ bad starts in the band. Summing dyadic exponent bands gives density one, and the integrated high arc on good starts is $O(HL_0^{-5})=o(1)$. [Primary theorem and prime-sum estimates](https://arxiv.org/html/2512.01739v2#S4.SS1)

**Correction to the earlier audit.** Its incidental claim that $\exp(c\sqrt{\log\log X})$ dominates $(\log X)^{c'}$ is false for fixed positive $c,c'$. Taking logarithms gives $c\sqrt{L_0}<c'L_0$ eventually. In v2, (4.9) claims a bound of order $L_0$, while the small-$|t|$ calculation gives order $R^{-2}L_0$; at the printed cutoff $R=L_0^{1/4}$ this is $\sqrt{L_0}$. In fact the principal character at $t=0$ and frequency of order $1/R$ gives an upper bound of that same order. This calculation does not justify that paper's invocation with $\mathcal L=(\log X)^{c'}$ there. The reconstruction above uses Theorem 3.1(ii) itself with a power of **$L_0$** and requires no assertion about repairing the authors' separate application.

The triple sieve gives $\mathbb E[Y(Y-1)]\le C_{\rm tri}$ since each pair of distinct shifts costs at most $C_{\rm tri}/L$. Hence if $a=\mathbb E Y$, then $\Pr(Y>0)\ge a^2/(a+C_{\rm tri})$. Discard the last $H$ candidate sources so partners stay in $I$. At most $r-1$ marked sources land at a column of multiplicity $r\ge1$; its carry is at least $\lfloor r/2\rfloor$. GF-41's total carry identity at prefix $2x$ now gives the fixed deficit $c_*^2/[8(c_*+C_{\rm tri})]-o(1)$ on good exponents. The factor 8 includes $|I|/(2x)=1/4$. This proves simple nonnormality subject to the stated external input. [Carry identity](../phase25/e4-carry-correlations.md) · [Triple sieve](../phase26/mesoscopic-carry-correlations.md)

**Weaker sufficient input (paper proof).** At $x=2^j$ define the high arc by $|\theta|\ge(\log\log x)^{-1/3}$. Its cutoff differs from the auxiliary band cutoff $L_0^{-1/3}$ by $O(L_0^{-4/3})$, since $\log\log x=L_0+O(1)$. Each summand is bounded by one, so the summed change is $O(HL_0^{-4/3})=o(1)$. It suffices for the **real part of the summed, phased high-arc integral**, normalized by $2\pi$, to exceed $-c_*+\eta$ infinitely often for some $\eta>0$. In particular a Cesàro limsup over $j$ strictly greater than $-c_*$ suffices. This permits cancellation across shifts, frequencies and scales, with neither an absolute-value estimate nor a rate for any single correlation. The preceding second-moment and carry proof applies on the extracted subsequence. Alternatively a positive limsup of the proportion of distinct sources with a partner already supplies the digit deficit directly. Published fixed-shift logarithmic correlations do not supply the moving signed integral, and an unquantified average of absolute shift errors $o(1)$ still permits a total error of order one across $H$ shifts. [Published alternatives and their quantifiers](../phase29/reviews/audit-e-star-4.md)

**Published-input all-prefix bound.** The repaired six-source sieve gives $f_{1,N}(E^*(4);2)\le 1/2-c/(\log N)^6$ for every sufficiently large $N$, using disjoint source pairs and GF-41. Its deficit tends to zero and permits a limiting frequency of $1/2$. This is a separate unconditional paper deduction from published inputs. [GF-65, E3.1](../phase27/lambert-frontier-continuation.md)

## F2. A one-sided certificate from the signed Lambert summation

For $Q=2^k$, put $S_m=\sum_{j=1}^m(Q^j+1)^{-1}$ and $Z_m=S_m+Q^{-m}/(Q-1)$. The actual limit $E_+(Q)$ lies strictly between $Z_m-Q^{-2m}/(Q^2-1)$ and $Z_m$. Indeed each subtracted error is $Q^{-2j}/(1+Q^{-j})$. This expansion uses positive terms even though the regrouped coefficients $(1-v_2(n))\tau(n/2^{v_2(n)})$ have both signs.

Multiply both endpoints by $Q^{m+1}$. If the floor of the lower endpoint equals the ceiling of the upper endpoint minus one, its residue modulo $Q$ certifies the entire next block of $k$ bits. For each $m<M$ sum the popcounts of the certified blocks, counting zero on unresolved blocks. A liminf of this sum divided by $kM$ exceeding $3\rho$ supplies GF-77's input, where $\rho=93694/(100000k)$. Likewise a positive liminf of the number of **internal unequal adjacent pairs** divided by $kM$ implies $D^+<1$ by CC-04. Inter-block pairs can only increase the count and at most $k-1$ bits remain in an incomplete final block. These criteria involve only rational truncations of the natural series. [Signed-weight bound](../../NormalityChecker/NafGeometricTransfer.lean) · [GF-77 transfer](../../NormalityChecker/ConstraintSynthesis.lean)

**Finite certificate.** All 96 blocks starting at $m=0,\ldots,95$ were certified in each radix. The 288 bits for $Q=8$ contain 101 ones and 88 internal transitions. The 576 bits for $Q=64$ contain 173 ones and 105 internal transitions. Independent outward rounding of the original positive series verifies every reported block. For $Q=64$ the sharper density majorant requires a lower one-frequency above 0.46847. The sample does not establish that inequality. The Phase 29 consequence under binary simple normality remains $f_{1111}^-\ge63/2000$ (or $3153/100000$ using the sharper majorant).

Two obstructions locate the missing arithmetic. First, the comparison series with partial values $1-Q^{-m}/(Q-1)+Q^{-2m}/[2(Q^2-1)]$ increases to the integer 1 and satisfies exactly the two strict tail inequalities above when used in place of $S_m$. If the empty prefix must be zero, use $y=(Q+1)/Q^2$, set the zeroth prefix to zero and replace 1 by $y$ in all later partial values. Since $Q/(Q^2-1)<y<1/(Q-1)$, the same strict tail bounds hold at stage zero. The first step is positive and the later differences are unchanged. For $Q=8,64$ the limit is dyadic. Tail size and monotonicity alone allow zero fractional one-frequency. Second, concatenate, in stage $j$, $j$ repeats of 0111 and $2j$ zeros. The boundary count is sublinear and an unfinished stage is negligible. This gives limiting one-frequency $1/2$ and no 1111. Each periodic stretch is the complement of a single one per four bits and has signed weight at most its length divided by four plus two, including at a prefix cut. Thus the whole word has signed upper density at most $1/6$; GF-77 gives the matching lower threshold $1/6$ for any such balanced, 1111-free example. This is compatible with the $Q=8$ majorant. The known GF-66 smaller-radix classifications and the failure of order-four normality persist; binary simple normality and strict upper discrepancy for this value remain open. [GF-66](../phase28/lambert-intrinsic-classifications.md)

## F3. An unconditional application of GF-77 to the ordinary Erdős–Borwein family

Let $E(2^k)=\sum_{n\ge1}\tau(n)2^{-kn}$, and $C=\lim_{M\to\infty}M^{-1}\sum_{n\le M}s_2(\tau(n))$, where $s_2$ is binary popcount. For $k\ge6$,

```math
 \liminf_N f_{0000,N}(E(2^k);2)
 \ \ge\ 1-\frac{4C-3/(16\pi^2)}{k}.
```

The finite check uses $\pi^2<10$ to test the rational endpoint $110381/10^6$; the strict inequality comes from the analytic estimate. The $3/(16\pi^2 k)$ gain is over the four-position union bound from the same $C$. The repository's certified enclosure $C\le1.339116$ and $\pi^2<10$ give the stated strict lower bound at $k=6$. [Phase 24, §§4 and 9](../phase24/dense-digit-mass-and-lambert.md)

**Proof.** GF-36 gives upper one-frequency $C/k$ for the original number by nonnegative digit-mass transfer. For the distinct signed-weight input, let $n=64u$ with $u$ odd and squarefree. Then $\tau(n)=7\cdot2^{\omega(u)}$. Its popcount is three and its signed weight is two by $7=8-1$. The natural density of these indices is $(1/128)\prod_{p>2}(1-p^{-2})=1/(16\pi^2)$ by the squarefree sieve (the tail of the square-divisibility union has density bounded by $\sum_{p>P}p^{-2}$). Everywhere else signed weight is at most popcount. The mean upper signed weight is therefore at most $C-1/(16\pi^2)$. GF-44's signed series transfer applies since $\tau(n)\le n$. Reflect the fractional expansion by $z=1-E(2^k)$. The digits complement because the original is nondyadic (also disjunctive by the existing Lambert theorem). The integer prefixes of $z$ are $2^N-1-\lfloor2^N E(2^k)\rfloor$, so their signed weights differ from those of the original by at most two. Apply GF-77 to $z$ with $\alpha=1-C/k$, $\rho=(C-1/(16\pi^2))/k$. Every 1111 in $z$ is a 0000 in the original. [Signed transfer](../../NormalityChecker/NafGeometricTransfer.lean) · [GF-77](../../NormalityChecker/ConstraintSynthesis.lean)

## F4. A near-square test at the actual Pell returns

Let $n_r$ be the successive exponents with Pell ground state $k_{\rm Pell}(2^{n_r})=1$, starting at $n_0=0$, and $G_r=n_{r+1}-n_r$. Set $t=2^{n_r+1}$, $p=\lfloor t\sqrt2+1/2\rfloor$, and $D_r=|p^2-2t^2|/t$. Then

```math
 D^+(\sqrt2;2)<1\quad\Longleftrightarrow\quad
 \liminf_{R\to\infty}\left(\prod_{r<R}\min(1,D_r)\right)^{1/R}>0.
```

This uses only nearest integers and a quadratic norm on the anchored orbit. It specifies the multiplicative estimate a comparison of approximations would need.

**Proof (Lean-supported paper proof).** Write $s=\sqrt2-1$ and $\epsilon=|t\sqrt2-p|$. On a nontrivial excursion, GF-82 gives $G_r=2+\lfloor\log_2(b/\epsilon)\rfloor$ with $b=s$ or $s^2$ according to the side of the integer. The factorization $D_r=(p/t+\sqrt2)\epsilon$ has a factor between 2 and 4. Thus $G_r=\log_2(1/\min(1,D_r))+O(1)$ uniformly. For consecutive ground visits the successor lies in $(s^2,1-s)$ modulo one, so $\epsilon\ge s^2$, and the formula with $O(1)$ also holds there. Now use GF-82's exact lower return density $1/\limsup_R R^{-1}\sum_{r<R}G_r$ and GF-68's equivalence with strict upper discrepancy. At a nontrivial exit $p$ is odd: doubling a point of $(s^2,1-s)$ which leaves that interval puts it within $s$ of the odd integer between the two neighboring even integers. An odd square is 1 modulo 8. Congruence alone permits defect 1 even modulo any fixed power of two (take $p\equiv1$ and $t\equiv0$ modulo that power). The large real magnitude of the *actual* nearest integer is essential. [Metric excursion lengths and return density](../phase29/classical-targeted-frontiers.md)

**Quantifier in the challenge packet.** A summable majorant of the *pointwise limsups* of empirical height tails does not bound their summed tails. For example, take heights 1 except at $r=j^2$, where the height is $1+\lfloor j^{3/2}\rfloor$. Every fixed tail above 1 tends to zero, yet the mean height through $R$ grows on the order of $R^{1/4}$. The heights are even $o(r)$. This countermodel concerns the proposed inference about means; it makes no claim to be the integer Pell orbit. A uniform summable majorant before taking limsup, or directly the geometric-mean bound above, suffices. The exact orbit test through exponent 1024 finds 440 visits and checks both-sided norm bounds on 301 completed nontrivial excursions. [Challenge formulation](../phase29/challenge-packets/03-sqrt2-pell-returns.md)

## F5. Computable selection at continued-fraction cap two

**Theorem (paper proof with external input).** There exists a computable transcendental $x=[0;a_1,a_2,\ldots]$, every $a_i\in\{1,2\}$, such that each transcendental real algebraic over $\mathbb Q(x)$ is absolutely normal. In particular $x$, its reciprocal and all its nonconstant rational polynomial images are absolutely normal. This is a one-generator conclusion. GF-70's separate constructions of fields of arbitrary countable transcendence degree use their own caps and inputs. The result below neither computes numerical Fourier-decay exponents nor gives a practical runtime. [Earlier cap thresholds and challenge](../phase29/challenge-packets/05-algebraic-normality-caps.md) · [Baker–Banaji, Theorem 1.2, checked 2026-11-29](https://doi.org/10.1007/s00208-025-03091-z)

**1. The measure and its algebraic images.** On $I=[1/3,3/4]$ use the maps

```math
 T_a(z)=\frac{a+z}{1+a(a+z)},\qquad a=1,2.
```

Each prepends the two continued-fraction digits $a,a$. Both maps take $I$ strictly inside itself with disjoint images and derivative at most $1/4$. Infinite fair coin codes give a nonatomic computable probability $\mu$. The length of each depth-$m$ cylinder interval is at most $4^{-m}|I|$ and each has mass $2^{-m}$. Finite integrals of computable continuous functions with computable moduli can therefore be approximated effectively by equal-weight quadrature.

Consider a real analytic diffeomorphism $g$ on a neighborhood of $I$, with $0<\min_I|g'|\le\max_I|g'|<\infty$. The pushforward $g_*\mu$ has polynomial Fourier decay. To see this, group the IFS into length-$l$ words so that $4^{-l}\max_I|g'|/\min_I|g'|<1$. Conjugate these maps by $g$ and affinely rescale $g(I)$ to $[0,1]$. This gives analytic contractions and the stationary probabilities $2^{-l}$.

At least one conjugated map is nonaffine. Indeed $T_1,T_2$ have positive symmetric determinant-one matrices $A=\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)$, $B=\left(\begin{smallmatrix}1&2\\2&5\end{smallmatrix}\right)$. Their positive fixed points satisfy $z^2+az=1$ and are distinct. Thus their Perron eigenlines differ, and

```math
 r(A^l B^l)\le\|A^lB^l\|_2<r(A^l)r(B^l)
```

for the spectral radius $r$. Equality in the operator norm bound would require the same unit Perron vector for both positive definite matrices, since each has a simple largest eigenvalue. A positive determinant-one Möbius map with matrix $M$ has derivative $r(M)^{-2}$ at its positive fixed point: $(z,1)$ there is a Perron vector and its eigenvalue is the denominator of the map at $z$. A differentiable conjugacy with nonvanishing derivative preserves these fixed-point derivatives. If the two conjugated maps for $A^l,B^l$ were affine, their composite would have derivative the product of their slopes, contradicting the strict inequality. The hypotheses of Baker–Banaji's published Theorem 1.2 now hold. Undoing the affine rescaling preserves power decay (possibly changing its constant).

**2. A finite test for a single Weyl sum.** Fix one such computable $g$, an integer base $b\ge2$ and $h\ge1$. Write $e(t)=\exp(2\pi it)$,

```math
 S_N(z)=N^{-1}\sum_{n=0}^{N-1}e(h b^n g(z)),\qquad
 V(z)=1+\sum_{m\ge1}|S_{m^2}(z)|^2 .
```

For this measure there exists an integer $G\ge1$ such that $|\widehat{g_*\mu}(\xi)|\le G|\xi|^{-1/G}$ at every nonzero integer frequency. Test **all** positive integer guesses for $G$. For a valid one put $B_G=1+8G^3$. Expanding the square gives

```math
 \int |S_N|^2\,d\mu
 \le N^{-1}+2G N^{-2}\sum_{v\ge1}v\,2^{-(v-1)/G}
 \le B_G/N .
```

Indeed $h(b^v-b^u)\ge2^{v-1}$ for $0\le u<v$, and grouping $v-1$ into blocks of $G$ bounds the series by $G^2\sum_{j\ge0}(j+1)2^{-j}=4G^2$. In particular the omitted expectation after $m=M$ is at most $B_G/M$. Inside a depth-$d+1$ code cylinder the corresponding conditional expectation is at most $2^{d+1}B_G/M$, by nonnegativity.

At each depth $d$, set $\epsilon_d=2^{-d-5}$, take $M\ge2^{d+2}B_G/\epsilon_d$, and calculate rational approximations $a_0,a_1$ to the two children's conditional means of the *finite* sum $1+\sum_{m\le M}|S_{m^2}|^2$, with quadrature error at most $\epsilon_d/2$. Clamp each answer from below at 1. Every such calculation terminates for every guess: the sums and their Lipschitz bounds are finite, the coding contracts explicitly, and trigonometric values at computable arguments have rational enclosures. For a valid guess these answers are within $\epsilon_d$ of the full conditional means $v_0,v_1$ of $V$. For an invalid guess they are still positive rationals.

**3. One computable path for countably many tests.** Begin each test with capital 1. At a node of capital $K$, assign its two children capitals $2K a_i/(a_0+a_1)$. Their mean is $K$ for **every** guess. For a valid guess $v_i\ge1$, and the true conditional means have parent $v=(v_0+v_1)/2$. Hence, along every path of length $d$,

```math
 K_d\ \ge\ \frac{\mathbb E[V\mid\text{prefix of length }d]}{\mathbb E V}
       \prod_{j<d}\frac{1-\epsilon_j}{1+\epsilon_j}.
```

This follows by multiplying the one-step inequalities $2a_i/(a_0+a_1)\ge(v_i/v)(1-\epsilon_d)/(1+\epsilon_d)$. The infinite product is positive. A bounded capital for this guess implies $V(z)<\infty$ at the point on the path: each continuous finite partial sum is bounded by the full conditional mean after averaging on a shrinking cylinder; then let cylinder depth and finally partial-sum length tend to infinity. Thus $S_{m^2}(z)\to0$. The relative gap between successive squares tends to zero, which extends convergence to all $N$.

Enumerate all tests and guesses as described in step 4. Weight test $i\ge1$ by $2^{-i}$. At depth $d$ each individual capital is in $[0,2^d]$, even under a false guess. Truncating the sum after test $J$ therefore has computably bounded error $2^{d-J}$. Approximate the two children's pooled capitals to error $2^{-d-4}$, choose the smaller approximation, and break ties towards the first symbol. Actual pooled capital increases by at most $2^{-d-3}$ at that step, since the two true values average to the current capital. It stays bounded, and so does every positively weighted component. This is a total algorithm, with an effective geometric modulus for its output real. It never tests whether a proposed bound on infinitely many frequencies is valid.

**4. Effective enumeration of local branches.** Enumerate integer polynomials $P(X,Y)$, closed rational rectangles $J\times K$ with nonempty interiors, and positive rational derivative bounds. Require that for every $u\in J$ there is a unique root $y$ in $K$, that this root lies in its interior, that $P_Y(u,y)\ne0$, and that $0<c\le|P_X/P_Y|\le C$ there. These are decidable real closed field conditions, after clearing the denominator. They specify a computable analytic branch $f$ on the interior of $J$. Its values can be enclosed by rational isolation using the same decisions; $C$ supplies a modulus. For every finite code $w$ with $T_w(I)\subset\operatorname{int}J$, enter tests for $g=f\circ T_w$, every $b,h,G$. This $g$ satisfies step 1. A test holds its capital constant until the prefix $w$ is matched, then applies steps 2–3 on the suffix. It stays constant forever on a mismatch. This waiting rule is fair and computable. The enumeration has infinitely many tests already from $f(u)=u$, so finite initial segments can always be obtained.

On the selected path, any enumerated algebraic branch near the resulting $x$ with nonzero derivative is absolutely normal at its value $f(x)$, by the valid guess for each $b,h$ and Weyl's criterion. If $x$ were algebraic, its minimal polynomial as a function of $u$ would have nonzero derivative at $x$ and value zero. Its local chart would then force zero to be normal, a contradiction. Thus $x$ is transcendental. If a transcendental $y$ is algebraic over $\mathbb Q(x)$, choose its primitive irreducible relation $P(x,y)=0$. This polynomial depends on both variables. The resultants in $Y$ of $P$ with $P_Y$ and with $P_X$ are nonzero polynomials in $X$ (characteristic zero and irreducibility; primitiveness removes content). Hence neither derivative vanishes at $(x,y)$. The implicit function theorem gives an enumerated rectangle around this pair after shrinking, and eventually a matching cylinder lies inside it. This proves the theorem. The infinitely many guesses and charts are essential in this proof: existence of decay constants separately for each branch does not supply a computable list of constants.

**Finite certificate.** For $g(z)=z^2,b=2,h=1,N=4$ the script encloses the actual two first-child moments in $[0.092,0.120]$ and $[0.201,0.229]$ by CF cylinder quadrature and rational Taylor bounds. A separate 64-leaf tree checks the exact fair split and its telescoping inequality at every node. These tests exercise parts of the construction; normality follows from the proof across all depths.

## F6. Two tests retaining arithmetic lost in first-order bounds

**Reciprocal Stoneham number (paper proof, conditional cancellation).** Set $\alpha=\sum_{j\ge1}3^{-j}2^{-3^j}$, $t=3^k$, $\alpha_k=U_k/(3^k2^t)$, $U_1=1$. Then $U_{k+1}=3\,2^{2t}U_k+1$, and $U_k$ is coprime to 6. Instead of replacing $1/\alpha$ by $1/\alpha_k$, retain the linear term in the first omitted summand $\varepsilon=3^{-k-1}2^{-3t}$. The resulting rational is

```math
 z_k=\frac1{\alpha_k}-\frac{\varepsilon}{\alpha_k^2}
     =\frac{A_k}{2^t U_k^2},\qquad A_k=3^{k-1}(3\,2^{2t}U_k-1).
```

Here $A_k\equiv-3^{k-1}\pmod{U_k}$, so the square-modulus denominator after $t$ doublings is reduced. Since $\alpha_k\ge1/24$, expansion of $1/(\alpha_k+\varepsilon)$ and the remaining positive tail give

```math
 |1/\alpha-z_k|\le24^3\varepsilon^2+24^2\,2\cdot3^{-k-2}2^{-9t}.
```

Uniformly up to shift $n=6t$, the scaled error is $O(3^{-2k})$. The intervals $[2t,6t)$ partition all integers from 6 onwards. Thus base-two normality of the reciprocal is equivalent to the following short-orbit estimate for every fixed integer $h\ge1$:

```math
 \frac1t\max_{0\le m\le4t}
 \left|\sum_{n=2t}^{2t+m-1} e\!\left(\frac{h A_k 2^{n-t}}{U_k^2}\right)\right|
 \ \longrightarrow\ 0 .
```

Indeed phase errors contribute $o(t)$ per block. Normality makes the difference of every two relevant prefix Weyl sums $o(t)$ uniformly on that block. Conversely, completed block errors sum to $o(t)$ by geometric growth, and the maximum controls the current incomplete block. The extra convergence step gives a lift of the **specific** residue $-3^{k-1}$ to $U_k^2$ and doubles the usable scale for a fixed $U_k$. The orbit is still logarithmically short in the modulus. No cancellation estimate is proved. The distinct constant $C_{3,2}=L_3(1/4)$, with $L_3(z)=\sum_{3\nmid m,\,m\ge1}(1-1/A_3(z^m))$ and $A_3(u)=\sum_{j\ge0}3^{-j}u^{(3^j-1)/2}$, is not this reciprocal; its irrationality remains open. [First-order obstruction and exact definitions](../phase29/challenge-packets/04-reciprocal-stoneham.md)

**Euler's square (conditional frequency gain).** Here $E_2^2=\prod_{k\ge1}(1-2^{-k})^2$. Let $m_i$ be the supported indices of $[q^m]\prod_{j\ge1}(1-q^j)^2$, $m_0=0$, $g_i=m_i-m_{i-1}$, $\sigma_i$ the sign of the coefficient, and $\rho_N=\#\{0<m_i\le N\}/N$. GF-74's beta-sieve constant is $K=K_{1/2}^\beta$, with $1/(4K)$ its lower frequency bound for every constant binary word. Put $H=\lfloor1/(K\rho_N)\rfloor$. For either sign $\sigma$, and every fixed word length $l$,

```math
 \liminf_N f_{d^l,N}(E_2^2;2)
 \ \ge\ \frac1{4K}+
 \liminf_N\frac1N\sum_{\substack{0<m_i\le N\\\sigma_i=\sigma}}(g_i-H)_+ ,
```

where $d=0$ for positive endpoints and $d=1$ for negative ones.

Indeed the quantity GF-43 lower-bounds at each selected endpoint, $w_i H-w_i(H-g_i)_+$, equals $w_i\min(g_i,H)$ for $0\le w_i\le1$. Thus its entire GF-74 lower bound applies already to the **clipped** gap sum. Take the fixed scaled cutoff $1/K$, first pass to the sieve limits at $\theta<1/2$, and then let $\theta\uparrow1/2$ in the quadratic $t/2-K_\theta^\beta t^2/4$. Restore the discarded positive part exactly, then use GF-29's sign-to-word transfer. In particular, if at least $(\eta+o(1))N\rho_N$ endpoints of a specified sign have $g_i\ge(1/K+v)/\rho_N$ on all large prefixes, with $v,\eta>0$, the additive gain is at least $v\eta$. The GF-74 Jacobsthal model has every positive-ending normalized gap at most $1/K$, hence zero overshoot for that sign. Fixed unweighted sign balance and upper gap moments supply no lower mass for this tail. The finite integers in the script check clipped versus excess mass against the actual signed coefficients. [Endpoint inequality](../phase25/euler-square-and-theta-powers.md) · [Beta sieve and sharpness model](../phase28/modular-reciprocal-boundaries.md)

## Reproduction

Run `python -B scripts/phase30_frontier_applications.py` from the repository root. It uses standard-library integer and rational arithmetic and the repository's pentagonal coefficient routine. The same script ran on native Windows and Hail with identical output. The F6 sample uses t=1/2, giving the same integer cutoff H=1 as t=1/K at N=6000. Its decomposition checks a finite overshoot; positive limiting overshoot remains open. The F1 check uses a deliberately fixed shift cutoff of four; numerical measurements there do not estimate the Gaussian limit. The F5 finite quadrature tests the first split of a single truncated Weyl observable. The countable selection procedure is specified in the proof. [Exact checks](../../scripts/phase30_frontier_applications.py)
