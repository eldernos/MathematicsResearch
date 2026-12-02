# Phase 38 · Wave II · Cross-track synthesis, historical-priority and literature audit, and Candidate F assessment

**Agent:** `W2-Synthesis-Sonnet` (Claude Sonnet 5.5, high). **Base commit:** `a5c36bf` (Wave I notes for all ten tracks present).
**Writes only this file.** Nothing here modifies `docs/registry/`, `docs/benchmarks/`, `docs/atlas/`, `papers/CANDIDATES.md`, `README.md` or `site/`. No benchmark status (`BC-01`…`BC-50`, `BF-01`…`BF-27`) changes follow from this note. Registry and barrier text in §7–§8 is a **draft proposal** for the coordinator; identifiers `GF-197`+ and `BA-80`+ are provisional until integrated.

**Epistemic statement.** Cross-provider AI review (Sonnet reading Sol, Sol auditing Sonnet, and this synthesis) is **not independent human peer review**. No Wave I result has been seen by a human referee. Finite digit statistics and finite replays are finite measurements only. Nothing in Phase 38 proves or disproves normality, simple normality or a discrepancy bound for `ln 2`, `π`, `e`, `γ`, `ζ(3)` or any other roster constant.

**Evidence labels** (as in `docs/research-objectives.md`): `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. This note adds **no** Lean statement and no new kernel-verified result. Where a Wave I note labels a result `Paper proof`, I inherit that label; I did **not** re-prove the long asymptotic arguments (G, H, I), and I say so below wherever that matters. What I did myself is listed in §9.

---

## 1. Executive summary

1. **The ten Wave I notes fit together around four mechanisms** (§3.1): unique-pole/top-band denominator persistence, the carry transducer (entropy triangle), 2-adic unique-maximal-valuation and Zsigmondy–Bang primitive divisors, and CRT/Poisson point-process closure. The most important structural conclusion is a **two-sided information principle**: regroupings and rewrites cannot create information about the digits of the constant (class-R invariance, unfinished-aggregate invariance, circularity), while *additive remainder* theory (entropy triangle, tail packing) says exactly which approximants could ever carry it.
2. **Track E closure (partial, and I correct the premise).** `T₂₀+T₂₈+T₃₅` is a *non-consecutive* sub-sum and is **not** binary normal (CR-06 non-example). The gap that `W1-E-Sol` closes is for **consecutive blocks whose upper end is a power of two** (more generally, blocks with a unique index of maximal 2-adic valuation among `3∤m`). This gives **Theorem W2-1**: for the nested tails `z_j = ln 2 − F_{2^j}`, `Dim_FS(z_i)+Dim_FS(z_j) ≥ 1` for `i≠j`, so **at most one** power-of-two CR-07 tail has `Dim_FS < 1/2` and `liminf_j Dim_FS(z_j) ≥ 1/2`, *unconditionally* (Lean-supported paper proof: the cyclotomic criterion is kernel-verified, the valuation step is written). The statement for *all* cutoffs `K` stays `Open` (finite certificate only: 576 + 3,792 blocks, none failing). I also computed, as a finite certificate, the set `𝒢` of upper endpoints `K' < 400` for which every block `(K, K']` has a unique maximal-valuation index (§3.2.3).
3. **Track D dichotomy is sharp.** For `ln 2` positive finite partitions cost completion index `≥ (1−o(1)) N log₂N`, unbounded diameter ratio and `Ω(N log log N / log N)` open indices; signed regroupings complete every index `m` at `2m` (exact ratio 2, no observation schedule helps), with at most `π(N)−1` open indices (and `≥ (1−o(1))π(N)` needed). **Both** teams independently prove that the unfinished aggregate keeps the full odd denominator of the Taylor prefix, `log den_odd = (1+o(1))N`, so neither positive nor signed regrouping changes the *information* in the frontier; both prove factorial obstructions for `e` (`no fixed finite prime set` / `odd(M) | c_M`).
4. **Tracks B/C.** The 16-rule grammar (11 regroupings, 5 substitutions) and Corollary B (class R ⇒ same chronological prefixes ⇒ BA-10/BA-52/BA-37 transfer verbatim), the Zsigmondy–Bang **rank-2 theorem** for `ln(1−2^{-k})` relations, and Sol's complete first-order hexadecimal fibre theorem for `π` (every rational eight-slot representation is BBP + a rational multiple of one zero vector; ≥ 2 odd residue classes retained, `2N+o(N)` log-denominator) are three views of one phenomenon: exact algebra produces *finitely many* coincidences and they never remove top-band poles.
5. **Tracks G/H/I produce the quantitative breakthroughs** (all `Paper proof + Finite certificate`, none audited yet): `E₊(2^k)` binary simple nonnormality for `k ≥ 18`, `E₊*(2^k)` for `k ≥ 16`, `E₊(8)` in base `2^ℓ` for `ℓ ≥ 8`; **`D⁺(E(4);2) ≤ 0.882230790 < 0.9`**; critical `E*(2)` power savings `O_A(W^{-A})` for both constant words and carry truncation; unconditional real (including irrational) cyclotomic dimension pairs and equal pairs `α=β∈(0,1)`; non-grid full-support dense weighted transfer; the cap-two two-window `Ω(log T)` bound; the `C₁(3)³` denominator exclusion `> 6.38×10⁸³`.
6. **Priority.** The entropy additivity theorem (`E5`) is **not new**: Bergelson–Downarowicz Prop. 4.9 (read directly, §4) states the same lower/upper orbit-entropy sum inequalities (the upper one attributed there to Kamae), and Doty–Lutz–Nandakumar give the rational case. The B-free/squarefree zero-entropy statement (`E8`, Thm 8.2) is classical (Cellarosi–Sinai; Kułaga-Przymus–Lemańczyk–Weiss; El Abdalaoui–Lemańczyk–de la Rue). The Cahen continued fraction and `μ(C)` and the Vacca partial sum are **reconstructions** of known results. The unique-pole mechanism is the classical Kürschák/Nagell/Bertrand argument. Genuinely repository-new: the nested-tail packing application, the positive-vs-signed dichotomy, the exact open-state calculus and class-level window (Theorem G), the hexadecimal fibre theorem, rank-2 closure, the Lambert/E(4)/E*(2) quantitative closures, and the cyclotomic real/equal-dimension realizations — each still needs the specialist priority read recommended in §4.
7. **Candidate F: justified, provisionally, at "targeted specialist review" level — and only as a theorem paper, not a catalogue** (§5). Candidate A gains the `k≥18/16`, `ℓ≥8` thresholds (hold until audited); B gains real/irrational and equal pairs; D gains `<0.9` and critical `E*(2)` power savings; C gains a complement; E gains little publishable novelty.

---

## 2. Inputs read and method

Read in full or in the sections that carry results: all ten `notes/phase38/w1-*.md`, both Stage 0 audits, `research-ledger.md`, `assignment-manifest.toml`, `papers/CANDIDATES.md`, `docs/registry/SCHEMA.md`, `docs/atlas/BARRIERS_SCHEMA.md`, selected `docs/registry/GF.toml` and `docs/atlas/barriers.toml` records, and the Phase 37 literature dossier `notes/phase37/w1-literature-priority-sonnet.md` (source of the existing tier ledger). `coverage-manifest.toml` and `representation-graph.json` were summarized through the Track A note, not re-parsed. I did not re-run the Wave I scripts and did not build Lean or LaTeX (no Hail run was needed: no Lean statement or manuscript is touched).

---

## 3. Cross-track mathematical synthesis

### 3.1 One map: four recurring mechanisms

| Mechanism | What it does | Where it appears in Phase 38 |
|---|---|---|
| **M1 Unique-pole / top-band persistence.** A prime `p` in a top band `(N/2, N]` (or `(4N,8N]` for the BBP clock) divides exactly one denominator among the first `N` terms, so `v_p(den) = −s` survives *any* rational regrouping whose block sums lie in `ℤ[1/S]`, `p∉S`. | Information-free regroupings; cost of cancellation. | D-Sol D1–D6 (SY-10, OP-19, chronological identity `A_N = C_N + U_N`); D-Sonnet Lemma H, Prop. I, Thm G; E-Sol §5 (`pQ ≡ 2^N Σ 2^{-s}/s`, `log den = N+o(N)`); BC-Sol §3 (hex clock, two odd classes); F-Sonnet G3 (γ top shell, `v_p = −1`); BC-Sonnet Cor. B (class R). |
| **M2 Carry transducer.** `x = y+z` ⇒ window of `y` is a function of windows of `x`, `z` and one carry bit (`log 2`; `log(m+1)` for `m` summands). | Entropy triangle, `d_b`, discrepancy approximation, cancellation forces dependence. | E-Sonnet Thm 2.2–2.3, 4.1, 6.1, 9.1; E-Sol §3 (`B_W(u+v) ≡ B_W(u)+B_W(v)+C`); BC-Sol §7 (entropy budget Σ(1−D(z_m)) ≤ 1). |
| **M3 2-adic unique maximal valuation / primitive prime divisor.** Exactly one term has strictly smallest 2-adic (or `p`-adic) valuation, hence the sum is nonzero. | Nonresonance of block sums; rank-2 lattice. | E-Sol §4 (CR-07 nested family); CR-06 ordered case; BC-Sonnet rank-2 (Zsigmondy–Bang); BC-Sol Fermat family `1+2^{-2^j}`; D-Sol D7 (Zsigmondy for Lambert); D-Sonnet F1 (`odd(M)|c_M`). |
| **M4 Cyclotomic cell / resonance.** For `p∤b`, cell polynomial `P_u(w)`, `w` a primitive `ord_p(b)`-th root; vanishing on runs `R` gives exact word and discrepancy laws. | Dimension pairs and discrepancy locking. | I-Sol I1 (exact denominator persistence through activation, aggregated cancellation, equal pairs); E-Sol E9 (three-normal-component dyadic sum); E-Sonnet Ex. 9.4 (`T₂₀+T₂₈+T₃₅`). |
| **M5 CRT / Poisson point-process closure.** Arrival-and-carry laws with factorial moments, sieve (Selberg/Bonferroni) polynomials, stick-breaking marks. | Signed Lambert thresholds, `E(4)`, critical `E*(2)`. | G-H Sol §§1–7; I-Sol I3–I4. |

### 3.2 Track E (`W1-E-Sol` + `W1-E-Sonnet`)

#### 3.2.1 One theory, two derivations

The two teams derived the same skeleton independently (a useful, if not human, consistency check):

| Statement | `W1-E-Sonnet` | `W1-E-Sol` | Comparison |
|---|---|---|---|
| Carry lemma, finite-window triangle `H(y^L) ≤ H(x^L)+H(z^L)+log 2`, any start set | Lemma 2.1, Thm 2.2 (all three role permutations; multi-operand `log(m+1)`) | §3 `B_W(u+v) ≡ … + C_n`, `U(u+v) ≤ U(u)+U(v)` | Same proof idea. |
| `dim`/`Dim` inequalities `\|dim x − dim y\| ≤ Dim z` | Thm 4.1 | `L(u+v) ≤ min{L(u)+U(v), U(u)+L(v)}` | Same. **Not novel** (§4). |
| `d_b(x,y) = Dim_FS(x−y)` translation-invariant pseudometric, kernel `𝒟_b` = Rauzy-deterministic | Prop. 6.1–6.2 | §3 | Same; both identify `𝒟_b` with Rauzy / Bergelson–Downarowicz determinism. |
| Lower dimension is **not** a pseudometric | Example 6.3 (`dim u = dim v = 0`, `dim(u+v)=1`) | uses the asymmetric inequality instead | Consistent. |
| `K_b ⊊ 𝒟_b`, with modulus | Prop. 6.4: `Φ(δ) ≍ log 2 / log(1/δ)` | `Dim ≤ [h₂(t)+t log(b−1)]/log b` for `ρ_b < t < b^{-3}` | **Sol's modulus is quantitatively stronger** (`≈ t log(1/t)/log b`). A single statement should use Sol's; flag for audit. |
| Irrational/joint multiplication not `𝒟_b`-continuous | Prop. 6.2(ii) | §3, product of two `K_2` elements leaves `𝒟_2` (BD §§8.4–8.5, **not read by me**, see §4) | Consistent. |
| At most one remainder with `Dim < γ/2` for a `γ`-separated family; bound attained | Thm 7.2; D5 (`u = w\|_{even}`, `v = −w\|_{odd}`) | §4 packing; `u_o`, `u_e` (equality at radii `1/2`) | Same constant `1/2`; Sol adds `L(z_j) ≥ max(0, γ − r)` and finite-net / budget packing bounds `m ≤ max(1, ⌊2B/ε⌋)`. |
| Rational-grid / sparse remainders have `Dim = 0` | Prop. 8.3 | §2 `s = Σ b^{-2^k}`, `O(W log(N+W))` exceptional starts | Same. |
| Dense support but zero entropy | Thm 8.1 (bounded-coefficient transducer), Thm 8.2 (B-free) | §5 gauge `a_n = d_n + b g_n − g_{n+1}`: `g_n = 1, n+1, 1/n`; natural-boundary remark | Complementary: Sonnet bounds entropy of the *coefficient sequence*; Sol gives explicit dense *arithmetic expansions* of zero-entropy values. |
| Cancellation forces dependence | Prop. 9.1: `H(z₂\|z₁) ≤ H(R)+log 2`, polygon inequality | §6 | Same principle. |
| Three normal components, jointly deterministic sum | Ex. 9.2 (`A+B`, `−A`, `−B`), Ex. 9.3 (Stoneham pair `U+V=λ`) | `P_m(q)` ray identity: `A+B+C = q + q²/2 = 5/8`, every proper subsum normal | Sol's is the more arithmetic: it uses the functional equation `P_m(q) − P_m(q³)/3 = q^m/m` and extends to arbitrarily many components; Sonnet's `A+B`,`−A`,`−B` is minimal and generic. |
| Fixed-lattice obstruction to chronological CR-07 tails | §7 remarks | §5: `a_n = 1/n` on a density-one mask; **no** representation `a_n = e_n + 2g_n − g_{n+1}` in a fixed denominator lattice; `log den(Q_{M,N}) = N+o(N)` via primes in `(N/H, N]` | Sol gives the proof; this is M1 applied to Track E. |

**Unified transfer principle (synthesis).** For `x = y + R` there are *two* quantitative routes, with different hypotheses and different strengths:

* *entropy route* (needs only `Dim R`): `dim x ≥ dim y − Dim R`; if `y` is normal and `Δ = Dim R·log b`, every limiting `q`-word law of `x` is within `√(qΔ/2)` of uniform (Pinsker), and `limsup D_N(x) ≤ min_q [2b^{-q} + √(qΔ/2)]` (E-Sonnet Thm 4.3). It yields **floors**, and exact normality only when `Dim R = 0` (Cor. 3.1: Level 3, `R ∈ 𝒟_b`).
* *discrepancy route* (needs `R`'s orbit concentrated near one fixed point): `|D_N(x) − D_N(y)| ≤ τ_N(R) := 1 − D_N(R)` (SY-04, OP-05; E-Sol §1), iterated over a moving cutoff `J(N)`. It transfers **numerical discrepancy values**, but only for `R ∈ K_b`. Elements of `𝒟_b ∖ K_b` (`1/3`, Sturmian numbers, `1/(b+1)`) preserve normality but not `D_N`-values.

The relation between the two is `K_b ⊊ 𝒟_b` with Sol's explicit modulus, and *no converse modulus* (`d_b(1/3,0) = 0` but `ρ_2(1/3,0) = 1/2`; E-Sonnet 6.4(iii), E-Sol §3). The sharp moving-cutoff counterexample (E-Sol §2: `D_N(y+P_{J(N)}) → c`, `τ_N(R_{J(N)}) → 1−c` for `J(N)/N → c`, even with `|R_J| ≤ b^{-J}`) and E-Sonnet's prefix-to-window loss `1/θ` (§4 variant 3) are the same obstruction seen from the two sides: *smallness of the remainder as a real number, or its prefix dimension, does not control the digits at the scale `N`*. This is the content of the obstruction "smallness is not information" (BC-Sonnet §8.4; E-Sonnet §5/§7: `ln 2 = y + z` with `|z| < 2^{-m}`, `y` normal, asserts nothing).

#### 3.2.2 Theorem W2-1 (nested power-of-two CR-07 tails)

Notation (CR-07): `T_m = Σ_{j≥0} 2^{-m3^j}/(m3^j)`, `F_K = Σ_{m≤K, 3∤m} T_m`, `ln 2 = Σ_{3∤m} T_m`, `z_j = ln 2 − F_{2^j}`, base `b = 2`.

**Theorem W2-1** (Lean-supported paper proof; cyclotomic criterion `CR-01` kernel-verified, valuation step written).

1. *Block normality.* Let `K < K'` be positive integers with `3∤K'` such that the set `B = {m ∈ (K,K'] : 3∤m}` has a **unique** element of maximal 2-adic valuation. Then `Σ_{m∈B} T_m = F_{K'} − F_K` is binary normal. This holds in particular for every pair `K < K' = 2^j`.
2. *Tail packing.* For `i < j`, `z_i − z_j = F_{2^j} − F_{2^i}` is normal, hence `Dim(z_i) + Dim(z_j) ≥ Dim(z_i − z_j) = 1` and `dim(z_j) ≥ 1 − Dim(z_i)`.
3. *Consequences.* At most one `j ≥ 0` has `Dim(z_j) < 1/2`; `liminf_{j→∞} Dim(z_j) ≥ 1/2`; if some `z_{i₀}` has `Dim = η` then every other `z_j` has `dim(z_j) ≥ 1−η`. The same holds with `d⁺`: all but at most one `z_j` have `ρ₂(z_j,0) ≥ 1/2`. In particular **the entropy approximation (Cor. 4.2 of E-Sonnet) cannot be fed by the nested partial sums `F_{2^j}`**: `inf_j Dim(z_j) = 0` would be possible only at a single exceptional index, never as a limit.

*Proof of 1.* By the cyclotomic criterion (CR-01; GF-190 audit §2.1) with `b = 2`, `p = 3`, `ord_3(2) = 2`, the primitive root is `w = −1` and `Φ₂(X) = X+1`. The block is normal iff for all large scales `S = 3^k` and all cells `u ∈ [S,3S)` the cell value `P_u(−1) = Σ_{m∈B} (−1)^m 3^{-d_m}/m` is nonzero (`d_m = max{j : m3^j ≤ u}`; for `u ≥ K'` every `m ∈ B` is active). Each `3^{-d_m}` is a 2-adic unit and `v₂(1/m) = −v₂(m)`. With a unique index of maximal `v₂`, exactly one summand has the strictly smallest 2-adic valuation, so the sum is nonzero. For `K' = 2^j`: `v₂(2^j) = j` and every other `m < 2^j` has `v₂(m) ≤ j−1`. *Proof of 2–3.* `Dim(u+v) ≤ Dim(u)+Dim(v)` and `Dim(−v) = Dim(v)` (E-Sonnet Prop. 6.1; BD Prop. 4.9 in orbit-entropy language); for the lower dimension use `L(u+v) ≤ L(u)+U(v)`. ∎

This is exactly E-Sol's §4 "CR-07 nested family" argument; I restate it with the explicit sufficient condition (1) and the dimension consequences (3).

**Correction of the premise.** The brief describes the gap as `T₂₀+T₂₈+T₃₅`. That triple is the CR-06 *non-example* (non-normal, `H_u = 0` on 21 of 70 cells) and is not a consecutive block; E-Sonnet's concern was whether *consecutive* blocks `Σ_{K<m≤K',3∤m} T_m` are all normal (Thm 7.1 needs this for *every* enumeration pair). Theorem W2-1 closes it **only for blocks with a unique maximal-valuation index**. The full statement (every consecutive block, every `K<K'`) remains `Open`; the certificate is E-Sonnet's replay (576 blocks `K<22`, `K'<38`; earlier 3,792 blocks `K<70`, `K'<90`; none fail).

