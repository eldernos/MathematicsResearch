# Referee report: ratio-4 fresh-block sharpness construction

Review sub-agent (Claude Opus 5.5), Phase 66. Standalone file. No repository edits, commits or delegates. **Evidence label for everything below: *Paper proof (proposed)*.** This is internal cross-model AI review, not independent human peer review. The checks in §6 are finite measurements only.

## 0. Verdict

**The proof is correct.** I could not break it. It needs five precisions (§3), and none of them changes the statement. It closes Open item 1 of `Sharpness.md`, because the upper bound (H) for a witness shape with i ≤ r/2 is now proved and not just certified. The leading constant is **(ln X)² / (4 ln 2 · ln b)**, half the constant of word S. The general ratio λ > 2 gives 1/(2 ln λ · ln b), which approaches the S constant but never reaches it (§4). With an allowance K the same word shows that the proposed bound E_b(X,K) ≪ (K + 1 + log X) log X from `Review-lags.md` has the correct order in both terms whenever K ≤ X^{1−ε} (§5).

## 1. The construction, fixed precisely

The alphabet is {0,1} ⊂ {0,…,b−1}, and positions start at 1. Fix a ratio λ ≥ 3 (the brief takes λ = 4) and set s_k = λ^k for k ≥ k₀. Write

- r_k = ⌊log_b s_k⌋,
- h_k = ⌈4 log₂ s_k⌉,
- E_k = 2s_k + r_k + 1.

E_{k₀−1} is computed from s_{k₀}/λ in the same way. Let P₀ be any binary word of length E_{k₀−1}. Stage k does the following. The prefix through E_{k−1} is the "old prefix" O_k.

1. **F_k.** Fill positions E_{k−1}+1, …, s_k with a binary block F_k. Every length-h_k window lying inside F_k must occur only once in F_k and must not occur in O_k.
2. **Copy.** For 1 ≤ u ≤ s_k + r_k, set x_{s_k+u} = x_u. This copies [1, s_k] and then [1, r_k].
3. **Breaker.** Set x_{E_k} = 1 − x_{r_k+1}.

Two properties follow:

- **(P1)** x_{s_k+u} = x_u for 1 ≤ u ≤ s_k + r_k. When u > s_k, both sides equal x_{u−s_k}.
- **(P2)** x_{2s_k+r_k+1} ≠ x_{s_k+r_k+1}.

Hence

```math
L(i,\ s_k+i) = s_k + r_k - i \qquad (0 \le i \le s_k + r_k).
```

## 2. The proof, checked line by line

**Existence of F_k (union bound).** The digits of F_k are iid uniform bits.

- *A window absent from O_k.* O_k is fixed, so each window–position pair matches with probability exactly 2^{−h}.
- *Two internal windows with shift d.* The constraints x_{P+t} = x_{P+d+t} form paths, one for each residue class mod d. These paths have no cycles, so the h constraints are independent and the probability is exactly 2^{−h}, overlapping windows included.

The total is at most (s/2)² · 2^{−h} + (s/2)(s/2 + O(log s)) · 2^{−h} ≤ s² · s^{−4} < 1. So F_k exists, chosen after everything before it. ✔

**Lemma A (lag forcing).** Suppose a length-2h_k segment of the j-window lies in the copied fresh block C_k = [s_k + E_{k−1} + 1, 2s_k]. Then p = j − i = s_k.

*Proof.* Its i-side counterpart lies in [1, 2s_k − 1]. That range splits into four regions, O_k, F_k, copy(O_k) and copy(F_k), with boundaries at E_{k−1}, s_k and s_k + E_{k−1}. Adjacent boundaries are about s/λ apart, which is much more than 2h, so the counterpart crosses at most one boundary. Some h_k-subpiece therefore lies inside one region. The matching j-side subpiece is an internal window of F_k, shifted by +s_k.

- If the subpiece is in O_k or copy(O_k), the window would occur in O_k. This is a contradiction.
- If it is in copy(F_k), uniqueness gives p = 0. This is a contradiction.
- If it is in F_k, uniqueness gives p = s_k. ∎

