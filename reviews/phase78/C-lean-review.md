# Phase 78 Wave 3 Lean Review · Package C (`NormalityChecker/Phase78Multipliers.lean`)

- **Reviewer:** Wave 3 independent cross-provider referee (Antigravity Gemini Neon)
- **Reviewed commit:** `cf0af4e0ce2fb502476a3e79d0ba1a37d0a1ee62` (tree `156a52796c5713604714b9ac2a0d92281730e879`)
- **Reviewed Lean file:** `NormalityChecker/Phase78Multipliers.lean` (688 lines, SHA-256 `73867ce92fa2a389081903e0d80f7a640e6ca8503223b6308a4bc1a20e091f8c`)
- **Reference documents:**
  - `notes/phase78/Multipliers/README.md` (§§C1–C3, Wave 3 interfaces)
  - `reviews/phase78/C-review.md` (Wave 2 mathematical audit)
  - `NormalityChecker/SimpleNormalityKernel.lean` (`wordAt`, `wordAt_lt`) and `NormalityChecker/Basic.lean` (`shift`)
- **Evidence discipline:** Cross-model review is not independent human peer review. Only declarations compiled by the Lean 4 kernel are labeled `Kernel-verified`; unformalized results from `notes/phase78/Multipliers/README.md` remain `Paper proof`. No permanent benchmark status changes.

---

## 1. Verdict Summary by Theorem Group

| Group | Declarations (`Phase78Multipliers.lean`) | README Target | Evidence Label | Verdict | Notes |
| --- | --- | --- | --- | --- | --- |
| **Header & helpers** | Module boilerplate, `shift_add`, `irrational_pow_mul` (`L1–57`) | Wave 3 interface / F4 | `Kernel-verified` | **ACCEPT** | Uses Lean 4.36 `module`, `public import`, `@[expose] public section`, `set_option autoImplicit false`; imports `SimpleNormalityKernel` directly (resolves Wave 2 Finding F4). |
| **§1 · C1 Simultaneous separation** | `common_cut`, `common_cut_strict` (`L58–215`) | §C1 (`README.md:27–60`, `L225–228`) | `Kernel-verified` | **ACCEPT** | Exact universal-integer form matching §C1 (both `≥` and strict `>`), valid for all irrational `x : ℝ` (including negative `x`), `Q ≥ 1`, `N ≥ 0`. |
| **§2 · C2 Finite injection** | `cut_card`, `eventual_card` (`L216–291`) | §C2 (`README.md:62–77`, `L230–245`) | `Kernel-verified` | **ACCEPT** | Matches Wave 3 interfaces verbatim; handles `S = ∅`, `0 ∈ S`, negative `x`, `Q = 1`, and `ℕ` truncated subtraction in `hdiam`. |
| **§3 · C2 Subword-offset bridge** | `wordAt_subword` (`L292–331`) | §C2 (`README.md:78–80`, `L252–253`) | `Kernel-verified` | **ACCEPT** | Resolves Wave 2 Finding F5 for all `y : ℝ`, `b ≥ 2`, `i + L ≤ k`, keeping leading zeros and covering `L = 0`, `k = 0`. |
| **§4 · C2 Forbidden-word language & bounds** | `ContainsWordAt`, `ContainsWord`, `avoidingCodes`, `mem_avoidingCodes`, `avoidingCodes_mono`, `eventually_mem_avoidingCodes`, `eventual_avoid_finset_card`, `interval_avoid_card`, `interval_avoid_card_pred`, `lt_pow_one_add_log`, `interval_avoid_card_log`, `eventual_avoid_any_card` (`L332–460`) | §C2 (`README.md:3–25, 62–89`) | `Kernel-verified` | **ACCEPT** | Full C2 forbidden-word counting bound (`Q = M`, `Q = M - 1` for `M ≥ 2`, displayed `k = 1 + Nat.log b ((b+1)*M)`) and deduplicated union bound (`F : Finset (ℕ × ℕ)`). |
| **§5a · C3 Single-digit count & upper bound** | `card_avoidingCodes_digit`, `interval_avoid_digit_card`, `interval_avoid_digit_card_log` (`L461–572`) | §C3 upper bound (`README.md:93–98`) | `Kernel-verified` (discrete bound) | **ACCEPT** | Proves exact `(avoidingCodes b k {(1, a)}).card = (b - 1)^k` and interval bounds `≤ min M ((b - 1)^k)` and `≤ min M ((b - 1)^(1 + Nat.log b ((b+1)*M)))` for all `b ≥ 2`, `a < b`. Real-exponent step `(b-1)(b+1)^α M^α` and factorial lower bound remain `Paper proof`. |
| **§5b · C3 Binary recurrence** | `binary_digit_frequently`, `binary_digit_frequently'`, `binary_exceptional_eq_empty`, `binary_exceptional_card_eq_zero` (`L573–688`) | §C3 binary case (`README.md:100–101`) | `Kernel-verified` | **ACCEPT** | Proves every positive multiple of an irrational hits `0` and `1` infinitely often in base 2, so any finite set of positive multipliers eventually avoiding a binary digit is empty (`card = 0`). Properly requires `0 < m`. |

