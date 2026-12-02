# Phase 38 · Wave I · Track A — Representation and cancellation inventory, typed compatibility graph

Author: `W1-A-Sonnet` (Claude Sonnet 5.5). Base commit `780f4fb`. Branch `t3/phase-38-representation-inventory`.

**Scope and evidence policy.** This note is an *inventory* of results already in `docs/registry/` (376 results), `docs/atlas/expansions.toml` (EA-01..45) and `docs/atlas/barriers.toml` (BA-01..79). It proves nothing new. Every statement below inherits the evidence label of the registry entry it cites (`lean` = Kernel-verified, `lean+paper` = Lean-supported paper proof, `paper` = Paper proof, `computation` = Finite certificate). The "newly exposed compositions" in §5 are **candidate observations extracted from the graph, not theorems**; each lists the exact proof obligation that is missing. Finite digit statistics are finite measurements only. Cross-model review is not independent human peer review. No registry, benchmark, atlas, README or site file was modified, and no benchmark status changes follow from this note.

Machine-readable companions:

| File | Content |
|---|---|
| `notes/phase38/coverage-manifest.toml` | all 376 registered results, each in exactly one of six categories, with a specific reason |
| `notes/phase38/representation-graph.json` | typed graph: 336 nodes, 474 edges, 7 candidate compositions |
| `scripts/phase38_validate_inventory.py` | stdlib-only, zero-float validator; `python -B scripts/phase38_validate_inventory.py` (exit 0) |

## 0. How to read the graph

Edge types: `exact_identity`, `distributional_equivalence`, `sufficient_implication`, `conditional_implication`, `asymptotic_comparison`, `obstruction`. Every edge carries `source_ids` (registry, `BA-*` or `EA-*` identifiers), `required_hypotheses` (structural conditions the construction must satisfy), `missing_hypotheses` (open obligations the repository does **not** prove) and a derived `status`: `established`, `route_gap` (non-empty `missing_hypotheses`) or `blocked` (obstruction). An edge with a gap is a *route*, not a proved step.

Node kinds (counts): classical constants 33, expansions 50 (45 atlas + 5 extra family nodes), transformations 29, remainder classes 13, cancellation rules 40, normal templates 14, nonnormal templates 14, classification templates 4, transfer theorems 17, hypotheses 36, barriers 86 (79 atlas + 7 `OBS-*` Phase 1–20 limitations that the BA atlas does not catalogue).

Cancellation rules (`M-*`) are *mechanism annotations*. The validator's route search never hops through a rule node or past a template, because "the mechanism exists" does not mean "the constant is an instance".

**Do not conflate two kinds of cancellation.** `denominator_prime` rules (M-02, M-05, M-10, M-11, M-12A, M-14, M-16, M-19, M-24, M-25, M-27, M-28, M-30, M-33, M-34, M-39) concern which primes divide the reduced denominator of a rational prefix. `orbit_phase` rules (M-12B, M-15, M-29, M-31, M-35, M-38) concern cancellation of the real orbit's exponential-sum phases. A prime surviving in a denominator is a necessary ingredient for an orbit-phase estimate; it is never itself an orbit-phase estimate (BA-37 states this barrier for density and all-prime persistence).

## A1. Guaranteed-normality templates

"Universal" means *every* member of the stated parameter family is covered. "Criterion" means an exact decidable test for each member. "Existence/selection" means *some* member (or an almost-every / computably selected one) is shown to exist; it says nothing about a given named constant. Registry status in brackets.

