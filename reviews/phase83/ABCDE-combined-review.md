# Phase 83 Wave 3 · Combined A+B+C+D1+D2+E noncircularity, compatible-event and G-admission review

**Reviewed commit:** `cfbe9f702ac8f4444027c80ec04ff1b17fb3a7f3` (tree `292a340e9ac591d2e75abcf7420c17eb6929e72e`), verified with `git rev-parse HEAD` and `HEAD^{tree}` before any edit; working tree clean.
**Reviewer:** Claude Sonnet 5.5 (review sub-agent).
**Status of this document:** **Cross-model review is not independent human peer review.** Nothing below changes a registry entry, a benchmark status or an evidence label. Every "PROVED" below means "I found no gap in the paper argument as written or reconstructed", not "kernel-verified".
**Write scope:** this file only. No package README, checker or shared file was edited. No push.

Packages: A = `notes/phase83/Fields`, B = `AnalyticImages`, C = `RealClosure`, D1 = `Parameters`, D2 = `SlowWidths`, E = `Factors`. Earlier reviews: `reviews/phase83/{A,B,C,D1,D2,E}-review.md`, `reviews/phase82/ABC-combined-review.md`.

---

## 0. Verdict summary

| Question | Verdict |
| --- | --- |
| Proof DAG for A, B, C, E is acyclic | **YES.** No edge from B or C8 into A, E or C1–C7; C1–C7 do not use B; B4 uses only the regular (B1) theorem on a pre-listed predecessor. |
| A+B+C+E on one probability-one event under (S) | **YES (Paper proof).** One countable intersection, one law, one schedule, once the field F is fixed before the draw. |
| B discharges (H_B) of `RealClosure` §5.4, so C8(c) holds | **YES (Paper proof, B + C8 only).** A is not needed. C's own text still says "A+B+C" and "Conditional"; wording repair listed in §7. |
| D1 and D2 silently combined? | **NO.** They are on different schedules, (S) versus (S′), different parameter classes (F(C) uncountable-possible versus countable F) and different laws. |
| D1+D2 directly under (S′) (all-step test) | **PROVED at paper level, reviewer reconstruction only.** No builder note, no checker, no blind reconstruction. **HOLD_OUT of G.** |
| Wave 2 REVISE/blocking items resolved by the Wave 3 repairs (A `ccd028c6`; B/D1 `29616329`; C `cfbe9f70`) | **YES for every required item.** A short list of non-blocking residuals is in §7. |
| Title | **Absolutely normal rational functions of logarithm subsums** (the `Priority/README.md` recommendation; row 3 of the `docs/phase83-preprint.md` §G1 table). The field title is not recommended. |

---

## 1. Hail replay receipt (all six checkers)

Method: `git archive HEAD` of the six `notes/phase83/*` folders, streamed by `ssh -o BatchMode=yes hail` into `mktemp -d /tmp/p83_ABCDE_rev.XXXXXX` with an EXIT trap. Hail: Linux 7.0.0-43-generic, Python 3.14.4. No WSL. `~/wave3b-timing` untouched. Each checker was run as `python3 -I -B` and as `python3 -I -B -O`, and each output compared (`cmp`) with the committed `expected_output.txt`. The temporary directory was confirmed removed afterwards.

| Package | Exit (plain/-O) | `cmp` | stderr | CR bytes | Result | Output SHA-256 (prefix) | Checker SHA-256 (prefix) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A Fields | 0/0 | 0/0 | 0 bytes | 0 | 39 checks, 0 failures | `782bce2f715ad23c` | `ad23730882aa00bc` |
| B AnalyticImages | 0/0 | 0/0 | 0 bytes | 0 | controls PASS | `561f94927671fb71` | `bd88a46fca25b25b` |
| C RealClosure | 0/0 | 0/0 | 0 bytes | 0 | 52 checks, 0 failures | `0b23ab6ea0e7875a` | `895b4da125204fde` |
| D1 Parameters | 0/0 | 0/0 | 0 bytes | 0 | 128 checks, 0 failures | `f55567dc1f242cea` | `91522de7105dae44` |
| D2 SlowWidths | 0/0 | 0/0 | 0 bytes | 0 | PASS | `7f5c869d0398823c` | `0c609b779d22e597` |
| E Factors | 0/0 | 0/0 | 0 bytes | 0 | PASS | `265420dd44683522` | `63c8bdbae5a1d65e` |

