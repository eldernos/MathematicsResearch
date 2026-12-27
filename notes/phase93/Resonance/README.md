# Matching Exponential Upper Bound on Simultaneous Discrepancy Base Ranges via Bounded-Degree Resonance Counting

**Status:** `Paper proof` with `Finite certificate` controls ([`verify.py`](verify.py), [`expected.txt`](expected.txt)). Cross-model review is not independent human peer review. Finite computations certify only the finite identities and controls explicitly checked.

This directory resolves Phase 93 Package A2 and the upper-side / Fourier-decay extensions of §A3 ([`docs/phase93-dispatch.md`](../../../docs/phase93-dispatch.md) §§Common mathematical contract, A, A2, A3). Without assuming any independence across distinct radices, we prove the sharp exponential upper bound

```math
\limsup_{N \to \infty} \frac{\log B_x^*(N, \epsilon)}{N}
\le \limsup_{N \to \infty} \frac{\log B_x(N, \epsilon)}{N}
\le \limsup_{N \to \infty} \frac{\log B_x^{\mathrm{star}}(N, \epsilon)}{N}
\le I(\epsilon)
```

simultaneously for **every real tolerance** $\epsilon \in (0, 1)$ on a **single** Borel full-measure set $\Omega_{\mathrm{all}} \subseteq [0, 1)$ under Lebesgue measure — and, more generally (§5.2), under **every** Borel probability measure $\mu$ on $[0, 1)$ satisfying polynomial Fourier decay $|\hat{\mu}(\xi)| \le C_\mu |\xi|^{-\sigma}$ ($\xi \in \mathbb{Z} \setminus \{0\}$, $\sigma > 0$).

---

## 0. Exact Definitions, Quantifiers, Scope Separation, and Dependency Map

### 0.1 Discrepancies and Base Ranges (Separate Symbols for Extreme vs. Star)

For $x \in [0, 1)$, an integer radix $b \ge 2$, and $n \ge 0$, write $T_b^n x := \{b^n x\} = b^n x - \lfloor b^n x \rfloor \in [0, 1)$. This adopts the canonical terminating expansion at $b$-adic rationals ($T_b^n(a/b^k) = 0$ for all $n \ge k$). For $N \ge 1$, define the **extreme interval discrepancy** and **star discrepancy** with the half-open convention:

```math
D_N(x; b) := \sup_{0 \le u \le v \le 1} \left| \frac{1}{N} \#\{0 \le n < N : T_b^n x \in [u, v)\} - (v - u) \right|,
```

```math
D_N^*(x; b) := \sup_{0 \le v \le 1} \left| \frac{1}{N} \#\{0 \le n < N : T_b^n x \in [0, v)\} - v \right|.
```

Because $\mathbf{1}_{[u, v)} = \mathbf{1}_{[0, v)} - \mathbf{1}_{[0, u)}$ on $[0, 1)$ for $0 \le u \le v \le 1$, every $x, b, N$ satisfies $D_N^*(x; b) \le D_N(x; b) \le 2 D_N^*(x; b)$.

Per the Phase 93 contract, the superscript $*$ on $B$ denotes **persistence across all cutoffs $M \ge N$**, never star discrepancy. To compare both discrepancy notions without notation collision, define for $\epsilon \in (0, 1)$ and $N \ge 1$ the four ranges (taking values in $\mathbb{N}_{\ge 1} \cup \{\infty\}$, with value $1$ when $b = 2$ fails):

```math
B_x(N, \epsilon) := \sup\{B \in \mathbb{N} : B \ge 1,\ D_N(x; b) \le \epsilon \text{ for every } 2 \le b \le B\},
```

```math
B_x^*(N, \epsilon) := \sup\{B \in \mathbb{N} : B \ge 1,\ D_M(x; b) \le \epsilon \text{ for every } M \ge N,\ 2 \le b \le B\},
```

```math
B_x^{\mathrm{star}}(N, \epsilon) := \sup\{B \in \mathbb{N} : B \ge 1,\ D_N^*(x; b) \le \epsilon \text{ for every } 2 \le b \le B\},
```

```math
B_x^{\mathrm{star},*}(N, \epsilon) := \sup\{B \in \mathbb{N} : B \ge 1,\ D_M^*(x; b) \le \epsilon \text{ for every } M \ge N,\ 2 \le b \le B\}.
```

**Lemma 0.1 (First-bad-base characterization and pointwise dominance).** *For every $x \in [0, 1)$, $\epsilon \in (0, 1)$, and $N \ge 1$:*
1. *$B_x(N, \epsilon) = \inf\{b \in \mathbb{N} : b \ge 2,\ D_N(x; b) > \epsilon\} - 1$ (with $\infty - 1 = \infty$), and analogously for $B_x^{\mathrm{star}}(N, \epsilon)$.*
2. *$B_x^*(N, \epsilon) = \inf_{M \ge N} B_x(M, \epsilon)$ and $B_x^{\mathrm{star},*}(N, \epsilon) = \inf_{M \ge N} B_x^{\mathrm{star}}(M, \epsilon)$, so both persistent ranges are nondecreasing in $N$ (whereas $B_x(N, \epsilon)$ and $B_x^{\mathrm{star}}(N, \epsilon)$ need not be monotone in $N$).*
3. *Each of the four ranges is nondecreasing in $\epsilon \in (0, 1)$, and pointwise everywhere on $[0, 1)$:*

```math
1 \le B_x^*(N, \epsilon) \le B_x(N, \epsilon) \le B_x^{\mathrm{star}}(N, \epsilon),
\qquad
1 \le B_x^*(N, \epsilon) \le B_x^{\mathrm{star},*}(N, \epsilon) \le B_x^{\mathrm{star}}(N, \epsilon).
```

*Proof.* (1) An integer $B \ge 1$ satisfies $(\forall\, 2 \le b \le B,\ D_N(x; b) \le \epsilon)$ if and only if no integer $b \in [2, B]$ satisfies $D_N(x; b) > \epsilon$, i.e., $B \le b_{\min} - 1$ where $b_{\min} = \inf\{b \ge 2 : D_N(x; b) > \epsilon\}$. (2) $B \le B_x^*(N, \epsilon) \iff (\forall M \ge N,\ \forall\, 2 \le b \le B,\ D_M(x; b) \le \epsilon) \iff (\forall M \ge N,\ B \le B_x(M, \epsilon)) \iff B \le \inf_{M \ge N} B_x(M, \epsilon)$. (3) Monotonicity in $\epsilon$ is immediate from $D_N \le \epsilon_1 \implies D_N \le \epsilon_2$ for $\epsilon_1 \le \epsilon_2$, and dominance follows from $D_M^*(x; b) \le D_M(x; b)$ and restricting $M \ge N$ to $M = N$. $\square$

> [!IMPORTANT]
> Because $B_x^{\mathrm{star}}(N, \epsilon)$ dominates all four ranges pointwise, proving $\limsup_{N \to \infty} N^{-1} \log B_x^{\mathrm{star}}(N, \epsilon) \le I(\epsilon)$ establishes the exact same upper rate $I(\epsilon)$ simultaneously for $B_x^{\mathrm{star}}$, $B_x^{\mathrm{star},*}$, $B_x$, and $B_x^*$, without losing a factor of $2$ between $D_N^*$ and $D_N$.

### 0.2 Scope Separation and Nearest Prior Results

- **Measure-theoretic vs. individual statements:** Theorems 4.1, 5.1, and 5.3 are metric statements holding almost everywhere with respect to Lebesgue measure (or a certified Fourier-decay probability measure $\mu$). They supply **no** uniform rate over all computable reals and **no** inference for any individual unmodified classical constant ($\pi, e, \ln 2, \ln 3, \sqrt{2}, \varphi$). An effectively selected witness belongs to Package B; nonlinear Cantor pushforwards belong to Package C (interfaced in §5.2).
- **Nearest prior repository results:**
  - [Phase 88 common-fibre discrepancy bound](../../phase88/Radices/SharedFibre.md): bounds the gap $N(1 - D_N(z; b))$ *below $1$* for $\pi$, $\log(a/c)$, and $\arctan(1/2)$; does not bound $D_N$ near $0$.
  - [Phase 89 finite persistence](../../phase89/Persistence/README.md): propagates single-base discrepancy contractions across all future cutoffs $M \ge N$.
  - [Phase 33 cap-two joint discrepancy](../../phase33/cap-two.md): uses polynomial Fourier decay along a Furstenberg measure for fixed-base $N^{-1/2}(\log N)^{O(1)}$ discrepancy by discarding $O(\log H)$ early iterates in squared Weyl sums.
  - [Phase 92 all-radix Champernowne profiles](../../phase92/Radices/README.md): separates finite-$N$ extreme and star constants for a base-dependent normal construction $C_b$ (changing the number with $b$, unlike the fixed-$x$ range $B_x(N, \epsilon)$ studied here).

| Component | Statement & Section | Evidence Status | Key Input / Potential Failure Mode Neutralized |
| --- | --- | --- | --- |
| Rate function $I(\epsilon)$ & true minimizer $p_*(\epsilon)$ | Proposition 1.1 (§1) | `Paper proof` + `Finite certificate` | KL asymmetry refutes midpoint $p_{\mathrm{mid}} = (1-\epsilon)/2$: $p_*(\epsilon) = \frac{1}{2} - \frac{1}{3}\epsilon + O(\epsilon^3)$ and $I(\epsilon) = 2\epsilon^2 + \frac{4}{9}\epsilon^4 + O(\epsilon^6) < \epsilon\log\frac{1+\epsilon}{1-\epsilon}$. |
| Inner-tapered Fejér test $f$ & multilinear $W_b(x)$ | Lemmas 2.1–2.4 (§2) | `Paper proof` + `Finite certificate` | Strictly ordered $N$-independent DAG $(\epsilon,\lambda)\to p\to(\tau,\delta)\to\eta\to K$; inner taper kills $1/2$ Gibbs leakage at $0$ and $p$; omitting $n=0$ kills universal $O(1)$ cross-base covariance. |
| Leading-power resonance pair bound | Theorem 3.1 (§3) | `Paper proof` + `Finite certificate` | Zero rows impossible for $H \ge K+1$; top coefficients have opposite signs; primitive-pair log-interval count gives $|\mathcal{R}_H(b)| \le K^2(31 + 30\log K)N^2$ uniformly in $H \ge 2K+2$. |
| Sharp Lebesgue-a.e. upper bound (all real $\epsilon$, both $D_N^*$ and $D_N$) | Theorem 4.1 (§4) | `Paper proof` | Resonant pairs charged via $W_b W_c \le W_b$ (costing $\mu_N$, not $1$); rational squeezing from above via local Lipschitz continuity of $I(\epsilon)$. |
| Varying tolerances $\epsilon_N \downarrow 0$ | Theorem 5.1 & Prop. 5.2 (§5.1) | `Paper proof` | $\log B_x(N, \epsilon_N) \sim 2 N \epsilon_N^2$ supported for $\epsilon_N \to 0,\ N\epsilon_N^2 / \log N \to \infty$; LIL collapse $B_x = 1$ i.o. for $\epsilon_N \le c\sqrt{\log\log N / N}$; frozen vs. moving persistence separated. |
| Polynomial Fourier-decay measures $|\hat{\mu}(\xi)| \le C_\mu |\xi|^{-\sigma}$ | Theorem 5.3 & Prop. 5.4 (§5.2) | `Paper proof` | Discarding $N_0 = \lfloor \log N \rfloor = o(N)$ iterates + near-cancellation cutoff $\Lambda_N$ proves full upper bound $\le I(\epsilon)$ $\mu$-a.e.; counterexample $\mu_\gamma$ proves small-base lower-tail obstruction. |

---

## 1. Exact Calculus of $I(\epsilon)$ and Refutation of the Midpoint Minimizer

Throughout this note $\log$ denotes the natural logarithm, with $0 \log 0 := 0$. For $0 < \epsilon < 1$ and $0 < p < 1 - \epsilon$, define

```math
\Phi_\epsilon(p) := D_{\mathrm{KL}}(p + \epsilon \,\|\, p)
= (p + \epsilon)\log\frac{p + \epsilon}{p} + (1 - p - \epsilon)\log\frac{1 - p - \epsilon}{1 - p},
\qquad
I(\epsilon) := \inf_{0 < p < 1 - \epsilon} \Phi_\epsilon(p).
```

**Proposition 1.1 (True minimizer, strict midpoint gap, envelope derivative, and Taylor expansion).** *For every $\epsilon \in (0, 1)$:*
1. *Boundary limits and strict convexity: $\lim_{p \downarrow 0} \Phi_\epsilon(p) = +\infty$, $\lim_{p \uparrow 1 - \epsilon} \Phi_\epsilon(p) = -\log(1 - \epsilon) \in (0, \infty)$, and on $(0, 1 - \epsilon)$,*

```math
\Phi_\epsilon'(p) = \log\frac{(p + \epsilon)(1 - p)}{p(1 - p - \epsilon)} - \frac{\epsilon}{p(1 - p)},
\qquad
\Phi_\epsilon''(p) = \frac{\epsilon^2}{p^2(p + \epsilon)} + \frac{\epsilon^2}{(1 - p)^2(1 - p - \epsilon)} > 0.
```

