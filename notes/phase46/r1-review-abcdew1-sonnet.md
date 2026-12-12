# Phase 46 Review R1 · Adversarial audit of Wave I tracks W1-A, W1-BC, W1-DE and W1-W1

Reviewer: `claude-sonnet-5-5` (high effort), read-only. Audited tree: branch `t3/phase46-w1-adversarial-audit`, HEAD `3759991`, clean worktree before and after the review.

**Scope of this review.** This is a cross-provider AI review of the four Sol tracks. **It is not independent human peer review.** It does not change any evidence label, benchmark status or registry entry, and it does not add kernel-verified declarations. Statements below that I checked by my own computation are marked *independently computed*. Statements I read and found consistent, but did not rederive line by line, are listed in section 7.

Audited files (SHA-256 prefixes): `w1-a-digit-recurrence-sol.md` c32b9490…, `w1-bc-stoneham-transfer-sol.md` d3f2b2f3…, `w1-de-log-order-sol.md` 48be4095…, `w1-wildcard-sol.md` 3c85226e…, and the four `scripts/phase46_*_sol.py` verifiers (5d87971d…, 389ea47a…, 9bc8355c…, 3cf14336…).

## 1. Verdicts

| Track | Result | Critical | Moderate | Minor | Verdict |
| --- | --- | ---: | ---: | ---: | --- |
| W1-A, digit recurrence (BC-30, BC-28) | all headline claims reproduced | 0 | 0 | 4 | Accept, with minor label and verifier-coverage notes |
| W1-BC, Stoneham transfer | all headline claims consistent; headline joint law checked numerically | 0 | 0 | 4 | Accept, with minor label, wording and verifier-coverage notes |
| W1-DE, logarithm balance and order lifts | order lifts 2→4 (×53) and 3→4 (×89) reproduced exactly | 0 | 0 | 3 | Accept, with minor verifier notes |
| W1-W1, concentration after multiplication | threshold `b^L − 1`, witness and the four binary order-3 values reproduced; general cap formula tested on 16 further instances | 0 | 0 | 1 | Accept |

No Critical or Moderate finding. I found no false theorem, no wrong constant and no wrong evidence label that overstates a conclusion. Every Minor item is either a labelling or wording refinement, or a place where a finite verifier is weaker than the sentence describing it.

## 2. Verifier runs

All eight runs (four scripts × `python`, `python -O`) exit 0 with byte-identical stdout between the two modes.

| Verifier | `python` | `python -O` | Final line |
| --- | --- | --- | --- |
| `phase46_a_digit_recurrence_sol.py` | exit 0 | exit 0 | `Phase 46 Track A exact finite replay passed` |
| `phase46_bc_stoneham_transfer_sol.py` | exit 0 | exit 0 | `Phase 46 transfer finite certificates verified.` |
| `phase46_de_log_order_sol.py` | exit 0 | exit 0 | `Phase 46 exact replay passed` |
| `phase46_wildcard_sol.py` | exit 0 | exit 0 | `Exact periodic packet and shifted-window certificates: 4` |

- **`-O` safety.** No script contains an `assert` statement; every check goes through a `require(...)` helper that raises. Nothing is stripped under `-O`.
- **Zero runtime floats.** *Independently computed.* I re-executed each script after an AST rewrite that routes every `/` and `**` through a checker that records any float or complex result. Result: 0 float-producing operations and 0 float globals in all four scripts, under both modes. A grep found no float literal, `math.log`, `sqrt`, `numpy` or `sympy`.
- **Non-vacuity.** *Independently computed.* Mutants that change a claimed value (A: dual optimum 1/8 → 1/7; W1: cap 3/4 → 5/6; DE: first hit 53 → 54; BC: reflection identity) all exit 1 under both modes with the expected `require` message.
- **Tautologies.** There are no `require` calls whose condition is constant except the literal inequality checks listed in V-2 and V-3. Two checks are weaker than their descriptions suggest (V-1, V-2). No check compares a quantity with itself.

## 3. Track W1-A: sparse digit recurrence

**Checked and reproduced.**

