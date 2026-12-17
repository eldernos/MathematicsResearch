# Phase 68 · Workstream C · Nonlocal Ostrowski/Zeckendorf Actual-Power Structure (C1) and Sign-Sensitive Reflected Binary Estimates (C2)

> Exploratory extensions. The accepted implications in this package use the explicit norm and trit identities only. No classification of all possible infinite transducer invariants or uniform future exclusion is assumed. See [the decision ledger](../Claims.md).

- **Scope:** Independent research report for Brief §§7, 11 covering **C1** (Ostrowski/Zeckendorf actual powers $M_n = 3^n$ for $\varphi$ and $\sqrt{2}$) and **C2** (sign-sensitive reflected binary carry estimates for $2 - \sqrt{2}$ and $2 - \varphi$).
- **Frozen inputs (read-only):** Repository `the pinned project` at `2637db3b8255e4ab45e32ef093d5310ae35d345d` (`GF-473`, `GF-480`, `GF-542`, `GF-562`, `NormalityChecker/Phase63QuadraticOvershoot.lean`, `reviews/phase67/Q/proof.md`) and `Phase66/Support.md` (inside `Phase66.zip`, SHA-256 `970cdccb57b0037640f78ed8df5292dc5a457160e556ac0908d4660017ce8244`). No repository edits, commits, pushes, or Lambert-series inputs are used.
- **Verification artifact:** [`C/expansion.py`](expansion.py) (`34,457` bytes, SHA-256 `311432739cf48a77d92056eeb0bcc0263f0725a93af3d4f55e31bca3dcb8a5df`), replayed on Windows and Hail Linux (`the worker scratch directory`) in both `python3 -I -B` and `python3 -I -B -O` modes with `40,872` exact zero-float, zero-`assert`, zero-`ast.Div` checks and byte-identical stdout SHA-256 `7672b4acd2ba474816a31831d698d9cdcfc3a0917770f4913494a0146e19161f`.
- **Bottom line:** Neither ternary digit-1 recurrence (`OB-02`) nor reflected binary zero-count $n^{1/10}$ / $n^{1/4}$ overshoot (`OB-01` reflected orientation) is resolved; `BC-01` and `BC-04` remain `Open`. We prove **six new results** across both quadratic roots: three exact nonlocal Ostrowski/Zeckendorf theorems (including an exact global bilinear norm identity, new multi-step Cantor-gap forcing prefixes, unconditional low-level return counts and conditional single-cylinder pinning `(1,1)` for $\sqrt{2}$ and `(0,1,0)` for $\varphi$, and a sharp infinite-width $\mathcal{T}_3$ avoiding-continuum obstruction generalizing `BA-232`) and three reflected binary theorems (exact exponent-$1/4$ reconciliation of Lean's `reflected_cut` and short-chain removal threshold, a new exact multi-translate backward-gap passing-gap ceiling explaining the critical $N^{3/4}$ scale, and an explicit zero-short-chain wall-admissible carry obstruction separating carry recurrences from genuine additive convolutions). Cross-model review is not independent human peer review.

---

## 1. Claim Ledger (Brief §11.1)

| ID | Statement summary | Closest prior input | First new step | Evidence | Verdict |
|---|---|---|---|---|---|
| **C1.1** | Exact nonlocal bilinear Ostrowski norm identity ($M^2-MB-B^2$ via Lucas $L_{j-k}$ for $\varphi$; $2M^2-(M+B)^2$ via Pell–Lucas $Q_{j-k}$ for $\sqrt{2}$), avoiding-tail exact equality $B_n = N_n - 3^n$, $J_n = w_{n+1}$, global parity-sign lock, and $3$-adic congruence mod $3^n$ ($\varphi$) vs $9^n$ ($\sqrt{2}$) | `GF-473` (carry $J_n$), `GF-480` (Thm G, norm $m_n$) | Global bilinear pairing of bottom & top Ostrowski digits via $L_{j-k}/Q_{j-k}$; exact $B_n = N_n - 3^n$ lock and mod-$2$ global parity-sign invariant on both roots | `Paper proof` + `Finite certificate` ($n \le 200$) | **Accepted (new)** |
| **C1.2** | Exact Cantor-gap multi-step forcing prefixes (`(1,0)` $d=1$, `(0,0,2,0)` $d=2$, `(0,0,0,2)` $d=3$ for $\sqrt{2}$; `01001`, `000101`, `001000` $d=2$ for $\varphi$), unconditional actual-power low-level return bounds ($>1.9862\,N^{1/3}$ for $\sqrt{2}$; $\log_2 N - O(\log\log N)$ for $\varphi$), and conditional single-cylinder pinning `(1,1)` ($\sqrt{2}$, $\ge (0.9931-o(1))N^{1/3}$) and `(0,1,0)` ($\varphi$) | `GF-473` (`101` 1-step), `GF-562` / Phase 66 `Support.md`, Phase 67 `Q/proof.md` Thm 3 | Exact avoiding phase set $\mathcal{A} = (-\frac{1}{3}\mathcal{C}_3)\cup(\frac{1}{3}\mathcal{C}_3)$ yields $d$-step gap forcing and excludes `002` under omission, pinning positive switches to `(1,1)` / `(0,1,0)` | `Paper proof` + `Finite certificate` (conditional pinning is `Conditional`) | **Accepted (new)** |
| **C1.3** | Exact nonlocal infinite-width $\mathcal{T}_3$ avoiding continuum in bijection with $\mathcal{C}_3 \setminus \mathbb{Q}$ (Hausdorff dim $\log_3 2$) for both $\varphi$ and $\sqrt{2}$, obeying exact global $\times 3$ carry, Thm G, Thm Z, sign-lock, and arbitrary complexity; exact false-lift safeguard ledger | `BA-232` (`GF-473` finite-width window cycles), `GF-480` Thm S | Lifts finite-window barrier to exact **infinite-width nonlocal** $\mathcal{T}_3$ dynamics; isolates finite support at $L_n = \lfloor\log_\beta(\sqrt{\Delta}\,3^n)\rfloor$ as the sole separating Ostrowski invariant | `Paper proof` | **Accepted (new limitation)** |
| **C2.1** | Exact reconciliation of `Phase63QuadraticOvershoot.lean` (`reflected_cut` vs `reflected_long_eventually`): sharp contrary envelope exponent is $1/4$ (not $1/10$); removing all short chains $\le \tau(N)$ for any $\tau(N) \le 2^{-1/4}\cdot 10^{-6}N^{1/4}$ (any $o(N^{1/4})$) still leaves $G_{\rm long}^{(\tau)}(2X) > (2X)^{3/4}/27$; pigeonhole breaks only at $\tau_{\rm crit} = (27\sqrt{8/\pi})^{-1}N^{1/4} \in (0.02320, 0.02322)N^{1/4}$ | `GF-542`, `Phase63QuadraticOvershoot.lean` lines 1630–1810 (`Kernel-verified`) | Re-reads `reflected_cut` hypotheses directly at $q = X^{1/4}$ and proves short-chain removal below $\tau_{\rm crit}$ cannot give $G_{\rm long} = o(N^{3/4})$ | `Paper proof` (from `Kernel-verified` `reflected_cut`) + `Finite certificate` | **Accepted (reconciliation + new)** |
| **C2.2** | Exact multi-translate backward-gap ceiling for every passing gap $(p, R)$ ($L = R - p \ge 3$): $k(p,R) \le (L-3) - \max(\bigcup_{p' \in E_z^{\le p}} (E_z - (p-p')) \cap [1,L-3]) + 1 \le g_z(L-3)$; unconditional $\ell_1(t)/\sqrt{t} < (\pi/8)^{1/4}/27 \approx 0.02932$ overshoot dichotomy; exact scale diagnosis of $N^{3/4}$ | `GF-542` (Phase 64 §4 $q \ge p+e$), `GF-562` | Uses all $j \in E_z \cap [1, L-3]$ and all prior translates $p' \in E_z \cap [1, p]$ inside `deep_iff_pass`; identifies exact $N^{1/2}\cdot N^{1/4} = N^{3/4}$ barrier | `Paper proof` + `Finite certificate` ($N \le 1024$) | **Accepted (new)** |
| **C2.3** | Orientation non-positivity separation (literal $2-\sqrt{2}$ and $2-\varphi$ each have $6$ negative cuts and zero cuts in $[0,1024]$) and explicit zero-short-chain wall-admissible reflected carry model ($G_{\rm long} = G > (2X)^{3/4}/26$, strict walls, $P - 2N = O(\sqrt{X})$, $E \ge (87/500)X$, zero short chains) | `GF-562` (`W2-Ex-QH` §2 spike cycles, `BA-303`), Phase 67 `Q/proof.md` Thm 5 | Eliminates short chains completely ($G_{\rm long} = G$) while simultaneously satisfying strict walls, $O(\sqrt{X})$ pair-mass balance, and Thm D energy via alternating $T=0$ passing blocks and $T=4$ clean plateaus | `Paper proof` + `Finite certificate` | **Accepted (new limitation)** |