| Template (graph id) | Formula and parameters | Radix | Coefficients / support | Denominator structure | Normality strength and rate | Scope type | Failure / limits | Registry |
|---|---|---|---|---|---|---|---|---|
| Stoneham polynomial images (`T-N-STONEHAM-POLY`) | P(α(b,c)), α(b,c)=Σ 1/(c^j b^(c^j)); P∈ℚ[X], deg ≥ 1; c odd prime power or c>2 coprime to b (c=2 for listed degrees) | construction radix b | rational polynomial | c^j b^(c^j); poles at c | normal; power-saving discrepancy (ST-28) giving D_N = O((log N)^(−1/2)) transfers (GF-163) | universal [lean/paper] | nonnormal in radix b^a c once a is large (ST-17, `OBS-ST17`); α(2,3)·α(2,5) only D⁺ ≤ 4/11 + 2.85·10⁻¹⁰ (ST-15/27/35) | ST-01, ST-11, ST-12, ST-13, ST-18, ST-23, ST-24, ST-28, ST-31, ST-33 |
| Same-axis products and distinct-prime joint (`T-N-STONEHAM-PRODUCTS`) | Π α(b^{m_i}, p^{e_i}) with arbitrary dilations m_i and strides e_i; unique-leading-monomial combinations; joint uniformity of distinct powers | b, b^m | rational combos | same odd prime p ∤ b | normal, joint uniform [lean] | universal | distinct-prime products are not covered by the same-axis lemma | ST-02, ST-04, ST-05, ST-16 |
| Single component (`T-N-SINGLE-COMPONENT`) | T_{b,c,m}=Σ_{j≥0} 1/(m c^j b^(m c^j)), c≥3 odd, gcd(b,c)=1 | b | positive m | m c^j b^(m c^j) | T and m·T normal [lean] | universal | j starts at 0 (T_{b,c,1} = 1/b + α) | ST-08, ST-09 |
| Localized logs/polylogs (`T-N-LOCALIZED-LOG`) | Σ_{m∈M(P)} 1/(m^s b^m), P finite prime set, s≥1; Σ_{a,j} 1/(q^a p^j b^(q^a p^j)) with q∣b | b | all orders s | smooth support, retained primes outside b | normal along all cutoffs; D_N ≤ A/log log N-type rates (LS-04) | criterion + universal on the stated supports [lean] | needs a retained off-radix prime; naive depth rule fails (LS-08, `OBS-LS08`) | LS-01, LS-04, LS-05, LS-09 |
| Rational weights and masks (`T-N-WEIGHT-MASK`) | Σ_{m∈M(S)} P(m)… with rational polynomial weights; masks on prime-power axes; power-interval weights | b | rational polynomials of any degree/sign, S may be empty | finite denominator-prime test (MW-09) | normal iff the finite phase test passes [lean] | criterion | nonzero periodic weight with a vanishing phase is nonnormal (MW-06) | MW-01..05, MW-08, MW-10 |
| Dense arithmetic power-interval (`T-N-DENSE-POWER-INTERVAL`) | Y = Σ_{n≥1} P(n) c^(−s⌊log_c n⌋) b^(−n), b,c coprime, s>deg P | b | every n carries a term | telescoping to H of degree < s | normal [lean] | universal | `OBS-MW06` (vanishing phase) | MW-04, MW-05, MW-06 |
| Protected-pole all-prime constructions (`T-N-PROTECTED-POLE`) | normal Liouville-type numbers with every off-radix prime retained; schedule n_k ≈ exp(k (log log k)²) for all-prime (GF-15) and exp((r−1+ε)k log k) for degree ≤ r | b | integer / rational | p-adic pole retained per prime | normal with effective rate; density-one occupied by exact regrouping (GF-39(4)) | existence [paper/lean+paper] | periods grow; density-one schedules not covered by GF-15 (`H-OPEN-PROTECTED-DENSITY`) | GF-10, GF-15, GF-25, GF-33, GF-39, GF-151, OP-09/10/16/17, SY-06, SY-18 |
| Insertion schedules (`T-N-INSERTION-SCHEDULE`) | polynomial and quasi-polynomial valuation-weighted insertions: at the k-th insertion use 1/p^(s v_p(k)); k-th position ≥ k² | b | rational weights | p^(s·⌊log_p K⌋) exactly (SY-01) | discrepancy → 1 at s=0, → 0 at each positive order (SY-02) [lean] | universal | depth drops for cubic series (GF-109, M-39) | SY-01, SY-02, SY-16/17/19, OP-14/15, GF-11, GF-14 |
| Finite cyclotomic combinations (`T-N-CYCLOTOMIC-FINITE`) | Σ_{m∈M} a_m T_m, a_m∈ℚ, T_m=Σ_{j≥0} 1/(m p^j b^(m p^j)) | b | rational | m p^j b^(m p^j) | normal iff Φ_d (d = ord_p b) does not divide any cell polynomial P_u [lean] | criterion | resonance gives exact weak limits and nonnormal members (CR-02..04, GF-160) | CR-01, CR-05, CR-06, CR-07 |
| Rays (`T-N-RAYS-JOINT`) | ln 2 in binary and π in hexadecimal as exact ray decompositions; every finite collection jointly uniform | 2, 16 | prescribed positive rational sums possible | BBP rays preserve the four signed denominator classes | joint uniformity of finite collections [paper] | universal over finite collections | tail to the infinite sum open (`H-OPEN-RAY-TAIL`, CR-03) | SY-08, SY-09 |
| Fixed-width projection (`T-N-FIXED-WIDTH`) | Taylor terms of ln 2 whose cofactor (after removing powers of a fixed prime set ∋ 3) has width ≤ fixed bound | 2 | 1/n | full largest power of 3 retained to every cutoff | normal [paper] | universal for fixed width | width growing with cutoff open (`H-OPEN-LN2-WIDTH-UNIFORM`) | CC-37 |
| Normal reciprocals (`T-N-NORMAL-RECIPROCAL`) | 1/x, x = Π (1 + ε_k b^(−m_k)), ε_k = ±1 with balanced multipliers | b | signs ±1 | ord_{D(b^m−1)}(b) = mD for D ∣ b^m−1, and 2m for the +1 case | normal with explicit rate [lean+paper] | existence (the product is chosen) | not a statement about 1/α(2,3) (`H-OPEN-RECIPROCAL-NORMAL`, ST-11 obstruction) | GF-26, GF-34, GF-45 |
| Cap-two fields and algebraic-function constructions (`T-N-CAP-TWO`) | x with continued fraction digits in {1,2}; every nonconstant rational polynomial P(x) normal in every integer base (a.e., GF-39); computable x with every y algebraic over ℚ(x), transcendental over ℚ absolutely normal (GF-94) | every integer base | computable | none (non-radix presentation) | absolutely normal; polynomial Fourier decay inputs | **selection/existence** [paper, lean+paper] | does not say any named constant is in the class | GF-39, GF-46, GF-54, GF-63, GF-70, GF-94, GF-101, GF-102, GF-126, GF-150, GF-152, GF-169, GF-179 |
| Deterministic translates (`T-N-NORMAL-PLUS-KB`) | y + q E_b with y a Stoneham polynomial; normal y plus sparse or grid remainder; guarded y ± E(2^k) | b | rational q | rigid rational grid for the remainder | D_N = O((log N)^(−1/2)) [lean+paper] | universal over the stated y and z | grid growth ≤ o(log N) (GF-181); `BA-72` | GF-09, GF-103, GF-143, GF-163, GF-181, GF-192 |

