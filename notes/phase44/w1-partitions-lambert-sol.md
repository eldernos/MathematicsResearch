# Phase 44 · Positive partitions and first-order Lambert laws

**Paper proof.** A scalar bank on a wider multiplicative interval has elementary width \(O((\log p)^6(\log\log p)^2)\), uniformly in its twist. A disjoint-bank schedule gives an elementary positive dyadic partition of the original log-two atoms with deadline \(O(N(\log N)^6(\log\log N)^5)\). For every fixed even number of deepest atoms, arbitrarily large positive dyadic packets achieve a binary depth drop asymptotic to the logarithm of their maximum index. A variable-overlap lower bound quantifies how many packets a near-logarithmic deadline must leave open. For the Lambert series, a weighted boundary-flux identity gives the exact carry, an odd Fourier statistic characterizes convergence of the one-frequency, and the physical lattice forces a displacement spread growing linearly with the size of the seven-unit octal saving packet.

Cross-provider AI review is not independent human peer review. The new infinite statements below are **Paper proof** or **Conditional** where indicated. The [exact replay](../../scripts/phase44_partitions_lambert_sol.py) is a **Finite certificate**. No new declaration is **Kernel-verified**, and no benchmark classification changes.

## E1. An elementary scalar bank with a shorter extrapolation

Let \(p\) be prime, \(B\in\mathbb F_p^\times\), \(b=\operatorname{bitlen}(p)\), \(r=b\), and \(X\) be an integer. Set \(a=\operatorname{bitlen}(8(r+1))\), \(l=\operatorname{bitlen}(X)\), and let \(C\ge1\) be an integer. Split the primes \(X/32<k\le X\), in increasing order, cyclically among \(C\) colors. At one specified color use

\[
\mathcal M=\{kj:\ k\text{ has the specified color},\ 1\le j\le r\}.
\]

**Theorem.** If

\[
 X\ge 2^{20},\qquad X>32r,\qquad rX<p,\qquad
 X\ge 512bC,\qquad X\ge 128\,(1024)^2 b^3 C^3 r^2 a l,
\]

then the subset sums of \(B^m/m\), \(m\in\mathcal M\), cover \(\mathbb F_p\). For \(C=1\), we can take \(X\asymp b^5(\log b)^2\), so \(rX=O(b^6(\log b)^2)\). The bank begins above \(X/32\) and ends at \(rX\). This improves the elementary exponent on the maximum cofactor. The uniform exponent for the specific narrower interval \([H,2H)\) remains **Open** below seven. Breuillard–Varjú, Dobrowolski and PNT are unnecessary for this theorem.

For the prime count, write \(\vartheta(x)=\sum_{k\le x}\log k\) over primes and \(\psi(x)=\sum_{i\ge1}\vartheta(x^{1/i})\), with natural logarithms. Primes above \(\lceil n/2\rceil\) through \(n\) divide the middle binomial coefficient, giving \(\vartheta(n)\le4n\) by induction. With \(n=\lfloor x/2\rfloor\), every prime-power contribution to \(v_k\binom{2n}{n}\) is at most one, so \(\psi(x)\ge 2n\log2-\log(2n+1)\). For \(x\ge2^{20}\) the latter is greater than \(x/2\) and \(\psi(x)-\vartheta(x)\le4\sqrt{x}\log_2 x<x/4\). Thus the prime count in \((X/32,X]\) is at least \(X/(8\log X)\). Each color contains at least \(X/(16 C\log X)\) primes because the hypotheses give \(X\ge16C\log X\). The arrays are disjoint since their largest prime factor is \(k>r\).

If some target is missing, Fourier inversion for a random subset gives a nontrivial character with coefficient of modulus at least \(1/(p-1)\). For its index \(t\ne0\), let \(y_m\) be the centered representative of \(tB^m/m\). The coefficient is a product of factors with modulus \(|\cos(\pi y_m/p)|\le \exp(-2(y_m/p)^2)\). Hence the total normalized squared energy is at most \(b/2\). Set \(\delta=1/(1024 b C)\). At least half the primes of the color have

\[
 \sum_{j=1}^r (j y_{kj}/p)^2\le \delta^2/(8a).
\]

Indeed the sum over all arrays is at most \(r^2 b/2\), and the average over the color is at most \(8 C r^2 b\log X/X\le\delta^2/(8a)\) divided by two, using the width hypothesis and \(\log X\le l\).

