# Phase 44 R4 — cross-provider mathematical referee (`R4-Review-DEFGHJ-Sonnet`)

**Scope.** The three completed Wave I deliverables on `8103936`:

| Track | Note | Verifier |
|---|---|---|
| D | `notes/phase44/w1-classical-intrinsic-sol.md` | `scripts/phase44_classical_intrinsic_sol.py` |
| E, F | `notes/phase44/w1-partitions-lambert-sol.md` | `scripts/phase44_partitions_lambert_sol.py` |
| G, H, J | `notes/phase44/w1-general-discovery-sol.md` | `scripts/phase44_general_discovery_sol.py` |

**Evidence-label notice.** This is a cross-provider AI review (Claude Sonnet 5.5 reviewing notes and code written by an OpenAI-pool builder). **Cross-provider AI review is not independent human peer review.** Nothing here changes a registry status, a benchmark status or any permanent classification. I edited none of the reviewed notes or scripts. Every spot-check script I wrote lived outside the repository and was deleted before this commit.

## Verdicts

| Track | Verdict | Critical | Moderate | Minor |
|---|---|---|---|---|
| **D** `W1-D-ClassicalIntrinsic-Sol` | **Sound with repairs** | 0 | 0 own (shares X1) | 5 |
| **E, F** `W1-EF-PartitionsLambert-Sol` | **Sound with repairs** | 0 | 0 own (shares X1, X2) | 5 |
| **G, H, J** `W1-GHJ-GeneralDiscovery-Sol` | **Sound with repairs** | 0 | 1 own (X2) plus shared X1 | 3 |

I found **no mathematical error** in any claim I could re-derive or re-compute. The repairs are to evidence labelling (X1) and to the accuracy of the verifier's "zero-float" claim (X2). No benchmark classification is touched by any of the three notes, and I agree with that scoping.

## 1. What I executed

| Check | Result |
|---|---|
| `python -B scripts/phase44_classical_intrinsic_sol.py` (Windows, CPython 3.13.13) | exit 0, 5 s |
| `python -B scripts/phase44_partitions_lambert_sol.py` | exit 0, 0.7 s |
| `python -B scripts/phase44_general_discovery_sol.py` | exit 0, **6 min 57 s** (almost all of it the degree-256 partition) |
| AST scan of all three scripts: float/complex constants, `ast.Div`, `float`/`math`/`random` names | none in any script. Imports are `Fraction`, `comb`, `factorial`, `gcd`, `isqrt`, `lcm`, `Counter`, `cache`, `product`, `prod`, `Path`, `sys`, `ast`. |
| Runtime float audit: every `**` result wrapped in a type check (a negative integer exponent is the only way these scripts could produce a float) | classical: `**` is banned by its own audit, nothing to check. partitions: 11,249 results, **0 floats**. general: 11,997,442 results, **7,380 floats, all from one site** (`phase44_general_discovery_sol.py:190`, finding X2). |
| Independent recomputation of the finite data each note quotes | see §2 to §4. Every quoted number matched. |
| `git status --short` / `git diff --check` before writing this file | clean / exit 0 |
| Linux (`hail`) run | **not done.** These are plain Python replays and were run on Windows only. No Lean or LaTeX was built, and none of the three commits touches Lean. |

All spot checks were written from the notes' statements, not from the verifiers' code, except where I say otherwise.

## 2. Track D — classical intrinsic approximation

### Independent checks

