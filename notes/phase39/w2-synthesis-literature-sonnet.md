# Phase 39 · Wave II · Cross-track synthesis, external literature and priority audit, Candidate A–F readiness, benchmark impact and draft registry/barrier entries

Agent `W2-Synthesis-Sonnet` (Claude Sonnet 5.5). Base commit `7d9607c` (all ten Phase 39 Wave I tracks and the Stage 0 repairs). This note changes no file under `docs/registry/`, `docs/atlas/`, `docs/benchmarks/`, `papers/`, `README.md` or `site/`, and it touches neither `manuscripts-v2.0.0` nor any release archive. The Coordinator integrates the drafts of §6 and §7 after Wave III and the cross-provider reviews.

**Review status.** Everything below is the output of one model reading the output of other models. **Cross-model review is not independent human peer review.** No statement in this note, and no draft entry in §6–§7, has been checked by a human mathematician.

**Evidence labels** (as in [docs/research-objectives.md](../../docs/research-objectives.md)): `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. Phase 39 Wave I produced **no new Lean theorem**: every new infinite-range claim below is a `Paper proof` (sometimes with a named `External input`), and every `Finite certificate` establishes only the finite statement it names. Finite digit statistics are never used as evidence. Nothing in Phase 39 is `Kernel-verified` except through the pre-existing declarations the notes cite (`CarryClosure.lean`, `SmoothOrbit.lean`, `RepresentationSynthesis.lean`).

## 0. What this note did, and did not, do

* **Read in full or in the result-bearing sections:** the Stage 0 audit [S0-Audit-Sol](audits/s0-audit-gf197-207-sol.md) and all ten Wave I notes (`w1-moment-logs-sol`, `w1-frontier-escape-sonnet`, `w1-partitions-states-sol`, `w1-entropy-rank-sonnet`, `w1-critical-squarefree-sol`, `w1-squarefree-closure-sonnet`, `w1-ordinary-lambert-sol`, `w1-ordinary-stationary-sonnet`, `w1-signed-lambert-sol`, `w1-classical-general-sol`). The long asymptotic proofs (Track I deadline, Track A comparison input, Track C comparison, Track L2 all-cutoff details) were read for structure, hypotheses and stated inputs and **not re-derived**.
* **Re-ran every Wave I verifier** on the local Windows host (standard library only, `python -B`): `phase39_moment_logs_sol`, `phase39_frontier_escape_sonnet`, `phase39_partitions_states_sol`, `phase39_entropy_rank_sonnet`, `phase39_critical_squarefree_sol`, `phase39_squarefree_closure_sonnet`, `phase39_ordinary_lambert_sol`, `phase39_ordinary_stationary_sonnet`, `phase39_signed_lambert_sol`, `phase39_classical_general_sol` and the Stage 0 `phase39_s0_audit_sol`: all eleven exit with status 0. This confirms that the committed scripts run; it is a finite check of the finite claims only. No Hail gate, no Lean build and no LaTeX build was run (no Lean file changed).
* **Computed two new numbers plus consistency checks** (exact `Fraction` arithmetic, §1.4): the Sonnet multi-scale arc bound applied to the Sol critical-squarefree input, the matching sharpness window for that input, and the consistency checks of §1.2.
* **Validated the drafts of §6–§7 mechanically** in a scratch copy of the repository (not in the repository): `python -B -c "import tomllib; …"` plus the repository validators `scripts/phase29_constraint_synthesis.py` (barrier atlas) and `scripts/portal.py build` / `check` (registry). The outcome, including two integration blockers found by that exercise, is in §5.
* **Literature:** a small number of bibliographic and abstract-level checks by web search (§2.1). I never read a theorem statement of any source in full this session. Every other source is marked `R` (taken from repository records) or `M` (background memory, not retrieved), and §2.3 lists which of the requested names the Phase 39 notes do **not** use at all.
* **Not done:** no new mathematics beyond the arithmetic of §1.4 and the audit remarks, no independent re-proof of any Wave I theorem, no change to any benchmark record.

## 1. Executive cross-track synthesis

### 1.1 One page: what Phase 39 Wave I established

| Track | Note(s) | Headline | Label | Status of the frontier it targets |
|---|---|---|---|---|
| **E** log-identity moment cancellation | [Sol](w1-moment-logs-sol.md), [Sonnet EF](w1-frontier-escape-sonnet.md) | Exact odd-denominator rate α/κ for every finite rational-node identity; rate–height law; five-term dyadic identity with rate 1/6 and depth 1; K = 1, 2, 3 three-smooth identities (rates 1/4, 1/6, 1/8); growing-order family with sublinear odd cost | Paper proof (PNT) + Finite certificate | Frontier-changing for the *denominator* clock only; no digit consequence |
| **F** protected primes, heads, native radices | [Sonnet EF](w1-frontier-escape-sonnet.md) | q-adic unique-minimum normality criterion (all odd p, all q ≠ p); native ternary heads of ln 2 | Paper proof (input CR-01, kernel-verified) | Generalises GF-199's 2-adic argument; tails still uncontrolled |
| **G** entropy-rank | [Sonnet GH](w1-entropy-rank-sonnet.md) | Finite-window entropy-rank theorem, Hall/contrapolymatroid and weighted-greedy forms, sharpness classification, base-5 counterexample | Paper proof + Finite certificate | First inequality is not new (BD Prop. 4.9, Kamae); Hall/greedy/equality forms are local sharpenings |
| **G/H** quotient geometry, heads | [Sonnet GH](w1-entropy-rank-sonnet.md) | Slice heads, Walsh families, isometric Hamming cubes, tiling barrier, splice criterion | Paper proof + Finite certificate | Quotient completeness open |
| **H** rational coefficients | [Sonnet GH](w1-entropy-rank-sonnet.md), [Sol HI](w1-partitions-states-sol.md) | Phase formula, b-adic delay lattices, deficit theorem; rational packet theorem with discrepancy transfer O((log N)^(−1/2)) and Dim_FS = 0 remainder | Paper proof + Finite certificate | Extends GF-211; CR-07 tails remain outside |
| **I** ray/CRT states, deadlines | [Sol HI](w1-partitions-states-sol.md) | Exact ray state law, sparse CRT release rule and linear-height obstruction, subexponential positive deadline 2^(O(N/log log N)), protected-prime localisation | Paper proof (+ DeVos–Goddyn–Mohar–Šámal as External input) | Polynomial deadline open |
| **A, D** critical squarefree E*(2) | [Sol](w1-critical-squarefree-sol.md), [Sonnet](w1-squarefree-closure-sonnet.md) | D⁺(E*(2); 2) ≤ 1 − 968 × 10⁻⁹ (from 13 × 10⁻¹²); raw void/pile/overflow floors and caps; large physical piles; one-sided carry structure; multi-scale arc theorem; countermodels | Paper proof + Finite certificate | κ versus 1/2, words 11 and 101, positive dimension: Open |
| **B** ordinary E(2^k) | [Sol](w1-ordinary-lambert-sol.md), [Sonnet](w1-ordinary-stationary-sonnet.md) | D⁺ ≤ 0.874018518 / 0.815685117 / **0.797686552** for E(4) / E(8) / E(16); LP duality and raw-level barrier (0.870930 / 0.810305 / 0.790312 from the Phase 38 floors) | Paper proof + Finite certificate | E(16) < 0.80 reached; E(4) < 0.85 and E(8) < 0.80 not |
| **C** signed Lambert | [Sol](w1-signed-lambert-sol.md) | Weighted block floors: ordinary E_+(8) simply nonnormal in bases 64 and 128 (so every base 2^ℓ with ℓ ≥ 6); E_+(2^k) binary simply nonnormal for k ≥ 16; conditional windows at k = 1, 2 | Paper proof (Halász, External input) + Finite certificate; k = 1, 2 **Conditional** | Bases 4, 8, 16, 32 and k ≤ 15 open |
| **J, K** classical constants | [Sol JKLM](w1-classical-general-sol.md) | Order-two π² fibre; mixed-order joint uniformity; γ outside linear harmonic extrapolation and a Brent–McMillan shell; exponential Padé residue reflection and determinant; Cahen and Newton orbits | Paper proof / Lean-supported paper proof (J2) | No digit statement for any constant |
| **L, M** cyclotomic, cubic | [Sol JKLM](w1-classical-general-sol.md) | Dense cyclotomic family with all equal pairs (sharp coefficient bound 13); two-prime NN cells; individual cap-two window lower bound; cubic correction, weighted-cube limits, split-count sign cancellation | Paper proof / Lean-supported paper proof (L2) | Several steps explicitly **Open** |

The common thread: Phase 39 maps, with proofs, *where each lever stops*. The positive outputs are quantitative (discrepancy gaps, thresholds, exact rates); the structural outputs are barriers and exact classifications. **No normality, nonnormality, or exact digit law for any benchmark constant was established**, and the Wave I notes say so themselves.

### 1.2 The four dual-model tracks: agreements, refinements, remaining tension

**Track E (Sol vs Sonnet EF).** *Agreements.* Both derive the same exact rate: Sol's [(3)–(5)](w1-moment-logs-sol.md) give ln q / N → α/κ with α = Σ over h with P_h ≠ 0 of 1/(h(h+1)); Sonnet's Theorem E-1 gives ρ = (1/κ) Σ_(k ∉ Z) 1/(k(k+1)) with Z the band-vanishing set. These are the same formula (Z = {h : P_h = 0}). Both use the prime number theorem and the Frobenius congruence p P_M ≡ P_⌊M/p⌋ (mod p), which Sol explicitly credits to the GF-72/GF-60 mechanism. Both reproduce CC-01 (rate 1/2) and the Taylor rate 1, and both give rates for the Phase 38 identities I3 and I5 that lie strictly above 1/6 (Sonnet: ρ = 0.2263 and 0.1976 per digit). *Refinements.* (i) Sol proves minimal support (exactly r + 1 nodes for cancellation order r, nodes 2^(−i) − 1) and the uniform growing-order family; Sonnet proves the rate–height law (K vanishing moments force ℓ¹ height ≥ (K + 1)(1 − ξ) ln 2 · ξ^(−(K+1))) and the nonexistence of n + 1 consecutive vanishing bands for n nodes. (ii) At the same rate 1/6, Sol's five-term identity (6) has radix depth limsup 1 per bit and ℓ^∞ height 46, whereas Sonnet's K = 2 three-smooth identity has measured depth about 3P at common cutoff P and rational coefficients of height about 1125: Sol's identity Pareto-dominates in depth at equal odd rate, Sonnet's family is the one with a uniform S-unit existence mechanism (nonsingularity verified for K ≤ 3 only). (iii) Sol shows a fixed dyadic common-cutoff identity with r ≥ 1 must pay positive depth (K₂ ≥ κ); Sonnet's table shows the same trade-off empirically (depth 191 to 571 bits at N = 128). *Remaining tension.* None numerical. One *scope* caveat: Sol's rates are per bit of absolute precision for a fixed identity as M → ∞; Sonnet's measured frontiers are at finite N and exceed the limits because of the o(M) terms (his own remark). The two should not be compared across the two tables without that qualification. Sonnet's template-mismatch theorem (BA-97 draft) also qualifies the headline: every identity with rate below 1/2 leaves the node alphabet of LS-01, ST-01, CC-37 and CR-01.

**Track A (Sol vs Sonnet).** *Agreements.* Both use the identity A_j + c_j = d_j + 2c_(j−1), raw mean one, f₁ = 1 − κ, and both conclude that the sign of κ − 1/2 is not decided by the coarse data currently available. Sol shows stationary raw processes with unit intensity, Gaussian long-window variance one and exponential constant-word bounds with κ below, equal to and above 1/2; Sonnet shows exact rational mixtures with κ = 1/2 within total variation 0.0011 / 0.0017 / 0.0173 of Poisson at widths 1 / 2 / 3. *Refinements.* Sol supplies the arithmetic inputs (new mixed-word floors at lengths 8,080 and 44,080, void/pile floors, large physical piles, the 10^g 1 family); Sonnet supplies the structural sharpening of the discrepancy conversion (Theorem 7.1) and the one-sided dual (κ ≥ E⌊S_w⌋ with no recovery term). *Apparent tension, resolved.* Sonnet states that his multi-scale bound 1 − 4.562 × 10⁻¹⁰ is optimal for its input class within 8.8 %, while Sol reports 1 − 968 × 10⁻⁹, about 2,100 times larger gap. These do not conflict: Sonnet's optimality statement (his Proposition 7.2) is relative to the *single Phase 38 input* δ = 0.028744339 at H = 2³¹, whereas Sol's gap comes from a *new, much stronger input* (mixed completed words of length 44,080 with lower frequency 0.0427) converted at one scale. Composing the two is the first Wave III task (§1.4). *Remaining tension.* The Poisson reference law (Sonnet) predicts κ ≈ 0.514 > 1/2, i.e. simple nonnormality; it is a model, not a theorem, and Sol's note correctly does not use it.

**Track B (Sol vs Sonnet).** *Agreements, checked numerically.* The three Sol upper bounds 0.874018518, 0.815685117, 0.797686552 each lie above the corresponding Sonnet raw-level barrier values 0.870930, 0.810305, 0.790312, as they must if both are correct; and Sol's E(16) < 0.80 sits inside Sonnet's stated unexcluded window [0.7903, 0.8057] for E(16). Both use the same exact periodic comparators (the discrepancy D_T of the period-T single-one orbit). *Refinement.* Sonnet's barrier is a theorem about what the **Phase 38 occupancy floors alone** can certify (E(4) < 0.85 and E(8) < 0.80 impossible from them); Sol's visible-footprint calculation raises the floors themselves (lower transition frequencies 0.0237, 0.0406, 0.0466 at the chosen widths). Therefore Sonnet's barrier numbers are *stale for the new floors*, and the most informative Wave III step is to re-run his LP with Sol's floors. *Remaining tension.* None. One scope remark: Sonnet's finding that no floor on f_11, f_101, f_000 follows from occupancy data is consistent with Sol's immediate-carry lower bound 3.245 × 10⁻¹⁸ (a tiny positive floor), which is far below what would move the barrier.

**Track H (Sol HI vs Sonnet GH).** *Agreement.* Both prove discrepancy/dimension statements for rational-coefficient series and both identify the same obstruction for coefficients such as 1/n: Sonnet's Rényi-½ representative budget is vacuous (N distinct windows) and Sol's packet condition B < ∞ in (2) is exactly a bounded-label-entropy condition. *Refinement.* They bracket the boundary from two sides: Sonnet's b-adic delay lattices (bounded numerators, bounded collision multiplicity) give Dim z ≤ ĥ(c′)/log b; Sol's rational packets allow unbounded off-radix denominators q_jk provided Σ √(q_jk P_jk) 2^(−j/2) 3^(−k/2) < ∞ and conclude Dim_FS = 0 and the (log N)^(−1/2) discrepancy transfer. *Caveats to carry forward.* Sonnet's statement that "every real number is a density-zero rational-coefficient series with unbounded b-adic denominators" (BA-100 draft) means no soft property of rational-coefficient membership can help; any Wave III theorem must use a quantitative budget such as (2).

### 1.3 Synergies across tracks (what talks to what)

1. **E ↔ F ↔ G.** E identifies which log identities change the denominator frontier; F (and BA-97) shows they all leave the template alphabets; G shows that heads of a decomposition can be normal at no entropy cost (Walsh, slice heads) but cannot all be pairwise tiling. The three together say: *a frontier-changing representation compatible with a normality template is the missing object*, and none of the available levers produces or excludes it.
2. **A ↔ B.** Both reduce the Lambert digit problem to occupancy floors plus carry closure; Sonnet's LP (B) and one-sided dual (A) are two views of the same stationary-constraint polytope. The A-side arc theorem (multi-scale) and the B-side run-mass LP are both "convert a nonconstant-window density into a discrepancy gap"; Sonnet proved the sharp form on the A side only.
3. **C ↔ A/B.** C's weighted floors use the same occupancy-to-block comparison but at the *signed* NAF level; BA-95 shows the termwise weighted transfer cannot work at stretches 1 and 2 (3/(4k) > 1/3), which explains why the squarefree selector (threshold 15) and clustered-source compression (GF-209) are the remaining routes there.
4. **H ↔ I.** Packets (H) and ray/CRT states (I) are the same device at two clocks: constant-label reset packets versus residue-prescribed rays. The linear-height obstruction (BA-101) and the representative budget (BA-100) are the two quantitative reasons the CR-07 tails stay out of reach.
5. **J/K ↔ E.** The order-two π² fibre (J1) is the first-order-to-second-order analogue of the Track E "band-vanishing" calculus; the γ quotient shell (K1) and Padé reflection (K2) apply the same top-shell prime logic as GF-208 and BA-90.
6. **L ↔ H/BA-79.** L1 (dense alphabet realises every equal pair) and L2 (sparse families exclude it) refine BA-79; BA-104 records that L1's alphabet is *representation-universal on an interval*, so it carries no structural information.

### 1.4 Top Wave III cross-track combinations

**W3-1 · `W1-AD-Sol` + `W1-A-Sonnet`: multi-scale arcs for E*(2) (computed here).** Sonnet's Theorem 7.1 states D⁺(E*(2); 2) ≤ 1 − min over s ≥ 2 of ((s − 1) θ + 2^(−s−2)) with θ = δ_H/(H − 1), for any H whose nonconstant-window lower density δ_H is certified. I verified the proof structure by reading steps 1–5 (consecutive hits near zero; run budget δ_s = Σ min(m, s − 1) ρ_m ≥ (s − 1) δ_H/(H − 1)). Applying it with Sol's input (H = 44,080, δ_H ≥ 427/10⁴) in exact `Fraction` arithmetic gives the minimum at s = 17:

```text
gap  >=  35917193 / 2063400960000  >  1.7406 × 10^-5      (theta = 9.6872 × 10^-7)
```

about 18 times Sol's single-scale value 968 × 10⁻⁹ (single scale: δ/(H − 1) ≥ 968/10⁹ checked exactly). With Sol's other width (H = 8,080, δ ≥ 0.00036) the same formula gives 9.95 × 10⁻⁷ at s = 22. Applying Sonnet's sharpness construction (periodic 0^L 1^L with L = ⌊(H − 1)/δ⌋ = 1,032,295) to the Sol input places the best argument from this single input in [1.7406, 2.0313] × 10⁻⁵ (relative width 0.167, best s = 20 for the example). **Status:** arithmetic consequence of two Paper proofs; *not audited*, not included in GF-222's statement (only mentioned in its scope). Wave III should (a) audit Theorem 7.1 independently, (b) test the concave-hull refinement using both widths at once, (c) look for a smaller-scale nonconstant event, which Sonnet identifies as the only remaining lever.

**W3-2 · `W1-C-Sol`: base-32 weighted/clustered NAF attack for E_+(8).** Base 32 needs a further normalised saving of 0.001866913 on a cost of 0.298741913 against floor 19/64 = 0.296875. The squarefree series already succeeds in bases 4 and 8 by clustered-source NAF compression (GF-209), and the grouped-prime budget lowers the ordinary series. Combine the weighted floor (GF-224) with clustered-source compression on ordinary sources with mark 3 (mass > 0.125655188, already used in Sol's saving). Target: ordinary E_+(8) in base 32, then 16, 8, 4. BA-95 says termwise transfer cannot reach k = 1, 2; E_+(8) is k = 3 and is allowed.

**W3-3 · `W1-B-Sol` + `W1-B-Sonnet`: E(8) < 0.80.** Re-run Sonnet's stationary LP and barrier construction with Sol's new occupancy floors. Sonnet's Section 5 tabulates the floors on f_11, f_101, f_000 that would be *necessary* to reach 0.85 / 0.80; Sol's pairing argument gives only 3 × 10⁻¹⁸ for the immediate-carry mean of E(4). The gap between the new barrier and 0.80 decides whether E(8) < 0.80 is reachable from occupancy data at all (BA-92 draft asserts impossibility only for the *Phase 38* floors).

**W3-4 · `W1-E-Sol` + `W1-EF-Sonnet`: a unified moment-cancellation theory.** Combine Sol's growing-order family and PNT lower bounds with Sonnet's S-unit existence mechanism. Targets: (a) prove nonsingularity of the (|S| + 1 + K)-square valuation/moment system for every K (Sonnet: open beyond K = 3); (b) map the Pareto frontier (odd rate α/κ, depth K₂/κ − 1, height) and decide whether any identity has depth at most 1 and rate below 1/6; (c) decide whether any S-unit identity has constant ray weights a_m/(m p^j), which is exactly the template question of BA-97.

**W3-5 · `W1-GH-Sonnet` + `W1-HI-Sol`: the rational-coefficient boundary.** State one theorem pairing Sonnet's representative budget H(π) ≤ 2 log Σ √π_g with Sol's packet condition (2), and test it on three families: (i) CR-07 tails (coefficients 1/n: N windows, budget vacuous), (ii) Sol's packets, (iii) b-adic delay lattices. Target: either an explicit rational-coefficient family with b-adic-unbounded denominators that is *not* covered by (2) but has finite budget, or a theorem that (2) is the sharp boundary for the label-counting method.

### 1.5 Issues the Coordinator should know about (consistency and integration)

1. **Validator limit at BA-100.** `scripts/phase29_constraint_synthesis.py:251` enforces `BA-\d\d`, and `scripts/phase38_validate_inventory.py:51,53` enforces `BA-\d{2}`. A barrier numbered above BA-99 fails. The registry schema allows three digits ("no leading zero above 99"), the barrier schema says only `BA-NN`. Drafts BA-92–BA-99 pass as they stand; BA-100–BA-104 need the regex patched (verified in a scratch copy, §5). Alternatively keep only BA-92–BA-99.
2. **Inventory graph baseline.** `phase38_validate_inventory.py` requires a graph node for every atlas barrier and registry result (393 results, 348 nodes baseline). Adding GF-214+ and BA-92+ requires regenerating the graph and manifest; this is an integration task, not a defect of the drafts.
3. **`related` fields may not cite BA identifiers.** `portal.py check` rejects `BA-90` in a registry `related` list ("unknown identifier"). The drafts in §6 cite barriers only in prose.
4. **Stage 0 interactions.** Wave I was written at base `62524d8`, before the S0 repairs of `7d9607c`. GF-203's boundary conventions (m1), the finite-type hypothesis of GF-204 (M2) and the GF-199 zero-cost tail (M4) are repaired in the registry; the Wave I statements (GF-220, GF-221 drafts) were written to be compatible with those repairs but I did not diff them against the repaired registry text line by line.
5. **Citation numbering.** Track I cites DeVos–Goddyn–Mohar–Šámal "Theorem 1.6"; the preprint and Acta abstracts I could see label the main theorem 1.5. The numbering must be checked before any manuscript cites it (§2.2).
6. **BF frontier text.** Three benchmark `open_frontier` strings become out of date once GF-224 and GF-226 are registered (§4.3). No status value changes.
7. **Track L1 reading.** The statement "every α ∈ (0, 1) is realised with Dim_FS = dim_FS = α by a bounded-coefficient combination of dense cyclotomic rays" is true but, as the draft BA-104 records, vacuous as a source of structure; it should not be advertised as an equal-dimension *mechanism*.


## 2. External literature and priority audit (§10)

### 2.1 Verification legend and what I actually verified

* **V** — I fetched the source and read the stated passage. **No source reached tier V this session.**
* **S** — existence, authors, venue and abstract-level content confirmed this session from web-search result snippets; the theorem statement was **not** read.
* **R** — taken from repository records (the [Phase 38 audit](../phase38/w2-synthesis-literature-sonnet.md), the Phase 37 dossier, the Wave I notes); not re-read by me. Where Phase 38 recorded a partial read of a source (tier V-partial there), I repeat it as `R (read partly by Phase 38)`.
* **M** — background knowledge only, not retrieved by anyone in this repository trail; **requires direct verification before any citation or priority claim.** Any detail I state for an `M` source is "as I recall".

Searches run this session (standard mode, one query per item). What each confirmed, and what it did not:

| Source | Tier | Confirmed this session | Not confirmed |
|---|---|---|---|
| Bergelson–Downarowicz, *On preservation of normality and determinism under arithmetic operations*, [arXiv:2506.12929](https://arxiv.org/abs/2506.12929v1) | S | Authors; first submitted 15 June 2025; math.DS; abstract generalises Rauzy's theorem to ergodic toral endomorphisms; interprets normality and determinism through lower and upper entropies; first main result (Proposition 4.9) concerns entropy under addition. Phase 38 recorded a partial read of Theorem 3.12 (𝒟(r) = 𝒩^⊥(r)) and Proposition 4.9 (R). | Theorem statements as printed; any journal reference (none found; treat as unrefereed preprint). |
| Cellarosi–Sinai, *Ergodic properties of square-free numbers*, J. Eur. Math. Soc. 15 (2013) 1343–1374, [DOI 10.4171/JEMS/394](https://ems.press/journals/jems/articles/11437), [arXiv:1112.4691](https://arxiv.org/pdf/1112.4691) | S | Bibliographic data; the natural shift-invariant measure on square-free numbers gives a system that is not weakly mixing and has zero measure-theoretic entropy (a rotation on a compact abelian group); the arXiv preprint also states the topological entropy of the square-free shift as (6/π²) log 2 (snippet); a recent arXiv snippet attributes intrinsic ergodicity of the square-free subshift to Peckner (not verified further). | Proof, hypotheses, the exact form of the zero-entropy theorem. |
| DeVos–Goddyn–Mohar–Šámal, *A quadratic lower bound for subset sums*, Acta Arith. 129 (2007) 187–195, [arXiv:math/0612045](https://arxiv.org/abs/math/0612045) | S | Bibliographic data; main theorem as printed in the preprint copies: for A in a finite abelian group G with H = stab(Σ(A)), |Σ(A)| ≥ |H| + |A∖H|²/64, labelled **Theorem 1.5**; corollary: every set A of at least 8√n units of ℤ/nℤ has Σ(A) = ℤ/nℤ. | The note for Track I cites "Theorem 1.6, trivial-stabiliser case"; I could not confirm that numbering (a version difference or a misnumbering). |
| Granville–Soundararajan, *Decay of mean values of multiplicative functions*, Canad. J. Math. (2003), [arXiv:math/9911246](https://arxiv.org/pdf/math/9911246v1); Granville–Harper–Soundararajan, *A new proof of Halász's theorem, and its consequences*, Compositio Math. 155 (2019) 126–163 | S | Halász's theorem is governed by M(x) = min over real y of Σ_(p ≤ x) (1 − Re f(p) p^(−iy))/p; later authors give an upper bound ≪ (1 + M) e^(−M); Granville–Soundararajan remark that Halász's own statement is slightly inaccurate (an extra factor M is necessary); the 2019 paper gives a new proof for functions with |f(p)| bounded. | Halász's 1968 paper itself (Acta Math. Acad. Sci. Hungar.; exact statement and constants not retrieved). |
| Ghidelli, [arXiv:1910.05070](https://arxiv.org/abs/1910.05070v1) | S | The arXiv number is *Arbitrarily long gaps between the values of positive-definite cubic and biquadratic diagonal forms* (11 Oct 2019). The chapter "Gaps between sums of three cubes" appears in his Ottawa PhD thesis. | That the three-nonnegative-cubes gap bound √(log N)/(log log N)² used in Track M2 is stated in arXiv:1910.05070 rather than only in the thesis. The Wave I note links this arXiv number as "Ghidelli's quantitative gap theorem"; check the exact statement and venue. |
| Dai–Lathrop–Lutz–Mayordomo, *Finite-state dimension*, Theoret. Comput. Sci. 310 (2004) 1–33, DOI 10.1016/S0304-3975(03)00244-5 | S | Bibliographic data (Crossref, DBLP); an earlier ICALP 2001 version; finite-state dimension equals the infimum of compression ratios of information-lossless finite-state compressors. | Block-entropy characterisation as stated (used as a black box in Tracks G and I; R). |
| Coven–Meyerowitz, *Tiling the integers with translates of one finite set*, J. Algebra (1999), [arXiv:math/9802122](https://arxiv.org/abs/math/9802122) | S | Conditions (T1), (T2): sufficient for tiling; necessary and sufficient when |A| has at most two distinct prime factors; necessity in general is a conjecture. | Connection to cyclic groups ℤ/B specifically (the Sonnet tiling barrier uses a DFT/cyclotomic argument and names no tiling reference). |
| Erdős, J. Indian Math. Soc. 12 (1948) 63–66; Borwein, J. Number Theory 37 (1991) 253–259 | S | Erdős: irrationality of the Lambert-type sum for every integer base b > 1 (Vandehey later completed Erdős's argument for negative bases); Borwein: irrationality of Σ 1/(q^n + r) for integer q > 1 and nonzero rational r with q^n + r ≠ 0. | Details of the proofs; Borwein's 1992 follow-up (not searched). |
| Bailey–Borwein–Plouffe, Math. Comp. 66 (1997) 903–913; Bailey–Crandall, Experiment. Math. 10 (2001) (Hypothesis A) and the companion *Random generators and normal numbers*, Experiment. Math. 11 (2002) | S | BBP bibliographic data and abstract; Bailey–Crandall's conditional normality on Hypothesis A, which is **not** a proof of normality of π or log 2 (stated by a Berkeley Lab snippet). | Bellard's 1997 date (**not confirmed**: one source gives only a later record computation); the exact formulas used in Track J1 (R, from BC-Sol in Phase 38). |
| Reitwiesner 1960 (NAF minimal weight) | — | **Nothing.** The search returned nothing on this reference. | Treated as `M`; the Phase 39 notes use "canonical NAF minimality" without citing it. |

### 2.2 Principle-by-principle audit

For each requested family: the closest published statement *as far as I can honestly give it*, where Phase 39 uses it, and the classification of the Phase 39 contribution. "New" means *no prior art found in the repository trail or in the limited checks above; not an exhaustive literature search*, and every "new" claim needs a specialist read before it appears in a manuscript.

**(1) Prime-factor correlations and mean-value theorems.**

| Source | Statement as I can give it | Tier | Phase 39 use | Classification |
|---|---|---|---|---|
| Halász 1968; Granville–Soundararajan 2003 | For multiplicative f with |f| ≤ 1, the mean value of f over [1, x] tends to 0 when Σ_p (1 − Re f(p) p^(−it))/p diverges for every real t (the form Sol uses); the quantitative form is governed by M(x) above | Halász `M`; GS `S` (statement as I recall it, quantitative form per the snippet) | **Track C only**: phase equidistribution of z^(v₂(τ(n))) and z^(ω(n)) twisted by Dirichlet characters (Sol §1.2). Tracks A, B and D do **not** cite Halász: they use the Phase 38 Gaussian falling-moment and CRT comparison (GF-135/GF-136), weighted and reciprocal-prime Mertens estimates, and the prime-factorisation limit law | External input |
| Selberg–Delange method | For f with Dirichlet series ≈ ζ(s)^z G(s) in a neighbourhood of s = 1, partial sums are ≍ x (log x)^(z−1) uniformly for z in compacts | `M` (the note links arXiv:2010.12929 as a source for the method; I did not check that link) | Track B (displacement law, popcount mean) and **Track M3**: with prime coefficient mean Re z ≤ 2/3 on the six phases, signs of a cubic Lambert coefficient cancel at every prescribed split-prime count with error O_D(X (log X)^(−1/3)) | External input; the cancellation statement in M3 is a local application (new to the repository; priority unverified) |
| Billingsley 1972, Elliott, Erdős–Kac | Not cited in any Wave I note (grep) | `M` | None | Background only. The Lambert programme uses its own CRT/Gaussian comparison for tuples of arrival columns, which is a different input from two-point correlation theorems |

**(2) Signed/ordinary Lambert series, NAF and carry dynamics.**

| Source | Statement | Tier | Phase 39 use | Classification |
|---|---|---|---|---|
| Erdős 1948; Borwein 1991 | Irrationality of E(b) = Σ 1/(b^n − 1) and of Σ 1/(q^n + r) | `S` | Definitions of the series only | External input (irrationality is not used for digit statements) |
| Reitwiesner 1960 | The nonadjacent form has minimal signed-digit weight | `M` | Implicitly: Track C bounds weighted NAF costs; the integer inequality of §1.1 (normalisation does not increase weighted cost when w_(i+1) ≤ 2 w_i) is proved in the note | Classical input (unverified citation); the weighted normalisation inequality is **local bookkeeping** |
| Bugeaud (digit complexity of algebraic numbers) | — | `M` | Not used in Phase 39 | Background |
| Campbell arXiv:2605.24160; Tao–Teräväinen arXiv:2512.01739; Mira Cult, Captain Sude releases | Unrefereed, AI-assisted or repository-level works on E(2) | `R` (Phase 37/38 dossiers) | Unchanged by Phase 39; Candidate A and D priority notes stand | External input, flagged unrefereed |
| Phase 39 **new** | Weighted block floors with transfer to bases 64 and 128; E_+(2^k) for k ≥ 16; visible-footprint occupancy floors; multi-scale arc theorem; large physical piles; raw-level LP barrier | — | — | **New** quantitative sharpenings of GF-209/GF-210 mechanisms; the unweighted mechanism and the Poisson comparison are prior repository work |

**(3) Dyadic/Machin logarithm identities, moment cancellation, Padé/BBP/Bellard, Baker, Zsigmondy–Bang, Alladi–Robinson, Rhin–Viola.**

| Source | Statement | Tier | Phase 39 use | Classification |
|---|---|---|---|---|
| Bailey–Borwein–Plouffe 1997 | Hexadecimal formula for π and the order-two relations used in Track J1 | `S` (abstract), formulas `R` | J1 (order-two π² fibre at (L, b) = (24, 4096)); J2 | External input |
| Bellard 1997 | Faster BBP-type formula for π | **date and formula unverified** | Appears in the S0 audit and Phase 38 notes (BC-08 report), not as a Wave I input | External input; verify before citing |
| Zsigmondy 1892; Bang 1886 | Primitive prime divisors of a^n − 1 exist except for (2, 6) and n = 2 with a + 1 a power of 2 | `R` (Phase 38); `M` for Bang | E-Sol: rank of the minus alphabet {−2^(−k)} (maximum order 1, support 4, height 64) | External input; the lattice statement is Phase 38 (GF-206) |
| Baker 1970 (linear forms in logarithms) | — | `M` | Not used in Phase 39 Wave I | Background |
| Alladi–Robinson 1980 (integrals for ln 2) | — | `M` (present in the expansion atlas as EA-14) | Not used in Phase 39 | Background |
| Rhin–Viola; Marcovecchio | Irrationality measure of ln 2 (finite μ(ln 2) used in the CC-50 comparison) | `R` (Sol E links Marcovecchio, Acta Arith. 139) | Track E §5: finite μ(ln 2) is the `External input` of the CC-50 inequality | External input |
| Frobenius congruence p S_M ≡ S_⌊M/p⌋ (mod p); fixed-schedule positive denominators | — | repository (GF-60, GF-72) | E-Sol and EF-Sonnet reuse it with rational poles | **Prior work** (credited by Sol) |
| Phase 39 **new** | Exact band-residue rate α/κ for arbitrary rational-node identities; rate–height law; minimal support r + 1; explicit five-term identity with rate 1/6 and depth 1; K = 1, 2, 3 S-unit identities; growing-order family | — | — | **New** as an organised theorem (rational-pole extension of GF-72), with finite certificates for the instances; the individual log identities are elementary |

**(4) Finite-state dimension, Rauzy determinism, orbit entropy, matroids and polymatroids, cut cone, tilings.**

| Source | Statement | Tier | Phase 39 use | Classification |
|---|---|---|---|---|
| Dai–Lathrop–Lutz–Mayordomo 2004; Bourke–Hitchcock–Vinodchandran 2005 | Finite-state (strong) dimension equals a block-entropy rate | `S` / `R` | G, H, I (black box; applied to the alphabet [b]^s for tuples) | External input |
| Rauzy 1976; Kamae 1973 | Determinism / zero-entropy characterisation of normality-preserving translations; subadditivity of upper entropy | `M` | G (EXT-5) via Bergelson–Downarowicz | External input |
| Bergelson–Downarowicz 2025 | 𝒟_b equals the class of numbers that preserve normality under addition; Prop. 4.9: orbit-entropy sum inequalities | `S`, statements `R` (read partly by Phase 38) | G: the finite-window entropy-rank first inequality restates this | **No novelty** for the first inequality; the carry argument is already in GF-197 |
| Doty–Lutz–Nandakumar | Rational-affine invariance of finite-state dimension | `R` (read partly by Phase 38) | G (EXT-3, EXT-4) | External input |
| Edmonds' greedy theorem; matroid base polytope; polymatroid inequalities | Linear optimisation over the base polytope is attained by the greedy algorithm | `M` (standard) | G: weighted form ER-6, equality classification ER-8 | Standard tool; the application to finite-state dimension of carry-linked forms is a **local sharpening** |
| Deza–Laurent (cut cone, ℓ₁-embeddability) | A finite metric embeds isometrically in ℓ₁ iff it is a nonnegative combination of cut semimetrics | `M` | G (NH-1: realised distance matrices equal the cut cone of total mass ≤ 1) | Standard identification; slice-head metric is elementary |
| Coven–Meyerowitz; Newman; Sands (cyclic tilings) | Tilings of ℤ and of cyclic groups; (T1), (T2) | `S` for Coven–Meyerowitz; Newman, Sands `M` | G (NH-3): at most two digit sets with |A_i| = √B are pairwise tiling in ℤ/B | The barrier is proved by a DFT/cyclotomic argument in the note; **priority unverified** — a specialist should compare with known tiling classifications before it is called new |
| Phase 39 **new** | Hall form, weighted greedy form, equality classification; slice heads, Walsh family, Hamming-cube isometries; splice criterion; phase formula; delay lattices; deficit theorem; rational packet theorem | — | — | Hall/greedy/equality/slice/Walsh: **local sharpening/bookkeeping**. Deficit theorem and packet theorem: **new** in form (extension of GF-211); specialist check on prior art for packet-type Rényi/Cauchy–Schwarz budgets |

**(5) B-free systems, Stoneham and cyclotomic normality, Cahen's constant.**

| Source | Statement | Tier | Phase 39 use | Classification |
|---|---|---|---|---|
| Cellarosi–Sinai 2013 | Square-free system has zero measure-theoretic entropy | `S` | Not used in Wave I (grep); was the input of GF-201 (Phase 38) | External input, unchanged |
| Stoneham 1973; Bailey–Crandall 2002 | Normality of Stoneham numbers α(b, c) (all coprime b, c ≥ 2 in the later paper) | `R` | L1/L2: cyclotomic rays are Stoneham-type (ray series with weights 3^(−j)); the kernel-verified base cases are repository results (CR-01, SmoothOrbit) | External input / prior work |
| Davison–Shallit 1991; Duverney–Shiokawa 2020 | Cahen's constant: Egyptian form Σ_{j even} 1/s_j, continued fraction with square partial quotients, transcendence; irrationality-exponent statement attributed to Duverney–Shiokawa (unverified in Phase 38) | `R` | K3: Sylvester-type s_(k+1) = s_k² − s_k + 1, pairwise coprimality, primes ≡ 1 (mod 6), Legendre argument | The restricted-denominator statement is a **local corollary** (already BA-77 in Phase 38) |
| Brent–McMillan; Sondow integral identity | Bessel-type identity γ + ln n = S₀(2n)/I₀(2n) − K₀(2n)/I₀(2n); Sondow's integral forms of γ | `M` / link in note (arXiv:math/0209070, not checked) | K1 | External input; the quotient-shell calculation (simple poles at primes in (K/2, K], approximation error Θ(e^(−4n))) is a new calculation within the repository |
| Ghidelli 2019 | Arbitrarily long gaps between values of positive-definite cubic diagonal forms | `S` (title) | M2 | External input (statement to be checked, §2.1) |
| Phase 39 **new** | Dense alphabet realisation (sharp bound 13); two-prime NN cells; individual window lower bound; cubic correction; weighted-cube CRT limits; split-count sign cancellation | — | — | New as arrangements of known tools; L1 is a **representation-universality** observation (BA-104 draft), not an equal-dimension mechanism |

### 2.3 Requested names that Phase 39 Wave I does not use

A grep of the ten Wave I notes and the S0 audit finds **no citation** of Billingsley, Elliott, Granville–Soundararajan, Erdős–Kac, Bugeaud, Reitwiesner, Alladi–Robinson, Kamae, Coven–Meyerowitz, Newman, Sands, Cellarosi–Sinai, Bailey–Crandall, Davison–Shallit or Duverney–Shiokawa. They appear in §2.2 only as background drawn from the Phase 37/38 dossiers or from this session's checks, and they carry **no** Phase 39 priority weight. Baker and Bellard occur only in the S0 audit; Zsigmondy–Bang occurs in E-Sol; Halász occurs only in Track C.

### 2.4 Classical input, new content, and bookkeeping, per registry draft

| Draft | Classical / external input | Genuinely new in Phase 39 (pending specialist priority search) | Local sharpening or bookkeeping |
|---|---|---|---|
| GF-214 | PNT; Bang–Zsigmondy (remark) | exact rate α/κ for rational nodes; rate–height law; minimal support | Frobenius congruence (GF-60/72); reproof of CC-01 rate |
| GF-215 | PNT; finite irrationality exponent (comparison only) | five-term identity, K = 1–3 S-unit identities, growing-order family, depth law | individual identities are elementary and exact-checked |
| GF-216 | CR-01 (kernel-verified) | q-adic unique-minimum criterion for all q; native ternary heads | generalisation of GF-199's 2-adic argument |
| GF-217 | block-entropy characterisation; BD Prop. 4.9; Kamae; Weyl; Edmonds | Hall form, weighted greedy form, equality classification | first inequality = GF-197/BD; carry lemma standard |
| GF-218 | progression invariance; BD/Rauzy; tiling theory | slice-head metric, packing threshold attained, splice criterion, tiling barrier | Walsh family and Hamming cubes elementary |
| GF-219 | block entropy; Lévy–Jessen–Wintner | deficit theorem; rational packet theorem | phase formula and delay lattices extend Phase 38 Thm 8.1 |
| GF-220 | CRT | exact ray state law; release locality; protected-prime localisation | refines GF-203 |
| GF-221 | DeVos–Goddyn–Mohar–Šámal (theorem number unverified) | the 2^(O(N/log log N)) deadline | uses the GF-204 criterion |
| GF-222 | Mertens; prime-factorisation limit law | floors, caps, large piles, multi-scale arcs, countermodels | single-scale conversion is Phase 38 |
| GF-223 | Mertens; popcount mean | visible-footprint floors; LP duality; barrier measures | carry recurrence kernel-verified |
| GF-224 | Halász; Dirichlet; Mertens | weighted block floors; k ≥ 16; bases 64, 128 | NAF normalisation (Reitwiesner, unverified) |
| GF-225 | BBP; Broadhurst; Brent–McMillan; Cahen CF; PNT | order-two π² fibre test; γ quotient shell; Padé reflection and determinant | Newton orbits; Cahen Legendre argument |
| GF-226 | Ghidelli; Selberg–Delange; Dirichlet; Cauchy–Davenport | dense-alphabet interval theorem; NN cells; individual windows; split-count cancellation | cubic correction is a quantified non-closure remark |

### 2.5 Rules I recommend for every Phase 39 manuscript text

1. Never present the entropy-rank first inequality as new: cite GF-197, Bergelson–Downarowicz Proposition 4.9 (unrefereed preprint) and Kamae.
2. Credit the Frobenius congruence and the fixed-schedule mechanism to GF-60/GF-72; present Track E as the rational-pole extension with the exact rate formula.
3. Cite Halász (and Granville–Soundararajan for the quantitative form) only after reading the exact statement, noting that the latter remark Halász's original statement is slightly inaccurate; only Track C needs it.
4. Check DeVos–Goddyn–Mohar–Šámal's theorem number and hypotheses before citing; check Ghidelli's venue and statement.
5. Say "preprint, not peer reviewed" for Bergelson–Downarowicz, Campbell, Tao–Teräväinen and the repository-level releases.
6. For every `M` source in §2.2, read the statement before it enters a bibliography.
7. State plainly that Phase 39 proves **no** digit-distribution statement about any benchmark constant.


## 3. Manuscript candidate readiness update (§9, [papers/CANDIDATES.md](../../papers/CANDIDATES.md))

This section is advice to the Coordinator. It changes neither [papers/CANDIDATES.md](../../papers/CANDIDATES.md) nor `manuscripts-v2.0.0` nor any release archive, and no external submission is proposed or performed. The categories are those used in `papers/CANDIDATES.md`: Category 4 merits immediate release consideration, Category 3 is a strong candidate for a future public preprint, Category 2 is ready for targeted specialist review. "Category 1" below means not ready for external reading. Every assessment is conditional on the fact that **none of the Phase 39 results has been reviewed by a human, none is Lean-formalised, and none is yet in a manuscript text**.

| Candidate | Phase 38 standing (per CANDIDATES.md) | What Phase 39 adds | Proposed standing |
|---|---|---|---|
| **Many-source collisions** (Phase 33 priority) | Category 4 | Nothing directly. The Phase 39 floors (GF-222, GF-223) use the same Gaussian/CRT comparison but do not change the manuscript's theorem | Unchanged. Remains the strongest near-term release candidate |
| **A — Signed Lambert simple nonnormality and the 1/3 law** (GF-188, GF-176, GF-191, SignedBorrowClosure) | strongest standalone Lambert candidate; threshold k ≥ 17 / k ≥ 15 | GF-224: threshold k ≥ 16 for ordinary E_+(2^k); ordinary E_+(8) in bases 64 and 128, hence every base 2^ℓ with ℓ ≥ 6; weighted-floor method and BA-95 (it cannot reach k = 1, 2); conditional fixed-window tolerances at k = 1, 2 | **Strengthened, not at a new threshold.** The new thresholds move by one (k ≥ 16) and two bases (64, 128). The proof now needs one more external theorem (Halász, to be read in its exact form). A natural point to revise the manuscript is after Wave III attempts bases 4–32 for E_+(8) (§1.4, W3-2): a complete power-of-two classification of E_+(8) would be a qualitatively better headline than two further bases |
| **B — Exact cyclotomic finite-state dimension spectra, arbitrary-order normality, p ∣ d residue laws** (GF-177, GF-190, GF-192, GF-211) | strong standalone candidate; GF-211 discharged (TW) and (AG) for single-prime combinations and realised every real pair | GF-226 (L1, L2): the dense alphabet a_k realises every equal pair α = β with sharp coefficient bound 13 (BA-104: but this is representation-universality, not a mechanism); the two-prime NN-cell law (Lean-supported) discharges the Phase 37 NN clause for finite and sparse families and proves sparse families have no interior equal pair; GF-219 rational packet theorem extends the square-packet construction to full-support rational coefficients | **Strengthened and slightly complicated.** The NN-cell law is a clean addition. L1 should be presented as a boundary remark, not as a realisation theorem, because the alphabet represents every real in an interval. Remains a strong candidate; recommend adding the NN-cell law and the sparse/dense dichotomy to the revision |
| **C — All-length moving-window joint rectangle discrepancy in cap-two fields** (GF-179, GF-212) | natural Paper XVI v3 upgrade | GF-226 (L3): individual-window lower bound M·D_T(M) ≥ min(M, L − q + 1) − M·b^(−q) with L ≈ (1/2) log_b T, logarithmic for L ≤ M ≤ T^θ (θ < 1/2) | **Marginally strengthened.** The numerical onset is still Conditional on the GF-179 calibration; individual-window estimates up to T/4 and square-root fluctuation lower bounds are open. No change in category |
| **D — Critical E*(2) carry-seam closure, Gaussian raw-count fluctuations, cap hierarchy, refined E(4) discrepancy** | ready for specialist review | GF-222: D⁺(E*(2); 2) ≤ 1 − 968 × 10⁻⁹ (from 13 × 10⁻¹², a factor 7.4 × 10⁴), new void/pile/overflow floors, large physical piles; GF-223: D⁺(E(4), E(8), E(16); 2) ≤ 0.874018518, 0.815685117, 0.797686552 (E(16) < 0.80); BA-92–BA-94 (what occupancy floors, finite-window statistics and Poisson-near laws cannot do); W3-1 composition (1.74 × 10⁻⁵, unaudited) | **Largest quantitative progress of Phase 39; still Category 2.** Rebase the manuscript on GF-222/GF-223 after Wave III audits the Sonnet arc theorem and re-runs the LP barrier with the new floors. No unconditional statement about κ versus 1/2, simple normality or positive dimension. Candidate for upgrade to Category 3 once the multi-scale bound is audited and the manuscript is rewritten around the barrier results, because the "what these methods can and cannot do" picture is now unusually complete |
| **E — Restricted-denominator bounds for e, 1/e, e², Cahen, 2-adic Apéry tree** (GF-182–184, GF-193–195) | methods and arithmetic-frontiers paper | GF-225 (K2): exponential Padé residue reflection Q_n(x) ≡ (−x)^(n−s) Q_s(x) (mod p) and the exact determinant 2(−1)^(n−1) x^(2n−1); (K1) the γ quotient shell with simple poles at primes in (K/2, K]; (K3) the finite-S-unit Legendre argument for Cahen (BA-102 draft) | **Slightly strengthened as a toolbox.** The Padé reflection is a new, clean calculation for the e-family; it adds no digit statement. No change in category |
| **F — Inverse arithmetic representation, regrouping obstructions, nested tail packing** (GF-198–207, RepresentationSynthesis, BA-80–89) | provisional Category 2 as a focused theorem paper, "not a catalogue" | GF-214–GF-221 and BA-96–BA-101: the exact denominator-rate calculus for log identities, the template-alphabet mismatch theorem, q-adic heads and native ternary heads, the entropy-rank theorem family, the quotient geometry, the rational packet theorem, the ray/CRT state calculus and the subexponential deadline | **Strengthened in scope; risk of becoming a catalogue.** Two defensible readings: (i) keep F as the Phase 38 theorem paper and treat Phase 39 as a section "Frontier escape and where it stops" (E, F, G); (ii) split. I recommend (i) for the first preprint and a separate shorter note for the entropy-rank/quotient-geometry material (GF-217, GF-218), whose priority is thinnest (§2.4). Remains Category 2; nothing here yet crosses into Category 3 |
| **Proposed provisional G — "Classical barriers"** (BA-92–BA-104 and the Phase 29 atlas) | not a candidate | Twelve new barrier theorems with exact witnesses and bypass conditions | **Category 1 for now.** A barrier paper needs each statement individually audited and an organising theorem; the present records are research-ledger quality. Recommended as an appendix or companion to D and F, not a stand-alone manuscript |

**Does any candidate cross a publication threshold?** Not on the basis of Phase 39 alone. The missing ingredients are the same everywhere: human review, a manuscript revision incorporating the new theorems, and (for the quantitative claims in A and D) an independent audit of the new comparison inputs. The ranking I would give the Owner is: many-source collisions (unchanged, first), then D (strongest new quantitative content), then A (small threshold gains, large dependence on one more external theorem), then B and F, then C and E. This ranking is advice, not a decision.

**Rules for any revision** (carried from the Phase 38 dossier): do not alter `manuscripts-v2.0.0` or release archives; revisions are new directories under the numbering rules of `docs/registry/SCHEMA.md`; no revision may claim peer review; every new theorem must be re-derived from the manuscript, not from a Wave I note.


## 4. Benchmark impact assessment (`BC-01`–`BC-50` and `BF-01`–`BF-27`)

**Rules applied** ([AGENTS.md](../../AGENTS.md), [docs/benchmarks/SCHEMA.md](../../docs/benchmarks/SCHEMA.md)): the 50-constant roster is never added to, reduced, replaced or renumbered; a benchmark status changes only when a *registered* result or a *named published theorem* establishes it, never from finite computations, conditional theorems, heuristics or cross-model reviews. Phase 39 results are, at this moment, unregistered `Paper proof` drafts (§6) that no human has reviewed; none may change a status until the Coordinator registers them, and even then the criterion below must hold.

**Verdict: no status of any record in `BC-01`–`BC-50` or `BF-01`–`BF-27` changes.** I checked all 50 constants and all 27 families one by one (generated tables below, which read the current TOML records at the base commit). Fifteen constants and nine families have a Phase 39 touch point; in every one the Phase 39 result is a denominator or occupancy statement, a barrier, a representation identity, an exact classification of a method, or a finite search — **none is a normality, nonnormality, simple-normality, disjunctivity or exact-discrepancy theorem for a roster constant or family that is not already recorded.**

### 4.1 The items singled out in the assignment

| Item | What Phase 39 proves | Does it change a status enum? |
|---|---|---|
| `E(2^k)` | Quantitative D⁺ bounds for k = 2, 3, 4: 0.874018518, 0.815685117, 0.797686552 (GF-223); barrier values from the Phase 38 floors (BA-92). Binary simple normality of E(2), E(4) and lower finite-state dimension remain open | **No.** BF-18/BF-26 are `partial`; BC-37 (E(2)) is untouched. The D⁺ < 1 and non-simple-normality statements of GF-36/GF-42 already hold for k ≥ 3, and D⁺ < 1 for E(4) is already recorded |
| `E_+(2^k)`, k ≥ 16 | Binary simple nonnormality for every k ≥ 16 (k = 16 new; GF-209 gave k ≥ 17), lower zero frequency ≥ 0.500169014 at k = 16 (GF-224) | **No.** BF-18/BF-26 stay `partial`. The `open_frontier` strings (BF-26: "E_+(2^k) (1 ≤ k ≤ 16)"; BF-18: "binary simple normality of … E_+(8) remains open") should be shortened to k ≤ 15 *after* GF-224 is registered and reviewed. BC-39 (E_+ at k = 1) is untouched: the k = 1, 2 statements are **Conditional** |
| `E_+(8)`, bases 64 and 128 | Ordinary E_+(8) simply nonnormal in bases 64 and 128, hence every base 2^ℓ, ℓ ≥ 6 (GF-224) | **No.** BF-26's "ordinary E_+(8) in bases 2^ℓ (2 ≤ ℓ ≤ 7)" becomes 2 ≤ ℓ ≤ 5 after registration; bases 4, 8, 16, 32 remain open (base 32 short by a normalised saving of 0.001866913) |
| `E*(2)` discrepancy gap | D⁺(E*(2); 2) ≤ 1 − 968 × 10⁻⁹ (GF-222; Phase 38 had 1 − 13 × 10⁻¹²); composition with Sonnet's arc theorem gives about 1.74 × 10⁻⁵ (§1.4, unaudited) | **No.** D⁺ < 1 for E*(2) was already established (GF-210); only the constant improves. E*(2) is not a roster constant; its simple normality, κ versus 1/2 and positive dimension remain open |
| Dense cyclotomic equal-dimension pairs | The dense alphabet {a_k : 3 ∤ k} with coefficients in {0, …, K} fills [0, K Σ a_k] iff K ≥ 13, so every α ∈ (0, 1) occurs with Dim_FS = dim_FS = α (GF-226); sparse and two-prime families have no interior equal pair; BA-79 stands | **No.** BF-05's `partial` and `classified` entries stand; its `open_frontier` sentence ("impossible in the frozen regime, realized separately by square packets in GF-211") should add "and realised by the dense alphabet, which is representation-universal (GF-226, BA-104)" |

### 4.2 Why none of the touch points is a status change

* **ln 2 (BC-09), π (BC-08), π² (BC-12), e-family (BC-16–18), Cahen (BC-44), Newton constants (BC-01, 04, 06), ζ(3) (BC-22), ln 3 (BC-10), arctan(1/2) (BC-13):** every Wave I statement about these is about denominators, valuations, formal equality tests, rational orbits or finite searches. The notes themselves say "no digit statement", "no benchmark change". Heads and blocks being normal in an auxiliary radix (GF-216) is not normality of ln 2.
* **BC-49 (Stoneham α(2, 3)):** already normal; Track M1 concerns its *reciprocal*, which is not a roster entry, and proves a non-closure remark.
* **BC-39 (E_+):** only Conditional fixed-window tolerances at k = 1.
* **Family records:** BF-18/BF-26 gain quantitative text; BF-05 gains a sentence; BF-19, BF-22, BF-23, BF-24 gain only barrier or scoping text. The `barrier_status` of these families is already `barrier_proved`; the new BA drafts add records, not a status.
* **Finite computations** (Gaussian search, Padé checks, 10⁴-scale verifier replays) are finite measurements and by rule cannot change a status.

### 4.3 Proposed text updates for the Coordinator (after registration and review; not applied here)

1. **BF-26 and BF-18 `open_frontier`:** replace "E_+(2^k) (1 ≤ k ≤ 16)" by "(1 ≤ k ≤ 15)" and "ordinary E_+(8) in bases 2^ℓ (2 ≤ ℓ ≤ 7)" by "(2 ≤ ℓ ≤ 5)"; add the E(4), E(8), E(16) bounds of GF-223 and the E*(2) gap of GF-222 to the summary only as "see GF-222, GF-223".
2. **BF-05 `open_frontier`:** the sentence in §4.1 above.
3. **BF-19:** add "weighted-cube structural limits (GF-226)" to the registry list; **BF-23, BF-24:** add GF-214–GF-221 and GF-225 respectively to `registry_ids`.
4. **`status_as_of`:** both files say `Phase 38`; update to `Phase 39` only when records are actually touched.

### 4.4 Full record-by-record check

**Classical constants `BC-01`–`BC-50`** (current record shown; "none" in the touch column means no Phase 39 result concerns the constant).

| ID | Constant | full / simple / disjunctive / discrepancy / digit law (current record) | Phase 39 touch point | Status change |
|---|---|---|---|---|
| BC-01 | √2 | open / open / open / open / open | K4: Newton orbit for √2 keeps primitive norm-one pairs, error order c⁻² (GF-225); no digit statement | **none** |
| BC-02 | √3 | open / open / open / open / open | none | **none** |
| BC-03 | √5 | open / open / open / open / open | none | **none** |
| BC-04 | Golden ratio φ | open / open / open / open / open | K4: same Newton calculus for the golden ratio (GF-225); no digit statement | **none** |
| BC-05 | ∛2 | open / open / open / open / open | none | **none** |
| BC-06 | Plastic number ρ | open / open / open / open / open | K4: plastic-number Newton orbit from 31/23, denominator log Θ(3ⁿ), error log Θ(2ⁿ) (GF-225); no digit statement | **none** |
| BC-07 | √2 + √3 | open / open / open / open / open | none | **none** |
| BC-08 | π | open / open / open / open / open | J1/J2: order-two π² fibre, mixed-order BBP joint uniformity (GF-225); no digit statement for π | **none** |
| BC-09 | ln 2 | open / open / open / open / open | Tracks E, F, G, H, I (GF-214–GF-221): frontier-changing identities, heads, entropy-rank, packets, ray states; no normality or D⁺ statement for ln 2 | **none** |
| BC-10 | ln 3 | open / open / open / open / open | J3–J4: finite Gaussian-logarithm search with target ln 3 (20 accepted identities, no transfer); no digit statement | **none** |
| BC-11 | ln 10 | open / open / open / open / open | none | **none** |
| BC-12 | π² | open / open / open / open / open | J1: π² fibre (GF-225); no digit statement | **none** |
| BC-13 | arctan(1/2) | open / open / open / open / open | J3–J4 targets 2i·arctan(1/2) (finite search); I5–I6 weighted partition with an arctan(1/2) term (GF-220); no digit statement | **none** |
| BC-14 | Gelfond's constant e^π | open / open / open / open / open | none | **none** |
| BC-15 | Gelfond–Schneider constant 2^√2 | open / open / open / open / open | none | **none** |
| BC-16 | e | open / open / open / open / open | K2: Padé residue reflection and determinant (GF-225); no digit statement | **none** |
| BC-17 | 1/e | open / open / open / open / open | K2: same (x = −1 columns interchanged); no digit statement | **none** |
| BC-18 | e² | open / open / open / open / open | K2: same (x = 2; exceptional row n = 1); no digit statement | **none** |
| BC-19 | Γ(1/4) | open / open / open / open / open | none | **none** |
| BC-20 | Γ(1/3) | open / open / open / open / open | none | **none** |
| BC-21 | Continued-fraction constant [0; 1, 2, 3, …] | open / open / open / open / open | none | **none** |
| BC-22 | Apéry's constant ζ(3) | open / open / open / open / open | J1: Broadhurst order-three row has pole order three in the top prime band (formal remark); no digit statement | **none** |
| BC-23 | L(1, χ_4) = π/4 | open / open / open / open / open | none | **none** |
| BC-24 | L(1, χ_{−3}) = π/(3√3) | open / open / open / open / open | none | **none** |
| BC-25 | L(1, χ_8) = ln(1 + √2)/√2 | open / open / open / open / open | none | **none** |
| BC-26 | L(1, χ_{12}) = ln(2 + √3)/√3 | open / open / open / open / open | none | **none** |
| BC-27 | Euler's product E_2 | nonnormal / simply normal / non-disjunctive / maximal K_b / exact law | none | **none** |
| BC-28 | Euler's product E_3 | nonnormal / not simply normal / non-disjunctive / maximal K_b / exact law | none | **none** |
| BC-29 | Euler's square E_2² | nonnormal / open / open / maximal K_b / nontrivial bound | none | **none** |
| BC-30 | Euler's cube E_2³ | nonnormal / simply normal / disjunctive / maximal K_b / exact law | none | **none** |
| BC-31 | Euler's fourth power E_2⁴ | open / open / open / open / open | none | **none** |
| BC-32 | Partition constant P_2 | open / open / open / open / open | none | **none** |
| BC-33 | Jacobi theta value Θ_3(1/2) | nonnormal / not simply normal / non-disjunctive / maximal K_b / exact law | none | **none** |
| BC-34 | Squared theta value Θ_3(1/2)² | nonnormal / not simply normal / disjunctive / maximal K_b / exact law | none | **none** |
| BC-35 | Cubed theta value Θ_3(1/2)³ | open / open / open / open / open | none | **none** |
| BC-36 | Eisenstein value E_4(1/2) | open / open / open / open / open | none | **none** |
| BC-37 | Erdős–Borwein constant E | open / open / disjunctive / D⁺ < 1 / nontrivial bound | none | **none** |
| BC-38 | Odd Erdős–Borwein constant E_odd | open / open / disjunctive / D⁺ < 1 / nontrivial bound | none | **none** |
| BC-39 | Plus Erdős–Borwein constant E_+ | open / open / disjunctive / D⁺ < 1 / nontrivial bound | C: stretch k = 1 only through **Conditional** window tolerances (GF-224); no unconditional statement | **none** |
| BC-40 | Multiplicative Lambert series L_{χ_4}(2) | nonnormal / not simply normal / disjunctive / maximal K_b / exact law | none | **none** |
| BC-41 | Multiplicative Lambert series L_{χ_{−3}}(2) | nonnormal / not simply normal / disjunctive / maximal K_b / exact law | none | **none** |
| BC-42 | Reciprocal Fibonacci constant ψ | open / open / open / open / open | none | **none** |
| BC-43 | Divisor-sum Lambert value Σ σ(n) 2^{−n} | open / open / open / open / open | none | **none** |
| BC-44 | Cahen's constant | open / open / open / open / open | K3: Sylvester/Cahen denominators and the finite-S-unit Legendre argument (GF-225, BA-102 draft); no digit statement | **none** |
| BC-45 | Kempner–Fredholm number | nonnormal / not simply normal / non-disjunctive / maximal K_b / exact law | none | **none** |
| BC-46 | Liouville's constant | nonnormal / not simply normal / non-disjunctive / maximal K_b / exact law | none | **none** |
| BC-47 | Champernowne's constant | normal / simply normal / disjunctive / zero (normal) / exact law | none | **none** |
| BC-48 | Copeland–Erdős constant | normal / simply normal / disjunctive / zero (normal) / exact law | none | **none** |
| BC-49 | Binary Stoneham constant α(2, 3) | normal / simply normal / disjunctive / zero (normal) / exact law | M1: reciprocal 1/α(2,3) packet, cubic correction (GF-226); BC-49 itself is already normal; reciprocal is not a roster entry | **none** |
| BC-50 | Stoneham product α(2, 3) α(2, 5) | open / open / disjunctive / D⁺ < 1 / nontrivial bound | none | **none** |

**Arithmetic families `BF-01`–`BF-27`.**

| ID | Family | full / simple / disjunctive / discrepancy / digit law (current record) | Phase 39 touch point | Status change |
|---|---|---|---|---|
| BF-01 | Stoneham numbers and their polynomial images | normal / simply normal / disjunctive / zero (normal) / exact law | M1: reciprocal of α(2,3) (open-frontier item "rational functions such as 1/α"): cubic correction cannot be absorbed in the quadratic comparison (GF-226) | **none** |
| BF-02 | Parameter-two Stoneham polynomials | partial / partial / partial / partial / partial | none | **none** |
| BF-03 | Mixed-prime Stoneham products | open / open / partial / D⁺ < 1 / partial | none | **none** |
| BF-04 | Signed Stoneham shells | classified / partial / partial / classified / partial | none | **none** |
| BF-05 | Finite combinations of Stoneham-type components | classified / partial / partial / partial / partial | L1, L2, H packets: dense alphabet realises every equal pair (representation-universal, BA-104 draft); sparse and two-prime families exclude equal interior pairs; rational packet theorem extends GF-211 (GF-219, GF-226) | **none** |
| BF-06 | Localized logarithms and polylogarithms | classified / partial / partial / classified / partial | none | **none** |
| BF-07 | Masked supports and polynomial weights | partial / partial / partial / partial / partial | none | **none** |
| BF-08 | Powers of Euler's product | partial / partial / partial / partial / partial | none | **none** |
| BF-09 | Rational scalings of Euler powers | partial / partial / partial / partial / partial | none | **none** |
| BF-10 | Normal reciprocals of kernel elements | classified / partial / partial / partial / partial | M1 (reciprocals of Stoneham-type elements): no change to the reciprocal spectrum | **none** |
| BF-11 | Binary quadratic-form theta values | nonnormal / not simply normal / partial / maximal K_b / exact law | none | **none** |
| BF-12 | Integer-coefficient weight-one modular forms | nonnormal / partial / open / maximal K_b / partial | none | **none** |
| BF-13 | Higher-weight modular values and theta powers | open / open / open / open / open | none | **none** |
| BF-14 | Partition generating function | open / open / open / open / open | none | **none** |
| BF-15 | Multiplicative Lambert series | nonnormal / not simply normal / disjunctive / maximal K_b / exact law | none | **none** |
| BF-16 | Even-order character Lambert series and q-digamma reflections | nonnormal / partial / partial / maximal K_b / partial | none | **none** |
| BF-17 | Odd-order character Lambert series | partial / partial / partial / partial / partial | none | **none** |
| BF-18 | Erdős–Borwein-type divisor series | partial / partial / partial / partial / partial | A, B, C: quantitative D⁺ bounds, E_+(2^k) threshold 16, bases 64/128 (GF-222–GF-224) | **none** |
| BF-19 | Valuation-weighted power schedules | partial / partial / partial / partial / partial | M2: weighted cube C_1(3)³, structural limits (GF-226, BA-103 draft) | **none** |
| BF-20 | All-prime protected-pole algebras | normal / simply normal / disjunctive / zero (normal) / exact law | none | **none** |
| BF-21 | Lacunary 0–1 series | nonnormal / not simply normal / non-disjunctive / maximal K_b / exact law | none | **none** |
| BF-22 | Algebraic irrationals | open / open / open / open / open | K4: Newton orbits for √2, φ, plastic number (GF-225) | **none** |
| BF-23 | Logarithms of rationals | open / open / open / open / open | Tracks E–I (GF-214–GF-221) and J3–J4: denominator frontier, heads, entropy-rank, packets | **none** |
| BF-24 | BBP-type polylogarithmic constants | open / open / open / open / open | J1, J2: order-two π² fibre, mixed-order uniformity (GF-225) | **none** |
| BF-25 | Prescribed-discrepancy synthetic expansions | classified / partial / partial / classified / partial | none | **none** |
| BF-26 | Dense arithmetic Lambert series in power-of-two and aligned bases | partial / partial / partial / partial / partial | A, B, C: same as BF-18 plus E*(2), E(2^k), E_+(2^k), E_+(8) (GF-222–GF-224) | **none** |
| BF-27 | Mahler m-ary partition reciprocals Y_{b,m} (m ≥ 3) | nonnormal / not simply normal / open / maximal K_b / exact law | none | **none** |


## 5. Mechanical validation of the drafts (what was run and what it showed)

All checks ran on the drafts exactly as they appear in §6 and §7 (the validation script extracts the fenced `toml` blocks from this file). The repository checkout was not modified: the repository-level validators were run in a **scratch copy** of the repository to which the drafts were appended.

| # | Check | Result |
|---|---|---|
| 1 | `tomllib.loads` on the §6 block and the §7 block, extracted from this file | Parses: 13 `[[result]]` records (GF-214–GF-226) and 13 `[[barrier]]` records (BA-92–BA-104) |
| 2 | Key check of the §6 records against [docs/registry/SCHEMA.md](../../docs/registry/SCHEMA.md): only schema keys, required keys present, `status = "paper"`, every scope contains "not independent human peer review" | Pass |
| 3 | Scratch copy of the repository with §6 appended to `docs/registry/GF.toml`, §7 appended to `docs/atlas/barriers.toml`, `[meta] record_count` raised from 91 to 104 and the `BA-\d\d` identifier regex widened (see §5.1) | `scripts/phase29_constraint_synthesis.py` exits 0: 104 barrier records, 10235 exact assertions, 0 floats, 0 failures |
| 4 | Same scratch copy with this file at `notes/phase39/w2-synthesis-literature-sonnet.md`: `python3 scripts/portal.py build`, then `check` | Both exit 0: "Portal verified: 406 registered results" (393 before the drafts, plus 13), all Markdown links, anchors, identifiers, topics and figures resolve |
| 5 | Same scratch copy: `scripts/phase38_validate_inventory.py` | **Fails by design** until the representation graph is regenerated: it reports "barrier BA-92 … BA-104 from the atlas has no node" (and the registry nodes for GF-214–GF-226) |
| 6 | Unmodified repository checkout | No file other than this note was changed; the validators above were never run against the repository with the drafts applied |

Check 3 required two changes to scripts and data that this note does not make in the repository: the regex, and the `record_count` metadata field.

### 5.1 Integration blockers found by the exercise

1. **Barrier identifiers above BA-99.** `scripts/phase29_constraint_synthesis.py` line 251 requires `re.fullmatch(r"BA-\d\d", v)`; `scripts/phase38_validate_inventory.py` lines 51 and 53 use `BA-\d{2}`. With the drafts appended and **no** change, the atlas validator fails at BA-100. Changing the first regex to `BA-\d{2,3}` (verified in the scratch copy) makes the atlas validator pass with 104 records. The inventory validator additionally needs graph nodes for every new record, so it cannot pass until the representation graph and `coverage-manifest.toml` are regenerated (integration work). If the Coordinator prefers not to touch validators, **BA-92–BA-99 can be integrated as they stand and BA-100–BA-104 deferred**.
2. **`[meta] record_count`** in `docs/atlas/barriers.toml` must be raised from 91 to the new record count (checked by the same validator, line 234).
3. **Inventory graph.** `scripts/phase38_validate_inventory.py` requires a graph node for every atlas barrier and registry result; the graph and `coverage-manifest.toml` must be regenerated after registration (check 5 above).
4. **`related` may list only registry identifiers.** `portal.py check` rejected `BA-90` in a registry `related` list; the drafts therefore cite barriers only in prose (a first draft of this note had the error; it is fixed).

### 5.2 Reserved identifiers and placeholders

These are **reserved, not drafted** (no TOML is given because there is nothing yet to state honestly):

| Slot | Reserved ID range | Contents when it arrives | Gate |
|---|---|---|---|
| `W2-Lean` | GF-227–GF-229 | Any Phase 39 statement promoted to `lean` or `lean+paper` by Wave II (candidates: the finite-window entropy-rank inequality of GF-217 in the abstract form the Sonnet note judges clean enough for Lean; the q-adic unique-minimum criterion of GF-216 from kernel-verified CR-01; the weighted NAF normalisation inequality of GF-224) | `lake build`, `Audit.lean`, `leanchecker` on Hail |
| `W2-Utility` | GF-230 | Representation-synthesis toolbox extensions (the Phase 38 `research_tools.py synthesis` already has eight operations; candidate new operations: exact band-residue rate α/κ for a node list, Pareto table of (rate, depth, height), Hall/greedy bound for a matrix A) | Test corpus extended; exact arithmetic only |
| `W3-Lambert` | GF-231–GF-232 | Results of W3-1 (multi-scale E*(2) arc), W3-2 (E_+(8), bases 4–32) and W3-3 (E(8) LP re-run) after audit | Independent audit of the arc theorem; Hail replay |

## 6. Draft registry entries `GF-214`–`GF-226` (TOML-ready; not applied)

Format: [docs/registry/SCHEMA.md](../../docs/registry/SCHEMA.md). Each block uses exactly the keys `id`, `title`, `topic`, `status`, `statement`, `scope`, `proof`, `inputs`, `computation`, `related` (no `lean`, because no Phase 39 result has a new Lean declaration; no `principal`). Status is `paper` throughout: none of these results is kernel-verified, and no entry may be upgraded without a Lean declaration. Every scope states that cross-model review is not independent human peer review. Entry-level labels are stated in each `scope` (a few entries mix `Paper proof`, `Lean-supported paper proof`, `Finite certificate` and `Conditional` parts, which the scope separates).

```toml
[[result]]
id = "GF-214"
title = "Band-residue law, exact odd-denominator rate and rate–height law for finite logarithm identities"
topic = "classical"
status = "paper"
statement = "Let ln 2 = Σ a_i ln(1 + x_i) be a finite identity with distinct rational nodes 0 < |x_i| < 1 and rational coefficients, put s_j = Σ a_i x_i^j and P_M = Σ_{n ≤ M} (−1)^(n−1) s_n / n, and let a prime p be odd, coprime to the common denominator of the nodes and coefficients, with p² > M. Then p P_M ≡ P_h (mod p) for h = ⌊M/p⌋, so v_p(den P_M) = 1 exactly when P_h ≢ 0 (mod p); in particular s_1 = … = s_r = 0 cancels every such prime in (M/(r + 1), M] above √M. With α = Σ over h with P_h ≠ 0 of 1/(h(h + 1)), the good-prime part of den P_M has logarithm αM + o(M), α is a positive rational found by finite search, α ≤ 1/(r + 1) when r moments vanish, and the odd-denominator rate is α/κ nats per bit of absolute precision with κ = log₂(1/max|x_i|). An identity on n nodes cannot have n + 1 consecutive vanishing bands (so α ≥ 1/(n + 1)²), r vanishing moments need at least r + 1 nodes with equality attained for every r, and K vanishing moments force ℓ¹ height at least (K + 1)(1 − ξ) ln 2 · ξ^(−(K+1)) with ξ = max|x_i|."
scope = "Paper proof using the prime number theorem (External input). Independent derivations by W1-E-Sol and W1-EF-Sonnet agree on all rates (Taylor 1, CC-01 1/2, I3 0.2263 and I5 0.1976 per digit at their cutoffs). The Frobenius congruence p S_M ≡ S_(⌊M/p⌋) and the fixed-schedule mechanism are prior work (GF-60, GF-72); the new content is the rational-node extension, the exact rate formula α/κ, the rate–height law and the minimal-support statement. A frontier-changing odd rate only: it gives no digit information, no irrationality exponent, and no statement about the normality of ln 2. Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-moment-logs-sol.md", "notes/phase39/w1-frontier-escape-sonnet.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["Prime number theorem.", "Bang–Zsigmondy primitive prime divisor theorem (Bang 1886, Zsigmondy 1892) for the pure minus-sign alphabet remark."]
computation = ["scripts/phase39_moment_logs_sol.py", "scripts/phase39_frontier_escape_sonnet.py"]
related = ["GF-60", "GF-72", "GF-206", "GF-207", "CC-01", "CC-02", "CC-50"]

