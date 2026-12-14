# Sharpness of the (log X)² count in Appendix A

Research sub-agent note, Phase 66. Outside the repository. No repo edits. Internal AI work, not independent human review.

## 0. Answer

There is an infinite word over {0,…,b−1} with

- **(H)** L(i,j) ≤ j + θ·log_b j for every 0 ≤ i < j once j ≥ t₁, and L(i,j) ≤ j + O(1) for the finitely many smaller j. Here θ > 0 is any fixed constant. The constant θ = 1 is the borderline for e, because (3) of Appendix A reads L < j + log_b j + log_b(32 log₂b) + o(1).
- **(Ω)** For X ≥ 2, the set E(X) = {n ≤ X : ∃ i < j ≤ n, L(i,j) ≥ n} has at least θ·(ln X)² / (2 ln 2 · ln b) − O(log X) elements.

Two explicit constructions:

| Word | Witness pairs | Status |
|---|---|---|
| **Z** (zero runs, no randomness) | (i,j) = (t, t+1), lag 1 | **Paper proof** (§2), finite check agrees |
| **S** (self-similar prefix) | (i,j) = (0, j_m), lag j_m | lower count **proved**; upper bound (H) **finite certificate only** (§4) |

Both attain the exact borderline. L(t,t+1) − (t+1) = ⌊θ log_b t⌋ − 2 in Z, and L(0,j_m) − j_m = ⌊θ log_b j_m⌋ in S.

**Consequence for e.** Appendix A reaches (log 2X)² from three ingredients: the pointwise bound (3), the same-lag grouping of A3, and an O(log X) count of j with L ≥ j (A4). These three alone cannot give o((log X)²). The sharpness word S also respects the even-base variable-lag restriction i ≲ log₂j, because it uses i = 0. Details are in §5.

## 1. Notation

L(i,j) is the common prefix length of the tails starting at positions i+1 and j+1, as in Appendix A. E(X) is as above, which is the K = 0 set of Appendix A. Write g_k = t_{k+1} − t_k.

## 2. Construction Z (fully deterministic)

**Definition.** Fix b ≥ 2, θ > 0 and an integer t₁ ≥ 4. Put t₀ = 0, r_k = ⌊θ log_b t_k⌋ and

```math
t_{k+1} = 2 t_k + r_k + 1 .
```

Let x_p = 1 if p ∈ T = {t_k : k ≥ 1}, and x_p = 0 otherwise. Any nonzero digits may be used at the t_k. Equal digits are the worst case, and the proof below handles them. So x is zero runs of length t_k + r_k between single separators. Then g_k = t_k + r_k + 1 is strictly increasing, because g_{k+1} − g_k = g_k + r_{k+1} − r_k > 0.

**Lemma Z1 (witnesses).** L(t_k, t_k+1) = t_k + r_k − 1.

*Proof.* The positions t_k+1,…,t_{k+1}−1 are all zero. For m ≤ g_k − 2 both x_{t_k+m} and x_{t_k+1+m} lie in this run. At m = g_k − 1 the second index is t_{k+1}, which is a 1, and the first is 0. ∎

Hence every n with t_k + 1 ≤ n ≤ t_k + r_k − 1 lies in E, taking j = t_k + 1 ≤ n ≤ L. Each k contributes r_k − 1 lengths.

**Lemma Z2 (upper bound for every pair).** For i < j let t_c be the first element of T above i and t_e the first above j. Then c ≤ e and

```math
L(i,j) \le j + r_{e-1} \quad\text{or}\quad L(i,j) \le j + r_{c-1}.
```

In particular L(i,j) ≤ j + θ log_b j for j ≥ t₁.

*Proof.* Write ℓ = L(i,j), u = t_c − i and v = t_e − j. The first ℓ symbols agree iff T∩[i+1,i+ℓ] and T∩[j+1,j+ℓ] have the same offsets and digits.