Closure properties (graph edges): normality is closed under rational-affine images of the same-window kind (`X-RATIONAL-AFFINE`, GF-157/159); under the polynomial map for the Stoneham generator (ST-01); under adding a sparse K_b remainder (`R-SPARSE-MASS`, GF-01/GF-163); not under products of general normal numbers or sums of normal numbers (CR-03: two normal summands can have a nonnormal irrational sum); not under reciprocation (GF-26 gives existence only, GF-16 shows reciprocation can leave K_b).

## A2. Nonnormality and exact-classification catalogue

| Template | Statement | Evidence | Exact classification? | Registry |
|---|---|---|---|---|
| `T-X-SIGNED-STONEHAM` | signed and sparse Stoneham-type series with exact discrepancy from shell phases; normal iff phases eventually nonzero | lean | yes (iff) | DS-01, DS-02, DS-06, DS-07, DS-09 |
| `T-X-KB-SPARSE` | sparse integer series with A(X)=O(X), S(X)=o(X) lie in K_b; no element of K_b is simply normal for b≥3 nor 2-normal in base 2 | lean | criterion | GF-01, GF-02, GF-13, GF-19, GF-23 |
| `T-X-EULER-POWERS` | Euler pentagonal value E_b, its square, cube, low-degree polynomials and rational scalings (a/d)E_b ∈ K_b iff a/d ∈ ℤ[1/b] | lean / lean+paper | partial | GF-03, GF-04, GF-12, GF-16, GF-20, GF-29, GF-30, GF-37, GF-43, GF-53, GF-74 |
| `T-X-THETA-MODULAR` | positive definite binary form theta values and weight-one modular forms in K_b with 1 − D_N ≪ (log log N)/√(log N) | lean+paper | upper bound | GF-05, GF-06, GF-12 |
| `T-X-LAMBERT-MULT` | multiplicative / character / even-odd Lambert series nonnormal, disjunctive, transcendental | lean+paper / paper | partial | CC-46, CC-48, GF-05, GF-12, GF-13, GF-22, GF-31, GF-48 |
| `T-X-LAMBERT-DISJ` | E(2^k), k≥1, disjunctive in base 2 and every 2^s; E_+(2^k), k≥3, nonnormal in base 2^s hence not normal in base 2 | lean | for disjunctivity yes | GF-52, GF-57, GF-65, GF-66 |
| `T-X-LAMBERT-SIMPLE` | simple nonnormality: E(2^k) for k≥3 (GF-36); E_+(2^k) for k≥20, E_+*(2^k) for k≥19 (GF-176, GF-188); base 256 for E_+(8) (GF-66) | mixed | threshold, not iff | GF-36, GF-44, GF-66, GF-176, GF-188 |
| `T-X-CYCLOTOMIC-RES` | resonant cyclotomic combinations with exact weak limits and two limit laws | lean | yes | CR-01..04, GF-160, GF-161 |
| `T-X-ORDER-L-DIMENSION` | for every order L, normal of exact overlapping order L, failing order L+1 at every (L+1)-word; finite-state dimension pairs exactly {(1,1)} ∪ {0<α<β<1: β/(1−β) ≤ pα/(1−α)}; discrepancy lock D⁺ = (1−α)D(ν), D⁻ = (1−β)D(ν) | lean+paper | **exact** | GF-160, GF-161, GF-177, GF-190 |
| `T-X-DISC-SPECTRUM` | prescribed discrepancy spectra, addition triples, orbit-measure limit sets (spectrum S_p compact, least positive element (p−1)/p) | lean | exact spectrum for the symbolic set | DS-04, DS-05, DS-11, SY-03, SY-05, SY-13, OP-01..04, MW-07 |
| `T-X-POINT-PROCESS` | arithmetic point-process limits of large-stretch Lambert series; squarefree carry seam and marked arrival laws | paper | limit law | GF-136, GF-167, GF-176, GF-186, GF-191 |
| `T-X-MISSING-DIGIT` | missing-digit counter-models and sparse numerical preservers | lean / paper | existence | GF-80, OP-12 |
| `T-X-MAHLER` | Mahler m-ary partition constants and reciprocals | paper | partial | GF-32, GF-37, GF-38 |
| `T-X-RECIPROCAL` | dense reciprocal discrepancy spectra, reciprocal Stoneham coefficients and natural boundary | lean+paper | partial | GF-34, GF-45, GF-61, GF-67, GF-71 |

