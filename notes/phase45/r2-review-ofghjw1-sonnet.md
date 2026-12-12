# Phase 45 Review R2: Adversarial Cross-Provider Audit of Wave I Tracks O1, F/G, H/J and W1 (`R2-OFGHJW1-Sonnet`)

- **Reviewer:** `claude-sonnet-5-5` (high effort), reviewing work produced under the Sol provider.
- **Repository state reviewed:** branch `t3/phase45-r2-review-ofghjw1-…`, HEAD `c40d004`. The audited files were last touched at `2ee336a` (O1), `bf484bc` (F/G), `1e8f7a7` (H/J) and `b6b7b86` (W1).
- **Epistemic disclaimer:** **Cross-provider AI review is not independent human peer review.** This review changes no benchmark status, registry entry, theorem-index entry or Lean status. None of the eight audited files was modified.

| Audited deliverable | Lines | `git hash-object` (prefix) |
|---|---:|---|
| [w1-o1-open-problems-sol.md](w1-o1-open-problems-sol.md) | 208 | `b98920e76c` |
| [phase45_o1_open_problems_sol.py](../../scripts/phase45_o1_open_problems_sol.py) | 423 | `8eba54e288` |
| [w1-fg-partitions-lambert-sol.md](w1-fg-partitions-lambert-sol.md) | 214 | `6956ff5b8e` |
| [phase45_fg_partitions_lambert_sol.py](../../scripts/phase45_fg_partitions_lambert_sol.py) | 670 | `ba6fc9b353` |
| [w1-hj-phases-chains-sol.md](w1-hj-phases-chains-sol.md) | 228 | `472b4d797e` |
| [phase45_hj_phases_chains_sol.py](../../scripts/phase45_hj_phases_chains_sol.py) | 630 | `64df7a1cf8` |
| [w1-wildcard-sol.md](w1-wildcard-sol.md) | 147 | `8439a2ca33` |
| [phase45_wildcard_sol.py](../../scripts/phase45_wildcard_sol.py) | 306 | `27e933facb` |

---

## 0. Verdicts

| Track | Verdict | Critical | Moderate | Minor |
|---|---|---:|---:|---:|
| `W1-O1` Stoneham and Erdős problems | **Sound with repairs** | 0 | 0 | 3 |
| `W1-FG` Partitions and Lambert laws | **Sound with repairs** | 0 | 1 | 3 |
| `W1-HJ` Polynomial phases and divisibility chains | **Sound with repairs** | 0 | 1 | 3 |
| `W1-W1` Markov and Bernoulli digit laws | **Sound** | 0 | 0 | 3 |
| **Overall** | **Sound with repairs** | **0** | **2** | **12** |

**Summary.** I found no Critical defect. Every theorem I rebuilt from the page survived, with the verification depth recorded per item in §§2–5. The two Moderate findings are claim-accuracy and verification-gap issues, not detected errors:

- **M-1** (F/G): the lead sentence pairs the single-colour bank width with a deadline that uses the colour-allocated bank. It also omits the effective constant `R = 2^(2^255)`.
- **M-2** (H/J): the infinite-`r` retention argument of Theorem 5.3 is replayed only at `r = 1` and its compactness step is compressed.

All four verifiers exit 0 with zero runtime floats. The headline items you asked about each have a direct answer in §6.

---

## 1. Replay and numeric hygiene

| Check | Result |
|---|---|
| `python scripts/phase45_o1_open_problems_sol.py` | exit 0, 1.2 s. Final line `Phase 45 exact finite verification passed.` |
| `python scripts/phase45_fg_partitions_lambert_sol.py` | exit 0, 14.3 s. Final line `Phase 45 F/G exact replay passed.` |
| `python scripts/phase45_hj_phases_chains_sol.py` | exit 0, 4.9 s. Three completion lines. |
| `python scripts/phase45_wildcard_sol.py` | exit 0, 0.7 s. Final line `Phase 45 wildcard finite checks passed.` |
| Static scan (all four) | No float or complex literals. No `float`, `complex`, `eval` or `exec` names other than the HJ and F/G audit guards themselves. No `math.log`, `sqrt` or `pi`. |
| Runtime float instrumentation | I rewrote the AST of each script so every `/` and `**` (including `/=`) goes through an asserting wrapper. The wrapper requires a `Fraction` operand for `/`, a `Fraction` result, and no float or complex result from `**`. All four scripts ran to completion, so **zero runtime floats**. |
| AST guards | F/G and H/J carry their own guards. O1 has no `/` at all. W1 has ten `/` operations, all on `Fraction` operands (instrumentation confirms). W1 lacks a guard, which is cosmetic (m-12). |
| Tautologies | O1 has two near-tautologies (m-3 below). I read H/J, W1 and O1 in full, and F/G lines 44–295, 485–520 and 640–670. **No tautology found in those.** F/G lines 296–484 and 520–640 (flux, signed brackets, collision checks) were executed but not line-audited. |

Local execution is acceptable here because the scripts are standard-library Python only and touch no Lean or LaTeX. I ran them on the Windows host (Python 3.13.13), not on Hail.

---

## 2. Track W1-O1 (Stoneham `α₂,₃` and Erdős #68, #264, #406)

### 2.1 Ternary carry formula and prescribed-start Weyl criterion

