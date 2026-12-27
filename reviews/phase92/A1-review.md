# Phase 92 · Package A1 · Adversarial review

**Verdict: ACCEPT WITH MINOR NOTES.** Findings: **0 Blocker, 0 Major, 4 Minor.** I found no gap in the limit theorem, the dyadic summability theorem, its extension to discontinuous selectors, the individual and computable statements, or the nonmonotone counterexample. The Lean module proves what [LeanReplay.md](../../notes/phase92/Converse/LeanReplay.md) says it proves, and no more.

**Reviewed revision.** `4d8d1451e2e769e4c03d1b15b770f10cb879fcde`: [the package](../../notes/phase92/Converse/README.md) (all six files), [the Lean module](../../NormalityChecker/Phase92Converse.lean), [the blind note](A1-blind.md) and §A0–§A1 of [the dispatch](../../docs/phase92-dispatch.md). No repository file was changed by this review apart from this one.

**Standing of this review.** Reviewer: Claude Sonnet 5.6, a T3 review sub-agent. Cross-model review is not independent human peer review. The paper arguments below were checked by reading and reconstruction, not formalized. Finite checks certify only their finite inputs.

## 1. Findings

### Blocker

None.

### Major

None.

### Minor

**m1. The long-stretches control is off by one at a single scale.** [README §7](../../notes/phase92/Converse/README.md) says r(2^j) = s for 2^(2^s) ≤ j < 2^(2^(s+1)) − 1, with positions numbered from zero (§1) and reserved sites p_s = 2^(2^(2^s)). At s = 1, j = 4 this fails: p_1 = 16, the first 16 free positions are 0, …, 15, so L(16) = 16 and r(16) = 0, not 1. A direct simulation confirms r(2^j) = 1 for j = 5, …, 14. For s ≥ 2 the statement holds at the left endpoint too, because the s − 1 earlier reserved sites push the n-th free position past p_s. Divergence of the series is unaffected. Suggested repair: write 2^(2^s) < j.

**m2. Parts of the certificate transcript are literal text.** [verify.py](../../notes/phase92/Converse/verify.py) line 65 prints `rejected=1 decreasing drop=1/2 rejected=1`, and line 117 prints `resets=5`, as constants. These strings are reached only if the preceding checks pass, so nothing false is certified, but the transcript hash adds no evidence about those three values. The "rejections" are inequalities about one example each (drop = 1/4 < 1; drop = 1/2 < 1), not an alternative rule that is run and seen to fail. Suggested repair: compute the printed values, or describe them as fixed labels.

**m3. The Lean module has no build unit yet.** `python3 scripts/lean_units.py check` fails at this revision with `module Phase92Converse belongs to no unit`. LeanReplay.md discloses that registration is left to integration, so this is a pending step for Package G, not a defect in the mathematics. It must be done before phase closeout.

**m4. The open individual question should be recorded once.** [The blind note](A1-blind.md) lists as open whether L_X(n) − n → ∞ "for every X, or even for comeager X". The builder's easy path (§7) answers the *every X* half negatively: it has L_{0^∞}(n) = n for all n with all outputs normal. The *comeager X* half is addressed by neither document, and the package README does not name it as open. Suggested repair: one sentence in README §6 or §8, and use it when the two records are integrated. The blind note itself should stay as recorded.

## 2. Uniform limit and cylinder restriction (README §1–§2)

| Step | Check |
| --- | --- |
| Finite L(n) for a continuous injection | Images of distinct length-n cylinders (intersected with D) are disjoint compacta, so a common finite prefix length separates them. A collision makes L(n) infinite from the first difference on. |
| Lower bounds | L(n) ≥ n on the full space; only L(n) ≥ n − \|u_0\| on D = [u_0], as stated. |
| Bounded subsequence | Overhead ≤ C infinitely often reduces to a fixed C ≥ 0 by enlarging the allowance. |
| Minimum k | Taken over all successful levels and all extensions of u_0, so it is attained and bounds every later child from below. |
| Equality case | 2^(m−n) disjoint children, each of size ≥ k, inside k·2^(m−n) extensions forces equal size k and full coverage. |
| Actual stream | The sets [u] ∩ F⁻¹[w0^j] are nonempty, compact and decreasing. A common point has F(X) = w0^∞. Replacing the zero tail gives [w] ⊂ F([u]). |
| Empty interior versus simple normality | Every cylinder contains an eventually zero stream, so either normality hypothesis gives empty interior. |
| Closed versus dense nonclosed image | Coverage alone gives [w] ⊂ closure of F([u]). Closedness of the restricted range is what finishes. The tag map F(X) = e(X)X is a discontinuous injection with dense range, empty interior, missing limit 0^∞ and L(n) = n + 1. Both tags do occur over every finite prefix, so the example is correct. |

