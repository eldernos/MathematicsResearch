# Phase 68 · C · Signed quadratic lifts for √2, 2√2, φ and 2φ

> This early note gives the corrected window count and sign identities. Its logarithmic estimates for the golden ratio are superseded by [Inert](Inert.md) and [Changes](Changes.md). The numerical log-threshold suggestion requires an unbounded positive margin or a strict saving in the leading coefficient. See [the decision ledger](../Claims.md).

**Worker:** C (algebraic worker for S1/S2, quadratic lift), Claude Opus 5.5 inside T3 Code. This is internal AI work. There has been no independent human review. The worker did not edit the repository, use git write commands or open a Lambert file.
**Pins:** repository `2637db3b8255e4ab45e32ef093d5310ae35d345d`. `Phase66.zip` SHA-256 `970cdccb…8244` (matches the brief). Phase 66 `Support.md` `f104f67c…9339`, `moment.py` `9cf737e0…530e` and `Ternary.md` `f0e005a9…f346`. Pinned `reviews/phase67/Q/Doubling.md` `cd2629a6…1888`.
**Code:** [quadratic.py](quadratic.py), SHA-256 `40eb25036cacaba6d29baf7a21d402a09d548e943359d245fc340ee6f7bc5460`. It uses only exact integers and `Fraction`. Sine values are certified enclosures with directed rounding, using Machin π. It contains no `assert`.

## Checkpoint · 2026-12-14

* **Strongest verified state.** No specified ternary digit of √2, 2√2, φ or 2φ is proved recurrent or absent. Benchmark delta: **zero**.
* **Verified (paper + exact checks).** S1 and S2 are accepted with the endpoint terms. The Phase 66 Support constant 1.9862 checks out with directed rational bounds. The inherited C2 count is untangled and the repaired bound T(N) ≥ 3+⌊log₂(N−3)⌋ is proved. The signed lift identities L1–L5 hold for all four numbers with s = 1, 2. A new small all-index theorem covers s = 2: every ternary window n+1…2n of 2√2 (for n ≥ 3) and of 2φ (for n ≥ 2) contains a change, and both cutoffs are exact.
* **Obstruction retained (§6).** The recurrence and every congruence law of the lift hold verbatim for the integer lift of every real z, including z with Cantor-set tails. Only the archimedean sign or size of F_j, at infinitely many scales, separates y. The question is therefore Mahler's Cantor-set question for these specific numbers.
* **First remaining inequality.** For √2 it suffices to show |∑_{j<N} sin(π3^j√2)| < 1.40445·N^{1/3} on an unbounded set of N. For φ, 2√2 and 2φ, the weaker threshold (1/√2)log₂N − O(1) on an unbounded set suffices (§3). These are *return* statements, not size bounds.
* **Resume with:** §7, items 1–3.

The packaged checker was independently rerun using exact rational output and strict comparisons. See [the replay](../Verification/run1.log).

---

## 0. Notation

Each y is written as y = (a+√D)/2 with minimal polynomial t² − a·t − c, where c = (D−a²)/4.

| y | a | D | c | first 8 trits |
|---|---|---|---|---|
| √2 | 0 | 8 | 2 | 10201122 |
| 2√2 = √8 | 0 | 32 | 8 | 21110022 |
| φ | 1 | 5 | 1 | 12120011 |
| 2φ = 1+√5 | 2 | 20 | 4 | 02010100 |

The remaining symbols are as follows.

* Digits are d_j = ⌊3^j y⌋ − 3⌊3^{j−1} y⌋ for j ≥ 1. They are one-based fractional places.
* N_j = ⌊3^j y + 1/2⌋ is the nearest integer and u_j = 3^j y − N_j ∈ (−1/2, 1/2). Also w_j = N_j − 3N_{j−1} ∈ {−1, 0, 1} and r_j = |u_j|.
* **Lift:** F_j = N_j² − a·3^j·N_j − c·9^j. Since F_j = (N_j − 3^j y)(N_j − 3^j y′),

```math
F_j = -u_j\,(3^j\sqrt{D} - u_j).
```

* Support conventions: W(N) = ∑_{j<N} |w_{j+1}| in the brief equals W_*(N) = ∑_{i=1}^{N} |w_i| in Phase 66. Phase 67 Q's W(n) also includes w_0 = N_0. These are different normalizations.