**Overall verdict:** **ACCEPT**. Zero mathematical errors, zero silent weakenings, zero vacuous hypotheses, zero forbidden escapes, and clean compilation/axiom audit on Hail.

---

## 2. Complete Public Declaration Audit (3 Definitions, 21 Theorems)

### 2.1 §1 · C1 Simultaneous Separation (`L58–215`)
1. **`common_cut`** (`L63–183`): For `2 ≤ b`, `0 < Q`, `Irrational x`, `N : ℕ`, yields `n ≥ N` such that `∀ q, 0 < q → q ≤ Q → ∀ a : ℤ, 1 ≤ ((b + 1) * Q) * |q * (b^n * x) - a|`.
   - Since `((b : ℝ) + 1) * Q > 0`, this is equivalent to `‖q b^n x‖ ≥ 1 / ((b + 1) * Q)` for all `1 ≤ q ≤ Q`, matching `README.md:29–35` and the Wave 3 interface (`README.md:225–228`) identically.
   - Proof faithfully implements the determinant contradiction (`(b : ℤ) * q(n+1) * a n = q n * a(n+1)`), signed error recursion `e (n + 1) = b * e n` (`e n = b^n * x - a n / q n`), `|e n| < 1`, `e N ≠ 0` by `irrational_pow_mul`, and unboundedness of `b^j`.
2. **`common_cut_strict`** (`L186–214`): Upgrades `1 ≤ ...` to `1 < ...` by ruling out equality via irrationality of `b^n * x`, matching `README.md:37–38`.

### 2.2 §2 · C2 Finite Injection (`L216–291`)
3. **`cut_card`** (`L220–276`): Given `hb : 2 ≤ b`, `_hQ : 0 < Q`, `hk : (b + 1) * Q ≤ b ^ k`, separating cut hypothesis `hcut` at `n`, `S A : Finset ℕ`, `hdiam : ∀ m ∈ S, ∀ l ∈ S, m - l ≤ Q`, and `hmem : ∀ m ∈ S, wordAt b k (m * x) n ∈ A`, proves `S.card ≤ A.card`.
   - Matches `README.md:230–237` verbatim. Properly avoids requiring `Irrational x`.
   - Uses `Finset.card_le_card_of_injOn`: for `l < m` in `S`, equal floors `⌊b^k {m b^n x}⌋₊ = ⌊b^k {l b^n x}⌋₊` force `b^k * |{m y} - {l y}| < 1` (strict, from half-open intervals), contradicting `hcut (m - l) ... (⌊m y⌋ - ⌊l y⌋)` and `(b + 1) * Q ≤ b^k`.
   - Minor note: `_hQ : 0 < Q` is unused in the proof body because `hdiam` with `Q = 0` already forces `S.card ≤ 1` (so `l < m` is vacuous); keeping `_hQ` matches the Wave 3 interface signature and keeps `Q ≥ 1` uniform.
4. **`eventual_card`** (`L280–290`): Replaces single-cut `hcut`/`hmem` with `Irrational x` and `∀ m ∈ S, ∀ᶠ n in atTop, wordAt b k (m * x) n ∈ A`.
   - Matches `README.md:239–245` verbatim; uses `Filter.eventually_all_finset` + `common_cut` + `cut_card` (works for `S = ∅` without needing `S.Nonempty`).