The D1 checker and expected output changed in `29616329` (the "half-exponent margin" relabeling); the replay confirms the new pair (1706 bytes of output, 29 lines) is self-consistent. The D1 README §10 receipt (`checker.py` 20,355 bytes, `5346c83d…`) describes the earlier reconstruction commit `fb6cab5c` and is therefore historical, not current; it should say so (listed in §7).

These replays check finite, exact-arithmetic sanity statements and counterexample controls. They do not establish any theorem.

---

## 2. Acyclic proof DAG and noncircularity (A+B+C+E under (S))

### 2.1 Roots (external to Phase 83 Wave packages)

* **LS-29** (law; marginal normality). Odd integers m, a_m = 2/(m·3^m), ∑a_m = ℓ = ln 2; block-permutation partition into labels, W_i = ∑_{λ(m)=i} a_m; width w_r = max(1,⌊K_r/3⌋); pattern sums X = ∑ v_i W_i with attainable affine space A = ℓv_0 + V; path family 𝒫_ω.
* **LS-30.** On Ω_A(F): trdeg_F F(X) = dim V.
* **LS-31 §§1–5.** Regular-point test for countable families of globally C² functions; §6.1 records that §§2–5 use only C² bounds and countability.
* Schedule (S): K_r → ∞, K_r ≤ r/4 eventually, K_r(H_r+ln N+1) = o(N), with H_r the log net size of C_0 = C∪{0} at radius 3^{-4N}.

### 2.2 Edges

```text
LS-29 law ──► LS-30 (alg. independence) ─────────────┐
     │                                                │
     └──► LS-31 §§1–5 (global C² regular test) ──┬────┤
                                                 │    │
        B1 (reconstruction of LS-31 §§1–5,       │    │
            no analytic hypothesis)  ◄───────────┘    │
        B1 ─► B2 ─► B3 ─► B4 ─► B6/B7                 │
                          │                            │
                          ▼                            ▼
              B (analytic images)            A1, A2 (fields)   E (factorizations)
                          │                    uses LS-30(4) + LS-31(4)  uses LS-30 Thm 5.1
                          │                    + Weyl + field/dimension  + LS-31(4) + Fourier
                          ▼                    theory (no C, no B)
             C8(c) = B + C Prop 5.2
                          ▲
   C1–C7 = LS-30 + LS-31 §§1–5 on a countable C² atlas + Sylvester resultants
           (no B; no A; R_0 enters A only as a catalog definition)
```

Checks, one per assignment bullet:

1. **A does not require C.** A1/A2 use LS-30(4), LS-31(4), the Weyl criterion (Kuipers–Niederreiter, Ch. 1 §6, Thm 6.2) and elementary field/dimension theory. R_0 appears in A only in the catalog (`K_0`, `K_1`, `R_0` comparisons). PASS.
2. **B does not assume its analytic conclusions.** B1 re-derives the global C² regular test; B2 localizes a countable list by a cutoff; B3 closes a derivative dictionary under rational-direction derivatives; B4 descends at y = 0, b = 2, h = 1: the least-order predecessor has value 0 at X and nonzero tangent derivative, so every Weyl term equals 1, a contradiction. The only theorem invoked in B4 is the regular one (B1), applied to a predecessor that is listed before the draw. The descent is not circular because the regular theorem is never applied to the object being proved. PASS.
3. **C1–C7 stand unconditionally on LS-30 + LS-31 with a countable atlas and resultant elimination, with zero dependence on B.** Full-rank reduction t = X_J with X = L(X_J) F-affine; separable primitive Φ with c_D(t) ≠ 0, ∂_YΦ(t,α) ≠ 0; countable implicit-function atlas 𝒞_adm with globally C² cutoffs ψ_c; Sylvester resultant R_j = Res_Y(Φ, ∂_{T_j}Φ) ≠ 0 giving ∂_{T_j}Φ(t,α) ≠ 0. C's use of the C² family rests on LS-31 §6.1; B1 is an explicit reconstruction of exactly that, and it does not depend on C, so citing B1 instead would also leave the graph acyclic. PASS.
4. **E** lives on LS-30 Thm 5.1, LS-31(4) and Fourier/Weyl. No B, no C, no D. PASS.
5. **No back-edge.** C8(a), C8(b), C8(d) are unconditional; C8(c) is B + C Prop 5.2 and feeds nothing upstream. Nothing in A, E or C1–C7 cites B or C8. PASS.

**DAG verdict: ACYCLIC.**

