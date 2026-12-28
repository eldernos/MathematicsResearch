# Phase 94 Wave 1 · Package C: What Information About the Original Arithmetic Survives a Change of Scale?

**Execution base:** commit `954b0438fb6298dbc4b98f697540549ffdd8061d` (`research/phase-94-fourier-and-structure`).  
**Companion files:** [Interpolation.md](Interpolation.md) (C3 Artin positive-interpolation experiment and route closure), [verify.py](verify.py), [expected.txt](expected.txt), [.gitattributes](.gitattributes).

## Verdicts, Scope, and Evidence Classification

- **C1 (Deterministic scale-survival criterion — `Paper proof` + `Finite certificate` + `Open` target):**
  - We formulate an exact deterministic scale-survival criterion in ordinary digit time starting from the actual initial state $S_0$ (no random parameter, no destructive smoothing), using both the **pair-divergence count** $N_T(d_1, d_2)$ (with its signed pair-correlation refinement $S_T^{\mathrm{pair}}(d)$ and diagonal/short-lag decomposition) and a parallel **signed potential** $\Phi(S_n)$ with visit reward and boundary cost.
  - **Exact theorems proved:**
    - *Theorem C1.1 (Telescoping pair-divergence & Fourier/discrepancy transfer, `Paper proof`):* Quantitative lower bounds on the relative pair-divergence ratio $\rho_T(d, d+1) = N_T(d, d+1)/E_T(d) = \frac{1}{2} - \eta_T(d)$ telescope multiplicatively to exact bounds on $\ell^2$-word discrepancy $\mathcal{D}_{2,T}(r)^2$, $\ell^1$-word discrepancy, extreme circle discrepancy $D_T(x;2)$, and every integer Fourier mode $\frac{1}{T}\sum_{n=0}^{T-1} e(h 2^n x)$. At depth $1 \to 2$ alone, $\frac{V_{\mathrm{chg}}(T)}{T} \ge \frac{1}{4}\rho_T(1,2) - \frac{1}{T}$, so $\liminf_{T\to\infty}\rho_T(1,2) > 0$ already forces positive lower transition density and $D^+(x;2) < 1$.
    - *Theorem C1.2 (Candid smuggling / algebraic equivalence audit, `Paper proof`):* For a single deterministic orbit, the full vanishing-deficit premise $\forall d < r,\;\eta_T(d) \to 0$ is **algebraically equivalent** to depth-$r$ word normality $\mathcal{D}_{2,T}(r) \to 0$ (already at $d = 0$, $\eta_T(0) = \frac{1}{2}(c_T(0)/T - c_T(1)/T)^2$ is simple normality). Even the weakest positive-divergence premise $\liminf \rho_T(1,2) > 0$ directly asserts positive lower binary transition density — the `Open` Missing Lemma of Phase 90 (`CC-98`). Thus pair-divergence bounds are a **lossless reformulation of scale survival**, not a free shortcut around the target.
    - *Theorem C1.3 (Signed-potential dichotomy, `Paper proof`):* A **uniformly bounded** one-step visit-reward potential ($|\Phi(S_n)| \le B$) forces bounded gaps ($g_j \le \lfloor 2B/\beta \rfloor + 1$): it holds on Sturmian $\xi_{\mathrm{Fib}}$ (`GF-648`) and **fails on every disjunctive or normal number** (including Champernowne $x_{\mathrm{Ch}}$), as well as on every Phase 89 sparse control. A **sublinearly bounded** potential ($|\Phi(S_N)| = o(N)$) is **necessary and sufficient** for positive lower visit density $\liminf N^{-1}\sum V(S_n) \ge \beta/\alpha > 0$, explicitly ruling out `GF-632`, `GF-633`, and `GF-634`.
    - *Barrier C1.4 (Point-mass, destructive smoothing, and moving-ensemble transfer obstruction, `Paper proof`):* A Dirac point mass $\delta_x$ has zero Fourier decay ($|\widehat{\delta_x}(h)| \equiv 1$); smoothing at scale $\varepsilon > 0$ destroys coupling to $x$ beyond horizon $N_\varepsilon = \lfloor \log_2(1/\varepsilon) \rfloor$; the empirical orbit measure $\mu_N^{\mathrm{emp}}$ makes Fourier decay circular with Weyl's criterion; and Phase 93's fair-parity independence (`Coupled/README.md` Fact 1.1) collapses on a fixed deterministic input.
    - *Theorem C1.5 (Solvable control proof on binary Champernowne $x_{\mathrm{Ch}}$, `Paper proof` + `Finite certificate`):* Starting from $S_0 = (1, 1, 0)$, the deterministic successor rule yields exact complete-width transition counts $V_{\mathrm{chg}}(T_u) = (T_u - 1)/2$ ($\Phi_{\mathrm{Ch}}(S_{T_u}) = 1/2$ identically for all $u \ge 1$), partial-width bound $|\Phi_{\mathrm{Ch}}(S_N)| \le 2^{u-2} + (u+2)/2 = O(N/\log N)$, and the exact leading pair-divergence law $\eta_{T_u}(d) = \frac{1}{2(u-1)^2} + O_d(u^{-3}) \sim \frac{1}{2(\log_2 T_u)^2} \to 0$, matching Theorem C1.1's telescoping bound to the exact leading constant.
    - *Target $\ln 2$ (`BC-09`):* Remains **`Open`**. The exact first unsupported implication is isolated in §1.6.
- **C2 (Five-control diagnostic matrix & operational classification — `Paper proof` + `Finite certificate`):**
  - All five mandatory controls (`GF-633` prescribed-prefix collapse, `GF-634` stationary-law oscillation, `GF-648` Fibonacci Sturmian, Phase 93 `Slow.md` computable slow witness, and $X = (1+\sqrt{1+4Y})/2$ scalar-vs-joint) are tested against eight candidate implications (I1–I8) in §2.1–§2.2. We record explicitly that `GF-648` has positive transition density $2\varphi^{-2} > 0$ and therefore **cannot** by itself refute a positive-transition-density claim.
  - §2.3 classifies the six unmodified constants $\pi$ (`BC-08`), $\ln 2$ (`BC-09`), $e$ (`BC-16`), $\sqrt{2}$ (`BC-01`), $\phi$ (`BC-04`), and $\zeta(3)$ (`BC-22`) alongside proved constructions strictly by currently proved hypotheses, cleanly separating inherent impossibility inside explicitly defined method classes from our current inability to prove.
- **C3 (Artin positive-interpolation experiment — `ROUTE_CLOSED`, see [Interpolation.md](Interpolation.md)):**
  - Directly audited OpenAI's December 25, 2026 preprint (`github.com/openai/math`, commit `0364b3e06d1c3b91010358658966a9ae79491f15`, `External input`, unrefereed). Proved exact Fejér–Riesz duality on $\mathbb{T}$, exact $4T+15$ linear conditioning blowup for discrete half-line positive Hermite interpolation, and exact two-history matching separation. Route cleanly closed with zero retired searches relaunched.

**Evidence boundaries:** `Paper proof` covers all asymptotic theorems and barriers; `Finite certificate` ([verify.py](verify.py), [expected.txt](expected.txt)) certifies exact integer/`Fraction` identities on finite instances only and establishes no asymptotic limit; `External input` labels published literature and unrefereed external preprints; `Open` marks every unresolved classical-constant distributional property (`BC-01`, `BC-04`, `BC-08`, `BC-09`, `BC-16`, `BC-22` remain untouched and `Open`). Cross-model review is not independent human peer review.

---

## 1. C1 · A Deterministic Scale-Survival Criterion

### 1.1 Notation, Quantifiers, and Deterministic State Models

Unmarked logarithms are natural. For an irrational real $x \in (0, 1)$, write $\theta_n = \{2^n x\} \in (0, 1)$ ($n \ge 0$), binary digits $b_{n+1} = \lfloor 2 \theta_n \rfloor \in \{0, 1\}$, depth-$d$ prefix word $W_d(n) = (b_{n+1}, \dots, b_{n+d}) \in \{0, 1\}^d$ (with $W_0(n) = \varnothing$), nearest integer $P_n = \lfloor 2^n x + 1/2 \rfloor$, signed remainder $e_n = 2^n x - P_n \in (-1/2, 1/2)$, and signed carry $k_n = P_{n+1} - 2 P_n = 2 e_n - e_{n+1} = b_{n+2} - b_{n+1} \in \{-1, 0, 1\}$. Put $e(t) = e^{2\pi i t}$. For a horizon $T \ge 1$ and $d \ge 0$, using $d - 1$ lookahead bits (1 lookahead bit for transitions):