Classification templates for named constants (`T-C-*`): positive lower frequency of every fixed word (`T-C-WORD-POSITIVITY`: GF-127/128/131/134/135/157/158); strict D⁺ < 1 for E(4), E(8), E(16), E_+(2^k) for k ≥ 16 (`T-C-LAMBERT-DPLUS`: GF-106/113/118/144/164/178/69); exponent-2 restricted-denominator approximation with at least log₂ N − O(1) transitions for e, 1/e, e² and Cahen (`T-C-RESTRICTED-DENOM`: GF-183/173/149); logarithmic transition count for ln 2 (`T-C-LOG-TRANSITIONS`: CC-05/19/26, GF-171/182).

**Kernel-verified vs written.** Registry status is the arbiter. Where an entry says `lean+paper`, the Lean files verify the cores named in its scope field and the remainder is a written proof; the graph records the weakest status among the `source_ids` of each edge (`evidence_level`).

## A3. Cancellation and rationalization inventory

Question key: (1) input expressions, (2) output produced, (3) preserved properties, (4) lost information, (5) downstream theorem compatibility, (6) composability / repeatability, (7) limiting barriers. Type tags: **DP** = denominator-prime, **OP** = orbit-phase, **RG** = regrouping/rationalization, **CB** = carry/borrow, **KC** = kernel cancellation, **ST** = statistical transfer, **AI** = algebraic identity, **IT** = information transfer.

### A3.1 The 23 mandatory families

**1. SY-07 / SY-15 — positive rational multiples; finite positive dyadic groups (M-01, RG).** (1) A series Σ a_n b^(−n) whose terms can be partitioned into finite groups. (2) Each group sums to a dyadic rational, so the series is a sum of dyadic numbers. (3) Normality or discrepancy of the group-sum representation. (4) The original denominators inside the group. (5) Feeds SY-10 (completion delay) and SY-11. (6) Composable over disjoint groups; no repeat of one group. (7) Fails for e: no finite dyadic group of factorial terms with an index ≥ 3 has a dyadic sum (`OBS-SY15-E`, SY-15). **BA-11** (differential-algebra obstruction to finite closure).

**2. SY-10 / OP-19 — completion delay and earliest positive dyadic group (M-02, DP).** (1) ln 2 Taylor prefix indexed by n. (2) A completion index p × (first zero-sum index k) after which a prime p's pole is cleared; lim inf M/(p log p) ≥ 1/(1+log 2). (3) The denominator-prime accounting of unfinished groups. (4) At least a constant × N log log N / log N indices remain in unfinished groups, each retaining the odd denominator of the ordinary prefix. (5) Gives `R-UNFINISHED-GROUP`. (6) Not repeatable past completion. (7) The unfinished aggregate defeats a rational-orbit model needing polynomially bounded smooth denominators (AC-01; `H-OPEN-AC-ACCURATE-MODEL`; BA-01/BA-02).

**3. SY-11 / GF-33 / GF-39 — geometric grouping, programmed states, determinant folding, occupied-density-one regrouping (M-03, RG).** (1) Weighted finite geometric groups; program of states; Hankel-type determinants. (2) Each group equals its designated final inverse radix power; occupied density one by exact regrouping (GF-39(4)). (3) Convergence and designated final digit pattern. (4) The non-programmed digits. (5) Realises every discrepancy in [0,1] via positive modular state corrections (SY-03). (6) Composable on disjoint groups. (7) BA-37: density or all-prime persistence is not distribution; BA-52.

**4. GF-58 / GF-59 — carry gauge and polar-part invariance (M-04, CB).** (1) Any integer or rational series Σ a_n b^(−n). (2) a′_n = a_n + b δ_n − δ_(n+1) with the same sum (Lean-checked). (3) The sum, the real value, convergence; polar part of the denominator structure. (4) The coefficient sequence (hence which digit-level cancellation is visible). (5) EA-40 realises it for ln 2 with δ_n = 1/L_n. (6) Repeatable: gauges compose additively. (7) BA-37, BA-52; occupied density one does not give a protected pole (`H-OPEN-PROTECTED-DENSITY`).

**5. CC-03 / OP-20 / OP-21 — exact prime cancellation of the ln 2 Taylor prefix (M-05, DP).** (1) The prefix Σ_{n≤N} 1/(n 2^n). (2) Reduced denominator Q_n; p^a ∣ Q_n iff p ∤ numerator of A_k with k = ⌊n/p^a⌋; log Q_n/n → 1; log(L_n/Q_n) ≤ 116 n^(2/3); mean loss; Wieferich bands. (3) The exact prime valuation. (4) Which primes cancel is determined by Wieferich-type numerators, not by orbit phase. (5) `R-RATIONAL-PREFIX`, feeds CC-04 and rate engineering. (6) Not further composable. (7) BA-01, BA-02, BA-07, BA-10 (superpolynomial periods).

**6. GF-09 — Euler-product Möbius collapse (M-06, AI).** (1) ln 2 or Euler-product values. (2) ln 2 = Σ μ(m) F(2^(−m)) with explicit truncation error; μ ∗ σ_(−1) = id⁻¹. (3) The value. (4) Nothing: chronological prefixes coincide with the Taylor prefixes (loop edge in graph, OP-22). (5) Gives E_b = Π (1−b^(−k)) ∈ K_b (GF-03). (6) Not repeatable (idempotent). (7) No new rational information; BA-05 concerns the weighted-Lambert form of the same series.

