# Phase 42 Wave II cross-provider Lean 4 audit `R8-Lean-Sonnet`: `W2-Lean-Sol`

Reviewer: Claude Sonnet 5.5. Base: `5cca79f` ("Formalize Phase 42 arithmetic optimization certificates") on `t3/phase42-r8-lean-audit`, branched from `research/phase-42-arithmetic-optimization`. Author of the reviewed work: `gpt-6.2-sol xhigh`.

Reviewed: [ArithmeticOptimization.lean](../../NormalityChecker/ArithmeticOptimization.lean) (1309 lines, 65 public theorems, 25 private theorems), [NormalityChecker.lean](../../NormalityChecker.lean) (one added `public import`), [NormalityChecker/Audit.lean](../../NormalityChecker/Audit.lean) (106 lines), and their interaction with [Audit.lean](../../Audit.lean), [scripts/verify.sh](../../scripts/verify.sh) and [scripts/portal.py](../../scripts/portal.py). Wave I sources used for statement fidelity: [w1-rep-search-sol.md](w1-rep-search-sol.md), [w1-partitions-gemini.md](w1-partitions-gemini.md), [w1-intrinsic-transfer-gemini.md](w1-intrinsic-transfer-gemini.md), [w1-wildcard-astra.md](w1-wildcard-astra.md), and the earlier reviews R1b, R2, R3.

**Scope statement.** This is a cross-provider AI review. It is **not independent human peer review**. It changes no `.lean`, registry, benchmark, portal or manuscript file. Line numbers refer to the files as committed at `5cca79f`. "Kernel-verified" below refers to Lean's kernel on Hail; it is a property of the Lean statement, not of the surrounding paper claim.

## Verdict

**Sound with repairs.**

- The Lean development is sound: it builds, contains no `sorry`/`sorryAx`, and every one of the 65 public theorems (and all 115 audited public declarations) depends only on `propext`, `Classical.choice`, `Quot.sound` (a subset for five of them). `leanchecker` replays the module cleanly. No theorem is degenerate, sign-flipped or off by one. Every certificate I recomputed independently in exact arithmetic matches the Lean statement, including the 264-column dual for `band191_infeasible`.
- One **Critical** integration defect: `NormalityChecker/Audit.lean` is not built by `lake build` and makes the `scripts/verify.sh` kernel-replay loop abort. It is gate-breaking but has no soundness consequence, and the repair is mechanical.
- Three **Moderate** statement/scope findings: the two full-head "zero valuation" theorems state less than their proofs establish and are vacuous at head 0; `theta_seven_order_two_exclusion` is a pure counting lemma not tied to the theta clock; the two rate theorems are numerical lemmas detached from the 24-node and 13-node identities. A fourth Moderate finding concerns Wave IV's Audit/portal integration.
- Nine **Minor** findings (documentation, scope notes, small strengthening opportunities).

| Severity | Count | IDs |
|---|---|---|
| Critical | 1 | C1 |
| Moderate | 4 | M1–M4 |
| Minor | 9 | m1–m9 |

## 1. Independent Hail verification

Hail only (host alias `hail`); no WSL.

**Setup.** `/tmp/phase42-r8-lean-audit` was a `git clone` of `~/phase38-full-gate` (HEAD `b4c8865`, Lean `v4.36.0`, Mathlib `fc4f59e`). `.lake/build` was copied and `.lake/packages` symlinked to the existing Mathlib packages. The three scope files were copied in from this worktree; SHA-256 matched on both sides:

```text
e1be0adb…015294c  NormalityChecker.lean
d5e21aba…eaf4     NormalityChecker/ArithmeticOptimization.lean
2bc43e4b…6e3f63e  NormalityChecker/Audit.lean
```

`git diff --stat b4c8865 5cca79f -- NormalityChecker NormalityChecker.lean Audit.lean lakefile.toml lean-toolchain lake-manifest.json` shows exactly these three files changed (1416 insertions), so the clone's Lean tree equals `5cca79f` for every Lean input. The root `Audit.lean` is byte-identical at both commits.

| Step | Command | Result |
|---|---|---|
| Build | `lake build NormalityChecker.ArithmeticOptimization NormalityChecker` | `Build completed successfully (8870 jobs)`; `ArithmeticOptimization` 28 s, root 1.5 s; no warnings or errors |
| New audit | `lake env lean NormalityChecker/Audit.lean` | exit 0; 65 `#print axioms` records for the 65 public theorems, 0 occurrences of `sorry`; `Audited 115 public declarations from ArithmeticOptimization.` |
| Root audit | `lake env lean Audit.lean` | exit 0 (5 s); `Auditing 3604 public declarations.`; 0 `sorryAx`; 78 output lines mention `ArithmeticOptimization` |
| Replay, module | `lake env leanchecker NormalityChecker.ArithmeticOptimization` | exit 0, no output |
| Replay, root | `lake env lean --stdin` with `import LeanChecker` and ``#eval replayFromImports `NormalityChecker`` | exit 0, no output, 3.5 s (the run is quiet and fast; it is the same invocation as `verify.sh:32-35`, and I rely on the per-module replay above for the stronger statement) |
| Replay, new audit module | `lake env leanchecker NormalityChecker.Audit` | **exit 1: `uncaught exception: Could not find any oleans for: NormalityChecker.Audit`** (see C1) |

