# G · Order and repetitions for the true Padé denominators of *e*

> No order-saving claim is promoted. The packaged script uses integer exponent search and replaces rounded classification output. The old horizon issue concerns the preliminary Phase 67 scan. The final Phase 67 code already included the missing offsets. See [the decision ledger](../Claims.md).

Phase 68 workstream G, 13 December 2026. Baseline: `the pinned project` at `2637db3b8255e4ab45e32ef093d5310ae35d345d`, read only. Nothing in the repository was written. Internal AI work. Cross-model review is not independent human peer review. Exact checks: [orders.py](orders.py) with output [out_py312.txt](../Verification/run2.log).

## 1. Answer first

**No unconditional improvement of the Phase 67 bound E_b(X,0) = O_b(log² X). Not proved, not refuted. Benchmark delta: zero.** The Phase 67 R4/Canonical reduction is confirmed, with the Phase 67 reviewer's corrections. The remaining hinge is the rarity of positive-weight canonical coincidences.

I added three necessary conditions (§4) and measured how much each prunes (§5). All three prune a constant factor, or a slowly decaying density, and none proves o(log X) coincidences. §6 explains why density-type information about the Q_t cannot reach that threshold.

Open step, unchanged and sharper: for a unit base b ∈ {2,3,5,…} show that the number of 9/8-intervals containing some t with b^j − 1 = g·Q_t and g² < (2t+2)/b is o(log X). Equivalently, show that Q_t is almost never an exact divisor of b^j − 1 with cofactor below about √t.

## 2. Phase 67 R4 corrections checked

Sources: `reviews/phase67/R4/{proof.md,Canonical.md}` and `reviews/phase67/Reviews/peeling.md`.

| Item | Status | Evidence |
|---|---|---|
| Canonical theorem: at every earliest witness (i,j) of a real x, with p/q = P/Q reduced and Q = UV, i = min{a : U \| b^a} and j − i = ord_V(b) | **Accepted.** I read the convexity argument and it is correct, including the integrality of p′, the cylinder convexity, and the d₀ \| r step. | Paper proof. Finite certificate: every earliest witness for lengths n ≤ 60 and j ≤ 260, bases 2, 3, 6, 7, 10, all consistent (orders.py part E; 17, 9, 8, 7, 5 witnesses). |
| Review item: the allowance K is irrelevant for positive weight, because w ≥ 1 gives g²c_t < 1/b. The old R4 Prop. 4.2 non-unit gap is closed by Canonical. | **Accepted.** | Paper. D below scans with the K-free test g² b < 2t+2. |
| c_t bounds: 1/(2t+2) < c_t < 1/(2t+1), a sharper upper end than R4's 1/(2t+½) | **Verified** for 1 ≤ t < 300 with certified e-enclosures | Part B. |
| Sum identity Q_{t+1}\|Q_te−E_t\| + Q_t\|Q_{t+1}e−E_{t+1}\| = 2 | Verified (enclosed) for t < 299 | Part B. |
| Review item: t = 1 has q₀/q₁ = 1, so the strict inequality in R4's Lemma 2.1(c) proof fails there | **Confirmed.** The stated bounds still hold at t = 1: c₁ = 0.2817 ∈ (1/4, 1/3). | Part B. |
| Review item: R4 line 244 undercounts E_b(X,K) near the horizon | **Confirmed, but only at tiny X.** The undercount of the "j(n) ≤ X" form is at most 2, at X′ ≤ 4, for b = 3, 2, 10 with K = 3, 4, 2. It is immaterial to every asymptotic statement. | Part F, all X′ ≤ 300. |
| Review: the threshold b^{j}−1 < G·Q_t, with the +1 inside the log | Consistent. I use the exact integer test throughout. | Part D. |
| Lemma 2.2: Padé-unit primes ≤ 150 | **Reproduced.** Extended to ℓ ≤ 211 by full-period state return. | Part C. |

Padé-unit primes ≤ 211, which divide no Q_t: 2, 3, 5, 17, 19, 23, 29, 37, 43, 47, 53, 59, 61, 67, 73, 83, 89, 109, 113, 127, 131, 137, 139, 149, 151, 163, 167, 179, 191, 193, 197, 211.

Nonunit primes ≤ 211: 7, 11, 13, 31, 41, 71, 79, 97, 101, 103, 107, 157, 173, 181, 199. This extends R4's list by 157, 173, 181, 199. About 1/3 of the primes tested are nonunit.

New small facts, all verified:
- gcd(Q_t, Q_{t+1}) = 1 for t < 300. This follows from the recurrence, since gcd(Q_{t+1},Q_t) = gcd(Q_t,Q_{t−1}) = … = gcd(Q₁,Q₀) = 1.
- The zero set of Q_t mod ℓ is periodic with period 2ℓ for every nonunit ℓ ≤ 211 (t < 1200). It is closed under the reflection a ↔ ℓ−1−a mod ℓ.
- The classes have size 2 for most ℓ but not all: ℓ = 79 has one class (39), 101 has four, and 199 has six. So the density of ℓ | Q_t is 2/ℓ only on average, not exactly.