## 1. S1 and S2: reconstruction (supplied lemmas, verdict **accepted**)

**S1.1.** Here sign sin(π3^j y) = (−1)^{⌊3^j y⌋}, and ⌊3^{j+1}y⌋ − 3⌊3^j y⌋ = d_{j+1}. Because 3 is odd, the sign flips from j to j+1 exactly when d_{j+1} = 1. The checker confirms this on all four orbits for j ≤ 1200 using integer parity. Let V − |S| be computed over 0 ≤ j < N. It equals twice the smaller of the positive and negative masses. At each flip start, |u_j(y)| = sin(π r_j) ≥ sin(π/3) = √3/2, because a flip needs r_j > 1/3. Flip starts alternate in sign, so V − |S| ≥ √3·⌊C₁/2⌋. With finitely many flips, one of the two masses is bounded. Accepted.

**S1.2.** If V_{a,m} > |S_{a,m}|, both signs occur among j = a, …, m−1. Hence d_i = 1 for some i with a+1 ≤ i ≤ m−1. Accepted.

**S1.3.** Fix a common sign and put v_j = ±u_j. Then v_{j+1} = 3v_j − 4v_j³, because the polynomial is odd and there is no flip. Expanding, −v(v − 1/√2)² = −v³ + √2·v² − v/2 and (v − v_{j+1})/4 = v³ − v/2. Their sum is √2·v² − v, which is the stated identity. Summing over a ≤ j < m on a 1-free band where all v are positive gives

```math
\sqrt2\,B_{a,m} - |S_{a,m}| = -\sum_{j} v_j\,(v_j - 1/\sqrt2)^2 + (v_a - v_m)/4 \le 1/4 .
```

Equality in the sum term needs v_j = 1/√2, which means r_j = 1/4. That is the alternating 02 orbit. Accepted.

**S2.** The claim is V_{0,N} ≥ W(N)/√2 − (1/√2 − 1/2) and B_{0,N} ≥ W(N)/2 − 1/4 for every N and every irrational y. Proof outline:

1. w_{j+1} ≠ 0 exactly when r_j > 1/6. Call j *high* if r_j ≥ 1/4 and *low* if 1/6 < r_j < 1/4.
2. A high term alone gives sin(πr) ≥ 1/√2 and sin² ≥ 1/2.
3. A low j has r_{j+1} = 1 − 3r_j ∈ (1/4, 1/2), so j+1 is high and w_{j+2} ≠ 0. Pair the two terms. A low index can never be the high partner of another pair, so pairs do not overlap.
4. On [1/6, 1/4] the pair satisfies sin(πr) + sin(3πr) ≥ √2. Both summands are concave there, since 3r ≤ 1, and the endpoint values are 3/2 and √2.
5. For the squares, sin²(πr) + sin²(3πr) = 1 − cos(4πr)·cos(2πr) ≥ 1, because cos(4πr) < 0 < cos(2πr) on (1/6, 1/4).
6. The only unpaired loss is a low j = N−1, whose partner lies outside the range. It costs 1/√2 − 1/2 (sine) or 1/4 (square).

The argument uses no condition on the starting index. On a band [a, m) the same bound holds with W counted over that band, and the only loss is again at the right end.

The checker verifies three things exactly for all four orbits and every j < 1200: "low ⇒ next is high", and "w_{j+1} ≠ 0 ⇔ r_j > 1/6". It also checks both inequalities on every prefix N ≤ 900 with certified enclosures (sine widths below 3·10⁻⁶³). Accepted.

**Sharpness.** At y = 1/4 (the alternating 02 orbit), r_j = 1/4 for every j and ⌊3^j/4⌋ is always even, which the checker verifies. So V = W/√2, B = W/2 and W/√2 − |S| = 0 exactly. The constant 1/√2 in the signed criterion cannot be improved by any unsigned argument. **Prior art:** no literature search was possible in this run. The lemmas are supplied starting material (brief §5), not C discoveries.

## 2. Phase 66 Support coefficients (verdict **accepted, with no room to improve**)

[quadratic.py](quadratic.py) recomputes every constant from scratch, with independent cube-root brackets at 2⁻⁶⁰ and directed choices.

