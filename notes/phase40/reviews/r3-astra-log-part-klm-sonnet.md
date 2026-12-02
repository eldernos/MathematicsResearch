# Phase 40 cross-provider adversarial review R3-Sonnet (`phase40-r3-astra-log-part-klm-sonnet`)

Base commit reviewed: `2fe1bd4f1cfafc179f3aa25839b99ef147f68d3a`. Reviewer: Sonnet 5.5. No reviewed file was edited.

**Cross-provider AI review is not independent human peer review.** Nothing below changes an evidence label, a benchmark status or a registry entry. No `lake build`, `leanchecker` or `scripts/verify.sh` run was made, so the Lean references were only located and read, not rebuilt.

## 0. Verdicts

| Deliverable | Verdict | Critical | Moderate | Minor |
|---|---|---|---|---|
| `W1-GI-Astra` (`M_N ≤ 16N²` positive partition, Mersenne barrier, binomial and guarded resets, Lambert `Dim_FS = 0`, CRT height 13) | **accept** | 0 | 0 | 4 |
| `W1-EF-Astra` (4-node dyadic schedule, band theorem, ray test, counterexample, complete consecutive `CR-07` and ternary blocks) | **accept** (editorial repairs recommended) | 0 | 2 | 4 |
| `W1-KLM-Sol` (cyclotomic spectra, K2/K3, L1–L4, M1–M6) | **accept with repairs** | 1 | 2 | 5 |

The one Critical finding (KLM-C1) is a false displayed identity and the mis-normalised `π²` rows `E`, `F` built on it. It is repairable locally, and the claimed prime-band elimination for a rational multiple of `π²` survives the repair.

## 1. Replay and audit

- All three scripts were replayed under `python -B` and all assertions passed.
  - `phase40_packets_partitions_astra.py` printed the partition sequence `(1,1),(1,2),(3,48),(8,160),(15,768),(38,3968),(72,15616)`, residue counts `1:69, 2:27, 5:22, 8:5, 11:14`, CRT optimal pair `(13,9)`, protected depths `[2,3,4]`, 130 binomial diagonals, 396 guarded phase steps, 256 Lambert columns and 180 carry cases. All agree with the note.
  - `phase40_joint_log_rays_astra.py` printed `(102, 9009, 72, 181, 60)`, old control `(100, 45045, 99, 210, 60)`, residual filter checks `[4785, 103703]` and ray checks for `k = 2..8`. All agree with the note.
  - `phase40_cyclotomic_classical_sol.py` took about 6 min 45 s. Every printed count (300 cuts, thresholds `13, 241, 10, 530713, 13, 52, 57`, envelope `2/27, 197/210`, shell covers, `2709` shapes, `3667986` pairs, `46437` close ternary pairs, `1132`, `560`, `24/27/13`, `54`) agrees with the note.
- **Zero-float audit.** I ran my own AST scan on all three scripts, independent of their built-in auditors. It found no float or complex literal, no `ast.Div`, no `/=`, no negative `**` or two-argument `pow`, and no `round`, `sqrt`, `log`, `random` or `time` call. The only hits were local variables named `e`. Imports are limited to `fractions`, `itertools`, `math` (`comb gcd isqrt lcm prod`), `functools.cache`, `pathlib` and `ast`.
- **Replay-versus-note consistency.** Counts and numbers match, with the wording issues in PA-m4 and EF-m1 below. For deliverable 3 the replay checks coefficients, congruences and finite lattices, but never the real value of any BBP-type row. That gap hid KLM-C1.

## 2. `W1-GI-Astra` — quadratic deadline (`notes/phase40/w1-packets-partitions-astra.md`)

**Verdict: accept.** The `M_N ≤ 16N²` proof is correct. I reconstructed it line by line and replayed it independently.

### 2.1 Reconstruction of Theorem 1

Notation: `X = 2^j`, helper list `H(p,e,k) = {m, 2m}` with `q = p^e ≤ X`, odd `k ≤ p−2`, and `m` the first value of `qk·2^i` above `X²`.