* **Odd-denominator Taylor recurrence (D2).** I implemented `C_j`, `L_m` and the shift update separately and compared them with the direct sum `Σ 2^{j-r-v₂(r)} L_m/d_r mod L_m` at **every** shift `2 ≤ j ≤ 2049`, including all dyadic seams (`m' = m` or `m+1` always held). Equality at every shift. The h = 1, 2, 3 enclosures contained a separately computed `{2^j ln 2}` (200 guard bits) at every shift. Certified counts were **1044 / 1047 / 1048 of 1049** actual transitions, so the quoted 1,044 of 1,049 is reproduced exactly.
* **Enclosure algebra.** I re-derived `E_h`, `W_h`, the Fubini numbers `M_s` and the closed-interval claim by hand.
* **Missed-transition bound.** I re-derived the images `1/4, 3/4 → 1/2 → 0` and the `⌊(log₂N)/4⌋` separation. The `O_h(N/log N)` bound holds for every `h ≥ 1`, since `2^t δ = N^{1/4 − h/2} → 0`.
* **Charging argument.** `[5/16,11/16]` passes at the same shift. The other late transitions land in `[3/8,5/8]` at the next shift. Each certificate takes at most two charges. This proves "at least half the transitions", infinitude, and bounded gaps once a finite irrationality exponent is granted.
* **`D⁺(ln 2;2) < 1 ⇔ liminf t_N > 0`.** I re-derived both directions. The upper bound `1 − min(1/4, liminf t_N/2)` is correct because `y` and `2y` are at distance `‖y‖ ≥ 1/4`. In the converse, the complementary *interval* `[2^{-g}, 1−2^{-g})` carries the discrepancy `1 − 2^{1−g}`. A single interval around 0 would give only about 1/2, so it matters that the argument uses the complement. The h = 1 inequality at line 156 is exactly the enclosure test (`C/L + E − W ≥ z+¼`, `C/L + E < z+¾`).
* **Legendre congruences (D1, D4).** With sympy I verified `R_{p+r} ≡ (2s^p − 1) R_r (mod p)` for `p = 3, 5, 7` and all `r < p`. I verified `v_p(den S_p) = 1` and `p S_p ≡ 2d/(u+w)` for `(u,w) = (1,2), (2,3)` and `p ∈ {5,…,13}`. For BC-24 I verified `A_n ≡ ∓3` (by `p mod 6`), `v_p = 1` and `p S_n ≡ −2/A_n` for `p ∈ {5,7,11,13}`. For `X(c,m)` with `(c,m) ∈ {(2,1),(3,2),(−4,−2),(−9,−3)}` I verified `p S_n ≡ m c^{−(p+1)/2}`, `v_p = 1`, for `p ∈ {5,7,11,13}`. The combined residues `16/15`, `20/9` and `−10/3` follow from these, and `(p+1)/2` even for `p ≡ 7 (8)` gives the `−10/3`.
* **Protected-prime window (D1).** I re-derived every inequality: `2^d ≡ −1` is impossible at `p ≡ 7 (8)` because `⟨2⟩` has odd order, the reflected distance is at least `1/q`, `4qε2^v ≤ 1` gives `1/(2q)`, `2^L ≥ 2q` excludes complements, and `2^{v−a} ≤ q` gives distinctness. The window length `min(log₂q, P−a−log₂q−2)` and the constants **0.27** and **0.136** are consistent with the slopes. For ln 2, `P/log₂q → 2·2.543/(2.543+1.443) = 1.276`. For BC-24, `3.800/3.343 = 1.137`. These are the 1.27 and 1.136 of GF-284.
* **Pre-clearing arc (D3).** The CRT identity `phase = (U mod B)/B + 2^j V/L` is correct, and the candidate count `B(W_h + 2^{j+1}ε) + 2` follows. The arc is a property of ln 2 itself, so it does not contradict BA-127 (translated targets) or BA-136 (common translation). I agree with the scope statement at line 88.
* **D6 recurrences.** Padé `D_n, E_n`: the recurrence `U_n = (4n−2)U_{n−1} + t²U_{n−2}`, the determinant `2(−1)^{n−1}t^{2n−1}` (n ≤ 11) and integrality of all coefficients (n < 20) hold. `D_n(1), E_n(1)` are odd for all `n < 40`, and `D₂(1) = 7`, `71 | E₃₂(1)`. The integral identity holds numerically to 30 digits for `n ∈ {1,2,3,6,9}` and three values of `t`. Cahen: the `gcd(A_n,d_n) = f_{n−2} gcd(A_{n−2},d_{n−2})` recurrence holds for `n ≤ 7`. Pell `D = 2, 5`: the norm identities hold, `b_n` is odd for odd `n`, `7 | b_{6r}`, and `v₂(b_n) = v₂(n)`. The Apéry exponents `ln R_2 = 2.41 > 2` and `ln R_3 = 3.52 > 3` are right.
* **Single-test equivalence for other targets (D6, lines 151).** I re-derived the transfer: error `a_n/B_n + 2^{−g_n}`, 1-Lipschitz observable, monotone sums.

### Findings

**D-m1 (Minor) — dimensionally loose margin statement** (`w1-classical-intrinsic-sol.md:17`). "Each rational phase is at least `1/(2(2^r−1))` from the binary boundaries" is not what makes the perturbation bound work. With `m = ⌈Cr⌉`, the true statement is that each phase is at least `2^{−m}/(2^r−1)` from every multiple of `2^{−m}`, because `2^{t+m} − k(2^r−1)` is a nonzero integer. The stated perturbation `ε < 2^{−m}/(4(2^r−1))` is then fine.
*Fix:* replace the clause by "each rational phase `2^t/(2^r−1)` is at distance at least `2^{−m}/(2^r−1)` from every multiple of `2^{−m}`, since `2^{t+m} ≢ 0 (mod 2^r−1)`".