[[result]]
id = "GF-215"
title = "Explicit moment-cancelling logarithm identities and a growing-order family"
topic = "classical"
status = "paper"
statement = "The identity 2 = (63/64)^44 (15/16)^(−2) (35/32)^2 (7/8)^(−46) (9/8)^(−43) has s_1 = 0 and all later Taylor bands positive, hence exact odd-denominator rate 1/6 nats per bit and limsup of shifted radix depth per bit equal to 1; both strictly improve the common-cutoff controls I3 and I5. Three-smooth S-unit identities with K = 1, 2, 3 vanishing moments exist, for example ln 2 = −22 ln(3/4) − 19 ln(9/8) + 20 ln(27/32) (K = 1), with exact rates 1/4, 1/6, 1/8 per digit at ξ = 1/4. For every r there is an identity on exactly r + 1 nodes, and a growing-order family with auxiliary nodes of modulus at most 1/4 gives, on the schedule r = ⌊N^(1/12)⌋, an odd denominator of logarithm O(N^(11/12)) and Ω(N^(3/4)), radix depth Θ(rN), numerator size Θ(N^(13/12)) bits and coefficient height O(r³) bits. A fixed dyadic common-cutoff identity with r ≥ 1 pays positive radix depth (K₂ ≥ κ, equality only on the nodes ±2^(−K₂))."
scope = "Paper proof; each identity is certified by an exact unique-factorisation check (Finite certificate). Nonsingularity of the S-unit system for K ≥ 4 is open. Odd cost is paid for by 2-adic depth and height (measured depth 3P to 4.5P at K = 2, 3 for common cutoff P), so combined cost is not reduced; the identities leave class R of BA-80 and the regroupings of BA-81 but violate the node alphabet of the fixed-prime templates (BA-97 draft). They give no new irrationality exponent: the CC-50 inequality applies, and the block-model hypotheses of AC-01 and LS-01 fail. Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-moment-logs-sol.md", "notes/phase39/w1-frontier-escape-sonnet.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["Prime number theorem.", "Finite irrationality exponent of ln 2 (External input) only for the CC-50 comparison."]
computation = ["scripts/phase39_moment_logs_sol.py", "scripts/phase39_frontier_escape_sonnet.py"]
related = ["GF-214", "GF-60", "GF-72", "GF-206", "CC-01", "CC-02", "CC-50", "AC-01", "LS-01"]