## 3. Exact reformulation used (unit base)

For b with prime support in {2,3,5} all i_t = 0. A positive-weight canonical coincidence at index t is exactly

> b^j − 1 = g·Q_t, j = ord_{Q_t}(b), g² b < 2t+2 (using c_t > 1/(2t+2)).

Facts:
- Given t, only the O(log_b g_max) values of j with Q_t ≤ b^j − 1 ≤ g_max·Q_t can work. At most one g is allowed per j.
- t < j once t is moderately large, since Q_t ≥ 2^t·t!.
- The weight is bounded by w_t < log_b((2t+2)/g²). So the weighted sum of the Phase 67 review is Σ_t (log_b(2t+2) − 2 log_b g_t)^+. A coincidence with g ≍ √t contributes only O(1), not log_b X.

**Exact finite scan (part D).** For every base 2 ≤ b ≤ 30 and 1 ≤ t ≤ 700, I tested all g ≤ ⌊√((2t+2)/b)⌋ for b^j − b^{ι_b(t)} = g·Q_t. The only solutions are:
- b = 2, t = 1 (j = 1, g = 1) and t = 2 (j = 3, g = 1, 19/7);
- b = 8, t = 2 (j = 1, g = 1).

Nothing exists for 3 ≤ t ≤ 700 in any base ≤ 30. This is a finite measurement only. It covers more bases than R4 (b ≤ 30 against b ≤ 16) but fewer indices (t ≤ 700 against t < 1500), at the K-free threshold.

## 4. New necessary conditions (the "materially new restriction")

### G1 · Unit-prime floor on g (R4 §6, made exact)

Every unit prime power ℓ^v ∥ b^j − 1 divides g, because ℓ ∤ Q_t. So g ≥ U_b(j), the product of the unit-prime powers in b^j − 1. Positive weight needs U_b(j)²·b < 2t+2.

### G2 · Primitive primes must divide Q_t (new, short, **Paper proof**)

*Claim.* Let b be a unit base and let a positive-weight canonical coincidence b^j − 1 = gQ_t exist. Let d | j with d + 1 > g, so in particular d = j once t is not tiny. Then every prime ℓ with ord_ℓ(b) = d divides Q_t. Hence every such ℓ is a Padé-nonunit prime.

*Proof.* ord_ℓ(b) = d forces ℓ ≡ 1 (mod d), so ℓ ≥ d+1 > g. A prime dividing g is at most g, so ℓ ∤ g. From gQ_t = b^j − 1 and ℓ | b^j − 1 we get ℓ | Q_t. A unit prime cannot divide Q_t. ∎

The hypothesis holds for d = j when g < j+1. Since g² < (2t+2)/b and j > log_b(2^t·t!), this is true for all but finitely many t at fixed b. I did not machine-check the small-t cases. Zsigmondy's theorem supplies a primitive prime of b^d − 1 for every d except (b,d) = (2,6) and d = 2 with b+1 a power of 2.

Consequences:
- Φ_j(b)'s non-j-dividing prime factors all lie in the nonunit set N (density about 1/3 among the primes tested).
- t must lie in a zero class of Q_t mod ℓ for each such ℓ with ℓ ≤ t. For ℓ > t/2 this fixes t exactly.

*Closest earlier statement.* R4 §6 noted "unit-prime divisibility forces g ≥ U_b(j)" and called it too weak. G2 states the size mechanism: the primitive primes are too large to sit in g. I did not search the literature. This is **a short corollary, not a headline result, and not a priority claim**.

### G3 · Order-lcm window test (the multiple-index / gcd structure)

For each nonunit ℓ | Q_t, ord_ℓ(b) divides j. So j is a multiple of m_t = lcm_{ℓ | Q_t} ord_ℓ(b), and it lies in the explicit window Q_t ≤ b^j − 1 ≤ g_max·Q_t. For two indices t < t′ with coincidences at j, j′, gcd(Q_t, Q_{t′}) divides b^{gcd(j,j′)} − 1. Consecutive indices have coprime moduli, so no relation arises between adjacent coincidences.

## 5. Measured strength (finite measurements, orders.py parts G and H)

**G1 on j ≤ 4000** (unit primes ≤ 211): the surviving fraction of j is roughly constant per window of 500, about 46% for b = 2, 50% for b = 3, 36% for b = 5, 28% for b = 6, 23% for b = 7. For b = 10 no j < 1000 survives, because 9 | g and 10·81 < 2t+2 needs t > 400. The constant fraction is dominated by the bounded factor from small unit primes, not by any growing cutoff. The first-window deficit (e.g. 40 of 500 for b = 7) is the same effect.

**G3 on 3 ≤ t < 1200.** The share of t that no nonunit prime ≤ 211 divides Q_t is 431/1197. The share surviving the window test:

| b | surviving t | of 1197 |
|---|---|---|
| 2 | 735 | 61% |
| 3 | 666 | 56% |
| 5 | 592 | 49% |
| 10 | 511 | 43% |
| 6 | 601 | 50% |

