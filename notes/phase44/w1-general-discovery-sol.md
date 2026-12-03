# Phase 44 · Polynomial clocks, arithmetic recurrences and Stoneham frontiers

Assignment `W1-GHJ-GeneralDiscovery-Sol`, Campaigns VII and VIII, from `d4879e9`. Cross-provider AI review is not independent human peer review. Arbitrary finite-order normality is classical, including for rational de Bruijn cycles. The finite-order conclusions here concern the specified arithmetic series and their exact limiting laws.

## Answers for Q38–Q43

- **Q38 · Mixed polynomial clocks. Paper proof.** A finite linear-dependence algorithm returns the minimal polynomial of every word frequency. All frequencies are rational exactly when one oriented zero-site mass is rational. The same test gives exact simple-normality criteria. Two least-degree clocks with prescribed rational sign densities and an independently uniform higher-degree head realize an explicit family of algebraic frequencies.
- **Q39 · Fixed theta. Paper proof.** The prime-power core is computed by a descending-prime pass. The $3^a$ component has identically vanishing drift for $a\ge2$. The existing order-two core and all of its order-preserving lifts follow without a search over larger denominators. **Open.** Existence of order three and a second order-two core. The previously registered exclusion through $10^6$ is a **Finite certificate**.
- **Q40 · Euler and signed series. Paper proof.** Primitive-root prime powers give an all-degree Euler obstruction beyond denominator five, and a zero-site sign criterion for simple normality in binary. Signed polygonal subsequences realize every rational split of the two constant words. For Euler’s square, an unconditional transfer controls completed tails, and the remaining balance test is a signed preceding-gap limit. **Open.** First-order balance of the actual Euler square and the corresponding higher CM powers.
- **Q41 · Increment and substitution laws. Paper proof.** Local histogram edits give every word frequency and evaluate limiting discrepancy at arbitrary precision. Rational affine transformations and common or coprime increment clocks have exact marginal or joint laws. A cylinder lower bound from substitution data certifies extremal endpoints. **Finite certificate.** Binary reciprocal Fermat discrepancy lies between $0.211806683357029269532497$ and $0.211806683357029269532498$.
- **Q42 · Kempner, Stern and Gould. Paper proof.** The single clock $K_{3,2}/(2\cdot163^a)$ has exact ternary order four. A second clock $K_{3,8}/(2\cdot487^a)$ has exact order five in radix 3 and exact order one in radix 243. Both statements hold for all $a\ge1$. There is an if-and-only-if condition for every dyadic periodic Stern or Gould weight at moduli coprime to six. The positively oriented Gould series at odd $d=3^e m$ has exact limiting extreme discrepancy $1/(2^e m)$.
- **Q43 · Established frontiers. Lean-supported paper proof.** Stoneham polynomials of degree $256$ or $4p^r$ for $r\ge0$ and $p=616318177,164511353$ are normal in odd radix at parameter two. The existing Lean transfer applies once the retention hypothesis is established.

  **Paper proof.** The reduction and descent turn the finite checks into retention. An explicit orbit with all $6t$ residues distinct and Weyl mean tending to one isolates a limitation of the reciprocal comparison. Rationally related clock rates give an additional mixed-radix transfer on cap-$M$ measures.

  **Finite certificate.** Two closed degree-four residue orbits and a 582-cell dyadic partition supply the nonvanishing checks.

  **Open.** General remaining Stoneham degrees, the actual reciprocal start, cubic Lambert irrationality, the requisite growing-shift ordinary estimates and explicit cap-$M$ construction rates.

The question labels above follow the supplied campaign agenda. This checkout has an assignment manifest and no Phase 44 question sheet.

## 1. Mixed degrees, algebraic realization and joint laws