**D-m2 (Minor) — the constants 0.27 and 0.136 are asserted, not derived** (line 47). They are correct (my recomputation above), but a referee cannot see where they come from.
*Fix (one sentence):* "For ln 2, `P_n ≈ 2n log₂(3+2√2)`, `log₂q_n ≈ n(log₂(3+2√2)+log₂e)`, so `(P_n−a_n−log₂q_n)/log₂q_n → 0.2757`; for BC-24 the same with `2+√3` at index `2n` gives `0.1368`."

**D-m3 (Minor) — `W_post` is used without definition** (line 133, "both `e` and `1/e` have `W_post/log₂q_n → 2`"). It is `P_n − a_n` in GF-284; with no binary clearing that is `P_n`.
*Fix:* "(here `W_post = P_n − a_n`, as in GF-284)".

**D-m4 (Minor) — the finite irrationality exponent behind "bounded multiplicative gaps" is not cited as a published theorem** (lines 3, 80). Line 80 does mark it **External input**, but only as "the existing Legendre estimates". The summary at line 3 states the property with no qualifier.
*Fix:* add to line 3 "(bounded gaps use the finite irrationality exponent of ln 2, **External input**)", and cite a published bound on `μ(ln 2)` at line 80.

**D-m5 (Minor) — D5's analytic core is not re-derived in the note** (lines 104–110). I checked the internal arithmetic: `C₁ = N^{c₁A+o(1)}` with `c₁ < 1/(8A)`, the bottom parameter `4(ε₀/4)^{2^{m_*}} ≥ N^{−1/4}` for `m_*` as defined, and the loss `O(ε₀N) + O(S₁(log N)²)`. All consistent. The three hypotheses of GF-285 B1.1(2) are asserted to hold ("These verify all three hypotheses"), not listed with their verification. I did not re-derive PNT, Selberg, Dickman–de Bruijn or the GF-285 packing lemma (see §6).
*Fix:* add three short sentences, one per hypothesis, each naming the displayed estimate that discharges it.

## 3. Track E, F — partitions and Lambert laws

### 3.1 High-priority check: the elementary sixth-power bank (E1) and the global deadline (E2)

I reconstructed **every** step independently. No gap found. No Breuillard–Varjú, Dobrowolski or PNT enters; the only prime-counting input is the Chebyshev-type argument at line 24. In order:

1. **`ϑ(n) ≤ 4n`** (primes in `(⌈n/2⌉,n]` divide `C(2n,n)`, then induction): correct, and in fact weaker than the true `ϑ(n) < 1.4n`.
2. **`ψ(x) ≥ 2n log 2 − log(2n+1)`** for `n = ⌊x/2⌋`: correct, since Kummer gives `v_p C(2n,n) ≤ ⌊log_p 2n⌋`, and each prime power `≤ 2n` is counted once.
3. **For `x ≥ 2^20`:** `ψ(x) > x/2` (`0.693(x−1) − ln(x+1) > x/2` holds with room), and `ψ(x) − ϑ(x) ≤ (log₂x) ϑ(√x) ≤ 4√x log₂x < x/4` (81,920 against 262,144 at `2^20`, and the ratio only improves). So `ϑ(x) > x/4`.
4. **Prime count:** `ϑ(X) − ϑ(X/32) ≥ X/4 − X/8`, so `π(X) − π(X/32) ≥ X/(8 log X)`. Each of `C` colours has at least `X/(16 C log X)` primes because `X ≥ 16 C log X` (implied by `X ≥ 512bC`). The arrays `{kj}` are disjoint since `k > r ≥ j` makes `k` the largest prime factor (`X > 32r`).
5. **Fourier step:** a missed target gives a nontrivial character with `Π|cos(πy_m/p)| ≥ 1/(p−1)`. With `cos(πθ) ≤ e^{−2θ²}` for `|θ| ≤ ½` this gives `Σ(y_m/p)² ≤ ½ ln(p−1) < b/2`. ✓
6. **Half the primes have small energy.** Averaging `Σ_j (j y_{kj}/p)² ≤ r²b/2` over at least `X/(16C log X)` primes gives mean `≤ 8Cr²b log X/X`. Markov at twice the mean needs `X ≥ 128·1024²·a·b³C³r²·log X`, which is exactly the displayed hypothesis, since `l = bitlen(X) ≥ ln X`.
7. **Signs:** `P(|Σεz| ≥ δ) ≤ 2exp(−δ²/(2Σz²)) ≤ 2e^{−4a}`. The union over `r+1` shifts is at most `2(r+1)e^{−4a} < ½` by the choice `2^a > 8(r+1)`. More than `2^r > p` good sign vectors force a collision modulo `p`.
8. **Trimmed extrapolate:** the half-difference has `c₀ = ±1`, `Σc_jθ^j ≡ 0`, `θ = B^k`. Then `Z_k = −c₀Σ_{j≥1}c_j j y_{kj}` is a nonzero integer with `|Z_k| < pδ` and `kZ_k ≡ t (mod p)`, using `j y_{kj} ≡ (t/k)θ^j`.
9. **Counting:** at most `2Xδ+1` integers in the class `t (mod p)` have `|N| < Xpδ`. Each has at most `2.78b/log X ≤ 4b/log X` prime divisors above `X/32`, using `|N| < p²` and `log(X/32) ≥ ½ log X`. With `X ≥ 512bC` one has `2Xδ+1 ≤ 4Xδ`, so the total is `≤ X/(64C log X)`, against at least `X/(32C log X)` good primes. Contradiction. ✓
10. **Size.** I solved the hypotheses numerically. With `C = 1` the first bit length with `rX < 2^{b−1}` is `b = 75` (`X ≈ 2^{68}`). With the global colouring `C = 2+bitlen(r)` it is `b = 86` (`X ≈ 2^{79}`). For `b ≥ 86` the hypotheses hold forever, `X ≍ b⁵(log b)⁵`, `rX = O(b⁶(log b)⁵)`, and the width is `O((log p)⁶(log log p)^5)` for the colored bank, `O((log p)⁶(log log p)²)` for `C = 1`. Both match the note. The verifier's `width_condition` (`phase44_partitions_lambert_sol.py:52`) mirrors the hypotheses and is conservative (it uses `2^{b−1} ≤ p`).

**E2 colouring and disjointness.** Re-derived: `F ≤ 2X_i`, banks at distinct `(p,e)` are disjoint by largest odd prime and its valuation, and equal helper indices across stages force equal `k`, hence equal colour, hence a stage gap of at least `C`. The least `v` satisfies `v' ≥ v + C` when `R ≥ 2`, and `j = j'2^{v'−v} ≥ 2^C > 4r` is impossible for `j ≤ r`. The exceptional primes use `p−1` dyadic lifts, whose scaled units have all subset sums by Cauchy–Davenport. The descent never creates a larger odd pole: `k, j < p`. The deadline `2X_i · rX ≈ N(log N)⁶(log log N)⁵` follows.

### 3.2 Other items checked

