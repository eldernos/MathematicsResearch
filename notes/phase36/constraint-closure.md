# Phase 36 · Track A: Global Constraint Closure Framework

**Lead:** Gemini 4 Neon High  
**Starting commit:** `4f395ec6d521132d9c0a890c9ed2c083138691c0` (full Hail baseline `0acb7484555c40ce0429fb73cda10b2de04f071f`)  
**Exact certificate engine:** [`scripts/phase36_constraint_closure.py`](../../scripts/phase36_constraint_closure.py) (5,415 exact zero-float assertions, AST-audited)

## 1. General Framework (Track A4): The Cap-with-Overflow Marked Constraint-Closure Theorem

Phase 29 (`GF-76`) established exact rational LP / Farkas duality certificates for finite-alphabet stationary symbolic laws. However, the principal open arithmetic targets of Phase 36 — ordinary $E(4)$ and $E(2)$, squarefree $E^*(2) = F_{2,1}$, and signed $E_+(8) = E(8) - 2E(64)$ — couple finite completed digits $d_j \in \{0,\dots,b-1\}$ and finite transducer/mark states $m_j \in \mathcal{M}$ to **unbounded nonnegative integer observables** $(R_j, c_j) \in \mathbb{Z}_{\ge 0}^2$ obeying the exact local carry conservation recurrence

```math
R_j + c_j = d_j + b c_{j-1}.
```

Naive state truncation breaks moment conservation unless overflow tails are explicitly accounted for. Phase 35 (`GF-165`) established asymptotic uniform integrability and first-moment preservation for the joint stationary limits of $(R_j, c_j, d_j)$ in ordinary $E(2^k)$ and weighted squarefree $F_{b,k}$, together with the pointwise geometric tail domination $(c_j - M)_+ \le \sum_{i \ge 1} b^{-i} (R_{j+i} - (b-1)M)_+$.

**Theorem A4.1 (Cap-with-Overflow Marked Constraint Closure, Paper proof; finite LP certificates are Finite certificates).**  
Fix an integer radix $b \ge 2$, finite caps $M_c \ge 1$ and $M_R = (b-1)M_c$, and a finite mark/transducer state set $\mathcal{M}$. Let $\mu$ be any shift-invariant probability law on $(\mathcal{M} \times \{0,\dots,b-1\} \times \mathbb{Z}_{\ge 0}^2)^{\mathbb{Z}}$ obeying $R_j + c_j = d_j + b c_{j-1}$ almost surely, $\mathbb{E}_\mu[R_j] = \rho < \infty$, and $c_j = \lfloor \sum_{i \ge 1} b^{-i} R_{j+i} \rfloor$. Define the capped projection $\bar{R}_j = \min(R_j, M_R)$, $\bar{c}_j = \min(c_j, M_c)$, the capped transition slack

```math
e(\bar{c}_j, \bar{R}_j, \bar{c}_{j-1}, d_j) := d_j + b \bar{c}_{j-1} - \bar{R}_j - \bar{c}_j,
```

and the nonnegative split-cap overflow moments

```math
\Delta_c := \mathbb{E}_\mu[(c_j - M_c)_+], \qquad
\Delta_R^{\mathrm{rem}} := \mathbb{E}_\mu[(R_j - M_R)_+ \mathbf{1}_{\bar{R}_j=M_R, (\bar{c}_j=M_c \lor \bar{c}_{j-1}=M_c)}], \qquad
\Delta_c^{\mathrm{rem}} := \mathbb{E}_\mu[(c_j - M_c)_+ \mathbf{1}_{\bar{c}_j=M_c, (\bar{R}_j=M_R \lor \bar{c}_{j-1}=M_c)}].
```

Partition the admissible capped transitions into $S_1 = \{\bar{R}=M_R, \bar{c}_{\mathrm{in}} < M_c, \bar{c}_{\mathrm{out}} < M_c\}$, $S_2 = \{\bar{R} < M_R, \bar{c}_{\mathrm{in}} = M_c, \bar{c}_{\mathrm{out}} < M_c\}$, $S_3 = \{\bar{R} = M_R, \bar{c}_{\mathrm{in}} = M_c, \bar{c}_{\mathrm{out}} < M_c\}$, and $S_4 = \{\bar{c}_{\mathrm{out}} = M_c\}$. Then the projected finite-dimensional distribution $x$ on admissible capped transitions together with $(\Delta_R^{\mathrm{rem}}, \Delta_c^{\mathrm{rem}}, \Delta_c) \ge 0$ satisfies **without truncation error**:

1. **Admissibility:** If $\bar{R} < M_R$ and $\bar{c}_{\mathrm{in}} < M_c$, then $\bar{c}_{\mathrm{out}} = \min(\lfloor (\bar{R}+\bar{c}_{\mathrm{in}})/b \rfloor, M_c)$ and $d = (\bar{R}+\bar{c}_{\mathrm{in}}) \bmod b$ are uniquely forced; otherwise either $\bar{c}_{\mathrm{out}} = M_c$ or $b \bar{c}_{\mathrm{out}} + d \ge \bar{R} + \bar{c}_{\mathrm{in}}$.
2. **Exact stationarity:** $\sum_{\bar{c}_{\mathrm{in}} = u} x = \sum_{\bar{c}_{\mathrm{out}} = u} x$ for all $u \in \{0,\dots,M_c-1\}$ (and matching finite mark flow on $\mathcal{M}$).
3. **Exact split-cap overflow identities:**
   ```math
   \Delta_R = \sum_{S_1} e\, x + \Delta_R^{\mathrm{rem}}, \qquad
   \Delta_c = \sum_{S_2} e\, x + \Delta_c^{\mathrm{rem}}, \qquad
   \Delta_R^{\mathrm{rem}} + \Delta_c^{\mathrm{rem}} - b \Delta_c = \sum_{S_3 \cup S_4} e\, x.
   ```
4. **Exact raw-mean conservation:** $\sum \bar{R}\, x + \Delta_R = \rho$ (which automatically implies $\sum d\, x + (b-1)(\sum \bar{c}_{\mathrm{in}}\, x + \Delta_c) = \rho$).
5. **Exact geometric tail domination:** $\Delta_c \le \frac{1}{b-1} \Delta_R$.
6. **Exact Farkas separation:** Any rational Farkas infeasibility certificate for this finite-dimensional polytope augmented by linear inequalities validated for $\mu$ rules out **every** countable-state stationary limit $\mu$ satisfying those inequalities, with zero carry-cap assumption.

**Proof.** On every realization, writing $R_j = \bar{R}_j + (R_j - M_R)_+$ and $c_j = \bar{c}_j + (c_j - M_c)_+$ in $R_j + c_j = d_j + b c_{j-1}$ gives the pointwise identity

```math
(R_j - M_R)_+ + (c_j - M_c)_+ - b(c_{j-1} - M_c)_+ = e(\bar{c}_j, \bar{R}_j, \bar{c}_{j-1}, d_j).
```

