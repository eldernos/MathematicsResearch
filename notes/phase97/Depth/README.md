# Paying for the missing bits of a failing base

**Phase 97 B · Paper proof.** More computation can save a linear number of program bits even when both clocks can copy **every** allowed output. With a linear output cap one computable absolutely normal real has the full rate at one primitive-recursive clock and bounded cost at another. With a polynomial cap one can prescribe a whole nonincreasing computable sequence of rates on one such real. In a different construction, even a fixed linear cap and a single easy answer at every horizon are compatible with binary prefix complexity of rate one.

## 1. Model and the endpoint on the old point

Use [GF-694 §§1–3](../../phase96/Description/README.md) and the exact machine of [GF-695/696 §§1, 6](../../phase96/Resources/README.md). At integer base $b\ge2$ take $y_i=\{b^ix\}$ for $0\le i<M$, terminating expansions, half-open intervals. Star discrepancy takes the supremum absolute difference of sample fraction and length over initial intervals, extreme over all intervals. Extreme equivalently takes the supremum **positive** excess on circular arcs by complementation. Failure is strict excess over $\epsilon$, with equality passing, at $M=N$ or at some $M\ge N$ in that same base for persistence. Instantaneous star implies all four failures and all imply persistent extreme.

~~~math
a=a(\epsilon)=I(\epsilon)/\ln 2,\qquad
I(\epsilon)=\inf_{0<p<1-\epsilon}D(p+\epsilon\Vert p),
\quad D(q\Vert p)=q\ln(q/p)+(1-q)\ln((1-q)/(1-p)).
~~~

For $N\ge1$ in binary, $C_x^t(N,\epsilon;B)$ minimizes the length of a plain program halting by step $t(N)$ with exactly one canonical binary failing base of at most $B(N)$ bits. An empty minimum is infinite. Drop a bound to remove it. Programs can vary with $N$. Charge every bit, including headers, and all time, including at most one output bit per step. No advice, oracle, retained state or abbreviated output. Prefix 0 copies an $L$-bit literal in $L+2$ steps or less at cost $L+1$. Prefix 1 allows constant-overhead compilation of fixed multitape machines with $O((T+1)\log(T+2))$ simulation time in the stated model.

**Endpoint.** On the single computable transcendental point of GF-695 §3, for every rational $0<\epsilon<1$ and rational $c>a$, set $B(N)=\lceil cN\rceil$. For each primitive-recursive (PR) clock eventually at least $B+2$ the rate $C_x^t/N$ is $a$ for all four scans. Yet one program depending on the point and fixed parameters has bounded cost and meets the cap eventually for all four. A total computable clock for it eventually **exceeds every PR clock**.

Indeed, the uncapped lower bound persists. The first instantaneous star winner has bit length $(a+o(1))N$ by natural order, so its literal fits. To compute a winner, loop from 2 through $2^{B(N)}-1$. Refine the point's rational enclosures to decide floors and sort the observations. Irrationality excludes integer boundaries and ties, since different powers have nonzero integer difference. For sorted $z_1,\ldots,z_N$ compare both $j/N-z_j$ and $z_j-(j-1)/N$ to the rational tolerance. These jumps are irrational, so all comparisons halt. Return the first strict hit. Return 2 on exhaustion, declaring the input inactive when even 2 exceeds the cap. This gives totality without knowing any onset and claims success only eventually. One can compute a sufficient onset here by GF-695 §3 with rational slack inside $c-a$, adding a supplied onset for copy time if needed. An eventual clock promise alone supplies no uniform onset. Take the running maximum of actual search times and $B+2$. If even the search time were below a fixed PR clock infinitely often, the lower bound at that clock would fail.

The quantifier over PR clocks prevents this point from proving the next result. In particular, inserting a PR algorithm for these digits into a decoder would require a new premise, excluded by [GF-686 §6](../../phase95/Order/Effective/README.md).

## 2. Finite exclusions and a linear cap at two PR clocks

We give the selection details since the speed of the slow decoder matters. All claims below about making a choice apply to a newly selected point.

**Finite scan estimates.** Write $n_i=\lfloor\log_2 b^i\rfloor$, $s=\lceil\log_2(M+1)\rceil+4$. For an extreme test replace $x$ separately at observation $i$ by its binary truncation through $n_i+s$ places, giving $\widehat y_i$ within $\rho=2^{1-s}$ on the circle. Use the cylinder
$\widehat D_M>\epsilon-2\rho$. Moving points by at most $\rho$ changes extreme by at most $2\rho$, by enlarging a witnessing arc at each end in both directions (an arc enlarged to the whole circle gives the trivial bound). Thus the cylinder covers true failure and implies true discrepancy above $\epsilon-4\rho$. This works even for the binary sum of a noncanonical source, using its own partial sums. All finite rational tests here can sort with ties, taking the maximum of each kind of jump in §1 and their sum for extreme.

For fair binary digits and any $d<a$ positive, the union of these cylinders over at most $\mathrm{poly}(M)2^{dM}$ predetermined bases has exponentially small probability. Choose a fixed gap $e<\epsilon$ with $I(e)>d\ln2$. Round arcs outward on a fixed fine grid and cover by intersecting first-digit cells, losing at most two mesh widths and $2/b$. For all sufficiently large bases this leaves gap $e$. For each arc the covered count is binomial by independent uniform base digits, so Chernoff gives at most $\exp(-MI(e))$, with impossible thresholds discarded. For the finitely many smaller bases split indices modulo a fixed $l$ with $2^l$ above the cutoff. A failing class uses first digits in base $b^l$ from a uniform start and has size at least $\lfloor M/l\rfloor$. Pay this finite union once. This is the [GF-684](../../phase95/Index/README.md) obstruction for a short predetermined catalogue in the Lebesgue case. At length $M$ include **all** earlier inputs $1\le N\le M$ for persistence. A catalogue does not evade counting by being costly to generate.