**7. GF-07 / GF-13 / GF-18 — K_b-cancellation (M-07, KC).** (1) Dyadic quotients, odd-periodic antisymmetric sums, complementary covers. (2) Differences lying in K_b. (3) Maximal discrepancy limit (numerical preserver). (4) The number itself (only the difference is controlled). (5) `R-NUMERICAL-PRESERVER`; TT-GF18 (radix-power deficit). (6) Composable by SY-04 (sharp worst-translation). (7) BA-14 (power-radix), BA-18 (non-dyadic infinite-mass).

**8. OP-12 / GF-58 — product factorisation b^r/(b^r−1) of numerical preservers (M-08, AI).** (1) Two numerical preservers u, v. (2) A product outside K_b possible. (3) Finite rational structure of each factor. (4) Distribution of the product. (5) Missing-digit countermodel (`T-X-MISSING-DIGIT`). (6) Not closed. (7) BA-12.

**9. OP-13 / OP-22 — horizontal logarithm rows and the signed Euler–Mahler transform (M-09, RG).** (1) The ln 2 series regrouped in rows Z_d at positions d·2^j + j. (2) Finite rational row combinations are numerical preservers iff coefficients and constant are dyadic. (3) Row membership in K_b. (4) Non-dyadic rows. (5) Rays (`X-RAYS`). (6) Finite only. (7) BA-11.

**10. GF-60 / GF-72 — polynomial-kernel, Chebyshev and multipole clearing; Frobenius quiet bands (M-10, DP).** (1) ln 2 (EA-41, EA-42). (2) Shifted rational approximants with O(N/log N) denominator growth; clearing bounds from 0.4609 down to below 0.275 (unrounded multipole). (3) Valid approximation. (4) The window over which approximation retains accuracy. (5) `R-RATIONAL-PREFIX`; feeds AC-01. (6) Repeatable to the rate barrier. (7) BA-07 (O(log N) is not reached), BA-43 (Frobenius quiet-band laws), BA-04.

**11. GF-50 — prime-centered BBP Hankel determinant (M-11, DP).** (1) ln 2, Hankel matrices of shifted prefixes. (2) v_p(det H) = −r exactly; p·H mod p anti-triangular with unit anti-diagonal; nonvanishing determinant. (3) The p-adic pole. (4) Real-orbit information. (5) Uvarov–Christoffel collapse of the prime-centered determinant. (6) Single use per prime. (7) BA-29.

**12. GF-10 / GF-15 / GF-25 — protected-pole retention and uniform short-orbit cancellation (M-12A DP, M-12B OP).** (1) Valuation-weighted constructed numbers. (2) M-12A: exact p-adic valuation of shifted prefixes and survival of the newest auxiliary prime. M-12B: a uniform short-orbit lemma with constant 9 independent of the auxiliary modulus G and A(G)=O((log N)/log log N). (3) Normality with effective rate. (4) Applies only to constructed numbers. (5) T-N-PROTECTED-POLE. (6) Repeatable per auxiliary prime and per schedule. (7) BA-15, BA-36 (Pareto insertion-ratio); GF-15 needs n_(k+1)/n_k → ∞ for all-prime.

**13. SY-08 / SY-09 / CR-07 — rays, ordered finite partial sums, cyclotomic joint uniformity (M-13, RG).** (1) ln 2 (binary), π (hexadecimal). (2) Ray components; every ordered finite partial sum of the 3-rays of ln 2 is binary normal. (3) Normality of finite sums. (4) The tail (the infinite sum). (5) `T-N-RAYS-JOINT`, `T-N-CYCLOTOMIC-FINITE`. (6) Finite composition only. (7) BA-11; CR-03 (a sum of normal numbers may have a nonnormal irrational limit). **This is the shared uniform-tail obligation of §5, NC-1.**

**14. CC-37 — fixed-width projection (M-14, DP).** (1) ln 2. (2) A fixed-width, fixed-prime-set subseries retaining the full 3-adic pole. (3) Normality of the projection. (4) All other terms. (5) `T-N-FIXED-WIDTH`. (6) Width cannot grow with the cutoff. (7) `H-OPEN-LN2-WIDTH-UNIFORM`; BA-27/28.

**15. CC-24 / CC-25 — prime-primary logarithm characters (M-15, OP).** (1) Two-stride ln 2 prefixes. (2) Prime-primary components cancel jointly for a bounded number of primes (Bourgain–Chang input). (3) Equal-frequency control for bounded prime sets. (4) The equal-frequency character e(kY_n) is not controlled. (5) CC-10. (6) Bounded number of primes. (7) BA-20, BA-26.

**16. MW-09 — finite denominator-prime test for rational weights (M-16, DP).** (1) Σ P(m) b^(−m)/… with rational polynomial weights. (2) A finite check on which primes divide denominators. (3) Normality iff the test passes. (4) Real orbit data. (5) `T-N-WEIGHT-MASK`. (6) Finite. (7) `OBS-MW06`.

