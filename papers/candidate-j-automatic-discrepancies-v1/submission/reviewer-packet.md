# Reviewer packet — Theorems A and B (draft, not sent)

**DRAFT ONLY — NOT SUBMITTED / NOT SENT.**

**Exact statement (Theorem A).** Let `(X, S, mu)` be a uniquely ergodic subshift over `{0, ..., b-1}` whose radix map `pi(omega) = sum_{n>=1} omega_n b^{-n}` is injective on `X` and whose image measure `nu = pi_* mu` has no atoms. Suppose that for some `L0` and every legal word `u` of length `L > L0`, `mu([u]) >= b^{-(L-1)}`. Put `a_w = min pi([w])`, `b_w = max pi([w])` for legal words `w` of length `L0`, and `g(t) = nu([0, t)) - t`. Then `g(a_w) <= g(t) <= g(b_w)` for `t` in `[a_w, b_w]`, and for every `x` in `pi(X)`: `D_inf(x; b) = max_w g(b_w) - min_w g(a_w)`.

**Exact statement (Theorem B).** For digits `0 <= c_0 < c_1 <= b-1` with gap `Delta = c_1 - c_0` and `x = sum_{n>=0} c_{t_n} b^{-(n+1)}` (`t_n` the Thue–Morse sequence): `D_inf(x; b) = max(1 - Delta (1 - Y_b), (Delta/b) Y_b)`, `Y_b = prod_{j>=0} (1 - b^{-2^j})`. Hence `D_inf(tau_b; b) = Y_b`, `D_inf(Y_2; 2) = Y_2`, `D_inf(Y_3; 3) = (2/3) Y_3`, and `D_inf(Y_b; b) = 2 Y_b - 1` for `b >= 4`.

**Evidence label.** Paper proof. Finite certificate for the finite parts (exact enclosures of the extremal cylinders; `independent_check.py`, 160,360 assertions). External input: Mahler 1929 (transcendence). **Not Lean-verified.** Pinned at `20df915da5b16ba7548c9eaa8d7c7234adaefd30`.

**Proof route (shortest complete).** [paper.tex](../paper.tex), Sections 2 and 3.

1. Lemma 2.1: for atomless `nu`, `D(nu) = max g - min g`, invariant under rotation and reflection.
2. Theorem 2.2 (Theorem A): on each depth-`L0` hull the extremum of `g` is at an endpoint, by comparing with the cylinder mass floor (the last depth `m` with `t <= M_m` on the extremal branch, including ties).
3. Lemma 3.1: the Thue–Morse floor `m(L) = 1/(3·2^k)` for `2^{k-1}+1 < L <= 2^k+1`.
4. Lemma 3.2: the six lexicographic extremal rays of `X_TM`: `S(t)`, `S(tbar)`, `t`, `tbar`, `0.t`, `1.tbar`.
5. Theorem 3.3: the two-branch selection of the extremal words (`b_11`, `a_00` in the first branch or `b_01`, `a_10` in the second) and the two contributions `1 - Delta (1 - Y_b)` and `(Delta/b) Y_b`; the translation `Y_b = b/(b-1) - 2b tau_b` identifies the orbit of `Y_b` with a reflected orbit of `2 tau_b` (gap `Delta = 2`).

**Steps on which review is wanted.**

- (a) Theorem A: the endpoint comparison for `t` strictly inside a hull, including ties, and the use of the floor only beyond depth `L0` (ledger C2).
- (b) Lemma 3.1 and Lemma 3.2: the exact desubstitution frequencies and the two extremal branches (ledger C4, C5).
- (c) The non-dyadic-order theorem of Section 6 (commutator identity and power-saving mixing), whose proof was repaired after the audit (ledger C16).
- (d) Whether the principle or the closed forms are already known in other terms, for example through the Thue–Morse spectral measure (priority, gate G3).

**Reproduction.** `python3 -I -B papers/candidate-j-automatic-discrepancies-v1/independent_check.py` recomputes every finite quantity with exact integers and fractions; see [VERIFICATION.md](../VERIFICATION.md).

Cross-model review is not independent human peer review.
