# Phase 62 Cross-Provider Read-Only Hail Lean 4 Audit (`R3-Lean-MultiBaseLimsup-Neon`)

- **Auditor:** `R3-Lean-MultiBaseLimsup-Neon` (cross-provider read-only Hail Lean 4 audit)
- **Branch:** `research/phase-62-classical-digit-distribution` (`HEAD` `6663f54f8de77da456fd3286c0196fef18a9fc7b`)
- **Audited targets:**
  - `NormalityChecker/Phase62MultiBaseLimsup.lean` (authored by Sol xhigh)
  - `notes/phase62/w3-lean-multibase-limsup-sol.md`
- **Reference comparison targets:**
  - `NormalityChecker/Phase62MultiBaseDiscrepancy.lean`
  - `NormalityChecker/Phase60AllRadixDiscrepancy.lean`
  - `NormalityChecker/Phase56ClassicalRecurrence.lean`
  - `NormalityChecker/{Basic,BinaryDiscrepancy,SimpleNormalityKernel,Phase18Synthetic}.lean`
  - `notes/phase62/w1-c1-multibase-limsup-astra.md` (§§3–5)
- **Audit date:** 2026-12-12
- **Verdict:** **Accept** (`0 Critical`, `0 Major`, `2 Minor`, `4 Nit`)

> **Important disclosure:** Cross-provider AI review is not independent human peer review. The kernel-level guarantees recorded below rest on Lean 4's typechecker and standalone `leanchecker` executed independently on Hail; mathematical statement faithfulness, anti-vacuity checks, and documentation accuracy were audited by an AI reviewer and do not substitute for independent human mathematical refereeing.

---

## 1. File Integrity, Line Endings & Local/Hail Parity

Both audited targets were read in full and verified directly on raw bytes for SHA-256 parity, pure LF line endings, trailing LF, and absence of UTF-8 BOM.

| File | Location | Lines (LF) | Bytes | CR bytes | Final LF | BOM | SHA-256 |
|---|---|---:|---:|---:|---|---|---|
| `NormalityChecker/Phase62MultiBaseLimsup.lean` | Local (`C:\Users\chaos\MathematicsResearch`) | 1,654 | 83,172 | 0 | Yes | No | `33bc68ff155dbacc2b65c808e8a1302f850e3f8f97dcbbd306aaecc125ccdc42` |
| `NormalityChecker/Phase62MultiBaseLimsup.lean` | Hail (`~/phase62-limsup.fN9XDY`) | 1,654 | 83,172 | 0 | Yes | No | `33bc68ff155dbacc2b65c808e8a1302f850e3f8f97dcbbd306aaecc125ccdc42` |
| `notes/phase62/w3-lean-multibase-limsup-sol.md` | Local (`C:\Users\chaos\MathematicsResearch`) | 110 | 7,718 | 0 | Yes | No | `cf66d12002169ab4903ccacb9c9b03511a87d9f5d510edcd439f3d03cfbdf6ae` |

- **Target SHA-256 parity:** Exact byte-for-byte match between the local Windows checkout, the Hail staging directory `~/phase62-limsup.fN9XDY`, and the receipt hash recorded in `notes/phase62/w3-lean-multibase-limsup-sol.md` (lines 101, 107).
- **Upstream dependency parity:** All 12 core upstream Lean and toolchain/config dependencies (`Phase62MultiBaseDiscrepancy.lean`, `Phase60AllRadixDiscrepancy.lean`, `Phase56ClassicalRecurrence.lean`, `SimpleNormalityKernel.lean`, `Phase18Synthetic.lean`, `SharpTranslation.lean`, `BinaryDiscrepancy.lean`, `Basic.lean`, `NormalityChecker.lean`, `lakefile.toml`, `lean-toolchain`, `lake-manifest.json`) were independently hashed on both local Windows and Hail `~/phase62-limsup.fN9XDY`. Both `Phase62MultiBaseDiscrepancy.lean` (`7f6ad21ed5d7d12ceeff3db95e6fbddb85afcb24cac7a7db9371db983f800f14`, matching `w3-lean-multibase-limsup-sol.md` line 22) and `Phase60AllRadixDiscrepancy.lean` (`798faad04b99cfd484c3c2879dc6820305857ff07e946efd6f7f396ecc90961c`) match raw bytes identically (0 CR); all remaining 10 files match byte-for-byte after CRLF→LF normalization of the Windows git checkout.