- **(a) ℓ < v.** Then no element of T lies in the j-window, so also ℓ < u. Since t_{e−1} ≤ j,

  ```math
  \ell \le t_e - j - 1 = j + (t_e - 2j - 1) \le j + t_e - 2t_{e-1} - 1 = j + r_{e-1}.
  ```

- **(b) ℓ ≥ v.** Then the least offsets must coincide, so u = v and t_e − t_c = j − i > 0, which gives e > c. The next element of T is at offset w = t_{c+1} − i on the i side. On the j side the next element is at t_{e+1} − j = g_e + u > g_c + u = w, because g is strictly increasing. The position j + w = t_e + g_c lies strictly between t_e and t_{e+1}, so it is 0. The i side shows a 1 at offset w, so ℓ ≤ w − 1 = t_{c+1} − i − 1. Also j = i + (t_e − t_c) ≥ i + g_c = i + t_{c+1} − t_c. Since i ≥ t_{c−1},

  ```math
  \ell - j \le t_c - 2i - 1 \le t_c - 2t_{c-1} - 1 = r_{c-1}.
  ```

- **Last step.** Finally t_{e−1} ≤ j and t_{c−1} ≤ i < j, so r_{e−1}, r_{c−1} ≤ θ log_b j. ∎

**Attainment (case b).** Equal digits at t_c and t_e with e = c+1 and i = t_{c−1}, j = t_{c−1} + g_c give L − j = r_{c−1}. A computer run for b = 2 found (i,j,L) = (406, 1237, 1245) with L − j = 8 = r_{c−1}. So Lemma Z2 is exact and the second family also contributes lengths.

**Theorem Z.** For this word, (H) holds for every θ. If θ = 1 and r_k is replaced by ⌊log_b t_k + log_b(32 log₂b)⌋ + 1, the word obeys Appendix A (3) up to an additive constant and still has the count below. With t_k ≤ C·2^k and r_k ≥ θ(k log_b 2) − O(1),

```math
|E(X)| \ \ge\ \sum_{t_k + r_k - 1 \le X} (r_k - 1)\ \ge\ \frac{\theta\,(\ln X)^2}{2\ln 2\,\ln b} - O(\log X).
```

*Proof.* Lemmas Z1 and Z2, summed over k ≤ log₂X − O(1). ∎

*Why zero runs.* A zero run starting after position t has length at most t + log_b t + O(1) under (3). This is exactly the A3 / B1 mechanism, and the run placed at lag 1 realises it.

**Randomised variant Z′ (Borel–Cantelli).** Take t_k = λ^k·t₁ with integer λ ≥ 3. Plant separators at t_k and t_k + t_k + r_k + 1 and zeros between. Make all other digits iid uniform. A pair (i,j) not inside one run forces many independent equalities between free digits: at least ℓ minus the number of planted-planted edges, up to a bounded correction. The correction counts free segments of the matching chains that lie between two fixed digits. Planted blocks are separated by free gaps of length ≥ (λ−2)t_k, so a window of length ≥ j cannot be almost entirely planted unless it sits in a single block. A union bound over pairs, with ℓ = j + A log_b j and Σ_j j·b^{−A log_b j} < ∞, then gives (H) almost surely for large A. **This is an outline, not a written proof.** Simulation: b = 2, J = 2500, seeds 1 and 2 gave max(L − j) = 9, with exceptional intervals exactly [t_k + 1, t_k + r_k − 1] and no pair above j + log_b j. Free digits remove the second family and make the word less degenerate. They also leave a density-≥1/2 zero stretch at every scale 2t_k, so the word is far from normal.

## 3. Finite certificate for Z

Script: `local-scratch`. Exact integer comparison over all pairs i < j ≤ J, run as `python -I -B sharp.py Z 2 1500`.

