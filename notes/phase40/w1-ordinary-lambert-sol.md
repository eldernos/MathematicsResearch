# Marked carry packing and one-sided arcs for ordinary Lambert series

Phase 40 Wave I, Track B (`W1-B-Sol`). Base commit `9ca1247bc2087d0c22e4133100c07e17d4d059a4`.

## 0. Research question and status

- **Exact mathematical target.** For $E(2^k)=\sum_{n\ge1}(2^{kn}-1)^{-1}$, lower the upper binary interval discrepancy $D^+$ below $0.85,0.80,0.75$ at $k=2,3,4$, respectively. Push the lower prefix carry mean of $E(4)$ toward $\kappa_*=(C-1)/2$, where $C$ is the mean binary popcount of $\tau(n)$. Establish positive lower finite-state dimension for the ordinary dyadic family, or give an arithmetic criterion at growing block lengths.
- **Established inputs.** GF-223 gives discrepancy ceilings $0.873994321739,0.815653691167,0.797102919214$ and an $E(4)$ carry interval $[3.245\cdot10^{-18},0.645875130]$. GF-136 supplies the nominal-column and auxiliary-prime comparisons. GF-36 gives $1.339103\le C\le1.339116$. [GF-223](../../docs/results.md#gf-223) · [GF-136](../phase34/many-source.md) · [GF-36](../../docs/results.md#gf-36)
- **Current decisive obstruction.** Refined occupancy and a positive collision credit still admit high-discrepancy stationary rows with the exact raw mean in each ergodic component. The $E(4)$ rows also admit both sides of the critical carry mean. Fixed-width laws on the entire raw and carry alphabet can agree with a countable mixture of periodic rows.
- **Proposed method.** Pack several visible bits per nominal source, charge displacement against the minimum cost of a collision-free row, and use the strict weighted-floor score to force carry credit at a doubled column with a following hit. In a one-sided arc, charge the next opposite digit as well as the trailing excluded digits of the hit run.
- **Independent alternative.** Count the first layers of a true four-column weighted floor or bound the frequency of a long carry-one block jointly with raw voids. For entropy, count collisions of packed raw residues on a positive fraction of cuts as the block length grows.
- **Weakest sufficient new theorem used here.** Within the finite arc tests of §2, a total width-specific carry credit above the threshold printed in §2.2 suffices. For the high-side $E(4)$ carry test, a lower mean of the four-column floor above $0.169558$ suffices. For entropy, an exponentially small residue collision mass on a fixed positive fraction of cuts at arbitrarily large fixed lengths is sufficient and, with suitable constants, necessary.
- **Evidence classification.** The packing, carry, arc, and entropy deductions are **Paper proof**. The exact arithmetic and explicit stationary witnesses are **Finite certificate**. The threshold tests are **Conditional**. The inherited arithmetic comparisons, popcount mean, and sliding-block entropy characterization are **External input** for this note. All three discrepancy milestones, simple normality of $E(4)$, and positive lower finite-state dimension remain **Open** here. Cross-model review is not independent human peer review.

## 1. Marked sources give immediate carries and strict carry credit

### 1.1. Truncated carry and the strict floor

**Paper proof.** Expand $E(2^k)=\sum_n\tau(n)2^{-kn}$. Write $B_j$ for the nonnegative raw multiplicity at column $j$, $c_j$ for the carry at cut $j$ from its right, and $d_j$ for the completed binary digit at column $j$. Let $\mathbb E_N$ denote the mean over cuts $0\le j<N$. The weighted raw tail $Y_j$, carry and completed digit obey

~~~math
Y_j=\sum_{i\ge1}2^{-i}B_{j+i},\qquad
c_j=\lfloor Y_j\rfloor,\qquad B_j+c_j=d_j+2c_{j-1}.
~~~

The mean raw mass tends to $\rho=C/k$. Since $\tau(n)\le n$, source displacements, raw column loads, and endpoint carries are $O_k(\log(j+2))$ near a boundary at column $j$. For the carry bound, sum the raw column bounds with geometric weights. The telescope gives $\mathbb E_N(d_j+c_j)=\rho+o(1)$.

For width $G$, put $S_G(j)=\sum_{i=1}^G2^{-i}B_{j+i}$, and let $I_G(j)$ indicate a nonempty raw window with completed word $0^G$. The following score includes the interaction between a doubled first raw column and a later occupied column.

~~~math
L_G(j)=\max(0,\lceil S_G(j)\rceil-1),\qquad
c_j-I_G(j)\ge L_G(j).
~~~

When $I_G(j)=0$, the ordinary lower floor $\lfloor S_G(j)\rfloor$ suffices. When $I_G(j)=1$, the raw sum is positive and the fractional part of $Y_j$ is below $2^{-G}$. The denominator of $S_G(j)$ divides $2^G$. If $c_j\le \lceil S_G(j)\rceil-1$, then $Y_j<c_j+2^{-G}\le S_G(j)$, a contradiction. This also shows $I_G(j)\le c_j$. The map $s\mapsto\max(0,\lceil s\rceil-1)$ is superadditive on nonnegative $s$ by the ceiling inequality for two positive summands. Hence several disjoint sets of bits may supply credit at one cut. The score at width two is positive if the first raw column has at least three bits or if it has two bits and the second column is occupied. Every $G\ge2$ inherits that credit.

### 1.2. Packing visible bits in a nominal bin

**External input.** Use the GF-136 uniform Gaussian atom comparison for a fixed number of distinct sites in its central strip, also after specifying a compatible auxiliary prime residue. Use the weighted and reciprocal-prime Mertens estimates. The arithmetic transfer below uses the hit-product CRT proof of GF-136 with a different even truncation degree. [Local atoms and CRT proof](../phase34/many-source.md#crt-comparison-with-a-larger-cutoff) · [Mertens estimates](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/)

**Paper proof.** In a fixed-ratio source block with upper endpoint $X$, take $z=X^{1/u}$ and a fixed smooth cutoff $P'=2^{24}$. Fix valuations below 18 at primes through 997 and require valuations 0 or 1 at primes in $(997,P']$. Use the exact small-prime valuation of $\tau(n)$ through $P'$ and the unweighted prime count over $(P',z]$ to form the nominal least-bit column $q_0$. On sources with no prime square above $P'$, the true least bit is at $q_0-W$, with $W=\omega_{>z}(n)$. Under the same condition, the least three bits of the odd part of $\tau(n)$ are the product of the fixed odd factors at primes through 997, reduced modulo 8. The marks $1,3,5,7$ supply bit offset sets $\{0\},\{0,1\},\{0,2\},\{0,1,2\}$ to the left of that least bit. Higher set bits can be dropped for both lower bounds.