- **Lemma 1.1.** `A_{k+1} = 1 + 3·2^{2m_k}·A_k`, `A_k ≡ 1 (mod 8)` and `(mod 3)`, and the tail enclosure `d_{k+1}^{-1} < α − P_k < d_{k+1}^{-1}/(1 − η_k)` all re-derived and correct.
- **Theorem 1.2.** I checked the encoded-word formula against the actual constant (high-precision `α`) for every `n ∈ [m_k, 3m_k)`, `k = 1, 2, 3`, `L = 1, 2, 3`: **228 cases, 0 mismatches.** The sharp no-carry condition `q_kδ < 8 − r` is correct. The class `R ≡ r (mod 8)`, `r ∈ {1, 3}`, holds because `A_k ≡ 1 (mod 8)` and powers of 3 lie in `{1, 3} (mod 8)`. The transition at `n = 2m·log₃2 + k + 1 − L + O(1)` lies strictly inside `[m, 3m)`.
- **Lemma 1.3.** The 2-adic valuation of `3^h − 1` and the order `2^{m−2}` mod `2^m` for `m ≥ 3` are correct (checked for `m ≤ 15`). The ±2 complete-cycle count is correct.
- **Theorem 1.4.** The equivalence is sound. The perturbation `3^n(α − P_k)` grows geometrically but its block sum is bounded (`3^{t_{k+1}} < 3d_{k+1}`), so the Lipschitz replacement costs `O_h(1)` per block. Block lengths grow geometrically, so `o(m_k)` per block sums to `o(N)`.
- **Corollary 1.5.** I re-derived both directions through weak limits of empirical measures:
  - Invariance under `×3` gives point masses at the fixed points `0` and `1/2` only.
  - An excess near 1 forces concentration at some point, and a deficit near 1 forces concentration at the circle point 0 (because the complement of `[a,b)` in `[0,1)` wraps through 0).
  - A first harmonic of modulus 1 identifies exactly the point masses.
  - Taken together this is a valid reduction, and the note states honestly that it is an equivalent reformulation of the open problem, not progress on it.

### 2.2 Strict upper discrepancy of `α₃,₅` in base 6 (Theorems 2.2 and 2.4)

- **Theorem 2.2.** The window arithmetic `ρ = (gθ − λ)/((g−1)λ)`, `σ = (gθ − λ)/((g−1)θ)`, `λ ≥ θ` (valuation-weighted average), disjointness `z_k ≤ a_{k+1}` even at `λ = θ`, and the base-6 example (`2^8 > 6^3`) all check. The noncoprime example `b = 6, c = g = 2, B = 6` gives `ρ = σ = 1`, matching a direct reading of the expansion (zeros everywhere except `O(k)` digits per dyadic gap). Numerically, the zero-digit frequency of `α₂,₃` in base 6 stays in `[0.238, 0.357]` for `N ∈ [300, 3000]`. That is consistent with the lower bounds `ρ = 0.0803` and `σ = 0.2075`, but it is not a test of them.
- **Theorem 2.4, proof reconstruction.** The proof structure is right:
  - The unit orbit modulo `u^k` has `⟨B⟩ ⊇ ker(mod d)` by the lifting-the-exponent argument.
  - The off-diagonal frequencies `h(B^i − B^j)` are fixed and nonzero.
  - The cycle sum vanishes exactly for large `k`.
  - The mean-square bound `1/H` and Cauchy–Schwarz handle windows shorter than a period.
  - `P ≤ Q = u^k ≤ g^k` because `u | c ≤ g`.
  - The split `D_N ≤ (non-window fraction) + o(1)` is correct.
- **Is the `α₃,₅` bound new?**
  - Bailey–Borwein Theorem 2 requires `p, q, r ≥ 1` in `B = b^p c^q r`, hence `c | B`. I read the published statement. Base 6 for `(b, c) = (3, 5)` is outside it, and Theorem 3 inherits the same hypothesis.
  - Their Example 1 reports only a finite experiment for `α₂,₃` in base 3 (83,736 digits).
  - `docs/benchmarks/open-problems.toml` records that no repository result classifies a base other than `b` and `bc`.
  - The statement is therefore new relative to the repository and, as far as I can verify, to Bailey–Borwein.
  - **Caveat.** I did not exhaust the literature (m-1). The bound `D⁺ ≤ 1 − ρ = 0.4836` is weak: measured `D_N` for `N ≤ 8000` lies between 0.009 and 0.094, so it is a valid but non-sharp qualitative bound.

### 2.3 Erdős #68, #264, #406