2. *Strict suboptimality of $p_{\mathrm{mid}} := (1 - \epsilon)/2$: Evaluating at the midpoint $p_{\mathrm{mid}}$ yields $\Phi_\epsilon(p_{\mathrm{mid}}) = \epsilon \log\frac{1 + \epsilon}{1 - \epsilon} = 2\epsilon^2 + \frac{2}{3}\epsilon^4 + \frac{2}{5}\epsilon^6 + \dots$, whereas*

```math
\Phi_\epsilon'\left(\frac{1 - \epsilon}{2}\right) = 2\log\frac{1 + \epsilon}{1 - \epsilon} - \frac{4\epsilon}{1 - \epsilon^2}
= -4 \sum_{m = 1}^\infty \frac{2m}{2m + 1}\epsilon^{2m + 1} < 0.
```

   *Hence $p_{\mathrm{mid}}$ is **never** the minimizer of $\Phi_\epsilon$ on $(0, 1 - \epsilon)$. Instead, $\Phi_\epsilon$ attains its minimum at a unique point $p_*(\epsilon) \in (0, 1 - \epsilon)$ satisfying*

```math
\frac{1 - \epsilon}{2} < p_*(\epsilon) < \min\left(\frac{1}{2},\, 1 - \epsilon\right),
\qquad
\log\frac{(p_*(\epsilon) + \epsilon)(1 - p_*(\epsilon))}{p_*(\epsilon)(1 - p_*(\epsilon) - \epsilon)} = \frac{\epsilon}{p_*(\epsilon)(1 - p_*(\epsilon))}.
```

3. *Monotonicity, local Lipschitz continuity, and global sandwich: $I : (0, 1) \to (0, \infty)$ is real-analytic and strictly increasing with envelope derivative*

```math
I'(\epsilon) = \frac{\epsilon}{p_*(\epsilon)\big(1 - p_*(\epsilon)\big)} > 4\epsilon,
\qquad
2\epsilon^2 < I(\epsilon) < \min\left(\epsilon \log\frac{1 + \epsilon}{1 - \epsilon},\, -\log(1 - \epsilon)\right).
```
4. *Exact small-$\epsilon$ asymptotics: Extending $\Phi_\epsilon(p)$ to $(-1, 1)$ satisfies $\Phi_{-\epsilon}(1 - p) = \Phi_\epsilon(p)$, so $p_*(\epsilon) - \frac{1}{2}$ is odd and $I(\epsilon)$ is even around $\epsilon = 0$, with*

```math
p_*(\epsilon) = \frac{1}{2} - \frac{1}{3}\epsilon + O(\epsilon^3),
\qquad
I(\epsilon) = 2\epsilon^2 + \frac{4}{9}\epsilon^4 + O(\epsilon^6).
```

*Proof.*
(1) As $p \downarrow 0$, $-(p + \epsilon)\log p \to +\infty$ while all other terms stay bounded. As $p \uparrow 1 - \epsilon$, writing $q = 1 - p - \epsilon \downarrow 0$ gives $(1 - q)\log\frac{1 - q}{1 - \epsilon - q} + q\log\frac{q}{\epsilon + q} \to -\log(1 - \epsilon) + 0$. Differentiating $\Phi_\epsilon$ directly gives

```math
\Phi_\epsilon'(p) = \log\frac{p + \epsilon}{p} + (p + \epsilon)\left(\frac{1}{p + \epsilon} - \frac{1}{p}\right)
- \log\frac{1 - p - \epsilon}{1 - p} + (1 - p - \epsilon)\left(\frac{-1}{1 - p - \epsilon} + \frac{1}{1 - p}\right)
= \log\frac{(p + \epsilon)(1 - p)}{p(1 - p - \epsilon)} - \frac{\epsilon}{p} - \frac{\epsilon}{1 - p},
```

and $\frac{\epsilon}{p} + \frac{\epsilon}{1 - p} = \frac{\epsilon}{p(1 - p)}$. Differentiating once more gives

```math
\Phi_\epsilon''(p) = \left(\frac{1}{p + \epsilon} - \frac{1}{p} + \frac{\epsilon}{p^2}\right)
+ \left(\frac{1}{1 - p - \epsilon} - \frac{1 - 0}{1 - p} - \frac{\epsilon}{(1 - p)^2}\right)
= \frac{\epsilon^2}{p^2(p + \epsilon)} + \frac{\epsilon^2}{(1 - p)^2(1 - p - \epsilon)} > 0.
```

(2) Under $p \mapsto 1 - p - \epsilon$, $\Phi_\epsilon(1 - p - \epsilon) = D_{\mathrm{KL}}(p \,\|\, p + \epsilon) \ne D_{\mathrm{KL}}(p + \epsilon \,\|\, p) = \Phi_\epsilon(p)$ because Kullback–Leibler divergence is asymmetric. Substituting $p_{\mathrm{mid}} = (1 - \epsilon)/2$ into $\Phi_\epsilon'$ and expanding $\log\frac{1+\epsilon}{1-\epsilon} = 2\sum_{m=0}^\infty \frac{\epsilon^{2m+1}}{2m+1}$ against $\frac{2\epsilon}{1-\epsilon^2} = 2\sum_{m=0}^\infty \epsilon^{2m+1}$ yields $-4\sum_{m=1}^\infty \frac{2m}{2m+1}\epsilon^{2m+1} < 0$. Moreover, $\lim_{p \uparrow 1 - \epsilon} \Phi_\epsilon'(p) = +\infty$ (from $-\log(1 - p - \epsilon) \to +\infty$), and whenever $\epsilon < 1/2$,

```math
\Phi_\epsilon'\left(\frac{1}{2}\right) = \log\frac{1 + 2\epsilon}{1 - 2\epsilon} - 4\epsilon
= 2 \sum_{m = 1}^\infty \frac{(2\epsilon)^{2m + 1}}{2m + 1} > 0,
```

whereas for $\epsilon \ge 1/2$ one already has $1 - \epsilon \le 1/2$. Strict convexity therefore places the unique zero $p_*(\epsilon)$ of $\Phi_\epsilon'$ strictly inside $\big(\frac{1 - \epsilon}{2}, \min(\frac{1}{2}, 1 - \epsilon)\big)$, forcing $I(\epsilon) = \Phi_\epsilon(p_*(\epsilon)) < \min\big(\Phi_\epsilon(p_{\mathrm{mid}}), -\log(1 - \epsilon)\big)$.

(3) For fixed $p \in (0, 1 - \epsilon)$, $\frac{\partial}{\partial \epsilon} \Phi_\epsilon(p) = \log\frac{(p + \epsilon)(1 - p)}{p(1 - p - \epsilon)} > 0$. If $0 < \epsilon_1 < \epsilon_2 < 1$, then $p_1 := p_*(\epsilon_1) \in (0, 1 - \epsilon_1)$ satisfies $1 - p_1 - \epsilon_1 =: 2\rho > 0$; for every $\epsilon_2 \in [\epsilon_1, \epsilon_1 + \rho]$, $p_1 \in (0, 1 - \epsilon_2)$ with $1 - p_1 - \epsilon_2 \ge \rho$, so

```math
I(\epsilon_2) - I(\epsilon_1) \le \Phi_{\epsilon_2}(p_1) - \Phi_{\epsilon_1}(p_1) \le (\epsilon_2 - \epsilon_1)\log\frac{1}{p_1 \rho},
```

and $I(\epsilon_1) \le \Phi_{\epsilon_1}(p_*(\epsilon_2)) < \Phi_{\epsilon_2}(p_*(\epsilon_2)) = I(\epsilon_2)$. By the Implicit Function Theorem on $\Phi_\epsilon'(p) = 0$ (since $\Phi_\epsilon'' > 0$), $p_*(\epsilon)$ is real-analytic on $(0, 1)$, and $I'(\epsilon) = \Phi_\epsilon'(p_*(\epsilon)) p_*'(\epsilon) + \frac{\partial \Phi_\epsilon}{\partial \epsilon}(p_*(\epsilon)) = \log\frac{(p_*+\epsilon)(1-p_*)}{p_*(1-p_*-\epsilon)} = \frac{\epsilon}{p_*(\epsilon)(1 - p_*(\epsilon))} > 4\epsilon$ because $p_*(\epsilon) < 1/2$. Integrating from $0$ to $\epsilon$ gives $I(\epsilon) > 2\epsilon^2$.

(4) Writing $p = \frac{1}{2} + c\epsilon$, $A = 2c\epsilon$, $B = 2(c + 1)\epsilon$, and $h(A, B) = \frac{1}{2}(1 + B)[\log(1 + B) - \log(1 + A)]$ gives $\Phi_\epsilon(\frac{1}{2} + c\epsilon) = h(A, B) + h(-A, -B)$. Expanding in even degree gives

```math
h(A, B) + h(-A, -B) = \frac{(B - A)^2}{2} + \frac{(B - A)^2(B^2 + 2AB + 3A^2)}{12} + O(\epsilon^6)
= 2\epsilon^2 + \frac{4}{3}(6c^2 + 4c + 1)\epsilon^4 + O(\epsilon^6).
```

The quadratic $6c^2 + 4c + 1$ attains its unique minimum $\frac{1}{3}$ at $c_* = -\frac{1}{3}$ (whereas $c = -\frac{1}{2}$, corresponding to $p_{\mathrm{mid}}$, gives $\frac{1}{2}$ and coefficient $\frac{2}{3}\epsilon^4$). Substituting $c_* = -\frac{1}{3}$ yields $p_*(\epsilon) = \frac{1}{2} - \frac{1}{3}\epsilon + O(\epsilon^3)$ and $I(\epsilon) = 2\epsilon^2 + \frac{4}{9}\epsilon^4 + O(\epsilon^6)$. $\square$

**Exact zero-float witness (`verify.py`).** At $\epsilon = 1/2$, $p_{\mathrm{mid}} = 1/4$ gives $e^{10 \Phi_{1/2}(1/4)} = 3^5$, whereas $p = 3/10 \in (1/4, 1/2)$ gives $e^{10 \Phi_{1/2}(3/10)} = (8/3)^8 (2/7)^2 = 2^{26}/(3^8 \cdot 7^2)$. Clearing denominators reduces $\Phi_{1/2}(3/10) < \Phi_{1/2}(1/4)$ to the exact integer inequality $2^{26} = 67{,}108{,}864 < 78{,}121{,}827 = 3^{13} \cdot 7^2$.

---

## 2. Step 1: Inner-Tapered Fejér Polynomial $f$ and Multilinear Auxiliary-Trial Test $W_b(x)$

### 2.1 Strict Forward Parameter Ordering (No Moving $K$, No Circular Slacks)

Fix $\epsilon \in (0, 1)$ and any target exponent $\lambda > I(\epsilon)$. All auxiliary parameters are fixed **once and for all in the following acyclic $N$-independent order**:

1. **Anchored interval $J$:** Choose $p \in (0, 1 - \epsilon)$ (for instance $p = p_*(\epsilon)$, or a rational near $p_*(\epsilon)$) with $\Phi_\epsilon(p) < \lambda$, and put $\Delta := \lambda - \Phi_\epsilon(p) > 0$ and $J := [0, p) \subset [0, 1)$.
2. **Threshold $\tau$ and inner taper margin $\delta$:** By continuity of $D_{\mathrm{KL}}(u \,\|\, v)$ on $(0, 1)^2$ at $(p + \epsilon, p)$, choose $\tau \in (p + \epsilon, 1)$ and then $\delta \in (0, p/3)$ so that $\tilde{p} := p - \frac{3}{2}\delta \in (p/2, p)$ satisfies
   ```math
   \lambda_0 := D_{\mathrm{KL}}(\tau \,\|\, \tilde{p}) \le \Phi_\epsilon(p) + \frac{\Delta}{3} = \lambda - \frac{2}{3}\Delta,
   \qquad
   \sigma := \frac{\tau - (p + \epsilon)}{2} > 0,
   \qquad
   \lambda' := \lambda - \frac{\Delta}{3} \in (\lambda_0, \lambda).
   ```
3. **Leakage cap $\eta$:** With $\sigma$ and $\lambda$ fixed, set
   ```math
   \eta := \min\left(\frac{\sigma}{2},\, \sigma \exp\left(-\frac{2\lambda + 1}{\sigma}\right)\right) \in (0, \sigma),
   ```
   so that $(1 - \sigma)\log\frac{1 - \sigma}{1 - \eta} > (1 - \sigma)\log(1 - \sigma) \ge -e^{-1}$ yields $D_{\mathrm{KL}}(\sigma \,\|\, \eta) \ge 2\lambda + 1 - e^{-1} > 2\lambda$.
4. **Fixed trigonometric degree $K$:** Set $K := \left\lceil \frac{1}{\delta \eta} \right\rceil \in \mathbb{N}_{\ge 1}$.

### 2.2 Inner Taper + Fejér Convolution and Endpoint Audit on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$

