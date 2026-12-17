# Phase 67 D: independent hostile review of the base-four memory-2 parity claim

> Internal review of an earlier draft. See [the decision ledger](../Claims.md) for the accepted version and resolved objections.

Reviewer: Claude Sonnet 5.5, single pass, about six minutes. This is a cross-model AI review. It is not independent human peer review. No repository file was edited. Scratch scripts are in the session scratchpad and are reproduced inline where they matter.

## 0. Verdict

**The attainment claim is correct. A memory-2 stationary law with p = 1/3 and D = p/4 = 1/12 exists, and the example in `D/proof.md` is it.** I derived and checked the law without using the proof's machinery, and I confirmed that the proof's 96 affine inequalities hold. The ceiling p ≤ 1/3 for every stationary law has a short proof, which I re-derived (§3). Together these give P_m = 1/3, attained, for every m ≥ 2. Phase 66 correctly reports P_1 ≈ 0.3063 < 1/3.

`D/proof.md` is a checkpoint, not a finished proof. It says "Final certificate and upper-bound proof to follow." It has the following gaps, in order of importance:

1. **No upper bound.** It does not prove P_m ≤ 1/3 or say where that comes from.
2. **No lower bound D ≥ p/4.** The "interval discrepancy" lemma, and the fact that D = p/4 forces the forward error into [0, p/4], are missing. Everything else hangs on them.
3. **Unproved claims.** Atomlessness, stationarity as a measure on sequences, and the two radix-endpoint expansions are asserted without argument.
4. **Phase 65 link.** The Lean link in the brief does not point at the ceiling theorem (§7).

## 1. Setup, and my own derivation of the law

The digit process is a stationary Markov chain of order 2. The next digit depends on the last two digits. The initial law is the stationary pair law, with masses M(a,b)/96 for rows a = 0..3 of

```
(10, 5,11, 6)   sum 32
( 5, 4, 7, 0)   sum 16
(14, 4, 8, 6)   sum 32
( 3, 3, 6, 4)   sum 16
```

- Row and column sums are both 32, 16, 32, 16. The first-digit marginal is w = (1/3, 1/6, 1/3, 1/6), so p = P(even) − P(odd) = 2/3 − 1/3 = **1/3**.
- Transitions. After last digit 1, 2 or 3, use the normalized pair row (5,4,7,0)/16, (14,4,8,6)/32 or (3,3,6,4)/16. After last digit 0, use B = (11,4,10,3)/28 if the digit before it was 2, and otherwise A = (3,2,4,3)/12.
- Stationarity. For j ≠ 0, Σ_i M(i,j) P(k | i,j) = w_j · row_j(k) = M(j,k). For j = 0, 14·B + 18·A in units of 1/96 is 14·(11,4,10,3)/28 + 18·(3,2,4,3)/12 = (5.5,2,5,1.5) + (4.5,3,6,4.5) = (10,5,11,6). The balance is exact.
  I also checked all 16 pair balances in exact fractions with an independent re-implementation. The state is the pair (prev, last), not the proof's labels G, 1, 2, 3, A, B.
- The law is not one-step Markov. After a 0 the next-digit law depends on the preceding digit (A versus B). The argument below shows this dependence is essential.
- The zero-entry structure is: pair 13 is null, and every other pair has positive mass. Every transition probability is at most 14/32 = 7/16 < 1/2.

**Atomlessness.** A cylinder of length n has mass at most (7/16)^(n−2). Every path therefore has mass 0 and the pushforward μ on [0,1] has no atoms. The only paths whose projection is a base-4 rational are the eventually-0 and eventually-3 paths. Each is null, so the two expansions of a radix endpoint never matter. Because μ has no atoms, μ([s,t)), μ((s,t]) and μ([s,t]) agree, and D = sup_{s<t} |e(t) − e(s)| with e(t) = μ([0,t]) − t.

**Exact computation.** I enumerated all cylinders of depth n = 2, 4, 6, 7, 8 in exact fractions and computed e at the 4^n grid points.

