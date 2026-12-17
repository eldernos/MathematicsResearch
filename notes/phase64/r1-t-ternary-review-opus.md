# Phase 64 R1-T · Referee report on the ternary quadratic note (Claude Opus 5.5)

**Reviewed:** [`w1-t-ternary-quad-astra.md`](w1-t-ternary-quad-astra.md) and [`phase64_w1_t_ternary_quad_astra.py`](../../scripts/phase64_w1_t_ternary_quad_astra.py), as they stood in the uncommitted worktree on branch `research/phase-64-classical-digit-laws` (base `eb07a77d`).
**Cross-references read:** [Phase 63 exchange](../phase63/w2-ex-quad-ternary-ac-astra.md), §§1, 2 and 5 (equations (2)–(5) and (14)).

**Verdict: Accept with minor fixes.** I found no Critical or Major issues. I rederived every load-bearing step from scratch. I found no arithmetic slip, sign error, quantifier failure or boundary failure. The minor items below concern exposition of steps that are correct.

*This is a cross-model review. It is not independent human peer review.*

## 0. Replay

| Check | Result |
|---|---|
| `python -I -B scripts/phase64_w1_t_ternary_quad_astra.py` | exit 0, stderr 0 bytes |
| `python -I -B -O …` | exit 0, stderr 0 bytes |
| stdout, both modes | byte-identical |
| SHA-256 of source after LF normalization | `d590eeda…528f314a`, matches the note |
| SHA-256 of stdout after LF normalization | `15c63e3b…22f6861`, matches the note |
| Table values (counts, last failure 30/20, trial counts, longest run 1/5, first defect 10/9, inexact edges 2045/2888) | reproduced exactly |
| `assert` in the script | none. Every check raises `ArithmeticError` through `check`, so `-O` cannot disable it |
| Floats | none in any check. The budget checks use `Fraction`. Radicals are replaced by `isqrt` upper bounds |
| Benchmark and registry mutations | none. `git diff --stat HEAD` is empty, and only untracked `notes/phase64/` and `scripts/phase64_*` exist |

I also wrote an **independent** integer reimplementation of the relaxed path, sharing no code with the checker, and ran it through cut 20000. Anchors: √2 has P₉ = 27835, B₉ = 55670 and P₉ ≡ 1 (mod 3). φ has P₈ = 10615, B₈ = 14669 and P₈ ≡ 1 (mod 3). The cylinder ranges for *a* agree with the table. No step got stuck. Residues stayed nonzero and 2Q < B+1 < 3Q held throughout. The longest run was 1 for √2 and 5 for φ. The φ value equals the proved bound (at most four successive forced repeats), so the dynamical estimate is sharp in practice. I did not replay on Hail, so the note's Hail claim is unverified here.

## 1. Common cuts (§1): attempted refutation

**Coordinates.** Under y = 2 − x, the equation x² + bx = c₀ becomes y² + (−4−b)y = c₀ − 4 − 2b. Since frac(2−x) = 1 − frac(x) for irrational x, the trits complement exactly. ✓

**Carry recurrence.** Write u = 3ᴹx − P_M = Σ 2e_j 3⁻ʲ. Then u² + Bu = F, and u² = 4Σ r_k 3⁻ᵏ with ordered r_k. This gives U_k = 3U_{k−1} − 2Be_k − 4r_k together with the tail formula. ✓ The sign of B is positive for x and negative for 2−x, which is why |B| is used. ✓ Also F = u² + Bu = O(Q). ✓

**Bound r_{k+j} ≤ S(k)+j (unstated proof, true).** Suppose j ≤ k. Then every i > k has partner k+j−i < j ≤ k, so r_{k+j} ≤ S(k) + (j−1). Suppose j > k. Then r_{k+j} ≤ 2S(k) + (j−k−1) ≤ S(k) + j − 1, because S(k) ≤ k. So U_k ≤ |B| + 2S(k) + 3 holds. The extension to e ∈ {0, ½, 1} beyond H does not affect this, and the recurrence is used only for k ≤ N < H − M. ✓

**Residues modulo 4, separately for each number.**
* φ: Q is odd, so in both coordinates F ≡ 1 (mod 2) and B is odd. Hence U_k stays odd. A step with e_k = 1 fixes λ (1→1, 3→3), and a step with e_k = 0 swaps 1 and 3. This gives Σλ ≥ 2t − S(t) − 1. ✓
* √2: B = 2P or 2P − 4Q, so 2B ≡ 0 (mod 4) and U_k ≡ 3U_{k−1} (mod 4). Also F ≡ 2 − P² ≡ 1 or 2 (mod 4) in both coordinates. ✓ Here the stronger bound Σλ ≥ 2t − 1 holds.
* The two arguments are independent. Neither number's case is ever derived from a disjunction. ✓