### 2.3 §3 · C2 Subword-Offset Bridge (`L292–331`)
5. **`wordAt_subword`** (`L296–330`): For `2 ≤ b`, `i + L ≤ k`, `n : ℕ`, `y : ℝ`:
   `(wordAt b k y n / b ^ (k - i - L)) % b ^ L = wordAt b L y (n + i)`.
   - Directly closes Wave 2 Finding F5. Uses `Nat.floor_div_natCast`, `shift_add`, `Nat.floor_add_natCast`, `Nat.add_mul_mod_self_left`, and `wordAt_lt`.
   - Preserves leading zeros and holds identically for negative `y` because `shift b y n = Int.fract ((b : ℝ)^n * y) ∈ [0, 1)`.

### 2.4 §4 · Forbidden-Word Language & Interval/Union Bounds (`L332–460`)
6. **`ContainsWordAt`** (`L335–336`): `i + L ≤ k ∧ (c / b ^ (k - i - L)) % b ^ L = w`.
7. **`ContainsWord`** (`L339`): `∃ i, ContainsWordAt b k L w c i`.
8. **`avoidingCodes`** (`L344–345`): `(Finset.range (b ^ k)).filter fun c => ∀ p ∈ F, ¬ ContainsWord b k p.1 p.2 c`.
   - Tests every start `0 ≤ i ≤ k - L` (overlaps included); restricts `c < b^k`; words with `L > k` impose no condition (matching `README.md:11–13, 80`).
9. **`mem_avoidingCodes`** (`L347–351`): Exact membership equivalence `c ∈ avoidingCodes b k F ↔ c < b^k ∧ ∀ p ∈ F, ¬ ContainsWord b k p.1 p.2 c`.
10. **`avoidingCodes_mono`** (`L353–357`): Contravariance `F ⊆ G → avoidingCodes b k G ⊆ avoidingCodes b k F`.
11. **`eventually_mem_avoidingCodes`** (`L361–376`): If `∀ p ∈ F, ∀ᶠ n in atTop, wordAt b p.1 y n ≠ p.2`, then `∀ᶠ n in atTop, wordAt b k y n ∈ avoidingCodes b k F`.
    - Because `F` is a `Finset`, `∀ p ∈ F, ∀ᶠ n` is equivalent to `∃ N, ∀ n ≥ N, ∀ p ∈ F` (`README.md:13–15`).
12. **`eventual_avoid_finset_card`** (`L380–387`): Diameter-`Q` form: `S.card ≤ (avoidingCodes b k F).card` for `(b + 1) * Q ≤ b^k`.
13. **`interval_avoid_card`** (`L403–412`): For `1 ≤ M`, `(b + 1) * M ≤ b^k`, `S ⊆ Finset.Ico H (H + M)`: `S.card ≤ min M (avoidingCodes b k F).card`.
14. **`interval_avoid_card_pred`** (`L415–422`): Sharper `M ≥ 2` form requiring only `(b + 1) * (M - 1) ≤ b^k` (matching `README.md:23, 74`).
15. **`lt_pow_one_add_log`** (`L425–429`): `(b + 1) * M < b ^ (1 + Nat.log b ((b + 1) * M))` for `2 ≤ b`.
16. **`interval_avoid_card_log`** (`L432–436`): Displayed `k = 1 + Nat.log b ((b + 1) * M)` instantiation of `interval_avoid_card` (`README.md:18–19`).
17. **`eventual_avoid_any_card`** (`L440–459`): Union bound for avoiding *at least one* word `p ∈ F`: `S.card ≤ min M (∑ p ∈ F, (avoidingCodes b k {p}).card)`.
    - Applies `eventual_card` once to `F.biUnion (fun p => avoidingCodes b k {p})` and bounds by `Finset.card_biUnion_le`. Because `F : Finset (ℕ × ℕ)` deduplicates elements automatically, this matches the repetition-invariant sum `F_{\mathrm{distinct}}` from `README.md:86` (Wave 2 Finding F1).