- **Ranges.** `qk ≤ X(p−2) < X²`, so `m ∈ (X², 2X²]` and `2m ∈ (2X², 4X²]`. Each list has exactly two entries, and a prime `p` contributes `(p−1)/2 · 2 = p−1` helpers.
- **Distinctness inside a stage.** The odd part of `m` is `qk`. Every prime factor of `k` is `< p`, so the largest odd prime of `m` is `p` and `v_p(m) = e` exactly. The triple `(p,e,k)` is therefore recoverable from any helper, and `m`, `2m` differ. This holds for `p = 3` (`k = 1` only, two helpers), `p = 5`, `e = 1` and `e ≥ 2`.
- **Disjointness across stages.** Stage `X_{j+1}` uses `(4X_j², 16X_j²]`, which is disjoint from `(X_j², 4X_j²]`. Earlier helpers are `≤ 4(X/2)² = X²`, and every `A ⊆ [1,X]` set excludes used indices, so no index is reused. Helpers of stage `X` lie above `X² ≥ X`, so they never meet `A`.
- **Killing `v_p`, depths and edge cases.** Each helper `m` with `v_p(m) = e` has `q·a_m = q/(m·2^m)` a `p`-unit. The subset sums of `p−1` units fill `Z/p`: Cauchy–Davenport, or the note's argument that adding a unit to a proper nonempty subset-sum set `S` strictly enlarges it, because `S + a = S` would make `S` a union of cosets of `⟨a⟩ = Z/p`. The note's argument is correct and elementary.
  - After choosing the subset with residue `−qS`, `v_p(S) ≥ 1−e`.
  - Helpers of the *same* prime have depth exactly `e`, so depths `e' > e` already processed (`v_p ≥ 1−e'`) are kept.
  - Helpers of a *larger* prime `p'` have `v_{p'} = 0`, so those steps are kept.
  - Helpers of a *smaller* prime `ℓ` still to be processed have `v_ℓ ≤ log_ℓ(k) ≤ log_ℓ(p)`, and `ℓ^f | k < p ≤ X` gives `ℓ^f ≤ X`. The initial hypothesis `v_ℓ(S) ≥ −e_max(ℓ)` therefore holds at the start of step `(ℓ, e_max(ℓ))`.
  - Helpers of smaller primes have `v_p = 0` at larger primes. At the end no odd prime divides the denominator, and positivity gives a positive dyadic sum.
- **One infinite partition.** Each `n` is covered by the first stage `X ≥ n`, or earlier as a helper. If `n` is a helper of stage `X_s`, then `X_s² < n ≤ N ≤ X`, so `X_s < X`. Every group meeting `[1,N]` is emitted at a stage `≤ X`, the first dyadic `≥ N`, and uses indices `≤ 4X² < 16N²`.

### 2.2 Independent replay

- Own code, not derived from the Astra script, in `/c/Users/chaos/AppData/Local/Temp/claude/ad115d91ec27343d/206d7407-93f5-439b-90cf-87d29520aca3/scratchpad/partA.py`.
- **Structural check.** The helper lists `(p,e,k)` were enumerated for all stages `X = 2^0 … 2^13`, giving 5,379,080 helpers. Every list has `p−1` entries inside `(X², 4X²]`, with no duplicate in a stage and no reuse across stages.
- **Subset-sum filling.** Every multiset of `p−1` units fills `Z/p` for `p = 3, 5, 7, 11` exhaustively. For all odd primes `≤ 400`, 60 random unit multisets each plus the two constant multisets also fill it.
- **Full exact replay for `X ≤ 128`.** Subsets were chosen by a randomised DP order, a different rule from the script's. For every `(p,e)` I asserted `p`-integrality of `qS` before the step, `q·S ≡ 0 (mod p)` after it, and `p`-integrality of `qS`. Every group sum is a positive dyadic rational, the groups partition `[1,X]` with no overlap, and `max index ≤ 4X_N² ≤ 16N²` for all `N ≤ 128`. My group sizes and last indices differ from the script's because the subset rule differs; the bound holds for both.

### 2.3 Other claims checked

- **Theorem 2 and the multiplier-set barrier (§2).**
  - The carry-reduction argument is valid: replacing two equal powers by one at the next exponent preserves the residue and strictly lowers the count. `M_d ≥ d·2^{k−1} = d(d+1)/2` follows.
  - Brute force over all nonempty subsets of the first `k+4` levels for `k = 2..7` gives minimum group size exactly `k`.
  - The general bound `Y ≥ (d/2)(d+1)^{1/Σ w_a}` follows from `Σ w_a(1 + log₂(Y/d)) ≥ k`.