Why an **inner** taper is mandatory on $J = [0, p)$: on $[0, 1)$, the complement of $J = [0, p)$ is $[p, 1)$, whose closure in $\mathbb{R}/\mathbb{Z}$ is $[p, 1] / (0 \sim 1)$, containing **both** $p$ and $0 \equiv 1$. Any continuous $1$-periodic function $f$ therefore satisfies $\sup_{t \in [0, 1) \setminus [0, p)} f(t) = \max_{t \in [p, 1]} f(t) \ge \max(f(p), f(0))$. Convolving the raw indicator $\mathbf{1}_{[0, p)}$ directly with the Fejér kernel $F_K$ fails catastrophically: $(\mathbf{1}_{[0, p)} * F_K)(p) = \frac{1}{2} - O(K^{-1})$ and $(\mathbf{1}_{[0, p)} * F_K)(0) = \frac{1}{2} - O(K^{-1})$ (literally equal to $\frac{1}{2}$ for all $K \ge 1$ when $p = \frac{1}{2}$), leaving order-$1$ endpoint leakage outside $J$.

**Lemma 2.1 (Degree-$K$ polynomial $f$ with exact mean preservation and uniform leakage $< \eta$).** *Define the $1$-periodic piecewise-linear inner trapezoid $g : \mathbb{R} \to [0, 1]$ on $[0, 1]$ by*

```math
g(t) := \begin{cases}
0, & t \in [0, \delta/2] \cup [p - \delta/2, 1], \\
\frac{2}{\delta}(t - \delta/2), & t \in [\delta/2, \delta], \\
1, & t \in [\delta, p - \delta], \\
\frac{2}{\delta}(p - \delta/2 - t), & t \in [p - \delta, p - \delta/2],
\end{cases}
```

*and convolve $g$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with the degree-$K$ Fejér kernel ($e(z) := e^{2\pi i z}$):*

```math
F_K(u) := \sum_{h = -K}^K \left(1 - \frac{|h|}{K + 1}\right) e(h u)
= \frac{1}{K + 1} \left(\frac{\sin(\pi(K + 1)u)}{\sin(\pi u)}\right)^2 \ge 0,
\qquad
f(t) := (g * F_K)(t) = \int_{-1/2}^{1/2} g(t - u) F_K(u)\,du.
```

*Then:*
1. *$f(t) = \sum_{h = -K}^K \hat{f}(h) e(h t)$ is a real trigonometric polynomial of degree at most $K$ with $0 \le f(t) \le 1$ for all $t \in \mathbb{R}$.*
2. *Its mean equals $\int_0^1 f(t)\,dt = \int_0^1 g(t)\,dt = (p - 2\delta) + \frac{\delta}{2} = p - \frac{3}{2}\delta = \tilde{p}$ **identically for every $K \ge 1$** (so choosing $K$ in step 4 above does not perturb $\tilde{p}$).*
3. *For every $t \in ([0, 1) \setminus J) \cup \{0\} = \{0\} \cup [p, 1)$,*

```math
0 \le f(t) < \frac{1}{(K + 1)\delta} < \frac{1}{K \delta} \le \eta.
```

*Proof.* (1) and (2) follow immediately from $0 \le g \le 1$, $F_K \ge 0$, $\hat{F}_K(0) = \int_{-1/2}^{1/2} F_K(u)\,du = 1$, and $\hat{f}(h) = \hat{g}(h)\hat{F}_K(h)$ with $\hat{f}(-h) = \overline{\hat{f}(h)}$. For (3), let $t \in [p, 1]$ (which covers $[p, 1)$ and $t = 1 \equiv 0 \pmod 1$). Whenever $|u| < \delta/2$, we have $t - u \in (p - \delta/2, 1 + \delta/2)$, so $\{t - u\} \in (p - \delta/2, 1) \cup [0, \delta/2)$, where $g$ vanishes identically. Using $\sin(\pi u) \ge 2u$ on $(0, 1/2]$ and $\sin^2(\pi(K + 1)u) \le 1$ gives $F_K(u) \le \frac{1}{4(K + 1)u^2}$, whence

```math
f(t) = \int_{\delta/2 \le |u| \le 1/2} g(t - u) F_K(u)\,du
\le 2 \int_{\delta/2}^{1/2} \frac{du}{4(K + 1)u^2}
= \frac{1}{2(K + 1)}\left(\frac{2}{\delta} - 2\right)
< \frac{1}{(K + 1)\delta} \le \eta. \qquad \square
```

### 2.3 Multilinear Auxiliary-Trial Polynomial $W_b(x)$ and Passing-Base Decay

Omit the shared zeroth orbit point $n = 0$ and retain indices $i \in \{1, \dots, N - 1\}$ ($N \ge 2$). Set $m_N := \lceil \tau(N - 1) \rceil$. Given $x \in [0, 1)$, let $\xi_1, \dots, \xi_{N-1}$ be conditionally independent Bernoulli random variables with $\Pr(\xi_i = 1 \mid x) = f(b^i x) = f(T_b^i x)$, and define

```math
W_b(x) := \Pr\left(\sum_{i = 1}^{N - 1} \xi_i \ge m_N \,\Big|\, x\right)
= \sum_{\substack{S \subseteq \{1, \dots, N - 1\} \\ |S| \ge m_N}} \prod_{i \in S} f(b^i x) \prod_{i \notin S} \big(1 - f(b^i x)\big).
```

**Lemma 2.2 (Multilinear tensor Fourier structure and deterministic passing-base bound).**
1. *For every $x \in [0, 1)$ and $b \ge 2$, $W_b(x) \in [0, 1]$, and writing $1 - f(t) = \sum_{h = -K}^K \widetilde{f}(h) e(h t)$ ($\widetilde{f}(0) = 1 - \tilde{p}$, $\widetilde{f}(h) = -\hat{f}(h)$ for $h \ne 0$), $W_b$ expands as a finite tensor trigonometric polynomial with coordinate frequencies $|h_i| \le K$:*

```math
W_b(x) = \sum_{h \in \{-K, \dots, K\}^{N - 1}} \alpha_h \, e\left(x \sum_{i = 1}^{N - 1} h_i b^i\right),
\qquad
\alpha_h := \sum_{\substack{S \subseteq \{1, \dots, N - 1\} \\ |S| \ge m_N}} \prod_{i \in S} \hat{f}(h_i) \prod_{i \notin S} \widetilde{f}(h_i),
```

   *whose constant coefficient ($h = 0$) is $\alpha_0 = \Pr\big(\mathrm{Bin}(N - 1, \tilde{p}) \ge m_N\big)$ and whose $\ell^1$ tensor norm satisfies $\|\alpha\|_{\ell^1} := \sum_h |\alpha_h| \le (4K + 2)^{N - 1} \le (6K)^N$.*
2. *For every $N \ge N_1(\sigma) := \lceil 1/\sigma \rceil + 2$, every integer $b \ge 2$, and every $x \in [0, 1)$ satisfying $D_N^*(x; b) \le \epsilon$ (and hence every $x$ satisfying $D_N(x; b) \le \epsilon$),*

```math
W_b(x) \le \exp\big(-(N - 1) D_{\mathrm{KL}}(\sigma \,\|\, \eta)\big) \le e^{2\lambda} e^{-2\lambda N}.
```

*Proof.*
(1) $W_b(x)$ is the probability of an event under $\bigotimes_{i=1}^{N-1} \mathrm{Ber}(f(b^i x))$, so $0 \le W_b(x) \le 1$. Crucially, the threshold polynomial $P_N(y_1, \dots, y_{N-1}) = \sum_{|S| \ge m_N} \prod_{i \in S} y_i \prod_{i \notin S}(1 - y_i)$ is **multilinear** (degree $\le 1$ in each $y_i$ separately), so expanding each linear factor $f(b^i x)$ or $1 - f(b^i x)$ keeps every coordinate frequency in $\{-K, \dots, K\}$. At $h = 0$, $\hat{f}(0) = \tilde{p}$ and $\widetilde{f}(0) = 1 - \tilde{p}$ yield $\alpha_0 = \sum_{m = m_N}^{N - 1} \binom{N - 1}{m}\tilde{p}^m(1 - \tilde{p})^{N - 1 - m}$. Since $0 \le f \le 1$, $|\hat{f}(h)| \le 1$ and $|\widetilde{f}(h)| \le 1$ for all $|h| \le K$, so $\sum_{|h| \le K} |\hat{f}(h)| \le 2K + 1$, $\sum_{|h| \le K} |\widetilde{f}(h)| \le 2K + 1$, and summing over the $\le 2^{N-1}$ subsets $S$ gives $\|\alpha\|_{\ell^1} \le 2^{N-1}(2K + 1)^{N-1} = (4K + 2)^{N-1} \le (6K)^N$.

(2) Suppose $D_N^*(x; b) \le \epsilon$ and $N \ge \lceil 1/\sigma \rceil + 2$ (so $\frac{1}{N - 1} \le \sigma$). Testing $J = [0, p)$ in $D_N^*(x; b)$ and dropping $n = 0$ gives

```math
M_J(x; b) := \#\{1 \le i \le N - 1 : T_b^i x \in J\}
\le \#\{0 \le n \le N - 1 : T_b^n x \in J\}
\le N(p + \epsilon) = (N - 1)(p + \epsilon) + (p + \epsilon)
< (N - 1)(p + \epsilon + \sigma) = (N - 1)(\tau - \sigma).
```

Whenever $\sum_{i=1}^{N-1} \xi_i \ge m_N \ge \tau(N - 1)$, at most $M_J(x; b)$ successes can occur on $\{i : T_b^i x \in J\}$, so at least $m_N - M_J(x; b) \ge \sigma(N - 1)$ successes must come from the leakage set $\mathcal{L}(x; b) := \{1 \le i \le N - 1 : T_b^i x \notin J\}$. For every $i \in \mathcal{L}(x; b)$, Lemma 2.1(3) gives $f(T_b^i x) \le \eta$. Coupling each $\xi_i$ ($i \in \mathcal{L}(x; b)$) below an independent $\mathrm{Ber}(\eta)$ variable and padding to $N - 1$ trials yields $W_b(x) \le \Pr(\mathrm{Bin}(N - 1, \eta) \ge \sigma(N - 1))$. Applying Markov's inequality to $e^{t S}$ at $t = \log\frac{\sigma(1 - \eta)}{\eta(1 - \sigma)} > 0$ gives

```math
\Pr\big(\mathrm{Bin}(N - 1, \eta) \ge \sigma(N - 1)\big)
\le e^{-t \sigma(N - 1)}\big(1 - \eta + \eta e^t\big)^{N - 1}
= \exp\big(-(N - 1) D_{\mathrm{KL}}(\sigma \,\|\, \eta)\big)
\le e^{2\lambda} e^{-2\lambda N}. \qquad \square
```

> [!WARNING]
> **Why omitting $n = 0$ is structurally indispensable (not merely convenient).** If $n = 0$ is included in $\widetilde{W}_b(x) = \Pr(\xi_0 + \sum_{i=1}^{N-1}\xi_i \ge m_N \mid x)$, then $b^0 = c^0 = 1$ creates the universal cancellation $h_0 b^0 + k_0 c^0 = 0$ ($h_0 = -k_0 \ne 0$) for **every** pair of bases $(b, c) \in [H, 2H)^2$. Conditionally on $x$, $\widetilde{W}_b(x) = W_b(x) + f(x)\Pr(\sum_{i=1}^{N-1}\xi_i = m_N - 1 \mid x)$, so for every non-resonant pair $(b, c)$ with $b, c \ge K + 1$,
> $$\mathrm{Cov}(\widetilde{W}_b, \widetilde{W}_c) = \mathrm{Var}(f) \cdot \big[\Pr\big(\mathrm{Bin}(N - 1, \tilde{p}) = m_N - 1\big)\big]^2.$$
> In the large-deviation upper tail $\tau > \tilde{p}$, the boundary probability $\Pr(\mathrm{Bin}(N - 1, \tilde{p}) = m_N - 1)$ is a strictly positive constant multiple $\sim \frac{\tau - \tilde{p}}{\tau(1 - \tilde{p})}\mathbb{E}[\widetilde{W}_b]$ of the entire tail, keeping $\mathrm{Var}(\sum_{b=H}^{2H-1}\widetilde{W}_b) / (\sum_{b=H}^{2H-1}\mathbb{E}[\widetilde{W}_b])^2$ bounded strictly away from $0$ as $N \to \infty$! [`verify.py`](verify.py) certifies this exact covariance jump algebraically.

### 2.4 Coordinate Independence in the Tensor Expansion and Exact Binomial Tail

