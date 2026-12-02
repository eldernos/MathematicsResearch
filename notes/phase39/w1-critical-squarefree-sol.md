# Physical-column bounds for the critical squarefree Lambert series

Phase 39 Wave I, Tracks A and D. Base `62524d8`.

**Paper proof + Finite certificate.** Put $x=E^*(2)=\sum_{n\ge1}\mu(n)^2/(2^n-1)$. The lower prefix frequencies of mixed binary words of lengths $8{,}080$ and $44{,}080$ are at least $0.00036$ and $0.0427$, respectively. The upper extreme discrepancy of the doubling orbit and the lower prefix frequencies of the two transitions satisfy

~~~math
D^+(x;2)\le 1-\frac{968}{10^9},\qquad
\min(f^-_{01},f^-_{10})\ge\frac{484}{10^9}.
~~~

The upper mean errors of the carry truncations at widths $75{,}559{,}408$ and $100{,}745{,}840$ are below $0.013$ and $0.009$. The raw void frequency has lower limit above $0.0000465$, the raw pile frequency $\Pr(A_j\ge2)$ has lower limit above $0.000000190$, and the upper mean excess $\mathbb E(A_j-128)_+$ is below $0.0000223$. A bounded family of completed words $10^g1$ with $1\le g<2^{22}$ has combined lower frequency above $253/10^9$.

**Paper proof.** At every fixed stretch $k\ge1$, an exact raw singleton in any prescribed position of a finite window, all other raw entries zero and terminal carry zero, has positive lower prefix frequency. The same holds for the all-zero raw window with terminal zero. At critical stretch, for every $K,s\ge1$ there are $s$ consecutive disjoint blocks of a fixed width in which a true raw pile of size at least $K$ occurs in each, with positive lower prefix frequency. These two results concern actual arrival columns. The quantitative comparison below uses independent Poisson variables solely to evaluate factorial polynomials of a truncated proxy.

**Open.** The carry mean comparison with $1/2$, either prescribed completed word `11` and `101` at arbitrarily late positions, exact isolated piles of sizes three and five, and positive lower finite-state dimension are unresolved. Cross-model review is not independent human peer review. [Exact replay](../../scripts/phase39_critical_squarefree_sol.py)

## 1. The raw stream and the comparison used here

The Lambert identity gives $E^*(2^k)=\sum_{n\ge1}2^{\omega(n)-kn}$, since $\sum_{d\mid n}\mu(d)^2=2^{\omega(n)}$. The raw stream for this series is $A_j=\#\{n\ge1:kn-\omega(n)=j\}$. In particular every positive source index contributes one unit. Restricting the arrival index itself to squarefree integers would give a different stream with a different mean. Below $k=1$ unless indicated. Let $d_j$ be the canonical completed bit. Averages $\mathbb E_N$ and probabilities $\mathbb P_N$ use uniform cuts $0\le j<N$. Write $\overline{\mathbb P},\underline{\mathbb P}$ and $\overline{\mathbb E},\underline{\mathbb E}$ for upper and lower prefix limits. All test widths, orders and cutoffs are fixed while taking these limits.

Let $Y_j=\sum_{i\ge1}2^{-i}A_{j+i}$ and $c_j=\lfloor Y_j\rfloor$. The displacement $\omega(n)=O(\log(n+2))$ gives raw mean one, $Y_j=O(\log(j+2))$, and $\mathbb E_NY_{j+b}\to1$ for each fixed $b$. For the last equality, the shifted raw means are $O(1+i)$ uniformly in $N$ at shift $i$ by the linear bound on total raw mass through column $N+i$, and $2^{-i}(1+i)$ is summable. The integer identity

~~~math
A_i+c_i=d_i+2c_{i-1}
~~~

then gives $f_1(x;N)=1-\mathbb E_N c_j+o(1)$. In particular $\overline{\mathbb E}c_j\le1$. For an interval $(u,t]$ of length $v$ its raw mass is $\sum_{i=u+1}^t d_i+\sum_{i=u+1}^t c_{i-1}+c_u-c_t$. These formulas follow by splitting off the first raw entry of $Y_{i-1}$ and taking its integer and fractional parts.

### 1.1. Truncated comparison input with explicit parameters

Use $\beta=2^{-q}$, $\gamma=1/(8r)$ and even $a\ge64r+128$. Use the nominal column $q_0(n)=n-\omega_{\le N^\beta}(n)$, including the fixed small-prime count in the nominal shift. Retain the sources in the central strip of the comparison and with product of hit primes above the fixed small-prime cutoff at most $N^\gamma$. Denote the retained count in a nominal interval of length $v_i$ by $Z_i$. For disjoint fixed intervals, the joint falling moments of total order $1\le l\le r$ differ in upper absolute prefix limit from $\prod_i v_i^{l_i}$ by at most $\delta_r\prod_i v_i^{l_i}$, with

