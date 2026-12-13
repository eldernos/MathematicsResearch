# Phase 64 · R1-WC Referee Report — Team WC Wildcard (Neon)

**Referee:** Independent cross-provider referee R1-WC (Claude Opus 5.5)
**Audited:** `notes/phase64/w1-wc-wildcard-neon.md` (321 lines), `scripts/phase64_w1_wc_wildcard_neon.py` (1034 lines, SHA-256 `cda5613e…2b352fa`)
**Worktree / branch:** `C:\Users\chaos\MathematicsResearch-phase64`, `research/phase-64-classical-digit-laws` (HEAD `eb07a77d`; W1-WC files untracked)
**Scope:** read-only audit. No edits to the W1-WC files, no commits, no pushes, no subagents.

> **Reminder:** cross-model AI review is **not** independent human peer review. This report does not establish global priority and does not change any benchmark status.

---

## Verdict

**ACCEPT WITH MAJOR REVISIONS (wording, attribution and comparisons only).** I found **no Critical defect**. I checked Theorems 1, 2A, 2B(1), 2B(2) (structure), 3 and 4 line by line and recomputed every headline constant independently. All the mathematics holds as `Paper proof` + `Finite certificate`.

The revisions are needed for these reasons:

- **M1:** one comparative claim is false. Digit sum and nonzero count are different observables, so the claimed "√2 × GF-512" gain does not follow.
- **M2:** one "kernel-verified" citation in Theorem 4 does not apply as stated. The inequality it supports is still true by a short elementary argument, given below.
- **M3:** one transfer hypothesis is mis-stated, which leaves a small gap.
- About a dozen minor labelling, consistency and documentation issues remain.

The headline mechanisms stand under adversarial checking:

- the *d!*-collision carry reduction;
- the bounded shift-monotone potential with universal ½ excess retention;
- the Log-Bernoulli all-radix bound;
- the *d*-fold Dirichlet–Abel bound;
- the 4-line β₃ ≥ 125/124 bound;
- the non-monic *N*^{1/4} overshoot.

---

## Replay (independent)

| Check | Result |
| :--- | :--- |
| `python -I -B scripts/phase64_w1_wc_wildcard_neon.py` | exit `0`, stderr `0` bytes |
| `python -I -B -O scripts/phase64_w1_wc_wildcard_neon.py` | exit `0`, stderr `0` bytes |
| stdout identical across the two modes | **yes** (`cmp` equal) |
| stdout SHA-256 (LF) | `c41239279e58ea4462f90549dbd8c333af1d3a4ba6312fd27f20bf4dc8d441ba` (**matches** §7) |
| source SHA-256 | `cda5613e7c9c41a8e130f7a976e61e506754aad6a78bfc85f7eb9cfda2b352fa` (**matches** §7) |
| Checks / failures | `7476` / `0` (matches) |
| Zero floats | AST self-scan passes: no float/complex literals, no `Div`/`Pow`/`pow`/`assert`/`eval`, stdlib `{ast, fractions, pathlib, sys}` only; 9 negative fixtures plus an active failure-path probe |
| Python | 3.13.13 (Windows host) |

The independent float cross-check (my own scratch script, not committed) reproduced **every** numerical constant in the headline table and Theorem 3 to the stated digits. Details are in the "Constants" section below.

---

## Critical

None.

---

## Major

### M1. "Strictly stronger than `GF-512` by a full factor √2" compares two different observables (Thm 3(3), headline row 6, §0)

Theorem 3(3) bounds the **digit sum** Σ₃ = *C*₁ + 2*C*₂. `GF-512` bounds the **nonzero count** *C*₁ + *C*₂. Neither bound implies the other:

- *C*₁ + 2*C*₂ > 1.5166√*N* gives only *C*₁ + *C*₂ > 0.758√*N*, which is weaker than `GF-512`'s 1.0724√*N*.
- Conversely, `GF-512` gives only Σ₃ > 1.0724√*N*.