For a robust star upper test fix rational $s_0>a$ and rational $1<\lambda<2^{s_0}$ with $\ln\lambda>I(\epsilon)$. Choose rational $\epsilon<e_1<e_2<1$ with $I(e_2)<\ln\lambda$. Take the shell $H=\lceil\lambda^M\rceil$, $H\le b<2H$. At common precision $P=M(\ell(2H)+1)+M^2+20$, with $\ell$ binary bit length, scaled error is below $\delta=2^{-M^2}$. Forbid either any truncated observation within $2\delta$ of the cut or absence of a truncated star hit at $e_1$. The cut costs at most $6MH\delta$ under fair digits, by uniform true samples. Off it, ordinary distances are below $\delta$, hence each sorted coordinate moves by at most $\delta$. For large $M$ absence implies true passage throughout at $e_2$. [GF-664, A pair of finite tests, steps 1–4](../../phase93/Effective/Selection.md) bounds this by $C M^3(u/\lambda)^M$ for some $u<\lambda$, with effective constants and onset. Avoidance gives a true hit at $\epsilon$ by sorting the truncations alone. The shell eventually fits any cap of slope greater than $s_0$.

Both estimates survive a density multiplier $2^{o(M)}$ on the digits actually read. For normality on fair digits one may also require the extreme cylinders at each fixed rational gap for $2\le b\le M$.

**A bounded selection procedure.** Take a finite number of tests per $M$ (or polynomially many), with known exact rational cylinder probabilities. Keep a test only when its probability is at most
$2^{-4\lfloor\sqrt M\rfloor}$, starting at a fixed large $M_0$. An exponentially small test is therefore kept eventually. A nested family indexed by a program cutoff $0\le h\le AM$ can instead keep just its largest qualifying member, skipping if none qualifies. Here and below $A$ is a fixed integer greater than $a+1$. The filter uses no convergence modulus.

For independent fair digits choose each next bit minimizing the **finite** sum of conditional probabilities through a cutoff $V$, breaking ties left. Start with total sum below $1/8$ by grouping $j^2\le M<(j+1)^2$. For bit number $n$ choose $V$ so the unconditional omitted sum times $2^n$ is below $2^{-n-4}$. One can take $V=O((n+1)^2)$ with a sufficiently large fixed multiplier, by the same grouping and geometric comparison. The finite minimum is at most the parent finite average, so the full sum increases by at most the stated error. It stays below one, precluding every kept cylinder. If tests on polynomially many digits use PR bounded computations then computing the first $n$ choices is PR by bounded enumeration. In particular there is no unbounded wait for a strict comparison of two computable reals.

**Linear-cap separation.** For each fixed rational pair of §1 and any given PR $t\ge B+2$ there is a computable absolutely normal $x$ and a PR $T\ge t$ with rates $a$ and zero respectively, the second with a fixed program. In the preceding fair construction use the robust star test with $s_0<c$, and for normality use gaps $1/j$, $2\le j\le M$ separately. Also use the nested extreme union at the target tolerance for outputs of all programs through $h$ on all $N\le M$ within $t(N)$ and $B(N)$. Every cutoff $\lfloor dM\rfloor$ for fixed $0<d<a$ qualifies eventually by the finite scan estimates. Thus no short program succeeds even persistently. For the literal upper with **tight** slope include additional star tests for rational triples $(\lambda,e_1,e_2)$ as above with $\lambda<2^c$, one new candidate per length and all preceding ones. Enumerate rational data by height with $1<\lambda<2^c$ and $\epsilon<e_1<e_2<1$, testing $\lambda<2^c$ by integer powers. One may scan just one candidate tuple per length, retaining all previous valid tuples. The filter never has to decide an entropy comparison. Every strictly suitable triple qualifies eventually. The resulting literals approach slope $a$ from above. One fixed good triple suffices for the slow decoder. Compute the $P$ selected bits by the bounded procedure, sort throughout the shell and return a truncated hit or 2 on failure or cap overflow. Its loops and bit costs have PR bounds, also after compilation, giving $T$ by taking the maximum with $t$. In particular $t=2^N+B+2$ works. No effective two-sided onset is needed for the filter.

For this explicit $t$ one may take $T(N)=2^{N^9}+B(N)+2$ for the rate claim and eventual fixed-program success. Indeed $P=O(N^2)$ for the fixed decoder shell, so the bit selection only needs lengths $M=O(N^4)$. Each event at such $M$ reads $O(M^2)$ digits. Enumerate all fair prefixes at the maximum required precision, with exact counts over a common power-of-two denominator. Each prefix needs at most $2^{O(M)}$ work for the simulations, shell loops and tests (including binary powers, sorting and the polynomially many bounded-height rational tuples). Even recomputing for each bit takes $2^{O(N^8)}$ time including compilation. This comparison is eventual, so no small-input timing promise is used.

**Strengthening the stride point.** In the joint selection of GF-696 §4 one can impose full rate at $2^N$ under every fixed polynomial cap eventually admitting a supercritical linear literal budget, while retaining its uncapped $1/16$ limit at $1/2$. Indeed, at $M$ include the preceding nested lower tests for $2^N$ on all $N\le M$ with output at most $M^j$, for every fixed positive integer $j$, and the rational star tests. For each fixed $j$ the required prefix has polynomial size, and the GF-696 forced positions through $P$ are at most $O((1+\log P)^3)$ uniformly in the schedule. Condition on that schedule and apply the density comparison. Use only the first $M$ rows at $M$ and the same probability filter in the independent source bits. One may enumerate all rational tolerances and integer cutoff multipliers too. The tests are finite cylinders by GF-696 (5). Make the added tail smaller than $1/8$, the original tail smaller than $1/8$, and perform its conditional-sum selection on the combined list with threshold $1/2$. The old proof and decoder survive verbatim since the original exclusions and forcing survive. This works also alongside any further A exclusions with effectively summable tails on that source, by increasing starts. It does not identify a previously selected point or require the new A estimates. In particular the uncapped intermediate savings need genuinely longer outputs on this refinement. The same additional tests can use any jointly total computable array of clocks with polynomial caps, including all PR clocks by syntax enumeration. This last selection has no PR speed guarantee.

