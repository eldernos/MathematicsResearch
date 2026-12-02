# Phase 39 Stage 0 §4 — Cross-provider audit of GF-209, GF-210, GF-211 (`S0-Audit-Sonnet`)

- **Base commit:** `62524d8` (Phase 39 Stage 0 §2–§3 repairs). **Worktree branch:** `t3/s0-audit-gf209-gf211`.
- **Auditor:** Claude Sonnet 5.5 (cross-provider reconstruction; read-only on all registry, benchmark, atlas, README, paper and site files).
- **Epistemic status.** This is an AI cross-provider review. It is **not independent human peer review.** The Phase 38 reviewers `R1-Sonnet` and `R6-Sonnet` belong to the same model family as this auditor, so their blind spots and mine may coincide. Nothing here changes any evidence label; it only reports what this audit could or could not reproduce.

## 0. Verdict

| Result | Verdict | Critical | Moderate | Minor |
|---|---|---|---|---|
| GF-209 (signed Lambert descent, NAF compression, E₊(8)) | **Stands as stated, conditional on the inherited Phase 36/37 CRT inputs, which were not re-derived (§5).** One metric attribution is wrong in four public places (M1). | 0 | 1 | 4 |
| GF-210 (multi-bit occupancy, critical E\*(2)) | **Stands.** The Stage 0 §3.6 short-arc-to-discrepancy proof is complete and rigorous; `D⁺(E*(2);2) ≤ 1 − 13×10⁻¹²` follows (§2.3). | 0 | 0 | 2 |
| GF-211 (cyclotomic point process, square packets, weighted transfer) | **Stands within its stated scope.** The registry statement reads broader than the argument (m5). | 0 | 0 | 2 |

**No Critical finding.** Every numerical claim I recomputed reproduced. The one Moderate finding changes a stated *reason* for a theorem, not the theorem: the ordinary `E₊(8)` result for ℓ ≥ 8 is true because of the **NAF** weight majorant (budget 0.303977545 < 313/1024), but the public text credits the **popcount** majorant, and popcount alone gives budget 0.306176930 > 313/1024 and would not clear the length-8 floor.

## 1. Method and evidence

1. Read the three notes, the registry entries (`docs/registry/GF.toml:3078` GF-209, `:3093` GF-210, `:3107` GF-211), `docs/results.md`, `notes/phase38/README.md`, the Phase 36/37 inputs cited by each result, and the two Lean files (`NormalityChecker/SignedBorrowClosure.lean`, `NormalityChecker/NafGeometricTransfer.lean`; neither contains `sorry`).
2. Wrote `scripts/phase39_s0_audit_sonnet.py` (checks A–J). Its certificates use `Fraction`/integer arithmetic only. It does not import the Phase 38 replays, except in `--ablate`, which patches copies of `phase38_lambert_exploitation_sol.py` on purpose.
3. Replayed the Phase 38 scripts locally and on Hail (`ssh hail`, Python 3.14.4) and compared the printed numbers with the notes.
4. Ran ablations of the GF-209 thresholds.

Reproduction (from the repository root; the `--ablate` mode needs `scripts/phase38_*.py` beside the script):

```
python3 -B scripts/phase39_s0_audit_sonnet.py                    # about 10 s
python3 -B scripts/phase39_s0_audit_sonnet.py --measure --ablate  # about 60 s
```

Both runs print `PASS` locally and on Hail. SHA-256 on Hail: `phase39_s0_audit_sonnet.py` = `0a274af3579b474669d0abf4a2999e45b3e13d755dd8bab5bc17c876f462322f`; `phase38_lambert_exploitation_sol.py` = `12404a95…02b0`; `phase38_cyclotomic_pointprocess_sol.py` = `66bb04df…2d`.