The brief's 4h is more than needed; 2h is enough. The splitting step is what makes "internal windows only" sufficient. Windows that straddle a boundary never need to be excluded.

**Lemma B (impossibility).** Suppose a length-2h_{k+1} segment of the j-window lies in F_{k+1}. Then this is impossible. The counterpart lies in [1, s_{k+1} − 1] and crosses at most the single boundary E_k. The O-piece contradicts absence from O_{k+1}, and the F-piece forces p = 0. ∎

**Coverage for c = 0.9.** Assume L(i,j) ≥ 0.9j, so the j-window contains [j+1, ⌊1.9j⌋].

- **Lemma A applies** for j from (s_k + E_{k−1} + 2h_k)/1.9 = (1 + 2/λ)s_k/1.9 + O(log s_k) up to 2s_k − 2h_k.
- **Lemma B applies** for j from (E_k + 2h_{k+1})/1.9 = 2s_k/1.9 + O(log) up to s_{k+1} − 2h_{k+1}.

The next A-range starts at (λ + 2)s_k/1.9. That is below λs_k − 2h exactly when λ > 2/0.9 ≈ 2.22. For λ = 4 it is 3.16 s_k. So every large j is covered. ✔

**Conclusion of A.** On A's range p = s_k, so i = j − s_k ≥ 0. This rules out j < s_k. By (P1) and (P2), L = s_k + r_k − i. Then:

- L ≥ 0.9j if and only if i ≤ (0.1s_k + r_k)/1.9;
- L − j = r_k − 2i ≤ log_b j;
- **L ≥ j if and only if i ≤ r_k/2.**

On the rest of A's range and on all of B's range, L < 0.9j.

**Small j.** Fix j. Lemma B at a later stage bounds L(i,j), so L(i,j) < ∞. Only finitely many lengths come from pairs with bounded j. ✔

**Theorem (proved on paper).** For all large j and all i < j, L(i,j) ≤ j + log_b j. For large j, L(i,j) ≥ j holds exactly for the pairs (i, s_k + i) with 0 ≤ i ≤ r_k/2. Every such i is at most ½ log_b j, which is far below the even-base cutoff 2^i > 16(bj + 4). So the word satisfies the conclusion of the Lean variable-lag theorem as well as Appendix A (3).

## 3. Precisions needed (none are errors)

1. **Binary alphabet in base b ≥ 3.** The breaker is "opposite" only inside {0,1}, so P₀ and every F_k must be binary. Either say so, or take any breaker digit ≠ x_{r+1}. The union bound then uses 2^{−h}, so h = ⌈4 log₂ s⌉ is correct as written.
2. **Scale of h in Lemma B.** Lemma B uses F_{k+1}'s own h_{k+1} = h_k + 4 log₂ λ + O(1). Using h_k would be wrong. A short word from F_k can recur inside a much later fresh block, so the window length must always be the one belonging to the block in which the segment lies.
3. **Explicit ranges.** For λ = 4:
   - Lemma A covers [0.79 s_k + O(log s_k), 2s_k − 2h_k];
   - Lemma B covers [1.053 s_k + O(log s_k), 4s_k − 2h_{k+1}].

   B also overlaps A's tail, and the two agree: on [s_k, 1.053 s_k] the pair (j − s_k, j) has L ≥ 0.9j and never reaches F_{k+1}.
4. **First stage and the threshold for "large".** P₀ is arbitrary and may produce early pairs above log_b j. The b = 10 run in §6 gives (0, 4, 8). This affects only O(1) lengths.
5. **Borderline version.** To meet (3) at equality up to o(1), replace r_k by ⌊log_b s_k + log_b(32 log₂ b)⌋. The proof is unchanged and the count gains O(log X).

## 4. Exact count and leading constant

For large X there is a constant C₀, coming from P₀, such that

