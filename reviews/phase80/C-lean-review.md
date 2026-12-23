# Phase 80 · Wave 3 · Package C independent Lean type-to-claim review

**PASS** (with three non-blocking documentation notes) for `NormalityChecker/Phase80PrimeOrder.lean` at `a3a58286747e8511ce54d5aa557d59014cea5222`. The module compiles clean under `-DwarningAsError=true` on Hail, and all eight public declarations depend only on `propext`, `Classical.choice` and `Quot.sound`. Cross-model review is not independent human peer review. This note audits the formal statements only. It does not re-review the Wave 2 mathematics in [C-review.md](C-review.md), and it does not touch the prime-gap external input (Target-independent).

## Hail receipt

`HEAD` was verified equal to the reviewed SHA before any action. The source was streamed from `git -c core.autocrlf=false show HEAD:NormalityChecker/Phase80PrimeOrder.lean` (SHA-256 `ef08a835d48aa6fbf9200dc94c116a5bf1b3200f4e9f80f10ae92ea582154b8a`, equal to the SHA-256 of the copy on Hail) into a private `mktemp -d /tmp/p80_c_lrev*` directory over `ssh -o BatchMode=yes hail`, removed by `trap`/`rm -rf` afterwards. `~/phase79-hail` (Hail `HEAD` 6ebae37) was used read-only through `lake env lean`; nothing was written to it or to `~/wave3b-timing`. Linux Hail 7.0.0-43-generic x86_64.

* `cd ~/phase79-hail && lake env lean -DwarningAsError=true <tmp>/Phase80PrimeOrder.lean` → exit 0, no output (0 errors, 0 warnings, no `sorry`), 2.8 s.
* A scratch copy with appended `#print axioms` for each public declaration (not committed) gave:

| Declaration | Axioms |
| --- | --- |
| `cumLen` | `propext` |
| `shiftedContinuingSum` | `propext, Classical.choice, Quot.sound` |
| `shiftedContinuingSum_den_eq_prod_coprime` | `propext, Classical.choice, Quot.sound` |
| `finite_continuing_tail_bounds` | `propext, Classical.choice, Quot.sound` |
| `reciprocal_arc_span_lt` | `propext, Classical.choice, Quot.sound` |
| `pow_mul_factorial_le_pow_mul_descFactorial` | `propext, Classical.choice, Quot.sound` |
| `multinomial_entropy_loss_le_pow` | `propext, Classical.choice, Quot.sound` |
| `monotone_intervals_uncovered_card_eq` | `propext, Classical.choice, Quot.sound` |

All are subsets of the standard three. `leanchecker` was not part of this mandate and was not run.

## Type-to-claim audit

