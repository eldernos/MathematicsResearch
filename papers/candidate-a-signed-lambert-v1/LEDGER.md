# Claim-to-source ledger

This candidate covers GF-66, GF-176, GF-188, GF-191, GF-209, GF-224, GF-231, GF-252 and BA-108, BA-117, BA-118 at research commit `b4c8865`. Theorem letters refer to the [manuscript](paper.tex). The [verification receipt](VERIFICATION.md) gives the build, certificate and Lean checks; [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md) gives the release classification. [Candidate metadata](metadata.toml). All note links are pinned to the research commit by the manuscript; the paths below are the same files in this repository.

Evidence labels follow `AGENTS.md`: Kernel-verified, Lean-supported paper proof, Paper proof, Finite certificate, Conditional, External input, Open. Cross-model review is not independent human peer review; no claim below has been refereed by a human specialist.

## Theorem A — iterated one-third law (GF-176)

**Paper proof**, with the coefficient identities and the cubic minorant **Kernel-verified**. For every word `w` of length `L`, `lim_k lim_N f_w(E_+(2^k);N)` equals `(2/3)·1[w=0^L] + (1/3)·1[w=1^L]` (order of limits: `N → ∞`, then `k → ∞`). It is *not* claimed that any fixed `E_+(2^k)` has one-frequency `1/3`.

- **Prop. 2.1 (coefficients).** `c(m) = Σ_{t|m} (-1)^{t-1} = (1 − v₂(m)) τ(odd part)`; squarefree variant `2^{ω(u)}, 0, −2^{ω(u)+1}`. Kernel: `SignedLambertAsymmetry.coefficient_valuation` (L44), `coefficient_decomposition` (L52).
- **Lemma 4.1 (isolated atom forces a constant word).** Deterministic; positive isolated atom gives `0^L`, negative gives `1^L`. Paper proof; see the note below.
- **Arrival intensities `1/(2k)`, `1/(4k)`; Bonferroni; local Gaussian factorial moments.** Paper proof using Mertens estimates only (External input, classical).
- **Cubic threshold `k ≥ 78`.** Finite certificate plus kernel-verified `p3_minorant` (L102), `Q3_integral` (L117).
- Sources: [GF-176 proof notes](../../notes/phase36/w1-eplus-simple-nonnormality-gemini.md) · [squarefree variant](../../notes/phase36/w1-squarefree-signed-sol.md) · [formalization record](../../notes/phase36/formal-phase36.md) · scripts `scripts/phase36_eplus_asymmetry.py`, `scripts/phase36_squarefree_signed_sol.py`.

## Theorem B — binary thresholds `k ≥ 16` (ordinary), `k ≥ 15` (squarefree) (GF-188, GF-209, GF-224)

**Lean-supported paper proof; Finite certificate.** Signed-floor carry conservation, canonical-NAF tail range and exact two-state block floors are kernel-verified; the passage to the infinite series (arrival-set densities, Poisson–Dirichlet limit, Halász-type phase equidistribution) is a written proof. The certificates are exact rational enclosures (`k=16`: `f_0^- ≥ 0.500169014`, one-frequency in `[0.197430484, 0.499830986]`; squarefree `k=15`: `[0.203417518, 0.498229146]`).

- **Prop. 3.1 (digit identity).** `d_j = p_j − m_j + C_j − 2C_{j−1}`. Kernel: `SignedBorrowClosure.floor_sub_bounds` (L25), `signed_digit_succ` (L91), `signed_prefix_conservation` (L122).
- **Descent table (Table 2).** Stage 1 GF-176 `78/76`; stage 2 GF-188 `20/19`; stage 3 GF-209 `17/15`; stages 4–5 GF-224, GF-231 `16/15`.
- External inputs: Mertens; Billingsley's Poisson–Dirichlet limit; Halász 1968 (`ℓ ≥ 5`-type phase equidistribution).
- Sources: [GF-188 notes](../../notes/phase37/w1-signed-descent-sol-gemini.md) · [transducer](../../notes/phase37/w1-signed-transducer-sonnet.md) · [GF-209 notes](../../notes/phase38/w3-lambert-exploitation-sol.md) · [closure](../../notes/phase38/w1-lambert-closure-sol.md) · [GF-224 notes](../../notes/phase39/w1-signed-lambert-sol.md) · [GF-224 exploitation](../../notes/phase39/w3-lambert-exploitation-sol.md).

## Theorem C — radix classification (GF-66, GF-188, GF-209, GF-224, GF-231)

- **(a) `E_+(8)` not simply normal in base `2^ℓ`, `ℓ ≥ 4`; `ℓ = 4` total variation `> 0.009026563`.** Lean-supported paper proof; Finite certificate; External input Halász 1968 with Granville–Soundararajan 1999 Cor. 1 for the least-bit phase law. Sign-dependent prices `((2,1,2,1),(1,2,4,2), h=−1)`; mean `33/16` versus arithmetic cost `≤ 2.026393745`. Kernel: `JointArithmeticFrontiers.asymmetric_signed_normalization` (L41), `periodic_asymmetric_signed_normalization` (L87), `signed_suffix_borrow` (L102), `hexadecimal_block_costs` (L214), `hexadecimal_uniform_block_floor` (L221); `SignedBorrowClosure.naf_block_floors` (L343); `FrontierEscape.weighted_block_floors` (L1410), `weighted_block_floor_base32_opt` (L1422). Sources: [GF-231 signed Lambert](../../notes/phase40/w1-signed-lambert-astra.md) · [cross-track](../../notes/phase40/w3-cross-track-exploitation-astra.md).
- **(b) `E_+*(8)`, `ℓ ≥ 2`; (c) `k ≥ 4`, `ℓ ≥ 2`.** Lean-supported paper proof; Finite certificate (block floors `κ(8..15)` all exceed the `0.303977546` budget; superadditivity for `ℓ ≥ 8`); External input: the `ℓ ≥ 5` cases use the least-bit phase law (Halász 1968, Granville–Soundararajan 1999 Cor. 1).
- **(d) `E_+(8)` in base 256; `E_+(2^k)` disjunctive and nonnormal in every base `2^s`, `k ≥ 3`.** **Kernel-verified**, no external input beyond Mathlib: `Base256Lambert.normalIn_of_normalIn_pow` (L17), `erdosBorweinPlusPow_not_normalIn_two_pow` (L36), `erdosBorweinPlusPow_disjunctive_nonnormal` (L41), `erdosBorweinPlus_eight_not_simplyNormal_base256` (L559). Registry entry: GF-66.

