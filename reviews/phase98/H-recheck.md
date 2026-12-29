# Phase 98 Wave 3 · Independent Fresh Recheck of Package H

- **Target package:** `notes/phase98/ComplexityClass/{README.md,verify.py,expected.txt,.gitattributes}`
- **Recheck base SHA:** `c5e3fbfa6b73e0f42bdaad577288213495454be3` (`Fix Phase 98 Package H replay and graph controls`)
- **Prior review reference:** [H-review.md](H-review.md) (audited at `c2d973429dc1f45dde1a60b2b52b1406c8fc5eb6`)
- **Evidence and review disclaimers:** This is an independent fresh agent recheck informed by the five prior findings in `reviews/phase98/H-review.md`. Cross-model review is **not** independent human peer review. Finite checks in `notes/phase98/ComplexityClass/verify.py` and the isolated scratch mutation tests below certify **only their explicitly tested finite inputs**; no kernel verification, asymptotic complexity separation, fixed-base normality verdict, or classical-constant benchmark change is claimed.

## Verdict Summary

| Component | Prior Verdict | Recheck Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| `ModelTable` | `ACCEPT` | `ACCEPT` | 0 | 0 | 0 |
| `TwoGapAndMahaney` | `ACCEPT` | `ACCEPT` | 0 | 0 | 0 |
| `BoundedAttempt` | `ACCEPT` | `ACCEPT` | 0 | 0 | 0 |
| `Verifier` | `REVISE` | `ACCEPT` | 0 | 0 | 0 |
| **Overall** | **`REVISE`** | **`ACCEPT`** | **0** | **0** | **0** |

All five findings from `reviews/phase98/H-review.md` (`H-M1` and `H-m1`–`H-m4`) are cleanly closed at `c5e3fbfa6b73e0f42bdaad577288213495454be3`, with zero regressions observed across the text, verifier, static AST checks, isolated replays, and fail-closed mutation suite.

---

## Closure Audit of Prior Findings

| ID | Severity | Component | Status | Verification Evidence at `c5e3fbfa6b73e0f42bdaad577288213495454be3` |
| --- | --- | --- | --- | --- |
| `H-M1` | Major | `Verifier` | **Closed** | `verify.py:3,210,244,278,320,323-326` imports `sys`, returns the four summary strings from `check_*`, and writes `(line + "\n").encode("utf-8")` directly to `sys.stdout.buffer` (all four lines are pure 7-bit ASCII, so UTF-8 is byte-identical to ASCII). Isolated scratch execution on Windows under both `python -I -B` and `python -I -B -O` exits `0` with `0`-byte `stderr` and `333`-byte, `0`-CR `stdout` (`SHA-256: 1ab36539676b3f3c34f57403dd37385103b01a4e2cc82a1685febb073982c92e`), matching `expected.txt` byte-for-byte. |
| `H-m1` | Minor | `Verifier` | **Closed** | `verify.py:255-256` replaces the previously masked `n = 3` check with `two_cycle = {(0, 1), (1, 0)}` and `require(not graph_verifier(4, two_cycle, graph_word((0, 1, 0, 1))), "repeated graph vertex")`. Here `graph_word((0, 1, 0, 1))` is `"1000001000001"` (exact length `13 = 1 + 4 * 3`), every vertex lies in `{0, 1} ⊂ {0, 1, 2, 3}`, and all four consecutive cyclic edges `(1, 0), (0, 1), (1, 0), (0, 1)` belong to `two_cycle`. Mutating `graph_verifier` (`verify.py:157`) to replace `set(vertices) == set(range(n))` with range membership `all(0 <= vx < n for vx in vertices)` (or `True`) now fails closed with exit `1` and `ValueError: repeated graph vertex` under both `-I -B` and `-I -B -O`. |
| `H-m2` | Minor | `BoundedAttempt` | **Closed** | `README.md:69` now reads `with $2^m$ admissible completions`, matching `README.md:3` and removing ambiguity with accepting witness completions (`README.md:41,59`). |
| `H-m3` | Minor | `TwoGapAndMahaney` | **Closed** | `README.md:24` (Row 6) and `README.md:47` now state `finite $N_0 \ge 1$` and `For $N \ge N_0$ ...` (`For $N \ge N_0$ a dummy may not be used on input $1^N$.`). `verify.py:111` enforces `require(cutoff >= 1, "cutoff")` in `total_relation`. Direct unit calls confirm `total_relation("", "", c, ...)` raises `ValueError("cutoff")` for `c ∈ {0, -1, -5}` (note: `check_controls` exercises `cutoff = 2`, while the guard is enforced directly in `total_relation` as requested by the `H-m3` resolution test). |
| `H-m4` | Minor | `Verifier` | **Closed** | `README.md:57` explicitly bounds `n ≥ 1` and notes that the verifier checks the one-bit `"0"` fallback on a graph with an out-of-range edge endpoint. `verify.py:149-150` adds `if n < 1 or any(not (0 <= start < n and 0 <= end < n) for start, end in edges): return word == "0"`. `verify.py:258-261` tests `malformed_edges = cycle | {(2, 3)}`, verifying acceptance of `"0"` and rejection of `""`, `"1"`, `"0000000"`, and `graph_word((0, 1, 2))`, and `expected.txt:3` updates the controls summary line accordingly. Direct unit checks also confirm `n ∈ {0, -1}` and negative endpoints `(-1, 0)` accept `"0"` and reject `"1"` and `""`; all three malformed-graph mutations fail closed. |

