# Phase 65 Schanuel Addendum · Joint digits, MuStarLE windows and exact cancellation

**Team Add-Schanuel (Claude Opus 5.5); repaired by W1-Add-Schanuel-Repair-Neon.** This audits §§1–5 of the 13 December 2026 addendum "Schanuel, joint digits and cancellation" against base `250deacac3e2a771e6ea40e00ef4a8fb92737f57`, incorporating all 11 repairs (`R1-01`–`R1-11`) from the cross-provider referee report `notes/phase65/r1-add-schanuel-review-sol.md` (see Repair Ledger at the end of this note).

**Evidence labels, per assertion.**

- **`Paper proof`, no external input.** Theorems 2.1–2.3, Proposition 2.4, Lemmas 3.1–3.2, Theorem 3.3 and Corollaries 3.4–3.5 as implications from explicitly stated `MuStarLE` hypotheses. Also Theorems 3.6–3.9 under their stated hypotheses, Theorem 3.10 in its non-explicit form, Theorems 4.1–4.4, Proposition 5.1 and every counterexample. **None is kernel-verified.** §8 is an uncompiled Lean blueprint.
- **`External input`.**
  - S: OpenAI's complex Schanuel theorem at commit `0a7d702b`.
  - At the same commit, OpenAI's `algebraicIndependent_e_pi` and `algebraicIndependent_pi_primeLogs`. Sutherland's report records passing comparator statement checks and `lean4lean --fresh` kernel checks on all three, alongside an incompatible v4.36.0 `lean4lean` export test that could not run and a still-running whole-closure `leanchecker --fresh` replay (§1).
  - Classical published theorems: Hermite–Lindemann, Ridout (used in the explicit √2 instance of Theorem 3.10, labelled `External input (Ridout)` consistently with §6), Baker's inhomogeneous lower bounds for linear forms in logarithms (Baker 1975, Theorem 3.1), and Schlickewei's p-adic Subspace Theorem.
- **`Conditional` (unchecked premise C).** Every conclusion that uses C, OpenAI's curve-period `integer_subspace`. **C is an unchecked premise absent from Sutherland's scope; every application using C is labelled `Conditional`.** We use C only through the consequence derived in Phase 64 A2 §4: `MuStarLE b y 1` for every irrational y in the curve-period field.
- **`Finite certificate`.** `scripts/phase65_w1_add_schanuel_joint_opus.py` (§9). Every digit statistic it prints is a finite measurement and establishes no limit.

This audit, the cross-provider Sol referee pass (`r1-add-schanuel-review-sol.md`), and the Neon repair pass are internal cross-model reviews. **Cross-provider AI review is internal review and not independent human peer review.** No benchmark status changes. No conditional or External-input result here changes a classical-constant entry.

## 0. Verdict

| Item | Verdict | Label |
|---|---|---|
| §1 deduction: 1, iπ, log 2 are ℚ-independent, so (e, π, log 2) is algebraically independent | **Confirmed.** | Paper proof + External input (S) |
| §1 status of S and C | S and the e–π and π–prime-log theorems pass Sutherland's comparator statement checks and `lean4lean --fresh` kernel checks; an incompatible v4.36.0 `lean4lean` export test could not run, and whole-closure `leanchecker --fresh` was still running on 2026-12-13. **C is an unchecked premise absent from his table; every C-dependent conclusion is Conditional.** | External input / Conditional |
| §2 lemma (ordinary and signed digits, any offsets) | **Confirmed** (Theorems 2.1, 2.2). Only ℚ-linear independence of 1, x₁, …, x_d is used. No carry analysis. | Paper proof |
| §2 converse | **False**: (1/3, 1/5) in base 2 has all four columns recurrent. | Paper proof + Finite certificate |
| §2 table, row (e, π) | **Confirmed.** Needs only `algebraicIndependent_e_pi`. Agreements and disagreements both recur. | Paper proof + External input |
| §2 table, rows (e, π, log 2) and monomials | **Confirmed**: at least 4 of 8 columns, and at least C(k+3, 3) columns respectively. | Paper proof + External input (S) |
| §2 sharpness | **Confirmed and strengthened** (Theorem 2.3). It holds in every base and dimension, and the recurrent set stays {0, e₁, …, e_d} under **every** offset vector, with at most C(d, 2) exceptional indices. Any affinely independent vertex set is realizable at zero offsets; offsets can change a non-unit vertex set. | Paper proof + Finite certificate |
| §3 window estimate and finite hyperplane selection | **Confirmed**: exact identity; finite family 𝓗(b, d). | Paper proof + Finite certificate |
| §3 with C replaced by `MuStarLE b (a·Y) 1` for the finitely many normals of 𝓗(b, d) | **Confirmed.** Every late λ-window spans (3.3). Multiplicity holds with M fixed first, using Q = (M−1)b^d + 1 subwindows (3.4). Departures/log N → ∞ (3.5). Ineffective. | Paper proof (parameterized) |
| §3 candidate theorem for Y = (π, log 2, π log 2) | **Holds conditionally.** C supplies the MuStarLE family. Irrationality of every a·Y comes from `algebraicIndependent_pi_primeLogs` (checked) or S. | Conditional (C) + External input |
| §3 overlap argument for X = (x, Y) | **Confirmed in a sharper chain form** (3.6). Beyond a threshold, every chain n_{k+1} = ⌊(1+λ/2)n_k⌋ contains a spanning window. Threshold version (3.7): for λ > λ_Y ≥ 0, every adjusted chain n_{k+1} = ⌊(1+θ)n_k⌋ with 0 < θ < (λ−λ_Y)/(1+λ_Y) hits a spanning window (the fixed step λ/2 works only when λ_Y < λ/(2+λ)). | Paper proof (parameterized) |
| §3 instance X = (e, π, log 2) | **Infinitely many spanning λ-windows (every late chain hits one).** Every λ > 0 along step λ/2 under C + S. Every λ > μ_Y − 1 = 2C (effective μ_Y = 1 + 2C from Baker 1975, Theorem 3.1) along any adjusted step θ ∈ (0, (λ−2C)/(1+2C)) under Baker + S, **without C**. | Conditional / External input |
| §3 every-window upgrade | **True** given `MuStarLE … 1` for the mixed normals (3.8(i)). A finite mixed exponent μ gives every window of ratio > μ − 1 and bounded geometric gaps below that (3.8(ii)). **Not available for e**: no mixed bound involving e is known. | Paper proof (parameterized) |
| §3 every-window obstruction | **Constructed** (3.10). Y satisfies the full MuStarLE family and 1, x, Y are independent. Yet for **every** λ > 0 infinitely many λ-windows are deficient, for each fixed λ > 0 (or fixed ratio bound L ≤ Cn) multiplicity M = 2 fails in every sufficiently late window n+1, …, ⌊(1+λ)n⌋ (or W(n, L) with L ≤ Cn), and departures can grow as slowly as wished. | Paper proof; explicit √2 instance: External input (Ridout) |
| §4 agreement ⇒ ‖bⁿy‖ < b^{−L}, uniform counting | **Confirmed, uniformly in x.** **Sharpened** to the exact identity sup_x agree_n(x, y) = A_b(n; y) (4.2). So the uniform window statement is *equivalent* to a (b−1)-free bound. `MuStarLE b y 1` implies that bound; the two are equivalent for b = 2, and the implication is strict for b ≥ 3. | Paper proof + Finite certificate |
| §4 for y = π log 2 | Holds conditionally on C, with irrationality from External input. | Conditional |
| §4 heads and signed differences | **Confirmed**: \|bⁿy − R_n\| < 1 and R_{n+1} − bR_n = d_{n+1}(x+y) − d_{n+1}(x) ∈ [−(b−1), b−1]. | Paper proof + Finite certificate |
| §4 complexity via A2 §2 | **Every A2 §2 hypothesis holds** (C = 1, integer heads, y = π log 2 ∈ F irrational). So p(k)/k → ∞ for the difference stream, uniformly in x. This needs C for unbounded lags; the MuStarLE family alone covers bounded lags only. | Conditional (C) + External input |
| §5 leading term and derivative test | **Confirmed.** For a, c both nonzero, nonvanishing needs e/π ∉ ℚ̄, which is classically open. | Paper proof + External input |
| §5 cancellations | **Confirmed.** D_vF ≡ 0 (X − Y along (1, 1)) and transcendental (a, c) = (e, −π) both give exact cancellation. Along varying integer coefficients (a_n, c_n) = (p_n, −q_n) from convergents of e/π (giving \|p_nπ − q_ne\| ≤ π/q_n → 0; more generally whenever \|c_n\|·\|a_n/c_n + e/π\| → 0, since ratio convergence a_n/c_n → −e/π alone does not control the residual), the leading coefficient tends to 0, and S gives no rate. | Paper proof + Finite certificate |
| Novelty | **Not claimed.** A limited search (§7) found none of Theorems 2.1, 2.3, 3.6, 3.10 or 4.2 stated in this form. Theorem 2.1 is elementary and may be folklore. | — |
| Benchmarks | **No change.** | — |

## 1. The two external hypotheses

**S.** OpenAI's complex Schanuel theorem at commit `0a7d702ba75db81ba09de7600adeefcd637588c1`:

```
theorem schanuel (n : ℕ) (z : Fin n → ℂ) (h : LinearIndependent ℚ z) :
    n ≤ Algebra.trdeg ℚ (adjoin ℚ (Set.range z ∪ Set.range (cexp ∘ z)))
```

**C.** The curve-period `integer_subspace` theorem in `CurvePeriods/ApproximationAndSubspace.lean` at the same commit. Phase 64 A2 §4 derives from it that every irrational real y in the curve-period field F satisfies `MuStarLE b y 1` for every fixed b ≥ 2. Concretely, ‖(b−1)bⁿy‖ ≥ b^{−εn} eventually for every ε > 0, after the constant (b−1)^{−δ} is absorbed by a smaller exponent. F is a field containing π and log 2 (A2 §3). No membership claim for e is made.

**Live status of Sutherland's report.** We fetched https://math.mit.edu/~drew/schanuel/ at 2026-12-13 11:43:35 GMT: HTTP 200, 58,805 bytes, SHA-256 `54588d81c77b0f1b23f060d2e56b93d512dcb6afb085b5d24d4f693ba018e655`. The page reads "Page last updated 2026-12-12 22:01 UTC" and "Current state: running". It pins openai/math `0a7d702ba75d`, Lean v4.34.1 and Mathlib `d13f23b7`.

- **Nine Schanuel-family challenges in scope**: Schanuel, SchanuelDiscrepancies, AlgebraicIndependenceEPi, AlgebraicIndependenceExpPi, TranscendentalExpExp, ExponentialPowers, FourExponentials, ComplexFourExponentials and ComplexLogarithms (the last includes `algebraicIndependent_pi_primeLogs` and `algebraicIndependent_logarithms`). For these rows, Sutherland's table records passing comparator statement checks and passing `lean4lean --fresh` kernel checks, alongside an incompatible v4.36.0 `lean4lean` export test that could not run and a still-running whole-closure `leanchecker --fresh` replay.
- **Whole-build rows.** The sandboxed build passed. Mathlib is byte-identical. All 14 `#print axioms` outputs list only `propext`, `Classical.choice` and `Quot.sound`. **`lean4lean --fresh` passed, the incompatible v4.36.0 `lean4lean` export test could not run, and the whole-closure `leanchecker --fresh` replay was still running.**
- **C is not covered.** No row mentions CurvePeriods or `integer_subspace`. A text search of the page for "Curve", "subspace" and "Approximation" finds nothing.
- **Sutherland's caveat:** "The statements checked are those in OpenAI's challenge files; whether they say what the papers claim is a separate question, not settled by these checks."

