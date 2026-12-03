# Claim-to-source ledger — Near-linear positive dyadic partitions of the logarithm series

Manuscript: [paper.tex](paper.tex) (PDF: [paper.pdf](paper.pdf)). Candidate H of the [candidate index](../CANDIDATES.md). Status: **unreleased candidate; not submitted, not in `papers/manifest.toml`.**

**Pinned revision.** Mathematical content is pinned to Phase 41 commit `b4c8865f9730b58d84492848d8964e804d87f74b` (full-gate verified; tree `c507c813ace24019374a0ff49cb4bd1721d1a939`; receipt commit `343979cae3cd25d5fc50e4895a34ef37505b59a2`; GitHub Actions `47002588968` Lean verification and `47002308658` manuscript verification, both `success`). The Phase 42 branch `research/phase-42-arithmetic-optimization` (`eb33c18`) differs from `b4c8865` in registry/atlas precision repairs, Phase 42 ledgers and later Phase 42 research notes and scripts; all of `NormalityChecker/` and all cited Phase 41 scripts remain byte-identical to `b4c8865` (commits after `eb33c18` add only `papers/candidate-*` and `scripts/phase42_*.py`). Every Lean link in the manuscript is pinned to `b4c8865`.

**Evidence labels** are those of the [Wave 2 contract](../WAVE2-CONTRACT.md): Kernel-verified, Lean-supported paper proof, Paper proof, Finite certificate, Conditional, External input. **Cross-provider AI review is not independent human peer review.** No human specialist has reviewed any claim below.

## 1. Claim table