---

## 2. Independent Forbidden-Token & Hygiene Scan

`NormalityChecker/Phase62MultiBaseLimsup.lean` was scanned independently on both local Windows and Hail using word-bounded regex and raw substring inspection across all 1,654 lines:

| Token | Word-bounded hits | Substring lines | Status |
|---|---:|---|---|
| `sorry` | 0 | `[]` | Clean |
| `admit` | 0 | `[1508, 1520]` *(English verb `"admits"` in doc comments)* | Clean |
| `axiom` | 0 | `[]` | Clean |
| `native_decide` | 0 | `[]` | Clean |
| `unsafe` | 0 | `[]` | Clean |
| `implemented_by` | 0 | `[]` | Clean |
| `extern` | 0 | `[]` | Clean |
| `partial` | 0 | `[]` | Clean |
| `ofReduceBool` | 0 | `[]` | Clean |
| `trustCompiler` | 0 | `[]` | Clean |
| `skipKernelTC` | 0 | `[]` | Clean |
| `sorryAx` | 0 | `[]` | Clean |
| `opaque` *(extended)* | 0 | `[]` | Clean |
| `set_option` *(extended)* | 0 | `[]` | Clean |

- **Tactic and macro hygiene:** Zero `set_option`, zero `macro`, zero `elab`, zero custom `instance` declarations. Kernel-checked `decide` appears on 23 lines (`1034, 1150, 1158, 1172, 1246, 1248, 1336, 1346, 1403, 1469, 1479, 1573–1574, 1578–1579, 1583–1584, 1588–1589, 1631–1632, 1642, 1651`) strictly for trivial ground natural-number inequalities, small divisibilities, and finite base cases, adding zero compiler-trust axioms.

---

## 3. Definition Faithfulness & Anti-Vacuity Audit

### 3.1 Complete Inventory of Declarations

Programmatic inspection of `env.header.moduleData[modIdx]!.constNames` on Hail confirmed **204** total constants in module `NormalityChecker.Phase62MultiBaseLimsup`: **23** non-private constants (**17** user-written public declarations: 5 `def`, 12 `theorem`; plus **6** compiler-generated equation/proof lemmas: `primeWeight.eq_1`, `sparseReal.eq_1`, `advantageWeight._proof_1`, `limsupScale._proof_1`, `Phase18Synthetic.sparseValue.eq_1`, `Phase62MultiBaseDiscrepancy.displacementHit.eq_1`) and **181** private/internal constants (**71** user-written `private` declarations: 8 `def`, 63 `theorem`; plus **110** internal proof/compiler auxiliaries).