[[result]]
id = "GF-216"
title = "q-adic unique-minimum normality criterion, protected-prime ray heads and native ternary heads of ln 2"
topic = "resonance"
status = "paper"
statement = "Let b ≥ 2, let p be an odd prime not dividing b, and let T_m = Σ_{j ≥ 0} 1/(m p^j b^(m p^j)) be the CR-01 rays. If M is a finite set of indices prime to p, a_m are rational, and for some prime q ≠ p the valuation v_q(a_m/m) attains its minimum over M at exactly one index, then Σ_{m ∈ M} a_m T_m is normal in base b. Consequently every Bertrand block, every prime-cutoff block and every ordered head F_K^(p) of the CR-07 decomposition is normal in base b for every odd p ∤ b, and in base 3 with p = 5 one has ln 2 = 2 Σ_{m odd, 5 ∤ m} T_m^(3,5) with every ordered head normal. Selective CRT with protected prime 3 is exactly the CR-07 ray decomposition; non-nested heads for different p cluster or separate and none produces a small tail under the moving-cutoff equivalence."
scope = "Paper proof from CR-01 (Kernel-verified) as input; the 2-adic argument of GF-199 is generalised to every prime q. Finite certificates: block witnesses exist for all 19,199 blocks with K′ ≤ 240 and all 16,272 gap-regime blocks with K′ ≤ 5000, and 994 native ternary blocks. The statements concern heads and blocks in the stated radix, not the binary orbit of ln 2: no normality, dimension bound or D⁺ < 1 for ln 2 follows, and no representation compatible with these templates has a frontier-changing odd rate (GF-215, BA-97 draft). Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-frontier-escape-sonnet.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["CR-01 criterion (kernel-verified in this repository)."]
computation = ["scripts/phase39_frontier_escape_sonnet.py"]
related = ["CR-01", "CR-07", "GF-199", "GF-200", "GF-203", "GF-215"]

