# Claim ledger — Candidate K (Paper E)

[Manuscript](paper.tex) · [Verification](VERIFICATION.md) · [Priority and readiness](PRIORITY_AND_READINESS.md)

**Cross-provider AI review is not independent human peer review.** Evidence labels follow `AGENTS.md`: `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. "Route-only" means that the manuscript states a *companion statement* (never a theorem) and indicates the proof, but the full proof is in a pinned repository note and is **not** reproduced or independently rechecked here; route-only statements appear only in §9 of the paper and no theorem depends on them. Source pin: `20df915da5b16ba7548c9eaa8d7c7234adaefd30`.

## 1. What is Paper VI's and what is new

| Item | Source | New here? |
|---|---|---|
| Principal theorem: for the hypotheses (H1)–(H4), base 2, `1 − D_N ≍ (log log N)/(log N)^{1−δ}` and the characters (χ₄, …) are disjunctive but nonnormal | Paper VI (unrefereed preprint, alphaXiv record VI) | No (recalled, §1.1) |
| Sharp translation identity `sup_x|D_N(x+z) − D_N(x)| = 1 − D_N(z)` | Paper X / `SharpTranslation.lean` | No (cited); the window corollary (`cor:windows`) is new here |
| Exact leading constant `C_χ/(2 log 2)`, base 2 (Theorem A) | this paper | **Yes** |
| Radix dependence, factor `1 + log 2`, threshold `δ*_b` (Theorem B) | this paper | **Yes** |
| Window gap on all windows `H ≥ N^a`, `a > 7/12` (Theorem C) | this paper (planting count quoted from Paper VI) | **Yes** |
| Disjunctivity for nonprincipal characters in every radix; additivity cannot be dropped (Theorem D) | this paper (GF-22) | **Yes** |
| `θ₃(1/2)` and Euler's square (Theorem E) | this paper | **Yes** (Euler's square granting the eigenform input) |
| Almost-all windows, exact window constants, odd-order windows, zero-block barrier, binary forms (§9) | pinned notes of Phases 21–22, 25–26 | **Not claimed here** (route-only companion statements) |

## 2. Claims

Section numbers refer to `paper.tex`. "Lean" lists the declarations of §3 below.

| Claim | Where | Evidence label | Depends on | Status |
|---|---|---|---|---|
| Deficit inequality `1 − D_N ≥ …` from far counts; far-shift lemma | `lem:deficit`, `lem:sep` | Kernel-verified (finite) | `discrepancy_deficit_le`, `one_sub_discrepancy_ge_of_bulk_and_far` | checked by the Lean kernel |
| Sharp translation identity, window form | `lem:sharp`, `cor:windows` | Kernel-verified for the global form; window form is a Paper proof (one-line reduction) | `sharp_translation_isGreatest` | checked; window reduction rederived |
| Displaced term identity `a(m) = b^V U` reindexing | `thm:reindex` | Kernel-verified (finite) | `displaced_term_eq`, `radixVal`, `radixUnit` | checked |
| Isolated source gives `η`-far shifts | `lem:isolated` | Kernel-verified (finite counting) | `card_far_in_gap_ge`, `dist0_div_pow_*` | checked; hypothesis `R ≥ u + λ − 1` added in this version |
| Displaced width inequality | `thm:width` | Kernel-verified (finite) / Paper proof for the assembly | `width_law_upper`, `card_large_tail_le` | checked |
| Exact multiplicative first moment `Σ log c(n) ∼ δ log 2 · S_c(N) log log N` | `lem:moment` | Lean-supported paper proof + External input (Shiu, Wirsing) | `sum_log_eq_sum_primePow` | **complete proof in paper** |
| Concentration of `ω₁(n)`; pair bound; valuation lemma | `lem:conc`, `lem:pairs`, `lem:val` | Paper proof + External input (Brun, Shiu) | `padicVal_succ_pos_imp` (valuation step only) | complete in paper |
| **Theorem A**: `1 − D_N(L_χ(2);2) ∼ C_χ/(2 log 2) · log log N/√log N` | `thm:A` = `thm:width-law` at `b = 2` | Lean-supported paper proof | all of the above; Wirsing/Selberg–Delange for `C_χ` | complete in paper |
| **Theorem B(i),(ii)**: radix `2^k` constant `κ`; other radices `κ + δ log 2`, `δ ≤ δ*_b` | `thm:B`, `thm:width-law` | Lean-supported paper proof | as A; `lem:val` for the odd-part valuation | complete in paper |
| **Theorem B(iii)**: two-sided bounds beyond `δ*_b` | `thm:even`, `prop:odd` | Paper proof | run barrier and packing lemmas | complete in paper |
| Limit of the upper value under `(R_b)` (odd radices) | `rem:Rb` | **Conditional** (sketch only; not part of Theorem B) | digit hypothesis `(R_b)` | `(R_b)` is **Open**; the sketch is not claimed as a result |
| **Theorem E**: `θ₃(1/2)` (`prop:theta1`) and `E_b²` (`prop:euler`) | §8 | Paper proof (`θ₃`); Paper proof granting the eigenform input for `E_b²` | `thm:width-law` | the `η(12τ)²` CM-eigenform input is recorded, not rederived |
| **Theorem C**: window gap on `N^a ≤ H ≤ N`, `a > 7/12` (`a > 0.53` lower bound; upper bound every `a > 0`) | `thm:windowgap` | Lean-supported paper proof + External input (Shiu, PPS 1985, Kumchev 2002) | Paper VI planting proposition | proof written in paper; the planting count is quoted from Paper VI |
| Companion 9.1: almost all windows, `a > 1/6` | `comp:almostall` | Paper proof + External input (Thorner–Zaman, Jutila, Khale) | pinned note phase 26 | **route-only** |
| Companion 9.2: exact window constants | `comp:windowconst` | Paper proof; (a) unconditional, (b) **Conditional** on GRH, (c) External input incl. **one preprint** (Matomäki–Radziwiłł II) | `thm:width-law` localised | **route-only** |
| **Theorem D**: odd-order characters disjunctive in every radix | `thm:odd` | Paper proof + External input (Landau–Page, PNT beyond Siegel–Walfisz) | `lem:digitwindow`, `lem:divsum` | proof written step by step; step 1 and the Galois-basis argument deserve a careful human read |
| Companion 9.3: windows for Theorem D (`a > 7/12`, `a > 1/6`) | `comp:oddwindows` | Paper proof + External input; GRH extensions **Conditional** | pinned notes phases 25–26 | **route-only** |
| Additivity of `Φ` cannot be dropped; `1111`, `1^8` absent | `prop:additive` | Paper proof; `1^8` absence is a Paper proof (prime 2, `v₂ = 2`) with a Finite certificate for the longest run `7` | none external | complete in paper |
| Companion 9.4: zero-block barrier for odd-order characters | `comp:barrier` | Paper proof (route-only) with a Finite certificate for `Σ p⁻² ∈ [0.452238, 0.452338]` | pinned note, Theorem G2.4B | **route-only** |
| `1 − D_N(θ₃(1/2);2) ∼ log₂ N/(2√N)` | `prop:theta1` | Paper proof | `thm:width-law` | complete |
| Companion 9.5: binary quadratic forms, factors `1`, `1.362117` (Δ = −23), … | `comp:forms` | Paper proof + External input (Bernays, Hecke, genus theory); constants are Finite certificates | pinned notes phases 21–22 | **route-only**; numerical factors not rederived by `independent_check.py` |
| External-input audit table | §11 | Audit | the cited literature | titles, authors and journal data of Thorner–Zaman, Khale and Hooley were checked against the arXiv listings / MathDoc record in the repair pass; theorem numbers and Jutila's details were **not** rechecked |

## 3. Lean declaration directory (pinned at `20df915…`)

Pins resolved mechanically against `git show 20df915…:NormalityChecker/<file>.lean` (15 / 15 resolve to the cited line):

| File | Line | Declaration |
|---|---|---|
| `NormalityChecker/SharpTranslation.lean` | 123 | `arc_le` |
| `NormalityChecker/SharpTranslation.lean` | 167 | `interval_eq_arc_excess` |
| `NormalityChecker/Phase18Synthetic.lean` | 524 | `discrepancy_deficit_le` |
| `NormalityChecker/CoefficientTransfer.lean` | 686 | `one_sub_discrepancy_ge_of_bulk_and_far` |
| `NormalityChecker/SharpTranslation.lean` | 386 | `sharp_translation_isGreatest` |
| `NormalityChecker/CoefficientTransfer.lean` | 543 | `radixVal` |
| `NormalityChecker/CoefficientTransfer.lean` | 547 | `radixUnit` |
| `NormalityChecker/CoefficientTransfer.lean` | 617 | `displaced_term_eq` |
| `NormalityChecker/RadixWidthLaw.lean` | 139 | `card_far_in_gap_ge` |
| `NormalityChecker/RadixWidthLaw.lean` | 69 | `dist0_div_pow_ge` |
| `NormalityChecker/RadixWidthLaw.lean` | 102 | `dist0_div_pow_eq` |
| `NormalityChecker/RadixWidthLaw.lean` | 466 | `width_law_upper` |
| `NormalityChecker/RadixWidthLaw.lean` | 225 | `card_large_tail_le` |
| `NormalityChecker/RadixWidthLaw.lean` | 327 | `sum_log_eq_sum_primePow` |
| `NormalityChecker/RadixWidthLaw.lean` | 461 | `padicVal_succ_pos_imp` |

**Formal scope.** No asymptotic statement, no sieve or prime-number-theorem input, no concentration estimate and no theorem about a specific series is formalized. The full-gate commit `20df915` was verified on Hail in Phase 42 (receipt `b25ee4f`); this package did **not** rerun `lake build`, `Audit.lean` or `leanchecker` (scope: manuscript package only; `NormalityChecker/` is unchanged on `428e434`).

## 4. Registry cross-reference

`GF-05` (exact base-2 constant), `GF-06` (theta/forms), `GF-12` (radix dependence), `GF-21` (class-group and valuation factors), `GF-22` (odd-order disjunctivity), `GF-48` (window gap), `GF-56` (almost-all windows and exact window constants). **This package does not edit `docs/registry/*.toml`**; the Phase 43 registry is outside the allowed commit scope, so cross-references are read-only and a registry entry for the new window and odd-character theorems remains an owner-gated follow-up.

## 5. Known soft spots (for the human reader)

1. The proof of `thm:odd` (Steps 1–7) is long and compressed; Step 1 (choice of `V₁` inside a half-open interval for negative `κ₁`) and Step 5 (averaged divisor-sum bound) should be rechecked line by line.
2. The companion statements `comp:almostall`, `comp:windowconst`, `comp:oddwindows`, `comp:barrier` and `comp:forms` are route-only and are **not claimed** as results of the paper; Theorems A–E do not use them.
3. Theorem E(ii) rests on the recorded input that `η(12τ)²` is a weight-one CM eigenform with the stated coefficients at primes; it was not rederived.
4. Bibliographic details of Jutila and the theorem numbers of Thorner–Zaman, Khale and Hooley were copied from the repository audit and not rechecked; Matomäki–Radziwiłł II is a preprint and is used only in `comp:windowconst`(c).