*Supplied starting material (Brief §§7, 11; not counted as Phase 68 discoveries):* `GF-473`, `GF-480`, `GF-542`, `GF-562`, Phase 66 `Support.md`, Phase 67 `Q/proof.md`, and `Phase63QuadraticOvershoot.lean` (`reflected_cut`, `reflected_long_eventually`, `deep_iff_pass`).

---

## 2. Part I (C1) · Nonlocal Ostrowski/Zeckendorf Structure of Actual Powers $3^n$

### 2.1 Setup and exact coordinates for both quadratic roots

1. **Golden ratio $\varphi = (1+\sqrt{5})/2$, $\lambda = \varphi - 1 = \varphi^{-1}$.** Let $F_1 = 1, F_2 = 1, F_{k+1} = F_k + F_{k-1}$ and $L_0 = 2, L_1 = 1, L_{d+1} = L_d + L_{d-1}$ ($L_d = \varphi^d + (-\lambda)^d$). Every integer $M \ge 1$ has a unique finite Zeckendorf expansion $M = \sum_{k=1}^{L} c_k(M) F_{k+1}$ with $c_k \in \{0,1\}$, $c_k c_{k+1} = 0$, $c_L = 1$. Set $B_\varphi(M) = \sum_{k=1}^{L} c_k(M) F_k$ and
   $$\Phi_\varphi(M) := M\lambda - B_\varphi(M) = \sum_{k=1}^{L} c_k(M)(-1)^k \lambda^{k+1} \in (-\lambda, \lambda^2), \qquad k_\varphi(M) := \min\{k \ge 1 : c_k(M) = 1\}.$$
2. **Square root of two $\sqrt{2}$, $\delta = 1+\sqrt{2}$, $\mu = \delta^{-1} = \sqrt{2}-1$.** Let $P_0 = 0, P_1 = 1, P_{k+1} = 2 P_k + P_{k-1}$ and $Q_0 = 2, Q_1 = 2, Q_{d+1} = 2 Q_d + Q_{d-1}$ ($Q_d = \delta^d + (-\mu)^d = 2 H_d$, always even for $d \ge 1$). Every integer $M \ge 1$ has a unique finite Pell–Ostrowski expansion $M = \sum_{k=0}^{L} c_k(M) P_{k+1}$ with $c_0 \in \{0,1\}$, $c_k \in \{0,1,2\}$ ($k \ge 1$), and $c_k = 2 \implies c_{k-1} = 0$. Set $B_{\sqrt{2}}(M) = \sum_{k=0}^{L} c_k(M) P_k$ and
   $$\Phi_{\sqrt{2}}(M) := M\mu - B_{\sqrt{2}}(M) = \sum_{k=0}^{L} c_k(M)(-1)^k \mu^{k+1} \in (-\mu, 1-\mu), \qquad k_{\sqrt{2}}(M) := \min\{k \ge 0 : c_k(M) > 0\}.$$

For irrational $x \in \{\varphi, \sqrt{2}\}$ with fractional part $\alpha = x - 1 \in \{\lambda, \mu\}$, the ordinary ternary digit $d_{n+1}(x) = \lfloor 3\{3^n \alpha\}\rfloor$ equals $1$ if and only if $\|3^n \alpha\| > 1/3$, which inside $(-\alpha, 1-\alpha)$ is **exactly**
$$d_{n+1}(x) = 1 \iff |\Phi_x(3^n)| > \frac{1}{3},$$
because for $\varphi$ we have $\lambda^2 \approx 0.38197 < 2/3$ and $1 - \lambda = \lambda^2 > 1/3$, while for $\sqrt{2}$ we have $\mu \approx 0.41421 > 1/3$ and $1 - \mu = 2 - \sqrt{2} \approx 0.58579 < 2/3$.

---

### 2.2 Theorem C1.1 (Exact Nonlocal Bilinear Norm, Avoiding-Tail Equivalence, and Global Parity-Sign Lock)

**Theorem C1.1 (`Paper proof`; exact `Finite certificate` in `expansion.py` for all $0 \le n \le 200$, bilinear sums checked explicitly for $0 \le n \le 60$).**

1. **Exact nonlocal bilinear norm identity.** For every integer $M \ge 1$:
   $$M^2 - M B_\varphi(M) - B_\varphi(M)^2 = \sum_{k=1}^{L} (-1)^k c_k(M)^2 + \sum_{1 \le k < j \le L} (-1)^k c_k(M) c_j(M)\, L_{j-k}, \tag{C1.1a}$$
   $$2M^2 - \big(M + B_{\sqrt{2}}(M)\big)^2 = \sum_{k=0}^{L} (-1)^k c_k(M)^2 + \sum_{0 \le k < j \le L} (-1)^k c_k(M) c_j(M)\, Q_{j-k}. \tag{C1.1b}$$
2. **Exact sign and floor parity.** For every $M \ge 1$ and $x \in \{\varphi, \sqrt{2}\}$, $\Phi_x(M) < 0 \iff k_x(M)$ is odd, and $\lfloor M\alpha \rfloor = B_x(M) - (k_x(M) \bmod 2)$. In particular, for every $n \ge 0$, writing $N_r(M) = \#\{k \equiv r \pmod 3 : c_k(M) = 1\}$ for Zeckendorf:
   $$\lfloor 3^n \lambda \rfloor \equiv N_1(3^n) + N_2(3^n) + (k_\varphi(3^n) \bmod 2) \pmod 2, \qquad N_0(3^n) + N_1(3^n) \equiv 1 \pmod 2,$$
   $$\lfloor 3^n \mu \rfloor \equiv \sum_{k \text{ odd}} c_k(3^n) + (k_{\sqrt{2}}(3^n) \bmod 2) \pmod 2, \qquad \sum_{k \text{ even}} c_k(3^n) \equiv 1 \pmod 2.$$