1. **BC-30 count (Theorem 11).** I rederived the proof structure. The effective coefficient is `A_n = 2n` for even `n` and `−(2n+1)` for odd `n`. The code is `⌊A_n/b^h⌋ mod b^L`. It is constant for `h ≥ ⌈log_b(2M+4)⌉`. CRT counting on the class `n ≡ c (mod 2r)` gives the main term `M H/(r b^L)` with `M = √(2N)`. *Independently computed:* I built `E_b^3` exactly from the Jacobi series for `b = 2` (245,350 digits) and `b = 3` (125,250 digits). For every nonconstant binary word of length 3 and every phase `(r, a)` with `r ≤ 3`, `(count − √(2N) log_b√(2N)/(r b^L))/√N` stayed in `[−0.19, 1.03]` at `N = 243,250` (length-2 words: at most 1.17), with no drift between `N = 2·10^4` and `2.4·10^5`. The extreme words `0^L`, `1^L` behave as stated (linear counts). Gap ratios `gap/√u` stayed bounded on the tested range.
2. **BC-28 count (Theorem 12).** *Independently computed:* I built `E_3` from the pentagonal series and compared 5,420 ternary digits with the GF-03 block string `1200 · (1 0^{2j} 2^{4j} 1 2^{2j+1} 0^{4j+2})_{j≥1}` at positions `a_j = j(6j−1)`. They agree exactly. The six base-9 digits 1, 2, 3, 5, 6, 7 each occurred 15 times at `N = 2710`, against the prediction `½√(N/3) = 15.03`. Digit 4 was absent. The ternary digit 1 occurred 42 times against `2√(N/6) = 42.5`. The parity analysis (odd `j`: pairs 3, 7, 2, 6; even `j`: pairs 1, 5) also reproduces by hand.
3. **LP duals (Theorem 9).** I checked all five dual certificates by hand. Binary pairs: `A^Tα + B^Tβ = (1,0,0,0) ≤ g`, `c = ½ − 3/8 = 1/8` for `00`, and the mirror for `11`. Ternary: bounds 1/12, 1/3, 1/12 with the stated witnesses. Binary addition: `z = a + d − c + (c' − c)` on every feasible edge, so `α = (0,1)`, `β = (1,1,1)` gives `1/5`, and the four-edge witness attains it. All agree with `verify_dual`.
4. **Entropy thresholds (Theorem 10).** The bad-block fraction bound `mδ`, the Fibonacci avoidance counts `F_{m+2}`, the threshold `log_2 φ`, the quaternary threshold `log_4 3` and strictness from `φ² < 3` are correct. The grouping argument for aligned blocks is sound.
5. **Return predicates (Theorem 2, Lemma 4, Lemma 5).** The floor-range trichotomy, the open/closed upper endpoint handling, the directional guard `d_- + b^j e_- ≥ 0`, `b^j e_+ < d_+`, and the endpoint multiplicity bound (valuation `ν_b(t)`, composite `b` included) are correct. The verifier's expected values in `verify_intervals` come from an independent grid enumeration, not from the function under test.

**Minor findings.**

- **A-1 (label).** Theorem 10 is labelled `Paper proof` but its proof uses the cited aligned-block and overlapping characterizations of finite-state dimension (Bourke–Hitchcock–Vinodchandran; Kozachinskiy–Shen). Theorem 11 tags Jacobi as `External input`; Theorem 10 should carry the same tag for consistency with the standing label rule.
- **A-2 (verifier coverage).** `verify_pentagonal_grouping` builds the GF-03 string and groups it; it does not compare the string with the digits of `E_3`. The string is correct (my 5,420-digit comparison), but the script would not detect an error in it. Suggest an exact `E_3` digit comparison for the first few hundred digits.
- **A-3 (verifier coverage).** `verify_cube` tests the local digit identity for `n ≤ 64` and `b ∈ {2, 3, 4, 10}` only. The asymptotic count and gap statements rest on the paper proof, which I found sound; they are not finitely replayed. The note's `Finite certificate` paragraph does not claim otherwise.
- **A-4 (scope wording).** The first display of the note states the count for every `b ≥ 2` and every `r`. My numerics cover `b = 2, 3` and `r ≤ 3`. The proof is uniform, so I raise no objection; this records the extent of the independent check.

## 4. Track W1-BC: Stoneham transfer, joint law and ternary defects

**Checked and reproduced.**