- **Height theorem (§4).**
  - For `4p ≤ N < 5p`: `D = 192`, `w = (8,3)` and `T = 131`. Over `|u|, |v| ≤ 13`, the only solution of `8u + 3v ≡ 131` mod 10007 is `(13, 9)`. Height `≤ 12` has no solution, so the equality-forcing argument is correct.
  - The threshold `p > 263` is sharp: at `p = 263`, `(−12,−12)` has height 12, and at `p = 257`, `(−12,−10)`.
  - For `5p ≤ N < 6p`: `D = 960`, `w = (40,15,6)` and `T = 661`. For `p = 1409` the minimum height over triples is 13 and `(13,7,6)` attains it.
  - I re-derived the carrier-disjointness argument. Carriers for ℓ = 3 have `v_3 ≥ 2` since `9 ≤ N`, and the band prime's own carrier is the reserved `4p`, so no carrier meets a reserved index.
- **Protected primes for the five-node log (§5).** `s_1 = 0`, `Σ a_i = −45` and `s_2 = −1403/1024`; `−45 mod p` is nonzero for `p ≥ 7` and `s_2 ≡ 3 (mod 5)` (nonzero). The closing row `2·15^J` is therefore valid: `v_3 = v_5 = −J` exactly, and it is the unique minimum.
- **Binomial packets and guarded approximate reset (§6).**
  - The packet identity `Σ A_i(α)A_{n−i}(β) = A_n(α+β)` gives `2^{-n}` and `C(2n,n)/8^n`, with totals `2` and `√2`.
  - The guarded-phase estimate `b^{n+j−e}δ_e + (2C/(b−1))·b^{n+j−f}` is derived correctly from the omitted past and the differing future.
- **Lambert remainder, `Dim_FS = 0` (§7).**
  - The column sums satisfy `Σ_{m≤N} t_m ≤ N·η_J`; the carry from columns beyond `N` is `≤ N+2`; digit sum is subadditive and `s_b(t) ≤ t`. This gives a nonzero-digit density `≤ η_J`, entropy `≤ [H_2(η_J) + η_J log(b−1)]/log b` and `Dim_FS = 0` after `J → ∞`.
  - The Liouville identity `Σ λ(d)/(b^d − 1) = Σ b^{-j²}` and the `p`-deletion identity `L_b + L_{b^p}` with disjoint `{0,1}` digit supports are correct.
  - The result covers the square-index remainder, the correction and the Liouville remainder with unbounded off-radix denominators.
- **CRT height 13.** The simultaneous lift at cutoffs 1400 and 2132 has a dyadic residual, as the script asserts. The note correctly says that 13 concerns only the reserved coordinates.

### 2.4 Findings (all Minor)

- **PA-m1** (note lines 139 and 15). The quoted group sizes and closing indices `(3,48),(8,160),…` depend on the script's specific (earliest-fit) subset rule, which the note does not state. *Repair:* say so, or add that the theorem bound is `4X²` for any valid subset choice.
- **PA-m2** (note line 15). The `M_N ≤ 16N²` statement could be tightened to `M_N < 16N²`, since `2^{⌈log₂N⌉} < 2N` for `N ≥ 2`. It is cosmetic, not an error.
- **PA-m3** (note §6 line 108). The square-packet conclusions (`Dim_FS = 0` and `D_N = O((log N)^{-1/2})`) hold under the uniform bound `b^{f−e}δ_e ≤ A` plus the GF-219 budget. The sentence reads as though the guard alone were the hypothesis. *Repair:* state `A` explicitly, and cite which known packet families satisfy it. This is a labelling and clarity point, since the derived estimate is correct.
- **PA-m4** (note line 143). "180 finite-row cases" are checks of the carry identity for the finite square-row sums, not of the infinite remainder. The note's phrasing is acceptable, but add "finite rows" to the first mention.

## 3. `W1-EF-Astra` — joint log schedule, rays, consecutive blocks (`notes/phase40/w1-joint-log-rays-astra.md`)

**Verdict: accept.** I found no error in the headline claims. The consecutive `CR-07` and native ternary classification has no gap between its analytic regime and its finite remainder. Two Moderate editorial points are noted.

### 3.1 Prime-band theorem and 4-node schedule

- **Per-node band law (§1).** `p·S ≡ Σ a_i ℓ_{⌊M_i/p⌋}(x_i)` modulo `p` for good `p` with `p² > T`. I re-derived it: terms with `p ∤ n` die; for `n = pj` the sign is `(−1)^{j−1}` since `p` is odd, `x_i^{pj} ≡ x_i^j` by Fermat, and `j < p`. The floor identity and tie-handling are correct.
- **The 4-node identity.** `∏(1+x_i)^{a_i} = 2` exactly for `x = (−23/2048, 29/4096, −49/16384, 37/32768)` and `a = (−41, 24, −12, 22)`. Factorisations by `sympy` are:
  - `2025/2048 = 3⁴5²/2¹¹`
  - `4125/4096 = 3·5³·11/2¹²`
  - `16335/16384 = 3³·5·11²/2¹⁴`
  - `32805/32768 = 3⁸·5/2¹⁵`
  - The prime rows balance: `p = 2: 451 − 288 + 168 − 330 = 1`; `p = 3`, `p = 5` and `p = 11` each sum to 0.