3. **Exact Ostrowski-to-balanced-ternary lock on avoiding positions.** Put $N_n^{(x)} := \lfloor 3^n x + 1/2 \rfloor$ and $w_{n+1}(x) := N_{n+1}^{(x)} - 3 N_n^{(x)}$. At every $n \ge 0$ with $d_{n+1}(x) \neq 1$, we have $|\Phi_x(3^n)| < 1/3 < 1/2$, hence:
   - $N_n^{(x)} = 3^n + B_x(3^n)$ (zero rounding offset), $r_n(x) := 3^n x - N_n^{(x)} = \Phi_x(3^n)$, and the Ostrowski boundary carry $J_n = B_x(3^{n+1}) - 3 B_x(3^n)$ equals $w_{n+1}(x) \in \{-1, 0, +1\}$.
   - The Brief §7 quadratic norm $F_n^{(\varphi)} := (N_n^{(\varphi)})^2 - 3^n N_n^{(\varphi)} - 9^n$ equals the negation of (C1.1a) at $M = 3^n$, satisfies $F_n^{(\varphi)} \equiv (N_n^{(\varphi)})^2 \pmod{3^n}$ ($n \ge 1$) and $F_{n+1}^{(\varphi)} = 9 F_n^{(\varphi)} + 3 w_{n+1}(2 N_n^{(\varphi)} - 3^n) + w_{n+1}^2$.
   - For $\sqrt{2}$, $F_n^{(\sqrt{2})} := (N_n^{(\sqrt{2})})^2 - 2\cdot 9^n$ equals the negation of (C1.1b) at $M = 3^n$, satisfies the strictly stronger $3$-adic congruence $F_n^{(\sqrt{2})} \equiv (N_n^{(\sqrt{2})})^2 \pmod{9^n}$ ($n \ge 1$) and $F_{n+1}^{(\sqrt{2})} = 9 F_n^{(\sqrt{2})} + 6 w_{n+1} N_n^{(\sqrt{2})} + w_{n+1}^2$.
   - Under eventual omission ($d_{n+1}(x) \neq 1$ for all $n \ge N_0$), $\lfloor 3^n \alpha \rfloor \bmod 2$ is constant by S1, locking the global parity-sign sums of (2) to a constant $\varepsilon_x \in \{0, 1\}$ for all $n \ge N_0$.

*Proof.*
(1) For $\varphi$, the Galois conjugate of $(-1)^k \lambda^{k+1}$ in $\mathbb{Q}(\sqrt{5})$ is $(-1)^k (-\varphi)^{k+1} = -\varphi^{k+1}$. Hence
$$-\overline{\Phi_\varphi(M)} = \sum_{j=1}^{L} c_j(M)\varphi^{j+1} = M\varphi + B_\varphi(M).$$
Multiplying $\Phi_\varphi(M) = M\lambda - B_\varphi(M)$ by $-\overline{\Phi_\varphi(M)} = M\varphi + B_\varphi(M)$ uses $\lambda\varphi = 1$ and $\varphi - \lambda = 1$ to give $M^2 - M B_\varphi(M) - B_\varphi(M)^2$. On the other hand, expanding $\sum_{k,j} c_k c_j (-1)^k \lambda^{k+1}\varphi^{j+1}$ with $\lambda\varphi = 1$ yields $\sum_k (-1)^k c_k^2$ on the diagonal $k = j$, and pairs $(k, j)$ with $(j, k)$ ($k < j$) as
$$(-1)^k \varphi^{j-k} + (-1)^j \lambda^{j-k} = (-1)^k\big(\varphi^{j-k} + (-1)^{j-k}\lambda^{j-k}\big) = (-1)^k L_{j-k}.$$
For $\sqrt{2}$, $\overline{\mu} = -\delta$, so $-\overline{\Phi_{\sqrt{2}}(M)} = \sum_{j=0}^{L} c_j \delta^{j+1} = M\delta + B_{\sqrt{2}}(M)$. Using $\mu\delta = 1$ and $\delta - \mu = 2$, the product $(M\mu - B)(M\delta + B) = M^2 - 2 M B - B^2 = 2 M^2 - (M + B)^2$, and pairing $(k, j)$ with $(j, k)$ yields $(-1)^k(\delta^{j-k} + (-\mu)^{j-k}) = (-1)^k Q_{j-k}$.

(2) Because $c_k c_{k+1} = 0$ (Zeckendorf), the opposite-sign tail after $k = k_\varphi(M)$ has magnitude strictly less than $\sum_{r \ge 1} \lambda^{k+1+2r} = \lambda^{k+2} < \lambda^{k+1}$; for Pell–Ostrowski, $c_m = 2 \implies c_{m-1} = 0$, so the opposite-sign tail after $k = k_{\sqrt{2}}(M)$ has magnitude strictly less than $\sum_{r \ge 0} 2\mu^{k+2+2r} = \mu^{k+1}$ (strict because the expansion is finite). Thus $\mathrm{sgn}(\Phi_x(M)) = (-1)^{k_x(M)}$. Since $\Phi_x(M) \in (-1, 1)$ and $M\alpha = B_x(M) + \Phi_x(M)$, we get $\lfloor M\alpha \rfloor = B_x(M) - \mathbf{1}[\Phi_x(M) < 0] = B_x(M) - (k_x(M) \bmod 2)$. The mod-$2$ congruences follow from $F_k \equiv 0 \pmod 2 \iff 3 \mid k$ and $P_k \equiv k \pmod 2$, together with $3^n \equiv 1 \pmod 2$.

(3) If $d_{n+1}(x) \neq 1$, then $|\Phi_x(3^n)| < 1/3 < 1/2$, so $3^n \alpha - B_x(3^n) = \Phi_x(3^n) \in (-1/2, 1/2)$, forcing $\lfloor 3^n \alpha + 1/2 \rfloor = B_x(3^n)$ and $N_n^{(x)} = 3^n + B_x(3^n)$. Direct algebraic substitution of $N_{n+1}^{(x)} = 3 N_n^{(x)} + w_{n+1}$ gives both exact evolutions of $F_n^{(x)}$ and their congruences mod $3^n$ and $9^n$. Constant parity of $\lfloor 3^n \alpha \rfloor$ for $n \ge N_0$ follows immediately from $d_{n+1}(x) = \lfloor 3^{n+1}\alpha \rfloor - 3\lfloor 3^n \alpha \rfloor \equiv \lfloor 3^{n+1}\alpha \rfloor - \lfloor 3^n \alpha \rfloor \pmod 2$. $\square$

---

### 2.3 Theorem C1.2 (Cantor-Gap Multi-Step Forcing Prefixes, Actual-Power Return Bounds, and Single-Cylinder Pinning)

