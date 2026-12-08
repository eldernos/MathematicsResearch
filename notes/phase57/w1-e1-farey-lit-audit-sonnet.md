# Phase 57 Wave I — Track E1 (`W1-E1-FareyPaper`, Sonnet): Ping-Pong Farey Bridge lower-construction audit, primary-literature priority ledger, Dubickas (2019) normalization audit, and the internal draft `candidate-r-farey-multipliers-v1`

- **Owner:** `Sonnet` (`claude-sonnet-5-5`, `high`), design sub-agent for the Phase 57 coordinator, branch `research/phase-57-classical-digit-distribution`, base receipt `4b81542ecccd4a93427e3f1e45fbecca6b431c0b`. Date of all external lookups: 8 December 2026.
- **Owned files (only these were written):** this note, [`papers/candidate-r-farey-multipliers-v1/paper.tex`](../../papers/candidate-r-farey-multipliers-v1/paper.tex), [`papers/candidate-r-farey-multipliers-v1/references.bib`](../../papers/candidate-r-farey-multipliers-v1/references.bib), and [`papers/candidate-r-farey-multipliers-v1/paper.pdf`](../../papers/candidate-r-farey-multipliers-v1/paper.pdf) (compiled on Hail, 0 warnings). `papers/manifest.toml`, `papers/SHA256SUMS`, every existing `papers/*` directory, the registry, Lean files and scripts are untouched. No `git commit`, no WSL.
- **Evidence discipline:** every statement carries a repository label (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`). Finite replays below are finite measurements. Cross-model review is not independent human peer review. No permanent benchmark status (`BC-01`–`BC-50`, `BF-*`, `OB-*`, `EOP-*`) changes.

## Metadata header

- **Target quantifiers.** Upper side: for all `(b ≥ 2, L ≥ 1, w < b^L, x ∉ ℚ)` there exists `1 ≤ m ≤ b^{L+1} − b − 1` with `w` at infinitely many places of `mx`. Lower side: for all `(b, L)` (large) there exist a word `w` (here `0^L`, or `(b−1)^L` via `x ↦ 1−x`) and an irrational `x` such that for all `1 ≤ m ≤ M_pp` the word `w` never occurs in `mx`; hence `M_opt(b,L) ≥ M_pp + 1`. The two statements have different quantifier order and neither implies the other (Bugeaud, Definition 8.12, and Berend–Boshernitzan define `M(b,L)` by `∀x ∀w ∃m`).
- **Previous best.** Printed bounds: Mahler `M < b^{2L+1}`; Berend–Boshernitzan `M < 2b^{L+1}` and `M ≥ b^L−1`, `a(b^L−1)` (`a` proper divisor), `(1−ε)b^{L+1}` (`b` not a prime power), `M(b,1) ≥ (3/2)(b−1)` (odd `b ≥ 5`); Bugeaud `M ≤ b^{L+1}+b^L−1`. Repository: `GF-497` (`b^{L+1}−1` for `b ≥ 3`, `⌈16·2^L/7⌉−1` for `b = 2`), then `GF-505`.
- **First missing implication.** For `b = 2` the Farey trapping had to survive the doubling of centres at the cap `2Q − 2`, where `s + t' = M + 1` and parity halving must replace the `u + v` bound; for the lower bound a construction not using a prime `p | b` with `log_b p ∉ ℚ` was needed for primes and prime powers.
- **New input.** None mathematically (this track is an audit and write-up). New *evidence*: an independent exact replay (written from the proof text, not from `scripts/phase56_w1_w_neon.py`) of the lower construction over 8 bases and 58 passing parameter instances; a primary-text literature ledger; a primary-metadata check of Dubickas (2019); a 10-page referee-format draft.
- **Surviving control.** The upper-bound theorem is `Kernel-verified`; the lower construction passed every check below with no gap; the only defects found are statement-level and are listed in §1.4, §2.3 and §3.4. The one genuinely open item is priority (§2.4).
- **Smallest worthwhile theorem.** `M_opt(b,L) ≤ b^{L+1}−b−1` (Lean) together with `M_opt(b,L) ~ b^{L+1}` for every `b ≥ 2`; both are in `candidate-r-farey-multipliers-v1`.

---

## 1. Independent audit of the Ping-Pong Farey Bridge lower construction (`GF-505`)

### 1.1 What was audited and how

Sources: [`notes/phase56/w1-w-wildcard-neon.md`](../phase56/w1-w-wildcard-neon.md) §2 (Lemma 2.1, Theorem 2), the two reviews [`r1-w-review-sol.md`](../phase56/r1-w-review-sol.md) and [`r1-w-recheck-sol.md`](../phase56/r1-w-recheck-sol.md), and the Lean file `NormalityChecker/Phase56ClassicalRecurrence.lean` lines 741–851. Method: (a) re-derive every step on paper; (b) write a fresh exact replay (Appendix A, no code shared with the Phase 56 verifier). The replay, for each instance `(b, s1, s2, L)`:

1. checks all hypotheses (`gcd(s1,s2)=1`, `gcd(s1 s2, b)=1`, `s_i ≥ 3`, `-1 ∈ ⟨b⟩ mod s_i`, `t_i ≥ 1`, `Q ≥ 2 max s_i`, `Q < q_i < bQ`);
2. checks Lemma 2.1 numerically: `(p_i m) mod q_i ≥ b+1` for **every** `1 ≤ m ≤ M_pp` with `b ∤ m` (this is the exact content of the empty bridge);
3. rebuilds the proof's bands with literal parameter choices, solves for the **fixed points of the composed affine return map** for the itineraries `(0)`, `(1)`, `(0,1)`, `(0,0,1)`, `(1,1,0)`, `(0,1,1,0,1)`, checks that each fixed point lies in the proof's `K_σ` bands at every return, and that `K_0 ∩ K_1 = ∅`, `K_σ ⊂ W̄`;
4. verifies that the resulting **rational periodic orbit** `x*` satisfies `m·T_b^n x* mod 1 ≥ 1/Q` for **all** `1 ≤ m ≤ M_pp` (multiples of `b` included) and **all** `n` of the full period, using an exact record-minimum (continued-fraction) routine for `min_{1≤m≤M}{m y}` that was cross-checked against brute force on 4,300 random cases; the same inequality is strict at every orbit point (no tie), which is exactly the condition that the mirrored orbit `1 − x*` avoids the end cylinder `[1−1/Q, 1)` of `(b−1)^L`.

A rational periodic orbit avoiding `F` for several itineraries is a necessary consequence of the horseshoe; combined with the paper argument that the two pulled-back bands are disjoint and each maps affinely onto `W̄`, it audits both the zone inequalities and the no-wrap claims. It is a `Finite certificate`, not a proof for all `L`.

### 1.2 Result of the replay

Run log: `python -I -B e1_audit.py` (42 passing instances over bases 2,3,4,5,7,8,9,16) and `python -B run_ratio.py` (16 passing high-ratio instances, `s_i/b^{r_i} > 0.85`, two values of `L` for each of the 8 bases); Appendix A has the code and its SHA-256. All instances `OK`, except two outputs that are expected and not failures: `b=3,(5,41),L=4` violates the hypothesis `Q ≥ 2 max s_i` (`81 < 82`, correctly rejected), and `b=4,(5,29),L=3` is the vacuous case `M_pp = −8` of the Neon remark.

| `b` | `(s1,s2)` | `L` run | `M_pp + 1` | `(M_pp+1)/b^{L+1}` | orbit lengths `N_0,N_1` |
| --- | --- | --- | --- | --- | --- |
| 2 | (3,5) | 4,5,6,7,8,10 | 17, 37, 77, 157, 317, 1277 | — | 17,19 … 27,29 |
| 2 | (27,29) | 6,7,8 | 79, 187, 403 | — | 69,87 |
| 2 | (59,61) | 7,8 | 175, 411 | — | 177,235 |
| 2 | (1019,1021) | 11,12 | 3055, 7131 | 0.746, 0.870 | 2037,3055 |
| 2 | (25,289) (Hensel `p^2`) | 10,11 | 1131, 2287 | — | 234,254 |
| 2 | (4093,4091) | 13,14 | 12271, 28635 | 0.749, 0.874 | 12273,16365 |
| 3 | (7,25), (25,79), (5,41) | 4–6 | 139…1651, 517, 1867, 323, 1097 | — | 39–167 |
| 3 | (727,2179) | 8,9 | 15271, 54529 | 0.776, 0.924 | 726,968 |
| 4 | (13,61), (17,257) | 4,5 / 6,7 | 649, 3145 / 3581, 16397 | — | 54–34 |
| 4 | (4093,1021) | 7,8 | 53065, 249097 | 0.810, 0.950 | 3324,5370 |
| 5 | (17,23), (13,313) | 3–5 / 5,6 | 333, 2033, 10533 / 6873, 39073 | — | 57–73, 18–34 |
| 5 | (3123,3122) | 6,7 | 65558, 377758 | 0.839, 0.967 | 1890,2928 |
| 7 | (5,1201) | 5,6 | 58819, 411913 | — | 26–34 |
| 7 | (2396,2393) | 5,6 | 102881, 806423 | 0.875, 0.979 | 4485,5083 |
| 8 | (5,17), (13,241) | 3–5 / 4,5 | 1053, 8669, 69597 / 4969, 51561 | — | 18–34 |
| 8 | (4093,4091) | 5,6 | 233173, 2065941 | 0.890, 0.985 | 8181,9545 |
| 9 | (41,17) | 3,4 | 1049, 12065 | — | 18–26 |
| 9 | (725,706) | 4,5 | 51386, 508874 | 0.870, 0.958 | 369,439 |
| 16 | (257,65537) | 6,7 | 15859697, 268435697 | 0.059, 0.063 (note $15859697 = Q - 917519$ at $L=6$) | 18–34 |
| 16 | (4001,3889) | 4,5 | 935569, 15869329 | 0.892, 0.946 | 618,868 |

The row `b = 2, (3,5), L = 4` reproduces the exact value `M_opt(2,4) = 17` of the catalogue (`M_pp + 1 = 17`), and the effective bounds in the table of `candidate-r` (`5/4·2^L − 3`, `27/16·2^L − 29`, `59/32·2^L − 61`, `1019/512·2^L − 1021`, `7/3·3^L − 50`, `25/9·3^L − 158`, `13/4·4^L − 183`, `17/5·5^L − 92`) were re-derived by hand from `q_i − (b−1)s_j` and agree with the replay at their first admissible `L`. Every lower value is `≤ b^{L+1}−b−1` and (for `b = 2`, `L ≤ 8`) `≤` the exact code-0 value `1,3,7,17,41,89,195,419` (e.g. `L = 8`: `411 ≤ 419`). Instances with composite `s_i` (`3123, 3122, 725, 706, 2396, 2393, …`) also pass: only `gcd`, `-1 ∈ ⟨b⟩` and the size window are used, never primality.

### 1.3 Verified details (all checked on paper and by replay)

1. **Bases.** The construction uses nothing about the factorisation of `b`: `b = 2,3,4,5,7,8,9,16` all pass (primes `b = 2,3,5,7`; prime powers `b = 4,8,9,16`; `e = 1` and `e ≥ 2`). The only places `b` enters are `b | q_i` (base-factor removal, `gcd(p_i, b) = 1`), `b^{P_i} ≥ 4` (`P_i ≥ 2`), and `q_i < bQ`.
2. **Primes `p_1 | b²+1`, `p_2 | b⁴+1`.** Odd prime divisors exist for every `b ≥ 2` (`b` even: both numbers odd and `> 1`; `b` odd: `(b²+1)/2 ≥ 5` and `(b⁴+1)/2 ≥ 41` are odd). `gcd(b²+1, b⁴+1) | 2` since `b⁴+1 ≡ 2 mod (b²+1)`, so `p_1 ≠ p_2`; both are coprime to `b`. Concretely (smallest odd prime factors): `b=2: 5, 17`; `3: 5, 41`; `4: 17, 257`; `5: 13, 313`; `7: 5, 1201`; `8: 5, 17`; `9: 41, 17`; `16: 257, 65537`; `ord_{p_1}(b) = 4`, `ord_{p_2}(b) = 8` in every case (script `hensel_check.py`, Appendix A).
3. **Hensel lifting.** If `p` is odd and `b^k ≡ −1 (mod p^a)` then `b^{kp} ≡ −1 (mod p^{a+1})`: the `j = 1` term is `p·p^a u`, every `j ≥ 2` term has valuation `≥ aj ≥ 2a ≥ a+1`, and oddness of `p` gives constant term `(−1)^p = −1`. So `−1 ∈ ⟨b⟩ mod p^a` with exponent `k p^{a−1}`; checked numerically for `a ≤ 6`, all eight bases and both primes. (`p = 2` would fail; neither prime is `2`.)
4. **Density step.** `log_b p ∉ ℚ` for `p ∤ b` (else `p^v = b^u`). Pigeonhole gives `a` with `‖a log_b p‖` arbitrarily small, nonzero; if the fractional part is small, multiples until just below `1` give `{a log_b p} ∈ (1−δ, 1)`, i.e. `(1−ε) b^r < p^a < b^r`. First `a` with ratio `> 0.99`: e.g. `b=2: (5^59, 17^80)`, `b=3: (5^43, 41^71)`, `b=5: (13^32, 313^391)`, `b=7: (5^214, 1201^59)`, `b=9: (41^71, 17^38)` — finite and independent of `L` (full list from `hensel_check.py`, bases other than 16; for `b = 16` the Hensel assertions ran but the density search for `257^a` (`log_16 257 = 2.0014...`, so `a` is of order 700) was stopped before completion). The high-ratio replay of 1.2 uses other `s_i` of ratio above 0.85 and does not need these powers. The constants `s_1, s_2` are fixed first, `L → ∞` afterwards, giving `liminf M_opt/b^{L+1} ≥ 1 − ε`.
5. **Size window.** `s_i < b^{r_i} ≤ b^{L−1}` gives `Q ≥ 2 s_i` and `t_i = L−r_i+1 ≥ 1` for `L > max r_i`; `q_i/Q = s_i/b^{r_i−1} ∈ (1, b)` strictly. `M_pp + 1 = min(q_1 − (b−1)s_2, q_2 − (b−1)s_1) > (1−ε)b^{L+1} − (b−1)max s_i`.
6. **Empty bridge (Lemma 2.1).** Re-derived: starts `j/m` left of `p_1/q_1` have `Δ = p_1 m − j q_1 ≥ 1`; `Δ ∈ {1..b−1}` forces `m = q_1 − Δ s_2 > M`; `Δ = b` forces `b | m`; so `Δ ≥ b+1` and the arc ends `≥ 1/(m q_1) ≥ η_1 = 1/(M q_1)` before `p_1/q_1` (strict, using `1/Q < b/q_1`). Replay: `(p_i m) mod q_i ≥ b+1` for all `m ≤ M_pp`, `b ∤ m`, for every instance (including `M_pp ≈ 2.7·10⁸` at `b = 16`). Arcs starting at or beyond `a_j/s_j` are outside the interval; no forbidden arc wraps (`j/m + 1/(mQ) < 1`).
7. **Left-neighbourhood zones.** I replaced the proof's two-case zone estimates by one uniform lemma: for reduced `ρ = u/d`, `2 ≤ d < Q`, `(ρ − μ_d, ρ) ∩ F = ∅` with `μ_d = (Q−d)/(d M Q)` (because `ρ − j/m ≥ 1/(dm)` for every start `j/m < ρ`, whether or not `d | m`). It covers Zone B (`d = s_i`, margin `> (c_i/2)·q_j/(q_j−1)` using `Q ≥ 2s_i`, `M < q_j`, which exceeds the proof's `1/(b s_i q_j)` for `b ≥ 2`) and Zone C (`d = q_i/b^k < Q`). This is a simplification, not a correction.
8. **Orbit connectivity.** `p_1 mod s_1 ≡ −s_2^{−1}`, `a_1 ≡ s_2^{−1} b^{−t_2} ≡ −γ_1 b^{−t_2}` (mod `s_1`), so `b^{h_1} ≡ −b^{−t_2}` has a solution because `−1 ∈ ⟨b⟩`; `γ_i = p_i mod s_i` is a unit, so `T_b^{t_i}(p_i/q_i)` and `a_i/s_i` lie in the same `⟨b⟩`-orbit inside the unit set `O_i` (note `O_i` need not be a single `⟨b⟩`-orbit as a whole, e.g. `ord_{1021}(2) = 340 < φ(1021) = 1020`, and the construction only uses the single coset containing `γ_i` and `a_i`); `P_i ≥ 2` (since `b^h ≡ −1 ≢ 1` for `s_i ≥ 3`). Replay found `h_1, h_2` for all instances.
9. **Bands and no-wrap.** With `c_1 = 1/(s_1 q_2)`, `c_2 = 1/(s_2 q_1)` and constraints `δ_i^+ < η_i`, `b^{t_i} δ_i^+ < μ_{q_i/b}`, `δ_i^+ ≤ c_j/q_i`, `R_i = b^{t_i+h_i}δ_i^+ ≤ c_i/4` (all satisfiable), `K_0, K_1 ⊂ W̄` and `K_0 ∩ K_1 = ∅` (needs only `P_1 ≥ 2`: `(c_1+δ_2^+) b^{−P_1} < c_1`). Every offset stays `< μ_d < 1/(dM) ≤ {ρ}`, so `T_b` acts on left-offsets as `ρ − ε ↦ {bρ} − bε` with no wrap through `0`; the orbit never approaches `0` or `1` since all base rationals have denominator `≥ 3`.
10. **Quantifier order.** `Theorem B` (`∃x ∀m ≤ M_pp`: never occurs) gives `M_opt(b,L) ≥ M_pp + 1`; `Theorem A` (`∀x,w ∃m`) gives `M_opt ≤ b^{L+1}−b−1`. The statements are compatible (`M_pp + 1 ≤ b^{L+1}−b−1` in every replayed instance) and neither implies the other. The lower construction proves the stronger "never occurs at any place `n ≥ 0`", which contains "at most finitely often".
11. **Endpoint cylinders.** `0^L` is the half-open cell `[0, 1/Q)` (forbidden arcs `[j/m, j/m+1/(mQ))`, including `j = 0`; the construction keeps the orbit away from `0`). `(b−1)^L` is the cell `[1−1/Q, 1)`: for irrational `y`, `{m(1−y)} = 1 − {my}` and `{my} ≠ 1/Q`, so `1 − x` avoids it; replay confirms strictness `min_m {m y_n} > 1/Q` at every orbit point (no tie). Upper side: Lean uses the open cell `(w/Q, (w+1)/Q)`, which contains neither `0` nor boundary rationals, so `w = 0` and `w = Q−1` need no special case.
12. **Vacuous case.** `M_pp ≤ 0` (e.g. `b=4, L=3, (5,29)`, `M_pp = −8`) gives `M_opt ≥ 1 ≥ M_pp + 1` trivially; the replay flags it separately.
13. **Lean statement (upper bound).** `exists_mul_word_recurrent_farey_sharp {b L w : ℕ} (hb : 2 ≤ b) (hL : 1 ≤ L) (hw : w < b ^ L) {x : ℝ} (hx : Irrational x) : ∃ m : ℕ, 0 < m ∧ m ≤ b * b ^ L - b - 1 ∧ m < b ^ (L + 1) ∧ ∃ᶠ n : ℕ in atTop, wordAt b L ((m : ℝ) * x) n = w`, with `wordAt b L y n = ⌊(b : ℝ)^L * shift b y n⌋₊`, `shift b y n = Int.fract ((b:ℝ)^n * y)` (`NormalityChecker/SimpleNormalityKernel.lean` lines 15, 65). So place `n = 0` is the first fractional digit block; `m` is chosen after `(b,L,w,x)`. The proof routes through `m ≤ M = b(Q−1)` and replaces `m = M` by `Q−1` using `wordAt_base_mul` (lines 742–747), i.e. it uses the base-factor removal only for the single value `M`, which is all that `M − 1 = b^{L+1}−b−1` needs.