## Theorem D — barriers (BA-108, BA-117, BA-118, GF-252)

- **(a) Symmetric cone, widths 1–4 (BA-108).** Lean-supported paper proof; Finite certificate; the best normalized margin is strictly negative in bases 2, 4, 8, 16. Source: [signed Lambert note](../../notes/phase40/w1-signed-lambert-astra.md).
- **(b) Period three (BA-117).** Paper proof; Finite certificate; best margin in `[−0.008442473, −0.008349579]`. Source: [cross-track](../../notes/phase40/w3-cross-track-exploitation-astra.md).
- **(c) All-period octal 98% obstruction (BA-118).** Paper proof; Finite certificate (the flows are checked in integers); External input Halász 1968 / Granville–Soundararajan 1999 Cor. 1 only through the least-bit phase law that supplies the phase-uniform atom density `μ_s(n)/3`. Circulation: 38 states, 77 edges, 2,000,000 digits; periods 6 and 9 minimum `7/2`. There is no Lean formalization of the Euler tour or of the 98% bound. Sources: [signed octal/binary](../../notes/phase41/w1-signed-octal-binary-astra.md) · [cross-track](../../notes/phase41/w3-cross-track-exploitation-astra.md).
- **(d) Matching saving `> 2.01×10⁻²⁸` per octal digit.** Kernel-verified credit lemma `ArithmeticSynthesis.source_disjoint_matching_bound` (L1249) and the finite summation-by-parts identities for source-displacement flux behind the endpoint-count (distance-sum) bound of the packing step, `ArithmeticSynthesis.discrete_boundary_flux` (L1196) and `source_boundary_flux` (L1214); the constant is a Finite certificate. The matching count is a Paper proof using the fixed-tag local Gaussian factorial comparison and the suffix sieve (Mertens estimates), with no Halász input of its own; Granville–Soundararajan Cor. 1 enters only through the least-bit phase law that supplies `μ_s(n)/3` in parts (a)–(c). It does not close the missing two percent.
- **Stretches `k = 1, 2`.** Paper proof; a symmetric position-weighted termwise transfer reaches no radix `2^ℓ`.
- **Companion `200/(411k)` bound (GF-252).** A *different* series: for any finite prime set `S` containing `2` and `3`, with `S_p E(Q) = E(Q^p)` and `Q = 2^k`, the second backward-difference series `∏_{p∈S}(1−S_p)² E(2^k)` with coefficient `τ(m)·1[(m,∏S)=1]` (the hypothesis `{2,3} ⊆ S` is load-bearing). Rational inequality kernel-verified: `ArithmeticSynthesis.divisor_difference_binary_bound` (L1308). Euler-product transfer: Paper proof using CRT, a uniformly integrable divisor envelope and nonnegative carrying, with no Halász or Granville–Soundararajan input ([source](../../notes/phase41/w1-signed-octal-binary-astra.md)). Decides nothing about `E_+`.

## Theorem E — proportion spectrum (GF-191)

**Paper proof; Finite certificate.** Source: [GF-191 note](../../notes/phase37/w1-pointprocess-reciprocal-sol.md) · script `scripts/phase37_pointprocess_reciprocal_sol.py`. These are iterated limits over families; no single member is proved to have positive entropy.

## Explicitly not claimed

1. No fixed `E_+(2^k)` is asserted to have one-frequency `1/3`.
2. The fixed-stretch Poisson model (predicted one-frequency `≤ 0.481163` for `1 ≤ k ≤ 77`) is **Conditional** on two unproved window hypotheses and is not used in the paper.
3. Binary `k ≤ 15` (ordinary, ceiling `0.502700256`) and `k ≤ 14` (squarefree, ceiling `0.507045813`), and `E_+(8)` in bases 2, 4, 8, are **Open**.
4. Full normality of the constants discussed is Open except as in Theorem C(d).
5. Replayed certificates are reproducibility aids, not substitutes for the kernel check.
6. Novelty is not established by any search; see the readiness file.

## Pinned external inputs

| Input | Used for | Status |
|---|---|---|
| Mertens estimates | arrival intensities, one-third law | External input (classical) |
| Halász, Acta Math. Acad. Sci. Hungar. 1968 | phase equidistribution, base-16 and `ℓ ≥ 5` | External input |
| Granville–Soundararajan 1999, Cor. 1 (arXiv:math/9911246 v1) | quantitative Halász bound for the least-bit phase law (Prop. 6.4, Thm. C(a)–(c), phase-uniform supply `μ_s(n)/3` in Thm. D(a)–(c)); **not** used for the `200/(411k)` companion bound or the matching count | External input; arXiv HTML read, journal version not checked |
| Billingsley 1972 | Poisson–Dirichlet limit | External input |
| Reitwiesner 1960 | NAF minimality | External input (also kernel-verified in the project) |