#### 3.2.3 Finite certificate: the set `𝒢` (computed for this note)

`𝒢 = {K' : 3∤K', and for every K < K' the block (K,K'] has a unique maximal-2-adic-valuation index among 3∤m}`. Computed for all `K' < 400` by an exact integer check (§9):

`𝒢 ∩ [1,400) = {1, 2, 4, 5, 8, 10, 11, 16, 17, 20, 22, 23, 32, 34, 35, 40, 41, 44, 46, 47, 64, 65, 68, 70, 71, 80, 82, 83, 88, 89, 92, 94, 95, 128, 130, 131, 136, 137, 140, 142, 143, 160, 161, 164, 166, 167, 176, 178, 179, 184, 185, 188, 190, 191, 256, 257, 260, 262, 263, 272, 274, 275, 280, 281, 284, 286, 287, 320, 322, 323, 328, 329, 332, 334, 335, 352, 353, 356, 358, 359, 368, 370, 371, 376, 377, 380, 382, 383}`.

Any family of cutoffs `K_0 < K_1 < …` contained in `𝒢` satisfies Theorem W2-1 verbatim. (It is a *sufficient* test for normality of the difference; ties such as `{10,14}` are exactly where the valuation argument is silent, not where a failure is known.) The characterisation of `𝒢` for all `K'` is `Open`; it is plausibly "`K'` has `5·2^a > K'` for `a = ⌊log₂ K'⌋` plus the analogous condition at lower valuations", which I did not prove.

#### 3.2.4 Unifying E4, E5, E6, E8–E9