- min e = 0 and max e = 1/12 exactly at every depth.
- e(1/4) = 1/12, e(1/2) = 0, e(3/4) = 1/12.
- e(1/4 − 4^−k) = e(3/4 − 4^−k) = 1/12 for k = 2..5. The corresponding words are .03, .033, ... and .23, .233, ...
- e(7/16) = 1/16, the region [7/16, 1/2) is null (cylinder 13), and e(51/256) = 247/3072 < 1/12. So the contacts are at .03, .033, .0333, ... and not at the Phase 66 one-step contact 0303.

So D = 1/12 = p/4 for this law (§2 shows 1/12 is also the minimum possible for p = 1/3).

The same check passes for the two-parameter family in `certificate.py`. For z ∈ {1, 1/2, 1/10} and h ∈ {0, 2/3}, with depth 6, the range of e is [0, z/12] and p = z/3. Every p in [0, 1/3] is therefore attained, with a segment of laws at p = 1/3. This agrees with the proof's remark that the maximizer is not unique.

## 2. The lower bound D ≥ p/4 and its equality case (missing from the proof)

Let a_i = w_i − 1/4. Then p = 2(a_0 + a_2). Put e_k = e(k/4), so e_0 = e_4 = 0, e_1 = a_0, e_2 = a_0 + a_1 and e_3 = a_0 + a_1 + a_2. A short computation gives

```
p/2 = a_0 + a_2 = e_1 + e_3 − e_2 .
```

Let M = max e and m = min e. Since e(0) = e(1) = 0, we have m ≤ 0 ≤ M, and D = M − m (for atomless μ). Then

```
p/2 = e_1 + e_3 − e_2 ≤ 2M − m = 2D + m ≤ 2D .
```

So **D ≥ p/4**, and **D = p/4 holds iff m = 0, M = p/4 and e_1 = e_3 = p/4, e_2 = 0**. Equivalently the forward error e takes values in [0, p/4] and the cell masses are (1 ± p)/4. This is the content of the "conditions (1)" used in Phase 66.

Two remarks for the proof.

- **This lower bound is specific to the oscillation (interval) discrepancy.** For the star discrepancy sup|e| it is false in general. Take e_1 = e_3 = p/6 and e_2 = −p/6, which satisfy e_1 + e_3 − e_2 = p/2 and give sup|e| = p/6 < p/4. The statement and the proof must say that D is sup over intervals of |μ(I) − |I||, and must not drop "interval". For the example both discrepancies equal 1/12.
- **Atoms, and the class definition.** For laws with atoms the same argument needs left and right limits. Phase 66 §1 handles the symbolic-versus-greedy "seam": only the constant-3 path can have a second expansion, and it forces q = 0. The Phase 67 class is "memory ≤ m laws with p defined on symbolic digits". It must say whether p is symbolic or greedy, or cite the Phase 66 argument. In a memory-2 chain a null-looking deterministic cycle can sit on a pair state of mass below 1/12, so Phase 66's step "every state has mass ≥ 1/6, so no atoms" does not transfer. The upper bound below does not need it.

## 3. My own proof of the ceiling p ≤ 1/3 (any stationary law, any memory)

Assume D = p/4 and p > 0. By §2 the forward error satisfies 0 ≤ e ≤ p/4 with e(1/4) = e(3/4) = p/4 and e(1/2) = 0. Let M(s) = μ([1 − s, 1)).

- Stationarity: μ(E) = Σ_j μ(cylinder j ∩ {tail ∈ E}), so M(s) = Σ_j μ([(j+1−s)/4, (j+1)/4)).
- j = 3 gives M(s/4).
- j = 0 and j = 2 are right-end segments of even cells, of length s/4. Their mass is s/4 + e(c) − e(c − s/4) ≥ s/4, because e(c) = p/4 is the maximum of e.
- j = 1 gives mass ≥ 0.

Hence M(s) ≥ s/2 + M(s/4) ≥ s/2 (1 + 1/4 + ...) = 2s/3, using M ≥ 0. At s = 1/4 this reads μ([3/4, 1)) ≥ 1/6. But μ([3/4,1)) = 1/4 − e(3/4) = (1 − p)/4, so p ≤ 1/3. ∎

This is the Phase 66 §1 argument, and I found no gap in it. It uses stationarity of the projected measure, not Markov structure, so it bounds P_m for every m and for all stationary laws.