| # | Public Declaration | Kind | Lines | Role |
|---:|---|---|---:|---|
| 1 | `MultIndep` | `def` | 22–23 | $\forall r, s > 0,\ b^r \ne c^s$ |
| 2 | `primeWeight` | `def` | 334–335 | $w_b(p) = v_p(b) \log p / \log b$ |
| 3 | `advantageWeight` | `def` | 402–404 | $\max \{ w_b(p) : p \mid b,\ w_b(p) > w_c(p) \}$ (with 0 sentinel) |
| 4 | `limsupScale` | `def` | 443–444 | $A = \max(2, \rho_b, \rho_c)$ where $\rho_b = (\text{advantageWeight } b\ c)^{-1}$ |
| 5 | `multIndep_weighted_limsup_ge` | `theorem` | 1071–1099 | `EReal` $\limsup (\log b \cdot R_b + \log c \cdot R_c) \ge 1 / \log A$ |
| 6 | `multIndep_limsup_discrepancy_ge` | `theorem` | 1102–1127 | `EReal` $\limsup \max(R_b, R_c) \ge 1 / ((\log b + \log c) \log A)$ |
| 7 | `multIndep_limsup_discrepancy_pos` | `theorem` | 1130–1137 | `EReal` $\limsup \max(R_b, R_c) > 0$ for `MultIndep b c` |
| 8 | `sparseReal` | `def` | 1145–1146 | $\sum_{j \ge 0} a^{-2^{2^{j+1}}} = a^{-4} + a^{-16} + a^{-256} + a^{-65536} + \cdots$ |
| 9 | `sparseReal_irrational` | `theorem` | 1232–1265 | `Irrational (sparseReal a)` for `2 ≤ a` |
| 10 | `sparseReal_tendsto_normalizedGap` | `theorem` | 1407–1454 | `Tendsto (fun N => normalizedGap (a ^ r) (sparseReal a) N) atTop (𝓝 0)` |
| 11 | `exists_common_radix_of_no_independent_pair` | `theorem` | 1473–1499 | Pairwise-dependent nonempty `Finset ℕ` $\implies \exists a \ge 2,\ \forall b \in s,\ \exists r > 0,\ b = a^r$ |
| 12 | `dependent_pair_exists_irrational_tendsto_zero` | `theorem` | 1509–1518 | $b^r = c^s \implies \exists x \notin \mathbb{Q},\ \max(R_b, R_c) \to 0$ and `EReal` $\limsup = 0$ |
| 13 | `dependent_family_exists_irrational_tendsto_zero` | `theorem` | 1521–1537 | No independent pair in $s \implies \exists x \notin \mathbb{Q},\ \text{maxGap } s \to 0$ and `EReal` $\limsup = 0$ |
| 14 | `all_irrational_limsup_pos_iff_multIndep` | `theorem` | 1540–1550 | $(\forall x \notin \mathbb{Q},\ \limsup \max(R_b, R_c) > 0) \iff \text{MultIndep } b\ c$ |
| 15 | `all_irrational_family_limsup_pos_iff_exists_multIndep` | `theorem` | 1553–1567 | $(\forall x \notin \mathbb{Q},\ \limsup \text{maxGap } s > 0) \iff \exists b, c \in s,\ \text{MultIndep } b\ c$ |
| 16 | `six_twelve_limsup_discrepancy` | `theorem` | 1639–1645 | $\forall x \notin \mathbb{Q},\ 1 / (\log 72 \cdot \log 2) \le \limsup \max(R_6, R_{12})$ |
| 17 | `six_twelve_limsup_discrepancy_pos` | `theorem` | 1648–1651 | $\forall x \notin \mathbb{Q},\ 0 < \limsup \max(R_6, R_{12})$ |

### 3.2 Definition-by-Definition Faithfulness & Anti-Vacuity Check

1. **Multiplicative independence (`MultIndep`, lines 22–23):**
   - `def MultIndep (b c : ℕ) : Prop := ∀ r s : ℕ, 0 < r → 0 < s → b ^ r ≠ c ^ s`.
   - Exact standard definition for integer radices $b, c \ge 2$ (equivalently $\log b / \log c \notin \mathbb{Q}$). Every theorem using `MultIndep` explicitly requires `2 ≤ b`, `2 ≤ c` (or `∀ b ∈ s, 2 ≤ b`). Non-vacuously verified on Hail: holds for `(6, 12)` (`six_twelve_independent`) and fails for `(4, 8)` ($4^3 = 8^2$) and `(b, b)` ($b^1 = b^1$).
2. **Normalized discrepancy gap (`normalizedGap`) and `maxGap`:**
   - Reused directly from `NormalityChecker.Phase62MultiBaseDiscrepancy` (`normalizedGap b x N := (N : ℝ) * (1 - radixDiscrepancy b x N) / (Real.log (N : ℝ)) ^ 2`, `maxGap s hs x N := s.sup' hs (fun b => normalizedGap b x N)`).
   - Verified definitionally (`rfl`) on Hail to match `Phase60AllRadixDiscrepancy.lean` (lines 170, 287, 321, …) and $R_d(N) = N(1 - D_N(x; d))/(\log N)^2$ in `w1-c1-multibase-limsup-astra.md` (§1, lines 12–16), with empirical shifts starting at $n = 0$ (`Basic.lean:15,18–19`, `BinaryDiscrepancy.lean:11–13`).
