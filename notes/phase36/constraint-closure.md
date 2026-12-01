# Phase 36 · Track A: Global Constraint Closure Framework

**Lead:** Gemini 4 Neon High (repaired per [R7 review](reviews/r7-stretch-closure-sonnet.md))  
**Starting commit:** `4f395ec6d521132d9c0a890c9ed2c083138691c0` (full Hail baseline `0acb7484555c40ce0429fb73cda10b2de04f071f`)  
**Lean 4 kernel companion:** [`NormalityChecker/CarryClosure.lean`](../../NormalityChecker/CarryClosure.lean) (8 audited declarations; kernel-verified for pointwise split-cap identities, weighted finite-window decompositions, even-cap immediate carry, and finite-window carry monotonicity/overflow; expectation-level stationarity, the $w \to \infty$ limit, and Farkas separation are **Paper proof**)  
**Exact certificate engine:** [`scripts/phase36_constraint_closure.py`](../../scripts/phase36_constraint_closure.py) (5,415 exact zero-float assertions, AST-audited)  
*Cross-model review is not independent human peer review.*

## 1. General Framework (Track A4): The Cap-with-Overflow Marked Constraint-Closure Theorem

Phase 29 (`GF-76`) established exact rational LP / Farkas duality certificates for finite-alphabet stationary symbolic laws. However, the principal open arithmetic targets of Phase 36 — ordinary $E(4)$ and $E(2)$, squarefree $E^*(2) = F_{2,1}$, and signed $E_+(8) = E(8) - 2E(64)$ — couple finite completed digits $d_j \in \{0,\dots,b-1\}$ and finite transducer/mark states $m_j \in \mathcal{M}$ to **unbounded nonnegative integer observables** $(R_j, c_j) \in \mathbb{Z}_{\ge 0}^2$ obeying the exact local carry conservation recurrence

```math
R_j + c_j = d_j + b c_{j-1}.
```

Naive state truncation breaks moment conservation unless overflow tails are explicitly accounted for. Phase 35 (`GF-165`) established asymptotic uniform integrability and first-moment preservation for the joint stationary limits of $(R_j, c_j, d_j)$ in ordinary $E(2^k)$ and weighted squarefree $F_{b,k}$, together with the pointwise geometric tail domination $(c_j - M)_+ \le \sum_{i \ge 1} b^{-i} (R_{j+i} - (b-1)M)_+$.