* p = 2/3, C = (5^p+4^p)/(4^p+2^p) ∈ (1.325429, 1.325430), and a = 2^{−2/3} > 0.62996.
* C − a > 0.69, C³ > 9/4, (2/3)(3/4)^{1/3} < 0.63 and C − 0.63 > 0.69.
* The integral ∫₀^r (r²−u²)² du equals 8r⁵/15.
* The final chain is checked with the coefficient of 𝔼Z² negative, so its lower bound is used. The m-slope uses C_hi together with (C_lo − 1)·a_lo. The constant term uses (C_hi − 1)·a_hi. The bracket is positive and increasing because its slope exceeds 0.69. The chain gives a contradiction at L = 1.9862.

I also checked the stochastic step. Pr(Z < t) ≥ √t makes Z stochastically at most U². Since (r² − Z)₊² is decreasing in Z, 𝔼(r² − Z)₊² ≥ ∫₀^r (r²−u²)² du. The pointwise identity Z² ≥ (r²−Z)₊² − r⁴ + 2r²Z then gives the stated 𝔼Z² bound.

**Quantitative remark (new, minor).** The chain as written closes for every L ≤ 1.986307 (bisection with directed bounds). The best r on the grid 0.50…0.75 is 67/100, which gives at most 1.986363. The margin above the published 1.9862 is therefore about 10⁻⁴, and tuning r cannot move the cube-root constant appreciably. Moving it needs a new loss term, not new parameters. The Phase 65 constant [6 + (6/5)((2/3)^{1/3} + (1/6)^{1/3})]^{1/3} > 1.975422 also re-checks.

## 3. The signed target for each root

Under eventual omission of trit 1 after A, the sine sign is constant from A onward. For N > A this gives |S_{0,N}| ≥ V_{0,N} − 2V_{0,A}. Combined with S2:

| y | support input (normalization W_*) | sufficient for recurrence of trit 1 |
|---|---|---|
| √2 | liminf W_*(N)/N^{1/3} > 1.9862 (Phase 66 Support, Paper proof with rational certificate) | \|S_{0,N}\| < 1.40445·N^{1/3} on an unbounded set of N |
| φ | W_*(N) ≥ ⌊log₂ N⌋ (Phase 67 Doubling byproduct) | \|S_{0,N}\| < (1/√2)·log₂N − K on an unbounded set, for every K |
| 2√2, 2φ | W_*(N) ≥ ⌊log₂ N⌋, **new in §5, outer case** | same logarithmic target |

The threshold 1.40445 is a certified lower bound for 1.9862/√2. **Finite measurement only:** for √2, the certified |S_{0,N}| lies below 1.40445·N^{1/3} at 726 of the 893 cuts 8 ≤ N ≤ 900, with S_{0,900} = −6.409013…. This is consistent with the needed property but proves nothing about infinitely many N. In a random model |S| has typical size √(N/2) but returns near 0 infinitely often. So the target is a return property of one lacunary sum at one point, and no square-root upper bound can deliver it.

## 4. C2: the inherited count, untangled (a correction, kept separate from research)

The pinned Doubling theorem has two parts. (i) For n ≥ 2, positions n+1…2n contain a change. (ii) For n ≥ 3, positions n+1…2n−1 contain a change. A change "inside" a window of positions means a left index i with d_i ≠ d_{i+1} in [n+1, 2n−1] for (i), or in [n+1, 2n−2] for (ii). T(N) counts left indices i ≤ N−1.

* **Inherited statement.** The text says "Taking n = 2^k+1 for 1 ≤ k ≤ ⌊log₂(N−2)⌋ … at least 2+⌊log₂(N−2)⌋ changes." Window k has left indices [2^k+2, 2^{k+1}+1]. It lies inside i ≤ N−1 iff 2^{k+1} ≤ N−2. The stated range is therefore wrong at both ends. It includes k = ⌊log₂(N−2)⌋, which is never inside, and it omits k = 0 (n = 2, i = 3), which part (i) covers. The correct range is 0 ≤ k ≤ ⌊log₂(N−2)⌋ − 1, which has the same number of windows. **So the bound 2+⌊log₂(N−2)⌋ is true, but its explanation double-counts the last window and omits the first.** The checker confirms the index arithmetic for 4 ≤ N ≤ 4096 and the bound on both orbits for N ≤ 1200.
* **Repaired inequality (verdict accepted).** For N ≥ 4, T(N) ≥ 3 + ⌊log₂(N−3)⌋. The first four trits are 1020 (√2) and 1212 (φ), giving 3 changes at i = 1, 2, 3. Take n = 2+2^k with k ≥ 0 in part (ii). The left-index ranges are [3+2^k, 2+2^{k+1}]: contiguous, disjoint and starting at 4. Window k is inside iff 2^{k+1} ≤ N−3. That gives ⌊log₂(N−3)⌋ windows, and no edge is counted twice. The checker confirms the inequality for 4 ≤ N ≤ 1200 on both orbits. It is attained at 5 cuts each and never violated.
* This beats the inherited bound by one for most N. The Phase 67 files are left untouched.