**Lemma 2.3 (Exact thresholds $b \ge K + 1$ vs. $b \ge 2K + 1$, and why multilinearity is essential).** *Let $K \ge 1$ and $N \ge 2$.*
1. **Zero-relation uniqueness ($b \ge K + 1$):** *If $b \ge K + 1$ and $h \in \{-K, \dots, K\}^{N-1}$ satisfies $\sum_{i=1}^{N-1} h_i b^i = 0$, then $h = (0, \dots, 0)$. Consequently, under Lebesgue measure on $[0, 1)$, $\mathbb{E}[W_b] = \alpha_0 = \Pr(\mathrm{Bin}(N - 1, \tilde{p}) \ge m_N)$ holds **exactly** for every $b \ge K + 1$ (whereas for $2 \le b \le K$, nontrivial relations such as $b \cdot b^1 - 1 \cdot b^2 = 0$ break $\mathbb{E}[W_b] = \alpha_0$).*
2. **Balanced-digit injectivity ($b \ge 2K + 1$, in particular $b > 2K + 1$):** *The frequency map $\{-K, \dots, K\}^{N-1} \ni h \mapsto \sum_{i=1}^{N-1} h_i b^i \in \mathbb{Z}$ is injective if and only if $b \ge 2K + 1$. Thus for $b \ge 2K + 1$ (and a fortiori $b > 2K + 1$), the characters $\{e(x\sum_{i=1}^{N-1} h_i b^i)\}_{h \in \{-K,\dots,K\}^{N-1}}$ are pairwise orthonormal in $L^2([0, 1))$, so $\mathbb{E}[W_b^2] = \sum_h |\alpha_h|^2$ (whereas for $K + 1 \le b \le 2K$, distinct frequency vectors collide, e.g. $(K, -1)$ and $(-K, 0)$ at $b = 2K$).*
3. **Non-independence in full distribution:** *The random variables $f(bx), f(b^2 x)$ are **never** independent in distribution when $f$ is nonconstant (their higher moments $\mathbb{E}[f(bx)^b f(b^2 x)]$ collide via $b \cdot (bx) - (b^2 x) = 0$ even for $K = 1$). Independence holds specifically on the degree-$\le K$ multilinear tensor algebra generated by $\{f(b^i x), 1 - f(b^i x)\}_{i=1}^{N-1}$, which is why the auxiliary-trial representation of $W_b(x)$ is essential.*

*Proof.* (1) Suppose $h \ne 0$ and let $i_0 = \min\{1 \le i \le N - 1 : h_i \ne 0\}$. Dividing $\sum_{i=i_0}^{N-1} h_i b^i = 0$ by $b^{i_0}$ yields $h_{i_0} = -b\sum_{i > i_0} h_i b^{i - i_0 - 1}$, forcing $b \mid h_{i_0}$, impossible since $1 \le |h_{i_0}| \le K < b$. Integrating Lemma 2.2(1) using $\int_0^1 e(M x)\,dx = \mathbf{1}_{M = 0}$ kills every $h \ne 0$, leaving $\mathbb{E}[W_b] = \alpha_0$. (2) Two vectors $h \ne h'$ in $\{-K, \dots, K\}^{N-1}$ collide if and only if $d := h - h' \in \{-2K, \dots, 2K\}^{N-1} \setminus \{0\}$ satisfies $\sum_{i=1}^{N-1} d_i b^i = 0$; by (1) with $2K$ in place of $K$, this has no nonzero solution when $b \ge 2K + 1$, whereas for $2 \le b \le 2K$ (and $N \ge 3$) choosing $h_1 = \lceil b/2 \rceil \le K$, $h'_1 = -\lfloor b/2 \rfloor \ge -K$ (so $h_1 - h'_1 = b$) and $h_2 = -1, h'_2 = 0$ yields $(h_1 - h'_1)b + (h_2 - h'_2)b^2 = 0$. (3) If $h_* = \max\{h \ge 1 : \hat{f}(h) \ne 0\}$, expanding $f(bx)^b$ produces the top harmonic $\hat{f}(h_*)^b e(b h_* \cdot b x)$, which pairs against $\overline{\hat{f}(h_*)} e(-h_* b^2 x)$ in $f(b^2 x)$. $\square$

**Lemma 2.4 (Exact Sanov and Robbins–Stirling binomial lower bounds).** *Put $n = N - 1$ and $m_N = \lceil \tau n \rceil$. For all $N \ge 1 + \lceil \frac{2}{1 - \tau} \rceil$, writing $\tau_n := m_N / n \in [\tau, \frac{1 + \tau}{2})$ and $C_{\tau, \tilde{p}} := \log\frac{(1 + \tau)(1 - \tilde{p})}{(1 - \tau)\tilde{p}} > 0$, one has for every $b \ge K + 1$:*

```math
\mu_N := \mathbb{E}[W_b] = \Pr\big(\mathrm{Bin}(N - 1, \tilde{p}) \ge m_N\big)
\ge \frac{e^{-C_{\tau, \tilde{p}}}}{N} e^{-\lambda_0 N}
\quad
\left(\text{and sharper: } \mu_N \ge \frac{e^{-C_{\tau, \tilde{p}} - 1/6}}{\sqrt{2\pi N}} e^{-\lambda_0 N}\right).
```

*In particular, since $\lambda' = \lambda - \frac{\Delta}{3} > \lambda_0$, there exists $N_2$ such that $\mu_N \ge e^{-\lambda' N}$ for all $N \ge N_2$.*