```math
|E(X)| = C_0 + \sum_{k:\ s_k \le X} \min(r_k + 1,\ X - s_k + 1).
```

The large part of E is exactly the union of the intervals [s_k, s_k + r_k]. Pairs with i > 0 give [s_k + i, s_k + r_k − i], which adds nothing new. Hence

```math
|E(X)| = \frac{(\ln X)^2}{2\,\ln\lambda\,\ln b} + O(\log X).
```

- **λ = 4:** (ln X)²/(4 ln 2 ln b). For b = 2 this is (⌊log₄ X⌋ + 1)² + O(1), which is (log₂ X)²/4 + O(log X).
- **Range of λ.** Any λ > 2 works for the statement "L ≥ j only at lag s_k", because coverage with threshold c = 1 needs only λ > 2. The 0.9 threshold needs λ > 2.22. As λ → 2⁺ the constant tends to 1/(2 ln 2 ln b), which is the S constant. Within this family it is approached but not attained.
- **Upper bound.** The true extremal leading constant under (3), same-lag grouping and A4 remains **open**. This construction gives no upper bound.

## 5. Arbitrary allowances K

Take a stage with s_k ≥ 20K. A witness with L ≥ j − K has L ≥ 0.9j, so the analysis in §2 applies. The witnesses are (i, s_k + i) with i ≤ (r_k + K)/2, and they produce exactly the interval [s_k − K, s_k + r_k]. Each such stage therefore contributes K + r_k + 1 lengths. This gives

```math
|E(X,K)| \ \ge\ \sum_{20K \le s_k \le X} (K + r_k + 1) \ \asymp\ (K + 1 + \log X)\,\log\frac{X}{K} .
```

For K ≤ X^{1−ε} this matches the order of the bound (K + 1 + log X) log X proposed in `Review-lags.md`. That bound uses only a global ceiling L ≤ j + F(j), and this word satisfies that ceiling with F = log_b. So **both the K log X term and the (log X)² term are attained.**

For stages with s_k < 20K I make no exact claim. Lengths below about 20K can be exceptional for trivial reasons, and that costs at most O(K) lengths.

## 6. Finite checks (finite measurements only)

Script: `local-scratch`. It builds F_k by rejection sampling under the conditions in §1 and checks all pairs i < j ≤ 2s_K exactly. No window was truncated.

| Run | max(L − j − log_b j) | Pairs with L ≥ 0.9j and j ≥ 64 | Not of the form (i, s_k + i), i ≤ (0.1s + r)/1.9 | E \ ⋃[s_k, s_k + r_k] |
|---|---|---|---|---|
| b = 2, λ = 4, s up to 4096 | 0 | 307 | none | {2, 5} (from P₀) |
| b = 3, λ = 4, s up to 1024 | 1 (pair (0, 1, 2)) | 80 | none | {1, 2} |
| b = 10, λ = 4, s up to 1024 | 3.4 (pair (0, 4, 8)) | 75 | none | {1, 4, …, 8} |
| b = 2, λ = 3, s up to 2187 | 0 | 190 | none | {1} |

In every run, the predicted intervals were all present.

## 7. Scope and remaining caveats

- **Combinatorial scheme only.** The construction shows that the combination of (3), same-lag grouping, the A4 count and the even-base start restriction cannot give o((log X)²) or eventual exclusion. It says nothing about e.
- **Diophantine realisation.** Whether a real number with these digits satisfies Appendix A (2) for *all* q is untested. In bases b ≥ 3 the binary alphabet avoids the carry cancellation found for S at q = b^{s_k} − 1, because the signed tail has |Σ e_t b^{−t}| ≤ 1/(b − 1) < 1. This does not establish (2) for other q.
- **Nonnormality.** The word uses only the digits 0 and 1, so in base b ≥ 3 it is grossly nonnormal. This is irrelevant to the sharpness claim.
- **Evidence.** The theorem in §2 is a *Paper proof (proposed)*, not kernel-verified. §6 is a finite certificate. This review is cross-model AI review, not independent human peer review.