| # | Claim (manuscript) | Registry | Label | Source proof | Lean | External input | Finite certificate |
|---|---|---|---|---|---|---|---|
| C1 | **Theorem B**: uniform twisted-reciprocal bank. For `C > 2 log 2`, large `p`, all `B ≠ 0`, all `exp(C log p / log log p) ≤ H < p/2`, subset sums of `B^m/m`, `H ≤ m < 2H`, fill `F_p`. Includes `H = ⌈p^α⌉`. | GF-245 | **Paper proof** | [w1-partitions-astra §1–§2](../../notes/phase41/w1-partitions-astra.md) (`α` fixed; coefficient 60); [w3 §3 "quantitative bank lemma"](../../notes/phase41/w3-cross-track-exploitation-astra.md) (`C > 2 log 2`) | none | none beyond Hadamard, Fourier inversion, Gauss lemma, divisor-count bound (all standard; proved inline) | none |
| C2 | **Theorem A**: one positive dyadic partition with `M_N ≤ N exp(C log N / log log N)` for every `C > 2 log 2`, hence `N^(1+o(1))`. | GF-245 | **Paper proof** (Lean-supported algebraic ingredients only) | [w1-partitions-astra §2](../../notes/phase41/w1-partitions-astra.md); [w3 §3 "positive partitions"](../../notes/phase41/w3-cross-track-exploitation-astra.md) | `dyadic_fermat_self_similarity`, `denominator_depth_add_integral` | C1 | stages `X = 1, 8, 64, 512` ([phase41_partitions_astra.py](../../scripts/phase41_partitions_astra.py)) |
| C3 | **Theorem C**: every positive dyadic partition has `M_N ≥ N(log₂N − 2 log₂log₂N − O(1))`. | GF-245, GF-246 | **Paper proof** | [w1-partitions-sonnet §3 Thm 3.1](../../notes/phase41/w1-partitions-sonnet.md) | none | PNT with de la Vallée Poussin error term; Rosser–Schoenfeld `ψ(x) < 1.04x` | census for `N = 1024…65536` (sonnet script S5) |
| C4 | **Theorem D(a)**: `M_N ≤ 16 N²` positive dyadic partition, no external input. | GF-232 | **Kernel-verified** (statement exactly the Lean theorem) | [w1-packets-partitions-astra (Phase 40)](../../notes/phase40/w1-packets-partitions-astra.md) | `quadratic_dyadic_partition` + 4 helpers | none | none needed |
| C5 | **Theorem D(b)**: `M_N < 64 N^(3/2) + 64 N` for all `N`. | GF-246 (supersedes the constant 384 of GF-232) | **Paper proof**; External input; Finite certificate (`p < 256`) | [w1-partitions-sonnet §2.1](../../notes/phase41/w1-partitions-sonnet.md) | none | Dias da Silva–Hamidoune 1994; Cauchy–Davenport (the latter kernel-verified: `subset_sums_cover_prime`) | 31,867 pool checks for the 61 odd `p < 300`; 143,288 R1/R2 checks (sonnet S3) |
| C6 | **Theorem D(c) / Prop 6.2**: counting-only arguments need window `≈ 2√p`, so give exponent `3/2`; reserved-endpoint bound `(4/3)(log₂p − 1)` is *not* a bound on the actual `M_N`. | BA-119 | **Paper proof** | [w1-partitions-sonnet §2.4](../../notes/phase41/w1-partitions-sonnet.md) | none | DdSH for sharpness of the counting input | none |
| C7 | **Theorem E(a)**: native radix-6 partitions of the odd rows of `log 3` (BC-10) and `L(1,χ₈)` (BC-25) with the same deadline; lower bound `2N(log₂N − 2 log₂log₂N − O(1))`. | GF-245 | **Paper proof**; External input (PNT); Finite certificate for two BC-25 groups only | [w3 §3](../../notes/phase41/w3-cross-track-exploitation-astra.md); reviewed in [r5 items 10–11](../../notes/phase41/reviews/r5-w3-exploitation-sonnet.md) | none | PNT | two native BC-25 groups, 4 and 32 rows, maxima 45 and 4131 (cross-track script) |
| C8 | **Theorem E(a), second sentence**: dissections of BC-24/BC-25 and positive dyadic Taylor representations of `log 3`, `log 10`. These split atoms and are **not** partitions of the native series. | GF-245 | **Paper proof** | [w3 §3 bullets](../../notes/phase41/w3-cross-track-exploitation-astra.md); [r5 item 12](../../notes/phase41/reviews/r5-w3-exploitation-sonnet.md) | none | none | none |
| C9 | **Theorem E(b)**: `∑ u^n/(n b^n)`, `1 ≤ u < b`: deadline `2 r^5 N^(3/2) + 4 r^4 N` **conditional on `F(b,u)`**, certified for exactly seven pairs; `(u,b,σ) = (3,4,5)` has no positive partition. | GF-246 | **Conditional** (`F(b,u)`); Finite certificate for 7 pairs; Paper proof for non-existence | [w1-partitions-sonnet §4](../../notes/phase41/w1-partitions-sonnet.md) | none | DdSH; Cauchy–Davenport | 47,316 pool checks for `(3,1),(3,2),(4,1),(5,2),(6,1),(10,3),(12,5)` |
| C10 | **Theorem E(c) / §8**: no positive partition of `∑ 1/(n! b^n)` in any radix `b ≥ 2`; non-singleton tops `≤ t₀(b)`, singleton tops below least prime not dividing `b`. | GF-247, BA-120 | **Lean-supported paper proof** | [w1-partitions-sonnet §5](../../notes/phase41/w1-partitions-sonnet.md) | `factorial_top_gap_prime_support`, `factorial_penultimate_prime_support`, `factorial_consecutive_prime_support` | Størmer 1897; Lehmer 1964 | exhaustive search `b = 2`, tops `≤ 16`; Størmer replication to `2·10⁵` |
| C11 | **Theorem F / §9**: odd denominator of the unfinished aggregate is partition-independent; `≥ ∏_{N/2<p≤N} p` (`≥ (1/(2 ln 2) − o(1))N ≈ 0.72N` bits); `ln den_odd = N + o(N)` i.e. `(1/ln 2 + o(1))N ≈ 1.4427N` bits; accuracy `−log₂U_N ≤ (1+o(1))N/log₂N`. | GF-248, BA-121 (with GF-204 for the asymptotic) | **Lean-supported paper proof** | [w1-partitions-sonnet §6](../../notes/phase41/w1-partitions-sonnet.md); [w1-partitions-astra §5](../../notes/phase41/w1-partitions-astra.md) | `unfinished_odd_denominator`, `regrouping_conserves_odd_denominator`, `denominator_depth_add_integral` | PNT | census `N = 50…400` (sonnet S7) |
| C12 | **Prop 4.3**: last binary position `m + log₂ m` of each stage group (marker `m` a power of two, unique deepest term). | GF-245 | **Lean-supported paper proof** | [w1-partitions-astra §5](../../notes/phase41/w1-partitions-astra.md) | `group_binary_depth_eq_of_unique`, `group_binary_depth_le` | none | stage table (astra script) |