Partition nominal columns into disjoint bins of width $v$. Select a fixed composition $(n_1,n_3,n_5,n_7)$ of $K$ distinct sources in a bin. The total selected bit count is $b$, and the sum of their offsets within their individual marks is $e$. In a tuple with $q_0$ at nominal index $t$ in the bin, a selected bit of offset $s$ has proxy distance $v-1-t+W+s$ to the left from the rightmost bin column.

If no physical column contains two selected bits, their total distance is at least $b(b-1)/2$. For the strict score at width two, absence of a positive score permits at most two bits per column. A doubled column at positive distance must have a hole one step closer to the right. Distinct double columns have distinct predecessor holes. Every initial segment of distances $0,\ldots,h$ then contains at most $h+2$ bits. The minimum total distance in this case is at least $(b-1)(b-2)/2$. Thus the conditional mean distance per bit can be compared to $T=(b-1)/2$ for an immediate pair, or $T=(b-1)(b-2)/(2b)$ for strict carry credit.

Here are the joint comparison constants. At order $r$, choose an even first Bonferroni degree $m$. The dyadic log bands use degrees $m+2j$ for band indices $j\ge0$. With a sufficiently large **fixed** initial sieve cutoff, the excluded residue mass in each band is at most $3r/4$, and avoidance has model probability at least $\exp(-r)$. This is the same per-band estimate as GF-136. The relative sum of gaps is bounded by

~~~math
\frac{(87/32)^r(3r/4)^m}{m!\bigl(1-(3r/4)^2/((m+1)(m+2))\bigr)}
~~~