- **#68, Theorem 3.2.** I verified the corridor bound `0 < T_N − E_N ≤ 2/(q_N((N+1)² − 1))`, the recurrence `a_{N+1} = {(N+1)a_N + 1/d_{N+1}}`, and the digit formula `1 + ⌊(N+1)a_N + 1/d_{N+1}⌋ + C_{N+1} − (N+1)C_N` against the actual constant. There were **0 mismatches for `2 ≤ N ≤ 35`**, with a 60-term high-precision `S`, and the digit stayed in `{0, …, N}`. The corridor never held for `N ≤ 35`, as expected for an irrational value. Rationality is equivalent to eventual corridor membership and is correctly stated. Corollary 3.3 (two corridor hits with `(q_M/q_N)W_N + W_M < 1` force `Z_N/q_N = Z_M/q_M`) is correct, and the Stirling step for `limsup N_{j+1}/N_j < 2` is correct. Barrier 3.4 and the failure of `d_n^{1/2^n} → ∞` are correct.
- **#264.** The #264 → #68 deduction (`b₁ = 1`, `b_n = −1` for `n ≥ 2`, adding `1/2`) is correct. Theorem 4.1 (`|q_n² V_n + b_n| ≤ 2C²/q_n + 2C/((n+1)² − 1)`, separation `≥ 2/(9q_n²)`) is correct. Corollary 4.2 (dimension zero) is correct. Theorem 4.3 (Liouville for sparse disagreements, and `n_j = 2^{2^j}`) is correct.
- **Kovač–Tao delineation.** I read arXiv:2406.17593v4 directly. Theorem 2.4 (`a_{n+1}/a_n² → 0` gives not Type 2), Theorem 2.5 and Corollary 2.6 (Type 3 fails for `2^n` and precisely exponential growth), Theorem 2.7 (Type 3 sequences asymptotic to `n!`), and Remark 6.3 (positivity of `b_n` may replace nonzero, and zeros are allowed for almost every sequence) all match the note. For `n!` the quantity `a_n² Σ_{k>n} a_k^{-2}` tends to 0, so Theorem 2.5 does not apply, as the note says.
- **#406.**
  - Lemma 5.1 checked for `k ≤ 8`: exactly `2^{k−1}` survivors mod `P_k = 2·3^{k−1}`, and `2^{P_k} ≡ 1 + 3^k (mod 3^{k+1})`.
  - Theorem 5.2: no triple `n, n + 2·3^s, n + 4·3^s` survives depth `s + 2`, for `s = 0..4`.
  - **Independent finite check:** an independent depth-11 sieve (898 candidates) followed by a full ternary digit test, for `n ≤ 100000`, returns exactly `{0, 2, 8}`. This matches Certificate 5.3.
  - Citations: Han Yu (arXiv:2611.35742, 2026-11-26) is a counting bound with power saving, "answers a question of Lagarias". Dimitrov–Howe: arXiv:2105.06440 states "all powers of 2 that can be written as the sum of at most twenty-five distinct powers of 3". Both match the note, which does not overclaim finiteness.

### 2.4 Accepted versus rejected implications (§6)

- **Inventory:** the scan counts 526 `[[result]]` records across `docs/registry/*.toml`; I counted 526.
- **Accepted 1–5:**
  - ST-10 → aperiodicity and complexity lower bound: correct.
  - GF-101 → computable relative selection: consistent with the registry statement.
  - GF-342 chain → subfamily of #257: I re-derived the proof (the integer prefix `(B_k − 1)ΣB_j^{-1}`, the tail `≤ 2/(B_k + 1)`, and the denominator argument), and it is correct.
  - `E(2^t)` as the `t`-multiples instance, and `#69 = Σ_p 1/(2^p − 1) = Σ ω(n)2^{-n}`: Tao–Teräväinen arXiv:2512.01739v2 Theorem 1.3 states exactly this irrationality. The note correctly gives GF-69 no credit (GF-69 is about `E*(4)`, a different statement).
  - Campaign IV additions: scoped correctly.
- **Rejected 1–6:** all six rejections are logically sound. In particular, superlinear complexity does not imply base-3 normality (the all-binary-words ternary word is the counterexample), and GF-101 cannot witness `√2` because `√2` lies in the starting field.

---

## 3. Track W1-FG (partitions, factorial series, Lambert laws)

### 3.1 Elementary bank width and deadline (Lemma 1, Theorems 2–3, Barrier 4)

I re-derived, with no discrepancy found:

- **Lemma 1.**
  - The collision bound `16·17^16 < 2^8·15^16` and the count `< 2^{n/2}`.
  - `b + n/2 ≤ n − 1` when `n = 2b + 3`.
  - The trimmed relation and `kZ_k ≡ t (mod p)`.
- **Theorem 2.**
  - The Fourier-inversion step (`cos πx ≤ e^{−2x²}`, `Σ(y_m/p)² ≤ b/2`).
  - The averaged energy inequality `8Cbr² log X / X ≤ δ²/8192`, which is exactly the `2^36 b³C³r²l` hypothesis.
  - The divisor-count step `(2Xδ + 1)(4b/log X) ≤ X/(64C log X)`, equivalent to `X ≥ 512bC`.
  - The prime count `ϑ(X) − ϑ(X/32) > X/8`.
  - Disjointness via `k > r`.
  - The explicit `X = 2^50 b^5 C^3 bitlen(b)` against all five size conditions.
- **Theorem 3.**
  - The helper bound `2T_i·rX = T_i·6·2^50 b^6 C^3 s ≤ T_i·2^59 b^6 s^4`. This uses `r ≤ 3b` and `C ≤ 4s`, with `s = bitlen(b)` and `b = bitlen(p) ≤ bitlen(T_i)`, and `6·64·2^50 < 2^59`.
  - Label disjointness across stages via the `2^v` shift: `R = 2^P` means a gap of `≥ C` stages raises `v` by `≥ C·P`, and `j_earlier ≤ r < 2^C`.
  - The exceptional-prime bank (`p − 1` unit entries `2^jF` fill `F_p`, because adding a unit to a nonempty proper subset of `F_p` strictly enlarges it).
  - `T_i ≤ RN`.

**No hidden logarithm was found.** The `(log log)^4` exponent is accounted for: it is `C³·s` with `C = Θ(log b)`. The bank constants are explicit and consistent between note and verifier.

**Two accuracy issues** (see M-1):