* **E4 (discrepancy approximation, Sol)** and **E5 (entropy approximation, Sonnet)** are the two routes above. Together with E3 (countable criteria: `lim_J limsup_N τ_N(R_J) = 0`) they give a *complete decision table* of what an approximation `x = y_m + z_m` can transfer: Level 1 (`R=0`) everything; Level 2 (`R ∈ ℚ`) normality and dimensions (Wall; DLN), not simple/order-`k` normality, not `D^±` unless `R ∈ K_b`; Level 3 (`Dim R = 0`) normality and dimensions; Level 4 (`Dim R ≤ ε`) only floors (E-Sonnet §3 table, with witnesses).
* **E6 (information geometry)** is the common geometry: `d_b` is `Dim_FS` of the difference; `K_b ⊂ 𝒟_b` uniformly (Sol's modulus); the lower-dimension version fails the triangle inequality; completeness is `Open`. Irrational multiplication is not well defined on `ℝ/𝒟_b`; `𝒟_b` is closed under `+`, `−`, rational scaling and `x ↦ bx` but its closure under products is `Open` (BD give counter-constructions for the `K_2` pseudometric: `xy` and `1/y` both in `K₂` with product outside, per E-Sol; **not read by me**).
* **E7 (nested obstruction)**: the pairwise packing bound (`at most one remainder with Dim < γ/2`) applies to any family with separated heads; Theorem W2-1 is its first *unconditional* arithmetic instance for `ln 2`, and the BBP-ray enumerations of `ln 2` (binary) and `π` (hex) (SY-08) are covered by E-Sonnet Thm 7.1 verbatim (every finite sum of rays is normal). BC-Sol §7 gives a *global* strengthening for SY-08 rays: deficits satisfy `Σ_{m∈I}(1 − D(z_m)) ≤ 1` for every finite `I`, so `D(z_m) → 1` and at most `⌊1/ε⌋` remainders have `Dim ≤ 1−ε` (the pairwise `1/2` rule of E7 is the case `|I| = 2`). Note that the rational-target counterexample (E-Sonnet §7: `R = Σ c_i α_i` with `R_m` normal for every `m ≥ 1`) shows the packing is realised at the exceptional index `R_0 = R` rational.
* **E8 (dense deterministic remainders)** and **E9 (collective cancellation)** combine into the following structural statement: *dense support never decides entropy* (every normal number has dense support); a dense arithmetic series has zero entropy iff its coefficient sequence (after carry transducer) has zero entropy (Thm 8.1) — and the CR-07 complementary tails have rational coefficients `1/n` of unbounded period and a fixed-lattice obstruction (Sol §5), so none of the deterministic technology reaches them. Genuine collective cancellation of jointly normal components exists (Ex. 9.2, 9.3, Sol's `P_m` identity) but is, information-theoretically, a digit-complement relation `z₂ ≈ R − z₁` (Prop. 9.1); Möbius–Lambert `Σ μ(n)/(b^n−1) = 1/b` *does not qualify* (E-Sonnet 9.5: `c₊(m) − c₋(m) = [m=1]`).

### 3.3 Track D (`W1-D-Sol` + `W1-D-Sonnet`)

Common setting: `a_m = 1/(m 2^m)`, `R = ℤ[1/2]`, classes `g_m ∈ ℚ/R` of order `odd(m)`, a "regrouping" is a decomposition into finite blocks with sums in `R` (or `ℤ[1/S]`); *positive* means 0/1 coefficients, each index used once; *signed* means integer coefficients with multiplicity identity `Σ_G c^{(G)}_m = 1`.

| Quantity | Positive partitions (`W1-D-Sol`; SY-10, OP-19, OP-11 reconstructed) | Signed regroupings (`W1-D-Sonnet`) |
|---|---|---|
| Closing index of the group meeting `[1,N]` | `M_N ≥ (1−o(1)) N log₂N` (lower bound, every positive partition); one partition achieves `M_N ≤ N 2^{N−1}` (global unit/translation-growth construction) | every index `m` completed at cutoff `2m`; exact class-level window `w(N) = min_p q⌊N/q⌋`, `q = p^{e_p(N)}`, `⌊N/2⌋+1 ≤ w(N) ≤ p*(N)` (Thm G, Cor. G1) |
| Delay ratio | unbounded (`≥ ⌊log₂ k(p)⌋` shell lag; `p·k(p)`, `k(p) ≤ ⌈3√(4p−3)⌉` for `p ≥ 41` via Dias da Silva–Hamidoune) | exactly 2 (Cor. G2); no observation schedule helps (Thm S) |
| Open (unfinished) indices at cutoff `N` | `Ω(N log log N / log N)` (SY-10, reconstructed with PNT) | `≤ π(N)−1` (Thm B6 upper) and `≥ (1−o(1))π(N)` for *any* signed regrouping (B6 lower) |
| Block diameter ratio | unbounded | `≥ 2` for every signed regrouping (Thm D1); `=2` for the ray transducer (Thm B2); no shell-confined regrouping, signed or positive (D1.4) |
| Local certificates | `p·k(p)` with `k(p)` up to 11 for `41 ≤ p ≤ 400` | `a_p − 4a_{2p}`, `a_p − 3a_{2p} − 3a_{3p}` dyadic (Prop. U); heights 3, 4 |
| Cost | none in height; but mass bound `2^N(ln 2 − C_N) ≥ 2^{N−(1+o(1))N/log₂N}` and tracking accuracy `L ≤ (1+o(1))N/log₂N` | heights up to `≈ d/2` (transducer) or `odd(m)/2` (sparse states); positivity-based mass bounds fail |
| Unfinished-aggregate information | `v_p(den(2^N U_N)) = v_p(den(2^N A_N))` for `p∉S` (D6) | `⟨U_N,a⟩ − P_N ∈ R` ⇒ same odd denominator (Prop. I), `log den_odd = (1+o(1))N` |
| Factorial `e` | no complete positive `S`-partition for any finite `S` (Størmer: finitely many consecutive `S`-smooth pairs) | `odd(M) | c_M` for any signed block with top index `M` (Thm F1); evasion exists but is **circular** (dyadic truncation of `e`, height `≈ odd(N!)`) |

**Synthesis: one open-state calculus.** Sonnet's Theorem A1 (open vectors `U_N` with `⟨U_N,a⟩ ≡ P_N`) contains Sol's partition model as the 0/1-valued case with no reopening, and Sol's exact-cover/CRT formulation (D2–D5: `U_G ≡ 0 mod p^{h_p−e_p}`, `≢ 0 mod p^{h_p−e_p+1}` for retention depth `e_p`; reservoir criterion; deadline-König existence theorem) supplies the *finite decision procedure* for the positive case that Sonnet's Theorem G supplies in closed form for the signed case. The two descriptions meet in Sol's remark that signed multiplicity decompositions of the original positive input keep the same denominator invariant. **Both teams reach the same invariance: the odd denominator of the unfinished aggregate at the original cutoff is the denominator of the Taylor prefix.** So Track D's content is entirely about *delay and shape* (how late, how wide, how tall), and *nothing* about information: regrouping is a bijection of presentations that never reduces the `≈ N` bits of odd-denominator information in the frontier (cf. BA-52, BA-10).

**What a signed regrouping does buy.** At fixed cost in height, the frontier is pulled from `N log N` to `2N`, from `~N log log N / log N` open indices to `π(N)`, and from unbounded to bounded diameter ratio. The honest slogan is: *positivity costs a factor `log N` in delay; signs cost height `≈ odd(m)/2`; neither costs or buys information.* Whether any regrouping's *completed sums* carry digit information is not addressed (Circularity principle; open problem 5 of D-Sonnet).

**Consistency flags.** (i) Sol's lower bound `M_N ≥ (1−o(1))N log₂N` and Sonnet's SY-10 constant `1/(1+log 2)` concern different quantities (`M_N` over all `N` vs `liminf M/(p log p)` per prime); no conflict. (ii) Sonnet D1.4 for `1<r<2` needs the prime number theorem (labelled External input) while for `r ≥ 2` Bertrand suffices. (iii) Sol's D6 `log den ≥ N+o(N)` is for positive `S`-partitions with fixed finite `S`; Sonnet's Prop. I is exact for every signed regrouping with block sums in `R`; for protected primes `P`, both agree that a finite protected set costs only `O(log N)` bits (Sonnet §9: 17, 19, 28 bits for `{3,5,7}` at `N = 100, 300, 1000` against 130, 418, 1424).

### 3.4 Tracks B & C (`W1-BC-Sonnet` + `W1-BC-Sol`)

* **Grammar and invariance (Sonnet).** Sixteen rules (G-01…G-16): 11 class R (same formal series), 5 class S (substitution/value coincidence). Corollary B: every class-R rewrite has exponent-weight `ω(n) = 1/n` and the same chronological prefixes `Σ_{n≤N} 2^{-n}/n`, so BA-10/OP-11, BA-52 and BA-37 transfer *verbatim*. New frontier information can come only from non-chronological truncations, class-S substitutions, or value-level coincidences between logarithms.
* **Value-level coincidences are exhausted (Sonnet, rank-2).** `Σ a_k ln(1−2^{-k}) ∈ ℚ ln 2` iff `a ∈ ℤe₁ + ℤ(e₆−e₃−2e₂)`; the relation is `2ℓ₂+ℓ₃−ℓ₆ = ln 2` (check: `−2ln(3/4) − ln(7/8) + ln(63/64) = ln[(63/64)/((9/16)(7/8))] = ln 2`). Proof: write `2^k−1 = Π_{e|k}Φ_e(2)`, take the largest `e ∉ {1,2,6}` with `b_e ≠ 0`, and use a Zsigmondy–Bang primitive prime divisor of `Φ_e(2)`; exceptions `e = 1` (`Φ₁(2) = 1`) and `Φ₆(2) = Φ₂(2) = 3`. Since `ln(1+2^{-k}) = ln(1−2^{-2k}) − ln(1−2^{-k})`, this covers all finite integer combinations of `ln(1±2^{-k})`, so **BA-03 cannot be circumvented inside this class**.
* **Independent exclusion (Sol).** For the *plus family only* `A_j = 1+2^{-2^j} = Φ_{2^{j+1}}(2)/2^{2^j}` the Fermat numbers `F_j = 2^{2^j}+1` are pairwise coprime (`F_j = 2 + Π_{i<j}F_i`), so in a finite signed log combination with target support in `{2,3,5}` every term at `j ≥ 2` must vanish; `λ₂ln 2 + λ₃ ln 3 + λ₅ ln 5` lies in the class iff `λ₂+λ₃+2λ₅ = 0`, excluding `ln 2, ln 3, ln 5, ln 10` at *arbitrary* height and summand count. This is consistent with (and a different proof of a special case of) the rank-2 theorem restricted to powers of two (a sum-zero constraint on coefficients forces `a₁ = 0`).
* **Dyadic-rational identities escape the class (Sonnet).** `ln 2 = Σ a_j ln(1 + c_j/2^{k_j})`, e.g. `2 = (1−3/128)^{-1}(1−11/256)^{-9}(1+383/8192)^6` (`κ_min ≥ 35/8`), `I5`: `κ_min ≥ 5`; odd-denominator rate window `[1/(2κ), 1/κ]` crosses the `1/2` barrier at the price of 2-adic depth `≈ 1.8–1.97 N`. Trade-off, not a free improvement.
* **Exhaustive bounded exclusion (Sol).** The finite-search framework (exact unique factorisation, row reduction, `ℚ`-linear systems) plus the *complete* first-order hexadecimal theorem: the value map `C₁ : ℚ⁸ → ℝ`, `C₁(a) = Σ 16^{-n}Σ_{j=1}^8 a_j/(8n+j)`, has kernel `ℚK`, `K = (−8,8,4,8,2,2,−1,0)`, and the `π` fibre is `A + ℚK` with `A = (4,0,0,−2,−1,−1,0,0)`. Odd entries of `A+hK` in order `1,3,5,7` are `(4−8h, 4h, −1+2h, −h)`: classes `{1,5}` survive at `h = 0`, `{3,7}` at `h = 1/2`, all four otherwise; each retained class contributes `N+o(N)` to the log odd denominator by PNT in progressions mod 8; **minimum `2N+o(N)`** — every rational first-order eight-slot representation of `π` violates fixed prime support at native prefixes. Independence proof uses Baker plus norm/trace arguments in `ℚ(√2)`. Finite certificates: complete counts at `H = 8, m = 7` for `0, ln 2, ln 3, ln 5, ln 10, arctan(1/2), π` are `25, 2, 17, 17, 2, 15, 15`; **151,272 reverse comparisons** (71,712 bounded Stoneham-atom boxes + 79,560 factorial-schedule box candidates) all strictly separate from the nine targets; the geometric gap criterion `μ(X) ≥ G/d` covers unrestricted heights where applicable.
* **Higher polylog clocks.** `π² − 6 ln²2 = 12 Li₂(1/2)`, `ζ(3) = (8/7)(L₃ + L₁L₂ + L₁³/3)` with `L_s = Li_s(1/2)` (polynomial synthesis; BBP ladders), Broadhurst's pure cubic clock; the formal equality test over lanes decides formal identities (finite coefficient comparison); the first-order zero vector becomes a nonzero value at order two (formal vs value equality).
* **Decidability and provenance (Sol §6).** Equality of two general computable reals is co-c.e. complete even inside the normal-subclass promise (`X_M = α + Σ b^{-n}1_{M halts first at step n}`; this is distinct from BA-02, which concerns recognising normality). Provenance test: a certificate passes only if its parameters, atom formulas and schedules are fixed independently of the target's unknown digits (digit programs fail it).
* **Bridge between the two Tracks.** Sonnet proves that a *regrouping* of the Taylor series is information-free; Sol proves that *all* first-order BBP representations of `π` keep top-band poles; Sonnet (rank 2) and Sol (Fermat family, Baker) show value coincidences among the dyadic/hex atoms are finitely generated. The common summary: **exact algebra between the classical representations is finite-dimensional, and none of its identities removes the unique-pole mechanism M1**. Hence Tracks B/C jointly turn "search for a clever identity" into a short list of explicit reasons it cannot work *within the stated classes*, which is a Barrier-type (Objective 4) result with sharp class boundaries.

### 3.5 Tracks A & F (`W1-A-Sonnet` + `W1-F-Sonnet`)

* **Track A (inventory).** `coverage-manifest.toml`: all **376** registered results in exactly one of six categories (representation_synthesis 93, transfer_tool 78, cancellation_rationalization 54, limitation 52, target_constant 95, not_presently_relevant 4); `representation-graph.json`: **336 nodes, 474 edges, 7 candidate compositions** (NC-1…NC-7); **16 recovered Phase 1–20 mechanisms** (`M-24`…`M-39`) and seven uncatalogued limitations (`OBS-*`). The graph distinguishes `denominator_prime` rules from `orbit_phase` rules and refuses to hop through mechanism or template nodes. Evidence: single-model classification, mechanically validated only (§7 caveat in the Track A note).
* **Track F.** (H1) Cahen's constant `C = Σ_{k≥0}(−1)^k/(s_k−1) = Σ_{even j} 1/s_j` and CF `[0;1,1,1,D₁²,D₂²,…]` (`4, 9, 196, 16641`), `μ(C) = 3` from the CF; (H2) **γ**: BA-76's top-shell obstruction extends from dyadic to every base-`b` extrapolation `R_m^{(b)} = (m+1)H_{b^m} − m H_{b^{m+1}} = γ + ((b−1)m+b)/(2b^{m+1}) + O(…)` and to skeletons `b^j, j!, j², Fibonacci`; exact embedding `V_b(b^M−1) = R_{M−1}^{(b)} + ((M−1) − bM)/b^M`; cost law `ln den(Φ) + ln H(w) ≥ ln Π(top-shell primes)`; (H3) `1/e`: the only dyadic signed factorial groups up to index 20 are the 8 subsets containing `{3,4}` (`−1/3!+1/4! = −1/8`), against none for `e` (SY-15 re-certified to 20); (H4) `π = y_m + z_m` with tail bracket `r_{m+1}16^{-(m+1)} < z_m < (16/15)·that` and `y_n` deciding 150/150 hex digits (smallest carry margin `0.0191`); (H5) `π² = 12Li₂(1/2) + 6ln²2`; (H6) one Machin lattice for `atanh(1/251, 1/449, 1/4801, 1/8749)` gives `ln 2, ln 3, ln 5, ln 7`; (H7) pruning: 7 algebraic, 6 transcendence-open, 37 proved-transcendental roster constants, **259 = 7×37 pruned pairs** (Prop. P1); (H8) the 50×8 compatibility matrix (§8 of the F note).
* **Joint reading.** Track A shows *where* every proved template and barrier sits; Track F tests whether any roster constant escapes the established barriers. The answer, matched against Tracks B–E: **no roster constant escapes**. In Track F: γ stays under BA-76 (generalised, but `Finite certificate` plus a sketched Abel summation for the general `V_b` identity); `e/1/e/e²` stay under SY-15 and the restricted-denominator template (GF-183); Cahen enters the restricted-denominator template (GF-183, GF-195/196, BA-77); `π`, `π²` obtain digit-extraction/carry certificates but no normality route (Bailey–Crandall Hypothesis A **Conditional**). The 259-pair pruning is a one-line corollary of "rational function of a transcendental is transcendental" and should be recorded as a *remark*, not a theorem. The ranked routes of Track F (BC-10/25/26/24 rational-term series; BC-17 signed factorial; BC-44 CF structure; BC-12 split; proposals BC-06, BC-42, BC-21) are *proposals*; only `N`/`S`/`R`-coded rows carry new exact structure.

### 3.6 Tracks G, H & I (`W1-GH-Sol` + `W1-I-Sol`)

All items below carry `Paper proof + Finite certificate` (G, H) or `Paper proof` with finite replays (I). **None has been independently audited** (Stage 0 audited the Phase 37 predecessors GF-188, 189, 190, 191, 192 only, and found them standing with 0 critical, 2 moderate + 7 minor, and 3 moderate + 7 minor findings respectively; see Stage 0 reports). The Wave I improvements are *new* proofs built on those audited bases and need their own Wave III audit.

**G — signed Lambert descent.**
* `E₊(2^k)` simply nonnormal in binary for every `k ≥ 18` (previous GF-188: `k ≥ 20`); `E₊*(2^k)` for every `k ≥ 16` (previous: `k ≥ 19`); `E₊(8)` simply nonnormal in every base `2^ℓ`, `ℓ ≥ 8` (previous recorded in `CANDIDATES.md`: base `2^{12}` for `E₊(8)`, and Kernel-verified base 256 in GF-66).
* Mechanism: capped, jointly counted charges for the guarded anchor–opponent pair (`min` of two density bounds; twelve-root integer-point void polynomial), sharper small-prime saving `0.00663/k`, enclosures `F_0(200)…F_{24}(200)` at scale `10^{24}`; new bounds `f₀⁻ ≥ 0.503800` (ordinary `18 ≤ k ≤ 29`), `f₀⁻ ≥ 0.501648` (squarefree `16 ≤ k ≤ 29`), uniform `0.525609 / 0.533806` for `k ≥ 30`; negative control: the tested selector gives `0.495385` (ordinary `k=17`) and `0.492096` (squarefree `k=15`), so these methods stop there. Grouped-prime budget: mean odd-part popcount `≤ 1.164184414` (was `1.177436`); signed unit density `≤ 0.303977546` at `k = 3`; NAF floor `313/1024` at block length 8 clears the budget and all `ℓ ≥ 8` follow by superadditivity (length-seven floor `135/448` does not).
* New binary cluster envelopes: `[0.206807, 0.496200]` at ordinary `k = 18`, `[0.217475, 0.481692]` at `k = 20`, `[0.298053, 0.377341]` at `k = 78`.
* **Open:** `k = 1, 2` signed stretches; squarefree `k = 3` equality `1/4 = 1/4` between raw density and base-4/8 floors; `E₊*(8)` in bases `4, 8`; `E₊(8)` in bases `2^ℓ`, `2≤ℓ≤7`; binary simple normality below the thresholds; limiting frequencies at any fixed stretch; the critical carry comparison against `1/2` for `E*(2)` and `C/2 − 1/2` for `E(4)`.

**H — ordinary `E(4)` and critical `E*(2)`.**
* **`D⁺(E(4);2) ≤ 0.882230790 < 0.9`** (Phase 37: `< 0.928861`; `D⁺ ≤ 0.9` flagged `Open` in CANDIDATES.md). Ingredients: inner-interval escape loss `(E[(L−W)₊]+E[(W−R)₊])/k`; fourteen-root void polynomial at `(G,L,R,k) = (13,2,9,2)` giving `O₁₃ ≥ 0.929115632`; capped zero-run mass `t₀ ≥ 0.021629802`; Phase 37 radial and separated-chain bounds. **Method note:** the improvement `0.929 → 0.882` does not change the structural picture (the critical carry mean `C/2 − 1/2` comparison remains open); the value `0.9` was an internal milestone, not a natural barrier.
* **Critical `E*(2)` power savings** (`Paper proof`): upper prefix frequencies of `0^W` and `1^W` and the upper mean error of a width-`W` carry truncation are `O_A(W^{-A})` for every `A > 0`. Mechanism: disjoint growing windows (`v = ⌊W^{1/2}⌋`, `m ≍ W^{1/2}` subwindows, guard of width `v`), recurrence `S_i ≥ v − c_{right,i}`, truncated Gaussian/CRT proxy with `B₀ = O(log W)` displacement cap, one-sided cubic statistic `g(x) = −x(x−1)²` with Poisson centered moments `0, λ, λ` and `E g → 2`. Carry truncation: `0 ≤ c_j − c_j^{[W]} ≤ a + 1_{0^r} + 1_{a ≥ 2^{-r}}`.
* **Finite measurement (not a theorem):** exact full-prefix carry mean `15065/32768 < 1/2` at 32,768 cuts; width-`1,2,4,8,16` carry means `4329/16384, 6253/16384, 7363/16384, 1879/4096, 15061/32768`.
* Multi-one words from a residue and terminal carry (`11` from raw `(1,1)` carry 0 or raw `(0,2)` carry 1) give *sufficient events*; their frequencies are `Open`, BA-73 and BA-78 still apply.
* Dyadic coefficient cancellation and change of common summand: `E₊(Q) = E(Q) − 2E(Q²)`; `K(Q) = 2E(Q²) − E(Q⁴)`, `M(Q) = E(Q⁴)`; `K*(Q)+K*(Q²) = 2E*(Q²)`; the exact comparison-borrow change `I_j(P+K,M+K) − I_j(P,M) = J_j(P,K) − J_j(M,K)` shows both common-summand presentations give the same clock-level digit test up to a bounded coboundary.

**I — cyclotomic, weighted transfer, cubic, cap-two, reciprocals.**
* **Real/irrational pairs discharge `(TW)` and `(AG)`** (Phase 37 inputs) for a single-prime bounded-weight nested family: every real `0<α<β<1` with `β/(1−β) ≤ pα/(1−α)` (including irrational pairs and equality; computable pairs via rational enclosures, e.g. the single run `[4/3, √5)` at `p=3, b=2`). Proof ingredients: exact `p`-power denominator persistence through activation (I1.1, eqs. (1)–(2)), aggregated cancellation without a short-cell assumption (completion estimate `O(√(p^d) log p^d)` via lifting the exponent), word law `f_w = (1−ζ_N)b^{-|w|} + ζ_N ν[w] + o(1)` and discrepancy law `D_N = ζ_N D(ν) + o(1)` (eq. (3)).
* **Equal dimensions `α=β∈(0,1)`** by square packets `[j²,(j+1)²)` with `a_j = ⌊(2j+1)α⌋` uniform digits (order-`r` de Bruijn cycles repeated `r!` times plus a zero) and the rest a fixed periodic expansion `r₀`; e.g. `b=2, r₀ = 1/5` gives the equal pair `(2/5, 2/5)` with exact order 2 and `D⁻ = D⁺ = 6/25`; `α=β=√2/2` an irrational equal pair. **Consistency with BA-79:** BA-79 excludes equal pairs only for *frozen lacunary cyclotomic* combinations; Sol states explicitly that BA-79 still excludes a nontrivial equal pair for the nested bounded-weight cyclotomic family, so the equal-pair construction uses a *different* (arithmetic-digit) family and does not contradict BA-79. Abstract realisability of dimension pairs is classical (Doty–Lutz–Nandakumar); the extra content is the packet formula with simultaneous frequency and discrepancy laws.
* **Weighted transfer on a genuinely dense, non-grid remainder** (I2): inequality (5) with joint compression and entropy budget (`H = o(log M)` suffices); explicit full-support example `d_n = 1 + 1_{2v₂(⌊√n⌋)+3 | n} + 1_{v₃(⌊√n⌋)+2 | n}` (`b ≥ 4`): square-root-budget sum `C Σ √((2j+3)(k+2)) 2^{-j/2}3^{-k/2} < ∞`; no fixed finite grid carries almost all its phases (a `k=0` type has an off-grid phase with positive density); if `D_N(y) = O(N^{-κ})` then `D_N(y+z) = O((log N)^{-1/2})` (prefixes); concrete normal sum `y = (p−1)A_o`.
* **Cubic** (I3): exact generating factor `1/((1−X)(1−χ(p)X)) = (1−χ̄(p)X)/(1−X³)` at nonsplit primes, regrouping/inversion `F(z) = Σ_{d∈𝒟} G(z^{d³})`, `G = Σ μ(d) F(z^{d³})`; replaces the arrival stream by shells `d ≤ D` at cost `O(R/D²)`; **limitation:** the squarefree kernel still carries opposite signs in the same residue class (`3·17` vs `23` mod 7; `2·11` vs `13` mod 9), so cube-shell regrouping alone cannot give sign-free arrivals. Two-prime NN-cell cancellation with both moduli of order `N`: `Open`.
* **Cap-two** (I4.1): for a transcendental `y` in the selected cap-two field there is `L(T) = ½log_bT − O(log_b(2+loglog 4T))` with `max(𝒟_T(M), 𝒟_T(M+L)) ≥ (1−1/b)L/(2(M+L))` for every `1 ≤ M ≤ T/4`: an `Ω(log T)` lower bound at one of two nearby window lengths (numerical onset **Conditional** on the GF-179 calibration; the regime `M ≤ c₀log_bT, c₀<1/2` already has worst-window discrepancy `→1` by the zero-run argument). A square-root-scale lower bound at a prescribed larger length is `Open`. Complements, does not replace, the Candidate C upper bound.
* **Reciprocal Stoneham** (I4.2): `A/Q = J_k + t/(9U³)` with `J_k = tB⁴/U − tB²/(3U²)`: the cubic term can be removed for the *first half* of the actual reciprocal packet (reduced denominator `U²`); the second half still sees it; fixed-frequency cancellation and normality of the reciprocal remain `Open`. (I4.3) Euler-square: `liminf Σ_σ V_{σ,N}(u) ≥ ((1−u)/C_γ^{1/γ})^{γ/(γ−1)}` for `1<γ<3/2`; arithmetic gap inequality `g(13m+1) ≤ 13 g(m)`. (I4.4) Lambert lags: `H_J − H_{J+1} = 3^{d_{J+1}−(J+1)}X^{d_{J+1}}H_JH_{J+1}` and two-sided real enclosure (14) for `C_{3,2}`. (I4.5) **Finite certificate:** `Y = C₁(3)³`: gap of 150 columns at `M = 22,770,965`, reduced denominator `3¹²`, no integer `v` up to `6.388×10⁸³` has `vY ∈ ℤ`; supersedes the GF-191 threshold for the same value; asymptotic criterion: unbounded supported `M` with next gap `g ≥ (4/3+δ)log₄M` ⇒ irrationality (the unbounded sequence is `Open`).

### 3.7 Consolidated result list (what Phase 38 adds beyond Phase 37)

| ID (draft) | Content | Label | Source |
|---|---|---|---|
| `GF-197` | Entropy triangle & approximation, floors (explicit constants) | Paper proof + Finite cert; **no novelty claimed** | E-Sonnet §§2–4 |
| `GF-198` | `d_b` and `d⁺` pseudometrics; modulus; failure of lower-dimension triangle | Paper proof | E-Sonnet §6, E-Sol §3 |
| `GF-199` | Nested-decomposition obstruction; **W2-1** | Paper proof / Lean-supported paper proof (W2-1) | E-Sonnet §7, E-Sol §4, this note |
| `GF-200` | Discrepancy approximation, moving cutoff, countable criteria | Lean-supported paper proof (SY-04, OP-05 kernel) + Paper proof | E-Sol §§1–2 |
| `GF-201` | Dense deterministic remainders; fixed-lattice obstruction to CR-07 gauge | Paper proof + Finite cert; B-free part classical | E-Sonnet §8, E-Sol §5 |
| `GF-202` | Collective cancellation constructions | Paper proof + Finite cert | E-Sonnet §9, E-Sol §6 |
| `GF-203` | Signed vs positive regrouping dichotomy for `ln 2` | Paper proof (+ External: PNT, Bertrand) | D-Sol, D-Sonnet |
| `GF-204` | Global positive partitions, existence and deadline criteria, mass/accuracy bounds | Paper proof (+ Dias da Silva–Hamidoune) | D-Sol |
| `GF-205` | Regrouping obstructions for `e`, Lambert, BBP, harmonic differences, Vacca | Paper proof + Finite cert | D-Sol D7, D-Sonnet §§5–9 |
| `GF-206` | 16-rule grammar invariance; rank-2 theorem; dyadic-rational log identities | Paper proof (+ External: Zsigmondy–Bang) | BC-Sonnet |
| `GF-207` | Hexadecimal first-order fibre theorem; sparse-template exclusion; SY-08 entropy budget; 151,272 certificates | Paper proof + Finite cert (+ External: Baker, PNT, irrationality measures) | BC-Sol |
| `GF-208` | γ generalised top-shell law and cost law | Finite cert + Paper-proof sketches | F-Sonnet |
| `GF-209` | Signed Lambert thresholds `k ≥ 18/16`, `ℓ ≥ 8` | Paper proof + Finite cert (Lean-supported inputs) | G-Sol |
| `GF-210` | `D⁺(E(4);2) ≤ 0.882230790`; critical `E*(2)` power savings | Paper proof + Finite cert | H-Sol |
| `GF-211` | Real/irrational and equal cyclotomic-type dimension pairs; weighted dense transfer | Paper proof | I-Sol I1–I2 |
| `GF-212` | Cubic regrouping reduction & limitation; cap-two two-window bound; reciprocal reductions; `C₁(3)³` gap | Paper proof + Finite cert (I4.5 Finite cert) | I-Sol I3–I4 |

### 3.8 Consistency checks and issues for the coordinator

1. **Brief vs note on CR-07** — corrected above (§3.2.2): the closed gap is consecutive blocks with a unique maximal-valuation index, not `T₂₀+T₂₈+T₃₅` (non-normal, non-consecutive).
2. **E-Sonnet's Theorem 7.1 hypothesis** ("every consecutive finite sum normal") is *not* known for CR-07 in general; Theorem W2-1 supplies the subfamily version and E-Sonnet's "Conditional" label for general `K` remains correct.
3. **Moduli for `K_b ⊂ 𝒟_b`:** Sonnet's `≍ log 2/log(1/δ)` vs Sol's `≍ t log(1/t)/log b`. Sol's is stronger; the two proofs are independent; audit one.
4. **Attribution inconsistencies in the repo** (not resolved by me): (a) assignment text cites "Doty–Lutz–Nandakumar 2011"; the only version on arXiv is `cs/0602032` v1 (Feb 2006) and the repo cites ICALP 2006 / *Inf. Comput.* 205 (2007) — I found no 2011 version in the sources I read; (b) `W1-E-Sonnet` cites Becher–Heiber–Slaman (2015) for a computable absolutely normal Liouville number, while the Phase 37 ledger lists Becher–Heiber–Slaman *Fund. Math.* **226** (2014) 63–77; these appear to be two different papers (from memory, `[M]`: the *Fund. Math.* paper is on the Borel hierarchy of normality; the Liouville paper is *Math. Comp.* 84 (2015)) — verify before citing either; (c) `W1-E-Sonnet` cites Case–Lutz 2021 and `W1-E-Sol` an MFCS 2023 paper for the aligned vs sliding block-entropy characterization; (d) GF-66 (kernel-verified) gives `E₊(8)` simple nonnormality in base 256 = `2^8`, whereas CANDIDATES.md records base `2^{12}` for `E₊(8)` from GF-188; the Phase 38 claim `ℓ ≥ 8` should be stated against the exact registered scope of GF-66 and GF-188 (base 256 alone vs a family of bases) before it is called an improvement.
5. **Sol's Corollary-style bounds are single-script replays** (G, H): the checks cover finite grids; the asymptotic quantifiers (limits in `N` then `W`, Selberg/Bonferroni orders up to 14) are paper proofs relying on Phase 37 inputs (GF-176 local Gaussian factorial-moment theorem, `γ = 1/26`, `1/β = 200`, `T_max = 6`). Stage 0 audited those inputs; the new capped-charge refinement is unaudited.
6. **Scope hygiene** (matches existing Stage 0 repairs): the equal-pair realization is not a frozen-lacunary result (BA-79); the cap-two `Ω(log T)` constants are conditional on the GF-179 calibration; the `C₁(3)³` exclusion is a finite certificate only.

---

## 4. Section 12 — historical priority and literature audit

### 4.1 Verification legend

* **V** = I fetched the source text this session and read the stated passage (precise scope given). **V-partial** = part of the paper read verbatim, part only summarized by the fetch tool.
* **S** = existence, authors, venue or abstract-level content confirmed this session through search-result snippets only; the theorem statement was **not** read.
* **R** = cited from existing repository records (Phase 32–37 ledgers, Wave I notes); not re-read by me.
* **M** = not retrieved; stated from background knowledge only; **requires direct verification before any citation or priority claim**.

### 4.2 Dot

No Dot research material is accessible in this repository or in this environment. `git ls-files` has no file named for Dot; the only repository content is the recovered construction summary in `notes/phase32/literature.md` ("Dot's recovered construction": distinct primes `r_j ≡ 2 mod 3`, `α = Σ 2^{-S_j}/(3^j r_j)`), which that note itself labels as an independent reconstruction from a *summary* because Dot's full private report was unavailable; the Phase 21, 35 and 37 notes record that the report was still unavailable and a web search for "Dot" returned nothing. I did not search again beyond the repository. **No Dot source is described as reviewed in this note, and no priority conclusion involving Dot's work is drawn.** (Likewise the OpenAI report "Ordinary two-point correlations of multiplicative functions", 24 Sep 2026, is `M`-tier in the Phase 37 ledger: not retrieved.)

### 4.3 What I directly verified this session

| Source | Status | What was read / found |
|---|---|---|
| Bergelson–Downarowicz, *On preservation of normality and determinism under arithmetic operations*, arXiv:2506.12929 (v1, 15 Jun 2025, 67 pp, math.DS; no journal reference found; **preprint**) | **V-partial** | **Theorem 3.12**: "A real number `y` is deterministic in base `r` iff for any `x ∈ 𝒩(r)`, `x+y ∈ 𝒩(r)`; that is `𝒟(r) = 𝒩^⊥(r)`" (determinism per Def. 3.10 via subexponential complexity; Rauzy's noise definition not used, Remark 3.13). **Proposition 4.9** (fixed base `r`, any `x,y ∈ 𝕋`, no ergodicity/independence hypotheses): lower orbit entropy of `x+y` satisfies `max{0, h₋(x)−h⁺(y), h₋(y)−h⁺(x)} ≤ h₋(x+y) ≤ min{log r, h₋(x)+h⁺(y), h⁺(x)+h₋(y)}`; upper orbit entropy of `x+y`: `h⁺(x+y) ≤ min{log r, h⁺(x)+h⁺(y)}`, the latter attributed to **Kamae**; Cor. 4.10: if entropies exist, `\|h(x)−h(y)\| ≤ h₋(x+y) ≤ h⁺(x+y) ≤ h(x)+h(y)`. The bar placement was reconstructed from extracted text and from the Følner version (Prop. 6.8); check the PDF. Also Cor. 4.11(1), Thm 4.29 (necessity/sufficiency directions), Thm 4.6 (circle). **Sections 6.4–8 (including §§8.4–8.5 on products `xy`, `1/y`) were not retrieved verbatim**; the intro says Section 8 gives a normal `x` and deterministic `y,z` with neither `xy` nor `xz` normal. |
| Doty–Lutz–Nandakumar, *Finite-state dimension and real arithmetic*, arXiv:cs/0602032 (v1, 9 Feb 2006, 15 pp; arXiv record has **no** journal reference) | **V-partial** | Read verbatim: Observation 4.1 (`dim(m+α) = dim(−α) = dim(α)`, same for `Dim`, integers `m`), Lemma 4.2 ("main lemma": `dim(mα) = dim(α)` for positive integers `m`, `α ≥ 0`), Theorem 3.4 (`\|dim_FS(S) − dim_FS(T)\| ≤ δ⁺(S,T)` for sequences) and Cor. 3.5. From the fetch tool's *summary* only (not verbatim): the main theorem labelled "Theorem 4.3": for every `k ≥ 2`, every nonzero rational `q` and every real `α`, `dim^{(k)}(q+α) = dim^{(k)}(qα) = dim^{(k)}(α)` and the same for `Dim`; abstract mentions an entropy-rate/Schur-concavity proof and a new proof of Wall's 1949 theorem. The paper states translation and scaling separately; invariance of `x ↦ qx+r` is their composition (my inference). **No sum inequality `dim(x+y) ≥ dim x − Dim y` for non-rational `y` appears in what I read.** Publication data (ICALP 2006; *Inf. Comput.* 205 (2007)) **not confirmed** by me. |
| Cellarosi–Sinai, *Ergodic properties of square-free numbers*, J. Eur. Math. Soc. **15** (2013), no. 4, 1343–1374, DOI 10.4171/JEMS/394; arXiv:**1112.4691** | **S** | Search results give the abstract-level statement: the square-free system (the natural invariant measure on square-free numbers, "Mirsky measure") is **not weakly mixing and has zero measure-theoretic entropy**; isomorphic to a translation on a compact abelian group. **Correction:** arXiv:1112.4785 (which I tried first) is an unrelated physics paper; the correct arXiv number is 1112.4691. Cellarosi–Vinogradov extend to `k`-free integers in number fields (arXiv:1304.0214, **S**). |
| Kułaga-Przymus–Lemańczyk–Weiss, *On invariant measures for 𝓑-free systems*, arXiv:**1406.3745** | **S** | Found by search; abstract/venue (Proc. LMS 2015) **not confirmed** by me. Search records indicate B-free subshifts are intrinsically ergodic (unique measure of maximal entropy) while the Mirsky measure has zero entropy; Peckner (square-free case) and a later paper on the Gibbs property are also reported (**S/M**). |
| El Abdalaoui–Lemańczyk–de la Rue, *A dynamical point of view on the set of 𝓑-free integers*, arXiv:**1311.3752** | **S** | Found by search; reported to prove that the characteristic function of 𝓑-free integers is generic for a shift-invariant (Mirsky) measure (Erdős case) and to extend Sarnak's square-free flow. The exact genericity and zero-entropy theorem statements were **not read**. |

### 4.4 Principle-by-principle priority audit

For each Phase 38 general principle: closest prior art, what is *not* claimable, and what may be claimed as repository-new *subject to specialist confirmation*.

| # | Phase 38 principle | Closest prior art (status) | Allowed claim |
|---|---|---|---|
| P1 | **Entropy additivity / approximation** (`x=y+z`: `dim x ≥ dim y − Dim z` etc.; E5, Cor. 4.2) | Bergelson–Downarowicz Prop. 4.9 and Cor. 4.10 (**V**); Kamae 1973 for the upper bound (attributed *within BD*, **V-partial**; original paper **M**); Doty–Lutz–Nandakumar for rational `z` (**V-partial**); Wall 1949 (**M**); Rauzy 1976 (**M**; via BD Thm 3.12 **V**); Schnorr–Stimm 1972, Bourke–Hitchcock–Vinodchandran 2005, Dai–Lathrop–Lutz–Mayordomo (2004) for the block-entropy characterization (**R/M**) | **No novelty.** Present as a corollary of BD Prop. 4.9 translated via finite-state-dimension = lower/upper entropy over limit measures (E-Sonnet Lemma 1.2). Local value only in: the *finite-window* form with explicit `log 2` and arbitrary start sets (moving windows, finite prefixes); the Pinsker/`D_N ≤ TV + 2b^{-q}` quantitative floors (E-Sonnet Thm 4.3); sharpness examples (`w − w\|_{kℤ}`); the explicit three-role finite certificate. |
| P2 | **`d_b(x,y) = Dim_FS(x−y)` pseudometric, kernel `𝒟_b`** | `𝒟_b` = Rauzy-deterministic numbers (BD Thm 3.12, **V**); the pseudometric structure and its relation to the Ornstein `d̄`-metric and Besicovitch/`d̄` continuity of entropy (Ornstein; **M**) | The pseudometric packaging is elementary (follows from P1). New to the repo: comparison with the *numerical discrepancy* pseudometric `d⁺` (OP-05), `K_b ⊊ 𝒟_b` with explicit modulus, the irreducibility of lower dimension. Prop. 6.5 (Besicovitch comparison) is the Ornstein-type `d̄` continuity of entropy and is **not** claimed new. Specialist check needed on whether a `d_b`-completeness or `K_b ⊂ 𝒟_b` statement already appears in the deterministic-sequence literature. |
| P3 | **Nested-decomposition tail packing**; W2-1 | None found for this exact packing; it is a one-line consequence of the triangle inequality (P1). BD §§8.4–8.5 (not read) concern products. | Do **not** claim the inequality. Claim the *application*: an unconditional obstruction to feeding the entropy approximation with nested CR-07/BBP ray partial sums, and the sharp attainment examples. Priority search by a specialist is cheap and recommended. |
| P4 | **B-free / squarefree constants are deterministic** (Thm 8.2) | Cellarosi–Sinai (**S**): zero entropy of the Mirsky measure of the square-free system; Kułaga-Przymus–Lemańczyk–Weiss, El Abdalaoui–Lemańczyk–de la Rue (**S**) for B-free systems; Mirsky (1947, **M**) for pattern frequencies; Sarnak, *Three lectures on the Möbius function, randomness and dynamics* (**M**). | **Reproof of known content.** Distinguish *measure-theoretic* entropy of the Mirsky measure (zero) from *topological* entropy of the B-free subshift (positive; intrinsic ergodicity, per **S** records). `dim_FS = Dim_FS = 0` of the characteristic point `z_B` equals zero entropy of every limit measure; genericity of the indicator for the Mirsky measure is the cited input. The elementary subadditivity proof is self-contained; do not list as a new theorem. The corollary "deterministic ⇒ normality-preserving" is BD Thm 3.12 applied; the repo should say "consequence of known results". |
| P5 | **Unique-pole / top-band denominator persistence** (M1) | Classical: Kürschák (1918) and Nagell (1923) non-integrality of harmonic-type sums via the 2-adic or largest-prime-power term; Bertrand's postulate (**M**) | **No novelty claimed for the mechanism.** New: its systematic use to prove invariance under *every* positive or signed regrouping, the exact class-level window and sparse-state counts (P6). |
| P6 | **Positive-vs-signed dichotomy, open-state calculus, class-level window `w(N)`** (Thm A1, G, D1, B2, B6) | Zero-sum and modular subset-sum theory: Cauchy–Davenport (**M**), Erdős–Heilbronn / Olson / Davenport constant of cyclic groups (**M**), Dias da Silva–Hamidoune, *Bull. LMS* **26** (1994) 140–146 (**R**: DOI recorded in D-Sol; theorem not re-read); Egyptian fractions: Erdős–Graham (**M**), Croot (Annals 2003) and Bloom (2021 preprint; venue not verified) (**M**); the Phase 18/19 notes SY-10, OP-19 (**R**) | Core group-theoretic facts (translation growth; any `D−1` units give every target; König) are classical; the Egyptian-fraction literature concerns *existence of sums equal to 1* not *delay/diameter/open-state counts for a dyadic-weighted series with completion at cutoffs*. Claimable (pending specialist read): the exact open-state equivalence, the class-level window formula, sharp delay ratio 2, `π(N)−1` open-state bound and its comparison with the positive regime, and the information-invariance corollary. **Recommend an explicit comparison paragraph with Egyptian-fraction and `p`-adic-cancellation results (Croot, Bloom; Nagell-type results) before release.** |
| P7 | **Rank-2 theorem; Fermat-family exclusion** | Zsigmondy, *Monatsh. Math. Phys.* **3** (1892) 265–284 (DOI 10.1007/BF01692444 recorded in D-Sol; **R**); Bang (1886; **M**); Carmichael (1913; **M**); Baker (1966–67; **M**); rank statements for multiplicative groups generated by `2^k−1` (standard; **M**) | Primitive prime divisor is **External input**, not claimed. Claimable: the explicit lattice `ℤe₁ + ℤ(e₆−e₃−2e₂)` for relations in `ℚ ln 2` and its consequence for BA-03. Exceptions `e ∈ {1,2,6}` correspond to the known Zsigmondy exception `(2,6)`. A specialist (S-unit equations) should confirm no earlier statement of this lattice. |
| P8 | **Hexadecimal first-order fibre theorem** | BBP (Bailey–Borwein–Plouffe, *Math. Comp.* **66** (1997) 903–913; **R**: DOI 10.1090/S0025-5718-97-00856-9 recorded in BC-Sol; not re-read); Bellard's formula (**R**, bellard.org per BC-Sol); Machin (1706, **M**) / Gauss; Baker's theorem on linear forms in logarithms (**M**); Broadhurst (arXiv:math/9803067; **R**) | The BBP zero identity `8Li₁(1/2) − 8ReLi₁(i/2) − 16ReO(z) = 0` is already known (BC-Sol cites BBP (1.2),(1.5) and GF-60). Claimable: the *completeness* (kernel = `ℚK`) with Baker/norm independence, the survival structure `(4−8h,4h,−1+2h,−h)` and the minimum `2N+o(N)`. Each step used only standard tools; novelty is the classification. |
| P9 | **Mahler functions, transcendence exclusion, periods** | Mahler (1929; **M**); Nishioka, *Mahler functions and transcendence*, LNM 1631 (1996; **M**); Adamczewski–Bugeaud, *Ann. of Math.* **165** (2007) (**M**) for no automatic/Sturmian algebraic irrationals; Lindemann–Weierstrass, Hermite–Lindemann, Roth (1955), Ridout (1957) (**M**); Kontsevich–Zagier, *Periods* (2001; **M**) | Used as **External input** (Track F Props. P2, P3; BC-Sol Hermite–Lindemann for the constant term). The 259-pair pruning is a trivial corollary and should not be advertised. No Mahler-method or period-theoretic novelty is claimed. Irrationality-measure cutoffs for `ln 2, ln 3, π, π², ζ(3)` used by BC-Sol come from Marcovecchio, Wu–Wang, Zeilberger–Zudilin, Zudilin, Rhin–Viola (**R**: URLs recorded in BC-Sol, not re-read). |
| P10 | **BBP / Bellard / Machin identities** | as P8 | No novelty; Bellard's weight `−1/1024` cross-stride cancellation re-derived as an explicit two-stride identity (`8` at `4n+2`, `20` at `10n+5`); labelled a re-derivation. |
| P11 | **Vacca partial sums; dyadic harmonic extrapolation `R_m`** | Vacca, *Quart. J. Pure Appl. Math.* **41** (1909–10) 363–364 (**R**, via Sondow–Zudilin); Addison (1967; **M**, not retrieved); Sondow–Zudilin, *Ramanujan J.* **12** (2006) 225–244 (**R**, TeX read in Phase 37, includes base-`q` asymptotics) ; Sondow, Proc. AMS **131** (2003) 3335 (**R**, abstract-level); Kalisch et al., arXiv:2610.13919 (**R**, TeX read in Phase 37) | `R_m = V(2^{m+1}−1) + (m+2)/2^{m+1}` is Vacca's partial sum: **zero novelty** (Phase 37 already says so). The base-`b` generalisation `V_b(b^M−1) = R_{M−1}^{(b)} + …` is an Abel summation and is *probably known* from the base-`q` formulas of Sondow–Zudilin: do not claim novelty without checking. The new content is the generalised top-shell obstruction and cost law (BA-76 extension), a barrier statement. |
| P12 | **Cahen's constant: Egyptian form, CF, `μ(C) = 3`** | Cahen (1891; **M**); Davison–Shallit, *Monatsh. Math.* **111** (1991) 119–126 (**R**: transcendence via Roth, CF with square partial quotients); Duverney–Shiokawa, *Monatsh. Math.* **191** (2020) 53–76 (**R**; the equality `μ(C)=3` is attributed to this paper by a secondary source and is *unverified*); Sondow, arXiv:2009.14644 (**R**); `arXiv:2202.10738` (**R**) | **Reconstruction.** `C = Σ_{even j} 1/s_j` and the CF `[0;1,1,1,4,9,196,16641,…]` are known; claim nothing for H1. No published restricted-denominator exponent-2 statement for `C` was found in Phase 37; the mechanism is elementary (Legendre–Fatou plus Sylvester coprimality) — corollary-grade (BA-77 and GF-195/196 are the repository's own). |
| P13 | **Finite-state dimension / dense deterministic expansions / dimension pairs** | Dai–Lathrop–Lutz–Mayordomo, *Theoret. Comput. Sci.* **310** (2004) (**M**; Phase 37: only the 2001 ICALP version surfaced); Bourke–Hitchcock–Vinodchandran, *Theoret. Comput. Sci.* **349** (2005) 392–406 (**R/M**); Doty–Lutz–Nandakumar (**V-partial**); Becher–Heiber–Slaman (**M**, see §3.8 item 4b) | Abstract realisability of every pair `0≤α≤β≤1` is classical (cited via DLN intro by I-Sol, **R**). Claim only the *arithmetic* constructions (cyclotomic nested family with exact word/discrepancy laws; square packets; the dense full-support `d_n`) and their discharge of `(TW)`/`(AG)`. Distinguish from `GF-34` (order-`L`-normal nonnormal reciprocals) as already done in Candidate B. |
| P14 | **Erdős–Borwein / `E(2^k)` digit asymmetry (Track G/H)** | Erdős (1948) and Borwein (1991) (**R/M**, irrationality); Bailey–Borwein–Crandall–Pomerance (2004; **R**); Crandall (2012; **R**); Campbell, arXiv:2605.24160 (**R**, unrefereed, AI-assisted); Mira Cult / Captain Sude public repositories (**R**, unrefereed); Tao–Teräväinen, arXiv:2512.01739 (**R**, unrefereed) | Phase 37 ledger found no prior art for the `1/3` law or the large-`k` simple nonnormality bounds; Phase 38 thresholds inherit that status (search-limited, not exhaustive). |

### 4.5 Source ledger status summary

* **V (read this session, partly):** BD arXiv:2506.12929 (Thm 3.12, Prop. 4.9, Cor. 4.10, Cor. 4.11(1), Thm 4.6; not §§6.4–8); DLN arXiv:cs/0602032 (Obs. 4.1, Lemma 4.2, Thm 3.4, Cor. 3.5; main theorem only via summary).
* **S (snippets only):** Cellarosi–Sinai (JEMS 15 (2013) 1343–1374; arXiv:1112.4691), Cellarosi–Vinogradov (arXiv:1304.0214), Kułaga-Przymus–Lemańczyk–Weiss (arXiv:1406.3745), El Abdalaoui–Lemańczyk–de la Rue (arXiv:1311.3752).
* **R (repository records):** Zsigmondy, Dias da Silva–Hamidoune, BBP, Bellard, Broadhurst, Baker (as cited in BC-Sol/D-Sol), Marcovecchio, Wu–Wang, Zeilberger–Zudilin, Zudilin, Rhin–Viola, Granville (Wieferich quotient), Størmer, Erdős–Turán, Bourke et al., Stoneham, Davison–Shallit, Duverney–Shiokawa, Sondow, Sondow–Zudilin, Vacca (via S–Z), Kalisch et al., Aptekarev, Rivoal, Campbell, Tao–Teräväinen, Manai, Baker–Banaji, Li, Kaufman, Queffélec–Ramaré, GGPY series (Phase 37 tiers P/A/S).
* **M (not retrieved by anyone in this repository trail; require direct verification):** Kamae (1973), Weiss (1971), Kamae–Weiss (1975), Rauzy (1976), Wall (1949), Schnorr–Stimm (1972), Bang (1886), Carmichael (1913), Kürschák (1918), Nagell (1923), Mirsky (1947), Sarnak's lectures, Ornstein, Cahen (1891), Addison (1967), Nishioka (1996), Adamczewski–Bugeaud (2007), Roth, Ridout, Mahler, Lindemann–Weierstrass, Kontsevich–Zagier, Croot, Bloom, Erdős–Graham, Cauchy–Davenport, Machin/Gauss, Brent–McMillan, Becher–Heiber–Slaman (both papers), Dai–Lathrop–Lutz–Mayordomo (2004 journal), Lutz–Mayordomo, Case–Lutz.

### 4.6 Rules I recommend for every Phase 38 manuscript text

1. Never state the entropy additivity theorem as new; cite BD Prop. 4.9 (and Kamae for the upper inequality, via BD) and DLN; then state the finite-window form as a lemma.
2. Never state the B-free/squarefree zero-entropy fact as new; cite Cellarosi–Sinai and the 𝓑-free literature after reading the exact theorem statements (including the measure vs. topological entropy distinction).
3. State Cahen's CF, `μ(C)`, Vacca's partial sum and the Machin/BBP/Bellard identities as known; limit new claims to the barrier statements built on them.
4. For unrefereed 2025–2026 preprints (Campbell, Tao–Teräväinen, Menon, Kalisch et al., BD), say "preprint, not peer reviewed"; BD in particular has no journal reference that I found.
5. For every `M`-tier source: read the statement before it appears in a bibliography.

---

## 5. Candidate manuscript readiness (A–E and new Candidate F)

Category scale used in `papers/CANDIDATES.md`: 4 = merits immediate release consideration; 3 = strong candidate for a future public preprint; 2 = ready for targeted specialist review. All recommendations are advisory; none was reviewed by a human.

### 5.1 Candidate F — *Arithmetic Representation Synthesis, Cancellation and Information-Preserving Remainders*

**Decision: add Candidate F, provisionally, at Category 2 (targeted specialist review), contingent on Wave III audit. Do not add it as a catalogue.** The justification must be theorems with arithmetic consequences, not infrastructure.

*Proposed core theorems (all general, each with a named arithmetic application):*

| # | Theorem | General? | Arithmetic application | Evidence (inherited) |
|---|---|---|---|---|
| F1 | **Open-state equivalence** (signed regroupings ⇔ integer open vectors `U_N` with `⟨U_N,a⟩ ≡ P_N`), **class-level window** `w(N)` and exact signed delay ratio 2; no observation schedule helps | any rational series, any radix `b` and prime support `S` | `ln 2`: `m` completes at `2m`; Vacca weight-gap anomaly (ratio 3 at 7²); BBP ratio ≈ 4 | Paper proof; finite certificates `N ≤ 1500` |
| F2 | **Information invariance**: unfinished aggregate keeps `v_p(den)` for `p∉S`; `log den_odd = (1+o(1))N`; unique-pole persistence for positive partitions too | any regrouping | `ln 2` Taylor; Lambert (Zsigmondy: no complete positive partition), harmonic differences, BBP, polylogarithms `Li_s(1/b)` (depth `sN`) | Paper proof (+ PNT) |
| F3 | **Positive vs signed dichotomy**: `M_N ≥ (1−o(1))N log₂N`, open states `Ω(N loglogN/logN)` vs `≤ π(N)−1`; unbounded vs 2 diameter ratio; no shell-confined regrouping | `ln 2` Taylor (general version for series whose classes have the nested-order property) | quantifies the cost of positivity | Paper proof (+ Dias da Silva–Hamidoune, PNT) |
| F4 | **Factorial obstruction and its signed counterpart**: `odd(M) | c_M`; evasion circular | `e`, `1/e`, `e²` | SY-15 as a height phenomenon; `1/e` has `{3,4}`-type sporadic groups | Paper proof + finite cert (`≤ 20`) |
| F5 | **Hexadecimal first-order fibre theorem** (kernel `ℚK`; `≥ 2` odd classes survive; `2N+o(N)`) | the BBP clock; method generalises to periodic clocks (lower bound `s₀L/(φ(L)j₀(j₀+1))`) | `π`, `ln 2, ln 3, ln 5, arctan(1/2)` | Paper proof (Baker, PNT) |
| F6 | **Rank-2 theorem** for `ln(1−2^{-k})` (BA-03 closure) and Fermat-family exclusion | dyadic logarithm combinations | `ln 2` | Paper proof (Zsigmondy–Bang) |
| F7 | **Tail packing (E7) and W2-1** | any family with separated heads | `ln 2` (CR-07 power-of-two tails), BBP rays for `π`, `ln 2` | Paper / Lean-supported paper proof |
| F8 | **Comparison theorem `K_b ⊊ 𝒟_b`** with explicit modulus and no converse | any radix | links the repository's numerical-preserver kernel to Rauzy determinism | Paper proof |
| F9 | **Fixed-lattice obstruction** to chronological CR-07 gauge representations and dense zero-entropy expansions | CR-07 / dense arithmetic series | `ln 2` | Paper proof |

*Excluded from F (cite instead):* entropy additivity (BD, Kamae, DLN), B-free zero entropy (Cellarosi–Sinai et al.), the representation graph and 376-result manifest (supplementary data/appendix, **not** a theorem), the 50-constant matrix, the 259-pair pruning (a remark), γ extrapolation and Cahen CF (reconstructions/finite certificates; at most one page in an application section).

*Strengths.* Meets research objective 4 (limitations) in a precise, quantifiable form; gives a unified explanation of ten Phase 18–38 barriers (BA-03, 10, 11, 36, 37, 52 and the new ones); all core statements are elementary or standard-input paper proofs with finite certificates, so they are auditable by a specialist reader.

*Weaknesses (honest).* It proves **no** normality, nonnormality or discrepancy statement for any named constant; much is structural. The strongest theorems (Thm G, B6, hex fibre) are elementary once set up, and the mathematical significance rests on whether specialists find the *classification form* valuable. Priority risk P6 (Egyptian-fraction / `p`-adic cancellation literature) is unchecked. Several inputs are single-model derivations (D-Sonnet, E-Sonnet) or single-script replays.

*Gates before release consideration:* (a) Wave III adversarial audit by a third provider of F1, F3, F5, F6, F7, F8, F9; (b) Lean formalisation of the finite-combinatorial cores (candidates: Theorem A1 open-state equivalence over `ℤ`, Lemma H hitting criterion, the transducer `B2` identity, the rank-2 lattice modulo the cited Zsigmondy theorem, W2-1 given CR-01) via Hail `lake build`; (c) specialist priority read on `p`-adic/Egyptian-fraction and S-unit/Zsigmondy literature (§4.4 P6–P7); (d) all `M`-tier references of §4.5 read; (e) explicit label separation (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `External input`, `Open`) and the statement that cross-model review is not independent human peer review.

*Suggested index entry (draft, for `papers/CANDIDATES.md`, not edited here):* "**Candidate F — Arithmetic representation synthesis, cancellation and information-preserving remainders (`GF-197`–`GF-208`, `BA-80`–`BA-91`).** *Provisional; theorem paper.* Establishes the exact open-state calculus and class-level window for regroupings of rational series, the sharp positive-vs-signed delay dichotomy for the Taylor series of ln 2, information invariance of the unfinished aggregate, the factorial height obstruction, the complete first-order hexadecimal fibre of π with minimal pole retention, the rank-2 closure of dyadic logarithm identities and an unconditional tail-packing obstruction for nested CR-07 and BBP-ray approximants. No digit-distribution claim about a named constant. Cross-model review is not independent human peer review."

### 5.2 Updates to Candidates A–E

| Cand. | Phase 37 status (CANDIDATES.md) | Phase 38 gains | Recommendation |
|---|---|---|---|
| **A** Signed Lambert simple nonnormality | Strongest standalone; `k ≥ 20 / 19`; bases 4, 8, 16 for `k ≥ 4`, base `2^{12}` for `E₊(8)` | `k ≥ 18` (`E₊`), `k ≥ 16` (`E₊*`), `E₊(8)` in base `2^ℓ`, `ℓ ≥ 8`; new envelopes; grouped-prime budget; negative controls (selector fails at ordinary `k=17`, squarefree `k=15`) | Remains the strongest standalone candidate; **freeze the threshold** (each phase lowered it by a few units: 78 → 20 → 18) and publish the *method with a threshold table* rather than chase `k`. **Do not cite `k ≥ 18/16`, `ℓ ≥ 8` in any release text until the Wave III audit of the capped-charge improvement.** Reconcile `ℓ ≥ 8` with GF-66 (base 256) and GF-188 (base `2^{12}`) scopes (§3.8). Category 4 target *after* audit; today Category 3 for the new thresholds (the Phase 37 theorem at `k ≥ 20/19` retains its audited status). |
| **B** Cyclotomic dimension spectra | Strong standalone; rational pairs; arbitrary-order normality; `p∣d` laws | **Real and irrational pairs** `0<α<β<1` incl. equality in the odds bound; **equal pairs** `α=β∈(0,1)` via square packets with exact order and discrepancy laws; aggregated cancellation without short-cell assumption; weighted dense transfer I2; mixed prime-power results and the explicit open two-prime NN-cell gap | **Upgrade**: the pair classification becomes real-valued and `(TW)`/`(AG)` are discharged, which is the main missing hypothesis of Phase 37. Present equal pairs honestly as an arithmetic-digit construction compatible with BA-79 (not a frozen-lacunary cyclotomic one) and note abstract realisability is classical. Category 3 → target 4 after audit of I1 (long proof, no independent derivation yet). |
| **C** All-length moving-window cap-two | Natural Paper XVI v3 upgrade; must cite Manai | I4.1 `Ω(log T)` lower bound at one of two nearby window lengths (conditional numerical onset) | Keep as v3 upgrade; add I4.1 as a complementary sharpness statement; Manai priority risk unchanged; `Open`: `√`-scale lower bound. Category 3 unchanged. |
| **D** `E*(2)` seam, Gaussian fluctuations, hierarchy, `E(4)` | Ready for specialist review; `D⁺(E(4);2) < 0.928861`; `D⁺ ≤ 0.9` open | `D⁺(E(4);2) ≤ 0.882230790 < 0.9`; critical `E*(2)`: `O_A(W^{-A})` frequencies of `0^W`, `1^W` and carry truncation; floor-free window identities (kernel) retained | Upgrade to "**strong candidate**", but (i) the numerical value is the output of a single optimisation replay and needs independent re-derivation, (ii) `<0.9` was an internal target, not a mathematical barrier (the critical carry mean `C/2−1/2` is the open structural question), (iii) state the power-saving theorem as the main new theorem (it is conceptual: constant-word frequencies decay faster than any power) and the `E(4)` bound as a corollary-level numerical improvement. Category 3 after audit. |
| **E** Restricted denominators, 4th ln 2 clock, plastic-number Apéry tree | Methods & frontiers paper | γ generalised shell law (Finite certificate + sketches); Cahen CF (reconstruction); `1/e` `{3,4}`; Machin lattice; 259 pairs | **Little publishable novelty gained.** Most Phase 38 additions are reconstructions, finite certificates or remarks. Keep Candidate E as is (Category 2, specialist review), fold the γ barrier into Candidate F's applications (or leave it as a registered barrier), and do not combine E with F. |

### 5.3 Manuscript-sequencing advice

1. F and A/B/D are independent; F is the only Phase 38 manuscript whose *core* is new in Phase 38 and whose arguments are elementary enough for rapid audit. A, B, D depend on long single-team analytic arguments that should be audited first.
2. Release order suggestion (advisory): A (audited) → B → D → F → C v3 → E.
3. Do not release anything that depends on `M`-tier priority claims until §4.5 is cleared.

---

## 6. Open problems exposed by this synthesis (Wave III targets)

1. **W2-1 extension:** characterise `𝒢` (all `K'` with unique-valuation blocks); prove normality of every consecutive CR-07 block (including ties like `{10,14}`) or find a non-normal block.
2. **Completeness of `(ℝ/𝒟_b, d_b)`; closure of `𝒟_b` under products** (BD §§8.4–8.5 should be read: it contains counterexamples for the `K_2` pseudometric).
3. **Existence of an infinite family with all `Dim = 1/2` and pairwise normal differences** (E-Sonnet open (c)).
4. **Positive partitions:** is the open-state count `≫ N(log log N)^c/log N` or larger; polynomial bound on `M_N`; signed regrouping with height ≤ a power of block diameter and delay ratio 2.
5. **Digit information in completed sums** of any regrouping (the circularity principle).
6. **Critical `E*(2)` and `E(4)` carry means** vs `1/2` and `C/2−1/2`; binary simple normality for `E₊(8)`; `E₊(2^k)` for `k < 18`.
7. **Two-prime NN-cell cancellation** with both moduli of order `N` (I1.4); square-root-scale cap-two lower bound; fixed-frequency cancellation for the reciprocal Stoneham packet second half; unbounded gap sequence for `C₁(3)³`.
8. **γ:** a bounded-height cancellation of the top shell outside the base-`b`/skeleton classes (BA-76 generalisation says none found).
9. **Search-limited priority claims** (P3, P6, P7, P8) need specialist reads.

---

## 7. Draft registry proposals `GF-197`+ (TOML-ready; not applied)

Format follows `docs/registry/SCHEMA.md` (`id, title, topic, status, statement, scope, proof, inputs, computation, related`). All statements are plain Unicode single-line strings. Status choices are conservative (`paper`/`computation`); the coordinator may upgrade a status to `lean+paper` only if declarations are added. Every entry carries: *cross-model review is not independent human peer review.* Proof paths point to Wave I notes (all exist); scripts exist under `scripts/phase38_*.py`.

```toml
[[result]]
id = "GF-197"
title = "Finite-window entropy triangle and entropy approximation with quantitative floors"
topic = "discrepancy"
status = "paper"
statement = "For reals x = y + z in any radix b, every finite start set and every window length L: H(y^L) ≤ H(x^L) + H(z^L) + log 2 in all three roles, and H(y^L) ≤ H(x^L) + H(z₁…z_m^L) + log(m+1) for m summands. Hence dim x ≥ dim y − Dim z and Dim x ≥ Dim y − Dim z (and the reverse upper bounds). If x = y_m + z_m with every y_m normal and inf_m Dim z_m = 0, then x is normal. With Δ = (1 − dim y + Dim z) log b every limiting q-word law of x is within total variation √(qΔ/2) of uniform and limsup D_N(x) ≤ min over q of (2b^(−q) + √(qΔ/2))."
scope = "Epistemic: Paper proof with Finite certificate of the finite exponentiated form. No novelty claimed for the dimension inequalities: they restate Bergelson–Downarowicz arXiv:2506.12929 Proposition 4.9 (orbit entropy sums, upper inequality attributed there to Kamae) and the Doty–Lutz–Nandakumar rational case in finite-state-dimension language. Local content: finite windows with explicit log 2, arbitrary start sets, the Pinsker and D_N ≤ TV + 2b^(−q) floors, sharpness examples, prefix-to-window loss factor 1/θ. Does not claim normality of any named constant."
proof = ["notes/phase38/w1-collective-remainder-sonnet.md", "notes/phase38/w2-synthesis-literature-sonnet.md"]
inputs = ["Block-entropy characterization of finite-state dimension (Bourke–Hitchcock–Vinodchandran 2005; Dai–Lathrop–Lutz–Mayordomo 2004).", "Bergelson–Downarowicz arXiv:2506.12929 (unrefereed preprint)."]
computation = ["scripts/phase38_collective_remainder_sonnet.py"]
related = ["GF-103", "GF-181", "GF-190", "GF-192"]

[[result]]
id = "GF-198"
title = "Information pseudometric d_b and its comparison with the numerical discrepancy pseudometric"
topic = "discrepancy"
status = "paper"
statement = "d_b(x,y) = Dim_FS(x − y) is a translation-invariant pseudometric on the reals with kernel the Rauzy-deterministic numbers D_b, and rational-affine maps and x ↦ bx are isometries. The kernel K_b of the numerical discrepancy pseudometric of OP-05 is strictly contained in D_b: if limsup(1 − D_N(x−y)) < t < b^(−3) then d_b(x,y) ≤ (h₂(t) + t log(b−1)) / log b. There is no converse modulus (d_b(1/3,0) = 0 while the discrepancy distance of 1/3 from 0 in radix 2 is 1/2). The lower-dimension analogue violates the triangle inequality. Irrational scaling is not well defined on the quotient by D_b."
scope = "Epistemic: Paper proof; SY-04 and OP-05 inputs are kernel-verified. Two independent derivations of the inclusion with different moduli (E-Sol: t log(1/t)/log b; E-Sonnet: about log 2/log(1/δ)); the stronger one is stated; audit one. Completeness of the quotient and closure of D_b under products are Open. Rauzy determinism identification relies on Bergelson–Downarowicz arXiv:2506.12929 Theorem 3.12 (unrefereed). No novelty claimed for the pseudometric packaging."
proof = ["notes/phase38/w1-collective-remainder-sonnet.md", "notes/phase38/w1-discrepancy-remainder-sol.md", "notes/phase38/w2-synthesis-literature-sonnet.md"]
inputs = ["Bergelson–Downarowicz arXiv:2506.12929 Theorem 3.12 and Proposition 4.9."]
computation = ["scripts/phase38_collective_remainder_sonnet.py", "scripts/phase38_discrepancy_remainder_sol.py"]
related = ["OP-05", "SY-04", "GF-197"]

[[result]]
id = "GF-199"
title = "Nested-decomposition tail packing and unconditional power-of-two CR-07 tail separation"
topic = "counterexamples"
status = "paper"
statement = "If every consecutive finite sum of a convergent series is normal then for the tails R_m, Dim(R_m) + Dim(R_n) ≥ 1 for m ≠ n, so at most one tail has Dim < 1/2 and liminf Dim(R_m) ≥ 1/2; in a family with pairwise differences of lower dimension at least γ at most one remainder has Dim < γ/2 and every other has dim at least γ minus that dimension. For CR-07 (ln 2 = Σ over 3∤m of T_m, F_K the ordered partial sums) every block F_K' − F_K whose set {m in (K,K'] : 3∤m} has a unique index of maximal 2-adic valuation is binary normal, in particular every block with K' a power of two. Hence for z_j = ln 2 − F(2^j): Dim(z_i) + Dim(z_j) ≥ 1 for i ≠ j, at most one j has Dim(z_j) < 1/2, and liminf Dim(z_j) ≥ 1/2."
scope = "Epistemic: Lean-supported paper proof for the CR-07 block normality (cyclotomic criterion CR-01 kernel-verified; the unique-maximal-valuation step is written, from the Phase 38 W1-E-Sol argument), Paper proof for the packing. Normality of every consecutive CR-07 block (ties such as {10,14}) is Open, with a finite certificate of 576 and 3,792 blocks passing and a finite computation of the set of K' below 400 with unique-valuation blocks. The sub-sum T20+T28+T35 is not a consecutive block and is not binary normal. Does not decide normality of ln 2; it shows the entropy approximation cannot be fed by the nested partial sums F(2^j)."
proof = ["notes/phase38/w1-collective-remainder-sonnet.md", "notes/phase38/w1-discrepancy-remainder-sol.md", "notes/phase38/w2-synthesis-literature-sonnet.md"]
inputs = ["GF-190 cyclotomic criterion audit."]
computation = ["scripts/phase38_collective_remainder_sonnet.py", "scripts/phase38_discrepancy_remainder_sol.py"]
related = ["CR-01", "CR-06", "CR-07", "SY-08", "GF-198"]

[[result]]
id = "GF-200"
title = "Discrepancy approximation with moving cutoffs and sharp countable-aggregation criteria"
topic = "discrepancy"
status = "paper"
statement = "For x = y + P_J + R_J and every N, J: |D_N(x) − D_N(y)| ≤ τ_N(P_J + R_J) ≤ Σ over j ≤ J of τ_N(z_j) + τ_N(R_J), where τ_N(r) = 1 − D_N(r); moving schedules J(N) are allowed. If D_N(y + P_J) → 0 for fixed J and lim over J of limsup over N of τ_N(R_J) = 0, then x is normal. For an absolute tail of size at most C b^(−cN) one has τ_N(R) ≤ 1 − c + O(log N / N). Sparse collective supports with ω(X) = O(X^σ), σ < 1, give cost O(N^(σ−1) log N). The moving cutoff is sharp: with y a normal number with O(N^(−1/2)) discrepancy and z_j = −(digit j) b^(−j), J(N)/N → c gives D_N(y + P_J(N)) → c and τ_N(R_J(N)) → 1 − c."
scope = "Epistemic: Lean-supported paper proof (SY-04 sharp translation and OP-05 triangle inequalities are kernel-verified; the new deductions are written) with a Finite certificate replay. Binary normality of ln 2 by a moving CR-07 cutoff is Conditional on D_N(F_N) → 0 and remains Open."
proof = ["notes/phase38/w1-discrepancy-remainder-sol.md"]
inputs = ["Erdős–Turán inequality; sliding block entropy characterization."]
computation = ["scripts/phase38_discrepancy_remainder_sol.py"]
related = ["SY-04", "OP-05", "CR-07", "GF-192"]

[[result]]
id = "GF-201"
title = "Dense zero-entropy remainders and the fixed-denominator-lattice obstruction for CR-07 tails"
topic = "counterexamples"
status = "paper"
statement = "A series with bounded integer coefficients has Dim ≤ (upper entropy rate of its coefficient sequence)/log b, so dense support with zero-entropy coefficients gives Dim = 0. For the integer gauges g_n = 1, n+1, 1/n the dense positive expansions a_n = d_n + b g_n − g_(n+1) of 1 + s and 2 + s (s = Σ b^(−2^k)) lie in K_b. For fixed M the chronological complementary CR-07 tail, with coefficient 1/n when n/3^v3(n) > M, admits no representation a_n = e_n + 2 g_n − g_(n+1) in a fixed rational denominator lattice, and the reduced odd denominator of its chronological prefix has logarithm N + o(N)."
scope = "Epistemic: Paper proof with Finite certificate. The B-free statement (squarefree and B-free constants have dim = Dim = 0) is classical (Cellarosi–Sinai 2013; Kułaga-Przymus–Lemańczyk–Weiss; El Abdalaoui–Lemańczyk–de la Rue) and is recorded only as a self-contained elementary reproof; no novelty claimed. An unrestricted rational gauge with a proved sparse target is not excluded. No entropy bound for any fixed CR-07 tail is claimed."
proof = ["notes/phase38/w1-collective-remainder-sonnet.md", "notes/phase38/w1-discrepancy-remainder-sol.md"]
inputs = ["Prime number theorem.", "Cellarosi–Sinai, J. Eur. Math. Soc. 15 (2013) 1343–1374 (abstract-level only)."]
computation = ["scripts/phase38_collective_remainder_sonnet.py", "scripts/phase38_discrepancy_remainder_sol.py"]
related = ["GF-182", "GF-181", "CR-07", "BA-37"]

[[result]]
id = "GF-202"
title = "Collective cancellation of jointly normal components without individual determinism"
topic = "counterexamples"
status = "paper"
statement = "For P_m(q) = Σ over k ≥ 0 of q^(m·3^k)/(m·3^k) one has P_m(q) − P_m(q³)/3 = q^m/m. With q = 1/2, A = P_1(1/2), B = P_2(1/2), C = −(P_1(1/8) + P_2(1/8))/3 give A + B + C = 5/8, every nonempty proper subsum is normal and the full sum is dyadic; the construction extends to any finite set of powers of two and, after adding a dense K_2 value, to an irrational full sum in K_2. For distinct primes p, q not dividing b and A = α(b,p), B = α(b,q), the triple A + B, −A, −B is minimal. Every cancellation of positive-entropy components satisfies H(z₂^L | z₁^L) ≤ H(R^L) + log 2 and |Dim z₁ − Dim z₂| ≤ Dim R. Σ μ(n)/(b^n − 1) = 1/b does not qualify as a cancellation."
scope = "Epistemic: Paper proof with Finite certificate. The Stoneham pair U + V = λ (λ in K_2) is a coefficient-identity phenomenon and is not deep. CR-04 and CR-06 give the partial cancellation T20+T28+T35 (not normal, atom weight 3/10). Complete cancellation of finite combinations in the tested family is not claimed impossible in general."
proof = ["notes/phase38/w1-collective-remainder-sonnet.md", "notes/phase38/w1-discrepancy-remainder-sol.md"]
inputs = []
computation = ["scripts/phase38_collective_remainder_sonnet.py"]
related = ["CR-04", "CR-06", "CR-07", "SY-08", "GF-199"]

[[result]]
id = "GF-203"
title = "Signed versus positive regrouping of the Taylor series of ln 2: exact delay, diameter and open-state dichotomy"
topic = "classical"
status = "paper"
statement = "Signed regroupings of a rational series are exactly integer open vectors U_N with ⟨U_N, a⟩ ≡ P_N modulo ℤ[1/b]. For a_m = 1/(m·2^m) the latest index that can be the lowest open index at cutoff N is w(N) = min over odd primes p with e_p(N) > 0 of q⌊N/q⌋ with q = p^(e_p(N)), and ⌊N/2⌋ + 1 ≤ w(N) ≤ (least prime above N/2). Every signed regrouping completes the index p no earlier than cutoff 2p; an explicit finite-automaton ray transducer completes every index m at 2m with block heights below d/2 + 1; every signed regrouping has block diameter ratio at least 2; at most π(N) − 1 indices are open at cutoff N and at least (1 − o(1))π(N) are needed. Every positive partition has closing index at least (1 − o(1)) N log₂N, unbounded diameter ratio and Ω(N log log N / log N) unfinished indices. No regrouping, positive or signed, is confined to shells [r^k, r^(k+1)). For every signed regrouping the unfinished aggregate at cutoff N has the same odd denominator as the Taylor prefix."
scope = "Epistemic: Paper proof with Finite certificate (window formula verified for N ≤ 200 and bounds for N < 1500; transducer for all odd d ≤ 101). External inputs: prime number theorem, Bertrand's postulate, and the earlier SY-10 and OP-19 positive bounds. No digit statistic about ln 2 follows; completed sums are dyadic truncations (circularity principle). Positive-partition open-state upper bound is not claimed."
proof = ["notes/phase38/w1-shell-regrouping-sonnet.md", "notes/phase38/w1-partitions-sol.md", "notes/phase38/w2-synthesis-literature-sonnet.md"]
inputs = ["Prime number theorem.", "Dias da Silva–Hamidoune, Bull. London Math. Soc. 26 (1994) 140–146."]
computation = ["scripts/phase38_shell_regrouping_sonnet.py", "scripts/phase38_partitions_sol.py"]
related = ["SY-10", "OP-19", "OP-11", "SY-15", "BA-52"]

[[result]]
id = "GF-204"
title = "Global positive partitions, existence criteria and observation-accuracy limits for dyadic logarithm series"
topic = "classical"
status = "paper"
statement = "One infinite positive partition of the terms 1/(n·2^n) closes every group touching [1,N] by index N·2^(N−1), and every such partition needs at least (1 − o(1)) N log₂N. At original cutoffs the unfinished aggregate satisfies v_p(den(2^N U_N)) = v_p(den(2^N A_N)) for every prime p outside the support set S, with log den = N + o(N) uniformly in the partition; −log₂ U_N ≤ (1 + o(1)) N/log₂ N and absolute tracking accuracy 2^(−L) from the completed sum alone needs L ≤ (1 + o(1)) N/log₂ N. A partition into finite S-supported groups exists exactly when the finitely many occurrences of the non-recurrent classes sum into the subgroup generated by recurrent classes, and a partition with deadline function f exists iff every finite pool [1,f(N)] admits a disjoint cover of [1,N] by eligible groups (König). The CRT criterion with protected depths needs the same subset in every coordinate."
scope = "Epistemic: Paper proof with Finite certificate (finite optima: horizon 24 optimum span 21 vs greedy stuck at 6; horizon 28 global span 21 vs greedy 22; 65,528 factorial subsets). External inputs: prime number theorem, Dias da Silva–Hamidoune, Størmer. The optimum search for all prime anchors simultaneously and a polynomial bound on M_N are Open."
proof = ["notes/phase38/w1-partitions-sol.md"]
inputs = ["Prime number theorem.", "Dias da Silva–Hamidoune 1994.", "Størmer 1897."]
computation = ["scripts/phase38_partitions_sol.py"]
related = ["GF-203", "SY-10", "OP-19", "SY-15"]

[[result]]
id = "GF-205"
title = "Regrouping obstructions and height laws for e, Lambert, BBP, harmonic-difference and Vacca series"
topic = "classical"
status = "paper"
statement = "For any signed block of the terms 1/n! with top index M the coefficient c_M is divisible by the odd part of M; signed evasion of the positive obstruction of SY-15 exists but is circular (a dyadic truncation of e of height about odd(N!)). Positive finite groups of the terms of e with top index at least 3 have no dyadic sum, and for fixed finite S the factorial series has no complete S-partition (Størmer). For 1/e the only dyadic signed factorial groups of indices up to 20 are the 8 subsets containing {3,4}. For the Lambert alphabet 1/(b^n − 1) every finite S-supported group has bounded maximum index (Zsigmondy). The BBP block delay ratio is about 4 and the Vacca series has class-level window ratio 3 at 7² (weight-gap anomaly). For E₊(2^k) with Q = 2^k, k ≥ 5, the base-Q digit of E(Q) at position n equals the divisor count τ(n) for n ≤ 2^(2k−4)."
scope = "Epistemic: Paper proof with Finite certificate (1/e beyond index 20 is Open; BBP lower window and Vacca all-N window are measurements). External inputs: Zsigmondy, Størmer, Phase 18 SY-15 reconstruction."
proof = ["notes/phase38/w1-shell-regrouping-sonnet.md", "notes/phase38/w1-partitions-sol.md"]
inputs = ["Zsigmondy 1892.", "Størmer 1897."]
computation = ["scripts/phase38_shell_regrouping_sonnet.py", "scripts/phase38_partitions_sol.py"]
related = ["SY-15", "GF-203", "BA-11", "BA-76"]

[[result]]
id = "GF-206"
title = "Rewrite-grammar invariance and rank-2 closure of dyadic logarithm identities"
topic = "classical"
status = "paper"
statement = "Sixteen rewrite rules for Λ(t) = −log(1−t) split into 11 regroupings that return the same formal series (hence the same chronological prefixes of Σ 2^(−n)/n) and 5 substitutions; every barrier phrased for chronological prefixes of ln 2 transfers verbatim to every regrouping. For finitely supported integers a, Σ a_k ln(1 − 2^(−k)) ∈ ℚ ln 2 iff a ∈ ℤe₁ + ℤ(e₆ − e₃ − 2e₂), the relation being 2ℓ₂ + ℓ₃ − ℓ₆ = ln 2 with ℓ_k = −ln(1 − 2^(−k)); consequently finite integer combinations of ln(1 ± 2^(−k)) have exactly two value-level coincidences. Dyadic-rational identities ln 2 = Σ a_j ln(1 + c_j/2^(k_j)) (for example 2 = (1 − 3/128)^(−1)(1 − 11/256)^(−9)(1 + 383/8192)^6) leave the class, with odd-denominator rate in [1/(2κ), 1/κ] and 2-adic depth growing linearly."
scope = "Epistemic: Paper proof with Finite certificate (190 exact checks). External input: Zsigmondy–Bang primitive prime divisors; Baker–Stewart S-unit bounds for the depth remark. Not circumventing BA-03 outside the class is not claimed; non-chronological truncations, substitutions and value coincidences outside the class are Open. No normality claim for ln 2."
proof = ["notes/phase38/w1-rewrite-log2-sonnet.md"]
inputs = ["Zsigmondy 1892; Bang 1886.", "Baker–Stewart S-unit bounds (qualitative remark only)."]
computation = ["scripts/phase38_rewrite_log2_sonnet.py"]
related = ["GF-09", "CC-01", "OP-22", "BA-03", "BA-10", "BA-52"]

[[result]]
id = "GF-207"
title = "Complete first-order hexadecimal fibre of π, sparse-template exclusion and entropy budget for ray remainders"
topic = "classical"
status = "paper"
statement = "The value map C₁(a) = Σ over n ≥ 0 of 16^(−n) Σ over j = 1..8 of a_j/(8n + j) on rational eight-slot vectors has kernel ℚK with K = (−8,8,4,8,2,2,−1,0), so every rational first-order representation of π is the BBP vector plus a rational multiple of K. The odd entries of A + hK in classes 1,3,5,7 are (4 − 8h, 4h, −1 + 2h, −h): classes {1,5} survive at h = 0, {3,7} at h = 1/2 and all four otherwise, so at least two odd residue classes mod 8 retain every sufficiently large prime in their native top band and the log odd denominator is at least 2N + o(N). For sparse templates with insertion sites u·c^n the irrationality exponent of any irrational value of a rational polynomial of degree d is at least G/d (G the maximal cyclic phase ratio). For finite sums y_m of jointly uniform ray components and z_m = x − y_m, the deficits satisfy Σ over m in I of (1 − Dim z_m) ≤ 1 for every finite I."
scope = "Epistemic: Paper proof with Finite certificate (complete counts at H = 8, m = 7; 71,712 Stoneham-atom boxes and 79,560 factorial-schedule candidates all separated from nine targets, 151,272 comparisons). External inputs: Baker's theorem, prime number theorem in progressions, published irrationality measures for ln 2, ln 3, π, π², ζ(3). Exact value equality for higher-order hexadecimal arrays is Open; does not give normality of π."
proof = ["notes/phase38/w1-search-log-pi-sol.md"]
inputs = ["Baker's linear forms in logarithms.", "Bailey–Borwein–Plouffe 1997.", "Published irrationality measures (see note)."]
computation = ["scripts/phase38_search_log_pi_sol.py"]
related = ["SY-08", "GF-60", "BA-11", "BA-36", "BA-10"]

[[result]]
id = "GF-208"
title = "Generalised dyadic harmonic top-shell law and cost law for Euler's constant"
topic = "classical"
status = "computation"
statement = "With R_m^(b) = (m+1)H(b^m) − m H(b^(m+1)): R_m^(b) = γ + ((b−1)m + b)/(2 b^(m+1)) + O((m+1)/b^(2m)) and R_m^(b) > γ; the Vacca–Addison embedding V_b(b^M − 1) = R_(M−1)^(b) + ((M−1) − bM)/b^M holds exactly on the tested ranges, bracketing γ with width ((b−1)m + b)/b^(m+1). For Φ = Σ w_j H(N_j) with a skeleton N₀ < … < N_M, N_M ≤ N_(M−1)², every prime p in (N_(M−1), N_M] avoiding the stated numerator and denominator exceptions has v_p(Φ) = −1; cancelling the top shell forces ln den(Φ) + ln H(w) ≥ ln Π(top-shell primes)."
scope = "Epistemic: Finite certificate (exact for b = 2..7 and the listed skeleton families b^j, j!, j², Fibonacci, 1,000+ good primes) with Paper-proof sketches only; the general V_b identity is an Abel summation, probably known from Sondow–Zudilin base-q formulas. R_m in base 2 is Vacca's partial sum (zero novelty). γ stays Open and outside BC-01 to BC-50."
proof = ["notes/phase38/w1-classical-scan-sonnet.md"]
inputs = ["Vacca 1910; Addison 1967 (not retrieved); Sondow–Zudilin 2006."]
computation = ["scripts/phase38_classical_scan_sonnet.py"]
related = ["GF-193", "GF-196", "BA-76"]

[[result]]
id = "GF-209"
title = "Signed Lambert binary simple nonnormality for E₊(2^k), k ≥ 18, E₊*(2^k), k ≥ 16, and E₊(8) in bases 2^ℓ, ℓ ≥ 8"
topic = "discrepancy"
status = "paper"
statement = "The signed series E₊(2^k) is simply nonnormal in binary for every k ≥ 18 and E₊*(2^k) for every k ≥ 16, with lower prefix frequencies f₀⁻ ≥ 0.503800 (ordinary 18 ≤ k ≤ 29), ≥ 0.501648 (squarefree 16 ≤ k ≤ 29) and uniform bounds 0.525609 and 0.533806 for k ≥ 30; E₊(8) is simply nonnormal in every base 2^ℓ with ℓ ≥ 8. New binary cluster envelopes include [0.206807, 0.496200] at ordinary k = 18 and [0.298053, 0.377341] at k = 78."
scope = "Epistemic: Paper proof with Finite certificate (directed-rounding rational enclosures); inputs are the Kernel-verified signed digit recurrence and floor-free carry windows in SignedBorrowClosure.lean and the Phase 37 audited descent. The capped-charge improvement is unaudited. Scope against GF-66 (base 256) and GF-188 (base 2^12 for E₊(8)) must be reconciled. The selector fails at ordinary k = 17 (0.495385) and squarefree k = 15 (0.492096). Binary simple normality, signed k = 1, 2, E₊*(8) in bases 4, 8 and E₊(8) in bases 2^ℓ with 2 ≤ ℓ ≤ 7 are Open."
proof = ["notes/phase38/w1-lambert-closure-sol.md"]
inputs = ["Phase 36 GF-176 local Gaussian factorial-moment theorem.", "Billingsley 1972 Poisson–Dirichlet stick-breaking."]
computation = ["scripts/phase38_lambert_closure_sol.py"]
related = ["GF-176", "GF-188", "GF-66", "BA-75"]

[[result]]
id = "GF-210"
title = "Ordinary E(4) strict upper discrepancy below 0.9 and power savings at critical E*(2)"
topic = "discrepancy"
status = "paper"
statement = "Ordinary E(4) satisfies D⁺(E(4); 2) ≤ 0.882230790. At the critical squarefree series E*(2) the upper prefix frequencies of the words 0^W and 1^W and the upper mean error of a width-W carry truncation are O_A(W^(−A)) for every A > 0 (constants depending on A)."
scope = "Epistemic: Paper proof with Finite certificate; relies on the audited Phase 37 inputs (raw-window deviation bounds, carry moments, truncated Gaussian CRT comparison) and a fourteen-root void polynomial (O₁₃ ≥ 0.929115632) with capped zero-run mass ≥ 0.021629802. The critical carry comparison of E*(2) against 1/2 and of E(4) against C/2 − 1/2 are Open. The exact full-prefix carry mean 15065/32768 at 32,768 cuts is a finite measurement only. The bound 0.9 is an internal milestone, not a barrier."
proof = ["notes/phase38/w1-lambert-closure-sol.md"]
inputs = ["Phase 37 GF-189 inputs."]
computation = ["scripts/phase38_lambert_closure_sol.py"]
related = ["GF-189", "GF-180", "GF-186", "GF-178"]

[[result]]
id = "GF-211"
title = "Real and equal finite-state dimension pairs for explicit cyclotomic-type series and weighted transfer on dense remainders"
topic = "resonance"
status = "paper"
statement = "For an odd prime p not dividing b, a single-prime infinite cyclotomic series with bounded integer coefficients realizes every real pair 0 < α < β < 1 with β/(1−β) ≤ pα/(1−α), including irrational pairs and equality, with word law f_w = (1 − ζ_N) b^(−|w|) + ζ_N ν[w] + o(1) and discrepancy law D_N = ζ_N D(ν) + o(1); this discharges the transition and aggregation hypotheses (TW) and (AG) of Phase 37 for this nested family. A square-packet digit series realizes every 0 < α ≤ β < 1, including α = β, with exact order and discrepancy laws (for example b = 2, r₀ = 1/5 gives the pair (2/5, 2/5) with D⁻ = D⁺ = 6/25). The weighted transfer inequality D_{u,N}(y+z) ≤ 2ε + Σ_g √π_g √(C_b/M + 4 b^M D_{u,N}(y)/((b−1)M)) + π_bad + M/N holds for jointly compressed components, and for the full-support remainder d_n = 1 + 1(2·v₂(⌊√n⌋)+3 | n) + 1(v₃(⌊√n⌋)+2 | n) (b ≥ 4) a principal part with D_N = O(N^(−κ)) gives D_N(y+z) = O((log N)^(−1/2)) with no fixed finite grid carrying almost all phases."
scope = "Epistemic: Paper proof; external inputs are the aligned block-entropy characterizations and Erdős–Turán. The equal-pair construction is an arithmetic digit construction and is consistent with BA-79, which excludes equal pairs only for frozen lacunary cyclotomic combinations (for the nested bounded-weight family a nontrivial equal pair is still excluded). Abstract realizability of dimension pairs is classical (Doty–Lutz–Nandakumar). Two-prime NN-cell cancellation with both moduli of order N is Open. Prefix rate only for the dense example."
proof = ["notes/phase38/w1-cyclotomic-pointprocess-sol.md"]
inputs = ["Bourke–Hitchcock–Vinodchandran 2005 aligned block entropy.", "Erdős–Turán 1948."]
computation = ["scripts/phase38_cyclotomic_pointprocess_sol.py"]
related = ["GF-177", "GF-190", "GF-192", "BA-79"]

[[result]]
id = "GF-212"
title = "Cubic-character regrouping reduction, cap-two two-window lower bound and reciprocal Stoneham real reductions"
topic = "discrepancy"
status = "paper"
statement = "For an order-three character the generating factor at nonsplit primes is (1 − conj(χ(p)) X)/(1 − X³), giving F(z) = Σ over d in D of G(z^(d³)); replacing the arrival stream by shells d ≤ D changes bounded tests by O(R/D²), but the squarefree kernel still carries opposite signs in one residue class. For a transcendental scalar in the selected cap-two field there is L(T) about ½ log_b T with max(D_T(M), D_T(M+L)) ≥ (1 − 1/b) L / (2(M + L)) for every 1 ≤ M ≤ T/4. The first half of the actual reciprocal Stoneham packet reduces to the real orbit of J_k = tB⁴/U − tB²/(3U²) with denominator U². For Y = C₁(3)³ the degrees M = 22,770,965 and M + 150 are consecutive on the support, the reduced denominator is 3¹², and no positive integer v up to 638840428299185940415582106972432955424631737702190169290807771013145605191328753969 has vY an integer."
scope = "Epistemic: Paper proof (cubic, cap-two, reciprocal reductions) and Finite certificate (the C₁(3)³ gap, exact integer arithmetic). The cap-two numerical onset is Conditional on the GF-179 calibration. Fixed-frequency cancellation and normality of the reciprocal, irrationality of the C_{3,2} Lambert value, the unbounded gap sequence for C₁(3)³, a square-root-scale cap-two lower bound and signed cubic isolation are Open."
proof = ["notes/phase38/w1-cyclotomic-pointprocess-sol.md"]
inputs = ["Dirichlet's theorem on primes in progressions.", "GF-179 effective constants."]
computation = ["scripts/phase38_cyclotomic_pointprocess_sol.py"]
related = ["GF-179", "GF-187", "GF-191", "BA-74", "BA-78"]
```

---

## 8. Draft permanent barriers `BA-80`+ (TOML-ready; not applied)

Format follows `docs/atlas/BARRIERS_SCHEMA.md` (14 fields). `registry_ids` use the draft `GF-197`… identifiers; the coordinator should add these records only after the matching registry entries exist (mechanical check 3 requires registry identifiers to exist). Categories use the five-way taxonomy. `status_as_of` and `record_count` in `[meta]` must be updated by the coordinator (79 → 91 if all twelve are accepted).

```toml
[[barrier]]
id = "BA-80"
name = "Class-R rewrites of the Taylor series are chronological-prefix invariant"
category = "equivalence_reformulation"
registry_ids = ["GF-206", "GF-09", "OP-22"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09"]
target_property = "Obtaining new frontier information about ln 2 by rewriting the Taylor series into an equivalent formal series."
blocked_mechanism = "Any rewrite that returns the same formal power series (geometric or valuation partitions, residue filters, Möbius inversion, cyclotomic factorisation, telescoping products, Mahler functional equations, polylogarithm duplication)."
statement = "If a rewrite of Λ(t) = −log(1−t) returns Λ coefficientwise, its exponent-weight function is ω(n) = 1/n and its chronological prefixes are Σ over n ≤ N of 2^(−n)/n, so every barrier phrased for those prefixes (superpolynomial periods BA-10, regrouping invisibility BA-52, carry gauges BA-37) transfers verbatim. New information requires a non-chronological truncation, a substitution, or a value-level coincidence between logarithms."
witness_or_bound = "Eleven of sixteen catalogued rules are class R; every instance verified as an exact identity in ℚ[[t]] or exact value (190 exact checks); the formal-series versus special-value gap is certified (a conditionally convergent rearrangement changes the value)."
bypass_conditions = "Leave the class: non-chronological truncations (rows, kernels, rough Möbius masks), class-S substitutions, or logarithm coincidences outside the ℚ-span of ln(1 ± 2^(−k))."
evidence_level = "Paper proof"
lean_scope = "none (paper proof with exact checks in scripts/phase38_rewrite_log2_sonnet.py)"
sources = ["notes/phase38/w1-rewrite-log2-sonnet.md", "notes/phase38/w2-synthesis-literature-sonnet.md"]

[[barrier]]
id = "BA-81"
name = "Unique-pole persistence: every positive or signed regrouping keeps the odd denominator of the Taylor prefix"
category = "actual_restriction"
registry_ids = ["GF-203", "GF-204", "SY-10", "OP-11"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09"]
target_property = "Replacing the unfinished aggregate of ln 2 at an original cutoff by a bounded-information object through rationalisation into dyadic or S-supported blocks."
blocked_mechanism = "Positive partitions and signed regroupings with block sums in ℤ[1/S], S finite, and any schedule of observation cutoffs."
statement = "For every regrouping with block sums in ℤ[1/S] and every prime p not in S, the unfinished aggregate at cutoff N satisfies v_p(den) = v_p(den) of the Taylor prefix (positive partitions: v_p(den(2^N U_N)) = v_p(den(2^N A_N)); signed: ⟨U_N, a⟩ − P_N lies in ℤ[1/2]); hence the log of its odd denominator is N + o(N) uniformly in the regrouping. Primes in the top band (N/2, N] have a unique pole. A finite protected prime set costs only O(log N) bits."
witness_or_bound = "Top-band prime pole at p in (N/2, N] by Bertrand; at N = 100, 300, 1000 the odd denominator has 130, 418, 1424 bits against 17, 19, 28 bits for the {3,5,7}-part; finite certificates for N ≤ 120 and N ≤ 160."
bypass_conditions = "Change the observation cutoff or the object (completed sum plus rounded unfinished term, which is a dyadic truncation and circular), or enlarge S by the primes of the denominator (which stores the information in the support set)."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; prime number theorem and Bertrand as external inputs)"
sources = ["notes/phase38/w1-partitions-sol.md", "notes/phase38/w1-shell-regrouping-sonnet.md"]

[[barrier]]
id = "BA-82"
name = "Positive-partition delay N log₂N versus exact signed delay ratio two"
category = "proof_mechanism_limitation"
registry_ids = ["GF-203", "GF-204", "SY-10", "OP-19"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09"]
target_property = "Completing the dyadic regrouping of the ln 2 Taylor series quickly, with bounded diameter ratio, small unfinished support or a better observation schedule."
blocked_mechanism = "Positive finite dyadic groups with each original term used once; signed regroupings with any observation schedule."
statement = "Every positive partition has closing index at least (1 − o(1)) N log₂N for groups touching [1,N], unbounded diameter ratio and Ω(N log log N / log N) unfinished indices. Every signed regrouping completes the prime index p no earlier than 2p and has block diameter ratio at least 2; the class-level window equals min p^e⌊N/p^e⌋ in (N/2, p*(N)]; no observation schedule reduces the ratio below 2; at least (1 − o(1))π(N) indices are open at every cutoff. No regrouping is confined to shells [r^k, r^(k+1)). Attained by a finite-automaton ray transducer with heights below d/2 + 1."
witness_or_bound = "Ratio exactly 2 on the primes; open set at most π(N) − 1; window ratio between 0.501 and 0.540 for 50 ≤ N ≤ 1499; positive local delay p·k(p) with k(p) up to 11 for 41 ≤ p ≤ 400."
bypass_conditions = "Pay height in the coefficients (heights near odd(m)/2) or change the representation (BBP, Lambert); positive groups cannot avoid the log N factor."
evidence_level = "Paper proof"
lean_scope = "none (paper proof with finite certificates in scripts/phase38_shell_regrouping_sonnet.py and scripts/phase38_partitions_sol.py)"
sources = ["notes/phase38/w1-shell-regrouping-sonnet.md", "notes/phase38/w1-partitions-sol.md"]

[[barrier]]
id = "BA-83"
name = "Nested normal decompositions: at most one tail below half dimension"
category = "information_limitation"
registry_ids = ["GF-199", "GF-198", "SY-08", "CR-07"]
expansion_ids = ["EA-01", "EA-04"]
benchmarks = ["BC-08", "BC-09"]
target_property = "Proving normality of ln 2 or π by writing the constant as a normal head plus a tail of strong finite-state dimension tending to zero, with heads taken from nested ray partial sums."
blocked_mechanism = "Entropy approximation x = y_m + z_m with y_m the ordered partial sums of a series all of whose consecutive finite sums are normal (BBP ray enumerations; CR-07 partial sums at cutoffs 2^j and any cutoff set with unique-maximal-valuation blocks)."
statement = "For such a series the tails satisfy Dim(R_m) + Dim(R_n) ≥ 1 for m ≠ n, so at most one tail has Dim < 1/2 and liminf Dim(R_m) ≥ 1/2; the packing statement holds for any family of heads with pairwise lower dimension at least γ (at most one remainder with Dim < γ/2) and the bound is attained at radius 1/2. For finite sums of jointly uniform ray components the deficits satisfy Σ(1 − Dim z_m) ≤ 1."
witness_or_bound = "Equality attained by u = w restricted to even positions and v = −(w restricted to odd positions); CR-07 nested family F(2^j) infinitely 1-separated; the rational-target construction of SY-08 realises the exceptional index R_0 rational."
bypass_conditions = "Use a different approximant family (not nested ordered partial sums), prove a Dim bound for one specified tail directly, or use non-chronological truncations; normality of every consecutive CR-07 block is Open."
evidence_level = "Lean-supported paper proof"
lean_scope = "CR-01 cyclotomic normality criterion is kernel-verified (CyclotomicFiniteClassification files); the 2-adic unique-valuation step and the entropy triangle are written proofs (no Lean declaration added)."
sources = ["notes/phase38/w1-collective-remainder-sonnet.md", "notes/phase38/w1-discrepancy-remainder-sol.md", "notes/phase38/w2-synthesis-literature-sonnet.md"]

[[barrier]]
id = "BA-84"
name = "Dimension-theoretic transfer failures: countable subadditivity, lower dimension and smallness"
category = "transfer_counterexample"
registry_ids = ["GF-197", "GF-198"]
expansion_ids = []
benchmarks = []
target_property = "Passing from smallness of a remainder as a real number or from lower finite-state dimension to digit information."
blocked_mechanism = "Summing remainder dimensions over countable aggregates, using the lower dimension as a distance, or using |z| < b^(−m) with a normal head."
statement = "Dim(Σ z_j) ≤ Σ Dim(z_j) fails for infinite sums (a normal number is a sum of b-adic rationals); the lower finite-state dimension violates the triangle inequality (dim u = dim v = 0 and dim(u + v) = 1 for u, v supported on complementary unions of growing intervals); for every real x and every m there is a normal y with |x − y| < 2^(−m), so ln 2 = y + z with y normal and |z| < 2^(−m) asserts nothing without a Dim bound on z."
witness_or_bound = "u = w on E, v = w off E with E a union of intervals [N_2k, N_(2k+1)) with N_(j+1) ≥ j N_j; y = x + 2^(−m−1)ν with ν generic normal."
bypass_conditions = "Use strong dimension of the actual real remainder (not its terms) and the entropy form of the triangle inequality; completeness of the quotient by D_b is Open."
evidence_level = "Paper proof"
lean_scope = "none (paper proof)"
sources = ["notes/phase38/w1-collective-remainder-sonnet.md", "notes/phase38/w1-rewrite-log2-sonnet.md"]

[[barrier]]
id = "BA-85"
name = "Moving-cutoff and prefix-to-window transfer failures for discrepancy and dimension"
category = "transfer_counterexample"
registry_ids = ["GF-200", "GF-197", "GF-192"]
expansion_ids = []
benchmarks = []
target_property = "Transferring discrepancy or dimension bounds through a cutoff J(N) that tends to infinity, or from a prefix to a moving window."
blocked_mechanism = "Taking the cutoff of a convergent decomposition of x to infinity with N while the head discrepancy and the real tail bound are controlled separately; using Dim of a prefix to control a window of proportion θ."
statement = "For a normal y with O(N^(−1/2)) discrepancy and z_j = −(digit j of y) b^(−j), every y + P_J is normal and every absolute tail satisfies |R_J| ≤ b^(−J), yet for J(N)/N → c ∈ [0,1], D_N(y + P_J(N)) → c and τ_N(R_J(N)) → 1 − c, while the sum x is 0. A window of proportion θ of a prefix inherits Dim(z)/θ and the loss is real: a number with random digits only on [N_k, N_k + √N_k) has prefix Dim 0 and full-entropy windows."
witness_or_bound = "Cutoff J(N) = ⌊cN⌋ attains loss 1 − c; J = ⌊√N⌋ gives loss tending to 1; J = N gives tail cost 0 with head discrepancy tending to 1."
bypass_conditions = "Require both discrepancy (head and tail) on the same schedule J(N) with vanishing sum, or an iterated limit (N → ∞ for fixed J, then J → ∞)."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; SY-04 and OP-05 inputs are kernel-verified)"
sources = ["notes/phase38/w1-discrepancy-remainder-sol.md", "notes/phase38/w1-collective-remainder-sonnet.md"]

[[barrier]]
id = "BA-86"
name = "Fixed-denominator-lattice obstruction for chronological CR-07 complementary tails"
category = "actual_restriction"
registry_ids = ["GF-201", "GF-182", "GF-203"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09"]
target_property = "Representing a fixed complementary CR-07 tail of ln 2 as a sparse, bounded-coefficient or zero-entropy digit stream by a carry gauge in the chronological slots."
blocked_mechanism = "Gauge representations a_n = e_n + 2 g_n − g_(n+1) with (e_n) and (g_n) in a fixed rational denominator lattice, and telescoping with a gauge of subexponential denominator at index N + 1."
statement = "For fixed M the chronological complementary tail has coefficient 1/n when n/3^v3(n) > M (density-one support, O_M(log X) deletions) and coefficient exactly 1/p at every prime p > max(3, M); no such gauge representation exists, and the reduced odd denominator of the scaled chronological prefix Σ over n ≤ N of a_n 2^(N−n) has logarithm N + o(N)."
witness_or_bound = "Primes N/H < p ≤ N with the congruence pQ ≡ 2^N Σ_(s ≤ N/p) 2^(−s)/s mod p and prime number theorem; log den ≥ (1 − 1/H) N + o_H(N)."
bypass_conditions = "An unrestricted rational gauge with a proved sparse target, or a different approximant family."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; prime number theorem as external input)"
sources = ["notes/phase38/w1-discrepancy-remainder-sol.md"]

[[barrier]]
id = "BA-87"
name = "Factorial height obstruction and circular signed evasion for e and 1/e"
category = "actual_restriction"
registry_ids = ["GF-205", "GF-203"]
expansion_ids = []
benchmarks = ["BC-16", "BC-17"]
target_property = "Regrouping the factorial series of e or 1/e into dyadic blocks to transport digit information."
blocked_mechanism = "Finite signed blocks of the terms 1/n! with block sums in ℤ[1/2], and positive S-partitions for finite S."
statement = "If a signed block has top index M with coefficient c_M ≠ 0 and sum in ℤ[1/2] then the odd part of M divides c_M, so unit-coefficient blocks require M a power of two, which SY-15 excludes for e when M ≥ 3; for finite S there is no complete S-partition of the terms of e (Størmer). Signed evasion exists via u_N = centered residue of N!·Σ 1/n! modulo odd(N!) but the completed sums are dyadic truncations of e with height about odd(N!), so it is circular."
witness_or_bound = "Signed spectra by exhaustive search: top indices {4} at height 1, {4,8} at height 2, {3,4,6,8,12} at height 3 (M ≤ 14); 65,528 positive subsets without a dyadic sum; for 1/e the 8 dyadic groups of indices up to 20 all contain {3,4}; the 1/e case with M = 2^r ≥ 32 is Open."
bypass_conditions = "Coefficients of size about odd(M) (circular), or a representation of e other than the factorial series."
evidence_level = "Paper proof"
lean_scope = "none (paper proof with finite certificates)"
sources = ["notes/phase38/w1-shell-regrouping-sonnet.md", "notes/phase38/w1-partitions-sol.md", "notes/phase38/w1-classical-scan-sonnet.md"]

[[barrier]]
id = "BA-88"
name = "First-order hexadecimal representations of pi retain at least two odd residue classes"
category = "actual_restriction"
registry_ids = ["GF-207", "SY-08", "GF-60"]
expansion_ids = ["EA-04"]
benchmarks = ["BC-08"]
target_property = "Removing the top-band prime poles of the BBP prefix by changing the rational eight-slot first-order coefficient vector, with or without a rational constant term."
blocked_mechanism = "Adding any rational multiple of the zero vector K = (−8,8,4,8,2,2,−1,0) to the BBP vector, mixing with Bellard's formula, or enlarging the order bound with a fixed denominator support."
statement = "Every rational first-order eight-slot hexadecimal representation of π is the BBP vector plus h times K; the odd entries (slots 1,3,5,7) are (4 − 8h, 4h, −1 + 2h, −h), exactly two coefficient vectors (h = 0 and h = 1/2) minimise the number of retained odd classes mod 8, and each retained class contributes N + o(N) to the log of the odd denominator in the native top band, so the minimum is 2N + o(N) and fixed-prime-support fails. For arbitrary nonzero periodic slot arrays the liminf of the log reduced denominator per row is at least s₀L/(φ(L) j₀ (j₀ + 1))."
witness_or_bound = "Kernel of the value map is exactly ℚK (Baker plus norm and trace arguments in ℚ(√2)); complete counts at H = 8, m = 7: 25, 2, 17, 17, 2, 15, 15 for 0, ln 2, ln 3, ln 5, ln 10, arctan(1/2), π; mixing BBP with Bellard keeps BBP-only primes in (s + 9, 2s + 1]."
bypass_conditions = "Higher-order or non-periodic representations, or a non-first-order identity (the zero vector acquires a nonzero value at order two)."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; Baker's theorem and the prime number theorem in progressions as external inputs)"
sources = ["notes/phase38/w1-search-log-pi-sol.md", "notes/phase38/w1-classical-scan-sonnet.md"]

[[barrier]]
id = "BA-89"
name = "Rank-two closure of finite dyadic logarithm identities (extends BA-03)"
category = "actual_restriction"
registry_ids = ["GF-206", "CC-01"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09"]
target_property = "Circumventing the 1/2 odd-denominator rate barrier BA-03 by a finite integer combination of logarithms ln(1 ± 2^(−k))."
blocked_mechanism = "Finite integer or rational combinations of ln(1 − 2^(−k)) and ln(1 + 2^(−k)), and in particular the plus family 1 + 2^(−2^j) (Fermat-type)."
statement = "Σ a_k ln(1 − 2^(−k)) lies in ℚ ln 2 iff a is an integer combination of e₁ and e₆ − e₃ − 2e₂, i.e. the value-level coincidences are exhausted by ln(1 − 2^(−1)) = −ln 2 and 2ℓ₂ + ℓ₃ − ℓ₆ = ln 2; since ln(1 + 2^(−k)) = ln(1 − 2^(−2k)) − ln(1 − 2^(−k)) this covers the plus family, and for the plus family alone with target support in {2,3,5} the rational combination λ₂ ln 2 + λ₃ ln 3 + λ₅ ln 5 lies in the class iff λ₂ + λ₃ + 2λ₅ = 0, excluding ln 2, ln 3, ln 5 and ln 10 at arbitrary height."
witness_or_bound = "Zsigmondy–Bang primitive prime divisors of Φ_e(2) for e outside {1,2,6}; exceptions among k ≤ 400 exactly {1, 6}; valuation matrix of 2^k − 1 on 95 odd primes (k ≤ 64) has rank 62 and nullity 2; Fermat numbers F_j = 2 + Π_(i<j) F_i pairwise coprime."
bypass_conditions = "Leave the class: dyadic-rational arguments ln(1 + c/2^k) with larger numerators (odd-denominator rate in [1/(2κ), 1/κ] at the price of linearly growing 2-adic depth), Gaussian dyadic points, or non-gcd periodic masks (Open)."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; Zsigmondy–Bang as external input)"
sources = ["notes/phase38/w1-rewrite-log2-sonnet.md", "notes/phase38/w1-search-log-pi-sol.md"]

[[barrier]]
id = "BA-90"
name = "Generalised top-shell denominator law and cost law for Euler's constant (extends BA-76)"
category = "proof_mechanism_limitation"
registry_ids = ["GF-208", "GF-196"]
expansion_ids = []
benchmarks = []
target_property = "Escaping the dyadic harmonic top-shell obstruction for the Euler–Mascheroni constant by a base-b extrapolation, a non-geometric skeleton, a Vacca–Addison style series or Sondow-type integral weights."
blocked_mechanism = "Rational combinations Φ = Σ w_j H(N_j) with skeleton N_M ≤ N_(M−1)² (bases b, factorials, squares, Fibonacci) with weights independent of the top-shell primes."
statement = "Every prime p in (N_(M−1), N_M] not dividing the denominators of the weights, the numerator of the top weight or the numerator of H(⌊N_M/p⌋) has v_p(Φ) = −1, so the denominator has at least N_M − N_(M−1) bits; cancelling the top shell forces ln den(Φ) + ln H(w) ≥ ln Π(top-shell primes), where H(w) is the height of the weights."
witness_or_bound = "No exception among 1,000+ good primes for skeletons b^j (b = 2,3,5,6,10), j!, j², Fibonacci and three weight draws each; weights w_M = Π(shell) remove the shell primes at the stated height cost; Sondow-type integral weights have bit height at least 0.75 N_max on the sampled range."
bypass_conditions = "Weights of height comparable to the shell product (cost law), or a different mechanism (Apéry-like recurrences and divisor-regularised Euler products were examined and gave no bounded-height cancellation)."
evidence_level = "Finite certificate"
lean_scope = "none (exact integer and Fraction replays in scripts/phase38_classical_scan_sonnet.py; the general statement is a paper-proof sketch only)"
sources = ["notes/phase38/w1-classical-scan-sonnet.md"]

[[barrier]]
id = "BA-91"
name = "Cube-shell regrouping retains signed parity: cubic-character isolation limitation"
category = "proof_mechanism_limitation"
registry_ids = ["GF-212", "GF-191"]
expansion_ids = ["EA-15"]
benchmarks = ["BF-26"]
target_property = "Removing the sign-parity obstruction of the cubic-character Lambert marked diagonal by regrouping into cube-free shells."
blocked_mechanism = "The exact analytic regrouping F(z) = Σ over d in D of G(z^(d³)) with removal of arbitrarily many cube shells, applied to the unsigned Poisson arrival stream."
statement = "The cube-free nonsplit kernel carries coefficients ω and −ω in the same fixed residue class modulo any enlarged modulus (two primes in class a and one in a² give a product and a single prime that are congruent), so removing shells d > D (cost O(R/D²)) cannot produce sign-free arrivals; the signed isolation estimate for the actual stream and two-prime NN-cell cancellation with both moduli of order N remain Open."
witness_or_bound = "Examples 3·17 and 23 modulo 7, 2·11 and 13 modulo 9; uses Dirichlet's theorem."
bypass_conditions = "A uniform positive-proportion prime-tuple parity estimate for unbounded cofactors (see BA-78), or a non-diagonal mechanism."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; Dirichlet's theorem as external input)"
sources = ["notes/phase38/w1-cyclotomic-pointprocess-sol.md"]
```

---

## 9. What I did myself, and verification of this note

* **Reading and synthesis** of all Wave I notes (sections carrying results read in full; long asymptotic proofs in G, H, I read for structure and dependencies, **not re-derived**).
* **Independent check 1 (exact integers):** for every `K' < 400` with `3∤K'` and every `K < K'`, the block `{m ∈ (K,K'] : 3∤m}` was tested for a unique index of maximal 2-adic valuation; the resulting set `𝒢` is listed in §3.2.3. This is a finite computation (Python 3, integer arithmetic only). Power-of-two endpoints all pass, as the written proof predicts.
* **Independent check 2:** the `ln 2` rank-2 relation `2ℓ₂+ℓ₃−ℓ₆ = ln 2` and `151,272 = 71,712 + 79,560` were checked by hand arithmetic.
* **Literature verification** by directed fetches and searches summarized in §4.3 (two arXiv papers partly read, four attributions confirmed at snippet level, one wrong arXiv number caught). No source tagged **M** was retrieved.
* **TOML drafts** in §7 and §8 were parsed with Python `tomllib` before commit to confirm they are syntactically valid TOML with the required fields; they were not run through `scripts/portal.py` or `scripts/phase29_constraint_synthesis.py` (draft identifiers do not yet exist in the registry, so those validators would fail by design).
* **Not done:** no Lean build, no LaTeX build, no Hail run, no execution of the Wave I scripts, no human review. All `Paper proof` labels are unverified by any machine. **Cross-model review is not independent human peer review.**