when the ratio subtracted in the denominator is below one. This sums a geometric majorant on the increasing degrees. The replay takes the first degree with this bound below $\eta(1-\eta)$ for $\eta=1/1000$. The product of the band upper bounds and the bound with one band gap subtracted give relative error at most $\eta$ by the GF-136 telescoping argument. Indeed $\exp(x)\le(1-x)^{-1}$ for $0\le x<1$ bounds both cumulative errors. The expanded band modulus is at most $z^{2m+4}$. Use $m(K)$ for a single tuple and $m(2K)$ for a union of two tuples. The latter degree also bounds orders between $K$ and $2K$, since each per-band bound increases with the order at fixed degree.

Keep tuples with middle-prime hit product at most $X^\gamma$. The model conditional mean of its logarithm is at most $(K/u+o(1))\log X$ by the one-prime atom comparison and weighted Mertens. Thus the lower retained fraction is $\beta=1-K/(\gamma u)$. The CRT endpoint exponents are $\gamma+(2m(K)+4)/u+1/2<1$ for a single tuple with one prime-power test, and $2\gamma+(2m(2K)+4)/u<1$ for the union of two retained tuples. As in GF-136, the residue assignments and powers of primes contribute $X^{o(1)}$, with only a polylogarithmic number of site tuples per bin. Each fixed smooth class changes the CRT constant and translates the local Gaussian target by a bounded amount.

On a retained atom, the upper mean of $W$ is at most $1+\Gamma\log(u/2)+o(1)$ with $\Gamma=(1+\eta)/(1-\eta)$. This follows by summing the compatible auxiliary tests for $z<p\le\sqrt X$, with at most one prime above $\sqrt X$ per source. The conditional probability of a prime-square exception above $P'$ anywhere in the tuple is at most $\Gamma K/(\beta(P'-1))+o(1)$. For $P'<p\le z$ the sieve test refines a possible hit modulo $p$ to one modulo $p^2$. The untrimmed model mass of hits at $p$ is bounded using the one-prime comparison, which accounts for the factor $1/\beta$ after retention. For $p>z$, the unconditional square count divided by the central-strip atom mass is $o(1)$. [Auxiliary tests and overlap comparison](../phase34/many-source.md#omitted-corrections-overlaps-and-disjointness)

Uniform Gaussian summation in each fixed residue class gives equal nominal intensity per offset $t$ for each label. The strip can retain at least $99/100$ of the limiting intensity for every offset. The bit-weighted mean offset cost is therefore $(v-1)/2+e/b$. Applying Markov to the proxy weighted distance gives the following lower success factor after averaging over nominal tags. The positive part of the affine per-tag lower estimate is convex, so the average lower bound holds even for tags where the affine estimate is negative.

~~~math
s_{\rm ok}=1-\frac{1+\Gamma\log(u/2)+(v-1)/2+e/b}{T}-10^{-5}.
~~~

The square loss in this formula exceeds the auxiliary-test bound in every certified row. Let $\lambda_a^-,\lambda_a^+$ enclose the Gaussian-summed intensity of label $a$ in the bin. The lower endpoint uses the lower residue mass from the CRT convolution multiplied by $99/100$, by $v/k$, and by $1-1/(2(997-1))$ for the fixed square restrictions through $P'$. The latter bound follows by summing $p^{-2}$ over odd integers above 997. For the upper endpoint, add all missing mass to the lower mass of the given label and multiply by $v/k$. The convolution uses the exact valuation terms $(1-p^{-1})p^{-j}$ and rounds every update downward on the $10^{15}$ grid. It credits only $0\le j<18$.

Let $Z$ count successful unordered marked tuples in the bin. Its first moment has lower bound $A$ and its second moment has upper bound $B$.

~~~math
A=(1-\eta)\beta s_{\rm ok}
 \prod_a\frac{(\lambda_a^-)^{n_a}}{n_a!},
\qquad
B=(1+\eta)\prod_a\sum_{t=0}^{n_a}
 \frac{(\lambda_a^+)^{n_a+t}}{(n_a-t)!(t!)^2}.
~~~

In the second moment there are $n_a-t$ common sites of mark $a$ and two ordered, disjoint sets of $t$ new sites. The product of the Gaussian weights over distinct sites has the full product limit because each single-site weight tends to zero. All comparisons use the same nominal bins and the same retention test. Cauchy–Schwarz gives lower density $A^2/(vB)$ of successful bins per physical column. Select a pair or a single strict-score cut in each successful bin. Bins use disjoint sources, and $\lfloor B_j/2\rfloor$ or the superadditive strict score counts the selected units even when different bins contribute to the same cut. Apply the argument on any fixed number of dyadic subblocks ending at the source prefix boundary. Shifts across their ends have negligible cost, and the fraction of the prefix covered tends to one as the number of subblocks increases after the prefix limit.

