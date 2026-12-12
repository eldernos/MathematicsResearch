# Claim-to-source ledger — Candidate A, version 2.0

This version covers GF-66, GF-176, GF-188, GF-191, GF-209, GF-224, GF-231, GF-252, **GF-274** and BA-108, BA-117, BA-118, **BA-132** at research commit `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (receipt `b25ee4f655c9362c70478028b3d3f03fd16108d6`). It supersedes the unreleased [v1.0 ledger](../candidate-a-signed-lambert-v1/LEDGER.md) (research commit `b4c8865`), which is left unchanged. Theorem letters refer to the [manuscript](paper.tex). [Verification receipt](VERIFICATION.md) · [Priority and readiness](PRIORITY_AND_READINESS.md) · [Metadata](metadata.toml).

Evidence labels follow `AGENTS.md`: Kernel-verified, Lean-supported paper proof, Paper proof, Finite certificate, Conditional, External input, Open. **Cross-provider AI review is not independent human peer review**; no claim below has been refereed by a human specialist.

## Changes from v1.0

| Item | Change | Where |
|---|---|---|
| Open-stretch ceilings | `0.502700256` → **`0.502541799`** (k = 15) and `0.507045813` → **`0.506904887`** (k = 14 squarefree); both still exceed 1/2 | Thm B(c), §6 |
| Virtual-band clamping | new lemmas (displacement; clamping preserves dyadic coins), the second kernel-verified | §6, `GF-274` |
| Coupled recoding | new Thm D(d): saving `> 9.1243×10⁻²⁶` per octal digit (and `> 1.4×10⁻²³`, `> 5×10⁻²⁰` at stretches 2, 1); 450 × the `2.01×10⁻²⁸` matching credit of v1.0 | §8.4, `GF-274` |
| Single-unit minimality | new Thm D(e) / Prop. (multi-block minimality, `BA-132`) | §8.5 |
| Bounded Fourier criterion | new Prop. in the scope section | §10, `GF-274` |
| Granville–Soundararajan gate | new provenance section with a use-by-use table; journal reference added (Canad. J. Math. 55 (2003) 1191–1230) | §11 |
| Stretches 1, 2 | restated as a short paper proof | §8 |
| Table 2 | adds stage 6 (`GF-274`: ceilings only, no threshold change) | §1 (and §5) |
| Bibliography | 11 entries as before; `GS1999` now an `@article` with the journal data | `references.bib` |
| Check script | new section 7 (`GF-274`, `BA-132` finite statements) | `checks/replay_certificates.py` |

The v1.0 theorems A–C and the descent Table 2 stages 1–5 are unchanged. The one-third law remains the principal theorem.

## Theorem A — iterated one-third law (GF-176)

**Paper proof**, with the coefficient identities and the cubic minorant **Kernel-verified**. For every word `w` of length `L`, `lim_k lim_N f_w(E_+(2^k);N)` equals `(2/3)·1[w=0^L] + (1/3)·1[w=1^L]` (order of limits: `N → ∞`, then `k → ∞`). It is *not* claimed that any fixed `E_+(2^k)` has one-frequency `1/3`.

- **Prop. 2.1 (coefficients).** `c(m) = Σ_{t|m} (-1)^{t-1} = (1 − v₂(m)) τ(odd part)`; squarefree variant `2^{ω(u)}, 0, −2^{ω(u)+1}`. Kernel: `SignedLambertAsymmetry.coefficient_valuation` (L44), `coefficient_decomposition` (L52).
- **Lemma 4.1 (isolated atom forces a constant word).** Deterministic; a positive isolated atom gives `0^L`, a negative one gives `1^L`. Paper proof.
- **Arrival intensities `1/(2k)`, `1/(4k)`; Bonferroni; local Gaussian factorial moments.** Paper proof using Mertens estimates only (External input, classical).
- **Cubic threshold `k ≥ 78`.** Finite certificate plus kernel-verified `p3_minorant` (L102), `Q3_integral` (L117).
- Sources: [GF-176 proof notes](../../notes/phase36/w1-eplus-simple-nonnormality-gemini.md) · [squarefree variant](../../notes/phase36/w1-squarefree-signed-sol.md) · [formalization record](../../notes/phase36/formal-phase36.md) · `scripts/phase36_eplus_asymmetry.py`, `scripts/phase36_squarefree_signed_sol.py`.

## Theorem B — binary thresholds (GF-188, GF-209, GF-224) and open-stretch ceilings (GF-274)

**(a), (b) `k ≥ 16` ordinary, `k ≥ 15` squarefree.** Lean-supported paper proof; Finite certificate. Signed-floor carry conservation, canonical-NAF tail range and exact two-state block floors are kernel-verified; the passage to the infinite series (arrival-set densities, Poisson–Dirichlet limit, and the selector inequalities S1, S2 of §5 fed by the Phase 37, 39, 40 and 42 notes) is a written proof; the binary thresholds need no radix phase law, hence no Halász or Granville–Soundararajan input. The manuscript now carries the Phase 36 Prop. 2.3 factorial-moment interface (Prop. `moments`), a per-stage script table (Table `scripts`) and the uniform `k ≥ 30` tail argument. Exact rational enclosures: `k=16`: `f_0^- ≥ 0.500169014`, one-frequency in `[0.197430484, 0.499830986]`; squarefree `k=15`: `[0.203417518, 0.498229146]`; for `k ≥ 30`, `f_0^- ≥ 0.525609441` (ordinary) and `0.533806333` (squarefree).

- **Prop. 3.1 (digit identity).** `d_j = p_j − m_j + C_j − 2C_{j−1}`. Kernel: `SignedBorrowClosure.floor_sub_bounds` (L25), `signed_digit_succ` (L91), `signed_prefix_conservation` (L122).
- **Descent table (Table 2).** Stage 1 GF-176 `78/76`; stage 2 GF-188 `20/19`; stage 3 GF-209 `17/15`; stages 4–5 GF-224, GF-231 `16/15`; **stage 6 GF-274 ceilings only**.
- Sources: [GF-188 notes](../../notes/phase37/w1-signed-descent-sol-gemini.md) · [transducer](../../notes/phase37/w1-signed-transducer-sonnet.md) · [GF-209 notes](../../notes/phase38/w3-lambert-exploitation-sol.md) · [closure](../../notes/phase38/w1-lambert-closure-sol.md) · [GF-224 notes](../../notes/phase39/w1-signed-lambert-sol.md) · [GF-224 exploitation](../../notes/phase39/w3-lambert-exploitation-sol.md).

**(c) Open stretches — `f_1^+(E_+(2^15)) ≤ 0.502541799`, `f_1^+(E_+^*(2^14)) ≤ 0.506904887` (NEW, GF-274).** Paper proof; Finite certificate; the clamping lemma is kernel-verified. External inputs: Mertens, Poisson–Dirichlet; **no Halász and no Granville–Soundararajan input**.

- **Displacement lemma** (`x_n(h+d) ≥ 2^{-d} x_n(h)`; hence a displaced source with offset `≤ d` keeps `≥ 2^{-d} L_n` of its load). Paper proof (elementary).
- **Clamping lemma** (`min(λ(q−j), λ(q'−j)) = 2^{j − max(q,q')}` for `j < min(q,q')`, else 0). **Kernel-verified**: `ArithmeticOptimization.mark_one_clamp_exact` (L1302), `mark_one_clamp_dyadic` (L1322).
- **Why the lemma matters (R5).** The sharper residual penalty `C_0 < 2.6070` for the squarefree companion is valid only if every retained load is a dyadic coin. The first write-up of stage 6 did not check that hypothesis; cross-provider review R5 caught the omission and the clamping lemma supplies the check.
- **Values.** The reductions relative to GF-252 are `0.000158457` and `0.000140926`. An independent recomputation by the reviewing model gave slightly smaller direct values (`0.502537394`, `0.506904886`), so the stated ceilings are valid but not tight for this method. **Neither stretch is decided.**
- Sources: [`w1-lambert-astra.md`](../../notes/phase42/w1-lambert-astra.md) · [R5 review](../../notes/phase42/r5-review-lambert-gemini.md).

## Theorem C — radix classification (GF-66, GF-188, GF-209, GF-224, GF-231)

- **(a) `E_+(8)` not simply normal in base `2^ℓ`, `ℓ ≥ 4`; `ℓ = 4` total variation `> 0.009026563`.** Lean-supported paper proof; Finite certificate; External input Halász 1968 with Granville–Soundararajan 1999 Cor. 1 for the least-bit phase law at `4 ≤ ℓ ≤ 7` only (position-weighted prices at `ℓ = 5, 6, 7` (`GF-224`), sign-dependent prices at `ℓ = 4`); for `ℓ ≥ 8` the unit-price block floors `κ(8..15)` all exceed the `0.303977546` budget and superadditivity covers larger `ℓ` (`GF-209`), with Mertens and Dirichlet only. Sign-dependent prices `((2,1,2,1),(1,2,4,2), h=−1)`; mean `33/16` versus arithmetic cost `≤ 2.026393745`. Kernel: `JointArithmeticFrontiers.asymmetric_signed_normalization` (L41), `periodic_asymmetric_signed_normalization` (L87), `signed_suffix_borrow` (L102), `hexadecimal_block_costs` (L214), `hexadecimal_uniform_block_floor` (L221); `SignedBorrowClosure.naf_block_floors` (L343); `FrontierEscape.weighted_block_floors` (L1410), `weighted_block_floor_base32_opt` (L1422). Sources: [GF-231 signed Lambert](../../notes/phase40/w1-signed-lambert-astra.md) · [cross-track](../../notes/phase40/w3-cross-track-exploitation-astra.md).
- **(b) `E_+*(8)`, `ℓ ≥ 2`; (c) `k ≥ 4`, `ℓ ≥ 2`.** Lean-supported paper proof; Finite certificate; unit prices only (constant weight 1 on all phases; for (b) at `ℓ = 2, 3` the equality `κ(2) = κ(3) = 1/4` is broken by `m = 2^40` collision compression and Reitwiesner minimality). External inputs: Mertens, Dirichlet and Reitwiesner; **no Halász or Granville–Soundararajan input**.
- **(d) `E_+(8)` in base 256; `E_+(2^k)` disjunctive and nonnormal in every base `2^s`, `k ≥ 3`.** **Kernel-verified**, no external input beyond Mathlib: `Base256Lambert.normalIn_of_normalIn_pow` (L17), `erdosBorweinPlusPow_not_normalIn_two_pow` (L36), `erdosBorweinPlusPow_disjunctive_nonnormal` (L41), `erdosBorweinPlus_eight_not_simplyNormal_base256` (L559). Registry entry: GF-66.

## Theorem D — barriers and certified savings (BA-108, BA-117, BA-118, BA-132, GF-252, GF-274)

- **(a) Symmetric cone, widths 1–4 (BA-108).** Lean-supported paper proof; Finite certificate; the best normalized margin is strictly negative in bases 2, 4, 8, 16. Source: [signed Lambert note](../../notes/phase40/w1-signed-lambert-astra.md).
- **(b) Period three (BA-117).** Paper proof; Finite certificate; best margin in `[−0.008442473, −0.008349579]`. Source: [cross-track](../../notes/phase40/w3-cross-track-exploitation-astra.md).
- **(c) All-period octal 98% obstruction (BA-118).** Paper proof; Finite certificate (the flows are checked in integers); External input: Halász 1968 / Granville–Soundararajan 1999 Cor. 1 only through the least-bit phase law that supplies the phase-uniform atom density `μ_s(n)/3`. Circulation: 38 states, 77 edges, 2,000,000 digits; periods 6 and 9 minimum `7/2`. There is no Lean formalization of the Euler tour or of the 98% bound. Sources: [signed octal/binary](../../notes/phase41/w1-signed-octal-binary-astra.md) · [cross-track](../../notes/phase41/w3-cross-track-exploitation-astra.md).
- **(d) Coupled source-disjoint recoding (NEW, GF-274): saving `> 9.1243×10⁻²⁶` per octal digit at stretch 3; `> 1.4×10⁻²³` and `> 5×10⁻²⁰` at stretches 2, 1; quaternary `> 2.622×10⁻³⁷`, `2.813×10⁻³⁴`, `3.2×10⁻²⁹` at `k = 3, 2, 1`.** Paper proof; Finite certificate (sieve exponent inequalities, the square error and the finite capacity states in exact arithmetic); the finite carry statements are kernel-verified: `ArithmeticOptimization.octal_cyclic_carry` (L1344), `quaternary_cyclic_carry` (L1349), `carry_saving_ge_modulus` (L1356). The earlier matching credit and the boundary-flux summation remain kernel-verified: `ArithmeticSynthesis.source_disjoint_matching_bound` (L1249), `discrete_boundary_flux` (L1196), `source_boundary_flux` (L1214). Inputs: Mertens estimates and the tagged Chinese-remainder comparison; **no Halász, no Granville–Soundararajan input in the saving itself** (the comparison with the published deficit `0.118194622` does use the phase law via GF-252).
  - **Scope.** The saving is positive and comes from joint positions of different sources, so the separate-source barrier (c) is not an obstruction to coupled arguments. It is about 24 orders of magnitude below the `0.118194622` price units per octal digit that base eight would need. **The result is structural, not a path to base eight, and decides nothing about base eight.** Source: [`w3-cross-track-exploitation-astra.md`](../../notes/phase42/w3-cross-track-exploitation-astra.md) with reviews [R7](../../notes/phase42/r7-review-w3-util-gemini.md) and [R8](../../notes/phase42/r8-review-lean-sonnet.md).
- **(e) Single-unit multi-block minimality (NEW, BA-132).** Lean-supported paper proof: for `B = 2^ℓ`, `ℓ ≥ 2`, and nonnegative integer prices congruent mod `B−1` to the signed bit value, every replacement of a single signed unit `±2^i`, over any number of radix blocks, has total price `≥ 2^i` (positive) or `≥ B−1−2^i` (negative). The deduction is a short congruence argument (paper proof) over the kernel-verified carry statements above. It restricts the price *vectors*, not coupled savings.
- **Stretches `k = 1, 2`.** Paper proof; a symmetric position-weighted termwise transfer reaches no radix `2^ℓ`.
- **Companion `200/(411k)` bound (GF-252).** A *different* series: for any finite prime set `S` containing `2` and `3`, with `S_p E(Q) = E(Q^p)` and `Q = 2^k`, the second backward-difference series `∏_{p∈S}(1−S_p)² E(2^k)` with coefficient `τ(m)·1[(m,∏S)=1]` has one-frequency at most `200/(411k) < 1/2`. Rational inequality kernel-verified: `ArithmeticSynthesis.divisor_difference_binary_bound` (L1308). Euler-product transfer: Paper proof (CRT, uniformly integrable divisor envelope, nonnegative carrying), with no Halász or Granville–Soundararajan input. Decides nothing about `E_+`.

## Theorem E — proportion spectrum (GF-191)

**Paper proof; Finite certificate.** Source: [GF-191 note](../../notes/phase37/w1-pointprocess-reciprocal-sol.md) · `scripts/phase37_pointprocess_reciprocal_sol.py`. These are iterated limits over families; no single member is proved to have positive entropy.

## Bounded Fourier criterion (NEW, GF-274)

**Paper proof**, no Halász or Granville–Soundararajan input. The completed word frequencies of `E_+(2^k)` (resp. squarefree) converge iff for every positive odd integer `t` the complex prefix means of `exp(2πi t U_{j,w})` have cluster-set diameter tending to 0 as `w → ∞`. It characterizes uniqueness of the phase law and does not supply it; whether the arithmetic phase law is unique at any fixed stretch is **Open**.

## Lean declaration inventory

`NormalityChecker/` at `20df915` is identical to `b4c8865` except for the new file `NormalityChecker/ArithmeticOptimization.lean` (checked with `git diff --stat b4c8865 20df915 -- NormalityChecker`); the 23 declarations cited by v1.0 are present at the line numbers above (checked by grep in this task). The five new declarations are in the table below. Axioms: `propext`, `Classical.choice`, `Quot.sound` only (Phase 42 receipt). The full-series Lean claims are Theorem C(d); every other infinite-series transfer in this paper is a paper proof.

| Declaration | Line | Statement (informal) | Used for |
|---|---|---|---|
| `ArithmeticOptimization.mark_one_clamp_exact` | 1302 | `min(λ(q−j), λ(q'−j)) = 2^{j−max(q,q')}` for `j < min(q,q')` and 0 otherwise | Thm B(c) clamping lemma |
| `ArithmeticOptimization.mark_one_clamp_dyadic` | 1322 | the clamped load of a mark-one source is 0 or `2^{-r}`, `r ≥ 1` (dyadic-coin alphabet) | Thm B(c) |
| `ArithmeticOptimization.octal_cyclic_carry` | 1344 | octal price vectors `(1,2,4)`, `(6,5,3)`: `v_{i+1} ≤ 2 v_i` cyclically | Thm D(d),(e) |
| `ArithmeticOptimization.quaternary_cyclic_carry` | 1349 | base-four price vectors `(1,2)`, `(2,1)`: the same | Thm D(d),(e) |
| `ArithmeticOptimization.carry_saving_ge_modulus` | 1356 | a strict saving between prices congruent mod `B−1` is at least `B−1` | Thm D(e) |

The v1.0 inventory (23 declarations in `SignedLambertAsymmetry`, `SignedBorrowClosure`, `JointArithmeticFrontiers`, `FrontierEscape`, `Base256Lambert`, `ArithmeticSynthesis`) is as listed above under each theorem.

## Granville–Soundararajan provenance (gate)

The only place where the results of this paper rely on Granville–Soundararajan (arXiv math/9911246; Canad. J. Math. 55 (2003), no. 6, 1191–1230; doi 10.4153/CJM-2003-047-0) is the quantitative *least-bit phase law*. The preprint has a single arXiv version, dated 12 November 1999. The publication record was confirmed on 3 December 2026. Corollary 1 of the journal version (printed p. 1193) was read in the Phase 44 cross-provider AI review: general multiplicative case, main term a bounded absolute Euler-product factor times `(M+4/7)e^{γ−M}`, error `O(T^{-1}+(log log x)/log x)`, minimum defining `M` over `|y| ≤ 2T`. The manuscript (§11) now derives the least-bit phase law from it, with divergence of the Halász distance. **This is an AI reading, not independent human review; the gate is downgraded from "journal version unread" to "no human check of the journal text".** The use-by-use classification is the manuscript's Table (§11):

| Result | Uses GS Cor. 1? |
|---|---|
| Thm A, Prop. 2.1, cubic threshold | no (Mertens only) |
| Thm B(a,b), descent; Thm B(c), Stage 6 | no (Mertens; Poisson–Dirichlet; clamping lemma) |
| Thm C(d) | no (kernel-verified, Mathlib only) |
| Thm C(a), `4 ≤ ℓ ≤ 7` | **yes** (position-weighted and sign-dependent prices) |
| Thm C(a), `ℓ ≥ 8`; (b); (c) | no: unit prices on all phases (plus `m = 2^40` compression for (b) at `ℓ = 2, 3`); Mertens, Dirichlet and Reitwiesner only |
| Thm D(a,b,c) | **yes** (phase-uniform supply `μ_s(n)/3`) |
| Thm D(d) coupled recoding | no for the saving; **yes** for its comparison with `0.118194622` |
| Thm D(e), single-unit minimality | no (congruence) |
| Bounded Fourier criterion; `200/(411k)` companion | no |
| Thm E | no (Mertens in progressions; Selberg–Delange) |

The written argument uses only the conclusion that the mean value of each of finitely many fixed multiplicative functions tends to 0, which is the qualitative content of the Halász–Delange theorem, and no uniformity over varying moduli. The classical qualitative theorem may therefore suffice, but the proof has not been rewritten with it, and **no label in the paper depends on that suggestion**.

## Explicitly not claimed

1. No fixed `E_+(2^k)` is asserted to have one-frequency `1/3`.
2. The fixed-stretch Poisson model (predicted one-frequency `≤ 0.481163` for `1 ≤ k ≤ 77`) is **Conditional** on two unproved window hypotheses and is not used in the paper.
3. Binary `k ≤ 15` (ordinary, ceiling `0.502541799`) and `k ≤ 14` (squarefree, ceiling `0.506904887`), and `E_+(8)` in bases 2, 4, 8, are **Open**. The coupled saving of Theorem D(d) does not close the missing amount.
4. Full normality of the constants discussed is Open except as in Theorem C(d).
5. Replayed certificates are reproducibility aids, not substitutes for the kernel check.
6. Novelty is not established by any search; see the readiness file.

## Pinned external inputs

| Input | Used for | Status |
|---|---|---|
| Mertens estimates | arrival intensities, one-third law, Stage 6 and coupled counting | External input (classical) |
| Halász, Acta Math. Acad. Sci. Hungar. 1968 | phase equidistribution, base-16 and `5 ≤ ℓ ≤ 7` | External input |
| Granville–Soundararajan, Canad. J. Math. 55 (2003) 1191–1230 (arXiv math/9911246 v1), Cor. 1 | quantitative least-bit phase law (Thm C(a) at `4 ≤ ℓ ≤ 7`, Thm D(a)–(c), the comparison constant in Thm D(d)); **not** used for the `200/(411k)` companion bound, the matching count, the clamped ceilings or the collective saving | External input; arXiv text and journal Cor. 1 (p. 1193) read by the Phase 44 AI review (**not human review**) |
| Billingsley 1972 | Poisson–Dirichlet limit | External input |
| Reitwiesner 1960 | NAF minimality | External input (also kernel-verified in the project) |

## Unresolved issues

- **U1 — no human review.** All proofs have been read only by language models. Phase 42 additions were reviewed by models from other providers than their authors (R5, R7, R8); this is not independent human peer review.
- **U2 — the v2.0 text** has been written and checked by the writing agent against the registry and notes, without a separate reviewer.
- **U3 — GS journal statement checked only by AI review** (Phase 44; see above). Gate G2 in the readiness file.
- **U4 — registry/ledger naming of the GS step.** The registry entries for GF-224 and GF-231 name only Halász 1968; the project note for GF-252 names Cor. 1 explicitly. The manuscript treats the quantitative form as the input wherever the phase law is used.
- **U5 — ceilings not tight.** The Stage 6 ceilings are valid but slightly weaker than the reviewer's direct recomputation; no strict descent below 1/2.
- **U6 — the large certificates** (octal circulation with 38 states and 77 edges at 2,000,000 digits; period-three margin; Stage 6 enclosures; coupled-recoding sieve certificates) were produced by project scripts in earlier phases and were **not re-run** in this task. `checks/replay_certificates.py` replays only the small finite identities and compares the quoted ceilings and savings as exact rationals.