1. The lead sentence's bank bound `O((log p)^6 log log p)` is the `C = 1` single-colour bank, whereas Theorem 3's partition uses `C = 2 + bitlen(r) = Θ(log log p)` colours. The effective cofactor in the deadline is `Θ((log p)^6 (log log p)^4)`.
2. The explicit statement `M_N ≤ RN·max{R, 2^59 B_N^6 s_N^4}` with `R = 2^(2^255)` means the second term exceeds `R` only for `N` beyond a tower-scale threshold. For every smaller `N` the displayed bound is `R²N`. The `O(N(log N)^6 (log log N)^4)` reading is correct but asymptotic, with an astronomical effective constant. The predecessor GF-323 records `R > 2^(2^85)`, so this note's threshold is worse by design.

The note also says that the inherited analytic GF-287 deadline `O(N L^4 l^14/w^9)` remains the best. The new elementary deadline therefore has a worse log exponent (6 versus 4). The novelty is only the `(log log)` power reduction from 5 to 4 within the elementary family (GF-323 had `(log log N)^5`).

### 3.2 Factorial reciprocals: Theorem 5, Theorem 6, Corollary 6.1, Barrier 7

- **Theorem 5 (transcendence is airtight, via Liouville).**
  - The recurrence `A_{n+1} = 1 + A_nΣ_{i≤n} b^{i t_n}` and the carry-isolation bound `e_n + 1 ≤ t_{n−1}` are correct.
  - The tail `≤ 4b^{−t_{n+1}}` against denominators `b^{t_n} − 1` has `t_{n+1}/t_n = n + 1 → ∞`, so the sum is Liouville.
  - The binary frequency `f₁ = 1/6 + Σ (1 − v₂(A_n+1))/(n+1)!` is correct, since popcount changes by `1 − v₂(A_n+1)`. The congruence `A_n ≡ n − 2 (mod 64)` and the exceptional-index bound `1/(n(n+1))` hold.
  - I recomputed the cyclic frequency through `n = 11` (≈ 0.173812). It lies inside `(173/1000, 175/1000)`.
- **Theorem 6.**
  - The tail `N!·Σ_{n>N} 1/d_n ≤ 2/N < 1` and absorption give irrationality (a rational `a/q` with `q | N!` would force a nonzero integer into `(0, 1)`).
  - The explicit upper-density-one set `I` is correct: `D_i | N!` for `N ≥ L_i ≥ D_i`; every digit equals 1 on `(L_i, a_{i+1})`; and the covered fraction is `≥ 1 − (i+2)^{-2}`.
- **Corollary 6.1 (transcendence, via Cantor-style diagonalization against all integer polynomials).**
  - `Δ_{n+1} ≤ Δ_n/9` isolates the first differing sign.
  - The mean-value test `|P(Q)| > (2/(N·N!))·Σ j|a_j|2^{j−1}` is a valid avoidance certificate on `[0, 2]`.
  - Termination holds because a continuum of continuations contains a non-root, and rational prefixes converge to it.
  - The construction is effective and correct. It is a diagonal existence result for one computable sign sequence, not a statement about any natural shift pattern.
- **Barrier 7.** The relevant facts are correct: `5 | d_n` only for `n = 3`; Wilson gives `p | (p−2)! − 1` for `p ≥ 5`; and `N! − 1 ∤ N!` for `N ≥ 3`.

### 3.3 Lambert and flux (Lemma 8, Barriers 9, 12, 14, Theorems 10, 11, 13)

- **Theorem 10** (see m-4 for the constant). I recomputed the rational arc sweep. `s = (O − ρ + Δ)/11 = 0.0236889912261542`. The minimum gap is attained at `ℓ ≈ 2^{-5}` with exclusion `4s`, giving `1 − gap = 0.8739940350953833…`. The note's stated constant `0.873994035095498` is a valid (looser) upper bound.
- **Barrier 9.** The period arithmetic `a = W + 2`, `b = 13a + 12` gives carries `(14a + 14)/(16a + 16) = 7/8` and `(2a + 2)/(16a + 16) = 1/8`. This is correct.
- **Theorem 11.** The barycenter identity `Σ_{j<N} d_{j+1} = Σ z_j + z₀ − z_N` is correct (`d_{j+1} = 2z_j − z_{j+1}`).
- **Barrier 12.** Reflection preserves Fourier moduli and real parts, so it gives no sign certificate. The one-means `1/3` and `2/3` of the orbits of `1/7` and `6/7` are correct.
- **Theorem 13.** The recurrences `W(2m) = W(m)` and `W(2m+1) = 1 + min(W(m), W(m+1))` are the standard signed-binary weight recurrences. The packet count `L + 4 → L + 3` is correct.
- **Barrier 14, Lemma 8.** These are inherited and replayed. I did not re-derive Barrier 14's Vandermonde/Haar argument beyond checking its structure.

---

## 4. Track W1-HJ (phases, chains, Fermat, Stoneham retention)

### 4.1 Binary quadratic phases (Theorem 1.3)

- **Excess formula.** I computed `P(0000)` for `(Q(n), Q(n+1))` uniform on the torus by grid integration (6000² cells) at nine values of `τ = {4α}`.
  - The measured value of `P(0000) − 1/16` equals `f(τ)/4` to six digits, where `f` is the stated piecewise quadratic.
  - So "excess after multiplication by four" means `4·(P − 1/16) = f(τ)`. This is correct but should be stated (m-8).
  - Continuity at `1/3` and `2/3` holds (`−1/36`), and periodicity `f(0) = f(1) = 1/12` holds.