### 1.3. Exact packing constants

**Finite certificate.** The following parameters give the certified lower bounds, with mark counts in order $1,3,5,7$.

| Quantity | Stretch | Bin width | Mark counts | $\gamma$ | $u$ | Lower bound |
|---|---:|---:|---|---|---:|---:|
| Immediate $\lfloor B_{j+1}/2\rfloor$ | 2 | 3 | $(3,5,0,1)$ | $3/20$ | 183 | $0.000000000004369287$ |
| $L_G$, every fixed $G\ge2$ | 2 | 4 | $(2,7,0,1)$ | $3/20$ | 195 | $0.000000000000195778464$ |
| $L_G$, every fixed $G\ge2$ | 3 | 4 | $(2,7,0,1)$ | $3/20$ | 195 | $0.000000000000008201669$ |
| $L_G$, every fixed $G\ge2$ | 4 | 3 | $(2,5,0,2)$ | $1/8$ | 171 | $0.000000000000000897490$ |

The immediate floor improves the Phase 39 lower carry endpoint by more than a factor of $10^6$. The table entries are certified lower bounds. The millionfold ratio compares two very small carry guarantees, and the discrepancy milestones in §2.2 remain open. The immediate floor also lower-bounds the mean of $\lfloor S_G\rfloor$ for every fixed $G\ge1$. These statements use the actual simultaneous bits of the selected sources. The joint CRT calculation conditions on the nominal tuple and uses first moments for its omitted prime counts, so it needs no joint omitted-prime displacement law.

## 2. Discrepancy from a two-sided run count and a one-sided arc

### 2.1. Stationary transfer

**Paper proof.** Write $O_G$ for the lower raw occupancy at width $G$ and $\Delta$ for a lower mean of $L_G$. The completed-hit density counts ones plus $\min(m,G-1)$ per complete zero run of length $m$, up to a bounded endpoint loss for fixed $G$. Raw-hit density can exceed completed-hit density only on the cuts charged by $I_G$. The carry telescope and §1.1 give a lower capped-zero-run budget $O_G-\rho+\Delta$. Put $s=(O_G-C_{\rm up}/k+\Delta)/(G-1)$ when this value is positive. Each transition direction has lower frequency at least $s$. For $1\le r\le G-1$ the lower frequency of phases of circle norm at least $2^{-r-1}$ is at least $(r+1)s$. A zero run of length $m$ supplies its last $\min(m,r)$ phases, and the following one run supplies its last phase. Together these dominate $(r+1)\min(m,G-1)/(G-1)$.

Consider a circle arc of length $\ell$ and a chain of $H$ consecutive doubling phases in it. Lift the chain to one real interval of length $\ell$. For $\ell<1/3$ the integers $2v_i-v_{i+1}$ lie in an interval of length $3\ell<1$, so they have one common value $a$. Then $v_i-a=2^i(v_0-a)$ and every point of the arc has circle norm at most $\ell/(1-2^{1-H})$. Thus when $\ell<(1-2^{1-H})2^{-r-1}$ and an $H$-chain occurs, the arc excludes all phases counted by the radial lower bound.

If the arc wraps about zero, it already has all norms at most $\ell$ and excludes those same phases at the indicated length. Suppose it lies on one side of zero and has no $H$-chain. The absence of a five-hit chain excludes at least $1/5-o(1)$ of the phases. In the other case the five-hit lift puts the arc within norm $2^{-r}$ at the indicated length. For $r\ge2$ each hit therefore lies in a run with at least $r$ identical leading bits, and every hit has the same leading bit because the arc is on one side. In a run the norm doubles as the cut advances, so its hits are consecutive. There are at most $H-1$ hits per hit run. Each such run has at least $r-1$ trailing nonhits, followed by at least one nonhit of the other digit. These sets of nonhits are disjoint across hit runs, with a bounded endpoint loss. This yields excluded fraction at least $r/(H+r-1)-o(1)$. The digit from the following opposite run is the extra exclusion relative to the Phase 39 test. Along with the general no-chain bound this gives

