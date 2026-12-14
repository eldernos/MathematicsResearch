# Review: `C/Algebraic.md`: polynomial support bounds from a ramified prime

> Review of an earlier draft. The final proof files and decision ledger record which corrections and constants were adopted. Scratch tests in reviews are supplemental only. See [the decision ledger](../Claims.md).

> Internal AI review of an earlier draft. Later corrections, strengthened constants and final Hail evidence supersede preliminary observations. See [the decision ledger](../Claims.md).

**Reviewer:** Claude Opus 5.5 acting as review sub-agent. This is internal cross-model review, not independent human peer review.
**Verdict:** **Major revision required.** Theorem 1.1, Lemma 2.1, Prop. 4.1, Claim 3's finite-state reduction and the barrier in Theorem 4.2 hold as stated. The proof of Claim 1 has a gap whenever deg *P* ≥ 2, and that gap carries into Claims 2 and 3 and the BC-07 examples. The repair proposed in the brief works. It gives a strictly stronger exponent whenever *r* ≥ 1 and removes Lemma 2.2 entirely. Several worked examples also contain smaller factual errors (§4 below).

---

## 1. Main gap: Z = P̃(X) does not have bounded coefficients (m ≥ 2)

The proof of Claims 1–3 (§2.2, item 1) says: "Its coefficients are bounded in terms of (B, P̃)." This is false for *m* ≥ 2. The relevant coefficient is

[z^n] X^2 = Σ_{i+j=n} x_i x_j,

which can be as large as B² · s_n(X). The full digit expansion (s_n = n + 1) gives a coefficient of order *n*. In general, |Z_n| = O(s_n(X)^{m−1}), and this is not bounded. Three later steps need bounded coefficients:

- **Lemma 2.1** needs |Y_j| ≤ B. The proof uses this in both the tail estimate (L_n + Bh)^{k−1} and the mass estimate.
- **Eq. (7)** in the case r = 0 is applied "directly to Z".
- **Lemma 2.2** needs |Z_j| ≤ B. It feeds Lemma 2.1 with F_r(Z), and its bound |Z̃_j| ≤ B + b̃ + 1 relies on bounded Z.

So the proof of Claim 1 is only valid for linear *P* (m = 1). This affects Claims 2 and 3 for every *m* ≥ 2 case, including BC-07 at both primes, the ∛4 example (m = 2), and any example where §3 item 4 needs deg *P* up to 3.

The fix is straightforward. Theorem 1.1 uses only supports and congruences. The only archimedean input is a carry count, and that count should be applied to the composed polynomial g = F_r ∘ P̃. This has degree *me* in the **bounded** series *X*, and g(X(1/b)) = F_r(p^r ỹ) = p^{re} f̃(ỹ) = 0. Lemma 2.1 then gives, word for word,

#{j ≤ N : U^{(r)}_j ≠ 0} = O_{b,B,P̃,f}((s_N(X) + 1)^{me}),  where U^{(r)} = F_r(Z)/(1 − bz).

This is exactly the "convolution mass of the composed degree-*me* polynomial" in the brief. Its exponent matches the one the note implicitly assumed (s_Z^e ≪ s^{me}). For r = 0 this already restores Claim 1 with the stated γ₀ = 1/(m(q + e − 1)).

## 2. The proposed peeling repair and strengthening: verified

Here is the setup, which I checked step by step. ỹ = M₀y has the monic Eisenstein polynomial f₀(t) = M₀^e f(t/M₀) at *p* (p ∤ M₀). Let

F_j(t) = p^{je} f₀(t/p^j) ∈ ℤ[t],

which is monic. Then F_j(pt) = p^e F_{j−1}(t) **exactly**, and F_j ≡ t^e (mod p) for j ≥ 1.

Set K = er + 2. In (ℤ/p^K)[[z]], rescale z ↦ z/b, which is legitimate because p ∤ b. Write A = Z(z/b), V = U^{(r)}(z/b) and d = 1 − z. Then F_r(A) ≡ dV (mod p^K), supp A ⊆ S := supp Z, and #supp V ∩ [0, N] ≪ (s+1)^{me}. Here and below, s = s_N(X) and s_Z = s_N(Z) ≤ C(s + m, m) ≪ (s+1)^m.

