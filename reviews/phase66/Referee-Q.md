# Referee report on Phase 66 Team Q (`Q.md`)

- **Target:** `Q.md` (65,775 bytes, 2026-12-13 14:55).
- **Baseline:** `local-scratch` at `5a7a92ca` (receipt for frozen math commit `3d6cdd17`). Inputs read: `notes/phase65/w2-ex-qh-sol.md` §1, `notes/phase65/w1-h-higher-degree-sol.md` §§3–4, `NormalityChecker/Phase65HigherDegreeCarry.lean` lines 1018–1325, and `docs/registry/GF.toml` (`GF-496`, `GF-557`).
- **Scope of review:** Theorem 1.1 (the new constant 1.981286 for √2, the C\* optimization with exponent 2/3, ties, orientation, and the certificate), the Phase 65 Q–H inputs it uses, and Theorem 3.2 (weak-limit transfer). §§1.3–1.4 and §2 got a spot-check only.
- **Referee:** internal cross-model AI review (Claude Opus 5.5). It is **not** independent human peer review. No repository files were changed.

## Verdict

**Theorem 1.1: accept with minor revisions.** The constant 1.981286 is correct. Solving the two-constraint system exactly gives the threshold ℓ\* = 1.98128659465…, so the stated ℓ₀ = 1.981286 sits 5.9 × 10⁻⁷ below the true threshold. The integer certificate passes byte-identically under `python -I -B` and `python -I -B -O`. Two steps need repair: one justification is wrong, and the case analysis leaves a gap. Both are fixed by the corrected proof in §3 below, and the conclusion does not change.

**Theorem 3.2: the proof is correct, but the result is not new.** `GF-557` and `w1-h` §3 already register this transfer and the bounds 1.513653 and 1.936180 as `Paper proof` + `Finite certificate`. Q.md's description of the baseline as "sketched" is inaccurate.

**Theorem 1.2(3): major defect.** The theorem states the bounds |U_N| ≤ ½W(N) + 2 and coefficient (2|E₁|+3)/4. The proof does not establish them, and the inline audit remark withdraws them.

Finding counts: **0 Critical · 2 Major · 6 Minor · 2 Nit.**

## 1. Independent recomputation of the constants

Computed with mpmath at 40 digits. Script: `local-scratch`.

