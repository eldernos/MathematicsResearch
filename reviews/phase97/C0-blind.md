# C0 · Blind complexity audit of GF-697

**Independent blind analysis.** This is a conditional paper argument. It is not Lean-verified, not cross-model reviewed, and not human peer-reviewed. Cross-model review is not independent human peer review.

I verified HEAD at Phase 96 receipt `3b7889feed0bd25e56f1c399d6e5b43615994bb8`. The inputs are the repository record through that receipt, especially GF-697, BinarySearch §§1–7, the Phase 96 C1 review, Phase96SlotScheduler and Phase96DescriptionCost, together with standard complexity definitions. No subsequent proposal or review enters this reconstruction.

**Verdict.** The conditional implication survives. A single polynomial-time approximable point satisfying the full law for all efficiently invertible binary polynomial-time permutations would give a fixed TFNP relation for which **each** deterministic polynomial-time algorithm succeeds on only finitely many unary lengths. Even polynomial-time lists have this limitation. Its finite prefix language would belong to NP outside P. The bare unary existence question is easy under totality. No separation is proved unconditionally.

The full statistical law greatly exceeds what this argument needs. At one tolerance, infinitely many polynomial-bit hits and resistance to infinitely many fast hits suffice for P ≠ NP. Eventual availability gives the stronger total-search conclusion. Below I also give a version using windows of lengths and a verifier that avoids a Diophantine hypothesis.

## 1. What counts as a hit

Fix a real $x$ and one deterministic name returning a binary rational within $2^{-p}$ in time polynomial in the precision **value** $p$. All costs include producing the bits, arithmetic and preprocessing. Write $\ell$ for positive integer bit length. At base $b\ge2$, sort the $N$ samples $\{b^i x\}$, $0\le i<N$, as $y_1\le\cdots\le y_N$. The instantaneous star discrepancy is

$$
D_N^*(b)=\max_{1\le r\le N}\max\{r/N-y_r,\ y_r-(r-1)/N\}.
$$

These are the two one-sided deviations at jumps of the empirical distribution, with the last and first ranks of ties supplying the relevant extrema. A hit means strictly greater than the tolerance. Equality passes the discrepancy test. Extreme discrepancy allows all half-open intervals, so dominates star. The persistent version permits a hit at some $M\ge N$ at the same base. An instantaneous star hit therefore suffices for all four scans at $N$.

For a permutation $\pi$ from positive trials onto bases, let $J_\pi(N,e)$ be the first star hit at tolerance $e$, with empty minimum infinite. Natural order is $\pi(j)=j+1$, so its first base is $J_{\rm nat}+1$ when finite. Use the analogous notation for other scans. The full law requires $\ln J_\pi/N\to I(e)$ for each scan and each fixed $0<e<1$. Only $0<I(e)<\infty$ matters for the main implication with the modified verifier below. Each allowed machine is stateless, with time polynomial in $\ell(j)$ and inverse time polynomial in $\ell(b)$, using canonical binary inputs and outputs. A machine may depend on the fixed name. It receives no horizon, oracle, advice or saved state at evaluation time.

## 2. The precise finite language

Here is the Phase 96 version. For $N\ge2$, let $m=N^2+1$. A candidate $w$ has exactly $m$ bits, with leading zeros allowed. Decode its value $b$ and require $2\le b\le2^{N^2}$. The last endpoint needs the extra bit, and many words of this width are invalid. For $2\le k\le N$, set $e_k=1-1/k$ and

$$
B=\ell(N)+\ell(k)+N\ell(b),\qquad p=8B^2+B+6.
$$

Let $V_x(N,k,w)$ test the bounds and compute the strict star comparison at $e_k$ using the **rational returned by the name** at precision $p$. This is an exact Boolean computation even where its agreement with the true real has yet to be justified. The prefix language is

$$
L_x=\{(1^N,\mathrm{bin}(k),z): 2\le k\le N,\ |z|\le m,\
\exists a\in\{0,1\}^{m-|z|}\ V_x(N,k,za)\}.
$$