- **Roots.**
  - `1/12 − τ² = 0` has the root `1/√12 ≈ 0.2887`, which lies in `[0, 1/3]`.
  - `2τ² − 2τ + 5/12` has roots `(2 ± √(2/3))/4 = 0.2959, 0.7041`, both outside `[1/3, 2/3]`.
  - `−τ² + 2τ − 11/12` has the root `1 − 1/√12 ≈ 0.7113` in `[2/3, 1]`.
  - **There are exactly two exceptional `τ` (`1/√12`, `1 − 1/√12`).** Both are irrational, as they must be, since an irrational `α` forces `{4α}` irrational. Hence nothing else can occur.
- **Triples fair.** All four triples of `{0, 1, 2, 3}` give mass `1/8` per word (grid check at several `τ`).
- **Exactly order 4, not 5, at both exceptional values.**
  - The marginal at offsets `(0, 1, 3, 4)`: measured `4·(P − 1/16) = 3τ² − 2τ + 1/4` at `τ = 0.2, 0.2887, 0.4` (values `−0.0300, −0.07735, −0.0700`).
  - At `τ = 1/√12`: `3τ² = 1/4`, so the value is `1/2 − 2τ = −0.0774 ≠ 0`, so the length-5 law is non-uniform.
  - Negation `α → −α` maps `τ → 1 − τ` and permutes digits, giving failure at the other root.
  - Order is therefore exactly 4 at both, and exactly 3 elsewhere.
- **Table.** The quadratic and cubic rows are consistent with the binomial criterion "order `d` iff no interior `C(d, i)` is divisible by `b`" (e.g. `d = 3, b = 3` gives 4; `d = 4`, `b = 5, 7` give 4). Entries marked `+` are lower bounds, as labelled.

### 4.2 Divisibility chains (Theorems 3.1, 3.2, Corollary 4.1)

- **Theorem 3.1.**
  - The layer expansion `x = P(0)/(b−1) + Σ c_j/(b^{a_j} − 1)` is correct (since `{j : a_j | n} = {1, …, ν(n)}`).
  - The mean cost `ε_K = (b−1)^{-1} Σ_{j>K} |c_j|/a_j` is correct: averaging `b^{−r}/(1 − b^{−a_j})` over `r ∈ {1, …, a_j}` gives exactly `1/(a_j(b−1))`.
  - The odometer is ergodic.
  - The atom argument is valid: an atom's mass is nondecreasing along its forward orbit, so the orbit is finite and periodic, and ergodicity forces mass 1, contradicting full support.
  - The mesh argument for full support is correct: `P(k₀) mod b^L` forms a `b^{−L/deg P}`-net.
  - The limit lies in `(0, 1)`.
  - So the arbitrary strict-chain discrepancy convergence theorem is **correct as stated**.
- **Theorem 3.2 / Corollary 4.1, 27-digit certificate.**
  - Verified: the digits of `R = Σ_{j≥1} 1/(2^{2^j} − 1)` agree with the level-`K` block for `K = 8, 11, 13` (actual big-integer expansion).
  - Independently recomputed `D(L, K) = A_{K,L}`:

    | `L` | `K` | `D` |
    |---:|---:|---|
    | 100 | 109 | `0.2118066833570292695324977539 80` |
    | 120 | 109 | `0.2118066833570292695324977539 81` |
    | 140 | 109 | `0.2118066833570292695324977539 81` |

  - The enclosure `(0.211806683357029269532497753, …755)` is correct, with margin `≈ 3.5·10⁻³¹ + 2^{−119}`.
  - The error bound is conservative: `|A_{70,80} − A_{80,80}| = 5.7·10⁻²²` against `η_{70,80} = 1.3·10⁻¹⁹`.
  - The tail `η_{K,L} ≤ (K + L + 1)/2^K` re-derives exactly from `Σ_{j≥K} (j + L)/2^{j+1}`. The single-collection argument for interval differences is valid.
- **Sude priority.** The release `v1.0.0` (2026-09-08) and pinned commit `334679ab…` exist. The Lean package contains the stated identifiers (`J_mod`, `floor_lambert`, `exact_word`, `polynomial_theorem`, `fermat_theorem`, `Rigidity.lean`). It contains no limiting-frequency or discrepancy theorem, only replication-based positive lower frequency (`frequent_of_replication`) and nonnormality. The note's priority comparison is accurate and appropriately hedged. I read the Lean source but did not build it.

### 4.3 Dyadic Stoneham retention degrees (Theorem 5.3)

- `ord₂(1103) = ord₂(2089) = 29` (`2^29 − 1 = 233·1103·2089`) and `ord₂(178481) = 23` (`2^23 − 1 = 47·178481`). The condition (5.1) is exhaustively checked by the verifier over the subgroup.
- The `M₃` formulas (`−8 + 48(1 − C)`, `32 − 24B + 48B²(1 − C)`) are verified at 128 cuts.
- **Gap:** the verifier tests the key congruence `M_{ep^r}(t) ≡ M_e(t/p^r) (mod p)` only at `r = 1` (for `(e, p) = (2, 3), (3, 31)`).
  - I replayed it independently, calling the verifier's `stoneham_mass`, at nine cuts each for `(e, p, r)` in `{(2,3,1), (2,3,2), (3,3,1), (3,3,2), (3,5,1), (2,5,2), (3,7,1), (2,3,3), (4,3,2)}`.
  - There were **no mismatches**, including `r = 2` and `r = 3`.
  - This supports the proof but is not a proof (M-2).

### 4.4 Theta, Euler, Kempner, Stern/Gould

I confirmed the arithmetic inputs:

- `2^35 − 1 = 31·71·127·122921`, with orders `(5, 35, 7, 35)`.
- Exactly 14 non-peeling cores (the 16 divisors minus `m = 1` and `m = 127`).
- Replay excess range `[−262, −10]`.
- Stern `7/30` and Gould `1/2` from the two-sided mass formula.
- `K_{3,8}/974` first-digit count 23 against 27.

I did not re-derive Theorems 2.1–2.3, Corollary 2.4 or Theorem 5.1–5.2 beyond executing the verifier. They depend on inherited GF-29, GF-277, GF-293, GF-332, GF-333 and GF-336 (m-9).

---

## 5. Track W1-W1 (Markov digit laws, Bernoulli extremizer)

### 5.1 Finite cycle condition and rational discrepancy (Theorem 1)

- The two conditions (every cycle has multiplier product `≥ 1`; no cycle of probability-one edges) give `κ = min simple-path product`, `τ = κ/b`, and the endpoint rules `max F_s(x) − tx = R_s`, `min = L_s` for `t ≤ τ`. These re-derive correctly.
- The finiteness of reachable `(state, slope)` pairs is correct: a cycle with product exactly 1 returns to the same slope, so no new pairs arise.
- The cycle value `c/(1 − P)` has `P < 1` by condition 2.
- The verifier's `graph_floor` (Bellman–Ford with fixed-point assertion) verifies condition 1, and its deterministic-cycle scan verifies condition 2.
- `extremum` solves the Bellman equation by policy iteration, which is an optimizer rather than a certificate checker, but it is sound here. The four-state subcritical example gives `κ = 2/3`, extrema `−1/7` at `1/7` and `7/104` at `5/8`, and `D = 153/728`. All of these agree with direct CDF evaluation.

### 5.2 Exact normality order `k ≥ 2` in every integer radix

- **Construction.** Uniform rows except the states `a·0^{k−1}`, which emit `σ(a)` (swap of 0 and 1). `π` is uniform and stationary (the incoming probabilities into `v·a` sum to 1 by the permutation property). Every positive probability is `≥ 1/b`. The only deterministic edges are forced into non-deterministic states for `k ≥ 2`. Condition 2 holds.
- **Order exactly `k`.** `0^{k+1}` has frequency 0 because `0^k` forces a 1.
- **Disjunctive real.**
  - The mixed Eulerian construction is correct. Balance follows from left and right consistency, strong connectivity from appending the target digits, and stage growth makes seam errors negligible.
  - Every word occurs, so the real is irrational and its expansion canonical.
- **Formula (4)** `D∞ = b^{−k}(1 − 2/b² + (b − 1 + r_{b−1})/b)` gives `15/56` (`b = 2, k = 2`) and `55/324` (`b = 3, k = 2`).
  - The verifier confirms it for `(2, 2..6), (3, 2), (3, 3), (4, 2)`.
  - I confirmed it with the verifier's own solver for `(5, 2), (6, 2), (7, 2), (4, 3), (3, 4), (2, 8)`: **6 further cases, all equal.**
  - The general-`(b, k)` proof that both extrema occur in deterministic rows is a sketch (m-10).

### 5.3 Irrational maximizer for binary Bernoulli `p > 1/2` (Theorem 2)

- The branch identities `F(y/2) = pF(y)` and `F((1 + y)/2) = p + qF(y)` give successor slopes `t/(2p)` and `t/(2q)`.
- The threshold `T = 4pq` is the tie (`s/(4pq)` after a two-digit pair).
- Midpoint exclusion via `H(1/2 − 2^{−n−1})` is correct, because `2q < 1`.
- **Irrationality (airtight).**
  - `2p = a/m` and `2q = (2m − a)/m` are both in lowest terms with the same `m > 1`.
  - Tie at any step would force `(2p)^{i+1}(2q)^{j+1} = 1`, impossible by coprimality of numerators with `m`, so every digit decision is strict and the maximizer is unique.
  - The digit recursion is a rotation of an interval of length `A + B` by `B`, with irrational angle by the same coprimality argument.
  - A non-eventually-periodic expansion gives an irrational `x*`.
  - `H ≥ 0` follows by iterating `H(y/2) = pH(y) + (p − 1/2)y` and `H((1 + y)/2) = qH(y) + (p − 1/2)(1 − y)`.
  - The range is `H(x*)`, so no interval with both endpoints rational attains `D∞`.
- **Numerics.**
  - A dyadic grid of depth 24 gives the maximum of `F(x) − x`: `0.23912179` (`p = 2/3`), `0.36887993` (`p = 3/4`), `0.44823064` (`p = 4/5`).
  - The note's 12-digit enclosures `0.239121806351…`, `0.368879948079…`, `0.448230668414…` exceed the grid values by `≈ 1.3·10⁻⁸`, `1.7·10⁻⁸`, `2·10⁻⁸`, within the `2^{−24} ≈ 6·10⁻⁸` grid error.
  - For `p = 4/5`, `(2p)²(2q) = 1.024` explains the near-periodic digits (`x* ≈ 0.2857`, close to but not equal to `2/7`).
  - The enclosure (5) `max(F(ℓ) − ℓ, F(r) − r) ≤ D∞ ≤ F(r) − ℓ` has width `≤ 2^{−m}` as stated.
- **Attribution.** Kawamura is cited for the Lebesgue singular function. The note makes no priority claim.

---

## 6. Specific questions from the task