Let $\mathcal{C}_3 = \{\sum_{j \ge 1} d_j 3^{-j} : d_j \in \{0, 2\}\}$ be the middle-third Cantor set. If $d_{j+1}(x) \neq 1$ for all $j \ge n$, then $\{3^n \alpha\} \in \mathcal{C}_3$, so the signed phase $\Phi_x(3^n) \in (-\alpha, 1-\alpha)$ must lie in the exact **avoiding Cantor set**
$$\mathcal{A} := \left(-\frac{1}{3}\mathcal{C}_3\right) \cup \left(\frac{1}{3}\mathcal{C}_3\right) \subset \left[-\frac{1}{3}, -\frac{2}{9}\right] \cup \left[-\frac{1}{9}, \frac{1}{9}\right] \cup \left[\frac{2}{9}, \frac{1}{3}\right].$$
In particular, any Ostrowski prefix whose exact phase interval $[\Phi_{\min}, \Phi_{\max}]$ lies strictly inside an open gap of $\mathcal{A}$ at depth $d \ge 1$ deterministically forces $d_{n+d}(x) = 1$ at step $n + d$.

**Theorem C1.2 (`Paper proof` + `Finite certificate`; items (3)–(4) use Phase 66 `Support.md` / `GF-562` and Phase 67 `Q/proof.md` Thm 3 as cited `Paper proof` inputs; item (4) is `Conditional` on eventual trit-1 omission).**

1. **New exact multi-step forcing prefixes for $\sqrt{2}$ (Pell–Ostrowski, $c_0 c_1 \dots$):**
   - *1-step forcing (length 2):* `(1, 0)` has $\Phi_{\sqrt{2}} \in (6 - 4\sqrt{2}, 2 - \sqrt{2}) \subset (1/3, 2/3)$ (exact check: $(17/3)^2 = 289/9 > 32 = (4\sqrt{2})^2$), forcing $d_{n+1}(\sqrt{2}) = 1$. Together with length-4/5 prefixes `(0,2,0,1)`, `(0,2,0,2)`, `(0,2,0,0,0)` these are all 4 minimal 1-step forcing prefixes of length $\le 5$.
   - *2-step forcing (length 4):* `(0, 0, 2, 0)` has $\Phi_{\sqrt{2}} \in (27 - 19\sqrt{2}, 3 - 2\sqrt{2}) \subset (1/9, 2/9)$, forcing $d_{n+2}(\sqrt{2}) = 1$ (note that `(0, 0, 2)` itself does *not* force at step 2 because $c_3 = 1$ allows $\Phi_{\sqrt{2}}$ down to $10 - 7\sqrt{2} \approx 0.1005 < 1/9$). Through length 5, `expansion.py` certifies 7 minimal 2-step forcing prefixes (`0020`, `0100`, `0101`, `0111`, `1102`, `00211`, plus one more).
   - *3-step forcing (length 4):* `(0, 0, 0, 2)` has $\Phi_{\sqrt{2}} \in (7 - 5\sqrt{2}, 24 - 17\sqrt{2}) \subset (-2/27, -1/27)$, forcing $d_{n+3}(\sqrt{2}) = 1$ (5 minimal 3-step prefixes through length 5: `0002`, `00111`, `02100`, `11002`, `11110`).
2. **New exact multi-step forcing prefixes for $\varphi$ (Zeckendorf, $c_1 c_2 \dots$):**
   - Alongside the 4 known 1-step prefixes (`101`, `10001`, `010101`, `100000`, `GF-473`/`GF-480`), `expansion.py` certifies **3 new minimal 2-step forcing prefixes** through length 6: **`01001`**, **`000101`**, and **`001000`** (whose exact phase intervals lie strictly inside $(1/9, 2/9)$ or $(-2/9, -1/9)$, forcing $d_{n+2}(\varphi) = 1$).
