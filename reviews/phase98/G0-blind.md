# G0 blind reconstruction: intermediate description rate of GF-696

**Date:** 29 December 2026.

**Base revision:** `35f0a26e83e52f8ecee339281fd2070e106a7316` (Phase 97 receipt). The reconstruction uses that revision and earlier inputs only.

**Evidence label:** `Paper proof`. Nothing in this note is kernel-verified, independently human peer-reviewed, or a finite certificate of an asymptotic theorem. Cross-model review is not independent human peer review. No benchmark status changes.

**Freeze.** This is a first-pass reconstruction of the exact intermediate clocked description rate. The derivation below was closed before any comparison with a later dispatch, working note, proposed proof, or review of that later work.

**Inputs used.** Machine and cost conventions from [Phase 96 Resources §1 and §6](../../notes/phase96/Resources/README.md), [Phase 96 Description §1 and §5](../../notes/phase96/Description/README.md), [Phase 96 dispatch, common contract and B2](../../docs/phase96-dispatch.md), and the earlier machine accounting in [Phase 96 B0 §1](../../reviews/phase96/B0-blind.md). The GF-696 problem statement and the forcing parameters of Resources §4. Entropy lower bound \(I(d)\ge 2d^2\) from [GF-686 §1](../../notes/phase95/Order/Effective/README.md). Finite controls from [Resources/verify.py](../../notes/phase96/Resources/verify.py). Primary literature is used only for the stipulated multitape simulation budget (Hennie–Stearns) and for the plain-machine conventions already recorded in those notes.

---

## 0. Verdict

For the Phase 96 reference machine, at tolerance \(\varepsilon=1/2\) and clock \(t(N)=2^N\), the GF-696 construction yields a computable absolutely normal real \(x\) whose timed description cost satisfies

\[
\lim_{N\to\infty}\frac{C_x^t(N,1/2)}{N}=\frac1{16}
\]

simultaneously for all four scans: instantaneous star, instantaneous extreme, persistent star, and persistent extreme.

The same limit is the exact intermediate rate of that construction. The decoder pays \(\lfloor N/16\rfloor+O(1)\) bits, so the limsup is at most \(1/16\). Every program of length at most \(\lfloor M/16\rfloor-\lceil\sqrt M\rceil\) fails at every large observation length \(M\), including programs run on earlier inputs \(N\le M\), so the liminf is at least \(1/16\). The value \(1/16\) lies strictly between \(0\) and \(a(1/2)=I(1/2)/\ln 2\ge 1/(2\ln 2)\). The unrestricted cost remains \(O_x(1)\) because \(x\) is computable.

The matching of the two sides is essential. The payload length \(\lfloor k/16\rfloor\) is the same quantity that appears as the rarity \(2^{-\ell_k}\) of a planted stride, and the moderate-length entropy margin \(169/3072>(\ln 2)/16\) is what lets a union over \(2^{M/16}\) programs remain summable.

---

## 1. Assumptions

1. The reference machine \(U(p,N)\) is the Phase 96 deterministic multitape bit machine: separate read-only program and input tapes, at most one output bit per step, halt with one canonical binary base \(b\ge 2\). Only \(N\ge 1\) in ordinary binary is supplied. The test and the tolerance belong to the success predicate.
2. Prefix \(0\) is the literal branch: an \(L\)-bit suffix is copied in original order, costing \(L+1\) program bits and at most \(L+2\) steps. Prefix \(1\) compiles a fixed multitape machine with constant description overhead. The reference simulator is stipulated to run a \(T\)-step computation in \(O((T+1)\log_2(T+2))\) steps, including input access.
3. Programs pay for every bit, may vary with \(N\), and receive no oracle for \(x\), no saved state, no free table, and no advice.
4. Failure is strict. Equality with the tolerance passes. Instantaneous failure is at length \(N\). Persistent failure is at some length \(M\ge N\) in the same base.
5. The four scans are nested by inclusion of failing-base sets: instantaneous star implies the other three, and each implies persistent extreme. Therefore a lower bound for persistent extreme and an upper bound for instantaneous star determine the common rate.
6. Natural logarithms are used for entropy. Program lengths are counted in bits.
7. The Hennie–Stearns simulation budget is an input convention of the reference machine. The lower-bound argument does not use it.