| Check | What it does | Label |
|---|---|---|
| A | Brute-force free-end two-state NAF block floors κ(2..16); κ(2)=κ(3)=1/4, κ(4)=9/32, κ(8)=313/1024; thresholds and superadditivity of S(ℓ)=ℓκ(ℓ) | Finite certificate |
| B | Short-arc lemma on random orbit chains (1122 chains with H ≥ 3, all with constant leading digit) and sharpness of ℓ < 1/4 | Finite measurement + proof check |
| C | E\*(2) critical gap: exact Poisson moments, Paley–Zygmund constant 0.028744340, gap/width 1.3385×10⁻¹¹ ≥ 1.3×10⁻¹¹ | Finite certificate |
| D | Each claimed D⁺ bound lies strictly between the single-one periodic orbits D₄₄/D₄₅, D₂₅/D₂₆, D₂₂/D₂₃ | Finite certificate |
| E | Run-ratio inequality `min(m,r)+1 ≥ (min(r,G−1)+1)·min(m,G−1)/(G−1)` on a grid | Finite certificate |
| F | Overlap identity bound, Paley–Zygmund constant and NAF length bound for m = 2⁴⁰ | Finite certificate |
| G | GF-211 resonant-fraction region: all sampled runs obey β/(1−β) ≤ pα/(1−α); a single run sits exactly on the boundary | Finite certificate |
| H1 | Σ_{p>97} p⁻² < 1/196 by telescoping Σ_{m≥49}(2m+1)⁻² (the note's 1/192 is therefore safe); the 1+2z² ≥ 1 pair inequality | Paper-proof check |
| H2 | Mean popcount and NAF weight of odd(τ(r)) over odd r ≤ 2²⁰: 1.160578 and 1.157835, below the certified majorants 1.164184413 and 1.161692607 | **Finite measurement only** |
| I | Ablation of the k=17 (ordinary) and k=15 (squarefree) thresholds | Finite certificate |
| J | Metric attribution for E₊(8): NAF budget 0.303977545 < 313/1024 = 0.305664062 < popcount budget 0.306176930 | Finite certificate |

## 2. Per-result audit

### 2.1 GF-209 — `w3-lambert-exploitation-sol.md` §§1–2, `w1-lambert-closure-sol.md`

**Signed carry conservation and guarded packets (w3 §1.1, L24–L38).** I rederived d_j = p̃_j − m̃_j + C_j − 2C_{j−1}. The strict anchor-versus-opponent tail comparison T^P > T^M forces floor digits. The cut map j = q₀ − a − 1 − h is injective in (m,h). The six failure modes (anchor miss, overshoot, left opponent spill, bad-source strip with at most H+a+1 cuts, near guarded opponent, far/right-bad loads) are exhaustive. The far-load charge via Σmin(1,x) is valid: min(1,2x) − min(1,x) ≤ min(1/2,x), so the halved increments in the layer decomposition are legitimate, and the Jensen step over mixed marks is valid because the cost is concave in U. The three-tag pair inequality 4Σ_{i<i'}x x′ + 3z ≥ 1 + 2z² holds (H1).

**Inherited sieve inputs (L36).** The CRT moment comparison is taken from Phase 36 Props 2.2/2.3 (Chernoff–Selberg upper sieve and log-band Bonferroni lower sieve). I checked only the bookkeeping:
- Upper factors need Jγ + 2y_J < 1; lower factors need Jγ + (E_band+1)/u < 1, with γ = 1/24, u = 185 and orders J ≤ 14, so Jγ ≤ 7/12 and at least 5/12 is left for the other terms. The replay asserts these at every grid (see §5).
- Void polynomials with paired integer roots have alternating falling-factorial coefficients; an initial root at 1 turns a product into a minorant. The tag count shifts which factors are upper and which are lower, and the note accounts for this. I did not find a parity error.
- For the E₊\*(8) compression: with order 6 and r = 2⁴¹ the product trim is far below 1/4 and the band width exceeds 4.

**Thresholds k ≥ 17 (ordinary E₊) and k ≥ 15 (squarefree E₊\*).** The replay reproduces f₀ ≥ 0.501125 at k=17 and f₀ ≥ 0.501771 at k=15. The margins above 1/2 are **0.001125** and **0.001771**: thin, though exact (Fractions). Ablation (check I, patched copies of the replay):

| Variant | E₊ k=17 | E₊\* k=15 |
|---|---|---|
| full | 0.501125 | 0.501771 |
| no spacing / f=3 floor / core-companion | 0.501125 | 0.501771 |
| no bad-source spacing | 0.501123 | 0.501769 |
| **no exact odd marks {1,3,5}** | **0.497773 (fails)** | 0.501771 |

This confirms the w3 L36 claim: exact odd marks are load-bearing for ordinary k=17; spacing, f=3 and the companion are **inert** at these thresholds; the squarefree k=15 case is carried by the three-tag pair bound. The refinements are valid but contribute nothing to the published thresholds.

**Clustered-source NAF compression for E₊\*(8) in bases 4 and 8 (w3 §2.2, L100–L113).** With m = 2⁴⁰ same-column sources, the overlap identity E Y² ≤ 2·m!·λᵐ(1+λ)ᵐ and the Paley–Zygmund constant check (F). The omitted count is below L = 3m/2, and the NAF of the signed sum of m units has length ≤ L + bitlength(m) + 1 and weight ≤ ⌈(L+bitlength(m)+1)/2⌉ < m. NAF minimality for finite multisets with repeated exponents is in Lean (`signedWeight_natAbs_le_card_of_signed_sum`, `nafWeight_le_card_support`), so the multiset normalization is not a gap. Boundary terms: replaced digits can reach left of the prefix, and groups straddling a cut cost O(L) each, so their density contribution vanishes. Conclusion: sound, conditional on the inherited CRT comparison.

**Length-8 NAF bound for E₊(8), ℓ ≥ 8.** The budget (raw₊ + raw₋)/3 under NAF weight is 0.303977545 < κ(8) = 313/1024 = 0.305664062; κ(7) = 0.301339 < budget, so the threshold is exactly ℓ ≥ 8. Superadditivity of S(ℓ) = ℓκ(ℓ) is rigorous: restricting any optimal two-state path on a block to a prefix and a suffix gives valid free-end paths, so cost(x) ≥ cost(x₁) + cost(x₂), and the marginals of the prefix and suffix of a uniform block are uniform. Hence κ(8..15) > budget gives all ℓ ≥ 8. **See M1: the metric that achieves this is NAF, not popcount.**

**Sharpness of the two-state block floor (L113).** The complement pairing (complementing both endpoint carry states negates every signed unit) gives sharpness under the aligned uniform block marginal alone; check A reproduces κ(2)=κ(3)=1/4 and κ(4)=9/32.

**Evidence labels.** Lean covers κ(2..4) and NAF minimality only. Lengths 5..15 are script-certified (`Finite certificate`), and superadditivity is a paper proof. The registry label `lean+paper` with its scope sentence at `GF.toml:3084` is accurate. See m1.

### 2.2 GF-210 — `w3` §§3–4

**Multi-bit occupancy for E(4)/E(8)/E(16).** Each claimed bound (0.878996330, 0.821966245, 0.805660805) lies strictly between the discrepancies of consecutive single-one periodic orbits (check D: D₄₄/D₄₅ for E(4), D₂₅/D₂₆ for E(8), D₂₂/D₂₃ for E(16)), as the registry states. Raw occupancy minus C/k gives capped zero-run mass; the run-ratio inequality (L129; check E) holds. Each certified width gives a valid inequality on the same quantity, so combining widths is sound. Superpolynomial decay for the carry-recovery claims rests on the Phase 37 raw-window and CRT inputs (§5).

**Critical E\*(2).** With g(x) = −x(x−1)², v = 2³⁰, M = 512, J = 2¹², transport constant 225 (L137): the relative error 2⁻¹⁴⁰ matches the script; the shift bookkeeping holds (a source shifted by W changes at most 2W width-v indicators; the one-source mean shift is log 2¹⁶⁰; the sum comes to about 222 ≤ 225). The Paley–Zygmund bound P(g>0) ≥ 0.028744340 reproduces (check C, with E g = 1.474239) and gap/width = 1.3385×10⁻¹¹ > 1.3×10⁻¹¹.

### 2.3 GF-210 — independent reconstruction of the §3.6 short-arc-to-discrepancy proof (w3 §4.2, L153–L155)

I rebuilt the argument without reference to the note, then compared.

**Setting.** Let x be the (irrational) value, v_i = {2ⁱx}, and let I be a circle arc of length ℓ < 1/4. Choose t₀ ∈ [0,1) with I ≡ [t₀, t₀+ℓ) (a wrapping arc across 0≡1 is represented by a single real interval that may extend beyond 1; no case split is needed). The lift of v_i into [t₀, t₀+ℓ) is unique since ℓ < 1; call it u_i, so u_i ≡ v_i mod 1.

1. **Common integer.** v_{i+1} ≡ 2v_i, so 2u_i − u_{i+1} ∈ ℤ. Since 2u_i ∈ [2t₀, 2t₀+2ℓ) and u_{i+1} ∈ [t₀, t₀+ℓ), the integer lies in (t₀ − ℓ, t₀ + 2ℓ), an interval of length 3ℓ < 3/4 < 1. It is a single integer a for all 0 ≤ i ≤ H−2.
2. **Doubling about a.** u_{i+1} − a = 2(u_i − a), so u_i − a = 2ⁱ(u₀ − a). All u_i − a have the same sign (or are all 0).
3. **Size.** For i ≤ H−2, u_{i+1} − u_i = u_i − a, so |u_i − a| < ℓ < 1/4 (the lifts lie in a half-open interval of length ℓ). At the terminal index |u_{H−1} − a| = 2|u_{H−2} − a| < 2ℓ < 1/2. This is exactly the asymmetry "≤ ℓ for i < H−1, ≤ 2ℓ for i = H−1" of the repair.
4. **Digits.** If u_i − a ≥ 0 for all i, then u_i − a ∈ [0, 1/2), so v_i = u_i − a ∈ [0, 1/2) and the leading binary digit is 0. If u_i − a < 0 for all i, then u_i − a ∈ (−1/2, 0), so v_i = 1 + (u_i − a) ∈ (1/2, 1) and the leading digit is 1. The case u_i = a gives v_i = 0 (digit 0), which cannot occur for irrational x. **So H consecutive hits in I have H equal leading digits.** The seam is handled: the only seam point is v_i = 0.
5. **Counting.** Let δ be the lower density of length-H windows whose leading-digit word is nonconstant. Each such window contains an index with 2ⁱx ∉ I, and each excluded index lies in at most H windows. So liminf of the frequency of hits outside I is ≥ δ/H, uniformly over arcs with ℓ < 1/4, hence limsup of the frequency inside I is ≤ 1 − δ/H.
6. **Discrepancy.** For ℓ < 1/4: upper excess ≤ 1 − δ/H − ℓ ≤ 1 − δ/H. For ℓ ≥ 1/4: excess ≤ 1 − ℓ ≤ 3/4 < 1 − δ/H. For the deficit side, ℓ − freq(I) = freq(I^c) − |I^c|, and the complement of an arc is an arc, so the same bound holds. With δ = 0.028744339 and H = 2v = 2³¹ the bound is 1 − 1.3385×10⁻¹¹ ≤ 1 − 13×10⁻¹².

**Stress test and sharpness.** Check B found no counterexample among 1122 chains with H ≥ 3. Check B also shows the hypothesis ℓ < 1/4 cannot be relaxed: an arc of length 1/3 around {1/3, 2/3} contains an orbit with alternating digits.

**Conclusion.** The repaired proof is complete and rigorous, and `D⁺(E*(2);2) ≤ 1 − 13×10⁻¹²` stands (Paper proof + Finite certificate for δ; asymptotic in the sense of m6). The repairs requested in Stage 0 §3.6 (wrapping arcs, fixed point, the 2ℓ terminal bound, seam convention) are all present. Remaining wording points are in m3.

### 2.4 GF-211 — `w1-cyclotomic-pointprocess-sol.md` §§I1–I2

**(TW)/(AG) discharge.** Persistent cyclotomic denominator P_n ≡ −bⁿ Σ c_m p^{−d_m} (mod 1); the weight partial sums are p, p+1, p−1; the resonant runs R_i are nested and decreasing. The completion estimate O(√(p^d) log) over O(log²N) exponent events holds. The resonant fraction curve ζ_R(t) = (|R|/(p−1) + |R ∩ [1,t)|)/t has its extremes on [1,p], and check G confirms that every sampled admissible run obeys β/(1−β) ≤ pα/(1−α), with equality exactly for a single run [1,c). So the boundary pairs are realized and the region is as stated, including irrational pairs.

**Square packets (equal dimension α = β).** The de Bruijn period bʳ·r! + 1 is coprime to the packet moduli as claimed. The construction is non-cyclotomic, consistent with BA-79.

**Weighted transfer D_N(y+z) = O((log N)^{−1/2}).** The type budget (7) and transfer (5) from GF-192 combine correctly. The scope sentence in the registry (prefix-only; moving windows need extra hypotheses) is accurate. D_N is the absolute extreme discrepancy over half-open intervals.

## 3. Findings

### Moderate

**M1. NAF-versus-popcount metric attribution is wrong; popcount does not clear the length-8 floor.**
- *Where:* `docs/registry/GF.toml:3083` (GF-209 statement: "grouped-prime odd-part popcount ≤ 1.164184414 lowers the signed unit density to ≤ 0.303977546, clearing the length-8 NAF floor 313/1024"), the same sentence at `docs/results.md:3009`, `notes/phase38/README.md:133` ("via grouped-prime odd-part popcount ≤ 1.164184414 … down from ℓ ≥ 12"), `notes/phase38/w1-lambert-closure-sol.md:83` (credits the popcount majorant; L85 then says only "NAF expansion … at k=3 the signed unit density is at most 0.303977546" without naming the metric), and `notes/phase38/w2-synthesis-literature-sonnet.md:145`.
- *Why:* The scripts compute the 0.303977546 budget from the NAF weight (`phase38_lambert_exploitation_sol.py:503` passes `wave1.naf_weight`; `phase38_lambert_closure_sol.py:257`). The popcount majorant is 1.164184414 but the NAF majorant is 1.161692607. Recomputed (check J): NAF budget 0.303977545 < 313/1024 = 0.305664062 < popcount budget 0.306176930. With popcount alone the ordinary E₊(8) threshold would be ℓ ≥ 9 (κ(9) = 0.30859 > 0.306177), not ℓ ≥ 8. The theorem is unaffected (the NAF metric is valid because m(xy) ≤ m(x)m(y) holds for NAF weight and units are signed, w1 L81); the stated cause is wrong, and a reader who rechecks with popcount will find the claim fails.
- *Repair:* Replace "odd-part popcount ≤ 1.164184414" by "odd-part NAF weight ≤ 1.161692607 (the popcount majorant 1.164184414 gives only ℓ ≥ 9)" in all five places; in `w1-lambert-closure-sol.md:83–85` state the metric explicitly at each number and give raw₊ ≤ 0.580846304, raw₋ ≤ 0.331086333 (NAF) with budget (raw₊+raw₋)/3 = 0.303977545. No change to the theorem, status, or scripts.

### Minor

**m1. Lean citation incomplete (`w3-lambert-exploitation-sol.md:18` vs `:109`).** L18 names only `SignedBorrowClosure.lean` as the Kernel-verified input, but the compression step at L109 depends on `signedWeight_natAbs_le_card_of_signed_sum` and `nafWeight_le_card_support` in `NafGeometricTransfer.lean`. *Repair:* cite both files at L18 and name the two lemmas at L109. Also state in the GF-209 scope (`GF.toml:3084`) that block floors for lengths 5–15 and the superadditivity extension to ℓ ≥ 16 are Finite certificate / Paper proof inputs, and that only κ(2..4) is kernel-verified.

**m2. NAF multiset normalization (w3 §2.2, L109).** The "usual NAF" length argument is correct but the repeated-exponent normalization is already a Lean lemma (`signedWeight_natAbs_le_card_of_signed_sum`); the paragraph reads as if it were an unproved reduction. *Repair:* replace the sentence by a citation of the lemma.

**m3. Wording in the §4.2 short-arc proof (`w3:155`).**
(a) Say explicitly why D^− follows: ℓ − freq(I) = freq(Iᶜ) − |Iᶜ| and Iᶜ is an arc, so the "circle complements" sentence should give this one-line reason. (b) Replace "the gap of the positive excess from one is already at least 1/4" by "for ℓ ≥ 1/4, freq − ℓ ≤ 1 − ℓ ≤ 3/4". (c) The lifts lie in a half-open interval, so the bounds `|u_i − a| < ℓ` and `< 2ℓ` are strict; `≤` is harmless but the strict form removes the need to treat the seam separately. (d) H ≥ 2 already suffices for step 1; "H ≥ 3" is harmless. (e) State H = 2v = 2³¹ with v = 2³⁰ so the number matches the "length-2³¹ word event" in the registry.

**m4. Order of limits is not stated in the GF-210 scope (`GF.toml:3099`).** All constants (v = 2³⁰, M = 512, J = 2¹², transport 225) are fixed before N → ∞, with log log N ≫ v² needed for the error terms to be absorbed. The bound `D⁺(E*(2);2) ≤ 1 − 13×10⁻¹²` is a statement about limsup. *Repair:* add the sentence "the bound is asymptotic (limsup) with all widths fixed before N → ∞ and says nothing about any computationally reachable N", and keep the finite digit statistics out of the evidence.

**m5. GF-211 statement reads broader than the argument (`GF.toml:3112`).** "a bounded-weight single-prime infinite cyclotomic series unconditionally discharges the Phase 37 hypotheses (TW) and (AG)" can be read as every such series. The argument covers the explicit nested single-prime family (finite fixed run lengths, p-independent exponents) used to realize the admissible pairs; the scope at `GF.toml:3113` already says "existence for arbitrary real parameters" and "computable constructions for computable parameters". *Repair:* in the statement write "the explicit nested single-prime family constructed in §I1.2" instead of "a bounded-weight single-prime infinite cyclotomic series". The attribution of abstract realizability of dimension pairs (`GF.toml:3113`, "Doty–Lutz–Nandakumar") should be rechecked against the bibliography; I did not resolve it.

**m6. Evidence lineage and margins (GF-209 scope at `GF.toml:3084`; GF-210 scope at `GF.toml:3099`).** "Independently re-derived, ablated and replayed … by R1-Sonnet and R6-Sonnet with 0 Critical findings" describes same-family reviews of a same-family builder, and this audit is also same-family. The load-bearing inequalities at k = 17 and k = 15 have margins 0.001125 and 0.001771 above 1/2. They are exact, but any error in the inherited CRT inputs (§5) of relative size ~0.2% would flip them. *Repair:* keep the existing sentence "Cross-model review is not independent human peer review" next to every mention of review count, add this audit's file as a second reference, and for Phase 39 do not build a theorem that needs a *smaller* margin without an independent re-derivation of the inherited sieve constants.

## 4. Recommendations for Phase 39 dependence

1. Safe to build on: the GF-210 short-arc lemma (it is now a clean self-contained statement), the NAF block floors κ(ℓ) for ℓ ≤ 4 (Lean), the GF-211 region identity, and the square-packet equal-dimension construction.
2. Build on with attribution to NAF (M1): ordinary E₊(8) for ℓ ≥ 8. Any statement that uses popcount at this step must restore ℓ ≥ 9.
3. Treat as conditional on inherited inputs: the k ≥ 17 and k ≥ 15 thresholds, and the E₊\*(8) compression; their margins above 1/2 are thin.
4. The ablation shows that exact odd marks (ordinary) and the three-tag pair inequality (squarefree) are the only load-bearing refinements. Phase 39 should not claim improvements from spacing, the f = 3 floor or the companion bound without new inputs.
5. Apply M1 and m1–m6 in a registry/README pass; I did not touch those files.

## 5. Inherited and not re-derived (residual risk)

- Phase 36 Props 2.2/2.3 (Chernoff–Selberg upper sieve; log-band Bonferroni lower sieve) and the Phase 37 raw-window and Gaussian CRT inputs: I checked the interface conditions (Jγ + 2y_J < 1, Jγ + (E_band + 1)/u < 1, alternating signs of void-polynomial coefficients, exponent bookkeeping) and re-ran the Phase 38 assertions, but did not re-derive the underlying CRT local-law estimates from first principles.
- The certified odd-part weight majorants 1.164184413 (popcount) and 1.161692607 (NAF) are accepted from the replay. Check H2 is a **finite measurement** (means 1.160578 and 1.157835 over odd r ≤ 2²⁰) consistent with them, not a certificate.
- Superpolynomial decay O_{p,A}(W^{−A}) in the carry-recovery claims of GF-210 and the Phase 37 transport lemma used in L137.
- GF-211 completion estimates were checked at the level of counting and denominators, not by an independent full derivation of every error term.
- The exact Phase 38 replay hashes are above; a different Python version should not change Fraction arithmetic, but I ran only Python 3.14.4 on Hail and the local interpreter.

## 6. Scope statement

No registry status, benchmark status or evidence label was changed. Finite measurements here (H2, B's random chains) are measurements only. This report is a cross-provider AI audit and is not independent human peer review.