3. **Unconditional actual-power low-level return bounds:**
   - For $\sqrt{2}$: every $n \ge 0$ with $w_{n+1}(\sqrt{2}) \neq 0$ has $|\Phi_{\sqrt{2}}(3^n)| > 1/6$, which forces either $k_{\sqrt{2}}(3^n) \in \{0, 1\}$ or $(c_0, c_1, c_2, c_3, c_4)(3^n) = (0, 0, 2, 0, 2)$ (since $k \ge 3 \implies |\Phi| < \mu^3 < 1/6$, $c_2 = 1$ gives $|\Phi| < \sqrt{2}\mu^3 < 1/6$, and $c_2 = 2, c_4 \le 1$ gives $|\Phi| < 2\mu^3 + \sqrt{2}\mu^5 < 1/6$). Combining with Phase 66 `Support.md` (resp. `GF-562`):
     $$\liminf_{N\to\infty} \frac{\#\{0 \le n < N : k_{\sqrt{2}}(3^n) \in \{0, 1\} \text{ or } (c_0,\dots,c_4)(3^n) = (0,0,2,0,2)\}}{N^{1/3}} > 1.9862 \quad (> 1.975422 \text{ via GF-562}).$$
   - For $\varphi$: every $n \ge 0$ with $w_{n+1}(\varphi) \neq 0$ has $|\Phi_\varphi(3^n)| > 1/6 > \lambda^4$, forcing $k_\varphi(3^n) \in \{1, 2, 3\}$. Combining with Phase 67 `Q/proof.md` Theorem 3(1) ($W_*(N;\varphi) \ge \log_2 N - O(\log\log N)$) yields $\#\{0 \le n < N : k_\varphi(3^n) \in \{1, 2, 3\}\} \ge \log_2 N - O(\log\log N)$.
4. **Conditional single-cylinder pinning under eventual trit-1 omission (`Conditional`):**
   - Suppose $d_{n+1}(x) \neq 1$ for all $n \ge N_0$. Then at every positive switch $w_{n+1}(x) = +1$ ($n \ge N_0$), both $d_{n+1}(x) \neq 1$ and $d_{n+2}(x) \neq 1$ force $\Phi_x(3^n) \in (2/9, 1/3)$ (since $1/6 < \Phi < 2/9$ maps $3\Phi - 1$ into $(-1/2, -1/3)$, forcing $d_{n+2} = 1$).
   - **For $\sqrt{2}$:** $k_{\sqrt{2}} \ge 2 \implies |\Phi_{\sqrt{2}}| < \mu^2 = 3 - 2\sqrt{2} \approx 0.17157 < 2/9$, while `(1, 0)` forces $d_{n+1} = 1$ and `(1, 2)` is illegal. Therefore **every** positive switch $w_{n+1}(\sqrt{2}) = +1$ ($n \ge N_0$) **exactly pins** the length-2 Pell–Ostrowski prefix to $(c_0, c_1)(3^n) = \mathbf{(1, 1)}$. By Phase 66 `Support.md` (alternation of $\pm 1$ switches under omission), the single cylinder `(1, 1)` is visited by $\mathrm{Pell}(3^n)$ at least $(0.9931 - o(1))N^{1/3}$ times, strictly alternating with $\{c_0 = 0, c_1 \in \{1, 2\}\}$ (also $\ge (0.9931 - o(1))N^{1/3}$ times).
   - **For $\varphi$:** $k_\varphi \ge 4 \implies |\Phi_\varphi| < \lambda^4 \approx 0.14590 < 2/9$, while $k_\varphi \in \{1, 3\}$ have $\Phi_\varphi < 0$. Therefore **every** positive switch $w_{n+1}(\varphi) = +1$ ($n \ge N_0$) **exactly pins** $(c_1, c_2, c_3)(3^n) = \mathbf{(0, 1, 0)}$ (visited $\ge \frac{1}{2}\log_2 N - O(\log\log N)$ times, strictly alternating with $k_\varphi \in \{1, 3\}$).

*Proof.* All phase-interval inequalities in (1)–(2) are exact rational comparisons in $\mathbb{Q}(\sqrt{2})$ and $\mathbb{Q}(\sqrt{5})$ verified in `expansion.py` (where `pell_prefix_interval` and `zeck_prefix_interval` compute exact extremal tails using $\sum_{r \ge 0} \lambda^{j_0+1+2r} = \lambda^{j_0}$ and $\sum_{r \ge 0} 2\mu^{k_0+1+2r} = \mu^{k_0}$ with the $c_m \le 1$ boundary correction when $c_{m-1} > 0$). Items (3)–(4) follow directly from $|\Phi_x(3^n)| = \|3^n \alpha\| > 1/6$ at $w_{n+1} \neq 0$, and $\Phi_x(3^n) \in (2/9, 1/3)$ whenever $w_{n+1} = +1$ and $d_{n+1}, d_{n+2} \neq 1$. On $0 \le n \le 200$, `expansion.py` independently certifies all `25` avoiding positive switches of $\varphi$ hit `(0, 1, 0)` and all `27` avoiding positive switches of $\sqrt{2}$ hit `(1, 1)`. $\square$

---

### 2.4 Theorem C1.3 (New Limitation: Exact Nonlocal Infinite-Width $\mathcal{T}_3$ Avoiding Continuum & False-Lift Safeguards)

Why did reopening the Ostrowski/Zeckendorf route not close `OB-02`? The following theorem lifts `BA-232` from finite-width local window automata to the **exact infinite-width nonlocal** $\times 3$ Ostrowski dynamical system, pinpointing the exact barrier.

**Theorem C1.3 (`Paper proof`, new limitation).** Let $\Omega_\varphi \subset \{0, 1\}^{\mathbb{N}_{\ge 1}}$ (resp. $\Omega_{\sqrt{2}} \subset \{0,1\}\times\{0,1,2\}^{\mathbb{N}_{\ge 1}}$) denote the set of all right-infinite admissible Ostrowski words not terminating in a maximal alternating tail, so that $\Phi_x : \Omega_x \xrightarrow{\sim} (-\alpha, 1-\alpha)$ is a bijection. Let $\mathcal{T}_3 : \Omega_x \to \Omega_x$ be the **exact nonlocal (infinite-width) $\times 3$ Ostrowski carry transducer** defined by $\Phi_x(\mathcal{T}_3(c)) \equiv 3\Phi_x(c) \pmod 1$. Then for **both** $x = \varphi$ and $x = \sqrt{2}$:

1. **Uncountable nonlocal avoiding continuum.** The set of infinite orbits $(c^{(n)})_{n \ge 0}$ under $\mathcal{T}_3$ that simultaneously:
   - avoid ternary digit $1$ at every $n \ge 0$ (hence avoid **every** finite-length $d$-step forcing prefix for all $d \ge 1$!),
   - satisfy the exact nonlocal boundary-carry identity $J_n = w_{n+1} \in \{-1, 0, +1\}$, exact Theorem G sixth-band/balanced-ternary alternation, and exact global sign-lock,
   - satisfy the exact Theorem Z level law ($k_\varphi(c^{(n+1)}) \in \{k_\varphi(c^{(n)})-2, k_\varphi(c^{(n)})-4\}$ for $k_\varphi \ge 5$; $k_{\sqrt{2}}(c^{(n+1)}) \in \{k_{\sqrt{2}}(c^{(n)}), k_{\sqrt{2}}(c^{(n)})-2\}$ for $k_{\sqrt{2}} \ge 3$),
   - and exhibit positive avoiding entropy up to $\log 2$ (including binary-normal images on $\{0, 2\}$ that pass Adamczewski–Bugeaud superlinear complexity and every fixed-lag correlation test),
   is in exact bijection with $\mathcal{C}_3 \setminus \mathbb{Q}$ (Hausdorff dimension $\log_3 2$).
2. **Exact boundary of actual-power nonlocality.** The **only** Ostrowski-side constraint distinguishing the actual power sequence $c(3^n)$ from $\Phi_x^{-1}(\mathcal{A} \setminus \mathbb{Q})$ is **finite support at $L_n = \lfloor \log_\beta(\sqrt{\Delta}\,3^n)\rfloor$** ($\beta = \varphi$ or $\delta$) — equivalently, the global top-to-bottom bilinear norm identity (C1.1a)/(C1.1b) and its $3$-adic congruence mod $3^n$ / $9^n$.

*Proof.* Under the bijection $\Phi_x : \Omega_x \xrightarrow{\sim} (-\alpha, 1-\alpha)$, $\mathcal{T}_3$ is topologically and algebraically conjugate to the circle map $t \mapsto 3t \pmod 1$ represented in $(-\alpha, 1-\alpha)$. For any $y \in \mathcal{C}_3 \setminus \mathbb{Q}$, every $3^n y \bmod 1$ lies in $\mathcal{C}_3 \setminus \mathbb{Q}$, so its signed representative lies in $\mathcal{A} \setminus \mathbb{Q} \subset (-1/3, 1/3) \subset (-\alpha, 1-\alpha)$ and never visits any open gap of $\mathcal{A}$ (hence never hits any $d$-step forcing prefix). Because $3\Phi_x(c^{(n)}) - \Phi_x(c^{(n+1)}) = w_{n+1} \in \{-1, 0, +1\}$ holds identically on $\mathcal{A}$, and Theorem Z depends only on the open phase band $|\Phi_x| \in (\beta^{-(k+2)}, \beta^{-k})$ (for $\varphi$: $3\lambda^k < \lambda^2$ at $k \ge 5$, $3 \in (\varphi^2, \varphi^4)$; for $\sqrt{2}$: $3\mu^k < \mu$ at $k \ge 3$, $3 \in (1, \delta^2)$), every listed law holds identically on $\Phi_x^{-1}(\mathcal{A} \setminus \mathbb{Q})$. Conversely, a word $c \in \Omega_x$ has finite support of length $\le L_n$ if and only if $\Phi_x(c) = M\alpha - B$ for an integer $M < \beta^{L_n+1}/\sqrt{\Delta}$, reducing actual-power separation precisely to finite support / norm (C1.1). $\square$

#### False-Lift Safeguard Ledger (C1 & C2)

| Tempting lift | Why it fails (exact obstruction) |
|---|---|
| Local $K$-window or infinite-width $\mathcal{T}_3$ dynamics $\to$ actual powers $3^n$ | Theorem C1.3: $\mathcal{C}_3 \setminus \mathbb{Q}$ survives even the **exact infinite-width** nonlocal $\mathcal{T}_3$ transducer, all multi-step forcing prefixes, and Theorem Z. |
| Golden strict level drop (Thm Z) $\to$ $\sqrt{2}$ | $\delta^2 = 3+2\sqrt{2} > 3$ permits Pell level stalls $k \to k$ (`GF-480`), whereas $\varphi^2 < 3$ forbids golden stalls for $k \ge 5$. |
| $\sqrt{2}$'s $N^{1/3}$ low-level return bound or $9^n$ norm modulus $\to$ $\varphi$ | $F_n^{(\varphi)} = N_n^2 - 3^n N_n - 9^n \equiv 1 \pmod 2$ is unconditionally odd (blocking $\sqrt{2}$'s mod-4 even-carry charging rule), and $F_n^{(\varphi)} \equiv N_n^2$ holds only mod $3^n$, not $9^n$. |
| Positive-orientation binary carry positivity $T_i^+ \ge 1$ $\to$ reflected orientation $2-\sqrt{2}, 2-\varphi$ | Literal $2-\sqrt{2}$ and $2-\varphi$ both take negative and zero carries ($6$ negative cuts each in $[0, 1024]$, zero cuts $\{1,4,6,9,10\}$ and $\{5,12,21\}$); Theorem C2.3 shows zero-carry loops cannot be excluded without additive-convolution input. |