**Negative cuts.** If U_k < 0 is followed by J = M+4 zeros, then U_{k+J} ≤ 3ᴶU_k ≤ −81Q < −|B|, because |B| < 3Q. This contradicts U ≥ −|B|. The zeros fall in the measured range because k + J ≤ N + M + 4 ≤ H − M. ✓ So (v_k)₋ ≤ (|B|+3)/4, and there are at most J(S+1) negative cuts. This gives O(E_t). ✓

**Telescoping identity.** 2Σ_{k<t}U_k = 4P(t) + 2BS(t) + U_t − U₀ follows from the recurrence. ✓ Writing r_k = 3v_{k−1} − v_k + (3λ_{k−1} − λ_k)/4 − Be_k/2, where (3λ_{k−1} − λ_k)/4 ≤ 2, gives the A-bound. The lower bound P ≥ t − O(E) follows from Σv ≥ −O(E) and Σλ ≥ 2t − S − 1. So (1) holds, with constants uniform in H and in the coordinate. ✓

**Localization.**
* A switch of the smaller coordinate inside [L, N] would require the counts to cross near t/2, which is far above c√t + t^{1/4}/590 when t ≥ L. ✓
* E_N ≤ (M+1)H^{1/5}(c√N + D + 1) = O(H^{7/10} log H) = o(N^{3/4}). ✓
* **Triangle bound.** A nonincreasing indicator integrates to no more under μ than under ν when F_μ ≤ F_ν, and this can be applied one variable at a time. ✓ δ = ν − ν₀ has mass zero on [0, L], and 2L < N, so (δ×δ)(T) = δ([0,L])² = 0. ✓ The cross term is exactly 2∫₀ᴸ c(√N − √(N−v))·c/(2√v) dv ≤ (2/3)c²L^{3/2}/√N. The note's c²L^{3/2}/√N is valid but loose. ✓ The Dirichlet integral equals π, so the ν₀×ν₀ part is N + 2cD√N + D². ✓
* **Constants.** 2^{3/4}·(3/2)·(2c/590 + c²/10⁶) ≈ 0.00965 with the true c, and ≈ 0.00981 with the rational majorants 27/16 and 8/7. Both are below 1/100. The script checks the rational version. ✓
* **Lower side.** The global envelope D + c√L = O(N^{5/12}) = o(√X), and P(i) ≥ i − o(X), feed Phase 63 (5)⇒(3) and then the row c² = 4/π, k = 128, t = ½, α = 1/100 of (4). This gives *eventually* A(2X) > X^{3/4}/100 strictly, which contradicts the limsup bound. ✓ Inequality (2) of Phase 63 is finite. C_l(V)/X → c²I(1/k) depends only on uniform (3). The deficit argument uses only cuts through 2X. So localization to supports that vary with H is legitimate (see Minor 2).

**Transfer to absolute cuts and runs.** c√n − c√t = O(M/√t) = o(1), and C_j(n) ≥ shifted count. Over a run of length R = ⌊n^{3/4}/10⁵⌋ the threshold rises by at most c n^{1/4}/(2·10⁵) + O(1). The slack is n^{1/4}(1/590 − 1/600) ≈ 2.8·10⁻⁵·n^{1/4}, which exceeds 5.7·10⁻⁶·n^{1/4}. ✓ For the window, n ≥ t ≥ N^{5/6}/10⁴ ≥ H^{5/6}/20000 for large H. Also n + R ≤ M + N + H^{3/4}/10⁵ ≤ H. ✓

**Conclusion on §1:** I could not refute it. Every quantifier is in the stated order. The statement is "for every sufficiently large H" with a dichotomy, and it is proved by contradiction along an unbounded sequence. All constants close with strict margins.

## 2. Bracket, lift and countermodel (§2): attempted refutation

