# Phase 97 Package C · Independent repair recheck

**ACCEPT WITH MINOR NOTES** — **0 Blocker, 0 Major, 3 Minor**.

I reviewed `notes/phase97/Complexity/` at the requested, initially clean HEAD `36cf85f84bc52dd8119bcc0daed9ec4158122cb0` against [the first review](C-review.md). Theorem 2.4 holds as a conditional paper result. For one fixed polynomial-time name, (H1) and (H2) give a prefix language in NP outside P. Eventual (H1) permits totalization, with hardness still requiring resistance. No such fast point or unconditional separation is established. All six original major defects are resolved at the level of the deductions. Three qualifications remain in the exposition, including a residual necessity claim in m3.

This was a fresh offline agent recheck. Cross-model review is not independent human peer review. I checked the deductions and repository dependencies directly, without retrieving publications, authenticating historical theorem numbers or running a Lean build. Finite certificates cover only tested inputs.

## Closure verification

Line numbers refer to the reviewed revision. R denotes `README.md`, G denotes `PlainExplainer.md` and V denotes `verify.py`.

| ID | Status | Independent check |
| --- | --- | --- |
| M1 | Closed with note 1 | R273–298, V527–568, transcript line 4. Reflection reverses the KL arguments. The midpoint derivative is negative. The asymmetric trials give 1/2 ≤ I(1/2) ≤ f(1/3) < (ln 3)/2 < ln 2 and 72/100 < a(1/2) < 79/100. Under the natural law at 3/4, 2^N eventually fails and 2^(2N) eventually succeeds. |
| M2 | Closed | R42–49, 98, 316, 356. A sole width-(N+1) winner has only N+2 accepted prefixes. Density and completeness or intermediacy cannot be inferred from the query space. Binary N defeats this witness budget. For a SAT search reduction, every valid target solution must decode successfully on satisfiable inputs. Totality supplies a valid solution on unsatisfiable inputs, so a failed pullback certifies UNSAT in NP. This concerns search reductions only. |
| M3 | Closed | R239–266, 324. (H1) supplies infinitely many feasible lengths. (H2) excludes any one polynomial list winning infinitely often, since its compiled deadlines have log divided by N tending to zero. Read R76's cofinite projection in the eventual regime only. The native generator must prove actual failures at one fixed tolerance infinitely often for zero liminf, eventually for zero limit. |
| M4 | Closed | R317–323, G36. Exhaustion at a fixed computable name gives conditional description length O(1) given N, without a fast regeneration bound. N+1 advice bits with zero sentinel or N+2 with a flag suffice for unary search. A selected witness need not resolve other prefixes. With fresh coins, conditional error at most 1/(3(N+2)) on each adaptive query yields success at least 2/3 in worst-case polynomial time. This supplies no deterministic order by itself. |
| M5 | Closed as a conditional implication, note 2 | R328–334, G35. The delimiter and m preserve the whole formula. N = 2m+1+2^⌈√m⌉ gives m < (log₂ N)². Enumeration is quasipolynomial. Writing the padding and running a polynomial padded decider costs 2^O(√m), contradicting the stated no-2^o(m) premise. No lower bound is derived from P ≠ NP alone. |
| M6 | Closed | G7–20, 28–36. In GF-684 §5 choose I(1/2) < λ′ < λ < ln 2. The eventual ma/3 bound gives at least exp((λ−λ′)N)/6 strict star failures, hence extreme failures below 2^N in natural order. This gives no onset at 100. A 9,905-bit error budget suffices for the surrogate, without promising exact digits. For irrational x, distinct ranks give a nonzero integer slope and rational intercept, while a coincident rank gives 1/N. At N = 100 neither can equal 1/2. The entropy bracket agrees with M1. |
| m1 | Closed | R118, C0-blind 90–101. With p = (N+1)B+ℓ(N)+4, the decoded powers have displacement below 1/(4N) for indices 1 through N−1. The bound 1−5/(4N) beats fixed e eventually and 1−1/k uniformly for 2 ≤ k ≤ ⌊N/2⌋. The decoder can leave the cap and lose minimality. |
| m2 | Closed | R201, 358, V196–208. Pair the two thirds with themselves and 63/64 with 1/64. The movements are 0, 0, 1/32. The star scores are 1/3 and 2/3. The extreme scores are 2/3 and 131/192, a change of 1/64. |
| m3 | Partial, note 3 | R290–310. Strict tests allow 2^(−g) ≤ Δ/2. Centering the common signed error interval by rotation gives shift ≤ 1/32 at g = 4. Finite liminf and limsup are distinguished. The four-scan and single-tolerance conclusions are separated. R65 and R307 still overstate necessity. |
| m4 | Closed | R326–327, G34–35. Each isolated one spoils three distinct starts, with disjoint triples. N−3(k−1) gives 9 at k = 2 and excess at least 5/8. The finite set in [0,1/8) fits in a slightly shorter arc, also justifying the guide's strict wording. Canonical output costs O(1), padded output Θ(N). |
| m5 | Closed | R127, 394–404, 464–480. S ≥ 4R implies S+4(u−R) ≥ 4u for u > R, including R = S = 0. These even slots increase strictly and target 1 stays inactive. This meets Phase96SlotScheduler 1530–1534. The arc lemma now assumes N ≥ 1 as in Phase93RangeCore 555–558. |
| m6 | Closed | V110–183, 319–334, 474–498, 584–601. Both configurations reach brute intervals for all 456 pairs. The tie exercises the integer predicate. Actual oracle calls are checked against the log and budget. Targets (9, 9, 6, 10) retain exactly ((4, 9), (16, 10)). The arithmetic empty case uses 11/16, with synthetic fixtures identified separately. Digest and file controls worked. |