**17. GF-58 / GF-157 / GF-159 — rational-affine invariance of positive word frequencies and exact circle images (M-17, ST).** (1) x ↦ r x + s. (2) Positive lower frequency of all words preserved on the same window sequence; exact phase coverage by the rational grid. (3) Word-frequency positivity, Haar mass, entropy, finite-state dimension (GF-177/GF-190). (4) Discrepancy value. (5) `TT-GF157-AFFINE-WORD`. (6) Composes within rational maps. (7) BA-68.

**18. GF-176 / GF-188 — signed Lambert floor carry conservation and parity transducer (M-18, CB).** (1) E_+(2^k) and squarefree E_+*(2^k). (2) Exact signed-floor carry conservation on unwrapped bit-expanded tails. (3) The carry identity. (4) Mean borrow convergence for small k. (5) Unconditional simple nonnormality for k ≥ 20 (E_+) and k ≥ 19 (E_+*). (6) Local stationary-chain composability. (7) BA-23, BA-24, BA-40, BA-75 (E_+(8) marginal at k = 3); `H-OPEN-EP8-MARGINAL`.

**19. GF-193 — Vacca-harmonic extrapolation (M-19, DP).** (1) γ via R_m = (m+1)H_(2^m) − m H_(2^(m+1)). (2) Exact 2-adic valuation v_2(R_m) = v_2(m+2) − m − 1; ln den ≥ (1/2 − o(1))·2^M for subexponential-height rational weights; v_p(R_m) = −1 on prime shells. (3) Exact valuations. (4) Usable window (denominators are exponentially large). (5) `K-GAMMA` classification (conditional). (6) Not repeatable. (7) BA-76.

**20. SY-04 / OP-05 — sharp translation deficit and pseudometric (M-20, ST).** (1) A real z and any x. (2) Translations preserving both limiting discrepancies for every x are exactly those with D(z) → 1; worst change is 1 − D(z). (3) Discrepancy under translation. (4) Normality (only discrepancy is tracked). (5) `TT-SY04-TRANSLATION`. (6) Composes (triangle inequality). (7) BA-09.

**21. GF-01 / GF-02 — sparse linear-mass transfer into K_b (M-21, KC).** (1) Integer sequences with A(X) = O(X), S(X) = o(X). (2) Discrepancy deficit and translation error ≤ 2ε + L S(N+L)/N + C(N+L+2)/(b^L ε N). (3) Discrepancy. (4) Digits themselves. (5) `T-X-KB-SPARSE`. (6) Composes under finite sums. (7) BA-13, BA-16, BA-34, BA-47.

**22. GF-103 / GF-141 / GF-181 — guarded translation and signed rational-stage information invariance (M-22, ST/IT).** (1) y ± z with a guard block. (2) Same-start guarded count inequality; signed rational stages preserve dimensions and collision exponents. (3) Word counts; information rates. (4) Exact positions. (5) `TT-GF103-GUARD`. (6) Repeatable under the guard condition. (7) BA-50..53.

**23. GF-163 / GF-181 / GF-192 — rational-grid translation (M-23, ST).** (1) y + q z with z concentrated on a rigid rational grid Γ. (2) Block-variance bound with √(d/M) scaling; weighted Cauchy–Schwarz extension. (3) Discrepancy rate O((log N)^(−1/2)). (4) Exact grid positions beyond d = o(log N). (5) `TT-GF181-GRID`. (6) Needs prefix sparsity. (7) BA-72; Morse–Hedlund rigidity.

### A3.2 Overlooked Phase 1–20 mechanisms (not in the mandatory list)

