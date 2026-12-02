# Phase 39 R2 cross-provider adversarial review: Lambert Wave I (Sol tracks AD, B, C)

Reviewer: Claude Sonnet 5.5 (High), `R2-Sonnet`. Authors under review: GPT-6.2 Sol (`W1-AD-Sol`, `W1-B-Sol`, `W1-C-Sol`). Repository base: `7d9607c`.

**Scope disclaimer.** Cross-provider AI review is not independent human peer review. "No Critical finding" means that one model, re-deriving the arguments and re-running the scripts, found no fatal error. It does not mean the results are refereed. Evidence labels below keep `Paper proof`, `Finite certificate`, `External input` (inherited Phase 34/36/37/38 theorems) and `Open` separate. Finite digit statistics are finite measurements only.

Reviewed files (none was edited; only this file is added):

- `notes/phase39/w1-critical-squarefree-sol.md` with `scripts/phase39_critical_squarefree_sol.py` (Track AD).
- `notes/phase39/w1-ordinary-lambert-sol.md` with `scripts/phase39_ordinary_lambert_sol.py` (Track B).
- `notes/phase39/w1-signed-lambert-sol.md` with `scripts/phase39_signed_lambert_sol.py` (Track C).

Inherited files consulted: Phase 36 §2.3 (retained-count comparison), Phase 37 ordinary/squarefree modules, Phase 38 `w3-lambert-exploitation-sol.md` and its selector, GF-135 in `notes/phase34/marked-lambert.md`, GF-209 in `docs/results.md`.

---

## 0. Verdict

| Target | Critical | Moderate | Minor | Verdict |
|---|---:|---:|---:|---|
| W1-AD-Sol: critical `E*(2)`, `D⁺ ≤ 1 − 968·10⁻⁹`, `f₀₁⁻, f₁₀⁻ ≥ 484·10⁻⁹`, raw holes/piles, `10^g1` | 0 | 1 | 5 | **Accept with repairs.** Every ledger value reproduces and the crossing budget is two-sided. The gap is labelling of inherited inputs. |
| W1-B-Sol: `D⁺(E(4)) ≤ 0.874018518`, `D⁺(E(8)) ≤ 0.815685117`, `D⁺(E(16)) ≤ 0.797686552`, carry mean | 0 | 1 | 5 | **Accept with repairs.** Occupancy has no double counting. The sub-0.80 conclusion rests on one cutoff choice that the note does not isolate. |
| W1-C-Sol: Halász phases, weighted NAF bases 64/128, `f₀⁻ ≥ 0.500169014` at `k = 16` | 0 | 2 | 4 | **Accept with repairs.** The `k = 16` margin is `1.69·10⁻⁴` and needs three new ingredients at once. The Halász/selector step is prose-level. |
| **Total** | **0** | **4** | **14** | **All three: accept with repairs.** |

**No Critical finding.** All three scripts exit 0 under `python -B`, every printed number matches its note, and zero-float arithmetic holds dynamically (§1).

---

## 1. Reproduction

From the worktree root:

```
python -B scripts/phase39_critical_squarefree_sol.py   # exit 0, ~0.2 s
python -B scripts/phase39_ordinary_lambert_sol.py      # exit 0, ~14 s
python -B scripts/phase39_signed_lambert_sol.py        # exit 0, ~24 s
```

### Printed numbers versus the notes

| Track | Quantity | Script output | Match |
|---|---|---|---|
| AD | mixed-word floors at 8080 / 44080 | 11353/31250000, 2671131/62500000 | ✓ |
| AD | discrepancy gap; each transition frequency | ≥ 121/125000000; ≥ 121/250000000 (= 484·10⁻⁹) | ✓ |
| AD | raw holes / piles / excess above 128 | ≥ 46577/10⁹; ≥ 191/10⁹; ≤ 22223/10⁹ | ✓ |
| AD | carry error at 75559408 / 100745840 | < 13/1000 / < 9/1000 | ✓ |
| B | `D⁺(E(8))`, `D⁺(E(16))` | ≤ 0.815685117; ≤ 0.797686552 | ✓ |
| B | `E(4)` carry-mean enclosure | [3.245·10⁻¹⁸, 0.645875130] | ✓ |
| B | periodic comparator brackets | T = 21: 0.794643304; T = 22: 0.801136587 | ✓ |
| C | block floors, radix 64 / 128 | 49/160, 119/384 | ✓ |
| C | `f₀` at ordinary `k = 16` | ≥ 0.500169014 | ✓ |

### Zero-float check