| Quantity | Value |
|---|---|
| C\* = (5^{2/3}+4^{2/3})/(4^{2/3}+2^{2/3}) | 1.3254291593797… |
| Phase 65 C₀ = 2^{1/3}(3/2)^{2/3}/((2/3)^{2/3}+(1/3)^{2/3}) | 1.3272556742016… |
| (3/2)^{2/3}, which equals the ratio at u = 1/2 | 1.3103706971044… |
| Phase 65 bound [6 + 18/(5C₀2^{2/3})]^{1/3} | 1.9754227163… (matches `GF-562`'s 1.975422) |
| Same formula with C\* but no sector recovery | 1.9756238303… |
| **Exact threshold ℓ\* solving g(M_up(ℓ)) = 12/5** | **1.9812865946581…** |
| M_up(ℓ₀), with ℓ₀ = 1.981286 | 0.47920043… (Q.md: ≈ 0.479201 ✓) |
| g(ℓ₀, M_up(ℓ₀)) with exact constants | 2.3999908282… (Q.md: < 2.399991 ✓; margin 1.7 × 10⁻⁷ below 2.399991, 9.2 × 10⁻⁶ below 12/5) |
| Vertex of g in M | 6.40 ≫ M_up, so g is increasing on [0, M_up] ✓ |
| 2-eligible sup on a grid of 401 × 101 values of (u, t) | 1.32542915937971 at (u, t) = (2/3, 0), equal to C\* ✓ |

**Observation (Nit N1).** The C\* sharpening alone moves 1.975422 only to 1.975624. Nearly all of the gain to 1.981286 comes from the sector-recovery term −(C\*−1)2^{-2/3}ℓM². Executive-summary item 1 presents (i) and (ii) as comparable contributions. It should say which one carries the gain.

### Certificate audit

I extracted the Python block from Q.md verbatim. Its output is `ALL_PHASE66_Q_CHECKS_PASSED` in both modes. Hand check of the Theorem 1.1 algebra:

- M_num/M_den equals ((2/3)ℓ₀³ − 4)c₄⁺/(3·D·S·E²), with ℓ₀ = E/D and a_lo = S/c₄⁺ < 2^{-2/3} ✓.
- C_lo = (25^{1/3}⁻ + 16^{1/3}⁻)/(16^{1/3}⁺ + 4^{1/3}⁺) < C\* < C_hi ✓.
- Both cross-multiplied inequalities for g′(M_up) > 0 and g(M_up) < 12/5 are cleared by positive denominators correctly ✓.
- Each substitution goes in the majorizing direction: C_hi enters the positive term, while C_lo − 1 and a_lo shrink the subtracted term ✓.

**Gap (Minor m3).** The certificate checks only the single point ℓ₀. The step "by monotonicity in ℓ" is prose. It is true, and a proof is given in §3. The certificate also does not check C\* > (3/2)^{2/3} (see m1). Add `req(c25_lo + c16_lo > c36_hi + c9_hi)` to it.

## 2. Findings

### Major

**M1. Theorem 1.2(3) states bounds that the proof does not establish (§1.3).** The theorem asserts "|U_N| ≤ ½W(N) + 2" and coefficient (2|E₁|+3)/4 in (1.8). The proof begins to justify this, stops with "… ≤ ∑ 2·3^{-h}W(N)? Careful:", and then derives |U_N| ≤ W(N) + 1 or + 2 and the coefficient (|E₁|+2)/2 instead. The closing audit remark confirms the weaker values.

Correct bound: split the pairs with i + j = N + h into three classes: i ≤ N, then j ≤ N < i, then i, j > N. This gives |σ_{N+h}| ≤ 2W(N) + h − 1. Using |c·w| ≤ |c|,

|U_N| ≤ ∑_{h≥1} 3^{-h}(|c| + 2W(N) + h − 1) = W(N) + 1/4 + |c|/2.

Together with (1.7), this gives |∑_{k<N} U_k| ≤ ((|E₁|+2)/2)·W(N) + O_M(1).

The ½W bound held in an exact integer run on the genuine √2 prefix through N = 3000: max |U_N|/W(N) = 0.5, with no violations. That is a finite measurement only, not a proof.

**Required fix:** state (1.8) with coefficient (|E₁|+2)/2, or prove the ½W bound. Delete the self-correcting draft text. The qualitative conclusion O_M(W(N)) is unaffected.

**M2. §3.2 claims as new a result that is already registered.** The Q.md table gives the baseline as "transfer to β_d sketched in `w1-h`". In fact `GF-557` item (2) already registers "Ridout-Free Weak-Limit Transfer … (`Paper proof` + `Finite certificate`)" with 1.513653 and 1.936180. `w1-h` §3 already contains:

- the duality β_d = 1/λ\*;
- attainment;
- endpoint-safe closed-set portmanteau with inner exhaustion [u_m, v] ↑ (u, v];
- the lattice identity;
- divisor monotonicity β₄ ≥ β₂.

Theorem 3.2 is a more detailed rewrite. It is mathematically correct (see §4), but it is not a new result and must not get a new registry identifier or appear in a "Mathematical Delta" list. At most it is an exposition upgrade of `GF-557`.

The label is also incomplete. The numeric consequences in 3.2(3) depend on `GF-496`, so they are `Paper proof` + `Finite certificate`, not "`Paper proof` from `Kernel-verified` input". The Ridout ledger row gets this right; the section heading does not.

### Minor

**m1. The proof of h(1/2) > 0 is wrong as written (§1.2, Step 2).** Q.md writes "C\* > (3/2)^{2/3} ⟺ 50^{1/3}+32^{1/3} > 36^{1/3}+9^{1/3}, which holds term by term." Both parts are wrong:

- The correct equivalent is 25^{1/3} + 16^{1/3} > 36^{1/3} + 9^{1/3}. Multiply by (4^{2/3}+2^{2/3}) and use (3/2)^{2/3}·4^{2/3} = 6^{2/3} and (3/2)^{2/3}·2^{2/3} = 3^{2/3}.
- The comparison is **not** termwise, since 25 < 36.
- The displayed inequality is true (6.859 > 5.382) but it is not equivalent.

The needed inequality is true: 5.44386 > 5.38201. Corrected proof: 2.92³ = 24.897 < 25, 2.51³ = 15.813 < 16, 3.31³ = 36.264 > 36 and 2.09³ = 9.129 > 9, so the left side exceeds 5.43 and the right side is below 5.40.

Also note that concavity only needs h(1/2) ≥ 0.

**m2. The case split is incomplete (§1.2, Steps 1–2).** Step 1 covers x₁ > 2x₂. Step 2 covers x₁ ≤ 2x₂ with 2x₂ ≥ x₁ + x₃. The missing case is x₁ ≤ 2x₂ with 2x₂ < x₁ + x₃: there only x₁ is eligible but the sector indicator is 0. The subadditivity bound S_elig ≤ x₁^p + x₂^p + x₃^p ≤ C\*·Σ still applies, so the combined pointwise inequality survives. The case must still be stated; see §3.

Tie handling is correct and should be recorded explicitly:

- x₁ = x₂ is the 2-eligible case with u = 1/2.
- x₁ = 2max(x₂, x₃) lies outside the open sector. The indicator is 0, and the bound C\*Σ holds by Step 1's chain.
- 2x₂ = x₁ + x₃ counts as eligible (closed condition), consistent with the finite rule 2i ≥ j + h. It is the extremal case (u, t) = (2/3, 0).
- x₃ is eligible only on the full diagonal.

**m3. Monotonicity in ℓ needs a stated argument and a certificate check.** See §3, step 6, for the full argument.

**m4. The passage to the weak limit should be written out.** Three points must be explicit:

1. The finite-level inequality ∫F^p dΛ_n ≤ ∫F^p·1_elig dμ_n = (1/3)∫S_elig dμ_n. This uses Λ_n ≤ μ_n, the support of Λ_n in {2x ≥ y+z}, the fact that each ordered triple is selected at most once by (3), and the cyclic invariance of μ_n = ν_n^{⊗3}.
2. The diagonal correction, which is at most 3·2^p·μ_n(diag) = O(W(n)/n).
3. The subtracted term is lower semicontinuous: x^p·1_O is lsc on [0,1]³ for the relatively open O = {x > 2max(y,z)}. So liminf ∫ x^p 1_O dμ_n ≥ ∫ x^p 1_O dμ. This liminf enters with a minus sign, which is the correct direction for an upper bound.

Q.md's phrase "portmanteau on the open set" is right in substance; the statement above is the precise form.

**m5. Lean blueprint API names (§3.2) are unverified.** The blueprint uses `MeasureTheory.ProbabilityMeasure.tendsto_prod`, an automatic `CompactSpace (ProbabilityMeasure (Set.Icc 0 1))` instance, and `ProbabilityMeasure.limsup_measure_closed_le_of_tendsto`. None was checked against the pinned Mathlib. Label the blueprint a design note with no evidential weight, as `w1-h` §4.5 does.

**m6. Draft artifacts remain in proofs.** Examples: "wait — handle the boundary …!" (Theorem 3.2, Step 2), "? Careful:" and "(Note: … !)" (Theorem 1.2), and exclamation marks throughout. These are not acceptable in text intended for registration.

### Nits

- **N1:** see §1; the sector recovery carries the gain, not C\*.
- **N2:** Q.md writes "a_lo = 1/c₄⁺" but the code uses `S/c4_hi`. Both are correct if c₄⁺ means the bracket divided by S. State that normalization once.

### Orientation check

Q.md pairs `02` with v₃(G_j) = 2 and `20` with v₃(F_j) = 2. This pairing is **correct**, with j indexing the later cut of the switch (d_{j−1}, d_j). Proof from the recursion (1.1) with F′ = 9F − 3dB − d², which holds for every c:

- F′ ≡ −d² (mod 3). If d = 0 then F′ = 9F, so v₃(F′) = 2 exactly when 3 ∤ F, that is, when the previous digit is not 0.
- Similarly G′ = 9G + (3d−6)B + d² + 2d − 8, so G′ ≡ (d+1)² (mod 3). If d = 2 then G′ = 9G, so v₃(G′) = 2 exactly when the previous digit is not 2.

Hence v₃(F_{j+1}) = 2 ⟺ (d_j, d_{j+1}) ∈ {20, 10}, and v₃(G_{j+1}) = 2 ⟺ (d_j, d_{j+1}) ∈ {02, 12}. After the last `1`, these are exactly `20` and `02`.

I confirmed this rule on the first 400 genuine ternary digits of √2 by exact integer computation, with 0 mismatches (`orient.py` in the scratchpad). The sign law w_i = (d_{i+1} − d_i)/2 on a 0/2 tail also checks out: η_i = d_{i+1}/2. So w = +1 for `02` and w = −1 for `20`, the two orientations alternate, and each count equals W\*(n)/2 + O(1). Conclusion (1.3), > 0.990643 = ℓ₀/2, follows and stays `Conditional`.

## 3. Corrected proof of Theorem 1.1 (use this text instead)

Let p = 2/3 and ℓ = liminf W(n)/n^{1/3}. Since W = W\* + 1, ℓ also equals liminf W\*(n)/n^{1/3}. Assume ℓ < ∞.

**Inputs from Phase 65 Q–H** (`w2-ex-qh-sol.md` §1, eqs. (2)–(7); accepted with 0 open findings in `r2-ex-qh-recheck-neon.md`). Along a subsequence there are:

- ν_n → ν on [0,1] with ν([0,1]) = ℓ;
- μ_n = ν_n^{⊗3} → μ = ν^{⊗3};
- Λ_n ≤ μ_n → Λ ≤ μ, with Λ_n supported in {2x ≥ y+z};
- F_\*Λ ≥ 4 dt on [0,1], where F(x,y,z) = x + (y+z)/2;
- ν([0,s)) ≥ ℓ·s^{1/3} for every s ∈ (0,1].

Each ordered triple is selected at most once.

**Step 1 (pointwise bound).** Let (x,y,z) ∈ [0,1]³ lie off the full diagonal. Sort its coordinates as x₁ ≥ x₂ ≥ x₃, so x₁ > 0. Coordinate x₁ is always eligible, x₃ is never eligible, and x₂ is eligible exactly when 2x₂ ≥ x₁ + x₃. Write Σ = x₁^p + x₂^p + x₃^p, and let O = {(u,v,w) : u > 2max(v,w)}. The three cyclic rotations of O are pairwise disjoint.

- **(a) Only x₁ is eligible.** This includes every triple in a rotation of O. Subadditivity of t ↦ t^p gives S_elig = (x₁ + (x₂+x₃)/2)^p ≤ x₁^p + 2^{-p}(x₂^p + x₃^p) ≤ Σ.
- **(b) x₁ and x₂ are both eligible.** Put s = x₁ + x₂, u = x₁/s ∈ [1/2, 2/3] and t = x₃/s ∈ [0, 1/2]. Define a = (1+u)/2 ∈ [3/4, 5/6] and b = (2−u)/2 ∈ [2/3, 3/4].
  - Concavity gives (a + t/2)^p + (b + t/2)^p ≤ a^p + b^p + (p/2)(a^{p−1} + b^{p−1})·t.
  - Because t ≤ 1/2, t ≤ 2^{-1/3}·t^p. With a, b ≥ 2/3, the linear term is therefore at most (2/3)(3/4)^{1/3}·t^p < 0.606·t^p < C\*·t^p.
  - Let h(u) = C\*(u^p + (1−u)^p) − a^p − b^p. Then h″(u) = −(2/9)[C\*(u^{−4/3} + (1−u)^{−4/3}) − (1/4)(a^{−4/3} + b^{−4/3})] < 0, because u < a, 1 − u < b and C\* > 1/4.
  - At the endpoints, h(2/3) = 0 by the definition of C\*. Also h(1/2) = 2^{1/3}(C\* − (3/2)^{2/3}) > 0, which holds because 25^{1/3} + 16^{1/3} > 5.43 > 5.40 > 36^{1/3} + 9^{1/3} (cube the bounds 2.92, 2.51, 3.31, 2.09).
  - Hence h ≥ 0 on [1/2, 2/3], so S_elig ≤ C\*·Σ. Equality holds at (u,t) = (2/3, 0), so the supremum over 2-eligible triples is exactly C\*.

In both cases, since C\* > 1,

S_elig ≤ C\*·Σ − (C\*−1)·∑_rot 1_O(rot)·Σ.

In case (a) with the triple in a rotation of O, this holds with exactly one indicator equal to 1. In every other case all indicators are 0 and it reduces to S_elig ≤ C\*·Σ.

**Step 2 (finite level).** Use Λ_n ≤ μ_n, the eligibility support, cyclic invariance, and diagonal mass μ_n(diag) = W(n)/n. Dropping the cutoff F ≤ 1 only enlarges the right side. This gives

∫F^p dΛ_n ≤ (1/3)∫S_elig dμ_n + O(W(n)/n) ≤ C\*·ℓ_n²·M_n − (C\*−1)·∫ 1_O·(x^p+y^p+z^p) dμ_n + o(1),

where ℓ_n = ν_n([0,1]) and M_n = ∫x^p dν_n.

**Step 3 (limit).** F^p and x^p are continuous, so ∫F^p dΛ_n → ∫F^p dΛ and M_n → M. The function 1_O·x^p is lower semicontinuous and nonnegative; dropping the y^p + z^p part only weakens the bound. With F_\*Λ ≥ 4 dt, this gives

12/5 ≤ ∫F^p dΛ ≤ C\*·ℓ²·M − (C\*−1)·∫ x^p·ν([0,x/2))² dν(x).

**Step 4 (sector lower bound).** Use ν([0,x/2)) ≥ ℓ(x/2)^{1/3}, then Cauchy–Schwarz M² ≤ ℓ·∫x^{4/3} dν. Atoms at 0 contribute nothing on either side. So ∫x^p·ν([0,x/2))² dν ≥ 2^{−p}ℓ²·∫x^{4/3} dν ≥ 2^{−p}·ℓ·M². This yields (1.5):

12/5 ≤ G_ℓ(M) := C\*·ℓ²·M − (C\*−1)·2^{−p}·ℓ·M².

**Step 5 (the second constraint).** Inequality (1.4) gives 0 ≤ M ≤ m(ℓ) := ((2/3)ℓ³ − 4)/(2^{−p}ℓ²). Here m is increasing in ℓ, and the system is infeasible when (2/3)ℓ³ < 4.

**Step 6 (monotonicity and the certificate).** Fix ℓ ≤ ℓ₀ = 1981286/10⁶ and a feasible M. Define the majorant G⁺_λ(M) = C_hi·λ²·M − (C_lo−1)·a_lo·λ·M², where C_lo < C\* < C_hi, C_lo > 1 and a_lo < 2^{−p}. Then:

- G_ℓ(M) ≤ G⁺_ℓ(M).
- ∂_λ G⁺_λ(M) = M(2C_hi·λ − (C_lo−1)·a_lo·M) ≥ 0 whenever M ≤ 2C_hi·λ/((C_lo−1)a_lo). This holds because M ≤ m(ℓ₀) < 0.48 and the threshold is above 20 for every λ ≥ 6^{1/3}. Hence G⁺_ℓ(M) ≤ G⁺_{ℓ₀}(M).
- M ≤ m(ℓ) ≤ m(ℓ₀) ≤ M_up := ((2/3)ℓ₀³ − 4)/(a_lo·ℓ₀²).
- G⁺_{ℓ₀} is concave, and the certificate shows its derivative is positive at M_up. So G⁺_{ℓ₀}(M) ≤ G⁺_{ℓ₀}(M_up) < 2399991/10⁶ < 12/5, again by the certificate.

This contradicts Step 4, so ℓ > ℓ₀. The exact threshold of the system is 1.98128659…, consistent with this. ∎

The conditional clause (1.3) follows from the orientation analysis in §2.

**Evidence label:** `Paper proof` + `Finite certificate`. It depends on the Phase 65 Q–H weak-limit setup, which is `Paper proof` with internal AI review only. Benchmark status is unchanged (`BC-01` and `OB-02` stay as they are).

## 4. Theorem 3.2 (weak-limit transfer): line-by-line check

Every step below is correct.

- **Kernel input.** `interval_lower` (line 1018) and its three instances (lines 1286–1317) state K·(V−U) ≤ ∑_{j∈Ioc U V} orderedColumn y d j + C_f·(1 + wordCount 2 1 y 1 V^{d−1}). The constants (K, C_f) are (3, 116), (3, 104) and (12, 5747). `orderedColumn` counts ordered d-tuples from `onePositions y j` ⊆ {1, …, j}, so it equals Q.md's r_j. The ℕ subtraction V − U is harmless because U ≤ V. Equation (3.4) is transcribed correctly.
- **Step 1.** The half-open intervals (u,v] ⊆ (0,1] form a semiring. Carathéodory's outer-measure inequality μ(B) = inf ∑μ(I_k) ≥ λ·inf ∑σ(I_k) = λσ(B) extends the domination to all Borel sets. An atom at 0 is handled because σ({0}) = 0 ✓.
- **Step 2.**
  - Weak continuity of ν ↦ ν^{\*d} under bounded mass, via Stone–Weierstrass on [0,1]^d ✓.
  - Abel density: ((Γ(1/d)/d)^d/Γ(1))·1 = Γ(1+1/d)^d on [0,1]. Truncating to (0,1] is harmless, because sums ≤ 1 need every summand ≤ 1. This gives λ\*(d) ≥ Γ(1+1/d)^d; for d = 3 that is 0.7121, so β₃ ≤ 1.4044 ✓.
  - Duality β_d = 1/λ\* ≥ 1 ✓.
  - Attainment: closed-set portmanteau on [u_m, v] followed by the increasing union [u_m, v] ↑ (u, v], which never leaks mass from (1, d] ✓.
  - The strict-exclusion corollary ✓.
- **Step 3.** Divisor monotonicity holds: nonnegative summands landing in [0,1] force every partial sum into [0,1], so η^{\*q}|_{[0,1]} = ν^{\*d}|_{[0,1]} ✓.
- **Step 4.**
  - The lattice identity ν_N^{\*d}((u,v]) = N^{−1}·∑_{⌊uN⌋<j≤⌊vN⌋} r_j is exact ✓.
  - V − U ≥ (v−u)N − 1 ✓; S(N)^{d−1} = O(N^{(d−1)/d}) = o(N) ✓.
  - Closed-then-exhaust step ✓.
  - Conclusion ℓ^d/K_d ≥ β_d ✓.
  - Part 4 requires the stated monotonicity Z_{(U,V]} ≤ Z_{(0,N]} together with Z_{(0,N]} = o(N) along the chosen cuts. As stated, it is a correct conditional transfer ✓.
- **Constants.**
  - 3·289/250 = 867/250, and its cube root is 1.5136531… > 1.513653 ✓.
  - 12·585561/500000 = 1756683/125000, and its fourth root is 1.9361805… > 1.936180 ✓.
  - Both comparisons are kernel-checked (`cubic_radical_comparison`, `quartic_radical_comparison`).
  - The β_d normalization matches `GF-496` and `w1-h` §3: infimum of the d-th power of the mass, subject to ν^{\*d} ≥ Lebesgue on [0,1] ✓.
  - Strictness comes from the strict certificate β_d > B_d ✓.

What remains is novelty and labeling, covered in M2.

## 5. Spot-check of other sections (not a full review)

- **§1.1 (1.1) and Proposition 1.0** check out. In particular, 9F ≢ 1 (mod 3) excludes the boundary equalities ✓.
- **Theorem 1.2(1)–(2)** ✓. The trit-`1` indicator case analysis and the telescoping identity (1.7) are correct.
- **Theorem 1.3.** Its slope (A − cE₁ − E₁² − (c+2E₁)/2 − 1/4)·n agrees with (1.9) once S_η ~ n/2 and C_η ~ n/4 are substituted ✓.
- **Theorem 2.1 counts.** The certificate snippet reproduces [1,1,1,1,0] for φ and 696 for √2 at cut 42. These are finite measurements and say nothing about the true digits.
- **Spike formulas (3.1)–(3.2).** Reproduced for h ∈ {1,2,3,5} ✓.

## 6. Required revisions before registration

1. **(M1)** Restate (1.8) with coefficient (|E₁|+2)/2 and |U_N| ≤ W(N) + 1/4 + |c|/2, or supply a proof of the ½W bound. Remove the self-correcting text.
2. **(M2)** Describe §3.2 as an expanded exposition of the `GF-557`/`w1-h` transfer, not a new result. Fix the table's baseline cell and give the numeric consequences the label `Paper proof` + `Finite certificate`.
3. **(m1–m4)** Replace the proof of Theorem 1.1 with §3 above. Add the checks C\* > (3/2)^{2/3} and the ℓ-monotonicity bound M_up < 2C_hi·6^{1/3}/((C_lo−1)·a_lo) to the integer certificate.
4. **(m5, m6, N1, N2)** Label the Lean blueprint as unverified design. Remove draft artifacts. Attribute the gain to the sector recovery.

None of these changes alters the headline constant **1.981286** or the conditional per-switch constant **0.990643**. No permanent benchmark status changes are warranted.
