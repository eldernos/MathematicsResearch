# Phase 90 A2 independent referee report

**Overall verdict: ACCEPT with one Major textual correction (REVISE on the structural note).** Reviewed commit: `facc7738ab956f9324545c5d0d801b60c503c208` (base before A2: `235f8492e78556060b277e22c2334604bb546d25`). Every computational certificate, every substantive structural theorem, the base-3 sign change, and the kernel-verified Lean 4 enclosure `199/1000 < M ∧ M < 1/3` pass independent adversarial verification. One explicit numerical counterexample in [README.md](../../notes/phase90/Extremizers/README.md) (line 34) states that $A(St, Sz)/2$ vanishes at $(t, z) = (1/2, 1/4)$, whereas it actually equals $1/4 \ne 3/8$.

This is an independent agent audit. Cross-model or agent review is **not** independent human peer review. Evidence scopes are separated below: continuum arguments and orbit obstructions are **Paper proof**; the serialized vertex tree and depth-50 localization are **Finite certificate** combined with paper deductions; `NormalityChecker.Phase90Profile.enclosure` is **Kernel-verified** for the series minimax alone (independent of the GF-639 asymptotic transfer).

| Sub-claim | Verdict | Scope and evidence |
| --- | --- | --- |
| Serialized convex-vertex enclosure (`vertices.py`, `tree.json`, `figure.json`) | **ACCEPT** | **Paper proof + Finite certificate.** Exact $414319681522713/1250000000000000 < M < 16572787260908521/50000000000000000$ (width $2 \times 10^{-17}$, strictly inside A1), independently replayed from scratch. See Minor 1. |
| Structural claims, localization, and denominator lower bounds (`README.md`) | **REVISE** | **Paper proof + Finite certificate.** Coupled recursion, perturbation at $z_0 - 2^{-80}$, depth-50 localization, orbit exclusions, $q_t > 10^8$, $q_z > 10^{10}$, infinite-witness necessity, and nested enclosures all pass. Fix Major 1 ($A(S(1/2), S(1/4))/2 = 1/4$, not $0$). |
| Base-3 sign change (`README.md`, `vertices.py`) | **ACCEPT** | **Paper proof + Finite certificate.** $F_3(1/2, 1/2) = 3/8 > 0$, $F_3(1/2, 1/3) = -1/4 < 0$, 3-term tail $\le 13/216$, extreme minus star $\ge 1/6$ at $t = 1/2$. Matches GF-564 normalization and sign. |
| Lean 4 formal enclosure (`NormalityChecker/Phase90Profile.lean`, `LeanReplay.md`) | **ACCEPT** | **Kernel-verified.** Exact match to GF-639, zero vacuity, zero `sorry`, zero warnings, standard axioms only (`[propext]` for `arithmetic`, `[propext, Classical.choice, Quot.sound]` for the real theorems), independently compiled and `leanchecker -v` replayed on Hail. See Minor 2. |
| Privacy audit (all 8 files at `facc7738`) | **PASS** | Zero private paths, zero local machine paths, zero private seed filenames. |

---

## Findings

### Blocker

None.

### Major 1 — False evaluated value in the diagonal-doubling counterexample

In [README.md](../../notes/phase90/Extremizers/README.md) (line 34):

> "A single continuation $A(St,Sz)/2$ would, for example, vanish at $t=1/2,z=1/4$. The actual continuation there is $3/8$."