### 1.4 Defects found (statement level; no mathematical gap)

1. **Berend–Boshernitzan Theorem 3.3 misdescribed in the Neon note.** `w1-w-wildcard-neon.md` §2 intro and §4 say Theorem 3.3 concerns "odd prime bases `b = p ≥ 5`". The printed Theorem 3.3 (p. 320) is: *Let `g ≥ 5` be an odd integer. Then `M(g,1) ≥ (3/2)(g−1)`.* (All odd `g ≥ 5`, prime or not; the proof shows it for prime `g` is the new case.) `R1-W-Recheck-Sol` already noted this; the note was not corrected. Wave IV should fix the wording wherever it is copied. `candidate-r` states the printed form.
2. **Bugeaud Theorem 8.13 does not contain B–B Theorems 3.1 and 3.3.** It states only `M(b,n) ≥ b^n − 1` and the `(1−ε)b^{n+1}` bound for non-prime-powers. The note's sentence "Bugeaud Theorem 8.13 and Szüsz–Volkmann also record refinements" over-reads both sources (see §2.3).
3. **The printed B–B question is an upper-bound question and was already answered for `b ≥ 3` by `GF-497`.** `GF-505`'s registry text "resolving Berend–Boshernitzan's question … across all bases `b ≥ 2` inside the Lean 4 kernel" is accurate as stated (the Phase 56 Lean theorem covers all `b ≥ 2` in one statement), but the *new* case is `b = 2` (binary cap `⌈16·2^L/7⌉−1` exceeded `2^{L+1}`); for `b ≥ 3` Phase 55's `b^{L+1}−1 < b^{L+1}` already settled `M < g^{k+1}`.
4. **Table coverage.** The `Table 1` bound `M_opt(2,L) ≥ 5/4·2^L − 3` is stated for `L ≥ 4`; at `L = 3` the hypothesis `Q ≥ 2 max(s_1,s_2) = 10` fails (`8 < 10`). Correct as stated in the note; flagged because the `candidate-r` table repeats the minimal `L`.

