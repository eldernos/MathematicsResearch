# Phase 66 · Team Q Research Report: Algebraic Roots, Initialized Carries, Reflected Binary Zeros, and the Weak-Limit Transfer to $\beta_d$

- **Mathematical baseline:** Phase 65 frozen math commit `3d6cdd17fec4052534dc342a7fe4e061d44367da` (tree `6b0dec6c28d6caa043b6a0bcb71553fdcfe98ccd`), verification receipt `5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd` at `local-scratch`.
- **Targets:** `BC-01` ($\sqrt{2}$), `BC-04` ($\varphi = (1+\sqrt{5})/2$), `OB-01` (reflected binary zeros via $2-\sqrt{2}$ and $2-\varphi$), `OB-02` (ternary middle digit `1` in $\sqrt{2}$ and $\varphi$), and the `GF-557` weak-limit transfer (`BC-05` $\sqrt[3]{2}$, `BC-06` plastic constant $\rho$, `BC-07` $\sqrt{2}+\sqrt{3}$).
- **Permanent benchmark status changes:** **Zero** (`BC-01`, `BC-04`, `BC-05`, `BC-06`, `BC-07`, `OB-01`, `OB-02` all retain their Phase 65 statuses).
- **Evidence discipline:** Every assertion carries an explicit project label (**Kernel-verified**, **Lean-supported paper proof**, **Paper proof**, **Finite certificate**, **Conditional**, **External input**, **Open**). Finite prefix checks are finite measurements only. Cross-model AI review is internal review and is not independent human peer review.

---

## 0. Executive Summary and Mathematical Delta

1. **Sharpened Unconditional Balanced-Ternary Support & Switch Law for $\sqrt{2}$ (§1.2, `Paper proof` + `Finite certificate`):**
   We tighten the Phase 65 Q–H variational bound (`GF-562`, $> 1.975422$) in two ways without external inputs: (i) we prove by strict concavity on $[1/2, 2/3]$ that the exact supremum of $(F_x^{2/3} + F_y^{2/3})/(x^{2/3} + y^{2/3} + z^{2/3})$ on 2-eligible triples is $C_* = (5^{2/3} + 4^{2/3})/(4^{2/3} + 2^{2/3}) < C_0$, and (ii) we recover the lost $(C_* - 1)(x^{2/3} + y^{2/3} + z^{2/3})$ margin across all three disjoint 1-eligible rotation sectors $\{u > 2\max(v, w)\}$ via Cauchy–Schwarz. Exact rational interval enclosure certifies unconditionally for $\sqrt{2}$:
   $$\liminf_{n\to\infty} \frac{W_*(n)}{n^{1/3}} > \mathbf{1.981286}$$
   (upgraded from $1.975422$). Under eventual omission of ternary `1` (`Conditional`), each outer switch orientation (`02` and `20`, equivalently $v_3(G_j) = 2$ and $v_3(F_j) = 2$) separately satisfies $\liminf_{n\to\infty} S_{\pm}(n)/n^{1/3} > \mathbf{0.990643}$ (upgraded from $0.987711$).