*Proof.* Retaining only the $m = m_N$ summand gives $\mu_N \ge \binom{n}{m_N}\tilde{p}^{m_N}(1 - \tilde{p})^{n - m_N}$. Set $q = \tau_n = m_N / n \in (0, 1)$. In the binomial expansion $1 = \sum_{k=0}^n \binom{n}{k} q^k (1 - q)^{n - k}$, the consecutive term ratio $\frac{n - k}{k + 1}\cdot\frac{m_N}{n - m_N}$ exceeds $1$ for $k < m_N$ and is less than $1$ for $k \ge m_N$, so $k = m_N$ is the unique largest of the $n + 1$ terms; hence $\binom{n}{m_N} q^{m_N}(1 - q)^{n - m_N} \ge \frac{1}{n + 1} = \frac{1}{N}$ (and Robbins's factorial bracket $\sqrt{2\pi k}(k/e)^k e^{1/(12k+1)} \le k! \le \sqrt{2\pi k}(k/e)^k e^{1/(12k)}$ gives $\binom{n}{m_N} q^{m_N}(1 - q)^{n - m_N} \ge \frac{e^{-1/6}}{\sqrt{2\pi n q(1-q)}} \ge \frac{\sqrt{2} e^{-1/6}}{\sqrt{\pi N}}$). Multiplying by $(\tilde{p}/q)^{m_N}((1-\tilde{p})/(1-q))^{n-m_N} = \exp(-n D_{\mathrm{KL}}(\tau_n \,\|\, \tilde{p}))$ and applying the Mean Value Theorem to $u \mapsto D_{\mathrm{KL}}(u \,\|\, \tilde{p})$ on $[\tau, \tau_n] \subset [\tau, \frac{1+\tau}{2}]$ (where $\partial_u D_{\mathrm{KL}}(u \,\|\, \tilde{p}) = \log\frac{u(1-\tilde{p})}{(1-u)\tilde{p}} \le C_{\tau, \tilde{p}}$ and $\tau_n - \tau < \frac{1}{n}$) yields $n D_{\mathrm{KL}}(\tau_n \,\|\, \tilde{p}) \le n \lambda_0 + C_{\tau, \tilde{p}} < N \lambda_0 + C_{\tau, \tilde{p}}$. $\square$

---

## 3. Step 2: Leading-Power Resonance Pair Counting ($O_K(N^2)$ per Base)

Let $H \ge 2K + 2$ be an integer and $\mathcal{B} := [H, 2H) \cap \mathbb{Z}$. For $(b, c) \in \mathcal{B}^2$, expanding $W_b(x) W_c(x)$ via Lemma 2.2(1) gives

```math
\mathbb{E}[W_b W_c] = \sum_{h, k \in \{-K, \dots, K\}^{N - 1}} \alpha_h \alpha_k \, \mathbf{1}\!\left\{\sum_{i = 1}^{N - 1} h_i b^i + \sum_{j = 1}^{N - 1} k_j c^j = 0\right\}.
```

Call $(b, c) \in \mathcal{B}^2$ **resonant** (and write $c \in \mathcal{R}_H(b)$) if there exists $(h, k) \in (\{-K, \dots, K\}^{N-1})^2 \setminus \{(0, 0)\}$ such that

```math
\sum_{i = 1}^{N - 1} h_i b^i + \sum_{j = 1}^{N - 1} k_j c^j = 0.
```

Whenever $c \notin \mathcal{R}_H(b)$, only $(h, k) = (0, 0)$ survives, so $\mathbb{E}[W_b W_c] = \alpha_0^2 = \mathbb{E}[W_b]\mathbb{E}[W_c]$ and $\mathrm{Cov}(W_b, W_c) = 0$ **identically**.

**Theorem 3.1 (Complete leading-power reduction and uniform $O_K(N^2)$ partner bound).** *Let $K \ge 1$, $N \ge 2$, and $H \ge 2K + 2$, and fix $b \in [H, 2H) \cap \mathbb{Z}$.*
1. **Zero rows excluded:** *No solution $(h, k) \ne (0, 0)$ can have $h = 0$ or $k = 0$.*
2. **Opposite leading signs and leading-power inequality (including $i = 1$ or $j = 1$):** *For any nontrivial solution $(h, k)$, let $i := \max\{1 \le r \le N - 1 : h_r \ne 0\}$ and $j := \max\{1 \le s \le N - 1 : k_s \ne 0\}$. Then $h_i k_j < 0$, and setting $u := |h_i| \in \{1, \dots, K\}$ and $v := |k_j| \in \{1, \dots, K\}$, dividing out $d := \gcd(u, v)$ to form the primitive pair $(u_0, v_0) = (u/d, v/d)$ satisfies*

```math
|u_0 b^i - v_0 c^j| \le \frac{1}{d}|u b^i - v c^j|
\le \frac{K}{d}\left(\frac{b^i - b}{b - 1} + \frac{c^j - c}{c - 1}\right)
< \frac{K}{d(H - 1)}(b^i + c^j)
\le \frac{2K}{H}(b^i + c^j).
```

3. **Power-coincidence audit inside $[H, 2H)$:** *Pure power coincidences $b^i = c^j$ with $b \ne c$ **never** occur in $[H, 2H)$ (if $b^i = c^j$ with $i > j$, writing $i_0 = i/\gcd(i,j) > j_0 = j/\gcd(i,j)$ forces $b = g^{j_0}, c = g^{i_0}$ with integer $g \ge 2$, so $c/b = g^{i_0 - j_0} \ge 2$, contradicting $H \le b < c < 2H$). By contrast, diagonal pairs $c = b$ ($i = j, u_0 = v_0 = 1$), weighted coincidences $u_0 b^i = v_0 c^j$ with $b \ne c$ (e.g. $3b = 2c$ at $i = j = 1$, or $18^3 = 8 \cdot 27^2$ at $i = 3, j = 2$), Pell-type same-degree cancellations ($-2\cdot 6^2 + 8^2 + 8 = 0$), and asymmetric-degree non-coincidence cancellations ($10^3 - 10 - 3\cdot 18^2 - 18 = 0$) all occur and are captured uniformly by (2).*
4. **Uniform $O_K(N^2)$ partner count (and $O_{K, \lambda}(N)$ exponential-scale refinement):** *For every $H \ge 2K + 2$, $N \ge 2$, and $b \in [H, 2H) \cap \mathbb{Z}$,*

```math
|\mathcal{R}_H(b)|
\le K^2(N - 1)^2 + 30 K^2(1 + \log K)(N - 1)\big(1 + \log(N - 1)\big)
\le C_K^* N^2,
\qquad
C_K^* := K^2(31 + 30 \log K).
```

   *Moreover, when $H \ge e^{\lambda N}$, for each fixed $i \in \{1, \dots, N - 1\}$ the exponent $j$ is confined to an interval of length at most $1 + \frac{2\log 2}{\lambda} + \frac{2(\log K + 1)}{\lambda N}$, tightening $|\mathcal{R}_H(b)|$ further to $O_{K, \lambda}(N)$.*

*Proof.*
(1) If $h = 0$ and $k \ne 0$, then $\sum_{j=1}^{N-1} k_j c^j = 0$ with $c \ge H \ge 2K + 2 > K + 1$, which contradicts Lemma 2.3(1); symmetrically $k = 0, h \ne 0$ is impossible.

(2) Separate the top nonzero powers $i, j \in \{1, \dots, N - 1\}$:

```math
h_i b^i + k_j c^j = -\sum_{r = 1}^{i - 1} h_r b^r - \sum_{s = 1}^{j - 1} k_s c^s.
```

Look carefully at $i = 1$ and $j = 1$: when $i = 1$, the sum $\sum_{r=1}^0 h_r b^r$ is **empty** ($= 0$), which equals $K \frac{b^1 - b}{b - 1} = 0$; when $i \ge 2$, $|\sum_{r=1}^{i-1} h_r b^r| \le K \sum_{r=1}^{i-1} b^r = K \frac{b^i - b}{b - 1}$. Note also the comparison between $b^{i-1}$ and $b^i / H$ for $b \in [H, 2H)$: at $i = 1$ the tail is literally $0$ (whereas $b^{1-1} = 1 \in (b^1/(2H), b^1/H]$), and for all $i \ge 1$, since $b \ge H \ge 2K + 2 \ge 4$, we have $\frac{b^i - b}{b - 1} < \frac{b^i}{b - 1} \le \frac{b^i}{H - 1} \le \frac{2 b^i}{H}$. Thus

```math
|h_i b^i + k_j c^j| \le K\left(\frac{b^i - b}{b - 1} + \frac{c^j - c}{c - 1}\right) < \frac{K}{H - 1}(b^i + c^j).
```

If $h_i$ and $k_j$ had the same sign, then $|h_i b^i + k_j c^j| = |h_i| b^i + |k_j| c^j \ge b^i + c^j$, contradicting $\frac{K}{H - 1} \le \frac{K}{2K + 1} < \frac{1}{2} < 1$. Hence $h_i k_j < 0$ and $|h_i b^i + k_j c^j| = |u b^i - v c^j| = d |u_0 b^i - v_0 c^j|$.

(3) Already proved in the statement; all four resonant archetypes are verified exhaustively in [`verify.py`](verify.py).

(4) Fix $b \in [H, 2H) \cap \mathbb{Z}$, $i, j \in \{1, \dots, N - 1\}$, and a coprime pair $(u, v) \in \{1, \dots, K\}^2$ with $\gcd(u, v) = 1$ (since every non-primitive pair $(d u_0, d v_0)$ imposes a strictly stronger inequality than $(u_0, v_0)$). Put $w := \min(u, v) \in \{1, \dots, K\}$ and $\theta := \frac{K}{w(H - 1)} \le \frac{K}{2K + 1} < \frac{1}{2}$. Because $b^i \le \frac{u b^i}{w}$ and $c^j \le \frac{v c^j}{w}$, part (2) gives

```math
|u b^i - v c^j| \le \theta(u b^i + v c^j)
\implies
\frac{1 - \theta}{1 + \theta} \le \frac{v c^j}{u b^i} \le \frac{1 + \theta}{1 - \theta}.
```

Taking natural logarithms, dividing by $j \ge 1$, and using $\log\frac{1 + \theta}{1 - \theta} = 2\sum_{m=0}^\infty \frac{\theta^{2m+1}}{2m+1} \le 2\theta \sum_{m=0}^\infty 4^{-m} = \frac{8}{3}\theta$ (valid for $0 < \theta < 1/2$) confines $\log c$ to an interval of total length at most $\frac{16 \theta}{3 j} = \frac{16 K}{3 j w (H - 1)}$:

```math
\left| \log c - \frac{1}{j}\log\frac{u b^i}{v} \right| \le \frac{8 K}{3 j w (H - 1)}.
```

For any two integers $H \le c_1 \le c_2 < 2H$, the Mean Value Theorem on $\log t$ gives $\log c_2 - \log c_1 \ge \frac{c_2 - c_1}{2H}$. Therefore, if $M$ integers $c \in [H, 2H)$ satisfy this bound, their extreme elements satisfy $\frac{M - 1}{2H} \le \frac{16 K}{3 j w (H - 1)}$, so using $\frac{H}{H - 1} \le \frac{4}{3}$ (as $H \ge 4$) yields

```math
M \le 1 + \left\lfloor \frac{32 K H}{3 j w (H - 1)} \right\rfloor \le 1 + \left\lfloor \frac{128 K}{9 j w} \right\rfloor.
```

Now sum over $i, j \in \{1, \dots, N - 1\}$ and coprime $(u, v) \in \{1, \dots, K\}^2$. Using $\sum_{w=1}^K \#\{(u, v) \in \{1,\dots,K\}^2 : \min(u, v) = w\} \cdot \frac{1}{w} \le 2 K \sum_{w=1}^K \frac{1}{w} \le 2K(1 + \log K)$, $\sum_{j=1}^{N-1} \frac{1}{j} \le 1 + \log(N - 1)$, and $\frac{128}{9} \cdot 2 < 30$ gives

```math
|\mathcal{R}_H(b)| \le K^2(N - 1)^2 + 30 K^2(1 + \log K)(N - 1)\big(1 + \log(N - 1)\big).
```

For every $m = N - 1 \ge 1$, $1 + \log m \le m$, so $m(1 + \log m) \le m^2 < N^2$, yielding $|\mathcal{R}_H(b)| \le K^2(31 + 30\log K) N^2$. Finally, if $H \ge e^{\lambda N}$, then $\log H \ge \lambda N$ and $|j \log c - i \log b| \le \log K + \frac{8}{3}$ with $\log b, \log c \in [\log H, \log H + \log 2)$ restricts $j$ to $[i\frac{\log H}{\log H + \log 2} - \frac{\log K + 3}{\lambda N},\, i\frac{\log H + \log 2}{\log H} + \frac{\log K + 3}{\lambda N}]$, an interval of width $\le \frac{2\log 2}{\lambda} + \frac{2(\log K + 3)}{\lambda N}$ containing $O_\lambda(1)$ integers per $i$. $\square$

---

## 4. Step 3: Second-Moment Bound, Borel–Cantelli, Rational Squeezing, and Star vs. Extreme Rate Equality

**Theorem 4.1 (Sharp almost-everywhere exponential upper bound for all real tolerances and all four ranges).** *There exists a single Borel measurable set $\Omega_{\mathrm{all}} \subseteq [0, 1)$ with $\mathrm{Leb}(\Omega_{\mathrm{all}}) = 1$ such that for **every** $x \in \Omega_{\mathrm{all}}$ and **every real** $\epsilon \in (0, 1)$,*

```math
\limsup_{N \to \infty} \frac{\log B_x^*(N, \epsilon)}{N}
\le \limsup_{N \to \infty} \frac{\log B_x(N, \epsilon)}{N}
\le \limsup_{N \to \infty} \frac{\log B_x^{\mathrm{star}}(N, \epsilon)}{N}
\le I(\epsilon),
```

*and likewise $\limsup_{N \to \infty} N^{-1}\log B_x^{\mathrm{star},*}(N, \epsilon) \le I(\epsilon)$.*

*Proof.*
**Step 3a (Fixed $\epsilon \in (0, 1)$ and $\lambda > I(\epsilon)$).** Fix parameters $p, \tau, \delta, \tilde{p}, \sigma, \eta, K$ as in §2.1. Choose $N_0 \ge \max(N_1(\sigma), N_2, 3)$ so large that for every $N \ge N_0$:
- $H_N := \lceil e^{\lambda N} \rceil \ge 2K + 2$;
- $\mu_N = \Pr(\mathrm{Bin}(N - 1, \tilde{p}) \ge m_N) \ge e^{-\lambda' N}$ (Lemma 2.4);
- $e^{2\lambda} e^{-2\lambda N} \le \frac{1}{2} e^{-\lambda' N} \le \frac{1}{2}\mu_N$ (since $2\lambda - \lambda' > \lambda > 0$).

For $N \ge N_0$, put $\mathcal{B}_N := [H_N, 2H_N) \cap \mathbb{Z}$ ($|\mathcal{B}_N| = H_N$) and $S_N(x) := \sum_{b \in \mathcal{B}_N} W_b(x)$. Because every $b \in \mathcal{B}_N$ satisfies $b \ge H_N > 2K + 1 > K$, Lemma 2.3(1) gives $\mathbb{E}[W_b] = \mu_N$ for each $b \in \mathcal{B}_N$, hence $\mathbb{E}[S_N] = H_N \mu_N$.

In the variance expansion $\mathrm{Var}(S_N) = \sum_{b \in \mathcal{B}_N} \sum_{c \in \mathcal{B}_N} \mathrm{Cov}(W_b, W_c)$:
- Every non-resonant pair $c \notin \mathcal{R}_{H_N}(b)$ has $\mathrm{Cov}(W_b, W_c) = 0$ identically.
- Every resonant pair $c \in \mathcal{R}_{H_N}(b)$ satisfies $0 \le W_b(x) W_c(x) \le W_b(x)$ pointwise on $[0, 1)$ because $0 \le W_c(x) \le 1$; therefore

```math
\mathrm{Cov}(W_b, W_c) = \mathbb{E}[W_b W_c] - \mu_N^2 \le \mathbb{E}[W_b W_c] \le \mathbb{E}[W_b] = \mu_N.
```

*(Using the naive bound $W_b W_c \le 1$ instead of $W_b W_c \le W_b$ would lose a full factor of $\mu_N$ and degrade the threshold from $I(\epsilon)$ to $2 I(\epsilon)$.)* Summing over $b \in \mathcal{B}_N$ and $c \in \mathcal{R}_{H_N}(b)$ via Theorem 3.1(4) gives $\mathrm{Var}(S_N) \le H_N \cdot C_K^* N^2 \cdot \mu_N$, and therefore the normalized variance satisfies

```math
\frac{\mathrm{Var}(S_N)}{\big(\mathbb{E}[S_N]\big)^2}
\le \frac{C_K^* N^2 H_N \mu_N}{(H_N \mu_N)^2}
= \frac{C_K^* N^2}{H_N \mu_N}.
```

**Step 3b (Chebyshev, Borel–Cantelli, and factor-$2$ absorption).** Consider the Borel set $E_N(\epsilon, \lambda) := \{x \in [0, 1) : D_N^*(x; b) \le \epsilon \text{ for all } b \in \mathcal{B}_N\}$. For every $x \in E_N(\epsilon, \lambda)$ and $N \ge N_0$, Lemma 2.2(2) yields $W_b(x) \le e^{2\lambda} e^{-2\lambda N} \le \frac{1}{2}\mu_N$ for every $b \in \mathcal{B}_N$, so $S_N(x) \le \frac{1}{2} H_N \mu_N = \frac{1}{2}\mathbb{E}[S_N]$, i.e., $|S_N(x) - \mathbb{E}[S_N]| \ge \frac{1}{2}\mathbb{E}[S_N]$. By Chebyshev's inequality and $H_N \mu_N \ge e^{\lambda N} e^{-\lambda' N} = e^{(\Delta/3) N}$,

```math
\mathrm{Leb}\big(E_N(\epsilon, \lambda)\big)
\le \frac{4\,\mathrm{Var}(S_N)}{\big(\mathbb{E}[S_N]\big)^2}
\le \frac{4 C_K^* N^2}{H_N \mu_N}
\le 4 C_K^* N^2 e^{-(\Delta / 3) N}.
```

Because $\Delta > 0$, $\sum_{N = N_0}^\infty \mathrm{Leb}(E_N(\epsilon, \lambda)) < \infty$. By the first Borel–Cantelli lemma, the Borel set $\Omega(\epsilon, \lambda) := \bigcup_{M = N_0}^\infty \bigcap_{N = M}^\infty ([0, 1) \setminus E_N(\epsilon, \lambda))$ has $\mathrm{Leb}(\Omega(\epsilon, \lambda)) = 1$. For every $x \in \Omega(\epsilon, \lambda)$, there exists $N_*(x) \ge N_0$ such that **at every cutoff $N \ge N_*(x)$** there is an integer base $b_N(x) \in [H_N, 2H_N) \cap \mathbb{Z}$ (note $b_N(x) \ge H_N \ge 2$) with $D_N^*(x; b_N(x)) > \epsilon$. By Lemma 0.1(1),

```math
B_x^{\mathrm{star}}(N, \epsilon) \le b_N(x) - 1 < 2 H_N = 2\lceil e^{\lambda N} \rceil \le 4 e^{\lambda N}
\implies
\frac{\log B_x^{\mathrm{star}}(N, \epsilon)}{N} \le \lambda + \frac{\log 4}{N} \quad (\forall N \ge N_*(x)),
```

so the factor $2$ of the dyadic shell $[H_N, 2H_N)$ becomes a vanishing $O(1/N)$ additive term and $\limsup_{N \to \infty} N^{-1}\log B_x^{\mathrm{star}}(N, \epsilon) \le \lambda$ on $\Omega(\epsilon, \lambda)$.

**Step 3c (Simultaneous rational squeezing over all real $\epsilon \in (0, 1)$).** Define the countable intersection

```math
\Omega_{\mathrm{all}} := \bigcap_{r \in \mathbb{Q} \cap (0, 1)} \bigcap_{\substack{q \in \mathbb{Q} \\ q > I(r)}} \Omega(r, q),
\qquad
\mathrm{Leb}(\Omega_{\mathrm{all}}) = 1.
```

Let $x \in \Omega_{\mathrm{all}}$ and let $\epsilon \in (0, 1)$ be **any real number**. Because $B_x^{\mathrm{star}}(N, \cdot)$ is nondecreasing in the tolerance (Lemma 0.1(3)), we must squeeze $\epsilon$ **from above**: for every rational $r \in \mathbb{Q} \cap (\epsilon, 1)$ and every rational $q > I(r)$,

```math
\limsup_{N \to \infty} \frac{\log B_x^{\mathrm{star}}(N, \epsilon)}{N}
\le \limsup_{N \to \infty} \frac{\log B_x^{\mathrm{star}}(N, r)}{N} \le q.
```

Taking the infimum first over $q \in \mathbb{Q} \cap (I(r), \infty)$ gives $\le I(r)$, and then sending $r \in \mathbb{Q} \cap (\epsilon, 1)$ down to $\epsilon$ invokes the continuity of $I$ on $(0, 1)$ (Proposition 1.1(3)) to yield $\limsup_{N \to \infty} N^{-1}\log B_x^{\mathrm{star}}(N, \epsilon) \le I(\epsilon)$. Lemma 0.1(3) transfers the bound pointwise on $\Omega_{\mathrm{all}}$ to $B_x^{\mathrm{star},*}$, $B_x$, and $B_x^*$. $\square$

**Why star and extreme discrepancies have the exact same exponential rate $I(\epsilon)$.** Although $D_N(x; b)$ can be up to $2 D_N^*(x; b)$ pointwise (so replacing $D_N$ naively by $2 D_N^*$ would degrade $I(\epsilon)$ to $I(\epsilon/2) \approx \frac{1}{4}I(\epsilon)$), no factor of $2$ is lost probabilistically: for any unanchored interval $[u, v)$ of length $L \in (0, 1)$, positive excess $> \epsilon$ has binomial KL rate $\Phi_\epsilon(L) \ge I(\epsilon)$ while negative deficit $< -\epsilon$ (equivalently positive excess on $[0, 1) \setminus [u, v)$ of measure $1 - L$) has binomial KL rate $D_{\mathrm{KL}}(L - \epsilon \,\|\, L) = \Phi_\epsilon(1 - L) \ge I(\epsilon)$. Both rates already achieve their global minimum $I(\epsilon)$ on the zero-anchored star intervals $[0, p_*(\epsilon))$ (excess) and $[0, 1 - p_*(\epsilon))$ (deficit).

---

## 5. Step 4 (§A3 Extensions): Varying Tolerances and Polynomial-Fourier-Decay Measures

### 5.1 Varying Tolerances $\epsilon_N \downarrow 0$: Sharp Window, LIL Breakdown, and Persistent Variants

Let $(\epsilon_N)_{N \ge 1}$ be a sequence in $(0, 1/2)$ with $\epsilon_N \to 0$. By Proposition 1.1(3)–(4), $2 N \epsilon_N^2 < N I(\epsilon_N) = 2 N \epsilon_N^2 + \frac{4}{9} N \epsilon_N^4 + O(N \epsilon_N^6)$.

**Theorem 5.1 (Upper bound and exact regime for $\log B_x(N, \epsilon_N) \sim 2 N \epsilon_N^2$).** *Suppose $\epsilon_N \to 0$ and*

```math
\omega_N := \frac{N \epsilon_N^2}{\log N} \longrightarrow +\infty \quad (N \to \infty)
```

*(in particular, $\epsilon_N = (\log N)^{-a}$ for **every** $a > 0$, and $\epsilon_N = N^{-a}$ for **every** $0 < a < 1/2$).*
1. **Resonance upper bound:** *For Lebesgue-almost every $x \in [0, 1)$,*

```math
\limsup_{N \to \infty} \frac{\log B_x^{\mathrm{star}}(N, \epsilon_N)}{2 N \epsilon_N^2} \le 1
```

   *(and hence the same holds for $B_x(N, \epsilon_N)$ and the frozen-at-$N$ persistent ranges $B_x^*(N, \epsilon_N)$ and $B_x^{\mathrm{star},*}(N, \epsilon_N)$).*
2. **Matching lower-side compatibility across all bases $2 \le b \le B_N$:** *Under the same condition $\omega_N \to \infty$, both large bases $b \ge b_{\mathrm{cut}}(N)$ and small bases $2 \le b < b_{\mathrm{cut}}(N)$ have summable failure probabilities below $B_N = \lfloor \exp((1 - \kappa_N) 2 N \epsilon_N^2) \rfloor$ ($\kappa_N \to 0$), supporting the two-sided asymptotic $\log B_x(N, \epsilon_N) \sim \log B_x^{\mathrm{star}}(N, \epsilon_N) \sim \log B_x^*(N, \epsilon_N) \sim 2 N \epsilon_N^2$ for Lebesgue-a.e. $x$.*

*Proof.*
(1) Set $\kappa_N := \max\big(4\epsilon_N,\, 8 \omega_N^{-1/2}\big) \to 0$ and test $H_N := \lceil \exp((1 + \kappa_N) N I(\epsilon_N)) \rceil$ at each large $N$ where $\kappa_N \le 1/2$ and $\epsilon_N \le 1/8$. Track every parameter of §2 at cutoff $N$:
- Take $p_N := p_*(\epsilon_N) \in (3/8, 1/2)$, $\tau_N := p_N + (1 + \frac{1}{8}\kappa_N)\epsilon_N$, and $\delta_N := \frac{1}{12}\kappa_N \epsilon_N$, so $\tilde{p}_N = p_N - \frac{3}{2}\delta_N = p_N - \frac{1}{8}\kappa_N \epsilon_N \in (1/4, 1/2)$ and $\sigma_N = \frac{1}{16}\kappa_N \epsilon_N$.
- Because $\tau_N - \tilde{p}_N = (1 + \frac{1}{4}\kappa_N)\epsilon_N$ and $\kappa_N \ge 4\epsilon_N$, expanding $D_{\mathrm{KL}}$ around $(p_N + \epsilon_N, p_N)$ gives $D_{\mathrm{KL}}(\tau_N \,\|\, \tilde{p}_N) \le (1 + \frac{3}{5}\kappa_N) I(\epsilon_N)$ for all large $N$. Since $N \sigma_N = \frac{1}{16} N \kappa_N \epsilon_N \ge \frac{1}{2} \sqrt{\omega_N N \log N} \to \infty$, the $n = 0$ omission slack $\frac{1}{N - 1} \le \sigma_N$ holds. In Lemma 2.4, $\tilde{p}_N, \tau_N \in [1/4, 3/4]$ gives uniform ceiling constant $C_{\tau_N, \tilde{p}_N} \le \log 21 < 4$, so $\mu_N \ge \frac{e^{-4}}{N} \exp(-(1 + \frac{3}{5}\kappa_N) N I(\epsilon_N))$.
- Set $\eta_N := e^{-50} \sigma_N = \frac{e^{-50}}{16}\kappa_N \epsilon_N$. Since $\sigma_N < 1/4$, $D_{\mathrm{KL}}(\sigma_N \,\|\, e^{-50}\sigma_N) \ge 50\sigma_N - \sigma_N(1 - e^{-50}) > 48\sigma_N = 3 \kappa_N \epsilon_N \ge 12 \epsilon_N^2 > 4 I(\epsilon_N)$, so $(N - 1) D_{\mathrm{KL}}(\sigma_N \,\|\, \eta_N) \ge 3 N I(\epsilon_N)$ and the deterministic passing-base bound satisfies $e^{-3 N I(\epsilon_N)} \le \frac{1}{2}\mu_N$ (as $N I(\epsilon_N) = (2 + o(1))\omega_N \log N \gg \log N$).
- Then the smoothing degree grows **polynomially**:
  ```math
  K_N = \left\lceil \frac{1}{\delta_N \eta_N} \right\rceil \asymp \frac{1}{\kappa_N^2 \epsilon_N^2} \ll \omega_N \cdot \frac{N}{\omega_N \log N} = \frac{N}{\log N},
  ```
  so $H_N \ge \exp(2 \omega_N \log N) = N^{2\omega_N} > 2 K_N + 1$ holds with vast margin, and Theorem 3.1(4) bounds resonant partners per base by $|\mathcal{R}_{H_N}(b)| \le C_{K_N}^* N^2 \ll K_N^2 (\log K_N) N^2 \ll N^6$.
- Because $H_N \mu_N \ge \frac{e^{-4}}{N}\exp(\frac{2}{5}\kappa_N N I(\epsilon_N)) \ge \frac{e^{-4}}{N}\exp(\frac{4}{5}\kappa_N \omega_N \log N) \ge \frac{e^{-4}}{N} N^{\frac{32}{5}\sqrt{\omega_N}}$, Chebyshev gives $\mathrm{Leb}(E_N) \ll N^7 \cdot N^{-\frac{32}{5}\sqrt{\omega_N}} \le N^{-9}$ once $\sqrt{\omega_N} \ge 3$, which is summable in $N$. Borel–Cantelli and $I(\epsilon_N) \sim 2\epsilon_N^2$ yield (1).

(2) On the lower side, an $M_N$-grid with $M_N = \lceil 16 / (\kappa_N \epsilon_N) \rceil$ has $M_N^2 \ll N^2$ test intervals. For bases $b \ge b_{\mathrm{cut}}(N) := \lceil 16 / (\kappa_N \epsilon_N) \rceil$, leading digits $\lfloor b T_b^n x \rfloor / b$ approximate $T_b^n x$ within $1/b \le \kappa_N \epsilon_N / 16$ and are i.i.d., contributing $\le B_N M_N^2 \cdot 2\exp(-(1 - \frac{1}{2}\kappa_N) 2 N \epsilon_N^2) \ll N^2 \exp(-\kappa_N N \epsilon_N^2)$ across $b_{\mathrm{cut}}(N) \le b \le B_N$. For the $O(N)$ small bases $2 \le b < b_{\mathrm{cut}}(N)$, positive orbit autocorrelation prevents treating $T_b^n x$ as i.i.d. with variance $\le 1/4$ (for example, at $b = 2$ and $J = [0, 1/3)$, $\mathrm{Cov}(\mathbf{1}_J(x), \mathbf{1}_J(2^{2k}x)) = \mathrm{Cov}(\mathbf{1}_J(x), \mathbf{1}_J(2^{2k-1}x)) = \frac{2}{9\cdot 4^k}$, giving asymptotic variance $\sigma_{2, [0, 1/3)}^2 = \frac{2}{9} + 2\sum_{k=1}^\infty \frac{4}{9\cdot 4^k} = \frac{14}{27} > \frac{1}{4}$!), **and** naive splitting into $w_N \asymp \log(1/\epsilon_N)$ residue classes would lose a factor $1/\log(1/\epsilon_N)$ in the exponent. Instead, decomposing $[0, v) = \bigsqcup_{r=1}^{R_N} [v^{(r-1)}, v^{(r)}) \sqcup [v^{(R_N)}, v)$ along the base-$b$ expansion $v = \sum_{r \ge 1} v_r b^{-r}$ ($R_N = \lceil \log_b(16/\epsilon_N) \rceil$) produces pieces $I_r$ of measure $p_r = v_r b^{-r} < 2^{-(r-1)}$ whose indicators are $r$-dependent; allocating tolerance $\epsilon_{N, r} = \frac{\epsilon_N}{4 r^2}$ and applying Bernstein's inequality on each of the $r$ residue classes mod $r$ gives exponent $\ge \frac{(N/(2r))(\epsilon_N^2 / (16 r^4))}{2 \cdot 2^{-(r-1)} + \frac{\epsilon_N}{6 r^2}} = \frac{N \epsilon_N^2}{128 r^5 2^{-r} + \frac{16}{3} r^3 \epsilon_N} \ge \frac{N \epsilon_N^2}{2150}$ uniformly for all $1 \le r \le R_N$ and all $b \ge 2$. Summing over $2 \le b < b_{\mathrm{cut}}(N)$ adds at most $O(N^3 \log N \cdot \exp(-N\epsilon_N^2 / 2150))$, summable whenever $\omega_N \to \infty$. Summing geometric tails over $M \ge N$ at frozen $\epsilon_N$ adds only a factor $O(\epsilon_N^{-2}) \ll N$, preserving $B_x^*(N, \epsilon_N)$. $\square$

**Proposition 5.2 (Boundary regimes and frozen vs. moving persistence).**
1. **Critical polynomial transition ($\epsilon_N = c\sqrt{(\log N)/N}$, $\omega_N = c^2$):** *Here $e^{2 N \epsilon_N^2} = N^{2c^2}$ is polynomial rather than exponential in $N$; the polynomial prefactors $K_N^2 N^2 \asymp N^4 / (\log N)^2$ in Chebyshev and $M_N^2 \asymp N / \log N$ in the grid union bound shift the exponent by $O(\log N)$, so $\log B_x(N, \epsilon_N) \sim 2 N \epsilon_N^2$ breaks down at $c = O(1)$.*
2. **Fixed-base LIL collapse ($\epsilon_N \le c\sqrt{(\log\log N)/N}$ with $c < 1/\sqrt{2}$, including all $\epsilon_N = N^{-a}$ with $a \ge 1/2$):** *Under Lebesgue measure, $\mathbf{1}_{[0, 1/2)}(T_2^n x)$ ($n \ge 0$) are i.i.d. $\mathrm{Ber}(1/2)$. By Khintchine's Law of the Iterated Logarithm, $\limsup_{N \to \infty} \sqrt{2N / \log\log N}\, D_N^*(x; 2) \ge 1$ a.e., so **base $b = 2$ alone fails infinitely often** and $\liminf_{N \to \infty} B_x(N, \epsilon_N) = \liminf_{N \to \infty} B_x^{\mathrm{star}}(N, \epsilon_N) = 1$ for Lebesgue-a.e. $x$.*
3. **Frozen-at-$N$ vs. moving-tolerance persistence:** *Contrast $B_x^*(N, \epsilon_N) = \inf_{M \ge N} B_x(M, \epsilon_N)$ (tolerance frozen at $\epsilon_N$) with $\widetilde{B}_x^*(N, (\epsilon_M)_{M \ge N}) := \inf_{M \ge N} B_x(M, \epsilon_M)$ (tolerance tightened at every future $M$):*
   - *When $\omega_M \to \infty$ and $M \epsilon_M^2$ is eventually nondecreasing (e.g. $(\log M)^{-a}$ for $a > 0$, or $M^{-a}$ for $0 < a < 1/2$), both satisfy $\log B_x^*(N, \epsilon_N) \sim \log \widetilde{B}_x^*(N, (\epsilon_M)) \sim 2 N \epsilon_N^2$.*
   - *When $\omega_M \to \infty$ everywhere **without** monotonicity of $M \epsilon_M^2$, $\log B_x^*(N, \epsilon_N) \sim 2 N \epsilon_N^2$ whereas $\log \widetilde{B}_x^*(N, (\epsilon_M)) \sim 2 \inf_{M \ge N}(M \epsilon_M^2)$, which can be arbitrarily smaller.*
   - *Take $\epsilon_M = \sqrt{(\log\log M)/(4M)}$ along a sparse sequence $M_k = 2^{2^k}$ and $\epsilon_M = (\log M)^{-1}$ elsewhere: for Lebesgue-a.e. $x$, $B_x^*(N, \epsilon_N) = \exp((2 + o(1))N / (\log N)^2) \to \infty$ along $N \notin \{M_k\}$, whereas $\widetilde{B}_x^*(N, (\epsilon_M)) = 1$ identically for **every** $N \ge 1$ because $B_x(M_k, \epsilon_{M_k}) = 1$ for infinitely many $k$.*

### 5.2 Certified Polynomial Fourier-Decay Measures: Full Upper Bound and Small-Base Lower Obstruction

Let $\mu$ be **any** Borel probability measure on $[0, 1)$ (possibly singular with respect to Lebesgue measure) satisfying certified polynomial Fourier decay: for constants $C_\mu > 0$ and $\sigma > 0$,

```math
\big|\hat{\mu}(\xi)\big| := \left| \int_{[0, 1)} e(\xi x)\,d\mu(x) \right| \le C_\mu |\xi|^{-\sigma} \qquad \forall \xi \in \mathbb{Z} \setminus \{0\}.
```

We **never** transfer Lebesgue digit independence to $\mu$. Instead, we discard an initial sublinear segment of $N_0 = \lfloor \log N \rfloor = o(N)$ samples and replace exact resonance by a **near-cancellation cutoff** $\Lambda_N$.

**Theorem 5.3 (Unconditional sharp upper bound $\le I(\epsilon)$ for all polynomial-Fourier-decay measures).** *Let $\mu$ be any Borel probability measure on $[0, 1)$ satisfying $|\hat{\mu}(\xi)| \le C_\mu |\xi|^{-\sigma}$ ($\sigma > 0$). Then there exists a Borel set $\Omega_\mu \subseteq [0, 1)$ with $\mu(\Omega_\mu) = 1$ such that for every $x \in \Omega_\mu$ and every real $\epsilon \in (0, 1)$,*

```math
\limsup_{N \to \infty} \frac{\log B_x^*(N, \epsilon)}{N}
\le \limsup_{N \to \infty} \frac{\log B_x(N, \epsilon)}{N}
\le \limsup_{N \to \infty} \frac{\log B_x^{\mathrm{star}}(N, \epsilon)}{N}
\le I(\epsilon).
```

*In particular (coordinating with Package C via Mosquera–Shmerkin, Ann. Acad. Sci. Fenn. Math. 43 (2018), Theorem 3.1 and Corollary 3.3), for the fair middle-thirds Cantor variable $Y$ and nonlinear curved images $X = \{\sqrt{1 + Y}\}$ or $X = \{1/(1 + Y)\}$ (whose laws $\mu_X$ are singular of Hausdorff dimension $\frac{\log 2}{\log 3}$ with polynomial Fourier decay), the sharp upper bound $\limsup_{N \to \infty} N^{-1}\log B_X^{\mathrm{star}}(N, \epsilon) \le I(\epsilon)$ holds almost surely for all $\epsilon \in (0, 1)$.*

*Proof.* Fix $\epsilon \in (0, 1)$, $\lambda > I(\epsilon)$, and $p, \tau, \delta, \tilde{p}, \sigma_0 := \frac{\tau - p - \epsilon}{2}, \eta, K$ as in §2.1 (renaming the discrepancy slack $\sigma_0$ to avoid collision with the Fourier exponent $\sigma$). Put $N_0 := \lfloor \log N \rfloor$, $I_{\mathrm{late}} := \{N_0, N_0 + 1, \dots, N - 1\}$, $N' := N - N_0 = N - o(N)$, and $m_{N'} := \lceil \tau N' \rceil$. Define the late-orbit test

