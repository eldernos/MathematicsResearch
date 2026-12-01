# Phase 36 Wave II R7 — Stretch discrepancy and global constraint closure: adversarial reconstruction

**Reviewer:** Claude Sonnet 5.5 (Anthropic). **Reviewed commit:** `5804c56` (branch `research/phase-36-constraint-closure`; review worktree branch `t3/phase36-stretch-closure-review`).

**Scope of evidence.** This is a cross-provider AI review. It is **not independent human peer review**, and nothing here changes a registry status, benchmark status or evidence label. The files reviewed are:

1. `notes/phase36/w2-lambert-stretch-discrepancy-sol.md` and `scripts/phase36_w2_lambert_discrepancy.py` (Sol xhigh).
2. `notes/phase36/constraint-closure.md`, `scripts/phase36_constraint_closure.py` and `NormalityChecker/CarryClosure.lean` (Gemini 4 Neon High).

## Verdict

**Part 1 — Wave II stretch discrepancy (Sol): the reconstruction succeeds. No Critical or Moderate finding.** All of the following survive:

- Every new mathematical step, namely the second retained bit, the max-kernel moments, the edge-loss bound, the first and second moment bounds, the exponential truncations, the 1024-grid displacement bound and the B2 charge-to-floor step.
- The arc optimisation.
- The three transition floors and the three discrepancy bounds, exactly as printed:

| series | transition floors (both `01`, `10`) | `D⁺(·;2)` bound |
|---|---|---|
| E(4)  | 11102/10⁶ = 5551/500000   | 24349641781/26214400000 < 0.929 |
| E(8)  | 25078/10⁶ = 12539/500000  | 111175689/128000000 < 0.869 |
| E(16) | 31343/10⁶                 | 27003721/32000000 < 0.844 |

The result still rests on imported GF-106, GF-144, GF-36 and Wave I machinery, which I did not re-derive (see the ledger). The only findings are exposition and scope notes.

**Part 2 — Track A (Gemini): Theorem A4.1 as a statement and proof survives. The kernel-verified Lean companion compiles. Three Moderate findings concern the derived examples and the table, not the theorem itself.**

- The LP examples that use `⌊R/2⌋`-type observables impose *capped* observables as if they were the *true* ones. The inequality runs the wrong way for these hypotheses.
- With direction-correct constraints the E(4) "joint" separation is **not** Farkas-infeasible (max `f₁` = 0.542058 > 1/2), and the E*(2) bound `3/10` collapses to `0`.
- The headline statements of those two table cells are therefore not certified by the finite certificate as written.
- The E(4) conclusion remains true, but by a one-line elementary argument, not by the LP.
- §3 (the signed-packet "discovery") carries no evidence label, no derivation of its central integral, and an unsupported "resolving … boundary" sentence.
- Exact repairs are given below.

## Findings

### Critical

None.

### Moderate

**M1 · Track A, table rows 1 and 2 and the `phase36_constraint_closure.py` §1 certificates: two of the LP hypotheses have the wrong direction.**

*What is claimed.*

- Row 1: "simple normality is Farkas-infeasible … jointly if `E[⌊R_j/2⌋] ≥ 11/100` and `P(R_j odd, c_j ≥ 1) ≥ 6/100`."
- Row 2: "Even-cap overflow relaxation certifies exact lower bounds on `f₁` from upper bounds on `E[⌊R/2⌋]` and `P(R odd, c ≥ 1)`", with the printed value `min f₁ = 3/10`.

*What the script imposes* (`certify_carry_closure`, lines 294–308 and 318–331):