~~~math
c_T(w) := \#\{0 \le n < T : W_d(n) = w\}, \qquad
E_T(d) := \sum_{w \in \{0,1\}^d} c_T(w)^2 = \#\{(m, n) \in [0, T)^2 : W_d(m) = W_d(n)\},
~~~
~~~math
V_{\mathrm{chg}}(T) := \#\{0 \le n < T : k_n \ne 0\} = \#\{0 \le n < T : b_{n+1} \ne b_{n+2}\}.
~~~

We compare one **target initialized arithmetic source** and one **solvable deterministic control** (alongside the contrasting **random-input control** from Phase 93):

1. **Target initialized arithmetic source ($x = \ln 2$, `BC-09`):** From Phase 90 [Logarithms §4](../../phase90/Logarithms/README.md), define the initialized doubling/Taylor state in ordinary digit time $n \ge 0$ by
   ~~~math
   S_n = (n, P_n, N_n, L_n, e_n), \qquad L_n = \mathrm{lcm}(1, \dots, n),\qquad N_n = L_n \sum_{j=1}^{n} \frac{2^{n-j}}{j} \in \mathbb{Z},
   ~~~
   with actual initial state $S_0 = (0, 1, 0, 1, \ln 2 - 1)$ and deterministic update $S_{n+1} = T_{\ln 2}(S_n)$:
   ~~~math
   L_{n+1} = \mathrm{lcm}(L_n, n+1),\qquad
   N_{n+1} = \frac{L_{n+1}}{L_n}\, 2 N_n + \frac{L_{n+1}}{n+1},\qquad
   2^n \ln 2 = \frac{N_n}{L_n} + \rho_n,
   ~~~
   where $\rho_n = \sum_{k=1}^\infty \frac{2^{-k}}{n+k} \in \bigl(\frac{1}{2(n+1)}, \frac{1}{n+1}\bigr)$, $\theta_n = \{N_n/L_n + \rho_n\}$, $P_n = \lfloor N_n/L_n + \rho_n + 1/2 \rfloor$, and $e_n = N_n/L_n + \rho_n - P_n$. The observables are the circle characters $f_h(S_n) = e(h\theta_n)$ ($h \in \mathbb{Z}\setminus\{0\}$), the centered word indicators $f_w(S_n) = \mathbf{1}_{W_d(n) = w} - 2^{-d}$, the next-bit Rademacher sign $\sigma_d(S_n) = 1 - 2 b_{n+d+1} \in \{-1, +1\}$, and the transition indicator $V_{\mathrm{chg}}(S_n) = |k_n| = \mathbf{1}_{b_{n+1} \ne b_{n+2}}$.
2. **Solvable deterministic control (binary Champernowne $x_{\mathrm{Ch}} = 0.11011100101\dots_2$):** Exact successor state $S_n = (r_n, a_n, j_n)$ where $a_n \in [2^{r_n - 1}, 2^{r_n})$ is the current positive integer of binary width $r_n \ge 1$ and $j_n \in \{0, \dots, r_n - 1\}$ is the bit offset (MSB first). Actual initial state $S_0 = (1, 1, 0)$. Deterministic update $T_{\mathrm{Ch}}(r, a, j) = (r, a, j+1)$ if $j < r - 1$; $(r, a+1, 0)$ if $j = r - 1$ and $a + 1 < 2^r$; and $(r+1, 2^r, 0)$ if $j = r - 1$ and $a = 2^r - 1$. The bit observable $b_{n+1} = \lfloor a_n / 2^{r_n - 1 - j_n} \rfloor \bmod 2$ is a pure function of $S_n$, with complete-width endpoints $T_u = (u - 1) 2^u + 1$ ($u \ge 1$).
3. **Contrasting stochastic control (Phase 93 fair-parity coupled transducer):** State $(C_1, M_1, C_2, M_2) \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ driven by $B \sim \mathrm{Ber}(1/2)^{\mathbb{N}}$ ([Coupled/README.md](../../phase93/Coupled/README.md) §1.1). Crucially, its full-entropy proof relies on Fact 1.1: under fair i.i.d. inputs, the future block $B_{0:k}$ is **independent** of the state $S$ at every weak* random-cut limit $\nu_\infty$. No deterministic single-orbit point mass shares this premise (§1.4).

### 1.2 Concrete Pair-Divergence Test and Signed Pair-Correlation Refinement

For any integers $0 \le d_1 < d_2$, horizon $T \ge 1$, and lag cutoff $1 \le H \le T$, define the **pair-divergence count**

~~~math
N_T(d_1, d_2) := \#\bigl\{(m, n) \in \{0, \dots, T - 1\}^2 : W_{d_1}(m) = W_{d_1}(n) \;\text{and}\; W_{d_2}(m) \ne W_{d_2}(n)\bigr\}.
~~~

Because $W_{d_2}(m) = W_{d_2}(n)$ implies $W_{d_1}(m) = W_{d_1}(n)$, we have the exact algebraic decomposition

~~~math
N_T(d_1, d_2) = E_T(d_1) - E_T(d_2) = \sum_{u \in \{0,1\}^{d_1}} \left(c_T(u)^2 - \sum_{v \in \{0,1\}^{d_2 - d_1}} c_T(uv)^2\right).
~~~

**Explicit separation of diagonal and short-lag terms:**
- *Diagonal pairs ($m = n$):* Always satisfy $W_{d_2}(m) = W_{d_2}(n)$, contributing $+T$ to both $E_T(d_1)$ and $E_T(d_2)$, and identically **$0$** to $N_T(d_1, d_2)$.
- *Short-lag pairs ($1 \le |m - n| < H$):* Define $N_T^{\mathrm{short}}(d_1, d_2; H) := \#\{(m, n) : 1 \le |m-n| < H,\, W_{d_1}(m) = W_{d_1}(n),\, W_{d_2}(m) \ne W_{d_2}(n)\} \le 2(H - 1)T$.
- *Long-lag pairs ($|m - n| \ge H$):* $N_T^{\mathrm{long}}(d_1, d_2; H) := N_T(d_1, d_2) - N_T^{\mathrm{short}}(d_1, d_2; H)$.

By Cauchy–Schwarz on the $2^{d_2 - d_1}$ continuations of each $u \in \{0,1\}^{d_1}$, $\sum_v c_T(uv)^2 \ge 2^{-(d_2 - d_1)} c_T(u)^2$, with exact nonnegative variance deficit

~~~math
\bigl(1 - 2^{-(d_2 - d_1)}\bigr) E_T(d_1) - N_T(d_1, d_2)
= \sum_{u \in \{0,1\}^{d_1}} \sum_{v \in \{0,1\}^{d_2 - d_1}} \bigl(c_T(uv) - 2^{-(d_2 - d_1)} c_T(u)\bigr)^2 \ge 0.
~~~

For unit scale steps $d_1 = d$, $d_2 = d + 1$, define the **relative pair-divergence ratio** $\rho_T(d, d+1) := N_T(d, d+1) / E_T(d) \in [0, 1/2]$, the **relative divergence deficit** $\eta_T(d) := \frac{1}{2} - \rho_T(d, d+1) \in [0, 1/2]$, and the **signed depth-$d$ pair correlation**

~~~math
S_T^{\mathrm{pair}}(d) := \sum_{\substack{0 \le m, n < T \\ W_d(m) = W_d(n)}} \sigma_d(m) \sigma_d(n)
= T + S_T^{\mathrm{pair,short}}(d; H) + S_T^{\mathrm{pair,long}}(d; H).
~~~

Expanding $(c_T(u0) - c_T(u1))^2 = (c_T(u0) + c_T(u1))^2 - 4 c_T(u0) c_T(u1)$ gives the **exact identity**

~~~math
S_T^{\mathrm{pair}}(d) = \sum_{u \in \{0,1\}^d} \bigl(c_T(u0) - c_T(u1)\bigr)^2 = 2 E_T(d+1) - E_T(d) = E_T(d) - 2 N_T(d, d+1) = 2 \eta_T(d)\, E_T(d).
~~~