3. **Prime weights, advantaged orientation, and `limsupScale` (`primeWeight`, `advantageWeight`, `limsupScale`, lines 334–444):**
   - `primeWeight b p = (b.factorization p : ℝ) * Real.log (p : ℝ) / Real.log (b : ℝ)` matches $w_b(p) = v_p(b) \log p / \log b$ in `w1-c1-multibase-limsup-astra.md` (§4, line 212) and `w3-lean-multibase-limsup-sol.md` (line 7).
   - `advantageWeight b c` takes `sup'` over `insert 0 b.primeFactors` of `if primeWeight c p < primeWeight b p then primeWeight b p else 0`. Inserting `0` (where `primeWeight b 0 = primeWeight c 0 = 0`, so the `if` evaluates to `0`) merely witnesses nonemptiness without extra `def` hypotheses; primes $p \notin b.\text{primeFactors}$ have `primeWeight b p = 0 ≤ primeWeight c p` and can never satisfy `primeWeight c p < primeWeight b p`. Under `2 ≤ b`, `2 ≤ c`, `MultIndep b c`, `advantage_exists` and `advantageWeight_attained` prove `advantageWeight b c > 0` and attainment at a prime $p \mid b$ maximizing $w_b(p)$ among primes with $w_b(p) > w_c(p)$.
   - `limsupScale b c = max 2 (max (advantageWeight b c)⁻¹ (advantageWeight c b)⁻¹)` matches $A = \max(2, \rho_b, \rho_c)$ verbatim (§4, lines 218–219), and `frequent_reverse_packing` handles the prime-power boundary case $\rho_b = 1$ uniformly (choosing $t > \max(1, \rho_b)$).
4. **Extended-real `Filter.limsup` in `EReal` and `Irrational x`:**
   - All `limsup` assertions use `Filter.limsup ... Filter.atTop` in `EReal` (`CompleteLinearOrder`), avoiding Mathlib's `ℝ` `ConditionallyCompleteLinearOrder` pitfall where an unbounded-above sequence evaluates to the junk value `0`. Genuine divergence to $+\infty$ evaluates to `⊤ : EReal`, strictly exceeding every real constant `(c : EReal)`.
   - Conversely, in `dependent_pair_exists_irrational_tendsto_zero` and `dependent_family_exists_irrational_tendsto_zero`, the theorems establish **both** `Tendsto ... atTop (𝓝 0)` in `ℝ` and `limsup ... = 0` in `EReal` (real zero, not `⊥`), proving genuine convergence to $0$.
   - `Irrational x` is Mathlib's genuine irrationality predicate (`x ∉ Set.range ((↑) : ℚ → ℝ)`).
5. **Explicit `(6, 12)` constant (`six_twelve_limsup_discrepancy`, lines 1639–1645):**
   - Takes only `{x : ℝ} (hx : Irrational x)` with zero hidden hypotheses, and establishes `((1 / (Real.log 72 * Real.log 2) : ℝ) : EReal) ≤ limsup (fun N => (max (normalizedGap 6 x N) (normalizedGap 12 x N) : EReal)) atTop`.
   - Matches `w1-c1-multibase-limsup-astra.md` (§4.2, line 316: $c(6, 12) = 1 / (\log 72 \cdot \log 2)$) via exact prime factorizations of $6 = 2 \cdot 3$ and $12 = 2^2 \cdot 3$ (`six_twelve_scale : limsupScale 6 12 = 2` since $3^2 > 6$ and $2^4 > 12$).
   - Independently verified on Hail both on `Real.sqrt 2` and jointly with `Phase62MultiBaseDiscrepancy.shared_prime_exists_liminf_max_gap_zero` on `{6, 12}` ($p = 2$), exhibiting an irrational $x$ with simultaneous `liminf = 0` and `limsup ≥ 1 / (log 72 * log 2)` for `(6, 12)`.
