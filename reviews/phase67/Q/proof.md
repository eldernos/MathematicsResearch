# Phase 67 Team Q · Signed Quadratic Remainders, Pell/Fibonacci Double-Scale Neighbors, and Carry Obstructions

## Headline Verdict

For stronger elementary all-index bounds see [Doubling](Doubling.md). The Sidon examples here concern a single finite horizon. The mod-4 test uses the complete formal lift.

**Open** whether any specified digit recurs infinitely often in a specified base $b \ge 3$ of $\sqrt{2}$ (`BC-01`, `OB-02`, `OB-03`) or $\varphi = (1+\sqrt{5})/2$ (`BC-04`), and **Open** whether $G_{\mathrm{long}}(N) = o(N^{3/4})$ holds without Ridout on reflected binary $2 - \sqrt{2}$ or $2 - \varphi$ (`OB-01`). **Permanent benchmark status changes: zero.**

**Candidate D verdict:** **Algebraic descent and double-scale neighbor machinery proved (`Paper proof` + `Finite certificate`); promotion to individual native digit recurrence refuted/blocked by three new exact obstructions.** Cross-model review is internal AI review and is not independent human peer review. Finite checks are finite measurements only.

| Claim | Scope & Constant | Evidence Label | Status / Effect |
|---|---|---|---|
| **Prop. 1** — Candidate D signed remainder bracket, central-third iff, and two-scale convolution | $\sqrt{2}$, $\varphi$, $\sqrt{5}$ (base $3$) | `Paper proof` + `Finite certificate` | Reconstructed; corrected wall $\lvert U_N\rvert \le W(N) + \tfrac{1}{4} + \tfrac{\lvert c\rvert}{2}$ retained |
| **Thm. 2** — Universal mod-$4$ half-index carry law & even-jump ($h_k \in \{-2,0,2\}$) elimination | Every $x^2 + cx - A = 0$ ($\sqrt{2}$, $\varphi$, $\sqrt{5}$) | `Paper proof` + `Finite certificate` | Extends mod-$4$ descent to $\varphi$; all $1 \le m \le 199$ $\varphi$ anchors collapse in $\le 45$ steps ($m=82$ peaks at $44$) |
| **Thm. 3** — Unconditional $\varphi$ logarithmic balanced support, zero-witness mod-$4$ control, and Sidon switch non-collision | $\varphi$ (`BC-04`) and $\sqrt{2}$ (`BC-01`, using `Support.md` $> 1.9862$) | `Paper proof` + `Finite certificate` | Proves $W_*(n;\varphi) \ge \log_2 n - (2+o(1))\log_2\log_2 n$; refutes mod-$4$ cube-root transfer for $\varphi$ and Sidon switch collisions up to $\Theta(\sqrt{N}) \gg N^{1/3}$ |
| **Thm. 4** — Pell & Fibonacci double-scale signed-neighbor confinement, $\pm 1$ suffix carry law, unit-norm coupling, and tail obstruction | $\sqrt{2}$ (Pell), $\varphi$ (Fibonacci), $s \in \{1,2\}$ | `Paper proof` + `Finite certificate` | Proves $B_k - A_k \in \{0, (-1)^k\}$ at $s 3^m \le q_k q_{k+1}$ and single-index norm identity, plus mod-$q_k^2$ collapse and single-trit erasure controls |
| **Thm. 5** — Reflected binary orientation split & $2$-adic transparency of passing gaps | $2 - \sqrt{2}$, $2 - \varphi$ (`OB-01`) | `Paper proof` + `Finite certificate` | Proves $D_p \equiv 1 + \sum_{s=1}^{p-L+2} r_{2p-s}^{(p)} 2^s \pmod{2^{p-L+3}}$ identically on every prefix, blocking all depth-$\le p-L+3$ $2$-adic exclusions |

---

## 1. First-Round Quantifier Ledger and Input Audit