#### Theorem C1.1 (Telescoping Scale-Survival Inequality: Pair Divergence $\implies$ Discrepancy, Fourier Modes, and Transitions)

**Status:** `Paper proof` (unconditional for every binary orbit and every $T \ge 1, r \ge 1$).

Define the $\ell^2$-word discrepancy $\mathcal{D}_{2, T}(r)^2 := \sum_{w \in \{0,1\}^r} (c_T(w)/T - 2^{-r})^2 = E_T(r)/T^2 - 2^{-r}$.

1. **Exact multiplicative telescoping:** Because $E_T(0) = T^2$ and $E_T(d+1) = (\frac{1}{2} + \eta_T(d)) E_T(d)$ for every $d \ge 0$,
   ~~~math
   \frac{E_T(r)}{T^2} = 2^{-r} \prod_{d=0}^{r-1} \bigl(1 + 2\eta_T(d)\bigr), \qquad
   \mathcal{D}_{2, T}(r)^2 = 2^{-r} \left(\prod_{d=0}^{r-1} \bigl(1 + 2\eta_T(d)\bigr) - 1\right)
   \le 2^{-r} \left(\exp\!\Bigl(2\sum_{d=0}^{r-1} \eta_T(d)\Bigr) - 1\right).
   ~~~
2. **Transfer to $\ell^1$ word discrepancy, extreme circle discrepancy, and integer Fourier modes:** Putting $\Delta_T(r) := \sqrt{\prod_{d=0}^{r-1}(1 + 2\eta_T(d)) - 1} = 2^{r/2}\mathcal{D}_{2, T}(r)$, we have for every $r \ge 1$ and every $h \in \mathbb{Z} \setminus \{0\}$:
   ~~~math
   \sum_{w \in \{0,1\}^r} \left|\frac{c_T(w)}{T} - 2^{-r}\right| \le \Delta_T(r), \qquad
   D_T(x; 2) \le 2^{1-r} + \frac{1}{2}\Delta_T(r), \qquad
   \left|\frac{1}{T}\sum_{n=0}^{T-1} e(h 2^n x)\right| \le \pi |h| 2^{-r} + \Delta_T(r).
   ~~~
   In particular, if $\lim_{T\to\infty} \eta_T(d) = 0$ for every fixed $d \ge 0$, then $x$ is base-$2$ normal ($D_T(x;2) \to 0$ and $\frac{1}{T}\sum_{n=0}^{T-1} e(h 2^n x) \to 0$ for every $h \ne 0$).
3. **Depth-$1 \to 2$ positive-divergence criterion for transitions and $D^+ < 1$:** For every $T \ge 1$,
   ~~~math
   \frac{V_{\mathrm{chg}}(T)}{T} \ge \frac{N_T(1, 2)}{2 T^2} \ge \frac{1}{4}\rho_T(1, 2).
   ~~~
   (Using 1-bit lookahead in $V_{\mathrm{chg}}(T)$, no $-1/T$ boundary loss occurs; restricting transitions to wholly inside the first $T$ bits costs at most $-1/T$.) Consequently, $\liminf_{T\to\infty} \rho_T(1, 2) > 0$ implies $\liminf_{T\to\infty} V_{\mathrm{chg}}(T)/T > 0$ and hence $\limsup_{T\to\infty} D_T(x; 2) < 1$ (by `GF-322`).
4. **Uniform positive divergence implies positive Rényi-2 word entropy:** If $\rho_T(d, d+1) \ge \gamma > 0$ for all $0 \le d < r$, then $E_T(r)/T^2 \le (1 - \gamma)^r$, forcing $-\frac{1}{r}\log_2(E_T(r)/T^2) \ge \log_2\frac{1}{1-\gamma} > 0$ (which rules out Sturmian and all zero-entropy orbits).

*Proof.*
(1) Iterating $E_T(d+1)/E_T(d) = 1 - \rho_T(d, d+1) = \frac{1}{2}(1 + 2\eta_T(d))$ from $E_T(0) = T^2$ gives the exact product identity, and $1 + u \le e^u$ gives the exponential upper bound.
(2) Cauchy–Schwarz over the $2^r$ words gives $\sum_w |c_T(w)/T - 2^{-r}| \le 2^{r/2}\mathcal{D}_{2,T}(r) = \Delta_T(r)$. Since $\sum_w (c_T(w)/T - 2^{-r}) = 0$, every subset $A \subseteq \{0,1\}^r$ satisfies $|\sum_{w \in A}(c_T(w)/T - 2^{-r})| \le \frac{1}{2}\Delta_T(r)$; bracketing any interval $[u, v) \subset [0, 1)$ between inner and outer unions of depth-$r$ dyadic cells adds length error at most $2 \cdot 2^{-r}$, proving the $D_T(x;2)$ bound. For $h \in \mathbb{Z}\setminus\{0\}$, let $a_w := 2^r \int_{I_w} e(h t)\, dt$ be the cell average on $I_w = [k 2^{-r}, (k+1) 2^{-r})$. Then $\sum_w 2^{-r} a_w = \int_0^1 e(h t)\, dt = 0$, $|a_w| \le 1$ (so $\sum_w |a_w|^2 \le 2^r$), and for every $\theta \in I_w$,
~~~math
|e(h\theta) - a_w| \le 2^r \int_{I_w} |e(h\theta) - e(h t)|\, dt \le 2\pi |h| \cdot 2^r \int_{I_w} |\theta - t|\, dt \le 2\pi |h| \cdot 2^{-r-1} = \pi |h| 2^{-r},
~~~
since $\max_{\theta \in [0, L]} L^{-1}\int_0^L |\theta - t|\, dt = L/2$. Writing $\frac{1}{T}\sum_{n=0}^{T-1} e(h\theta_n) = \frac{1}{T}\sum_{n=0}^{T-1}(e(h\theta_n) - a_{W_r(n)}) + \sum_w (c_T(w)/T - 2^{-r}) a_w$ and applying Cauchy–Schwarz to the second term proves the Fourier bound.
(3) By definition, $N_T(1, 2) = 2 c_T(00) c_T(01) + 2 c_T(10) c_T(11) \le 2(c_T(00) + c_T(11))(c_T(01) + c_T(10)) \le 2 T \cdot V_{\mathrm{chg}}(T)$ (since $c_T(01) + c_T(10) = V_{\mathrm{chg}}(T)$ with 1-bit lookahead). Also $E_T(1) = c_T(0)^2 + c_T(1)^2 \ge T^2/2$ by Cauchy–Schwarz, so $N_T(1, 2)/(2T^2) = (E_T(1)/(2T^2))\rho_T(1, 2) \ge \frac{1}{4}\rho_T(1, 2)$.
(4) Follows immediately from $E_T(d+1) = (1 - \rho_T(d, d+1)) E_T(d) \le (1 - \gamma) E_T(d)$. $\square$

**Van der Corput differencing check:** Applying van der Corput's inequality at lag $1 \le H \le T$ to $F_T(h) = \sum_{n=0}^{T-1} e(h 2^n x)$ yields

~~~math
\left|\frac{1}{T}\sum_{n=0}^{T-1} e(h 2^n x)\right|^2 \le \frac{T + H - 1}{T H} + \frac{2(T + H - 1)}{T^2 H}\sum_{r=1}^{H-1}\left(1 - \frac{r}{H}\right) \operatorname{Re}\sum_{n=0}^{T-1-r} e\bigl(h(2^r - 1) 2^n x\bigr).
~~~

Notice that van der Corput shifts the frequency from $h$ to $h(2^r - 1)$ along the **same** deterministic orbit $\{2^n x\}$: it trades one exponential sum for $H - 1$ exponential sums of the same kind, never reducing a deterministic orbit sum to an independent increment.

#### Theorem C1.2 (Candid Smuggling / Algebraic Equivalence Audit)

**Status:** `Paper proof`.

1. **Exact equivalence for full normality:** For every binary orbit and every fixed $r \ge 1$,
   ~~~math
   \max_{0 \le d < r} \eta_T(d) \to 0 \;\;(T \to \infty)
   \qquad\Longleftrightarrow\qquad
   \mathcal{D}_{2, T}(r) \to 0 \;\;(T \to \infty).
   ~~~
   Already at $d = 0$, $\eta_T(0) = \frac{1}{2}\bigl(\frac{c_T(0) - c_T(1)}{T}\bigr)^2$ is algebraically identical to simple normality.