Fix one such prime. Put \(z_j=j y_{kj}/p\) on \(1\le j\le r\), zero elsewhere. For independent signs \(\epsilon_0,\ldots,\epsilon_r\), a fixed padded sum \(\sum_{i=0}^r\epsilon_i z_{i-u}\) reaches \(\delta\) in absolute value with probability at most \(2e^{-4a}\), by exponential Markov and \(\cosh x\le e^{x^2/2}\). The union bound for \(0\le u\le r\) gives strictly more than half the sign vectors with every absolute sum less than \(\delta\). As \(2^r>p\), two of these vectors agree on \(\sum_i\epsilon_i(B^k)^i\bmod p\). Take their half-difference and trim its initial zeros, giving coefficients \(c_0,\ldots,c_d\) with \(c_0=\pm1\) and \(\sum_j c_j(B^k)^j=0\bmod p\). The padded sum at the trimming shift gives the exact extrapolate

\[
 Z_k=-c_0\sum_{j=1}^d c_j j y_{kj},\qquad
 |Z_k|<p\delta,\qquad kZ_k\equiv t\pmod p.
\]

Only this first extrapolated term is needed. The last congruence follows from \(j y_{kj}\equiv (t/k)(B^k)^j\). Each good prime divides one of at most \(2 X\delta+1\) nonzero integers in the class \(t\bmod p\) with absolute value below \(Xp\delta\). Each such integer has at most \(4b/\log X\) prime divisors in the interval, since \(\log(X/32)\ge(\log X)/2\) and \(X<p\). Using \(X\ge512bC\), the resulting upper count is

\[
 (2X\delta+1)\frac{4b}{\log X}\le\frac{X}{64C\log X}.
\]

