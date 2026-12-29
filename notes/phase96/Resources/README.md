# Time and the cost of naming a failing base

**Phase 96 B · Paper proof.** In any nonempty open rational interval one computable transcendental point needs asymptotically the full entropy rate in program bits under every adequate primitive-recursive clock. Without a clock a single program works. There is also a **different computable absolutely normal point** with a strictly intermediate limit, $1/16$ bit per observation at tolerance $1/2$ and clock $2^N$, simultaneously for all four scans. Section 4 constructs it by forcing a little over half the sample at selected powers of two. Section 5 gives continuum many absolutely normal noncomputable points with bounded cost.

## 1. Conventions and inputs

At integer base $b\ge2$ observe $y_i=\{b^ix\}$ for $0\le i<M$, using terminating expansions. Discrepancy is the supremum of the absolute difference between empirical mass and length over half-open intervals, restricted to initial intervals for star, unrestricted for extreme. Instantaneous failure means discrepancy strictly above $0<\varepsilon<1$ at $M=N$. Persistent failure requires this at some $M\ge N$ in that same base. Equality passes. Instantaneous star implies each of the other failures, and each implies persistent extreme. Extreme failure is equivalent to positive excess above tolerance on some circular arc by complementation.

For any of these four tests let $C_x(N,\varepsilon)$ be the minimum length of a finite binary program $p$ for a fixed optimal plain machine $U(p,N)$ halting with exactly one canonical binary failing base. Let $C_x^t$ impose at most $t(N)$ steps, including output. Empty minima are infinite. Only $N\ge1$ in ordinary binary is supplied. The test and tolerance specify success. There is no oracle, saved state, free table or advice. A program can vary with $N$ and pays for all its bits. Use natural logs for entropy and bits for lengths. Write

~~~math
D(q\Vert u)=q\ln(q/u)+(1-q)\ln((1-q)/(1-u)),
~~~

~~~math
a(\varepsilon)=I(\varepsilon)/\ln 2,\qquad
I(\varepsilon)=\inf_{0<u<1-\varepsilon}D(u+\varepsilon\Vert u).
~~~

Use deterministic multitape bit machines with separate read-only inputs and at most one output bit per step. The reference machine has a literal branch on prefix 0 copying the suffix in its original order, ignoring $N$. Allow one dispatch and one end check, hence $L+1$ program bits and at most $L+2$ steps for $L$ output bits. Prefix 1 permits fixed-machine compilation with constant description overhead and an efficient simulator as specified in §6. No general speed property follows from plain optimality.

| Input | Role |
|---|---|
| [A §§1–3, 5](../Description/README.md) | Common model, literal code, certified open-box search, coding comparisons |
| [GF-686 §§1, 5–7](../../phase95/Order/Effective/README.md) | Effective selection, individual onsets, primitive-recursive orders, cost model |
| [GF-688 §§1–5](../../phase95/Hidden/Extensions/README.md) | Optional countable power patterns and joint onsets |
| [Frozen B0 §§3–4, 6](../../../reviews/phase96/B0-blind.md) | Earlier shell scheduler and objections about clocks and simulation |
| [Dispatch B and H](../../../docs/phase96-dispatch.md) | Binary slot specification and formal boundary |

B0's shell ordering also targets an additive logarithmic loss. We use the binary slots below, charge the final end check explicitly, and give a separate construction for the intermediate limit. No assumption on efficient random access to repaired orders enters.

## 2. B1. Encoding all runs of one clock

Fix $U,t$. Use positive slots. In the binary word for slot number $s$, count the initial ones $m$, require a following zero and read exactly $m$ more bits $w$ starting with one. Require $m\ge1$. If any requirement fails return a dummy. Otherwise interpret $w$ as $N$ and **all** remaining bits as $p$, including an empty suffix or leading zeros. Thus

~~~math
\mathrm{bin}(s(N,p))=1^m0wp,\qquad
w=\mathrm{bin}(N),\quad m=1+\lfloor\log_2 N\rfloor.
~~~

Every encoded word parses back by the first zero and the fixed cut. Every accepted word re-encodes identically. The slots are injective even across program lengths. For instance $N=1$ gives $101$, $1010$, $10100$ for the empty, one-zero and two-zero programs. These are complete words with known ends, with no prefix-free requirement.

At trial $j=2s$ run the parsed input through step $t(N)$ inclusive. Use the decoded base only on a halt in budget with a word of length at least two starting with one. Blanks, invalid parses, invalid outputs, timeouts and all odd positions give raw value zero. This definition includes a check for a halt at time zero. No nonhalting test is needed.

