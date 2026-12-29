# When a fast list of bases gives a fast permutation

**Phase 96 C1 · Paper proof.** A deterministic algorithm taking polynomial time in $N$ can request a list of bases at each length $N$. One stateless binary polynomial-time permutation visits **every** requested base by trial $2^{\lceil\sqrt N\rceil}N^{O(1)}$, including repeats and small bases. Its inverse is binary polynomial-time and puts each base $b$ by trial $2(b-1)$. No test of success or promise of distinct outputs is needed.

**Conditional.** If $\mathrm P=\mathrm{NP}$, every polynomial-time approximable irrational admits a binary polynomial-time permutation violating the full typical law. On points with the natural law, one such permutation has rate zero for all four tests at every fixed tolerance. In the other direction, a polynomial-time point with the full law even just for all efficiently invertible binary polynomial-time permutations would give a polynomially verifiable total search problem on unary inputs that every deterministic polynomial-time algorithm solves at only finitely many lengths.

**Open.** Neither the general unconditional defeat nor such a resistant point is obtained here. The search implication and the permutation construction have different hypotheses.

## 1. The question and inputs

For $x$ on the circle and $b\ge2$, sample $\{b^ix\}$ at $0\le i<N$ with terminating expansions at radix endpoints. Take the supremum of the absolute difference between empirical frequency and interval length, over half-open intervals in $[0,1)$ for extreme discrepancy and initial intervals for star. Failure is strict discrepancy $>\epsilon$ for fixed $0<\epsilon<1$. Equality passes. Instantaneous failure is at $N$, persistent-range failure means failure at **some** $M\ge N$ at the same base. For each test write $F$ for the least numerical failing base and $J$ for the first trial of failure, with empty minimum infinity. The natural order has $b_j=j+1$. The typical law is $\ln J/N\to I(\epsilon)$, where

~~~math
I(\epsilon)=\inf_{0<p<1-\epsilon}D(p+\epsilon\Vert p),
\qquad a(\epsilon)=I(\epsilon)/\ln 2,
~~~

~~~math
D(q\Vert p)=q\ln(q/p)+(1-q)\ln((1-q)/(1-p)).
~~~

Here $I(\epsilon)\ge2\epsilon^2$ by the second derivative in $q$. The full law asks for all four tests at every fixed tolerance. A failure of the natural law already answers the full-law defeat question for that point, possibly by a **late** hit. The main early target is $\liminf \ln J/N<I(\epsilon)$ for one rational tolerance, equivalently $J\le 2^{rN}$ infinitely often for some rational $0<r<a(\epsilon)$. This gives neither an eventual deadline nor necessarily zero lower rate. A failure of the full law somewhere is witnessed at a rational tolerance by monotonicity and continuity of $I$.