[[result]]
id = "GF-217"
title = "General entropy-rank theorem, Hall and matroid forms, and exact equality classification"
topic = "discrepancy"
status = "paper"
statement = "Let x = y_i + z_i for i = 1, …, m in base b and let A be an integer r × m matrix with zero row sums. For every start set W, window length L and row subset K, the joint-window entropy of the rows (Ay)_K is at most the entropy of z_σ(K) plus the sum over k in K of log of the ℓ¹ norm of row a_k. Asymptotically, if Ay is jointly uniform then the sum of Dim z_i is at least r; more precisely for every V ⊆ {1, …, m} the sum over V of Dim z_i is at least r − rk_A(V^c), and for every weight θ ≥ 0 the sum of θ_i Dim z_i is at least the minimum of θ(B) over bases B of the column matroid M(A). For every full-rank A the equality sum Dim z_i = r is attained with all heads normal, and for b-regular A every rational point of the base polytope is attained. Linear independence of the rows of A does not give joint uniformity: in base 5 there is a normal u with v = 2u digitwise such that u, v and every c₁u + c₂v with c₁ + 2c₂ ≢ 0 (mod 5) are normal while u + 2v has digits in {0, 1, 2}."
scope = "Paper proof with Finite certificates (960 finite-window cases, 283,992 exact checks in the verifier). No novelty is claimed for the carry lemma or the first inequality: they restate the multi-operand carry argument of GF-197 and, in orbit-entropy form, Bergelson–Downarowicz arXiv:2506.12929 Proposition 4.9 with Kamae's upper inequality (unrefereed preprint; statement read only partially by the Phase 38 audit). Local value claimed: the row-subset accounting, the Hall form, the weighted greedy form and the equality classification. Irrational profiles are not treated. It proves nothing about normality or dimension of any named constant. Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-entropy-rank-sonnet.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["Block-entropy characterisation of finite-state dimension (Dai–Lathrop–Lutz–Mayordomo 2004; Bourke–Hitchcock–Vinodchandran 2005).", "Bergelson–Downarowicz arXiv:2506.12929 (unrefereed preprint) and Kamae 1973 for the comparison only.", "Weyl criterion; Edmonds greedy algorithm for the matroid form."]
computation = ["scripts/phase39_entropy_rank_sonnet.py"]
related = ["GF-197", "GF-199", "GF-200", "GF-202", "GF-198"]