The phrases "strictly stronger … by a full factor of √2" (line 225) and "√2× sharper in base 3" (headline) are therefore **false as comparisons**. The same applies to the base-10 Σ₁₀ versus *A*₁₀ framing.

**Required fix:** present Σ_b as a **new observable** with its own bound, not as an improvement of `GF-512`. Base-*b* digit-sum lower bounds for `BC-01`–`BC-04` are genuinely new and useful under objective (3).

The underlying result is sound. `GF-500`'s transfer lemma `binaryOnes_eventually_strict_23_20_of_interval_of_atomic` (`Phase55ClassicalRecurrence.lean:770ff`) takes an arbitrary nonnegative integer weight sequence `a : ℕ → ℤ`. Theorem 1(1) supplies the interval hypothesis with error *D*·Σ_b(*N*) + *P*. So the √(23/10) digit-sum composition is legitimate, and it is even Lean-composable.

### M2. Theorem 4 step 1 misapplies `abel_profile_deficit` / `layer_sum_le` "with *z* = 0"

The note invokes the kernel lemma at *z* = 0. The lemma's hypotheses rule this out:

- `abel_profile_deficit` (`Phase63QuadraticOvershoot.lean:717`) requires `hz : 0 < z` and a **deficit hypothesis** `binaryOnes a N + 2*c*z ≤ c*sqrt N`.
- The private `layer_sum_le` allows *z* = 0, but then still requires *S*(*N*) ≤ *c*√*N*.
- Under the contradiction hypothesis *S*(*n*) ≤ *c*√*n* + κ*n*^{1/4} + *C*₀, the bound *S*(*N*) ≤ *c*√*N* is **not available**.

So the cited kernel lemma **does not apply**, and §6 Module B's "reusing … `abel_profile_deficit` … verbatim" is inaccurate.

**The inequality itself is true** by a 3-line layer argument with no deficit hypothesis. With *D* := *D*_{2X}:

```
binaryPairs(N) = Σ_i a_i S(N − i) ≤ c Σ_i a_i √(N − i) + D·S(N),
Σ_i a_i √(N − i) = ∫_0^{√N} S(⌊N − t²⌋) dt ≤ c πN/4 + D√N,
⇒ binaryPairs(N) ≤ c²πN/4 + c D √N + D (c√N + D) = c²πN/4 + 2cD√N + D².
```

**Required fix:**

1. Replace the citation with this argument, labelled `Paper proof`.
2. Or add a new deficit-free Lean lemma in Module B.
3. Amend §6 so it no longer claims verbatim reuse for this step.

The rest of the Theorem 4 coupling checks out against the Lean source:

- **`uniform_abel_profile` (line 746):** it is genuinely parameterised by `c > 0`. Its hypotheses hold with *D_k* = κ*X_k*^{1/4} + *C*₀ = *o*(√*X_k*) and *E_k* = *O*(√*X_k*) = *o*(*X_k*). The *E_k* bound comes from Theorem 1(2) at *d* = 2 with error *C_f*(*S* + 1).
- **`excess_count` (line 529):**
  - The `excess` it uses is (fiber − 2)₊ over **ordered** fibers, matching (*r*_m^{(2)} − 2)₊.
  - Hypothesis `hm` holds with *M* = 2*X*.
  - The balance τ = √(3*J*/2) gives τ/3 = *J*/(2τ) = √(*J*/6). The excess-*W* terms combine because excess(*W*) ≤ excess(*V*).
  - The residual τ|*W*|/6 + *J*|*V*|/τ is *O*(*X*^{3/4}), as claimed.
- **Arithmetic:**
  - (4.3) carries the factor 4·2^{3/4} because the retention coefficient is ½, not 1.
  - The final contradiction condition (margin)⁴ > (1024/9)·*c*⁶·δ·κ⁴ is algebraically correct; I re-derived (4·2^{3/4})⁴·(1/18) = 1024/9.