| Rule | Mechanism and registry | What it gives (outputs / preserved) | What is lost | Barrier |
|---|---|---|---|---|
| M-24 | Gaussian, trace-source and Chebyshev-pole rate engineering (CC-14/23/41/42/43/44) | common-denominator exponent 5/12 < 1/2; adaptive cannot go below 5/12; Chebyshev pole breaks it | exact digit control | BA-03, BA-04, BA-43 |
| M-25 | Affine denominator removal and nearby Taylor cutoffs (CC-34/40) | gcd-feasible integer affine combinations | rate beyond odd-denominator | BA-03 |
| M-26 | Diagonal beta-corrected and two-stride prefixes (CC-11/13/17/39) | common-denominator models in moving windows | limit value beyond a rational (`OBS-CC39`) | `OBS-CC39` |
| M-27 | Persistent p-adic certificates and finite-depth termination (LS-02/03/06/07/08/10, AC-05/06) | certificates at every order | deep failed cell does not clear (`OBS-LS08`) | `OBS-LS08` |
| M-28 | Cyclotomic resonance (CR-01/04/05/06) | exact normality test Φ_d ∤ P_u; finite rational test over S ≤ u < pS | tail beyond finite sums | BA-08 |
| M-29 | Smooth-denominator rigidity and short orbits (AC-01/03/04/08/10) | rational-orbit coverage criteria | accurate smooth models are rare for a.e. x (AC-10) | BA-01 |
| M-30 | Stoneham prefix-denominator profiles (ST-03/15/19/27) | persistent denominator losses; D⁺ ≤ 4/11 + 2.85·10⁻¹⁰ for α(2,3)α(2,5) | normality of the product | BA-49 |
| M-31 | Prime-power grid in the complete rational orbit (OP-08) | stride fixing the complement and residue mod p generates a p-power grid | accuracy beyond the grid | BA-10 |
| M-32 | Hull–Dobell periods and reciprocal periodicity (GF-26/67/71) | exact reciprocal periods for both signs | normality of reciprocals of irrational Stoneham values | BA-19, BA-41, BA-57 |
| M-33 | BBP/Bellard/arctangent denominator rates and shadowing windows (SY-21/22/23, CC-08/12) | rate 3/2 (hex BBP), 1 (Bellard), 2/3 (arctan) per binary shift | surviving primes remain | BA-55, BA-65 |
| M-34 | Weighted Lambert series for ln 2 (CC-45) | exact identity H_N^Lam = R_N; the largest prime factor never cancels | cancellation of the top prime | BA-05 |
| M-35 | Erdős–Borwein divisor Fourier localisation (CC-22/28/29/47) | local Euler factors and positive lower word frequency | independent-Poisson model (`OBS-CC30`) | BA-06, `OBS-CC30` |
| M-36 | Rational scaling and integer dilation (DS-03/08/10, OP-06/07) | rational translation multiplies discrepancy by that of the rational orbit; arbitrarily small positive discrepancy | normality | BA-09 |
| M-37 | Calibrated frontier innovation decoding (GF-84..100) | each innovation an integer in a bounded range; digit/transition/word decoding | native crossings for π (`H-OPEN-PI-NATIVE-CROSSING`) | BA-50, BA-51, BA-53 |
| M-38 | Fredholm radial deficit and multiplier height (CC-31/35/36) | positive-axis Fredholm value minus real part at angle 2πx | fixed interior deficit (`OBS-CC32-36`) | `OBS-CC32-36` |
| M-39 | Exact depth drops of cubic valuation series and reciprocal Lambert contact (GF-109/170, SY-01) | exact denominator depth | beyond the depth model | BA-15 |

## A4. Typed representation compatibility graph

See `notes/phase38/representation-graph.json`. The validator prints shortest routes from each target constant; the relevant results are summarised below (routes are *typed reductions*, not proofs unless `MISSING: none`).

| Root | First complete route into a template | Missing obligations | Blockers on the route |
|---|---|---|---|
| ln 2 | `K-LN2 > EA-01 > X-RAYS > T-N-CYCLOTOMIC-FINITE` (also `> T-N-RAYS-JOINT`) | `H-OPEN-RAY-TAIL` | BA-20, BA-26..29, BA-42, BA-54, BA-59, BA-60 |
| ln 2 | `K-LN2 > EA-01 > X-FIXED-WIDTH-PROJ > T-N-FIXED-WIDTH` | `H-OPEN-LN2-WIDTH-UNIFORM` | BA-27/28 |
| ln 2 | `K-LN2 > EA-01 > T-N-LOCALIZED-LOG` | `H-OPEN-LN2-COMPLEMENT` | BA-05 |
| ln 2 | `K-LN2 > EA-40 > X-CARRY-GAUGE > T-N-PROTECTED-POLE` | `H-OPEN-PROTECTED-DENSITY` | BA-37, BA-52 |
| ln 2 | `K-LN2 > T-C-LOG-TRANSITIONS` (CC-05, GF-171, GF-182) | none (a classification, not normality) | BA-20, BA-26..28, BA-42, BA-54 |
| π | `K-PI > EA-04 > X-BBP-RAYS > T-N-RAYS-JOINT` | `H-OPEN-RAY-TAIL` | BA-29, BA-55, BA-65, BA-01, BA-10, BA-11 |
| e | `K-E > T-C-RESTRICTED-DENOM` (GF-183, GF-173) | none | BA-56, BA-61, BA-64 |
| γ | `K-GAMMA > T-C-RESTRICTED-DENOM` (conditional) | `H-OPEN-GAMMA-SONDOW`, `H-OPEN-GENERIC-RESTDENOM-LEMMA` | BA-76 |
| ζ(3) | `K-ZETA3 > EA-07 > X-APERY-PREFIX > TT-AC-RATIONAL-ORBIT` (frontier only; no template reached) | `H-OPEN-Z3-DENOM` | BA-11, BA-29, BA-36, BA-43 |
| Cahen | `K-CAHEN > EXP-SYLVESTER > X-SYLVESTER-FAREY > R-RESTRICTED-DENOM > T-C-RESTRICTED-DENOM` | none | BA-77 |
| E(4) | `K-E4 > T-C-LAMBERT-DPLUS`, `T-C-WORD-POSITIVITY`, `T-X-LAMBERT-DISJ` | none for these; `T-X-LAMBERT-SIMPLE` needs `H-OPEN-E4-SIMPLE` | BA-22, BA-70, BA-06, BA-18, BA-71 |
| E_+(8) | `K-EP8 > T-X-LAMBERT-DISJ`, `T-X-LAMBERT-SIMPLE` (base 256), `T-C-WORD-POSITIVITY`; binary simple nonnormality via `X-SIGNED-DIFF > R-SIGNED-BORROW` | `H-OPEN-EP8-MARGINAL` | BA-23, BA-24, BA-40, BA-75 |

