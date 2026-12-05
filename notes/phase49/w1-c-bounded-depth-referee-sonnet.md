# Phase 49 Lane C — Referee report on Appendix A and the exact classification of E⁽¹⁾

- **Agent:** `W1-C-BoundedDepthReferee-Sonnet` (`claude-sonnet-5-5`), branch `research/phase-49-infinite-digit-laws`, base Phase 48 research commit `fe205b578969a0dc7b1fb1749f0754317263a1cc`.
- **Owned files:** this note and [`scripts/phase49_c_bounded_depth_sonnet.py`](../../scripts/phase49_c_bounded_depth_sonnet.py). No other file was edited, no git command was run, no `lake build` was run.
- **Reproduce:** `python -B scripts/phase49_c_bounded_depth_sonnet.py` (≈ 40 s, exit 0). The output is byte-identical under `python -B -O` (checked on the revised script: 10,041 bytes, SHA-256 `71230d6b41e9700cd82019a9966d4252dea03f84ce0253e9883e25d2a36b0f6f`). `--full` adds an exhaustive sweep over **all** denominators q ≤ 10000 and over the 13-smooth q ≤ 140000 (≈ 10 min, exit 0); it was run on the first revision of the script and not repeated after the review fixes, which do not touch its code path. The script uses exact integers and `fractions.Fraction` only (no floats) and has no `assert` statement.
- **Evidence labels** (project standard): `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. A finite computation is a finite certificate and nothing more. **This is a cross-model review; it is not independent human peer review.** No finite digit statistic is used anywhere.
- **Revision.** This is revision 2. It applies the minor findings of the cross-provider adversarial review [`r-c-bounded-depth-review-astra.md`](r-c-bounded-depth-review-astra.md) (verdict: Accept with minor fixes, 0 Critical, 0 Major). Items changed: the exponent in Lemma E (§2.6), the weak inequality in Case IIb (§3.2), the two breakpoint counts 390 and 4212 (§3.3), the scope of "dead" and of the historical engine (§§2.1, 3.1, 3.2), the status of good states (§3.1), the horizon-sharpness wording (§2.3), R8, a new R10, and the grid-free termination of the four new exclusions (§3.7, credited to R-C). Both the R-C review and this note are cross-provider AI work; **neither is independent human peer review.**

## 0. Verdict

### Part 1 — Appendix A: **Accept with repairs**

I found **no false implication and no counterexample**. The earliest point where the text is not yet a proof is only a matter of rigor and scope (items R1–R10 in §2.5): the proof is correct once the repairs below are written in. In particular, the carry-timing worry (checklist item 2) is **not** a flaw: `c_r = t_{4r+3} − 1` depends only on the multipliers `m_i` with `i < 4r`, never on the multipliers of block `r` itself. The Section 3 steering, including the negative-`v` branch with a fixed `c ≥ 3` and a varying even `p`, is therefore consistent.

What the proof establishes, labelled precisely:

| Statement | Label |
| --- | --- |
| E⁽ᵏ⁾ (the Phase 48 positive-state search set) is finite for 0 ≤ k ≤ 424, ineffectively | `Paper proof` (the repaired proof of §2.6), relative to the inputs below |
| Inputs: every irrational in (1/2, 5/8) is realized by a chain; `c_r` is causal with 1 ≤ c_r ≤ 4r+2; U₄ᵣ < 5/8 | `Kernel-verified` in `LambertDivisibilitySpectrum.lean` (`irrational_mem_lambertSpectrum`, `blockCarry_causal`, `trailingOnes_le`, `blockTail_lt_five_eighths`) |
| Input: U₄ᵣ > 0 on every chain for 1 ≤ r ≤ 425 | `Kernel-verified` only for r ≤ 4 (`blockTail_four_pos`, `blockTail_four_bounds`, `blockTail_eight_lower`, `blockTail_twelve_bounds`); `Paper proof` (Phase 48 R-B-Inf) for 5 ≤ r ≤ 425 |
| Consequently Appendix A is `Lean-supported paper proof` for k ≤ 3 (level k+1 ≤ 4) and `Paper proof` for 4 ≤ k ≤ 424 | scope statement |

### Part 2 — exact classification at k = 1: **|E⁽¹⁾| = 71, maximum denominator 36864**

- **Effective bound.** Every rational f ∈ E⁽¹⁾ has denominator q ≤ **Q₁ = 564480** (a priori, from the structural reduction alone: the explicit finite candidate set of §3.3). Evaluating all 15207 candidates exactly gives the **sharp** bound q ≤ **36864** (attained by 22001/36864 and 22003/36864). Moreover every member satisfies 1/(2f−1) ≤ 24, i.e. E⁽¹⁾ ⊂ [25/48, 119/192]; the a priori bound used in the proof is 1/(2f−1) ≤ 72.
- **Classification across all denominators, with no unproved cutoff.** E⁽¹⁾ consists of exactly 71 rationals, listed in §3.5. 12 of them already lie in E⁽⁰⁾ (the first-block barrier of Phase 48), 59 need budget 1. The classification is a `Paper proof` of finiteness-with-explicit-candidates plus a `Finite certificate` evaluation of each candidate, cross-checked by (i) brute force over every q ≤ 10000, (ii) the Phase 48 engine, (iii) the independent Neon classifier.
- **New exclusions.** 67 of the 95 Phase 48 exclusions lie in E⁽¹⁾; the other 28 need budget ≥ 2 (the Phase 48 engine certifies 23 of them at budget 2 and all 28 at budget 3). E⁽¹⁾ contains **4 rationals that are not among the 95**: `10999/18432`, `22001/36864`, `22003/36864`, `17863/29568`. Each is certified excluded by the Phase 48 engine at budget 1 and by Neon (depth ≤ 3) — a `Finite certificate`, conditional on the Phase 48 soundness of the positive-state search (whose k = 1 positivity inputs are kernel-verified). The independent review R-C additionally closed all four trees by level 4 (U₁₆) **with grid pruning disabled** (§3.7). I did not edit the registry or the roster; the lead should add them.

## 1. Evidence ledger

| Claim | Label | Where checked |
| --- | --- | --- |
| Adaptive 1/5 identity `u′ − 1/5 = 24(5c−1)(u − 1/5)` for the block (6, 2·2, 5c−1) | `Paper proof` (one line of algebra) + `Finite certificate` (7760 exact pairs) | script A1 |
| J_k ⊂ (1/6, 5/24), no grid point of G; expansion factor ≤ M = 24(5(4k+2)−1) per step | `Paper proof` + `Finite certificate` (2012 states, k ≤ 424) | A2 |
| c_r ignores block r's own multipliers (and everything with index ≥ 4r) | `Kernel-verified` (`blockCarry_causal`) + `Finite certificate` (54 random chains, 1620 re-draws of block r, two independent carry computations) | A3 |
| Engine `c_of` equals the independent word-recursion carry | `Finite certificate` (196 random chains, r ≤ 14) | A6 |
| Positivity horizon numbering: u₁…u₄₂₅ ∈ (0, 5/8), u₄₂₆ = −9/80 on the R-B-Inf chain | `Finite certificate`; all-chain statement is Phase 48 `Paper proof` | A4 |
| Section 3 steering executed for every first-divergent type with the true carries | `Finite certificate` (87 verified paths; the general argument is the `Paper proof`) | A5 |
| Engine semantics match the Appendix A convention | code reading (§2.1) + `Finite certificate` | A6 |
| Level-1 theory: zone, Γ, DEAD₁ (55 states, B ≤ 576, proof bound B ≤ 3744) | `Paper proof` + `Finite certificate` | B1 |
| Arithmetic-progression lemma ⟹ 1/(2f−1) ≤ 72 for f ∈ E⁽¹⁾ | `Paper proof` (uses the exact finite set F_low) | B2 |
| Candidate set (15207 rationals) contains E⁽¹⁾ | `Paper proof` + `Finite certificate` for the 131-piece check | B3 |
| E⁽¹⁾ = 71 rationals, q ≤ 36864 | `Finite certificate` evaluated on a `Paper proof` complete candidate set | B3, B4 |
| The four new exclusions die by U₁₆ with no grid pruning (R-C replay, reproduced here) | `Finite certificate` + kernel-verified positivity for r ≤ 4 (`Lean-supported paper proof`); no Lean declaration | B4, §3.7 |
| Good states are c = 1 fixed points, hence outside G, Γ, DEAD₁ | `Paper proof` + `Finite certificate` (3959 states, B ≤ 400) | A6 |

## 2. Part 1 — the referee audit of Appendix A

### 2.1 Search semantics of W2.4 (checklist item 1)

Read line by line from [`scripts/phase48_w2_b_lambert_deep_sonnet.py`](../../scripts/phase48_w2_b_lambert_deep_sonnet.py):

| Source | What it does |
| --- | --- |
| `initial_children(P, q)` (208–231) | f = P/q; for every composite p₀ = m₁m₂ with p₀·(2P−q) < q and every `m₃` with 11/8 < m₃·d < 2 (d = (q−p₀s)/q, s = 2P−q), the first block outputs u₁ = U₄ = 2 − m₃d. **All ordered factorizations (m₁, m₂) are kept initially.** If there is no initial child, `classify` returns `E` (vacuously). |
| `status(A, B, r, Y, a)` (241–262), in this order | (1) `is_good` ⟹ `I` (inclusion witness); (2) `24 % B == 0` ⟹ `E` — a state of G = (1/24)ℤ is a dead leaf **at every level**, including levels ≤ D; (3) `r > D` ⟹ `U` (alive); (4) otherwise expand: `I` if some child is `I`, else `U` if some child is `U`, else `E`. |
| `children(A, B, c, Y, a)` (168–205) | all (b, p, j) with `b = m0 ≥ 2`, `bu < 5/4`; `z = bA − B ≠ 0`; for z > 0, `p ≤ (B−1)/z`; for z < 0 a child exists only if c ≥ 3 and `p ≤ ((c−2)B−1)/(2|z|)`; `j` ranges over the integers with `0 < c − jH/B < 5/8`, `j ≥ 2`. **Every child is in (0, 5/8)** — positivity is imposed at every visited state through level r+1. Ordered factorizations (d₁, d₂) of p are kept and only change the class Y used for the **next** carry — except that once the running exponent reaches the engine's precision `NB = 64`, only one representative split is retained (line 198); the additive increments to Y then vanish modulo 2⁶⁴, so no carry that the engine can resolve depends on the choice. |
| `c_of(r, Y)` (117–129) | r odd ⟹ 1; 4 ∣ r ⟹ 2; otherwise the ruler law `v₂(3(4r+3) − 1 + 3Y) − 1`, where Y is accumulated from the multipliers of the initial block and blocks 1…r−1 only. |

**Definition (exact).** With D = k: f ∈ E⁽ᵏ⁾ ⟺ no admissible path u₁ → u₂ → … → u_{k+1} with every uₛ ∈ (0, 5/8) ∖ G exists, and no path reaches an `is_good` state; a G-state at any level (including u_{k+1}) is a dead leaf; a state with no admissible child is a dead leaf. This is exactly the convention stated in Appendix A ("a path through u_{k+1} in (0,5/8) which avoids G at every visited state prevents an exclusion; reaching an inclusion witness sooner also prevents an exclusion"). At k = 0 the set is {f : every u₁ ∈ G, or no initial child}, which gives the 12 exceptions (reproduced by the engine in B4). The sets are monotone, E⁽ᵏ⁾ ⊂ E⁽ᵏ⁺¹⁾ (a leaf with den ∣ 24 stays a leaf), which Appendix A uses silently (R8).

`is_good` is tested before the G-leaf test, but a G-state is never good (for den ∣ 24, B−1 ∈ {5, 7, 11, 23} is prime, so p = (B−1)/q is 1 or prime), so the order is harmless.

**Mathematical definition versus the historical engine.** The all-denominator statements of this note (finiteness of E⁽ᵏ⁾, the classification of E⁽¹⁾) are about the set defined by the mathematical search rules above: all children, all ordered splits, exact carries, no truncation. The Phase 48 Python engine implements these rules with a fixed sieve (`LIM = 100000`, so composite tests only for numbers below it) and 64-bit carry resolution (`NB = 64`, with the representative-split shortcut just described). It is a cross-check on the inputs on which it returns, not the definition (R-C finding 4).

### 2.2 Carry timing and ordered factorizations (checklist item 2)

- Lean: `blockCarry_causal` has the hypothesis `∀ i < 4r` and concludes that two multiplier sequences agreeing on the indices below 4r have the same `c_r = t_{4r+3} − 1`. Block r uses `m(4r), m(4r+1), m(4r+2), m(4r+3)`, **all outside the hypothesis range**. So `c_r` does **not** depend on the current block's (b, m_{4r+1}, m_{4r+2}, j).
- Numerics (A3): `c_r` was computed in two ways — the full word recursion `w_{k+1} = w_k·Σ_{i<m_k} 2^{i·a_k} + 1` modulo 2⁴⁰⁹⁶ (valuation of `w_{4r+3}+1`), and the prefix-only shift `v₂(w_{4r} + 4)` — on 54 random chains (r ≤ 38, all four classes mod 4). They agree every time. Re-drawing `(m_{4r}, m_{4r+1}, m_{4r+2}, m_{4r+3}) ∈ [2, 13]⁴` 1620 times never changed `c_r`. The engine's `c_of` agrees with the independent recursion on 196 further chains (A6).
- Consequences for Appendix A. (i) Section 1 is fine: `j = 5c−1` is chosen after the incoming carry is known; "use this block with the actual carry at each remaining step" is the correct formulation, since the carries of the later blocks depend on the whole chosen prefix, including the ordered factorization (2, 2) of p = 4. (ii) Section 3, "Later b", "Later p", "Later j": all the variable parameters of a block are chosen **inside** that block, so the carry used there is fixed by the (fixed) prefix. (iii) Negative `v`: `c` is a fixed integer ≥ 3 and **varying p (even, any ordered factorization such as 2·(2m+1) or 4m) cannot change it**; A5 checks `c₂ = 3` against 87 alternatives of the steered block's `p ∈ {4,…,60}`, `j ∈ {2,3,4}`.
- Precise form of the Lean hypothesis (R-C): the auxiliary index 0 of a multiplier sequence can be held fixed, and `c_r` is a function of `(m_i)_{i<4r}` only. In particular `c_1 = 1` for **every** initial triple `(m₁, m₂, m₃)`, by the stronger Lean statement for odd r; causality alone would allow `c_1` to depend on that triple. At r = 2 such dependence does occur (see the next bullet).
- Structure (not needed by the proof): `c_r = 1` for r odd, `c_r = 2` for 4 ∣ r, `c_r ≥ 3` for r ≡ 2 (mod 4) (the 54 random chains of A3 reach 7, the `m₁`-variation demonstration reaches 8; `c₂ = 3` if `m₁ = 2`, else 4 on the all-2 chain). Negative `v` needs c ≥ 3, so that branch only occurs at levels r ≡ 2 (mod 4). Early multipliers do change later carries (for the all-2 chain, `c₆ = 6` if `m₁ = 2` and 3 if `m₁ ∈ {3,4,5}`) — this is exactly why the prefix must be fixed, including ordered factorizations, in Section 2.

### 2.3 Positivity horizon and level numbering (checklist item 3)

The level-r residual is `u_r = U_{4r}`; level 1 is `U₄`, the output of the initial block; block r maps `u_r → u_{r+1}`. Expanding levels 1,…,k reaches `u_{k+1}`. The all-chains statement "0 < u_r < 5/8 for 1 ≤ r ≤ 425" has first failure at **r\* = 426**. The script reconstructs the R-B-Inf chain (`m₁ = 5`, all later multipliers 2, tail residual 1/5 at level 427): `c₄₂₆ = 12`, `u₄₂₆ = −9/80`, `u₄₂₅ = 711/1280`, and every `u_r` with 1 ≤ r ≤ 425 lies in (0, 5/8). So `k + 1 ≤ 425 ⟺ k ≤ 424` is the right range, and the **every-chain input** "0 < u_r for all chains" is sharp: it cannot be extended to r = 426. What this negative witness does **not** establish is a statement about the realizing chains of irrational frequencies near the R-B-Inf frequency (R-C finding 5); Appendix A as written applies the every-chain input to an arbitrary realizing chain of each `y_i`, so the argument as written stops at k = 424, and whether a cleverly chosen realizing chain could push it further is not examined here. For an irrational chain the residuals are irrational, so "≥ 0" is "> 0".

### 2.4 Step-by-step audit

| Appendix A step | Verdict |
| --- | --- |
| Claim and scope, E⁽ᵏ⁾ convention | correct (§2.1) |
| §1: `u′ − 1/5 = 24(5c−1)(u − 1/5)` | correct; exact (A1). Note the map **expands** the distance by 24(5c−1) ≤ M; the radius 1/(240Mᵏ) makes it ≤ 1/240 after ≤ k steps (R2). |
| §1: `1/5 ± 1/240 = 47/240…49/240 ⊂ (40/240, 50/240) = (1/6, 5/24)`; no point of G in it | correct (A2). Every state on the path is in (1/6, 5/24) ⊂ (0, 5/8) ∖ G, and `6u ∈ (1, 5/4)` so the block (6, 2·2, 5c−1) is admissible, with `j = 5c−1 ≥ 4`. |
| §2: distinct f_i, one-sided limit α, irrationals y_i between f_i and α | correct; y_i ∈ I and y_i → α from the same side. |
| §2: finitely many positions, subsequence fixing each bounded parameter, first divergent parameter → ∞ | correct (finitely many positions: 2 + 3k). |
| §2: fixed products fix ordered factorizations, hence the actual carries of fixed blocks and the incoming carry of the first variable block | correct by §2.2 (the carry of the first variable block depends only on the fixed prefix). |
| §2: all residuals are affine in the input with **nonzero slope** | correct; the slope is a positive integer: 2p₀·j·∏(b·p·j) (R4). |
| §2: strict conditions at y_i transfer to f_i; G-hits remove finitely many f_i | correct: u_s(f) − u_s(α) = slope·(f − α) and f_i, y_i lie on the same side of α; a nonconstant affine function takes each value of the finite set G ∩ (0, 5/8) at most once. |
| §2: if every block stays fixed, surviving paths for large i | correct. |
| §3 initial p₀ | correct. `p₀ → ∞` forces `α = 1/2`; the largest even `p₀ < 1/(2g)` (g = f−1/2) has `0 < d ≤ 4g`; progression `2 − jd` (mesh d → 0) hits J_k since `2 − 2d > 1/5 + rad`. `c₁ = 1` whatever the factorization. |
| §3 initial j | correct; `d = (2−u₁)/j > 0` and → 0 on witnesses, transfers (sign and limit) to f_i. |
| §3 later b | correct; `bu < 5/4` always holds (v > 0 ⟹ pv < 1 ⟹ v < 1/4), `b → ∞` ⟹ `u → 0⁺`; `b = ⌊1/u⌋ + 1` gives `0 < v ≤ u` (note `b ≥ 2` eventually). |
| §3 later p, `v → 0` | correct; `pv = 1 − (c−u′)/j` is bounded (|pv| ≤ c), `v ≠ 0` (an integer `c − j` cannot lie in (0, 5/8), and irrational residuals are irrational), the sign transfers. |
| §3 later j | correct; `h = (c−u′)/j > 0` strictly because `c ≥ 1 > 5/8 > u′`; h → 0⁺ transfers. |
| §3 positive v | correct; `p` the largest even integer `< 1/v` gives `0 < h ≤ 2v`; `{c − jh : j ≥ 2}` descends from `c − 2h > 1/5 + rad` with mesh `h < 2·rad` and so lands in J_k. |
| §3 negative v | correct; algebra `u′ = c − (c−1)(1 + p|v|) = 1 − (c−1)p|v|` is exact (A5); `c > j(1+p|v|) > j ≥ 2` forces `c ≥ 3` and `j = c−1 ≥ 2` is admissible; the engine's range `p ≤ ((c−2)B−1)/(2|z|)` is implied by `u′ > 0`; `p` runs over even integers ≥ 4 with mesh 2(c−1)|v| → 0 from near 1 down past 1/5. |
| Conclusion: contradiction | correct; the steered path is admissible for the engine and survives. |

### 2.5 Issues and required repairs

None of these is a false implication; each is a missing justification or a scope statement that a referee would insist on.

- **R1 (scope/evidence).** State exactly which positivity statement is used: "for every infinite multiplier chain, 0 < U₄ᵣ < 5/8 for 1 ≤ r ≤ 425". Its upper half is kernel-verified for all r, its lower half only for r ≤ 4. Label: `Lean-supported paper proof` for k ≤ 3, `Paper proof` relative to the Phase 48 horizon for 4 ≤ k ≤ 424. Also say that the horizon is sharp for this proof (§2.3).
- **R2 (misnomer).** Section 1 calls the 1/5-neighborhood step a contraction; it is an expansion by 24(5c−1) ≤ M. The proof is right (radius × Mᵏ = 1/240); say so, and use the correct exponent: a state reached by `s − r₀ − 1` expansions after a landing at level `r₀ + 1` has `|u_s − 1/5| < M^(s−r₀−1)·ρ ≤ 1/240` (valid also at k = 0), each step using `c_r ≤ 4r+2 ≤ 4k+2`. (The first revision of this note had the exponent `s − r₀`, which can exceed 1/240 at the terminal state; R-C finding 1. The verifier's label "contraction" was likewise corrected to "expansion".)
- **R3 (carry lemma).** State and cite Lemma C (§2.6): `c_r` is a function of `m_i`, `i < 4r`. This answers the worry that varying (b, p) or the ordered factorization of p could change `c`. Spell out that fixing ordered factorizations of the **fixed** blocks is what fixes the incoming carry of the first variable block.
- **R4 (slopes).** Give the slope: `u₁(f)` has slope 2p₀m₃ and `u_{s+1}` has slope `b_s p_s j_s` times that of `u_s`, all positive integers; `d(f) = 1 − 2p₀(f−1/2)` has slope −2p₀. The proposed text asserts "nonzero slope" without it.
- **R5 (edge cases d = 0, h = 0, v = 0, z = 0).** Add: strict positivity of `d` and `h` on the rational inputs is part of the same-side transfer (they are strictly positive at the witnesses); `d = 0`, `v = 0` or `z = 0` for a rational input can occur for at most one value of f along a fixed affine prefix, so only finitely many f_i. The engine's `z == 0 ⟹ continue` is harmless because then `u′ = c − j ∈ ℤ` cannot lie in (0, 5/8). The text treats `v = 0` only.
- **R6 (the transfer lemma).** State it once as a lemma (Lemma T) and list every strict condition it is applied to: `0 < u_s`, `u_s < 5/8` at fixed levels, `d > 0`, `h > 0`, the sign of `v`, the "→ 0 from one side" claims, `u_s ∉ G`.
- **R7 (AP landing).** State Lemma A: if `0 < s < ρ = 1/(240Mᵏ)` and `a ≥ 1`, then `{a − js : j ≥ 2}` meets J_k. Used for (a, s) = (2, d), (c, h), and with p as the index for the negative branch.
- **R8 (monotonicity).** The final sentence ("the union of the exclusions detectable at these budgets is finite") already follows from there being finitely many budgets (a finite union of finite sets). Monotonicity E⁽ᵏ⁾ ⊂ E⁽ᵏ⁺¹⁾ (immediate from the engine: a dead leaf stays a dead leaf) additionally identifies the union with the last set E⁽⁴²⁴⁾. It proves only **non-strict** inclusion; no strictness is claimed.
- **R9 (what is not claimed).** Appendix A is ineffective (the denominators of the exceptional rationals are not bounded by it) and gives no uniform budget; both questions stay `Open`. Part 2 gives an effective bound only at k ≤ 1.
- **R10 (parity of products, R-C finding 5).** The text never says that a *fixed* product of the witness prefix may be an odd composite (for example 3·5); the fixing of ordered factorizations covers it. Evenness (so that the factorization (2, p/2) is available) is a requirement only on the products chosen by the even-step constructions of Section 3.

### 2.6 Repaired proof (complete)

**Setting.** Fix 0 ≤ k ≤ 424 and M = 24(5(4k+2) − 1), ρ = 1/(240Mᵏ), J = (1/5 − ρ, 1/5 + ρ). Parameters of a prefix: `(p₀, j)` for the initial block (`p₀ = m₁m₂`, `j = m₃`) and `(b, p, j)` for each level r = 1…k (`b = m_{4r}`, `p = m_{4r+1}m_{4r+2}`, `j = m_{4r+3}`). The residuals are `u₁ = 2 − j d`, `d = 1 − 2p₀(f − 1/2)`, and `u_{r+1} = c_r − j(1 − p(bu_r − 1))`.

**Lemma C (carry causality).** `c_r` is a function of `(m_i)_{i<4r}`, and `1 ≤ c_r ≤ 4r+2`. *(Lean-supported: `blockCarry_causal`, `trailingOnes_le`.)*

**Lemma E (expansion).** For `b = 6`, `p = 4` (ordered factorization (2, 2)), `j = 5c−1`: `u′ − 1/5 = 24(5c−1)(u − 1/5)`. *Proof:* `6u − 1 = 1/5 + 6e` for `u = 1/5 + e`, so `1 − 4(6u−1) = 1/5 − 24e` and `u′ = c − (5c−1)(1/5 − 24e) = 1/5 + 24(5c−1)e`. ∎ If `u_{r₀+1} ∈ J` (so `|u_{r₀+1} − 1/5| < ρ`; here `0 ≤ r₀ ≤ k`, with `r₀ = 0` meaning the initial output `u₁`), then, using this block with the actual carries `c_r ≤ 4r+2` for r = r₀+1,…,k, the state `u_s` (`r₀+1 ≤ s ≤ k+1`) has undergone `s − r₀ − 1` expansions, each by a factor `24(5c_r − 1) ≤ M`, so `|u_s − 1/5| < M^(s−r₀−1)·ρ ≤ Mᵏρ = 1/240` (the exponent is at most k, also for k = 0). Hence every state lies in (47/240, 49/240) ⊂ (1/6, 5/24), which avoids G, lies in (0, 5/8), and satisfies `6u ∈ (1, 5/4)`; the next carry is whatever it is, and the block is always admissible because `j = 5c−1 ≥ 4`.

**Lemma A (arithmetic-progression landing).** If `0 < s < ρ` and `a ≥ 1`, then some integer `j ≥ 2` has `a − js ∈ J`. *Proof:* the terms `a − js` (j = 2, 3, …) decrease with step `s < 2ρ = |J|` from `a − 2s ≥ 1 − 2ρ > 1/5 + ρ` (as `3ρ ≤ 1/80 < 4/5`) to −∞, so they cannot jump over J. ∎ (For the negative branch the same statement is applied with p as the index.)

**Lemma T (same-side transfer).** Let `φ` be an affine function with nonzero slope, `f_i → α`, `y_i → α`, and for each i the points `f_i, y_i` lie strictly on the same side of α. If `φ(y_i) ∈ (a, b)` for all i, then `φ(f_i) ∈ (a, b)` for large i. If `φ(y_i) → 0` with a fixed strict sign, `φ(f_i) → 0` with the same sign. For a finite set S, `φ(f_i) ∉ S` for all but finitely many i. *Proof:* `φ(f) − φ(α) = slope·(f−α)`; the strict inequality at `y_i` fixes the sign of `slope·(y_i − α)`, which is the sign of `slope·(f_i − α)`; if `φ(α)` is interior the inequality is open and persists. A nonconstant affine function takes each value of S once. ∎ All residuals along a fixed prefix are affine in f with positive integer slope (R4).

**Proof of the theorem.** Suppose E⁽ᵏ⁾ is infinite. Pick distinct `f_i ∈ E⁽ᵏ⁾` with `f_i → α ∈ [1/2, 5/8]` strictly from one side (the set is bounded, infinitely many terms are on one side). Pick irrationals `y_i ∈ I` strictly between `f_i` and α. By irrational surjectivity each `y_i` has a realizing chain; by the horizon (kernel-verified for k ≤ 3, paper proof beyond) its residuals `u_1, …, u_{k+1}` lie in (0, 5/8). Pass to a subsequence in which each of the 2 + 3k parameters is either constant (then called fixed, and for a fixed product also its ordered factorization is constant) or → ∞, choose the first non-constant position (a position is "first divergent" if all earlier ones are constant). An already fixed product may be **any** composite number, odd ones included; evenness is required only of the products *chosen* by the steering below (R10). By Lemma C the carries of all fixed blocks and the incoming carry `c` of the first variable block are the same for `y_i` and for the rational input that keeps the same fixed prefix.

*(All fixed.)* By Lemma T, for large i the same prefix applied to `f_i` has every `u_s ∈ (0, 5/8) ∖ G` for s ≤ k+1 (G-hits and `z = 0` remove finitely many i). The path is admissible, so `f_i ∉ E⁽ᵏ⁾`; contradiction.

*(First divergent position.)* Keep the fixed prefix for `f_i` (valid for large i by Lemma T) and replace the divergent parameter and every later one as follows, then continue with Lemma E. In all cases the final state is in J ⊂ (1/6, 5/24) ∖ G and at most k blocks remain, so the path reaches level k+1 without meeting G.

- *Initial p₀.* `α = 1/2`. Take p₀ the largest even integer below `1/(2g)`, `g = f_i − 1/2`; then `0 < d ≤ 4g → 0`; Lemma A with (a, s) = (2, d).
- *Initial j (p₀ fixed).* `d(f_i) → 0⁺` by Lemma T; Lemma A with (2, d).
- *b (level r).* `u_r(f_i) → 0⁺` by Lemma T; set `b = ⌊1/u⌋ + 1`, `0 < v = bu − 1 ≤ u`; continue as for positive v.
- *p (b fixed).* `v(f_i) → 0` with a fixed sign by Lemma T. If `v > 0`: p the largest even integer `< 1/v`, `0 < h ≤ 2v`, Lemma A with (c, h). If `v < 0`: the witnesses force `c > j ≥ 2`, so the (fixed) incoming `c ≥ 3`; take `j = c − 1` and let p run over even integers `≥ 4`: `u′ = 1 − (c−1)p|v|` descends with mesh `2(c−1)|v| → 0` from ≈ 1 to −∞, so some p gives `u′ ∈ J`.
- *j (b, p fixed).* `h(f_i) → 0⁺`; Lemma A with (c, h).

Every choice is a valid block (`b ≥ 2`, `p` even ≥ 4 with the factorization (2, p/2), `j ≥ 2`) whose output lies in (0, 5/8); the carry used in the formula is the fixed `c` by Lemma C. Hence `f_i ∉ E⁽ᵏ⁾` for large i, a contradiction. ∎

(Scope as in §0: kernel-verified inputs for k ≤ 3; the horizon, for 4 ≤ k ≤ 424, is the Phase 48 paper proof.) The mechanism is executed in A5: 87 paths in total, covering every first-divergent type (initial p₀, initial j, later b, later p with positive v, later p with negative v at c = 3 and c = 4, later j) at k up to 6, with true carries re-derived from the multiplier list alone, every state in (0, 5/8) ∖ G.

## 3. Part 2 — the exact classification of E⁽¹⁾

Throughout, `f ∈ (1/2, 5/8)`, `x = 1/(2f − 1) > 4`, and a first block (p₀, j) with composite `4 ≤ p₀ < x` has `d = 1 − p₀/x ∈ (0, 1)` and output `u₁ = 2 − jd`, admissible iff `u₁ ∈ (0, 5/8)`, i.e. `11/8 < jd < 2` (then `j ≥ 2` automatically). Since the level-1 carry is `c₁ = 1`, the next block is `u₂ = 1 − j′H/B` with `H = B − p(bA − B)` for `u₁ = A/B` in lowest terms.

### 3.1 The level-1 theory (c₁ = 1)

**Zone and Γ.** u ∈ (0, 5/8) has a level-1 child iff some integer b has `1 < bu < 5/4` (c = 1 excludes `z < 0`; for `0 < v = bu − 1 < 1/4`, take p the largest even integer with `pv < 1`, so `h = 1 − pv ∈ (0, 2v] ⊂ (0, 1/2)`, and the open interval `(3/(8h), 1/h)` of length > 1 contains an admissible j ≥ 2). The u with no child form

```math
Γ = {1/4} ∪ [5/16, 1/3] ∪ [5/12, 1/2]
```

(because the intervals `(1/b, 5/(4b))` cover (0, 1/4) for b ≥ 5 and leave exactly these gaps in (0, 5/8)). Verified by A6 on all 2740 reduced `u` with B ≤ 120 against the engine's `children()`.

**Σ.** Let `Σ = G ∪ Γ ∪ DEAD₁`, where DEAD₁ is the set of reduced u = A/B with `B ∤ 24`, outside Γ, all of whose children are in G. A level-1 state has engine status `E` at budget 1 exactly when it lies in Σ. (⟸ and ⟹ both hold because a universal good state is a fixed point of a c = 1 block — `(b, p, j) = ((B+q)/A, (B−1)/q, B−A)` has `z = q`, `H = 1` and output `u′ = u` — so it is its own non-grid child and lies in none of G, Γ, DEAD₁; checked on all 3959 good states with B ≤ 400 in A6.) Hence **f ∈ E⁽¹⁾ ⟺ every admissible first-block output lies in Σ**. The 71 members are in addition certified directly by the engine in B4.

**Scope of "dead" (R-C finding 4).** The denominator bound for DEAD₁ below applies to states of the *open zone* (outside Γ) with `B ∤ 24` all of whose children are in G. States in the closed gaps of Γ have **no** child and can have arbitrary denominators: for example every rational `u ∈ (5/12, 1/2)` occurs as an initial output (`p₀ = 4`, `j = 5`, `f = 1/2 + (u+3)/40`). They are dead leaves and lie in Σ; they never enter the finite list, and the AP lemma of §3.3 only uses the part of Σ inside (0, 1/4), where Γ is empty.

**Child formula.** For `u = A/B`, `g = gcd(B, 24)`, `B′ = B/g`, a child is `(b, p, j)` with `z = bA − B ∈ (0, B/4)`, `p` composite, `H = B − pz > 0`, `3B < 8jH < 8B`, and `u₂ = 1 − jH/B ∈ G ⟺ B ∣ 24jH ⟺ B′ ∣ jH`. Since `H ≡ −pbA (mod B′)` and `gcd(A, B′) = 1`: `B′ ∣ H ⟺ B′ ∣ pb`; and, **if the child `u₂` is in G**, `B ∣ 24jH ⟹ B ∣ 24jpb` (because `jH ≡ −jpz ≡ −jpbA (mod B)`; again `gcd(A, B) = 1`). The converse implication `B ∣ 24jpb ⟹ u₂ ∈ G` also holds, since `B ∣ 24jpbA` and `24jH ≡ −24jpbA (mod B)`.

**Lemma 1.** If `H < 5B/16`, the admissible j form an interval of length `5B/(8H) > 2`, so they include two consecutive integers; if all are in G then `B′ ∣ H`, i.e. `B′ ∣ pb`. (Checked on 181172 triples (u, b, p).)

### 3.2 DEAD₁ is finite: B ≤ 3744, and the list has 55 states

Let `u = A/B` be a dead state of the open zone (in lowest terms, `B ∤ 24`, outside Γ, all children in G), `b₀ = ⌊B/A⌋ + 1`, `z₀ = b₀A − B ∈ [1, A]`, `4z₀ < B`, `B′ ≥ 2`.

- **Case I: 64z₀ < 5B.** The p-window `(11B/(16z₀), B/z₀)` has length > 4, so it holds two even integers `p, p+2` (each ≥ 4, composite, each with `H < 5B/16`). Lemma 1 gives `B′ ∣ pb₀` and `B′ ∣ (p+2)b₀`, so `B′ ∣ 2b₀`. Write `2b₀ = mB′`; then `B(mA − 2g) = 2gz₀`, a positive integer left side, so `B ≤ 2gz₀ ≤ 2gA`. If `A ≤ 2g`, `B ≤ 4g²`; if `A > 2g`, `B ≤ 2gA/(A − 2g) ≤ 2g(2g+1)`. Since `g ∣ 24`: **B ≤ 2352**.
- **Case II: 64z₀ ≥ 5B.** Then `B/A ≤ 64/5` so `b₀ ≤ 13`, and every valid p satisfies `p < 64/5`, `p ≤ 12`.
  - *IIa: some composite p lies in the window.* Lemma 1 ⟹ `B′ ∣ pb₀`, so `B ≤ 24·12·13 = 3744`.
  - *IIb: otherwise.* The largest even `p_e` with `p_e z₀ < B` satisfies `(p_e + 2)z₀ ≥ B`, i.e. the **weak** inequality `p_e z₀ ≥ B − 2z₀` (equality does occur: the dead state `7/18` has `b₀ = 3`, `z₀ = 3`, `p_e = 4`, `4·3 = 18 − 2·3`; R-C finding 2). Not being in the window, `p_e z₀ ≤ 11B/16`, so `B − 2z₀ ≤ 11B/16`, i.e. `z₀ ≥ 5B/32`. Equality `z₀ = 5B/32` is impossible: then `6z₀ = 15B/16 ∈ (11B/16, B)`, so `p = 6` would be a composite inside the supposedly empty window. Hence `z₀ > 5B/32`, `p_e < B/z₀ < 32/5`, `p_e ≤ 6`; `p_e = 6` would lie in the window, hence `p_e = 4`, `6z₀ ≥ B`, `H₄ = B − 4z₀ ∈ [5B/16, B/3]`, so `(b₀, 4, 2)` is admissible. Dead ⟹ `B ∣ 48H₄ ⟹ B ∣ 192z₀ ⟹ B ∣ 192b₀`, so **B ≤ 192·13 = 2496**.

So dead ⟹ `B ≤ 3744`. The script re-checks every structural claim of these cases on **all** zone states with B ≤ 6160 (Case I: 2851842 states, IIa: 3068583, IIb: 87116) and enumerates DEAD₁ exhaustively up to B ≤ 6160: **|DEAD₁| = 55, largest denominator 576, none in 3744 < B ≤ 6160.** (`Paper proof` for the bound; `Finite certificate` for the list.)

DEAD₁ = 3/16, 9/16, 7/18, 7/30, 9/32, 13/32, 19/32, 7/36, 13/36, 9/40, 5/48, 11/48, 13/48, 19/48, 25/48, 29/48, 9/56, 13/60, 9/64, 19/64, 39/64, 13/72, 25/72, 29/72, 19/80, 13/96, 19/96, 23/96, 25/96, 29/96, 55/96, 59/96, 29/120, 39/128, 55/144, 59/144, 39/160, 55/192, 59/192, 113/192, 115/192, 119/192, 59/240, 55/288, 113/288, 115/288, 119/288, 55/336, 113/384, 115/384, 119/384, 113/480, 119/480, 113/576, 115/576.

### 3.3 Reduction of E⁽¹⁾ to a finite explicit set

Let `F = (G ∪ DEAD₁) ∖ Γ ⊂ (0, 5/8)` (64 points) and `F_low = F ∩ (0, 1/4)` (28 points; note Γ ∩ (0, 1/4) = ∅, so Σ ∩ (0, 1/4) = F_low).

**Lemma AP.** For a fixed composite `p₀ < x`, the admissible outputs are the progression `2 − jd`. The terms in (0, 1/4) are the integers j in an open interval of length `1/(4d)`, hence at least `⌈1/(4d)⌉ − 1` consecutive terms of step d, all in F_low. The longest arithmetic progression in F_low has **L = 8** terms (exact computation). Hence for `f ∈ E⁽¹⁾`: `⌈1/(4d)⌉ − 1 ≤ 8`, `d ≥ 1/36`. Taking `p₀` the largest even integer `< x` gives `d ≤ 2/x`, so **x ≤ 72**, i.e. `f ≥ 1/2 + 1/144`.

**Candidates.** Let `f ∈ E⁽¹⁾`, `4 < x ≤ 72`.
- **(C1)** If some composite `p₀ < x` has `d < 1/8`, then (open interval of length > 2) at least two consecutive terms of the progression lie in (0, 1/4), hence in F_low, so `d` is a difference of two points of F_low (204 values below 1/8) and `f = 1/2 + (1−d)/(2p₀)`, with `4 ≤ p₀ ≤ 71`. 9818 candidates. For `x > 16` the largest even `p₀ < x` has `d ≤ 2/x < 1/8`, so this covers all `x > 16`.
- **(C2)** Otherwise `x ≤ 16` and every composite `p₀ < x` has `d ≥ 1/8`; then `p₀ ≤ 15` and `j < 2/d ≤ 16`, so there are finitely many output functions `u_{p₀,j}(f) = 2 − j + 2jp₀(f − 1/2)`, all strictly increasing. There are **two different point sets** here (R-C finding 3).
  1. *Zone cut points.* Cut `[17/32, 5/8]` at every f where an admissibility condition or a zone endpoint is crossed (`x = p₀`, `d = 1/8`, or `u_{p₀,j} ∈ {0, 1/4, 5/16, 1/3, 5/12, 1/2, 5/8}`): **390** cut points (including both ends `17/32` and `5/8`), hence **389** open pieces. On an open piece every output has a constant *zone class* (it stays in one of the open intervals of the zone or in one component of Γ). The exact check finds that each of the **131** open pieces inside the region R_ii (every composite `p₀ < x` has `d ≥ 1/8`) contains an output in the open zone `(0, 5/8) ∖ Γ`; **258** further pieces have some `d < 1/8` and are covered by C1.
  2. *Preimages of F.* An output in the open zone belongs to Σ only if it equals a point of the finite set F, and that **can happen in the interior of a piece**: it is one value of f per (p₀, j, c ∈ F). Adding these preimages (3948 points in `[17/32, 5/8]`) to the 390 cut points gives **4212** distinct points in the closed interval. They are candidates, not partition points.

  So an `f ∈ E⁽¹⁾` with `x ≤ 16` is one of the 4212 points (or is covered by C1); all those below 5/8 are members of C2 (verified in the script; the endpoint 5/8 is external). The Γ ends and `0, 5/8` enter C2 through the first set, `c ∈ F` through the second. 6243 candidates in C2. (A piece with all outputs in Γ would be a new family; none exists, so no appeal to realizability is needed.)

The union has 15207 candidates, the largest denominator is **Q₁ = 564480 = 2⁸·3²·5·7²**. So `E⁽¹⁾ ⊂ {candidates}` and every member has `q ≤ 564480` — an effective, uncapped bound (`Paper proof` of completeness; `Finite certificate` of the list).

### 3.4 The exact set

Each candidate was evaluated exactly: every admissible output of every composite `p₀ < x` must lie in Σ. Exactly **71** survive; the Phase 48 engine (budget 1) certifies each as `E`, and `Engine(0)` certifies 12 of them (= E⁽⁰⁾). The maximum denominator is 36864 and `max x = 24` (at 25/48).

Cross-checks (all `Finite certificate`):
- Brute force over **every** reduced `f` with `q ≤ 10000`: 57 members, equal to the members of the 71 with `q ≤ 10000`. (`--full` reproduces this, ≈ 3 min; the default run covers q ≤ 3000: 41 members.)
- Restricted sweep, 13-smooth q in (10000, 140000]: 14 members, again equal to the members of the 71 in that range (`--full`). It is **not** exhaustive over all q in that range; it corroborates, the proof of completeness is §3.3.
- Reference run with `alive1` in place of the stored DEAD₁ list, q ≤ 500: identical.
- Phase 48 engine, budget 1, all q ≤ 300: 3398 included, 20 excluded, 6 undecided; the 20 are exactly E⁽¹⁾ ∩ {q ≤ 300}.
- Neon (`classify_rational_sound`, depth ≤ 3): never `INCLUDED` on E⁽¹⁾, `EXCLUDED` for all 71.
- R-C (cross-provider review, independent implementation, run on Hail): regenerated the first-level outputs, tested every candidate directly for an off-grid successor **bypassing the stored DEAD₁ list**, and recovered exactly the same 71 fractions with the same denominators, `x`-values and minimum budgets (maximum `x` 24, maximum denominator 36864, attained twice; 12 at budget 0). R-C also re-derived the three denominator bounds and the 55 states with a separate enumeration of every in-zone state with `B ≤ 3744`, and the longest progression in F_low (eight terms, from `7/30` with step `1/480`).

### 3.5 The 71 members (sorted by value)

`bud` is the minimal budget (0: already in E⁽⁰⁾); `x = 1/(2f − 1)`; "roster" says whether f is among the Phase 48 95 exclusions.

| # | f | q | bud | roster | x |
| --- | --- | --- | --- | --- | --- |
| 1 | 25/48 | 48 | 0 | in | 24 |
| 2 | 103/192 | 192 | 1 | in | 96/7 |
| 3 | 13/24 | 24 | 0 | in | 12 |
| 4 | 107/192 | 192 | 1 | in | 96/11 |
| 5 | 9/16 | 16 | 0 | in | 8 |
| 6 | 109/192 | 192 | 1 | in | 96/13 |
| 7 | 73/128 | 128 | 1 | in | 64/9 |
| 8 | 55/96 | 96 | 0 | in | 48/7 |
| 9 | 7/12 | 12 | 0 | in | 6 |
| 10 | 337/576 | 576 | 1 | in | 288/49 |
| 11 | 1349/2304 | 2304 | 1 | in | 1152/197 |
| 12 | 75/128 | 128 | 1 | in | 64/11 |
| 13 | 2701/4608 | 4608 | 1 | in | 2304/397 |
| 14 | 1801/3072 | 3072 | 1 | in | 1536/265 |
| 15 | 1577/2688 | 2688 | 1 | in | 1344/233 |
| 16 | 9463/16128 | 16128 | 1 | in | 8064/1399 |
| 17 | 169/288 | 288 | 1 | in | 144/25 |
| 18 | 2029/3456 | 3456 | 1 | in | 1728/301 |
| 19 | 451/768 | 768 | 1 | in | 384/67 |
| 20 | 8119/13824 | 13824 | 1 | in | 6912/1207 |
| 21 | 1015/1728 | 1728 | 1 | in | 864/151 |
| 22 | 16241/27648 | 27648 | 1 | in | 13824/2417 |
| 23 | 2707/4608 | 4608 | 1 | in | 2304/403 |
| 24 | 16243/27648 | 27648 | 1 | in | 13824/2419 |
| 25 | 1129/1920 | 1920 | 1 | in | 960/169 |
| 26 | 113/192 | 192 | 0 | in | 96/17 |
| 27 | 227/384 | 384 | 1 | in | 192/35 |
| 28 | 303/512 | 512 | 1 | in | 256/47 |
| 29 | 1857/3136 | 3136 | 1 | in | 1568/289 |
| 30 | 11143/18816 | 18816 | 1 | in | 9408/1735 |
| 31 | 199/336 | 336 | 1 | in | 168/31 |
| 32 | 2389/4032 | 4032 | 1 | in | 2016/373 |
| 33 | 531/896 | 896 | 1 | in | 448/83 |
| 34 | 9559/16128 | 16128 | 1 | in | 8064/1495 |
| 35 | 1195/2016 | 2016 | 1 | in | 1008/187 |
| 36 | 19121/32256 | 32256 | 1 | in | 16128/2993 |
| 37 | 3187/5376 | 5376 | 1 | in | 2688/499 |
| 38 | 19123/32256 | 32256 | 1 | in | 16128/2995 |
| 39 | 797/1344 | 1344 | 1 | in | 672/125 |
| 40 | 1993/3360 | 3360 | 1 | in | 1680/313 |
| 41 | 1329/2240 | 2240 | 1 | in | 1120/209 |
| 42 | 1595/2688 | 2688 | 1 | in | 1344/251 |
| 43 | 997/1680 | 1680 | 1 | in | 840/157 |
| 44 | 2279/3840 | 3840 | 1 | in | 1920/359 |
| 45 | 2659/4480 | 4480 | 1 | in | 2240/419 |
| 46 | 3191/5376 | 5376 | 1 | in | 2688/503 |
| 47 | 3989/6720 | 6720 | 1 | in | 3360/629 |
| 48 | 5319/8960 | 8960 | 1 | in | 4480/839 |
| 49 | 7979/13440 | 13440 | 1 | in | 6720/1259 |
| 50 | 15959/26880 | 26880 | 1 | in | 13440/2519 |
| 51 | 19/32 | 32 | 0 | in | 16/3 |
| 52 | 457/768 | 768 | 1 | in | 384/73 |
| 53 | 229/384 | 384 | 1 | in | 192/37 |
| 54 | 10999/18432 | 18432 | 1 | **new** | 9216/1783 |
| 55 | 1375/2304 | 2304 | 1 | in | 1152/223 |
| 56 | 22001/36864 | 36864 | 1 | **new** | 18432/3569 |
| 57 | 3667/6144 | 6144 | 1 | in | 3072/595 |
| 58 | 22003/36864 | 36864 | 1 | **new** | 18432/3571 |
| 59 | 917/1536 | 1536 | 1 | in | 768/149 |
| 60 | 2293/3840 | 3840 | 1 | in | 1920/373 |
| 61 | 115/192 | 192 | 0 | in | 96/19 |
| 62 | 1153/1920 | 1920 | 1 | in | 960/193 |
| 63 | 77/128 | 128 | 1 | in | 64/13 |
| 64 | 2977/4928 | 4928 | 1 | in | 2464/513 |
| 65 | 17863/29568 | 29568 | 1 | **new** | 14784/3079 |
| 66 | 29/48 | 48 | 0 | in | 24/5 |
| 67 | 155/256 | 256 | 1 | in | 128/27 |
| 68 | 233/384 | 384 | 1 | in | 192/41 |
| 69 | 39/64 | 64 | 0 | in | 32/7 |
| 70 | 59/96 | 96 | 0 | in | 48/11 |
| 71 | 119/192 | 192 | 0 | in | 96/23 |

The 12 budget-0 members are 25/48, 13/24, 9/16, 55/96, 7/12, 113/192, 19/32, 115/192, 29/48, 39/64, 59/96, 119/192. Odd parts of the denominators: 1 (×8), 3 (×20), 7, 9 (×9), 15 (×4), 21 (×6), 27 (×5), 35 (×3), 49, 63 (×6), 77, 105 (×5), 147, 231.

### 3.6 Consequences and hand-off

- Budget 0 gives 12 exclusions (Q₀ = 1872 in Phase 48); budget 1 gives exactly 71 with sharp Q = 36864 and a priori Q₁ = 564480. The 28 remaining Phase 48 exclusions have budget ≥ 2 because E⁽¹⁾ is exact; the Phase 48 engine certifies 23 of them at budget 2 and all 28 at budget 3 (largest denominator 258048).
- The roster and registry should record 4 new Lambert-spectrum exclusions (`10999/18432`, `22001/36864`, `22003/36864`, `17863/29568`), as a `Finite certificate` conditional on the Phase 48 positive-state soundness theorem (and, via the grid-free tree of §3.7, as a `Lean-supported paper proof` that does not use the grid obstruction); the effective-denominator-bound and exact-E⁽¹⁾ statements are `Paper proof` + `Finite certificate`. Nothing here is Lean-formalized. I did not edit the roster or the registry.
- The k = 1 method used c₁ = 1 (no negative-z children) and a closed form for the level-2 state. At k = 2, c₂ ∈ {3, 4} brings negative-z children and a 2-adic dependence on `m₁`; the natural next lemma is the analogue of Lemma AP for the level-2 outputs, and the analogue of the DEAD₁ bound for `c ≥ 3`. This is `Open`.

### 3.7 The four new exclusions terminate even without grid pruning (R-C corroboration)

R-C observed, and I reproduced with the Phase 48 `children()` (script B4), that the four new exclusions do not need the den ∣ 24 leaf rule at all. For all four the only initial composite is `p₀ = 4` with the unique split (2, 2), so `m₁ = 2`; then `c₁ = 1`, `c₂ = 3`, `c₃ = 1` (R-C: for `m₁ = 2`, `w₂ = 6`, `a₂ = 4`, `w₃ ≡ 7 (mod 32)`, and `a₃ ≥ 8` gives `w₁₁ ≡ 15 (mod 32)`, so `c₂ = v₂(w₁₁ + 1) − 1 = 3`; the script also confirms `c₂ = 3` and `c₁ = c₃ = 1` on 432 chains with `m₁ = 2`). Expanding **every** state, grid states included, with both signs of `bA − B`:

| f | level-1 states `u₁` (initial last multiplier `j`) | `u₂` (c = 1) | `u₃` (c₂ = 3) | `u₄ = U₁₆` (c₃ = 1) |
| --- | --- | --- | --- | --- |
| 10999/18432 | 961/2304 (7), 55/288 (8) | 1/8, 1/6, 1/4, 3/8, 1/2 | 1/4, 1/3, 1/2 | empty |
| 22001/36864 | 1943/4608 (7), 113/576 (8) | 1/8, 5/12 | 1/4, 1/2 | empty |
| 22003/36864 | 1957/4608 (7), 115/576 (8) | 1/6, 3/8, 7/12 | 1/4, 1/3, 1/2 | empty |
| 17863/29568 | 613/1232 (9), 611/1848 (10), 55/336 (11) | 1/8, 1/6, 1/4, 3/8, 1/2 | 1/4, 1/3, 1/2 | empty |

(At `c₂ = 3`: `1/8` and `3/8` each give exactly `1/4, 1/2`; `1/6` and `7/12` each give only `1/3`; `1/4`, `1/2`, `5/12` have no child; the remaining `1/4, 1/3, 1/2` lie in Γ at `c₃ = 1`. For 961/2304, 1943/4608, 1957/4608, 613/1232 and 611/1848 the first-level state has no child.) Every admissible chain through these four frequencies would have to pass through these levels, all of which are strictly positive on every genuine chain by the kernel-verified positivity for r ≤ 4, so no later negative residual can rescue any of them. The tree replay is a `Finite certificate`; combined with the kernel-verified positivity inputs it is a `Lean-supported paper proof` of these four exclusions that is independent of the Phase 48 grid obstruction (B3.1). It has no Lean declaration. R-C's replay used no code of mine or of Neon; my rerun uses the Phase 48 `children()` and is therefore a reproduction, not an independent check.

## 4. Scope and limitations

- Appendix A is accepted **as a qualitative finiteness proof** for E⁽ᵏ⁾, 0 ≤ k ≤ 424, with the ten repairs of §2.5; it is not effective and gives no uniform budget.
- The only theorem-grade claims in Part 2 are the three `Paper proof` statements (DEAD₁ bound, Lemma AP, completeness of the candidate set); the lists are finite certificates. The 131-piece check is a finite certificate of an exact computation and is the one place where the argument is assembled from a finite verification of the structural claim "every open piece in the region contains a zone output".
- The brute-force sweeps corroborate (every q ≤ 10000) but do not prove the classification; the 13-smooth sweep covers only a subset of denominators.
- This note was written by one model, cross-checked by two other implementations (the Phase 48 engine and Neon) and then reviewed adversarially by a model from another provider (R-C, verdict Accept with minor fixes, 0 Critical, 0 Major). **Cross-provider AI review is not independent human peer review**; no step of this note has had human peer review. No finite digit statistic is used.