Use an unambiguous tuple encoding, canonical binary $k$, a binary prefix $z$ including the empty word, and reject malformed inputs. Denote the fixed $k=2$ slice by $L_{x,2}$. A certificate is the suffix, possibly empty. Here $B=O(N^3)$, $p=O(N^6)$ and powers use $O(N^3)$ bits. Rational output length is bounded by the name's running time. Multiplication, floor division, sorting by cross multiplication and all comparisons take polynomial bit time. Thus both languages are in NP **without any statistical promise**. With binary $N$ the empty-prefix input could have logarithmic size and this proof would fail. Nor does a computable finite base ceiling imply polynomial witness length. The repeated squaring in the GF-667 bound recalled in GF-686 can cost exponentially many bits.

The relation on $(1^N,k)$ seeking $w$ with $V_x=1$ is polynomially balanced and polynomial-time checkable. Search is partial on the domain of feasible instances. A prefix can be dead, and the law at every fixed $k$ does not say that $k=N$ is feasible. Neither arbitrary-prefix search nor arbitrary-$k$ search has been shown total. The unbounded persistent quantifier is never sent to an NP verifier.

## 3. Why the Phase 96 predicate is eventually exact

If $\|qx\|\le 2^{-8\ell(q)^2-4}$ for arbitrarily large integers $q\ge2$, take $M=8\ell(q)$ and base $q$. For $1\le i<M$ the distance to an integer is at most $q^{i-1}\|qx\|\le1/16$. Only the zeroth sample can lie in $[1/8,7/8)$. Hence the extreme discrepancy exceeds $1/2$ and the natural extreme lower logarithmic rate at $1/2$ is at most $(\ln 2)/8$. A strict lower bound above that constant suffices to rule this out. The full natural law supplies it since $I(1/2)\ge1/2$. Rational points are already excluded by a fixed base divisible by the denominator.

For irrational $x$ the finitely many exceptional $q$, including $1$, have positive minimum distance. Since $B$ grows uniformly with $N$, eventually every $1\le q\le Nk b^{N-1}<2^B$ satisfies $\|qx\|>2^{-8B^2-4}$. Scaling the name error by $q$ costs less than $2^{-8B^2-6}$. For $q=b^i$ and $q=Nk b^i$ the floors are unchanged and both configurations avoid grid boundaries. Subtracting $Nk\lfloor b^i x\rfloor$ from $\lfloor Nk b^i x\rfloor$ gives the sample cell on the grid of mesh $1/(Nk)$. The sorted cell sequence determines every comparison because $r/N-e_k$ and $(r-1)/N+e_k$ lie on that grid. Swaps or ties inside a cell do no harm. The onset is uniform in $b,k$ and the algorithm need not detect it.

Even a positive natural **star** lower rate at one fixed tolerance $e<1$ suffices with adjusted constants. Take $M=A\ell(q)$ with fixed integer $A$ large enough that $(\ln 2)/A$ is below the lower rate. If $\|qx\|\le2^{-A\ell(q)^2-c}$, all nonzero-index samples are within $2^{-c}$ of the **same** endpoint, since the signed error multiplies by positive powers without crossing an integer. Zero error gives zeros. Thus $D_M^*\ge1-1/M-2^{-c}>e$ for sufficiently large fixed $c$ and large $M$, a contradiction along any unbounded such sequence. Replace the separation exponent and precision accordingly. Irrationality alone gives termination of refinement for rational thresholds without supplying a polynomial clock.

## 4. From search to a single order

Under P = NP one fixed polynomial-time decider for $L_x$ suffices. Query the empty prefix for $k=N,N-1,\ldots,2$ until the first yes. If none, return an empty list. Otherwise extend a feasible prefix by zero when feasible and by one otherwise. Feasibility is invariant, so after $m$ extensions the word passes. Remove padding before emitting the base. This costs at most $N-1+m$ adaptive polynomial-size queries, including the queries on unsuccessful $k$. A fixed-$k$ solver uses just the corresponding slice. Deciding existence only at the empty prefix would give no such self-reduction.

Under the full natural law, for every fixed $k$ the least star winner has $\ln b=O_k(N)$ eventually. Thus it fits the cap and is detected for all sufficiently large $N$. The largest feasible $k$ tends to infinity, by considering each fixed $k$ separately. For each fixed $e<1$, eventually the returned base beats $e$ strictly. There is no common onset for all $e$ asserted here. One uniform list generator suffices. Separate, uncomputably chosen solvers for each $k$ would not justify the same conclusion.