| Input | Role here |
|---|---|
| [GF-684](../../phase95/Index/README.md) | Typical rate for a fixed injection in the metric theorem. No pointwise hypothesis on a polynomial-time name follows. |
| [GF-685](../../phase95/Order/README.md) | Closest scheduling and magnitude comparison, continuity of the rate, sorted star formula. |
| [GF-686 §§6–7](../../phase95/Order/Effective/README.md) | Closest unary algorithm, circular stability and precision control. Its selected point has no primitive-recursive name. |
| [GF-693, G2](../../phase95/Periods/README.md) | Explicit primitive-recursive least-hit searches for two sources, with all rejected candidates charged separately. |
| [Machine contract](../../../docs/phase96-dispatch.md#common-mathematical-and-machine-contract) | Plain programs with auxiliary $N$. The efficient simulation convention below is additional. |

A real's fixed algorithm returns a rational of absolute error at most $2^{-p}$ in time polynomial in $p$. Orders here are deterministic stateless machines on canonical binary $j\ge1$ outputting exactly one canonical binary $b_j\ge2$ in time polynomial in the bit length $\ell(j)=1+\lfloor\log_2 j\rfloor$. Charge preprocessing, all bits of input and output, target calls, rejections and bit arithmetic. No advice, retained state, oracle or succinct output. An order is injective, a permutation also covers every base. When required, inverse time is polynomial in $\ell(b)$ on input $b$. Output length polynomial in $\ell(j)$ allows magnitudes such as $2^{\ell(j)^2}$.

## 2. From an order to descriptions

Fix a plain optimal partial machine $U(p,N)$ with $N$ in canonical binary and a linear-time literal branch. For runtime transfers require a fixed header per deterministic bit machine $M$ with

~~~math
U(h_M w,N)=M(w,N)
~~~

on halting computations, with cost polynomial in $1+|w|+\ell(N)+T_M(w,N)$, the polynomial allowed to depend on $M$. This is available by a tagged interpreter that stores and updates simulated finite tape segments, whose lengths grow at most linearly with input plus elapsed time. One may include a separate optimal plain branch. Plain optimality and a literal branch alone do not warrant the simulation cost.

For a fixed order give the interpreter the bits of trial $j$ **after** its leading one. Restore the one, run the order and copy its answer. An empty payload gives trial one, and all leading zeros of the payload count. At $j\le2^{rN}$ the total length is at most $\lfloor rN\rfloor+|h_M|$, with one fixed polynomial clock in $N$. Thus the minimum timed description length $C_x^t(N,\epsilon)$ of a failing base has this upper bound at every such success. This works for injections and persistent hits without identifying a witnessing length. A lower rate $a(\epsilon)$ for every polynomial clock rules out strict early hits, leaving late hits undecided. Choosing a different hard-coded order for each $N$ loses the fixed header and clock.

## 3. A local converse for short programs

For a fixed test and tolerance the following are equivalent, with strict slack in the rate.

1. A binary polynomial-time **permutation** has a strict early hit infinitely often.
2. There is a polynomial-time decidable set of nonempty canonical binary words $z$ and a polynomial-time injective map on them to natural positions $t=b-1\ge1$ with polynomial-time **image membership**. Infinitely often some word of length at most $rN$, for one $r<a(\epsilon)$, maps to a failure.

In the second clause all costs use the bit length of the respective input. The equivalence also holds requiring efficient inversion on both sides. Forward, use the trial word itself, all positions as image and absorb one bit by slack. For the converse identify $z$ with its positive integer. Split by parity $c$ of $t$. For each $c$ put $d=1-c$ and assign each eligible word in this part the donor slot $s=4z+d$. Donor membership is decidable by evaluating the word. Donors and targets are disjoint and targets are distinct. A known inverse permits disjoint swaps $s\leftrightarrow t$, fixing everything else. Add one to each resulting position for the base. This is an involution before the addition. Both directions use the inverse only on recognized targets.

**Membership alone suffices for forward evaluation.** For positive $u,k$ reserve

~~~math
L(u,k)=4\cdot 2^{k-1}(2u-1)+2+d.
~~~

These indices are injectively coded, of parity $d$ and disjoint from donors by residue modulo four. Decode a positive quotient by counting trailing zeros. For each active pair use the following arrows on positions.

~~~math
\cdots\to L(s,2)\to L(s,1)\to s\to t\to L(t,1)\to L(t,2)\to\cdots
~~~

Fix everything else. Each displayed point has one predecessor and one successor, and different pairs have disjoint sets of points. This proves injectivity and coverage. To evaluate at a ladder point decide only whether its root is a donor or a target. Move one rung, or return the donor root at its first rung. A target starts its own ladder. Only a donor calls the map for its output. Coding a next rung takes linear additional bit work. No forward case reconstructs a word from its image. The inverse at $t$ requires finding its donor, equivalent here to recovering $z$.

In both versions $s<2^{|z|+2}$. At least one of the **two fixed permutations** works infinitely often by pigeonhole. Without a common disjoint range this argument makes no every-length assertion for one permutation. If all selected targets have one parity, that part covers every selected request. The same disjoint construction works with other explicitly reserved ranges.

**Application to $U$.** At horizon $N$ allow all $|p|\le rN$ under one polynomial clock in $N$, with rational $0<r<a(\epsilon)$. Put $w$ equal to the canonical binary word of $N$, $m=|w|$, $k=\lceil\sqrt N\rceil$. Use the word

~~~math
z=1^m0w\,0^k1p .
~~~

After parsing $w$ reject if $N>|z|^2$ before any long loop. Check the padding and length, simulate within the clock and discard invalid answers. Empty and leading-zero programs survive. Length is $|p|+2m+k+2$, so evaluation takes polynomial time in the word length with $o(N)$ overhead in bits. This padding matters when $|p|$ is tiny.

It suffices to have a polynomial-time decidable subfamily of these words giving globally distinct outputs, polynomial-time membership of its output set, and still giving hits infinitely often within the indicated bound. One sufficient selector recovers from each image a valid pair at the **least horizon** producing that image, breaking ties deterministically, in polynomial time in output length, with rejection off the image. Check the returned pair against the input in the domain test. A hit at $N$ is then placed using some horizon at most $N$, hence by $2^{rN+o(N)}$, regardless of whether it failed at the earlier horizon. A promise of a polynomial-time inverse on the image with a known polynomial bound suffices by timing out and checking the answer. Uniqueness only within one horizon, or recognition of a valid **pair** given both arguments, does not supply these tests.

The literal Phase 96 B1 repair simulates all earlier slots and tracks the least unused base. At an $n$-bit index even one visit per preceding slot can cost $\Omega(2^n)$. A direct transposition for each word also fails if outputs repeat or one target equals another donor. No general efficient selector for the unfiltered short programs has been proved.

## 4. A single permutation for arbitrary polynomial lists

Let a fixed generator on $N\ge1$ take polynomial time in $N$ to output a finite list of canonical bases, possibly empty. Concatenate the requests in increasing horizon and list order. Number them $u=1,2,\ldots$ and write $t_u=b-1$ for each requested natural position. Reserve

~~~math
s_u=2u\,2^{\lceil\sqrt N\rceil}
~~~

for a request at $N$. Slots are even, strictly increasing and $s_u\ge4u$. Activate a pair exactly when $2t_u>s_u$ and this is the first request for $t_u$. With increasing slots, a first request too small to activate stays too small. Let $S,T$ be the sets of active slots and active targets. Map active slots to their targets. Map the remaining positions in increasing order to the remaining targets in increasing order, and add one for the base. The sets $S,T$ may overlap arbitrarily.

**Finite interface for H.** For a set $A$ put $R_A(v)=v-\#(A\cap[1,v])$, the free count, and let $Q_A(k)$ be the least $v$ with $R_A(v)\ge k$ for $k\ge1$. Given a finite table of distinct positive pairs with both projections injective, slots even and $s<2t$, assume also that the $u$-th smallest slot is at least $4u$. Then

~~~math
R_S(2k)\ge k,\qquad R_T(2k-1)\ge k .
~~~

Indeed there are at most $k$ even slots through $2k$, and each target at most $2k-1$ uses a distinct slot below $4k$, of which at most $k-1$ exist. Consequently both free sets are infinite, also for an infinite table obeying these prefix conditions. The free count increases by exactly one at each free point and nowhere else. Hence $Q_A(R_A(v))=v$ at free points, and $R_A(Q_A(k))=k$ with $Q_A(k)$ free. These facts use only bounded counts through $2k$ for selection. The complementary maps are

~~~math
j\mapsto Q_T(R_S(j)),\qquad t\mapsto Q_S(R_T(t)).
~~~

They are mutual inverses. Active pairs are a bijection between the removed sets, proving coverage and injectivity of the whole map. Every target $t$ appears by $2t$, by the slot inequality if active and by free selection otherwise. Every request appears by $s_u$, either by its first active slot or by $2t_u\le s_u$ for an inactive first occurrence and all its repeats. The boundary $2t_u=s_u$ needs no promotion. In particular the ordinary outputs satisfy $b_j\le2j$ off active slots.

**Bit cost.** For trial $j$, generate only pairs with $s_u\le4j$. Every active $t\le2j$ is accounted for since $s<2t$. This suffices for testing the slot, counting and binary search through $2j$ for the free output. For inverse position of $b=t+1$ generate only $s_u\le2t$, sufficient for membership of $t$, free rank and selection through $2t$. To generate slots through $V$ it suffices to run the generator at horizons through $\ell(V)^2$, even with arbitrarily many empty lists. All earlier potential duplicates of each included request occur in this computation. There are polynomially many bits and requests in $\ell(V)$, so comparisons, deduplication, arithmetic, counts, searches and output are all polynomial-time. This is local recomputation from the input. It never enumerates the whole trial prefix.

Through horizon $N$ there are polynomially many requests in $N$. Thus any requested failure gives $\ln J/N\le O(N^{-1/2}+\ln(2N)/N)$, with zero lower rate for infinitely many successes and limit zero for eventual success. Instantaneous star success transfers to all four tests. One list can include any fixed finite family of sources. The generator need not recognize which candidate works. In particular **all** programs of length at most $C\log_2(2N)$ for fixed positive integer $C$ under a fixed polynomial clock can be run as one list, using the integer cutoff $\lfloor\log_2((2N)^C)\rfloor$. Conversely, for a polynomial-time list a program can store the successful entry number in $O(\log(2N))$ bits and recompute the list. This gives an equivalence for logarithmic timed descriptions and list success, with polynomial clocks allowed to change. Arbitrary linear-length programs give an exponential enumeration.

The proof works with any fixed integer $h\ge2$ replacing the square root by $N^{1/h}$ and the recovery bound by $\ell(V)^h$. Some padding is needed in this argument to pay for the call at $N$. In particular a superpolynomial magnitude in trial index is permitted even with linear inverse magnitude.

## 5. What the natural law would make easy to check

**Separation lemma.** Assume the natural instantaneous extreme lower rate at $1/2$ is at least $I(1/2)$. For all sufficiently large integers $q$,

~~~math
\|qx\|>2^{-8\ell(q)^2-4},
~~~

where the left side is distance to an integer. Otherwise take $b=q$ and $M=8\ell(q)$. At $1\le i<M$ the distance of $q^ix$ to an integer is at most $q^{i-1}\|qx\|\le1/16$. The interval $[1/8,7/8)$ contains at most the zeroth point, so extreme discrepancy is at least $3/4-1/M>1/2$. Infinitely many such $q$ give natural lower rate at most $\ln 2/8<1/2\le I(1/2)$, a contradiction. This argument uses no approximation algorithm.

For irrational $x$ the finitely many smaller $q$ have a positive minimum distance. At length $N$, rational tolerance $u/v$ and base $b$, put $B=\ell(N)+\ell(v)+N\ell(b)$. For every $1\le q\le Nv b^{N-1}$, the separation is greater than $2^{-8B^2-4}$ for all sufficiently large $N$, uniformly in $v,b$. Thus a polynomial-time name makes the following exact star comparison possible eventually with a completely specified budget. Approximate $x$ to $8B^2+B+6$ bits. All floors of $b^ix$ and $Nv b^ix$ agree with their approximations by the preceding bound after scaling. For sorted samples $y_k$, $1\le k\le N$, use

~~~math
D_N^\star=\max_k\max\{k/N-y_k,\ y_k-(k-1)/N\}.
~~~

Comparisons with $u/v$ use only sample positions relative to the grid with denominator $Nv$. The grid cells of the samples are unchanged and no point is on the grid, so the sorted cell sequence suffices even if approximate points tie. The formula follows from the left values and right limits at jumps. A fixed small-horizon cutoff need not be known to run the budget. Before its guarantee starts, treat computed answers as candidates only. The argument gives no decision for an unbounded persistent-range quantifier.

### A conditional search theorem and a necessary hardness condition

Assume now the full natural law and a polynomial-time name. Consider the finite search for $2\le b\le2^{N^2}$ with the computed star statistic above $1-1/k$, $2\le k\le N$. The predicate is polynomial-time in $N$ by the preceding budget, including constructing all powers and sorting rational samples. For every fixed $k$, eventually this range contains a true hit by the finite natural rate at that tolerance. The computation then detects it exactly.

If $\mathrm P=\mathrm{NP}$, ask whether some completion of a proposed binary prefix passes, with $N$ supplied in unary, $k$ in binary restricted to the indicated range, and candidates represented internally in $N^2+1$ bits with left padding. This language is in NP by guessing and checking the remaining bits. Scan $k$ downward for the greatest feasible value, then extend the empty prefix one bit at a time using the decision algorithm, stripping padding on output. Return an empty list if no value works. All calls together cost polynomial time in $N$. The greatest feasible $k$ tends to infinity, so this one generator gives eventual instantaneous star failures for **every** fixed $\epsilon<1$. Section 4 proves the claimed simultaneous zero limits. The implication uses only efficient witness search for these particular instances. No assumption that a single output can be guessed for free enters order evaluation.

In fact take just $k=2$. A polynomial-time point satisfying the full law on every efficiently invertible binary polynomial-time permutation satisfies it in natural order. For this fixed point the unary search relation above is polynomially balanced and verifiable. To make it total, allow a trivial answer below some fixed onset and on nonunary inputs. The onset exists by the natural law and is a single constant in this existential statement. Every polynomial-time list can succeed on only finitely many unary lengths beyond it, since otherwise §4 gives lower rate zero at $1/2$. In particular there is no polynomial-time solver even infinitely often on the unary inputs. This would separate polynomial-time total search from polynomial-time function computation and imply $\mathrm P\ne\mathrm{NP}$ by the prefix argument. No such separation is claimed. Resistance of the GF-686 point evades this implication because computing its name is expensive.

### Sharp magnitude under an additional search hypothesis

For a fixed rational tolerance assume all four natural rates and a polynomial-time generator of the least numerical instantaneous star failure $f_N$ eventually, with any valid base returned otherwise. Under the full natural law and $\mathrm P=\mathrm{NP}$ this generator follows by the same prefix search, preferring zero first for the fixed tolerance and using fallback 2. For integer $d\ge1$, write $R(b)=\lceil b^{1/d}\rceil$. Make one request per horizon and set $s_0=0$,

~~~math
s_N=2\max\{s_{N-1}/2+1,\ N2^{\lceil\sqrt N\rceil},\ R(f_N)\}.
~~~

Use §4 unchanged. Slot generation still stops within the same horizon bound and exact integer roots cost polynomial bit time by bisection. Each active output satisfies $b_j\le(j/2)^d$, and ordinary outputs satisfy $b_j\le2j$, hence $b_j\le2j^d$ throughout. By unrolling,

~~~math
s_N\le 2N+2N2^{\lceil\sqrt N\rceil}+2\max_{i\le N}R(f_i).
~~~

The last term has upper logarithmic rate at most $I(\epsilon)/d$ by bounding $f_i\le C_\delta\exp((I(\epsilon)+\delta)i)$ and sending $\delta$ to zero. Every first index is eventually at most $s_N$. The reverse bound follows from $F\le2J^d$ separately for each test. Thus under this extra search hypothesis one binary polynomial-time permutation with efficient inverse attains the GF-685 minimum as a limit for the given tolerance.

## 6. Precision and the unary construction

For $b\le4^N$ and $0\le i<N$, approximation error $2^{-p}$ gives circular sample error at most $2^{2N(N-1)-p}$. Set $p=2N(N-1)+5$ to get at most $1/32$. At $N=16$, $b=2^{32}$, the error $1/(2b^{15})=2^{-481}$ is permitted at 37 bits but gives a half turn at $i=15$. At 485 bits the unreduced error there is bounded by $1/32$, sharply for this bound. This refutes the old uniform guarantee at 37 bits, without saying that every such approximation fails.

Extreme discrepancy is also the supremum of positive excess on circular arcs, by complementation. Enlarge each arc at both ends by the maximum circular sample movement, using the whole circle if necessary, and interchange the configurations. This bounds the discrepancy change by twice that movement, hence $1/16$. The same argument does not apply to star at the cut. Compute the rational extreme statistic as the sum of the two separate maxima in the star formula, the oscillation of initial-interval excess. At ties use the last rank for the first maximum and first rank for the second. Thus every true extreme failure above $1/2$ qualifies for the approximate test $>3/8$, and every qualifying candidate truly exceeds $1/4$. Equality in the approximate test is rejected.

The [earlier unary argument](../../../reviews/phase95/B0-order-blind.md#6-time-the-witness-must-be-more-expensive-than-its-class) uses sparse special positions, quadratic precision and a polynomial bound in the value of the index. For precise integer scheduling use GF-686 §7. If the natural instantaneous extreme law holds at $1/2$, then eventually a qualifying base exists through $4^N$, since $I(1/2)\le D(3/4\Vert1/4)=(\ln3)/2<\ln4$. Otherwise natural order already violates the full law. At stage $h\ge1$ set $N=16\ell(h)$ and scan for the first qualifier. Use it if fresh, otherwise the least unused base, also filling unsuccessful searches this way. Then append the least unused base. This gives a permutation by the filler induction, with inverse position at most $2(b-1)$. At $h=2^{m-1}$ the qualifying base has appeared by trial $2^m$ at horizon $16m$, including any earlier use. Thus both extreme lower rates at $1/4$ are at most $(\ln2)/16<1/8\le I(1/4)$.

Through trial $j$, $h\le j$ and $4^N\le(2h)^{32}$. Powers use at most $2N(N-1)+1$ bits. A polynomial-time name, exact rational computations and sorting cost polynomial time in $\ell(j)$ per candidate. Simulation and inverse computation cost polynomial time in the **values** $j$ and $b$ respectively. A sequential implementation can retain its prefix. Neither that implementation nor the stateless prefix scan supplies binary polynomial time. On the remaining full-natural-law class even the first qualifier is at least the natural extreme winner at $1/4$, exponential in $N$. Explicit consecutive search already exhausts the binary budget. GF-693's effective upper bounds and polynomial-time individual approximations likewise do not remove the rejected-candidate cost.

**Every-length unary variant.** For any fixed integer $L\ge16$, take $N=L\ell(h)+(h\bmod L)$ instead. For all large $m$ the $2^{m-1}$ consecutive stages of bit length $m$ include every residue modulo $L$. Hence every $N=Lm+r$, $0\le r<L$, is served by trial $2^{m+1}$, giving both extreme **upper** rates at $1/4$ at most $(\ln2)/L$. The search ceiling is at most $4^L(2h)^{2L}$, polynomial in the value for each fixed $L$. These are separate orders. Taking $L$ arbitrarily large does not give one polynomial-value-time order with zero rate. Indeed these particular orders have a fixed polynomial magnitude cap each, forcing a positive lower rate under the natural law at $1/4$.

## 7. Restricted resistance and remaining gap

Take the named class of permutations with $|b_j-(j+1)|\le K$ for some fixed $K$ per order. The first index lies between $F-1-K$ and $F-1+K$ whenever $F$ is finite, by applying the displacement bound at $J$ and at the preimage of $F$. Thus full-law resistance to this whole class is exactly the natural-law property, since it includes natural order. More generally for permutations outputting between $\ell(j)$ and $\ell(j)+c$ bits one has $j/2<b_j<2^{c+1}j$, giving the same comparison of rates. An injection can miss $F$, so only the lower comparison follows from the forward cap. These are GF-685 size arguments, conditional on a natural-law point. They supply no polynomial-time construction of one.

The direct attempt to construct such a point by checking all bases through $\lfloor 2^{rN}\rfloor$ for fixed positive $r<a(\epsilon)$ already needs exponentially many individual tests even at polynomial precision in $N$. In particular charging these tests to a polynomial-time name at that precision fails. GF-686's effective diagonal construction provides no alternative polynomial budget. No impossibility of another construction follows. The unrestricted open step is to produce early failures efficiently without a search assumption, or to construct a resistant polynomial-time target. Short-description lower bounds alone cannot settle late deviations. No fixed-base digit conclusion or benchmark change follows.

## 8. Finite certificate

[verify.py](verify.py) checks 80 requests through horizon 16, including duplicates, small outputs, and a separate half-slot equality control. It compares the local rank and selection algorithm with deletion and ordered pairing on a closed interval of 2,560 positions. It checks both the inverse bound and deadlines, a 257-bit output at trial 1024, and a model fixed-header description round-trip including the empty payload. This is a finite decoder check, without simulating a universal machine. The two parity constructions check compositions in both directions on 4,096 inputs each, plus edges up to rung 101. Additional checks cover strict comparison at $3/8$, the half turn, loss of one precision bit, and both signs in the separation argument for $2\le q\le33$. Corruptions must raise the specified error in both modes.

Copy just the verifier into each of two fresh directories. Compare raw stdout to [expected.txt](expected.txt).

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

At $x=1/102$ and $N=16$, trial four decodes to base 102 and gives excess $15/16$ on $[0,1/16)$. Substituting trial one fails the same witness test at tolerance $1/2$. The unary residue check covers 448 horizons across three choices of $L$. Both isolated CPython 3.13.13 runs exited zero with empty stderr and identical 371-byte LF stdout, SHA-256 `dc89c696394a09924fdf25a25ecf06ca03b3dab1dcb38e9b52eae264fe1173ba`. These finite checks do not prove asymptotic rates or complexity separations. No kernel verification is claimed. Cross-model review is not independent human peer review.