Evidence of the zero-gap rows above is the weakest registry status among the cited results (e.g. GF-183 is lean+paper, GF-134 paper; see the edge `evidence_level`).

## A5. Coverage manifest

`notes/phase38/coverage-manifest.toml` classifies all 376 results into exactly one category (counts: representation_synthesis 93, transfer_tool 78, cancellation_rationalization 54, limitation 52, target_constant 95, not_presently_relevant 4). The classification is an inventory judgement about *relevance to synthesis and cancellation*; it is not a ranking of importance and not a status change. The four `not_presently_relevant` results carry a specific reason in the manifest.

## 5. Newly exposed compositions (candidates, unverified)

These are structural observations from the graph. Each is **not proved**; the missing obligation is named exactly.

1. **NC-1: one uniform absolute-tail obligation serves both ln 2 and π.** CR-07 (every ordered finite partial sum of the 3-rays of ln 2 is binary normal) and SY-08 (every finite collection of hexadecimal BBP rays of π is jointly uniform) stop at the same step. A single lemma — a uniform absolute-tail transfer from every finite ray partial sum to the infinite sum — is the shared missing hypothesis `H-OPEN-RAY-TAIL`. CR-03 shows that such a transfer cannot follow from "finite sums of normal numbers", so it must use the ray structure.
2. **NC-2: γ enters the restricted-denominator class only through two named obstacles.** GF-183 proves the exponent-2 transition lemma for e, 1/e, e² and Cahen; for γ it would need the Sondow / Sondow–Zudilin exclusions and a general statement of the lemma. BA-76 blocks the dyadic harmonic route.
3. **NC-3: E_+(8) reduces to one separation criterion (repaired per `R3-Sol` A2).** E_+(8) = E(8) − 2E(64) (GF-168); base-256 simple nonnormality and full nonnormality are established (GF-66, sharpened in Phase 38 to every base 2^ℓ for ℓ ≥ 8); by GF-168, binary **simple normality** requires the mean borrow plus normalized ordinary carry difference to converge to 1/2 − C/6, so binary **simple nonnormality** requires separation of that quantity from 1/2 − C/6 (or finite-window independence `H_win(3)` / `H-OPEN-EP8-MARGINAL`).
4. **NC-4: Cahen, e and γ share a single restricted-denominator template.** Cahen and e are covered; γ is conditional (noting Sondow's exclusions are one-sided at special denominators and do not by themselves supply uniform GF-183 strength, per `R3-Sol` A7). The template caps runs but never excludes the near-resonance doubling chain (BA-77).
5. **NC-5: tail as translation (repaired per `R3-Sol` A3).** SY-04 turns the ln 2 tail obligation into an **existential** numerical-preserver question: if **some single** ordered tail z_K = Σ_{m>K, 3∤m} T_m lies in K_2 (D → 1), then CR-07 + SY-04 give normality of ln 2. (Asking for *every* tail z_K ∈ K_2 is impossible, because z_1 − z_2 = T_2 is binary normal whereas K_2 is an additive group!) SY-04 makes this *sufficient only*.
6. **NC-6: the joint (finite-state dimension, discrepancy) spectrum of cyclotomic translates** is not written down: GF-177 fixes the attainable (dim_FS, Dim_FS) pairs, GF-190 locks D⁺, D⁻ to D(ν), DS-05/DS-11 describe S_b; the four-parameter region is open (`H-OPEN-4TUPLE`).
7. **NC-7: density-one gauge of ln 2 versus protected-pole theorems.** The gauge form of ln 2 (EA-40) has occupied density one with persistent all-prime denominators, but GF-39(4) reaches density one only by exact regrouping of a constructed number, and BA-37 forbids inferring distribution from density.

## 6. Overlooked Phase 1–20 mechanisms (summary)

Gaussian/trace-source/Chebyshev-pole rate engineering (M-24); affine denominator removal (M-25); beta-corrected prefixes (M-26); persistent p-adic certificates (M-27); cyclotomic resonance (M-28); smooth-denominator rigidity (M-29); Stoneham prefix-denominator profiles (M-30); prime-power grid in the rational orbit (M-31); Hull–Dobell periods (M-32); BBP/Bellard/arctangent shadowing (M-33); weighted-Lambert isolation (M-34); Erdős–Borwein divisor Fourier (M-35); rational scaling and dilation (M-36); frontier innovation (M-37); Fredholm / multiplier height (M-38); cubic depth drops (M-39). Seven Phase 1–20 limitations are not catalogued in the BA atlas and appear as `OBS-*` nodes: SY-15 (e dyadic grouping), ST-17, LS-08, MW-06, CC-30, CC-32/33/36 and CC-39.

## 7. Caveats

The inventory classification, node tables and edge assignments were written by a single model and checked only by the mechanical validator (identifier existence, schema, coverage). They have not been checked by a human mathematician or an independent model, and cross-model review is not independent human peer review. Orientation of each `sufficient_implication` edge was transcribed from the cited registry statement; the validator does not re-derive any mathematics.