**Equality analysis (a useful corollary for the final write-up).** At p = 1/3 every step in the chain must be tight:

- μ([7/16, 1/2)) = 0, which is cylinder 13 and matches the only null pair.
- e = 1/12 at 1/4 − 4^−k and at 3/4 − 4^−k for all k ≥ 2. This is the pattern I found numerically in §1.
- w = (1/3, 1/6, 1/3, 1/6).

So the example is forced to have 13 null and the first-digit marginal above, and any maximizer must obey these constraints. This is a cheap uniqueness-style statement the proof could add.

## 4. Why memory 1 fails, and why memory 2 works (compare Phase 66)

Phase 66's one-step proof uses F_0(t/4) = T_00 · F_0(t). It derives T_00 = T_33 = 1/4, and then b + d ≥ L = (2 − p)/4, where b = B_10, d = B_30 and L is the lower bound for b + d in Phase 66 (4). At p = 1/3 this would need b + d ≥ 5/12.

In the memory-2 example (B scaled so Σ B = 4) the entries are:

- B_00 = 4·10/96 = 5/12, not 1/4.
- b + d = 4·(5 + 3)/96 = 1/3 < 5/12.

So the example violates exactly the one-step necessary conditions. After the digit pair 00 the state is A, not "0 after 0 from the state F_0", so the self-similarity F_0(t/4) = T_00 F_0(t) no longer holds as a one-state identity. Opening the 20-context differently from the other 0-contexts breaks that identity. This is the mechanism by which memory buys anything. The remaining Phase 66 forced facts do hold here:

- B_13 = 0 (pair 13 null).
- B_20 = 1/4 + p, since 4·14/96 = 7/12 = 1/4 + 1/3.

Consistent. Q(p) = 23265p^4 + 59734p^3 + 41985p^2 − 2496p − 5096 gives Q(ρ) ≈ −3.7·10^−11 at ρ = 0.306303494012352 (floating-point rounding) and Q(1/3) ≈ 1236.6 > 0. So ρ < 1/3 is consistent with the example beating the one-step ceiling.

**Comparison with Phase 65.** Phase 66 (§1 of its `D-proof.md`) already proves the necessary bound p ≤ 1/3 and notes "the unrestricted invariant-measure equality ceiling remains 1/3". Phase 66 left open whether finite memory attains it. Phase 67 answers that question: memory 2 attains it. Phase 65's necessary bound 63p² + 85p ≤ 32 (cited in Phase 66) is weaker than this example allows: it gives p ≲ 0.3067, so it applies only to one-step chains and says nothing against memory 2.

## 5. Challenge to each step of `D/proof.md`

| Claim in `proof.md` | Status |
|---|---|
| Pair weights, rows, A, B, G, "18A + 14B = (10,5,11,6)" | Verified. The arithmetic is correct. |
| "Each entry is less than 1/2. The only null pair is 13." | Verified (max 7/16). The proof must state why this gives atomlessness (cylinder mass ≤ (7/16)^(n−2)). |
| Transitions "append the digit and forget the oldest one" | Correct. Make explicit that the state after the first digit uses G (row 0), and that G → 0 leads to A, and 2 → 0 leads to B. These are the `next_state` rules in `certificate.py`. |
| Six conditional CDF affine bounds: A:[4t/5, t], B:[t, (3t+4)/7], G:[3t/4, (3t+1)/4], 1:[t, 3t/2], 2:[t, (3t+1)/4], 3:[(4t−1)/3, t] | Hold. I re-implemented the invariance test independently with exact fractions: 6 states × 4 branches × 2 cell endpoints × 2 sides = **96 checks, 0 failures**. The two original diagonals F(t) = t lie between the bounds at t = 0, 1 for every state, so the induction has a base case. |
| "Imply the same bounds at every finite fraction by induction and everywhere by continuity" | Sound, but the proof should say what is being iterated: the conditional CDF map is monotone in its arguments (all transition weights ≥ 0) and a sup-norm contraction (every weight < 1). The bounds are affine, so cell endpoints suffice. Some bounds leave [0,1] (for example 3t/2 for state 1, and (4t−1)/3 below 0 for state 3). That is harmless because the true CDF stays in [0,1], but say so. |
| "At the root this confines the forward error to [0, 1/12]" | Verified. I substituted each state's affine bound at all eight cell endpoints with the root weights (1/3, 1/6, 1/3, 1/6). The lower and upper values at every endpoint lie in [0, 1/12] (the upper value at 3/4 and the lower value at 1/4 are 1/12 and 0 respectively). The proof's phrase "equality at quarter points" is correct and matches §1. |
| "Final certificate and upper-bound proof to follow" | Missing. See §2 and §3. |
| `certificate.py` (192 cubics, "memory loss", pair balance, reference grid) | Runs and prints PASS, both normally and with `-O`. It proves attainment only on the z–h family, as cubics in z with Bernstein-basis coefficients (the h-dependence is affine because the row sums do not depend on h). It proves nothing about the upper bound. The interpolation sanity checks reconstruct each cubic at three interior points, which is the right guard for the Bernstein conversion. |