### 2.3 Combined event under (S)

Fix, before the draw, a countable field F* that contains BC-01…BC-50 and ln 2, is real-closed, and is closed under exp and ln on its positive reals (F_{exp,log}, the closure in the setting of `RealClosure` §5). Fix C (the parameter set for D1 only; not needed for A+B+C+E). Under (S) intersect:

* Ω_A(F*) (LS-30; A1, A2),
* Ω_LS31(F*,·) with the countable C² family 𝒢_alg (C1–C7),
* Ω_B(𝒜(F*)) for the countable analytic atlas 𝒜 of C8,
* the E events for every a ∈ F*.

These are countably many probability-one events for the **same** LS-29 law and the **same** schedule (S); the intersection has probability one and carries A1, A2(a)(b), C1–C7, B, C8(c) and E simultaneously. Ordering of choices (F* first, then the draw) is what makes the intersection countable. E's conclusions are for all a ∈ F*, stronger than needed and harmless.

**Combined-theorem verdict: PROVED (Paper proof) under (S).**

Scope limits, all of which should appear next to any statement of the combined theorem:

* Nothing is asserted about the normality of √2, ln 2, or any member of F* or of the roster. K_0 ∩ F = ℚ and K_0 omits ℓ.
* A2(c) (joint normality ⇔ normality of the returned lattice constants γ ∈ F) includes ℓ itself (BC-09, Open) and, for F = F_c, fails by Becher–Slaman. It stays Open/conditional as stated.
* D1 and D2 are not on this event (§3).
* The dimension-zero statement of C is deterministic; the topological-closure statement (closure is ℝ) is separate.

---

## 3. B + C8(c): does B discharge (H_B)?

(H_B) of `RealClosure` §5.4 is: for the countable dictionary 𝒜 over F_{exp,log}, every α ∈ R^{exp,log} ∖ F_{exp,log} is a value f(t) of an analytic germ nonconstant on the component through X, and then f(t)+y is absolutely normal for every y ∈ C_0.

Chain:

1. **Countability, fixed before the draw.** 𝒜 is a countable list of real-analytic pairs (U,f) over rational boxes and F_{exp,log}-data. PASS (Prop 5.2).
2. **Representation.** Every α ∈ R^{exp,log} equals f(t) for some (k,U,f) ∈ 𝒜 (padding and re-boxing written out in the Wave 3 text). PASS.
3. **Nonconstancy.** If f were constant on the connected component of A∩U through X, its constant would be an F_{exp,log}-value (evaluate at a rational point), so α ∈ F_{exp,log}. Hence for α ∉ F_{exp,log}, f is nonconstant on that component. PASS (Prop 5.2(3)); B §7 gives the converse (f = c ∈ F iff f − c ≡ 0 on the component), so no accidental constants arise.
4. **Normality.** B's main theorem covers any countable list of real-analytic pairs on one event, for all d, H, columns, and y ∈ C_0, whenever f is nonconstant on that component. Derivative-closure is internal to B3, so no extra hypothesis on 𝒜 is needed. The "Interface for C" paragraph in B mentions only polynomial local branches; that is narrower than what C8(c) uses, but the main theorem is the relevant statement. PASS.
5. **Implicit roots.** Simple root ⇒ analytic by the implicit function theorem; a rational box around the point exists by continuity. PASS.

LS-30 is not needed for this normality step; it is needed only for trdeg continuum and independence of 𝒫 over F_{exp,log}. A is not needed at all.

**Verdict: B + C8(c) holds unconditionally as a Paper proof under (S).** The remaining gaps are bookkeeping and evidence level, not mathematical:

* C's text still labels C8(c) "Conditional" (line 3 and §7.2 gap 1) and says (H_B) is "discharged unconditionally once Package A+B+C are combined" (line 269). It should say **"once B is pinned"** (B + C8), with label *Paper proof*.
* Only cross-model review exists; no Lean; B's write-up is the object that must be pinned to cite.
* C8(d) (post-selected parameters, e.g. c = ℓ/z, give exp(cz) = 2) is the necessary caveat and is already stated; C8(a)(b) hold unconditionally.

---

## 4. D1, D2 and the schedule-incompatibility test

### 4.1 Non-conflation check

