# Phase 49 R-B-Pair: adversarial review of the Lean pair-separation module

Reviewer: R-B-Pair-Opus (`claude-opus-5-5`). Targets: [`NormalityChecker/LambertPairSeparation.lean`](../../NormalityChecker/LambertPairSeparation.lean), SHA-256 `66540016…d216`, and [`w2-b-lambert-pair-separation-sol.md`](w2-b-lambert-pair-separation-sol.md), both by Sol (Codex, `gpt-6.2-sol`).

**This is a cross-provider AI review. It is not independent human peer review.**

## Verdict: **Revise** (integration only)

The mathematics, the formal statements and the kernel proofs are **accepted as written**. I found no vacuity, no hidden hypothesis, no off-by-one in the witness rules, the counts or the tail bound, and no axiom beyond `propext`, `Classical.choice` and `Quot.sound`. The revision concerns one item. It is a **Major** integration defect: the file is the only non-`module` source in `NormalityChecker/`, so the `module` root `NormalityChecker.lean` cannot import it (finding M1). Fixing it is mechanical, but the converted file must be rebuilt and re-audited before the result is registered as **Kernel-verified** in the release gate.

| ID | Severity | Finding |
| --- | --- | --- |
| M1 | **Major** | The file has no `module` header. A `module` cannot import it. It is outside the default `lake build` target, `Audit.lean` and the theorem index. |
| m1 | Minor | `chainA_level12` and `chainB_level12` are private, but they are the certificates behind the public `pairFreq_separation_strong`, and the note cites them. |
| m2 | Minor | Only the truncated-subtraction form `cyclicPairCount_step` is public. The exact additive identity `cyclicPairCount_step_add` is private. |
| m3 | Minor | The `lambertPairFreq` docstring ("also the actual pair frequency") holds only under `ValidMultipliers`. Outside it, `limUnder` returns an unspecified value. |
| m4 | Minor | The headline `exists_lambert_pair_separation` omits the wholly-contained-pairs formulation. That formulation is proved, but only in a separate universal theorem. |
| — | Critical | None. |

## 1. Hail replay receipts (read-only)

Checkout `~/phase38-full-gate`, with `PATH` prefixed by `$HOME/.elan/bin` and `$HOME/.nvm/versions/node/v24.22.1/bin`. I ran no `lake build` and no git command, locally or on Hail.

```text
$ lake --version ; lean --version
Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)

$ sha256sum NormalityChecker/LambertPairSeparation.lean NormalityChecker/LambertActualDigits.lean \
            NormalityChecker/LambertDivisibilitySpectrum.lean NormalityChecker/SimpleNormalityKernel.lean
66540016a8f8814a3c4049866fd02a5614457e6e3b0123195b7fdcfa6410d216  NormalityChecker/LambertPairSeparation.lean
5512405e5262bf9528c180056e34875b618163f0f547a6e61ff08b220500ed23  NormalityChecker/LambertActualDigits.lean
ff37c1387d2843e9b49f834801c4f3720d1a86d31dfa5c01ec2101948b85f2dd  NormalityChecker/LambertDivisibilitySpectrum.lean
bae3c28f737d1044023ac5797204714de450a3b9586a45c9f0c9cadb199aec75  NormalityChecker/SimpleNormalityKernel.lean
```