From the empty prefix, retain a raw base at least two absent from the **repaired** prefix. Otherwise emit the least unused integer at least two. At trial $j$ there are $j$ candidates from two through $j+1$ and only $j-1$ previous entries. This bounded rule always adds one fresh base. After odd trial $2h-1$ the prefix contains two through $h+1$, by induction since that trial fills the least gap. Hence this injection is a permutation with inverse $\pi(b)\le 2b-3$, computable by bounded search on its entries. For a valid raw $b$ at $j$, either it is emitted then or its unique appearance is earlier, even if a filler took it. Thus $\pi(b)\le j$ in both cases. Deleting duplicates and waiting for the next valid output could diverge even for a constant clock.

The construction is total computable for a total computable clock. For fixed primitive-recursive $t$ it is primitive recursive. Finite strings can be stored as integers with an extra initial one. Length, cuts, parsing and canonical decoding use bounded operations. A fixed machine transition on coded tape stacks and state is primitive recursive, so iterating with halts frozen through $t(N)$ is too. Recurse on the trial number storing a finite sequence of previous entries, using bounded membership and replacement. The inverse has the same closure. This is a statement about functions of integer values, with no running time bound polynomial in the bit length of the trial.

Let $J$ be the first failing trial for the chosen scan, horizon and tolerance. For **every** successful timed program, also when its output fails only at a later length, the permutation contains that base by trial $2s$. Doubling appends a zero. Consequently

~~~math
J\le\pi(b)\le2s<2^{|p|+2m+2},
\qquad
\log_2 J<|p|+2\lfloor\log_2 N\rfloor+4.
\tag{1}
~~~

No search for the winning base, choice of $x$, tolerance or persistent witnessing length enters the order. In contrast, numbering $p$ by $k=2^{|p|}+\mathrm{val}(p)$ and using $(N+k)(N+k+1)/2+k$ gives log deadline $2|p|+O(1)$ when $|p|$ grows linearly in $N$. More generally it is at most $2|p|+O(\log(N+1))$. A rank lower bound then forces only half the desired linear coefficient through that estimate.

## 3. B1 and B2. One selection, many clocks

### The point and the rates

Fix any jointly total computable family $(e,N)\mapsto t_e(N)$ of nonnegative integer clocks, possibly empty. Generate its repaired orders first. Adjoin natural order $j+1$ and all primitive-recursive orders as in GF-686. Also explicitly include the §2 rows for all syntactic primitive-recursive clocks so their indices are available. Syntax induction and finite iteration give a **total computable** interpreter for well-formed trees. A primitive-recursive universal evaluator for unary primitive-recursive functions would contradict diagonal addition of one. Only each individual row needs the primitive-recursive closure above. One can equally interleave the rows for all finite machine tables. Simulation and compilation constants may depend on the fixed machines, and evaluation costs and onsets on the clock. The bit loss in (1) does not.

By GF-686, in the prescribed interval select one computable transcendental $x$ for this array. For every row and fixed real tolerance all four ranks satisfy $\log_2 J/N\to a(\varepsilon)$, with computable individual onsets for rational tolerances and rational rate errors. In particular $x$ is absolutely normal since every fixed base eventually passes at every positive rational tolerance. Taking the minimum in (1) gives simultaneously for every listed clock and every primitive-recursive clock

~~~math
\liminf_{N\to\infty} C_x^t(N,\varepsilon)/N\ge a(\varepsilon).
\tag{2}
~~~

Infinities cause no exception. If $F_*$ is the numerically least instantaneous star failure, natural order gives $F_*=J_*+1$ eventually, so its bit length $L_*=1+\lfloor\log_2 F_*\rfloor$ satisfies $L_*/N\to a(\varepsilon)$. Whenever the literal run fits eventually, (2) is equality as a limit by $C_x^t\le L_*+1$. In particular $\liminf t(N)/N>a(\varepsilon)$ suffices on the reference machine, hence every superlinear clock in the family works at every fixed tolerance. For any scan the least numerical failure has the same length rate, so $\limsup t(N)/N<a(\varepsilon)$ forces eventual infinity even for arbitrarily long programs. At the critical slope the first-order law alone does not decide feasibility.

### Individual onsets

For rational $\varepsilon,\eta$ with $0<\varepsilon<1$ and $\eta>0$, request GF-686 rank onsets for the clock row and natural order with natural-log error $\eta/8$, less than $\eta\ln 2/4$. Beyond them impose $(2\lfloor\log_2 N\rfloor+4)/N<\eta/4$, effectively by checking the left endpoints $2^m$ of dyadic blocks where the block maxima decrease. This gives the lower estimate $C_x^t/N>a-\eta$ and the unconditional literal length and step bounds

