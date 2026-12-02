# Phase 38 · R5-Sonnet · Review of the Wave II Lean formalization and the synthesis utility

**Reviewer:** `R5-Sonnet` (Claude Sonnet 5.5 High). **Base commit:** `1472e5e`.
**Reviewed items:** `W2-Lean-Sol` ([`RepresentationSynthesis.lean`](../../../NormalityChecker/RepresentationSynthesis.lean), `NormalityChecker.lean`, `Audit.lean`, [`formal-phase38.md`](../formal-phase38.md)) and `W2-Utility-Sol` ([`representation_synthesis.py`](../../../scripts/representation_synthesis.py), [`research_tools.py`](../../../scripts/research_tools.py), [`test_representation_synthesis.py`](../../../scripts/test_representation_synthesis.py), [`w2-synthesis-utility-sol.md`](../w2-synthesis-utility-sol.md)).

**Scope statement.** This is a cross-provider AI review. It is **not** independent human peer review. It assigns no benchmark status and changes no registry row. Evidence labels below follow the project taxonomy.

## Verdict

**PASS WITH REVISIONS.** There are **0 Critical**, **4 Moderate** and **11 Minor** findings.

- **Lean (`W2-Lean-Sol`).** Every one of the 29 public theorems is non-vacuous and faithful to the Wave I statement it cites. I found no mathematical defect. The formal-versus-paper boundary in `formal-phase38.md` is honest, with three places where a sentence should be sharpened (m6–m8). *Kernel-verified* is the right label for the module.
- **Utility (`W2-Utility-Sol`).** The exact-arithmetic operations are correct: I cross-checked them independently, see [Evidence of my own checks](#evidence-of-my-own-checks). Nothing on a proof-relevant path uses floats. The weaknesses are semantic and in the test suite:
  - evidence labels do not track the cited theorem (M1);
  - `status: "rejected"` conflates "mathematically false" with "no checker or label-keyed policy" (M2);
  - 14 of 38 single-line mutations of the checker survive the corpus, and one corpus assertion is vacuous (M3).
- **Integration.** The new module is not yet in the README declaration directory or in `docs/data/declarations.json` (M4). That is the repository's own `readme_theorems.lean` gate.

## Findings

Line numbers refer to `1472e5e`.

### Moderate

**M1 · Evidence labels do not follow the cited theorem** — `scripts/representation_synthesis.py:662`, `:882`, `:830`, `:614`; claim at `notes/phase38/w2-synthesis-utility-sol.md:97`.

- *Diagnosis.* `rewrite` always returns `"evidence": "Paper proof"` (line 662). `cancel` always returns `"evidence": "Finite certificate"` (line 882). The note says "Findings inherit the evidence of the cited result" (line 97), and `AGENTS.md` requires strict separation of labels. Three cases are wrong:
  - `cancel method=rank_two` returns *rejected* for a vector outside the lattice. The witness itself says `"theorem_input": "Zsigmondy–Bang"` (line 830). That conclusion is **Paper proof + External input**, not a *Finite certificate*. Only the *certified* direction (an exact identity) is a finite certificate.
  - `rewrite rule=bbp_slots` returns *rejected* when the slot difference is outside Q·`BBP_ZERO` (line 614). That relies on the Baker-based completeness of the first-order kernel (`w1-search-log-pi-sol.md`, around line 124). It is **External input**, but is labelled *Paper proof*.
  - `rewrite rule=log_relation` is an exact rational product comparison. That is a *Finite certificate*, labelled *Paper proof*.
- *Repair.* Make `evidence` a per-rule and per-outcome map. For example: rank_two certified → `Finite certificate`; rank_two or bbp rejected-by-kernel → `Paper proof; External input (Zsigmondy–Bang | Baker)`; log_relation → `Finite certificate`. Add one test asserting the label for each of these branches.

**M2 · `rejected` conflates "false" with "no checker", and several rejections are keyed on a label** — `scripts/representation_synthesis.py:330-341`, `:347-352`, `:359-361`.

- *Diagnosis.* I replaced the numerical inputs with correct variants. Seven of the ten corpus categories are genuinely computed rejections (gcd, CR-01 cells, thresholds, depth, factorial divisibility, packing, partition infeasibility, formal-versus-value, log product, lattice). I also replayed a randomized comparison (see below). Three are not:
  - `family="countable_sum"` is rejected for every input, with a fixed string (lines 334-335). There is no acceptance path, so it cannot tell an invalid countable transfer from a valid one with a proven uniform tail.
  - `family in {cap_two, protected_poles}` is rejected for every input (lines 332-333).
  - `encoding != "canonical"` is rejected for any string (lines 330-331). The oracle detection therefore depends on a label that the caller supplies.
  - Separately, "no checker for this node", "no binding identity for the fixed target" (lines 338-352) and "hypothesis fails" all use the same `status: "rejected"`. A researcher reading `status: rejected` for `K-SQRT2` or `K-LN2` can conclude that the route is mathematically refuted. It is only unsupported.
- *Repair.* Add `reason_kind` to every rejected entry, with values `hypothesis_failed`, `no_checker` or `policy_refusal`. Report `status: "unsupported"` for the last two. State in `w2-synthesis-utility-sol.md` (lines 111-117) that categories 5b, 6b and 6c are fail-closed policies and not decisions. Rename the tests accordingly.

**M3 · Corpus coverage: 14 of 38 single-line mutants survive, and one assertion is vacuous** — `scripts/test_representation_synthesis.py:339` and others.

- *Diagnosis.* I mutated 38 single lines of `representation_synthesis.py` and ran the corpus. 24 were killed. 14 survived (13 rows below; the 14th is a looser real-tail bound `b^m−1`, which stays valid and is harmless). Those that matter for correctness:

| Surviving mutation | Location | Consequence |
|---|---|---|
| drop the `start` factor `base**start` in the real-tail bound | line 1120 | bound too small for `start > 0`, and no test has `start > 0` with `tail_bound` |
| drop `bit_length` from `log_bound` | line 1142 | ln *b* bound invalid for radix > 2 (0.7 < ln 3), and every entropy test uses radix 2 |
| remove `degree < 1` check | `match_family` (Stoneham, `:393-395`) | a constant polynomial would be accepted as normal |
| accept positive-mode factorial weights ≠ 1 | line 930 | `SY-15_applies` would misapply |
| `eligible` returns `True` | line 751 | the exact retention depth is never exercised |
| `log_relation` always `equal=True` | line 539 | no negative `log_relation` test, in either `rewrite` or `cancel` |
| lower squarefree Lambert threshold 19→18 | line 487 | boundary k = 18 untested |
| `order = p-1` in cyclotomic | line 263 | both tested cases (b=2, p=3 and p=5) have b primitive; non-primitive untested |
| drop unseen-word mass in `uniform_tv` | line 1185 | not tested |
| entropy `2*cylinder` term | line 1151 | `limsup_discrepancy_upper_bound` is never asserted |
| `fixed_width_log` without the 3 check | line 430 | untested |
| `stoneham_component` with even `c` | line 388 | untested |
| remove the pole-removal reason | line 423 | see below |

  - The assertion at test line 339, `assertIn("removed", ...["T-N-STONEHAM-POLY"]["hypothesis"])`, is vacuous. The generic reason at lines 363-366 reads `no verified stoneham_poles_removed instance…`, which contains the substring *removed* because of the family name. The test passes when the specific reason at line 423 is deleted.
- *Repair.* Replace the assertion with the full string `"the factor c^j in each denominator was removed"`. Add the following tests, each of which kills a surviving mutant:
  - a `tail_bound` sample with `start > 0`, checking the bound ≥ measured `tail_cost`;
  - an entropy sample with `radix=3`;
  - constant-polynomial Stoneham, even-`c` `stoneham_component`, `fixed_width_log` without 3, and positive factorial weight 2;
  - a `retain` of the wrong depth, and a false `log_relation` in both `rewrite` and `cancel`;
  - a non-primitive-root cyclotomic case (`b=2, p=7` or `b=3, p=13`);
  - squarefree `k=18`, and an explicit assertion on `limsup_discrepancy_upper_bound`.

  I confirmed the behaviour of each of these in the checker (it is correct, see below), so the tests will pass.

**M4 · New Lean module missing from the README directory and `docs/data/declarations.json`** — repository `README.md`, `docs/data/declarations.json`.

- *Diagnosis.* `AGENTS.md` requires `lake build`, then `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` after Lean statements change. `grep -r RepresentationSynthesis README.md docs scripts/readme_theorems.lean` returns nothing, while `SignedBorrowClosure` appears in both. Without `NORMALITY_UPDATE_THEOREM_INDEX=1`, that script fails on any difference. I did not run it: it needs the full library build.
- *Repair.* The coordinator regenerates the index and runs `python3 scripts/portal.py build && python3 scripts/portal.py check` on the integrated commit. This is outside `W2-Lean-Sol`'s four files, so it is an integration item and not a defect of that work item.

### Minor

- **m1 · Wrong-typed JSON escapes as a raw traceback.** `scripts/representation_synthesis.py:725` (`retain` as a list or string), `:818` (`coefficients` as a list), `:1090-1091` (`samples` as a string), `:1158` (`tails` as a list). All raise `AttributeError`. The CLI's `except` at `scripts/research_tools.py:554` omits it, so users see a traceback and not `parser.error`. *Repair:* validate `isinstance(…, dict/list)` and raise `ValueError`, or add `AttributeError, IndexError, StopIteration` to line 554.
- **m2 · The zero-float test checks literals only** (`test_representation_synthesis.py:381-388`). I audited by hand all eight `/` sites (lines 277, 282, 1144, 1168, 1185 and the path joins) and every `**`. All operands are `Fraction` or `int`, with no `float()`, `round` or `math` float functions. Zero-float discipline holds today. It is enforced only for literals. *Repair:* extend the AST test to forbid `ast.Call(float|round)` and any `ast.Div` whose left operand is not a `Fraction`, and to reject imports of `math.sqrt|log|exp`.
- **m3 · `rational()` accepts arbitrarily long strings** (`representation_synthesis.py:36-41`). `research_tools.py:28-33` caps at 128 characters and 10^128. A very long numerator or denominator can make `lcm` and Fraction arithmetic arbitrarily slow. *Repair:* reuse the same caps.
- **m4 · `ray_group` returns `"status": "certified"` unconditionally** (`representation_synthesis.py:912`), whatever its own `balance` and per-group `odd_primes` flags say. For every odd *d* < 512 at cutoff 512, `balance` and dyadicity hold (checked), so there is no current wrong output. *Repair:* `status = "certified" if balance and all(not g["odd_primes"] …) else "rejected"`.
- **m5 · `dense_gauge` witness is incomplete.** `representation_synthesis.py:505-514` returns the same `canonical_value` as `sparse_radix` plus `integer_offset: 1`. Per Wave I E8 (`w1-discrepancy-remainder-sol.md:152`), with `g_n = 1` the constant coefficient is *b* − 1 and the value is 1 + *s*. The utility note (line 46) says "unit lacunary digits plus a constant gauge". That is the binary reading, and the test at lines 162-166 is binary. *Repair:* state `gauge: "g_n=1; coefficients d_n+(b-1)"` in the witness and the note. The `K_b`/zero-dimension conclusions are correct as returned (K_b and Dim are invariant under adding a rational).
- **m6 · "including log 2" overstates the Lean statement** (`formal-phase38.md:76`). `cutoff_tails_asymDist_subsingleton` is proved for an arbitrary real *x*. The identification Σ_{3∤m} *T*ₘ = ln 2 is not proved in this module, because `FiniteClassification.lean:147` has only the finite-sum normality. *Repair:* "applies to any common sum, for example ln 2 via the CR-07 series identity (outside this module)".
- **m7 · The factorial obstruction does not exclude power-of-two maximal index.** `last_factorial_index_eq_pow_two` gives M = 2^v. SY-15 asserts no finite subset with an index ≥ 3 is dyadic. The cases M = 4, 8, … remain **Paper proof** (the corpus tests M ≤ 7 exhaustively, as a finite measurement). `formal-phase38.md:60` and `:104` should say so. For example, the signed group {4: +1, 3: −4} is dyadic (−5/8), and only positivity excludes it.
- **m8 · `prime_completion_delay` is the block step of Corollary G2.** G2 ("every signed regrouping completes index *p* no earlier than 2*p*", `w1-shell-regrouping-sonnet.md:92`) also needs Theorem A1(2). The total weight at *p* is one, so some block has *c*ₚ ≢ 0 (mod *p*). `formal-phase38.md:58` says "its maximum is therefore at least 2*p*" for that block. The "Not formalized" list (line 104) should name the existence step.
- **m9 · `.eq_1` audit lines are fragile.** `Audit.lean:33-36` list `cutoffHead.eq_1`, `vaccaAdjustment.eq_1`, `vaccaAddison.eq_1` and `harmonicExtrapolant.eq_1`. Lean realizes these lazily, because proofs `rw`/`simp only` the definition. If a proof is later rewritten to avoid unfolding, `#print axioms` errors. The audit loop at the end of `Audit.lean` already covers every public theorem in the environment. *Repair:* delete these four explicit lines, or keep them and drop the "33" count from the note.
- **m10 · `rank_two` key semantics are ambiguous.** The note (`w2-synthesis-utility-sol.md:66-67`) says "indexed by logarithm exponent". The keys are *k* in ℓ_*k* = ln(1 − 2^−*k*), so `{"6":1,"3":-1,"2":-2}` is ℓ₆ − ℓ₃ − 2ℓ₂ = ln 2, and *m* = β − a₁. I checked this against `w1-rewrite-log2-sonnet.md:89`. *Repair:* write "ℓ_k = ln(1 − 2^−k)".
- **m11 · Unverified table entries.** `TARGET_SPECS` (lines 303-307) and the `K-E` branch of `named_constant` (lines 457-460) bind graph nodes to parameters or to GF-183. The `TARGET_SPECS` labels in `representation-graph.json` match (E(2), E(4), E₊(8)). For `K-E`, GF-183's explicit "≥ log₂ N − O(1) transitions" statement is for Cahen's constant, and for *e* the registry text gives the restricted-denominator bound and the factorial-schedule count. Confirm that the *transition* conclusion on line 459 is registered for *e* before it is published as an `applicable_theorems` conclusion.

## Lean: statement-by-statement fidelity

All hypotheses were checked for satisfiability with concrete witnesses compiled on Hail (see [Evidence](#evidence-of-my-own-checks)).

| Theorem | Wave I counterpart | Verdict |
|---|---|---|
| `translation_deficit_add_le`, `sum_translation_deficit_le` | E4 / OP-05 subadditivity of τₙ | Faithful. Needs only `0<N`. |
| `grouped_remainder_budget`, `finite_remainder_budget`, `radixDiscrepancy_add_sum_remainder_le` | E4 head–tail chain \|D(x)−D(y)\| ≤ τ(P+R) ≤ Στ(zⱼ)+τ(R) | Faithful, including the one-sided form. The cap at 1 is stated separately in the first-orbit theorem. |
| `translation_deficit_le_of_segment` | E3 arc-plus-missed-count | Faithful. The case L+ε > 1 is handled. Non-vacuous. |
| `translation_deficit_le_first_orbit` | E4 real tail bound, first-*m* shifts in a segment of length (b^{m−1}−1)\|r\| | Faithful and slightly stronger (b ≥ 1). Min with 1 included. At b=1 it is still true, since the deficit is 0. |
| `radixDiscrepancy_change_le_first_orbit` | same, as a displacement bound | Faithful. |
| `information_dist_comm`, `_triangle`, `_cost_nonneg`, `_kernel_equivalence`, `_approximation_lower` | E6 pseudometric, kernel, \|L(u+v)−L(u)\| ≤ U(v) | Faithful. Δ ≥ 0 does follow from Δ(0)=0, evenness and subadditivity. |
| `full_dimension_of_iInf_cost_zero` | E6/E7 conditional lower dimension | Faithful, conditional on the mixed comparison as hypothesis. The `iInf` junk value on an unbounded-below real family does not affect the proof (`le_ciInf` needs only a lower bound by the elements). |
| `separated_heads_tail_cost`, `small_tail_indices_subsingleton` | E7 two-remainder obstruction | Faithful. γ ≤ 0 makes the set empty and the statement trivially true. |
| `open_state_conservation`, `open_state_coordinate_conservation`, `open_state_release_isDyadic` | Theorem A1(1)–(2) | Faithful. The index shift by one (Lean from 0, paper from 1) is stated correctly in the doc. |
| `prime_completion_delay` | Corollary G2 (block step) | Faithful and tight. Witness: S={3,6}, c₃=1, c₆=−16 gives sum 0, delay at 6=2p. |
| `oddPart_dvd_last_factorial_coeff` | F1 divisibility | Faithful. Earlier coefficients arbitrary, `0 < M` required. |
| `last_factorial_index_eq_pow_two` | SY-15 partial | Correct, but see m7. |
| `valuation_of_unique_maximal_index` | CR-07 unique-maximal-valuation lemma (E7) | Faithful. S={4}, f=d=1 gives q=1/4. |
| `cutoff_resonance_valuation` | same, for CR-07 cells | Faithful, for every `v : ℕ` (stronger than the needed `u∈[S,3S)`). |
| `cutoff_difference_binary_normal` | binary normality of F_{2^j} − F_{2^i} | Faithful (i<j). |
| `cutoff_heads_asymDist` | heads pairwise at ρ₂-distance 1 | Faithful. |
| `cutoff_tails_asymDist_subsingleton` | E7 half-radius rule for ρ₂ | Faithful and non-vacuous (the set is {3} for x = cutoffHead 3). See m6. |
| `vaccaAddison_harmonic_sub_one`, `vaccaAddison_harmonic_identity` | G2, with m = M−1 | Faithful. Checked: b=2, m=1 → 1/6; b=3, m=1 → 79/280 (`#eval` on both sides agree). |

## Formal-versus-paper boundary (`formal-phase38.md`)

The document does not overstate what Lean proves. In particular it keeps the countable transfer, moving-cutoff rates, entropy and dimension instantiations, signed-regrouping classification and the Euler–Mascheroni bracket as **Paper proof**. It keeps binary normality of ln 2 via moving cutoffs **Conditional**, and binary normality of ln 2 itself **Open**. It states 29 theorems and five definitions, with a public count of 33 in the audit. I confirmed 29 and 5 (a sixth, `cutoffIndices`, is private). Sharpenings are listed at m6–m8.

## Utility: coverage of the §6 operations and the ten rejection categories

I read "§6/§7" as the eight actions and the ten categories listed in `w2-synthesis-utility-sol.md` (lines 27-100 and 102-109). The assignment's own §6/§7 text was not available to me.

- **All eight operations run**, each with `schema: 1` and the input echoed. `templates` returns 32 templates, and `explain` returns both a with-gaps and a without-gaps shortest route. The four `residual` methods and all `group`/`cancel`/`rewrite` sub-methods are exercised. The exceptions are `cancel log_relation` and a valid `cancel modular`, which no test calls.
- **Genuine rejections.** For the other categories the corpus verdicts come from computation. Examples are CR-01 cell remainders, the factorial odd-part test, the CRT `modulus`/`retention` filter, global-versus-greedy partition search, and the formal-series versus value split for BBP. See M2 for the three label-keyed exceptions.

## Evidence of my own checks

- **Hail (SSH, not WSL).** In a private copy `~/r5-sonnet-review` of the build directory (the shared `~/math-research-build` was not touched):
  - `lake build NormalityChecker.RepresentationSynthesis`: exit 0, 7591 jobs, no warning or error lines, and `grep` finds no `sorry`, `admit`, `axiom`, `native_decide` or `unsafe` in the module;
  - `lake env leanchecker NormalityChecker.RepresentationSynthesis`: exit 0, silent;
  - `#print axioms` on the 33 declarations listed in `Audit.lean:4-36`: all `[propext, Classical.choice, Quot.sound]`;
  - six concrete satisfiability examples compile, including `prime_completion_delay`, a signed factorial block, the singleton `cutoff_tails` case and the two Vacca–Addison numerics.
- **Not independently reproduced:** the full-library `lake build` (8862 jobs), `Audit.lean` over all 3320 declarations and the README directory. The coordinator's integrated Hail gate covers these.
- **Python replay.** `test_representation_synthesis.py` (31 tests) and `test_research_tools.py` (9 tests) pass on Windows (Python 3.13.13) and on Hail (Python 3.14.4).
- **Independent cross-checks of the utility**, with my own code:
  - CR-01 resonant cells: 400 random cases at b=2, p=3 against the Lean `resonanceCoefficient` formula, and 200 at p=5 against divisibility by X²+1, all agree. Another 400 random cases with non-primitive roots (b,p) ∈ {(2,7), (3,7), (2,17), (3,13), (5,3), (4,3), (2,31), (10,3), (10,7), (9,5)}, checked by complex evaluation at a primitive *d*-th root, all agree.
  - Subset enumeration: 60 random ln 2 pools against brute force, all agree.
  - Global partition optimality: 150 random signed rational pools (delay and mass objectives, 13 feasible delay cases) against brute-force exact cover, all agree.
  - Ray groups for all 256 odd *d* < 512 at cutoff 512: each group value recomputed from its weights, and `balance` and dyadicity hold in every case.
  - `BBP_ZERO` sums to under 10^−60 over 80 terms (exact `Fraction`). `square_root_bound` is a valid upper bound, and the Pinsker/TV and `TV + 2/b^W` discrepancy bounds follow from the stated hypotheses.
  - 67 adversarial malformed or wrong-typed specs across all eight actions: five raw `AttributeError`s (m1), everything else a clean `ValueError`/`KeyError`/`TypeError`.
- **Mutation run:** 38 single-line mutants, 24 killed and 14 survived (M3).

## Requested repairs, in priority order

1. M1 (per-branch evidence labels) and M2 (`reason_kind` and the `unsupported` status), with the note text updated.
2. M3 (corpus tests that kill the 14 survivors, and the vacuous assertion).
3. M4 (README and `declarations.json` regeneration, `portal.py build`/`check`) at integration.
4. m1–m11 at the owner's discretion. m6–m8 are one-sentence edits to `formal-phase38.md`.