Both G1 and G3 are necessary conditions only. The exact test (§3) still finds nothing beyond t = 2.

## 6. Why these conditions cannot reach o(log X)

Heuristic barrier, **not a theorem**, flagged as such:
- **Constant-factor pruning.** Any filter using Q_t modulo a fixed finite set S of primes is periodic in t. The class "Q_t coprime to S" has positive density, and on it m_t = 1. So a fixed finite S prunes at most a constant fraction. Growing S gives at best a density saving of a power of log (the survivor shares in §5 fall slowly with the cutoff).
- **What the proof needs.** The relevant count is the number of 9/8-intervals with a heavy canonical coincidence, at most log X of them. A density saving among about X/log X indices t does not beat that. It would need Q_t | b^j − 1 to fail for all but o(log X) indices, a finiteness-type statement.
- **Prime j.** For prime j every prime of b^j − 1 other than those in b − 1 is ≡ 1 (mod j), hence larger than t. Neither G1 nor G3 gives any congruence constraint on t. Only the unresolved question of whether a Mersenne-type number has a Padé-nonunit factorization remains. Heuristically that has probability about j^{−2/3}, which is no proof.
- **Weight versus count.** Because heavy weight needs small g, the weighted sum Σ(log_b(2t+2) − 2log_b g_t)^+ would drop by an arbitrary power only if g_t ≫ t^ε for all but few t. Nothing here forces that.
- **Phase 66 control.** The shortened control word with copy length shortened by log_b log s remains admissible for every statement that uses only the Lean ceiling, `cluster`, the canonical offsets and these conditions. What a word cannot imitate is the arithmetic equation b^j − 1 = gQ_t. The three conditions encode only consequences of it that depend on Q_t modulo primes. None excludes a specific j.

## 7. Comparison with Goel's preprint

Dave Goel, *The Block Complexity of Algebraic Numbers Is Effectively Superlinear*, hexagon:2612.01123 v1, 10 December 2026. **I read only the abstract and metadata page** (`https://hexagonmath.org/2612.01123v1`, 78,999 bytes, HTTP 200). I did not download or read the body, the proofs or the PDF. No claim below depends on content I did not read.
- Scope: real *algebraic* irrationals of degree d. The input is effective Subspace and Ridout theorems announced by Alpöge and an anonymous collaborator on 7 December 2026, and the main bound is c(d)·n(log n)^{1/6}/(log log n)^{7/6} distinct blocks. The abstract also states bounds for stammering prefixes and runs of equal digits of quadratic irrationals.
- **It does not address e.** e is transcendental and the method is not stated to apply. Nothing in the abstract concerns Padé denominators or the first-repetition function for e.
- Relation to this workstream: Goel's repetition bounds are effective results for algebraic numbers. Our repetition results for e are unconditional paper bounds for a transcendental number through its explicit rational approximations. They are independent in method and objective. A "huge effective threshold" from the Subspace input and a proof for all n, such as the Phase 67 ones, answer different questions.
- Provenance (his stated terms): "A mix of human-written and AI-generated text", "Some parts of this contribution, but not all, have been checked and understood by a human". The external input is an announcement, not a refereed publication. External-input label: **External input, unreviewed**.

## 8. What was not done

- No proof or disproof of the hinge. No Lean work (time-boxed, no new theorem to formalize; G2 is an elementary paper lemma).
- No test beyond t ≤ 700 (D) and t < 1200 (G, H), bases ≤ 30. The primitive-prime filter (G2) was not run, because verified unit primes (≤ 211) cover only j ≤ 210. Zsigmondy and the unit status of larger primes are the missing inputs.
- The surviving heuristic estimate of finitely many positive-weight coincidences (Σ_t log t/Q_t < ∞) is unchanged and remains heuristic.

## 9. Reproduction

Run the packaged [orders.py](orders.py) with Python 3.14 in both modes. See [the Hail evidence](../Verification/run2.log) for parameters, hashes and exact outputs. The final code uses an integer bracket to locate the exponent. Basis and coprimality restrictions apply to each sieve separately.

## 10. Claim ledger

| Claim | Verdict | Evidence | Credit |
|---|---|---|---|
| R4 canonical coincidence reduction, incl. all-base Canonical theorem | accepted (confirmed) | Paper proof, finite certificates | Phase 67 (R4, coordinator, reviewer). No new credit. |
| K-free positive-weight criterion g²b < 2t+2 | accepted (confirmed) | Paper, scan | Phase 67 review. |
| gcd(Q_t,Q_{t+1}) = 1 | verified, elementary | Paper, t < 300 | Elementary. No priority claim. |
| G2 primitive primes lie in Q_t, hence are nonunit | new corollary, **paper proof** | Short proof above, uses Zsigmondy | This note. Not checked against literature. |
| G1/G3 pruning is a constant factor | measured | parts G, H | This note. Finite measurement. |
| No coincidence for 3 ≤ t ≤ 700, b ≤ 30 | finite certificate | part D | Extends R4's scan. |
| o(log² X) for e | **open** | — | — |