- **E(4), `add_imm_prop`.** It imposes `Σ ⌊R̄/2⌋·x ≥ 0.11`, the capped floor with no overflow term, as if it were `E⌊R/2⌋ ≥ 0.11`. But `⌊R̄/2⌋ ≤ ⌊R/2⌋` pointwise. A *lower* bound on the true mean does not give a lower bound on the capped sum. The hypothesis actually proved infeasible is strictly stronger than the one stated.
- **E*(2), `add_sf_upper`.** It imposes `Σ ⌊R̄/2⌋·x + Δ_R/2 ≤ 1/4`. The identity `⌊R/2⌋ ≤ ⌊R̄/2⌋ + (R−M)₊/2` (the even-cap bound, Lean `immediate_carry_even_cap_le`) says this expression is ≥ `E⌊R/2⌋`. A hypothesis `E⌊R/2⌋ ≤ 1/4` therefore does **not** imply `Σ⌊R̄/2⌋x + Δ_R/2 ≤ 1/4`. The even-cap inequality is the right tool only for transferring *lower* bounds on `E⌊R/2⌋` into the LP, never upper bounds.
- **E*(2), parity event.** It imposes `P(R̄ ∈ {1,3,4}, c̄ ≥ 1) ≤ 1/5`, but `R̄ = 4` also contains even `R`. The note says `P(R odd, c ≥ 1)`. For an *upper* hypothesis the valid LP event is `R̄ ∈ {1,3}` (truly odd). For the E(4) *lower* hypothesis the capped odd event is fine, because it dominates the true one.

*Failure scenario (reproduced).* Using the repository's own `build_binary_carry_polytope` and `simplex_min`, with the constraints replaced by direction-correct ones:

| Case | constraint set | result |
|---|---|---|
| E(4), M=3 as coded | capped floor ≥ 0.11, capped odd ≥ 0.06 | max `f₁` = 249779/500000 = 0.499558 < 1/2 (the printed claim) |
| E(4), M=3, valid | `Σ⌊R̄/2⌋x + Δ_R ≥ 0.11` (overflow coefficient 1 for odd cap) | max `f₁` = **271029/500000 = 0.542058 > 1/2** (feasible) |
| E(4), M=4, valid | `Σ⌊R̄/2⌋x + Δ_R/2 ≥ 0.11` (even cap) | max `f₁` = **260779/500000 = 0.521558 > 1/2** (feasible) |
| E*(2), M=4 as coded | capped imm ≤ 1/4 (with `+Δ_R/2`), capped odd ∈ {1,3,4} ≤ 1/5 | min `f₁` = 3/10 |
| E*(2), M=4, valid | `Σ⌊R̄/2⌋x ≤ 1/4`, `P(R̄∈{1,3}, c̄≥1) ≤ 1/5` | min `f₁` = **0** (no information) |

The *conclusion* of row 1 is true for the true observables, by the elementary pointwise inequality `⌊(R+c)/2⌋ ≥ ⌊R/2⌋ + 1_{R odd, c ≥ 1}`. Hence `f₁ = ρ − E c ≤ ρ_hi − 0.11 − 0.06 = 249779/500000 < 1/2`. The finite LP is not what proves it.

For row 2 the elementary identity `⌊(R+c)/2⌋ = ⌊R/2⌋ + ⌊c/2⌋ + 1_{R odd, c odd}` gives `E c ≤ 1/4 + E c/2 + 1/5`, hence `f₁ ≥ 1/10` for the true hypotheses. The value `3/10` is **not** established for the true quantities.

*Exact repair.* Do one of the following:

- (a) Restate the hypotheses as hypotheses on the *capped observables* the LP actually constrains, and call the result a statement about those observables.
- (b) Impose direction-correct rows:
  - for a lower hypothesis on `E⌊R/2⌋`, the row `Σ⌊R̄/2⌋x + Δ_R/2 ≥ h` (even cap) or `+Δ_R` (odd cap);
  - for an upper hypothesis, the plain `Σ⌊R̄/2⌋x ≤ h`;
  - for an upper hypothesis on the odd event, `R̄ ∈ {1,3}` only.
  Then rewrite the table to the (weaker) values that result, i.e. drop the Farkas claim in row 1 and `3/10` in row 2.
- In either case, state in the note that the first two E(4) examples are one-line linear consequences of `f₁ = ρ − E c`, and that the LP framework is staged for non-trivial constraints.

**M2 · Track A, Theorem A4.1 proof paragraph and table row 2: "exact linear upper bounds … with zero truncation error".**

The even-cap statement is a one-sided inequality `⌊R/2⌋ ≤ ⌊R̄/2⌋ + ½(R−M)₊`. The exact identity is `⌊R/2⌋ = ⌊R̄/2⌋ + ⌊(R−M)₊/2⌋` (Lean `immediate_carry_even_cap`), which leaves a parity remainder `½·1_{(R−M)₊ odd}`. So the inequality gives an *upper bound with a slack*, not an identity.