6. **Explicit sparse-series converse (`sparseReal`, `sparseReal_irrational`, `sparseReal_tendsto_normalizedGap`, lines 1142–1454):**
   - `sparseReal a := sparseValue a (fun j => 2 ^ (2 ^ (j + 1) : ℕ)) (fun _ => 1)` expands to $\sum_{j \ge 0} a^{-2^{2^{j+1}}} = \sum_{m \ge 1} a^{-2^{2^m}}$ with unit digits at positions $4, 16, 256, 65536, \ldots$ (verified `rfl` on Hail), matching `w1-c1-multibase-limsup-astra.md` (§5, line 326) and `w3-lean-multibase-limsup-sol.md` (line 11).
   - `sparseReal_irrational` clears a putative rational denominator $j = q.\text{den} \ge 1$ at scale $n = \text{position } j$, obtaining an integer $k \in (0, 1)$ from the strict positivity of the tail and $2j < 2^{j+2} \le a^{\text{position}(j+1) - \text{position } j}$.
   - `sparseReal_tendsto_normalizedGap` bounds `farCount (a^r) (sparseReal a) ε N` via `Phase18Synthetic.sparse_near` and `discrepancy_deficit_le` with window width $w = \lfloor \log_2 N \rfloor + 1$ and count bound $V \le \sqrt{(2/\log 2) \log N} + 1$ (using $j^2 \le 2^{j+1}$), giving normalized gap $O((\log N)^{-1/2}) \to 0$ cleanly in every positive power $a^r$ ($r > 0$).
7. **Exact iff dichotomies (`all_irrational_limsup_pos_iff_multIndep`, `all_irrational_family_limsup_pos_iff_exists_multIndep`, lines 1540–1567):**
   - Both equivalences are completely faithful to `w1-c1-multibase-limsup-astra.md` (§1, §§4–5) and `w3-lean-multibase-limsup-sol.md` (line 12).
   - Edge case check: `all_irrational_family_limsup_pos_iff_exists_multIndep` holds cleanly even for singletons `s = {b}` (`2 ≤ b`), where both sides are `False` (verified on Hail for `{2}`), so `hs : s.Nonempty` is exact with no hidden cardinality assumption.
8. **Internal proof faithfulness (`rounded` prefixes, orientation repair, reflected window, unified geometric packing):**
   - `rounded b x n := round (b^n (b - 1) x)` avoids base-$b$ digit-cylinder case splits: a nonzero `jump` between successive rounded numerators satisfies $1 \le |\text{rounded}(n+1) - b \cdot \text{rounded}(n)| \le (b + 1)/2 < b$, forcing both `displacementHit b x n ∨ displacementHit b x (n + 1)` (`jump_hit`, directly interfacing with `Phase62MultiBaseDiscrepancy.radix_gap_mass_of_packed_hits`) and `¬ (b : ℤ) ∣ rounded b x (n + 1)` (`prefix_not_dvd`).
   - `distinct_window` (L264–328) gives the forward doubling alternative with explicit error `< exp (-S)` (`cut_error`, valid for all `b ≥ 2` including `b = 2` where `(1/2) * 2 = 2 - 1`).
   - `valuation_margin` (L448–507) faithfully implements the Wave I §4.2 orientation repair on the **true** marked lengths `lastMark b x (cut b S)` and `lastMark c x (cut c S)`, selecting the radix with larger logarithmic true length $n \log b \ge m \log c$ and proving $v_p(|\text{rounded } b\ x\ n|) \ge \eta n$.
   - `reflected_jump` (L510–580) and `reverse_window` (L582–660) faithfully formalize Bugeaud's reversed-prefix argument with explicit endpoints and nonzero residue $|z| \le b^J < p^v \le |z|$.
   - `eventually_pack_windows` (L667–929) cleanly unifies forward (`reverse = false`, coordinate $i \log d$) and reverse (`reverse = true`, coordinate $N - i$) geometric window packing at a single common horizon $N$, verifying $K_c \le l < N$ and $K_c$-separation before invoking `radix_gap_mass_of_packed_hits`.