---

## 2. Cost, clocks, and the four horizons

Write \(C_x(N,\varepsilon)\) for the least length of a program that eventually names any failing base, and \(C_x^t(N,\varepsilon)\) for the same minimum under the step budget \(t(N)\), empty minima being infinite. At \(\varepsilon=1/2\) the planted witness is required to make instantaneous star fail, which forces all four costs to be at most the decoder length. The lower bound must be proved for persistent extreme, the weakest test, because a cheap persistent extreme name would pull every scan’s cost down.

Two horizon facts control the lower bound.

- A program run on input \(N\) is timed by \(2^N\), not by the later observation length. Its output length is at most \(2^N\), so \(\log_2 b\le 2^N\).
- Persistent success of that program means failure at some \(M\ge N\). The base may pass at length \(N\) and fail later. A check that inspects only programs run on input \(M\) misses those earlier outputs.

Consequently, at each observation length \(M\) the competing set must contain every valid output of every program of admissible length run on every input \(N\) with \(1\le N\le M\), each under its own clock \(2^N\).

The numerical size of a competing output is unrestricted up to the clock floor. Moderate lengths \(\log_2 b<M^{16}\) and very long lengths \(M^{16}\le\log_2 b\le 2^M\) together cover every clock-feasible base.

---

## 3. Forcing parameters and the upper bound

For each \(k\ge 256\) set

\[
\ell_k=\lfloor k/16\rfloor,\qquad
d_k=2^{\ell_k}+u_k,\qquad
0\le u_k<2^{\ell_k},
\]

\[
q_k=\lfloor k/2\rfloor+1,\qquad
h_k=\lceil\log_2(4k)\rceil.
\]

The source consists of independent fair bits for the payloads \(u_k\) and for a background binary expansion. In the background, force zeros in positions

\[
j d_k+1,\ldots,j d_k+h_k,\qquad 1\le j\le q_k,
\]

counted from one after the binary point, taking unions on overlaps. Infinitely many forced zeros keep the terminating-expansion convention even at a dyadic point.

Through position \(P\), a window can meet the prefix only if \(k\le 16\bigl(1+\lfloor\log_2 P\rfloor\bigr)\). Indeed \(\ell_k\ge k/16-1\), so \(k>16(1+\log_2 P)\) forces \(d_k\ge 2^{\ell_k}>P\). The number of forced bits therefore satisfies

\[
H(P)=\sum_{256\le k\le 16(1+\lfloor\log_2 P\rfloor)} q_k h_k=O\bigl((1+\log P)^3\bigr),
\]

uniformly in the payloads. A finite prefix of \(x\) is a function of finitely many source bits.

### 3.1 Planted failure at length \(k\)

Fix \(N=k\ge 256\) and the base \(b=2^{d_k}\). For each time \(1\le i\le q_k\),

\[
\bigl\{2^{i d_k}x\bigr\}<2^{-h_k}\le\frac1{4k},
\]

because the next \(h_k\) bits of \(x\) after position \(i d_k\) are zero and \(2^{h_k}\ge 4k\). The \(q_k\) observations at times \(1,\ldots,q_k\) therefore lie in the initial interval \([0,1/(4k))\). The star excess on that interval is at least

\[
\frac{q_k}k-\frac1{4k}.
\]

If \(k\) is even this equals \(1/2+3/(4k)\). If \(k\) is odd this equals \(1/2+1/(4k)\). In both cases the excess is strictly larger than \(1/2\). Instantaneous star fails, hence all four scans fail.

At \(k=256\) one has \(\ell_k=16\), \(q_k=129\), \(h_k=10\), and \(2^{10}=1024\ge 4\cdot 256\). The integer form of the strict excess is \(4q_k>2k+1\), and \(4\cdot 129-512-1=3>0\).