---

## 3. Part II (C2) · Sign-Sensitive Reflected Binary Carry Estimate ($2-\sqrt{2}$ and $2-\varphi$)

For $z \in \{2-\sqrt{2}, 2-\varphi\}$, $z^2 - H z + C = 0$ with $(H, C) = (4, 2)$ ($\Delta = 8$, first bit $e = 1$) and $(H, C) = (3, 1)$ ($\Delta = 5$, first bit $e = 2$). Its binary bits $a_i \in \{0, 1\}$ ($a_0 = 0$, support $E_z = \{i \ge 1 : a_i = 1\}$, count $S(n) = \sum_{i=1}^n a_i$) count the binary **zeros** of $\sqrt{2}$ and $\varphi$. Set $r_s = \sum_{i+j=s} a_i a_j$, $P(n) = \sum_{s=1}^n r_s$, and
$$T_0 = -C, \qquad T_i = 2 T_{i-1} - r_i + H a_i, \qquad -H < T_i < S(i) \quad (i \ge 1).$$
A cut $i$ is **deep** if $T_i = a_{i+1} = a_{i+2} = 0$; by `deep_iff_pass` (`Phase63QuadraticOvershoot.lean` line 1584, `Kernel-verified`), the deep cuts in a maximal gap $(p, R)$ ($a_p = a_R = 1$) form a single interval $[q, \min(N, R-3)]$ with $q = \max(\{p\} \cup \{s \le R-3 : r_s > 0\})$ and weight $g_k(N) = [\min(N, R-3) - q + 1]_+$ if $R - p \ge 3$ and $T_{R-3} = 0$ (and $0$ otherwise). Set $G(N) = \sum_{k=0}^{S(N)} g_k(N)$ and, for any short-chain threshold $\tau(N) \ge 0$, $G_{\rm long}^{(\tau)}(N) := \sum_{g_k(N) > \tau(N)} g_k(N)$.

---

### 3.1 Theorem C2.1 (Exact Reconciliation of Contrary Hypothesis, Exponent $1/4$ vs $1/10$, and Short-Chain Removal)

**Theorem C2.1 (`Paper proof` from `Kernel-verified` `reflected_cut` in `Phase63QuadraticOvershoot.lean` lines 1630–1675; rational brackets in `expansion.py`).** Let $z \in \{2-\sqrt{2}, 2-\varphi\}$ and $c = \sqrt{8/\pi}$.

1. **Exact exponent reconciliation ($1/4$, not $1/10$).** The Lean core lemma `reflected_cut` requires only $q = X^{1/4} \ge 10^{16}$, $S(i) \le c\sqrt{i} + q/10^6$ for all $i \le 2X$, and $\tau(2X) \le q/10^6$. The exponent $1/10$ in `reflected_long_eventually` (lines 1773–1810) enters solely through `rpow_ratio_tendsto_zero (1/10 < 1/4)`. Consequently, for **any** $\beta \in [0, 1/4)$ and **any** $K, D \ge 0$ — or at the critical exponent $\beta = 1/4$ with $K < 2^{-1/4}\cdot 10^{-6}$ — assuming eventually
   $$S(n) \le c\sqrt{n} + K n^\beta + D, \tag{H$_\beta$}$$
   and for **any** short-chain cutoff $\tau(N) \le 2^{-1/4}\cdot 10^{-6} N^{1/4}$ (in particular any $\tau(N) = o(N^{1/4})$), every sufficiently large $X$ satisfies
   $$G_{\rm long}^{(\tau)}(2X) > \frac{(2X)^{3/4}}{27}.$$
2. **Negative verdict on short-chain removal below $\tau_{\rm crit}$.** Removing short chains of length $\le \tau(N)$ for any $\tau(N) = o(N^{1/4})$ changes $G(N)$ by at most $(S(N)+1)\tau(N) = o(N^{3/4})$ under (H$_\beta$), so it **cannot** produce $G_{\rm long}^{(\tau)}(N) = o(N^{3/4})$ on unbounded even cuts. Conversely, once $\tau(N) \ge \tau_{\rm crit}(N) := \frac{1}{27 c} N^{1/4} \in (0.02320, 0.02322)\, N^{1/4}$, the trivial short-chain ceiling $(S(N)+1)\tau(N)$ already exceeds $N^{3/4}/27$, vacating `gap_short`.

*Proof.* In `reflected_cut`, `gap_short` yields $G(2X) \le G_{\rm long}^{(\tau)}(2X) + (S(2X)+1)\tau(2X)$ verbatim for any threshold $\tau(2X)$ in place of $(2X)^{1/10}/100$. With $S(2X)+1 \le 3q^2$ and $\tau(2X) \le q/10^6$, $(S(2X)+1)\tau(2X) \le 3\cdot 10^{-6} q^3$, and `expansion.py` verifies $\frac{1682}{27000} + \frac{3}{10^6} \le \frac{624}{10000}$ and $(1682/1000)^4 > 8$, reproducing `hg` and the rest of `reflected_cut` without alteration. Under (H$_\beta$), choosing $X$ large enough that $K(2X)^\beta + D \le X^{1/4}/10^6$ (all $X \ge X_0$ when $\beta < 1/4$, or when $\beta = 1/4$ and $K < 2^{-1/4}\cdot 10^{-6}$) gives $G_{\rm long}^{(\tau)}(2X) > (2X)^{3/4}/27$. For (2), $c\tau_{\rm crit}(N)\sqrt{N} = N^{3/4}/27$, with $\tau_{\rm crit}(N)/N^{1/4} = \sqrt{\pi/(8\cdot 729)} \in (0.02320, 0.02322)$ certified rationally in `expansion.py`. $\square$

---

### 3.2 Theorem C2.2 (Exact Multi-Translate Backward-Gap Ceiling on Passing Gaps & Critical $N^{3/4}$ Diagnosis)

**Theorem C2.2 (`Paper proof`, zero external inputs; verified on all passing gaps of literal $2-\sqrt{2}$ and $2-\varphi$ through $N = 1024$ in `expansion.py`).**

1. **Exact multi-translate passing-gap ceiling.** Let $(p, R)$ be any passing gap of $z \in \{2-\sqrt{2}, 2-\varphi\}$ ($a_p = a_R = 1$, $L := R - p \ge 3$, $T_{R-3} = 0$) with clipped deep weight $k(p, R) = [\min(N, R-3) - q + 1]_+$. Then
   $$k(p, R) \le (L - 3) - \max\Big(\{0\} \cup \bigcup_{p' \in E_z \cap [1, p]} \big(E_z - (p - p')\big) \cap [1, L - 3]\Big) + 1 \le g_z(L - 3), \tag{C2.2}$$
   where $g_z(t) := t - \max(\{0\} \cup (E_z \cap [1, t])) + 1$ is the backward gap of $E_z$ at $t$ (one plus the current run length of binary **ones** of $x = 2 - z$ ending at $t$).