- **Target quantifier (`OB-02`):** Fix $x \in \{\sqrt{2}, \varphi\}$ and $d_* \in \{0, 1, 2\}$ (primarily $d_* = 1$): $\forall N \in \mathbb{N},\ \exists i \ge N,\ d_{i+1}(x; 3) = d_*$, where $d_{i+1}(x; 3) = \lfloor 3^{i+1} x \rfloor - 3\lfloor 3^i x \rfloor$.
- **Closest baseline theorems:** Phase 65 frozen math commit `3d6cdd17fec4052534dc342a7fe4e061d44367da` (receipt `5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd`): `GF-512` (`Kernel-verified` combined nonzero ternary digits $> \sqrt{23/20}\sqrt{N}$), `GF-542` (`Kernel-verified` binary $n^{1/4}/44$ overshoot and `reflected_long_eventually` $G_{\mathrm{long}}(2X) > (2X)^{3/4}/27$ under the reflected contrary envelope), `GF-562` / `BA-303` (`Paper proof` balanced-ternary $\sqrt{2}$ cube-root bound $> 1.975422$ and unit-error $\lvert h_i\rvert \le 1$ avoiding paths).
- **Phase 66 audited inputs:** `Phase66.zip` (`970cdccb57b0037640f78ed8df5292dc5a457160e556ac0908d4660017ce8244`), `SHA256SUMS` (`6f5f7e44eb91b855d81acd4de3f65a96874ca6237b2b43f155bb8b2aa7628a5d`), `Support.md` (`f104f67c7aef160e7bfa931fc37cf74fa7b81689ee45bee3941c51cefc959339`), and `Checks-and-corrections.md` (`010948b2839efbb2c7ec124f99e3b2fd8864380f8670f1b1226e9e13d90d0bfc`).
  - Per `Checks-and-corrections.md`, the unproved half-coefficient in `Q.md` §§1.2–1.3 is rejected; we use only $\lvert U_N\rvert \le W(N) + \tfrac{1}{4} + \tfrac{\lvert c\rvert}{2}$ and cumulative slope $\tfrac{\lvert E(1)\rvert + 2}{2}$.
  - In `verify_q.py`, `Support.md`'s rational enclosure for $\liminf_{n\to\infty} W_*(n; \sqrt{2})/n^{1/3} > 1.9862$ (and $> 0.9931$ per `02`/`20` switch under eventual `1`-omission, `Conditional`) is independently re-certified using global upper majorant $A_{\mathrm{hi}} = (C_{\mathrm{hi}} - 1)a_{\mathrm{hi}}$ on $+A(r^4 - \tfrac{8}{15}r^5)$ and lower-bound derivative slope $C_{\mathrm{lo}} - 2 r^2 A_{\mathrm{hi}} > 0.69$.
- **First unproved implication & refutation tests:** (i) Whether signed remainders $F_i$ or `Support.md` switch counts force carry collisions under `1`-omission (tested via universal mod-$4$ descent and Sidon alternating-switch sets); (ii) whether Pell/Fibonacci unit norms prevent neighbor erasure at double scale $s 3^m \le q_k q_{k+1}$; (iii) fallback to reflected binary passing-gap equations $J_{R-3} = 4^{R-3-p} D_p$.

### Proposition 1 (Candidate D Signed Quadratic Remainder System — `Paper proof` + `Finite certificate`)

Let $x > 1$ be the positive irrational root of $x^2 + c x - A = 0$ for $(c, A) \in \{(0, 2), (-1, 1), (0, 5)\}$ ($x = \sqrt{2}, \varphi, \sqrt{5}$; discriminant $D = c^2 + 4A \in \{8, 5, 20\}$). For $i \ge 0$, set $q_i = 3^i$, $p_i = \lfloor q_i x \rfloor$, $B_i = 2 p_i + c q_i$, and $F_i = A q_i^2 - p_i^2 - c p_i q_i$.
1. **Initial states ($i = 0, q_0 = 1$):** $(p_0, B_0, F_0) = (1, 2, 1)$ for $\sqrt{2}$; $(1, 1, 1)$ for $\varphi$; $(2, 4, 1)$ for $\sqrt{5}$.
2. **Bracket and middle-third equivalence:** On $[0, 1]$, $g_i(s) = (p_i + s)^2 + c q_i(p_i + s) - A q_i^2 = s^2 + B_i s - F_i$ satisfies $g_i'(s) = 2s + B_i > 0$, $g_i(0) = -F_i$, and $g_i(1) = B_i + 1 - F_i$. By irrationality of $q_i x$, $p_i = \lfloor q_i x \rfloor \iff 0 < F_i < B_i + 1$, and $d_{i+1}(x) = 1 \iff \tfrac{1}{3} < q_i x - p_i < \tfrac{2}{3} \iff g_i(\tfrac{1}{3}) < 0 < g_i(\tfrac{2}{3})$, equivalently
   $$1 + 3 B_i < 9 F_i < 4 + 6 B_i.$$
   Neither equality can hold in integers because $9 F_i \equiv 0 \pmod 3$ whereas $1 + 3 B_i \equiv 4 + 6 B_i \equiv 1 \pmod 3$.
