# Phase 91 Package F independent adversarial review

**Executive verdict: ACCEPT WITH MINOR NOTES.**

- **Reviewed commit:** `aac204b6b3a62eaabc6c1051d8ff2d03c8ff1bc6` (`research/phase-91-arithmetic-transformations`)
- **Target package:** [notes/phase91/Ternary/](../../notes/phase91/Ternary/README.md) (`README.md`, `verify.py`, `cones.py`, `expected.txt`, `cones_expected.txt`, `figure.json`, `.gitattributes`)
- **Finding counts:** **0 Blocker**, **0 Major**, **1 Minor**.
- **Review scope & disclaimer:** This is an independent adversarial cross-model mathematical and computational audit. **Cross-model or agent review is not independent human peer review.** Evidence labels are kept strictly separated below: continuum reductions, sign classifications, the exact star maximum, and uniqueness at $7/8$ are **Paper proof**; the rational covers, vertex checks, and finite Champernowne cross-checks are **Finite certificate**; no claim is **Kernel-verified** (and none is claimed by the package); exact closed forms for $M_*$, $M_{\mathrm{ext}}$, and $q(7/8)$ and uniqueness of either minimizer remain **Open**.

---

## Sub-claim verdict table

| Sub-claim | Verdict | Scope and evidence |
| --- | --- | --- |
| Formula & Continuum | **ACCEPT** | **Paper proof + Finite certificate.** Exact agreement with [GF-564 §2](../../notes/phase65/w1-x-wildcard-opus.md) ($b = 3$, $y = 1 + t \in [1, 3]$) and [GF-647](../../notes/phase90/Extremizers/README.md#base-three-changes-sign); self-contained $O(k^2)$ transfer derivation verified step by step; $F_3(1/2, 1/2) = 3/8$, $F_3(1/2, 1/3) = -1/4$, and genuine base-3 Champernowne cuts ($k = 5, 6, 8, 10$) independently reproduced. |
| Equality Region $[0, 476/3159] \cup \{2\}$ | **ACCEPT** | **Paper proof + Finite certificate.** Verified $V(t) = 3 F_3(t, 2/3) = t - 1/2 + R(t)$ for $t \le 1/2$, the 3-case domination theorem ($V(t) \le 0 \Rightarrow F_3(t, \cdot) \le 0$ for $t \le 1/6$), the 6-term and 3-term integer vertex tables $v_j, w_j$, exact self-similarity $27 G((22+x)/27) = G(x)$, and $c = 476/3159 = (0.011001\overline{211})_3$. Zero counterexamples in adversarial rational scans. |
| Strict Separation on $(476/3159, 2)$ | **ACCEPT** | **Paper proof + Finite certificate.** Verified $q(t) > 0$ globally via $z = 1/9$ ($F_3(t, 1/9) \le -(1 + 4t)/18 < 0$), $p(t) > 0$ on $(c, 1/2]$ via $z = 2/3$, at $1/2$ via $z = 1/2$, and on $(1/2, 2)$ via $z = 1 - 3^{-n}$. Independently tested two-sided behavior and wraps at $0^+, c^\pm, (1/2)^\pm, (7/8)^\pm, 2^-$. |
| $M_*$ | **ACCEPT** | **Paper proof + Finite certificate.** Certified $M_* \in (0.14510, 0.14511)$ (finer enclosure $[0.145102316114, 0.145102655566]$) with all minimizing cuts in $[16322608, 16322658]/3^{16} \subset (0.379, 0.380)$. Confirmed by `verify.py`, `cones.py`, and an independent term-by-term interval arithmetic enclosure at $t_* = 1813620/4782969$. |
| $M_{\mathrm{ext}}$ | **ACCEPT** | **Paper proof + Finite certificate.** Certified $M_{\mathrm{ext}} \in (0.17388, 0.17389)$ (finer enclosure $[0.173881836990, 0.173882243633]$) with all minimizing cuts in $[6485286, 6485532]/3^{16} \subset (0.1506, 476/3159)$, strictly inside the equality region. Confirmed by all three independent evaluators. |
| Exact $U_* = 21/52$ & Uniqueness at $\{0, 2\}$ | **ACCEPT** | **Paper proof + Finite certificate.** Verified $h_t(s) - (1+t)g(s) = \min(t, r) - tr/2 \ge 0$ (strict for $t \in (0, 2)$ and $s > 1/3$), 3-term block maximum $21/54$ on $\frac{1}{27}\mathbb{Z}$ and at $5/13$, exclusion of all-$s_i \le 1/3$ orbits ($z \in \{0, 3^{-n}\}$ giving $\le 1/3 < 21/52$), and global bound $p(t)/(1+t) \le 3/8 < 21/52$. |
| $U_{\mathrm{ext}}$ & Uniqueness at $7/8$ | **ACCEPT** | **Paper proof + Finite certificate.** Certified $U_{\mathrm{ext}} \in (0.49028, 0.49029)$ (finer enclosure $[0.490281236602, 0.490282026176]$), $p(7/8) = 45/128$, global reduction to $|t - 7/8| \le 10^{-6}$, paid-loss elimination of moving $z \in [13/24, 2/3]$, negative localization $w \in [1/3, 3/8]$, and strict loss on both sides ($\delta > 0$ margin $-1/24$, $\delta < 0$ margin $-13/48$) including exact wraps. |
| Code & Replay | **ACCEPT WITH MINOR NOTES** | **Finite certificate.** Both `verify.py` and `cones.py` replay byte-identically in `-I -B` and `-I -B -O` (exit 0, empty stderr, LF SHA-256 exact match). Zero `assert`, zero `float`/`complex`, all 8 `ast.Div` in `verify.py` operate on `Fraction` (0 in `cones.py`). All 4,374 `figure.json` rows and corrupt-certificate rejections verified. See Minor 1. |

---

## Findings

### Blocker

None.

### Major

None.

### Minor

#### Minor 1 — Corrupt-certificate controls in `verify.py` exercise byte-equality against reconstruction rather than a standalone bound parser

In [verify.py](../../notes/phase91/Ternary/verify.py) (lines 257–266), `validate(blob, expected)` compares `blob == expected` against the freshly computed byte serialization `expected = pack(figure())`. Consequently, the three built-in negative controls (dropping row 0, reversing cell order, inverting row-0 bounds to `["1", "0"]`) are all rejected by the same byte-equality check (`ValueError: certificate differs from exact reconstruction`).

- **Assessment:** This is mathematically sound and strictly stronger against tampering than a format-only checker (no generated artifact is trusted, matching both the script docstring and [README.md](../../notes/phase91/Ternary/README.md) lines 196–198). Independent adversarial testing confirmed that six distinct perturbations of `figure.json` (missing first cell, reversed cells, 1-ULP bound perturbation, swapped star/extreme samples, altered `equality` metadata, and altered `right_samples`) are all rejected, and invoking `python -I -B verify.py` on a perturbed copy exits with code `1`.
- **Note:** Because `verify.py` validates by byte equality against fresh reconstruction rather than parsing and auditing `figure.json` invariants independently, any downstream consumer reading `figure.json` directly relies on the reconstruction logic. Our independent audit directly parsed all 4,374 cells of `figure.json` and confirmed schema, contiguous indexing, bound ordering, exact equality on all cells with $(j+1)/2187 \le 476/3159$, and exact full-grid recomputation at five cuts. No code change is required for acceptance.

---

## Independent adversarial verification record

All computational checks below were performed from scratch using standalone Python `fractions.Fraction` scripts that import nothing from `notes/phase91/Ternary/`.

### 1. GF-564 specialization, continuum identification, and genuine base-3 Champernowne cuts

- **Formula equivalence:** Specializing [GF-564 §2](../../notes/phase65/w1-x-wildcard-opus.md) to $b = 3$ with $y = 1 + t \in [1, 3]$ ($t \in [0, 2]$) gives $g(s) = (3s - 1)_+/2 - s$, $G_{1+t}(s) = \min((3s-1)_+, t) - ts = B_t(s)$, $h_{1+t}(s) = g(s) + B_t(s) = h_t(s)$, and $\{(1+t) 3^i\} = \{3^i t\} = u_i$ for all $i \ge 0$ (including $i = 0$ and $t = 1, 2$). The three piecewise branches of $h_t(s)$ on $[0, 1/3]$, $[1/3, (1+t)/3]$, and $[(1+t)/3, 1]$ agree at the breaks and vanish at $0, 1$; vertex evaluation confirms $-1 \le h_t(s) \le 3/16$ (extremal at $(t, s) = (2, 1/3)$ and $(5/4, 3/4)$ respectively), so $-1 \le h_t + K \le 7/16 < 1/2$, justifying the signed tail bound (1): $-3/(2 \cdot 3^k) \le F_3 - F_k \le 3/(4 \cdot 3^k)$.
- **Exact periodic identity test:** An independent periodic geometric-series evaluator confirmed $\Phi_{3, 1+t}(z) = F_3(t, z)$ identically across 100 rational $(t, z)$ pairs (plus 10 partial-sum checks at $t = 1/2048$), reproducing:
  - $F_3(1/2, 1/2) = 3/8$, $F_3(1/2, 1/3) = -1/4$,
  - $F_3(0, 5/13) = -21/52$, $F_3(2, 5/13) = -63/52$,
  - $F_3(7/8, 5/8) = 45/128$, $F_3(476/3159, 2/3) = 0$.
- **Transfer derivation & continuum limit sets:** Independently audited every step of the self-contained $O(k^2)$ transfer in [README.md](../../notes/phase91/Ternary/README.md) (lines 32–59): leading-digit error $\le 1$, exact residue-below-$a$ identity $Ta/Q + Q K(\{T/Q\}, a/Q)$, tent shift error $< 1$, residue-$a$ successor comparison error $\le 2$ (at most one integer in the length-2 open interval $(3As - 2, 3As)$ satisfies $m \equiv a \pmod Q$ for $Q \ge 3$, plus at most one outgoing carry $m = 3A - 1$), rounding error $< 1$, nonsweep tail extension $\le 1$ per width (since $|B_v| \le 2/3 \le 2$), and $N = kL(1+t) - (3L - 1)/2 + f$. Uniform continuity of $F_3$ on $[0, 2] \times [0, 1]$ and realizability of every $t \in [0, 2]$ via $T = \min(\lfloor Lt \rfloor, 2L - 1), f = 0$ yield the exact limit sets $\Psi_*([0, 2]) = [M_*, U_*]$ and $\Psi_{\mathrm{ext}}([0, 2]) = [M_{\mathrm{ext}}, U_{\mathrm{ext}}]$.
- **Genuine base-3 Champernowne checks:** Independent forward generation of $C_3$ through $m = 3^{10} + 4$ reproduced the exact README table at $T = (L - 1)/2$:
  - $k = 5, N = 484$: $H_N(1/2)/L = 8/27$, $H_N(1/3)/L = -58/243$ (errors $4.625, 0.333 < 40$),
  - $k = 8, N = 22960$: $H_N(1/2)/L = 268/729$, $H_N(1/3)/L = -1636/6561$ (errors $13.625, 0.333 < 88$),
  - $k = 10, N = 265716$: $H_N(1/2)/L = 2452/6561$, $H_N(1/3)/L = -4919/19683$ (errors $22.125, 0.333 < 130$).
  Full sorted 24-digit shift discrepancy computations at $k = 5, 6$ across cuts near $t = 0, 476/3159, 0.3795, 1/2, 7/8, 2$ closely tracked $L p(t)$ and $L q(t)$ well within the theoretical error budget.

### 2. Equality region $[0, 476/3159] \cup \{2\}$ and strict separation on $(476/3159, 2)$

- **Global positivity of $q(t)$:** At $z = 3^{-n}$, $s_i = 3^{i-n} \le 1/3$ for $0 \le i < n$ and $s_i = 0$ for $i \ge n$, giving nonsweep sum $-n(1+t)z$ and sweep $\le 3z/2$. Taking $n = 2$ gives $F_3(t, 1/9) \le -(1 + 4t)/18 < 0$, so $q(t) > 0$ on all of $[0, 2]$. Hence $\Psi_{\mathrm{ext}}(t) = \Psi_*(t) \iff p(t) = 0$.
- **Small-cut bound ($t \le 1/2048$):** Concavity of $h_t$ on $[1/3, 1]$ yields $h_t(s) \le -(1/2 - t)(1 - s) \le -(1/2 - t)\|s\| \le -(1/2 - 2t)\|s\|$ on $[1/3, 1]$ and $-(1+t)s \le -(1/2 - 2t)\|s\|$ on $[0, 1/3]$. Both regimes ($\delta \le 1/81$ via 4 weighted norms; $\delta > 1/81$ via $6/2048 + (3/8)3^{-6} < (1/2 - 2/2048)/81$) pass.
- **Exact onset reduction at $z = 2/3$:** For $0 \le t \le 1/2$, $s_0 = 2/3 \ge (1+t)/3$ and $s_i = 0$ ($i \ge 1$), giving $3 F_3(t, 2/3) = t - 1/2 + R(t) = V(t)$ with $W(u) = \min(u, 2 - 2u) = 3 K(u, 2/3)$. For $0 \le t \le 1/6$ ($a = 1/2 - t \ge 1/3$) and $V(t) \le 0$ ($R(t) \le a$), every branch of the domination proof was verified line by line:
  - $z \in [0, 1/9]$: first two costs $\ge 2z > 3z/2 \ge \text{sweep}$ for $z > 0$.
  - $z \in [1/9, 1/3]$: first two costs $\ge z + (1/3 - z)/3$; sweep $\le (\min(z, 1/6) + z/2)(1 - z)$ (since $u_0 = t \le 1/6$ gives $K(u_0, z) \le \min(z, 1/6)(1-z)$ and $i \ge 1$ gives $\frac{1}{2} z(1-z)$); the difference is strictly decreasing on $[1/9, 1/6]$ and strictly increasing on $[1/6, 1/3]$ with exact minimum $1/72 > 0$ at $z = 1/6$.
  - $z \in [1/3, 2/3]$: $z \mapsto K(u, z)/(1 - z)$ is nondecreasing on $[0, 1)$ and equals $W(u)$ at $2/3$, so sweep $\le (1-z) R(t) \le a(1-z) \le -h_t(z)$.
  - $z \in (2/3, 1)$: $K(u, z) - (1-z) W(u) = 0$ for $u \le 2/3$, and $\le \min(z - 2/3, 1 - z)$ for $u > 2/3$; neither $u_0 = t \le 1/6$ nor $u_1 = 3t \le 1/2$ exceeds $2/3$, so excess sum $\le \frac{1}{6} \min(z - 2/3, 1 - z)$, dominated by the second cost $-h_t(3z-2)/3 \ge \frac{1}{3} \min(z - 2/3, 1 - z)$.
- **Exact self-similar root $c = 476/3159$:** Since every wrap and $2/3$-peak of $W(\{3^i t\})$ for $i < N$ lies in $3^{-N} \mathbb{Z}$, the $N$-term truncation of $V$ is affine between consecutive multiples of $3^{-N}$, with tail in $[0, 3^{-N}]$. Independent evaluation confirmed $\max_{0 \le j \le 109} v_j = v_{109} = -13$, $\min_{110 \le j \le 365} v_j = v_{110} = 1$ at $N = 6$, and $\max_{0 \le j \le 22} w_j = w_{22} = -13$, $\min_{23 \le j \le 27} w_j = w_{23} = 1$ at depth $3$ for $G(x) = -13 + 14x + 2R(x)$, yielding the exact functional equation $27 G((22+x)/27) = G(x)$ (also numerically checked at 7 rational $x \in [0, 1]$) and unique root $c = (109 + 22/26)/729 = 476/3159 = (0.011001\overline{211})_3 < 1/6$.
- **Adversarial scans and landmarks:** Independently verified $V(c) = 0$, $V(c - 3^{-m}) < 0 < V(c + 3^{-m})$ for $m = 6, 9, 12, 15, 18$, nonpositivity of $F_3(t, z)$ across $18 \times 106 = 1,908$ rational pairs $(t, z)$ with $t \le c$ (max interior lower bound $-5.99 \times 10^{-12}$ at $(c, 2/3)$), strict positivity of both $p(t)$ and $q(t)$ across 21 cuts spanning $(c, 2)$ including $c + 3^{-12}$ and $2 - 3^{-6}$, and explicit wrap/continuity checks at $0^+$, $1/2 \pm 1/(2 \cdot 3^k)$, and $2 - 3^{-k}$ (via $z = 1 - 3^{-n}$).

### 3. Global extrema and uniqueness proofs

- **Star maximum $U_* = 21/52$ (attained only at $\{0, 2\}$):** Verified $h_t(s) - (1+t)g(s) = \min(t, r) - tr/2 \ge 0$, strict for $t \in (0, 2)$ whenever $s > 1/3$. Independent evaluation of the 3-term block sum $B_3(z) = -\sum_{i=0}^2 3^{-i} g(\{3^i z\})$ over all $j/27$ ($0 \le j \le 27$) confirmed $\max B_3 = 21/54 = 7/18$ (attained at $j \in \{10, 11, 12, 13\}$ and at $5/13$), yielding $21/52$ at $t \in \{0, 2\}$. If every $s_i \le 1/3$, then any digit $1$ must be followed exclusively by $0$'s (else $s_k > 1/3$), forcing $z \in \{0, 3^{-n}\}$ with $-\Gamma_3(z) \le n 3^{-n} \le 1/3 < 21/52$. Meanwhile, $(t - 1/2)(2 - t)/3 < t/4$ follows from $4(t - 7/8)^2 + 15/16 > 0$, giving $p(t)/(1+t) \le 3/8 < 21/52$ everywhere.
- **Third independent enclosure of $M_*, M_{\mathrm{ext}}, U_{\mathrm{ext}}$:** Beyond replaying both `verify.py` (concavity + downward jump bound $E_k = 3k/4 + 3/8$) and `cones.py` (midpoint Lipschitz bound $(7n+3)/(4d)$), an independent term-by-term exact `Fraction` interval-arithmetic branch-and-bound script (which requires neither concavity jump formulas nor Lipschitz constants) confirmed at the three key cuts:
  - $t_* = 1813620/4782969$ (3,691 leaves): $\Psi_*(t_*) \in [0.145102452, 0.145109306] \subset (0.14510, 0.14511)$,
  - $t_{\mathrm{ext}} = 720608/4782969$ (2,935 leaves): $\Psi_{\mathrm{ext}}(t_{\mathrm{ext}}) \in [0.173881528, 0.173889314] \subset (0.17388, 0.17389)$,
  - $t_0 = 7/8$ (401 leaves): $\Psi_{\mathrm{ext}}(7/8) \in [0.490281220, 0.490284190] \subset (0.49028, 0.49029)$,
  and exact periodic evaluation at $t_0 = 7/8, w = 553564/1594323$ gave $q(7/8) \ge 0.5677154190$ and $U_{\mathrm{ext}} \ge 0.4902815568$, matching the `verify.py` depth-16 enclosure $[0.490281236602, 0.490282026176]$.
- **Ruthless audit of uniqueness at $t_0 = 7/8$:**
  - *Exact positive peak:* Verified all 13 vertices of $P_2(z) = h_{7/8}(z) + h_{7/8}(\{3z\})/3$: unique maximum $5/32$ at $z_0 = 5/8$, next largest vertex $1/8$ (gap $1/32$), slopes $9/4$ on $[13/24, 5/8]$ and $-3/4$ on $[5/8, 2/3]$. Sweep pair $K(7/8, z) + K(5/8, z)/3$ also peaks at $z_0 = 5/8$ with value $5/32$, giving $p(7/8) = 45/128$ and $P_2(S^{2m} z) \le P_2(z_0)$ for all $m \ge 1$.
  - *Localization & paid-loss move:* Uniform change $|F(t, \cdot) - F(t_0, \cdot)| \le (8 + 3/2)10^{-6} + 9/(4 \cdot 3^8) < (8 + 3/2)10^{-6} + 3/3^8 < 1/64$ forces every maximizer $z$ into $[13/24, 2/3]$. On $[13/24, 2/3]$, $K(t, z) - K(t, z_0) = (1 - t)(z - z_0)$ and the remaining sweep has Lipschitz constant $1/2$, so $(H_{\mathrm{ns}}(t_0, z) - H_{\mathrm{ns}}(t_0, z_0)) + (S_{\mathrm{sw}}(t, z) - S_{\mathrm{sw}}(t, z_0)) \le 0$ on both sides of $z_0$ (margin $7/4$ on the left, $1/8 - 10^{-6}$ on the right; also checked directly with exact interval splits).
  - *Negative localization:* Independently verified at $D = 3^8 = 6561$ that $\max_{j \le 2187 \text{ or } j \ge 2460} (-F_8(7/8, j/D)) = 896969/1594323$ while $-F_8(7/8, 2278/D) = 21722947/38263752$ (gap $\approx 5.11 \times 10^{-3} > 2 \cdot ((19/2)10^{-6} + 3/(2D)) \approx 4.76 \times 10^{-4}$), localizing every minimizer $w$ into $[1/3, 3/8]$ via concavity of $F_8$.
  - *Two-sided strict decrease of $A(t) - A(t_0) - U \delta$ ($0 < \epsilon = |\delta| \le 10^{-6}$, $r = z_0 - w \in [1/4, 7/24]$, $U < 1/2$):*
    - For $\delta = +\epsilon$: $m \ge 11$ ($3^{10} \cdot 10^{-6} \le 1/8$), $3^{-m} < 8\epsilon$, all $m$ sweep terms lose $r\epsilon$ (including an exact wrap $7/8 + 3^{m-1}\epsilon = 1$ since $J(0) = J(1) = 0$), nonsweep gain $\le (2 - z + w)\epsilon \le (11/6)\epsilon$, tail $\le (3r/8)(8\epsilon) \le (7/8)\epsilon$, giving total $\le (11/6 + 7/8 - 11/4)\epsilon = (-1/24)\epsilon < 0$ (and $-U\delta < 0$).
    - For $\delta = -\epsilon$: $m \ge 12$ ($3^{11} \cdot 10^{-6} \le 1/4$), $3^{-m} < 4\epsilon$, no wraps occur for $i < m$, odd terms stay in $[3/8, 5/8) \subset [w, z_0)$ losing $(1-r)\epsilon$ while even terms stay in $[5/8, 7/8)$ gaining $r\epsilon$; $\ge 6$ pairs lose at least $6(1 - 2r)\epsilon \ge 6(5/12)\epsilon = (5/2)\epsilon$, at most one unpaired even term gains $\le (7/24)\epsilon$, tail $\le (3r/8)(4\epsilon) \le (7/16)\epsilon$. For the nonsweep sum: at $z$, $i = 1$ is nonpositive for $z \in [13/24, 2/3)$ (since $s_1 \ge 5/8 \Rightarrow (3s_1 - 1)_+ \ge 7/8 = t_0 > t$) and vanishes at $z = 2/3$ ($s_1 = 0$); at $w \in [1/3, 3/8]$, $\partial_\tau h_\tau(w) = -w$ (including at the boundary $w = 1/3$, where left and middle branches share $t$-derivative $-1/3$), so total nonsweep gain $\le (z - w + 2/3)\epsilon \le \epsilon$. Adding $-U\delta < \epsilon/2$ yields $(1 + 7/16 + 7/24 - 5/2 + 1/2)\epsilon = (-13/48)\epsilon < 0$.
    - Direct exact rational perturbation tests at 10 offsets $\delta \in \{\pm 10^{-6}, \pm 10^{-7}, \pm 3^{-12}, +1/(8\cdot 3^{10}), \pm 1/(8\cdot 3^{11}), -1/(4\cdot 3^{11})\}$ (including exact wraps) gave normalized slopes $(\Psi_{\mathrm{ext}}(7/8 + \delta) - \Psi_{\mathrm{ext}}(7/8))/|\delta| \in [-2.34, -2.16]$ on the right and $[-1.77, -1.51]$ on the left.

### 4. Code, AST, replay, `figure.json`, and privacy audit

- **Exact replay (Python 3.13.13, LF, empty stderr, exit code 0 in all 4 runs):**
  - `python -I -B verify.py` and `python -I -B -O verify.py`: both 695 bytes, SHA-256 `8984779f14c4fb92aa0ead1e48bb56cae9e844d93b34948f07a3fdf0c3817ab4`, exact byte match with [expected.txt](../../notes/phase91/Ternary/expected.txt).
  - `python -I -B cones.py` and `python -I -B -O cones.py`: both 37 bytes, SHA-256 `7b4f0d23ebc26ae7a1ce9bab3cbfc1fd5be3fa2d26bcf1f6789912ec3899f9da`, exact byte match with [cones_expected.txt](../../notes/phase91/Ternary/cones_expected.txt).
  - All 6 audited files (`README.md`, `verify.py`, `cones.py`, `expected.txt`, `cones_expected.txt`, `figure.json`) use clean LF line endings (`0` CR bytes).
- **AST & exact-arithmetic audit:**
  - `verify.py`: `0` `assert` statements, `0` `float`/`complex` constants or names, `8` `ast.Div` nodes (lines 103, 119, 120, 128, 134, 136, 139, 217) — all 8 audited individually and confirmed to have at least one `Fraction` operand (zero `int / int` float divisions). Exact divisibility of `(h + 2*tent) // r` in `sample()` verified algebraically ($r = 3^i \mid d, s, u, a$).
  - `cones.py`: `0` `assert` statements, `0` `float`/`complex` constants or names, `0` `ast.Div` nodes. Exact divisibility of `scale // (4*d)` verified ($4 \cdot 3^k \mid 4 b \cdot 3^{2n}$). Seed-rounding invariance of `high()` verified.
- **`figure.json` integrity:** Verified 507,908 bytes (LF, SHA-256 `4353330b0db1e68b219cae58e727b8f6f73cecf7e1c859efb1cd7568c3b9d758`), exact metadata (`depth = 7`, `denominator = 2187`, `equality = ["[0,476/3159]", "{2}"]`, `strict = "(476/3159,2)"`), 4,374 contiguous cells $j = 0 \dots 4373$, valid rational strings, bound containment and monotonicity on every row, exact star/extreme coincidence on all cells with $(j+1)/2187 \le 476/3159$, and exact agreement with an independent unpruned 2,188-point grid evaluation at $j \in \{0, 329, 1093, 1914\}$ and at `right_samples` ($t = 2$).
- **Privacy scan:** Zero private/machine-local paths, usernames, worktree paths, or conversation IDs in `notes/phase91/Ternary/`.