- **Repair:** write "an upper bound with one-sided parity slack ≤ ½·P(R>M, R−M odd)".
- Delete "zero truncation error" from the sentence about `E[⌊R/2⌋]`.
- "Zero truncation error" is true of items 1–5 of the theorem (the split-cap identities), not of this transfer.

**M3 · Track A §3 (signed-packet discovery): no evidence label, central integral not derived, overstated consequence.**

Verified correct:

- `c₊(m) = (1 − v₂(m))·τ(odd(m))` (checked for `m ≤ 200` by the script and by hand: `τ(m) − 2τ(m/2) = (a+1)τ(u) − 2aτ(u)`).
- The sign densities 1/2, 1/4, 1/4 and the 2:1 packet ratio.
- `p₃(0) = 1`, `p₃(n) ≤ 0`, the falling-factorial expansions, strict monotonicity of `Q₃`, and the printed values `(2/3)∫₀^{1.91}Q₃ = 0.508363…` and `(2/3)∫₀^{2.72}Q₅ = 0.590084…`. The exact value of the latter is 0.5900842…, so ">0.590084" is true.

Problems:

- The note never says what `(2/3)∫₀^{t}Q(t′)dt′` bounds (a lower bound for which digit frequency, under which limit, with which Poisson-factorial-moment model).
- The script header says "crossing `f₀ > 1/2`" but the note does not say so. The note lists no evidence label for §3, contrary to the labelling rule.
- "Resolving a long-standing open boundary of BF-18/BA-23" and "unconditional … for all `k ≥ k₀`" are not established by this note. The proved statement (`k ≥ 78` for `E₊(2^k)`) belongs to W1-D and R6 and uses a much longer argument.
- For degree 5 the script checks only `Q₅(272/100) > 0`, not positivity or monotonicity on `[0, 2.72]`, unlike the degree-3 case. (A grid check I ran gives `min Q₅ ≈ 4.0×10⁻⁴` at the right endpoint, so the claim is true; it is just not certified.)
- **Repair:** label §3 `Open` (heuristic target, Poisson factorial-moment model) or cite R6/W1-D as the proof. Add one sentence defining the quantity bounded by `(2/3)∫Q`. Add a certified sign check for `Q₅` on `[0, 272/100]` (e.g. `Q₅′ < 0` via a Sturm count). Remove "resolving … boundary" from this note.

### Minor

**m1 · Track A: the Lean companion is not linked and its scope is not stated.** `constraint-closure.md` never mentions `NormalityChecker/CarryClosure.lean`. What the Lean file actually proves, with axioms only `propext`, `Classical.choice`, `Quot.sound`:

- the pointwise split-cap identity `split_cap` (with `S₁`/`S₂` corollaries and a weighted finite-window version);
- the exact and inequality forms of the even-cap immediate carry;
- carry-window monotonicity;
- a finite-window geometric overflow bound with the right-boundary term retained.

What it does **not** formalise: the `S₃∪S₄` identity (third identity of item 3), expectation-level stationarity (item 2), `E c < ∞` and the `w → ∞` limit giving item 5, and Farkas separation (item 6). **Repair:** link the file in §1 and add one sentence: "Kernel-verified: pointwise and finite-window lemmas. Paper proof: shift-invariance, expectation and limit steps, and Farkas separation."

**m2 · Track A: notation gaps in Theorem A4.1.**

- `Δ_R = E[(R_j − M_R)₊]` is used in items 3–5 and in the proof but never defined (only `Δ_R^rem` and `Δ_c` are).
- `S₁…S₄` are pairwise disjoint but are not a partition of the admissible transitions. The forced transitions (`R̄ < M_R`, `c̄_in < M_c`, hence `c̄_out < M_c`, `e = 0`) lie in none of them. The summed identity needs only that these have slack 0.
- The sentence "(which automatically implies `Σ d x + (b−1)(Σ c̄_in x + Δ_c) = ρ`)" is correct: summing the three identities gives `Σ e x = Δ_R − (b−1)Δ_c`, and stationarity of `c̄` gives the displayed equality.

**m3 · Track A table: "weakest missing inequality".** The threshold 17/100 is a rounding of `ρ_hi − 1/2 = 84779/500000 = 0.169558`. The joint example merely requires the two numbers to sum above 0.169558. Neither is a minimal threshold; "weakest" should read "a sufficient".