- **Search exhaustion.** An independent enumeration of all `x = j/2^k` (odd `j`, `k ≤ 20`, both signs) with `2^k + n` supported on `{3,5,11}` found 1293 support-only nodes; the precision filter (`h ≤ min(15, 168/k)`, `|x|^h ≤ 2^{-96}`) leaves exactly the four displayed nodes. The 4×4 prime-row system is nonsingular, so dropping a node is infeasible.
- **Schedule choices and constants.**
  - `h ∈ {15, 14, 12, 10 or 11}` is correct.
  - `κ = 15 log₂(2048/23) ≈ 97.15`, `15/κ ≈ 0.1544 < 5/32 = 0.15625 < 1/6`, and `168/κ − 1 ≈ 0.729 < 3/4`.
  - The shifted numerator rate is `(168 + 15/ln 2)/κ ≈ 1.952`, versus `2 + 1/(6 ln 2) ≈ 2.240` for the five-node control. Height 41 versus 46 is correct.
- **Numerics at moderate `n`.** I computed the exact `S` for the schedule `(15n, 14n, 12n, 10n)` at `n = 10, 20, 40, 80`:
  - `ln(odd den)/(15n) = 0.903, 0.970, 0.974, 0.989`, tending to 1 as the `α = 1` theory predicts (cells up to `max λ` all survive because every active term `a_i ℓ_h(x_i)` is strictly positive).
  - `v_2(den)/(168n) = 1.0006, 1.0006, 1.0004, 1.0003`.
- **2-depth uniqueness.** For `n = 2^j` the endpoint valuations are `−168n − j + 2` for node 2 and `−168n − j` for node 3, so the third endpoint is the unique minimum. The script asserts `depth = 168n + j` for `n = 2^j ≤ 16`.
- **Continuous frontier (§2).** The bracket bounds `1/24` versus `5/8`, the value `3/2 − v` for `c = −2`, and the segment `(3/2 − v, 2v − 1)` are consistent with the script's rational chamber check (5 values of `v` × 4 values of `c`).
- **Growing-order graft (§3).** The triangular basis `G_j(t)` and the cancellation of the first `r` moments are consistent with the exact solves for `r = 1..8`.

### 3.2 Ray test, exponentially weighted counterexample, joint uniformity

- **`b = 16, u = p = 3, m = s = 1` counterexample (§5).** The prefix through `M = 3^j` has denominator `16^M` only, since `3^{3^i − i}` is integral. For `n ∈ [M, 3M·log₁₆(16/3) − j²]` with `3·log₁₆(16/3) ≈ 1.81 > 1` (equivalent to `16² > 3³`), the scaled tail is tiny. I computed `x = Σ (3/16)^{3^j}/3^j` to 4000 bits: the base-16 digits show long all-zero runs (digits 10–17, 28–50 and 82–120 are zero). The orbit therefore spends positive mass arbitrarily near `0` and `x` is non-normal in base 16. This also validates the warning in the note that a vacuous "unique minimum" test cannot be applied to arbitrary exponential weights.
- **Pole test and joint uniformity (§4).** The Vandermonde argument for `t ≤ s` rays of common order `s` in distinct `p`-orbits is correct, because `log_p g ≠ 0` for `g > 1` (the kernel on units is torsion). The local check `k = 2..8` for `g = 2, p = 3, s = 2` passes.

### 3.3 Complete consecutive `CR-07` and native ternary classification (§6)

I re-derived every step of the proof and independently reproduced the finite remainder.