| Question | Answer |
|---|---|
| O1: exact ternary carry formula? | Correct (228/228 against the actual constant; sharp no-carry condition `q_kδ < 8 − r` verified). |
| O1: prescribed-start Weyl criterion equivalent? | Yes. A valid reformulation; it does not resolve O4. |
| O1: strict upper discrepancy of `α₃,₅` in base 6 new? | Valid and new relative to Bailey–Borwein Theorems 2–3 (hypothesis `c | B`) and the repository, but weak (0.4836) and not literature-exhaustively checked (m-1). |
| O1: #68 factorial carry criterion; #264 Kovač–Tao delineation; #406 finite check; accepted/rejected? | All correct, with 0 mismatches for the digit formula to `N = 35`, direct read of Kovač–Tao §§2, 5, 6, and an independent `{0, 2, 8}` check to 100000. |
| FG: bank `O((log p)^6 log log p)` and deadline `O(N (log N)^6 (log log N)^4)` hidden factors or constants? | Mathematically correct and no hidden logarithm; the bank figure is the `C = 1` bank while the deadline uses colours, and the effective constant is `R = 2^(2^255)` (M-1). |
| FG: shifts in `{−1, +1}` transcendental? | Yes. Corollary 6.1 is an effective polynomial diagonalization (airtight); Theorem 5 is Liouville (airtight); Theorem 6 irrationality is airtight. |
| FG: `D⁺(E(4)) ≤ 0.873994035095498`? | Valid; the improvement is below `10⁻¹²` and visible only against a rounded predecessor (m-4). |
| HJ: two order-4 binary quadratic phases, order 4 not 5, all others exhausted? | Yes. Roots are exactly `τ = 1/√12` and `1 − 1/√12`; length-5 fails by the `(0, 1, 3, 4)` marginal; everything else is order 3. |
| HJ: general chain discrepancy convergence theorem? | Correct as stated. |
| HJ: 27-digit `D⁻ = D⁺` Fermat certificate, Sude priority? | Reproduced to `10⁻³¹`; Sude comparison accurate (pinned commit and identifiers exist; no limiting-law theorem there). |
| HJ: three infinite families of retention degrees? | Supported; the unbounded-`r` step is a compressed paper argument (M-2). |
| W1: finite cycle condition, rational discrepancy? | Correct. |
| W1: disjunctive numbers of every exact order `k ≥ 2`, every radix? | Correct; classical existence of such orders is older (m-11), and novelty is computability, disjunctivity and the rational `D`. |
| W1: irrational maximizer for `p > 1/2`? | Correct; coprime-denominator argument is airtight. |
| Verifiers: zero floats, zero tautologies, exit 0? | Exit 0 ×4; zero runtime floats (instrumented); two O1 near-tautologies (m-3); none elsewhere in the code I read (F/G scope stated in §1). |

---

## 7. Findings

### Critical

None.

### Moderate

**M-1 (F/G, lead and Theorem 3): headline pairs the `C = 1` bank width with the coloured-allocation deadline, and hides the effective constant.**
The first paragraph and the F1 text say the "elementary twisted bank now has maximum cofactor `O((log p)^6 log log p)`" and that "its disjoint allocation yields … deadline `O(N (log N)^6 (log log N)^4)`". The first holds only at `C = 1`. Theorem 3 needs `C = 2 + bitlen(r) = Θ(log log p)` colours, so its helper width is `Θ((log p)^6 (log log p)^4)`, which is the exponent the deadline carries. The proof is right. The sentence structure invites a registry entry to copy two inconsistent exponents.
The bound `M_N ≤ RN·max{R, 2^59 B_N^6 s_N^4}` with `R = 2^(2^255)` equals `R²N` until `B_N` exceeds a tower-scale threshold (`2^59 B^6 s^4 > R`). The O-form is asymptotic with an astronomical threshold. The note also says the inherited analytic GF-287 deadline (log exponent 4) remains best, so the improvement is only the `log log` power (5 → 4) inside the elementary family, with a worse constant than GF-323 (`R > 2^(2^85)`).
*Repair:* state the colour count next to the bank width, state `R` and the effective threshold in the lead, and say explicitly that this does not beat GF-287.

**M-2 (H/J, Theorem 5.3): infinite-`r` retention rests on a compressed paper argument with an `r = 1` replay only.**
The three families `3·1103^r`, `3·2089^r`, `3·178481^r` depend on (i) the cyclic-orbit congruence `M_{3p^r}(t) ≡ 2^{3j}M₃(2^j t/p^r) (mod p)`, (ii) a compactness argument for uniform dyadic loss ("a digitwise subsequential limit with zero mass"), and (iii) the Phase 16 prefix and cyclic descent, with `StonehamPolynomialRetention.lean` as the transfer. The verifier checks (i) only at `r = 1` for `(e, p) = (2, 3), (3, 31)`. I found no counterexample (§4.3, `r = 2, 3`, nine cuts each), and the compactness logic is sound (an integer with 2-adic limit 0 is 0, contradicting the mod-`p` nonvanishing). The step is nonetheless terse for the strongest new infinite-family claim of the track.
*Repair:* extend the replay to `r = 2, 3` (it costs seconds) and expand the compactness paragraph to a displayed lemma.

### Minor