## 5. Signed quadratic lift: exact laws (s = 1, 2, both roots)

All identities below are proved here and checked exactly for j ≤ 1200 on the four orbits. **Paper proof + Finite certificate.**

* **L1 (recurrence).** F_{j+1} = 9F_j + 6w_{j+1}N_j + w_{j+1}² − a·3^{j+1}·w_{j+1}. Across a zero run of length g−1 followed by w_k ≠ 0, where k = j+g:

```math
F_{j+g} = 9^{g}F_j + 2w_{j+g}\,3^{g}N_j + 1 - a\,3^{j+g}w_{j+g}.
```

* **L2 (sign).** sign F_j = −sign u_j. This follows from the displayed factorization, since N_j − 3^j y′ > 0.
* **L3 (exact trit-1 test).** d_j = 1 ⟺ w_j·F_j < 0. The proof has two cases.
  * If d_j = 1, then |3u_{j−1}| ∈ (1, 3/2). So w_j = sign u_{j−1} and u_j = 3u_{j−1} − w_j keeps that sign.
  * If 1/2 < |3u_{j−1}| < 1, then u_j has the opposite sign.
  * Equivalently: ternary 1 recurs in y iff (N_j − 3N_{j−1})(N_j² − a·3^j·N_j − c·9^j) < 0 for infinitely many j.
* **L4 (3-adic run law).** F_j ≡ w_j² (mod 3) for j ≥ 1, and w_j = 0 ⇒ F_j = 9F_{j−1}. Hence v₃(F_j) = 2·(j − j*), where j* ≤ j is the last index with w_{j*} ≠ 0. The 3-adic valuation of the lift records exactly the current zero-correction run.
* **L5 (alternation).** For consecutive nonzero corrections j < k: w_k = −w_j ⟺ d_j ≠ 1. This holds for every pair, with no omission hypothesis. Under omission, nonzero corrections alternate. Moreover (−1)^{N_j}·sign F_j is invariant except at trit-1 positions, where it flips. This invariant is −sign of the S1 sine, so it adds no information beyond S1.
* **Gap law under omission.** Let w_j ≠ 0, and let k = j+g be the next index with w_k ≠ 0. Then r_{k−1} = 3^{g−1}·r_j > 1/6, and positions j+1…k−1 carry no 1. Moreover d_k = 1 iff r_{k−1} > 1/3, and d_{k+1} = 1 iff r_{k−1} < 2/9, because r_k = 1 − 3r_{k−1}. So "no 1 at positions j+1…k+1" is equivalent to 2/9 < 3^{g−1}·r_j < 1/3. Using the factorization of F_j, with ε_j = O(3^{−j}):

```math
\tfrac{2}{3}\,3^{\,j-g}\sqrt{D}\,(1-\epsilon_j) < |F_j| < 3^{\,j-g}\sqrt{D}\,(1+\epsilon_j).
```

The ternary size of the primitive norm value measures the next gap. The interval (1/6, 2/9) for 3^{g−1}·r_j forces a 1 at position k+1, one step after the correction.

**New small theorem (s = 2 doubling windows).** For y = 2√2 and every n ≥ 3, and for y = 2φ and every n ≥ 2, the ordinary ternary digits at positions n+1…2n are not all equal. Both cutoffs are exact.

* 2√2 = 2.828… has trits 2,1,1,1,0, so n = 2 fails.
* For 2φ, n = 1 is a single digit.