3. **Step and two-scale transport:** With $d = d_{i+1} = p_{i+1} - 3 p_i$, $B_{i+1} = 3 B_i + 2 d$, $F_{i+1} = 9 F_i - 3 B_i d - d^2$, and $B_i^2 + 4 F_i = D q_i^2$. Across $j > i$ with $h = 3^{j-i}$ and prefix block $v = p_j - h p_i$, $B_j = h B_i + 2 v$ and $F_j = h^2 F_i - h B_i v - v^2$. $\square$

---

## 2. Universal Mod-4 Half-Index Descent and Even-Jump Dynamics

Write $N_k = \lfloor 3^k x + \tfrac{1}{2} \rfloor$, $w_0 = N_0$, $w_k = N_k - 3 N_{k-1} \in \{-1, 0, 1\}$ ($k \ge 1$), $W_*(n) = \sum_{k=1}^n \lvert w_k\rvert$, $W(n) = \sum_{k=0}^n \lvert w_k\rvert$, $t_k = N_k \bmod 2$ ($t_{-1} = 0$), and $J_k = \sum_{k/2 < i \le k} (t_i - t_{i-1}) t_{k-i}$. Let $(1 - 3z)\sum_{k \ge 0} U_k z^k = A - c X(z) - X(z)^2$ with $X(z) = \sum_{k \ge 0} w_k z^k$.

### Theorem 2 (Universal Mod-4 Descent & Even-Jump Collapse Dichotomy — `Paper proof` + `Finite certificate`)

1. **Universal mod-$4$ identity:** For every integer quadratic $x^2 + c x - A = 0$ and every $k \ge 0$,
   $$U_k \equiv (-1)^k A - c N_k - 2 J_k - (-1)^k t_{\lfloor k/2 \rfloor} \pmod 4.$$
