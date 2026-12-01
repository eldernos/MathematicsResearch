# Phase 37 Wave II Lean kernel results

The declarations below are **Kernel-verified**. They establish signed binary carry conservation, the canonical nonadjacent form (NAF) tail and block bounds, and the exact rational Vacca identity. The carry prefix bounds are finite and keep both endpoints. [Lean module](../../NormalityChecker/SignedBorrowClosure.lean) · [Signed descent, Theorems 1 and 4](w1-signed-descent-sol-gemini.md) · [Literature dossier, Proposition R1](w1-literature-priority-sonnet.md)

Cross-model reviews in the source notes provide AI review evidence only. Independent human peer review is a separate form of evidence.

## Signed binary carries

Let *P* and *M* be nonnegative real tails satisfying the doubling recurrences with natural raw columns *p* and *m*. Write *C*ⱼ = ⌊*P*ⱼ − *M*ⱼ⌋, *Z* = *P*₀ − *M*₀, and *d*ⱼ(*x*) = ⌊2ʲ*x*⌋ − 2⌊2ʲ⁻¹*x*⌋ for *j* ≥ 1. Lean's `binDigit x (j - 1)` reads *d*ⱼ(*x*).

- `floor_sub_bounds` bounds ⌊*p* − *m*⌋ between −⌊*m*⌋ − 1<sub>*p* < *m*</sub> and ⌊*p*⌋ − 1<sub>*p* < *m*</sub> for any nonnegative real pair.
- `binDigit_eq_zero_or_one` gives the two possible values of the binary readout for every real input, including dyadic inputs.
- `signed_digit_succ` gives *d*ⱼ(*Z*) = *p*ⱼ − *m*ⱼ + *C*ⱼ − 2*C*ⱼ₋₁. The doubling recurrences imply that the scaled input and signed tail differ by the integer raw prefix, so the recurrence computes the actual floor digit.
- `signed_prefix_sum` sums the raw signed columns, subtracts the sum of the signed carries, and adds the boundary correction 2*C*<sub>*N*</sub> − 2*C*₀.
- `signed_prefix_conservation` gives both of the bounds below. Every sum ranges over 1 ≤ *j* ≤ *N*. The initial and terminal terms come from telescoping the signed stream and the relevant companion stream.

```math
\sum (1-d_j(Z)) \ge \sum \mathbf{1}_{P_j\ge M_j} + \sum d_j(M_0) - \sum p_j
  + 2(\lfloor M_0\rfloor-\lfloor M_N\rfloor) + 2(C_0-C_N).
```

```math
\sum d_j(Z) \ge \sum \mathbf{1}_{P_j<M_j} + \sum d_j(P_0) - \sum m_j
  + 2(\lfloor P_0\rfloor-\lfloor P_N\rfloor) + 2(C_N-C_0).
```

## Canonical NAF tails and block floors

`IsCanonicalNAF e` requires digits in {−1, 0, 1} and zero product for each pair of adjacent digits. The first two terms of a binary tail contribute at most 1/2 in absolute value, and each subsequent pair has one quarter the scale of its predecessor.

- `naf_prefix_abs_le` and `naf_tail_abs_le` give the bound 2/3 for every finite prefix and every infinite tail, respectively.
- `naf_floor_eq_zero_or_neg_one` uses 2/3 < 1 to give floor carries in {0, −1}.
- `blockWeight_attained` constructs a signed-digit path attaining the existing automaton's cost. Its carry states lie in {0, 1}. Together with `blockWeight_le_pathCost`, this identifies the cost with the exact minimum over paths with free initial and terminal carries. [Two-state automaton and lower bound](../../NormalityChecker/ExpansionArchitecture.lean)
- `naf_block_weight_sums` uses kernel reduction with `decide` to sum those minima over all binary words at lengths 2, 3, and 4. The sums are 2, 6, and 18. `naf_block_floors` divides each sum by *L*·2<sup>*L*</sup> to give 1/4, 1/4, and 9/32.

## Vacca–harmonic identity