- AD: the script's strict AST audit rejects float literals, calls and true division of ints. Confirmed.
- B and C: the in-script audit forbids only float literals and float constructors (8 modules, 8 sources). An `int / int` would produce a float and pass that audit (findings B-m4, C-m3). I loaded each audited module through an AST transformer that raises on any `/` with two integer operands and replayed both scripts. Neither raised. Zero floats and exact rationals confirmed dynamically. My helper was a one-off in the session scratchpad and is not committed.

---

## 2. Track AD: critical `E*(2)`

### 2.1 Probes

| Probe | Result |
|---|---|
| Does `e(q,b) = 2^{q−b−1}` bound `S_v` above and below? | Yes. The Taylor form `(q ln 2)^{b+1}/(b+1)!` is two-sided because the crossing event is monotone in the omitted displacement; the lower direction uses the reverse inclusion with the same budget. I re-derived both directions. |
| Cauchy–Schwarz polynomials at `v = 8000` (δ ≥ 0.00036), `v = 44000` (δ ≥ 0.0427)? | Valid. Independent error-propagated evaluation, Touchard expansion, minus raw error `2^{−11}`: 0.001453 at `v = 8000` and 0.04554 at `v = 44000`. Both exceed the claimed δ with wide slack. |
| `D⁺(E*(2);2) ≤ 1 − 968·10⁻⁹` and `f₀₁⁻, f₁₀⁻ ≥ 484·10⁻⁹` follow? | Yes. The gap 121/125000000 = 968·10⁻⁹ and each transition frequency is half of it. |
| Carry truncation `< 0.013` at 75,559,408 and `< 0.009` at 100,745,840 | Reproduced. Both use the constant-word mass at the stated width plus the 80-digit guard. Rounded in the safe direction. |
| Raw hole `> 0.0000465`, raw pile `> 190·10⁻⁹`, `10^g1` `> 253·10⁻⁹` | Reproduced (46577/10⁹, 191/10⁹). The decimals are floors of the printed rationals, so they are airtight. |
| Fourth-moment trial scheme (spacing `v+b`, guard `G = 80`) | Multiplicity coefficients re-derived. The recovery bound `ε_W ≤ 2^{−W} + 2^{h−W} + P̄(0^h)` is applied with the right `h` at each width. |
| Pile theorem second-moment step, `B = 2^b` | Correct. |

### 2.2 Findings

**AD-M1 (Moderate). Inherited inputs are not labelled as `External input`.** The retained-count comparison (Phase 36 §2.3, Phase 38 §2.1) requires `rγ + (2a+5)β < 1` strictly with `γ = 1/(8r)`, `a ≥ 64r + 128`. The note applies it at `v = 8000` and `v = 44000` but does not print the slack of the exponent condition at those parameters, and the GF-135 marking lemma is invoked without a dependency line. I checked the condition independently and it holds at both parameter sets. *Repair:* add a table with `r`, `a`, `β`, and `1 − (rγ + (2a+5)β)` at each width, and label the dependencies `External input: Phase 36 §2.3, GF-135`.

**AD-m1 (Minor).** The one-sided budget is stated as a single formula. *Repair:* state the two inclusions separately (lower crossing, upper crossing).

**AD-m2 (Minor).** The note calls the carry bounds "airtight" but they depend on the 80-digit guard. *Repair:* name `guard_bound` and its value (about `1.7·10⁻⁴`) in the prose.

**AD-m3 (Minor).** Script output "1 distinct blocks of width …" is ungrammatical, and the frequencies `2^{−3169126500570573503741758013444}` are not human-readable. *Repair:* print the exponent in scientific notation.

**AD-m4 (Minor).** The finite measurement at `N = 65536` (mean carry 7209/16384) sits beside proved lines. *Repair:* prefix it `Finite measurement only`.

**AD-m5 (Minor).** The registry entry for the new `D⁺ < 1` bound should cite objective 3 and claim no benchmark-constant status change. *Repair:* confirm that no `BC-xx` status edit accompanies the result.

---

## 3. Track B: ordinary `E(2^k)`

### 3.1 Probes