*Proof.* Use the Phase 67 Doubling reduction with q = 3^n. A constant 0 or 2 block gives |qx − P| < 1/q. A constant 1 block gives |2qx − P| < 1/q with P odd. Then N = P² − A·a′²·q² is a nonzero integer with |N| < a′·√Δ + q⁻². Here a′ = 1 for the outer case and a′ = 2 for the middle case. Since 2φ = 1+√5 has the fractional digits of √5, use x = √8 (A = 8, Δ = 32) and x = √5 (A = 5, Δ = 20).

*x = √8, outer (|N| ≤ 5).*
* N ≡ P² (mod 8) and N ≡ P² (mod 3). This leaves N ∈ {1, 4}.
* N = 1: the consecutive coprime numbers (P−1)/2 and (P+1)/2 would have product 2·9^n, which is impossible for n ≥ 1.
* N = 4: P = 2P′ with P′² − 2·9^n = 1. Then P′ is odd, so 8 divides the left side, but 2·9^n ≡ 2 (mod 8).

*x = √8, middle (|N| ≤ 11, P odd, so N ≡ 1 mod 8).*
* Candidates are N ∈ {−7, 1, 9}, and −7 fails modulo 3.
* N = 1: consecutive coprime factors with product 8·9^n force {8, 9^n} consecutive, so n = 1 (P = 17).
* N = 9: then 3 | P and the same equation holds at exponent n−1, so n = 2 (P = 51, since 51² − 32·81 = 9).
* Hence n ≥ 3 is excluded.

*x = √5, outer (|N| ≤ 4).*
* q is odd, so N ≡ P² − 5 ∈ {3, 4, 7} (mod 8). Modulo 3 this leaves N = 4, because N = 3 would force 9 | N.
* (P−2)(P+2) = 5·9^n with coprime odd factors 4 apart forces {5, 9^n}, so n = 1.

*x = √5, middle (|N| ≤ 8, N ≡ 5 mod 8).*
* The candidates are N ∈ {−3, 5}. N = −3 would need 9 | N, and N = 5 ≡ 2 is not a square mod 3. So the middle case is excluded for all n ≥ 1. ∎

**Corollary.** For both s = 2 numbers, W_*(N) ≥ ⌊log₂ N⌋ for N ≥ 2. Use the windows n = 2^k with k ≥ 1 and the outer case: an all-zero correction window forces |3^n x − N_n| < 1/(2·3^n). Also w₁ ≠ 0. The checker verifies the windows to n < 600, finds the constant windows exactly at n ∈ {1, 2} (2√2) and n = 1 (2φ), and verifies W_* ≥ ⌊log₂ N⌋ to N = 1200 for all four numbers.

**Scope.** This is a statement about changes. By the doubling-carry identity, a change of x inside a 1-free window of x is a trit 1 of 2x. So the theorem gives only the known disjunction, "1 in x or 1 in 2x within each window", not a fixed digit. **Priority is unchecked.** It extends Phase 67 Doubling (s = 1) to s = 2, and V should compare it with GF-514 and Goel's preprint before any credit. The shorter window n+1…2n−1 is constant only at n = 2 for both numbers when n < 600. That is a measurement only; no proof is given here.

## 6. Globally initialized paths: what blocks the lift (**retained obstruction**, paper proof)

Define, for any real z, G_j(z) = N_j(z)² − a·3^j·N_j(z) − c·9^j, using the *same* integers a, D and c.