At $t = 1/2$ and $z = 1/4$, one has $St = \{2 \cdot \tfrac{1}{2}\} = 0$ and $Sz = \{2 \cdot \tfrac{1}{4}\} = 1/2$. Because $c_0(y) = \|y\|$ and $K(0, z') = 0$, the profile at $t' = 0$ is the Takagi function $A(0, z') = T(z')$. Hence

~~~math
\frac{1}{2} A(St, Sz) = \frac{1}{2} A\!\left(0, \frac{1}{2}\right) = \frac{1}{2} T\!\left(\frac{1}{2}\right) = \frac{1}{4} \neq 0.
~~~

The actual continuation $A(1/2, 1/4) - \bigl(c_{1/2}(1/4) - K(1/2, 1/4)\bigr) = 5/8 - (3/8 - 1/8) = 3/8$ is exact, and $1/4 \ne 3/8$ still refutes a naive diagonal continuation $A(St, Sz)/2$. (If an example where $A(St, Sz)/2$ genuinely vanishes is desired, $(t, z) = (1/4, 1/2)$ gives $A(1/2, 0)/2 = 0$ against the actual continuation $-1/8$.)

**Required fix:** Change "vanish" to "equal $1/4$" (or switch the example to $(t, z) = (1/4, 1/2)$ with actual continuation $-1/8$).

### Minor 1 — Negative-control coverage in `vertices.py`

In [vertices.py](../../notes/phase90/Extremizers/vertices.py) (`controls`, lines 95–109):

1. The `order` (`"max_z min_t"`) and `tail` (`tails[1] = "1"`) negative controls are both rejected solely by the header metadata equality check `data["header"] == header()`, because the tail constants `-1/2` and `2` are hardcoded inside `lower()` and `upper()` rather than parsed from `header["tails"]`.
2. `controls()` catches bare `ValueError` without asserting which check raised it (`"coverage"`, `"metadata"`, `"lower"`, `"upper"`), and none of the five built-in controls exercises an `"upper"` rejection on a false $z$-leaf.

Independent adversarial testing confirmed that `replay()` does reject all five built-in corruptions (`endpoint` $\to$ `coverage`, `drop` $\to$ `coverage`, `order` $\to$ `metadata`, `tail` $\to$ `metadata`, `witness` $\to$ `lower`) as well as nine additional mutations (trailing gap, overlapping leaves, bad $z$-index, out-of-range $t$-index, `float` field, `bool` field rejected by `type(v) is int`, negative depth, over-domain leaf, and weak $z$-leaf $\to$ `upper`).

### Minor 2 — `LeanReplay.md` commit label and shared-file integration

1. [LeanReplay.md](../../notes/phase90/Extremizers/LeanReplay.md) (line 10) refers to `6ddaf2dff7c50c38bd9c5365b4f971c10c441111` as "dispatch". That commit is the Phase 90C repair commit (the worktree base from which A2 was branched), not the Phase 90 dispatch commit.
2. `NormalityChecker/Phase90Profile.lean` is not yet registered in `docs/data/lean-units.toml` or `Audit.lean`. This is expected for an exclusive-path Package A2 commit, as Coordinator G owns shared build metadata and must run `lean_units.py sync` / `check` during integration.

---

## Independent verification details

### 1. Convex-vertex serialized verifier (`vertices.py`, `tree.json`, `figure.json`)

- **Independence and AST audit.** [vertices.py](../../notes/phase90/Extremizers/vertices.py) uses only Python standard-library modules (`copy`, `fractions`, `json`, `pathlib`, `sys`) and never imports or references `notes/phase90/Profile/certify_minimax.py`. AST inspection confirmed zero `assert` statements and zero `float`/`complex` literals or conversions; every `/` operator acts on `Fraction` or `Path`, and `round(w * d)` uses exact `Fraction.__round__`.
- **Algebraic audit of `vertex`, `breaks`, `lower`, `upper`.** For $t = p/q \in [0, 1]$ and $z = a/b \in [0, 1]$, Horner accumulation in `vertex(p, q, a, b, n)` computes $2^n q b A_n(p/q, a/b)$ exactly (including at $p = q$ and $a = b$, and homogeneously when $\gcd(p, q) > 1$). Since $c_t \in [0, 1]$ and $K \in [0, 1/4]$, each term lies in $[-1/4, 1]$, giving exact signed tail bounds $-2^{-n-1} \le A - A_n \le 2^{1-n}$. Both kernels vanish at $0$ and $1$, so $A_k$ is continuous across all wraps. On any closed dyadic cell $[j/2^k, (j+1)/2^k]$:
  - In $z$: for $0 \le i < k$, $(j/2^{k-i}, (j+1)/2^{k-i})$ contains no integer or half-integer; the remaining interior breaks at $y_i = (1+t)/2$ (slope jump $+2$) and $z = u_i$ (slope jump $+1$) are upward, so $z \mapsto A_k(t, z)$ is convex and bounded above by its two endpoints.
  - In $t$: for $0 \le i < k$, $u_i(t) = \{2^i t\}$ is affine on the open cell; both interior break families $t = (2y_i - 1)_+$ (jump $+1$) and $t = (\lfloor j 2^i / 2^k \rfloor + z)/2^i$ (jump $+1$) are upward and exhaustively enumerated by `breaks(j, k, w)` over denominator $2^k b$. Thus $t \mapsto A_k(t, w) - L(1+t) - 2^{-k-1}$ is continuous and piecewise affine between consecutive entries of `breaks`, so positivity at all vertices proves $A(t, w) > L(1+t)$ uniformly on the closed cell.
- **Independent from-scratch replay.** Without importing `vertices.py`, an independent `Fraction` evaluator verified full closed-endpoint coverage of $[0, 1]$ with zero gaps or overlaps for both serialized trees in [tree.json](../../notes/phase90/Extremizers/tree.json):
  - 432 $t$-leaves (max depth 57, witness indices `{0, 1, 3, 4, 5, 7}`): minimum vertex margin $A_k - 2^{-k-1} - L(1+t) \approx 1.0095 \times 10^{-18} > 0$.
  - 502 $z$-leaves at $t_0 = 167809/520192$ (max depth 57, index `-1`): minimum endpoint margin $U(1+t_0) - (A_k + 2^{1-k}) \approx 5.2601 \times 10^{-18} > 0$.
  - Quantifier order is `min_t max_z` ($L < \min_t \max_z H(t, z) \le \max_z H(t_0, z) < U$).
  - Strict enclosure $L = 414319681522713/1250000000000000 < M < 16572787260908521/50000000000000000 = U$ (width $2 \times 10^{-17}$) lies strictly inside A1's interval (`a1_lo < L < U < a1_hi`) and the 15-place target `(0.331455745218170, 0.331455745218171)`.
- **Executable replay (`-I -B`, `-I -B -O`, and `--write`).** Replayed both locally (Windows, Python 3.13) and on Hail (Linux, Python 3.14.4). Both `-I -B` and `-I -B -O` exited `0` with empty stderr and stdout byte-identical to [expected.txt](../../notes/phase90/Extremizers/expected.txt) (854 bytes, LF, SHA-256 `87f64d9e63a4b36889eb0af9b249f177dc8cda03c97d1e5eb4d5c8a5e64bfe97`). Running `vertices.py --write` in an isolated temporary copy (and on Hail) reproduced `expected.txt`, `tree.json` (25,502 bytes, SHA-256 `9548eda28c0e1845757361cc082a62e0a5d48ce7c89df85322f8b7cfb56d4851`), and `figure.json` (42,263 bytes, SHA-256 `d12d8e655c4eceed7b046ea9b46841d5f58e7f1b501848576f18f080ccb067b0`) byte for byte.
- **Figure data (`figure.json`).** Verified exact grid-maximum semantics of `sample(j, depth)` (valid convex pruning, exact on grid vertices), certified cell bounds (`low <= Ψ(t) <= high` via monotone affine ratios between `breaks` and separate convexity for the upper band), contiguous indexing (512 full cells at $d = 512$, 200 inset cells at $d = 2^{18}$), and spot-checked exact values from scratch.

### 2. Structural claims, localization, and denominator lower bounds

- **Coupled doubling transfer recursion.** $C(t, z) = c_t(z) + C(t, Sz)/2$ and $P(t, z) = K(t, z) + P(St, z)/2$ hold identically (verified algebraically and across a rational test grid). See Major 1 regarding the illustrative counterexample value at $(1/2, 1/4)$.
- **Exact periodic value and perturbation at $(t_0, z_0 - 2^{-80})$.** Independently confirmed $H(t_0, z_0) = 3707048869/11184144256$. At $z = z_0 - 2^{-m}$ with $n = m + 48$, the two signed tails contribute at most $2^{-n-1} + 2^{1-n} = 5 / 2^{n+1}$ in absolute value to $A(t_0, z) - A(t_0, z_0) - (A_n(t_0, z) - A_n(t_0, z_0))$. At $m = 80, n = 128$, the certified gain $\Delta A_{128} - 5/2^{129}$ exceeds $11 \cdot 2^{-80} / 1000$ (exact scaled gain $\approx 0.011564 \cdot 2^{-80}$); confirmed also at $m = 160$ ($\ge 849/1000$) and $m = 320$ ($\ge 2589/1000$), refuting maximality of $z_0$ at $t_0$.
- **Depth-50 localization.** Separate convexity of $A_k(t, z) - L(1+t)$ on $I_t \times I_z$ for $k \le 50$ justifies rejecting $z$-cells via the four rectangle corners. An independent depth-50 replay reproduced the exact same 10 surviving $t$-cells in $[363204619577674, 363204619577687] / 2^{50}$ (containing $t_0 \cdot 2^{50} = 363204619577682.6\ldots$) and 14 surviving $z$-cells in $[640229913544984, 640229913545000] / 2^{50}$ (containing $z_0 \cdot 2^{50} = 640229913544996.6\ldots$).
- **Cost-orbit exclusion and general rational endpoint obstruction.** For $t \in (1/7, 1/3)$, the period-3 orbit $(4/7, 1/7, 2/7)$ of $z_0 = 1019/1792$ visits $(1/2, (1+t)/2)$ once (slope $t - 3$) and $(0, 1/2)$ twice (slope $1+t$), giving mean slope $t - 1/3 < 0$ and strictly positive gain $A(t, z_0 + \delta) - A(t, z_0) = \delta(n(t - 1/3) + O_t(1)) > 0$ for small $\delta < 0$. The general nondyadic rational theorem is sound: neither $0$ nor $1/2$ can lie in a nondyadic periodic orbit, so the only possible periodic break collision is the upward jump at $(1+t)/2$, forcing $0 \le m_- \le m_+ \le 0$ and hence $m_- = m_+ = 0$ and $st \in \mathbb{Z}$; interior dyadic endpoints have eventually zero orbits with positive right mean $1+t$.
- **Sweep-orbit exclusion of $t_0$ and denominator bounds.** On $J = [9/16, 57/100]$ (whose interior contains the $z$-hull, with $57/100 < 4/7$), the period-7 tail $(42, 84, 41, 82, 37, 74, 21)/127$ of $t_0 = 167809/520192$ has 4 points strictly below $9/16$ and 3 strictly above $57/100$. This yields $H(t_0 + \delta, z) - H(t_0, z) = \frac{\delta}{1+t_0+\delta}(n(z - 4/7) + O(1)) < 0$ uniformly on $J$ for small $\delta > 0$, while outside $J^\circ$ compactness and localization give $\max_{z \notin J^\circ} H(t_0, z) < L < \Psi(t_0)$, preserved under small perturbations by uniform continuity. Thus $\Psi(t_0 + \delta) < \Psi(t_0)$, excluding $t_0$ globally. Since $\gcd(167809, 520192) = \gcd(1019, 1792) = 1$, reduced-fraction spacing yields
  ~~~math
  q_t \ge \left\lceil \frac{2^{50}}{13 \cdot 520192} \right\rceil = 166{,}491{,}767 > 10^8, \qquad
  q_z \ge \left\lceil \frac{2^{50}}{16 \cdot 1792} \right\rceil = 39{,}268{,}272{,}421 > 10^{10}.
  ~~~
- **No finite active-endpoint list suffices.** Verified every step: equality in $\|x\| + \|2x\|/2 \le 1/2$ holds iff $\{x\} \in [1/4, 3/4]$, forcing aligned bit pairs in $\{01, 10\}$, even residues in $[1/3, 5/12] \cup [7/12, 2/3]$, odd residues in $[1/6, 1/3] \cup [2/3, 5/6]$, uniform separation from all breaks for $0 < t < 1/12$ (since $(1+t)/2 < 13/24 < 7/12$), and pair slope sum $(1+t) + (t-1) = 2t$, giving rightward gain $\delta(nt + O(1)) > 0$.
- **Nested rational enclosures and cost.** Verified $|A_n| \le 2$, $t$-Lipschitz bound $n + 4$ for $H_n$, strict bounds $G_n - (n+5)/2^n < M < G_n + 3/2^n$, termination at width $(n+8)2^{-n}$, and total complexity $O(n 4^n)$ operations on $O(n)$-bit integers ($O(n^3 4^n)$ schoolbook bit operations).

### 3. Base-3 sign change

- Verified directly from [GF-564 §2](../../notes/phase65/w1-x-wildcard-opus.md) with $b = 3$, $y = 1 + t \in [1, 3]$ ($t \in [0, 2]$), $g_3(s) = (3s - 1)_+/2 - s$, $G_{1+t}(s) = \min((3s - 1)_+, t) - ts$, and $\psi_u(z) = \min(u, z) - uz$ (using $\{(1+t)3^i\} = \{3^i t\}$):
  - At $(t, z) = (1/2, 1/2)$: every iterate is fixed at $1/2$, $g_3(1/2) + G_{3/2}(1/2) = -1/4 + 1/4 = 0$, $\psi_{1/2}(1/2) = 1/4$, so $F_3(1/2, 1/2) = \frac{1/4}{1 - 1/3} = 3/8 > 0$.
  - At $(t, z) = (1/2, 1/3)$: $i = 0$ gives $g_3(1/3) + G_{3/2}(1/3) = -1/3 - 1/6 = -1/2$; $i \ge 1$ has $s_i = 0$; every $i \ge 0$ has $u_i = 1/2$ and $\psi_{1/2}(1/3) = 1/6$, so the sweep sums to $\frac{1/6}{1 - 1/3} = 1/4$ and $F_3(1/2, 1/3) = -1/2 + 1/4 = -1/4 < 0$.
  - Tail certificate at $t = 1/2$: $|g_3| \le 1/3$, $|G_{3/2}| \le 1/4 \le 1/2$, $0 \le \psi \le 1/4$, so each unweighted term has absolute value at most $13/12$, and the tail $i \ge 3$ is at most $\frac{13}{12} \cdot \frac{1/27}{2/3} = 13/216$. The 3-term partial sums $13/36$ and $-7/27$ satisfy $13/36 - 13/216 = 65/216 > 0$ and $-7/27 + 13/216 = -43/216 < 0$.
  - With $p = \max_z F_3(1/2, z) \ge 3/8$ and $q = -\min_z F_3(1/2, z) \ge 1/4$, extreme minus star at $t = 1/2$ is $\frac{p+q - \max(p, q)}{3/2} = \frac{\min(p, q)}{3/2} \ge \frac{1/4}{3/2} = 1/6$.
- Finite sanity check on actual base-3 Champernowne shifts at $k = 7, M = 1093, N = 6558$ ($y \approx 1.499314$): $\Delta_N(1/2)/3^6 \approx +0.3580$ and $\Delta_N(1/3)/3^6 \approx -0.2483$, matching both signs and magnitudes of GF-564 directly.

### 4. Independent Hail Lean 4 verification (`NormalityChecker/Phase90Profile.lean`)

- **Semantic audit.** Audited every definition and theorem in [NormalityChecker/Phase90Profile.lean](../../NormalityChecker/Phase90Profile.lean):
  - `c`, `K`, `cost`, `term`, `partialSum`, `A`, `H`, `profile`, `M` match the GF-639 / Dispatch A binary profile identically (since `Int.fract x ∈ [0, 1)` implies `min y (1 - y) = ‖y‖`).
  - Zero vacuity: `Summable (term t z)` is proved inside `remainder` (ruling out `tsum` junk `0`), `Icc (0 : ℝ) 1` is nonempty, `Hbounds` proves `-1 ≤ H t z ≤ 2` (supplying `BddAbove` for `profile` and `BddBelow` for `M`), and `lower_cover` / `upper_cover` preserve exact quantifier order `inf_t sup_z` and strict inequalities via explicit intermediate margins (`199/1000 < 1/5` and `999/3000 < 1/3`).
  - `arithmetic : check 0 0 16 = true := by decide +kernel` uses pure kernel reduction (independently verified to close with 471 leaves, depths 4–14, total measure 1).
- **Independent Hail replay.** In a fresh isolated checkout on Hail cloned from the prepared repository at `93ec81ed9aeebbcb9f2ee967a2321b768f01966c` with Lean `4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Release):
  - LF SHA-256 of `NormalityChecker/Phase90Profile.lean`: `a1a7abba1477bb63c656cdb4faafce2e63fdc2f9fc78f2ece3b218e6a51d6269` (matches [LeanReplay.md](../../notes/phase90/Extremizers/LeanReplay.md)).
  - `lake env lean -DwarningAsError=true NormalityChecker/Phase90Profile.lean`: exit `0`, zero warnings/diagnostics.
  - `lake env lean -DwarningAsError=true -o .lake/build/lib/lean/NormalityChecker/Phase90Profile.olean NormalityChecker/Phase90Profile.lean`: exit `0`, zero warnings.
  - `lake env leanchecker -v NormalityChecker.Phase90Profile`: exit `0` (`replaying NormalityChecker.Phase90Profile`).
  - `#check` confirmed exact types including `enclosure : 199 / 1000 < M ∧ M < 1 / 3`.
  - `#print axioms` confirmed `arithmetic` depends solely on `[propext]`, and `c_bounds`, `K_bounds`, `remainder`, `cell_range`, `lower_cover`, `upper_cover`, `lower`, `upper`, `enclosure` depend solely on `[propext, Classical.choice, Quot.sound]`. Zero `sorryAx`, zero `Lean.ofReduceBool` / `Lean.trustCompiler`.

### 5. Privacy audit

Scanned all 8 files introduced in `facc7738ab956f9324545c5d0d801b60c503c208` (`NormalityChecker/Phase90Profile.lean`, `notes/phase90/Extremizers/{.gitattributes,LeanReplay.md,README.md,expected.txt,figure.json,tree.json,vertices.py}`) for private review folder names, private seed filenames, local home/user paths, and email addresses. Zero hits.