### 2.5 §5 · Single Digits & Binary Recurrence (`L461–688`)
18. **`card_avoidingCodes_digit`** (`L496–553`): For `2 ≤ b`, `a < b`, `k : ℕ`, `(avoidingCodes b k {(1, a)}).card = (b - 1) ^ k`.
    - Proved cleanly by induction on `k` via the explicit bijection `c ↦ (c / b, c % b)` (`Finset.card_nbij'`) and `containsWord_one_succ`. Exact at `k = 0` (`avoid_digit_zero` gives `{0}`, card `1 = (b - 1)^0`) and `b = 2` (`1^k = 1`).
19. **`interval_avoid_digit_card`** (`L557–564`): `S.card ≤ min M ((b - 1) ^ k)` for `2 ≤ b`, `a < b`, `1 ≤ M`, `(b + 1) * M ≤ b^k`.
20. **`interval_avoid_digit_card_log`** (`L567–571`): `S.card ≤ min M ((b - 1) ^ (1 + Nat.log b ((b + 1) * M)))`.
21. **`binary_digit_frequently`** (`L593–663`): For `Irrational x`, `0 < m`, `a < 2`, `N : ℕ`, yields `n ≥ N` with `wordAt 2 1 (m * x) n = a`.
    - Splits into `a = 0` (`1 - shift 2 y (N + j) = 2^j * (1 - shift 2 y N)`, bounded by `1`) and `a = 1` (`shift 2 y (N + j) = 2^j * shift 2 y N`, positive by irrationality of `2^N * m * x`, bounded by `1/2`).
22. **`binary_digit_frequently'`** (`L666–668`): `∃ᶠ n in atTop, wordAt 2 1 (m * x) n = a`.
23. **`binary_exceptional_eq_empty`** (`L672–679`): For `Irrational x`, `a < 2`, `S : Finset ℕ` with `∀ m ∈ S, 0 < m`, if every `m ∈ S` eventually avoids binary digit `a`, then `S = ∅`.
24. **`binary_exceptional_card_eq_zero`** (`L682–686`): `S.card = 0` under the same hypotheses.

---

## 3. Convention & Edge-Case Audit