| | D1 | D2 |
| --- | --- | --- |
| Schedule | (S): K(H_r+ln N+1) = o(N), H_r the net entropy of C_0 | (S′): K = o(r), K(H_r+ln N+1)/(N ln K) → 0 |
| Parameters | F(C), C^k box parameters (C possibly uncountable) | countable field F, with a countable family |
| Mechanism | product nets, cost (k+1)H_r; test Φ_τ(s,x) = P̂(s,x)·g_{ρ/2}(Q̂(s,x)) | common-lower-cut pair correlation, chunk variance V_P, exponential-moment iteration over 9 progressions |
| Result | independence over F(C) | nonlinear independence under (S′) |
| Wave 2 | APPENDIX | ACCEPT; APPENDIX/NARROW |

(S) and (S′) are **incomparable** and define different laws (different widths, different concentration mechanisms). D2 explicitly excludes uncountable F(C); D1's proof never uses (S′). Neither README claims their combination. **No silent combination.** PASS.

Control: dimension zero alone is insufficient for D1, and the same holds under (S′). The compact set S_0 = {W_0(ω)} has box dimension 0 yet K·H_r(S_0)/N → ∞ and x − W_0 kills F(S_0); under (S′) the ratio K·H_r(S_0)/(N ln K) is ≳ 3 ln(K/3)/ln K → 3 ≠ 0. So the hypothesis must be the schedule relative to C, not dimension.

### 4.2 D1+D2 under (S′): step-by-step test

Hypothesis: C ⊂ ℝ^k-valued parameters with H_r the log net size of C_0 at radius 3^{-4N} and K_r(H_r+ln N+1)/(N ln K_r) → 0 (so (S′) relative to C), with fixed k. Replace the countable test f by Φ_τ(c′,·) for net points c′ in the product net N_r^k (size exp((k+1)H_r) once the extra coordinate y is included), with uniform C² bounds G, T, L, L′ in the parameter s on the box.

1. **Both observations at the net point.** Observations n and k = n+j are both evaluated at the single net point (y′, c′). The pair correlation E[Z_n \bar Z_k | F_{l_p}] is formed entirely at this point, using D2's common lower cut L = X_{l_n} for both. OK.
2. **b^j Taylor error.** D2's pair error is τ_r = 2π|h|(1+b^K)A_r with A_r = 27TB²·3^{-N}9^K/N; the b^j factor is already inside (1+b^K). T is uniform in s, so the error is unchanged. OK.
3. **Net-transfer error.** Passing from c′ to the actual point c costs b^n|Φ(s,x) − Φ(s′,x)| ≤ L√k·3^{-N}. Because b^n < 3^{3N} for every observation (including the later one k), this is incurred once per observation on the uncentered sum, giving a total ≤ 2π|h|(3^{-N} + L√k·3^{-N} + 9GB·3^{-K}). OK.
4. **Frozen slope shift.** The frozen gap at the net point stays ≥ η/2 by D1 Step 3: slope shift ≤ 2BL′√k·3^{-4N} plus 2BT‖X−R‖. This is exponentially small against N; absorbed. OK.
5. **Gate.** The good-atom gate is F_{N−1}-measurable for each (c′, v̄). The net point is deterministic, so no new dependence arises. OK.
6. **Frequency range.** ξ_j = h(1−b^j)g·(v_{i*}−c) satisfies |h|η/4 ≤ |ξ_j| ≤ 2|h|BG·b^K with G uniform in s; the lower bound is the D1 frozen gap and the upper bound is D2's. OK.
7. **Union cost.** exp((k+1)H_r + dw ln(2H+1)) replaces exp(H_r + dw ln(2H+1)). With (S′) as hypothesized, K(k+1)H_r/(N ln K) → 0 for fixed k, so the extra factor is absorbed by εN ln K/(288K); the O((N/K)K^{-1/32}) correction is dominated likewise. OK.
8. **Descent.** The minimal relation over F(C) is lifted to P̂(s,x) ∈ F[s,x] and the pathwise descent of D1 Step 5 applies unchanged; no uniformity in k, η, ρ is claimed, and the intersection over (k, η, ρ) is countable. OK.

**Verdict: PROVED at paper level** (each step either unchanged from D2 with uniform s-bounds or an additive cost absorbed by (S′)). This is a **reviewer reconstruction only**: the Phase 82 combined review §4 S8 contains only a two-line remark ("(j+1)KH_r/(N ln K) → 0 … F(C) transfers") and no written proof; there is no builder note, no checker and no blind reconstruction. By the standing rule for G, an unreconstructed reviewer proof stays **HELD_OUT**.

