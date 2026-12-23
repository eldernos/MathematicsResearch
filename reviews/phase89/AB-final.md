# Phase 89 · Packages A, B and G: final recheck

This is a cross-model review by Claude Sonnet 5.6. It is not independent human peer review.

## Exact base

- Reviewed commit `9b2926f9dcf140910a3b87afb645e753aa612f86`, tree `cc1fcf965835f5eb03547804f3d36c3deeb78f3a`
- Repairs under review: `cfe0fe4e0be020f836090238e0c287b4bd65354d`
- Lean sources introduced at `2e3dd90a` and unchanged since
- Note blobs: `Transitions/README.md` `d502cf276670670f69dd7641f61ca2dba44ef22f`, `Sparse/README.md` `d0e72d9359aa2d13dc4fd00baae54599a399146a`, `Sparse/Backgrounds.md` `abeedc9a00908b5465d7b578e0499e98a022b9a4`, `Sparse/Lean.md` `5eef5b2cb0085f9ddb87259a453c5f0614b553ba`
- Lean blobs: Parity `bc446116c7004cc4a8f2b11c89a86dc4dcf26806`, Distance `3c2d54bcc0bd7ab025fbdad5e75cdb957142dad6`, Controls `a92206bdcb2bd2f282e66159747d408b15d39b44`
- Briefs: sections A, B and G of `docs/phase89-dispatch.md`; `A.md` and `B-challenge.md` in this folder

## Verdict

**Accept.** The three repairs are correct, and the Lean theorem types say what `Sparse/Lean.md` says they say, within the limits below. No required changes. Nothing was compiled.

## Repairs

**Transition gap at G = 2 (A.md F1).** Corrected. The distance from `f(n)` to `f(n+1)` first reaches 2 at `n = max(1, M−1)`, and first reaches `G ≥ 3` at `n = M + ⌈log₂(G−1)⌉`. A direct enumeration for `1 ≤ M ≤ 29`, `2 ≤ G ≤ 199` agrees. `Transitions/check.py` still does not test this sentence.

**Last window at the zero-epoch endpoints.** Corrected. With `N = 2^{a_{s+1}}` and zero background in epoch `s`, the scheduled and sparse digits agree on positions `log₂N + 1` through `N`. The argument now uses only that agreement: at most `log₂N` initial starts and the last `⌈log₂N⌉` starts are excluded, visits are decided by four bits, and discrepancy tests are widened by `2^{−J}`. The resulting `O(log N)` error is `o(G(N))`. The later digits are unrestricted.

**Logarithm cutoff.** Corrected. `Frequency.md` states its cutoff as `U_d(1+log D)` with a natural logarithm. `U_d ≥ 1024d/ln 2` gives `U_d(1+ln D) ≥ 1024d(1+log₂D)`, and the base-two reading follows from `U_d ≥ 1024d`. Since `U_d ≥ t₀^{−10} = (100d)^{10}`, the bound in fact holds for every `d ≥ 2`, so "eventually" is safe. `4·768²/ln 2 < 3.41·10⁶` checks.

**Line endings (B-challenge replay).** `Sparse/.gitattributes` now pins the background program and its fixture to LF.

## Lean types against the notes

All twelve theorems were read with their definitions.

| Theorem | Match |
| --- | --- |
| `valuation_add_of_abs_lt`, `center_valuations` | Both signs of the displacement and all integer `n`, `k` natural. Matches. |
| `gridBit_eq_iff` | Equal displacements with absolute value below `2^k q` agree exactly when nonzero. Matches. |
| `binary_window_error` | Sole mismatch at digit `ell` in `ell+w−1` digits, error at most `2^{−(ell+w−1)}`. Matches. |
| `propagate_near` | `2s ≤ T`, error `2^{−T}` to `2^{−T/2}`, multiplier unchanged. Matches. |
| `distance_of_binary_window` | `ell = clog₂D + 2`, `w ≥ 3`, strict distance above `1/16`. Matches. The interval `[3/32, 5/16]` in the note describes the proof and is not part of the statement. |
| `not_near_of_binary_window` | `T ≥ 10`, both advances at most `T/2`, strict exclusion including equality at the threshold. Matches. |
| `not_near_of_sparse_window` | Hypotheses are those listed under "Premises for the sparse construction", with the digit rule supplied by the caller. Matches. |
| Four controls | Statements match the summary in `Lean.md`. |

The arithmetic of the B2 instantiation described in `Lean.md` (`q ≤ T/512`, `w > T/96`, `ℓ < w`, both windows inside the piece) is consistent with the hypotheses of the shell theorem.

## Proof limitations

- **Lean covers the local comparison only.** It does not construct the real, choose a shell, prove the estimates for `h_m` and `q_m`, verify the window hypotheses for large `v`, or invert the cutoff. The global all-quality implication with `2^40` and `2^27` is a paper proof.
- **No kernel statement for the statistics.** Counts, visits, discrepancy, irrationality, saturation, the periodic backgrounds, the limit laws, the endpoint repair, the Phase 88 comparison and all of package A are paper proofs.
- **Digits are a hypothesis.** `not_near_of_sparse_window` applies to any real whose digits in one interval follow `gridBit`. No Lean theorem shows that the constructed orbit satisfies this.
- **The full-theorem control is weak.** `dyadic_mismatch_control` shows the hypotheses are satisfiable at `x = 1/8`, `T = 10`. Its conclusion also follows directly, since `1/8` is at distance at least `1/8` from every integer. No control instantiates a large or repeated configuration.
- **Two docstrings read more broadly than their types.** `unit_step_control` states that two digits are equal, not that both are zero. `signed_and_endpoint_control` uses scale `k = 1` for the negative displacement and `k = 0` for the endpoint mismatch without saying so. Neither affects `Lean.md`.
- **Build evidence is inherited.** Compilation, axiom and `leanchecker` results are those recorded in `Lean.md`. The three committed blobs reproduce its SHA-256 values; this review did not rerun them.
- **Package G.** This recheck took G only as the standard for the sparse Lean claims. It did not review the certificate or persistence modules.
- **Finite checks.** The enumeration above and the package checkers verify finite instances only. Other checkers were not replayed here.