The tag map shows that without closedness the empty-interior hypothesis is genuinely insufficient. This is stronger than the blind note's statement that its proof does not apply there.

**Comparison with the blind note.** The blind note proves r(n) → ∞ for a closed image with empty interior by induction on a lower bound k for the child sizes; the builder takes the attained minimum directly. The two arguments agree and use the same closedness step. The blind note proves no rate, does not classify discontinuous normal-valued injections, and gives an upper bound r(n) = O(n/(log n)²), which is compatible with every lower bound in the package. I found no contradiction between the two records.

## 3. Dyadic summability (README §3–§5)

### 3.1 Continuous case

Put a_j = g(n_j), m_j = n_j + a_j, with a_j nondecreasing and, after taking positive parts, nonnegative. Each point was checked.

* **Positive part.** A larger deadline still recovers, monotonicity survives, and a_j bounded below makes the weights comparable.
* **Gap.** m_(j+1) − m_j ≥ n_(j+1) − n_j ≥ δ n_j. If a_j ≤ n_j then m_j ≤ 2n_j, so the gap is at least (δ/2) m_j.
* **Frequency step.** A zero block [p, q) with q ≥ (1 + δ/2)p gives S(q)/q ≤ (S(p)/p)/(1 + δ/2). Infinitely many of these contradict any positive limit, and no uniform modulus is used.
* **Cover and Baire.** A_J is closed, the A_J increase with J, every simply normal Y lies in some A_J, and D is compact. So some D ∩ F⁻¹(A_J) contains a cylinder [v], and J may be enlarged.
* **Capacity.** With k parent output words, b = n_(j+1) − n_j and d = a_(j+1) − a_j ≥ 0, the 2^b children share at most k·2^(b+d) extensions. On an eligible step the all-zero suffix is missing over every parent. The argument charges only one unit, which is weaker than what is available and therefore safe.
* **Integrality.** An average strictly below the integer k·2^d gives a child with at most k·2^d − 1. Earlier omissions only lower k.
* **Charge index.** The recurrence k_(j+1) + c_j ≤ k_j·2^d divided by 2^(a_(j+1)) charges c_j·2^(−a_(j+1)), at the **destination**. The example with child sizes 3 and 4 correctly shows that a source-weight charge is false.
* **Telescoping.** The path is chosen forward, so the bound k_J/2^(a_J) is uniform in the horizon.
* **Skipped indices.** a_j > n_j gives 2^(−a_(j+1)) ≤ 2^(−a_j) < 2^(−n_j), summable since the n_j are eventually strictly increasing positive integers. The index shift is accounted for by the single extra term 2^(−a_J).
* **Geometric scales.** n_j = ⌈ρ^j⌉ eventually has ratio at least 1 + (ρ − 1)/2, for every ρ > 1.

### 3.2 Discontinuous selectors (README §4)

This claim was audited separately, since A_J pulled back through a discontinuous F need not be closed. **The package does not pull back through F.** The argument is complete:

1. H is the closure of the graph of F|_D in the compact space D × {0,1}^ℕ. No property of F is used.
2. For fixed j, a violation of recovery (equal first m_j output bits, different first n_j source bits) is a clopen condition on pairs of points. A violation in H × H would therefore occur in graph × graph. So recovery holds on H at every scale where it held for F.
3. D_J = π_X(H ∩ (D × A_J)) is the projection of a compact set, hence **closed**. This is the only closedness Baire needs.
4. The D_J cover D, because (X, F(X)) ∈ H and F(X), being simply normal, lies in some A_J. Hence some D_J contains a cylinder [v].
5. For u ⊇ v let P_j(u) be the output prefixes Y_<m_j of pairs (X, Y) ∈ H with X ∈ [u] and Y ∈ A_J. Every X ∈ [u] ⊂ D_J has such a Y, so P_j(u) is nonempty. Children's pairs are parents' pairs, so the sets nest. Item 2 makes them disjoint across distinct u of one length. Y ∈ A_J removes the all-zero suffix over every parent on every eligible step j ≥ J.

The recursion of §3.1 then applies verbatim. The limit points of H need not be normal and are never assumed to be: only those with Y ∈ A_J are counted, and only the A_J property is used.