[[result]]
id = "GF-218"
title = "Slice heads, Walsh families, quotient geometry of normality-preserving classes and the cyclic-tiling barrier"
topic = "discrepancy"
status = "paper"
statement = "Let (u, v) be jointly normal in base b, let S_1, …, S_n be subsets of Z/P, and put y_i = u + v restricted to the positions in S_i. Every y_i is normal and d_b(y_i, y_j) = Dim_FS(y_i − y_j) = |S_i Δ S_j| / P exactly, so the quotient (ℝ/𝒟_b, d_b) contains an isometric copy of every normalised Hamming cube and its realised distance matrices include the cut cone of total mass at most 1. The Walsh family gives 2^k normal heads with all pairwise distances 1/2, and disjoint sets S_i of density δ/2 give ⌊2/δ⌋ normal heads with pairwise cost δ within δ/2 of the centre u, so the packing threshold of GF-199 is attained. The quotient is not totally bounded; d_b(x, 𝒩_b) ≥ 1 − dim x; and a d_b-Cauchy sequence with a uniform window profile converges. For digit-set heads built from i.i.d. base-B blocks with |A_i| = √B, a tiling pair gives a normal difference, but at most two digit sets are pairwise tiling in Z/B for every B."
scope = "Paper proof with Finite certificates (slice metric, Walsh family, tiling scans). Separability failure of the quotient is argued only in outline (generic-v lemma). Completeness of the quotient, the question whether the multiplier ring of 𝒟_b is larger than ℚ, and three or more reals of dimension 1/2 with pairwise normal differences by a non-tiling mechanism are open. Uses the progression invariance of normality (Niven–Zuckerman, Wall). Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-entropy-rank-sonnet.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["Progression invariance of normality (Niven–Zuckerman, Wall).", "Rauzy and Bergelson–Downarowicz characterisation of 𝒟_b (unrefereed preprint arXiv:2506.12929).", "Cyclotomic and DFT facts on tilings of cyclic groups (Coven–Meyerowitz, Newman, Sands) for the barrier only."]
computation = ["scripts/phase39_entropy_rank_sonnet.py"]
related = ["GF-198", "GF-199", "GF-217", "OP-05"]