## 6. Memory, extremes, endpoints, optimum

- **Memory.** "Memory at most m" is monotone in m, so P_1 ≤ P_2 ≤ ... ≤ 1/3. Attainment at m = 2 gives P_m = 1/3 for all m ≥ 2. The "stretch goal" about weak convergence of Markov approximations is moot, because the supremum over m is attained at m = 2. The write-up should say so, and should say that the hypothesis "memory exactly 2" is what is needed (A ≠ B).
- **Extremes.** p = 0 forces D = 0, hence Lebesgue measure, which is trivial. p small is covered by z ∈ (0,1]: p = z/3 with D = z/12 = p/4. At the other extreme p = 1/3 the example has the minimal possible D (§2) and is forced to have 13 null (§3).
- **Endpoints.** Only the constant-3 and constant-0 paths project to 1 and 0. They are null here. The conventions for half-open, closed and open intervals therefore agree. For general laws, Phase 66 shows the constant-3 path must carry mass 0.
- **Optimum.** The ceiling 1/3 is not just a supremum. It is attained, and equality forces the structure in §3. The maximizers are not unique (z = 1 with any h ∈ [0, 2/3] in the proof's family).
- **Not checked.** I did not check P_0 (i.i.d. digits). I did not search for other memory-2 maximizers. I did not read `D-Markov.lean` or `Phase66.zip`, and I checked the Lean link in the brief only superficially (§7).

## 7. Concerns on provenance and evidence labels

- **Phase 65 link.** The brief's "Phase 65 result" link points at `NormalityChecker/Phase65SharpParity.lean` lines 1880–1930. In the worktree at 3d6cdd17 that range contains `sharp_parity_law` (the right-hand excess-discrepancy law for b = 2m, m ≥ 2), not the stationary parity ceiling 1/3 for base 4. I did not find where in Phase 65 the unrestricted threshold 1/3 is stated. My proof in §3 and Phase 66 §1 stand independently of that file. The final write-up should cite whichever statement actually proves p ≤ 1/3, or label §3 as the proof.
- **Evidence labels.** Attainment: **Paper proof with Finite certificate**, supported by my independent exact checks (96 inequalities, grid to depth 8). Upper bound p ≤ 1/3: **Paper proof** (§3, short and checkable). Phase 66's one-step value ρ: **Lean-supported paper proof**, as Phase 66 labels it. None of this is human peer review.
- **Classical constants.** The proof's last sentence rightly separates a transfer to a named constant from this result. No constant's orbit is claimed Markov here, and none of this changes a benchmark status.

## 8. Requested changes before finalizing

1. State the discrepancy definition (interval oscillation) and add §2 as a lemma: D ≥ p/4, with equality iff e ∈ [0, p/4] and e_1 = e_3 = p/4, e_2 = 0.
2. Add the upper-bound proof (§3) or cite a statement that proves it, and fix the Phase 65 reference.
3. Add the atomlessness paragraph (cylinder mass ≤ (7/16)^(n−2)) and the one-line radix-endpoint statement.
4. State the memory-2 mechanism (§4), contrasting with F_0(t/4) = T_00 F_0(t).
5. Record the equality structure (§3 last paragraph) as the uniqueness-type statement.
6. State P_m = 1/3 for all m ≥ 2, attained, and P_1 = ρ.