**Axiom census of the 65 public theorems** (parsed from the `#print axioms` output, and the set of 65 printed names equals the set of 65 `^theorem` declarations in the source):

- 60 depend on `[propext, Classical.choice, Quot.sound]`;
- `adelic_split` (470), `octal_cyclic_carry` (1254), `quaternary_cyclic_carry` (1258) depend on `[propext]` only;
- `stern_even` (946), `theta_seven_forcing_period` (1176) depend on `[propext, Quot.sound]`;
- none depends on `Lean.ofReduceBool`, `Lean.trustCompiler` or any user axiom. The `decide +kernel` certificates therefore rest on kernel evaluation only, not on `native_decide`.

**Independent exact re-check of the mathematical content.** I wrote a standalone Python script that parses the numeric tables directly from the Lean source and re-checks every statement with `fractions.Fraction` and big integers (it ran on Hail; it is not committed, to keep the deliverable to this one file). All checks passed:

- all four log identities `∏(1+x_i)^{a_i}` equal 2, 2, 2, 2¹⁶; all five moment statements; the 24-node second moment is nonzero (note claim, not in Lean); crossing precision `2¹²⁰|x|^h ≤ 1` on each of 13 rows; clearing budget `max h·log₂(den) = 192`, attained; the 24-node maximum `k·h = 22`; `1/14 + (4/7)ln 2 = 0.46751267…`, `1/12 + (3/5)ln 2 = 0.49922164…`;
- alphabet: **an independent enumeration** (all `x = ±j/2^k`, `h ∈ {24,10}`, `1 ≤ k ≤ ⌊191/h⌋`, `j` odd, `2¹²⁰ j^h ≤ 2^{kh}`) gives exactly the 264 nodes of `band191List` (8 nodes at `h = 24`, 256 at `h = 10`);
- dual: for **every one** of the 264 nodes, `Σ_p w_p·v_p(2^k + j) = 882k + 1280·top` with `w_p` the listed dual (258 nonzero prime weights; 15 numerator primes such as 311, 389, 631 are outside the support and correctly carry weight 0); target pairing `w_2 = 882`; top coefficient `−1280/882 = −640/441`, matching the note's value;
- the three group sums: reduced denominators are exactly `2^88`, `2^163`, `2^702`; the Lean hex numerators equal the exact numerators and are odd; max index and max binary depth `n + v₂(n)` both equal 91, 171, 715;
- brute force: `two_term_dyadic_criterion` on all 6241 pairs `1 ≤ a,b < 80`; `15 ∤ 2^E+1`; `p ≡ 7 (8)` primes `< 400`; Stern recurrences and `H(n) mod 4 ≠ 3` for `n ≤ 65536`; the primitive-root trio on 155 triples `(b,d,k)`; both theta-seven periodicity and 42-step closure for all `a ∈ ZMod 7`, `h < 8`; mark-one clamp on a 13×13×17 grid; both carry tables; **24,000 full-head cells** (`S ≤ 40`, `w ∈ [S, S+300)`, both bases) are nonzero and not divisible by `p`.

**Cleanup.** `/tmp/phase42-r8-lean-audit` and the staging directory `/tmp/phase42-r8-in` were removed (the symlinked `.lake/packages` was removed link-only; `~/phase38-full-gate` is unchanged: same `git status`, nine packages intact, no `NormalityChecker/Audit.lean` or `Audit.olean` left behind). Two other `/tmp/phase42-*` directories on Hail belong to other sessions and were not touched.

## 2. Findings

### Critical