### M3. The Theorem 2B(3) hypothesis "≥ *K*(*V* − *U*) − *o*(*V*) uniformly" is not what Theorem 1 delivers

Theorem 1's error terms are *C_f*(*A_b*(*V*)^{d−1} + 1), with an extra log factor in (1.7). These are *o*(*V*) only when *A_b*(*V*) = *o*(*V*^{1/(d−1)}). That holds for the actual application, but not unconditionally for every 0 ≤ *U* < *V*.

The proof of (2.6) only needs the error to be *o*(*N_j*) for *V* ≤ *N_j* along the contradiction subsequence. There *A_b*(*V*) ≤ *S*(*N_j*) ≤ *cN_j*^{1/d}, so the error is *O*(*N_j*^{(d−1)/d} log *N_j*) = *o*(*N_j*).

**Required fix:** restate the hypothesis of (2.6) in this subsequence form, or add the one-line reduction. All the "eventual" bounds in Theorem 3 depend on this transfer. The logic survives, but the theorem as stated does not formally cover its own application.

---

## Minor

1. **Lemma 1.2(3), popcount bound:** it applies part (1) at *N* = (2^L − 1)*r*, which can have more than *L* bits, while part (1) is stated for *L*-term representations. Fix by folding bit *j* into bin *j* mod *L*; this preserves *N* mod (2^L − 1) and the weight. The script's Audit 1A already does exactly this.
2. **The (2.5) certification logic is not written out.** The script certifies at λ_test with the self-similarity factor (λ/λ_*)^{1/d} set to 1 and *Q_j* evaluated at λ_test. The valid argument runs: assume λ_* ≥ λ_test, let λ ↑ λ_*, and use the monotonicity of *Q_j* in λ, continuity, and the strict margin. The note should state this. My float recomputation of the margins (lb^d versus 1 − λ_test):

   | *d* | lb^d | 1 − λ_test | ratio |
   | :--- | :--- | :--- | :--- |
   | 3 | 0.02178 | 0.01961 | 1.11 |
   | 4 | 0.03147 | 0.03030 | 1.04 |
   | 5 | 0.03707 | 0.03571 | 1.04 |
   | 6 | 0.04056 | 0.03846 | 1.05 |

   All the claims are correct.