- **Far regime.** Without a witness every prime power dividing a retained index is `≤ L`. For `q ≠ p` the excess of the translated count over the initial count is `≤ 1` (`≤ 2` for the `gcd(n,10) = 1` filter, by inclusion–exclusion on `d, 2d, 5d, 10d`), so `P | P₀·lcm(1..L)` (respectively `P₀·lcm²`). The note describes this as a Sylvester–Schur-type bound; in fact it is a direct valuation count, and it is valid as written.
  - **Single deletion.** `K ≥ 64L` gives `(64L)^h < P ≤ L^{h+1}4^L`, which contradicts `64^h ≥ 8^L ≥ L·4^L`. I checked `h ≥ L/2`, `h₀ ≤ h + 1` and `64^h ≥ L·4^L` with the exact minimum `h = L − ⌈L/3⌉` for all `2 ≤ L < 3000`. The inequality `lcm(1..L) ≤ 4^L` was checked for `L < 3000` and is a standard theorem.
  - **`gcd(n,10) = 1` filter.** Over all ten start residues and `L < 3000`: `h ≥ 2L/5 − 2`, `h₀ ≤ h + 2`, and `11h > 4L + 2 log₂ L` for `L ≥ 128` using the true minimum `h`. For `L < 300` I also tested `(2048L)^h > P₀·lcm(1..L)²` with exact integers for every start residue with `h ≥ 2`.
- **Near regime `L > K`.** Single deletion: the largest power of two `2^a ≤ K+L` lies in `(K, K+L]`, is retained (as `p` is odd) and is the unique multiple of `2^a`. Filter: a Bertrand prime `q ≥ 7` in `((K+L)/2, K+L]` for `K+L ≥ 12` is a unique retained multiple. I verified both for all `K < 3000`, `L ∈ (K, K+400)`, and the script's direct check covers `K+L < 12`.
- **Regime `L ≤ K`.** Any retained prime in `(K, K+L]` is its own unique multiple, since `2q > 2K ≥ K + L`. Dusart's Proposition 6.8 (External input) gives one prime in `(K, K + K/(25 ln²K)]` for `K ≥ 396738`; `K ≥ 400000` gives `ln K ≥ 12.9` and a bound `< K/2048`, hence two successive primes in `(K, K + K/64]`.
- **Finite remainder (zero-gap check).** The regimes partition all `(K, L)`.
  - Cases `L ≤ K/64` (single deletion) and `L ≤ K/2048` (filter) are covered by the far regime for every `K`.
  - Cases `L > K` are covered by the near regime for every `K`.
  - Cases `K/64 < L ≤ K` and `K/2048 < L ≤ K` are covered by Dusart for `K ≥ 400000`. For `K < 400000` the script sieves the first two (respectively one) primes `> max(K, 5)` and tests every remaining interval explicitly.
  - I re-implemented the residual-interval enumeration independently. It reproduces **103,703** gcd-10 intervals exactly. For single deletion it finds **3,912** distinct intervals; the script's **4,785** counts `(K, L, p)` triples over the primes `p` dividing the `v₂`-maximal index. I brute-forced all of these intervals over **every** odd prime dividing any retained index, not just those dividing the `v₂`-maximum, and every one has a witness: **0 failures**.
  - A separate exhaustive brute force over all `0 ≤ K`, `1 ≤ L`, `K+L ≤ 210` — every odd-prime deletion and the `gcd(n,10) = 1` filter — found **0 failures**.
  - The finite remainder therefore leaves no gap below the analytic threshold.
- **Lean link.** `cr01_normal_of_unique_minimum` (`NormalityChecker/FrontierEscape.lean:897`) takes any prime `q ≠ p` and strict `padicValRat` minimality of `a_t/t`, with no condition `q ∤ b`. This matches the note's use of `q = 3` at base 3. The Lean theorem does not itself carry the witness combinatorics; that is paper proof plus finite certificate, as labelled.
- **Consequences.** The classification (every nonempty block normal; empty block zero) and the ternary and `log((g+1)/(g−1))` corollaries follow from the unique-witness property. The diagonal obstruction (§7) is correctly labelled **Open**.

### 3.4 Findings

