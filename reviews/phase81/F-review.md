# Phase 81 · Wave 2 · Independent adversarial review of Package F

**Overall verdict: ACCEPT WITH MINOR REVISIONS.** No claim is REVISE or REJECT. Every analytic and arithmetic conclusion in `notes/phase81/Analytic/` survives reconstruction. Six wording or scope corrections are listed below. None changes a stated conclusion.

Reviewed commit: `63f7735d415ad11b7cfbb520e0a79da42f849962`. `git rev-parse HEAD` returned this value before any edit. The worktree was clean. Files reviewed: `README.md`, `Replay.md`, `Candidates.lean`, `check.py`, `expected_output.txt`. Primary statements: [dispatch §F](../../docs/phase81-dispatch.md#f--higher-order-analytic-deformations), [Phase 80 Analytic](../../notes/phase80/Analytic/README.md), GF-599 (`docs/registry/GF.toml`) and [BA-318](../../docs/barriers.md).

**Evidence scope.** This is an independent AI reconstruction of the paper proofs, with exact finite checks and a Hail replay. **Cross-model review is not independent human peer review.** The reconstruction was derived from the primary statements and the README. It does not replace refereeing. "Verified" below means one of: derived again by hand, or an exact or mod-prime finite computation of an instance. Finite computations establish only their instances.

## Claim-by-claim verdicts

README line numbers refer to `notes/phase81/Analytic/README.md` at the reviewed commit.

| ID | Claim | Verdict | Locator | Earliest failure | Smallest correction |
|---|---|---|---|---|---|
| F1 | Endpoint identity: 2(*BF*)(1) = π/*e* for every parameter choice | ACCEPT | l. 27 | none | none |
| F2 | Centered identity [*zⁿ*](*z*−2)ʲ*F* / *aₙ* = *dⱼ*/(*n*↓*j*), *j* ≤ *n*, *dⱼ* = (2*j*−1)!! | ACCEPT | l. 29–33 | none | none |
| F3 | Expansion of *cₙ*/*aₙ* through arbitrary fixed order *r*, remainder O(*n*⁻ʳ⁻¹) for exp(−*z*) + polynomial | ACCEPT | l. 15–19, 35, 69 | none | none |
| F4 | Falling-factorial diagonal *dⱼ*/*j*!; power-basis triangular matrix *M* with diagonal *dₘ*/*m*! | ACCEPT | l. 37–43 | none | none |
| F5 | Exact attainable range is a translate of ℚʳ⁺¹ (countable, no real-range leap) | ACCEPT | l. 21, 35, 43 | none | Optional: say "coefficient vector" means (*dⱼB*⁽ʲ⁾(2)/*j*!)ⱼ |
| F6 | Recovery of orders 0, 1 and the GF-599 limits | ACCEPT WITH MINOR REVISIONS | l. 45 | Presentation only (M1) | M1 |
| F7 | Uniform remainder through the moving endpoint and omitted tail; weight (*k*+1)ʳ⁺¹ᐟ² suffices | ACCEPT | l. 49–69 | none | none |
| F8 | Exponent *r*+1/2 is sharp on the power scale (sparse, plain) | ACCEPT | l. 71 | none | none |
| F9 | Sparse rational control preserving 2(*BF*)(1) = π/*e* | ACCEPT WITH MINOR REVISIONS | l. 73 | Scope statement (M2) | M2, M3 |
| F10 | Dense control: little-*o* holds outside the sufficient weight | ACCEPT WITH MINOR REVISIONS | l. 75 | Closing sentence (M4) | M4 |
| F11 | Minimal homogeneous differential order of *F* and exp(−*z*)*F* is 2 | ACCEPT | l. 79 | none | none |
| F12 | Minimal order 4 for (exp(−*z*)+*P*)*F*, *P* ≠ 0; infinitely many branches | ACCEPT | l. 81 | none (shorthand, M5) | M5 |
| F13 | Recurrence upper bounds (lag ≤ 3 for *h*, lag ≤ 4 for *c*) are distinct from differential order | ACCEPT | l. 83–89 | none | none |
| F14 | Valuation setup, restricted series *G*ₚ,ρ and the 2- and 3-adic table | ACCEPT | l. 93–122 | none | none |
| F15 | *Sₙ* has exactly *v*₂(*n*!) factors 2 when *v*₂(*n*!) > *v*₂(*d*) | ACCEPT | l. 124 | none | none |
| F16 | Four simple 3-adic branches, *n* ≡ 3, 6, 7, 8 mod 9, for the partial sums | ACCEPT | l. 124 | none | none |
| F17 | Denominators > *Aⁿ* outside O(1) indices per dyadic interval; *q*·\|error\| diverges off O(log *N*) indices | ACCEPT | l. 128–132 | none | Optional wording: the proof gives both denominators |
| F18 | Remaining gap is stated as **Open** | ACCEPT | l. 134 | none | none |
| F19 | Padé comparison as a finite certificate | ACCEPT | l. 138 | none | none |
| F20 | No algebraic-independence hypothesis or external theorem is used for π/*e* | ACCEPT | l. 23 | none | none |
| F21 | Formal types in `Candidates.lean` | ACCEPT | `Candidates.lean` | none | none |
| F22 | `check.py`, `expected_output.txt`, `Replay.md` | ACCEPT WITH MINOR REVISIONS | l. 142; `Replay.md` | Coverage gaps (M3, M6) | M3, M6 |

## Principal findings

**P1. The core argument is correct as written.** The weight exponent *r*+1/2 is produced by exactly two facts. On the sector *n*/2 < *k* ≤ *n* the bound *n*ʳ*R*ₙₖ ≤ (2*k*)ʳ√(*e*(*k*+1)) holds. On the diagonal *R*ₙₙ ≥ √(*n*+1) holds, because each factor squares to at least 1+1/*m* and the product telescopes. I re-derived every step of the three-region bound. In the region *k* ≤ *n*/2 the term ratio is ≤ *k*/*n* and *T*ₙₖ is the empty or leading part. In the region *k* > *n*, *dⱼ*/(2ʲ*j*!) = C(2*j*,*j*)/4ʲ ≤ 1. The bound *n*↓*j* ≥ (*n*/2)ʲ needs *j* ≤ *r* < *n*/2, which is why the proof states *n* > 2*r*.

**P2. The range statement does not leap to ℝ.** The coefficient of 1/(*n*↓*j*) is *dⱼB*⁽ʲ⁾(2)/*j*! = exp(−2)(−1)ʲ*dⱼ*/*j*! + *dⱼ*(*tⱼ*+*t*ⱼ₋₁). The map *t* ↦ (*tⱼ*+*t*ⱼ₋₁)ⱼ is unit-triangular over ℚ. Multiplication by *dⱼ* ∈ ℚ* preserves ℚʳ⁺¹. The power-basis range is the image under a unit-lower-triangular rational matrix, so it is again a rational translate. The statement does not use irrationality of *e*.

**P3. The two sharpness controls behave as claimed.** I recomputed both controls with floating logarithms of *aₙ* and nonnegative remainders *E*ₙₖ, for *N* = 4⁴,…,4⁷ and *r* = 0, 1, 2.
- Plain sparse control at *n* = *N*: the scaled residual is 1.04, 1.08, 1.11, 1.12 (for *N* = 4⁴,…,4⁷ at *r* = 0). It tends to 2/√π ≈ 1.128, so the liminf is ≥ 1, as claimed.
- Endpoint-preserving pair control at *n* = *N*+1: the scaled residual is 1.42, 1.46, 1.48, 1.49 at *r* = 0, with *r* = 1, 2 giving 1.41–1.49 and 1.40–1.49. It tends to (4/3)(2/√π) ≈ 1.50. This is consistent with liminf ≥ 4/3.
- At *n* = *N* the same endpoint-preserving multiplier gives about −1.14 (the pair puts −*w*_*N* on the diagonal). Sharpness uses only *n* = *N*+1, and README l. 73 correctly says so.

**P4. The differential-order claims were checked by a different route.** I computed the nullity mod the prime 2⁶¹−1 of the system Σᵢ₌₀ᵐ ℓᵢ(*z*)Φ⁽ⁱ⁾ = 0 using about 40 more Taylor equations than unknowns, with deg ℓᵢ ≤ *D*. A nullity of 0 mod a prime implies nullity 0 over ℚ.
- *P* = 0: no order 1 (*D* = 9). Order 2 has nullity 8, order 3 has 16 and order 4 has 24 at *D* = 9.
- *P* = *z*−1: nullity 0 for orders ≤ 3 at *D* = 9, nullity 1 at order 4 and *D* = 9.
- *P* = (*z*−1)(*z*−2) and *P* = 3(*z*−1)−2(*z*−1)(*z*−2): nullity 0 for orders ≤ 4 at *D* = 9, nullity 0 for order 3 at *D* = 16, and nullity 3 and 7 for order 4 at *D* = 14 and 18.

This agrees with minimal order 2 versus 4. The monodromy proof is complete: a loop around 2 followed by a loop around 0 gives *F* ↦ *F*+2π*H* with *H* fixed. That separates *F*, *XF*, 1, *X* over ℂ(*z*). It also forces any annihilator to kill the four ℂ-independent solutions *PF*, *PH*, *XF*, *XH*.

**P5. Recurrence lags.** Coefficient recurrences were tested mod the same prime, with the lag counting *cₙ*,…,*c*ₙ₋ₗ. For *h* the order-3 recurrence exists with *D* ≤ 10 (nullity 9 at *D* = 10) and order 2 does not. For *c* with *P* = *z*−1 the order-4 recurrence exists (nullity 6) and order 3 does not up to *D* = 10. The README claims only upper bounds, and these are consistent with them.

**P6. The p-adic table matches the data.** I recomputed *v*ₚ(*n*!·*h*ₙ) and *v*ₚ(*n*!·*Sₙ*) for 0 ≤ *n* ≤ 400, independently of `check.py`.
- p = 2: *n*!*Sₙ* has valuation exactly 0 for all *n*. The coefficient *n*!*hₙ* has valuation 0 for even *n* and 1 for *n* ≡ 1 mod 4 (both as the table says). For *n* ≡ 3 mod 4 it ranges over 2…8.
- p = 3, *S*: valuation 0 on *n* ≡ 0 mod 9, exactly −1 on *n* ≡ 1, 2, 4, 5 mod 9, and elevated on *n* ≡ 3, 6 (1…5), 7 (0…5) and 8 (0…4). This is exactly the branch set {3, 6, 7, 8} mod 9.
- p = 3, *h*: valuation 0 on *n* ≡ 0, 3, 6, 8, −1 on 1 and 4, and elevated on 2, 5, 7 mod 9, as the table says.
- *v*₂(den *Sₙ*) = *v*₂(*n*!) for 5 ≤ *n* ≤ 400 with no exception.

**P7. Real error.** For the undeformed series (*J* = 0, *C* = e⁻²), the ratio (π/*e* − 2*Sₙ*)/(2*C aₙ*) was 0.963 and 0.981 at *n* = 50, 100, using 60-digit constants. The ratio at *n* = 200 is not meaningful at that precision (2⁻²⁰⁰ is near the constants' resolution) and was discarded. A run for *t* = 1/3 was not completed.

**P8. Fixed-order expansion checked directly.** I recomputed *n*ʳ⁺¹(*cₙ*/*aₙ* − Σⱼ≤ᵣ *dⱼB*⁽ʲ⁾(2)/(*j*! *n*↓*j*)) exactly for four parameter sets (*r* = 0, 0, 1, 3) at *n* = 100, 200, 400, 600 and test orders 0…4. All residuals are bounded and converge, for example −0.133 → −0.135 at order 0 and 0.202 → 0.203 at order 1 for *t* = ∅. This is the full computation behind F3, not only the sampled one in `check.py`.

## Minor revisions (none changes a stated conclusion)

- **M1 (F6, l. 45).** Phase 80's *t*-direction, *t*(*z*−1)(1−exp(−*z*)), lies outside the displayed Phase 81 family. Only its *s*-direction (*z*−1)(*z*−2) is inside. The recovery of both GF-599 limits is correct because the expansion theorem holds for any entire multiplier, but the text should say this. Say too that the order-one limit is *t*₀+*t*₁−exp(−2) with *t*₁ = 0 when *r* = 0. I verified *B*(2) = *t*+(1−*t*)e⁻² and *B*′(2) = *t*+*s*−e⁻² for the Phase 80 multiplier.
- **M2 (F9, l. 71–73).** The sparse multipliers have radius of convergence exactly 2 and are not entire. They lie outside the family exp(−*z*) + polynomial, where every order holds. The sharpness claim is about the *universal absolute weight* class, not about that family. State the scope in one sentence next to "optimal as a universal absolute weight".
- **M3 (F8, F22, l. 63, 71 and `check.py`).** The text bounds the omitted tail by *n*ʳ*T*ₙₖ ≤ (*r*+1)(2*k*)ʳ. `check.py` uses the sharper 2(*r*+1)*k*ʳ via 2·(*n*↓*r*) ≥ *n*ʳ, tested only at *n* = 1024, 4096 and *r* ≤ 6. The sharper bound holds for *n* ≥ *n*₀(*r*) because *n*ʲ/(*n*↓*j*) ≤ *n*ʳ/(*n*↓*r*) ≤ 2. State it in the README with this threshold. The checker also has no test of the exact-endpoint pair control (my P3 supplies one).
- **M4 (F10, l. 75).** The sentence "The weight is therefore sufficient and universally sharp" follows the dense control, but sharpness comes from the sparse control. The dense control shows only that the sum Σ|*wₖ*|(*k*+1)ʳ⁺¹ᐟ² < ∞ is not necessary for a given multiplier. Move or reword. The three bounds (*k* ≤ *n*/2, *n*/2 < *k* ≤ *n*, *k* > *n*) check out and give an O(*n*⁻¹ᐟ²) scaled residual.
- **M5 (F12, l. 81).** "Forces the combination multiplying *F* to vanish" should read: the translation gives 2π*H*(α+β*X*) = 0 for a relation α*F*+β*XF*+γ+δ*X* = 0, hence α = β = 0 since *X* is transcendental over ℂ(*z*), then γ = δ = 0. The argument is sound; the shorthand hides one step.
- **M6 (F22, `Replay.md`).** The receipt names starting commit `9586cc2c` and tree `0076eeca…`, not the commit that contains these files. The three digests are correct for the reviewed tree (re-verified below). It does not record a digest for `README.md`, and the GitHub-render check on 10 displayed equations was not repeated in this review. A fresh receipt line with the reviewed commit would close this.

## Additional notes

- **Wording of F17.** The README says the *smaller* of the two reduced denominators is ≤ *Aⁿ* at O(1) indices per dyadic interval. The proof bounds the exceptions of each row at each prime separately, so it gives the stronger statement that both denominators exceed *Aⁿ* off a union of O(1) indices. This is consistent with GF-599 (`min(den cₙ, den Sₙ) > Aⁿ`).
- **F18 stays Open.** The gap (approximation of the four 3-adic roots by integers *m*, linear-in-*n* depth) is not claimed solved. The derived necessary condition is correct: a bounded value of *q*·|error| forces the odd part of the denominator of 2*Sₙ* to be ≤ poly(*n*), since the 2-part is ≥ 2ⁿ⁻ˢ⁽ⁿ⁾⁻¹ and the error is ≍ 2⁻ⁿ*n*⁻ᴶ⁻¹ᐟ². The 3-adic correction has valuation ≥ *n*/2 − O(log *n*) after multiplication by *n*!. Both are consistent with the table.
- **Padé (F19).** Passing `check.py` shows: full-rank diagonal [*m*/*m*] solves for *m* ∈ {1, 2, 4, 8, 12} on four multipliers, exact Taylor matching, nonzero denominator at 1, and *q*·|error| strictly above 1 and above the paired Taylor quantity. The reference interval for π/*e* ([1.155727349, 1.155727350]) is independent of the Padé equations. The example in the README (error ≈ 1.47·10⁻¹⁶, *q*·|error| ≈ 3.54·10¹⁶⁷) matches `expected_output.txt`. The README correctly claims no Padé convergence theorem and no general-*m* denominator bound. Note that the Taylor quantity at degree 4 is 0.78 < 1 for the undeformed series, which is why the comparison is against the Taylor quantity and not only against 1.
- **Candidates.lean (F21).** `centeredCoeff_fall` quantifies over *j* ≤ *n*; every natural subtraction `n - k` has *k* ≤ *j* ≤ *n*, so it is exact. `wallis` n = *n*!/(2*n*+1)!! over ℚ. The denominators `wallis n` and `fall n j` are positive for *j* ≤ *n*, so ℚ-division conventions are not used. `triangularCoeff_fall` has the correct guard *K* ≤ *n* and finite support hypothesis. In `truncatedJet`, `2 ^ (k - j)` with *k* < *j* is multiplied by `choose k j` = 0, so the junk exponent is harmless. Both statements are true by the argument in l. 29–43. The module contains no `sorry` and no axioms. It elaborates (Hail, exit 0). These are **statement types only**; no theorem is proved, and nothing in the module covers the analytic remainder.
- **Benchmarks.** No benchmark status is touched, and none should be: the claims are paper proofs and finite certificates about π/*e*, not about a roster constant.

## Strongest surviving conclusion

For every integer *r* ≥ 0 and all rational *t*₀,…,*t*ᵣ the multiplier *B* = exp(−*z*) + Σⱼ *tⱼ*(*z*−1)(*z*−2)ʲ gives 2 lim *Sₙ* = π/*e* and the expansion *cₙ*/*aₙ* = Σⱼ≤ᵣ *dⱼB*⁽ʲ⁾(2)/(*j*! *n*↓*j*) + O(*n*⁻ʳ⁻¹). The coefficient vector ranges over exactly e⁻² times a fixed vector plus ℚʳ⁺¹. For arbitrary multipliers the weight Σ|*bₖ*|2ᵏ(*k*+1)ʳ⁺¹ᐟ² < ∞ gives o(*n*⁻ʳ), and no smaller power exponent does (including with rational coefficients and the exact endpoint, at the cost of leaving the entire-multiplier family). The minimal homogeneous differential order is 2 for *F* and exp(−*z*)*F* and 4 for every *BF* with *P* ≠ 0. For every fixed rational deformation the reduced denominator of *Sₙ* has exactly *v*₂(*n*!) factors 2 once *v*₂(*n*!) > *v*₂(*d*), and any fixed exponential bound on both reduced denominators holds outside O(1) indices per dyadic interval. The first open step remains an upper bound on the approximation of the four 3-adic roots by integer arguments. The Padé finite certificate shows no advantage in *q*·|error| at the sampled degrees and proves no theorem.

## Hail replay receipt

Replay of `notes/phase81/Analytic/` with the `Replay.md` command, using `ssh -o BatchMode=yes hail`, not WSL. The private directory was `/tmp/phase81-Frev.Ti8tvQtm`, created by `mktemp -d` and removed on exit by `trap`. A follow-up `ls /tmp/phase81-Frev.*` reported no such path. `~/wave3b-timing` was not touched. `$HOME/phase80-hail` was used only as a read-only Lean dependency environment for `lake env lean --root=<tmpdir>`.

| Item | Result |
|---|---|
| Host | `Hail` |
| Python | 3.14.4 |
| `python3 -I -B check.py` vs `expected_output.txt` | `cmp` succeeded (byte-identical) |
| `python3 -I -B -O check.py` vs `expected_output.txt` | `cmp` succeeded (byte-identical) |
| plain vs `-O` output | `cmp` succeeded |
| `check.py` SHA-256 | `b2909e8e21812f5849ee45f976fcc4914f3739093639b14efcfa6aa7ef8365cd` |
| `expected_output.txt`, `plain`, `opt` SHA-256 | `33c9ac0a0d46c2605eb5324a5dc03b5ca667d82846609ed21d25ae10e9e2f889` (all three) |
| `Candidates.lean` SHA-256 | `f471dc37baf6544d00b79d0c95db3930c9b4439aaea6f2f185e23b288cf9f50c` |
| `lake env lean` on `Candidates.lean` | exit 0 |

All digests equal the values in `Replay.md`. The Lean run elaborates the two candidate proposition types only.

Computations P3–P8 were run with local Python (Windows, exact `Fraction` where exact, 61-bit prime arithmetic for nullities, float logs for P3). They are sanity checks outside the replay receipt and are not committed.

## Limits of this review

- **Replayed and re-derived:** the analytic proofs (expansion, uniform remainder, controls, differential order, valuations, divided-difference exceptions) were re-derived from the primary statements. The finite checker was replayed on Hail.
- **Not re-run:** `scripts/github_render.py` (GFM and MathJax rendering of the README), `scripts/portal.py`, the registry, the full unit tests and `scripts/verify.sh`. This review writes no registry entry.
- **Not covered by any finite certificate here:** the exact-endpoint sparse control, the *p*-adic exceptional-class lifts beyond *n* = 96 in `check.py` (my data goes to *n* = 400), and the all-index denominator statements, which are paper proofs.
- **Status:** nothing here is independent human peer review. A human referee should check in particular the divided-difference step l. 130 and the finite-prime-sum divergence l. 130.