~~~math
r\gamma+(2a+5)\beta<1,\qquad
\delta_r=2\left(r\beta/\gamma+2^{-(4a-2r-2)}\right).
~~~

The upper mean number of discarded nominal arrivals in an interval of width $u$ is at most $u\eta_r$, with $\eta_r=2\beta/\gamma$. Here and below inequalities with prefix limits permit taking the strip large enough for each fixed test.

These are the finite-order Gaussian atom and log-band CRT inputs of Phase 38, §2.1, applied with unit marks at stretch one. To describe the parameters, expand the falling product over distinct sources and choose their nominal target offsets. Fix the residues at the small primes. In the independent prime-residue model the uniform local limit supplies the product of the local Gaussian atoms in the fixed strip, including when any one prime residue is specified. Summing over source positions in each fixed residue class and then over the residues gives a mass of one per target offset, up to the strip loss. Repeated sites removed from the product sum cost $o(1)$ by the $O((\log\log N)^{-1/2})$ maximal atom. The one-prime weighted reciprocal sum and the conditional atom estimate bound the relative model loss from the product cutoff by $r\beta/\gamma+o(1)$. In the source average the same reciprocal sum gives unconditioned loss at most $\beta/\gamma+o(1)$, by Markov. A discarded source hits at most $u$ width-$u$ windows. For the CRT transfer the initial log-band Bonferroni degree is $a$. Each band has forbidden mean at most $r$ after choosing the small-prime cutoff and inverse void mass at most $4^r$. The factorial bound $a!\ge(a/3)^a$ and $3r/a<1/16$ give first relative error at most $2^{2r-4a}$, with the later errors decreasing by at least a factor four. The two product comparisons have error at most $2^{-(4a-2r-2)}$. Their test moduli cost exponent $(2a+4)\beta$ in addition to $r\gamma$, and the sum of endpoint errors, including the strip tuple count, is $o(1)$. Choose the strip wide enough to absorb its losses into the factor two in each displayed budget. This restates the ingredients used below from the earlier analytic proof. [Phase 38 explicit moment comparison](../phase38/w3-lambert-exploitation-sol.md#21-quantitative-factorial-comparison-for-the-unit-proxy) · [Phase 37 strip, residues and distinct sites](../phase37/w1-ordinary-squarefree-sol.md#finite-order-comparison-for-the-truncated-stream)

For a polynomial $P(n)=\sum_{i=0}^r\Delta^iP(0)\binom ni$, the exact reference expectation at intensity $\lambda$ uses $\mathbb E\binom Xi=\lambda^i/i!$. Its error is bounded by $\delta_r$ times the sum of absolute nonconstant terms. For a product of polynomials in disjoint bin counts, use the product of the absolute falling-coefficient sums including constants as an error multiplier. This follows by expansion, with no assumptions on the true physical-column law.

### 1.2. One-sided crossing budget

Write $T(n)=\omega_{>N^\beta}(n)$, so a source moves left by $T(n)$. For any integer $b\ge0$ the upper mean of $(T-b)_+$ per source is at most

~~~math
e(q,b)=2^{q-b-1},\qquad
e(q,b)\ \text{may also be replaced by}\ \frac{(q\log 2)^{b+1}}{(b+1)!}.
~~~

Indeed the mean of $2^T$ is at most $\prod_{N^\beta<p\le N+O(\log N)}(1+1/p)=2^q+o(1)$ by expanding divisibility indicators and using the prime reciprocal sum. The same count gives $\overline{\mathbb E}\binom T{b+1}\le(q\log2)^{b+1}/(b+1)!$. Use $(T-b)_+\le2^{T-b-1}$ and $(T-b)_+\le\binom T{b+1}$. The finitely many fixed interval offsets affect no limits. For upper comparison of the true mass $S_v=\sum_{i=1}^v A_{j+i}$ use the retained nominal count $Z^+$ on $(j,j+v+b]$. Then $S_v\le Z^++D^+$ pointwise, for a nonnegative integer count $D^+$ with upper mean at most $e(q,b)+(v+b)\eta_r$. Missing sources either were discarded in that expanded interval, or crossed in from its right. For each source the latter can occur for at most $(T-b)_+$ starts. A source cannot enter from the left. For the lower comparison when $v>b$, use the retained count $Z^-$ on $(j+b,j+v]$. Then $Z^-\le S_v+D^-$ with $\overline{\mathbb E}D^-\le e(q,b)$. For a given source the loss from crossing the left edge occurs for at most $(T-b)_+$ starts, and a source in the smaller nominal interval cannot exit on the right. The error estimates hold also for the probability of a nonzero exception. This changes the former two-sided mean transport loss of order $q$ into explicit boundary padding and a small one-sided error.

For a collection of true interval tests one can use these bounds simultaneously with a union charge equal to the sum of the relevant budgets. For disjoint comparison intervals the joint falling-polynomial estimates of §1.1 apply. For adjacent or overlapping comparison intervals, the same expansion uses the disjoint cells of their common partition, remembering that an arrival to a cell contributes to every comparison interval that contains it. This gives rigorous finite-window envelopes for raw occupancy and multiplicity. For unit intervals the upper padding substantially exceeds the physical width. The lower comparison there needs a different input, and the interval envelopes give no local parity approximation.

## 2. Certified runs, discrepancy and carry caps

### 2.1. Guard and overflow

For a raw void of length $G>b$, use $Z^-$ of intensity $G-b$. A centered even power of order $r$ divided by $(G-b)^r$ majorizes $1_{Z^-=0}$. Add the lower comparison loss $e(q,b)$ to its upper expectation. For $G=80$, $q=32$, $b=46$, $r=8$ this gives a bound strictly below $0.000170$.

For any terminal cap $M$ and width $J\ge2$, if $S_J\le2M+1$ and $2^{-J}Y_{j+J}<1/2$, then $Y_j<M+1$ and $c_j\le M$. The weighted contribution from the first $J$ entries is at most $S_J/2$. The second condition fails with upper probability at most $2^{1-J}$. For $S_J\ge2M+2$ use $Z^+$ at intensity $J+b$, with the crossing and omission charge from §1.2. Majorize the nominal upper-tail indicator by $\binom{Z^+}{r}/\binom{2M+2}{r}$, or by the centered even power divided by $(2M+2-J-b)^r$ when the denominator base is positive. Take the smaller bound when both apply. The replay gives the following upper overflow budgets.

- $\overline{\mathbb P}(c_j>44)<0.002636$ using $(J,b,q,r)=(14,42,30,6)$.
- $\overline{\mathbb P}(c_j>48)<0.000921$ using the same parameters.
- $\overline{\mathbb P}(c_j>80)<0.00000217$ using $(22,62,42,10)$.
- $\overline{\mathbb P}(c_j>127)<0.000000033$ using $(26,76,46,10)$.

### 2.2. Mixed words at two widths

Let a test interval of length $v$ be followed by a raw guard of length $G$. On $S_v<v-M$, $c_{j+v}\le M$ and a nonvoid guard, the completed length-$v+G$ word is mixed. All ones in the test interval would give $S_v\ge v-c_{j+v}$. For an all-zero word, a zero starting carry inside the test interval would propagate through every subsequent zero, forcing the guard raw-empty. Thus all $v$ starting carries are at least one, which again gives $S_v\ge v-c_{j+v}$. This uses the full carry recurrence with actual raw mass.

Write $Z=Z^+$ of intensity $\lambda=v+b$. Use the integer polynomial $g(n)=(v-M-n)\prod_e(n-\lambda-e)^2$. Its positive part vanishes unless $n<v-M$. If $m_-,s_+$ are the certified lower mean and upper second moment of $g(Z)$ and $m_->0$, then $\underline{\mathbb P}(Z<v-M)\ge m_-^2/s_+$ by Cauchy–Schwarz. Subtract the upper comparison exception, the cap overflow and the guard void. The two choices certified in the replay use the same guard $G=80$.

- $v=8{,}000$, $M=48$, $q=78$, $b=88$, roots $19,175$. The mixed mass exceeds $0.00036$.
- $v=44{,}000$, $M=44$, $q=62$, $b=72$, root $277$. The mixed mass exceeds $0.0427$.

In width $H=44{,}080$ each mixed word contains a transition. Each transition belongs to at most $H-1$ of these windows. The prefix counts of $01$ and $10$ differ by at most one, by telescoping adjacent bit differences. This proves the stated individual floors, which also bound the lower frequencies of both digits. Consequently all prefix carry-mean limits lie in $[484/10^9,1-484/10^9]$.

For discrepancy let a circle arc of length $\ell<1/4$ contain $H$ consecutive orbit points. Choose lifts $u_0,\ldots,u_{H-1}$ in its length-$\ell$ real representative. The integers $2u_i-u_{i+1}$ lie in an interval of length $3\ell<1$ and thus have one value $a$. Then $u_i-a=2^i(u_0-a)$ has fixed sign. At nonterminal points $|u_i-a|=|u_{i+1}-u_i|\le\ell$, and at the terminal point the bound is $2\ell<1/2$. The leading bits are all the same. If $\Delta$ is the mixed mass, at least $\Delta/H-o(1)$ of all points must be outside the arc, since one excluded point covers at most $H$ windows. This estimate is uniform over arcs. Arcs of length at least $1/4$ already have positive discrepancy at most $3/4$, and use circle complements for a negative discrepancy. The exact bound is $D^+(x;2)\le1-968/10^9$. [Phase 38 arc argument and prior gap](../phase38/w3-lambert-exploitation-sol.md#42-from-nonconstant-words-to-discrepancy)

### 2.3. Effective carry recovery

For a word of length $H=m(v+b)+G$, use $m$ trials of length $v$ at left endpoints spaced by $v+b$, and the guard at the end. Each upper nominal interval has length $v+b$, so the intervals are disjoint. If the word is constant and the guard and trial exceptions are absent, every score is nonpositive. The upper bound for either constant word combined is the sum of the guard bound, $m$ times the cap and upper comparison budgets, and

~~~math
\frac{\overline{\mathbb E}\big(\sum_{i=1}^m(g(Z_i)-\mu)\big)^{2p}}{(m\mu)^{2p}},
~~~

where $\mu>0$ is the exact Poisson reference mean. For the numerical replay take $p=2$, $v=196{,}608$, $M=80$, $q=136$, $b=161$, root $664$. For $X=g(Z)-\mu$ under the reference law, the fourth numerator is $m\mathbb E X^4+6\binom m2(\mathbb E X^2)^2$. Bound its comparison error by expanding the five multiplicity types of four labels, with coefficients $m$, $4m(m-1)$, $6\binom m2$, $36\binom m3$ and $24\binom m4$ for types $4$, $3+1$, $2+2$, $2+1+1$ and $1+1+1+1$. Each coefficient multiplies $\delta_{12}$ and the corresponding product of absolute falling-coefficient sums. This gives combined constant mass at most $0.012602821$ at $H=75{,}559{,}376$ ($m=384$) and $0.008975752$ at $H=100{,}745{,}808$ ($m=512$).

For any $W$, let $c_j^{[W]}=\lfloor\sum_{i=1}^W2^{-i}A_{j+i}\rfloor$ and $\varepsilon_W=\overline{\mathbb E}(c_j-c_j^{[W]})$. Write $z=2^{-W}Y_{j+W}$ for the omitted tail. If $z<2^{-h}$ and the floor increases, the true fractional part lies in $[0,2^{-h})$, so the next $h$ bits are zero. The increase is at most $z+1$ in any case. Thus

~~~math
\varepsilon_W\le 2^{-W}+2^{h-W}+\overline{\mathbb P}(0^h).
~~~

Taking $W=H+32$ and $h=H$ gives the two recovery bounds in the opening statement. For a run of length $g\ge2H$, at least $g/2$ of its starts begin a constant $H$-word. At $H=100{,}745{,}808$, the combined density of positions in runs of length at least $2H$ is at most $0.018$ in every prefix cluster law. The same bound holds in upper prefix limit for runs wholly inside the prefix. More generally if $Q_b(h)$ is the probability of $b^h$ in a stationary prefix cluster law and $\nu_b(g)$ the density of starts of complete $b$-runs of length $g$, then

~~~math
\nu_b(g)=Q_b(g)-2Q_b(g+1)+Q_b(g+2),\qquad
\sum_{g\ge2H}g^p\nu_b(g)
\le \sum_{i\ge0}(2^{i+2}H)^p\,Q_b(2^iH)/(2^iH).
~~~

The identity counts starting positions within a run. For the bound use dyadic shells and count at least $2^iH$ starts of $b^{2^iH}$ within each run in shell $[2^{i+1}H,2^{i+2}H)$. Infinite constant runs have zero mass by the following power bound.

For completeness the trial bound gives an effective finite prescription for each desired inverse power. For a large target length $H$ use $v=\lfloor\sqrt H\rfloor$, $m=\lfloor H/(2(v+b))\rfloor$, cap $M=\lfloor v^{1/4}\rfloor$, and guard length $v$. Choose even $r$ at least $6p$ and large enough for the cap and guard powers. Make $q$, $b-q$, the cap test width $J$, and the initial log-band degree $a$ fixed integer multiples of $\lceil\log_2 H\rceil$ (with $a\ge64r+128$). Increase the multiples to make $\delta_r,\eta_r,e(q,b),2^{1-J}$ smaller than any prescribed inverse power of $H$, checking the explicit CRT exponent inequality. The cap factorial test is $O_r((\log H)^r/M^r)$ and the guard centered even power at most $O_r(v^{-r/2})$ plus the displayed comparison error. For the cubic score set $e=\lfloor\sqrt{v+b}\rfloor$ and divide the score by $e^3$. The normalized reference mean tends to $2$, since for a centered Poisson variable of parameter $\lambda$ the first three moments are $0,\lambda,\lambda$ and $(M+b)/\sqrt{\lambda}\to0$. Its fixed centered moments are bounded by the centered Poisson partition formula, in which singleton blocks vanish. The $2p$-th moment of the average of the independent centered scores is $O_p(m^{-p})$ since each surviving bin label appears at least twice. The absolute falling-coefficient products in the arithmetic comparison are bounded by a fixed power of $H$ for fixed $p$, by the finite-difference formula. Thus increasing $q,a$ gives any required inverse power in this error as well. Taking $p>2A$ and then $r$ and the multiples large enough gives $O_A(H^{-A})$ for the two constant words combined. All the constants in the prescription can be evaluated with the same finite polynomial tests and factorial bounds. The prefix limit precedes the width limit, so these are bounds on upper prefix limits with no onset in $N$ specified. The recovery inequality and the run-moment shell bound inherit arbitrary inverse powers. [Phase 38 growing-window recovery](../phase38/w1-lambert-closure-sol.md#5-critical-e2-has-power-savings-for-both-constant-words)

## 3. Actual occupancy, pile tails and fixed-width carry tests

### 3.1. One-column and adjacent events

**Paper proof + Finite certificate.** In the longer trial of §2.2, before cap and guard deductions, the true raw deficit $S_v<v-44$ has lower probability above $0.045542420$. Each such deficit requires at least 45 raw holes. Taking expected window hole counts gives $\underline{\mathbb P}(A_j=0)>0.0000465$.

For a unit interval, $A_{j+1}\le Z^+ + D^+$ implies $(A_{j+1}-K)_+\le(Z^+-K)_++D^+$. For $K\ge r-1$, majorize $(n-K)_+$ by $\binom nr/\binom K{r-1}$ using the telescoping binomial increments above $K$. If $r$ is even and $K>1+b$, one may also use $(n-1-b)^r/(K-1-b)^{r-1}$. The minimum expectation bound with $K=128$, $q=44$, $b=60$, $r=12$, including the true crossing and omission budget, is below $0.0000223$. Since the raw mean is one,

~~~math
\lim_{N\to\infty}\big(\mathbb E_N(A_j-1)_+-\mathbb P_N(A_j=0)\big)=0,
\qquad (A_j-1)_+\le127\,1_{A_j\ge2}+(A_j-128)_+.
~~~

The exact subtraction in the replay gives $\underline{\mathbb P}(A_j\ge2)>190/10^9$. Also $\overline{\mathbb P}(A_j=0)\le1-(1-0.000170)/80$ since a nonvoid guard requires at least one nonempty raw column. The excess bound controls errors in adjacent and longer capped cylinders. At cap $K$, a test taking values in $[0,1]$ on $h$ entries changes by at most $h\overline{\mathbb E}(A_j-K)_+$ in upper absolute prefix limit. This applies to joint parities, adjacent occupancy and raw residues conditional on a terminal carry class when counting the joint event before dividing. For arbitrary $K$ the same formulas give uniform superpolynomial upper tails and first-moment excess, by taking fixed order large and $q,b=O(\log K)$ with large coefficients. The event $A_j\ge K$ itself admits the nominal majorant $\binom{Z^+}{r}/\binom K r$ plus $\overline{\mathbb E}D^+$.

The multibin test of §2.3 also controls the absence of holes or piles over a true raw horizon. In a window with no hole every trial has $S_v\ge v$. Use the deficit score and $Z^+$ with cap parameter zero. In a window with no pile every trial has $S_v\le v$. Use the lower comparison $Z^-$ of intensity $\lambda=v-b$ and the surplus score $(n-v)(n-\lambda+664)^2$. Both scores must be nonpositive on their respective good events. Neither test needs a terminal carry charge or a guard. With the same $v,q,b$ and 512 trials, the upper probabilities that a width-$100{,}745{,}728$ raw window contains no hole, or no pile, are below $0.00208$ and $0.00206$, respectively. The general moment prescription of §2.3 gives arbitrary inverse powers also for these two tails. For the surplus score the normalized reference mean tends to two by the same centered first three moments, and the lower comparison has only the one-sided escape budget. These are joint constraints across the actual horizon.

**Paper proof.** The published-input marking argument in GF-135 supplies more short-range information than its conclusion about completed words. For every fixed $k,h$ and $1\le d\le h$, it selects one exact source contributing $2^{-d}$ at a cut $j$, with positive lower frequency among the cuts. On the very same successful incidences the complementary sum of positive fractional parts is less than $2^{-h}$. A source with $kn-\omega(n)\le j$ has integral contribution. Every other source contributes the single positive mass $2^{-(kn-\omega(n)-j)}$. Thus any other arrival within the next $h$ columns would itself cost at least $2^{-h}$. All other raw entries in the window are zero, the marked entry is exactly one, and the remaining weighted tail in units of $2^{-h}$ is strictly below one, so $c_{j+h}=0$. For a wholly empty window mark at $d=h+1$ and take complementary sum strictly below $2^{-(h+1)}$. The full positive fractional sum before reduction modulo one is then below $2^{-h}$, yielding the claimed raw void and terminal zero. The positive lower frequency comes from the incidence count and same-event residual bound in GF-135 with the indicated smaller aperture, followed by its second-moment conversion to distinct starts. This recovers exact adjacent pairs $(0,0),(1,0),(0,1)$ jointly with terminal zero at all stretches and implies positive lower frequencies for both parity classes of $A_j$. The bound for odd occupancy comes from singletons. A positive floor on nonempty even occupancy, the pair $(1,1)$ with terminal zero, and quantitative local correlations are still unavailable. The missing short-window input can be a bound on the relevant capped indicator of the actual columns, with the cap error above subtracted or added. The $(1,1)$ and terminal-zero indicator is already exact after clipping the two raw entries at any $K\ge2$. A parity indicator can instead spend the stated overflow error. [GF-135 same-event marking and residual](../phase34/marked-lambert.md#one-sided-squarefree-residual)

### 3.2. Arbitrarily large physical piles in a fixed collection of blocks

**Paper proof.** Fix $K,s\ge1$. Choose a power of two $B$, put $m=2KB$ and use order $r=2sm$. Use the rightmost $B$ nominal columns in each of $s$ consecutive physical blocks of length $2B$. For the retained nominal counts $Z_i$ let $F=\prod_{i=1}^s(Z_i)_m$, where $(n)_m=m!\binom nm$. Take $q=2\operatorname{bitlength}(r)+10$. The comparison of §1.1 has factors in $[1/2,2]$ and satisfies its CRT budget for all sufficiently large $B$ with $K,s$ fixed, since $r\gamma=1/8$ and $r^2\beta\le2^{-10}$. Counting overlap of two ordered $m$-tuples gives

~~~math
\underline{\mathbb E}F\ge\tfrac12 B^{sm},\qquad
\overline{\mathbb E}F^2\le2B^{2sm}
\left(\sum_{i=0}^m\binom mi^2 i! B^{-i}\right)^s
\le 2B^{2sm}(1+2K)^{sm}.
~~~

The last sum is at most $(1+m/B)^m$ because $\binom mi i!\le m^i$. Therefore $\underline{\mathbb P}(F>0)\ge1/(8(1+2K)^{sm})$. The comparison uses the full overlap within each nominal bin and distinct sources across bins. Apply the lower interval inclusion in §1.2 with padding $B$ to each block. The total escape probability is at most $s(3q/(B+1))^{B+1}$ by the factorial budget and $(B+1)!\ge((B+1)/3)^{B+1}$. On the surviving event each true block has at least $2KB$ arrivals, forcing at least one column with $A_j\ge K$ in each. Choose $B$ so large that the escape budget is at most half the nominal floor. Explicitly set $u=2Ks\lceil\log_2(1+2K)\rceil$, and choose a power of two $B$ satisfying $B+1\ge3q\,2^{u+5}$ and $(u+5)(B+1)-\lceil\log_2 s\rceil\ge uB+4$. The lower frequency is at least $2^{-uB-4}$. The replay checks examples for $(K,s)=(3,1),(5,1),(5,2)$ symbolically in their exponents. A single block lower bound divided by $2B$ is a lower bound on the marginal frequency of $A_j\ge K$. For each fixed $K$ choose a further width $T$ so that twice the no-hole upper bound is less than half this marginal lower bound. Subtract the events of no hole in the length-$T$ windows immediately before or after the pile column. The remaining event is a finite union of configurations with a true pile of size at least $K$ and raw holes at bounded distances on both sides, with positive lower frequency. This gives no exact size, adjacent void or terminal carry condition.

### 3.3. The comparison with one half

For fixed $W$ put $V_W=\sum_{i=1}^W2^{W-i}A_{j+i}$ and $R_W=V_W\bmod2^W$. The floor-free identity gives

~~~math
c_j^{[W]}=\left\lfloor V_W/2^W\right\rfloor,\qquad
c_j-c_j^{[W]}=\left\lfloor(R_W+c_{j+W})/2^W\right\rfloor.
~~~

For every $M$ with $0\le M<2^W$, all terminal carries through $M$ give the same outgoing carry exactly when $R_W<2^W-M$. More generally the attainable outgoing integers form the consecutive interval with endpoints obtained from terminal values zero and $M$. In every cluster law,

~~~math
\varepsilon_W\le 2^{-W}+\overline{\mathbb P}(R_W+c_{j+W}\ge2^W)
\le 2^{-W}+\overline{\mathbb P}(c_{j+W}>M)+\overline{\mathbb P}(R_W\ge2^W-M).
~~~

The first displayed probability bound uses $\lfloor(R+t)/2^W\rfloor\le t/2^W+1_{R+t\ge2^W}$. A residue-specific overflow count can replace the last two probabilities by the sum of the intersections $\{R_W=r,\ c_{j+W}\ge2^W-r\}$, or by the sharper sum over layers $\{R_W+c_{j+W}\ge l2^W\}$, $l\ge1$, for the exact mean. For finite mean comparisons, clipping the raw entries of $c^{[W]}$ at $K$ introduces upper mean error at most $\overline{\mathbb E}(A_j-K)_++W\overline{\mathbb P}(A_j>K)$, by bounding the omitted scaled mass and charging one floor crossing whenever any entry is clipped. This allows bounded observations of the actual capped raw vector to supply both endpoints of the finite-width mean.

**Open.** Let $L_W,U_W$ be the lower and upper prefix means of $c^{[W]}$, and $L,U$ those of $c$. The bounds $L_W\le L\le L_W+\varepsilon_W$ and $U_W\le U\le U_W+\varepsilon_W$ show that the weakest single-width inputs for the two strict tests are $L_W>1/2$ or $U_W<1/2-\varepsilon_W$ for some $W$. For a subsequential separation replace the lower or upper prefix endpoint by the corresponding subsequential mean, taking the lower test for an excess and the upper test plus error for a deficit. Either a positive separation or convergence to one half can be certified through the limiting finite-width means, since $\varepsilon_W\to0$. To prove convergence it suffices to enclose $[L_W,U_W]$ in intervals shrinking to $\{1/2\}$ along widths tending to infinity, and that condition is necessary if the full means converge. These are scalar arithmetic inputs on the actual weighted floor. A complete fixed-window joint distribution would be stronger. No finite-width endpoint in this work separates $1/2$. The single-site parity closure is also sensitive to the joint law: with $b_j=A_j\bmod2$ and $p_j=c_j\bmod2$, one has $d_j=b_j+p_j-2b_jp_j$ and $c_{j-1}=\lfloor A_j/2\rfloor+\lfloor c_j/2\rfloor+b_jp_j$. In particular a marginal parity bound would still leave the mixed moment $\mathbb E b_jp_j$ to control.

## 4. Multiple-one words and information rate

### 4.1. A quantitative finite family of completed words

**Paper proof + Finite certificate.** The starts of complete positive-length zero runs have lower prefix frequency at least $484/10^9$, by the $10$ bound with a single boundary loss. Put $G_0=2^{22}$ and $H=44{,}080$. Every complete zero run of length $g\ge G_0$ contributes at least $G_0-H+1$ copies of $0^H$. Its upper start frequency is therefore at most $(1-0.0427)/(G_0-H+1)$, using the mixed floor at $H$. Subtracting leaves lower frequency above $253/10^9$ for the disjoint union of starts of $10^g1$, $1\le g<G_0$. Consequently at least one of these words has upper prefix frequency at least $253/(10^9(G_0-1))$ and occurs infinitely often. A specified $g$ need not attain that bound. For any fixed $r\ge1$ extra ones, extend each retained word to the right by its next $r$ ones. If a new zero gap is at least $T$, at most $r$ initial words can charge that long gap, since their first two ones must be among its preceding $r+1$ ones. There are at most $N/(T+1)+O(1)$ such gaps; the last $r$ ones cost $O(r)$ boundary losses. Choosing $T$ with $r/(T+1)<253/(2\cdot10^9)$ gives a finite family with $r+2$ ones and lower frequency above $253/(2\cdot10^9)$. The initial gap identifies the input word, so each start is counted once. [Earlier qualitative extension](../phase35/lambert-aggregation.md#2-zero-run-tails-multiple-one-extensions-and-true-carry-means)

### 4.2. Residue and isolation criteria

For a word of length $h$ with integer value $w$, let $V_h=\sum_{i=1}^h2^{h-i}A_{j+i}$. The word occurs exactly when $V_h+c_{j+h}\equiv w\pmod{2^h}$. In particular the raw signatures $(0,3)$ and $(0,0,5)$ with terminal zero give `11` and `101`. So do $(1,1)$ and $(0,2,1)$ with terminal zero, and $(0,2)$ and $(0,2,0)$ with terminal one. The terminal values may be replaced by their full congruence classes for the word identity. Exact isolated piles have the stronger guard requirement that the terminal carry itself be zero. With raw zeros for $B$ columns to the right, it suffices to have $c_{j+h+B}<2^B$. For example, $B=7$ permits spending the $M=127$ overflow bound $0.000000033$ from §2.1 against a lower frequency for the corresponding exact guarded cylinder. A same-event overflow bound is sharper and is sufficient even if that cylinder has smaller marginal frequency.

**Conditional.** For either specified word, fix a terminal horizon $W$. Count starts where $(V_h+c^{[W]}_{j+h})\bmod2^h=w$, or count any disjoint subfamily of capped raw signatures whose truncated sums give that residue. Subtract $\varepsilon_W$ from the count's asymptotic density, using the corresponding lower or upper prefix limit. Indeed the omitted carry is a nonnegative integer and the proportion of disagreements is bounded by its mean. If the test selects a subfamily, the error can be restricted to the selected starts and to nonzero corrections modulo $2^h$. For a cap $M$ with $R_W<2^W-M$ at the terminal cut, the truncated result already holds whenever the terminal carry at the far end is at most $M$. These comparisons similarly give deterministic infinite recurrence from infinitely many selected starts with the coalescence and terminal condition. Because recovery tends to zero, a positive lower or upper frequency of a specified word is equivalent to a strict lower or upper frequency test of the full truncated residue event at some $W$, with its recovery error subtracted.

**Open.** The weakest additional input for the isolated-pile route is a positive lower (or upper) frequency of the exact raw signature with its terminal carry zero, equivalently a density surplus for some recovery certificate of that joint event. For completed `11` or `101`, the scalar truncated residue surplus just described suffices and permits arbitrary raw allocations. The pile theorem puts no selected group into an exact size-three or size-five cylinder. The one-source marking theorem yields terminal zero with one chosen true arrival and a small residual, but leaves the terminal omitted-prime law on several simultaneous narrow aliases unresolved. BA-73 excludes inferring that marked diagonal from fixed-order transverse omitted-prime tests with disjoint supports. BA-78 records the fixed forms, frequency, cofactor, short-window uniformity and omitted-count gaps for GGPY transfer. Prescribing only a terminal carry cap, or selecting more nominal sources under the same residue test, supplies no lower bound on the actual diagonal. A same-event lower estimate on the union of raw-residue and terminal-carry choices would suffice without identifying exact labeled piles. None of these inputs is established for either prescribed word, including for infinite recurrence. [BA-73 and BA-78](../../docs/atlas/barriers.toml) · [Earlier same-event diagonal and residual](../phase34/squarefree-word-groups.md)

### 4.3. Why the coarse estimates leave sign and entropy open

**Paper proof + Finite certificate.** There are stationary nonnegative raw processes with unit raw intensity, long-window Gaussian variance one, all fixed-fraction deviation bounds and exponential constant-word bounds, in which the carry mean is below, equal to, or above one half. Use a fixed completed word of length $n$ ending in one, repeat it periodically, and set the carries at all block seams to one. In each block take its $n-1$ interior carries all equal to one independent variable $Z$ in $\{0,1,2\}$. Choose the global block phase uniformly. Define $A_i=d_i+2c_{i-1}-c_i$. It is nonnegative, since the first step starts at one, the last has digit one, and an interior transition with constant carry adds $Z$ to the bit. Iterating the recurrence and using bounded carries recovers the tail floor $c_j$ because the periodically completed fractional tail is in $[0,1)$. The block mass is $k+1+(n-1)Z$, where $k$ is the number of ones in the word. For `0001`, let the probabilities of $Z$ be $(4/9,4/9,1/9)$. For `000111`, use $(3/5,2/5,0)$. For `001111`, use $(21/25,3/25,1/25)$. In every case the block raw mass has mean and variance $n$ by direct calculation. Independent bounded block totals give the Gaussian and fixed-fraction concentration, with bounded endpoint errors. The carry mean is $1-k/n$ by conservation, giving $3/4$, $1/2$, and $1/3$. The `0001` model omits both prescribed multiple-one words. Every model has zero digit entropy rate because a phase determines the digit sequence. These examples concern the coarse arithmetic consequences only.

**Open.** A lower bound on the normalized Shannon entropy of the actual growing completed block law, uniform over prefix cluster laws and bounded away from zero, would prove positive lower finite-state dimension. Equivalently one can ask for a positive infimum of their entropy rates under the overlapping block characterization. A stronger sufficient input is an exponential upper bound on the completed block collision sum in upper prefix limit at unbounded widths. Neither a polynomial tail for constant words nor a positive frequency of every fixed word controls the required information rate. In particular a countable periodic mixture with geometric weights can support all singleton words and arbitrarily long constant runs with an exponential upper run tail and still have zero entropy rate. For example mix the uniform phases of $(0^m1)^\infty$ for $m\ge2$ with weights $2^{1-m}$. The entropy of the chosen cycle and phase is finite and bounds every block entropy. The repository also supplies a deterministic every-word control with zero strong dimension. [Aligned and overlapping entropy characterization](../phase32/factorial-information.md#aligned-and-overlapping-entropy-extrema) · [Every-word zero-dimension control](../phase34/word-frequency-control.md)

## 5. Exact replay and finite measurement

Run `python -B scripts/phase39_critical_squarefree_sol.py`. The script uses integers and `Fraction`, disallows all true division in its AST, disallows float and complex literals and calls to `float`, `round`, `complex` and unchecked `pow`, and accepts dynamic exponentiation only through a nonnegative integer exponent check. It verifies the factorial ledgers, carry caps, run bounds, residue and phase-model examples, and large-pile parameter inequalities.

**Finite certificate for a finite measurement.** At $N=65{,}536$ the exact prefix carry mean is $7209/16384$, with 19,909 completed `11` and 9,472 completed `101` occurrences wholly within the prefix. The script sieves all sources up to $R=N+64$. The omitted tail after rescaling to the $N$-th cut is bounded by $2^{N-R}(R+2)$ because $2^{\omega(n)}\le n$. None of the omitted sources lands at or before column $N$, by $\omega(n)\le\log_2 n$. The lower and upper terminal floors agree and a backward recurrence gives all completed bits. This certificate concerns a single prefix and supplies no asymptotic sign or recurrence assertion.