**Compilation.** Concatenate any one deterministic polynomial-time generator's explicit lists in horizon order. Number requests $u\ge1$, with target position $t=b-1$ and slot $s=2u\,2^{\lceil\sqrt N\rceil}$ for a request at $N$. Slots increase strictly, are even and satisfy $s\ge4u$. Activate only the first occurrence of a target and only if $s<2t$. Send active slots $S$ to their paired targets $T$ and match the complements in increasing order. Finally add one to the target position. Slot and target sets can overlap.

Write $R_A(v)=v-\#(A\cap[1,v])$ and let $Q_A(r)$ select the $r$-th free positive integer. Through $2r$ at least $r$ slots are free by parity. Through $2r-1$ at least $r$ targets are free since each removed target there needs a distinct slot below $4r$, of which there are at most $r-1$. Thus free rank and selection are inverse on the appropriate sets and the two complementary maps are $Q_T R_S$ and $Q_S R_T$. Every inverse position is at most $2t$. Each requested target appears by its first slot, either actively or by $2t\le s$ in the inactive case, including equality. Repetitions retain that deadline. This also works for finite or empty streams.

At trial $j$, slots through $4j$ account for all removed targets through $2j$ and for the trial itself. At inverse input $t+1$, slots through $2t$ account for targets through $t$ and all slots needed for free selection. For cutoff $V$, regenerate lists only through horizon $\ell(V)^2$, retaining slots at most $V$. This includes every earlier duplicate even after long stretches of empty lists. Total request count and bit volume are polynomial in $\ell(V)$. Use the retained table for counts and binary search for selection. Scanning $j$ trials, searching for the next nonempty list without a bound, or swapping all donor-target pairs independently would not justify this step. In particular the forward cutoff cannot simply be halved. With targets $3,5,7,9,11,13$ at horizon one, trial seven has free rank six, hence output eleven. Cutting off at fourteen omits target nine at slot sixteen and yields ten, already assigned there.

At horizon $N$, $u$ is polynomial in $N$. Any successful list therefore gives

$$
0\le\frac{\ln J_\pi(N,e)}{N}
\le\frac{\lceil\sqrt N\rceil\ln 2+O(\ln(2N))}{N}.
$$

Infinitely many successes give zero lower rate. Eventual success gives limit zero. No success test is needed inside the compiler. The same permutation serves all four scans if the list contains the stated star hits.

Consequently, under P = NP, for each polynomial-time approximable irrational there exists a defeating permutation. If the natural law already fails, natural order suffices, even for a late deviation. Otherwise the construction gives one permutation with all four limits zero at every fixed tolerance. The case split need not be decidable from a name. It gives neither a universal permutation independent of $x$ nor a zero-limit conclusion in the first case.

## 5. The total relation and the classical consequence

Suppose now one polynomial-time point obeys the full law for every such permutation, hence for natural order. Fix $k=2$ and choose one constant $N_0\ge2$ past both exactness and availability. On **all binary strings** define $R_x(a,w)$ by the following disjoint rules.

* For $a=1^N$ with $N\ge N_0$, require $V_x(N,2,w)$.
* Otherwise require exactly the empty answer.

This is a TFNP relation, meaning polynomial balance, deterministic polynomial-time verification and existence of an answer on every input. The cutoff is a single finite constant in an existential construction. No effective extraction from a program for $x$ is asserted. An unrestricted fallback, or accepting a dummy upon an unchecked claim that no hit exists, would invalidate the argument.

For each deterministic polynomial-time list machine $G$, suppose some entry of $G(1^N)$ solves $R_x$ for infinitely many $N$. Discard malformed entries, convert valid candidates to canonical bases and compile. The resulting fixed permutation has star lower rate zero at $1/2$, contradicting resistance. The finite exceptional set may depend on $G$. A single-output function is a special case. A list can also be filtered by the verifier in polynomial time. This proves failure of every FP selector even infinitely often **on unary inputs**. The dummy rule makes success on infinitely many nonunary strings trivial. Polynomial advice could store a witness per unary length.