The limit assertion also follows. If overhead ≤ C occurred infinitely often, a doubling subsequence of successes with a_j = C would make the series diverge. (Referee remark, not a claim of the package: the argument never uses that F is single-valued, only that every source has some simply normal record with unique recovery.)

### 3.3 Consequences (README §5)

* R(n) is a nondecreasing allowance, so Σ_j 2^(−R(2^j)) < ∞. The statement is for R, or for r along scales where r is nondecreasing, and never silently for r.
* For nondecreasing g each dyadic block of Σ 2^(−g(n))/n lies between half the next dyadic weight and the current one, so the two series converge together.
* Summing from ⌈j/2⌉ to j gives j·2^(−g(2^j)) → 0, hence g(n) − log₂log₂n → ∞.
* At n = 2^j the trial allowance ℓ_2 + … + ℓ_(p−1) + c·ℓ_p has weight comparable to j^(−c) for p = 2, and to 1/(j·ℓ_1(j)⋯ℓ_(p−3)(j)·ℓ_(p−2)(j)^c) for p ≥ 3. The series diverges exactly when c ≤ 1. The package claims only exclusion, not sufficiency.

## 4. Individual overhead and the computable witness (README §6–§7)

* **Openness.** With the competitor Z fixed, continuity keeps both finite prefix conditions on a neighbourhood of X.
* **Density.** If a subcylinder [w] contained no witness pair for any n ≥ t, restricted recovery with overhead C would hold there, contradicting §2 (or §3 for the allowance g + C). One fixed g is treated, with no intersection over schedules.
* **Computable witness.** A total computable F queries finitely many input bits per output bit. So truncating the two real witnesses to eventually zero streams beyond those queries, and beyond position n, preserves both transcripts; the search terminates and every test in it is decidable. Freezing the first source past every query keeps the stage-s competitor valid for all extensions, including the limit. Stage s gives n ≥ s with L_X(n) > n + s. No hidden uncomputable step was found; no running-time bound is claimed.
* **No overclaim.** The package asserts a dense G_δ and a computable witness for the **limsup**. It explicitly gives sources with zero overhead at every cutoff.
* **Controls.** L_{0^∞}(n) = n for the easy path and L_{0^∞}(n) = 1 + max_{i<n} d(i) for the delayed path were re-derived, and reproduced by exhaustive search over competitors for n ≤ 10 (delay 8 at i = 4). The observed overhead sequence 0,0,0,0,4,3,2,1,0,0 equals the formula. The finite filler used there was not normal, which does not affect the delay count.

## 5. The nonmonotone counterexample

I tried to break it at each joint and did not succeed.

| Point of attack | Result |
| --- | --- |
| Grid and indices | 2^(2^s − 1) transitions of size 2^(−D_s). D_s ≤ j/4 holds at j_5 = 1024 and persists. |
| Interior mass | Exponent h occurs 2^(h−s−2) times for s+2 ≤ h ≤ D_s, so each stage contributes (2^s − 1)/2^(s+2). |
| Suffix length | \|h_(j+1) − h_j\| ≤ j/4, so 2^(j−1) ≤ M ≤ 2^(j+1) even where h drops. |
| Chebyshev bound | Dependence range 2l − 1, t − l + 1 ≥ M/(2j), at most 2j² tests, rejected fraction ≤ 8j⁶/M ≤ 2^(−j/4) ≤ 2^(−D_s). |
| Normality at every cutoff | Intermediate tests give error ≤ 2M/j + 1 + l inside a block. M_J ≤ twice the cutoff, seams cost O(lJ). |
| Enough slots | The needed inequality is q_j(1 − 2^(−D_s)) ≥ q_(j+1), which is exactly q_j ≤ 1. |
| Single well-defined output | k = 1 at every stage endpoint, pools project into ancestor pools, so the singleton prefixes are compatible. |
| Computable and continuous | Each output bit needs one finite source prefix and finitely many lexicographic assignments. The source size is astronomically large but finite. |
| Recovery | Disjoint pools give L(2^j) ≤ 2^j + h_j. Pigeonhole gives r ≥ 0, so Σ 2^(−r(2^j)) ≥ Σ 2^(−h_j) = ∞. |

So every output is normal, F is a total computable continuous injection, and r cannot be eventually nondecreasing on dyadic scales, since §3 would then force convergence. The construction only bounds r from above at the sampled scales and claims no all-cutoff deadline.

