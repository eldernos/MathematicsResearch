# D0 blind first pass — maximal limiting proportion of polynomial-size trace constructions and extended 3/4 exclusion barriers

2026-12-30 · Before comparison · Phase 98 receipt `c6f2d20bc2556c0b878c7ab413f9f6dca94cfe67`

**Evidence level: `Paper proof` (Theorems 1–5, Proposition 6, Lemmas 1–2) paired with exact zero-float `Finite certificate` controls (`C1`–`C6`).** Not Lean kernel-verified, not cross-model reviewed, and not independently human peer-reviewed (cross-model review is not independent human peer review). Finite controls certify only their explicitly stated finite integer and rational claims and are never used as asymptotic evidence. **Zero fixed-base normality conclusions and zero benchmark status changes** follow for `BC-01` ($\sqrt{2}$), `BC-02` ($\sqrt{3}$), `BC-04` ($\varphi$), or any entry of `BC-01`…`BC-50`, `BF`, `EOP`, or `OB`.

- **Base revision verified before starting:** `git rev-parse HEAD` returned `c6f2d20bc2556c0b878c7ab413f9f6dca94cfe67` on a clean working tree (`git status --short` empty).
- **Inputs used (strictly from this revision):**
  - `GF-714` (`docs/registry/GF.toml`, `notes/phase98/HalfThreshold/README.md`, `reviews/phase98/D0-blind.md`, `reviews/phase98/D-review.md`);
  - `GF-715` (`docs/registry/GF.toml`, `notes/phase98/MixedTraces/README.md`, `reviews/phase98/E0-blind.md`, `reviews/phase98/E-review.md`);
  - `BA-381` (`docs/atlas/barriers.toml`, `docs/barriers.md`) and its cited foundations in the same revision (`GF-697` §4 in `notes/phase96/BinarySearch/README.md`, `GF-708` and `BA-378` in `notes/phase97/NativeSearch/README.md`, `notes/phase88/Radices/SharedFibre.md`, `docs/research-objectives.md`, and `docs/benchmarks/classical-constants.toml`);
  - Self-contained elementary analytic and algebraic ingredients proved in §1.3 below (monic Chebyshev rational-root proof of Niven's rational-cosine criterion, quadratic/1D Laplace asymptotics at stationary global maxima on compact tori, and 1D Weyl equidistribution; zero unrefereed or external black-box inputs).
- **Excluded inputs:** No Phase 99 dispatch, working note, candidate proof, sibling review, other branch or worktree, file outside this repository, nested task, shared edit, or external action was consulted or performed.

---

## Executive Verdict

1. **Maximal proven limiting proportion from polynomial-size trace constructions ($\ell(b_N) = N^{O(1)}$):**
   - **`3/4` for circular / extreme discrepancy (`E`, `PE`)** on real quadratic irrationals $x$ whose field $K = \mathbb{Q}(x)$ admits a norm-$-1$ unit $u > 1$ (such as `BC-01` $\sqrt{2}$ and `BC-04` $\varphi$), achieved at $\ell(b_N) = O_x(N^2)$ bits in `GF-715` ($D_N(x; b_N) > 3/4 - 13/(16N)$ for $N \ge 2$) and pushed across the exact threshold $\varepsilon = 3/4$ by a shrinking $O(1/N)$ margin ($D_N(x; b_N) > 3/4 + 1/(8N)$ for $N \ge 5$, $\ell(b_N) = O_x(N^2 \log N)$ bits) via `GF-714` Lemma D1 at degree $d = 4$.
   - **`1/2` on norm-$+1$-only real quadratic fields** (such as `BC-02` $\sqrt{3}$, `BA-381(1)`) and **`1/2` for proven polynomial-size one-sided / star discrepancy (`S`, `PS`)** (`GF-714`: $D_N^\star(x; b_N) \ge (\lfloor N/2 \rfloor + 1)/N - 1/(8N) > 1/2$ for $N \ge 3$ at $\ell(b_N) = O_x(N \log N)$ bits, whereas `GF-715`'s mixed-norm $3/4$ orbit splits $3/8 + 3/8$ across the cut $0 \equiv 1$).
2. **Fixed positive improvement past `3/4` vs. exclusion of a substantially larger family:**
   - **No fixed positive margin $3/4 + \delta$ ($\delta > 0$ independent of $N$) is obtained** within polynomial bit size $\ell(b_N) = N^{O(1)}$.
   - **Instead, we prove five unconditional `Paper proof` exclusion theorems (`Theorems 1–5` and `Proposition 6`) ruling out any fixed positive formal-cancellation or steered/Pell-aligned margin past `3/4` across a substantially larger class of trace and autocorrelation families than `BA-381` and `GF-715` §E4.**
   - Specifically, `BA-381(2)` and `GF-715` §E4 established the $3/4$ formal ceiling **only** for pairwise amplitude-matched weighted sums $P = \sum_j W_j(U_j - U_j^{-1} + V_j + V_j^{-1})$ (explicitly leaving arbitrary unmatched amplitudes and the asymptotic zero density of coupled polynomials such as $P_{14} = X_1 X_2 + X_3 + \dots + X_{14}$ unproved beyond degree $32$). We close all of those gaps and classify 1-, 2-, and 3-coefficient and autocorrelation families completely:

| Family of $\tau$-invariant trace / autocorrelation constructions | Prior status in `GF-714`/`715` & `BA-381` | Exact limiting formal zero proportion proved here | Reference |
|---|---|---|---|
| **1-coefficient** $c_1(Z^{L_1} + (-1)^{L_1} Z^{-L_1})$ (any $L_1$, any $c_1 \ne 0$) | `1/2` (`BA-378(1)`, `GF-714`) | **`1/2`** (exact count $\lfloor N/2 \rfloor$) | Theorem 1(1) |
| **2-coefficient decoupled / linearly independent** $c_1(X - X^{-1}) + c_2(Y + Y^{-1})$ | `3/4` proved only for $\lvert c_1 \rvert = \lvert c_2 \rvert$; unmatched open | **`3/4` iff $\lvert c_1 \rvert = \lvert c_2 \rvert$; sharp drop to `1/2` for all $\lvert c_1 \rvert \ne \lvert c_2 \rvert$** (`0` even zeros via Legendre rational-root test; $\le \lfloor 3N/4 \rfloor$ over $\mathbb{R}$ for every $N \ge 1$) | Theorem 1(2) |
| **2-coefficient coupled single-scale** $c_1(Z^p - Z^{-p}) + c_2(Z^q + Z^{-q})$ ($p$ odd, $q$ even, $\gcd(p,q)=1$) | Only single finite controls ($q \in \{4, 6\}$) | **`0` if $\lvert c_1 \rvert \ne \lvert c_2 \rvert$, and $\le 1/4$ if $\lvert c_1 \rvert = \lvert c_2 \rvert$** (fixed $p, q$); exact first odd failure at $i = p + q$ and $\le \lfloor 3N/4 \rfloor$ for all $N \le 2(p + q)$ | Theorem 1(3) |
| **3-coefficient decoupled** ($1+1+1$ scales, all nonzero integer amplitudes) | Open (fourth moment checked only under $\mathbb{E}[Z^2] = 0$) | **`1/2` for every $(c_1, c_2, c_3) \in (\mathbb{Z} \setminus \{0\})^3$** (even when $c_1^2 + c_2^2 = c_3^2$ or $\lvert c_1 \rvert + \lvert c_2 \rvert = \lvert c_3 \rvert$) | Theorem 2(1) |
| **3-coefficient two-scale coupled + decoupled** ($2+1$ scales, same or mixed parity) | Open | **$\le 3/4$** (`[0]P^4 < 0` over $\mathbb{R}$ via exact sum of squares when `[0]P^2 = 0` on same-parity $X$; **`0` or $\le 1/4$** on mixed-parity $X$) | Theorem 2(2)–(3) |
| **Arbitrary $(r + s)$-mode decoupled sum** $\sum_{u=1}^r 2 a_u \cos\theta_u + i \sum_{v=1}^s 2 b_v \sin\phi_v$ (unmatched $a_u, b_v \in \mathbb{Z} \setminus \{0\}$) | Explicitly left undetermined in `GF-715` §E4 | **$\le 3/4$ universally; collapses to `1/2` unless both $\sum \lvert a_u \rvert = \sum \lvert b_v \rvert$ and $r \equiv s \pmod 4$** | Theorem 3(1) |
| **Arbitrary-degree $1+1$ separable** $P(X, Y) = E_1(Y) + O_1(X) \in \mathbb{Z}[X^{\pm 1}, Y^{\pm 1}]^\tau$ | Open | **$\le 3/4$ universally** across all degrees $(D_1, D_2)$ and flat-maximum multiplicities $(2p_*, 2q_*)$ | Theorem 3(2) |
| **Single-variable Sidon/$B_2$ placement** & **multiplicative $\tau$-autocorrelation** $F = G \cdot (G \circ \tau)$ | Open | Sidon: $[Z^0]P^4 = -6(\sum a_j^4 + \sum b_l^4) < 0$ when $[Z^0]P^2 = 0$; linear-factor autocorrelation: **`0` ($A \ne B$) or $\le 1/2$ ($A = B$)** | Theorem 4(1)–(3) |
| **Disjoint paired-block product algebra** $P = \sum_{u=1}^K c_u \prod_{j \in S_u} X_j$ (including `GF-715` $P_{14}$) | Checked finitely to $i = 32$ only; asymptotic density open | **Exact limit `3/4` for every mixed-parity combination** ($\le 3/4$ always); **$\kappa_8 < 0$ blocks $i = 4, 8$ joint vanishing for all degrees $d_u \le 3$** | Theorem 5(1)–(2) |
| **Non-formal `GF-714` D1 Weyl steering & D0 Pell-trace constant-term alignment** applied to `GF-715` | $d = 4$ gave $+1/(8N)$ | **No fixed margin $\delta > 0$:** D1 scan explodes as $(cN)^{3 \cdot 2^{d-1}}$; Cauchy–Schwarz blocks rational linear-form $U_{4m} = \sum w_j^4$; Dirichlet caps unaliased scales | Proposition 6 |

3. **Exact remaining open frontier:** Whether non-separable higher-degree coupled multivariate polynomials $P \in \mathbb{Z}[X_1^{\pm 1}, \dots, X_d^{\pm 1}]^\tau$ whose real and imaginary parts share variables with non-stationary phase cancellation across multiple complex saddles—or horizon-dependent polynomial-degree sequences $f_N \in \mathbb{Z}[Z, Z^{-1}]^\tau$ with $\deg(f_N) = N^{O(1)}$ and $\log \|f_N\|_1 = N^{O(1)}$—can exceed limiting formal zero proportion $3/4$ (or one-sided proportion $1/2$), and independently whether unplanted nonvanishing multipliers $\{A^{4r} c_0(4r) x\}$ can accumulate with positive upper density modulo $1$, remain **`Open`** (§7).

---

## 1. Standing Assumptions, Polynomial-Size Trace Model, and Elementary Lemmas

### 1.1 Orbit, discrepancy, and quadratic unit-trace setup (`GF-714`, `GF-715`, `BA-381`)

Identify $\mathbb{R}/\mathbb{Z}$ with $[0, 1)$, writing $\{y\} = y - \lfloor y \rfloor \in [0, 1)$, $\|y\| = \min(\{y\}, 1 - \{y\}) \in [0, 1/2]$, and $\ell(n) = 1 + \lfloor \log_2 n \rfloor$ for $n \in \mathbb{Z}_{\ge 1}$. At integer base $b \ge 2$ and horizon $N \ge 1$, the $N$-point orbit is $y_i = \{b^i x\}$ for $0 \le i < N$ (always including $y_0 = \{x\}$). Star discrepancy $D_N^\star(x; b)$ takes the supremum of $|\#\{0 \le i < N : y_i \in [0, u)\}/N - u|$ over $0 < u \le 1$; extreme discrepancy $D_N(x; b)$ takes the supremum over $0 \le v < u \le 1$. If $H$ indices in $\{0, \dots, N - 1\}$ satisfy $\|b^i x\| < r < 1/2$, then $[r, 1 - r)$ holds at most $N - H$ points, certifying strict $D_N(x; b) > H/N - 2r$ by finite shrinking of the open radius $r$ (`GF-715`, introduction).

Fix a real quadratic irrational $x \in \mathbb{R} \setminus \mathbb{Q}$ solving an irreducible equation $A_0 x^2 + B_0 x + C_0 = 0$ ($A_0 \in \mathbb{Z}_{\ge 1}$, $\Delta_0 = B_0^2 - 4 A_0 C_0 \ge 5$ nonsquare) in $K = \mathbb{Q}(\sqrt{\Delta_0})$ with Galois conjugate $\bar{x}$, and fix $A \in \mathbb{Z}_{\ge 1}$ with $A x \in \mathcal{O}_K$. By `BA-381(1)`, if $\mathcal{O}_K^\times$ has only norm-$+1$ units, every Laurent polynomial integral along infinitely many unit powers satisfies $h(Z^{-1}) = h(Z)$ and $[Z^0] h^{2s} \ge 1$ for all $s \ge 0$, capping formal trace collapse at $\lfloor N/2 \rfloor / N \to 1/2$. Throughout §§2–4 we therefore grant the strictly stronger mixed-norm hypothesis of `GF-715`: $\mathcal{O}_K^\times$ contains a unit $u > 1$ of **norm $-1$** ($u \bar{u} = -1$, so $\bar{u} = -u^{-1}$).

For odd $k \ge 1$, $z = u^k > 1$ satisfies $\bar{z} = -z^{-1}$. Define the univariate involution $\tau(Z) = -Z^{-1}$ and its invariant subring

~~~math
\mathbb{Z}[Z, Z^{-1}]^\tau := \bigl\{ f(Z) \in \mathbb{Z}[Z, Z^{-1}] : f(-Z^{-1}) = f(Z) \bigr\}
= \left\{ \sum_{t = -D_0}^{D_0} \gamma_t Z^t : \gamma_t \in \mathbb{Z},\ \gamma_{-t} = (-1)^t \gamma_t \right\}.
~~~

By `GF-715` §E1, for any nonconstant $f_N \in \mathbb{Z}[Z, Z^{-1}]^\tau$ with $f_N(z) \ge 2$, integer multiplier $q \ge 1$, and base $b_N = A q f_N(z) \in \mathbb{Z}_{\ge 2}$, writing $f_N(Z)^i = \sum_t c_{i, t} Z^t$ ($c_{i, -t} = (-1)^t c_{i, t}$) and subtracting the rational integer $M_i = A^{i-1} q^i \sum_{t > 0} c_{i, t} \mathrm{Tr}_{K/\mathbb{Q}}((A x) z^t) \in \mathbb{Z}$ yields, for every $1 \le i < N$,

~~~math
b_N^i x - M_i = (A q)^i c_{i, 0} x + \delta_i, \qquad
\delta_i = (A q)^i (x - \bar{x}) \sum_{t > 0} (-1)^t c_{i, t} z^{-t}, \qquad
|\delta_i| \le \frac{1}{2} |x - \bar{x}| \bigl(A q \|f_N\|_1\bigr)^i z^{-1},
~~~

where $\|f_N\|_1 = \sum_t |\gamma_t|$. More generally, as in `GF-715` §E4, for a fixed dimension $d \ge 1$ and parity vector $\epsilon = (\epsilon_1, \dots, \epsilon_d) \in \{0, 1\}^d$, define the simultaneous multivariate involution $\tau_\epsilon(X_1, \dots, X_d) = ((-1)^{\epsilon_1} X_1^{-1}, \dots, (-1)^{\epsilon_d} X_d^{-1})$ and the invariant ring

~~~math
\mathbb{Z}[X_1^{\pm 1}, \dots, X_d^{\pm 1}]^{\tau_\epsilon}
:= \left\{ P(X) = \sum_{a \in \mathbb{Z}^d} c_a X^a \in \mathbb{Z}[X_1^{\pm 1}, \dots, X_d^{\pm 1}] : c_{-a} = (-1)^{\epsilon \cdot a} c_a\ (\forall a \in \mathbb{Z}^d) \right\}.
~~~

If $P_N \in \mathbb{Z}[X_1^{\pm 1}, \dots, X_d^{\pm 1}]^{\tau_\epsilon}$ has coordinate degrees $\le D$ and $L_1 < \dots < L_d$ are positive integers with $L_j \equiv \epsilon_j \pmod 2$ and $L_{j+1} > 2 N D L_j$, then $f_N(Z) := P_N(Z^{L_1}, \dots, Z^{L_d})$ lies in $\mathbb{Z}[Z, Z^{-1}]^\tau$, separates all exponent vectors of coordinate size $\le N D$, satisfies $[Z^0] f_N(Z)^i = [X^0] P_N(X)^i$ for every $0 \le i < N$, and has degree $\le D \sum_{j=1}^d L_j = O_d(D(N D)^{d-1})$.

### 1.2 Resource-bounded trace regimes and limiting constructive proportion

To avoid conflating unrestricted existence (`E0` Theorem 3's $\Omega_x(N^{N-1})$-bit simplex) with polynomial-size constructions, we separate:

- **Polynomial-size trace family (`M2-size`):** A sequence $b_N = A q_N f_N(u^{k_N})$ ($k_N \ge 1$ odd, $q_N \in \mathbb{Z}_{\ge 1}$, $f_N \in \mathbb{Z}[Z, Z^{-1}]^\tau$) satisfying $\ell(b_N) = N^{O(1)}$, which requires $k_N \deg(f_N) = N^{O(1)}$, $\log q_N = O(\log N)$ (or $q_N = 2^{N^{O(1)}}$), and $\log \|f_N\|_1 = N^{O(1)}$ once $u^{k_N} > |x - \bar{x}|(A q_N \|f_N\|_1)^N / w$.
- **Polynomial-time trace generator (`M2-time` $\subset$ `M2-size`):** Deterministic $N^{O(1)}$-bit-operation generation of $b_N$ from $N$ with zero oracle queries to $x$, compiling unconditionally via `GF-697` §4 into a stateless binary polynomial-time permutation $\pi$ of $\mathbb{Z}_{\ge 2}$ with $\pi^{-1}(b) \le 2(b - 1)$.

For any fixed template $P \in \mathbb{Z}[X_1^{\pm 1}, \dots, X_d^{\pm 1}]^{\tau_\epsilon}$, define its **formal zero-moment upper density**

~~~math
\bar{\rho}(P) := \limsup_{N \to \infty} \frac{\#\bigl\{0 \le i < N : [X^0] P(X)^i = 0\bigr\}}{N},
~~~

and $\rho(P) := \lim_{N \to \infty} N^{-1} \#\{0 \le i < N : [X^0] P(X)^i = 0\}$ when the limit exists. On $\mathbb{T}^d = (\mathbb{R}/2\pi\mathbb{Z})^d$ with normalized Haar measure $d\theta = (2\pi)^{-d} d\theta_1 \cdots d\theta_d$, Cauchy's integral formula gives $[X^0] P(X)^i = \int_{\mathbb{T}^d} P(e^{i\theta})^i \, d\theta = \mathbb{E}_{\theta \in \mathbb{T}^d}[Z(\theta)^i]$ where $Z(\theta) := P(e^{i\theta})$. Pairing $+a$ with $-a$ decomposes

~~~math
Z(\theta) = A(\theta) + i B(\theta), \qquad
A(\theta) = c_0 + \sum_{\substack{a > 0 \\ \epsilon \cdot a \text{ even}}} 2 c_a \cos(a \cdot \theta) \in \mathbb{R}, \qquad
B(\theta) = \sum_{\substack{a > 0 \\ \epsilon \cdot a \text{ odd}}} 2 c_a \sin(a \cdot \theta) \in \mathbb{R},
~~~

so $Z(-\theta) = \overline{Z(\theta)}$ and $Z(\theta + \pi\epsilon) = \overline{Z(\theta)}$.

### 1.3 Two self-contained elementary lemmas (Niven rational-cosine test and Weyl zero-density bound)

**Lemma 1 (`Paper proof` · Self-contained rational-cosine irrationality test).** *If $\alpha \in \mathbb{R}$ satisfies $\cos\alpha \in \mathbb{Q}$ and $\alpha / \pi \in \mathbb{Q}$, then $\cos\alpha \in \{-1, -1/2, 0, 1/2, 1\}$.*

**Proof.** Put $y := 2 \cos\alpha \in \mathbb{Q}$. The sequence $y_n := 2 \cos(n \alpha)$ satisfies $y_0 = 2$, $y_1 = y$, and $y_{n+1} = y y_n - y_{n-1}$, so induction shows $y_n = P_n(y)$ for a monic integer polynomial $P_n(Y) \in \mathbb{Z}[Y]$ of degree $n \ge 1$. If $\alpha / \pi = a / b \in \mathbb{Q}$ ($b \in \mathbb{Z}_{\ge 1}$), then $y_{2b} = 2 \cos(2\pi a) = 2$, so $y \in \mathbb{Q}$ is a rational root of the monic integer polynomial $P_{2b}(Y) - 2 \in \mathbb{Z}[Y]$. By the Rational Root Theorem, $y \in \mathbb{Z}$. Since $|y| = |2 \cos\alpha| \le 2$, we have $y \in \{-2, -1, 0, 1, 2\}$, i.e. $\cos\alpha = y/2 \in \{-1, -1/2, 0, 1/2, 1\}$. $\square$

**Lemma 2 (`Paper proof` · Elementary Weyl equidistribution and Laplace zero-density lemma).**

1. *Let $\omega \in \mathbb{R}$ and $\theta_0 \in \mathbb{R}$, and suppose $(a_m)_{m \ge 1}$ satisfies $a_m = C_* m^{-\alpha} M_*^m \bigl(\cos(m \omega + \theta_0) + R_m\bigr)$ with $C_* > 0$, $M_* > 0$, $\alpha \ge 0$, and $R_m \to 0$ as $m \to \infty$.*
   - *If $\omega / \pi \notin \mathbb{Q}$, then $\lim_{M \to \infty} M^{-1} \#\{1 \le m \le M : a_m = 0\} = 0$.*
   - *If $\omega / \pi = p / q \in \mathbb{Q}$ with $\gcd(p, q) = 1$ ($q \ge 1$), then $\limsup_{M \to \infty} M^{-1} \#\{1 \le m \le M : a_m = 0\} \le q^{-1}$ if $q \ge 2$, and equals $0$ if $q = 1$ and $\theta_0 \not\equiv \pi/2 \pmod \pi$.*
2. *Let $F : \mathbb{T}^d \to \mathbb{C}$ be a trigonometric polynomial with $M_* := \max_{\theta \in \mathbb{T}^d} |F(\theta)| > 0$, attained exclusively at a finite set $\mathcal{S} \subset \mathbb{T}^d$. At every $\theta_* \in \mathcal{S}$, putting $z_* = F(\theta_*) = M_* e^{i\psi_*}$, global maximality of $|e^{-i\psi_*} F(\theta)/M_*| \le 1$ forces $\nabla_\theta \mathrm{Re}\bigl(e^{-i\psi_*} F(\theta_*)\bigr) = \vec{0}$. If in addition $\nabla_\theta \mathrm{Im}\bigl(e^{-i\psi_*} F(\theta_*)\bigr) = \vec{0}$ (so $\nabla_\theta F(\theta_*) = \vec{0}$) and the quadratic form $Q_{\theta_*}(u) := -\frac{1}{2} u^\top \mathrm{Hess}_{\theta_*}(\log F) u$ has strictly positive-definite real part $\mathrm{Re}\,Q_{\theta_*}(u) \ge c_0 \|u\|^2$ ($c_0 > 0$) on $\mathbb{R}^d$ for every $\theta_* \in \mathcal{S}$, then as $k \to \infty$,*
   ~~~math
   \int_{\mathbb{T}^d} F(\theta)^k \, d\theta
   = \frac{M_*^k}{(2\pi k)^{d/2}} \left( \sum_{\theta_* \in \mathcal{S}} \frac{e^{i k \psi_*}}{\sqrt{\det \bigl(2 Q_{\theta_*}\bigr)}} + O(k^{-1}) \right),
   ~~~
   *where $\sqrt{\det(2 Q_{\theta_*})}$ denotes the continuous branch of the complex Gaussian determinant with positive real part on matrices of positive-definite real part.*

**Proof.**
For (1), if $\omega / \pi = p / q$ with $\gcd(p, q) = 1$, then $m \omega + \theta_0 \pmod \pi$ is $q$-periodic; $\cos(m\omega + \theta_0) = 0$ requires $m p \equiv q(\frac{1}{2} - \frac{\theta_0}{\pi}) \pmod q$, which holds for at most one residue class modulo $q$ (none if $q(\frac{1}{2} - \frac{\theta_0}{\pi}) \notin \mathbb{Z}$). On every other residue class, $|\cos(m\omega + \theta_0)| \ge \delta_0 > 0$, so $|R_m| < \delta_0 / 2$ forces $a_m \ne 0$ for all large $m$. If $\omega / \pi \notin \mathbb{Q}$, then $x_m := (m \omega / \pi) \bmod 1$ satisfies $M^{-1} \sum_{m=1}^M e^{2\pi i h x_m} = M^{-1} e^{2\pi i h \omega/\pi} \frac{1 - e^{2\pi i h M \omega/\pi}}{1 - e^{2\pi i h \omega/\pi}} \to 0$ for every $h \in \mathbb{Z} \setminus \{0\}$. Given $\varepsilon \in (0, 1/2)$, let $T_\varepsilon : \mathbb{R}/\mathbb{Z} \to [0, 1]$ be a continuous $1$-periodic tent majorizing the indicator of $\{u \in \mathbb{R}/\mathbb{Z} : |\cos(\pi u + \theta_0)| \le \varepsilon\}$, supported on an open set of measure $\le 4\varepsilon$ ($|\cos y| \le \varepsilon \implies \mathrm{dist}(y, \frac{\pi}{2} + \pi\mathbb{Z}) \le \frac{\pi}{2}\varepsilon$). Uniform trigonometric approximation of $T_\varepsilon$ gives $\limsup_{M \to \infty} M^{-1} \#\{1 \le m \le M : |\cos(m\omega + \theta_0)| \le \varepsilon\} \le \int_0^1 T_\varepsilon(u) \, du \le 4\varepsilon$; since $|R_m| < \varepsilon/2$ eventually, $a_m = 0 \implies |\cos(m\omega + \theta_0)| < \varepsilon$, and sending $\varepsilon \to 0^+$ yields zero density.

For (2), choose disjoint balls $B(\theta_*, \delta)$ around $\theta_* \in \mathcal{S}$ on which $\mathrm{Re}\bigl(-\log(F(\theta)/z_*)\bigr) \ge \frac{1}{2} c_0 \|\theta - \theta_*\|^2$ and outside which $|F(\theta)| \le M_* e^{-\eta_0}$ ($\eta_0 > 0$). The exterior integral is $O(M_*^k e^{-k \eta_0})$. On each ball $u = \theta - \theta_*$, rescaling $u = k^{-1/2} y$ gives $F(\theta_* + k^{-1/2} y)^k = z_*^k e^{-Q_{\theta_*}(y)} \bigl(1 + k^{-1/2} P_3(y) + k^{-1} P_4(y) + \dots\bigr)$ with $|e^{-\dots}| \le e^{-\frac{1}{2} c_0 \|y\|^2}$; odd-degree polynomial terms $k^{-1/2} P_3(y)$ integrate to $0$ over $\mathbb{R}^d$ by $y \mapsto -y$, leaving $(2\pi k)^{-d/2} \det(2 Q_{\theta_*})^{-1/2} (1 + O(k^{-1}))$. $\square$

---

## 2. Exact Classification of 1-, 2-, and 3-Coefficient Trace Families

### 2.1 Complete 1- and 2-coefficient derivations (decoupled and resonant single-scale)

**Theorem 1 (`Paper proof` · Complete classification of 1- and 2-coefficient $\tau$-invariant trace polynomials).**

1. **1-coefficient family:** *For any $L_1 \in \mathbb{Z}_{\ge 1}$ and $c_1 \in \mathbb{Z} \setminus \{0\}$, $h(Z) = c_1(Z^{L_1} + (-1)^{L_1} Z^{-L_1}) \in \mathbb{Z}[Z, Z^{-1}]^\tau$ satisfies $[Z^0] h(Z)^i = 0$ if and only if $i$ is odd (`[Z^0] h^{2s} = (-1)^{L_1 s} c_1^{2s} \binom{2s}{s} \ne 0`), giving exact count $\lfloor N / 2 \rfloor$ and $\rho(h) = 1/2$.*
2. **2-coefficient decoupled (and linearly independent 2-mode) family — Legendre identity and Rational-Root dichotomy:** *Let $v_1, v_2 \in \mathbb{Z}^2$ be linearly independent over $\mathbb{Q}$, $\epsilon \in \{0, 1\}^2$, $c_1, c_2 \in \mathbb{R} \setminus \{0\}$, and*
   ~~~math
   P(X_1, X_2) = c_1\bigl(X^{v_1} + (-1)^{\epsilon \cdot v_1} X^{-v_1}\bigr) + c_2\bigl(X^{v_2} + (-1)^{\epsilon \cdot v_2} X^{-v_2}\bigr).
   ~~~
   - *If $\epsilon \cdot v_1 \equiv \epsilon \cdot v_2 \pmod 2$, then $[X^0] P^i = 0 \iff i$ is odd ($\rho(P) = 1/2$).*
   - *If $\epsilon \cdot v_1 \not\equiv \epsilon \cdot v_2 \pmod 2$ (say $\epsilon \cdot v_1$ odd, $\epsilon \cdot v_2$ even), every odd power vanishes, while for every $s \ge 0$,*
     ~~~math
     [X^0] P(X)^{2s}
     = (-1)^s \binom{2s}{s} \sum_{u=0}^s (-1)^u \binom{s}{u}^2 c_1^{2(s-u)} c_2^{2u}
     = (-1)^s \binom{2s}{s} (c_1^2 + c_2^2)^s \, P_s\!\left(\frac{c_1^2 - c_2^2}{c_1^2 + c_2^2}\right),
     ~~~
     *where $P_s(\xi) = \sum_{u=0}^s \binom{s}{u}^2 \bigl(\frac{\xi - 1}{2}\bigr)^u \bigl(\frac{\xi + 1}{2}\bigr)^{s - u}$ is the degree-$s$ Legendre polynomial. Consequently:*
     - *(a) **Universal every-$N$ real ceiling:** For **every** real pair $(c_1, c_2) \in \mathbb{R}^2 \setminus \{(0, 0)\}$ and **every** integer $N \ge 1$, $\#\{0 \le i < N : [X^0] P^i = 0\} \le \lfloor 3N / 4 \rfloor$.*
     - *(b) **Sharp rational jump (`3/4` vs. `1/2`):** For **every** $(c_1, c_2) \in (\mathbb{Q} \setminus \{0\})^2$ with $|c_1| \ne |c_2|$, $[X^0] P^{2s} \ne 0$ holds for **every** $s \ge 0$ (`0` even zeros!), so $\#\{0 \le i < N : [X^0] P^i = 0\} = \lfloor N / 2 \rfloor$ and $\rho(P) = 1/2$; whereas for $|c_1| = |c_2|$, $[X^0] P^i = 0 \iff 4 \nmid i$, giving $\#\{0 \le i < N : [X^0] P^i = 0\} = \lfloor 3N / 4 \rfloor$ and $\rho(P) = 3/4$.*
3. **2-coefficient coupled single-scale family:** *Let $h(Z) = c_1(Z^{L_1} + (-1)^{L_1} Z^{-L_1}) + c_2(Z^{L_2} + (-1)^{L_2} Z^{-L_2}) \in \mathbb{Z}[Z, Z^{-1}]^\tau$ ($1 \le L_1 < L_2$, $c_1, c_2 \in \mathbb{Z} \setminus \{0\}$). If $L_1 \equiv L_2 \pmod 2$, then $[Z^0] h^{2s} \ne 0$ for all $s \ge 0$, so $\#\{0 \le i < N : [Z^0] h^i = 0\} \le \lfloor N / 2 \rfloor$ and $\bar{\rho}(h) \le 1/2$. If $L_1 \not\equiv L_2 \pmod 2$, then $g := \gcd(L_1, L_2)$ is odd; writing $\{L_1 / g, L_2 / g\} = \{p, q\}$ with $p \ge 1$ odd, $q \ge 2$ even, $\gcd(p, q) = 1$, and $\tilde{h}(W) = c_1(W^p - W^{-p}) + c_2(W^q + W^{-q})$ ($[Z^0] h^i = [W^0] \tilde{h}^i$):*
   - *(a) **Exact resonance onset and short/medium-horizon ceiling:** No even power $2s < 2(p + q)$ receives any cross-resonance (its constant term equals the decoupled value of part (2)), while the **first** odd cross-resonance occurs at $i = p + q$ with $[W^0] \tilde{h}^{p+q} = 2 \binom{p+q}{q} c_1^q c_2^p \ne 0$. Hence $\#\{0 \le i < N : [Z^0] h^i = 0\} \le \lfloor 3N / 4 \rfloor$ for every $1 \le N \le 2(p + q)$ (strictly $< \lfloor 3N / 4 \rfloor$ at $N = p + q + 1$ when $|c_1| = |c_2|$).*
   - *(b) **Fixed-$(p, q)$ asymptotic half-plane collapse:** For fixed $(p, q)$ as $N \to \infty$, $\bar{\rho}(h) = 0$ whenever $|c_1| \ne |c_2|$, and $\bar{\rho}(h) \le 1/4$ whenever $|c_1| = |c_2|$.*

**Proof.**
(1) Substituting $W = Z^{L_1}$ gives $[W^0]\bigl(c_1(W \pm W^{-1})\bigr)^i$, which vanishes for odd $i$ and equals $(\pm 1)^s c_1^{2s} \binom{2s}{s} \ne 0$ for $i = 2s$.

(2) Because $\det(v_1, v_2) \ne 0$, the endomorphism $\theta \mapsto (v_1 \cdot \theta, v_2 \cdot \theta)$ of $\mathbb{T}^2$ is surjective with finite kernel of cardinality $|\det(v_1, v_2)|$, pushing Haar measure on $\mathbb{T}^2$ forward to Haar measure on $\mathbb{T}^2$. Thus $[X^0] P^i = [U^0 V^0]\bigl(c_1(U \pm U^{-1}) + c_2(V \pm V^{-1})\bigr)^i$. When both parities agree, $P$ on $\mathbb{T}^2$ is either $2(c_1\cos\phi_1 + c_2\cos\phi_2) \in \mathbb{R}$ or $2i(c_1\sin\phi_1 + c_2\sin\phi_2) \in i\mathbb{R}$, so all odd moments vanish and $(-1)^{(\epsilon \cdot v_1)s}[X^0]P^{2s} > 0$. When $\epsilon \cdot v_1$ is odd and $\epsilon \cdot v_2$ is even, $P(-U, -V) = -P(U, V)$ kills all odd moments, and for $i = 2s$,

~~~math
[U^0 V^0] P^{2s}
= \sum_{u=0}^s \binom{2s}{2u} c_1^{2(s-u)} (-1)^{s-u} \binom{2s - 2u}{s - u} c_2^{2u} \binom{2u}{u}
= (-1)^s \binom{2s}{s} \sum_{u=0}^s (-1)^u \binom{s}{u}^2 c_1^{2(s-u)} c_2^{2u}.
~~~

Setting $\xi = (c_1^2 - c_2^2)/(c_1^2 + c_2^2)$ gives $(\xi - 1)/2 = -c_2^2/(c_1^2 + c_2^2)$ and $(\xi + 1)/2 = c_1^2/(c_1^2 + c_2^2)$, matching Murphy's expansion of $P_s(\xi)$. For (2a), if $c_1 = 0$ or $c_2 = 0$, part (1) gives $\lfloor N/2 \rfloor \le \lfloor 3N/4 \rfloor$ zeros; otherwise $\xi \in (-1, 1)$, and the three-term recurrence $(s + 1)P_{s+1}(\xi) = (2s + 1)\xi P_s(\xi) - s P_{s-1}(\xi)$ with $P_0(\xi) = 1$ prevents any two consecutive integers $s, s + 1 \ge 0$ from both satisfying $P_s(\xi) = 0$. Among the $\lceil N/2 \rceil$ even indices $0 \le 2s < N$, $s = 0$ is nonzero ($P_0 = 1$) and at most $\lceil (\lceil N/2 \rceil - 1)/2 \rceil$ of $1 \le s \le \lceil N/2 \rceil - 1$ can vanish; checking $N = 4a + r$ ($r \in \{0, 1, 2, 3\}$) gives $\lfloor N/2 \rfloor + \lceil (\lceil N/2 \rceil - 1)/2 \rceil = \lfloor 3N/4 \rfloor$. For (2b), factor out $c_1^{2s}$ and set $t := (c_2 / c_1)^2 \in \mathbb{Q}_{>0}$ in $F_s(t) := \sum_{u=0}^s (-1)^u \binom{s}{u}^2 t^u \in \mathbb{Z}[t]$. Because $F_s(t)$ has leading coefficient $(-1)^s \in \{\pm 1\}$ and constant term $+1$, the Rational Root Theorem implies that every rational root of $F_s(t) = 0$ lies in $\{\pm 1\}$; since $t > 0$, $F_s(t) = 0 \implies t = 1 \iff |c_1| = |c_2|$, where $F_s(1) = [v^s](1 - v^2)^s$ vanishes iff $s$ is odd.

(3) If $L_1 \equiv L_2 \pmod 2$, $h(e^{i\theta})$ is purely real or purely imaginary, so $(-1)^{L_1 s}[Z^0] h^{2s} = \int_{\mathbb{T}} |h(e^{i\theta})|^{2s} d\theta \ge 1$. For $L_1 \not\equiv L_2 \pmod 2$, expanding $\tilde{h}(W)^i$ chooses $a_+, a_-, b_+, b_- \ge 0$ summing to $i$ with $(a_+ - a_-) p + (b_+ - b_-) q = 0$. Since $\gcd(p, q) = 1$, $(a_+ - a_-, b_+ - b_-) = k(q, -p)$ for $k \in \mathbb{Z}$, and $i \equiv k(q - p) \equiv k \pmod 2$ (as $q - p$ is odd).
- For even $i = 2s$, $k$ is even; any $k \ne 0$ has $|k| \ge 2$, requiring $i \ge |a_+ - a_-| + |b_+ - b_-| = |k|(p + q) \ge 2(p + q)$. Thus for all $2s < 2(p + q)$ only $k = 0$ contributes, identical to (2).
- For odd $i$, $k$ is odd ($|k| \ge 1$), requiring $i \ge p + q$. At $i = p + q$, only $(a_+, a_-, b_+, b_-) \in \{(q, 0, 0, p), (0, q, p, 0)\}$ contribute; because $q$ is even, $(-c_1)^q = +c_1^q$, so both terms have the **same** sign and sum to $2 \binom{p+q}{q} c_1^q c_2^p \ne 0$. Combining $\le \lfloor N/2 \rfloor$ odd zeros with the decoupled even bound of (2a) gives $\le \lfloor 3N/4 \rfloor$ zeros for all $N \le 2(p + q)$.

For (3b), on $\mathbb{T}^1$, $|\tilde{h}(e^{i\theta})|^2 = 4 c_2^2 \cos^2(q\theta) + 4 c_1^2 \sin^2(p\theta) \le M_*^2 := 4(c_1^2 + c_2^2)$. Equality requires $|\sin(p\theta)| = 1$ and $|\cos(q\theta)| = 1$, i.e. $\theta = \frac{2l + 1}{2p}\pi$ and $q\theta = \frac{(q/2)(2l + 1)}{p}\pi \in \pi\mathbb{Z}$. Since $\gcd(p, q/2) = 1$, $p \mid (2l + 1)$, so $2l + 1 = m p$ with $m$ **odd**! Modulo $2\pi$, $\theta = \frac{m\pi}{2} \equiv \pm \frac{\pi}{2} \pmod{2\pi}$ (**only two points** on $\mathbb{T}^1$!), at both of which $\cos(q(\pm \pi/2)) = (-1)^{q/2} =: \sigma_0$ takes **only one sign**, whereas $\sin(p(\pm \pi/2)) = \pm (-1)^{(p-1)/2}$ takes both signs. Thus $|\tilde{h}|$ attains $M_*$ exclusively at $\theta_* \in \{\pi/2, -\pi/2\}$ with conjugate values $z_\pm = 2 \sigma_0 c_2 \pm 2 i c_1 = M_* e^{\pm i\psi_0}$ ($\cos\psi_0 = \sigma_0 c_2 / \sqrt{c_1^2 + c_2^2} \ne 0$). At $\theta_* = \pm \pi/2$, $\tilde{h}'(\theta_*) = -2 c_2 q \sin(\pm q\pi/2) + 2 i c_1 p \cos(\pm p\pi/2) = 0$ (as $q$ is even and $p$ is odd), and $-\log(\tilde{h}(\pm\pi/2 + u)/z_\pm) = \frac{c_2 q^2 \sigma_0 \pm i c_1 p^2 (-1)^{(p-1)/2}}{z_\pm} u^2 + O(u^3)$ has real coefficient $\frac{2(c_2^2 q^2 + c_1^2 p^2)}{M_*^2} > 0$. By Lemma 2(2), $[W^0]\tilde{h}^k = C_* k^{-1/2} M_*^k (\cos(k\psi_0 + \theta_0) + O(k^{-1}))$. Observe that $\cos(2\psi_0) = \frac{c_2^2 - c_1^2}{c_1^2 + c_2^2} \in \mathbb{Q} \cap (-1, 1)$:
- If $|c_1| \ne |c_2|$, $\cos(2\psi_0) \ne 0$ and $\cos(2\psi_0) = \pm 1/2 \iff c_2^2 = 3 c_1^2$ or $3 c_2^2 = c_1^2$ (impossible for $c_1, c_2 \in \mathbb{Z} \setminus \{0\}$), so Lemma 1 gives $2\psi_0 / \pi \notin \mathbb{Q} \implies \psi_0 / \pi \notin \mathbb{Q}$, and Lemma 2(1) gives $\bar{\rho}(h) = 0$.
- If $|c_1| = |c_2|$, $\psi_0 \in \{\pm \pi/4, \pm 3\pi/4\}$, so $\psi_0 / \pi$ has reduced denominator $q_0 = 4$ and Lemma 2(1) gives $\bar{\rho}(h) \le 1/4$. $\square$

### 2.2 Complete 3-coefficient derivations across 3-scale ($1+1+1$) and 2-scale ($2+1$) partitions

**Theorem 2 (`Paper proof` · Complete classification of 3-coefficient decoupled and two-scale trace families).**

1. **3-coefficient decoupled ($1+1+1$ scales):** *Let $P(X_1, X_2, X_3) = \sum_{j=1}^3 c_j(X_j + (-1)^{\epsilon_j} X_j^{-1})$ with $c_1, c_2, c_3 \in \mathbb{Z} \setminus \{0\}$ and $\epsilon_j \in \{0, 1\}$. Then **$\rho(P) = 1/2$ for every choice of $(\epsilon_1, \epsilon_2, \epsilon_3)$ and every $(c_1, c_2, c_3) \in (\mathbb{Z} \setminus \{0\})^3$**.*
2. **3-coefficient two-scale ($2+1$) with same-parity coupled pair:** *Let $P(X, Y) = c_1(X^a - X^{-a}) + c_3(X^b - X^{-b}) + c_2(Y + Y^{-1})$ ($1 \le a < b$ odd, $c_1, c_2, c_3 \in \mathbb{R} \setminus \{0\}$; swapping the parities of $X$ and $Y$ multiplies $P(e^{i\theta}, e^{i\phi})$ by $\pm i$ and leaves the zero set of $[X^0 Y^0] P^k$ unchanged). All odd powers vanish, and whenever $[X^0 Y^0] P^2 = 2(c_2^2 - c_1^2 - c_3^2) = 0$, the fourth constant term is strictly negative over $\mathbb{R}$:*
   ~~~math
   [X^0 Y^0] P^4 = \begin{cases}
   -\left(\dfrac{32}{3} c_1^4 + \dfrac{4}{3} c_1^2 (c_1 + 3 c_3)^2 + 12 c_3^4\right) < 0 & \text{if } b = 3a, \\[8pt]
   -12\bigl(c_1^4 + c_1^2 c_3^2 + c_3^4\bigr) < 0 & \text{if } b \ne 3a
   \end{cases}
   ~~~
   *(with $(c_1 - 3 c_3)^2$ in place of $(c_1 + 3 c_3)^2$ when the coupled pair is even $c_1(Y^a + Y^{-a}) + c_3(Y^{3a} + Y^{-3a})$). Moreover, for all integer coefficients $c_1, c_2, c_3 \in \mathbb{Z} \setminus \{0\}$, $\bar{\rho}(P) \le 3/4$ by Theorem 3(2) below.*
3. **3-coefficient two-scale ($2+1$) with mixed-parity coupled pair:** *Let $P(X, Y) = c_1(X^p - X^{-p}) + c_2(X^q + X^{-q}) + c_3(Y + (-1)^\epsilon Y^{-1})$ with $p \ge 1$ odd, $q \ge 2$ even, $\gcd(p, q) = 1$, $\epsilon \in \{0, 1\}$, and $c_1, c_2, c_3 \in \mathbb{Z} \setminus \{0\}$. Then $\bar{\rho}(P) = 0$ if $(|c_2| + |c_3| \ne |c_1|$ when $\epsilon = 0$, or $|c_1| + |c_3| \ne |c_2|$ when $\epsilon = 1)$, and $\bar{\rho}(P) \le 1/4$ otherwise.*

**Proof.**
(1) If $\epsilon_1 = \epsilon_2 = \epsilon_3$, all odd moments vanish and all even moments are nonzero, giving $\rho(P) = 1/2$. Otherwise two modes share one parity and the third has opposite parity; multiplying by $i$ on $\mathbb{T}^3$ if needed (which multiplies $\mathbb{E}[Z^k]$ by $i^k$ without changing zeros) and shifting $\theta_u \mapsto \theta_u + \pi$ or $\phi_1 \mapsto -\phi_1$ to make amplitudes positive reduces to $Z = 2 a_1 \cos\theta_1 + 2 a_2 \cos\theta_2 + 2 i b_1 \sin\phi_1$ with $a_1, a_2, b_1 \in \mathbb{Z}_{\ge 1}$. Theorem 3(1) below with $(r, s) = (2, 1)$ (so $r - s = 1 \not\equiv 0 \pmod 4$) proves $\rho(P) = 1/2$ for every $(a_1, a_2, b_1) \in \mathbb{Z}_{\ge 1}^3$.

(2) Write $P(e^{i\theta}, e^{i\phi}) = A(\phi) + i B(\theta)$ with $A(\phi) = 2 c_2 \cos\phi$ and $B(\theta) = 2 c_1 \sin(a\theta) + 2 c_3 \sin(b\theta)$. By independence, $\mathbb{E}[A^2] = 2 c_2^2$, $\mathbb{E}[B^2] = 2(c_1^2 + c_3^2)$, and $\mathbb{E}[A^4] = 6 c_2^4$. Under $c_2^2 = c_1^2 + c_3^2$, $\mathbb{E}[A^4] - 6\mathbb{E}[A^2]\mathbb{E}[B^2] = -18(c_1^2 + c_3^2)^2$. Expanding $B(\theta)^4 = -(c_1(e^{ia\theta} - e^{-ia\theta}) + c_3(e^{ib\theta} - e^{-ib\theta}))^4$ with $1 \le a < b$ odd: the $(4, 0)$, $(2, 2)$, and $(0, 4)$ binomial terms have constant terms $6 c_1^4$, $24 c_1^2 c_3^2$, and $6 c_3^4$; the $(1, 3)$ term $3 b \pm a = 0$ is impossible since $3b > b > a$; and the $(3, 1)$ term $3a - b = 0$ occurs iff $b = 3a$, contributing $\binom{4}{1} c_1^3 c_3 (-1 - 1) = -8 c_1^3 c_3$ (or $+8 c_1^3 c_3$ for cosines). Adding $-18(c_1^2 + c_3^2)^2 + (6 c_1^4 + 24 c_1^2 c_3^2 + 6 c_3^4 - 8\mathbf{1}_{b=3a} c_1^3 c_3)$ yields the exact displayed formulas.

(3) Suppose $\epsilon = 0$ (the case $\epsilon = 1$ is identical by exchanging the real and imaginary groupings). On $\mathbb{T}^2$, $|P(e^{i\theta}, e^{i\phi})|^2 = (2 c_2 \cos(q\theta) + 2 c_3 \cos\phi)^2 + (2 c_1 \sin(p\theta))^2 \le 4((|c_2| + |c_3|)^2 + c_1^2) =: M_*^2$. Equality requires $|\sin(p\theta)| = 1$, $|\cos(q\theta)| = 1$, $|\cos\phi| = 1$, and $\mathrm{sgn}(c_2 \cos(q\theta)) = \mathrm{sgn}(c_3 \cos\phi)$. As shown in Theorem 1(3b), $|\sin(p\theta)| = |\cos(q\theta)| = 1$ holds exclusively at $\theta_* \in \{\pm \pi/2\}$ where $\cos(q\theta_*) = (-1)^{q/2} = \sigma_0$ has **fixed sign**. Hence $\cos\phi_* = \mathrm{sgn}(\sigma_0 c_2 c_3)$ is uniquely forced ($\phi_* = 0$ or $\pi$), confining global maximizers to **two** nondegenerate stationary points $(\pm \pi/2, \phi_*)$ with conjugate values $\mathrm{sgn}(\sigma_0 c_2) \cdot 2(|c_2| + |c_3|) \pm 2 i c_1 = M_* e^{\pm i\psi_0}$. Applying Lemmas 1 and 2 gives $\bar{\rho}(P) = 0$ when $|c_2| + |c_3| \ne |c_1|$ and $\bar{\rho}(P) \le 1/4$ when $|c_2| + |c_3| = |c_1|$. $\square$

---

## 3. Exclusion of Substantially Larger Families Past `3/4`

### 3.1 Arbitrary-amplitude $(r + s)$-mode decoupled sums and arbitrary-degree $1+1$ separable polynomials

`GF-715` §E4 noted explicitly that its $3/4$ ceiling proof for $P = \sum_j W_j X_j$ relied on pairwise amplitude matching and did not settle arbitrary unmatched amplitudes. The following theorem resolves arbitrary unmatched amplitudes completely and extends to arbitrary-degree separable $1+1$ polynomials.

**Theorem 3 (`Paper proof` · Unmatched-amplitude $(r + s)$-mode ceiling and general $1+1$ separable ceiling).**

1. **Arbitrary unmatched $(r + s)$-mode decoupled sum:** *For any integers $r, s \ge 1$ and any nonzero integers $a_1, \dots, a_r, b_1, \dots, b_s \in \mathbb{Z} \setminus \{0\}$, let*
   ~~~math
   P(X, Y) = \sum_{u=1}^r a_u (Y_u + Y_u^{-1}) + \sum_{v=1}^s b_v (X_v - X_v^{-1}) \in \mathbb{Z}[X_1^{\pm 1}, \dots, X_s^{\pm 1}, Y_1^{\pm 1}, \dots, Y_r^{\pm 1}]^{\tau_\epsilon}.
   ~~~
   *Put $A_{\max} = 2 \sum_{u=1}^r |a_u|$ and $B_{\max} = 2 \sum_{v=1}^s |b_v|$. Then:*
   - *If $A_{\max} \ne B_{\max}$, the density of even zeros is $0$ and **$\rho(P) = 1/2$**.*
   - *If $A_{\max} = B_{\max}$ and $r \not\equiv s \pmod 4$, only **finitely many** even powers $[X^0 Y^0] P^{2m}$ vanish and **$\rho(P) = 1/2$**.*
   - *If $A_{\max} = B_{\max}$ and $r - s = 4q$ ($q \in \mathbb{Z}$), at most **finitely many** even powers with $m \equiv q \pmod 2$ ($2m \equiv 2q \pmod 4$) vanish, so **$\bar{\rho}(P) \le 3/4$** in all cases.*
2. **Arbitrary-degree $1+1$ separable family:** *Let $P(X, Y) = E_1(Y) + O_1(X) \in \mathbb{Z}[X^{\pm 1}, Y^{\pm 1}]^{\tau_{(1, 0)}}$, where $E_1(Y) = c_0 + \sum_{l=1}^{D_1} a_l(Y^l + Y^{-l})$ is nonconstant (or nonzero) symmetric and $O_1(X) = \sum_{j=1}^{D_2} b_j(X^{2j-1} - X^{-(2j-1)})$ is nonzero odd-exponent antisymmetric. Then **$\bar{\rho}(P) \le 3/4$ unconditionally** for all degrees $D_1, D_2 \ge 1$ and all integer coefficients.*

**Proof.**
(1) Shifting $\phi_u \mapsto \phi_u + \pi$ when $a_u < 0$ and $\theta_v \mapsto -\theta_v$ when $b_v < 0$ preserves Haar measure, assuming $a_u, b_v \ge 1$. On $\mathbb{T}^{r+s}$, $Z(\theta, \phi) = \sum_{u=1}^r 2 a_u \cos\phi_u + i \sum_{v=1}^s 2 b_v \sin\theta_v$ satisfies $Z(\theta + \pi\mathbf{1}, \phi + \pi\mathbf{1}) = -Z(\theta, \phi)$, so all odd moments vanish. Its modulus $|Z| \le M_* := \sqrt{A_{\max}^2 + B_{\max}^2}$ achieves equality exclusively at the $4$ points $(\phi, \theta) \in \{\mathbf{0}, \pi\mathbf{1}\} \times \{\frac{\pi}{2}\mathbf{1}, -\frac{\pi}{2}\mathbf{1}\}$, where $\nabla Z = \vec{0}$. At $(\mathbf{0}, +\frac{\pi}{2}\mathbf{1})$, $Z = z_+ := A_{\max} + i B_{\max} = M_* e^{i\gamma_0}$ ($\gamma_0 = \arctan(B_{\max}/A_{\max}) \in (0, \pi/2)$) and $-\log(Z(\frac{\pi}{2}\mathbf{1} + \psi, \phi)/z_+) = \frac{1}{z_+}\bigl(\sum_{u=1}^r a_u \phi_u^2 + i \sum_{v=1}^s b_v \psi_v^2\bigr) + O(\|(\phi, \psi)\|^4)$, whose diagonal Hessian $2 Q$ has $\mathrm{Re}(2 a_u / z_+) = 2 a_u A_{\max}/M_*^2 > 0$, $\mathrm{Re}(2 i b_v / z_+) = 2 b_v B_{\max}/M_*^2 > 0$, and

~~~math
\frac{1}{\sqrt{\det(2 Q)}} = \frac{z_+^{(r+s)/2} e^{-i s \pi / 4}}{2^{(r+s)/2} \sqrt{\prod_{u=1}^r a_u \prod_{v=1}^s b_v}}.
~~~

For even $k = 2m$, $(\pi\mathbf{1}, -\frac{\pi}{2}\mathbf{1})$ gives $(-z_+)^{2m} = z_+^{2m}$ with the identical determinant, while the other two maximizers give complex conjugates. Lemma 2(2) yields

~~~math
[X^0 Y^0] P^{2m}
= \frac{4 \, M_*^{2m + (r+s)/2}}{(8\pi m)^{(r+s)/2} \sqrt{\prod_{u=1}^r a_u \prod_{v=1}^s b_v}}
\left( \cos\!\left(\left(2m + \frac{r + s}{2}\right)\gamma_0 - \frac{s \pi}{4}\right) + O(m^{-1}) \right).
~~~

- If $A_{\max} \ne B_{\max}$, then $\cos(2\gamma_0) = \frac{A_{\max}^2 - B_{\max}^2}{A_{\max}^2 + B_{\max}^2} \in (\mathbb{Q} \cap (-1, 1)) \setminus \{0\}$, and $\cos(2\gamma_0) = \pm 1/2 \iff A_{\max}^2 = 3 B_{\max}^2$ or $3 A_{\max}^2 = B_{\max}^2$ (impossible for $A_{\max}, B_{\max} \in \mathbb{Z}_{\ge 1}$). By Lemma 1, $2\gamma_0 / \pi \notin \mathbb{Q}$; Lemma 2(1) gives zero density of even zeros, hence $\rho(P) = 1/2$.
- If $A_{\max} = B_{\max}$, then $\gamma_0 = \pi/4$ and the phase is $\Theta_m = \frac{m\pi}{2} + \frac{(r - s)\pi}{8}$. When $4 \nmid (r - s)$, $|\cos\Theta_m| \ge \sin(\pi/8) > 0.382$ for **every** $m \ge 1$, so $[X^0 Y^0]P^{2m} \ne 0$ for all large $m$ and $\rho(P) = 1/2$. When $r - s = 4q$, $\Theta_m = \frac{(m + q)\pi}{2}$ has $|\cos\Theta_m| = 1$ for every $m \equiv q \pmod 2$, so at most finitely many indices in $2m \equiv 2q \pmod 4$ vanish, proving $\bar{\rho}(P) \le 3/4$.

(2) On $\mathbb{T}^2$, $P(e^{i\theta}, e^{i\phi}) = A(\phi) + i B(\theta)$ where $A(\phi) = E_1(e^{i\phi}) \in \mathbb{R}$ has $A_{\max} := \max_\phi |A(\phi)| > 0$ and $B(\theta) = -i O_1(e^{i\theta}) \in \mathbb{R}$ satisfies $B(\theta + \pi) = -B(\theta)$ with $B_{\max} := \max_\theta |B(\theta)| > 0$. Every 1D real trigonometric polynomial attains $\pm A_{\max}$ (resp. $\pm B_{\max}$) at finitely many points; let $2p_* \ge 2$ be the maximal vanishing order of $A_{\max} - |A(\phi)|$ across $|A(\phi_0)| = A_{\max}$ ($A(\phi_0 + u) = \sigma_A A_{\max}(1 - \alpha_{\phi_0} u^{2p_*} + O(u^{2p_*+1}))$, $\alpha_{\phi_0} > 0$), and let $2q_* \ge 2$ be the maximal vanishing order of $B_{\max} - |B(\theta)|$ across $|B(\theta_0)| = B_{\max}$ (by $B(\theta + \pi) = -B(\theta)$, $+B_{\max}$ and $-B_{\max}$ have identical maximal flatness $2q_*$ and equal positive weight sums $\sum_{B(\theta_0) = +B_{\max}} \beta_{\theta_0}^{-1/(2q_*)} = \sum_{B(\theta_0) = -B_{\max}} \beta_{\theta_0}^{-1/(2q_*)} > 0$). For even $k = 2m$, because $(-A_{\max} \pm i B_{\max})^{2m} = (+A_{\max} \mp i B_{\max})^{2m}$ and $\int_{-\infty}^\infty e^{-\lambda u^{2p}} du = \frac{\Gamma(1/(2p))}{p} \lambda^{-1/(2p)}$ ($\mathrm{Re}\,\lambda > 0$), all dominant maxima of $|A|$ (whether $+A_{\max}$, $-A_{\max}$, or both) add positively without cancellation, while sub-maximal orders $p < p_*$ or $q < q_*$ are smaller by $O(m^{-\eta_0})$ ($\eta_0 \ge \frac{1}{2(p_*-1)} - \frac{1}{2p_*} > 0$):

~~~math
[X^0 Y^0] P^{2m}
= C_* \, m^{-\frac{1}{2p_*} - \frac{1}{2q_*}} M_*^{2m}
\left( \cos\!\left(\left(2m + \frac{1}{2p_*} + \frac{1}{2q_*}\right)\gamma_0 - \frac{\pi}{4 q_*}\right) + O\bigl(m^{-\eta_*}\bigr) \right),
~~~

with $C_* > 0$, $\eta_* > 0$, and $\gamma_0 = \arctan(B_{\max}/A_{\max}) \in (0, \pi/2)$. Since $0 < 2\gamma_0 / \pi < 1$, either $2\gamma_0 / \pi \notin \mathbb{Q}$ (even-zero density $0$ by Lemma 2(1)) or $2\gamma_0 / \pi = a / b \in \mathbb{Q} \cap (0, 1)$ with $\gcd(a, b) = 1$ and **$b \ge 2$** (even-zero upper density $\le \frac{1}{2b} \le \frac{1}{4}$ by Lemma 2(1)). Because the upper density of odd indices in $\mathbb{N}$ is trivially $\le 1/2$, $\bar{\rho}(P) \le 1/2 + 1/4 = 3/4$ unconditionally. *(Remark: For general $(d_1, d_2)$-dimensional separable $P(\vec{X}, \vec{Y}) = E_1(\vec{Y}) + O_1(\vec{X})$, the identical argument gives $\bar{\rho}(P) \le 3/4$ once the pushforward measures of $|A|/A_{\max}$ and $|B|/B_{\max}$ near $1$ use standard real-analytic singular volume asymptotics $C \delta^\alpha (\log(1/\delta))^\beta$.)* $\square$

### 3.2 Parseval / Sidon autocorrelation decomposition and multiplicative $\tau$-autocorrelation ceiling

**Theorem 4 (`Paper proof` · Parseval/Sidon autocorrelation obstruction and multiplicative $\tau$-autocorrelation ceiling $\le 1/2$).**

1. **Exact Parseval autocorrelation decomposition and single-variable Sidon fourth-moment barrier:** *Decompose any $P \in \mathbb{Z}[X_1^{\pm 1}, \dots, X_d^{\pm 1}]^{\tau_\epsilon}$ and its $s$-th power $P(X)^s = E_s(X) + O_s(X)$ into $\epsilon$-even modes $E_s$ ($E_s(e^{i\theta}) \in \mathbb{R}$) and $\epsilon$-odd modes $O_s$ ($O_s(e^{i\theta}) \in i\mathbb{R}$), with $\ell^2$ norms $\|E_s\|_2^2 = \sum_a |[X^a] E_s|^2$, $\|O_s\|_2^2 = \sum_b |[X^b] O_s|^2$. Then for every $s \ge 1$,*
   ~~~math
   [X^0] P(X)^{2s} = \|E_s\|_2^2 - \|O_s\|_2^2,
   \qquad
   [X^0] P(X)^4 = \|E_1^2 + O_1^2\|_2^2 - 4 \|E_1 O_1\|_2^2.
   ~~~
   *In particular, in **one** variable $Z$ ($d = 1$), let $P(Z) = \sum_{j=1}^r a_j(Z^{m_j} + Z^{-m_j}) + \sum_{l=1}^s b_l(Z^{n_l} - Z^{-n_l}) \in \mathbb{Z}[Z, Z^{-1}]^\tau$ ($0 < m_1 < \dots < m_r$ even, $0 < n_1 < \dots < n_s$ odd, $a_j, b_l \in \mathbb{Z} \setminus \{0\}$). If $\{m_1, \dots, m_r\}$ and $\{n_1, \dots, n_s\}$ are $B_2$ (Sidon) sets and $(m_j - m_{j'}) \ne \pm (n_l - n_{l'})$, $(m_j + m_{j'}) \ne (n_l + n_{l'})$ for all $(j, j') \ne \text{diag}$ and $(l, l')$, then $[Z^0] P^2 = 0 \implies [Z^0] P^4 = -6\bigl(\sum_{j=1}^r a_j^4 + \sum_{l=1}^s b_l^4\bigr) < 0$ without needing geometric $2ND$ scale separation.*
2. **Multiplicative $\tau$-autocorrelation identity and 2-coefficient Legendre collapse:** *For any $G(X) \in \mathbb{Z}[X_1^{\pm 1}, \dots, X_d^{\pm 1}]$, $F(X) := G(X) \, G(\tau_\epsilon(X))$ lies in $\mathbb{Z}[X^{\pm 1}]^{\tau_\epsilon}$, and writing $G(X)^k = \sum_\alpha B_{k, \alpha} X^\alpha$ gives $[X^0] F(X)^k = \sum_\alpha (-1)^{\epsilon \cdot \alpha} B_{k, \alpha}^2$ for all $k \ge 1$. For a 2-coefficient factor $G(Z) = a_0 + a_1 Z^m$ ($a_0, a_1 \in \mathbb{Z} \setminus \{0\}$, $m \ge 1$), if $m$ is even then $[Z^0] F^k > 0$ for all $k \ge 0$ ($\rho(F) = 0$); if $m$ is odd, then for **every** $k \ge 0$,*
   ~~~math
   [Z^0] F(Z)^k
   = \sum_{u=0}^k (-1)^u \binom{k}{u}^2 a_0^{2(k-u)} a_1^{2u}
   = (a_0^2 + a_1^2)^k \, P_k\!\left(\frac{a_0^2 - a_1^2}{a_0^2 + a_1^2}\right),
   ~~~
   *so **$\rho(F) = 0$** (`[Z^0] F^k != 0` for **every** $k \ge 0$!) whenever $|a_0| \ne |a_1|$, and **$\rho(F) = 1/2$** whenever $|a_0| = |a_1|$.*
3. **General $(r + s + 1)$-coefficient linear-factor $\tau$-autocorrelation ceiling $\le 1/2$:** *For any $r \ge 1, s \ge 0$ and any $a_0, b_1, \dots, b_r, c_1, \dots, c_s \in \mathbb{Z} \setminus \{0\}$, let*
   ~~~math
   G(X, Y) = a_0 + \sum_{u=1}^r b_u X_u + \sum_{v=1}^s c_v Y_v,
   \qquad
   F(X, Y) := G(X, Y) \, G(-X^{-1}, Y^{-1}) \in \mathbb{Z}[X_1^{\pm 1}, \dots, X_r^{\pm 1}, Y_1^{\pm 1}, \dots, Y_s^{\pm 1}]^{\tau_\epsilon}.
   ~~~
   *Put $A := |a_0| + \sum_{v=1}^s |c_v|$ and $B := \sum_{u=1}^r |b_u|$. Then **$\rho(F) = 0$** whenever $A \ne B$, and **$\bar{\rho}(F) \le 1/2$** whenever $A = B$ (in particular $\bar{\rho}(F) \le 1/2 < 3/4$ universally).*

**Proof.**
(1) Since $\tau_\epsilon(P^s) = P^s$, $E_s(e^{i\theta}) =: A_s(\theta) \in \mathbb{R}$ and $O_s(e^{i\theta}) =: i B_s(\theta) \in i\mathbb{R}$ satisfy $\int_{\mathbb{T}^d} A_s B_s \, d\theta = 0$ (as $A_s(\theta + \pi\epsilon) = A_s(\theta)$ while $B_s(\theta + \pi\epsilon) = -B_s(\theta)$). Hence $[X^0] P^{2s} = \int_{\mathbb{T}^d} (A_s + i B_s)^2 d\theta = \int (A_s^2 - B_s^2) d\theta = \|E_s\|_2^2 - \|O_s\|_2^2$ by Parseval; at $s = 2$, $E_2 = E_1^2 + O_1^2$ and $O_2 = 2 E_1 O_1$. Under the stated Sidon and non-collision conditions on $\{m_j\}$ and $\{n_l\}$, $\mathbb{E}[A_1^4] = 12(\sum a_j^2)^2 - 6\sum a_j^4$, $\mathbb{E}[B_1^4] = 12(\sum b_l^2)^2 - 6\sum b_l^4$, and $\mathbb{E}[A_1^2 B_1^2] = 4(\sum a_j^2)(\sum b_l^2)$, giving $[Z^0]P^4 = -6(\sum a_j^4 + \sum b_l^4) < 0$ when $\sum a_j^2 = \sum b_l^2$.

(2) $F(X)^k = G(X)^k G(\tau_\epsilon(X))^k$ yields $[X^0] F^k = \sum_\alpha (-1)^{\epsilon \cdot \alpha} B_{k, \alpha}^2$ immediately. For $G(Z) = a_0 + a_1 Z^m$ with $m$ odd, $G(Z)^k = \sum_{u=0}^k \binom{k}{u} a_0^{k-u} a_1^u Z^{mu}$ and $G(-Z^{-1})^k = \sum_{u=0}^k (-1)^u \binom{k}{u} a_0^{k-u} a_1^u Z^{-mu}$, giving $\sum_{u=0}^k (-1)^u \binom{k}{u}^2 a_0^{2(k-u)} a_1^{2u} = (a_0^2 + a_1^2)^k P_k(\xi)$; the Rational Root Theorem on $F_k(t) = \sum_{u=0}^k (-1)^u \binom{k}{u}^2 t^u$ (proved in Theorem 1(2b)) rules out all rational $t = a_1^2/a_0^2 \ne 1$ for every $k \ge 1$.

(3) Replacing $G$ by $\mathrm{sgn}(a_0) G$ (unchanging $F$) and flipping $X_u \mapsto \pm X_u, Y_v \mapsto \pm Y_v$ (preserving Haar measure), assume $a_0, b_u, c_v \ge 1$. On $\mathbb{T}^{r+s}$, write $w(\phi) = a_0 + \sum_{v=1}^s c_v e^{i\phi_v}$ ($|w(\phi)| \le A$, with equality iff $\phi = \mathbf{0}$ since $a_0 > 0$) and $z(\theta) = \sum_{u=1}^r b_u e^{i\theta_u}$ ($|z(\theta)| \le B$, with equality iff $\theta_1 = \dots = \theta_r$). By AM–GM and the parallelogram identity,

~~~math
\bigl|F(e^{i\theta}, e^{i\phi})\bigr|
= |w + z| \cdot |\bar{w} - \bar{z}|
= |w + z| \cdot |w - z|
\le \frac{|w + z|^2 + |w - z|^2}{2}
= |w|^2 + |z|^2
\le A^2 + B^2 =: M_*,
~~~

with equality **if and only if** $\phi = \mathbf{0}$ ($w = A$), $\theta_1 = \dots = \theta_r$ ($z = B e^{i\theta_1}$), and $|A + B e^{i\theta_1}| = |A - B e^{i\theta_1}|$ ($\mathrm{Re}(A B e^{-i\theta_1}) = 0 \iff \theta_1 = \pm \pi/2$). Thus $|F|$ attains $M_*$ exclusively at the **two** points $(\theta, \phi) = (\pm \frac{\pi}{2}\mathbf{1}, \mathbf{0})$, where $F = (A \pm i B)^2 = (A^2 - B^2) \pm 2 i A B = M_* e^{\pm i\psi_0}$. Expanding around $(\frac{\pi}{2}\mathbf{1} + u, v)$ with $z_0 = A + i B$, $\delta_\theta = \sum_u b_u u_u$, $\delta_\phi = \sum_v c_v v_v$, $Q_\theta = \frac{1}{2}\sum_u b_u u_u^2$, $Q_\phi = \frac{1}{2}\sum_v c_v v_v^2$ gives $G_+ = z_0 + (-\delta_\theta + i\delta_\phi) - (Q_\phi + i Q_\theta) + O(3)$ and $G_- = z_0 + (+\delta_\theta - i\delta_\phi) - (Q_\phi + i Q_\theta) + O(3)$, so $\nabla F = \vec{0}$ and $-\log(F/z_0^2) = \frac{2(Q_\phi + i Q_\theta)}{z_0} + \frac{(-\delta_\theta + i\delta_\phi)^2}{z_0^2} + O(3)$. Its real quadratic part equals $\frac{1}{2 M_*^2}$ times the Hessian of $M_*^2 - |F|^2$:

~~~math
M_*^2 - |F|^2
= 2(A^2 + B^2)\!\left(a_0 \sum_{v=1}^s c_v v_v^2 + \sum_{v < v'} c_v c_{v'}(v_v - v_{v'})^2 + \sum_{u < u'} b_u b_{u'}(u_u - u_{u'})^2\right)
+ 4 A^2 \Bigl(\sum_{u=1}^r b_u u_u\Bigr)^2 + O(3),
~~~

which is **strictly positive definite** on $\mathbb{R}^{r+s}$ (positive on $v$ since $a_0 > 0$, positive on $u \perp \mathbf{1}$, and positive on $u \parallel \mathbf{1}$ via $4 A^2 B^2 u_1^2$). By Lemma 2(2), $[X^0 Y^0] F^k = C_* k^{-(r+s)/2} M_*^k (\cos(k\psi_0 + \theta_0) + O(k^{-1}))$. When $A \ne B$, $\cos\psi_0 = \frac{A^2 - B^2}{A^2 + B^2} \in (\mathbb{Q} \cap (-1, 1)) \setminus \{0, \pm 1/2\}$ (as $A^2 = 3 B^2$ and $3 A^2 = B^2$ have no positive integer solutions), so Lemma 1 gives $\psi_0 / \pi \notin \mathbb{Q}$ and Lemma 2(1) gives $\rho(F) = 0$. When $A = B$, $\psi_0 = \pi/2$ ($q_0 = 2$ in Lemma 2(1)), giving $\bar{\rho}(F) \le 1/2$. $\square$

### 3.3 Exact `3/4` asymptotic ceiling and $\kappa_8 < 0$ cubic barrier for disjoint paired-block product sums

`GF-715` §E4 introduced $P_{14} = X_1 X_2 + X_3 + \dots + X_{14}$ ($X_j = U_j - U_j^{-1} + V_j + V_j^{-1}$) to cancel $[0] P_{14}^4 = 0$, verified $[0] P_{14}^{4r} \ne 0$ finitely through $4r = 32$, and noted that the finite check gave no upper bound on later zero density. We now settle the asymptotic zero density of the **entire** disjoint paired-block product algebra and prove a degree-$\le 3$ eighth-cumulant obstruction.

**Theorem 5 (`Paper proof` · Exact `3/4` density limit and $\kappa_8 < 0$ cubic barrier for disjoint paired-block products).** *Let $X_j = U_j - U_j^{-1} + V_j + V_j^{-1}$ ($1 \le j \le p$) act on $p$ disjoint variable pairs $(\epsilon = (1, 0)$ on each pair), let $S_1, \dots, S_K \subseteq \{1, \dots, p\}$ be pairwise disjoint nonempty subsets of cardinalities $d_u := |S_u| \ge 1$, and for nonzero integers $c_1, \dots, c_K \in \mathbb{Z} \setminus \{0\}$ define*

~~~math
P = \sum_{u=1}^K c_u \prod_{j \in S_u} X_j.
~~~

1. **Universal `3/4` limiting zero proportion:** *For every $k \not\equiv 0 \pmod 4$, $[0] P^k = 0$. For $k = 4r$:*
   - *If all block degrees $d_1, \dots, d_K$ have the **same** parity, then $[0] P^{4r} \ne 0$ for **all sufficiently large $r$**, so $\rho(P) = 3/4$.*
   - *If $P$ contains **both** odd-degree and even-degree blocks, put*
     ~~~math
     U := \sum_{d_u \text{ odd}} |c_u| \, 2^{(3 d_u - 1)/2} \in \mathbb{Z}_{\ge 2}, \qquad
     V := \sum_{d_u \text{ even}} |c_u| \, 2^{3 d_u / 2} \in \mathbb{Z}_{\ge 8}, \qquad
     W := U + V > U.
     ~~~
     *Then $\max_{(\mathbb{T}^2)^p} |P| = \sqrt{U^2 + W^2}$, the dominant phase $\psi_0 = \arctan(W / U)$ satisfies $\cos(4\psi_0) = \frac{U^4 - 6 U^2 W^2 + W^4}{(U^2 + W^2)^2} \in \mathbb{Q} \setminus \{-1, -1/2, 0, 1/2, 1\}$ **for every pair of integers $0 < U < W$**, hence $4\psi_0 / \pi \notin \mathbb{Q}$ and **$\rho(P) = 3/4$**.*
2. **Eighth-cumulant barrier for degree $\le 3$ block products:** *Each block $Y_u = c_u \prod_{j \in S_u} X_j$ has $\mu_4(Y_u) = c_u^4 (-12)^{d_u}$ and eighth cumulant*
   ~~~math
   \kappa_8(Y_u) := \mu_8(Y_u) - 35 \, \mu_4(Y_u)^2 = c_u^8 \bigl(420^{d_u} - 35 \cdot 144^{d_u}\bigr).
   ~~~
   *Because $420^1 - 35 \cdot 144^1 = -4{,}620 < 0$, $420^2 - 35 \cdot 144^2 = -549{,}360 < 0$, and $420^3 - 35 \cdot 144^3 = -30{,}421{,}440 < 0$, **no** disjoint block-product sum with $\max_u d_u \le 3$ can satisfy $[0] P^4 = [0] P^8 = 0$ simultaneously (`[0] P^4 = 0 => [0] P^8 = \sum_u \kappa_8(Y_u) < 0`). Cancelling both $i = 4$ and $i = 8$ requires $\max_u d_u \ge 4$ (where $420^4 - 35 \cdot 144^4 = +16{,}067{,}600{,}640 > 0$), and even then part (1) guarantees $\rho(P) = 3/4$.*

**Proof.**
(1) Expanding $P^k$ over independent blocks $Y_u$, a product $\prod_{u=1}^K \mathbb{E}[Y_u^{a_u}]$ is nonzero only if $4 \mid a_u$ for every $u$ (since $\mathbb{E}[X_j^a] = 0$ unless $4 \mid a$), forcing $4 \mid \sum_u a_u = k$. On $\mathbb{T}^2$, the image of $X_j(\theta_j, \phi_j) = 2\cos\theta_j + 2i\sin\phi_j$ is the square $[-2, 2]^2 \subset \mathbb{C}$, whose extreme points are ONLY the $4$ corners $2\sqrt{2}\,\zeta_8^{\mathrm{odd}} = \{\pm 2 \pm 2i\}$ (attained at $(\theta_j, \phi_j) \in \{0, \pi\} \times \{\pm \pi/2\}$, where $\nabla X_j = (0, 0)$). For any unit vector $e^{i\alpha} \in S^1$, $\mathrm{Re}\bigl(e^{-i\alpha} c_u \prod_{j \in S_u} X_j\bigr)$ is multilinear on $([-2, 2]^2)^{d_u}$ and vanishes nowhere on corners with $|X_j| = 2\sqrt{2}$, so its maximum is attained exclusively at corners, where $c_u \prod_{j \in S_u} X_j$ ranges independently over all $4$ elements of $|c_u|(2\sqrt{2})^{d_u} \zeta_8^{d_u} \mu_4$ ($\mu_4 = \{\pm 1, \pm i\}$):
- For odd $d_u$: $|c_u|(2\sqrt{2})^{d_u} \zeta_8^{\mathrm{odd}} = |c_u| 2^{(3d_u - 1)/2} \{\pm 1 \pm i\}$;
- For even $d_u$: $|c_u|(2\sqrt{2})^{d_u} \mu_4 = |c_u| 2^{3 d_u / 2} \{\pm 1, \pm i\}$.

If all $d_u$ are odd (resp. all even), all $K$ blocks align simultaneously along the $4$ rays $\zeta_8^{\mathrm{odd}}$ (resp. $\mu_4$), where every corner has nondegenerate positive-definite real Hessian and identical $4r$-th power phase $(\zeta_8^{\mathrm{odd}})^{4r} = (-1)^r$ (resp. $+1$); moreover, rotating all $X_{j_u}$ for one representative $j_u \in S_u$ simultaneously by the measure-preserving map $\rho(\theta, \phi) = (\phi + \pi/2, \pi/2 - \theta)$ ($X \mapsto i X$ or $-X$) shows all $4$ ray determinants are equal, so Lemma 2(2) forces $(-1)^r [0]P^{4r} > 0$ (resp. $[0]P^{4r} > 0$) for all large $r$.

If both parities occur ($U, V > 0$), $\max_{\alpha} \bigl(U(|\cos\alpha| + |\sin\alpha|) + V \max(|\cos\alpha|, |\sin\alpha|)\bigr) = \sqrt{U^2 + (U + V)^2} = \sqrt{U^2 + W^2} =: M_*$, attained exclusively when all odd-degree blocks pick a common corner ray $\pm 1 \pm i$ and all even-degree blocks pick one of its two adjacent axis rays $\pm 1$ or $\pm i$, yielding the $8$ maximum-modulus values $\{\zeta_4^q(U \pm i W) : q \in \{0, 1, 2, 3\}\} = M_* \{\zeta_4^q e^{\pm i\psi_0}\}$. Every maximizing corner has $\nabla P = \vec{0}$ and strictly positive-definite real Hessian (as each coordinate moves inward along $[-2, 2]^2$ quadratically and increases the angle between nonzero blocks), and $\zeta_4$-equivariance equates the Gaussian determinants across $q \in \{0, 1, 2, 3\}$. Hence Lemma 2(2) gives $[0] P^{4r} = C_* r^{-d/2} M_*^{4r}(\cos(4 r \psi_0 + \theta_0) + O(r^{-1}))$ ($d = 2\sum_u d_u$). Put $t := W / U \in \mathbb{Q}$ with $t > 1$; then $\cos(4\psi_0) = \frac{1 - 6 t^2 + t^4}{(1 + t^2)^2}$ cannot take any of the five Niven values of Lemma 1:
- $+1 \iff -8 t^2 = 0$ (impossible, $t > 1$);
- $-1 \iff 2(1 - t^2)^2 = 0 \iff t = \pm 1$ (impossible, $t > 1$);
- $0 \iff t^4 - 6 t^2 + 1 = 0$ (monic with constant term $+1 \implies$ only rational roots $\pm 1$, impossible);
- $+1/2 \iff t^4 - 14 t^2 + 1 = 0$ (monic with constant term $+1 \implies$ only rational roots $\pm 1$, impossible);
- $-1/2 \iff 3 t^4 - 10 t^2 + 3 = (3 t^2 - 1)(t^2 - 3) = 0$ (no rational root).

By Lemma 1, $4\psi_0 / \pi \notin \mathbb{Q}$, so Lemma 2(1) implies $\{r \ge 1 : [0] P^{4r} = 0\}$ has density $0$, proving $\rho(P) = 3/4$.

(2) Since $\mu_1 = \mu_2 = \mu_3 = \mu_5 = \mu_6 = \mu_7 = 0$ for every $Y_u$ and $\binom{8}{4} = 70$, $\mathbb{E}[(\sum_u Y_u)^8] = \sum_u \mu_8(Y_u) + 70 \sum_{u < v} \mu_4(Y_u)\mu_4(Y_v) = \sum_u (\mu_8(Y_u) - 35 \mu_4(Y_u)^2) + 35 (\sum_u \mu_4(Y_u))^2$. With $B_1 = \binom{4}{2}\binom{2}{1} = 12$ and $B_2 = \binom{8}{4}\binom{4}{2} = 420$, $\mu_4(Y_u) = c_u^4(-12)^{d_u}$ and $\mu_8(Y_u) = c_u^8 420^{d_u}$, giving the stated values. $\square$

---

## 4. Exact Non-Formal Obstructions vs. Any Fixed Positive Margin Past `3/4`

Even when formal constant terms $[Z^0] f_N(Z)^{4r}$ are nonzero, `GF-714` introduced two non-formal alignment mechanisms that rescued **one** extra sample: (i) quantitative Weyl-differencing steering (`Lemma D1`, used at $d = 2$ in `GF-714` and $d = 4$ in `GF-715`) and (ii) `GF-714` D0's zero-search Pell-trace constant-term identity ($[Z^0] f_N^2 = 2(a^2 + \Delta c^2) = U_{2m}$). We prove that neither mechanism—nor scale compression of `E0` Theorem 3's unrestricted simplex—can yield a fixed positive margin $3/4 + \delta$ ($\delta > 0$) in polynomial size/time.

**Proposition 6 (`Paper proof` · Non-formal steering, Pell-quartic Cauchy–Schwarz, and Dirichlet scale obstructions).**

1. **Super-polynomial degree explosion of `GF-714` Lemma D1 Weyl differencing:** *In `GF-714` Lemma D1 (`notes/phase98/HalfThreshold/README.md` §2.1, Step 4) with width $w = 1/(c N)$, $K = 32 c^2 N^2$, $v_d = 1/(8 c N)$, and $H_j = 4/v_j^2, v_{j-1} = v_j^2/8$ ($j = d, \dots, 2$), induction gives $v_1 = 8(64 c N)^{-2^{d-1}}$ and $\prod_{j=2}^d H_j = 2^{-4(d-1)} (64 c N)^{2^d - 2}$, so the Lemma D1 search bound satisfies the exact closed form*
   ~~~math
   M(\alpha, d, c, N) = C \, d! \, 2^{9 \cdot 2^d - 4d - 6} (c N)^{3 \cdot 2^{d-1}}
   \qquad (d \ge 2).
   ~~~
   *(At $d = 2$ this equals $2^{23} C c^6 N^6$; at $d = 4$ this equals $3 \cdot 2^{125} C c^{24} N^{24}$, matching `GF-714` identically; at $d = 8$ this already reaches $315 \cdot 2^{2273} C (c N)^{384}$.) Consequently, steering even a **single** growing multiple-of-$4$ index $d = 4r \ge 4\lceil \delta N \rceil$ ($\delta > 0$ fixed) via Weyl differencing requires $M \ge (cN)^{3 \cdot 2^{4\lceil \delta N \rceil - 1}}$, doubly exponential in $N$. Meanwhile, for any **fixed** $q \ge 1$, every bounded index $4r \le 4 R_0$ has fixed irrational multiple $L_r = (Aq)^{4r} c_0(4r) \ne 0$, which misses $(-w, w) \pmod 1$ for all $N > \max_{1 \le r \le R_0} (C_x |L_r| / c)$ by `GF-714` Step 1 ($\|L_r x\| > (C_x |L_r|)^{-1}$).*
2. **Cauchy–Schwarz algebraic obstruction to `GF-714` D0's linear-form Pell identity at $i = 4$:** *Let $\Delta > 0$ be nonsquare and let $\epsilon^m = a + c\sqrt{\Delta}$ be a norm-$+1$ unit ($\epsilon = u^2$), so $U_{4m} = \epsilon^{4m} + \epsilon^{-4m} = 2(a^4 + 6 \Delta a^2 c^2 + \Delta^2 c^4)$. Unlike `GF-714` D0 at $i = 2$—where $U_{2m} = 2 a^2 + 2 \Delta c^2$ is an explicit positive integer sum of $2 + 2\Delta$ squares of $(a, c)$—there exist **no** integer $L \in \mathbb{Z}_{\ge 1}$ and **no** rational linear forms $w_j(a, c) = p_j a + q_j c \in \mathbb{Q}[a, c]$ ($1 \le j \le K$) satisfying the polynomial identity $\sum_{j=1}^K w_j(a, c)^4 = L \cdot U_{4m}(a, c)$.*
3. **Dirichlet pigeonhole barrier on the number of unaliased scales inside $\ell(b_N) = N^{O(1)}$:** *Let $1 \le L_1 < L_2 < \dots < L_d$ be positive integers such that all $\binom{N + d - 1}{d}$ nonnegative combinations $\{\sum_{j=1}^d u_j L_j : u_j \in \mathbb{Z}_{\ge 0},\ \sum_{j=1}^d u_j \le N - 1\}$ are distinct (preventing cross-scale aliasing through power $N - 1$). Then*
   ~~~math
   L_d \ge \frac{1}{N - 1}\left(\binom{N + d - 1}{d} - 1\right) \ge \frac{1}{N}\left(\frac{N + d - 1}{d}\right)^d.
   ~~~
   *In particular, keeping $\ell(b_N) \ge k_N L_d \log_2 u - O(1)$ within $N^C$ bits ($C$ fixed) forces $d = O_C(\log N / \log\log N)$ (and $d \le C$ under `GF-715` §E4's greedy chain $L_{j+1} > 2 N D L_j$), strictly excluding `E0` Theorem 3's $K_{\mathrm{tot}} \ge N$-scale cumulant simplex ($L_{K_{\mathrm{tot}}} \ge N^{N-1}$).*

**Proof.**
(1) Let $e_j := \log_{64 c N}(8 / v_j)$ for $1 \le j \le d$. At $j = d$, $8 / v_d = 64 c N \implies e_d = 1$, and $v_{j-1} = v_j^2 / 8 \iff 8 / v_{j-1} = (8 / v_j)^2 \implies e_{j-1} = 2 e_j$, so $e_j = 2^{d - j}$, $8 / v_1 = (64 c N)^{2^{d-1}}$, and $H_j = 4 / v_j^2 = \frac{1}{16}(64 c N)^{2^{d-j+1}}$. Multiplying $\prod_{j=2}^d H_j = 2^{-4(d-1)} (64 c N)^{\sum_{j=2}^d 2^{d-j+1}} = 2^{-4(d-1)} (64 c N)^{2^d - 2}$ by $C d! K / v_1 = C d! (2^{-7}(64 c N)^2) \cdot 2^{-3}(64 c N)^{2^{d-1}} = 2^{-10} C d! (64 c N)^{2^{d-1} + 2}$ yields $2^{-4d - 6} C d! (64 c N)^{3 \cdot 2^{d-1}} = C d! \, 2^{9 \cdot 2^d - 4d - 6} (c N)^{3 \cdot 2^{d-1}}$ since $64^{3 \cdot 2^{d-1}} = 2^{9 \cdot 2^d}$.

(2) Expanding $\sum_{j=1}^K (p_j a + q_j c)^4 = (\sum p_j^4) a^4 + 6(\sum p_j^2 q_j^2) a^2 c^2 + (\sum q_j^4) c^4$ and matching coefficients with $2 L a^4 + 12 L \Delta a^2 c^2 + 2 L \Delta^2 c^4$ gives $\sum p_j^4 = 2 L$, $\sum p_j^2 q_j^2 = 2 L \Delta$, and $\sum q_j^4 = 2 L \Delta^2$. Hence $\sum_{j=1}^K (\Delta p_j^2 - q_j^2)^2 = \Delta^2 \sum p_j^4 - 2\Delta \sum p_j^2 q_j^2 + \sum q_j^4 = 2 L \Delta^2 - 4 L \Delta^2 + 2 L \Delta^2 = 0$, forcing $q_j^2 = \Delta p_j^2$ for every $j$, which requires $p_j = q_j = 0$ for all $j$ because $\Delta$ is nonsquare ($L \ge 1$ impossible). *(Even if one decomposes a single numerical integer $U_{4m}$ into $\le 19$ integer fourth powers $w_1^4 + \dots + w_{19}^4$ by Waring's theorem for $P = \sum_{j=1}^{19} w_j X_j$, that rescues at most the single index $i = 4$—already achieved by `GF-715`—while $[0] P^8 = 420 \sum w_j^8 + 10080 \sum_{j < l} w_j^4 w_l^4$ is not an integer multiple of $U_{8m} = U_{4m}^2 - 2$.)*

(3) All $\binom{N + d - 1}{d}$ sums $\sum_{j=1}^d u_j L_j$ with $\sum_{j=1}^d u_j \le N - 1$ are integers in $[0, (N - 1) L_d]$; distinctness forces $(N - 1) L_d + 1 \ge \binom{N + d - 1}{d}$, and $\binom{N + d - 1}{d} = \prod_{j=1}^d \frac{N + d - j}{d + 1 - j} \ge \bigl(\frac{N + d - 1}{d}\bigr)^d$. $\square$

---

## 5. Strongest Objections and Adversarial Checks

1. **Objection O1 (Formal non-vanishing $[Z^0] f_N^{4r} \ne 0$ versus accidental Diophantine hits $\|(Aq)^{4r} c_0(4r) x\| < w$ as $r \to \infty$).**
   *Statement:* Theorems 1–5 prove upper bounds $\le 3/4$ on **formal** constant-term vanishing $[Z^0] f_N^i = 0$. Because $|c_0(4r)|$ grows exponentially in $r$ (e.g. $B_r = \binom{4r}{2r}\binom{2r}{r} \asymp \pi^{-1} r^{-1} 16^r$), `GF-714` Step 1's quadratic Liouville lower bound $\|(Aq)^{4r} c_0(4r) x\| > (C_x (Aq)^{4r} |c_0(4r)|)^{-1}$ decays exponentially in $r$ and falls below $1/(32N)$ once $r \gg \log N$ (as `GF-715` §E4 already observed at $i = 16$, where $900{,}900\sqrt{2}$ yields one accidental terminal hit at $N \in \{24, 32\}$). Doesn't that leave open whether `GF-715`'s *actual* orbit $\{b_N^i x\}_{0 \le i < N}$ has $> (3/4 + \delta)N$ hits?
   *Resolution:* This distinction is essential and is maintained strictly here (matching `BA-378(1)` and `BA-381(2)`):
   - **As a constructive trace proof mechanism**, every certified hit in `GF-714` and `GF-715` comes from formal vanishing $c_0(i) = 0$, Weyl steering of a fixed low degree $d \in \{2, 4\}$, or a Pell-trace constant-term identity. Theorems 1–5 and Proposition 6 prove rigorously that **none of these constructive trace mechanisms** can certify a fixed positive margin $3/4 + \delta$ across any of the analyzed families.
   - **As a numerical upper bound on actual orbit concentration**, proving that the deterministic sequence $\{A^{4r} B_r x\}_{r \ge 1}$ cannot accumulate near $0 \pmod 1$ with positive upper density as $r \to \infty$ is an open Diophantine distribution problem for exponentially growing binomial multiples of a quadratic irrational (`C6` confirms zero extra hits on $i \in \{8, 12\}$ for `GF-715`'s steered $N = 16$ witnesses on $\sqrt{2}$ and $\varphi$, which is a finite check only). We never claim an unproved numerical discrepancy upper bound from formal non-vanishing alone.

2. **Objection O2 (Could complex contour deformation invalidate real Laplace asymptotics on $\mathbb{T}^d$?).**
   *Statement:* For a general univariate polynomial $h(Z) \in \mathbb{Z}[Z, Z^{-1}]^\tau$ approximating $-D e^{2i\theta}$ on $[-\pi/2, \pi/2]$ (as in `E0` Theorem 3), $|h(e^{i\theta})|$ can attain its maximum on $\mathbb{T}^1$ at a point where $h'(e^{i\theta}) \ne 0$ (non-stationary phase $\beta^2 = 2c$ in $1 - c s^2 + i\beta s$), causing contour deformation into $\mathbb{C}$ to drop the true exponential growth rate strictly below $\max_{\mathbb{T}^1}|h|$ onto multiple complex saddles. Could the same happen in Theorems 1–5?
   *Resolution:* **No.** In Lemma 2(2) and throughout Theorems 1(3b), 2, 3, 4(3), and 5(1), we explicitly verified $\nabla_\theta F(\theta_*) = \vec{0}$ (both real **and** imaginary gradients vanish!) and strict positive-definiteness of $-\mathrm{Re}\,\mathrm{Hess}_{\theta_*}(\log F)$ (or exact 1D even-multiplicity flatness $(2p_*, 2q_*)$ on separated coordinates in Theorem 3(2)) at **every** global maximizer on $\mathbb{T}^d$. When $\nabla F(\theta_*) = \vec{0}$ and $-\mathrm{Re}\,\mathrm{Hess}(\log F) \succ 0$ at the global maximum of $|F|$ on $\mathbb{T}^d$, the real torus $\mathbb{T}^d$ already passes orthogonally through the steepest-descent saddle(s) of maximal height $M_*$, so no contour deformation can lower the $M_*^k$ growth rate. By contrast, high-degree **non-separable** univariate/multivariate polynomials where $\nabla \arg F \ne \vec{0}$ cancels $\mathrm{Hess}|F|$ are deliberately left `Open` in §7.

3. **Objection O3 (Multiplicative convolution of independent $\tau$-invariant factors $P = X \cdot Y$).**
   *Statement:* If $X \in \mathbb{Z}[U^{\pm 1}]^{\tau_{\epsilon_1}}$ and $Y \in \mathbb{Z}[V^{\pm 1}]^{\tau_{\epsilon_2}}$ act on disjoint variable sets, then $P = X \cdot Y$ is $\tau_{(\epsilon_1, \epsilon_2)}$-invariant and $[U^0 V^0](X Y)^k = ([U^0] X^k)([V^0] Y^k)$, uniting their zero sets! Taking $X = U_1 - U_1^{-1} + U_2 + U_2^{-1}$ (zeros at all $4 \nmid k$), why can't we multiply by an independent $Y$ vanishing on a positive fraction of multiples of $4$ (e.g. $3 \nmid k$, which would give $12 \nmid k$, density $11/12 > 3/4$)?
   *Resolution:* Uniting $\{k : 4 \nmid k\}$ with $\{k : [V^0] Y^k = 0\}$ raises the upper zero density strictly above $3/4$ **if and only if** $Y$ itself has **positive upper zero density along multiples of $4$**:
   ~~~math
   \limsup_{R \to \infty} \frac{\#\bigl\{1 \le r \le R : [V^0] Y^{4r} = 0\bigr\}}{R} > 0.
   ~~~
   Across **every** family analyzed in Theorems 1–5, $[V^0] Y^{4r} = 0$ holds on at most a **density-zero** set of $r \ge 1$ (save potentially the subcase $r_Y - s_Y = 4q$ with **$q$ odd** in Theorem 3(1), where $\Theta_{2r} = (2r + q)\pi/2 \equiv \pi/2 \pmod \pi$ vanishes at leading Laplace order for $k = 4r$ while $|\cos\Theta_{2r+1}| = 1$ at $k = 4r + 2$). Even in that odd-$q$ boundary case—such as $r_Y = 5$ cosines of amplitude $1$ and $s_Y = 1$ sine of amplitude $5$ ($Y_{(5,1)} = \sum_{u=1}^5 (V_u + V_u^{-1}) + 5(W_1 - W_1^{-1})$)—the subleading $O(r^{-1})$ quartic Laplace cumulant contraction is nonzero (`[0] Y_{(5,1)}^4 = +1,020`, `[0] Y_{(5,1)}^8 = -3,989,300`, `[0] Y_{(5,1)}^{12} = +28,746,656,400`, `[0] Y_{(5,1)}^{16} = -259,878,694,432,500`, `[0] Y_{(5,1)}^{20} = +2,863,164,968,464,749,520`; Control `C3`), preventing vanishing on $k = 4r$ for all large $r$: indeed, at $(\mathbf{0}, \pi/2)$, $z_+ = 4\sum a_u / 2 \cdot (1 + i) = A_{\max}(1 + i)$, and expanding $\log(Y/z_+)$ to fourth order in $(\phi, \psi)$ adds $\frac{1}{12 z_+}(\sum a_u \phi_u^4 + i \sum b_v \psi_v^4) - \frac{1}{2 z_+^2}(\sum a_u \phi_u^2 + i \sum b_v \psi_v^2)^2$; integrating against the Gaussian weight shifts the complex prefactor phase by $+\frac{1}{64 r}\bigl(\sum_{u=1}^{r_Y} A_{\max}/a_u - \sum_{v=1}^{s_Y} B_{\max}/b_v\bigr)$ (since the cross-variance term in $z_+^{-2}$ is purely real), which for $Y_{(5,1)}$ ($A_{\max} = B_{\max} = 10$, $a = (1,1,1,1,1)$, $b = (5)$) equals $+\frac{50 - 2}{64 r} = +\frac{3}{4 r} \ne 0$! More generally, whether *any* $\tau$-invariant $Y$ can vanish on a positive density of multiples of $4$ (for instance $3 \nmid k$ or $k \equiv 4 \pmod 8$) is an equivalent restatement of the open multi-saddle frontier (§7).

4. **Objection O4 (Could under-decoupled 2-coefficient scales $2(p + q) < N$ beat `3/4` via high-order cross-resonance?).**
   *Statement:* Theorem 1(3a) proves $\#\{\text{zeros} < N\} \le \lfloor 3N/4 \rfloor$ for $N \le 2(p + q)$, and Theorem 1(3b) proves $\bar{\rho}(h) \le 1/4$ as $N \to \infty$ for fixed $(p, q)$. What if $(p_N, q_N)$ scales linearly with $N$ inside the intermediate regime $p_N + q_N = \lfloor \theta N \rfloor$ with $0 < \theta < 1/2$?
   *Resolution:* Across all $1{,}800$ coprime/amplitude combinations $(p, q, c_1, c_2)$ with $1 \le p \le 19$ odd, $2 \le q \le 20$ even, $|c_1|, |c_2| \le 3$ and all horizons $9 \le N \le 48$ (spanning the entire intermediate regime $1/16 \le (p + q)/N \le 4$), the maximum zero proportion ever attained is **exact $0.75$** (only in the unaliased regime $N \le p + q$ with $|c_1| = |c_2|$; Control `C2`). Analytically, entering $i \ge p + q$ immediately destroys odd zeros at $i = p + q + 2r$ before any $k = \pm 2$ even resonance can enter at $2(p + q)$, while for $i \gg p + q$ the half-plane restriction $\cos(q\theta) = (-1)^{q/2}$ at $|\sin(p\theta)| = 1$ caps the asymptotic density at $\le 1/4$; proving a uniform every-$N$ inequality $\#\{\text{zeros} < N\} \le \lfloor 3N/4 \rfloor$ for arbitrary intermediate $N > 2(p + q)$ is noted cleanly in §7 as a finite-horizon refinement.

5. **Objection O5 (Height-cap $b_N \le 2^N$ and fixed-base transfer `BA-381(3)–(4)`).**
   Every polynomial-size mixed-norm construction attaining proportion $3/4$ requires two unaliased frequencies and hence $\ell(b_N) = \Omega_x(N^2)$ bits by Proposition 6(3) (`d = 2` gives $L_2 \ge (N + 1)/2$ and $k_N = \Omega_x(N) \implies \ell(b_N) = \Omega_x(N^2)$), strictly exceeding `GF-705`/`GF-708`'s $2^N$ linear height cap. Moreover, because $b_N \to \infty$ depends on $N$, `BA-381(4)` and `notes/phase98/MixedTraces/README.md` (*Fixed-base bridge*) remain completely intact: upper bounds on $F(N, \varepsilon) \le b_N$ and $J_\pi(N, \varepsilon)$ carry the opposite quantifier to fixed-base divergence of lower passing ranges and yield **zero** fixed-base orbit or benchmark consequences.

---

## 6. Concrete Algebraic and Numerical Controls (`Finite certificate`)

All checks below were executed in exact zero-float integer and `isqrt` interval arithmetic (`Python 3.13.13` stdlib `math.comb`, `math.factorial`, `math.gcd`, `math.isqrt` only; zero floating-point operations) and establish **only** the stated finite claims:

- **Control `C1` (2-coefficient decoupled Rational-Root jump `3/4` $\to$ `1/2` and orbit collapse on `BC-01` $\sqrt{2}$ and `BC-04` $\varphi$):**
  - Across all $100$ integer amplitude pairs $1 \le c_1, c_2 \le 10$ and all $0 \le i < 40$, direct binomial convolution matches $(-1)^s \binom{2s}{s}(c_1^2 + c_2^2)^s P_s(\xi)$ identically: the $10$ diagonal pairs $c_1 = c_2$ have exact zeros $\{i < 40 : 4 \nmid i\}$ (`30/40 = 75%`), whereas **all $90$ off-diagonal pairs $c_1 \ne c_2$ have zero even-power cancellations in $0 \le 2s < 40$** (`20/40 = 50%` odd zeros only).
  - Direct exact-floor orbit check at $N = 16$, $m = 16$, circular guard $w = 1/512$, and least odd $k$ with $\mathrm{Tr}(u^k) > 96 N (2(|c_1| + |c_2|))^N$:

| Source $x$ | $(c_1, c_2)$ | Odd $k$ | $\ell(b_{16})$ | Forced hits in $\|b_{16}^i x\| < 1/512$ | Hit count | Certified $D_{16}(x; b_{16})$ (PPM) |
|---|---|---:|---:|---|---:|---:|
| `BC-01` $\sqrt{2}$ | `(1, 1)` | `35` | `713` | `1, 2, 3, 5, 6, 7, 9, 10, 11, 13, 14, 15` | **`12/16` (`75%`)** | **`815,258..815,259`** (`> 3/4`) |
| `BC-01` $\sqrt{2}$ | `(1, 2)` | `41` | `836` | `1, 3, 5, 7, 9, 11, 13, 15` (loses `2, 6, 10, 14`) | **`8/16` (`50%`)** | **`499,999..500,000`** (`< 1/2`) |
| `BC-04` $\varphi$ | `(1, 1)` | `63` | `700` | `1, 2, 3, 5, 6, 7, 9, 10, 11, 13, 14, 15` | **`12/16` (`75%`)** | **`749,999..750,000`** |
| `BC-04` $\varphi$ | `(1, 2)` | `75` | `835` | `1, 3, 5, 7, 9, 11, 13, 15` (loses `2, 6, 10, 14`) | **`8/16` (`50%`)** | **`531,699..531,700`** |

- **Control `C2` (2-coefficient coupled single-scale resonance onset $i = p + q$ and half-plane decay):**
  - Across $0 \le i < 80$:
    - $(p, q, c_1, c_2) = (1, 2, 1, 1)$: zeros $= \{1, 2\}$ (`2/80`), first odd failure $[Z^0]\tilde{h}^3 = +6 = 2\binom{3}{2}$;
    - $(p, q, c_1, c_2) = (1, 4, 1, 1)$: zeros $= \{1, 2, 3, 6, 9\}$ (`5/80`), first odd failure $[Z^0]\tilde{h}^5 = +10 = 2\binom{5}{4}$;
    - $(p, q, c_1, c_2) = (3, 2, 1, 1)$: zeros $= \{1, 2, 3, 6\}$ (`4/80`), first odd failure $[Z^0]\tilde{h}^5 = +20 = 2\binom{5}{2}$;
    - $(p, q, c_1, c_2) = (1, 2, 1, 2)$ (unmatched): zeros $= \{1\}$ (`1/80`), $[Z^0]\tilde{h}^2 = +6 \ne 0$, $[Z^0]\tilde{h}^3 = +12 = 2\binom{3}{2}(1^2)(2^1)$.
  - Across all coprime pairs $1 \le p \le 19$ odd, $2 \le q \le 20$ even, $1 \le c_1 \le 3$, $c_2 \in \{\pm 1, \pm 2, \pm 3\}$, and all $9 \le N \le 48$ (verified via exact NTT modulo Fermat prime $65{,}537$), the maximum zero proportion is **exact $3/4$** (`9/12` at $N = 12$ when $p + q \ge 13$ and $|c_1| = |c_2|$), never exceeding $3/4$.

- **Control `C3` (3-coefficient decoupled, 2-scale coupled, and $(r, s) = (5, 1)$ balanced-maximum controls):**
  - *3-mode decoupled $(a_1, a_2; b_1) = (3, 4; 5)$* ($3^2 + 4^2 = 5^2$): rescues $i = 2$ only (`[0]Z^2 = 0`), fails at $i = 4$ (`[0]Z^4 = -5,772`, `[0]Z^6 = -864,000`, `[0]Z^8 = +97,171,620`), and has **zero** further even cancellations through $2m = 48$.
  - *3-mode decoupled $(a_1, a_2; b_1) = (1, 1; 2)$* (balanced maximum $A_{\max} = B_{\max} = 4$, $\gamma_0 = \pi/4$, $\Theta_m = m\pi/2 + \pi/8$): `[0]Z^2 = -4`, `[0]Z^4 = -60`, `[0]Z^6 = +560`, `[0]Z^8 = +31,780`, with **zero** even cancellations through $2m = 48$.
  - *6-mode balanced $(r, s) = (5, 1)$, $a = (1,1,1,1,1), b = (5)$* ($r - s = 4$, $q = 1$ odd): all even moments $2m \in \{2, 4, \dots, 20\}$ are nonzero (`-40`, `+1,020`, `+58,400`, `-3,989,300`, `-500,905,440`, `+28,746,656,400`, ..., `+2,863,164,968,464,749,520`), confirming nonvanishing subleading Laplace coefficients even where $\cos\Theta_m = 0$.
  - *2-scale 3-coefficient $P(X, Y) = 3(X - X^{-1}) \pm 4(X^3 - X^{-3}) + 5(Y + Y^{-1})$*: `[0]P^2 = 0`, `[0]P^4 = -6,636` ($+4$) and `-4,908` ($-4$), matching Theorem 2(2)'s sum-of-squares formula identically, with **zero** even cancellations in $4 \le 2s \le 20$; balanced $P(X, Y) = (X - X^{-1}) - (X^3 - X^{-3}) + 2(Y + Y^{-1})$ has **zero** even cancellations in $0 \le 2s \le 32$ (`16/33` odd zeros only); mixed-parity $P(X, Y) = (X - X^{-1}) + (X^2 + X^{-2}) + (Y + Y^{-1})$ has **only $i = 1$** vanishing across $0 \le i < 40$ (`1/40` zeros).

- **Control `C4` (Multiplicative $\tau$-autocorrelation controls $F = G \cdot (G \circ \tau)$):**
  - 2-coefficient $G(Z) = 1 + 2Z$ ($F(Z) = -3 + 2(Z - Z^{-1})$): **`0/40` zeros** across $0 \le i < 40$, vs. $G(Z) = 1 + Z$ (`20/40 = 50%` odd zeros).
  - 3-coefficient 2-variable $G(X_1, X_2) = a_0 + a_1 X_1 + a_2 X_2$ across all $125$ triples $1 \le a_0, a_1, a_2 \le 5$ and both parities $\epsilon_2 \in \{0, 1\}$ through $0 \le k \le 24$: **at most `1/25` zeros** (only $k = 1$ when $a_0^2 + a_2^2 = a_1^2$ for $\epsilon_2 = 0$, e.g. `(3, 5, 4)`, or $a_0^2 = a_1^2 + a_2^2$ for $\epsilon_2 = 1$, e.g. `(5, 3, 4)`), and **`0/25` zeros** at the balanced maximum `(1, 2, 1)` (`k = 1..12`: `-2, -10, +28, +454, -1372, -19396, ...`).

- **Control `C5` (Coupled disjoint paired-block product controls up to $i = 120$ and simultaneous $(i = 4, 8)$ killer failing at $i = 12$):**
  - For `GF-715` §E4's $P_{14} = X_1 X_2 + X_3 + \dots + X_{14}$ ($U = 24, V = 8, W = 32, M_* = 40, \cos 4\psi_0 = -527/625$), across all $0 \le i \le 120$, **$i = 4$ is the unique vanishing multiple of $4$** (`91/120 = 75.83%` zeros in $0 \le i < 120$).
  - Using $\kappa_8 = (420^d - 35 \cdot 144^d) = (-4{,}620,\ -549{,}360,\ -30{,}421{,}440,\ +16{,}067{,}600{,}640)$ for $d = 1, 2, 3, 4$, the minimal degree-$\le 4$ unit-weight disjoint block sum cancelling **both** $i = 4$ and $i = 8$ via $(d = 4, 3, 2)$ takes $(n_4, n_3, n_2) = (17,\ 7{,}416,\ 86{,}544)$ disjoint blocks ($\kappa_4 = 17(20{,}736) + 7{,}416(-1{,}728) + 86{,}544(144) = 0$ and $\kappa_8 = 17(16{,}067{,}600{,}640) + 7{,}416(-30{,}421{,}440) + 86{,}544(-549{,}360) = 0$, vanishing for all $1 \le i \le 11$), yet **fails immediately at $i = 12$** with $[0] P^{12} = \kappa_{12} = +1{,}935{,}925{,}353{,}898{,}905{,}600 > 0$ (using $390{,}808$ scales, $\Theta_x(N^{390808})$ bits, and still converging to $\rho(P) = 3/4$ by Theorem 5(1) with $U = 59{,}328 < W = 752{,}768$).

- **Control `C6` (Non-formal steered residual isolation at higher multiples of $4$):**
  - Replaying `GF-715`'s steered $N = 16$ construction ($w = 1/512$, steering $-12 q^4 x$ into $(-1/512, 1/512) \pmod 1$):
    - `BC-01` ($\sqrt{2}$, $q = 46$, $k = 291$, $\ell(b_{16}) = 5{,}926$ bits): $\lfloor 10^6 \{b_{16}^i \sqrt{2}\} \rfloor$ at $i = (0, 4, 8, 12)$ equals `(414213, 998454, 143626, 323615)` — $i = 4$ hits $(1 - 1/512, 1)$, while $i = 8$ and $i = 12$ miss $\mathbb{Z}$ by $> 0.143$ and $> 0.323$.
    - `BC-04` ($\varphi$, $q = 72$, $k = 323$, $\ell(b_{16}) = 3{,}595$ bits): $\lfloor 10^6 \{b_{16}^i \varphi\} \rfloor$ at $i = (0, 4, 8, 12)$ equals `(618033, 998756, 605435, 580507)` — $i = 4$ hits $(1 - 1/512, 1)$, while $i = 8$ and $i = 12$ miss $\mathbb{Z}$ by $> 0.394$ and $> 0.419$.

---

## 7. Remaining Dependencies and Exact Open Frontier

1. **Dependencies of the present report:**
   - All positive baseline bounds (`> 1/2` star discrepancy in `GF-714`; `> 3/4 - 13/(16N)` and `> 3/4 + 1/(8N)` extreme discrepancy in `GF-715`; binary polynomial-time permutation compilation via `GF-697` §4) and the four baseline limits of `BA-381` remain **Paper proofs** (not Lean kernel-verified, apart from the `< 1/2` Pell-trace and height-capped surrogate core in `GF-713` / `NormalityChecker.Phase98QuadraticTrace`).
   - Theorems 1–5 and Proposition 6 above depend **only** on the algebraic trace-error decomposition of `GF-715` §E1, `GF-714` Lemma D1's explicit recursion, and the self-contained elementary proofs of Lemmas 1–2 (zero external unrefereed inputs). Finite algebraic steps—specifically Theorem 1(2)'s Legendre identity and monic rational-root test, Theorem 1(3a)'s resonance onset $i = p + q$, Theorem 2(2)'s quartic sum-of-squares identity, Theorem 4(1)–(2)'s Parseval/autocorrelation identities, Theorem 5(2)'s $\kappa_8 < 0$ bound for $d_u \le 3$, and Proposition 6(2)–(3)'s Cauchy–Schwarz and pigeonhole bounds—are purely algebraic integer/rational statements directly amenable to Lean 4 formalization.

2. **First unsupported steps (genuinely `Open` after Theorems 1–5 and Proposition 6):**
   - **High-degree non-separable multi-saddle coupled polynomials ($d$ fixed) and horizon-growing polynomial-degree templates ($\deg f_N = N^{O(1)}$, $\log \|f_N\|_1 = N^{O(1)}$):** Ruling out $\bar{\rho}(P) > 3/4$ for arbitrary coupled polynomials $P \in \mathbb{Z}[X_1^{\pm 1}, \dots, X_d^{\pm 1}]^{\tau_\epsilon}$ where $A(\theta)$ and $B(\theta)$ share coordinates with non-stationary real-torus boundary phase ($\nabla \arg P \ne \vec{0}$ cancelling $\mathrm{Hess}|P|$ and shifting dominant asymptotics to multiple complex saddle points), or ruling out sequences $f_N \in \mathbb{Z}[Z, Z^{-1}]^\tau$ of degree $N^{O(1)}$ cancelling $(3/4 + \delta)N$ moments without $N$-fold scale decoupling, remains **`Open`**.
   - **Polynomial-size one-sided (`S` / `PS`) concentration past `1/2`:** Whether any polynomial-size construction $\ell(b_N) = N^{O(1)}$ can achieve $D_N^\star(x; b_N) \ge 1/2 + \delta$ for fixed $\delta > 0$ (compressing `E0` Theorem 3's one-sided drift without $N$ decoupled scales) remains **`Open`**.
   - **Diophantine non-accumulation of nonvanishing exponential multipliers & fixed-base bridge:** Controlling accidental hits of $\{A^{4r} c_0(4r) x\}$ as $r \to \infty$, finding non-trace witnesses inside $b_N \le 2^N$ past $1/2$, extending $> 1/2$ circular formal collapse to norm-$+1$-only quadratic or cubic/higher-degree algebraic fields, and bridging horizon-dependent bases $b_N$ to any single fixed radix $b_0 \ge 2$ (`Phase 88 SharedFibre.md`, `BA-381(4)`) all remain **`Open`**, with **zero benchmark status changes**.