2. **Exact scale diagnosis & unconditional run-length dichotomy.** Let $\ell_1(t)$ be the longest run of binary ones in $x \in \{\sqrt{2}, \varphi\}$ inside $[1, t]$. If $\limsup_{t\to\infty} \ell_1(t)/\sqrt{t} < \varepsilon_{\rm crit} := (\pi/8)^{1/4}/27 \in (0.02931, 0.02933)$ (in particular if $\ell_1(t) = o(\sqrt{t})$), then under (H$_\beta$) ($\beta < 1/4$) we have $G(2X) < (2X)^{3/4}/27$ for all large $X$, contradicting Theorem C2.1 and forcing arbitrarily large $n^{1/4}$-scale overshoots of $S(n) - c\sqrt{n}$. *(Honest scope limit: under (H$_\beta$), Pigeonhole alone forces $\ell_1(t) \ge \sqrt{t}/c \approx 0.6267\sqrt{t}$, so the single-translate bound $g_z(L-3)$ matches the critical scale $S(N)\cdot\sqrt{N/S(N)} \asymp N^{1/2}\cdot N^{1/4} = N^{3/4}$ and cannot alone refute (H$_\beta$); breaking $N^{3/4}$ requires exploiting the **multi-translate** common-hole intersection in (C2.2)!)*
3. **Exact post-pass exit positivity.** For every passing gap $(p, R)$ with $R \ge 6$ and successor gap $B - R \ge 6$, Phase 64 eq. (6) ($4 r_{R-2} + 2 r_{R-1} + r_R + \text{tail} = U \in (2, 3)$) forces $r_{R-2} = 0$, $T_{R-2} = 0$, $r_{R-1} \in \{0, 1\}$, and $T_R \in \{H - 2, H - 1, H\} \subset [1, 4]$.