[[result]]
id = "GF-219"
title = "Rational-coefficient entropy transfer, deficit theorem and the rational packet discrepancy theorem"
topic = "discrepancy"
status = "paper"
statement = "For z = Σ c_m b^(−m) with rational c_m, the window of z is within three candidates of a function of the c-window of length L + K₀ and the leading digits of the past phase, so |Dim z − Ψ(c)| is at most a window-entropy functional ĥ(c); for b-adic delay lattices c_m = a_m/(D b^(k_m)) with bounded numerators and bounded collision multiplicity, Dim z ≤ ĥ(c′)/log b. If ρ independent rational relations Mw = R hold among k reals then Dim_J(w) ≤ k − ρ + Dim_J(R), and circuits have Dim_J = k − 1. Rational packet theorem: place bounded rational periodic coefficients with denominators q_jk in the packets l² ≤ n < (l + 1)² (type (j, k) = (v₂(l), v₃(l))), add a centred residue at the last position of each packet so completed packets lie in b^(−e)ℤ, and suppose B = Σ √(q_jk P_jk) 2^(−j/2) 3^(−k/2) < ∞. Then Dim_FS(z; b) = 0 and D_N(y + z; b) = O((log N)^(−1/2)) whenever D_N(y; b) = O(N^(−κ))."
scope = "Paper proof with Finite certificates (2,160 phase-formula cases; packet resets and past phases in the Sol verifier). The packet theorem extends GF-211 (full support, unbounded off-radix denominators) and rests on a Haar second-moment bound plus Cauchy–Schwarz over labels; the representative-budget route is vacuous for CR-07 tails (BA-100 draft). It certifies discrepancy transfer from a head with polynomial prefix discrepancy only and gives no statement about a classical constant. Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-entropy-rank-sonnet.md", "notes/phase39/w1-partitions-states-sol.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["Block-entropy characterisation of finite-state dimension.", "Lévy and Jessen–Wintner atomlessness criterion (used in the entropy-rank note)."]
computation = ["scripts/phase39_entropy_rank_sonnet.py", "scripts/phase39_partitions_states_sol.py"]
related = ["GF-211", "GF-203", "GF-200", "GF-217", "GF-218"]

[[result]]
id = "GF-220"
title = "Ray transducer state law, sparse CRT release rule, linear-height obstruction and protected-prime localisation"
topic = "classical"
status = "paper"
statement = "For odd d ≥ 3 on the ray m_j = d 2^j of the series with terms 1/(m 2^m), let u_0 = 1 and let u_(j+1) be the centred residue of 2^(m_j + 1) u_j + 1 modulo d. The release at 2 m_j equals A_(d,j)/2^(2 m_j + j + 1) with A_(d,j) an integer, vanishes exactly when u_j = 0, and has the sign of u_j; the state sequence is eventually periodic with an exact affine-cycle law giving the mass of every set of states, and on rays d = 2^(2^a) − 1 some states have |u_j| ≥ d/4 − 1. The sparse CRT rule prescribes all p-primary residues by ρ_(N,p) = p^k P_N mod p^k, changes at most 1 + ω_odd(N) coordinates per release, has support in (N/2, N] of size at most π(N) − 1, and exhibits a linear-height obstruction on a fixed band of primes when only one coordinate per prime is allowed in the late window. Localisation: for a finite prime set S containing the primes of b, h > 1 supported on S and periodic rational weights w with h ≡ 1 (mod R), every ray n = d h^j of the series Σ w(n) b^(−n)/n^s has a finite-block partition with block sums in ℤ[1/S] and exact valuations v_p = v_p(w(d)) − s(v_p(d) + J v_p(h)) − d h^J v_p(b) at each p dividing h."
scope = "Paper proof with Finite certificates on the ranges reported by the verifier. The release locality formula refines GF-203; the protected-prime partitions concern the original series terms (including (2 log 2 + arctan(1/2))/5 and four original BBP slots with several protected primes), not full BBP rows. The statements identify exact rational orbit axes only: cutoff-weighted sign and zero laws over growing odd parts, a joint real phase law, the optimal global height and classical digit distribution are open. Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-partitions-states-sol.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["Chinese remainder theorem and elementary modular arithmetic only."]
computation = ["scripts/phase39_partitions_states_sol.py"]
related = ["GF-203", "GF-204", "GF-205", "GF-207", "GF-221"]

[[result]]
id = "GF-221"
title = "A simultaneous subexponential deadline for positive dyadic partitions of the series Σ 1/(n 2^n)"
topic = "classical"
status = "paper"
statement = "There is a partition of the chronological indices of Σ_{n ≥ 1} 1/(n 2^n) into finite groups with positive coefficients one, each with a dyadic-rational sum, such that M_N, the maximal index of any group meeting {1, …, N}, satisfies M_N ≤ 2^(O(N/log log N)). The construction works on each ray n = d 2^i with d odd, using the units r_i(d) = 2^(−d 2^i − i) mod d, a triple-collision estimate for orders modulo large divisors, and a subset-sum filling theorem in finite abelian groups; the GF-204 lower bound M_N ≥ (1 − o(1)) N log₂ N applies to this partition."
scope = "Paper proof using an external additive-combinatorial input: the DeVos–Goddyn–Mohar–Šámal subset-sum theorem in the trivial-stabiliser case (the note cites it as Theorem 1.6; the preprint and Acta Arithmetica abstracts label the main theorem 1.5, so the numbering must be checked before citation). A polynomial deadline is open, as is a ray-only route beyond slabs of length of order log log d. Positive-partition deadline only: no digit statement about ln 2 follows. Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-partitions-states-sol.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["DeVos–Goddyn–Mohar–Šámal, A quadratic lower bound for subset sums, Acta Arithmetica 129 (2007) (finite abelian group subset-sum bound; theorem number to be verified).", "Elementary orders of 2 modulo integers."]
computation = ["scripts/phase39_partitions_states_sol.py"]
related = ["GF-204", "GF-203", "GF-220"]

[[result]]
id = "GF-222"
title = "Physical-column bounds, discrepancy gap and carry sign structure for the critical squarefree Lambert series E*(2)"
topic = "classical"
status = "paper"
statement = "For x = E*(2) = Σ_{n ≥ 1} 2^(ω(n) − n): the doubling orbit satisfies D⁺(x; 2) ≤ 1 − 968/10^9 and min(f⁻_01, f⁻_10) ≥ 484/10^9; mixed completed words of lengths 8,080 and 44,080 have lower prefix frequency at least 0.00036 and 0.0427; width-75,559,408 and 100,745,840 carry truncations have mean error below 0.013 and 0.009; the raw void frequency has lower limit above 0.0000465, Pr(A_j ≥ 2) has lower limit above 190/10^9 and E (A_j − 128)₊ is below 0.0000223; the family of completed words 1 0^g 1 with 1 ≤ g < 2^22 has combined lower frequency above 253/10^9. For every K, s ≥ 1 there are s consecutive disjoint blocks of fixed width each containing a true raw pile of size at least K with positive lower prefix frequency. Independently, the carry mean κ satisfies κ ≥ E⌊S_w⌋ for every w with no recovery term, and for every H with nonconstant-word lower density δ_H one has D⁺(x; 2) ≤ 1 − min over s ≥ 2 of ((s − 1) δ_H/(H − 1) + 2^(−s−2))."
scope = "Paper proof with Finite certificates; the comparison input is the Gaussian falling-moment and CRT comparison of Phase 38 (classical Mertens-type estimates and the prime-factorisation limit law as External input). Poisson reference-law values of the Sonnet note (κ ≥ 0.514005169, so f₁ ≈ 0.486) are a model heuristic, not a theorem about E*(2). Not established: κ versus 1/2, simple binary normality or nonnormality, completed words 11 and 101 at late positions, exact isolated piles of sizes three and five, and positive lower finite-state dimension. Sol and Sonnet inputs are compatible (Sonnet's near-optimality claim for the arc constant refers to the Phase 38 input δ = 0.028744339 at H = 2^31 only); applying the Sonnet multi-scale bound to the Sol input δ_44080 ≥ 0.0427 gives an arithmetic consequence of about 1.7 × 10^(−5) recorded in the Phase 39 synthesis note, which awaits Wave III audit. Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-critical-squarefree-sol.md", "notes/phase39/w1-squarefree-closure-sonnet.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["Mertens-type estimates and the prime-factorisation limit law.", "Phase 38 Gaussian falling-moment and CRT comparison (GF-210)."]
computation = ["scripts/phase39_critical_squarefree_sol.py", "scripts/phase39_squarefree_closure_sonnet.py"]
related = ["GF-210", "GF-180", "GF-189", "GF-135"]

[[result]]
id = "GF-223"
title = "Visible-footprint occupancy bounds, stationary-LP barrier measures and carry bounds for ordinary Lambert series E(2^k)"
topic = "classical"
status = "paper"
statement = "For k ≥ 2 let E(2^k) = Σ_{n ≥ 1} 1/(2^(kn) − 1). Using the complete visible bit profile of each source as a union of intervals, the extreme discrepancy of the doubling orbit satisfies D⁺(E(4); 2) ≤ 0.874018518, D⁺(E(8); 2) ≤ 0.815685117 and D⁺(E(16); 2) ≤ 0.797686552 (so E(16) < 0.80), improving the Phase 38 values 0.878996330, 0.821966245 and 0.805660805; every cluster value of the carry mean of E(4) lies in [3.245 × 10^(−18), 0.645875130]. The simultaneous multi-width capped-run LP gives nothing beyond the best single width G*, and with the Phase 38 occupancy floors the raw-level barrier measures have discrepancy at least 0.870930, 0.810305 and 0.790312, so the Phase 38 floors alone cannot give D⁺(E(4); 2) < 0.85 or D⁺(E(8); 2) < 0.80, while E(16) < 0.80 was not excluded. For k ≥ 3 the first-digit frequency satisfies f₁ = ρ − c̄ with ρ = C/k < 1/2, and for k = 2 binary simple normality is equivalent to c̄ = (C − 1)/2 ≈ 0.16955; no criterion built from finitely many word frequencies, finite-window conditional entropies or fixed-scale collision sums forces positive entropy."
scope = "Paper proof; the numerical values are outward-rounded Finite certificates computed from the paper inequalities (exact rational replay). The arithmetic comparisons use weighted and reciprocal-prime Mertens estimates and the prime-factorisation limit law as External input; the finite nonnegative carry recurrence is kernel-verified (CarryClosure.lean). The Sonnet barrier is relative to the Phase 38 floors and is not a statement about the Sol floors: re-running it with the Phase 39 occupancy floors is a Wave III task. D⁺(E(4); 2) < 0.85 and D⁺(E(8); 2) < 0.80 remain open, as do positive lower finite-state dimension and binary simple normality for E(2), E(4). Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-ordinary-lambert-sol.md", "notes/phase39/w1-ordinary-stationary-sonnet.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["Weighted and reciprocal-prime Mertens estimates.", "Prime-factorisation limit law for the popcount mean (Phase 24 and Phase 37)."]
computation = ["scripts/phase39_ordinary_lambert_sol.py", "scripts/phase39_ordinary_stationary_sonnet.py"]
related = ["GF-210", "GF-136", "GF-36", "GF-222"]

[[result]]
id = "GF-224"
title = "Position-weighted radix floors: E_+(8) in bases 64 and 128 and binary nonnormality of E_+(2^k) for k ≥ 16"
topic = "classical"
status = "paper"
statement = "Let E_+(Q) = Σ_{n ≥ 1} 1/(Q^n + 1). For positive period-ℓ weights with w_(i+1) ≤ 2 w_i cyclically, normalisation of signed digits does not increase weighted cost, and the weighted NAF block floors are 19/64 in base 32, 49/160 in base 64 and 119/384 in base 128, against arithmetic cost bounds 0.298741913, 0.299789039 and 0.300487124. Hence ordinary E_+(8) is simply nonnormal in bases 64 and 128 (every prefix-limit digit marginal is at total variation distance at least 0.012921922 and 0.018817419 from uniform) and, with the Phase 38 result, in every base 2^ℓ with ℓ ≥ 6. Ordinary E_+(2^k) is simply nonnormal in binary for every k ≥ 16; at k = 16 the lower zero frequency is at least 0.500169014 and the one-frequency enclosure is [0.197430484, 0.499830986]. At squarefree stretch 14 the enclosure of the zero frequency improves to at least 0.491506362 but the squarefree threshold stays 15."
scope = "Paper proof with Finite certificates (exact weighted block recursions and arithmetic convolutions). External input: Halász's mean-value theorem for the odd-mark phase equidistribution, Dirichlet's theorem on primes in progressions, and Mertens estimates. Base 32 would need a further normalised saving of 0.001866913; bases 4, 8, 16 and 32 for E_+(8) remain open, as do binary simple normality of E_+(2^k) for k ≤ 15 and of E_+*(2^k) for k ≤ 14. The fixed-window tolerances at stretches 1 and 2 (total variation 0.009154495 and 0.056758946 for ordinary, 0.026423320 and 0.076125399 for squarefree) are Conditional comparisons with explicit model bounds; the arithmetic window law is Open. No benchmark status changes. Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-signed-lambert-sol.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["Halász mean-value theorem for multiplicative functions.", "Dirichlet's theorem on primes in arithmetic progressions.", "Mertens-type estimates."]
computation = ["scripts/phase39_signed_lambert_sol.py"]
related = ["GF-209", "GF-188", "GF-191", "GF-65", "GF-44"]

