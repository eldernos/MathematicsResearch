# Phase 64 Wave I · Team WC (Protected Unconstrained Classical-Constant Wildcard, Neon)

**Unconditional Exact Carry-Cycle Duality, $d!$-Tuple Density, Self-Similarity Fourier Bounds, and Fourth-Root Overshoots for Higher-Degree and Non-Monic Classical Algebraic Constants (`BC-01`–`BC-07`)**

- **Branch & Base:** `research/phase-64-classical-digit-laws` (worktree `C:\Users\chaos\MathematicsResearch-phase64`, base commit `eb07a77d`).
- **Disjoint Deliverables:**
  - `notes/phase64/w1-wc-wildcard-neon.md` (this paper note)
  - `scripts/phase64_w1_wc_wildcard_neon.py` (exact zero-float verifier; §7 receipt)
- **External Inputs:** **Zero external inputs** across all four theorems (no Ridout, no Roth, no Subspace Theorem, no unrefereed preprints). Published theorems (BBCP 2004, Rivoal 2008, Kaneko 2010/2012, Adamczewski–Faverjon 2012, Bugeaud 2012, Vandehey 2018, Dubickas 2019, Clokie et al. 2020/2022) appear solely for literature comparison in §5.
- **Evidence & Scope Discipline:** All four theorems below are `Paper proof` backed by an exact zero-float `Finite certificate` (`7,476` checks, `0` failures, identical dual-mode `-I -B` and `-I -B -O` replays). Finite digit prefixes and bounded scans are `Finite certificate`s only and never prove asymptotic statements. **Global priority remains `Open`** pending a human MathSciNet/zbMATH forward-citation search, and **cross-provider AI review is not independent human peer review**. No permanent benchmark status in `BC-01`–`BC-50` or `OB-01`–`OB-28` changes here (all counts remain density zero, $O(N^{1/d})$ vs. linear $N$, so normality and $D^+ < 1$ remain `Open`).

---

## 0. Executive Summary & Headline Classical-Constant Results

