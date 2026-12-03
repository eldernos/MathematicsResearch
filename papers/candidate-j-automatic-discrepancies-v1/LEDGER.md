# Claim-to-source ledger — Candidate J

Manuscript: [paper.tex](paper.tex) (19 pages). Pinned source revision: **`20df915da5b16ba7548c9eaa8d7c7234adaefd30`** (Phase 42 baseline; receipt commit `b25ee4f655c9362c70478028b3d3f03fd16108d6`). Registry entries: `GF-279`, `GF-280`, `GF-32` (context for Mahler's reciprocal); barrier `BA-135`. [Verification receipt](VERIFICATION.md) · [Priority and readiness](PRIORITY_AND_READINESS.md) · [Metadata](metadata.toml).

**Cross-provider AI review is not independent human peer review.** No human specialist has read this manuscript. Every proof below is a written argument produced by one language model, audited by a second one (review R6, verdict *sound with repairs*), and re-derived and written up by a third. The R6 audit and this ledger are the same kind of evidence.

## Evidence labels

`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`, with the repository's meanings. **No claim below carries the first two labels.** `Finite certificate` means an exact rational or integer computation in [independent_check.py](independent_check.py); it is a finite measurement and never evidence for a limit. No benchmark constant changes status and no benchmark status is claimed.

## Theorem and proof dependency map

```
Lemma 2.1 (D_inf = max g - min g, atomless orbit measure) ─┐
Unique ergodicity + floor mu([u]) >= b^-(L-1), L > L0      ─┴─> Thm A (endpoint principle; GF-279)
                                                                   │
Lemma 3.1 (TM floor 1/(3·2^k))  ──────────────────────────────────┤
Lemma 3.2 (extremal TM words)   ──> Thm B two-digit law ──> D(tau_b;b) = Y_b ──> Mahler reciprocal, 3 regimes
Sect. 4 RS floor + extremal word 01001011100010·a-bar ───────────> Thm C
Sect. 4 PF floor + 2-adic maximiser at -1/3 + quartic Mahler eq. ─> Thm D (+ Z[omega] 6x6 matrix: P_2/3 simply normal)
Sect. 5 Sturmian floor + six inequalities + Christoffel spikes ───> Thm E
Sect. 6 valuation lemma ──> non-dyadic theorem (state space, commutator) ──> Thm F(a)
Sect. 6 cancellation identity ──> Thm F(b); half-limit proposition ──> Thm F(b), 1/2 along 2^(2^k) - 1
Sect. 6 eight f_1 values ──> Thm F(c);  mixed-denominator factorisation ──> Thm F(d)
Transcendence ── External input (Mahler; Dekking; Adamczewski-Bugeaud; Ferenczi-Mauduit; Buchi-Bruyere for PF)
Dim_FS = 0   ─── Paper proof: direct block bet over all length-L factors (BHV 2005 is binary; cited for comparison only)
```

## Claim table

| # | Claim (manuscript location) | Label | Source and dependencies | Scope / caveat |
|---|---|---|---|---|
| C1 | Lemma 2.1: for a Borel probability measure ν without atoms on [0,1), D(ν) = max g − min g with g(t) = ν([0,t)) − t; invariant under rotation and reflection | Paper proof | `GF-279`; R6 §1 (introductory wording repaired: *continuous* excess function, not nowhere-differentiable) | The limit of the extreme discrepancy of the orbit equals D(ν) for x in the radix image because the subshift is uniquely ergodic and ν atomless. |
| C2 | Thm A (= Thm 2.2): finite-depth extremal-endpoint principle | Paper proof | `GF-279`; R6 §1 checked the endpoint argument including ties and the last-*m* selection | Hypotheses: unique ergodicity, injective radix map π, atomless π_*μ, floor μ([u]) ≥ b^−(L−1) for all L > L0. No finite computation is part of the proof. |
| C3 | Cor. 2.3 / Remark 2.4: the floor is needed only eventually; hulls | Paper proof | Theorem A proof | — |
| C4 | Lemma 3.1: Thue–Morse cylinder floor m(L) = 1/(3·2^k) for 2^(k−1)+1 < L ≤ 2^k+1; L0 = 5 at b = 2 and L0 = 2 at b ≥ 3 | Paper proof; Finite certificate (exact desubstitution, L ≤ 33) | Dekking 1992 for the frequencies; recomputed by the exact uniform-substitution desubstitution in `independent_check.py` | L0 values are sufficient, not claimed minimal. |
| C5 | Lemma 3.2: the six lexicographic extremal words (rays) of X_TM: S(t), S(t̄), t, t̄, 0·t, 1·t̄ | Paper proof | `GF-279`; Phase 42 R6 §2 | The two-branch selection (b₁₁, a₀₀ or b₀₁, a₁₀) is Theorem 3.3 (row C6), not Lemma 3.2. |
| C6 | Thm B / Thm 3.3: D = max(1 − Δ(1 − Y_b), (Δ/b) Y_b) for the two-digit Thue–Morse constant; the extremal words are b₁₁, a₀₀ (first branch) or b₀₁, a₁₀ (second branch) | Paper proof; Finite certificate (27 digit gaps: 15 first branch, 12 second; the check for (b, Δ) = (3, 2) selects the second branch, matching Thm B's maximum) | Endpoint principle + C4 + C5; R6 §2 (reflection identity applies on [0, Δ/(b−1)]; the translation Y_b ≡ b/(b−1) − 2bτ_b repaired) | Closed form; the enclosure widths at depth 16–20 certify the extremal cylinders and the value to the stated accuracy, not the real number. |
| C7 | Cor. 3.4: D(τ_b; b) = Y_b for every b ≥ 2 | Paper proof | C6 with Δ = 1 | Y_b transcendental by Mahler (External input). |
| C8 | Cor. 3.4: Mahler's reciprocal: D(Y_2;2) = Y_2 (exact fixed point), D(Y_3;3) = (2/3) Y_3, D(Y_b;b) = 2Y_b − 1 for b ≥ 4 | Paper proof; Finite certificate (twelve-digit enclosures; branch selection for b = 3..59) | C6 with Δ = 2 and the orbit identity Y_b ≡ affine image of 2τ_b | `GF-32` is the earlier registry entry for the reciprocal (not rederived here). |
| C9 | Thm C: ρ_2 binary normal of order exactly 3; length-4 frequencies in {1/32, 3/32}; D(ρ_2;2) = (797 + ρ_2)/8192; D(ρ_b;b) = (b−2)/(b−1) + (2/b)ρ_b for b ≥ 3 | Paper proof; Finite certificate (36 cylinders at b = 2, sixteen at b = 3..7) | Floor 1/(8·2^k), L0 = 6 (b = 2) and 4 (b ≥ 3); extremal word 01001011100010·ā (prefix integer 4834), F(b₀₁₀₀₁₀) = 11/32 | Transcendence: ρ_b is 2-automatic and irrational, hence transcendental (Adamczewski–Bugeaud 2007, External input). |
| C10 | Thm D: P_2 binary normal of order exactly 2; length-3 frequencies in {1/16, 3/16}; D(P_2;2) = 15/16 + P_2 − P_2^(−1/3); D(P_b;b) = 1 + P_b/b − P_b^(−1/3) for b ≥ 3; quartic Mahler equation f(q) = q²/(1−q⁴) + q/(1−q⁸) + q⁻¹ f(q⁴) | Paper proof; Finite certificate (18 cylinders at b = 2, eight at b = 3..7; series to 2^−100) | Floor a multiple of 2^−(k+2), L0 = 5 / 3; 2-adic maximiser at α = −1/3 with b_n = 1 − p_{3n−1}; factor count 4L (Allouche 1992) used for sharpness only | Transcendence of P_2^(−1/3)-affine values: Büchi–Bruyère characterisation with Adamczewski–Bugeaud (External input). |
| C11 | Thm D: P_2/3 is binary simply normal and D(P_2/3;2) = D(P_2;2)/3 | Paper proof; Finite certificate (6 × 6 matrix over Z[ω] annihilated by the stated degree-six polynomial; R_{2m} ≡ S_m + 2⌊m/2⌋ for m ≤ 500; integer inequalities 144·7 < 32², 11² > 37) | Spectral radius √3 < 2 | Only d = 3, b = 2, P_2 is resolved; general ρ_b/d and P_b/d dichotomies are Open (item 3 of §8). |
| C12 | Thm E: D(x_{α,b};b) ≥ 1 − 1/b for every irrational α; D(Φ_b;b) = 1 − 1/b for the Fibonacci constant (L0 = 3, masses φ^−4, φ^−3, φ^−2, φ^−3) | Paper proof; Finite certificate (b = 2..6) | Six inequalities; R6 §5 repaired inequality 6 (a six-symbol bound, giving 5/32 at b = 2) and the monotone intercept coding | Three-distance frequencies (Alessandri–Berthé 1998) used for the floor. |
| C13 | Thm E: Christoffel spikes D ≥ 2^(q−1)/(2^q−1) > 1/2; values 2/3, 4/7, 16/31 for 1/2, 1/3, 2/5 | Paper proof; Finite certificate (all reduced p/q, q ≤ 14) | R6 §5: the three Christoffel values correct | Atomic limit measure of the Christoffel cycle. |
| C14 | Remark (falsified plateau, §5): the plateau {α : D = 1/2} has empty relative interior | Paper proof | R6 §5: the four other slopes in the source note (φ^−2, √2−1, 2−√2, (√5−1)/4) are only *exploratory*; the claimed plateau is falsified by density of spikes | Measure and Hausdorff dimension of the set are **Open**. Only α = φ^−1 is proved to give 1/2. |
| C15 | Valuation lemma (§6): d | D_k(b) for some k iff every prime of d is dyadic-order; d = d_F · d_nf | Paper proof | R6 §3 replaced the lifting argument by this valuation argument. |
| C16 | Thm F(a) (non-dyadic-order theorem, §6): if d_F = 1 then D(Y_b/d;b) = D(Y_b;b)/d and D(τ_b/d;b) = Y_b/d; Y_2/d and τ_2/d binary simply normal | Paper proof; Finite certificate | State space V = (Z/d)^m × {0,1} × Z/s with bijections F_0, F_1; the commutator [H, H_1](y, t, κ) = (y − 2(−1)^t·1, t, κ); power-saving mixing; exact d-fold tiling | Complete reachable orbits checked for (b, d) = (2,7), (2,13), (3,7), (5,11) (294, 1014, 294, 146410 states); 10,710 exact tiling-commutation instances; the commutator identity is exact on every state of those orbits. The general-(b, d) statement is the Paper proof. |
| C17 | Thm F(b): b^(2^k−1) Y_b/d = m Y_{b^(2^k)} with m = D_k(b)/d; D(Y_b/D_k(b);b) → 1; for b = 2, D(Y_2/D_k(2);2) > 1 − (k+2)/2^k | Paper proof; Finite certificate (b ≤ 6, k ≤ 3) | Product-cancellation identity | — |
| C18 | Half-limit proposition (§6): D(Y_2/(2^(2^k)−1);2) → 1/2 | Paper proof | R6 §3 found the source's containment Y_2/4 + 2^−M < x_min/2 *false* (x_min = Y_2/2); the proof is rewritten with D_k(2) = 2^(M−1) Y_2/Y_{2^M} and tail estimates | Only the limit is claimed. |
| C19 | Thm F(c): binary digit-one frequency of τ_2/d is 3/8, 7/16, 5/16, 3/8, 5/16, 11/32, 9/32, 25/64 for d = 3, 5, 15, 17, 51, 85, 255, 257 | Paper proof; Finite certificate (finite measurement over 2^15 digits agrees within 1/500) | Exact Fermat-order joint law | The finite measurement is not the proof. |
| C20 | Thm F(d): D(Y_b/d;b) = D(Y_b/d_F;b)/d_nf; the limit exists; inf = 0 and sup = 1 over d | Paper proof | R6 §3: existence for τ_b/d via identity (3.4) with modulus E = 2(b−1)d before dividing by 2(b−1) | The *supremum for τ_b/d* is **Open**. |
| C21 | Thm F(d): finite-state strong dimension 0 for each x/d (x in {Y_b, τ_b}); x/d ∉ K_b | Paper proof | Direct finite-state block bet for the `b`-letter alphabet (Phase 44 repair; Bourke–Hitchcock–Vinodchandran 2005, Thms 5.9–5.10 are binary and cited for comparison only); subword complexity p_{τ_2/d}(L) ≤ d·p_TM(L) (finite check L ≤ 10) | Registry barrier `BA-135`: finite-state dimension zero gives no uniform bound on the discrepancy of rational multiples. The task text referred to `BA-134`; the registry and atlas use `BA-135`, which is what this package cites. |
| C22 | Remark on X_2 (§6): Y_b has an affine relation to the orbit of 2τ_b (digit gap Δ = 2) | Paper proof | R6 §2 | Used in C8. |
| C23 | Transcendence of D_inf values for τ_b, Y_b, ρ_b and the P_b-related constants (Fibonacci values are rational and need no such input) | External input | Mahler 1929; Dekking 1977; Ferenczi–Mauduit 1997; Adamczewski–Bugeaud 2007; Büchi–Bruyère (BHMV 1994) | The manuscript does not re-prove any of these theorems. |

## Lean declaration inventory

**None.** No statement in this paper is verified by the Lean 4 kernel, and no Lean declaration is cited. A formalisation of Theorem A and the Thue–Morse two-digit law is an Open item (§8, item 5).

## References

All entries in [references.bib](references.bib) are cited. Status of the bibliographic details:

- **Located in Phase 43 (record, not publisher text):** Coons, *Degree-one Mahler functions: asymptotics, applications and speculations*, Bull. Aust. Math. Soc. (2020), pp. 399–409, arXiv:1511.07534. **Discrepancy:** the Phase 42 source note dates this work 2013; the published record found is 2020, and the volume number was not independently confirmed (the `.bib` entry says so). Coons is cited only as background on degree-one Mahler functions and no result depends on it. Adamczewski–Bugeaud, Ann. of Math. 165 (2007) 547–565 (arXiv math/0511674).
- **Dekking 1992** and **Allouche–Currie–Shallit 1998** have record URLs in the `.bib`; the page ranges and volumes of the remaining entries (Mahler 1929, Dekking 1977, Allouche 1992, Allouche–Cosnard 1983, Berstel 1994, Ferenczi–Mauduit 1997, Alessandri–Berthé 1998, Bourke–Hitchcock–Vinodchandran 2005, Bruyère–Hansel–Michaux–Villemaire 1994) are as recorded in the project note or recalled by the writing agent and **have not been checked against publisher text**. This is a pre-release gate (G2 in the readiness file).
- **Not cited because it could not be verified:** a 2011 paper by Bugeaud on the Thue–Morse–Mahler value that the source note mentions. The 2012 monograph (*Distribution Modulo One and Diophantine Approximation*, CUP) is cited instead, only as background.
- **BHV 2005 Theorems 5.9–5.10** are stated for binary sequences. Since the Phase 44 repair the manuscript no longer uses them as an input: Theorem F(d) is proved by a direct finite-state block bet over all length-`L` factors of `x/d` for the `b`-letter alphabet (`2p_{x/d}(L) < b^{sL}`). BHV is cited for comparison only.

## Unresolved issues

- **U1 — no human review.** All proofs have been read only by language models. The audit R6 is a different provider's review of the source note (not of this manuscript text).
- **U2 — the manuscript text has had no independent reviewer** other than the writing agent and its own exact check script. The R6 repairs were checked against the repaired proofs by the writing agent, not by R6.
- **U3 — external inputs.** Transcendence (Mahler, Dekking, Ferenczi–Mauduit, Adamczewski–Bugeaud, Büchi–Bruyère) is used as a black box. Finite-state dimension zero is no longer an external input: it is proved directly in the manuscript (BHV 2005 is binary and cited for comparison only).
- **U4 — the largest finite checks are on moderate states.** The commutator identity is exact on complete orbits of four (b, d) pairs, not on all pairs; the general statement is a Paper proof. The pair (2,49) was dropped because its orbit has about 4.9 million states.
- **U5 — priority.** A targeted literature check found no earlier statement; it is limited and unreviewed by a human (`PRIORITY_AND_READINESS.md`).
- **U6 — scope decision on a sequel.** The universal existence of the limit for τ_b/d is stated as a remark only; its proof is not reproduced here. A companion sequel on rational scaling is possible (`PRIORITY_AND_READINESS.md` §5).
- **U7 — build.** The PDF has no overfull boxes and five cosmetic underfull boxes; the SHA-256 is recorded in `VERIFICATION.md`. It is not claimed to be byte-for-byte reproducible beyond the stated command with a fixed `SOURCE_DATE_EPOCH`.
- **U8 — open mathematical items** (in the paper's §8): Sturmian plateau measure and dimension; sup D(τ_b/d) = 1; dichotomies for ρ_b/d and P_b/d in general; normality of X_b = 1/Y_b; Lean formalisation.
