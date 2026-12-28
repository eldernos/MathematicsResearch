# Phase 94 · Package C: What Information About the Original Arithmetic Survives a Change of Scale?

**Wave 2 repair base:** commit `65ad944f14ca260fcd094b735cd19eac886ab731` (originally drafted on `954b0438fb6298dbc4b98f697540549ffdd8061d`, `research/phase-94-fourier-and-structure`).  
**Companion files:** [Interpolation.md](Interpolation.md) (C3 Artin positive-interpolation experiment and methodological route closure), [verify.py](verify.py), [expected.txt](expected.txt), [.gitattributes](.gitattributes).

## Verdicts, Scope, and Evidence Classification

- **C1 (Deterministic scale-survival criterion — `Paper proof` + `Finite certificate` + `Open` target):**
  - We formulate an exact deterministic scale-survival criterion in ordinary digit time starting from the actual initial state $S_0$ (no random parameter, no destructive smoothing), using both the **pair-divergence count** $N_T(d_1, d_2)$ (with its signed pair-correlation refinement $S_T^{\mathrm{pair}}(d)$ and diagonal/short-lag decomposition) and a parallel **signed potential** $\Phi(S_n)$ with visit reward and boundary cost.
  - **Exact theorems proved:**
    - *Theorem C1.1 (Telescoping pair-divergence & Fourier/discrepancy transfer, `Paper proof`):* Quantitative lower bounds on the relative pair-divergence ratio $\rho_T(d, d+1) = N_T(d, d+1)/E_T(d) = \frac{1}{2} - \eta_T(d)$ telescope multiplicatively to exact bounds on $\ell^2$-word discrepancy $\mathcal{D}_{2,T}(r)^2$, $\ell^1$-word discrepancy, extreme circle discrepancy $D_T(x;2)$, and every integer Fourier mode $\frac{1}{T}\sum_{n=0}^{T-1} e(h 2^n x)$. At depth $1 \to 2$ alone, $\frac{V_{\mathrm{chg}}(T)}{T} \ge \frac{1}{4}\rho_T(1,2)$, so $\liminf_{T\to\infty}\rho_T(1,2) > 0$ already forces positive lower transition density and $D^+(x;2) < 1$. A **common** lower bound $\rho_T(d, d+1) \ge \gamma > 0$ across unbounded depths $r \to \infty$ forces exponential complexity $p(r) \ge (1-\gamma)^{-r}$, excluding subexponential and zero-entropy orbits (whereas a fixed-depth bound such as $r = 1$ does not, as Fibonacci shows).
    - *Theorem C1.2 (Candid smuggling / algebraic equivalence audit, `Paper proof`):* For a single deterministic orbit, the full vanishing-deficit premise $\forall d < r,\;\eta_T(d) \to 0$ is **algebraically equivalent** to depth-$r$ word normality $\mathcal{D}_{2,T}(r) \to 0$ (already at $d = 0$, $\eta_T(0) = \frac{1}{2}(c_T(0)/T - c_T(1)/T)^2$ is simple normality). At depth $1 \to 2$, the exact identity $N_T(1,2) = V(T - V) + (c_{01} - c_{10})(c_{00} - c_{11})$ ($|c_{01} - c_{10}| \le 1$, $V = V_{\mathrm{chg}}(T)$) proves that $\liminf_{T\to\infty} \rho_T(1,2) > 0$ is equivalent to **both** positive lower change density $\liminf V/T > 0$ **and** positive lower repeat density $\liminf (T-V)/T > 0$. Consequently, $\liminf \rho_T(1,2) > 0$ is **strictly stronger** than the `Open` `CC-98` positive-transition-density target (separated by the irrational square-flipped alternating word) and **logically incomparable** with simple normality (separated in opposite directions by `BC-27` and `GF-648`).
    - *Theorem C1.3 (Signed-potential dichotomy, `Paper proof`):* A **uniformly bounded** one-step visit-reward potential ($|\Phi(S_n)| \le B$) forces every miss run to have length $\le 2B/\beta$: for **transition visits** ($V = V_{\mathrm{chg}}$), it holds on Sturmian $\xi_{\mathrm{Fib}}$ (`GF-648`, with $\Phi \in \{0, 1\}$ and $(\alpha, \beta) = (3, 1)$) and **fails on every base-$2$ disjunctive or normal number** (including Champernowne $x_{\mathrm{Ch}}$), as well as on every Phase 89 sparse control with unbounded zero runs. On time-labelled (history-carrying) states, a **one-sided sublinear upper bound** ($\limsup_{N\to\infty} \Phi(S_N)/N \le 0$) is **necessary and sufficient** for $\liminf_{N\to\infty} N^{-1}\sum V(S_n) \ge \beta/\alpha > 0$ (where the converse potential may carry a negative linear part), whereas **absolute sublinearity** ($|\Phi(S_N)| = o(N)$) is **strictly stronger** (separated at $(\alpha,\beta) = (2,1)$ by concatenated visit blocks $1^{2^j} 0^{2^j}$ realized as binary transitions). Even the one-sided condition fails on `GF-632`, on the collapsing members of `GF-633`, and along the accelerated zero epochs of `GF-634`.
    - *Barrier C1.4 (Point-mass, smooth-mollification, and moving-ensemble transfer obstruction, `Paper proof`):* A Dirac point mass $\delta_x$ has zero Fourier decay ($|\widehat{\delta_x}(h)| \equiv 1$); convolving $\delta_x$ with a scaled smooth compactly supported density $K_\varepsilon(t) = \varepsilon^{-1}K(t/\varepsilon)$ destroys any $\varepsilon$-uniform Fourier decay bound as $\varepsilon \to 0$ (while losing a uniform tracking guarantee past horizon $N_\varepsilon = \lfloor\log_2(1/\varepsilon)\rfloor$ even though smaller subneighborhoods track longer); the empirical orbit measure $\mu_N^{\mathrm{emp}}$ makes Fourier decay circular with Weyl's criterion; and Phase 93's `Coupled/README.md` Fact 1.1 requires **both** independence and the **fair marginal** $B_{\iota:\iota+k} \sim \mathrm{Unif}(\{0,1\}^k)$ (with $k-1$ terminal cuts of weight $(k-1)/N \to 0$ treated separately), whereas independence alone allows a constant stream $0^\infty$ and fair marginals on a fixed deterministic string already assume normality.
    - *Theorem C1.5 (Solvable control proof on binary Champernowne $x_{\mathrm{Ch}}$, `Paper proof` + `Finite certificate`):* Starting from $S_0 = (1, 1, 0)$, the deterministic successor rule yields exact complete-width transition counts $V_{\mathrm{chg}}(T_u) = (T_u - 1)/2$ ($\Phi_{\mathrm{Ch}}(S_{T_u}) = 1/2$ identically for all $u \ge 1$), partial-width bound $|\Phi_{\mathrm{Ch}}(S_N)| \le 2^{u-2} + (u+2)/2 = O(N/\log N)$, and the exact leading pair-divergence law $\eta_{T_u}(d) = \frac{1}{2(u-1)^2} + O_d(u^{-3}) \sim \frac{1}{2(\log_2 T_u)^2} \to 0$ (and $\eta_T(d) = O_d((\log T)^{-2})$ at all intermediate cuts $T \in (T_{u-1}, T_u]$ by summing geometric bit-position remainders / `Profile.md`), matching Theorem C1.1's telescoping bound to the exact leading constant.
    - *Target $\ln 2$ (`BC-09`):* Remains **`Open`**. While `CC-90` applied to $\ln 2$ and $3\ln 2$ already yields a proved vanishing lower bound $\rho_T(1, 2) \gg G(T)/T$, a fixed positive margin remains open; the exact first unsupported implication (`CC-98` Taylor-residue visit condition, and the stronger pair-divergence sufficient condition) is isolated in §1.6.
- **C2 (Five-control diagnostic matrix & operational classification — `Paper proof` + `Finite certificate`):**
  - All five mandatory controls (`GF-633` prescribed-prefix collapse family, `GF-634` accelerated stationary-law oscillation, `GF-648` Fibonacci Sturmian, Phase 93 `Slow.md` computable slow witness, and $X = (1+\sqrt{1+4Y})/2$ scalar-vs-joint) plus $x_{\mathrm{Ch}}$ and `BA-351` are tested against nine candidate implications (I1–I8) in §2.1–§2.2, strictly separating proved premise failures (`N/A (fails P)`) from unproved/ineligible premises (`Unproved P`, `N/A (a.s. noncomputable)`). We record explicitly that `GF-648` has positive transition density $2\varphi^{-2} > 0$ and passes the $D = 1$ superlinear onset by its run cap, so it **cannot** refute I3b.
  - §2.3 classifies the six unmodified constants $\pi$ (`BC-08`), $\ln 2$ (`BC-09`), $e$ (`BC-16`), $\sqrt{2}$ (`BC-01`), $\phi$ (`BC-04`), and $\zeta(3)$ (`BC-22`) alongside proved constructions ($x_{\mathrm{Ch}}$, `LS-82` paper partition, and `LS-83` Lean selector) strictly by currently proved hypotheses, cleanly separating inherent impossibility inside explicitly defined method classes from our current inability to prove.
- **C3 (Artin positive-interpolation experiment — `ROUTE_CLOSED`, methodological closure, see [Interpolation.md](Interpolation.md)):**
  - Directly audited OpenAI's December 25, 2026 preprint (`github.com/openai/math`, commit `0364b3e06d1c3b91010358658966a9ae79491f15`, `External input`, unrefereed). Proved exact Fejér–Riesz circle duality (and exact Carathéodory–Toeplitz infimum via Fejér smoothing plus finite error polynomial), exact $4T+15$ linear conditioning growth on the eight-site discrete Hermite model with rescaled sample-error bound $|\lambda|\varepsilon(4T+15)$, and prefix-factored two-history matching vs chord-bounded actual character error $2\pi|k|(2^T-1)2^{-M}/T$. No bridge to initialized radix orbits was obtained in this experiment; route cleanly closed with zero retired searches relaunched (without claiming a universal theorem excluding every conceivable transfer identity).