| Run | max(L − j) | Exceptional n ≤ J | Notes |
|---|---|---|---|
| Z, b = 2, J = 1500, t₁ = 8, θ = 1 | 8 | 88 | worst pair (406, 1237, 1245); only j ≤ 13 exceed log_b j |
| Z with alternating digits, b = 3, J = 1500 | 5 | 28 | worst (0, 1, 6), early |
| Zr (random free digits), b = 2, J = 2500, two seeds | 9 | 33 and 34 | exceptional intervals exactly [t+1, t+r−1] |

These are finite measurements only. The J = 1500 run has about 10 runs, so it only confirms the structure.

## 4. Construction S (witness at i = 0, the e-compatible shape)

**Definition.** Let P₁ be any word of length j₁. Put r_m = ⌊θ log_b j_m⌋, and choose a symbol c_{m+1} ≠ P_m[r_m+1] (this requires r_m + 1 ≤ j_m). Define

```math
P_{m+1} = P_m\,P_m\,P_m[1..r_m]\,c_{m+1}, \qquad j_{m+1} = 2j_m + r_m + 1, \qquad x = \lim P_m .
```

One may instead append a longer random block W_{m+1}, whose first symbol must again differ from P_m[r_m+1].

**Lemma S1 (proved).** L(0, j_m) = j_m + r_m exactly.

*Proof.* x = P_mP_mP_m[1..r_m]c_{m+1}… For 1 ≤ s ≤ j_m + r_m, x_{j_m+s} = x_s, because the second copy of P_m gives x_{j_m+s} = P_m(s) for s ≤ j_m, and the third copy gives equality for the remaining s ≤ j_m + r_m. At s = j_m + r_m + 1 the left side is c_{m+1} and the right side is P_m[r_m+1], which differ. ∎

So E ⊇ ⋃_m [j_m, j_m + r_m]. With j_{m+1} ≈ 2j_m and r_m ≈ θ log_b j_m ≈ θ m log_b 2 + O(1), the count is the same θ(ln X)²/(2 ln 2 ln b) − O(log X) as in Z.

**Upper bound (H) for S.** Not proved. Structure: within [1, 2j_m + r_m] the word has period j_m, so (i, i+j_m) has L = j_m + r_m − i and L − j = r_m − 2i ≤ r_m. A proof must show no other period/offset reaches j + O(log j). One route uses Fine–Wilf: two periods j_m and j_{m'} on a common prefix of length < j_m + j_{m'} − gcd do not force a common period, and one then examines the finitely many shapes of repetition with start ≤ j and end ≥ 2j. I did not finish this.

**Finite certificate.**

| Run | max(L − j) | Exceptional n ≤ J | Result |
|---|---|---|---|
| S, b = 2, j₁ = 6, θ = 1, J = 1500 | 10 = r at j = 1300 | 60 | no pair above log_b j |
| S, b = 3, J = 1500 | 6 | 38 | no pair above log_b j |
| S, b = 2, J = 6000 | 12 = r at j = 5234 | 85 | exceptional intervals exactly [j_m, j_m + r_m] |
| Sr (random W_{m+1} of length j), b = 3, J = 2500, two seeds | 6 | 27 and 29 | no pair above log_b j |

No run was truncated by the array end. These support the claim that the upper bound holds. They do not prove it.

**Diophantine caveat.** The Appendix A inequality (2), C(q) > 1/(32 log₂q + 120) for all integers q, is a property of a real number, not of a word. For the real number with the S digits (b = 2, first 30000 digits) a continued-fraction check found one convergent with a_{n+1} = 47394 at q_n of 315 bits. That is about 4.6 times the Padé allowance 32·315 + 120, so this instance violates (2) at one q. The cause is carries: after the mismatch c_{m+1}, the following digits make the real tails very close. For Z the same check showed no violation beyond q = 1, where the initial zeros dominate. So the sharpness claim is for the combinatorial hypotheses (3), same-lag grouping and the count of j. It is not a claim that a real number satisfying (2) for all q has this digit pattern. A carry-safe version (mismatch digit at distance ≥ 2 from the period digit, so base ≥ 4) is untested.

## 5. What this blocks for e, and what it does not

**Blocks** (as methods, not as statements about e):