~~~math
L_*+1\le L_*+2\le\log_2 J_*+4<(a+\eta/2)N .
~~~

Thus the upper estimate applies at **each** such $N$ satisfying $t(N)\ge\lceil qN\rceil$ for any rational $a+\eta/2<q<a+\eta$. For a smaller positive slope gap rerun with smaller error. A supplied onset of the clock inequality gives a computable two-sided onset by taking the maximum. Strict rational brackets for $a$ are computable by GF-686 §1. An asymptotic promise alone need not supply a uniform algorithm for the clock threshold. For example a family can have $t_e(N)=N^2$ except for zero exactly at the step a specified computation first halts. A uniform two-sided onset at fixed positive tolerance would bound every such halting time, deciding halting.

### Removing the clock and minimizing time

By [A §3](../Description/README.md), a fixed program containing the enclosure algorithm for $x$ returns two at $N=1$ and for $N\ge2$ dovetails through integer bases and precisions until all positive times $i<N$ are certified in $(0,1/N)$ modulo one. Polynomial Weyl equidistribution in the base gives an open-box hit since each nonzero integer character has irrational leading coefficient. A strict hit survives rational enclosure refinement. Even losing observation zero gives star discrepancy at least $1-2/N$. Hence one program of length $c_x$ succeeds in all four scans whenever $N>2/(1-\varepsilon)$, proving $C_x=O_x(1)$. The running maximum of its halting times through $N$ is a total computable clock $t_x$.

For fixed scan, tolerance and **real** $0<r<a(\varepsilon)$ let $\tau_r(N)$ be the minimum actual halting time over all successful programs of length at most $\lfloor rN\rfloor$. Once the preceding horizon bound holds and $rN\ge c_x$, this finite set of successful programs is nonempty. For each listed or primitive-recursive $t$, (2) gives $C_x^t>rN$ eventually. Therefore

~~~math
\forall t\ \exists N_0(t,x,r,\varepsilon,\mathrm{scan})\
\forall N\ge N_0,\qquad t(N)<\tau_r(N)\le t_x(N).
~~~

This bounds **all** short witnesses, without computing their minimum time. The array and interval precede $x$, then come the scan, tolerance, rate and clock. No common onset over primitive-recursive clocks works, since a sufficiently large constant added to $N^2$ covers any chosen finite prefix of $t_x$. Nor can any computable $x$ defeat all total computable clocks, by the same program (for a rational of denominator $q$ just output $2q$). The point may change with the array.

For example, if $f_i$ enumerates the syntactic primitive-recursive functions, set $g(N)=1+\max_{i\le N}f_i(N)$. This total computable clock eventually dominates each of them. Include every fixed positive iterate of $g$ as a row. All clocks eventually bounded by a row inherit its lower bound by monotonicity, while $t_x$ still gives bounded cost and eventually exceeds every such iterate. This separates those time bounds from unrestricted total computable time on one point.

### Joint option

Apply GF-688 **instead** to the same array, for example excluding tuples containing a full triple $\{3m-2,3m-1,3m\}$, $m\ge1$. Every remaining nonempty finite tuple of distinct nonzero integer powers has the same four box rank laws and onsets. In particular the singleton exponent one remains. The same lower transfer and natural literal upper work for each eligible tuple. For bounded unrestricted cost, focus on one coordinate, a computable irrational, and let every other star box side have length one. One coordinate program per tuple suffices. The prescribed excluded tuples retain their base-three failures. This is a simultaneous selection, with no identification with a previously computed real.

## 4. B2. A strictly intermediate limit

**Theorem.** For the reference machine, at $t(N)=2^N$ and $\varepsilon=1/2$ there exists a computable absolutely normal $x$ with

~~~math
\lim_{N\to\infty} C_x^t(N,1/2)/N=1/16
\tag{3}
~~~

for all four scans. This lies strictly between zero and $a(1/2)\ge1/(2\ln2)$ by the second derivative bound for relative entropy in GF-686 §1. Its unrestricted cost is bounded by §3. This point is separate from the full-rate point, since the clock is primitive recursive.

Sending only a prefix of a natural winner leaves the suffix unspecified. A decoder searching the suffixes would need a charged procedure for finding a success. Instead fix a whole list of possible outputs before choosing any real. We arrange a success in the list and bound **every** shorter timed program, including those which compute unrelated bases or exploit earlier successes.