* **Variable-overlap lower bound (E3).** Records `u_i`, `m_i = M_{u_i} = M_{u_{i+1}−1}`: `u_{i+1}/u_i ≤ (A+o(1))(ℓℓ u_i)^β`, each record on `[N/(log N)^{1−ε}, N]` belongs to a distinct still-open group, giving the displayed `liminf ≥ 1`. The derivation is correct given the fixed-support lower bound `M_N ≥ (1−o(1))Nℓ(N)` (see E-m3).
* **Simultaneous even-atom depth drops (E4).** I verified the 2-adic lift directly for `s = 4` (`D = 11`, offsets `0, 1, 3`): for every `h = 1,…,11` exactly **one** odd class modulo `2^{h+1}` has `v₂(1 + xH(x)) = h`, and the class is stable under `x → x + 2^{h+1}`. The valuations `v₂(E − d_i) = d_i`, the parity argument (`s` even gives an odd number of odd unit terms), the bound `log₂W = h + 8s log₂h + O_s(1)`, and the index bound `E/h^{2−o(1)}` (`A_h = h⁸` against the width exponent `6`) are all right. The finite 17-atom group sums to a rational with denominator exactly `2^{2058}` and no odd part.
* **Cap-two counterexample (E5).** Exact fractions: for `(a,b) ∈ {(1,1),(3,1),(1,3),(4,2),(2,4),(5,5)}` the carries lie in `{0,1}`, the mean carry is `(b+1)/n` and the completed one-frequency is `(a+1)/n`. `(3,1)` and `(1,3)` have identical support profiles `(2,1,…,1)` and popcounts `(n−1,1)` and opposite biases (`2/3`, `1/3`). The popcount-insufficiency claim is **correct**.
* **Telescope (E5).** `d_j = A_j + c_j − 2c_{j−1}` and the displayed digit-sum identity follow from `2Y_{j−1} = A_j + Y_j`.
* **Weighted boundary flux (F1, F2).** I re-derived `A_j = U_j + F_j − F_{j−1}` and `c_j = ⌊T_j(U) + ½(T_j(F) − F_j)⌋`, and tested both families numerically. For `E*(2)`: `c_j = 1 + ⌊(T_j(F) − F_j)/2⌋` matched the directly computed carry at every `j < 400` (0 mismatches, `max F_j = 3`, bound `bitlen(2j+2)` respected). For `E(4)`: the `b_j + T_j(V) + ½(T_j(F) − F_j)` expression matched at every `j < 300` (0 mismatches). The truncation bracket (`(L+2S)2^{−w}`, with a harmless factor of 2 of slack) is valid.
* **Octal displacement (F3, F4).** I recomputed `B(24) = 22179326745768945738513143616000` and `B*(25) = 4∏_{i≤24}p_i = 4611135927891036849506204294663512140` independently; both match the note. The spread lower bound `4k(L+3) − (3L+2)` is right. The "top triple" bound `8k` is right because the three top sources of the Phase 43 packet share one true column (`−4·8^L` three times). The density `3T/(4k)` is the density `T/(4k)` of `4 | m` in *binary* columns `3T`, so `7·3/(4k(L+4))` and `7/60 < 0.118194622` at `k = 3`, `L ≥ 11` are right.
* **Fourier test (F5).** The Fejér-mean expansion of `1_{[1/2,1)}` is correct (checked the sine series and the `1−t/(H+1)` weights). The equivalences are consistent with the inherited seam bound.
* **Entropy criterion (F6).** The slice inequality (nonnegative translated slices, `Σ‖μ_c‖² ≤ ‖Σμ_c‖²`), `J(D) ≤ 4H·J(R)` (from `e ≤ 2^{−w−1}` and `J ≥ 2^{−w}`), the entropy bound via subadditivity/Jensen, and the Pinsker constant are all correct. The "fair Bernoulli at `o(w)` collision deficit" equivalence follows.

### Findings

**E-m1 (Minor) — the implicit constant in the global deadline is "effective" but astronomically large** (`w1-partitions-lambert-sol.md:53`). Ordinary primes need bit length at least 86, so every prime below `2^{85}` is exceptional. Disjointness of the exceptional lifts requires `R > 2^{p−1}` for each of them, hence `R > 2^{2^{85}}`. The statement `O(N(log N)⁶(log log N)⁵)` is true as an asymptotic statement, and the note correctly says the analytic Phase 43 deadline remains sharper. A reader should not mistake it for a numerically competitive bound.
*Fix:* append to line 53: "The implied constant is effective but exceeds `2^{2^{85}}`, because every prime below `2^{85}` is exceptional; the statement is qualitative, and its merit is that it uses no analytic input."

**E-m2 (Minor) — the E4 finite certificate shows a completed group only at drop `h = 1`** (line 89). The 17-atom group has reduced denominator `2^{2058}`, input depth 2059, so `h = 1`. The CRT seeds at larger valuations are *isolated seeds* that still have an odd pole. I confirmed the large-`h` lift by direct 2-adic computation (above), so the paper statement stands; the scope of the replay should be stated.
*Fix:* "The replay exhibits a completed group at `h = 1` and checks the seed congruences at larger `h`; it does not complete a group with `h > 1`."

**E-m3 (Minor) — the Phase 43 lower bound is used under a "Paper proof" label** (line 73). "Use the fixed-support universal lower bound `M_N ≥ (1−o(1))Nℓ(N)`" is an inherited input. It is cited, but not labelled.
*Fix:* label the sentence **External input** (Phase 43, GF-245 and BA-138) and keep the derivation of the `liminf` statement as **Paper proof** conditional on it.

**E-m4 (Minor) — the source audit of this verifier is weaker than the "exact" claim needs** (`phase44_partitions_lambert_sol.py:13–28`). It forbids float constants and `BinOp` with `Div`, but not `x /= 2` (an `AugAssign`), not `** −1`, and not float-returning calls from the allowed imports. The runtime check I ran found none, so the claim is true for the current file, but the audit would not catch a regression.
*Fix:* adopt the classical script's grammar (`phase44_classical_intrinsic_sol.py:9–25` plus its self-testing controls), or add `ast.Div` anywhere in the tree, `ast.Pow` with a negative or non-constant exponent, and a runtime assertion.