2. **Smuggling verdict for the weaker depth-$1\to 2$ bound:** The premise $\liminf_{T\to\infty}\rho_T(1,2) > 0$ is **strictly stronger** than positive lower transition density (for $x = 1/3 = 0.\overline{01}_2$, $V_{\mathrm{chg}}(T)/T = 1$ while $c_T(00) = c_T(11) = 0$ gives $\rho_T(1,2) = 0$) and strictly stronger than simple normality (for Euler's pentagonal constant $E_2$, `BC-27`, $\eta_T(0) \to 0$ and $\rho_T(0,1) \to 1/2$, while $\rho_T(1,2) \to 0$ and $D_T \to 1$). Nevertheless, proving $\liminf_{T\to\infty} \rho_T(1,2) > 0$ on $\ln 2$ directly asserts $V_{\mathrm{chg}}(T) \ge c T$ (Theorem C1.1(3)), i.e., **the exact `Open` Missing Lemma of Phase 90 (`CC-98`)**. Thus $N_T(d_1, d_2)$ is a sharp diagnostic of what must survive across scales, not a premise weaker than the target.

*Proof of (1).* ($\Rightarrow$) is Theorem C1.1(1). ($\Leftarrow$) If $\mathcal{D}_{2, T}(r) \to 0$, then by marginalization $\mathcal{D}_{2, T}(d) \to 0$ for every $0 \le d \le r$, so $E_T(d)/T^2 = 2^{-d} + \mathcal{D}_{2,T}(d)^2 \to 2^{-d}$, whence $1 + 2\eta_T(d) = 2 E_T(d+1)/E_T(d) \to 1$ and $\eta_T(d) \to 0$. $\square$

### 1.3 Parallel Signed-Potential Check

Let $V(S_n) \in \{0, 1\}$ be a visit indicator (specifically $V(S_n) = V_{\mathrm{chg}}(S_n) = |k_n|$) and let $\Phi : \mathcal{S} \to \mathbb{R}$ be a signed potential satisfying the **one-step visit-reward inequality**

~~~math
\Phi(S_{n+1}) - \Phi(S_n) \ge \beta - \alpha\, V(S_n) \qquad (\forall n \ge 0,\; \text{fixed } \alpha, \beta > 0).
~~~

#### Theorem C1.3 (Signed-Potential Dichotomy: Bounded vs Sublinear Boundary Cost)

**Status:** `Paper proof`.

1. **Uniformly bounded potential ($|\Phi(S_n)| \le B$ for all $n \ge 0$):**
   - Telescoping gives $N^{-1}\sum_{n=0}^{N-1} V(S_n) \ge \frac{\beta}{\alpha} - \frac{2B}{\alpha N}$, hence $\liminf_{N\to\infty} N^{-1}\sum_{n=0}^{N-1} V(S_n) \ge \frac{\beta}{\alpha} > 0$.
   - **Gap-cap obstruction:** On any monochromatic miss run of length $L$ where $V(S_n) = 0$ for $n_0 \le n < n_0 + L$, summing gives $2B \ge \Phi(S_{n_0 + L}) - \Phi(S_{n_0}) \ge \beta L$, forcing **$L \le 2B/\beta$** (bounded gaps!).
   - Consequently, a uniformly bounded one-step potential holds on the Fibonacci Sturmian control $\xi_{\mathrm{Fib}}$ (`GF-648`, with $\Phi(S_n) \in \{0, 1\}$ equal to consecutive zero-transition count and $\beta = 1, \alpha = 3$), **excludes** all Phase 89 sparse controls (`GF-632`, `GF-633`, `GF-634`), **and also fails on every disjunctive or base-$2$ normal number** (including $x_{\mathrm{Ch}}$ and a.e. real), because normal numbers contain arbitrarily long runs $0^L$.
2. **Sublinearly bounded potential ($\limsup_{N\to\infty} \Phi(S_N)/N \le 0$ with $\Phi(S_0)$ finite, in particular $|\Phi(S_N)| = o(N)$):**
   - **Exact equivalence:** There exists a signed potential $\Phi$ satisfying $\Phi(S_{n+1}) - \Phi(S_n) \ge \beta - \alpha V(S_n)$ and $\limsup_{N\to\infty} \Phi(S_N)/N \le 0$ **if and only if** $\liminf_{N\to\infty} N^{-1}\sum_{n=0}^{N-1} V(S_n) \ge \beta/\alpha > 0$.
   - **Exact obstruction on Phase 89 sparse controls (`GF-632`, `GF-633`, `GF-634`):** On `GF-632` and `GF-633` (for all large $N$) and on `GF-634` (along the zero-epoch endpoints $N_s = 2^{a_{s+1}}$), $V_{\mathrm{chg}}(N) = \Theta(G(N)) = o(N)$, so every potential obeying the one-step reward inequality must blow up linearly: $\Phi(S_N) \ge \Phi(S_0) + (\beta - o(1)) N$, violating sublinear boundary cost (and already on a single zero shell-spacing run of length $q_m = 2^m/h_m \to \infty$, $\Phi$ increases by at least $\beta q_m$).

*Proof of (2).* ($\Rightarrow$) Summing gives $\alpha N^{-1}\sum_{n=0}^{N-1} V(S_n) \ge \beta - (\Phi(S_N) - \Phi(S_0))/N$, and taking $\liminf$ yields $\ge \beta/\alpha$. ($\Leftarrow$) Put $\Phi(S_n) := \sum_{k=0}^{n-1}(\beta - \alpha V(S_k))$, which satisfies $\Phi(S_{n+1}) - \Phi(S_n) = \beta - \alpha V(S_n)$ identically and $\limsup_{N\to\infty} \Phi(S_N)/N = \beta - \alpha \liminf_{N\to\infty} N^{-1}\sum_{k=0}^{N-1} V(S_k) \le 0$. $\square$

### 1.4 Point-Mass, Destructive Smoothing, and Moving-Ensemble Transfer Obstruction

#### Barrier C1.4 (Why Stochastic/Fourier Methods Do Not Transfer Without a Pointwise Bridge)

**Status:** `Paper proof`.

1. **Zero Fourier decay of a point mass:** For any fixed real $x \in \mathbb{R}$, the Dirac measure $\delta_x$ on $\mathbb{T}$ satisfies $|\widehat{\delta_x}(h)| = |e(-h x)| = 1$ for every $h \in \mathbb{Z}$. No Fourier-decay criterion (neither polynomial decay as in Phase 93 `GF-665` nor subexponential decay $T(H) \le e^{-A\sqrt{\log H}}$ as in Phase 94 A) applies to $\delta_x$.
2. **Destructive smoothing horizon:** Convolving $\delta_x$ with a probability kernel $K_\varepsilon$ of scale $\varepsilon > 0$ ($\mu_\varepsilon = \delta_x * K_\varepsilon$) creates Fourier decay $|\widehat{\mu_\varepsilon}(h)| = |\widehat{K_\varepsilon}(h)| \to 0$ as $|h| \to \infty$, so $\mu_\varepsilon$-almost every $y$ is absolutely normal. However, $\mu_\varepsilon(\{x\}) = 0$, and the binary orbits $\{2^n y\}$ and $\{2^n x\}$ decouple completely once $2^n \varepsilon \gtrsim 1$, i.e. past horizon $N_\varepsilon = \lfloor \log_2(1/\varepsilon) \rfloor$. Sending $\varepsilon \to 0$ to track arbitrarily long horizons $N \le N_\varepsilon$ forces $|\widehat{\mu_\varepsilon}(h)| = 1 - O(\varepsilon |h|) \to 1$ at every fixed frequency $h$, destroying Fourier decay before $N \to \infty$.
3. **Moving ensembles of prefixes and failure of Fact 1.1:**
   - The empirical orbit measure $\mu_N^{\mathrm{emp}} = \frac{1}{N}\sum_{n=0}^{N-1}\delta_{\theta_n}$ has Fourier coefficients $\widehat{\mu_N^{\mathrm{emp}}}(h) = \frac{1}{N}\sum_{n=0}^{N-1} e(-h 2^n x)$, which are the target Weyl sums themselves.
   - For a moving ensemble of rational approximants $\nu_N$ (such as shifted Taylor heads $H_2(v) + m/B$ of Phase 86 §3), an average bound over $\nu_N$ transfers to the single fixed point $x = \ln 2$ **only** if one proves an explicit coupling depth exceeding the tested horizon **and** rules out that $x$ falls in the exceptional $\nu_N$-set of measure $o(1)$ (a single point always has measure $0$ under an atomless or shrinking-weight ensemble).
   - In Phase 93's fair-parity proof (`Coupled/README.md` Fact 1.1), drawing a random cut $\iota \sim \mathrm{Unif}\{0, \dots, N-1\}$ of an **i.i.d. random string** $B \sim \mathrm{Unif}(\{0,1\}^N)$ makes $B_{\iota:\iota+k}$ independent of the state $S_\iota$. On a **fixed deterministic** string $B = \mathrm{bits}(\ln 2)$, $B_{\iota:\iota+k}$ is a deterministic function of $S_\iota$; assuming asymptotic independence of $B_{\iota:\iota+k}$ from $S_\iota$ at a random cut $\iota$ **already assumes normality of $B$**.

### 1.5 Proof of the Deterministic Criterion on the Solvable Control ($x_{\mathrm{Ch}}$)

#### Theorem C1.5 (Exact Scale Survival on Binary Champernowne $x_{\mathrm{Ch}}$ from $S_0 = (1, 1, 0)$)

**Status:** `Paper proof` + `Finite certificate` ([verify.py](verify.py) Check 1).

For binary Champernowne $x_{\mathrm{Ch}}$ with deterministic state $S_n = (r_n, a_n, j_n)$, $S_0 = (1, 1, 0)$, and complete-width lengths $T_u = (u - 1) 2^u + 1$ ($u \ge 1$):

1. **Exact complete-width transitions and sublinear signed potential:** For every $u \ge 1$, $V_{\mathrm{chg}}(T_u) = (T_u - 1)/2$ identically, so the signed potential $\Phi_{\mathrm{Ch}}(S_n) := \frac{n}{2} - V_{\mathrm{chg}}(n)$ satisfies $\Phi_{\mathrm{Ch}}(S_{n+1}) - \Phi_{\mathrm{Ch}}(S_n) = \frac{1}{2} - V_{\mathrm{chg}}(S_n)$ identically, $\Phi_{\mathrm{Ch}}(S_{T_u}) = \frac{1}{2}$ at every complete width $u \ge 1$, and for **every** intermediate $N \in (T_{u-1}, T_u]$ ($u \ge 2$),
   ~~~math
   \bigl|\Phi_{\mathrm{Ch}}(S_N)\bigr| \le 2^{u-2} + \frac{u + 2}{2} = O\!\left(\frac{N}{\log N}\right) = o(N).
   ~~~
2. **Exact pair-divergence scale-survival law:** For every fixed depth $d \ge 0$, as $u \to \infty$,
   ~~~math
   \eta_{T_u}(d) = \frac{1}{2} - \frac{N_{T_u}(d, d+1)}{E_{T_u}(d)}
   = \frac{1}{2(u - 1)^2} + O_d\!\left(\frac{1}{u^3}\right)
   \sim \frac{1}{2(\log_2 T_u)^2} \to 0
   ~~~
   (and $\eta_T(d) = O_d((\log T)^{-2}) \to 0$ along all $T \to \infty$), with leading coefficient $\frac{1}{2(u-1)^2}$ **independent of $d$**. Feeding this into Theorem C1.1(1) yields $\mathcal{D}_{2, T_u}(r)^2 \le \frac{r}{2^r (u-1)^2} + O_r(u^{-3})$, matching the exact $\ell^2$-word discrepancy $\frac{r}{2^r(u-1)^2} + O_r(u^{-2} 2^{-u})$ to the exact leading constant, and proving base-$2$ normality of $x_{\mathrm{Ch}}$ directly from its initialized state recurrence.

*Proof.*
(1) At width $s = 1$, $a = 1$ followed by leading bit `1` of `10` gives $0$ transitions ($V_{\mathrm{chg}}(1) = 0$, $\Phi_{\mathrm{Ch}}(S_1) = 1/2$). At every complete width $s \ge 2$, the $2^{s-1}$ integers $a \in [2^{s-1}, 2^s)$ have MSB `1` and remaining $s - 1$ bits uniform over $\{0, 1\}^{s-1}$: internal pair $(1, 2)$ transitions iff $b_2 = 0$ ($2^{s-2}$ times); each internal pair $(j, j+1)$ for $2 \le j \le s - 1$ transitions $2^{s-2}$ times; the seam pair (LSB of $a$ to MSB `1` of $a+1$, which is `1` even at $a = 2^s - 1$) transitions iff $a$ is even ($2^{s-2}$ times). Summing gives $(1 + (s-2) + 1)2^{s-2} = s 2^{s-2} = \frac{1}{2}(s 2^{s-1})$ transitions in width $s$, proving $V_{\mathrm{chg}}(T_u) = (T_u - 1)/2$ and $\Phi_{\mathrm{Ch}}(S_{T_u}) = 1/2$. Inside a partial width $N = T_{u-1} + u A + f$ ($0 \le A < 2^{u-1}$, $0 \le f < u$), pair $(1, 2)$ contributes excess at most $2^{u-3}$ (attained at $A = 2^{u-2}$); each pair $(j, j+1)$ ($2 \le j \le u-1$) cycles through blocks of length $2^{u-j-1}$ of `00`, `01`, `10`, `11`, giving running excess at most $2^{u-j-2}$; the seam alternates `0->1`/`1->1` (excess $\le 1/2$); and $f < u$ partial bits cost at most $u/2$. Summing gives $|\Phi_{\mathrm{Ch}}(S_N)| \le \frac{1}{2} + 2^{u-3} + \sum_{j=2}^{u-1} 2^{u-j-2} + \frac{1}{2} + \frac{u}{2} < 2^{u-2} + \frac{u+2}{2}$.

(2) By Phase 89 [Profile.md](../../phase89/Persistence/Profile.md), at every complete width $s \ge d$, each $d$-word $w \in \{0,1\}^d$ occurs exactly $2^{s-d}(\#1(w) + (s-d)/2)$ times (verified for $d = 1, 2, 3$ and $s \le 6$ in [verify.py](verify.py) Check 1). Summing $s = d+1, \dots, u$ for $w0$ and $w1$ yields $c_{T_u}(w1) - c_{T_u}(w0) = (\#1(w1) - \#1(w0)) \sum_{s=d+1}^u 2^{s-(d+1)} + O_d(1) = 2^{u-d} + O_d(1)$ identically for every $w \in \{0,1\}^d$. Hence $S_{T_u}^{\mathrm{pair}}(d) = \sum_{w \in \{0,1\}^d} (c_{T_u}(w1) - c_{T_u}(w0))^2 = 2^d \cdot 2^{2(u-d)} + O_d(2^u) = 2^{2u - d} + O_d(2^u)$, while $E_{T_u}(d) = 2^{-d} T_u^2(1 + O_d(u^{-2})) = 2^{-d}(u-1)^2 2^{2u}(1 + O_d(u^{-2}))$. Dividing gives $\eta_{T_u}(d) = S_{T_u}^{\mathrm{pair}}(d)/(2 E_{T_u}(d)) = \frac{1}{2(u-1)^2} + O_d(u^{-3})$. For intermediate $T \in (T_{u-1}, T_u)$, splitting into $T_{u-1}$ plus the partial width changes each $c_T(w)/T$ by $O_d(1/u)$, giving $\eta_T(d) = O_d((\log T)^{-2})$. $\square$

### 1.6 Exact First Missing Inequality on $\ln 2$ (`BC-09`)

Comparing Theorem C1.5 on $x_{\mathrm{Ch}}$ with the initialized Taylor recurrence $N_{n+1}/L_{n+1} = 2 N_n/L_n + 1/(n+1)$ on $\ln 2$ pinpoints the **exact first unsupported implication**:

> **Exact First Missing Inequality (`Open`, Target $\ln 2$ / `BC-09`):**
> - *Weakest scale-survival threshold (implies $D^+(\ln 2; 2) < 1$ via Theorem C1.1(3)):* There exist $c > 0$ and $T_0 \ge 1$ such that for all $T \ge T_0$,
>   ~~~math
>   N_T(1, 2) = \#\bigl\{(m, n) \in [0, T)^2 : b_{m+1} = b_{n+1},\; b_{m+2} \ne b_{n+2}\bigr\} \ge c\, E_T(1).
>   ~~~
>   Equivalently in the initialized Taylor-residue state (Theorem C1.3(2) + Phase 90 `CC-98`), there exist fixed $\delta > 0, \gamma > 0$ such that the signed potential $\Phi_{\delta, \gamma}(S_N) := \sum_{n=0}^{N-1}(\gamma - \mathbf{1}_{\|N_n/L_n\| \ge \delta})$ satisfies $\limsup_{N\to\infty} \Phi_{\delta,\gamma}(S_N)/N \le 0$.
> - *Full base-$2$ normality threshold (Theorem C1.1(1)–(2)):* For every fixed $d \ge 0$, $\lim_{T\to\infty} \eta_T(d) = 0$.

**Why the $\ln 2$ recurrence fails to deliver this under current methods:** In $x_{\mathrm{Ch}}$, the state $(r_n, a_n, j_n)$ lives in a compact finite-width counter whose enumeration forces uniform $d$-word balance over each width $s$. In $\ln 2$, the state $(N_n, L_n)$ lives in $\mathbb{Z}/L_n\mathbb{Z}$ with $L_n = \mathrm{lcm}(1, \dots, n) = e^{(1+o(1))n}$, so $2^n/L_n = e^{(\log 2 - 1 + o(1))n} \to 0$ (verified $2^{60}/L_{60} < 10^{-6}$ in [verify.py](verify.py) Check 2). Differencing two orbit times $m < n$ produces $N_n/L_n - 2^{n-m} N_m/L_m = \sum_{j=m+1}^n 2^{n-j}/j$ with denominator $\mathrm{lcm}(m+1, \dots, n) \approx e^{n-m}$, whose distance to $\mathbb{Z}$ is uncontrolled at ordinary lags. Every currently proved Diophantine/interpolation input (`CC-90`–`CC-92`, `CC-94`–`CC-95`) yields only $V_{\mathrm{chg}}(T) \gg G(T) = (\log T)^{3/2}/\log\log T$, which leaves $N_T(1, 2)/E_T(1)$ open even at rate $o(1)$ (compare finite diagnostic $T = 60$ in Check 2, which certifies no asymptotic claim).

---

## 2. C2 · Negative & Positive Diagnostic Test Suite and Operational Classification

### 2.1 The Five Mandatory Controls (and Auxiliary Slow-Gap Control)

We test every proposed implication against all five mandatory controls (all finitely verified in [verify.py](verify.py) Check 3):

1. **Control 1 (`GF-633`, Phase 89 prescribed-prefix collapse, [Backgrounds.md](../../phase89/Sparse/Backgrounds.md)):** Matches arbitrarily long $M$-bit prefixes of a computable base-$2$ normal de Bruijn number (and arbitrary first $2^{16}$ bits) while obeying the **exact same** uniform all-quality exclusion $\|D 2^v x\| \le 2^{-v/d} \implies \log v \le 2^{27} d^2 \log^2(2d)$ ($v \ge 1024 d(1 + \log_2 D)$), yet collapses to a zero-background sparse tail with $V_{\mathrm{chg}}(N) \asymp G(N) = o(N)$, $\rho_T(0,1) \to 0$, $\rho_T(1,2) \to 0$, and $D_N(x;2) \to 1$.
2. **Control 2 (`GF-634`, Phase 89 stationary-law oscillating orbit, [Backgrounds.md](../../phase89/Sparse/Backgrounds.md)):** Single computable orbit satisfying the same uniform all-quality exclusion, realizing **every** shift-invariant probability measure on $\{0,1\}^{\mathbb{N}}$ as a subsequential limit (full complexity $p(k) = 2^k$, subsequential $D_{N_j} \to 0$ and $\eta_{N_j}(d) \to 0$ for all $d$), while along zero-epoch endpoints $N_s = 2^{a_{s+1}}$ having $V_{\mathrm{chg}}(N_s) \asymp G(N_s) = o(N_s)$, $\rho_{N_s}(1,2) \to 0$, and $D_{N_s} \to 1$ (discrepancy limit set $[0, 1]$).
3. **Control 3 (`GF-648`, Phase 90 Fibonacci Sturmian $\xi_{\mathrm{Fib}}$ / $\xi_{\mathrm{Beatty}}$, [Logarithms §4](../../phase90/Logarithms/README.md)):** Satisfies the **exception-free** linear-onset all-quality bound $\|D 2^v x\| > 2^{-v/d}$ for all $d \ge 2, D \ge 1, v \ge 20 d(1+\log_2 D)$, has $\mu = 1 + \varphi \approx 2.618$, minimal irrational complexity $p(k) = k + 1$, bounded gaps $g_j \le 2$, a uniformly bounded one-step potential $\Phi \in \{0, 1\}$ with $\beta = 1, \alpha = 3$, **strictly positive transition density** $\lim V_{\mathrm{chg}}(N)/N = 2\varphi^{-2} = 3 - \sqrt{5} \approx 0.7639 > 0$, $D^+(\xi_{\mathrm{Fib}}; 2) < 1$, and positive $\rho_T(0,1) \to 2\varphi^{-3} \approx 0.4721$ and $\rho_T(1,2) \to 2/(3\varphi + 1) \approx 0.3416$, while $\rho_T(d, d+1) \to 0$ as $d \to \infty$ (unique right-special factor at each depth). **Crucial scope warning:** Because `GF-648` *has* positive transition density and $D^+ < 1$, it **cannot by itself refute** a proposed implication whose conclusion is positive transition density or $D^+ < 1$; it refutes claiming that exception-free linear-onset all-quality exclusion implies $p(k) \ge k + 2$, simple normality, uniform $\inf_d \liminf_T \rho_T(d, d+1) > 0$, or base-$2$ normality. (To test whether an exception-free all-quality bound implies positive transition density, one needs superlinear onset $8d(\log_2\log_2 d + 2)$ as in auxiliary control `BA-351`, Phase 90 §5.)
4. **Control 4 (Phase 93 computable slow witness $x_{\mathrm{slow}, f}$, [Effective/Slow.md](../../phase93/Effective/Slow.md)):** For any unbounded nondecreasing computable schedule $f$, $x_{\mathrm{slow}, f}$ is **computable and absolutely normal in every fixed integer base $b \ge 2$** ($\forall b, d,\; \eta_T(d; b) \to 0$ and $D_T(x; b) \to 0$), yet along an explicit sequence $(N_j, b_j = 2^{r_j})$ with $b_j < f(N_j)$ and $(\log b_j)/N_j < 1/j$ satisfies $D_{N_j}^*(x; b_j) > 1 - 2^{-j}$ and $\liminf_{N\to\infty} N^{-1}\log R_x(N, \epsilon) = 0$ for every fixed $\epsilon \in (0, 1)$.
5. **Control 5 (Phase 93/94 B scalar-vs-joint $X = (1 + \sqrt{1 + 4Y})/2$, [Images/README.md](../../phase93/Images/README.md) §C2):** With $Y$ fair ternary Cantor (so $X^2 - X = Y$), every positive and negative integer power $t^m$ ($m \in \mathbb{Z}\setminus\{0\}$) has nonzero Wronskian $(2t-1)(t^m)'' - 2(t^m)' = 2m(m-2)t^{m-1} - m(m-1)t^{m-2} \not\equiv 0$ relative to $f(t) = t^2 - t$, so $t^m \notin E_f = \mathbb{Q} + \mathbb{Q}(t^2 - t)$. Hence every individual power $X^m$ ($m \in \mathbb{Z}\setminus\{0\}$) is absolutely normal (and attains full typical scalar base-range rates under the singular law / Phase 94 A–B), yet $(X, X^2)$ **fails base-$3$ joint normality** because its integer projection $X^2 - X = Y$ omits ternary digit `1`.

### 2.2 Crisp Implication Matrix Across All Controls

Key: **REFUTES** = control satisfies the premise and violates the conclusion (disproves the implication); **Survives (P+C)** = control satisfies both premise and conclusion; **N/A (fails P)** = control fails the premise (cannot refute); **PROVED** = implication is a theorem (no counterexample exists).

| Proposed Implication | Status | Ctrl 1 (`GF-633` prefix collapse) | Ctrl 2 (`GF-634` osc. laws) | Ctrl 3 (`GF-648` Sturmian) | Ctrl 4 (Ph.93 `Slow.md`) | Ctrl 5 ($X^2-X=Y$) | Solvable ($x_{\mathrm{Ch}}$) | Aux (`BA-351` slow-gap) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **I1:** $M$-bit balanced prefix + uniform all-quality exclusion $\implies$ $V_{\mathrm{chg}}/N \not\to 0$ and $D^+ < 1$ | **Refuted** | **REFUTES** | **REFUTES** | Survives (P+C) | Survives (P+C) | Survives (P+C) | Survives (P+C) | N/A (fails P) |
| **I2:** $p(k)=2^k$ + subsequential $D_{N_j}\to 0$ + uniform all-quality exclusion $\implies$ persistent $D^+ < 1$ | **Refuted** | N/A (fails P) | **REFUTES** | N/A (fails P) | Survives (P+C) | Survives (P+C) | Survives (P+C) | N/A (fails P) |
| **I3a:** Exception-free $\|D2^v x\| > 2^{-v/d}$ above $20d(1+\log_2 D)$ $\implies$ $p(k)\ge k+2$ or simple normality | **Refuted** | N/A (fails P) | N/A (fails P) | **REFUTES** | N/A (not proved) | N/A (not proved) | N/A (fails P) | **REFUTES** (at $8d(\log_2\log_2 d+2)$) |
| **I3b:** Exception-free $\|D2^v x\| > 2^{-v/d}$ above $8d(\log_2\log_2 d+2)$ $\implies$ $\liminf V_{\mathrm{chg}}/N > 0$ | **Refuted** | N/A (fails P) | N/A (fails P) | **Survives (P+C)** (cannot refute!) | Survives (P+C) | Survives (P+C) | N/A (fails P) | **REFUTES** |
| **I4:** Base-$2$ normality $\implies$ existence of a uniformly bounded one-step potential ($|\Phi(S_n)| \le B$) | **Refuted** | N/A (fails P) | N/A (fails P) | N/A (fails P; has $|\Phi|\le 1$) | **REFUTES** | **REFUTES** (for $X$) | **REFUTES** | N/A (fails P) |
| **I5:** $\liminf_{T\to\infty} \rho_T(1,2) > 0$ $\implies$ $\liminf V_{\mathrm{chg}}/T > 0$ and $D^+(x;2) < 1$ | **PROVED** (Thm C1.1(3)) | N/A ($\rho_{1,2}\to 0$) | N/A ($\liminf=0$) | Survives (P+C) | Survives (P+C) | Survives (P+C) | Survives (P+C) | N/A ($\rho_{1,2}\to 0$) |
| **I6:** $\forall d \ge 0,\; \eta_T(d) \to 0$ $\iff$ base-$2$ normality | **PROVED** (Thm C1.1–C1.2) | N/A (fails P) | N/A (fails P) | N/A (fails P) | Survives (P+C) | Survives (for $X$) | Survives (P+C) | N/A (fails P) |
| **I7:** Computable absolute normality ($\forall b, d,\; \eta_T(d;b)\to 0$) $\implies$ $\liminf N^{-1}\log R_x(N,\epsilon) > 0$ | **Refuted** | N/A (fails P) | N/A (fails P) | N/A (fails P) | **REFUTES** | Survives (a.s. $X$) | N/A (base 2 only) | N/A (fails P) |
| **I8:** All-power scalar absolute normality & full scalar rates ($\forall m \ne 0$, $X^m$) $\implies$ joint normality of $(X, X^2)$ | **Refuted** | N/A (fails P) | N/A (fails P) | N/A (fails P) | N/A (fails P) | **REFUTES** | N/A (fails P) | N/A (fails P) |

### 2.3 Operational Hypothesis Classification of Classical Constants vs Proved Constructions

We classify the six unmodified classical constants alongside proved constructions **strictly by the mathematical hypotheses currently proved for them**. **Explicit methodological rules:** (1) We attribute **no** shared intrinsic obstruction, **no** logical independence, and **no** normality or nonnormality to the difficulty of our proofs. (2) We cleanly separate **inherent impossibility inside an explicitly defined method class** (a proved barrier showing two numbers share the method's entire hypothesis set while having opposite digit behavior) from **inability to prove** (our current failure to extract an ordinary-time inequality from a constant's specific defining equation).

| Constant / Construction | Defining Generative Rule | Currently Proved Rational-Approximation & Digit Hypotheses | Known Method-Class Impossibility (Proved Barriers) | Current Status of Ordinary-Time Scale Survival (`I5`/`I6`) |
| --- | --- | --- | --- | --- |
| **$\sqrt{2}$ (`BC-01`)** | Algebraic deg. 2: $x^2 - 2 = 0$; periodic CF $[1;\overline{2}]$; Pell–Ostrowski (`GF-68`) | $\mu = 2$ (Liouville/Roth); $\ge c\sqrt{N}$ binary ones (BBCP 2004); $p(n)/n \to \infty$ (Adamczewski–Bugeaud 2007); $\gg (\log N)^{3/2}/(\log\log N)^{1/2}$ base-$b$ transitions (Bugeaud–Evertse 2008); `CC-94`/`95` binary envelope | $\mu = 2$ alone capped at $O(\log N)$ transitions (`BC-45` Kempner); $p$-adic polynomial-forcing & squaring-carry count barriers (`GF-40`, `GF-62`); window–denominator barrier (`CC-50`) | **Open** (inability to prove bounded Pell–Ostrowski ground-index density `GF-68` or $\liminf\rho_T(1,2) > 0$) |
| **$\phi = (1+\sqrt{5})/2$ (`BC-04`)** | Algebraic deg. 2: $x^2 - x - 1 = 0$; CF $[\overline{1}]$; Zeckendorf (`CC-07`) | Same $\mu = 2$, BBCP ($\ge c\sqrt{N}$ ones), Adamczewski–Bugeaud ($p(n)/n\to\infty$), Bugeaud–Evertse transitions, `CC-94`/`95` binary envelope | Same $\mu = 2$, $p$-adic polynomial-forcing, squaring-carry, and window–denominator barriers (`CC-50`, `GF-40`, `GF-62`) | **Open** (inability to prove bounded least Zeckendorf index density `CC-07` or $\liminf\rho_T(1,2) > 0$) |
| **$\ln 2$ (`BC-09`)** | Transcendental; BBP/Taylor $\sum_{n\ge 1} 2^{-n}/n$; $N_{n+1}/L_{n+1} = 2N_n/L_n + 1/(n+1)$ | $\mu < 3.57455391$ (Marcovecchio 2009); `CC-90`/`91`/`92` moving-centre bounds ($\gg G(N)$ base-$b$ transitions, $N(1-D_N)\gg G(N)\log N/\log b$); `CC-94`/`95` effective deadlines ($N\ge 40$); `CC-98` carry equivalence | Scalar all-quality exclusion + finite balanced prefixes matched in order by `GF-632`/`633`/`634`; window–denominator (`CC-50`) and fixed-prime regrouping (`BA-80`–`89`) barriers | **Open** (inability to control $\mathbb{Z}/L_n\mathbb{Z}$ residues with $2^n/L_n \to 0$; `CC-98` Missing Lemma) |
| **$\pi$ (`BC-08`)** | Transcendental; 4-slot base-16 BBP formula; repeated fibre $e^{2\pi i j} = 1$ | $\mu < 7.103205334138$ (Zeilberger–Zudilin 2020); `CC-90`/`91`/`92` repeated-fibre bounds ($\gg G(N)$ base-$b$ transitions, $N(1-D_N)\gg G(N)\log N/\log b$); `CC-94`/`95` effective deadlines | Same scalar all-quality barrier (`GF-632`/`633`/`634`); BBP denominator rate $3/2$ & Bellard rate $1$ (`SY-21`); `CC-50` window–denominator barrier; 8-slot hex floor (`BA-88`) | **Open** (inability to prove $\liminf \rho_T(1,2) > 0$ or $D^+(\pi; b) < 1$ in any base $b \ge 2$) |
| **$e$ (`BC-16`)** | Transcendental; Taylor $\sum 1/k!$; explicit Hurwitz CF $[2; 1, 2, 1, 1, 4, \dots]$ | Exact $\mu(e) = 2$ (Euler 1744); restricted-denominator bounds (`GF-173`, `GF-183`); $\limsup p(n)/n \ge 4/3$ (Adamczewski 2010); $\Omega(\log N)$ transitions; `CC-94`/`95` effective deadlines | $\mu = 2$ alone gives only $O(\log N)$ transitions (`BC-45` Kempner); factorial odd-part height obstruction against finite-prime $S$-partitions (`BA-87`, `GF-205`); `CC-50` | **Open** (inability to upgrade $\Omega(\log N)$ transitions or local Padé sections to positive density; note even $G(N)$ is not yet proved for $e$) |
| **$\zeta(3)$ (`BC-22`)** | Irrational (Apéry 1978, transcendence open); Apéry recurrence; order-3 Broadhurst BBP | Finite $\mu < 5.513891$ (Rhin–Viola 2001); $\Omega(\log N)$ transitions from finite $\mu$; local Apéry/Broadhurst moving-window residue laws (`GF-175`, `GF-184`, `GF-261`) | Cubic denominator growth $p^3 \parallel \mathrm{den}$ triggers superlinear denominator barrier (`GF-28`) and indefinite Hankel obstruction (`GF-50`); `CC-50` | **Open** (strictly weaker current hypothesis profile than $\ln 2, \pi, \sqrt{2}, \phi$: neither superlogarithmic $G(N)$ transitions nor superlinear $p(n)$ is currently proved) |
| **$x_{\mathrm{Ch}}$ (Proved construction)** | Deterministic integer-enumeration state $S_n = (r_n, a_n, j_n)$, $S_0 = (1, 1, 0)$ | Exact complete-width $d$-word counts; exact signed discrepancy envelope $\Psi(t) \in [1/6, 2/3]$ (`GF-639`, `GF-645`); base-$2$ normal | Bounded one-step potential fails (disjunctive); base-$2$ construction gives no automatic normality in multiplicatively independent bases | **PROVED (base 2):** $\eta_{T_u}(d) \sim \frac{1}{2(\log_2 T_u)^2} \to 0$ and $|\Phi_{\mathrm{Ch}}(S_N)| = O(N/\log N)$ (Thm C1.5) |
| **`LS-82`/`LS-83` (Proved construction)** | Computable guarded selector choosing digits against explicit Fourier/discrepancy & Diophantine budgets | Unconditional all-base absolute normality ($\forall b, d,\; \eta_T(d;b)\to 0$), effective $\mu = 2$, transcendence, all-degree joint normality (Lean `Phase90Guard*`) | Constructed by active adaptive selection rather than fixed passive algebraic/analytic identity; does not transfer to unmodified $\ln 2$ | **PROVED (all bases $b \ge 2$):** active budget forces $\eta_T(d;b)\to 0$ for every $b, d$ |

**What information each proof actually consumes (comparative synthesis):**
- *Generative rule alone* (as in $x_{\mathrm{Ch}}$) succeeds when the rule directly enumerates balanced blocks across consecutive scales (giving Theorem C1.5). For $\sqrt{2}, \phi, \ln 2, \pi, e, \zeta(3)$, the generative rules encode exact algebraic/differential/recurrence identities whose induced binary carry or modulus growth ($L_n \sim e^n$, $k!$, $p^3$) outpaces $2^n$, hiding ordinary-time word cancellations.
- *Rational-approximation data alone* ($\mu$, all-quality exclusions $\|D 2^v x\| > 2^{-v/d}$) consumes only logarithmic-scale avoidance of rational centers. As Controls 1, 2, 3, and `BA-351` prove, this information suffices for $\Omega(G(N))$ transitions (`CC-90`) but is inherently blind to positive density (`GF-632`/`633`/`634`), superlinear complexity (`GF-648`), and persistent discrepancy (`GF-634`).
- *Scalar orbit statistics alone* (even full computable absolute normality in every fixed base $b$, or full typical scalar base-range rates on every integer power $X^m$) lose both uniform cross-base onset (Control 4, `Slow.md`) and multilinear algebraic coupling between coordinates (Control 5, $X^2 - X = Y$).
- *Joint observations* (simultaneous multidimensional characters, or Phase 93's coupled $2$-adic transducers under i.i.d. fair bits) expose hidden coordinate relations like $X^2 - X = Y$, but proving joint uniformity on a single deterministic initialized number still requires bridging the point-mass obstruction (Barrier C1.4).

---

## 3. Dependency & Nearest-Prior-Work Table

| Prior Result / Source | Role in Package C | Status / Relation |
| --- | --- | --- |
| Phase 89 `GF-632`/`633`/`634` ([Sparse/README.md](../../phase89/Sparse/README.md), [Backgrounds.md](../../phase89/Sparse/Backgrounds.md)) | Controls 1 & 2 (prescribed-prefix collapse & stationary-law oscillation); refutes I1, I2 and bounded/sublinear potentials | Inherited `Paper proof`; reused as diagnostic controls |
| Phase 89 [Persistence/Profile.md](../../phase89/Persistence/Profile.md) & `GF-564` | Complete-width $d$-word count formula $2^{s-d}(\#1(w)+(s-d)/2)$ for binary Champernowne $x_{\mathrm{Ch}}$ | Inherited `Paper proof`; extended to exact $\Phi_{\mathrm{Ch}}(S_{T_u}) = 1/2$ and exact $\eta_{T_u}(d) \sim \frac{1}{2(u-1)^2}$ (Thm C1.5) |
| Phase 90 `CC-98`, `GF-648`, `BA-351` ([Logarithms/README.md](../../phase90/Logarithms/README.md)) | Initialized $\ln 2$ Taylor recurrence, `Open` Missing Lemma, Control 3 (Fibonacci Sturmian), auxiliary slow-gap witness | Inherited `Paper proof` / `Open`; linked directly to $\rho_T(1,2)$ and signed-potential dichotomy |
| Phase 93 `GF-668` ([Coupled/README.md](../../phase93/Coupled/README.md)) | Contrasting fair-parity full-entropy proof (Fact 1.1 independence vs deterministic point mass) | Inherited `Paper proof`; isolates why stochastic cut independence fails for $\delta_{\ln 2}$ |
| Phase 93 `GF-664` ([Effective/Slow.md](../../phase93/Effective/Slow.md)) | Control 4 (computable absolutely normal slow witness); refutes I7 and bounded-potential converse I4 | Inherited `Paper proof`; reused as diagnostic control |
| Phase 93 `GF-665` ([Images/README.md](../../phase93/Images/README.md)) & Phase 94 B | Control 5 ($X = (1+\sqrt{1+4Y})/2$, $X^2 - X = Y$); refutes I8 | Inherited `Paper proof` (metric/computable); reused as diagnostic control |
| OpenAI Dec 25, 2026 (`0364b3e0`, *Artin holomorphy and positive interpolation*) | Direct primary source for C3 experiment in [Interpolation.md](Interpolation.md) | `External input` (unrefereed); route closed by Thms C3.1–C3.3 |

---

## 4. Scope of Finite Computation and Exact Replay Commands

[verify.py](verify.py) uses only Python standard library exact integers and `fractions.Fraction` (**zero floats**, **zero `assert` statements for checks**, native LF line endings). Finite checks certify only their tested finite horizons and rational examples (Checks 1–4); all asymptotic statements rest on the paper proofs above.

```sh
python -I -B notes/phase94/Structure/verify.py
python -I -B -O notes/phase94/Structure/verify.py
python -I -B notes/phase94/Structure/verify.py --negative pair-divergence
python -I -B -O notes/phase94/Structure/verify.py --negative champernowne-potential
python -I -B notes/phase94/Structure/verify.py --negative fejer-duality
python -I -B -O notes/phase94/Structure/verify.py --negative hermite-conditioning
```

Positive runs match [expected.txt](expected.txt) byte-for-byte with exit code `0` and empty `stderr` under both `python -I -B` and `python -I -B -O`; all four `--negative` runs exit with code `1`, empty `stdout`, and exact `REJECT <code...>` diagnostics on `stderr`.