### 3.2 Decoder length and time

On input \(N\), a fixed decoder reads exactly \(\ell_N\) payload bits, retaining leading zeros, prefixes a one to recover \(d_N\), and writes the canonical word consisting of a one followed by \(d_N\) zeros. That word is the binary expansion of \(2^{d_N}\). The payload length is known from the free input \(N\), so the program length is \(\ell_N+O(1)\).

The integer \(d_N\) satisfies \(d_N<2^{\ell_N+1}\le 2^{N/16+1}\). A multitape decrement loop that writes one zero per decrement, with an \(O(N)\)-bit counter, costs \(O(N\,2^{N/16})\) steps including output. After the stipulated simulation overhead the run still costs \(O\bigl(N^2 2^{N/16}\bigr)\) steps, which is eventually smaller than the clock \(2^N\). Direct numerical comparison of a crude envelope \(T=N\cdot 2^{N/16+1}\) and \(T\log_2(T+2)\) against \(2^N\) already holds at \(N=256,512,1024,2048\).

The decoder never computes the selected source. Existence of a successful program of length \(\ell_N+O(1)\) uses only that the selected payload is a legal program suffix. Therefore

\[
\limsup_{N\to\infty}\frac{C_x^t(N,1/2)}{N}\le\frac1{16}
\]

for instantaneous star, hence for all four scans.

A literal copy of the planted base would cost \(d_N+O(1)\sim 2^{N/16}\) bits and is irrelevant to the upper bound. The decoder pays only for the stride identity.

---

## 4. Competing outputs: the lower-bound cutoff

At observation length \(M\) set

\[
f(M)=\lfloor M/16\rfloor-\lceil\sqrt M\rceil,
\]

and take the empty set when this cutoff is negative. Collect every valid output of every program of length at most \(f(M)\), run on every input \(1\le N\le M\) for at most \(2^N\) steps. There are at most \(M\cdot 2^{f(M)+1}\) such programs. Each clock-feasible output satisfies \(\log_2 b\le 2^M\).