Obstruction status: **no obstruction found** under (S′). The statement lives on the (S′) law and **cannot be intersected** with the (S) event of A+B+C+E unless a joint envelope K ≤ min(K^{(S)}, K^{(S′)}) is imposed and the C, B, A statements are re-proved on that law. B/C under (S′) are unwritten; D2's argument appears to use only C² bounds, so the transfer is plausible but OPEN as writing.

---

## 5. Wave 3 repair confirmation

| Package | Wave 2 required items | Wave 3 repair | Status |
| --- | --- | --- | --- |
| A (`ccd028c6`) | w̄_r ≤ w_r (min(w_r, 3^r)); {−1,0,1} coefficients for 𝒳_{1,1}; "bounded interval"; `log_two_irrational` kernel-verified (`NormalityChecker.Phase83FieldReduction`); "nonempty proper S" in Cor 4; general proof of W_0 ∈ K_1∖R_0 for all d ≥ 0; A3 reconciled with Kuba, Mycielski/HJS, Becher–Slaman and the recommended title | Applied; checker replays | **RESOLVED** (residual: README line 16 still "an interval with interior", line 143 fixed) |
| B (`29616329`) | false t₁t₂ sentence | Replaced | **RESOLVED** (residual: theorem labeled "B2–B4", should read "B1–B4"; optional nits unapplied) |
| C (`cfbe9f70`) | Cor 4.2(2) REVISE; table (a); Prop 5.2(1); (H_B); resultant entries; ℝ_comp label | Cor 4.2(2) replaced by the four-part scalar/joint statement (no converse; Λ_α; rational obstruction; algebraic-irrational returns Open); "no polynomial property is used in §2"; table (a) restricted to finite-trdeg F; Prop 5.2(1) padding/re-boxing written out; (H_B) stated; R_Y(T₂Y−T₁) = T₂ and R_{T₁}(Y⁵+Y−T₁) = −1; ℝ_comp External input | **RESOLVED** (residuals in §7) |
| D1 (`29616329`) | half-margin labels (REVISE) | "possibly uncountable"; (d) joint rational-list condition; §4→§5 cross-ref; structural hypotheses §7.1/7.2; "4.599"; "at most" test counts; "half-exponent margin" in §8, checker C.2–C.4 and `expected_output.txt`; binary read for check 0.2 | **RESOLVED** (Hail replay confirms) |
| D2 | none (ACCEPT) | — | n/a |
| E | none (ACCEPT) | — | n/a |

Every blocking and REVISE item from the Wave 2 reviews of A, B, C, D1, D2, E is resolved. The remaining items are labels and wording, none of which changes a statement's truth.

---

## 6. G-Editor admission matrix and title verdict

Governing rule (G1): keep the paper focused and self-contained; a result can stay out for focus even if correct, and a new theorem that would obscure the shorter proof belongs in a separate paper.

| Item | Decision | Evidence label | Reason |
| --- | --- | --- | --- |
| Baseline LS-29–31 results | ADMIT (main) | as already registered | The paper's spine. |
| **A1** field corollary (K_0 = ℚ(𝒫_ω)) | **ADMIT (boxed corollary)** | Paper proof | Short consequence of LS-30(4)+LS-31(4)+Weyl. Generator restriction stated in the display; ℓ and the roster excluded; not the title because ambient fields with all irrationals absolutely normal already exist (Kuba Thm 3 & Cor 2; Mycielski/HJS Thm 2.13). Priority human queries remain Open. |
| **A2** K_1 = F(all bounded pattern sums); return lattice | **APPENDIX** | Paper proof (a)(b); Open (c) | Equivalence in (c) includes BC-09; Becher–Slaman gives a counterexample for F_c; the catalog K_0 ⊊ F(𝒫) ⊊ K_1 is useful but not needed for the main line. |
| **B** analytic images (z, e^z, ln, sin, √ of pattern sums) | **ADMIT (main body, statement + proof sketch)**, full B1–B4 proofs to **APPENDIX** | Paper proof | The most natural extension of "rational functions" and the title word "rational functions" is its special case; B7 (z, e^z, sin z independent) is a concrete display. |
| **C** real closure (R, R_1, R_alg) | **DEFER (separate sequel)** | Paper proof | Large resultant-atlas proof; changes the headline from "rational functions" to algebraic functions and would obscure the short proof. A one-line remark pointing to the sequel is acceptable. |
| **C8(c)** exp/ln closure | **DEFER**, together with C; never state without "B + C8, F fixed before the draw" | Paper proof (B + C8) | Needs the pinned B write-up; C8(d) post-selection caveat must travel with it. |
| **D1** F(C) under (S) | **APPENDIX (remark)** | Paper proof | Hypothesis relative to C (dimension zero is not enough; S_0 control); not uniform in k, η, ρ; matches the Wave 2 verdict. |
| **D2** nonlinear under (S′) over a countable F | **DEFER**, with the linear (S′) cost track (LS-32) | Paper proof | Different schedule and law; ACCEPT but narrow; would force a second statement on the front page. |
| **D1+D2** | **HOLD_OUT** | Reviewer reconstruction (unreplayed) | No builder note, checker or blind reconstruction; also incompatible with the (S) event of A+B+C+E (§4.2). |
| **E** classical factorizations (z, a/z), (z, a−z), (az, z) | **ADMIT (boxed example)** | Paper proof | Short; manuscript example π = W_0·(π/W_0), invalid strengthening (2z, z), rank and relation-ideal tables. The additive empirical-measure pushforward Φ_*(λ⊗μ) with Φ(u,v) = (u, v−u) is a **remark/appendix**. Controls (rational a = 1/3; a normal control; two-limit base-3 alternating block) travel with it. |

