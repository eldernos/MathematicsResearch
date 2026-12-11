# Phase 59 R1-D-QuadNonMonic-Neon — Cross-Provider Skeptical Review

- **Reviewer:** R1-D-QuadNonMonic-Neon (Google Gemini, cross-provider skeptical review)
- **Branch & revision inspected:** `research/phase-59-classical-digit-distribution` at `2a5b64e0506d4ee2f386bba8f797b2d068c5f722` (confirmed diff from baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2` touches only `notes/phase58/CHECKPOINT.md` and `notes/phase58/verification.md`)
- **Audited artifacts:**
  - [notes/phase59/w1-d-quad-nonmonic-sol.md](w1-d-quad-nonmonic-sol.md)
  - [scripts/phase59_w1_d_quad_nonmonic_sol.py](../../scripts/phase59_w1_d_quad_nonmonic_sol.py)
- **Cross-checked against:**
  - [NormalityChecker/Phase58AllRadixQuadratic.lean](../../NormalityChecker/Phase58AllRadixQuadratic.lean)
  - [NormalityChecker/Phase58SaturationEndpoint.lean](../../NormalityChecker/Phase58SaturationEndpoint.lean)
  - [NormalityChecker/Phase57QuadraticFamily.lean](../../NormalityChecker/Phase57QuadraticFamily.lean)
  - [NormalityChecker/ConvergenceDynamics.lean](../../NormalityChecker/ConvergenceDynamics.lean)
  - [NormalityChecker/DigitMassTransfer.lean](../../NormalityChecker/DigitMassTransfer.lean)
  - [NormalityChecker/SimpleNormalityKernel.lean](../../NormalityChecker/SimpleNormalityKernel.lean)
- **Provenance caveat:** This is a cross-provider AI review. It is **not** independent human peer review, and it does not alter any repository evidence label or benchmark status (`BC-01`–`BC-50`).

---

## Verdict

**Accept with minor fixes.**

All mathematical arguments in **D1** (universal multiplication inequality, single-prefix carry absorption for paired roots, localized zero-loss and divisor-$W_b(m)$ transfers, common-cut quantifier order in binary and all radices, honest reporting of both leading and second-order losses, binary and general-radix multiplier minimization) and **D2** (exact signed-carry identities, binary defect reduction to $J_0(N)=o(N^{3/5})$ under the square-root envelope, gap-arithmetic assessment, varying-root control, and fixed-support countermodel for the one-predecessor method) survive independent re-derivation without mathematical error. The exact verifier replays cleanly under both `python -I -B` and `python -I -B -O` with byte-identical stdout, exact SHA-256 matches, and zero AST violations. Two minor documentation/blueprint issues in the note (a stale Mathlib lemma name `Finset.range_succ` in Wave III steps 2 and 4, and three stray single backticks where `§` was intended) plus three minor polish nits are listed below; the verifier script requires no changes.

---

## Classified Findings

### Critical
None.

### Major
None.

### Minor
1. **Stale Mathlib lemma name in Wave III blueprint (`Finset.range_succ` vs. `Finset.range_add_one`).**
   - *Location:* [w1-d-quad-nonmonic-sol.md](w1-d-quad-nonmonic-sol.md#L210) (step 2) and [w1-d-quad-nonmonic-sol.md](w1-d-quad-nonmonic-sol.md#L212) (step 4).
   - *Issue:* Both steps cite `Finset.range_succ` / `range_succ` to expand `Finset.range (n + 1)` inside `digitCount`. In the repository's Lean 4 / Mathlib toolchain, `Finset.range` uses `Finset.range_add_one` (see `NormalityChecker/AggregateGaps.lean:26`, `JointFiveThirteen.lean:124`, `LambertTransitionWindows.lean:48`, and `Phase55ClassicalRecurrence.lean:209`), whereas `range_succ` occurs only for `List.range_succ` and `Finset.sum_range_succ`.
   - *Suggested fix:* Replace `Finset.range_succ` / `range_succ` with `Finset.range_add_one` (or `sum_range_succ` if rewriting via `digitCount_int_eq_sum`).

2. **Corrupted section symbol (`§` rendered as an unmatched single backtick) in three places.**
   - *Location:* [w1-d-quad-nonmonic-sol.md](w1-d-quad-nonmonic-sol.md#L21) (``[Phase 58 note, `4]``), [w1-d-quad-nonmonic-sol.md](w1-d-quad-nonmonic-sol.md#L80) (``Phase 58 `4``), and [w1-d-quad-nonmonic-sol.md](w1-d-quad-nonmonic-sol.md#L169) (``theorem in `9``).
   - *Issue:* Three occurrences of section numbers use an unclosed backtick instead of `§`, which breaks Markdown inline code/link rendering on those lines.
   - *Suggested fix:* Replace `` `4 `` and `` `9 `` with `§4` and `§9`.

### Nits
1. **Slightly drifted line anchors in three repository links:**
   - [w1-d-quad-nonmonic-sol.md](w1-d-quad-nonmonic-sol.md#L27) links `ConvergenceDynamics.lean#L32` (blank line; `wordAt_eq_prefix_sub` is at L37–L39) and `Phase58AllRadixQuadratic.lean#L21` (blank line; `radixCoeff` is at L24–L25).
   - [w1-d-quad-nonmonic-sol.md](w1-d-quad-nonmonic-sol.md#L209) links `DigitMassTransfer.lean#L62` (blank line; Part 1 starts at L63, `nonzeroDigits` at L69).
2. **Blueprint module header opens:** [w1-d-quad-nonmonic-sol.md](w1-d-quad-nonmonic-sol.md#L183) lists `BigOperators Topology` inline with plain `open` rather than `open scoped BigOperators Topology`, and defers `open DigitMassTransfer ConvergenceDynamics` to L273. Including both explicitly in L183 keeps the header specification self-contained for Wave III.
3. **Comment clarity in `synthetic_gap_controls()`:** In [scripts/phase59_w1_d_quad_nonmonic_sol.py](../../scripts/phase59_w1_d_quad_nonmonic_sol.py#L366), `# The deleted integer interval has no square or other occupied position.` refers to the post-deletion support rather than an arithmetic absence of squares in `(d_i - h_i, d_i]`. The note's receipt (L311) already accurately bounds what `synthetic_gap_controls()` checks (the designated endpoint inequalities at `j = 4, 8, 16, 32`).

---

## 1. D1 Skeptical Audit (Fixed-Prefix Carry Absorption & Non-Monic Transfer)

### 1.1 Universal multiplication inequality (1) and Lean alignment
- **Greedy digits & negative integer parts:** Writing $F_n(y) = \lfloor b^n y \rfloor \in \mathbb Z$ and $d_i(y) = F_i(y) - b F_{i-1}(y)$ for $i \ge 1$, the identity $b^i y = b F_{i-1}(y) + b\{b^{i-1}y\}$ gives $d_i(y) = \lfloor b\{b^{i-1}y\}\rfloor \in \{0,\dots,b-1\}$, matching `SimpleNormalityKernel.wordAt b 1 y (i - 1)` and `ConvergenceDynamics.wordAt_eq_prefix_sub` for **all** $y \in \mathbb R$ (including negative integer parts and terminating rationals).
- **Prefix block identity:** Telescoping yields $U_N(y) = F_N(y) - b^N F_0(y) = \sum_{i=1}^N d_i(y) b^{N-i} \in [0, b^N)$, matching `wordAt b N y 0` (including $N = 0$, where $U_0(y) = 0$ and $b^0 = 1$) and giving $A_b(N; y) = w_b(U_N(y))$ identically with `Phase57QuadraticFamily.nonzeroCount`.
- **Carry absorption modulo $b^N$:** For any integer $m \ge 1$ and any $y \in \mathbb R$,
  $$F_N(my) = m b^N F_0(y) + m U_N(y) + C_N, \qquad C_N = \lfloor m \{b^N y\} \rfloor \in \{0, \dots, m - 1\}.$$
  Even when $F_0(y) < 0$ and $F_0(my) \ne m F_0(y)$ (because overflow out of $m U_N(y) + C_N$ shifts $F_0(my)$ by $\lfloor (m U_N(y) + C_N)/b^N \rfloor$), $F_N(my) \equiv U_N(my) \pmod{b^N}$ and $F_N(my) \equiv m U_N(y) + C_N \pmod{b^N}$ in $\mathbb Z$. Since both $U_N(my)$ and $(m U_N(y) + C_N) \bmod b^N$ lie in $[0, b^N)$, they are equal as natural numbers.
- **Weight subadditivity & truncation:** Reduction modulo $b^N$ deletes high digits without creating nonzero digits; subadditivity of $w_b$ (already kernel-verified in `DigitMassTransfer.nonzeroDigits_add_le`) and base-shift invariance $w_b(m d_i b^{N-i}) = w_b(m d_i) \le W_b(m)$ establish
  $$A_b(N; my) \le W_b(m) A_b(N; y) + w_b(C_N) \le W_b(m) A_b(N; y) + L_b(m)$$
  uniformly in all $y \in \mathbb R$, $N \ge 0$, $b \ge 2$, $m \ge 1$. Both universal sharpness constructions (for $L_b(m)$ via $y = I + (j + \xi)/(m b^N)$ and for $W_b(m)$ via increasingly separated copies of a maximizing digit) are sound, and the note properly disclaims optimality on quadratic families.
- **Comparison with carry-window loss:** For $s = \lceil \log_b a \rceil = \text{Nat.clog } b\ a$ and $1 \le d < b$, $ad < b^{s+1}$, giving $W_b(a) \le s + 1$, with strict improvement whenever $W_b(a) < s + 1$ (e.g., $b = 2, a = 11$: $W_2(11) = 3 < 5$, further lowered by $m = 33 = 3 \cdot 11 = 2^5 + 1$ to $w_2(33) = 2$).

### 1.2 Single-prefix choice, common cuts, quantifier order, and honest loss reporting
- **Irrational reflection & trace complementation:** For irrational $z$, $F_n(-z) = -F_n(z) - 1$, so $d_i(-z) = b - 1 - d_i(z)$ and $M_b(N; z) = A_b(N; -z)$ (`nonmaxCount_eq_nonzeroCount_neg`). After scaling by $v = m b^t = a k > 0$, $(vx, vx')$ is an ordered irrational pair with integer trace $ks$ and integer norm $vkp$, giving $A_b(n; vx) = M_b(n; vx')$ at every $n$ (`nonmaxCount_eq_nonzeroCount_conjugate`).
- **Single $t$ covering both roots simultaneously:** Because both $x$ and $-x'$ are irrational, neither fractional digit stream is eventually zero (verified via $U_{t+n} = b^n U_t \implies F_{t+n}/b^{t+n} = F_t/b^t \implies z = F_t/b^t \in \mathbb Q$, valid for negative $z$ too). Hence there exists a single $t \ge t_0$ satisfying $W_b(m)\min(A_b(t; x), A_b(t; -x')) > L_b(m)$, preserving $a \mid m b^t$ and yielding margins $\delta_x, \delta_{-x'} \ge 1$ in (2):
  $$W_b(m) A_b(n+t; x) \ge A_b(n; vx) + \delta_x, \qquad W_b(m) M_b(n+t; x') \ge M_b(n; vx') + \delta_{-x'}.$$
- **Quantifier order & exact threshold absorption:** Fixing $(b, a, x, x', m, t_0)$, then fixing a single $t \ge t_0$, and *then* invoking the monic theorem on $(vx, vx')$ avoids any circularity in onset dependence. For fixed $t$, both $\sqrt{n+t} - \sqrt n \to 0$ and $(n+t)^{1/10} - n^{1/10} \to 0$, so $f(n+t) - f(n) < 1 \le \min(\delta_x, \delta_{-x'})$ holds eventually.
  - Intersecting the eventual shift bound with `monic_allRadix_eventually_23_20` transfers the strict $23/20$ eventual threshold to every sufficiently large common cut $N = n + t$ with divisor $W_b(m)$.
  - Intersecting the eventual shift bound with the **paired** binary projection `.1` of `monic_quadratic_exact_overshoot` (using `wordCount 2 1 z 1 n = nonzeroCount 2 z n` and `wordCount 2 1 z 0 n = nonmaxCount 2 z n` via `wordAt_lt`) transfers the strict binary overshoot
    $$A_2(N; x),\ M_2(N; x') > \frac{\sqrt{8N/\pi} + K_0 N^{1/10}}{w_2(m)}$$
    to unbounded **common** cuts $N = n + t$.
  - For $h < H_b / W_b(m)$, picking $\kappa \in (W_b(m) h, H_b)$ when $h > 0$ (and using eventual positivity when $h \le 0$) plus `nonmaxCount_eq_nonzeroCount_conjugate` gives unbounded common cuts for both roots.
  - For the localized case $a \mid b^{t_0}$, setting $m = 1$ ($W_b(1) = 1$, $L_b(1) = 0$) and increasing $t \ge t_0$ until $\min(A_b(t; x), A_b(t; -x')) \ge 1$ gives exact divisor-$1$ transfer without losing the strict threshold (correctly noting that a minimal divisibility witness with a zero prefix would fail to absorb $f(N) - f(N-t)$).
  - For the 435-leaf paper liminf, dividing (2) by $\sqrt{n+t}$ and using $\sqrt{n}/\sqrt{n+t} \to 1$ transfers $\liminf \ge \sqrt{\beta_2 K_b^+}/W_b(m) > \sqrt{(585561/500000) K_b^+}/W_b(m)$, including when the source liminf is $+\infty$.
- **Honest loss reporting:** Line 19 explicitly states that when $W_b(m) > 1$ **both** the leading coefficient and the $K_0$ second-order coefficient carry the $1/W_b(m)$ loss, and that the full leading coefficient in the binary odd-leading case remains **Open**.

### 1.3 Multiplier optimization
- **Binary characterization & shortest-path reduction:** Checked independently across $a = 1, \dots, 299$. For odd $q = a_\perp > 1$, the existence of a 2-bit multiple is equivalent to $d = \operatorname{ord}_q(2)$ even **and** $2^{d/2} \equiv -1 \pmod q$ (valid for composite $q$ as well, e.g. $q = 15$ where $d = 4$ is even yet $2^2 \not\equiv -1 \pmod{15}$ and the minimum is 4). Realizing a shortest residue path of length $\ell$ as $1 + \sum_{j=1}^\ell 2^{e_j + d j}$ yields strictly increasing positive exponents, exact weight $\ell + 1$, and divisibility by $q$.
- **General-radix finite-state search & divisor-1 characterization:** The carry invariant $0 \le c_j < j$ holds at every digit step because $c_j + je \le (j - 1) + j(b - 1) = jb - 1 < jb$. In `radix_witness_under_cap`, the empty word is uniquely distinguished without an extra boolean because the first digit is forced nonzero, making `counts[0] >= 1` for every nonempty word; an independent BFS with an explicit `started` boolean matches `radix_witness_under_cap` for all $a = 1, \dots, 24$ in base 3. The proof on L97 that $W_b(m) = 1 \iff m = b^r$ (hence divisor $1$ occurs under the coefficient-only criterion iff $a \mid b^t$) was checked across all edge cases ($b = 2, 3, 4$, $e \ge 2$) and is completely rigorous.

### 1.4 Wave III Lean blueprint check against Phase 58 modules
- Checked all definitions (`mulWeight`, `carryWeight`, `prefixValue`, `pairedExceeds`, `radixThreshold`, `binaryThreshold`), the two supplied helper proofs (`nonzeroDigits_mod_pow_le`, `prefixValue_succ`), and all six target theorem signatures (`nonzeroCount_mul_le_weight`, `paidPrefix_pair`, `threshold_shift_lt_one`, `nonmonic_allRadix_eventually_23_20_weight`, `nonmonic_allRadix_frequently_weight`, `nonmonic_binary_exact_overshoot_weight`) against `Phase58AllRadixQuadratic.lean`, `Phase58SaturationEndpoint.lean`, `Phase57QuadraticFamily.lean`, `ConvergenceDynamics.lean`, `DigitMassTransfer.lean`, and `SimpleNormalityKernel.lean`.
- All referenced public declarations exist with matching signatures and visibility (`monic_allRadix_eventually_23_20`, `monic_allRadix_bounds`, `monic_quadratic_exact_overshoot`, `digitCount_scale_pow`, `nonmaxCount_eq_nonzeroCount_conjugate`, `nonmaxCount_eq_nonzeroCount_neg`, `quadratic_vieta`, `wordAt_eq_prefix_sub`, `wordAt_lt`, `nonzeroDigits_*`, `radixK`, `radixK_pos`, `leadingConstant`, `overshootConstant`, `sqrtCountBounds`). Private Phase 58 helpers (`scaled_monic_bounds`, `irrational_of_irreducible_dyadic`) are explicitly flagged as private with self-contained replacement steps.
- `threshold_shift_lt_one (b t : ℕ)` holds even without `hb : 2 ≤ b`, since `Real.sqrt ((23 : ℝ) / 20 * radixK b)` is a fixed nonnegative real for every `b : ℕ`.
- `minMulWeight b a := sInf {w : ℕ | ∃ m : ℕ, 0 < m ∧ a ∣ m ∧ mulWeight b m = w}` equals the $a_\perp$-infimum for `0 < a`, `2 ≤ b` by power-shift invariance of `mulWeight`.
- Only Minor finding #1 (`Finset.range_succ` -> `Finset.range_add_one`) and Nit #2 (`open scoped BigOperators Topology`, plus `DigitMassTransfer`/`ConvergenceDynamics` opens) need adjustment in the prose blueprint.

---

## 2. D2 Skeptical Audit (Opposite Orientation & $o(N^{3/5})$ Zero-Carry Reduction)

### 2.1 Signed carries and binary defect reduction to $J_0(N) = o(N^{3/5})$
- **Equations (3) and (4):** Independently re-derived for $z = 1 - \{x\} \in (0, 1)$ solving $z^2 + Bz + C = 0$ with $B \le -3 < 0$, $C \ge 1 > 0$, $2z + B = -\sqrt{\Delta}$, and Lean's `radixCarry b B (-C)` convention ($T_0 = -C$, $T_i = b T_{i-1} - r_i - B d_i$). Both (3) and (4) are exact for all $m \ge 0$, and were independently cross-checked with exact rational intervals through $N = 512$ for $\sqrt 2$ and $\varphi$.
- **Gap positivity and bound (5):** With $b^g \ge b|B|$, $u_m < b^{m+1-R}$ strictly on $[p, R)$, so $T_m > -1$ (hence $T_m \ge 0$) on $[p, R-g)$, bounding strictly negative cuts through $N$ by $p_{\rm first} + g A_b(N; z) = O_{z,b}(A_b(N; z) + 1)$. Whenever $p \le m < \sigma(R-g)$, the pair at $\sigma(R-g) > m$ contributes at least $b^{m - R + g} > |B| u_m$, forcing $T_m \ge 1$. Thus (5) bounds all nonpositive cuts through $N$ with no off-by-one errors (including $N < p_{\rm first}$ and the terminal gap), and the comparison $p + Q(R - p - g) \le \max(p, \sigma(R - g))$ holds both when $Q > 0$ and when $Q = 0$.
- **Binary defect inequalities (6), (7), (8):** Re-derived line-by-line and checked numerically through $N = 512$ on $\sqrt 2$ and $\varphi$:
  - From $r_{m+1} - 2 = 2 s_m - s_{m+1} - B d_{m+1}$ ($s_m = T_m - 2$, $e_m = (2 - T_m)_+$, $B < 0$), we verified $(2 - r_{m+1})_+ \le 2 e_m + s_{m+1} + e_{m+1} + |B| d_{m+1}$ and $\sum_{m=l}^{u-1} s_{m+1} = P(l,u) - 2(u-l) + 2(T_u - T_l) + B \sum_{m=l}^{u-1} d_{m+1}$. Because $B + |B| = 0$, the digit sums cancel cleanly to yield every coefficient ($3, 4, 4, 2$) of (6).
  - From (3) in binary, $r_{m+h} \le S(m) + h - 1 \le S(m) + h$ implies $-|B| \le T_m \le S(m) + 2$; parity of $T_m = 2 T_{m-1} - r_m - B d_m$ gives $\#\{0 \le m \le N : T_m = 1\} \le 1 + 2 S(N)$, so $\sum_{m=0}^N e_m \le 1 + 2 S(N) + (2 + |B|) J(N)$. Substituting into (6) matches every constant ($3, 16, 14, 4|B|, 6(2+|B|)$) in (7).
  - Applying `Phase57QuadraticFamily.pairMass_le_abel_envelope` with uniform $D = K N^\beta + O(1)$ under the negated envelope $S(n) \le C_* \sqrt n + K n^\beta + O(1)$ ($0 < \beta < 1/2$) gives (8). At $\beta = 1/10$, $J_-(N) = O(N^{1/2}) = o(N^{3/5})$, so $J_0(N) = o(N^{3/5})$ yields both global saturation $\Lambda(0, N) = o(N)$ and a contradiction against `Phase58SaturationEndpoint.strengthened_endpoint`'s constant $M_* = (36\sqrt 3)^{-4/5}/2^{3/5} > 6 C_* K_0$ on unbounded cuts $N = 2X$ (and likewise for $J_0(N) \le \lambda N^{3/5} + o(N^{3/5})$ on those cuts once saturation holds globally, provided $6(2 + |B|)\lambda < M_* - 6 C_* K_0$).

### 2.2 Gap arithmetic and fixed-support countermodel
- **External gap bounds:** The Ridout reduction ($R - p = o(p) \iff v - Q(v) = o(v) \implies J(N) = o(N)$ whenever $A_b(N; z) = o(N)$), the binary odd-norm congruence ($U^2 - 2q^2, U^2 - qU - q^2 \equiv 1 \pmod 8$ for $p \ge 3$ and exact relation to $\sqrt\Delta q u_p + u_p^2$), the Bennett–Bugeaud Theorem 1.2/1.4 assessment (improving Liouville linearly without yielding $O(p^\eta)$ for $\eta < 1$), the Matveev height-product obstruction, and the Bugeaud–Evertse Corollary 5.2 application (valid for unreduced $(F_p(z), b^p)$ with distinct strictly increasing occupied truncations giving distinct rational lines) are all accurately stated and scoped as `External input` / `Open`.
- **Conditional quantitative benchmark:** Assuming $v - Q(v) = O(v^\eta + 1)$ ($0 \le \eta < 1$), concavity across $\le S(N) = O(\sqrt N)$ complete gaps plus $R = O(N)$ for the terminal gap gives $J(N) = O(N^{(1+\eta)/2})$, beating $N^{3/5}$ precisely for $\eta < 1/5$.
- **Fixed-support countermodel (L175):** Independently verified all claims:
  - Baseline $\lfloor (j / C_*)^2 \rfloor$ (discarding $0$) has count $C_* \sqrt N + O(1)$ and gaps $O(\sqrt p)$.
  - For $P_i = 2^{i^2}$, $d_i = \lfloor P_i / i \rfloor$, $h_i = \lfloor d_i / i \rfloor$, stage ordering $P_{i-1} + d_{i-1} < d_i - h_i < d_i < P_i < P_i + d_i$ holds for all $i \ge 4$ (and even $i \ge 3$ for $P_{i-1}+d_{i-1} < d_i - h_i$).
  - Deleting $(P_i, P_i + d_i)$ and $(d_i - h_i, d_i]$ while inserting $P_i, P_i + d_i, d_i - h_i$ removes $O(\sqrt{P_i}/i + 1)$ points at stage $i$ and $O(\sqrt{P_{i-1}} + i) = o(\sqrt N)$ across earlier stages, preserving $S(N) \sim C_* \sqrt N$ at **all** cuts $N$ (including cuts inside holes).
  - Unchanged gaps satisfy $R - p = O(\sqrt p)$, so $(R - p)/p \ge \varepsilon$ forces $p \ll \varepsilon^{-2}$, which contains only $S(O(\varepsilon^{-2})) = O(\varepsilon^{-1})$ occupied points; altered gaps have relative size $O(1/i)$, contributing $O(\varepsilon^{-1})$ more. Thus the support satisfies $R - p = o(p)$ and even the $O(\varepsilon^{-1})$ exception bound.
  - Yet for $h_i \ge g$, $Q(d_i - g) = d_i - h_i$ exactly, so the single-predecessor charge on $[P_i, P_i + d_i)$ is $h_i \asymp P_i / i^2 \asymp N / \log N \gg N^\theta$ at $N = P_i + d_i$ for every fixed $\theta < 1$. This cleanly confirms that single-predecessor spacing alone cannot supply a power-saving bound on $J_0(N)$.

---

## 3. Independent Exact Verifier Replay & AST Audit

### 3.1 Local Replay (Windows Python 3.13.13, non-WSL)
Ran both `python -I -B scripts/phase59_w1_d_quad_nonmonic_sol.py` and `python -I -B -O scripts/phase59_w1_d_quad_nonmonic_sol.py` locally with raw-byte stdout/stderr capture:

| Check | Observed Value | Matches Note Receipt? |
|---|---|---|
| Script length | `18,003` bytes | N/A (exact file on disk) |
| Script SHA-256 | `afc0cd44824b66a41c3b6099ff649e3663aa4f750b7f80f6c8528982f4ff265a` | Yes (L305) |
| `python -I -B` exit code / stderr | `0` / `0` bytes | Yes (L306) |
| `python -I -B -O` exit code / stderr | `0` / `0` bytes | Yes (L306) |
| Byte-identical stdout (`-I -B` vs `-I -B -O`) | `True` (`1,901` bytes each) | Yes (L306) |
| Windows stdout SHA-256 (CRLF) | `76afd7f010f422a20a45b89692518286cb416a8e3eb96cea5780c3aaef9a7937` | Yes (L306) |
| LF-normalized stdout SHA-256 (`1,884` bytes) | `43b81b40ecd0554350dc2a907cef9db180682b9c5f5d792ffacff5e14bcb4c84` | Yes (matches Hail Linux receipt, L307) |

### 3.2 Independent AST & Logic Audit
- An independent `ast.walk(ast.parse(...))` check over [scripts/phase59_w1_d_quad_nonmonic_sol.py](../../scripts/phase59_w1_d_quad_nonmonic_sol.py) returned **zero** findings for `ast.Div`, `ast.Assert`, `float`/`complex` constants, names, or attributes, dynamic execution (`eval`, `exec`, `__import__`, `getattr`, `setattr`, `compile`), float-returning `math` imports, and negative exponents.
- Verified `root_floor` exactness for both signs and negative numerators, Python Euclidean `%` alignment with $U_N(my)$ for negative $F_N(my)$, and `max(t) = 11` in `paired_trials()` (giving `max(n + t) = 74 <= 128`, confirming `stream[t:n+t]` never silently truncates).
- Verified `opposite_trial`'s exact rational tail bracket (`tail_bound = Fraction((base - 1) * count + base, base**extra)` and `linear_bound = Fraction(abs(linear), base**extra)`), confirming it matches the exact bound $\sum_{h \ge 1} (b - 1)^2 (A_b(M) + h) b^{-h} = (b - 1) A_b(M) + b$ from `Phase58AllRadixQuadratic.radixCarry_bounds`.