## 2. Dependency map

```
Lemma 2.1 (Fermat, Lean) ──┐
Lemma 2.2 (units/Cauchy–Davenport, Lean) ──┤
Lemma 4.1 (descent, Lean: depth invariance) ──┼─► C4  16N²           (Kernel-verified, sentinel banks only)
                                              ├─► C5  64N^{3/2}+64N   (+ DdSH, collision lemma, p<256 certificate)
Theorem B / C1 (bank) ──► Definition 2.3 h(p), H(X) ──► Thm A / C2   (deadline 64 N H(8N))
                                              └─► C7, C8  (odd bank, free lift 3, extra clean streams)
Thm C / C3 (PNT, R–S) ──► Cor 5.1 (accuracy) ──► C11 (accuracy half)
Lean conservation lemmas ──► C11 (conservation); PNT ──► C11 (size, both units)
Top-pair lemma (Lean) + Størmer ──► C10
```

The load-bearing unverified link is **C1**. C2, C7, C8 inherit its status. C3, C4, C10, C11 and the `3/2` result C5 do not depend on C1.

## 3. Lean declaration inventory and exact formal scope

All at `b4c8865f9730b58d84492848d8964e804d87f74b`; replayed by the Phase 41 Hail gate (see [VERIFICATION.md](VERIFICATION.md)). `dyadicLogTerm n := ((n · 2ⁿ : ℕ) : ℚ)⁻¹` ([line 892](https://github.com/eldernos/MathematicsResearch/blob/b4c8865f9730b58d84492848d8964e804d87f74b/NormalityChecker/JointArithmeticFrontiers.lean#L892)).

| Declaration | File:line | Formal statement (exact scope) |
|---|---|---|
| `subset_sums_cover_prime` | `JointArithmeticFrontiers:921` | for a finite family `S` of nonzero elements of `ZMod p` with `|S| ≥ p − 1`, every `z` is a subset sum |
| `prime_power_helper_bank` | `JointArithmeticFrontiers:1021` | odd prime `p`, `e > 0`, `p^e ≤ X`: there is `H ⊆ (X², 4X²]` with `|H| = p − 1`, `v_p(n) = e` and `r^{v_r(n)} < p` for all odd primes `r ≠ p` and `n ∈ H` |
| `eliminate_prime_power_level` | `JointArithmeticFrontiers:1203` | one descent step: from `v_p(den x) ≤ e`, a subset of a size-`≥ p−1` bank lowers the depth to `≤ e − 1` |
| `dyadic_subset_completion` | `JointArithmeticFrontiers:1280` | every `A ⊆ [1,X]` has `B ⊆ (X², 4X²]` with `den(Σ_{A∪B} dyadicLogTerm)` a power of 2 |
| **`quadratic_dyadic_partition`** | `JointArithmeticFrontiers:1390` | `∃ G : ℕ → Finset ℕ`: all indices positive; every `n ≥ 1` lies in exactly one `G j`; every `den(Σ_{G j}) = 2^d`; and `n ∈ G j`, `G j ∩ [1,N] ≠ ∅` ⇒ `n ≤ 16 N²`. (Empty groups allowed; they are discarded.) **This is the complete statement of Theorem D(a).** |
| `denominator_depth_add_integral` | `ArithmeticSynthesis:39` | `y` `p`-integral ⇒ `v_p(den(x+y)) = v_p(den x)` |
| `unfinished_odd_denominator` | `ArithmeticSynthesis:48` | subtracting finitely many dyadic-denominator sums preserves the odd part of the reduced denominator |
| `regrouping_conserves_odd_denominator` | `ArithmeticSynthesis:68` | two collections of completed dyadic groups leave the same odd denominator |
| `dyadic_fermat_self_similarity` | `ArithmeticSynthesis:78` | `p^e · dyadicLogTerm(p^e m)` is `p`-integral and `≡ dyadicLogTerm m` modulo `p` for `p ∤ m`, `p ≠ 2` |
| `group_binary_depth_le` | `ArithmeticSynthesis:118` | `v₂(den Σ_S) ≤ max_{n∈S}(n + v₂ n)` |
| `group_binary_depth_eq_of_unique` | `ArithmeticSynthesis:127` | equality when the maximiser is unique |
| `factorial_top_gap_prime_support` | `ArithmeticSynthesis:202` | no prime outside the radix divides an integer in the gap `(s, t]` of a radix-integral factorial group |
| `factorial_penultimate_prime_support` | `ArithmeticSynthesis:217` | a prime dividing `t` with top `t+1` forces `t ∈ S` and `p ∣ b + 1` |
| `factorial_consecutive_prime_support` | `ArithmeticSynthesis:245` | for top `t + 1`: `p ∣ t ⇒ p ∣ b(b+1)` and `p ∣ t+1 ⇒ p ∣ b` |

**Not formalized:** the bank theorem, the construction with `h(p)`, the lower bound, the `3/2` partition, all external inputs, the Størmer deduction, the PNT counts. The Lean files contain no statement about digits of `log 2`.

## 4. Differences between the manuscript and the source notes

1. **Unified bank proof (reconstruction by the manuscript author, not independent).** The notes give two versions: a fixed-`α` proof with `H = ⌈p^α⌉` (Astra §1: `r > 3/α`, `d > 6(r+1)/α`, good-index threshold `H^{-1/3}`, coefficient 60 in §2) and a sketch for `C > 2 log 2` (W3 §3: `α < 1/2`, `r = ⌈Kl⌉`, `d = ⌈l³⌉`, odd `J`, odd `k`). The manuscript proves one statement valid for **every** `H ∈ [exp(CL/l), p/2)` with a single parameter set (`α ∈ (log 2/C, 1/2)`, `K > 1/(αC)`), which contains both versions. The cosine step is done with `log cos x ≤ −x²/2` (constant `2/π² ≤ 1/4`; the notes use `1/2`). Constants in Step 5 were recomputed (`≤ 8 H^{1-α}` integers). The proof was re-derived line by line while writing this manuscript and no gap was found, but this is the same author, not an independent reconstruction.
2. **Odd bank.** Only the modifications of the proof are stated (Remark 3.2), as in W3 §3.
3. **Binary-position and carry material** of Astra §5 (overlap of positions, `C_t = o(log t)`) is **not** included; only the exact last binary position (Prop 4.3) is.
4. **Unit conventions in §9.** GF-248/BA-121 say the `0.72N`-bit bound "matches" the earlier `log den_odd(U_N) = N + o(N)`. In the manuscript this is stated in natural logarithm vs bits: `ln δ_N = N + o(N)` means `(1/ln 2 + o(1))N ≈ 1.4427N` bits; the elementary band count gives `≈ 0.72N` bits; `1/ln 2 > 0.72`. The asymptotic is re-proved in Thm 9.2(b) from PNT (bands `N/(K+1) < p ≤ N/K`), rather than cited from GF-204.
5. **Not included (present in notes, unregistered or off-theme):** the exponent `N^{s+2}` for pure polylogarithms `s ≥ 2`; the classification at rational arguments `c(u/b)^n/n^s` (`s = 1,2` automatic); the unconditional mixed BBP/harmonic series; the `Ω(N log N)` standalone lower bounds along native indices; Theorem 4.2 (`σ ≥ 2`, conditional on `S(σ)`); the adaptive Construction G; Prop 6.2 overlap multiplicities. These need a registry decision before being claimed.
6. **Baseline boundary.** This manuscript is intentionally pinned to the verified Phase 41 baseline `b4c8865`, so its statement that a polylogarithmic bank bound is open reflects that baseline. It deliberately excludes later Phase 42 work, notably Track C ([`notes/phase42/w1-partitions-astra.md`](../../notes/phase42/w1-partitions-astra.md), commit `2202e53`, polylogarithmic banks), which was produced after `b4c8865` and has not been reviewed here.
7. **Section 6(b)** gives the proof outline of the `3/2` theorem (regimes R1–R3); the full case analysis, including `p = 257, 263` arithmetic and the finite certificate for `p < 256`, is in the source note and replay.

## 5. Unresolved issues

| # | Issue | Owner / status |
|---|---|---|
| U1 | **Reconstruction of the bank lemma (C1)** from the statement alone has been completed by the cross-provider AI audit `S0-Audit-Bank-Log-Gemini` ([`notes/phase42/s0-audit-bank-log-gemini.md`](../../notes/phase42/s0-audit-bank-log-gemini.md), commit `becdbe4`): verdict `sound with explicit minor repairs` for `GF-245`, no mathematical gap, zero-float verifier `scripts/phase42_audit_bank_log_gemini.py`. **This is cross-provider AI review, not independent human peer review**; human reading of Steps 3–5 of Section 3 remains a blocking release gate. R5-Sonnet re-derived the W3 bank lemma (item 10) and R2-Sonnet checked Astra Thm 1 and the 60-coefficient bookkeeping, but both are cross-model reviews. | open (human review outstanding) |
| U2 | **Dias da Silva–Hamidoune** statement (used in C5, C6, C9) was taken from secondary citations; the primary article (Bull. LMS 26 (1994) 140–146) was **not opened** by this author. Web search confirmed the reference and the bound `|Σ_h(A)| ≥ min(p, h(|A|−h)+1)` from papers citing it. | open: primary check required |
| U3 | Størmer 1897, Lehmer 1964, Rosser–Schoenfeld 1962, Davenport 1935, Erdős–Heilbronn 1964, Nathanson 1996: **primary texts not opened**; bibliographic data for Lehmer and Rosser–Schoenfeld checked against journal records only. The Rosser–Schoenfeld bound `ψ(x) < 1.04x` is used as `ψ(x) < 1.03883x` quoted from the literature; the constant was not re-read in the source. | open |
| U4 | `F(b,u)` is certified for **seven** pairs only; C9 is conditional for every other `(b,u)`. | open by design |
| U5 | The `p < 256` pool coverage for C5 is a finite computation (replayed by the Sonnet script) and is part of that theorem's proof. | verified by replay on Hail 2026-12-02 |
| U6 | Prior-art search is **not** exhaustive (Section 1 of [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md) records what was done). | open |
| U7 | The odd-bank modification (Remark 3.2) and the native radix-six construction (§7) are described by their changes; a specialist should check the exponents `(m−1)/2`, `B = 2^{−2q3^a}` / `2^{−q3^a}` and the `∕2` factor in bank size. | open |
| U8 | The registry statement of GF-245 cites "Weil-type estimates" as an input; the manuscript's proof of C1 uses **no** Weil bound (only Fourier inversion, determinant divisibility, interpolation and divisor counting). Either the registry wording is imprecise or the manuscript's proof differs from the cited note in a way a specialist should confirm. `S0-Audit-Bank-Log-Gemini` (§1.7 item 1, commit `becdbe4`) independently confirmed that `GF-245` uses zero Weil bounds and supplied the drop-in correction for `docs/registry/GF.toml` line 3567 (the registry file is outside this manuscript package and is not edited here). | flag for registry owner |
| U9 | No human specialist has read any part. The paper must not be released before U1, U2 and a human reading of Steps 3–5 of Section 3. | blocking for external release |
| U10 | Lean was **not** re-run in this task; the Lean claims rest on the Phase 41 receipt (see VERIFICATION.md). | recorded |

## 6. Earliest relevant literature and priority (provisional)

See [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md). In short: subset-sum coverage in `F_p` is classical (Erdős–Heilbronn problem; Dias da Silva–Hamidoune); the short-window, base-uniform statement for `B^m/m` and the partition application were **not located** in the sources examined. The within-repository antecedents are GF-204 (earlier deadline `N·2^{N−1}`, Phase 38), GF-221 (`2^{O(N/log log N)}`), GF-232 (`16N²`, `384 N^{3/2}`). Repository public work by other parties was not found relevant to this exact statement; Mira Cult's gists and Captain Sude's repositories were not examined for this candidate.