Rationale for the front-page budget: the main theorem plus A1 and E as boxed corollaries, B as the single extension, everything else in appendix or sequel. This keeps one schedule, (S), on the front page.

### Title

Recommended: ***Absolutely normal rational functions of logarithm subsums*** (`Priority/README.md`; third row of the `docs/phase83-preprint.md` §G1 table).

* The distinguishing content is the fixed odd-ln 2 series, one partition, and the post-selected unions and patterns, not the existence of an ambient field.
* The §G1 table permits the field title only if A1 clears review, the field result leads, and the generator restriction is explicit. A1 clears review, but because Kuba's Cor 2 and Mycielski/HJS Thm 2.13 already give ambient fields the field result cannot lead.
* Avoid "normal field", "field of normal numbers", and any phrasing that suggests ln 2, √2 or a roster constant is normal.
* Remaining human MathSciNet/zbMATH priority queries are open; the wording above does not depend on them.

---

## 7. Strongest objections and integration repair list

None of the following blocks admission. They should be done at integration; I have **not** edited the files.

1. **A README line 16:** "an interval with interior" should read "a bounded interval with interior" (line 143 is fixed).
2. **C README line 269:** "(H_B) is discharged unconditionally once Package A+B+C are combined" → "once Package B is pinned (B + C8)"; A is not used.
3. **C README line 3 and §7.2 gap 1:** C8(c) is still called Conditional/pending the Wave 2 review of B. After B's accepted review, relabel *Paper proof (B + C8)*.
4. **C checker E:** prints `delta=` as the minimum over B_out whereas Definition 2.2 uses B_dom; it is a labeling nit. I did not verify that the global (G,T) note for ψ was applied.
5. **B README line 56:** theorem labeled "B2–B4" should be "B1–B4". Optional nits (z ∈ [2/3, ℓ), completion clarification, empty-branch remark) are unapplied. The "Interface for C" paragraph is polynomial-only and should say that C8(c) uses the main analytic theorem.
6. **D1 README §10:** label the receipt table as the receipt for reconstruction commit `fb6cab5c`; the committed checker (91522de7…, 20,401 bytes) and output (f55567dc…, 1,706 bytes) postdate it.
7. **E optional polishes** (E-review §7: header parenthetical for C, improper-union controls, domain/image wording) were not applied; E had no required repairs.
8. **Strongest objection to the combined theorem:** the whole A+B+C+E statement is uniform only over a countable F fixed before the draw. A reader may take "every absolutely normal number in the field" as a statement about post-selected parameters. C8(d) (c = ℓ/z gives exp(cz) = 2) already shows the necessary caveat; it should appear immediately after the combined statement wherever it is quoted.
9. **Objection to D1+D2:** the result is only a reviewer reconstruction, and its schedule is incompatible with the (S) event of the rest; do not let a front-page remark imply otherwise.

Evidence labels used above follow the project's list: Paper proof, Conditional/Open as stated; no statement here is Kernel-verified except `log_two_irrational` (A, via `NormalityChecker.Phase83FieldReduction`). The finite checkers are exact-arithmetic sanity and counterexample controls, not theorems.

**Cross-model review is not independent human peer review.**