---

## Independent Verification and Regression Checks

### 1. Diff Scope, Line Endings, and File Hygiene

`git diff --stat c2d973429dc1f45dde1a60b2b52b1406c8fc5eb6..c5e3fbfa6b73e0f42bdaad577288213495454be3 -- notes/phase98/ComplexityClass` touches only `README.md` (`+4/-4`), `expected.txt` (`+1/-1`), and `verify.py` (`+19/-9`); `.gitattributes` is unchanged. Every tracked file in `notes/phase98/ComplexityClass/` matches its Git blob at `c5e3fbfa6b73e0f42bdaad577288213495454be3` byte-for-byte with `0` CR (`0x0d`) bytes and zero local, host, or private paths:

| File | Bytes | Working CR | Blob CR | SHA-256 |
| --- | ---: | ---: | ---: | --- |
| `notes/phase98/ComplexityClass/README.md` | 20,701 | 0 | 0 | `fb57ff838f47996c621b7a0f10599af91a82a84b57efba797e1661e9171dbc2a` |
| `notes/phase98/ComplexityClass/verify.py` | 13,192 | 0 | 0 | `1af2b85eeb8b2e34abef5f4c42532a86dd960ac045012d253c1c136b8e7ec9b4` |
| `notes/phase98/ComplexityClass/expected.txt` | 333 | 0 | 0 | `1ab36539676b3f3c34f57403dd37385103b01a4e2cc82a1685febb073982c92e` |
| `notes/phase98/ComplexityClass/.gitattributes` | 19 | 0 | 0 | `d60f352d0db1404c70afb4bb8b2ca3fd1c610572aa40720e8a0b7baa7885418c` |

### 2. Static AST Audit (`verify.py`)

Independent AST inspection of `notes/phase98/ComplexityClass/verify.py` confirms:
- `0` floating-point or complex literals;
- `0` true-division (`/` or `/=`) operators;
- `0` `assert` statements;
- `0` references to `float`, `complex`, `eval`, or `exec`;
- Standard-library imports only: `sys`, `fractions.Fraction`, `itertools.permutations`, and `math.isqrt`.

### 3. Isolated Scratch Execution (Windows x86-64, CPython 3.13.13)

Executed a fresh copy of `verify.py` in an isolated temporary directory outside the repository:

| Command | Exit | `stderr` | `stdout` Bytes | `stdout` CR | `stdout` SHA-256 | Match `expected.txt` |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `python -I -B verify.py` | `0` | `0` B | `333` | `0` | `1ab36539676b3f3c34f57403dd37385103b01a4e2cc82a1685febb073982c92e` | Exact (`True`) |
| `python -I -B -O verify.py` | `0` | `0` B | `333` | `0` | `1ab36539676b3f3c34f57403dd37385103b01a4e2cc82a1685febb073982c92e` | Exact (`True`) |

### 4. Fail-Closed Mutation Suite (17 Mutations × 2 Modes)

Each mutation was applied to an isolated scratch copy of `verify.py` and executed under both `python -I -B` and `python -I -B -O`:

| ID | Mutation Injected | `-I -B` Result | `-I -B -O` Result | Status |
| --- | --- | --- | --- | --- |
| `M1` | Drop 1 precision bit (`n*(n-1)+4`) | `rc=1` · `ValueError: sample movement` | `rc=1` · `ValueError: sample movement` | Fail-closed |
| `M2` | Relax strict threshold (`>=` in `accepts_base`) | `rc=1` · `ValueError: integer predicate` | `rc=1` · `ValueError: integer predicate` | Fail-closed |
| `M3` | Omit top base `2^N` (`base >= (1 << n)`) | `rc=1` · `ValueError: integer predicate` | `rc=1` · `ValueError: integer predicate` | Fail-closed |
| `M4` | Relax Lucas guard (`>=` in `16*(exponent-8)`) | `rc=1` · `ValueError: failed to stop outside the proved range` | `rc=1` · `ValueError: failed to stop outside the proved range` | Fail-closed |
| `M5` | Skip root query in `least_from_prefix` | `rc=1` · `ValueError: hit or no-hit query count` | `rc=1` · `ValueError: hit or no-hit query count` | Fail-closed |
| `M6` | Allow empty dummy `""` on active `total_relation` branch | `rc=1` · `ValueError: no dummy on active branch` | `rc=1` · `ValueError: no dummy on active branch` | Fail-closed |
| `M7` | Call `name(precision(n))` in wide Lucas branch | `rc=1` · `ValueError: wide branch requested digits` | `rc=1` · `ValueError: wide branch requested digits` | Fail-closed |
| `M8` | Shift `fall` tie rank (`enumerate(ordered, 1)`) | `rc=1` · `ValueError: true score formula` | `rc=1` · `ValueError: true score formula` | Fail-closed |
| `M9` (`H-m1`) | Replace `set(vertices) == set(range(n))` with `all(0 <= vx < n for vx in vertices)` | `rc=1` · `ValueError: repeated graph vertex` | `rc=1` · `ValueError: repeated graph vertex` | **Fail-closed** |
| `M9b` (`H-m1`) | Replace `set(vertices) == set(range(n))` with `True` | `rc=1` · `ValueError: repeated graph vertex` | `rc=1` · `ValueError: repeated graph vertex` | **Fail-closed** |
| `M10` | Strict inequality `<` in `arc_extreme` | `rc=1` · `ValueError: true score formula` | `rc=1` · `ValueError: true score formula` | Fail-closed |
| `M12` | Disable narrow branch (`upper - lower + 1 < 1`) | `rc=1` · `ValueError: prefix outside the restricted range` | `rc=1` · `ValueError: prefix outside the restricted range` | Fail-closed |
| `M13` | Prefer `"1"` over `"0"` in `least_from_prefix` | `rc=1` · `ValueError: least numeric witness` | `rc=1` · `ValueError: least numeric witness` | Fail-closed |
| `M14` (`H-m4`) | Malformed graph fallback accepts `""` instead of `"0"` | `rc=1` · `ValueError: malformed graph fallback` | `rc=1` · `ValueError: malformed graph fallback` | **Fail-closed** |
| `M15` (`H-m4`) | Malformed graph fallback returns `True` unconditionally | `rc=1` · `ValueError: malformed graph requires one-bit zero` | `rc=1` · `ValueError: malformed graph requires one-bit zero` | **Fail-closed** |
| `M16` (`H-m4`) | Drop out-of-range edge check in `graph_verifier` | `rc=1` · `ValueError: malformed graph fallback` | `rc=1` · `ValueError: malformed graph fallback` | **Fail-closed** |
| `M17` (`H-M1`) | Revert binary LF write to text-mode `print(line)` | `rc=0` · `337` B (`4` CR bytes), raw mismatch vs. `expected.txt` | `rc=0` · `337` B (`4` CR bytes), raw mismatch vs. `expected.txt` | **Regression detected** |

### 5. Prose and Cross-Reference Check

Spot-checked all modified sections (`README.md:24,47,57,69`) and cross-references (`GF-697` §4, `GF-705` §2.4, `GF-708` §2.3, `NormalityChecker/Phase97Complexity.lean`, and `expected.txt`). All statements, quantifiers, boundary cases (including `n = 1` in `graph_verifier`), and scope disclaimers remain mathematically consistent with zero new defects.