- **EF-M1 (Moderate)** (note §4 lines 93–104). The "iff" in the commensurable-weight normality test relies on Vandehey Corollary 1.2 and a compressed non-normality argument ("a positive fraction of positions falls in arbitrarily small neighborhoods of that set"). The argument needs the real tail to be small on the window `[E_cur/a, E_next/a)` with relative length `≈ 1/(w+1)`; that is true and checkable, but it is not written. *Repair:* add an explicit lemma giving the window and its positive relative length, and name the single external input (Vandehey Cor. 1.2) next to the sufficiency half and the elementary tail estimate next to the necessity half.
- **EF-M2 (Moderate)** (note §1 lines 33–41). The exact-local-limsup theorem "`limsup v_l(den S_N)/N = K/H`" is proved by a compressed dominating-term argument (progression modulo a high `l`-power, unit powers periodic). The conclusion is plausible and consistent with the script's `n ≤ 16` valuation checks, but the lower-bound step ("forcing that depth in at least one adjacent prefix") deserves one displayed lemma separating the aggregate-valuation constancy from the telescoping step.
- **EF-m1 (Minor)** (note line 136). "4,785 residual filter/interval checks" counts `(K, L, p)` triples in the single-deletion branch (3,912 distinct intervals). The `103,703` are intervals. *Repair:* state the unit for each count.
- **EF-m2 (Minor)** (note line 130). The text calls the bound an elementary `lcm ≤ 4^L` induction with a central-binomial step. This is correct but could cite Hanson (`lcm(1..n) < 3^n`) instead.
- **EF-m3 (Minor)** (note §2 line 69). "Asymptotic ordering of the two actual periods is Open" — consistent. The sentence "the period ties" refers to finite `n = 1` only. *Repair:* add "at `n = 1`".
- **EF-m4 (Minor)** (script `blocks()`). The script's single-deletion branch tests only primes dividing the `v₂`-maximal index. This is sound, but the note should say why: for any other `p` the `v₂`-maximum is retained and unique. My brute force over all `p` supports it.

## 4. `W1-KLM-Sol` — cyclotomic spectra and classical constants (`notes/phase40/w1-cyclotomic-classical-sol.md`)

**Verdict: accept with repairs.** One Critical finding (the `π²` rows), two Moderate, five Minor. The K1–K3, L and M3–M5 claims I could reconstruct are sound.

### 4.1 Critical finding

**KLM-C1 (Critical)** — the displayed Adegoke identity and the `π²` rows `C`, `E`, `F` are mis-normalised.

- **Where.** Note lines 205–215, 228–230 and 295 (§M1, §M2, §M6); script `quadratic_rows()` at `scripts/phase40_cyclotomic_classical_sol.py:425–439` (`C` at 429–436, `E` at 437, `F` at 438) and `check_bbp()` at 448–481.
- **What is wrong.** The displayed identity is false as written. Evaluated with `mpmath.polylog` at 50 digits,

```math
\frac{72}{25}\operatorname{Re}\operatorname{Li}_2(i/2)-\frac{72}{25}\operatorname{Re}\operatorname{Li}_2\!\Big(\frac{-1+i}{2}\Big)-\frac{24}{25}\operatorname{Re}\operatorname{Li}_2\!\Big(\frac{1+i}{4}\Big)=0.9869604401\ldots=\frac{\pi^2}{10}.
```

  - Evaluating each row as the BBP sum `Σ_n 4096^{-n} Σ_j a_j/(24n+j)^2` to 40 digits gives:

| Row | Value |
|---|---|
| `A` | `π²` exactly |
| `B` | `π²` exactly |
| `C` | `π²/10` |
| `E = (100C − 9A)/91` | `π²/91` |
| `F = (91E − 2B)/89` | `−π²/89` |

  - So `C` is not a `π²` representation, `E` and `F` are not in the claimed "`π²` fibre … affine plane", and `F` is not a `π²` head.
  - The statement in §M2 that "the two differences between the three `π²` heads … tend to zero in the real limit" is false for `C` as encoded: `C − A → −0.9π²`.
- **What survives.**
  - The coefficient-level claims are insensitive to rescaling. `F` has zero coefficients at every prime site `p > 3` and every `2p` site, and a nonzero coefficient at `3p`; the script's shell checks (`560` congruences, `check_bbp`) are scale-invariant and pass.
  - `F` equals `−π²/89` as a value. Because multiplication by a nonzero rational preserves normality (Wall), a native approximant of a rational multiple of `π²` with two prime bands removed exists, and the §M1 band consequences transfer to `π²` after multiplying by `−89` (finitely many extra primes).
  - The ranks (order-two rank 4, mixed-order rank 10) are unaffected by scaling a row.
- **Repair (concrete).**
  - Either replace the identity by `π² = (720/25)·Re Li₂(i/2) − (720/25)·Re Li₂((−1+i)/2) − (240/25)·Re Li₂((1+i)/4)` and re-embed the row `C′ = 10C`, so that `C′ = (9/10)A` at odd slots prime to 24, or keep `C` and relabel it as a `π²/10` row.
  - Define the corrected rows `E′ = 10C′ − 9A = 100C − 9A` and `F′ = 2B − E′ = 9A + 2B − 100C`. Each has affine weight 1 and value `π²`, and `F′ = −89F`, so the zero-coefficient pattern is unchanged.
  - Add a value certificate for every row `A`, `B`, `C′`, `E′`, `F′` and the cubic row (Brent-style rational enclosure of `π²`, no float).
  - Re-word §M2 to apply the "difference tends to zero" statement to `A, B, C′` only, and §M6 ("`π²` … two entire bands … can be removed in the expanded order-two fibre") to the corrected row `F′`.