So S and the two named independence theorems are **`External input`** with third-party comparator and `lean4lean --fresh` checks recorded (subject to the version-incompatible v4.36.0 export test and pending `leanchecker --fresh` replay). By contrast, **C is an unchecked premise** absent from Sutherland's scope, and every application using C is labelled **`Conditional`**. Recheck the live report at integration.

**The S deduction (confirmed).**

1. **Linear independence.** Suppose r₀ + r₁(iπ) + r₂ log 2 = 0 with rational r. The imaginary part gives r₁ = 0. Then r₂ = 0, since log 2 = p/q would make e^p = 2^q algebraic.
2. **Apply S.** The exponentials are −1, 2 and e. S gives trdeg_ℚ ℚ(iπ, log 2, 1, −1, 2, e) ≥ 3, so iπ, log 2 and e are algebraically independent.
3. **Remove i.** Adjoining the algebraic number i changes no transcendence degree. So π, log 2 and e generate a field of transcendence degree 3 over ℚ(i), and are algebraically independent over ℚ.
4. **Pass to ℚ̄.** Independence over ℚ implies independence over ℚ̄: multiply a ℚ̄-relation by its Galois conjugates.
5. **Conclusion.** Every nonconstant R ∈ ℚ̄(X, Y, Z) takes a transcendental value at (e, π, log 2) wherever defined. Indeed, if R = P/Q and P(e, π, log 2) = αQ(e, π, log 2) with α algebraic, then P = αQ.

**The hypothesis is necessary.** π and 4 − π are transcendental, yet in base 2 their columns are only 01 and 10 (script A5).

## 2. Simultaneous digit columns

Throughout, b ≥ 2 and d_m(x) = ⌊b·{b^{m−1}x}⌋ is the m-th greedy fractional digit. In the repository, d_m(x) = `wordAt b 1 x (m-1)`.

For offsets s ∈ ℕ^d, the column at index n is
c_n = (d_{n+s_1}(x₁), …, d_{n+s_d}(x_d)) ∈ {0, …, b−1}^d.
Rec is the set of v with c_n = v for infinitely many n.

**Theorem 2.1 (no external input).** Suppose 1, x₁, …, x_d are ℚ-linearly independent. Then for every offset vector s the following hold, and they are equivalent:

1. aff Rec = ℝ^d, so Rec contains d+1 affinely independent columns.
2. For every nonzero a ∈ ℤ^d and c ∈ ℤ, a·c_n ≠ c for infinitely many n.
3. For every n₀, the columns c_n with n > n₀ affinely span ℝ^d.

*Proof.*

1. **Late columns recur.** The alphabet is finite, so c_n ∈ Rec for all n > n₀, for some n₀.
2. **A deficient set gives an integer hyperplane.** Suppose aff Rec ≠ ℝ^d and fix r₀ ∈ Rec. The integer differences r − r₀ have rank < d, and an integer matrix has the same rank over ℚ and ℝ. Clear denominators in a rational normal vector. This gives a ∈ ℤ^d \ {0} and c ∈ ℤ with a·c_n = c for all n > n₀.
3. **The weighted sum is rational.** Greedy digits give {b^s x} = Σ_{m≥1} d_{m+s}(x) b^{−m}. Hence

\[
\sum_j a_j\{b^{s_j}x_j\}=\sum_{m=1}^{n_0}(a\cdot c_m)\,b^{-m}+c\sum_{m>n_0}b^{-m}\in\mathbb Q .
\]

4. **Contradiction.** Since {b^{s_j}x_j} − b^{s_j}x_j ∈ ℤ, we get Σ_j a_j b^{s_j} x_j ∈ ℚ with coefficients not all zero. This contradicts independence. Items 2 and 3 restate item 1, applied to tails. ∎

**Theorem 2.2 (signed heads; no external input).** Let R_{n,j} ∈ ℤ with |bⁿx_j − R_{n,j}| ≤ C for all n and j. Put δ_{n,j} = R_{n,j} − bR_{n−1,j}, so |δ_{n,j}| ≤ (b+1)C, and let σ_n = (δ_{n+s_1,1}, …, δ_{n+s_d,d}). Then Theorem 2.1 holds for σ.

*Proof.* Iterating gives b^{−M}R_{s+M,j} = R_{s,j} + Σ_{m=1}^{M} δ_{s+m,j} b^{−m}. The left side tends to b^s x_j. Hence b^{s_j}x_j = R_{s_j,j} + Σ_{m≥1} δ_{s_j+m,j} b^{−m}, and steps 1–4 apply verbatim. ∎

- **Special cases.** Ordinary digits are R_n = ⌊bⁿx⌋ with C = 1. Nearest-integer heads (C = 1/2, b = 2) give digits in {−1, 0, 1}.
- **No carries.** Neither proof uses any carry-free property of addition.
- **Offsets.** They enter only in step 4, since span_ℚ{1, b^{s_j}x_j − k_j} = span_ℚ{1, x_j}.

**Limits of the lemma.**

- **No converse.** (1/3, 1/5) in base 2 has all four columns recurrent.
- **Necessity.** (π, 4 − π) in base 2 has only the columns 01 and 10.
- **Scope.** The lemma concerns the recurrent *set*. It says nothing about which columns recur, how often, or in which windows (§3).

**Applications through S (External input).** By §1, 1 together with any family of distinct nonconstant monomials in (e, π, log 2) is ℚ-independent. `CapTwoJointWeyl.independentModAlgebraic_monomials` is the repository's form of this step.

| Coordinates (base b, any offsets) | Forced by Theorem 2.1 | Input used |
|---|---|---|
| (e, π) | 3 affinely independent recurrent columns; in base 2, at least 3 of 4 | `algebraicIndependent_e_pi` alone |
| (e, π, log 2) | 4 affinely independent; in base 2, at least 4 of 8 | S |
| the C(k+3, 3) − 1 nonconstant monomials of degree ≤ k | C(k+3, 3) affinely independent columns | S |

Any 3 of the 4 binary columns include an agreement (00 or 11) and a disagreement (01 or 10). So in base 2 the digits of e and π agree at infinitely many indices and disagree at infinitely many, for every fixed offset pair (s₁, s₂). **Even this is classically open.** Eventual agreement at offsets (s₁, s₂) would make 2^{s₁}e − 2^{s₂}π a dyadic rational, and eventual disagreement would make 2^{s₁}e + 2^{s₂}π a dyadic rational; at zero offsets (0, 0) — and at equal offsets s₁ = s₂, after dividing by the common power 2^{s₁} — this reduces to e − π or e + π being a dyadic rational.

Script A1–A3 measures these on certified prefixes: 4096 binary digits and 1200 decimal digits. Each tested late half has affine rank d. Script A4 repeats the test with signed heads: all 27 signed columns of (e, π, log 2) occur, with affine rank 3.

**Theorem 2.3 (sharpness at every offset; no external input).** For every b ≥ 2 and d ≥ 1 there are continuum many algebraically independent tuples (x₁, …, x_d) with Rec = {0, e₁, …, e_d} for **every** offset vector s. This is d+1 columns, the minimum allowed by Theorem 2.1. Each x_j, and x₁ + ⋯ + x_d, has digit density zero.

*Proof.*

- **Construction.** Let E_j = {2^k : k ≥ 1, k ≡ j (mod d)}. For infinite F_j ⊂ E_j put x_{F_j} = Σ_{n ∈ F_j} b^{−n}.
- **Digits.** Its greedy digits are 1 on F_j and 0 elsewhere, so F ↦ x_F is injective with continuum many values.
- **Independence.** Choose x₁ transcendental. Choose x₂ outside the algebraic closure of ℚ(x₁) in ℝ, and so on. Each such closure is countable.
- **Zero offsets.** The E_j are disjoint. The column at n is e_j if n ∈ F_j, and 0 otherwise.
- **Any offsets.** Two ones at n in coordinates i ≠ j need n + s_i = 2^a ∈ E_i and n + s_j = 2^c ∈ E_j.
  - If s_i = s_j, this is impossible because E_i ∩ E_j = ∅.
  - Otherwise D := s_i − s_j = 2^a − 2^c ≠ 0. If D > 0, then c = v₂(D) and 2^{a−c} = D/2^c + 1. So each pair gives at most one exceptional n, and there are at most C(d, 2) in all.
- **Recurrence.** All other columns are 0 or a unit vector, and every unit vector recurs.
- **Density.** The ones up to N number at most log₂ N. The sum has the disjoint union of the supports and no carries. ∎

Script A6 matches the exact solution sets of 2^a − 2^c = s_i − s_j against brute force for ten offset vectors. Five of them have exceptional indices. For s = (0, 8, 24) there is a single exceptional column, 111, at n = 8.

**Proposition 2.4.** Any affinely independent {v₀, …, v_d} ⊂ {0, …, b−1}^d is Rec at zero offsets for some algebraically independent X.

*Construction.* Take X = v₀/(b−1) + Vt, where V has columns v_k − v₀ and t = (t₁, …, t_d) is a sparse tuple as above, with t_k = Σ_{n ∈ F_k} b^{−n}. V is invertible over ℚ, so X and t generate the same field. The digit strings are greedy: if v₀ has entry b−1 in some coordinate, some v_k has a smaller entry there, since otherwise V would have a zero row.

Offsets can change a non-unit vertex set: {00, 11, 01} becomes {00, 10, 01} at offsets (0, 1) (script A7). By Theorem 2.1 the affine span stays full.

## 3. Proportional windows under MuStarLE

**3.0 Definitions** (`NormalityChecker/Phase64MonicQuadraticAndWindows.lean`, lines 166–175):

```
def radixDist (b : ℕ) (x : ℝ) (p : ℕ) : ℝ :=
  distInt ((b : ℝ) ^ p * ((b : ℝ) - 1) * x)
def MuStarLE (b : ℕ) (x μ : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ p : ℕ in atTop,
    (b : ℝ) ^ (-((μ - 1 + ε) * (p : ℝ))) ≤ radixDist b x p
```

So `MuStarLE b x 1` means ‖(b−1)b^p x‖ ≥ b^{−εp} eventually, for every ε > 0. The factor b − 1 is built in, so §3 needs no absorption step.

**Windows.**

- W(n, L) is the index window n+1, …, n+L.
- A *λ-window* has L ≥ λn.
- A *fixed-ratio λ-window* is W(n, ⌊(1+λ)n⌋ − n), i.e., positions n+1, …, ⌊(1+λ)n⌋.
- A window is *deficient* if its columns do not affinely span ℝ^d.