**E-m5 (Minor) — the notes are not yet registered or linked.** `grep` finds the three notes only in `notes/phase44/assignment-manifest.toml`. AGENTS.md asks for registry entries and `portal.py build/check` for major results. This is a coordinator step, not a defect of the notes.

## 4. Track G, H, J — general discovery

### Independent checks

* **Stoneham degree-4 descents (J).** I re-implemented the row automaton from the note's description (live states `(d,n)`, transition `(d−i, 2(n−i)+c)` with weight `C(d,i)2^{d−i}`, constants `(−1)^{e}`). It gave **109,562 rows for `p = 616318177` and 147,977 for `p = 164511353`**, both primes, **0 rows with zero value modulo `p`**. The sizes match the note exactly.
* **Mass recursion against the definition.** My recursion for `M_d(t)` equals the brute-force 2-adic definition (`Σ 2^{Σv_i}` over tuples with `Σ2^{−v_i} ≤ t`, truncated, mod `2^{K+1}`) for `d = 1,…,4` at nine dyadic cuts each.
* **Descent congruence.** `M_{ep^r}(t) ≡ 2^{ej} M_e(y) (mod p)`, `y = 2^j t/p^r`, held on all 384 tested cuts for `(p,e,r) ∈ {(3,1,1),(5,1,1),(3,2,1),(3,1,2),(7,1,1),(5,2,1)}`, using exact recursion on the left and the truncation-after-`e`-th-one rule on the right. The truncation rule, the orbit/fixed-point argument and Fermat at `2^{p^r} ≡ 2` are all correct. The "structural limit" at degree 2 (`M₂ = 0` on `[3/2,2)`) is also right.
* **Degree 256.** The lower bound `v ≥ s+2−2^{s+1−v}` and the Kraft bound `(s+2)a − 2^{s+1}(n+1)` are correct (I proved the one-line inequality for `v ≤ s`, `v = s,s+1`, `v ≥ s+2`). The verifier's leaf test (`loss < min(variation, precision)`), row pruning and coverage assertion (`cut == 2`) are sound. The minimum loss 1801 agrees with the Phase 17 closed form `v₂(256!) + G(256) = 255 + 1546`, which is an independent cross-check. I did not re-run the 582-cell partition independently. It is the one finite certificate I accepted from the verifier's own run, backed by the checks above.
* **6t counterexample.** `Q = 2^{3t}+1`: the `6t` residues are distinct, and `Σ min(r,Q−r) = 2(2^{3t}−1)` was verified for `t ≤ 14` (the verifier does `t ≤ 21`).
* **Reciprocal Fermat discrepancy.** I generated the digits of `R = Σ_{j≥1} 1/(2^{2^j}−1)` by big-integer series (2²¹ bits) and confirmed the recursion `W_{j+1} = W_j ‖ (W_j+1)` for the first 262,144 digits. Without using the note's histogram code I computed the cyclic window range `A_{J,L}`: `A_{17,17} = 0.2117996` and `A_{22,22} = 0.2118062973`, against the claimed `0.2118066833…`. The difference `3.9×10⁻⁷` is well inside `ε_{22,22} = (L+J+1)/2^J = 1.07×10⁻⁵`. I re-derived `ε_{J,L}` from `Σ_{j≥J}(L+j)c^{−j−1}` and the closed form (5) for general `c`. The verifier's enclosure (`J = L = 100`, outward rounding at `10^{−24}`) is therefore consistent with an independent evaluation at `10^{−7}`, and its arithmetic is exact. The claimed 24-digit bracket is rigorous *given* the GF-297/GF-298 edit bound `t_j ≤ j`.
* **Gould discrepancy.** From the recursion `μ_e = ½μ_{e−1} + (1/(4·3^{e−1}))Σ_{3∤r}δ_{r/3^e}`, tiled by `m`, with the atom at 0 placed at `0⁺`, I computed the range of `F(x)−x` in exact fractions for `e = 0,…,3` and `m ∈ {1,5,7,11}`. It equals `1/(2^e m)` in all 16 cases. The binary zero-frequency `f₀ = ½ + 1/(2^{e+1}m)` also matches. As a sanity check of the inherited law itself: the empirical law of `H_G(n) mod 3^e` has mass `1/2, 1/4, 1/8` at 0 exactly and the mass at non-multiples of 3 drifts towards `1/(4·3^{e−1})` very slowly (at `N = 2^{26}`, `e = 2` the extremes are 0.0794 and 0.0873 against 0.0833). That is consistent with the power-saving rate GF-293 gives, not a proof of it.
* **Single-clock Kempner.** `ord₁₆₃(3) = 162`, `ord₄₈₇(3) = 486`, `3^{162} ≡ 10596 (mod 163²)`, `3^{486} ≡ 86687 (mod 487²)`. The orbit `(c^n mod p−1, H_{n−1} mod p)` has exactly **55 states with no zero head** for both `(p,c) = (163,2)` and `(487,8)`. `κ = 4` and `5`. The unit-count identity `#{v ≡ r (2), p∤v, v/d < i/B} = i(p−1)/B` held for `B ∈ {81}` (`p = 163`), `B ∈ {3, 243}` (`p = 487`), both parities, all `i`. `gcd(5,486) = 1` gives order **5 in radix 3 and 1 in radix 243**, for all `a ≥ 1`.
* **Theta local drift and core.** Formula (2) held in all 36 cases `(p,a)`, `p < 60`, `a ≤ 3`, `p^a < 3000`, using the minimal period (odd-order primes and `3^a` for `a ≥ 2` give full retention). The decreasing-prime core formula (3) matched iterated `d → gcd(d, drift)` in **38 of 38** random factor sets (`3 ≤ p ≤ 47`, exponents ≤ 2). The `164365 = 5·71·463` table gives the quoted counts `1334385 / 1333665`, `B = 1333665` is odd, and below the target `Po/8 = 1334025`.
* **Euler obstruction.** I re-derived the mixture statement (units below `i/B` equal `i·φ(p^j)/B` when `B | p−1`, so the unit part is exactly uniform on all `B` words, zero rows add only extreme words, interior mass `(1−m)/B`). The obstruction at every prime power with `b` primitive and `b^k | p−1` follows (binary: `p ≡ 1 (4)`, e.g. every power of 5 or 13).
* **Mixed-degree and Stern/Gould items.** The cubic example gives the minimal polynomial `486X³ − 648X² + 288X − 43` (re-expanded by hand). The race probability `(A/B)^{1/r}/2` is right. The Stern identity `H_w(Ln+r) = C·H(n) + (B_L+A_r)s(n) + B_r s(n+1)` and the Gould block identity `H_w(Ln+r) = C_L H_G(n) + C_r g(n)` held on random integer weights for `L ∈ {2,4,8}` (Stern) and `L = 8` (Gould). The signed polygonal series gives exactly the claimed constant-word frequencies. For the substitution `0 → 0011`, `1 → 0101` the pair law `(1,3,3,1)/8` is right, the minimum legal-word frequencies are `1/2, 1/8, 1/32, 1/32` and stay at `1/32` for `ℓ = 5…8`, above the `1/(32ℓ)` used for `b ≥ 4`.
* **Cap-M mixed-radix rate (§5.3).** I re-derived the dyadic-block second-moment argument and the Borel–Cantelli step (`E max² ≤ (j+1)·O((j+1)2^j)` and the `2^{j(1/2+ε)}` threshold); the rate `N^{−1/2+ε}` follows from the stated correlation bound. That bound itself rests on Li's Fourier decay (External input).