- **SHA-256.** The local, Hail and Sol values agree for `LambertPairSeparation.lean` (`66540016…d216`) and `LambertActualDigits.lean` (`5512405e…ed23`). `LambertDivisibilitySpectrum.lean` also agrees. The local working copy of `SimpleNormalityKernel.lean` hashes to `95ec15d6…`, because git checked it out with CRLF line endings. With `\r` stripped it hashes to `bae3c28f…`, the Hail value. The contents are identical.
- **Forbidden tokens.** A whole-word `grep -nwE` for `sorry|admit|axiom|native_decide|unsafe|implemented_by|extern|opaque` found zero matches in both new files, locally and on Hail (grep exit 1 each time).
- **`lake build --no-build NormalityChecker.LambertPairSeparation`** printed `All targets up-to-date (8097 jobs).` and exited 0. The `.olean` is dated `Dec 5 10:28`.
- **`lake env leanchecker NormalityChecker.LambertPairSeparation`** exited 0 with no output, in 6.5 s wall time.
- **Independent axiom and restatement audit** (`lake env lean /tmp/audit_r_b_pair.lean`, file SHA-256 `978ca6fd85f349aa53155ebb1695d57367556cce3a20391fad7c612008dfbead`) exited 0. All 26 public declarations (8 `def` and 18 `theorem`) report `[propext, Classical.choice, Quot.sound]`. The output contained 0 `sorryAx` lines and 0 error or warning lines. Every audit theorem in §3 also reports exactly those three axioms.
- **Extra read-only checks.**
  - `lake env lean NormalityChecker/LambertPairSeparation.lean` re-elaborates the source and writes no artifacts. It exited 0 with no output: no linter warnings and no `open private` diagnostics.
  - A two-line probe `module` / `import NormalityChecker.LambertPairSeparation` failed with `error: cannot import non-`module` NormalityChecker.LambertPairSeparation from `module`` (finding M1).
- **Cleanup.** I deleted `/tmp/audit_r_b_pair.lean` and its output file. `ls /tmp/audit_r_b_pair*` reports `No such file or directory`. A copy of the audit source remains outside the repository in this session's scratchpad.

Sol's 26 axiom lines in the note match my independent run line for line.

## 2. Witness rules: verbatim match with Phase 49 §A