3. **The script's docstring is stale.** It says β₄ > 32/31, β₅ > 27/26, β₆ > 25/24 and "κ = 1/9000 for u ∈ {7, 21}". The code and the note certify 33/32, 28/27, 26/25 and κ = 1/7000. Correct the docstring.
4. **Audit 1C is a truncated-graph proxy.** It runs Bellman–Ford on the **truncated** graph {1, …, 3*u*}, which gives a function ≥ the infinite-graph δ, and checks shift monotonicity only for τ ≤ 2*u*. The note calls these "exact … potentials δ(τ)". Relabel them as a truncated finite proxy. The proofs do not depend on it.
5. **The "63/63 Rivoal crossover closed" check is not independent evidence.** Audit 3B only re-checks ρ₂(*a*_⊥) ≥ 1/*w*₂(*a*) for *a* ≤ 63, which is Lemma 1.2(3). Say so.
6. **Falsifier 1.5(2) does not isolate *B_r* ≥ 0.** The example 2 − √2 with *T*₀ = −2 also violates *C* ≥ 1 (or *a* ≥ 1 if written as 4*z* − *z*² = 2). Moreover *B_r* ≥ 0 is **not necessary** in general. For *y* = (1 + √13)/6 (3*y*² − *y* = 1, *a* = 3, *B* = −1, *C* = 1), my scratch run gives carries *T*₁..*T*₁₉ = 3, 4, 2, 1, 2, 5, 4, 2, 5, 4, 2, 1, 2, 4, 2, 4, 9, 10, 9, all ≥ 1. Reword the item as "the proof uses *B_r* ≥ 0; here is an example where dropping the sign conditions breaks positivity". Do not present it as necessity.
7. **The BBCP constant (2*a_d*)^{−1/d} (§5, headline) conflicts with the repo's Phase 59 audit table.** `notes/phase59/w1-f-lit-audit-sonnet.md` lists "BBCP + Ridout 1/√a" for quadratics. Reconcile the two from the primary text before quoting 0.7937/0.8409.
8. **The Chen (1996) / Green (2001) *B*₃ constant (4/3)^{1/3} ≈ 1.1006 in §2.3(3) is unsourced** in the repo. Either cite the primary text with a locator or mark it as unverified. The claim is not load-bearing.
9. **"1/√3 (`BC-02`^{−1})" and "1/√5 (`BC-03`^{−1})"** suggest a benchmark linkage that does not exist. 1/√3 has different digits from √3. State explicitly that these are not roster constants.
10. **Labels in the base-3 and base-10 nonzero-count rows are mixed.** The numbers 1.3250, 1.2156 and 1.5375 are the **effective** *K*^{1/d} bounds with no β boost, yet they are labelled "Eventual". The base-2 rows use "Effective" and "Eventual (β)" consistently; harmonise the rest. The β boost could also be applied, which would be a stronger, legitimate claim.
11. **Lean `near V l x` includes *x* itself,** so *J*_Lean = *J*_note + 1. This is harmless at order √*X*, but mention it so the formalisation matches.
12. **The literature files are cited without paths.** Use `notes/phase59/w1-f-lit-audit-sonnet.md` and `notes/phase60/w1-d-gcd-lit-neon.md`; both exist.
13. **§6 is over-optimistic.** Lifting `BC-05`/`BC-06` past 3^{1/3} in Lean via β₃ ≥ 125/124 needs the Theorem 2B(3) transfer: Prokhorov compactness, convergence of *d*-fold convolutions, and the portmanteau theorem. That is not "< 120 lines with `Measure.conv` + `Complex.abs`". Re-scope the estimate.
14. **The κ = 1/100000 (ρ₂ = ¼) certificate is very tight.** The fourth-power ratio is about 1.028, so κ has only about 0.7% slack. The certificate is exact-rational and valid; flag it as tight.

---

## Note: adversarial checks that passed

### Polynomials (Theorem 3)

All three class-S forms are correct, and all have *B_r* ≥ 0 and *C* ≥ 1:

- **cbrt 2 − 1:** *y*³ + 3*y*² + 3*y* = 1.
- **ρ − 1:** *y*³ + 3*y*² + 2*y* = 1.
- **√2 + √3 − 3:** (*y* + 3)⁴ − 10(*y* + 3)² + 1 = *y*⁴ + 12*y*³ + 44*y*² + 48*y* − 8. This gives *a* = 1, *B*₃ = 12, *B*₂ = 44, *B*₁ = 48, *C* = **8**. The note already uses *C* = 8, and the script uses *T*₀ = 8.

All three roots lie in (0, 1) and share their fractional digits with the benchmark constants. I confirmed the expansions both numerically and symbolically.

### Lemma 1.1

The exact identity *T_m* = *b^m*(*f*(*y*) − *f*(*P_m*)) + (nonnegative tails) holds. The derivative bound *f*′(1) = *M_f* holds. Each tail is ≤ (*b* − 1)^{r−1}*A*^{r−1}; this is tighter than stated, and the stated bound is valid. The *r* = 1 tail vanishes.

### Lemma 1.2(1)–(2)

- The merge-move termination and the representative argument are correct (cyclic sturdiness).
- In the closed-cycle identity (*b* − 1)Σ τ = *u* Σ *w* and *uN* = (*b^L* − 1)τ₀:
  - the *r* = 0 and *r* ≥ 1 cases are correct;
  - *P* | *L* holds;
  - equality is attained by τ₀ = *r*, *w* = ⌊*b*τ/*u*⌋, and τ never hits 0 because gcd(*u*, *b*) = 1.

### Lemma 1.2(3)

- The Bernoulli telescoping 2^L ≤ (1 + *u*)^{Σk} is correct.
- The −1 ∈ ⟨2⟩ complement-symmetry argument is correct.
- Exactly 24 odd 3 ≤ *u* ≤ 99 have −1 ∈ ⟨2⟩ (recomputed independently).
- ρ₂(7) = ρ₂(21) = ρ₂(73) = 1/3, ρ₂(15) = ρ₂(45) = ¼, ρ₂(23) = 4/11, ρ₃(2) = 1, ρ₁₀(3) = 3 and ρ₁₀(1) = 9, all recomputed.
- The 17/24 prime density is Hasse's.

### Lemma 1.3 (the main target of the brief)

- **(1) Boundedness:** the cycle-deletion argument plus "at most *u* − 1 simple-path edges start below *u*" is correct. Cycles are nonnegative by Lemma 1.2(2).
- **(3) Shift monotonicity:** this is **correct and exact**. The last edge *v* → τ + *u* with digit *w* is replaced by *v* → τ with digit *w* + 1. The source is the same, so the weight is the same, and τ ≥ 1 keeps the edge valid.
- **(4) Universal ½ retention:** with *k* = 2*j* + *r* and τ* = τ − *uj*, we have 2τ* − *ur* = τ′ ≥ 1, so τ* ≥ 1. Then *j* ≥ (*k* − 1)/2. The argument is valid for **every** odd *u* ≥ 1, including *u* = 1, where it reduces to τ ≥ (*k* + 1)/2.
- **No counterexample exists, by proof.** The script's truncated scan for *u* ∈ {1, 3, 5, 7, 9, 11, 13, 15, 21, 23, 31, 45} also finds none.

### Theorem 1 proof

- **Bad-column count:** ≤ *d A*^{d−1} is correct.
- **Divisibility on good columns:** *d*! divisibility of both *c*^{(d)} and *r*^{(d)} is correct.
- **Settling:** *g*-divisibility after *e*_max good steps is correct.
- **Lower-order terms:** the error term absorbs all lower-degree carries, because each Σ_{m≤V} *c_m*^{(r)} ≤ ((*b* − 1)*A*(*V*))^r and *r* ≤ *d* − 1. It also absorbs all diagonal and duplicate tuples, since these occur only on bad columns.
- **Non-settled columns in (1.6):** the bound 2*T*_{m−1} ≥ 1 + *a r_m* uses *B_r* ≥ 0. The loss there is bounded by ρ + 2*M*_δ regardless of the size of *r_m*. **Correct.**
- **(1.7):** segment telescoping with *T_m* ≥ *g* on settled-good columns, and Bernoulli 1 + *u*(*b* − 1)^d *k* ≤ (1 + *u*(*b* − 1)^d)^k. **Correct.**
- **Limits:** *K_b*^Ber → (*d* − 1)! as *b* → ∞, and ((*d* − 1)!)^{1/d} ~ *d*/*e*. **Correct.**

