# Phase 41 · Stage 0 · `S0-CapTwo-CrossApp-Sonnet`

Independent cap-two external-input reconstruction (§4.7), targeted Phase 40 audit (§5), and the first permanent new-tool cross-application and reverse-applicability matrix (§2.1, §2.2, §7.1).

Auditor: Claude Sonnet 5.5 (Anthropic). Worked on the assigned worktree branch `t3/phase41-captwo-crossapp-review`, whose HEAD is the Phase 41 Stage 0 commit `00f764897eaef5185b944621fa8a4efed9649efa`. Written 2026-12-02.

**Cross-provider AI review is not independent human peer review.** This note is a mathematical audit by a language model. It is neither kernel verification nor refereeing. "Re-derived" or "replayed" below means recomputed here with the stated method. Every replay is a finite measurement, not a Finite certificate. I ran no Lean build (builds belong on Hail) and changed no file except this note.

**Revision (review repairs).** This revision answers findings M-01, M-02, M-03 and m-01 of the cross-provider review `notes/phase41/reviews/r1-sonnet-tracks-sol.md` (itself a cross-model audit, not a human referee report). Changes: the Lyapunov convention and a deterministic rational enclosure of λ and dim ν (§1.3, Appendix B); a cohomology argument for the Patterson–Sullivan comparison (§1.4); the prefix-conditioning and weighted two-step statements (§1.3, §1.5); the headline Dias da Silva–Hamidoune (DdSH) dependency and the quantifier of BA-112 (§2.1); the exact BC-25/BC-26/BC-23 series and the congruence with the multiplication by p done first (§3.2, §3.6); the "one theorem away" cells of the matrix, which are downgraded where more than one lemma is missing; the arXiv-number grep and Theorem 1.7 wording; and "twelve non-controls (fourteen empty lists)". No benchmark, barrier or registry status changes.

Evidence tags used below: **[S]** primary source read; **[R]** re-derived or replayed here; **[H]** hypothesis or heuristic of mine, not a theorem and not for a registry label.

---

## 0. Verdicts

| Part | Verdict |
|---|---|
| 1. Li's theorem (`GF-126` and every dependent) | **Valid as stated.** The ambient group is `SL₂(ℝ)` with no determinant `−1` issue, because the registry's generators are the paired-digit maps (`11`, `22`), each with determinant `+1`. The stationary measure on `ℙ¹(ℝ)` is the cap-two measure, the measure is Zariski dense with a trivial exponential moment, and the quantifier order that direction-uniformity needs is the one in arXiv v2. **No evidence-label change.** `Paper proof` plus `External input` (Li) stays correct. Six documentation repairs are required (§1.7). A two-step `SL₂(ℝ)` bridge (replace `μ` by `μ∗μ`) additionally makes the same input available for **unpaired** digit sets (§1.5), which is a new observation. |
| 2. Phase 40 targeted audit | **No Critical finding.** The §4.1–§4.6 fixes are complete in the registry (`GF-229`, `GF-232`, `GF-234`, `GF-235`, `BA-105`, `results.md`, representation graph). **Stale text remains outside the registry**: `README.md:27`, `README.md:40`, `docs/principal-results.md:7`, `papers/CANDIDATES.md:67-68`, `notes/phase40/README.md:16,156`, and `BF-20` in `docs/benchmarks/arithmetic-families.toml` (§2). Independent replays of `GF-229` Theorem 4.1, `GF-236`'s 2-adic window theorem, `GF-235`'s identity, `GF-243`'s Adegoke identity and `GF-238`'s digit frequencies agree with the registry. |
| 3. Cross-application matrix | Seven mechanism records, a 50-constant matrix, a 27-family matrix, an expansion-atlas map, a barrier map and four buckets (§3). **No benchmark or barrier status changes.** The main discovery: fourteen roster rows have an empty `registry_ids` list, of which **twelve are non-controls** (the other two, `BC-47` and `BC-48`, are resolved controls); and the Dirichlet-type constants `BC-24`, `BC-25` (and `BC-23`, `BC-26` after a change of series) have explicit rational-coefficient series that the Phase 40 ray, partition and band tools could be tested on. Each such transfer needs **at least one new lemma, in several cases more than one**; none is claimed (§3.6). |

---

## 1. Part 1 — Independent reconstruction of the cap-two external input (§4.7)

### 1.1 Source identification