9. **Documentation faithfulness (`notes/phase62/w3-lean-multibase-limsup-sol.md`):**
   - Every theorem summary, proof explanation, scope boundary (explicitly stating Wave I §§3–5 elementary bounds and equivalences, with no external input and no overclaim of the §§6–7 Subspace-Theorem divergence to $+\infty$), human-vs-AI peer review disclaimer, and verification receipt metric matches the Lean source and independent Hail runs exactly.

---

## 4. Independent Hail Verification Receipt

All Hail checks were executed over `ssh hail` (never WSL). To ensure a genuinely clean rebuild from scratch without mutating `~/phase62-limsup.fN9XDY` (and without touching `~/NormalityRuns/` or `~/NormalitySearch/`), project sources and `.lake/{config,build}` were copied to an isolated temporary directory `/tmp/r3-multibase-limsup-neon.rpuzVQ` (with `.lake/packages` symlinked read-only), **all** pre-existing `Phase62MultiBaseLimsup*` artifacts were deleted (`prebuild_artifacts_remaining=0`), and the temporary directory was deleted automatically on exit.

### 4.1 Toolchain

```text
Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
```

### 4.2 Clean Single-Module Build

```text
$ find "$TMPDIR/.lake/build" -name 'Phase62MultiBaseLimsup*' -delete
prebuild_artifacts_remaining=0

$ /usr/bin/time -f "elapsed=%es user=%Us sys=%Ss" lake build NormalityChecker.Phase62MultiBaseLimsup
ℹ [7626/7651] Replayed NormalityChecker.ClassicalDigitObstructions
  (3 cached upstream ring_nf info messages from ClassicalDigitObstructions.lean:1948, 1955, 2137)
✔ [7650/7651] Built NormalityChecker.Phase62MultiBaseLimsup (10s)
Build completed successfully (7651 jobs).
elapsed=11.78s user=29.14s sys=1.86s
lake_build_exit=0
```

- Diagnostics in `NormalityChecker/Phase62MultiBaseLimsup.lean`: **0 errors, 0 warnings, 0 infos**.

### 4.3 Standalone Kernel Verification (`leanchecker`)

```text
$ /usr/bin/time -f "elapsed=%es user=%Us sys=%Ss" lake env leanchecker NormalityChecker.Phase62MultiBaseLimsup
elapsed=5.61s user=2.31s sys=3.32s
leanchecker_exit=0
```

### 4.4 Independent Metaprogramming & `#print axioms` Audit

Executed a temporary script `$TMPDIR/NeonAudit.lean` against the freshly compiled module to (a) enumerate all 204 constants in `env.header.moduleData[modIdx]!.constNames` and check `Lean.collectAxioms` against `{propext, Classical.choice, Quot.sound}` on **every** constant (public, private, and compiler-generated), (b) run explicit `#print axioms` on all 17 user-written public declarations, and (c) typecheck 12 concrete downstream instantiations and definitional equalities:

```text
TOTAL_MODULE_CONSTANTS=204
PUBLIC_CONSTANTS_COUNT=23   (17 user public declarations + 6 compiler-generated eq/_proof lemmas)
PRIVATE_OR_INTERNAL_CONSTANTS_COUNT=181
UNION_OF_AXIOMS=[Quot.sound, Classical.choice, propext]
NONSTANDARD_AXIOM_CONSTANTS_COUNT=0
elapsed=3.16s user=2.06s sys=1.28s
axiom_audit_exit=0
```

Exact `#print axioms` results across all 17 public declarations:

- `MultIndep` — `[propext]`
- `primeWeight` — `[propext, Classical.choice, Quot.sound]`
- `advantageWeight` — `[propext, Classical.choice, Quot.sound]`
- `limsupScale` — `[propext, Classical.choice, Quot.sound]`
- `multIndep_weighted_limsup_ge` — `[propext, Classical.choice, Quot.sound]`
- `multIndep_limsup_discrepancy_ge` — `[propext, Classical.choice, Quot.sound]`
- `multIndep_limsup_discrepancy_pos` — `[propext, Classical.choice, Quot.sound]`
- `sparseReal` — `[propext, Classical.choice, Quot.sound]`
- `sparseReal_irrational` — `[propext, Classical.choice, Quot.sound]`
- `sparseReal_tendsto_normalizedGap` — `[propext, Classical.choice, Quot.sound]`
- `exists_common_radix_of_no_independent_pair` — `[propext, Classical.choice, Quot.sound]`
- `dependent_pair_exists_irrational_tendsto_zero` — `[propext, Classical.choice, Quot.sound]`
- `dependent_family_exists_irrational_tendsto_zero` — `[propext, Classical.choice, Quot.sound]`
- `all_irrational_limsup_pos_iff_multIndep` — `[propext, Classical.choice, Quot.sound]`
- `all_irrational_family_limsup_pos_iff_exists_multIndep` — `[propext, Classical.choice, Quot.sound]`
- `six_twelve_limsup_discrepancy` — `[propext, Classical.choice, Quot.sound]`
- `six_twelve_limsup_discrepancy_pos` — `[propext, Classical.choice, Quot.sound]`

Zero `sorryAx`, zero `Lean.ofReduceBool`, zero `Lean.trustCompiler`, zero custom axioms.

### 4.5 Downstream Instantiation Sanity Checks & Post-Audit Cleanliness

All 12 downstream checks in `$TMPDIR/NeonAudit.lean` typechecked cleanly (exit `0`, zero warnings):
1. `six_twelve_limsup_discrepancy irrational_sqrt_two`,
2. `six_twelve_limsup_discrepancy_pos irrational_sqrt_two`,
3. `all_irrational_limsup_pos_iff_multIndep` negated on dependent pair `(4, 8)` ($4^3 = 8^2$),
4. `all_irrational_family_limsup_pos_iff_exists_multIndep` negated on singleton `{2}`,
5. Combined `(6, 12)` quantifier-separation check: `∃ x, Irrational x ∧ liminf (maxGap {6, 12} ...) = 0 ∧ 1 / (log 72 * log 2) ≤ limsup (max R_6 R_12)`, combining `Phase62MultiBaseDiscrepancy.shared_prime_exists_liminf_max_gap_zero` ($p = 2$) with `six_twelve_limsup_discrepancy`,
6. `sparseReal_irrational` for $a = 2$ paired with `sparseReal_tendsto_normalizedGap` in base $2^3 = 8$,
7. Six `rfl` definitional checks confirming exact formulas for `MultIndep`, `primeWeight`, `limsupScale`, `sparseReal`, initial sparse positions `(4, 16, 256, 65536)`, and `normalizedGap`.

Post-audit cleanliness confirmed on Hail: `/tmp/r3-multibase-limsup-neon.*` fully deleted (`CLEAN_TMP`), and `~/phase62-limsup.fN9XDY/NormalityChecker/Phase62MultiBaseLimsup.lean` SHA-256 unchanged (`33bc68ff155dbacc2b65c808e8a1302f850e3f8f97dcbbd306aaecc125ccdc42`).

---

## 5. Severity-Classified Findings

### Critical
None.

### Major
None.

### Minor
1. **Cross-module private coupling via `import all` (`NormalityChecker/Phase62MultiBaseLimsup.lean:4–5`):**
   Lines 4–5 use Lean 4's module-system `import all NormalityChecker.Phase62MultiBaseDiscrepancy` and `import all NormalityChecker.Phase56ClassicalRecurrence` to access private helpers (`base_real_one_lt`, `log_base_pos`, `fraction_separation`, `normalizedGap_nonneg`, `maxGap_nonneg`, `eventually_log_pow_lt_rpow`, `floor_log_bounds`). This follows existing repository convention (`Phase62MultiBaseDiscrepancy.lean:7`, `Phase56ClassicalRecurrence.lean:4–5`) and has zero soundness, axiom, or `leanchecker` impact; promoting those shared utilities to `public` in a future refactor would remove coupling to private signatures across modules.