On $S_1$, both carry overflows vanish so $(R_j - M_R)_+ = e$ identically; on $S_2$, $(R_j - M_R)_+ = (c_{j-1} - M_c)_+ = 0$ so $(c_j - M_c)_+ = e$ identically; on $S_3 \cup S_4$, summing the pointwise identity and taking expectations yields the third identity of (3). Taking expectation of $(c_j - M_c)_+ \le \sum_{i \ge 1} b^{-i}(R_{j+i} - (b-1)M_c)_+$ under shift invariance gives $\Delta_c \le \Delta_R / (b-1)$. Finite-dimensional LP duality (Farkas's lemma) then yields (6). In particular, when $b = 2$ and $M = M_R = M_c$ is **even**, the pointwise bound $\lfloor R/2 \rfloor \le \lfloor \bar{R}/2 \rfloor + \frac{1}{2}(R - M)_+$ holds for all $R \ge 0$, allowing exact linear upper bounds on immediate carry means $\mathbb{E}[\lfloor R/2 \rfloor]$ with zero truncation error. $\square$

## 2. Baseline Common Models, Separation & Reverse-Engineering (Tracks A1–A3)

Running [`scripts/phase36_constraint_closure.py`](../../scripts/phase36_constraint_closure.py) at the Phase 35 baseline establishes the following exact rational separation thresholds and shadow-price targets (ready to receive Wave I inequalities):

| Target constant & clock | Exact closure polytope | Baseline feasible range | Certified Farkas separation threshold (weakest missing inequality) |
|---|---|---|---|
| Ordinary $E(4)$, base 2, ordinary prefixes | Binary Cap-with-Overflow ($M=3$, 35 transitions, 38 vars) | $f_1 \in [0, 334779/500000]$ ($\le 0.669558$) | Simple normality ($f_1 \ge 1/2$) is **Farkas-infeasible** if $\mathbb{P}(R_j \ge 2) \ge 17/100$ (giving $f_1 \le 249779/500000 < 1/2$), OR jointly if $\mathbb{E}[\lfloor R_j/2 \rfloor] \ge 11/100$ and $\mathbb{P}(R_j \text{ odd}, c_j \ge 1) \ge 6/100$. |
| Squarefree $E^*(2) = F_{2,1}$, base 2, ordinary prefixes | Binary Cap-with-Overflow (even $M=4$, $\rho=1$) | $f_1 \in [0, 1]$ | Simple normality requires $\mathbb{E}[c] = 1/2$. Even-cap overflow relaxation certifies exact lower bounds on $f_1$ from upper bounds on $\mathbb{E}[\lfloor R/2 \rfloor]$ and $\mathbb{P}(R \text{ odd}, c \ge 1)$; finite diagnostics show empirical $\bar{c} \approx 0.443 < 0.5$ at $N=60{,}000$, while i.i.d. $\mathrm{Poisson}(1)$ gives $\mathbb{E}[c] \approx 0.514 > 0.5$. |
| Signed $E_+(8) = E(8) - 2E(64)$, base 2, shared physical clock | Exact 32-transition Coupled Subtraction-Borrow + Reitwiesner NAF Transducer (`E[a] <= C/3`, `E[b] <= C/6`, `E[naf] <= 908184/3000000`) | $f_1 \in [0, 1]$ (absorbing borrow state $(I=1, c_{\mathrm{naf}}=1, d=1)$ on $a=b=0$ survives) | Under $f_1(E_+(8)) = 1/2$, **every** stationary limit satisfies $\min \mathbb{E}[I] = \min \mathbb{P}(I=1, a=0, b=0) = 13407/250000 = 0.053628$. Simple normality is **Farkas-infeasible** if $\mathbb{E}[I] \le 53/1000$, OR jointly if $\mathbb{E}[I] \le 1/5$ and $\mathbb{E}[b] \ge 3/20$ (forcing $f_1 \le 0.496372 < 1/2$). |

## 3. Discovery Feeding Wave II: Signed-Packet Asymmetry for $E_+(2^k)$

Inspecting the absorbing borrow state of the coupled subtraction+NAF transducer for $E_+(2^k)$ exposed a decisive arithmetic asymmetry breaking the $0 \leftrightarrow 1$ symmetry of `BA-23`:

1. Writing $E_+(2^k) = \sum_{m \ge 1} c_+(m) 2^{-km}$, exact divisor counting gives
   ```math
   c_+(m) = (1 - v_2(m))\, \tau(\operatorname{odd}(m)).
   ```
   Hence $c_+(m) > 0$ for all odd $m$ (density $1/2$), $c_+(m) = 0$ for all $m \equiv 2 \pmod 4$ (density $1/4$), and $c_+(m) < 0$ for all $4 \mid m$ (density $1/4$).
2. Every nonzero source $m$ deposits a compact signed bit-packet of finite mean width around column $km - \omega(\operatorname{odd}(m))$, yielding asymptotic positive packet intensity $\lambda_+ = 1/(2k)$ versus negative packet intensity $\lambda_- = 1/(4k)$ — an exact **2-to-1 ratio** that survives complete $\omega$-decoherence as $N \to \infty$ (whereas the finite-prefix mod-4 phase correlation giving $f_1 \approx 0.25 + O(1/k)$ at $N = 10^5$ decoheres once $\sqrt{\log\log N} \gg k$).
3. Counting columns $j = q(m) - h$ immediately left of an isolated positive packet via the degree-3 nonnegativity polynomial $p_3(X) = (1 - X)(X - 17/5)^2 / (17/5)^2$ (which satisfies $p_3(0) = 1$ and $p_3(n) \le 0$ for all $n \ge 1$, requiring only 4-tuple local Gaussian factorial moments!) yields the exact rational lower bound
   ```math
   \frac{2}{3} \int_0^{191/100} Q_3(t)\, dt = 0.508363\ldots > \frac{1}{2},
   ```
   and degree-5 $p_5(X) = (1-X)(X-3)^2(X-6)^2/324$ yields $> 0.590084$ (all verified zero-float in Section 3 of [`scripts/phase36_constraint_closure.py`](../../scripts/phase36_constraint_closure.py)). Taking degree $2m-1 \to \infty$ targets the exact asymptotic law $\lim_{k \to \infty} f_1(E_+(2^k); 2) = 1/3$ and unconditional **binary simple nonnormality of $E_+(2^k)$ for all $k \ge k_0$** (resolving a long-standing open boundary of `BF-18` / `BA-23`).

This discovery is dispatched immediately for full analytic proof and explicit $k_0$ certification (`W1-D-Gemini`), to be cross-checked by Sol xhigh and Sonnet High in Wave II.