**Hyperplanes.**

- 𝓗(b, d) is the set of hyperplanes spanned by d affinely independent points of {0, …, b−1}^d.
- Each H ∈ 𝓗 is {v : a·v = c} with primitive a ∈ ℤ^d and c ∈ ℤ.
- A(b, d) is the finite set of these normals, and K_H = |c| + (b−1)‖a‖₁.

**Hypothesis (M_Y).** `MuStarLE b (a·Y) 1` for every a ∈ A(b, d). This is a finite list. It is weaker than the addendum's "each nonzero integral projection".

**Lemma 3.1 (window estimate).** Suppose every column of Y in W(n, L) lies on H = {a·v = c}. Let I_n = (⌊bⁿY_j⌋)_j and τ = Σ_{k>L} (a·c_{n+k}) b^{−k}. Then

\[
(b-1)\,b^n(a\cdot Y)=\bigl[(b-1)\,a\cdot I_n+c\bigr]-c\,b^{-L}+(b-1)\,\tau,\qquad |\tau|\le\|a\|_1\,b^{-L},
\]

so radixDist b (a·Y) n ≤ K_H b^{−L}. *Proof.* Each of the first L terms contributes c·b^{−k}. For the tail, |a·v| ≤ (b−1)‖a‖₁. ∎

Script B1 checks the identity and the bound exactly on 432 rational cases, including extremal tails. The largest ratio to the bound is 33554431/50331648 < 1.

**Lemma 3.2 (finite selection).** For d ≥ 1, every deficient set S of grid columns lies in some H ∈ 𝓗(b, d).

*Proof.* The grid spans ℝ^d. If S = ∅, choose any grid point (possible since d ≥ 1); otherwise take an affine basis of aff S. Extend from the grid to d affinely independent points, whose affine hull is a hyperplane containing S. ∎

Sizes: |𝓗(2, 2)| = 6, |𝓗(2, 3)| = 20, |𝓗(2, 4)| = 140, |𝓗(3, 3)| = 491 and |𝓗(10, 2)| = 2306. Script B2 checks the lemma exhaustively for (2, 2), (2, 3) and (3, 2).

**Theorem 3.3 (every late proportional window spans).** Assume (M_Y). For every λ > 0 there is N such that for n ≥ N and L ≥ λn, the columns of Y in W(n, L) affinely span ℝ^d.

*Proof.* Suppose W(n, L) is deficient. By Lemma 3.2 its columns lie on some H ∈ 𝓗, so Lemma 3.1 gives radixDist ≤ K_H b^{−λn}. With ε = λ/2, (M_Y) gives radixDist ≥ b^{−εn} for n ≥ N_a. The two bounds are incompatible once b^{λn/2} > K_H. Take N as the maximum over the finitely many H. ∎

*Remarks.*

- The theorem is **ineffective**.
- (M_Y) for **all** nonzero a ∈ ℤ^d implies that 1, Y₁, …, Y_d are ℚ-independent. Indeed, if a·Y = r/s then radixDist b ((sa)·Y) p = 0 for every p.
- `MuStarLE` does not imply irrationality. For b = 2, ‖2^p/3‖ = 1/3, so `MuStarLE 2 (1/3) 1` holds.

**Corollary 3.4 (multiplicity; M fixed first).** Assume (M_Y), and fix M ≥ 1 and λ > 0. Let W be the window of positions n+1, …, ⌊(1+λ)n⌋. For all large n, the columns occurring at least M times in W affinely span ℝ^d.

*Proof.*

1. **Partition.** Put Q = (M−1)b^d + 1 and λ' = λ/(2Q(1+λ)). Cut W into Q consecutive parts whose lengths differ by at most 1.
2. **Each part is a λ'-window.** For n ≥ 2Q/λ, each part has length at least (λn − Q)/Q ≥ λn/(2Q) = λ'(1+λ)n, at least λ' times its start. Script B3 checks this arithmetic on 48,048 windows.
3. **Each part spans.** By Theorem 3.3 at ratio λ', every part eventually spans. So every part contains a column off any given H.
4. **Count.** If the M-fold columns lay on H, the columns off H would fill at most (M−1)(b^d − d) < Q positions. But the Q parts need at least Q. ∎

A diagonal argument yields some M(n) → ∞, depending on Y, with the same conclusion. No rate for M(n) is available.

**Corollary 3.5 (departures).** Assume (M_Y). For each H ∈ 𝓗 let Dep_H(N) be the number of m ≤ N with c_m ∉ H, and let Dep_Y(N) be the minimum over H. Then Dep_Y(N)/log N → ∞.

*Proof.* Fix K. Split (2^k, 2^{k+1}] into K parts. Once 2^k ≥ 2K these are 1/(4K)-windows. By Theorem 3.3 each part leaves every H for k ≥ k₀. So Dep_Y(2^{k+1}) ≥ K(k − k₀), and liminf Dep_Y(N)/log₂ N ≥ K for every K. ∎

For d = 1, the repository's `moving_window_div_log_tendsto_atTop_iff` (`MuStarLE b x 1` ⇔ movingDeficit/log → ∞, which tracks the extreme-discrepancy deficit on each fixed moving interval) is an **analogue** rather than a direct window form of Corollary 3.5 (which counts prefix departures from digit hyperplanes). A direct local version of Corollary 3.5 follows by partitioning each fixed-ratio window (n, ⌊(1+λ)n⌋] into an arbitrary fixed number K of consecutive parts as in Corollary 3.4: for n ≥ 2K/λ each part is a λ/(2K(1+λ))-window and eventually leaves every H ∈ 𝓗, so min_{H ∈ 𝓗} #{m ∈ (n, ⌊(1+λ)n⌋] : c_m ∉ H} → ∞ as n → ∞.

**The addendum's candidate theorem.** Take Y = (π, log 2, π log 2) and d = 3.

- **Irrationality.** π and log 2 are algebraically independent: `algebraicIndependent_pi_primeLogs` (checked) or S. So 1, π, log 2, π log 2 are ℚ-independent, and every nonzero a·Y is an irrational element of F.
- **(M_Y).** C then supplies (M_Y).
- **Conclusion.** Theorem 3.3 and Corollaries 3.4–3.5 give the candidate statement: four affinely independent columns, each occurring at least M times. The same holds for any d elements of F that are ℚ-independent together with 1.
- **Status.** Conditional on C, plus External input.

**Theorem 3.6 (overlap; chain form).** Let X = (x, Y) ∈ ℝ × ℝ^{d−1}. Assume (M_Y) in dimension d − 1, and that 1, x, Y₁, …, Y_{d−1} are ℚ-independent. Fix λ > 0. Put n_{k+1} = ⌊(1+λ/2)n_k⌋, and let W_k be positions n_k+1, …, ⌊(1+λ)n_k⌋.

There is N such that for every n₀ ≥ N some W_k with k ≥ 0 spans ℝ^d. In particular, spanning λ-windows occur infinitely often.

*Proof.*

1. **Chain geometry, for n_k ≥ 4/λ.**
   - Consecutive windows overlap in O_k = [n_{k+1}+1, ⌊(1+λ)n_k⌋].
   - |O_k| ≥ λn_k/2 − 1 ≥ λ_ov n_{k+1}, where λ_ov = λ/(2(2+λ)).
   - The chain increases and its windows are contiguous, so ∪_k W_k = [n₀+1, ∞).
   - Script B4 checks this arithmetic for 120,000 chain steps.
2. **Overlaps span in Y.** By Theorem 3.3 for Y at ratio λ_ov, for large n₀ every O_k has Y-projections spanning ℝ^{d−1}.
3. **Neighbouring hyperplanes coincide.** Suppose W_k and W_{k+1} are both deficient, with X-columns in H_k and H_{k+1}.
   - Lift d affinely independent Y-projections from O_k to X-columns. These are d affinely independent X-columns in H_k ∩ H_{k+1}, so H_k = H_{k+1}.
   - This common hyperplane is a graph t = α·u + β over the Y-coordinates.
4. **Contradiction.** If all W_k were deficient, they would share one H. Then every X-column after n₀ would lie in H, contradicting Theorem 2.1 for X. ∎

This is the addendum's argument with explicit constants. Its conclusion is *every chain*, which is stronger than *infinitely often*. It is not *every window* (Theorem 3.10).

**Theorem 3.7 (threshold version, adjusted chain step).** Let X = (x, Y) ∈ ℝ × ℝ^{d−1} with 1, x, Y₁, …, Y_{d−1} ℚ-independent. Suppose λ_Y ≥ 0 is such that every sufficiently late window of Y with ratio strictly greater than λ_Y spans ℝ^{d−1} (for example, `MuStarLE b (a·Y) μ_Y` with μ_Y ≥ 1 for all a ∈ A(b, d−1) gives λ_Y = μ_Y − 1, by the argument of Theorem 3.8(ii)). Fix λ > λ_Y and choose a chain step θ with

\[
0 < \theta < \frac{\lambda - \lambda_Y}{1 + \lambda_Y}.
\]

Define the adjusted chain n_{k+1} = ⌊(1+θ)n_k⌋ and fixed-ratio windows W_k = [n_k + 1, ⌊(1+λ)n_k⌋]. Then there is N (depending on Y, b, d, λ, λ_Y, θ) such that for every n₀ ≥ N some W_k with k ≥ 0 spans ℝ^d. In particular, spanning λ-windows occur infinitely often.

*Proof.* The upper bound θ < (λ − λ_Y)/(1 + λ_Y) is equivalent to (λ − θ)/(1 + θ) > λ_Y (and since λ_Y ≥ 0, also ensures θ < λ). Fix λ_ov with λ_Y < λ_ov < (λ − θ)/(1 + θ), and set γ = (λ − θ) − λ_ov(1 + θ) > 0. Whenever n_k ≥ max(1/θ, 1/γ):

1. n_{k+1} = ⌊(1+θ)n_k⌋ ≥ n_k + 1 > n_k, so the chain strictly increases.
2. The overlap O_k = [n_{k+1} + 1, ⌊(1+λ)n_k⌋] has length
   |O_k| = ⌊(1+λ)n_k⌋ − n_{k+1} > (1+λ)n_k − 1 − (1+θ)n_k = (λ − θ)n_k − 1 ≥ λ_ov(1 + θ)n_k ≥ λ_ov n_{k+1}.
   In particular |O_k| ≥ 1 (so ⋃_{k≥0} W_k = [n₀ + 1, ∞)) and the overlap ratio |O_k|/n_{k+1} exceeds λ_ov > λ_Y (tending to (λ − θ)/(1 + θ) > λ_Y as n_k → ∞; checked in script B4b).
3. By the threshold hypothesis for Y at ratio λ_ov > λ_Y, for large n₀ every O_k has Y-projections spanning ℝ^{d−1}, and steps 3–4 of Theorem 3.6 apply verbatim. ∎