```math
W_b^{(N_0)}(x) := \Pr\left(\sum_{i = N_0}^{N - 1} \xi_i \ge m_{N'} \,\Big|\, x\right)
= \sum_{h \in \{-K, \dots, K\}^{I_{\mathrm{late}}}} \alpha_h \, e\left(x \sum_{i = N_0}^{N - 1} h_i b^i\right).
```

1. **Pointwise passing-base bound (paid cost of discarded samples):** Whenever $D_N^*(x; b) \le \epsilon$, $\#\{i \in I_{\mathrm{late}} : T_b^i x \in [0, p)\} \le N(p + \epsilon) = N'(p + \epsilon + \frac{N_0(p+\epsilon)}{N'})$. Since $\frac{N_0}{N'} \to 0$, for large $N$ we have $\frac{N_0(p+\epsilon)}{N'} \le \sigma_0$, so at least $\sigma_0 N'$ successes come from leakage sites outside $[0, p)$ and $W_b^{(N_0)}(x) \le \exp(-N' D_{\mathrm{KL}}(\sigma_0 \,\|\, \eta)) \le e^{-2\lambda N'} \le e^{-\frac{7}{4}\lambda N}$ pointwise on $[0, 1)$.

2. **Single-base expectation under $\mu$:** Here $\alpha_0 = \Pr(\mathrm{Bin}(N', \tilde{p}) \ge m_{N'}) \ge e^{-\lambda' N'} \ge e^{-\lambda' N}$ is the algebraic $h = 0$ Fourier coefficient of $W_b^{(N_0)}$ (not an independence assumption on $\mu$), and $\|\alpha\|_{\ell^1} \le (6K)^{N'} \le (6K)^N$ by Lemma 2.2(1). Set $H_N := \lceil e^{\lambda N} \rceil \ge 4K + 2$ and $b \in \mathcal{B}_N = [H_N, 2H_N) \cap \mathbb{Z}$. For every $h \in \{-K, \dots, K\}^{I_{\mathrm{late}}} \setminus \{0\}$, its top nonzero index $i \ge N_0$ gives

