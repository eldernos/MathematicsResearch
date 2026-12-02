# Phase 38 Wave I, Track I · Cyclotomic spectra, dense remainders and reciprocal tests

**Paper proof.** A single-prime infinite cyclotomic family with bounded integer coefficients realizes every real pair $0<\alpha<\beta<1$ with $\beta/(1-\beta)\le p\alpha/(1-\alpha)$, including irrational pairs and equality in the odds bound. The proof controls every cutoff, including activation windows. A separate square-packet arithmetic construction realizes every $0<\alpha\le\beta<1$, in particular equal dimensions, and gives exact word-frequency and discrepancy laws. A two-component remainder built from valuation classes on square intervals transfers power-saving prefix discrepancy despite having full digit support and no fixed finite grid carrying almost all its phases.

The cubic-character calculation reduces the signed isolation question to finitely many cube-free shell labels with a controlled discarded mass. For the reciprocal problems, the actual Stoneham inverse admits a quadratic early-half reduction in real phase, the integer Lambert lag recurrence gives a one-sided real enclosure, and a gap of 150 in the weighted three-cube series improves the finite denominator exclusion. The effective cap-two lower bound below concerns a pair of nearby window lengths. Cross-model review is not independent human peer review. The asymptotic deductions are paper proofs, and the replay certifies finite instances by exact arithmetic.

## I1. Infinite cyclotomic series and equal dimensions

### I1.1 An exact denominator for the persistent series

**Paper proof.** Fix a radix $b\ge2$, an odd prime $p\nmid b$, and $o=\operatorname{ord}_p b$. For $m$ a multiple of $o$, put $A_m=\sum_{j\ge0}p^{-j}b^{-mp^j}$. Use blocks at scales $S_i=p^{L_i}$, with $L_{i+1}\ge L_i+2$. In each block take $2r$ strictly increasing exponents $m\in(S_i/p,S_i)$ divisible by $o$ and prime to $p$. The same finite $r$ is used in every block. These exponents are $p$-independent. Form $U=(p-1)\sum_m c_m A_m$ with the following integer weights. Take partial sums of the weights in block $i$ starting at zero, equal to $p$ at odd stages, $p+1$ at interior even stages, and $p-1$ at the last stage. The weights are the consecutive differences, of absolute value at most $p$. The series converges absolutely.

Let $P_n$ be the completed prefix of $b^nU$ and $d_m=\max\{j:mp^j\le n\}$ for each active $m$. It has denominator a power of $p$, and

$$
P_n\equiv -b^n\sum_{m\le n}c_m p^{-d_m}\pmod{\mathbb Z}.
\tag{1}
$$

Indeed $b^{-mp^j}\equiv1\pmod{p^{j+1}}$ in $\mathbb Z_p$ by lifting the exponent. Each difference on replacing $b^{-mp^j}$ by 1 in the completed sum is $p$-integral, hence integral since its only possible denominator prime is $p$. Also $(p-1)\sum_{j=0}^{d}p^{-j}=p-p^{-d}$. This derives (1) using the actual coefficients at every cutoff.

Write $n=p^s t$ with $1\le t<p$. For a settled block $L_i\le s$, put $k=s-L_i$. Its depth is $k$ before the switch $t=pm/S_i$ of an exponent, and $k+1$ afterward. If $Q_j$ is the weight partial sum after the $j$-th switch, the block's sum in (1), before multiplying by $-b^n$, is

$$
(p-1)p^{-k-1}(p-Q_j).
\tag{2}
$$