In particular, there would be a TFNP problem with no FP solution, and $L_{x,2}\in\mathrm{NP}\setminus\mathrm P$ by prefix extension. Even a polynomial-time procedure correct on every prefix at infinitely many common unary horizons would suffice for a contradiction, by running the bounded reconstruction regardless of erroneous answers elsewhere. The unary existence projection is cofinite among unary strings before totalization and trivial after it. The prefix language contains arbitrary bits. This deduction does not exhibit a hard tally decision language, an NP-completeness result or a randomized lower bound.

## 6. Weaker sufficient hypotheses

Here are sufficient conditions for the reduction, without a claim of logical minimality. They distinguish availability of short witnesses from the obstruction to finding them.

**A different verifier removes the separation premise.** Fix a rational $e=u/v$ in $(0,1)$ and any fixed, efficiently computable polynomial bit budget, say $2\le b\le 2^{P(N)}$ with $P$ a positive integer polynomial. For $N\ge2$ let $q_i=Nv b^i$, $B=\ell(N)+\ell(v)+N\ell(b)$, $p=(N+1)B+\ell(N)+4$, $\delta=2^{B-p}$ and let $\hat x$ be the name's answer at $p$. Test the following in polynomial bit time on the padded word for $b$.

1. If some $\|q_i\hat x\|\le\delta$, accept and decode the witness to base $q_i$ for the first such index.
2. Otherwise accept exactly when the rational star statistic at $b$ exceeds $e$, and decode to $b$.

In the second branch the error in every scaled value is less than $\delta$, so no grid line can be crossed, including the integer cut. This branch is exact by the sorted-cell argument. In the first branch $2\le q=q_i<2^B$ and $\|qx\|<2\delta$. At base $q$, for $1\le j<N$ the signed displacement from an integer has constant sign or is zero, with magnitude bounded by

$$
q^{j-1}\|qx\| < 2^{(N-2)B+1+B-p}<1/(4N).
$$

Consequently $D_N^*(q)\ge1-1/N-1/(4N)>e$ for all sufficiently large $N$. This holds uniformly for $e=1-1/k$ if $2\le k\le\lfloor N/2\rfloor$. Every genuine capped hit is accepted, and every acceptance then **decodes** to a genuine hit. The decoded base can exceed the original cap but still has polynomial bit length. This is a different search relation. It does not decide the original exact predicate at $b$, preserve least winners or supply the sharp magnitude result. Merely bounding circular movement of the samples would not control star discrepancy at the cut.

This proof needs only a uniform polynomial-time name at the indicated budgets, or more abstractly a polynomially balanced polynomial-time verifier with sufficiently frequent witnesses and a uniform polynomial-time conversion of accepting witnesses to lists containing true hits. A polynomial-time list generator already supplying the hits needs no name or verifier. P = NP is sufficient for the prefix search. Membership in P of the particular completion language suffices, and even that is unnecessary if the requisite lists are available directly.

**Quantifier choices.** Use one fixed rational tolerance and the corresponding instantaneous star scan. Call a horizon good when a true hit fits the polynomial bit budget. Only permutations obtained from the compiler need be covered by the resistance hypothesis. For each permutation the relevant restriction is on its own hit times.

* If infinitely many horizons are good and every compiled permutation has positive lower logarithmic rate, the modified partial relation has infinitely many feasible unary lengths and no polynomial-time list succeeds infinitely often. Its prefix language separates NP from P under these hypotheses. For example, finite natural liminf of $\ln J_{\rm nat}/N$ already gives infinitely many good lengths with cap $2^{N^2}$. Infinitely many good lengths alone do not justify a fixed cutoff for TFNP.
* If every sufficiently large horizon is good, the same argument gives the total relation and the finite-success conclusion of §5, using the modified verifier. Finite natural limsup suffices for this availability with the same cap. For the weaker conclusion of no everywhere-correct FP solver and P ≠ NP it suffices that each compiled permutation have **positive upper** logarithmic rate, since eventual success forces limit zero. This weaker obstruction alone does not exclude sporadic success.
* Even eventual availability can be relaxed for a **reindexed** TFNP problem. Suppose for some fixed integer $d\ge1$ every sufficiently large interval $[n,n^d]$ contains a good $N$. On $1^n$ ask for $(N,w)$ in this interval passing verification at $N$, with canonical bounded encoding and the same finite exceptions. Balance and time remain polynomial in $n$. Compile the decoded lists at horizon $n$. Infinitely many successes give unbounded $N\ge n$ with $\ln J_\pi(N,e)=O(\sqrt n+\ln(2n))=o(N)$, contradicting positive lower rate. This does not totalize the original same-horizon question.
* Even a lower rate of zero is compatible with a sufficient obstruction. For example, it suffices that for some common $\alpha>0$ each relevant permutation eventually have $J_\pi(N,e)>2^{N^\alpha}$. Choose a fixed integer $h\ge2$ with $1/h<\alpha$ and replace the slot exponent by $\lceil N^{1/h}\rceil$. Regeneration through $\ell(V)^h$ is still polynomial. The deadline is then strictly below the forbidden bound eventually. For excluding only eventual success at the same horizon, exceeding that bound infinitely often per permutation suffices.
* For the simultaneous zero limits under efficient search, only eventual goodness at each fixed $e_k$ with **one common polynomial bit budget** is needed. Use the modified verifier with $k\le\lfloor N/2\rfloor$ and the same descending search. No lower law, extreme or persistent hypothesis, or uniform onset in $k$ is needed.

