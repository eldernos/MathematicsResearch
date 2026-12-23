# Phase 85 C recheck 1 · Common labels

**Verdict — incomplete as written.** The simultaneous marginal theorem,
the countable extension, rational descent and restoration with a witnessed
disagreement **pass as Paper proofs**. The first remaining false implication
is the nonempty progression assertion in [Common §3(d)](../../notes/phase85/Common/README.md#L141).
It affects the stated finite range of the proof of Lemma 3.1. The same
constants work with the one-line empty case below. The limits for fixed
bases already use only late shells. The claim that Mixed covers the
marginal tests at every nontrivial stage is **refuted** at stage 216.
Eventual coverage passes. Neither issue requires a change of law.

Fix a compact real set of upper box dimension zero, adjoin zero and take
the common schedule before drawing the permutations. Almost surely one
labelling gives infinite, uniformly density-zero classes. After the draw,
each source may use its own bounded nonconstant integer pattern and any
translate in that set. The resulting weighted subsums of the ln 3,
ln 2 and paired Machin series are each absolutely normal, as are the analogous logarithmic
subsums for any countable list of integer ratios at least two. Uniformity
fixes base, character, height and a pair of disagreeing labels. The
rational-image conclusion below concerns the three designated sources.

## Scope and decisions

I started from clean `b83961d9c6f6ab80e481ed78430ec641bb8cd614`.
The [Common](../../notes/phase85/Common/README.md) and
[Mixed](../../notes/phase85/Mixed/README.md) directory trees are
`84839c6466ec4b3b11df2f3085a44e3a756c9093` and
`fd11196fced3acbcaeb4f22493bf3f64f10bc16b`. I compared the integrated
text with `cffdd1c7e03fdb27835d79eee46372ac6662b8aa` and
`886c6cae3bd29a65bad0a7a1a8eb45eed9d21ae2`. Only the README differs in
Common from the former. Relative to the latter, §7 retains the revised
forecasts and scoring, with integration edits at lines 295, 356, 558
and 566. Mixed now explicitly consumes both fields of the Machin code.

This is a fresh independent Codex AI recheck against the
[dispatch](../../docs/phase85-dispatch.md), [brief](../../docs/phase85-common-series.md)
and [first review](C-review.md). Cross-model review is not independent
human peer review. The separate §7 bit-complexity review, Lean verification
and benchmark changes are outside this report.

| Obligation | Decision |
| --- | --- |
| C1 and Lemma 2.1 | Passed for the common schedule and exact stride. See the stride qualification below. |
| C2 | Passed asymptotically. Finite proof needs the empty case and a correction to the reset description. |
| C3–C4 | Passed, including the compact countable case. |
| C5 | Passed with the restrictions now in §5.1. |
| C6 | Common event passed. Mixed supplies its own joint proof. |
| C7 | Proposition 7.1 and the zero-background linear marginal restoration for both searches passed. The stagewise D comparison failed. No bit-cost verdict. |
| C8 | Endpoint, thinness and uniformity exclusions stand. |
| §9 | Finite replay passed in both modes. Scope and tolerances below. |

## 1. Geometry and oscillation

Each full block contributes one copy per active label and the remainder
at most one. Splitting at $\lfloor r/2\rfloor$ gives the printed bound
by two geometric sums. The preceding full shell supplies the lower order
for each fixed label. In §8 line 572 a class can occur **in** its first
eligible shell. It has no earlier occurrences, which suffices for the
late-disagreement argument.

At retained starts $q^s\le N\le l+1$. Summing the geometric majorant
beyond $u$ and $l$ and using $b^n=q^{s+B+\theta}$ gives respectively
$T_q q^{2-K}$ and $T_q q^{2+2K}$. For $j>q$ the latter becomes
$T_j q^{2+2K}(q/j)^l$. The signed pair stays together in the head.
Inside the block its common sign only conjugates the sum, its remaining
sign is $(-1)^i$ and the relative correction is at most $(5/239)^N/4$.
For the logarithm option at 5 use positive signs throughout, as at any
other logarithmic radix. Rounding to the next block start loses at
most $w-1$ slots, leaving room by $2w-1\le K$. The two edge charges
apply to every prefix. At radix 16 the nine even centres for $N+400$
each carry eight starts, confirming 72 rather than the triple's bound 54.

**Finite mesh repair, lines 141–145.** Take $q=2,r=8,N=6561,K=3$
and $b=3\cdot2^{6500}$. Then $s=12$, (G) holds and
$6501.5<\alpha<6501.6<N$. Only $n=2,3$ occur. Neither $k=1$ nor
$k=2$ can be within $2/81$ of an even integer after multiplication
by $\alpha$. Thus every pigeonhole choice has $k\ge3$, $\Delta>2$
and some residue has no samples. The assumption $N\ge\alpha$ does
not give $\alpha/\sqrt N<2$.

For an empty residue simply charge the whole integral, at most
$2K^2\le\Delta K^2$. Equivalently omit empty residues in the upper
sum. For a nonempty residue the initial gap and clipped final cell
cost at most $2\Delta K^2$ together. A negative slope gives the exact
reset value **equal to the left limit** and different from the right.
Marking the cell starting there is correct. The at most $a+1$ marked
cells give the remaining jump cost. Thus the printed $(a+3)K^2$ in
the bracket suffices. For fixed base all grids are nonempty eventually.

The model error follows by summing $q^{2i}$ after the denominator and
secondary-term replacements. Distinct integral frequencies give squared
mass at most $K$ per unit period. For $a\ge4$ the derivative lower
bound $a/(12q)$ and at most $1.5a$ pieces give $18qD_\delta K$.
For $a<4$ the stationary interval costs $18K^{3/2}$ and at most six
other pieces cost $18qD_\delta K^{3/2}$ together. Smooth variation
multiplied by $\Delta$ uses $\Delta(1+a)\le(\alpha+4)/\sqrt N$.
This recovers $C_3$ with the cell charge above. Summing by $k/\Delta=N/\alpha$
and rounding both ends gives the coefficients 60 and $15\sqrt3<26$.
The supremum in §6 must retain a fixed annulus even for integer
frequencies. The argument uses one frequency throughout a shell.

## 2. One event and the nonlinear transfer

The common tail infimum increases to infinity and is eventually bounded
by both entries at $r$. Hence $K=o(r)$ and $K(H_r+r+1)=o(N)$.
For each fixed maximum radix $Q$ choose $d$ with $5^{3^d}\ge Q$.
The finer net costs at most $H_{r+d}$ and
$K_rH_{r+d}\le K_{r+d}H_{r+d}=o(N)$. This works separately for each
fixed list, with no uniform onset in $Q$. The counterexample at 63 and
64 gives the stated envelopes $(24,15,10)$ and $(25,16,10,4)$.
The repaired $\max(3,J)$ goes from 3 to 4 and is bounded by each
fixed envelope once $J\ge\max(i,3)$. The old width drop invalidated
the active-label assertion, without disproving density zero.

Mixed §1 uses exactly the same internal net, schedule, initial label,
slots, permutations and ordered remainder. Both filtrations reveal a
whole block at its first slot. For $L=K$ the clocks and retention agree.
Intersecting the resulting full-measure events is legitimate. Mixed
§§2–5 independently handle the faster heads, minimum surviving radix,
product affine space and filtered blocks. For its periodic extension
$K=o(r)$ handles each fixed $L=MK$ before taking $M$ to infinity.
The exhaustive linear schedule in Common §7.3 lacks this last property.

For a deterministic restriction the mode and witness are fixed for the
shell. Before exposing other positions the remaining subset is uniform,
and conditional on that subset the witness is uniform in it. The two
inclusion probabilities give the correction
$(w-d)(1-|M|^2)/(d(w-1))\le1/d$. This proves (4.1) after averaging,
without interchanging a maximum and a sum. The stride separates upper
and lower fields. Each endpoint finishes exactly one progression prefix
of length at most $N/K$ on late shells. Four signed components at
threshold $\varepsilon N/(\sqrt2 p)$ give (4.2). Union over finite
restrictions and the net precedes any post-selection. Summability,
countable intersection and $\sum_{r\le R}3^r\le3\alpha M/2$ then give
Theorem 4.1. The net and tail errors vanish uniformly in the stratum.

For §5 fix the countable real field containing all totals first.
[LS-42 §§4–6](../../notes/phase84/Transfer/README.md) applies with total
templates rerun on this law and restriction cost $dw\log(2H+1)$ for
bounded integer columns. The modal count in line 235 is **at least**
$w/(2H+1)^d$. With $R=X_{N-1}$ the tail starts at $N$.
Multiplying $DT_q q^{1-N}/N$ by the scaled increment and Hessian bound
gives $JD^2T_q^2 q^{3-N+2K}/N$. Keep $f(X_l)$ exact. A gap $\eta$
at the realized point becomes at least $\eta/2$ at the frozen gradient,
hence at least $\eta/4$ for one witness against the mode. Apply this
pathwise after the centered estimates, with no conditioning on the gap.

A rational left inverse lifts the least-degree relation over the fixed
field. Its nonzero partial cannot vanish at the point by minimality,
contradicting unit phases at zero background. Thus a denominator
nonzero on the affine space as a polynomial stays nonzero. A nonconstant
restricted fraction has a nonzero partial by coprimality in characteristic
zero. Its numerator survives by the same independence. A positive
dyadic cutoff below the denominator modulus makes the total splice
locally exact. Rank zero has no nonconstant test. The real-column and
free-translation counterexamples are excluded. The complementary-pair
converse now correctly uses unequal-row cancellation on the common event.

**External inputs checked on 2026-12-22.**
[Zhao, MIT 18.226, Fall 2022, Theorem 9.2.8](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf#page=4)
gives the required one-sided exponent $-s^2/(8j)$ for steps bounded
by two. Kuipers and Niederreiter, *Uniform Distribution of Sequences*
(Wiley, 1974), [Ch. 1, Theorem 6.2](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=64)
tests all nonzero integer rows. Continuous bounds on word intervals
give the frequency statement. For §8 any nonzero row on the positive
powers of the varying base has an irrational nonconstant coefficient
when the multiplier is irrational, as required by
[Theorem 3.2](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=43).
The single $n=0$ term costs at most one. For unbounded multipliers
the finite simultaneous approximation also follows by pigeonholing
multiples in a finite grid.

## 3. Restoration and integration with §7

Proposition 7.1 passes for the retained starts and a fixed stratum.
The finite conditional average freezes the lower straddler, resamples
all blocks starting in the window and reads the upper one through $u$.
The modal witness yields exactly the annulus in Proposition 7.1
and the bound (4.1). A zero restriction instead has $Z=A=1$ and costs the entire
retained count. Constant restrictions may be scored. Line 356 should
say that every listed test receives **centered control**. Cancellation
after restoration requires disagreement or the separated derivative.
A constant template returning zero already rules out an unrestricted
normality reading.

The revised rational squared score permits exact comparison in §7.3.
The source box and cutoff in §7.4.4 give turn error below $1/D$,
including on clock 5. At 216 the projection offsets are 30, 19, 14.
The phase allowance $13/D$ gives $130N/D$ per centered prefix and
$260N/D$ for two comparisons. The stage-18 count uses
$3.2r+r^3/72<r^3/40$ there and thereafter. In §7.4.5 undoing every
choice after the lower cut in the subtracted mean is essential.
Averaging children recovers the parent. At most $9K$ affected starts
give $36K$ change per pair and the displayed quadratic increment.
The grid bound from this potential is for **surrogate** sums. True
prefixes include the conversion error in line 519. This checks how
restoration is used, independently of the cost analysis.

**Required comparison corrections.**

* Lines 17, 281 and 332 conflate admitting a radix with admitting a
  test. At $r=216$, $K=6,w=2$, Common includes the projection at
  $q=b=5,h=1,d=1,V=(0,1)$. The [Mixed parser](../../notes/phase85/Mixed/README.md#L546)
  receives strings of length at most seven. A nonzero output needs
  both polynomials nonempty because $g_a(0)=0$. Even allowing zero
  coefficients, each needs two bits for a positive term count, one
  for a coefficient and one exponent bit. Endpoint count and cutoff
  take another two bits, so at least ten are needed. Malformed strings
  give zero. Thus every D template at this stage is zero. Keep only
  eventual coverage for fixed tests, absorbing the character into the
  numerator and encoding the source endpoint. No stagewise containment
  or equality of scores follows. Line 524 should end after identifying
  the selector used. Distinct output functions remain unproved.
  The same qualification applies to [the earlier comparison](C-complexity.md#L186).
* Line 402 conflicts with Lemma 2.1(7) and the fixture.
  $2^{40}>5^{17}$ at $K=5$. The sufficient power comparison fails
  only for 3 and 4 among $K\ge3$, since $2^8>5^3$. Distinguish this
  from actual nesting. At $K=3$ even rounding forces
  $B_{n+24}-B_n\ge10>9$ despite failure of that comparison.
  The exact stride in (4.2) is unaffected.
* Line 366 should exclude only the **current** remainder. Later
  histories include it as in lines 409–415. Line 409 should say
  through $u_n$ inclusively, which matters for odd $K$. The sum in
  line 452 uses ordinal positions in the retained list, as line 476
  specifies.

## 4. Finite evidence and Hail receipt

I streamed the exact checker blob from the reviewed commit via SSH
with BatchMode to an isolated temporary directory on Hail under umask
077. I compared the two outputs with cmp and compared the returned
bytes against the committed LF fixture. The exit trap removed the
temporary files and directory. Linux 7.0.0-43-generic x86_64,
Python 3.14.4, standard library, no input files. Both runs completed
without diagnostics. The checker uses explicit exceptions under optimization.

| Command | Exit | Wall seconds | Checks | Failures | Bytes |
| --- | --- | --- | --- | --- | --- |
| `python3 -I -B checker.py` | 0 | 12.830 | 698,862 | 0 | 4,907 |
| `python3 -I -B -O checker.py` | 0 | 12.821 | 698,862 | 0 | 4,907 |

* [Checker](../../notes/phase85/Common/checker.py), 39,502 bytes, SHA-256 before and after
  `5e21820a3e405e022aaa0f5f4b0c0fd28d407fa19b4d113ce80d804ea936343e`
* [Fixture](../../notes/phase85/Common/expected_output.txt) and both outputs, 24 LF lines, SHA-256
  `c5ee98c6164cca66a8dafcc081404d940d51d6d6a8f8ed6b6dbe0e8581f454ca`

**Implementation and finite assertions verified within these limits.**
The repaired weight test divides by $1-\rho_m$ for Machin. The endpoint
comparison uses 260-digit arithmetic, arctangent stopping threshold
$10^{-250}$ and upper slack $10^{-240}$. Its displayed values are
measurements. Independently, the positive tails exceed the first omitted
term and the absolute Machin residual lies between the first omitted
magnitude minus the next and the first alone, about
$[8.659,9.017]\cdot10^{-186}$. This confirms the claimed strict margins.

The schedule checks reach 3000. Entry thresholds are sampled every
seventh stage from entry, with monotonicity supplying the rest.
The repaired diagonal loop checks each eligible stage once $J\ge3$.
The 144 geometry cases use exactly the four triples at line 93, three
sources and twelve bases. The 67,023 retained starts use integer power
cuts. Rejection and affected-count comparisons also use Decimal logs.
The tail inputs are checked, with the tail implications proved separately.
My independent integer checks on Hail reproduced the envelope transition,
72 affected starts, 751 and 1,105 zero-control starts and the endpoint
offsets. The checker tests the 5-clock obstruction at stages 5 and 6.
Mesh samples (135, at most four residues each) and midpoint estimates
(24) remain illustrations. The small partition shuffle uses seed 85.
The budget loops check majorants over 216–2000 and 18–700 respectively.

The toy has six free blocks, 64 leaves and 63 internal nodes for the CD
identity. The increment check uses four times the **global** maximum
affected count 42. Child tolerance is $10^{-9}(1+\Phi_0)$ with
$\Phi_0$ the first child's score. The three first-decision ties also
follow exactly by opposite centered forecasts. The exhaustive rankings
are floating-point observations. The toy computes no genuine selector.

**Additional exact control on Hail.** I compared rational forecasts
with exhaustive completion using Python fractions on an artificial
$N=27,K=8,w=2$ shell, projection $(0,1)$, earlier labels zero and
$h=1$. For $b=q=2,3,5$ take $n=48,47,46$ respectively. All give
$B=44,l=28,u=52$. Both cuts split blocks, at 27/29 and 51/53.
I used §7.4.4 with $D=16384,J=3,k=25$. For each of the 128 assignments
of the first seven blocks I summed the labelled slots through 52,
rounded the rational angle and subtracted the leaf average conditional
on the first bit. I averaged those centered leaves below each node.
Separately I selected the slot $29+4i-2b_i$ for each zero-based block
$i$ with swap bit $b_i$, omitted slots above 52 and recomputed the two
completion averages in §7.4.5. Both components agreed exactly at all
255 nodes per clock, including zero through depth one. This checks one
linear observation per source, without any claim about full lists or cost.

**Next check.** Recheck the empty-grid sentence and the comparison
qualifications against the example bases above and the seven-bit parser
at stage 216. Keep the existing fixed-base marginal and rational results
separate from any stronger finite-stage comparison or complexity verdict.