| Probe | Result |
|---|---|
| Union-of-intervals occupancy: double counting or quadratic loss? | None. Footprints `F_a` are unions on the circle, and the robust set `A_a = ∩(F_a + w)` is intersected, not summed. The alternating-sign void polynomials are exact. |
| `D⁺(E(4)) ≤ 0.874018518` | Reproduced against periodic `D_T = max_a(a/T − (2^{a−1}−1)/(2^T−1))`. |
| `D⁺(E(8)) ≤ 0.815685117` | Reproduced. Bracketing periods T = 24: 0.812500056, T = 25: 0.817500027. |
| `D⁺(E(16)) ≤ 0.797686552` (below 0.80) | Reproduced. Bracketing T = 21: 0.794643305, T = 22: 0.801136587. See B-M1. |
| `E(4)` carry-mean enclosure [3.245·10⁻¹⁸, 0.645875130] | Rigorous. The deficit 0.169558 to the high/low separation exceeds the width-16 carry plus residue-tail threshold 0.169226 (residue threshold 63489). |
| Source-disjoint pairing, `K = 17`, `v = 4`, `A²/(vB)` | Correct. |

### 3.2 Independent sensitivity sweep (modulus and cutoff)

I recomputed the final `D⁺` bound for different footprint moduli and cutoff sets `u`:

| k | Modulus | Cutoffs | `D⁺` bound | Width |
|---|---|---|---:|---:|
| 2 | 128 | (115,120,125,135) | 0.874018517 | 12 |
| 2 | 128 | (135) | 0.874502085 | 12 |
| 3 | 128 | (115,120,125,135) | 0.815685117 | 10 |
| 3 | 128 | (135) | 0.816637796 | 10 |
| 4 | 32 | (115,120,125,135) | 0.797722083 | 9 |
| 4 | 128 | (115,120,125,135) | 0.797686552 | 9 |
| 4 | 128 | (135) | 0.800958604 | 10 |
| 4 | 128 | (200) | 0.805585237 | 10 |

The modulus matters at most `3.6·10⁻⁵` (mod 32 versus mod 128 at `k = 4`). The sub-0.80 result for `E(16)` is carried by the `u = 115` cutoff at width 9. With only `u = 135` the bound is 0.80096 and the claim fails.

### 3.3 Findings

**B-M1 (Moderate). The `E(16) < 0.80` conclusion depends on the `u = 115` cutoff, which the note presents as one of four sweep values.** The mod-128 union footprints, which the note emphasises, contribute at most `3.6·10⁻⁵`. The admissibility of `u = 115` (exponent slack in the Phase 36/38 comparison) is the real hypothesis. I checked that the condition holds at both `u = 115` and `u = 135`, but the note does not print it. *Repair:* print the exponent slack at `u = 115` next to the table; state that the 0.80 barrier is crossed because of `u = 115`, not because of the modulus; add the sensitivity table above.

**B-m1 (Minor).** The lower end 3.245·10⁻¹⁸ of the `E(4)` carry-mean enclosure is numerically vacuous. *Repair:* say that only the upper end is used.

**B-m2 (Minor).** The note displays 21-digit decimals for the lower end. *Repair:* quote the exact rational.

**B-m3 (Minor).** The resolution of the Dickman-type one-source CDF grid is not stated in the prose. *Repair:* state it and the rounding direction.

**B-m4 (Minor).** The in-script audit forbids only float literals and calls, so an `int/int` division would go unflagged (§1). *Repair:* extend `audit()` to reject `ast.Div` unless an operand is a `Fraction`, as AD already does.

**B-m5 (Minor).** The finite measurement block (65536 cuts, multiplicities, horizon sums) is printed in the same stream as certificates. *Repair:* prefix it `Finite measurement only` in the note.

---

## 4. Track C: signed `E₊(2^k)`

### 4.1 Probes

| Probe | Result |
|---|---|
| Halász application, least-bit phases mod ℓ: all `t`, `t = 0`, caps removed | Structure correct: the Halász mean-value bound is applied to non-principal characters, the principal case is handled by the Phase 38 selector, and cap removal is monotone. Stated in prose, not as a lemma (C-M2). |
| Weighted periodic NAF `w_{i+1} ≤ 2w_i`, bases 64 and 128 | I rebuilt the two-state free-end block-floor DP independently. Floors **49/160** (base 64) and **119/384** (base 128) match the note and `check_radices`. Unweighted floors at ℓ = 6, 7, 8 are 19/64, 135/448, 313/1024. |
| Mark-3 saving `w_i + min(w_{i+1}, w_{i+2})` | Correct. The pair-penalty inequalities `2P/(1−A) + 2z ≥ 1` and `P/(A(1−A)) + z/(1−A) ≥ 1` hold on all sampled feasible points, with minimum exactly 1 at the extremal cases. |
| Simple nonnormality in every base `2^ℓ`, `ℓ ≥ 6` | Follows from the 64/128 floors and the monotone base-change step. Cost bounds 0.299789 (64) and 0.300487 (128) lie below the uniform value. |
| Marked three-tag descent, `f₀⁻ ≥ 0.500169014` at `k = 16` | Reproduced. Binary simple nonnormality of `E₊(2^k)` for all `k ≥ 16` then follows from the monotone family. |