### Findings

**X2 / G-M1 (Moderate) — the verifier is described as "zero-float" and is not.** `w1-general-discovery-sol.md:304` links "Zero-float verifier". At run time `phase44_general_discovery_sol.py:190` evaluates `(-1) ** n` for negative `n` (`range(1 − L, L + 1)`), which Python defines as a **float** (`-1.0`). My instrumented run shows 7,380 float values from that one genexpr and from nowhere else, in 11,997,442 `**` results. The product is with an integer `< d ≤ 125`, so the sum is exact and the assertion `pentagonal % d == 0` is not affected. The *result* is therefore unharmed, but the claim is false as stated, and `audit_source` (lines 11–18) cannot see this class of error (it forbids `ast.Div`, non-int constants and the names `float/complex/eval/exec`, but not `**` with a negative or non-constant exponent).
*Drop-in fix* (`n & 1` is correct for negative `n` in Python):
```python
# lines 188 and 190: replace (-1) ** n by an integer sign
triangular = sum((1 - 2*(n & 1)) * (2*n + 1) * term(n*(n + 1)//2) for n in range(L))
pentagonal = sum((1 - 2*(n & 1)) * term(n*(3*n - 1)//2) for n in range(1 - L, L + 1))
```
and strengthen `audit_source` so that this class of error is rejected, for example
```python
if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
    # allow only a non-negative integer literal exponent; route every other power through
    # one helper that asserts exponent >= 0 (as `power()` does in the classical script)
    assert isinstance(node.right, ast.Constant) and type(node.right.value) is int and node.right.value >= 0
```
The simplest robust rule is the classical script's: ban `ast.Pow` outright and use a single checked `power(base, exponent)` helper.