```math
\left| \sum_{r = N_0}^{N - 1} h_r b^r \right| \ge b^i - \frac{K}{b - 1} b^i > \frac{1}{2} H_N^{N_0} \ge \frac{1}{2} e^{\lambda N \lfloor \log N \rfloor}.
```

Integrating the finite trigonometric sum against $\mu$ gives

```math
\left| \mathbb{E}_\mu\big[W_b^{(N_0)}\big] - \alpha_0 \right|
\le \|\alpha\|_{\ell^1} \cdot C_\mu \left(\frac{1}{2} e^{\lambda N \lfloor \log N \rfloor}\right)^{-\sigma}
\le C_\mu 2^\sigma \exp\big(N \log(6K) - \sigma \lambda N \lfloor \log N \rfloor\big)
\le C_\mu 2^\sigma e^{-4\lambda N}
```

once $\sigma \lambda \lfloor \log N \rfloor \ge \log(6K) + 4\lambda$. Since $\alpha_0 \ge e^{-\lambda' N} > e^{-\lambda N}$, this guarantees $\frac{3}{4}\alpha_0 \le \mathbb{E}_\mu[W_b^{(N_0)}] \le \frac{5}{4}\alpha_0$ for all $b \in \mathcal{B}_N$.

3. **Strengthened near-cancellation resonance cutoff $\Lambda_N$:** Set

```math
\Lambda_N := \exp\left(\frac{2 N \log(6K) + 4\lambda N}{\sigma}\right),
```

and call $(b, c) \in \mathcal{B}_N^2$ **$\Lambda_N$-near-resonant** ($c \in \mathcal{R}_{H_N, \Lambda_N}^{\mathrm{near}}(b)$) if there exist $h \ne 0$ and $k \ne 0$ in $\{-K, \dots, K\}^{I_{\mathrm{late}}}$ such that $|\xi_{b,c}(h, k)| < \Lambda_N$, where $\xi_{b,c}(h, k) := \sum_{r=N_0}^{N-1} h_r b^r + \sum_{s=N_0}^{N-1} k_s c^s$.
- **If $c \notin \mathcal{R}_{H_N, \Lambda_N}^{\mathrm{near}}(b)$:** Every $(h, k) \ne (0, 0)$ (including $h = 0, k \ne 0$ and $h \ne 0, k = 0$, whose frequencies exceed $\frac{1}{2} e^{\lambda N \lfloor \log N \rfloor} \ge \Lambda_N$ for large $N$) satisfies $|\xi_{b,c}(h, k)| \ge \Lambda_N$, so

```math
\left| \mathbb{E}_\mu\big[W_b^{(N_0)} W_c^{(N_0)}\big] - \alpha_0^2 \right|
\le \|\alpha\|_{\ell^1}^2 \, C_\mu \Lambda_N^{-\sigma}
\le (6K)^{2N} C_\mu e^{-(2N\log(6K) + 4\lambda N)} = C_\mu e^{-4\lambda N},
```

  and combining with $|\mathbb{E}_\mu[W_b^{(N_0)}]\mathbb{E}_\mu[W_c^{(N_0)}] - \alpha_0^2| \le 3 C_\mu 2^\sigma e^{-4\lambda N}$ yields $|\mathrm{Cov}_\mu(W_b^{(N_0)}, W_c^{(N_0)})| \le C_\mu(1 + 3 \cdot 2^\sigma) e^{-4\lambda N}$.
- **If $c \in \mathcal{R}_{H_N, \Lambda_N}^{\mathrm{near}}(b)$:** For large $N$, $\lambda(N_0 - 1) = \lambda(\lfloor \log N \rfloor - 1) \ge \frac{2\log(6K) + 4\lambda}{\sigma}$, so for top nonzero indices $i, j \ge N_0$ of a witness $(h, k)$,

```math
\Lambda_N \le e^{\lambda N(N_0 - 1)} \le H_N^{N_0 - 1} \le \frac{b^i + c^j}{2 H_N} < \frac{K}{H_N - 1}(b^i + c^j).
```

  Hence $|h_i b^i + k_j c^j| \le |\xi_{b,c}(h, k)| + \frac{K}{H_N - 1}(b^i + c^j) < \frac{2K}{H_N - 1}(b^i + c^j)$. Because $H_N \ge 4K + 2$, Theorem 3.1 applies directly with $2K$ in place of $K$, yielding $|\mathcal{R}_{H_N, \Lambda_N}^{\mathrm{near}}(b)| \le C_{2K}^* N^2$! Charging each near-resonant pair via $0 \le W_b^{(N_0)} W_c^{(N_0)} \le W_b^{(N_0)}$ gives $\mathrm{Cov}_\mu(W_b^{(N_0)}, W_c^{(N_0)}) \le \mathbb{E}_\mu[W_b^{(N_0)}] \le \frac{5}{4}\alpha_0$.

4. **Variance under $\mu$ and conclusion:** For $S_N = \sum_{b \in \mathcal{B}_N} W_b^{(N_0)}$, $\mathbb{E}_\mu[S_N] \ge \frac{3}{4} H_N \alpha_0$, and

```math
\frac{\mathrm{Var}_\mu(S_N)}{\big(\mathbb{E}_\mu[S_N]\big)^2}
\le \frac{16}{9} C_\mu(1 + 3 \cdot 2^\sigma) \frac{e^{-4\lambda N}}{\alpha_0^2}
+ \frac{20}{9} \frac{C_{2K}^* N^2}{H_N \alpha_0}
\le O_{\mu, \sigma}(e^{-2\lambda N}) + \frac{20}{9} C_{2K}^* N^2 e^{-(\lambda - \lambda')N},
```

which is summable in $N$. Chebyshev under $\mu$, Borel–Cantelli under $\mu$, and rational squeezing complete the proof exactly as in Theorem 4.1. $\square$

**Proposition 5.4 (What succeeds vs. what remains open on the lower side for Fourier-decay measures).**
1. **Exponentially large bases succeed:** *For any fixed $\eta_0 \in (0, I(\epsilon))$ and $\lambda \in (\eta_0, I(\epsilon))$, discarding $N_0 = \lfloor \log N \rfloor$ iterates ensures every nonzero mode of a degree-$K$ smoothed grid-interval Chernoff test on bases $b \in [e^{\eta_0 N}, e^{\lambda N}]$ has frequency $\ge \frac{1}{2} b^{N_0} \ge \frac{1}{2} e^{\eta_0 N \lfloor \log N \rfloor}$, paying the $\ell^1$ Fourier norm and giving $\sum_{b = \lceil e^{\eta_0 N} \rceil}^{\lfloor e^{\lambda N} \rfloor} \mu\{D_N(x; b) > \epsilon\} \le O(e^{-(I(\epsilon) - \lambda - o(1))N})$.*
2. **Explicit small-base obstruction from global Fourier decay alone (`Open` boundary for singular measures):** *Global polynomial Fourier decay $|\hat{\mu}(\xi)| \le C_\mu |\xi|^{-\sigma}$ alone **cannot** prove the exponential single-base tail $\mu\{D_N^*(x; 2) > \epsilon\} \le e^{-\lambda N}$ when $\sigma \log 2 < \lambda$. Indeed, for any $\gamma \in (0, 1)$, the probability measure*

```math
\mu_\gamma := (1 - 2^{-\gamma}) \sum_{m = 1}^\infty 2^{-\gamma(m - 1)} \, \mathrm{Unif}\big([0, 2^{-m})\big)
```

   *satisfies $|\widehat{\mu_\gamma}(\xi)| \le (1 - 2^{-\gamma})\big(\sum_{2^m \le |\xi|} \frac{2^{m - \gamma(m-1)}}{\pi|\xi|} + \sum_{2^m > |\xi|} 2^{-\gamma(m-1)}\big) \le C_\gamma |\xi|^{-\gamma}$ for all $\xi \in \mathbb{Z} \setminus \{0\}$, yet for $x \in [0, 2^{-N})$, every iterate $T_2^n x = 2^n x$ ($0 \le n < N$) lies in $[0, 1/2)$ (in fact $T_2^n x < 2^{-(N-n)}$), forcing $D_N^*(x; 2) \ge 1 - \frac{1}{N}$ on a set of $\mu_\gamma$-measure $\ge (1 - 2^{-\gamma}) 2^{-\gamma(N - 1)} = \Omega(e^{-(\gamma \log 2) N})$.*
   *Consequently, proving the matching lower bound $\liminf_{N \to \infty} N^{-1}\log B_X(N, \epsilon) \ge I(\epsilon)$ for singular nonlinear Cantor images $X = \{\sqrt{1 + Y}\}$ remains **`Open`** from global Fourier decay alone: it requires subexponential-base ($2 \le b < e^{\eta_0 N}$) large-deviation control using the multiscale self-similar / Frostman structure of $\mu_X$.*

---

## 6. Step 5: Exact Zero-Float Finite Controls and Replay Instructions

[`verify.py`](verify.py) is a pure Python standard-library verifier containing **zero floating-point literals or operations** and **zero `assert` statements** (including an AST self-scan of its own source file certifying the absence of `float` constants, `float(...)` calls, and `ast.Assert` nodes).

### Summary of Finite Certificates in `verify.py`

1. **Suboptimality of $p_{\mathrm{mid}} = (1 - \epsilon)/2$:** Certifies $2^{26} < 3^{13} \cdot 7^2$ ($\Phi_{1/2}(3/10) < \Phi_{1/2}(1/4)$) and checks exact rational Taylor polynomial identity $6c^2 + 4c + 1 = 6(c + 1/3)^2 + 1/3 < 1/2$ at $c = -1/3$ vs. $c = -1/2$.
2. **Exact rational Fejér kernel and inner-taper leakage vs. untapered endpoint failure:** Certifies Machin's rational alternating series enclosure $\frac{3141592}{10^6} < \pi < \frac{3141593}{10^6}$ in pure `Fraction` arithmetic; verifies exact Fejér kernel identity $F_K(u) = \sum_{|h|\le K}(1 - \frac{|h|}{K+1})\cos(2\pi h u) = \frac{1}{K+1}\frac{\sin^2(\pi(K+1)u)}{\sin^2(\pi u)} \le \frac{1}{4(K+1)u^2}$ at $u \in \{1/6, 1/4, 1/3, 1/2\}$ for $K = 1..24$; verifies untapered Gibbs failure $(\mathbf{1}_{[0, 1/2)} * F_K)(1/2) = (\mathbf{1}_{[0, 1/2)} * F_K)(0) = 1/2$ for all $K$; and certifies exact rational enclosures of $(g * F_K)(t) = \frac{1}{3} + \pi^{-2} R_K(t) < \frac{1}{(K+1)\delta}$ on $\{0, 5/6\} \subset \{0\} \cup ([0,1)\setminus J)$ for $J = [0, 5/6)$, $\delta = 1/3$, knots $(1/6, 1/3, 1/2, 2/3)$.
3. **Exact base-$b$ collision thresholds ($b \le K$ vs. $K < b \le 2K$ vs. $b \ge 2K + 1$):** Using the sum-of-squares polynomial $f(t) = \frac{1}{2} + \frac{1}{4}\cos(2\pi t) + \frac{1}{4}\cos(4\pi t) \in [0, 1]$ ($K = 2, \tilde{p} = 1/2$) and $N = 3, m_3 = 2$ ($W_b(x) = f(bx)f(b^2 x)$), certifies $\mathbb{E}[W_2] = \frac{9}{32} \ne \frac{1}{4} = \Pr(\mathrm{Bin}(2, 1/2) \ge 2)$ at $b = K = 2$, exact expectation restoration $\mathbb{E}[W_b] = \frac{1}{4}$ for all $b \ge 3$, balanced-digit frequency collisions breaking $\mathbb{E}[W_b^2] = \sum_h |\alpha_h|^2$ at $b \in \{3, 4\} = \{K+1, 2K\}$, and exact injectivity + Parseval identity $\mathbb{E}[W_b^2] = \sum_h |\alpha_h|^2 = \frac{25}{256}$ for all $b \ge 2K + 1 = 5$.
4. **Exhaustive brute-force vs. leading-power resonance pair counts:** Across $(K, N, H)$ grids including $(1, 4, 4..10)$, $(2, 3, 6..12)$, $(3, 3, 8..12)$, and $(3, 4, 10..14)$, enumerates all nonzero frequency sums $F_b = \{\sum_{i=1}^{N-1} h_i b^i : h \ne 0\}$; verifies zero-row exclusion, opposite leading signs, absence of off-diagonal pure power coincidences $b^i = c^j$ in $[H, 2H)$, presence of Pell-like $(6, 8)$, linear $(8, 12)$, and asymmetric-degree $(10, 18)$ ($10^3 - 10 - 3\cdot 18^2 - 18 = 0$) resonances, and $100\%$ containment $\mathcal{R}_H^{\mathrm{exact}}(b) \subseteq \mathcal{R}_H^{\mathrm{LP}}(b)$ with $|\mathcal{R}_H^{\mathrm{LP}}(b)| \le C_K^* N^2$.
5. **$n = 0$ omission control & false-independence counterexamples:** Certifies $\mathrm{Cov}(W_b, W_c) = 0$ when $n = 0$ is omitted on non-resonant pairs vs. $\mathrm{Cov}(\widetilde{W}_b, \widetilde{W}_c) = \mathrm{Var}(f)[\Pr(\mathrm{Bin}(N-1, \tilde{p}) = m_N - 1)]^2 > 0$ across **all** non-resonant pairs when $n = 0$ is kept; certifies both exact star-discrepancy event non-independence (and failure of both one-sided correlation inequalities: $\mathrm{Leb}(E_2 \cap E_3) = 0 < \frac{1}{25} = \mathrm{Leb}(E_2)\mathrm{Leb}(E_3)$ whereas $\mathrm{Leb}(E_3 \cap E_4) = \frac{1}{20} > \frac{3}{100} = \mathrm{Leb}(E_3)\mathrm{Leb}(E_4)$ at $N = 2, \epsilon = 2/5$) and dyadic-shell resonance $\mathbb{E}[W_8 W_{12}] = \frac{9}{32} \ne \frac{1}{4}$ inside $[8, 16)$ ($H = 8 > 2K + 1 = 7$); and verifies exact base-$2$ autocorrelation $\mathrm{Cov}(\mathbf{1}_{[0, 1/3)}(x), \mathbf{1}_{[0, 1/3)}(2^m x)) = \frac{2}{9\cdot 4^{\lceil m/2 \rceil}}$ for $m = 1..8$ summing to $\sigma_{2, [0, 1/3)}^2 = \frac{14}{27} > \frac{1}{4}$.
6. **Corrupted-input rejection:** Deliberately perturbs nine certificate inputs (three float/assert AST guards, untapered leakage cap, $b \le K$ expectation claim, tampered resonance partner set, kept-$n=0$ zero-covariance claim, false cross-base independence claim, and unexpected CLI argument guard) and requires deterministic `ValueError` rejection on each.

### Rejected Proof Routes and Smallest Unproved Implication

- **Rejected route 1 (Symmetric midpoint $p_{\mathrm{mid}} = (1 - \epsilon)/2$):** Gives $\Phi_\epsilon(p_{\mathrm{mid}}) = \epsilon\log\frac{1+\epsilon}{1-\epsilon} = 2\epsilon^2 + \frac{2}{3}\epsilon^4 + \dots$, which strictly overestimates $I(\epsilon) = 2\epsilon^2 + \frac{4}{9}\epsilon^4 + O(\epsilon^6)$ for every $\epsilon \in (0, 1)$ because $\Phi_\epsilon'(p_{\mathrm{mid}}) < 0$ (Proposition 1.1(2)).
- **Rejected route 2 (Untapered Fejér smoothing $\mathbf{1}_{[0, p)} * F_K$):** Suffers order-$1$ Gibbs leakage $\approx 1/2$ at $t = p \notin [0, p)$ and as $t \uparrow 1 \equiv 0 \pmod 1$, defeating $\sup_{t \notin J} f(t) \le \eta$ for all $K$. Neutralized by the inner trapezoid $g$ supported strictly inside $(0, p)$ (Lemma 2.1).
- **Rejected route 3 (Retaining $n = 0$ in $W_b(x)$):** Creates the universal collision $h_0 b^0 + k_0 c^0 = 0$ across all $H^2$ pairs $(b, c)$, forcing $\mathrm{Var}(\sum_b \widetilde{W}_b) / (\sum_b \mathbb{E}[\widetilde{W}_b])^2$ to stay bounded away from $0$ as $N \to \infty$. Neutralized by omitting $n = 0$ with slack $\frac{1}{N - 1} \le \sigma$.
- **Rejected route 4 (Cross-base independence or one-sided FKG association):** Refuted both inside $[H, 2H)$ ($H > 2K + 1$, via $3\cdot 8 = 2\cdot 12$) and on exact star-discrepancy pass sets ($N = 2, \epsilon = 2/5$: $\mathrm{Leb}(E_2 \cap E_3) = 0 < \frac{1}{25}$ while $\mathrm{Leb}(E_3 \cap E_4) = \frac{1}{20} > \frac{3}{100}$).
- **Rejected route 5 (Bounding $W_b W_c \le 1$ on resonant pairs or summing over $(2K+1)^{2(N-1)}$ frequency strings):** $W_b W_c \le 1$ loses a factor of $\mu_N$ and degrades the threshold to $2 I(\epsilon)$; charging resonant pairs $(b, c)$ once via $0 \le W_b W_c \le W_b$ costs $\mu_N$ and avoids any exponential sum over lower-order coefficients.
- **Smallest unproved implication (`Open`):** On the upper side, both the fixed-$\epsilon$ rate $I(\epsilon)$ (for Lebesgue measure and all polynomial-Fourier-decay measures $\mu$) and the varying-$\epsilon_N$ rate $2 N \epsilon_N^2$ for $\frac{N \epsilon_N^2}{\log N} \to \infty$ are proved unconditionally here. What remains **`Open`** in §5.2 is the **matching lower bound** $\liminf_{N \to \infty} N^{-1}\log B_X(N, \epsilon) \ge I(\epsilon)$ for singular nonlinear Cantor images $X = \{\sqrt{1 + Y}\}$: by Proposition 5.4(2), global polynomial Fourier decay $|\hat{\mu}(\xi)| \le C_\mu |\xi|^{-\sigma}$ alone cannot establish exponential large-deviation tails $\mu\{D_N(x; b) > \epsilon\} \le e^{-\lambda N}$ for subexponential bases $2 \le b < e^{\eta_0 N}$ when $\sigma \log b < \lambda$.

### Replay Commands and Pins

- **Execution base commit:** `2729126c93dd62330b8a0d5fc197c58bbbe244a7`
- **Frozen transcript [`expected.txt`](expected.txt) SHA-256:** `fd18522efc1d6a663ca198f5ee716123bfc827d72ff2e3481ad47b8fae0cd1cc`

From any working directory (including an isolated scratch directory):

```sh
python3 -I -B notes/phase93/Resonance/verify.py
python3 -I -B -O notes/phase93/Resonance/verify.py
```

Both modes must exit with status `0` and emit byte-identical LF stdout matching [`expected.txt`](expected.txt).