[[result]]
id = "GF-225"
title = "Order-two π² fibre, mixed-order joint uniformity, Euler constant and exponential Padé shells, Cahen and Newton orbits"
topic = "classical"
status = "paper"
statement = "J1: at (L, b) = (24, 4096) the vectors A and B built from the hexadecimal order-two formula and the dilogarithm ladder satisfy C_2(A) = C_2(B) = π²; their rational fibre is (1 − u)A + uB; for u ≠ 1 every large prime in (12N, 24N] has pole order two (log denominator 24N + o(N)) while at u = 1 the band vanishes and (6N, 12N] retains pole order two (12N + o(N)). J2: for a radix b, stride L and finitely many distinct primes p_i not dividing b, the tuple of the ray series X_(i,s) over any finite collection of distinct pairs (ray i, positive order s) is jointly uniform. K1: with R(X) = (D(X)/X + 1)/2 for the divisor summatory function D one has 2R(X) − R(X²) = γ + O(X^(−1/2)) with denominator dividing 2X²; the Brent–McMillan quotient approximant G_n of γ at n = 2^m has G_n − γ = Θ(e^(−4n)), denominator logarithm 16 n ln n + O(n) and a simple pole at every prime K/2 < p ≤ K whose finite-field sum is nonzero. K2: for the exponential Padé polynomials Q_n and a prime p not dividing x, Q_n(x) ≡ (−x)^(n−s) Q_s(x) (mod p) with s = min(r, p − 1 − r), r = n mod p, and P_n Q_(n−1) − P_(n−1) Q_n = 2(−1)^(n−1) x^(2n−1). K3–K4: Cahen's constant equals Σ over even j of 1/s_j for the Sylvester-type sequence s_(k+1) = s_k² − s_k + 1, every fixed S-unit denominator set admits only finitely many Legendre-quality approximations of it, and the Newton orbit of the plastic number from 31/23 has reduced denominator of logarithm Θ(3^n) and negative log error Θ(2^n), so its approximation exponent relative to the denominator tends to zero, while the √2 and golden-ratio Newton orbits keep primitive norm-one pairs with error of order c^(−2)."
scope = "Mixed labels. J1, K1, K2, K3–K4 are Paper proofs, with a Finite certificate for the Gaussian logarithm and arctangent search of J3–J4 (306,880 candidates, no transfer obtained) and 72 poles of R_n for 1 ≤ n ≤ 12. J2 is a Lean-supported paper proof resting on the kernel-verified fixed-support orbit estimate (SmoothOrbit.lean). External inputs: the BBP formulas (Bailey–Borwein–Plouffe 1997), Broadhurst's order-three formula, the prime number theorem, the Brent–McMillan identity and the Cahen continued fraction. A uniform height estimate for digit transfer from the γ quotient shell, an infinite residue-selected Padé subfamily, equality problems for higher-order slot arrays and any digit statement for the constants are open. No benchmark status changes. Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-classical-general-sol.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["Bailey–Borwein–Plouffe 1997 hexadecimal formulas; Broadhurst arXiv:math/9803067.", "Brent–McMillan identity for γ; Sondow integral identity.", "Cahen continued fraction (Davison–Shallit 1991).", "Prime number theorem."]
computation = ["scripts/phase39_classical_general_sol.py"]
related = ["GF-207", "GF-208", "GF-193", "GF-195", "GF-196"]

[[result]]
id = "GF-226"
title = "Dense cyclotomic seed alphabet with equal dimensions, two-prime NN cells, individual cap-two windows and the cubic correction"
topic = "resonance"
status = "paper"
statement = "L1: in base 2 with p = 3 let a_k = Σ_{j ≥ 0} 3^(−j) 2^(−2k 3^j) for k ≥ 1 with 3 ∤ k. For coefficients c_k in {0, …, K} the set of values Σ c_k a_k is the whole interval [0, K Σ a_k] when K ≥ 13 and has gaps accumulating at zero for 1 ≤ K ≤ 12; consequently every α in (0, 1) is realised, with Dim_FS = dim_FS = α, by a bounded-coefficient combination of these rays. L2: for one or two odd primes with bounded integer weights on sparse seeds (N^(o(1)) seeds up to N), the prefix word frequencies are (1 − ζ_N) b^(−|w|) + ζ_N ν[w] + o(1) with an explicit resonance integral ζ_N, in cells where both denominators have order N the orbit is Haar in the macroscopic count, and the sparse families have no interior equal-dimension pair. L3: on the selected cap-two field the maximal discrepancy over windows of prescribed length M satisfies M D_T(M) ≥ min(M, L − q + 1) − M b^(−q) with L = (1/2) log_b T − O(log log log T), giving a logarithmic lower bound for L ≤ M ≤ T^θ with θ < 1/2. M1–M3: the cubic correction on the reciprocal Stoneham packet cannot be absorbed in the quadratic comparison (some prefix error at least 1/√2 − o(1)); weighted cube supports have unbounded gaps by Ghidelli's theorem, but the exact local obstruction m ≢ 4, 5 (mod 9) limits direct CRT blocks to length two and a first-moment CRT strategy over K offsets needs a modulus of logarithm Ω(K² log K); cubic-character signs cancel at every prescribed split-prime count, uniformly with error O_D(X (log X)^(−1/3))."
scope = "Mixed labels. L1 and L3 and M1 are Paper proofs; L2 is a Lean-supported paper proof resting on SmoothOrbit.lean; M2 uses Ghidelli's gap theorem and M3 Selberg–Delange as External input. L1 is an existence result for representations: it says only that the dense seed alphabet is representation-universal on an interval (BA-104 draft) and is consistent with BA-79, because equal interior dimensions remain impossible in the frozen and sparse regimes. L3 numerical onset is Conditional on the GF-179 calibration. Open: individual-window lower bounds up to T/4, square-root fluctuation lower bounds, the o(t) maximal prefix and diagonal Weyl estimates at the prescribed start in M1, irrationality of the weighted cube, signed isolation for the actual cubic stream and two-prime NN cancellation at both moduli of order N. Cross-model review is not independent human peer review."
proof = ["notes/phase39/w1-classical-general-sol.md", "notes/phase39/w2-synthesis-literature-sonnet.md"]
inputs = ["Ghidelli's gap theorem for sums of three nonnegative cubes (arXiv:1910.05070).", "Selberg–Delange method.", "Dirichlet's theorem on primes in progressions.", "Cauchy–Davenport inequality."]
computation = ["scripts/phase39_classical_general_sol.py"]
related = ["GF-211", "GF-212", "GF-179", "GF-187", "GF-191", "GF-55"]
```

## 7. Draft permanent barriers `BA-92`–`BA-104` (TOML-ready; not applied)

Format: [docs/atlas/BARRIERS_SCHEMA.md](../../docs/atlas/BARRIERS_SCHEMA.md): fourteen fields exactly, sequential identifiers, categories and evidence levels from the listed enums, every `registry_ids` entry an existing or drafted GF identifier (the drafted ones exist only after §6 is applied), every cited repository path existing on disk. `expansion_ids` is empty where no atlas expansion fits; existing records BA-77 and BA-79 do the same. BA-92 and BA-94 carry the evidence level `Finite certificate` because the exhibited measures are exact finite rational objects; the remaining records are `Paper proof`.

```toml
[[barrier]]
id = "BA-92"
name = "Raw-occupancy floors alone cannot certify D⁺ < 0.85 for E(4) or D⁺ < 0.80 for E(8)"
category = "information_limitation"
registry_ids = ["GF-223", "GF-210", "GF-136"]
expansion_ids = ["EA-15"]
benchmarks = ["BF-18", "BF-26"]
target_property = "Further strict improvement of the extreme discrepancy D⁺ of the doubling orbit of E(4) and E(8) beyond the Phase 38 values."
blocked_mechanism = "Any argument whose only arithmetic inputs are the stationary carry identity, the raw mean C/k per component and the certified capped raw-occupancy floors O_G of Phase 38, including simultaneous capped zero-run floors at several widths."
statement = "The multi-width run-mass linear program has the radial floors (r + 1) s* of Phase 38 as its exact optimum, so several widths give nothing beyond the best single width G*. There are explicit stationary measures consistent with the stationary carry identity, the raw mean and the Phase 38 floors whose doubling-orbit discrepancy is at least 0.870930 for E(4), 0.810305 for E(8) and 0.790312 for E(16); hence from those inputs alone D⁺(E(4); 2) < 0.85 and D⁺(E(8); 2) < 0.80 are impossible, while D⁺(E(16); 2) < 0.80 is not excluded."
witness_or_bound = "Barrier measures are mixtures of single-one words (f_11 = f_101 = 0) with discrepancy 0.870930, 0.810305, 0.790312; the Phase 38 digit-level bounds are within 2.9 × 10^(−11), 1.9 × 10^(−6), 7.6 × 10^(−6) of the digit-level optimum 0.8789963298, 0.8219643353, 0.8056531597. Phase 39 Sol bounds 0.874018518, 0.815685117, 0.797686552 lie above these barrier values."
bypass_conditions = "Floors on completed words 11, 101 or 000 (necessary floors tabulated in the Sonnet note), a floor on carry-mean excess beyond the immediate pairing bound, or new raw-occupancy floors that move the barrier; the Phase 39 visible-footprint floors raise the occupancy input and the barrier must be recomputed with them (Wave III)."
evidence_level = "Finite certificate"
lean_scope = "none (paper proof and exact rational replay; the finite nonnegative carry recurrence used is kernel-verified in NormalityChecker/CarryClosure.lean)"
sources = ["notes/phase39/w1-ordinary-stationary-sonnet.md", "scripts/phase39_ordinary_stationary_sonnet.py", "notes/phase39/w1-ordinary-lambert-sol.md"]

[[barrier]]
id = "BA-93"
name = "Finite-window word, entropy and collision statistics cannot force positive entropy: de Bruijn countermodels"
category = "information_limitation"
registry_ids = ["GF-223", "GF-222"]
expansion_ids = ["EA-15"]
benchmarks = ["BF-26"]
target_property = "Positive lower finite-state dimension (positive entropy rate) of E(2^k) or E*(2) from local statistics."
blocked_mechanism = "Any criterion built from finitely many word frequencies, finite-window conditional entropies, collision sums at a fixed scale or the XOR bridge."
statement = "The de Bruijn orbits B(2, m) satisfy every such criterion with exactly the Bernoulli(1/2) values at scale at most m and have entropy rate zero; hence no finite collection of fixed-scale word, conditional entropy or collision-sum bounds implies h > 0, and a positive information rate needs an input uniform over unbounded block widths."
witness_or_bound = "B(2, m) checked exactly for m ≤ 10; all word frequencies up to length m equal 2^(−length), conditional entropies equal log 2, entropy rate 0."
bypass_conditions = "A bound on completed-block collision sums or entropy at unbounded widths, uniform over prefix cluster laws (for example an exponential upper bound on the collision sum in upper prefix limit)."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; exact enumeration for m ≤ 10 in scripts/phase39_ordinary_stationary_sonnet.py)"
sources = ["notes/phase39/w1-ordinary-stationary-sonnet.md", "scripts/phase39_ordinary_stationary_sonnet.py", "notes/phase39/w1-critical-squarefree-sol.md"]

[[barrier]]
id = "BA-94"
name = "Critical squarefree carry κ = 1/2 is not decided by Poisson-near window laws, single-column laws or coarse stationary raw data"
category = "information_limitation"
registry_ids = ["GF-222", "GF-210", "GF-180"]
expansion_ids = ["EA-15"]
benchmarks = ["BF-26"]
target_property = "The sign of κ − 1/2 for the carry mean of E*(2), equivalently simple binary normality of E*(2)."
blocked_mechanism = "Total-variation comparison of the raw count law with the Poisson product at small widths, single-column marginals with mean, variance and CLT, and stationary raw processes constrained only by unit intensity, Gaussian long-window variance, fixed-fraction deviation bounds and exponential constant-word bounds."
statement = "There are exact rational mixtures of periodic processes with κ = 1/2 whose window laws are within total variation 0.0011 (width one), 0.0017 (width two) and 0.0173 (width three) of the Poisson-class product, and CLT-compatible mixtures of i.i.d. mean-one variance-one laws with κ = 1/2 at single-column distance 0.0676 from Poisson. There are also stationary nonnegative raw processes with unit intensity, long-window Gaussian variance one and exponential constant-word bounds whose carry mean is below, equal to or above 1/2, and a countable periodic mixture with geometric weights supporting every singleton word and arbitrarily long constant runs with zero entropy rate. Window laws within total variation 0.0013 to 0.0054 of Poisson at widths 5 to 8 would decide κ > 1/2 (a sufficient condition only)."
witness_or_bound = "Poisson reference κ ≥ 0.514005169 (model heuristic); thresholds η*(5) ≥ 0.001274363, η*(6) ≥ 0.003133846, η*(8) ≥ 0.004937472; periodic block words 0001, 000111, 001111 with carry laws (4/9, 4/9, 1/9), (3/5, 2/5, 0), (21/25, 3/25, 1/25); mixture of (0^m 1)^∞ with weights 2^(1−m)."
bypass_conditions = "Arithmetic window laws at width at least 5 within the stated total variation, a true-column joint estimate for simultaneous omitted-prime displacements at several tagged sources, or a unit-scale lower bound for E⌊S_w⌋ above 1/2."
evidence_level = "Finite certificate"
lean_scope = "none (paper proof and exact rational replay in scripts/phase39_squarefree_closure_sonnet.py and scripts/phase39_critical_squarefree_sol.py)"
sources = ["notes/phase39/w1-squarefree-closure-sonnet.md", "notes/phase39/w1-critical-squarefree-sol.md", "scripts/phase39_squarefree_closure_sonnet.py", "scripts/phase39_critical_squarefree_sol.py"]

[[barrier]]
id = "BA-95"
name = "Symmetric position-weighted termwise transfer fails at Lambert stretches one and two"
category = "proof_mechanism_limitation"
registry_ids = ["GF-224", "GF-209", "GF-65"]
expansion_ids = ["EA-15"]
benchmarks = ["BF-18", "BF-26"]
target_property = "Binary simple nonnormality of E_+(2^k) for k = 1, 2, and E_+(8) in bases 4, 8, 16 via weighted NAF block floors."
blocked_mechanism = "Periodic positive weights with w_(i+1) ≤ 2 w_i applied termwise to the canonical signed expansion of each source, compared with the sharp symmetric block floor κ_w(ℓ) of the uniform digit marginal."
statement = "At stretch k every normalised signed representation of one source has a unit at its least-bit column, so its normalised weighted cost is at least 3/(4k) (including ordinary sources), whereas κ_w(ℓ) ≤ 1/3 for every such weight system (greedy NAF of a uniform integer has nonzero-digit probabilities p_(i+1) = (1 − p_i)/2); since 3/4 > 1/3 and 3/8 > 1/3 the termwise transfer cannot give simple nonnormality at k = 1 and k = 2, and it first applies at k = 3 where the cost is at most 0.303977546 for unweighted NAF."
witness_or_bound = "Thresholds 3/(4k) = 3/4, 3/8, 1/4 against 1/3; weighted floors 19/64, 49/160, 119/384 and costs 0.298741913, 0.299789039, 0.300487124 at bases 32, 64, 128 (base 32 short by 0.001866913)."
bypass_conditions = "Non-termwise comparison using the joint window law (the fixed-window total-variation criteria of GF-224, Conditional), clustered-source compression as in GF-209, or the squarefree selector at k ≥ 15."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; Halász mean-value theorem and Dirichlet's theorem as external inputs; exact checks in scripts/phase39_signed_lambert_sol.py)"
sources = ["notes/phase39/w1-signed-lambert-sol.md", "scripts/phase39_signed_lambert_sol.py"]