Use the hypotheses and preprocessing of [GF-289, Theorem E1.2](../phase43/w1-automata-discrepancy-gemini.md#1-universal-mixed-degree-multi-clock-algebraic-digit-frequency-theory-track-e1). In particular, scale a rational finite head and all coefficients to an integer numerator with denominator $d$ coprime to the radix $b$, shifting finitely many digits if necessary. Take the surviving leading-coefficient groups after cancellation, and let $r$ be the least surviving degree. For this section a word of length $L$ is identified with its integer value $j$ between $0$ and $b^L-1$.

**Paper proof.** Let $\mu_v$ be the mass of the residue $v\bmod d$ after multiplication by the digit clock, before reading the orientation at zero. These masses are rational, computed by multiplying the rational box weights and averaging over the digit clock. Let $z$ be the mass of $v=0$ with positive outgoing sign. Then

$$
 f_j(L)=\sum_{1\le v<d}\mu_v\,\mathbf1_{\lfloor b^L v/d\rfloor=j}
          +z\mathbf1_{j=0}+(\mu_0-z)\mathbf1_{j=b^L-1}.
 \tag{1}
$$

Indeed, the interior site $v/d$ is strictly between the cuts of every fixed radix partition. At zero the first surviving term selects one side. The race integrals of GF-289 give $z$ in the real field generated by the positive $r$-th roots of the rational leading-coefficient ratios. Thus for **each** $L\ge1$ the two extreme words are either both irrational or both rational. Every other word is rational. For simple normality put $I_j=\sum_{\lfloor bv/d\rfloor=j,v>0}\mu_v$. The test is

$$
 I_j=1/b\quad (1\le j\le b-2),\qquad z=1/b-I_0.
$$

Normalization gives the last digit equation. In binary there is precisely one equation, even when the interior masses are asymmetric. If $z$ is irrational, both extreme words at every length generate the same field as $z$.

**Minimal polynomial algorithm.** Adjoin the positive $r$-th roots of the finitely many primes in the ratios and express the race integrals in reduced radical monomials, with each exponent in $\{0,\ldots,r-1\}$. Products reduce by $X_p^r=p$. The monomials are linearly independent over $\mathbb Q$ by Besicovitch’s theorem on distinct power-free radicals (**External input**). Compute the vectors for $1,z,z^2,\ldots$ until the first linear dependence. The resulting monic rational relation is minimal by independence of all earlier powers. Apply the same algorithm to any entry of (1), or transport the relation for $z$ through the displayed rational translate or reflected translate. This works for composite $r$ without assuming linear disjointness from a cyclotomic field. [Besicovitch, 1940](https://doi.org/10.1112/jlms/s1-15.1.3)

**Specified frequencies.** Fix $r\ge2, s>r$, two distinct rational $r$-th power classes with positive integer leaders $A<B$, and rational numbers $u,v\in[0,1]$. At events $An^r,Bn^r$ use coefficients $\pm d$ with positive signs in proportions $u,v$ of their respective periods. At $n^s$ use the least positive representative of $b^{n^s}\bmod d$, taking $d\ge3$ odd and coprime to $b$. The two fast clock heads vanish modulo $d$, and the higher clock adds one at each event. Its head is uniform and independent of the fast phases. Because gaps in each fast phase have equal width, the waiting distance conditioned on its sign row is uniform across that row. The slower fast clock wins with probability $(A/B)^{1/r}/2$ by integrating $P(U_1>x)$ over $U_2$, for independent uniforms on the two widths. The sign at zero therefore has conditional positive probability

$$
 q=u+(v-u)(A/B)^{1/r}/2,\qquad z=q/d.
$$

This realizes a specified family of affine radical frequencies, with each interior residue having mass $1/d$. In binary $f_0=(d-1)/(2d)+q/d$. For $r=3,s=4,A=1,B=2,d=3,u=1/3,v=1$ it is $(4+2^{-1/3})/9$, whose primitive integer minimal polynomial is $(2(9X-4)^3-1)/3=486X^3-648X^2+288X-43$. The reciprocal radical satisfies $Y^3=2$, which is Eisenstein. Setting $u=v=1/2$ gives exact binary order one, since the $01$ bin has an integer multiple of $1/d$ as its mass and $d$ is odd. For any $b\ge3$ an interior digit gives the same denominator obstruction to simple normality in this uniform-head family.

**Joint aligned laws.** For any finite list of such series at a common radix, choose a common coprime denominator and a common phase parametrization of all surviving groups, including groups shared by coordinates. Clear the periods of active classes, residues and signs simultaneously. For each phase box, keep the head vector and the outgoing signs on every active row. For each coordinate, retain the groups at its own least surviving degree and compare their next-event distances within that degree. Subleading clusters occupy a density-zero band and contribute their total head increment in every coordinate. If a coordinate has cancellation at the first cluster of a phase, its first nonzero cluster fixes its outgoing sign. Different degrees can be dropped from that coordinate’s race because higher-degree events have density-zero influence, by GF-289. At each degree all desired winner vectors partition the box by comparisons between positive linear functions of the phase coordinates. These polyhedra have algebraic vertices and volumes, using exact field comparisons, rational box endpoints and triangulation. The shared phases are sampled once, so different outputs using the same clock remain correlated. The GF-289 Weyl argument gives joint Haar measure on the distinct phase groups along each digit-clock progression. Fixed offsets $t+h_i$ alter only the modular digit factors $b^{t+h_i}$ off the vanishing neighborhood of event and tie boundaries. This gives the full aligned cylinder law, including the rational case with a zero tail identically.

**Signed polygonal series.** Let $P$ be any polynomial of degree at least two, integer valued and eventually strictly increasing, with positive leading coefficient. Take integers $0<u<a$. The series with coefficients $+1$ at $P(an)$ and $-1$ at $P(an+u)$, starting beyond the initial exceptions, has $f_{(b-1)^L}=u/a$, $f_{0^L}=1-u/a$ and all other word frequencies zero for every $L$. Both gaps grow like $n^{\deg P-1}$, and the first nonzero future term controls the orientation away from the last $O_b(L+1)$ shifts of each gap. Summing gap lengths by the leading terms gives split $u:a-u$, and the last partial gap is $o(N)$. This applies both to the polygonal clocks and to their usual quadratic specializations. It also gives a countermodel to inference from coefficient signs alone. The nonzero coefficient counts of the two signs differ by at most one for every choice of $u/a$.

## 2. Undilated theta and Euler operators

### 2.1 Exact local theta drift and a closed core formula

**Paper proof.** Let $p^a\parallel d$ with $d$ odd, $o_p=\mathrm{ord}_p(2)$, and let $P$ be any increment period modulo $d$. Put $u_n=2(-1)^n2^{-n^2}$ and $C=\sum_{n<P}u_n\bmod d$. The exact local result is

$$
 \gcd(p^a,C)=
 \begin{cases}
 p^a & o_p\ \text{odd, or }p=3,\ a\ge2,\\
 p^{\min(a,v_p(P))} & \text{otherwise}.
 \end{cases}
 \tag{2}
$$

To prove it, write $o=\mathrm{ord}_{p^a}(2)$. Comparing prospective period equations at $n,n+1$ requires $o\mid 2P$. If $o$ is odd the shift by $o$ negates $u_n$ and the least period is $2o$. Summing across that period gives zero. If $o$ is even, the unique element of order two is $-1$, so shifting by $o/2$ gives factor $(-1)^{o/2}(2^{-o/2})^{o/2}=1$. This is the least period.

For $p\ge5$ of even order, set $L_j=o_p p^j$ and $C_j=\sum_{n<L_j}u_n$ in the localization at $p$. Modulo $p$, for $\zeta=2^{-1}$, multiplying the sums $S(\zeta),S(\zeta^{-1})$ with $S(z)=\sum_{n<o_p}(-1)^nz^{n^2}$ gives $2o_p$. Indeed, setting $n=m+t$ forces $2t\equiv0\bmod o_p$ in the inner geometric sum, and for $t=0,o_p/2$ the outer phase is one. Thus $C_0$ is a unit. For $j\ge1$, split $n+lL_{j-1}$, $0\le l<p$, and put $z=2^{-L_{j-1}}\equiv1\bmod p^j$. The factor $z^{2nl+l^2 L_{j-1}}$ linearizes modulo $p^{j+1}$. Both $\sum l$ and $\sum l^2$ are divisible by $p$, so $C_j\equiv p C_{j-1}\bmod p^{j+1}$ and $v_p(C_j)=j$. For $j=a-1$ the block contains $L_j/(o/2)$ local periods. If the drift of one local period had valuation differing from $v_p(o/2)$, the valuation of $C_j\bmod p^a$ would differ from $a-1$. Repeating the local block $P/(o/2)$ times gives (2).

At $3^a$, LTE applied to $-1/2=1-3/2$ gives $\mathrm{ord}_{3^a}(2)=2\cdot3^{a-1}$. Since $n\equiv n^2\bmod2$, write $u_n=2z^{n^2}$ with $z=-1/2$. The length-one sum is $2$, and the length-three sum is $2(1+z+z^4)=9/8$. For $j\ge2$ put $L=3^{j-1}$ and split $n+lL$ for $l=0,1,2$. The multiplier $z^{(2nl+l^2L)L}$ linearizes about $z^L\equiv1\bmod3^j$ modulo $3^{j+1}$. Here the $l^2L$ term is divisible by 3 and $\sum l=3$. Thus the length-$3^j$ sum is congruent to three times the length-$3^{j-1}$ sum modulo $3^{j+1}$, proving the claimed full retention.

**Canonical core.** Process the odd primes dividing $d$ in decreasing order. Retain the full exponent of every odd-order prime and of $3^a$ for $a\ge2$. For any other $p^a$, keep exponent

$$
 \min\bigl(a,\max_{q>p\,\text{retained}} v_p(\mathrm{ord}_{q}(2))\bigr)
 \quad \text{with empty maximum zero.}
 \tag{3}
$$

To see this, use the least common multiple of the local forcing periods as $P$. At $p$, the other factors of $P$ can contain $p$ only through the prime-field orders at larger primes. With them fixed, the $p$-part of its own period is at most $p^{a-1}$. Hence each reduction $d\mapsto\gcd(d,C)$ discards at least one exponent until the cap in (3) is attained. Higher primes never depend on lower primes in this computation. The decreasing-pass formula therefore gives the stable core of iterated reductions.

For each reduction, repeat the forcing block until the head is closed. The head traverses the coset of the additive subgroup generated by $C$, with equal weights. For $g=\gcd(d,C)$, $m=d/g$, the normalized oriented law is the uniform lift of the oriented law for $g$ by $x\mapsto(j+x)/m$, $0\le j<m$. The equal row weights follow from square gaps $2n+1$. At any cut $k/2^L$, multiplication by odd $m$ permutes the cut residues, and the deviations from uniformity are the reduced cut deviations divided by $m$. This proves that each individual order decision is invariant under reduction. Reflection $H_{-1-n}=-H_n$, which follows from $u_{-n}=u_n$, gives complement symmetry on a closed even period, taking opposite orientations at zero. Thus simple normality holds at all denominators.

**Order tests and limits.** At the stable core $g>1$, take $o=\mathrm{ord}_g(2)$ and the least forcing period, doubled when necessary to include outgoing sign parity. The row data is $H_n=-1+\sum_{0\le j\le n}u_j$. For length $k$ count, for each row, the bins of $2^tH_n\bmod g$ across $0\le t<o$, with bin $\lfloor2^k v/g\rfloor$ for $v>0$ and the signed extreme bin for $v=0$. Divisibility and equality of the counts decide each order. The actual word count through $N$ is its table mean times $N$ plus $O_{g,k}(\sqrt N+1)$. Each square gap loses only a bounded guard for the geometric tail and a bounded remainder for completed rotations. With a closed row period, summing the periodic row law against the weights $2n+1$ gives discrepancy from its mean of order the number of gaps by summation by parts. The unfinished final gap has the same order of length. At the original denominator the same rate follows by using all its closed rows. When $g=1$ there are only the two oriented constant words.

The odd- and twice-odd-order exclusions of GF-272 leave $4\mid o$ for order two and higher. In that case the period is $P=o/2$, and its table size has two-adic valuation $2v_2(o)-1$. Thus order $k$ requires $k\le2v_2(o)-1$. For order three specifically, on the first $P/2$ rows let $A$ count cyclic $01$ and $B$ count cyclic $001$ or $110$ across all $o$ rotations. The full $01$ count is $2A$, and the full $001$ count is $B$ by reflection. Complement symmetry and equality of the number of entrances and exits for $00$ and $11$ give all eight counts from these two. Order three is equivalent to $8A=8B=Po$. If $v_2(o)=2$ then $B$ is odd, so a non-self-complementary actual row with the full power of two in its order must contribute odd parity. Together, (2)–(3), the valuation bound and this row restriction apply without any denominator cutoff. The finite table at $164365=5\cdot71\cdot463$ has $B=1333665$, below the order-three target $1334025$.

The complete preimage of the known core $164365$ under (3) consists of its order-preserving lifts $2^t5^a71\cdot463 M$, with $a\ge1, t\ge0$, and $M$ supported on even-order primes $\ge13$. To check necessity, odd-order primes are fully retained, and an inserted 3 or 11 survives owing to $mathrm{ord}_{463}(2)=231$. For sufficiency, the only odd-order primes are the designated two. Every inserted prime $\ge13$ is larger than all prime factors of their orders $35,231$, hence peels in descending order. This identifies all lifts to that core. A distinct core of order two and any core of order three remain **Open**. [GF-290 half-period and known family](../phase43/w1-automata-discrepancy-gemini.md#3-fixed-function-phi-12d-breakthrough-and-all-degree-polynomial-euler-operators-tracks-e3--e4) · [Existing finite scan and parity test](../phase43/w3-cross-track-exploitation-sol.md#2-e3--order-three-obstruction-for-the-undilated-theta-quotient)

### 2.2 Euler prime-power obstruction

**Paper proof.** Let $d=p^a$ be an odd prime power, and let $b$ generate its units. Let $k\ge1$ satisfy $b^k\mid p-1$. For every nonzero polynomial $P\in\mathbb Z[X]$ and $D=q\,d/dq$, the limiting word law of $P(D)E(1/b)/p^a$ and of $P(D)E(1/b)^3/p^a$ is the mixture of a uniform length-$k$ law of total mass $1-m$, and the two extreme constant words of total mass $m>0$. Here $m$ is exactly the zero-row mass of the GF-290 table. Indeed, every nonzero head has reduced denominator $p^j$ with $1\le j\le a$. Multiplication by $b$ traverses all units modulo $p^j$. For $B=b^k$ and $0<i<B$, the number of units below $i/B$ is

$$
 \lfloor i p^j/B\rfloor-\lfloor i p^{j-1}/B\rfloor
 = i(p^j-p^{j-1})/B,
$$

since $p\equiv1\bmod B$. The zero rows have signs determined by the next nonzero coefficient and contribute only extreme words. The positive lower bound on $m$ follows from GF-290’s closure and zero-row theorem with $2\,\mathrm{lcm}(d,\mathrm{ord}_d b)$ rows per block. For $b^k>2$ an interior word has mass $(1-m)/b^k<1/b^k$. This excludes simple normality if $b\ge3$ and $b\mid p-1$, and excludes order two in binary if $p\equiv1\bmod4$. In binary, simple normality holds exactly when the total weight of positive zero rows equals the total weight of negative zero rows. This extends the all-operator obstruction at $d=5$, for example to every power of 5 or 13 in binary. [GF-290 Euler row theorem](../phase43/w1-automata-discrepancy-gemini.md#3-fixed-function-phi-12d-breakthrough-and-all-degree-polynomial-euler-operators-tracks-e3--e4)

### 2.3 Euler’s square and a completed-tail criterion

**Paper proof.** Consider $X=\sum a_n2^{-n}$ with polynomially bounded integer coefficients. Let $S_N$ count the support through $N$, $A_N=\sum_{n\le N}|a_n|$, and suppose

$$
 S_N=o(N),\qquad S_N\log(2+A_{2N}/S_N)=o(N).
 \tag{4}
$$

For $m$ in the support let $T_m=\sum_{j\ge0} a_{m+j}2^{-j}$. In the gap ending at $m$, the orbit is $2^{t-m}T_m\bmod1$ after discarding the integer prefix. To read $0^L$ for $T_m\ge0$ and $1^L$ for $T_m<0$, trim at most $L+2+\lceil\log_2(2+|T_m|)\rceil$ shifts. The equality case $T_m=0$ gives the canonical all-zero word. Summing $|T_m|$ over support $m\le N$ gives at most $2A_{2N}+o(1)$ by the geometric kernel and polynomial growth on $n>2N$. Jensen and (4) give $o(N)$ trimmed shifts. This proves the oriented completed-tail law when the final gap meeting $N$ has length $o(N)$, or if the last partial gap is explicitly accounted for and its trimmed mass is $o(N)$.

For $E^2$, Euler’s pentagonal theorem gives $A_N=O(N)$ by counting pairs of support terms of $E$ through $N$. The lacunary CM support $S_N=o(N)$ therefore suffices for (4). The final gap is $O(\sqrt N)$ by the supported square progression in the arithmetic index $12m+1$. The earlier GF-29 transfer goes further and replaces $\mathrm{sgn}(T_m)$ by $\mathrm{sgn}(a_m)$ in this preceding-gap weighted law, via its pair bounds and the Matomäki–Radziwiłł moment bound. In particular for $1<\gamma<3/2$, with $a_N^*=N/S_N$, a truncation at $T a_N^*$ changes the normalized signed sum by $O(T^{1-\gamma})$, uniformly for large $N$, by the bound $\sum g^\gamma\ll N(a_N^*)^{\gamma-1}$. Consequently vanishing of the integrated signed gap-survival test is sufficient and necessary:

$$
 \lim_{T\to\infty}\limsup_{N\to\infty}
 \left|\int_0^T\frac{1}{S_N}
       \sum_{0<m\le N}s(m)\mathbf1_{g(m)>u a_N^*}\,du\right|=0.
$$

Here $s(m)=\operatorname{sgn}(a_m)$ and the sum runs over the nonzero support. This integral is exactly the signed sum of truncated gap lengths divided by $N$. A sufficient **Conditional** input is vanishing of the displayed integrand for almost every fixed $u>0$ as $N\to\infty$, by dominated convergence and the uniform tail bound. Equal sign counts on the support test only $u=0$. The signed polygonal example gives a fixed limiting bias despite exact sign balance. The general transfer (4) applies to higher CM powers when its explicit magnitude and gap bounds are supplied. Replacement by coefficient signs needs a separate weighted estimate on sign flips for each series. **External input** for the Euler-square specialization is the CM support theorem and the short-interval moment as used in GF-29. The signed gap law is **Open**. [GF-29 carry and gap audit](../phase23/euler-square-and-higher-order-tower.md) · [Signed gap bounds](../phase25/euler-square-and-theta-powers.md) · [Matomäki–Radziwiłł](https://arxiv.org/abs/2007.04290)

## 3. Increment clocks, affine maps and substitutions

### 3.1 Local edits of all word frequencies

**Paper proof.** Put $R_{b,c}=\sum_{j\ge1}(b^{c^j}-1)^{-1}$ for integers $b,c\ge2$, $\ell_j=c^j$, and let $W_j$ be its first $\ell_j$ digits. GF-297 gives $W_1=0^{c-1}1$ and $W_{j+1}$ as $c-1$ copies of $W_j$ followed by $W_j+1$ in radix $b$. Write $t_j$ for the trailing $(b-1)$ run of $W_j$ and $e_j$ for the digit preceding it. GF-297 proves $t_j\le j$.

Take any word width $L$ and start at a level $s$ with $c^s\ge L+s$. Write $H_j$ for the integer histogram of all cyclic width-$L$ words in $W_j$. To form $H_{j+1}$, multiply $H_j$ by $c$. Replace only the windows beginning at the last $L+t_j$ positions of the last copy, crossing into the first copy as needed. This is done by subtracting the ordinary width-$L$ histogram of the last $L+t_j$ digits of $W_j$ followed by its first $L-1$ digits, and adding the same histogram after incrementing the suffix. The two windows lists have size $L+t_j$. All earlier starts are untouched because the edit is confined to $t_j+1$ trailing digits. The suffix is obtained by evaluating the packed recursion modulo $b^{L+t_j}$. The fixed prefix of length $L-1$ is available from $W_s$, so neither the later prefixes nor all the empty histogram bins need to be generated.

Writing $\Delta_j=H_{j+1}-cH_j$ gives the exact all-radix word law

$$
 f_w=\frac{H_s(w)}{c^s}+
          \sum_{j\ge s}\frac{\Delta_j(w)}{c^{j+1}}.
$$

For a single digit $a$, this specializes to the signed increment

$$
 \Delta_j(a)=t_j(\mathbf1_{a=0}-\mathbf1_{a=b-1})
           +\mathbf1_{a=e_j+1}-\mathbf1_{a=e_j}.
$$

The law for all prefixes and atomlessness are the GF-298 results. Alternatively, on prefixes the edits at levels $j\ge J$ affect at most $N\sum_{j\ge J}(L+t_j)c^{-j-1}+O_{c,L}((\log N)^2)$ windows, since only $O(\log N)$ levels can meet the prefix. This proves the same limiting cylinder frequencies directly. For any union of width-$L$ cylinders, total probability error after truncation at $J$ is at most

$$
 \epsilon_{J,L} =
 \sum_{j\ge J} (L+j)c^{-j-1}
 =\frac{(c-1)(L+J)+1}{(c-1)^2c^J}.
 \tag{5}
$$

Let $A_{J,L}$ be the range of the empirical cyclic CDF minus identity at cuts $i/b^L$. At a cut its endpoint convention is mass strictly below the cut, calculated directly from the histogram. An interval with both endpoints at cuts has error at most $\epsilon_{J,L}$ in the comparison with the limiting measure, so $|A_{J,L}-A_{\infty,L}|\le\epsilon_{J,L}$. Monotonicity of the limiting CDF bounds the additional loss in each extremum by $b^{-L}$. As the measure is atomless the limit of the extreme discrepancy exists, by uniform convergence of CDFs. Therefore

$$
 A_{J,L}-\epsilon_{J,L}
 \ \le D_\infty\le\
 A_{J,L}+\epsilon_{J,L}+2b^{-L}.
$$

This is an exact effective real-valued formula, including for overlapping words, and requires only the occupied bins and the later sparse edits. For the binary reciprocal Fermat constant, use $L=J=100$, $s=7$. The replay proves the consecutive $10^{-24}$ bounds in Q41. **Finite certificate.** The histogram is exact at its chosen level. Its limiting error enclosure uses (5) and atomlessness. A closed algebraic or Mahler form for this discrepancy remains **Open**. [GF-297 prefix theorem](../phase43/w1-wildcard-sonnet.md) · [GF-298 limiting measure](../phase43/w3-cross-track-exploitation-sol.md)

### 3.2 Rational affine and aligned mixed-radix laws

**Paper proof.** Define $\mathcal T_d\nu$ to be the uniform lift of a circle measure through multiplication by $d$. Let $a,c_0$ be integers and $d>0$ with $(b,d)=1$ and $a\ne0$. Put $g=\gcd(|a|,d)$ and $o=\mathrm{ord}_g(b)$, with $o=1$ at $g=1$. Let $\xi$ be the limiting joint distribution of $(\{b^nR_{b,c}\},n\bmod o)$. This distribution exists because each digit approximation is periodic and the edit bound controls the density of errors jointly with the residue. Its first marginal is $\nu_{b,c}$ from GF-298. Then the law of $(aR_{b,c}+c_0)/d$ is

$$
 \mathcal T_{d/g}\,\Psi_*\xi,\qquad
 \Psi(x,q)= (a x+c_0 b^q)/g\bmod1.
$$

At fixed truncation level $k$, write $n=c^k u+r$. In the GF-298 proof the integer carry is uniform modulo $d$ conditional on $r$ and $u\bmod d\,\mathrm{ord}_d(b^{c^k})$. Both $n\bmod o$ and the tail truncated at level $k$ are fixed on that slice. For the affine numerator, multiplying by $a$ and adding $b^n c_0$ to the lift numerators now gives exactly $g$ copies of each of the $d/g$ lifts of $\Psi$. The real tail error tends to zero on Lipschitz tests as $k\to\infty$, by the GF-298 truncation bound. This proves the measure identity. If $g\mid c_0$, the phase in $\Psi$ drops out and the formula uses the first marginal alone. For a factor $d_0$ of $d$ supported on radix primes, choose $v$ so $d_0\mid b^v$, discard $v$ shifts and replace both numerator coefficients by their products with $b^v/d_0$. Then apply the result with the coprime factor. Since $a/g$ is a nonzero integer, all preimages of a point under $\Psi$ are finite on each of the finitely many slices, so the law is atomless. Each word is a finite sum of conditional interval masses, computed with the residue-aware cyclic counts and rational bracketing at their cuts. If $a=0$ the law is the ordinary eventual rational cycle.

The identity underlying the reciprocal Fermat complement generalizes directly. Put $U=b^{c^j}$ and sum the following equality over $j\ge0$:

$$
 \frac{\sum_{i=0}^{c-2}(c-1-i)U^i}{1+U+\cdots+U^{c-1}}
   =\frac{1}{U-1}-\frac{c}{U^c-1}.
$$

The right side sums to $1/(b-1)-(c-1)R_{b,c}$. The same factors give the finite product

$$
 \prod_{j=0}^{J-1}\bigl(1+b^{c^j}+\cdots+b^{(c-1)c^j}\bigr)
   = \frac{b^{c^J}-1}{b-1}
$$

by telescoping the ratios $(U^c-1)/(U-1)$. At $c=2$ the reciprocal summands are $1/(b^{2^j}+1)$, and at $b=2,c=2$ their sum is exactly $1-R_{2,2}$. All these reciprocal sums have the affine law just proved.

For any finite list of pairs $(b_i,c_i)$, shifts $n+h_i$ with fixed integral offsets $h_i$, and word widths $L_i$, select truncation levels $J_i$ and take the joint law of the cyclic words at those offsets modulo $\mathrm{lcm}_i(c_i^{J_i})$. The error in any joint cylinder probability is at most $\sum_i\epsilon_{J_i,L_i}$ by the prefix estimate. Although the radices may differ, the clock coordinate is the common index $n$, so the periodic joint count is exact. If the $c_i$ are pairwise coprime, the Chinese remainder theorem makes every approximating joint law a product, hence the limit is the product. When $c_i$ are powers of a common integer, the calculation uses one shared residue and retains all correlations. This also gives a mixed-radix joint law with distinct radix choices.

### 3.3 Exact extremal endpoints from a substitution

**Paper proof.** Consider a fixed point of a primitive substitution $\sigma$ on digits $\{0,\ldots,A\}$ with $2\le|\sigma(a)|\le J$ for every letter, and assume its shift measure is atomless under the radix map. The lower length bound can be obtained by passing to a power for any growing primitive substitution. Let $\delta>0$ be the least frequency of a legal adjacent pair. Any legal word of length $\ell$ lies in $\sigma^k(ab)$ for a legal pair $ab$ when $2^k\ge\ell$. Each occurrence of that pair produces a designated occurrence of the word, at a distinct start. The cost per expanded letter is at most $J^k$. Thus every legal $\ell$-word has measure at least $\delta/J^k$. The pair alphabet and $\delta$ are computable from the substitution. For fixed word length, use the induced substitution given by sliding windows in $\sigma(w)$ that start inside the image of the first letter of $w$. Its matrix is primitive because every sufficiently high iterate of every letter contains every legal word. Normalized Perron vectors give the frequencies. Indeed, decomposition into high supertiles gives the same normalized limit for each fixed starting supertile type. In longer prefixes, the fixed-scale final partial tile contributes $o(N)$, proving the prefix frequencies.

Suppose the lower bound on every legal $\ell$-word is at least $A b^{-(\ell-1)}/(b-1)$ for all $\ell\ge1$. Then the minimum of $F(x)-x$ is at the left endpoint $x_-$ of the support, and the maximum is at its right endpoint $x_+$. Indeed, for $x>x_-$ in the support let $\ell$ be the first index at which its word differs from the minimum word. The minimum word cylinder of depth $\ell$ supplies at least the prescribed mass strictly below $x$, while $x-x_-\le A b^{-(\ell-1)}/(b-1)$. Thus $F(x)\ge x-x_-$. The reflection argument with the maximum word gives $1-F(x)\ge x_+-x$. In each complementary interval the CDF is constant. It follows that $D_\infty=1-x_++x_-$. It suffices to take $b\ge2^\gamma$ and $b-1\ge AJ/\delta$, where $\gamma=\lceil\log_2 J\rceil$. Indeed, the least $k$ satisfies $J^k\le J\ell^\gamma$, and $\ell^\gamma\le2^{\gamma(\ell-1)}$. Exact descriptions of the endpoints are obtained by greedily extending extrema in the computable language. Radix tail bounds give error intervals for those greedy truncations. For other radices, when the hypotheses of GF-279’s finite-depth criterion hold, use the same language computation in each of the finitely many depth-cut cylinders. Ties can be retained as a finite maximum and minimum.

For the example $\sigma(0)=0011,\ \sigma(1)=0101$, both letters have mass $1/2$. The boundary pair is always $10$, and counting the three internal pairs per image gives pair law $(1,3,3,1)/8$ in lexical order. Hence the binary fixed point has exact order one. Its digits in classes $0,3\bmod4$ are respectively 0 and 1. Any odd eventual period would connect these classes by repeated application. A period congruent to 2 modulo 4 would force $x_{4n+2}=1-x_n$ to be eventually zero, also impossible. A period divisible by 4 descends to a smaller period via $x_{4n+1}=x_n$. Thus the fixed point is aperiodic. Uniform recurrence by primitivity excludes periodic points in its subshift, since every support word must recur in every point of that subshift. Invariance then excludes atoms.

The lexicographic minimum is the fixed point $m=\sigma(m)$, since $00$ occurs only at the start of an image of zero and $\sigma$ preserves lexicographic order. The maximum starts in $11$, only at the end of an image of zero. If $M$ is the maximal suffix, then $0M$ is admissible because all occurrences beginning in $11$ are preceded by zero. Thus $M=11\,\sigma(M)$, using order preservation again. Each recursion determines the infinite word by a growing common prefix. The endpoint inequality holds for every $b\ge4$: at lengths 1 and 2 use $1/2$ and $1/8$, at lengths 3 and 4 use $1/32$, and for $\ell\ge5$ use $1/(32\ell)$ with $3\cdot4^{\ell-1}\ge32\ell$. So in these radices the exact discrepancy is $1-\pi_b(M)+\pi_b(m)$. [Previous finite-depth endpoint criterion](../phase43/w1-automata-discrepancy-gemini.md#5-algorithmic-extremal-endpoint-principle-and-five-new-classical-automaticmorphic-discrepancy-theorems-track-f1)

## 4. A composite Kempner ladder and periodic recurrence weights

### 4.1 Single-clock Kempner with composite denominator

**Paper proof.** Write $K_{b,c}=\sum_{n\ge0} b^{-c^n}$, and use $d=m p^a$, with $p$ an odd prime prime to $m$. Suppose $b\equiv1\bmod m$, $p\equiv1\bmod m$, $b$ is primitive modulo $p^a$, and all heads $\sum_{j\le n} b^{-c^j}\bmod p$ are nonzero. In each gap, the residue in $\mathbb Z/m\mathbb Z$ is fixed at some $r$, and the head rotations range uniformly over all $p$-unit numerators $v\equiv r\bmod m$ before digit reading. For $B=b^k$ with $B\mid p-1$ and $0<i<B$, the count below $i/B$ is the number of all such numerators less the number of multiples of $p$. Parameterize the first by $r+mj$ and the second by $p(r+mj)$, using $p\equiv1\bmod m$. Taking the difference of the ceilings gives

$$
 \left\lceil i p^a/B-r/m\right\rceil
  -\left\lceil i p^{a-1}/B-r/m\right\rceil
   =i(p^a-p^{a-1})/B.
$$

The interior sites are bounded away from cylinder cuts because $(b,d)=1$ and the heads are units at $p$. For fixed $L$ a constant terminal guard per gap suffices to read all length-$L$ words correctly, by bounding the positive tail by a geometric series. Removing incomplete periods and that guard costs $O(1)$ per gap. Thus for every order at most $k$ all word counts have error $O_{b,c,d}(\log(2+N))$ on every prefix. Put $\kappa=\max\{k:b^k\mid p-1\}$. Every individual gap law fails uniformity at order $\kappa+1$, since the number of sites is $\varphi(p^a)$, which is not divisible by $b^{\kappa+1}$. If the prefixes converged to the uniform word law, differences at consecutive gap ends would as well, since each gap has length a fixed positive fraction of its endpoint. This excludes uniformity at that order.

For $b=3,c=2,m=2,p=163$, the complete modular cycle test is over states $(2^n\bmod 162,H_{n-1}\bmod163)$, starting with $(1,0)$. It has 55 distinct states and no zero updated head. The order of 3 modulo 163 is 162 and $3^{162}\equiv10596\bmod163^2$. Hence 3 is primitive modulo $163^a$ for every $a\ge1$, by binomial lifting. This gives the ternary order-four family, with a single original clock and no added head. At even and odd $n$ the two gap measures have disjoint supports, since $H_n\bmod2$ alternates. A sufficiently fine fixed radix partition distinguishes these finite supports and the corresponding higher word laws cannot all converge. **Finite certificate.** The replay proves the finite zero-avoidance and primitive-root hypotheses and the fiber histograms at the first two prime powers. The all-power conclusion uses the proof above.

For any positive integer $u$ with $(u,\varphi(p^a))=1$, the same argument works in the radix $b^u$ by sampling every $u$-th shift. A gap still sees all $p$-unit rotations and its errors stay bounded. The resulting exact order is $\lfloor\kappa/u\rfloor$, giving simultaneous finite-order decisions at all such powers of the original radix. For a second example, $b=3,c=8,m=2,p=487$ gives a zero-free orbit of 55 states, order $486$ modulo $487$, and $3^{486}\equiv86687\bmod487^2$. Since $487-1=2\cdot3^5$ and $5$ is coprime to $\varphi(487^a)$, $K_{3,8}/(2\cdot487^a)$ has exact orders five and one in radices 3 and 243 respectively. The original single clocks are irrational. Multiplying by the denominator and shifting to successive event positions gives strictly positive tails tending to zero, which is impossible for a rational number whose radix orbit is finite.

### 4.2 Periodic weights of arbitrary dyadic period

**Paper proof.** Let $L=2^s$, $w_j$ be arbitrary integer weights of period $L$, and $H_w(n)=\sum_{j<n}w_j a(j)$. For the Stern choice $a(j)=s(j)$, define $A_r=\sum_{0\le j<r}w_j(s(L+j)-s(j))$, $B_r=\sum_{0\le j<r}w_j s(j)$ and $C=A_L+B_L$. In fact

$$
 H_w(Ln+r)=C H(n)+(B_L+A_r)s(n)+B_r s(n+1).
$$

The Stern pair recursion gives $s(Ln+j)=(s(L+j)-s(j))s(n)+s(j)s(n+1)$. Both sides are linear forms in the parent pair by the digit recursion, and the coefficient at $s(n+1)$ follows using the pair at $n=0$. The sum of the two coefficients follows using the pair $(1,1)$ at $n=1$. Sum full blocks and use $\sum_{i<n}s(i+1)=H(n)+s(n)$.

At $d$ prime to 6, GF-277 gives a uniform Stern height $H(n)\bmod d$ independent of the uniform primitive pair. The identity gives uniform $H_w$ if $(C,d)=1$. Conversely let $p\mid(C,d)$. On each suffix class $r$, the value modulo $p$ is a linear form on the nonzero pairs in $\mathbb F_p^2$. It is zero everywhere if the form vanishes, and otherwise has zero frequency $(p-1)/(p^2-1)=1/(p+1)$. If a fraction $\theta$ of suffix classes uses the zero form, the zero frequency is $\theta+(1-\theta)/(p+1)$. Equality to $1/p$ would require $\theta=1/p^2$, impossible for odd $p$ because $\theta$ has denominator dividing $L$. The same power-saving error as in GF-277 transfers over the finitely many suffix classes.

For the Gould choice $a(j)=g(j)=2^{s_2(j)}$, put $C_r=\sum_{0\le j<r}w_jg(j)$. The block identity $g(Ln+j)=g(n)g(j)$ gives $H_w(Ln+r)=C_L H_G(n)+C_rg(n)$. GF-293 gives uniform $H_G(n)\bmod d$ independently of $g(n)\bmod d$ for $(d,6)=1$. Therefore $(C_L,d)=1$ suffices. If $p\mid(C_L,d)$ the fraction of zero rows is exactly the number of suffixes with $C_r\equiv0\bmod p$ divided by $L$, since $g(n)$ is a unit. This cannot equal $1/p$. Again one gets the fixed-modulus power saving.

For an undilated polynomial exponent $n^k$ with $k\ge2$ at any $(d,6)=1$ with $\mathrm{ord}_d(b)\mid 2^s$, take $w_j=b^{-j^k}\bmod d$. If the corresponding multiplier is a unit, the positive-coefficient series divided by $d$ has the uniform grid of masses $1/d$, with positive zero orientation. To justify the transfer, test each head and digit-clock residue over gaps of length $(n+1)^k-n^k$. Complete rotations cost bounded error per gap and the polynomial coefficient growth costs $O(\log n)$ terminal shifts. The summatory error transfers by summation by parts against the polynomial gap lengths. For instance, in binary at $d=17$ and $4\mid k$, the exponent modulo 8 is 0 on even inputs and 1 on odd inputs. The multiplier is $1+2b^{-1}\bmod17$ for both recurrences. This gives $f_0=9/17$ and $D_\infty=1/17$ for both undilated series. [GF-277 Stern pair and height law](../phase42/w1-wildcard-astra.md) · [GF-293 Gould carry law and period-two Stern inputs](../phase43/w1-automata-discrepancy-gemini.md#7-general-radix-two-clock-kempnermahler-prime-power-lifting-undilatedsignedweighted-stern--goulds-sequence-tracks-f4--f5)

### 4.3 Gould discrepancy at every odd modulus

**Paper proof.** Let $d=3^e m$ with $(m,6)=1$, and let $(b,d)=1$, $k\ge2$ and $o=\mathrm{ord}_d(b)$, taking $o=1$ at $d=1$. For the series $d^{-1}\sum_{n\ge0}g(n)b^{-o n^k}$, GF-293 gives the positively oriented grid masses $\mathcal T_m\mu_e$. Here $\mu_0=\delta_0$ and $\mu_e$ is the law of $H_G\bmod3^e$ placed on fractions with denominator $3^e$. The distribution is unchanged by each radix rotation, as the stated residue law depends only on the 3-adic valuation. At $e\ge1$ the formula is equivalently

$$
 \mu_e=\tfrac12\mu_{e-1}+
  \frac{1}{4\cdot3^{e-1}}\sum_{0\le r<3^e,\ 3\nmid r}\delta_{r/3^e}.
$$

At coarse endpoints $i/3^{e-1}$ both one-sided values of $F_e-x$ are half of their analogues for $\mu_{e-1}$. Inside one coarse cell, the two equally spaced fine jumps have height $1/(4\cdot3^{e-1})<1/3^e$. In units of $1/3^e$, the values relative to the left coarse right limit, from the first fine left limit through the second fine right limit, are $-1,-1/4,-5/4,-1/2$. They all lie between the left coarse right limit and the right coarse left limit, whose difference is $-3/2$ in those units. Thus the range of $F_e-x$ is half the previous range, and at $e=0$ the range is one. Uniform tiling by $m$ scales the range by $1/m$. This gives $D_\infty=1/(2^e m)$ and in binary $f_0=1/2+1/(2^{e+1}m)$ by the symmetry of the remaining sites across $1/2$.

To transfer the discrepancy, remove the same terminal guards as for cylinder counts. On the retained positions the orbit approaches the atomic grid from the positive side, including at zero. At each atom the limiting discrepancy therefore retains its two one-sided CDF values. More explicitly, away from any fixed neighborhoods of the finitely many atoms, the empirical CDF converges uniformly to the step values. Inside each neighborhood monotonicity traps its deviation between the two limiting jumps up to the neighborhood width. Off-atom cuts approximate the two limits at each interior site arbitrarily closely. At zero, the left value is the CDF’s value zero at the cut itself and the right value is approximated from within the unit interval. This proves convergence of the range.

## 5. Stoneham, reciprocal obstructions and mixed-radix cap sets

### 5.1 Degree 256 and two infinite degree-four descents

**Lean-supported paper proof.** For odd $b\ge3$ let $\alpha=\sum_{j\ge1}2^{-j}b^{-2^j}$. The generic Lean theorem applies after the argument supplies its RetainsDenominator hypothesis. [rational_sum_normal_of_retention](../../NormalityChecker/StonehamPolynomialRetention.lean#L161)

**Paper proof.** The Phase 16 reduction makes nonvanishing of $M_d(t)$ on $[1,2)$ sufficient for the retention hypothesis, so every rational polynomial $P$ of degree exactly $d$ has $P(\alpha)$ normal in radix $b$. The descent congruence below reduces the $4p^r$ families to degree four. [Phase 16 reduction](../phase16/dyadic-stoneham.md)

**Finite certificate.** Two degree-four residue orbits for $p=616318177$ and $164511353$, and a direct 582-cell partition for degree 256, give the finite nonvanishing data.

The mass is the $2$-adic sum of $2^{v_1+\cdots+v_d}$ over nonnegative integer $v_i$ with $\sum_i2^{-v_i}\le t$. For use modulo an odd prime, interpret the upper-set generating function as $K(z)/(1-z)^d$. Its minimal tuples form a finite set. Otherwise, successive extraction of infinite nondecreasing subsequences in each coordinate would give two comparable minimal tuples. Inclusion-exclusion over their orthants now gives the denominator $(1-z)^d$. Evaluation at $z=2$ agrees with the $2$-adic sum and gives an integer. Rotate the $e$ blocks of $p^r$ entries simultaneously by one step. Modulo $p$ every nontrivial orbit contributes zero coefficientwise. Fixed tuples repeat a single entry in each block, so their generating function is that of degree $e$ with cut $t/p^r$ evaluated at $z^{p^r}$. Both functions can be evaluated modulo $p$ at $z=2$ after clearing their denominators, which are units there. By Fermat’s little theorem, $2^{p^r}\equiv2\bmod p$. Doubling any cut below 1 lowers each necessary minimum deficit by one and contributes a factor $2^e$. Thus, with $y=2^j t/p^r\in[1,2)$,

$$
 M_{ep^r}(t)\equiv 2^{ej} M_e(y)\pmod p .
$$

To compute the degree-four residue on the entire shell, the automaton starts with the live state $(4,1)$ representing $M_4(1+f)$. For each live state $(d,n)$ and digit $c\in\{0,1\}$ of $f$, collect the terms with exactly $i$ zero deficits. The transition is to $(d-i,2(n-i)+c)$ with coefficient $\binom di 2^{d-i}$ for $0\le i\le n$. If the integer argument is at least the degree then all tuples qualify and the value is $(-1)^{d-i}$. Otherwise retain it as a live state. At the left endpoint of a state use $M_d(0)=0$ for $d>0$ and evaluate the same zero-digit recurrence. Every state vector obtained on a finite input has the correct left-endpoint value modulo $p$. This also tests all real cuts. Any Kraft sum of $e$ ordered powers of two has at most $e$ ones in its binary expansion. Truncating a cut after its $e$-th one can therefore leave no such sum strictly between the truncation and the cut. If the cut has fewer ones, it is already dyadic. Its mass always agrees with one of the finite inputs.

**Finite certificate.** Trial division through the square roots proves both primes. Starting at $(4,1)$, the complete reachable row sets including their constants have sizes 109562 and 147977, respectively. Both binary transitions stay within each set, and the output modulo the respective prime is nonzero for every row. This proves nonvanishing for all real cuts and all exponents $r$, with the case $r=0$ furnished by the same row tests.

**Finite certificate.** For degree 256, use the binary-cut automaton above directly with modulus $2^{2050}$ and initial state $(256,1)$. To bound a live state $(a,n)$ on $[n,n+1)$, a qualifying tuple has at least $a-n$ positive deficits and its total weight exponent is at least

$$
 (s+2)a-2^{s+1}(n+1),\qquad s=\left\lfloor\log_2\!\left(\left\lfloor a/(n+1)\right\rfloor\right)\right\rfloor.
$$

Indeed, for a nonnegative integer $v$ one has $v\ge s+2-2^{s+1-v}$. At $v=s,s+1$ this is equality, for $v\ge s+2$ it follows directly, and for $v\le s$ it is $2^{s+1-v}\ge(s-v)+2$. Sum over coordinates and use the Kraft bound $n+1$. The greater of these two lower bounds is a valid two-adic order for all values of the state. The verifier obtains $s$ using an integer bit length. For a row vector at a binary prefix, add each coefficient’s two-adic order to its live state bound. The minimum of these sums bounds the order of any variation within that prefix cylinder, because the absorbed terms are constant. If the exact left-endpoint order is strictly below that variation bound and the working precision, it is the order throughout the whole half-open cylinder. Otherwise subdivide with the two automaton transitions. This certificate covers $[1,2)$ with 582 half-open dyadic intervals and minimum and maximum losses 1801 and 2049. The interval starting at $2129/2048$ attains loss 2049, so 2050 is the least working precision that certifies this partition by the stated test. Every certified cylinder has a nonzero residue, establishing the degree-256 normality claim for every odd radix. Higher powers of two remain **Open** in this work.

**Structural limit of first-order descent.** In degree two $M_2(y)=0$ for $3/2\le y<2$. Indeed, the unrestricted mass is 1. In this slice the only omitted tuple is $(0,0)$, of weight 1. When $t$ ranges over $[1,2)$, its normalized value $y$ after dividing by $p^r$ and taking the unique octave in $[1,2)$ ranges over that whole octave. Thus first-order cyclic descent fails to certify every degree $2p^r$, since it supplies zero residues on a nonempty set. Higher congruences or a direct dyadic nonvanishing proof remain distinct routes. [Phase 16 retention transfer and automaton](../phase16/dyadic-stoneham.md) · [Phase 17 higher descent](../phase17/dyadic-stoneham-classification.md) · [Lean retained-pole transfer](../../NormalityChecker/StonehamPolynomialRetention.lean)

### 5.2 Distinct reciprocal shadows do not give Weyl cancellation

**Paper proof.** A counterexample with the packet length and modulus scale of the binary reciprocal problem is $Q=2^{3t}+1$ with start 1. The powers $2^j$, $0\le j<6t$, give distinct residues modulo $Q$. For $j<3t$ they are the positive powers below $2^{3t}$. For $j\ge3t$ their residues are the negatives of those powers, and the two lists are disjoint because no sum of two powers of two from the first list can equal $Q$. They return to 1 at $6t$. The sum of their circle distances to zero after division by $Q$ is $2(2^{3t}-1)/Q<2$. Consequently the average of $\exp(2\pi i2^j/Q)$ tends to one, using the bound $|e^{2\pi i x}-1|\le2\pi\|x\|$. The actual prescribed-start test of GF-276 still requires information about the arithmetic numerator. Distinct residues and the correct period scale alone allow this concentration.

**Open.** For the actual reciprocal, the required quantity is the maximum absolute fixed-frequency prefix sum over the prescribed interval $[3t,9t)$, divided by $t$. A moment bound averaged over starting residues leaves the actual residue to be controlled. For cubic Lambert irrationality the qualifying carry-safe cuts need the actual weighted gaps at the delayed thresholds of GF-276. Finite searches, signed sums at fixed shifts, and cancellation averaged over a set of scales without the necessary growing-shift error do not supply those cuts. A reduction demanding a sum of errors over a growing set of shift vectors needs a bound on that sum, for example a uniform error smaller than the reciprocal of its cardinality times a quantity tending to zero. [Prescribed-start and cubic Lambert gates](../phase42/w1-joint-crossapp-sol.md#5-h3--prescribed-start-reciprocal-sums-and-cubic-qualifying-gaps) · [Fixed-shift ordinary-scale result](../phase41/w1-stoneham-classical-sol.md)

### 5.3 Rationally related cap-M clocks and an almost-sure rate

**Paper proof.** Fix an unpaired positive Bernoulli continued-fraction measure on at least two digits from $\{1,\ldots,M\}$ as in GF-262. Let $f_i$ be real analytic on a common connected neighborhood of the support, let $b_i\ge2$, let $\lambda_i>0$ be rational, and let $h_i$ be integers. Take a positive common denominator $q$ with $a_i=q\lambda_i\in\mathbb Z$. Group indices by $B_i=b_i^{a_i}$. Within each group require that every nonzero rational combination of the $f_i$ be nonconstant. Then for almost every $x$ the simultaneous orbit with coordinates

$$
 b_i^{\lfloor\lambda_i n\rfloor+h_i} f_i(x)\pmod1
$$

is uniformly distributed on the torus. For any fixed nonzero integer frequency, its normalized Weyl sums are $O_{x,\varepsilon}(N^{-1/2+\varepsilon})$ for every $\varepsilon>0$, with constants also depending on the fixed data and frequency.

For a residue $n=qu+r$, the coefficient of $f_i$ in a Weyl phase is an integer frequency times $b_i^{\lfloor\lambda_i r\rfloor+h_i}B_i^u$. The fixed multipliers are rational even at negative offsets. The derivative of the top nonzero group is nonzero by hypothesis. For two indices $u>v$ on this slice, the derivative norm of the difference is bounded below by a positive constant times $B^u$ for large $u$, where $B$ is the largest active effective base. Indeed its leading term has factor $B^u-B^v\ge(1-1/B)B^u$, and all lower groups are bounded in norm by a constant times the next smaller base to the power $u$. The direction-uniform GF-262 Fourier bound gives geometric decay in $u$ for the off-diagonal correlations. The sum of their absolute upper bounds over all $u>v$ is finite. Thus the squared norm of a Weyl sum on any interval of positive integer length $L$ is $O(L)$ in this measure.

At scale $2^j$ any prefix is a disjoint union of at most $j+1$ dyadic blocks. Cauchy–Schwarz bounds the expected square of the maximum over all prefixes by $(j+1)$ times the sum of the expected squares of the sums over all dyadic blocks. Total block length at each depth is $2^j$, so this is $O((j+1)^2 2^j)$. Markov with threshold $2^{j(1/2+\varepsilon)}$ and Borel–Cantelli now give the stated rate on all prefixes. Combine the finitely many slices and intersect the full-measure sets for the countably many frequencies and a sequence of positive $\varepsilon$ tending to zero. The Weyl criterion gives the result. The GF-262 norm estimate uses Li’s Fourier decay as **External input**. This is an almost-sure rate with measure-dependent and sample-dependent constants. Explicit constructive selection with certified constants for this mixed family remains **Open**. [Li, Theorem 1.5](https://arxiv.org/abs/1811.06484) · [GF-262 direction-uniform transfer](../phase41/w3-cross-track-exploitation-astra.md#5-unpaired-bounded-continued-fractions-and-prescribed-windows)

## 6. Formalization and engine interfaces

These are statement and certificate specifications. The new finite certificates are Python replays. **Kernel-verified** ingredients and **Lean-supported paper proof** applications retain the scope of their existing source modules.

- **Clocks.** Input integer-polynomial or quasipolynomial stream data, finite head and radix. Return rational masses by residue, sparse prime-radical vectors for the orientations, and minimal polynomials from an earliest rational dependence. Verify nonnegativity, normalization, rational interior bins, and the digit criterion in (1). For a joint request use one product of shared phase boxes, subdivided by exact race inequalities, with each coordinate’s digit offset attached to its modular clock.
- **Theta and Euler.** Input prime-power factors and certified local orders. Compute (3) in decreasing prime order before making the oriented row table. Verify local periods and the Gauss or three-adic drift identities as modular lemmas. For the Euler analyzer, a unit-group certificate, the prime-power cylinder counts, the zero-row mass and the two orientation counts suffice for the stated decisions.
- **Increment and substitution.** Input radix, clock, word width and levels. Output the initial cyclic histogram, signed sparse changes, and the radius (5). A rational affine or joint request retains any specified residue state in the histogram. For substitutions use the finite word-incidence matrix and the lower cylinder bound to certify the reduction to endpoints, then greedy extension to enclose their radix values.
- **Kempner and recurrences.** For Kempner, use the residue-state cycle and one lift of the primitive-root test at $p^2$. The ceiling lemma handles all prime powers and all fibers. For weighted Stern and Gould use the dyadic block identities and the supplied GF-277/GF-293 transition laws. The Gould discrepancy induction works on pairs of rational one-sided CDF values with the same two jumps in every coarse cell.
- **Stoneham.** Input degree and prime for descent or a precision for direct dyadic partition. For descent, verify closure of the finite set containing the initial row under both updates, and verify nonzero output residues. For the dyadic certificate, verify the live-state valuation bound, the exact left-point losses and the coverage of the accepted partition. The separate paper lemmas implement dyadic-cut truncation, descent, and the application of the existing Lean transfer.

Replay with `python -B scripts/phase44_general_discovery_sol.py`. The full run took about seven minutes in the round-four review, mostly for degree 256. Add `--no-degree-256` for a quick local run. The finite checks cover the modular and algebraic data, worked cases, Stoneham transition closures and the degree-256 dyadic partition, and the rational discrepancy enclosure. Each asymptotic conclusion uses the indicated proof and hypotheses. No benchmark status changes are proposed by these certificates. [Zero-float verifier](../../scripts/phase44_general_discovery_sol.py) · [Existing Lean ingredients](../../NormalityChecker/IntrinsicDiscovery.lean)