*Proof.*
(1) Take any $p' \in E_z \cap [1, p]$ and $j \in E_z$ with $1 \le j - (p - p') \le L - 3$. Then $s := p' + j = p + (j - (p - p'))$ satisfies $p < s \le p + L - 3 = R - 3$ and $r_s \ge a_{p'} a_j = 1 > 0$. By `deep_iff_pass`, no deep cut $i$ in $[p, R-3]$ can satisfy $i < s$, hence $q \ge s = p + (j - (p - p'))$. Maximizing over all valid $(p', j)$ yields $k(p, R) \le \min(N, R-3) - q + 1 \le (R - 3) - q + 1$, giving (C2.2). Restricting to $p' = p$ gives $g_z(L - 3)$.

(2) For any $\varepsilon > \limsup \ell_1(t)/\sqrt{t}$, there exists $T_\varepsilon$ such that $g_z(t) \le \ell_1(t) + 1 \le \varepsilon\sqrt{t} + T_\varepsilon + 1$ for all $t \ge 1$. Partition passing gaps $(p_m, R_m)$ with $p_m \le 2X$ into interior gaps ($R_m \le 2X$, disjoint so $\sum L_m \le 2X$) and at most one straddling gap ($p_{\rm last} \le 2X < R_{\rm last} \le 4X + 2$, contributing $\le \varepsilon\sqrt{4X+2} + O_\varepsilon(1) = O(\sqrt{X})$). By Cauchy–Schwarz and $S(2X) \le (c+o(1))\sqrt{2X}$,
$$G(2X) \le \varepsilon \sqrt{S(2X)\sum_{R_m \le 2X} L_m} + O_\varepsilon(\sqrt{X}) \le \varepsilon \sqrt{c}\,(2X)^{3/4} + O_\varepsilon(\sqrt{X}).$$
Choosing $\varepsilon < \varepsilon_{\rm crit} = 1/(27\sqrt{c})$ gives $G_{\rm long}^{(\tau)}(2X) \le G(2X) < (2X)^{3/4}/27$ for all large $X$, contradicting Theorem C2.1.

(3) From $4 r_{R-2} \le U < 3$ we get $r_{R-2} = 0$, hence $T_{R-2} = 2 T_{R-3} - 0 + 0 = 0$. From $2 r_{R-1} + r_R < 3$, either $r_{R-1} = 0$ and $r_R \in \{0, 1, 2\}$ (giving $T_{R-1} = 0$, $T_R = H - r_R \in \{H-2, H-1, H\}$), or $r_{R-1} = 1$ and $r_R = 0$ (giving $T_{R-1} = -1$, $T_R = H - 2 \ge 1$). $\square$

---

### 3.3 Theorem C2.3 (Orientation Non-Positivity & Zero-Short-Chain Wall-Admissible Carry Obstruction)

**Theorem C2.3 (`Paper proof` + `Finite certificate` in `expansion.py`, new limitation).**

1. **Literal non-positivity (no reuse of positive-orientation positivity).** Through $N = 1024$, literal $2 - \sqrt{2}$ has $S(1024) = 522$, zero carries at $\{1, 4, 6, 9, 10\}$, $6$ negative carries $\{0, 2, 3, 5, 7, 8\}$, and passing gap $(1, 4)$ with $k = 1$; literal $2 - \varphi$ has $S(1024) = 497$, zero carries at $\{5, 12, 21\}$, $6$ negative carries $\{0, 1, 2, 6, 7, 8\}$, and passing gap $(3, 8)$ with $k = 1$. Both roots saturate (C2.2) tightly ($k = \text{multi\_ceil} = \text{single\_ceil} = 1$).
2. **Zero-short-chain wall-admissible carry obstruction.** For both $(H, C) = (4, 2)$ and $(H, C) = (3, 1)$, for every sufficiently large $X$ and every integer $k_{\rm len} \in [\lceil X^{1/4}/10\rceil, \lfloor X^{1/4}\rfloor]$, there exists an explicit integer carry trajectory $(a_i, r_i, T_i)_{0 \le i \le 2X}$ satisfying:
   - exact recurrence $T_0 = -C$, $T_i = 2 T_{i-1} - r_i + H a_i$ with $r_i \ge 0$ and $r_i$ even on clean steps,
   - strict reflected walls $-H < T_i < S(i)$ at every $1 \le i \le 2X$,
   - exact contrary envelope $S(n) \le c\sqrt{n} + O(1)$ (even $K = 0$),
   - exact pair-mass balance $P(2X) = 4X + O(\sqrt{X})$ (tighter than $O(X^{3/5})$),
   - global carry energy $\sum_{i \le X} (T_i - 2)^2 \ge (87/500) X$ (satisfying `GF-562` Theorem D),
   - **zero short passing chains:** every passing gap has deep length **identically equal to** $k_{\rm len}$, so for every $\tau(2X) < k_{\rm len}$, $G_{\rm long}^{(\tau)}(2X) = G(2X) > (2X)^{3/4}/26 > (2X)^{3/4}/27$.

*Proof.* Construct an initial warmup prefix of $S_0 = 40$ ones placing $a_1 = 1, r_1 = H - 2C$ ($T_1 = 0$), $a_i = 1, r_i = H$ ($T_i = 0$) for $2 \le i < S_0$, and $a_{S_0} = 1, r_{S_0} = H - 2$ ($T_{S_0} = 2$), followed by $M$ macroscopic blocks of length $L_{\rm blk} = 2 k_{\rm len} + 6$ spliced into a baseline $T = 2, r = 2$ carrier with $S(n) = \lfloor c\sqrt{n} \rfloor$. Each block executes:
- **Passing gap of exact deep length $k_{\rm len}$:** entry $(a, r) = (0, 4)$ ($T: 2 \to 0$, deep cut #1), $k_{\rm len} - 1$ steps of $(0, 0)$ ($T = 0$, deep cuts #2..#$k_{\rm len}$), two trailing zeros $(0, 0), (0, 0)$ ($T = 0$, not deep because $a_R = 1$), and exit $(1, H - 2)$ ($T: 0 \to 2$).
- **Compensating clean plateau at $T = 4$:** lift $(0, 0)$ ($T: 2 \to 4$), hold $k_{\rm len} + 1$ steps of $(0, 4)$ ($T = 4$), and drop $(0, 6)$ ($T: 4 \to 2$).

Each block uses $1$ bit $a = 1$, maintains $0 \le T_i \le 4 < S_0 \le S(i)$, has exact net pair-mass excess $\sum (r_i - 2) = H = O(1)$, has carry energy $\sum (T_i - 2)^2 = 8(k_{\rm len} + 2)$ (density $\to 4 \gg 87/500$), and produces **exactly one** passing gap of deep length $k_{\rm len}$ (zero short chains). Taking $M = \lfloor \frac{1}{25}(2X)^{3/4}/k_{\rm len} \rfloor = O(\sqrt{X})$ blocks (for $k_{\rm len} = \lfloor X^{1/4}/5 \rfloor$) gives total block span $M(2 k_{\rm len} + 6) \le \frac{2}{25}(2X)^{3/4} + O(\sqrt{X}) \ll X$, total ones $\le S_0 + M \le c\sqrt{X}$ once $X$ is large, $P(2X) - 4X = O(M + S_0) = O(\sqrt{X})$, and $G_{\rm long}^{(\tau)}(2X) = G(2X) = M k_{\rm len} > (2X)^{3/4}/26$. Finite-scale instances ($k_{\rm len} = 16, M = 20, N = 800$, giving $G = G_{\rm long} = 320$, $E = 3036 > \frac{87}{500}\cdot 800$) are certified for both $(4, 2)$ and $(3, 1)$ in `expansion.py`. *(Scope caveat: like `W2-Ex-QH` §2's spike cycles, this model satisfies the carry recurrence, walls, energy, pair-mass balance, and zero-short-chain condition without realizing $r_s$ as the genuine convolution $(a*a)_s$. Consequently, no proof of $G_{\rm long}(N) = o(N^{3/4})$ can succeed from carry recurrences, walls, carry energy, and short-chain removal alone; genuine additive-convolution input such as Theorem C2.2's multi-translate intersection is mandatory.)* $\square$

---

## 4. Verification Receipt (Brief §11.7)

[`C/expansion.py`](expansion.py) contains an embedded AST self-audit rejecting `ast.Assert`, `ast.Div`, float/complex literals or names, `eval`/`exec`, and any import outside `{ast, fractions, hashlib, math, sys}`.

| Environment | Command | Exit | Bytes (script / stdout) | Script SHA-256 | Stdout SHA-256 (LF) |
|---|---|---:|---:|---|---|
| Windows CPython | `python -I -B C/expansion.py` & `-O` | `0` / `0` | `34457` / `821` | `311432739cf48a77d92056eeb0bcc0263f0725a93af3d4f55e31bca3dcb8a5df` | `7672b4acd2ba474816a31831d698d9cdcfc3a0917770f4913494a0146e19161f` |
| Hail Linux (`Linux Hail 7.0.0-43-generic x86_64`, Python 3.14.4, `the worker scratch directory`) | `python3 -I -B expansion.py` & `-O` (`cmp -s` clean) | `0` / `0` | `34457` / `821` | `311432739cf48a77d92056eeb0bcc0263f0725a93af3d4f55e31bca3dcb8a5df` | `7672b4acd2ba474816a31831d698d9cdcfc3a0917770f4913494a0146e19161f` |

**Verified output highlights (`40,872` checks passed, `0` failed):**
- **C1 ($0 \le n \le 200$):** $\varphi$ has `73` trit-1s, `138` nonzero balanced trits (all with $k_\varphi \in \{1,2,3\}$), $\max k_\varphi = 12$, `25` avoiding positive switches (all pinned to `(0,1,0)`); $\sqrt{2}$ has `63` trit-1s, `136` nonzero balanced trits (all with $k_{\sqrt{2}} \in \{0,1\}$ or `(0,0,2,0,2)`), $\max k_{\sqrt{2}} = 6$, `27` avoiding positive switches (all pinned to `(1,1)`). All bilinear norm identities (C1.1a)/(C1.1b) verified for $n \le 60$; all global parity-sign laws, $3^n$/$9^n$ congruences, and $F_n$ evolutions verified for $n \le 200$.
- **C2 ($N = 1024$ literal + $N = 800$ zero-short-chain models):** Literal $2-\sqrt{2}$ (`S=522`, zero cuts `[1,4,6,9,10]`, `6` negative cuts, pass `(1,4)` with `k=1=multi_ceil=single_ceil`); literal $2-\varphi$ (`S=497`, zero cuts `[5,12,21]`, `6` negative cuts, pass `(3,8)` with `k=1=multi_ceil=single_ceil`); both zero-short-chain models certified (`N=800, S=60, G=320, E=3036`).

---

## 5. First Remaining Open Inequalities & Benchmark Status

- **C1 first open step (`OB-02` / `BC-01`, `BC-04` remain `Open`):** Use the finite-support bilinear norm identity (C1.1a)/(C1.1b) together with the $3$-adic congruence mod $3^n$ ($\varphi$) or $9^n$ ($\sqrt{2}$) to rule out the pinned alternating return schedule of Theorem C1.2(4) (for $\sqrt{2}$: $\ge (0.9931-o(1))N^{1/3}$ visits of $\mathrm{Pell}(3^n)$ to `(1,1)` strictly alternating with $\{c_0=0, c_1 \in \{1,2\}\}$ without ever triggering `(1,0)`, `(0,0,2,0)`, `(0,0,0,2)`, or another gap of $\mathcal{A}$). Any proof ignoring finite support at $L_n$ is ruled out by Theorem C1.3.
- **C2 first open step (`OB-01` reflected orientation remains `Open`):** Bound the **multi-translate common-hole weight** $\sum_{(p,R) \text{ passing}} \big[(L-3) - \max(\bigcup_{p' \in E_z^{\le p}} (E_z - (p-p')) \cap [1, L-3]) + 1\big] \le (1/27 - \delta)(2X)^{3/4}$ on unbounded even cuts under (H$_\beta$) ($\beta < 1/4$) using genuine additive-convolution rigidity of $E_z + E_z$ (which bypasses Theorem C2.3's carry-only obstruction and breaks the single-translate $N^{3/4}$ saturation of Theorem C2.2).