[[barrier]]
id = "BA-96"
name = "Rate–height and radix-depth trade-off for moment-cancelling logarithm identities"
category = "actual_restriction"
registry_ids = ["GF-214", "GF-215", "GF-60", "GF-72"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-23"]
target_property = "Lowering the odd-denominator rate of finite logarithm identities for ln 2 below 1/2 without paying in height or 2-adic depth."
blocked_mechanism = "Finite rational-node identities ln 2 = Σ a_i ln(1 + x_i) at a common Taylor cutoff."
statement = "If the first K power sums vanish then the ℓ¹ coefficient height is at least (K + 1)(1 − ξ) ln 2 · ξ^(−(K+1)) with ξ = max|x_i|; an identity on n nodes cannot vanish on n + 1 consecutive bands, so the odd rate is at least 1/(n + 1)² per index; a fixed dyadic common-cutoff identity with at least one cancelled moment has positive limsup radix depth because K₂ ≥ κ with equality only on the nodes ±2^(−K₂). The certified instances pay measured 2-adic depth 3P to 4.5P (K = 2, 3) and ℓ¹ heights 61, 1125.6 and 16205.4 for K = 1, 2, 3."
witness_or_bound = "For I3 the bound 14.1 against actual height 16; five-term identity (63/64)^44 (15/16)^(−2) (35/32)^2 (7/8)^(−46) (9/8)^(−43) = 2 has rate 1/6 and depth 1 per bit."
bypass_conditions = "Leave the common-cutoff clock (per-node or binary-exponent schedules, which raise the odd rate), or accept height and depth growth as a cost; the barrier does not exclude a representation of ln 2 that is simultaneously frontier-changing and compatible with a fixed-prime normality template (see BA-97)."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; prime number theorem as external input; exact identities and rates in scripts/phase39_moment_logs_sol.py and scripts/phase39_frontier_escape_sonnet.py)"
sources = ["notes/phase39/w1-moment-logs-sol.md", "notes/phase39/w1-frontier-escape-sonnet.md", "scripts/phase39_moment_logs_sol.py", "scripts/phase39_frontier_escape_sonnet.py"]

[[barrier]]
id = "BA-97"
name = "Frontier-changing logarithm identities violate the node alphabet of the fixed-prime normality templates"
category = "proof_mechanism_limitation"
registry_ids = ["GF-215", "GF-216", "CC-02", "CR-01", "LS-01", "ST-01"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-23"]
target_property = "Combining an odd-denominator rate below 1/2 for ln 2 with a normality criterion for the associated heads or blocks."
blocked_mechanism = "Transfer of the four fixed-prime templates LS-01, ST-01, CC-37 and CR-01 to moment-cancelling or S-unit logarithm identities."
statement = "Inside the CC-02 alphabet {ln(1 − 2^(−k))} with integer coefficients the rate is at least 1/2 whenever finitely many bands vanish, with equality iff a_1 = 0. Every identity found with rate below 1/2 has a node with numerator different from ±1 (for example −5/32, −13/256, 139/2048 or the I3 and I5 nodes) or rational coefficients; such a node contributes ray weight c^(m p^j), which is not of the form a_m/(m p^j) required by CR-01 and cannot be absorbed into P_u, and the support is not P-smooth as LS-01 requires. The template-compatible representations (Taylor rays, native ternary, CC-01) have rate at least 1/2."
witness_or_bound = "Template compatibility table of the Sonnet note; rates 1/4, 1/6, 1/8 (K = 1, 2, 3) against 1/2 for CC-01."
bypass_conditions = "A new normality criterion for rays with node numerators other than ±1, or a frontier-changing representation whose rays have constant weights a_m/(m p^j); none is known and none is excluded."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; CR-01 and CC-02 kernel-verified or Lean-plus-paper in this repository; template table replayed in scripts/phase39_frontier_escape_sonnet.py)"
sources = ["notes/phase39/w1-frontier-escape-sonnet.md", "scripts/phase39_frontier_escape_sonnet.py"]

[[barrier]]
id = "BA-98"
name = "Linearly independent rows do not give joint uniformity; the entropy-rank bound is sharp"
category = "transfer_counterexample"
registry_ids = ["GF-217", "GF-197", "GF-202"]
expansion_ids = []
benchmarks = []
target_property = "Joint uniformity of integer-linear forms Ay of reals from independence of the rows of A, and any improvement of the inequality sum of Dim z_i at least r."
blocked_mechanism = "Row-rank and linear-independence arguments in the Weyl criterion for the tuple (Ay), and attempts to beat the entropy-rank sum bound."
statement = "In base 5 there is a normal u with v = 2u digitwise such that u, v and every c₁u + c₂v with c₁ + 2c₂ ≢ 0 (mod 5) are normal while u + 2v has digits in {0, 1, 2}; with Ay = 0 and equal normal heads the rows can be dependent on the output side. For every full-rank A the equality sum Dim z_i = r is attained with all heads normal, and for b-regular A every rational point of the base polytope of M(A) is attained, so the Hall and greedy inequalities are sharp."
witness_or_bound = "Base-5 witness (finite certificate C1, C2) and the equal-heads witness Ay = 0; 960 finite-window cases checked for the entropy-rank inequality."
bypass_conditions = "Joint uniformity must be assumed or proved separately; irrational profiles of the base polytope are not treated."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; Weyl criterion as external input; checks in scripts/phase39_entropy_rank_sonnet.py)"
sources = ["notes/phase39/w1-entropy-rank-sonnet.md", "scripts/phase39_entropy_rank_sonnet.py"]

[[barrier]]
id = "BA-99"
name = "Cyclic-tiling barrier for normal heads built from digit sets"
category = "proof_mechanism_limitation"
registry_ids = ["GF-218", "GF-199"]
expansion_ids = []
benchmarks = []
target_property = "Three or more reals of dimension 1/2 with pairwise normal differences, and normal heads with pairwise separation realised by digit-set constraints."
blocked_mechanism = "Heads whose digits are i.i.d. base-B blocks drawn from digit sets A_i with |A_i| = √B and pairwise normal differences obtained by tiling of Z/B."
statement = "A pair of such digit sets gives a normal difference when it tiles Z/B, but at most two digit sets are pairwise tiling in Z/B, for every B; the digitwise (Z/p)^P spread picture does not reflect real arithmetic with carries, and the naive base-2 triple fails."
witness_or_bound = "DFT and cyclotomic argument for the bound of two; exact failure of the base-2 triple in finite certificates C3 and C4."
bypass_conditions = "A non-tiling mechanism for pairwise normal differences; none is known and none is excluded."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; tiling theory of cyclic groups after Coven–Meyerowitz 1999 as external background)"
sources = ["notes/phase39/w1-entropy-rank-sonnet.md", "scripts/phase39_entropy_rank_sonnet.py"]

[[barrier]]
id = "BA-100"
name = "Coefficient-entropy budgets are vacuous for CR-07 tails and for arbitrary rational-coefficient expansions"
category = "information_limitation"
registry_ids = ["GF-219", "CR-07", "GF-203"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09"]
target_property = "A finite-state dimension bound for tails of ln 2 from the entropy of their rational coefficient windows."
blocked_mechanism = "Rényi-1/2 representative-budget bounds H(π) ≤ 2 log Σ √π_g applied to rational coefficient windows."
statement = "The coefficients 1/n of a CR-07 tail have N distinct windows through N, so every coefficient-entropy bound is vacuous; and every real number is a density-zero rational-coefficient series with unbounded b-adic denominators, so no property of being a rational-coefficient series constrains the digits."
witness_or_bound = "Distinct windows count N for coefficients 1/n; universal density-zero representation of every real (finite certificates H4 and H5 in the Sonnet verifier)."
bypass_conditions = "Bounded-denominator or b-adic lattice coefficients with bounded collision multiplicity (GF-219), or additional arithmetic structure on the tail."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; checks in scripts/phase39_entropy_rank_sonnet.py)"
sources = ["notes/phase39/w1-entropy-rank-sonnet.md", "scripts/phase39_entropy_rank_sonnet.py"]

[[barrier]]
id = "BA-101"
name = "Sparse CRT release rule: linear-height obstruction for one coordinate per prime"
category = "proof_mechanism_limitation"
registry_ids = ["GF-220", "GF-203", "GF-205"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09"]
target_property = "Controlling the height of the open state of a signed regrouping of Σ 1/(n 2^n) by a sparse CRT release rule with sublinear height."
blocked_mechanism = "Releases that prescribe the p-primary residues of the aggregate by at most one retained coordinate per odd prime in the late window (N/2, N]."
statement = "The rule has support in (N/2, N] of size at most π(N) − 1 and changes at most 1 + ω_odd(N) coordinates per release, but it exhibits a linear-height obstruction on a fixed band of primes when only one coordinate per prime is allowed in the late window; on rays d = 2^(2^a) − 1 the ray states themselves satisfy |u_j| ≥ d/4 − 1."
witness_or_bound = "Rays d = 2^(2^a) − 1 with exact doubling orbit; replay of CRT profiles in scripts/phase39_partitions_states_sol.py."
bypass_conditions = "Use more than one coordinate per prime, or a different regrouping; a joint real phase law and the optimal global height for a given excess support are open."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; elementary CRT and doubling arguments)"
sources = ["notes/phase39/w1-partitions-states-sol.md", "scripts/phase39_partitions_states_sol.py"]

[[barrier]]
id = "BA-102"
name = "Top-prime obstruction for Sondow-type integral forms of Euler's constant and fixed-support limit for Cahen's constant"
category = "proof_mechanism_limitation"
registry_ids = ["GF-225", "GF-208", "GF-195"]
expansion_ids = []
benchmarks = ["BC-44"]
target_property = "Cancelling top-shell primes in rational combinations of logarithms approximating γ, and an infinite fixed-support denominator route for Cahen's constant."
blocked_mechanism = "Rational combinations of Sondow integral forms with largest index n and previous maximum n′ ≤ (1 − δ)n; chains of Legendre-quality approximations of Cahen's constant with denominators dividing b^u (b^d − 1)."
statement = "Every prime in (max(n, 2n′), 2n] occurs only as ln p in the largest form, so unique factorisation after clearing weights forbids simultaneous exact cancellation; and for every fixed S-unit denominator set there are only finitely many rationals P/Q with S-unit Q and |C − P/Q| < 1/(2Q²), so the exponent-three Sylvester chain gives no infinite fixed-support denominator route."
witness_or_bound = "Prime number theorem for the existence of primes in (max(n, 2n′), 2n]; Legendre's convergent criterion; constant C_b from the finitely many primes of b in the Sylvester terms."
bypass_conditions = "Closely spaced index ensembles with quantitative cancellation, or non-fixed-support denominators."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; prime number theorem, Legendre's criterion and the Cahen continued fraction as external inputs)"
sources = ["notes/phase39/w1-classical-general-sol.md", "scripts/phase39_classical_general_sol.py"]

[[barrier]]
id = "BA-103"
name = "Weighted-cube CRT limits: local congruence blocks of length two and a K² log K modulus budget"
category = "proof_mechanism_limitation"
registry_ids = ["GF-226", "GF-55", "GF-187"]
expansion_ids = ["EA-39"]
benchmarks = ["BF-19"]
target_property = "Irrationality or digit-distribution control of the weighted cube C_1(3)³ by CRT incompatibility of many offsets."
blocked_mechanism = "Direct CRT incompatibility of individual offsets as sums of three positive cubes, and first-moment CRT strategies assigning disjoint primes p > 256 to K offsets."
statement = "An integer is a sum of three cubes modulo every modulus iff it is not congruent to 4 or 5 modulo 9, so direct local incompatibility yields blocks of length at most two; and if the product of relative representation counts over the primes assigned to each of K offsets must be at most e^(−1) then the product W of the assigned primes satisfies log W ≫ K² log K, because |r_p(m) − p²| ≤ 8 p^(3/2) gives a gain of at most 16/√p per prime. Ghidelli's unbounded gaps between sums of three cubes do not meet the stronger depth-weighted tail condition g ≥ (4/3 + δ) log₄ M."
witness_or_bound = "Gauss-sum bound |r_p(m) − p²| ≤ 8 p^(3/2) for p ≡ 1 (mod 3); unbounded gap lengths of order √log N/(log log N)² (Ghidelli) versus the required (4/3 + δ) log₄ M."
bypass_conditions = "Larger-gap or residue-boosted routes, or a depth-weighted gap theorem for sums of three cubes."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; Ghidelli 2019 gap theorem, Cauchy–Davenport and Weil-type Gauss sum bounds as external inputs)"
sources = ["notes/phase39/w1-classical-general-sol.md", "scripts/phase39_classical_general_sol.py"]

[[barrier]]
id = "BA-104"
name = "Dense cyclotomic seed alphabets are representation-universal on an interval"
category = "information_limitation"
registry_ids = ["GF-226", "GF-211"]
expansion_ids = []
benchmarks = ["BF-05"]
target_property = "Any digit-distribution conclusion drawn solely from membership in the class of bounded-coefficient combinations of cyclotomic rays over the full dense seed set."
blocked_mechanism = "Representation membership in {Σ c_k a_k : c_k ∈ {0, …, K}} with a_k = Σ_(j ≥ 0) 3^(−j) 2^(−2k 3^j), 3 ∤ k, as a source of structure."
statement = "For K ≥ 13 the value set is the whole interval [0, K Σ a_k], so every real in that interval, including every normal number and every number of any prescribed finite-state dimension, is such a combination; for 1 ≤ K ≤ 12 the value set has gaps accumulating at zero. Equal interior dimension pairs, impossible in the frozen and sparse regimes (BA-79), are realised here, but only because the dense alphabet carries no structural constraint."
witness_or_bound = "Interval covering with 13 R_k ≥ a_k at every seed (tail ratio 5/63 at k ≡ 2 mod 3 shows 12 fails) and masks ε_n = ⌊α(n + 1)⌋ − ⌊α n⌋ of density α."
bypass_conditions = "Sparse seed sets (N^(o(1)) seeds up to N) as in GF-211 and the two-prime cells of GF-226, where resonance laws hold and equal interior dimensions are excluded."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; aligned entropy characterisation of finite-state dimension as external input)"
sources = ["notes/phase39/w1-classical-general-sol.md", "scripts/phase39_classical_general_sol.py"]
```

## 8. Open problems exposed by this synthesis (Wave III and beyond)

1. **κ versus 1/2 for E*(2) and its analogues for E(2^k)** (BA-94): a unit-scale lower bound for E⌊S_w⌋ above 1/2 at some w in [5, 8], or arithmetic window laws within total variation 0.0013–0.0054 of Poisson at those widths. Not predicted by any current mechanism to be easy.
2. **A frontier-changing representation with a normality template** (BA-96, BA-97): constant ray weights a_m/(m p^j) with odd rate below 1/2, or a theorem excluding it.
3. **Nonsingularity of the S-unit moment system for all K** (GF-215) and the depth-≤-1, rate-<-1/6 identity (W3-4).
4. **Completeness of (ℝ/𝒟_b, d_b)** and whether three reals of dimension 1/2 can have pairwise normal differences by a non-tiling mechanism (BA-99).
5. **A polynomial deadline for positive dyadic partitions** (GF-221) and a joint real phase law for the ray/CRT states (GF-220).
6. **Bases 4, 8, 16, 32 for ordinary E_+(8); k ≤ 15 for E_+(2^k); k = 1, 2 windows** (GF-224, BA-95).
7. **Individual-window estimates up to T/4 on cap-two fields; the o(t) maximal prefix and diagonal Weyl estimates for the cubic second half; signed isolation for the cubic stream** (GF-226).
8. **Independent audit of the Sonnet multi-scale arc theorem** (W3-1) and of the Halász use in Track C.

## 9. What I did myself, and what this note does not establish

* **Reading and synthesis** as described in §0; the Wave I long proofs were read for structure and dependencies, not re-derived.
* **Independent computations:** exact `Fraction` evaluation of the multi-scale arc bound for the three inputs of §1.4; the sharpness window; the checks of the BF/BC tables against the base-commit TOML (all 50 and all 27 identifiers present in order); the numerical consistency checks of §1.2 (three Sol bounds above three Sonnet barrier values; 968 × 10⁻⁹ ≥ δ/(H − 1) check).
* **Reruns:** all eleven Wave I and Stage 0 verifiers, exit 0 each, on the local Windows host. This is a check that the scripts run, not a verification of the mathematics.
* **TOML validation:** §5.
* **Literature:** limited web-search checks, tier `S` at most; no theorem statement read in full; nothing cited from a source I did not at least see an abstract-level record of is presented as verified. Unverified items are marked.
* **Not done:** no Lean build, no LaTeX build, no Hail run, no `portal.py build` in the repository itself, no registry/atlas/benchmark/CANDIDATES/README edit, no human review. All `Paper proof` labels in this note are unverified by any machine, and **cross-model review is not independent human peer review.**