**One peel step (j → j − 1).**

1. Let H be the canonical lift in {0, …, p−1} of A/d mod p. Then H_j = H_{j−1} whenever A_j ≡ 0 (mod p). Hence supp(dH) ⊆ S, and A' := (A − dH)/p ∈ (ℤ/p^{K−1})[[z]] has **supp A' ⊆ S**. The support does not grow.
   - This is the key improvement over Lemma 2.2. Lemma 2.2 subtracts (1 − b̃z)T with b̃ ≠ 1 in ℤ, and the set {t_j ≠ 0} then enters the support. That growth forced the exponent q^r.
   - After rescaling, the subtracted term dH is itself sparse, so the block grouping by o = ord_p(b) is no longer needed either.
2. **Frobenius.** Because F_j(A) ≡ A^e (mod p), we get A^{q−e}V ≡ (1 + ⋯ + z^{q−1}) H(z^q) (mod p). So, exactly as in (4),

   q · h_M ≤ C(s_Z + q − e − 1, q − e) · u_N,  where M = ⌊(N+1)/q⌋ − 1.

3. Write F_j(a) − F_j(a − c) = c · Φ(a, c), where Φ ∈ ℤ[a, c] has total degree e − 1. Then

   p^e F_{j−1}(A') = F_j(A − dH) ≡ d(V − H·Φ(A, dH)) (mod p^K).

   Note that p^e F_{j−1}(A') is well defined mod p^K even though A' is only defined mod p^{K−1}. So V' := (V − HΦ)/p^e ∈ (ℤ/p^{K−e})[[z]] satisfies F_{j−1}(A') ≡ dV' (mod p^{K−e}).
4. Φ(A, dH) is supported on sums of at most e − 1 elements of S, so its support count is at most C(s_Z + e − 1, e − 1). Therefore

   u'_M ≤ u_N + h_M · C(s_Z + e − 1, e − 1) ≪ s_Z^{q−1} · u_N.

   Each peel multiplies the count by (s+1)^{m(q−1)} and shrinks the range by a factor of q.

After *r* peels we have f₀(A^{(0)}) ≡ dV^{(0)} (mod p²) with supp A^{(0)} ⊆ S. The proof of Theorem 1.1 uses only this congruence and the support condition: it never uses that Y is an integer series. It therefore gives

N/q^{r+1} ≪ s_Z^{e−1} · s_Z^{q−e} · u^{(0)} ≪ (s+1)^{m(q−1)} · (s+1)^{m(e + r(q−1))}.

So

**N ≪ (s_N(X) + 1)^{m(e + (r+1)(q−1))},  i.e. γ₀ = 1 / (m(e + (r+1)(q−1))).**

**Mechanical check.** I ran a random sparse A over ℤ/2^8 with f₀ = t³ − 2, e = 3 and r = 2 (scratch script, not committed). In every peel step the following held:
- supp dH ⊆ S and supp A' ⊆ S;
- V − HΦ ≡ 0 (mod p^e);
- F_{j−1}(A') ≡ dV' at the reduced modulus, ending at p².

**Comparison with the stated exponent.**
- For r = 0 the new exponent equals m(q + e − 1).
- For r ≥ 1, e + (r+1)(q−1) ≤ q^r(q + e − 1), because q^r ≥ r + 1. The repaired bound is therefore always at least as strong as the stated one, so all of the note's stated claims stay true.
- The exponent cost is now **linear** in r instead of geometric. Claims 2 and 3 improve accordingly: γ₁ = 1/(m(e + (r₁ + 1)(q − 1))) and γ_L = 1/(m(e + (r_L + 1)(q − 1))).

**Recommendation:**
- Replace Lemma 2.2 and the block-grouping argument with this peel lemma.
- Restate Theorem 1.1 for A ∈ (ℤ/p²)[[z]] with a prescribed support set.
- Call Lemma 2.1 only once, on F_r ∘ P̃.

## 3. Effect on the worked examples (BC-05, BC-07 and others)

| Case | (p, e, q, m, r) | γ₀ in note → repaired | Changes γ₁ in note → repaired |
|---|---|---|---|
| φ (BC-04), b = 2, 3 | (5, 2, 5, 1, 0) | 1/6 → 1/6 | 1/6 → 1/6 (b = 6: 1/30 → 1/10) |
| √2, √3 + 1, b = 3 | (2, 2, 2, 1, 0) | 1/3 → 1/3 | 1/6 → **1/4** |
| ∛2 (BC-05), p = 3 | (3, 3, 3, 1, 0) | 1/5 → 1/5 | b = 2: 1/5; b = 4: 1/15 → **1/7**; b = 10: 1/45 → **1/9** |
| ∛2 (BC-05), p = 2 | (2, 3, 4, 1, 0) | 1/6 → 1/6 | b = 3: 1/24 → **1/9** |
| √2 + √3 (BC-07), p = 3, x² − 5 = 2√6 | (3, 2, 3, 2, 0) | 1/8 (proof had the gap) → 1/8 | b = 2: 1/8 → 1/8 |
| √2 + √3 (BC-07), p = 2, (x² − 5)/2 = √6 | (2, 2, 2, 2, 1) | 1/12 → **1/8** | b = 3 (r₁ = 3): 1/48 → **1/12** |
| ∛4, p = 2, t²/2 | (2, 3, 4, 2, 1) | 1/48 → **1/18** | — |

**Constants.** The BC-05 explicit constants are unaffected because m = 1 and r = 0:
- balanced ternary: liminf W/N^{1/6} ≥ 4^{1/6};
- binary: liminf ≥ 2^{1/5}.

I re-derived both chains. The balanced-ternary digits really do lie in {−1, 0, 1}, since |w_j| < 1/2 + 3/2. In binary, M_m ≈ W²/2 and u ≈ W³. The headline exponents for BC-07 at p = 3 (1/8) and for ∛4 at p = 3 (1/10) are correct **only after** the §1 repair.

## 4. Other errors in the note (independent of the main gap)

1. **Table row for 2cos(2π/p^s), changes column.** The row gives 1/(q^{1+v_p(b−1)}(q + e − 1)). The headline formula, with m = 1, r = 0 and r₁ = v_p(b−1), gives 1/(q^{v_p(b−1)}(q + e − 1)), so the row has an extra factor q. Under the repair the value is 1/(e + (v_p(b−1) + 1)(q − 1)). The row should also require e ≥ 2: p = 3, s = 1 gives x = −1.
2. **§3 item 4, φ + √2.** The note gives (5)O_K = 𝔓₁²𝔓₂², which is wrong: 2 is a non-residue mod 5, so 5 is inert in ℚ(√2) and (5)O_K = 𝔓² with f = 2. Likewise (2)O_K = 𝔓² with f = 2, because 2 is inert in ℚ(√5). The conclusion is also wrong: "covering **every** radix b ≥ 2" fails for 10 | b, because ℚ(√5) needs 5 ∤ b, ℚ(√2) needs 2 ∤ b, and ℚ(√10) is ramified only at 2 and 5. The correct coverage is 10 ∤ b. The bounds themselves still hold, since ℚ(√5) is totally ramified at 5 regardless.
3. **§3 item 3, ∛4 at p = 3.** The detour through t²/2 − 2 (γ₀ = 1/10) is unnecessary. Since (y + 1)³ − 4 = y³ + 3y² + 3y − 3 is Eisenstein at 3, P(t) = t − 1 gives γ₀ = 1/5 for 3 ∤ b. More generally, the shift trick applies whenever a ≡ c^d (mod p) with v_p(a − c^d) = 1.
4. **Scope of the barrier in the remark on ρ (§4.2).** The note says Theorem 4.2 "blocks every (ℤ/p^k)[[z]] carry-support inequality for signed representations of ρ". In fact the theorem applies only at primes p with K ↪ ℚ_p, which for t³ − t − 1 means a simple root mod p, including p = 23. At inert primes for ρ, Theorem 4.2 says nothing. Those primes are unramified, so the Eisenstein method has no input there, but that is not a proved barrier. Restate as "every such inequality at p = 23 and at every prime p where t³ − t − 1 has a simple root mod p".
5. **Overstated headline sentence on the converse.** "No polynomial transformation P, no branch-clearing multiple F = h·f … can prove …" is true only within the fixed-modulus (s_N, u_N^{(p^k)}) framework. Inequalities that use the sizes of U_j, other derived series, or non-congruence information are not excluded. The headline should carry the same scope as the theorem. The repaired peel method is itself a single fixed-modulus deduction with modulus p^{er+2}, so it is consistently covered by the barrier.

## 5. Items verified without change

- **Theorem 1.1:** the support bookkeeping in (2), the Frobenius identity (3), the multiset count in (4), the reduction mod p² to (5), and the final combination (1).
- **Lemma 2.1:** the tail and mass estimates, and the identity (b − 1)Σ|U_j| ≤ |U_n| + Σ|c_k|L^k.
- **Lemma 2.2 for bounded Z (m = 1):** correct, but superseded by the repair.
- **Claim 3's reduction from finite-state mistakes to support:** the preperiod is at most K_st − ℓ, F^{K−1+L}(u) = F^{K−1}(u), and the window count gives (9).
- **Prop. 4.1, both directions,** and the remark following it about g ≥ 2.
- **Theorem 4.2:** the witness X(1/b) is irrational because its digit blocks are separated by growing gaps; A ≡ α + (1 − z)Q₀; the two Taylor factorizations; and the bound u ≪ (log N)^{mD}.
- **Numeric facts, checked by script:**
  - 348³ − 348 − 1 ≡ 0 (mod 529);
  - ord₅₂₉(2) = 253 (2¹¹ ≡ 461);
  - the minimal polynomial of ρ − 10 is ≡ (y² + 368y + 368)(y + 191) (mod 529);
  - t⁴ − 2t² − 12 ≡ (t² − 3)(t² + 1) (mod 9).
- **Ramification data for BC-07:** 2 is totally ramified (e = 4); at 3, e = 2 and f = 2.
- **Liouville remark for ρ:** correct, but weak. Gaps satisfy j_{k+1} ≤ 3j_k + O(1), which gives S(N) ≥ log₃ N − O(1). That is stronger than the stated (1/3)log_b N.
- **Benchmark ids:** BC-05 = ∛2, BC-06 = ρ, BC-07 = √2 + √3, matching `docs/benchmarks/classical-constants.toml`.

**Not verified:**
- the mod-9 lift exhaustion in §4.3 (3⁹ lifts, u₉₀^{(9)} ≥ 53);
- v₃(Δ_K) = 1 for ℚ(√(1 + √13));
- the literature table in §5 (exponents attributed to Stewart, Bugeaud, Bugeaud–Evertse and Kaneko; "Goel (2026)" is unknown to me and needs a citation check).

Do not change any benchmark status. All bounds are lower bounds on support, digit changes and finite-state mistakes; none establishes normality or nonnormality.

## 6. Required edits (summary)

1. Replace §2.2 with the composed carry (Lemma 2.1 applied to F_r ∘ P̃) and the sparse-dH peel lemma. Restate Theorem 1.1 over (ℤ/p²)[[z]] with a prescribed support set.
2. Update the headline exponents to γ = 1/(m(e + (ρ + 1)(q − 1))), where ρ ∈ {r, r₁, r_L} is the p-denominator exponent for the claim in question. Update the table and the BC-05 and BC-07 bullets to match §3 above.
3. Fix items 4.1 to 4.5.
4. Keep the evidence label as "Paper proof". Add a note that the m ≥ 2 cases were repaired in review.