The definition `vacca N` sums (−1)ᵏ⌊log₂ *k*⌋/*k* from *k* = 1 to *N* over ℚ, using `Nat.log 2` and Mathlib's rational `harmonic`. Pairing consecutive signs gives the alternating reciprocal sum at each dyadic endpoint. The logarithm is constant on each intervening power-of-two block.

- `vacca_dyadic` telescopes the weighted block sums to give *V*(2<sup>*m*+1</sup> − 1) = (*m* + 1)*H*<sub>2<sup>*m*</sup> − 1</sub> − *mH*<sub>2<sup>*m*+1</sup> − 1</sub>.
- `vacca_harmonic_identity` restores the two omitted harmonic terms and gives the identity for every natural *m*.

```math
(m+1)H_{2^m}-mH_{2^{m+1}} = V(2^{m+1}-1)+\frac{m+2}{2^{m+1}}.
```

## Floor-free carry windows

- `carry_window_identity` gives the exact rational finite-window balance for *R*ⱼ₊₁ + *c*ⱼ₊₁ = *d*ⱼ₊₁ + *b c*ⱼ, with positive radix *b*. It expresses the initial carry as the sum of discounted raw-minus-digit columns plus the discounted right-boundary carry. This is the finite identity used in the stationary-law argument. [Stage 0 audit, §5.3](audits/s0-audit-gf176-179-180-sonnet.md#53-generalized-theorem-and-proof)
- `carry_overflow_window_identity` applies the same telescope to the capped transition. It expresses the initial carry overflow as the sum of discounted raw overflow minus capped slack, plus the discounted right-boundary carry overflow. It uses arbitrary natural raw and carry caps. [Single-transition cap identity](../../NormalityChecker/CarryClosure.lean)

## Not formalized (remains paper proof)

Per [R5 review](reviews/r5-formal-phase37-sonnet.md), the following steps in the companion Phase 37 notes remain written **Paper proof** (or **Finite certificate**) and are **not** formalized in `SignedBorrowClosure.lean`:

- **Signed carries (Theorem 1 of `w1-signed-descent-sol-gemini.md`):** the asymptotic limiting form (`liminf` / `limsup` as $N \to \infty$ using $o(N)$ boundary carries) and the sieve/stick-breaking threshold descent ($k \ge 20$ / $k \ge 19$).
- **Canonical NAF (Theorem 4 of `w1-signed-descent-sol-gemini.md`):** existence and $\ell^1$-minimality of canonical NAF representations, the bridge from a finite canonical NAF prefix to a two-state carry path, the asymptotic implication from base-$2^\ell$ simple normality to $\rho \ge \kappa(\ell)$, superadditivity of $\ell\kappa(\ell)$, and the $\ell = 12$ floor $\kappa(12) = 2579/8192$ (`naf_block_floors` verifies the finite averages $\kappa(2) = \kappa(3) = 1/4$ and $\kappa(4) = 9/32$, while `naf_floor_eq_zero_or_neg_one` verifies the $\{0, -1\}$ carry range for infinite canonical NAF tails).
- **Stationary carry closure (`S0-Audit-Sonnet` §5.3):** passing `carry_window_identity` and `carry_overflow_window_identity` to shift-invariant expectations as $w \to \infty$.

## Hail verification

The checks ran on Lean 4.36.0 in `~/phase37-f1-sol.ntGq3T`, a scratch checkout of `e3efa596` with the Wave II files overlaid and the Phase 36 build cache copied in.

- `lake build` exited 0 with `Build completed successfully (8860 jobs).`
- `lake env lean Audit.lean` exited 0. The output below includes every module declaration reported by the audit, including the generated equation for `vacca`. [Axiom audit](../../Audit.lean)
- `lake env leanchecker NormalityChecker.SignedBorrowClosure` exited 0 with empty output.
- The three Lean commands emitted zero errors and zero warnings. A source scan of the new module found zero `sorry` or `admit` tokens.
- In scratch, the theorem index and manifest regenerated for 2673 named theorems and lemmas. With the dependency map refreshed and `SignedBorrowClosure` assigned to the signed expansions topic in scratch, `python3 -B scripts/portal.py check` verified 367 registered results and 300 Markdown files. Those portal and index updates are pending integration outside the four-file formalization commit.

```text
Auditing 3286 public theorem declarations.
NormalityChecker.SignedBorrowClosure.floor_sub_bounds: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.binDigit_eq_zero_or_one: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.signed_digit_succ: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.signed_prefix_sum: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.signed_prefix_conservation: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.carry_window_identity: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.carry_overflow_window_identity: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.naf_prefix_abs_le: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.naf_tail_abs_le: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.naf_floor_eq_zero_or_neg_one: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.blockWeight_attained: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.naf_block_weight_sums: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.naf_block_floors: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.vacca_dyadic: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.vacca_harmonic_identity: [propext, Classical.choice, Quot.sound]
NormalityChecker.SignedBorrowClosure.vacca.eq_1: [propext, Classical.choice, Quot.sound]
```