**C1. `NormalityChecker/Audit.lean` aborts the `scripts/verify.sh` replay loop** ([verify.sh:25-29](../../scripts/verify.sh#L25), [NormalityChecker/Audit.lean:1](../../NormalityChecker/Audit.lean#L1)).
`verify.sh` runs `lake build` (default target: library `NormalityChecker`, `lakefile.toml` declares one `lean_lib` with the default glob, i.e. the root and its transitive imports), then replays `find NormalityChecker -type f -name '*.lean'` with `set -euo pipefail`. `NormalityChecker/Audit.lean` imports `ArithmeticOptimization` but nothing imports it, so no `.olean` exists. Hail evidence: of 302 files under `NormalityChecker/`, exactly one (`NormalityChecker/Audit`) has no `.olean` after the default build, and `lake env leanchecker NormalityChecker.Audit` exits 1 with `Could not find any oleans for: NormalityChecker.Audit`. The first such failure ends the script before the root `replayFromImports` and the later Python checks run. (A later explicit `lake build NormalityChecker.Audit` succeeds and prints the audit messages, so the file itself is fine; only its placement is wrong.)
No soundness impact. It is a hard blocker for the Wave IV gate.
**Repair (preferred).** Delete `NormalityChecker/Audit.lean` and merge its contents into root `Audit.lean` (see M4). **Alternative.** Move it out of the `NormalityChecker/` tree (for example `scripts/audit_phase42.lean`) and add `lake env lean scripts/audit_phase42.lean` to `verify.sh`. Do not make `NormalityChecker.lean` import it: that would put a `run_cmd` audit module inside the library.

### Moderate

**M1. The two full-head "zero valuation" theorems are weaker than what their proofs establish, and are vacuous at head 0** ([binary_full_head_zero_valuation, 634-654](../../NormalityChecker/ArithmeticOptimization.lean#L634); [ternary_full_head_zero_valuation, 657-678](../../NormalityChecker/ArithmeticOptimization.lean#L657)).
The conclusion is `(normalizedHead …).natAbs.factorization p = 0`. In Lean `Nat.factorization 0 p = 0`, so the statement is true whenever the head integer is `0`, although the paper's valuation of `0` is `+∞`. The proofs actually establish `¬ (p : ℤ) ∣ normalizedHead …` (lines 638-640, 662-664 reduce to a nonzero residue in `ZMod p`) and then discard it. Wave I (w1-intrinsic-transfer-gemini B4.1, B4.2, and R1b "B4.2 zero valuation is exact") needs `Z_w ∈ ℤ \ {0}` and `v_p(Z_w) = 0`, i.e. `A(0,S) = 0`; the exported statement alone gives neither nonvanishing nor "unit". My finite check found no counterexample (24,000 cells nonzero and `p`-free), so this is a statement-strength defect, not a falsehood.
**Repair.** Restate as `¬ (p : ℤ) ∣ normalizedHead …` (and add `≠ 0` as a corollary), keeping the present form as a one-line corollary. The change is a two-line edit at the point where `rw` already reaches that goal. Docstrings should also say that the theorems cover the full head `K = 0`, `1 ≤ S ≤ w`, with any `D` coprime to `p` that is a multiple of every retained `m` (strictly more general than `D = lcm`).

**M2. `theta_seven_order_two_exclusion` is a bare counting lemma and does not mention the theta clock** ([1165-1169](../../NormalityChecker/ArithmeticOptimization.lean#L1165)).
The type is `∀ word : Fin 42 × Fin 3 → Fin 4, ¬ ∃ c, ∀ i, #{j | word j = i} = c`. It is true and non-vacuous, but its only link to "Jacobi square increments at denominator seven" is the cardinality `42 · 3 = 126 ≢ 0 (mod 4)`. `thetaSevenIncrement` (1173) appears in no hypothesis. The comment "independent of the endpoint convention" is true only because any `word` is allowed. The theorem therefore does not prove that no two-bit word of the actual theta head table is uniform; it proves that no function on a 126-element set is. The needed bridge (the table has 126 sites, and the word is a function of the table) is paper-level.
**Repair.** Rename to a neutral name (for example `no_four_bin_uniform_of_126_sites`) or restate over the table built from `thetaSevenIncrement`. In the registry label the theta claim `Lean-supported paper proof`, not `Kernel-verified`.

**M3. The rate theorems are numerical lemmas detached from the identities they are named for** ([log_twenty_four_rate, 113-116](../../NormalityChecker/ArithmeticOptimization.lean#L113); [log_crossing_rate, 118-119](../../NormalityChecker/ArithmeticOptimization.lean#L118)).
Both are real-number inequalities in `ln 2` with no reference to `logRows24`, `logRowsCrossing` or any denominator. The statements are correct (0.467512… `< 1/2`; 0.499221… `< 1/2`; `1/14 < 1/10`; `4/7 < 3/5`), but the claims that these are the `(ρ, δ)` rates of the 24-node and 13-node identities (precision slope 14, odd mass 1 nat per iteration, depth 22; `limsup ln den(2^{14n} S_n)/(14n)`) are not formalized; they depend on PNT (External input) and the paper argument. The third conjunct is checked only on literals. Nothing in Lean states that the second 24-node moment is nonzero, that no proper subpacket has product 1, or that the Taylor remainder is positive.
**Repair.** Rename or docstring the theorems as "numerical bounds used by the rate deduction". In the registry, the kernel-verified part is the exact identity, the vanishing top moments, and these inequalities; the asymptotic rates remain `Paper proof` (+ `External input` for PNT) and must not be labelled `Kernel-verified`.

**M4. Wave IV integration of the Audit files** ([Audit.lean:5-215, 218-1457](../../Audit.lean#L5); [portal.py:1494-1504](../../scripts/portal.py#L1494)).
Root `Audit.lean` already sweeps every non-private `theorem` in any `NormalityChecker*` module reachable from `import NormalityChecker` (line 1448), so the 65 new theorems are mechanically axiom-audited today (the root output contains 78 `ArithmeticOptimization` lines; the 13 extras are compiler-generated structure and equation lemmas such as `LogRow.mk.injEq`, `stern.eq_1`, plus one local instance). But three gaps remain:
1. The Phase 41 convention prints each registered declaration with `#print axioms` (203 such lines at root level, last at 215); Phase 42's 65 prints live only in the unreachable file of C1.
2. The root sweep includes `defnInfo` only for `ArithmeticSynthesis` (line 1449). The new file's definitions are audited only by the `run_cmd` of `NormalityChecker/Audit.lean` (115 declarations); they are protected transitively when used by an audited theorem, but not directly.
3. `portal.py` checks that each principal registry entry's main declaration label occurs in root `Audit.lean` or in a `papers/*/[Cc]heck.lean`. It never reads `NormalityChecker/Audit.lean`. Any registry entry whose `lean[0]` names an `ArithmeticOptimization` declaration will therefore raise a warning ("not in Audit.lean or a paper check file") even though the declaration is audited elsewhere.
**Recommendation.** See Section 4.

### Minor

- **m1. `band191_infeasible`: scope, not fidelity** ([335-354](../../NormalityChecker/ArithmeticOptimization.lean#L335)). The statement is faithful: `hv` is exactly `Σ_i a_i v_p(1+x_i) = v_p(2)` for every `p ∈ ℕ` (composite `p` give `0 = 0`), `ht` is exactly `R(t) = 0` on `(12,24]` (the first moment of the `h = 24` group), and the alphabet and the `−640/441` top weight match [w1-rep-search-sol.md line 130](w1-rep-search-sol.md#L130). The omitted `(10,12]` row has dual weight 0, so omitting it only strengthens the theorem. What Lean does **not** state, and the registry must label `Paper proof`/`Finite certificate`: (i) monotonicity "every smaller budget gives a subset"; (ii) sharpness at 192 (finite Python certificate; Lean has only the 13-node row data, the product `2^16`, the moments, and the schedule certificate, and does not assert that those rows lie in a 192-alphabet); (iii) that the whole statement is about the dyadic alphabet only.
- **m2. The alphabet fidelity is a composition of two theorems** ([142-145](../../NormalityChecker/ArithmeticOptimization.lean#L142), [171-172](../../NormalityChecker/ArithmeticOptimization.lean#L171)). `band191_alphabet_mem` plus `band191_precision_iff` jointly say "node ∈ alphabet ↔ `k h ≤ 191 ∧ 2¹²⁰ |j|^h ≤ 2^{kh} ∧ j` odd", but no single theorem states it. I verified the composition independently (see §1). A one-line corollary would prevent a reader from having to reassemble it.
- **m3. `log_crossing_schedule_certificate` uses `Nat.log 2 den`** ([94-98](../../NormalityChecker/ArithmeticOptimization.lean#L94)), which equals binary depth only for power-of-two denominators (true for all 13 rows; verified). It asserts precision `≥ 120` per row, not "exact `κ = 120`"; equality is attained by `−1/4096` at `h = 10` but not stated.
- **m4. `group*_denominator_drop` express `M_G` as `group.sup id`** ([704-721](../../NormalityChecker/ArithmeticOptimization.lean#L704)) (the maximum index), and the trailing `88 < 91`, `171 - 163 = 8`, `715 - 702 = 13` are literal arithmetic. Fidelity holds: the sets equal `G_91`, `G_171`, `G_715` in [w1-partitions-gemini.md:231-233](w1-partitions-gemini.md#L231); the denominators are exactly `2^88`, `2^163`, `2^702`; and the maximum binary depth `n + v₂(n)` equals the maximum index in each set, so `M_G` is unambiguous. The theorems claim nothing about the groups being valid positive dyadic partition blocks; that is the paper's role. `group171`/`group715` lack docstrings (the `group91` docstring is hard to parse: "refutes the lower bound of its maximum index on the reduced binary denominator position").
- **m5. 29 of 65 public theorems have no docstring** (`log_twenty_four_product`, `log_height_*`, `band191_alphabet_card`, `stern_even`, `octal_cyclic_carry` and 23 others). The README directory is generated from docstrings; add one-line docstrings that say what the theorem is used for.
- **m6. `kernel_coset_sum_zero`** ([682-688](../../NormalityChecker/ArithmeticOptimization.lean#L682)) is the abstract geometric-sum lemma for a field `K`; the hypothesis `ζ ≠ 1` is where the paper's "primitive additive frequency" enters, and that bridge is not formalized. Fine as a lemma; do not register it as the kernel-vanishing theorem itself.
- **m7. `carry_saving_ge_modulus`** ([1264-1267](../../NormalityChecker/ArithmeticOptimization.lean#L1264)) is vacuous for `B ≤ 1` (modulus 0 forces `old = new`, contradicting `new < old`); harmless. **`block_flux_power_bound`** ([1284-1305](../../NormalityChecker/ArithmeticOptimization.lean#L1284)) is a generic inequality with constant `2^p` (true; `2^{p-1}` suffices for `p ≥ 1`) and has no link to block counts, which belong to `block_count_boundary_flux` (1271). **`octal_cyclic_carry` / `quaternary_cyclic_carry`** check the tables `[1,2,4]`, `[6,5,3]`, `[1,2]`, `[2,1]` that the file itself defines (1248-1252); fidelity depends on those definitions matching the paper's price vectors (they are the complements `7−·`, `3−·` of the positive tables).
- **m8. Hypotheses are not inconsistent anywhere I tested; one quantifier is worth a comment.** `band191_infeasible` quantifies `hv` over all `p : ℕ`; `Nat.factorization` is 0 off the primes, so this is harmless, but the docstring should say so. `unit_bank_generation` (884) takes `[NeZero q]` and a unit of full order; the lifting to prime powers is in `unit_order_prime_lift` (866), and their composition (the "bank" claim in the paper) is paper-level.
- **m9. `NormalityChecker/Audit.lean`'s `run_cmd` skips private and internal names** (lines 90-106), so the 25 private theorems (including the `decide +kernel` replay `band191_replay`, 291) are not audited individually. Each public theorem that uses one carries its dependencies, so the exposure is nil today; a future private theorem that no public theorem uses would escape.

## 3. Theorem-by-theorem table (all 65 public theorems)

Legend: **F** = faithful and non-vacuous as stated; **F\*** = faithful, with a scope note (finding in parentheses); **W** = statement weaker than its proof or than the note (finding). "Hail" = the theorem builds and its `#print axioms` is within the allowlist (all 65 do; the three-axiom entries are not repeated). "Indep." = independently re-checked in exact arithmetic or by brute force (§1).

### Logarithms (lines 63-119)

| # | Theorem (line) | What Lean states | Verdict |
|---|---|---|---|
| 1 | `log_twenty_four_product` (64) | `∏ (1+x_i)^{a_i} = 2` over the 24 rows of the note's table (rows match the note's table 1-for-1) | F; Indep. |
| 2 | `log_height_342_product` (67) | same for the 10-row table; max `|a| = 342` | F; Indep. |
| 3 | `log_height_264_product` (70) | same for the 13-row table; max `|a| = 264` | F; Indep. |
| 4 | `log_crossing_product` (76) | product `= 2^16` (all weights ×16) for the 13-row crossing table | F; Indep. |
| 5 | `log_twenty_four_top_moment` (79) | `Σ_{cutoff=2} a x = 0`: `R(t) = 0` on `(1,2]` | F\* (M3: second moment, positivity not stated); Indep. |
| 6 | `log_height_342_top_moment` (82) | same for the 10-row table | F; Indep. |
| 7 | `log_height_264_top_moment` (85) | same for the 13-row table | F; Indep. |
| 8 | `log_crossing_top_moments` (89) | `Σ_{cutoff=24} a x^j = 0` for `j = 1, 2`; correct for ratio `24/10 ∈ (2,3]` | F; Indep. |
| 9 | `log_crossing_schedule_certificate` (94) | per row `2^120 |x|^h ≤ 1` and `max h·⌊log₂ den⌋ = 192` | F\* (m3); Indep. |
| 10 | `gaussian_arctan_product` (100) | `(3+i)(7+i) = 10(2+i)` | F |
| 11 | `arctan_half_addition` (104) | `arctan(1/2) = arctan(1/3) + arctan(1/7)` | F |
| 12 | `log_two_rational_upper` (110) | `ln 2 < 693148/10⁶` (from Mathlib's `log_two_lt_d9`) | F; Indep. |
| 13 | `log_twenty_four_rate` (113) | `1/14 + (4/7)ln 2 < 1/2 ∧ 1/14 < 1/10 ∧ 4/7 < 3/5` | **W/F\*** (M3: numerical lemma only); Indep. |
| 14 | `log_crossing_rate` (118) | `1/12 + (3/5)ln 2 < 1/2` | **W/F\*** (M3); Indep. (margin 7.8×10⁻⁴) |

### Clearing-budget dual certificate (lines 123-356)

| # | Theorem (line) | What Lean states | Verdict |
|---|---|---|---|
| 15 | `band191_alphabet_card` (139) | the unpruned alphabet has 264 nodes | F; Indep. (independent enumeration) |
| 16 | `band191_alphabet_mem` (142) | membership ↔ `h ∈ {24,10}`, `k h ≤ 191`, `120/h ≤ k`, `j` odd, `|j| ≤ 2^{k−120/h}` | F\* (m2) |
| 17 | `band191_precision_iff` (171) | `2¹²⁰ j^h ≤ (2^k)^h ↔ 120/h ≤ k ∧ j ≤ 2^{k−120/h}` (`h ∈ {24,10}`, `j > 0`) | F\* (m2) |
| 18 | `band191_dual_annihilates` (298) | dual vector kills each alphabet column, with top coefficient 1280 on the scale 882 | F; Indep. (all 264 columns, all primes) |
| 19 | `band191_dual_normalized` (316) | same after dividing by 882: top coefficient `−640/441`, pairing with `e₂` equals 1 | F; Indep. |
| 20 | `band191_infeasible` (335) | no rational weights `a` on the alphabet satisfy all valuation equations for `ln 2` and the first-moment cancellation on `(12,24]` | F\* (m1, m8). **Answer to the central question: yes**, the 264-column dual proves infeasibility for the genuine alphabet and moment constraint; hypotheses are satisfiable at budget 192 and the theorem is not vacuous |

### Masking and rational exclusion (lines 358-559)

| # | Theorem (line) | What Lean states | Verdict |
|---|---|---|---|
| 21 | `adelic_masking` (379) | for `m > 0`: `⌊m·fract(u/m + α)⌋ = (u + ⌊mα⌋) mod m` | F |
| 22 | `adelic_masking_unique` (388) | every prefix `w ∈ [0,m)` has a unique block `u ∈ [0,m)` | F |
| 23 | `adelic_masking_tail` (403) | for `b ≠ 0`: `fract(b^{P+t}(u/b^P + α)) = fract(b^{P+t}α)` for every `t`, integer `u` | F |
| 24 | `same_side_floor_disagreement` (440) | `⌊x−R₂⌋ − ⌊x−R₁⌋ = [fract x < R₁] − [fract x < R₂]` for `0 ≤ R₂ ≤ R₁ ≤ 1` | F |
| 25 | `same_side_floor_disagreement_iff` (447) | difference is 1 iff `R₂ ≤ fract x < R₁` | F |
| 26 | `straddling_floor_disagreement` (455) | `⌊x+U⌋ − ⌊x−L⌋ = [fract x < L] + [1−U ≤ fract x]` (`L+U ≤ 1`): strict on the left, inclusive on the right, as stated | F |
| 27 | `straddling_floor_agreement_iff` (462) | agreement iff `L ≤ fract x < 1−U` | F |
| 28 | `adelic_split` (470) | Bézout split `A = mqI + qU + mV` with `U ∈ [0,m)`, `V ∈ [0,q)`, `m,q > 0` coprime | F |
| 29 | `adelic_split_floor` (487) | `⌊A/q⌋ = mI + U + ⌊mV/q⌋` | F |
| 30 | `rational_lcm_gap` (516) | distinct `a/Q ≠ c/D` are at least `1/lcm(Q,D)` apart (no reducedness assumed) | F |
| 31 | `two_approximant_lcm_bound` (531) | for distinct approximants, `min_i(1/lcm(Q_i,D) − ε_i) ≤ |x − c/D|`, no hypothesis on `D`; correct case split on which approximant equals `c/D` | F |
| 32 | `lcm_exclusion_threshold` (548) | the min is positive iff `lcm·ε_i < 1` for both `i` | F |

### Head residues (lines 561-690)

| # | Theorem (line) | What Lean states | Verdict |
|---|---|---|---|
| 33 | `binary_full_head_zero_valuation` (634) | `natAbs(normalizedHead 3 …).factorization 3 = 0` for `1 ≤ S ≤ w`, `3 ∤ D`, all retained `m ∣ D`; the sign `(−1)^m` is the `ω = −1`, `c = 1` case | **W** (M1: true of `0`, weaker than the proved `3 ∤ head`); Indep. (24,000 cells) |
| 34 | `ternary_full_head_zero_valuation` (657) | same at `p = 5`, odd `m` not divisible by 5, sign `2(−1)^{(m−1)/2}` (the `c = 2` case after removing the common unit `ω`) | **W** (M1); Indep. |
| 35 | `kernel_coset_sum_zero` (682) | `Σ_{w<p} a ζ^w = 0` for `ζ^p = 1`, `ζ ≠ 1` in a field | F\* (m6) |

### Dyadic groups and unit lifting (lines 692-893)

| # | Theorem (line) | What Lean states | Verdict |
|---|---|---|---|
| 36 | `group91_denominator_drop` (704) | `Σ_{G₉₁} 1/(n 2ⁿ) = N/2⁸⁸` (explicit odd hex `N`), den `= 2⁸⁸`, max index 91, `88 < 91` | F\* (m4); Indep. (exact numerator and denominator) |
| 37 | `group171_denominator_drop` (709) | same: den `2¹⁶³`, max 171, drop 8 | F\* (m4); Indep. |
| 38 | `group715_denominator_drop` (715) | same: den `2⁷⁰²`, max 715, drop 13 | F\* (m4); Indep. |
| 39 | `two_term_dyadic_criterion` (781) | `a,b ≠ 0`: `1/(a2^a) + 1/(b2^b)` dyadic iff odd parts agree and the odd part divides `2^{|d_a−d_b|} + 1` with `d_n = n + v₂(n)` | F; Indep. (6241 pairs) |
| 40 | `fifteen_not_dvd_two_pow_add_one` (808) | `¬ 15 ∣ 2^E + 1` | F; Indep. |
| 41 | `seven_mod_eight_prime_not_dvd_two_pow_add_one` (818) | `p % 8 = 7` prime: `¬ p ∣ 2^E + 1` | F; Indep. |
| 42 | `twice_factorization_le` (844) | `2·v_p(n) ≤ n` for `n ≠ 0` | F; Indep. |
| 43 | `low_order_polylog_no_pole` (858) | `p ∣ u`, `s ≤ 2`: `p^{s·v_p(n)} ∣ u^n` | F |
| 44 | `unit_order_prime_lift` (866) | hom `f : G →* H` of finite groups: `(g^{ord f g})^p = 1 ≠ g^{ord f g}` implies `ord g = p·ord(f g)` | F |
| 45 | `unit_bank_generation` (884) | a unit of full order generates `(ZMod q)ˣ` (`q ≠ 0`) | F\* (m8) |

### Stern recurrences (lines 895-1023)

| # | Theorem (line) | What Lean states | Verdict |
|---|---|---|---|
| 46 | `stern_even` (946) | `s(2n) = s(n)` for the two-shear implementation of Stern's sequence | F |
| 47 | `stern_odd` (949) | `s(2n+1) = s(n) + s(n+1)` | F |
| 48 | `stern_sum_even` (954) | `H(2n) = 3H(n) + s(n)`, `H(n) = Σ_{j<n} s(j)` (matches the note's `H`) | F; Indep. |
| 49 | `stern_sum_odd` (963) | `H(2n+1) = 3H(n) + 2s(n)` | F; Indep. |
| 50 | `stern_sum_mod_four_ne_three` (1002) | `H(n) mod 4 ≠ 3` for all `n` | F; Indep. (`n ≤ 65536`) |
| 51 | `stern_sum_mod_two` (1010) | `H(n) ≡ s(n+1) + 1 (mod 2)` | F; Indep. |
| 52 | `stern_sum_mod_three` (1017) | `H(2n) ≡ s(n)`, `H(2n+1) ≡ 2s(n) (mod 3)` | F |

### Primitive-root reciprocity barrier (lines 1025-1148)

| # | Theorem (line) | What Lean states | Verdict |
|---|---|---|---|
| 53 | `primitive_root_odd_base_mod_four` (1068) | `d` prime `≠ 2`, `b` odd, `k > 0`, `b` a primitive root mod `d`, `b^k ∣ d−1` implies `b ≡ d ≡ 3 (mod 4)` | F; Indep. (155 triples) |
| 54 | `primitive_root_four_not_dvd_base` (1080) | same hypotheses (`b ≥ 2`) imply `4 ∤ b` | F; Indep. |
| 55 | `primitive_root_even_base_order_le_two` (1121) | `b` even: `b^k ∣ d−1` forces `k ≤ 2` | F; Indep. |

### Finite Jacobi clock (lines 1150-1205)

| # | Theorem (line) | What Lean states | Verdict |
|---|---|---|---|
| 56 | `theta_seven_order_two_exclusion` (1165) | no `word : Fin 42 × Fin 3 → Fin 4` has equal fibre sizes | **W** (M2: counting lemma only) |
| 57 | `theta_seven_forcing_period` (1176) | `thetaSevenIncrement a h` is 6-periodic in `ZMod 7`, every `a`, `h` | F\* (the model `2a(−1)^n 2^{−hn²}` standing for the theta digits is paper-level, as in M2); Indep. |
| 58 | `theta_seven_head_cycle` (1186) | `Σ_{j<n+42} = Σ_{j<n}` for every `a`, `h`, `n` | F; Indep. |

### Carry and flux (lines 1207-1305)

| # | Theorem (line) | What Lean states | Verdict |
|---|---|---|---|
| 59 | `mark_one_clamp_exact` (1216) | `min` of two clamped mark-one loads `= 2^{j − max(q,q')}` if `j < min(q,q')`, else 0 | F; Indep. |
| 60 | `mark_one_clamp_dyadic` (1236) | that min is 0 or `2^{−r}` with `r ≥ 1` | F |
| 61 | `octal_cyclic_carry` (1254) | each price at most twice its cyclic predecessor, both signed tables | F\* (m7); Indep. |
| 62 | `quaternary_cyclic_carry` (1258) | same for the two-entry tables | F\* (m7); Indep. |
| 63 | `carry_saving_ge_modulus` (1264) | `old ≡ new (mod B−1)`, `new < old` gives `B−1 ≤ old−new` | F\* (m7) |
| 64 | `block_count_boundary_flux` (1271) | `Σ[a<v≤b] − Σ[a<u≤b]` equals the two endpoint-indicator flux differences, `a ≤ b` | F |
| 65 | `block_flux_power_bound` (1284) | `Σ|F−G|^p ≤ 2^p Σ(|F|^p + |G|^p)` | F\* (m7) |

Totals: 65 theorems, 0 unfaithful, 0 vacuous in the degenerate sense, 3 statements weaker than their proofs or the note (33, 34, 56), 2 numerical lemmas detached from the claim they support (13, 14).

## 4. Wave IV recommendations

**Audit files (resolves C1 and M4).**
1. Move the 65 `#print axioms NormalityChecker.ArithmeticOptimization.…` lines of `NormalityChecker/Audit.lean` (lines 5-85) into root `Audit.lean`, after line 215, under a new `-- Phase 42` comment. This follows the Phase 41 convention and puts every principal declaration where `portal.py` looks.
2. Keep the definitions audit. Either extend root line 1449 to `| .defnInfo _ => origin == `NormalityChecker.ArithmeticSynthesis || origin == `NormalityChecker.ArithmeticOptimization`, or fold the `run_cmd` from `NormalityChecker/Audit.lean` into the root script as a second allowlist pass. In both cases the root sweep, not a separate file, is the single authority.
3. Delete `NormalityChecker/Audit.lean`. Do not leave a duplicate: two audit files that are checked by different commands will drift, and the second one is exactly the file that breaks `verify.sh` replay.
4. If a separate file is wanted for any reason, place it outside `NormalityChecker/` and add it to `verify.sh` explicitly (and to `.github/workflows/lean.yml`, which wraps `verify.sh`).
5. After the move, re-run on Hail: `lake build`, `lake env lean Audit.lean`, `lake env leanchecker NormalityChecker.ArithmeticOptimization`, the root `replayFromImports`, then the full `scripts/verify.sh`. The expected `Auditing N public declarations.` count grows only by the new `defnInfo` entries.

**Registry and portal.**
6. Register the principal Phase 42 Lean results (at least `band191_infeasible`, `group91/171/715_denominator_drop`, `two_term_dyadic_criterion`, `adelic_masking`/`_unique`/`_tail`, the two full-head theorems after M1, `stern_sum_mod_four_ne_three`, the three primitive-root theorems, `theta_seven_head_cycle`) in `docs/registry/<FAMILY>.toml`. Label them `Kernel-verified` only for what the Lean statement says (see M1–M3, m1). The asymptotic rates, PNT-dependent bounds, discrepancy exponents and the theta order-two consequences stay `Paper proof`/`Lean-supported paper proof`. Then run `python3 scripts/portal.py build` and `python3 scripts/portal.py check --strict`; confirm no "not in Audit.lean" warning remains.
7. After any Lean edit: `lake build`, then `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean`, as required by `AGENTS.md`. The theorem count changes from 2840 only by the declarations that add to the manifest (the 65 theorems plus any new corollaries). The 29 undocumented theorems (m5) will show empty descriptions in the generated directory unless docstrings are added first.

**Statement repairs (cheap, and they change published scope).**
8. M1: restate the two full-head theorems as `¬ (p : ℤ) ∣ normalizedHead …`; keep the present form as a corollary.
9. M2: rename `theta_seven_order_two_exclusion` or restate it over the table built from `thetaSevenIncrement`.
10. M3: add docstrings that the rate theorems are numerical bounds; do not let the registry cite them as proofs of `(ρ, δ) = (1/14, 4/7)`.
11. m1/m2: add the composed alphabet characterization as a corollary and state in the registry that monotonicity in the budget and sharpness at 192 are `Paper proof` and `Finite certificate`, respectively.

**Evidence labels for Wave IV (suggested).**

| Result | Label |
|---|---|
| 24/10/13-row exact identities and top moments (1-9) | `Kernel-verified` (exact identities); the claim that they are the stated rates is `Paper proof` |
| `band191_infeasible` (and 15-19) | `Kernel-verified` for the stated dyadic alphabet at budget 191; sharpness at 192 `Finite certificate`; minimality over all smaller budgets `Paper proof` |
| masking and floor-disagreement theorems (21-32) | `Kernel-verified` |
| full-head residues (33-35) | `Kernel-verified` after M1; the sieve and discrepancy consequences `Paper proof` + `External input` |
| group drops, two-term criterion, unit lifting (36-45) | `Kernel-verified` (the claim that each group embeds in a global positive dyadic partition is `Paper proof`) |
| Stern, primitive-root barrier (46-55) | `Kernel-verified`; the digit-law consequences `Paper proof` |
| theta-seven (56-58) | forcing period and head cycle `Kernel-verified`; order-two exclusion for the actual θ table `Lean-supported paper proof` |
| carry and flux (59-65) | `Kernel-verified` as stated; their use in discrepancy bounds `Paper proof` |

**No benchmark status change follows from this audit.** It is a cross-provider AI review, not independent human peer review.