**Evidence boundaries:** `Paper proof` covers all asymptotic theorems and barriers; `Finite certificate` ([verify.py](verify.py), [expected.txt](expected.txt)) certifies exact integer/`Fraction` identities on finite instances only and establishes no asymptotic limit; `External input` labels published literature and unrefereed external preprints; `Conditional` marks the polynomial-decay rate upgrade of I8 (relying on the rate theorem proved in sibling Phase 94 Packages A/B, not yet integrated at Package C's draft pin); `Open` marks every unresolved classical-constant distributional property (`BC-01`, `BC-04`, `BC-08`, `BC-09`, `BC-16`, `BC-22` remain untouched and `Open`). Cross-model review is not independent human peer review.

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

1. **Target initialized arithmetic source ($x = \ln 2$, `BC-09`):** From Phase 90 [Logarithms §4](../../phase90/Logarithms/README.md), define the time-labelled initialized doubling/Taylor state in ordinary digit time $n \ge 0$ by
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
2. **Solvable deterministic control (binary Champernowne $x_{\mathrm{Ch}} = 0.11011100101\dots_2$):** Exact successor state $S_n = (r_n, a_n, j_n)$ where $a_n \in [2^{r_n - 1}, 2^{r_n})$ is the current positive integer of binary width $r_n \ge 1$ and $j_n \in \{0, \dots, r_n - 1\}$ is the bit offset (MSB first). Actual initial state $S_0 = (1, 1, 0)$; note $S_n$ uniquely determines $n = T_{r_n - 1} + r_n(a_n - 2^{r_n - 1}) + j_n$ (with $T_0 = 0$). Deterministic update $T_{\mathrm{Ch}}(r, a, j) = (r, a, j+1)$ if $j < r - 1$; $(r, a+1, 0)$ if $j = r - 1$ and $a + 1 < 2^r$; and $(r+1, 2^r, 0)$ if $j = r - 1$ and $a = 2^r - 1$. The bit observable $b_{n+1} = \lfloor a_n / 2^{r_n - 1 - j_n} \rfloor \bmod 2$ is a pure function of $S_n$, with complete-width endpoints $T_u = (u - 1) 2^u + 1$ ($u \ge 1$).
3. **Contrasting stochastic control (Phase 93 fair-parity coupled transducer):** State $(C_1, M_1, C_2, M_2) \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ driven by $B \sim \mathrm{Ber}(1/2)^{\mathbb{N}}$ ([Coupled/README.md](../../phase93/Coupled/README.md) §1.1). Crucially, its full-entropy proof relies on Fact 1.1: under fair i.i.d. inputs, on every complete cut $\iota \in \{0, \dots, N - k\}$ the future block $B_{\iota:\iota+k}$ has the **fair marginal** $\mathrm{Unif}(\{0, 1\}^k)$ **and** is **independent** of the state $S_\iota$, while the $k - 1$ terminal cuts (extending into the zero padding) carry weight $(k - 1)/N \to 0$ and vanish in every weak* random-cut limit $\nu_\infty$. No fixed deterministic single-orbit point mass shares this premise without assuming normality (§1.4).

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
- *Short-lag pairs ($1 \le |m - n| < H$):* Define $N_T^{\mathrm{short}}(d_1, d_2; H) := \#\{(m, n) : 1 \le |m-n| < H,\, W_{d_1}(m) = W_{d_1}(n),\, W_{d_2}(m) \ne W_{d_2}(n)\} \le (H - 1)(2T - H)$.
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
4. **Finite-depth Rényi-2 entropy vs unbounded-depth complexity exclusion:** For any fixed $r \ge 1$, if $\rho_T(d, d+1) \ge \gamma > 0$ for all $0 \le d < r$, then $E_T(r)/T^2 \le (1 - \gamma)^r$, so the finite-depth Rényi-2 entropy satisfies $-\frac{1}{r}\log_2(E_T(r)/T^2) \ge \log_2\frac{1}{1-\gamma} > 0$. At fixed $r$ this does **not** exclude Sturmian orbits (for Fibonacci $\xi_{\mathrm{Fib}}$ at $r = 1$, $\rho_T(0, 1) \to 2\varphi^{-3} > 0$). However, because Cauchy–Schwarz over the at most $p(r)$ distinct length-$r$ factors gives $E_T(r)/T^2 \ge 1/p(r)$, a **common** $\gamma > 0$ holding across **unbounded depths** $r \to \infty$ (i.e., $\forall r \ge 1,\;\exists T_r$ with $\rho_{T_r}(d, d+1) \ge \gamma$ for all $0 \le d < r$, or in particular $\inf_{d \ge 0}\liminf_{T\to\infty} \rho_T(d, d+1) \ge \gamma > 0$) forces $p(r) \ge (1 - \gamma)^{-r}$ for all $r \ge 1$, hence positive topological entropy $\liminf_{r\to\infty} \frac{1}{r}\log_2 p(r) \ge \log_2\frac{1}{1-\gamma} > 0$, excluding Sturmian and all subexponential-complexity / zero-entropy orbits.

*Proof.*
(1) Iterating $E_T(d+1)/E_T(d) = 1 - \rho_T(d, d+1) = \frac{1}{2}(1 + 2\eta_T(d))$ from $E_T(0) = T^2$ gives the exact product identity, and $1 + u \le e^u$ gives the exponential upper bound.
(2) Cauchy–Schwarz over the $2^r$ words gives $\sum_w |c_T(w)/T - 2^{-r}| \le 2^{r/2}\mathcal{D}_{2,T}(r) = \Delta_T(r)$. Since $\sum_w (c_T(w)/T - 2^{-r}) = 0$, every subset $A \subseteq \{0,1\}^r$ satisfies $|\sum_{w \in A}(c_T(w)/T - 2^{-r})| \le \frac{1}{2}\Delta_T(r)$; bracketing any interval $[u, v) \subset [0, 1)$ between inner and outer unions of depth-$r$ dyadic cells adds length error at most $2 \cdot 2^{-r}$, proving the $D_T(x;2)$ bound. For $h \in \mathbb{Z}\setminus\{0\}$, let $a_w := 2^r \int_{I_w} e(h t)\, dt$ be the cell average on $I_w = [k 2^{-r}, (k+1) 2^{-r})$. Then $\sum_w 2^{-r} a_w = \int_0^1 e(h t)\, dt = 0$, $|a_w| \le 1$ (so $\sum_w |a_w|^2 \le 2^r$), and for every $\theta \in I_w$,
~~~math
|e(h\theta) - a_w| \le 2^r \int_{I_w} |e(h\theta) - e(h t)|\, dt \le 2\pi |h| \cdot 2^r \int_{I_w} |\theta - t|\, dt \le 2\pi |h| \cdot 2^{-r-1} = \pi |h| 2^{-r},
~~~
since $\max_{\theta \in [0, L]} L^{-1}\int_0^L |\theta - t|\, dt = L/2$. Writing $\frac{1}{T}\sum_{n=0}^{T-1} e(h\theta_n) = \frac{1}{T}\sum_{n=0}^{T-1}(e(h\theta_n) - a_{W_r(n)}) + \sum_w (c_T(w)/T - 2^{-r}) a_w$ and applying Cauchy–Schwarz to the second term proves the Fourier bound.
(3) By definition, $N_T(1, 2) = 2 c_T(00) c_T(01) + 2 c_T(10) c_T(11) \le 2(c_T(00) + c_T(11))(c_T(01) + c_T(10)) \le 2 T \cdot V_{\mathrm{chg}}(T)$ (since $c_T(01) + c_T(10) = V_{\mathrm{chg}}(T)$ with 1-bit lookahead). Also $E_T(1) = c_T(0)^2 + c_T(1)^2 \ge T^2/2$ by Cauchy–Schwarz, so $N_T(1, 2)/(2T^2) = (E_T(1)/(2T^2))\rho_T(1, 2) \ge \frac{1}{4}\rho_T(1, 2)$.
(4) Iterating $E_T(d+1) \le (1-\gamma)E_T(d)$ gives $E_T(r)/T^2 \le (1-\gamma)^r$, and Cauchy–Schwarz over the $p(r)$ words of length $r$ occurring in $x$ gives $E_T(r) = \sum_{w} c_T(w)^2 \ge (\sum_w c_T(w))^2 / p(r) = T^2 / p(r)$, hence $p(r) \ge T^2/E_T(r) \ge (1-\gamma)^{-r}$. $\square$

**Van der Corput differencing check:** Applying van der Corput's inequality at lag $1 \le H \le T$ to $F_T(h) = \sum_{n=0}^{T-1} e(h 2^n x)$ yields

~~~math
\left|\frac{1}{T}\sum_{n=0}^{T-1} e(h 2^n x)\right|^2 \le \frac{T + H - 1}{T H} + \frac{2(T + H - 1)}{T^2 H}\sum_{r=1}^{H-1}\left(1 - \frac{r}{H}\right) \operatorname{Re}\sum_{n=0}^{T-1-r} e\bigl(h(2^r - 1) 2^n x\bigr).
~~~

Notice that van der Corput shifts the frequency from $h$ to $h(2^r - 1)$ along the **same** deterministic orbit $\{2^n x\}$: it trades one exponential sum for $H - 1$ exponential sums of the same kind, never reducing a deterministic orbit sum to an independent increment.

#### Theorem C1.2 (Candid Smuggling / Algebraic Equivalence Audit)

**Status:** `Paper proof` + `Finite certificate` ([verify.py](verify.py) Check 1d, 1f).

Write $c_{ab} := c_T(ab)$ ($a, b \in \{0, 1\}$), $V := V_{\mathrm{chg}}(T) = c_{01} + c_{10}$, and $T - V = c_{00} + c_{11}$ (the repeat count).

1. **Exact equivalence for full normality:** For every binary orbit and every fixed $r \ge 1$,
   ~~~math
   \max_{0 \le d < r} \eta_T(d) \to 0 \;\;(T \to \infty)
   \qquad\Longleftrightarrow\qquad
   \mathcal{D}_{2, T}(r) \to 0 \;\;(T \to \infty).
   ~~~
   Already at $d = 0$, $\eta_T(0) = \frac{1}{2}\bigl(\frac{c_T(0) - c_T(1)}{T}\bigr)^2$ is algebraically identical to simple normality.
2. **Exact depth-$1\to 2$ characterization and incomparability with simple normality:** For every binary orbit and every $T \ge 1$, counting endpoints gives $c_{01} - c_{10} = b_{T+1} - b_1 \in \{-1, 0, 1\}$, so $|c_{01} - c_{10}| \le 1$, and expanding directly yields the exact identity
   ~~~math
   N_T(1, 2) = 2 c_{00} c_{01} + 2 c_{10} c_{11} = V(T - V) + (c_{01} - c_{10})(c_{00} - c_{11}).
   ~~~
   Since $|(c_{01} - c_{10})(c_{00} - c_{11})| \le T - V \le T$ and $T^2/2 \le E_T(1) \le T^2$, we obtain
   ~~~math
   \liminf_{T\to\infty} \rho_T(1, 2) > 0
   \qquad\Longleftrightarrow\qquad
   \liminf_{T\to\infty} \frac{V_{\mathrm{chg}}(T)}{T} > 0
   \;\;\text{and}\;\;
   \liminf_{T\to\infty} \frac{T - V_{\mathrm{chg}}(T)}{T} > 0.
   ~~~
   Three explicit witnesses fix the exact logical arrows:
   - *Strictly stronger than positive lower change density (`CC-98`):* Flipping the alternating word $010101\dots$ at square positions $n = k^2$ ($k \ge 1$) produces an **irrational** (non-eventually-periodic, since flip gaps $2k + 1 \to \infty$) that is even **simply normal** (since $k^2 \bmod 2$ alternates, balancing $0 \to 1$ and $1 \to 0$ flips up to $O(1/T)$), has $V/T = 1 - O(T^{-1/2}) \to 1$, yet has $(T - V)/T = O(T^{-1/2}) \to 0$ and therefore $\rho_T(1, 2) \to 0$.
   - *Incomparable with simple normality:* Euler's pentagonal constant $E_2$ (`BC-27`) is **simply normal** ($\eta_T(0) \to 0$, $\rho_T(0, 1) \to 1/2$) while $V/T \to 0$, $\rho_T(1, 2) \to 0$, and $D_T \to 1$. Conversely, the Fibonacci Sturmian control $\xi_{\mathrm{Fib}}$ (`GF-648`) **fails simple normality** ($c_T(1)/T \to \varphi^{-2} \ne 1/2$), yet has both $V/T \to 2\varphi^{-2} > 0$ and $(T - V)/T \to \varphi^{-3} > 0$, hence positive lower $\rho_T(1, 2) \to 2/(3\varphi + 1) > 0$.
   - *Smuggling verdict:* Proving $\liminf_{T\to\infty}\rho_T(1, 2) > 0$ on $\ln 2$ is **strictly sufficient** for the `Open` `CC-98` positive-transition-density target (not equivalent unless a positive lower repeat-density bound is also supplied), so $N_T(d_1, d_2)$ is a sharp diagnostic of what must survive across scales, not a free shortcut around the target.

*Proof.*
(1) ($\Rightarrow$) is Theorem C1.1(1). ($\Leftarrow$) If $\mathcal{D}_{2, T}(r) \to 0$, then by marginalization $\mathcal{D}_{2, T}(d) \to 0$ for every $0 \le d \le r$, so $E_T(d)/T^2 = 2^{-d} + \mathcal{D}_{2,T}(d)^2 \to 2^{-d}$, whence $1 + 2\eta_T(d) = 2 E_T(d+1)/E_T(d) \to 1$ and $\eta_T(d) \to 0$.
(2) Expanding $V(T-V) + (c_{01} - c_{10})(c_{00} - c_{11}) = (c_{01} + c_{10})(c_{00} + c_{11}) + (c_{01} - c_{10})(c_{00} - c_{11})$ cancels the cross terms $c_{01}c_{11}$ and $c_{10}c_{00}$, leaving $2 c_{00} c_{01} + 2 c_{10} c_{11} = N_T(1, 2)$. Dividing by $E_T(1) \in [T^2/2, T^2]$ gives $(V(T-V) - T)/T^2 \le \rho_T(1, 2) \le 2(V(T-V) + T)/T^2$, from which the equivalence with $\liminf (V/T) > 0$ and $\liminf (1 - V/T) > 0$ follows immediately. The three witnesses verify each separation directly (the square-flipped alternating word is also checked at $T = 400$ in [verify.py](verify.py) Check 1f). $\square$

### 1.3 Parallel Signed-Potential Check

Let $V(S_n) \in \{0, 1\}$ be a visit indicator on a **time-labelled (or history-carrying) state space** $\mathcal{S}$ (so $S_n$ uniquely determines $n$, as in both §1.1 models; specifically $V(S_n) = V_{\mathrm{chg}}(S_n) = |k_n|$ for binary transitions) and let $\Phi : \mathcal{S} \to \mathbb{R}$ be a signed potential satisfying the **one-step visit-reward inequality**

~~~math
\Phi(S_{n+1}) - \Phi(S_n) \ge \beta - \alpha\, V(S_n) \qquad (\forall n \ge 0,\; \text{fixed } \alpha, \beta > 0).
~~~

#### Theorem C1.3 (Signed-Potential Trichotomy: Bounded vs Absolute Sublinear vs One-Sided Sublinear Cost)

**Status:** `Paper proof` + `Finite certificate` ([verify.py](verify.py) Check 1f, Check 3).

1. **Uniformly bounded potential ($|\Phi(S_n)| \le B$ for all $n \ge 0$):**
   - Telescoping gives $N^{-1}\sum_{n=0}^{N-1} V(S_n) \ge \frac{\beta}{\alpha} - \frac{2B}{\alpha N}$, hence $\liminf_{N\to\infty} N^{-1}\sum_{n=0}^{N-1} V(S_n) \ge \frac{\beta}{\alpha} > 0$.
   - **Miss-run cap:** On any miss run of length $L$ where $V(S_n) = 0$ for $n_0 \le n < n_0 + L$, summing gives $2B \ge \Phi(S_{n_0 + L}) - \Phi(S_{n_0}) \ge \beta L$, forcing **$L \le 2B/\beta$**.
   - **Disjunctive obstruction (specifically for transition visits $V = V_{\mathrm{chg}}$):** For transition visits, a miss run of length $L$ is a monochromatic bit run of length $L + 1$. Consequently, a uniformly bounded one-step transition-visit potential holds on the Fibonacci Sturmian control $\xi_{\mathrm{Fib}}$ (`GF-648`, where the consecutive-miss counter $\Phi(S_n) \in \{0, 1\}$ satisfies $\Phi(S_{n+1}) - \Phi(S_n) \ge 1 - 3 V_{\mathrm{chg}}(S_n)$ with $(\alpha, \beta) = (3, 1)$), **excludes** `GF-632`, the collapsing `GF-633` members, and `GF-634`, **and also fails on every base-$2$ disjunctive or base-$2$ normal number** (including $x_{\mathrm{Ch}}$ and a.e. real), because disjunctivity supplies arbitrarily long runs $0^{L+1}$.
2. **One-sided sublinear upper bound ($\limsup_{N\to\infty} \Phi(S_N)/N \le 0$ with $\Phi(S_0)$ finite):**
   - **Exact equivalence on time-labelled states:** There exists a signed potential $\Phi$ on time-labelled states satisfying $\Phi(S_{n+1}) - \Phi(S_n) \ge \beta - \alpha V(S_n)$ and $\limsup_{N\to\infty} \Phi(S_N)/N \le 0$ **if and only if** $\liminf_{N\to\infty} N^{-1}\sum_{n=0}^{N-1} V(S_n) \ge \beta/\alpha > 0$. Notice that the converse cumulative potential $\Phi(S_n) := \sum_{k=0}^{n-1}(\beta - \alpha V(S_k))$ can carry a **negative linear part** whenever $\limsup N^{-1}\sum_{k=0}^{N-1} V(S_k) > \beta/\alpha$.
   - **Exact obstruction on sparse controls:** On `GF-632`, on every **collapsing** member of `GF-633` (as opposed to its base-$2$ normal de Bruijn-background member), and along the **accelerated zero-epoch endpoints** $N_s = 2^{a_{s+1}}$ ($a_1 = 17, a_{s+1} = 2^{a_s}$) of `GF-634`, $V_{\mathrm{chg}}(N) = \Theta(G(N)) = o(N)$, so every potential obeying the one-step reward inequality must blow up linearly: $\Phi(S_N) \ge \Phi(S_0) + (\beta - o(1)) N$, violating even the one-sided upper bound $\limsup \Phi(S_N)/N \le 0$ (and already on a single zero shell-spacing run of length $q_m = 2^m/h_m \to \infty$, $\Phi$ increases by at least $\beta q_m$).
3. **Strict separation of absolute sublinearity ($|\Phi(S_N)| = o(N)$) from one-sided sublinearity:** Absolute sublinearity $|\Phi(S_N)| = o(N)$ is **strictly stronger** than $\liminf N^{-1}\sum_{n=0}^{N-1} V(S_n) \ge \beta/\alpha$. Take $\alpha = 2, \beta = 1$ ($\beta/\alpha = 1/2$) and concatenate visit blocks $1^{2^j} 0^{2^j}$ for $j = 0, 1, 2, \dots$, realized as transition visits $V(S_n) = V_{\mathrm{chg}}(S_n)$ of a binary orbit by setting $b_1 = 0$ and flipping $b_{n+2} = b_{n+1} \oplus V(S_n)$. Then $N^{-1}\sum_{n=0}^{N-1} V(S_n) \ge 1/2$ for every $N \ge 1$ with $\liminf = 1/2$ (so the cumulative potential $\Phi_{\mathrm{cum}}(S_N) = \sum_{k=0}^{N-1}(1 - 2 V(S_k)) \le 0$ satisfies $\limsup \Phi_{\mathrm{cum}}(S_N)/N = 0$), **yet no potential $\Phi$ obeying $\Phi(S_{n+1}) - \Phi(S_n) \ge 1 - 2 V(S_n)$ can satisfy $|\Phi(S_N)| = o(N)$**: across each miss block $0^{2^j}$ on $[A_j, B_j)$ ($A_j = 3\cdot 2^j - 2$, $B_j = 4\cdot 2^j - 2$), summing yields $\Phi(S_{B_j}) - \Phi(S_{A_j}) \ge 2^j$, forcing $\max(|\Phi(S_{A_j})|/A_j, |\Phi(S_{B_j})|/B_j) \ge 2^{j-1}/(4\cdot 2^j - 2) > 1/8$ for every $j \ge 0$.

*Proof of (2) and (3).*
(2) ($\Rightarrow$) Summing gives $\alpha N^{-1}\sum_{n=0}^{N-1} V(S_n) \ge \beta - (\Phi(S_N) - \Phi(S_0))/N$, and taking $\liminf$ yields $\ge \beta/\alpha$. ($\Leftarrow$) On time-labelled states, define $\Phi(S_n) := \sum_{k=0}^{n-1}(\beta - \alpha V(S_k))$, which satisfies $\Phi(S_{n+1}) - \Phi(S_n) = \beta - \alpha V(S_n)$ identically and $\limsup_{N\to\infty} \Phi(S_N)/N = \beta - \alpha \liminf_{N\to\infty} N^{-1}\sum_{k=0}^{N-1} V(S_k) \le 0$.
(3) After block $j$, total length is $B_j = \sum_{i=0}^j 2^{i+1} = 4\cdot 2^j - 2$ with exactly $2^{j+1} - 1 = B_j/2$ visits; inside block $j$, the visit density rises monotonically on $[B_{j-1}, A_j]$ from $1/2$ to $(3\cdot 2^j - 1)/(5\cdot 2^j - 2) \to 3/5$ and falls monotonically on $[A_j, B_j]$ back to $1/2$. On $[A_j, B_j)$, $V(S_n) = 0$ gives $\Phi(S_{B_j}) - \Phi(S_{A_j}) \ge 2^j$, so by the triangle inequality $\max(|\Phi(S_{A_j})|, |\Phi(S_{B_j})|) \ge 2^{j-1}$ while $A_j < B_j < 4\cdot 2^j$ (verified through $j = 7$ in [verify.py](verify.py) Check 1f). $\square$

### 1.4 Point-Mass, Smooth-Mollification, and Moving-Ensemble Transfer Obstruction

#### Barrier C1.4 (Why Stochastic/Fourier Methods Do Not Transfer Without a Pointwise Bridge)

**Status:** `Paper proof` + `Finite certificate` ([verify.py](verify.py) Check 2).

1. **Zero Fourier decay of a point mass:** For any fixed real $x \in \mathbb{R}$, the Dirac measure $\delta_x$ on $\mathbb{T}$ satisfies $|\widehat{\delta_x}(h)| = |e(-h x)| = 1$ for every $h \in \mathbb{Z}$. No Fourier-decay criterion (neither polynomial decay as in Phase 93 `GF-665` nor subexponential decay $T(H) \le e^{-A\sqrt{\log H}}$ as in Phase 94 A) applies to $\delta_x$.
2. **Smooth mollification — loss of uniform tracking vs loss of uniform Fourier bounds:** Convolving $\delta_x$ with a **scaled smooth compactly supported probability density** $K_\varepsilon(t) = \varepsilon^{-1} K(t/\varepsilon)$ ($K \in C_c^\infty(\mathbb{R})$, $K \ge 0$, $\int K = 1$, $\mathrm{supp}(K) \subseteq [-1, 1]$) produces an atomless smooth probability measure $\mu_\varepsilon = \delta_x * K_\varepsilon$ ($\mu_\varepsilon(\{x\}) = 0$) with rapid Fourier decay $|\widehat{\mu_\varepsilon}(h)| = |\widehat{K}(\varepsilon h)| = O_A((1 + \varepsilon|h|)^{-A})$ at any fixed $\varepsilon > 0$, so $\mu_\varepsilon$-almost every $y$ is absolutely normal. However, this does **not** give a uniform transfer to $x$:
   - *Tracking loss (not exact decoupling for every point):* Points $y$ in a much smaller subneighborhood $|y - x| \ll 2^{-N}$ still track $\{2^n x\}$ through horizon $N$, so there is no single exact cutoff where *every* perturbed point decouples. Rather, the perturbed phase $2^n y = 2^n x + 2^n(y - x)$ has bulk spread of order $2^n \varepsilon$, so **uniform** tracking across $\mu_\varepsilon$ fails once $2^n \varepsilon \gtrsim 1$ (past horizon $N_\varepsilon = \lfloor \log_2(1/\varepsilon) \rfloor$, the $\mu_\varepsilon$-probability that $|y - x| < 2^{-n}$ decays as $O(2^{-n}/\varepsilon)$).
   - *Explicit collapse of uniform Fourier decay as $\varepsilon \to 0$:* Because $\widehat{\mu_\varepsilon}(h) = e(-h x)\widehat{K}(\varepsilon h)$ with $\widehat{K}(0) = 1$ and $|\widehat{K}'(u)| \le 2\pi \int |t| K(t)\, dt$, for every fixed frequency $h \in \mathbb{Z}$ we have $|\widehat{\mu_\varepsilon}(h)| = 1 - O(\varepsilon|h|) \to 1$ as $\varepsilon \to 0$. Moreover, any quantitative power-decay bound $|\widehat{\mu_\varepsilon}(h)| \le C_\varepsilon |h|^{-\sigma}$ must have its constant blow up at least like $C_\varepsilon \ge c\, \varepsilon^{-\sigma}$ (choosing $|h| = \lfloor c_0/\varepsilon \rfloor$ where $|\widehat{K}(\varepsilon h)| \ge 1/2$). Maintaining a uniform tracking guarantee on horizon $N$ forces $\varepsilon \lesssim 2^{-N}$ and destroys every $\varepsilon$-uniform Fourier decay bound before $N \to \infty$.
3. **Moving ensembles of prefixes and the exact hypotheses of Fact 1.1:**
   - The empirical orbit measure $\mu_N^{\mathrm{emp}} = \frac{1}{N}\sum_{n=0}^{N-1}\delta_{\theta_n}$ has Fourier coefficients $\widehat{\mu_N^{\mathrm{emp}}}(h) = \frac{1}{N}\sum_{n=0}^{N-1} e(-h 2^n x)$, which are the target Weyl sums themselves.
   - For a moving ensemble of rational approximants $\nu_N$ (such as shifted Taylor heads $H_2(v) + m/B$ of Phase 86 §3), an average bound over $\nu_N$ transfers to the single fixed point $x = \ln 2$ **only** if one proves an explicit coupling depth exceeding the tested horizon **and** rules out that $x$ falls in the exceptional $\nu_N$-set of measure $o(1)$ (whether $\nu_N(\{x\}) = 0$ for an atomless ensemble or $\nu_N(\{x\}) = o(1)$ for a discrete ensemble with shrinking positive atomic weights, a shrinking positive weight need not be zero yet still cannot prevent $x$ from sitting inside an $o(1)$ exceptional set).
   - In Phase 93's fair-parity proof ([Coupled/README.md](../../phase93/Coupled/README.md) Fact 1.1), drawing a random cut $\iota \sim \mathrm{Unif}\{0, \dots, N-1\}$ of an **i.i.d. fair random string** $B \sim \mathrm{Unif}(\{0,1\}^N)$ supplies **two** ingredients on the $N - k + 1$ complete cuts $\iota \in \{0, \dots, N - k\}$: (a) independence of $B_{\iota:\iota+k}$ from the state $S_\iota$, **and** (b) the **fair marginal** $B_{\iota:\iota+k} \sim \mathrm{Unif}(\{0,1\}^k)$, while the $k - 1$ terminal cuts carry weight $(k - 1)/N \to 0$ in the weak* limit. Independence alone without the fair marginal does **not** force normality: the constant deterministic stream $B = 0^\infty$ has $B_{\iota:\iota+k} = 0^k$ trivially independent of every state $S_\iota$ yet is completely nonnormal. Conversely, on a fixed deterministic string $B = \mathrm{bits}(\ln 2)$, assuming that $B_{\iota:\iota+k}$ has asymptotic **fair** marginal $\mathrm{Unif}(\{0, 1\}^k)$ at a random cut $\iota$ **already assumes normality of $B$** (even before asking for independence from $S_\iota$).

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
   (and $\eta_T(d) = O_d((\log T)^{-2}) \to 0$ along **all** intermediate cuts $T \to \infty$), with leading coefficient $\frac{1}{2(u-1)^2}$ **independent of $d$**. Feeding this into Theorem C1.1(1) yields $\mathcal{D}_{2, T_u}(r)^2 \le \frac{r}{2^r (u-1)^2} + O_r(u^{-3})$, matching the exact $\ell^2$-word discrepancy $\frac{r}{2^r(u-1)^2} + O_r(u^{-2} 2^{-u})$ to the exact leading constant, and proving base-$2$ normality of $x_{\mathrm{Ch}}$ directly from its initialized state recurrence.

*Proof.*
(1) At width $s = 1$, $a = 1$ followed by leading bit `1` of `10` gives $0$ transitions ($V_{\mathrm{chg}}(1) = 0$, $\Phi_{\mathrm{Ch}}(S_1) = 1/2$). At every complete width $s \ge 2$, the $2^{s-1}$ integers $a \in [2^{s-1}, 2^s)$ have MSB `1` and remaining $s - 1$ bits uniform over $\{0, 1\}^{s-1}$: internal pair $(1, 2)$ transitions iff $b_2 = 0$ ($2^{s-2}$ times); each internal pair $(j, j+1)$ for $2 \le j \le s - 1$ transitions $2^{s-2}$ times; the seam pair (LSB of $a$ to MSB `1` of $a+1$, which is `1` even at $a = 2^s - 1$) transitions iff $a$ is even ($2^{s-2}$ times). Summing gives $(1 + (s-2) + 1)2^{s-2} = s 2^{s-2} = \frac{1}{2}(s 2^{s-1})$ transitions in width $s$, proving $V_{\mathrm{chg}}(T_u) = (T_u - 1)/2$ and $\Phi_{\mathrm{Ch}}(S_{T_u}) = 1/2$. Inside a partial width $N = T_{u-1} + u A + f$ ($0 \le A < 2^{u-1}$, $0 \le f < u$), pair $(1, 2)$ contributes excess at most $2^{u-3}$ (attained at $A = 2^{u-2}$); each pair $(j, j+1)$ ($2 \le j \le u-1$) cycles through blocks of length $2^{u-j-1}$ of `00`, `01`, `10`, `11`, giving running excess at most $2^{u-j-2}$; the seam alternates `0->1`/`1->1` (excess $\le 1/2$); and $f < u$ partial bits cost at most $u/2$. Summing gives $|\Phi_{\mathrm{Ch}}(S_N)| \le \frac{1}{2} + 2^{u-3} + \sum_{j=2}^{u-1} 2^{u-j-2} + \frac{1}{2} + \frac{u}{2} < 2^{u-2} + \frac{u+2}{2}$.

(2) By Phase 89 [Profile.md](../../phase89/Persistence/Profile.md) (lines 80–117), at every complete width $s \ge d$, each $d$-word $w \in \{0,1\}^d$ occurs exactly $2^{s-d}(\#1(w) + (s-d)/2)$ times (verified for $d = 1, 2, 3$ and $s \le 6$ in [verify.py](verify.py) Check 1c). Summing $s = d+1, \dots, u$ for $w0$ and $w1$ yields $c_{T_u}(w1) - c_{T_u}(w0) = (\#1(w1) - \#1(w0)) \sum_{s=d+1}^u 2^{s-(d+1)} + O_d(1) = 2^{u-d} + O_d(1)$ identically for every $w \in \{0,1\}^d$. Hence $S_{T_u}^{\mathrm{pair}}(d) = \sum_{w \in \{0,1\}^d} (c_{T_u}(w1) - c_{T_u}(w0))^2 = 2^d \cdot 2^{2(u-d)} + O_d(2^u) = 2^{2u - d} + O_d(2^u)$, while $E_{T_u}(d) = 2^{-d} T_u^2(1 + O_d(u^{-2})) = 2^{-d}(u-1)^2 2^{2u}(1 + O_d(u^{-2}))$. Dividing gives $\eta_{T_u}(d) = S_{T_u}^{\mathrm{pair}}(d)/(2 E_{T_u}(d)) = \frac{1}{2(u-1)^2} + O_d(u^{-3})$.

For an **intermediate cut** $T = T_{u-1} + u A + f \in (T_{u-1}, T_u]$ ($0 \le A < 2^{u-1}$, $0 \le f < u$), note that the partial width $u A + f$ can comprise a fixed positive fraction of $T$ (up to $\sim \frac{1}{2} T$ as $A \to 2^{u-1}$), so one cannot bound it trivially by $O(T/u)$. Instead, summing the geometric bit-position remainders inside the $A$ whole width-$u$ integers $n \in [2^{u-1}, 2^{u-1} + A)$ (as in Phase 89 [Profile.md](../../phase89/Persistence/Profile.md) lines 80–117):
- The complete prefix $T_{u-1}$ gives $c_{T_{u-1}}(w) = 2^{-d} T_{u-1} + O_d(2^u)$.
- Among the $A$ whole width-$u$ integers ($u > d$): offset $j = 0$ (MSB fixed to `1`) contributes at most $A \le 2^{u-1}$ starts; each interior offset $1 \le j \le u - d$ cycles periodically with period $q = 2^{u - j}$ (each full $q$-cycle hits $w$ exactly $2^{u - j - d}$ times), so the incomplete remainder contributes error at most $2^{u - j - d}$, summing geometrically over $1 \le j \le u - d$ to $\sum_{j=1}^{u-d} 2^{u - j - d} < 2^{u - d}$; the $d - 1$ seam-crossing offsets $u - d < j \le u - 1$ contribute at most $(d - 1) A \le (d - 1) 2^{u-1}$; and the $f < u$ trailing starts contribute at most $u$.
Combining all pieces gives $|c_T(w) - 2^{-d} T| = O_d(2^u) = O_d(T / u)$ uniformly over **all** $T \in (T_{u-1}, T_u]$ (checked at the halfway cut $T_{\mathrm{half}} = T_7 + 8 \cdot 2^6 = 1281$ in [verify.py](verify.py) Check 1e). Hence $|c_T(w)/T - 2^{-d}| = O_d(1/u)$, $E_T(d)/T^2 = 2^{-d} + O_d(u^{-2})$, and $\eta_T(d) = \frac{1}{2}(2 E_T(d+1)/E_T(d) - 1) = O_d(u^{-2}) = O_d((\log T)^{-2}) \to 0$. $\square$

### 1.6 Exact First Missing Inequality on $\ln 2$ (`BC-09`)

Comparing Theorem C1.5 on $x_{\mathrm{Ch}}$ with the initialized Taylor recurrence $N_{n+1}/L_{n+1} = 2 N_n/L_n + 1/(n+1)$ on $\ln 2$ pinpoints the **exact first unsupported implication** — while distinguishing the `CC-98` transition-density target from the strictly stronger pair-divergence condition (Theorem C1.2(2)):

> **Exact First Missing Inequality (`Open`, Target $\ln 2$ / `BC-09`):**
> - *Open `CC-98` target (necessary and sufficient for positive lower binary transition density $\liminf V_{\mathrm{chg}}(T)/T > 0$, implying $D^+(\ln 2; 2) < 1$):* In the initialized Taylor-residue state (Theorem C1.3(2) + Phase 90 `CC-98`), there exist fixed $\delta > 0, \gamma > 0$ such that the time-labelled signed potential $\Phi_{\delta, \gamma}(S_N) := \sum_{n=0}^{N-1}(\gamma - \mathbf{1}_{\|N_n/L_n\| \ge \delta})$ satisfies $\limsup_{N\to\infty} \Phi_{\delta,\gamma}(S_N)/N \le 0$.
> - *Strictly sufficient depth-$1\to 2$ pair-divergence condition (Theorem C1.1(3) + Theorem C1.2(2)):* There exist $c > 0$ and $T_0 \ge 1$ such that for all $T \ge T_0$,
>   ~~~math
>   N_T(1, 2) = \#\bigl\{(m, n) \in [0, T)^2 : b_{m+1} = b_{n+1},\; b_{m+2} \ne b_{n+2}\bigr\} \ge c\, E_T(1).
>   ~~~
>   By Theorem C1.2(2), this is equivalent to the `CC-98` target **together with** positive lower repeat density $\liminf_{T\to\infty} (T - V_{\mathrm{chg}}(T))/T > 0$ (not equivalent to `CC-98` alone unless a repeat bound is supplied).
> - *Full base-$2$ normality threshold (Theorem C1.1(1)–(2)):* For every fixed $d \ge 0$, $\lim_{T\to\infty} \eta_T(d) = 0$.

**Proved vanishing lower bound $\rho_T(1, 2) \gg G(T)/T$ on $\ln 2$ (and why a fixed margin remains open):**
- *Unconditional vanishing lower bound (`Paper proof`, via `CC-90`):* Applying Phase 88 `CC-90` (`docs/registry/CC.toml:1931`) to both $z = \ln 2$ and $3z = 3\ln 2$ at base $b = 2$ gives $\gg G(T) = (\log T)^{3/2}/\log\log T$ indices $0 \le n < T - 1$ with $\|2^n \ln 2\| \ge 1/3$ (each forcing a digit change in $\ln 2$, so $V_{\mathrm{chg}}(T) \gg G(T)$), **and** $\gg G(T)$ indices $0 \le n < T - 2$ with $\|3 \cdot 2^n \ln 2\| \ge 1/3$. For any real $x$, if the $3$-bit prefix $(b_{n+1}, b_{n+2}, b_{n+3})$ of $\theta_n = \{2^n x\}$ alternates (`010` or `101`), then $\theta_n \in [2/8, 3/8)$ or $[5/8, 6/8)$, placing $3\theta_n$ in $[3/4, 9/8)$ or $[15/8, 9/4)$ and hence $\|3\theta_n\| \le 1/4 < 1/3$ (more generally, an alternating prefix of length $L$ places $\theta_n$ within $2^{-L}$ of $1/3$ or $2/3$). Therefore every index $n$ with $\|3 \cdot 2^n \ln 2\| \ge 1/3$ forces a repeat ($b_{n+1} = b_{n+2}$ or $b_{n+2} = b_{n+3}$) in $\{n, n+1\}$ (checked exhaustively in [verify.py](verify.py) Check 1f). Since each repeat index is hit at most twice, $T - V_{\mathrm{chg}}(T) \gg G(T)$ as well. Substituting $V \gg G(T)$ and $T - V \gg G(T)$ into Theorem C1.2(2) ($N_T(1, 2) = V(T - V) + O(T)$ with $V(T-V) \ge \frac{T}{2}\min(V, T-V) \gg T\, G(T)$) yields
  ~~~math
  \rho_T(1, 2) = \frac{N_T(1, 2)}{E_T(1)} \ge \frac{N_T(1, 2)}{T^2} \gg \frac{G(T)}{T} = \frac{(\log T)^{3/2}}{T \log\log T} \qquad (T \text{ sufficiently large}),
  ~~~
  a genuine unconditional positive lower bound, though vanishing as $T \to \infty$ and still far short of a fixed margin $\rho_T(1, 2) \ge c > 0$.
- *Why the $\ln 2$ recurrence does not yet deliver a fixed margin:* In $x_{\mathrm{Ch}}$, the state $(r_n, a_n, j_n)$ lives in a compact finite-width counter whose enumeration produces exact width-$s$ $d$-word counts $2^{s-d}(\#1(w) + (s-d)/2)$, where the Hamming-weight bias $\#1(w) - d/2$ is $O_d(1/s)$ relative to the width-$s$ total. In $\ln 2$, the state $(N_n, L_n)$ lives in $\mathbb{Z}/L_n\mathbb{Z}$ with $\log L_n = (1 + o(1)) n$ (so $L_n = e^{(1+o(1))n}$ and $2^n/L_n = e^{(\log 2 - 1 + o(1))n} \to 0$, verified $2^{60}/L_{60} < 10^{-6}$ in [verify.py](verify.py) Check 2). Differencing two orbit times $m < n$ produces $N_n/L_n - 2^{n-m} N_m/L_m = \sum_{j=m+1}^n 2^{n-j}/j$, whose reduced denominator **divides** the interval $\mathrm{lcm}(m+1, \dots, n)$ (in particular, at lag $1$, $m = n - 1$, the difference is simply $1/n$ with denominator $n$, not exponential in the lag), leaving distance to $\mathbb{Z}$ uncontrolled at ordinary lags. Compare the finite diagnostic $T = 60$ in Check 2, which certifies no asymptotic claim.

---

## 2. C2 · Negative & Positive Diagnostic Test Suite and Operational Classification

### 2.1 The Five Mandatory Controls (and Auxiliary Slow-Gap Control)

We test every proposed implication against all five mandatory controls plus $x_{\mathrm{Ch}}$ and `BA-351` (all finitely verified in [verify.py](verify.py) Check 3):

1. **Control 1 (`GF-633`, Phase 89 prescribed-prefix collapse family, [Backgrounds.md](../../phase89/Sparse/Backgrounds.md)):** A family indexed by the cut $M$, consisting of one computable base-$2$ normal de Bruijn-background member $x^{(+)}$ together with, for every cut $M$, a collapsing member $x^{(-)}_M$ matching $x^{(+)}$ through the shell containing bit $M$ (and arbitrary first $2^{16}$ bits) while obeying the **exact same** uniform all-quality exclusion $\|D 2^v x\| \le 2^{-v/d} \implies \log v \le 2^{27} d^2 \log^2(2d)$ ($d \ge 2, D \ge 1, v \ge 1024 d(1 + \log_2 D)$), yet collapsing to a zero-background sparse tail with $V_{\mathrm{chg}}(N) \asymp G(N) = o(N)$, $\rho_T(0,1) \to 0$, $\rho_T(1,2) \to 0$, and $D_N(x^{(-)}_M;2) \to 1$. (In the matrix below, Ctrl 1 refers to the collapsing member $x^{(-)}_M$ for the required cut $M$.)
2. **Control 2 (`GF-634`, Phase 89 accelerated stationary-law oscillating orbit, [Backgrounds.md](../../phase89/Sparse/Backgrounds.md) lines 45–64):** Single computable orbit satisfying the same uniform all-quality exclusion, realizing **every** shift-invariant probability measure on $\{0,1\}^{\mathbb{N}}$ as a subsequential limit (full complexity $p(k) = 2^k$, subsequential $D_{N_j} \to 0$ and $\eta_{N_j}(d) \to 0$ for all $d$). Using the accelerated epoch schedule $a_1 = 17, a_{s+1} = 2^{a_s}$, along zero-epoch endpoints $N_s = 2^{a_{s+1}}$ it attains the sharp sparse order $V_{\mathrm{chg}}(N_s) \asymp G(N_s) = o(N_s)$, $\rho_{N_s}(1,2) \to 0$, and $D_{N_s} \to 1$ (discrepancy limit set $[0, 1]$). Furthermore, replacing any finite run of earlier epochs by the normal de Bruijn backgrounds retains any prescribed normal-prefix match (note that subsequential fairness alone would give no prescribed initial string).
3. **Control 3 (`GF-648`, Phase 90 Fibonacci Sturmian $\xi_{\mathrm{Fib}}$ / $\xi_{\mathrm{Beatty}}$, [Logarithms §4](../../phase90/Logarithms/README.md)):** Satisfies the **exception-free** linear-onset all-quality bound $\|D 2^v x\| > 2^{-v/d}$ for all $d \ge 2, D \ge 1, v \ge 20 d(1+\log_2 D)$ (hence also the $D = 1$ superlinear onset $v \ge 8d(\log_2\log_2 d + 2)$ by its run cap $\|2^v \xi_{\mathrm{Fib}}\| > 1/8$), has $\mu = 1 + \varphi \approx 2.618$, minimal irrational complexity $p(k) = k + 1$ for every $k \ge 1$, omits `11` (so it cannot pass a depth-$2$ balance test with tolerance $\varepsilon < 1/4$), has bounded gaps $g_j \le 2$, a uniformly bounded one-step transition potential $\Phi \in \{0, 1\}$ with $(\alpha, \beta) = (3, 1)$, **strictly positive transition density** $\lim V_{\mathrm{chg}}(N)/N = 2\varphi^{-2} = 3 - \sqrt{5} \approx 0.7639 > 0$, $D^+(\xi_{\mathrm{Fib}}; 2) < 1$, and positive $\rho_T(0,1) \to 2\varphi^{-3} \approx 0.4721$ and $\rho_T(1,2) \to 2/(3\varphi + 1) \approx 0.3416$. As $d \to \infty$, $\lim_{T\to\infty}\rho_T(d, d+1) = O(1/d) \to 0$: by unique ergodicity and the $F_k$-grid rotation-gap bound of Phase 90 [Logarithms §4](../../phase90/Logarithms/README.md) (lines 250–255), every depth-$d$ factor — in particular the unique right-special splitting factor $w_*$ — has limiting frequency $\mu(w_*) = O(1/d)$, giving $N_T(d, d+1)/T^2 \to 2\mu(w_*0)\mu(w_*1) \le \frac{1}{2}\mu(w_*)^2 = O(1/d^2)$ against limiting energy $\sum_{|w|=d}\mu(w)^2 \ge 1/(d+1)$. **Crucial scope warning:** Because `GF-648` *has* positive transition density and $D^+ < 1$, it **cannot refute** I3b; it refutes I3a (with complexity quantifier $k \ge 2$).
4. **Control 4 (Phase 93 computable slow witness $x_{\mathrm{slow}, f}$, [Effective/Slow.md](../../phase93/Effective/Slow.md)):** For each given unbounded nondecreasing computable schedule $f$ (with the witness chosen **after** $f$) and any admissible rational starting interval in $(0, 1)$, $x_{\mathrm{slow}, f}$ is **computable and absolutely normal in every fixed integer base $b \ge 2$** ($\forall b, d,\; \eta_T(d; b) \to 0$ and $D_T(x; b) \to 0$), yet along an explicit sequence $(N_j, b_j = 2^{r_j})$ with $b_j < f(N_j)$ and $(\log b_j)/N_j < 1/j$ satisfies $D_{N_j}^*(x; b_j) > 1 - 2^{-j}$ and $\liminf_{N\to\infty} N^{-1}\log R_x(N, \epsilon) = 0$ for every fixed $\epsilon \in (0, 1)$. Note that normality does **not** certify the `GF-633` uniform exclusion or the $D = 1$ superlinear onset (already $d = 2, v = 32$ fails on the admissible starting interval $(0, 2^{-48})$).
5. **Control 5 (Phase 93 `GF-665` scalar-vs-joint $X = (1 + \sqrt{1 + 4Y})/2$, [Images/README.md](../../phase93/Images/README.md) §C2):** With $Y$ fair ternary Cantor (so $X^2 - X = Y$), the law of $X$ is atomless (hence $X$ is **almost surely noncomputable** and ineligible for computability premises like I7; note also $X \in (1, 1 + 2^{-48})$ has positive Cantor-branch probability $\ge 2^{-31}$ since $3^{-31} < 2^{-48}$, failing $D = 1$ at $d = 2, v = 32$). By `GF-665`, the exceptional space for $f(t) = t^2 - t$ is the linear span $E_f = \mathbb{Q} + \mathbb{Q} f$. Every integer power $t^m$ ($m \in \mathbb{Z}\setminus\{0\}$) has Wronskian $W_f(t^m) = (2t-1)(t^m)'' - 2(t^m)' = 2m(m-2)t^{m-1} - m(m-1)t^{m-2}$; its two coefficients $2m(m-2)$ and $-m(m-1)$ cannot vanish simultaneously for $m \ne 0$, so $t^m \notin E_f$ and $H_m''(y)$ has only finitely many zeros. Hence `GF-665` proves **unconditionally** that every power $X^m$ ($m \ne 0$) is a.s. absolutely normal, while the integer projection $(-1, 1)\cdot(X, X^2) = X^2 - X = Y$ omits the middle third $[1/3, 2/3)$ almost surely (away from countable ternary endpoints), refuting base-$3$ joint normality of $(X, X^2)$. For **full scalar base-range rates** ($\lim N^{-1}\log R_{X^m}(N, \varepsilon) = I(\varepsilon)$), covering the complement of algebraic points and the finitely many curvature zeros by countably many closed Cantor cylinders $J_w$ gives polynomial Fourier decay $|\widehat{\mu_{m,w}}(\xi)| \le A_w |\xi|^{-1/36}$ on each $J_w$ ([Decay.md](../../phase93/Images/Decay.md)); **conditional on** the polynomial-decay full-rate theorem (proved in sibling Phase 94 Packages A1/A2 and B [Typicality/README.md](../Typicality/README.md) §B1, not yet integrated at Package C's draft pin `954b0438`), taking the countable union of null exceptions across safe cylinders and intersecting over $m \in \mathbb{Z}\setminus\{0\}$ yields full scalar rates for every $X^m$ (which already gives a range onset for each fixed tolerance) alongside the same base-$3$ joint failure.

### 2.2 Crisp Implication Matrix Across All Controls

**Exact premise definitions for I1–I3b:**
- **I1:** Fix a finite binary word menu $\mathcal{W}$ containing depth-$2$ words and tolerance $\varepsilon \in (0, 1/4)$. *Premise:* there exists a cut $M$ with $\max_{w \in \mathcal{W}} |c_M(w)/M - 2^{-|w|}| < \varepsilon$ **and** $x$ obeys the `GF-633` uniform exclusion ($\|D 2^v x\| \le 2^{-v/d} \implies \log v \le 2^{27} d^2 \log^2(2d)$ for all $d \ge 2, D \ge 1, v \ge 1024 d(1 + \log_2 D)$). *Conclusion:* $\liminf V_{\mathrm{chg}}(N)/N > 0$ and $D^+(x; 2) < 1$.
- **I2:** *Premise:* $p(k) = 2^k$ ($\forall k \ge 1$) + subsequential $D_{N_j}(x; 2) \to 0$ + `GF-633` uniform exclusion above. *Conclusion:* persistent $D^+(x; 2) < 1$ and $\liminf V_{\mathrm{chg}}(N)/N > 0$.
- **I3a:** *Premise:* Exception-free linear-onset all-quality exclusion $\|D 2^v x\| > 2^{-v/d}$ for all $d \ge 2, D \ge 1, v \ge 20 d(1 + \log_2 D)$. *Conclusion:* $\exists k \ge 2,\; p(k) \ge k + 2$, or simple normality. *(Note: setting $D = 1$ and $d = \lfloor v/20 \rfloor$ for $v \ge 40$ yields $\|2^v x\| > 2^{-30}$, forcing bounded runs and excluding **every** disjunctive control as well as `BA-351`.)*
- **I3b:** *Premise:* Exception-free **$D = 1$** superlinear-onset bound $\|2^v x\| > 2^{-v/d}$ for all $d \ge 2$ and $v \ge 8 d(\log_2\log_2 d + 2)$ (together with eventual onset $V_0(d, D)$ for each fixed $d \ge 2, D \ge 1$, matching `BA-351` / `docs/atlas/barriers.toml:5649`; unrestricted $D$ with a $D$-independent onset is defeated for every real $x$ by Dirichlet pigeonhole at any fixed eligible $v$). *Conclusion:* $\liminf V_{\mathrm{chg}}(N)/N > 0$. *(Note: at $D = 1$, Fibonacci passes by its run cap, `GF-633`/`GF-634` zero epochs and $x_{\mathrm{Ch}}$ fail by long runs — explicitly $x_{\mathrm{Ch}}$ fails at $u = 74, d = 2^{73}, v = T_{73} + 1$ — while `Slow` and $X$ fail at $d = 2, v = 32$ on $(0, 2^{-48})$ and $(1, 1 + 2^{-48})$ respectively.)*

Key: **REFUTES** = control satisfies the premise and violates the conclusion; **Survives (P+C)** = control satisfies both premise and conclusion; **N/A (fails P)** = control is proved to violate the premise; **Unproved P** = premise is not established for this control (or fails on admissible instantiations); **PROVED** = implication is a theorem.

| Proposed Implication | Status | Ctrl 1 (`GF-633` collapse family) | Ctrl 2 (`GF-634` accel. osc.) | Ctrl 3 (`GF-648` Sturmian) | Ctrl 4 (Ph.93 `Slow.md`) | Ctrl 5 (metric $X^2-X=Y$) | Solvable ($x_{\mathrm{Ch}}$) | Aux (`BA-351` slow-gap) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **I1:** $\exists M$ balanced on $\mathcal{W}$ (tol. $\varepsilon < 1/4$) + `GF-633` exclusion $\implies$ $\liminf V_{\mathrm{chg}}/N > 0$ & $D^+ < 1$ | **Refuted** | **REFUTES** (indexed by $M$) | **REFUTES** (w/ normal init. epochs) | N/A (fails P: no `11`) | Unproved P | Unproved P | Unproved P | N/A (fails P: no `11`) |
| **I2:** $p(k)=2^k$ + subseq. $D_{N_j}\to 0$ + `GF-633` exclusion $\implies$ persistent $D^+ < 1$ | **Refuted** | N/A (fails P) | **REFUTES** (accel. schedule) | N/A (fails P) | Unproved P | Unproved P | Unproved P | N/A (fails P) |
| **I3a:** $\lVert D2^v x\rVert > 2^{-v/d}$ ($v \ge 20d(1+\log_2 D)$) $\implies$ ($\exists k \ge 2,\, p(k)\ge k+2$) or simple normality | **Refuted** | N/A (fails P: long runs) | N/A (fails P: disjunctive) | **REFUTES** | N/A (fails P: disjunctive) | N/A (fails P: a.s. disj.) | N/A (fails P: disjunctive) | N/A (fails P: long runs) |
| **I3b:** $D=1$ bound $\lVert 2^v x\rVert > 2^{-v/d}$ ($v \ge 8d(\log_2\log_2 d+2)$) + eventual fixed $(d,D)$ $\implies$ $\liminf V_{\mathrm{chg}}/N > 0$ | **Refuted** | N/A (fails P: zero epochs) | N/A (fails P: zero epochs) | **Survives (P+C)** (run cap; cannot refute!) | Unproved P (fails on $(0,2^{-48})$) | Unproved P (fails on $(1,1+2^{-48})$) | N/A (fails P: $u=74$ run) | **REFUTES** |
| **I4:** Base-$2$ normality $\implies$ uniformly bounded one-step transition potential ($\lvert\Phi(S_n)\rvert \le B$) | **Refuted** | N/A (fails P) | N/A (fails P) | N/A (fails P; has $\lvert\Phi\rvert\le 1$) | **REFUTES** | **REFUTES** (a.s. $X$) | **REFUTES** | N/A (fails P) |
| **I5:** $\liminf_{T\to\infty} \rho_T(1,2) > 0$ $\implies$ $\liminf V_{\mathrm{chg}}/T > 0$ and $D^+(x;2) < 1$ | **PROVED** (Thm C1.1(3)) | N/A ($\rho_{1,2}\to 0$) | N/A ($\liminf=0$) | Survives (P+C) | Survives (P+C) | Survives (a.s. $X$) | Survives (P+C) | N/A ($\rho_{1,2}\to 0$) |
| **I6:** $\forall d \ge 0,\; \eta_T(d) \to 0$ $\iff$ base-$2$ normality | **PROVED** (Thm C1.1–C1.2) | N/A (fails P) | N/A (fails P) | N/A (fails P) | Survives (P+C) | Survives (a.s. $X$) | Survives (P+C) | N/A (fails P) |
| **I7:** Computable absolute normality ($\forall b, d,\; \eta_T(d;b)\to 0$) $\implies$ $\liminf N^{-1}\log R_x(N,\epsilon) > 0$ | **Refuted** | N/A (fails P) | N/A (fails P) | N/A (fails P) | **REFUTES** (witness after $f$) | N/A (ineligible: a.s. noncomp.) | Unproved P (base $>2$ open) | N/A (fails P) |
| **I8:** All-power scalar absolute normality ($\forall m \ne 0$, $X^m$; + full scalar rates, cond. on Ph.94 A/B) $\implies$ joint normality of $(X, X^2)$ | **Refuted** (norm.: uncond. `GF-665`; rates: cond.) | N/A (fails P) | N/A (fails P) | N/A (fails P) | N/A (fails P) | **REFUTES** (proj. $(-1,1)$) | N/A (fails P) | N/A (fails P) |

*(Note on I7: an effective computable full-rate witness separate from metric $X$ exists by Phase 93 `GF-664` [Selection.md](../../phase93/Effective/Selection.md); metric $X$ itself is a.s. noncomputable and therefore ineligible for I7.)*

### 2.3 Operational Hypothesis Classification of Classical Constants vs Proved Constructions

We classify the six unmodified classical constants alongside proved constructions **strictly by the mathematical hypotheses currently proved for them**. **Explicit methodological rules:** (1) We attribute **no** shared intrinsic obstruction, **no** logical independence, and **no** normality or nonnormality to the difficulty of our proofs. (2) We cleanly separate **inherent impossibility inside an explicitly defined method class** (a proved barrier showing two numbers share the method's entire hypothesis set while having opposite digit behavior) from **inability to prove** (our current failure to extract an ordinary-time inequality from a constant's specific defining equation).

| Constant / Construction | Defining Generative Rule | Currently Proved Rational-Approximation & Digit Hypotheses | Known Method-Class Impossibility (Proved Barriers) | Current Status of Ordinary-Time Scale Survival (`I5`/`I6`) |
| --- | --- | --- | --- | --- |
| **$\sqrt{2}$ (`BC-01`)** | Algebraic deg. 2: $x^2 - 2 = 0$; periodic CF $[1;\overline{2}]$; Pell–Ostrowski (`GF-68`) | $\mu = 2$ (Liouville/Roth); $\ge c\sqrt{N}$ binary ones (BBCP 2004); $p(n)/n \to \infty$ (Adamczewski–Bugeaud 2007); $\gg (\log N)^{3/2}/(\log\log N)^{1/2}$ base-$b$ transitions (Bugeaud–Evertse 2008); `CC-94` initialized binary envelope ($N\ge 40$) & `CC-95` deadlines | $\mu = 2$ alone guarantees at most $\Omega(\log N)$ transitions (`BC-45` has $\mu=2$ and $O(\log N)$ transitions, while normal `LS-83` also has $\mu=2$); $p$-adic polynomial-forcing & squaring-carry barriers (`GF-40`, `GF-62`); window–denominator barrier (`CC-50`) | **Open** (inability to prove bounded Pell–Ostrowski ground-index density `GF-68` or $\liminf\rho_T(1,2) > 0$) |
| **$\phi = (1+\sqrt{5})/2$ (`BC-04`)** | Algebraic deg. 2: $x^2 - x - 1 = 0$; CF $[\overline{1}]$; Zeckendorf (`CC-07`) | Same $\mu = 2$, BBCP ($\ge c\sqrt{N}$ ones), Adamczewski–Bugeaud ($p(n)/n\to\infty$), Bugeaud–Evertse transitions, `CC-94` initialized binary envelope ($N\ge 40$) & `CC-95` deadlines | Same $\mu = 2$ universal lower-guarantee limit (`BC-45` vs `LS-83`), $p$-adic polynomial-forcing, squaring-carry, and window–denominator barriers (`CC-50`, `GF-40`, `GF-62`) | **Open** (inability to prove bounded least Zeckendorf index density `CC-07` or $\liminf\rho_T(1,2) > 0$) |
| **$\ln 2$ (`BC-09`)** | Transcendental; BBP/Taylor $\sum_{n\ge 1} 2^{-n}/n$; $N_{n+1}/L_{n+1} = 2N_n/L_n + 1/(n+1)$ | $\mu \le 3.57455391$ (Marcovecchio 2009); `CC-90` ($\gg G(N)$ transitions for all $b \ge 2$); `CC-91` ($N(1-D_N)\gg G(N)\log N/\log b$ for $2 \le b \le N/G(N)$); `CC-92` moving-window returns; `CC-94` initialized envelope ($N\ge 40$) & `CC-95` deadlines; `CC-98` carry equivalence | Scalar all-quality exclusion + finite balanced prefixes matched in order by `GF-632`/`633`/`634`; window–denominator (`CC-50`) and fixed-prime regrouping (`BA-80`–`89`) barriers | **Open** ($\rho_T(1,2) \gg G(T)/T$ proved, §1.6; inability to control $\mathbb{Z}/L_n\mathbb{Z}$ residues with $2^n/L_n \to 0$; `CC-98` Missing Lemma) |
| **$\pi$ (`BC-08`)** | Transcendental; 4-slot base-16 BBP formula; repeated fibre $e^{2\pi i j} = 1$ | $\mu < 7.103205334138$ (Zeilberger–Zudilin 2020); `CC-90` ($\gg G(N)$ transitions for all $b \ge 2$); `CC-91` ($N(1-D_N)\gg G(N)\log N/\log b$ for $2 \le b \le N/G(N)$); `CC-92` moving-window returns; `CC-94` envelope & `CC-95` deadlines | Same scalar all-quality barrier (`GF-632`/`633`/`634`); BBP denominator rate $3/2$ & Bellard rate $1$ (`SY-21`); `CC-50` window–denominator barrier; 8-slot hex floor (`BA-88`) | **Open** ($\rho_T(1,2) \gg G(T)/T$ via `CC-90` on $\pi, 3\pi$; inability to prove $\liminf \rho_T(1,2) > 0$ or $D^+(\pi; b) < 1$ in any base $b \ge 2$) |
| **$e$ (`BC-16`)** | Transcendental; Taylor $\sum 1/k!$; explicit Hurwitz CF $[2; 1, 2, 1, 1, 4, \dots]$ | Exact $\mu(e) = 2$ (Euler 1744); restricted-denominator bounds (`GF-173`, `GF-183`); $p(n) - n \to \infty$ (Adamczewski 2010) and $\limsup p(n)/n \ge 4/3$ in all bases $b \ge 2$ (Bugeaud–Kaneko–Kim via `GF-149`); $\Omega(\log N)$ transitions; `CC-94` envelope & `CC-95` deadlines | $\mu = 2$ alone guarantees at most $\Omega(\log N)$ transitions (`BC-45` has $\mu=2$ and $O(\log N)$ transitions, imposing no upper bound on normal `LS-83`); factorial odd-part obstruction against finite-prime $S$-partitions (`BA-87`, `GF-205`); `CC-50` | **Open** (inability to upgrade $\Omega(\log N)$ transitions or local Padé sections to positive density; even $G(N)$ is not yet proved for $e$) |
| **$\zeta(3)$ (`BC-22`)** | Irrational (Apéry 1978, transcendence open); Apéry recurrence; order-3 Broadhurst BBP | Finite $\mu \le 5.513891$ (Rhin–Viola 2001); $\Omega(\log N)$ transitions from finite $\mu$; local Apéry/Broadhurst moving-window residue laws (`GF-175`, `GF-184`, `GF-261`) | Cubic denominator growth ($p^3$ exact prime power in prefix denominators) triggers superlinear denominator barrier (`GF-28`) and indefinite Hankel obstruction (`GF-50`); `CC-50` | **Open** (strictly weaker current hypothesis profile than $\ln 2, \pi, \sqrt{2}, \phi$: neither superlogarithmic $G(N)$ transitions nor superlinear $p(n)$ is currently proved) |
| **$x_{\mathrm{Ch}}$ (Proved construction)** | Deterministic integer-enumeration state $S_n = (r_n, a_n, j_n)$, $S_0 = (1, 1, 0)$ | Exact complete-width $d$-word counts $2^{s-d}(\#1(w)+(s-d)/2)$; exact signed discrepancy envelope $\Psi(t) \in [1/6, 2/3]$ (`GF-639`, `GF-645`); base-$2$ normal | Bounded one-step transition potential fails (disjunctive); base-$2$ construction gives no automatic normality in bases not powers of $2$ | **PROVED (base 2):** $\eta_{T_u}(d) \sim \frac{1}{2(\log_2 T_u)^2} \to 0$ and $\lvert\Phi_{\mathrm{Ch}}(S_N)\rvert = O(N/\log N)$ (Thm C1.5) |
| **`LS-82` (Paper proof construction)** | Computable partition of positive odd indices into infinite classes ($a_m = 2/(m 3^m)$) | Algebraically independent sums $\{W_i\}$ over $\mathbb{Q}(\ln 2)$; every nonconstant $R \in \mathbb{Q}(W_{i_1},\dots,W_{i_d})$ is absolutely normal in every $b \ge 2$ with oracle-free effective $\mu = 2$ and exact joint normality criterion | Constructed by active adaptive selection rather than a fixed passive algebraic/analytic identity; does not transfer to unmodified $\ln 2$ | **PROVED (all bases $b \ge 2$, paper):** active budget forces $\eta_T(d;b)\to 0$ for every $b, d$ |
| **`LS-83` (Kernel-verified Lean 4 selector)** | Terminating Lean selector `guardLabels` producing class-zero real `guardX` (`Phase90Guard`) | Unconditional Lean 4 proofs of all-degree joint uniformity `(guardX,...,guardX^D)` in every $b \ge 2$, nonconstant polynomial normality iff, transcendence, closed-form effective $\mu = 2$ onsets for `guardX` and `guardX^2`, and `ExponentAtMostTwo` for all nonconstant rational images | Active adaptive Lean selector (not passive unmodified $\ln 2$); tests alongside `BC-45` that $\mu = 2$ imposes no logarithmic transition cap | **PROVED (all bases $b \ge 2$, Lean):** kernel-verified $\eta_T(d;b)\to 0$ for every $b, d$ |

**What information each proof actually consumes (comparative synthesis):**
- *Generative rules:* In $x_{\mathrm{Ch}}$, the generative rule directly enumerates width-$s$ integers with explicit word counts $2^{s-d}(\#1(w) + (s-d)/2)$, yielding Theorem C1.5. The six classical constants have genuinely **distinct** defining structures with no single shared growth law: $\sqrt{2}$ and $\phi$ are quadratic irrationals with periodic continued fractions (bounded partial quotients, where Pell–Ostrowski / Zeckendorf ground-index densities remain open), whereas $\ln 2, \pi, e, \zeta(3)$ have Taylor/BBP/Apéry series whose induced denominators ($\log L_n = (1 + o(1)) n$ — which does *not* mean $L_n \sim e^n$ — factorial $k!$, BBP rates, or cubic prime powers) obscure ordinary-time digit cancellations in distinct ways.
- *Rational-approximation data:* Finite irrationality exponent $\mu$ alone (even $\mu = 2$) guarantees only $\Omega(\log N)$ transitions: this lower guarantee is sharp on `BC-45` ($O(\log N)$ transitions, $\mu = 2$), while imposing no upper bound on other $\mu = 2$ numbers (such as the normal Lean selector `LS-83`). Reaching $\Omega(G(N))$ transitions requires **stronger** arithmetic inputs — such as the shared-fibre interpolation spread (`CC-89`/`CC-90`) for $\ln 2, \pi$ or Schmidt/subspace methods for algebraic $\sqrt{2}, \phi$ — and even the resulting scalar all-quality exclusions are still blind to positive density (`GF-632`/`633`/`634`, `BA-351`), superlinear complexity (`GF-648`), and persistent discrepancy (`GF-634`).
- *Scalar orbit statistics alone:* Even full computable absolute normality in every fixed base $b$ loses uniform cross-base onset (Control 4, `Slow.md`), and all-power scalar absolute normality (and conditionally full scalar base-range rates) on every nonzero integer power $X^m$ still misses multilinear algebraic coupling between coordinates (Control 5, $X^2 - X = Y$).
- *Joint observations:* Simultaneous multidimensional characters (or Phase 93's coupled $2$-adic transducers under i.i.d. fair bits) expose hidden coordinate relations like $X^2 - X = Y$, but proving joint uniformity on a single deterministic initialized number still requires bridging the point-mass obstruction (Barrier C1.4).

---

## 3. Dependency & Nearest-Prior-Work Table

| Prior Result / Source | Role in Package C | Status / Relation |
| --- | --- | --- |
| Phase 89 `GF-632`/`633`/`634` ([Sparse/README.md](../../phase89/Sparse/README.md), [Backgrounds.md](../../phase89/Sparse/Backgrounds.md)) | Controls 1 & 2 (prescribed-prefix collapse family & accelerated stationary-law oscillation); refutes I1, I2 and bounded/sublinear potentials | Inherited `Paper proof`; reused as diagnostic controls |
| Phase 89 [Persistence/Profile.md](../../phase89/Persistence/Profile.md) & `GF-564` | Complete-width $d$-word count $2^{s-d}(\#1(w)+(s-d)/2)$ and intermediate-width $O_d(1/u)$ frequency error for $x_{\mathrm{Ch}}$ | Inherited `Paper proof`; extended to exact $\Phi_{\mathrm{Ch}}(S_{T_u}) = 1/2$ and $\eta_{T_u}(d) \sim \frac{1}{2(u-1)^2}$ (Thm C1.5) |
| Phase 88 `CC-90`–`CC-92`, Phase 89 `CC-94`–`CC-95`, Phase 90 `CC-98`, `GF-648`, `BA-351` ([Logarithms/README.md](../../phase90/Logarithms/README.md)) | Initialized $\ln 2$ Taylor recurrence, `Open` Missing Lemma, vanishing $\rho_T(1,2) \gg G(T)/T$, Control 3 (Fibonacci Sturmian w/ $F_k$-grid gaps), auxiliary slow-gap witness | Inherited `Paper proof` / `Open`; linked directly to $\rho_T(1,2)$ and signed-potential trichotomy |
| Phase 34 `GF-149`, Phase 90 `LS-82` (paper) & `LS-83` (Lean) | Bugeaud–Kaneko–Kim $4/3$ limsup for $e$ (distinct from Adamczewski's divergence); separate paper partition vs Lean selector baselines for §2.3 | Inherited `Paper proof` / `Kernel-verified` |
| Phase 93 `GF-668` ([Coupled/README.md](../../phase93/Coupled/README.md)) | Contrasting fair-parity full-entropy proof (Fact 1.1: fair marginal + independence + terminal cuts vs deterministic point mass) | Inherited `Paper proof`; isolates why stochastic cut independence fails for $\delta_{\ln 2}$ |
| Phase 93 `GF-664` ([Effective/Slow.md](../../phase93/Effective/Slow.md)) | Control 4 (computable absolutely normal slow witness, chosen after $f$); refutes I7 and bounded-potential converse I4 | Inherited `Paper proof`; reused as diagnostic control |
| Phase 93 `GF-665` ([Images/README.md](../../phase93/Images/README.md), [Decay.md](../../phase93/Images/Decay.md)) & sibling Phase 94 A/B | Control 5 (metric $X = (1+\sqrt{1+4Y})/2$, $X^2 - X = Y$); refutes I8 unconditionally for all-power normality (`GF-665`) and conditionally for full scalar rates (Phase 94 A/B polynomial-decay rate theorem) | Inherited `Paper proof` (`GF-665`) / `Conditional` on sibling Phase 94 A/B rate step |
| OpenAI Dec 25, 2026 (`0364b3e0`, *Artin holomorphy and positive interpolation*) | Direct primary source for C3 experiment in [Interpolation.md](Interpolation.md) | `External input` (unrefereed); route closed methodologically by Thms C3.1–C3.3 |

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