~~~math
e(H,1)=1/H,\qquad
e(H,r)=\max(1/H,\min(1/5,r/(H+r-1)))\quad(r\ge2).
~~~

The gap of arc excess from one is at least $\ell+\min(e(H,r),(r+1)s)-o(1)$ at each eligible length. An extra test for $\ell<9/32$ gives excluded density at least $\min(1/5,s)$. Indeed a five-hit chain forces the norm of every point of a nonwrapping arc below $1/2$, and the other digit has frequency at least $s$. A wrapping arc has at least one side of length at most $9/64<1/4$. The phases of the transition direction on that side have norm at least $1/4$ and are excluded. Without a five-hit chain use the $1/5$ bound. This test covers the length $1/4$ when checking strict separation below $0.75$.

Take the strongest available test at each length. Inspect zero and the exact lengths where tests expire, since between successive expirations the gap lower bound increases with slope one. Beyond $9/32$ use the length alone. Arc complements turn deficit into excess, with the same inequalities. All prefix errors are uniform in the arc for the fixed finite family of tests.

### 2.2. Replayed bounds and sufficient improvements

**Finite certificate.** Use $1\le r\le8$, $2\le H\le64$, and only the published Phase 39 occupancy at the indicated width in each row. The credits are from §1.3. The following rational endpoints are rounded upward. [Phase 39 occupancy and arc inputs](../phase39/w3-lambert-exploitation-sol.md#3-ordinary-discrepancy-from-visible-bit-unions-and-carry-credit)

| Series | Width | Inherited occupancy floor | New $D^+$ ceiling | Target |
|---|---:|---:|---:|---:|
| $E(4)$ | 12 | $0.930136115537$ | **$0.873994321622952$** | $0.85$ |
| $E(8)$ | 10 | $0.811922370593$ | **$0.815649906271320$** | $0.80$ |
| $E(16)$ | 9 | $0.709211905533$ | **$0.797087898843704$** | $0.75$ |

The arc geometry accounts for most of the change. The width-12 run budget also bounds the upper carry mean of $E(4)$ by $0.645869080406$, since the one-frequency is at least the frequency of either transition.

**Conditional.** A total lower credit $\Delta$ at the indicated width strictly exceeding $0.065984384624$, $0.046950344663$, or $0.125628129624$, respectively, suffices to reach the target in the corresponding row. These are rounded-up infima for the finite arc family using that one occupancy input. At each edge at or below the target gap, retain only tests with sufficient length and with strict room in the no-chain exclusion. Solve the linear credit inequality for each retained test. Take the smallest requirement at that edge and the largest over the edge list.

**Open.** The $E(4)$ carry interval still contains $\kappa_*\in[0.1695515,0.169558]$. A lower mean of $\lfloor S_4\rfloor$ strictly above $0.169558$ would imply upper one-frequency below $1/2$. A prime-pair approach needs a quantitative joint count for the actual weighted column thresholds, including the terms with omitted primes at both sites. The displacement expectations and nominal overlap bounds here give the packing floor but leave that joint count open.

## 3. Stationary witnesses for the strengthened information

**Paper proof.** The information tested here is exact raw mean $\rho$ in every ergodic component, the nonnegative carry identity with actual floor carries, all BA-92 Phase 38 occupancy floors, the three stronger published Phase 39 floors in §2.2 at their respective stretches, and the weighted carry and immediate floors of §1.3. Choose the admissible value $C=1.339103$. Start with repeated digit periods $10^{n-1}$. In a variant with $a$ active carry cuts use $c=1$ at the first $a$ cuts beginning at the one digit and $c=0$ elsewhere. For $1\le a<n-1$ the raw support inside the variant is offsets $1,\ldots,a$, with two bits at offset $a$. Its raw sum is $1+a$. Alternate between the two integers bracketing $\rho n-1$ in the exact proportions giving mean $\rho n-1$. A common denominator of the proportions gives a single periodic superperiod. Both variants have first occupied offset 1, so the distance from a last occupied column to the next first occupied column depends only on the departing variant. The void count per period of the variant is $\max(0,n-a-G+1)$. The telescoped binary tail of each periodic row is the sum of its carry and its terminating-rule digit tail, which lies in $[0,1)$. Hence the carries are the actual floors.

For an auxiliary component, repeat digit period $100$, using the variants $a=0$ and $a=2$. The share of the latter is $(3\rho-1)/2$ so the component has exact raw mean $\rho$. Its raw tiles are $100$ and $012$. Alternate the two variants as often as their rational counts permit in a periodic superperiod. Raw gaps have length at most four in the sense of distance between hits, so all tested occupancy floors hold in this component with density one. Each $012$ followed by $100$ supplies a doubled raw column followed immediately by another hit, ensuring positive $L_2$ and all higher-width scores. The density of these ordered pairs of variants is the smaller variant share divided by three. Its immediate carry floor is at least the share of $012$ divided by three.

**Finite certificate.** Mix in the auxiliary component with weight $10^{-5}$. In the remaining mass use the two principal superperiods below, with the stated proportion on the first. On a single-one digit orbit the phases are $2^i/(2^n-1)$ for $0\le i<n$. The anchored excess is computed through the larger of the two phases at index $n-p$ in the corresponding period. Right limits of half-open arcs include that endpoint in the discrepancy supremum. The replay checks every occupancy inequality strictly, as well as the immediate and strict-score floors.

| Series | Main periods | First share | $p$ | Lower anchored excess |
|---|---|---|---:|---:|
| $E(4)$ | 38, 39 | $62/100$ | 5 | **$0.864503525505$** |
| $E(8)$ | 21, 22 | $12/100$ | 4 | **$0.800348484483$** |
| $E(16)$ | 18, 19 | $30/100$ | 4 | **$0.776965051054$** |

Thus each requested milestone fails for a stationary model even with these additional carry observables and Phase 39 occupancy floors. These are feasible witnesses for the specified set of constraints. The models provide no digit-law conclusion for the arithmetic values $E(4)$, $E(8)$ or $E(16)$. Optimizing over all feasible stationary rows remains open.

The stretch-two witness has one-frequency below $1/2$, hence a carry mean above $\kappa_*$. For the opposite sign, retain the auxiliary component with the same weight and use a zero-carry balanced periodic binary row as the main component. Its raw bits are successive differences of $\lfloor j\rho\rfloor$ and all consecutive pairs contain a one because $\rho>1/2$. A rational period exists, its occupancy on all tested widths equals one, and the total carry mean is only $10^{-5}(\rho-1/3)<\rho-1/2$. Both witnesses can also accommodate qualitative positivity of all finite words. For each finite word, repeat a period containing it and a distinguished one followed by a long stretch of zeros. Take a period length divisible by the denominator of $\rho$. With the period sufficiently long, its target integer raw sum minus its digit sum is nonnegative and fits within the long zero stretch as the number of active carry cuts beginning at the distinguished one. The resulting periodic component has the same exact raw mean. Mix countably many such components with small positive weights of arbitrarily small total mass. The strict margins of the finitely many occupancy and arc constraints, the positive width-two score margin, and the two strict carry signs persist.

## 4. Packed residues at growing lengths and the exact local obstruction

### 4.1. An entropy criterion on the arithmetic side

**External input.** Use Kozachinskiy and Shen's sliding-block characterization of lower finite-state dimension as the limit over block length of the normalized lower prefix block entropy, in bits. [Sliding-block characterization](https://arxiv.org/abs/1701.09060)

**Paper proof.** Let $R_m(j)$ be the residue of the packed raw integer $\sum_{i=1}^m2^{m-i}B_{j+i}$ modulo $2^m$, and let $D_m(j)$ be the packed completed word. The carry telescope gives

~~~math
D_m(j)=(R_m(j)+c_{j+m})\bmod 2^m.
~~~

For uniform prefix cuts, each residue variable is a deterministic function of the other one and the terminal carry. Consequently their Shannon entropies differ by at most $H(c_{j+m})$. The mean of that carry is at most $\rho+o(1)$ for fixed $m$. The cross-entropy against the probability mass $2^{-v-1}$ at $v\ge0$ shows $H(c_{j+m})\le1+\rho+o(1)$. The finite-state dimension therefore equals the normalized lower entropy rate of the packed raw residues as $m$ tends to infinity after the prefix limit. This transfer uses a bounded mean of terminal carry and allows arbitrary dependence between that carry and the packed raw residue.

Here is an equivalent growing-length target that uses only counting. Let $P_{m,N}$ denote the empirical law of $R_m$ over all prefix cuts. It suffices that for some fixed $q,\alpha>0$ and arbitrarily large $m$, all sufficiently large prefixes at that fixed $m$ admit a subprobability $\nu_{m,N}\le P_{m,N}$ with

~~~math
\sum_v\nu_{m,N}(v)\ge q,\qquad
\sum_v\nu_{m,N}(v)^2\le2^{-\alpha m}.
~~~

Writing $w=\sum_v\nu_{m,N}(v)$, entropy concavity and the collision-entropy bound give $H(P_{m,N})\ge w(\alpha m+2\log_2 w)$ and hence lower entropy rate at least $q\alpha$. The existence of the entropy-rate limit justifies the use of an unbounded set of widths. Conversely, if the rate is positive, choose $0<2\alpha$ strictly below it. For all sufficiently large fixed $m$ and eventually all prefixes, $H(P_{m,N})\ge 2\alpha m$. On the set of residues with $P_{m,N}(v)>2^{-\alpha m}$, each self-information is below $\alpha m$. Splitting into this part and its complement of mass $w$ gives $H(P_{m,N})\le1+\alpha m+wm$. Thus $w\ge\alpha-1/m$. Take $\nu_{m,N}$ to be the restriction to the complementary set. Its squared mass sum is at most $2^{-\alpha m}$, and $w\ge\alpha/2$ at sufficiently large widths. One arithmetic route is to choose a positive fraction of cuts and count pairs with equal packed integer residues on that fraction. A full raw point-process limit would be stronger input than this collision estimate.

### 4.2. Exact matching of bounded windows with unbounded carries

**Paper proof.** Fix a stationary process on a countable local alphabet, for example the triples $(B_j,c_j,d_j)$ with integrable raw and carry coordinates, and a maximum window length $M\ge2$. Put the probabilities of the length-$M$ words on the edges of the directed overlap graph, from each word's length-$(M-1)$ prefix to its suffix. This is a nonnegative summable circulation with total edge mass one. Enumerate the simple directed cycles and, for each, subtract the minimum remaining mass on its edges. In the limit the residual is still a summable circulation by monotone convergence. A nonzero positive edge from $u$ to $v$ would force a cycle. To see this, take the set reachable from $v$ along positive edges. This set has zero outward flow. If it omits $u$, the edge contributes positive inward flow, contradicting balance after summation over the set. Thus $u$ is reachable from $v$. The enumeration would have removed that positive cycle. So the original circulation is a countable weighted sum of cycles.

The induced mixture of periodic joint rows matches **the entire** stationary length-$M$ law and all shorter marginals exactly. It therefore preserves every integrable expectation of those coordinates, including unbounded carry or factorial scores, all fixed-window collision probabilities, and the local carry identity. For the binary projection its entropy rate is zero. To prove this, restrict first to finitely many of the periodic components with total mass $1-\varepsilon$. Their combined number of possible words is bounded by the sum of their periods. The remaining mass contributes at most $\varepsilon m$ to the length-$m$ entropy, and the binary split costs at most one bit. Divide by $m$ and let $\varepsilon$ tend to zero. The general cycle argument concerns stationary finite-window constraints at the mixture level. The separate witnesses in §3 enforce the exact mean on each ergodic component and the full carry-floor identity.

**Open.** The residue collision estimate in §4.1 remains unproved for the ordinary Lambert values. A fixed but arbitrarily rich collection of local CRT comparisons gives a finite-window law of the type in §4.2. A dimension result requires quantitative control that persists as the block length tends to infinity.

## 5. Replay

**Finite certificate.** Run `python -B scripts/phase40_ordinary_lambert_sol.py`. The script uses only the standard library, integers, and exact fractions. Its AST audit rejects inexact literals, true division, and calls and imports outside its allowlist. The replay checks 3,024 carry and packed-residue cases, strict-score superadditivity, the two packing cost bounds, all used CRT exponent inequalities, directed endpoints and arc thresholds, and the explicit periodic witness inequalities. The inherited Phase 38 and selected Phase 39 occupancy numerators and the popcount enclosure are embedded inputs. [Exact verifier](../../scripts/phase40_ordinary_lambert_sol.py)