*Remark (why the fixed step λ/2 of Theorem 3.6 does not suffice in general).* Setting θ = λ/2 yields limiting overlap ratio (λ/2)/(1 + λ/2) = λ/(2 + λ), so the fixed-step chain n_{k+1} = ⌊(1+λ/2)n_k⌋ is guaranteed to work **only when λ_Y < λ/(2 + λ)** (and never when λ_Y ≥ 1). For larger λ_Y ∈ [λ/(2 + λ), λ) the fixed-step conclusion fails in general: e.g., for b = 2, λ = 1, λ_Y = 1/2 (where λ/(2+λ) = 1/3 < 1/2), placing zeros of y on every overlap (⌊3n_k/2⌋, 2n_k] of the fixed-step chain and bounded-run binary blocks on the exclusive intervals lets every late window of ratio > 1/2 span in y, while setting x equal to y on even exclusive intervals and 0 elsewhere makes every fixed-step window W_k deficient (alternating between x_m = 0 and x_m = y_m) with 1, x, y ℚ-independent.

**Instance X = (e, π, log 2)**, with x = e and Y = (π, log 2). The ℚ-independence of 1, e, π, log 2 comes from S.

- **Under C.** (M_Y) holds (λ_Y = 0). By Theorem 3.6, for every λ > 0 every late fixed-step chain n_{k+1} = ⌊(1+λ/2)n_k⌋ contains a spanning λ-window of (e, π, log 2). This is the addendum's infinitely-often claim. **Label:** Conditional (on the unchecked premise C) + External input (S).
- **Without C (Baker + S, adjusted chain).** Cite Baker's inhomogeneous linear-forms-in-logarithms theorem (Baker 1975, *Transcendental Number Theory*, Theorem 3.1): for fixed algebraic numbers with fixed logarithm branches and algebraic coefficients of degree ≤ D and naive height ≤ B (B ≥ 2), any nonzero inhomogeneous form Λ = β₀ + β₁ log α₁ + ⋯ + β_m log α_m satisfies |Λ| > B^{−C} for an effective constant C > 0 depending only on the logarithms and D.
  - For any a = (a₁, a₂) ∈ A(b, 2) (so a ≠ 0), put α = a·Y = a₁π + a₂ log 2. Fix log(−1) = iπ and log 2 ∈ ℝ. For integer q ≥ 1 and nearest integer m to qα (so |m| ≤ q|α| + 1/2), consider
    Λ = −m − iqa₁ log(−1) + qa₂ log 2 = qα − m.
    Then Λ ≠ 0 by S (or Baker's qualitative independence of 1, iπ, log 2).
  - The coefficient −iqa₁ has minimal polynomial T² + (qa₁)² of degree 2 when a₁ ≠ 0 (and 0 if a₁ = 0), while −m and qa₂ are integers of degree 1. Hence all algebraic coefficients have degree ≤ 2 and naive height bounded by B ≤ K_a q² for K_a = max(2, a₁², |a₂|, |α| + 1) (valid for all q ≥ 1).
  - Baker (1975, Theorem 3.1) with D = 2 gives an effective constant C > 0 (independent of a, q, m) such that ‖qα‖ = |Λ| > (K_a q²)^{−C} = K_a^{−C} q^{−2C}.
  - Substituting q = (b − 1)bⁿ explicitly gives
    radixDist b α n = ‖(b − 1)bⁿ α‖ > K_a^{−C} (b − 1)^{−2C} b^{−2Cn}.
    For every ε > 0, once b^{εn} ≥ K_a^C (b − 1)^{2C}, we obtain radixDist b α n ≥ b^{−(2C + ε)n}, establishing `MuStarLE b α (1 + 2C)` for all a ∈ A(b, 2) (with a common late cutoff since A(b, 2) is finite).
  - Put μ_Y = 1 + 2C and λ_Y = μ_Y − 1 = 2C. Theorem 3.7 then gives: for every λ > 2C = μ_Y − 1 and every chain step θ with 0 < θ < (λ − 2C)/(1 + 2C) = (λ − (μ_Y − 1))/μ_Y, every sufficiently late adjusted chain n_{k+1} = ⌊(1+θ)n_k⌋ contains a spanning λ-window of (e, π, log 2) (and spanning λ-windows occur infinitely often). Note that the fixed step λ/2 of Theorem 3.6 does not apply when 2C ≥ λ/(2 + λ).
  - **Label.** Paper proof + External input (S, and Baker 1975, Theorem 3.1).

**Theorem 3.8 (upgrades to every window).**

- **(i) Mixed exponent 1.** Assume (M_Y), and `MuStarLE b (a·X) 1` for every mixed normal a ∈ A(b, d), that is, with a₀ ≠ 0.
  - Then (M_X) holds: a non-mixed H is ℝ × H′ with H′ ∈ 𝓗(b, d−1), because projecting the spanning grid points keeps them on the grid.
  - So Theorem 3.3 and Corollaries 3.4–3.5 hold for X: every late λ-window spans, with multiplicity, and departures/log N → ∞.
- **(ii) Finite mixed exponent.** Assume (M_Y), and `MuStarLE b (a·X) μ` for the mixed normals.
  - **Ratio above μ − 1.** Every late λ-window with λ > μ − 1 spans. A mixed H would give K b^{−λn} ≥ b^{−(μ−1+ε)n}, and a non-mixed H would make a Y-window deficient.
  - **Ratio at most μ − 1.** Run the chain of 3.6. Suppose J consecutive chain windows are deficient. They share one H, and their union is one deficient window of ratio (1+λ)(1+λ/2)^{J−1} − 1 − o(1). So (1+λ)(1+λ/2)^{J−1} ≤ μ + ε, that is, J ≤ 1 + log((μ+ε)/(1+λ))/log(1+λ/2).
  - **Consequence.** Spanning λ-windows start in every range [N, C(μ, λ)N]. Hence liminf Dep_X(N)/log N > 0.
  - **Exponents.** An irrationality exponent at most μ for α = a·X gives `MuStarLE b (a·X) μ`: substituting q = (b − 1)b^p into |α − m/q| ≥ q^{−(μ + ε/2)} yields radixDist b α p = ‖(b − 1)b^p α‖ = q|α − m/q| ≥ (b − 1)^{−(μ − 1 + ε/2)} b^{−(μ − 1 + ε/2)p} ≥ b^{−(μ − 1 + ε)p} eventually.
- **(iii) The case of e.**
  - The kernel-verified `euler_muStarLE_two` gives `MuStarLE b e 2`, but only for the single coordinate e.
  - Mixed forms a₀e + a₁π + a₂ log 2 with a₀ ≠ 0 have no known irrationality measure. Even the irrationality of e + π is open.
  - S is qualitative, C does not cover e, and Baker covers only the forms without e.
  - Siegel–Shidlovskii and Mahler-type measures cover e and its relatives, but not jointly with π and log 2.
  - **So no input currently yields the every-window upgrade for (e, π, log 2).**

**Theorem 3.9.** Under the hypotheses of 3.6, Dep_X(N) → ∞. This follows from Theorem 2.1 and the finiteness of 𝓗. No rate follows; Theorem 3.10 shows that any rate can fail.

**Theorem 3.10 (obstruction; no external input in the non-explicit form).** Let y ∈ ℝ satisfy `MuStarLE b (ay) 1` for every nonzero integer a, as almost every y does by Borel–Cantelli. Let 1 ≤ t₁ < t₂ < … be positive, strictly increasing integers with t_{k+1}/t_k → ∞. Then there is x with the following properties:

- 1, x, y are ℚ-independent;
- for **every** λ > 0, X = (x, y) has infinitely many deficient λ-windows (both of length ⌈λn⌉ and fixed-ratio windows n+1, …, ⌊(1+λ)n⌋);
- for each fixed λ > 0 — and more generally for each fixed upper ratio bound C > 0 — there is N such that for all n ≥ N and every window W(n, L) with L ≤ Cn (in particular, every fixed-ratio λ-window n+1, …, ⌊(1+λ)n⌋ at C = λ), every column occurring at least twice lies on the diagonal, so multiplicity M = 2 fails;
- Dep_X(N) ≤ #{k : t_k ≤ N}.

So Theorem 3.3 and Corollaries 3.4–3.5 do not transfer from Y to X, and Theorem 3.6 is the right conclusion.

*Proof.*

1. **Choice of x.** Let x be y with digit t_k changed for k in a set Σ. x cannot end in (b−1)^∞, because by Theorem 3.3 every late window of y contains a digit below b − 1 (and infinitely many gap windows avoid all t_k). Distinct Σ give distinct reals, so there are continuum many choices. Pick Σ infinite with x ∉ ℚ + ℚy, which is countable.
2. **Off-diagonal columns.** Columns off the diagonal {v₀ = v₁} occur only at the positions t_k with k ∈ Σ.
3. **Deficient windows.** Since t_{k+1}/t_k → ∞, once t_k + ⌈λt_k⌉ < t_{k+1} (and in particular ⌊(1+λ)t_k⌋ < t_{k+1}), the windows [t_k + 1, t_k + ⌈λt_k⌉] and [t_k + 1, ⌊(1+λ)t_k⌋] contain no t_j. All their columns lie on the diagonal, so they are deficient.
4. **Multiplicity on bounded-ratio windows.** Fix C > 0 (taking C = λ for fixed-ratio λ-windows n+1, …, ⌊(1+λ)n⌋). Choose K so that t_{j+1} > (1+C)t_j for all j ≥ K, and take n ≥ t_K. If W(n, L) with L ≤ Cn contained two edit positions t_i < t_j, then n < t_i < t_j ≤ n + L ≤ (1+C)n < (1+C)t_i; because (t_k) is strictly increasing and t_i > n ≥ t_K, we have i > K, giving t_{i+1} ≤ t_j < (1+C)t_i, a contradiction. Hence W(n, L) contains at most one edit position, so every off-diagonal column occurs at most once.
5. **Departures.** Count departures from the diagonal {v₀ = v₁}. ∎

*Remark (necessity of the upper ratio bound L ≤ Cn).* Because Σ is infinite and the off-diagonal alphabet {0, …, b−1}² \ Δ is finite, by the pigeonhole principle after **any** start n, a sufficiently long unrestricted λ-window W(n, L) (with L/n arbitrarily large) will contain two edits producing the same off-diagonal column. Multiplicity M = 2 therefore fails on all sufficiently late fixed-ratio windows n+1, …, ⌊(1+λ)n⌋ (the exact window form of Corollary 3.4) and bounded-ratio windows L ≤ Cn, rather than over arbitrarily long windows after a start.

**Explicit instance (`External input (Ridout)`).** Take base 2, y = √2, t_k = 2^{k²} (positive and strictly increasing), and x = √2 with every bit t_k flipped.

- **Independence (Paper proof).** z = x − √2 = Σ ±2^{−2^{k²}} is a Liouville number: with q_K = 2^{2^{K²}}, |z − p_K/q_K| ≤ 2q_K^{−2^{2K+1}}. So z is transcendental (Mathlib `Liouville.transcendental`) and lies outside ℚ(√2). Hence 1, x, √2 are ℚ-independent.
- **`MuStarLE 2 (a√2) 1` for a ≠ 0 (`External input (Ridout)`).** This is Ridout's p-adic Roth theorem with 2-power denominators. The repository encodes a different Ridout consequence as the explicit hypothesis `RidoutGap`.
- **Script B5 (2^{17} bits).**
  - The √2-projection spans in every window tested.
  - For λ ∈ {1/2, 1, 7, 100} deficient windows abound: 65,351 of 87,366 at λ = 1/2.
  - No tested fixed-λ window (n+1, …, ⌊(1+λ)n⌋ for λ ∈ {1/2, 1, 7, 100}) contains an off-diagonal column twice.
  - min_H Dep_X(2^{17}) = 4.

## 4. Audit of §4: x + y against x

Fix b ≥ 2 and y. For real x, define agree_n(x, y) = sup{L ∈ ℕ : d_{n+i}(x+y) = d_{n+i}(x) for 1 ≤ i ≤ L} ∈ ℕ ∪ {∞}, and put A_b(n; y) = sup{L ∈ ℕ : ‖bⁿy‖ < b^{−L}} ∈ ℕ ∪ {∞}, which is ∞ exactly when bⁿy ∈ ℤ.

**Theorem 4.1.** If agree_n(x, y) ≥ L, then ‖bⁿy‖ < b^{−L}.

*Proof.* {bⁿ(x+y)} and {bⁿx} share their first L digits, so they lie in one interval of length b^{−L}. Their difference is ≡ bⁿy (mod 1). ∎ This is the addendum's argument, confirmed.

**Theorem 4.2 (exact supremum).** sup_x agree_n(x, y) = A_b(n; y), and the supremum is attained.

*Proof.* First handle the case **bⁿy ∈ ℤ** (equivalently A_b(n; y) = ∞): then bⁿ(x+y) − bⁿx = bⁿy ∈ ℤ, so {bⁿ(x+y)} = {bⁿx} for **every** x ∈ ℝ, every later digit d_{n+i}(x+y) = d_{n+i}(x) agrees (i ≥ 1), and agree_n(x, y) = ∞ = A_b(n; y) for every x.

Now assume **bⁿy ∉ ℤ**, so A = A_b(n; y) ∈ ℕ is finite. Theorem 4.1 gives agree_n(x, y) ≤ A for all x. For ≥, let δ = bⁿy − k with k a nearest integer to bⁿy (either choice if ‖bⁿy‖ = 1/2); then 0 < |δ| < b^{−A}:

- **δ > 0.** Take x = 0. Then {bⁿx} = 0 and {bⁿ(x+y)} = {bⁿy} = δ ∈ (0, b^{−A}), so both expansions have A zero digits after n.
- **δ < 0.** Take x = (1−η)b^{−n} with 0 < η < b^{−A} − |δ|. Then {bⁿx} = 1 − η and {bⁿ(x+y)} = 1 − (η + |δ|). Both lie in (1 − b^{−A}, 1), so both have A digits equal to b − 1 after n. ∎

Script C2 checks the ≤ direction for eight values of x and every n < 1024: 8189 pairs. It also builds extremal x at four indices, two with δ > 0 and two with δ < 0.

**Corollary 4.3.** For fixed (b, y) these are equivalent:

- (a) for every ε > 0, eventually agree_n(x, y) ≤ εn **for all x**;
- (b) for every ε > 0, eventually ‖bⁿy‖ ≥ b^{−εn}.

`MuStarLE b y 1` implies (b), because ‖(b−1)w‖ ≤ (b−1)‖w‖. For b = 2 the two conditions coincide. Once MuStarLE is assumed, irrationality of y is not needed.

For b ≥ 3, (b) is strictly weaker. Take y = 1/(b−1) + Σ_k b^{−t_k} with t_{k+1}/t_k → ∞.

- {bⁿy} lies in [1/(b−1), 1/(b−1) + 1/b + o(1)], so ‖bⁿy‖ stays bounded below.
- But ‖(b−1)b^{t_k}y‖ ≈ (b−1)b^{t_k − t_{k+1}}, so MuStarLE fails.

Script C3 treats b = 3 with t = 2, 16, 512, accounting for the omitted tail. It finds min_{n≤600} ‖3ⁿy‖ = 0.1666665969… > 1/7, so sup_x agree_n ≤ 1, while ‖2·3^{16}y‖ ≤ 3·3^{−496}.

**Theorem 4.4 (uniform disagreement count).** Assume (b). Let Dis_N(x, y) be the number of m ≤ N with d_m(x+y) ≠ d_m(x). Then

\[
\inf_{x\in\mathbb R}\ \frac{\mathrm{Dis}_N(x,y)}{\log N}\ \longrightarrow\ \infty .
\]

*Proof.* Fix K′ and split each (2^k, 2^{k+1}] into K′ parts. For 2^k ≥ 2K′ these are 1/(4K′)-windows. By Corollary 4.3(a) with ε < 1/(4K′), each part contains a disagreement once k ≥ k₀(y, b, K′), **for every x**. So Dis_N(x, y) ≥ K′(log₂ N − k₀ − 1) for all x. ∎

This confirms the addendum's counting claim, including its uniformity in x. Under C it applies to y = π log 2. The window statement 4.3(a) is **strictly stronger** than the uniform count of Theorem 4.4: take b = 2 and let y ∈ (0, 1) have alternating binary digits 0, 1 (so d_{2j−1}(y) = 0, d_{2j}(y) = 1) on every block (2^{2k}, 2^{2k+1}] (k ≥ 1) and digit 0 everywhere else (in particular on every block (2^{2k+1}, 2^{2k+2}]).

- **Linear uniform disagreement count.** For each k ≥ 1 and each even start m = 2^{2k} + 2j (0 ≤ j < 2^{2k−1}) in (2^{2k}, 2^{2k+1}], the expansion of {2^m y} begins with 0, 1 and has 0 at every subsequent odd offset (and in the zero blocks), so 1/4 ≤ {2^m y} < Σ_{r≥1} 2^{−2r} = 1/3 < 1/2, hence ‖2^m y‖ ≥ 1/4 = 2^{−2}. By Theorem 4.1 (with L = 2), agree_m(x, y) ≤ 1 for every x ∈ ℝ, so each of the 2^{2k−1} disjoint adjacent pairs (m+1, m+2) in (2^{2k}, 2^{2k+1}] contains a disagreement for every x. For any N ≥ 8, taking k ≥ 1 maximal with 2^{2k+1} ≤ N gives N < 2^{2k+3} = 16·2^{2k−1}, so inf_{x∈ℝ} Dis_N(x, y) ≥ 2^{2k−1} > N/16, which easily yields inf_x Dis_N(x, y)/log N → ∞.
- **Failure of Corollary 4.3(a).** At every start n_k = 2^{2k+1}, all digits of y on (n_k, 2n_k] are 0, so x = 0 gives agree_{n_k}(0, y) ≥ n_k, violating 4.3(a) for every ε < 1.

**4.5 Integer heads (confirmed).** Put R_n = ⌊bⁿ(x+y)⌋ − ⌊bⁿx⌋.

- **Head error.** bⁿy − R_n = {bⁿ(x+y)} − {bⁿx} ∈ (−1, 1).
- **Signed digits.** Since ⌊b^{n+1}z⌋ = b⌊bⁿz⌋ + d_{n+1}(z), we have R_{n+1} − bR_n = d_{n+1}(x+y) − d_{n+1}(x) ∈ [−(b−1), b−1].

Script C1 certifies both for x = e and y = π log 2: up to 4096 in base 2 and up to 1200 in base 10.

**4.6 The A2 §2 hypotheses, one by one.** Put e_n = bⁿy − R_n.

1. **Integer heads.** R_n ∈ ℤ. ✓
2. **Bounded error.** |e_n| ≤ C. ✓ with C = 1.
3. **Finite alphabet.** d_n = R_n − bR_{n−1} = be_{n−1} − e_n takes values in {−(b−1), …, b−1}. ✓
4. **Fixed base.** b ≥ 2 is fixed. ✓
5. **Membership.** y = π log 2 ∈ F, since F is a field containing π and log 2 (A2 §3). ✓
6. **Irrationality.** π log 2 is transcendental by `algebraicIndependent_pi_primeLogs` (checked) or by S. ✓

So A2 §2 applies. It gives L + log_b[P]_T = o(j) and J(k)/k → ∞, hence p(k)/k → ∞ for the stream d_n(x+y) − d_n(x). **Status: Conditional on C, plus External input.**

- **Uniform in x.** The subspace inequality involves only y, b and the integer vectors (b^j, b^i, P). Its finite exceptional union therefore depends on (y, b, ε) and not on x. A contradiction sequence may vary x, because P/b^j → (1 − b^{−h})y whatever x is. So J_x(k) ≥ k/δ for k ≥ k₀(δ) uniformly, and inf_x p_x(k)/k → ∞.
- **What MuStarLE alone gives.** Fix the lag h = j − i. Then |(b^j − b^i)y − P| < 2b^{−L} says radixDist b (ay) i < 2b^{−L} with a = (b^h − 1)/(b − 1) ∈ ℤ. So the MuStarLE family gives L = o(i) for each bounded lag. The complexity argument also needs unbounded lags, the plane case of A2 §2, and therefore C.
- **Algebraic y.** For algebraic irrational y, Schlickewei's p-adic Subspace Theorem replaces C, as in Phase 59 §2 and Adamczewski–Bugeaud. The conclusion is then classical External input.
- **Scope.** None of this yields a frequency, normality or density statement for x or x + y.

**Script C1 measurements (finite).**

- **Signed alphabet.** All 3 values occur in base 2 and all 19 in base 10.
- **Block counts** of the difference stream for k = 1, …, 10 in base 2: 3, 9, 27, 81, 242, 677, 1489, 2455, 3243, 3724.
- **First repeats.** The offsets J(k) are listed, and |(b^j − b^i)y − (R_j − R_i)| < 2b^{−k} is certified at each first repeat: k ≤ 14 in base 2 and k ≤ 6 in base 10.
- **Closest approach.** The largest min{k : ‖(b−1)bⁿy‖ ≥ b^{−k}} on the prefix (with both lower and upper endpoints certified at every n) is 12 at n = 1048 in base 2 (n ≤ 4096), and 4 at n = 22, 759, 1199 in base 10 (n ≤ 1200).

## 5. Audit of §5: where convergence enters

**Proposition 5.1 (derivative test).** Let X ∈ ℝ^d be algebraically independent over ℚ, hence over ℚ̄. Let F ∈ ℚ̄[X₁, …, X_d]. Suppose X_n = X + v r_n + o(r_n) with v ∈ ℚ̄^d, r_n ≠ 0 and r_n → 0. Then

\[
F(X_n)-F(X)=(D_vF)(X)\,r_n+o(r_n).
\]

If D_vF is a nonzero polynomial, then (D_vF)(X) ≠ 0. So F(X_n) ≠ F(X) for all large n, and |F(X_n) − F(X)| ≍ |r_n|.

*Proof.* Taylor expansion of a polynomial, then algebraic independence over ℚ̄. ∎

**The addendum's example.**

- **Exact expansion.** (e + ar)(π + cr) − eπ = (aπ + ce)r + acr², with D_v(XY) = aY + cX (script D1).
- **One coefficient zero.** If a = 0 or c = 0, nonvanishing is trivial.
- **Both nonzero.** Nonvanishing then means e/π ≠ −a/c, so it needs e/π ∉ ℚ̄. **This is classically open.** It follows from `algebraicIndependent_e_pi` (External input).

Script D2 checks the expansion with certified enclosures. It takes e_n = Σ_{k≤n} 1/k! (so a = −1 asymptotically) and r_n = 1/(n+1)!. For c ∈ {1, −2/3} and n ∈ {10, 20, 40, 80}, the quotient (e_nπ_n − eπ)/r_n lies within 8/(n+2) of −π + ce.

**Counterexamples (confirmed).**

1. **D_vF ≡ 0.** F = X − Y or F = (X − Y)², with v = (1, 1). The leading term vanishes at every point (script D1).
2. **Transcendental coefficients.** Put e_n = e(1+r_n) and π_n = π/(1+r_n). Then e_nπ_n = eπ exactly. Here (a, c) = (e, −π) and aπ + ce = 0, so algebraicity of v is necessary (script D3).
3. **Varying coefficients.** Take integer pairs (a_n, c_n) = (p_n, −q_n) from the convergents p_n/q_n of e/π (or by Dirichlet approximation if one avoids assuming e/π ∉ ℚ); then |a_nπ + c_ne| = |p_nπ − q_ne| ≤ π/q_n → 0. More generally, |a_nπ + c_ne| = π|c_n|·|a_n/c_n + e/π| → 0 requires |c_n|·|a_n/c_n + e/π| → 0; ratio convergence a_n/c_n → −e/π alone only forces the normalized residual (a_nπ + c_ne)/c_n → 0 (multiplying (a_n, c_n) by a large integer preserves the ratio while blowing up a_nπ + c_ne). Script D4 certifies |1823758π − 2107767e| < 10^{−7}. Proposition 5.1 is pointwise in v. S supplies no rate, and no irrationality measure for e/π is known.

## 6. What changes and what does not

- **Proved with no external input.** Theorems 2.1–2.3 and Proposition 2.4. Lemmas 3.1–3.2. Theorem 3.3 and Corollaries 3.4–3.5 as implications from (M_Y). Theorems 3.6–3.9 and the non-explicit form of Theorem 3.10 under their stated hypotheses. Theorems 4.1–4.4, with 4.4 under (b). Proposition 5.1 and all counterexamples.
- **External input.**
  - the S rows of the §2 table, and the (e, π) row via `algebraicIndependent_e_pi`;
  - the §5 nonvanishing for a, c ≠ 0;
  - the Baker version of the (e, π, log 2) instance (S, and Baker 1975, Theorem 3.1);
  - the explicit √2 obstruction of Theorem 3.10 (`External input (Ridout)`).
- **Conditional (on the unchecked premise C).** The §3 candidate theorem for (π, log 2, π log 2), the every-λ instance for (e, π, log 2), §4 for y = π log 2, and the §4 complexity claim.
- **Benchmarks.** BC entries for e, π and log 2, and every family status, are unchanged.

## 7. Literature and novelty (not exhaustive)

We ran four standard web searches on 2026-12-13 and checked the repository's Phase 19 literature notes.

- **Adamczewski–Bugeaud** (Ann. Math. 2007): p(n)/n → ∞ for algebraic irrationals via the Subspace Theorem. This is the template for A2 §2. Their result on two algebraic numbers sharing blocks is related to §4; we did not verify its exact statement.
- **Bugeaud–Kim** (arXiv:1510.00282; Ann. SNS Pisa 2017): complexity lower bounds for e and log(1 + 1/a) from irrationality exponents.
- **Amou–Bugeaud**: exponents v_b for b-ary expansions. Venue not verified.
- **Murakami–Tachiya** (arXiv:2205.15601; Arch. Math. 2023, DOI 10.1007/s00013-023-01919-1): ℚ-linear independence from zero strings in base b. This is the closest in spirit to Theorem 2.1.
- **arXiv:2403.11170**: longest common substrings of two expansions. §4 instead compares aligned digits of x + y and x.
- **Rauzy (1976), Kamae (1976), Bergelson–Downarowicz (arXiv:2506.12929)**: adding normal numbers (Phase 19). The repository's `SharpTranslation` identity, sup_x |D_N(x+z) − D_N(x)| = 1 − D_N(z), is a frequency analogue of Theorem 4.2.

**Novelty status.** The search found none of the following stated in this form:

- Theorem 2.1 with several streams, affine span, offsets and signed heads. Its one-dimensional case is folklore.
- Theorem 2.3, sharp at every offset.
- The chain-overlap Theorem 3.6 and the obstruction 3.10.
- The exact identity of Theorem 4.2.

Each argument is short and elementary, so independent rediscovery is likely. **No novelty is claimed.** A human literature check is required before any priority statement.

## 8. Lean blueprint: `NormalityChecker/Phase65JointDigits.lean`

This blueprint lists statements only. It is **uncompiled**, and no Lean file was created. Reused names were checked by grep at `250deaca`:

- `NormalityChecker.shift`;
- `SimpleNormalityKernel.wordAt` and `distInt`;
- `ConvergenceDynamics.intPrefix` and `wordAt_eq_prefix_sub`;
- `Phase64MonicQuadraticAndWindows.radixDist`, `MuStarLE` and `euler_muStarLE_two`;
- `CapTwoJointWeyl.IndependentModAlgebraic` and `independentModAlgebraic_monomials`.

Parts A–C have no external hypothesis. Part D takes S, the e–π theorem and the consumed C-consequence as **explicit `Prop` hypotheses, never axioms**, so `#print axioms` stays at `propext`, `Classical.choice` and `Quot.sound`. `λ` is a Lean keyword, so the window ratio is written `ρ`.

```lean
module

public import NormalityChecker.Phase64MonicQuadraticAndWindows
public import NormalityChecker.CapTwoJointWeyl
public import NormalityChecker.ConvergenceDynamics
import Mathlib.Tactic

namespace NormalityChecker.Phase65JointDigits
open Filter SimpleNormalityKernel ConvergenceDynamics Phase64MonicQuadraticAndWindows

/-! ## Part A. Simultaneous columns (no external input) -/

/-- Digit `m + 1` of `x`, namely `⌊b * fract (b^m * x)⌋`. -/
noncomputable def digit (b : ℕ) (x : ℝ) (m : ℕ) : ℕ := wordAt b 1 x m

/-- The column at index `n + 1` with offsets `s`. -/
noncomputable def col (b : ℕ) {d : ℕ} (X : Fin d → ℝ) (s : Fin d → ℕ) (n : ℕ) :
    Fin d → ℤ := fun j => digit b (X j) (n + s j)

def Recurrent {d : ℕ} (c : ℕ → Fin d → ℤ) : Set (Fin d → ℤ) :=
  {v | ∃ᶠ n in atTop, c n = v}

/-- Full affine span with an integer-determinant witness (no ℚ/ℝ affine-span transfer). -/
def AffFull {d : ℕ} (S : Set (Fin d → ℤ)) : Prop :=
  ∃ v : Fin (d + 1) → Fin d → ℤ, (∀ i, v i ∈ S) ∧
    (Matrix.of fun i j : Fin d => v i.succ j - v 0 j).det ≠ 0

/-- `1, X 0, …, X (d-1)` are linearly independent over ℚ (integer form). -/
def QIndepOne {d : ℕ} (X : Fin d → ℝ) : Prop :=
  ∀ (a : Fin d → ℤ) (r : ℚ), (∑ j, (a j : ℝ) * X j) = r → a = 0

theorem qIndepOne_of_independentModAlgebraic {d : ℕ} {X : Fin d → ℝ}
    (h : CapTwoJointWeyl.IndependentModAlgebraic X) : QIndepOne X

theorem eventually_mem_recurrent {d B : ℕ} (c : ℕ → Fin d → ℤ)
    (hc : ∀ n j, 0 ≤ c n j ∧ c n j < B) : ∀ᶠ n in atTop, c n ∈ Recurrent c

theorem exists_hyperplane_of_not_affFull {d : ℕ} {S : Set (Fin d → ℤ)} (hS : S.Finite)
    (hne : S.Nonempty) (h : ¬ AffFull S) :
    ∃ a : Fin d → ℤ, a ≠ 0 ∧ ∃ c : ℤ, ∀ v ∈ S, ∑ j, a j * v j = c

theorem fract_eq_tsum_digit {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (s : ℕ) :
    Int.fract ((b : ℝ) ^ s * x) = ∑' m : ℕ, (digit b x (s + m) : ℝ) / (b : ℝ) ^ (m + 1)

/-- Theorem 2.1. -/
theorem recurrent_affFull {b d : ℕ} (hb : 2 ≤ b) {X : Fin d → ℝ} (hX : QIndepOne X)
    (s : Fin d → ℕ) : AffFull (Recurrent (col b X s))

/-- Theorem 2.2: any integer heads with bounded error. -/
theorem recurrent_affFull_signed {b d : ℕ} (hb : 2 ≤ b) {X : Fin d → ℝ}
    (hX : QIndepOne X) (R : ℕ → Fin d → ℤ) (C : ℝ)
    (hR : ∀ n j, |(b : ℝ) ^ n * X j - R n j| ≤ C) (s : Fin d → ℕ) :
    AffFull (Recurrent fun n j => R (n + s j + 1) j - b * R (n + s j) j)

/-- Theorem 2.3. -/
theorem sparse_sharp {b d : ℕ} (hb : 2 ≤ b) :
    ∃ X : Fin d → ℝ, AlgebraicIndependent ℚ X ∧ ∀ s : Fin d → ℕ,
      Recurrent (col b X s) = insert 0 (Set.range fun j => Pi.single j 1)

/-! ## Part B. Windows under `MuStarLE` (hypotheses explicit) -/

/-- Columns at indices `n + 1, …, n + L`. -/
noncomputable def windowCols (b : ℕ) {d : ℕ} (X : Fin d → ℝ) (n L : ℕ) :
    Set (Fin d → ℤ) := (fun i => col b X 0 (n + i)) '' Set.Iio L

/-- Primitive `(a, c)` of the hyperplanes through `d` affinely independent grid points,
built by `Finset.image` over `powersetCard d` of the grid. -/
noncomputable def normals (b d : ℕ) : Finset ((Fin d → ℤ) × ℤ)

def MuFamily (b d : ℕ) (Y : Fin d → ℝ) : Prop :=
  ∀ ac ∈ normals b d, MuStarLE b (∑ j, (ac.1 j : ℝ) * Y j) 1

noncomputable def departures (b : ℕ) {d : ℕ} (Y : Fin d → ℝ) (a : Fin d → ℤ) (c : ℤ)
    (N : ℕ) : ℕ :=
  ((Finset.range N).filter fun m => ∑ j, a j * col b Y 0 m j ≠ c).card

/-- General geometric chain `n_{k+1} = ⌊(1 + θ) * n_k⌋₊` (Theorem 3.6 uses `θ = ρ / 2`;
Theorem 3.7 chooses `0 < θ < (ρ - ρ_Y) / (1 + ρ_Y)`). -/
noncomputable def chainStep (θ : ℝ) (n₀ : ℕ) : ℕ → ℕ
  | 0 => n₀
  | k + 1 => ⌊(1 + θ) * chainStep θ n₀ k⌋₊

noncomputable def chain (ρ : ℝ) (n₀ : ℕ) : ℕ → ℕ := chainStep (ρ / 2) n₀

/-- Lemma 3.2 (`hd : 0 < d` handles `S = ∅` by selecting any grid point and extending). -/
theorem subset_hyperplane_of_not_affFull {b d : ℕ} (hb : 2 ≤ b) (hd : 0 < d)
    {S : Set (Fin d → ℤ)} (hgrid : ∀ v ∈ S, ∀ j, 0 ≤ v j ∧ v j < b) (h : ¬ AffFull S) :
    ∃ ac ∈ normals b d, ∀ v ∈ S, ∑ j, ac.1 j * v j = ac.2

/-- Lemma 3.1. -/
theorem radixDist_le_of_window {b d : ℕ} (hb : 2 ≤ b) (Y : Fin d → ℝ) (a : Fin d → ℤ)
    (c : ℤ) (n L : ℕ) (h : ∀ v ∈ windowCols b Y n L, ∑ j, a j * v j = c) :
    radixDist b (∑ j, (a j : ℝ) * Y j) n ≤
      (|(c : ℝ)| + ((b : ℝ) - 1) * ∑ j, |(a j : ℝ)|) * (b : ℝ) ^ (-(L : ℤ))

/-- Theorem 3.3. -/
theorem window_affFull {b d : ℕ} (hb : 2 ≤ b) {Y : Fin d → ℝ} (hY : MuFamily b d Y)
    {ρ : ℝ} (hρ : 0 < ρ) :
    ∀ᶠ n in atTop, ∀ L : ℕ, ρ * n ≤ L → AffFull (windowCols b Y n L)

/-- Corollary 3.4, with `M` fixed before `n`. -/
theorem window_multiplicity {b d : ℕ} (hb : 2 ≤ b) {Y : Fin d → ℝ}
    (hY : MuFamily b d Y) {ρ : ℝ} (hρ : 0 < ρ) (M : ℕ) :
    ∀ᶠ n in atTop, AffFull {v | M ≤ ((Finset.range (⌊(1 + ρ) * n⌋₊ - n)).filter
      fun i => col b Y 0 (n + i) = v).card}

/-- Corollary 3.5 (the family is finite, so the minimum follows). -/
theorem departures_div_log_tendsto {b d : ℕ} (hb : 2 ≤ b) {Y : Fin d → ℝ}
    (hY : MuFamily b d Y) : ∀ ac ∈ normals b d,
    Tendsto (fun N : ℕ => (departures b Y ac.1 ac.2 N : ℝ) / Real.log N) atTop atTop

theorem qIndepOne_of_muStar_all {b d : ℕ} (hb : 2 ≤ b) {Y : Fin d → ℝ}
    (hY : ∀ a : Fin d → ℤ, a ≠ 0 → MuStarLE b (∑ j, (a j : ℝ) * Y j) 1) :
    QIndepOne Y

/-- Theorem 3.6 (chain form, fixed step `ρ / 2`). -/
theorem chain_has_spanning_window {b d : ℕ} (hb : 2 ≤ b) {x : ℝ} {Y : Fin d → ℝ}
    (hY : MuFamily b d Y) (hX : QIndepOne (Fin.cons x Y : Fin (d + 1) → ℝ))
    {ρ : ℝ} (hρ : 0 < ρ) :
    ∀ᶠ n₀ in atTop, ∃ k, AffFull (windowCols b (Fin.cons x Y) (chain ρ n₀ k)
      (⌊(1 + ρ) * chain ρ n₀ k⌋₊ - chain ρ n₀ k))

/-- Theorem 3.7 (threshold version, with explicit adjusted step `θ`). -/
theorem chain_has_spanning_window_threshold {b d : ℕ} (hb : 2 ≤ b) {x : ℝ} {Y : Fin d → ℝ}
    {ρ_Y ρ θ : ℝ} (hρY : 0 ≤ ρ_Y) (hρ : ρ_Y < ρ)
    (hθ0 : 0 < θ) (hθ : θ < (ρ - ρ_Y) / (1 + ρ_Y))
    (hY : ∀ r : ℝ, ρ_Y < r → ∀ᶠ n in atTop, ∀ L : ℕ, r * n ≤ L → AffFull (windowCols b Y n L))
    (hX : QIndepOne (Fin.cons x Y : Fin (d + 1) → ℝ)) :
    ∀ᶠ n₀ in atTop, ∃ k, AffFull (windowCols b (Fin.cons x Y) (chainStep θ n₀ k)
      (⌊(1 + ρ) * chainStep θ n₀ k⌋₊ - chainStep θ n₀ k))

/-- Theorem 3.8(i): `hY` covers non-mixed normals (`ac.1 0 = 0`), while `hmix` is quantified
only over mixed normals (`ac.1 0 ≠ 0`). -/
theorem window_affFull_of_mixed {b d : ℕ} (hb : 2 ≤ b) {x : ℝ} {Y : Fin d → ℝ}
    (hY : MuFamily b d Y)
    (hmix : ∀ ac ∈ normals b (d + 1), ac.1 0 ≠ 0 →
      MuStarLE b (∑ j, (ac.1 j : ℝ) * Fin.cons x Y j) 1)
    {ρ : ℝ} (hρ : 0 < ρ) :
    ∀ᶠ n in atTop, ∀ L : ℕ, ρ * n ≤ L → AffFull (windowCols b (Fin.cons x Y) n L)

/-- Theorem 3.10 (non-explicit form: deficient windows, bounded-ratio / fixed-`ρ`
multiplicity `M = 2` failure, and prescribed departure upper bound). -/
theorem obstruction {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : ∀ a : ℤ, a ≠ 0 → MuStarLE b (a * y) 1)
    (t : ℕ → ℕ) (ht_pos : ∀ k, 0 < t k) (ht_mono : StrictMono t)
    (ht_gap : Tendsto (fun k => (t (k + 1) : ℝ) / t k) atTop atTop) :
    ∃ x : ℝ, QIndepOne ![x, y] ∧
      (∀ ρ : ℝ, 0 < ρ → ∃ᶠ n in atTop,
        ¬ AffFull (windowCols b ![x, y] n (⌊(1 + ρ) * n⌋₊ - n))) ∧
      (∀ C : ℝ, 0 < C → ∀ᶠ n in atTop, ∀ L : ℕ, (L : ℝ) ≤ C * n →
        ¬ AffFull {v | 2 ≤ ((Finset.range L).filter
          fun i => col b ![x, y] 0 (n + i) = v).card}) ∧
      (∀ N : ℕ, departures b ![x, y] ![1, -1] 0 N ≤
        ((Finset.range N).filter fun m => ∃ k < N, t k = m + 1).card)

/-! ## Part C. `x + y` against `x` (no external input) -/

/-- Theorem 4.1. -/
theorem distInt_lt_of_agree {b : ℕ} (hb : 2 ≤ b) (x y : ℝ) (n L : ℕ)
    (h : ∀ i < L, digit b (x + y) (n + i) = digit b x (n + i)) :
    distInt ((b : ℝ) ^ n * y) < (b : ℝ) ^ (-(L : ℤ))

/-- Theorem 4.2, attainment. -/
theorem exists_agree_of_distInt_lt {b : ℕ} (hb : 2 ≤ b) (y : ℝ) (n L : ℕ)
    (h : distInt ((b : ℝ) ^ n * y) < (b : ℝ) ^ (-(L : ℤ))) :
    ∃ x : ℝ, ∀ i < L, digit b (x + y) (n + i) = digit b x (n + i)

/-- Corollary 4.3. -/
theorem agree_uniform_iff {b : ℕ} (hb : 2 ≤ b) (y : ℝ) :
    (∀ ε > 0, ∀ᶠ n in atTop, ∀ x : ℝ, ∀ L : ℕ, ε * n < L →
        ∃ i < L, digit b (x + y) (n + i) ≠ digit b x (n + i)) ↔
      ∀ ε > 0, ∀ᶠ n : ℕ in atTop, (b : ℝ) ^ (-(ε * n)) ≤ distInt ((b : ℝ) ^ n * y)

theorem distInt_lower_of_muStarLE {b : ℕ} (hb : 2 ≤ b) {y : ℝ} (hy : MuStarLE b y 1) :
    ∀ ε > 0, ∀ᶠ n : ℕ in atTop, (b : ℝ) ^ (-(ε * n)) ≤ distInt ((b : ℝ) ^ n * y)

/-- Theorem 4.4. -/
theorem disagree_div_log_uniform {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : ∀ ε > 0, ∀ᶠ n : ℕ in atTop, (b : ℝ) ^ (-(ε * n)) ≤ distInt ((b : ℝ) ^ n * y))
    (K : ℝ) : ∀ᶠ N : ℕ in atTop, ∀ x : ℝ,
      K * Real.log N ≤ ((Finset.range N).filter
        fun m => digit b (x + y) m ≠ digit b x m).card

/-- Section 4.5. -/
theorem diffHead_abs_lt (b : ℕ) (x y : ℝ) (n : ℕ) :
    |(b : ℝ) ^ n * y - (intPrefix b (x + y) n - intPrefix b x n)| < 1

/-- Section 4.5, from `wordAt_eq_prefix_sub` with `L = 1`. -/
theorem diffHead_step (b : ℕ) (x y : ℝ) (n : ℕ) :
    (intPrefix b (x + y) (n + 1) - intPrefix b x (n + 1)) -
        b * (intPrefix b (x + y) n - intPrefix b x n) =
      (digit b (x + y) n : ℤ) - digit b x n

/-! ## Part D. External applications (hypotheses as parameters, never axioms) -/

def SchanuelStatement : Prop :=
  ∀ (n : ℕ) (z : Fin n → ℂ), LinearIndependent ℚ z →
    n ≤ Algebra.trdeg ℚ
      (IntermediateField.adjoin ℚ (Set.range z ∪ Set.range (Complex.exp ∘ z)))

theorem e_pi_log2_algebraicIndependent (hS : SchanuelStatement) :
    AlgebraicIndependent ℚ ![Real.exp 1, Real.pi, Real.log 2]

theorem e_pi_columns {b : ℕ} (hb : 2 ≤ b)
    (hEPi : AlgebraicIndependent ℚ ![Real.exp 1, Real.pi]) (s : Fin 2 → ℕ) :
    AffFull (Recurrent (col b ![Real.exp 1, Real.pi] s))

theorem monomial_columns {b d : ℕ} (hb : 2 ≤ b) (hS : SchanuelStatement)
    (e : Fin d → Fin 3 →₀ ℕ) (he : Function.Injective e) (h0 : ∀ i, e i ≠ 0)
    (s : Fin d → ℕ) :
    AffFull (Recurrent (col b
      (fun i => (e i).prod fun j k => ![Real.exp 1, Real.pi, Real.log 2] j ^ k) s))

/-- The only C-dependent input enters as the consumed `MuStarLE` family. -/
theorem curvePeriod_window_multiplicity {b : ℕ} (hb : 2 ≤ b)
    (hC : MuFamily b 3 ![Real.pi, Real.log 2, Real.pi * Real.log 2])
    {ρ : ℝ} (hρ : 0 < ρ) (M : ℕ) :
    ∀ᶠ n in atTop, AffFull {v | M ≤ ((Finset.range (⌊(1 + ρ) * n⌋₊ - n)).filter
      fun i => col b ![Real.pi, Real.log 2, Real.pi * Real.log 2] 0 (n + i) = v).card}

end NormalityChecker.Phase65JointDigits
```

**Proof routes.**

- **`exists_hyperplane_of_not_affFull`.** Take a ℚ-linear functional vanishing on the proper span of the differences (`Submodule.exists_le_ker_of_lt_top`) and clear denominators.
- **`fract_eq_tsum_digit`.** Telescope `wordAt_eq_prefix_sub`. The tail tends to 0 because 0 ≤ fract < 1.
- **`recurrent_affFull`.** Follow steps 1–4 of Theorem 2.1, using `hasSum_geometric_of_lt_one`.
- **`subset_hyperplane_of_not_affFull`.** With `hd : 0 < d`, treat `S = ∅` by starting from any grid point (e.g., `0`) and extending to `d` affinely independent grid points.
- **`chain_has_spanning_window` and `chain_has_spanning_window_threshold`.** Use the lifting lemma: d points whose projections are affinely independent are themselves affinely independent. Then two hyperplanes sharing them are equal, via the determinant form of `AffFull`. In Theorem 3.7, `0 < θ < (ρ - ρ_Y) / (1 + ρ_Y)` yields an overlap ratio strictly exceeding an intermediate `ρ_ov > ρ_Y`.
- **`window_affFull_of_mixed`.** Split `ac ∈ normals b (d + 1)` on `ac.1 0 = 0`: the `≠ 0` branch uses `hmix`; the `= 0` branch projects to `normals b d` (up to sign, absorbed by sign invariance of `radixDist`) and applies `hY`.
- **`obstruction`.** Cardinality, by `Cardinal.mk_le_of_injective` against the countable set ℚ + ℚy; `ht_pos` and `ht_mono` imply `k + 1 ≤ t k` and `t i > n ≥ t K → i > K`, giving at most one edit in any late window of length `L ≤ C * n` (which covers fixed-`ρ` windows at `C = ρ`) and the diagonal departure bound.
- **Part C.** Uses only `Int.floor` and `Int.fract` lemmas.

## 9. Finite certificate

Both commands exit 0 with empty stderr and produce byte-identical stdout:

```
python -I -B scripts/phase65_w1_add_schanuel_joint_opus.py
python -I -B -O scripts/phase65_w1_add_schanuel_joint_opus.py
```

The runs used Python 3.13.13 on Windows; each takes about 7 s.

| File | Bytes | SHA-256 |
|---|---|---|
| `scripts/phase65_w1_add_schanuel_joint_opus.py` (1,318 lines, 0 CR bytes) | 53,496 | `c8153ec835a7e766f3577403da30b8386cc5cad1cfa1432b5bf9f9324292595f` |
| stdout, both modes (75 LF-terminated ASCII lines, 0 CR bytes) | 8,387 | `fac37433a5a4a9142f048d26bdf22c638c6a821f99b0fe6b14ca51490f4ce11f` |

**Arithmetic.** The script uses only exact integers and `Fraction`s. It reads no repository file.

**Embedded AST self-check (14,311 nodes).** It rejects:

- float and complex literals;
- the names `float`, `complex`, `pow`, `round`, `eval`, `exec` and `__debug__`;
- true division (`ast.Div`) and negative literal exponents;
- `assert`;
- imports of `math` other than `comb`, `gcd` and `isqrt`.

Checks use an explicit `need` function, so `-O` changes nothing. Stdout is written as bytes with LF line ends. It reports 792,494 exact checks passed.

**Enclosures.** Each constant is enclosed at 2^{−5312} with rigorous error bounds:

- e: factorial series, every floor error < 2 and tail < 4;
- π: Machin's formula, each term error < 49/24 and tail < 2;
- log 2: Σ 1/(k2^k);
- √2: `isqrt`.

Every printed digit is certified by matching floors at both ends of the enclosure. The first 50 decimals of each constant agree with published expansions.

**Sections.**

- **A (§2).** Columns of (e, π) and (e, π, log 2) under six binary and three decimal offset vectors, monomials of degree at most 3, signed heads, and (π, 4 − π). Exact rational cycles test the converse and verify the series identity of step 3. Also the sparse sharpness example under ten offset vectors, and the vertex-set change.
- **B (§3).** The exact window identity and bound (432 cases); 𝓗(b, d) for six (b, d) with exhaustive coverage checks; subwindow, fixed-step (B4, 120,000 steps) and threshold-adjusted (B4b, 16,000 steps) chain-overlap arithmetic; the (x, √2) obstruction to 2^{17} bits.
- **C (§4).** Universal `dist_bounds` interval checks (8 cases including `[1/4, 9/8]`); heads, signed differences, agreement blocks, block counts, first repeats with the A2 residual, and the finite MuStarLE-type measurement (both endpoints certified at every n, confirming binary max 12 at n = 1048 and decimal max 4 at n = 22, 759, 1199), for (e, π log 2) in bases 2 and 10. Also the uniform-in-x bound with extremal x, and the base-3 separation example.
- **D (§5).** The polynomial identity and directional derivatives, enclosure checks of the leading coefficient, exact cancellation, and certified convergents of e/π.

All of these are finite measurements. None establishes a limit, a recurrence or a density.

## Repair Ledger (`W1-Add-Schanuel-Repair-Neon` closing `R1-01`–`R1-11`)

Targeted repair pass addressing every finding in the cross-provider AI referee report `notes/phase65/r1-add-schanuel-review-sol.md`. Cross-provider AI review is internal review and **not independent human peer review**.

| ID | Severity | Closed at (this note / companion script) | Summary of repair |
|---|---|---|---|
| R1-01 | Major | Note L31–L32, L246–L262, L266, L276–L277, L549–L555, L595–L602; Script L833–L857 (`B4b`) | Replaced the false fixed-step `λ/2` claim in Theorem 3.7 with explicit adjusted step `0 < θ < (λ − λ_Y)/(1 + λ_Y)` (overlap ratio → `(λ − θ)/(1 + θ) > λ_Y`), noted that fixed `λ/2` works only when `λ_Y < λ/(2+λ)`, propagated into Baker + S and §0, and added `B4b` (16,000 steps) and §8 `chainStep` / `chain_has_spanning_window_threshold`. |
| R1-02 | Major | Note L34, L166, L298–L316, L324, L613–L626; Script L922–L924 (`B5`) | Restricted Theorem 3.10's multiplicity `M = 2` failure to each fixed `λ > 0` on windows `n+1, …, ⌊(1+λ)n⌋` (more generally any fixed upper ratio `L ≤ Cn`), explained why unrestricted long windows fail by pigeonhole, required positive strictly increasing `1 ≤ t₁ < t₂ < …`, and aligned §0, `B5`, and §8 `obstruction`. |
| R1-03 | Minor | Note L10–L12, L15, L22, L34, L57–L62, L317–L320, L431–L437 | Recorded Sutherland's incompatible v4.36.0 `lean4lean` export test alongside passing comparator/`lean4lean --fresh` checks and still-running `leanchecker --fresh`; labelled `C` an unchecked premise with `Conditional` applications; kept the explicit √2 example under `External input (Ridout)` consistently with §6. |
| R1-04 | Minor | Note L122 | Stated exact weighted dyadic relations `2^{s₁}e − 2^{s₂}π` and `2^{s₁}e + 2^{s₂}π` at unequal offsets `(s₁, s₂)`, reducing to `e ± π` at zero offsets or equal offsets via division by `2^{s₁}`. |
| R1-05 | Minor | Note L218 | Described `moving_window_div_log_tendsto_atTop_iff` as a 1-dimensional analogue of Corollary 3.5 (tracking moving extreme-discrepancy deficit), and added the direct local fixed-ratio window version via `K`-part partition as in Corollary 3.4. |
| R1-06 | Minor | Note L11, L32, L267–L277, L288 | Cited Baker (1975, Theorem 3.1) explicitly, used degree-2 minimal polynomial `T² + (qa₁)²` and quadratic height bound `B ≤ K_a q²`, and explicitly substituted `q = (b−1)bⁿ` in `radixDist` to derive `MuStarLE b α (1 + 2C)` (and similarly in Theorem 3.8(ii)). |
| R1-07 | Minor | Note L329, L335–L342 | Defined `agree_n` and `A_b` in `ℕ ∪ {∞}` and handled the `bⁿy ∈ ℤ` (`A = ∞`) case first in Theorem 4.2 before entering finite-length `δ > 0` / `δ < 0` arithmetic. |
| R1-08 | Minor | Note L368–L371 | Proved strictness of Corollary 4.3(a) over Theorem 4.4 via the binary example with alternating `0, 1` on `(2^{2k}, 2^{2k+1}]` and `0` on `(2^{2k+1}, 2^{2k+2}]`, giving `inf_x Dis_N(x, y) > N/16` while `agree_{2^{2k+1}}(0, y) ≥ 2^{2k+1}`. |
| R1-09 | Minor | Note L40, L427 | Replaced raw ratio convergence with convergent pairs `(a_n, c_n) = (p_n, −q_n)` (`|p_nπ − q_ne| ≤ π/q_n → 0`) and the general requirement `|c_n|·|a_n/c_n + e/π| → 0`, noting that integer rescaling breaks residual convergence under ratio convergence alone. |
| R1-10 | Minor | Note L187–L189, L549–L560, L595–L626, L701–L704 | Added `hd : 0 < d` to `subset_hyperplane_of_not_affFull` (handling `S = ∅`), added `chainStep` and `chain_has_spanning_window_threshold`, quantified `window_affFull_of_mixed`'s `hmix` only over `ac.1 0 ≠ 0`, and expanded `obstruction` with bounded-ratio multiplicity failure and the diagonal departure bound. |
| R1-11 | Minor | Script L280–L301, L932–L944, L1012–L1041; Note L401, L718–L749 | Replaced `dist_bounds` with an exact universal interval helper detecting enclosed integers and half-integers on every `lo ≤ hi` (`prec ≥ 1`) with 8 unit checks including `[1/4, 9/8]`; checked both `lower * b**k ≥ 2^prec` and `upper * b**(k-1) < 2^prec` at every `n` in C1 (binary max 12 at `n = 1048`, decimal max 4 at `n = 22, 759, 1199`). |
| R1R-01 | Minor | Script L922–L925; Note L720–L721 | Qualified the `B5` deficient-window summary line to state explicitly "every tested in-prefix window `[t_k+1,(1+lambda)t_k]` ending before the next flip is deficient" (matching the code guard at L901–L906), and updated §9 hashes after dual-mode `-I -B` / `-I -B -O` verification. |