2. **Scope boundary relative to full `w1-c1-multibase-limsup-astra.md` (accurately disclosed in `w3-lean-multibase-limsup-sol.md:3`):**
   `Phase62MultiBaseLimsup.lean` formalizes the complete elementary theory of Wave I §§3–5 (explicit positive `limsup` bounds `1 / log A` and `1 / ((log b + log c) log A)`, the `(6, 12)` constant `1 / (log 72 * log 2)`, the explicit doubly-exponential sparse-series converse, and both pair and finite-family positive-`limsup` iff equivalences). Two non-elementary or alternate-observable parts of `w1-c1-multibase-limsup-astra.md` remain paper-only outside this module: (a) the Subspace-Theorem upgrade to `limsup = +∞` (§§6–7, relying on Schlickewei's $p$-adic Subspace Theorem as external input), and (b) bare digit-change / nonzero-digit count theorems ($\mathrm{DC}_d, \mathrm{NZ}_d$), which the Lean proof bypasses by routing directly from rounded-numerator jumps to `displacementHit` and `radix_gap_mass_of_packed_hits`. `w3-lean-multibase-limsup-sol.md` states this scope accurately with zero overclaiming, so no change is required for acceptance.

### Nit
1. **Unused `2 / (w - t)` term in `reverse_window` cutoff `C` (`line 604`):**
   Line 604 defines `C := max 1 (max (2 / (w - t)) (max ((L + E + 1) / (t * E - L)) (2 / (t - 1))))`, though `hiu : N ≤ i + H` (line 654) together with `H ≤ t * S ≤ w * S` already closes the upper bound without referencing `2 / (w - t)`. Completely harmless (only enlarges an existential constant).
2. **No indexed-family (`ι → ℕ`, repeated radices) wrapper matching `Phase62MultiBaseDiscrepancy.lean:941`:**
   `all_irrational_family_limsup_pos_iff_exists_multIndep` is stated on nonempty `s : Finset ℕ` (deduplicated). Because deduplication preserves `maxGap` and the presence of an independent pair (as noted in `w1-c1-multibase-limsup-astra.md:28`), an indexed-family wrapper is optional and straightforward if desired for API symmetry with `Phase62MultiBaseDiscrepancy`.
3. **Phase 62 integration wiring reminder (`NormalityChecker.lean` and `Audit.lean`):**
   Expectedly for a write-scoped Wave III deliverable, `NormalityChecker.Phase62MultiBaseLimsup` is not yet imported in `NormalityChecker.lean` or registered in `Audit.lean` (`0` matches in both files). Both should be added during Phase 62 integration before the final gate verification.
4. **Doc-comment substring `"admits"` (`lines 1508, 1520`):**
   Whole-word forbidden-token scan has `0` hits across all checked tokens; the only substring matches for `admit` are the ordinary English verb `"admits"` in doc comments at lines 1508 and 1520.

---

## 6. Final Verdict

**Verdict: `Accept`**

`NormalityChecker/Phase62MultiBaseLimsup.lean` is a clean, mathematically faithful, non-vacuous, zero-warning, kernel-verified Lean 4.36.0 formalization of the Wave I §§3–5 elementary multibase `limsup` discrepancy bounds, the `(6, 12)` explicit constant `1 / (log 72 * log 2)`, the doubly-exponential `sparseReal` converse, and both pair and nonempty finite-family positive-`limsup` iff characterizations. Independent clean Hail rebuild (`prebuild_artifacts_remaining=0`), standalone `leanchecker`, exhaustive 204-constant axiom verification (`[propext, Classical.choice, Quot.sound]` only), forbidden-token scan (`0` hits), 12 downstream instantiations/definitional checks, and exact local/Hail SHA-256 parity all pass cleanly, and `notes/phase62/w3-lean-multibase-limsup-sol.md` matches the formalization and receipts without overclaiming.

*(Reminder: Cross-provider AI review is not independent human peer review.)*