### Theorem 2A

- The Abel summation boundary term vanishes because φ(*N*) = 0, and the monotonicity direction is right.
- In the Beta–Gamma algebra, ((*k* − 1)/*d*)·*B*(1 + 1/*d*, (*k* − 1)/*d*)·*c*·*B*_{k−1} = *c^k*Γ(1 + 1/*d*)^k/Γ(1 + *k*/*d*).
- The normalisation Γ(1 + *d*/*d*) = 1 is right.
- The bound is sharp for {*n^d*}.

### Theorem 2B(1)

- ν = μ^{*d} − λ Leb is a nonnegative measure of mass 1 − λ.
- Its Fourier transform at 2π kills the Lebesgue part.
- *q*^d ≤ 1 − λ, and Re(*e*^{−iπ/d} μ̂) ≥ (1 − ε)cos(π/*d*) − ε.
- For *d* = 3 this gives ε ≥ 1/5, so β₃ ≥ 125/124. **Correct.**

### Theorem 2B(2) self-similarity and Fubini step

- The rescaling μ_a is valid because nonnegative summands with total ≤ *a* each lie in [0, *a*].
- ∫*g* dμ = *g*(1) − ∫*F g*′ dt holds with the sign correct: *g*(1) = cos φ and −*g*′ = 2π sin(2π*t* − φ).
- The sign intervals *I*± are correct, the *I*₋ contribution is exactly −2, and the substitution *t* = (*v* + α)/2 is correct.
- The binomial-tail bound on *F* is valid.
- In the script:
  - the Abel-summed step-function lower bound uses left endpoints with *F* increasing, and lower bounds on cos only where the increment is positive;
  - the Machin π, the alternating sin/cos/exp/ln series and the Γ enclosures are valid one-sided brackets.

### Constants (independent float recomputation)

| Constant | Recomputed value |
| :--- | :--- |
| 3^{1/3}, (153/50)^{1/3} | 1.44225, 1.45180 |
| 3^{1/3}/Γ(4/3) | 1.61510 |
| 12^{1/4}, (12.375)^{1/4} | 1.86121, 1.87558 |
| 12^{1/4}/Γ(5/4) | 2.05340 |
| *K*₃^Ber(1,3) | 2.32657, giving 1.32507 / 1.48387 |
| *K*₁₀^Ber(1,3) | 1.79638, giving 1.21562 / 1.36131 |
| *K*₁₀^Ber(1,4) | 5.58905, giving 1.53757 / 1.69634 |
| Σ₁₀ cubic | 2.63810 / 2.93483 |
| Quadratic Σ₃ | √2.3 = 1.51658, √(8/π) = 1.59577 |
| Quadratic Σ₁₀ | 4.54973 / 4.78731 |
| A–F / Bugeaud ratios (19.88–22.26×, 23.27–25.67×, 4.82–5.39×) | reproduce |
| Theorem 4, fourth-power ratios for (ρ, δ, κ) = (1, 1/9, 1/44), (½, 1/188, 1/500), (⅓, 1/3200, 1/7000), (¼, 1/40000, 1/10⁵) | 1.79, 1.32, 2.43, 1.028 |

The closed form *I*(δ) and the bound *I*(δ) ≥ (δ/4)(1 + ln((2 − δ)²/δ)) were re-derived and are correct.

### Theorem 3(4): Rivoal crossover

*K*(*a*, 2) = 2ρ₂(*a*_⊥) ≥ 2/*w*₂(*a*) gives √2 × Rivoal effective, uniformly in *a*. This is mathematically supported and consistent with the repo's primary-text reading of Rivoal Cor. 2(i) (class S: positive root of *aX*² + *b*₁*X* − *c*, *b*₁ ≥ 0). It supersedes Phase 59's "do not claim universal binary dominance" caveat for class S only. Keep the scope at class S explicit.

### Evidence labels and priority

- `Paper proof` + `Finite certificate` is appropriate.
- "No permanent benchmark status changes" is correct and must stay: every bound is density-zero.
- "Global priority Open" and the AI-review caveat are present.
- The phrase "zero external inputs" is accurate. `GF-500` is an internal kernel-verified result, and Ridout is not used.

---

## Required revisions (summary)

1. **M1:** drop the "√2 × `GF-512`" and "strictly stronger" digit-sum-versus-nonzero-count claims; present Σ_b as a new observable.
2. **M2:** replace the `abel_profile_deficit`/`layer_sum_le` "*z* = 0" citation with the elementary deficit-free bound above, and amend §6 Module B.
3. **M3:** restate the (2.6) hypothesis in subsequence form, or add the one-line reduction.
4. Minor items 1–14, notably the stale docstring (3), the Audit 1C labelling (4), the falsifier wording (6) and the BBCP constant reconciliation (7).

*Cross-model AI review is not independent human peer review.*