* **The brief's arXiv number is wrong.** `arXiv:1810.02985` is Charkani–Deajim, *Polynomial index in Dedekind rings* (I downloaded it and read its abstract). Li's paper is **`arXiv:1811.06484`**. The **registry, papers and notes that cite Li** use `1811.06484` (a `git grep` for `1810.02985` over the tree outside `notes/phase41` finds nothing; inside `notes/phase41` the string occurs only in the sibling audit `s0-captwo-audit-sol.md` and in this note, as a quotation of the coordinator brief while correcting it, never as a citation of Li). This is a statement about citation use in the tree at the branch head `07a9f99`, not that the string occurs nowhere in it.
* Jialun Li, *Fourier decay, renewal theorem and spectral gaps for random walks on split semisimple Lie groups*, Ann. Sci. Éc. Norm. Supér. (4) **55** (2022), no. 6, 1613–1686, DOI `10.24033/asens.2525`. [Journal landing page](https://smf.emath.fr/publications/decroissance-de-fourier-theoreme-de-renouvellement-et-trous-spectralsspectraux-pour) · [arXiv v2](https://arxiv.org/abs/1811.06484v2).
* **What I read [S].** arXiv v2 (27 Apr 2020; the acknowledgement thanks the referee, so it is the post-referee text), arXiv v1, and the Bordeaux author file `sl3r_final.pdf`. The journal's public sample PDF contains only the introduction through Theorem 1.1 and Remark 1.2, so **I did not read the journal's Theorem 1.5**. I treat arXiv v2 as the operative statement. A specialist should compare it with the journal text.
* **Three texts, two quantifier orders.** The three files differ in exactly the point the repository's uniformity argument needs.

| Text | Theorem 1.5 (SL₂) quantifier structure |
|---|---|
| arXiv v2 (post-referee) | "For every γ > 0 there exist ε₀, ε₁ > 0 depending on μ such that: **for ξ > 0 large enough and any pair** φ ∈ C²(X), r ∈ C^γ(X) with |φ′| ≥ ξ^{−ε₀} on supp r, ‖r‖_∞ ≤ 1 and ‖φ‖_{C²} + c_γ(r) ≤ ξ^{ε₀}, we have |∫ e^{iξφ} r dν| ≤ ξ^{−ε₁}." The threshold on ξ is chosen before the pair. |
| Bordeaux `sl3r_final.pdf` (an earlier text than v2, judging by its statements and remarks, despite its name) | "For any pair φ, r **and ξ > 0** such that …, then |∫| ≤ ξ^{−ε₁} **for all ξ large enough**." The position of "for all ξ large enough" leaves open whether the threshold depends on the pair. |
| arXiv v1 | Numbers the spectral gap as Theorem 1.5; the Fourier-decay statement is numbered differently. |

`notes/phase33/cap-two.md` (lines 14 and 46) and its `LEDGER` link the older Bordeaux file (`sl3r_final.pdf#page=4`) as "Li's uniform phase and amplitude hypotheses". Direction-uniformity needs the v2 order, which `papers/16-…/LEDGER.md` and `notes/consolidation-phase33/reviews.md` already say. The `cap-two.md` links should point to arXiv v2 (repair R1).

### 1.2 Statement and hypotheses [S]

**Theorem 1.5 (Li; SL₂ case).** Let μ be a Zariski-dense Borel probability measure on `SL₂(ℝ)` with a finite exponential moment, `X = ℙ(ℝ²)`, and ν the μ-stationary probability measure on `X`. The statement above holds, with ε₀, ε₁ depending on μ (and implicitly on γ) and with **no numerical value** for ε₀, ε₁ or for the threshold on ξ.

**Theorem 1.7** is the flag-variety generalisation for connected ℝ-split reductive groups **whose semisimple part is simply connected** (not merely semisimple). Li says the general (non-simply-connected) case, for example `PGL_{m+1}`, is covered by a **covering argument in an appendix**; I did not read that appendix. The repository's `SL₂(ℝ)` case needs only Theorem 1.5, and nothing below uses Theorem 1.7 or the appendix.

Hypotheses that matter for the repository:

| Hypothesis | Content |
|---|---|
| H1 group | `SL₂(ℝ)` (real points of a split semisimple, simply connected group). |
| H2 measure | Borel probability measure whose support generates a **Zariski-dense subgroup** of `SL₂(ℝ)`. |
| H3 moment | `∫ ‖g‖^τ dμ < ∞` for some τ > 0. Automatic for finite support. |
| H4 object | ν is the **unique** μ-stationary measure on `ℙ¹(ℝ)` (Furstenberg, from H2). |
| H5 test class | real φ ∈ C²(X), real amplitude r ∈ C^γ(X) with the growth bounds above; φ is a function on the whole circle `ℙ¹(ℝ)`. |
| Not required | any assumption on the dimension of ν, any separation or Schottky condition, any Diophantine condition on μ. Li's Remark 1.8 says the decay rate depends only on the large-deviation constants and the regularity of ν. |

### 1.3 Hypothesis-by-hypothesis check of the repository's use

The repository's measure (`notes/phase33/cap-two.md` §1) is the law of `T_{a₁} ∘ T_{a₂} ∘ ⋯` with independent fair choices of `a ∈ {1,2}`, where `T_a(t) = 1/(a + 1/(a+t))` is a **pair** of continued-fraction steps.

| Item | Check | Status |
|---|---|---|
| Matrices | `T₁(t) = (t+1)/(t+2)`, matrix `A = [[1,1],[1,2]]`; `T₂(t) = (t+2)/(2t+5)`, matrix `B = [[1,2],[2,5]]`. `det A = 2−1 = 1`, `det B = 5−4 = 1`. | **[R]** |
| Determinant −1 hazard | One continued-fraction step `t ↦ 1/(a+t)` has determinant −1 and lives in `GL₂`; the registry uses digit pairs `11`, `22`, so every generator lies in `SL₂(ℤ)`. No bridge is needed. (See §1.5 for what happens with unpaired digits.) | **[R]** no hazard |
| Invariant interval | `I = [1/3, 3/4]`. `T₁(I) = [4/7, 7/11]`, `T₂(I) = [7/17, 11/26]`; both lie in the interior of `I`. The gap is `4/7 − 11/26 = 27/182 > 0`. `min T₁′ = 16/121`, `min T₂′ = 4/169` on `I`, giving the note's `a = 4/169`. | **[R]** |
| Stationarity | The pair-coded law ν satisfies `ν = ½ Σ_a (T_a)_* ν`, which is Li's `ν = μ ∗ ν` for `μ = ½(δ_A + δ_B)` acting on `ℙ¹(ℝ)` by Möbius maps. The projective action `[x:y]`, `t = x/y` equals the Möbius action. The composition order matches the left action. | **[R]** |
| Zariski density | `A` and `B` are hyperbolic with distinct attracting fixed points `(√5−1)/2 ≈ 0.618` and `√2−1 ≈ 0.414`, and distinct repelling fixed points `−(1+√5)/2` and `−(1+√2)`. A subgroup of `SL₂(ℝ)` containing two hyperbolic elements with no common fixed point is not contained in a Borel subgroup, a torus normaliser or a finite group, so it is Zariski dense. The note's Lie-algebra argument also checks: `X = A − 3I/2 = [[−½,1],[1,½]]`, `Y = B − 3I = [[−2,2],[2,2]]`, and `[X,Y] = [[0,2],[−2,0]]` (upper right entry 2, as stated), so `span{X,Y,[X,Y]} = 𝔰𝔩₂`. | **[R]** |
| Exponential moment | Two-point support. | **[R]** |
| Frostman bound, derivative-small sets (1) | Separation `g a^{k−1}` of depth-k cylinders with mass `2^{−k}` gives `s = log 2 / log(169/4)`; the Rolle and divided-difference argument for sublevel sets of analytic `v` in a fixed finite-dimensional space is standard. | **[R]** re-read, not line-by-line re-derived |
| Direction-uniform deduction (2) | The normalised phase `(h·f − const)/L_h` is bounded in `C²` by norm equivalence on a finite-dimensional analytic space; a Lipschitz cutoff of the angular derivative at level `δ = ξ^{−a₀}` with `a₀ < ε₀` has `c₁(r) = O(ξ^{a₀}) ≤ ξ^{ε₀}` for large ξ, so Theorem 1.5 applies with γ = 1 and **ε₀, ε₁ independent of h**; the discarded mass is `O(δ^κ)` by (1). The same phases also satisfy the (C, r)-goodness conditions G1–G4 of Li's Definition 4.1 with `C = ξ^{ε₀}` (G2 needs `δ ≥ ξ^{−ε₀}`; G4 holds because the sup of the normalised derivative is of order one). | **[R]** consistent |
| Uniformity in h | This is exactly the v2 quantifier order. It is false to say "Li's theorem applied for each h separately" is enough; the repository says so itself (`cap-two.md` line 46). | **[S]** |
| Prefix conditioning | A fixed prefix `w` replaces `f` by `f ∘ T_w`, still analytic on a neighbourhood, and the suffix after the prefix is again ν-distributed (the suffix law is the same stationary measure under composition). The normalised integral over the cylinder is `∫ e^{iξφ} r d(T_w)_*ν` with the *same* ν, so **no extra factor** enters the bound on a normalised integral; a factor `1/mass` (= `2^{|w|}`) appears only if one converts a bound on the unnormalised cylinder integral into a bound on the conditional probability. | **[R]** |

**Dimension of ν: Lyapunov convention and a deterministic enclosure.** The contraction exponent of the pair walk used here is the mean negative log *derivative of one pair map*,
```text
λ = ∫ ln((t+2)(2t+5)) dν(t)      (T₁′(t) = (t+2)⁻², T₂′(t) = (2t+5)⁻²; averaging −ln T_a′ over a ∈ {1,2} gives ln(t+2) + ln(2t+5)).
```
This is **twice the top matrix-norm exponent in the conventional SL₂ normalisation** (the derivative of a Möbius map of an SL₂ matrix g at a point scales like ‖g‖⁻²), so with strong separation and bounded distortion `dim ν = ln 2 / λ`. The earlier Monte-Carlo value (`λ ≈ 2.714`, `2·10⁶` steps) is replaced by a **deterministic rational-interval enclosure [R, Finite certificate: exact `Fraction` arithmetic, Appendix B]**: the integrand is increasing on `I = [1/3, 3/4]`; the 128 depth-seven cylinders `T_w(I)`, each of ν-mass 1/128, are computed exactly; the mean of the integrand is bracketed by the average of its values at left (lower) and right (upper) endpoints. Each logarithm is enclosed through `ln x = 2 Σ_{j≥0} r^{2j+1}/(2j+1)`, `r = (x−1)/(x+1)`, summing 24 terms and bounding the remaining absolute sum by `2|r|^{49}/(49(1−r²))`; to keep `r` small the integrand is written as `4 ln 2 + ln((t+2)(2t+5)/16)` and `ln 2` is enclosed with `r = 1/3`. Result:
```text
2.7133748 < λ < 2.7133750,        0.2554557 < dim ν < 0.2554558.
```
(The computed rational enclosure is `λ ∈ (2.71337489039…, 2.71337490331…)`.) The statement `dim ν ≈ 0.255 < 1/2` therefore rests on a rigorous enclosure, **conditional on the dimension formula `dim ν = ln 2/λ`** (an External-input theorem for strongly separated conformal IFS with bounded distortion, applied to this analytic contraction system; not re-derived here).

### 1.4 The other published inputs named in the brief

| Source | What it states (as far as I verified) | Applies to the cap-two ν? | Role in the repository |
|---|---|---|---|
| Bourgain–Dyatlov, GAFA 27 (2017), [arXiv:1704.02909](https://arxiv.org/abs/1704.02909) | Polynomial Fourier decay of **Patterson–Sullivan** measures of convex cocompact Fuchsian groups, using nonlinearity and Bourgain's discretised sum-product theorem. | **No** (cohomology argument below; this replaces the earlier remark that "variable derivatives alone" decide it, which is not a proof). | Not used by `GF-126`; Li's remark cites it as the model. |

*Why ν is not a Patterson–Sullivan measure [R].* The PS measure is the Gibbs measure of the potential `−δ ln|T′|` (δ = the critical exponent, pressure normalised to 0). The fair-coin Bernoulli law ν is the Gibbs measure of a *constant* potential `−ln 2`. Two Hölder potentials define the same Gibbs measure only if they differ by a coboundary plus a constant, and then their Birkhoff sums over every periodic orbit differ by the same constant per period. Take the two fixed codes `1^∞`, `2^∞` (matrices `A`, `B`, traces 3 and 6). The pair derivative at a fixed point equals `μ⁻²` where `μ` is the expanding eigenvalue, so `−ln|T′|` takes the values `2 ln μ_A = 1.9248…` (μ_A = (3+√5)/2) and `2 ln μ_B = 3.5255…` (μ_B = 3+2√2) on the two fixed points. A coboundary relation `δ·λ₁ + P = ln 2 = δ·λ₂ + P` with δ > 0 would force `λ₁ = λ₂`, which fails. So ν is not a PS (conformal) measure for this system, and Bourgain–Dyatlov's theorem does not apply as stated. This uses only the two periodic-orbit values, not a general classification of Gibbs measures.
| Jordan–Sahlsten, Math. Ann. (2016), [arXiv:1312.3619](https://arxiv.org/abs/1312.3619) | Fourier decay of Gibbs measures of the Gauss map; per the abstract the main theorem needs Hausdorff dimension greater than ½ and a large-deviation assumption on the potential. | **Not as stated**: `dim ν ≈ 0.255`. | Related literature only. |
| Sahlsten–Stevens, Amer. J. Math. (2024), [arXiv:2009.01703](https://arxiv.org/abs/2009.01703) | Polynomial Fourier decay of non-atomic Gibbs measures for uniformly expanding maps with bounded distortion on strongly separated Cantor sets, when the map is totally non-linear. | **Plausibly yes for the scalar transform**, since ν is the Gibbs measure for a constant potential on a strongly separated analytic Cantor set. I did not check "totally non-linear" or the dimension. | An independent primary citation for the **scalar** decay `ν̂(ξ)` only. It does not by itself give the direction-uniform bound over a family of phases. |
| Baker–Banaji, Math. Ann. **392** (2025), [arXiv:2401.01241](https://arxiv.org/abs/2401.01241) | Polynomial Fourier decay for pushforwards of a general class of fractal measures under non-linear maps `F: ℝ^d → ℝ`. | Yes for each fixed analytic `F` (the repository verifies the hypotheses in `papers/16-…/LEDGER.md`). I did not check whether the constants are uniform over a family `F_h = h·f`. | `GF-94`, `GF-101`, `GF-102` (scalar). **Not** a substitute for Li in the direction-uniform step. |

The direction-uniform step is therefore the only place where Li is load-bearing, and Li's theorem is the only cited result I found whose statement is uniform over the phase class. If a reader prefers a second route, a uniform version of Baker–Banaji's or Sahlsten–Stevens' constants over `{h·f}` would give one. That is **not** established here.

### 1.5 The two-step `SL₂(ℝ)` bridge, and `GL₂`

* **Registry as written: no bridge needed** (§1.3). The risk the brief names (a single digit has determinant −1) does not arise.
* **Unpaired digits [R, a new deduction needing separate audit].** For i.i.d. digits with weights `w_a > 0`, `Σ w_a = 1`, the one-step maps `S_a(t) = 1/(a+t)` (matrix `[[0,1],[1,a]]`, determinant −1) give the law `ν₁` of `[0; a₁, a₂, …]` with `ν₁ = Σ_a w_a (S_a)_* ν₁ = Σ_{a,c} w_a w_c (S_a S_c)_* ν₁`. The second form is stationarity for the **`SL₂(ℤ)`** walk `μ₂ = Σ_{a,c} w_a w_c δ_{S_a S_c}` (the **products of the original weights**: for `S_a² = [[1,a],[a,a²+1]]` the mass is `w_a²`; the equal-weight case `w_a = ½` gives the earlier `¼`). Its support contains `S₁S₁ = A` and `S₂S₂ = B`, hence is Zariski dense (for any two distinct positive digits the traceless parts of `S_a²` have different diagonal/off-diagonal ratios, so they and their commutator span 𝔰𝔩₂), and the exponential moment is trivial. So Li's Theorem 1.5 applies to ν₁ itself for **any finite digit set with at least two elements and any positive weights** whose squares generate a non-elementary subgroup (for example `{1,…,M}`, `M ≥ 2`). For the direction-uniform argument one must still re-establish separation and a Frostman bound for the new law: the maps `S_a` are uniformly contracting on `[1/(M+1), 1]` (M the largest digit), and the images for distinct digits there are separated; for non-uniform weights replace `½` by `max_a w_a < 1` in the cylinder-mass upper bound. This supplies the **Fourier bridge only**.
* **`GL₂` and `PGL₂`.** Applying Theorem 1.7 to `GL₂` directly fails, because a subgroup of `{det = ±1}` is never Zariski dense in `GL₂`. The correct group is `PGL₂`, which Li covers through his appendix (not read in detail here). The squaring trick avoids that appendix.
* **Consequence.** The Fourier input of the cap-two theorems does not depend on the pairing `11, 22`. The pairing is used elsewhere (sharp paired shift bounds). This is **new information for Phase 41**: the Li-dependent part of `GF-126`, `GF-150`, `GF-152`, `GF-169`, `GF-179` could be re-run for unpaired or larger caps, subject to the other, non-Fourier ingredients.

### 1.6 Dependency trace

Entries below depend on Li through `GF-126`. For the three downstream entries only the named sub-claim depends on Li.

| Entry | Li-dependent claim | Route | Registry label now |
|---|---|---|---|
| `GF-126` | Quantitative joint rectangle discrepancy `o(N^{−1/2}(log 2N)^{d+3/2+ε})` in the selected cap-two field | Direction-uniform bound (2) + Erdős–Turán–Koksma; selection from `GF-101` (Baker–Banaji, scalar) | `paper`; `inputs` names Li, ETK, `GF-101` |
| `GF-150` | Higher-moment bound `O(N^{−1/2}(log N)^d √log log N)` | `GF-126`'s directional estimate | `paper` |
| `GF-152` | Direct rectangle moments `O(√((1+log log 4N)/N))` | `GF-126`'s directional estimate | `paper` |
| `GF-169` | Moving windows of length `M ≥ T^ε` | Li via `GF-101/150/152` | `paper` |
| `GF-179` | All-length moving windows `1 ≤ M ≤ T−u` | Li via `GF-126/150/152`, reverse-martingale coupling | `paper`; scope says "Li … as external input" |
| `GF-212` | **Only** the cap-two two-window `Ω(log T)` lower bound (`M ≤ T/4`); the cubic-character limitation (`BA-91`) and the `C₁(3)³` 150-column gap do not use Li | `GF-179` | `paper` |
| `GF-226` | **Only** the individual-window lower bound at `L ≤ M ≤ T^θ` (θ < ½); the threshold-13 realization, the NN-cell law and the cubic packet results (`BA-103`, `BA-104`) do not use Li | `GF-179` | `paper` |
| `GF-242` | **Only** the quarter-horizon extension `M ≤ T/4`; the reciprocal Stoneham, weighted-cube and Tao–Teräväinen parts do not use Li | `GF-126/179` | `paper` |

Not dependent despite appearing near them: `GF-94`, `GF-101`, `GF-102` (Baker–Banaji and elementary arguments; `GF-102`'s inputs name only `GF-101`), and `NormalityChecker/CapTwoJointWeyl.lean`, which takes normality as a hypothesis (the corollaries `jointUniform_of_independentModAlgebraic` and `jointUniform_monomials` quantify over `hnormal`). No `BC` roster row lists any of these entries. No `BA` entry's content depends on Li (`BA-91`, `BA-103`, `BA-104` cite `GF-212` and `GF-226` for their non-cap-two parts). `BF-20` lists `GF-169`, `GF-179`, `GF-242` in `registry_ids`, but its status comes from the all-prime series (`GF-10`, `GF-15`, `GF-25`, `GF-33`), not from Li.

Downstream documents that quote the Li-dependent results: `papers/16-computable-badly-approx-normality-v2` (Theorem D), `docs/principal-results.md`, `docs/open-problems.md`, `docs/data/tools.toml`, `papers/CANDIDATES.md` (Candidate C), `README.md` line 42, `notes/phase34/*`, `notes/phase35`, `notes/phase36`, `notes/phase38`, `notes/phase40`.

### 1.7 Verdict and exact status revisions

**Verdict: Valid as stated.** `GF-126` and its dependents keep `status = "paper"` and the label **Paper proof + External input (Li)**. Residual items that remain open and are correctly open: (a) no human specialist has reviewed Li's proof or the transcription of Theorem 1.5 into the journal text; (b) Li's ε₀, ε₁ and the large-ξ threshold are non-effective, which the registry already records as "numerical Fourier exponents … not obtained"; (c) the repository's deduction (2) is the repository's own and was re-read here, not independently re-derived line by line (§1.3).

Revisions to apply (text only; I did not edit these files):

| ID | File | Change |
|---|---|---|
| **R1** | `notes/phase33/cap-two.md` lines 14, 46; `GF-126` `inputs` | Cite "Li, Theorem 1.5, arXiv:1811.06484v2 (threshold on ξ chosen before the pair (φ, r)); journal text not independently read" and replace the `sl3r_final.pdf#page=4` links, whose quantifier order is the older, ambiguous one. |
| **R2** | `GF-242` `scope` (`GF.toml` line 3519), `docs/results.md` line 7273 (generated), `papers/CANDIDATES.md` line 67, `notes/phase40/README.md` line 156, `BF-20` `summary` | Replace the clause "noting W2-Synthesis-Sonnet's audit flag that Li's published theorem addresses stationary measures of Zariski-dense walks so GF-126's hypothesis bridge should be re-audited" by "the hypothesis bridge (SL₂ pair matrices, Zariski density, stationarity, direction-uniformity) is written in `notes/phase33/cap-two.md` §1, was checked in the Phase 33 consolidation review, and was re-checked in Phase 41 `S0-CapTwo-CrossApp-Sonnet`; human specialist review is outstanding." The Phase 40 W2 flag came from a sub-agent that read Theorem 1.5 only, not the bridge in `cap-two.md`. |
| **R3** | `BF-20` in `docs/benchmarks/arithmetic-families.toml` | `external_sources = []` is inconsistent with `docs/benchmarks/SCHEMA.md` line 218 (published theorems used inside registry proofs are named in `external_sources`). Its `registry_ids` include `GF-39` (Hochman–Shmerkin 2015), `GF-46`/`GF-54` (Weil 1948, Estermann 1961), `GF-94`/`GF-101` (Baker–Banaji 2025) and `GF-169`/`GF-179`/`GF-242` (Li 2022). Add those four named sources (Hochman–Shmerkin, Weil and Estermann, Baker–Banaji, Li) for the ingredients cited. No status changes. The cited ingredients are named, not re-verified here. |
| **R4** | `GF-126`, `GF-150`, `GF-152`, `GF-169` `scope` | State the label explicitly ("Paper proof using External input: Li 2022"), as `GF-179` and `GF-226` already do. |
| **R5** | `GF-126` scope | Add one sentence: "Li's exponents and large-frequency threshold are not numerically known; the selection does not need them." |
| **R6** | Coordinator brief | Correct `arXiv:1810.02985` to `arXiv:1811.06484`. |

---

## 2. Part 2 — Targeted Phase 40 audit (§5)

### 2.1 §4.1–§4.6 fixes: completeness

Registry (`00f7648`): `GF-229` statement and `BA-105` name/blocked mechanism/statement/graph label now say "constraints compatible with an exhibited dither-convolution law cannot exclude κ = 1/2" and add that stronger arithmetic cylinder or residue estimates are not excluded; `GF-232` separates the kernel-verified `M_N ≤ 16N²` (zero external inputs) from the Paper-proof `M_N ≤ 384 N^{3/2}` (Dias da Silva–Hamidoune 1994 as External input; four-node case runs on positive local pairs) and lists the right `inputs`; `GF-234` restricts the `φ(d)` rank statement to same-prime, same-order ray families; `GF-235` states "improving the Phase 39 construction through argument contraction and coordinated truncation schedules … on the stated bounded search domain" with positivity, no asserted global optimality, and no claim that growing order lowers denominator cost. `docs/results.md` and `notes/phase38/representation-graph.json` match. `python3 scripts/portal.py check` passes at this commit ("424 registered results … verified").

**Stale text that survives outside the registry (needs repair):**

| ID | Location | Stale claim | Proposed text |
|---|---|---|---|
| **A-1 (Moderate)** | `README.md:27` | "the kernel-supported Dither Barrier (`BA-105`) proves no moment/marginal/cylinder dual alone can separate the carry mean κ from 1/2" | "the Dither Barrier (`BA-105`; kernel-supported for finite residue translation and the carry-mean identity) shows that any constraint family satisfied by an exhibited dither-convolution law cannot exclude κ = 1/2; stronger arithmetic cylinder or residue estimates are not excluded" |
| **A-2 (Moderate)** | `papers/CANDIDATES.md:68`; `notes/phase40/README.md:16` | "moment/marginal/cylinder duals cannot separate κ from 1/2" and "no moment, marginal, or cylinder dual alone can separate κ from 1/2 in either direction" | same replacement; for the dated `notes/phase40/README.md` add a bracketed correction instead of rewriting history |
| **A-3 (Moderate)** | `README.md:40`; `docs/principal-results.md:7` | README: "… with zero external inputs, and cross-stage reservoir coupling pushes this to subquadratic `M_N ≤ 384 N^{3/2}`" (no external-input label). principal-results: "`GF-232` eliminates the external DGMŠ dependency" | README: "… and, using Dias da Silva–Hamidoune (1994) as an external input in a paper proof, subquadratic `M_N ≤ 384 N^{3/2}`". principal-results: "`GF-232` replaces `GF-221`'s DeVos–Goddyn–Mohar–Šámal input by Dias da Silva–Hamidoune for the subquadratic bound and needs no external input for the quadratic bound". **The DGMŠ dependency really is absent from `GF-232`** (its `inputs` name Dias da Silva–Hamidoune only for the subquadratic bound), so "eliminates the DGMŠ dependency" is accurate; the *headline* must name the **new restricted-sumset dependency (Dias da Silva–Hamidoune 1994, with Cauchy–Davenport for the elementary part)** next to it, so that no reader takes `M_N ≤ 384 N^{3/2}` as external-input-free. |
| **A-4 (Minor)** | `BF-20` | see R2, R3 | — |
| **A-5 (Minor)** | `GF-236` statement | The 2-adic criterion is stated as "p ∤ m* or min(ℓ,r) < 2^⌊log₂ max(ℓ,r)⌋"; the proof note (`w1-joint-log-rays-sonnet.md` F40-2) also has the case `max(ℓ,r) = 0`, where the logarithm is undefined | Add "or max(ℓ,r) = 0" (the case occurs only when the retained set would be empty, which the theorem excludes, so this is a statement-hygiene point) |
| **A-7 (Moderate)** | `BA-112` (name, blocked mechanism, statement) and every citation of it in §3 below | `BA-112` is worded as a general obstruction ("natural classical tails admit no reset"). What Phase 40 proves (`notes/phase40/w1-packets-information-sonnet.md`, block and delay proofs, Thm 4.1–4.3) is a statement about **doubling blocks** of the natural tails: for a block `(K, K′]` with `K′ ≥ 2K`, Bertrand's postulate gives an odd prime `q` in `(K′/2, K′]` that divides exactly one term of the block, so that block carries a pole at `q` and is not a reset. The Bertrand deduction needs `K′ ≥ 2K` (or the unique pole as an explicit hypothesis); for non-doubling blocks it fails (e.g. the single term `n = 8` of `ln 2`, `1/(8·2⁸)`, is dyadic). | State the quantifier: "no **doubling** block `(K, K′]`, `K′ ≥ 2K`, of the natural tail series of `ln 2`, `ln 3`, `arctan ½`, `Li₃(½)` is a reset; for BBP rows the analogous statement needs a unique-slot prime (a prime `q ≡ 1 mod 4` in `[8K+9, 16K+5]`)". Do **not** cite `BA-112` as a general obstruction for BBP, negative-radix or character-twisted series, nor for non-consecutive or single-term packets. This note's matrix cells that previously read **X** because of `BA-112` are changed to **–** (§3.2). |
| **A-6 (Minor, observation)** | `GF-238` | No `BA` entry is linked to `GF-238` (the barrier map in §3.4 gives `A` an empty row) | Consider a barrier for the scope of residue automata: the method needs sparse quadratic-exponent support; `BA-12`, `BA-13`, `BA-45`, `BA-114`, `BA-115` already cover the dense cases individually |

### 2.2 Independent replays [R]

All replays are finite measurements. Code is in the Appendix.

| Target | Replay | Result |
|---|---|---|
| `GF-229` Theorem 4.1 (dither) | Re-derived by hand: with `T_j = Σ_{i≥1} 2^{−i} A_{j+i}`, `T_{j−1} = (A_j + T_j)/2`; `T = U + T^Y` with `U` uniform and independent of `T^Y`, so `{T_j}` is uniform, `c_j = ⌊T_j⌋`, the digits are the binary digits of `{T_j}`, `E T = E A = 1`, so `κ = E c = 1 − ½ = ½`. | Agrees. The repaired scope (barrier for constraint families compatible with an exhibited dither law) is exactly what the proof gives. |
| `GF-235` identity | Exact `Fraction` evaluation of `(1−23/2048)^{−41}(1+29/4096)^{24}(1−49/16384)^{−12}(1+37/32768)^{22}`. | `= 2` exactly. The four first moments `943/2048, 87/512, 147/4096, 407/16384` are all positive, as the Lean `four_node_first_moments` states. |
| `GF-236` 2-adic window theorem | Brute force over `p ∈ {3,5,7,11,13}`, `0 ≤ K < K′ ≤ 260` (169,432 blocks): direct test "2 is the unique maximiser of `v₂` on the retained set" versus the stated formula. | 0 mismatches; 3,510 blocks have no witness at 2, matching the note. |
| `GF-236` block theorem (any prime `q ≠ p`) | `p ∈ {3,5,7,11}`, `0 ≤ K < 400`, lengths `L ≤ 120` (191,694 blocks): existence of a prime `q ≠ p` with a unique maximum of `v_q` on `(K, K+L] ∖ pℤ`. | 0 failures. This is evidence for the finite-remainder regime of Astra's proof, not a re-derivation of the Dusart regime; `R3-Sonnet` accepted that proof. |
| `GF-243` Adegoke row | `Re Li₂(i/2)`, `Re Li₂((−1+i)/2)`, `Re Li₂((1+i)/4)` by series: `(144/5)a − (144/5)b − (48/5)c`. | `9.869604401089354` versus `π² = 9.869604401089358`. The original Wave I coefficients `72/25, 72/25, 24/25` give `0.98696…`, confirming the Phase 40 W2 finding and the repair. |
| `GF-238` digit frequencies | 300,000 exact bits of the fractional parts of `D(E³)(1/2)/d` (value negative; both sign conventions): `d = 7`: one-frequency 0.5006 / 0.4994, two-bit `(0.215, 0.284, 0.284, 0.217)` versus the claimed `(3,4,4,3)/14 = (0.214, 0.286, 0.286, 0.214)`; `0001`: 0.0045 (200,000 bits gave 0.0053 in the W2 audit, consistent with `N^{−1/2}` decay toward the claimed limit 0). `d = 5`: 0.5238 / 0.4762 versus `21/40 = 0.525` and `19/40`. `d = 9`: 0.5777 versus `7/12 = 0.5833`. | Consistent with the registry. The convergence is slow, so this is a measurement, not a proof. |
| `GF-231` constants | `18053127520463640709457 / (2·10²⁴) = 0.00902656376…`, which exceeds `0.009026563`; `(33/16 − 2.026393745)/4 = 0.0090265638`. | Consistent. I did not replay the Lean block costs. |
| `GF-240` threshold | `K_*(2,3) = 13` from `B(B−1)+1` with `B = 2² = 4`; other values `K_*(2,5) = 241`, `K_*(3,2) = 10`, `K_*(3,7) = 530713`. | Formula reproduces the registry's recovered value 13. |
| `GF-241` | `285/10³² = 2.85·10^{−30}`. | Consistent with the title. |
| Lean receipts | All 31 `lean = […]` names of `GF-229…236` exist as declarations in `NormalityChecker/JointArithmeticFrontiers.lean`; the file has 42 public theorems (README says 42) and no `sorry` or `axiom` (the single `sorry` token is inside a comment). | Names and counts agree. **I did not rebuild Lean.** |

### 2.3 Not re-derived (explicitly)

Omitted-prime boundary-flux transport and the numerical constants of `GF-228` (`0.998422979`, width 297,500, `g < 1,400`); the `GF-230` carry floors; the asymmetric block costs (the Lean theorems exist, I did not replay the dynamic programme); the subquadratic `384 N^{3/2}` construction and the Mersenne bound (`GF-232`); `GF-233` entropy-dimension bounds; `GF-240` dense threshold proofs; Astra's Dusart regime for `GF-236`; Li's own proof; all Halász, Tao–Teräväinen, Mertens, Dusart and Dias da Silva–Hamidoune inputs.

---

## 3. Part 3 — New-tool cross-application and reverse-applicability matrix (§2.1, §2.2, §7.1)

**Scope of every entry below.** An application means a statement of the same *type* the mechanism produces: a structural, finite or discrepancy statement. **None of it changes a `BC` or `BF` status** (benchmark statuses move only through a registered result or a named published theorem). Digit statements for open constants stay out of reach unless a record says otherwise. Cells use these codes:

* **I** immediate: the mechanism's hypotheses hold for data already in the repository, and the application is a re-run or sweep;
* **O** one theorem away: exactly one named lemma is missing;
* **X** incompatible: a named obstruction, registered or classical, blocks it;
* **N** new target not previously considered;
* **●** already realised in Phase 40 or earlier;
* **–** no application found (neither an application nor a proved obstruction);
* **O\*** one theorem away *for the structural step only*; a digit conclusion stays blocked by the cited barrier;
* **M** multi-lemma route: **two or more** named lemmas are missing (or the series first needs a transformation). The cell lists a *hypothesis chain*, not a claim; `M` is weaker than `O`.

### 3.1 Mechanism records

| Code | Mechanism (source) | Hypotheses | Output and label | Obstructions already registered |
|---|---|---|---|---|
| **P** | Asymmetric signed-digit pricing (`GF-231`; Lean `periodic_asymmetric_signed_normalization`, `hexadecimal_uniform_block_floor`) | A signed series with integer ±coefficients on digit columns; a certified arithmetic lower bound on a price functional from sign-split mass (Halász, Dirichlet, Mertens); periodic prices with telescoping borrow potential; a gap between the certified arithmetic cost and the uniform mean cost (`33/16` against `≤ 2.026393745` for `E₊(8)`) | Unconditional simple nonnormality of `E₊(8)` in base 16 and hence `2^ℓ`, ℓ ≥ 4. `Lean-supported paper proof`. | `BA-95`, `BA-108` (symmetric prices), `BA-117` (period-3 base 8); stretch-1/2 termwise obstruction for arbitrary period |
| **F** | Omitted-prime boundary-flux transport (`GF-228`, `GF-229`) | Column arrivals `A_j = #{m : m − ω(m) = j}` from a multiplicative weight with Mertens-controllable omitted prime sets; zero-run carry recovery | `D⁺(E*(2);2) ≤ 0.998422979`, recovery width 297,500. `Paper proof` + `Finite certificate`. | `BA-93`, `BA-94`, `BA-105` (dither: κ vs ½), `BA-106` (single-input arc ceiling) |
| **R** | Elementary and Dias da Silva–Hamidoune cross-ray partitions (`GF-232`; Lean `quadratic_dyadic_partition` and four helpers) | `Σ c_n b^{−n}` with positive coefficients indexed by `n`; prime-power helper bank plus restricted sumsets in `ℤ/p`; positive local pairs for alternating series | `M_N ≤ 16N²` (kernel, zero external) and `M_N ≤ 384 N^{3/2}` (paper, Dias da Silva–Hamidoune). **No digit statement.** | `BA-109` (Mersenne ray-only quadratic deadline), `BA-81`, `BA-82` |
| **B** | Per-node multicutoff prime-band law (`GF-235`; Lean `fermat_prime_band_multicutoff`, `four_node_log_identity`) | A finite identity `Σ a_i ln(1+x_i)` with rational `x_i`; good primes `p` with `max M_i < p²`: `p S_N ≡ Σ a_i ℓ_{⌊M_i/p⌋}(x_i) (mod p)` | Good-prime band rate `< 5/32` nats/bit, depth `< 3/4`, height 41 for `ln 2`. **Structural, no normality.** | `BA-96` (rate–height), `BA-97`, `BA-110` (zero depth forces rate ≥ ½) |
| **T** | Natural cyclotomic Teichmüller resets (`GF-233`, `GF-236`) | Packet series with `Φ_d | P_u` in `CR-01`; natural packets with bounded denominators | `Dim_FS ≤ p(u − c_min)/((p−1)u) < 1` on `CR-07` sub-sums; consecutive-block normality (`GF-236`). `Lean-supported paper proof`. | `BA-111`; `BA-112` (**doubling blocks only**, `K′ ≥ 2K`, of the natural tails; see A-7); `BA-86` |
| **A** | Exact Euler/theta residue automata (`GF-238`) | Sparse quadratic-exponent `q`-series `Y(1/b)` with polynomial coefficients; rational scaling by `d` coprime to `b` | Exact word frequencies of `{D(E)(1/b)/d}`, `{D(E³)(1/b)/d}`, `θ₃(1/b)²/8`; binary `7^a` simply normal yet order-2 nonnormal. `Paper proof`. | **None linked**; see A-6. Dense cases: `BA-12`, `BA-13`, `BA-45`, `BA-114`, `BA-115` |
| **L** | Arbitrary finite-prime log-phase subgroup law (`GF-240`; `SmoothOrbit.lean` `fixed_support_orbit_estimate`) | Weights on `N^{o(1)}` distinct `p`-free multiples per prime; finite off-radix prime set; no rational independence of `1/log p_i` | Fixed-word law on the actual log-phase subgroup; dense threshold `K_*(b,p)`. `Lean-supported paper proof` (sparse law). | `BA-101`, `BA-103`, `BA-104` (dense seed alphabets are interval-universal), `BA-79` |

### 3.2 Matrix over `BC-01…BC-50`

Rows give the codes for the mechanisms `P F R B T A L`. Unlisted combinations are `–`.

| Constants | P | F | R | B | T | A | L | Reason and gate |
|---|---|---|---|---|---|---|---|---|
| `BC-01, 02, 03` (√2, √3, √5) | X | – | – | O\* | – | – | – | P: `BA-21`, `BA-38` (signed-digit squaring neutralisation). B: square roots of rationals have central-binomial and Catalan series (`EA-10`, `EA-11`, `EA-12`, `EA-32`); a Lucas/Kummer band law would be a structural statement only (`BA-11`, `BA-36` block digits). |
| `BC-04` (φ) | X | – | – | O\* | – | – | – | As above through `√5`. **N**: sign-weighted Zeckendorf/Ostrowski pricing (§3.5, T8). |
| `BC-05, 06, 07` (∛2, ρ, √2+√3) | – | – | – | – | – | – | – | No integer-column or hypergeometric hook found. |
| `BC-08` (π) | – | – | M | M | – | – | – | R: BBP rows are positive but have several denominators `8k+j` (multi-denominator helper bank needed) **and** a unique-slot condition (for doubling blocks a prime `q ≡ 1 mod 4` in `[8K+9, 16K+5]` gives a simple pole, so the helper theorem must treat non-doubling or multi-row groupings). B: Machin-type arctan nodes (`EA-44`) need the `ℚ(i)` congruence; first-order hexadecimal forms retain ≥ 2 odd classes (`BA-88`). T: only doubling blocks are excluded (`BA-112`, A-7); no obstruction is claimed for other packet structures. |
| `BC-09` (ln 2) | – | – | ● | ● | ● (sub-sums) | – | O | `GF-232`, `GF-235`, `GF-233`/`GF-236`; no digit statement for ln 2. L: multi-prime `CR-07` sub-blocks. `BA-109`, `BA-110` stand; `BA-112` excludes only doubling blocks (A-7). |
| `BC-10` (ln 3) | – | – | O | I | – | – | – | `ln 3 = Σ_{k odd} 2^{1−k}/k` (checked to 15 digits **[R]**) is a positive dyadic series with odd indices: R needs the odd-index helper bank. B: the Lean theorem `fermat_prime_band_multicutoff` is stated for arbitrary `p`-integral rational coefficients `a_i` and nodes `x_i`, so it covers dyadic nodes for ln 3 verbatim; `GF-243` already has moment-cancelling identities for ln 3; the `multicutoff` action of `GF-244` is ready, the schedule is not computed here. |
| `BC-11` (ln 10) | – | – | O | I | – | – | – | `ln 10 = 3 ln 2 + ln(5/4)`: R needs the paired alternating step of `GF-232`'s four-node case; B as for ln 3. |
| `BC-12` (π²) | – | – | – | ● (two bands, `GF-243`) | – | – | – | `BA-116` (scale obstruction for ten heads). `BC-12` has an **empty `registry_ids`** list although `GF-243` treats π² (cross-reference to add, no status change). Next: per-row cutoffs on the repaired Adegoke rows. R and T: no application found (`BA-112` does not apply to these rows). |
| `BC-13` (arctan ½) | – | – | M | M | – | – | – | Gregory series `Σ (−1)^k /((2k+1) 2^{2k+1})` (`EA-03`). B: `arctan(½) = Im ln(1 + i/2)` has a Gaussian-rational node, and the Lean congruence is stated over `ℚ`, so a `ℚ(i)` version is a missing lemma (`GF-243` has paper-level Gaussian identities). R: paired alternating signs at odd indices need a new completion theorem. Two lemmas, so **M**. |
| `BC-14, 15, 19, 20` (e^π, 2^√2, Γ(¼), Γ(⅓)) | – | – | – | – | – | X | – | A: `q = e^{−π}` is not `1/b`. No other hook found. |
| `BC-16, 17, 18` (e, 1/e, e²) | – | – | – | X | – | – | – | `BA-56`, `BA-87` (factorial odd-part height, complete 1/e dyadic closure). |
| `BC-21` ([0;1,2,3,…]) | – | – | – | – | – | – | – | Bessel ratio; no hook. |
| `BC-22` (ζ(3)) | – | – | – | O\* | – | – | – | Markov–Apéry series `ζ(3) = (5/2) Σ (−1)^{n−1}/(n³ C(2n,n))` (`EA-07`; the factor `5/2` is part of the equality and must be restored if the displayed series is used for the constant): the `p`-adic structure of `C(2n,n)` is Kummer's; a band law is a structural statement. `BA-29` (π/e/ζ(3) Hankel obstructions) and `BA-43` block digits. |
| `BC-23` (π/4) | – | – | M | M | – | – | – | The Gregory series `Σ (−1)^k/(2k+1)` has ratio 1 and is **not** a radix series. A route needs a representation with geometrically decaying terms, for example the classical two-node Machin identity `π/4 = 4 arctan(1/5) − arctan(1/239)`, and then the `ℚ(i)` congruence **and** a two-node helper bank (several denominators). The series in `BC-23` is therefore a *transformation target*, not an application; no ray result is claimed. |
| `BC-24` (π/(3√3)) | – | – | M | M | M | – | – | `= (2/3) Σ (−1)^k /((2k+1) 3^k)` (checked **[R]** to 15 digits; exact: `L(1,χ₋₃) = ∫₀¹ (1+t+t²)⁻¹ dt = (2/√3) arctan(1/√3)`): a rational-coefficient series in base `−3`; same shape as the native ternary `ln 2 = 2 Σ_{k odd} 3^{−k}/k` (`GF-236`). Missing: `CR-01` and the unique-minimum witness for a **negative radix**, the **sign twist** of the coefficients, and the helper bank (a sufficient theorem would have to state all three hypotheses). No claim. |
| `BC-25` (ln(1+√2)/√2) | – | – | M | M | M | – | – | `= Σ_{j≥0} 2^{−(j+1)}/(2j+1)` (exact: `L(1,χ₈) = ∫₀¹ (1−t²)/(1+t⁴) dt = artanh(1/√2)/√2`; checked **[R]**). With `a_m = 1/(m·2^{(m+1)/2})` for odd `m` (so the series is `Σ_{m odd} a_m`), the **proved** congruence is: for an odd prime `p` and odd `m` with `p ∤ m`, `p·a_{pm} ≡ (2/p)·a_m (mod p)`, because `p·a_{pm} = 1/(m·2^{(pm+1)/2}) = a_m·2^{−(p−1)m/2}` and `2^{(p−1)m/2} ≡ (2/p)^m = (2/p) (mod p)` by Euler's criterion (checked for 210 pairs `(p, m)`, `p ≤ 23`, `m < 60`). It is a statement about **one leading residue after multiplying by `p`** (a pole cannot be reduced mod `p` directly) and supplies **no** ray normality, dimension or helper-coverage theorem. The band structure splits by `χ₈(p) = (2/p)`. Missing for any application: rays with affine exponent `(m+1)/2`, the unique-minimum witness over odd blocks, and the helper bank. |
| `BC-26` (ln(2+√3)/√3) | – | – | – | – | – | – | – | `= ½ Σ_{j≥0} (3/4)^j/(2j+1)` (exact: `artanh(√3/2) = ½ ln((2+√3)/(2−√3)) = ln(2+√3)`, so `ln(2+√3)/√3 = ½ Σ (3/4)^j/(2j+1)`; checked **[R]**). The series **already has geometrically decaying terms** (ratio 3/4). Written in base 4 the numerators `3^j/(2j+1)` grow, so the *bounded-coefficient hypothesis of the ray and band tools does not hold for this presentation*: this is a **hypothesis mismatch** for a transfer, not a general barrier and not an obstruction to band laws or partitions. No application is claimed (**–**). |
| `BC-27…30` (E₂, E₃, E₂², E₂³) | – | – | – | – | – | ● (`E`, `E³`; `GF-238`) | – | `E₂²`: dense, `BA-31`, `BA-44`, `BA-115` → X for A. |
| `BC-31, 32, 35, 36` (E₂⁴, P₂, Θ₃³, E₄) | – | – | – | – | – | X | – | Dense coefficients: `BA-12`, `BA-13`, `BA-34`, `BA-45`, `BA-47`, `BA-114`. |
| `BC-33, 34` (Θ₃(½), Θ₃(½)²) | – | – | – | – | – | ● (`θ₃²/8`, odd bases) | – | Controls, resolved; unchanged. |
| `BC-37, 38` (E, E_odd) | – | O | – | – | – | – | – | F: analogue of the critical-seam transport needs Mertens-level control of `d(n)`; `BA-06`, `BA-25` are sharp barriers. Low confidence. |
| `BC-39` (E₊) | X | – | – | – | – | – | – | Stretch 1: `GF-231`'s termwise obstruction holds for every period; `BA-95`. |
| `BC-40, 41` (L_χ) | – | – | – | – | – | – | – | Resolved nonnormal. |
| `BC-42` (ψ) | – | – | – | – | – | – | – | **N** (T9): Lambert series in the Pisot base φ. |
| `BC-43` (Σσ(n)2^{−n}) | – | – | – | – | – | X | – | `BA-45`, `BA-12`. |
| `BC-44` (Cahen) | – | – | – | X | – | – | – | `BA-77`, `BA-102`. |
| `BC-45…48` (controls) | – | – | – | – | – | – | – | Resolved controls. |
| `BC-49` (α(2,3)) | – | – | – | – | – | – | ● (control) | Resolved. |
| `BC-50` (α(2,3)α(2,5)) | – | – | – | – | – | – | – | `BA-49` zero-slack; `GF-241` is the live tool. |

### 3.3 Matrix over `BF-01…BF-27`

| Family | P | F | R | B | T | A | L | Note |
|---|---|---|---|---|---|---|---|---|
| `BF-01, 02, 03` Stoneham | – | – | – | – | – | – | – | Own tools (`GF-241`, `BA-49`). |
| `BF-04` signed Stoneham shells | O | – | – | – | – | – | – | Sign-dependent prices on signed shells; the missing piece is a certified arithmetic sign-split bound. |
| `BF-05` Stoneham-type combinations | – | – | – | – | ● | – | ● | `GF-233`, `GF-240`; `BA-104`, `BA-113`. |
| `BF-06` localized logs | – | – | – | – | O | – | O | Multi-prime joint uniformity (`LS-09`) via the log-phase law. |
| `BF-07` masked supports | – | – | – | – | – | – | O | Sparse masks under `L1`–`L3`. |
| `BF-08, 09` Euler powers and scalings | – | – | – | – | – | ● (`E`, `E³`); X (`E²`, `E⁴`) | – | `BA-31`, `BA-44`, `BA-115`. |
| `BF-11` quadratic-form thetas | – | – | – | – | – | ● (`θ₃²/8`); O (general Q) | – | `θ_Q(1/b)/d` for every positive definite `Q`: the character sums modulo `d` of `r_Q(n)` are needed. |
| `BF-12` weight-one forms | – | – | – | – | – | O | – | `GF-239` is a prime-subseries result. |
| `BF-13, 14` higher weight, partitions | – | – | – | – | – | X | – | `BA-12`, `BA-13`, `BA-45`, `BA-114`, `BA-115`. |
| `BF-15, 16, 17` character Lambert | – | – | – | – | – | – | – | Resolved or partial; `GF-242`'s signed cubic cancellation is a separate tool. |
| `BF-18` Erdős–Borwein divisor series | ● (`E₊(8)`, base 16) | O | – | – | – | – | – | `BA-23`, `BA-24`, `BA-70`, `BA-71`. |
| `BF-20` all-prime protected-pole algebras | – | – | – | – | – | – | – | Cap-two entries sit here by registry id only (§1.6, R3). |
| `BF-22` algebraic irrationals | X | – | – | O\* | – | – | – | As `BC-01…07`. |
| `BF-23` logarithms of rationals | – | – | ● (`ln 2`), O (`ln 3`, `ln 10`) | ●, I | ● (`CR-07` sub-sums) | – | O | `BA-109`, `BA-110`; `BA-112` (doubling blocks only, A-7). |
| `BF-24` BBP-type | – | – | M | M | – | – | – | `BA-88`, `BA-116`; `BA-112` excludes doubling blocks only (A-7), so **T is `–`**, not `X`. |
| `BF-26` dense arithmetic Lambert | ● | ● | – | – | – | – | – | `GF-228`, `GF-231`; `BA-105`, `BA-106`, `BA-108`, `BA-117`. |
| `BF-10, 19, 21, 25, 27` | – | – | – | – | – | – | – | No hook found. |

### 3.4 Barrier map (`BA-01…BA-117`)

No barrier is bypassed or weakened by this note. The mechanism-to-barrier links in the registry (`registry_ids`) are:

| Mechanism | Barriers linked in `barriers.toml` |
|---|---|
| P | `BA-95`, `BA-108`, `BA-117` |
| F | `BA-93`, `BA-94`, `BA-105`, `BA-106` |
| R | `BA-81`, `BA-82`, `BA-109` |
| B | `BA-96`, `BA-97`, `BA-110`, `BA-111` |
| T | `BA-111`, `BA-112` (the latter for doubling blocks only, A-7) |
| A | none (A-6) |
| L | `BA-103`, `BA-104` |

Barriers I use as *obstructions to a proposed application*: `BA-21`, `BA-38`, `BA-36`, `BA-11`, `BA-29`, `BA-43` (algebraic and ζ(3)); `BA-56`, `BA-87` (factorial); `BA-77`, `BA-102` (Cahen); `BA-12`, `BA-13`, `BA-31`, `BA-44`, `BA-45`, `BA-114`, `BA-115` (dense q-series); `BA-86`, `BA-88`, `BA-116` (π and logarithm tails); `BA-112` for **doubling blocks** of the natural tails only (A-7). All 117 barriers remain permanent and unresolved.

### 3.5 Buckets and new targets

**(i) Immediate (re-run, structural or finite).** `ln 3` and `ln 10` through the per-node multicutoff band law: the congruence is kernel-verified for arbitrary `p`-integral rational nodes and the `multicutoff` toolbox action exists, but the schedules are not computed here. Asymmetric price sweeps for `E₊(8)` in base 8 with period ≥ 4: `BA-117` only excludes period 3 and the stretch-1/2 obstruction does not cover stretch 3, so this is a `weight_cone` computation.

**(ii) One theorem away, and multi-lemma routes.** Only the items marked *one lemma* are `O`; the others are **hypothesis chains** (code `M`): the listed lemmas are all needed, none is proved here, and a "sufficient theorem" would have to state every hypothesis.
1. *One lemma.* `ln 3` odd-index positive dyadic partition: the helper bank over odd indices.
2. *One lemma, structural only.* `BF-11` general `Q`: character sums of `r_Q` modulo `d`.
3. *One lemma.* `BF-04` signed shells: a certified sign-split arithmetic bound.
4. *Chain (M).* `BC-25`: `CR-01` rays with affine exponent `(m+1)/2` **and** `GF-236`'s unique-minimum witness over odd consecutive blocks **and** the helper bank; the leading-residue congruence `p·a_{pm} ≡ (2/p) a_m` is proved (§3.2) but is only the first step.
5. *Chain (M).* `BC-13` (`ℚ(i)` version of the band congruence plus paired alternating signs for the completion theorem). `BC-24`: negative radix, sign twist and the unique-minimum witness. `BC-23`: first a geometrically decaying representation (Machin nodes), then `ℚ(i)` congruence and a two-node helper bank.
6. *Chain (M).* `BC-08` BBP rows: multi-denominator helper bank and a unique-slot treatment; `BC-12`: per-row cutoffs for the repaired Adegoke rows (this is a cross-reference and cutoff computation, not a missing theorem).
7. Square roots and `ζ(3)`: Lucas/Kummer band laws, **structural only** (`O*`).

**(iii) Incompatible with a clear obstruction.** Algebraic irrationals for pricing (`BA-21`, `BA-38`); `E₊` at stretch 1 and 2 for pricing (`GF-231`, `BA-95`); dense theta and partition values for residue automata (`BA-12`, `BA-13`, `BA-45`, `BA-114`, `BA-115`); `e`, `1/e` for band laws (`BA-56`, `BA-87`); Cahen (`BA-77`, `BA-102`); doubling blocks of the natural tails of `π` and `ln 2` for natural resets (`BA-112`, A-7). (`BC-26` is **not** in this bucket: it is a hypothesis mismatch of a transfer, §3.2.)

**(iv) Previously unconsidered targets (hypotheses, not claims).**

| ID | Target | Mechanism and gate | Status |
|---|---|---|---|
| T1 | Ramanujan **false theta** values `Ψ(1/b) = Σ (−1)^n b^{−n(n+1)/2}`, and `Σ (12/n) q^{(n²−1)/24}` at `q = 1/b`, rationally scaled by `d` | A: sparse triangular/quadratic exponents with ±1 coefficients; residue automaton at denominator `d` | Open as Wave I Track Q; the closest tool is `GF-238` |
| T2 | **Character-twisted theta** `Σ χ(n) q^{n²}` and weight-3/2 twists at `q = 1/b`, scaled by `d` | A with Gauss-sum residues; L for several primes at once | Untried |
| T3 | **Coupled pairs** `(F₁(1/b)/d₁, F₂(1/b)/d₂)` at the same `q` | A joint law plus `GF-217` joint information | Wave I Track Q |
| T4 | **`L(1,χ₈)`** as `Σ 2^{−(j+1)}/(2j+1)` | R, B, T; a chain of lemmas (affine exponent, unique-minimum witness, helper bank); the leading-residue congruence `p·a_{pm} ≡ (2/p) a_m` is proved (§3.2); `(2/p)`-split bands beyond one residue **[H]** | Zero registry entries today |
| T5 | **`L(1,χ_{−3})`** as `(2/3) Σ (−1)^k /((2k+1)3^k)` | T, B in base `−3` (negative radix, sign twist, helper bank: several lemmas) | Zero registry entries today |
| T6 | **Cap-M and unpaired digit sets** for the Li-dependent theorems | §1.5 (`μ∗μ`) | New deduction, needs audit |
| T7 | **`ζ(3) = (5/2) Σ (−1)^{n−1}/(n³ C(2n,n))`** band rates from the Markov–Apéry series | B\* (Kummer/Lucas) | Structural only; `BA-29`, `BA-43` |
| T8 | **Zeckendorf/Ostrowski sign-weighted pricing** for φ | P-analogue in the Ostrowski transducer (`GF-62`, `GF-68`, `GF-73`) | Speculative |
| T9 | **Reciprocal Fibonacci `ψ`** as `√5 Σ_N c(N) φ^{−N}` with divisor-sum, sign-twisted `c(N)` | Lambert series in the Pisot base φ: no integer radix; same Zeckendorf setting as T8 | Speculative; mechanisms P–L do not apply |
| T10 | **Catalan's constant** `G = Im Li₂(i)` (`EA-45`) | B on Gaussian `Li₂` rows, as `GF-243` does for π² | Untried |

### 3.6 The main observation

Fourteen roster rows have an **empty `registry_ids` list** (checked against `docs/benchmarks/classical-constants.toml` with a TOML parser): `BC-10`, `BC-11`, `BC-12`, `BC-13`, `BC-14`, `BC-15`, `BC-19`, `BC-20`, `BC-23`, `BC-24`, `BC-25`, `BC-26`, `BC-47` and `BC-48`. **`BC-47` and `BC-48` are resolved controls; the other twelve are non-controls.** Of the twelve non-controls, `BC-10`, `BC-11`, `BC-13`, `BC-24`, `BC-25` have exact rational-coefficient series of the shape the Phase 40 tools handle; `BC-23` and `BC-26` have rational-coefficient series whose presentation does not match the tools' hypotheses (ratio 1, resp. non-bounded base-4 coefficients; §3.2); `BC-12` is handled by `GF-243` without a link in the roster. Exact identities (derived here by integration and the Taylor series of artanh and arctan): `ln 3 = 2 artanh(1/2) = Σ_{k odd} 2^{1−k}/k`; `L(1,χ₋₃) = ∫₀¹ (1+t+t²)⁻¹ dt = π/(3√3) = (2/3) Σ (−1)^k/((2k+1)3^k)`; `L(1,χ₈) = ∫₀¹ (1−t²)/(1+t⁴) dt = artanh(1/√2)/√2 = Σ_{j≥0} 2^{−(j+1)}/(2j+1)` (differentiate `artanh(√2 t/(1+t²))/√2` for the integral); `L(1,χ₁₂) = ln(2+√3)/√3 = ½ Σ (3/4)^j/(2j+1)`. Four of these series are also replayed numerically here to 15 digits [R] (Appendix A). Registering structural results for these rows would populate the permanent roster without any status change, and is the cheapest route to coverage before any digit claim; **each transfer still needs the lemmas listed in §3.2, which are not proved here.**

---

## 4. Limits of this review

* The journal text of Li's Theorem 1.5 was not read; arXiv v2 was.
* Li's proof and the repository's deduction (2) were not re-derived line by line.
* `λ` and `dim ν` are enclosed by exact rational interval arithmetic (Appendix B), **given** the dimension formula `dim ν = ln 2/λ`, which is External input and was not re-derived. The earlier Monte-Carlo estimate is superseded.
* The Patterson–Sullivan comparison (§1.4) uses only the two fixed-point values and is not a general classification of Gibbs measures.
* The Part 3 classifications are judgements from registry text, barrier text and short hand computations; none is a theorem, and the `[H]` items must not be given registry labels.
* No Lean build, no Hail run, no edit outside this note.

## Appendix A — replay code (run with `python3`)

```python
# GF-235 identity and GF-243 Adegoke row
from fractions import Fraction as F
import math
v=(1-F(23,2048))**(-41)*(1+F(29,4096))**24*(1-F(49,16384))**(-12)*(1+F(37,32768))**22
assert v==2
def Li2(z,N=400):
    s=0j;p=1+0j
    for n in range(1,N): p*=z; s+=p/n**2
    return s
a=Li2(0.5j).real; b=Li2((-1+1j)/2).real; c=Li2((1+1j)/4).real
print(144/5*a-144/5*b-48/5*c, math.pi**2)

# GF-236 2-adic window theorem (169,432 blocks, 0 mismatches)
def v2(n):
    c=0
    while n%2==0: n//=2; c+=1
    return c
bad=0
for p in (3,5,7,11,13):
    for K in range(0,260):
        for K2 in range(K+1,261):
            I=range(K+1,K2+1); M=[n for n in I if n%p]
            if not M: continue
            vs=[v2(n) for n in M]; direct=vs.count(max(vs))==1
            ms=max(I,key=v2); l=ms-K-1; r=K2-ms
            f=True if ms%p or max(l,r)==0 else min(l,r)<2**int(math.log2(max(l,r)))
            bad+=(direct!=f)
print(bad)

# Series for the L-value targets
print(sum(2.0**-(j+1)/(2*j+1) for j in range(200)), math.log(1+math.sqrt(2))/math.sqrt(2))
print(2/3*sum((-1)**k/((2*k+1)*3.0**k) for k in range(200)), math.pi/(3*math.sqrt(3)))
print(sum(0.75**j/(2*(2*j+1)) for j in range(2000)), math.log(2+math.sqrt(3))/math.sqrt(3))
print(sum(2.0**(1-k)/k for k in range(1,400,2)), math.log(3))
```

## Appendix B — rational enclosure of λ and dim ν (run with `python3`)

```python
from fractions import Fraction as F
import itertools
def ln_enc(x, terms=24):                      # ln x = 2 sum r^(2j+1)/(2j+1), r=(x-1)/(x+1)
    r = (x - 1) / (x + 1)
    s = sum(2 * r ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    tail = 2 * abs(r) ** (2 * terms + 1) / ((2 * terms + 1) * (1 - r * r))
    return s - tail, s + tail
l2lo, l2hi = ln_enc(F(2))                     # r = 1/3
def f_enc(t):                                 # ln((t+2)(2t+5)) = 4 ln 2 + ln(.../16)
    lo, hi = ln_enc((t + 2) * (2 * t + 5) / 16)
    return 4 * l2lo + lo, 4 * l2hi + hi
T1 = lambda t: (t + 1) / (t + 2)
T2 = lambda t: (t + 2) / (2 * t + 5)
I = (F(1, 3), F(3, 4))
iv = []
for w in itertools.product((T1, T2), repeat=7):   # 128 depth-seven cylinders, mass 1/128 each
    lo, hi = I
    for T in reversed(w): lo, hi = T(lo), T(hi)
    iv.append((lo, hi))
Llo = sum(f_enc(a)[0] for a, b in iv) / 128   # integrand increasing: left endpoints bound below
Lhi = sum(f_enc(b)[1] for a, b in iv) / 128   # right endpoints bound above
assert F(27133748, 10**7) < Llo and Lhi < F(27133750, 10**7)
assert F(2554557, 10**7) < l2lo / Lhi and l2hi / Llo < F(2554558, 10**7)
```

(The same script was run in the review worktree: `λ ∈ (2.7133748903…, 2.7133749033…)`, `dim ν ∈ (0.25545573511…, 0.25545573633…)`. It encloses the mean of the integrand over ν; it does not prove the dimension formula.)