---

## 2. Primary-literature priority ledger

### 2.1 Sources and databases searched (every one, with outcome)

| # | Source / index | What was done | Outcome |
| --- | --- | --- | --- |
| 1 | Berend–Boshernitzan 1994, `matwbn.icm.edu.pl/ksiazki/aa/aa66/aa6642.pdf` | direct download | **HTTP 403 Forbidden** from this host; not circumvented |
| 2 | Berend–Boshernitzan 1994, `bibliotekanauki.pl/articles/1391624.pdf` (open copy of the same Acta Arith. 66 (1994) 315–322) | downloaded, text extracted (8 pp.) | read in full: Thm 1.1, Prop 3.1, Thms 3.1–3.3, Example 3.1, question on p. 320 |
| 3 | Mahler 1973 (Bull. Austral. Math. Soc. 8, 191–203), Cambridge Core | article page + PDF `S000497270004243Xa.pdf` | read in full (13 pp.): Theorems 1, 2 and eq. (13) |
| 4 | Bugeaud 2012, `staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf` (318 pp.) | text of pp. 185–188 (§8.6) and the reference list | read: Thm 8.11, Def 8.12, Thm 8.13, bibliography entries `[73] [74] [75] [469] [681]` |
| 5 | Volkmann, Oberwolfach Tagungsbericht 41/1982, `oda.mfo.de` handle 1061 | PDF p. 28 | read (scan OCR partly illegible, see §2.3) |
| 6 | zbMATH Open API (`api.zbmath.org`) | searches by title/author/`an:`; reviews of `Zbl 0815.11035`, `0822.11056`, `1391.11093`, `0492.10041`, `0806.11034`, `0248.10024` | records located; reviews read (S–V 1983 review text empty); **no reference-based "cited by" endpoint** (`rf:` returned 404) |
| 7 | OpenAlex (`api.openalex.org`) | `cites:` filters for B–B 1994 (`W1005730104`, 5 citers) and Mahler 1973 (`W2030348091`, 11 citers) | lists in §2.2 |
| 8 | Cambridge Core Crossref "cited by" panel for Mahler 1973 | read from the page | 6 citers (subset of OpenAlex's 11) |
| 9 | Semantic Scholar Graph API | DOI `10.2298/AADM180720014D` | title, venue, 2019, abstract (used in §3), `citationCount = 0` |
| 10 | Kra–Schmieding, arXiv:2611.05607v1 (3 Nov 2026) | PDF downloaded, text read (13 pp.) | no quantitative bound; recorded |
| 11 | Waldschmidt, arXiv:0908.4034 | PDF downloaded, relevant paragraph read | repeats Mahler `g^{2k+1}`, B–B `2g^{k+1}`, "cannot get better than `g^k−1`" (outdated lower bound) |
| 12 | `doiserbia.nb.rs` (Dubickas 2019 PDF, requested `#page=3`) | direct download locally and from Hail | **unreachable** (unable to connect locally; `curl` timed out from Hail); arXiv API also answered HTTP 429 once |
| 13 | General web search (`search_web`, 6 queries) | Szüsz–Volkmann, B–B citations, Dubickas | secondary AI summaries only; used for leads, **never as evidence** (two summaries contained wrong or garbled details) |
| 14 | MathSciNet | not accessible (subscription) | **not searched** |
| 15 | Google Scholar | not used (anti-bot) | **not searched** |
| 16 | Full texts of Meher–Senthil Kumar–Thangadurai (PAMS 2017), Thangadurai–Tripathi (2025), B–B 1995, Hong–Zheng 2024, Klee–Wagon, Alon–Peres | not downloaded | abstracts/reviews only |

### 2.2 The exact printed question and the closest published theorems

**Printed question (B–B 1994, p. 320, immediately after Example 3.1):** *"We do not know whether it is true in general that `M(g,k) < g^{k+1}`. However, except for the cases `g = 2` and `g = 3`, mentioned earlier, we never have `M(g,1) = g−1`. In view of Theorem 3.1 we have to prove this assertion only for prime `g`. The following theorem includes this case."* (Theorem 3.3 follows.) So the question is: **is `M(g,k) < g^{k+1}`?** — an upper-bound question, with `M(g,k)` the least `M` such that for **every** irrational `α` and **every** block `B` of length `k` some `m ≤ M` makes `B` occur infinitely often in `mα`. (§2 also records "It is obvious that `M(g,k)` cannot be divisible by `g`".)

| Source | Exact statement (quantifier order) | Relation to `M_opt(b,L) ≤ b^{L+1}−b−1` |
| --- | --- | --- |
| Mahler 1973, Thm 1 | `∀α ∀B (|B| = n) ∃X`, `1 ≤ X ≤ (g^n−1)(g^{n+1}−1) < g^{2n+1}`, `B` infinitely often in `Xα` | weaker (exponent `2n+1`) |
| Mahler 1973, Thm 2 | `∀α ∃X < g^{2(g^N+N−1)+1}` such that **every** `N`-block occurs infinitely often (de Bruijn word, `n = g^N+N−1`) — quantifier `∃X ∀B` | joint form; implied (with a better bound) by Cor. 1.1 of `candidate-r` |
| B–B 1994, Thm 1.1 | `∀α ∀B ∃m < 2g^{k+1}` | weaker by a factor 2 |
| B–B 1994, Prop 3.1 / Thm 3.1 / Thm 3.2 / Thm 3.3 | lower bounds `g^k−1`; `a(g^k−1)` (`a` proper divisor); `(1−ε)g^{k+1}` if `g` not a prime power; `M(g,1) ≥ (3/2)(g−1)` for odd `g ≥ 5` | lower side; leaves `g = p^e` at coefficient `1/p` |
| Bugeaud 2012, Thm 8.11 | `∀ξ ∀D (|D| = n) ∃m`, `1 ≤ m ≤ b^{n+1}+b^n−1` (`t = 1+1/b` in B–B's Case IV) | **does not reach `b^{n+1}`**; the closest published *upper* bound |
| Bugeaud 2012, Thm 8.13 | `M(b,n) ≥ b^n−1`; `≥ (1−ε)b^{n+1}` for `b` not a prime power | lower side only |
| Szüsz–Volkmann, J. reine angew. Math. 339 (1983) 199–206 | primary text **not read**; Volkmann's 1982 abstract: single `X ≤ C` such that each `N`-block (`N`-CEBIO) occurs infinitely often, Mahler's constant sharpened (digits of the new constant illegible in the scan; plausibly `12 g^{g^N+N}`), "counter-example shows `C_2` is close to best possible" | joint-multiplier variant (`∃X ∀B`), not the per-block quantifier |

### 2.3 Comparison conclusions

1. **The printed question is not answered below `b^{L+1}` by Mahler, B–B or Bugeaud.** Their upper bounds are `b^{2L+1}`, `2b^{L+1}`, `(b+1)b^L−1`, all `≥ b^{L+1}` (the last by exactly `b^L − 1`).
2. **Szüsz–Volkmann is dated 1983 (Crelle 339), not 1994.** The task text's "1994" matches a different paper by the same authors, *A combinatorial method for constructing normal numbers*, Forum Math. 6 (1994) 399–414 (`Zbl 0806.11034`), whose zbMATH review concerns Champernowne-type normal numbers and is unrelated to multiples of an irrational. Also in zbMATH: *On numbers with given digit distributions* (Arch. Math. 52, 1989) and *On Strassen's law of the iterated logarithm* (1982): unrelated.
3. **S–V (1983) addresses the single-multiplier variant, per the only text accessed.** If its main theorem is the `∃X ∀B` form, it is covered (with a stronger bound) by `candidate-r` Corollary 1.1; if the paper also contains a per-block bound, that is **unverified**. The Phase 56 note's phrase "Szüsz–Volkmann record refinements (with Volkmann's announcement addressing the single-multiplier-for-all-length-`L`-words variant)" is consistent with this reading but should not be cited for a per-block bound.
4. **Forward citations located (none states a bound below `b^{L+1}`; abstract/review-level except where noted).** B–B 1994 is cited by: B–B 1995 *Numbers with complicated decimal expansions* (Acta Math. Hungar. 66, 113–126; review: `M_g`-sets of admissible multipliers, block-complete sequences, continued-fraction analogue fails), Waldschmidt 2009 (text read: repeats `2g^{k+1}`), Meher–Senthil Kumar–Thangadurai 2017 (PAMS 145, 4607–4615; review: if a zero-block pattern has frequency `ν` in `α` then some `X ∈ {k,…,k+b}` gives frequency `≥ ν/(b+1)`; Mahler's `g^{2n+1}` quoted), Thangadurai–Tripathi 2025 (Proc. Math. Sci. 135; sequel locating `X`; secondary summary only), Kra–Schmieding arXiv:2611.05607 (3 Nov 2026; text read; multiplicative-syndetic generalisation, no quantitative bound). Mahler 1973 additionally: Alon–Peres 1992, Mahler 1982, Mendès France 1989, Hong–Zheng 2024 (function fields), Klee–Wagon 1997. The "Dot / Dubickas / Bugeaud" papers named in the task were searched for by author and title in zbMATH and OpenAlex; **no paper by an author named Dot was located**, and no Dubickas or later Bugeaud paper cites these two sources on the multiplier question (OpenAlex lists none).

### 2.4 Priority status (explicit)

- **Not established unconditionally.** In the sources actually read (Mahler 1973, B–B 1994, Bugeaud 2012, Kra–Schmieding 2026, Waldschmidt 2009, Volkmann's 1982 abstract, zbMATH/OpenAlex metadata) no published `M(b,L) < b^{L+1}` for `b = 2`, and no `M(b,L) ~ b^{L+1}` for primes and prime powers, was found. This is **not** a priority determination because (i) the Szüsz–Volkmann primary text is unread, (ii) MathSciNet and Google Scholar were not searched, (iii) the matwbn.icm.edu.pl primary copy returned 403 (the bibliotekanauki.pl copy of the same article was used), (iv) the full texts of the 2017/2025 citing papers and B–B 1995 are unread, and (v) a human library check has not been done.
- **Do not claim** that Theorem A or B is new in any submission-facing text until a human library check closes (i)–(v). `candidate-r-farey-multipliers-v1` says exactly this in its §5. Priority remains `Open`.
- **Scope of what was refuted/confirmed:** confirmed that the repository's statement of Theorems 1.1, 3.1–3.3 (B–B), 8.11, 8.13 (Bugeaud) and Mahler's Thm 1 is accurate except the Theorem 3.3 wording (§1.4.1).

---

## 3. Dubickas (2019) normalization audit for `candidate-p-quadratic-binary-digits-v4`

`candidate-p-quadratic-binary-digits-v4` was **not edited**. Findings for Wave III/IV:

### 3.1 What could and could not be verified of Dubickas

- **Bibliographic record (Semantic Scholar and OpenAlex):** A. Dubickas, *On the size of a restricted sumset with application to the binary expansion of `√d`*, Appl. Anal. Discrete Math. 13 (2019), 346–360, DOI `10.2298/AADM180720014D`.
- **Publisher abstract (read via Semantic Scholar metadata):** "For any `A ⊆ ℕ`, let `U(A,N)` be the number of its elements not exceeding `N`. Suppose that `A + A` has `V(A,N)` elements not exceeding `N`, where the elements in the sumset `A + A` are counted with multiplicities. We first prove a sharp inequality between the size of `U(A,N)` and that of `V(A,N)` which, for the upper limits `λ(A) = limsup U(A,N)N^{−1/2}` and `μ(A) = limsup V(A,N)N^{−1}`, implies a bound between `λ(A)²` and `4μ(A)/π` [the relation symbol is lost in the extracted abstract; I read it as `λ(A)² ≥ 4μ(A)/π`, the direction consistent with the application below, but this reading is unconfirmed]. Then, as an application, we show that, for any square-free integer `d > 1` and any `ε > 0`, there are infinitely many positive integers `N` such that at least `(√(8/π) − ε)√N` digits among the first `N` digits of the binary expansion of `√d` are equal to 1."
- **Therefore, in Dubickas's own normalization, the leading statement is a limsup of the *one-count divided by `√N`*: `limsup C₁(N;√d)/√N ≥ √(8/π) ≈ 1.59577`, with an `ε√N` loss at the sampled `N`.** The `4/π` comes from `λ² ≥ 4μ/π` and `μ ≥ 2` (ordered pairs `i + j` cover each integer about twice), `4·2/π = 8/π`. It is a **limsup** statement, for the **ones only**, for **`√d`, `d` square-free `> 1`** (the golden ratio is not in this family).
- **Not verified:** the PDF (`doiserbia.nb.rs`, `#page=3`) was unreachable from this host and from Hail (§2.1 row 12). Hence **Theorem 3's printed numbering, the page (p. 348), and the companion claim "eventual lower bound `C₁(N;√d) > √(2N) − 2`" cited in `candidate-p` v4 (`paper.tex` line 129) and `PRIORITY_AND_READINESS.md` line 7 were not independently re-verified here**; they remain as stated by those files. Only the limsup statement is confirmed (abstract level).

### 3.2 Distinguishing the leading coefficient from the Phase 56 overshoot (checked arithmetic)

- Baseline: `c = √(8/π) = 1.5957691…` (`candidate-p` v4 abstract, line 48, and §overshoot line 428 use exactly this `c`). Dubickas's theorem says infinitely often `C₁ ≥ (c − ε)√N`.
- Phase 56 `Paper proof` (zero external inputs, `candidate-p` §5.2 Theorem, lines 426–456): for `x = √2` or `φ`, `limsup (C₁(N;x) − c√N)/N^{1/10} ≥ (40√3)^{−4/5}/(6c·2^{3/5}) = 0.0023215… > 1/480 = 0.0020833…` (numerically re-evaluated here). This is a **second-order, additive `N^{1/10}` term above `c√N` along a subsequence**; it is not a change of the leading coefficient, not a liminf statement, and not a statement about zeros. It implies `limsup C₁/√N ≥ c` for `√2` and `φ` (so it reproves Dubickas's limsup for `√2` and extends it to `φ` without Ridout), and removes the `−ε√N` loss, but it does not improve the constant `√(8/π)`.
- Shift convention: Dubickas counts "the first `N` digits"; `candidate-p` counts the first `N` **fractional** places. The index shift is `O(log d)` and changes `C₁` by `O(1)` and `√N` by `O(N^{−1/2})`: irrelevant for the limsup and for the `N^{1/10}` term.
- Accuracy of the `candidate-p` v4 text: the Comparison paragraph (line 129) states Dubickas's constant correctly; the abstract and README call the quantity "a second-order bound"/"overshoot above its Abel-scale baseline" — accurate. **Suggested sentence for Wave III/IV** (Comparison paragraph): *"Dubickas's limit superior `√(8/π)` is a leading-order statement with a loss `ε√N`; the overshoot of §5.2 is an additive `N^{1/10}` gain above `√(8N/π)` along a subsequence, valid for `√2` and `φ`, and does not change `√(8/π)`."*

### 3.3 Lean statements: `10/23` (finite, unconditional) versus the `RidoutDyadic` application

Checked against the Lean source `NormalityChecker/Phase56Quadratic2320.lean`:

- `finite_additive_two_basis_23_20_unconditional (A : Finset ℕ) (n : ℕ) (hcover : ∀ m ≤ n, ∃ a ∈ A, ∃ b ∈ A, a + b = m) : ((n + 1 : ℕ) : ℝ) < (10 : ℝ) / 23 * ((A.card : ℝ) ^ 2 + 4 * (A.card : ℝ))` — **hypothesis only the covering condition; no Ridout, no analytic input.** (This is the `candidate-q` v4 Theorem A(i); `candidate-p` v4 does not state `10/23`.)
- `sqrt_two_binary_digits_strict_23_20 (hR : RidoutDyadic (Real.sqrt 2)) : ∀ e : ℕ, e < 2 → ∀ᶠ N : ℕ in atTop, Real.sqrt ((23 : ℝ) / 10) < (wordCount 2 1 (Real.sqrt 2) e N : ℝ) / Real.sqrt N`, and the identical statement for `golden_ratio_binary_digits_strict_23_20` with `RidoutDyadic goldenRatio` — **`RidoutDyadic` is a hypothesis** (not an axiom), for **both** digits `e < 2`, with `wordCount` counting digits `e` among starts `n < N` (first `N` fractional places).
- Relation of constants (normalization check): `β₂ > 23/20`, `κ(1) = 2` give `liminf C_e²/N ≥ 2·23/20 = 23/10` (`√(23/10) = 1.5165751…`), which is the reciprocal of `10/23`: `n+1 < (10/23)(k²+4k)` is `liminf k₂(n)²/n ≥ 23/10`. Both are *lower-order than* Dubickas's limsup `√(8/π)` and *below* the `candidate-p` strict liminf `√585561/500 = 1.5304392…` (a `Paper proof` with `Finite certificate`, Ridout as `External input`); `1.5165751 < 1.5304392 < 1.5957691`, consistent with `liminf ≤ limsup`.
- Accuracy of `candidate-p` v4: the abstract ("given the dyadic approximation estimate of Ridout. This is the sole arithmetic hypothesis in the formal statement"), §3 "The formal bound for the two named roots" (lines 320–330) and §6.2 bullet 1 (line 651) are **accurate**: both implications are `Kernel-verified`, the unconditional actual-digit statement is a `Lean-supported paper proof` (Ridout `External input`), and eventual strictness gives `liminf ≥ √(23/10)` while the strict-liminf and `√585561/500` statements are separate `Paper proof`s.

### 3.4 Findings for Wave III/IV on `candidate-p-quadratic-binary-digits-v4/paper.tex`

1. **Stale constant in §6.1 (lines 636–643).** The bulleted "Kernel-verified" list is the Phase 51 module list (`quadratic_binary_digits_strict_of_dyadic`, `sqrt_two_binary_digits_strict_of_dyadic`, …, threshold `√(21798/10000) > 1.476414`) and the closing paragraph (line 643) calls "both digits of `√2` satisfy `liminf C_e/√N > 1.476414`" **the** unconditional statement. This is true but superseded: add `sqrt_two_binary_digits_strict_23_20`, `golden_ratio_binary_digits_strict_23_20` (threshold `√(23/10) > 1.516575`) to §6.1 and update line 643, or the headline numbers in §6.1 and the abstract disagree.
2. **Leading-term wording** (suggested sentence in §3.2 above) — no error, clarity improvement.
3. **Dubickas details** (`√(2N) − 2`, "Theorem 3", "p. 348") need a primary-text confirmation by whoever has library access (§3.1); only the limsup `√(8/π)` was confirmed from the publisher abstract.
4. **`10/23` cross-reference.** If Wave III wants it, cite candidate Q v4 Theorem A(i) and the declaration `finite_additive_two_basis_23_20_unconditional` (unconditional) next to the `RidoutDyadic`-conditional digit theorems, to make the contrast explicit.
5. No inconsistency found between `candidate-p` v4's `1.516575`, `1.530439`, `√(8/π) > 1.5957` and the recomputed values (`1.5165751`, `1.5304392`, `1.5957691`); `(40√3)^{−4/5}/(6c·2^{3/5}) = 0.0023215 > 1/480`.

---

## 4. The draft: `papers/candidate-r-farey-multipliers-v1`

- **Files:** `paper.tex` (SHA-256 `58a1be7b0dbc3cfc274caadc7dc942a037caeb21418ba8f297d1a573711ccdda`), `references.bib` (`b3c6930653d631adac8df7acbbd8702390e07caf179380910a634205261b10df`), `paper.pdf` (`26a7c5ce3a76f30d3eb206447e3c56e4deb30ac734f6012348e29bf32b5a8c58`, 10 pages, US Letter).
- **Layout:** the house style of `candidate-p/q` v4 (article class, `amsmath/amsthm`, `hyperref`, `\evidence{}` small-caps labels, status notice box); self-contained (author block inlined, no `byline.tex`); `\bibliographystyle{plain}`; no custom macro beyond `\evidence`, `\lean`, six short math shortcuts.
- **Build record (Hail only, no WSL):** fresh directory `/tmp/e1paper`, `export PATH=/home/eldernos/.TinyTeX/bin/x86_64-linux:$PATH SOURCE_DATE_EPOCH=1796601600 FORCE_SOURCE_DATE=1 TZ=UTC`, `latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=… paper.tex` (the command of `papers/build.sh`). Result: exit `0`; `grep -c Warning paper.log = 0`; `Overfull|Underfull = 0`; `undefined = 0`; BibTeX warnings `0`; 10 pages, 612×792 pt. Two early drafts had one overfull display (52.7 pt) and three underfull table cells; both were fixed before the final run. (The `Package microtype Info: Character 029 is missing` lines are informational, not warnings.)
- **Content map:** Theorem A (`Kernel-verified`, Lean signature quoted; paper proof in §2); Theorem B (`Paper proof`, §3, effective table); Theorem C (`Paper proof`, exact binary trapping `2Q−2`, `b(Q−2)+1`); Theorem D (`Finite certificate`: binary table through `L = 6`, code-0 through `L = 8`, `M_opt(4,1) = 6 > 3 = M_opt(2,2)`); Corollary (`Lean-supported paper proof`: joint multiplier `b^{b^N+N}−b−1` via a de Bruijn word, the single-multiplier form of Mahler's Theorem 2); literature ledger with explicit unresolved priority; evidence ledger.
- **Mathematical choices made in the write-up** (all re-verified in §1): left-offset coordinates; one uniform left-neighbourhood lemma; the trapping definition via components of the open set `𝔅_M` (as in the repaired Neon note) with `M ≥ Q` built in; the explicit parameter inequalities `(small)` in §3. `Theorem C` is stated as a statement about the Farey mechanism, not about `M_opt`.

### Hand-off checklist for Wave III/IV

1. A human check of the two claims in `candidate-r` that rest only on text I could not read: the Sz\"usz–Volkmann paper (§2.3.3) and the Dubickas `√(2N) − 2` bound (cited only in `candidate-p`).
2. Correct "odd prime bases" to "odd integers `g ≥ 5`" for B–B Theorem 3.3 wherever the Neon note's wording was reused.
3. Keep priority `Open` in any registry or README text that mentions `GF-505` until the library checks in §2.4 are done; note that the question after Example 3.1 was already settled for `b ≥ 3` by `GF-497`.
4. If wanted, promote the independent replay of Appendix A to `scripts/` (not done; owned-path restriction). It runs in about 100 s for the main set and about 8 min for the high-ratio set.
5. `paper.pdf` was built once with the TinyTeX toolchain on Hail; Wave III should rebuild it with the standard `papers/build.sh` receipt path if the PDF is to be listed.

---

## Appendix A — independent replay scripts (exact; standard library only)

SHA-256 of `e1_audit.py`: `833d70a08b32a5222a9b8d9b2d5feab58d80bd0eadb7b8ec348df85fae1be810`; of `run_ratio.py`: `9930031e2443ec88643ae15951dbf84dcd1e55b723b65d7794aff80fd0d5a2cb`. Run as `python -I -B e1_audit.py [b]` (instances of §1.2, optional base filter) and `python -B run_ratio.py` (after saving both files in one directory). The `Hensel/prime` table of §1.3 item 2 came from a 40-line script computing `factor(b²+1)`, `factor(b⁴+1)`, asserting `b^{k p^{a−1}} ≡ −1 (mod p^a)` for `a ≤ 6` and listing the first `a` with `p^a/b^r > 0.99`.

### A.1 `e1_audit.py`

```python
#!/usr/bin/env python3
"""Independent exact audit of the Ping-Pong Farey Bridge lower construction (GF-505).

Written from the proof text only (notes/phase56/w1-w-wildcard-neon.md section 2), NOT from
scripts/phase56_w1_w_neon.py.  Exact integer/Fraction arithmetic only.

For each instance (b, s1, s2, L):
  * check all hypotheses of Theorem 2(1);
  * check Lemma 2.1 numerically: (p_i * m) mod q_i >= b+1 for every 1<=m<=M_pp, b does not divide m;
  * build the explicit bands of the proof, compute the fixed point eps* of several itineraries
    omega of the composed affine return map, and verify that the *rational periodic orbit*
    of x* = a1/s1 - eps* never enters [0,1/Q) after multiplication by ANY m <= M_pp
    (checked with a continued-fraction record-minimum routine, cross-checked vs brute force);
  * also verify the mirrored orbit 1-x* avoids [1-1/Q,1).
"""
import sys, random
from fractions import Fraction as Fr
from math import gcd


def min_frac_num(u, den, M):
    """min over 1<=m<=M of (m*u mod den), exact (0 if some m gives 0)."""
    u %= den
    if u == 0:
        return 0
    mA, a = 1, u              # right neighbour of 0: index, distance*den
    mB, b = 1, den - u        # left neighbour of 0
    while mA + mB <= M:
        if a > b:
            k = min((a - 1) // b, (M - mA) // mB)
            if k <= 0:
                break
            a -= k * b
            mA += k * mB
            if a == 0:
                return 0
        elif b > a:
            k = min((b - 1) // a, (M - mB) // mA)
            if k <= 0:
                break
            b -= k * a
            mB += k * mA
        else:
            return 0  # a == b -> f(mA+mB) == 0
    return a


def selftest_minfrac():
    rnd = random.Random(12345)
    for _ in range(4000):
        den = rnd.randrange(2, 400)
        u = rnd.randrange(0, den)
        M = rnd.randrange(1, 300)
        naive = min((m * u) % den for m in range(1, M + 1))
        got = min_frac_num(u, den, M)
        assert naive == got, (u, den, M, naive, got)
    for _ in range(300):
        den = rnd.randrange(10 ** 6, 10 ** 12)
        u = rnd.randrange(0, den)
        M = rnd.randrange(1, 3000)
        naive = min((m * u) % den for m in range(1, M + 1))
        assert naive == min_frac_num(u, den, M)
    print("min_frac self-test OK")


def order(b, s):
    x, k = b % s, 1
    while x != 1:
        x = x * b % s
        k += 1
    return k


def audit(b, s1, s2, L, itins, verbose=True):
    Q = b ** L
    assert gcd(s1, s2) == 1 and gcd(s1 * s2, b) == 1 and s1 >= 3 and s2 >= 3
    r = []
    for s in (s1, s2):
        ri = 1
        while not (b ** (ri - 1) < s < b ** ri):
            ri += 1
        r.append(ri)
    r1, r2 = r
    t1, t2 = L - r1 + 1, L - r2 + 1
    assert t1 >= 1 and t2 >= 1 and Q >= 2 * max(s1, s2)
    q1, q2 = s1 * b ** t1, s2 * b ** t2
    assert Q < q1 < b * Q and Q < q2 < b * Q
    P1, P2 = order(b, s1), order(b, s2)
    # -1 in <b>
    def find_h(s, target, P):
        x = 1
        for h in range(P):
            if x == target % s:
                return h
            x = x * b % s
        return None
    assert find_h(s1, -1, P1) is not None and find_h(s2, -1, P2) is not None
    M = min(q1 - (b - 1) * s2, q2 - (b - 1) * s1) - 1
    if M < 1:
        return "vacuous(M<=0)", M
    a2 = pow(q1, -1, s2); p1 = (a2 * q1 - 1) // s2
    a1 = pow(q2, -1, s1); p2 = (a1 * q2 - 1) // s1
    assert a2 * q1 - s2 * p1 == 1 and a1 * q2 - s1 * p2 == 1
    assert 0 < a2 < s2 and 0 < a1 < s1 and 0 < p1 < q1 and 0 < p2 < q2
    assert gcd(p1, q1) == 1 and gcd(p2, q2) == 1
    # Lemma 2.1 numerical check
    for m in range(1, M + 1):
        if m % b == 0:
            continue
        assert (p1 * m) % q1 >= b + 1, ("lemma2.1 fails idx1", m)
        assert (p2 * m) % q2 >= b + 1, ("lemma2.1 fails idx2", m)
    # orbit connectivity
    c1, c2 = p1 % s1, p2 % s2
    assert c1 and c2 and gcd(c1, s1) == 1 and gcd(c2, s2) == 1
    h1 = None
    x = c1 % s1
    for h in range(P1):
        if x == a1:
            h1 = h
            break
        x = x * b % s1
    h2 = None
    x = c2 % s2
    for h in range(P2):
        if x == a2:
            h2 = h
            break
        x = x * b % s2
    assert h1 is not None and h2 is not None, "orbit connectivity fails"
    # parameters (literal from proof)
    eta1, eta2 = Fr(1, M * q1), Fr(1, M * q2)
    dmax1, dmax2 = q1 // b, q2 // b
    delta1 = min(Fr(Q - dmax1, M * dmax1 * Q), Fr(Q - 1, M * Q))
    delta2 = min(Fr(Q - dmax2, M * dmax2 * Q), Fr(Q - 1, M * Q))
    marg2 = min(Fr(Q - s2, M * s2 * Q), Fr(Q - 1, M * Q))
    marg1 = min(Fr(Q - s1, M * s1 * Q), Fr(Q - 1, M * Q))
    assert marg2 > Fr(1, b * s2 * q1) and marg1 > Fr(1, b * s1 * q2)
    zeta2 = (marg2 - Fr(1, b * s2 * q1)) / 2
    zeta1 = (marg1 - Fr(1, b * s1 * q2)) / 2
    d1p = min(eta1, delta1, zeta2, Fr(1, 2 * b * s2 * q1)) / 2
    d2p = min(eta2, delta2, zeta1, Fr(1, 2 * b * s1 * q2)) / 2
    # R1 = b^(t1+h1) d1p <= 1/(2 b s1 q2), R2 = b^(t2+h2) d2p <= 1/(2 b s2 q1)
    d1p = min(d1p, Fr(1, 2 * b * s1 * q2) / b ** (t1 + h1))
    d2p = min(d2p, Fr(1, 2 * b * s2 * q1) / b ** (t2 + h2))
    R1, R2 = b ** (t1 + h1) * d1p, b ** (t2 + h2) * d2p
    cA, cB = Fr(1, s1 * q2), Fr(1, s2 * q1)   # c, c'
    m1 = 1
    while (cA + d2p) / b ** (m1 * P1) > R1:
        m1 += 1
    m2 = 1
    while (cB + d1p) / b ** (m2 * P2) > R2:
        m2 += 1
    d2m = Fr(1, 2 * s2 * q1) / b ** (m2 * P2 + t2 + h2)
    d1m = Fr(1, 2 * s1 * q2) / b ** ((m1 + 1) * P1 + t1 + h1)
    assert d2m < d2p and d1m < d1p
    Ns = [(m1 + s) * P1 + t2 + h2 + m2 * P2 + t1 + h1 for s in (0, 1)]
    Wlo, Whi = b ** (t1 + h1) * d1m, R1     # eps-range of W-bar (eps = a1/s1 - x)
    # K_sigma disjointness in eps
    Klo = [(cA + d2m) / b ** ((m1 + s) * P1) for s in (0, 1)]
    Khi = [(cA + d2p) / b ** ((m1 + s) * P1) for s in (0, 1)]
    assert Khi[1] < Klo[0], "K0,K1 not disjoint"
    for s in (0, 1):
        assert Wlo <= Klo[s] and Khi[s] <= Whi, "K_sigma not inside W-bar"

    def G(sig, eps):
        return b ** (t1 + h1) * (b ** (m2 * P2 + t2 + h2) * (b ** ((m1 + sig) * P1) * eps - cA) - cB)

    res = []
    for om in itins:
        # composed affine map via evaluating at 0 and 1
        f0 = Fr(0)
        for sg in om:
            f0 = G(sg, f0)
        f1 = Fr(1)
        for sg in om:
            f1 = G(sg, f1)
        A = f1 - f0
        Bc = f0
        eps = Bc / (1 - A)
        # follow itinerary and check band containment at every return
        e = eps
        for sg in om:
            assert Klo[sg] <= e <= Khi[sg], ("eps not in K_sigma", om, sg)
            e = G(sg, e)
        assert e == eps
        x = Fr(a1, s1) - eps
        assert 0 < x < 1
        num, den = x.numerator, x.denominator
        assert gcd(den, b) == 1
        Ntot = sum(Ns[sg] for sg in om)
        assert (num * b ** Ntot - num) % den == 0
        yn = num % den
        worst = None
        for n in range(Ntot):
            f = min_frac_num(yn, den, M)
            if f * Q < den:
                return "FAIL orbit", (om, n)
            worst = f if worst is None or f * 1 < worst else worst
            # mirrored word (b-1)^L: orbit of 1-x* is (den - yn)/den
            # mirror (b-1)^L: 1-y avoids [1-1/Q,1) iff min_m {m y} > 1/Q (strict).
            # For rational test points equality f*Q==den is flagged separately.
            if f * Q == den:
                return "TIE (f*Q==den; mirror word not strictly avoided at this rational point)", (om, n)
            yn = yn * b % den
        res.append((om, Ntot, float(Fr(worst, den) * Q)))
    info = dict(b=b, s=(s1, s2), L=L, Q=Q, q=(q1, q2), M_pp=M, lower=M + 1, P=(P1, P2), h=(h1, h2),
                m=(m1, m2), N=Ns, orbits=res)
    return "OK", info


INST = [
    # (b, s1, s2, [L...])
    (2, 3, 5, [4, 5, 6, 7, 8, 10]),
    (2, 27, 29, [6, 7, 8]),
    (2, 59, 61, [7, 8]),
    (2, 1019, 1021, [11, 12]),
    (2, 25, 289, [10, 11]),
    (3, 7, 25, [4, 5, 6]),
    (3, 25, 79, [5, 6]),
    (3, 5, 41, [4, 5, 6]),
    (4, 13, 61, [4, 5]),
    (4, 17, 257, [6, 7]),
    (4, 5, 29, [3]),   # vacuous example from Neon Remark (M_pp=-8)
    (5, 17, 23, [3, 4, 5]),
    (5, 13, 313, [5, 6]),
    (7, 5, 1201, [5, 6]),
    (8, 5, 17, [3, 4, 5]),
    (8, 13, 241, [4, 5]),
    (9, 41, 17, [3, 4]),
    (16, 257, 65537, [6, 7]),
]
ITINS = [(0,), (1,), (0, 1), (0, 0, 1), (1, 1, 0), (0, 1, 1, 0, 1)]

if __name__ == "__main__":
    selftest_minfrac()
    only = None
    if len(sys.argv) > 1:
        only = int(sys.argv[1])
    allok = True
    for (b, s1, s2, Ls) in INST:
        if only is not None and b != only:
            continue
        for L in Ls:
            try:
                st, info = audit(b, s1, s2, L, ITINS)
            except AssertionError as ex:
                st, info = "ASSERT", repr(ex)
            if st == "OK":
                print("OK  b=%d (s1,s2)=(%d,%d) L=%d  M_pp=%d  lower=M_pp+1=%d  Q=%d  N=%s  norbits=%d" % (
                    b, s1, s2, L, info['M_pp'], info['lower'], info['Q'], info['N'], len(info['orbits'])), flush=True)
            else:
                allok = allok and st.startswith("vacuous")
                print(st, b, s1, s2, L, info, flush=True)
    print("ALL OK" if allok else "SOME FAILURES")
```

### A.2 `run_ratio.py` (high-ratio instances, all eight bases)

```python
import sys
sys.argv=['x']
from e1_audit import audit, ITINS, order
from math import gcd
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def has_m1(b,s):
    x=1
    for _ in range(order(b,s)):
        if x==(s-1): return True
        x=x*b%s
    return False
def ratio_r(b,s):
    r=1
    while not (b**(r-1)<s<b**r): r+=1
    return s/b**r, r
out=[]
for b in (2,3,4,5,7,8,9,16):
    cands=[]
    for s in range(3,6000):
        if gcd(s,b)!=1: continue
        # prime powers of odd primes only (matches proof), allow any s satisfying hypotheses
        if not has_m1(b,s): continue
        rt,r=ratio_r(b,s)
        if rt>0.85: cands.append((rt,s,r))
    cands.sort(reverse=True)
    pick=None
    for i in range(len(cands)):
        for j in range(i+1,len(cands)):
            if gcd(cands[i][1],cands[j][1])==1 and cands[i][1]!=cands[j][1]:
                pick=(cands[i],cands[j]); break
        if pick: break
    print('b=',b,'top cands',cands[:6],'pick',pick, flush=True)
    if not pick: continue
    (r1,s1,rr1),(r2,s2,rr2)=pick
    for L in (max(rr1,rr2)+1, max(rr1,rr2)+2):
        if b**L>5*10**6: continue
        try:
            st,info=audit(b,s1,s2,L,ITINS)
        except AssertionError as ex:
            st,info='ASSERT',repr(ex)
        if st=='OK':
            print('  OK b=%d s=(%d,%d) L=%d M_pp=%d lower=%d  lower/b^(L+1)=%.4f N=%s'%(b,s1,s2,L,info['M_pp'],info['lower'],info['lower']/b**(L+1),info['N']), flush=True)
        else:
            print('  ',st,b,s1,s2,L,info, flush=True)
```

### A.3 `hensel_check.py` (prime choices, Hensel lifts, density)

```python
from math import gcd, log
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def ordm(b,m):
    x=b%m;k=1
    while x!=1: x=x*b%m;k+=1
    return k
for b in (2,3,4,5,7,8,9,16):
    n1,n2=b*b+1,b**4+1
    f1,f2=factor(n1),factor(n2)
    p1=min(p for p in f1 if p%2==1); p2=min(p for p in f2 if p%2==1)
    assert gcd(p1,p2)==1 and gcd(p1*p2,b)==1 and p1!=p2
    row=[b,n1,sorted(f1),n2,sorted(f2),p1,p2]
    ok=True; hs=[]
    for p,k0 in ((p1,2),(p2,4)):
        assert pow(b,k0,p)==p-1
        for a in range(1,7):
            m=p**a
            h=k0*p**(a-1)
            assert pow(b,h,m)==m-1, (b,p,a)
        hs.append(ordm(b,p))
    # density check: smallest a with frac(a log_b p) in (1-0.01,1) -> p^a / b^r > 0.99
    out=[]
    for p in (p1,p2):
        a=1
        while True:
            r=1
            while b**r<=p**a: r+=1
            if p**a/b**r>0.99: break
            a+=1
        out.append((p,a,r,round(p**a/b**r,4)))
    print(row,'Hensel a<=6 OK; ord_p(b)=',hs,'; first a with ratio>0.99:',out)
```