| Edge Case / Convention | Behavior in `Phase78Multipliers.lean` | Assessment |
| --- | --- | --- |
| **`wordAt` & negative `x`** | `wordAt b L y n = ⌊(b : ℝ)^L * Int.fract ((b : ℝ)^n * y)⌋₊` (`SimpleNormalityKernel.lean:65`, `Basic.lean:15`). `Int.fract z = z - ⌊z⌋ ∈ [0, 1)` for all `z : ℝ`, including `z < 0`. `shift_add`, `common_cut`, `cut_card`, `wordAt_subword`, and `binary_digit_frequently` all hold identically for negative `x`. | **Exact match** with `README.md:6–9`. |
| **`Finset.Ico H (H + M)`** | `m ∈ Finset.Ico H (H + M) ↔ H ≤ m ∧ m < H + M`, i.e., `{H, ..., H + M - 1}` of cardinality `M` and diameter `≤ M - 1` for `M ≥ 1`. | **Exact match** with `README.md:4`. |
| **`Nat.log b ((b + 1) * M)`** | For `b ≥ 2` and `M ≥ 1`, `(b + 1) * M ≥ 3 > 0`, so `Nat.log b ((b + 1) * M) = ⌊log_b ((b + 1) * M)⌋`, and `lt_pow_one_add_log` yields `(b + 1) * M < b ^ (1 + Nat.log b ((b + 1) * M))` (also holds at `M = 0`). | **Exact match** with `README.md:19`. |
| **`0 ∈ S` and `H = 0`** | `cut_card`, `eventual_card`, `interval_avoid_card*`, `eventual_avoid_any_card`, and `interval_avoid_digit_card*` allow `H = 0` / `0 ∈ S` (strictly more general than `README.md:4`'s `H ≥ 1`). Verified sound: if `0 ∈ S`, `wordAt b k (0 * x) n = 0` and every `m > 0` in `S` has `q = m - 0 = m ∈ [1, Q]`, separating `{m b^n x}` from `0 = {0 * b^n x}` by `≥ 1/((b+1)Q) ≥ b^{-k}`. Meanwhile `binary_exceptional_eq_empty` / `binary_exceptional_card_eq_zero` properly require `hpos : ∀ m ∈ S, 0 < m`, because `m = 0` has `wordAt 2 1 0 n = 0 ≠ 1` for all `n`. | **Sound** (strict strengthening where valid; exact restriction where required). |
| **`S = ∅` and `F = ∅`** | `S = ∅` works everywhere (`S.card = 0`, `eventually_all_finset ∅` needs no `Nonempty`). For `F = ∅`, `avoidingCodes b k ∅ = range (b^k)` (card `b^k`), giving `S.card ≤ min M (b^k) = M` in `interval_avoid_card`, and `S = ∅`, `S.card ≤ min M 0 = 0` in `eventual_avoid_any_card`. | **Exact match** with `README.md:81–87`. |
| **`L = 0` (pair `(0, w) ∈ F`)** | `README.md:5` restricts `F` to nonempty strings, whereas Lean accepts arbitrary `F : Finset (ℕ × ℕ)`. If `(0, 0) ∈ F`, then `ContainsWord b k 0 0 c` holds for every `c, k` (since `i = 0 ≤ k` and `x % 1 = 0`), making `avoidingCodes b k F = ∅`; simultaneously `wordAt b 0 y n = 0` always, making `havoid` force `S = ∅`. If `(0, w) ∈ F` with `w ≥ 1`, both `ContainsWord` and `wordAt b 0 y n = w` are always false (no-op). Only caveat for future users: `A_F(0) = 1` (`avoidingCodes b 0 F = {0}`) requires `(0, 0) ∉ F`. | **Consistent**; no vacuity or unsoundness. |
| **`w ≥ b^L` (out-of-range code)** | For `b ≥ 2` and `w ≥ b^L`, `(c / b^(k - i - L)) % b^L < b^L ≤ w`, so `ContainsWord b k L w c` is always false; by `wordAt_lt`, `wordAt b L y n ≠ w` is always true. Both sides treat out-of-range codes as no-ops. | **Consistent**; no convention mismatch. |
| **`M = 1`** | `interval_avoid_card` requires `hM : 1 ≤ M` and `(b + 1) * 1 ≤ b^k` (giving `S.card ≤ min 1 (avoidingCodes b k F).card`), matching `README.md:22`. `interval_avoid_card_pred` properly requires `hM : 2 ≤ M` so `Q = M - 1 ≥ 1`. | **Exact match** with `README.md:22–23`. |
| **Forbidden constructs** | Regex scan for `sorry`, `axiom`, `native_decide`, `admit`, `unsafe`, `implemented_by`, `extern`, `partial`, `opaque` returned **0 matches**. Only `set_option autoImplicit false` and scoped/local `Classical` appear. | **Clean**. |

---

## 4. Independent Hail Compilation & Axiom Audit

### 4.1 Standalone Compilation on Hail (without modifying `~/wave3b-timing`)
Command executed from the repository worktree at commit `cf0af4e0ce2fb502476a3e79d0ba1a37d0a1ee62` (streaming raw UTF-8 bytes to preserve Unicode):

```powershell
cmd /c "type NormalityChecker\Phase78Multipliers.lean" | ssh hail 'cat > /tmp/p78_mult_rev.lean && sha256sum /tmp/p78_mult_rev.lean && export PATH="$HOME/.elan/bin:$PATH" && cd ~/wave3b-timing && lake env lean /tmp/p78_mult_rev.lean; ec=$?; rm -f /tmp/p78_mult_rev.lean; exit $ec'
```

- **Remote SHA-256:** `73867ce92fa2a389081903e0d80f7a640e6ca8503223b6308a4bc1a20e091f8c` (matches local `Get-FileHash` byte-for-byte)
- **Lean version on Hail:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`
- **Result:** **Exit code `0`**, zero errors, zero warnings (wall time 12s).

### 4.2 `#print axioms` Audit on All 24 Public Declarations
Executed via `/tmp/p78_mult_axioms.lean` on Hail (appending `#print axioms` for all 21 public theorems and 3 public definitions, then deleting `/tmp/p78_mult_axioms.lean`). **Exit code `0`**.

- **All 21 public theorems** (`common_cut`, `common_cut_strict`, `cut_card`, `eventual_card`, `wordAt_subword`, `mem_avoidingCodes`, `avoidingCodes_mono`, `eventually_mem_avoidingCodes`, `eventual_avoid_finset_card`, `interval_avoid_card`, `interval_avoid_card_pred`, `lt_pow_one_add_log`, `interval_avoid_card_log`, `eventual_avoid_any_card`, `card_avoidingCodes_digit`, `interval_avoid_digit_card`, `interval_avoid_digit_card_log`, `binary_digit_frequently`, `binary_digit_frequently'`, `binary_exceptional_eq_empty`, `binary_exceptional_card_eq_zero`) and **`avoidingCodes`**:
  - Depend **only** on `[propext, Classical.choice, Quot.sound]`.
- **`ContainsWordAt`** and **`ContainsWord`**:
  - Depend **only** on `[propext]`.
- **Zero non-standard axioms** (no `sorryAx`, no `Lean.ofReduceBool`, no `Lean.trustCompiler`, no custom axioms).
- Confirmed `/tmp/p78_mult_*.lean` removed and `~/wave3b-timing` untouched.

---

## 5. Kernel-Verified vs. Paper-Proof Scope Split

### Kernel-Verified (`NormalityChecker/Phase78Multipliers.lean`)
- **C1 (complete):** Simultaneous separation at cuts `n ≥ N` for all `1 ≤ q ≤ Q` with `‖q b^n x‖ ≥ 1/((b+1)Q)` (`common_cut`) and strict `> 1/((b+1)Q)` (`common_cut_strict`), for all `b ≥ 2`, `Q ≥ 1`, irrational `x ∈ ℝ`.
- **C2 (complete):** Finite injection (`cut_card`, `eventual_card`), subword-offset bridge (`wordAt_subword`), forbidden-word language (`ContainsWordAt`, `ContainsWord`, `avoidingCodes`, `eventually_mem_avoidingCodes`), interval bounds for `Q = M`, `Q = M - 1` (`M ≥ 2`), and displayed `k = 1 + ⌊log_b((b+1)M)⌋` (`eventual_avoid_finset_card`, `interval_avoid_card`, `interval_avoid_card_pred`, `interval_avoid_card_log`), and deduplicated union bound (`eventual_avoid_any_card`).
- **C3 (upper bound + binary case):** Exact single-digit avoiding count `A_{\{a\}}(k) = (b - 1)^k` (`card_avoidingCodes_digit`), discrete single-digit interval upper bounds `≤ min M ((b - 1)^k)` and `≤ min M ((b - 1)^(1 + Nat.log b ((b + 1) * M)))` (`interval_avoid_digit_card`, `interval_avoid_digit_card_log`), and full binary recurrence / empty exceptional set (`binary_digit_frequently`, `binary_digit_frequently'`, `binary_exceptional_eq_empty`, `binary_exceptional_card_eq_zero`).

### Remaining `Paper proof` (not formalized in `Phase78Multipliers.lean`)
- **C3 real-exponent inequality:** `(b - 1)^(1 + ⌊log_b((b + 1)M)⌋) ≤ (b - 1)(b + 1)^α M^α` for `b ≥ 3` and `α = log_b(b - 1)`.
- **C3 matching lower-bound construction:** Irrationality and no-carry tail expansion of `z = ∑_{j ≥ 3} b^{-j!}` (and `1 - z` for `a = 0`), exact count `(b - 1)^h - 1` on `[1, b^h - 1]`, asymptotic ratio `→ 1`, padded `0^L s 0^L` characterization, and binary `{01}` control (`A(k) = k + 1` with `E = 0`).
- **C4 (entire section):** Extinct case `A_F(t) = 0 ⇒ E = 0`, submultiplicative Fekete limit `A_F(k)^{1/k} → ρ`, explicit `t`-split bound `b^{t-1} R (b+1)^{log_b R} M^{log_b R}`, suffix-automaton rational generating function & polynomial correction `O_{b,F}((1 + log M)^{s-1} M^{log_b ρ})`, and aligned base-`B = b^L` simultaneous-recurrence uniform density-one bound.

### Non-Blocking Phase Closeout Reminder
- Before phase closeout, assign `NormalityChecker/Phase78Multipliers.lean` to a build unit in `docs/data/lean-units.toml`, run `python3 scripts/lean_units.py sync` and `check`, `lake build`, and refresh `docs/data/declarations.json` via `readme_theorems.lean` (per `AGENTS.md`).