It vanishes on $R_i=\bigcup_{a=1}^{r}[pm_{2a-1}/S_i,pm_{2a}/S_i)$. Outside $R_i$ its reduced denominator is $p^k$ before the first switch and $p^{k+1}$ on every other nonresonant stage. Before settlement all active exponents in the new block have depth zero, so their contribution is integral. At each $n$ the first settled block with $t\notin R_i$ has the strictly largest denominator exponent among nonresonant blocks when that exponent is positive. If its exponent is zero, all contributions are integral. This proves the denominator statement through activation, including the positions between the first new exponent and $S_i$. [Phase 36 path lemma](../phase36/w1-spectra-transfer-sonnet.md#h3-which-pairs-occur) · [Phase 37 transition and aggregation hypotheses](../phase37/w1-cyclotomic-transfer-sonnet.md#3-track-i3-infinite-combinations-irrational-pairs-and-equal-pairs)

### I1.2 Cancellation across switches and realization

**Paper proof.** Suppose $R_i$ decrease to a finite union of runs $R$ up to its endpoints. Let $r_0$ be a noninteger rational with denominator prime to $b$, and let $\nu$ be the uniform law on its periodic orbit. Let $\zeta_N$ be the fraction of $1\le n<N$ with $n/p^{\lfloor\log_p n\rfloor}\in R$, normalized by $N$. For every fixed word $w$,

$$
f_w(N;U+r_0)=(1-\zeta_N)b^{-|w|}+\zeta_N\nu[w]+o(1),
\qquad
D_N(U+r_0;b)=\zeta_N D(\nu)+o(1).
\tag{3}
$$

Here and below discrepancy uses arcs on the circle, equivalently the usual unanchored interval discrepancy. The proof of the distribution on the nonresonant part uses the following elementary completion estimate. For any fixed integer base $B$ prime to $p$, a unit $a\bmod p^d$ and an interval of any length, the sum of $e(aB^j/p^d)$, where $e(z)=\exp(2\pi iz)$, is $O_{B,p}(\sqrt{p^d}\log(2p^d))$ for sufficiently large $d$. To see this, let $o_B=\operatorname{ord}_p B$, $\lambda=v_p(B^{o_B}-1)$, and $v=\lceil d/2\rceil$. Split $j$ modulo $o_Bp^{v-\lambda}$. In each progression the binomial expansion is linear modulo $p^d$, giving a geometric sum with ratio $e(aB^{j_0}u/p^{d-v})$ for one fixed $p$-unit $u$. As $j_0$ varies the residues $B^{j_0}\bmod p^{d-v}$ repeat at most $p$ times by lifting the exponent. Summing the geometric bound $O(\|aB^{j_0}u/p^{d-v}\|^{-1})$ gives the estimate. A fixed nonzero frequency is handled by reducing the modulus by its $p$-valuation.

There are $O(\log^2(2N))$ exponent events $mp^j\le N+O(\log N)$. On any interval between events, (1) evolves by multiplication by $b$, with modulus at most $pN$. Split additionally at normalized $R$ or $R_J$ boundaries, at an extra cost $O(r\log N)$. Fix $J$, restrict to normalized $t\notin R_J$, and discard the finitely many early scales where the first $J$ blocks are not settled. By (2) the first nonresonant block has index at most $J$, so its depth tends to infinity, including at activation of all later blocks. On each subinterval use completion, also after splitting into residue classes modulo the period of $r_0$. The same argument works on each fixed arithmetic progression of starts by replacing $b$ with a fixed power. The total for any fixed nonzero character is $O_{J,b,p,h,r_0}(\sqrt N\log^3(2N))$, before the contribution of tails. The normalized measure of $R_J\setminus R$ bounds its upper cutoff density by $O_p(|R_J\setminus R|)$. Its measure tends to zero as $J\to\infty$. This gives aggregated cancellation without a short-cell assumption.

Discard starts within $K=\lfloor\log_b N\rfloor$ positions before an exponent event, at cost $O(K\log^2(2N))$. Elsewhere $b^nU-P_n=O_{b,p}(b^{-K})$ by bounded coefficients and distinct exponents, so the tail contributes $o(N)$ to each character sum. On $R$ all settled contributions are integers by nesting. Counting each residue class of the period of $r_0$ on the normalized runs gives the expected proportions up to $O(\log N)$. The periodic orbit stays off all radix-cylinder boundaries. These facts prove the word law. They also prove the discrepancy law uniformly in arcs. The Haar part has uniform arc-count error $o(N)$ by a finite mesh, and the near-atom observations can be sandwiched by enlarging or shrinking an arc by their maximum phase error. In the reverse comparison, sandwich the target atoms by arcs enlarged or shrunk in the observed law. This avoids any continuity assumption for discrepancy at atomic measures.

The resonant cutoff function is

$$
\zeta_R(t)=\frac{|R|/(p-1)+|R\cap[1,t)|}{t}.
\tag{4}
$$

Counting whole shells and the last partial shell gives $\zeta_N=\zeta_R(N/p^{\lfloor\log_p N\rfloor})+O_r(\log(2N)/N)$. To prescribe extrema $1-\beta,1-\alpha$, use the Phase 36 run geometry over the reals. In the tight odds case it is a single run. Rotate the logarithmic scale so a gap contains the seam. Scaling the full $p$-periodic pattern in the positive real line just reparametrizes (4), preserving both extrema. Approximate each left and right endpoint strictly from outside by grid locations $pm/S_i$, where $o\mid m$ and $p\nmid m$. By taking $L_i$ large enough these approximations are nested, retain the same number of runs, and converge to the specified endpoints. For computable endpoints use successively narrower rational enclosures and search for strict gaps at each step. This includes computable irrational examples, such as the single run $[4/3,\sqrt5)$ at $p=3,b=2$. Its extrema in (4) are $(\sqrt5-4/3)/(2(4/3))$ and $3(\sqrt5-4/3)/(2\sqrt5)$.

For entropy, use empirical distributions of aligned words of fixed length $\ell$. The same cancellation on the stride $\ell$ yields the uniform part at weight $1-\zeta_N$ up to $o_\ell(1)$. The resonant word distribution is supported on at most the period $\pi$ of $r_0$, even when the stride sees only some of the periodic phases. Entropy concavity and the entropy of a binary mixture sandwich the base-$b$ entropy between $(1-\zeta_N)\ell-o_\ell(1)$ and $(1-\zeta_N)\ell+\log_b(2\pi)+o_\ell(1)$. Divide by $\ell$ and use the lower and upper aligned block entropy characterizations. The dimensions are exactly $(\alpha,\beta)$. **External input:** the aligned block entropy characterizations. [Bourke–Hitchcock–Vinodchandran, §5.3](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf)

Taking $r_0$ from an order-$L$ de Bruijn cycle realizes exact order $L$. Equation (3) gives $D^-=(1-\beta)D(\nu)$, $D^+=(1-\alpha)D(\nu)$ and the complete word-frequency cluster intervals, including the order-$L+1$ deviations. Thus the Phase 37 (TW) and (AG) inputs are discharged for this bounded-weight nested family, including on the sharp odds boundary. For this family BA-79 still excludes a nontrivial equal pair, since a constant curve (4) forces $\mathbf 1_R=\zeta_R$ almost everywhere. [GF-190 order and discrepancy formulas](../phase37/w1-cyclotomic-transfer-sonnet.md#2-track-i2-exact-discrepancy-spectra-and-realizable-tuples)

### I1.3 Equal dimensions by square packets

**Paper proof.** For any specified $0<\alpha\le\beta<1$, partition digit positions into $[j^2,(j+1)^2)$, $j\ge1$, of length $2j+1$. Use the first $a_j$ positions of packet $j$ for a uniform digit source and the remainder for the digits at the same absolute indices of a fixed periodic expansion $r_0$. When $\alpha=\beta$, set $a_j=\lfloor(2j+1)\alpha\rfloor$. For $\alpha<\beta$, use that formula with the alternating values $\alpha,\beta$ on eras of indices $2^{2^i}\le j<2^{2^{i+1}}$. Finitely many early choices do not matter. For computable real parameters one may take rational approximations within $1/j$ before flooring, which avoids deciding equality with a rational. The cumulative active fraction $a(N)$ has cluster interval $[\alpha,\beta]$. Rounding costs $O(\sqrt N)$ positions and the partial last packet costs $O(\sqrt N)$, while each era dominates all prior eras at its end. Consecutive values of $a(N)$ differ by $O(1/N)$.

For the uniform source in packet $j$, use an order-$r$ de Bruijn cycle repeated $r!$ times and followed by one zero, then repeat this modified cycle periodically until $a_j$ positions have been filled. Take the largest $r\ge1$ with $b^r r!+1\le\sqrt j$, using arbitrary digits at early packets with no such $r$. The period $P=b^r r!+1$ is prime to each stride $\ell\le r$. In one period its cyclic $\ell$-word counts differ from the uniform target by $O(\ell)$ in total variation of counts, since inserting the zero changes only words crossing its location and introduces one new start. Along stride $\ell$, a full period visits the same starts once. For each fixed $\ell$ the partial periods contribute $O_\ell(\sum_{j\le\sqrt N}\sqrt j)=o(N)$, the per-period errors give $o_\ell(N)$ since $P\to\infty$, and packet or active/inactive seams cost $O_\ell(\sqrt N)$ starts.

It follows by the same entropy sandwich that the radix digits of this explicit **non-cyclotomic** arithmetic series $\sum_{n\ge1}d_n b^{-n}$ have dimensions $(\alpha,\beta)$. For full overlaps the fixed-period contribution is $(1-a(N))\nu[w]$. Tightening the inactive comparison to any fixed number of digits and then letting that number grow gives $D_N=(1-a(N))D(\nu)+o(1)$ by the arc sandwich. For instance $b=2,\ r_0=1/5$ gives an equal pair $(2/5,2/5)$ with exact order 2 and $D^-=D^+=6/25$. The same construction with $\alpha=\beta=\sqrt2/2$ gives an irrational equal pair. This realizes the equal spectrum through a non-cyclotomic square-packet exponent schedule; the equal-pair question within coupled persistent $p$-independent cyclotomic series (`I3.3` / `BA-79`) remains **Open**. Abstract realizability of finite-state dimension pairs is classical (Eggleston-type density-$\alpha$ free-digit constructions and the strong-dimension framework of Athreya–Hitchcock–Lutz–Mayordomo, `arXiv:cs/0211025`, per `R1-Sonnet` T-M1). The new content here is the explicit packet formula with simultaneous exact word-frequency and discrepancy laws.

### I1.4 Mixed primes and exact spectrum-preserving maps

**Paper proof.** For (3), the maps $x\mapsto b^k x$ preserve the full tuple by deletion of finitely many starts. If the atom denominator is $d$, an integer map $x\mapsto ax+c$ with $c\in\mathbb Z[1/b]$ and $a\equiv b^j\bmod d$ preserves the tuple as well. Multiplication by $a$ carries Haar to Haar and permutes the atom orbit, and the additional phase from $c$ vanishes after a finite shift. The reflection $x\mapsto -x$ preserves the dimensions and discrepancy and permutes word coordinates by digit complementation. More generally the same frequency and discrepancy formulas hold for integer $a\ne0$ with $ar_0$ noninteger, replacing $\nu$ by the orbit law of $ar_0$. These exact distribution statements strengthen dimension invariance for the specified orbits. [Rational-affine dimension invariance](https://www.cs.ucdavis.edu/~doty/papers/fsdra-icalp.pdf)

On an NN cell for primes $p\ne q$ the fixed-frequency problem is a multiplicative-orbit sum modulo $M=p^d q^e$ with unit numerator at sufficiently large depths. The subgroup generated by $b$ has bounded index in $(\mathbb Z/M\mathbb Z)^\times$. Indeed each local order has bounded index by lifting the exponent, and the gcd of the two local orders is bounded in terms of $b,p,q$. Completing in the time variable gives $O_{b,p,q,h}(\sqrt M\log(2M))$. For the complete twisted sums, extend a character of the cyclic subgroup to the ambient finite abelian group and average its extensions. Each ambient Gauss sum factors over the two prime powers, and for primitive additive frequency each local factor has modulus at most the square root of its modulus. For this last bound, an imprimitive multiplicative character at depth at least two gives zero by summing over the last digit, and in the primitive case squaring and using additive orthogonality gives the modulus. Strip the fixed $p,q$-valuations of the frequency first. Fourier completion costs the harmonic sum of the interval kernel, and complete periods, when present, contribute at most their number times the complete untwisted bound. In particular when both reduced depths tend to infinity, the complete untwisted sum vanishes because the subgroup index is bounded and all extensions of its trivial character factor through bounded local depths.

Consequently the NN cancellation follows for a sequence of collective cells with at most $C_N$ intervals through cutoff $N$, with reduced depths tending to infinity outside $o(N)$ positions, and with $C_N\sqrt{M_{\max}}\log(2M_{\max})=o(N)$, where $M_{\max}$ bounds their moduli. This applies when one modulus is subcritical by enough powers of $\log N$ and the other is $O(N)$. The genuine two-fixed-prime NN cells of Phase 37 permit both moduli of order $N$. In that case this estimate leaves cancellation **Open**. [Two-prime bracket](../phase37/w1-cyclotomic-transfer-sonnet.md#i42-two-primes-and-composite-moduli)

## I2. Weighted transfer for a dense arithmetic remainder

### I2.1 Joint compression and an entropy budget

**Paper proof.** On a window $u\le n<u+N$, choose representatives $g(n)$ on a retained set of starts, so that the circle distance between $T^{n+j}z$ and $T^jg(n)$ is at most $\epsilon$ for $j<M$, where $T(x)=bx\bmod1$. This is the approximation used in GF-192. Its proof applies to these representatives without requiring them to be literal digit words. For the retained labels of masses $\pi_g$, the bound is

$$
D_{u,N}(y+z)
\le 2\epsilon+\sum_g\sqrt{\pi_g}\sqrt{C_b/M+4b^M D_{u,N}(y)/((b-1)M)}
+\pi_{\rm bad}+M/N .
\tag{5}
$$

To compress components $z_i$ jointly, choose $g_i$ with errors $\epsilon_i$ on each leg and use $g=\sum_i g_i$, with $\epsilon=\sum_i\epsilon_i$. Use the actual joint occurrence weights. Merging several tuples into one representative can only decrease the sum of square root masses. This also gives a multiscale bound by adding the errors of the chosen approximations, and permits exact carries between components because the approximation takes place on the circle. In the proof of (5) the summand may be replaced by $\pi_g\sqrt{\operatorname{Var}(F_g\mid g)+(\mathbb E(F_g\mid g))^2}$ for the appropriate enlarged or shrunk arc, where $F_g$ is the centered length-$M$ orbit average from GF-192 and moments are empirical over the starts of that label. This can improve the bound when a separate conditional moment estimate is available. The conditional squared mean must be included.

If a label distribution has Shannon entropy $H$, using natural logarithms, retain labels of mass at least $M^{-\delta}$ for $0<\delta<1$. The discarded mass is at most $H/(\delta\log M)$ and the square root budget is at most $M^{\delta/2}$. Thus $H=o(\log M)$ is sufficient when $M\to\infty$, $b^M D_{u,N}(y)=O(1)$, and the other errors vanish. The same argument can be applied after a first discard, conditioning on the retained starts. All bounds use the occurrence distribution from the actual window. [GF-192 weighted transfer](../phase37/w1-cyclotomic-transfer-sonnet.md#k1-beating-the-full-language-union-bound-by-occurrence-weights)

### I2.2 An explicit full-support example

**Paper proof.** For $b\ge4$ set $z=\sum_{n\ge1}d_n b^{-n}$ with

$$
d_n=1+\mathbf1_{\,2v_2(\lfloor\sqrt n\rfloor)+3\mid n}
       +\mathbf1_{\,v_3(\lfloor\sqrt n\rfloor)+2\mid n}.
\tag{6}
$$

On the square interval $[l^2,(l+1)^2)$ this has type $(j,k)=(v_2(l),v_3(l))$. The two indicator components have joint period $P_{jk}=\operatorname{lcm}(2j+3,k+2)$. A start with its next $W=M+K$ digits within this interval has a representative determined by the type and its absolute phase modulo $P_{jk}$, with error at most $b^{-K}$ through $M$ shifts. Discarding starts across square boundaries costs $O(W\sqrt N/N)$ on prefixes.

For $Q=2^j3^k$, the total type mass on a prefix is $O(Q^{-1})$, uniformly in $j,k,N$. The count is bounded by $\sum_{l\le\sqrt{N+1},\,Q\mid l}(2l+1)=O(N/Q)$ when $Q\le\sqrt{N+1}$, and otherwise it is zero. By Cauchy–Schwarz inside the type, the square root budget summed over all retained labels is at most

$$
C\sum_{j,k\ge0}\sqrt{(2j+3)(k+2)}\,2^{-j/2}3^{-k/2}<\infty .
\tag{7}
$$

In particular a principal part with $D_N(y;b)=O(N^{-\kappa})$ for $\kappa>0$ gives $D_N(y+z;b)=O((\log N)^{-1/2})$. Use $M=K=\lfloor(\kappa/2)\log_b N\rfloor$ in (5). The nonzero digit positions in (6) are all positions. Moreover the asymptotic mass of any fixed type $(j,k)$ is $1/(3\cdot 2^j3^k)$, by inclusion–exclusion on the weighted multiples $l$. For $k=0$ the digit 3 occurs exactly once per period $2(2j+3)$, so the minimal periods are unbounded. For every fixed finite grid choose a $k=0$ type whose orbit includes a point off that grid. Its phase has positive prefix density and is separated from the grid by fixed positive circle distance, after the $o(N)$ boundary starts are removed. Hence approximation by any fixed grid to a shrinking error on density-one starts fails. The rate proved here is for prefixes. Formula (5) gives moving-window transfer whenever the local phase budget and seam count meet its hypotheses.

For a concrete normal sum in every $b\ge4$, take $y=(p-1)A_o$ for any odd prime $p\nmid b$. The single-exponent version of (1) gives a unit numerator modulo $p^d$ at depth $d$. Uniformly for $1\le h\le N^{1/4}$, the positions where $d-v_p(h)$ is too small for completion number $O_{b,p}(h)$. The other $O(\log N)$ constant-depth intervals obey the completion estimate of I1.2 with constants independent of the reduced unit frequency. Discarding $O(\log^2 N)$ starts near exponent events makes the true tail $O(N^{-3})$ elsewhere. This bounds the unnormalized character sum by $O_{b,p}(\sqrt N\log^2(2N)+h)$. The Erdős–Turán inequality with cutoff $\lfloor N^{1/4}\rfloor$ now gives $D_N(y;b)=O_{b,p}(N^{-1/4})$, so $y+z$ is $b$-normal with the stated logarithmic prefix rate. For instance in base four one may take $p=3,o=1$. **External input:** the discrepancy inequality. [Erdős–Turán, Theorem I](https://users.renyi.hu/~p_erdos/1948-02.pdf)

## I3. Cubic signs after regrouping

**Paper proof.** Work with an order-three character modulo 7 or 9. The unit group modulo 3 has order two. Let $\mathcal P_{\rm ns}$ be the unramified primes with $\chi(p)\in\{\omega,\omega^2\}$, and $\mathcal D$ the positive integers generated by these primes. If $n=d^3m$ with $v_p(m)\le2$ for every $p\in\mathcal P_{\rm ns}$, this factorization is unique with $d\in\mathcal D$. Set $f(n)=(1*\chi)(n)$, and $g(m)=f(m)$ on the nonsplit cube-free kernel and zero elsewhere. At $p\in\mathcal P_{\rm ns}$ the exact generating factor is

$$
\frac{1}{(1-X)(1-\chi(p)X)}
=\frac{1-\overline{\chi(p)}X}{1-X^3}.
\tag{8}
$$

Thus $f(n)=g(m)$ and, on its support, the sign-parity factor of GF-191 is $(-1)^{\omega_{\rm ns}(m)}$, counting the nonsplit primes of the kernel. Split and ramified prime factors are unchanged. For $|z|<1$, writing $F(z)=\sum_n f(n)z^n$ and $G(z)=\sum_m g(m)z^m$ gives the exact analytic regrouping and inversion

$$
F(z)=\sum_{d\in\mathcal D}G(z^{d^3}),\qquad
G(z)=\sum_{d\in\mathcal D}\mu(d)F(z^{d^3}).
\tag{9}
$$

Coefficientwise finite sums prove the identities, and $|f(n)|\le \tau(n)$ proves absolute convergence. Both integral projections commute with (9).

On the prefix cut sample of GF-191, replacing the arrival stream by shells $d\le D$ changes a bounded first-arrival test on a slab of length $Rk$ by $O(R/D^2)$ in the upper limit over the cut horizon. Each source whose removed shell has $d>D$ affects only cuts seeing its arrival in the slab, at most $\lfloor Rk\rfloor+1$. The starts $kn+O(\log n)$ in the sampled horizon have $n\le N/k+O_{k,R}(\log N)$, and the number of these removed sources is at most $(N/k+O_{k,R}(\log N))\sum_{d>D}d^{-3}$. Kept sources have exactly the original coefficients, positions and signs. In particular the unsigned isolation estimates can still be used after this replacement, with this explicit error for bounded tests. It suffices for the missing signed estimate to control first-arrival parity for the finitely labelled stream, where the anchor's remaining omitted parity is a squarefree nonsplit-prime count. The competitor stream still involves all the retained labels jointly.

**Paper proof (limitation).** The squarefree kernel already carries opposite signs in the same fixed residue class, so removing arbitrarily many cube shells alone cannot yield sign-free regrouping. For any fixed enlarged modulus $D_0$ divisible by the conductor, choose a unit residue $a$ with $\chi(a)=\omega$. Two distinct primes in class $a$ and one in $a^2$, all above any fixed cap, give a product and a single prime congruent modulo $D_0$. Both lie in the $d=1$ shell, with coefficients $\omega$ and $-\omega$ by (8). The prime choices use Dirichlet's theorem (**External input**). Finite examples are $3\cdot17$ and 23 for modulus 7, and $2\cdot11$ and 13 for modulus 9. This is a restriction on residue and cube-shell descriptions. The signed isolation limit for the actual stream remains **Open**, including the omitted squarefree parity against the competitor void event. [GF-191 signed isolation and BA-78](../phase37/w1-pointprocess-reciprocal-sol.md#j3-the-cubic-phase-parity-and-the-signed-isolation-estimate)

## I4. Cap-two discrepancy, Euler-square signs and reciprocals

### I4.1 A logarithmic lower bound at two nearby window lengths

**Paper proof using GF-179.** Let $y$ be a transcendental scalar in the selected cap-two field, and define $\mathcal D_T(M)=\max_{0\le n\le T-M}D_{n,M}(y;b)$. For all large $T$ there is an $L=L(T)=\tfrac12\log_b T-O_{y,b}(\log_b(2+\log\log(4T)))$ with the following bound for every $1\le M\le T/4$:

$$
\max\big(\mathcal D_T(M),\,\mathcal D_T(M+L)\big)
\ge \frac{(1-1/b)L}{2(M+L)}.
\tag{10}
$$

For an explicit choice set $L=\lfloor\log_b\sqrt{T/(1+\log\log(4T))}\rfloor-c$, with $b^c>16(C_{y,b}+1)$ for a valid GF-179 bound on the middle-quarter cylinder counts. The GF-179 interval estimate on cuts between $T/4$ and $T/2$ guarantees a start $a$ there with word $0^L$. Test the arc $[0,1/b)$. The centered count on $[a,a+L)$ is $(1-1/b)L$, the difference of the centered counts on $[a,a+L+M)$ and $[a+L,a+L+M)$. At least one of the two counts has absolute value at least $(1-1/b)L/2$. Both windows are within the horizon. This gives an absolute $\Omega_{y,b}(\log T)$ lower bound at one of two lengths, even for $M\gg\log T$. The regime $M\le c_0\log_b T,\ c_0<1/2$, already has worst-window discrepancy tending to one by the zero-run argument. The numerical onset for (10) inherits the GF-179 calibration (**Conditional** for the numerical constants). A square-root-scale lower bound on the selected field at a prescribed larger length remains **Open**. [GF-179 effective constants](../phase36/w1-cap2-reciprocal-sol.md#constants-and-the-single-numerical-calibration) · [Phase 37 zero-run argument](../phase37/w1-pointprocess-reciprocal-sol.md#l1-logarithmic-discrepancy-barriers-on-the-selected-cap-two-field)

### I4.2 Real reduction of the first half of the Stoneham packet

**Paper proof.** Retain $t=3^k$, $B=2^t$, and $a=U/(tB)$ for the $k$-th truncation of $\alpha(2,3)$, with $k\ge2$. Put $q=3B^2U+1,\ Q=U^3$, and take the actual quadratic reciprocal numerator $A=(t/9)((q-1)^2-(q-1)+1)$ from Phase 37. The exact identity $qA=3tB^6Q+t/9$ also gives the real decomposition

$$
\frac{A}{Q}
=\underbrace{\frac{tB^4}{U}-\frac{tB^2}{3U^2}}_{J_k}
+\frac{t}{9U^3}.
\tag{11}
$$

Since $U\ge tB/24$, the sum of the last correction after $j=0,\ldots,3t-1$ doublings is at most $1536/t^2$. The genuine phase $B^3/\alpha(2,3)$ differs from $A/Q$ by $O(1/(tB^6))$ in the real line. This follows by the exact inverse identity, the comparison with $3tB^6/q$, and the Stoneham tail after the $(k+1)$-st term. Over all $6t$ shifts, the resulting summed phase error is $O(1/t)$.

Consequently for each fixed $h\ne0$ every prefix in the **first half** of the exact reciprocal packet is within $O_h(t^{-2})$ in Weyl sum of the orbit starting at $J_k$, whose reduced denominator is $U^2$. Over the **second half**, the exact phase at its start is $B^3J_k+tB^3/(9U^3)$ with total comparison error $O_h(1/t)$ over that half. Uniform $o(t)$ on all actual packet prefixes is equivalent to uniform $o(t)$ for the prefixes of these two specified real phase sequences, each of length $3t$. The estimates use $|e(hu)-e(hv)|\le2\pi |h||u-v|$, and subtracting the sum over the first half isolates each later prefix. Thus the cubic term can be removed for half the packet in the actual fixed-frequency problem. The second half still sees that term, and neither reduced Weyl problem has a cancellation estimate here. Fixed-frequency cancellation and normality of the reciprocal remain **Open**. [Actual full inverse and BA-74](../phase37/w1-pointprocess-reciprocal-sol.md#l2-real-localization-of-the-actual-reciprocal-stoneham-lift)

### I4.3 Euler-square overshoot and a sign-changing arithmetic map

**Paper proof using the GF-187 gap moment and sign balance.** Write $m_i$ for supported degrees of $E(q)^2$, $g_i=m_i-m_{i-1}$, $S=\#\{0<m_i\le N\}$, $\rho=S/N$, and $Y_i=\rho g_i$. Fix $1<\gamma<3/2$ and a uniform upper bound $C_\gamma$ for $S^{-1}\sum_i Y_i^\gamma$. With GF-187's notation $V_{\sigma,N}(u)$, for every fixed $0\le u<1$,

$$
\liminf_N\sum_{\sigma=\pm}V_{\sigma,N}(u)
\ge \left(\frac{1-u}{C_\gamma^{1/\gamma}}\right)^{\gamma/(\gamma-1)}.
\tag{12}
$$

In fact $S^{-1}\sum_iY_i=m_S/N\to1$. The contribution from $Y_i\le u$ is at most $u$, and Hölder bounds the rest by $C_\gamma^{1/\gamma}(\sum_\sigma V_{\sigma,N}(u))^{1-1/\gamma}$. For a single sign the same argument with $S_\sigma/S\to1/2$ and GF-74's mass lower bound $c_*=1/(4K)$ yields $((c_*-u/2)/C_\gamma^{1/\gamma})^{\gamma/(\gamma-1)}$ for $0\le u<2c_*$. Thus the combined void mass is positive even above the sieve threshold $1/K$. The separate uniform sign bounds reach smaller cutoffs.

There is also an arithmetic inequality between marked gaps. In CM indices the support is closed under multiplication by 13 and the prime 13 has negative sign, since $13=4\cdot1^2+9\cdot1^2$. In degree indices an endpoint $m$ maps to $13m+1$, with opposite sign. The immediately preceding supported degree maps to a supported predecessor, so $g(13m+1)\le13g(m)$. In particular voids at endpoints divisible by 13 in CM indices, at physical cutoff $H$, inject into opposite-sign voids at threshold $H/13$ at the earlier horizon $\lfloor(N-1)/13\rfloor$, excluding the one image of $m=0$. The inequality gives a reduced cutoff on a specific endpoint class. **Open:** a positive lower void mass for each prescribed sign above the GF-187 threshold. [CM support and prime signs](../phase25/euler-square-and-theta-powers.md#1-the-signed-gaps-in-eulers-square) · [GF-74 bound](../phase28/modular-reciprocal-boundaries.md#L31) · [GF-187 threshold](../phase36/w1-cap2-reciprocal-sol.md#k2-the-euler-square-sign-conditioned-gap-threshold)

### I4.4 A real enclosure from the integer reciprocal Lambert lags

**Paper proof.** Write $d_j=(3^j-1)/2$, $A_J(z)=1+\sum_{j\le J}3^{-j}z^{d_j}$, and $\mathcal A_J(X)=A_J(3X)$. Let $\mathcal H_J=1/\mathcal A_J$ be the formal inverse over the integers. The full integer lag recursion has $h_0=1$ and $h_r=-\sum_{j:\,d_j\le r}3^{d_j-j}h_{r-d_j}$. Its changes under restoring a lag satisfy

$$
\mathcal H_J-\mathcal H_{J+1}
=3^{d_{J+1}-(J+1)}X^{d_{J+1}}\mathcal H_J\mathcal H_{J+1}.
\tag{13}
$$

This identity follows by formal multiplication and compares the full integer coefficients at all indices. For the real values $C^{[J]}=\sum_{3\nmid m}(1-1/A_J(4^{-m}))$, the correction $C_{3,2}-C^{[J]}$ admits a signed archimedean enclosure. Let $d=d_{J+1}$, $s=3^{-(J+1)}$, and set

$$
L_J=s\sum_{3\nmid m}\frac{4^{-md}}{A_J(4^{-m})^2}.
$$

Then

$$
L_J-\frac{9s^2}{4(4^{2d}-1)}
\le C_{3,2}-C^{[J]}
\le L_J+\frac{s}{2(4^{3d+1}-1)}.
\tag{14}
$$

At $z=4^{-m}$ the first omitted lag is $u=sz^d$ and the later ones total at most $v=\tfrac12sz^{3d+1}$, since $d_{J+2}=3d+1$. The exact real inverse difference is $\Delta/(A_J(A_J+\Delta))$ with $u\le\Delta\le u+v$, so it is between $u/A_J^2-(9/4)u^2$ and $u/A_J^2+v$. Sum and bound by geometric series over all $m\ge1$. In particular the $m=1$ term of $L_J$ gives the leading correction, with error $O(s4^{-2d})$. If the outer sum for $C^{[J]}$ is truncated at $M$, its omitted part is in $[0,4^{-M}/6]$. Thus (14) supplies one-sided real rational enclosures using finite exact lags and outer sums. **Open:** integer linear forms $q_i C_{3,2}-p_i$ with positive absolute value tending to zero, and irrationality of $C_{3,2}$. [The Lambert representation and GF-67 integer recurrence](../phase28/reciprocal-stoneham-periodicity.md#c3-the-lambert-function-and-the-value-at-14) · [Previous real enclosure](../phase33/reciprocal.md)

### I4.5 A 150-column weighted-cube gap and a smaller asymptotic target

**Finite certificate.** For $Y=C_1(3)^3=\sum_m c_m4^{-m}$, with $c_m$ the positive weighted count of ordered triples from GF-191, the degrees $M=22\,770\,965$ and $M+150$ are consecutive on the support. The reduced denominator of $\sum_{m\le M}c_m4^{M-m}$ is $3^{12}=531441$. The verifier sums the exact tail through $M+188$ and bounds the remaining tail with $c_m<m$, since the first two coordinates determine the third and have at most $\lfloor m^{1/3}\rfloor^2$ possibilities. It computes $\lfloor1/(3^{12}T_{\max})\rfloor$ as

    638840428299185940415582106972432955424631737702190169290807771013145605191328753969

For any positive integer $v$ through this bound, integrality of $vY$ would make $v3^{12}(4^MY-\sum_{m\le M}c_m4^{M-m})$ an integer strictly between 0 and 1. The script verifies the gap by unordered enumeration with multiplicities $1,3,6$ and independently by testing the short interval against a cube lookup. It accumulates the prefix residue modulo a common power of three using the modular factors $4^{-x^3},4^{-y^3},4^{-z^3}$ and the exact weights. This supersedes the finite denominator threshold in GF-191 for the same value. [Previous 100-column certificate](../phase37/w1-pointprocess-reciprocal-sol.md#l3-a-larger-rational-exclusion-for-the-actual-weighted-cubic-value)

**Paper proof.** The actual coefficients obey $c_m=O_\epsilon(m^{1/3+\epsilon})$ for every $\epsilon>0$. After fixing $x\le m^{1/3}$ write $m-x^3=(y+z)(y^2-yz+z^2)$. Each divisor $y+z$ gives at most two ordered pairs since it determines $yz$. Use the elementary divisor bound and the weights at most one. The reduced denominator $3^{e_M}$ of the prefix is at most $M$: in each triple through $M$, $3^{v_3(x)}\le x\le M^{1/3}$, and similarly for $y,z$. The normalized tail beginning at the next support $M+g$ is $O_\epsilon((M+g)^{1/3+\epsilon}4^{-g})$.

Hence any unbounded sequence of supported $M$ for which the next gap is $g\ge(4/3+\delta)\log_4 M$ for a fixed $\delta>0$ would suffice for irrationality. Use $\epsilon<\delta$ and the fact that the tail bound decreases with $g$ above the threshold for large $M$. More sharply one may replace the factor $M$ by the exact $3^{e_M}$ from the actual prefix at the same cutoff. The required unbounded sequence for $Y$ remains **Open**. [GF-187 denominator-tail criterion](../phase36/w1-cap2-reciprocal-sol.md#a-uniform-capped-cubic-profile)

## Reproduction

Run Python 3 on [the exact replay](../../scripts/phase38_cyclotomic_pointprocess_sol.py). It uses only the standard library and exact arithmetic. The script checks finite instances of the square-packet selector, nested cyclotomic prefix denominators, joint remainder word counts, cubic shell inversion, cap-two length extension, Euler dilation, the full inverse and early-half Stoneham bound, the integer lag identity and the weighted cube exclusion.