1. **Abstract transfer theorem (Theorem 1).** The exact decomposition `A_w(N) = Σ(H_i + g_i − l_i) + U_w(N)`, `0 ≤ U_w ≤ N − C`, and the two complement cardinalities are correct. I checked the case split `S_i` empty versus nonempty and the clipping at `N`; the cardinalities sum to `N − C` exactly. Lemma 2 (δ-neighbourhood argument) is sound.
2. **Pre-clearing laws (Theorem 10).** The recurrence `A_{k+1} = 1 + c b^{(c−1)c^k} A_k`, unit numerator and the CRT form hold. *Independently computed:* the endpoints `s_k = ⌈log_B d_k⌉` and `a_k = ⌈c^k/p⌉` at the printed levels are `[1522, 3281)` (base 20, `k = 8`), `[1236, 2187)` (base 40, `k = 8`) and `[1921, 3125)` (base 6, `k = 5`). The guard ratio `2 q B^{a_k+L}/d_{k+1}` is bounded correctly because `B^j b^{max(m−pj,0)}` is increasing in `j`.
3. **Coverage constants (Corollary 11).** I rederived `ρ = (cθ−λ)/((c−1)λ)` and `σ = (cθ−λ)/((c−1)θ)` and the three deficits `(3/2)log_20 5`, `(3/2)log_40 5`, `(5/4)log_6 2` (numerically 0.8059 for base 20). The four frequency bounds follow, and `B^{-L} ≤ 1/d(w)` makes the monotone-in-`U/N` step valid.
4. **Simple-normality test (Corollary 12).** The equivalence is correct in both directions: sufficiency by summing the gap deviations over geometric scales, necessity by subtracting the whole-prefix counts at `s_k` and `s_k + j`. Starts in the gap are actual digits for all large `k`.
5. **Joint law (Lemma 15, Theorem 16).** The 3-adic linearization is right: `v_3(20^H − 1) = v_3(40^H − 1) = j + 1` for `H = 2·3^j`, the binomial expansion is linear in `ℓ` modulo `3^{2j+2} ⊇ 3^k`, the surviving condition reduces to `2^i` equal to a unit modulo `3^{k−j−1−v}`, whose order `2·3^{k−j−2−v}` divides `H`. The common cleared window `[(3^k+1)/2, 3θ_40·3^k + O(k))` has length `(3θ_40 − ½)3^k` with `3θ_40 − ½ = 0.0637`. Left-endpoint and right-endpoint coverage give `ρ* = 3θ_40 − ½ = 0.0637` and `σ* = ρ*/(2θ_40) = 0.1695`. *Independently computed:* on the common cleared window at levels `k = 8, 10, 11, 12` (window lengths 401 to 33,831) the 800-cell joint histogram of (base-20 digit, base-40 digit) has χ² = 746, 815, 828, 809 against 799 degrees of freedom, consistent with uniformity.
6. **Pair-defect growth (Theorem 13).** The deduction from the ST-10 separation `‖h 3^n α‖ > 3^{-εn}` is correct: a constant run of length `t` forces `‖h 3^n α‖ ≤ 2·3^{-t}` for `h ∈ {1, 2}`; a defect-free run of either defect type forces a constant run; consecutive defect starts then satisfy `(n_{i+1} − n_i)/n_i → 0`; Cesàro gives `log n_i = o(i)`, so each count divided by `log N` tends to infinity. The stitched-sequence argument (at most boundedly many blocks meet a run of length `δn`; model and true phases differ by `≤ 2·3^{u − r_{k+1}}`) is correct. The finite-`N` criterion `1 − D_N ≥ min(1/30, e⁰, e¹)` is correct: for `N ≥ 3` and `ε < 1/30`, an arc with more than `(1−ε)N` phases contains two consecutive shifts, lies within `3ε/2 < 1/20` of a tripling fixed point, and its pairs fall in `{00, 22}` or `{11}`.
7. **Classical-section claims used as scope data (Proposition 8).** I spot-checked the BBP protected primes (`4n < p < 8n`, `p ≡ 1 mod 4`), the Machin residue `±(16/5 − 4/239) = 3804/1195`, the Apéry determinant, the even-Legendre rates (consistent with the Phase 43 formula `R = |z + s|`), and the slope inequality `ln R − 3 > 0` for `R = 17 + 12√2`.