### 4.2 Ablation of the `k = 16` ingredients

The margin over 1/2 is `1.69·10⁻⁴`. I removed each new ingredient in turn and recomputed the bound. It must stay at or above 0.500169014 to be certified.

| Configuration | Bound | Shortfall below 1/2 |
|---|---:|---:|
| Full (as submitted) | 0.500169015 | none (certified) |
| No anchor-shift (`anchor_mark_masses` empty) | 0.498927150 | 1.07·10⁻³ |
| No marked companion (Phase 38 `companion`) | 0.499947735 | 5.2·10⁻⁵ |
| No mixed-profile loss | 0.493467687 | 6.5·10⁻³ |
| No anchor-shift and no mixed loss | 0.492225822 | 7.8·10⁻³ |

All three ingredients are necessary; removing any one drops the bound below 1/2.

### 4.3 Findings

**C-M1 (Moderate). The `k = 16` result has margin `1.69·10⁻⁴` and requires all three new ingredients simultaneously.** The arithmetic is exact and I found no error, but the result is only as strong as the weakest of anchor-shift, marked companion and mixed-profile loss. A transcription fault in any one would silently flip the conclusion. *Repair:* include the ablation table in the note; label the result `Paper proof with exact finite certificate (margin 1.69·10⁻⁴)`; add an independent unit test for each of the three ledgers.

**C-M2 (Moderate). The Halász/selector step is prose-level.** The three sub-cases (all `t`, `t = 0`, removal of caps) are asserted with references to the Phase 38 machinery rather than stated as a lemma with hypotheses and the exact constant. Scope is therefore `Paper proof (sketch-level at this step)`. *Repair:* add a lemma "least-bit phase equidistribution mod ℓ" stating the character-sum bound, the principal-character contribution and the cap-removal inequality, each with the constant used by the script.

**C-m1 (Minor).** The registry (GF-209) classifies `E₊(2^k)` for `k ≥ 17`. The new result extends this to `k ≥ 16`. *Repair:* update GF-209 (or register a new identifier) when the note is merged; never reuse a permanent identifier for a changed statement.

**C-m2 (Minor).** The squarefree `k = 14` line (`f₀ ≥ 0.491506362`, gap 0.008493638) is below 1/2 and proves no nonnormality. *Repair:* state this explicitly so it is not read as a result.

**C-m3 (Minor).** The in-script audit covers float literals and calls only (§1). *Repair:* as B-m4.

**C-m4 (Minor).** The pair-penalty inequalities have equality at extremal points, but the note shows only the inequality. *Repair:* record the equality cases, since they are the tight ones.

---

## 5. Independent checks I ran

| Check | Outcome |
|---|---|
| Rebuilt the weighted-NAF block-floor DP (bases 32, 64, 128) | Floors 19/64, 49/160, 119/384 match |
| Recomputed `D_T` for T = 21, 22, 24, 25, 33, 34, 42, 43 | Brackets in the note reproduce |
| Cauchy–Schwarz with error propagation (`v = 8000`, `44000`) | 0.001453, 0.04554 after raw error; both above the claimed δ |
| Sensitivity sweep on modulus/cutoff for B | §3.2 |
| Ablation of the three `k = 16` ingredients for C | §4.2 |
| Pair-penalty inequality stress test | Minimum = 1 at extremal points |
| Phase 37 transducer replay | Model enclosures reproduce |
| Dynamic division guard on B and C | No float or `int/int` division |

None of these helper scripts is committed. All were run from the session scratchpad.

---

## 6. Findings index

| ID | Track | Severity | One-line repair |
|---|---|---|---|
| AD-M1 | AD | Moderate | Print exponent slack; label `External input` |
| AD-m1…m5 | AD | Minor | Two inclusions; name guard; readable exponents; label finite block; confirm no `BC` edit |
| B-M1 | B | Moderate | Isolate and print `u = 115` slack; add sensitivity table |
| B-m1…m5 | B | Minor | Drop vacuous lower end; rational; grid statement; extend audit; label finite block |
| C-M1 | C | Moderate | Ablation table; unit test per ingredient; margin label |
| C-M2 | C | Moderate | State the Halász/selector lemma explicitly |
| C-m1…m4 | C | Minor | Update GF-209; flag `k = 14`; extend audit; record equality cases |

**Counts: Critical 0; Moderate 4; Minor 14.** (AD 0/1/5, B 0/1/5, C 0/2/4.)

Cross-provider AI review is not independent human peer review.