## 3. One polynomial cap and a prescribed hierarchy

**Theorem.** Fix rational $0<\epsilon<1$, integer $A>a+1$, and put

~~~math
B(N)=(A+4)N^{32},\qquad
t_1(N)=2^N+B(N)+2,\qquad t_{i+1}(N)=2^{t_i(N)}.
~~~

For every uniformly computable nonincreasing sequence $a\ge r_1\ge r_2\ge\cdots\ge0$ there is **one computable absolutely normal real** $x$ such that, for every fixed $i\ge1$ and each of the four scans,

~~~math
\lim_{N\to\infty} C_x^{t_i}(N,\epsilon;B)/N=r_i .
~~~

All clocks are individually PR and can copy every allowed literal. This includes every computable triple in the interval at the displayed first three budgets, by constant continuation. A declared zero from a specified row onward permits bounded cost there. The point depends on the sequence and tolerance. We make no assertion about arbitrary closer clock budgets or simultaneous prescription across tolerances.

Here is the idea. At **each** length $k$ give the winner a large binary shift and a short variable factor. Make its first digits after multiplication have a biased empirical distribution at entropy cost $(a+o(1))k$. A competing base usually sees nearly uniform samples. When it can detect the bias, its frequencies identify the variable factor up to polynomially many choices. Pay once per such factor, then erase that entire bias by the entropy bound. At stage $i$ leave about $r_i k$ bits of the factor unknown. Only after protecting the lower bound at that clock do we compute another portion of the factor. We prove the estimates for arbitrary previously fixed portions, so the later programs may actually exploit the earlier construction.

### 3.1. A finite product construction

For each $k\ge2$ choose an integer $D_k\in[k^{32},2k^{32}]$ so all centers $Q_{kj}=jD_k$, $1\le j<k$, differ from centers at any earlier $l$ by more than $k^8$. Take the first admissible choice. Fewer than $k^3$ pairs each exclude at most $2k^8+1$ integers. Centers in the same row are separated by at least $k^{32}$. After each center reserve the next $W_k=k^4$ binary positions. The windows are disjoint, with gaps tending to infinity. Choose

~~~math
v_k=2^{Ak}+u_k,\quad 0\le u_k<2^{Ak},\qquad b_k=2^{D_k}v_k .
~~~

The output has exactly $D_k+Ak+1\le B(k)$ bits. Its observation $j>0$ is the fractional part of $f$ times the binary tail after $Q_{kj}$, where $f=v_k^j$.

Here are exact choices for the bias. Among $p=m/k$, $0<p<1-\epsilon$, set $h=\lfloor k(p+\epsilon)\rfloor+1$, $q=h/(k-1)$, retaining only $0<h<k-1$. Minimize $D(q\Vert p)$, breaking ties by smaller $p$. Compare rational products after multiplying the logarithms by $k-1$ and exponentiating. This minimum tends to $I(\epsilon)$ by rounding an interior minimizer and monotonicity in $q>p$. The selected $p,1-p,q,1-q$ stay bounded away from zero eventually. Indeed the left endpoint has infinite limiting cost, the right endpoint has cost strictly above the interior minimum by strict convexity and the interior minimum of [GF-663 §2](../../phase93/Frontier/README.md).

Given $v_k$, draw a uniform subset of $h$ of the $k-1$ windows. Independently conditional on the subset choose each window uniformly among $W_k$-bit words with dyadic left endpoint $z$ satisfying

~~~math
\{fz\}\in [1/k,p-1/k)\quad\text{on the subset},\qquad
\{fz\}\in [p+1/k,1-1/k)\quad\text{otherwise}.
~~~

If the minimization is empty, a target interval empty, or $2^{(Ak+1)k-W_k}\ge1/k$, use unrestricted fair words for that row. Also fall back to fair words if any required set is empty. These exceptions vanish uniformly. In fact the fair fractions of the two word sets are $p+O(1/k)$ and $1-p+O(1/k)$ since the scaled cell width is at most $2^{(Ak+1)k-W_k}$ and $f$ is integral. For large $k$ the margins force the required memberships for **all** continuations. The subset alone gives star excess $h/k-p>\epsilon$ at length $k$, regardless of time zero.

The fair-density multiplier of this entire row of windows, for any fixed factor, is bounded by

~~~math
\binom{k-1}{h}^{-1}
(p-O(1/k))^{-h}(1-p-O(1/k))^{-(k-1-h)}
\le 2^{(a+o(1))k}.
\tag{1}
~~~

The subset is determined by the words. For the last inequality the binomial mass at its mean $h$ for parameter $q$ is maximal and at least $1/k$. The estimate also bounds any marginal. In particular the density through the first $P$ bits relative to fair bits is at most $2^{O(1+P^{1/16})}$ by summing $O(k)$ over $k\le P^{1/32}$. Unreserved positions are independent fair bits. Different rows, including their variable factors, are independent. In what follows any fixed finite number of whole rows and fair bits may already be specified, costing a constant in this prefix estimate.

### 3.2. Competing outputs with unknown suffixes