**Minor findings.**

- **BC-1 (label).** Corollary 12 is tagged `Conditional`, yet it states an equivalence that is proved unconditionally from Theorem 10 and Corollary 11. Only the question whether the gap test holds is open. Suggest labelling the equivalence `Paper proof` and the verification of the estimate `Open`.
- **BC-2 (wording).** The opening paragraph says the joint law holds on "a positive-density set of simultaneous shifts". The common cleared set has lower density `ρ* ≈ 0.064` and upper density `σ* ≈ 0.170`; it has no natural density. "Positive lower density" is the accurate phrase and is what Theorem 16 proves.
- **BC-3 (verifier sensitivity).** The mutant `a = ⌊m/p⌋` in place of `⌈m/p⌉` in `check_gap` still passes, because the loop bound `a` is derived from the same formula. The endpoint values are therefore not independently asserted by the script. They are correct (my recomputation above), but a literal check of the three printed intervals would pin them.
- **BC-4 (verifier coverage).** The 3-adic linearization (`check_joint_completion`) is checked; Lemma 15's joint equidistribution itself is not finitely replayed. My χ² computation above fills this gap for levels up to 12 as a supplementary measurement only, not as evidence for the theorem. Also, `check_transfer` contains literal-only inequality `require`s (`40 < 2**6` and similar). They state hypotheses used in the text and are harmless, but they are constant-folded and test nothing computed.

## 5. Track W1-DE: logarithm balance and order extension

**Checked and reproduced.**

1. **Order lifts (Theorem 9 and the finite certificate).** *Independently computed* with my own order function (cyclic window counts), on length-32 binary words:
   - Destination `1299729784`: exact order 4 (uniform at lengths 1–4, 16 distinct windows of length 5 so not uniform at 5).
   - **×53:** source `2698748123` has exact order 2 (fails uniformity at length 3). `53 × 2698748123 = 143033650519 = 1299729784 + 33·(2³² − 1)`, so `53·src ≡ dest (mod 2³² − 1)`; `gcd(53, 2³² − 1) = 1`.
   - **×89:** source `3778732346` has exact order 3 (fails at length 4). `89 × 3778732346 = 336307178794 = 1299729784 + 78·(2³² − 1)`, so `89·src ≡ dest`; `gcd(89, 2³² − 1) = 1`.
   - The scan over `2 ≤ m ≤ 128` with the inverse multiplier gives, by my independent code, exactly four order-2 sources (m = 53, 77, 97, 106) and exactly one order-3 source (m = 89), and no order-1 hit for the length-8 destination. This matches the note.
   - *Carry-free reading.* The plain integer products above carry (integer parts 33 and 78). The lift is carry-free in the sense the theorem uses: the integer part is discarded because `m·r = t + dest/(2^L − 1)` exactly, so `{m r}` equals the destination template and the sparse perturbation `m H_*` is unaffected. I found no discrepancy with this reading.
2. **Template construction (Theorem 9).** Multiplicities `2 b^{K−k−1}` with the `±1` defect at `0s0, 0s1, 1s0, 1s1` keep all edges positive (needs `K ≥ k + 1`) and both marginals uniform; total length `2 b^K`; the doubled de Bruijn cycle has order exactly `K`. The verifier rebuilds Euler circuits for five `(base, k, K)` triples and checks exact orders on both sides.
3. **Wrap and mean identities (Theorems 1, 3).** The coefficient `1/(2 ln 2 ln K)` follows from the slab sum `Σ log_2 M_i` with `M_i = C^i`. The bounds `1/(n+2) < t_n < 1/(n+1)` and `1/((n+2)(n+3)) < v_n < 1/((n+1)(n+2))` follow by Jensen on a geometric(½) variable. `t_n + v_n = 1/(n+1)` and `M_N = popcount(P) + u_{N+1} − u_1 − Σ t_n` are correct; the verifier's telescoping check uses digits 2 to `N+1`, matching the formula.
4. **Reset coverage (Theorem 5, Proposition 6).** The bracket `2^{m 3^j} + 1` (binary) and `3^{2 m 5^j} + 1` (ternary) has `p`-adic valuation exactly `j + 1` for odd `m` prime to `p` (lifting the exponent), cancelling the pole `1/(m p^{j+1})`. For Proposition 6, the orders of 2 modulo 5, 13, 17 are 4, 12, 8, all dividing 24 and `H − 1 = 1104`; the representatives cover each class mod 24 once, so the root sums vanish for odd `m`; and `max E ≤ 96`, `1 ∈ E`. The window `[p m p^j, ℓ m p^{j+1})` is the correct interval between the second member entering and the next pair.
5. **Seven-conclusion catalog (section 6).** The table has seven rows matching the seven TOML sections; each depth clause (bounded ratio versus ratio tending to one) is justified by monotonicity or interpolation as stated. The binary strict-discrepancy bound `D⁺ ≤ 1 − min(1/4, ½ liminf T_N/N)` is correct (each transition gives two points at circular distance ≥ 1/4; each point lies in at most two pairs).
6. **Representation windows (section 7).** The table values reproduce exactly (J, changes, ones, G columns).