1. **Improving the per-group cost.** A3 charges O(log T) lengths per ratio-5/4 group, which is [j₁ − K, j₁ + log_b(32 j₁ log₂b + 120)]. Both Z and S attain this, to within an additive constant, in every ratio-2 scale. So any bound E(X,0) = o((log X)²) cannot come from (3) alone.
2. **Improving the count of j.** Appendix A4 gives O(log X) values of j with L(i,j) ≥ j. Z and S have Θ(log X) such j, each with L − j ≈ θ log_b j. So the product of a pointwise bound of strength (3) and a count of j of strength A_0 ≪ log X is attained. To beat log² one needs either (α) C(b^j − b^i) ≥ j^{−o(1)} for all but o(log X) of the relevant j, which is arithmetic of b^j − 1 beyond the Padé bound (2), or (β) o(log X) values of j.
3. **Reaching eventual exclusion by size or counting.** Both words have infinitely many j with L(i,j) ≥ j, spaced ratio 2. So a theorem "r(n) > 2n for all large n" cannot follow from (3) and counting alone. It needs an arithmetic exclusion at the actual q = b^j − b^i, in the spirit of Brief §4, R2 item 4: forcing a Padé coincidence q = gQ_t and tracking the cost g². This is the same obstacle as in the Appendix B1 remark that c > 2 on density-one lengths needs exclusion of infinitely many j. Whenever infinitely many j have L(i,j) ≥ j, the upper density of {n : r(n) ≤ cn} is at least 1 − 1/(c−1) for every c > 2.
4. **Even-base K = 0 restriction.** The Lean variable-lag theorem rules out i ≳ log₂(16(bj+4)). Word Z lies outside this regime, with i = j − 1. Word S sits inside it, with i = 0. So the variable-lag theorem plus (3) does not give o(log²). The remaining regime for e is exactly "e's tail at j repeats a short prefix of e", i.e. ‖(b^j − 1)e‖ < b^{−j}.

**Does not block:**

- Any statement about density one. The exceptional set is O(log² X) = o(X), and the examples confirm that size is correct. The density-one results for 2n + (1−ε)log_b n stand.
- The unrestricted claim E_b(X,K) ≪ (log 2X)² + ... itself. The example only shows that the order is correct for the combinatorial scheme. The leading constant of the (log X)² term is not determined.
- Any belief that e has finitely many exceptional n. Both words are far from normal. In Z the zeros have density ≥ 1/2 near each 2t_k. In S the prefix of length 2j_m + r_m is determined by j_m symbols, so its description length is about half its length. A normal number is expected to have first repeats of length-n blocks near b^{n/2}, so E(∞) should be finite for e. Nothing here supports or contradicts that expectation.
- Individual-digit questions. These words give no information on digit recurrence of e, on OB-16, on ternary recurrence, or on discrepancy.
- Other arithmetic inputs. Padé coincidences q = gQ_t, the signed half-integer bound, and the Theorem 1.2 height control for specific b^j − b^i are not modelled by these words. An improvement must use them.

## 6. Open items

1. Prove (H) for S, or replace S by a variant (long random W_{m+1}) with a written Borel–Cantelli proof.
2. Write the Borel–Cantelli proof for Z′ in full. The key lemma is: a window of length ℓ ≥ j and starting at i + 1 ≤ j with at most A log_b j free positions lies inside one planted block.
3. Decide whether a real-number realisation satisfying (2) for all q exists with the same L-profile, probably in base ≥ 4 with a carry-safe mismatch digit.
4. The value of the (log X)² leading constant is open. The ratio-2 spacing here is forced by the zero-run length t + r. Denser packings such as ratio 5/4 would increase it, and A3 only caps the per-group cost.

Evidence labels: Theorem Z and Lemmas Z1, Z2, S1 are **Paper proof**. The upper bound for S, the randomised variants and the continued-fraction check are **Finite certificate** or outline only. None of this is Kernel-verified.