### 4.2 Moderate findings

- **KLM-M1 (Moderate)** (script scope). The script never evaluates a row's real value. Besides hiding KLM-C1, nothing certifies that the BBP-type rows represent the claimed constants. I checked numerically (not in the script):
  - the cubic row `= 672ζ(3)`;
  - the five first-order rows `= log 2, −log(3/2), −0.1115717…, arctan(1/2), π`;
  - the `dyadic_polylog(1)` row `= Li₂(1/2)` (not `π²`).
  - *Repair:* add exact rational-enclosure value checks for every head in the ten-head list.
- **KLM-M2 (Moderate)** (§M2, line 228). The first sentence calls `B, C` "two further representations for `π²`". After KLM-C1 only `B` is one. The proof of joint uniformity (ranks) is unaffected, but the sentence and the phrase "all ten heads" need updating together with C1.

### 4.3 Other claims reconstructed

- **K1 / actual log-phase subgroup.**
  - I re-derived the cell law `p^s P_{p,n} ≡ −b^n F_p(t) (mod p^s)` with `F_p(t) = Σ c_m p^{s_m}(1 + (p−1)1_{t<t_m})`. Here `s_m = ⌊log_p m⌋` and `t_m = m/p^{s_m} ∈ [1,p)` is the *real* leading mantissa (see KLM-m1).
  - The formula `Z_N = Z(ω log N)`, with `Z(v) = ∫_0^∞ e^{-u} f(v − uω) du`, is the correct change of variable. Integer cut phases are dense in `G`, and the dimension pair `(1 − max_G Z, 1 − min_G Z)` follows. No independence of `{1/log p}` is used, since `G` is the actual orbit closure.
  - The three-prime spectrum is verified: holes `[m₁/p², m₂/p²)` of widths `4/9, 4/25, 3/49`, lower bound `max hole/(p(p−1)) = 2/27` and upper bound `Σ hole·p/(p−1) = 2/3 + 1/5 + 1/14 = 197/210`.
- **K2 thresholds.**
  - The seven script thresholds match `B(B−1)+1` (odd `p`) and `B² + (B−1)/2` (`p = 2`).
  - I computed `sup_k a_k/R_k` numerically at 3000 bits for `(b,p) ∈ {(2,3), (2,5), (3,2), (5,2), (7,2), (3,5), (2,7), (4,3), (5,3), (8,7), (9,2), (2,11)}`. In each case the supremum lies strictly between `K_* − 1` and `K_*`. For `(2,11)` the value equals `K_* − 1` to double precision, consistent with the claimed margin `(B−1)²/(B^{p−1} − 1) ≈ 10^{-24}`.
  - For `K ≥ K_*` the hull criterion `K·R_k ≥ a_k` holds, and for `K < K_*` the top-gap argument is valid: deficits below `a_k` force `d_ℓ = 0` for `ℓ ≤ k`, so `(K·R_k, a_k)` is unattained.
- **K3.** The dyadic shell certificates reproduce exactly (degrees 65, 96, 129: 198/259/414 leaves, losses `333–403`, `550–650`, `783–916`, with precisions 404/651/917). The mixed-product slack is `(11/4)·10^{-30} + 10^{-31} = 285/10^{32}`.
- **L1** (cap-two windows). The run-comparison identity, the greedy pair packing with the stated `8L` exclusion, the `eighth-moment` scaling `H·L⁴H^{-3} = L⁴H^{-2}` and the divisibility of nonconstant Fourier terms by `b^{⌊H/4⌋}` are all correct. The covered range `M ≤ H/2` contains `M ≤ T/4` because `T < 2H`.
- **L2.**
  - The identity `B³(Z − J) = 1/(9t²a³) = x³/(9t²)` holds with `x = 1/a`.
  - The sine bracket works: some doubled phase has `|u| ∈ [1/3, 2/3]`, so a single-step difference of magnitude `≥ √3` forces a maximal prefix error `≥ √3/2 − o(1)`.
