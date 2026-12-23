# Q79 · Two proposed counterexamples and a positive control

[Phase 79 dispatch, Package B](phase79-dispatch.md#b--fixed-backgrounds-and-the-cost-of-selection) · [Phase 78 question, §13](../notes/phase78/Partitions/README.md#13-phase-79-handoff-one-fixed-background-test)

**Status at dispatch — Open.** This is a proof packet for independent audit. Reconstruct each argument, try to break it, and give separate verdicts. Preserve a failure and any corrected statement separately. Do not cite this packet as evidence of a theorem.

## Exact question

Let 𝒪 be the positive odd integers, *aₘ* = 2/(*m*·3ᵐ) and *U*(*D*) the sum of *aₘ* over *m* in *D* ⊆ 𝒪. Write *L*(*X*) for the least *j* with *X* ≤ *Tⱼ*, where *T*₀ = 1 and *T*<sub>*j*+1</sub> = 2<sup>*Tⱼ*</sup>. A selector is admissible when

~~~math
d_D(X)=\#(D\cap[1,X])\le L(X)\qquad(X\ge1).
~~~

This excludes 1. The all-thin partition problem uses a different convention at 1. Check empty, finite and infinite selectors. Use fractional parts for negative numbers and the ternary expansion ending in zeros at a terminating endpoint.

For **every** compact real set *C* of upper box dimension zero, is there **one** admissible *D* such that **every** *y* in *C* makes *y* − *U*(*D*) normal in base three? A refutation must fix *C* first. The point *y* may depend on *D*. The rapid-decay subcase requires

~~~math
C_\gamma=\left\{\sum_{k\ge1}s_k\gamma_k:s_k\in\{0,1\}\right\},
\qquad 0<\gamma_{k+1}\le 3^{-2k}\gamma_k .
~~~

This inequality, rather than equality of consecutive ratios, is the hypothesis in §13. The constructions below concern the uniform selection problem. They do not decide normality of ln 2, the all-unions partition problem, or the special residual set of LS-22.

## B1 · The image of all admissible selectors

Fix *C* to be the image of **all** admissible selectors under *U*. Each count restriction excludes open cylinders in the space of indicator sequences, so the allowed selectors form a closed subset of a compact product. Uniform convergence makes *U* continuous.

At precision 3⁻ᴺ the omitted positive tail is at most the sum of 2·3⁻ᵐ over all integers *m* > *N*, hence at most 3⁻ᴺ. Bound the number of intervals of that length needed to cover *C* by

~~~math
\sum_{i=0}^{L(N)}\binom Ni\le (N+1)^{L(N)} .
~~~

Show that the log of this bound is *o*(*N*) and pass from ternary scales to all scales. For every proposed *D*, the point *U*(*D*) already belongs to this same *C*. Subtracting it gives zero. Compare [BA-309](barriers.md#ba-309) carefully. The set has been fixed before the selection.

**Audit.** Does this survive requiring a nonempty or infinite selector? Does it extend to other counting budgets? Give the entropy estimate for a sublinear budget if claiming that extension. B1 alone gives no required binary subsum representation of *C*.

## B2 · Hiding corrections in terminating coefficients

The proposed stronger example tries to make the difference almost a ternary rational at infinitely many scales. At each scale reserve one binary choice per possible index. Start all corrections after the leading digits of the current group and end them before the next group.

### Fix the sequence once

Let *N*₁ = 16 and *N*<sub>*j*+1</sub> = *Nⱼ*³. For a scale *N* = *Nⱼ* put *A* = 5*N*² and *B* = *N*³. Begin with γₖ = 3<sup>−*k*²</sup>. For each odd *m* ≤ *N* use the slot *k* = *N* + *m* − 1 and set

~~~math
\delta_{N,m}=3^{-B}\left\lfloor
3^{B-A}\{3^A a_m\}\right\rfloor,
\qquad \gamma_k=3^{-k^2}+\delta_{N,m}.
~~~

Braces denote fractional part. All other coefficients retain their initial values. No choice uses *D*. Verify every item below.

1. The groups [*N*, 2*N*−1] are disjoint and *k*² < 4*N*² < *A* < *B*. Each modified coefficient terminates by place *B*. All earlier groups terminate by the current *A*. The next selected group starts at index *B*, so its leading place is at least *B*².
2. Since 0 ≤ δ < 3⁻ᴬ, the coefficients lie between 3<sup>−*k*²</sup> and twice that value. Even comparing a modified term to an unmodified predecessor, the ratio is at most 2·3<sup>−2*k*−1</sup>. Establish also that γₖ/3<sup>−*k*²</sup> tends to one.
3. Prove compactness of the full binary image and zero upper box dimension. For example, at scale 3⁻ⁿ count the possibilities through ⌈√*n*⌉ and bound the entire remaining diameter. Include unused slots in this argument.

### Choose one witness for the entire selector

For a given *D*, set the bit at *N* + *m* − 1 to 1 exactly when *m* ∈ *D* and *m* ≤ *N*, at **every** scale. All unassigned bits are zero. Call the resulting single point *y_D*. Repeated encodings of a small index at different scales are intentional.

There must be infinitely many *j* with *D* ∩ (*Nⱼ*, *N*<sub>*j*+1</sub>] empty. Otherwise the disjoint intervals would force at least *j* − O(1) selections through *N*<sub>*j*+1</sub>, whereas *Nⱼ* = 16<sup>3<sup>*j*−1</sup></sup> and *L*(*N*<sub>*j*+1</sub>) = *o*(*j*). Supply an explicit comparison with the tower definition. The endpoint *B* belongs to the tested gap.

### Check the cancellation at each empty scale

For every current slot, write

~~~math
a_m=3^{-A}\lfloor3^A a_m\rfloor+\delta_{N,m}+e_{N,m},
\qquad 0\le e_{N,m}<3^{-B}.
~~~

After cancelling the corrections, the previous groups, current leading terms and displayed coarse parts are integer multiples of 3⁻ᴬ. Charge at most *N* rounding errors. The omitted sum of *aₘ* beyond *B* costs at most 3⁻ᴮ. Bound future selected terms by twice the sum of 3<sup>−*k*²</sup> over *k* ≥ *B*, at most 3⁻ᴮ. Seek an integer *r_N* with

~~~math
\left|y_D-U(D)-r_N3^{-A}\right|\le(N+2)3^{-B}.
~~~

For an exact audit use the least integer *h* with 3ʰ > *N* + 2. Once scaled by 3ᴬ the distance to an integer is strictly less than 3<sup>−(*B*−*A*−*h*)</sup>. Show that places *A*+1 through *B*−*h* are all zeros or all twos, including the exact integer case. Use fractional parts to handle borrowing from the left. Do not assume a common sign of the error. The fraction of ones through *B*−*h* should be at most *A*/(*B*−*h*) along this subsequence, tending to zero. This would defeat even simple normality.

**Stronger cost question.** If the proof works, any selector serving this fixed set must eventually meet every interval above. Convert this to an explicit lower bound of order log log *X* on the count through *X*, allowing a selector-dependent additive constant. Check the interpolation between scales. Keep it separate from [LS-14](results.md#ls-14), which has a single adversarial background.

## B3 · Same leading scale, positive answer

Use exactly γₖ = 3<sup>−*k*²</sup> with no corrections. Apply [LS-12](../NormalityChecker/Phase75Normal.lean#L27) to the constant list zero to obtain one admissible *D* for which −*U*(*D*) is normal. For each fixed window length *h*, only O(*h*√(*N*+*h*)) starts among the first *N* have a square in the next *h* places. Else the fractional shift of *y* is at most 3⁻ʰ, uniformly over all binary choices.

Show that this perturbation preserves equidistribution of the orbit of −*U*(*D*) for **all** *y* in the set. Use circular distance and continuous tests or a Weyl bound, taking *N* to infinity before *h*. Avoid assuming digitwise addition without carries. Explain why this does not contradict B2.

**First classification target.** Prove a sufficient condition using the union of potential ternary support positions. For instance, if γₖ has order 3<sup>−*k*²</sup> and terminates by *k*² + *o*(*k*), can every translated orbit still be controlled? Bound simultaneous contributions and carries even when intervals overlap. Compare with B2's termination lengths. Also test whether small total digit mass suffices without an a priori bound on the last place. Identify the input needed by the actual [grouped residual construction](../notes/phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out).

## Required independent checks

- Reconstruct B1 and B2 separately. Report the earliest invalid implication and a minimal example if either fails. State the strongest surviving quantifiers.
- Use integer divisions and remainders to check B2 without floating-point digits. For the initial scale, test the complete set of admissible restrictions and include a nonempty example, the empty selector, nonzero rounding, a selected index in the prohibited gap, and distances of both signs around a grid boundary. Exercise later scales symbolically or by modular arithmetic. Avoid expanding the entire second scale.
- Test the positive control on the same leading positions and identify exactly which hypothesis B2 breaks. A geometric ratio, individual termination or small upper box dimension alone must never substitute for a proven stability bound.
- Separate dependence on the counting budget from dependence on the specific Taylor coefficients. For a possible generalization, state the minimum effective tail and spacing hypotheses and produce a failing example when either is removed.