**Minor findings.**

- **DE-1 (verifier).** In `replay_logarithm` the "clipped dyadic slab count" check asserts `Σ_{i=1}^{15}(e·i − 1) = 120e − 15`. That is an algebraic identity in `e`; it does not test the slab bound or the constant `1/(2 log 2 log K)`. It is labelled an illustration in the code comment, so I do not count it as a defect, but it should not be read as evidence for Theorem 1.
- **DE-2 (verifier coverage).** The reset replays test one multiplier for the composite case (`m = 101`, which is odd but not a product of primes above 1105) and seeds below 400 for the offset-one case. The theory needs only `m` odd (resp. coprime to the axis), so the checks are consistent with it, but they sample rather than cover.
- **DE-3 (scope).** The "Finite certificate" for the order lifts is a bounded multiplier scan (`m ≤ 128`) at one destination. The note says so; the existence of other lifts at other lengths is not claimed.

## 6. Track W1-W1: concentration after multiplication

**Checked and reproduced.**

1. **Threshold `b^L − 1` (Theorems 2, 3).** If `d < B`, grid points are spaced `1/d > 1/B`, so every state occupies its own cylinder and `M_σ = d/B` (`σ ≠ 0`) or `(d+1)/B` (`σ = 0`). Hence `d ≥ B − 1` is necessary, and `m ≥ d`. At `m = B − 1` the split zero grid has exactly `B` states in `B` distinct cylinders (`j/(B−1)` lies in cylinder `j`), so `M_0 = 1`. The least positive multiplier is exactly `b^L − 1`. For `m < B − 1` the bound `D⁺ ≤ max(1 − r/2, max_σ M_σ) < 1` (equation (2)) follows from the adjacent-hit argument, whose steps I rechecked (`‖(b−1)y‖ = ‖Ty − y‖ ≤ r/2`, radius `r` around a fixed phase, pigeonhole for more than `⌈N/2⌉` indices).
2. **Witness at the threshold (Theorem 1, Theorem 3).** At `m = B − 1` the witness concatenates repeated necklaces of all length-`L` words with weight `1/B` per state. It is computable (rational LP, effective packets), disjunctive (appended words), `L`-normal with exact order `L` (the length-`(L+1)` words with first digit different from last never occur in the periodic stretches), and `(B−1)x` is within `b^{-K}` of an integer on long stretches, so `mx ∈ K_b`. The limit `D_N(x; b) → 2/B` follows from the two endpoint states carrying `1/B` each.
3. **Binary order-3 caps.** *Independently computed*, by hand and by `scipy.optimize.linprog`: `m = 7 → 1`, `m = 11 → 3/4`, `m = 13 → 7/8`, `m = 17 → 1`.
   - `d = 7`: all eight cylinders have one state each.
   - `d = 11`: one 10-cycle; cylinder multiplicities `(1,1,2,1,1,2,1,1)`; objective `8t + 1/4` maximised at `t = 1/16`, giving `3/4`.
   - `d = 13`: one 12-cycle; maximum multiplicity 2; objective `10t + 1/4` at `t = 1/16`, giving `7/8`.
   - `d = 17`: two 8-cycles; each cylinder holds exactly two nonzero states; weight `1/16` per state gives `1`.