2. **Even-jump elimination for both roots:** On any bracketed mod-$q_k$ outer trial path $(p_k, F_k)_{k \ge m}$ ($0 < F_k < B_k + 1$, $F_k \equiv F_k^* \pmod{q_k}$, $d_{k+1} \in \{0, 2\}$) for $\sqrt{2}$ or $\varphi$, the edge jump $h_k = (F_k - R_k)/q_k$ ($R_k = 9 F_{k-1} - 3 B_{k-1} d_k - d_k^2$) satisfies $\lvert h_k\rvert \le 2$, and the projected carry $\widetilde{U}_k = U_k + K_k$ ($K_k = \sum_{r=m+1}^k 3^{k-r} h_r$) satisfies $\widetilde{U}_k \equiv (-1)^k A - c N_k - 2 J_k - (-1)^k t_{\lfloor k/2 \rfloor} \pmod 4$ for all $k > m$ **if and only if** $h_k = 0$ for all $k > m$ (exact true-orbit propagation).
3. **Exact dynamical explanation of $\varphi$ vs. $\sqrt{2}$ even-jump trees:** Without imposing the mod-$4$ lift, restricting to even jumps $h_k \in \{-2, 0, +2\}$ preserves mod-$2$ parity everywhere, but separates the two roots geometrically:
   - For $\varphi$, the normalized bracket limit $a = \sqrt{5}$ has overlap width $\delta = \sqrt{5} - 2 < \sqrt{5}/9$ ($320 < 324$). The middle third $[\delta/3, 2\delta/3]$ of the branching interval $(0, \delta)$ maps after two deterministic steps onto $[3\delta, 6\delta]$, losing $[a/3, 6\delta]$ ($> 94\%$ of its width) directly into the forbidden middle third $[a/3, 2a/3]$. Exhaustive exact search in `verify_q.py` certifies that **every** genuine outer anchor $1 \le m \le 199$ of $\varphi$ collapses to $0$ even-jump survivors in at most $45$ steps (peaking at $m = 82$, which branches to width $11$ and survives $44$ steps before dying at step $45$, refining Phase 66's $m = 8$ 4-step check).
   - For $\sqrt{2}$, $a = 2\sqrt{2}$ satisfies $9(2\sqrt{2} - 2) > 2\sqrt{2}$, so the branching preimages overlap with interior, generating $696$ surviving even-jump paths at cut $42$ from $m = 9$, all killed immediately by part (2).

*Proof.* (1) In $\mathbb{Z}[[z]]$, $\frac{X(z)}{1 - 3z} = \sum_{k \ge 0} N_k z^k =: N(z)$ holds **identically** without modular division. Thus $U(z) = \frac{A}{1 - 3z} - c N(z) - \frac{X(z)^2}{1 - 3z}$. Writing $N(z) = T(z) + 2 E(z)$ gives $N(z)^2 \equiv T(z)^2 \pmod 4$ and $(1 - 3z)^2 \equiv (1 + z)^2 \pmod 4$; since $(1 - 3z)^{-1} \equiv (1 + z)^{-1} = \sum_{j \ge 0} (-1)^j z^j \pmod 4$, we obtain $\frac{X(z)^2}{1 - 3z} \equiv (1 + z) T(z)^2 \pmod 4$. Pairing off-diagonal products in $(1 - z)T(z)^2$ and adding $2 z T(z)^2$ modulo $4$ gives $[z^k] (1 + z)T(z)^2 \equiv 2 J_k + (-1)^k t_{\lfloor k/2 \rfloor} \pmod 4$, while $[z^k]\frac{A}{1-3z} = 3^k A \equiv (-1)^k A \pmod 4$.
(2) On a trial path, $N_k = p_k + \mathbf{1}_{4 F_k > 2 B_k + 1} = p_k + d_{k+1}/2$ is determined by the trial prefix, so imposing the mod-$4$ congruence on $\widetilde{U}_k = U_k + K_k$ forces $K_k \equiv 0 \pmod 4$ inductively, hence $h_k = K_k - 3 K_{k-1} \equiv 0 \pmod 4$; since $(B_k + 1)/q_k < 3$ forces $\lvert h_k\rvert \le 2$, $h_k = 0$. (3) Follows from the folded map $u \mapsto \min(3u, a - 3u)$ on $(0, a/2)$ and the exact BFS replay in `verify_q.py`. $\square$

---

## 3. Unconditional $\varphi$ Support, Zero-Witness Obstruction, and Switch Non-Collision

### Theorem 3 ($\varphi$ Logarithmic Support & Two Carry Obstructions — `Paper proof` + `Finite certificate`)

1. **Unconditional balanced-ternary lower bound for $\varphi$:** With zero external inputs, every $n \ge 1$ satisfies
   $$n + 1 \le 2^{W_*(n;\varphi)}\left(\frac{(W_*(n;\varphi) + 2)^2}{2} + W_*(n;\varphi) + 3\right), \qquad W_*(n;\varphi) \ge \log_2(n + 1) - 2\log_2 W_*(n;\varphi) - O(1).$$
2. **Zero-witness mod-$4$ obstruction for $\varphi$:** Unlike $\sqrt{2}$ (where $U_k = 0 \implies t_{\lfloor k/2 \rfloor} = 0$ and $J_k$ odd at every cut), for $\varphi$ the system $U_k \equiv 0 \pmod 4$ reduces under $t_k + t_{\lfloor k/2 \rfloor} = 1$ to $2 J_k \equiv (-1)^k t_k + N_k \pmod 4$, which admits **zero-witness solutions** $J_k = 0$ whenever $N_k \equiv 0 \pmod 4$ ($t_k = 0$) or $(-1)^k N_k \equiv -1 \pmod 4$ ($t_k = 1$). An explicit sparse dyadic-octave sequence with $w_0 = 2$ and $w_k \ne 0$ only at powers of two ($W_*(512) = 10$) achieves $U_k \equiv 0 \pmod 2$ on all $509/509$ cuts $4 \le k \le 512$ and $U_k \equiv 0 \pmod 4$ with $J_k = 0$ on $286/509$ cuts (every upper half-octave $[2^{m-1}+2^{m-2}, 2^m)$ for odd $m$ and $[2^{m-1}+2^{m-3}, 2^{m-1}+2^{m-2})$ for even $m$).
3. **Sidon ($B_2$) obstruction to `Support.md` switch collisions:** Suppose ternary `1` is omitted after cut $M$, so late nonzero balanced digits $w_i = (d_{i+1} - d_i)/2 \in \{-1, +1\}$ alternate in sign along switch positions $S = \{s_1 < s_2 < \dots\} \subset (M, \infty)$. Placing $S \cap (M, N]$ on a Sidon ($B_2$) set gives $\lvert S \cap (M, N]\rvert \asymp \sqrt{N} \gg 1.9862 N^{1/3}$ (certified at $N = 4096$ with $\lvert S\rvert = 46 > 31.78 = 1.9862 \cdot 4096^{1/3}$), yet **every** column convolution $\sigma_m = \sum_{i+j=m} w_i w_j$ satisfies $\lvert\sigma_m\rvert \le 2$ (at most one unordered pair per sum) and **every** cumulative sum $\Sigma(n) = \sum_{m \le n} \sigma_m$ cancels pairwise to $\lvert\Sigma(n)\rvert \le W_*(n)$. Hence neither `Support.md`'s $> 0.9931 N^{1/3}$ switch supply nor any sub-$\sqrt{N}$ switch lower bound can force a single-column or cumulative signed-carry collision.

*Proof.* (1) Let $0 = a_0 < a_1 < \dots < a_W \le n$ ($W = W_*(n;\varphi)$) be the indices in $[1, n]$ with $w_i \ne 0$, and $a_{W+1} = n + 1$. Since $N_i = 3 N_{i-1} + w_i \equiv N_{i-1} + w_i \pmod 2$, $t_i$ is constant on each $[a_r, a_{r+1})$. Thus every $k \in [2 a_r, a_{r+1})$ has $\lfloor k/2 \rfloor \in [a_r, a_{r+1})$, forcing $t_k = t_{\lfloor k/2 \rfloor}$ and $U_k \equiv 1 \pmod 2$ ($\lvert U_k\rvert \ge 1$). Summing $3\lvert U_k\rvert \le \lvert U_{k+1}\rvert + \lvert w_{k+1}\rvert + \sum_{i+j=k+1}\lvert w_i w_j\rvert$ over $0 \le k < n$ with $\lvert U_n\rvert \le W(n) + 2$ ($W(n) = W + 2$) gives $\sum_{r=0}^W (a_{r+1} - 2 a_r)_+ \le \sum_{k=0}^{n-1} \lvert U_k\rvert \le \tfrac{1}{2}(W+2)^2 + (W+2) + 1 =: M(W)$. Writing $s_r = (a_{r+1} - 2 a_r)_+$ gives $a_{r+1} \le 2 a_r + s_r$, so induction yields $n + 1 = a_{W+1} \le \sum_{r=0}^W 2^{W-r} s_r \le 2^W M(W)$.
(2) At $k = 2^m$, choosing $w_k = (-1)^{k+1}$ transitions $N \equiv 0 \pmod 4 \to (-1)^k N_k \equiv -1 \pmod 4$, and choosing $w_k = (-1)^k$ transitions back to $N_k \equiv 0 \pmod 4$; on the indicated subbands $J_k = \pm t_{k - 2^{m-1}} = 0$.
(3) In any $B_2$ set, $i + j = m$ has at most one unordered solution $\{i, j\} \subset S$, so $\sigma_m \in \{0, \pm 1, \pm 2\}$. Because $w_{s_r} = (-1)^{r-1}$ alternates, partial sums $\sum_{i \le u} w_i \in \{0, 1\}$, giving $\Sigma(n) = \sum_{i \in S \cap [1, n]} w_i \sum_{j \in S \cap [1, n-i]} w_j$ with $\lvert\Sigma(n)\rvert \le \lvert S \cap [1, n]\rvert = W_*(n)$. $\square$

---

## 4. Pell and Fibonacci Convergents at Double Scale (Candidate A Transfer)

Define the Pell convergents $(p_k, q_k)_{k \ge 0}$ to $\sqrt{2}$ by $(p_0, q_0) = (1, 1)$, $(p_1, q_1) = (3, 2)$, and $V_{k+1} = 2 V_k + V_{k-1}$ ($c = 0, A = 2$), and the Fibonacci convergents to $\varphi$ by $p_k = F_{k+2}$, $q_k = F_{k+1}$ for $k \ge 0$ where $F_0 = 0, F_1 = 1, F_{j+1} = F_j + F_{j-1}$ ($c = -1, A = 1$).

### Theorem 4 (Double-Scale Signed-Neighbor Confinement, Unit-Norm Coupling, and Erasure Obstruction — `Paper proof` + `Finite certificate`)

1. **Exact two-sided error and double-scale confinement:** For both sequences and every $k \ge 0$, $p_k^2 + c p_k q_k - A q_k^2 = (-1)^{k+1}$, $p_{k+1} q_k - p_k q_{k+1} = (-1)^k$, and
   $$\frac{1}{q_k p_{k+1}} < (-1)^k\left(x - \frac{p_k}{q_k}\right) < \frac{1}{q_k q_{k+1}}.$$
   Consequently, for any multiplier $s \in \mathbb{Z}_{\ge 1}$ and any $0 \le m \le m_k := \lfloor \log_3(q_k q_{k+1} / s) \rfloor$, setting $A_k = \lfloor s 3^m p_k / q_k \rfloor$, $R_k = (s 3^m p_k) \bmod q_k$, $B_k = \lfloor s 3^m x \rfloor$, and $\delta_k = s 3^m \lvert x - p_k/q_k\rvert \in (0, 1)$, we have:
   - **$k$ even ($p_k / q_k < x$):** $B_k - A_k \in \{0, +1\}$, with $B_k = A_k + 1 \iff q_k - R_k < q_k \delta_k$.
   - **$k$ odd ($p_k / q_k > x$):** $B_k - A_k \in \{-1, 0\}$, with $B_k = A_k - 1 \iff R_k < q_k \delta_k$.
2. **Exact ternary $\pm 1$ suffix carry law and forbidden languages:** On any fixed-width ternary suffix of length $L = m - N \ge 1$, changing an integer $A \ge 1$ by $+1$ or $-1$ changes its trit-`1` count $C_1$ by at most $1$ ($\lvert C_1(\mathrm{suf}_L(A \pm 1)) - C_1(\mathrm{suf}_L(A))\rvert \le 1$, including full wraparound $2^L \leftrightarrow 0^L$ where $\Delta C_1 = 0$). Under omission of `1` in $s x$ after position $N$, $\mathrm{suf}_L(A_k)$ must belong to $\{0, 2\}^L \cup \{u 1 2^t : u \in \{0, 2\}^{L-1-t},\ 0 \le t < L\}$ for $k$ even, and to $\{0, 2\}^L \cup \{u 1 0^t : u \in \{0, 2\}^{L-1-t},\ 0 \le t < L\}$ for $k$ odd.
3. **Single-index unit-norm coupling and mod-$q_k^2$ collapse:** At $s = 1$, writing $\widetilde{R}_k = 3^m p_k - q_k B_k = R_k - (B_k - A_k)q_k \in (-q_k, q_k)$, the unit norm $A q_k^2 - c p_k q_k - p_k^2 = (-1)^k$ couples $\widetilde{R}_k$ to Candidate D's true remainder $F_m = A 3^{2m} - c B_k 3^m - B_k^2$ at a **single** convergent index $k$:
   $$q_k^2 F_m = (-1)^k 3^{2m} + (2 p_k + c q_k) 3^m \widetilde{R}_k - \widetilde{R}_k^2.$$
   **Obstruction:** Unlike a constraining congruence on $B_k$, reducing this identity modulo $q_k^2$ holds **identically for every integer $B_k$** (since $\widetilde{R}_k \equiv 3^m p_k \pmod{q_k}$ and $p_k^2 + c p_k q_k \equiv (-1)^{k+1} \pmod{q_k^2}$). Replacing the continued-fraction tail after $(p_k, q_k)$ by an irrational $\theta > 1$ preserves $p_0/q_0, \dots, p_k/q_k$, all unit norms through $k$, and the signed double-scale bracket while sweeping an interval of width $\asymp q_k^{-2} \asymp 3^{-m_k}$ meeting the middle-thirds Cantor set. In finite checks (`verify_q.py`), single-trit neighbor erasures occur on genuine Pell ($s = 2$: $k \in \{5, 7, 13\}$) and Fibonacci ($s = 1$: $k = 13$ `221` $\to$ `220`, $k = 14$ `2201` $\to$ `2202`), and at Fibonacci $k = 15$ ($m = 12$) **both** $A_{15}$ and $B_{15}$ have zero `1`s (`2202`) across the entire last third.

*Proof.* (1) For Pell, $x - p_k/q_k = (-1)^k / [q_k(p_k + q_k\sqrt{2})]$ with $q_{k+1} = p_k + q_k < p_k + q_k\sqrt{2} < p_k + 2 q_k = p_{k+1}$. For Fibonacci, $x - p_k/q_k = (-1)^k / [q_k(p_k + \varphi^{-1} q_k)]$ with $q_{k+1} < p_k + \varphi^{-1} q_k < p_k + q_k = q_{k+2} = p_{k+1}$ since $0 < \varphi^{-1} < 1$. Thus $0 < \delta_k < s 3^m / (q_k q_{k+1}) \le 1$, giving the neighbor interval immediately from $s 3^m x = A_k + R_k/q_k + (-1)^k \delta_k$.
(2) In $+1$, a trailing run $2^t$ ($0 \le t \le L$) becomes $0^t$, and if $t < L$ the preceding trit $d \in \{0, 1\}$ becomes $d + 1 \in \{1, 2\}$, changing $C_1$ by $+1$ ($d=0$) or $-1$ ($d=1$); $-1$ is symmetric under $d \mapsto 2 - d$. Erasing all `1`s requires at most one `1`, positioned immediately before $2^t$ (for $+1$) or $0^t$ (for $-1$).
(3) Expand $q_k^2 F_m = A(3^m q_k)^2 - c(3^m p_k - \widetilde{R}_k)(3^m q_k) - (3^m p_k - \widetilde{R}_k)^2 = 3^{2m}(A q_k^2 - c p_k q_k - p_k^2) + (2 p_k + c q_k)3^m \widetilde{R}_k - \widetilde{R}_k^2$. Writing $\widetilde{R}_k = 3^m p_k - q_k B$ shows $(2 p_k + c q_k)3^m \widetilde{R}_k - \widetilde{R}_k^2 \equiv 3^{2m}(p_k^2 + c p_k q_k) \equiv (-1)^{k+1} 3^{2m} \pmod{q_k^2}$ for **any** $B \in \mathbb{Z}$. $\square$

---

## 5. Reflected Binary Orientation Split and 2-Adic Transparency of Passing Gaps

For $z = 2 - \sqrt{2}$ ($(H, C) = (4, 2)$) and $z = 2 - \varphi$ ($(H, C) = (3, 1)$), distinguish the **positive orientation** (ones of $\sqrt{2}, \varphi$, equivalently zeros of $z$, where Ridout-free $\sqrt{N}$ lower bounds and $n^{1/4}/44$ overshoots are `Kernel-verified` in `GF-512` and `GF-542`) from the **reflected orientation** (zeros of $\sqrt{2}, \varphi$, equivalently ones $a_i \in \{0, 1\}$ of $z^2 - H z + C = 0$). Under the contrary envelope $S(n) \le \sqrt{8n/\pi} + K n^{1/10} + D$, `GF-542` forces $G_{\mathrm{long}}(2X) > (2X)^{3/4}/27$, while wall-admissible dyadic spike cycles $\mathcal{C}_h : 2 \to 4 \to \dots \to 2^{h+1} \to 2$ achieve $1/2$ excess retention and pay linear quadratic carry energy within $O(N^{3/5})$ $L^1$ budget (`BA-303`, re-certified in `verify_q.py`).

### Theorem 5 (2-Adic Transparency of Initialized Passing Gaps — `Paper proof` + `Finite certificate`)

Let $(p, R)$ be a maximal gap between consecutive ones $a_p = a_R = 1$ ($a_{p+1} = \dots = a_{R-1} = 0$) of length $L = R - p \ge 4$ with $p \ge L - 3$. Let $P_p = \sum_{i=1}^p a_i 2^{p-i}$, $D_p = 4^p C - H \cdot 2^p P_p + P_p^2$, and $r_s^{(p)} = \sum_{1 \le i, j \le p,\ i+j=s} a_i a_j$.
1. **Exact normalized passing-gap equation:** The gap passes ($T_{R-3} = 0$, contributing $L - 2$ deep cuts) if and only if
   $$D_p = 1 + \sum_{s = 1}^{p - L + 2} r_{2p - s}^{(p)} \, 2^s.$$
2. **Universal $2$-adic transparency up to depth $p - L + 3$:** For **every** binary prefix $(a_1, \dots, a_{p-1}) \in \{0, 1\}^{p-1}$ with $a_p = 1$ (whether or not $T_{R-3} = 0$),
   $$D_p \equiv 1 + \sum_{s = 1}^{p - L + 2} r_{2p - s}^{(p)} \, 2^s \pmod{2^{p - L + 3}}.$$
   Consequently, **no** $2$-adic congruence of fixed depth—nor any modular test of $2$-adic depth $\le p - L + 3$—can detect or exclude $T_{R-3} = 0$; exclusion requires controlling the high-bit remainder $H \cdot 2^p P_p - 4^p C + \sum_{s \ge p-L+3} r_{2p-s}^{(p)} 2^s$ across $\gg N^{1/4}$ gaps simultaneously. (On the literal prefixes $1 \le m \le 512$, `verify_q.py` certifies $T_m = 0$ occurs only at $\{1, 4, 6, 9, 10\}$ for $2 - \sqrt{2}$ and $\{5, 12, 21\}$ for $2 - \varphi$.)

*Proof.* (1) Inside $(p, R)$, $P_{R-3} = 2^{L-3} P_p$ gives $D_{R-3} = 4^{L-3} D_p$, while $J_{R-3} = \sum_{1 \le i, j \le p,\ i+j > p+L-3} a_i a_j 2^{2(p+L-3)-i-j}$. Dividing $J_{R-3} = D_{R-3}$ by $4^{L-3} = 2^{2L-6}$, isolating $(i, j) = (p, p)$ ($2p - i - j = 0$), and setting $s = 2p - i - j \in [1, p - L + 2]$ yields the identity.
(2) Squaring $P_p = \sum_{i=1}^p a_i 2^{p-i}$ gives $P_p^2 = 1 + \sum_{s=1}^{2p-2} r_{2p-s}^{(p)} 2^s$ identically. Subtracting $1 + \sum_{s=1}^{p-L+2} r_{2p-s}^{(p)} 2^s$ leaves $\sum_{s=p-L+3}^{2p-2} r_{2p-s}^{(p)} 2^s \equiv 0 \pmod{2^{p-L+3}}$, while $4^p C - H \cdot 2^p P_p$ is divisible by $2^p$, hence by $2^{p-L+3}$ since $L \ge 3$. $\square$

---

## 6. Checkpoint and Hail Verification Receipt

- **Baseline & input hashes:**
  - Repository baseline: commit `3d6cdd17fec4052534dc342a7fe4e061d44367da`, receipt `5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd` (unmodified).
  - Phase 66 inputs: `Phase66.zip` `970cdccb57b0037640f78ed8df5292dc5a457160e556ac0908d4660017ce8244`, `SHA256SUMS` `6f5f7e44eb91b855d81acd4de3f65a96874ca6237b2b43f155bb8b2aa7628a5d`, `Support.md` `f104f67c7aef160e7bfa931fc37cf74fa7b81689ee45bee3941c51cefc959339`, `Checks-and-corrections.md` `010948b2839efbb2c7ec124f99e3b2fd8864380f8670f1b1226e9e13d90d0bfc`.
- **Hail Linux verification receipt (`Python 3.14.4` on `Linux Hail 7.0.0-43-generic x86_64`):**
  - Replay command: `./verify_q.sh` (runs `python3 -I -B verify_q.py` and `python3 -I -B -O verify_q.py`, exit code `0`, byte-for-byte `cmp -s` match; zero `assert` statements used).
  - `verify_q.py` SHA-256: `0aaa7f78fd7c4d834d871bd3264ef9d42ce1463716420bc2c68fc290c3ad67c8`
  - `verify_q.sh` SHA-256: `21aa4278aec8866ee0c9ec3651d1d7a24391ba436ffe92fdbc1ba9f665700f07`
  - Verified stdout SHA-256: `a50c213314d5eb295a4113902f2de4f26c7f6b589d055518005eb58bb4405f64` (`PHASE67_Q_VERIFY_PASS`).
- **Next ranked mathematical steps:**
  1. *Multi-octave cascade for $\varphi$ (`BC-04`):* Couple the $J_k$-odd complementary subbands across adjacent octaves in Theorem 3(2) (where greedy 2-step repair cascades linearly) to test whether $\varphi$'s unconditional logarithmic bound $W_*(n;\varphi) \ge \log_2 n - O(\log\log n)$ lifts to a power law $n^\gamma$.
  2. *Cross-scale Pell/Fibonacci intersections:* Because a single double-scale convergent $k$ leaves one unit of neighbor freedom and collapses mod $q_k^2$ (Theorem 4(3)), couple overlapping double-scale suffixes of consecutive convergents $(p_k/q_k, p_{k+1}/q_{k+1})$ on the shared band $[N+1, m_k]$ where opposite error signs $(-1)^k$ and $(-1)^{k+1}$ act simultaneously.
  3. *Multi-gap archimedean correlation (`OB-01`):* Bypass Theorem 5's $2$-adic transparency by bounding the archimedean discrepancy between $H \cdot 2^p P_p - 4^p C$ and old-pair tails across $\gg N^{1/4}$ cofinal passing gaps.
