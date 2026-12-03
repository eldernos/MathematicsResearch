# Exact logarithm searches and the binary denominator frontier

## Campaign §6 structured header

1. **Exact mathematical target.** Find exact logarithm identities whose rational Taylor prefixes have smaller full odd and shifted binary denominator growth at a given approximation rate. Decide whether this class can beat both Phase 41 coordinates and the CC-01 combined rate.
2. **Established inputs.** The Phase 40 prime-band law supplies the rational residue test. GF-249 and GF-250 supply the twelve-node control and the simultaneous local depth argument. CC-01 supplies the half-rate control. The asymptotic prime counts use the prime number theorem. [Phase 40 band law](../phase40/w1-joint-log-rays-astra.md#1-the-per-node-band-law) · [Phase 41 proof](../phase41/w1-log-frontiers-rays-astra.md#g1g3-two-explicit-identities) · [CC-01](../../docs/results.md#cc-01)
3. **Current decisive obstruction.** The longest cutoff group must have zero Taylor moments to remove its upper prime bands. Its available valuation columns shrink when the clearing budget shrinks. A dual certificate detects the resulting incompatibility in the bounded 24/10 search.
4. **Proposed method.** Generate rational arguments by height and contraction. Solve the exact prime valuation and breakpoint equations together. Enumerate bounded lattice points or selected nullspace sections, then certify surviving bands, precision and reduced denominators.
5. **Independent alternative.** Test exclusion by a dual linear combination on the unpruned matrix. Check word-observation inputs using an independent atanh enclosure of the target and direct reduced fractions at a common binary shift.
6. **Weakest sufficient new theorem.** For a uniform digit-law transfer via these prefixes, a cancellation estimate at each fixed nonzero harmonic in windows long enough to absorb the binary clearing delay would suffice, together with coverage and tail control. The rates proved here supply the tail and denominator data for that test.
7. **Evidence classification.** The identities and asymptotic deductions are **Paper proof**, the bounded search and rational checks are **Finite certificate**, and the prime number theorem is **External input**. The digit transfer described below is **Conditional**. Global optimality and classical digit laws are **Open**. Cross-model review is not independent human peer review.

## A1. Search specifications

Write $r_i=1+x_i$ with $0<|x_i|<1$, and use rational weights $a_i$. Let

$$
\ell_m(x)=\sum_{j=1}^m\frac{(-1)^{j-1}x^j}{j},\qquad
S_n=\sum_i a_i\ell_{\lfloor h_i n\rfloor}(x_i).
$$

All arguments and weights are reduced fractions. Equal $(x_i,h_i)$ pairs are combined, zero weights are removed, and the remaining pairs are sorted. Order, unreduced fractions and insertion of cancelling copies therefore give the same record. Different cutoff schedules for the same infinite identity can produce different prefixes. Coefficient height is the maximum of the absolute reduced numerator and denominator of every weight.

- **Binary dyadic search, partially explored.** The target is $\ln 2$ and the radix is 2. The two cutoff groups $(H,B)$ are $(2,1),(3,1),(23,11),(24,10),(24,11)$. The integer termwise precision budgets $P$ are 10 through 14 for $H\le3$ and $120,121,124,128,132$ for the other pairs. A clearing budget $D$ runs over multiples of $H$ or $B$ in $[13P/10,8P/5]$. For each $h\in\{H,B\}$, enumerate every $x=j/2^k$ with $1\le k\le\lfloor D/h\rfloor$, $j$ odd, $0<|j|<2^k$, and $2^P|x|^h\le1$. Thus node depth is at most 22 and both numerator and denominator of $r_i$ are less than or equal to $2^{23}$. Valuation primes are factored from the actual arguments, with no fixed smoothness filter on $r_i$. Prime support is bounded on each box by this height bound. Before enumerating weights, peel every non-target prime that occurs in only one remaining column. Use all cells above $B$ as exact zero constraints and enumerate the affine origin and every intersection of a chosen basis axis through the origin with a nonzero coordinate hyperplane. Retain at most 24 active nodes and coefficient height at most 100000. Alphabet generation, peeling and rational feasibility are exhaustive for each grid budget. Axis sections are a deterministic partial enumeration of feasible coefficients.
- **Binary dyadic exclusion, exhaustive.** Fix $(H,B,P)=(24,10,120)$ and $D\le191$. Use the same dyadic alphabet and impose $R(t)=0$ on $(10,24]$. The exclusion holds with every rational coefficient height and every support size in this finite alphabet. Replaying at $D=192$ yields a witness meeting the 24-node and 100000-height caps.
- **Near-one, smooth and addition-formula search, exhaustive.** The targets are $\ln 2,\ln 3,\ln 10$, with binary observation in view and unit cutoffs for the relation search. The alphabet is the union of $x=\pm1/d$ for $2\le d\le16$, $x=u/v-1$ for $u,v\le16$ positive and $\{2,3,5\}$-smooth with $0<|x|\le1/2$, and the six seeds $-1/4,1/8,1/4,1/6,1/7,1/2$ and their one-step products $x=(1+y)(1+z)-1$ satisfying that same contraction bound. This includes mixed-prime denominators for $x$. Both heights of $r$ are at most 81 and all prime divisors of $r$ come from primes at most 81. Enumerate supports of size at most three and all integral weights of height at most six. The termwise approximation slope is at least one bit per iteration. No denominator frontier is computed for this alphabet.
- **Gaussian addition, single exact witness.** For $\arctan(1/2)$ in binary, the two ordered rational arctangent arguments are $1/3$ and $1/7$, with unit weights and unit Taylor cutoffs. The alphabet for this witness is exactly those two arguments, with height at most seven and denominator primes 3 and 7. A prefix with $n$ arctangent terms per node has at least $2\log_2 3$ bits of precision per iteration asymptotically. No Gaussian frontier is computed.

**Finite certificate.** For logarithm enclosures use 32 terms of the positive atanh expansion after writing $r=2^e u$, $1\le u<2$. For $z=(u-1)/(u+1)$ the omitted tail is at most $2z^{2m+1}/((2m+1)(1-z^2))$ after $m$ terms. The same expansion at 2 gives the bracket for $\ln 2$. Use 128 terms for the finite error measurement at shift 120. All precision tests for the search alphabet use the exact inequality $2^P|x|^h\le1$.

## A2–A3. Exact relations and schedule optimization

**Paper proof.** Valuations of the positive rational logarithm arguments give the integer matrix $V_{p,i}=v_p(r_i)$. The identity for $\ln T$ is equivalent to $Va=v(T)$ over $\mathbb Q$. Clear the common coefficient denominator and use unique factorization on the resulting multiplicative identity in positive rationals. The reverse implication uses the injectivity of the real exponential. A non-target row with one nonzero entry forces the corresponding coefficient to vanish. Gauss–Jordan gives a particular solution and a nullspace basis with an identity block on the free coordinates. For integral weights in a bounded box, enumerate that box on the free coordinates and test the resulting pivot coordinates for integrality and height. This includes nonunimodular restrictions, such as the impossibility of an integral solution to $2a=1$. The dyadic axis enumeration uses rational rather than integral free coordinates.

Put $R(t)=\sum_i a_i\ell_{\lfloor h_i/t\rfloor}(x_i)$ and set

$$
U(t)=\sum_i\frac{|a_i|\,|x_i|^{1+\lfloor h_i/t\rfloor}}{(1+\lfloor h_i/t\rfloor)(1-|x_i|)}.
$$

For any $\epsilon>0$ with $U(\epsilon)<\ln T$, monotonicity gives $R(t)>0$ for $0<t\le\epsilon$. The replay halves $\epsilon$ until an exact rational tail upper bound lies strictly below the target's logarithm lower bound. It terminates because every node contracts. Above $\epsilon$ the only breakpoints are $h_i/j$. On each interval $(l,r]$ evaluate the floor at $r$, producing a rational linear form in the coefficients. There is no cutoff of the small-$t$ part in the band mass calculation.

**Paper proof.** The two-group breakpoint linear program has a closed solution. Normalize the guaranteed slopes using rational lower bounds $q_i\le\log_2(1/|x_i|)$ obtained by rounding down on the $1/1024$ grid. With the partition fixed, put $A=\max_{i\in H}1/q_i$, $C=\max_{i\in B}1/q_i$. In the ratio chamber $m<H/B\le m+1$, requiring every band above $B$ to vanish is equivalent to the top group moment equations $\sum_{i\in H}a_i x_i^j=0$ for $1\le j\le m$. Indeed the successive nonempty cells above $B$ contain precisely the first $j$ Taylor terms, and their differences give these equations. The ratio at the lower endpoint is handled by the preceding chamber. On the closure of the chamber with these imposed moments, the LP constraints are $H\ge A$, $B\ge C$, $m B\le H\le(m+1)B$. Its componentwise smallest pair is

$$
B_*=\max\{C,A/(m+1)\},\qquad H_*=\max\{A,mB_*\}.
$$

It minimizes both the upper bound $B$ on surviving mass and the clearing cost $\max_i k_i h_i$ for those equations and that partition. This couples weight feasibility to schedule optimization because every chamber adds its own exact linear constraints to $Va=v(2)$. The replay enumerates coefficients on the fixed integer grid above and uses the continuous LP to refine and certify the main witness. For that witness $A=1/7$ and $C=1/14$ hold even with exact real logarithms. Its second moment is nonzero, and $(B_*,H_*)=(1/14,1/7)$ gives clearing slope $11/7$. This is a real schedule optimum for the stated partition with complete cancellation above $B$.

## A4–A5. Certified frontier points

**Paper proof.** There is a 24-node identity with exact asymptotic precision slope 14 bits per iteration, odd-denominator mass 1 nat per iteration, and unshifted reduced binary depth limsup 22 bits per iteration. Its rates after shifting by $14n$ bits are

$$
(\rho,\delta)=\left(\frac1{14},\frac47\right),\qquad
\limsup_{n\to\infty}\frac{\ln\operatorname{den}(2^{14n}S_n)}{14n}
=\frac1{14}+\frac47\ln2\in(0.467512,0.467513).
$$

The odd and binary coordinates are both strictly below $(1/10,3/5)$. The combined rate is below CC-01's $1/2$. The witness has a linear binary clearing delay with normalized limsup $\delta=4/7$. CC-01 has $\delta=0$ and at most logarithmic clearing delay. Along the witness's depth-attaining subsequence, the $O(\log n)$ accuracy windows end before binary clearing. CC-02's $1/2$ lower bound applies to $x_i=\pm 2^{-k_i}$ with common binary truncation and $\delta=0$. The witness uses some $|j_i|>1$ and has positive $\delta$, placing it outside that class. [CC-01](../../docs/results.md#cc-01) · [CC-02](../../docs/results.md#cc-02)

The exact row data below give $(k,j,h,a)$ for $x=j/2^k$ and cutoff $hn$.

```text
 k    j   h     a     k    j   h     a
11  -15   2 -2798     16  -3   1  1448
10   -7   2 -2927     21 -59   1  -683
11  -11   2   765     22 -37   1 -1448
 8   -1   2   693     19  -3   1  -765
11   -1   2 -1335     18   1   1 -1448
10    1   2 -2100     22  21   1 -1417
 9    1   2  2798     19  11   1  1335
11    7   2 -1335     17   3   1  3481
11    9   2   724     17   5   1  2100
10    5   2 -2093     20  41   1  1448
11   11   2 -2927     21 117   1  1448
 7    1   2 -1335     14   1   1  2927
```

The valuation check gives $Va=e_2$. Exact row reduction gives rank 23 on 24 primes, with a full-support generator of the one-dimensional kernel. Keeping the displayed weights on any nonempty proper subset and setting the other weights to zero gives a vector outside that kernel. Thus no such subpacket has product one.

The top group has zero first moment, so $R$ vanishes on $(1,2]$. At $t\le1$ the geometric remainder bound is less than $1/2$, which gives positivity by $\ln 2>2/3$. Only $1/128$ with cutoff $2n$ and $1/16384$ with cutoff $n$ have $|x|^h=2^{-14}$. The leading tail constants for the two parities are $-1335/258\pm2927/16385$, both nonzero. The binary depth endpoint coefficient $\sum_{k h=22}a/h$ is $-6318$. The following argument gives the asymptotic deductions from these rational facts.

For $p$ odd, away from the fixed coefficient primes, with $p^2>n\max_i h_i$, each pole in $pS_n$ comes from an index $pj$. Fermat reduction gives $pS_n\equiv R(p/n)\pmod p$. On the finitely many cells above $\epsilon$, every zero form removes all such primes and a nonzero value loses only finitely many primes to its numerator. Below $\epsilon n$, the logarithm of the possible odd contribution is bounded by $\vartheta(\epsilon n)+O(\sqrt n\log n)$ using the index lcm and the fixed coefficient denominators. The prime number theorem (**External input**) gives $\ln q_n=\alpha n+o(n)$ for the odd part $q_n$ and $\alpha=\operatorname{meas}\{t:R(t)\ne0\}$. This includes exceptional coefficient primes, which cost $O(\log n)$, since no node denominator has an odd prime.

Let $s=\max_i |x_i|^{h_i}$. Integrating the geometric remainder gives the leading term $(-1)^{h_i n}x_i^{h_i n+1}/(h_i n(1+x_i))$, with relative error $O(1/n)$. If the dominant signed sum on each parity is nonzero, the actual precision $-\log_2|\ln 2-S_n|$ is $\kappa n+\log_2 n+O(1)$ with $\kappa=-\log_2 s$. The unsigned tail bound alone gives the same linear guarantee. The replay checks both parity sums by rational arithmetic.

Write $K=\max_i k_i h_i$ and $C_2=\sum_{k_i h_i=K}a_i/h_i$. Termwise clearing gives $v_2(\operatorname{den}S_n)\le Kn+O(\log n)$. Along $n=2^u$, normalize by $n2^{Kn}$. The endpoint unit bases of maximal depth tend to 1 under repeated squaring, so the normalized endpoints tend to $-C_2$ in $\mathbb Q_2$. Earlier terms a distance $0<v<2^u$ from a maximal endpoint have normalized valuation at least $u+k_i v-v_2(v)+v_2(a_i)$. Terms farther away and those from nonmaximal nodes lose a linear amount in $2^u$ against the $O(u)$ index cost. Thus $C_2\ne0$ proves the matching reduced depth limsup. After shifting by $\lfloor\kappa n\rfloor$, $\rho=\alpha/\kappa$ and $\delta=\max(0,K/\kappa-1)$. Since the odd rate has a limit, the combined limsup is $\rho+\delta\ln 2$.

**Finite certificate.** The replay recovers 344 distinct searched candidates and the two reference points. It computes a 15-coordinate dominance record for each of the 346 candidates and prints the 139-point frontier with `--frontier`. The reduced fractions and the six-place enclosures in the output are exact. Among the returned points, the 10-node representation at $(1/10,3/5)$ has coefficient height 342, below 360 for Phase 41. A 13-node representation of the same rates lowers the height to 264. A different 13-node representation crosses $1/2$ with $(1/12,3/5)$ and combined rate in $(0.499221,0.499222)$. At common shift 120 its odd denominator is 315 and period 12, versus 1155 and period 60 for Phase 41. A second 24-node representation with the main witness's asymptotic rates has sample period two, odd denominator three and reduced shift depth 73. This period comparison is specific to the stated finite sample.

The sample takes $n=\lceil 120/P\rceil$ whole iterations and shifts by exactly 120 bits. The main 24-node witness uses $n=9$, so its nominal budget is $9\cdot14=126$ bits. The six-bit overshoot affects the comparison of its five-position window and 75-bit reduced depth with the windows and depths of CC-01, Phase 41 and the 13-node crossing, which all use exactly 120 nominal bits.

The replay uses the objective directions below, negating numerical objectives to be maximized. Identical intervals tie. For distinct intervals in the minimization direction, $a_{\max}\le b_{\min}$ gives a weak comparison, including endpoint contact, and $a_{\max}<b_{\min}$ gives a strict improvement. The order of distinct intervals is unresolved if neither upper endpoint is at most the other's lower endpoint. Prime-power and template records are ordered by set inclusion. Dominance requires a weak comparison in every coordinate and a strict improvement in at least one.

Across all 346 candidates, Metric 2 is always 1 (stored as $[-1,-1]$), Metric 13 is always 1, and Metric 15 has the same four tags. Metric 5 duplicates Metric 4 throughout, so the other 11 coordinates suffice to determine the frontier. The replay also prints the enclosed floor of sample precision, the finite reduced depth and the finite numerator bit-length as diagnostics.

1. **Actual approximation rate, maximize.** The asymptotic slope $\kappa$ divided by the nominal budget $P$. Both equal 14 for the main witness.
2. **Guaranteed approximation rate, maximize.** The certified budget $P$ per iteration, normalized by that budget for comparisons. The witness has $P=14$. The finite tail bound is reported separately.
3. **Odd denominator rate, minimize.** The full $\alpha/\kappa$, including all odd primes. The witness has $1/14$.
4. **Radix-supported clearing depth, minimize.** The additional scaling needed after the shift, per actual precision bit. The witness has $4/7$ from $K=22$ and $\kappa=14$.
5. **Reduced radix depth, minimize.** The reduced shifted denominator's binary depth limsup per actual precision bit. It is independently attained by the endpoint test and is $4/7$. The finite depth is 75.
6. **Combined shifted log-denominator rate, minimize.** The witness is in $(0.467512,0.467513)$ nats per actual precision bit.
7. **Coefficient height, minimize.** Maximum reduced numerator or denominator magnitude, 3481 for the witness.
8. **Numerator height, minimize.** The shifted numerator limsup in bits per actual precision bit is $1+\delta+\rho/\ln 2$, since the rational values before shifting converge to a nonzero constant. The witness's enclosure is $(1.674478,1.674479)$ and the finite numerator has 203 bits.
9. **Active nodes, minimize.** The witness uses 24.
10. **Rational orbit period, minimize.** The binary multiplicative order modulo the sample odd denominator, proved by prime stripping from Euler's totient. The witness gives period 12 modulo 315.
11. **Protected prime powers, maximize inclusion.** Exact surviving odd powers in the sample reduced denominator, including the nested powers below each exponent. The witness gives $3,9,5,7$. Of the 346 candidates, 82 have at least one rational weight whose reduced denominator has an odd prime factor. This finite metric can therefore include powers originating in the coefficients. For the asymptotic odd-denominator rate, the fixed coefficient primes contribute only to the $O(\log n)$ term. The prime-band residue law protects all sufficiently large good primes in each surviving proportional cell.
12. **Usable observation window, maximize.** The number $W$ of positions starting at shift 120 with at least four bits of measured error margin. The witness gives five positions. Its window lies before binary clearing.
13. **Weyl-sum upper bound, minimize.** The replay uses a normalized first-harmonic bound at that sample window, with value 1 also assigned if the window is empty. For a general nonzero harmonic $m$ coprime to the odd denominator $q$, let $L$ be the multiplicative order. Each complete cycle has sum of magnitude at most $\min(L,\sqrt q)$. Indeed Parseval over residues $a$ gives $\sum_{a\bmod q}|\sum_{z\in\langle2\rangle} e^{2\pi i az/q}|^2=qL$, and the value at a unit harmonic repeats on its whole coset of size $L$. Prefix positions before clearing and the leftover partial cycle cost one each. If $E$ bounds the unshifted error, transferring the sum costs at most $7|m| 2^{120} E(2^W-1)$. Taking the minimum with $W$ gives the unconditional bound. The witness's normalized bound is 1.
14. **Remainder bound, minimize.** The sum of individual geometric Taylor tails at the sample. For the witness it guarantees 125 bits and the independent logarithm enclosure certifies floor precision 128.
15. **Template compatibility, maximize inclusion.** All retained dyadic points admit the rational-prefix, prime-band, endpoint local-depth and analytic-tail calculations above. Fixed-prime normality, full-orbit transfer and Weyl cancellation require separate hypotheses.

**Conditional.** If one supplies cancellation at each fixed harmonic on a family of approximation windows with vanishing transfer errors and asymptotically full weighted coverage of the target orbit, Weyl's criterion gives uniform distribution. The sample Weyl bounds and denominator comparisons here establish no such cancellation or coverage. Normality, nonnormality and strict discrepancy bounds for $\ln 2$ remain **Open**.

## A6. Other logarithm targets and Gaussian branch

**Finite certificate.** The 44-argument search has 1425 identities for $\ln2$, 1133 for $\ln3$ and 629 for $\ln10$ within the stated node and integer weight caps. Examples include the mixed-denominator factorization $2=(7/6)(8/7)(3/2)$, and the dyadic logarithm identities

$$
\ln 3=-3\ln(3/4)+2\ln(9/8),\qquad
\ln 10=-6\ln(3/4)+3\ln(9/8)+\ln(5/4).
$$

**Paper proof.** Valuation rows at 2, 3 and 5 certify the identities directly. The samples exercise these additional benchmark targets without changing their benchmark status. For a Gaussian witness, $(1+i/3)(1+i/7)=20/21+10i/21$. Both factors have positive real and imaginary parts and individual arguments in $(0,\pi/2)$, so the sum lies in $(0,\pi)$. The product is in the first quadrant, forcing the sum to equal its principal argument $\arctan(1/2)$. The principal logarithm also adds because the real parts are the logarithms of multiplicative moduli. The resulting arctangent identity uses the convergent alternating series with error at most $|x|^{2n+1}/(2n+1)$. [Benchmark roster](../../docs/benchmarks/classical-constants.toml)

## A7. Sharp bounded exclusion and relation to BA-122

**Paper proof with Finite certificate.** In the $(H,B,P)=(24,10,120)$ two-group space, the minimum clearing budget for complete cancellation above 10 is exactly 192. The exclusion uses the termwise precision condition $2^{120}|x|^h\le1$ and the termwise clearing condition $kh\le D$. Both restrictions apply to individual nodes before any cancellations in the reduced binary denominator. At $D=191$, the full alphabet has 264 columns. The cells $(10,12]$ and $(12,24]$ impose two rational equations. Let $M$ be the matrix of the valuation equations followed by these two cell rows, and let $b$ be $e_2$ augmented by two zeroes. The replay constructs a rational dual vector $y$ and verifies every entry of $y^T M=0$ and the identity $y^T b=1$ on the full alphabet. This contradicts $Ma=b$ even with no coefficient or node cap. The dual weights on the two cell rows are $0$ and $-640/441$, respectively, so the valuation equations already rule out cancellation on $(12,24]$ alone. Every smaller budget gives a subset of those columns. At 192 the 13-node crossing has $\alpha=10$, $K=192$, exact $\kappa=120$, and both upper cells vanish. No exclusion of smaller total surviving measure via cancellation in other cells follows from this dual certificate.

The search admits larger prime support as the height grows. For the main witness the valuations of $r_i$ use 24 distinct primes, including 107, 137, 139 and 271. The primes of $r_i$ are distinct data from the denominator primes of $x_i$. For increased heights the generator admits every dyadic contraction passing the budget, without imposing a common prime set in advance. Each resulting identity individually has finite prime support and the witness has strictly positive normalized shifted depth. BA-122 concerns a fixed prime set together with asymptotically vanishing normalized clearing or reduced radix depth in its respective versions. The present point has $K/\kappa=11/7$ and leaves those hypotheses untouched. No sequence with shifted depth tending to zero is asserted. [BA-122 scope and proof](../phase41/w1-log-frontiers-rays-astra.md#g5-a-sharp-obstruction-for-growing-fixed-s-searches)

## A8. Replay and handoff

Run `python -B scripts/phase42_rep_search_sol.py` for the search, both exact controls, the exclusion, and all adversarial checks. Add `--frontier` for all frontier records. The source audit permits integer and `Fraction` arithmetic, rejects all true division and all infix exponentiation, and dispatches dynamic rational powers through separately checked integer numerator and denominator powers. Rejected examples include inexact literals, conversions, negative integer powers that would produce floats, imports from `math`, and a one-unit coefficient mutation that restores an upper band. The direct prime tests replay the residue law at finite prefixes. [Exact replay](../../scripts/phase42_rep_search_sol.py)

The standalone primitives available for Wave II are the bounded relation solver, exact cell linear forms, analytic small-$t$ tail guard, depth endpoint test, two-group chamber LP and full-column exclusion verifier. The broad dyadic coefficient grid remains partially explored. More cutoff groups, larger numerator heights, mixed-prime asymptotic endpoint synchronization, and nontrivial orbit-window cancellation are **Open** here.