## Three minor notes

1. **R597 should say “exact geometric upper bound on the remainder.”** The omitted ln 2 tail has denominators 11, 13, 15, … in addition to the powers of 3. Replacing all of these by 11 gives the exact majorant 2·(9/8)/(11·3¹¹) = 9/(44·3¹¹) = 1/(44·3⁹). The actual tail is strictly smaller. V536–539 uses the correct inequality.
2. **R334 and G35 need an encoding qualification for the hardness illustration.** For the usual explicit encoding with distinct binary variable identifiers, n occurring variables already cost Ω(n log n) bits just to name once. Thus enumerating 2^n assignments takes 2^o(m) time in the bit length m, making the stated premise vacuous for that encoding. The padding implication is valid. For a substantive example, assume no 2^o(n) algorithm on sparse n-variable formulas encoded in m = O(n log n) bits. Then √m = o(n) gives the same contradiction. Alternatively retain just the unconditional scale comparison.
3. **R65 and R307 should identify sufficient hypotheses of the GF-697 proof.** “ONLY under” and “Required” assert necessity for eventual exactness of the star predicate. The exact zero name returns x̂ = x = 0 at every precision, hence the predicate is exact at all legal inputs although every distance to an integer is zero. This does not affect the separated proof or C2.

## Entropy and verifier evidence

For f(p) = D(p+ε ∥ p), differentiation at the midpoint gives 2 ln((1+ε)/(1−ε)) − 4ε/(1−ε²) < 0 by strict increase of 1/(1−t²) on [0,ε]. The second derivative is ε² times the sum of 1/(p²(p+ε)) and 1/((1−p)²(1−p−ε)), positive throughout, and the first derivative tends to positive infinity at the right endpoint. The lower bound follows by integrating the second derivative in the first KL argument, which is at least 4. I checked 5⁵ < 27·2⁷, 5^500 < 2^1174, 36 times the rational ln 2 upper bound < 25 and 19^19 < 2^82. At 3/4 this gives ln 2 < 9/8 ≤ I(3/4) ≤ ln(19^19/2^42)/20 < 2 ln 2. Strict rate slack absorbs F = J+1.

All five package files, including `.gitattributes`, matched their Git blobs byte for byte before and after testing. Each copy had zero CR bytes, a final LF and no private, host or local paths. The script SHA-256 was `aa75e08f1b79c8280d22918c8e9819c99affcd99725326a46991aac1c5bf5712`. AST inspection found zero float or complex literals or constructors, true divisions, augmented true divisions or assertions.

On CPython 3.13.13 (AMD64), I ran `python -I -B verify.py` and `python -I -B -O verify.py` in fresh temporary directories, each with and without `--check`, each standalone and with `expected.txt`. All eight exited 0 with empty stderr and exactly the saved 557 LF bytes, SHA-256 `71c6c77cfefcf508b1e0f05a46b65d9da8a933af858d6d4920eb587eea014e6b`. Explicit `--check expected.txt` also passed in both modes.

Four sources × two roundings × (1+3+7+15+31) bases give 456 pairs. Instrumentation counted 16, 48, 112, 240 and 496 brute calls at N = 1 through 5, plus the separate N = 8 tie fixture. Independently maximizing clockwise excess over sample endpoints with exact rational arithmetic reproduced 296 high hits and 398 acceptances. The first arithmetic winner was 5. The second fixture's true maximum was 129/199 < 11/16. All 138 acceptance subsets at N = 1 through 3 returned the least winner or empty result with correct actual call logs.

| Scratch mutation in both modes | Observed rejection under `--check` |
| --- | --- |
| Remove duplicate suppression or activate at equality | `active-dup-halfslot` for each |
| Insert an unlogged empty-prefix call before search or only on a miss | `query-budget` or `unlogged-oracle-call`, respectively |
| Weaken the integer comparison globally or just at the dedicated tie call | `int-frac-equivalence` or `tie-orbit-rejected`, respectively |
| Corrupt either brute result at N = 5, b = 32 | `interval-formula` for each |
| Halve the forward cutoff or inflate the ln 2 remainder by nine | `dense-bijection` or `ln2-remainder-exact`, respectively |
| Print ln 9 in place of ln 3, standalone or with sibling | `transcript-mismatch` in both layouts |
| Append a byte to the sibling or explicitly supplied transcript | `transcript-mismatch` for each |

Every rejection above exited nonzero with empty stdout. Without `--check`, the print-only mutation emitted changed bytes and exited 0 as expected. The independent byte comparison detected the change.