- **L3 and L4.**
  - The cube-count bound `|r_p(m) − p²| ≤ 8p` was checked exhaustively for all primes `5 ≤ p < 102`, with exact `p²` for `p ≡ 2 (mod 3)`.
  - The Mertens-based restriction on the CRT strategy follows.
  - L4's fixed-shift result is conditional on the cited Tao–Teräväinen Corollary 1.6 (External input) and is labelled so.
- **M3–M5.**
  - `w = 1 + i/16`, `d = 2`, `a = −1` gives five nonzero atoms of modulus `≤ 0.3125`. I verified `Σ q_j Li₁(z_j) = log(1 + i/16)` and zero first and second moments at 50 digits; the third moment is nonzero.
  - The Gaussian, harmonic and Bessel shell cancellations (24/27/13) reproduce.
  - Padé congruences hold for `x ∈ {−1,1,2}`, odd moduli up to 13, and `n ∈ {M, 2M, 3M}`, with five dyadic cases.
  - **Cahen.** `D_k ≡ 2 (mod 6)` for odd `k` and `3 (mod 6)` for even `k` hold. By exact continued-fraction computation to the stable depth, the convergent denominators satisfy `q_{k+1} = D_k` for `k = 1..9` (`2, 3, 14, 129, 25298, …`), so no late convergent denominator is coprime to 6, as claimed. This identification is not stated in the note (KLM-m5).

### 4.4 Minor findings

- **KLM-m1** (note line 23, §K1). "Write `m = p^{s_m}t_m` with `1 ≤ t_m < p`" suggests an integer factorisation of a `p`-free `m`. The script uses `s_m = ⌊log_p m⌋` and real `t_m = m/p^{s_m}`. *Repair:* state "`t_m` real" and `s_m = ⌊log_p m⌋`.
- **KLM-m2** (note line 127, §K3). A TeX typo `,qquad` (missing backslash) in the displayed formula `S_{m−a} + p(S_{m−1} − S_{m−a}) + p^d x_m`. The AGENTS.md README rules ask for a rendered-math check; this should be fixed.
- **KLM-m3** (note line 13). The working base is quoted as `9ca1247…` ("Stage 0: precision fixes") while this review targets `2fe1bd4`. Update the stated base or note which later Stage 0 repairs were applied.
- **KLM-m4** (script `check_windows`). The L1 packing check uses `length = (H.bit_length() − 1)//8`, i.e. `b = 2` only, while the theorem is for every radix `b ≥ 2`. It is a finite illustration, not a test of the general bound; say so.
- **KLM-m5** (note line 285, Cahen). State the exact identification `q_{k+1} = D_k` (checked for `k ≤ 9`) and cite the Davison–Shallit statement that gives it for all `k`.

## 5. Summary of required and recommended repairs

1. **Required (KLM-C1).**
   - Fix the Adegoke identity (factor 10) or the row `C`.
   - Replace `E, F` by `E′, F′` with weight 1, or relabel the current `F` as a `−π²/89` head.
   - Add exact value certificates for all heads.
   - Re-word §M2 and §M6 accordingly.
2. **Recommended.**
   - Fix KLM-M2 together with C1.
   - Write out the two lemmas in EF-M1 and EF-M2.
   - Apply the Minor wording, unit and typo repairs.
3. **No repair required for the quadratic deadline.** `M_N ≤ 16N²` (`W1-GI-Astra`) stands as a **Paper proof**, with the finite certificate as illustration only and no new kernel-verified claim.

## 6. Scope and limits of this review

- **Independent artifacts.** Scratch scripts are at `/c/Users/chaos/AppData/Local/Temp/claude/ad115d91ec27343d/206d7407-93f5-439b-90cf-87d29520aca3/scratchpad/`: `partA.py` (partition), `partB.py` and `partB2.py` (CR-07), `partC.py` (4-node, heights, Mersenne, counterexample), `partK2.py` (thresholds), `cahen.py`, `audit.py`. They are not committed.
- **Not independently re-derived.** Tao–Teräväinen Cor. 1.6, Vandehey Cor. 1.2, Li Thm. 1.5, Dusart Prop. 6.8, Brent–McMillan, Sondow, Davison–Shallit and the GF-219/220/221/225 estimates were taken as labelled External or earlier inputs, as were the K3 mixed-product lattice theory and the §K2 computable-construction details beyond the stated inequalities.
- **Replay only.** The scripts' finite certificates were replayed but, except where noted above, not re-derived by another method.
- **Not covered.** The Lean builds were not run, and nothing here is peer review in the sense of independent human refereeing.

**Cross-provider AI review is not independent human peer review.**