1. **L1 and L4 are universal.** They use only N_{j+1} = 3N_j + w_{j+1}, so they hold verbatim for every z. The same is true of the parity relation N_{j+1} ≡ N_j + w_{j+1} (mod 2) and of every congruence of G_j modulo any fixed M that follows from these three relations. In particular they hold for every z whose expansion is eventually 1-free, for example z = y truncated after a late position and continued by any 0/2 tail. *Consequently no argument from the recurrence and congruences of the lift alone can force a trit 1.* This is the precise reason behind the brief's warning that "a congruence any artificial local path satisfies is suspect", and it explains the BA-303 unit-error paths.
2. **The sign laws identify y.** For z ≠ y, eventually 3^j|z − y| > 1. Then G_j(z) has the eventually constant sign of y − z, because the first factor is 3^j(z − y) − u_j(z), and |G_j(z)| ≍ 9^j. So L2, L3 and the gap law (with integer F_j of size O(3^j)) hold for infinitely many j only when z = y. Every successful proof must use the archimedean size or sign of F_j at unboundedly many scales. That is a Diophantine statement about the fixed number y.
3. **Equivalence with a known open problem.** For irrational y, trit 1 fails to recur exactly when {3^A y} lies in the middle-third Cantor set 𝒞 for some A. So "trit 1 recurs in y" is equivalent to "y ∉ ∪_A 3^{−A}(ℤ + 𝒞)". For y = √2, 2√2, φ, 2φ this is Mahler's question (1984) on algebraic irrationals in the Cantor set, specialized to one quadratic number, and the occurrence record EOP-13 says the same. Adamczewski–Bugeaud complexity bounds do not exclude a 0/2 tail of full complexity. *Literature was not rechecked online in this run. The attribution to Mahler is from memory and must be confirmed by V.*
4. **The globally initialized lift adds no information beyond the orbit.** Starting from F₀ (2, 8, 1, 4 for the four roots) with the true signs, the lift (N_j, F_j) is just the orbit. It is the unique integer path with |F_j| < (1/2)(3^j√D + 1/2), because consecutive admissible N differ by 1 and only one lies within 1/2 of 3^j·y. Global initialization therefore excludes every "artificial path" automatically, and the remaining content is exactly the archimedean condition in item 2. A contradiction must come from a statement such as "the primitive values F_{j_t} ≡ 1 (mod 3), of size ≍ 3^{j_t − g_{t+1}}, cannot alternate in sign forever". That is a growing chain of S-unit-type constraints (compare GF-537, which used Evertse and Schlickewei as external inputs). No such statement was obtained.

## 7. What to try next (ranked)

1. **Primitive-norm chain.** Under omission, put G_t = F_{j_t} at the nonzero corrections. Then G_t ≡ 1 (mod 3), sign G_t = w_{j_t} alternates, |G_t| ∈ ((2/3)·3^{j_t − g_{t+1}}·√D·(1−o(1)), 3^{j_t − g_{t+1}}·√D·(1+o(1))), and L1 links G_{t+1} to G_t, N_{j_t} and g_{t+1}. Seek a parity or quadratic-residue contradiction that uses *both* the alternation and the size window. Size alone is shared by Cantor-tail z after truncation, and congruence alone is shared by all z (§6). Concretely, test whether G_t·G_{t+1} < 0 is compatible with the norm-form genus modulo 8·3. Since −1 is a norm in ℚ(√2) and ℚ(√5), expect no local obstruction, which would be a negative result worth recording.
2. **Return of S at exceptional cuts.** The √2 target in §3 needs |S_{0,N}| < 1.40445·N^{1/3} infinitely often. Look for cuts N where the Pell structure (Phase 67 Thm 4: s·3^m ≤ q_k·q_{k+1}) forces a sign change in a band. A forced sign change is exactly S1.2. A band-local forced change would be the result itself; nothing weaker helps.
3. **Support ceiling.** §2 shows the current moment chain is saturated at about 1.98631. Any improvement of the cube-root constant needs a new loss term. It is low priority, because a constant does not cross the signed gap.

## Claim ledger (C)

| Item | Status | Evidence | Origin |
|---|---|---|---|
| S1.1–S1.3, S2 inequalities | accepted | Paper proof + exact/certified checks | supplied (brief §5) |
| Sharpness at the 02 orbit | accepted | Paper proof + exact check | supplied idea, checked here |
| Phase 66 Support 1.9862 | accepted; chain ceiling ≈ 1.98631 (new minor) | Independent rational recomputation | Phase 66 |
| Inherited C2 explanation | **repaired**: k-range off by one at both ends, count true | Paper + finite index check | Phase 67 correction |
| T(N) ≥ 3+⌊log₂(N−3)⌋ | accepted | Paper proof + check N ≤ 1200 | supplied, proved here |
| L1–L5 and the gap law | accepted (largely reformulations; L3 and L4 are explicit here) | Paper proof + exact check j ≤ 1200 | C (closest prior: Phase 67 Prop 1, Phase 66 Ternary C1) |
| s = 2 doubling windows (2√2 for n ≥ 3, 2φ for n ≥ 2, exact) and W_* ≥ ⌊log₂N⌋ | new, priority unchecked | Paper proof + finite check | C |
| Obstruction §6 (lift universality and Cantor equivalence) | accepted as a barrier | Paper proof | C; Mahler attribution unverified |
| Recurrence of trit 1 in √2, 2√2, φ, 2φ | **open** | none | — |
