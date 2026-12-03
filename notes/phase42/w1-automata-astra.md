# Fixed theta denominators and algebraic word frequencies of sums of quadratic series

## §6 Wave I structured header · W1-D-Automata-Astra

- **Exact mathematical target.** Determine finite normality orders under denominator scaling, and compute every word frequency of a finite rational combination of unary quadratic series, including the case of several competing tails.
- **Established inputs.** GF-255 gives the one-clock law and dilated de Bruijn construction. GF-256 treats the two Euler clocks. GF-257 concerns simultaneous observations. The order-two denominator 5 and order-three denominator 15 examples both use the argument −1/16. [One-clock proof](../phase41/w1-qseries-automata-wildcard-astra.md) · [Euler clocks and CM inputs](../phase41/w1-euler-automata-astra.md) · [Order-three example](../phase41/w3-cross-track-exploitation-astra.md#4-order-three-and-a-same-argument-joint-law)
- **Current decisive obstruction.** A prime in one square-exponent head drift can divide the period of another local factor. Reduction at isolated prime powers does not settle every composite denominator. For the complete Euler powers, positions move and coefficients collide when their trailing binary zeros are removed.
- **Proposed method.** Combine terms with the same leading square-root boundary exactly, including terms a bounded distance apart. The remaining independent coordinates divide into boxes. Within a box, the next sign is the sign at the least of independent uniform waiting distances.
- **Independent alternative.** Enclose a complete binary prefix between two dyadic truncation bounds, then compare its certified words with predictions from the original, ungrouped exponents. For the three-clock volumes use both a fixed four-coordinate algebra and a variable-rank squarefree-radical implementation.
- **Weakest sufficient new theorem.** Haar equidistribution on each absolute digit-clock class and separation outside small boundary and tie strips suffice for the frequency formula. To force a fixed-function ceiling for the positive triangular theta it suffices to pair opposite nonzero heads and exhibit a positive mass of positive-side zeros.
- **Evidence classification.** **Paper proof** for the limiting laws and obstructions in §§1–4 and §6. **Finite certificate** for the stated exhaustive finite decisions, modular arithmetic and prefix measurements. **External input** for the classical series identifications and the CM inputs to the §5 paper proof. The CM argument was not audited by the cross-model review. **Conditional** for the carry/sign criterion in §5. **Open** cases are stated separately. Cross-model review is not independent human peer review.

Throughout, observe the canonical digits of the fractional part, also for negative values. An order is an overlapping order unless a stride is specified. Exact order zero means failure of simple normality.

## 1. Fixed arguments and the minimum denominator in the Jacobi family

**Paper proof.** Write $T_n=n(n+1)/2$, $\psi(q)=\sum_{n\ge0}q^{T_n}$, and $\phi(-q)=1+2\sum_{n\ge1}(-1)^nq^{n^2}$. For every positive integer $d$, the binary expansion of $\psi(1/2)/d$ has one-frequency strictly below $1/2$. Its exact normality order is therefore **zero for every denominator**. In contrast $\phi(-1/2)/d$ is simply normal for every $d$. It has exact order one at every prime power, at every denominator of odd radix order or twice odd radix order, and at every odd denominator supported entirely on primes of even radix order. Here and below powers of 2 in a binary denominator merely shift the expansion. [Theta Fourier definitions](https://dlmf.nist.gov/20.2.i) · [Triangular identities and oriented word law](../phase41/w1-qseries-automata-wildcard-astra.md)

To see the first claim, take $d$ odd and extend the periodic increments $u_n=2^{-T_n}\bmod d$ to all integer indices. Define $H_{-1}=0$ and $H_n-H_{n-1}=u_n$. A forcing period repeated $d$ times closes the head, so uniform counting on one closed cycle applies. Since $u_{-1-n}=u_n$, reflection gives $H_{-2-n}=-H_n$. After any common rotation by a power of two, the nonzero heads occur in opposite pairs and contribute equal numbers of zeros and ones. A zero always faces a positive tail. If $z$ is the fraction of zero rows, the one-frequency is $(1-z)/2$; the row $-1$ gives $z>0$. Row $n$ has weight $T_{n+1}-T_n=n+1$. The total weights in the residue classes modulo the closed forcing period are therefore asymptotically equal, as also follows from §2. The argument works for every positive numerator and dilation. For the signed square theta start at $H_{-1}=-1$, put $u_n=2(-1)^n2^{-n^2}$, and include row zero. Then $H_0=1$ and $H_{-1-n}=-H_n$ by $u_{-n}=u_n$. The next signs at the paired rows are opposite. This pairs even the two sides of zero and proves simple normality.

**Drift reduction.** For $a\phi(-2^{-h})/d$, with $(a,d)=1$, $a,h>0$, let $o$ be the order of 2 modulo odd $d$ (use 1 at $d=1$). Set $P=\mathrm{lcm}(2,o/\gcd(o,h))$. Apply the preceding square recurrence with exponent $hn^2$ for $P$ rows, and let $C$ be the head drift. Put $g=\gcd(d,C)$, $m=d/g$. Conditional on each row and digit clock, repeated forcing blocks visit all $m$ lifts of the reduced residue with equal weight. Equivalently, the oriented site has law $(J+X_g)/m$, where $X_g$ is the oriented site for denominator $g$ with the same numerator, and $J$ independently takes $0,\ldots,m-1$ uniformly. For a negative-side zero this description assigns the right endpoint of each little interval; for a positive-side zero it assigns the left endpoint. At interior lifts the two conventions give the same cyclic grid except for the choice of 0 or 1. For $B=2^k$ the mass below $j/B$, $0<j<B$, is

$$
\frac{\lfloor mj/B\rfloor+\Pr(X_g<\{mj/B\})}{m}.
$$

Multiplication by $m$ permutes the nonzero cut indices modulo $B$. Thus uniformity at $d$ and $g$ is equivalent for **each** order. One may iterate the reduction, recomputing the forcing period after every descent. The actual probabilities at the two denominators generally differ. This is the drift-lift argument of GF-256 specialized to square heads.

**An undilated quadratic Gauss sum.** At an odd prime $p$ write $o=\mathrm{ord}_p2$. For odd $o$, the row period $2o$ and the clock $o$ give only one factor of two in the counting denominator, even after an odd drift repetition. The same holds at all powers of $p$ since their orders divide $op^{a-1}$. For even $o$, put $\zeta=2^{-1}\bmod p$ and $S(z)=\sum_{n\bmod o}(-1)^n z^{n^2}$. In $S(\zeta)S(\zeta^{-1})$, set $n=m+t$. Summing the geometric series in $m$ kills all $t$ except $0,o/2$. Each survivor contributes $o$, since $\zeta^{o/2}=-1$ and $(-1)^{o/2}\zeta^{(o/2)^2}=1$. Thus the drift $2S(\zeta)$ is a unit modulo $p$. Reduction leaves denominator 1.

For even $o$ and $p\ge5$, put $L_j=op^j$. The integer modular sums $C_j=\sum_{n<L_j}2(-1)^n2^{-n^2}$ are interpreted in the localization at $p$. They satisfy $C_j\equiv p C_{j-1}\pmod {p^{j+1}}$ for $j\ge1$. Indeed $z=2^{-L_{j-1}}\equiv1\bmod p^j$ by binomial lifting. Replacing $n$ by $n+lL_{j-1}$ multiplies the summand by $z^{2nl+l^2L_{j-1}}$. Modulo $p^{j+1}$ its linear expansion about 1 suffices. Both $\sum_{l<p}l$ and $\sum_{l<p}l^2$ vanish modulo $p$. Thus $v_p(C_j)=j$. At $p^a$ the valid forcing block $L_{a-1}$ removes one factor of $p$ by drift reduction; iteration proves the claim. For a composite supported entirely on primes of even order, choose its largest prime $p$ while $p\ge5$. In the global forcing period use the least common multiple of these local blocks (at $3^a$ use $2\cdot3^{a-1}$). For each smaller prime $q$, the local block length divides $(q-1)q^{a_q-1}$, which is prime to $p$. Repetition therefore preserves the local drift valuation at $p$. Iteration reduces this entire semigroup to 1 or a power of 3.

**The missing factor of two.** If $v_2(o)=1$, both the forcing period and the rotation length have precisely one factor of two for the undilated signed square theta. Closing the forcing block by an odd number of copies preserves this. At each nonzero head the cyclic binary expansion has as many transitions 01 as 10, since returning to the initial bit requires as many rises as falls. Complementing the cyclic string preserves its number of 01 transitions. The reflection $n\mapsto-1-n$ pairs distinct rows (the row length is even), and their contributions to 01 are equal. A zero row contributes no transition. Thus the 01 count is even in a table of size four times an odd integer; its mass cannot be $1/4$. This also applies at $3^a$, since its radix order divides $2\cdot3^{a-1}$ and is even. Together with the Gauss-sum descent and the odd-order argument this proves all the claimed exact-order-one obstructions.

**Minimum-denominator classification with variable dilation (Paper proof and Finite certificate).** In the binary family $a\phi(-2^{-h})/d$ the minimum reduced odd denominators at exact orders 1, 2, 3, 4 are respectively **1, 5, 15, 255**. With the numerator fixed at one they are **1, 5, 15, 527**. Witnesses at order four are

$$
\frac{11}{255}\phi(-2^{-8}),\qquad \frac{1}{527}\phi(-2^{-8}).
$$

All sixteen four-bit words have mass $1/16$ in each. The word 00000 has mass zero in the first and $7/200$ in the second. In the first the two head orbits are rotations of the eight-bit strings for $11/255$ and $244/255$. In the second the forcing block has ten rows, zero drift, and forty rotations. The order-two and order-three witnesses have $h=4,a=1$. In particular **7 cannot give even order two** for any numerator or dilation, by the odd-order clock obstruction.

Here is the exact test for all denominators, and a terminating minimum algorithm for every $k$ with free numerator and dilation. After drift reduction, count one unit at each row and clock, placing $v=a2^uH_n\bmod g$ in bin $\lfloor Bv/g\rfloor$ except that $v=0$ facing a negative tail goes in bin $B-1$. Test equality of bins at $k$ and failure at $k+1$ for exact order. Enumerate $h=1,\ldots,o$, and unit numerators modulo $d$ up to multiplication by 2. Positive representatives suffice; a negative sign reflects all words. The residue of a positive numerator fixes the interior sites and it preserves the tail sign at zero. In ascending odd $d$ start at $2^k-1$; the GF-255 de Bruijn construction supplies the finite upper bound $2^{2^k}-1$ for the free-numerator minimum. To decide a particular denominator for numerator one use precisely the same test with $a=1$. The verifier exhausts every smaller candidate for both displayed lists. Even denominators introduce only a finite binary shift.

**Attainment of the support bound.** For the signed square Jacobi family in radix $b$ with denominator $d=b^k-1$, the radix order is $k$ (including the convention at 1). The forcing period divides $\mathrm{lcm}(2,k)$ and the drift repetition divides $d$. Uniformity therefore requires $b^k\mid k\,\mathrm{lcm}(2,k)$. For $b\ge3$ the left side exceeds $2k^2$ for every $k$. For $b=2$ the divisibility leaves only $k=1,2,4$ (for $k\ge7$, $2^k>2k^2$). The finite tests at 3 and 15 exclude the latter two. Thus **binary order one is the only equality case** in this family, even with numerator and dilation free. The sharp unrestricted GF-255 construction uses a different coefficient family.

More generally, a factor $p\ge5$ of even order can be peeled from $d$ whenever $p$ divides none of the orders of 2 at the other prime powers. Use one common forcing block that is a multiple of $L_{a-1}$ at $p^a$ and of the other forcing periods, with repetition prime to $p$ at $p^a$. Its drift $C$ has valuation exactly $a-1$, and therefore $\gcd(d,C)=\gcd(d/p,C)$. Drift reduction with this same block proves equivalence of every uniformity decision at $d$ and $d/p$. The verifier uses this descent and counts the 01 transitions on each remaining doubling orbit; stationarity and complement symmetry reduce order two to this single count. This extends the exhaustive undilated signed-theta result to **every denominator through 50,000**, all of exact order one. The optional `--direct` replay corroborates the descent by counting the full lifted row and clock cycle at every odd denominator through 1,000.

The following necessary prime-divisibility chain (not exercised by the replay) applies to an undilated witness of order $k\ge2$. Peel every eligible even-order prime $p\ge5$ until none is left. In the surviving denominator the order $o$ must have $v_2(o)\ge\max(2,\lceil k/2\rceil)$: the transition argument excludes smaller valuations than 2, and the row/rotation count otherwise has exactly $2v_2(o)$ factors of two. Choose a prime $p_0$ attaining this valuation of the radix order (lifting to an odd prime power adds only odd factors). It is at least 5. Failure to peel $p_0$ supplies a different prime $p_1$ with $p_0\mid\mathrm{ord}_{p_1}2$: the extra prime-power part in an order at $p_1^{a_1}$ is a power of $p_1$. In particular $p_1>p_0$. Repeat whenever the new prime has even order. Strict increase forces termination at an odd-order prime. Every prime of this chain must divide the original denominator. In particular $d\ge p_0(2p_0+1)$, since $p_1-1$ is an even multiple of $p_0$. Growing the exponents of a fixed set of primes cannot yield unbounded orders.

**Open.** For the fixed undilated $\phi(-1/2)$, composite denominators outside the classes above might realize higher orders. For example a larger odd-order prime can contribute a period divisible by a smaller even-order prime. The finite scan of every odd $d\le255$ gives no order-two case for any of $\phi(-1/2),\theta_3(1/2),\psi(1/2)$ or $\sum(-1)^n2^{-T_n}$ divided by $d$. Only the positive triangular function has been excluded at all denominators by the first proof. The existential unbounded-order question across these fixed functions remains open here.

## 2. A word-frequency algorithm for every finite quadratic sum

**Theorem (Paper proof).** Let $b\ge2$ be integral. Take finitely many eventually increasing integer-valued $Q_i(n)=A_i n^2+B_i n+C_i$, with rational coefficients and $A_i>0$. Take explicitly given rational quasipolynomial coefficients of bounded common denominator, including finitely many specified initial exceptions, and rational multipliers and constant term. For the resulting real $Y$ evaluated at $1/b$, every fixed overlapping word frequency exists and is computable by field arithmetic in

$$
K=\mathbb Q\bigl(\sqrt{A_i/A_j}:1\le i,j\le r\bigr).
$$

The same holds for starts on any specified arithmetic progression. Every nonconstant word has **rational** frequency. In fact only the two words made entirely of 0 or entirely of $b-1$ can have irrational mass. If all leading coefficients have rational square ratios, **all** frequencies are rational. Order-by-order normality is decidable; at a coprime denominator $d$ there are at most $d+1$ positive-frequency words of any given length.

**1. Normalize the input.** Clear denominators to write the numerator as an integral polynomial-growth series plus a finite head, divided by $d$. If $d=u d'$ with $u$ supported on primes dividing $b$, multiply the numerator by $b^h/u$ and use denominator $d'$ to study $b^hY$. Choose $h$ divisible by the requested stride; finite shifts preserve its limits. Below $(b,d)=1$. Finite integer Laurent terms have normalized residues computed with $b^{-1}\bmod d$.

**2. Merge bounded-distance terms before taking signs.** Partition the indices by $A_i/A_j$ being a rational square. In a class write $A_i=A s_i^2$ for positive rationals $s_i$. Clear denominators in $m=L s_i(n+B_i/(2A_i))$, simultaneously in the class, to make $m$ an arithmetic progression of integers. Then

$$
Q_i(n)=a m^2+\gamma_i,\qquad a=A/L^2,\quad \gamma_i=C_i-B_i^2/(4A_i).
$$

For each sufficiently large $m$, the active progressions and coefficient constituents depend only on $m$ modulo a known period. At a common $m$ take the **largest** active offset $\gamma$ and replace all these terms by one at $e=a m^2+\gamma$ with coefficient $\sum_i c_i(n_i)b^{\gamma-\gamma_i}$. The offset differences here are nonnegative integers. This identity at the evaluation point accounts for exact exponent coincidences, cancellation at distinct exponents and bounded carries. For instance $b^{-m^2}-b\,b^{-m^2-1}$ vanishes identically at that point. Dropping zero polynomials and passing their finitely many roots leaves a periodic list of active $m$ classes with eventually constant signs on each. Keep the missing finite terms in the head. A class with no surviving rows disappears. If none survive, return the rational periodic-orbit law, using terminating digits at zero.

**3. Compute exact periods in each group.** Let $o=\mathrm{ord}_d b$, with $o=1$ at $d=1$. For a group use zero increments on inactive classes, and increment $c(m)b^{-e(m)}\bmod d$ on active ones. On a constituent progression the rational polynomial values modulo $d$ and the exponents modulo $o$ repeat: a translation of the progression variable by a multiple of the polynomial denominator times the modulus suffices by binomial expansion. Take a common forcing period $P$ including signs and the active positions. If its drift is $C$, then $P d/\gcd(d,C)$ closes both the head and the rows, by addition of $C$ on each recurrence. This is the shortest multiple of $P$ closing the head. If a minimal full state period is desired, test the divisors of this closing period against the cyclic array of heads, active flags and signs. Include the finite initial head exactly once across all groups. Its normalized residue may instead be stored separately.

**4. Form the phase boxes.** For each surviving group use the coordinate $x=\sqrt{t/a}\bmod T$, where $T$ is its closing lattice period. Each interval from a surviving $m$ to its successor has integer width $\Delta$, head $H$ just after $m$, and sign $\sigma$ of the term at the successor. A box chooses one such interval in every group; its normalized weight is $\prod_g\Delta_g/T_g$. Groups from different square classes have independent uniform phase coordinates, even along any fixed clock progression. To prove this, a nontrivial character has phase $\lambda\sqrt t$ with $\lambda=\sum_g k_g/(T_g\sqrt{a_g})\ne0$. Distinct rational square classes of square roots are linearly independent over the rationals. Indeed after removing rational factors they are distinct basis monomials in the square roots of distinct primes. Inductively the sign-change automorphisms separate these monomials: a square root of a new prime in the preceding field would have to be an eigenvector of every sign change, hence a rational multiple of one basis monomial, contradicting its square. This also proves the induction step for the degree and sign changes. On a fixed progression the character sum differs from its integral by $O_\lambda(\sqrt N+1)$, by integrating the absolute derivative on the intervening intervals (constants may depend on the progression). Substitution $y=\sqrt t$ and one integration by parts give the same bound for the integral. The Fourier criterion for equidistribution proves the claim. In the original coordinates the Haar measure is on the corresponding subtorus: all coordinates within a square class are rational-speed images of the **same** circle. Refining one circle to a common period, including denominator clearing, implements these relations without assuming pairwise independence of commensurate phases.

**5. Resolve the endpoint by an explicit polyhedral volume.** Fix $t\bmod o$ and a box. Rotate the sum of its heads, including the finite head, by $b^t\bmod d$. If the residue $v$ is nonzero, place the whole box at $v/d$. Otherwise let $\delta_g$ be the remaining distance to the right edge of its interval. For that group the distance in digit positions to its next exponent is

$$
2\sqrt t\,\sqrt{a_g}\,\delta_g+O(1).
$$

The least $\sqrt{a_g}\delta_g$ selects the next sign. These comparisons cut the box by affine hyperplanes. With $W_g=\sqrt{a_g}\Delta_g$ and $w=\min_g W_g$, the exact conditional probability of selection of $i$ is

$$
\pi_i=\frac{w}{W_i}\int_0^1\prod_{j\ne i}\left(1-\frac{w}{W_j}z\right)\,dz .
$$

Indeed the scaled remaining distances are independent uniforms on $[0,W_g]$ in the box. Condition on the candidate waiting distance and multiply the survival probabilities of its competitors. The integral is a polynomial integral with rational divisors $1,2,\dots$. Compare the rational squares $W_g^2$ to choose $w$. Only ratios of widths enter, so every term lies in $K$. Deposit these masses at 1 for a negative selected sign and 0 for a positive one.

To justify this replacement, remove strips of width $\epsilon$ around box faces and normalized-distance ties. Their upper densities tend to zero with $\epsilon$, by the equidistribution above; ties between independent coordinates have volume zero. In the complement the recorded head is exact eventually, the first future exponent is $\gg_\epsilon\sqrt t$ away and separated from any competitor by $\gg_\epsilon\sqrt t$. The following exponent of the winning group is also separated by $\gg\sqrt t$. The coefficients are polynomially bounded, and after merging the winning coefficient is a nonzero integer. The remaining absolute tail divided by the leading term tends to zero: at exponent distance $l$ there are boundedly many group terms, bounded by a fixed polynomial in $t+l$, and the relative geometric tail starts at $l\gg_\epsilon\sqrt t$. Consequently both the side and arbitrarily small magnitude of the tail are determined on the retained shifts. Accidental exact cross-group coincidences lie in the excluded strips. Let $\epsilon$ decrease after taking the prefix limit. This argument requires neither a uniform Diophantine rate nor a classification of the integer solutions of collision equations.

**6. Read the word.** For length $k$, send a site $s$ to $\min(b^k-1,\lfloor b^k s\rfloor)$. Interior grid sites cannot be cut points by coprimality. Average across boxes and clock classes, uniformly over the reachable rotations $b^{t_0+hj}$ for start stride $h$. A fixed word only needs equality tests on the coefficients of distinct squarefree radicals, so normality is a terminating exact test. Interior sites acquire only rational box weights. This proves the rationality assertion for all words except the two extreme constant words. The verifier implements the full procedure as **quadratic_word_law**, including rational coefficients, finite exceptions, radix shifts, square-class merging and eventual sign determination by forward differences. Its **word_law** entry point also accepts closing row tables directly. [Exact verifier](../../scripts/phase42_automata_astra.py)

For simultaneous observations of several sums, refine the same phase and clock partition with all their linear comparisons, then read the tuple. Volumes remain in $K$ by triangulating in the normalized box coordinates over $K$ (or integrating successively); this joint extension need not have the one-output rationality refinement. A nonproduct limiting one-digit joint law already excludes full joint normality.

## 3. Quadratic, quartic and unbounded-degree spectra

**Paper proof.** Put $S_a(q)=\sum_{n\ge1}q^{an^2}=(\theta_3(0,q^a)-1)/2$. Evaluate at $q=1/2$. For $-S_1+S_2$ the binary one-frequency is $1-\sqrt2/4$. For $-S_1+S_2+S_3$ it is the quartic number

$$
W=1-\frac{\sqrt2}{4}-\frac{\sqrt3}{6}+\frac{\sqrt6}{18}.
$$

Indeed all heads vanish modulo 1, the negative stream has the shortest width, and its winning volume is $\int_0^1(1-z/\sqrt2)(1-z/\sqrt3)\,dz$. The four independent sign choices on $\sqrt2,\sqrt3$ give four distinct conjugates, by linear independence of the basis. For either example the identical probability holds for $1^k$ at **every** length $k$, with complementary mass at $0^k$.

For a law also charging nonconstant words take $Y=-S_1/3+S_2+S_3$. The normalized residues of the negative square stream after $n=1,2,3,4$ are $1,0,1,0\bmod3$. The other numerators have zero residue. Conditional on either parity the remaining distance of the first phase is uniform on a unit interval, so the same $W$ applies on zero rows. The entire oriented law is

$$
\frac{1-W}{2}\delta_0+\frac14\delta_{1/3}+\frac14\delta_{2/3}+\frac W2\delta_1.
$$

In particular this formula gives the ordered two-bit probabilities directly, with one-frequency $1/4+W/2$. At every length $k\ge2$, its two alternating words each have probability $1/4$ and its two constant words have the displayed endpoint probabilities. No other word has positive frequency.

**Arbitrarily high algebraic degrees.** For distinct primes $p_1,\ldots,p_r$, take $-S_1+\sum_j S_{p_j}$. The frequency of the maximal binary digit is

$$
\sum_{J\subseteq\{1,\ldots,r\}}\frac{(-1)^{|J|}}{(|J|+1)\sqrt{\prod_{j\in J}p_j}} .
$$

Integrate the product of the $r$ linear survival functions. Every singleton coefficient is nonzero; hence a sign-change automorphism that fixes the sum must fix each $\sqrt{p_j}$. Its degree is exactly $2^r$. This gives unbounded **algebraic degree of digit frequencies**, already with denominator one. These are nonnormal values.

**Density.** For $-S_m+S_n$ with $m/n$ a nonsquare rational, put $u=\sqrt{m/n}$. The negative stream wins with probability $1-u/2$ for $u\le1$, and $1/(2u)$ for $u\ge1$. The allowed $u$ are dense on the positive axis (for instance use $\sqrt2$ times a positive rational). This continuous function has image $(0,1)$, so even two square-theta streams give a dense spectrum in $[0,1]$. Both endpoints are realized by single streams of constant sign. The argument applies in every native radix, with the maximal digit replacing the binary one.

## 4. Searching over polynomial Euler operators, including prime powers

**Paper proof.** For a fixed coprime denominator $d$ one can decide whether **any nonzero integer polynomial** $P$ gives a requested overlapping or aligned word law for $P(D)E/d$ or $P(D)(E^3)/d$ at $1/b$, where $D=q\,d/dq$ acts before evaluation. In particular the test ranges over all operator degrees. For rational polynomials first specify or clear the common coefficient denominator. For a sum with a separate operator on each of $E,E^3,\theta_3$, the three leading square classes are distinct. Independent enumeration of these tables and signs therefore suffices for a search over the whole operator tuple. For specified operators §2 also handles persistent ties. This decision ranges over polynomial functions on residues and both eventual signs; it excludes the identically zero operator, which may be tested separately.

Let $(x)_j=x(x-1)\cdots(x-j+1)$, $(x)_0=1$, and take the first $J$ with $d\mid J!$. Every integer polynomial has an integral falling-factorial expansion by triangular elimination. On every integer, $(x)_j$ is divisible by $j!$. Thus enumerate

$$
P(x)\equiv\sum_{j<J}a_j(x)_j\pmod d,\qquad
0\le a_j<d/\gcd(d,j!).
$$

Two distinct lists differ modulo $d$ at the smallest differing index $j$ evaluated at $x=j$: higher terms vanish and $j!$ times the difference is nonzero. Both signs at infinity are realizable for every table by adding $\pm d x^M$ in a sufficiently high degree. The empty list works for $d=1$. This removes any need to bound the degree of a prospective operator by experiment.

**External input.** Euler's pentagonal identity gives two exponents $e_\pm=n(3n\pm1)/2$ per positive row, both with sign $(-1)^n$. Jacobi's cube identity gives $T_n$ with coefficient $(-1)^n(2n+1)$. Each coefficient is multiplied by $P(e)$ before forming the head. The initial term is $P(0)$. [Euler product and pentagonal theorem](https://dlmf.nist.gov/27.14.ii) · [Euler and cube row formulas](../phase41/w1-euler-automata-astra.md#1-k1-k3-and-k4-local-cancellation-and-a-synchronized-crt-decision)

**Paper proof.** Euler's outgoing digit gaps have leading slopes $1,2$, so each row has relative weights $1,2$ after $e_-,e_+$. The cube has one row type. Head increments are $cP(e)b^{-e}$; the next term uses its classical sign times the eventual sign of $P$. The construction of §2 closes the rows at every prime power and without a primitive-root hypothesis. For odd $d$, $2\,\mathrm{lcm}(d,\mathrm{ord}_d b)$ is a valid closing length: locally at $\ell=p^a$ the shift by $\mathrm{lcm}(\ell,\mathrm{ord}_\ell b)$ reverses every increment, by the parity/unique-involution calculation of GF-256. Take the same absolute rotation across local factors. A start congruence $t=t_0\bmod h$ restricts the rotation to $b^{t_0}\langle b^h\rangle$; the row weights stay the same.

**Finite certificate with paper transfer.** At $d=3$, the 27 polynomial residue functions and both possible signs yield exactly 15 distinct overlapping two-bit laws for $E$ and 3 for $E^3$; neither list contains the uniform law. This excludes **every** integer polynomial operator at this denominator. At $P(x)=x^2-x+1$, the four overlapping pair frequencies in lexical order include:

- For $d=7$ (nonprimitive prime), $E$ gives $(85,104,104,85)/378$, and $E^3$ gives $(23,40,40,23)/126$.
- For $d=9$, $E$ gives $(17,9,9,19)/54$, and $E^3$ gives $(12,7,7,10)/36$.
- At $d=25$, $E$ gives $(327,283,283,307)/1200$, and $E^3$ gives $(101,97,97,105)/400$.

For comparison, at $P(x)=x,d=5$ the verifier recovers the overlapping $E$ pair law $(77,49,49,65)/240$, while the aligned base-four digits have law $(12,9,9,10)/40$. A claim about overlapping pairs alone does not determine the aligned law. Rational combinations of Euler and theta derivatives use the summed head and the **first** surviving sign as in §2, including merging the two Euler branches within one square class.

## 5. Removing trailing binary zeros from the Euler powers (CM proof from external inputs)

Let $a_r(n)=[q^n]E(q)^r$, and sample nonzero coefficients through $N$. Write $\mathrm{odd}(x)=|x|/2^{v_2(x)}$ for $x\ne0$.

**External input.** The following paper proof uses the cited CM coefficient, support, width and gap estimates. The cross-model review did not audit this argument. No result in §§1–4 or §6 uses the odd-part or valuation conclusions.

For $r=2$ the odd parts are **bounded in relative probability**: for every $\epsilon>0$ a fixed $M$ leaves upper relative density at most $\epsilon$ with odd part above $M$. For $r=4$ one has, in relative probability,

$$
\frac{\log\mathrm{odd}(a_4(n))}{\log n}\longrightarrow\frac12,
\qquad \frac{v_2(a_4(n))}{\log n}\longrightarrow0.
$$

The same probability statements hold when endpoints are weighted by their preceding support gaps. In particular the divergence of the low-bit valuation at almost all supported fourth-power endpoints (GF-256's companion calculation) still leaves odd parts of essentially full logarithmic width. [Square prime factors and gap estimate](../phase23/euler-square-and-higher-order-tower.md#1-the-signed-coefficients) · [Fourth-power width, CM support and valuation](../phase41/w1-euler-automata-astra.md#6-l3l4-size-and-low-bits-on-the-complete-higher-power-support)

For the square take the multiplicative index $m=12n+1$. At a split prime $p\equiv1\bmod12$ its local coefficient at $p^e$ is $(e+1)\epsilon_p^e$, $\epsilon_p=\pm1$; other good primes on the support have even exponent and absolute factor one. Thus a first-power factor has odd part one. For the fourth power use $m=6n+1$. Its weight-two CM split-prime trace is the sum of a generator of a prime above $p$ in the Eisenstein integers and its conjugate, with generator chosen up to a unit by the Hecke character. In lattice coordinates this is one of finitely many nonzero integral linear forms. At inert primes a first power is unsupported. We use the previously established relative-density width law $\log|a_4(n)|/\log n\to1/2$. [Serre, §§2.2–2.4](https://doi.org/10.1017/S0017089500006194)

Here are the estimates needed to pass from primes to the whole support. In each case the count $S(X)$ of supported multiplicative indices is comparable to $X/(\log X)^\alpha$, with $\alpha=3/4$ for the square and $1/2$ for the fourth power. Removing an exact prime-power factor from a supported index leaves a supported index. If a set of exceptional prime powers has counting function $O(z^{1-\delta})$, the fraction of supported indices containing any exceptional exact factor $v>Y$ tends uniformly to zero as $Y\to\infty$ in upper limit. For $Y<v\le\sqrt X$, count $S(X/v)\ll S(X)/v$; for $v>\sqrt X$, use $X/v$ and dyadic summation. The latter total divided by $S(X)$ is $O((\log X)^\alpha X^{-\delta/2})$. The reciprocal sum for the former has a convergent tail.

For $r=2$ take all $p^e$ with $e\ge2$ as exceptional, with count $O(\sqrt z\log z)$. After discarding the indicated small proportion, all higher exact powers belong to a finite set depending only on $Y$. Their product of odd coefficient parts is bounded in terms of $Y$; the remaining first powers add nothing to it.

For $r=4$ also exclude the split primes with $v_2(a(p))\ge\eta\log_2 p$, for any fixed $0<\eta<1/2$, writing $a(p)$ for the Fourier trace. Count these in $[Z,2Z]$ by counting generators in a box of side $O(\sqrt Z)$. For each of the finitely many linear forms, division by its fixed content gives a primitive form. The congruence modulo $2^{\lfloor\eta\log_2 Z\rfloor-O(1)}$ fixes one lattice coordinate modulo that power for every value of the other coordinate, choosing an odd coefficient. This costs $O_\eta(Z^{1-\eta}+\sqrt Z)$ points. Thus at the retained indices only bounded exceptional exact factors contribute more than $\eta\log_2 p$ apiece at first powers; all higher exact powers there are bounded too. Hence $v_2(a_4(n))\le O_Y(1)+\eta\log_2 m$. Let $\eta\downarrow0$ and use the width law. For preceding-gap sampling use the cited bound $\sum g^\gamma\ll X(X/S(X))^{\gamma-1}$ for some $\gamma>1$; Hölder sends a set of relative size $\rho$ to total length $O(X\rho^{1-1/\gamma})$. The affine changes of index affect only constants.

**Carry test (Paper proof, digit implication Conditional).** A supported term in the binary expansion moves exactly from index $n$ to $n-v_2(a_r(n))$ with its signed odd coefficient. Equal new positions must be added. Even at these new positions, a negative future tail can propagate a borrow across an entire gap. For an integral-head series with aggregated coefficients $c_j$, at shift $t$ let $j>t$ be the first nonzero future index. If

$$
\sum_{l>j}|c_l|2^{j-l}<|c_j|,
\qquad 2^{t-j}\left(|c_j|+\sum_{l>j}|c_l|2^{j-l}\right)<2^{-k},
$$

then its next $k$ bits are all ones for $c_j<0$ and all zeros for $c_j>0$. This follows by bounding the tail above and below before taking the fractional part. If the inequalities hold on a set of starts of density one, the extremal word laws reduce to the corresponding signed gap weights there. No such hypothesis has been proved here for the fourth power. For the square the known signed preceding-gap reduction on the original support still leaves its weighted sign average open. Odd-part tightness is about coefficient sampling, and does not determine that average.

**Finite certificate.** The coefficient-space checks use pentagonal convolution through index 1024. Over the integers $E(q)^2=E(q^2)+2H(q)$, so $E(q)^4\equiv E(q^2)^2\bmod4$ by squaring. Both congruences hold coefficient by coefficient in the replay. After exact trailing-zero transport and collection, the nonzero counts in the truncated polynomials change from 494 to 431 and from 673 to 528 for the second and fourth powers respectively. Exact evaluation of the two sides as dyadic integers agrees. These are finite polynomials; later coefficients may move into the measured range.

## 6. Partial theta and polygonal examples

**Paper proof.** For the ordinary $s$-gonal exponents $G_s(n)=((s-2)n^2-(s-4)n)/2$ and $s\ge3$, take the difference of positive-index triangular and $s$-gonal partial theta series,

$$
\sum_{n\ge1}q^{T_n}-\sum_{n\ge1}q^{G_s(n)} .
$$

If $s-2$ is nonsquare, its maximal-digit frequency at $q=1/b$ is $1/(2\sqrt{s-2})$ for every $b\ge2$. There is one unit interval per index in each original phase. The two widths have ratio $\sqrt{s-2}$, and the negative stream has the longer width. The same mass falls on each constant maximal-digit word, with complementary mass on the all-zero word. If $s=6$, $G_6(n)=T_{2n-1}$ exactly. After cancellation the even triangular terms remain with positive coefficients, so the maximal-digit frequency is zero. At $s=3$ the two series cancel identically.

If $s-2=k^2$ with $k\ge3$, the two streams belong to one square class. In the triangular coordinate $T_x=x(x+1)/2$, solving $T_x=G_s(n)$ gives $x=kn-(k+1)/2+1/k+O(1/n)$. Its limiting fractional part $\delta$ is $1/k$ for odd $k$ and $1/2+1/k$ for even $k$. Since $0<\delta<1$, each sufficiently late polygonal term lies strictly between consecutive triangular terms. In each period of length $k$ in this coordinate, the gap ending at the negative term has limiting width $\delta$. By the one-class gap weights of §2, the maximal-digit frequency is $\delta/k$. For $s=11,18,27,38$ this gives $1/9,3/16,1/25,1/9$, respectively.

More generally a periodic choice of classes or signs, a false-theta subtraction of two branches, and a polynomial in the exponent applied before evaluation all stay in §2.

## Replay and scope

Run **python -B scripts/phase42_automata_astra.py** with assertions enabled. Its embedded source AST audit checks imports and prohibits floating-point literals and constructors, true division and infix powers. The replay uses integers, fractions and tuples or sparse vectors of rational square-root coefficients. It tests the drift reduction against full lifted row cycles on small moduli, the two order-four minima with their fifth-order failures, prime-power drift valuations, polyhedral volumes in two independent representations, the quartic conjugates, word marginals, operator laws, and the higher-power carry identities. [Exact replay](../../scripts/phase42_automata_astra.py)

**Finite measurement.** Summing the original three square streams of $3Y$ through exponent 4224, all coefficients have absolute value at most 7 and the remaining scaled tail has absolute value at most 7. Both endpoints certify the same 4096 binary fractional digits, containing 2003 ones. For 2592 individual three-bit starts the first nonzero omitted term dominates by an integer gap bound and the predicted word agrees with that prefix. The quartic limiting law follows from §2 and §3. There is no new Lean declaration or change to a benchmark status.