Suppose for each remaining row any initial bits of $u_k$ have been fixed and the last $l_k$ bits are independent uniform, with $l_k/k\to r\in(0,a]$. Under this product law, **any** predetermined set of at most $\mathrm{poly}(M)2^{dM}$ bases of bit length at most $B(M)$, $0<d<r$, has exponentially small probability of hitting even one §2 extreme cylinder at length $M$. The set can depend on all the fixed data. The assertion concerns probabilities over the remaining factors and digits, with no restriction on how the set was calculated.

For $\log_2 b<M^8$ the cylinder reads at most $M^9+s$ places. The prefix estimate costs $2^{o(M)}$, so §2 applies to the entire short part. In particular the normality tests for fixed gaps are also exponentially small regardless of $r$.

For a longer base fix the observation blocks $(n_i-s,n_i+s]$, $1\le i<M$. If one meets a reserved window, extend it to include that whole window. Otherwise leave it alone. For large $M$ these blocks are disjoint and ordered, and no block meets two windows. Indeed an intersected center is at most $M B(M)+s$, so $k=O_A(M^{33/32})$ and $W_k=O_A(M^{33/8})=o(M^8)$. Also $2k^{33}+k^4\ge M^8-s$, so every such $k$ tends uniformly to infinity. The gaps between windows of indices $k,k'$ are at least $\max(k,k')^8-2\max(k,k')^4$ and eventually exceed $2s$ here. The first block is past all finitely fixed coordinates. Time zero is charged as an automatic hit.

Fix a large **constant** Fourier cutoff $J$ to be justified below. Mark a row $k$ if at any meeting of block $i$ and window $j$ there are integers $1\le |h|,|h'|\le J$ with

~~~math
\left|h b^i 2^{-Q_{kj}}+h'v_k^j\right|\le M .
\tag{2}
~~~

For each fixed meeting and pair of coefficients there are at most $2M+1$ possible integer factors, since $v^j$ is strictly increasing with integer increments. Thus for this fixed base the marks are independent across rows, each of probability at most $\mathrm{poly}_J(M)2^{-l_k}$. They do not involve the subset or the sampled words. There are at most $M$ candidate rows.

Condition on all the relevant factors. Temporarily replace all windows of marked rows by independent fair bits. Condition also on the subsets of unmarked rows. Then the successive blocks give a conditional hit probability at most $|E|+\eta$ for each arc $E$ in any fixed finite grid and any prescribed small $\eta>0$, once $J$ and then $M$ are sufficiently large. Here we count a hit of $\widehat y_i$ and condition on the prefix before the extended block. We give details to account for conditioning, dyadic truncations and near coincidences.

* With fair bits throughout the block, integrate over the whole parent cell starting after $n_i-s$ digits. Scaling by $b^i$ gives length at least $2^s$. Replacing a continuous point by the sample truncation costs enlargement by $\rho$ at each end, and incomplete periods cost at most $2^{-s}$.
* With one unmarked window write $Q=Q_{kj}$ and $m=\min(n_i-s,Q)$. In the fair parent cell through $m$ bits, the conditioned word requirement is exactly a restriction on the subcells through $Q+W_k$. Its probability is $p+o(1)$ or $1-p+o(1)$ uniformly by §3.1. For a continuous point $z'$ of the parent the joint event is contained in a rectangle on the torus for
  $(b^i z',2^Q f z')$ modulo one. Enlarge $E$ by $\rho$ at both ends and the target interval by $f2^{-W_k}$ at both ends. This containment holds cell by cell even when the two cuts occur in reverse order. The fair continuous calculation gives the correct finite-block upper bound because the two truncated tests use only those subcell bits.
* The rectangle probability is at most its area plus arbitrarily small fixed error uniformly in the endpoints. To see this, majorize each circle interval by a continuous ramp with a small fixed outer width, convolve with a Fejér kernel of degree $J$, and add the uniform approximation error. The ramps are uniformly bounded and equicontinuous, so one $J$ works (split the kernel integral at a fixed small distance and use its vanishing tail). The product majorant has mean within the desired slack and bounded coefficient sum for this fixed $J$. For nonzero frequency $F$ the normalized cell integral has modulus at most $1/(|F|2^{-m})$ by integrating the exponential. With both coefficients nonzero the scaled frequency exceeds $M2^{Q-m}\ge M$ by (2) being false. With only the first it is at least $2^s$, and with only the second it is at least $f$. Dividing by the word probability, bounded away from zero, proves the conditional bound. No Fourier comparison is needed in the algorithm.

Earlier truncated decisions are measurable before the next block. Thus on the modified law iterated conditional exponential moments cost at most the binomial bound with parameter $|E|+\eta$ for the last $M-1$ observations. Round a witnessing arc out on a sufficiently fine fixed grid and subtract the one automatic hit. For **any** $a'<a$ positive, choose $e<\epsilon$ with $I(e)>a'\ln2$, then the mesh and $\eta$ so that after rounding, $2\rho$, and the automatic hit the gap over this parameter is still at least $e$ eventually. Impossible arcs can be dropped. The cylinder probability is at most $2^{-a'M}$ eventually, absorbing the fixed grid by strict slack. The bound was uniform in the subsets, so average over them.

Let $S$ be the **sum of the row indices** of all marks. Returning to the original law costs at most $2^{(a+\xi)S}$ by (1) for any fixed $\xi>0$ eventually. Do this before conditioning on any marked subset. For a specified mark set its probability is at most $2^{-(r-\xi)S}$ for large $M$, absorbing polynomial factors since every touched $k$ grows at least as a positive power of $M$. The total contribution for that set is at most

~~~math
2^{-(r-\xi)S}\min(1,2^{-a'M+(a+\xi)S})
\le 2^{-\xi S}\,2^{-(r-2\xi)a'M/(a+\xi)} .
\tag{3}
~~~

Indeed the worst remaining exponent occurs at $S=a'M/(a+\xi)$ for $0<2\xi<r$. Sum $2^{-\xi S}$ over subsets using $\prod_{k\ge2}(1+2^{-\xi k})<\infty$. Taking $a'$ close to $a$ and $\xi$ small beats $d$, proving the claim by a union bound. This pays for reuse even of several earlier or later winners. Merely paying for one marked row while erasing all the others would lose (3).

### 3.3. Protecting one clock before revealing more bits

For $i,k\ge1$ take integers $Ak\ge l_{1k}\ge l_{2k}\ge\cdots\ge0$ with $l_{ik}/k\to r_i$ for each fixed $i$, computable in polynomial time in $k$ for fixed $i$. Run rational approximation streams for rows $1,\ldots,i$ for $k$ steps each, using the latest completed approximation or $A$, clamp to $[0,A]$, take their minimum and multiply by $k$ rounding down. The finite minimum converges to $r_i$. For a declared zero tail use exact zeros there. This uses no time bound for obtaining a prescribed accuracy.

Begin with the high $Ak-l_{1k}$ bits of $u_k$ zero and the remaining bits fair. Take the row laws of §3.1. For convenience row 1 is empty. Enumerate the unreserved bits by increasing position. Stage $i$ starts with rows $k<i$ and the first $i-1$ unreserved bits completely fixed. Each $k\ge i$ has exactly $l_{ik}$ independent fair bits remaining in its factor, followed conditionally by its random windows. We specify the stage as a rule for an infinite sequence of choices, with a finite algorithm for any requested initial segment.

At length $M$ use all outputs within $B(N)$ of programs through $h$ on $1\le N\le M$ within $t_i(N)$ steps. One may enlarge the simulation budget to $t_i(N)^N$, which we do for stability. The union of their §2 extreme cylinders is a finite event. At stage 1 also use the $2\le b\le M$ normality tests separately for gaps $1/j$, $2\le j\le M$. Compute all probabilities under the **start of stage** law. Keep only the largest qualifying $0\le h\le AM$ if any, and each qualifying normality event. Here qualification means probability at most

~~~math
2^{-i-12-4\lfloor\sqrt M\rfloor}/(M+1).
~~~

Freeze these events, including their cutoffs. For every fixed $0<d<r_i$, $h=\lfloor dM\rfloor$ qualifies eventually by §3.2 since the image has at most $M2^{h+1}$ elements. Normality events qualify eventually for each fixed $j$ by the prefix bound. At a zero rate no lower test needs to qualify.

At stage $i$ give **all** kept events, including old ones, weight
$w_i(M)=2^{\lfloor\sqrt M/2^i\rfloor}$. New weighted expectation totals at most $2^{-i-6}$ by grouping between squares. Decreasing the weight from the previous stage cannot increase old expectation. In successive steps $k=i,i+1,\ldots$ do the following.

1. At $k=i$ fix all of row $i$ and unreserved bit $i$. At $k>i$ fix the next $l_{ik}-l_{i+1,k}$ factor bits only. Use only positive-probability alternatives. These choices concern independent coordinates across steps. The law on a row after a partial choice retains its uniform suffix and its original conditional distribution of windows.
2. Among these alternatives minimize the current conditional weighted sum through length $V$ over **all** retained stages. Break ties by lexicographic bit order. The finite minimum is bounded by its parent average. The omitted conditional tail can be made at most $2^{-i-k-6}$ uniformly, with $V$ polynomial in $k$ for fixed $i$, as follows.

The start-of-stage weighted expectation is below one by induction. After the first step this fact alone would give no rate of decay at the same weight. Instead, for old events use the previous **larger** weight, whose expectation was below one at the end of that stage. Beyond $V$ the weight ratio is at most $2^{-\lfloor\sqrt V/2^i\rfloor}$. New events meet the same tail bound by applying their qualification estimate at weight $2^{\lfloor\sqrt M\rfloor}$ first. The total tail is therefore at most twice the displayed bound before conditioning. The probability of the choices through this step, relative to the stage start, is at least $2^{-P(k)}$ with $P(k)=10(A+1)(k+1)^6$. Indeed the factor bits cost at most $\sum_{j\le k}Aj$, one complete row costs at most $k+k^5$ additional bits in negative log probability by its subset and word counts, and one fair bit costs one. Thus take $V=4^i(P(k)+i+k+10)^2$.

Each increase is bounded by the omitted tail. The sum of the new budgets and step errors over all stages is below $1/4$. At the end of each infinite stage, the expectation bound passes to the new product law since each finite subcollection of events depends on only finitely many rows and fair bits whose partial specifications eventually stabilize. Then take the supremum over finite subcollections. This justifies the induction. The remaining random coordinates are assigned their product law after fixing the chosen values. There is no conditioning on the event that the selection algorithm made those choices. At the limit over stages each such coordinate is fully fixed. No retained event can occur, since it would eventually have conditional probability one and weight at least one. In particular the resulting number is absolutely normal by the retained normality events, so there is no ambiguity of binary expansion. For any $d<r_i$ positive and all large $N$, a successful program of length at most $dN$ at any $M\ge N$ would be covered by the retained cutoff at **that $M$**. This proves the lower limits.

### 3.4. Computability and the actual decoder budgets

A request through step $k$ at stage $i$ runs just those finitely many steps from $i$ through $k$. Events through $V$ need at most $V B(V)+s+1$ binary positions (using $s$ at $V$), and polynomially many rows and bits in $k$ for fixed $i$, even after including whole intersected windows and their rows. The first $k$ unreserved positions can also be found in polynomial time by the center search, since reserved positions through $P$ total $O(1+P^{6/32})$. Compute earlier stage data as needed **by recursion on the smaller stage index**. Recompute frozen event cutoffs from their own stage starts, never from the partially fixed current law. Thus the recursion is finite. To compute digits, go far enough to complete their rows and unreserved bits, a finite index computable from the positions.

Here are explicit growth comparisons. Write $E_1(z)=2^z$, $E_{i+1}(z)=2^{E_i(z)}$. For each fixed $i$ the work through step $k$ is bounded by $E_i(\mathrm{poly}_i(k))$ for large $k$.

* For polynomially bounded arguments all row parameters, bit widths, programs being enumerated and finite source assignments have polynomial description length. Enumerate at most singly exponentially many of them. Exact row probabilities use polynomial-bit counts, obtainable even by enumerating all window words. Each full assignment probability has polynomial bit length. Adding exponentially many fractions by products of denominators takes at most singly exponential bit length and work with school arithmetic. Only polynomially many tests and conditional steps are nested for fixed $i$ apart from these finite enumerations. The weights also have polynomial bit length.
* A simulation through $t_j(N)^N$ for $j\le i$, $N$ polynomial in $k$, including counting steps, may use polynomial overhead in this budget, still within $E_i(\mathrm{poly}_i(k))$. Discard overlong outputs. All subsequent powers and comparisons of allowed outputs have polynomial bit length. Calls for earlier-stage data use polynomial arguments for fixed $i$ and satisfy the smaller-height induction bound. Even singly exponentially many such calls and products of these time bounds are absorbed by increasing the polynomial. This proves the comparison from the empty initial data upward.

The decoder at $t_i$ on input $N>i$ reconstructs the high bits of $u_N$ using steps through $N$ of stages **strictly before** $i$ (for $i=1$ they are zeros). Append the program's $l_{iN}$ raw bits as the remaining suffix, keeping leading zeros. Compute $D_N$, print $v_N$ followed by $D_N$ zeros. No later selection or digit computation is used. The first decoder takes polynomial time in $N$. For $i>1$ the cost before compilation is at most $E_{i-1}(\mathrm{poly}_i(N))$, hence fits $t_i$ eventually even with polynomial simulation overhead. The factor actually selected gives a success by §3.1 at cost $l_{iN}+O_i(1)$. The existence of this payload suffices. We have no clocked algorithm for selecting it for free. This proves the upper limits and the theorem. As usual the onsets here may depend on row, sequence, tolerance and slack. The filter and truncated streams do not promise a uniform rate modulus.

### 3.5. Constraints and failed shortcuts

* More time or more output capacity weakly decreases the minimum. Eventually ordered budgets force ordered rates. A necessary output condition is $\min(t,B)\ge\ell(F)$ for that scan. A literal of the first instantaneous star failure gives an upper bound $\ell(F_*)+1$ when it fits with copy time. A gap between budgets that only changes feasibility is different from §3.
* If translation from another machine adds $d$ bits and takes at most $h(T,N)$ steps on a $T$-step run, monotone in $T$, the same cap gives $C_U^{h(t,N)}\le C_V^t+d$. A reverse simulation gives the reverse comparison at its transformed clock. In §3 fixed polynomial overheads are absorbed in the enlarged lower simulations and upper slack for each row, for machines with efficient translations in both directions. Require a direct copy branch or adequate simulated copy time for the literal claim. Fixed headers shift lengths by constants, self-delimiting a linear payload costs $O(\log N)$ more, and proportional mandatory padding can change rates. Plain optimality alone gives no equal-clock invariance.
* A PR decoder for a whole short catalogue is already counted on the GF-695 point. On fair digits even an uncomputable predetermined catalogue below the entropy rate misses eventually almost surely, by §2 and summation. A polynomial-sized range of possible **binary shifts alone** can be indexed in $O(\log N)$ bits and searched nonuniformly by literal indices if the map is fast. Merely slowing down generation of one such shift cannot hide a linear number of bits. The factors in §3 supply the missing choices. The large gaps separate digit windows, while the actual output scales need not be disjoint.
* A single total computable clock eventually dominating all specified clocks inherits an upper bound by their infimum of rates. If it can also reconstruct the full selected factors then cost is bounded. The diagonal construction does not make one point resistant to its own unrestricted algorithm. The first unproved strengthening here is a prescribed **interior** slope under a common linear cap, where the separated polynomial windows of §3 no longer fit.

## 4. Relative digit information

### 4.1. Rate one and a single cheap answer, even with a linear cap

Fix rational $0<\epsilon<1$ and choose an integer $h\ge1$ with $1-2^{-h}>\epsilon$. For every power of two $d\ge1$ force zero in positions

~~~math
jd+1,\ldots,jd+h,\qquad 0\le j<d.
~~~

Keep the union on overlaps, filling all other digits by independent fair bits. For each $N$ choose the least such $d\ge N$ and print $2^d$. At all $0\le j<N$ the sample is below $2^{-h}$, since even after the forced window there are further zeros. This includes time zero and $N=1$. Thus the **same** program succeeds at **every** horizon on the whole support, with output $d+1\le2N$, in polynomial time in $N$. It can even supply the fixed interval and a positive rational margin smaller than $1-2^{-h}-\epsilon$. A separate checker using digit access can verify the designated positions and one further zero after each window to rule out the all-ones tail. For example the next multiple of $d$ starts another forced window when $j+1<d$, and a power of two larger than $d^2+h$ supplies one otherwise. This uses $O_h(N)$ digit reads at explicitly computed positions through $O_h(N^2)$, with address lengths $O_h(\log(N+1))$. Providing the digits and verifying their source are separate tasks.

Through position $m$ the number $g(m)$ of forced bits is $\Theta_h(\sqrt m)$. Count the common first window once. Sum $hd$ for $d\le\sqrt m$ and $hm/d$ for larger powers through $m$ for the upper bound. The largest $d\le\sqrt m$ gives $d$ distinct starts for the lower. The set is computable, since larger $d>m$ contribute only the common start. The resulting binary law $\nu$ is computable, atomless and assigns every compatible prefix mass $2^{-m+g(m)}$. The fair-coin capital $\nu[w]/2^{-|w|}$ doubles on each correct forced bit, vanishes on violation and stays constant on free bits. It is a computable martingale under **fair** digits, with unbounded capital on the support. Under $\nu$ these winnings have no such fair-game interpretation.

For absolute normality use §2 at each fixed rational tolerance and each fixed base. The $O_b(M+\log M)$ digits used cost a density factor $2^{O_{b,h}(\sqrt M)}$, absorbed by exponential decay. Summability and countable intersection give absolute normality $\nu$-almost surely. For unconditional prefix-free complexity $K$, writing $w_m=x{\upharpoonright}m$, we have simultaneously almost surely

~~~math
m-g(m)-O_x(1)\le K(w_m)\le m-g(m)+2\lfloor\log_2 m\rfloor+O_h(1).
~~~

Indeed the probability of some violation with lower slack $c$ is at most $2^{-c}$ by summing $\nu[w]<2^{-K(w)-c}$ and Kraft. Conversely send gamma-coded $m$ and exactly the free bits. Conditional plain complexity given $m$ is at least $m-g(m)-3\lceil\log_2(m+1)\rceil$ eventually almost surely by counting and summation. Thus continuum many absolutely normal, noncomputable points have rate one and the same cheap answers (a positive-measure Borel set for an atomless binary product law contains continuum many points, by compact inner approximation and successive positive-mass splits).

By Levin–Schnorr, bounded **unconditional prefix-free** deficiency relative to $\nu$ means $\nu$-Martin-Löf randomness. Bounded $m-K(w_m)$ instead means fair Martin-Löf randomness. Our upper bound makes this latter deficiency unbounded for every point of the support. Rate one alone is much weaker. Even the computable selection rule taking the forced positions sees only zeros.

### 4.2. What a cheap answer compresses

Fix rational $0<d<a$. At $M$ consider the §2 extreme cylinders for the valid outputs of **all** plain programs of length through $\lfloor dM\rfloor$ on every $N\le M$, without time or output limit. These events are uniformly effectively open in binary sequence space by dovetailing, since each halted output requires finitely many digits for the rational test. Their fair probabilities are at most $2^{-\gamma M}$ eventually for some rational $\gamma>0$ by §2. There is no need to decide completion of the output list. In particular the sum is finite, and the limsup is effectively null (fix a sufficiently late integer start and use a geometric tail, or use the finite-sum test). Every fair Martin-Löf random point therefore has unrestricted lower rate at least $a$ for all four scans, by countable rational squeezing.

More explicitly, restrict those outputs to $\ell(b)\le L(M)$ for a computable integer bound and set $m=M L(M)+s+1$. Enumerate distinct $m$-bit words in the resulting cylinders. There are at most $2^{m-\gamma M}$ eventually. For any word enumerated send gamma-coded $M$ and its zero-based enumeration number padded to $m-\lfloor\gamma M\rfloor$ bits (take $\gamma<1$ and $L\ge1$). Stop at that number. Hence

~~~math
K(w_m)\le m-\gamma M+O(\log M).
~~~

This applies at the **witnessing length** for a short persistent program called earlier if its output fits $L(M)$. For linear caps $L(M)=\lceil cM\rceil$ it costs $\Omega(\sqrt m)$ deficiency at those prefixes. In particular a cheap instantaneous answer at every horizon under a linear cap forces this order of loss along the indicated lengths, matching §4.1 in order. For polynomial caps of degree $p\ge1$ it gives $\Omega(m^{1/(p+1)})$ along the corresponding lengths. The enumeration gives a compression upper bound on $K$. It need not recover a winning program from the digits.

### 4.3. The reverse direction requires a decoder

Resistance in a family of orders can force **timed** digit complexity. Fix a rational tolerance as in §1. In the GF-695 example plain conditional prefix cost without time is $O_x(1)$ given $m$ by computability and irrationality (unconditional prefix-free cost is $O_x(\log m)$). Nevertheless, for every rational $c>a$ and every fixed PR string-decoding clock $u$, on that same point

~~~math
\liminf_{m\to\infty}
\frac{C_{\rm str}^{u}(x{\upharpoonright}m\mid m)}{\sqrt m}
\ \ge\ a/\sqrt c .
~~~

Take $N=\lfloor\sqrt{m/c}\rfloor$. Choose rational $\epsilon<e_1<e_2<1$ with $a(e_2)<c$ and rational $a(e_2)<c'<c$. From the first $m$ bits search bases of at most $\lceil c'N\rceil$ bits by exact extreme tests at $e_1$ on the left endpoint. The true natural star winner at $e_2$ fits eventually by GF-695. Through time $N-1$ the circular error is at most $2^{(N-1)\lceil c'N\rceil-m}=o(1)$. Thus a hit is found and every returned hit fails true instantaneous extreme at $\epsilon$. Use an exhaustive finite loop with fallback. Given $N$, send $m$ by gamma code (exactly $2\lfloor\log_2 m\rfloor+1$ bits) and append the plain string program. Decoding, arithmetic and output admit a PR clock in $N$ since $m<c(N+1)^2$ and one can restrict to programs of length $\le 2m$ (longer already suffice for the lower bound). Apply GF-695 to this composed clock and divide by $\sqrt m$. In fact the ratio on the left tends to infinity for each such $u$. The point and clock stay fixed as rational $\epsilon$ tends to one and we choose $a<c<a+1$. Then $a$ diverges by $I(\epsilon)\ge\epsilon\ln(1/(1-\epsilon))-\ln 2$ from the entropy formula. The order hypothesis needed is resistance for the [GF-695 §2 repaired program order](../../phase96/Resources/README.md) of that composed clock, plus a robust short winner as supplied by natural order. Resistance to just an unrelated order gives no such compilation. No linear digit-complexity rate follows by this argument.

In general an actual $m$-bit sufficient prefix costs at most $m+O(1)$ plain bits if the decoder can read its end. When concatenating a program and a variable-length advice string of length $d$, charge $d+2\lfloor\log_2(d+1)\rfloor+1$ extra bits for raw advice plus its gamma-coded length, or just $d$ if the split is computable from $N$. Selecting from $k(N)$ entries costs $\lceil\log_2 k(N)\rceil$ bits given the computable list size. The composed clock must pay for all reconstruction. A checker of a proposed base receives different information from a generator. For example the general [GF-694 §6](../../phase96/Description/README.md) rational tuple test counts all observations using a trusted name and resolves boundaries separately. Its precision and arithmetic costs need not be covered by the cost of printing the base.

## 5. Prior art and scope

| Source and locator | Comparison |
|---|---|
| [Daylight, Koolen and Vitányi, Theorem 1](https://arxiv.org/pdf/0809.2965) | Low ordinary description length and high time-bounded complexity can coexist for strings and prefixes. Here one must defeat every short output in a changing success relation. |
| [Bennett, Logical Depth and Physical Complexity, Definitions 0.3 and 1](https://www.cs.ucdavis.edu/~doty/papers/LogicalDepthAndPhysicalComplexity.pdf) | Depth concerns a fixed object, significance and reproduction time. In Definition 1 compressibility of the producing program itself matters. We allow different winners and linear program budgets. |
| [Li and Vitányi, Algorithmic Prefix Complexity and Resource-Bounded Complexity](https://link.springer.com/book/10.1007/978-0-387-49820-1) | Plain versus self-delimiting codes and resource bounds are standard background. The cap here is on the printed integer, separately from the clock and code. |
| [Antunes, Fortnow, van Melkebeek and Vinodchandran, abstract and publication record](https://pages.cs.wisc.edu/~dieter/Research/depth.html) | Computational depth compares complexity measures of a string. A gap of minima over a relation need not be the depth of a minimizing base, much less of the digit sequence. |
| [Church, On the Concept of a Random Sequence](https://sites.socsci.uci.edu/~bskyrms/bio/readings/church_randomness.pdf) | Place selection using preceding information differs from printing a base. In §4.1 even an index-only selection exposes the bias. |
| [Shen, Uspensky and Vereshchagin, §5.6, Theorems 90–92](https://www.lirmm.fr/~ashen/kolmbook-eng.pdf) | Levin–Schnorr for a computable measure supplies the randomness terminology. The explicit Kraft and enumeration bounds above are direct. |

These comparisons do not determine priority. The paper arguments use no complexity-class separation. No existing benchmark changes. Cross-model review is not independent human peer review.

## 6. Finite specification for Package I

Fix $N$, a predicate $F$ on valid bases, and a finite program universe $P$. Represent a halted valid run by an optional pair $(b,s)$ of base and finishing time. Invalid runs are absent. Assume $b\ge2$ and $\ell(b)\le s$ on present runs. For a finite threshold theorem one may take all words through an explicit bound, including the proposed literal. No computability of a global halting table is assumed.

~~~math
W(t,B)=\{p\in P:\ \mathrm{run}(p)=(b,s),\ s\le t,\ \ell(b)\le B,\ F(b)\},
\qquad
m(t,B)=\min_{p\in W(t,B)} |p|.
~~~

Use an extended natural minimum with empty value infinity, or the equivalent predicate $H(t,B,k)$ that some member has length at most $k$.

1. For $t\le t'$ and $B\le B'$ prove inclusion, hence $H(t,B,k)\Rightarrow H(t',B',k)$ and $m(t',B')\le m(t,B)$. The same holds under enlargement of the program universe or failure predicate.
2. Absence of $H(t',B',k)$ gives $k<m(t,B)$. Given $F(b)$ and a literal in $P$ returning $b$ by $\ell(b)+2$, require **both** $\ell(b)\le B$ and $\ell(b)+2\le t$. Then $m(t,B)\le\ell(b)+1$ for a literal of that length. Combine for the sandwich. For unrestricted lower bounds one can use any certified superset of the finite image.
3. If every failing base has length at least $L$ and $\min(t,B)<L$, the feasible set is empty by output speed. The weaker condition $t<L+2$ alone need only exclude a specific literal with exact runtime $L+2$. Another program might finish in $L$ steps. Test both cases.

This is a proposed interface. No Lean result, machine execution theorem or asymptotic claim is inferred from it.

## 7. Finite certificate

Run [verify.py](verify.py) in a fresh directory with each command and compare stdout byte for byte to [expected.txt](expected.txt), requiring zero exit and empty stderr.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

For the finite catalogue use $N=4$, $D=10$, ten-bit windows and factors 4 through 7. The cell test is $32\le v^j z\bmod 1024<224$ for the ten-bit integer $z$. The toy checks the actual continuations since these short windows do not meet the general asymptotic guard. First minimize hits by factors 4 and 5 over the two high-bit choices, then minimize hits by factor 6 over the last bit. At the resulting $x=274880530477/549755813888$ only $7168$ among the four outputs fails star at $7/16$. All four thirteen-bit literals finish by step 15. A four-bit program for the winner finishes at step 31. The separate prefix test takes $h=2$ and all 64 compatible length-16 words with zero continuation.

The script checks a finite trace universe by two minima calculations, strict rational scan witnesses, the catalogue and conditioned window counts, a finite suffix selection and the forced-position law. It checks deliberate corruptions by requiring explicit exceptions. The clocks in that table are supplied finite traces. No universal minimum, infinite rate, randomness or timing asymptotic is certified by these data.