* **Identities.** B² + 4F* = ΔQ². B_{i+1} = 3B + 2d. F*_{i+1} = 9F* − 3Bd − d². All verified symbolically. ✓
* **Trit ranges.** d = 0 gives 0 < 9F < 3B+1. d = 1 gives 3B+1 < 9F < 6B+4. d = 2 gives 6B+4 < 9F < 9B+9. Their union with the walls is 9·(0, B+1), and the walls are ≢ 0 (mod 3). ✓ The middle range is exactly Phase 63 (14), which I checked at line 416 of that note. ✓
* **Lift claim.** If F_i ≡ F_i* (mod Q_i), then R ≡ F*_{i+1} (mod 9Q_i = 3Q_{i+1}). Both R and F_{i+1} lie in (0, B_{i+1}+1), an interval shorter than 3Q_{i+1} because a < 3. So F_{i+1} ≡ R (mod 3Q_{i+1}) forces F_{i+1} = R. From a genuine anchor, exact propagation then reproduces the genuine orbit. ✓ The absolute mod-3Q_i variant is equivalent by the same induction. ✓
* **Offers.** r ≡ −P², g ≡ (P+1)² (mod q). ✓ The outer tests r/q < a/3 − 2/(9q) and g/q < a/3 + 2/(9q) are exact rewrites of 9F < 3B+1 and 9F > 6B+4. ✓ Since (r+g)/q ∈ {a−1, a−2} and both values are below 2a/3, some offer always exists. ✓
* **Nonzero residues.** v₃ of P_i or of P_i+1 equals the trailing run length s. The anchor ends in 1, and 2s ≤ 12 < i. ✓ This is a simultaneous induction with the run bound. ✓
* **Forced band.** The case sum = a−2 is excluded because a−2 < a/3 − 2/(9q) in both cylinders. ✓ For a repeated 0 the band is actually z ≤ 2a/3 − 1 − 2/(9q). The +2/(9q) applies only to a repeated 2, so the note's uniform bound is correct but loose. For √2 the band is (0.82, 0.8934) and maps into (0.46, 0.70). For φ the band is (0.23, 0.4934). Points below 1/3 leave the band. Otherwise 1/2 − z triples each step, and 81·0.005 > 0.27, so there are at most four successive forced repeats. ✓ The map z ↦ {3z} follows from P_{i+1} = 3P_i and P_{i+1}+1 = 3(P_i+1). ✓
* **First defects.** At cut 10 for √2: F* = 149753 = 2·59049 + 31655, and the genuine trit is 2 since 9F* = 1347777 > 6B+4 = 1002088. At cut 9 for φ: F* = 33581 = 19683 + 13898. Both are verified by hand. ✓ After divergence the trial prefix is never the genuine floor, so the formal square is outside the bracket. ✓
* **Scope.** The note limits the countermodel to "the stated relaxation" and says it does not claim the other Phase 63 separations. ✓

## 3. Findings

### Critical
None.

### Major
None.

### Minor
1. **§1, carry bound.** "Since r_{k+j} ≤ S(k)+j" is stated without proof. It is true, but the two-case argument is not obvious: naive counting gives 2S(k)+j. Add one line: if j ≤ k, every i > k has partner below j; if j > k, use S(k) ≤ k.
2. **§1, localization of Phase 63 §2.** The transfer of (3)–(5) and row (4) from one fixed infinite support to supports that vary with H rests on two sentences. It is correct, because (2) is a finite inequality and the limit of C_l(V)/X needs only uniform (3). Because the step is load-bearing, the note should state explicitly that (i) Phase 63's "eventually A(2X) > αX^{3/4}" is applied to the sequence of finite supports E_H ∩ [1, N_H], and (ii) the o(·) terms in (2), (4) and (5) depend only on N and the uniform envelope, not on the support.
3. **§2, edge congruence.** "The edge also satisfies F_{i+1} ≡ R (mod Q_{i+1})" reads like an extra constraint. It is a consequence of the cut congruence, and in fact R ≡ F*_{i+1} (mod 3Q_{i+1}). Saying so makes the "one additional trit" boundary more transparent.
4. **§1, crossing.** "A change of ordering would give a tie above the envelope" is loose. Say that a swap needs the counts to cross near t/2, which exceeds the envelope for t ≥ L.
5. **§1, √2 residue.** "F is odd or 2 modulo 4" is true, but F ≡ 1 or 2 (mod 4) is the precise statement.

### Notes
* The cross term admits the factor 2/3, which gives extra room in the constant budget. The budget closes without it.
* In the φ replay the run reaches the proved maximum of 5 exactly. The √2 proof gives runs of at most 2, and the replay shows 1.
* In the "Conditional" paragraph the crossing argument under eventual omission is terse but correct. It is labeled `Conditional` and is not used elsewhere.
* Evidence labels are correctly separated. §1 and §2 are labeled `Paper proof`, the replay `Finite certificate`, and recurrence of trit 1 `Open`. BC-01 and BC-04 are unchanged. No Lean or priority claim is made.
* I verified the replay locally on Windows (Python, `-I -B` and `-I -B -O`). I could not verify the Hail replay claim from this seat.

## 4. Summary

The simultaneous outer-digit excess is proved separately for √2 and for φ, with no disjunction. It holds over runs of length at least ⌊n^{3/4}/10⁵⌋ inside [H^{5/6}/20000, H], unless a 1 appears in (M, H]. The bracket-and-congruence countermodel is arithmetically exact, and the claim of a one-trit precision boundary is correct. Both statements survive adversarial rederivation. The script is integer-only and contains no `assert`. Its stdout is identical under `-O`, and its hashes match the note. **Recommendation: Accept with minor fixes (items 1–5).**

*Cross-model review is not independent human peer review.*