**m4 · Track A script §4 (docstring vs code).** The docstring promises replay on "E(4) and E*(2) streams" and "geometric tail domination". The code builds only the E(4) stream (`M_src = 600`) and checks only the algebraic split-cap slack identity and the `S₁`/`S₂` equalities. Because `c` is *computed from* the recurrence, these checks verify the capping algebra only. They are not evidence about E(4) beyond the recurrence. State this, or add the E*(2) stream and the tail-domination inequality.

**m5 · Track A: provenance.** The constants `C ∈ [1339103, 1339116]/10⁶` and `E[naf] ≤ 908184/3000000` (= `W₊/3` with `W₊ ≤ 0.908184`, GF-36/Phase 24) are used without citation in the note. Add the Phase 24 / GF-36 link. For reference, the mean of `popcount(τ(n))` for `n ≤ 10⁷` is 1.339074, which is consistent with `C ≈ 1.3391`.

**m6 · Track A: finite diagnostics are slightly mis-quoted.** For E*(2) at `N = 60,000` I compute the mean carry `0.4423` (the note says `≈ 0.443`) and `f₁ = 0.5577`. The i.i.d. Poisson(1) stationary mean carry is `0.51401` (matches the note's 0.514). Both are finite measurements only.

**m7 · Sol note: `L_*` is overloaded.** The note defines `L_* = Σ p_s L_s` with true capped densities, but the certificate uses the rounded-down masses in the first moment (lower value) and the lower-plus-missing-mass value in the second (upper value), as it must. The note's accounting sentence is correct. Naming `L_*^lo`, `L_*^up` (and likewise for `B_*`) would remove any doubt.

**m8 · Sol note: comparison sentence.** "The proved floor is above 1/59" is true (0.025078 > 0.016949) but uninformative next to Sonnet's 0.01671, which is *below* 1/59. Prefer quoting the proved floor 25078/10⁶ directly.

**m9 · Inherited assumption, non-blocking (not a defect found).** In the distinct-source CRT term the sources are `n` and `n+d`. A middle prime `p ∈ (P, z]` with `p | d` divides both or neither, and `d` can exceed `P` once `M` is large (cutoff `d = O(log log M)` grows without bound). The shared primes leave `U(n) − U(n+d)` unchanged but alter the joint inclusion probabilities by relative `O(ω(d)/P)`. The note defers to GF-106's uniform local inversion, and the sieve slack `s₀ ≈ 7.5×10⁻⁵` to `1.8×10⁻⁴` is of the same order. I did not re-derive GF-106. I recommend a one-line statement in the note that GF-106's inversion treats `p | d` (or that this is absorbed in `S`).

**m10 · Sol note: deficits.** The final paragraph's "passing to the half-open circle complement controls interval deficits as well" is correct (the deficit of `I` is the excess of the arc complement, and any arc of length `ℓ ≥ 1/4` has gap ≥ 1/4). It would help to say once that `D⁺` is the limsup of the two-sided extreme discrepancy and that this covers both signs.

## Reconstruction ledger

Legend: **R** = reconstructed independently here; **E** = exact check re-run; **I** = imported (reconstructed only in form, not re-derived); **N** = checked numerically, not a proof.

| # | Step | Status | Notes |
|---|---|---|---|
| 1 | `q(n) = kn − v₂(τ(n))` | R | Lowest set bit of `τ(n)` at weight `2^{v₂}`. |
| 2 | Kept source: `v₂τ = F + U + Y`; shift `q = q₀ + 4 − Y` | R | No `p²`, `p > P`: each large prime contributes `1+1 = 2`; `Y` counts primes in `(z, M]`. |
| 3 | Odd part of `τ` depends only on `p ≤ P`; `s` and `F` periodic mod `∏p²⁴` | R | `odd(∏(1+vₚ))` is multiplicative; the large-prime factors `2` are invisible. |
| 4 | Bits `q`, `q − s` both set, same shift `4 − Y` | R, N | Bit `i` of the odd part sits at column `q − i`; `s ≤ 4` is the top set bit of the residue mod 32. Verified directly for every `n ≤ 2×10⁶`: 0 failures. |
| 5 | CRT convolution on `(ℤ/32)^×` | R, E | Local masses `(1−1/p)p^{−e}`, `e < 24`, odd part of `e+1`. Floor-rounding is monotone, so every step is a lower bound. `p_s` (script): `0.687900024365221, 0.231825204341381, 0.042010959118676, 0.034977561318040, 0.003286191247769`. My long-double convolution agrees to `3.6×10⁻¹³` (the script is smaller, as it must be). |
| 6 | Missing mass `1 − Σp_s^lo` | R, E | `< 10⁻⁶`; cap exclusions `Σ p⁻²⁴ = 5.96×10⁻⁸`; rounding `~10⁻¹²`. Missing mass is charged at `L_max`, `B_max`; upper bounds use `p^lo + missing`. |
| 7 | Edge loss `≤ h²` for `s = 0…4`, `|h| ≤ G+s`; `L_s ≤ (G+s+1)²` beyond | R, E | Independent code: worst `lost/h²` = 1.000 in all three cases. |
| 8 | Max-kernel moments `L_s`, `B_s` | R, E | k=2: `L = 107, 116.5, 126, 135.5, 145`; `B = 871.5, 961.75, 1052, 1142.25, 1232.5`. k=3: `L = 53, 60, 67, 74, 81`. k=4: `L = 42, 48, 54, 60, 66`. |
| 9 | First moment `(L_* − (P⁻¹+ε)L_max − A)/k` | R | Squares `≤ Σ_{m>P}m⁻² ≤ 1/P` exactly; product exceptions at `L_max`; displacement loss `≤ Σh² ≤ A·M`. |
| 10 | Second moment `B_*/k + S·L_*²/k²` | R (form), I (GF-106 CRT count, Gaussian atom `1/(2kD)`) | Arithmetic of the `D`-periodic residue sum, prefactor `M/D`, doubling of positive separations and division by `N ∼ kM` re-derived and consistent. The count itself is GF-106. |
| 11 | Chernoff truncation `ε ≤ exp(B(t) − tJ/8)` | R, E | Floor `⌊M/d⌋ ≤ M/d` removes error terms. My floats: `ε = 242.7, 342.3, 482.7` millionths; certified `243, 343, 483`. |
| 12 | Square-weight truncation `exp(2B(t) − 3tJ/16)` | R (form), I (the `3/16` sieve support, Wave I §3) | My floats: `s₀ = 74.5, 116.3, 181.5` millionths; certified `75, 117, 182`. `S = 1/(1−s₀)`. |
| 13 | 1024-grid displacement `A` | R, E | `ln(1+1/i) ≥ 2/(2i+1)`; cell pairs with `i+j ≥ 1024` have `pq > M`. `μ + (4−μ)²` is increasing for `μ > 7/2`, so evaluating at `μ_upper` is valid. `J = 44, 43, 42` give `μ ∈ (7/2, 4)`. `A` certified `2.2367, 2.2241, 2.2143`. |
| 14 | Cauchy–Schwarz `O ≥ numer² / (kB_* + S·L_*²)` | R, E | `O = 0.836102, 0.697158, 0.616871` (k = 2, 3, 4). |
| 15 | B2 carry charge: occupied ⊂ ones ∪ last `min(m, G−1)` zeros ∪ `{c_j ≥ 1}`; `Σd + Σc = (C/k)N + o(N)` | R | `c_j = 0` with `G` output zeros forces the window empty (induction). Extra charges are nonnegative. |
| 16 | Transition floor `c ≤ (O − C/k)/(G−1)` | R, E | Largest admissible `c`: `0.011103, 0.025079, 0.031344`. Certified `0.011102, 0.025078, 0.031343`. Margins `(O − C/k − (G−1)c)`: `1.4×10⁻⁵, 6×10⁻⁶, 5×10⁻⁶`. |
| 17 | Short-arc bound | R | Chain lemma (`3ℓ < 1`, `|e₀| ≤ ℓ/(2^{H−1}−1)`, radius `ℓ/(1−2^{1−H})`). Charged phases: last `min(m, r)` zeros give `x ≥ 2^{−r−1}`; the last one before a zero run gives distance `> 1/4`. Count `≥ (r+1)·min(m, G−1)/(G−1)` (case-checked, needs `r ≤ G−1`, true for `r ≤ 6`, `G ≥ 10`). |
| 18 | Optimisation over `ℓ`, `H ∈ [2, 32]`, `r ∈ [1, 6]` | R, E | Independent breakpoint minimum and a 2×10⁶-point grid scan both give gaps `0.07113488, 0.13143993, 0.15613372`, i.e. `D⁺ ≤ 0.9288651…, 0.8685601…, 0.8438663…`, matching the printed exact fractions. |
| 19 | Theorem A4.1 pointwise identity and S₁/S₂ | R, E | Lean `split_cap`, `split_cap_S1`, `split_cap_S2`. |
| 20 | Theorem A4.1 `S₃∪S₄` identity, items 2, 4 | R | Index-by-index check of the supports of `Δ_R^rem`, `Δ_c^rem`, `Δ_c`; sum of the three identities `= Δ_R − (b−1)Δ_c`. |
| 21 | Item 5 `Δ_c ≤ Δ_R/(b−1)` | R, partly Lean | Finite-window version `carry_window_overflow`; the limit uses `E c < ∞` and shift-invariance (Paper proof). |
| 22 | Item 6 Farkas separation | R (logic), I (Phase 29 verifier soundness) | Sound **only for hypotheses expressed in the polytope variables** (see M1). |
| 23 | E(4), E*(2) table rows 1–2 | R | See M1. |
| 24 | E₊(8) transducer | R, N | 32 transitions; state flow verified; the NAF transducer matches the reference NAF weight on 20,000 random integers, 0 mismatches; `f₁ = E a − E b + E I` (stationarity of the borrow). `13407/250000 = 1/2 − C/3`. Direction of the inputs `E a ≤ C/3`, `E b ≤ C/6` is correct. `E[naf] ≤ 908184/3000000` is imported (m5). |
| 25 | §3 coefficient identity, sign densities | R, E | Correct. The rest of §3 is not a proof (M3). |

## Verification

**Windows host, `python -B`:**

- `scripts/phase36_w2_lambert_discrepancy.py` printed the three bound lines above, 0.74 s.
- `scripts/phase36_constraint_closure.py` printed `ALL PHASE 36 TRACK A CERTIFICATES PASSED: 5415 exact assertions` (matches the note's 5,415).

**Hail (Linux, Python 3.14.4):**

- The same two scripts in a scratch directory produced identical output, and the scratch directory was removed.
- `CarryClosure.lean` was compiled through `lake env lean` in `~/math-research-build` (Mathlib there is partially built; the module compiled in 6.2 s with no errors and no warnings; the build directory itself was not modified).
- `#print axioms` for all eight declarations: `propext, Classical.choice, Quot.sound` (or a subset). Neither `sorryAx` nor any custom axiom appears.
- `NormalityChecker.lean` imports `NormalityChecker.CarryClosure`; `Audit.lean` lists all eight declarations. I did not run `lake build` or `Audit.lean` as a whole.

**Independent numerics.** These were written from the mathematics, not from the script. They are not committed (scratch only).

- (a) Long-double CRT convolution of `p_s` compared with the script's rounded masses.
- (b) `O` and the largest admissible `c` for all three cases from float arithmetic, plus a worst-case `lost/h²` sweep.
- (c) A direct breakpoint minimum and a 2×10⁶-point grid scan of the arc gap.
- (d) Exact bit-structure check for `n ≤ 2×10⁶`.
- (e) `ε`, `s₀` in floats, and a scan over the Chernoff parameter `t`. The tuned `t` values are within 0.4% of the real optimum.
- (f) Re-running the repository's own LP builder with direction-correct constraints (M1).
- (g) A NAF transducer vs reference check.
- (h) Exact finite replays for E*(2) and the Poisson stationary carry.

**Finite measurements only** (not evidence for any theorem): the empirical occupancy of 16-, 11- and 10-column raw windows for `n ≤ 4×10⁵` is 1.0000, versus the certified `O = 0.836, 0.697, 0.617`. The empirical `01` and `10` frequencies are 0.274, 0.268, 0.239, versus certified floors of 0.011, 0.025, 0.031. The certified constants are therefore very conservative, as expected from a proof built on worst-case charges.

**Not verified:**

- GF-106, GF-144, GF-36, GF-165, the Wave I notes' own proofs, and Phase 29's `verify_lp_*` soundness (I reconstructed their *use*, not their content).
- That the LP polytope for E(4) is the best possible relaxation.
- The popcount mean `C` to the printed precision (only to 5 digits numerically).
- Any statement about E₊(2^k) simple nonnormality beyond the coefficient and arithmetic identities of §3.
- The ASTs of other Phase 36 scripts.