| Declaration | Verdict | Scope and checks |
| --- | --- | --- |
| `cumLen`, `shiftedContinuingSum` | PASS | `List.range p.length` makes every `p[j]!` in range. `cumLen p − cumLen (take j p)` is a genuine difference (`take` is a prefix), and `+ blockLen − 1` has `blockLen ≥ 1`, so no `ℕ` truncation occurs. The exponent is the length of blocks `j,…,J−1` plus `k_j − 1`. This is the Wave 2 exponent (S_J−S_j)+2k_j−1 once S_j counts blocks through j. Zero-based `take j` is the preceding length. |
| `shiftedContinuingSum_den_eq_prod_coprime` | PASS | Hypotheses: all primes and `Nodup`. Non-vacuous (binary `[3,2]` gives 3, `[]` gives 1). `Nodup` is essential and used: the coprimality step `hc` needs `q ∉ p`. The unused `2 ≤ b` is named `_hb`, harmless. Conclusion is the exact `Rat.den` equal to the filtered `ℕ` product over primes not dividing `b`. This covers the case `q = b` (`q ∣ b`, unit denominator), and exponent positivity (`he`) is proved. |
| `finite_continuing_tail_bounds` | PASS — resolves Lean Target 2 | The counterexample `b=2, S_j=0, tail=[2,2]` is excluded by `tail.Nodup`. `T` is literally the sum in the private `tailSum`, with `S_j + cumLen (take i)`. The lower bound `1/b · b^{−S_j} < T` is strict for every nonempty tail (first term strict via `q < b^{k}`, remaining terms non-negative). The upper bound is strict with the carry multiplier `1 + 1/b²` exactly when `b ∈ tail`, else `1`. The `b ∈ tail` branch is non-vacuous (`tail=[2]`, `b=2`: `T = 2^{−S_j}` lies between `1/2` and `5/4` times `2^{−S_j}`). The `b` composite case has `b ∉ tail`, so `τ = 1`. **Scope:** finite lists only. It gives no uniform margin below `τ` as the list grows, so the infinite strict limit needs a separate fixed ordinary-term margin argument (the Wave 2 note). |
| `reciprocal_arc_span_lt` | PASS — Target 3 scope exactly the span step | Hypotheses `2 ≤ b`, `1 ≤ k`, `b^{k−1} ≤ p₁ < p₂ < b^k`, and the two-term reciprocal difference `< L`. The `k − 1` exponent is safe (`hk`), `p₁ > 0` follows from `b^{k−1} ≤ p₁`, and `hdiff` forces `L > 0`, so the premises are feasible (binary `k=3, p₁=5, p₂=7, L=1/4` with `S_prev=0`). Conclusion `(p₂ − p₁) < b^{S_prev+k+1} L`, with `ℕ` subtraction justified by `Nat.cast_sub`. Primality is not needed, as the docstring says. **Scope:** this does not formalize the circle lift, the odd-prime count, or the completed and partial caps, and it must not be cited for those. |
| `pow_mul_factorial_le_pow_mul_descFactorial` | PASS — Target 4 | `R ≤ m` is necessary (`descFactorial m R = 0` otherwise) and is used. `R = 0` and `m = R` give equality. Example `m=3, R=2`: `18 ≤ 24`. The exponential comparison (Stirling form) stays on paper. |
| `multinomial_entropy_loss_le_pow` | PASS — Target 5 | Pure `ℕ` inequality `(Σc)! ≤ |U|^{Σc} ∏ c!`. Empty `U` is `1 ≤ 0⁰ · 1`. Zero `c u` allowed. The earlier unsupported "cover" comment is gone: the module docstring now says the span estimate concerns a single lifted interval, and the declaration docstring states only the multinomial fact. No two-cell cover lemma (`b^n ≤ g^m < b^{n+1}`) is claimed or proved. It is the upper (loss ≤ `m log_b Q`) side only. The bucket-capacity lower loss and (3.4)–(3.5) remain paper-only. |
| `monotone_intervals_uncovered_card_eq` | PASS — Target 6 | `lo, hi : ℕ → ℕ` with `1 ≤ lo m ≤ hi m` for all `m < M`, strict monotonicity of both on `Iio M`, and `lo (M−1) ≤ N`. The hypothesis `1 ≤ lo m` makes `lo (m+1) − 1 − hi m` and `N − hi (M−1)` equal the positive parts, including overlap and overshoot (`hi (M−1) > N`). Interior gaps lie below `lo (M−1) ≤ N`, so the first and interior gap terms are never cut off by `N`. `M ≥ 1` is explicit. This theorem is stronger than the Wave 2 comment (all `M` starts active). The statement is over `Finset ℕ` and `range M`, not the earlier `Fin`-indexed run lemma, so a clipping adapter is needed for a later connection. |

## Findings (non-blocking)

1. **No kernel examples exist in the file.** The module contains 0 `example` commands (`grep -c '^example'` = 0). The assignment text anticipated 15. All verification above is by elaboration and `#print axioms` only. If `example` checks (e.g. binary `[3,2]` denominator 3, `m=3,R=2`, `M=1,[3,5],N=3` gives 2) are wanted, they belong in a later change. Their absence is not a soundness defect.
2. **Docstring of `monotone_intervals_uncovered_card_eq`.** The sentence "With no active intervals all `N` sites are uncovered" describes the case `M = 0` or `lo` beyond `N`, which the theorem excludes through `hM` and `h_active`. Reword it or add a separate `M = 0` lemma (trivial) before citing it as covered.
3. **Docstring of `finite_continuing_tail_bounds`.** "The first term alone exceeds the lower bound" is accurate (strictness is attributed to the first term), but add that the bounds are finite-list statements and the infinite strict limit still needs a margin, to avoid citing this as the infinite strict inequality.

No hypothesis is vacuous, no `ℕ` subtraction is unjustified, and indexing is consistent with [Phase78PrimeBlocks](../../NormalityChecker/Phase78PrimeBlocks.lean#L45) (`blockLen b n = Nat.log b n + 1`, same namespace and argument order).

## Unit placement for the Wave 4 coordinator

`NormalityChecker.Phase78PrimeBlocks` is listed in the `NormalityGeneral` unit (`docs/data/lean-units.toml`, line 149). `Phase80PrimeOrder` imports `Phase78PrimeBlocks` and `Mathlib.Data.Nat.Choose.Multinomial` and nothing else from the project. **Recommend placing `Phase80PrimeOrder` in `NormalityGeneral`**, next to its dependency. The unit imports `NormalityCore` and the added Mathlib import is not a project import, so no unit-dependency change results. The module is not registered yet, and that is the Wave 4 registration (`python3 scripts/lean_units.py sync` then `check`), not a defect of the module. This review did not run `lake build`, `lean_units.py`, or the theorem-index refresh.

## Evidence labelling

The eight declarations are **Kernel-verified** as stated, modulo Lean/Mathlib trust, on Hail at the SHA above. They formalize the denominator identity, the finite tail bounds, the single-interval span step, the factorial and multinomial comparisons, and the finite gap identity. Everything else in Package C (circle branching, prefix probability, random laws, nonnormality implications, the prime-gap input) remains Paper proof or Conditional. No benchmark status follows.