2. **Exact Trit-`1` Decomposition, Linear Cumulative Signed Carry Law, and True-Orbit Obstruction (§§1.3–1.4, `Paper proof`):**
   Setting $\varepsilon_i = d_i - 2\eta_{i-1} \in \{-1, 0, 1\}$ ($\varepsilon_i = 0 \iff d_i \ne 1$), we prove $w_i = \varepsilon_i + \eta_i - \eta_{i-1}$ ($i \ge 1$), $X(z) = E(z) + (1-z)H(z)$, and the **unconditional cumulative signed carry identity**
   $$2 \sum_{k=0}^{N-1} U_k - U_N = \Sigma(N) + c S_w(N) - A, \qquad \Sigma(N) = \sum_{i+j \le N} w_i w_j.$$
   Under eventual `1`-omission after cut $M$, $E(z) \in \mathbb{Z}[z]$ has degree $\le M$, $S_w(n) = E(1) + \eta_n$ is uniformly bounded, and the cumulative signed carry obeys the **linear** bound $\bigl|\sum_{k=0}^{N-1} U_k\bigr| \le \frac{|E(1)|+2}{2} W(N) + O_M(1)$ (contrasting Q2's quadratic $O(W(N)^2)$ unsigned carry bound), plus an exact second-cumulative identity against the 0/1 pair convolution $C_\eta(n) = \sum_{i+j=n} \eta_i \eta_j$ with nonvanishing linear slope $A - c E(1) - E(1)^2 \ne 0$. Theorem 1.3 proves why these initialized constraints still permit omission: dense alternating outer switches ($W_*(n) \asymp n$, $S_\eta(n) \sim n/2$, $C_\eta(n) \sim n/4$) keep both the unsigned Q2 inequalities and the signed cumulative hierarchy consistent without forcing $9F_i \in (3B_i+1, 6B_i+4)$.
3. **Half-Index + Two-Cut Cumulative Rejection of Unit-Error Paths, Even-Jump Dichotomy, and Minimum Lift Information (§2, `Paper proof` + `Finite certificate`):**
   On any bracketed mod-$q_k$ trial path $(p_k, F_k)_{k \ge m}$ with edge jumps $F_k - R_k = h_k q_k$ ($|h_k| \le 2$ automatically) and projected carry $\widetilde{U}_k = U_k + K_k$, we link the cumulative signed carry defect across **two unequal cuts** $m \le a < b$ directly to the **half-index** parity defects $\xi_k = \widetilde{U}_k - (A - c t_k - t_{\lfloor k/2 \rfloor})$:
   $$\Delta_{\mathrm{cum}}(a, b) = \sum_{r=a+1}^b h_r \equiv \xi_b - \xi_a \pmod 2.$$
   - Requiring $\xi_k \equiv 0 \pmod 2$ (equivalently $\Delta_{\mathrm{cum}}(m, k) \equiv 0 \pmod 2$) across $k > m$ rejects Q2's unit-error witnesses and **every** false unit-error path ($|h_r| \le 1$).
   - Restricting to **even jumps** $h_r \in \{-2, 0, +2\}$ (which preserve $\xi_k \equiv 0 \pmod 2$ everywhere) uncovers a sharp root dichotomy at the BA-297 anchors: for $\varphi$ ($m=8, p_8=10615$), **every** even-jump `1`-omitting path dies by cut $12$ (`0` survivors); for $\sqrt{2}$ ($m=9, p_9=27835$), even-jump `1`-omitting paths branch exponentially (`696` survivors at cut $42$) and require Q2's mod-4 half-index lift (10) to be killed via $\gcd(4, 3^k) = 1$.
   - Theorem 2.2 proves the **minimum-information dichotomy**: rejecting a fixed false unit-error path at late horizon $N$ requires only **$1$ bit** (the formal size threshold $|U_N| \le W(N)+2$), whereas uniform stepwise exclusion on projected carries across an exponentially branching relaxed tree requires **$\ge 1$ bit per branching cut** ($\Theta(N-m)$ bits total), forcing $K_k = 0$ everywhere and tautologically recovering the entire unknown prefix $(d_{m+1}, \dots, d_N)$.
4. **Reflected Binary Quadratics ($2-\sqrt{2}$, $2-\varphi$) and Complete Weak-Limit Transfer from `GF-557` to $\beta_d$ (§3, `Paper proof` from `Kernel-verified` inputs):**
   We map the exact two-stage transition from the relaxed reflected carry chain to the true initialized recurrence ($2^m T_m = J_m - D_m$), proving exact closed-form retention, $L^1$, and $L^2$ laws for dyadic spike cycles $2 \to 4 \to \cdots \to 2L \to 2$ ($L = 2^h$) and showing that Transition 1 (genuine 0/1 pair convolution without polynomial initialization) still admits logarithmic spikes and `BA-296`. Because direct carry/energy bounds stall at `BA-303` without an aggregate Diophantine bound on initialized pass balances $J_{R-3} = D_{R-3}$, we give a **complete, self-contained, endpoint-atom-safe proof** of the weak-limit measure transfer from `NormalityChecker.Phase65HigherDegreeCarry.interval_lower` (`GF-557`) to $\beta_d$ (plus a Mathlib-ready Lean 4 formalization blueprint and complete Ridout dependency ledger).

| Target / Constant | Phase 65 Baseline (`3d6cdd17`) | Phase 66 Q Result | Evidence | Unresolved Step |
|---|---|---|---|---|
| $\sqrt{2}$ (`BC-01`) balanced ternary $W_*(n)$ | $\liminf W_*(n)/n^{1/3} > 1.975422$ (`GF-562`) | $\liminf W_*(n)/n^{1/3} > \mathbf{1.981286}$; $> \mathbf{0.990643}$ per switch under `1`-omission | `Paper proof` + `Finite certificate` | Exact constrained triple constant ($\le 2.279$); `OB-02` (`Open`) |
| $\sqrt{2}, \varphi$ (`OB-02`) cumulative signed carry & unit-error paths | Unsigned $\sum |U_k| \le \frac{1}{2}W^2 + O(W)$; unit-error $\|h_i\| \le 1$ paths beat `BA-297` (`BA-303`) | Linear signed law $\lvert\sum_{k<N} U_k\rvert = O_M(W(N))$ under omission; two-cut + half-index parity kills all $\|h_i\|\le 1$; even jumps die at cut 12 for $\varphi$ ($m=8$) but branch to 696 at cut 42 for $\sqrt{2}$ ($m=9$); minimum lift info proved | `Paper proof` + `Finite certificate` | Force $3B_i+1 < 9F_i < 6B_i+4$ on true dense-switching prefixes (`Open`) |
| $2-\sqrt{2}, 2-\varphi$ (`OB-01` reflected binary zeros) | Routes 1 & 2 $\iff$ bounding $G$; $1/2$ clean retention (`GF-562`, `BA-303`) | Two-stage transition isolated (`Stage I` relaxed $\to$ `Stage II` 0/1 convolution $\to$ `Stage III` $2^m T_m = J_m - D_m$); exact dyadic spike $L^1$/$L^2$ formulas show why Transition 1 alone stalls | `Paper proof` | $G_{\mathrm{long}}(N) \le (1/27-\delta)N^{3/4}$ on unbounded even $N$ under (1) (`Open`) |
| $\sqrt[3]{2}, \rho, \sqrt{2}+\sqrt{3}$ (`BC-05..07`, `GF-557`) | Finite all-interval carry bounds `Kernel-verified`; transfer to $\beta_d$ sketched in `w1-h` | Complete rigorous black-box weak-limit transfer theorem from `Phase65HigherDegreeCarry.interval_lower` to $(K_d \beta_d)^{1/d}$ + reflected $Z_I = o(N)$ corollary + Lean 4 blueprint + Ridout ledger | `Paper proof` from `Kernel-verified` input | Lean 4 formalization of Prokhorov/convolution transfer module |

---

## 1. Ternary $\sqrt{2}$ and $\varphi$: Central-Third Recursion, Sharpened $\sqrt{2}$ Support, Cumulative Signed Carries, and Obstruction

### 1.1 Exact Floor Bracket, Central-Third Criterion, and Transport Recursion (`Paper proof`)

Treat $(c, A) = (0, 2)$ ($x = \sqrt{2}$, $D = c^2 + 4A = 8$, `BC-01`) and $(c, A) = (-1, 1)$ ($x = \varphi = (1+\sqrt{5})/2$, $D = 5$, `BC-04`) separately. In each case $x \in (1, 2)$ is irrational and satisfies $x^2 + c x = A$. For $i \ge 0$, set $q_i = 3^i$, $P_i = \lfloor q_i x \rfloor$, and $d_{i+1} = P_{i+1} - 3 P_i \in \{0, 1, 2\}$. For any integer $p_i \ge q_i$, put
$$B_i = 2 p_i + c q_i, \qquad F_i^* = A q_i^2 - c p_i q_i - p_i^2, \qquad G_i^* = B_i + 1 - F_i^*.$$
On the genuine prefix $p_i = P_i$, write $F_i = F_i^*$ and $G_i = G_i^*$.

**Proposition 1.0 (Exact floor, central range, and recursion — `Paper proof`).**
1. *Floor bracket:* Evaluating $P_{\mathrm{scaled}}(t) = t^2 + c q_i t - A q_i^2$ at $t = p_i + s$ gives $g_i(s) = s^2 + B_i s - F_i^*$. For $p_i \ge q_i$ and $s \in [0, 1]$, $g_i'(s) = 2s + 2p_i + c q_i \ge (2+c)q_i \ge q_i > 0$, so $g_i$ increases strictly on $[0, 1]$ with $g_i(0) = -F_i^*$ and $g_i(1) = G_i^*$. Since $x$ is irrational, $g_i(q_i x - p_i) = 0$ has its unique positive root in $(0, 1)$ if and only if $0 < F_i^* < B_i + 1$, characterizing $p_i = P_i$.
2. *Central-third equivalence:* On the genuine prefix $p_i = P_i$, $u_i = q_i x - P_i \in (0, 1) \setminus \{1/3, 2/3\}$ satisfies $d_{i+1} = 1 \iff 1/3 < u_i < 2/3 \iff g_i(1/3) < 0 < g_i(2/3)$. Multiplying by $9$ gives
   $$d_{i+1} = 1 \iff 3 B_i + 1 < 9 F_i < 6 B_i + 4.$$
   Neither boundary equality can hold in integers, because $9 F_i \equiv 0 \pmod 3$ while $3 B_i + 1 \equiv 6 B_i + 4 \equiv 1 \pmod 3$.
3. *One-step and multi-step recursion:* For $p' = 3p + d$, $q' = 3q$, direct substitution gives
   $$B' = 2(3p + d) + c(3q) = 3 B + 2d,$$
   $$F'^* = A(9q^2) - c(3p + d)(3q) - (3p + d)^2 = 9(A q^2 - c p q - p^2) - 3 d(2p + c q) - d^2 = 9 F^* - 3 d B - d^2,$$
   with invariant discriminant identity $B_i^2 + 4 F_i^* = D q_i^2$. Iterating across $j > i$ with $h = 3^{j-i}$ and $v = p_j - h p_i$ gives
   $$B_j = h B_i + 2 v, \qquad F_j^* = h^2 F_i^* - h B_i v - v^2. \tag{1.1}$$

---

### 1.2 Sharpened Unconditional Cube-Root Bound for $\sqrt{2}$ (`Paper proof` + `Finite certificate`)

Let $N_i = \lfloor q_i x + 1/2 \rfloor = P_i + \eta_i$ ($\eta_i = \mathbf{1}_{4 F_i > 2 B_i + 1} \in \{0, 1\}$), $w_0 = N_0$, $w_i = N_i - 3 N_{i-1} \in \{-1, 0, 1\}$ ($i \ge 1$), $u_i = |w_i|$, $W_*(n) = \sum_{i=1}^n u_i$, and $W(n) = \sum_{i=0}^n u_i = W_*(n) + w_0$.

**Theorem 1.1 (Sharpened balanced-ternary support and conditional switch bound for $\sqrt{2}$ — `Paper proof` + `Finite certificate`).**
For $x = \sqrt{2}$ (`BC-01`), without any digit-omission hypothesis,
$$\liminf_{n\to\infty} \frac{W_*(n)}{n^{1/3}} > \mathbf{1.981286}. \tag{1.2}$$
**Conditional.** If the ordinary ternary digit `1` occurs only finitely often in $\sqrt{2}$, then the counts $S_{02}(n)$ and $S_{20}(n)$ of adjacent `02` and `20` switches (equivalently $v_3(G_j) = 2$ and $v_3(F_j) = 2$ after the last `1`) each satisfy
$$\liminf_{n\to\infty} \frac{S_{02}(n)}{n^{1/3}} = \liminf_{n\to\infty} \frac{S_{20}(n)}{n^{1/3}} > \mathbf{0.990643}. \tag{1.3}$$

*Proof.* Set $p = 2/3$ and assume $\ell := \liminf_{n\to\infty} W(n)/n^{1/3} < \infty$ (otherwise (1.2) is immediate). By the verified weak-limit setup of Phase 65 Q–H (`notes/phase65/w2-ex-qh-sol.md` §1, eqs. (2)–(7)), along a realizing subsequence there exist a positive Borel measure $\nu$ on $[0, 1]$ of total mass $\nu([0, 1]) = \ell$ satisfying $\nu([0, s)) \ge \ell s^{1/3}$ for all $s \in (0, 1]$, and a measure $\Lambda \le \mu := \nu^{\otimes 3}$ supported on $\{(x, y, z) \in [0, 1]^3 : 2x \ge y + z,\ F(x, y, z) := x + \frac{y+z}{2} \le 1\}$ such that $F_* \Lambda \ge 4\,dt\big|_{[0, 1]}$, $\Lambda + \pi_* \Lambda + \pi_*^2 \Lambda \le 2\mu$ ($\pi(x, y, z) = (y, z, x)$), and, writing $M := \int_{[0, 1]} x^{2/3}\,d\nu(x)$,
$$4 \le \frac{2}{3} \ell^3 - 2^{-2/3} \ell^2 M. \tag{1.4}$$

We now sharpen the moment inequality Q–H (8) in two steps. Define
$$C_* := \frac{5^{2/3} + 4^{2/3}}{4^{2/3} + 2^{2/3}}.$$
For any triple $(x, y, z) \in [0, 1]^3$ off the full diagonal $x = y = z$, sort its entries as $x_1 \ge x_2 \ge x_3 \ge 0$ ($x_1 > 0$) and write $S_{\mathrm{elig}}(x, y, z)$ for the sum of $F(u, v, w)^p$ over those cyclic rotations $(u, v, w)$ of $(x, y, z)$ satisfying $2u \ge v + w$:

1. *1-eligible triples ($x_1 > 2 x_2$):* Only $u = x_1$ satisfies $2u \ge v + w$. By subadditivity of $t \mapsto t^{2/3}$ on $[0, \infty)$,
   $$S_{\mathrm{elig}} = \left(x_1 + \frac{x_2 + x_3}{2}\right)^{2/3} \le x_1^{2/3} + 2^{-2/3}(x_2^{2/3} + x_3^{2/3}) \le x_1^{2/3} + x_2^{2/3} + x_3^{2/3}.$$
2. *2-eligible triples ($x_1 \le 2 x_2$, $2 x_2 \ge x_1 + x_3$):* Only $x_1$ and $x_2$ are eligible (since $2 x_3 \ge x_1 + x_2$ with $x_1 \ge x_2 \ge x_3$ forces $x_1 = x_2 = x_3$). Put $s = x_1 + x_2 > 0$, $u = x_1 / s$, and $t = x_3 / s$. Then $2 x_2 \ge x_1 + x_3 \iff 2(1 - u) \ge u + t \iff u \le (2 - t)/3$, while $u \ge 1/2$, so $t \in [0, 1/2]$ and $u \in [1/2, (2 - t)/3] \subseteq [1/2, 2/3]$. Dividing by $s^p$, we must show
   $$\left(a + \frac{t}{2}\right)^p + \left(b + \frac{t}{2}\right)^p \le C_*\bigl(u^p + (1 - u)^p + t^p\bigr), \qquad a := \frac{1 + u}{2},\quad b := \frac{2 - u}{2}.$$
   Since $u \in [1/2, 2/3]$, we have $a \ge b \ge 2/3$, so concavity of $w \mapsto w^p$ gives $(a + t/2)^p + (b + t/2)^p \le a^p + b^p + \frac{p}{2}(a^{p-1} + b^{p-1})t$. Because $p - 1 = -1/3 < 0$ and $t \in [0, 1/2]$, $\frac{p}{2}(a^{p-1} + b^{p-1})t \le \frac{1}{3}\cdot 2(2/3)^{-1/3}\cdot 2^{-1/3} t^p = \frac{2}{3}(3/4)^{1/3} t^p < t^p < C_* t^p$. Thus it suffices to verify the $t = 0$ inequality $h(u) := C_*\bigl(u^p + (1-u)^p\bigr) - a^p - b^p \ge 0$ for $u \in [1/2, 2/3]$. On $[1/2, 2/3]$ we have $0 < u < a$ and $0 < 1 - u < b$, whence $u^{-4/3} > a^{-4/3}$ and $(1-u)^{-4/3} > b^{-4/3}$; since $C_* > 1 > 1/4$,
   $$h''(u) = -\frac{2}{9}\left[C_*\bigl(u^{-4/3} + (1-u)^{-4/3}\bigr) - \frac{1}{4}\bigl(a^{-4/3} + b^{-4/3}\bigr)\right] < 0.$$
   Hence $h$ is strictly concave on $[1/2, 2/3]$. At the endpoints, $h(2/3) = 0$ by definition of $C_*$, and $h(1/2) = 2^{1/3}\bigl(C_* - (3/2)^{2/3}\bigr) > 0$ because $C_* > (3/2)^{2/3} \iff 50^{1/3} + 32^{1/3} > 36^{1/3} + 9^{1/3}$, which holds term by term. Therefore $h(u) \ge \min(h(1/2), h(2/3)) = 0$ on $[1/2, 2/3]$.

Combining Steps 1 and 2, off the full diagonal $[0, 1]^3$ satisfies the pointwise bound
$$S_{\mathrm{elig}}(x, y, z) \le C_*(x^p + y^p + z^p) - (C_* - 1)\sum_{\mathrm{rot}} \mathbf{1}_{u > 2\max(v, w)}(u^p + v^p + w^p),$$
since the three open sectors $\{u > 2\max(v, w)\}$ are pairwise disjoint. Averaging over the three cyclic rotations in the finite empirical cube $[0, n]^3$ (where the full diagonal costs $O(W(n)/n) = o(1)$), dropping the upper cutoff $F \le 1$, and passing to the weak limit via portmanteau on the open set $\{x > 2\max(y, z)\}$ yields
$$\frac{12}{5} = 4\int_0^1 t^{2/3}\,dt \le \int F^{2/3}\,d\Lambda \le C_* \ell^2 M - (C_* - 1)\int_{\{x > 2\max(y, z)\}} x^{2/3}\,d\mu.$$
Using $\nu([0, x/2)) \ge \ell(x/2)^{1/3}$ for $x > 0$ and Cauchy–Schwarz $(\int_{[0,1]} x^{2/3}\,d\nu)^2 \le \nu([0,1])\int_{[0,1]} x^{4/3}\,d\nu = \ell \int_{[0,1]} x^{4/3}\,d\nu$, the subtracted integral is at least
$$\int_{(0, 1]} x^{2/3}\nu([0, x/2))^2\,d\nu(x) \ge 2^{-2/3}\ell^2 \int_{[0, 1]} x^{4/3}\,d\nu(x) \ge 2^{-2/3}\ell M^2.$$
Therefore $(\ell, M)$ must simultaneously satisfy (1.4) and
$$\frac{12}{5} \le C_* \ell^2 M - (C_* - 1)\,2^{-2/3}\ell M^2. \tag{1.5}$$

**Finite certificate (exact rational enclosure).** Using exact $10^{-9}$-grid integer cube-root brackets $c_n^- < n^{1/3} < c_n^+$ for $n \in \{4, 16, 25\}$, one obtains rational bounds $C_{\mathrm{lo}} < C_* < C_{\mathrm{hi}}$ and $a_{\mathrm{lo}} = 1/c_4^+ < 2^{-2/3}$. At $\ell_0 = \frac{1981286}{1000000}$, (1.4) forces $M \le M_{\mathrm{up}} := \bigl(\frac{2}{3}\ell_0^3 - 4\bigr)/(a_{\mathrm{lo}}\ell_0^2) \approx 0.479201$. On $[0, M_{\mathrm{up}}]$, the quadratic majorant $g(M) := C_{\mathrm{hi}}\ell_0^2 M - (C_{\mathrm{lo}} - 1)a_{\mathrm{lo}}\ell_0 M^2$ has $g'(M_{\mathrm{up}}) > 0$, so its maximum on $[0, M_{\mathrm{up}}]$ is $g(M_{\mathrm{up}}) < \frac{2399991}{1000000} < \frac{12}{5}$, contradicting (1.5). By monotonicity in $\ell$, $\ell > 1.981286$. Since $W(n) = W_*(n) + 1$, (1.2) follows; under eventual `1`-omission, $w_i = (d_{i+1} - d_i)/2$ alternates in sign after the last `1`, dividing $W_*(n)$ equally up to $O(1)$ between `02` and `20` switches and yielding (1.3). $\square$

---

### 1.3 Exact Trit-`1` Decomposition and Linear Cumulative Signed Carry Law (`Paper proof`)

Recall from Phase 65 Q2 (`notes/phase65/w1-q2-ternary-quad-astra.md` §3) the formal carry series for $X(z) = \sum_{i \ge 0} w_i z^i$:
$$\sum_{k \ge 0} U_k z^k = \frac{A - c X(z) - X(z)^2}{1 - 3z}, \qquad U_0 = A - c w_0 - w_0^2,\quad U_k = 3 U_{k-1} - c w_k - \sigma_k\ (k \ge 1),$$
where $\sigma_k = \sum_{i+j=k} w_i w_j$. For every $i \ge 1$, define $\varepsilon_i := d_i - 2\eta_{i-1}$.

**Theorem 1.2 (Cumulative signed carry identity and linear outer-tail law — `Paper proof`).**
1. *Exact trit-`1` indicator:* For every $i \ge 1$, $w_i = d_i + \eta_i - 3\eta_{i-1} = \varepsilon_i + \eta_i - \eta_{i-1}$, where $\varepsilon_i = 0$ if and only if $d_i \in \{0, 2\}$, and $\varepsilon_i \in \{-1, +1\}$ if and only if $d_i = 1$. Since $w_0 - \eta_0 = N_0 - \eta_0 = P_0 = 1$ for both $\sqrt{2}$ and $\varphi$,
   $$X(z) = E(z) + (1 - z)H(z), \qquad E(z) := 1 + \sum_{i \ge 1} \varepsilon_i z^i,\quad H(z) := \sum_{i \ge 0} \eta_i z^i. \tag{1.6}$$
2. *Unconditional cumulative signed carry identity:* Writing $S_w(N) = \sum_{i=0}^N w_i$ and $\Sigma(N) = \sum_{m=0}^N \sigma_m = \sum_{i+j \le N} w_i w_j$, every sequence $(w_i)_{i \ge 0}$ and every $N \ge 0$ satisfy
   $$2 \sum_{k=0}^{N-1} U_k - U_N = \Sigma(N) + c S_w(N) - A. \tag{1.7}$$
3. *Linear outer-tail law and binary convolution reduction:* Suppose $d_i \in \{0, 2\}$ for all $i > M$ on the genuine root $x$. Then $E(z) = 1 + \sum_{i=1}^M \varepsilon_i z^i \in \mathbb{Z}[z]$ has degree at most $M$. Put $E_1 := E(1) \in \mathbb{Z}$, $U^{(1)}_n := \sum_{k=0}^n U_k$, $U^{(2)}_n := \sum_{m=0}^n U^{(1)}_m$, $S_\eta(n) := \sum_{j=0}^n \eta_j$, and $C_\eta(n) := \sum_{i+j=n} \eta_i \eta_j$. Then:
   - For all $n \ge M$, $S_w(n) = E_1 + \eta_n \in \{E_1, E_1 + 1\}$.
   - On the genuine root $x$, $|U_N| \le W(N) + 2$, and for every $N \ge 1$,
     $$\left| \sum_{k=0}^{N-1} U_k \right| \le \frac{|E_1| + 2}{2}\,W(N) + O_M(1) = O_M\bigl(W(N)\bigr). \tag{1.8}$$
   - For all $n \ge 2M$, writing $P(z) = A - c E(z) - E(z)^2$,
     $$3 U^{(1)}_n - 2 U^{(2)}_n = (A - c E_1 - E_1^2)(n + 1) - P'(1) - c S_\eta(n) - 2\sum_{i=0}^M e_i S_\eta(n - i) - C_\eta(n), \tag{1.9}$$
     where $A - c E_1 - E_1^2 \ne 0$ for every integer $E_1 \in \mathbb{Z}$ (for $\sqrt{2}$, $2 - E_1^2 \in \{2, 1, -2, -7, \dots\}$; for $\varphi$, $1 + E_1 - E_1^2 \in \{1, -1, -5, -11, \dots\}$).

*Proof.*
(1) When $d_i = 0$, $u_{i-1} \in (0, 1/3)$ gives $\eta_{i-1} = 0$, so $\varepsilon_i = 0$. When $d_i = 2$, $u_{i-1} \in (2/3, 1)$ gives $\eta_{i-1} = 1$, so $\varepsilon_i = 0$. When $d_i = 1$, $u_{i-1} \in (1/3, 1/2)$ gives $(\eta_{i-1}, \varepsilon_i) = (0, +1)$ and $u_{i-1} \in (1/2, 2/3)$ gives $(\eta_{i-1}, \varepsilon_i) = (1, -1)$. Coefficient comparison yields (1.6).

(2) Rearranging $U_{k+1} = 3 U_k - c w_{k+1} - \sigma_{k+1}$ gives $2 U_k = (U_{k+1} - U_k) + c w_{k+1} + \sigma_{k+1}$. Summing over $0 \le k < N$ and substituting $U_0 = A - c w_0 - \sigma_0$ gives $2\sum_{k=0}^{N-1} U_k = U_N - A + c S_w(N) + \Sigma(N)$.

(3) When $\varepsilon_i = 0$ for all $i > M$, summing $w_i = \varepsilon_i + \eta_i - \eta_{i-1}$ from $1$ to $n \ge M$ telescopes to $S_w(n) = (w_0 - \eta_0 + \sum_{i=1}^M \varepsilon_i) + \eta_n = E_1 + \eta_n$. Writing $\Sigma(N) = \sum_{i=0}^N w_i S_w(N - i)$, terms with $N - i \ge M$ have $|S_w(N - i)| \le |E_1| + 1$ and the remaining $\le M$ terms cost $O_M(1)$, so $|\Sigma(N)| \le (|E_1| + 1)W(N) + O_M(1)$. In $U_N = \sum_{h \ge 1} 3^{-h}(c w_{N+h} + \sum_{i+j=N+h} w_i w_j)$, partitioning $\{i + j = N + h\}$ into $\{i \le N\}$ ($j = N + h - i \ge 1 \implies |w_j| \le 1$, cost $\le W(N)$), $\{i > N,\ j \le N\}$ (cost $\le W(N)$), and $\{i > N,\ j > N\}$ ($h - 1$ pairs with $|w_i w_j| \le 1$) bounds the $h$-th summand by $2 W(N) + h$, giving Q2's wall $|U_N| \le W(N) + 2$. Substituting both bounds into (1.7) yields $2\bigl|\sum_{k=0}^{N-1} U_k\bigr| \le (|E_1| + 2)W(N) + O_M(1)$, proving (1.8). Finally, substituting (1.6) into $(1 - 3z)U(z) = A - c X(z) - X(z)^2$ and dividing by $(1 - z)^2$, using $\frac{1-3z}{(1-z)^2} = \frac{3}{1-z} - \frac{2}{(1-z)^2}$, equates $[z^n]$ for $n \ge 2M$ directly to (1.9). Nonvanishing of $A - c E_1 - E_1^2$ holds because $t^2 + c t - A$ is irreducible over $\mathbb{Q}$. $\square$

---

### 1.4 Useful Obstruction: Why Initialized Polynomial Constraints Permit Omission (`Paper proof`)

Why do the initialized size bound $|U_k| \le W(k) + 2$, the linear cumulative signed carry law (1.8)–(1.9), the half-index parity congruence (9), and $\sqrt{2}$'s mod-4 lift (10) not yet force $3 B_i + 1 < 9 F_i < 6 B_i + 4$ for $i > M$?

**Theorem 1.3 (Initialized Cantor-real & dense-switching obstruction — `Paper proof`).**
Fix $M \ge 1$ and let $\mathcal{C}_M(P_M)$ be the uncountable Cantor set of irrational reals $y \in (P_M 3^{-M}, (P_M + 1)3^{-M})$ whose fractional ternary digits satisfy $d_i(y) \in \{0, 2\}$ for all $i > M$.
1. *Real-initialized vs. integer-initialized carries:* For every $y \in \mathcal{C}_M(P_M)$, put $\alpha_y := y^2 + c y \in \mathbb{R}$. The real-initialized carry sequence $U_k^{\mathbb{R}}(y)$ defined by $(1 - 3z)\sum_{k \ge 0} U_k^{\mathbb{R}}(y) z^k = \alpha_y - c X_y(z) - X_y(z)^2$ satisfies the exact tail convergence $U_k^{\mathbb{R}}(y) = \sum_{h \ge 1} 3^{-h}(c w_{k+h} + \sigma_{k+h})$, the uniform wall $|U_k^{\mathbb{R}}(y)| \le W_y(k) + 2$, the linear cumulative law (1.8), and (1.9) with $\alpha_y$ in place of $A$. It fails **only** integrality ($U_k^{\mathbb{R}}(y) - U_k(y) = (\alpha_y - A)3^k \in \mathbb{Z}$ for all $k \iff \alpha_y = A \iff y = x$). Conversely, the integer-initialized carry $U_k(y)$ (with $A \in \mathbb{Z}$) satisfies integrality, Q2 (9)–(10), and (1.7), failing **only** subexponential growth: $\lim_{k\to\infty} 3^{-k} U_k(y) = A - c y - y^2 = A - \alpha_y \ne 0$ for all $y \ne x$.
2. *Dense-switching compatibility on the initialized constraint system:* Suppose $y \in \mathcal{C}_M(P_M)$ has outer indicator $\eta_i = d_{i+1}(y)/2 \in \{0, 1\}$ ($i \ge M$) with balanced outer density $S_\eta(n) = \frac{n}{2} + O(\sqrt{n})$, typical pair convolution $C_\eta(n) = \frac{n}{4} + O(\sqrt{n \log n})$, and linear switch rate $W_*(n) = \kappa n + O(\sqrt{n})$ ($\kappa \in (0, 1)$, e.g. Markov/Bernoulli outer words). Then:
   - In Q2 (11) for $\sqrt{2}$, $L([0, n)) + 2 R([0, n)) + (W(n)+2)^2 = \Theta(\kappa^3 n^3) \gg 4n$ has cubic slack.
   - In Q2 (14) for $\varphi$, $R([2M, n)) + 2 W(n) + 2 = \Theta(\kappa^2 n^2) \gg 2 E([2M, n))$ has quadratic slack, while $\min(C_0(n), C_2(n)) \sim n/2 > n/3$ satisfies the proportion conclusion with margin $1/6$.
   - In (1.8) and (1.9), $|U_k| \le \kappa k + O(1)$ allows oscillatory carries $U_k$ whose first cumulative sum $U^{(1)}_n = O_M(n)$ and second cumulative combination $3 U^{(1)}_n - 2 U^{(2)}_n = \sum_{k=0}^n (2k - 2n + 1) U_k$ absorb the linear slope $(A - c E_1 - E_1^2 - \frac{c + 2E_1}{2} - \frac{1}{4})n$ without violating $|U_k| \le W(k) + 2$ or Q2 (9)–(10).

*Proof.* (1) Evaluating $(1 - 3z)\sum_{j=0}^k U_j(y) z^j$ at $z = 1/3$ gives $3^{-k} U_k(y) = U_0(y) + \sum_{j=1}^k (U_j(y) - 3 U_{j-1}(y))3^{-j}$, which is the $k$-th partial sum of $A - c X_y(1/3) - X_y(1/3)^2$ and converges absolutely to $A - c y - y^2$. Since $t^2 + c t - A = 0$ has only one positive root $x$, $A - c y - y^2 = 0 \iff y = x$. Subtracting $(1 - 3z)U(z)$ from $(1 - 3z)U^{\mathbb{R}}(z) = (\alpha_y - A) + (1 - 3z)U(z)$ gives $U_k^{\mathbb{R}}(y) - U_k(y) = (\alpha_y - A)3^k$.
(2) Direct substitution of $W(n) \sim \kappa n$, $R([0, n)) = \sum_{k=1}^n D_k = W(n)^2 - O(1) \sim \kappa^2 n^2$, and $3U^{(1)}_n - 2U^{(2)}_n = \sum_{k=0}^n (2k - 2n + 1)U_k$ (whose maximum possible magnitude under $|U_k| \le \kappa k$ is $\Theta(\kappa n^3) \gg n$) verifies that every inequality holds with polynomial slack. $\square$

**Precise missing step for `OB-02`:** To exclude `1`-omission on the true root $x$ via initialized carries, an argument cannot merely bound $\sum |U_k|$ from above by $W^2$ or $\bigl|\sum U_k\bigr|$ by $O_M(W)$; it must rule out **dense alternating switches** ($W_*(n) \ge \sqrt{n}$ for $\varphi$, or $W_*(n) \gg n^{1/3}$ up to $\Theta(n)$ for $\sqrt{2}$) on an integer-initialized sequence satisfying *both* $|U_k| \le W(k) + 2$ and exact step propagation $h_k = 0$.

---

## 2. Rejecting Unit-Error Paths: Half-Indices, Two Unequal Cuts, Cumulative Signed Carry, and Minimum Information

### 2.1 Coupled Two-Cut Cumulative & Half-Index Rejection and the Even-Jump Dichotomy (`Paper proof` + `Finite certificate`)

Let $(p_k, F_k)_{k \ge m}$ be any trial outer continuation ($d_{k+1} \in \{0, 2\}$) from a genuine anchor $(p_m, F_m^*)$ satisfying $0 < F_k < B_k + 1$ and $F_k \equiv F_k^* \pmod{q_k}$. Write $R_k = 9 F_{k-1} - 3 B_{k-1} d_k - d_k^2$ for $k > m$. Because $F_{k-1}$ selects $d_k$, $0 < R_k < B_k + 1$, and $F_{k-1} \equiv F_{k-1}^* \pmod{q_{k-1}}$ implies $R_k \equiv F_k^* \pmod{3 q_k}$. Hence $F_k - R_k = h_k q_k$ with $h_k \in \mathbb{Z}$, and since $B_k + 1 < 3 q_k$ for both roots ($a = (B_k+1)/q_k < 2.84$ for $\sqrt{2}$ and $< 2.24$ for $\varphi$), $|F_k - R_k| < 3 q_k$ forces
$$|h_k| \le 2 \qquad \text{for every bracketed mod-}q_k\text{ trial path.}$$
Recall from Phase 65 Q2 §3 and §6 that for every trial prefix $(w_0, \dots, w_k)$,
$$q_k U_k = F_k^* - (B_k + 1)\eta_k + \sum_{\substack{0 \le i, j \le k \\ i + j > k}} w_i w_j 3^{2k - i - j}, \qquad \widetilde{U}_k := U_k + K_k, \qquad K_k := \frac{F_k - F_k^*}{q_k} = \sum_{r=m+1}^k 3^{k-r} h_r.$$
Here $\widetilde{U}_k$ is computed purely from the trial prefix and the bracketed label $F_k$, and satisfies $|\widetilde{U}_k| < 1 + \frac{1}{2}W_*(k) \le W(k) + 2$ at every outer cut. Define the **half-index parity residue** at cut $k$ by
$$\xi_k := \widetilde{U}_k - \bigl(A - c t_k - t_{\lfloor k/2 \rfloor}\bigr), \qquad t_j := N_j \bmod 2,$$
and for **two unequal cut lengths** $m \le a < b$, define the **two-cut cumulative signed carry observable**:
$$\Delta_{\mathrm{cum}}(a, b) := \Bigl(\Sigma(b) - \Sigma(a) + c\bigl(S_w(b) - S_w(a)\bigr)\Bigr) - \left(2\sum_{k=a}^{b-1} \widetilde{U}_k - (\widetilde{U}_b - \widetilde{U}_a)\right).$$

**Theorem 2.1 (Two-cut cumulative + half-index rejection of all unit-error paths, and even-jump dichotomy — `Paper proof` + `Finite certificate`).**
1. *Exact two-cut cumulative and half-index coupling:* For every bracketed mod-$q_k$ trial path and all $m \le a < b$,
   $$\Delta_{\mathrm{cum}}(a, b) = \sum_{r=a+1}^b h_r, \qquad \xi_k \equiv K_k \equiv \sum_{r=m+1}^k h_r \pmod 2, \qquad \Delta_{\mathrm{cum}}(a, b) \equiv \xi_b - \xi_a \pmod 2. \tag{2.1}$$
2. *Rejection of Q2's unit-error paths and all $|h_r| \le 1$ false paths:*
   - On Q2's deterministic unit-error paths (`notes/phase65/w1-q2-ternary-quad-astra.md` §§2, 7), $\Delta_{\mathrm{cum}}(m, 4095) = +16 \ne 0$ for $\sqrt{2}$ ($722 - 706$) and $+24 \ne 0$ for $\varphi$ ($1241 - 1217$); the first half-index parity failure $\xi_{r_0} \equiv 1 \pmod 2$ (equivalently $\Delta_{\mathrm{cum}}(m, r_0) = \pm 1 \equiv 1 \pmod 2$) occurs at $r_0 = 14$ for $\sqrt{2}$ and $r_0 = 9$ for $\varphi$, while the formal carry $U_k$ violates $|U_k| \le W(k)+2$ at cuts $17$ and $12$.
   - Globally, **no** false unit-error path ($|h_r| \le 1$, not all zero) can satisfy $\xi_k \equiv 0 \pmod 2$ (or $\Delta_{\mathrm{cum}}(m, k) \equiv 0 \pmod 2$) for all $k > m$: at the first nonzero jump $r_0 = \min\{r > m : h_r \ne 0\}$, $|h_{r_0}| = 1$ forces $\Delta_{\mathrm{cum}}(m, r_0) = h_{r_0} = \pm 1 \equiv 1 \pmod 2$ and $\xi_{r_0} \equiv 1 \pmod 2$.
3. *Even-jump ($h_r \in \{-2, 0, +2\}$) dichotomy between $\varphi$ and $\sqrt{2}$:* Suppose a trial path uses only even jumps $h_r \in \{-2, 0, +2\}$, so that $\xi_k \equiv 0 \pmod 2$ and $\Delta_{\mathrm{cum}}(a, b) \equiv 0 \pmod 2$ hold for **all** $m \le a < b$:
   - **$\varphi$ finite collapse at the BA-297 anchor (`Finite certificate` + `Paper proof`):** Starting from $(m = 8, p_8 = 10615, B_8 = 14669, F_8 = 13511)$, **zero** even-jump `1`-omitting paths survive to cut $12$ (counts at cuts $8, 9, 10, 11, 12$ are `1, 1, 1, 1, 0`): because $\sqrt{5} - 2 < 0.237$, the predictions $R_9/q_9 = 33581/19683 \in (2a/3, 2]$, $R_{10}/q_{10} \in [a-2, a/3)$, and $R_{11}/q_{11} \in (2a/3, 2]$ admit only $h_9 = h_{10} = h_{11} = 0$, forcing $R_{12} = F_{12}^*$ into the middle third where $d_{13}(\varphi) = 1$.
   - **$\sqrt{2}$ exponential survival at the BA-297 anchor (`Finite certificate`):** Starting from $(m = 9, p_9 = 27835, B_9 = 55670, F_9 = 53753)$, because $2\sqrt{2} - 2 \approx 0.8284 > \frac{2}{9}(2\sqrt{2}) \approx 0.6285$, the two branches $h = 0$ and $h = \pm 2$ overlap on $(\frac{2}{9}a, a - 2)$ and its symmetric image, generating **696 distinct surviving even-jump `1`-omitting paths at cut $42$** (every one of which satisfies $|\widetilde{U}_k| \le W(k)+2$, $F_k \equiv F_k^* \pmod{2 q_k}$, and $\xi_k \equiv 0 \pmod 2$).
   - **Mod-4 elimination for $\sqrt{2}$ (`Paper proof`):** Imposing Q2's mod-4 half-index congruence (10) on $\widetilde{U}_k$ ($\widetilde{U}_k \equiv 2 - 2 J_k - (-1)^k t_{\lfloor k/2 \rfloor} \pmod 4$) forces $K_k = \widetilde{U}_k - U_k \equiv 0 \pmod 4$ for all $k \ge m$, hence $h_k = K_k - 3 K_{k-1} \equiv 0 \pmod 4$; since $|h_k| \le 2$, $h_k = 0$ for all $k > m$, eliminating all 696+ even-jump branches.

*Proof.* Subtracting (1.7) at $a$ from (1.7) at $b$ cancels $-A$. Replacing $U_k$ by $\widetilde{U}_k = U_k + K_k$ shifts $2\sum_{k=a}^{b-1} U_k - (U_b - U_a)$ by $2\sum_{k=a}^{b-1} K_k - (K_b - K_a)$. Since $K_{k+1} - 3 K_k = h_{k+1}$ gives $2 K_k = (K_{k+1} - K_k) - h_{k+1}$, summing over $a \le k < b$ telescopes to $(K_b - K_a) - \sum_{r=a+1}^b h_r$, proving $\Delta_{\mathrm{cum}}(a, b) = \sum_{r=a+1}^b h_r$. By Q2 (9), $U_k \equiv A - c t_k - t_{\lfloor k/2 \rfloor} \pmod 2$ identically on the formal series of any trial prefix, so $\xi_k \equiv \widetilde{U}_k - U_k = K_k = \sum_{r=m+1}^k 3^{k-r} h_r \equiv \sum_{r=m+1}^k h_r \pmod 2$ since $3 \equiv 1 \pmod 2$. Subtracting at $b$ and $a$ gives $\Delta_{\mathrm{cum}}(a, b) \equiv \xi_b - \xi_a \pmod 2$. Parts (2) and (3) follow immediately from $h_k = K_k - 3 K_{k-1}$, $|h_k| \le 2$, and the exact integer breadth-first replay from $(m, p_m)$. $\square$

---

### 2.2 Minimum Information Bound on the Initialized Lift and Prefix-Recovery Equivalence (`Paper proof`)

How much information about the initialized lift is required to exclude false paths, and when does exclusion collapse to an equivalence with recovering the unknown prefix?

**Theorem 2.2 (Minimum lift-information dichotomy — `Paper proof`).**
Fix an anchor $(p_m, F_m^*)$ at cut $m$ and a horizon $N > m$.
1. *Per-path / asymptotic horizon exclusion ($1$ bit of formal carry magnitude, $0$ prefix bits):*
   - For any trial unit-error path ($|h_r| \le 1$) whose first nonzero jump occurs at $r_0 \in (m, N]$, reverse triangle summation gives
     $$|K_N| = \left|3^{N - r_0} h_{r_0} + \sum_{r = r_0 + 1}^N 3^{N - r} h_r\right| \ge 3^{N - r_0} - \frac{3^{N - r_0} - 1}{2} = \frac{3^{N - r_0} + 1}{2}. \tag{2.2}$$
     Since $|\widetilde{U}_N| \le W(N) + 1 \le N + 3$, whenever $N - r_0 > \log_3(4N + 11)$, we have $|U_N| \ge |K_N| - |\widetilde{U}_N| > W(N) + 2$. Thus a **single 1-bit threshold check** on the formal carry ($\mathbf{1}_{|U_N| \le W(N)+2}$) at one late cut $N$ rejects every false unit-error path diverging before $N - \lceil\log_3(4N+11)\rceil$, using **zero bits** of the unknown true prefix $(P_{m+1}, \dots, P_N)$.
   - *(Subtlety for $|h_r| \le 2$):* Algebraic cancellation $3^{N - r_0} - 2\sum_{r=r_0+1}^N 3^{N - r} = 1$ allows $K_N = \pm 1$ to stay bounded in abstract sequences $h_r \in \{-2, -1, 0, 1, 2\}$; however, on an infinite bracketed path $y = \lim_{k\to\infty} p_k 3^{-k}$, bounded $K_k$ implies $|F_k^*| \le B_k + |K_k| q_k = O(q_k)$, hence $|A - c y - y^2| = \lim_{k\to\infty} q_k^{-2}|F_k^*| = 0 \implies y = x$. Because $x$ is irrational (not a 3-adic rational), $x$ has a unique base-3 expansion, so $p_k = P_k$ for all $k$ (and any $K_k = \pm 1$ on $p_k = P_k$ has the *identical* true digits of $x$). Thus every false infinite digit stream $y \ne x$ eventually violates the 1-bit predicate $|U_N| \le W(N) + 2$.
2. *Uniform stepwise exclusion on projected carries ($\Theta(N - m)$ bits and prefix-recovery equivalence):*
   Suppose an exclusion rule accesses only the local/projected trial state $(p_k, B_k, F_k, \widetilde{U}_k)$ modulo $q_k$ (without evaluating the unreduced integer norm $F_k^*$ or the exponentially large formal carry $U_k$), together with $b_k$ bits of side information $\mathcal{I}_k(F_k^*)$ per cut $m < k \le N$:
   - Let $\mathcal{T}_{\mathrm{rel}}(m, N)$ be the tree of bracketed outer digit words $(d_{m+1}, \dots, d_N) \in \{0, 2\}^{N-m}$ admitting a valid continuation in the relaxed class (`|h_k| <= 1` or `|h_k| <= 2`). By Phase 65 Q2 §2, in the $|h_k| \le 1$ class at least one branching cut (where both $d = 0$ and $d = 2$ are valid) occurs in every $\le 11$ consecutive cuts, so $|\mathcal{T}_{|h|\le 1}(m, N)| \ge 2^{\lfloor(N - m)/11\rfloor}$.
   - By pigeonhole counting, any side-information map $\mathcal{I} : \mathcal{T}_{|h|\le 1}(m, N) \to \{0, 1\}^B$ that eliminates all false words in $\mathcal{T}_{|h|\le 1}(m, N)$ (leaving at most $1$ survivor) must supply at least
     $$B \ge \log_2 |\mathcal{T}_{|h|\le 1}(m, N)| \ge \left\lfloor \frac{N - m}{11} \right\rfloor = \Theta(N - m)\text{ bits.}$$
   - Upper matching bounds: $1$ bit per step ($\widetilde{U}_k \bmod 2$, supplied for free by half-index parity (9) because $\gcd(2, 3^k) = 1$) uniquely forces $h_k = 0$ on $|h_k| \le 1$; $2$ bits per step ($\widetilde{U}_k \bmod 4$, supplied for $\sqrt{2}$ by (10) since $\gcd(4, 3^k) = 1$) or $1$ trit per step ($F_k \equiv F_k^* \pmod{3 q_k}$, $\log_2 3 \approx 1.585$ bits) uniquely forces $h_k = 0$ on all $|h_k| \le 2$.
   - **Equivalence:** Any local/modular lift invariant strong enough to force $K_k = 0$ ($F_k = F_k^*$) for all $m < k \le N$ leaves $p_k = P_k$ as the unique surviving path; proving that no surviving path stays in $\{0, 2\}^{N - m}$ for arbitrarily large $N$ is **logically equivalent** to recovering the prefix digits of $x$ far enough to exhibit $d_{i+1}(x) = 1$. $\square$

---

## 3. Reflected Binary Zeros ($2 - \sqrt{2}$, $2 - \varphi$), Transition Analysis, Spike Cycles, and Weak-Limit Transfer to $\beta_d$

### 3.1 Exact Phase 65 Definitions, Two-Stage Transition, and Spike-Cycle Test (`Paper proof`)

For $z = 2 - \sqrt{2} \in (0, 1)$ ($z^2 - 4z + 2 = 0$, $(H, C) = (4, 2)$) and $z = 2 - \varphi \in (0, 1)$ ($z^2 - 3z + 1 = 0$, $(H, C) = (3, 1)$), use the exact kernel-verified definitions of `NormalityChecker/Phase63QuadraticOvershoot.lean` and `notes/phase65/w1-q1-reflected-quad-opus.md` §1:
- $a_0 = 0$, $a_i = \mathrm{binaryCoefficient}(z, i) \in \{0, 1\}$ ($i \ge 1$), which equals $1$ precisely when the $i$-th fractional binary bit of $\sqrt{2}$ (resp. $\varphi$) is `0` (by irrationality of $z$ and $\sqrt{2} + z = 2$, $\varphi + z = 2$).
- $E = \{i \ge 1 : a_i = 1\}$, $S(N) = \sum_{i=1}^N a_i$, $r_s = \sum_{i+j=s} a_i a_j$, $P(N) = \sum_{s=1}^N r_s$, $\mathrm{columnExcess}(N) = \sum_{s=1}^N \max(0, r_s - 2)$.
- $T_0 = -C$, $T_i = 2 T_{i-1} - r_i + H a_i$ (`quadraticCarry a H C i`), satisfying $-H < T_i < S(i)$ (Lean `reflected_walls`: $-H < T_i \le S(i) + 2$).
- $\mathrm{deep}(i) = \mathbf{1}_{T_i = 0 \land a_{i+1} = 0 \land a_{i+2} = 0}$, $G(N) = \sum_{i=0}^N \mathrm{deep}(i)$ (`gapWeight`), $\mathrm{gapPart}(N, k) = \sum_{0 \le i \le N,\, S(i)=k} \mathrm{deep}(i)$, and
  $$G_{\mathrm{long}}(N) = \sum_{\substack{0 \le k \le S(N) \\ \mathrm{gapPart}(N, k) > N^{1/10}/100}} \mathrm{gapPart}(N, k) \qquad (\text{Lean }\mathtt{longGapWeight}).$$
- Under the contrary envelope $S(n) \le \sqrt{8/\pi}\sqrt{n} + K n^{1/10} + D$ for fixed $K, D \ge 0$ and all large $n$ (`(1)`), Lean's `reflected_long_eventually` proves $G_{\mathrm{long}}(2X) > (2X)^{3/4}/27$ for all sufficiently large $X$. Thus refuting `(1)` reduces to proving $G_{\mathrm{long}}(N) \le (1/27 - \delta)N^{3/4}$ (and a fortiori if $G_{\mathrm{long}}(N) = o(N^{3/4})$) along an unbounded sequence of even $N$.

**Theorem 3.1 (Exact two-stage transition from relaxed chains to the true recurrence, and dyadic spike-cycle test — `Paper proof`).**
Consider the three nested constraint levels on $(a_i, r_s, T_i)_{i \le N+2}$ under the envelope `(1)` and pair ceiling $P(N) \le 2N + O(N^{3/5})$:

1. **Stage I — Relaxed Local Carry Chain** ($T_s = 2 T_{s-1} - r_s + H a_s$, $r_s \ge 0$ even on clean steps $a_s = [2\mid s]a_{s/2} = 0$, walls $-H < T_s < S(s)$):
   - *Exact $1/2$ retention and dyadic spike laws:* For $h \ge 1$ and $L = 2^h$, the $(h + 1)$-step clean cycle $\mathcal{C}_h : 2 \to 4 \to 8 \to \cdots \to 2L \to 2$ has $r_1 = \dots = r_h = 0$, $r_{h+1} = 4L - 2$, zero internal deep cuts, and exact totals
     $$\sum_{j=1}^{h+1} (r_j - 2) = 4L - 4 - 2h, \qquad \sum_{j=1}^{h+1} (r_j - 2)_+ = 4L - 4, \qquad \frac{\sum (r_j - 2)}{\sum (r_j - 2)_+} = 1 - \frac{h}{2(2^h - 1)}, \tag{3.1}$$
     $$\sum_{j=1}^{h+1} |T_j - 2| = 4(L - 1) - 2h, \qquad \sum_{j=1}^{h+1} (T_j - 2)^2 = \frac{16(L^2 - 1)}{3} - 16(L - 1) + 4h. \tag{3.2}$$
   - At $h = 1$ ($L = 2$, $2 \to 4 \to 2$), (3.1) attains the sharp **$1/2$ clean-chain excess retention** constant, making the factor $2$ on $P(N) - 2N$ and $4$ on $G(N)$ in `reflected_carry_bound` unimprovable on clean chains.
   - At growing $L = 2^h \le \frac{1}{3} S(N/2)$ ($2L < S(i)$, wall-admissible!), splicing $m$ copies of $\mathcal{C}_h$ with $m L^2 \asymp N$ and $m L = O(N^{3/5})$ pays the full Parseval quadratic energy $\sum_{i \le N} (T_i - 2)^2 \ge (\frac{87}{500} - o(1))N$ (`W1-Q1` Theorem D / `GF-539`) with sub-error $L^1$ budget $O(N^{3/5})$, while independently allowing $G_{\mathrm{long}}(N) \asymp N^{3/4}$ deep cuts paid by an additional $O(N^{3/4})$ spike mass (`BA-303`).

2. **Stage II (Transition 1) — True 0/1 Pair Convolution $r_s = \sum_{i+j=s} a_i a_j$ (Uninitialized):**
   - Requiring $r_s = (1_E * 1_E)(s)$ does eliminate **macroscopic clean spikes** above the prefix support: since every summand in $r_s$ comes from $E \cap [1, s-1]$, $r_s \le S(s)$ unconditionally (which in fact already followed from the carry walls $-H < T_s = 2 T_{s-1} - r_s \le 2 S(s) - r_s \implies r_s < 2 S(s) + H$).
   - **However, Transition 1 does NOT eliminate logarithmic dyadic spike cycles or $\gg N^{3/4}$ empty columns:**
     - To realize a spike $r_{s_0} = 4L - 2$ ($L = 2^h \asymp N^\beta$, $\beta \in (0, 1/2)$) preceded by $h = O(\log N)$ empty columns $r_{s_0 - h} = \dots = r_{s_0 - 1} = 0$, one need only place $2L - 1$ symmetric pairs $\{u_t, s_0 - u_t\} \subset E$ whose pairwise sums avoid the tiny window $[s_0 - h, s_0 - 1]$ of width $O(\log N)$ (readily achieved by spacing $u_{t+1} - u_t > h$, which requires $s_0 \gg L \log L$, harmless whenever $\beta < 1/2$).
     - Globally, the Phase 64 clustered support (`BA-296`) is an **exact 0/1 self-convolution** $r_s = (1_E * 1_E)(s)$ obeying `(1)` and having $Z_0(N) \gg N$, failing *only* the initialized carry walls. Thus no purely additive-combinatorial identity on $1_E * 1_E$ under `(1)` can prove $Z_0(N) = o(N^{3/4})$ without the polynomial initialization!

3. **Stage III (Transition 2) — True Polynomial Initialization $z^2 - H z + C = 0$ ($2^m T_m = J_m - D_m$):**
   - The true recurrence separates from Stage II **exclusively** through the initialized identity
     $$2^m T_m = J_m - D_m, \qquad D_m := 4^m C - H\cdot 2^m P_m + P_m^2, \qquad J_m := \sum_{\substack{1 \le i, j \le m \\ i + j > m}} a_i a_j 2^{2m - i - j}, \tag{3.3}$$
     where $P_m = \lfloor 2^m z \rfloor = \sum_{i=1}^m a_i 2^{m-i}$ satisfies $0 < D_m < (H - 2 z_m)2^m + 1$ ($z_m = P_m 2^{-m}$).
   - By `deep_iff_pass`, inside each maximal gap $(p, R)$ between consecutive elements $p < R$ of $E$, $\mathrm{deep}(i) = 1$ for $p \le i \le R - 3$ if and only if
     $$T_{R-3} = 0 \iff J_{R-3} = D_{R-3}\quad\text{and}\quad r_j = 0\ \text{for all } i < j \le R - 3.$$
   - Within the gap $(p, R)$, $P_{p+t} = 2^t P_p$ so $D_{p+t} = 4^t D_p$. Thus every long passing gap ($R - p > N^{1/10}/100 + 3$) imposes an **exact Diophantine equation** $J_{R-3} = 4^{R - 3 - p} D_p$ coupling the quadratic norm $D_p$ of prefix $P_p$ to the dyadic tail sum of old pairs $(u, v) \in (E \cap [1, p])^2$ with $u + v > R - 3$ (while simultaneously requiring $(E \cap [1, p]) + (E \cap [1, p])$ to miss $(i, R - 3]$ entirely!).
   - **Why the direct attack stalls (`BA-303`):** Phase 65 Q1 (§3.3) showed that on the post-gap bands $(R, R + h]$, the repaired surrogate $r^{(p)}_{R+j} = 2 - 2 a_j$ satisfies (3.3) to precision $2^{1-h}$ (`(3.2)` in `W1-Q1`) and every known local mod-2/mod-4/wall test. Excluding $\sum_{\text{long}} (R - 2 - p) > N^{3/4}/27$ therefore requires a **multi-gap Diophantine correlation bound** on simultaneous exact balances $J_{R-3} = 4^{R-3-p} D_p$ across $\gg N^{1/4}$ distinct gaps, which no single-pass carry or Parseval energy inequality supplies. $\square$

---

### 3.2 Complete Rigorous Weak-Limit Transfer from `GF-557` to $\beta_d$ (`Paper proof` from `Kernel-verified` input)

Because the direct attack on $G_{\mathrm{long}}(N) = o(N^{3/4})$ stalls at the Stage III multi-gap balance barrier above, we execute the brief's transfer directive in full rigor, closing the analytic bridge from the **Kernel-verified** theorems of `NormalityChecker/Phase65HigherDegreeCarry.lean` (`GF-557`) to the variational convolution constants $\beta_d$.

**Kernel-verified black-box input (`Phase65HigherDegreeCarry.lean` lines 1018–1317):**
For $(y, d, K_d, C_f) \in \bigl\{(\sqrt[3]{2}, 3, 3, 116),\ (\rho, 3, 3, 104),\ (\sqrt{2}+\sqrt{3}, 4, 12, 5747)\bigr\}$ (the public theorems `cbrtTwo_interval_lower`, `plastic_interval_lower`, `sqrtTwoAddSqrtThree_interval_lower`, instances of `interval_lower`), writing $S(V) = \mathrm{wordCount}(2, 1, y, 1, V) = |E_V|$ where $E_V = \mathrm{onePositions}(y, V) \subseteq \{1, \dots, V\}$ and $r_j = \mathrm{orderedColumn}(y, d, j) = \#\{(i_1, \dots, i_d) \in E_j^d : i_1 + \dots + i_d = j\}$, every pair of integers $0 \le U \le V$ satisfies
$$K_d (V - U) \le \sum_{j = U + 1}^V r_j + C_f \bigl(1 + S(V)^{d - 1}\bigr). \tag{3.4}$$

**Definition of $\beta_d$ and $\lambda_*(d)$:**
Let $\mathcal{M}_+([0, 1])$ be the cone of finite positive Borel measures on $[0, 1]$, and let $\sigma$ be Lebesgue measure on $[0, 1]$ extended by zero to $[0, d]$. For $\nu \in \mathcal{M}_+([0, 1])$, let $\nu^{*d} := (\Sigma_d)_*(\nu^{\otimes d}) \in \mathcal{M}_+([0, d])$ be the pushforward of the $d$-fold product measure under $\Sigma_d(x_1, \dots, x_d) = x_1 + \dots + x_d$. Define
$$\beta_d := \inf\bigl\{\nu([0, 1])^d : \nu \in \mathcal{M}_+([0, 1]),\ \nu^{*d}\big|_{[0, 1]} \ge \sigma\big|_{[0, 1]}\bigr\},$$
$$\lambda_*(d) := \sup\bigl\{\lambda \ge 0 : \exists\, p \in \mathcal{P}([0, 1]),\ \forall\, 0 \le u < v \le 1,\ p^{*d}((u, v]) \ge \lambda(v - u)\bigr\},$$
where $\mathcal{P}([0, 1]) = \{p \in \mathcal{M}_+([0, 1]) : p([0, 1]) = 1\}$ and $\mu \ge \sigma|_{[0,1]}$ means $\mu(B) \ge \sigma(B)$ for all Borel $B \subseteq [0, 1]$ (equivalently $\int_{[0,d]} \varphi\,d\mu \ge \int_0^1 \varphi(t)\,dt$ for all continuous $\varphi : [0, d] \to [0, \infty)$).

**Theorem 3.2 (Black-box all-interval weak-limit transfer to $\beta_d$, attainment, divisor monotonicity, and reflected zero-loss version — `Paper proof` from `Kernel-verified` input (3.4)).**
Let $d \ge 2$ be an integer, let $a : \mathbb{N}_{\ge 1} \to \{0, 1\}$ have $S(N) = \sum_{i=1}^N a_i$ and $r_j = \#\{(i_1, \dots, i_d) \in \mathbb{N}_{\ge 1}^d : a_{i_1} = \dots = a_{i_d} = 1,\ i_1 + \dots + i_d = j\}$, and suppose there exist reals $K_d > 0$, $C_f \ge 0$, and a sequence $(Z_{(U, V]})_{0 \le U \le V}$ of nonnegative numbers with $Z_{(U, V]} \le Z_{(0, N]}$ for $0 \le U \le V \le N$ such that for all integers $0 \le U \le V$,
$$K_d (V - U - Z_{(U, V]}) \le \sum_{j = U + 1}^V r_j + C_f\bigl(1 + S(V)^{d - 1}\bigr). \tag{3.5}$$
1. *Duality and attainment:* $\lambda_*(d) > 0$, $\beta_d = 1/\lambda_*(d) \ge 1$, and the infimum defining $\beta_d$ (resp. supremum defining $\lambda_*(d)$) is **attained** by an extremal measure $\nu_* \in \mathcal{M}_+([0, 1])$ (resp. $p_* \in \mathcal{P}([0, 1])$). In particular, if every probability measure $p \in \mathcal{P}([0, 1])$ fails $p^{*d} \ge B_d^{-1}\sigma|_{[0,1]}$ for a rational constant $B_d > 0$, then **strict inequality** $\beta_d > B_d$ holds.
2. *Divisor monotonicity:* Whenever $q \mid d$ ($d = h q$ with $h, q \ge 1$), $\beta_d \ge \beta_q$; in particular $\beta_4 \ge \beta_2$.
3. *Positive-orientation transfer ($Z_{(U, V]} \equiv 0$, i.e. (3.4)):* Unconditionally,
   $$\liminf_{N\to\infty} \frac{S(N)}{N^{1/d}} \ge (K_d \beta_d)^{1/d}. \tag{3.6}$$
   Consequently, combining the **Kernel-verified** inequalities (3.4) and `cubic_radical_comparison`, `quartic_radical_comparison` with the **Finite certificate** sector bounds $\beta_3 > 289/250$ and $\beta_4 \ge \beta_2 > 585561/500000$ (`GF-496`) yields with **zero external inputs**:
   $$\liminf_{N\to\infty} \frac{S_{\sqrt[3]{2}}(N)}{N^{1/3}} > \left(\frac{867}{250}\right)^{1/3} > 1.513653, \qquad \liminf_{N\to\infty} \frac{S_{\rho}(N)}{N^{1/3}} > \left(\frac{867}{250}\right)^{1/3} > 1.513653,$$
   $$\liminf_{N\to\infty} \frac{S_{\sqrt{2}+\sqrt{3}}(N)}{N^{1/4}} > \left(\frac{1756683}{125000}\right)^{1/4} > 1.936180.$$
4. *Reflected zero-loss transfer (Q–H eq. (13)):* Along any unbounded sequence $\mathcal{N}$ of cuts satisfying $Z_{(0, N]} = o(N)$ as $N \to \infty$ in $\mathcal{N}$, $\liminf_{N \in \mathcal{N},\, N\to\infty} S(N)/N^{1/d} \ge (K_d \beta_d)^{1/d}$.

*Proof.*
**Step 1 (Equivalence of half-open interval domination and measure domination, including endpoint atoms).**
Suppose $\mu \in \mathcal{M}_+([0, d])$ satisfies $\mu((u, v]) \ge \lambda(v - u)$ for all $0 \le u < v \le 1$. Since the half-open intervals $\{(u, v] : 0 \le u < v \le 1\}$ form a semi-ring generating the Borel $\sigma$-algebra on $(0, 1]$, Carathéodory extension / monotone class (or direct Riemann lower step approximation $\varphi_\varepsilon = \sum_{m=1}^M (\min_{[t_{m-1}, t_m]} \varphi)\mathbf{1}_{(t_{m-1}, t_m]}$ on uniform partitions $t_m = m/M$ of $(0, 1]$) gives $\mu(B \cap (0, 1]) \ge \lambda \sigma(B \cap (0, 1])$ for every Borel $B \subseteq [0, 1]$. Because $\sigma(\{0\}) = 0$ and $\mu(\{0\}) \ge 0$, $\mu(B) = \mu(B \cap \{0\}) + \mu(B \cap (0, 1]) \ge \lambda \sigma(B)$ for all Borel $B \subseteq [0, 1]$ (even if $\mu$ has atoms at $0$ or $1$). The converse is immediate at $B = (u, v]$.

**Step 2 (Weak continuity of $d$-fold convolution, positivity, duality, and attainment).**
Let $\nu_n \Rightarrow \nu$ weakly in $\mathcal{M}_+([0, 1])$, i.e., $\int_{[0,1]} g\,d\nu_n \to \int_{[0,1]} g\,d\nu$ for all $g \in C([0, 1])$. Note $\sup_n \nu_n([0, 1]) = \sup_n \int 1\,d\nu_n < \infty$. By Stone–Weierstrass on the compact cube $[0, 1]^d$, finite linear combinations of tensor products $g_1(x_1)\cdots g_d(x_d)$ ($g_r \in C([0, 1])$) are uniformly dense in $C([0, 1]^d)$. By Fubini's theorem, $\int_{[0,1]^d} \prod_{r=1}^d g_r(x_r)\,d\nu_n^{\otimes d} = \prod_{r=1}^d \int_{[0,1]} g_r\,d\nu_n \to \prod_{r=1}^d \int_{[0,1]} g_r\,d\nu = \int_{[0,1]^d} \prod_{r=1}^d g_r\,d\nu^{\otimes d}$; uniform approximation and $\sup_n \nu_n([0,1])^d < \infty$ extend convergence to all $F \in C([0, 1]^d)$. For any $\varphi \in C([0, d])$, $\varphi \circ \Sigma_d \in C([0, 1]^d)$, so $\int_{[0,d]} \varphi\,d\nu_n^{*d} = \int_{[0,1]^d} (\varphi \circ \Sigma_d)\,d\nu_n^{\otimes d} \to \int_{[0,d]} \varphi\,d\nu^{*d}$. Thus $\nu \mapsto \nu^{*d}$ is weakly continuous.

For the Abel probability density $p_{\mathrm{Abel}}(dt) = \frac{1}{d} t^{1/d - 1}\,dt$ on $(0, 1]$, iterated Beta integrals give $p_{\mathrm{Abel}}^{*d}\big|_{[0, 1]} = \frac{\Gamma(1/d)^d}{d^d \Gamma(1)}\,dt\big|_{[0, 1]} = \Gamma(1 + 1/d)^d \sigma\big|_{[0, 1]}$, so $\lambda_*(d) \ge \Gamma(1 + 1/d)^d > 0$. By $d$-homogeneity $(\alpha p)^{*d} = \alpha^d p^{*d}$ and Step 1, $\nu$ is feasible for $\beta_d$ with mass $M = \nu([0,1]) > 0$ iff $p = \nu/M \in \mathcal{P}([0,1])$ satisfies $p^{*d}|_{[0,1]} \ge M^{-d}\sigma|_{[0,1]}$, yielding $\beta_d = 1/\lambda_*(d) \ge 1$ (since $p^{*d}([0,1]) \le p^{*d}([0,d]) = 1 = \sigma([0,1])$). Choose $p_n \in \mathcal{P}([0, 1])$ with $p_n^{*d}|_{[0,1]} \ge \lambda_n \sigma|_{[0,1]}$ and $\lambda_n \uparrow \lambda_*(d)$. By Prokhorov / Banach–Alaoglu compactness of $\mathcal{P}([0, 1])$, a subsequence $p_{n_k} \Rightarrow p_* \in \mathcal{P}([0, 1])$. To handle endpoint atoms at $0$ or $1$ cleanly without leaking mass from $(1, d]$, take any **closed** interval $[u, v] \subseteq [0, 1]$ ($0 \le u < v \le 1$). By the Portmanteau theorem for closed sets on $[0, d]$ and weak convergence $p_{n_k}^{*d} \Rightarrow p_*^{*d}$,
$$p_*^{*d}([u, v]) \ge \limsup_{k\to\infty} p_{n_k}^{*d}([u, v]) \ge \limsup_{k\to\infty} p_{n_k}^{*d}((u, v]) \ge \lim_{k\to\infty} \lambda_{n_k}(v - u) = \lambda_*(d)(v - u).$$
Now fix any $0 \le u < v \le 1$ and choose $u_m := u + (v - u)/(m + 2) \downarrow u$ ($m \ge 1$), so $u < u_m < v$. Then $[u_m, v] \uparrow (u, v]$ is an increasing union of measurable sets inside $[0, 1]$! By upward continuity of the finite Borel measure $p_*^{*d}$,
$$p_*^{*d}((u, v]) = \lim_{m\to\infty} p_*^{*d}([u_m, v]) \ge \lim_{m\to\infty} \lambda_*(d)(v - u_m) = \lambda_*(d)(v - u).$$
(Observe that $[u_m, v] \subseteq (0, 1]$ never touches $(1, d]$ even when $v = 1$, and never overcounts an atom at $u$!) By Step 1, $p_*$ attains $\lambda_*(d)$, and $\nu_* := \lambda_*(d)^{-1/d} p_*$ attains $\beta_d$.

**Step 3 (Divisor monotonicity).**
Let $d = h q$ ($h, q \ge 1$) and let $\nu_*$ attain $\beta_d$. Put $\eta := \nu_*^{*h}\big|_{[0, 1]} \in \mathcal{M}_+([0, 1])$. Because all summands in $[0, d]$ are **nonnegative**, a sum $y_1 + \dots + y_q \in [0, 1]$ of $y_r \in [0, h]$ can occur *only* if every $y_r \in [0, 1]$ (including boundary hits at $0$ or $1$). Hence for every Borel $B \subseteq [0, 1]$, $\eta^{*q}(B) = (\nu_*^{*h})^{*q}(B) = \nu_*^{*d}(B) \ge \sigma(B)$. Therefore $\eta$ is feasible for $\beta_q$, giving $\beta_q \le \eta([0, 1])^q \le (\nu_*^{*h}([0, h]))^q = (\nu_*([0, 1])^h)^q = \nu_*([0, 1])^d = \beta_d$.

**Step 4 (Empirical lattice-to-continuum weak-limit transfer under (3.5)).**
Let $\mathcal{N}$ be an unbounded sequence of positive integers with $Z_{(0, N]} / N \to 0$ along $\mathcal{N}$ (for (3.4), $\mathcal{N} = \mathbb{N}_{\ge 1}$ and $Z \equiv 0$). Put $\ell := \liminf_{N \in \mathcal{N},\, N\to\infty} S(N)/N^{1/d}$. If $\ell = \infty$, $\ell \ge (K_d \beta_d)^{1/d}$ is trivial; assume $\ell < \infty$ and pass to a subsequence $\mathcal{N}' \subseteq \mathcal{N}$ along which $S(N)/N^{1/d} \to \ell$. Define the empirical measures $\nu_N \in \mathcal{M}_+([0, 1])$ by
$$\nu_N := N^{-1/d} \sum_{i=1}^N a_i\,\delta_{i/N}, \qquad \nu_N([0, 1]) = \frac{S(N)}{N^{1/d}} \to \ell.$$
Since $\sup_{N \in \mathcal{N}'} \nu_N([0, 1]) < \infty$, Helly/Prokhorov compactness on $[0, 1]$ extracts a further subsequence $\mathcal{N}'' \subseteq \mathcal{N}'$ with $\nu_N \Rightarrow \nu \in \mathcal{M}_+([0, 1])$, where $\nu([0, 1]) = \lim \nu_N([0, 1]) = \ell$, and by Step 2, $\nu_N^{*d} \Rightarrow \nu^{*d}$ on $[0, d]$.

For any real $0 \le u < v \le 1$ and $N \in \mathcal{N}''$, consider $(i_1, \dots, i_d) \in \{1, \dots, N\}^d$ with $(i_1 + \dots + i_d)/N \in (u, v]$. Because $v \le 1$, $j := i_1 + \dots + i_d \le v N \le N$ forces every $i_r \le j \le N$ automatically (since each $i_r \ge 1$), so no tuple with sum $j \le \lfloor v N \rfloor$ can use an index $> N$! Moreover, $u < j/N \le v \iff \lfloor u N \rfloor < j \le \lfloor v N \rfloor$ (since $j \in \mathbb{Z}$). Thus we have the **exact lattice identity**:
$$\nu_N^{*d}\bigl((u, v]\bigr) = \frac{1}{N} \sum_{j = \lfloor u N \rfloor + 1}^{\lfloor v N \rfloor} r_j.$$
Applying (3.5) with $U = \lfloor u N \rfloor \le V = \lfloor v N \rfloor \le N$, using $V - U \ge (v - u)N - 1$, $Z_{(U, V]} \le Z_{(0, N]} = o(N)$, and $S(V)^{d-1} \le S(N)^{d-1} = (\ell + o(1))^{d-1} N^{(d-1)/d} = o(N)$, gives for every closed $[u, v] \subseteq [0, 1]$ ($0 \le u < v \le 1$):
$$\nu^{*d}([u, v]) \ge \limsup_{\substack{N \in \mathcal{N}'' \\ N\to\infty}} \nu_N^{*d}([u, v]) \ge \limsup_{\substack{N \in \mathcal{N}'' \\ N\to\infty}} \nu_N^{*d}((u, v]) \ge \lim_{\substack{N \in \mathcal{N}'' \\ N\to\infty}} \left[K_d\left(v - u - \frac{1 + Z_{(0, N]}}{N}\right) - \frac{C_f(1 + S(N)^{d-1})}{N}\right] = K_d(v - u).$$
Repeating the inner closed-interval exhaustion $[u_m, v] \uparrow (u, v]$ ($u_m = u + (v - u)/(m + 2)$) from Step 2 yields $\nu^{*d}((u, v]) \ge K_d(v - u)$ for all $0 \le u < v \le 1$ (valid even at $u = 0$ and $v = 1$, regardless of atoms of $\nu$ at $0$ or $1$). By Step 1, $\tilde{\nu} := K_d^{-1/d}\nu$ satisfies $\tilde{\nu}^{*d}\big|_{[0, 1]} \ge \sigma\big|_{[0, 1]}$, so $\ell^d / K_d = \tilde{\nu}([0, 1])^d \ge \beta_d$, proving $\ell \ge (K_d \beta_d)^{1/d}$. $\square$

#### Mathlib-Ready Lean 4 Formalization Blueprint for Closing `GF-557`'s Measure Step

To formalize Theorem 3.2 in a dedicated module `NormalityChecker/Phase66MeasureTransfer.lean` importing `Phase65HigherDegreeCarry.lean` and `Mathlib.MeasureTheory.Measure.ProbabilityMeasure`:
1. **Work on `ProbabilityMeasure (Set.Icc (0 : ℝ) 1)`** (which in Mathlib already carries `CompactSpace` via Prokhorov/Banach–Alaoglu on compact metrizable spaces, avoiding manual `FiniteMeasure` tightness proofs!). Normalize at each $N$ by $M_N := \max(S(N), 1)$ so $p_N = M_N^{-1}\sum_{i \in E_N} \delta_{i/N}$ is a genuine probability measure when $S(N) > 0$ (irrationality in `Phase65HigherDegreeCarry` already gives $S(N) \ge 1$ eventually via `(K_d N)^{1/d} - C_f`).
2. **Avoid product-measure Stone–Weierstrass boilerplate by iterating binary pushforward** or using `MeasureTheory.ProbabilityMeasure.tendsto_prod` (`Prod.instCompactSpace` + Mathlib's weak convergence of finite products of `ProbabilityMeasure` on second-countable topological spaces!), then push forward along the continuous map `Sigma_d : (Fin d → Icc (0:ℝ) 1) → Icc (0:ℝ) d`.
3. **Closed-set Portmanteau + inner exhaustion:** Apply Mathlib's `ProbabilityMeasure.limsup_measure_closed_le_of_tendsto` directly to `isClosed_Icc` for `[u_m, v] ⊆ [0, 1]`, then `MeasureTheory.tendsto_measure_Union` on `u_m = u + (v - u)/(m + 2)` to obtain `p_*^{*d} (Ioc u v) ≥ (K_d / ℓ^d) * (v - u)`, bypassing boundary-continuity assumptions entirely.
4. **Public interface:** Parameterize the transfer theorem by `(B_d : ℝ)` and a `Prop` hypothesis `StrictSectorBound d B_d : ∀ p : ProbabilityMeasure (Icc (0:ℝ) 1), ¬ (∀ u v, 0 ≤ u → u < v → v ≤ 1 → (v - u) / B_d ≤ convPower d p (Ioc u v))`, so the **Kernel-verified** analytic transfer stays cleanly separated from the **Finite certificate** Phase 55 sector covers (`GF-496`), unless/until the 64-row cubic and 435-leaf quadratic covers are replayed in Lean via rational sum-of-squares/interval certificates.

---

### 3.3 Exact Ridout Dependency Ledger: Positive-Orientation vs. Reflected Claims

| Constant / Family | Digit Observable | Best Known Bound | Needs Ridout (1957)? | Exact Evidence Scope |
|---|---|---|---|---|
| Quadratic `BC-01..04` ($\sqrt{2}, \sqrt{3}, \sqrt{5}, \varphi$) | **Positive orientation** (binary `1`s of $\{x\}$, or `0`s of $2-\sqrt{2}, 2-\varphi$, i.e. `1`s of $\sqrt{2}, \varphi$ via `GF-548` conjugate companion) | $\liminf S_1(N)/\sqrt{N} > (2\cdot \frac{585561}{500000})^{1/2} > 1.530439$; **overshoot** $\limsup (S_1(N) - \sqrt{8N/\pi})/N^{1/4} > 0$ (monic $N^{1/4}/44$, non-monic `GF-554`) | **NO** (Ridout-free, zero external inputs) | `Lean-supported paper proof` + `Finite certificate` (`GF-496`, `GF-542`, `GF-548`, `GF-554`) |
| Quadratic `BC-01, BC-04` ($2-\sqrt{2}, 2-\varphi$) | **Reflected orientation** (**binary `0`s of $\sqrt{2}, \varphi$** = binary `1`s of $2-\sqrt{2}, 2-\varphi$) — **$\liminf$ at $\sqrt{N}$ scale** | $\liminf S_0(N)/\sqrt{N} > (2\cdot \frac{585561}{500000})^{1/2} > 1.530439$ (Candidate P v7 signed interval theorem) | **YES** (`External input`: Ridout 1957 controls deep-gap lengths $R - p = o(p)$) | `External input` + `Paper proof` + `Finite certificate` (`GF-474`, `GF-496`, Candidate P v7); Ridout-free $\sqrt{N}$ floor is elementary (`GF-512`), Ridout-free *sector upgrade* & **$N^{1/4}$ overshoot** remain **`Open`** (`BA-303`) |
| Quadratic `BC-01, BC-04` ($2-\sqrt{2}, 2-\varphi$) | **Reflected post-gap demand $\mathcal{A}(N)$** (`GF-551`, `W1-Q1` Thm B) | $\mathcal{A}(N) \ge (\frac{2}{3} - o(1)) G_{\mathrm{long}}(N)$ unconditionally; upgraded to $(2 - o(1)) G_{\mathrm{long}}(N)$ under Ridout | **$\frac{2}{3}$ is Ridout-free**; **$2$ needs Ridout** (`External input`) | `Paper proof` from `Kernel-verified` `Phase63QuadraticOvershoot` (`GF-551`, `GF-562`) |
| Cubic `BC-05` ($\sqrt[3]{2}$), `BC-06` ($\rho$) | **Positive orientation** (binary `1`s) | $\liminf S_1(N)/N^{1/3} > (867/250)^{1/3} > 1.513653$; effective all-$N$ $S_1(N) \ge (3N)^{1/3} - C_f$ ($C_f = 116, 104$) | **NO** (Ridout-free, zero external inputs) | All-interval bound `Kernel-verified` (`Phase65HigherDegreeCarry.lean`, `GF-557`); transfer Thm 3.2 `Paper proof`; $\beta_3 > 289/250$ `Finite certificate` |
| Quartic `BC-07` ($\sqrt{2}+\sqrt{3}$) | **Positive orientation** (binary `1`s) | $\liminf S_1(N)/N^{1/4} > (1756683/125000)^{1/4} > 1.936180$; effective all-$N$ $S_1(N) \ge (12N)^{1/4} - 5747$ | **NO** (Ridout-free, zero external inputs) | All-interval bound `Kernel-verified` (`Phase65HigherDegreeCarry.lean`, `GF-557`); transfer Thm 3.2 `Paper proof`; $\beta_4 \ge \beta_2 > 585561/500000$ `Finite certificate` |
| Cubic & Quartic `BC-05..07` ($1 - \{x\}$) | **Reflected orientation** (**binary `0`s** of $\sqrt[3]{2}, \rho, \sqrt{2}+\sqrt{3}$) | Same constants $> 1.513653$ ($d=3$) and $> 1.936180$ ($d=4$) via signed interval theorem; Ridout-free all-interval carry bound holds **with zero-carry loss $-K_d Z_I$** ($C_f = 998, 945, 65113$, Q–H (13)) | **YES** (`External input`: Ridout 1957; without Ridout, removing $-K_d Z_I$ is **`Conditional`** on $Z_{(0,N]} = o(N)$, `Open`) | Signed route: `External input` (Candidate P v7 Thms B, D); reflected all-interval with $-K_d Z_I$: `Paper proof` + `Finite certificate` (`GF-562`, Thm 3.2(4)) |

---

## 4. Reproducible Zero-Float Verification Snippet and Next Prioritized Moves

All numerical claims in Theorems 1.1, 2.1, and 3.1 are reproducible in `< 2 s` via pure exact integer arithmetic (`0` floats, `0` `ast.Div`, `0` negative literal powers, `0` `assert` statements; byte-identical under `python -I -B` and `python -I -B -O`):

```python
def req(cond, msg):
    if not cond:
        raise ArithmeticError(msg)

def cbrt_bracket_int(n, scale=10**9):
    target = n * (scale**3)
    lo, hi = 0, (n + 1) * scale
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid**3 <= target: lo = mid
        else: hi = mid - 1
    req(lo**3 < target < (lo + 1)**3, "exact non-cube bracket")
    return lo, lo + 1

# 1. Theorem 1.1 exact integer certificate: liminf W_*(n)/n^(1/3) > 1.981286 for sqrt(2)
S = 10**9
c4_lo, c4_hi = cbrt_bracket_int(4, S)
c16_lo, c16_hi = cbrt_bracket_int(16, S)
c25_lo, c25_hi = cbrt_bracket_int(25, S)
# C_lo = C_lo_num / C_lo_den < C_* < C_hi_num / C_hi_den = C_hi; a_lo = S / c4_hi < 2^(-2/3)
C_lo_num, C_lo_den = c25_lo + c16_lo, c16_hi + c4_hi
C_hi_num, C_hi_den = c25_hi + c16_hi, c16_lo + c4_lo
E_num, E_den = 1981286, 1000000
# M_up = ((2/3) ell0^3 - 4) / (a_lo ell0^2) = M_num / M_den
M_num = (2 * (E_num**3) - 12 * (E_den**3)) * c4_hi
M_den = 3 * E_den * S * (E_num**2)
req(M_num > 0 and C_lo_num > C_lo_den, "positive M_up and C_lo > 1")
# Monotonicity g'(M_up) > 0: C_hi * ell0 > 2 * (C_lo - 1) * a_lo * M_up
req(C_hi_num * E_num * C_lo_den * c4_hi * M_den >
    2 * (C_lo_num - C_lo_den) * S * M_num * C_hi_den * E_den, "g'(M_up) > 0")
# Strict contradiction g(M_up) < 12/5:
lhs_1 = 5 * C_hi_num * (E_num**2) * M_num * C_lo_den * c4_hi * M_den
lhs_2 = 5 * (C_lo_num - C_lo_den) * S * E_num * (M_num**2) * C_hi_den * E_den
rhs_12_5 = 12 * C_hi_den * C_lo_den * (E_den**2) * c4_hi * (M_den**2)
req(lhs_1 - lhs_2 < rhs_12_5, "Theorem 1.1 certificate g(M_up) < 12/5")

# 2. Theorem 2.1 even-jump dichotomy at BA-297 anchors
def count_even_paths(c, A, m, pm, steps):
    qm = 3**m
    Fm = A * qm * qm - c * pm * qm - pm * pm
    cur = [(pm, 2 * pm + c * qm, Fm, qm)]
    out = []
    for s in range(1, steps + 1):
        nxt = []
        for p, B, R, q in cur:
            for h in ((0,) if s == 1 else (-2, 0, 2)):
                F = R + h * q
                if 0 < F <= B:
                    if 9 * F < 3 * B + 1: d = 0
                    elif 9 * F > 6 * B + 4: d = 2
                    else: continue
                    nxt.append((3 * p + d, 3 * B + 2 * d, 9 * F - 3 * B * d - d * d, 3 * q))
        cur = nxt
        out.append(len(cur))
    return out

req(count_even_paths(-1, 1, 8, 10615, 5) == [1, 1, 1, 1, 0], "phi even-jump collapse at cut 12")
req(count_even_paths(0, 2, 9, 27835, 34)[-1] == 696, "sqrt2 696 even-jump survivors at cut 42")

# 3. Theorem 3.1 dyadic spike-cycle exact formulas
for h in (1, 2, 3, 5):
    L = 2**h
    T = [2**(j + 1) for j in range(1, h + 1)] + [2]
    Tp = [2] + T[:-1]
    r = [2 * Tp[j] - T[j] for j in range(h + 1)]
    req(sum(x - 2 for x in r) == 4 * L - 4 - 2 * h, "spike net")
    req(sum(max(0, x - 2) for x in r) == 4 * L - 4, "spike excess")
    req(sum(abs(t - 2) for t in T) == 4 * (L - 1) - 2 * h, "spike L1")
    req(3 * sum((t - 2)**2 for t in T) == 16 * (L**2 - 1) - 48 * (L - 1) + 12 * h, "spike L2")
print("ALL_PHASE66_Q_CHECKS_PASSED")
```

### Prioritized Next Mathematical Obligations

1. **Formalize Theorem 3.2 in Lean 4 (`Phase66MeasureTransfer.lean`):** Follow the `ProbabilityMeasure (Set.Icc (0:ℝ) 1)` blueprint in §3.2 to upgrade `GF-557`'s analytic transfer from `Paper proof` to `Kernel-verified` (leaving only the explicit `StrictSectorBound` rational covers as `Finite certificate` parameters).
2. **Exploit the upper cutoff $F(x, y, z) = x + \frac{y+z}{2} \le 1$ in Theorem 1.1:** Incorporate the disjoint cutoff sector $(1/2, 1]^3$ (where $F > 1$ kills *both* rotations) coupled with lower tail constraints $F_* \Lambda((c, 1]) \ge 4(1-c)$ to push the unconditional $\sqrt{2}$ balanced-ternary constant from $> 1.981286$ across $2.00$ toward the Abel constant $\approx 2.24$.
3. **Multi-gap Diophantine correlation for `OB-01` ($2 - \sqrt{2}, 2 - \varphi$):** Attack simultaneous exact balances $J_{R-3} = 4^{R-3-p} D_p$ across pairs of nearby passing gaps $(p_1, R_1), (p_2, R_2)$ using quadratic norm transport $D_{p_2} = 4^{p_2 - p_1} D_{p_1} + \dots$ to obtain the first non-trivial upper bound on $G_{\mathrm{long}}(N)$ without Ridout.
4. **Cross-scale cancellation in (1.9) for `OB-02`:** Test whether combining the binary convolution reduction (1.9) on $\eta_i \in \{0, 1\}$ with Q2's mod-2/mod-4 carries $U_k$ restricts dense switching ($W_*(n) \asymp n$) on true initialized prefixes of $\sqrt{2}$ and $\varphi$.