Every published lower bound for the binary 1-bit count $C_1(N; \alpha)$ or base-$b$ nonzero-digit count $A_b(N; \alpha)$ of a degree-$d$ algebraic irrational ($d \ge 3$) — Bailey–Borwein–Crandall–Pomerance (2004), Rivoal (2008), Adamczewski–Faverjon (2012), and Bugeaud (2012, Thm 8.5 + Ridout) — yields a leading coefficient $\le 1$ in binary (in fact decaying to $0$ or bounded by $1$ as $d \to \infty$) and decaying like $O(1/b)$ as the base $b \to \infty$. Likewise, for non-monic binary class-S quadratics $a y^2 + B y = C$, Phase 59/60 (`GF-518`, `GF-527`) found an unresolved crossover where Rivoal (2008) beat `Phase59NonMonicQuadratic` on all sturdy leads $a \in \{7, 15, 21, 31, 45, 63, \dots\}$ (linear $1/\mathrm{swm}_2(a)$ loss vs. Rivoal's $1/\sqrt{w_2(a)}$).

We resolve **all three limitations simultaneously** with **zero external inputs** by exploiting two new elementary mechanisms:
1. **$d!$-Collision Carry-Reduction Duality & Bounded Zero-Log Shift-Monotone Potential (Theorem 1):** Off at most $d\, S(N)^{d-1} = o(N)$ diagonal/lower-degree columns, every ordered $d$-tuple convolution $r_m^{(d)}$ (and every base-$b$ digit-product convolution $c_m^{(d)}$) is divisible by $d!$. Unrolling the carry recurrence modulo $b^L - 1$ reduces the exact minimum carry-cycle density to $\rho_b^{\mathrm{sum}}(u) := \min_{1 \le r < u} \text{mean base-}b\text{ digit of } r/u$ for $u = a \cdot d! / \gcd(b^\infty, a \cdot d!)$. A six-line infimum-path potential $\delta : \mathbb{Z}_{\ge 1} \to [-(u-1)\rho_b^{\mathrm{sum}}(u), 0]$ eliminates all $\log N$ error factors, obeys exact shift monotonicity $\delta(\tau + u) \ge \delta(\tau)$, and **universally retains $\frac{1}{2}$ of every collision excess $(r_m^{(d)} - d!)_+$** for **every** odd $u \ge 1$ and **every** degree $d \ge 2$. In general base $b \ge 2$, a two-line Log-Bernoulli carry bound gives a uniform positive lower density $K_b^{\mathrm{Ber}}(a, d) \to (d-1)!$ as $b \to \infty$ (no $1/b$ decay!).
2. **$d$-Fold Dirichlet–Abel Induction & Self-Similarity Fourier Bootstrap (Theorem 2):** An elementary $d$-fold Stieltjes induction generalizes Dubickas (2019)'s $d=2$ sumset bound to all $d \ge 2$ with sharp factor $1/\Gamma(1 + 1/d)$. Simultaneously, a self-similarity rescaling on $\mathcal{P}([0, 1])$ yields $F(x) \ge x^{1/d}$ at the extremal $d$-fold convolution constant $\lambda_*(d) = 1/\beta_d$; integrating $\mathbb{E}[\cos(2\pi X - \phi)]$ by parts proves **strictly $\beta_d > 1$ for every $d \ge 2$** (zero-float certified $\beta_3 > 51/50$, $\beta_4 > 33/32$, $\beta_5 > 28/27$, $\beta_6 > 26/25$, plus a 4-line closed-form proof of $\beta_3 \ge 125/124$).

### Headline Table on Actual Classical Benchmark Constants (`BC-01`–`BC-07`, Zero External Inputs)

| Constant (ID) | Base $b$ & Observable | Prior Best Published / Repo Baseline | **New Unconditional Bound (Zero External Inputs)** | Gain Factor |
| :--- | :--- | :--- | :--- | :--- |
| **$\sqrt[3]{2}$ (`BC-05`) & Plastic $\rho$ (`BC-06`)** | Base 2, digit `1` $C_1(N)$ | A–F (2012): $0.5503\,N^{1/3}$; BBCP+Ridout: $0.7937\,N^{1/3}$; Rivoal (2008) / Bugeaud+Ridout: $1.0000\,N^{1/3}$ | Effective: $\ge 3^{1/3} N^{1/3} - O(N^{2/9}) \approx \mathbf{1.4422\,N^{1/3}}$; Eventual ($\beta_3 > \frac{51}{50}$): $> \mathbf{1.4518\,N^{1/3}}$; Limsup: $\ge \frac{3^{1/3}}{\Gamma(4/3)} \approx \mathbf{1.6151\,N^{1/3}}$ | **1.45×–1.61× Rivoal/Bugeaud**, **2.64×–2.93× A–F** |
| **$\sqrt[3]{2}$ (`BC-05`) & Plastic $\rho$ (`BC-06`)** | Base 3, nonzero $A_3(N)$ | A–F (2012): $0.2752\,N^{1/3}$; Bugeaud+Ridout: $0.5000\,N^{1/3}$ | Eventual: $\ge \mathbf{1.3250\,N^{1/3}}$; Limsup: $\ge \mathbf{1.4838\,N^{1/3}}$ | **4.82×–5.39× A–F**, **2.65×–2.97× Bugeaud+Ridout** |
| **$\sqrt[3]{2}$ (`BC-05`) & Plastic $\rho$ (`BC-06`)** | Base 10, nonzero $A_{10}(N)$ & digit sum $\Sigma_{10}(N)$ | A–F (2012): $0.06115\,N^{1/3}$; Bugeaud+Ridout: $0.1111\,N^{1/3}$ | $A_{10}$: ev. $\ge \mathbf{1.2156\,N^{1/3}}$, limsup $\ge \mathbf{1.3613\,N^{1/3}}$; $\Sigma_{10}$: ev. $> \mathbf{2.638\,N^{1/3}}$, limsup $\ge \mathbf{2.9348\,N^{1/3}}$ | **19.88×–22.26× A–F**, **10.94×–12.25× Bugeaud+Ridout** |
| **$\sqrt{2} + \sqrt{3}$ (`BC-07`)** | Base 2, digit `1` $C_1(N)$ | A–F (2012): $0.5946\,N^{1/4}$; BBCP+Ridout: $0.8409\,N^{1/4}$; Rivoal / Bugeaud+Ridout: $1.0000\,N^{1/4}$ | Effective: $\ge 12^{1/4} N^{1/4} - O(N^{3/16}) \approx \mathbf{1.8612\,N^{1/4}}$; Eventual ($\beta_4 > \frac{33}{32}$): $> \mathbf{1.8755\,N^{1/4}}$; Limsup: $\ge \frac{12^{1/4}}{\Gamma(5/4)} \approx \mathbf{2.0534\,N^{1/4}}$ | **1.88×–2.05× Rivoal/Bugeaud**, **3.15×–3.45× A–F** |
| **$\sqrt{2} + \sqrt{3}$ (`BC-07`)** | Base 10, nonzero $A_{10}(N)$ | A–F (2012): $0.06607\,N^{1/4}$; Bugeaud+Ridout: $0.1111\,N^{1/4}$ | Eventual: $\ge \mathbf{1.5375\,N^{1/4}}$; Limsup: $\ge \mathbf{1.6963\,N^{1/4}}$ | **23.27×–25.67× A–F**, **13.84×–15.27× Bugeaud+Ridout** |
| **$\sqrt{2}$ (`BC-01`), $\sqrt{3}$ (`BC-02`), $\sqrt{5}$ (`BC-03`), $\varphi$ (`BC-04`)** | Base 3 & Base 10 digit sums $\Sigma_b(N)$ | Distinct observable from `GF-512`'s nonzero count ($C_1+C_2 > 1.0724\sqrt{N}$ in base 3, $A_{10} > 1.3375\sqrt{N}$ in base 10) | Base 3: $C_1 + 2 C_2 > \sqrt{\frac{23}{10}}\sqrt{N} \approx \mathbf{1.5166\sqrt{N}}$ (ev.), limsup $\ge \mathbf{\sqrt{8/\pi} \approx 1.5958}$; Base 10: $\Sigma_{10} > \mathbf{4.5497\sqrt{N}}$ (ev.), limsup $\ge \mathbf{4.7873}$ | **New weighted digit-sum law** ($\sqrt{2(b-1)}$ growth in even $b$) |
| **$1/\sqrt{3}$ (`BC-02`$^{-1}$), $1/\sqrt{5}$ (`BC-03`$^{-1}$), $1/\sqrt{11}$, $1/\sqrt{13}$, ...** | Base 2, digit `1` $C_1(N)$ | Rivoal (2008): $0.7071\sqrt{N}$ ($a=3,5$), $0.5774\sqrt{N}$ ($a=11,13$); `GF-518`: $0.7583\sqrt{N}$ ev., $0.7979\sqrt{N}$ limsup + $N^{1/10}/960$ | Effective: $\ge \mathbf{1.0000\sqrt{N}}$; Eventual (`GF-500`): $> \mathbf{1.0724\sqrt{N}}$; **Fourth-root overshoot (Thm 4):** $C_1(N) > \mathbf{\frac{2}{\sqrt{\pi}}\sqrt{N} + \frac{N^{1/4}}{500}}$ i.o. | **$\sqrt{2}\times$ over `GF-518`**, **$N^{1/10} \to N^{1/4}$**, closes **63/63 Rivoal crossovers** |
| **$1/\sqrt{7}$, $1/\sqrt{15}$, ALL sturdy $a = 2^j - 1$** | Base 2, digit `1` $C_1(N)$ | Rivoal (2008): $1/\sqrt{w_2(a)}\sqrt{N}$ (beat `GF-518` on all 16 sturdy $a \le 63$) | Effective: $\ge \sqrt{2/w_2(a)}\sqrt{N}$; Eventual: $> \sqrt{23/(10\,w_2(a))}\sqrt{N}$; **Overshoot (Thm 4):** $> \sqrt{8\rho_2(a_\perp)/\pi}\sqrt{N} + c(a) N^{1/4}$ i.o. ($1/\sqrt{7}$: $\frac{N^{1/4}}{7000}$; $1/\sqrt{15}$: $\frac{N^{1/4}}{10^5}$) | **Uniformly beats Rivoal by $\ge \sqrt{2}$ (eff.), $\ge 1.5166$ (ev.), $\ge 1.5958$ + $N^{1/4}$ (i.o.) for EVERY $a \ge 1$!** |
| **$\sqrt[d]{m}$ ($d \to \infty$, any $b \ge 2$)** | Base $b$, $A_b(N)$ | Binary $\le 1$; Base $b$: $O(1/b)$ | $K_b^{\mathrm{Ber}}(1, d)^{1/d} \ge \left(\frac{d! \log b}{\log(1+(b-1)^d u_{b,d})}\right)^{1/d} \sim \mathbf{\frac{d}{e}}$ (uniform in $b \to \infty$!) | **$\Theta(b \cdot d)$ asymptotic gain** |

---

## 1. Theorem 1 — Exact Carry-Reduction Duality, Bounded Shift-Monotone Potential, and All-Interval $d$-Tuple Density

### 1.1 Setup and Exact Carry Identity

Let $b \ge 2$ and $d \ge 2$ be integers, and let $y \in (0, 1)$ be an **irrational** real number solving a class-S integer polynomial equation
$$a y^d + \sum_{r=1}^{d-1} B_r y^r = C, \qquad a \in \mathbb{Z}_{\ge 1},\quad B_1, \dots, B_{d-1} \in \mathbb{Z}_{\ge 0},\quad C \in \mathbb{Z}_{\ge 1}. \tag{1.1}$$
Write the base-$b$ expansion $y = \sum_{k=1}^{\infty} d_k b^{-k}$ ($d_k \in \{0, 1, \dots, b - 1\}$), support $E := \{k \ge 1 : d_k \ne 0\}$, nonzero-digit count $A_b(N) := |E \cap [1, N]|$, and digit sum $\Sigma_b(N) := \sum_{k=1}^N d_k$ (for $b = 2$, $A_2(N) = \Sigma_2(N) = C_1(N) =: S(N)$). For each $1 \le r \le d$ and $m \ge 1$, define the ordered $r$-fold digit-product and support convolutions
$$c_m^{(r)} := \sum_{\substack{i_1 + \dots + i_r = m \\ i_1, \dots, i_r \ge 1}} d_{i_1} \cdots d_{i_r}, \qquad r_m^{(r)} := \sum_{\substack{i_1 + \dots + i_r = m \\ i_1, \dots, i_r \in E}} 1,$$
and put $R_m := a\, c_m^{(d)} + \sum_{r=1}^{d-1} B_r c_m^{(r)}$. Define the integer carry sequence $(T_m)_{m \ge 0}$ by
$$T_0 := C, \qquad T_m := b T_{m-1} - R_m \qquad (m \ge 1). \tag{1.2}$$

**Lemma 1.1 (Exact Carry Positivity and Upper Bound).** *For every $m \ge 0$, $T_m \in \mathbb{Z}$ satisfies*
$$1 \ \le\ T_m \ \le\ M_f + a (b - 1)^d A_b(m)^{d-1} + \sum_{r=1}^{d-1} B_r (b - 1)^r A_b(m)^{r-1}, \tag{1.3}$$
*where $M_f := a d + \sum_{r=1}^{d-1} r B_r$.*

*Proof.* Set $f(t) := a t^d + \sum_{r=1}^{d-1} B_r t^r$ and $P_m := \sum_{k=1}^m d_k b^{-k}$, so $0 \le P_m < y < 1$ and $0 < y - P_m < b^{-m}$ (strict positivity by irrationality of $y$). For each $1 \le r \le d$, expanding $P_m^r = \sum_{s=r}^{rm} c_s^{(r, \le m)} b^{-s}$ gives $c_s^{(r, \le m)} = c_s^{(r)}$ for all $s \le m$ (since $i_1, \dots, i_r \ge 1$ and $\sum i_j = s \le m$ forces every $i_j \le m$). Induction on (1.2) yields
$$T_m = b^m\left(C - \sum_{s=1}^m R_s b^{-s}\right) = b^m\left(f(y) - f(P_m)\right) + a \sum_{s > m} c_s^{(d, \le m)} b^{m - s} + \sum_{r=1}^{d-1} B_r \sum_{s > m} c_s^{(r, \le m)} b^{m - s}.$$
Because $a \ge 1, B_r \ge 0$, $f$ is strictly increasing on $[0, 1]$, so $f(y) - f(P_m) > 0$; all tail sums are nonnegative; hence $T_m > 0$, and $T_m \in \mathbb{Z}$ gives $T_m \ge 1$. For the upper bound, $b^m(f(y) - f(P_m)) \le b^m f'(1)(y - P_m) < f'(1) = M_f$. In each tail sum, fixing $(i_1, \dots, i_{r-1}) \in (E \cap [1, m])^{r-1}$ (at most $A_b(m)^{r-1}$ choices), the remaining coordinate $i_r > m - (i_1 + \dots + i_{r-1})$ contributes $\sum_{t \ge 1} (b - 1) b^{-t} = 1$, while $d_{i_1} \cdots d_{i_{r-1}} \le (b - 1)^{r-1}$ (bounding $d_{i_r} \le b - 1$ gives total $(b - 1)^r \cdot \frac{1}{b - 1} = (b - 1)^{r-1}$, and trivially $\le (b - 1)^r$). This proves (1.3). $\square$

### 1.2 Carry-Reduction Lemma Modulo $b^L - 1$ and Exact Cycle Density

For any integer $b \ge 2$ and any integer $u \ge 1$ with $\gcd(u, b) = 1$, define
$$\rho_b^{\mathrm{sum}}(u) := \begin{cases} b - 1 & \text{if } u = 1, \\ \displaystyle\min_{1 \le r < u} \frac{s_b\!\left(\frac{(b^{\mathrm{ord}_u(b)} - 1)\, r}{u}\right)}{\mathrm{ord}_u(b)} & \text{if } u > 1, \end{cases}$$
where $s_b(n)$ is the base-$b$ sum of digits of $n$. For $b = 2$, write $\rho_2(u) := \rho_2^{\mathrm{sum}}(u)$ and $w_2(n) := s_2(n)$.

**Lemma 1.2 (Carry-Reduction Lemma mod $(b^L - 1)$ & Exact Cycle Mean).**
1. *Let $b \ge 2$, $L \ge 1$, and $N = \sum_{m=1}^L w_m b^{L - m} > 0$ with $w_m \in \mathbb{Z}_{\ge 0}$. Let $N_0 \in \{1, 2, \dots, b^L - 1\}$ be the unique representative satisfying $N \equiv N_0 \pmod{b^L - 1}$. Then*
   $$\sum_{m=1}^{L} w_m \ \ge\ s_b(N_0).$$
2. *Let $\gcd(u, b) = 1$. Every closed carry cycle $\tau_0, \tau_1, \dots, \tau_L \in \mathbb{Z}_{\ge 1}$ with $\tau_L = \tau_0$ and $\tau_m = b \tau_{m-1} - u w_m$ ($w_m \in \mathbb{Z}_{\ge 0}$) satisfies*
   $$\frac{1}{L}\sum_{m=1}^{L} w_m \ =\ \frac{b - 1}{u L}\sum_{m=1}^{L} \tau_{m-1} \ \ge\ \rho_b^{\mathrm{sum}}(u),$$
   *and equality is attained by the periodic cycle of the minimizing residue $r/u$.*
3. *For $b = 2$ and every odd $u \ge 1$,*
   $$\rho_2(u) \ \ge\ \max\!\left(\frac{1}{w_2(u)},\; \frac{1}{\log_2(1 + u)}\right),$$
   *and whenever $-1 \in \langle 2 \rangle \bmod u$ (including $u \in \{3, 5, 9, 11, 13, 17, 19, \dots\}$, prime density $17/24$), $\rho_2(u) = \frac{1}{2}$ exactly.*

*Proof.*
1. Initialize bins $c_0, \dots, c_{L-1} \in \mathbb{Z}_{\ge 0}$ with $c_{L - m} = w_m$ (total weight $W := \sum c_j = \sum w_m$ and cyclic value $V(c) := \sum_{j=0}^{L-1} c_j b^j = N > 0$). Repeatedly apply the merge move: whenever some $c_j \ge b$, replace $c_j \mapsto c_j - b$ and $c_{(j + 1) \bmod L} \mapsto c_{(j + 1) \bmod L} + 1$. Each move decreases $\sum c_j$ by $b - 1 > 0$, preserves $\sum c_j > 0$ (hence $V(c) > 0$), and preserves $V(c) \bmod (b^L - 1)$ because $b \cdot b^j \equiv b^{(j+1) \bmod L} \pmod{b^L - 1}$. Since $\sum c_j \in \mathbb{Z}_{\ge 1}$ strictly decreases, the process terminates in finitely many steps at a vector $c^*$ with $0 \le c^*_j \le b - 1$ for all $j$, $1 \le V(c^*) \le b^L - 1$, and $V(c^*) \equiv N \equiv N_0 \pmod{b^L - 1}$. By uniqueness of the representative in $\{1, \dots, b^L - 1\}$, $V(c^*) = N_0$, so $c^*$ is the canonical base-$b$ expansion of $N_0$. Hence $\sum_{m=1}^L w_m = W \ge \sum c^*_j = s_b(N_0)$.
2. Summing $\tau_m = b \tau_{m-1} - u w_m$ over $m = 1, \dots, L$ with $\tau_L = \tau_0$ yields $(b - 1)\sum \tau_{m-1} = u \sum w_m$. Unrolling the recurrence yields $u N = (b^L - 1)\tau_0$, where $N := \sum_{m=1}^L w_m b^{L-m} > 0$. Write $\tau_0 = q u + r$ with $q \in \mathbb{Z}_{\ge 0}$ and $0 \le r < u$.
   - If $r = 0$, then $q \ge 1$ and $N = q(b^L - 1) \equiv b^L - 1 \pmod{b^L - 1}$, so part (1) gives $\sum w_m \ge s_b(b^L - 1) = (b - 1)L \ge \rho_b^{\mathrm{sum}}(u)\, L$.
   - If $1 \le r < u$, then $u \mid (b^L - 1)r$, so $N_0 := \frac{(b^L - 1)r}{u} \in \{1, \dots, b^L - 2\}$ satisfies $N = q(b^L - 1) + N_0 \equiv N_0 \pmod{b^L - 1}$. Letting $P := \mathrm{ord}_{u / \gcd(u, r)}(b)$, we have $P \mid L$ and the $L$-digit base-$b$ expansion of $N_0$ consists of $L / P$ exact copies of the minimal period of $r / u$, hence $s_b(N_0) / L = s_b\!\left(\frac{(b^{\mathrm{ord}_u(b)} - 1)r}{u}\right) / \mathrm{ord}_u(b) \ge \rho_b^{\mathrm{sum}}(u)$. Part (1) gives $\sum w_m \ge s_b(N_0) \ge \rho_b^{\mathrm{sum}}(u)\, L$.
   Equality is attained by taking $\tau_0 = r$ (the minimizing residue) and $w_m = \lfloor b \tau_{m-1} / u \rfloor \in \{0, \dots, b - 1\}$.
3. For $b = 2$ and any $1 \le r < u$ with $L = \mathrm{ord}_u(2)$ and $N_0 = (2^L - 1)r/u$:
   - **Popcount bound:** By submultiplicativity of binary popcount and part (1) at $N = (2^L - 1)r$,
     $$w_2(u)\, w_2(N_0) \ \ge\ w_2(u N_0) = w_2\!\left((2^L - 1)r\right) \ \ge\ w_2(2^L - 1) = L \implies \frac{w_2(N_0)}{L} \ge \frac{1}{w_2(u)}.$$
   - **Bernoulli log bound:** On any closed cycle $\tau_m = 2 \tau_{m-1} - u k_m \ge 1$, every step satisfies $\frac{2\tau_{m-1}}{\tau_m} = 1 + \frac{u k_m}{\tau_m} \le 1 + u k_m \le (1 + u)^{k_m}$ (Bernoulli's inequality). Multiplying over $m = 1, \dots, L$ gives $2^L \le (1 + u)^{\sum k_m}$, so $\frac{1}{L}\sum k_m \ge \frac{1}{\log_2(1 + u)}$. Applying this to the minimizing cycle gives $\rho_2(u) \ge \frac{1}{\log_2(1 + u)}$.
   - **$-1 \in \langle 2 \rangle \bmod u$:** If $2^h \equiv -1 \pmod{u}$ with $2h = \mathrm{ord}_u(2)$, then for every $1 \le r < u$ the shifted remainder satisfies $\{2^h (r/u)\} = 1 - \{r/u\}$, so the $2h$-bit period of $r/u$ satisfies $b_{j + h} = 1 - b_j$ for all $1 \le j \le h$, giving exact binary 1-density $h / (2h) = 1/2$ for every $1 \le r < u$. $\square$

### 1.3 Bounded Zero-Log Shift-Monotone Potential and Universal $\frac{1}{2}$ Excess Retention

**Lemma 1.3 (Bounded Shift-Monotone Potential & Universal Excess Retention).** *Fix $b \ge 2$ and $u \ge 1$ with $\gcd(u, b) = 1$, and put $\rho := \rho_b^{\mathrm{sum}}(u)$. Let $G_{b, u}$ be the directed graph on $\mathbb{Z}_{\ge 1}$ with edges $\tau \to \tau' = b\tau - u w$ ($w \in \mathbb{Z}_{\ge 0}$, $\tau' \ge 1$) of edge weight $W(\tau \to \tau') := \frac{(b - 1)\tau}{u} - \rho$. Define*
$$\delta(\tau) := \inf \left\{ W(P) : P \text{ is a finite directed path in } G_{b, u} \text{ ending at } \tau \right\} \qquad (\tau \in \mathbb{Z}_{\ge 1}).$$
*Then:*
1. *(Boundedness):* $-(u - 1)\rho \le \delta(\tau) \le 0$ for every $\tau \ge 1$.
2. *(Zero-log potential inequality):* For every edge $\tau \to \tau'$ in $G_{b, u}$,
   $$\frac{(b - 1)\tau}{u} + \delta(\tau) - \delta(\tau') \ \ge\ \rho.$$
3. *(Exact shift monotonicity):* $\delta(\tau + u) \ge \delta(\tau)$ for every $\tau \ge 1$.
4. *(Universal $\frac{1}{2}$ excess retention in binary):* When $b = 2$ (for every odd $u \ge 1$), every edge $\tau \to \tau' = 2\tau - u k \ge 1$ ($k \in \mathbb{Z}_{\ge 0}$) satisfies
   $$\frac{\tau}{u} + \delta(\tau) - \delta(\tau') \ \ge\ \rho_2(u) + \frac{1}{2}(k - 1)_+. \tag{1.4}$$

*Proof.*
1. By Lemma 1.2(2), every directed cycle in $G_{b, u}$ has weight $\ge 0$. Given any finite directed path $P$, deleting cycles yields a simple path $P'$ with $W(P) \ge W(P')$. Every edge of $P'$ starting at $\tau \ge u$ has weight $\frac{(b-1)\tau}{u} - \rho \ge (b - 1) - \rho \ge 0$ (since every base-$b$ digit is $\le b - 1$). Every edge starting at $\tau \in \{1, \dots, u - 1\}$ has weight $\ge -\rho$, and because $P'$ is simple there are at most $u - 1$ such edges. Hence $W(P) \ge -(u - 1)\rho$. The empty path at $\tau$ has weight $0$, giving $-(u - 1)\rho \le \delta(\tau) \le 0$.
2. Appending $\tau \to \tau'$ to any path ending at $\tau$ gives $\delta(\tau') \le \delta(\tau) + \frac{(b-1)\tau}{u} - \rho$.
3. Every nonempty path ending at $\tau + u$ has final edge $v \to \tau + u$ with $b v - u w = \tau + u$. Setting $w' := w + 1 \ge 1$ gives $b v - u w' = \tau \ge 1$, so $v \to \tau$ is also a valid edge in $G_{b, u}$ with the **exact same** starting vertex $v$ and **identical** weight $\frac{(b-1)v}{u} - \rho$. Replacing the final edge produces a path ending at $\tau$ of identical weight (and the empty path has weight $0$ at both vertices). Taking infima yields $\delta(\tau) \le \delta(\tau + u)$.
4. Let $b = 2$ and $\tau \to \tau' = 2\tau - u k \ge 1$. If $k \in \{0, 1\}$, (1.4) is part (2). If $k \ge 2$, write $k = 2j + r$ with $j = \lfloor k/2 \rfloor \ge 1$ and $r \in \{0, 1\}$, and set $\tau^* := \tau - u j$. Then $2\tau^* - u r = 2\tau - u k = \tau' \ge 1$, so $\tau^* \in \mathbb{Z}_{\ge 1}$ and $\tau^* \to \tau'$ is a valid edge in $G_{2, u}$. By part (2) on $\tau^* \to \tau'$ and repeated part (3) ($\delta(\tau) = \delta(\tau^* + u j) \ge \delta(\tau^*)$):
   $$\frac{\tau}{u} + \delta(\tau) - \delta(\tau') \ =\ \frac{\tau - \tau^*}{u} + \left(\delta(\tau) - \delta(\tau^*)\right) + \left(\frac{\tau^*}{u} + \delta(\tau^*) - \delta(\tau')\right) \ \ge\ j + 0 + \rho_2(u) \ \ge\ \rho_2(u) + \frac{k - 1}{2}. \quad \square$$

### 1.4 Main All-Interval $d$-Tuple Density Theorem

**Theorem 1 (All-Interval Carry-Density Theorem — Zero External Inputs).** *Let $y \in (0, 1)$ be an irrational root of (1.1) in base $b \ge 2$. Write $a \cdot d! = g \cdot u$ where $g := \gcd(b^\infty, a \cdot d!)$ and $\gcd(u, b) = 1$, and put*
$$K_b^{\mathrm{sum}}(a, d) := d! \cdot \rho_b^{\mathrm{sum}}(u), \qquad K_b^{\mathrm{Ber}}(a, d) := \frac{d! \log b}{\log\!\left(1 + (b - 1)^d u\right)}.$$
*(For $b = 2$, write $K(a, d) := K_2^{\mathrm{sum}}(a, d) = d! \cdot \rho_2(\mathrm{odd}(a \cdot d!))$.) Then there exist effective constants $C_f, C'_f > 0$ depending only on $(b, a, d, B_1, \dots, B_{d-1}, C)$ such that for **every** $0 \le U < V$:*
1. *(Exact zero-log base-$b$ digit-product convolution):*
   $$\sum_{m = U+1}^{V} c_m^{(d)}(y; b) \ \ge\ K_b^{\mathrm{sum}}(a, d) \cdot (V - U) - C_f \left(A_b(V)^{d-1} + 1\right). \tag{1.5}$$
2. *(Binary universal excess-retaining bound, $b = 2$):*
   $$\sum_{m = U+1}^{V} r_m^{(d)}(y) \ \ge\ K(a, d) \cdot (V - U) + \frac{1}{2} \sum_{m = U+1}^{V} \left(r_m^{(d)}(y) - d!\right)_+ - C_f \left(S(V)^{d-1} + 1\right). \tag{1.6}$$
3. *(All-radix nonzero-support Log-Bernoulli bound, uniform as $b \to \infty$):*
   $$\sum_{m = U+1}^{V} r_m^{(d)}(y; b) \ \ge\ K_b^{\mathrm{Ber}}(a, d) \cdot (V - U) - C'_f \left(A_b(V)^{d-1} + 1\right)\log_b\!\left(A_b(V) + 2\right). \tag{1.7}$$

*Proof.* Call a column $m \in [1, V]$ **bad** if either $c_m^{(r)} > 0$ for some $1 \le r \le d - 1$, or $m = i_1 + \dots + i_d$ admits a representation with $i_1, \dots, i_d \in E \cap [1, V]$ having at least two equal indices. Each $r < d$ contributes at most $A_b(V)^r \le A_b(V)^{d-1}$ bad columns, and repeated-index $d$-tuples $2 i_1 + i_2 + \dots + i_{d-1}$ contribute at most $A_b(V)^{d-1}$ bad columns; thus the set $\mathcal{B}(V)$ of bad columns satisfies $|\mathcal{B}(V)| \le d\, A_b(V)^{d-1}$.

On every **good** column $m \notin \mathcal{B}(V)$, all lower terms vanish ($R_m = a\, c_m^{(d)}$) and every $d$-tuple in $c_m^{(d)}$ and $r_m^{(d)}$ has $d$ distinct coordinates, so grouping by unordered $d$-subsets $\{i_1 < \dots < i_d\} \subset E$ yields
$$c_m^{(d)} = d! \, w_m, \qquad r_m^{(d)} = d! \, k_m \qquad \left(w_m, k_m \in \mathbb{Z}_{\ge 0},\quad w_m \le (b - 1)^d k_m\right).$$
Let $e_{\max} := \max_{p \mid b} \lceil v_p(g) / v_p(b) \rceil$. If $m$ is preceded by $e_{\max}$ consecutive good columns, then iterating $T_j = b T_{j-1} - g u w_j \equiv b T_{j-1} \pmod{g}$ implies $g \mid T_{m-1}$ and $g \mid T_m$. Call such $m$ **settled-good**; at most $(e_{\max} + 1)|\mathcal{B}(V)| + e_{\max} = O_f(A_b(V)^{d-1} + 1)$ indices in $(U, V]$ fail to be settled-good. On every settled-good $m$, writing $\tau_{m-1} := T_{m-1}/g \ge 1$ and $\tau_m := T_m / g \ge 1$ gives an edge $\tau_{m-1} \to \tau_m = b \tau_{m-1} - u w_m$ in $G_{b, u}$.

- **Proof of (1.5):** Define $\tilde{\delta}(T) := \delta(T / g)$ when $g \mid T$ and $\tilde{\delta}(T) := 0$ otherwise; by Lemma 1.3(1), $|\tilde{\delta}(T)| \le (u - 1)\rho_b^{\mathrm{sum}}(u) =: M_\delta$. Summing $R_m = (b - 1) T_{m-1} + T_{m-1} - T_m$ over $m \in (U, V]$ and dividing by $a \cdot d! = g u$ gives
  $$\frac{1}{d!}\sum_{m=U+1}^{V} c_m^{(d)} + \frac{1}{a\cdot d!}\sum_{r=1}^{d-1} B_r \sum_{m=U+1}^V c_m^{(r)} = \sum_{m=U+1}^{V} \frac{(b - 1)T_{m-1}}{g u} + \frac{T_U - T_V}{g u}.$$
  On every settled-good $m$, Lemma 1.3(2) gives $\frac{(b-1)T_{m-1}}{gu} + \tilde{\delta}(T_{m-1}) - \tilde{\delta}(T_m) \ge \rho_b^{\mathrm{sum}}(u)$. On every non-settled-good $m$, the left side is at least $-2 M_\delta$, losing at most $\rho_b^{\mathrm{sum}}(u) + 2 M_\delta = O_f(1)$ per non-settled-good index. Telescoping $\tilde{\delta}(T_{m-1}) - \tilde{\delta}(T_m)$, bounding $\sum_{m=U+1}^V c_m^{(r)} \le (b - 1)^r A_b(V)^r$ ($r < d$) and $T_V = O_f(A_b(V)^{d-1} + 1)$ (Lemma 1.1), and multiplying by $d!$ yields (1.5).

- **Proof of (1.6):** Set $b = 2$. On every settled-good $m$, $k_m = r_m^{(d)} / d!$, so Lemma 1.3(4) gives
  $$\frac{T_{m-1}}{g u} + \tilde{\delta}(T_{m-1}) - \tilde{\delta}(T_m) \ \ge\ \rho_2(u) + \frac{1}{2}\left(\frac{r_m^{(d)}}{d!} - 1\right)_+.$$
  Crucially, on any **non-settled-good** column $m$: if $r_m^{(d)} \le d!$, the loss relative to $\rho_2(u) + \frac{1}{2}(r_m^{(d)}/d! - 1)_+$ is at most $\rho_2(u) + 2 M_\delta$; and if $r_m^{(d)} > d!$, then $2 T_{m-1} = T_m + R_m \ge 1 + a r_m^{(d)}$ gives
  $$\frac{T_{m-1}}{g u} + \tilde{\delta}(T_{m-1}) - \tilde{\delta}(T_m) \ \ge\ \frac{a r_m^{(d)}}{2 g u} - 2 M_\delta \ =\ \frac{r_m^{(d)}}{2\, d!} - 2 M_\delta \ =\ \left(\frac{1}{2} + \frac{1}{2}\left(\frac{r_m^{(d)}}{d!} - 1\right)\right) - 2 M_\delta,$$
  which again loses at most $\rho_2(u) + 2 M_\delta = O_f(1)$ **regardless of how large $r_m^{(d)}$ is**! Summing over $m \in (U, V]$ and multiplying by $d!$ proves (1.6).

- **Proof of (1.7):** Partition the settled-good columns in $(U, V]$ into at most $|\mathcal{B}(V)| + 1$ maximal contiguous settled-good segments $(a_j, b_j]$ of length $L_j = b_j - a_j$. On each step $m \in (a_j, b_j]$, $T_m \ge g$, $b T_{m-1} = T_m + a\, c_m^{(d)} \le T_m + a (b - 1)^d d! \, k_m$, so dividing by $T_m \ge g$ gives
  $$\frac{b T_{m-1}}{T_m} \ \le\ 1 + \frac{a \cdot d!}{g}(b - 1)^d k_m \ =\ 1 + (b - 1)^d u \, k_m \ \le\ \left(1 + (b - 1)^d u\right)^{k_m}$$
  by Bernoulli's inequality. Multiplying over $m \in (a_j, b_j]$ and taking logarithms gives
  $$L_j \log b - \log\!\left(1 + (b - 1)^d u\right) \sum_{m = a_j + 1}^{b_j} k_m \ \le\ \log\!\left(\frac{T_{b_j}}{T_{a_j}}\right) \ \le\ \log T_{b_j} = O_f\!\left(\log(A_b(V) + 2)\right).$$
  Summing over all $\le d A_b(V)^{d-1} + 1$ segments and multiplying by $d!$ proves (1.7). $\square$

### 1.5 Smallest Falsifiers & Sharpness of Theorem 1

Every hypothesis of Theorem 1 is sharp, witnessed by explicit minimal falsifiers verified in Audit 1 of `scripts/phase64_w1_wc_wildcard_neon.py`:
1. **Sharpness of $\rho_2(u)$ and $K(a, d)$:** For every odd $u \ge 1$, the minimizing proper fraction $r/u$ generates an exact closed carry cycle $\tau_m = 2\tau_{m-1} - u k_m \ge 1$ attaining $\frac{1}{L}\sum k_m = \rho_2(u)$ exactly (e.g. $u = 3$: $1 \to 2 \to 1$, $\rho_2 = 1/2$; $u = 7$: $1 \to 2 \to 4 \to 1$, $\rho_2 = 1/3$; $u = 23$: period-11 orbit of $1/23$, $\rho_2 = 4/11$; $u = 45$: $3/45 = 1/15$, $\rho_2 = 1/4$). No constant larger than $K(a, d)$ can follow from $d!$-carry-divisibility alone.
2. **Necessity of positivity ($B_r \ge 0$):** The reflected quadratic $z = 2 - \sqrt{2} = (0.100101\dots)_2$ solves $z^2 - 4z + 2 = 0$ ($B_1 = -4 < 0$) and breaks $T_m \ge 1$ immediately at **$m = 1$ ($T_1 = 0$) and $m = 2$ ($T_2 = -1$)**.
3. **Necessity of irrationality:** The rational root $y = 1/2$ solves $2y^2 + y = 1$ ($a = 2, B_1 = 1, C = 1$) yet has $S(N) = 1$ for all $N \ge 1$, breaking $T_m \ge 1$ at **$m = 2$ ($T_2 = 0$)**.
4. **Necessity of diagonal exclusion:** For $y = \sqrt[3]{2} - 1 = (0.01000010\dots)_2$, $d_2 = 1$ creates the diagonal triple $(2, 2, 2)$ at **$m = 6$**, giving $r_6^{(3)} = 1 \not\equiv 0 \pmod{6}$.

---

## 2. Theorem 2 — $d$-Fold Dirichlet–Abel Summation & Self-Similarity Fourier Bounds $\beta_d > 1$

### 2.1 Self-Contained $d$-Fold Dirichlet–Abel Summation (Generalizing Dubickas 2019 to All $d \ge 2$)

**Theorem 2A ($d$-Fold Dirichlet–Abel Bound).** *Let $d \ge 2$ and let $(a_n)_{n \ge 1}$ be any sequence of nonnegative real numbers with partial sums $S(N) := \sum_{n=1}^N a_n$ and $d$-fold convolution sum $C_d(N) := \sum_{i_1 + \dots + i_d \le N} a_{i_1} \cdots a_{i_d}$. Then*
$$\limsup_{N \to \infty} \frac{S(N)}{N^{1/d}} \ \ge\ \frac{\left(\limsup_{N \to \infty} C_d(N)/N\right)^{1/d}}{\Gamma\!\left(1 + \frac{1}{d}\right)}. \tag{2.1}$$

*Proof.* Fix any $c > \limsup_{N \to \infty} S(N) / N^{1/d}$; then there exists $C_0 \ge 0$ such that $S(n) \le c n^{1/d} + C_0$ for all $n \ge 0$ (putting $S(0) = 0$). We prove by induction on $k = 1, 2, \dots, d$ that for all $N \ge 1$,
$$C_k(N) := \sum_{i_1 + \dots + i_k \le N} a_{i_1} \cdots a_{i_k} \ \le\ c^k \frac{\Gamma(1 + 1/d)^k}{\Gamma(1 + k/d)}\, N^{k/d} + O_{k, d, c, C_0}\!\left(N^{(k-1)/d}\right). \tag{2.2}$$
For $k = 1$, $C_1(N) = S(N) \le c N^{1/d} + C_0$, matching $\frac{\Gamma(1 + 1/d)}{\Gamma(1 + 1/d)} = 1$. Assuming (2.2) for $k - 1$ (write $B_{k-1} := c^{k-1} \frac{\Gamma(1+1/d)^{k-1}}{\Gamma(1+(k-1)/d)}$), note that $C_k(N) = \sum_{j=1}^N a_j C_{k-1}(N - j)$ with $C_{k-1}(0) = 0$. Applying (2.2) to $C_{k-1}(N - j)$ gives
$$C_k(N) \ \le\ B_{k-1} \sum_{j=1}^{N-1} a_j (N - j)^{(k-1)/d} + O\!\left(S(N) N^{(k-2)/d}\right).$$
Since $t \mapsto (N - t)^{(k-1)/d}$ is strictly decreasing on $[0, N]$, Abel summation (summation by parts) gives
$$\sum_{j=1}^{N-1} a_j (N - j)^{(k-1)/d} = \sum_{j=1}^{N-1} S(j) \left[(N - j)^{(k-1)/d} - (N - j - 1)^{(k-1)/d}\right] \le \sum_{j=1}^{N-1} (c j^{1/d} + C_0) \left[(N - j)^{(k-1)/d} - (N - j - 1)^{(k-1)/d}\right].$$
The $C_0$-sum telescopes to $C_0 (N - 1)^{(k-1)/d}$. For the $c j^{1/d}$ term, writing $(N - j)^{(k-1)/d} - (N - j - 1)^{(k-1)/d} = \frac{k - 1}{d}\int_{j}^{j+1} (N - t)^{(k-1)/d - 1}\, dt$ and noting $j^{1/d} \le t^{1/d}$ on $[j, j + 1]$ yields
$$\sum_{j=1}^{N-1} c j^{1/d} \left[(N - j)^{(k-1)/d} - (N - j - 1)^{(k-1)/d}\right] \ \le\ c\,\frac{k - 1}{d} \int_0^N t^{1/d} (N - t)^{\frac{k - 1}{d} - 1}\, dt \ =\ c N^{k/d} \frac{k - 1}{d}\, B\!\left(1 + \frac{1}{d},\; \frac{k - 1}{d}\right).$$
By the Beta–Gamma identity and $\frac{k - 1}{d}\,\Gamma\!\left(\frac{k - 1}{d}\right) = \Gamma\!\left(1 + \frac{k - 1}{d}\right)$,
$$B_{k-1} \cdot c\,\frac{k - 1}{d}\, \frac{\Gamma(1 + 1/d)\,\Gamma((k - 1)/d)}{\Gamma(1 + k/d)} \ =\ c^k \frac{\Gamma(1 + 1/d)^k}{\Gamma(1 + k/d)}.$$
Since $S(N) N^{(k-2)/d} = O(N^{(k-1)/d})$, this completes the induction (2.2). Setting $k = d$ (where $\Gamma(1 + d/d) = \Gamma(2) = 1$) gives $\limsup C_d(N)/N \le c^d \Gamma(1 + 1/d)^d$. Letting $c \downarrow \limsup S(N)/N^{1/d}$ yields (2.1). $\square$

### 2.2 Self-Similarity Bootstrap & Integration-by-Parts Fourier Bounds $\beta_d > 1$

For $d \ge 2$, let $\mathcal{P}([0, 1])$ be the space of Borel probability measures on $[0, 1]$, and define
$$\lambda_*(d) := \sup \left\{ \lambda \in [0, 1] : \exists\, \mu \in \mathcal{P}([0, 1]) \text{ with } \mu^{*d}((u, v]) \ge \lambda (v - u) \;\; \forall\, 0 \le u < v \le 1 \right\}, \qquad \beta_d := \frac{1}{\lambda_*(d)}.$$

**Theorem 2B (Universal Strict Eventual Constant $\beta_d > 1$ — Zero External Inputs).**
1. *(4-line closed-form bound for all $d \ge 3$):* For every $d \ge 3$,
   $$(1 - \lambda_*(d))^{1/d} \ \ge\ \frac{\cos(\pi/d)}{2 + \cos(\pi/d)}. \tag{2.3}$$
   In particular, for $d = 3$ ($\cos(\pi/3) = 1/2$), $(1 - \lambda_*(3))^{1/3} \ge \frac{1}{5}$, so $\lambda_*(3) \le \frac{124}{125}$ and **$\beta_3 \ge \frac{125}{124}$**.
2. *(Self-similarity integration-by-parts Fourier bound for all $d \ge 2$):* For every $d \ge 2$ and every $\phi = \alpha \pi \in [0, \pi/2]$,
   $$(1 - \lambda_*(d))^{1/d} \ \ge\ \cos(\alpha \pi) - 2 + \pi \int_0^1 \left(\frac{v + \alpha}{2}\right)^{1/d} \sin(\pi v)\, dv, \tag{2.4}$$
   and combining with the binomial tail bounds $\sum_{r=j}^d \binom{d}{r} q_j^r (1 - q_j)^{d-r} \le 1 - \lambda$ for $q_j = \mu((1/j, 1])$ ($2 \le j \le d$) yields the zero-float-certified exact rational lower bounds
   $$\beta_3 > \frac{51}{50} = 1.02, \qquad \beta_4 > \frac{33}{32} = 1.03125, \qquad \beta_5 > \frac{28}{27} > 1.03703, \qquad \beta_6 > \frac{26}{25} = 1.04. \tag{2.5}$$
3. *(Transfer to discrete sequences):* If $(a_n)_{n \ge 1}$ is any nonnegative sequence with partial sums $S(N)$ such that, along any contradiction subsequence $N_j \to \infty$ with $S(N_j) \le c N_j^{1/d}$, its $d$-fold convolution satisfies $\sum_{m = \lfloor u N_j\rfloor + 1}^{\lfloor v N_j\rfloor} c_m^{(d)} \ge K(v - u) N_j - o(N_j)$ for every fixed $0 \le u < v \le 1$, then
   $$\liminf_{N \to \infty} \frac{S(N)}{N^{1/d}} \ \ge\ (\beta_d \cdot K)^{1/d}. \tag{2.6}$$

*Proof.*
Let $\mu \in \mathcal{P}([0, 1])$ satisfy $\mu^{*d}((u, v]) \ge \lambda(v - u)$ for all $0 \le u < v \le 1$. Then $\nu := \mu^{*d} - \lambda\,\mathrm{Leb}_{[0, 1]}$ is a nonnegative Borel measure on $[0, d]$ of total mass $\nu([0, d]) = 1 - \lambda$. Evaluating Fourier transforms at $t = 2\pi$ (where $\int_0^1 e^{2\pi i s}\, ds = 0$) gives
$$|\widehat{\mu}(2\pi)|^d \ =\ |\widehat{\mu^{*d}}(2\pi)| \ =\ |\widehat{\nu}(2\pi)| \ \le\ 1 - \lambda \implies |\widehat{\mu}(2\pi)| \ \le\ (1 - \lambda)^{1/d} =: \varepsilon. \tag{2.7}$$
1. *(Proof of (2.3)):* Let $q := \mu((1/d, 1])$. Since $X_1, \dots, X_d > 1/d \implies X_1 + \dots + X_d > 1$, we have $q^d \le \mu^{*d}((1, d]) \le \nu((1, d]) \le 1 - \lambda$, so $q \le \varepsilon$. For $x \in [0, 1/d]$ we have $2\pi x - \pi/d \in [-\pi/d, \pi/d]$, so $\cos(2\pi x - \pi/d) \ge \cos(\pi/d)$, while on $(1/d, 1]$ trivially $\cos(2\pi x - \pi/d) \ge -1$. Hence
   $$\varepsilon \ \ge\ |\widehat{\mu}(2\pi)| \ \ge\ \mathrm{Re}\!\left(e^{-i\pi/d}\widehat{\mu}(2\pi)\right) \ \ge\ (1 - q)\cos(\pi/d) - q \ \ge\ (1 - \varepsilon)\cos(\pi/d) - \varepsilon.$$
   Rearranging gives $(2 + \cos(\pi/d))\varepsilon \ge \cos(\pi/d)$. Letting $\lambda \uparrow \lambda_*(d)$ proves (2.3).
2. *(Proof of (2.4)–(2.5)):* Put $F(a) := \mu([0, a])$ for $a \in [0, 1]$. For every $a \in (0, 1]$, $F(a)^d \ge \mu^{*d}([0, a]) \ge \lambda a > 0$, so the rescaled measure $\mu_a(E) := \mu(a E)/F(a)$ lies in $\mathcal{P}([0, 1])$. Because nonnegative summands $y_1 + \dots + y_d \le a v \le a$ automatically satisfy $y_i \in [0, a]$, we have $\mu_a^{*d}((u, v]) = \mu^{*d}((a u, a v])/F(a)^d \ge \frac{\lambda a}{F(a)^d}(v - u)$ for all $0 \le u < v \le 1$. By definition of $\lambda_*(d)$, $\frac{\lambda a}{F(a)^d} \le \lambda_*(d)$, whence
   $$F(a) \ \ge\ \left(\frac{\lambda}{\lambda_*(d)}\, a\right)^{1/d} \qquad \text{for every } a \in [0, 1]. \tag{2.8}$$
   Likewise, for each $2 \le j \le d$, if at least $j$ of the i.i.d. draws $X_1, \dots, X_d \sim \mu$ lie in $(1/j, 1]$, then $X_1 + \dots + X_d > 1$, so $\sum_{r=j}^d \binom{d}{r} q_j^r (1 - q_j)^{d-r} \le \mu^{*d}((1, d]) \le 1 - \lambda$ for $q_j = 1 - F(1/j)$, giving $F(a) \ge 1 - Q_j(\lambda)$ on $[1/j, 1]$.

   Now let $g(x) := \cos(2\pi x - \phi)$ with $\phi = \alpha\pi \in [0, \pi/2]$. By Fubini's theorem (valid for arbitrary Borel probability measures on $[0, 1]$, including atoms at $0$ or $1$):
   $$\int_{[0, 1]} \cos(2\pi x - \phi)\, d\mu(x) \ =\ \cos\phi - \int_0^1 F(t) g'(t)\, dt \ =\ \cos\phi + 2\pi \int_0^1 F(t) \sin(2\pi t - \phi)\, dt.$$
   On $I_- := [0, \alpha/2] \cup [1/2 + \alpha/2, 1]$, $\sin(2\pi t - \phi) \le 0$ and $F(t) \le 1$, so $2\pi \int_{I_-} F(t)\sin(2\pi t - \phi)\, dt \ge 2\pi \int_{I_-} \sin(2\pi t - \phi)\, dt = -2$. On $I_+ := [\alpha/2, 1/2 + \alpha/2]$, $\sin(2\pi t - \phi) \ge 0$; substituting $t = (v + \alpha)/2$ ($v \in [0, 1]$) and inserting (2.8) gives
   $$(1 - \lambda)^{1/d} \ \ge\ \cos(\alpha\pi) - 2 + \left(\frac{\lambda}{\lambda_*(d)}\right)^{1/d} \pi \int_0^1 \left(\frac{v + \alpha}{2}\right)^{1/d} \sin(\pi v)\, dv.$$
   Letting $\lambda \uparrow \lambda_*(d)$ proves (2.4). Including $F(t) \ge \max\!\left((\frac{\lambda}{\lambda_*(d)} t)^{1/d},\, 1 - Q_j(\lambda)\right)$ on $[1/j, 1]$ and certifying the Abel-summed cosine lower bound in exact rational arithmetic (Audit 2 of `scripts/phase64_w1_wc_wildcard_neon.py`) proves (2.5).
3. *(Proof of (2.6)):* Suppose $S(N_j) \le c N_j^{1/d}$ along a sequence $N_j \to \infty$ (with $S(N_j) > 0$). Define $\mu_j := \frac{1}{S(N_j)} \sum_{n=1}^{N_j} a_n \delta_{n / N_j} \in \mathcal{P}([0, 1])$. By Prokhorov/Helly compactness of $\mathcal{P}([0, 1])$, pass to a weak*-convergent subsequence $\mu_{j_r} \Rightarrow \mu \in \mathcal{P}([0, 1])$, whence $\mu_{j_r}^{*d} \Rightarrow \mu^{*d}$. For every $0 \le u < v \le 1$, by the Portmanteau theorem,
   $$\mu^{*d}([u, v]) \ \ge\ \limsup_{r \to \infty} \mu_{j_r}^{*d}((u, v]) \ =\ \limsup_{r \to \infty} \frac{\sum_{\lfloor u N_{j_r}\rfloor < m \le \lfloor v N_{j_r}\rfloor} c_m^{(d)}}{S(N_{j_r})^d} \ \ge\ \frac{K}{c^d}(v - u).$$
   Taking $u_n \downarrow u$ gives $\mu^{*d}((u, v]) \ge \frac{K}{c^d}(v - u)$ for all $0 \le u < v \le 1$, hence $K/c^d \le \lambda_*(d) = 1/\beta_d$, i.e., $c \ge (\beta_d K)^{1/d}$. $\square$

### 2.3 Smallest Falsifiers & Sharpness of Theorem 2

1. **Sharpness of $\Gamma(1 + 1/d)$ in Theorem 2A:** For any $d \ge 2$, the power sequence $E_d = \{n^d : n \ge 1\}$ has $S(N) = \lfloor N^{1/d} \rfloor \sim N^{1/d}$ and $C_d(N) \sim \Gamma(1 + 1/d)^d N$, attaining **exact equality** in (2.1) (verified at $d = 3, N = 50{,}000$ in Audit 2).
2. **Sharp upper ceiling on $\beta_d$ in Theorem 2B:** The Beta($1/d$, 1) probability measure $d\mu(t) = \frac{1}{d} t^{1/d - 1}\, dt$ on $[0, 1]$ has exact constant $d$-fold convolution density $\Gamma(1 + 1/d)^d$ throughout $[0, 1]$, proving the sharp upper bound $\beta_d \le 1/\Gamma(1 + 1/d)^d$ ($\beta_2 \le 4/\pi \approx 1.2732$, $\beta_3 \le 1/\Gamma(4/3)^3 \approx 1.4044$, $\beta_4 \le 1/\Gamma(5/4)^4 \approx 1.4816$).
3. **Why a $B_3$-collision leading-constant jump above $\frac{3^{1/3}}{\Gamma(4/3)}$ is NOT claimed (negative exploration finding archived):** For $d = 3$, Theorem 1(2) gives $\sum_{m=1}^N r_m^{(3)} \ge 3 N + \frac{1}{2}\sum_{m=1}^N (r_m^{(3)} - 6)_+ - O(S(N)^2)$. While Chen (1996) / Green (2001) bound strict $B_3$-sets in $[1, N/3]$ below $\frac{1}{\Gamma(4/3)} N^{1/3}$ ($(4/3)^{1/3} \approx 1.1006 < 1.1198$), their proofs use Parseval's **$L^2$** collision sum $\sum_m r_A(m)^2$, whereas our carry inequality yields only the **$L^1$** excess $\sum_m (r_m^{(3)} - 6)_+$. A single spike column with $r_A(m_0) \asymp N^{1/2}$ contributes $N^{1/2} = o(N^{2/3})$ to the $L^1$ excess (invisible beneath the $O(S(N)^2) = O(N^{2/3})$ carry error) while contributing $\Theta(N)$ to the $L^2$ Parseval norm. Reopening a leading-constant boost above $3^{1/3}/\Gamma(4/3)$ requires an $L^1$-excess (or spike-capped) $B_3$ upper bound below $1.1198\, N^{1/3}$.

---

## 3. Theorem 3 — Unconditional Digit Bounds on `BC-01`–`BC-07` and Complete Closure of the Rivoal Class-S Crossover

Combining Theorems 1 and 2 yields the following unconditional zero-external-input results (all numerical lower bounds verified by exact rational power/Gamma inequalities in Audits 2 and 3 of `scripts/phase64_w1_wc_wildcard_neon.py`):

**Theorem 3 (Classical-Constant Benchmark Package — Zero External Inputs).**
1. **Delian constant $\sqrt[3]{2}$ (`BC-05`) and Plastic number $\rho$ (`BC-06`):** Writing $y = \sqrt[3]{2} - 1 \in (0, 1)$ ($y^3 + 3y^2 + 3y = 1$) and $y = \rho - 1 \in (0, 1)$ ($y^3 + 3y^2 + 2y = 1$), both have $a = 1, d = 3, 3! = 6 = 2 \cdot 3$, $\rho_2(3) = 1/2$, $K(1, 3) = 3$:
   - **Base 2 (binary `1`s):** Effectively $C_1(N; y) \ge 3^{1/3} N^{1/3} - O(N^{2/9})$ ($3^{1/3} > 1.44224$); eventually (via $\beta_3 > 51/50$) $C_1(N; y) > (153/50)^{1/3} N^{1/3} > \mathbf{1.4518\, N^{1/3}}$; and $\limsup_{N \to \infty} C_1(N; y)/N^{1/3} \ge \frac{3^{1/3}}{\Gamma(4/3)} > \mathbf{1.608}$ (numerically $1.61510\dots$).
   - **Every base $b \ge 2$:** Effectively $A_b(N; y) \ge K_b^{\mathrm{Ber}}(1, 3)^{1/3} N^{1/3} - O(N^{2/9}\log N)$ and $\limsup A_b(N; y)/N^{1/3} \ge K_b^{\mathrm{Ber}}(1, 3)^{1/3}/\Gamma(4/3)$, where $K_3^{\mathrm{Ber}}(1, 3) > 2.326$ ($A_3 \ge 1.3249\,N^{1/3}$ ev., $\ge 1.4838\,N^{1/3}$ limsup) and $K_{10}^{\mathrm{Ber}}(1, 3) > 1.796$ ($A_{10} \ge 1.2155\,N^{1/3}$ ev., $\ge 1.3613\,N^{1/3}$ limsup — **$> 19.8\times$ Adamczewski–Faverjon 2012** and **$> 10.9\times$ Bugeaud 2012 + Ridout**). For the decimal digit sum, $K_{10}^{\mathrm{sum}}(1, 3) = 6 \cdot 3 = 18$, so $\Sigma_{10}(N; y) > (18 \cdot 51/50)^{1/3} N^{1/3} > 2.638\, N^{1/3}$ eventually and $\limsup \Sigma_{10}(N; y)/N^{1/3} \ge 18^{1/3}/\Gamma(4/3) \approx 2.9348$.
2. **Biquadratic constant $\sqrt{2} + \sqrt{3}$ (`BC-07`):** Writing $y = \sqrt{2} + \sqrt{3} - 3 \in (0, 1)$ ($y^4 + 12y^3 + 44y^2 + 48y = 8$), we have $a = 1, d = 4, 4! = 24 = 8 \cdot 3$, $\rho_2(3) = 1/2$, $K(1, 4) = 12$:
   - **Base 2:** Effectively $C_1(N; y) \ge 12^{1/4} N^{1/4} - O(N^{3/16})$ ($12^{1/4} > 1.86120$); eventually (via $\beta_4 > 33/32$) $C_1(N; y) > (396/32)^{1/4} N^{1/4} > \mathbf{1.8755\, N^{1/4}}$; and $\limsup_{N \to \infty} C_1(N; y)/N^{1/4} \ge \frac{12^{1/4}}{\Gamma(5/4)} > \mathbf{2.047}$ (numerically $2.05340\dots$).
   - **Base 10:** $K_{10}^{\mathrm{Ber}}(1, 4) > 5.588$, giving $A_{10}(N; y) \ge \mathbf{1.5374\, N^{1/4}}$ eventually (**$> 23.2\times$ Adamczewski–Faverjon 2012**) and $\limsup \ge \mathbf{1.6963}$.
3. **Top-5 classical quadratics $\sqrt{2}$ (`BC-01`), $\sqrt{3}$ (`BC-02`), $\sqrt{5}$ (`BC-03`), $\varphi$ (`BC-04`) — All-Base Digit-Sum Bounds ($b \ge 3$):**
   For every irrational $y \in (0, 1)$ solving $y^2 + B y = C$ ($B \ge 0, C \ge 1$, covering $\sqrt{m} - \lfloor \sqrt{m}\rfloor$ and $\varphi - 1$) and every base $b \ge 2$:
   - **Odd base $b \ge 3$:** $u_{b, 2}(1) = 2$, $\frac{1}{2} = 0.\overline{\left(\frac{b-1}{2}\right)}_b$, so $\rho_b^{\mathrm{sum}}(2) = \frac{b-1}{2}$ and $K_b^{\mathrm{sum}}(1, 2) = b - 1$. In **base 3** ($b = 3$, $K_3^{\mathrm{sum}} = 2$), composing Theorem 1(1) with `GF-500`'s kernel-verified $\beta_2 \ge 23/20$ (and `GF-496`'s $\beta_2 \ge 585561/500000$) gives
     $$C_1(N; y; 3) + 2\, C_2(N; y; 3) \ >\ \sqrt{\frac{23}{10}}\,\sqrt{N} \approx 1.51658\sqrt{N} \quad (\text{ev.}), \qquad \limsup_{N \to \infty} \frac{C_1 + 2 C_2}{\sqrt{N}} \ \ge\ \sqrt{\frac{8}{\pi}} \approx 1.59577.$$
     *(Note per R1-WC M1: this bounds the base-3 digit sum $C_1 + 2 C_2$, a distinct observable from `GF-512`'s nonzero count $C_1 + C_2$; neither implies the other.)*
   - **Even base $b \ge 2$:** $u_{b, 2}(1) = 1$, $\rho_b^{\mathrm{sum}}(1) = b - 1$, $K_b^{\mathrm{sum}}(1, 2) = 2(b - 1)$. In **base 10** ($K_{10}^{\mathrm{sum}} = 18$), $\Sigma_{10}(N; y) > \sqrt{207/10}\sqrt{N} \approx 4.54973\sqrt{N}$ eventually and $\limsup \Sigma_{10}(N; y)/\sqrt{N} \ge 6\sqrt{2/\pi} \approx 4.78731$.
4. **Complete Closure of the Phase 59/60 Rivoal Binary Class-S Non-Monic Crossover (All $a \ge 1$):**
   For **every** integer $a \ge 1$, $B \ge 0$, $C \ge 1$ and **every** irrational $y \in (0, 1)$ solving $a y^2 + B y = C$:
   $$K(a, 2) = 2 \rho_2(a_\perp) \ \ge\ \frac{2}{w_2(a)},$$
   yielding effective $C_1(N; y) \ge \sqrt{2\rho_2(a_\perp)}\sqrt{N} - O(N^{1/4})$, eventual $C_1(N; y) > \sqrt{\frac{23}{10}\rho_2(a_\perp)}\sqrt{N}$ (via `GF-500`), and $\limsup C_1(N; y)/\sqrt{N} \ge \sqrt{8\rho_2(a_\perp)/\pi}$. This **uniformly beats Rivoal (2008, Cor. 2(i)) $w_2(a)^{-1/2}\sqrt{N}$ by at least $\sqrt{2}$ (effective), $\sqrt{23/10} \approx 1.5166$ (eventual), and $\sqrt{8/\pi} \approx 1.5958$ (limsup) for every single $a \ge 1$**, closing all 16 sturdy crossover leads $a \le 63$ from `GF-527` (63/63 verified in Audit 3) and beating `GF-518` by a full factor of $\sqrt{2}$ on every $a$ with $-1 \in \langle 2 \rangle \bmod a_\perp$ (including $1/\sqrt{3}, 1/\sqrt{5}, 1/\sqrt{11}, 1/\sqrt{13}$).
5. **Linear Degree Growth ($d \to \infty$, e.g. $\sqrt[d]{2}$):** For monic $a = 1$, $K(1, d)^{1/d} \ge \left(\frac{d!}{\log_2(1 + \mathrm{odd}(d!))}\right)^{1/d} \sim \frac{d}{e}$, and $\inf_{b \ge 2} K_b^{\mathrm{Ber}}(1, d)^{1/d} \sim \frac{d}{e}$ uniformly in the base $b$. $\square$

---

## 4. Theorem 4 — Unconditional Fourth-Root Overshoots for All Binary Class-S Non-Monic Quadratics

**Theorem 4 (Universal Non-Monic Binary Fourth-Root Overshoot — Zero External Inputs).** *Let $a \ge 1, B \ge 0, C \ge 1$ be integers, and let $y \in (0, 1)$ be an irrational root of $a y^2 + B y = C$. Put $c_a := \sqrt{8\,\rho_2(a_\perp)/\pi}$. Then there exists an explicit constant $\kappa(a) > 0$ depending only on $\rho_2(a_\perp)$ such that*
$$C_1(N; y) \ >\ \sqrt{\frac{8\,\rho_2(a_\perp)}{\pi}}\,\sqrt{N} + \kappa(a)\, N^{1/4} \qquad \text{for arbitrarily large } N. \tag{4.1}$$
*In particular, with zero external inputs:*
- *For every $a$ with $-1 \in \langle 2 \rangle \bmod a_\perp$ (including **$1/\sqrt{3}$, $1/\sqrt{5}$, $1/\sqrt{11}$, $1/\sqrt{13}$, $\sqrt{2/3}$, $\sqrt{2/5}$**):*
  $$C_1(N; y) \ >\ \frac{2}{\sqrt{\pi}}\,\sqrt{N} + \frac{N^{1/4}}{500} \qquad \text{infinitely often.}$$
- *For $a_\perp \in \{7, 21\}$ (including **$1/\sqrt{7}$, $\sqrt{2/7}$, $\sqrt{3/7}$**):*
  $$C_1(N; y) \ >\ \sqrt{\frac{8}{3\pi}}\,\sqrt{N} + \frac{N^{1/4}}{7000} \qquad \text{infinitely often.}$$
- *For $a_\perp = 15$ (including **$1/\sqrt{15}$**):*
  $$C_1(N; y) \ >\ \sqrt{\frac{2}{\pi}}\,\sqrt{N} + \frac{N^{1/4}}{100{,}000} \qquad \text{infinitely often.}$$

*Proof.* Put $c := c_a$, $K := K(a, 2) = 2\rho_2(a_\perp) = c^2 \pi/4$. Suppose for contradiction that $S(n) := C_1(n; y) \le c\sqrt{n} + \kappa n^{1/4} + C_0$ for all $n \ge 1$.
1. **Pair-excess upper bound:** By Theorem 1(2) at $d = 2$, $U = 0$, $V = 2X$, writing $V_X := E \cap [1, X]$ (so every pair in $V_X^2$ has sum $\le 2X$, hence $\mathrm{excess}(V_X, 2X) := \sum_{s=0}^{2X} (r_s(V_X) - 2)_+ \le \sum_{m=1}^{2X} (r_m^{(2)}(y) - 2)_+$):
   $$\mathrm{binaryPairs}(2X) \ \ge\ K(2X) + \frac{1}{2}\,\mathrm{excess}(V_X, 2X) - O(\sqrt{X}). \tag{4.2}$$
   Conversely, by the direct 3-line layer summation (repaired per R1-WC M2, avoiding the inapplicable $z > 0$ hypothesis of `abel_profile_deficit`): writing $D_{2X} := \kappa (2X)^{1/4} + C_0$, $\mathrm{binaryPairs}(2X) = \sum_{i=1}^{2X} a_i S(2X - i) \le \sum_{i=1}^{2X} a_i (c\sqrt{2X - i} + D_{2X}) \le c \sum_{k=1}^{2X} S(k)\big(\sqrt{2X - k} - \sqrt{2X - k - 1}\big) + S(2X) D_{2X}$, and substituting $S(k) \le c\sqrt{k} + D_{2X}$ into the nonnegative Abel weights gives the exact upper bound:
   $$\mathrm{binaryPairs}(2X) \ \le\ c^2\frac{\pi (2X)}{4} + 2 c D_{2X} \sqrt{2X} + D_{2X}^2 \ =\ K(2X) + 2 c \kappa (2X)^{3/4} + O(\sqrt{X}).$$
   Combining with (4.2) yields
   $$\mathrm{excess}(V_X, 2X) \ \le\ 4 \cdot 2^{3/4} c \kappa\, X^{3/4} + O(\sqrt{X}). \tag{4.3}$$
2. **Uniform profile and close-pair lower bound:** Because $D_{2X}/\sqrt{2X} \to 0$ and the lower error in (4.2) is $O(\sqrt{X}) = o(X)$, the kernel-verified `uniform_abel_profile` (`Phase63QuadraticOvershoot.lean`, line 746, parameterized by arbitrary $c > 0$) implies that for every $\varepsilon > 0$ and all sufficiently large $X$, $|S(i) - c\sqrt{i}| \le \varepsilon\sqrt{X}$ for all $0 \le i \le X$. Fix $\delta \in (0, 1/4]$ and put $l := \lfloor \delta X \rfloor$.
   - Partition $[0, X]$ into $M$ cells $B_j = ((j/M)^2 X,\, ((j+1)/M)^2 X]$ ($0 \le j < M$). Since $t \mapsto \sqrt{\min(1, t + \delta)} - \sqrt{t}$ is decreasing on $[0, 1]$, on each $B_j$ every $x \in V_X \cap B_j$ has $|V_X \cap (x, \min(X, x + l)]| \ge (c(\sqrt{\min(1, u_{j+1}^2 + \delta)} - u_{j+1}) - 2\varepsilon)\sqrt{X} - O(1)$ (where $u_j = j/M$), while $|V_X \cap B_j| \ge (c/M - 2\varepsilon)\sqrt{X}$. Summing over $j = 0, \dots, M - 1$ and letting $M \to \infty$ (after $X \to \infty, \varepsilon \to 0$) gives
     $$\liminf_{X \to \infty} \frac{\mathrm{closePairs}(V_X, l)}{X} \ \ge\ c^2 I(\delta), \qquad I(\delta) := \int_0^1 \left(\sqrt{\min(1, u^2 + \delta)} - u\right) du.$$
   - Exact antiderivative evaluation gives $I(\delta) = \frac{\delta}{2(1 + \sqrt{1 - \delta})} + \frac{\delta}{4}\ln\!\left(\frac{(1 + \sqrt{1 - \delta})^2}{\delta}\right)$. Since $(1 - \delta)^2 \le 1 - \delta$ on $(0, 1]$, $\sqrt{1 - \delta} \ge 1 - \delta$, so $I(\delta) \ge \frac{\delta}{4}\!\left(1 + \ln\!\left(\frac{(2 - \delta)^2}{\delta}\right)\right)$. Setting $\delta := \min(1/8,\, e^{-8/c^2})$ guarantees $1 + \ln((2 - \delta)^2/\delta) > 2 + 8/c^2$, hence $c^2 I(\delta) - 2\delta > \frac{c^2}{2}\delta > 0$ for **every** $c > 0$.
   - For the local near-count $J := \max_{x \in V_X} |V_X \cap [x - l, x + l] \setminus \{x\}|$, uniform profile gives $J \le \left(c \max_{0 \le t \le 1} (\sqrt{\min(1, t + \delta)} - \sqrt{\max(0, t - \delta)}) + 2\varepsilon\right)\sqrt{X} = (c\sqrt{2\delta} + 2\varepsilon)\sqrt{X}$ (maximum uniquely at $t = \delta$).
3. **Reciprocal transposition & contradiction:** Applying the kernel-verified `excess_count` (`Phase63QuadraticOvershoot.lean`, line 529) to $V_X$ with $\tau := \sqrt{3 J / 2} = \Theta(X^{1/4})$ balances $\tau/3 = J/(2\tau) = \sqrt{J/6}$ and gives
   $$\mathrm{closePairs}(V_X, l) \ \le\ 2 l + \sqrt{\frac{J}{6}}\,\mathrm{excess}(V_X, 2X) + O(X^{3/4}).$$
   Dividing by $X$, inserting (4.3), and letting $X \to \infty$ then $\varepsilon \to 0$ yields
   $$c^2 I(\delta) - 2\delta \ \le\ 4 \cdot 2^{3/4} c \sqrt{\frac{c\sqrt{2\delta}}{6}}\, \kappa,$$
   which is a contradiction whenever $(c^2 I(\delta) - 2\delta)^4 > \frac{1024}{9} (c^2)^3 \delta \kappa^4$. Audit 4 of `scripts/phase64_w1_wc_wildcard_neon.py` certifies this strict rational inequality for $(\rho_2, \delta, \kappa) = (1, 1/9, 1/44)$, $(1/2, 1/188, 1/500)$, $(1/3, 1/3200, 1/7000)$, and $(1/4, 1/40000, 1/100000)$. $\square$

**Smallest Falsifier for Theorem 4:** The leading constant $\sqrt{8\rho_2(a_\perp)/\pi}$ is sharp for any argument using only $V_2(0, N) \ge 2\rho_2(a_\perp) N$ (witnessed by $E = \{\lfloor n^2 / (8\rho_2/\pi) \rfloor\}$ if pair excess were not charged), while the $N^{1/4}$ exponent is sharp for the degree-cutoff balance $\tau \asymp \sqrt{J}$ in `excess_count` (Phase 64 Brief Appendix B, line 201). Dropping $B \ge 0$ (e.g., reflected $3 z^2 - 6z + 2 = 0$) breaks Lemma 1.1 immediately.

---

## 5. Honest Literature Check & Attribution

| Source | Primary-Text / Check Status | Exact Statement & Scope | Exact Comparison to Theorems 1–4 |
| :--- | :--- | :--- | :--- |
| **Bailey–Borwein–Crandall–Pomerance (2004)**, *JTNB* 16, 487–518 | Verified via repo `w1-f-lit-audit-sonnet.md` + web search | Binary $C_1(N; \alpha) \ge (2 a_d)^{-1/d} N^{1/d}(1 + o(1))$ for all algebraic $\alpha$ of degree $d$ (**uses Ridout**, ineffective). | Theorem 3 is **Ridout-free**, effective, and strictly larger for all class-S $\alpha$ (e.g., `BC-05`/`BC-06`: $1.4518$–$1.6151$ vs. $0.7937$; `BC-07`: $1.8755$–$2.0534$ vs. $0.8409$; $d \to \infty$: $\sim d/e$ vs. $\to 1$). BBCP covers non-class-S polynomials (both signs) where Theorem 1 does not apply directly. |
| **Rivoal (2008)**, *J. Aust. Math. Soc.* 85, 95–111 | Verified from primary preprint (`w1-f-lit-audit-sonnet.md` §4.3) | Binary class-S: $B_n(\alpha) \ge w_2(a_d)^{-1/d} n^{1/d}(1 + o(1))$ (Ridout-free, effective). | Theorem 3 uniformly beats Rivoal on **every** binary class-S quadratic ($a \ge 1$) by $\ge \sqrt{2}$ (effective), $\ge \sqrt{23/10}$ (eventual), and $\ge \sqrt{8/\pi}$ + $N^{1/4}$ overshoot (Thm 4) — closing all 16 sturdy crossover leads $a \le 63$ from `GF-527` — and beats Rivoal on all $d \ge 3$ (`BC-05`/`06`: $1.45$–$1.61$ vs. $1.00$; `BC-07`: $1.88$–$2.05$ vs. $1.00$; $d \to \infty$: $\sim d/e$ vs. $\le 1$). |
| **Kaneko (2010, 2012)**, *J. Aust. Math. Soc.* 89 & *UDT* 7(2) | Verified from primary text (`w1-d-gcd-lit-neon.md` §3.3) | Effective Ridout-free digit-change bounds $\gamma_b(\xi, N) \ge c N^{1/d}$ under $u \mid A_1, \dots, A_d, u \nmid A_0$; gives $C_0, C_1 \ge 0.35355\sqrt{N}$ for $1/\sqrt{3}, 1/\sqrt{5}$. | Kaneko remains **unmatched in scope** for simultaneous Ridout-free bounds on *both* $C_0$ and $C_1$ (and transitions $\gamma_b$) of a single non-monic root. For $C_1$ on $1/\sqrt{3}, 1/\sqrt{5}$, Theorems 3–4 beat Kaneko by $> 3.0\times$ ($1.0724$–$1.1284 + N^{1/4}/500$ vs. $0.3536$) and cover all monic roots (`BC-01`–`BC-07`) excluded by Kaneko. |
| **Adamczewski–Faverjon (2012)**, *C. R. Math.* 350, 1–4 | Verified from primary text (`w1-f-lit-audit-sonnet.md` §4.2) | All bases $b \ge 2$, effective, Ridout-free: $A_b(N; \alpha) > \frac{1}{b - 1}\left(\frac{1-\varepsilon}{d(a_d + 1)}\right)^{1/d} N^{1/d}$ for all algebraic $\alpha$. | For class-S $\alpha$, Theorem 1(3) + Theorem 3 eliminates the $1/(b - 1)$ decay completely, beating A–F by **19.88×–22.26×** on decimal `BC-05`/`BC-06`, **23.27×–25.67×** on decimal `BC-07`, and $\Theta(b \cdot d)$ as $b, d \to \infty$. A–F remains more general off class S. |
| **Bugeaud (2012)**, *Distribution Modulo One*, Thm 8.5 | Verified from primary text (`w1-f-lit-audit-sonnet.md` §4.2) | All bases $b \ge 2$ (**uses Ridout**): $A_b(N; \alpha) \ge \frac{1-\varepsilon}{b-1} a_d^{-1/d} N^{1/d}$. | Theorem 3 beats Bugeaud+Ridout without Ridout by **10.94×–12.25×** on decimal `BC-05`/`BC-06` and **13.84×–15.27×** on decimal `BC-07`. |
| **Vandehey (2018)** (*Integers* 18) & **Dubickas (2019)** (*AADM* 13, 346–360) | Verified from primary text (`w1-f-lit-audit-sonnet.md` §4.1) | Base 2, $d = 2$ only ($\sqrt{d}$): Dubickas proves $\sigma_1 \ge 2$ ($2!$-parity), $\limsup C_1/\sqrt{N} \ge \sqrt{8/\pi}$, effective $\sqrt{2N} - 2$. | Theorem 1 generalizes Dubickas's $2!$-parity to exact $d!$-carry-reduction duality $\rho_2(\mathrm{odd}(a \cdot d!))$ for all $d \ge 2, a \ge 1, b \ge 2$; Theorem 2A generalizes Dubickas's $d = 2$ sumset bound ($4/\pi = 1/\Gamma(3/2)^2$) to all $d \ge 2$ ($1/\Gamma(1 + 1/d)^d$). |
| **Clokie et al. (2020/2022)**, *TCS* 927, 65–86 & Stolarsky (1980) | Verified from primary text (`w1-d-gcd-lit-neon.md` §3.1) | Sturdiness of $b^L - 1$ (Cor. 7: $s_b(q(b^L - 1)) \ge (b-1)L$) and binary $\mathrm{swm}_2(n)$ (OEIS A086342); Hasse (1966)/Odoni (1981) prime density $17/24$ for $-1 \in \langle 2 \rangle \bmod p$. | Properly credited for sturdiness of $b^L - 1$ (our Lemma 1.2(1) extends sturdiness to arbitrary residue classes $N_0 \bmod (b^L - 1)$) and for the $17/24$ prime density of $-1 \in \langle 2 \rangle \bmod p$. |
| **Repository `GF-496`, `GF-500`, `GF-512`, `GF-513`, `GF-518`, `GF-542`** | Verified directly in `docs/registry/GF.toml` & Lean sources | `GF-512`/`518`/`542`: $d = 2$ only (monic + non-monic via `minMulWeight` linear loss; $N^{1/4}/44$ for dyadic quadratics). | Zero duplication: Theorems 1–3 open $d \ge 3$ (`BC-05`, `BC-06`, `BC-07`), add base-$b$ digit-sum bounds for `BC-01`–`BC-04`, beat `GF-518` on all binary class-S non-monic quadratics, and Theorem 4 extends `GF-542`'s $N^{1/4}$ overshoot to every non-monic class-S quadratic $a y^2 + B y = C$. |

**Priority Statement:** Open-web and repository checks found no prior statement of $d!$-carry-reduction duality $\rho_2(\mathrm{odd}(a \cdot d!))$, the shift-monotone $\frac{1}{2}$ excess-retaining potential, the all-base $O(1)$-in-$b$ higher-degree Log-Bernoulli carry bound, the self-similarity Fourier $\beta_d > 1$ bootstrap ($d \ge 3$), or the non-monic $N^{1/4}$ overshoot Theorem 4. **Global historical priority remains `Open`** pending a human MathSciNet/zbMATH search.

---

## 6. Lean 4 Formalization Feasibility Blueprint for Phase 64

All four theorems are **exceptionally well suited for zero-external-input Lean 4.36.0 formalization** in Phase 64 (Waves III–IV), with zero dependencies on `RidoutDyadic` or unproved external libraries:

1. **Module A (`NormalityChecker/Phase64HigherDegreeCarry.lean`, ~320–400 LOC, High Priority — Highest Value/LOC Ratio):**
   - Formalize Lemma 1.1 (exact integer carry $T_m \ge 1$ and $T_m \le M_f + O(A_b(m)^{d-1})$ for `a * y^d + ∑ B_r y^r = C`), Lemma 1.2(1)–(3) (Carry-Reduction mod $(b^L - 1)$ by strong induction on $\sum c_j$, plus $\rho_2(u) \ge 1/w_2(u)$), Lemma 1.3 (finite/bounded potential $\delta(\tau)$ — for concrete $u \in \{1, 3, 5, 7, 15\}$, $\delta$ can be given by an **explicit finite table** with `decide`/`omega` checking every edge, zero graph-theory overhead!), and Theorem 1(1)–(3).
   - **Immediate kernel-verified corollaries:**
     - `cbrt2_binaryOnes_eventually_cubeRoot_three`: $C_1(N; \sqrt[3]{2}) \ge (3^{1/3} - \varepsilon) N^{1/3}$ eventually (`BC-05`);
     - `plastic_binaryOnes_eventually_cubeRoot_three`: same for $\rho$ (`BC-06`);
     - `sqrt2_add_sqrt3_binaryOnes_eventually_fourthRoot_twelve`: $C_1(N; \sqrt{2}+\sqrt{3}) \ge (12^{1/4} - \varepsilon) N^{1/4}$ eventually (`BC-07`);
     - `nonmonic_classS_quadratic_beats_rivoal`: $C_1(N; y) > \sqrt{23/(10\, w_2(a))}\sqrt{N}$ eventually for ALL $a \ge 1$ (composing directly with `Phase56Quadratic2320`!);
     - `sqrt2_ternary_digitSum_eventually`: $C_1(N; \sqrt{2}; 3) + 2 C_2(N; \sqrt{2}; 3) > \sqrt{23/10}\sqrt{N}$ eventually (`BC-01`).
2. **Module B (`NormalityChecker/Phase64NonMonicOvershoot.lean`, ~180–250 LOC, High Priority):**
   - Imports `NormalityChecker.Phase63QuadraticOvershoot` directly (reusing `reciprocal_transposition`, `excess_count`, `abel_profile_deficit`, `uniform_abel_profile` verbatim!).
   - Pairs Theorem 1(2) at $d = 2$ (explicit table potential for $u = 3, 5$ and general `delta`) with a 128-cell or 256-cell `decide +kernel` grid lower bound (identical pattern to `Phase63QuadraticOvershoot.width_sum`) to kernel-verify Theorem 4 for $1/\sqrt{3}$ and $1/\sqrt{5}$: $C_1(N) > \frac{2}{\sqrt{\pi}}\sqrt{N} + \frac{N^{1/4}}{500}$ infinitely often.
3. **Module C (`NormalityChecker/Phase64DirichletFourier.lean`, ~250–350 LOC, Medium Priority):**
   - Formalizes Theorem 2A ($d$-fold Abel summation using Mathlib's `Real.Gamma` and `Complex.betaIntegral`) and Theorem 2B(1) (the 4-line $\cos(\pi/3) = 1/2 \implies \beta_3 \ge 125/124$ closed-form proof requires only `MeasureTheory.Measure.conv` + `Complex.abs` and takes $< 120$ lines, immediately lifting `BC-05`/`BC-06` in Lean strictly past $3^{1/3}$ to $(375/124)^{1/3}$!).

---

## 7. Exact Zero-Float Verification Receipt

- **Verifier:** `scripts/phase64_w1_wc_wildcard_neon.py` (pure stdlib `{ast, fractions, pathlib, sys}`; pure LF; zero floats, zero `complex`, zero `/`, zero `**`, zero `pow`, zero `assert`, zero `eval`/`exec`).
- **Source SHA-256:** `cda5613e7c9c41a8e130f7a976e61e506754aad6a78bfc85f7eb9cfda2b352fa`
- **Dual-Mode Replay Commands:**
  - `python -I -B scripts/phase64_w1_wc_wildcard_neon.py` → exit `0`, empty stderr (`0` bytes)
  - `python -I -B -O scripts/phase64_w1_wc_wildcard_neon.py` → exit `0`, empty stderr (`0` bytes)
  - **Identical stdout:** `True` (`STDOUT_LF_SHA256`: `c41239279e58ea4462f90549dbd8c333af1d3a4ba6312fd27f20bf4dc8d441ba`)
- **Verified Summary Output:**
  - `Checks run: 7476`, `Failures: 0`
  - `Audit 0`: pure LF, zero self-AST violations, 9 negative AST fixtures, active failure-path self-test.
  - `Audit 1`: Carry-Reduction Lemma mod $(b^L - 1)$, exact $\rho_2(u)$ for all odd $1 \le u \le 99$ (all 24 values with $-1 \in \langle 2 \rangle \bmod u$ hitting $1/2$), popcount & Bernoulli bounds, exact Bellman–Ford bounded zero-log potentials $\delta(\tau)$, shift monotonicity $\delta(\tau + u) \ge \delta(\tau)$, universal $\frac{1}{2}$ excess retention across all edges, and all 4 smallest falsifiers.
  - `Audit 2`: 4-line $\beta_3 \ge 125/124$; Q-certified $\beta_3 > 51/50$, $\beta_4 > 33/32$, $\beta_5 > 28/27$, $\beta_6 > 26/25$; zero-float $\Gamma(4/3) < 897/1000$, $\Gamma(5/4) < 910/1000$; `BC-05`/`06` eventual $> 1.4518$ and limsup $> 1.608$; `BC-07` eventual $> 1.8755$ and limsup $> 2.047$; $E_3 = \{n^3\}$ sharpness check.
  - `Audit 3`: exact binary/ternary/decimal prefix & carry checks on `BC-01`, `BC-04`, `BC-05`, `BC-06`, `BC-07`, $1/\sqrt{3}$, $1/\sqrt{5}$, $1/\sqrt{7}$; complete `63/63` Rivoal crossover closure; all-base $K_b^{\mathrm{Ber}}(1, d)$ comparisons against Adamczewski–Faverjon (2012) and Bugeaud (2012)+Ridout.
  - `Audit 4`: exact closed-form rational certifications of fourth-root overshoots at $u = 1$ ($\kappa = 1/44$), $\rho_2 = 1/2$ ($\kappa = 1/500$ for $1/\sqrt{3}, 1/\sqrt{5}, \dots$), $\rho_2 = 1/3$ ($\kappa = 1/7000$ for $1/\sqrt{7}$), and $\rho_2 = 1/4$ ($\kappa = 1/100{,}000$ for $1/\sqrt{15}$).