**Consistency stress test against §3.** §3 implies that the weights 2^(−h) along any subsequence with nondecreasing h must be summable. A divergent nondecreasing subsequence of this ruler-like list would have refuted one of the two documents. For s = 1, …, 4 the heaviest nondecreasing subsequence within a stage has weight exactly 2^(−s−1), while the full weights of those stages (every point after the first) are 0.375, 0.3125, 0.28125 and 0.265625. This is what both results require, on those finite stages.

## 6. Lean audit on Hail

The module was taken from the reviewed commit by `git archive` with LF endings into a fresh temporary directory, with a private copy of the `~/p91-coord-build/.lake` cache. No WSL.

| Item | Result |
| --- | --- |
| Toolchain | Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`; Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| Source SHA-256 | `581d6bd115c8c84228f0fc3e5abd5d6033e733bc8895f35c23e31696973f0df0` (matches) |
| Compile with `-DwarningAsError=true` | exit 0, no output |
| `lake env leanchecker -v NormalityChecker.Phase92Converse` | exit 0, log SHA-256 `f0a17cc149c3cf24088aff3fa45830d12aa78c23988625ad86ec39e5475981db` (matches) |
| Package audit block (SHA-256 `0210a78b…`, matches) | 5 declarations, three theorems each `[propext, Classical.choice, Quot.sound]` |
| Referee audit of every declaration | `select_descendant`, `normalized_step`, `finite_budget` use those three axioms; the two generated proofs `finite_budget._proof_1_1`, `_1_2` use `propext`, `Quot.sound`; nonstandard: 0 |
| Source scan | no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `opaque`, `implemented_by`, `extern` or `set_option` |
| Cleanup | temporary directory removed and confirmed absent |

**Types against claims.**

* `select_descendant`: a pairwise disjoint family on `range (2^b)` inside `W ×ˢ range (2^(b+d))`, with one missing pair when `lost = true`, has a member with `card + lost.toNat ≤ W.card * 2^d`. It assumes neither nonempty children nor a missing suffix over each parent.
* `normalized_step`: `l + c ≤ k * 2^d` implies `l/2^(a+d) + c/2^(a+d) ≤ k/2^a` in ℚ.
* `finite_budget`: for `g` nondecreasing below `N` and the recurrence below `N`, the final normalized count plus the destination-weighted charges is at most `k 0 / 2^(g 0)`.

The types carry no streams, normality, recovery map, topology, skipped-index estimate or infinite sum, and the README, LeanReplay and module docstring say exactly that. I found no hidden assumption and no scope inflation. Referee instances compiled with fatal warnings show the hypotheses are satisfiable with a charge (one parent, child sizes 3 and 4), that the source-weight charge is false for those numbers, and that `finite_budget` applies to a three-step run with a charge, a skip and a jump.

## 7. Python replay

`verify.py` was run from an isolated scratch copy holding only itself and `expected.txt`.

| Host | Modes | Result |
| --- | --- | --- |
| Windows, Python 3.13.13 | `-I -B` and `-I -B -O` | exit 0, empty stderr, byte-identical to `expected.txt` |
| Hail, Python 3.14.4 | `-I -B` and `-I -B -O` | exit 0, empty stderr, byte-identical to `expected.txt` |

All transcripts and the fixture have SHA-256 `1691509d0508c158202dbcc8cfe0046b5042af66432131f52996cacb86f48616`; the script has `9a2b373c304aa556a2ade8ada8a083a5caee8ce0c38f1417c9ac0aed824df39e`. An AST scan found no `assert` statement, float literal, true division or `float` reference.

Six single-point mutations were each run under `-O`, and all failed with `ArithmeticError`: charging at the source weight, demanding a whole unit of drop on the jump example, a strict weak-selection bound, a wrong grid mass, a flipped tag, and removal of the exceptional delays.

Scope of the certificate: the enumerations are pigeonhole instances for four tiny parameter sets, the budget check is an identity along one path, the grid check covers s = 1, …, 4, and the delay check computes the formula rather than simulating the encoder. It does not test the concentration estimate or any infinite statement.

## 8. Not checked

* The literature statements and links in README §8 were not opened; this review made no external contact. The package makes no priority claim.
* Phase 91 results were not re-proved. The nine-bit collision and the N + o(N) statement quoted in README §1 were compared with [the Phase 91 note](../../notes/phase91/Collatz/Edits/README.md) and agree with it.
* Registry entries, unit audits, full `lake build` and repository verification belong to phase integration.