There is also a simple extreme-only route with slack. For $b\le4^N$ take $p=2N(N-1)+5$. Circular motion is at most $1/32$. Enlarging arcs at both ends and interchanging configurations changes extreme discrepancy by at most $1/16$ by complementation. Thus true extreme hits above $1/2$ imply rational hits above $3/8$, which imply true hits above $1/4$. Availability at the first threshold and resistance at the last suffice with the same quantifiers. This variant uses a gap between thresholds.

## 7. Limits of the evidence and outstanding steps

I found no fatal flaw in the conditional paper proof. Several distinctions matter in using it.

* The Phase 96 registry's phrase “binary polynomial-time list generator” needs its cost convention made explicit. The generator budget is polynomial in $N$, potentially exponential in $\ell(N)$. Only the compiled order and its inverse are timed in binary input lengths. The polynomial-value-time exhaustive search of BinarySearch §6 does not provide this generator.
* The Lean results `localPerm_master` and `streamLocalPerm_master` support bijection, inverse bounds, slot cutoffs and deadlines. The latter takes a total sparse stream. Finite request sequences can use the finite argument or be extended by increasing even dummy slots with target one, which never activate. The literal `localActivePairs` reads up to $\lfloor V/4\rfloor$ request indices and `freeSelect` uses an interval minimum. These definitions do not certify binary polynomial runtime. The horizon enumeration and binary search in §4 supply the necessary paper implementation.
* `order_to_descCost_transfer` assumes a compiled decoder and a clock bound. Encoding a trial by removing its leading one gives a short description, including the empty payload at trial one. Efficient simulation needs a fixed interpreter overhead. The reverse direction for arbitrary short programs does not follow. Exponentially many programs, duplicate outputs, image recognition and recovery of donors can all obstruct a local permutation. For the optional least-winner recurrence, use the total generator's actual finite outputs even before eventual correctness, since the mathematical minimum may be infinite.
* In the optional padded-description construction, compare the parsed binary horizon with the square of the word length before looping up to the horizon. The C1 review's preliminary bit-length rejection is a possible optimization. Direct comparison of an input-sized binary integer is already polynomial. For the parity construction, one of two fixed orders succeeds infinitely often by pigeonhole. This alone gives no single every-length schedule.
* P ≠ NP supplies no converse proving resistance, hardness of this particular search, or a polynomial-time point with the natural law. Metric typicality and finite replays supply no such point. A changing sequence of winning bases says nothing by itself about failure of normality at any fixed base. Conversely the **full natural lower laws themselves**, if assumed at all positive tolerances, would force discrepancy to vanish at each fixed base. The complexity reduction proves no such law for any named number.

Before comparing any stronger claim, identify its input length, witness cap, verifier and decoding guarantee, the lengths on which witnesses exist, and exactly which permutations and hit deadlines it excludes. A claim of total search needs a proof covering every input after any stated padding or finite exceptions. An unconditional separation via this route would still require proving the statistical and computational hypotheses for one point. An unconditional defeat by this search route would need an efficient way of producing the required lists without the complexity assumption. Neither step is supplied by GF-697.