This contradicts the lower count \(X/(32C\log X)\). The divisors are spread among the extrapolates, so the proof needs only the first extrapolated term of each array. [Phase 43 narrow-bank argument and elementary prime estimates](../phase43/s0-audit-banks-automata-cm-sol.md#13-reconstruction-of-theorem-2-and-an-elementary-improvement)

## E2–E3. Global deadlines and variable overlap

**Paper proof.** Take integral stage cutoffs \(X_i=X_0 R^i\) with a fixed dyadic \(R\ge 2\). Seed stage \(i\) with every unused original atom \(1/(n2^n)\) through \(X_i\). For each ordinary odd prime \(p\), use the bank above with \(C=2+\operatorname{bitlen}(r)\) and color \(i\bmod C\). Descend in decreasing odd prime and decreasing active power \(q=p^e\le X_i\). Use \(F=q2^v\) with the least \(v\ge0\) for which \(F>X_i\). The offered helpers have indices \(Fm\). Multiplying the current packet by \(q\) at this step leaves a residue modulo \(p\). The new helpers give, after the same scaling, \(2^{-v}(2^{-F})^m/m\), so a subset makes the residue zero. Lower odd prime powers of a helper divide \(m<p\), and the lift removes one denomination level at \(p\) without creating any larger odd pole.

Banks at different \((p,e)\) are disjoint by largest odd prime and its valuation. At the same \((p,e)\), equality of helper indices across stages forces equality of \(k\), since \(k\) is the largest odd prime factor of \(m\). Equal colors require a stage gap of at least \(C\). The lift exponents then differ by at least \(C\), whereas \(j\le r<2^C\) cannot absorb that difference. For any fixed exceptional \(p\), use \(p-1\) successive dyadic lifts at each \(q\), whose scaled unit residues have all subset sums. Translation by a nonzero residue increases any proper nonempty subset of the prime field. Choose the fixed \(R\) larger than \(2^{p-1}\) for every such exceptional prime so these banks are also disjoint. Earlier helpers are omitted from subsequent seeds. Every index enters by its covering cutoff, each group is finite and positive, and absolute convergence gives the original sum. Here \(C=O(\log b)\) and \(X=O(b^5(\log b)^5)\) in the local theorem, with an effective fixed choice of the implicit constant for all sufficiently large \(p\). Since \(F\le2X_i\) for ordinary primes, the all-cutoff deadline is \(O(N(\log N)^6(\log\log N)^5)\).

The elementary sixth-power bank schedule treats primes below \(2^{85}\) as exceptional and can use the effective but astronomical sufficient stage ratio \(R>2^{2^{85}}\), so its deadline is qualitative.

The sharper Phase 43 analytic upper deadline \(O(N(\log N)^4(\log\log N)^{14}/(\log\log\log N)^9)\) still applies. A universal improvement on that deadline and \(O(N\log N)\) remain **Open**. [Phase 43 scheduling and BA-138](../phase43/w1-partitions-sol.md#3-global-scheduling-and-fixed-prime-support)

**External input.** For fixed retained prime support, Phase 43 gives the universal lower bound \(M_N\ge (1-o(1))N\log_2 N\), where \(M_N\) is the largest index in a group meeting \([1,N]\). [GF-245 and BA-138](../phase43/w1-partitions-sol.md#4-chronology-digit-support-and-carry)

**Paper proof.** For a partition of the log-two atoms into finite groups with fixed retained prime support containing 2, let \(M_N\) be the largest index in any group meeting \([1,N]\), and \(\Omega(N)\) the number of groups with minimum at most \(N\) and maximum greater than \(N\). Write \(\ell=log_2\) and suppose

\[
 M_N\le A N\ell(N)(\ell\ell(N))^\beta
 \quad\text{eventually},\qquad A>1,\quad\beta\ge0 .
\]

Then

\[
 \liminf_{N\to\infty}
 \frac{\Omega(N)(\log A+\beta\log(\ell\ell(N)))}{\log\log N}\ge1.
\]

In particular an \(O(N\log N)\) deadline forces pointwise, and hence on terminal dyadic shells on average, at least \((1-o(1))\log\log N/\log A\) open groups with the indicated constant.

Apply the inherited lower bound in the Phase 43 record notation \(u_i,m_i\). At successive records \(m_i=M_{u_{i+1}-1}\). First comparing the lower bound there with the upper bound at \(u_i\) gives \(u_{i+1}/u_i=O((\ell\ell(u_i))^\beta)\) since \(u_{i+1}>u_i\). Their logarithms are thus equivalent, and a second comparison gives \(u_{i+1}/u_i\le(A+o(1))(\ell\ell(u_i))^\beta\). Fix \(\varepsilon\in(0,1)\). Every record minimum between \(N/(\log N)^{1-\varepsilon}\) and \(N\) belongs to a group still open at \(N\), since \(m_i\ge(1-o(1))u_i\ell(u_i)>N\). On this logarithmic interval consecutive records, including the two boundary gaps, are spaced by at most \(\log A+\beta\log(\ell\ell(N))+o(1)\). This yields the claimed count after letting \(\varepsilon\downarrow0\). It complements the fixed-cap \(K/(K-1)\) bound of BA-138, which still applies with its separate hypotheses. [Fixed-support lower bound and record method](../phase43/w1-partitions-sol.md#4-chronology-digit-support-and-carry)

## E4. Simultaneous depth drops with many tied atoms

**Paper proof.** Fix any even \(s\ge2\) and any number \(g\ge1\). For every sufficiently large integer \(h\), one can reserve \(g\) disjoint dyadic groups of original log-two atoms at comparable depths, each with exactly \(s\) atoms at its maximum input depth \(E\), all other atoms at depth \(o(E)\), and reduced binary denominator exactly \(2^{E-h}\). Each group has largest index \(E\) and \(h=\log_2 E-O_s(\log\log E)\), with the additive constant allowed to depend on \(g\). Thus each group really loses its last \(h\) binary columns, and this holds simultaneously for the reserved groups. The conclusion concerns the support of each group's own dyadic sum.

Set \(d_0=0\), \(d_{i+1}=d_i+2^{d_i}\), and \(D=d_{s-1}\). Write \(E=D+2^D x\) with \(x\) odd. For \(0\le i<s\) one has \(v_2(E-d_i)=d_i\); for earlier offsets this follows from \(D-d_i\equiv2^{d_i}\pmod{2^{d_i+1}}\). The scaled sum of these atoms at level \(E\) is \(1/x+H(x)\), where

\[
 H(x)=\sum_{i<s-1}\left((D-d_i)/2^{d_i}+2^{D-d_i}x\right)^{-1}.
\]

All denominators are odd, and \(H\) is odd in the ring of rationals of odd denominator. For odd \(x\) and \(t\ge1\), \(H(x+2^t)\equiv H(x)\pmod{2^{t+1}}\) since each slope is even. Hence \(1+xH(x)\) is even and its value changes by \(2^t\bmod 2^{t+1}\) on adding \(2^t\) to \(x\). Lifting a root and then choosing the opposite lift gives exact valuation \(h\) in one odd class modulo \(2^{h+1}\). Multiplying by \(1/x\) preserves it.

For each offset assign a distinct fixed odd prime \(p_i\). Put \(A_h=h^8\) and choose \(p_i^{a_i}\in[A_h,p_i A_h)\). Impose \(E\equiv d_i+p_i^{a_i}\pmod{p_i^{a_i+1}}\) in addition to the binary class just found. Let \(W=2^{D+h+1}\prod_i p_i^{a_i+1}\) be the combined modulus and take \(g\) successive representatives in \([W,(g+1)W)\). The resulting seed sets are disjoint. For every seed every odd primary factor is \(O_s(E/A_h)\), since its assigned prime has exact primary power \(\asymp_s A_h\) and the cofactor is \(\le E/A_h\). Apply the prime descent of E2 to these seeds with common cap \(O_s(\max E/A_h)\). The seed indices may exceed the cap, as only primary factors constrain the descent. Assign a different bank color to each seed using \(C=g\), and allocate disjoint consecutive batches of lifts at each fixed exceptional \(p\). With fixed \(g\) all helper indices and depths are \(o(\min E)\), since \(\log E\asymp h\) and the bank width is \(h^{6+o(1)}\). Thus the seeds are untouched by all helper banks. The helpers clear odd poles and are integral at scale \(2^{E-h}\), preserving the odd numerator there. Also \(\log_2 W=h+8s\log_2 h+O_s(1)\). The completed groups can be reserved before forming the rest of an infinite partition. **Open.** A leading drop coefficient greater than one, or superlogarithmic drop for a fixed number of deepest atoms. [Previous two-atom result](../phase43/w1-partitions-sol.md#5-reduced-depth-cancellation)

**Finite certificate.** The original indices \(5,7,14,71,87,98,142,147,174,284,355,514,686,2048,2056,2058,2059\) form one completed dyadic group. Its four deepest atoms tie at input depth 2059, and its reduced denominator is \(2^{2058}\). The isolated four-atom seed still has an odd pole. The replay exhibits this completed group at drop \(h=1\) and verifies the CRT congruences of isolated seeds at five larger valuation settings.

## E5–E6. What support control implies and which atoms are used

**Paper proof.** Let \(x=\sum_G x_G\) with positive dyadic groups of finite total mass. Use their terminating expansions, let \(A_j\) count the set bits in column \(j\), \(Y_j=\sum_{h\ge1}2^{-h}A_{j+h}\), \(c_j=\lfloor Y_j\rfloor\), and let \(d_j\) be the canonical digit of \(\{x\}\). Monotone summation gives the relation \(2Y_{j-1}=A_j+Y_j\) and \(\{2^j x\}=\{Y_j\}\), even with countably many groups. Consequently

\[
 \sum_{j=1}^N d_j
 =\sum_G \#\{\text{set bits of }x_G\text{ in }[1,N]\}
  -\sum_{j=0}^{N-1}c_j+c_N-c_0.
\]

Only finitely many group digits can contribute at each fixed column, by finite total mass. If the support-interval profile is at most \(K\), then \(0\le c_j\le K\) and the endpoint divided by \(N\) tends to zero. With \(\sum_{h\ge1}2^{-h}\mu(j+h)<K\) the bound improves to \(K-1\) at that cut. For a run of \(v\) complementary columns after cut \(j\), \(Y_j=1+2^{-v}(Y_{j+v}-1)\), so the carry at the left depends on whether the terminal tail reaches one. A per-packet digit-sum calculation may be summed across a partition of columns into blocks only with the true terminal and initial states in the block telescopes. In particular errors supported on cuts with total absolute carry error \(o(N)\) may be discarded after dividing by \(N\). Bounded errors at a positive density of cuts can contribute a nonzero mean.

**Sharp limitation at cap two.** In each period of length \(n=a+b+2\) take the raw pattern \((2,1^a,0,1^b)\), with \(a,b\ge1\). Use one terminating group for all the positive columns of that period (one bit per column) and one single-bit group for the extra bit at its first column. This gives exact support-interval profiles \((2,1,\ldots,1)\) and packet popcounts \((n-1,1)\), independently of \(a,b\). On this periodic row the true carry is in \(\{0,1\}\). A next special column of raw value 2 forces carry one through the intervening ones, and a next special column of value zero forces carry zero. The carry mean is \((b+1)/n\) and the completed one-frequency is \((a+1)/n\). Reflecting by swapping \(a,b\) preserves the two observables and can reverse the sign of the completed bias. With increasing \(n\), the possible completed frequencies approximate every number in \([0,1]\). These are exact control sums of positive dyadic groups. For the already digitwise disjoint cap-one model, any binary sequence is realizable by singleton bit groups; both a dyadic sum and a sum with uniform word frequencies are possible. The controls specify support and popcount data without claiming they occur for partitions of the log-two atoms.

**Selective unsplit localization.** In a positive summable alphabet on an integer clock, suppose one original row at each \(n\ge1\) is \(u b^{-dn}/n\), with \(d\ge1\), retained support containing the primes of \(b\) and 2, and a fixed positive rational \(u\) that is a unit at every unretained prime. Suppose all remaining original rows through cutoff \(N\) are finite in number and their unretained primary denominators are \(\le cN\) for fixed \(c\). The descent above at cap \(\lceil c'N\rceil\), \(c'\ge\max(c,1)\), applies unchanged, with twist \(b^{-dF}\) and a common unit in each bank. Use only the specified original row for helpers; every other original row enters whole. The clock deadline is the elementary single-width estimate of E2. Clean rows at retained-smooth \(n\) can be kept as singletons because each offered helper has an active unretained primary factor. Any original row already integral outside the retained support can likewise be kept as a singleton unless it is needed in the stated helper reserve. If the clean row instead comes from a positive dissection, the theorem groups pieces and still sums the same real number. Adding an independent clean row gives unsplit localization for the enlarged sum. For example the Phase 43 BC-25 clean term \(2^{-(n+1)}/n\) furnished by subtracting it from \(2^{-n}/(2n-1)\) is a dissection; that result does not settle the unsplit native dyadic problem. [Phase 43 original, dissected and auxiliary alphabets](../phase43/w1-partitions-sol.md#6-series-localization)

## F1–F2. Exact weighted boundary flux for the genuine carries

**Paper proof.** Place nonnegative integer units at nominal columns \(U_j\) and transport each weakly left, with actual counts \(A_j\). Let \(F_j\) count units whose true column is \(\le j\) and nominal column is \(>j\). Suppose the counts and flux grow at most polynomially. With \(\mathcal T_j(V)=\sum_{h\ge1}2^{-h}V_{j+h}\),

\[
 A_j=U_j+F_j-F_{j-1},\qquad
 c_j=\left\lfloor\mathcal T_j(U)
          +\tfrac12(\mathcal T_j(F)-F_j)\right\rfloor .
\]

The first equality is a boundary count at two adjacent cuts. Summing the difference against geometric weights gives the second, with vanishing terminal term. The same algebra allows signed flux if nominal and true counts still have convergent geometric tails. If an integer bound \(0\le F_{j+w+a}\le L+Sa\) holds for \(a\ge1\), replace \(\mathcal T_j(F)\) by its first \(w\) terms to get a lower bound, and add \((L+2S)2^{-w}\) to get an upper bound. Taking floors is valid at both endpoints. When the two floors differ by one, the only undecided event is the crossing of that next integer, with equality included. Adding an integer constant to the entire flux leaves the exact floor unchanged.

For \(E^*(2)\), \(U_j=1\) and

\[
 F_j=\#\{m>j:m-\omega(m)\le j\},\qquad
 c_j=1+\left\lfloor\frac{\mathcal T_j(F)-F_j}{2}\right\rfloor.
\]

Here \(\sum_{d\mid m}\mu(d)^2=2^{\omega(m)}\) produces one physical unit per source. For \(j\ge1\), \(m\le2j+2\) for any counted crossing (use \(\omega(m)\le\log_2 m\) and \(m-\log_2 m>m/2-1\) at the relevant integers). Thus \(F_j\le\operatorname{bitlen}(2j+2)\); past a cutoff \(j+w\) use \(L=\operatorname{bitlen}(2(j+w)+2)\), \(S=1\). The raw mean is one by the boundary count, so the digit mean differs from \(1-N^{-1}\sum_{j=0}^{N-1}c_j\) by \(o(1)\). The floor formula concerns the actual arithmetic weighted flux and respects the dither barrier BA-105. Raw window sums sample just two flux endpoints, while this formula uses the ordered interior. No sign against \(1/2\) or improvement on \(D^+\le0.994137369\) follows here. [GF-294 and the critical mean](../phase43/w1-lambert-frontiers-sol.md)

For \(E(4)\), put \(\tau(m)\)'s \(\operatorname{popcount}(\tau(m))\) units at nominal column \(2m\), and move one left by \(i\) for each set bit at exponent \(i\). Set \(V_j=U_j-\mathbf1_{j\text{ even}}\). The exact expression to test against the mean-carry threshold is

\[
 c_j=\left\lfloor b_j+\mathcal T_j(V)+\tfrac12(\mathcal T_j(F)-F_j)\right\rfloor,
 \qquad b_j=\begin{cases}1/3&j\text{ even},\\2/3&j\text{ odd}.\end{cases}
\]

The bounds \(\tau(m)\le m\) and \(i\le\log_2 m\) give \(F_j=O(\log^2(j+2))\), with the same bound on the carry from \(A_j\). The inherited raw intensity is \(C_\tau/2\), so the threshold is \((C_\tau-1)/2\in[0.169556073382,0.169557212050]\). A mean strictly above or below this value, uniformly on prefix limit points, proves the corresponding strict opposite digit bias; convergence of the mean to the threshold proves simple normality. Both directions and equality are **Open**. [Popcount enclosure and threshold](../phase42/w1-lambert-astra.md#4-ordinary-raw-cost-discrepancy-and-high-plateaux-e3e4)

## F3–F4. The physical displacement cost of an indivisible octal packet

**Paper proof.** In \(E_+(2^k)\) the signed coefficient at \(m=2^a r\), \(r\) odd, is \((1-a)\tau(r)\). With the squarefree divisor weight the coefficient is \(2^{\omega(r)}\) at \(a=0\), zero at \(a=1\), and \(-2^{1+\omega(r)}\) at \(a\ge2\). These formulas count odd and even quotients in the geometric expansion. In either family a negative mark-one source has \(4\mid m\) and its true bit column is \(km-v_2(|a(m)|)\), where \(a(m)\) denotes the signed coefficient. Its nominal column lies in \(4k\mathbb Z\).

For any realization of the GF-295 packet of \(L+4\) negative mark-one sources, the span of their true bit columns is \(3L+2\). Therefore the maximum minus the minimum of their exact valuation displacements is at least

\[
 4k(L+3)-(3L+2).
\]

The top triple alone requires displacement spread at least \(8k\). Both grid-only bounds are sharp. Assign the sorted true columns, including repetitions, to consecutive nominal sites separated by \(4k\); every true gap is at most three, so the assigned displacements increase and attain the difference of spans. Translate the nominal sites to make all displacements nonnegative. This realizes grid data, while an arithmetic realization must also realize the required valuations at the corresponding integers. In particular no comparison restricted to a common displacement band of bounded width can realize all packet lengths by this configuration, even after translating the band. The bound concerns true valuation displacements, not solely the omitted-prime part of a comparison already conditioned on other marks.

An exact arithmetic prefix exclusion follows. For ordinary negative mark one, let \(p_i\) be the increasing odd primes. The first source index with displacement at least \(d\) is

\[
 B(d)=
 \min_{\substack{u+\sum_i t_i=d\\u\ge0,\ t_1\ge\cdots\ge t_s\ge1}}
 2^{1+2^u}\prod_{i=1}^s p_i^{\,2^{t_i}-1}.
\]

Indeed in this mark class the two-adic valuation of the source index must be \(1+2^u\) and every nonzero odd prime exponent must be \(2^{t_i}-1\), since each multiplicative factor of the absolute coefficient is a power of two. An occurrence of a larger displacement can lower one or more of \(u,t_i\) down to sum \(d\) without increasing its index. Swapping exponents puts the larger ones on smaller primes, and replacing the ordered primes by the first odd primes minimizes the index. The squarefree signed analogue at displacement \(d+1\) is \(B^*(d+1)=4\prod_{i=1}^d p_i\). Thus at stretch three a full packet requires a source at or beyond \(B(24)\) in the ordinary family or \(B^*(25)\) in the starred family. **Finite certificate.** The values are \(22179326745768945738513143616000\) and \(4611135927891036849506204294663512140\), respectively. These thresholds are sharp for the single-source displacement requirement, with no claimed configuration at the threshold.

There are at most \((3/(4k)+o(1))T\) negative sources through octal cut \(T\), since the source indices are multiples of four and the valuations are \(O(\log m)\). A source-disjoint packing using only packets with length parameter \(\ge L\) thus has seven-unit credit at most \(21/(4k(L+4))\) per octal digit. At \(k=3\) this is at most \(7/60<0.118194622\) for \(L\ge 11\); that long-packet-only route cannot close the inherited octal budget. The original seven-unit saving is a collective *octal* price. Changing only the representation of the negative raw stream changes its raw mass and its own carry credit together, leaving its completed binary digit count invariant. Applying the octal credit directly against the signed binary margins \(0.002541799\) and \(0.006904887\) would require an additional binary transfer. The joint comparison of the two completed phases remains the arithmetic target. Positive density of full GF-295 packets, shorter-pack density sufficient for the octal budget, and binary threshold descent at stretches 15 and 14 are **Open**. [BA-118, BA-132, BA-140 and the seven-unit packet](../phase43/w1-lambert-frontiers-sol.md#6-h3--octal-savings-can-require-arbitrarily-many-sources) · [Signed binary comparison](../phase43/w1-lambert-frontiers-sol.md#5-h2--a-joint-comparison-requirement-for-binary-threshold-descent)

## F5. One scalar Fourier test at each fixed signed stretch

**External input.** The Phase 42 long constant-word bound excludes dyadic atoms in phase cluster laws. The Phase 43 true-alias approximation supplies the first absolute mark bounds used to remove the truncations. [Signed seam bound](../phase42/w1-lambert-astra.md#7-a-bounded-criterion-for-exact-fixed-stretch-laws-f4) · [True-alias approximation](../phase43/w1-lambert-frontiers-sol.md#7-h4--signed-phase-convergence-from-true-alias-factorial-estimates)

**Paper proof.** Fix a signed family and stretch and let \(\mu_N\) be the empirical binary phase law. Let \(P_H\) be the degree-\(H\) Fejér mean of \(\mathbf1_{[1/2,1)}\) on the circle. Its exact expression at \(z\) is

\[
 P_H(z)=\tfrac12-\frac{2}{\pi}
 \sum_{\substack{1\le t\le H\\t\text{ odd}}}
 \left(1-\frac{t}{H+1}\right)\frac{\sin(2\pi t z)}{t}.
\]

For each fixed \(H\), evaluate the *single weighted sum* on the finite arithmetic tail of width \(w\), retaining the true aliases and signed odd marks as in Phase 43, with a mark cap taken to infinity after the prefix limit. The full phase at each cut may be reduced modulo one. The error for each fixed trigonometric polynomial tends to zero in upper prefix mean as the two truncations are removed, by the inherited first absolute mark bounds. The inherited long constant-word estimate excludes dyadic atoms uniformly over all phase cluster laws. Thus the upper prefix error between \(P_H\) and the one-digit indicator tends to zero as \(H\to\infty\). To see the uniformity, use uniform Fejér convergence away from any fixed open neighborhood of the two seams, \(0\le P_H\le1\), and compactness: any sequence of cluster laws with mass bounded away from zero in shrinking seam neighborhoods has a further limit with an atom there.

Write \(\operatorname{osc}_N\) for the limsup minus liminf of a real empirical average. Convergence of the binary one-frequency is equivalent to

\[
 \lim_{H\to\infty}\limsup_{w,M\to\infty}
 \operatorname{osc}_N\!\left[
 \sum_{\substack{1\le t\le H\\t\text{ odd}}}
 \left(1-\frac{t}{H+1}\right)
 \frac{\mathbb E_N\sin(2\pi t U_{j,w,M})}{t}\right]=0.
\]

Simple normality is equivalent to replacing the oscillation there by the upper limit of the absolute value of the bracket. A finite \(H,w,M\) whose upper and lower bounds clear the approximation error suffices for a strict digit bias. The proofs use the elementary inequality that two sequences uniformly within upper-limit error \(\varepsilon\) have oscillations within \(2\varepsilon\). The estimate asks for one signed projection, with no termwise convergence requirement or independence of aliases. A stationary input with mass on the dyadic seam needs extra boundary information, since a smoothed Fourier test there takes midpoint values. As an illustration of the weaker observable, the shift law of the periodic word \(01\) and fair bits have the same one-frequency and distinct two-word probabilities. **Conditional.** The requisite projected arithmetic estimates at the open stretches are unknown.

## F6. A finite-order criterion from nearly maximal raw collision entropy

**External input.** For the critical series, GF-294 bounds the stationary carry tail by \(P(c_{j+w}\ge2K)\le2\cdot2^{-K/32}\) for dyadic \(K\ge2^{16}\). [GF-294 collision input](../phase43/w1-lambert-frontiers-sol.md#3-g4--exponential-tails-and-a-logarithmic-collision-entropy-loss)

**Paper proof.** In each stationary joint prefix law of the critical series let \(R_w\) be the raw packed residue and \(D_w\) the completed \(w\)-bit word. Put \(J(Z)=\sum_z P(Z=z)^2\). For any integer \(H\ge1\) and \(e=P(c_{j+w}\ge H)\), carrying gives

\[
 \sqrt{J(D_w)}\le\sqrt{H J(R_w)}+e,
\]

and the same bound with \(R_w,D_w\) interchanged. Indeed the carry slices for \(c<H\) are translated nonnegative subprobabilities on the residue group, their squared norms sum to at most the squared norm of their sum, and the tail slice has norm at most its total mass. Take \(K\) the least power of two at least \(\max(2^{16},32(w+2))\) and \(H=2K\). The inherited tail bound gives \(e\le2^{-w-1}\), and \(J\ge2^{-w}\) for each distribution. In particular \(J(D_w)\le 4H J(R_w)\).

Let \(P_m\) be a completed \(m\)-word marginal of the same stationary law, and \(q=\lfloor w/m\rfloor\ge1\). Writing entropy in bits and denoting the uniform \(m\)-word law by \(\mathcal U_m\), one obtains

\[
 m-H(P_m)\le
 \frac{\log_2(2^w J(R_w)) + \log_2(4H)}{q}.
\]

By subadditivity and stationarity, \(H(D_w)\le qH(P_m)+(w-qm)\). By Jensen, \(H(D_w)\ge-\log_2 J(D_w)\). Combining yields the displayed estimate. It bounds every finite-order cylinder discrepancy through the entropy defect of the same \(P_m\). For example Pinsker's inequality bounds total variation by the square root of the product of \((\ln2)/2\) and the displayed right side. The inequality follows by binning into the positive- and negative-deviation cells, using the log-sum inequality and the binary divergence bound \(D(u\Vert v)\ge2(u-v)^2\) in nats from its second derivative.

**Conditional.** For one cluster law, \(\log_2(2^wJ(R_w))=o(w)\) along any unbounded subsequence of widths forces that entire completed law to be fair Bernoulli. A uniform version over cluster laws, or existence of such a width subsequence for each cluster law separately, proves normality. Conversely a fair completed cluster law gives raw collision deficit at most \(\log_2(4H)\) at every width by the reverse comparison. This is an equivalence at the full-entropy endpoint, as well as a finite-order certificate from any wide raw collision improvement. A merely positive rate gives positive Shannon rate and gives no exact fixed-order marginal by this argument. **Open.** Positive arithmetic collision-entropy rate, the full-rate criterion, and new exact word frequencies for the actual critical series.

## Q29–Q37 handoff

The Phase 44 assignment manifest gives the work unit but no numbered questions. The following answers use the nine campaign topics in order, with E3/E4 and F3/F4 grouped.

- **Q29 · Elementary banks.** The broad twisted bank has maximum cofactor of sixth log-power, with a colored version for allocation. The proof trims a sign collision and counts large prime divisors of the short extrapolates.
- **Q30 · Global deadline.** The colored banks prove an elementary sixth-power deadline. The earlier analytic fourth-power deadline and the \(N\log N\) target are still the appropriate upper benchmark and open goal.
- **Q31 · Overlap and cancellation.** A near-logarithmic deadline forces the displayed pointwise growth of open groups. The CRT lift works for any fixed even number of deepest atoms and any fixed number of disjoint completed packets.
- **Q32 · Completed mean.** Even identical cap-two support profiles and identical group popcounts permit opposite completed biases. The digit-sum telescope specifies the required average of actual carries.
- **Q33 · General series.** A designated original clean stream permits unsplit localization with the stated pole cap. Dissections of the original series and added streams prove distinct assertions.
- **Q34 · Critical and ordinary Lambert means.** The weighted boundary flux gives exact formulas and a finite truncation bracket. For both values the threshold comparison remains open.
- **Q35 · Signed thresholds and realizability.** The negative-source grid forces an exact grid-only minimum spread and a long-packet supply obstruction. No binary threshold or arithmetic packet density is certified.
- **Q36 · One-digit convergence.** The single Fejér-weighted imaginary projection is necessary and sufficient under the inherited seam and mark estimates.
- **Q37 · Information.** The raw collision deficit controls every fixed-order completed entropy defect. Full-rate raw collisions and a fair completed cluster law are equivalent; the arithmetic input is open.

## Lean-formalizable core and reproduction

The finite statements below can be expressed over integers, rationals or finite functions. The present changes include proofs and finite replays.

- **Trimmed extrapolate.** If \(j y_j\equiv t k^{-1}B^{kj}\pmod p\) and \(c_0=\pm1\) in a vanishing polynomial relation, then \(k(-c_0\sum_{j>0}c_j j y_j)\equiv t\pmod p\). A separate counting lemma bounds the number of primes dividing any member of a finite integer progression in a bounded interval.
- **Depth lift.** For odd denominators \(u_i(x)\) with even slopes, \(1+x\sum_i u_i(x)^{-1}\) changes by \(2^t\bmod 2^{t+1}\) on a \(2^t\)-shift when the number of terms is odd. State this over \(\mathbb Z/2^{t+1}\mathbb Z\) where the inverses are units.
- **Carry and flux.** Telescope \(d_j=A_j+c_j-2c_{j-1}\). For a finite weighted flux sum, \(2^w\sum_{h=1}^w 2^{-h}(F_{j+h}-F_{j+h-1})\) equals \(\bigl(\sum_{h=1}^w2^{w-h}F_{j+h}-2^wF_j+F_{j+w}\bigr)/2\). The numerator is even. Keep the explicit terminal term before taking any limit.
- **Grid spread and collision slices.** From \(u_i=t_i+v_i\), \(\operatorname{span}(v)\ge\operatorname{span}(u)-\operatorname{span}(t)\). A translation preserves the squared norm of a finite subprobability on \(\mathbb Z/2^w\mathbb Z\); the finite slice inequality follows by Cauchy–Schwarz.

Run `python -B scripts/phase44_partitions_lambert_sol.py` and `git diff --check`. The verifier uses integers and rational fractions, including the finite stress tests of the bank constants and depth lift. Its bounded output supplies finite evidence for the identities and inequalities checked there. The asymptotic proofs and inherited inputs are specified above.
