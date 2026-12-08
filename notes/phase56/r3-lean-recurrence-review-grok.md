# R3-Lean-Recurrence review — Grok

**Reviewer:** R3-Lean-Recurrence-Grok (`grok-4.7 xhigh`), cross-provider read-only audit of the OpenAI lane.
**Author under review:** W3-Lean-Recurrence (`gpt-6.2-sol xhigh`).
**Reviewed:** [NormalityChecker/Phase56ClassicalRecurrence.lean](../../NormalityChecker/Phase56ClassicalRecurrence.lean) and [w3-lean-recurrence-sol.md](w3-lean-recurrence-sol.md), against the Wave III signatures in [w1-allbase-discrepancy-astra.md](w1-allbase-discrepancy-astra.md#6-lean-4-specification-for-wave-iii), [w2-ex-ternary-norm-carry-sol.md](w2-ex-ternary-norm-carry-sol.md#5-wave-iii-lean-specification), and [w1-w-wildcard-neon.md](w1-w-wildcard-neon.md#7-wave-iii-lean-4-formalization-spec--remaining-open-questions).

**Provenance.** This is a cross-provider AI review. It is not independent human peer review, and it does not change any evidence label or benchmark status. The only file written for this review is this note.

## Verdict

**Accept.**

No Critical, Major, Minor, or Nit findings. The module has exactly seventeen public theorems. Each one states the Wave III claim it is named for, the proofs are non-vacuous on the recorded witnesses, and the kernel dependencies stay inside the standard three axioms.

| Check | Result |
| --- | --- |
| SHA-256 of `NormalityChecker/Phase56ClassicalRecurrence.lean` | `b85906ae18a7af4fb465cf2746015203b7257c4e1b31fbf8694ed6ed07ecada5` on the Windows workspace and on Hail (58,854 bytes) |
| Hail checkout | `~/phase38-full-gate`, Git `6feb54b15bc84bd15a0b4faca36d0ae255abe6eb`, Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` |
| `#print axioms` via `lake env lean --stdin` | exit 0; all 17 public theorems use only `propext`, `Classical.choice`, `Quot.sound` |
| Same command on the five public definitions | exit 0; the same three axioms |
| `lake env leanchecker NormalityChecker.Phase56ClassicalRecurrence` | exit 0, empty checker output |
| Worker non-vacuity file, replayed by `lake env lean --stdin` | exit 0, no diagnostics |
| Forbidden tokens | zero `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, `unsafe` |

`sorryAx` does not appear. `Classical.choice` is the choice used to pick a Farey center from a proved `Nonempty` witness inside the recurrence contradiction. It is reported by `#print axioms` and is one of the three permitted kernel axioms.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nits

None.

## 1. Discrepancy packing and squared-log divergence

`RadixHitWait`, `radix_gap_mass_of_wait`, `eventually_radix_gap_of_wait`, and `tendsto_radix_gap_of_all_waits` match the three signatures and the definition in the Wave III discrepancy specification, including the natural logarithm and the strict coefficient inequality.

The hit predicate is \(d_t=\lVert b^t(b-1)x\rVert\ge 1/(b+1)\) on the original orbit. The finite theorem assumes \(b\ge 2\), \(N\ge 2\), \(K\ge 1\), \(J\ge 1\), \(\eta>1\), \(C\ge 0\), and

\[
 \frac{\eta K+C}{\eta-1}\,\eta^J<N-1.
\]

Its conclusion is

\[
 \min\Bigl\{\frac{N}{(b+1)\,b^{K+1}},\ \frac{N-1}{2},\ KJ\Bigr\}
 \le N\bigl(1-D_N(x;b)\bigr),
\]

which is the specification’s packing bound with \(L_K=b^{-(K+1)}/(b+1)\). The schedule is \(t_0=0\) and \(t_{i+1}\) equal to a hit at or after \(t_i+K\). The \(J\) blocks of length \(K\) that end at \(t_1,\ldots,t_J\) lie in the prefix and are pairwise disjoint, because each restart advances the start by at least \(K\). The short-arc test uses the Phase 55 circle-distance lemma: two points of a half-open arc of length \(\ell\) are at distance at most \(\ell\), and a hit together with an interior point forces a predecessor displacement strictly below \(1/(b+1)\) once \(\ell<L_K\). The complementary count, when no adjacent pair lies in the arc, is at least \((N-1)/2\). Both comparisons are the ones in the specification. The proof passes the resulting arc cost through `interval_eq_arc_excess` and `sampleDisc_le_of`. `radixDiscrepancy_eq_sampleDisc` is definitional.

The eventual theorem says that every real \(A<1/(\log b\cdot\log\eta)\) is a lower bound for \(NG_N/(\log N)^2\) for all large \(N\). The argument inserts two floors with exponents \(u<v<1\) between \(\sqrt{A_0\log b\log\eta}\) and \(1\), so the product of the floors meets the coefficient while \(b^K\le N^v\) and \(\eta^J\le N^v\) still leave a positive power of \(N\) for the short-arc term, the pair term, and the waiting fit. The divergence theorem, given a wait of slope \(1+\varepsilon\) for every \(\varepsilon>0\), chooses \(T=\max(A,0)+1\) and \(\eta=\exp(1/(T\log b))\), then calls the eventual theorem at that frozen slope. Ridout is not invoked. The waiting family is an explicit hypothesis, as the specification requires.

The binary orbit of \(1/3\) is a hit at every index: \(\{2^p/3\}\) is \(1/3\) or \(2/3\), and both have distance \(1/3\) from \(\mathbb Z\). The replayed examples therefore supply a wait of every slope \(\eta\ge 1\) with additive constant \(0\). At \(N=20\), \(K=J=1\), and \(\eta=2\), the fit \(4<19\) holds and the packing theorem yields \(20(1-D_{20})\ge 1\). The same wait gives the eventual bound \(1/2\), since \(1/2<1/(\log 2)^2\), and it gives \(R_N(1/3;2)\to+\infty\).

## 2. Ternary carries and the two quadratic companions

Lean index \(n\) is the specification’s index. `wordCount 3 1 x d N` counts digit \(d\) on \(\{0,\ldots,N-1\}\).

The carry \(c_n=\lfloor 3^n(2x)\rfloor-2\lfloor 3^n x\rfloor\) equals \(\lfloor 2\{3^n x\}\rfloor\), so \(c_n\in\{0,1\}\) for every real \(x\) and every \(n\), including the carry into the integer part. The digit identity is \(e=2a+c_{n+1}-3c_n\) with \(a,e\in\{0,1,2\}\). The six admissible rows are exactly the specification’s rows: an upward flip is \((a,e)=(0,1)\) with \((c_n,c_{n+1})=(0,1)\), a downward flip is \((2,1)\) with \((1,0)\), and a constant carry excludes the companion digit \(1\).

Writing \(F_0\) for the number of upward flips, \(F_2\) for the number of downward flips, and \(M\) for the number of companion ones,

\[
 2F_0=M+c_N-c_0,\qquad 2F_2=M+c_0-c_N.
\]

Both identities hold at \(N=0\). The suffix form on every pair of endpoints is their difference, so it is the specification’s identity for the positions from \(K\) through \(N-1\). Because \(c_N-c_0\in\{-1,0,1\}\) and both sides of each identity are even, the smaller flip count equals \(M/2\) in natural division. Each upward flip is an \(x\)-digit \(0\) and each downward flip is an \(x\)-digit \(2\), so

\[
 \frac{C_1(2x;N)}{2}\le\min\bigl(C_0(x;N),C_2(x;N)\bigr).
\]

This is `ternary_min_outer_count`.

`ternary_outer_recurrence_iff` is the equivalence between recurrence of both outer digits of \(x\) and recurrence of the middle digit of \(2x\). A tail with no companion one has constant carry and then excludes either \(0\) or \(2\). Two successive companion ones have opposite orientations, because the carry is constant on the open interval between them and the second flip starts from the carry produced by the first. `ternary_full_alphabet_iff` adjoins recurrence of the middle digit of \(x\).

The companion identities are unconditional. With `goldenRatio` defined as \((1+\sqrt5)/2\),

\[
 2\cdot\texttt{goldenRatio}-1=\sqrt5,
\]

and \(2\sqrt2=\sqrt8\). Integer translation preserves `wordAt`, so full ternary recurrence of \(\varphi\) is equivalent to recurrence of its middle digit together with recurrence of the middle digit of \(\sqrt5\), and the same equivalence holds for \((\sqrt2,\sqrt8)\). The initial carries are \(c_0(\varphi)=1\) and \(c_0(\sqrt2)=0\), proved by comparing squares. The public selection rule then reads the outer digit of a companion one from the parity of the number of earlier companion ones: for \(\varphi\) the odd companion ones select \(2\) and the even ones select \(0\); for \(\sqrt2\) the odd ones select \(0\) and the even ones select \(2\).

The replayed \(1/5\) examples are concrete. The first ternary digit of \(1/5\) is \(0\), the first digit of \(2/5\) is \(1\), and \(c_1-c_0=1\). The selection theorem is what produces the digit \(0\), so that example is not a direct floor computation in disguise.

## 3. Sharp Farey multiplier

For every \(b\ge 2\), \(L\ge 1\), \(w<b^L\), and irrational \(x\), `exists_mul_word_recurrent_farey_sharp` gives an integer \(m\) with

\[
 1\le m\le b\cdot b^L-b-1,\qquad m<b^{L+1},
\]

such that the length-\(L\) word of value \(w\) occurs infinitely often in \(mx\). The displayed upper bound is \(b^{L+1}-b-1\). In base \(2\) it is \(2\cdot 2^L-3\). At \(L=1\) that value is \(1\).

The search bound before the endpoint reduction is \(M=b(b^L-1)\). On a Farey interval the gap is \(\max(u,v)\) when \(s+t=M+1\), and \(u+v\) when \(s+t\ge M+2\). The mediant step is used only after both one-step neighbors fall outside \(\{0,\ldots,M\}\), and those two failures already force \(s+t\ge M+2\). Thus the mediant is never charged the sum gap on the equal-sum branch. If the gap is strictly less than \(1/b^L\), some positive \(m\le M\) lands in the open cylinder \((w/b^L,(w+1)/b^L)\). Irrationality keeps the fractional part off the rational endpoints, and `wordAt` reads the half-open cylinder, so this interior hit is exactly the word \(w\). If every such \(m\) eventually avoids \(w\), every late shift has gap strictly greater than \(1/b^L\) and produces a Farey center. Along the orbit the center errors scale by exactly \(b\). In base \(2\) the cross-multiplied determinant is an integer of absolute value less than \(2\), and the two nonzero possibilities contradict the neighbor determinant identities. In every larger base the same determinant has absolute value less than \(1\). The only remaining possibility is exact scaling, which drives the error past the uniform bound \(b\,b^L\,s\,|e|<1\).

`wordAt_base_mul` is the one-place shift

\[
 \texttt{wordAt}\;b\;L\;((bm)x)\;n=\texttt{wordAt}\;b\;L\;(mx)\;(n+1).
\]

When the witness equals the endpoint \(M=b(b^L-1)\), the theorem replaces it by \(b^L-1\). That integer is positive, is strictly below \(b^{L+1}\), and is at most \(b\cdot b^L-b-1\). Every smaller witness is already at most \(M-1\). The shift moves each occurrence one index later, so an infinite set of occurrences remains infinite. A direct elaboration gives `wordAt 2 1 (2/3) 0 = wordAt 2 1 (1/3) 1`.

Separate elaborations check the arithmetic specializations: \(2\cdot 2^1-2-1=1\), \(2\cdot 2^L-2-1=2\cdot 2^L-3\) for every \(L\ge 1\), and \(3\cdot 3^2-3-1=23\). The replayed length-one binary example forces the multiplier of every word of \(\sqrt2\) to be \(1\). The replayed ternary example gives some positive \(m\le 23\) for which the length-two word of code \(8\) recurs in \(m\sqrt2\).

## 4. Scope carried by the statements

The three discrepancy theorems are conditional on a radix hit wait. The two quadratic alphabet theorems are equivalences, together with the initial carries and the general selection rule. Full recurrence of \(\varphi\), \(\sqrt2\), \(\sqrt5\), and \(\sqrt8\), and the Ridout input that would discharge the wait for an algebraic irrational, remain outside this module. That is the division of labor stated in the worker note and in the Wave III specifications.