The witness rules match [Lane A §4](w1-a1-pair-separation-opus.md#4-the-two-chains). The multiplier `m k` gives $a_{k+1}=m_ka_k$, and `m 0` is ignored by `multiplier`.

| Index | Lane A | `blockMultiplier false r c` (A) | `blockMultiplier true r c` (B) |
| --- | --- | --- | --- |
| 1, 2, 3 | stem $(2,2,5)$ | `stem` = 2, 2, 5 | 2, 2, 5 |
| $4r$ | A: 2; B: 2 at $r=1$, 18 at $r\ge2$ | `2` | `if r != 1 then 18 else 2` |
| $4r+1$, $4r+2$ | A: 4; B: 3 at $r=1$, 4 at $r\ge2$ | `4` | `if r == 1 then 3 else 4` |
| $4r+3$ | A: $17c_r-9$; B: 2 at $r=1$, $17c_r-1$ at $r\ge2$ | `17*c-9` | `if r = 1 then 2 else 17*c-1` |

- **Block offsets.** `witnessStage` fills index `i` exactly when `i / 4 = s+1` and selects the slot by `i % 4`. `witness_block` rewrites `(4r+j)/4 = r` and `(4r+j)%4 = j` for `j < 4`. There is no off-by-one among $4r,\dots,4r+3$, and the public `chainA_block`, `chainB_first_block` and `chainB_block` state the four slots explicitly.
- **Own carry.** The public theorems use `blockCarry chainA r` and `blockCarry chainB r` for each chain's own carry. By definition (checked by `rfl` in the audit), `blockCarry m r = multiplicity 2 (prefixWord m (4r+3) + 1) - 1`. That is $t_{4r+3}-1$, the trailing-ones count of $w_{4r+3}$ minus one, and it is the carry the brief specifies.
- **How the construction reaches the own carry.** The stage computes the carry from a placeholder chain whose block-$r$ entries default to 2. `blockCarry_causal` (agreement below $4r$) then transfers it to the completed chain.
- **Truncated subtraction.** `17*c-9` and `17*c-1` are ℕ-subtractions. They are exact because `blockCarry_pos` gives $c\ge1$, so the values are at least 8 and at least 16.
- **Uniqueness, checked independently.** I proved `AuditRB.chainA_unique` and `AuditRB.chainB_unique` in the audit. Any `m` with `∀ k, 2 ≤ m k` and `m 0 = 2` that satisfies the Lane A rules, with its own `multiplicity 2 (prefixWord m (4r+3)+1) - 1` written literally, equals `chainA` (respectively `chainB`) at **every** index. The proof is strong induction plus `blockCarry_causal`. So the public block theorems pin the chains down completely. A self-referential rule could otherwise have several solutions or none; this check rules that out.
- **Concrete values.** From public lemmas only (`blockCarry_odd`, `trailingOnes_eleven`), the audit derives `chainA 7 = 8`, `chainA 11 = 42` and `chainB 11 = 50`. These agree with Lane A ($c_1=1$, $c_2=3$) and with the private replay lists `valuesA` and `valuesB`.

## 3. Expanded-definition restatements

The audit file defines its own vocabulary with no project frequency notions:

- `denom` (with $a_1=2$, $a_{k+1}=m_ka_k$) and `word`, proved equal to `chainDenom` and `prefixWord` by `funext` and induction;
- `X m := ∑' j, 1/(2^{denom m (j+1)} - 1)`, proved equal to `lambertReal m`;
- the canonical digit `digit x n := ⌊2·frac(2ⁿx)⌋₊` and the pair code `pairCode x n := ⌊4·frac(2ⁿx)⌋₊`;
- `ones x N`, the number of $n<N$ with digit 1;
- `pairsStart x N`, the number of starts $n\in[0,N)$ with `pairCode = 3`;
- `pairsInside x N`, the number of $n<N$ with $n+1<N$ and `pairCode = 3`. This is written from the "pair wholly inside the prefix" semantics and is proved equal to `wordCount 2 2 x 3 (N-1)`.

The following were then proved from the public API:

```lean
theorem headline_expanded :
    ∃ m n : ℕ → ℕ, ∃ p q : ℝ, (∀ k, 2 ≤ m k) ∧ (∀ k, 2 ≤ n k) ∧
      Tendsto (fun N => (ones (X m) N : ℝ) / N) atTop (𝓝 (10/17)) ∧
      Tendsto (fun N => (ones (X n) N : ℝ) / N) atTop (𝓝 (10/17)) ∧
      Tendsto (fun N => (pairsStart  (X m) N : ℝ) / N) atTop (𝓝 p) ∧
      Tendsto (fun N => (pairsStart  (X n) N : ℝ) / N) atTop (𝓝 q) ∧
      Tendsto (fun N => (pairsInside (X m) N : ℝ) / N) atTop (𝓝 p) ∧
      Tendsto (fun N => (pairsInside (X n) N : ℝ) / N) atTop (𝓝 q) ∧
      p < 163/500 ∧ 163/500 < q
theorem universal_expanded (m) (hm : ∀ k, 2 ≤ m k) : ∃ p,
      Tendsto (fun N => (pairsStart (X m) N : ℝ)/N) atTop (𝓝 p) ∧
      Tendsto (fun N => (pairsInside (X m) N : ℝ)/N) atTop (𝓝 p)
theorem endpoints_expanded (hp : Tendsto (fun N => (pairsStart (X chainA) N : ℝ)/N) atTop (𝓝 p))
    (hq : Tendsto (fun N => (pairsStart (X chainB) N : ℝ)/N) atTop (𝓝 q)) :
    p < 3337/10240 ∧ 47/144 < q
theorem tail_expanded (m) (hm : ∀ k, 2 ≤ m k) (k) (hk : 2 ≤ k)
    (hp : Tendsto (fun N => (pairsStart (X m) N : ℝ)/N) atTop (𝓝 p)) :
    |p - (cyclicPairCount m k : ℝ) / denom m k| ≤ (k : ℝ) / denom m k
```

Together these show that the headline means exactly the mathematical claim:

- it is a statement about canonical greedy binary digits of the real series $x(\mathbf m)$;
- convergence is along `Filter.atTop` over every $N$, not a subsequence;
- the overlapping `11` count is taken from actual digits, not from the periodic proxy;
- both count conventions (starts in $[0,N)$ with one digit of lookahead, and pairs inside $[0,N)$) have the same limit;
- the limits are characterised by `Tendsto` alone.

`endpoints_expanded` and `tail_expanded` take an arbitrary limit `p` and pin it down by `tendsto_nhds_unique`. So no headline conclusion depends on the `limUnder` definition of `lambertPairFreq`.

## 4. Counts, recurrence and tail bound

**`cyclicPairCount`.** It is defined as $\sum_{j<a-1}\mathrm{bit}_j\mathrm{bit}_{j+1}+\mathrm{bit}_{a-1}\mathrm{bit}_0$ in LSB indexing. In the MSB-first word, letter $n$ is bit $a-1-n$. The $a-1$ internal pairs are joined by the wrap pair (last letter = bit 0, first letter = bit $a-1$), giving $a$ cyclic starts. The private `sum_periodicPair` proves this equals the sum over one period of the model stream, and that identity is kernel-checked. I also checked the semantics with `decide` against an independent string count `indCyclic a w`, the number of $n<a$ with letters $n$ and $(n+1)\bmod a$ both 1:

- $D_1$ = `01`: count 0. $D_2$ = `0110`: count 1. This is the $k=1$ subtlety of Lane A §1.3. $D_3$ = `01100111` ($w_3=103$): count 3.
- $D_4$ = `0110011101100111011001110110011101101000` with $a_4=40$: count **13**. This agrees with Lane A's $C_4=13$, both for the stem chain and for `chainA` and `chainB`.
- Wrap-pair sensitivity: with invalid multipliers 1, the word `11` of length 2 gives `cyclicPairCount = 2 = indCyclic`, and `indCyclic 3 5 = 1` for `101`. The definition therefore genuinely includes the wrap start; for valid chains `leading_bit_zero` makes it vanish.

**`cyclicPairCount_step`.** The exact additive identity is $C_{i+1}+(t_i-1)=m_iC_i+y_i$ for $i\ge1$. Here $y_i$ (`carryLeftBit`) is bit $t_i+1$ of $w_{i+1}$, and $t_i-1$ is truncated at $t_i=0$. This is Lane A Lemma 3(4). Reading $y_i$ from $w_{i+1}$ handles $i=1$, where the left neighbour lies in the previous copy. The replay base case $C_1=0$ and the `decide` value $C_2=1$ confirm it. The public ℕ-subtraction form is exact because it follows from the additive form (m2).

**`lambertPairFreq_tail_bound`.** For $i\ge2$, $|\Delta_i|\le\max(y_i,t_i-1)\le i-1$ uses `trailingOnes_le` ($t_i\le i$). Then $(i-1)/a_{i+1}+(i+1)/a_{i+1}=2i/a_{i+1}\le i/a_i$ since $a_{i+1}\ge2a_i$, and telescoping gives $|p-C_i/a_i|\le i/a_i$. The hypothesis $i\ge2$ is genuinely needed: at $i=1$, $\Delta_1=+1$ and $1/4+2/4>1/2$. It matches the $j\ge2$ row of Lane A's §3 table. There is no off-by-one at $k=2$: the inductive step uses `cyclicPairFreq_step_bound` at every $j\ge i\ge2$.

**Actual digits.** `tendsto_lambertReal_pairFreq` combines three facts:

- the uniform bound `actualPairFreq_model_error` ($4\cdot$`majorantTail k`, from the Wave 1B module);
- $|$model $-$ cyclic mean$|\le a/N$;
- convergence of the cyclic means.

The quantifiers run over every $N\ge M$, so the theorem is not a subsequence statement. `tendsto_lambertReal_pairPrefixFreq` rescales by $(N-1)/N\to1$.

**Separation arithmetic.** The level-12 certificates are $4483792/13762560$ for A and $6768248/20736000$ for B. Tail radii $12/a_{12}$ give $p_A<0.3257972<3337/10240=0.3258789$ and $p_B>0.3264003>47/144=0.3263889$. The denominators follow from the multiplier lists: $a_{11}=327680$ and $414720$, then $a_{12}=a_{11}\cdot42$ and $a_{11}\cdot50$. The `replay` valuation table $t_1,\dots,t_{11}=1,0,3,0,1,0,2,0,1,0,4$ matches $t_k=v_2(k+101)$ for $3\le k\le11$, which follows from $w_k\equiv k+100\pmod{256}$.

**One-frequencies.** `tendsto_chainA_oneFreq` and `tendsto_chainB_oneFreq` derive $10/17$ from the stem and the block residual: $9/17$ for A, and $1/17$ mapped to $9/17$ through block 1 for B. They then apply the all-$N$ theorem of Wave 1B. The audit restates both through `ones`.

## 5. `open private`

`open private … from NormalityChecker.LambertActualDigits` and `… from NormalityChecker.LambertDivisibilitySpectrum` (Batteries) elaborate cleanly. Direct elaboration printed no warning. `leanchecker` replays the module with exit 0, and `#print axioms` shows no extra axioms. The mechanism is kernel-sound because the private declarations are ordinary environment constants.

It does have two weaknesses:

- **Fragility.** The module binds 22 private names, such as `bit`, `periodicBit`, `carryDelta`, `word_shift_congr`, `mapAt` and `pair_error_zero`. Renaming any of them upstream breaks this module, and no public interface records the dependency.
- **Module incompatibility.** It works only because the file is not a `module`. Under the Lean module system those private names are visible to non-module importers. The repository's established route for module files is `import all` (used in `CrossRadixStoneham.lean`, `DyadicQuartic.lean` and `DigitRecurrenceConsolidation.lean`). See M1.

## 6. Findings in detail

**M1 (Major, integration).** `LambertPairSeparation.lean` is the only one of 310 files in `NormalityChecker/` without a `module` header. The root `NormalityChecker.lean` is a `module`, and my probe shows that a module cannot import this file. As a result:

- the default `lake build` target cannot reach the file;
- `Audit.lean` and `scripts/readme_theorems.lean`, which import `NormalityChecker`, cannot see its declarations;
- `NORMALITY_UPDATE_THEOREM_INDEX=1 … readme_theorems.lean` will not index it;
- the Phase 49 release gate would not re-check it.

At present neither this file nor `LambertActualDigits.lean` is imported from the root. The latter is a `module` and can be added directly.

Fix: start the file with `module` and replace the `open private` lines with `import all NormalityChecker.LambertActualDigits` and `import all NormalityChecker.LambertDivisibilitySpectrum`. Use `public import` where the public statements need upstream names, and add `@[expose] public section` to match the sibling modules. Alternatively, promote the needed helpers to public API upstream. Then register both modules in `NormalityChecker.lean` and `Audit.lean`. Rebuild once with the single-writer discipline, and re-run `leanchecker` and this audit.

Proof changes should be unlikely, since the upstream definitions are `@[expose]` and the `decide`/`rfl` steps unfold only exposed bodies. They are still possible, which is why I classify this as Major rather than Minor. A non-module `Audit.lean` could import the file directly as a stopgap, but that would leave it outside the default build.

**m1 (Minor).** Make `chainA_level12` and `chainB_level12` public, or state the level-12 values in the note as private lemmas. They are the actual inputs to `pairFreq_separation_strong`. The public level-11 theorems are not used by any headline proof.

**m2 (Minor).** Export `cyclicPairCount_step_add`, the exact additive identity. The public statement `m*C + y - (t-1)` uses truncated ℕ-subtraction. It is exact here, but a reader cannot see that without opening the private lemma.

**m3 (Minor).** Change the `lambertPairFreq` docstring to "for valid multipliers, also the actual pair frequency". The headline is unaffected because it quantifies over `p`.

**m4 (Minor, optional).** Add the `actualPairPrefixFreq` limits to `chain_pair_separation` or to the existential, so that the strongest single statement carries both conventions. My `headline_expanded` shows the combined statement is derivable.

**Note accuracy.** The claims in the [W2B note](w2-b-lambert-pair-separation-sol.md) agree with the code and with my replay:

- 26 public declarations (18 theorems and 8 definitions);
- matching SHA-256 sums;
- the level-11 and level-12 values;
- "one digit of lookahead";
- the $w_3=103$ low-bit replay;
- the $(k-1)/a_{k+1}$ step bound;
- the evidence labels, which keep the Lane A arguments as **Paper proof** and the numerical replays as **Finite certificate**.

Its Hail receipt reports a `lake build` by Sol. That is consistent with my no-build result (`8097 jobs`, up to date). The note does not mention the non-module status (M1).

## 7. Evidence classification

- `exists_lambert_pair_separation`, `chain_pair_separation`, `pairFreq_separation_strong`, `tendsto_lambertReal_pairFreq`, `tendsto_lambertReal_pairPrefixFreq`, `lambertPairFreq_tail_bound` and the one-frequency limits are **Kernel-verified** on Hail with the standard three axioms. Their registration as gate-checked results awaits M1.
- The decimal enclosures in Lane A remain a **Finite certificate**.
- This review is a cross-provider AI review, not independent human peer review.

## Re-review after M1 repair

Sol revised the module. The new SHA-256 is `0f0fee6d3a77598dda67a371e3e0f69306c32a2f9e0a791ec73907fa7acd1c4d`, the same locally and on Hail. `LambertActualDigits.lean` is unchanged (`5512405e…ed23`). I ran read-only checks on Hail in `~/phase38-full-gate`, with no `lake build` and no git command:

```text
forbidden-token grep (local and Hail, whole-word)        → 0 matches (exit 1)
head -1 NormalityChecker/LambertPairSeparation.lean      → module
lake build --no-build NormalityChecker.LambertPairSeparation → All targets up-to-date (8095 jobs), exit 0
lake env leanchecker NormalityChecker.LambertPairSeparation  → exit 0, no output
lake env lean /tmp/audit_r_b_pair.lean                    → exit 0
  (probe = `module` + `public import NormalityChecker.LambertPairSeparation` + 29 × #print axioms)
  29 × depends on axioms: [propext, Classical.choice, Quot.sound]; 0 sorryAx / error / warning lines
/tmp/audit_r_b_pair.lean and its output deleted; `ls /tmp/audit_r_b_pair*` → No such file or directory
```

The job count fell from 8097 to 8095 because the Batteries `OpenPrivate` import is gone.

| ID | Status | Evidence |
| --- | --- | --- |
| M1 | **Closed** | The file begins with `module`, then `public import NormalityChecker.LambertActualDigits`, then `import all` of `LambertActualDigits` and `LambertDivisibilitySpectrum`. Every `open private` line is gone, and a `module` importer now elaborates. |
| m1 | **Closed** | `chainA_level12` and `chainB_level12` are public theorems. |
| m2 | **Closed** | `cyclicPairCount_step_add`, the exact additive identity, is public. |
| m3 | **Closed** | The `lambertPairFreq` docstring now reads "For valid multipliers, …". |
| m4 | **Closed** | `chain_pair_separation` and `exists_lambert_pair_separation` now carry the `actualPairPrefixFreq` limits as well, with the same `p` and `q`. |

The 29 public declarations are the original 26 plus `cyclicPairCount_step_add`, `chainA_level12` and `chainB_level12`. The headline only gained conjuncts, so the §3 restatements still apply: its old content is a sub-conjunction of the new statement.

Two items do not affect the verdict:

- `cyclicPairCount`, `chainA` and `chainB` are not marked `@[expose]`, so module importers cannot unfold their bodies. Their public characterising theorems remain, and §2 shows that the block theorems determine the chains uniquely.
- In the local working tree, neither `LambertActualDigits` nor `LambertPairSeparation` is yet imported from `NormalityChecker.lean` or `Audit.lean`. That registration is the remaining gate step, and nothing now blocks it.

**Updated verdict: Accept.** This remains a cross-provider AI review, not independent human peer review.