- **m-1 (O1, priority).** I confirmed Bailey–Borwein's hypothesis `c | B` and the repository's open-problems record. I did not exhaust the literature for cross-radix Stoneham discrepancy bounds, so "new" should read "not found in the sources checked". Also note Cook (rev. 7 Oct 2026, "equivalent carry and factorial-digit rationality criteria") overlaps Theorem 3.2 and Corollary 3.3. The note says so and hedges, but I did not compare Cook's theorem statements line by line.
- **m-2 (O1, scope).** Theorem 1.4 and Corollary 1.5 are exact reformulations of the open O4 question, as the note says. They should not be listed among progress results in any registry summary.
- **m-3 (O1 verifier, tautologies).**
  - Line 266: `(q_m/q_n)·err_n − err_m == later_succ − (q_m/q_n)·earlier_succ` holds for any numbers (it is algebra), so it does not test Corollary 3.3.
  - Line 231: `shifted[limit] + 1/2 == 1/(1! + 1) + shifted[limit]` is `1/2 = 1/2`.
  - Line 102 is partly algebra.
  - All are harmless. Replace line 266 with the corridor-implies-equality test it intends.
- **m-4 (F/G, Theorem 10).** The stated bound `0.873994035095498` is looser than the rational replay (`0.8739940350953833…`, slack `≈ 1.1·10⁻¹³`). The improvement over the predecessor `0.873994035096` is `5·10⁻¹³`, which is rounding-level. The only genuinely new input is the strict carry credit `Δ`, worth `4Δ/11 ≈ 7·10⁻¹⁴` in the gap. If the predecessor used the same test family without `Δ`, its unrounded value would be `≈ 0.8739940350954545`, which is below the printed new constant. The inherited inputs `O`, `ρ`, `I`, `Δ` are quoted from Phases 40 and 42 and not re-derived. The note's "small strict improvement" and "below `10⁻¹²`" are honest. Quote the rational or `0.8739940350954` instead.
- **m-5 (F/G verifier scope).** The disjoint-bank descent replay runs primes `< 64` and cutoffs `≤ 64`. The bank inequalities are checked blockwise for `bitlen(b) ≤ 256`. The `2^255` exceptional threshold and `R` are never exercised. The asymptotic arguments are paper-only, as the note says.
- **m-6 (F/G Barrier 14, Lemma 8).** These were executed but not re-derived by me (see §3.3).
- **m-7 (H/J, Theorem 1.3 normalization).** Say explicitly that `4·(P(0000) − 1/16)` equals the displayed piecewise function (verified in §4.1).
- **m-8 (H/J, inherited inputs).** Theorems 2.1–2.3, Corollary 2.4 and Theorems 5.1–5.2 rely on GF-29, GF-277, GF-293, GF-332, GF-333, GF-334 and GF-336. I did not re-audit those.
- **m-9 (H/J, theta).** The 14-core theta exclusion is replay-based; the general statement "every denominator that reduces to one of their cores" relies on the inherited GF-333 tiling.
- **m-10 (W1, Theorem 1 example).** The proof that both extrema of formula (4) occur in deterministic rows ("a uniform step attenuates by `1/b`") needs a strictness sentence. I verified formula (4) for 14 `(b, k)` pairs (8 in the verifier, 6 mine) but not in general.
- **m-11 (W1, attribution).** The existence of numbers normal of order `k` but not `k + 1` is classical (to my recollection Besicovitch, Piatetski-Shapiro and Pillai, not re-verified here). Credit it, and state that the new content is computability, disjunctivity and rational exact discrepancy.
- **m-12 (W1 verifier).** It has no AST float guard, unlike the other three. I instrumented it: clean.

---

## 8. Evidence-label audit

- **O1:** **Paper proof** (new deductions), **External input** (Bailey–Borwein, Kovač–Tao, Tao–Teräväinen, Han Yu, Dimitrov–Howe, Cook), **Finite certificate** (bounded replay, `{0, 2, 8}` to 100000), **Open** (O4, O6, #264 factorial case, #406). Appropriately applied.
- **F/G:** The Mahler-gap gain is correctly **Conditional**. The rational certificate at open signed stretches is correctly **Conditional**. Theorem 10 is **Paper proof with Finite certificate** (inherited inputs flagged). Nothing is overlabelled.
- **H/J:** **Paper proof** with **Finite certificate**. The all-degree dyadic mass nonvanishing, the order-three core, and the `E(1/2)²` first-order balance are explicitly **Open**.
- **W1:** **Paper proof** plus **Finite certificate**. The rationality of the discrepancy for the biased Bernoulli law is **Open** here, and the note says so.
- **Cross-model review:** each note states that cross-provider AI review is not independent human peer review, and no note changes any benchmark roster entry. The 50-constant roster is untouched.

---

## 9. Limits of this review

- This is a cross-provider AI audit, **not independent human peer review**. A human reader should still check M-2 and the literature priority claims.
- I rebuilt proofs and ran independent numerics only for the items stated in §§2–5. Where a result is inherited (GF-29, 277, 293, 332, 333, 334, 336; Phase 16, 40, 42), I did not re-audit the inherited result.
- External citations were checked at the level of arXiv abstracts and the cited theorem statements (Kovač–Tao §§2, 5, 6; Tao–Teräväinen Theorem 1.3; Bailey–Borwein Theorems 1–3 and Example 1; Sude Lean identifiers). I read Sude's source but did not build it.
- My independent scripts were run from the scratchpad and are not committed, because this deliverable is one file. They were short: grid integration of the quadratic-phase masses; an exact formula-versus-actual check for the ternary carry word and the factorial digit; `{0, 2, 8}` for `2^n`; the Fermat prefix against big-integer digits; a dyadic-grid maximum of `F(x) − x`; and replays of the verifiers' own functions at larger parameters.