**G-m1 (Minor) — one script runs for seven minutes with no switch.** Almost all of the 6 m 57 s is the degree-256 partition. Phase 17 exposed `--degree-128` for this reason.
*Fix:* put `dyadic_partition(256, 2050)` behind `--degree-256` (default on in CI, off in a quick local mode), and state the time in the note.

**G-m2 (Minor) — Lean scope of the Stoneham conclusions is under-specified** (lines 12, 252). "Lean-supported paper proof" is correct only for the *generic* retention transfer (`rational_sum_normal_of_retention`, which takes the hypothesis `RetainsDenominator`). The step from `M_d(t) ≠ 0` for all `t ∈ [1,2)` to that hypothesis is the Phase 16 paper proof, and the nonvanishing itself is a Python **Finite certificate**. No Lean file was added or changed for degree 256 or the `4p^r` families.
*Fix:* split the paragraph into three labelled sentences: **Lean-supported paper proof** (generic transfer, citing the theorem name), **Paper proof** (Phase 16 reduction and the descent congruence), **Finite certificate** (the two orbits and the 582-cell partition).

**G-m3 (Minor) — sharpness remark can be misread** (line 270, "the working precision is sharp"). The loss 2049 at `2129/2048` is `< 2050`, so the *nonvanishing* certificate does not need more precision; "sharp" means precision 2049 would have failed, not that anything more is proved.
*Fix:* "so working precision 2050 is the least that certifies this partition".

## 5. Cross-cutting findings

**X1 (Moderate) — composite and missing evidence labels, against the strict vocabulary of AGENTS.md.** The seven labels are `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. Combined headings that hide the dependency:

| Location | Heading as written | What is actually load-bearing |
|---|---|---|
| `w1-classical-intrinsic-sol.md:104` | Paper proof with External input | GF-285 B1.1, PNT, Selberg, Dickman–de Bruijn |
| `…classical-intrinsic-sol.md:135` | Paper proof with External input | Apéry recurrence and PNT bounds of Phase 43 |
| `w1-partitions-lambert-sol.md:73` | Paper proof (no label on the input) | Phase 43 lower bound `M_N ≥ (1−o(1))Nℓ(N)` |
| `…partitions-lambert-sol.md:163` | Paper proof using the inherited signed seam and mark bounds | Phase 42/43 seam and alias bounds |
| `…partitions-lambert-sol.md:187` | Paper proof with the inherited GF-294 tail input | GF-294 exponential carry tail |
| `w1-general-discovery-sol.md:12, 252` | Lean-supported paper proof with finite certificates | see G-m2 |

The mathematics in each is fine; the labels are what a downstream registry reader will copy.
*Fix:* write each block as a short sequence of single-label paragraphs, e.g. "**External input.** GF-285 B1.1(2), PNT, Selberg sieve and Dickman–de Bruijn, used exactly as stated there. **Paper proof.** Given those inputs, …".

## 6. Limits of this review

* I audited the notes' own deductions and recomputed their finite data. I did **not** re-derive the inherited inputs they rely on: GF-283/284/285 (Legendre estimates, PNT, Selberg packing, Dickman–de Bruijn), GF-289/290 (race integrals, Euler zero rows), GF-293/294/295/297/298, the Phase 16/17 retention transfer, Besicovitch's radical independence, Matomäki–Radziwiłł, Li's Fourier decay, the finite irrationality exponent of ln 2. D5 (hybrid heads) was checked for internal consistency of exponents only.
* The inherited Gould law `μ_e` was checked against the data only qualitatively (slow convergence, §4); the discrepancy formula was checked *given* `μ_e`.
* The degree-256 partition was accepted from the verifier's run, with the independent loss cross-check `1801 = v₂(256!) + G(256)`, the independent lemma proof, and independent degree-4 and recursion tests.
* Windows CPython 3.13.13 only. No Linux run on `hail`, no Lean, no LaTeX.
* Cross-provider AI review is not independent human peer review.