The main danger is reuse. Forcing nearly all observations at length $k$ could give a cheap failure well past $k$. We force just over half. A competing base whose samples encounter these bits must pay twice in the probability estimate. Its scale must line up with the random stride, and any remaining shortage of hits must come from fresh bits. We bound both costs without requiring the base itself to be a power of two.

### The list and the forcing

For each $k\ge256$ put

~~~math
l_k=\lfloor k/16\rfloor,\quad
d_k=2^{l_k}+u_k,\quad 0\le u_k<2^{l_k},\quad
q_k=\lfloor k/2\rfloor+1,\quad h_k=\lceil\log_2(4k)\rceil .
~~~

Start with independent fair bits for the $l_k$-bit words $u_k$ and for a background binary expansion. In the latter force zeros in positions

~~~math
j d_k+1,\ldots,j d_k+h_k,\qquad 1\le j\le q_k ,
\tag{4}
~~~

counting from one after the binary point. Take the union on overlaps. Write $x$ for the resulting binary sum. There are infinitely many forced zeros, so it represents its terminating convention even at a dyadic point. Through position $P$ at most

~~~math
H(P)=\sum_{256\le k\le16(1+\lfloor\log_2 P\rfloor)} q_k h_k
=O((1+\log P)^3)
\tag{5}
~~~

bits are forced, uniformly in the choices. A finite prefix is computable from finitely many source bits.

At $N=k$ and base $2^{d_k}$ the $q_k$ observations at times $1,\ldots,q_k$ lie in $[0,1/(4k))$, giving excess at least $q_k/k-1/(4k)>1/2$. For each $N$ the decoder takes exactly $l_N$ payload bits, retaining initial zeros, prefixes a one to obtain the counter $d_N$, then writes one followed by $d_N$ zeros. A multitape decrement loop costs $O(N2^{N/16})$ including output, hence fits $2^N$ eventually even after the simulation overhead in §6. This gives the upper bound $l_N+O(1)$ with the same decoder for the entire list. The payload is paid for in full. Existence of a successful program requires no algorithm on the clock to pick that payload.

### The lower-bound events

At observation length $M$ consider all valid outputs on all $1\le N\le M$ within $2^N$ steps from programs of length at most

~~~math
f(M)=\lfloor M/16\rfloor-\lceil\sqrt M\rceil .
~~~

Use an empty set for a negative cutoff. This computable set, fixed before any random choices, has size at most $M2^{f(M)+1}$ and $\log_2 b\le2^M$ for each output. We construct finite events covering instantaneous extreme failures on it, with **effectively summable** probabilities in $M$. This choice of trials is important for persistent scans. An earlier base is tried again even though a program for it may not work on input $M$.

Write $L=\log_2 b$. Use the following elementary bound repeatedly. For independent Bernoulli trials of mean $v$, the probability of an upward empirical deviation at least $z>0$ is at most $\exp(-2nz^2)$ in $n$ trials. Indeed the log moment generating function of a centered Bernoulli has value and slope zero at zero and second derivative at most $1/4$ (a tilted Bernoulli variance). Apply the exponential bound at $4z$.

**Moderate output lengths, $L<M^{16}$.** Truncate $x$ at $P=M^{17}+10$ bits. Each sample moves by less than $1/128$ in circular distance. Round a positive failing arc outward to a grid of mesh $1/64$, then enlarge by $1/128$ on each end to capture the truncated samples. Use the finite event that one of these enlarged arcs of length $v$ has truncated fraction greater than $v+1/2-3/64$. This includes all true failures. For an unrestricted fair binary source, another enlargement by $1/128$ on each end returns to true samples, with excess above $1/2-4/64$.

Split times into six residue classes. At least one nonempty class exceeds that same threshold. Within it the first digits in base $b^6$ are independent uniform under Lebesgue measure, by equal cylinder lengths and the uniform starting point $\{b^r x\}$ for residue $r$. Cover the arc by intersecting digit cells at cost at most $2/b^6\le2/64$ in length. The Bernoulli deviation is at least $26/64$. Conditional on any schedule (4), each length-$P$ word has probability at most $2^{H(P)}$ times its fair probability. Thus a per-base upper bound for the finite event is

~~~math
6\cdot 65^2\,2^{H(P)}
\exp\big(-2(26/64)^2\lfloor M/6\rfloor\big).
\tag{6}
~~~

Allowing closed enlargements causes no problem for the fair continuous law. Here $2(26/64)^2/6>(\ln 2)/16$, so the union over the programs is summable.

**Very long outputs, $M^{16}\le L\le 2^M$.** Set $s=\lceil\log_2 M\rceil+4$, $n_i=\lfloor iL\rfloor$ for $1\le i<M$. These integers are the bit lengths of $b^i$ minus one. Use the disjoint blocks of positions