For every real \(r<1/16\), one has \(f(M)\ge rM\) for all sufficiently large \(M\), because \(\lceil\sqrt M\rceil/M\to 0\) and \(\lfloor M/16\rfloor/M\to 1/16\). The same inequality holds at every later length \(M'\ge M\). Thus a uniform lower bound \(C_x^t(N,1/2)>f(N)\) for large \(N\), proved by forbidding every length-\(M\) extreme failure on the competing set, yields \(\liminf C_x^t(N,1/2)/N\ge 1/16\).

The construction of \(x\) makes the complementary event rare: the competing set has no instantaneous extreme failure at length \(M\), for every large \(M\). Instantaneous star and extreme at horizon \(N=M\) are then impossible for programs of length at most \(f(N)\). Persistent star and extreme at horizon \(N\) are impossible as well, because a later witnessing length \(M\ge N\) would place the same output in the competing set at that \(M\).

This is the point at which every competing output must be counted. A short program may ignore the planted list and print an unrelated base. A short program run on an earlier input may name a base that first fails after the original horizon. Both families sit inside the union over \(N\le M\).

---

## 5. Moderate outputs, \(\log_2 b<M^{16}\)

Truncate \(x\) to \(P=M^{17}+10\) bits. For \(i<M\) and \(\log_2 b<M^{16}\),

\[
b^i\cdot 2^{-P}<2^{(M-1)M^{16}-M^{17}-10}<2^{-10}<\frac1{128}.
\]

Each truncated sample therefore lies at circular distance less than \(1/128\) from the true sample.

Suppose some base fails extreme discrepancy at length \(M\) and tolerance \(1/2\). Some circular arc of length \(v\) then has sample fraction strictly larger than \(v+1/2\). Round the arc outward to a grid of mesh \(1/64\) and enlarge each end by \(1/128\). The true hits map into the enlarged truncated arc. If \(v_{\mathrm{enl}}\) is the enlarged length, then \(v_{\mathrm{enl}}\le v+3/64\), so the truncated fraction on that arc is strictly larger than \(v_{\mathrm{enl}}+1/2-3/64\). The finite truncated test therefore covers every true moderate failure.

Return to true samples by a further enlargement of \(1/128\) on each end. The true excess on the twice-enlarged arc is strictly larger than \(1/2-4/64=28/64\). Split the \(M\) times into six residue classes. At least one nonempty class has the same excess. Along a fixed residue the first digits in base \(b^6\) are independent and uniform under Lebesgue measure, because the starting point \(\{b^r x\}\) is a translate of the uniform point and the cylinders have equal length. Cover the arc by intersecting digit cells. The covering length exceeds the arc length by at most \(2/b^6\). For every integer \(b\ge 2\) one has \(b^6\ge 64\), so the covering cost is at most \(2/64\). The resulting Bernoulli deviation is therefore at least \(26/64\).

Hoeffding’s bound for independent Bernoulli trials of mean \(v\) gives probability at most \(\exp(-2nz^2)\) for an upward deviation of size \(z>0\). The smallest residue class has size at least \(\lfloor M/6\rfloor\). Conditional on any forcing schedule, each length-\(P\) word has probability at most \(2^{H(P)}\) times its fair probability. The number of grid arcs of mesh \(1/64\) is at most \(65^2\). Hence one moderate base has finite-event probability at most

\[
6\cdot 65^2\cdot 2^{H(P)}\exp\Bigl(-2\bigl(26/64\bigr)^2\lfloor M/6\rfloor\Bigr).
\]

The exponential rate in this bound is

\[
\frac{2(26/64)^2}6=\frac{169}{3072}\approx 0.055013.
\]

The competing program rate contributes at most \((\ln 2)/16\approx 0.043322\). The rational comparison \(169/3072>7/160\) and the bound \(\ln 2<7/10\) give a strict margin. After multiplication by \(M\cdot 2^{f(M)+1}\) and by the polylogarithmic factor \(2^{H(P)}\), the moderate union remains exponentially small in \(M\) and is summable.

Closed enlargements do not affect a continuous law. The same truncated prefix is used later for the normality tests, so the domination factor \(2^{H(P)}\) is common to both families.

---

## 6. Very long outputs, \(M^{16}\le\log_2 b\le 2^M\)

Set \(s=\lceil\log_2 M\rceil+4\) and \(n_i=\lfloor i\log_2 b\rfloor\) for \(1\le i<M\). Use the blocks

\[
B_i=(n_i-s,n_i+s]\cap\mathbb Z.
\]

Successive centres differ by at least \(M^{16}-1\), while \(s=O(\log M)\), so the blocks are disjoint for large \(M\). Call a block touched when it meets a forced window. Ignore time zero, and count every touched observation as a possible hit.

Condition on the schedule. For an untouched block, reveal the prefix through position \(n_i-s\), then the next \(2s\) bits. After scaling by \(b^i\), the parent interval has length at least \(2^s\) and each child has length at most \(2^{1-s}\), because \(2^{n_i}\le b^i<2^{n_i+1}\). Declare a possible hit when the closed child cell, reduced modulo one, meets the closed target arc. Conditional on the prefix the child is uniform. Successful children project into the arc enlarged by one child length on each side, contributing at most \(4\cdot 2^{-s}\) of extra length. A partial wrap of the parent costs at most another \(2^{-s}\). The conditional hit probability is therefore at most

\[
p+5\cdot 2^{-s}.
\]

The choice of \(s\) gives \(2^s\ge 16M\), hence \(5\cdot 2^{-s}\le 5/(16M)<1/M\), and the conditional probability is at most \(p+1/M\). Previous possible-hit decisions depend only on the earlier prefix, so the estimates iterate without independence of the actual samples.

Cover extreme failure by circular grid arcs of mesh \(1/M\). Outward rounding changes length by less than \(2/M\). If \(c\) counts time zero and the touched blocks, every true failure produces some grid arc of length \(p\) with more than \(Mp+M/2-2\) possible hits, including the \(c\) automatic ones.

For a fixed arc, apply the conditional moment bound with tilt \(1/4\). The elementary inequality \(e^{1/4}-1<2/7\) holds, since \(e^{1/4}-1\approx 0.284025\) and \(2/7\approx 0.285714\). The Chernoff exponent is at most

\[
-\frac{Mp+M/2-2-c}4+\frac27(M-c)\bigl(p+1/M\bigr).
\]

The expression is affine in \(p\). Evaluating the endpoints \(p=0\) and \(p=1\) bounds the probability by

\[
e\cdot\max\bigl\{\exp(-M/8+c/4),\ \exp(-5M/56)\bigr\}.
\]

The second endpoint has a nonpositive coefficient of \(c\). The linear loss in \(c\) at the first endpoint is what permits interference from a planted scale \(k\) close to \(M\). Direct expansion of the two endpoint exponents confirms the comparison for \(16\le M<80\) and every admissible \(c\).

---

## 7. Touched scales, collisions, and the long-output union

A touch at length \(M\) forces the window index to satisfy \(j d_k\le M 2^M+s\). If \(k>32M\), then \(\ell_k\ge 2M\) and \(d_k\ge 2^{2M}>M 2^M+s\) for \(M\ge 256\). Thus only \(k\le 32M\) can touch. The forcing range then gives \(j\le q_k\le 16M+1\le 32M\), and \(h_k=\lceil\log_2(4k)\rceil\le s+3\).

Set \(R=4s\). A touch implies

\[
\bigl|i\log_2 b-j d_k\bigr|\le R.
\]

For a long output one also has \(d_k\ge M^{14}\): the comparison \(i\log_2 b\ge M^{16}\) and \(j\le 32M\) give \(d_k\ge(M^{16}-R)/(32M)\ge M^{14}\). One window meets at most one block.

Pay once, across all bases, for the event that two distinct scales touch the same base. Elimination of \(\log_2 b\) produces

\[
\bigl|i' j d_k-i j' d_{k'}\bigr|\le 2MR.
\]

For fixed indices, condition on \(d_k\). The independent integer \(d_{k'}\) then has at most \(4MR+1\) admissible values, while its range has size at least \(M^{14}/2\) whenever it can reach \(M^{14}\). The six indices each range through at most \(32M\) values, so the collision probability is at most

\[
(32M)^6(4MR+1)\cdot\frac2{M^{14}}.
\]

The radius satisfies \(R\le 4M\) for \(M\ge 256\), and the displayed quantity is at most \(2^{36}M^{-6}\). This term is summable and is charged once per \(M\), before any union over programs.

Off the collision event, either no scale touches and \(c=1\), or a single index \(k\) touches and \(c\le 1+q_k\le k/2+2\). For fixed \(b\) and \(k\), the union over \(i<M\) and \(j\le 32M\) gives touch probability at most

\[
M\cdot(32M)\cdot(2R+1)\cdot 2^{-\ell_k}.
\]

The schedule is independent of the fair background. Integrate the long-output tail against this touch probability. In the first endpoint of the Chernoff bound, the combined cost is at most a constant times

\[
2^{-k/16}\min\bigl(1,\exp(-(M-k)/8)\bigr).
\]

If \(k\le M\), the inequality \(\exp(-1/8)<2^{-1/16}\) yields a product at most \(2^{-M/16}\). If \(k>M\), the probability is capped at one and \(2^{-k/16}<2^{-M/16}\). The second endpoint \(\exp(-5M/56)\) is smaller than \(2^{-M/16}\) even without a touch penalty, because \(5/56>(\ln 2)/16\). The no-touch case \(c=1\) is likewise smaller than \(2^{-M/16}\).

Summing over at most \((M+1)^2\) grid arcs and at most \(32M\) indices therefore costs a polynomial in \(M\) times \(2^{-M/16}\) per long base. After the union over at most \(M\cdot 2^{f(M)+1}\) programs, the remaining factor \(2^{-\lceil\sqrt M\rceil}\) dominates every polynomial. The long-output contribution is summable.

The estimates use only the inequality comparison of real logarithms with the discrete windows. No decision procedure for equality of logarithms is required.

---

## 8. Absolute normality and the exact limit

The moderate union alone does not force discrepancy to tend to zero in every fixed base. For each \(2\le b\le M\), truncate at the same \(P\), use grid size \(G=\lceil M^{1/8}\rceil\), and forbid a positive circular grid excess above \(8/G\) on the truncated samples. For large \(M\), the truncation error scaled by \(M^M\) is smaller than \(1/G\). Transfer to fair true samples by enlarging each end by \(1/G\), split residues modulo \(G\), and read first digits in base \(b^G\). The digit cover adds at most \(2/2^G\le 2/G\). The resulting probability is at most

\[
M(G+1)^2 G\cdot 2^{H(P)}\exp\bigl(-2(4/G)^2\lfloor M/G\rfloor\bigr)
\]

per length. The exponent has magnitude at least \(2M^{5/8}\) for large \(M\), since \(G\le 2M^{1/8}\) and \(\lfloor M/G\rfloor\ge M/(2G)\). Direct evaluation at \(M=256,512,1024,4096,10^6\) already places the exponent above \(2M^{5/8}\). The contribution is summable.

Conversely, every true positive arc excess above \(12/G\) survives enlargement by \(1/G\) on each side and outward rounding to this grid. Every fixed base therefore has discrepancy tending to zero, and \(x\) is absolutely normal.

All forbidden events are finite unions of cylinders in the source bits. Their probabilities are effectively summable. Choose a computable start past which the remaining sum is less than \(1/2\). Interleave background bits and payload bits in a computable order. Given a finite prefix, compute the conditional sum of the forbidden probabilities from that start: finite terms are rational by exhaustive enumeration of the relevant cylinders, and the unconditional tail multiplied by \(2\) to the prefix length bounds the remainder. The parent sum is the average of its two child sums. Choose a child whose sum stays below \(1/2\), preferring the left child on ties. The resulting source is computable. No forbidden cylinder can occur, because membership would eventually contribute a conditional term equal to one. The bound on \(H(P)\) then computes \(x\) to every precision. The timed decoder never runs this selection.

For every \(r<1/16\), one has \(f(M)\ge rM\) at every large \(M\). A program of length at most \(rN\) that finishes by time \(2^N\) and whose output fails extreme discrepancy at some \(M\ge N\) would have triggered a forbidden event at that \(M\). Therefore

\[
\liminf_{N\to\infty}\frac{C_x^t(N,1/2)}{N}\ge\frac1{16}
\]

for persistent extreme, hence for all four scans. Combined with the decoder upper bound, the four costs have common limit \(1/16\).

The comparison with the typical rate uses \(I(d)\ge 2d^2\), so \(I(1/2)\ge 1/2\) and \(a(1/2)\ge 1/(2\ln 2)\approx 0.7213\). The value \(1/16=0.0625\) is strictly intermediate. Unrestricted cost is bounded by the Phase 96 Description search that names a base with all positive-time samples in \((0,1/N)\), available for every computable irrational once \(N>2/(1-\varepsilon)\).

---

## 9. Controls

The following checks were replayed or recomputed on the frozen base revision. They are finite controls only.

| Control | Result |
| --- | --- |
| Resources verifier, isolated interpreter | `slots=65472`, `payload=16`, `forced_hits=129`, `closed_cell_cases=32`, `paired_contacts=16786`, `tilt_endpoints=16512`, earlier-output persistence trace, corruption rejections, exit status 0 |
| Planted excess at \(k=256\) | \(\ell=16\), \(q=129\), \(h=10\), \(2^{10}\ge 1024\), \(4q-2k-1=3>0\) |
| Moderate entropy margin | \(169/3072>7/160>(\ln 2)/16\) |
| Long-output cell budget | \(5\cdot 2^{-s}\le 1/M\) at \(M=256,1000,10^6\) |
| Chernoff endpoints | both endpoint comparisons hold for \(16\le M<80\) and every \(c\le M\) |
| Touch combination | \(2^{-k/16}\min\bigl(1,\exp(-(M-k)/8)\bigr)\le 2^{-M/16}\) for \(256\le k\le M<400\) |
| Decoder clock | crude \(O(N 2^{N/16})\) envelope, after a \(\log T\) simulation factor, remains below \(2^N\) at \(N=256,512,1024,2048\) |
| Normality exponent | truncated grid exponent exceeds \(2M^{5/8}\) at the five lengths listed in §8 |
| Persistence toy | the Resources trace in which base 4 is returned on input 5, passes at length 6, and fails at length 7; a check of input 7 alone misses that earlier output |

The finite verifier does not compute unrestricted minima, does not select the infinite source, and does not establish the limit \(1/16\).

---

## 10. Strongest objection

The strongest objection is that a program of length much smaller than \(N/16\) might still succeed by naming a competing base, not the planted power of two. The competitor may be unrelated to the forcing list, may be far larger than any natural-order winner, may be printed by a program run on an earlier input, and may first fail at a later length \(M>N\). A lower bound that only protects the planted bases, or that only inspects programs run on the current input, would not determine the description rate.

The reconstruction answers that objection by placing every clock-feasible output of every program of length at most \(f(M)\), from every input \(N\le M\), into one predetermined finite set, and by covering that set with moderate tests, long-output possible-hit tests, a once-per-length collision event, and the fixed-base normality tests. Persistence is handled by repeating the same union at every later observation length. The planted decoder supplies the matching upper bound, so the rate cannot sit strictly below \(1/16\) either.

A secondary objection is reuse of a planted window at a much later length. Forcing only just over half the sample, \(q_k=\lfloor k/2\rfloor+1\), keeps the automatic-hit count \(c\le k/2+2\). The first Chernoff endpoint then still decays like \(2^{-k/16}\exp(-(M-k)/8)\), which is at most \(2^{-M/16}\). Forcing nearly all observations at length \(k\) would destroy that comparison.

---

## 11. First unsupported step

The rate comparison itself is supported by the estimates above, once the reference-machine conventions of §1 are granted.

The first step that this pass does not expand to a fully evaluated numerical onset is the selection start \(M_0\): the least computable length past which the sum of all forbidden probabilities is strictly less than \(1/2\). Summability follows from the moderate margin, the long-output factor \(2^{-\lceil\sqrt M\rceil}\), the collision bound \(2^{36}M^{-6}\), and the normality exponent of size \(2M^{5/8}\). An explicit integer \(M_0\) is not extracted here. That omission affects only the effectivity constant of the selected source. It does not change the limsup, the liminf, or the value \(1/16\).

A second unexpanded item is the internal constant in the stipulated simulator budget \(O((T+1)\log_2(T+2))\). Any fixed multiple still fits the clock \(2^N\) for the decoder envelope \(T=O(N 2^{N/16})\). The lower bound does not use the simulator.

---

## 12. Scope

The reconstructed rate is the clocked rate at \(\varepsilon=1/2\) and \(t(N)=2^N\) for the GF-696 witness, on the reference machine, for all four scans. The same construction does not by itself give an intermediate limit under a polynomial clock: the decoder writes about \(2^{N/16}\) output bits and cannot finish in polynomially many steps. It does not assert the natural-order entropy law for this second point. Machine changes that add a fixed header shift finite costs by \(O(1)\) and preserve the rate. A general same-clock invariance claim for arbitrary optimal machines is a separate comparison.

No claim is made for any classical constant on the permanent benchmark roster. Finite digit statistics are finite measurements only.