**Theorem A4.1 (Cap-with-Overflow Marked Constraint Closure, Paper proof; finite LP certificates are Finite certificates).**  
Fix an integer radix $b \ge 2$, finite caps $M_c \ge 1$ and $M_R = (b-1)M_c$, and a finite mark/transducer state set $\mathcal{M}$. Let $\mu$ be any shift-invariant probability law on $(\mathcal{M} \times \{0,\dots,b-1\} \times \mathbb{Z}_{\ge 0}^2)^{\mathbb{Z}}$ obeying $R_j + c_j = d_j + b c_{j-1}$ almost surely with $\mathbb{E}_\mu[R_j] = \rho < \infty$ (without assuming the canonical-floor identity $c_j = \lfloor \sum_{i \ge 1} b^{-i} R_{j+i} \rfloor$, which fails on the all-ones critical seam $R \equiv 1, d \equiv 1, c \equiv 0$; as proved in [S0-Audit-Sonnet §5.3](../phase37/audits/s0-audit-gf176-179-180-sonnet.md), stationarity, the recurrence, $\mathbb{E}_\mu[R_j] < \infty$, and Lean's one-step `carry_window_overflow` automatically force $\mathbb{E}_\mu[c_j] \le \rho/(b-1) < \infty$ and $\Delta_c \le \Delta_R/(b-1)$ directly). Define the capped projection $\bar{R}_j = \min(R_j, M_R)$, $\bar{c}_j = \min(c_j, M_c)$, the capped transition slack

```math
e(\bar{c}_j, \bar{R}_j, \bar{c}_{j-1}, d_j) := d_j + b \bar{c}_{j-1} - \bar{R}_j - \bar{c}_j,
```

and the nonnegative split-cap overflow moments

```math
\Delta_R := \mathbb{E}_\mu[(R_j - M_R)_+], \qquad
\Delta_c := \mathbb{E}_\mu[(c_j - M_c)_+],
```

```math
\Delta_R^{\mathrm{rem}} := \mathbb{E}_\mu[(R_j - M_R)_+ \mathbf{1}_{\bar{R}_j=M_R, (\bar{c}_j=M_c \lor \bar{c}_{j-1}=M_c)}], \qquad
\Delta_c^{\mathrm{rem}} := \mathbb{E}_\mu[(c_j - M_c)_+ \mathbf{1}_{\bar{c}_j=M_c, (\bar{R}_j=M_R \lor \bar{c}_{j-1}=M_c)}].
```

Among the admissible capped transitions, the forced transitions ($\bar{R} < M_R$, $\bar{c}_{\mathrm{in}} < M_c$, $\bar{c}_{\mathrm{out}} < M_c$) have slack $e = 0$ identically; partition the remaining (boundary) admissible transitions into pairwise disjoint sets $S_1 = \{\bar{R}=M_R, \bar{c}_{\mathrm{in}} < M_c, \bar{c}_{\mathrm{out}} < M_c\}$, $S_2 = \{\bar{R} < M_R, \bar{c}_{\mathrm{in}} = M_c, \bar{c}_{\mathrm{out}} < M_c\}$, $S_3 = \{\bar{R} = M_R, \bar{c}_{\mathrm{in}} = M_c, \bar{c}_{\mathrm{out}} < M_c\}$, and $S_4 = \{\bar{c}_{\mathrm{out}} = M_c\}$. Then the projected finite-dimensional distribution $x$ on admissible capped transitions together with $(\Delta_R^{\mathrm{rem}}, \Delta_c^{\mathrm{rem}}, \Delta_c) \ge 0$ satisfies **without truncation error**:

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

On $S_1$, both carry overflows vanish so $(R_j - M_R)_+ = e$ identically; on $S_2$, $(R_j - M_R)_+ = (c_{j-1} - M_c)_+ = 0$ so $(c_j - M_c)_+ = e$ identically; on $S_3 \cup S_4$, summing the pointwise identity and taking expectations yields the third identity of (3). Taking expectation of $(c_j - M_c)_+ \le \sum_{i \ge 1} b^{-i}(R_{j+i} - (b-1)M_c)_+$ under shift invariance and $\mathbb{E}[c] < \infty$ gives $\Delta_c \le \Delta_R / (b-1)$. Finite-dimensional LP duality (Farkas's lemma) then yields (6) for any linear inequalities validly expressed in the polytope variables $(x, \Delta_R^{\mathrm{rem}}, \Delta_c^{\mathrm{rem}}, \Delta_c)$. In particular, when $b = 2$ and $M = M_R = M_c$ is **even**, the exact identity $\lfloor R/2 \rfloor = \lfloor \bar{R}/2 \rfloor + \lfloor (R - M)_+/2 \rfloor$ (`immediate_carry_even_cap`) yields the one-sided linear upper bound $\lfloor R/2 \rfloor \le \lfloor \bar{R}/2 \rfloor + \frac{1}{2}(R - M)_+$ (`immediate_carry_even_cap_le`) with one-sided parity slack $\le \frac{1}{2}\mathbb{P}(R > M, R - M \text{ odd})$, which transfers *lower* bounds on $\mathbb{E}[\lfloor R/2 \rfloor]$ into valid linear LP constraints. $\square$

## 2. Baseline Common Models, Separation & Reverse-Engineering (Tracks A1–A3)

Running [`scripts/phase36_constraint_closure.py`](../../scripts/phase36_constraint_closure.py) at the Phase 35 baseline (with GF-36 / Phase 24 constants $C \in [1339103, 1339116]/10^6$ and $\mathbb{E}[\mathrm{naf}] \le 908184/3000000$, [Phase 24](../phase24/dense-digit-mass-and-lambert.md)) establishes the following exact rational separation thresholds and shadow-price targets on the capped closure polytopes (noting that for $E(4)$, the two scalar examples below are also immediate one-line consequences of $f_1 = \rho - \mathbb{E}[c]$ and $\lfloor (R+c)/2 \rfloor \ge \lfloor R/2 \rfloor + \mathbf{1}_{R \text{ odd}, c \ge 1}$; the LP framework is staged for multi-constraint combinations):

| Target constant & clock | Exact closure polytope | Baseline feasible range | Certified Farkas separation threshold (sufficient inequality on the capped closure variables) |
|---|---|---|---|
| Ordinary $E(4)$, base 2, ordinary prefixes | Binary Cap-with-Overflow ($M=3$, 35 transitions, 38 vars) | $f_1 \in [0, 334779/500000]$ ($\le 0.669558$) | Simple normality ($f_1 \ge 1/2$) is **Farkas-infeasible** if $\mathbb{P}(\bar{R}_j \ge 2) \ge 17/100$ (giving $f_1 \le 249779/500000 < 1/2$; valid also for true $\mathbb{P}(R_j \ge 2)$ since $\bar{R}_j \ge 2 \iff R_j \ge 2$), OR jointly on the capped observables $\mathbb{E}[\lfloor \bar{R}_j/2 \rfloor] \ge 11/100$ and $\mathbb{P}(\bar{R}_j \in \{1,3\}, \bar{c}_j \ge 1) \ge 6/100$. (For the *true* observables $\mathbb{E}[\lfloor R_j/2 \rfloor] \ge 11/100$ and $\mathbb{P}(R_j \text{ odd}, c_j \ge 1) \ge 6/100$, the conclusion $f_1 \le 249779/500000 < 1/2$ holds directly by the elementary pointwise bound $\lfloor (R+c)/2 \rfloor \ge \lfloor R/2 \rfloor + \mathbf{1}_{R \text{ odd}, c \ge 1}$, whereas transferring only the relaxed overflow inequality into the $M=3,4$ LP leaves max $f_1 > 1/2$; see [R7](reviews/r7-stretch-closure-sonnet.md).) |
| Squarefree $E^*(2) = F_{2,1}$, base 2, ordinary prefixes | Binary Cap-with-Overflow (even $M=4$, $\rho=1$) | $f_1 \in [0, 1]$ | Simple normality requires $\mathbb{E}[c] = 1/2$. On the capped upper-bound observables $\mathbb{E}[\lfloor \bar{R}/2 \rfloor] + \Delta_R/2 \le 1/4$ and $\mathbb{P}(\bar{R} \in \{1,3,4\}, \bar{c} \ge 1) \le 1/5$, the LP certifies $\min f_1 = 3/10$; for the *true* observables $\mathbb{E}[\lfloor R/2 \rfloor] \le 1/4$ and $\mathbb{P}(R \text{ odd}, c \ge 1) \le 1/5$, the exact elementary recurrence gives $f_1 \ge 1/10$ while the direction-correct capped LP gives $\min f_1 = 0$ (see [R7](reviews/r7-stretch-closure-sonnet.md)). Finite measurements only: empirical $\bar{c} \approx 0.4423$ ($f_1 \approx 0.5577$) at $N=60{,}000$, while i.i.d. $\mathrm{Poisson}(1)$ gives $\mathbb{E}[c] \approx 0.5140$. |
| Signed $E_+(8) = E(8) - 2E(64)$, base 2, shared physical clock | Exact 32-transition Coupled Subtraction-Borrow + Reitwiesner NAF Transducer (`E[a] <= C/3`, `E[b] <= C/6`, `E[naf] <= 908184/3000000`) | $f_1 \in [0, 1]$ (absorbing borrow state $(I=1, c_{\mathrm{naf}}=1, d=1)$ on $a=b=0$ survives) | Under $f_1(E_+(8)) = 1/2$, **every** stationary limit satisfies $\min \mathbb{E}[I] = \min \mathbb{P}(I=1, a=0, b=0) = 13407/250000 = 0.053628$. Simple normality is **Farkas-infeasible** if $\mathbb{E}[I] \le 53/1000$, OR jointly if $\mathbb{E}[I] \le 1/5$ and $\mathbb{E}[b] \ge 3/20$ (forcing $f_1 \le 0.496372 < 1/2$). |

*Note on Section 4 of `scripts/phase36_constraint_closure.py`.* Its replay checks the algebraic split-cap slack and $S_1$/$S_2$ identities on a finite $E(4)$ carry stream ($M_{\mathrm{src}} = 600$); those checks audit the capping algebra and do not constitute asymptotic evidence about $E(4)$ beyond the carry recurrence.

## 3. Discovery Feeding Wave I/II: Signed-Packet Asymmetry for $E_+(2^k)$

*Evidence labels for this section:* the coefficient identity and exact cubic polynomial integral below are **Kernel-verified** in [`NormalityChecker/SignedLambertAsymmetry.lean`](../../NormalityChecker/SignedLambertAsymmetry.lean) and **Finite certificate** in `scripts/phase36_constraint_closure.py`; the Poisson factorial-moment model in this discovery section was **Open** when written here and is now proved unconditionally (**Paper proof + Finite certificate**) for all $k \ge 78$ ($E_+(2^k)$) and $k \ge 76$ ($E_+^*(2^k)$) in [Track D+ (`W1-D-Gemini`)](w1-eplus-simple-nonnormality-gemini.md) and [Tracks C/D (`W1-CD-Sol`)](w1-squarefree-signed-sol.md) (adversarially reconstructed in [R6](reviews/r6-eplus-asymmetry-sol.md) and [R1](reviews/r1-squarefree-signed-sonnet.md)).

Inspecting the absorbing borrow state of the coupled subtraction+NAF transducer for $E_+(2^k)$ exposed a decisive arithmetic asymmetry breaking the $0 \leftrightarrow 1$ symmetry of `BA-23`:

1. Writing $E_+(2^k) = \sum_{m \ge 1} c_+(m) 2^{-km}$, exact divisor counting gives
   ```math
   c_+(m) = (1 - v_2(m))\, \tau(\operatorname{odd}(m)).
   ```
   Hence $c_+(m) > 0$ for all odd $m$ (density $1/2$), $c_+(m) = 0$ for all $m \equiv 2 \pmod 4$ (density $1/4$), and $c_+(m) < 0$ for all $4 \mid m$ (density $1/4$).
2. Every nonzero source $m$ deposits a compact signed bit-packet of finite mean width around column $km - \omega(\operatorname{odd}(m))$, yielding asymptotic positive packet intensity $\lambda_+ = 1/(2k)$ versus negative packet intensity $\lambda_- = 1/(4k)$ — an exact **2-to-1 ratio** that survives complete $\omega$-decoherence in the iterated limit $N \to \infty$ followed by $k \to \infty$ (whereas the finite-prefix mod-4 phase correlation giving $f_1 \approx 0.25 + O(1/k)$ at $N = 10^5$ decoheres once $\sqrt{\log\log N} \gg k$).
3. In the large-$k$ Poisson factorial-moment model (where $\frac{2}{3} \int_0^{t_{\max}} Q(t)\, dt$ gives the asymptotic lower bound on $\liminf_{N \to \infty} f_0(E_+(2^k); N)$ obtained by applying an integer-nonpositive polynomial $p(X) = \sum c_j X^{\underline{j}}$ with $p(0) = 1$, $p(n) \le 0$ for $n \ge 1$, to the competitor count $X$ in a scaled window of width $t_{\max}$), the degree-3 polynomial $p_3(X) = (1 - X)(X - 17/5)^2 / (17/5)^2$ (requiring only 4-tuple local Gaussian factorial moments) yields the exact kernel-verified integral
   ```math
   \frac{2}{3} \int_0^{191/100} Q_3(t)\, dt = \frac{3526006879}{6936000000} = 0.508363\ldots > \frac{1}{2},
   ```
   and the degree-5 polynomial $p_5(X) = (1-X)(X-3)^2(X-6)^2/324$ yields $\frac{2}{3}\int_0^{272/100} Q_5(t)\, dt > 0.590084$ (note that the Track A script checks only $Q_5(272/100) > 0$; the full unconditional arithmetic proofs and certified explicit thresholds $k \ge 78$ for $E_+(2^k)$ and $k \ge 76$ for $E_+^*(2^k)$ are established in [`w1-eplus-simple-nonnormality-gemini.md`](w1-eplus-simple-nonnormality-gemini.md) and [`w1-squarefree-signed-sol.md`](w1-squarefree-signed-sol.md)).