~~~math
B_i=(n_i-s,n_i+s]\cap\mathbb Z .
~~~

Call a block touched when it meets (4). Ignore time zero and count every touched observation as a possible hit. Condition for now on the schedule. For an untouched block reveal the prefix through $n_i-s$, then its $2s$ fresh bits. For an arc of length $p$ count a possible hit when the **closed** binary cell through $n_i+s$, scaled by $b^i$ and reduced modulo one, meets the closed arc. This is decidable with rational endpoints. Conditional on the prefix the selected subcell is uniform. The parent interval after scaling has length at least $2^s$, and the child length is at most $2^{1-s}$. The union of successful children projects inside the arc enlarged by one child length on either end. Dividing the measure in the parent by its length costs at most another $2^{-s}$ for a partial period. Thus the conditional probability is at most $p+5\cdot 2^{-s}\le p+1/M$. This argument needs no independence of the actual samples. Previous possible-hit decisions depend only on the earlier prefix.

Use all circular grid arcs of mesh $1/M$. Let $c$ count time zero and the touched blocks. Test whether some arc has more than $Mp+M/2-2$ possible hits including the $c$ automatic ones. Outward rounding shows this covers every failure. For a fixed arc, iterating the conditional moment bound with parameter $1/4$ gives probability at most

~~~math
\exp\left(-\frac{Mp+M/2-2-c}{4}
       +\frac{2}{7}(M-c)(p+1/M)\right).
~~~

Indeed $e^{1/4}-1<2/7$ by the exponential series (from the quadratic term bound successive ratios by $1/12$). Maximizing the affine exponent at $p=0,1$ bounds this by

~~~math
e^1\max\{\exp(-M/8+c/4),\ \exp(-5M/56)\}.
\tag{7}
~~~

The second endpoint also has a nonpositive term in $c$. The linear loss at the first endpoint is what permits interference from a previous length $k$ very close to $M$.

### Counting touched scales

All remaining estimates hold for $M\ge256$. A touch implies $j d_k\le M2^M+s$, hence $k\le32M$, $j\le32M$ and $h_k\le s+3$. Put $R=4s$. Then

~~~math
|iL-jd_k|\le R,\qquad d_k\ge M^{14}.
\tag{8}
~~~

The latter follows from $(M^{16}-R)/(32M)\ge M^{14}$. A single window can meet at most one block since successive centers differ by at least $M^{16}-1$.

First pay for a single exceptional event **across all bases**. If two different indices $k,k'$ touch for the same base, elimination of $L$ gives