4. **General cap formula (Theorem 3, last paragraphs).** *Independently computed:* I solved the LP for every `(b = 2, L, d)` with `d` an odd prime and 2 a primitive root, beyond the verifier's `d = 11, 13` at `L = 3`: `L = 4` with `d = 19, 29, 37, 53, 59, 61, 67, 83` and `L = 5` with `d = 37, 59, 67, 101, 131`. All 13 match `(d+1)/(B(v+1))` exactly (for example 5/8, 15/16, 19/24, 27/32, 31/32, 17/20, 7/8; 19/32, 15/16, 17/24, 51/64, 33/40). Moduli `d ≡ ±1 mod B` (`d = 23, 31, 41` at `L = 3`) return `1` as claimed.
5. **Verifier content.** The thin-grid check (127 instances, bases 2–5) verifies primal and dual certificates and the circulation completion; the four packets compare a concrete periodic packet's direct rational orbit counts with inequality (1) and with the grid-interior lower bound.

**Minor finding.**

- **W-1 (scope wording).** The note says the finite cap calculations include "radices 2 and 3"; the thin-grid loop also covers radices 4 and 5. This is an understatement only, with no effect on any claim.

## 7. What I did not rederive, and cross-cutting remarks

- **Outline-level review only.** Theorem 3 (variable-moduli completion; I checked the Parseval step `|F_χ(h)|² ≤ Q g` and the divisor-sum estimate), Lemma 15's mean-square and finite-mesh steps, Theorem 9 of W1-BC (signed sparse tail transfer), Theorem 9 of W1-DE (tuple counting for the sparse irrational perturbation), Proposition 8 items 1 and 5–7, and Proposition 10A's Diophantine accumulation. I found nothing wrong in them but did not reproduce every line.
- **External inputs not re-derived.** GF-182 (`K = 3.376664`), Marcovecchio's `μ(ln 2) < 3.57455391`, Zeilberger–Zudilin and Zudilin measures, Bugeaud–Evertse digit-change bounds, Kleinbock–Lindenstrauss–Weiss extremality, Bourke–Hitchcock–Vinodchandran and Kozachinskiy–Shen, Jacobi's identity, Furstenberg density, and the repository's ST-10 Subspace Theorem separation. The notes tag them as external or repository inputs, and Theorem 13 of W1-BC is conditional on ST-10 only in the sense that it assumes ST-10's stated bound.
- **No Lean was audited.** No claim in these four notes is kernel-verified; none is presented as such.
- **Evidence-label summary.** Every result checked here is correctly kept below `Kernel-verified`. The finite replays are described as finite measurements, and no benchmark status is changed. The only label refinements I recommend are A-1 and BC-1.

## 8. Findings index

| ID | Track | Class | Location | Recommended action |
| --- | --- | --- | --- | --- |
| A-1 | W1-A | Minor | Theorem 10 label | Tag the cited finite-state-dimension characterizations `External input` |
| A-2 | W1-A | Minor | `verify_pentagonal_grouping` | Add an exact digit comparison of the GF-03 string with `E_3` |
| A-3 | W1-A | Minor | `verify_cube` | Note that asymptotic counts and gaps are paper-proof only (already implied) |
| A-4 | W1-A | Minor | opening display | None; records extent of independent check |
| BC-1 | W1-BC | Minor | Corollary 12 | Relabel the equivalence `Paper proof`; keep the estimate `Open` |
| BC-2 | W1-BC | Minor | opening paragraph | "positive lower density" instead of "positive-density" |
| BC-3 | W1-BC | Minor | `check_gap` | Assert the three printed gap intervals literally |
| BC-4 | W1-BC | Minor | `check_joint_completion`, `check_transfer` | Replay Lemma 15 equidistribution finitely; drop or annotate literal-only inequalities |
| DE-1 | W1-DE | Minor | `replay_logarithm` slab check | Annotate as algebraic illustration only |
| DE-2 | W1-DE | Minor | `replay_resets` | Sample more multipliers (optional) |
| DE-3 | W1-DE | Minor | finite certificate scope | None; scope already stated |
| W-1 | W1-W1 | Minor | exact checks paragraph | Update radix list to 2–5 |

Cross-provider AI review is not independent human peer review; these verdicts do not replace it.