~~~math
|i'j d_k-i j'd_{k'}|\le 2MR.
\tag{9}
~~~

Take the event that some such six indices satisfy (9) with both $d$ values at least $M^{14}$. For fixed indices condition on $d_k$. The other independent uniform integer has at most $4MR+1$ possible values satisfying (9) and its range has size at least $M^{14}/2$ if it can reach $M^{14}$. This costs at most

~~~math
(32M)^6(4MR+1)\,2/M^{14}.
\tag{10}
~~~

This summable term is paid just once per $M$, **before** a union over programs. No enumeration of all real slopes $L$ is needed.

Outside this exception either $c=1$ or one index $k$ touches and $c\le1+q_k\le k/2+2$. For fixed $b,k$ the probability of a touch is at most

~~~math
M(32M)(2R+1)\,2^{-l_k}
\tag{11}
~~~

by (8) and the union over $i,j$. The schedule is independent of the fair background. Integrate (7) over schedules using (11) for each possible single $k$, and bound the no-touch case directly. In the first term of (7) the combined exponential cost, up to absolute constants, is bounded by

~~~math
2^{-k/16}\min(1,\exp(-(M-k)/8))\le 2^{-M/16}.
~~~

Here we cap a probability at one for $k>M$. The other term is smaller than $2^{-M/16}$ even without the touch penalty. The no-touch bound also suffices. Thus, off (10), summing over at most $(M+1)^2$ grid arcs and $32M$ possible indices costs at most a polynomial in $M$ times $2^{-M/16}$ per base. After the union over programs the remaining factor $2^{-\lceil\sqrt M\rceil}$ beats every polynomial.

### Effective choice and persistence

For clarity the exceptional event used at each $M$ is the union of (9) subject to the displayed index and size bounds, the truncated tests in (6), and the possible-hit tests of the long outputs. It is a finite union of cylinders in the source bits. All required schedule indices are bounded by (5) or $32M$, and the relevant prefixes, powers and rational comparisons are finite. The use of (8) in estimating probabilities requires no decision about equality of real logarithms.

Here are explicit ways to compute the tails. For the long outputs one may use $2^{40}M^{10}2^{-\lceil\sqrt M\rceil}$ after the program union by (7), (11), $R\le4M$ and $e<3$, plus (10) bounded by $2^{36}M^{-6}$. Group the first bound between consecutive squares and use geometric comparison once the successive polynomial ratios are below $3/2$. For (6), $H(P)\le [16(1+\lfloor\log_2 P\rfloor)+1]^3$ since $q_k,h_k\le k$ in use. On dyadic blocks $2^m\le M<2^{m+1}$ this is bounded by a computable cubic in $m+1$ since $P\le 2^{17(m+1)+1}$. Absorb that cubic and the log of the polynomial prefactor into half the strict exponential margin by increasing $m$ until the bound holds and the cubic grows by a factor below two thereafter. Rational bounds $\ln 2<7/10$ and $e^{-z}\le 2^{-z}$ for $z\ge0$ suffice after combining exponents.

Take a computable start beyond which the sum of these probabilities is below $1/2$. Interleave background and schedule bits in a computable order exhausting both. For a finite prefix compute the conditional **sum** of all these event probabilities from the start. Finite terms are rational by exhaustive enumeration and the unconditional tail multiplied by two to the prefix length bounds the remaining error. The parent sum is the average of its two child sums. Dovetail strict upper comparisons and choose a child with sum below $1/2$, breaking simultaneous successes to the left. This defines a computable source. Membership in any forbidden cylinder would eventually give a conditional term one, impossible. Formula (5) then computes $x$ to every precision. The procedure may be very slow. The timed decoder never runs it.

For any $r<1/16$ positive, eventually $f(M)\ge rM$ at **every** $M\ge N$. A program of length at most $rN$ finishing by $2^N$ and failing even at one such $M$ would have triggered a forbidden event. This proves the lower limit in (3), including persistent extreme. To ensure absolute normality as well, include in the moderate tests for each $M$ the bases $2\le b\le M$ at a shrinking gap, as detailed next.

**Additional finite tests for normality.** For each $2\le b\le M$, truncate at the same $P$, use grid size $G=\lceil M^{1/8}\rceil$ and forbid a positive circular grid excess above $8/G$ on these truncated samples. For all sufficiently large $M$, scaling the truncation error by $M^M$ costs less than $1/G$. Transfer to fair true samples by enlarging each end by $1/G$, then use residue classes modulo $G$ and first digits in base $b^G$. The digit cover adds at most $2/2^G\le 2/G$. This costs at most

~~~math
M(G+1)^2G\,2^{H(P)}
\exp(-2(4/G)^2\lfloor M/G\rfloor)
\tag{12}
~~~

per length, effectively summable since the exponent in magnitude is at least $2M^{5/8}$ eventually using $G\le2M^{1/8}$ and $\lfloor M/G\rfloor\ge M/(2G)$. The same dyadic comparison gives a tail. Include (12) **before** choosing the start and children. Conversely every true positive arc excess above $12/G$ would survive enlargement by $1/G$ on each side and outward rounding to this grid. Thus every fixed base has discrepancy tending to zero. This proves absolute normality and finishes (3).

The construction does not assert the full natural-order entropy law for this second point, or an intermediate limit under a polynomial clock. Its list consists of bases with exponentially many output bits. Merely prescribing a rare base of small numerical magnitude alongside the GF-686 tests would require new control on their joint selection. Indeed any base failing at length $N$ with $\log_2 b\sim\theta a(1/2)N$ for fixed $0<\theta<1$ along infinitely many lengths would contradict that natural-order law.

## 5. B2. Noncomputable, absolutely normal and cheap at all large lengths

Use the fixed windows of [A §3](../Description/README.md). For every $N\ge2$ put $d_N=2^{N^2}$ and force positions $i d_N+1$ through $i d_N+\lceil\log_2 N\rceil$ to zero for $1\le i<N$. Fill the rest with independent fair bits. Through position $P$ the number fixed is $O((1+\log P)^2)$ by summing up to $\sqrt{\log_2 P}$. The fixed algorithm outputting one followed by $d_N$ zeros puts all positive-time observations below $1/N$. It works for **every** $N>2/(1-\varepsilon)$ and every scan at that tolerance. There is no efficiency claim. This is one unbounded-time program on the entire family, with no $x$ in its code.

Density zero of altered binary positions alone would require justification for other bases. Instead apply (12) to this distribution, replacing $H(P)$ by the stated bound on fixed positions. The argument uses only domination on finite prefixes and stays summable. The union of events past $M_0$ has probability tending to zero, so almost every such point is absolutely normal. Infinitely many independent free bits make the distribution atomless, so the countably many computable points have measure zero. There are continuum many remaining points. For example take a positive-mass closed set of good sources by avoiding all the finite tests past a large start and removing cylinders about the countably many computable expansions with total mass below $1/4$. Repeatedly split positive-mass cylinders on that closed set into two disjoint positive-mass descendants by atomlessness. Distinct branches give distinct real expansions, since infinitely many positions are zero. A's full binary prefix complexity rate also holds on a probability-one intersection.

## 6. B2. Machines and scope of the comparison

* Optimal plain machines change unrestricted minima by $O(1)$ by two fixed translations. A required fixed header can shift finite costs by exactly its length. Requiring proportionate padding on every code can rescale a rate and generally destroys additive optimality. Adding a slower padded route while keeping the original routes cannot remove an available fast description. Artificial mandatory time delays can remove it.
* If translation from $V$ to $U$ adds $d$ bits and takes at most $h(T)$ steps on a $T$-step run, with $h$ nondecreasing, then $C_{x,U}^{h\circ t}\le C_{x,V}^t+d$. Include any necessary input-reading cost in that bound. A Hennie–Stearns style simulation budget is $O_V((T+1)\log_2(T+2))$ for a fixed compiled multitape machine with accessible inputs. We stipulate this efficiency for the reference simulator. None of the lower transfers needs that simulation theorem. Without a direct copy mode the simulation bound for a linear literal run only ensures adequacy, for example, if $t(N)/(N\log N)\to\infty$. Repeating the one-step output convention matters to the strict linear threshold. Primitive-recursive clocks absorb fixed primitive-recursive overheads. For a specified array add the needed transformed clocks **before** selection. For (3) one can include finitely many fixed machines in the trial union at constant multiplicative cost and use the same decoder on each with the stated overhead. This is distinct from a general same-clock invariance claim.
* The lower argument also counts conditional prefix-free words as a subset of plain strings for a fixed evaluator. Self-delimiting the length of a linear-sized payload costs $O(\log N)$ extra bits with an efficient decoder. In (3) the required length is known from $N$. For unconditional coding, ignoring $N$ in a conditional machine costs constant description overhead, while sending $N$ self-delimited costs $O(\log N)$ extra bits, subject to timing overhead. A bounded conditional cost therefore need not yield a bounded unconditional one. At an absolutely normal point any finite set of unconditional outputs eventually passes even persistent extreme at fixed tolerance. A polynomial clock in the binary input length is sublinear in $N$, so fails the output floor at the §3 point.
* Daylight–Koolen–Vitányi (0809.2965, identified in the [dispatch](../../../docs/phase96-dispatch.md)) compare compressible strings or sequences with their time-bounded incompressibility. The common idea is to evade the image of short fast descriptions while retaining a slow specification. Here the minimum ranges over **any** member of a changing arithmetic set. Even unrelated outputs must be excluded. The full slope in §3 comes from the order theorem. The intermediate slope in §4 comes from the window and interference estimates.
* In Bennett's logical-depth comparison (1988) one asks about time to reproduce a fixed object near its shortest description, with a significance allowance. Here the budget $rN$ can exceed the shortest length by a linear amount, and the output may vary. Antunes–Fortnow–van Melkebeek–Vinodchandran (2006) compare resource-bounded and unrestricted description lengths in computational depth. The gap here is between **two minima** whose minimizers can differ. It is not a definition of the depth of the digits of $x$.
* In the distinguishing-complexity setting of Sipser and Buhrman–Fortnow–Laplante (2002 for the latter work), a program singles out an object by its acceptance behavior on proposed inputs. Here it must print a full base. It need neither recognize the other winners nor verify membership. Resource-bounded randomness typically tests a sequence against feasible strategies. These theorems test the cost of producing an exceptional representation, and give no martingale characterization or separation of standard language complexity classes.

These are conceptual comparisons with the works named in the assignment. Primary texts and priority were not checked here. The counting and depth ideas are background. The results above concern this arithmetic search problem. Cross-model review is not independent human peer review.

## 7. Finite Lean 4 interface for H

Proposed types and exact obligations follow. Use one-based trials and MSB-first words. Here `bits` is canonical on positives with `bits 0 = []`, `val` is binary evaluation with `val [] = 0`, and `Nat.log2` is used only on positives in bit bounds. `parse` implements the first-zero cut of §2 including the leading-one check on the next field. Let `out N p` be a natural, zero on any invalid or unfinished run. A raw one is also handled defensively.

~~~lean
abbrev Word := List Bool
-- bits : Nat → Word
-- val : Word → Nat
-- parse : Word → Option (Nat × Word)
-- out : Nat → Word → Nat

def code (N : Nat) (p : Word) : Word :=
  List.replicate (bits N).length true ++ [false] ++ bits N ++ p

def deadline (N : Nat) (p : Word) : Nat := 2 * val (code N p)

def raw (out : Nat → Word → Nat) (j : Nat) : Nat :=
  if j = 0 ∨ j % 2 = 1 then 0 else
    match parse (bits (j / 2)) with
    | none => 0
    | some (N, p) => out N p
~~~

For any `a : Nat → Nat` define `pref a 0 = []` and `pref a (n+1) = pref a n ++ [emit a (n+1)]` by recursion on the prefix. For `S = pref a n`, `gap S` searches `2,...,S.length+2` for the first absent value. Define `emit a (n+1)` by the fresh-or-gap step on `S` and `a (n+1)`, with `emit a 0 = 0`. The following are proposition targets, with free variables universally quantified at the types above, `N M j i b h J : Nat`, `p q z : Word` and `S : List Nat`.

~~~lean
-- canonical and slot laws
0 < N → (bits N).length = Nat.log2 N + 1
0 < N → val (bits N) = N
0 < N → bits (val (code N p)) = code N p
0 < N → parse (code N p) = some (N, p)
parse z = some (N, p) ↔ 0 < N ∧ z = code N p
0 < N → 0 < M → deadline N p = deadline M q → N = M ∧ p = q
0 < N → (code N p).length = p.length + 2 * Nat.log2 N + 3
0 < N → 0 < deadline N p ∧ deadline N p % 2 = 0
0 < N → deadline N p < 2 ^ (p.length + 2 * Nat.log2 N + 4)
0 < N → raw out (deadline N p) = out N p
raw out (2*h+1) = 0
parse (bits h) = none → raw out (2*h) = 0

-- replacement and coverage
2 ≤ gap S ∧ gap S ≤ S.length + 2 ∧ gap S ∉ S
2 ≤ b → b < gap S → b ∈ S
(pref a j).length = j ∧ (pref a j).Nodup
b ∈ pref a j ↔ ∃ i, 0 < i ∧ i ≤ j ∧ emit a i = b
0 < j → 2 ≤ emit a j
0 < i → 0 < j → emit a i = emit a j → i = j
a (j+1) < 2 → emit a (j+1) = gap (pref a j)
a (j+1) ∈ pref a j → emit a (j+1) = gap (pref a j)
2 ≤ a (j+1) → a (j+1) ∉ pref a j → emit a (j+1) = a (j+1)
2 ≤ a (j+1) → a (j+1) ∈ pref a (j+1)
2 ≤ b → b ∈ pref (raw out) (2*b-3)
0 < N → out N p = b → 2 ≤ b →
  ∃ i, 0 < i ∧ i ≤ deadline N p ∧ emit (raw out) i = b
~~~

Finally for `Fails : Nat → Prop` take the following finite transfer. The premise on `J` is implied by firstness, or use the exhibited trial directly. No selection of a least element from an empty set is needed.

~~~lean
0 < N → 2 ≤ out N p → Fails (out N p) →
  (∀ i, 0 < i → Fails (emit (raw out) i) → J ≤ i) →
  J < 2 ^ (p.length + 2 * Nat.log2 N + 4)
~~~

These are specifications for H. Bounded machine semantics, primitive-recursive coding, selection, rate limits and analytic estimates remain paper arguments here. No Lean verification or benchmark change is claimed.

## 8. Finite certificate

One persistent test illustrates the union over earlier programs. In the toy trace on input five a program returns four. At $x=1/6$ the base-four star discrepancies at lengths five, six and seven are $7/15$, $1/2$ and $11/21$. The middle value passes at equality. At input seven the only valid trace returns two, with discrepancy $1/3$. Testing only that last input would miss the earlier output's later failure.

Run [verify.py](verify.py) as `python -I -B verify.py` and `python -I -B -O verify.py` in an isolated directory and compare stdout to [expected.txt](expected.txt), requiring zero exit status and empty stderr. It exhausts the prescribed slot rectangle, checks finite simulation traces and repaired prefixes, and exercises truncation, forced digits, possible-hit counts and the interference estimate on small examples. Deliberate corruptions must be rejected. These finite checks do not establish any asymptotic theorem or compute unrestricted minima.
